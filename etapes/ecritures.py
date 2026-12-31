"""La durée de deux cents écritures, l'une après l'autre."""
import sqlite3
import tempfile
from statistics import median
from time import perf_counter

base = sqlite3.connect(f"{tempfile.mkdtemp()}/essai.db")  # une base d'essai, à part de la vôtre
base.execute("create table decisions (texte text)")

durees = []
for _ in range(200):
    debut = perf_counter()
    base.execute("insert into decisions values ('Colis perdu')")
    base.commit()
    durees.append(perf_counter() - debut)
print(f"200 écritures : {median(durees) * 1000:.1f} ms en général")
