"""Séparer les demandes : python etapes/separer.py hasard|client|date"""
import random
import sys

from datasets import DatasetDict
from preparer import charger


def au_hasard(jeu):
    return jeu.train_test_split(test_size=0.2, seed=0, stratify_by_column="service")


def par_client(jeu, part=0.2):
    """Toutes les demandes d'un client vont du même côté."""
    clients = sorted(set(jeu["societe"]))
    random.Random(0).shuffle(clients)
    de_cote, total = set(), 0
    for client in clients:
        if total >= part * len(jeu):
            break
        de_cote.add(client)
        total += jeu["societe"][:].count(client)
    return DatasetDict(
        train=jeu.filter(lambda x: x["societe"] not in de_cote),
        test=jeu.filter(lambda x: x["societe"] in de_cote))


def par_date(jeu, part=0.2):
    """Apprendre sur le passé, examiner sur le plus récent."""
    limite = sorted(jeu["recue_le"][:])[int((1 - part) * len(jeu))]
    return DatasetDict(
        train=jeu.filter(lambda x: x["recue_le"] < limite),
        test=jeu.filter(lambda x: x["recue_le"] >= limite))


if __name__ == "__main__":
    methode = {"hasard": au_hasard, "client": par_client, "date": par_date}[sys.argv[1]]
    jeu = methode(charger()[1])
    jeu.save_to_disk("donnees/pretes")
    print(len(jeu["train"]), "pour apprendre,", len(jeu["test"]), "de côté")
