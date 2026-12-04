# RIM RESSOURCES

**Découvrez les richesses de la Mauritanie.**

Site web **Django** (backend) + **templates Django** (frontend) + **HTML5** + **Tailwind CSS** +
**JavaScript vanilla**, présentant les **ressources minières et agricoles de la Mauritanie**, leur
**localisation** et leur **importance économique**, à travers des **fiches documentées** et une identité
visuelle issue **exclusivement** du **pack Brandak** officiel.

Défi **Brandak** de la **Nuit de l'Info**. Pack : `https://www.brandak.app/fr/p/chl4UMzBx3zw?sample=n2i`.
Voir **[BRANDAK.md](BRANDAK.md)** pour l'inventaire Brandak, les choix graphiques, l'honnêteté sur ce
qui a été vérifié, et le **détournement** réalisé.

---

## 1. Pages

| Page | Route | Template |
|---|---|---|
| Écran d'entrée | `/` | `landing.html` |
| Accueil / exploration | `/accueil/` | `accueil.html` |
| Ressources minières | `/mines/` | `mines.html` |
| Ressources agricoles | `/agriculture/` | `agriculture.html` |
| Fiche détaillée | `/ressource/<slug>/` | `detail_ressource.html` (réutilisable) |
| Recherche | `/recherche/` | `recherche.html` |
| Géographie | `/geographie/` | `geographie.html` |
| Chiffres clés | `/chiffres-cles/` | `chiffres_cles.html` |
| À propos | `/a-propos/` | `apropos.html` |
| Erreur 404 / 500 | — | `404.html` / `500.html` |

Toutes les pages **étendent `base.html`** (`{% extends %}`), utilisent **`{% block %}`** et
**`{% include %}`** (`templates/partials/…`).

### Ressources minières (fiches documentées)
Fer · Or · Cuivre · Gypse · **Sel** (autre ressource confirmée par sources fiables).
Chaque fiche : nom, description, localisation, caractéristiques, utilisations, importance économique,
**sources documentaires**, ressources similaires. Les images ne sont pas affichées dans l'interface.

### Ressources agricoles (fiches documentées)
Riz · Dattes · Mil · Sorgho · Maïs · Blé · Légumes · Cultures maraîchères · **Niébé** · **Gomme arabique** · **Palmeraies de l'Adrar**.
Acteurs ajoutés : **SONADER**, **CNRADA**, coopératives, producteurs.
Chaque fiche : nom, description, localisation, **conditions de production documentées**, utilisations,
importance économique + alimentaire, **sources**, ressources similaires.

L'écran d'entrée utilise la photo du train mauritanien en arrière-plan et le visuel du bouton Brandak
« Continuer ». Les pages d'information et les fiches restent sans images.

## 2. Recherche & interactions (JavaScript vanilla, sans framework)
- **Barre de recherche** (navbar + hero + page Recherche), **recherche par nom**.
- **Filtre par secteur** (tous les secteurs : Mines, Agriculture, Élevage, Pêche & océan, Hydrocarbures, Eau, Énergies renouvelables).
- Filtrage **côté client** sur les listings + **rendu serveur** + **fallback sans JS**.
- **Cartes cliquables**, liens entre pages, boutons fonctionnels, **menu responsive mobile**, onglets du détournement.
- Sources : `static/js/main.js`, `static/js/filtres.js`, `static/js/detournement.js`.

## 3. Sources documentaires & honnêteté
**Aucun chiffre inventé.** Chaque ressource porte ses sources. Page **Chiffres clés** : statistiques
**vérifiées**, chacune avec **source + année** (Banque mondiale API, SNIM rapport 2024, USGS…).
Sources prioritaires : **SNIM**, **FAO Mauritanie**, **ONS**, **Banque mondiale**, **ITIE**.
Ce qui est incertain/indisponible est signalé. Voir `/a-propos/#limites`. Données : `ressources/data.py`
(aucune base de données métier).

