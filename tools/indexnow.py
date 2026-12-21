#!/usr/bin/env python3
"""Meldt alle pagina's uit sitemap.xml aan bij IndexNow (Bing, Yandex, Seznam, Naver e.a.).

Gebruik:  python tools/indexnow.py            alle URL's uit de sitemap
          python tools/indexnow.py /loon/     alleen deze pagina('s)

Draai dit nadat een wijziging live staat op tribecrew.nl. De sleutel staat in het
bestand <sleutel>.txt in de root van de site; zonder dat bestand weigert IndexNow.
Google doet niet mee aan IndexNow: daar gaat het via de sitemap in Search Console.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "tribecrew.nl"

sleutel = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
if len(sys.argv) > 1:
    urls = [f"https://{HOST}{a if a.startswith('/') else '/' + a}" for a in sys.argv[1:]]
else:
    urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))

data = json.dumps({"host": HOST, "key": sleutel, "keyLocation": f"https://{HOST}/{sleutel}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=data,
                             headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"{r.status}: {len(urls)} URL's aangemeld bij IndexNow")
except urllib.error.HTTPError as e:
    uitleg = {400: "verzoek klopt niet", 403: "sleutel niet gevonden of klopt niet (staat het .txt-bestand al live?)",
              422: "URL's horen niet bij de host of sleutel klopt niet", 429: "te vaak, probeer later"}.get(e.code, "")
    print(f"{e.code}: {uitleg}")
    sys.exit(1)
