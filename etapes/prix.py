"""Refaire le calcul du prix d'un grand modèle, puis le comparer à la facture."""
import json
from pathlib import Path

fiche = json.loads(Path("reponses/grand.json").read_text(encoding="utf-8"))
nombre, jetons, tarif = len(fiche["reponses"]), fiche["jetons"], fiche["dollars_par_million_de_jetons"]
estimation = (jetons["envoyes"] * tarif["input"] + jetons["recus"] * tarif["output"]) / 1_000_000

print(f"{nombre} demandes : {jetons['envoyes']} jetons envoyés, {jetons['recus']} reçus")
print(f"tarif du {fiche['date']} : {tarif['input']:.2f} $ et {tarif['output']:.2f} $ le million")
print(f"\nestimation   {estimation:.3f} $, soit {estimation / nombre * 1000:.2f} $ les 1 000")
print(f"facture      {fiche['facture']:.2f} $,  soit environ {fiche['facture'] / nombre * 1000:.2f} $ les 1 000")
