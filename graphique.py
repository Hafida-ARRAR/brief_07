import sqlite3

import matplotlib.pyplot as plt
import pandas as pd

con = sqlite3.connect("etablissements.db")
with open("requetes/indicateur_1.sql", encoding="utf-8") as f:
    resultat = pd.read_sql(f.read(), con)
con.close()
print(resultat)

# Tracer le graphique ici, avec un titre et des axes nommés

plt.savefig("figures/graphique.png", dpi=150)
