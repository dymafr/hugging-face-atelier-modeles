"""Suivre la taille des tableaux de nombres, de l'entrée aux trois scores."""
import torch
from modele import charger, tokenizer

modele = charger()
total = modele.num_parameters()
for nom, partie in modele.deberta.named_children():
    n = sum(p.numel() for p in partie.parameters())
    print(f"{nom:<12} {n:>12,} paramètres  {n / total:>5.0%}".replace(",", " "))

entrees = tokenizer("Il manque un circulateur.", "Cette demande concerne : livraison.", return_tensors="pt")
with torch.no_grad():
    sortie = modele(**entrees, output_hidden_states=True)
print("numéros des jetons :", tuple(entrees["input_ids"].shape))
print("après l'entrée     :", tuple(sortie.hidden_states[0].shape))
for i in (1, 6, 12):
    print(f"après la couche {i:<2} :", tuple(sortie.hidden_states[i].shape))
print("scores bruts       :", tuple(sortie.logits.shape), modele.config.id2label)
