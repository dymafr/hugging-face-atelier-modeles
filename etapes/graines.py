"""Refaire le tirage avec trois graines : retrouve-t-on l'examen enregistré ?"""
from datasets import concatenate_datasets, load_from_disk

pretes = load_from_disk("donnees/pretes")
ensemble = concatenate_datasets([pretes["train"], pretes["test"]])
ids = ensemble["id"][:]
ensemble = ensemble.select(sorted(range(len(ids)), key=ids.__getitem__))  # l'ordre du fichier de départ


def examen(graine):
    return set(ensemble.train_test_split(test_size=0.2, seed=graine, stratify_by_column="service")["test"]["id"])


reference = set(pretes["test"]["id"])
for graine in (0, 1, 2):
    print(f"seed={graine} : {len(reference & examen(graine)):>3} demandes en commun avec le jeu enregistré, sur {len(reference)}")
