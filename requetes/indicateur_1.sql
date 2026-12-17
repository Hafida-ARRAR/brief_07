-- nombre de collèges hors REP et REP+ sous le seuil "max_plus_3"
-- Tables : ips_colleges, etablissements
-- Argument : :seuil = "max_plus_3"
SELECT e.statut,
       COUNT(*) AS colleges
FROM ips_colleges AS i
JOIN etablissements AS e ON e.uai = i.uai
WHERE e.education_prioritaire = 'hors éducation prioritaire'
  AND i.ips <= :seuil
GROUP BY e.statut
ORDER BY colleges DESC;
