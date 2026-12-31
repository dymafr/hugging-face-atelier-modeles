"""Ce qu'un client écrit ne devient jamais du code dans l'écran."""
from types import SimpleNamespace

from interface.ecran import dessiner

PIEGE = '<img src="x" onerror="alert(1)">'
REPONSE = SimpleNamespace(service="commande", motif=None, proches=[])
DEMANDE = {"id": "T1", "societe": "Essai", "personne": "Essai", "client": "C-0", "canal": "E-mail", "heure": "9 h", "objet": "Essai"}


def test_message_reste_du_texte():
    ecran = dessiner([DEMANDE | {"texte": PIEGE}], {"T1": REPONSE}, {}, "T1")
    assert PIEGE not in ecran, "le message du client est devenu du code"
