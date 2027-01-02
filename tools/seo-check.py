#!/usr/bin/env python3
"""SEO-check voor tribecrew.nl. Alleen de standaardbibliotheek van Python.

Gebruik:
  python tools/seo-check.py            alle HTML-pagina's in de repo controleren
  python tools/seo-check.py --live     ook de live site (tribecrew.nl) langs: laadt elke sitemap-URL
  python tools/seo-check.py --stil     alleen fouten en waarschuwingen tonen

Exitcode 0 = geen fouten (waarschuwingen mogen), 1 = er zijn fouten.
"""
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tribecrew.nl"
OVERSLAAN = {"tools", ".git", "node_modules"}
TITEL = (30, 65)        # tekens
OMSCHRIJVING = (70, 160)
JOB_VERPLICHT = ["title", "description", "datePosted", "hiringOrganization", "jobLocation"]
JOB_AANBEVOLEN = ["baseSalary", "employmentType", "identifier", "directApply"]

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self._in = None
        self.meta = {}
        self.links = []          # (rel, href)
        self.hrefs = []
        self.imgs = []
        self.ids = set()
        self.h1 = []
        self._h1 = None
        self.ld = []
        self._ld = None
        self.summaries = []
        self._sum = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in = "title"
        elif tag == "meta":
            k = a.get("name") or a.get("property") or a.get("http-equiv")
            if k:
                self.meta[k] = a.get("content", "")
        elif tag == "link":
            self.links.append((a.get("rel", ""), a.get("href", "")))
        elif tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "h1":
            self._h1 = ""
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld = ""
        elif tag == "summary":
            self._sum = ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in = None
        elif tag == "h1" and self._h1 is not None:
            self.h1.append(self._h1.strip())
            self._h1 = None
        elif tag == "script" and self._ld is not None:
            self.ld.append(self._ld)
            self._ld = None
        elif tag == "summary" and self._sum is not None:
            self.summaries.append(" ".join(self._sum.split()))
            self._sum = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        if self._h1 is not None:
            self._h1 += data
        if self._ld is not None:
            self._ld += data
        if self._sum is not None:
            self._sum += data


def html_bestanden():
    for p in sorted(x for x in ROOT.rglob("*.html") if ".claude" not in x.parts):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in OVERSLAAN or rel.name.startswith("_"):
            continue
        yield p


def url_van(p):
    rel = p.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return SITE + "/" + rel[: -len("index.html")]
    return SITE + "/" + rel


def bestand_van(pad):
    """URL-pad (/vacatures/bar/) -> bestand op schijf, of None."""
    pad = pad.split("?")[0]
    kandidaat = ROOT / pad.lstrip("/")
    if pad.endswith("/"):
        kandidaat = kandidaat / "index.html"
    return kandidaat if kandidaat.is_file() else None


def ld_types(obj):
    if isinstance(obj, list):
        for x in obj:
            yield from ld_types(x)
    elif isinstance(obj, dict):
        if "@graph" in obj:
            yield from ld_types(obj["@graph"])
        if "@type" in obj:
            yield obj


class Rapport:
    def __init__(self):
        self.fout = 0
        self.waarsch = 0

    def regel(self, soort, tekst):
        if soort == "X":
            self.fout += 1
            print(f"   ✗ FOUT   {tekst}")
        elif soort == "!":
            self.waarsch += 1
            print(f"   ! LET OP {tekst}")
        elif not STIL:
            print(f"   ✓        {tekst}")


STIL = "--stil" in sys.argv


def check_job(r, j, url):
    for k in JOB_VERPLICHT:
        if not j.get(k):
            r.regel("X", f"JobPosting mist verplicht veld '{k}'")
    for k in JOB_AANBEVOLEN:
        if k not in j:
            r.regel("!", f"JobPosting mist aanbevolen veld '{k}'")
    org = j.get("hiringOrganization") or {}
    if not org.get("name"):
        r.regel("X", "JobPosting: hiringOrganization.name ontbreekt")
    # plaats is niet verplicht: regio + land is genoeg voor Google
    plekken = j.get("jobLocation") or {}
    for plek in plekken if isinstance(plekken, list) else [plekken]:
        for k in ("addressRegion", "addressCountry"):
            if not (plek.get("address") or {}).get(k):
                r.regel("X", f"JobPosting: jobLocation.address.{k} ontbreekt")
    if "applicantLocationRequirements" in j and j.get("jobLocationType") != "TELECOMMUTE":
        r.regel("X", "JobPosting: applicantLocationRequirements mag alleen bij thuiswerk")
    sal = j.get("baseSalary") or {}
    val = sal.get("value") or {}
    if sal and (sal.get("currency") != "EUR" or val.get("unitText") != "HOUR" or not (val.get("value") or val.get("minValue"))):
        r.regel("X", "JobPosting: baseSalary moet EUR per HOUR zijn met een bedrag")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(j.get("datePosted", ""))):
        r.regel("X", "JobPosting: datePosted is geen datum (JJJJ-MM-DD)")
    if "validThrough" not in j:
        r.regel("✓", "geen validThrough: vacature staat open tot we hem weghalen")
    if j.get("url") and j["url"] != url:
        r.regel("X", f"JobPosting.url ({j['url']}) is niet de URL van deze pagina")
    if len(re.sub(r"<[^>]+>", "", j.get("description", ""))) < 200:
        r.regel("!", "JobPosting.description is erg kort")
    r.regel("✓", f"JobPosting '{j.get('title')}' compleet")


