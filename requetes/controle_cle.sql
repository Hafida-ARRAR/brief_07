-- Responsable : prénom
-- Contrôler que chaque uai est une seule fois dans la table
SELECT COUNT(*), COUNT(DISTINCT uai)
FROM etablissements_prioritaires;
