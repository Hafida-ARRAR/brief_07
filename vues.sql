-- Collèges hors REP et REP+, publics et privés.
-- Le filtre sur le seuil se fait à l'interrogation, avec le paramètre :seuil.
DROP VIEW IF EXISTS colleges_hors_ep;

CREATE VIEW colleges_hors_ep AS
SELECT e.statut, e.nom_etablissement, e.nom_commune, i.ips
FROM ips_colleges AS i
JOIN etablissements AS e ON e.uai = i.uai
WHERE e.education_prioritaire = 'hors éducation prioritaire';
