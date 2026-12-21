#!/usr/bin/env python3
"""Bouwt de landingspagina's, sitemap.xml, robots.txt en 404.html van tribecrew.nl.

Gebruik:  python tools/bouw.py

- Tekst en gegevens staan in tools/inhoud.py.
- index.html blijft met de hand bewerkbaar. Alleen de stukken tussen
  <!--bouw:naam--> en <!--/bouw:naam--> worden door dit script overschreven.
- css/basis.css wordt gemaakt uit de <style> van index.html, zodat de subpagina's
  altijd dezelfde opmaak hebben als de homepage.
Alleen de standaardbibliotheek van Python is nodig.
"""
import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from inhoud import DOELGROEPEN, GEG, LEVELS, LOON, LOON_MAX, LOON_MIN, PLAATSEN, STAPPEN, VAC  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tribecrew.nl"
VANDAAG = datetime.date.today().isoformat()
GEPLAATST = "2026-12-21"  # datePosted van de vacatures
INDEXNOW_KEY = "63d7c26a4e8b277ee7c5402786406938"
OG_IMG = "/img/og.jpg"
MATEN = json.loads((ROOT / "img" / "maten.json").read_text(encoding="utf-8"))

e = html.escape
ORG_ID = SITE + "/#organisatie"


def tekst(s):
    """HTML naar platte tekst (voor JSON-LD)."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def wa(f=""):
    b = f"Hoi TribeCrew! Ik heb interesse in de vacature {f}. Mijn naam is " if f else "Hoi TribeCrew! Ik wil graag bij jullie werken. Mijn naam is "
    return f"https://wa.me/{GEG['wa']}?text={quote(b)}"


WA_SVG = ('<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>')


def img(naam, alt, lazy=True, extra=""):
    w, h = MATEN[naam]
    laad = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    return f'<img src="/img/{naam}" alt="{e(alt)}" width="{w}" height="{h}" {laad}{extra}>'


def ld(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{s}</script>'


ORG = {
    "@context": "https://schema.org",
    "@type": "EmploymentAgency",
    "@id": ORG_ID,
    "name": GEG["merk"],
    "legalName": GEG["bedrijf"],
    "url": SITE + "/",
    "logo": SITE + "/img/logo-512.png",
    "image": SITE + OG_IMG,
    "description": "Nieuwe crew voor festivals, evenementen en horeca uit Oss. Start in januari 2027 en zoekt scholieren, mensen met een tussenjaar en horecaliefhebbers.",
    "email": GEG["email"],
    "telephone": GEG["tel"],
    "address": {"@type": "PostalAddress", "streetAddress": GEG["straat"], "postalCode": GEG["postcode"],
                "addressLocality": GEG["plaats"], "addressRegion": GEG["provincie"], "addressCountry": "NL"},
    "areaServed": [{"@type": "City", "name": n} for n in ("Oss", "'s-Hertogenbosch", "Uden", "Veghel")],
    "founder": {"@type": "Person", "name": GEG["oprichter"]},
    "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": GEG["kvk"]},
    "contactPoint": {"@type": "ContactPoint", "contactType": "recruitment", "telephone": GEG["tel"],
                     "email": GEG["email"], "availableLanguage": "nl"},
}


def kruimel_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]}


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": tekst(a)}} for v, a in items]}


# ------------------------------------------------------------------ bouwstenen
NAV = [("Home", "/", "#top"), ("Voor wie", "/#voor-wie", "#voor-wie"), ("Wie zijn wij", "/over-tribecrew/", "#over"),
       ("Vacatures", "/vacatures/", "#vacatures"), ("Loon", "/loon/", "#loon"), ("Groeien", "/groeien/", "#groeien"),
       ("Contact", "#contact", "#contact")]


def header(aan):
    links = "".join(f'<a href="{p}"{" class=\"on\"" if n == aan else ""}>{n}</a>' for n, p, _ in NAV)
    return f'''<header><nav class="nav" aria-label="Hoofdmenu">
  <a class="brand" href="/" aria-label="TribeCrew, naar de homepage"><img src="/img/logo-donker.svg" alt="TribeCrew" width="42" height="52"><small>event and hospitality crew</small></a>
  <div class="links" id="menu">{links}</div>
  <div class="rechts"><a class="btn y cta wa" href="{e(wa())}" target="_blank" rel="noopener">App ons</a><button class="menuknop" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div>
</nav></header>'''


def footer():
    vac = "".join(f'<li><a href="/vacatures/{v["slug"]}/">{e(v["f"])}</a></li>' for v in VAC)
    plaatsen = " · ".join(f'<a href="/werkgebied/{p["slug"]}/">{e(p["naam"])}</a>' for p in PLAATSEN)
    return f'''<footer id="contact"><div class="w">
  <div class="fg">
    <div><img src="/img/logo.svg" alt="TribeCrew, één tribe" width="92" height="117" style="display:block;margin-bottom:16px" loading="lazy"><p style="max-width:24em">Nieuwe festival-, evenementen- en horecacrew uit Oss. Voor scholieren, tussenjaarders en iedereen die horeca gewoon tof vindt.</p></div>
    <div><h4>Vacatures</h4><ul>{vac}<li><a href="/vacatures/">Alle vacatures</a></li></ul></div>
    <div><h4>Meer weten</h4><ul><li><a href="/bijbaan/">Bijbaan naast school</a></li><li><a href="/tussenjaar/">Werken in je tussenjaar</a></li><li><a href="/horecaliefhebbers/">Voor horecaliefhebbers</a></li><li><a href="/loon/">Loon</a></li><li><a href="/groeien/">Groeien</a></li><li><a href="/solliciteren/">Zo werkt solliciteren</a></li><li><a href="/over-tribecrew/">Over TribeCrew</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="{e(wa())}" target="_blank" rel="noopener">WhatsApp {GEG["whatsapp"]}</a></li><li><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></li><li class="plaatsen">{plaatsen}</li><li><a href="/werkgebied/">Ons werkgebied</a></li><li><a href="/privacy/">Privacy voor sollicitanten</a></li></ul></div>
  </div>
  <div class="onder"><span>{e(GEG["handelsnaam"])} · KvK {GEG["kvk"]}</span><span>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}</span></div>
</div></footer>'''


def waband(f="", h2="Zin om erbij te komen?", p="Stuur ons een appje met je naam en wat je leuk lijkt. Dan nemen we contact met je op.", bouw=False):
    noot = '\n  <p class="bouw">Onze nieuwe website is nog in de maak. Tot die tijd vind je hier alles en kun je ons direct bereiken.</p>' if bouw else ""
    return f'''<div class="waband" id="aanmelden"><div class="w">
  <div><h2>{h2}</h2><p>{p}</p></div>
  <a class="wabtn wa" href="{e(wa(f))}" target="_blank" rel="noopener">{WA_SVG.format(s=30)}<span>WhatsApp ons</span><small>{GEG["whatsapp"]}</small></a>{noot}
</div></div>'''


def kruimel(crumbs):
    li = "".join(f'<li><a href="{p}">{e(n)}</a></li>' for n, p in crumbs[:-1])
    return f'<nav class="kruimel" aria-label="Kruimelpad"><ol>{li}<li aria-current="page">{e(crumbs[-1][0])}</li></ol></nav>'


def phero(crumbs, eb, h1, lead, knoppen="", foto=None, onder="", eby=False):
    fig = f'<figure>{img(foto[0], foto[1], lazy=False)}</figure>' if foto else ""
    return f'''<div class="phero" data-zoom><div class="w">
  {kruimel(crumbs)}
  <div class="grid{"" if foto else " solo"}"><div>
    <span class="eb{" y" if eby else ""}">{e(eb)}</span>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<div class="knoppen">{knoppen}</div>' if knoppen else ""}
  </div>{fig}</div>{onder}
</div></div>'''


def knoppen(f="", tweede=("/loon/", "Bekijk je loon")):
    k = f'<a class="btn p" href="{e(wa(f))}" target="_blank" rel="noopener">Reageer via WhatsApp</a>'
    if tweede:
        k += f'<a class="btn ol" href="{tweede[0]}">{tweede[1]}</a>'
    return k


def vac_kaart(v):
    taken = "".join(f"<li>{e(t)}</li>" for t in v["taken"])
    jij = "".join(f"<li>{e(t)}</li>" for t in v["jij"])
    return f'''<article class="kaart vac klik">{img(v["img"], v["alt"])}<div class="in">
  <span class="t">{e(v["tag"])}</span><h3><a href="/vacatures/{v["slug"]}/">{e(v["f"])}</a></h3>
  <h4>Wat ga je doen</h4><ul>{taken}</ul>
  <h4>Wie ben jij</h4><ul>{jij}</ul>
  <div class="sp"></div><span class="meer">Lees de hele vacature</span><a class="btn p wa" href="{e(wa(v["f"]))}" target="_blank" rel="noopener">{WA_SVG.format(s=20)}<span>Reageer via WhatsApp</span></a></div></article>'''


def rel(items, vier=False):
    """items: (eyebrow, titel, tekst, href, linktekst)"""
    k = "".join(f'<article class="kaart klik"><span class="eb y">{e(eb)}</span><h3><a href="{h}">{e(t)}</a></h3><p>{p}</p><span class="meer">{e(m)}</span></article>'
                for eb, t, p, h, m in items)
    return f'<div class="rel{" vier" if vier else ""}">{k}</div>'


def vac_rel(behalve=None):
    return rel([(v["tag"], v["f"], e(v["kort"]), f'/vacatures/{v["slug"]}/', "Bekijk vacature") for v in VAC if v["slug"] != behalve],
               vier=behalve is None)


def faq(items, titel="Vaak gevraagd"):
    d = "".join(f'<details><summary>{e(v)}</summary><div><p>{a}</p></div></details>' for v, a in items)
    return f'''<section class="na" id="vragen"><div class="w">
  <div class="kop"><div><span class="eb">Vragen</span><h2>{titel}</h2></div></div>
  <div class="faq">{d}</div>
</div></section>'''


def sectie(h2, inhoud, eb="", id_="", na=True, kop_p=""):
    idattr = f' id="{id_}"' if id_ else ""
    ebh = f'<span class="eb y">{e(eb)}</span>' if eb else ""
    kp = f"\n    <p>{kop_p}</p>" if kop_p else ""
    return f'''<section{" class=\"na\"" if na else ""}{idattr}><div class="w">
  <div class="kop"><div>{ebh}<h2>{h2}</h2></div>{kp}</div>
  {inhoud}
</div></section>'''


def blok(eb, h2, paras, rechts, id_="", na=True):
    p = "".join(f"<p>{x}</p>" for x in paras)
    idattr = f' id="{id_}"' if id_ else ""
    return f'''<section{" class=\"na\"" if na else ""}{idattr}><div class="w"><div class="blok">
  <div><span class="eb y">{e(eb)}</span><h2>{h2}</h2></div>
  <div class="tekst">{p}{rechts}</div>
</div></div></section>'''


def loontabel():
    rij = "".join(f'<tr{" class=\"top\"" if i == 0 else ""}><td>{a}</td><td>€{u}</td><td class="inc">€{i_}</td></tr>' for i, (a, u, i_) in enumerate(LOON))
    return f'''<table class="tabel" style="margin-top:18px">
        <thead><tr><th>Leeftijd</th><th>Uurloon</th><th>All-in</th></tr></thead>
        <tbody>{rij}</tbody>
      </table>'''


def cijfers(items):
    d = "".join(f'<div><a href="{h}"><b>{b}</b><span>{s}</span></a></div>' if h else f"<div><b>{b}</b><span>{s}</span></div>" for b, s, h in items)
    return f'<div class="cijfers">{d}</div>'


STD_CIJFERS = [("Elke week", "Je loon op je rekening", "/loon/#elke-week"), ("Tot €17,98", "Per uur all-in, vanaf 21 jaar", "/loon/"),
               ("Geen", "Ervaring nodig, wij leren het je", "/bijbaan/"), ("Jan 2027", "Dan starten we", "/over-tribecrew/#we-beginnen-net")]


# ------------------------------------------------------------------ pagina
def css_versie():
    h = hashlib.sha1()
    for f in ("css/basis.css", "css/pagina.css", "js/site.js"):
        if (ROOT / f).exists():
            h.update((ROOT / f).read_bytes())
    return h.hexdigest()[:8]


def kop(p):
    url = SITE + "/" + p["pad"]
    robots = "noindex,follow" if p.get("noindex") else "index,follow,max-image-preview:large"
    can = "" if p.get("noindex") else f'<link rel="canonical" href="{url}">\n'
    lds = "\n".join(ld(x) for x in p.get("ld", []))
    pre = f'<link rel="preload" as="image" href="{p["preload"]}" fetchpriority="high">\n' if p.get("preload") else ""
    return f'''<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{can}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0a0708">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="TribeCrew">
<meta property="og:title" content="{e(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="TribeCrew: kom bij de crew. Bijbaan in horeca en op festivals in Oss.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(p.get("og_title", p["title"]))}">
<meta name="twitter:description" content="{e(p["desc"])}">
<meta name="twitter:image" content="{SITE}{OG_IMG}">
{pre}{lds}'''


FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800;900&family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600;12..96,700&display=swap" rel="stylesheet">'''


def pagina(p, v):
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{kop(p)}
{FONTS}
<link rel="stylesheet" href="/css/basis.css?v={v}">
<link rel="stylesheet" href="/css/pagina.css?v={v}">
<link rel="stylesheet" href="/anim.css">
<link rel="stylesheet" href="/licht.css">
</head>
<body data-p="{p.get("key", "sub")}">
{header(p.get("nav", ""))}

<main id="top">
{p["body"]}
{waband(**p.get("wa", {}))}
</main>

<a href="#top" class="naarboven" aria-label="Terug naar boven">↑</a>

{footer()}
<script src="/js/site.js?v={v}" defer></script>
<script src="/anim.js" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ alle pagina's
def paginas():
    P = []
    H = ("Home", "/")

    # vacatures-overzicht
    cr = [H, ("Vacatures", "/vacatures/")]
    P.append(dict(pad="vacatures/", nav="Vacatures", title="Vacatures horeca en evenementen in Oss | TribeCrew",
                  desc="Vier vacatures bij TribeCrew in Oss en omgeving: bediening, bar, allround/runner en keukenhulp. Ervaring niet nodig, elke week uitbetaald.",
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Vacatures", "Kies je plek", "Bediening, bar, allround en runner of keukenhulp. Je hebt geen ervaring nodig, je loon volgt de Horeca-cao en je krijgt het elke week uitbetaald. Klik op een vacature voor alles wat je wilt weten.",
                             onder=cijfers(STD_CIJFERS))
                  + sectie("Alle vacatures", f'<div class="vacs">{"".join(vac_kaart(v) for v in VAC)}</div>', eb="Vacatures", na=False,
                           kop_p="Tik op de knop bij de functie die je leuk lijkt. Je bericht staat dan al klaar in WhatsApp, je zet er alleen nog je naam onder.")
                  + sectie("Welke past bij jou?", rel([(d["nr"], d["kaarttitel"], e(d["kaarttekst"]), f'/{d["slug"]}/', "Lees meer") for d in DOELGROEPEN]), eb="Voor wie")))

    # per vacature
    for v in VAC:
        cr = [H, ("Vacatures", "/vacatures/"), (v["f"], f'/vacatures/{v["slug"]}/')]
        cf = list(STD_CIJFERS)
        if v["extra"]:
            cf[2] = (v["extra"][0], v["extra"][1], "/loon/")
        beschrijving = "".join(f"<p>{x}</p>" for x in [v["lead"]] + v["tekst"]) + "<p><strong>Wat ga je doen</strong></p><ul>" + "".join(f"<li>{e(t)}</li>" for t in v["taken"]) + "</ul><p><strong>Wie ben jij</strong></p><ul>" + "".join(f"<li>{e(t)}</li>" for t in v["jij"]) + "</ul><p>Loon volgens de KHN Horeca-cao, elke week uitbetaald, all-in inclusief vakantiegeld en vakantie-uren. TribeCrew start in januari 2027.</p>"
        job = {
            "@context": "https://schema.org", "@type": "JobPosting",
            "title": v["functie"], "description": beschrijving,
            "identifier": {"@type": "PropertyValue", "name": "TribeCrew", "value": v["slug"]},
            "datePosted": GEPLAATST, "employmentType": "PART_TIME",
            "hiringOrganization": {"@type": "Organization", "@id": ORG_ID, "name": "TribeCrew", "sameAs": SITE + "/", "logo": SITE + "/img/logo-512.png"},
            "jobLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "streetAddress": GEG["straat"], "postalCode": GEG["postcode"],
                                                          "addressLocality": GEG["plaats"], "addressRegion": GEG["provincie"], "addressCountry": "NL"}},
            "applicantLocationRequirements": {"@type": "Country", "name": "NL"},
            "baseSalary": {"@type": "MonetaryAmount", "currency": "EUR",
                           "value": {"@type": "QuantitativeValue", "minValue": LOON_MIN, "maxValue": LOON_MAX, "unitText": "HOUR"}},
            "directApply": False,
            "experienceRequirements": "no requirements", "educationRequirements": "no requirements",
            "industry": "Horeca en evenementen", "workHours": "Avonden en weekenden, in overleg",
            "url": f'{SITE}/vacatures/{v["slug"]}/',
        }
        lijsten = f'''<div class="kaart" style="margin-top:26px"><h4>Wat ga je doen</h4><ul class="zonlijst">{"".join(f"<li>{e(t)}</li>" for t in v["taken"])}</ul>
      <h4 style="margin-top:24px">Wie ben jij</h4><ul class="zonlijst">{"".join(f"<li>{e(t)}</li>" for t in v["jij"])}</ul></div>'''
        weten = f'''<div class="grid3">
    <div class="kaart klik"><h3><a href="/bijbaan/">Werken als het jou uitkomt</a></h3><p>Je werkt op avonden en in het weekend. Jij geeft door wanneer je kunt, wij plannen daaromheen.</p><span class="meer">Bijbaan naast school</span></div>
    <div class="kaart klik"><h3><a href="/loon/">Loon volgens de cao</a></h3><p>Je loon volgt de KHN Horeca-cao en hangt af van je leeftijd. Vakantiegeld en vakantie-uren krijg je elke week mee.</p><span class="meer">Bekijk de loontabel</span></div>
    <div class="kaart klik"><h3><a href="/groeien/">Doorgroeien</a></h3><p>Je begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je door naar Core Crew, Captain of Chief.</p><span class="meer">Zo werkt het groeipad</span></div>
  </div>'''
        P.append(dict(pad=f'vacatures/{v["slug"]}/', nav="Vacatures", title=v["title"], desc=v["desc"],
                      ld=[job, kruimel_ld(cr)], preload=f'/img/{v["img"]}', wa=dict(f=v["f"], h2=v["wa_h2"],
                                                                                       p="Tik op de knop. Je bericht staat al klaar, je zet er alleen nog je naam onder."),
                      body=phero(cr, f'Vacature · {v["tag"]}', e(v["h1"]), e(v["lead"]), knoppen(v["f"]), (v["img"], v["alt"]), cijfers(cf))
                      + blok("Het werk", "Wat je doet", [e(x) for x in v["tekst"]], lijsten, na=False)
                      + sectie("Goed om te weten", weten, eb="Bij TribeCrew")
                      + sectie("Andere vacatures", vac_rel(v["slug"]), eb="Vacatures")))

    # doelgroepen
    for d in DOELGROEPEN:
        cr = [H, (d["h1"], f'/{d["slug"]}/')]
        secties = "".join(blok(d["eb"], h2, paras, "", na=i > 0) for i, (h2, paras) in enumerate(d["secties"]))
        loon = f'''<div class="loon"><div class="kaart groot"><div><span class="eb y">Bruto per uur vanaf 1 januari 2027</span>{loontabel()}</div>
      <p style="margin:0">All-in betekent: je uurloon plus 8% vakantiegeld plus je vakantie-uren. Dat komt elke week gewoon mee met je loon.</p></div>
      <div class="lijst"><div class="kaart"><span class="ic">1</span><div><h3>Elke week uitbetaald</h3><p>De uren die je deze week werkt, krijg je ook per week uitbetaald.</p></div></div>
      <div class="kaart"><span class="ic">2</span><div><h3>Volgens de KHN Horeca-cao</h3><p>Je loon, toeslagen en afspraken volgen de cao voor de horeca.</p></div></div>
      <div class="kaart klik"><span class="ic">3</span><div><h3><a href="/loon/">Alles over je loon</a></h3><p>Hoe all-in werkt en wat er gebeurt als de nieuwe cao komt.</p></div></div></div></div>'''
        P.append(dict(pad=f'{d["slug"]}/', nav="Voor wie", title=d["title"], desc=d["desc"], preload=f'/img/{d["img"]}',
                      ld=[kruimel_ld(cr), faq_ld(d["faq"])],
                      body=phero(cr, d["eb"], e(d["h1"]), e(d["lead"]), knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), (d["img"], d["alt"]), cijfers(STD_CIJFERS))
                      + secties
                      + sectie("Wat je verdient", loon, eb="Loon")
                      + sectie("Kies je plek", vac_rel(), eb="Vacatures")
                      + faq(d["faq"])))

    # loon
    cr = [H, ("Loon", "/loon/")]
    loonfaq = [
        ("Wat betekent all-in?", "Je uurloon plus 8% vakantiegeld plus 9,61% voor je vakantie-uren. Dat sparen we niet voor je op, het komt elke week meteen mee met je loon."),
        ("Wanneer krijg ik mijn loon?", "Elke week. De uren die je deze week werkt, krijg je ook per week uitbetaald. Niet een maand wachten."),
        ("Waarom hangt mijn loon van mijn leeftijd af?", "Zo werkt het in de Horeca-cao en bij het wettelijk minimumloon. We betalen per leeftijd het hoogste van die twee."),
        ("Wat als de nieuwe cao komt?", "De nieuwe cao voor 2027 is nog niet bekend. Gaan de bedragen daardoor omhoog, dan krijg jij dat ook."),
    ]
    P.append(dict(pad="loon/", nav="Loon", title="Loon en uitbetaling volgens de Horeca-cao | TribeCrew",
                  desc="Wat verdien je bij TribeCrew? Uurloon per leeftijd volgens de KHN Horeca-cao, tot €17,98 all-in per uur en elke week uitbetaald.",
                  ld=[kruimel_ld(cr), faq_ld(loonfaq)], preload="/img/crew.webp",
                  body=phero(cr, "Loon", "Wat je verdient", "Geen verrassingen: je loon volgt de KHN Horeca-cao, net als in de rest van de horeca. Vakantiegeld en vakantie-uren krijg je meteen mee, en je krijgt alles elke week uitbetaald.",
                             knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), ("crew.webp", "Medewerker met een dienblad vol glazen"), eby=True)
                  + f'''<section><div class="w">
  <div class="kop"><div><span class="eb y">Loontabel</span><h2>Per uur, per leeftijd</h2></div>
    <p>Bruto bedragen vanaf 1 januari 2027, voor werk zonder vakdiploma.</p></div>
  <div class="loon">
    <div class="kaart groot"><div><span class="eb y">Bruto per uur vanaf 1 januari 2027</span>{loontabel()}</div>
      <p style="margin:0">Ben je 17? Dan kun je ook gewoon achter de bar.</p></div>
    <div class="lijst">
      <div class="kaart" id="elke-week"><span class="ic">1</span><div><h3>Elke week uitbetaald</h3><p>De uren die je deze week werkt, krijg je ook per week uitbetaald. Niet een maand wachten.</p></div></div>
      <div class="kaart" id="cao"><span class="ic">2</span><div><h3>Volgens de KHN Horeca-cao</h3><p>Je loon, toeslagen en afspraken volgen de cao voor de horeca. Zo weet je dat het klopt.</p></div></div>
      <div class="kaart" id="all-in"><span class="ic">3</span><div><h3>Vakantiegeld en vakantie-uren erbij</h3><p>Je 8% vakantiegeld en je vakantie-uren krijg je elke week meteen mee uitbetaald. Daarom staat in de tabel het all-in bedrag.</p></div></div>
    </div>
  </div>
  <p class="klein">All-in is inclusief 8% vakantiegeld en 9,61% vakantie-uren volgens de Horeca-cao. We betalen per leeftijd het hoogste van het wettelijk minimumloon en het jeugdloon uit de Horeca-cao. De nieuwe cao voor 2027 is nog niet bekend; gaan de bedragen daardoor omhoog, dan krijg jij dat ook.</p>
</div></section>'''
                  + blok("Rekenvoorbeeld", "Zo kom je op all-in", [
                      "Neem het uurloon voor 21 jaar en ouder: €15,29. Daar komt 8% vakantiegeld bij en 9,61% voor je vakantie-uren. Samen is dat €17,98 per uur.",
                      "Bij de meeste werkgevers spaar je vakantiegeld op en krijg je het één keer per jaar. Bij ons zit het gewoon elke week in je loon. Ook je vakantie-uren worden meteen uitbetaald, dus je weet precies waar je staat."], "")
                  + sectie("Kies je plek", vac_rel(), eb="Vacatures")
                  + faq(loonfaq)))

    # groeien
    cr = [H, ("Groeien", "/groeien/")]
    pad = "".join(f'<div class="lvl klik"><span class="dot">{i + 1}</span><div class="kaart"><small>Level {i + 1}</small><h3><a href="#{s}">{n}</a></h3><p>{k}</p></div></div>' for i, (s, n, k, _) in enumerate(LEVELS))
    lv = "".join(f'''<div class="kaart" id="{s}"><span class="eb{" y" if i % 2 == 0 else ""}">Level {i + 1}</span><h3 style="font:900 40px/1 'Barlow Condensed',Impact,sans-serif;text-transform:uppercase;margin:10px 0 12px">{n}</h3><p>{k}</p><p>{l}</p></div>''' for i, (s, n, k, l) in enumerate(LEVELS))
    groeifaq = [("Begint iedereen als Crew?", "Ja. Je begint als Crew, ook als je al ervaring hebt. Met ervaring zetten we je wel graag in op de plek waar je die hebt."),
                ("Hoe snel kan ik doorgroeien?", "In je eigen tempo. Laat je zien dat je het kunt en wilt, dan groei je bij ons door. Stap voor stap.")]
    P.append(dict(pad="groeien/", nav="Groeien", title="Doorgroeien van Crew tot Chief | TribeCrew",
                  desc="Bij TribeCrew begin je als Crew en groei je door naar Core Crew, Captain en Chief. Zo werkt het groeipad, stap voor stap en in je eigen tempo.",
                  ld=[kruimel_ld(cr), faq_ld(groeifaq)],
                  body=phero(cr, "Groeien", "Van Crew tot Chief", "Je begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je bij ons door. Stap voor stap, in je eigen tempo.",
                             knoppen(tweede=("/horecaliefhebbers/", "Horeca is je ding?")))
                  + f'<section><div class="w"><div class="pad">{pad}</div></div></section>'
                  + sectie("Wat elk level inhoudt", f'<div class="grid2">{lv}</div>', eb="De levels")
                  + blok("Eerlijk is eerlijk", "Wie nu instapt, groeit mee", [
                      "TribeCrew start in januari 2027 en we bouwen nu onze eerste crew op. Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.",
                      "Je bent er vanaf het begin bij. Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt."], "")
                  + faq(groeifaq)))

    # solliciteren
    cr = [H, ("Solliciteren", "/solliciteren/")]
    st = "".join(f'<div class="kaart stap" id="stap-{i + 1}"><b>0{i + 1}</b><h3>{n}</h3><p>{k}</p><p style="margin-top:12px;color:var(--mut)">{l}</p></div>' for i, (n, k, l) in enumerate(STAPPEN))
    solfaq = [("Heb ik een cv nodig?", "Nee. Een appje met je naam en de functie die je leuk vindt is genoeg."),
              ("Wanneer vragen jullie om mijn ID of BSN?", "Pas als je echt bij ons in dienst komt, niet tijdens het solliciteren."),
              ("Wat gebeurt er met mijn gegevens?", "We gebruiken ze alleen voor je sollicitatie. Hoe lang we ze bewaren en wat je rechten zijn, lees je in onze <a href=\"/privacy/\">privacyverklaring</a>.")]
    P.append(dict(pad="solliciteren/", nav="", title="Solliciteren bij TribeCrew: van appje tot eerste dienst",
                  desc="Solliciteren bij TribeCrew gaat via WhatsApp. Stuur je naam en de functie die je leuk vindt, wij bellen terug. Geen cv nodig, geen examen.",
                  ld=[kruimel_ld(cr), faq_ld(solfaq)],
                  body=phero(cr, "Zo werkt het", "Van appje tot eerste dienst", "Solliciteren bij TribeCrew is simpel. Je stuurt een appje, we bellen terug en maken kennis. Geen cv, geen examen.",
                             knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), eby=True)
                  + f'<section><div class="w"><div class="grid4">{st}</div></div></section>'
                  + faq(solfaq)))

    # over
    cr = [H, ("Over TribeCrew", "/over-tribecrew/")]
    P.append(dict(pad="over-tribecrew/", nav="Wie zijn wij", title="Over TribeCrew en oprichter Bradley Shoolbred | TribeCrew",
                  desc="TribeCrew is een nieuwe crew voor festivals, evenementen en horeca uit Oss, opgericht door Bradley Shoolbred. Hij staat zelf sinds 2019 op de vloer.",
                  ld=[dict(ORG), kruimel_ld(cr)], preload="/img/bradley.webp",
                  body=phero(cr, "Wie zijn wij", "Eén tribe, ontstaan op de vloer", "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca uit Oss. Opgericht door Bradley Shoolbred, die zelf al sinds 2019 op de vloer staat.",
                             knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), ("bradley.webp", "Bradley Shoolbred, oprichter van TribeCrew, aan het werk op een festival"), eby=True,
                             onder=cijfers([("2019", "Sinds dan staat Bradley op de vloer", ""), ("Oss", "Onze thuisbasis in Brabant", "/werkgebied/oss/"),
                                            ("Jan 2027", "Start van TribeCrew", "#we-beginnen-net"), ("Elke week", "Je loon op je rekening", "/loon/#elke-week")]))
                  + blok("Bradley", "Wie er achter zit", [
                      "Bradley werkt sinds 2019 als zelfstandige in de horeca en op evenementen: achter de bar, in de bediening en als supervisor. Jarenlang op plekken zoals Noordkade in Veghel, en op festivals en feesten in Brabant.",
                      "Na al die jaren op de vloer weet hij wat een dienst goed maakt: de juiste mensen die op elkaar kunnen rekenen. Een ploeg die elkaar kent, elkaar helpt als het druk wordt en samen zorgt dat de gast een topavond heeft.",
                      "Met TribeCrew bouwt hij precies zo'n ploeg. Je bent geen nummer op een lijst, je hoort erbij. Daar staat \"Eén tribe\" voor."], "", na=False)
                  + f'''<section class="na" id="we-beginnen-net"><div class="w"><div class="start">
    <div><span class="eb y">Eerlijk is eerlijk</span><h3>We beginnen net</h3></div>
    <ul>
      <li><span><b>We zijn nieuw.</b> TribeCrew start in januari 2027 en we bouwen nu onze eerste crew op.</span></li>
      <li><span><b>Je bent er vanaf het begin bij.</b> Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt.</span></li>
      <li><span><b>Wie nu instapt, groeit mee.</b> Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.</span></li>
    </ul>
  </div></div></section>'''
                  + sectie("Waar we voor staan", '''<div class="grid3 waarden">
    <div class="kaart"><h3>Er voor elkaar staan</h3><p>Niemand staat er alleen voor. Is het druk, dan help je elkaar. Heb je een vraag of loop je vast, dan zeg je het en lossen we het samen op.</p></div>
    <div class="kaart"><h3>Kwaliteit leveren</h3><p>We doen het goed of we doen het niet. Op tijd, netjes in je kleding, gastvrij en scherp.</p></div>
    <div class="kaart"><h3>Vaste gezichten</h3><p>We bouwen een vaste groep. Zo werk je vaker met dezelfde collega's, ken je de plekken en weet je wat je aan elkaar hebt.</p></div>
    <div class="kaart"><h3>Je leert het vak</h3><p>Geen ervaring? Dan leer je het van mensen die het zelf elke week doen.</p></div>
    <div class="kaart"><h3>Zelf op de vloer</h3><p>We weten hoe een drukke dienst voelt, want we staan er zelf ook.</p></div>
    <div class="kaart klik"><h3><a href="/loon/">Eerlijk en duidelijk</a></h3><p>Loon volgens de Horeca-cao, elke week uitbetaald, en één aanspreekpunt via WhatsApp.</p><span class="meer">Over je loon</span></div>
  </div>''', eb="Waarden")
                  + sectie("Bedrijfsgegevens", f'''<div class="kaart" style="max-width:720px"><dl class="gegevens">
    <dt>Naam</dt><dd>{e(GEG["handelsnaam"])}</dd><dt>KvK-nummer</dt><dd>{GEG["kvk"]}</dd>
    <dt>Adres</dt><dd>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}</dd>
    <dt>WhatsApp</dt><dd><a href="{e(wa())}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></dd><dt>E-mail</dt><dd><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></dd>
  </dl></div>''', eb="Contact")))

    # werkgebied
    cr = [H, ("Werkgebied", "/werkgebied/")]
    P.append(dict(pad="werkgebied/", nav="", title="Werkgebied: Oss, Den Bosch, Uden en Veghel | TribeCrew",
                  desc="TribeCrew komt uit Oss en zoekt crew in de regio: Oss, Den Bosch, Uden en Veghel. Lees hoe werken bij TribeCrew er vanuit jouw woonplaats uitziet.",
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Werkgebied", "Oss en omgeving", "We komen uit Oss en werken op festivals, feesten en in de horeca in de regio. We zoeken crew in Oss, Den Bosch, Uden en Veghel.",
                             knoppen(tweede=("/vacatures/", "Bekijk de vacatures")))
                  + sectie("Waar woon jij?", rel([("Werkgebied", p["naam"], e(p["kort"]), f'/werkgebied/{p["slug"]}/', f'Werken in {p["naam"]}') for p in PLAATSEN], vier=True), eb="Plaatsen", na=False)))
    for pl in PLAATSEN:
        cr = [H, ("Werkgebied", "/werkgebied/"), (pl["naam"], f'/werkgebied/{pl["slug"]}/')]
        secties = "".join(blok(pl["naam"], h2, paras, "", na=i > 0) for i, (h2, paras) in enumerate(pl["secties"]))
        andere = rel([("Werkgebied", p["naam"], e(p["kort"]), f'/werkgebied/{p["slug"]}/', f'Werken in {p["naam"]}') for p in PLAATSEN if p["slug"] != pl["slug"]])
        P.append(dict(pad=f'werkgebied/{pl["slug"]}/', nav="", title=pl["title"], desc=pl["desc"],
                      ld=[kruimel_ld(cr), faq_ld(pl["faq"])],
                      body=phero(cr, f'Werkgebied · {pl["naam"]}', e(pl["h1"]), e(pl["lead"]), knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), onder=cijfers(STD_CIJFERS))
                      + secties
                      + sectie("Kies je plek", vac_rel(), eb="Vacatures")
                      + faq(pl["faq"])
                      + sectie("Ook in de buurt", andere, eb="Werkgebied")))

    # privacy
    cr = [H, ("Privacy", "/privacy/")]
    pc = f'WhatsApp {GEG["whatsapp"]} of <a href="mailto:{GEG["email"]}">{GEG["email"]}</a>'
    P.append(dict(pad="privacy/", nav="", title="Privacy voor sollicitanten | TribeCrew",
                  desc="Wat TribeCrew doet met je gegevens als je reageert op een vacature: welke gegevens, waarvoor, hoe lang we ze bewaren en wat je rechten zijn.",
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Privacy", "Privacy voor sollicitanten", "Als je op een vacature van TribeCrew reageert, krijgen we gegevens van je. Hier lees je wat we daarmee doen. Kort en zonder kleine lettertjes.", eby=True)
                  + f'''<section><div class="w" id="privacy">
  <p style="color:var(--mut)">Versie december 2026</p>
  <h2>Wie zijn wij</h2>
  <p>{e(GEG["handelsnaam"])}<br>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}<br>KvK-nummer: {GEG["kvk"]}<br>Vragen over je gegevens: {pc}</p>
  <h2>Welke gegevens</h2>
  <p>Alleen wat we nodig hebben om te kijken of je bij ons past: je naam, telefoonnummer en e-mailadres, je woonplaats, je leeftijd, wanneer je kunt werken, je ervaring, en wat je ons zelf vertelt in berichten of in het gesprek. Om een kopie van je ID of je BSN vragen we pas als je echt bij ons in dienst komt, niet tijdens het solliciteren.</p>
  <h2>Waarvoor</h2>
  <p>We gebruiken je gegevens om je sollicitatie te behandelen: contact met je houden, een gesprek plannen en beslissen of we je een plek kunnen bieden. Niet voor reclame, en we verkopen ze aan niemand. Je leeftijd vragen we omdat er voor jongeren onder de 18 regels gelden over werktijden en soort werk, en omdat je loon van je leeftijd afhangt.</p>
  <h2>Hoe lang we ze bewaren</h2>
  <div class="termijn">
    <div><span>Na afloop van de sollicitatie, als het niets wordt</span><b>4 weken</b></div>
    <div><span>In onze talentpool, alleen als je daar ja op zegt</span><b>max. 1 jaar</b></div>
  </div>
  <p>Talentpool betekent dat we je benaderen als er later wel een plek is. Dat doen we alleen als jij daar zelf toestemming voor geeft, en die kun je altijd weer intrekken. Dan halen we je eruit. Kom je bij ons werken, dan bewaren we je gegevens zolang dat voor je werk en de wet nodig is.</p>
  <h2>Wie kan erbij</h2>
  <p>Alleen de mensen van TribeCrew die met werving bezig zijn. We gebruiken WhatsApp, e-mail en een eigen systeem om sollicitaties bij te houden. De bedrijven achter die diensten slaan je gegevens voor ons op, maar gebruiken ze niet voor zichzelf. Aan een opdrachtgever geven we je gegevens pas door als je daar zelf mee akkoord bent.</p>
  <h2>Jouw rechten</h2>
  <p>Je mag altijd vragen welke gegevens we van je hebben, ze laten aanpassen of ze laten verwijderen. Ook kun je je toestemming voor de talentpool intrekken. Stuur een berichtje naar {pc}. Je krijgt binnen een maand antwoord, en meestal veel sneller.</p>
  <p>Ben je het niet eens met hoe we met je gegevens omgaan? Laat het ons eerst weten, dan lossen we het samen op. Lukt dat niet, dan kun je een klacht indienen bij de Autoriteit Persoonsgegevens: <a href="https://www.autoriteitpersoonsgegevens.nl">autoriteitpersoonsgegevens.nl</a>.</p>
</div></section>'''))

    # 404
    P.append(dict(pad="404.html", nav="", noindex=True, title="Pagina niet gevonden | TribeCrew",
                  desc="Deze pagina bestaat niet (meer). Bekijk de vacatures van TribeCrew of ga terug naar de homepage.",
                  body=phero([H, ("Niet gevonden", "/404.html")], "404", "Deze pagina bestaat niet", "Misschien is de link oud of zit er een tikfout in. Hieronder vind je de belangrijkste pagina's.",
                             '<a class="btn p" href="/">Naar de homepage</a><a class="btn ol" href="/vacatures/">Bekijk de vacatures</a>')
                  + sectie("Kies je plek", vac_rel(), eb="Vacatures", na=False)))
    return P


# ------------------------------------------------------------------ homepage (alleen gemarkeerde stukken)
def band_html():
    items = [("Festivals", "", "/vacatures/"), ("Elke week uitbetaald", "g", "/loon/#elke-week"), ("Ervaring niet nodig", "", "/bijbaan/"),
             ("Loon volgens Horeca-cao", "p", "/loon/"), ("Bediening", "", "/vacatures/bediening/"), ("Bar", "", "/vacatures/bar/"),
             ("Oss en omgeving", "g", "/werkgebied/"), ("€17,98 per uur all-in (21+)", "p", "/loon/"), ("Allround", "", "/vacatures/allround-runner/"),
             ("Keuken", "", "/vacatures/keukenhulp/"), ("Van Crew tot Chief", "g", "/groeien/"), ("Nieuw: start januari 2027", "p", "/over-tribecrew/#we-beginnen-net")]

    def ul(verborgen):
        ti = ' tabindex="-1"' if verborgen else ""
        return "".join(f'<li{f" class=\"{c}\"" if c else ""}><a href="{h}"{ti}>{e(t)}</a></li>' for t, c, h in items)
    return f'<div class="rij" id="rij"><ul>{ul(False)}</ul><ul aria-hidden="true">{ul(True)}</ul></div>'


def home_kop():
    p = dict(pad="", title="TribeCrew: bijbaan in de horeca en op festivals in Oss",
             og_title="Kom bij de crew | TribeCrew uit Oss",
             desc="Kom bij de crew van TribeCrew uit Oss. Werk in de bediening, achter de bar, als runner of in de keuken. Ervaring niet nodig, elke week uitbetaald.",
             preload="/img/hero.webp",
             ld=[{"@context": "https://schema.org", "@graph": [
                 {k: v for k, v in ORG.items() if k != "@context"},
                 {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "TribeCrew", "inLanguage": "nl-NL", "publisher": {"@id": ORG_ID}}]}])
    return kop(p)


def vervang(doc, naam, nieuw):
    pat = re.compile(rf"(<!--bouw:{naam}-->)(.*?)(<!--/bouw:{naam}-->)", re.S)
    if not pat.search(doc):
        raise SystemExit(f"index.html mist de markering <!--bouw:{naam}-->")
    return pat.sub(lambda m: m.group(1) + "\n" + nieuw + "\n" + m.group(3), doc)


def bouw_home():
    f = ROOT / "index.html"
    doc = f.read_text(encoding="utf-8")
    doc = vervang(doc, "kop", home_kop())
    doc = vervang(doc, "band", band_html())
    doc = vervang(doc, "vacatures", f'<div class="vacs" id="lijst">{"".join(vac_kaart(v) for v in VAC)}</div>')
    doc = vervang(doc, "wa", waband(bouw=True))
    doc = vervang(doc, "voet", footer())
    v = css_versie()
    doc = re.sub(r'(/css/pagina\.css|/js/site\.js)\?v=\w+', lambda m: f"{m.group(1)}?v={v}", doc)
    schrijf(f, doc)
    # basis.css = de stijl van de homepage, met paden vanaf de root
    stijl = re.search(r"<style>\n?(.*?)</style>", doc, re.S).group(1)
    schrijf(ROOT / "css" / "basis.css", "/* Gemaakt door tools/bouw.py uit de <style> van index.html. Niet met de hand aanpassen. */\n" + stijl.replace("url(img/", "url(/img/"))


GEWIJZIGD = []


def schrijf(pad, inhoud):
    pad.parent.mkdir(parents=True, exist_ok=True)
    oud = pad.read_text(encoding="utf-8") if pad.exists() else None
    if oud != inhoud:
        pad.write_text(inhoud, encoding="utf-8", newline="\n")
        GEWIJZIGD.append(pad.relative_to(ROOT).as_posix())


def sitemap(urls):
    f = ROOT / "sitemap.xml"
    oud = {}
    if f.exists():
        for loc, lm in re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", f.read_text(encoding="utf-8")):
            oud[loc] = lm
    regels = []
    for loc, bestand in urls:
        lm = VANDAAG if (bestand in GEWIJZIGD or loc not in oud) else oud[loc]
        regels.append(f"  <url><loc>{loc}</loc><lastmod>{lm}</lastmod></url>")
    schrijf(f, '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(regels) + "\n</urlset>\n")


def main():
    bouw_home()  # eerst: maakt css/basis.css
    v = css_versie()
    bouw_home()  # nog een keer zodat de ?v= klopt
    urls = [(SITE + "/", "index.html")]
    for p in paginas():
        doel = ROOT / p["pad"] if p["pad"].endswith(".html") else ROOT / p["pad"] / "index.html"
        schrijf(doel, pagina(p, v))
        if not p.get("noindex"):
            urls.append((SITE + "/" + p["pad"], doel.relative_to(ROOT).as_posix()))
    sitemap(urls)
    schrijf(ROOT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n")
    schrijf(ROOT / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    schrijf(ROOT / ".nojekyll", "")
    print(f"{len(urls)} pagina's in de sitemap. Gewijzigd: {', '.join(GEWIJZIGD) or 'niets'}")


if __name__ == "__main__":
    main()
