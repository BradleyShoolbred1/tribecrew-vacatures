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
import math
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extra import EXTRA  # noqa: E402
from blog import ARTIKELEN, NIEUWS, BLOGPAGINA, VERHAALVRAGEN, VERHALEN  # noqa: E402
from inhoud import (CONTACT, KLANTEN, Q, AFSPRAKEN, POSTHOG, ZOEKPAGINAS, DOELGROEPEN, FLEKSPAGINA, CREWPAGINA, GEG, GROEIPAGINA, LEVELS, LOON, LOON_MAX, LOON_MIN, LOONPAGINA, OMLEIDINGEN, STAFFABLEPAGINA,  # noqa: E402
                    OVERPAGINA, OUDERS, DIENST, GESPREK, LIGGING, PLEK, PLEKKEN, STICKERS, TIJDLIJN, SOLPAGINA, STAPPEN, TEAM, TEAMPAGINA, VAC, VACATURES, WERKGEBIED, WERKPUNTEN)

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


# foto's voor kaarten en naast tekst (kleinere versie: naam-m.webp)
FOTO_ALT = {
    "bar": "Barman in het zwart tapt een biertje", "bediening": "Twee lachende medewerkers bediening met dienbladen vol drankjes op een feest",
    "captain": "Barman in het zwart kijkt naar zijn collega achter de bar", "core-crew": "Barvrouw in het zwart maakt twee cocktails af",
    "crew": "Medewerker met een dienblad vol glazen", "duo": "Twee lachende collega's in het zwart achter de bar",
    "keuken": "Twee koks met zwart schort maken samen hapjes klaar", "level-crew": "Jonge medewerker bediening met een dienblad bij lachende gasten",
    "regiomanager": "Lachende leidinggevende met gilet en stropdas bij de bar", "runner": "Medewerker dekt een lange tafel met glazen en bloemen voor een diner",
    "team": "Lachende crewleden in TribeCrew-shirts", "terras": "Medewerker met een dienblad vol cocktails op een zonnig terras met parasols",
    "tussenjaar": "Ober met zwart schort neemt een bestelling op bij gasten",
    "pauze": "Drie collega's in witte blouse, grijs schort en zwart pak voor de deur van de zaak",
    "cocktail": "Twee barkeepers in zwart maken samen een cocktail", "inschenken": "Barkeeper in het zwart schenkt een cocktail in voor een groep lachende gasten onder lampjes",
    "schort": "Barman kijkt mee terwijl zijn collega een cocktail maakt", "buddy": "Lachende barman in witte polo met een shaker achter de bar",
    "spoelen": "Medewerker in zwart shirt met schort ruimt glazen op",
    "tap": "Barkeeper in het zwart aan het werk achter een bar met biertaps",
    "buffet": "Cateraar met schort achter een buffet onder lampjes",
}
KAARTFOTO = {
    "/vacatures/bediening/": "bediening", "/vacatures/bar/": "bar", "/vacatures/partycatering/": "runner", "/vacatures/keukenhulp/": "keuken",
    "/bijbaan/": "terras", "/tussenjaar/": "tussenjaar", "/horecaliefhebbers/": "regiomanager",
    "/werken-op-festivals/": "captain", "/bijbaan-17-jaar/": "level-crew", "/vakantiewerk/": "duo", "/horeca-zonder-ervaring/": "core-crew",
    **{f"/crew-stories/{a['slug']}/": a["foto"] for a in ARTIKELEN},
}
# grote foto naast "Zo zit het"; steeds een andere dan bovenaan en in de kaarten eronder
INFOFOTO = {
    "vacatures/": "inschenken", "vacatures/bediening/": "schort", "vacatures/bar/": "buddy", "vacatures/partycatering/": "terras",
    "vacatures/keukenhulp/": "spoelen", "bijbaan/": "schort", "tussenjaar/": "inschenken", "horecaliefhebbers/": "inschenken",
    "werken-op-festivals/": "buffet", "bijbaan-17-jaar/": "spoelen", "vakantiewerk/": "level-crew", "horeca-zonder-ervaring/": "buddy",
    "loon/": "spoelen", "groeien/": "buddy", "solliciteren/": "schort", "over-tribecrew/": "inschenken", "team/": "duo", "werkgebied/": "tap", "voor-ouders/": "spoelen",
}


def foto(naam):
    return img(f"{naam}-m.webp", FOTO_ALT[naam])


def tegel(naam):
    return f'<figure class="tegel f-{naam}">{foto(naam)}</figure>'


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
    "description": "Nieuwe crew voor festivals, evenementen en horeca. Thuisbasis in Oss, nu aan het werk in Veghel, Gemert, Tilburg en Zoelen. Net begonnen en op zoek naar scholieren, mensen met een tussenjaar en horecaliefhebbers.",
    "email": GEG["email"],
    "telephone": GEG["tel"],
    "address": {"@type": "PostalAddress", "streetAddress": GEG["straat"], "postalCode": GEG["postcode"],
                "addressLocality": GEG["plaats"], "addressRegion": GEG["provincie"], "addressCountry": "NL"},
    "areaServed": [{"@type": "City", "name": n} for n, _ in PLEKKEN],
    "founder": {"@type": "Person", "name": GEG["oprichter"]}, "sameAs": ["https://www.instagram.com/tribecrewhq/", "https://www.linkedin.com/company/tribecrewhq/", "https://www.tiktok.com/@tribecrewhq", "https://www.facebook.com/tribecrewhq"],
    "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": GEG["kvk"]},
    "contactPoint": {"@type": "ContactPoint", "contactType": "recruitment", "telephone": GEG["tel"],
                     "email": GEG["email"], "availableLanguage": "nl"},
}


def kruimel_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]}


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": tekst(a)}} for v, a, *_ in items]}


# ------------------------------------------------------------------ bouwstenen
APPSTORE = "https://apps.apple.com/nl/app/fleks/id1390468228"
CREWWEB = "https://mobile.app.fleks.works/"  # webversie voor medewerkers
PLAYSTORE = "https://play.google.com/store/apps/details?id=com.fleksworks.general&hl=nl"
# zelfde blok staat in index.html; js/site.js vult het uit data/diensten.json
DIENSTEN = '''<section id="diensten" class="na" hidden><div class="w">
  <div class="kop"><div><span class="eb y">Nu open</span><h2>Open diensten</h2></div>
    <p>Deze lijst komt rechtstreeks uit onze planning.</p></div>
  <ul class="diensten"></ul>
</div></section>'''

# (naam, adres, uitklapmenu); op de homepage staat dezelfde balk in index.html
NAV = [("Home", "/", ()), ("Crew nodig?", "/personeel-nodig/", ()),
       ("Vacatures", "/vacatures/", (("Alle vacatures", "/vacatures/"), ("Loon", "/loon/"), ("Voor wie", "/#voor-wie"))),
       ("Over ons", "/over-tribecrew/", (("Ons verhaal", "/over-tribecrew/#verhaal"), ("Het team", "/team/"), ("Doorgroeien", "/groeien/"))),
       ("Crew stories", "/crew-stories/", ()), ("Contact", "/contact/", ())]
ONDER = {"Loon": "Vacatures", "Voor wie": "Vacatures"}  # pagina's die in de balk onder een ander kopje vallen


def navlink(n, p, sub, aan):
    a = f'<a href="{p}"{" class=\"on\"" if n == ONDER.get(aan, aan) else ""}>{n}</a>'
    if not sub:
        return a
    i = "menu-" + n.split()[0].lower()
    items = "".join(f'<a href="{h}">{t}</a>' for t, h in sub)
    return (f'<div class="sub">{a}<button class="subknop" type="button" aria-expanded="false" aria-controls="{i}" aria-label="Meer bij {n}"></button>'
            f'<div class="submenu" id="{i}">{items}</div></div>')


def header(aan, klant=False, contact=False):
    knop = '<a class="btn y cta" href="#aanvraag">Vraag crew aan</a>' if klant else '<a class="btn y cta" href="/#aanmelden">Meld je aan</a>' if contact else '<a class="btn y cta" href="#aanmelden">Meld je aan</a>'
    links = "".join(navlink(n, p, sub, aan) for n, p, sub in NAV)
    return f'''<header><nav class="nav" aria-label="Hoofdmenu">
  <a class="brand" href="/" aria-label="TribeCrew, naar de homepage"><img src="/img/logo-donker.svg" alt="TribeCrew" width="46" height="51"><small>event and hospitality crew</small></a>
  <div class="links" id="menu">{links}</div>
  <div class="rechts">{knop}<button class="menuknop" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div>
</nav></header>'''


# eigen pagina's van TribeCrew; staan onderin de site en in de gegevens voor Google (sameAs)
SOCIALS = [
    ("Instagram", "https://www.instagram.com/tribecrewhq/", '<path fill-rule="evenodd" d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9a5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 7.5 2Zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4h-9ZM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10Zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm5.3-3.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4Z"/>'),
    ("LinkedIn", "https://www.linkedin.com/company/tribecrewhq/", '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4V21H3V9.75Zm6.5 0h3.8v1.55h.06c.53-1 1.83-1.95 3.76-1.95 4 0 4.75 2.55 4.75 5.9V21h-4v-5.1c0-1.23-.03-2.8-1.75-2.8-1.76 0-2.02 1.33-2.02 2.7V21h-4V9.75h-.6Z"/>'),
    ("TikTok", "https://www.tiktok.com/@tribecrewhq", '<path d="M16.6 2h-3.5v13.4a2.7 2.7 0 1 1-2.7-2.7c.27 0 .54.04.8.12V9.25a6.3 6.3 0 1 0 5.4 6.2V8.7a8 8 0 0 0 4.4 1.35V6.55a4.5 4.5 0 0 1-4.4-4.55Z"/>'),
    ("Facebook", "https://www.facebook.com/tribecrewhq", '<path d="M13.6 22v-8.2h2.8l.5-3.4h-3.3V8.2c0-1 .45-1.9 1.9-1.9H17V3.4S15.7 3.2 14.4 3.2c-2.7 0-4.4 1.65-4.4 4.6v2.6H7v3.4h3V22h3.6Z"/>'),
]


def footer(klant=False, contact=False):
    fknop = ("""<a class="btn y fknop" href="#aanvraag">Vraag crew aan</a><p class="fklant">Wil je zelf werken? <a href="/vacatures/">Bekijk de vacatures</a></p>""" if klant else
             """<a class="btn y fknop" href="#aanmelden">Meld je aan</a><p class="fklant">Zoek je mensen? <a href="/personeel-nodig/">Voor opdrachtgevers</a></p>""")
    if contact:
        fknop = fknop.replace("#aanmelden", "/#aanmelden")
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener" aria-label="TribeCrew op {n}"><svg viewBox="0 0 24 24" width="21" height="21" fill="currentColor" aria-hidden="true">{d}</svg></a></li>' for n, u, d in SOCIALS)
    vac = "".join(f'<li><a href="/vacatures/{v["slug"]}/">{e(v["f"])}</a></li>' for v in VAC)
    zoek = "".join(f'<li><a href="/{z["slug"]}/">{e(z["kaarttitel"])}</a></li>' for z in ZOEKPAGINAS)
    ic = lambda d: f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    pin = ic('<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>')
    plekken = "".join(f'<li><a href="/werkgebied/">{pin}{n}</a></li>' for n, _ in PLEKKEN)
    mail = ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>')
    return f'''<footer id="contact"{f' data-ph="{POSTHOG}"' if POSTHOG else ""}><div class="w">
  <div class="fg">
    <div class="fmerk"><img src="/img/logo.svg" alt="TribeCrew, één tribe" width="92" height="102" loading="lazy"><p>Nieuwe festival-, evenementen- en horecacrew uit Oss. Voor scholieren, tussenjaarders en iedereen die horeca gewoon tof vindt.</p><p class="fslogan"><span>Altijd gastvrij</span><span>Altijd paraat</span></p><ul class="fsoc">{soc}</ul></div>
    <details class="fuit" open><summary><h3>Vacatures</h3></summary><ul>{vac}<li><a href="/vacatures/">Alle vacatures</a></li>{zoek}</ul></details>
    <details class="fuit" open><summary><h3>Meer weten</h3></summary><ul><li><a href="/bijbaan/">Bijbaan naast school</a></li><li><a href="/tussenjaar/">Werken in je tussenjaar</a></li><li><a href="/horecaliefhebbers/">Voor horecaliefhebbers</a></li><li><a href="/loon/">Loon</a></li><li><a href="/fleks/">Planning met Fleks</a></li><li><a href="/staffable/">Payroll via Staffable</a></li><li><a href="/groeien/">Groeien</a></li><li><a href="/solliciteren/">Zo werkt solliciteren</a></li><li><a href="/over-tribecrew/">Over TribeCrew</a></li><li><a href="/crew-stories/">Crew stories</a></li><li><a href="/voor-ouders/">Voor ouders</a></li></ul></details>
    <div><h3>Contact</h3><ul class="fcontact"><li><a href="{e(wa())}" target="_blank" rel="noopener" aria-label="App Bradley op {GEG["whatsapp"]}">{WA_SVG.format(s=20)}<span>{GEG["whatsapp"]}</span></a></li><li><a href="mailto:{GEG["email"]}">{mail}<span>{GEG["email"]}</span></a></li><li><div>{pin}<span>{GEG["straat"]}<br>{GEG["postcode"]} {GEG["plaats"]}</span></div></li></ul>{fknop}</div>
  </div>
  <div class="fplaatsen"><h3>Hier werken we nu</h3><ul>{plekken}</ul></div>
  <div class="onder"><span>{e(GEG["handelsnaam"])} · KvK {GEG["kvk"]}</span><span><a href="/privacy/">Privacy</a> · <a href="/cookies/">Cookies</a></span></div>
</div></footer>'''


# Meetprogramma PostHog: vul POSTHOG in tools/inhoud.py in met de projectsleutel (phc_...). Leeg = de site meet niks.
STATISTIEK = ('''    <div><dt>Statistieken</dt><dd>Alleen als je ja zegt, meten we met PostHog hoe je de site gebruikt: welke pagina's je bekijkt, waar je tikt en waar iets niet werkt. We kunnen je bezoek ook terugkijken, om te zien waar mensen vastlopen. Wat je in het formulier typt, zoals je naam en woonplaats, wordt daarbij onleesbaar gemaakt en niet meegestuurd. De gegevens staan op servers in de EU en we gebruiken ze alleen om de site beter te maken. Je kunt je keuze hierboven altijd weer aanpassen.</dd></div>'''
              if POSTHOG else
              '''    <div><dt>Statistieken</dt><dd>Die staan nu uit: we meten op dit moment niks. Gaan we dat later doen, dan vragen we het je eerst en zetten we hier welk programma we gebruiken.</dd></div>''')

COOKIEKAART = '''  <div class="kaart cookiestand"><h2>Jouw keuze</h2><p data-cookiestand>Je hebt nog geen keuze gemaakt.</p><button class="btn p" type="button" data-cookies>Keuze aanpassen</button></div>
''' if POSTHOG else '''  <div class="kaart cookiestand"><h2>Je hoeft niks te kiezen</h2><p>We meten niks, dus we vragen je ook niks.</p></div>
'''
COOKIEREGEL = '''    <div><dt>Je cookiekeuze</dt><dd>We onthouden wat je hebt gekozen (<code>tc-cookies</code>), zodat we het niet steeds opnieuw vragen. Na zes maanden vragen we het nog een keer. Ook dit blijft op je eigen toestel.</dd></div>
''' if POSTHOG else ""


