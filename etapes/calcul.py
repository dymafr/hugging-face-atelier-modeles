"""Refaire à la main le calcul de pipeline, pour une demande."""
import sys

import torch
from modele import PHRASE, SERVICES, charger, tokenizer

demande = sys.argv[1]
modele = charger()
oui = modele.config.label2id["entailment"]

bruts = []
for service in SERVICES:
    entrees = tokenizer(demande, PHRASE.format(service), return_tensors="pt")
    with torch.no_grad():
        bruts.append(modele(**entrees).logits[0])
    print(f"{service:<10}", "  ".join(f"{x:>6.2f}" for x in bruts[-1]))

scores = torch.softmax(torch.stack(bruts)[:, oui], dim=0)
print()
for score, service in sorted(zip(scores.tolist(), SERVICES), reverse=True):
    print(f"{service:<10} {score:.3f}")
