"""Comparer vos vingt réponses à la référence."""
import json
from pathlib import Path

lire = lambda nom: json.loads(Path(f"donnees/{nom}.json").read_text(encoding="utf-8"))
demandes, miennes, reference = lire("vingt"), lire("mes_reponses"), lire("vingt_reference")

ecarts = [n for n in reference if miennes.get(n) != reference[n]["service"]]
print(f"{len(reference) - len(ecarts)} réponses identiques sur {len(reference)}\n")
for n in ecarts:
    print(f"{n}  {demandes[n]}")
    print(f"     vous : {miennes.get(n, 'rien')}   référence : {reference[n]['service']}   règle {reference[n]['regle']}\n")