def stickers():
    return '<div class="stickers">' + "".join(f'<a class="s{i}" href="{h}">{e(x)}</a>' for i, (x, h) in enumerate(STICKERS, 1)) + "</div>"


def teambeeld():
    """Bovenaan de teampagina: draaiende slogan om de zon. Bewust geen foto met modellen: hieronder staan de echte mensen."""
    return f'''<div class="beeld embleem" aria-hidden="true"><svg class="ring" viewBox="0 0 400 400"><defs><path id="rond" d="M200 200m-164 0a164 164 0 1 1 328 0a164 164 0 1 1 -328 0"/></defs><text><textPath href="#rond" textLength="1015">Altijd gastvrij • Altijd paraat • Eén tribe • </textPath></text></svg><i><img src="/img/logo-donker.svg" alt="" width="150" height="166"></i></div>'''


BRADLEYKAART = '<div class="metwie"><img src="/img/bradley-app.webp" alt="" width="72" height="72" loading="lazy" decoding="async"><p><b>Je appt met Bradley</b>Je aanmelding komt bij mij binnen. Heb je eerst een vraag? Stel hem gerust.</p></div>'


def meldform(f=""):
    """Aanmelden: de keuzes komen in het WhatsApp-bericht (js/site.js). De site zelf bewaart niks.
    Zonder javascript werkt de knop ook, dan met het standaardbericht."""
    functies = [v["f"] for v in VAC] + ["Weet ik nog niet"]
    f1 = "".join(f'<label><input type="checkbox" name="functie" value="{e(x)}"{" checked" if x == f else ""}><span>{e(x)}</span></label>' for x in functies)
    f2 = "".join(f'<label><input type="radio" name="zoek" value="{e(w)}"><span>{e(t)}</span></label>' for t, w in (
        ("Bijbaan", "een bijbaan naast school"), ("Tussenjaar", "werk in mijn tussenjaar"), ("Horecawerk", "werk in de horeca")))
    return f'''<form class="meldform" data-wa="{GEG["wa"]}" data-mail="{GEG["email"]}" autocomplete="on" method="dialog">
    <div class="fkop" hidden><b></b><i><u></u></i><button type="button" class="terug">Terug</button></div>
    <div class="fstap een"><fieldset><legend>Wat lijkt je leuk? <small>Meer mag</small></legend><div class="chips">{f1}</div></fieldset>
    <fieldset><legend>Wat zoek je? <small>Kies er één</small></legend><div class="chips drie">{f2}</div></fieldset>
    <button type="button" class="btn p verder" hidden>Verder</button></div>
    <div class="fstap twee">
    <div class="velden"><label>Je naam<input type="text" name="naam" autocomplete="name" maxlength="60"></label><label>Je leeftijd<input type="text" name="leeftijd" inputmode="numeric" pattern="[0-9]*" autocomplete="off" maxlength="2"></label><label>Je woonplaats<input type="text" name="plaats" autocomplete="address-level2" maxlength="60"></label></div>
    <p class="tip" role="status"></p>
    <div class="chips samen"><label><input type="checkbox" name="cv" value="1"><span>Ik stuur mijn cv mee</span></label><label><input type="checkbox" name="samen" value="1"><span>Ik meld me samen met iemand aan</span></label></div>
    <p class="cvtip" role="status"></p>
    <div class="voorbeeld ph-no-capture" hidden><small>Dit appje staat straks klaar</small><p></p></div>
    <button type="submit" hidden>Meld je aan</button>
    <a class="wabtn wa ph-no-capture" href="{e(wa(f))}" target="_blank" rel="noopener">{WA_SVG.format(s=30)}<span>Meld je aan via WhatsApp</span></a>
    <p class="gelukt" role="status"></p>
    <p class="meldnoot">Je verstuurt het appje zelf in WhatsApp. Liever mailen? <a class="meldmail ph-no-capture" href="mailto:{GEG["email"]}?subject=Aanmelding%20TribeCrew">Stuur een mail</a>. Lees ook hoe we met <a href="/privacy/">je gegevens</a> omgaan.</p>
    </div>
  </form>'''


