"""Ouvrir une case de la matrice : python etapes/voir.py premier garantie technique"""
import json
import sys
from pathlib import Path

nom, vrai, dit = sys.argv[1:4]
textes = {x["id"]: x["texte"] for x in map(json.loads, Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines())}
reponses = json.loads(Path(f"reponses/{nom}.json").read_text(encoding="utf-8"))["reponses"]

case = sorted((r for r in reponses if r["vrai"] == vrai and r["dit"] == dit), key=lambda r: -r["score"])
print(f"{len(case)} demandes : {vrai}, classées {dit}\n")
for r in case[:12]:
    print(f"{r['score']:.2f}  {textes[r['id']]}")
