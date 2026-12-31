"""La part de chaque service, dans chaque morceau, avec et sans stratification."""
from datasets import concatenate_datasets, load_from_disk

pretes = load_from_disk("donnees/pretes")
noms = pretes["train"].features["service"].names
ensemble = concatenate_datasets([pretes["train"], pretes["test"]])
ids = ensemble["id"][:]
ensemble = ensemble.select(sorted(range(len(ids)), key=ids.__getitem__))  # l'ordre du fichier de départ
hasard = ensemble.train_test_split(test_size=0.2, seed=0)["test"]


def part(jeu, numero):
    return list(jeu["service"]).count(numero) / len(jeu)


print(f"{'':<11}{'pour apprendre':>16}{'mises de côté':>16}{'sans stratifier':>17}")
for numero, nom in enumerate(noms):
    print(f"{nom:<11}" + "".join(f"{part(jeu, numero):>{l}.1%}" for jeu, l in ((pretes["train"], 16), (pretes["test"], 16), (hasard, 17))))
