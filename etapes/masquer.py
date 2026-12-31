"""Masquer les noms de personnes et les coordonnées d'un texte."""
import re

import torch
from transformers import pipeline

NOM = "Jean-Baptiste/camembert-ner"
VERSION = "ef35fe7767c1dad71f5c853838cdd80d0b3441ed"
SIGNATURE = re.compile(r"^(\w+), [A-ZÉ]", re.MULTILINE)  # « Hugo, Plomberie Yverdane »
POLITESSE = {"Bonjour", "Bjr", "Merci", "Madame", "Monsieur"}
REGLES = {
    "[TÉLÉPHONE]": re.compile(r"(?:(?:\+|\b00)33 ?(?:\(0\) ?)?|\b0)[1-9](?:[ .-]?\d\d){4}\b"),
    "[E-MAIL]": re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"),
}

reperer = pipeline("token-classification", model=NOM, revision=VERSION, dtype=torch.float32, aggregation_strategy="simple")


def fusionner(zones):
    """Deux zones qui se chevauchent n'en font qu'une."""
    gardees = []
    for debut, fin in sorted(zones):
        if gardees and debut < gardees[-1][1]:
            gardees[-1] = (gardees[-1][0], max(fin, gardees[-1][1]))
        else:
            gardees.append((debut, fin))
    return gardees


def noms(texte):
    """Où sont les noms de personnes : (début, fin)."""
    zones = [(m["start"], m["end"]) for m in reperer(texte) if m["entity_group"] == "PER"]
    zones += [m.span(1) for m in SIGNATURE.finditer(texte)]
    zones = [(a, b) for a, b in zones if not set(re.findall(r"\w+", texte[a:b])) <= POLITESSE]
    return fusionner(zones)


def masquer(texte):
    for debut, fin in reversed(noms(texte)):
        texte = texte[:debut] + "[NOM]" + texte[fin:]
    for etiquette, motif in REGLES.items():
        texte = motif.sub(etiquette, texte)
    return texte
