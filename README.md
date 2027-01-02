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

## Entraîner le modèle d'Aiguillage

```bash
python etapes/separer.py client
python etapes/entrainer.py
python etapes/mesurer_ajuste.py
```

`separer.py` nettoie les demandes, puis met des clients entiers de côté.

Sur processeur, l'entraînement nous a pris de 10 à 32 minutes selon l'essai, et 4,3 Go de mémoire au plus fort avec les demandes du chapitre 6, plus longues.

Après un arrêt, `python etapes/entrainer.py reprendre` repart du dernier point de reprise.

Tout est rangé dans `modeles/`, que Git ignore. À la fin, ce dossier occupe 3 Go : deux points de reprise et le modèle. Gardez de la marge, car un nouveau point s'écrit avant que le plus ancien soit effacé.

## Masquer les données personnelles

```bash
python etapes/compter_noms.py
python etapes/masquer_fichier.py
```

Le premier programme compte les noms oubliés et les mots masqués à tort, sur cent demandes relues. Le second masque tout le fichier, en un peu plus de deux minutes sur un processeur à quatre cœurs. Le premier lancement télécharge le modèle qui repère les noms.

Le résultat, `donnees/masquees.jsonl`, est ignoré par Git : masqué ne veut pas dire anonyme. Relisez-le avant de le partager.

## Le dossier essais

`poids-recus.pt` est un fichier d'exercice, piégé et inoffensif, fabriqué pour la leçon : son chargement écrit un fichier `temoin.txt`, rien d'autre. Ne le chargez pas, analysez-le :

```bash
uvx picklescan --path essais/poids-recus.pt
```

Les entreprises, les personnes et les demandes sont inventées.

## Crédits

### Modèles

Ils ne sont pas dans Git : les programmes les téléchargent.

- [MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7), MIT : premier modèle.
- [Horizon-Labs/multilingual-zeroshot-small](https://huggingface.co/Horizon-Labs/multilingual-zeroshot-small), Apache 2.0 : modèle de l'écran Aiguillage.
- [almanach/camembertav2-base](https://huggingface.co/almanach/camembertav2-base), MIT : modèle de départ de l'entraînement.
- [Jean-Baptiste/camembert-ner](https://huggingface.co/Jean-Baptiste/camembert-ner), MIT : repérage des noms.

### Réponses de modèles gardées ici

Ces fichiers contiennent ce que les modèles ont répondu, pas les modèles.

- `premier.json`, `premier_phrases.json` : mDeBERTa.
- `second.json`, `second_mots.json` : multilingual-zeroshot-small.
- `donnees/avis.json` : multilingual-zeroshot-small.
- `grand.json` : [deepseek-ai/DeepSeek-V4-Pro-0813](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813), MIT, chez DeepInfra.

### Polices

- Public Sans, The Public Sans Project Authors, licence SIL Open Font License 1.1 : texte dans `interface/LICENCE-public-sans.txt`.

### Icônes

- Icônes des écrans : [Lucide](https://lucide.dev), Copyright (c) 2026 Lucide Icons and Contributors, licence ISC. Une partie vient de Feather, Copyright (c) 2013-present Cole Bemis, licence MIT. Textes dans `credits/LICENCE-lucide.txt`. Changements : tracés simplifiés et recopiés dans les programmes.
