"""Aiguillage : la file des demandes, les propositions du modèle, les décisions."""
import json
from pathlib import Path

import gradio as gr

from aiguillage import classer
from interface.ecran import CLIC, STYLE, dessiner

gr.set_static_paths(["interface"])

DEMANDES = [json.loads(l) for l in Path("donnees/file.jsonl").read_text(encoding="utf-8").splitlines()]
REPONSES = dict(zip([d["id"] for d in DEMANDES], classer([d["texte"] for d in DEMANDES])))


def agir(ouverte, decisions, evt: gr.EventData):
    """Un clic à l'écran : ouvrir une demande, ou décider de son service."""
    if evt.nom == "ouvrir":
        ouverte = evt.valeur
    else:
        decisions = {**decisions, ouverte: evt.valeur}
    return ouverte, decisions, dessiner(DEMANDES, REPONSES, decisions, ouverte)


with gr.Blocks(title="Aiguillage") as page:
    ouverte, decisions = gr.State(DEMANDES[0]["id"]), gr.State({})
    ecran = gr.HTML(dessiner(DEMANDES, REPONSES, {}, DEMANDES[0]["id"]), elem_id="ecran", js_on_load=CLIC, apply_default_css=False)
    ecran.geste(agir, [ouverte, decisions], [ouverte, decisions, ecran])

page.launch(css_paths=STYLE)
