-- Responsable : prénom
SELECT i.uai, i.nom_de_l_etablissement, e.nom_commune, i.ips
FROM ips_colleges AS i
JOIN etablissements AS e ON i.uai = e.uai
ORDER BY i.ips ASC;
