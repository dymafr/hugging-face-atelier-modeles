"""Donner un service à vingt demandes, sans aide du modèle."""
import json
from pathlib import Path

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
FICHIER = Path("donnees/mes_reponses.json")

demandes = json.loads(Path("donnees/vingt.json").read_text(encoding="utf-8"))
reponses = json.loads(FICHIER.read_text(encoding="utf-8")) if FICHIER.exists() else {}

for numero, texte in demandes.items():
    if numero in reponses:
        continue
    print(f"\n{numero}  {texte}")
    print("     " + "  ".join(f"{i} {s}" for i, s in enumerate(SERVICES, 1)))
    choix = ""
    while choix not in ("1", "2", "3", "4", "5", "6"):
        choix = input("     Votre choix : ").strip()
    reponses[numero] = SERVICES[int(choix) - 1]
    FICHIER.write_text(json.dumps(reponses, ensure_ascii=False, indent=1), encoding="utf-8")

print(f"\n{len(reponses)} demandes étiquetées.")
