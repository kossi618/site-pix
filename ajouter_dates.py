import json
from datetime import date
from pathlib import Path

chemin = Path("data/outils.json")
outils = json.loads(chemin.read_text(encoding="utf-8"))

aujourdhui = date.today().isoformat()
for outil in outils:
    outil["verifie_le"] = aujourdhui

chemin.write_text(
    json.dumps(outils, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"{len(outils)} fiches datées du {aujourdhui}")