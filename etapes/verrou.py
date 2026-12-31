"""Ce qui arrive quand une écriture reste sans commit."""
import sqlite3
import tempfile
from time import perf_counter

chemin = f"{tempfile.mkdtemp()}/essai.db"  # une base d'essai, à part de la vôtre
une, autre = sqlite3.connect(chemin), sqlite3.connect(chemin)
une.execute("create table decisions (texte text)")
AJOUT = "insert into decisions values ('Colis perdu')"

une.execute(AJOUT)  # sans commit : la base reste occupée
debut = perf_counter()
try:
    autre.execute(AJOUT)
except sqlite3.OperationalError as erreur:
    print(f"base occupée : {erreur}, après {perf_counter() - debut:.0f} s")

une.commit()
autre.execute(AJOUT)
autre.commit()
print(f"après commit : {une.execute('select count(*) from decisions').fetchone()[0]} lignes")
