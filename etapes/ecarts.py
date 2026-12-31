"""Les erreurs les plus sûres d'elles, et les bonnes réponses les moins sûres."""
import json
import sys
from pathlib import Path

reponses = json.loads(Path(f"reponses/{sys.argv[1]}.json").read_text(encoding="utf-8"))["reponses"]
textes = {x["id"]: x["texte"] for x in map(json.loads, Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines())}
rangees = sorted(reponses, key=lambda r: r["score"], reverse=True)

print("Fausses, avec un score élevé")
for r in [r for r in rangees if r["vrai"] != r["dit"]][:4]:
    print(f"  {r['score']:.2f}  {r['dit']} au lieu de {r['vrai']} : {textes[r['id']]}")
print("\nJustes, avec un score faible")
for r in [r for r in rangees if r["vrai"] == r["dit"]][-4:]:
    print(f"  {r['score']:.2f}  {r['dit']} : {textes[r['id']]}")
print("\nPart de réponses justes selon le score")
for bas, haut in ((0, 0.4), (0.4, 0.5), (0.5, 1.01)):
    tranche = [r["vrai"] == r["dit"] for r in reponses if bas <= r["score"] < haut]
    print(f"  de {bas:.1f} à {min(haut, 1):.1f} : {sum(tranche):>3} sur {len(tranche)}, soit {sum(tranche) / len(tranche):.0%}")
