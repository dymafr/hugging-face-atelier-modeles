"""Ce que les trente erreurs classées disent des autres."""
import json
from collections import Counter
from math import sqrt
from pathlib import Path

causes = json.loads(Path("donnees/causes.json").read_text(encoding="utf-8"))
reponses = json.loads(Path("reponses/second.json").read_text(encoding="utf-8"))["reponses"]
total, justes = len(reponses), sum(r["vrai"] == r["dit"] for r in reponses)
erreurs, n = total - justes, len(causes)

for cause, nombre in Counter(causes.values()).most_common():
    print(f"{cause:<20} {nombre:>2} sur {n}   {'█' * nombre}")

part = Counter(causes.values())["limite du modèle"] / n
marge = 1.96 * sqrt(part * (1 - part) / n)
bas, milieu, haut = (round(erreurs * p) for p in (max(0, part - marge), part, min(1, part + marge)))
print(f"\nErreurs que l'ajustement peut viser : environ {milieu} sur {erreurs} (entre {bas} et {haut})")
print(f"Score aujourd'hui : {100 * justes / total:.0f} %   Au mieux, si toutes étaient corrigées : {100 * (justes + milieu) / total:.0f} %")
