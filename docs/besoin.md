# Besoin

## Contexte

Selim, inspecteur académique, veut une liste courte de collèges du Rhône à examiner de plus près, pour évaluer leur situation et préparer d’éventuelles visites.

## Question

Quels collèges publics du Rhône, hors éducation prioritaire, ont à la rentrée 2024-2025 un IPS inférieur ou égal au seuil retenu : l’IPS maximum des collèges REP et REP+ + 3 points (95,6) ?
Les collèges privés sont examinés avec le même seuil et présentés à part.

## Données nécessaires

- `etablissements` (annuaire) : nom, commune, statut, éducation prioritaire
- `ips_colleges` : IPS, rentrée 2024-2025
- Clé qui relie les deux tables : `uai`

## Indicateurs

1. Nombre de collèges publics hors éducation prioritaire dont l’IPS est inférieur ou égal au seuil (95,6). Seuils de comparaison : maximum REP/REP+ (92,6) et borne haute Q3 + 1,5 × EIQ (95,5).
2. IPS moyen des collèges publics : éducation prioritaire (REP et REP+) et hors éducation prioritaire.


## Résultat attendu

Une page de synthèse avec un graphique principal et une liste (nom et commune), puis une présentation. Livraison unique.