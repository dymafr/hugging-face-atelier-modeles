"""Les erreurs d'une méthode, avec le texte : python etapes/erreurs.py grand"""
import json
import sys
from pathlib import Path

fiche = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))
textes = {x["id"]: x["texte"] for x in map(json.loads, Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines())}
fausses = [r for r in fiche["reponses"] if r["vrai"] != r["dit"]]
if "modele" in fiche:
    print(f"{fiche['modele']}, chez {fiche['fournisseur']}, le {fiche['date']}")
print(f"{len(fausses)} erreurs sur {len(fiche['reponses'])}" + (", les 12 premières :" if len(fausses) > 12 else "") + "\n")
for r in fausses[:12]:
    texte = textes[r["id"]]
    print(f"{r['vrai']:<10} classée {r['dit'] or 'nulle part':<11} {texte if len(texte) <= 84 else texte[:83] + '…'}")
