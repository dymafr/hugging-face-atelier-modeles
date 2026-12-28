"""Contrôle de l'atelier : Python, versions, données et carte graphique."""
import importlib.metadata
import json
import platform
import sys
from pathlib import Path

ATTENDU = {
    "torch": "2.12.1",
    "transformers": "5.27.1",
    "datasets": "5.2.0",
    "gradio": "6.34.0",
}
erreurs = 0


def controle(nom, juste, detail):
    global erreurs
    erreurs += not juste
    print(f"{'OK     ' if juste else 'ERREUR '} {nom:<14} {detail}")


version = platform.python_version()
controle("Python", version.startswith("3.12."), version)

for paquet, voulue in ATTENDU.items():
    try:
        lue = importlib.metadata.version(paquet)
    except importlib.metadata.PackageNotFoundError:
        lue = "absent"
    controle(paquet, lue.split("+")[0] == voulue, lue)

demandes = json.loads(Path("donnees/demandes.json").read_text(encoding="utf-8"))
controle("données", len(demandes) == 5, f"{len(demandes)} demandes")

if erreurs:
    print(f"\n{erreurs} point{'s' if erreurs > 1 else ''} à corriger avant de continuer.")
    sys.exit(1)

import torch

if torch.cuda.is_available():
    print(f"\nCarte graphique : {torch.cuda.get_device_name(0)}")
else:
    print("\nCarte graphique : aucune. Les calculs passent par le processeur.")
print("L'atelier est prêt.")
