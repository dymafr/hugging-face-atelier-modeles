"""La matrice de confusion : le vrai service en ligne, la réponse en colonne."""
import json
import sys
from pathlib import Path

sys.path.insert(0, ".")
from mesure import matrice, precision, rappel

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
reponses = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))["reponses"]
cases = matrice([r["vrai"] for r in reponses], [r["dit"] for r in reponses])

print(f"{'vrai service':<13}" + "".join(f"{s:>11}" for s in SERVICES) + f"{'rappel':>10}")
for vrai in SERVICES:
    print(f"{vrai:<13}" + "".join(f"{cases[vrai, dit]:>11}" for dit in SERVICES) + f"{rappel(cases, vrai):>10.0%}")
print(f"\n{'précision':<13}" + "".join(f"{precision(cases, s):>11.0%}" for s in SERVICES))
