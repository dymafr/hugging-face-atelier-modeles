"""Classer sans modèle, avec des listes de mots."""
MOTS = [
    ("facture", ["factur", "avoir", "virement", "tva", "rembours", "échéance", "règlement", "payé", "duplicata"]),
    ("garantie", ["garanti", "panne", "défectueu", "échange", "fuit"]),
    ("livraison", ["livr", "colis", "transporteur", "reçu", "palette", "chauffeur"]),
    ("compte", ["compte", "accès", "mot de passe", "adresse", "contact", "connex"]),
    ("commande", ["command", "devis", "annul", "stock", "ajouter"]),
]


def classer_par_mots(demande):
    """La première liste qui contient un mot du message décide, sinon « technique »."""
    texte = demande.lower()
    for service, mots in MOTS:
        if any(mot in texte for mot in mots):
            return service
    return "technique"
