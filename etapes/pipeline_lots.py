"""Les soixante demandes avec pipeline : une paire à la fois, puis par lots de 6."""
import json
import time
from pathlib import Path

from modele import PHRASE, SERVICES, charger, tokenizer
from transformers import pipeline

demandes = json.loads(Path("donnees/soixante.json").read_text(encoding="utf-8"))
classeur = pipeline("zero-shot-classification", model=charger(), tokenizer=tokenizer)


def choisir(taille):
    debut = time.perf_counter()
    reponses = classeur(demandes, SERVICES, hypothesis_template=PHRASE, batch_size=taille)
    print(f"batch_size={taille}  {time.perf_counter() - debut:5.1f} s")
    return [reponse["labels"][0] for reponse in reponses]


changees = sum(a != b for a, b in zip(choisir(1), choisir(6)))
print(f"{changees} décisions changées sur {len(demandes)}")
