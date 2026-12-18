# Fiches indicateurs

## 1. Collèges hors éducation prioritaire sous le seuil

- **Objectif** : choisir les collèges à examiner de plus près et à visiter.
- **Définition** : nombre de collèges publics du Rhône hors REP et REP+ dont l'IPS 2024-2025 est inférieur ou égal au seuil (les privés sont comptés à part).
- **Formule** : nombre de collèges avec IPS ≤ seuil, où seuil = IPS maximum des collèges REP/REP+ + 3 = 95,6. Unité : collèges.
- **Données** : `ips_colleges` (uai, ips), `etablissements` (uai, statut, education_prioritaire) ; seuil calculé par `importer.py`.
- **Source** : fichier CSV exporté de data.education.gouv.fr ; accès libre ; Licence Ouverte 2.0.
- **Données manquantes** : 59 collèges de l'annuaire sans IPS (liste : `colleges_sans_ips.sql`).
- **Données personnelles ?** Non : une ligne décrit un établissement, sans adresse, téléphone ni mail.

## 2. IPS moyen des collèges publics

- **Objectif** : situer les collèges hors éducation prioritaire par rapport aux REP et REP+.
- **Définition** : IPS moyen des collèges publics du Rhône en 2024-2025, pour REP+, REP et hors éducation prioritaire.
- **Formule** : somme des IPS du groupe / nombre de collèges du groupe. Unité : points d'IPS.
- **Données** : `ips_colleges` (uai, ips), `etablissements` (uai, statut, education_prioritaire).
- **Source** : fichier CSV exporté de data.education.gouv.fr ; accès libre ; Licence Ouverte 2.0.
- **Données manquantes** : 59 collèges de l'annuaire sans IPS (liste : `colleges_sans_ips.sql`).
- **Données personnelles ?** Non : une ligne décrit un établissement, sans adresse, téléphone ni mail.
