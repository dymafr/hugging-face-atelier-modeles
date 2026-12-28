"""Montrer ce que le modèle ne lit pas dans un texte trop long."""
from pathlib import Path

from modele import tokenizer

texte = Path("donnees/longue.txt").read_text(encoding="utf-8")
entier = tokenizer(texte)["input_ids"]
coupe = tokenizer(texte, truncation=True)["input_ids"]
print("limite du modèle :", tokenizer.model_max_length, "jetons")
print("texte entier     :", len(entier), "jetons")
print("texte lu         :", len(coupe), "jetons")
print("derniers mots lus :", tokenizer.decode(coupe[-20:], skip_special_tokens=True))
print("jamais lu         :", tokenizer.decode(entier[len(coupe) - 1:], skip_special_tokens=True)[-160:])
