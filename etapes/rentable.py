"""Au bout de combien de jours l'ajustement rend-il le temps qu'il a pris ?"""
RATTRAPER = 3  # minutes perdues par erreur
RELIRE = 1  # minute pour relire une demande
ETIQUETER = 2400 * 20 / 60  # 2 400 demandes, 20 secondes chacune, en minutes
PREPARER = 2 * 7 * 60  # deux jours pour nettoyer, entraîner et mesurer
# Mesuré sur 300 demandes : 113 erreurs sans seuil, ou 183 relectures et 24 erreurs avec le seuil de 0,5
AUJOURDHUI = min(113 * RATTRAPER, 183 * RELIRE + 24 * RATTRAPER)

scores = (0.70, 0.80, 0.90)
apres = [300 * (1 - score) * RATTRAPER for score in scores]  # le modèle ajusté, sans seuil
depense = ETIQUETER + PREPARER
print(f"Temps à investir : {depense / 60:.0f} heures")
print(f"300 demandes aujourd'hui : {AUJOURDHUI} minutes\n")
print("modèle ajusté juste à" + "".join(f"{100 * score:>10.0f} %" for score in scores))
print("300 demandes         " + "".join(f"{minutes:>8.0f} min" for minutes in apres))
for volume in (20, 200, 1000):
    cases = ""
    for minutes in apres:
        gagnees = volume * (AUJOURDHUI - minutes) / 300  # par jour
        cases += f"{f'{depense / gagnees:.0f} j' if gagnees > 0 else 'jamais':>12}"
    print(f"{f'{volume} par jour':<21}{cases}")
