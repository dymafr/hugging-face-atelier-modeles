"""Compter les deux erreurs sur cent demandes relues : noms encore lisibles, mots masqués à tort."""
import json
import re
from pathlib import Path

from masquer import noms


def extrait(texte, place, zones=()):
    """Quelques mots autour de cette place, une fois ces zones masquées."""
    for debut, fin in reversed(zones):
        texte = texte[:debut] + "[NOM]" + texte[fin:]
    return " ".join(texte[max(0, place - 40):place + 50].split())


exemples = json.loads(Path("donnees/cent-noms.json").read_text(encoding="utf-8"))
total, lisibles, a_tort = 0, [], []
for x in exemples:
    texte, trouves, bons = x["texte"], noms(x["texte"]), set()
    for nom in x["noms"]:
        for m in re.finditer(rf"\b{nom}\b", texte):
            total += 1
            touches = [z for z in trouves if z[0] < m.end() and z[1] > m.start()]
            bons.update(touches)
            if not {i for z in touches for i in range(*z)} >= set(range(*m.span())):
                lisibles.append((nom, extrait(texte, m.start(), touches)))
    a_tort += [(texte[a:b].strip(), extrait(texte, a)) for a, b in trouves if (a, b) not in bons]

for titre, liste in (("encore lisible", lisibles), ("masqué à tort", a_tort)):
    for mot, autour in liste:
        print(f"{titre:<15} {mot:<18} … {autour}")
print(f"\n{total} noms. Masqués : {total - len(lisibles)}, encore lisibles : {len(lisibles)}. Mots masqués à tort : {len(a_tort)}.")
