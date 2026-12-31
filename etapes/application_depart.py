"""Aiguillage : la file des demandes, les propositions du modèle, les décisions."""
import json
from pathlib import Path

import gradio as gr

from aiguillage import classer
from interface.ecran import CLIC, STYLE, dessiner

gr.set_static_paths(["interface"])
