# Les établissements du Rhône en base

## Question

Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

L'éducation prioritaire regroupe les collèges REP et REP+ (colonne `appartenance_education_prioritaire` de l'annuaire). L'IPS (indice de position sociale) est d'autant plus bas que le milieu social des élèves est défavorisé.

## Données

| Fichier | Une ligne | Lignes |
|---|---|---|
| `annuaire-rhone.csv` | un établissement ouvert du Rhône, ou un de ses sites | 1 553 |
| `ips-colleges-rhone.csv` | un collège du Rhône, rentrée 2024-2025 | 173 |
| `ips-lycees-rhone.csv` | un lycée du Rhône, rentrée 2024-2025 | 115 |

- Source : annuaire de l'éducation (ministère de l'Éducation nationale) et IPS des collèges et lycées (DEPP), [data.education.gouv.fr](https://data.education.gouv.fr)
- Licence : Licence Ouverte 2.0
- Clé de jointure : le code UAI (`identifiant_de_l_etablissement` dans l'annuaire, `uai` dans les fichiers IPS)
- Les lycées sont chargés en base mais ne servent pas à répondre à la question.

## Installer et lancer

```
uv venv
uv pip install -r requirements.txt
uv run python main.py
uv run python lancer.py requetes/liste_colleges.sql
uv run python graphique.py
```

Sortie de `main.py` :

```
UAI avant retrait des doublons: 1553
UAI après retrait des doublons : 1542
Lignes retirées : 11
etablissements 1542
etablissements_prioritaires 238
ips_colleges 173
ips_lycees 115
seuil max = 92.6 : 6 collèges
seuil marge_5 = 97.23 : 15 collèges
seuil marge_10 = 101.86 : 28 collèges
seuil haute = 95.5 : 12 collèges
seuil max_plus_3 = 95.6 : 12 collèges
vues 1
```

## UAI en double

L'annuaire compte 1 553 lignes pour 1 542 UAI, car 9 établissements ont une ligne par site.

**Choix : une seule ligne par UAI (la première, `drop_duplicates("uai")`), soit 11 lignes enlevées.**

Lignes retirées :

| UAI | Établissement | Commune |
|---|---|---|
| 0690543R | Lycée Saint-Thomas d'Aquin Veritas | Oullins-Pierre-Bénite |
| 0692165D | Collège Élie Vignal | Caluire-et-Cuire |
| 0690521S | Lycée Sainte-Marie (annexe du lycée de Lyon) | La Verpillière |
| 0690574Z | Lycée Chevreul Lestonnac - Site St Didier | Saint-Didier-au-Mont-d'Or |
| 0692924D | Collège Saint-Thomas d'Aquin | Oullins-Pierre-Bénite |
| 0692921A | Collège Sainte-Marie | Lyon |
| 0690037R | Lycée La Martinière Diderot - site Terreaux | Lyon |
| 0690037R | Lycée La Martinière Diderot - site Diderot | Lyon |
| 0690521S | Lycée Sainte-Marie (annexe du lycée de Lyon) | Meyzieu |
| 0691723Y | École de coiffure de Lyon | Lyon |
| 0690539L | Lycée Assomption Bellevue - Pôle enseignement ... | Lyon |

Conséquence : pour les établissements à plusieurs sites, seul le premier site est gardé en base.

## Nettoyage de `etablissements`

Quatre nettoyages sont faits dans `importer.py`, avant le remplissage de la table.

| Colonne | Nettoyage | Résultat obtenu |
|---|---|---|
| `education_prioritaire` | valeurs vides remplacées par « hors éducation prioritaire » | 1 304 hors éducation prioritaire, 123 REP+, 115 REP |
| `statut` | issu de `statut_public_prive`, en minuscules, vides remplacés par « non renseigné » | 1 080 public, 422 privé, 40 non renseigné |
| `type_etablissement` | « Ecole » remplacé par « École », vides remplacés par « non renseigné » | 1 029 « École », 13 « non renseigné » |
| `nom_commune` | un seul espace entre les mots, « Ecully » remplacé par « Écully » | 269 noms différents (270 avant), 16 lignes « Écully » (13 « Ecully » avant) |

## Les tables

| Table | Une ligne | Lignes | Clé primaire | Clé étrangère |
|---|---|---|---|---|
| `etablissements` | un établissement (un UAI) | 1 542 | `uai` | |
| `ips_colleges` | l'IPS d'un collège | 173 | `uai` | `uai` → `etablissements` |
| `ips_lycees` | l'IPS d'un lycée | 115 | `uai` | `uai` → `etablissements` |
| `etablissements_prioritaires` | un établissement REP ou REP+ | 238 | `uai` | `uai` → `etablissements` |

`etablissements_prioritaires` a deux colonnes : `uai` et `label` (« REP » ou « REP+ »). Elle compte 238 lignes : 115 REP et 123 REP+. Elle sert à retirer les établissements de l'éducation prioritaire de la liste des collèges.

La vue est définie dans `vues.sql` : `main.py` la crée et affiche `vues 1`.

## Seuil d'IPS retenu

« Aussi bas » est défini à partir de l'IPS des collèges REP et REP+ : le maximum de leur IPS est **92,6**. Cinq seuils ont été testés avec la même requête (`requetes/liste_colleges.sql`, argument `:seuil`) :

| Seuil | Définition | Valeur | Total | dont publics | dont privés |
|---|---|---|---|---|---|
| `max` | IPS maximum des collèges REP et REP+ | 92,6 | 6 | 6 | 0 |
| `haute` | borne haute des collèges REP et REP+ (Q3 + 1,5 × écart interquartile) | 95,5 | 12 | 11 | 1 |
| `max_plus_3` | maximum + 3 points | 95,6 | 12 | 11 | 1 |
| `marge_5` | maximum + 5 % | 97,23 | 15 | 14 | 1 |
| `marge_10` | maximum + 10 % | 101,86 | 28 | 26 | 2 |

**Seuil retenu : `max_plus_3` = 95,6.** `lancer.py` l'utilise. Les seuils `haute` et `max_plus_3` donnent exactement la même liste, ce qui rend le résultat peu sensible à ce choix. Les seuils `marge_5` et `marge_10` élargissent beaucoup la liste.

## Résultat : 12 collèges sous le seuil de 95,6

Collèges hors éducation prioritaire, triés de l'IPS le plus bas au plus haut. Les collèges publics et privés sont présentés séparément.

### Collèges publics (11)

| Collège | Commune | IPS |
|---|---|---|
| Collège Paul Vallon | Givors | 79,6 |
| Collège Frédéric Mistral | Feyzin | 89,0 |
| Collège Boris Vian | Saint-Priest | 89,2 |
| Collège Gérard Philipe | Saint-Priest | 90,3 |
| Collège La Platière | Thizy-les-Bourgs | 90,5 |
| Collège Simone Veil | Saint-Priest | 92,1 |
| Collège Jean Macé | Villeurbanne | 93,3 |
| Collège Laurent Mourguet | Écully | 93,3 |
| Collège les Battières | Lyon | 93,3 |
| Collège Louis Jouvet | Villeurbanne | 94,5 |
| Collège Maurice Utrillo | Limas | 94,7 |

Trois de ces collèges sont à Saint-Priest et deux à Villeurbanne.

### Collèges privés (1)

| Collège | Commune | IPS |
|---|---|---|
| Collège Sainte-Marie | Cours | 94,3 |

Le seul collège privé de la liste a un IPS de 94,3, proche du seuil de 95,6.

## Graphique

> `graphique.py` produit `figures/graphique.png`. 

>Objectif : comparer la distribution de l'IPS des collèges REP et REP+ avec celle des collèges hors éducation prioritaire, et situer les cinq seuils.


![Histogramme](figures/graphique.png)


Lecture : le maximum de l'IPS des collèges REP et REP+ est de 92,6 (ligne en tirets rouges). Le seuil retenu de 95,6 (ligne jaune).  
Le graphique ne porte que sur les collèges publics. 

## Limites

- Des collèges de l'annuaire n'ont pas d'IPS (59 selon le brief, requête `requetes/colleges_sans_ips.sql`) : ils ne peuvent pas apparaître dans la liste.
- Le seuil est un choix de méthode, il n'y a pas de seuil officiel de « aussi bas ».
- Les IPS portent sur la rentrée 2024-2025 uniquement.

## Contenu du dépôt

```
brief_07
├── data/        annuaire-rhone.csv, ips-colleges-rhone.csv, ips-lycees-rhone.csv
├── docs/        besoin.md, fiches_indicateurs.md, note.md, relecture.md, support.pdf
├── requetes/    une requête par fichier .sql
├── figures/     graphique.png
├── schema.sql   création des tables et de leurs clés
├── importer.py  nettoyage et remplissage des tables
├── main.py      crée la base etablissements.db, importe, crée les vues
├── vues.sql
├── lancer.py    lance un fichier .sql
└── graphique.py
```

`etablissements.db` n'est pas dans le dépôt (`.gitignore`) : `uv run python main.py` la recrée.

## Tableur du groupe

Lien à ajouter (onglets `entretien` et `suivi`).
