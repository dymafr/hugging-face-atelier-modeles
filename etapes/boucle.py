"""Faire apprendre huit demandes à un modèle, étape par étape."""
import json
import sys
from pathlib import Path

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

NOM = "almanach/camembertav2-base"
VERSION = "06970974a61a41233b4614d24de35e96b11e2f99"
SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
TAUX = float(sys.argv[1]) if len(sys.argv) > 1 else 5e-5
TOURS = int(sys.argv[2]) if len(sys.argv) > 2 else 20

torch.manual_seed(0)
tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)
modele = AutoModelForSequenceClassification.from_pretrained(NOM, revision=VERSION, num_labels=6, dtype=torch.float32)
demandes = json.loads(Path("donnees/huit.json").read_text(encoding="utf-8"))


def preparer(liste):
    lot = tokenizer([x["texte"] for x in liste], padding=True, return_tensors="pt")
    return lot, torch.tensor([SERVICES.index(x["service"]) for x in liste])


def verifier(liste, detail=True):
    modele.eval()
    lot, attendu = preparer(liste)
    with torch.no_grad():
        reponses = modele(**lot).logits.argmax(dim=1)
    for x, r in zip(liste, reponses):
        if detail:
            print(f"  {'juste' if SERVICES[r] == x['service'] else 'FAUX ':<6} {SERVICES[r]:<10} {x['texte']}")
    print(f"  {(reponses == attendu).sum()} sur {len(liste)}\n")


print("Avant l'apprentissage")
verifier(demandes["apprendre"], detail=False)

lot, attendu = preparer(demandes["apprendre"])
optimiseur = torch.optim.AdamW(modele.parameters(), lr=TAUX)
modele.train()
for tour in range(1, TOURS + 1):
    scores = modele(**lot).logits  # 1. prédire
    perte = torch.nn.functional.cross_entropy(scores, attendu)  # 2. mesurer l'erreur
    perte.backward()  # 3. chercher le sens de la correction
    optimiseur.step()  # 4. corriger les poids
    optimiseur.zero_grad()  # 5. effacer avant de recommencer
    if tour == 1 or tour % (TOURS // 10) == 0:
        print(f"tour {tour:>2}   perte {perte.item():.2f}")

print("\nLes huit demandes apprises")
verifier(demandes["apprendre"])
print("Des demandes jamais vues")
verifier(demandes["nouvelles"])
