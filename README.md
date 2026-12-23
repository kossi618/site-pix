# Ressources Pix

> **EN:** A static website listing online tools to help with the practical questions of Pix (the French digital skills certification). Pages are generated from a JSON file with a Python script and hosted on GitHub Pages. This site is not affiliated with Pix.

Site en ligne : https://kossi618.github.io/site-pix/

## Présentation

Ce site regroupe des outils en ligne utiles pour traiter les questions pratiques de Pix (géolocaliser une photo, lire des métadonnées, vérifier un lien suspect…), avec un mode d'emploi court pour chacun. Il ne contient ni questions ni corrigés, et n'est pas affilié à Pix.

## Technologies

- **Python** : génération des pages et vérification des liens
- **JSON** : stockage des fiches d'outils
- **HTML / CSS / JavaScript** : pages, thème sombre, recherche en direct
- **GitHub Pages** : hébergement
- **GitHub Actions** : vérification mensuelle des liens
- **GoatCounter** : statistiques de visite anonymes, sans cookies

## Structure du projet

```
site-pix/
├── data/outils.json        # toutes les fiches d'outils
├── generer.py              # génère les pages HTML dans docs/
├── verifier_liens.py       # teste les liens de outils.json
├── docs/                   # site généré, publié par GitHub Pages
└── .github/workflows/      # vérification mensuelle automatique
```

## Fonctionnement

`generer.py` lit `data/outils.json` et produit dans `docs/` la page d'accueil, une page par tâche, la page « À propos », la page 404 et le `sitemap.xml`.

```
python generer.py
```

Le dossier `docs/` est ensuite publié avec `git push`. GitHub Pages met le site à jour en une à deux minutes.

## Ajouter un outil

Chaque fiche de `data/outils.json` contient ces champs :

| Champ | Rôle |
|---|---|
| `id` | identifiant unique, en minuscules |
| `nom` | nom affiché |
| `lien` | adresse de l'outil |
| `domaine` | domaine Pix (clé de `DOMAINES` dans `generer.py`) |
| `tache` | type de tâche (clé de `TACHES` dans `generer.py`) |
| `description` | présentation en une phrase |
| `mode_emploi` | liste de 2 à 3 étapes |
| `verifie_le` | date du dernier test de l'outil (AAAA-MM-JJ) |

Pour une nouvelle tâche, ajouter aussi une entrée dans `TACHES` (`generer.py`). Après chaque ajout :

```
python verifier_liens.py
python generer.py
```

## Vérification des liens

`verifier_liens.py` teste chaque lien et signale ceux qui sont cassés. Un workflow GitHub Actions le lance le 1er de chaque mois et échoue si un lien est cassé. Les sites qui bloquent les robots sont listés dans `VERIFIES_A_LA_MAIN` après contrôle manuel.