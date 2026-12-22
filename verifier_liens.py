import json
from pathlib import Path
import sys
import requests

DONNEES = Path(__file__).parent / "data" / "outils.json"
EN_TETES = {"User-Agent": "Mozilla/5.0 (verificateur de liens du site Pix)"}

# Ces codes veulent souvent dire "le site bloque les robots", pas "lien cassé"
CODES_A_VERIFIER = {401, 403, 429, 999}
# Liens contrôlés à la main : le site bloque les robots mais fonctionne
VERIFIES_A_LA_MAIN = {"tineye", "pixabay"}


def tester(url):
    """Renvoie (statut, detail) pour une adresse."""
    try:
        rep = requests.get(
            url, headers=EN_TETES, timeout=10, allow_redirects=True, stream=True
        )
        code = rep.status_code
        rep.close()
        return code, ""
    except requests.exceptions.RequestException as erreur:
        return None, type(erreur).__name__


def classer(code):
    if code is None:
        return "CASSÉ"
    if 200 <= code < 400:
        return "OK"
    if code in CODES_A_VERIFIER:
        return "À VÉRIFIER À LA MAIN"
    return "CASSÉ"


def main():
    with open(DONNEES, encoding="utf-8") as f:
        outils = json.load(f)

    casses = []
    a_verifier = []
    for outil in outils:
        code, detail = tester(outil["lien"])
        etat = classer(code)
        infos = code if code is not None else detail
        print(f"[{etat}] {outil['nom']} ({infos})")
        if outil["id"] in VERIFIES_A_LA_MAIN:
            continue
        if etat == "CASSÉ":
            casses.append(outil["nom"])
        elif etat != "OK":
            a_verifier.append(outil["nom"])

    print()
    if a_verifier:
        print(f"À vérifier à la main : {', '.join(a_verifier)}")
    if casses:
        print(f"Liens cassés : {', '.join(casses)}")
        sys.exit(1)
    print("Aucun lien cassé.")

if __name__ == "__main__":
    main()