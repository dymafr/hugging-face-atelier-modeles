"""Quels services pour les demandes qui contiennent ce mot ? python etapes/chercher_mot.py garanti"""
import sys
from collections import Counter

from preparer import charger

propre = charger()[1]
noms = propre.features["service"].names
trouvees = [x for x in propre if sys.argv[1].lower() in x["texte"].lower()]
print(len(trouvees), f"demandes contiennent « {sys.argv[1]} »")
for service, n in Counter(noms[x["service"]] for x in trouvees).most_common():
    print(f"  {service:<10} {n}")
