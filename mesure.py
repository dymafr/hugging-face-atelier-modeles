"""Compter les bonnes réponses, service par service."""
from collections import Counter


def matrice(vrais, dits):
    """Combien de fois chaque couple (vrai service, réponse) revient."""
    return Counter(zip(vrais, dits))


def rappel(cases, service):
    """Parmi les demandes de ce service, la part retrouvée."""
    total = sum(n for (vrai, _), n in cases.items() if vrai == service)
    return cases[service, service] / total if total else 0.0


def precision(cases, service):
    """Parmi les réponses qui donnent ce service, la part juste."""
    total = sum(n for (_, dit), n in cases.items() if dit == service)
    return cases[service, service] / total if total else 0.0
