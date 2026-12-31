"""Chercher ce qui cloche dans les demandes brutes, sans rien changer."""
from collections import Counter

from datasets import load_dataset

SERVICES = ["commande", "livraison", "facture", "garantie", "technique", "compte"]

if __name__ == "__main__":
    jeu = load_dataset("json", data_files="donnees/demandes.jsonl", split="train")

    print("Services écrits dans le fichier")
    for service, nombre in Counter(jeu["service"]).most_common():
        print(f"  {nombre:>5}  {service!r}{'' if service in SERVICES else '   <- inconnu'}")

    longueurs = sorted(len(texte.strip()) for texte in jeu["texte"])
    print("\nLongueur des textes, en caractères")
    print("  les plus courts :", longueurs[:3], "   au milieu :", longueurs[len(longueurs) // 2], "   les plus longs :", longueurs[-3:])
    print("  vides ou presque :", sum(n < 5 for n in longueurs), "   plus de 1 000 :", sum(n > 1000 for n in longueurs))
