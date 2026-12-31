"""Faire classer les 300 demandes de validation, et garder chaque réponse."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")
from aiguillage import classer

nom = sys.argv[1]
lignes = [json.loads(l) for l in Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines()]
classer(["Pour ne pas compter la mise en route."])
debut = time.perf_counter()
reponses = classer([x["texte"] for x in lignes])
duree = time.perf_counter() - debut

resultat = [{"id": x["id"], "vrai": x["service"], "dit": r.service, "score": round(r.score, 3)} for x, r in zip(lignes, reponses)]
Path("reponses").mkdir(exist_ok=True)
Path(f"reponses/{nom}.json").write_text(json.dumps({"secondes": round(duree / len(lignes), 3), "reponses": resultat}, ensure_ascii=False, indent=1), encoding="utf-8")

justes = sum(r["vrai"] == r["dit"] for r in resultat)
print(f"{justes} réponses justes sur {len(resultat)}, soit {justes / len(resultat):.0%}")
print(f"{duree / len(lignes):.2f} s par demande")
