"""Masquer toutes les demandes nettoyées, et n'écrire que les colonnes utiles."""
from masquer import masquer
from preparer import charger, nettoyer, utilisable

SORTIE = "donnees/masquees.jsonl"

jeu = charger()[0].map(nettoyer).filter(utilisable)
jeu = jeu.map(lambda x: {"texte": masquer(x["texte"])})
jeu = jeu.select_columns(["id", "texte", "service"])  # la société n'en fait pas partie
jeu.to_json(SORTIE, force_ascii=False)
print(len(jeu), "demandes écrites dans", SORTIE)
