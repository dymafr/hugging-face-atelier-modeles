"""Le modèle du projet, à une version fixe."""
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

NOM = "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"
VERSION = "b5113eb38ab63efdd7f280f8c144ea8b13f978ce"
SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
PHRASE = "Cette demande concerne : {}."

tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)


def charger(precision=torch.float32):
    return AutoModelForSequenceClassification.from_pretrained(NOM, revision=VERSION, dtype=precision).eval()
