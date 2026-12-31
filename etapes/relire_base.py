"""Les décisions gardées dans aiguillage.db, dans l'ordre."""
import sqlite3

base = sqlite3.connect("aiguillage.db")
base.row_factory = sqlite3.Row
lignes = base.execute("select * from decisions order by id").fetchall()
for x in lignes:
    print(f"{x['quand'][11:]}  {x['demande']}  proposé : {x['proposition'] or 'à relire':<10} décidé : {x['decision']}")
if lignes:
    print(f"\n{len(lignes)} décisions. La dernière :")
    for cle in ("modele", "score", "texte"):
        valeur = " ".join(str(lignes[-1][cle]).split())
        print(f"  {cle} : {valeur if len(valeur) <= 90 else valeur[:89] + '…'}")
