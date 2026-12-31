"""La coupe demandée est-elle bien celle des données ? À lancer avant un long entraînement."""
from datasets import load_from_disk
from decoupe import LONGUEUR, decouper

jeu = load_from_disk("donnees/pretes")["train"]
decoupe = jeu.map(decouper, batched=True, remove_columns=jeu.column_names)
print(f"coupe demandée : {LONGUEUR} jetons, demande la plus longue : {max(map(len, decoupe['input_ids']))} jetons")
