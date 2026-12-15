# [Brief 7] SQL : les établissements du Rhône en base


## La demande

> Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

## Les données 

| Fichier | Une ligne | Lignes | Colonnes utiles |
|----------|------------|---------:|-----------------|
| [annuaire-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/annuaire-rhone.csv) | Un établissement ouvert du Rhône, ou un de ses sites | 1 553 | `identifiant_de_l_etablissement`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire` |
| [ips-colleges-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/ips-colleges-rhone.csv) | Un collège du Rhône à la rentrée 2024-2025 | 173 | `uai`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national` |
| [ips-lycees-rhone.csv](https://pointcarre.app/trame/assets/da/files/donnees/etablissements-rhone/ips-lycees-rhone.csv) | Un lycée du Rhône à la rentrée 2024-2025 | 115 | `uai`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` |

### Clé de jointure : le code UAI

#### Correspondance des colonnes

| Fichier | Colonne UAI |
|----------|-------------|
| `annuaire-rhone.csv` | `identifiant_de_l_etablissement` |
| `ips-colleges-rhone.csv` | `uai` |
| `ips-lycees-rhone.csv` | `uai` |

#### Colonnes utiles par fichier

#### annuaire-rhone.csv

- `identifiant_de_l_etablissement`
- `nom_etablissement`
- `type_etablissement`
- `statut_public_prive`
- `code_commune`
- `nom_commune`
- `appartenance_education_prioritaire`

#### ips-colleges-rhone.csv

- `uai`
- `secteur`
- `ips`
- `ecart_type_de_l_ips`
- `ips_national`

#### ips-lycees-rhone.csv

- `uai`
- `secteur`
- `type_de_lycee`
- `ips_etab`
- `ips_national_legt`
- `ips_national_lpo`
- `ips_national_lp`

#### Points importants

- Le code UAI correspond à `identifiant_de_l_etablissement` dans l'annuaire et à `uai` dans les fichiers IPS.
- Le code UAI permet de relier l'annuaire aux fichiers `ips-colleges-rhone.csv` et `ips-lycees-rhone.csv`.
- L'IPS est stocké dans la colonne `ips` pour les collèges.
- L'IPS est stocké dans la colonne `ips_etab` pour les lycées.

#### IPS national de référence

| Type d'établissement | IPS national |
|---------------------|-------------:|
| Collège | 106.1 |
| LEGT (lycée d'enseignement général et technologique) | 119.6 |
| LPO (lycée polyvalent) | 104.2 |
| LP (lycée professionnel) | 89.5 |

> **Important**
>
> L'annuaire contient **1 553 lignes** pour **1 542 UAI distincts**. La différence s


### source

### Licence


## Installer 


## Lancer 


### sortie de main.py


## Filtres 
les UAI en double sont retirés : une seule ligne par UAI, 11 lignes enlevées
drop_duplicates garde une seule ligne par UAI, et enlève 11 lignes
## "Les tables", qui décrit la nouvelle table

## le lien du tableur du groupe

