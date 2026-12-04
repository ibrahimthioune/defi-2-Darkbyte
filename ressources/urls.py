"""Routes de l'application ressources."""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("accueil/", views.accueil, name="accueil"),
    path("mines/", views.mines, name="mines"),
    path("agriculture/", views.agriculture, name="agriculture"),
    path("ressource/<slug:slug>/", views.detail_ressource, name="detail_ressource"),
    path("recherche/", views.recherche, name="recherche"),
    path("geographie/", views.geographie, name="geographie"),
    path("chiffres-cles/", views.chiffres_cles, name="chiffres_cles"),
    path("a-propos/", views.apropos, name="apropos"),
]
