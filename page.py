"""Essayer le modèle dans une page."""
import gradio as gr

from premier_modele import classer

page = gr.Interface(
    fn=classer,
    inputs=gr.Textbox(label="Demande", lines=4),
    outputs=gr.Label(label="Services"),
    title="Premier modèle",
    flagging_mode="never",
)
page.launch()
