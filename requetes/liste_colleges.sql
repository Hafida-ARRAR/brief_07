SELECT e.statut, e.nom_etablissement, e.nom_commune, i.ips
FROM ips_colleges AS i
JOIN etablissements AS e ON e.uai = i.uai
WHERE e.education_prioritaire = 'hors éducation prioritaire'
  AND i.ips <= :seuil
ORDER BY e.statut DESC, i.ips, e.nom_etablissement;
