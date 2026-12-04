# Note explicative — Identité graphique Brandak (pack officiel)

> Pack officiel : **https://www.brandak.app/fr/p/chl4UMzBx3zw?sample=n2i**
> Défi Brandak de la Nuit de l'Info. Projet : **RIM RESSOURCES**.

> **État actuel de l'application :** l'écran d'entrée à `/` affiche la photo du train mauritanien en arrière-plan et le visuel Brandak « Continuer » comme lien vers `/accueil/`. Les autres pages, fiches, la navigation et le pied de page restent sans images; aucun favicon ou aperçu social image n'est défini. Les mappings ci-dessous décrivent les usages précédents des assets et ne reflètent plus le rendu actuel. Le bouton constitue une intégration visible du pack; le détournement du fer reste textuel et ne réutilise plus une image du pack.

## 1. Ce que j'ai réellement pu vérifier (et ce que je n'ai PAS pu vérifier)

**Honnêteté impérative.** Je ne prétends pas avoir « regardé » chaque modèle.

### Vérifié programmatiquement (reproductible)
- **Accès réel au pack** : la page répond (app Next.js), et surtout les assets sont servis à
  `https://www.brandak.app/i/chl4UMzBx3zw/{N}.png?scale=1&lang=fr&sample=n2i`.
- **Nombre exact d'assets** : **200** (indices `1..200` ; `N=99999` → **HTTP 404**, dichotomie sur la
  borne). Chaque asset a été **téléchargé en haute résolution** (`scale=1`).
- **Format** : tous **PNG**, tous avec canal **alpha**, **aucune métadonnée** PNG (pas d'alt, pas de
  nom de calque, pas de police embarquée). **Aucun asset transparent autonome** (pas d'icône/illustration
  détachée) : les 200 sont des **modèles plein-canvas**.
- **Dimensions réelles** (min→max) : largeur 660→1920, hauteur 360→2796. Répartition la plus fréquente :
  `1080×1080` (70), `1080×1350` (48), `1080×1920` (19), `1920×1080` (17), `1200×360` (11),
  `1200×630` (10), `1240×1754` (5), `1050×1480` (5), `1000×1410` (3), `1500×500` (2), …
- **Palette extraite numériquement** (histogramme de pixels sur les 200 images, alpha pris en compte) —
  voir §3.
- **Aucune ressource externe** : pas de police, pas d'icône, pas d'illustration séparée dans le pack ;
  rien n'a été ajouté depuis l'extérieur.

### NON vérifié (et donc NON affirmé)
- **Ce modèle ne peut pas traiter les images en entrée** dans cet environnement : je **n'ai pas pu
  inspecter visuellement** la composition, le texte incrusté, ni l'usage *initialement* prévu de chaque
  modèle. Je ne le prétends pas.
- **Police exacte du pack** : aucun fichier de police ni métadonnée ; la police incrustée dans les PNG
  ne peut être identifiée sans inspection visuelle. **Aucune police inventée** (voir §4).
- **Sens/usage original** de chaque modèle : déduit par format, non confirmé visuellement.

> Si vous pouvez **fournir des captures d'écran** ou les **fichiers sources** du pack (ou un accès au
> téléchargement Brandak), je peux affiner le mapping asset→usage et la police à la lettre. Les originaux
> téléchargés sont conservés sans retouche dans `static/brandak/images/`.

## 2. Inventaire des ressources disponibles

**200 assets originaux**, conservés **sans modification** : `static/brandak/images/001.png … 200.png`.
Aucune ressource externe n'est mélangée. Classification technique (non visuelle) :

