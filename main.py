import sqlite3

from importer import importer
from importer import seuils

BASE = "etablissements.db"


def main():
    con = sqlite3.connect(BASE)
    con.execute("PRAGMA foreign_keys = ON")
    with open("schema.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    importer(con)

    # Création des vues depuis vues.sql
    with open("vues.sql", encoding="utf-8") as f:
        con.executescript(f.read())


    # Interrogation de la vue avec le paramètre seuil
    requete = """
        SELECT *
        FROM colleges_hors_ep
        WHERE ips < :seuil
    """

    lignes = con.execute(
        requete,
        {"seuil": seuils()["max_plus_3"]}
    ).fetchall()

    print("✳️ collèges sous le seuil", len(lignes))

    for ligne in lignes:
        print(ligne)

    # Nombre de vues créées
    nb = con.execute(
        "SELECT COUNT(*) FROM sqlite_master WHERE type = 'view'"
    ).fetchone()[0]

    print("✳️ vues", nb)

    # Fermeture de la connexion
    con.close()


if __name__ == "__main__":
    main()