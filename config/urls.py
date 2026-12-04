"""Configuration des URL racines de RIM RESSOURCES."""
from django.urls import include, path

urlpatterns = [
    path('', include('ressources.urls')),
]

# Gestion professionnelle des erreurs.
handler404 = 'ressources.views.page_non_trouvee'
handler500 = 'ressources.views.erreur_serveur'
