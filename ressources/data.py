"""
Données documentées de RIM RESSOURCES.

Aucune base de données métier : le contenu est organisé ici en structures
Python et transmis aux templates Django.

PRINCIPE D'HONNÊTETÉ : aucun chiffre inventé. Chaque ressource porte ses
sources documentaires. Les caractéristiques qualitatives décrivent ce qui
est documenté ; ce qui est incertain ou indisponible est explicitement
signalé. Les statistiques vérifiées (page « Chiffres clés ») affichent
leur source et leur année de référence.

IMAGES DE RESSOURCES : seules les photographies explicitement associées
à une ressource dans le champ `image` sont affichées. Les emplacements
sans photo restent vides ; aucun visuel Brandak ne sert de photo produit.
"""

# ---------------------------------------------------------------------------
# Sources documentaires (sources prioritaires demandées + sources officielles)
# ---------------------------------------------------------------------------

SNIM = {
    "label": "SNIM – Société nationale industrielle et minière",
    "url": "https://www.snim.com/",
    "note": "Source minière nationale (faits techniques, rapports d'activité).",
}
FAO_MR = {
    "label": "FAO Mauritanie – Organisation des Nations Unies pour l'alimentation et l'agriculture",
    "url": "https://www.fao.org/mauritania/",
    "note": "Productions et conditions agricoles.",
}
FAOSTAT = {
    "label": "FAOStat – Base de données FAO",
    "url": "https://www.fao.org/faostat/",
    "note": "Production agricole par pays et par produit.",
}
ONS = {
    "label": "ONS – Office National de la Statistique de Mauritanie",
    "url": "https://www.ons.mr/",
    "note": "Statistiques nationales officielles.",
}
WB = {
    "label": "Banque mondiale – Mauritanie",
    "url": "https://www.worldbank.org/en/country/mauritania",
    "note": "Indicateurs macroéconomiques et sectoriels (API publique).",
}
EITI = {
    "label": "ITIE – Initiative pour la transparence des industries extractives",
    "url": "https://www.eiti.org/",
    "note": "Transparence des revenus du secteur extractif.",
}
USGS = {
    "label": "USGS – Mineral Commodity Summaries",
    "url": "https://www.usgs.gov/centers/national-minerals-information-center/mauritania",
    "note": "Statistiques minières internationales.",
}
SNIM_RAPPORT_2024 = {
    "label": "SNIM – Rapport d'activité annuel 2024",
    "url": "https://www.snim.com/sites/default/files/SNIM_Rapport_activite2024_Ang.pdf",
    "note": "Rapport annuel officiel SNIM 2024.",
    "year": "2024",
}
OMVS = {
    "label": "OMVS – Organisation pour la mise en valeur du fleuve Sénégal",
    "url": "https://www.omvs.org/",
    "note": "Vallée du Sénégal, périmètres irrigués.",
}
SMB = {
    "label": "SMB – Société Mauritanienne des Barrages",
    "url": "https://www.smb.mr/",
    "note": "Barrages et périmètres irrigués de la vallée du Sénégal.",
}

# --- Sources complémentaires (ajouts ciblés) ------------------------------
APIM = {
    "label": "APIM – Agence mauritanienne de promotion des investissements",
    "url": "https://apim.gov.mr/",
    "note": "Fiches d'investissement, ressources, secteurs.",
}
IAEA = {
    "label": "IAEA – Agence internationale de l'énergie atomique",
    "url": "https://inis.iaea.org/",
    "note": "Occurrences et ressources uranium.",
}
MCM_FQ = {
    "label": "MCM – Mauritanian Copper Mines (First Quantum Minerals)",
    "url": "https://www.first-quantum.com/",
    "note": "Exploitant du gisement cuprifère Guelb Moghrein (Akjoujt).",
}
TASIAST_KINROSS = {
    "label": "Tasiast Mauritanie (Kinross Gold)",
    "url": "https://www.kinross.com/",
    "note": "Mine d'or Tasiast, région d'Inchiri.",
}
SONADER = {
    "label": "SONADER – Société nationale pour le développement rural",
    "url": "https://www.sonader.mr/",
    "note": "Développement rural, conseil, périmètres irrigués.",
}
CNRADA = {
    "label": "CNRADA – Centre national de recherches agricoles",
    "url": "https://www.cnrada.org/",
    "note": "Recherche agronomique, semences, variétés.",
}
IMROP = {
    "label": "IMROP – Institut mauritanien de recherche océanographique et des pêches",
    "url": "https://www.imrop.mr/",
    "note": "Autorité scientifique des pêches ; suivi des ressources.",
}
PNBA = {
    "label": "Parc national du Banc d'Arguin (PNBA)",
    "url": "https://www.pnba.mr/",
    "note": "Parc UNESCO + Ramsar ; pêche artisanale des Imraguen.",
}
SMH = {
    "label": "SMH – Société mauritanienne des hydrocarbures",
    "url": "https://www.smh.mr/",
    "note": "Compagnie nationale pétrole/gaz de Mauritanie.",
}
BP = {"label": "bp", "url": "https://www.bp.com/", "note": "Opérateur GTA."}
KOSMOS = {"label": "Kosmos Energy", "url": "https://www.kosmosenergy.com/", "note": "Partenaire GTA."}
PETROSEN = {
    "label": "PETROSEN (filiale sénégalaise)",
    "url": "https://www.petrosen.sn/",
    "note": "Partenaire sénégalais du projet GTA.",
}
SOMELEC = {"label": "SOMELEC", "url": "https://www.somelec.mr/", "note": "Électricité mauritanienne."}
AFDB = {"label": "Banque africaine de développement (AfDB)", "url": "https://www.afdb.org/", "note": "Projets d'infrastructure."}
IEA = {"label": "IEA – Agence internationale de l'énergie", "url": "https://www.iea.org/", "note": "Renouvelables."}

SOURCES_GENERALES = [SNIM, FAO_MR, ONS, WB, EITI]

# ---------------------------------------------------------------------------
# Secteurs
# ---------------------------------------------------------------------------

SECTEUR_MINES = "mines"
SECTEUR_AGRICULTURE = "agriculture"
SECTEUR_ELEVAGE = "elevage"
SECTEUR_PECHE = "peche"
SECTEUR_HYDROCARBURES = "hydrocarbures"
SECTEUR_EAU = "eau"
SECTEUR_ENERGIES_RENOUVELABLES = "energies_renouvelables"

SECTEURS = [
    {"id": SECTEUR_MINES, "label": "Mines", "label_long": "Ressources minières"},
    {"id": SECTEUR_AGRICULTURE, "label": "Agriculture", "label_long": "Ressources agricoles"},
    {"id": SECTEUR_ELEVAGE, "label": "Élevage", "label_long": "Élevage"},
    {"id": SECTEUR_PECHE, "label": "Pêche & océan", "label_long": "Pêche et océan"},
    {"id": SECTEUR_HYDROCARBURES, "label": "Hydrocarbures", "label_long": "Hydrocarbures"},
    {"id": SECTEUR_EAU, "label": "Eau", "label_long": "Eau"},
    {"id": SECTEUR_ENERGIES_RENOUVELABLES, "label": "Énergies renouvelables", "label_long": "Énergies renouvelables"},
]

# ---------------------------------------------------------------------------
# RESSOURCES MINIÈRES
# (Fer, Or, Cuivre, Gypse + Sel confirmé par sources fiables)
# ---------------------------------------------------------------------------

