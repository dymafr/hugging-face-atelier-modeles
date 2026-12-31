"""Compter les demandes mises de côté qui ont une presque copie parmi celles qui servent à apprendre."""
from datasets import load_from_disk


def morceaux(texte):
    """Les suites de quatre lettres du texte."""
    texte = " ".join(texte.lower().split())
    return {texte[i:i + 4] for i in range(len(texte) - 3)}


def couper(texte, taille=95):
    """Le début du texte, sur une ligne."""
    texte = " ".join(texte.split())
    return texte if len(texte) <= taille else texte[:taille - 1] + "…"


def ressemblance(a, b):
    """0 : rien en commun. 1 : les mêmes morceaux."""
    return len(a & b) / len(a | b)


def chercher(jeu, seuil=0.5):
    connues = [(t, morceaux(t)) for t in jeu["train"]["texte"]]
    trouvees = []
    for texte in jeu["test"]["texte"]:
        m = morceaux(texte)
        score, proche = max((ressemblance(m, n), t) for t, n in connues)
        if score >= seuil:
            trouvees.append((score, texte, proche))
    return trouvees


if __name__ == "__main__":
    jeu = load_from_disk("donnees/pretes")
    trouvees = chercher(jeu)
    print(f"Les 3 premières presque copies, sur {len(trouvees)}\n")
    for score, texte, proche in trouvees[:3]:
        print(f"{score:.2f}  de côté    : {couper(texte)}")
        print(f"      à apprendre : {couper(proche)}\n")
    print(f"{len(trouvees)} demandes de côté sur {len(jeu['test'])} ont une presque copie à apprendre")
    communes = set(jeu["train"]["societe"]) & set(jeu["test"]["societe"])
    print(f"{len(communes)} clients sont présents des deux côtés")
