"""Au-dessus du seuil, quels services proposés sont faux ?"""
import json
import sys
from pathlib import Path

SEUIL = 0.5
reponses = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))["reponses"]
passent = [r for r in reponses if r["score"] >= SEUIL]

print("service proposé   propositions   fausses")
for service in ("commande", "livraison", "facture", "garantie", "technique", "compte"):
    propositions = [r for r in passent if r["dit"] == service]
    print(f"{service:<15}{len(propositions):>15}{sum(r['vrai'] != service for r in propositions):>10}")
