"""Les mêmes demandes, une paire à la fois puis par lots."""
import json
import time
from pathlib import Path

import torch
from modele import PHRASE, SERVICES, charger, tokenizer

demandes = json.loads(Path("donnees/soixante.json").read_text(encoding="utf-8"))
modele = charger()
oui = modele.config.label2id["entailment"]
paires = [(d, PHRASE.format(s)) for d in demandes for s in SERVICES]


def calculer(taille, ranger=False):
    ordre = sorted(range(len(paires)), key=lambda i: len(paires[i][0])) if ranger else list(range(len(paires)))
    scores, cases = torch.zeros(len(paires)), 0
    debut = time.perf_counter()
    for i in range(0, len(ordre), taille):
        lot = ordre[i:i + taille]
        entrees = tokenizer([paires[j][0] for j in lot], [paires[j][1] for j in lot],
                            padding=True, truncation="only_first", return_tensors="pt")
        cases += entrees["input_ids"].numel()
        with torch.no_grad():
            scores[lot] = modele(**entrees).logits[:, oui]
    duree = time.perf_counter() - debut
    return torch.softmax(scores.view(-1, len(SERVICES)), dim=1), duree, cases


calculer(6)
reference, duree, cases = calculer(1)
print(f"une par une       {duree:5.1f} s  {cases:>6} cases")
for nom, options in {"lots de 6": (6,), "lots de 24": (24,), "lots de 24 rangés": (24, True), "lots de 60 rangés": (60, True)}.items():
    scores, duree, cases = calculer(*options)
    change = (scores.argmax(1) != reference.argmax(1)).sum().item()
    print(f"{nom:<17} {duree:5.1f} s  {cases:>6} cases  {change:>2} décisions changées  écart {(scores - reference).abs().max():.4f}")