MINERAL_RESOURCES = [
    {
        "slug": "fer",
        "name": "Fer",
        "sector": SECTEUR_MINES,
        "summary": "Principal produit d'exportation minier mauritanien, exploité par SNIM.",
        "description": (
            "Le fer (minerai de fer) est la première ressource minière de Mauritanie. "
            "Le minerai est extrait dans le nord du pays, principalement dans la région "
            "de Tiris Zemmour (sites de F'Dérik, Zouérat et mines associées : Guelb el "
            "Rhein, Kedia d'Idjil, M'Haoudat), enrichi puis acheminé vers le port de "
            "Nouadhibou pour l'exportation. SNIM, la société nationale industrielle et "
            "minière, exploite des minerais ferrugineux (hématite, magnétite) et est l'un "
            "des principaux producteurs mondiaux de minerai de fer."
        ),
        "location": {
            "region": "Tiris Zemmour",
            "zone": "Nord de la Mauritanie (F'Dérik, Zouérat)",
            "details": (
                "Gisements du « Guelb » nord-mauritanien ; chemin de fer reliant les mines "
                "à Nouadhibou ; port d'exportation à Nouadhibou."
            ),
            "coordinates_note": (
                "Coordonnées précises de chantier non reprises ici sans vérification ; "
                "voir sources officielles."
            ),
        },
        "regions": ["Tiris Zemmour", "Dakhlet Nouadhibou"],
        "caracteristiques": [
            "Minerai ferrugineux (hématite et magnétite selon SNIM).",
            "Hauts teneurs en fer documentées par SNIM ; teneur exacte variable selon chantier.",
            "Enrichissement / bénéficiation à la mine avant export.",
            "Acheminement par train puis port de Nouadhibou.",
            "Exploitation par SNIM (concession nationale).",
        ],
        "conditions_production": None,
        "uses": [
            "Sidérurgie et production d'acier.",
            "Industrie de la construction et du béton.",
            "Exportation vers les marchés internationaux.",
        ],
        "economic_importance": (
            "Premier produit d'exportation de Mauritanie et pilier du secteur minier. "
            "Contribue fortement aux recettes d'export et à la balance commerciale ; "
            "selon SNIM, le secteur pèse environ 9 % du PIB national. "
            "SNIM a vendu environ 14,2 millions de tonnes de minerai de fer en 2024 "
            "(record, rapport d'activité SNIM 2024) ; la Banque mondiale estime les "
            "parts de rentes minières dans le PIB à environ 9,6 % en 2021."
        ),
        "image": "images/ressources/fer-snim.jpg",
        "image_alt": "Mine à ciel ouvert de minerai de fer en Mauritanie.",
        "sources": [SNIM, SNIM_RAPPORT_2024, EITI, WB, USGS, ONS],
        "keywords": ["fer", "minerai", "snim", "sidérurgie", "zouerat", "fderik", "tiris zemmour", "nouadhibou"],
    },
    {
        "slug": "or",
        "name": "Or",
        "sector": SECTEUR_MINES,
        "summary": "Or de roche primaire et or artisanal, en croissance ; secteur émergent.",
        "description": (
            "La Mauritanie est un pays producteur d'or. L'or est extrait en mine industrielle "
            "(projets industriels et SNIM) et par un secteur artisanal et à petite échelle. "
            "Les principaux gisements industriels sont situés au nord et à l'ouest. La "
            "production a fortement progressé ces dernières années. La transparence et la "
            "formalisation du secteur artisanal sont un enjeu documenté (voir ITIE et "
            "initiatives de formalisation)."
        ),
        "location": {
            "region": "Inchiri / Adrar / Tiris Zemmour",
            "zone": "Ouest et nord-ouest (notamment Tasiast, Tioura)",
            "details": (
                "Projets industriels documentés (ex. Tasiast, Tioura) ; activité artisanale "
                "dans plusieurs régions. Voir sources officielles pour la localisation précise."
            ),
            "coordinates_note": "Localisation précise des chantiers : voir sources officielles.",
        },
        "regions": ["Inchiri", "Adrar", "Tiris Zemmour"],
        "caracteristiques": [
            "Or de roche primaire exploité en mine industrielle.",
            "Secteur artisanal et à petite échelle (orpaillage) à formaliser.",
            "Teneurs et volumes précis variables ; voir sources officielles.",
            "Production en hausse ces dernières années (tendance documentée).",
        ],
        "conditions_production": None,
        "uses": [
            "Bijouterie et orfèvrerie.",
            "Investissement (lingot, revenu de change).",
            "Exportation internationale.",
        ],
        "economic_importance": (
            "Contribution croissante aux revenus d'export et à la diversification du secteur "
            "minier. Le développement d'un secteur artisanal important souligne l'intérêt "
            "pour la formalisation et la transparence (ITIE). Chiffres de production précis "
            "non repris ici sans vérification ; voir sources."
        ),
        "image": "images/ressources/or-pepite.png",
        "image_alt": "Pépite d'or brut.",
        "sources": [SNIM, TASIAST_KINROSS, EITI, USGS, WB, ONS],
        "actors": ["SNIM", "Tasiast Mauritanie / Kinross", "Secteur artisanal (à formaliser)"],
        "keywords": ["or", "gold", "tasiast", "tioura", "orpaillage", "bijouterie", "inchiri", "adrar"],
    },
    {
        "slug": "cuivre",
        "name": "Cuivre",
        "sector": SECTEUR_MINES,
        "summary": "Cuivre exploité à Akjoujt (Inchiri) ; ressource confirmée.",
        "description": (
            "Le cuivre est une ressource minière confirmée de Mauritanie. Le principal "
            "gisement exploité est situé à Akjoujt, dans la région d'Inchiri. La société "
            "minière (historiquement SNIM, via la société des mines de cuivre) exploite des "
            "minerais cuprifères. La production exacte et l'intégration sidérurgique varient "
            "selon les périodes ; voir sources officielles."
        ),
        "location": {
            "region": "Inchiri",
            "zone": "Akjoujt",
            "details": "Gisements cuprifères d'Akjoujt ; voir sources officielles.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Inchiri"],
        "caracteristiques": [
            "Minerais cuprifères.",
            "Gisement principal à Akjoujt (Inchiri).",
            "Production historique ; volumes récents à vérifier auprès des sources officielles.",
        ],
        "conditions_production": None,
        "uses": [
            "Métallurgie et industrie électrique.",
            "Construction et tuyauterie.",
            "Exportation.",
        ],
        "economic_importance": (
            "Ressource minière confirmée contribuant à la diversification du secteur extractif. "
            "Importance économique historique et potentielle ; chiffres précis non inventés, "
            "voir sources officielles."
        ),
        "image": "images/ressources/cuivre.jpeg",
        "image_alt": "Site d'extraction artisanale du cuivre.",
        "sources": [SNIM, MCM_FQ, USGS, EITI, WB],
        "actors": ["SNIM", "MCM – Mauritanian Copper Mines / First Quantum", "Guelb Moghrein (Akjoujt)"],
        "keywords": ["cuivre", "copper", "akjoujt", "inchiri", "métallurgie"],
    },
    {
        "slug": "gypse",
        "name": "Gypse",
        "sector": SECTEUR_MINES,
        "summary": "Gypse exporté depuis Nouadhibou ; ressource industrielle confirmée.",
        "description": (
            "Le gypse est une ressource minière non métallique mauritanienne. Il est extrait "
            "et exporté (notamment depuis la zone de Nouadhibou / Bofal). Le gypse sert à la "
            "fabrication de plâtre, de plaques de plâtre et de ciment, et à des usages "
            "agricoles (amendement). Production et teneurs précises : voir sources officielles."
        ),
        "location": {
            "region": "Dakhlet Nouadhibou",
            "zone": "Nouadhibou (et environs, Bofal)",
            "details": "Gisements gypseux de la côte atlantique ; port d'exportation Nouadhibou.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Dakhlet Nouadhibou"],
        "caracteristiques": [
            "Sulfate de calcium.",
            "Exploitation et exportation par SNIM.",
            "Qualité industrielle variable selon chantier.",
        ],
        "conditions_production": None,
        "uses": [
            "Fabrication de plâtre et de plaques de plâtre.",
            "Ciment et matériaux de construction.",
            "Amendement agricole.",
            "Exportation.",
        ],
        "economic_importance": (
            "Ressource industrielle renouvelant une contribution aux exportations et à la "
            "production de matériaux de construction. Chiffres précis non inventés ; voir sources."
        ),
        "image": "images/ressources/gypse.jpg",
        "image_alt": "Échantillon de gypse brut.",
        "sources": [SNIM, USGS, EITI, WB],
        "keywords": ["gypse", "gypsum", "plâtre", "nouadhibou", "dakhlet", "construction"],
    },
    {
        "slug": "sel",
        "name": "Sel",
        "sector": SECTEUR_MINES,
        "summary": "Sel gemme exploité dans des salines ; ressource confirmée.",
        "description": (
            "Le sel est une ressource minière confirmée de Mauritanie. Il est produit dans "
            "des salines (notamment la zone d'Ijjafen et d'autres sites), exploité et "
            "exporté. Sources fiables recensent le sel parmi les principaux minéraux. "
            "Volumes précis : voir sources officielles."
        ),
        "location": {
            "region": "Tiris Zemmour / Inchiri",
            "zone": "Salines (notamment Ijjafen)",
            "details": "Sites de salines ; voir sources officielles pour la localisation exacte.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Tiris Zemmour", "Inchiri", "Dakhlet Nouadhibou"],
        "caracteristiques": [
            "Sel gemme / sel de saline.",
            "Exploitation en salines.",
            "Qualité et volumes : voir sources officielles.",
        ],
        "conditions_production": None,
        "uses": [
            "Alimentaire et industrie.",
            "Industrie chimique.",
            "Exportation.",
        ],
        "economic_importance": (
            "Ressource minière confirmée avec une contribution aux exportations. "
            "Chiffres précis non inventés ; voir sources officielles."
        ),
        "image": None,
        "sources": [SNIM, USGS, EITI],
        "keywords": ["sel", "salt", "salines", "ijjafen", "chimie"],
    },
    # --- Ajouts ciblés (mines manquantes), sans doublon ---
    {
        "slug": "phosphate",
        "name": "Phosphate",
        "sector": SECTEUR_MINES,
        "summary": "Réserves significatives ; projet MSP Bofal/Loubboïra ; non production à grande échelle confirmée.",
        "description": (
            "Le phosphate est une ressource minière non métallique dont la Mauritanie dispose de "
            "réserves significatives. Les gisements de Bofal et Loubboïra (région de Dakhlet "
            "Nouadhibou) sont développés par la société MSP (joint venture 80 % privé + 20 % État). "
            "Une phase 1 du projet Bofal est inaugurée en janvier 2026 (prévu ~1 Mt/an) ; la "
            "production à grande échelle n'est pas confirmée comme acquise dans les sources. "
            "Des phosphates ont aussi été signalés dans la vallée du Sénégal."
        ),
        "location": {
            "region": "Dakhlet Nouadhibou",
            "zone": "Bofal et Loubboïra (+ signalements vallée du Sénégal)",
            "details": "Projet MSP Bofal/Loubboïra.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Dakhlet Nouadhibou", "Brakna"],
        "caracteristiques": [
            "Phosphate roche.",
            "Réserves significatives (estimations variables selon source/année).",
            "Projet de développement industriel.",
        ],
        "conditions_production": None,
        "uses": ["Engrais phosphatés agricoles.", "Industrie chimique.", "Exportation."],
        "economic_importance": (
            "Potentiel de diversification et d'export ; projet à ne pas confondre avec une "
            "production établie. Chiffres non inventés ; voir sources + année."
        ),
        "etat_exploitation": "Réserves identifiées ; projet de développement (MSP Bofal/Loubboïra) ; phase 1 Bofal inaugurée janv. 2026 ; production à grande échelle non confirmée.",
        "actors": ["MSP (80 % privé + 20 % État)", "APIM"],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Phosphate.",
        "sources": [APIM, USGS, SNIM],
        "keywords": ["phosphate", "bofal", "loubboïra", "engrais", "msp"],
    },
    {
        "slug": "uranium",
        "name": "Uranium",
        "sector": SECTEUR_MINES,
        "summary": "80 occurrences connues ; jamais produit ; projet Tiris avancé non exploité.",
        "description": (
            "La Mauritanie compte 80 occurrences uranium connues, principalement dans le bouclier "
            "Rgueïbat (oriental). Elle n'a JAMAIS produit d'uranium. Le seul projet avancé est "
            "Tiris (far north-est), projet de surface, avec étude de faisabilité ; non encore "
            "exploité. Distinction stricte : identifié / en exploration / potentiel ≠ produit."
        ),
        "location": {
            "region": "Tiris Zemmour / bouclier Rgueïbat",
            "zone": "Nord-est ; projet Tiris",
            "details": "Occurrences surfaciques + encaissées.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Tiris Zemmour", "Adrar"],
        "caracteristiques": [
            "Occurrences uranium (surfaciques + encaissées).",
            "Non produit historiquement.",
            "Projet Tiris avancé, non encore en production.",
        ],
        "conditions_production": None,
        "uses": ["Énergie nucléaire (si développement futur)."],
        "economic_importance": (
            "Potentiel non encore exploité ; aucune production ni chiffre inventé. État juridique "
            "et projets à vérifier auprès des sources."
        ),
        "etat_exploitation": "Identifié / en exploration ; jamais produit ; projet Tiris avancé NON encore exploité.",
        "actors": ["Aura Energy (85 %) + État mauritanien (15 %) – projet Tiris", "APIM"],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Uranium.",
        "sources": [USGS, IAEA, APIM],
        "keywords": ["uranium", "tiris", "nucléaire", "reguibat", "exploration"],
    },
    {
        "slug": "quartz",
        "name": "Quartz",
        "sector": SECTEUR_MINES,
        "summary": "Quartz / silice haute pureté exploité ; ressources significatives.",
        "description": (
            "Le quartz (silice) est exploité en Mauritanie. Quartz Inc Mauritania S.A. produit "
            "blocs, grits, lumps, dalles et produits connexes depuis 2016. Des dépôts "
            "de quartz haute pureté (~99 % silicium) sont signalés. Ressources estimées variables ; "
            "aucune quantité inventée."
        ),
        "location": {
            "region": "Inchiri / bassin côtier",
            "zone": "Divers sites (dont Tasiast)",
            "details": "Dépôts quartz / silice.",
            "coordinates_note": "Localisation précise : voir sources officielles.",
        },
        "regions": ["Inchiri", "Trarza"],
        "caracteristiques": [
            "Silice / quartz.",
            "Haute pureté (~99 % Si signalée) selon sites.",
            "Blanc et multicolore selon gisement.",
        ],
        "conditions_production": None,
        "uses": ["Pierre artificielle, verre, céramique.", "Silicium / cellules solaires.", "Sable de fonderie.", "Exportation."],
        "economic_importance": (
            "Minéral industriel exploité ; contribution aux exportations et aux matériaux. "
            "Chiffres précis non inventés ; voir sources + année."
        ),
        "etat_exploitation": "Exploité (Quartz Inc Mauritania S.A. depuis 2016 ; haute pureté signalée).",
        "actors": ["Quartz Inc Mauritania S.A.", "Suricate Minerals (projets)"],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Quartz.",
        "sources": [USGS, APIM],
        "keywords": ["quartz", "silice", "silicium", "silica", "suricate"],
    },
    {
        "slug": "zinc",
        "name": "Zinc",
        "sector": SECTEUR_MINES,
        "summary": "Dépôts plomb-zinc signalés ; non producteur actuel.",
        "description": (
            "Des dépôts sédimentaires plomb-zinc-argent et des zones permissives sont signalées "
            "(USGS), avec minéralisations stratiformes (sphalerite + plomb + anomalies géochimiques). "
            "La Mauritanie ne produit pas actuellement de zinc ; des projets sont à l'étude. "
            "Distinction : identifié / permissif ≠ exploité."
        ),
        "location": {"region": "Mauritanie", "zone": "Zones permissives sédimentaires", "details": "Voir sources.", "coordinates_note": "Voir sources officielles."},
        "regions": [],
        "caracteristiques": ["Minéralisations plomb-zinc-argent stratiformes.", "Zones permissives ; non exploité."],
        "conditions_production": None,
        "uses": ["Galvanisation, alliages, piles (si développement futur)."],
        "economic_importance": "Potentiel non exploité ; aucune production ni chiffre inventé.",
        "etat_exploitation": "Identifié / zone permissive ; NON producteur actuel.",
        "actors": [],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Zinc.",
        "sources": [USGS, APIM],
        "keywords": ["zinc", "sphalerite", "plomb-zinc", "mvt"],
    },
    {
        "slug": "plomb",
        "name": "Plomb",
        "sector": SECTEUR_MINES,
        "summary": "Dépôts plomb-zinc signalés ; non producteur actuel.",
        "description": (
            "Le plomb apparaît dans des dépôts sédimentaires plomb-zinc-argent et zones permissives "
            "(USGS), avec minéralisations stratiformes et anomalies. La Mauritanie ne produit pas "
            "actuellement de plomb ; projets à l'étude. Distinction : identifié ≠ exploité."
        ),
        "location": {"region": "Mauritanie", "zone": "Zones permissives sédimentaires", "details": "Voir sources.", "coordinates_note": "Voir sources officielles."},
        "regions": [],
        "caracteristiques": ["Minéralisations plomb-zinc-argent.", "Zones permissives ; non exploité."],
        "conditions_production": None,
        "uses": ["Batteries, métallurgie (si développement futur)."],
        "economic_importance": "Potentiel non exploité ; aucune production ni chiffre inventé.",
        "etat_exploitation": "Identifié / zone permissive ; NON producteur actuel.",
        "actors": [],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Plomb.",
        "sources": [USGS, APIM],
        "keywords": ["plomb", "lead", "plomb-zinc", "mvt"],
    },
    {
        "slug": "manganese",
        "name": "Manganèse",
        "sector": SECTEUR_MINES,
        "summary": "Occurrences confirmées ; projets ; non confirmé comme producteur majeur.",
        "description": (
            "Le manganèse figure parmi les minéraux mauritaniens (plus de 900 occurrences recensées "
            "dans les listes sectorielles) ; minéral « Groupe 1 ». Des projets sont signalés (ex. "
            "M'bout). La production à grande échelle n'est pas confirmée dans les sources ; "
            "distinction identifié / projet ≠ exploité."
        ),
        "location": {"region": "Mauritanie", "zone": "Occurrences diverses (ex. M'bout)", "details": "Voir sources.", "coordinates_note": "Voir sources officielles."},
        "regions": ["Gorgol"],
        "caracteristiques": ["Occurrences manganèse.", "Minéral Groupe 1 (royalties sectorielles).", "Non confirmé producteur majeur."],
        "conditions_production": None,
        "uses": ["Aciérie, alliages (si développement futur)."],
        "economic_importance": "Potentiel non confirmé ; aucune production ni chiffre inventé.",
        "etat_exploitation": "Identifié / occurrences + projets ; production à grande échelle non confirmée.",
        "actors": [],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Manganèse.",
        "sources": [USGS, APIM],
        "keywords": ["manganèse", "manganese", "mbout", "acier"],
    },
]

