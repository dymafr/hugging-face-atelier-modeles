"""Découper les demandes en jetons, puis former un premier lot."""
from datasets import disable_caching, load_from_disk
from transformers import AutoTokenizer, DataCollatorWithPadding

NOM = "almanach/camembertav2-base"
VERSION = "06970974a61a41233b4614d24de35e96b11e2f99"
LONGUEUR = 64  # 35 demandes sur 1 876 dépassent, le message du client reste entier
TAILLE = 16

disable_caching()  # changer LONGUEUR doit toujours refaire le découpage
tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)


def decouper(lot):
    return {**tokenizer(lot["texte"], truncation=True, max_length=LONGUEUR), "labels": lot["service"]}


if __name__ == "__main__":
    jeu = load_from_disk("donnees/pretes")["train"]
    services = jeu.features["service"].names
    jeu = jeu.map(decouper, batched=True, remove_columns=jeu.column_names)
    print("Une demande :", jeu[0])

    former = DataCollatorWithPadding(tokenizer)
    lot = former([jeu[i] for i in range(TAILLE)])
    lignes, colonnes = lot["input_ids"].shape
    print(f"\nUn lot : {lignes} demandes, {colonnes} jetons chacune")
    for masque, numero in zip(lot["attention_mask"], lot["labels"]):
        n = int(masque.sum())
        print(f"  {'█' * n}{'·' * (colonnes - n)}  {services[numero]}")
