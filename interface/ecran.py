"""La mise en page d'Aiguillage, fournie. dessiner() rend l'écran complet, en HTML."""
from html import escape
from pathlib import Path

ICI = Path(__file__).parent
STYLE = ICI / "style.css"
CLIC = (ICI / "clic.js").read_text(encoding="utf-8")
SERVICES = {
    "commande": ("Commande", "Passer, modifier ou annuler une commande"),
    "livraison": ("Livraison", "Retard, colis manquant ou abîmé"),
    "facture": ("Facture", "Montant, avoir, échéance, duplicata"),
    "garantie": ("Garantie", "Pièce en panne pendant la garantie"),
    "technique": ("Technique", "Choix, montage et réglage d’un appareil"),
    "compte": ("Compte", "Accès, adresse, contacts, conditions"),
}
NOMS = {s: n for s, (n, _) in SERVICES.items()} | {"hors": "Hors sujet"}
MOTIFS = {"sous le seuil": "aucun score ne passe le seuil.", "sans texte": "le message ne contient aucun mot.", "trop longue": "le message est trop long pour le modèle."}
TRACES = {
    "oeil": '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
    "coche": '<path d="M20 6 9 17l-5-5"/>',
    "croix": '<circle cx="12" cy="12" r="10"/><path d="m15 9-6 6"/><path d="m9 9 6 6"/>',
    "fleche": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}
LOGO = '<svg viewBox="0 0 26 26"><path d="M3 23V14A11 11 0 0 1 14 3h9v7h-9a4 4 0 0 0-4 4v9z" fill="#a14700"/><path d="M16 23v-5a2 2 0 0 1 2-2h5v7z" fill="#17181c"/></svg>'


def icone(nom):
    return f'<svg class="ic" viewBox="0 0 24 24">{TRACES[nom]}</svg>'


def bouton(classe, geste, valeur, contenu, choisi=False):
    return f'<button class="{classe}" data-geste="{geste}" data-valeur="{valeur}" aria-pressed="{str(choisi).lower()}">{contenu}</button>'


def ligne(demande, reponse, choix, ouverte):
    if choix:
        service = NOMS[choix]
    elif reponse.service:
        service = NOMS[reponse.service]
    else:
        service = f'<span class="etat relire">{icone("oeil")}À relire</span>'
    contenu = f'<b class="coupe">{escape(demande["societe"])}</b><time>{demande["heure"]}</time><span class="obj coupe">{escape(demande["objet"])}</span><span class="srv">{service}</span>'
    return f'<li>{bouton("dem", "ouvrir", demande["id"], contenu, demande["id"] == ouverte)}</li>'


def file(demandes, reponses, decisions, ouverte):
    groupes = {"À relire": [], "Service proposé": [], "Traitées": []}
    for d in demandes:
        groupe = "Traitées" if d["id"] in decisions else "Service proposé" if reponses[d["id"]].service else "À relire"
        groupes[groupe].append(ligne(d, reponses[d["id"]], decisions.get(d["id"]), ouverte))
    return "".join(f"<h2>{nom}<span>{len(lignes)}</span></h2><ul>{''.join(lignes)}</ul>" for nom, lignes in groupes.items() if lignes)


def message(d):
    # escape() : ce qu'un client écrit s'affiche comme du texte, jamais comme du HTML.
    corps = "".join(f"<p>{escape(p).replace(chr(10), '<br>')}</p>" for p in d["texte"].split("\n\n"))
    meta = {"De": f"{d['personne']}, {d['societe']}", "Compte client": d["client"], "Reçue par": d["canal"], "Heure": d["heure"]}
    return f'<h1>{escape(d["objet"])}</h1><dl class="meta">' + "".join(f"<dt>{k}</dt><dd>{escape(v)}</dd>" for k, v in meta.items()) + f'</dl><div class="corps">{corps}</div>'


def decision(d, reponse, choix, trace):
    if choix:
        titre, verdict = "Décision" if choix == "hors" else "Service retenu", NOMS[choix]
        if choix == "hors":
            suite = "La demande sort de la file. Elle ne concerne aucun des six services."
        elif not reponse.service:
            suite = "La demande était à relire. Vous avez choisi son service."
        else:
            suite = "La proposition est validée." if choix == reponse.service else f"Aiguillage proposait {NOMS[reponse.service]}. Vous l’avez corrigé."
        haut = f'<h2>{titre}</h2><p class="verdict">{verdict}</p><div class="regle"><p>{suite}</p></div>'
    elif reponse.service:
        nom = NOMS[reponse.service]
        haut = f'<h2>Proposition</h2><p class="verdict">{nom}</p><div class="regle"><p><b>Règle appliquée :</b> le score de {nom} passe le seuil.</p><p>Aiguillage propose. Rien n’est décidé sans vous.</p></div>'
        haut += bouton("bt fort valider", "choisir", reponse.service, f"{icone('coche')}Valider {nom}")
    else:
        haut = f'<h2>Proposition</h2><p class="verdict relire">{icone("oeil")}À relire</p><div class="regle"><p><b>Règle appliquée :</b> {MOTIFS[reponse.motif]}</p>'
        haut += f"<p>Les deux services les plus proches sont {NOMS[reponse.proches[0]]} et {NOMS[reponse.proches[1]]}.</p></div>" if reponse.proches else "</div>"
    invite = "Changer de service" if choix else "Ou corriger" if reponse.service else "Choisir le service"

    def mot(service):
        if choix:
            return "Retenu" if service == choix else ""
        return "Proposé" if service == reponse.service else "Proche" if service in reponse.proches else ""

    liste = "".join("<li>" + bouton("", "choisir", s, f"<span><b>{n}</b><small>{t}</small></span><em>{mot(s)}</em>", s == choix) + "</li>" for s, (n, t) in SERVICES.items())
    bas = "" if reponse.service else bouton("bt hors", "choisir", "hors", f"{icone('croix')}Hors sujet", choix == "hors")
    return f'{haut}<p class="choix-t">{invite}</p><ul class="choix">{liste}</ul>{bas}<div class="trace">{trace}</div>'


def dernieres(lignes):
    """Les dernières décisions : [(heure, société, service proposé ou None, service décidé)]."""
    if not lignes:
        return ""
    html = ""
    for heure, societe, proposition, choix in lignes:
        avant = f"<s>{NOMS[proposition]}</s>{icone('fleche')}" if proposition and proposition != choix else ""
        html += f'<li><span>{heure}</span><span class="coupe">{escape(societe)}</span><span>{avant}{NOMS[choix]}</span></li>'
    return f'<h3>Dernières décisions</h3><ul class="derniers">{html}</ul>'


def dessiner(demandes, reponses, decisions, ouverte, trace=""):
    """L'écran complet : la file, le message ouvert, la décision."""
    d = next(x for x in demandes if x["id"] == ouverte)
    return f"""<header class="tete"><div class="marque">{LOGO}Ostremont</div><div class="outil">Aiguillage</div><div class="poste"><span><b>Thaïs</b>, service client</span></div></header>
<main class="plan"><section class="file">{file(demandes, reponses, decisions, ouverte)}</section><article class="message">{message(d)}</article><aside class="decision">{decision(d, reponses[ouverte], decisions.get(ouverte), trace)}</aside></main>"""