| Catégorie | Contenu |
|---|---|
| `static/brandak/images/` | **200** modèles PNG plein-canvas originals du pack. |
| `static/brandak/icons/` | **Vide** : aucun fichier icône séparé vérifié dans le pack. Rien inventé, aucune icône externe importée. (Le seul glyphe dessiné est une **hamburger menu inline SVG** fonctionnel, pas une icône d'identité remplaçant un élément du pack.) |
| `static/brandak/illustrations/` | **Vide** : aucune illustration détachée vérifiée ; rien généré, rien importé. |
| `static/brandak/autres_ressources/` | **Vide** : aucune autre ressource séparée vérifiée. |

**Rien n'est généré par IA, rien n'est recopié d'un site externe, aucune identité visuelle tierce n'est
mélangée.** Tailwind ne sert qu'à **reproduire techniquement** les compositions Brandak et à les adapter
au contenu mauritanien, **sans inventer** une identité.

## 3. Choix graphiques (couleurs vérifiées numériquement)

Palette extraite des pixels des 200 originaux (aucune couleur inventée), mappée dans `tailwind.config.js`
sous `theme.extend.colors.rim.*` :

| Token Tailwind | Hex | Origine vérifiée |
|---|---|---|
| `rim-navy` | `#152751` | **navy dominant** (pixel saturé le plus fréquent) |
| `rim-navy-dark` | `#0b1e4a` | variante navy plus sombre (présente) |
| `rim-navy-deep` | `#0c1e4a` | variante navy (présente) |
| `rim-paper` | `#f0f0f0` | **fond clair dominant** |
| `rim-surface` | `#ffffff` | blanc |
| `rim-muted` | `#e0e0e0` | gris clair (présent) |
| `rim-muted-strong` | `#d0d0e0` | gris/bleu clair (présent) |
| `rim-ink` | `#000000` | noir (présent) |
| `rim-gold` | `#e0c030` | accent or (présent, clairsemé) |
| `rim-green` | `#30c080` | accent vert (présent, clairsemé) |
| `rim-violet` | `#9090c0` | accent violet-gris (présent, clairsemé) |

Autres teintes navy/gris présentes (non mappées, documentées) : `#102050`, `#102040`, `#203050`, `#304060`,
`#001040`, `#002040`, `#203060`, `#506080`, `#0b1e4a`, `#11234e`, `#12244f`, `#132550`, `#21325a`, `#b0b0c0`,
`#c0d0d0`, `#a0a0b0`, `#d0e0e0`, `#e0e0f0`, `#312800`, `#e0c020`, `#7070b0`, `#8080c0`, `#9090c0`.
Identité sobre : **navy sur papier**, gris, accents très clairsemés. **Aucune couleur hors pack.**

## 4. Typographie

Aucun fichier de police ni métadonnée dans le pack ; police incrustée dans les PNG non identifiable sans
inspection visuelle. **Aucune police inventée ni téléchargée** (et pas de CDN). Pile **système neutre**
(`ui-sans-serif, system-ui, …`) en attendant confirmation. (La page Brandak charge lui-même des Google
Fonts pour son UI ; ce ne sont pas des polices de marque du pack vérifiées, et un CDN est proscrit.)

## 5. Utilisation antérieure des ressources (mapping historique)

- **Favicon + logo + pied de page + détournement** : `001.png` (original).
- **Hero** : fond `070.png`, vignettes `038`, `093`, `020`, `054`.
- **Secteurs** : `099.png` (mines), `082.png` (agriculture).
- **Découvrir la Mauritanie** : `098.png`.
- **Fiches ressources** (image principale, originale non retouchée, légende honnête « visuel Brandak,
  pas une photo de la ressource ») :
  - Mines : Fer `001`, Or `038`, Cuivre `070`, Gypse `093`, Sel `098`.
  - Agriculture : Riz `008`, Dattes `020`, Mil `054`, Sorgho `078`, Maïs `059`, Blé `082`, Légumes `027`,
    Cultures maraîchères `065`.
- **Formes/composants** : cartes, boutons, badges, grilles reproduites en Tailwind **selon la palette
  Brandak** ; pas de forme externe.

**Note d'honnêteté sur les images de ressources** : faute de pouvoir vérifier visuellement quel modèle du
pack représente quoi, un visuel **original du pack** est réutilisé tel quel pour les ressources existantes
et **clairement décrit comme un visuel Brandak, pas une photographie**.

**Mise à jour ciblée — images :** pour les **nouvelles ressources**, **aucune image n'est téléchargée ni
générée** ; `image` est `null` et un **emplacement réservé** (« Image à ajouter / photographie mauritanienne
à venir ») est rendu dans la carte + la fiche. Les images déjà présentes sont **conservées**. **Rien n'est
ajouté** au pack ; **aucune ressource graphique externe**.

## 6. Détournement du design (état actuel)

La section `#detournement` de la page d'accueil (`templates/partials/_detournement.html`) est textuelle.

- La palette navy/or et la composition de carte servent de support à une fiche interactive du fer.
- Les données incluent la localisation, les caractéristiques, les utilisations et l'importance économique,
  avec onglets vanilla JS accessibles au clavier et lien vers la fiche détaillée.
- Le bouton Brandak est employé pour son usage naturel (continuer la navigation), pas détourné. L'adaptation textuelle du fer ne satisfait donc pas, à elle seule, le critère de détournement d'un design du pack visible dans l'application.

## 7. Conformité

- **Exclusivement** ressources du pack Brandak officiel ; **aucun** template externe (Pinterest/Dribbble/
  Behance), **aucune** icône externe, **aucune** illustration IA, **aucune** identité tierce, **pas de
  mélange** de plusieurs identités.
- **Pas de CDN** pour le CSS final : Tailwind compilé localement → `static/css/output.css` ; assets
  servis en statique Django (WhiteNoise en production).
- **Adaptation au contenu mauritanien** sans trahir l'identité.