def kostenhulp():
    """Klant typt wat hij van plan is. De pagina haalt daar de klus, de gasten, de tijden en de functies uit, geeft advies en rekent mee (js/site.js).
    Er gaat niks naar een server. De uitkomst is altijd een ruime band, nooit een vast tarief. Zonder javascript blijft het voorbeeld staan."""
    kl, rp = KLANTEN["klussen"], KLANTEN["richtprijs"]
    _, _, bon, _, _, gasten, uren, _, per, aan = kl[0]
    rollen = ["Chief", "Captain", "Bar", "Bediening", "Runner", "Keukenhulp", "Garderobe", "Afwas"]
    tel = {n: -(-gasten // per[n]) if n in aan else 0 for n in rollen}
    if sum(tel.values()) >= 8:
        raise SystemExit("rekenhulp: het voorbeeld zonder javascript kent geen Captain, kies minder gasten")
    som = lambda i: sum(tel.values()) * rp["crew"][i] * uren
    stap = 100 if som(1) >= 1000 else 50
    eu = lambda n: "€" + f"{n:,}".replace(",", ".")
    data = lambda b, z, t, g, u, s, p, a: e(json.dumps(dict(bon=b, start=z, tip=t, gasten=g, uren=u, soort=s, per=p, aan=a), ensure_ascii=False))
    keus = "".join(f'<option value="{w}" data-k="{data(*r)}">{e(n)}</option>' for w, n, *r in kl)
    starts = "".join(f'<button type="button" data-start="{w}">{e(n)}</button>' for w, n, *_ in kl)
    return f'''<form class="kosten" id="kosten" method="dialog" {" ".join(f'data-{n}="{x[1]},{x[2]}"' for n, x in rp.items())}>
    <div class="knop"><h3>Vertel wat je van plan bent</h3><div class="draai" hidden>
      <label class="vertel" for="plan">Typ het zoals je het zou appen. Wij denken en rekenen meteen mee.</label>
      <textarea id="plan" name="plan" class="ph-no-capture" rows="3" maxlength="300" placeholder="Bijvoorbeeld: bruiloft met 120 gasten op 12 juni in Veghel, van 18.00 tot 01.00 uur"></textarea>
      <div class="starts" role="group" aria-label="Begin met een voorbeeld"><span>Of begin met een voorbeeld</span>{starts}</div>
      <div class="raad"><b>Ons advies</b><ul aria-live="polite"></ul></div>
      <div class="invoer"><label>Soort klus<select name="ksoort">{keus}</select></label><label>Gasten<input type="text" name="gasten" inputmode="numeric" maxlength="4" value="{gasten}" autocomplete="off"></label><label>Uren<input type="text" name="uren" inputmode="numeric" maxlength="2" value="{uren}" autocomplete="off"></label></div></div>
      <p class="klein">Dit is een ruime schatting voor een gewone dag, zonder btw en reiskosten. Je kunt er geen rechten aan ontlenen. De echte prijs staat in je voorstel.</p></div>
    <div class="bon"><small class="bonkop"><b>{e(bon)}</b><span>{gasten} gasten, {uren} uur</span></small>
      <ul>{"".join(f'<li data-r="{n}"{"" if tel[n] else " hidden"}><span>{n}</span><b>{tel[n]}</b></li>' for n in rollen)}</ul>
      <div class="bij" hidden><span>Ook nodig?</span></div>
      <div class="som" aria-live="polite"><span>Reken ongeveer op</span><b>{eu(som(1) // stap * stap)} tot {eu(-(-som(2) // stap) * stap)}</b></div>
      <a class="btn p neem" href="#aanvraag">Zet dit in mijn aanvraag</a></div>
  </form>'''


def aanvraagform(kwa, kmail):
    """Aanvraag van een klant samenstellen; het bericht gaat via WhatsApp (js/site.js) en de site bewaart niks.
    Zonder javascript blijven de velden weg en werkt de knop met het standaardbericht."""
    rijen = [f'''<div class="aantal"><label for="fn{i}">{e(x)}</label><span><button type="button" data-d="-1" aria-label="Eén minder: {e(x)}">−</button><input id="fn{i}" type="text" inputmode="numeric" maxlength="2" value="0" data-rol="{e(x)}" autocomplete="off"><button type="button" data-d="1" aria-label="Eén meer: {e(x)}">+</button></span></div>''' for i, x in enumerate(KLANTEN["kies"])]
    rij, meer = "".join(rijen[:4]), "".join(rijen[4:])
    soort = "".join(f'<label><input type="radio" name="soort" value="{w}" data-zin="{e(z)}"><span>{e(x)}</span></label>' for w, x, z in KLANTEN["soortkies"])
    return f'''<form class="meldform aanvraag" data-wa="{GEG["wa"]}" data-mail="{GEG["email"]}" method="dialog" novalidate>
    <div class="invul" hidden>
    <fieldset><legend><i>1</i>Waar is het voor?</legend><div class="chips">{soort}</div></fieldset>
    <fieldset><legend><i>2</i>Wie heb je nodig?</legend><div class="aantallen">{rij}</div>
    <details class="meerfn"><summary>Meer functies<small>Zoals runner, garderobe en afwas</small></summary><div class="aantallen">{meer}</div></details></fieldset>
    <fieldset><legend><i>3</i>Wanneer en waar?</legend><div class="velden vier"><label>Datum<input type="date" name="datum"></label><label>Plaats<input type="text" name="plaats" autocomplete="address-level2" maxlength="60"></label><label>Van<input type="time" name="van"></label><label>Tot<input type="time" name="tot"></label></div>
    <label class="extra">Nog iets wat handig is om te weten? <small>Mag leeg blijven</small><textarea name="extra" rows="3" maxlength="400" placeholder="Bijvoorbeeld hoeveel gasten je verwacht en wat je schenkt"></textarea></label>
    <p class="tip" role="status"></p></fieldset>
    <fieldset><legend><i>4</i>Wie vraagt het aan?</legend><div class="velden vier"><label>Je naam<input type="text" name="naam" autocomplete="name" maxlength="60"></label><label>Bedrijf (mag leeg)<input type="text" name="bedrijf" autocomplete="organization" maxlength="80"></label></div></fieldset>
    </div>
    <div class="chatkant">
    {tegel("schort")}
    <figure class="chatkop"><img src="/img/bradley-app.webp" alt="" width="72" height="72" loading="lazy" decoding="async"><figcaption><b>Je appt met Bradley</b>Je hoort binnen 24 uur of het kan</figcaption></figure>
    <div class="chatvak"><h3>Dit wordt je appje</h3><div class="voorbeeld ph-no-capture"><p></p></div>
    <p class="fout" role="alert"></p>
    <a class="wabtn wa ph-no-capture" href="{kwa}" target="_blank" rel="noopener">{WA_SVG.format(s=30)}<span>Open je appje in WhatsApp</span></a>
    <p class="gelukt" role="status"></p>
    <p class="meldnoot">Er is nog niks verstuurd. Dat doe je zelf in WhatsApp. Deze site bewaart niks van je aanvraag. Liever mailen? <a class="meldmail ph-no-capture" href="{kmail}">Stuur een mail</a>. Lees ook hoe we met <a href="/privacy/#klanten">je gegevens</a> omgaan.</p></div>
    </div>
  </form>'''


# bewegende huisstijlvormen: los in de sectie, in de lege rand naast de inhoud (hooguit drie per pagina)
VORMEN = ("haak", "ruit links", "haak")


def met_vormen(html):
    n = iter(VORMEN)

    def zet(m):
        if not re.search(r'<div class="kop"><div>(?:<span class="eb[^>]*>[^<]*</span>)?<h2>(?:(?!</h2>).)*</h2></div>(?:<p class="hulp">.*?</p>)?\s*</div>', m.group(2)):
            return m.group(0)
        v = next(n, None)
        if not v:
            return m.group(0)
        if 'class="faq' in m.group(2):  # naast vragen staat links de titel, dus altijd rechts
            v = v.replace(" links", "")
        if re.search(r'class="(?:tijdlijn|solrij|toog vanaf)', m.group(2)):  # losse tekst zonder kaart: naast de inhoud blijven
            v += " los"
        # direct na de titel: zo begint de vorm op de hoogte van de foto's of kaarten waar hij achter zit
        i = re.search(r'<div class="kop"><div>.*?</h2></div>(?:<p class="hulp">.*?</p>)?\s*</div>', m.group(2), flags=re.S).end()
        return f'{m.group(1)}{m.group(2)[:i]}<i class="vorm v-{v}" aria-hidden="true"></i>{m.group(2)[i:]}'
    return re.sub(r'(<section[^>]*>)(.*?</section>)', zet, html, flags=re.S)


def team_blok():
    """Muur met de crew. De eerste staat groot, de rest eromheen; groeit vanzelf mee."""
    def mens(i, t):
        beeld = (img(t["img"], t["naam"]) if t.get("img") else f'<b class="l{i % 3}" aria-hidden="true">{e(t["naam"][0])}</b>')
        zin = f'<q>{e(t["tekst"])}</q>' if t.get("tekst") else ""
        return f'<li class="mens{" groot" if i == 0 else ""}">{beeld}<div><small>{e(t["rol"])}</small><h3>{e(t["naam"])}</h3>{zin}</div></li>'
    m = "".join(mens(i, t) for i, t in enumerate(TEAM))
    return f'''<ul class="muur">{m}<li class="mens jij klik"><b aria-hidden="true">Jij?</b><div><small>Crew</small><h3><a href="#aanmelden">Hier kom jij te staan</a></h3><span>Meld je aan en bouw mee</span></div></li></ul>'''


def meldblok():
    return f'''<section id="aanmelden" class="meld"><div class="w">
  <div class="meldtekst"><span class="eb y">Aanmelden</span><h2>Meld je aan in één minuut</h2>
    <p class="lead">Tik aan wat je leuk vindt en stuur je appje. Binnen 2 werkdagen hoor je van ons.</p>
    <ul class="zonlijst vinkjes"><li>Ervaring is niet nodig</li><li>Je kunt beginnen vanaf 17 jaar</li><li>Een cv hoeft niet, maar geeft je wel meer kans</li><li>Je loon elke week op je rekening</li></ul>{BRADLEYKAART}</div>
  {meldform()}
</div></section>'''


def groeipad(naar=""):
    """Vier levels met foto. Homepage (naar="/groeien/"): kort en klikbaar. Groeipagina: met de hele uitleg."""
    foto = {"crew": ("level-crew.webp", "Jonge medewerker bediening met een dienblad bij lachende gasten"),
            "core-crew": ("core-crew.webp", "Barvrouw in het zwart maakt twee cocktails af"),
            "captain": ("captain.webp", "Barman in het zwart kijkt naar zijn collega achter de bar"),
            "chief": ("regiomanager.webp", "Lachende leidinggevende met gilet en stropdas bij de bar")}
    if not naar:
        return "".join(f'<div class="lvl" id="{s}"><span class="dot">{i + 1}</span><div class="kaart"><figure class="f-{s}">{img(*foto[s])}</figure><div><small>Level {i + 1}</small><h3>{n}</h3><p>{k}</p><p>{l}</p></div></div></div>' for i, (s, n, k, l) in enumerate(LEVELS))
    return "".join(f'<div class="lvl klik"><span class="dot">{i + 1}</span><div class="kaart"><figure class="f-{s}">{img(*foto[s])}</figure><div><small>Level {i + 1}</small><h3><a href="{naar}#{s}">{n}</a></h3><p>{k}</p></div></div></div>' for i, (s, n, k, _) in enumerate(LEVELS))


def waband(f="", h2="Zin om erbij te komen?", p="Tik aan wat je leuk vindt en stuur je appje. Binnen 2 werkdagen hoor je van ons.", bouw=False):
    if bouw:  # onderaan de homepage: het formulier staat daar al bovenaan
        stappen = "".join(f'<li><i>{n}</i><div><h3>{t}</h3><p>{p}</p></div></li>' for n, (t, p) in enumerate((
            ("Vul het formulier in", "Tik aan wat je leuk lijkt. Je appje staat daarna klaar, je hoeft het alleen nog te versturen."),
            ("We bellen of appen je", "Binnen 2 werkdagen, voor een kort gesprek over wat je zoekt en wanneer je kunt."),
            ("Je gaat aan de slag", "Past het? Dan kies je de diensten die jou uitkomen.")), 1))
        ic = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        return f'''<div class="waband kies"><div class="w">
  <div><span class="eb y">Aanmelden en contact</span><h2>Zin om erbij te komen? <em>App Bradley gewoon</em></h2><p>Vertel wie je bent en wat je leuk lijkt. Binnen 2 werkdagen hoor je van ons.</p>
    <ul class="lijntjes"><li>{WA_SVG.format(s=24)}<div><small>WhatsApp</small><a href="{e(wa(f))}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></div></li>
    <li>{ic}<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 6 8-6"/></svg><div><small>Mail ons</small><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></div></li>
    <li>{ic}<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg><div><small>Hier werken we</small><a href="/werkgebied/">{PLEK}</a></div></li></ul></div>
  <div class="stapkaart"><small>In 3 stappen geregeld</small><ol>{stappen}</ol>
    <a class="wabtn" href="#aanmelden"><span>Meld je aan</span></a><p class="klein">Ervaring is niet nodig</p></div>
</div></div>'''
    return f'''<div class="waband metform" id="aanmelden"><div class="w">
  <div><h2>{h2}</h2><p>{p}</p>{BRADLEYKAART}</div>
  {meldform(f)}
</div></div>'''


def kruimel(crumbs):
    li = "".join(f'<li><a href="{p}">{e(n)}</a></li>' for n, p in crumbs[:-1])
    return f'<nav class="kruimel" aria-label="Kruimelpad"><ol>{li}<li aria-current="page">{e(crumbs[-1][0])}</li></ol></nav>'


def phero(crumbs, eb, h1, lead, knoppen="", foto=None, onder="", eby=False, beeld=""):
    # niet overal dezelfde vorm op de hoek: pagina's voor wie en klanten krijgen de zigzag
    haak = crumbs[-1][1].strip("/") in {x["slug"] for x in [*DOELGROEPEN, *ZOEKPAGINAS]} | {"personeel-nodig"}
    fig = beeld or (f'<div class="beeld{" haak" if haak else ""}"><figure>{img(foto[0], foto[1], lazy=False)}</figure></div>' if foto else "")
    return f'''<div class="phero" data-zoom><div class="w">
  {kruimel(crumbs)}
  <div class="grid{"" if fig else " solo"}"><div>
    <span class="eb{" y" if eby else ""}">{e(eb)}</span>
    <h1{' class="lang"' if fig and max(map(len, re.sub("<[^>]+>", " ", h1).split())) > 12 else ""}>{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<div class="knoppen">{knoppen}</div>' if knoppen else ""}
  </div>{fig}</div>{onder}
</div></div>'''


def knoppen(f="", tweede=("/loon/", "Bekijk je loon")):
    k = '<a class="btn p" href="#aanmelden">Meld je aan</a>'
    if tweede:
        k += f'<a class="btn ol" href="{tweede[0]}">{tweede[1]}</a>'
    return k


def vac_kaart(v):
    taken = "".join(f"<li>{e(t)}</li>" for t in v["taken"])
    return f'''<article class="kaart vac klik">{img(v["img"], v["alt"])}<div class="in">
  <span class="t">{e(v["tag"])}</span><h3><a href="/vacatures/{v["slug"]}/">{e(v["f"])}</a></h3>
  <p class="kort">{e(v["kort"])}</p><h4>Wat ga je doen</h4><ul>{taken}</ul>
  <div class="sp"></div><span class="meer">Lees de hele vacature</span><a class="btn p" href="#aanmelden" data-functie="{e(v["f"])}" aria-label="Meld je aan voor {e(v["f"])}">Meld je aan</a></div></article>'''


def rel(items, vier=False):
    """items: (eyebrow, titel, tekst, href, linktekst)"""
    k = "".join(f'<article class="kaart klik f-{KAARTFOTO[h]}">{foto(KAARTFOTO[h])}{f'<span class="eb y">{e(eb)}</span>' if eb else ""}<h3><a href="{h}">{e(t)}</a></h3><p>{p}</p><span class="meer">{e(m)}</span></article>'
                for eb, t, p, h, m in items)
    return f'<div class="rel{" vier" if vier else ""}">{k}</div>'


def vac_rel(behalve=None):
    return rel([(v["tag"], v["f"], e(v["kort"]), f'/vacatures/{v["slug"]}/', "Bekijk vacature") for v in VAC if v["slug"] != behalve],
               vier=behalve is None)


FAQSOORT = [("prijs", "Prijs en betalen"), ("plan", "Plannen"), ("crew", "De crew"), ("regels", "Regels")]


def faq(items, titel="Vaak gevraagd"):
    """Vragen als (vraag, antwoord) of (vraag, antwoord, soort). Met soorten komen er filterknoppen boven (js/site.js)."""
    d = "".join(f'<details name="vraag"{" open" if i == 0 else ""}{f' data-onderwerp="{x[2]}"' if len(x) > 2 else ""}><summary>{e(x[0])}</summary><div><p>{x[1]}</p></div></details>' for i, x in enumerate(items))
    filt = ""
    if any(len(x) > 2 for x in items):
        knop = "".join(f'<label><input type="radio" name="faqsoort" value="{w}"{" checked" if w == "prijs" else ""}><span>{n}</span></label>' for w, n in [*FAQSOORT, ("", "Alles")])
        filt = f'<div class="chips faqfilter" role="group" aria-label="Kies een onderwerp" hidden>{knop}</div>'
    app = e(f'https://wa.me/{GEG["wa"]}?text={quote("Hoi Bradley, ik heb een vraag.")}')
    return f'''<section class="na" id="vragen"><div class="w">
  <div class="kop"><div><h2>{titel}</h2></div><p class="hulp"><b>Staat je vraag er niet bij?</b>Stel hem gerust aan Bradley.<span><a class="btn p" href="{app}" target="_blank" rel="noopener">App je vraag</a><a href="tel:{GEG["tel"]}">Of bel {GEG["whatsapp"]}</a></span></p></div>
  <div class="faq">{filt}{d}</div>
</div></section>'''


def sectie(h2, inhoud, eb="", id_="", na=True, kop_p="", vlak=False):
    idattr = f' id="{id_}"' if id_ else ""
    ebh = f'<span class="eb y">{e(eb)}</span>' if eb else ""
    kp = f"\n    <p>{kop_p}</p>" if kop_p else ""
    return f'''<section{" class=\"vlak\"" if vlak else " class=\"na\"" if na else ""}{idattr}><div class="w">
  <div class="kop"><div>{ebh}<h2>{h2}</h2></div>{kp}</div>
  {inhoud}
</div></section>'''


def blok(eb, h2, paras, rechts, id_="", na=True, links=""):
    p = "".join(f"<p>{x}</p>" for x in paras)
    idattr = f' id="{id_}"' if id_ else ""
    return f'''<section{" class=\"na\"" if na else ""}{idattr}><div class="w"><div class="blok">
  <div><span class="eb y">{e(eb)}</span><h2>{h2}</h2>{links}</div>
  <div class="tekst">{p}{rechts}</div>
</div></div></section>'''


def loontabel():
    rij = "".join(f'<tr{" class=\"top\"" if i == 0 else ""}><td>{a}</td><td>€{u}</td><td class="inc">€{i_}</td></tr>' for i, (a, u, i_) in enumerate(LOON))
    return f'''<table class="tabel" style="margin-top:18px">
        <thead><tr><th>Leeftijd</th><th>Uurloon</th><th>All-in<small>met vakantiegeld en vakantie-uren</small></th></tr></thead>
        <tbody>{rij}</tbody>
      </table>'''


def rekenaar(sparen=False):
    """Loon uitrekenen, per week of over een paar maanden (js/site.js). Zonder javascript blijft hij weg."""
    k = "".join(f'<label><input type="radio" name="rl" value="{i_.replace(",", ".")}"{" checked" if a.startswith("18") else ""}><span>{a.replace(" jaar en ouder", "+").replace(" jaar", "")}</span></label>' for a, _, i_ in reversed(LOON))
    mnd = '<label class="schuif"><span>Hoe lang <output class="mnd">6 maanden</output></span><input type="range" name="mnd" min="1" max="12" step="1" value="6" aria-label="Aantal maanden"></label>' if sparen else ""
    return f'''<section{"" if sparen else ' class="na"'} id="rekenen" hidden><div class="w"><form class="rekenaar">
    <div><h2>{"Wat levert je jaar op?" if sparen else "Reken je loon uit"}</h2>
      <fieldset><legend>Hoe oud ben je?</legend><div class="chips vijf">{k}</div></fieldset>
      <label class="schuif"><span>Uren per week <output class="uren">8 uur</output></span><input type="range" name="uren" min="4" max="40" step="1" value="{16 if sparen else 8}" aria-label="Uren per week"></label>{mnd}</div>
    <div class="uitkomst" aria-live="polite"><small>{"Dan verdien je in die tijd" if sparen else "Dan verdien je per week"}</small><b></b><p></p></div>
    <p class="klein">Bruto, inclusief vakantiegeld en vakantie-uren. Wat je netto krijgt, verschilt per persoon. {"Het is een rekensom, geen belofte: hoeveel" if sparen else "Hoeveel"} uur je werkt, hangt af van wanneer je kunt en welke diensten er zijn.</p>
  </form></div></section>'''


def functielijst(behalve=None):
    """De vacatures als korte rij links, voor pagina's die over iets anders gaan."""
    k = "".join(f'<li><a href="/vacatures/{v["slug"]}/">{foto(KAARTFOTO["/vacatures/" + v["slug"] + "/"])}<span>{e(v["f"])}</span></a></li>' for v in VAC if v["slug"] != behalve)
    return f'<ul class="functielijst">{k}</ul>'


def eigen_blok(slug):
    """Elke pagina voor een doelgroep heeft één blok dat nergens anders staat."""
    if slug == "bijbaan":
        dagen = [("Ma", "School", ""), ("Di", "School", ""), ("Wo", "School", ""), ("Do", "School", ""), ("Vr", "School", ""), ("Za", "Dienst", "Avond"), ("Zo", "Vrij", "")]
        d = "".join(f'<li class="{dict(Dienst="werkdag", Vrij="vrij").get(w, "school")}"><small>{n}</small><b>{w}</b>{f"<span>{x}</span>" if x else ""}</li>' for n, w, x in dagen)
        return sectie("Zo kan je week eruitzien", f'<ol class="week">{d}</ol><p class="klein">Dit is een voorbeeld. Heb je een toetsweek? Geef het op tijd door.</p>', na=False,
                      kop_p="Minimaal één dag per week. Welke dag dat is, geef je zelf door.")
    if slug == "bijbaan-17-jaar":
        return sectie("Om 23.00 uur ben je klaar", '''<div class="klokblok">
    <div class="dagbalk" role="img" aria-label="Je mag werken tussen 6.00 en 23.00 uur"><i></i><b>Hier mag je werken</b><i></i></div>
    <div class="uren" aria-hidden="true"><span>0.00</span><span>6.00</span><span>23.00</span></div>
    <ul><li><b>9 uur</b>is het meeste op één dag</li><li><b>12 uur</b>rust heb je minstens per dag</li><li><b>45 uur</b>is het meeste in een week, en over vier weken gemiddeld 40</li></ul></div>''', na=False,
                      kop_p="Ook als het feest doorgaat. Zo zijn de regels als je 17 bent, en zo plannen we je in.")
    if slug == "vakantiewerk":
        k = "".join(f'<li><small>{w}</small><h3>{n}</h3><p>{x}</p></li>' for n, w, x in (
            ("Carnaval", "Meld je in januari", "Volle zalen en feesttenten. Een paar dagen flink aanpakken."),
            ("Zomer", "Meld je in het voorjaar", "Feesten en evenementen buiten. De langste vakantie, dus tijd om er goed in te komen."),
            ("Kerst", "Meld je in november", "Diners en feesten, tot en met oud en nieuw.")))
        return sectie("Wanneer meld je je?", f'<ol class="seizoen">{k}</ol>', na=False, kop_p="Liefst een paar weken eerder. Dan is je contract op tijd geregeld.")
    if slug == "tussenjaar":
        return rekenaar(sparen=True)
    if slug == "horecaliefhebbers":
        t = "".join(f'<li><small>Level {i}</small><h3><a href="/groeien/#{s}">{n}</a></h3><p>{x}</p></li>' for i, (s, n, x) in enumerate((
            ("crew", "Crew", "Je leert de plekken en de mensen kennen."), ("core-crew", "Core Crew", "Je bent een vaste kracht en helpt nieuwe mensen."),
            ("captain", "Captain", "Je stuurt een klein team aan."), ("chief", "Chief", "Een hele regio is van jou.")), 1))
        return sectie("Vier stappen omhoog", f'<ol class="trap">{t}</ol>', na=False, kop_p="Iedereen begint onderaan, ook met ervaring. Hoe snel je klimt, ligt aan jou.")
    if slug == "werken-op-festivals":
        t = "".join(f'<li><h3>{n}</h3><p>{x}</p></li>' for n, x in (
            ("Uitgifte", "Bestelling opnemen, afrekenen en drankjes aangeven. Een goede plek om te beginnen."),
            ("Tap", "Tappen en inschenken, zodat er steeds drankjes klaarstaan."),
            ("Runner", "Drank, bekers en ijs aanvullen. Zonder runner staat de bar zo stil."),
            ("Barhoofd", "Verdeelt de plekken en springt bij waar het vastloopt.")))
        return sectie("Vier plekken achter de bar", f'<ol class="toog">{t}</ol>', na=False,
                      kop_p='Op een grote bar heeft iedereen een vaste plek. <a class="meer" href="/crew-stories/achter-de-festivalbar/">Lees wie wat doet</a>')
    if slug == "horeca-zonder-ervaring":
        t = "".join(f"<li><q>{v}</q><p>{a}</p></li>" for v, a in (
            ("Ik heb nog nooit een dienblad vastgehad.", "Hoeft ook niet. Dat leer je hier."),
            ("Wat als ik iets laat vallen?", "Dat gebeurt iedereen. Zeg het, dan ruimen we het samen op."),
            ("Ik ken er nog niemand.", "Bij je eerste dienst loopt er een buddy met je mee."),
            ("Ik heb niks voor op mijn cv.", "Een appje is genoeg. Heb je wel een cv, dan helpt dat.")))
        return sectie("Denk je dit ook?", f'<ul class="twijfels">{t}</ul>', na=False)
    raise SystemExit(f"geen eigen blok voor {slug}")


def cijfers(items):
    # cijfers zijn feiten om te lezen, geen links (wens gebruiker); het derde veld wordt genegeerd
    d = "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s, _ in items)
    return f'<div class="cijfers{" drie" if len(items) == 3 else ""}">{d}</div>'


# Bovenaan elke pagina: waarom het leuk is om hier te werken. Loon en reiskosten staan bewust lager (wens Bradley).
# "Als het past" laten staan: samen ingedeeld worden kunnen we niet beloven.
STD_CIJFERS = [("Samen", "Neem je vrienden mee. Als het past, sta je op dezelfde dienst.", ""),
               ("1 team", "Wordt het druk, dan springt er iemand bij.", ""),
               ("Plezier", "Een dienst moet leuk zijn. Daar zorgen we samen voor.", ""),
               ("1 buddy", "Nieuw in de horeca? Dan loopt er iemand met je mee.", "")]


# ------------------------------------------------------------------ pagina
def css_versie():
    h = hashlib.sha1()
    for f in ("css/basis.css", "css/pagina.css", "js/site.js", "anim.css", "anim.js", "licht.css", "thema.js"):
        if (ROOT / f).exists():
            h.update((ROOT / f).read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:8]


def kop(p):
    url = SITE + "/" + p["pad"]
    robots = "noindex,follow" if p.get("noindex") else "index,follow,max-image-preview:large"
    can = "" if p.get("noindex") else f'<link rel="canonical" href="{url}">\n'
    lds = "\n".join(ld(x) for x in p.get("ld", []))
    og, og_alt = p.get("og") or (OG_IMG, "TribeCrew: kom bij de crew. Bijbaan in horeca en op evenementen, in Veghel, Gemert, Tilburg en Zoelen.")
    pre = f'<link rel="preload" as="image" href="{p["preload"]}" fetchpriority="high">\n' if p.get("preload") else ""
    return f'''<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{can}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico?v=5" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=5" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png?v=5">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="TribeCrew">
<meta property="og:title" content="{e(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(p.get("og_title", p["title"]))}">
<meta name="twitter:description" content="{e(p["desc"])}">
<meta name="twitter:image" content="{SITE}{og}">
<noscript><style>.meldform :is(fieldset,.velden,.samen){{display:none}}</style></noscript>
{pre}{lds}'''


FONTS = '''<link rel="preload" href="/css/fonts/barlow-condensed-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/css/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link href="/css/fonts.css" rel="stylesheet">'''


# Wat een pagina mag laden. Alleen eigen bestanden, dus binnengesmokkelde code draait niet. GitHub Pages kent geen eigen headers, daarom als meta.
PH_BRON = " https://*.i.posthog.com" if POSTHOG else ""
CSP = (f"default-src 'none'; script-src 'self'{PH_BRON}; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'{PH_BRON}; "
       f"{'worker-src blob:; ' if POSTHOG else ''}manifest-src 'self'; form-action 'none'; base-uri 'none'"
       + ("" if POSTHOG else "; require-trusted-types-for 'script'; trusted-types 'none'"))
VEILIG = f'''<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">'''


def pagina(p, v):
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
{VEILIG}
<meta name="viewport" content="width=device-width, initial-scale=1">
{kop(p)}
{FONTS}
<link rel="stylesheet" href="/css/basis.css?v={v}">
<link rel="stylesheet" href="/css/pagina.css?v={v}">
<link rel="stylesheet" href="/anim.css?v={v}">
<link rel="stylesheet" href="/licht.css?v={v}">
<script src="/thema.js?v={v}"></script>
</head>
<body data-p="{p.get("key", "sub")}">
{header(p.get("nav", ""), p.get("key") == "klant", p.get("key") == "contact")}

<main id="top">
{met_vormen(p["body"])}
{p["wa"] if isinstance(p.get("wa"), str) else waband(**p.get("wa", {}))}
</main>

<a href="#top" class="naarboven" aria-label="Terug naar boven">↑</a>

{footer(p.get("key") == "klant", p.get("key") == "contact")}
<script src="/js/site.js?v={v}" defer></script>
<script src="/js/cookies.js" defer></script>
<script src="/anim.js?v={v}" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ landingspagina's: vaste opbouw
def info_grid(items, naam=""):
    """Kaarten met uitleg. Een item met een derde waarde krijgt het antwoord groot in beeld (pagina voor ouders)."""
    if any(len(i) > 2 for i in items):
        k = [f'<div class="kaart"><h3>{e(t)}</h3>{f'<b>{e(g[0])}</b>' if g else ""}<p>{e(x)}</p></div>' for t, x, *g in items]
        return f'<div class="feiten">{k[0]}{tegel(naam)}{"".join(k[1:])}</div>'
    k = "".join(f'<div class="kaart"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in items)
    g = f'<div class="grid2 info">{k}</div>'
    return f'<div class="metfoto">{tegel(naam)}{g}</div>' if naam else g


def kaart_plekken(los=False):
    """Kaart met de plekken waar we werken, op de juiste plaats ten opzichte van elkaar, met stippellijnen vanuit Oss.
    los=True geeft alleen de tekening, met een gebied eromheen (contactpagina)."""
    xy = lambda n: (round((LIGGING[n][1] - 5.091) * 0.62 * 1080 + 70), round((51.91 - LIGGING[n][0]) * 1080 + 50))
    ox, oy = xy("Oss")
    lijnen = punten = ""
    for n, kant in ((n, v[2]) for n, v in LIGGING.items()):
        x, y = xy(n)
        thuis = n == "Oss"
        if not thuis:
            mx, my = (ox + x) / 2 + (y - oy) * 0.16, (oy + y) / 2 - (x - ox) * 0.16
            lijnen += f'<path d="M{ox} {oy}Q{mx:.0f} {my:.0f} {x} {y}"/>'
        tx, ty, anker = {"r": (x + 24, y + 9, "start"), "l": (x - 24, y + 9, "end"), "o": (x, y + 44, "middle")}[kant]
        if thuis:
            ty = y - 10
        punten += (f'<g{" class=\"thuis\"" if thuis else ""}><circle cx="{x}" cy="{y}" r="{15 if thuis else 11}"/><text x="{tx}" y="{ty}" text-anchor="{anker}">{n}{' <tspan class="bij">thuisbasis</tspan>' if thuis else ""}</text></g>')
    if los:
        return f'''<div class="plekkaart gebied"><svg viewBox="-50 -50 720 620" role="img" aria-label="Kaart met Oss als thuisbasis en stippellijnen naar {PLEK}"><path class="vlek" d="M-22 350C-50 170 110 -24 300 -28S600 70 645 250 620 530 430 540 20 560 -22 350Z"/><g class="lijnen">{lijnen}</g>{punten}</svg></div>'''
    return f'''<div class="kaart plekkaart">
    <div><h3>Vanuit Oss naar je dienst</h3><p>Oss is onze thuisbasis, maar je diensten zijn op de vier plekken eromheen.</p><p>Je hoeft niet op alle plekken te werken. Kijk vooral of je er kunt komen en 's avonds laat ook weer thuis kunt komen. Je krijgt €0,23 per kilometer.</p></div>
    <svg viewBox="0 0 590 480" role="img" aria-label="Kaart met Oss als thuisbasis en stippellijnen naar {PLEK}"><g class="lijnen">{lijnen}</g>{punten}</svg>
  </div>'''


def tijdlijn(items=TIJDLIJN):
    """Vier kaartjes langs een stippellijn: Bradleys weg naar TribeCrew en hoe een dienst verloopt."""
    li = "".join(f'<li><b>{e(w)}</b><div><h3>{e(k)}</h3><p>{e(x)}</p></div></li>' for w, k, x in items)
    return f'<div class="tijdlijn"><svg viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path d="M60 26C150 26 230 26 270 48S390 74 440 52 520 26 590 26 730 28 780 50 900 74 990 40"/></svg><ol>{li}</ol></div>'


def gesprek():
    """Telefoon met een verzonnen voorbeeldgesprek."""
    r = "".join(f'<p class="tijd">{e(x)}</p>' if wie == "tijd" else f'<p class="{"ik" if wie else "wij"}"><span class="sr">{"Sam" if wie else "TribeCrew"}: </span>{e(x)}</p>' for wie, x in GESPREK)
    return f'''<figure class="chat"><div class="tel"><div class="scherm"><div class="chatkop"><img src="/img/zon.svg" alt="" width="34" height="18" loading="lazy"><b>TribeCrew</b></div>{r}</div></div><figcaption class="klein">Dit gesprek is een voorbeeld.</figcaption></figure>'''


def afspraken(na=True):
    k = "".join(f'<div class="kaart"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in AFSPRAKEN)
    return sectie("Goed om te weten", f'<div class="grid3 afspraken">{k}</div>', id_="afspraken", na=na)


# Vragen die overal terugkwamen, staan nu alleen nog op de pagina waar ze horen.
ALGEMEEN = {v[0] for v in Q.values()}
VASTE_PLEK = {
    "loon/": {"loon", "reis"}, "vacatures/": {"leeftijd", "start", "waar"},
    "solliciteren/": {"min", "afmeld", "id", "start"},
}


def eigen_vragen(p, pad):
    """De hoofdvraag van de pagina eerst, daarna alleen vragen die bij dit onderwerp horen."""
    mag = {Q[k][0] for k in VASTE_PLEK.get(pad, ()) if k in Q}
    v, paras = p["vraag"]
    return [(v, " ".join(e(x) for x in paras))] + [f for f in p["faq"] if f[0] != v and (f[0] not in ALGEMEEN or f[0] in mag)]


def bedrag(s):
    """{18x5} wordt het all-in loon van iemand van 18 voor 5 uur."""
    per = {a[:2]: float(i_.replace(",", ".")) for a, _, i_ in LOON}
    return re.sub(r"\{(\d\d)x(\d+)\}", lambda m: "€" + f"{per[m[1]] * int(m[2]):,.2f}".translate(str.maketrans(",.", ".,")), s)


def eigen_extra(pad):
    """De blokken uit extra.py: alleen op deze pagina, elk in een vorm die bij het onderwerp past."""
    uit = []
    for i, (soort, titel, intro, *r) in enumerate(EXTRA.get(pad, ())):
        if soort == "gids":
            rij = "".join(f"<div><dt>{e(a)}</dt><dd>{x}</dd></div>" for a, x in r[1])
            html = f'<div class="gids{" om" if i % 2 else ""}">{tegel(r[0])}<dl>{rij}</dl></div>'
        elif soort == "keus":
            html = '<div class="keus">' + "".join(f'<div><h3>{e(h)}</h3><ul>{"".join(f"<li><span>{x}</span></li>" for x in l)}</ul></div>' for h, l in r[:2]) + "</div>"
        elif soort == "som":
            html = f'<dl class="sommen s{len(r[0])}">' + "".join(f"<div><dt>{e(a)}</dt><dd><b>{bedrag(b)}</b>{bedrag(x)}</dd></div>" for a, b, x in r[0]) + "</dl>" + (f'<p class="klein">{bedrag(r[1])}</p>' if r[1] else "")
        elif soort == "lijn":
            html = tijdlijn(r[0])
        elif soort == "woorden":
            html = '<dl class="ook">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in r[0]) + "</dl>"
        elif soort == "vergelijk":
            bol = lambda n: f'<i class="bol b{n}" role="img" aria-label="{("weinig", "gemiddeld", "veel")[n - 1]}"></i>'
            html = '<table class="vergelijk"><thead><tr><th>Functie</th>' + "".join(f"<th>{e(k)}</th>" for k in r[0]) + "</tr></thead><tbody>" + "".join(
                f'<tr><th scope="row"><a href="{u}">{e(n)}</a><small>{e(x)}</small></th>' + "".join(f'<td data-kop="{e(k)}">{bol(p)}</td>' for k, p in zip(r[0], ps)) + "</tr>" for n, u, ps, x in r[1]) + "</tbody></table>"
        else:
            raise SystemExit(f"onbekende vorm {soort} in extra.py")
        uit.append(sectie(e(titel), html, na=False, kop_p=e(intro)))
    return "".join(uit)


def landing(pad, nav, p, cr, eb, knop=None, extra="", na_vraag="", ld_extra=(), wa_=None, onder="", eby=False, voor="", beeld=""):
    """Kop (foto, h1, lead) -> het onderwerp van de pagina -> eigen vragen -> aanmelden."""
    vragen = eigen_vragen(p, pad)
    info = sectie(e(p.get("info_h2", "Zo zit het")), info_grid(p["info"], INFOFOTO.get(pad, "")), na=False) if p.get("info") else ""
    body = (phero(cr, eb, e(p["h1"]), e(p["lead"]), knop if knop is not None else knoppen(tweede=("/vacatures/", "Bekijk de vacatures")), beeld=beeld, foto=(p["img"], p["alt"]) if p.get("img") else None, onder=onder, eby=eby)
            + voor + info + extra + eigen_extra(pad) + na_vraag + faq(vragen))
    d = dict(pad=pad, nav=nav, title=p["title"], desc=p["desc"], preload=f'/img/{p["img"]}' if p.get("img") else "",
             ld=[*ld_extra, kruimel_ld(cr), faq_ld(vragen)], body=body)
    if wa_:
        d["wa"] = wa_
    return d


def app_blok():
    """Telefoon met een eigen voorbeeldscherm dat de Fleks-app volgt (nagebouwd, geen schermafdruk; voorbeelddiensten) en uitleg eromheen."""
    ico = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
    pin = ico('<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.500a2.500 2.500 0 0 1 0 5Z" fill="currentColor" stroke="none"/>'.replace("500", "5"))
    kal = ico('<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8 2.5V6M16 2.5V6"/>')
    dagen = "".join(f'<i{" class=\"aan\"" if n == 16 else ""}>{d}<b>{n}</b></i>' for d, n in
                    (("za", 16), ("zo", 17), ("ma", 18), ("di", 19), ("wo", 20), ("do", 21), ("vr", 22)))
    diensten = "".join(f'<div class="dienst">{img(f, "")}<em>{s}</em><strong>{t}</strong><span>{pin}{w}</span><span>{kal}{d}</span></div>' for f, s, t, w, d in (
        ("bar.webp", "1 Dienst", "Feest - Bar", "Veghel, evenementenlocatie", "Diensten vanaf 16-01 tot 16-01"),
        ("bediening.webp", "2 Diensten", "Diner - Bediening", "Gemert, feestlocatie", "Diensten vanaf 16-01 tot 17-01")))
    tabs = "".join(f'<i{" class=\"aan\"" if n == 0 else ""}>{ico(d)}{t}</i>' for n, (t, d) in enumerate((
        ("Open jobs", '<path d="M3 11 12 3l9 8M5 9.500V21h14V9.500M9.500 21v-6.500h5V21"/>'.replace("500", "5")),
        ("Mijn jobs", '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M9 7v13M15 7v13"/>'),
        ("Agenda", '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8 2.5V6M16 2.5V6"/>'),
        ("Notificaties", '<path d="M6 17V10.500a6 6 0 0 1 12 0V17l2 1.500H4L6 17ZM10 21h4"/>'.replace("500", "5")),
        ("Meer", '<rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>'))))
    status = '<div class="status"><b>09:59</b><u></u><span>' + ico('<path d="M2.500 9.500a14 14 0 0 1 19 0M6 13.500a9 9 0 0 1 12 0M9.500 17a4 4 0 0 1 5 0"/>'.replace("500", "5")) + '<b>90</b></span></div>'
    filt = ico('<path d="M3 6h18M3 12h18M3 18h18"/><g fill="currentColor" stroke="none"><circle cx="15" cy="6" r="2.800"/><circle cx="9" cy="12" r="2.800"/><circle cx="14" cy="18" r="2.800"/></g>'.replace("800", "8"))
    punten = "".join(f'<div class="punt p{i}"><h3>{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate((
        ("Geef door wanneer je kunt", "Tentamens, vakantie of juist een vrij weekend? Zet het in de app, dan plannen we eromheen."),
        ("Kies je diensten", "Bij Open jobs zie je welke diensten er zijn: waar, hoe laat en wat je gaat doen. Past het? Dan meld je je aan."),
        ("Altijd op de hoogte", "Je krijgt een melding bij een nieuwe dienst of als er iets verandert. De info voor je dienst staat erbij."),
        ("Je uren kloppen", "Je checkt in en uit met je telefoon. Zo zie je zelf wat je gewerkt hebt.")), 1))
    return f'''<div class="appblok">{punten}
    <div class="tel" role="img" aria-label="Voorbeeld van de Fleks-app: het scherm Open jobs met de dagen van de week en twee diensten, met onderin de knoppen Open jobs, Mijn jobs, Agenda, Notificaties en Meer"><div class="scherm">
      <div class="top">{status}<strong>Open jobs{filt}</strong></div>
      <div class="maand">januari 2027</div>
      <div class="dagen">{dagen}</div><div class="ververst">Laatst ververst: 14-01-2027 09:14</div>{diensten}
      <div class="tabs">{tabs}</div>
    </div></div>
  </div>
  <p class="klein appnoot">Zo herken je de Fleks-app. De diensten op dit scherm zijn voorbeelden.</p>'''


# ------------------------------------------------------------------ alle pagina's
def datum_nl(d):
    j, m, dag = d.split("-")
    return f"{int(dag)} {'januari februari maart april mei juni juli augustus september oktober november december'.split()[int(m) - 1]} {j}"


def blog_ld(a, beeld):
    url = f'{SITE}/crew-stories/{a["slug"]}/'
    return {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["h1"], "description": a["desc"], "image": SITE + "/img/" + beeld,
            "datePublished": a["datum"], "dateModified": a.get("bijgewerkt", a["datum"]), "inLanguage": "nl-NL", "mainEntityOfPage": url,
            "author": {"@type": "Organization", "name": "TribeCrew", "url": SITE + "/"}, "publisher": {"@id": ORG_ID, "@type": "Organization", "name": "TribeCrew"}}


def artikel(a):
    """Lopende tekst: kopjes met alinea's of lijsten."""
    def stuk(x):
        return x if x.startswith("<") and x[1:3] in ("ol", "ul") else f"<p>{x}</p>"
    quote = f'<p class="uitspraak">{e(a["quote"])}</p>' if a.get("quote") else ""
    delen = "".join(f"<h2>{e(h)}</h2>{''.join(map(stuk, ps))}" for h, ps in a["tekst"])
    bron = f'<p class="klein">{a["bron"]}</p>' if a.get("bron") else ""
    naast = quote or tegel(a["foto2"])  # verhalen krijgen een uitspraak, nooit een foto van iemand anders
    return f'<section><div class="w leesblok"><article class="artikel">{delen}{bron}<p class="klein">{e(a.get("naam", "TribeCrew"))}, {datum_nl(a["datum"])}</p></article><aside>{naast}</aside></div></section>'


def blogkaarten(behalve=None):
    k = [(a["eb"], a["h1"], e(a["kort"]), f'/crew-stories/{a["slug"]}/', "Lees verder") for a in ARTIKELEN if a["slug"] != behalve]
    if behalve:
        k = k[:2] + [("Meedoen", "Horeca zonder ervaring", "Nog nooit gewerkt in de horeca? Zo begin je bij ons.", "/horeca-zonder-ervaring/", "Lees verder")]
    return rel(k)


def nieuwskaarten():
    """Nieuws met foto en datum. De nieuwste staat groot bovenaan."""
    k = "".join(f'<article class="kaart klik"><figure>{foto(a["foto"])}</figure><div><small>{e(a["eb"])}, {datum_nl(a["datum"])}</small><h3><a href="/crew-stories/{a["slug"]}/">{e(a["h1"])}</a></h3><p>{e(a["kort"])}</p><span class="meer">Lees verder</span></div></article>' for a in NIEUWS)
    return f'<div class="nieuws">{k}</div>'


def vertel_link():
    bericht = "Hoi Bradley, ik wil mijn verhaal vertellen voor de site.\n\n" + "\n\n".join(f"{i}. {x}" for i, x in enumerate(VERHAALVRAGEN, 1))
    return e(f'https://wa.me/{GEG["wa"]}?text={quote(bericht)}')


def uitgelicht():
    """Het nieuwste verhaal, groot bovenaan."""
    x = VERHALEN[0]
    return f'''<article class="kaart klik uitgelicht">{img(x["img"], x["alt"], lazy=False)}<div><span class="eb">{e(x["naam"])}, {e(x["rol"].lower())}</span><h2><a href="/crew-stories/{x["slug"]}/">{e(x["h1"])}</a></h2><q>{e(x["quote"])}</q><span class="meer">Lees het verhaal</span></div></article>'''


def mensen_blok():
    """Iedereen uit het team, behalve wie al groot bovenaan staat. Heeft iemand een verhaal in blog.py, dan wordt de kaart vanzelf een link."""
    verhaal = {x["naam"]: x for x in VERHALEN}

    def mens(i, t):
        naam = t["naam"].split()[0]
        x = verhaal.get(naam)
        beeld = img(t["img"], t["naam"]) if t.get("img") else f'<b class="l{i % 3}" aria-hidden="true">{e(naam[0])}</b>'
        kop, zin = (f'<a href="/crew-stories/{x["slug"]}/">{e(naam)}</a>', f'<q>{e(x["quote"])}</q>') if x else (e(naam), "<span>Verhaal komt nog</span>")
        return f'<li class="mens{" klik" if x else ""}">{beeld}<div><small>{e(t["rol"])}</small><h3>{kop}</h3>{zin}</div></li>'
    m = "".join(mens(i, t) for i, t in enumerate(TEAM) if t["naam"].split()[0] != VERHALEN[0]["naam"])
    return f'''<ul class="muur mensen">{m}<li class="mens jij roze klik"><b aria-hidden="true">?</b><div><small>Crew</small><h3><a href="#aanmelden">Jouw gezicht hier?</a></h3><span>Meld je aan</span></div></li></ul>'''


def paginas():
    P = []
    H = ("Home", "/")

    # vacatures-overzicht
    cr = [H, ("Vacatures", "/vacatures/")]
    soorten = [(d["kaarttitel"], d["kaarttekst"], d["slug"]) for d in [*DOELGROEPEN, *ZOEKPAGINAS]]
    P.append(landing("vacatures/", "Vacatures", VACATURES, cr, "Vacatures", knop=knoppen(), onder=cijfers(STD_CIJFERS),
                     voor=sectie("Alle vacatures", f'<div class="vacs">{"".join(vac_kaart(v) for v in VAC)}</div>', na=False,
                                 kop_p="Tik bij je favoriete functie op Meld je aan. Die staat dan al aangevinkt in het formulier.") + DIENSTEN,
                     na_vraag=sectie("Wat past bij jouw situatie?", rel([("", t, e(x), f"/{u}/", "Lees meer") for t, x, u in soorten], vier=True)[:-6]
                                     + '<article class="kaart klik twijfel"><h3><a href="#aanmelden" data-functie="Weet ik nog niet">Weet je het nog niet?</a></h3><p>Meld je gewoon aan. Dan kijken we samen wat bij je past.</p><span class="meer">Meld je aan</span></article></div>', eb="Voor wie", vlak=True)))

    # per vacature
    for v in VAC:
        cr = [H, ("Vacatures", "/vacatures/"), (v["f"], f'/vacatures/{v["slug"]}/')]
        taken = "".join(f"<li>{e(t)}</li>" for t in v["taken"])
        jij = "".join(f"<li>{e(t)}</li>" for t in v["jij"])
        beschrijving = ("".join(f"<p>{e(x)}</p>" for x in [v["lead"]] + [re.sub(r"^Ja\. ", "", z) for z in v["vraag"][1]])
                        + f"<p><strong>Wat ga je doen</strong></p><ul>{taken}</ul><p><strong>Wie ben jij</strong></p><ul>{jij}</ul>"
                        + "<p>Loon per leeftijd, elke week uitbetaald, all-in inclusief vakantiegeld en vakantie-uren. "
                          "Met 17 jaar is dat €10,05 per uur, vanaf 21 jaar €18,27.</p>"
                          "<p>Je werkt vooral op avonden en in het weekend, op dagen die jij doorgeeft, minimaal één dag per week (alleen vakantiewerk kan in overleg). Ervaring en diploma's zijn niet nodig. Je krijgt €0,23 per kilometer reiskosten.</p>"
                          f"<p>We werken nu in {PLEK}. De thuisbasis is Oss. Solliciteren: stuur een appje naar {GEG['whatsapp']} of mail naar {GEG['email']}.</p>")
        job = {
            "@context": "https://schema.org", "@type": "JobPosting",
            "title": v["functie"], "description": beschrijving,
            "identifier": {"@type": "PropertyValue", "name": "TribeCrew", "value": v["slug"]},
            "datePosted": GEPLAATST, "employmentType": "PART_TIME",
            "hiringOrganization": {"@type": "Organization", "@id": ORG_ID, "name": "TribeCrew", "sameAs": SITE + "/", "logo": SITE + "/img/logo-512.png"},
            # alleen waar nu echt diensten zijn
            "jobLocation": [{"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": n, "addressRegion": pr, "addressCountry": "NL"}} for n, pr in PLEKKEN],
            "baseSalary": {"@type": "MonetaryAmount", "currency": "EUR",
                           "value": {"@type": "QuantitativeValue", "minValue": LOON_MIN, "maxValue": LOON_MAX, "unitText": "HOUR"}},
            "directApply": True,
            "experienceRequirements": "no requirements", "educationRequirements": "no requirements",
            "industry": "Horeca en evenementen", "workHours": "Avonden en weekenden, in overleg",
            "url": f'{SITE}/vacatures/{v["slug"]}/',
        }
        lijsten = sectie("Wat je doet en wie je bent", f'''<div class="grid2 metteg">
    {tegel(INFOFOTO[f'vacatures/{v["slug"]}/'])}
    <div class="kaart"><h3>Wat ga je doen</h3><ul class="zonlijst">{taken}</ul></div>
    <div class="kaart"><h3>Wie ben jij</h3><ul class="zonlijst">{jij}</ul></div>
  </div>''', eb="Het werk", na=False)
        voor_, druk, na_ = DIENST[v["slug"]]
        lijsten += sectie("Zo loopt een dienst", tijdlijn([
            ("Start", "Inchecken", "Je komt op tijd, checkt in met Fleks en hoort waar je staat en met wie."),
            ("Voor", "Klaarzetten", voor_), ("Druk", "Vol aan de bak", druk), ("Klaar", "Afsluiten", na_)]),
            kop_p="Elke dienst is anders, maar zo gaat het meestal.") + afspraken()
        deel = "https://wa.me/?text=" + quote(f'Is dit iets voor jou? {v["functie"]} bij TribeCrew: {SITE}/vacatures/{v["slug"]}/')
        P.append(landing(f'vacatures/{v["slug"]}/', "Vacatures", v, cr, f'Vacature · {v["tag"]}', knop=knoppen(v["f"]), onder=cijfers([(*x, "") for x in WERKPUNTEN[v["slug"]]]),
                         extra=lijsten, ld_extra=[job],
                         na_vraag=sectie("Andere vacatures", functielijst(v["slug"]), vlak=True,
                                         kop_p=f'Ken je iemand die dit leuk vindt? <a class="meer" href="{e(deel)}" target="_blank" rel="noopener">App deze vacature door</a>'),
                         wa_=dict(f=v["f"], h2=v["wa_h2"], p="Vul in wie je bent, dan staat je appje klaar. Je hoeft het alleen nog te versturen.")))

    # doelgroepen
    for d in DOELGROEPEN:
        cr = [H, (d["h1"], f'/{d["slug"]}/')]
        P.append(landing(f'{d["slug"]}/', "Voor wie", d, cr, d["eb"], voor=eigen_blok(d["slug"]),
                         na_vraag=sectie("Kies je plek", functielijst(), eb="Vacatures", vlak=True)))

    # veelgezochte vragen
    for z in ZOEKPAGINAS:
        cr = [H, (z["kaarttitel"], f'/{z["slug"]}/')]
        P.append(landing(f'{z["slug"]}/', "Voor wie", z, cr, z["eb"], voor=eigen_blok(z["slug"]),
                         na_vraag=sectie("Kies je plek", functielijst(), eb="Vacatures", vlak=True)))

    cr = [H, ("Voor ouders", "/voor-ouders/")]
    vraag = f'https://wa.me/{GEG["wa"]}?text=' + quote("Hoi Bradley, mijn kind wil bij TribeCrew werken en ik heb een vraag.")
    P.append(landing("voor-ouders/", "Voor wie", OUDERS, cr, "Voor ouders", eby=True,
                     knop=f'<a class="btn p" href="{e(vraag)}" target="_blank" rel="noopener">App Bradley</a><a class="btn ol" href="/bijbaan-17-jaar/">Werken met 17 jaar</a>',
                     wa_=f'''<div class="waband ouders" id="aanmelden"><div class="w">
  <div><h2>Nog een vraag?</h2><p>App of bel gerust. Je krijgt mij, Bradley, zelf aan de lijn.</p></div>
  <div class="knoppen"><a class="btn p" href="{e(vraag)}" target="_blank" rel="noopener">App Bradley</a><a class="btn ol" href="/solliciteren/#aanmelden">Je kind aanmelden</a></div>
</div></div>'''))

    # Fleks (planning) en Staffable (payroll): twee aparte pagina's
    def stapkaarten(items, soort):
        return f'<div class="{soort}">' + "".join(f'<div class="kaart stap"><b>{n:02d}</b><h3>{e(t)}</h3><p>{x}</p></div>' for n, (t, x) in enumerate(items, 1)) + "</div>"

    def uitleglijst(items):
        return '<dl class="uitleg">' + "".join(f"<div><dt>{e(t)}</dt><dd>{x}</dd></div>" for t, x in items) + "</dl>"

    def zoinfo(pad, naam, eb, p, tweede, body):
        cr = [H, (naam, f"/{pad}")]
        P.append(dict(pad=pad, nav="", title=p["title"], desc=p["desc"], preload=f'/img/{p["img"]}' if p.get("img") else "",
                      ld=[kruimel_ld(cr), faq_ld(eigen_vragen(p, "loon/"))],
                      body=phero(cr, eb, e(p["h1"]), e(p["lead"]), knoppen(tweede=tweede), (p["img"], p["alt"])) + body
                      + faq(eigen_vragen(p, "loon/"))))

    # Staat bewust nergens in menu of footer: medewerkers krijgen het adres tribecrew.nl/login van ons.
    # Crew login: ons eigen welkomstscherm, daarna het echte inlogscherm voor medewerkers bij Fleks.
    # Hier nooit velden voor gebruikersnaam of wachtwoord zetten: die horen alleen bij Fleks zelf.
    # Op deze pagina noemen we Fleks bewust niet; uitleg staat op /fleks/ en in de privacyverklaring.
    p, cr = CREWPAGINA, [H, ("Crew login", "/login/")]
    appje = lambda t: e(f'https://wa.me/{GEG["wa"]}?text=' + quote(t))
    ic = lambda d: f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    uit = ' target="_blank" rel="noopener"'
    tegels = "".join(f'<div class="kaart klik"><span class="ic">{ic(d)}</span><h3><a href="{u}"{x}>{h}</a></h3><p>{tx}</p></div>' for h, tx, u, x, d in [
        ("Mijn diensten", "Bekijk waar en hoe laat je werkt.", CREWWEB, "", '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
        ("Beschikbaarheid", "Geef door wanneer je kunt werken.", CREWWEB, "", '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>'),
        ("Loon en contract", "Lees waar je loonstrook en contract staan.", "/staffable/", "", '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/>'),
        ("Ziek of kun je niet?", "Kun je je niet meer afmelden? App of bel meteen.", appje("Hoi Bradley, ik kan niet werken op "), uit, '<path d="M12 8v5M12 16.5v.01"/><circle cx="12" cy="12" r="9"/>'),
        ("Uren kloppen niet", "Stuur de datum en de juiste tijden.", appje("Hoi Bradley, mijn uren kloppen niet. Het gaat om de dienst van "), uit, '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
        ("Hulp bij inloggen", "Nog geen uitnodiging of kom je er niet in?", appje("Hoi Bradley, het inloggen lukt niet. Mijn naam is "), uit, '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7L4 20Z"/>'),
    ])
    P.append(dict(pad="login/", nav="", noindex=True, title=p["title"], desc=p["desc"], ld=[kruimel_ld(cr)],
                  body=phero(cr, "Voor de crew", p["h1"], p["lead"], beeld=f'''<div class="inlog">
      <img src="/img/logo-donker.svg" alt="" width="66" height="73">
      <h2>Welkom terug</h2>
      <p>Log in met de gebruikersnaam en het wachtwoord van je crewaccount.</p>
      <a class="btn p" href="{CREWWEB}">Inloggen</a>
      <p class="klein">Je gaat naar het beveiligde inlogscherm van onze planning. Dat scherm is paars, dat hoort zo.</p>
      <div class="apps"><span>Liever de app?</span><a data-app="ios" href="{APPSTORE}" target="_blank" rel="noopener">iPhone</a><a data-app="android" href="{e(PLAYSTORE)}" target="_blank" rel="noopener">Android</a></div>
    </div>''', eby=True)
                  + sectie("Wat wil je doen?", f'<div class="grid3 info crewtegels">{tegels}</div><p class="planners">Maak je de planning? <a href="https://app.fleks.works/" target="_blank" rel="noopener">Log in als planner</a></p>', na=False),
                  wa='''<div class="waband ouders" id="aanmelden"><div class="w">
  <div><h2>Werk je nog niet bij ons?</h2><p>Meld je eerst aan, dat duurt een minuut. Word je aangenomen, dan krijg je van ons een uitnodiging.</p></div>
  <div class="knoppen"><a class="btn p" href="/solliciteren/#aanmelden">Meld je aan</a></div>
</div></div>'''))

    p = FLEKSPAGINA
    zoinfo("fleks/", "Fleks", "Onze planningsapp", p, ("#stappen", "Zo werkt het"),
           sectie("Alles in één app", app_blok(), eb="De app", na=False, id_="app",
                  kop_p="Geen lijstjes in een groepsapp, maar één plek waar je je diensten en uren terugvindt.")
           + sectie("Van ingepland tot uitbetaald", stapkaarten(p["stappen"], "grid4"), eb="Stap voor stap", id_="stappen",
                    kop_p="Je hebt je aangemeld voor een dienst. En dan?")
           + sectie("Zo begin je", '''<div class="grid2 metteg">
    ''' + tegel("tussenjaar") + '''
    <div class="kaart"><h3>De app installeren</h3><ol class="zonlijst cijferlijst"><li>Ben je aangenomen, dan krijg je een uitnodiging voor Fleks.</li><li>Zoek op Fleks in de <a href="https://apps.apple.com/nl/app/fleks/id1390468228" target="_blank" rel="noopener">App Store</a> of in <a href="https://play.google.com/store/apps/details?id=com.fleksworks.general&amp;hl=nl" target="_blank" rel="noopener">Google Play</a> en download de app.</li><li>Maak je account aan en controleer je gegevens.</li><li>Geef door wanneer je kunt werken.</li></ol></div>
    <div class="kaart"><h3>Handig om te doen</h3><ul class="zonlijst"><li>Zet meldingen aan, dan mis je geen nieuwe diensten.</li><li>Houd bij wanneer je kunt. Dan vragen we je niet voor dagen dat je les hebt.</li><li>Kijk de dag ervoor nog even naar de tijd en het adres.</li><li>Kun je toch niet? Meld je af, uiterlijk 48 uur voor je dienst.</li></ul></div>
  </div>''', eb="Aan de slag", id_="beginnen", vlak=True))

    p = STAFFABLEPAGINA
    zoinfo("staffable/", "Staffable", "Onze payroller", p, ("#wie-doet-wat", "Wie doet wat?"),
           sectie("Wie doet wat?", '''<div class="grid2">
    <div class="kaart"><h3>Hiervoor ben je bij TribeCrew</h3><ul class="zonlijst vinkjes"><li>Solliciteren en kennismaken</li><li>Je planning en je diensten in <a href="/fleks/">Fleks</a></li><li>Uitleg en begeleiding op de vloer</li><li>Een vraag over je uren</li><li><a href="/groeien/">Doorgroeien</a> van Crew tot Chief</li></ul></div>
    <div class="kaart"><h3>Hiervoor zorgt Staffable</h3><ul class="zonlijst vinkjes"><li>Je arbeidscontract</li><li>Je loon op je rekening</li><li>Je loonstrook en je jaaropgave</li><li>Loonheffing, premies en pensioen</li><li>Begeleiding als je langer ziek bent</li></ul></div>
  </div>''', eb="Taken", id_="wie-doet-wat", na=False,
                  kop_p="Je hebt met twee bedrijven te maken. Wij zijn er voor je werk, Staffable voor de papieren en het geld.")
           + sectie("Van kennismaking tot contract", stapkaarten(p["stappen"], "grid4"), eb="Stap voor stap", id_="stappen",
                    kop_p="Dit regel je één keer, voordat je begint.")
           + sectie("Dit heb je nodig", '''<div class="grid2 metteg">
    ''' + tegel("captain") + '''
    <div class="kaart"><h3>Leg dit klaar</h3><ul class="zonlijst vinkjes"><li>Een geldig paspoort of een geldige ID-kaart</li><li>Je burgerservicenummer (BSN)</li><li>Je bankpas, voor je rekeningnummer</li><li>Je keuze voor de loonheffingskorting</li></ul></div>
    <div class="kaart"><h3>Let hierop</h3><ul class="zonlijst"><li>Stuur je ID of BSN nooit mee als je solliciteert. We vragen er pas om als je bent aangenomen.</li><li>Lees je contract voordat je tekent.</li><li>Kom je van buiten de EU? Dan is er ook een bewijs nodig dat je in Nederland mag werken.</li><li>Wat er met je gegevens gebeurt, lees je in onze <a href="/privacy/">privacyverklaring</a>.</li></ul></div>
  </div>''', eb="Papieren", id_="nodig", vlak=True)
           + sectie("Zo lees je je loonstrook", uitleglijst(p["loonstrook"]), eb="Je loonstrook", id_="loonstrook",
                    kop_p="Op je loonstrook zie je hoe je loon is opgebouwd. Dit kom je erop tegen."))

    # loon
    cr = [H, ("Loon", "/loon/")]
    loontab = f'''<section><div class="w">
  <div class="kop"><div><span class="eb y">Loontabel</span><h2>Per uur, per leeftijd</h2></div>
    <p>Bruto bedragen vanaf 1 januari 2027, voor werk zonder vakdiploma.</p></div>
  <div class="loon">
    <div class="kaart groot"><div><span class="eb y">Bruto per uur vanaf 1 januari 2027</span>{loontabel()}</div>
      <p style="margin:0">Ben je 17? Dan kun je ook gewoon achter de bar.</p></div>
    <div class="lijst">
      <div class="kaart" id="elke-week"><span class="ic" aria-hidden="true"></span><div><h3>Elke week uitbetaald</h3><p>Je hoeft geen maand te wachten op je loon.</p></div></div>
      <div class="kaart" id="cao"><span class="ic" aria-hidden="true"></span><div><h3>Minstens het minimumloon</h3><p>Je loon hoort bij je leeftijd. Met 17 en 18 jaar krijg je meer dan het wettelijk minimumloon.</p></div></div>
      <div class="kaart" id="all-in"><span class="ic" aria-hidden="true"></span><div><h3>Vakantiegeld en vakantie-uren erbij</h3><p>Je 8% vakantiegeld en je vakantie-uren krijg je elke week meteen mee uitbetaald. Daarom staat in de tabel het all-in bedrag.</p></div></div>
    </div>
  </div>
  <p class="klein">All-in is je uurloon plus 8% vakantiegeld, en over dat bedrag 10,64% voor je vakantie-uren. Voor 2027 is er nog geen nieuwe Horeca-cao. Komt die er, dan passen we het loon aan waar dat moet.</p>
</div></section>'''
    P.append(landing("loon/", "Loon", LOONPAGINA, cr, "Loon", eby=True, voor=loontab + rekenaar()))

    # groeien
    cr = [H, ("Groeien", "/groeien/")]
    P.append(landing("groeien/", "Over ons", GROEIPAGINA, cr, "Groeien", knop=knoppen(tweede=("/horecaliefhebbers/", "Voor horecaliefhebbers")),
                     voor=sectie("De vier levels", f'<div class="pad vol">{groeipad()}</div>', eb="Groeipad", na=False)))

    # solliciteren
    cr = [H, ("Solliciteren", "/solliciteren/")]
    st = "".join(f'<div class="kaart stap" id="stap-{i + 1}"><b>0{i + 1}</b><h3>{n}</h3><p>{k}</p><p style="margin-top:12px;color:var(--mut)">{l}</p></div>' for i, (n, k, l) in enumerate(STAPPEN))
    P.append(landing("solliciteren/", "", SOLPAGINA, cr, "Zo werkt het", eby=True,
                     voor=sectie("In vier stappen", f'<div class="solrij"><div class="stappen1">{st}</div>{gesprek()}</div>', na=False)))

    # over
    cr = [H, ("Over TribeCrew", "/over-tribecrew/")]
    verhaal = '''<section id="verhaal" class="vlak"><div class="w">
  <div class="verhaal">
    <div>
      <span class="eb y">Ons verhaal</span>
      <h3>Een crew die voor elkaar gaat</h3>
      ''' + tegel("bar") + '''
    </div>
    <div>
      <p class="lead">We willen een team neerzetten dat echt klopt. Daar gaan we voor.</p>
      <p>Je kent het misschien: je komt op een klus, je kent niemand, niemand weet wat jij kunt en iedereen doet maar wat. Dan wordt het een lange avond. Voor jou, voor je collega's en ook voor de gast.</p>
      <p>Bij TribeCrew willen we dat anders doen. We werken met een vaste groep mensen die we zelf kennen. Voor elke dienst weet je met wie je staat, wat er van je verwacht wordt en bij wie je terechtkunt. Staat de bar vol, dan springt er iemand bij. Gaat er iets mis, dan lossen we het samen op. Zonder gezeur, zonder wijzen.</p>
      <p>En we willen kwaliteit leveren. Een koud biertje dat goed getapt is, een gast die zich welkom voelt, een bar die er na sluiting netjes bij staat. Dat lukt alleen als je trots bent op wat je doet en als je weet dat je team achter je staat. Dat is de crew die we bouwen.</p>
    </div>
  </div>
</div></section>'''
    over_extra = (blok("Hoi, ik ben Bradley", "Wie er achter zit", [
        "Ik werk sinds 2019 in de horeca en op evenementen. Jarenlang in Veghel, en op festivals en feesten.",
        "Met een vast team heb je aan een half woord genoeg. Je springt voor elkaar in en gaat met een goed gevoel naar huis.",
        "Dat gun ik jou ook. Daarom bouw ik met TribeCrew een vaste ploeg waar je je thuis voelt, ook als dit je allereerste baantje is. Tot snel op de vloer!"], "", links='<p class="uitspraak">Met de juiste mensen naast je is de drukste avond ook de leukste.</p>').replace('class="blok"', 'class="blok wieblok"')
        + f'<section class="vlak"><div class="w"><div class="kop"><div><span class="eb y">Mijn weg naar TribeCrew</span><h2>Begonnen op de vloer</h2></div></div>{tijdlijn()}</div></section>'
        + sectie("Waar we voor staan", '''<div class="grid3 waarden">
    <div class="kaart"><h3>Er voor elkaar staan</h3><p>Niemand staat er alleen voor. Is het druk, dan help je elkaar. Heb je een vraag of loop je vast, dan zeg je het en lossen we het samen op.</p></div>
    <div class="kaart"><h3>Kwaliteit leveren</h3><p>Op tijd, netjes in je kleding, gastvrij en scherp. Daar mogen klanten ons op aanspreken, en jij ook.</p></div>
    <div class="kaart"><h3>Eerlijk en duidelijk</h3><p>Een vast uurloon per leeftijd, elke week uitbetaald, en één aanspreekpunt via WhatsApp.</p></div>
  </div>
  <div class="afspraak">
    <div class="kaart"><span class="eb y">Wat jij van ons mag verwachten</span>
      <ul><li>Een rooster dat past bij jouw school, studie of planning</li><li>Je loon elke week op je rekening</li><li>Een ploeg die elkaar leert kennen</li><li>Uitleg en begeleiding, ook als je nog niks weet</li><li>Iemand die je appt en die gewoon terugappt</li></ul></div>
    <div class="kaart"><span class="eb y">Wat wij van jou vragen</span>
      <ul><li>Je komt je afspraken na en bent op tijd</li><li>Je hebt zin in de dienst en bent vriendelijk tegen gasten</li><li>Je helpt je collega's als het druk wordt</li><li>Je durft te vragen als je iets niet weet</li><li>Je laat je plek netjes achter</li></ul></div>
  </div>''', eb="Waarden")
        + '''<section class="na" id="we-beginnen-net"><div class="w"><div class="start">
    <div><span class="eb y">Eerlijk is eerlijk</span><h3>We zijn net begonnen</h3></div>
    <ul>
      <li><span><b>Rustig opbouwen.</b> Dat doen we vanaf januari 2027, samen met onze eerste crew.</span></li>
      <li><span><b>Je bent er vanaf het begin bij.</b> Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt.</span></li>
      <li><span><b>Wie nu instapt, groeit mee.</b> Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.</span></li>
    </ul>
  </div></div></section>'''
)
    gegevens = sectie("Bedrijfsgegevens", f'''<div class="kaart gegkaart"><dl class="gegevens">
    <div><dt>Naam</dt><dd>{e(GEG["handelsnaam"])}</dd></div><div><dt>KvK-nummer</dt><dd>{GEG["kvk"]}</dd></div>
    <div><dt>Adres</dt><dd>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}</dd></div>
    <div><dt>WhatsApp</dt><dd><a href="{e(wa())}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></dd></div><div><dt>E-mail</dt><dd><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></dd></div>
  </dl></div>''', eb="Contact")
    P.append(landing("over-tribecrew/", "Over ons", OVERPAGINA, cr, "Over ons", eby=True, voor=verhaal,
                     knop='<div class="knoppen"><a class="btn p" href="#aanmelden">Meld je aan</a><a class="btn ol" href="/team/">Ontmoet het team</a></div>', ld_extra=[dict(ORG)],
                     onder=cijfers([("2019", "Sinds dan staat Bradley op de vloer", ""), ("4 plekken", "Veghel, Gemert, Tilburg en Zoelen", ""),
                                    ("Oss", "Onze thuisbasis", ""), ("Elke week", "Je loon op je rekening", "")]),
                     extra=over_extra, na_vraag=gegevens))

    # het team
    cr = [H, ("Het team", "/team/")]
    P.append(landing("team/", "Over ons", TEAMPAGINA, cr, "Het team", eby=True, beeld=teambeeld(),
                     voor=sectie("Dit zijn we", team_blok(), eb="Maak kennis", id_="team", na=False,
                                 kop_p="Nu nog met een paar, en jij kunt erbij."),
                     knop='<div class="knoppen"><a class="btn p" href="#aanmelden">Meld je aan</a><a class="btn ol" href="#team">Bekijk de crew</a></div>'))

    # waar we werken
    cr = [H, ("Waar we werken", "/werkgebied/")]
    P.append(landing("werkgebied/", "", {**WERKGEBIED, "info": None}, cr, "Waar we werken", eby=True,
                     voor=sectie(e(WERKGEBIED["info_h2"]), kaart_plekken() + '<div class="grid4 plekgrid">' + "".join(f'<div class="kaart"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in WERKGEBIED["info"]) + "</div>", na=False)))

    # voor klanten die mensen zoeken; hier staat bewust geen aanmeldformulier voor crew
    k, cr = KLANTEN, [H, ("Crew nodig?", "/personeel-nodig/")]
    vraag = "Hoi Bradley, ik zoek mensen voor mijn evenement of zaak.\n\nDatum: \nPlaats: \nTijden: \nHoeveel mensen en waarvoor: \nMijn naam en bedrijf: "
    kwa = e(f'https://wa.me/{GEG["wa"]}?text={quote(vraag)}')
    kmail = e(f'mailto:{GEG["email"]}?subject={quote("Personeel nodig")}&body={quote(vraag.replace(chr(10), chr(13) + chr(10)))}')
    ic = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    lijst = lambda l: '<ul class="zonlijst">' + "".join(f"<li>{e(x)}</li>" for x in l) + "</ul>"
    soorten = "".join(f'''<article class="soort klik f-{n}"><figure>{foto(n)}</figure><div><h3><a href="#aanvraag" data-soort="{w}">{e(t)}</a></h3><p>{e(x)}</p><ul aria-label="Denk aan">{"".join(f"<li>{e(d)}</li>" for d in l)}</ul></div></article>''' for n, t, x, l, w in k["soorten"])
    functies = "".join(f'''<article class="kaart f-{n}">{foto(n)}<h3>{e(t)}</h3><p>{e(x)}</p>{lijst(l)}<a class="erbij" href="#aanvraag" data-erbij="{e(r)}">Zet in mijn aanvraag</a></article>''' for n, t, x, l, r in k["functies"])
    br = k["bradley"]
    lfoto = lambda n: img("kevin.webp", "Kevin van Krugten, Chief bij TribeCrew, in het zwart achter de bar") if n == "chief" else foto(n)
    leiding = "".join(f'''<article class="l-{n}"><figure>{lfoto(n)}</figure><div><small>{e(w)}</small><h3>{e(t)}</h3><p>{e(x)}</p>{lijst(l)}
      <div class="onder"><a class="erbij" href="#aanvraag" data-erbij="{e(r)}">Zet in mijn aanvraag</a></div></div></article>''' for n, t, w, x, l, r in k["leiding"])
    stappen = "".join(f"<li><h3>{e(t)}</h3><p>{e(x)}</p></li>" for t, x in k["stappen"])
    fotokop = f'''<div class="phero klantkop"><figure class="groot">{img(k["img"], k["alt"], lazy=False)}</figure><div class="w">
  {kruimel(cr)}
  <div class="tekst"><span class="eb y">Crew nodig?</span><h1>{e(k["h1"])}</h1><p class="lead">{e(k["lead"])}</p>
    <div class="knoppen"><a class="btn p" href="#kosten">Vertel wat je zoekt</a><a class="btn ol" href="tel:{GEG["tel"]}">Bel {GEG["whatsapp"]}</a></div></div>
  <dl class="kort">{"".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in k["kort"])}</dl>
</div></div>'''
    P.append(dict(pad="personeel-nodig/", key="klant", nav="Crew nodig?", title=k["title"], desc=k["desc"], preload=f'/img/{k["img"]}', og=("/img/og-klant.jpg", "TribeCrew: horecapersoneel dat er zin in heeft. Binnen 24 uur antwoord, de prijs hoor je vooraf."),
                  ld=[{"@context": "https://schema.org", "@type": "Service", "name": "Horecapersoneel voor evenementen en horeca", "serviceType": "Horecapersoneel",
                       "description": k["desc"], "url": SITE + "/personeel-nodig/", "areaServed": ORG["areaServed"], "provider": {"@id": ORG_ID, "@type": "EmploymentAgency", "name": "TribeCrew"}},
                      kruimel_ld(cr), faq_ld(k["faq"])],
                  body=fotokop
                  + sectie("Waar kunnen we je mee helpen?", f'<div class="soorten">{soorten}</div>', na=False, kop_p="Tik aan wat bij jou past. Dan staat het alvast in je aanvraag.")
                  + sectie("Wie heb je nodig?", f'''<div class="rel vier wiekaart">{functies}</div>
  <h3 class="ookkop">Deze mensen kun je er ook bij vragen</h3><dl class="ook">{"".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in k["meer"])}</dl>''', vlak=True)
                  + sectie(k["leiding_h2"], f'<div class="leiding">{leiding}</div>', id_="leiding", na=False, kop_p=k["leiding_p"])
                  + f'''<section id="bradley"><div class="w"><div class="metbradley">
  <figure>{img("bradley.webp", OVERPAGINA["alt"])}<figcaption><b>Bradley Shoolbred</b>Oprichter van TribeCrew</figcaption></figure>
  <div><h2>{e(br["h2"])}</h2>{"".join(f"<p>{e(x)}</p>" for x in br["p"])}
    <div class="knoppen"><a class="btn p" href="tel:{GEG["tel"]}">Bel Bradley</a><a class="btn ol" href="{kwa}" target="_blank" rel="noopener">App Bradley</a></div>
    <p class="teamlink"><a href="/team/">Bekijk het hele team</a></p></div>
</div></div></section>'''
                  + sectie("Van eerste appje tot de eerste gast", f'''<ol class="toog vanaf">{stappen}</ol>
  <div class="wijjij"><div class="wij"><h3>Dit regelen wij</h3>{lijst(k["wij"])}</div><div class="jij"><h3>Dit horen we graag van jou</h3>{lijst(k["jij"])}</div>{tegel("pauze")}</div>''', na=False)
                  + f'''<section id="zeker"><div class="w"><h2 class="grootkop">{k["zeker_h2"]}</h2><p class="lead">{e(k["zeker_p"])}</p>
  <div class="zeker">{"".join(f'<div><h3>{e(t)}</h3><p>{e(x)}</p><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(z)}</dd></div>" for a, z in l)}</dl></div>' for t, x, l in k["zeker"])}</div>
  <div class="gedaanrij">{kaart_plekken(True)}<div class="gedaan"><h3>{e(k["gedaan_h3"])}</h3><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in k["gedaan"])}</dl></div></div></div></section>'''
                  + sectie("En als het anders loopt?", '<ul class="twijfels">' + "".join(f"<li><q>{e(a)}</q><p>{e(x)}</p></li>" for a, x in k["alsdan"]) + "</ul>", na=False)
                  + sectie("Wat kost het?", f'''<p class="lead prijslead">Elke avond is anders, dus je krijgt een voorstel dat bij jouw dienst past. Je ziet de prijs voordat je ja zegt. Wil je alvast een idee? Hier kun je ongeveer op rekenen.</p>
  <dl class="richtprijs">{"".join(f'<div class="r-{w}"><dt>{e(n)}<small>{e(x)}</small></dt><dd>€{a} tot €{b}<small>ongeveer, per persoon per uur</small></dd></div>' for w, (n, a, b, x) in k["richtprijs"].items())}</dl>
  {kostenhulp()}
  <div class="prijs"><div><h3>Hier hoef je niet over na te denken</h3>
  <dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in k["zonder"])}</dl></div>
  <div class="afzeg"><h3>Toch afzeggen?</h3><ol>{"".join(f"<li><small>{e(a)}</small><b>{e(c)}</b><p>{e(x)}</p></li>" for a, c, x in k["afzeggen"])}</ol></div></div>''', vlak=True)
                  + f'''<section id="wtta"><div class="w"><h2 class="grootkop">{k["wtta_h2"]}</h2><p class="lead">{e(k["wtta_p"])}</p>
  <ol class="wtta">{"".join(f"<li><small>{e(a)}</small><h3>{e(b)}</h3><p>{e(c)}</p><p class=\"wij\">{e(d)}</p></li>" for a, b, c, d in k["wtta"])}</ol>
  <p class="bronregel">Dit is een korte uitleg van 2 januari 2027. Alles staat op <a href="https://www.toelatinguitleenmarkt.nl/inleners" target="_blank" rel="noopener">toelatinguitleenmarkt.nl</a>, de site van de overheid. Of lees <a href="/crew-stories/wtta-personeel-inhuren/">ons artikel over de Wtta</a>.</p></div></section>'''
                  + f'''<section id="aanvraag"><div class="w">
  <div class="kop"><div><span class="eb y">Aanvraag</span><h2>Stel je aanvraag samen</h2></div>
    <p class="lead">Vul in wat je al weet. Je appje schrijft zichzelf en jij verstuurt het in WhatsApp.</p></div>
  {aanvraagform(kwa, kmail)}
</div></section>'''
                  + faq(k["faq"]),
                  wa=f'''<div class="waband kies" id="contact"><div class="w">
  <div><span class="eb y">Contact</span><h2>Liever even overleggen? <em>Bel of app gerust</em></h2>
    <ul class="lijntjes"><li>{ic}<path d="M6 3h3.5l1.7 4.6-2.2 1.6a12 12 0 0 0 5.8 5.8l1.6-2.2L21 14.5V18a3 3 0 0 1-3.2 3A16 16 0 0 1 3 6.2 3 3 0 0 1 6 3Z"/></svg><div><small>Bellen</small><a href="tel:{GEG["tel"]}">{GEG["whatsapp"]}</a></div></li>
    <li>{WA_SVG.format(s=24)}<div><small>WhatsApp</small><a href="{kwa}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></div></li>
    <li>{ic}<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 6 8-6"/></svg><div><small>Mail</small><a href="{kmail}">{GEG["email"]}</a></div></li></ul></div>
  <figure class="slotfoto">{foto("duo")}</figure>
</div></div>'''))

    # contact: twee ingangen, de kaart en een kort bericht aan Bradley
    k, cr = CONTACT, [H, ("Contact", "/contact/")]
    hoi = e(f'https://wa.me/{GEG["wa"]}?text={quote("Hoi Bradley, ik heb een vraag.")}')
    deuren = "".join(f'''<a class="deur d-{n}" href="{u}"><small>{e(t)}</small><span><b>{h}</b><em>{e(x)}</em><i aria-hidden="true">→</i></span></a>''' for n, t, h, x, u in k["deuren"])
    plek = "".join(f"<div><dt>{e(t)}</dt><dd>{e(x)}</dd></div>" for t, x in WERKGEBIED["info"])
    over = "".join(f'<label><input type="radio" name="over" value="{w}" data-zin="{e(z)}"{" checked" if w == "crew" else ""}><span>{e(t)}</span></label>' for w, t, z, _ in k["over"])
    daarna = "".join(f'<div class="daarna" data-voor="{w}"><h3>{e(t)}</h3><ol>{"".join(f"<li><b>{e(a)}</b><p>{e(x)}</p></li>" for a, x in st)}</ol></div>' for w, t, _, st in k["over"])
    twijfel = "".join(f'''<article class="t-{w}"><figure>{foto(f)}</figure><div><h3>{e(t)}</h3><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in q)}</dl><a class="btn" href="{u}">{e(b)}</a></div></article>''' for w, t, f, b, u, q in k["twijfel"])
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u, _ in SOCIALS)
    P.append(dict(pad="contact/", key="contact", nav="Contact", title=k["title"], desc=k["desc"], preload="/img/bradley.webp",
                  ld=[{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact", "url": SITE + "/contact/", "about": {"@id": ORG_ID}}, kruimel_ld(cr), faq_ld(k["faq"])],
                  body=f'''<div class="phero contactkop"><div class="w">
  {kruimel(cr)}
  <div class="tweeluik"><div><span class="eb y">Contact</span><h1>Zin in <em>koffie?</em></h1><p class="lead">{e(k["lead"])}</p>
    <div class="metring"><div class="embleem foto" aria-hidden="true"><svg class="ring" viewBox="0 0 400 400"><defs><path id="rond" d="M200 200m-164 0a164 164 0 1 1 328 0a164 164 0 1 1 -328 0"/></defs><text><textPath href="#rond" textLength="1015">Bel gerust • App gerust • Mail gerust • </textPath></text></svg><i>{img("bradley.webp", "", lazy=False)}</i></div>
      <ul class="lijntjes"><li>{ic}<path d="M6 3h3.5l1.7 4.6-2.2 1.6a12 12 0 0 0 5.8 5.8l1.6-2.2L21 14.5V18a3 3 0 0 1-3.2 3A16 16 0 0 1 3 6.2 3 3 0 0 1 6 3Z"/></svg><div><small>Bel Bradley</small><a href="tel:{GEG["tel"]}">{GEG["whatsapp"]}</a></div></li>
      <li>{WA_SVG.format(s=24)}<div><small>App Bradley</small><a href="{hoi}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></div></li>
      <li>{ic}<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 6 8-6"/></svg><div><small>Mail</small><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></div></li></ul></div></div>
  <div class="deuren">{deuren}</div></div>
</div></div>
<section id="bericht" class="berichtvlak"><div class="w"><div class="tweeluik"><div><h2>{k["bericht_h2"]}</h2><p class="lead">{e(k["bericht_p"])}</p>{daarna}</div>
  <form class="berichtform" data-wa="{GEG["wa"]}" data-mail="{GEG["email"]}" method="dialog" novalidate><p class="tab"><span>Bericht</span><b>Aan: Bradley</b></p><div class="vak">
    <div class="invul" hidden><fieldset><legend>Waar gaat het over?</legend><div class="chips">{over}</div></fieldset>
      <div class="snel"><label>Wanneer<input type="text" name="wanneer" maxlength="60" autocomplete="off" placeholder="12 juni"></label><label>Waar<input type="text" name="waar" maxlength="60" autocomplete="off" placeholder="Veghel"></label><label>Gasten<input type="text" name="gasten" maxlength="20" inputmode="numeric" autocomplete="off" placeholder="80"></label></div>
      <label>Je naam<input type="text" name="naam" autocomplete="name" maxlength="60"></label>
      <label>Je bericht<textarea name="bericht" rows="3" maxlength="800" placeholder="Vertel kort wat je zoekt of wilt weten"></textarea></label></div>
    <p class="fout" role="alert"></p>
    <a class="wabtn wa ph-no-capture" href="{hoi}" target="_blank" rel="noopener">{WA_SVG.format(s=30)}<span>Open je bericht in WhatsApp</span></a>
    <p class="meldnoot">Je verstuurt het zelf in WhatsApp. Deze site bewaart niks. Liever mailen? <a class="meldmail ph-no-capture" href="mailto:{GEG["email"]}">Stuur een mail</a>. Lees ook hoe we met <a href="/privacy/">je gegevens</a> omgaan.</p></div></form>
</div></div></section>
<section id="twijfel"><div class="w"><h2 class="grootkop">{k["twijfel_h2"]}</h2><div class="overstreep">{twijfel}</div></div></section>
<section id="actief"><div class="w"><div class="actief"><div><h2>{k["plek_h2"]}</h2><p class="lead">{e(k["plek_p"])}</p><dl>{plek}</dl><p>{e(k["elders"])}</p></div>{kaart_plekken(los=True)}</div>
  <dl class="adresblok breed"><div><dt>Adres</dt><dd>{GEG["straat"]}<br>{GEG["postcode"]} {GEG["plaats"]}</dd></div><div><dt>KvK</dt><dd>{GEG["kvk"]}</dd></div><div><dt>Volg ons</dt><dd class="volg">{soc}</dd></div></dl></div></section>'''
                  + faq(k["faq"]), wa=""))

    # crew stories: opgezet als een tijdschrift, met de mensen eerst en daarna de tips
    B = ("Crew stories", "/crew-stories/")
    P.append(dict(pad="crew-stories/", nav="Crew stories", title=BLOGPAGINA["title"], desc=BLOGPAGINA["desc"], preload=f'/img/{VERHALEN[0]["img"]}',
                  ld=[kruimel_ld([H, B])],
                  body=f'''<div class="phero blad"><div class="w">
  {kruimel([H, B])}
  <h1>{BLOGPAGINA["h1"]}</h1>
  <div class="bladbalk"><p>{e(BLOGPAGINA["lead"])}</p><nav aria-label="Op deze pagina"><a href="#nieuws">Nieuws</a><a href="#mensen">Onze mensen</a><a href="#tips">Tips</a><a href="#vertel">Vertel jouw verhaal</a></nav></div>
  {uitgelicht()}
</div></div>'''
                  + sectie("Nieuws uit <em>de horeca</em>", nieuwskaarten(), id_="nieuws", na=False)
                  + sectie("Echte mensen <em>onze mensen</em>", mensen_blok(), id_="mensen", na=False)
                  + sectie("Tips voor <em>op de vloer</em>", blogkaarten(), id_="tips")
                  + f'''<section id="vertel" class="vertelband"><div class="w"><span class="eb">Werk je bij ons?</span><h2>Vertel <em>jouw verhaal</em></h2>
    <p>Tik op de knop en er staan vijf vragen klaar in WhatsApp. Je leest je verhaal zelf na voordat het online komt.</p>
    <a class="btn" href="{vertel_link()}" target="_blank" rel="noopener">Begin in WhatsApp</a></div></section>'''))
    for a in NIEUWS + ARTIKELEN:
        cr = [H, B, (a["h1"], f'/crew-stories/{a["slug"]}/')]
        P.append(dict(pad=f'crew-stories/{a["slug"]}/', nav="Crew stories", title=a["title"], desc=a["desc"], preload=f'/img/{a["foto"]}.webp',
                      ld=[blog_ld(a, a["foto"] + ".webp"), kruimel_ld(cr)],
                      body=phero(cr, a["eb"], e(a["h1"]), e(a["lead"]), foto=(a["foto"] + ".webp", FOTO_ALT[a["foto"]]), eby=True)
                      + artikel(a) + sectie("Lees ook", blogkaarten(a["slug"]))
                      + ('''<section class="vertelband"><div class="w"><span class="eb">Crew nodig?</span><h2>Zoek je mensen <em>voor je zaak of feest?</em></h2>
    <p>Vertel wat je zoekt. Binnen 24 uur hoor je of het kan, en je ziet de prijs voordat je ja zegt.</p>
    <a class="btn" href="/personeel-nodig/">Bekijk hoe het werkt</a></div></section>''' if a.get("voor") == "klant" else ""),
                      **({"wa": ""} if a.get("voor") == "klant" else {})))
    for a in VERHALEN:
        cr = [H, B, (a["h1"], f'/crew-stories/{a["slug"]}/')]
        P.append(dict(pad=f'crew-stories/{a["slug"]}/', nav="Crew stories", title=a["title"], desc=a["desc"], preload=f'/img/{a["img"]}',
                      ld=[blog_ld(a, a["img"]), kruimel_ld(cr)],
                      body=phero(cr, f'Verhaal van {a["naam"]}', e(a["h1"]), e(a["lead"]), foto=(a["img"], a["alt"]), eby=True)
                      + artikel(a) + sectie("Tips voor op de vloer", blogkaarten())))

    # cookies
    cr = [H, ("Cookies", "/cookies/")]
    P.append(dict(pad="cookies/", nav="", title="Cookies en je keuze aanpassen | TribeCrew" if POSTHOG else "Cookies op de site van TribeCrew",
                  desc="Welke gegevens de website van TribeCrew op je telefoon of computer bewaart, waarvoor dat is en " + ("hoe je je cookiekeuze op elk moment aanpast." if POSTHOG else "hoe je het zelf weer wist."),
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Cookies", "Cookies en jouw keuze" if POSTHOG else "Cookies op deze site", ("We houden het simpel: we meten alleen als jij dat goed vindt, en we verkopen niks. " if POSTHOG else "We houden het simpel: we volgen je niet en verkopen niks. ") + ("Hier lees je wat de site bewaart en pas je je keuze aan." if POSTHOG else "Hier lees je wat de site bewaart."), eby=True)
                  + '''<section><div class="w cookiepagina">
''' + COOKIEKAART + '''  <h2>Wat de site bewaart</h2>
  <dl class="uitleg">
    <div><dt>Licht of donker</dt><dd>Als je de weergave verandert, onthoudt je browser dat (<code>tc-thema</code>). Dit is nodig om de site te laten werken zoals jij wilt. Het blijft op je eigen toestel, tot je het wist.</dd></div>
''' + COOKIEREGEL + '''''' + STATISTIEK + '''
    <div><dt>Reclame</dt><dd>We gebruiken geen reclamecookies en geen volgknoppen van sociale media.</dd></div>
  </dl>
  <h2>Links naar andere sites</h2>
  <p>Tik je op een WhatsApp-knop, dan ga je naar WhatsApp. Daar gelden hun eigen regels. Pas als je daar op versturen drukt, krijgen wij je bericht.</p>
  <h2>Zelf wissen</h2>
  <p>In de instellingen van je browser kun je alles wissen wat een site heeft bewaard. De site werkt daarna gewoon. Wat we met je gegevens doen als je solliciteert, lees je bij <a href="/privacy/">privacy</a>.</p>
</div></section>'''))

    # privacy
    cr = [H, ("Privacy", "/privacy/")]
    pc = f'WhatsApp <a class="tel" href="{e(wa())}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a> of <a href="mailto:{GEG["email"]}">{GEG["email"]}</a>'
    P.append(dict(pad="privacy/", nav="", title="Privacy voor sollicitanten en klanten | TribeCrew",
                  desc="Wat TribeCrew doet met je gegevens als je solliciteert of mensen aanvraagt: welke gegevens, waarvoor, hoe lang we ze bewaren en wat je rechten zijn.",
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Privacy", "Zo gaan we om met je gegevens", "Als je op een vacature reageert of mensen bij ons aanvraagt, krijgen we gegevens van je. Hier lees je wat we daarmee doen. Kort en zonder kleine lettertjes.", eby=True)
                  + f'''<section><div class="w" id="privacy">
  <p style="color:var(--mut)">Versie januari 2027</p>
  <h2>Wie zijn wij</h2>
  <p>{e(GEG["handelsnaam"])}<br>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}<br>KvK-nummer: {GEG["kvk"]}<br>Vragen over je gegevens: {pc}</p>
  <p>Hieronder lees je eerst hoe het werkt als je solliciteert. Vraag je mensen aan voor je evenement of zaak? Ga dan naar <a href="#klanten">het stuk voor klanten</a>.</p>
  <h2>Welke gegevens</h2>
  <p>Alleen wat we nodig hebben om te kijken of je bij ons past: je naam, telefoonnummer en e-mailadres, je woonplaats, je leeftijd, wanneer je kunt werken, je ervaring, je cv als je die meestuurt, en wat je ons zelf vertelt in berichten of in het gesprek. Om een kopie van je ID of je BSN vragen we pas als je echt aan de slag gaat, niet tijdens het solliciteren.</p>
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
  <p>Ga je bij ons aan de slag, dan werken we met twee bedrijven. <strong>Fleks</strong> is onze planningsapp: daarin staan je naam, contactgegevens, beschikbaarheid, diensten en uren. <strong>Staffable</strong> is onze payroller en op papier je werkgever: zij krijgen de gegevens die nodig zijn voor je contract en je loon. Hoe Staffable met je gegevens omgaat, staat in <a href="https://www.staffable.eu/privacyvoorwaarden/" target="_blank" rel="noopener">hun privacyvoorwaarden</a>.</p>
  <h2 id="klanten">Vraag je mensen bij ons aan?</h2>
  <p>Dan krijgen we je naam, je telefoonnummer of e-mailadres, je bedrijf als je dat invult, en wat je over je evenement vertelt: de datum, de plaats, de tijden en wie je nodig hebt. Die gegevens komen pas bij ons binnen als je het appje of de mail zelf verstuurt. Dat geldt ook voor wat je in de rekenhulp typt: dat blijft op je eigen scherm.</p>
  <p>We gebruiken ze om je te antwoorden, een voorstel te maken en de diensten te regelen. Niet voor reclame, en we verkopen ze aan niemand. Alleen de mensen van TribeCrew die je aanvraag regelen kunnen erbij. De crew die bij jou werkt, krijgt te zien wat nodig is voor de dienst, zoals de plek en bij wie ze zich melden.</p>
  <p>We bewaren je aanvraag niet langer dan nodig is. Werken we voor je, dan moeten we de facturen van de Belastingdienst zeven jaar bewaren.</p>
  <h2>Jouw rechten</h2>
  <p>Je mag altijd vragen welke gegevens we van je hebben, ze laten aanpassen of ze laten verwijderen. Solliciteer je, dan kun je ook je toestemming voor de talentpool intrekken. Stuur een berichtje naar {pc}. Je krijgt binnen een maand antwoord, en meestal veel sneller.</p>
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
    items = [("Barkeepers gezocht", "", "/vacatures/bar/"), ("Vanaf 17 jaar", "g", "/loon/"),
             ("Bediening gezocht", "", "/vacatures/bediening/"), ("Maak kennis met het team", "p", "/team/"),
             ("Partycatering gezocht", "", "/vacatures/partycatering/"), (PLEK, "g", "/werkgebied/"),
             ("Keukenhulp gezocht", "", "/vacatures/keukenhulp/"), ("Geen ervaring? Kom toch", "p", "/bijbaan/")]

    def ul(verborgen):
        ti = ' tabindex="-1"' if verborgen else ""
        return "".join(f'<li{f" class=\"{c}\"" if c else ""}><a href="{h}"{ti}>{e(t)}</a></li>' for t, c, h in items)
    return f'<div class="rij" id="rij"><ul>{ul(False)}</ul><ul aria-hidden="true">{ul(True)}</ul></div>'


def home_kop():
    p = dict(pad="", title="TribeCrew: bijbaan in de horeca en op evenementen",
             og_title="Kom bij de crew | TribeCrew",
             desc="Kom bij de crew in Veghel, Gemert, Tilburg of Zoelen. Werk in de bediening, achter de bar, in de catering of keuken. Geen ervaring nodig.",
             preload="/img/home.webp",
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
    doc = re.sub(r'(<meta charset="utf-8">\n)(?:<meta http-equiv="Content-Security-Policy"[^>]*>\n<meta name="referrer"[^>]*>\n)?', lambda m: m.group(1) + VEILIG + "\n", doc, count=1)
    doc = vervang(doc, "stickers", stickers())
    doc = vervang(doc, "band", band_html())
    doc = vervang(doc, "meld", meldblok())
    doc = vervang(doc, "vacatures", f'<div class="vacs" id="lijst">{"".join(vac_kaart(v) for v in VAC)}</div>')
    doc = vervang(doc, "wa", waband(bouw=True))
    doc = vervang(doc, "voet", footer())
    v = css_versie()
    doc = re.sub(r'(?<=")(/css/pagina\.css|/js/site\.js|/anim\.css|/anim\.js|/licht\.css|/thema\.js)(?:\?v=\w+)?(?=\")', lambda m: f"{m.group(1)}?v={v}", doc)
    schrijf(f, doc)
    # basis.css = de stijl van de homepage, met paden vanaf de root
    stijl = max(re.findall(r"<style>\n?(.*?)</style>", doc, re.S), key=len)  # niet het kleine noscript-blokje
    if len(stijl) < 8000:
        raise SystemExit("basis.css wordt te klein: klopt de <style> in index.html nog?")
    schrijf(ROOT / "css" / "basis.css", "/* Gemaakt door tools/bouw.py uit de <style> van index.html. Niet met de hand aanpassen. */\n" + stijl.replace("url(img/", "url(/img/"))


GEWIJZIGD = []


def omleiding(naar):
    """Oud adres: stuurt door naar de nieuwe pagina, staat niet in de sitemap."""
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
{VEILIG}
<title>Deze pagina is verhuisd | TribeCrew</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITE}{naar}">
<meta http-equiv="refresh" content="0; url={naar}">
</head>
<body><p>Deze pagina is verhuisd naar <a href="{naar}">{SITE}{naar}</a>.</p></body>
</html>
'''


def foto_versies(doc):
    """Zet een code achter elke foto die verandert zodra de foto verandert, zodat browsers nooit een oude laten zien.
    home.webp blijft zonder code: die staat ook in de css en moet hetzelfde adres houden."""
    def v(m):
        f = ROOT / "img" / m.group(2)
        return f'{m.group(1)}/img/{m.group(2)}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}"' if f.exists() else m.group(0)
    # ook de adressen in srcset
    doc = re.sub(r'()/img/([\w-]+\.webp)(?:\?v=\w+)?(?= \d+w)', lambda m: v(m)[:-1], doc)
    return re.sub(r'((?:src|href)=")/img/((?!home\.webp)[\w-]+\.webp)(?:\?v=\w+)?"', v, doc)


def schrijf(pad, inhoud):
    if pad.suffix == ".html":
        inhoud = foto_versies(inhoud)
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
        doc = pagina(p, v)
        if 'id="aanmelden"' not in doc:  # geen formulier op deze pagina: de knop gaat naar dat op de homepage
            doc = doc.replace('href="#aanmelden"', 'href="/#aanmelden"')
        schrijf(doel, doc)
        if not p.get("noindex"):
            urls.append((SITE + "/" + p["pad"], doel.relative_to(ROOT).as_posix()))
    for oud, nieuw in OMLEIDINGEN.items():
        schrijf(ROOT / oud / "index.html", omleiding(nieuw))
    sitemap(urls)
    schrijf(ROOT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n")
    schrijf(ROOT / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    schrijf(ROOT / ".nojekyll", "")
    print(f"{len(urls)} pagina's in de sitemap. Gewijzigd: {', '.join(GEWIJZIGD) or 'niets'}")


if __name__ == "__main__":
    main()
