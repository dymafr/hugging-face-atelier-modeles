"""Les deux mêmes demandes, dans quatre langues."""
import sys

sys.path.insert(0, ".")
from aiguillage import classer

DEMANDES = {
    "français": ["Le colis est arrivé abîmé ce matin.", "Je n'arrive pas à me connecter à mon compte."],
    "anglais": ["The parcel arrived damaged this morning.", "I cannot log in to my account."],
    "allemand": ["Das Paket kam heute Morgen beschädigt an.", "Ich kann mich nicht in mein Konto einloggen."],
    "finnois": ["Paketti saapui vaurioituneena tänä aamuna.", "En pääse kirjautumaan tililleni."],
}
for langue, demandes in DEMANDES.items():
    print(f"{langue:<9}", "  ".join(f"{r.service:<10}{r.score:.2f}" for r in classer(demandes)))
