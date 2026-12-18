-- Responsable : prénom
SELECT e.nom_etablissement, e.statut, e.date_ouverture
FROM etablissements AS e
LEFT JOIN ips_colleges AS i ON e.uai = i.uai
WHERE e.type_etablissement = 'Collège' 
AND i.uai IS NULL;
