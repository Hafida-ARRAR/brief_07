# [Brief 7] SQL : les établissements du Rhône en base

## La demande

> Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

Périmètre et seuil retenus : collèges publics du Rhône hors éducation prioritaire (privés présentés à part), rentrée 2024-2025, IPS inférieur ou égal à l’IPS médian des collèges publics REP et REP+ ou en calculant la borne haute (quantile). 
A developper.


## Les données

| Fichier (dossier `data`) | Une ligne | Lignes | Colonnes utiles |
|----------|------------|---------:|-----------------|
| [annuaire-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/annuaire-rhone.csv) | Un établissement ouvert du Rhône, ou un de ses sites | 1 553 | `identifiant_de_l_etablissement`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire` |
| [ips-colleges-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/ips-colleges-rhone.csv) | Un collège du Rhône à la rentrée 2024-2025 | 173 | `uai`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national` |
| [ips-lycees-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/ips-lycees-rhone.csv) | Un lycée du Rhône à la rentrée 2024-2025 | 115 | `uai`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` |

### Clé de jointure : le code UAI

- Le code UAI s'appelle `identifiant_de_l_etablissement` dans l'annuaire et `uai` dans les fichiers IPS.
- Il relie l'annuaire aux deux fichiers IPS.
- L'IPS est dans la colonne `ips` pour les collèges et `ips_etab` pour les lycées.
- Les lycées sont importés en base, mais ne servent pas à répondre à la question.

### IPS national de référence

| Type d'établissement | IPS national |
|---------------------|-------------:|
| Collège | 106.1 |
| LEGT (lycée d'enseignement général et technologique) | 119.6 |
| LPO (lycée polyvalent) | 104.2 |
| LP (lycée professionnel) | 89.5 |

### Source

data.education.gouv.fr : annuaire de l'éducation (ministère de l'Éducation nationale) et indice de position sociale des collèges et des lycées (DEPP).

### Licence

Licence Ouverte 2.0

## Installer

```bash
uv venv
uv pip install -r requirements.txt
```

## Lancer

```bash
uv run python main.py
uv run python lancer.py requetes/liste_colleges.sql
uv run python graphique.py
```

### Sortie de main.py

```
etablissements 1542
ips_colleges 173
ips_lycees 115
etablissements_prioritaires 238
vues 1
```

## Filtres

L'annuaire contient **1 553 lignes** pour **1 542 UAI distincts**, car 9 établissements ont une ligne par site. Les UAI en double sont retirés avec `drop_duplicates("uai")` : on garde la première ligne de chaque UAI, soit 11 lignes enlevées.

## Les tables

### Création de la table `etablissements_prioritaires`

| Élément | Description |
|---|---|
| Une ligne | un établissement REP ou REP+ (238 lignes) |
| Colonnes | `uai`, `label` (`REP` ou `REP+`) |
| Clé primaire | `uai` |
| Clé étrangère | `uai` vers `etablissements (uai)` |

## Tableur du groupe

À COMPLÉTER


COLLER PDF ET GRAPHIQUE ET LES SORTIES INTERMEDIAIRES





## Passation 

- Récup repo : Myriam édite le 16 décembre