"""Ce qui se passe quand on oublie le masque."""
import json
from pathlib import Path

import torch
from modele import PHRASE, SERVICES, charger, tokenizer

demandes = json.loads(Path("donnees/soixante.json").read_text(encoding="utf-8"))
modele = charger()
oui = modele.config.label2id["entailment"]
paires = [(d, PHRASE.format(s)) for d in demandes for s in SERVICES]


def choisir(avec_masque):
    bruts = []
    for i in range(0, len(paires), 24):
        gauche, droite = map(list, zip(*paires[i:i + 24]))
        entrees = tokenizer(gauche, droite, padding=True, return_tensors="pt")
        if not avec_masque:
            entrees["attention_mask"] = torch.ones_like(entrees["attention_mask"])
        with torch.no_grad():
            bruts.append(modele(**entrees).logits[:, oui])
    return torch.cat(bruts).view(-1, len(SERVICES)).argmax(1).tolist()


changees = [(d, SERVICES[a], SERVICES[b]) for d, a, b in zip(demandes, choisir(True), choisir(False)) if a != b]
print(f"{len(changees)} décisions changées sur {len(demandes)}")
for demande, avec, sans in changees:
    print(f"{avec:<10} -> {sans:<10} {demande}")
