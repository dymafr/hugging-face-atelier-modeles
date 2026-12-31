"""Des demandes brutes aux exemples d'apprentissage."""
from datasets import ClassLabel, load_dataset

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]


def nettoyer(x):
    return {"texte": x["texte"].strip(), "service": x["service"].strip().lower()}


def utilisable(x):
    return len(x["texte"]) > 1 and x["service"] in SERVICES


if __name__ == "__main__":
    jeu = load_dataset("json", data_files="donnees/demandes.jsonl", split="train")
    print(len(jeu), "lignes lues")
    jeu = jeu.map(nettoyer).filter(utilisable)
    print(len(jeu), "lignes gardées")
    jeu = jeu.cast_column("service", ClassLabel(names=SERVICES))
    jeu = jeu.train_test_split(test_size=0.2, seed=0, stratify_by_column="service")
    jeu.save_to_disk("donnees/pretes")
    print(jeu)
