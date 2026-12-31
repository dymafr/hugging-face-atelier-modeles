"""Ce que les décisions gardées disent du modèle."""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import journal

lignes = journal.lire()
proposees = [(proposition, decision) for _, proposition, decision, _ in lignes if proposition]
corrigees = Counter((p, d) for p, d in proposees if p != d)
print(f"{len(lignes)} demandes traitées")
print(f"  sans proposition : {len(lignes) - len(proposees)}")
print(f"  propositions     : {len(proposees)} (validées : {len(proposees) - corrigees.total()}, corrigées : {corrigees.total()})")
for (proposition, decision), n in corrigees.most_common():
    print(f"    {proposition} → {decision} : {n}")
