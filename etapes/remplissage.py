"""Montrer un lot : les textes courts complétés, et le masque."""
import sys

from modele import tokenizer

lot = tokenizer(sys.argv[1:], padding=True)
for numeros, masque in zip(lot["input_ids"], lot["attention_mask"]):
    jetons = tokenizer.convert_ids_to_tokens(numeros)
    largeurs = [max(len(j), 1) for j in jetons]
    print(" ".join(jetons))
    print(" ".join(f"{m:<{n}}" for m, n in zip(masque, largeurs)))
