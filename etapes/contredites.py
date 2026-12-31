"""Où le modèle contredit l'étiquette, le plus sûr en premier : python etapes/contredites.py 15"""
import json
import sys
from pathlib import Path

from preparer import charger

propre = charger()[1]
noms = propre.features["service"].names
avis = {a["id"]: a for a in json.loads(Path("donnees/avis.json").read_text(encoding="utf-8"))}
contredites = []
for x in propre:
    a, etiquette = avis[x["id"]], noms[x["service"]]
    if a["dit"] and a["dit"] != etiquette:
        contredites.append((a["score"], x["id"], etiquette, a["dit"], " ".join(x["texte"].split())))
contredites.sort(reverse=True)

print(sum(a["dit"] is not None for a in avis.values()), "réponses du modèle,", len(contredites), "en désaccord avec l'étiquette\n")
print(f"{'':<7}{'étiquette':<11}{'modèle':<11}{'texte':<70}")
for _, i, etiquette, dit, texte in contredites[:int(sys.argv[1])]:
    print(f"{i:<7}{etiquette:<11}{dit:<11}{texte[:70]}{'…' if len(texte) > 70 else ''}")
