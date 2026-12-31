"""Faire classer les 300 demandes de validation par le modèle ajusté, et garder chaque réponse."""
import json
import time
from pathlib import Path

import torch
from transformers import pipeline

classer = pipeline("text-classification", model="modeles/aiguillage-final", dtype=torch.float32)
lignes = [json.loads(l) for l in Path("donnees/validation.jsonl").read_text(encoding="utf-8").splitlines()]
debut = time.perf_counter()
reponses = classer([x["texte"] for x in lignes])
duree = time.perf_counter() - debut

resultat = [{"id": x["id"], "vrai": x["service"], "dit": r["label"], "score": round(r["score"], 3)} for x, r in zip(lignes, reponses)]
Path("reponses/ajuste.json").write_text(json.dumps({"secondes": round(duree / len(lignes), 3), "reponses": resultat}, ensure_ascii=False, indent=1), encoding="utf-8")
justes = sum(r["vrai"] == r["dit"] for r in resultat)
print(f"{justes} réponses justes sur {len(resultat)}, soit {justes / len(resultat):.0%}")
print(f"{duree / len(lignes):.2f} s par demande")
