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

## L'écran Aiguillage

```bash
python application.py
```

Ouvrez ensuite `http://127.0.0.1:7860`. Le premier lancement télécharge le second modèle.

Les décisions sont gardées dans `aiguillage.db`, avec le texte des messages. Ce fichier reste sur votre ordinateur : Git l'ignore.

Les tests se lancent avec `python -m pytest -q`.

## Le dossier essais

`poids-recus.pt` est un fichier d'exercice, piégé et inoffensif, fabriqué pour la leçon : son chargement écrit un fichier `temoin.txt`, rien d'autre. Ne le chargez pas, analysez-le :

```bash
uvx picklescan --path essais/poids-recus.pt
```

Les entreprises, les personnes et les demandes sont inventées.
