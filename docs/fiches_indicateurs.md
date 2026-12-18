# Fiches indicateurs

## 1. Collèges hors éducation prioritaire sous le seuil

- **Objectif** : Identifier les collèges susceptibles de nécessiter un examen approfondi et d'éventuelles
visites.
- **Définition** : Nombre de collèges publics du Rhône hors éducation prioritaire (ni REP ni REP+) dont 
l'IPS à la rentrée 2024-2025 est inférieur ou égal au seuil retenu, les collèges privés étant 
comptabilisés séparément.
- **Formule** : nombre de collèges avec IPS ≤ seuil, où seuil = IPS maximum des collèges REP/REP+ + 3 = 95,6. Unité : nombre de collèges.
- **Données** : `ips_colleges` (uai, ips), `etablissements` (uai, statut, education_prioritaire) ; seuil calculé par `importer.py`.
- **Source** : fichier CSV exporté de data.education.gouv.fr ; accès libre ; Licence Ouverte 2.0.
- **Données manquantes** : 59 établissements de type collège présents dans l'annuaire ne disposent pas 
d'un IPS dans le fichier étudié ; ils sont exclus du calcul (liste : `colleges_sans_ips.sql`).
- **Données personnelles ?** Non : une ligne décrit un établissement, sans adresse, téléphone ni mail.

## 2. IPS moyen des collèges publics

- **Objectif** : Comparer le profil social moyen des collèges publics hors éducation prioritaire à celui 
des collèges REP et REP+.
- **Définition** : IPS moyen des collèges publics du Rhône pour la rentrée 2024-2025, calculé séparément
pour les trois catégories : REP, REP+ et hors éducation prioritaire.
- **Formule** : Somme des IPS des collèges d'une catégorie / nombre de collèges de cette catégorie 
disposant d'un IPS. Unité : points d'IPS.
- **Données** : `ips_colleges` (uai, ips), `etablissements` (uai, statut, education_prioritaire).
- **Source** : fichier CSV exporté de data.education.gouv.fr ; accès libre ; Licence Ouverte 2.0.
- **Données manquantes** : 59 établissements de type collège présents dans l'annuaire ne disposent pas 
d'un IPS dans le fichier étudié ; ils sont exclus du calcul (liste : `colleges_sans_ips.sql`).
- **Données personnelles ?** Non : une ligne décrit un établissement, sans adresse, téléphone ni mail.