# ---------------------------------------------------------------------------
# RESSOURCES AGRICOLES
# Riz, Dattes, Mil, Sorgho, Maïs, Blé, Légumes, Cultures maraîchères
# ---------------------------------------------------------------------------

AGRICULTURAL_RESOURCES = [
    {
        "slug": "riz",
        "name": "Riz",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Culture irriguée majeure de la vallée du Sénégal.",
        "description": (
            "Le riz est une culture vivrière clé de la Mauritanie, essentiellement cultivée "
            "en riziculture irriguée dans la vallée du Sénégal (secteur Sahel-Sénégal), "
            "sur les périmètres irrigués (SMB/OMVS). La production est concentrée en saison "
            "unique. Le pays reste tributaire des importations pour couvrir sa consommation."
        ),
        "location": {
            "region": "Brakna / Trarza / vallée du Sénégal",
            "zone": "Périmètres irrigués de la vallée du Sénégal (SMB, OMVS)",
            "details": "Culture irriguée le long du fleuve Sénégal.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Brakna", "Trarza", "Gorgol", "Hodh Ech Chargui"],
        "caracteristiques": None,
        "conditions_production": [
            "Irrigation indispensable (fleuve Sénégal, barrages SMB, canaux).",
            "Sol alluvial de vallée favorable.",
            "Saison unique ; calendrier lié à l'eau et aux barrages.",
            "Variétés adaptées aux conditions sahéliennes.",
        ],
        "uses": ["Alimentation humaine (base de l'alimentation).", "Riz transforme et riz paddy."],
        "economic_importance": (
            "Culture vivrière stratégique et revenu pour les agriculteurs de la vallée du "
            "Sénégal. La production nationale ne suffit pas à la consommation ; importations "
            "complémentaires. Voir FAO/ONS pour les volumes."
        ),
        "importance_alimentaire": "Base alimentaire ; complément importé.",
        "image": "images/ressources/riz-vallee-senegal.jpeg",
        "image_alt": "Récolte du riz dans une rizière irriguée.",
        "sources": [FAO_MR, FAOSTAT, ONS, OMVS, SMB],
        "keywords": ["riz", "riziculture", "sénégal", "vallée", "irrigué", "brakna", "trarza"],
    },
    {
        "slug": "dattes",
        "name": "Dattes",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Palmeraies d'oasis ; production majeure de Mauritanie.",
        "description": (
            "La datte est une production emblématique et majeure de Mauritanie, issue des "
            "palmeraies d'oasis, notamment dans le sud et le centre. Plusieurs variétés sont "
            "cultivées. La Mauritanie compte parmi les principaux producteurs mondiaux. "
            "Production et variétés précises : voir FAO/ONS."
        ),
        "location": {
            "region": "Adrar / Trarza / Nouakchott / sud",
            "zone": "Oasis et palmeraies",
            "details": "Palmeraies d'oasis ; notamment région d'Adrar.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Adrar", "Trarza", "Tagant", "Hodh Ech Chargui", "Nouakchott-Ouest"],
        "caracteristiques": None,
        "conditions_production": [
            "Palmier dattier en oasis ; eau de nappe ou irrigation.",
            "Climat aride favorable aux variétés de dattes.",
            "Entretien des palmeraies (taillage, irrigation).",
            "Cycle pluriannuel du palmier.",
        ],
        "uses": ["Alimentation fraîche et séchée.", "Confiserie et pâtisserie.", "Valeur culturelle et économique des oasis."],
        "economic_importance": (
            "Production agricole majeure ; revenu pour les familles d'oasis et exportations. "
            "Volumes précis : voir FAO/ONS."
        ),
        "importance_alimentaire": "Aliment de base des oasis ; riche en sucre.",
        "image": "images/ressources/dattes.jpeg",
        "image_alt": "Récolte des dattes dans une palmeraie.",
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["dattes", "palmier", "oasis", "adrar", "séchée"],
    },
    {
        "slug": "mil",
        "name": "Mil",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Céréale sahélienne clé de l'agropastoralisme.",
        "description": (
            "Le mil (mil pénicillaire) est une céréale vivrière fondamentale du Sahel "
            "mauritanien. Cultivé en conditions arides à semi-arides, il est adapté aux sols "
            "pauvres et à l'irrégularité des pluies. Il constitue une base alimentaire et une "
            "ressource fourragère pour le bétail."
        ),
        "location": {
            "region": "Assaba / Hodh / Tagant / Gorgol / Brakna",
            "zone": "Zones sahéliennes pluviales",
            "details": "Culture pluviale saisonnière.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Tagant", "Gorgol", "Brakna"],
        "caracteristiques": None,
        "conditions_production": [
            "Culture pluviale saisonnière (saison des pluies).",
            "Résistance à la sécheresse et aux sols pauvres.",
            "Semis après les premières pluies.",
            "Cycle court.",
        ],
        "uses": ["Alimentation humaine (couscous, bouillie).", "Fourrage et alimentation animale.", "Bière traditionnelle localement."],
        "economic_importance": (
            "Céréale sahélienne essentielle à la sécurité alimentaire et à l'élevage. "
            "Volumes variables selon les pluies ; voir FAO/ONS."
        ),
        "importance_alimentaire": "Céréale de base ; rôle nutritionnel et fourrager.",
        "image": "images/ressources/mil.jpeg",
        "image_alt": "Grains de mil.",
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["mil", "céréale", "sahel", "assaba", "fourrage", "pluviale"],
    },
    {
        "slug": "sorgho",
        "name": "Sorgho",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Céréale résistante des zones arides.",
        "description": (
            "Le sorgho est une céréale vivrière résistante cultivée au Sahel mauritanien. "
            "Très adapté aux conditions arides et aux sols pauvres, il constitue une ressource "
            "alimentaire et fourragère importante en période de faibles pluies."
        ),
        "location": {
            "region": "Assaba / Hodh / Brakna / Gorgol",
            "zone": "Zones sahéliennes pluviales",
            "details": "Culture pluviale saisonnière.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Brakna", "Gorgol"],
        "caracteristiques": None,
        "conditions_production": [
            "Culture pluviale ; très résistante à la sécheresse.",
            "Adaptée aux sols pauvres.",
            "Semis après les premières pluies.",
            "Cycle court à moyen.",
        ],
        "uses": ["Alimentation humaine.", "Fourrage et alimentation animale.", "Boissons fermentées localement."],
        "economic_importance": (
            "Sécurité alimentaire et élevage dans les zones arides. Volumes variables selon "
            "les pluies ; voir FAO/ONS."
        ),
        "importance_alimentaire": "Céréale résistante ; rôle alimentaire et fourrager.",
        "image": None,
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["sorgho", "céréale", "sahel", "fourrage", "sécheresse"],
    },
    {
        "slug": "mais",
        "name": "Maïs",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Céréale cultivée en pluvial et en irrigué.",
        "description": (
            "Le maïs est une céréale vivrière cultivée en Mauritanie, en culture pluviale et "
            "dans certains périmètres irrigués. Il sert d'aliment humain et animal. Production "
            "variable selon les conditions climatiques."
        ),
        "location": {
            "region": "Vallée du Sénégal / Sahel",
            "zone": "Zones pluviales et périmètres irrigués",
            "details": "Culture saisonnière.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Brakna", "Trarza", "Assaba", "Gorgol"],
        "caracteristiques": None,
        "conditions_production": [
            "Culture pluviale ou irriguée selon la zone.",
            "Besoins en eau modérés à élevés selon la variété.",
            "Sols fertiles favorables.",
        ],
        "uses": ["Alimentation humaine.", "Fourrage et alimentation animale.", "Semoule et transformations."],
        "economic_importance": (
            "Céréale alimentaire et fourragère contribuant à la sécurité alimentaire. "
            "Volumes variables ; voir FAO/ONS."
        ),
        "importance_alimentaire": "Céréale riche en énergie ; aliment et fourrage.",
        "image": None,
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["maïs", "mais", "céréale", "fourrage"],
    },
    {
        "slug": "ble",
        "name": "Blé",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Blé, en partie cultivé en périmètres irrigués ; complété par importations.",
        "description": (
            "Le blé est une céréale d'hiver cultivée en Mauritanie, notamment dans des "
            "périmètres irrigués, mais la consommation dépasse largement la production "
            "nationale, complétée par des importations. Voir FAO/ONS pour les volumes."
        ),
        "location": {
            "region": "Vallée du Sénégal / périmètres irrigués",
            "zone": "Culture irriguée",
            "details": "Selon disponibilité d'eau.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Brakna", "Trarza", "Gorgol"],
        "caracteristiques": None,
        "conditions_production": [
            "Culture d'hiver ; irrigation nécessaire.",
            "Sols fertiles.",
            "Calendrier lié à l'eau disponible.",
        ],
        "uses": ["Pain, semoule, pâtes.", "Farine.", "Fourrage."],
        "economic_importance": (
            "Céréale alimentaire clé ; production nationale partielle, importations "
            "complémentaires. Voir FAO/ONS."
        ),
        "importance_alimentaire": "Base du pain et de la semoule ; importations complémentaires.",
        "image": None,
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["blé", "céréale", "pain", "semoule", "irrigué"],
    },
    {
        "slug": "legumes",
        "name": "Légumes",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Productions légumières variées, en oasis et périmètres irrigués.",
        "description": (
            "La Mauritanie produit divers légumes dans les oasis, les périmètres irrigués et "
            "la périurbain. Légumes-racines, bulbes, feuilles et fruits-légumes complètent "
            "l'alimentation. Production saisonnière et locale."
        ),
        "location": {
            "region": "Nouakchott / vallée du Sénégal / oasis",
            "zone": "Périmètres irrigués, oasis, maraîchage périurbain",
            "details": "Production locale saisonnière.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Nouakchott-Ouest", "Nouakchott-Sud", "Brakna", "Trarza", "Adrar"],
        "caracteristiques": None,
        "conditions_production": [
            "Irrigation ou eau d'oasis.",
            "Saisonnalité ; production locale.",
            "Sols variés selon zone.",
        ],
        "uses": ["Alimentation humaine.", "Marchés locaux.", "Complément nutritionnel."],
        "economic_importance": (
            "Sécurité alimentaire, nutrition et revenus locaux. Voir FAO/ONS."
        ),
        "importance_alimentaire": "Apports vitaminiques et minéraux.",
        "image": None,
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["légumes", "maraîchage", "oasis", "nutrition"],
    },
    {
        "slug": "cultures-maraicheres",
        "name": "Cultures maraîchères",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Maraîchage irrigué et périurbain (tomate, oignon, piment…).",
        "description": (
            "Le maraîchage mauritanien produit des cultures sous irrigation et en périurbain "
            "(tomate, oignon, piment, aubergine, concombre, melon, etc. selon les zones). "
            "Production destinée aux marchés locaux et à l'export limitée. Production "
            "saisonnière et sous contrôle de l'eau."
        ),
        "location": {
            "region": "Nouakchott / vallée du Sénégal",
            "zone": "Périmètres irrigués et maraîchage périurbain",
            "details": "Sous irrigation.",
            "coordinates_note": "Voir sources officielles.",
        },
        "regions": ["Nouakchott-Ouest", "Nouakchott-Sud", "Nouakchott-Nord", "Brakna", "Trarza"],
        "caracteristiques": None,
        "conditions_production": [
            "Irrigation maîtrisée indispensable.",
            "Production saisonnière ; chaîne du froid pour la commercialisation.",
            "Sol et eau de qualité surveillés.",
        ],
        "uses": ["Alimentation fraîche.", "Conserverie et transformation.", "Marchés locaux et export."],
        "economic_importance": (
            "Revenus agricoles, nutrition et commerce local. Voir FAO/ONS."
        ),
        "importance_alimentaire": "Apports nutritionnels variés ; production fraîche.",
        "image": None,
        "sources": [FAO_MR, FAOSTAT, ONS],
        "keywords": ["maraîchage", "tomate", "oignon", "piment", "légumes", "irrigué"],
    },
    # --- Ajouts ciblés (agriculture manquante), sans doublon ---
    {
        "slug": "niebe",
        "name": "Niébé",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Légumineuse alimentaire et fourragère ; pluvial, décrue, irrigué.",
        "description": (
            "Le niébé (niébé, Vigna unguiculata) est une légumineuse vivrière cultivée en Mauritanie. "
            "Il est souvent associé au sorgho et au mil ; système pluvial, de décrue ou irrigué. "
            "Graines nutritives + fourrage. Semences et variétés suivies par CNRADA. "
            "Production exacte : voir FAO/ONS."
        ),
        "location": {"region": "Sahel / vallée du Sénégal", "zone": "Culture associée, pluvial/décrue/irrigué", "details": "Voir sources.", "coordinates_note": "Voir sources officielles."},
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Brakna", "Gorgol"],
        "caracteristiques": None,
        "conditions_production": [
            "Légumineuse ; pluvial, décrue ou irrigué.",
            "Cycle court (≈ 65-70 j selon variété/source).",
            "Souvent en association (sorgho, mil, maïs).",
            "Fixation d'azote.",
        ],
        "uses": ["Alimentation humaine (graines).", "Fourrage.", "Amélioration des sols (fixation d'azote)."],
        "economic_importance": "Sécurité alimentaire, nutrition, revenu. Volumes : voir FAO/ONS.",
        "importance_alimentaire": "Protéines végétales ; complément céréalier.",
        "etat_exploitation": "Cultivé (légumineuse alimentaire).",
        "actors": ["CNRADA (semences, variétés)", "SONADER", "Coopératives", "Producteurs"],
        "image": "images/ressources/niebe.png",
        "image_alt": "Gousses vertes de niébé, légumineuse cultivée en Mauritanie.",
        "sources": [FAO_MR, FAOSTAT, CNRADA, SONADER, ONS],
        "keywords": ["niébé", "niebe", "cowpea", "légumineuse", "cnrada"],
    },
    {
        "slug": "gomme-arabique",
        "name": "Gomme arabique",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Résine d'Acacia senegal/seyal ; Sahel ; production historique ; lutte désertification.",
        "description": (
            "La gomme arabique est une résine durcie récoltée sur des acacias (principalement "
            "Acacia senegal, aussi Acacia seyal) du Sahel mauritanien. Historiquement principale "
            "exportation « forestière ». Rôle dans la lutte contre la désertification et la pauvreté "
            "rurale (notamment la « ceinture gommière »). Production variable ; aucune quantité inventée."
        ),
        "location": {"region": "Sahel (notamment Brakna, Assaba…)", "zone": "Ceinture gommière / acacia", "details": "Voir sources.", "coordinates_note": "Voir sources officielles."},
        "regions": ["Brakna", "Assaba", "Tagant", "Gorgol"],
        "caracteristiques": None,
        "conditions_production": [
            "Récolte de la résine sur Acacia senegal / seyal.",
            "Climat chaud sec du Sahel.",
            "Récolte saisonnière.",
        ],
        "uses": ["Alimentaire, cosmétique, pharmacie.", "Boissons, confiserie.", "Industrie.", "Restauration des sols."],
        "economic_importance": (
            "Production historiquement majeure et export ; valeur pour les producteurs ruraux ; "
            "lutte contre la désertification. Volumes : voir sources + année."
        ),
        "importance_alimentaire": "Additif / épaississant ; usage industriel principal.",
        "etat_exploitation": "Produit (récolte saisonnière ; production historique majeure).",
        "actors": ["Producteurs / récolteurs", "Coopératives", "Projets de restauration (ex. ceinture gommière)"],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Gomme arabique.",
        "sources": [FAO_MR, FAOSTAT, ONS, WB],
        "keywords": ["gomme arabique", "acacia", "senegal", "seyal", "sahel", "désertification"],
    },
    {
        "slug": "palmeraies-adrar",
        "name": "Palmeraies de l'Adrar",
        "sector": SECTEUR_AGRICULTURE,
        "summary": "Oasis et palmeraies de l'Adrar ; dattes + productions associées ; gestion des oasis.",
        "description": (
            "Les palmeraies de l'Adrar sont des oasis cultivées autour de palmiers dattiers, "
            "nourries par des nappes souterraines. Elles produisent des dattes (voir fiche Dattes) "
            "et abritent des productions associées (légumes, fourrage) ; elles sont un écosystème "
            "agricole et culturel clé du Sahel. Distinct de la fiche « Dattes » (produit) : ici "
            "l'oasis/palmeraie elle-même. Non dupliqué."
        ),
        "location": {"region": "Adrar", "zone": "Oasis / palmeraies de l'Adrar", "details": "Nappes souterraines.", "coordinates_note": "Voir sources officielles."},
        "regions": ["Adrar"],
        "caracteristiques": None,
        "conditions_production": [
            "Palmier dattier en oasis ; eau de nappe.",
            "Gestion des oasis ; taillage, irrigation.",
            "Productions associées sous palmier.",
        ],
        "uses": ["Dattes (voir fiche Dattes).", "Productions associées.", "Valeur culturelle/économique des oasis."],
        "economic_importance": (
            "Écosystème productif et culturel de l'Adrar ; revenu des familles d'oasis. Volumes : voir sources."
        ),
        "importance_alimentaire": "Dattes + productions associées.",
        "etat_exploitation": "Cultivé / oasis gérées.",
        "actors": ["Producteurs d'oasis", "Coopératives", "CNRADA", "SONADER"],
        "image": None,
        "image_alt": "Emplacement image à compléter pour la fiche Palmeraies de l'Adrar.",
        "sources": [FAO_MR, CNRADA, ONS],
        "keywords": ["palmeraies", "adrar", "oasis", "palmier", "dattes"],
    },
]

