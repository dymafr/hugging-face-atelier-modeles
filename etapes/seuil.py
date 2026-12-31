"""Chercher à partir de quel score une réponse passe sans relecture."""
import json
import sys
from pathlib import Path

RELIRE = 1  # minutes pour relire une demande
CORRIGER = int(sys.argv[2]) if len(sys.argv) > 2 else 3  # minutes pour rattraper une erreur
reponses = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))["reponses"]

print("seuil   passent   erreurs   à relire   minutes")
for seuil in (0, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
    passent = [r for r in reponses if r["score"] >= seuil]
    erreurs = sum(r["vrai"] != r["dit"] for r in passent)
    relire = len(reponses) - len(passent)
    minutes = relire * RELIRE + erreurs * CORRIGER
    print(f"{seuil:>5.1f}{len(passent):>10}{erreurs:>10}{relire:>11}{minutes:>10}  " + "█" * (minutes // 20))
