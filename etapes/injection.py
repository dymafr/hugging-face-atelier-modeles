"""Un message collé dans une requête, puis transmis à part."""
import sqlite3

base = sqlite3.connect(":memory:")  # une base d'essai, jamais écrite sur le disque
base.execute("create table decisions (texte text, decision text)")


def coller(texte, decision):
    base.execute(f"insert into decisions values ('{texte}', '{decision}')")


def a_part(texte, decision):
    base.execute("insert into decisions values (?, ?)", (texte, decision))


for ajouter in (coller, a_part):
    print(f"\n{ajouter.__name__} : la personne a choisi livraison")
    for texte in ("Je n'ai plus d'eau chaude.", "Colis perdu', 'facture') --"):
        try:
            ajouter(texte, "livraison")
            print("  gardé   :", base.execute("select * from decisions order by rowid desc").fetchone())
        except sqlite3.Error as erreur:
            print("  refusé  :", texte, "→", erreur)
