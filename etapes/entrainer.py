"""Ajuster CamemBERTa v2 aux demandes d'Ostremont : python etapes/entrainer.py [reprendre]"""
import sys

import numpy as np
import torch
from datasets import load_from_disk
from decoupe import NOM, VERSION, decouper, tokenizer
from transformers import AutoModelForSequenceClassification, DataCollatorWithPadding, Trainer, TrainingArguments

jeu = load_from_disk("donnees/pretes")
services = jeu["train"].features["service"].names
torch.manual_seed(0)  # la tête neuve est tirée au hasard ici, avant que Trainer fixe sa graine
modele = AutoModelForSequenceClassification.from_pretrained(
    NOM, revision=VERSION, dtype=torch.float32,
    id2label=dict(enumerate(services)), label2id={s: i for i, s in enumerate(services)})


def mesurer(resultat):
    scores, attendu = resultat
    return {"justes": float((np.argmax(scores, axis=1) == attendu).mean())}


jeu = jeu.map(decouper, batched=True, remove_columns=jeu["train"].column_names)
reglages = TrainingArguments(
    output_dir="modeles/aiguillage",
    num_train_epochs=3,
    learning_rate=5e-5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=32,
    eval_strategy="epoch",
    save_steps=50,
    save_total_limit=2,
    logging_steps=20,
    report_to="none",
    seed=0,
)
entraineur = Trainer(
    model=modele, args=reglages, train_dataset=jeu["train"], eval_dataset=jeu["test"],
    data_collator=DataCollatorWithPadding(tokenizer), processing_class=tokenizer, compute_metrics=mesurer)
entraineur.train(resume_from_checkpoint="reprendre" in sys.argv)
entraineur.save_model("modeles/aiguillage-final")
print(f"{entraineur.evaluate()['eval_justes']:.1%} de réponses justes sur les demandes mises de côté")
