-- Responsable : prénom
--Vérif avec la colonne statut
SELECT statut, COUNT(*) AS nb
FROM etablissements
GROUP BY statut
ORDER BY nb DESC;

--Vérif avec la colonne education_prioritaire
-- SELECT education_prioritaire, COUNT(*) AS nb
-- FROM etablissements
-- GROUP BY education_prioritaire
-- ORDER BY nb DESC;

--Vérif avec la colonne type_etablissement
-- SELECT type_etablissement, COUNT(*) AS nb
-- FROM etablissements
-- GROUP BY type_etablissement
-- ORDER BY nb DESC;

-- --Vérif avec la colonne nom_commune
-- SELECT nom_commune, COUNT(*) AS nb
-- FROM etablissements
-- WHERE nom_commune = "Écully"
-- GROUP BY nom_commune
-- ORDER BY nb DESC;
