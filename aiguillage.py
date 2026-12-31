"""Classer des demandes de clients dans six services."""
from dataclasses import dataclass

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

NOM = "Horizon-Labs/multilingual-zeroshot-small"
VERSION = "414e20d3dcea7913b217342cb7913bfde65a6537"
SERVICES = {
    "commande": "passer, modifier ou annuler une commande",
    "livraison": "un retard de livraison, un colis manquant ou abîmé",
    "facture": "une facture, un paiement ou un remboursement",
    "garantie": "un appareil en panne sous garantie",
    "technique": "un conseil technique pour choisir, monter ou régler un appareil",
    "compte": "l'accès au compte client, l'adresse ou les contacts",
}
PHRASE = "Cette demande concerne {}."
MAX_JETONS = 480
SEUIL = 0.5  # en dessous, une personne relit

tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)
modele = AutoModelForSequenceClassification.from_pretrained(NOM, revision=VERSION, dtype=torch.float32).eval()
OUI = modele.config.label2id["entailment"]


@dataclass(frozen=True)
class Reponse:
    service: str | None
    score: float
    motif: str = ""
    proches: tuple = ()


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
    paires = [(d, PHRASE.format(s)) for d in demandes for s in SERVICES.values()]
    bruts = []
    for i in range(0, len(paires), lot):
        gauche, droite = map(list, zip(*paires[i:i + lot]))
        entrees = tokenizer(gauche, droite, padding=True, truncation="only_first", return_tensors="pt")
        with torch.no_grad():
            bruts.append(modele(**entrees).logits[:, OUI])
    return torch.softmax(torch.cat(bruts).view(-1, len(SERVICES)), dim=1).tolist()


def meilleure(scores):
    """Le service au plus grand score, ou aucun s'il reste sous le seuil."""
    premier, second = sorted(zip(scores, SERVICES), reverse=True)[:2]
    if premier[0] < SEUIL:
        return Reponse(None, premier[0], "sous le seuil", (premier[1], second[1]))
    return Reponse(premier[1], premier[0])


def classer(demandes):
    """Une réponse par demande, dans le même ordre."""
    motifs = [refuser(d) for d in demandes]
    notes = iter(noter([d for d, m in zip(demandes, motifs) if not m]))
    return [Reponse(None, 0.0, m) if m else meilleure(next(notes)) for m in motifs]
