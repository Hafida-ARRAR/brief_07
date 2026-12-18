-- Responsable : prénom
-- Contrôler que chaque uai de notre table etablissements_prioritaires existe dans la table etablissements
SELECT COUNT(*)
FROM etablissements_prioritaires AS ep
LEFT JOIN etablissements AS e ON ep.uai = e.uai
WHERE e.uai IS NULL;
