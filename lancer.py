import sqlite3
import sys

import pandas as pd

from importer import seuils

con = sqlite3.connect("etablissements.db")
with open(sys.argv[1], encoding="utf-8") as f:
    requete = f.read()

# Seuil retenu : IPS maximum REP/REP+ + 3
seuil = seuils()["max_plus_3"]
print(pd.read_sql(requete, con, params={"seuil": seuil}))
con.close()

