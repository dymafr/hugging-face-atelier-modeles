"""Les mots qu'un mot regarde le plus, couche par couche."""
import sys

import torch
from modele import charger, tokenizer

phrase, mot = sys.argv[1:3]
modele = charger()
entrees = tokenizer(phrase, return_tensors="pt")
with torch.no_grad():
    attentions = modele(**entrees, output_attentions=True).attentions
mots, rangs = phrase.split(), entrees.word_ids()
print("têtes par couche :", attentions[0].shape[1])
cible = [i for i, r in enumerate(rangs) if r is not None and mots[r].strip(".,?!'") == mot]
for couche in range(len(attentions)):
    regard = attentions[couche][0].mean(0)[cible].mean(0)
    poids = {}
    for i, r in enumerate(rangs):
        if r is not None and i not in cible:
            poids[r] = poids.get(r, 0) + regard[i].item()
    premiers = sorted(poids, key=poids.get, reverse=True)[:3]
    print(f"couche {couche + 1:>2} :", "  ".join(f"{mots[r]} {poids[r]:.2f}" for r in premiers))
