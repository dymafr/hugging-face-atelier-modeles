"""Le seuil choisi tiendrait-il avec d'autres demandes ? Mille tirages au hasard parmi les nôtres."""
import json
import random
import sys
from collections import Counter
from pathlib import Path

RELIRE, CORRIGER = 1, 3
SEUILS = (0, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
reponses = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))["reponses"]
hasard = random.Random(0)


def minutes(tirage, seuil):
    passent = [r for r in tirage if r["score"] >= seuil]
    return (len(tirage) - len(passent)) * RELIRE + sum(r["vrai"] != r["dit"] for r in passent) * CORRIGER


gagnants, gains = Counter(), []
for _ in range(1000):
    tirage = hasard.choices(reponses, k=len(reponses))  # une demande peut sortir plusieurs fois
    gagnants[min(SEUILS, key=lambda s: minutes(tirage, s))] += 1
    gains.append(len(tirage) * RELIRE - minutes(tirage, 0.5))

print("Le meilleur seuil, sur mille tirages")
for seuil, fois in sorted(gagnants.items()):
    print(f"  {seuil:.1f} : {fois:>4} fois  " + "█" * (fois // 20))
gains.sort()
print(f"\nGain avec 0.5 : entre {gains[25]} et {gains[974]} minutes, dans 95 tirages sur 100")
