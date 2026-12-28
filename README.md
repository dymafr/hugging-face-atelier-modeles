# Atelier de modèles ouverts

Le projet des vidéos : choisir, ajuster et déployer des modèles ouverts, pour quatre outils d'entreprise.
Chaque branche montre le code d'un chapitre.

## Installer

Il faut Git et [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/dymafr/hugging-face-atelier-modeles
cd hugging-face-atelier-modeles
uv sync --extra processeur
source .venv/bin/activate
python verifier.py
```

Avec une carte NVIDIA, remplacez `processeur` par `carte`. Sous Windows, ouvrez l'environnement avec `.venv\Scripts\activate`.

## Lancer

```bash
python premier_modele.py
python page.py
```

Le premier lancement télécharge le modèle, environ 560 Mo.

Les entreprises, les personnes et les demandes sont inventées.
