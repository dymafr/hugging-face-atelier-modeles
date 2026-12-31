"""Comparer deux lectures des mêmes demandes."""
import json
import sys
from collections import Counter
from pathlib import Path

lire = lambda nom: json.loads(Path(f"donnees/{nom}.json").read_text(encoding="utf-8"))
autre = sys.argv[1] if len(sys.argv) > 1 else "lecture_b"
demandes, a, seconde = lire("trente"), lire("lecture_a"), lire(autre)
b = seconde.get("reponses", seconde)
print(seconde.get("note", f"Seconde lecture : {autre}"), "\n")

n = len(demandes)
accord = sum(a[i] == b[i] for i in demandes) / n
parts_a, parts_b = Counter(a.values()), Counter(b.values())
hasard = sum(parts_a[s] * parts_b[s] for s in parts_a) / n**2
kappa = (accord - hasard) / (1 - hasard)
print(f"accord : {accord:.0%}   par hasard : {hasard:.0%}   kappa : {kappa:.2f}\n")

for i, texte in demandes.items():
    if a[i] != b[i]:
        print(f"{i}  {a[i]:<10} {b[i]:<10} {texte}")
