"""
Vues Django de RIM RESSOURCES.

Rendu côté serveur avec le moteur de templates Django. Aucune base de
données métier : les données documentées proviennent de ressources.data.
Gestion correcte des erreurs 404 / 500.
"""
from django.http import Http404
from django.shortcuts import render

from . import data

SITE_CONTEXT = {"site": data.SITE, "secteurs": data.SECTEURS}


def _ctx(**extra):
    context = dict(SITE_CONTEXT)
    context.update(extra)
    return context


def _similar(ressource, limit=4):
    """Ressources similaires : même secteur, puis même région, hors soi-même."""
    same_sector = [
        r for r in data.RESSOURCES
        if r["sector"] == ressource["sector"] and r["slug"] != ressource["slug"]
    ]
    regions = set(ressource.get("regions", []))
    same_region = [r for r in same_sector if regions & set(r.get("regions", []))]
    ordered = same_region + [r for r in same_sector if r not in same_region]
    return ordered[:limit]


def landing(request):
    """Page d'entrée visuelle avec accès vers le site documentaire."""
    return render(request, "landing.html", _ctx())


def accueil(request):
    """Page d'accueil."""
    featured = data.MINERAL_RESOURCES[:3] + data.AGRICULTURAL_RESOURCES[:3]
    return render(
        request,
        "accueil.html",
        _ctx(
            featured=featured,
            chiffres=data.CHIFFRES_ACCUEIL,
            secteurs=data.SECTEURS,
            nb_mines=len(data.MINERAL_RESOURCES),
            nb_agriculture=len(data.AGRICULTURAL_RESOURCES),
            detournement=data.RESSOURCES_BY_SLUG["fer"],
        ),
    )


def mines(request):
    """Ressources minières."""
    return render(
        request,
        "mines.html",
        _ctx(ressources=data.MINERAL_RESOURCES, sector=data.SECTEUR_MINES),
    )


def agriculture(request):
    """Ressources agricoles et autres ressources naturelles."""
    return render(
        request,
        "agriculture.html",
        _ctx(
            ressources=[
                ressource for ressource in data.RESSOURCES
                if ressource["sector"] != data.SECTEUR_MINES
            ],
        ),
    )


def detail_ressource(request, slug):
    """Fiche détaillée d'une ressource (template réutilisable)."""
    ressource = data.RESSOURCES_BY_SLUG.get(slug)
    if ressource is None:
        raise Http404(f"Ressource inconnue : {slug}")
    return render(
        request,
        "detail_ressource.html",
        _ctx(ressource=ressource, similaires=_similar(ressource)),
    )


def recherche(request):
    """Recherche : rendu serveur initial + filtrage côté client (JS)."""
    query = request.GET.get("q", "").strip()
    sector = request.GET.get("sector", "").strip()
    results = _search(query, sector)
    return render(
        request,
        "recherche.html",
        _ctx(query=query, sector=sector, results=results, total=len(data.RESSOURCES)),
    )


def _norm(text):
    """Minuscule + suppression des accents (miroir de la logique JS norm)."""
    import unicodedata
    return "".join(
        ch for ch in unicodedata.normalize("NFD", (text or "").casefold())
        if unicodedata.category(ch) != "Mn"
    )


def _search(query, sector):
    """Recherche par nom + filtre par secteur (miroir de la logique JS)."""
    q = _norm(query).strip()
    out = []
    for r in data.RESSOURCES:
        if sector and r["sector"] != sector:
            continue
        haystack = _norm(
            " ".join([r["name"], r["summary"], " ".join(r.get("keywords", []))])
        )
        if q and q not in haystack:
            continue
        out.append(r)
    return out


def geographie(request):
    """Zones minières et agricoles, régions."""
    by_slug = data.RESSOURCES_BY_SLUG
    zones = []
    for zone in data.ZONES:
        resolues = [by_slug[s] for s in zone.get("resources", []) if s in by_slug]
        photo = next((ressource for ressource in resolues if ressource.get("image")), None)
        zones.append(
            {
                **zone,
                "ressources_resolues": resolues,
                "image": photo["image"] if photo else None,
                "image_alt": photo["image_alt"] if photo else "",
            }
        )
    return render(
        request,
        "geographie.html",
        _ctx(zones=zones, regions=data.REGIONS),
    )


def chiffres_cles(request):
    """Statistiques vérifiées avec source et année."""
    groupes = [
        ("mines", "Secteur minier", [c for c in data.CHIFFRES_CLES if c["sector"] == "mines"]),
        ("agriculture", "Secteur agricole", [c for c in data.CHIFFRES_CLES if c["sector"] == "agriculture"]),
        ("economie", "Exportations & importance économique", [c for c in data.CHIFFRES_CLES if c["sector"] == "economie"]),
    ]
    return render(
        request,
        "chiffres_cles.html",
        _ctx(groupes=groupes, nb_chiffres=len(data.CHIFFRES_CLES)),
    )


def apropos(request):
    """À propos : projet, mission, objectifs, sources, limites."""
    return render(request, "apropos.html", _ctx(apropos=data.APROPOS, sources=data.SOURCES_GENERALES))


def page_non_trouvee(request, exception=None):
    """Erreur 404 professionnelle."""
    return render(request, "404.html", _ctx(), status=404)


def erreur_serveur(request):
    """Erreur 500 professionnelle."""
    return render(request, "500.html", _ctx(), status=500)
