"""Deux changements, quatre mesures : lequel a compté ?"""
import json
import math
from pathlib import Path


def justes(nom):
    reponses = json.loads(Path(f"reponses/{nom}.json").read_text(encoding="utf-8"))["reponses"]
    return [r["vrai"] == r["dit"] for r in reponses]


def ecart(apres, avant):
    """L'écart entre deux mesures, en points, et sa marge à 95 %."""
    plus, moins = sum(x and not y for x, y in zip(apres, avant)), sum(y and not x for x, y in zip(apres, avant))
    n, d = len(avant), plus - moins
    return f"{100 * d / n:+.1f} points, marge {196 * math.sqrt(plus + moins - d**2 / n) / n:.1f}"


premier, premier_phrases = justes("premier"), justes("premier_phrases")
second_mots, second = justes("second_mots"), justes("second")

print(f"{'justes sur 300':<18}{'un mot':>8}{'une phrase':>13}")
print(f"{'premier modèle':<18}{sum(premier):>8}{sum(premier_phrases):>13}")
print(f"{'second modèle':<18}{sum(second_mots):>8}{sum(second):>13}")
print(f"\nchanger le modèle seul       {ecart(second_mots, premier)}")
print(f"ajouter les phrases ensuite  {ecart(second, second_mots)}")
print(f"les deux ensemble            {ecart(second, premier)}")
print(f"phrases, premier modèle      {ecart(premier_phrases, premier)}")
