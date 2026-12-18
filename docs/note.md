# Note de synthèse : collèges du Rhône et IPS (2024-2025)


## Contexte 
Notre commanditaire (l'Inspecteur académique du Rhône) nous demande une analyse lui permettant de repérer les collèges publics du Rhône non classés en REP ou REP+ dont l'indice de position sociale (IPS) est faible pour la rentrée scolaire 2024-2025.
Ceci afin d'examiner cette sélection d'établissements pour d'éventuels financements supplémentaires.


## Méthode 
Pour identifier les collèges concernés, après nettoyage, nous avons étudié la distribution des IPS des collèges REP et REP+ en s'appuyant sur cinq seuils : l'IPS augmenté de 5%, l'IPS augmenté de 10 %, l'IPS maximum observé dans les REP REP+, ce maximum augmenté de 3 points (recommandation de la DEPP) et une borne statistique haute calculée à partir des quartiles.
Ces 3 points d'IPS représentent la différence minimale d'IPS à partir desquels 2 IPS deviennent comparables.


## Données
Annuaire de l'éducation (ministère de l'Éducation nationale) et indice de position sociale des collèges et des lycées.
Données issues de la DEPP et de data.education.gouv.fr
Licence Ouverte 2.0
Etude sur les établissements du Rhône pour la rentrée scolaire 2024-2025.


## Qualité des données
L'annuaire contient 11 UAI en double qui ont été retirés.
59 établissements dans collèges_ips n'ont pas d'IPS, dont 3 collèges publics ouverts en 2024.

## Constats
L'IPS maximum relevé parmi les collèges en zone d'éducation proritaire est de 92,6 points.
Le seuil de comparaison est porté à 95,6 points après l'ajout des 3 points de précaution admis par la DEPP.


## Résultats
L'analyse identifie 12 collèges (11 publics et 1 privé sous contrat) hors zone d'éducation prioritaire dont l'IPS est inférieur ou égale au seuil retenu de 95,6 points.

## Graphique

> `graphique.py` produit `figures/graphique.png`. 

>Objectif : comparer la distribution de l'IPS des collèges REP et REP+ avec celle des collèges hors éducation prioritaire, et situer les cinq seuils.


![Histogramme](figures/graphique.png)


## Conclusion
11 collèges publics répondent à la question avec un seuil en dessous du seuil maximal + 3 (incertitude absolue selon les recommandation de la DEEP ) : seuil ips = 92.6 + 3 = 95.6.
On constate que 6 collèges sont en dessous de l'ips maximal des etablissements REP/REP+ (92.6)


## Recommandation
Commencer les visites par les 6 collèges publics à 92,6 ou moins. 

