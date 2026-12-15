SELECT statut, COUNT(*) AS nb
FROM etablissements
GROUP BY statut
ORDER BY nb DESC;
