"""Classer des demandes de clients dans six services."""
from dataclasses import dataclass

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

NOM = "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"
VERSION = "b5113eb38ab63efdd7f280f8c144ea8b13f978ce"
SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
PHRASE = "Cette demande concerne : {}."
MAX_JETONS = 480  # sur 512 : le reste est pour la phrase

tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)
modele = AutoModelForSequenceClassification.from_pretrained(NOM, revision=VERSION, dtype=torch.float32).eval()
OUI = modele.config.label2id["entailment"]


@dataclass(frozen=True)
class Reponse:
    service: str | None
    score: float
    motif: str = ""


def refuser(demande):
    """Pourquoi le modèle ne doit pas lire cette demande, ou une chaîne vide."""
    if not any(c.isalpha() for c in demande):
        return "sans texte"
    if len(tokenizer(demande)["input_ids"]) > MAX_JETONS:
        return "trop longue"
    return ""


def noter(demandes, lot=6):
    """Un score par demande et par service."""
    if not demandes:
        return []
    paires = [(d, PHRASE.format(s)) for d in demandes for s in SERVICES]
    bruts = []
    for i in range(0, len(paires), lot):
        gauche, droite = map(list, zip(*paires[i:i + lot]))
        entrees = tokenizer(gauche, droite, padding=True, truncation="only_first", return_tensors="pt")
        with torch.no_grad():
            bruts.append(modele(**entrees).logits[:, OUI])
    return torch.softmax(torch.cat(bruts).view(-1, len(SERVICES)), dim=1).tolist()


def meilleure(scores):
    """Le service au plus grand score."""
    return Reponse(SERVICES[scores.index(max(scores))], max(scores))


def classer(demandes):
    """Une réponse par demande, dans le même ordre."""
    motifs = [refuser(d) for d in demandes]
    notes = iter(noter([d for d, m in zip(demandes, motifs) if not m]))
    return [Reponse(None, 0.0, m) if m else meilleure(next(notes)) for m in motifs]
