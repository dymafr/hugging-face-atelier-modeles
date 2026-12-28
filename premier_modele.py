"""Classer cinq demandes sans entraînement."""
import json
from pathlib import Path

import torch
from transformers import pipeline

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]

classeur = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7",
    revision="b5113eb38ab63efdd7f280f8c144ea8b13f978ce",
    dtype=torch.float32,
)


def classer(demande):
    reponse = classeur(demande, SERVICES, hypothesis_template="Cette demande concerne : {}.")
    return dict(zip(reponse["labels"], reponse["scores"]))


if __name__ == "__main__":
    demandes = json.loads(Path("donnees/demandes.json").read_text(encoding="utf-8"))
    for demande in demandes:
        scores = classer(demande)
        service = max(scores, key=scores.get)
        print(f"{service:<10} {scores[service]:.2f}  {demande}")
