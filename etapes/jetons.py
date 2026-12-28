"""Montrer comment le modèle découpe un texte."""
import sys

from modele import tokenizer

for texte in sys.argv[1:]:
    numeros = tokenizer(texte)["input_ids"]
    morceaux = tokenizer.convert_ids_to_tokens(numeros)
    print(f"{len(texte.split())} mots, {len(morceaux)} jetons")
    print("  ", " | ".join(morceaux))
