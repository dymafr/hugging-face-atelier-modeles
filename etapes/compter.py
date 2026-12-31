"""Ce que contient le jeu de validation."""
import json
from collections import Counter
from pathlib import Path

lignes = [json.loads(l) for l in Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines()]
for x in lignes[:3]:
    print(f"{x['id']}  {x['service']:<10} {x['texte']}")

print(f"\n{len(lignes)} demandes")
for service, nombre in sorted(Counter(x["service"] for x in lignes).items()):
    print(f"  {service:<10} {nombre}")
