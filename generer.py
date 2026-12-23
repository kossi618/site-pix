import json
from html import escape
from pathlib import Path

RACINE = Path(__file__).parent
DONNEES = RACINE / "data" / "outils.json"
SORTIE = RACINE / "docs"
BASE_URL = "https://kossi618.github.io/site-pix/"
LIEN_FORMULAIRE = "https://docs.google.com/forms/d/e/1FAIpQLSfxXrDH6cOVzBvvagxSFesfHbX2OX0yYGHlP9pBJOVpCzs9EQ/viewform"

TACHES = {
    "geolocaliser-une-photo": {
        "titre": "Géolocaliser une photo",
        "intro": "Comment retrouver le lieu où une photo a été prise.",
    },
    "recherche-inversee-image": {
        "titre": "Recherche inversée d'image",
        "intro": "Comment retrouver l'origine d'une image.",
    },
    "lire-les-metadonnees": {
        "titre": "Lire les métadonnées d'une photo",
        "intro": "Comment voir la date, l'appareil et la position d'une photo.",
    },
    "verifier-une-information": {
        "titre": "Vérifier une information ou un site",
        "intro": "Comment contrôler une source ou une date.",
    },
        "proteger-ses-comptes": {
        "titre": "Protéger ses comptes et mots de passe",
        "intro": "Comment vérifier et renforcer la sécurité de ses comptes.",
    },
    "verifier-un-lien-ou-un-fichier": {
        "titre": "Vérifier un lien ou un fichier suspect",
        "intro": "Comment savoir si un lien ou un fichier est dangereux.",
    },
    "retoucher-ou-convertir": {
        "titre": "Retoucher une image ou convertir un fichier",
        "intro": "Comment modifier une image ou changer le format d'un document.",
    },
    "trouver-des-images-libres": {
        "titre": "Trouver des images libres de droits",
        "intro": "Où trouver des images que l'on peut réutiliser légalement.",
    },
        "collaborer-en-ligne": {
        "titre": "Collaborer et s'organiser en ligne",
        "intro": "Comment travailler à plusieurs sur un document et fixer une date.",
    },
    "proteger-sa-vie-privee": {
        "titre": "Protéger sa vie privée en ligne",
        "intro": "Comment voir ce que son navigateur ou ses applications révèlent.",
    },
    "creer-un-visuel": {
        "titre": "Créer un schéma ou un visuel",
        "intro": "Comment réaliser un diagramme, une affiche ou une présentation.",
    },
}
DOMAINES = {
    "information-et-donnees": "Information et données",
    "communication-et-collaboration": "Communication et collaboration",
    "creation-de-contenu": "Création de contenu",
    "protection-et-securite": "Protection et sécurité",
    "environnement-numerique": "Environnement numérique",
}


def charger_outils():
    with open(DONNEES, encoding="utf-8") as f:
        return json.load(f)


