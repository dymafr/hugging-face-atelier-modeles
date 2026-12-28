"""Montrer le numéro de chaque jeton, puis refaire le texte."""
import sys

from modele import tokenizer

numeros = tokenizer(sys.argv[1])["input_ids"]
for numero, jeton in zip(numeros, tokenizer.convert_ids_to_tokens(numeros)):
    print(f"{numero:>7}  {jeton}")
print("retour :", tokenizer.decode(numeros, skip_special_tokens=True))
