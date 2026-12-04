"""Tests RIM RESSOURCES : routes, 404, recherche, filtres, données vérifiées."""
from django.test import TestCase
from django.urls import reverse

from . import data


class RoutesTest(TestCase):
    def test_page_entree_avec_photo_cotiere_et_bouton_brandak(self):
        r = self.client.get(reverse("landing"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Au cœur des ressources de la Mauritanie")
        self.assertContains(r, "plage-pirogues.jpg")
        self.assertContains(r, "continuer-brandak-crop.png")
        self.assertContains(r, 'href="/accueil/"')

    def test_accueil(self):
        r = self.client.get(reverse("accueil"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "RIM RESSOURCES")
        self.assertContains(r, 'src="/static/images/logo-rim-ressources.png"')
        self.assertContains(r, "Explorer les ressources")
        self.assertContains(r, "Parcours de découverte")
        self.assertNotContains(r, "og:image")
        self.assertNotContains(r, "twitter:image")
        self.assertNotContains(r, 'rel="icon"')
        self.assertContains(r, data.SITE["slogan"])

    def test_mines(self):
        r = self.client.get(reverse("mines"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'src="/static/images/ressources/fer-snim.jpg"')
        for name in ["Fer", "Or", "Cuivre", "Gypse"]:
            self.assertContains(r, name)

    def test_agriculture(self):
        r = self.client.get(reverse("agriculture"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'src="/static/images/ressources/riz-vallee-senegal.jpeg"')
        for name in ["Riz", "Dattes", "Mil", "Niébé"]:
            self.assertContains(r, name)
        for name in ["Sorgho", "Maïs", "Blé", "Légumes", "Cultures maraîchères", "Gomme arabique", "Palmeraies de l'Adrar"]:
            self.assertNotContains(r, name)
        self.assertContains(r, "Poissons")
        self.assertContains(r, "Gaz naturel")
        self.assertContains(r, "Énergies renouvelables")

    def test_toutes_les_fiches_minieres(self):
        for res in data.MINERAL_RESOURCES:
            r = self.client.get(reverse("detail_ressource", kwargs={"slug": res["slug"]}))
            self.assertEqual(r.status_code, 200, res["slug"])
            self.assertContains(r, res["name"])
            self.assertContains(r, f'property="og:title" content="{res["name"]} — RIM RESSOURCES"')
            self.assertContains(r, "Sources documentaires")
            self.assertContains(r, "Ressources similaires")

    def test_toutes_les_fiches_agricoles(self):
        for res in data.AGRICULTURAL_RESOURCES:
            r = self.client.get(reverse("detail_ressource", kwargs={"slug": res["slug"]}))
            self.assertEqual(r.status_code, 200, res["slug"])
            self.assertContains(r, res["name"], html=True)

    def test_geographie(self):
        r = self.client.get(reverse("geographie"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Tiris Zemmour")
        self.assertContains(r, "images/ressources/fer-snim.jpg")
        self.assertContains(r, "images/ressources/peche-nouadhibou.jpg")
        self.assertContains(r, "images/ressources/oasis-adrar.jpg")

    def test_page_mon_espace_supprimee(self):
        r = self.client.get("/mon-espace/")
        self.assertEqual(r.status_code, 404)

    def test_chiffres_cles(self):
        r = self.client.get(reverse("chiffres_cles"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Source")
        self.assertContains(r, "Année de référence")

    def test_apropos(self):
        r = self.client.get(reverse("apropos"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Mission")
        self.assertContains(r, "Limites")

    def test_detournement_visible(self):
        r = self.client.get(reverse("accueil"))
        self.assertContains(r, "Détournement Brandak")
        self.assertContains(r, "Une fiche du fer inspirée de l’identité Brandak")
        self.assertContains(r, 'aria-controls="p-localisation"')

    def test_template_heritage(self):
        r = self.client.get(reverse("accueil"))
        self.assertContains(r, "<!DOCTYPE html>")

    def test_aperçus_sociaux_sans_image(self):
        for route in ["accueil", "mines", "agriculture", "recherche", "geographie", "chiffres_cles", "apropos"]:
            r = self.client.get(reverse(route))
            self.assertEqual(r.status_code, 200, route)
            self.assertNotContains(r, "og:image", msg_prefix=route)
            self.assertNotContains(r, "twitter:image", msg_prefix=route)


class NotFoundTest(TestCase):
    def test_ressource_inconnue_404(self):
        r = self.client.get(reverse("detail_ressource", kwargs={"slug": "inexistant"}))
        self.assertEqual(r.status_code, 404)

    def test_route_inconnue_404(self):
        r = self.client.get("/cette-page-nexiste-pas/")
        self.assertEqual(r.status_code, 404)


class RechercheTest(TestCase):
    def test_recherche_par_nom(self):
        r = self.client.get(reverse("recherche"), {"q": "fer"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Fer")

    def test_recherche_sans_resultat(self):
        r = self.client.get(reverse("recherche"), {"q": "zzzzzz"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Aucune ressource")

    def test_filtre_par_secteur_mines(self):
        r = self.client.get(reverse("recherche"), {"sector": "mines"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Fer")
        self.assertNotContains(r, "Cultures maraîchères")

    def test_filtre_par_secteur_agriculture(self):
        r = self.client.get(reverse("recherche"), {"sector": "agriculture"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Dattes")
        self.assertNotContains(r, "Gypse")


class DonneesVerifieesTest(TestCase):
    def test_chaque_ressource_a_des_sources(self):
        for res in data.RESSOURCES:
            self.assertTrue(res["sources"], res["slug"])
            for src in res["sources"]:
                self.assertTrue(src.get("label"))
                self.assertTrue(src.get("url", "").startswith("http"))

    def test_chiffres_cles_ont_source_et_annee(self):
        for chiffre in data.CHIFFRES_CLES:
            self.assertTrue(chiffre["source"], chiffre["id"])
            self.assertTrue(chiffre["source_url"].startswith("http"), chiffre["id"])
            self.assertTrue(chiffre["year"], chiffre["id"])
            self.assertTrue(chiffre["value"], chiffre["id"])

    def test_agriculture_complete(self):
        slugs = {r["slug"] for r in data.AGRICULTURAL_RESOURCES}
        self.assertEqual(slugs, {"riz", "dattes", "mil", "niebe"})

    def test_mines_obligatoires(self):
        slugs = {r["slug"] for r in data.MINERAL_RESOURCES}
        self.assertEqual(slugs, {"fer", "or", "cuivre", "gypse"})


class AjoutsCiblesTest(TestCase):
    """Mise à jour ciblée : ressources manquantes ajoutées, sans doublon, rien inventé."""

    def test_pas_de_doublons(self):
        slugs = [r["slug"] for r in data.RESSOURCES]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_mines_ajoutees(self):
        slugs = {r["slug"] for r in data.MINERAL_RESOURCES}
        self.assertEqual(slugs, {"fer", "or", "cuivre", "gypse"})

    def test_agriculture_ajoutee(self):
        slugs = {r["slug"] for r in data.AGRICULTURAL_RESOURCES}
        self.assertIn("niebe", slugs)
        self.assertNotIn("gomme-arabique", slugs)
        self.assertNotIn("palmeraies-adrar", slugs)

    def test_nouvelles_categories(self):
        sectors = {r["sector"] for r in data.RESSOURCES}
        for sec in ["elevage", "peche", "hydrocarbures", "eau", "energies_renouvelables"]:
            self.assertIn(sec, sectors)
        for sector, expected_slugs in data.RESSOURCES_ESSENTIELLES_PAR_SECTEUR.items():
            with self.subTest(sector=sector):
                visibles = {r["slug"] for r in data.RESSOURCES if r["sector"] == sector}
                self.assertEqual(visibles, set(expected_slugs))
                self.assertLessEqual(len(visibles), 4)

    def test_nouvelles_fiches_200_et_sources(self):
        nouvelles = ["niebe", "greater-tortue-ahmeyim", "fleuve-senegal"]
        for slug in nouvelles:
            r = self.client.get(reverse("detail_ressource", kwargs={"slug": slug}))
            self.assertEqual(r.status_code, 200, slug)
            self.assertTrue(data.RESSOURCES_BY_SLUG[slug]["sources"], slug)
            self.assertTrue(data.RESSOURCES_BY_SLUG[slug]["etat_exploitation"], slug)

    def test_ressources_retirees_du_catalogue_sont_introuvables(self):
        retirees = [
            "sel", "phosphate", "uranium", "quartz", "zinc", "plomb", "manganese",
            "sorgho", "mais", "ble", "legumes", "cultures-maraicheres",
            "gomme-arabique", "palmeraies-adrar", "lait", "viande", "cuir", "peaux",
            "banc-d-arguin", "ocean-atlantique", "lacs", "oueds",
        ]
        for slug in retirees:
            with self.subTest(slug=slug):
                response = self.client.get(reverse("detail_ressource", kwargs={"slug": slug}))
                self.assertEqual(response.status_code, 404)

    def test_emplacement_photo_present_dans_chaque_fiche(self):
        for ressource in data.RESSOURCES:
            r = self.client.get(reverse("detail_ressource", kwargs={"slug": ressource["slug"]}))
            self.assertEqual(r.status_code, 200, ressource["slug"])
            if ressource.get("image"):
                self.assertContains(r, f'src="/static/{ressource["image"]}"', msg_prefix=ressource["slug"])
            else:
                self.assertContains(r, "Image non disponible", msg_prefix=ressource["slug"])
            self.assertNotContains(r, "data-bookmark-toggle", msg_prefix=ressource["slug"])

    def test_photos_fournies_affichees_sur_les_fiches_correspondantes(self):
        images = {
            "fer": "images/ressources/fer-snim.jpg",
            "or": "images/ressources/or-pepite.png",
            "cuivre": "images/ressources/cuivre.jpeg",
            "gypse": "images/ressources/gypse.jpg",
            "dattes": "images/ressources/dattes.jpeg",
            "mil": "images/ressources/mil.jpeg",
            "dromadaires": "images/ressources/dromadaires.jpeg",
            "bovins": "images/ressources/bovins.jpeg",
            "ovins": "images/ressources/ovins.jpeg",
            "caprins": "images/ressources/caprins.jpeg",
            "niebe": "images/ressources/niebe.png",
            "poissons": "images/ressources/peche-nouadhibou.jpg",
            "poulpes": "images/ressources/poulpes.jpeg",
            "crustaces": "images/ressources/crustaces.png",
            "mollusques": "images/ressources/mollusques.png",
            "gaz-naturel": "images/ressources/gaz-naturel.png",
            "condensats": "images/ressources/condensats.png",
            "greater-tortue-ahmeyim": "images/ressources/gta-offshore.jpg",
            "solaire": "images/ressources/energie-solaire.png",
            "eolien": "images/ressources/energie-eolienne.png",
            "riz": "images/ressources/riz-vallee-senegal.jpeg",
            "fleuve-senegal": "images/ressources/fleuve-senegal.jpg",
            "nappes-souterraines": "images/ressources/nappes-souterraines.jpeg",
            "zones-humides": "images/ressources/zones-humides.jpeg",
            "oasis": "images/ressources/oasis-adrar.jpg",
        }
        for slug, image in images.items():
            with self.subTest(ressource=slug):
                self.assertEqual(data.RESSOURCES_BY_SLUG[slug]["image"], image)
                response = self.client.get(reverse("detail_ressource", kwargs={"slug": slug}))
                self.assertContains(response, f'src="/static/{image}"')

    def test_filtre_secteur_etendu(self):
        r = self.client.get(reverse("recherche"), {"sector": "elevage"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Dromadaires")

    def test_gta_partage_senegalais_honnete(self):
        r = self.client.get(reverse("detail_ressource", kwargs={"slug": "greater-tortue-ahmeyim"}))
        self.assertContains(r, "PETROSEN")
