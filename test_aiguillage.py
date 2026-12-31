"""Ce que classer() promet, avec et sans texte lisible."""
from pathlib import Path

import pytest

from aiguillage import classer

FACTURE = "Pouvez-vous me renvoyer la facture de janvier ?"


def test_demande_simple():
    assert classer([FACTURE])[0].service == "facture"


@pytest.mark.parametrize("texte", ["", "  \n ", "???"])
def test_sans_texte(texte):
    reponse = classer([texte])[0]
    assert reponse.service is None
    assert reponse.motif == "sans texte"


def test_trop_longue():
    texte = Path("donnees/longue.txt").read_text(encoding="utf-8")
    assert classer([texte])[0].motif == "trop longue"


@pytest.mark.parametrize("texte", [
    "Could you send me the January invoice again?",
    "¿Me pueden reenviar la factura de enero?",
    "Können Sie mir die Rechnung vom Januar noch einmal schicken?",
])
def test_autre_langue(texte):
    assert classer([texte])[0].service == "facture"


def test_liste_vide():
    assert classer([]) == []


def test_ordre_garde():
    services = [r.service for r in classer([FACTURE, "", FACTURE])]
    assert services == ["facture", None, "facture"]


def test_sous_le_seuil():
    reponse = classer(["Je cherche un poste d'assistante commerciale dans votre région."])[0]
    assert reponse.service is None
    assert reponse.motif == "sous le seuil"
    assert len(reponse.proches) == 2
