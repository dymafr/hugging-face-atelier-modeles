"""Trente erreurs tirées au sort : donner une cause à chacune."""
import json
import random
from pathlib import Path

CAUSES = ["règle floue", "information absente", "limite du modèle"]
FICHIER = Path("donnees/causes.json")

textes = {x["id"]: x["texte"] for x in map(json.loads, Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines())}
reponses = json.loads(Path("reponses/second.json").read_text(encoding="utf-8"))["reponses"]
erreurs = [r for r in reponses if r["vrai"] != r["dit"]]
causes = json.loads(FICHIER.read_text(encoding="utf-8")) if FICHIER.exists() else {}

print(f"{len(erreurs)} erreurs, dont 30 tirées au sort")
for numero, r in enumerate(random.Random(6).sample(erreurs, 30), 1):
    if r["id"] in causes:
        continue
    print(f"\n{numero:>2}/30  {textes[r['id']]}")
    print(f"       attendu : {r['vrai']}   réponse : {r['dit']}")
    print("       " + "   ".join(f"{i} {c}" for i, c in enumerate(CAUSES, 1)))
    choix = ""
    while choix not in ("1", "2", "3"):
        choix = input("       Votre choix : ").strip()
    causes[r["id"]] = CAUSES[int(choix) - 1]
    FICHIER.write_text(json.dumps(causes, ensure_ascii=False, indent=1), encoding="utf-8")

print(f"\n{len(causes)} erreurs classées.")
