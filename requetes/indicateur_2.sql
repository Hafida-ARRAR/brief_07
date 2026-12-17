-- IPS moyen des collèges publics selon l'éducation prioritaire
-- Tables : ips_colleges, etablissements
SELECT e.education_prioritaire,
       COUNT(*) AS colleges,
       ROUND(AVG(i.ips), 1) AS ips_moyen
FROM ips_colleges AS i
JOIN etablissements AS e ON e.uai = i.uai
WHERE e.statut = 'public'
GROUP BY e.education_prioritaire
ORDER BY ips_moyen;