def page(titre, description, contenu):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
  <title>{escape(titre)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="{BASE_URL}favicon.svg" type="image/svg+xml">
  <meta name="google-site-verification" content="1JW4u8S1OKE3u3ciZxw1cEHypC9Ni74TXUB9QNoRKU8" />
   <meta name="google-site-verification" content="1JW4u8S1OKE3u3ciZxw1cEHypC9Ni74TXUB9QNoRKU8" />
  <script data-goatcounter="https://kossi618-pix.goatcounter.com/count"async src="//gc.zgo.at/count.js"></script>
</head>
<body>
  <header><a href="index.html">Ressources Pix</a></header>
  {contenu}
    <footer>
    Site non affilié à Pix. Statistiques de visite anonymes, sans cookies.<br>
    <a href="{LIEN_FORMULAIRE}" target="_blank" rel="noopener">Proposer un outil ou signaler un problème</a>
  </footer>
</body>
</html>"""

def date_fr(iso):
    annee, mois, jour = iso.split("-")
    return f"{jour}/{mois}/{annee}"
def fiche_html(outil):
    etapes = "".join(f"<li>{escape(e)}</li>" for e in outil["mode_emploi"])
    verif = ""
    if outil.get("verifie_le"):
        verif = f'<p class="verif">Vérifié le {date_fr(outil["verifie_le"])}</p>'
    return f"""
    <article>
      <h2><a href="{escape(outil['lien'])}" target="_blank" rel="noopener">{escape(outil['nom'])}</a></h2>
      <p>{escape(outil['description'])}</p>
      <ol>{etapes}</ol>
      {verif}
    </article>"""


def generer_page_tache(cle, infos, outils):
    fiches = [o for o in outils if o["tache"] == cle]
    contenu = f"""
  <h1>{escape(infos['titre'])}</h1>
  <p>{escape(infos['intro'])}</p>
  {''.join(fiche_html(o) for o in fiches)}
  <p><a href="index.html">← Toutes les tâches</a></p>"""
    html = page(
        f"{infos['titre']} : outils et méthode | Ressources Pix",
        infos["intro"],
        contenu,
    )
    (SORTIE / f"{cle}.html").write_text(html, encoding="utf-8")

SCRIPT_RECHERCHE = """
<script>
  const champ = document.getElementById("recherche");
  const cartes = document.querySelectorAll(".taches a");
  const sections = document.querySelectorAll("section");
  const aucun = document.getElementById("aucun-resultat");

  const normaliser = (t) =>
    t.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();

  champ.addEventListener("input", () => {
    const mots = normaliser(champ.value).split(/\\s+/).filter(Boolean);
    let visibles = 0;
    cartes.forEach((carte) => {
      const texte = normaliser(carte.dataset.recherche);
      const ok = mots.every((m) => texte.includes(m));
      carte.hidden = !ok;
      if (ok) visibles++;
    });
    sections.forEach((s) => {
      s.hidden = ![...s.querySelectorAll(".taches a")].some((c) => !c.hidden);
    });
    aucun.hidden = visibles > 0;
  });
</script>
"""
def generer_index(outils):
    blocs = []
    for cle_dom, titre_dom in DOMAINES.items():
        liens = []
        for cle, infos in TACHES.items():
            fiches = [
                o for o in outils
                if o["tache"] == cle and o["domaine"] == cle_dom
            ]
            if fiches:
                mots = " ".join(
                    [infos["titre"], infos["intro"]]
                    + [o["nom"] + " " + o["description"] for o in fiches]
                )
                liens.append(
                    f'<a href="{cle}.html" data-recherche="{escape(mots)}">'
                    f'<strong>{escape(infos["titre"])}</strong>'
                    f'<span>{escape(infos["intro"])}</span></a>'
                )
        if liens:
            blocs.append(
                f'<section><h2>{escape(titre_dom)}</h2>'
                f'<nav class="taches">{"".join(liens)}</nav></section>'
            )

    contenu = f"""
  <h1>Ressources pour Pix</h1>
  <p>Les outils utiles pour traiter les questions pratiques de Pix, classés par domaine puis par type de tâche.</p>
  <input type="search" id="recherche" placeholder="Rechercher un outil ou une tâche (ex. métadonnées, VirusTotal…)" aria-label="Rechercher">
  <p id="aucun-resultat" hidden>Aucun résultat. Essaie un autre mot, ou propose un outil avec le formulaire en bas de page.</p>
  {''.join(blocs)}
  {SCRIPT_RECHERCHE}"""
    html = page(
        "Ressources pour Pix : outils et méthodes",
        "Outils et méthodes pour réussir les épreuves pratiques de Pix.",
        contenu,
    )
    (SORTIE / "index.html").write_text(html, encoding="utf-8")
def generer_sitemap(outils):
        pages = [""] + [
        f"{cle}.html"
        for cle in TACHES
        if any(o["tache"] == cle for o in outils)] + ["a-propos.html"]
        lignes = "".join(f"  <url><loc>{BASE_URL}{p}</loc></url>\n" for p in pages)
        xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{lignes}</urlset>\n"
        )
        (SORTIE / "sitemap.xml").write_text(xml, encoding="utf-8")

def generer_a_propos():
    contenu = f"""
  <h1>À propos</h1>
  <p>Ce site regroupe des outils utiles pour traiter les questions pratiques de Pix, avec un mode d'emploi court pour chacun.</p>
  <p>Il n'est pas affilié à Pix et ne contient ni questions ni corrigés : uniquement des ressources et des méthodes.</p>
  <p>Il est réalisé et mis à jour par un étudiant en informatique. Les statistiques de visite sont anonymes et sans cookies.</p>
  <p>Un outil manque ou un lien est cassé ? <a href="{LIEN_FORMULAIRE}" target="_blank" rel="noopener">Dis-le-moi avec ce formulaire</a>.</p>"""
    html = page(
        "À propos | Ressources Pix",
        "À propos du site de ressources pour Pix.",
        contenu,
    )
    (SORTIE / "a-propos.html").write_text(html, encoding="utf-8")


def generer_404():
    contenu = """
  <h1>Page introuvable</h1>
  <p>Cette page n'existe pas ou a changé d'adresse.</p>
  <p><a href="index.html">Retour à l'accueil</a></p>"""
    html = page("Page introuvable | Ressources Pix", "Page introuvable.", contenu)
    # La 404 peut s'afficher depuis n'importe quelle adresse : liens absolus
    for fichier in ("style.css", "index.html", "a-propos.html"):
        html = html.replace(f'href="{fichier}"', f'href="{BASE_URL}{fichier}"')
    (SORTIE / "404.html").write_text(html, encoding="utf-8")
if __name__ == "__main__":
    SORTIE.mkdir(exist_ok=True)
    outils = charger_outils()
    generer_index(outils)
    for cle, infos in TACHES.items():
        generer_page_tache(cle, infos, outils)
    generer_sitemap(outils)
    print("Site généré dans docs/")
    generer_sitemap(outils)
    generer_a_propos()
    generer_404()
    print("Site généré dans docs/")