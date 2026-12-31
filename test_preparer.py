"""Ce que le jeu préparé doit toujours respecter, avant tout entraînement."""
import pytest
from datasets import load_from_disk


@pytest.fixture(scope="module")
def jeu():
    return load_from_disk("donnees/pretes")


def test_aucun_texte_vide(jeu):
    for morceau in jeu.values():
        assert min(len(texte.strip()) for texte in morceau["texte"]) > 1


def test_tous_les_services_dans_l_examen(jeu):
    noms = jeu["test"].features["service"].names
    assert set(jeu["test"]["service"]) == set(range(len(noms)))


def test_aucune_demande_dans_les_deux(jeu):
    assert not set(jeu["train"]["id"]) & set(jeu["test"]["id"])
