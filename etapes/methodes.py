"""Les méthodes côte à côte, sur les mêmes 300 demandes."""
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")
from mots import classer_par_mots

lignes = [json.loads(l) for l in Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines()]
debut = time.perf_counter()
dits = [classer_par_mots(x["texte"]) for x in lignes]
duree = (time.perf_counter() - debut) / len(lignes)
methodes = {"règle de mots": {"secondes": duree, "justes": [d == x["service"] for d, x in zip(dits, lignes)]}}

for nom in sys.argv[1:]:
    fiche = json.loads(Path(f"reponses/{nom}.json").read_text(encoding="utf-8"))
    methodes[nom] = {**fiche, "justes": [r["vrai"] == r["dit"] for r in fiche["reponses"]]}


def marge(a, b):
    """Écart entre deux méthodes, en points, et sa marge à 95 %."""
    plus, moins = sum(x and not y for x, y in zip(a, b)), sum(y and not x for x, y in zip(a, b))
    ecart = plus - moins
    return 100 * ecart / len(a), 196 * math.sqrt(plus + moins - ecart**2 / len(a)) / len(a)


repere = methodes["règle de mots"]["justes"]
print(f"{'méthode':<15}{'justes':>8}{'part':>7}{'durée':>10}{'pour 1 000':>13}{'les textes':>15}   écart avec les mots")
for nom, m in methodes.items():
    ecart, large = marge(m["justes"], repere)
    suite = "" if nom == "règle de mots" else f"{ecart:+5.1f} points, marge {large:.1f}"
    print(f"{nom:<15}{sum(m['justes']):>8}{sum(m['justes']) / len(repere):>7.0%}{m['secondes']:>8.2f} s{m.get('cout_1000', 0):>11.2f} ${m.get('lieu', 'restent ici'):>15}   {suite}")
