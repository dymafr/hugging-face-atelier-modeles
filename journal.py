"""Garder chaque décision dans une base SQLite, avec ce qui l'explique."""
import sqlite3
from contextlib import closing
from datetime import datetime

from aiguillage import NOM, SEUIL, VERSION

BASE = "aiguillage.db"
MODELE = f"{NOM.split('/')[1]}@{VERSION[:8]}, seuil {SEUIL}"
TABLE = """
create table if not exists decisions (
    id integer primary key,
    demande text not null,
    texte text not null,
    proposition text,
    score real not null,
    decision text not null,
    quand text not null,
    modele text not null
)"""


def ouvrir():
    """Une connexion à la base ; la table est créée la première fois."""
    base = sqlite3.connect(BASE)
    base.execute(TABLE)
    return closing(base)


AJOUT = """
insert into decisions (demande, texte, proposition, score, decision, quand, modele)
values (?, ?, ?, ?, ?, ?, ?)"""


def garder(demande, reponse, decision):
    """Une ligne de plus : rien n'est effacé, même quand on change d'avis."""
    quand = datetime.now().isoformat(timespec="seconds")
    ligne = (demande["id"], demande["texte"], reponse.service, reponse.score, decision, quand, MODELE)
    with ouvrir() as base:
        base.execute(AJOUT, ligne)
        base.commit()


DERNIERES = """
select demande, proposition, decision, quand from decisions
where id in (select max(id) from decisions group by demande)
order by id desc"""


def lire():
    """La dernière décision de chaque demande, la plus récente en premier."""
    with ouvrir() as base:
        return base.execute(DERNIERES).fetchall()
