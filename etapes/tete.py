"""Donner nos six services à un modèle français : python etapes/tete.py [graine]"""
import sys

import torch
from datasets import load_from_disk
from transformers import AutoModelForSequenceClassification, AutoTokenizer

NOM = "almanach/camembertav2-base"
VERSION = "06970974a61a41233b4614d24de35e96b11e2f99"
DEMANDE = "Pouvez-vous me renvoyer la facture de janvier ?"

services = load_from_disk("donnees/pretes")["train"].features["service"].names
torch.manual_seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)
modele = AutoModelForSequenceClassification.from_pretrained(
    NOM, revision=VERSION, dtype=torch.float32,
    id2label=dict(enumerate(services)), label2id={s: i for i, s in enumerate(services)}).eval()

total, neufs = modele.num_parameters(), sum(p.numel() for p in modele.classifier.parameters())
print(f"\n{modele.classifier}\n{neufs} nombres pour choisir le service, sur {total / 1e6:.0f} millions\n{DEMANDE}")
with torch.no_grad():
    scores = modele(**tokenizer(DEMANDE, return_tensors="pt")).logits.softmax(-1)[0]
for i, score in enumerate(scores):
    print(f"  {modele.config.id2label[i]:<10} {score:.2f}  " + "█" * round(40 * score.item()))