# ---------------------------------------------------------------------------
# ÉLEVAGE (catégorie ajoutée). Pas de chiffre inventé ; sources + année.
# ---------------------------------------------------------------------------
ELEVAGE_RESOURCES = [
    {
        "slug": "dromadaires",
        "name": "Dromadaires",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Chameaux ; adaptés au désert ; une des plus grandes cheptels d'Afrique.",
        "description": (
            "Le dromadaire est central à l'agropastoralisme mauritanien du Sahara et du Sahel. "
            "La Mauritanie compte un grand cheptel de camélidés ; effectifs précis variables selon "
            "recensement/année (sources divergent) — aucun chiffre dur inventé."
        ),
        "location": {"region": "Sahara / Sahel", "zone": "Pastoralisme nomade et semi-nomade", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Adrar", "Tiris Zemmour", "Inchiri", "Tagant", "Assaba"],
        "caracteristiques": None,
        "conditions_production": ["Pastoralisme ; résistance à l'aridité.", "Transhumance."],
        "uses": ["Lait.", "Viande.", "Transport / bât.", "Cuir.", "Laine / poils."],
        "economic_importance": "Ressource vivrière et économique clé des zones arides. Effectifs : voir sources + année.",
        "etat_exploitation": "Élevé (pastoralisme).",
        "actors": ["Éleveurs / pasteurs", "Coopératives", "Ministère de l'élevage"],
        "image": "images/ressources/dromadaires.jpeg",
        "image_alt": "Dromadaire dans un paysage sahélien.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["dromadaire", "chameau", "camel", "pastoralisme", "sahara"],
    },
    {
        "slug": "bovins",
        "name": "Bovins",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Bovins ; élevage extensif ; viande + lait + cuir.",
        "description": (
            "L'élevage bovin est un pilier de l'agropastoralisme mauritanien. Élevage extensif ; "
            "effectifs variables selon recensement/année (sources divergent) — aucun chiffre dur inventé."
        ),
        "location": {"region": "Sahel", "zone": "Élevage extensif", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Brakna", "Gorgol", "Tagant"],
        "caracteristiques": None,
        "conditions_production": ["Pâturage / transhumance.", "Abreuvement."],
        "uses": ["Viande.", "Lait.", "Cuir.", "Traction."],
        "economic_importance": "Viande + lait + cuir ; ~10 % PIB sectoriel selon sources. Effectifs : voir sources + année.",
        "etat_exploitation": "Élevé.",
        "actors": ["Éleveurs", "Coopératives", "Ministère de l'élevage", "APIM"],
        "image": "images/ressources/bovins.jpeg",
        "image_alt": "Troupeau de bovins dans un pâturage.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["bovin", "vache", "cattle", "viande", "lait"],
    },
    {
        "slug": "ovins",
        "name": "Ovins",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Moutons ; élevage extensif ; viande + lait + peau.",
        "description": (
            "Les ovins sont très présents dans l'élevage mauritanien. Un des plus grands cheptels "
            "d'Afrique selon sources ; effectifs variables selon recensement/année — aucun chiffre dur inventé."
        ),
        "location": {"region": "Sahel / Sahara", "zone": "Élevage extensif", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Tagant", "Adrar"],
        "caracteristiques": None,
        "conditions_production": ["Pâturage / transhumance.", "Rusticité."],
        "uses": ["Viande.", "Lait.", "Peau / cuir.", "Exportation de bétail."],
        "economic_importance": "Viande + lait + peaux ; exportations régionales. Effectifs : voir sources + année.",
        "etat_exploitation": "Élevé.",
        "actors": ["Éleveurs", "Coopératives", "Ministère de l'élevage", "APIM"],
        "image": "images/ressources/ovins.jpeg",
        "image_alt": "Troupeau de moutons gardé par un éleveur.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["ovin", "mouton", "sheep", "viande", "peau"],
    },
    {
        "slug": "caprins",
        "name": "Caprins",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Chèvres ; élevage extensif ; viande + lait + peau.",
        "description": (
            "Les caprins sont largement élevés, adaptés aux zones arides. Effectifs variables selon "
            "recensement/année (sources divergent) — aucun chiffre dur inventé."
        ),
        "location": {"region": "Sahel / Sahara", "zone": "Élevage extensif", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Assaba", "Hodh El Gharbi", "Hodh Ech Chargui", "Tagant", "Adrar"],
        "caracteristiques": None,
        "conditions_production": ["Pâturage / transhumance.", "Rusticité."],
        "uses": ["Viande.", "Lait.", "Peau / cuir.", "Exportation de bétail."],
        "economic_importance": "Viande + lait + peaux. Effectifs : voir sources + année.",
        "etat_exploitation": "Élevé.",
        "actors": ["Éleveurs", "Coopératives", "Ministère de l'élevage", "APIM"],
        "image": "images/ressources/caprins.jpeg",
        "image_alt": "Troupeau de chèvres dans un enclos.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["caprin", "chèvre", "goat", "viande", "peau"],
    },
    {
        "slug": "lait",
        "name": "Lait",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Production laitière (vache, chamelle, brebis, chèvre) ; potentiel selon sources.",
        "description": (
            "Le lait provient des bovins, dromadaires, ovins et caprins. Potentiel et production "
            "variables ; certaines sources citent un potentiel élevé mais non inventé ici. "
            "Transformation (Tiviski, etc.) en développement. Aucun chiffre dur inventé."
        ),
        "location": {"region": "Sahel / Sahara", "zone": "Élevage", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Assaba", "Brakna", "Adrar", "Hodh El Gharbi"],
        "caracteristiques": None,
        "conditions_production": ["Élevage laitier.", "Transformation locale."],
        "uses": ["Alimentation.", "Produits laitiers.", "Yaourt / fromage."],
        "economic_importance": "Alimentation + revenu ; potentiel cité selon sources + année.",
        "importance_alimentaire": "Calcium, protéines.",
        "etat_exploitation": "Produit ; transformation en développement.",
        "actors": ["Éleveurs", "Coopératives laitières", "Tiviski", "Ministère de l'élevage"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Lait.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["lait", "milk", "laitier", "tiviski", "produits laitiers"],
    },
    {
        "slug": "viande",
        "name": "Viande",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Viande rouge (ovins, caprins, bovins, camelins) ; exportations régionales.",
        "description": (
            "La viande rouge provient des ovins, caprins, bovins et camelins. Abattoirs et "
            "exportations en développement. Volumes précis variables ; aucun chiffre dur inventé."
        ),
        "location": {"region": "Mauritanie", "zone": "Élevage + abattoirs", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": ["Élevage.", "Abattage."],
        "uses": ["Alimentation.", "Exportation régionale."],
        "economic_importance": "Production + export ; chiffres : voir sources + année.",
        "importance_alimentaire": "Protéines.",
        "etat_exploitation": "Produit ; transformation en développement.",
        "actors": ["Éleveurs", "Abattoirs", "Coopératives", "APIM", "Ministère de l'élevage"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Viande.",
        "sources": [FAO_MR, APIM, ONS], "keywords": ["viande", "meat", "rouge", "abattoir", "exportation"],
    },
    {
        "slug": "cuir",
        "name": "Cuir",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Peaux transformées ; filière cuir en développement.",
        "description": (
            "Le cuir provient des peaux des animaux d'élevage (ovins, caprins, bovins, camelins). "
            "Filière de transformation (tanneries) en développement. Aucun chiffre inventé."
        ),
        "location": {"region": "Mauritanie", "zone": "Tanneries / transformation", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": ["Récolte de peaux.", "Tannage."],
        "uses": ["Maroquinerie, chaussures, habillement.", "Industrie."],
        "economic_importance": "Transformation locale en développement. Voir sources.",
        "etat_exploitation": "Produit (peaux) ; transformation en développement.",
        "actors": ["Tanneries", "Coopératives", "APIM"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Cuir.",
        "sources": [FAO_MR, APIM], "keywords": ["cuir", "leather", "tannerie", "peau"],
    },
    {
        "slug": "peaux",
        "name": "Peaux",
        "sector": SECTEUR_ELEVAGE,
        "summary": "Matière première brute (ovine, caprine, bovine, cameline).",
        "description": (
            "Les peaux sont un sous-produit de l'élevage, matière première pour le cuir. "
            "Filière en développement. Aucun chiffre inventé. Voir fiche Cuir."
        ),
        "location": {"region": "Mauritanie", "zone": "Élevage", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": ["Récolte à l'abattage."],
        "uses": ["Cuir (voir fiche Cuir).", "Transformation."],
        "economic_importance": "Matière première ; filière en développement. Voir sources.",
        "etat_exploitation": "Produit ; transformation en développement.",
        "actors": ["Éleveurs", "Abattoirs", "Tanneries"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Peaux.",
        "sources": [FAO_MR, APIM], "keywords": ["peau", "peaux", "hides", "cuir"],
    },
]

# ---------------------------------------------------------------------------
# PÊCHE & OCÉAN (catégorie ajoutée). IMROP autorité scientifique. Pas de chiffre inventé.
# ---------------------------------------------------------------------------
PECHE_RESOURCES = [
    {
        "slug": "poissons",
        "name": "Poissons",
        "sector": SECTEUR_PECHE,
        "summary": "Ressources halieutiques démersales + pélagiques ; océan Atlantique.",
        "description": (
            "La Mauritanie dispose de riches ressources halieutiques en océan Atlantique "
            "(poissons démersaux + pélagiques). Secteur majeur (4-10 % PIB, 35-50 % exports selon "
            "sources). Suivi scientifique par IMROP. Stocks + quotas variables ; aucun chiffre dur inventé."
        ),
        "location": {"region": "Côte atlantique / océan Atlantique", "zone": "ZEE mauritanienne", "details": "Voir IMROP.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza", "Nouakchott-Ouest"],
        "caracteristiques": None, "conditions_production": ["Pêche artisanale + industrielle.", "Repos saisonnier."],
        "uses": ["Alimentation.", "Exportation.", "Transformation.", "Farine/ huile de poisson."],
        "economic_importance": "4-10 % PIB ; 35-50 % exports (sources). Volumes : voir IMROP + année.",
        "importance_alimentaire": "Protéines.",
        "etat_exploitation": "Exploité (artisanal + industriel) ; sous gestion (repos, quotas).",
        "actors": ["IMROP", "Pêcheurs artisans", "Flottes industrielles", "Ministère des pêches", "Imraguen (Banc d'Arguin)"],
        "image": "images/ressources/peche-nouadhibou.jpg",
        "image_alt": "Pêcheurs et bateaux au port de pêche de Nouadhibou.",
        "sources": [IMROP, FAO_MR, ONS], "keywords": ["poisson", "fish", "démersal", "pélagique", "atlantique"],
    },
    {
        "slug": "poulpes",
        "name": "Poulpes",
        "sector": SECTEUR_PECHE,
        "summary": "Poulpe (céphalopode) ; espèce très valorisée ; réservée aux Mauritaniens ; repos saisonnier.",
        "description": (
            "Le poulpe est la ressource halieutique la plus valorisée. Pêche poulpe avec repos "
            "saisonnier (ex. fermeture biologique). L'exploitation est réservée aux Mauritaniens "
            "selon sources. Stocks suivis par IMROP. Aucun chiffre dur inventé."
        ),
        "location": {"region": "Côte atlantique", "zone": "ZEE mauritanienne", "details": "Voir IMROP.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza"],
        "caracteristiques": None, "conditions_production": ["Pêche ; repos saisonnier.", "Suivi des stocks."],
        "uses": ["Alimentation.", "Exportation."],
        "economic_importance": "Espèce très valorisée ; exportations. Volumes : voir IMROP + année.",
        "etat_exploitation": "Exploité ; repos saisonnier ; réservé aux Mauritaniens (selon sources).",
        "actors": ["IMROP", "Pêcheurs mauritaniens", "Ministère des pêches"],
        "image": "images/ressources/poulpes.jpeg",
        "image_alt": "Poulpe fraîchement pêché sur un bateau.",
        "sources": [IMROP, FAO_MR], "keywords": ["poulpe", "octopus", "céphalopode", "imrop"],
    },
    {
        "slug": "crustaces",
        "name": "Crustacés",
        "sector": SECTEUR_PECHE,
        "summary": "Crevettes, homards, crabes ; côtes + large ; certains exemptés repos.",
        "description": (
            "Crustacés côtiers et de large (crevettes, homards, crabes, langoustes). Certaines "
            "activités exemptées du repos saisonnier. Suivi IMROP. Aucun chiffre dur inventé."
        ),
        "location": {"region": "Côte atlantique", "zone": "Côtes + large", "details": "Voir IMROP.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza"],
        "caracteristiques": None, "conditions_production": ["Pêche ; repos saisonnier partiel."],
        "uses": ["Alimentation.", "Exportation."],
        "economic_importance": "Ressource halieutique valorisée. Volumes : voir IMROP + année.",
        "etat_exploitation": "Exploité ; sous gestion.",
        "actors": ["IMROP", "Pêcheurs", "Flottes", "Ministère des pêches"],
        "image": "images/ressources/crustaces.png",
        "image_alt": "Crabe dans un milieu aquatique végétalisé.",
        "sources": [IMROP, FAO_MR], "keywords": ["crustacé", "crevette", "homard", "crabe", "langouste", "shrimp"],
    },
    {
        "slug": "mollusques",
        "name": "Mollusques",
        "sector": SECTEUR_PECHE,
        "summary": "Mollusques marins ; ressource halieutique.",
        "description": (
            "Mollusques marins recensés dans la zone (faune du Banc d'Arguin etc.). Ressource "
            "halieutique ; suivi IMROP. Aucun chiffre dur inventé."
        ),
        "location": {"region": "Côte atlantique", "zone": "ZEE + Banc d'Arguin", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza"],
        "caracteristiques": None, "conditions_production": ["Pêche ; gestion."],
        "uses": ["Alimentation.", "Exportation."],
        "economic_importance": "Ressource halieutique. Voir IMROP + année.",
        "etat_exploitation": "Exploité ; sous gestion.",
        "actors": ["IMROP", "Pêcheurs", "Ministère des pêches"],
        "image": "images/ressources/mollusques.png",
        "image_alt": "Moules fixées à une algue sous l'eau.",
        "sources": [IMROP, FAO_MR, PNBA], "keywords": ["mollusque", "mollusk", "coquillage"],
    },
    {
        "slug": "banc-d-arguin",
        "name": "Banc d'Arguin",
        "sector": SECTEUR_PECHE,
        "summary": "Parc national UNESCO + Ramsar ; frayère ; pêche artisanale Imraguen.",
        "description": (
            "Le Banc d'Arguin (PNBA) est un parc national classé UNESCO + site Ramsar, zone de "
            "reproduction et de frayère majeure, réserve de biodiversité. Pêche artisanale "
            "traditionnelle des Imraguen (seuls autorisés, ~1 200 pers., 8 villages, ~114 lanches, "
            "selon sources). Équilibre conservation/pêche. Aucun chiffre inventé."
        ),
        "location": {"region": "Dakhlet Nouadhibou / Adrar", "zone": "Côte nord-ouest", "details": "Parc national du Banc d'Arguin.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Adrar"],
        "caracteristiques": None, "conditions_production": ["Pêche artisanale traditionnelle régulée.", "Conservation."],
        "uses": ["Pêche artisanale (Imraguen).", "Conservation / tourisme.", "Recherche."],
        "economic_importance": "Conservation + pêche artisanale + ressource halieutique. Voir sources.",
        "etat_exploitation": "Protégé (UNESCO + Ramsar) + pêche artisanale régulée (Imraguen).",
        "actors": ["PNBA", "Imraguen", "IMROP", "UNESCO", "Ramsar"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Banc d'Arguin.",
        "sources": [PNBA, IMROP, FAO_MR], "keywords": ["banc d'arguin", "pnba", "unesco", "ramsar", "imraguen", "parc"],
    },
    {
        "slug": "ocean-atlantique",
        "name": "Océan Atlantique",
        "sector": SECTEUR_PECHE,
        "summary": "ZEE mauritanienne ; base des ressources halieutiques.",
        "description": (
            "La Mauritanie borde l'océan Atlantique ; sa zone économique exclusive (ZEE) abrite les "
            "ressources halieutiques. Cadre de la pêche, de la recherche (IMROP) et des projets "
            "(hydrocarbures offshore, énergie). Aucun chiffre inventé."
        ),
        "location": {"region": "Côte atlantique", "zone": "ZEE mauritanienne", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza", "Nouakchott-Ouest"],
        "caracteristiques": None, "conditions_production": ["Ressources marines."],
        "uses": ["Pêche.", "Recherche.", "Énergie/ hydrocarbures offshore.", "Transport."],
        "economic_importance": "Base de la pêche + secteurs offshore. Voir sources.",
        "etat_exploitation": "Exploité / protégé partiellement.",
        "actors": ["IMROP", "Ministère des pêches", "SMH", "PNBA"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Océan Atlantique.",
        "sources": [IMROP, FAO_MR, PNBA], "keywords": ["océan", "atlantique", "zee", "mer", "offshore"],
    },
]

# ---------------------------------------------------------------------------
# HYDROCARBURES (catégorie ajoutée). Distinction exploité/identifié/exploitation/projet.
# ---------------------------------------------------------------------------
HYDROCARBURES_RESOURCES = [
    {
        "slug": "gaz-naturel",
        "name": "Gaz naturel",
        "sector": SECTEUR_HYDROCARBURES,
        "summary": "Gaz offshore ; GTA produit GNL + condensat ; autres champs identifiés.",
        "description": (
            "La Mauritanie développe un secteur gazier offshore. Via GTA (Grand Tortue Ahmeyim), "
            "premier champ gazier, elle produit du GNL + condensat (premier gaz fin 2024, ops "
            "janv. 2025). Autres champs identifiés/en exploration (ex. Banda). État distingué "
            "produit vs identifié vs projet. Aucun chiffre dur inventé."
        ),
        "location": {"region": "Offshore Mauritanie (+ transfrontalier Sénégal)", "zone": "GTA + champs offshore", "details": "Voir SMH/BP.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou"],
        "caracteristiques": None, "conditions_production": ["Offshore ; FLNG.", "Liquéfaction GNL."],
        "uses": ["Énergie.", "GNL exporté.", "Électricité."],
        "economic_importance": "Nouveau secteur export (GNL) ; revenus. Voir sources + année.",
        "etat_exploitation": "Exploité (GTA produit GNL) ; autres champs identifiés/exploration.",
        "actors": ["SMH", "bp", "Kosmos Energy", "PETROSEN (sénégalais)", "SOMELEC"],
        "image": "images/ressources/gaz-naturel.png",
        "image_alt": "Torchère de gaz en combustion sur une installation industrielle.",
        "sources": [SMH, BP, KOSMOS, PETROSEN, APIM], "keywords": ["gaz naturel", "gnl", "gta", "offshore", "smh", "bp", "kosmos", "petrosen"],
    },
    {
        "slug": "condensats",
        "name": "Condensats",
        "sector": SECTEUR_HYDROCARBURES,
        "summary": "Condensats associés au gaz ; GTA exporte du condensat.",
        "description": (
            "Les condensats (hydrocarbures légers associés au gaz) sont produits avec le gaz ; "
            "GTA exporte un cargo condensat (2025 selon sources). État lié à la production gazière. "
            "Aucun chiffre dur inventé."
        ),
        "location": {"region": "Offshore Mauritanie (+ Sénégal)", "zone": "GTA + champs", "details": "Voir SMH.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou"],
        "caracteristiques": None, "conditions_production": ["Associé au gaz offshore."],
        "uses": ["Raffinage.", "Exportation.", "Pétrochimie."],
        "economic_importance": "Production + export associés au gaz. Voir sources + année.",
        "etat_exploitation": "Exploité (associé GTA).",
        "actors": ["SMH", "bp", "Kosmos Energy", "PETROSEN (sénégalais)"],
        "image": "images/ressources/condensats.png",
        "image_alt": "Navires autour d'une installation offshore en mer, associée à la production de condensats.",
        "sources": [SMH, BP, KOSMOS], "keywords": ["condensat", "condensats", "hydrocarbure", "gta"],
    },
    {
        "slug": "greater-tortue-ahmeyim",
        "name": "Greater Tortue Ahmeyim (GTA)",
        "sector": SECTEUR_HYDROCARBURES,
        "summary": "Projet gazier transfrontalier ; BP opérateur ; premier GNL ; PETROSEN sénégalais.",
        "description": (
            "Greater Tortue Ahmeyim (GTA / Grand Tortue Ahmeyim) est un grand projet gazier offshore "
            "à la frontière maritime Mauritanie-Sénégal (~120 km au large, ~120 m). Premier gaz fin "
            "2024 ; premier cargo GNL ; ops janv. 2025 ; 18 cargaisons GNL + 1 condensat 2025. "
            "Partage : bp opérateur 56 %, Kosmos Energy 27 %, PETROSEN 10 % (SÉNÉGALAIS), SMH 7 %. "
            "Phase 2 en évaluation. Distinction projet vs produit."
        ),
        "location": {"region": "Frontière maritime Mauritanie-Sénégal", "zone": "Offshore ~120 km", "details": "FLNG GIMI.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou"],
        "caracteristiques": [
            "Projet transfrontalier Mauritanie-Sénégal.",
            "FLNG + premier gaz + GNL + condensat.",
            "bp 56 % / Kosmos 27 % / PETROSEN 10 % (sénégalais) / SMH 7 %.",
        ],
        "conditions_production": None,
        "uses": ["GNL exporté.", "Énergie.", "Revenus nationaux (SMH/PETROSEN)."],
        "economic_importance": (
            "Premier secteur gazier ; Mauritanie + Sénégal deviennent exportateurs GNL. "
            "Chiffres précis non inventés ; voir sources + année."
        ),
        "etat_exploitation": "Exploité (phase 1 produit GNL/condensat) ; phase 2 projet.",
        "actors": ["SMH", "bp (opérateur)", "Kosmos Energy", "PETROSEN (sénégalais)"],
        "image": "images/ressources/gta-offshore.jpg",
        "image_alt": "Installation offshore d'exploitation pétrolière et gazière.",
        "sources": [SMH, BP, KOSMOS, PETROSEN], "keywords": ["gta", "grand tortue ahmeyim", "greater tortue", "gnl", "fps", "fps o", "bp", "kosmos", "petrosen", "smh"],
    },
]

# ---------------------------------------------------------------------------
# EAU (catégorie ajoutée). Pas de chiffre inventé.
# ---------------------------------------------------------------------------
EAU_RESOURCES = [
    {
        "slug": "fleuve-senegal",
        "name": "Fleuve Sénégal",
        "sector": SECTEUR_EAU,
        "summary": "Seul fleuve pérenne ; frontière sud ; vallée irriguée ; OMVS/SMB.",
        "description": (
            "Le fleuve Sénégal est le seul fleuve pérenne de Mauritanie, forme la frontière sud. "
            "Il alimente la vallée du Sénégal (riz, maraîchage), des nappes alluviales et des "
            "zones humides. Géré en commun (OMVS) ; barrages SMB. Apports variables ; aucun "
            "chiffre dur inventé."
        ),
        "location": {"region": "Frontière sud", "zone": "Vallée du Sénégal", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Brakna", "Trarza", "Gorgol", "Hodh Ech Chargui", "Assaba"],
        "caracteristiques": None, "conditions_production": ["Irrigation.", "Ressource partagée."],
        "uses": ["Irrigation.", "Eau potable.", "Hydroélectricité.", "Biodiversité."],
        "economic_importance": "Ressource vivrière + énergie + vie. Voir sources.",
        "etat_exploitation": "Exploité (irrigation, eau, barrages) ; ressource partagée.",
        "actors": ["OMVS", "SMB", "SOMELEC", "Ministère de l'eau"],
        "image": "images/ressources/fleuve-senegal.jpg",
        "image_alt": "Pirogue sur le fleuve Sénégal.",
        "sources": [FAO_MR, OMVS, SMB, WB], "keywords": ["sénégal", "fleuve", "vallée", "omvs", "smb", "irrigation"],
    },
    {
        "slug": "nappes-souterraines",
        "name": "Nappes souterraines",
        "sector": SECTEUR_EAU,
        "summary": "Eaux souterraines ; majorité de l'eau ; bassins (Taoudéni, côtier, alluvial…).",
        "description": (
            "La Mauritanie dépend largement des eaux souterraines. Hydrogéologie : bassin Taoudéni, "
            "bassin côtier, nappes alluviales de la vallée du Sénégal (Rosso, Boghé, Kaédi…), "
            "aquifères (Boulanouar, Bennichab…) ; eaux partiellement fossiles. Ressources estimées "
            "variables selon source ; aucun chiffre dur inventé."
        ),
        "location": {"region": "Mauritanie", "zone": "Bassins + aquifères", "details": "Voir USGS/BGS.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": ["Forages.", "Recharge limitée (zones arides)."],
        "uses": ["Eau potable.", "Agriculture.", "Industrie."],
        "economic_importance": "Ressource vitale en zone aride. Voir sources + année.",
        "etat_exploitation": "Exploité ; sensible (rabattements, eaux fossiles).",
        "actors": ["Ministère de l'eau", "ONS", "SOMELEC"],
        "image": "images/ressources/nappes-souterraines.jpeg",
        "image_alt": "Paysage aride au-dessus d'une zone de nappes souterraines.",
        "sources": [USGS, WB, FAO_MR], "keywords": ["nappes", "souterraine", "aquifère", "eau souterraine", "taoudéni"],
    },
    {
        "slug": "oasis",
        "name": "Oasis",
        "sector": SECTEUR_EAU,
        "summary": "Oasis alimentées par nappes ; base agropastorale ; Sahara/Sahel.",
        "description": (
            "Les oasis sont des points d'eau (nappes) et des milieux agricoles dans le désert. "
            "Elles soutiennent palmeraies (voir Palmeraies de l'Adrar) et élevage. Eau variable ; "
            "sensible. Aucun chiffre inventé."
        ),
        "location": {"region": "Sahara / Sahel", "zone": "Oasis", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Adrar", "Tagant", "Tiris Zemmour", "Inchiri"],
        "caracteristiques": None, "conditions_production": ["Nappes.", "Gestion des oasis."],
        "uses": ["Agriculture.", "Eau.", "Habitat."],
        "economic_importance": "Vie + production dans l'aride. Voir sources.",
        "etat_exploitation": "Exploité ; sensible.",
        "actors": ["Producteurs d'oasis", "CNRADA", "Ministère de l'eau"],
        "image": "images/ressources/oasis-adrar.jpg",
        "image_alt": "Palmeraie et village dans une oasis de l'Adrar.",
        "sources": [FAO_MR, CNRADA, WB], "keywords": ["oasis", "nappes", "sahara", "palmeraie"],
    },
    {
        "slug": "lacs",
        "name": "Lacs",
        "sector": SECTEUR_EAU,
        "summary": "Lacs / retenues d'eau ; ressource + biodiversité.",
        "description": (
            "Mauritanie compte des lacs et retenues (naturels et artificiels). Ressource en eau + "
            "biodiversité + pêche locale. Données précises : voir sources."
        ),
        "location": {"region": "Mauritanie", "zone": "Lacs + retenues", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": [],
        "uses": ["Eau.", "Pêche.", "Agriculture.", "Biodiversité."],
        "economic_importance": "Ressource + écosystème. Voir sources.",
        "etat_exploitation": "Ressource naturelle/aménagée.",
        "actors": ["Ministère de l'eau", "IMROP", "SMB"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Lacs.",
        "sources": [WB, FAO_MR, SMB], "keywords": ["lac", "retenue", "eau", "barrage"],
    },
    {
        "slug": "zones-humides",
        "name": "Zones humides",
        "sector": SECTEUR_EAU,
        "summary": "Zones humides (ex. Banc d'Arguin, Diawling…) ; biodiversité + pêche.",
        "description": (
            "Zones humides d'importance écologique (ex. Banc d'Arguin, Diawling…), souvent "
            "protégées (Ramsar/UNESCO), clés pour la pêche et la biodiversité. Aucun chiffre inventé."
        ),
        "location": {"region": "Côte + fleuve", "zone": "Zones humides protégées", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Dakhlet Nouadhibou", "Trarza", "Brakna"],
        "caracteristiques": None, "conditions_production": [],
        "uses": ["Biodiversité.", "Pêche.", "Tourisme.", "Régulation."],
        "economic_importance": "Écosystème + pêche + protection. Voir sources.",
        "etat_exploitation": "Protégé partiellement.",
        "actors": ["PNBA", "IMROP", "Ministère environnement"],
        "image": "images/ressources/zones-humides.jpeg",
        "image_alt": "Paysage de zone humide avec végétation et dunes.",
        "sources": [PNBA, FAO_MR, IMROP], "keywords": ["zones humides", "wetland", "ramsar", "banc d'arguin", "diawling"],
    },
    {
        "slug": "oueds",
        "name": "Oueds",
        "sector": SECTEUR_EAU,
        "summary": "Cours d'eau temporaires / endoréiques ; écoulement saisonnier.",
        "description": (
            "Les oueds sont des cours d'eau temporaires (écoulements saisonniers) ; beaucoup sont "
            "endoréiques (se perdent dans le désert). Ressource saisonnière. Aucun chiffre inventé."
        ),
        "location": {"region": "Mauritanie", "zone": "Cours d'eau temporaires", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Adrar", "Assaba", "Tagant"], "caracteristiques": None, "conditions_production": ["Saisonnier."],
        "uses": ["Eau saisonnière.", "Recharge."],
        "economic_importance": "Ressource saisonnière locale. Voir sources.",
        "etat_exploitation": "Naturel saisonnier.",
        "actors": ["Ministère de l'eau"],
        "image": None, "image_alt": "Emplacement image à compléter pour la fiche Oueds.",
        "sources": [WB, FAO_MR], "keywords": ["oued", "temporaire", "endoréique", "écoulement"],
    },
]

# ---------------------------------------------------------------------------
# ÉNERGIES RENOUVELABLES (catégorie ajoutée). Potentiel vs projet vs exploité.
# ---------------------------------------------------------------------------
ENERGIES_RENOUVELABLES_RESOURCES = [
    {
        "slug": "solaire",
        "name": "Énergie solaire",
        "sector": SECTEUR_ENERGIES_RENOUVELABLES,
        "summary": "Très fort potentiel solaire (Sahara) ; projets + installations.",
        "description": (
            "Mauritanie a un potentiel solaire excellent. Installations opérationnelles + projets. "
            "Distinction potentiel vs projet vs exploité. Aucun chiffre inventé."
        ),
        "location": {"region": "Mauritanie (notamment nord)", "zone": "Sahara/Sahel", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": [], "caracteristiques": None, "conditions_production": ["Ressource solaire élevée."],
        "uses": ["Électricité.", "Desert to Power.", "Hydrogène vert (projets)."],
        "economic_importance": "Diversification + renouvelable. Voir sources + année.",
        "etat_exploitation": "Exploité (installations) + projets + fort potentiel.",
        "actors": ["SOMELEC", "AfDB", "IWA Green Energy", "Masdar", "IEA"],
        "image": "images/ressources/energie-solaire.png",
        "image_alt": "Panneaux solaires photovoltaïques dans une installation au sol.",
        "sources": [AFDB, IEA, SOMELEC, APIM], "keywords": ["solaire", "solar", "pv", "desert to power"],
    },
    {
        "slug": "eolien",
        "name": "Énergie éolienne",
        "sector": SECTEUR_ENERGIES_RENOUVELABLES,
        "summary": "Bon potentiel éolien ; parcs + projets.",
        "description": (
            "Mauritanie a un bon potentiel éolien. Parcs opérationnels + projets hybrides. "
            "Distinction potentiel vs projet vs exploité. Aucun chiffre inventé."
        ),
        "location": {"region": "Mauritanie", "zone": "Zones ventées", "details": "Voir sources.", "coordinates_note": "Voir sources."},
        "regions": ["Nouakchott-Ouest", "Dakhlet Nouadhibou"], "caracteristiques": None, "conditions_production": ["Ressource éolienne."],
        "uses": ["Électricité.", "Hybride solaire-éolien.", "Hydrogène vert (projets)."],
        "economic_importance": "Diversification + renouvelable. Voir sources + année.",
        "etat_exploitation": "Exploité (parcs) + projets + potentiel.",
        "actors": ["SOMELEC", "AfDB", "IWA Green Energy", "IEA"],
        "image": "images/ressources/energie-eolienne.png",
        "image_alt": "Techniciens devant des éoliennes au coucher du soleil.",
        "sources": [AFDB, IEA, SOMELEC, APIM], "keywords": ["éolien", "wind", "parc éolien"],
    },
]

# ---------------------------------------------------------------------------
# Références d'acteurs miniers (ajouts) — disponibles pour les fiches/liens.
# ---------------------------------------------------------------------------
ACTEURS_MINES = [SNIM, MCM_FQ, TASIAST_KINROSS, APIM]

# Sélection du catalogue public : quatre ressources au maximum par secteur.
RESSOURCES_ESSENTIELLES_PAR_SECTEUR = {
    SECTEUR_MINES: ("fer", "or", "cuivre", "gypse"),
    SECTEUR_AGRICULTURE: ("riz", "dattes", "mil", "niebe"),
    SECTEUR_ELEVAGE: ("dromadaires", "bovins", "ovins", "caprins"),
    SECTEUR_PECHE: ("poissons", "poulpes", "crustaces", "mollusques"),
    SECTEUR_HYDROCARBURES: ("gaz-naturel", "condensats", "greater-tortue-ahmeyim"),
    SECTEUR_EAU: ("fleuve-senegal", "nappes-souterraines", "oasis", "zones-humides"),
    SECTEUR_ENERGIES_RENOUVELABLES: ("solaire", "eolien"),
}


def _selectionner_ressources_essentielles(ressources):
    secteur = ressources[0]["sector"]
    slugs_retenus = set(RESSOURCES_ESSENTIELLES_PAR_SECTEUR[secteur])
    return [ressource for ressource in ressources if ressource["slug"] in slugs_retenus]


MINERAL_RESOURCES = _selectionner_ressources_essentielles(MINERAL_RESOURCES)
AGRICULTURAL_RESOURCES = _selectionner_ressources_essentielles(AGRICULTURAL_RESOURCES)
ELEVAGE_RESOURCES = _selectionner_ressources_essentielles(ELEVAGE_RESOURCES)
PECHE_RESOURCES = _selectionner_ressources_essentielles(PECHE_RESOURCES)
HYDROCARBURES_RESOURCES = _selectionner_ressources_essentielles(HYDROCARBURES_RESOURCES)
EAU_RESOURCES = _selectionner_ressources_essentielles(EAU_RESOURCES)
ENERGIES_RENOUVELABLES_RESOURCES = _selectionner_ressources_essentielles(
    ENERGIES_RENOUVELABLES_RESOURCES
)

# Toutes les ressources, indexées par slug.
RESSOURCES = (
    MINERAL_RESOURCES
    + AGRICULTURAL_RESOURCES
    + ELEVAGE_RESOURCES
    + PECHE_RESOURCES
    + HYDROCARBURES_RESOURCES
    + EAU_RESOURCES
    + ENERGIES_RENOUVELABLES_RESOURCES
)
RESSOURCES_BY_SLUG = {r["slug"]: r for r in RESSOURCES}

# ---------------------------------------------------------------------------
# Chiffres clés VÉRIFIÉS (source + année de référence obligatoires).
# Aucun chiffre inventé. Sources : Banque mondiale (API), SNIM, USGS.
# ---------------------------------------------------------------------------

WB_URL = "https://www.worldbank.org/en/country/mauritania"

CHIFFRES_CLES = [
    # --- Secteur minier ---
    {
        "id": "mineral-rents-gdp",
        "sector": "mines",
        "label": "Rentes minières (part du PIB)",
        "value": "9,6",
        "unit": "% du PIB",
        "year": "2021",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NY.GDP.MINR.RT.ZS",
        "note": "Part des rentes minières dans le PIB.",
    },
    {
        "id": "resource-rents-gdp",
        "sector": "mines",
        "label": "Rentes totales des ressources naturelles (part du PIB)",
        "value": "11,4",
        "unit": "% du PIB",
        "year": "2021",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NY.GDP.TOTL.RT.ZS",
        "note": "Minières + autres ressources naturelles.",
    },
    {
        "id": "snim-iron-ore-2024",
        "sector": "mines",
        "label": "Minerai de fer vendu par SNIM",
        "value": "14,2",
        "unit": "millions de tonnes",
        "year": "2024",
        "source": "SNIM – Rapport d'activité annuel 2024",
        "source_url": "https://www.snim.com/sites/default/files/SNIM_Rapport_activite2024_Ang.pdf",
        "indicator": None,
        "note": "Record : 14,226 millions de tonnes vendues en 2024 (SNIM).",
    },
    {
        "id": "usgs-iron-ore-domestic-2023",
        "sector": "mines",
        "label": "Production domestique de minerai de fer",
        "value": "44",
        "unit": "millions de tonnes",
        "year": "2023",
        "source": "USGS – Mineral Commodity Summaries 2024",
        "source_url": "https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-iron-ore.pdf",
        "indicator": None,
        "note": "Estimation USGS du total produit en Mauritanie (périmètre différent de « vendu par SNIM »).",
    },
    {
        "id": "snim-share-exports",
        "sector": "mines",
        "label": "Part du secteur minier dans les exportations",
        "value": "≈ 37",
        "unit": "% de la valeur des exportations",
        "year": "2024",
        "source": "SNIM / sources sectorielles",
        "source_url": "https://www.snim.com/",
        "indicator": None,
        "note": "Ordre de grandeur cité par des sources sectorielles ; voir SNIM/ITIE pour le détail.",
        "approx": True,
    },
    # --- Secteur agricole ---
    {
        "id": "agri-gdp",
        "sector": "agriculture",
        "label": "Agriculture (part du PIB)",
        "value": "19,9",
        "unit": "% du PIB",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NV.AGR.TOTL.ZS",
        "note": "Valeur ajoutée agricole.",
    },
    {
        "id": "cereal-production",
        "sector": "agriculture",
        "label": "Production de céréales",
        "value": "570 227",
        "unit": "tonnes",
        "year": "2024",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "AG.PRD.CREL.MT",
        "note": "Céréales, toutes espèces.",
    },
    {
        "id": "food-production-index",
        "sector": "agriculture",
        "label": "Indice de production alimentaire",
        "value": "120,9",
        "unit": "(base 100 = 2014-2016)",
        "year": "2024",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "AG.PRD.FOOD.XD",
        "note": "Indice FAO repris par la Banque mondiale.",
    },
    {
        "id": "agricultural-land",
        "sector": "agriculture",
        "label": "Terres agricoles",
        "value": "38,5",
        "unit": "% du territoire",
        "year": "2024",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "AG.LND.AGRI.ZS",
        "note": "Part des terres agricoles.",
    },
    {
        "id": "population",
        "sector": "agriculture",
        "label": "Population",
        "value": "5 315 065",
        "unit": "habitants",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "SP.POP.TOTL",
        "note": "Estimation de la Banque mondiale.",
    },
    # --- Exportations & importance économique ---
    {
        "id": "merchandise-exports",
        "sector": "economie",
        "label": "Exportations de marchandises",
        "value": "4,51",
        "unit": "milliards US$",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "TX.VAL.MRCH.CD.WT",
        "note": "Valeur courante.",
    },
    {
        "id": "exports-gdp",
        "sector": "economie",
        "label": "Exportations (part du PIB)",
        "value": "39,9",
        "unit": "% du PIB",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NE.EXP.GNFS.ZS",
        "note": "Biens et services.",
    },
    {
        "id": "gdp",
        "sector": "economie",
        "label": "PIB",
        "value": "11,7",
        "unit": "milliards US$",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NY.GDP.MKTP.CD",
        "note": "Valeur courante.",
    },
    {
        "id": "gdp-growth",
        "sector": "economie",
        "label": "Croissance du PIB",
        "value": "4,0",
        "unit": "%",
        "year": "2025",
        "source": "Banque mondiale – Mauritanie",
        "source_url": WB_URL,
        "indicator": "NY.GDP.MKTP.KD.ZG",
        "note": "Variation annuelle, prix constants.",
    },
]

# Statistiques « en bref » de la page d'accueil (sous-ensemble vérifié).
CHIFFRES_ACCUEIL = [
    CHIFFRES_CLES[0],   # rentes minières % PIB
    CHIFFRES_CLES[2],   # SNIM fer 2024
    CHIFFRES_CLES[5],   # agriculture % PIB
    CHIFFRES_CLES[6],   # céréales
    CHIFFRES_CLES[9],   # exportations marchandises
]

# ---------------------------------------------------------------------------
# GÉOGRAPHIE : régions et zones
# Mauritanie : 15 wilayas. Informations géographiques générales.
# ---------------------------------------------------------------------------

REGIONS = [
    {"name": "Adrar", "type": "Désert, oasis", "note": "Palmeraies d'oasis, or, dattes."},
    {"name": "Assaba", "type": "Sahel", "note": "Céréales sahéliennes (mil, sorgho)."},
    {"name": "Brakna", "type": "Vallée du Sénégal", "note": "Riziculture, légumes."},
    {"name": "Dakhlet Nouadhibou", "type": "Côte atlantique", "note": "Port Nouadhibou, gypse, sel, exports miniers."},
    {"name": "Gorgol", "type": "Vallée du Sénégal / Sahel", "note": "Riz, céréales."},
    {"name": "Guidimaka", "type": "Vallée du Sénégal", "note": "Agriculture de vallée."},
    {"name": "Hodh Ech Chargui", "type": "Sahel oriental", "note": "Céréales, élevage."},
    {"name": "Hodh El Gharbi", "type": "Sahel", "note": "Mil, sorgho."},
    {"name": "Inchiri", "type": "Désert", "note": "Or (Tasiast), cuivre (Akjoujt)."},
    {"name": "Nouakchott-Nord", "type": "Capitale", "note": "Maraîchage périurbain."},
    {"name": "Nouakchott-Ouest", "type": "Capitale", "note": "Maraîchage, légumes."},
    {"name": "Nouakchott-Sud", "type": "Capitale", "note": "Maraîchage périurbain."},
    {"name": "Tagant", "type": "Plateau, oasis", "note": "Dattes, céréales."},
    {"name": "Tiris Zemmour", "type": "Désert du nord", "note": "Fer (Zouérat, F'Dérik), or, sel."},
    {"name": "Trarza", "type": "Vallée du Sénégal / côte", "note": "Riz, dattes, maraîchage."},
]

# Zones minières et agricoles principales (liens vers fiches).
ZONES = [
    {
        "name": "Tiris Zemmour",
        "kind": "Mines",
        "geo": "Nord désertique ; chemin de fer vers Nouadhibou.",
        "resources": ["fer", "or", "sel"],
        "note": "Zouérat / F'Dérik ; gisements ferrugineux SNIM.",
    },
    {
        "name": "Dakhlet Nouadhibou",
        "kind": "Mines + port",
        "geo": "Côte atlantique ; grand port d'exportation.",
        "resources": ["poissons", "fer", "gypse", "sel"],
        "note": "Port de Nouadhibou ; gypse ; sel.",
    },
    {
        "name": "Inchiri",
        "kind": "Mines",
        "geo": "Ouest désertique.",
        "resources": ["or", "cuivre"],
        "note": "Tasiast (or) ; Akjoujt (cuivre).",
    },
    {
        "name": "Vallée du Sénégal",
        "kind": "Agriculture",
        "geo": "Fleuve Sénégal ; périmètres irrigués SMB/OMVS.",
        "resources": ["riz", "mais", "ble", "legumes"],
        "note": "Riziculture irriguée ; maraîchage.",
    },
    {
        "name": "Sahel (Assaba, Hodh, Tagant, Brakna…)",
        "kind": "Agriculture",
        "geo": "Ceinture sahélienne pluviale.",
        "resources": ["mil", "sorgho", "mais"],
        "note": "Céréales pluviales.",
    },
    {
        "name": "Oasis (Adrar, Tagant, Trarza…)",
        "kind": "Agriculture",
        "geo": "Palmeraies d'oasis au sud et au centre.",
        "resources": ["oasis", "dattes", "legumes"],
        "note": "Dattes ; production locale.",
    },
    {
        "name": "Nouakchott",
        "kind": "Agriculture périurbaine",
        "geo": "Capitale côtière.",
        "resources": ["cultures-maraicheres", "legumes", "dattes"],
        "note": "Maraîchage périurbain sous irrigation.",
    },
]

# ---------------------------------------------------------------------------
# Contenu éditorial (À propos)
# ---------------------------------------------------------------------------

APROPOS = {
    "mission": (
        "Valoriser et documenter les richesses minières et agricoles de la Mauritanie : "
        "fiches claires, localisation, usages, importance économique et sources "
        "documentaires, au service du public, des étudiants et des professionnels."
    ),
    "objectifs": [
        "Présenter les principales ressources minières documentées.",
        "Présenter les principales productions agricoles.",
        "Renseigner sur localisation, caractéristiques, usages et importance économique.",
        "Afficher des statistiques vérifiées avec source et année.",
        "Relier ressources, régions et sources officielles.",
    ],
    "sources": SOURCES_GENERALES,
    "limites": [
        "Aucune donnée inventée : ce qui n'est pas vérifiable est signalé comme incertain.",
        "Les volumes de production varient selon les années, les sources et les périmètres.",
        "Les chiffres affichés citent leur source et leur année ; se référer aux sources pour la valeur à jour.",
        "Les photographies illustrent certaines ressources ; l'absence de photo ne signifie pas l'absence de ressource.",
        "Ce site est informatif ; il ne remplace pas les documents officiels (SNIM, FAO, ONS, Banque mondiale, ITIE).",
    ],
}

SITE = {
    "name": "RIM RESSOURCES",
    "slogan": "Découvrez les richesses de la Mauritanie.",
    "description": (
        "Explorez les ressources minières, agricoles et naturelles de la Mauritanie : "
        "fiches documentées, régions, usages, chiffres clés et sources."
    ),
}
