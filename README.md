# Les établissements du Rhône en base

## Question
Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

## Données
Annuaire de l'éducation et IPS des collèges et lycées (rentrée 2024-2025), data.education.gouv.fr, Licence Ouverte 2.0, établissements du Rhône.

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
           uai  ...                nom_commune
545   0690543R  ...      Oullins-Pierre-Bénite
615   0692165D  ...           Caluire-et-Cuire
619   0690521S  ...             La Verpillière
629   0690574Z  ...  Saint-Didier-au-Mont-d'Or
720   0692924D  ...      Oullins-Pierre-Bénite
1465  0692921A  ...                       Lyon
1484  0690037R  ...                       Lyon
1491  0690037R  ...                       Lyon
1494  0690521S  ...                    Meyzieu
1497  0691723Y  ...                       Lyon
1499  0690539L  ...                       Lyon

[11 rows x 3 columns]

 education_prioritaire  taille avant : 
AVANT REP/REP+/Nan :
115
123
1304
APRÈS etablissements :
education_prioritaire
hors éducation prioritaire    1304
REP+                           123
REP                            115
Name: count, dtype: int64

 statut 
AVANT (statut_public_prive) :
statut_public_prive
Public    1080
Privé      422
NaN         40
Name: count, dtype: int64
APRÈS statut :
statut
public           1080
privé             422
non renseigné      40
Name: count, dtype: int64

 type_etablissement
AVANT Ecole et Nan :
1029
13
APRÈS 'École' et 'non renseigné' :
1029
13

 AVANT nom_commune :
noms différents = 270
lignes 'Ecully' = 13
APRÈS : noms différents = 269
APRÈS : lignes 'Écully' = 16

etablissements 1542
etablissements_prioritaires 238
ips_colleges 173
ips_lycees 115

seuil max = 92.6 : 6 collèges
statut        nom_etablissement      nom_commune  ips
public      Collège Paul Vallon           Givors 79.6
public Collège Frédéric Mistral           Feyzin 89.0
public       Collège Boris Vian     Saint-Priest 89.2
public   Collège Gérard Philipe     Saint-Priest 90.3
public      Collège La Platière Thizy-les-Bourgs 90.5
public      Collège Simone Veil     Saint-Priest 92.1

seuil eiq = 95.5 : 12 collèges
statut        nom_etablissement      nom_commune  ips
public      Collège Paul Vallon           Givors 79.6
public Collège Frédéric Mistral           Feyzin 89.0
public       Collège Boris Vian     Saint-Priest 89.2
public   Collège Gérard Philipe     Saint-Priest 90.3
public      Collège La Platière Thizy-les-Bourgs 90.5
public      Collège Simone Veil     Saint-Priest 92.1
public        Collège Jean Macé     Villeurbanne 93.3
public Collège Laurent Mourguet           Écully 93.3
public    Collège les Battières             Lyon 93.3
public     Collège Louis Jouvet     Villeurbanne 94.5
public  Collège Maurice Utrillo            Limas 94.7
 privé     Collège Sainte-Marie            Cours 94.3

seuil max_plus_3 = 95.6 : 12 collèges
statut        nom_etablissement      nom_commune  ips
public      Collège Paul Vallon           Givors 79.6
public Collège Frédéric Mistral           Feyzin 89.0
public       Collège Boris Vian     Saint-Priest 89.2
public   Collège Gérard Philipe     Saint-Priest 90.3
public      Collège La Platière Thizy-les-Bourgs 90.5
public      Collège Simone Veil     Saint-Priest 92.1
public        Collège Jean Macé     Villeurbanne 93.3
public Collège Laurent Mourguet           Écully 93.3
public    Collège les Battières             Lyon 93.3
public     Collège Louis Jouvet     Villeurbanne 94.5
public  Collège Maurice Utrillo            Limas 94.7
 privé     Collège Sainte-Marie            Cours 94.3
vues 1
```

## UAI en double
Une seule ligne par UAI (la première), soit 11 lignes enlevées.

## Les tables
- `etablissements_prioritaires` : une ligne par établissement REP ou REP+. Clé primaire `uai`, reliée à `etablissements`.

## Seuils
Les requêtes reçoivent l'argument `:seuil`. `main.py` affiche la liste avec les 3 valeurs (boucle dans `importer.py`). `lancer.py` utilise le seuil retenu, `max_plus_3`.

## Tableur du groupe
Lien à ajouter.
