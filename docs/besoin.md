# Besoin

## Contexte

Selim, inspecteur académique, veut une liste courte de collèges du Rhône à examiner de plus près, pour évaluer leur situation et préparer d’éventuelles visites.

## Question

Quels collèges publics du Rhône, hors éducation prioritaire, présentent à la rentrée 2024-2025 un IPS inférieur ou égal au seuil retenu ?

le seuil retenu est l'IPS maximum des collèges REP et REP+ augmenté de 3 points (incertitude absolue selon les recommandation de la DEEP ) : seuil ips = 92.6 + 3 = 95.6.

Les collèges privés sont examinés avec le même seuil et présentés à part.

## Données nécessaires

- `etablissements` (annuaire) : nom, commune, statut, éducation prioritaire
- `ips_colleges` : IPS des collèges pour la rentrée 2024-2025.
- Clé de jointure entre les tables : `uai`

## Indicateurs

1. Nombre de collèges publics hors éducation prioritaire dont l’IPS est inférieur ou égal au seuil (95,6). Seuils de comparaison : maximum REP/REP+ (92,6) et borne haute Q3 + 1,5 × EIQ (95,5).
2. IPS moyen des collèges publics selon trois catégories : REP, REP+ et hors éducation prioritaire.


## Résultat attendu

Une note de synthèse d'une page présentant les principaux résultats chiffrés, un graphique comparant les
IPS au seuil retenu et une liste des collèges concernés (nom, commune et IPS), suivie d'une présentation 
orale.
Livraison unique.
