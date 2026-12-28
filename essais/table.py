"""Lire la table d'un fichier safetensors, sans charger ses poids."""
from huggingface_hub import hf_hub_download
from safetensors import safe_open

chemin = hf_hub_download(
    "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7",
    "model.safetensors",
    revision="b5113eb38ab63efdd7f280f8c144ea8b13f978ce",
)
with safe_open(chemin, framework="pt") as fichier:
    noms = list(fichier.keys())
    print(len(noms), "tableaux")
    for nom in noms[:3]:
        table = fichier.get_slice(nom)
        print(nom, table.get_dtype(), table.get_shape())