## 4. Architecture
```
rim_ressources/            (ici : racine du dépôt `defi-2-Darkbyte`)
├── manage.py
├── config/                settings.py · urls.py · wsgi.py · asgi.py
├── ressources/            app Django : views.py · urls.py · data.py · apps.py · tests.py
├── templates/             base.html · landing.html · accueil.html · mines.html · agriculture.html ·
│                          detail_ressource.html · recherche.html · geographie.html ·
│                          chiffres_cles.html · apropos.html · 404.html · 500.html
│   └── partials/          _navbar · _footer · _ressource_card · _ressource_grid · _chiffre_card · _detournement
├── static/
│   ├── css/               input.css → output.css (Tailwind généré, sans CDN)
│   ├── js/                main.js · filtres.js · detournement.js
│   └── brandak/images/    200 originaux Pack Brandak (+ icons/ illustrations/ autres_ressources/ vides)
├── tailwind.config.js
├── package.json
├── requirements.txt
├── BRANDAK.md
└── README.md
```
- **Aucune base de données métier** (contenu Python). **Aucune authentification**, **aucun espace admin personnalisé**.

> **Mise à jour ciblée** : **47 ressources** sans doublon. Catégories étendues (Élevage · Pêche & océan · Hydrocarbures · Eau · Énergies renouvelables) **sans refonte** ni nouvelle page ; accessibles via Recherche + fiches + filtre secteur. **Rien n'est inventé** ; statut + acteurs + sources + année. Seul l'écran d'entrée affiche des images : photo du train en fond et bouton Brandak « Continuer » ; les autres pages restent textuelles.
- **Pas de Bootstrap / React / Angular / Vue** / framework frontend. **Pas de CDN**. **Pas de ressource graphique externe.**
- **Erreurs 404/500** gérées (`handler404`, `handler500`).

## 5. Prérequis
- Python 3.12+ (testé 3.13), **Django 6**, Node 18+ + npm (pour Tailwind). 

## 6. Installation locale
```bash
python -m venv .venv
# Windows : .venv\Scripts\activate   |  macOS/Linux : source .venv/bin/activate
python -m pip install -r requirements.txt
npm install
```

## 7. Compilation Tailwind CSS (locale, sans CDN)
```bash
npm run build          # production (minifié) → static/css/output.css
npm run build:dev      # non minifié
npm run watch          # reconstruction à la volée pendant le dev
```
`tailwind.config.js` scanne `templates/**/*.html`, `ressources/**/*.py`, `static/js/**/*.js`.
**La CSS production est versionnée** (`static/css/output.css`) ; reconstruire avant déploiement.

## 8. Lancement local
```bash
npm run build                          # générer le CSS
python manage.py check
python manage.py test                  # 20 tests
python manage.py runserver             # http://127.0.0.1:8000
```

## 9. Déploiement (prêt)
1. `pip install -r requirements.txt` (+ `pip install gunicorn` recommandé) ; `npm ci && npm run build`.
2. **Variables d'environnement** :
   - `SECRET_KEY=…` (obligatoire en prod, secret)
   - `DJANGO_DEBUG=False`
   - `ALLOWED_HOSTS=votre-domaine.fr,www.votre-domaine.fr`
   - `CSRF_TRUSTED_ORIGINS=https://votre-domaine.fr`
3. `python manage.py collectstatic --noinput` → `staticfiles/`.
4. **Fichiers statiques** : **WhiteNoise** (`whitenoise.middleware.WhiteNoiseMiddleware`,
   `CompressedManifestStaticFilesStorage`) en prod ; `STATIC_ROOT=staticfiles`, `STATIC_URL=static/`.
   Pas besoin de serveur statique séparé. Le CSS final **ne dépend pas d'un CDN**.
5. Servir avec un serveur WSGI : `gunicorn config.wsgi:application`.
6. Aucune migration métier requise (pas de base métier) ; `python manage.py migrate` inoffensif.

## 10. Tests & qualité
```bash
python manage.py test        # routes, 404, recherche, filtres, sources/années, détournement, héritage
python manage.py check
```
Vérifié : toutes les routes, liens/boutons, recherche, filtre secteur, responsive (Tailwind), compilation
Tailwind, `collectstatic`, `DEBUG=False`. **CSS sans URL externe**. **Aucune statistique fictive.**

## 11. Responsive
Tailwind : grilles `sm/md/lg`, menu mobile, conteneurs. Testé conceptuellement
grand écran / portable / tablette / smartphone. (Limite de cet environnement : pas de navigateur visuel.)

## 12. Note Brandak
Voir **[BRANDAK.md](BRANDAK.md)** : pack examiné en profondeur **programmatiquement**, **200 originaux**
non retouchés, palette vérifiée, inventaire, mapping, **détournement**. Honnêteté : **pas d'entrée image**
→ pas d'inspection visuelle pixel-à-pixel ; **police exacte non vérifiée** ; usage original des modèles
non confirmé ; captures bienvenues. **Rien n'est inventé.**
