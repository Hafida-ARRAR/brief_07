import pandas as pd

FICHIERS = {
    "ips_colleges": "data/ips-colleges-rhone.csv",
    "ips_lycees": "data/ips-lycees-rhone.csv",
}


def remplir(tableau, nom, con):
    # Garder les colonnes écrites dans schema.sql
    colonnes = [ligne[1] for ligne in con.execute(f"PRAGMA table_info({nom})")]
    nb = tableau[colonnes].to_sql(nom, con, index=False, if_exists="append")
    print(nom, nb)


def importer(con):
    # Les codes restent du texte (sinon pandas supprimerait les zéros au début)
    annuaire = pd.read_csv(
        "data/annuaire-rhone.csv", dtype={"code_postal": str, "code_commune": str}
    )
    annuaire = annuaire.rename(columns={"identifiant_de_l_etablissement": "uai"})

    # -----
    # NETTOYAGE DANS ETABLISSEMENTS (1 ligne par UAI dans ANNUAIRE)
    # Une ligne par UAI : 1 553 lignes -> 1 542 lignes, soit 11 lignes enlevées).

    print("UAI avant retrait des doublons:", len(annuaire))

    etablissements = annuaire.drop_duplicates("uai").copy()

    print("UAI après retrait des doublons :", len(etablissements))
    # Compte lignes en doubles et affichages
    lignes_retirees = annuaire[annuaire.duplicated("uai")]
    print("Lignes retirées :", len(lignes_retirees))
    print(lignes_retirees[["uai", "nom_etablissement", "nom_commune"]])

    # une colonne education_prioritaire, sans valeur vide
    # Attendu :	1 304 "hors éducation prioritaire", 123 "REP+", 115 "REP"
    # mask pour compter les REP, REP+ et non renseigné
    print("\n education_prioritaire  taille avant : ")
    print("AVANT REP/REP+/Nan :")
    print((etablissements["appartenance_education_prioritaire"] == "REP").sum())
    print((etablissements["appartenance_education_prioritaire"] == "REP+").sum())
    print((etablissements["appartenance_education_prioritaire"].isna()).sum())

    etablissements["education_prioritaire"] = etablissements[
        "appartenance_education_prioritaire"
    ].fillna("hors éducation prioritaire")

    print("APRÈS etablissements :")
    print(etablissements["education_prioritaire"].value_counts())

    # une colonne statut, à partir de statut_public_prive, en minuscules et sans valeur vide
    # Attendu : 1 080 "public", 422 "privé", 40 "non renseigné"
    print("\n statut ")
    print("AVANT (statut_public_prive) :")
    print(etablissements["statut_public_prive"].value_counts(dropna=False))

    etablissements["statut"] = (
        etablissements["statut_public_prive"].str.lower().fillna("non renseigné")
    )

    print("APRÈS statut :")
    print(etablissements["statut"].value_counts(dropna=False))

    # la colonne type_etablissement, avec "École" au lieu de "Ecole" et sans valeur vide
    # Attendu : 1 029 "École", 13 "non renseigné"
    print("\n type_etablissement")
    print("AVANT Ecole et Nan :")
    print((etablissements["type_etablissement"] == "Ecole").sum())
    print(etablissements["type_etablissement"].isna().sum())

    etablissements["type_etablissement"] = (
        etablissements["type_etablissement"]
        .str.replace("Ecole", "École")
        .fillna("non renseigné")
    )

    print("APRÈS 'École' et 'non renseigné' :")
    print((etablissements["type_etablissement"] == "École").sum())
    print((etablissements["type_etablissement"] == "non renseigné").sum())

    # la colonne nom_commune, avec "Écully" au lieu de "Ecully" et un seul espace entre les mots
    # Attendu : 269 noms différents (au lieu de 270), 16 lignes "Écully"
    print("\n AVANT nom_commune :")
    print("noms différents =", etablissements["nom_commune"].nunique())
    print("lignes 'Ecully' =", (etablissements["nom_commune"] == "Ecully").sum())

    etablissements["nom_commune"] = (
        etablissements["nom_commune"]
        .str.split()
        .str.join(" ")
        .str.replace("Ecully", "Écully")
    )

    print("APRÈS : noms différents =", etablissements["nom_commune"].nunique())
    print(
        "APRÈS : lignes 'Écully' =", (etablissements["nom_commune"] == "Écully").sum()
    )
    print()

    # -------
    remplir(etablissements, "etablissements", con)

    # ajout de la table établissements_prioritaires

    mask_rep = etablissements["education_prioritaire"].isin(["REP", "REP+"])

    etablissements_prioritaires = etablissements[mask_rep].copy()

    etablissements_prioritaires = etablissements_prioritaires[
        ["uai", "education_prioritaire"]
    ].rename(columns={"education_prioritaire": "label"})

    remplir(etablissements_prioritaires, "etablissements_prioritaires", con)

    for nom, fichier in FICHIERS.items():
        table = pd.read_csv(fichier, dtype={"code_insee_de_la_commune": str})
        remplir(table, nom, con)

   # Renvoie seuils pour tester la requête avec les 3 valeurs de seuil
    tester_seuils(con)


def seuils():
    # Seuils d'IPS de l'étape 7, calculés sur les collèges REP et REP+
    etablissements = pd.read_csv("data/annuaire-rhone.csv", dtype={"code_postal": str, "code_commune": str})
    rep_repplus = etablissements["appartenance_education_prioritaire"].isin(["REP", "REP+"])
    uai_rep = etablissements[rep_repplus]["identifiant_de_l_etablissement"]

    ips_colleges = pd.read_csv("data/ips-colleges-rhone.csv")
    ips_rep = ips_colleges[ips_colleges["uai"].isin(uai_rep)]["ips"]

    max_ips = ips_rep.max()
    marge_5 = max_ips * 1.05
    marge_10 = max_ips * 1.10
    max_plus_3 = max_ips + 3
    q1 = ips_rep.quantile(0.25)
    q3 = ips_rep.quantile(0.75)
    haute = q3 + 1.5 * (q3 - q1)

    return {
        "max": max_ips,
        "marge_5": marge_5,
        "marge_10": marge_10,
        "haute": haute,
        "max_plus_3": max_plus_3
    }

# généré avec l'IA 

def tester_seuils(con):
    # La même requête, testée avec les 3 valeurs de seuil
    with open("requetes/liste_colleges.sql", encoding="utf-8") as f:
        requete = f.read()

    for nom, seuil in seuils().items():
        resultat = pd.read_sql(requete, con, params={"seuil": seuil})
        print(f"\n✳️ seuil {nom} = {seuil} : {len(resultat)} collèges")
        print(resultat.to_string(index=False))
