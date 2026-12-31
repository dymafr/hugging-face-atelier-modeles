"""Combien de jetons par demande ? À regarder avant de choisir où couper."""
from datasets import load_from_disk
from transformers import AutoTokenizer

NOM = "almanach/camembertav2-base"
VERSION = "06970974a61a41233b4614d24de35e96b11e2f99"
TAILLE = 16

jeu = load_from_disk("donnees/pretes")["train"]
tokenizer = AutoTokenizer.from_pretrained(NOM, revision=VERSION)
longueurs = [len(x) for x in tokenizer(jeu["texte"][:])["input_ids"]]
print(f"{len(longueurs)} demandes. Au milieu : {sorted(longueurs)[len(longueurs) // 2]} jetons. La plus longue : {max(longueurs)}\n")
for borne in (32, 64, 128, 256, 512):
    print(f"plus de {borne:>3} jetons : {sum(n > borne for n in longueurs):>4} demandes")

print(f"\nCases calculées pour tout lire une fois, par lots de {TAILLE}")
for limite in (None, 256, 128, 64):
    n = [min(x, limite or x) for x in longueurs]
    cases = [len(p) * max(p) for p in (n[i:i + TAILLE] for i in range(0, len(n), TAILLE))]
    print(f"{f'coupées à {limite}' if limite else 'sans couper':<13} {sum(cases):>8}   plus gros lot : {max(cases):>6}")
