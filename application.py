"""Aiguillage : la file des demandes, les propositions du modèle, les décisions."""
import json
from pathlib import Path

import gradio as gr

import journal
from aiguillage import classer
from interface.ecran import CLIC, STYLE, dernieres, dessiner

gr.set_static_paths(["interface"])

DEMANDES = [json.loads(l) for l in Path("donnees/file.jsonl").read_text(encoding="utf-8").splitlines()]
REPONSES = dict(zip([d["id"] for d in DEMANDES], classer([d["texte"] for d in DEMANDES])))
PAR_ID = {d["id"]: d for d in DEMANDES}


def afficher(ouverte):
    """L'écran, avec les décisions relues dans la base."""
    lignes = journal.lire()
    decisions = {demande: decision for demande, _, decision, _ in lignes}
    recentes = [
        (quand[11:16], PAR_ID[demande]["societe"], proposition, decision)
        for demande, proposition, decision, quand in lignes[:3]
    ]
    return dessiner(DEMANDES, REPONSES, decisions, ouverte, dernieres(recentes))


def agir(ouverte, evt: gr.EventData):
    """Un clic à l'écran : ouvrir une demande, ou décider de son service."""
    if evt.nom == "ouvrir":
        ouverte = evt.valeur
    else:
        journal.garder(PAR_ID[ouverte], REPONSES[ouverte], evt.valeur)
    return ouverte, afficher(ouverte)


with gr.Blocks(title="Aiguillage") as page:
    ouverte = gr.State(DEMANDES[0]["id"])
    ecran = gr.HTML(elem_id="ecran", js_on_load=CLIC, apply_default_css=False)
    ecran.geste(agir, ouverte, [ouverte, ecran])
    page.load(afficher, ouverte, ecran)

page.launch(css_paths=STYLE)