def main():
    r = Rapport()
    paginas = {}
    for p in html_bestanden():
        pg = Pagina()
        pg.feed(p.read_text(encoding="utf-8"))
        paginas[p] = pg

    titels, omschr = {}, {}
    indexeerbaar = []

    for p, pg in paginas.items():
        url = url_van(p)
        is404 = p.name == "404.html"
        noindex = "noindex" in pg.meta.get("robots", "")
        print(f"\n{p.relative_to(ROOT).as_posix()}  ({url})")

        # oud adres dat doorstuurt: alleen de doorverwijzing controleren
        if "refresh" in pg.meta:
            doel = pg.meta["refresh"].split("url=")[-1].strip()
            can = [h for rel, h in pg.links if rel == "canonical"]
            ok = noindex and can == [SITE + doel] and bestand_van(doel) is not None and bestand_van(doel).exists()
            r.regel("✓" if ok else "X", f"doorverwijzing naar {doel}" + ("" if ok else " (moet noindex, canonical naar het doel en een bestaand doel hebben)"))
            continue

        # taal
        # beveiliging: elke pagina heeft de regel over wat hij mag laden, en geen ingesloten code (die zou geblokkeerd worden)
        veilig = "script-src 'self'" in pg.meta.get("Content-Security-Policy", "")
        r.regel("✓" if veilig else "X", "beveiligingsregel (CSP)" + ("" if veilig else " ontbreekt"))
        for s in re.findall(r"<script(?![^>]*(?:\bsrc=|ld\+json))[^>]*>|<\w+[^>]*\son\w+=\"", p.read_text(encoding="utf-8")):
            r.regel("X", f"ingesloten code: {s[:60]}")
        r.regel("✓" if pg.lang == "nl" else "X", f'lang="{pg.lang}"' + ("" if pg.lang == "nl" else ' (moet "nl" zijn)'))

        # titel
        t = " ".join(pg.title.split())
        if not t:
            r.regel("X", "geen <title>")
        else:
            ok = TITEL[0] <= len(t) <= TITEL[1]
            r.regel("✓" if ok else "!", f"titel {len(t)} tekens: {t}" + ("" if ok else f" (liefst {TITEL[0]}-{TITEL[1]})"))
            titels.setdefault(t, []).append(p)

        # omschrijving
        d = pg.meta.get("description", "").strip()
        if not d:
            r.regel("X", "geen meta description")
        else:
            ok = OMSCHRIJVING[0] <= len(d) <= OMSCHRIJVING[1]
            r.regel("✓" if ok else "!", f"description {len(d)} tekens" + ("" if ok else f" (liefst {OMSCHRIJVING[0]}-{OMSCHRIJVING[1]})"))
            omschr.setdefault(d, []).append(p)

        # canonical
        can = [h for rel, h in pg.links if rel == "canonical"]
        if noindex:
            r.regel("✓" if not can else "!", "noindex-pagina" + (" (heeft wel een canonical)" if can else ", geen canonical nodig"))
        elif len(can) != 1:
            r.regel("X", f"{len(can)} canonical-links (moet er precies 1 zijn)")
        elif can[0] != url:
            r.regel("X", f"canonical {can[0]} wijst niet naar {url}")
        else:
            r.regel("✓", "canonical klopt")
        if is404 and not noindex:
            r.regel("X", "404.html moet noindex hebben")
        if not noindex:
            indexeerbaar.append(url)

        # h1
        r.regel("✓" if len(pg.h1) == 1 else "X", f"{len(pg.h1)} h1" + (f": {pg.h1[0]}" if len(pg.h1) == 1 else " (moet er precies 1 zijn)"))

        # open graph / twitter
        mis = [k for k in ("og:title", "og:description", "og:image", "og:url", "og:type", "twitter:card") if not pg.meta.get(k)]
        r.regel("X" if mis else "✓", "Open Graph/Twitter " + (f"mist: {', '.join(mis)}" if mis else "compleet"))
        og = pg.meta.get("og:image", "")
        if og and og.startswith(SITE) and not bestand_van(urlparse(og).path):
            r.regel("X", f"og:image bestaat niet: {og}")
        if pg.meta.get("og:url") and not noindex and pg.meta["og:url"] != url:
            r.regel("X", "og:url is niet gelijk aan de canonical")

        # afbeeldingen
        zonder_alt = [i.get("src") for i in pg.imgs if "alt" not in i]
        zonder_maat = [i.get("src") for i in pg.imgs if not (i.get("width") and i.get("height"))]
        r.regel("X" if zonder_alt else "✓", f"{len(pg.imgs)} afbeeldingen" + (f", zonder alt: {zonder_alt}" if zonder_alt else ", allemaal met alt"))
        if zonder_maat:
            r.regel("!", f"zonder width/height (kan verspringen): {zonder_maat}")
        for i in pg.imgs:
            src = i.get("src", "")
            if src and not src.startswith(("http", "data:")):
                if not bestand_van(urljoin("/" + p.relative_to(ROOT).as_posix(), src)):
                    r.regel("X", f"afbeelding bestaat niet: {src}")

        # JSON-LD
        types = []
        for blok in pg.ld:
            try:
                obj = json.loads(blok)
            except json.JSONDecodeError as ex:
                r.regel("X", f"JSON-LD is geen geldige JSON: {ex}")
                continue
            for o in ld_types(obj):
                types.append(o["@type"])
                if o["@type"] == "JobPosting":
                    check_job(r, o, url)
                elif o["@type"] == "BreadcrumbList":
                    items = o.get("itemListElement", [])
                    if [x.get("position") for x in items] != list(range(1, len(items) + 1)):
                        r.regel("X", "BreadcrumbList: posities kloppen niet")
                    for x in items:
                        if not bestand_van(urlparse(x.get("item", "")).path) and not is404:
                            r.regel("X", f"BreadcrumbList verwijst naar niet-bestaande pagina {x.get('item')}")
                    if items and items[-1].get("item") != url and not is404:
                        r.regel("X", "BreadcrumbList: laatste stap is niet deze pagina")
                elif o["@type"] == "FAQPage":
                    vragen = [q.get("name") for q in o.get("mainEntity", [])]
                    weg = [v for v in vragen if v not in pg.summaries]
                    r.regel("X" if weg else "✓", "FAQPage " + (f"heeft vragen die niet zichtbaar zijn: {weg}" if weg else f"({len(vragen)} vragen, allemaal zichtbaar)"))
                elif o["@type"] in ("EmploymentAgency", "LocalBusiness", "Organization"):
                    adr = o.get("address", {})
                    if not (adr.get("addressLocality") and adr.get("streetAddress")):
                        r.regel("X", f"{o['@type']} zonder volledig adres")
        if pg.ld:
            r.regel("✓", f"JSON-LD: {', '.join(types)}")
        elif not noindex:
            r.regel("!", "geen JSON-LD")
        if url != SITE + "/" and not noindex and "BreadcrumbList" not in types:
            r.regel("X", "geen BreadcrumbList")
        if pg.summaries and "FAQPage" not in types:
            r.regel("!", "zichtbare vragen maar geen FAQPage")

        # interne links
        kapot = []
        for h in pg.hrefs:
            if h.startswith(("mailto:", "tel:", "javascript:")):
                continue
            volledig = urljoin(url, h)
            if not volledig.startswith(SITE):
                continue
            pad, anker = urldefrag(volledig)
            doel = bestand_van(urlparse(pad).path)
            if not doel:
                kapot.append(h)
            elif anker and doel in paginas and anker not in paginas[doel].ids and anker != "top":
                kapot.append(h + " (anker bestaat niet)")
        r.regel("X" if kapot else "✓", f"{len(pg.hrefs)} links" + (f", kapot: {sorted(set(kapot))}" if kapot else ", geen kapotte interne links"))
        if not any(h.startswith("https://wa.me/31611168159") for h in pg.hrefs):
            r.regel("X", "geen WhatsApp-knop (wa.me/31611168159)")

    # over alle pagina's heen
    print("\nSite")
    for t, ps in titels.items():
        if len(ps) > 1:
            r.regel("X", f"dubbele titel '{t}' op {[x.relative_to(ROOT).as_posix() for x in ps]}")
    for t, ps in omschr.items():
        if len(ps) > 1:
            r.regel("X", f"dubbele description op {[x.relative_to(ROOT).as_posix() for x in ps]}")
    r.regel("✓", "titels en descriptions zijn uniek") if all(len(v) == 1 for v in list(titels.values()) + list(omschr.values())) else None

    sm = ROOT / "sitemap.xml"
    if not sm.exists():
        r.regel("X", "sitemap.xml ontbreekt")
        in_sm = []
    else:
        try:
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            in_sm = [u.text for u in ET.parse(sm).getroot().findall("s:url/s:loc", ns)]
            r.regel("✓", f"sitemap.xml is geldige XML met {len(in_sm)} URL's")
        except ET.ParseError as ex:
            r.regel("X", f"sitemap.xml is geen geldige XML: {ex}")
            in_sm = []
    mist = sorted(set(indexeerbaar) - set(in_sm))
    teveel = sorted(set(in_sm) - set(indexeerbaar))
    r.regel("X" if mist else "✓", "sitemap " + (f"mist: {mist}" if mist else "bevat alle indexeerbare pagina's"))
    if teveel:
        r.regel("X", f"sitemap noemt pagina's die niet (indexeerbaar) bestaan: {teveel}")

    rb = ROOT / "robots.txt"
    if not rb.exists():
        r.regel("X", "robots.txt ontbreekt")
    else:
        t = rb.read_text(encoding="utf-8")
        r.regel("✓" if f"Sitemap: {SITE}/sitemap.xml" in t else "X", "robots.txt verwijst naar de sitemap")
        if re.search(r"^Disallow:\s*/\s*$", t, re.M):
            r.regel("X", "robots.txt blokkeert de hele site")

    sleutels = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    if not sleutels:
        r.regel("X", "IndexNow-sleutelbestand ontbreekt (32 hex-tekens).txt")
    else:
        k = sleutels[0]
        r.regel("✓" if k.read_text(encoding="utf-8").strip() == k.stem else "X", f"IndexNow-sleutel {k.name}")
    r.regel("✓" if (ROOT / "CNAME").read_text().strip() == "tribecrew.nl" else "X", "CNAME is tribecrew.nl")
    r.regel("✓" if (ROOT / "favicon.ico").exists() else "!", "favicon.ico")

    # zware afbeeldingen
    for f in sorted((ROOT / "img").glob("*")):
        if f.suffix in (".webp", ".jpg", ".png") and f.stat().st_size > 200 * 1024:
            gebruikt = any(f.name in (q.read_text(encoding="utf-8")) for q in list(paginas) + [ROOT / "css" / "basis.css", ROOT / "css" / "pagina.css"] if q.exists())
            if gebruikt:
                r.regel("!", f"{f.name} is {f.stat().st_size // 1024} kB")

    if "--live" in sys.argv:
        print("\nLive")
        for u in in_sm + [SITE + "/robots.txt", SITE + "/sitemap.xml", SITE + "/img/og.jpg", SITE + f"/{sleutels[0].name}" if sleutels else SITE]:
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "tribecrew-seo-check"})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    r.regel("✓" if resp.status == 200 else "X", f"{resp.status} {u}")
            except urllib.error.HTTPError as ex:
                r.regel("X", f"{ex.code} {u}")
            except Exception as ex:  # noqa: BLE001
                # HTTPS nog niet klaar (certificaat)? Dan via http proberen
                try:
                    h = u.replace("https://", "http://", 1)
                    with urllib.request.urlopen(urllib.request.Request(h, headers={"User-Agent": "tribecrew-seo-check"}), timeout=20) as resp:
                        r.regel("!" if resp.status == 200 else "X", f"{resp.status} {h} (https werkt nog niet: {type(ex).__name__})")
                except Exception as ex2:  # noqa: BLE001
                    r.regel("X", f"niet bereikbaar: {u} ({ex2})")
        try:
            urllib.request.urlopen(urllib.request.Request("http://tribecrew.nl/bestaat-niet/", headers={"User-Agent": "tribecrew-seo-check"}), timeout=20)
            r.regel("X", "een niet-bestaande pagina geeft geen 404")
        except urllib.error.HTTPError as ex:
            r.regel("✓" if ex.code == 404 else "X", f"niet-bestaande pagina geeft {ex.code}")
        except Exception as ex:  # noqa: BLE001
            r.regel("X", f"404-test mislukt ({ex})")

    print(f"\n{len(paginas)} pagina's gecontroleerd: {r.fout} fouten, {r.waarsch} waarschuwingen.")
    return 1 if r.fout else 0


if __name__ == "__main__":
    sys.exit(main())
