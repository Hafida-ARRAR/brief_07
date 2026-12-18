import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

from importer import seuils

colleges = pd.read_csv("data/ips-colleges-rhone.csv")
etablissements = pd.read_csv("data/annuaire-rhone.csv")

# reprise code de importer.py pour le nettoyage des données
etablissements = etablissements.rename(
    columns={"identifiant_de_l_etablissement": "uai"}
)
# suppression des doublons
etablissements = etablissements.drop_duplicates("uai")
# remplacement des valeurs manquantes dans la colonne "appartenance_education_prioritaire"
etablissements["education_prioritaire"] = (
    etablissements["appartenance_education_prioritaire"]
    .fillna("hors éducation prioritaire")
)
# Fusionner les deux fichiers
college_ips = colleges.merge(
    etablissements[["uai", "education_prioritaire"]],
    on="uai")

# filtre sur choix des collèges publics et sur les IPS renseignés
college_ips = college_ips[college_ips["secteur"] == "public"].copy()

# Garder les IPS renseignés
college_ips["ips"] = pd.to_numeric(college_ips["ips"], errors="coerce")
college_ips = college_ips.dropna(subset=["ips"])

# regroupement des collèges REP et REP+ et des collèges hors REP
rep = college_ips[
    college_ips["education_prioritaire"].isin(["REP", "REP+"])
]

hors_rep = college_ips[
    college_ips["education_prioritaire"] == "hors éducation prioritaire"
]


# Calculer les seuils
valeurs = seuils()

maximum = valeurs["max"]
marge_5 = round(maximum * 1.05, 1)
marge_10 = round(maximum * 1.10, 1)
borne_haute = valeurs["haute"]
max_plus_3 = valeurs["max_plus_3"]


# Afficher les résultats
print("Collèges REP et REP+ :", len(rep))
print("Collèges hors REP :", len(hors_rep))

print("Maximum :", maximum)
print("Marge de 5 % :", marge_5)
print("Marge de 10 % :", marge_10)
print("Borne haute :", round(borne_haute, 1))
print("Maximum + 3 :", max_plus_3)


# Création du graphique - aide génération IA 

fig, ax = plt.subplots(figsize=(10, 7))

# Classes communes aux deux histogrammes ([60, 65, 70, ..., 165])
bornes = np.arange(60, 166, 5)

# Histogramme rouge : REP et REP+
ax.hist(
    rep["ips"],
    bins=bornes,
    color="#E76F51",
    alpha=1,
    label="REP et REP+"
)
# Histogramme bleu : hors REP (alpha : degré de transparence)
ax.hist(
    hors_rep["ips"],
    bins=bornes,
    color="#457B9D",
    alpha=1,
    label="Hors REP"
)


# Ajouter les lignes verticales des seuils
ax.axvline(
    maximum,
    color="#E76F51",
    linestyle="--",
    label=f"1. Maximum : {maximum}"
)

ax.axvline(
    marge_5,
    color="#581845",
    linestyle=":",
    label=f"2. Marge de 5 % : {marge_5}"
)

ax.axvline(
    marge_10,
    color="#495057",
    linestyle=":",
    label=f"2. Marge de 10 % : {marge_10}"
)

ax.axvline(
    borne_haute,
    color="#8E7DBE",
    linestyle="--",
    label=f"3. Borne haute : {round(borne_haute, 1)}"
)

ax.axvline(
    max_plus_3,
    color="#FFD700",
    linestyle="-",
    label=f"4. Maximum + 3 : {max_plus_3}"
)


# Personnalisation
ax.set_title("IPS des collèges publics du Rhône, 2024-2025")

ax.set_xlabel("IPS")
ax.set_ylabel("Nombre de collèges")
# axes min et max
ax.set_xlim(55, 165)

# Légende sous le graphique
ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.15),
    ncol=3,
    fontsize=9
)

fig.tight_layout()


# Enregistrement
os.makedirs("figures", exist_ok=True)

plt.savefig(
    "figures/graphique.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()
