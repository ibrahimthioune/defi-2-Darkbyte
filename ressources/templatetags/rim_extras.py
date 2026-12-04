"""Filtres de template RIM RESSOURCES (vanilla Django, sans dépendance)."""
from django import template

from ressources import data

register = template.Library()

_SECTEUR_LABELS = {s["id"]: s["label"] for s in data.SECTEURS}


@register.filter
def sector_label(value):
    """Libellé humain d'un secteur."""
    return _SECTEUR_LABELS.get(value, value)
