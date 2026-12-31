"""Des demandes brutes aux exemples d'apprentissage."""
from collections import Counter

from datasets import ClassLabel, disable_caching, load_dataset

disable_caching()  # une règle changée ici vaut aussi pour les programmes qui importent ce fichier

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]
AUTRES_NOMS = {"sav": "garantie"}  # les 37 demandes relues : toutes pour garantie


def nettoyer(x):
    service = x["service"].strip().lower()
    texte = x["texte"].split("\n> ")[0].strip()  # le message, sans les échanges cités dessous
    return {"texte": texte, "service": AUTRES_NOMS.get(service, service)}


def utilisable(x):
    return len(x["texte"]) >= 5 and x["service"] in SERVICES


def charger():
    jeu = load_dataset("json", data_files="donnees/demandes.jsonl", split="train")
    propre = jeu.map(nettoyer).filter(utilisable)
    return jeu, propre.cast_column("service", ClassLabel(names=SERVICES))


if __name__ == "__main__":
    jeu, propre = charger()
    print(len(jeu), "lignes lues,", len(propre), "gardées,", len(jeu) - len(propre), "écartées")
    print("texte le plus long :", max(len(t) for t in propre["texte"]), "caractères")
    noms = propre.features["service"].names
    print(dict(Counter(noms[i] for i in propre["service"]).most_common()))
