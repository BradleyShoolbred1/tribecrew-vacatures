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
from inhoud import (AFSPRAKEN, POSTHOG, ZOEKPAGINAS, DOELGROEPEN, FLEKSPAGINA, GEG, GROEIPAGINA, LEVELS, LOON, LOON_MAX, LOON_MIN, LOONPAGINA, OMLEIDINGEN, STAFFABLEPAGINA,  # noqa: E402
                    OVERPAGINA, REGIOS, ROLZIN, SOLPAGINA, STAPPEN, TEAM, TEAMPAGINA, VAC, VACATURES, WERKGEBIED)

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
    "bar": "Barkeeper geeft lachend een biertje aan op een festival", "bediening": "Medewerker bediening met een dienblad wijn",
    "captain": "Crewlid met portofoon legt iets uit aan een collega", "core-crew": "Lachend crewlid achter de bar op een festival",
    "crew": "Medewerker met een dienblad vol glazen", "home": "Collega wijst iets aan achter de bar terwijl een ander meekijkt",
    "keuken": "Twee keukenhulpen beleggen broodjes", "level-crew": "Jong crewlid achter de tap op een festival",
    "regiomanager": "Leidinggevende met klembord op een festivalterrein", "runner": "Twee crewleden met bekers en een krat drinken",
    "team": "Lachende crewleden in TribeCrew-shirts", "terras": "Medewerker met een dienblad vol drankjes op een festivalterras",
    "tussenjaar": "Medewerker zet een drankje neer bij gasten op een terras",
}
KAARTFOTO = {
    "/vacatures/bediening/": "bediening", "/vacatures/bar/": "bar", "/vacatures/partycatering/": "runner", "/vacatures/keukenhulp/": "keuken",
    "/bijbaan/": "terras", "/tussenjaar/": "tussenjaar", "/horecaliefhebbers/": "regiomanager",
    "/werken-op-festivals/": "team", "/bijbaan-17-jaar/": "level-crew", "/vakantiewerk/": "home", "/horeca-zonder-ervaring/": "core-crew",
    "/werkgebied/den-bosch/": "terras", "/werkgebied/eindhoven/": "team", "/werkgebied/tilburg/": "tussenjaar", "/werkgebied/breda/": "crew",
    "/werkgebied/oss-uden-veghel/": "level-crew",
}
# grote foto naast "Zo zit het"; steeds een andere dan bovenaan en in de kaarten eronder
INFOFOTO = {
    "vacatures/": "captain", "vacatures/bediening/": "terras", "vacatures/bar/": "level-crew", "vacatures/partycatering/": "core-crew",
    "vacatures/keukenhulp/": "core-crew", "bijbaan/": "captain", "tussenjaar/": "terras", "horecaliefhebbers/": "captain",
    "werken-op-festivals/": "captain", "bijbaan-17-jaar/": "terras", "vakantiewerk/": "tussenjaar", "horeca-zonder-ervaring/": "captain",
    "loon/": "terras", "groeien/": "tussenjaar", "solliciteren/": "core-crew", "over-tribecrew/": "level-crew", "team/": "home", "werkgebied/": "captain",
    "werkgebied/den-bosch/": "core-crew", "werkgebied/eindhoven/": "captain", "werkgebied/tilburg/": "core-crew", "werkgebied/breda/": "captain",
    "werkgebied/oss-uden-veghel/": "core-crew",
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
    "description": "Nieuwe crew voor festivals, evenementen en horeca in Brabant, met de thuisbasis in Oss. Net begonnen en op zoek naar scholieren, mensen met een tussenjaar en horecaliefhebbers uit heel Brabant.",
    "email": GEG["email"],
    "telephone": GEG["tel"],
    "address": {"@type": "PostalAddress", "streetAddress": GEG["straat"], "postalCode": GEG["postcode"],
                "addressLocality": GEG["plaats"], "addressRegion": GEG["provincie"], "addressCountry": "NL"},
    "areaServed": {"@type": "State", "name": GEG["provincie"]},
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
        {"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": tekst(a)}} for v, a in items]}


# ------------------------------------------------------------------ bouwstenen
NAV = [("Home", "/", "#top"), ("Vacatures", "/vacatures/", "#vacatures"), ("Loon", "/loon/", "#loon"),
       ("Voor wie", "/#voor-wie", "#voor-wie"), ("Over ons", "", ""),
       ("Contact", "#contact", "#contact")]


# uitklapmenu; op de homepage staat dezelfde regel in index.html
SUBMENU = '''<div class="sub"><a href="/over-tribecrew/"{aan}>Over ons</a><button class="subknop" type="button" aria-expanded="false" aria-controls="submenu" aria-label="Meer over ons"></button><div class="submenu" id="submenu"><a href="/over-tribecrew/#verhaal">Ons verhaal</a><a href="/team/">Het team</a><a href="/groeien/">Doorgroeien</a><a href="/vacatures/">Vacatures bij TribeCrew</a></div></div>'''


def header(aan):
    links = "".join(SUBMENU.replace("{aan}", ' class="on"' if aan == n else "") if n == "Over ons"
                    else f'<a href="{p}"{" class=\"on\"" if n == aan else ""}>{n}</a>' for n, p, _ in NAV)
    return f'''<header><nav class="nav" aria-label="Hoofdmenu">
  <a class="brand" href="/" aria-label="TribeCrew, naar de homepage"><img src="/img/logo-donker.svg" alt="TribeCrew" width="46" height="51"><small>event and hospitality crew</small></a>
  <div class="links" id="menu">{links}</div>
  <div class="rechts"><a class="btn y cta" href="#aanmelden">Meld je aan</a><button class="menuknop" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div>
</nav></header>'''


def handig(behalve=None):
    """Kaarten naar de pagina's met veelgezochte vragen."""
    return sectie("Handig om te weten", rel([("", z["kaarttitel"], e(z["kaarttekst"]), f'/{z["slug"]}/', "Lees meer")
                                              for z in ZOEKPAGINAS if z["slug"] != behalve], vier=behalve is None), eb="Goed voorbereid")


# eigen pagina's van TribeCrew; staan onderin de site en in de gegevens voor Google (sameAs)
SOCIALS = [
    ("Instagram", "https://www.instagram.com/tribecrewhq/", '<path fill-rule="evenodd" d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9a5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 7.5 2Zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4h-9ZM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10Zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm5.3-3.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4Z"/>'),
    ("LinkedIn", "https://www.linkedin.com/company/tribecrewhq/", '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4V21H3V9.75Zm6.5 0h3.8v1.55h.06c.53-1 1.83-1.95 3.76-1.95 4 0 4.75 2.55 4.75 5.9V21h-4v-5.1c0-1.23-.03-2.8-1.75-2.8-1.76 0-2.02 1.33-2.02 2.7V21h-4V9.75h-.6Z"/>'),
    ("TikTok", "https://www.tiktok.com/@tribecrewhq", '<path d="M16.6 2h-3.5v13.4a2.7 2.7 0 1 1-2.7-2.7c.27 0 .54.04.8.12V9.25a6.3 6.3 0 1 0 5.4 6.2V8.7a8 8 0 0 0 4.4 1.35V6.55a4.5 4.5 0 0 1-4.4-4.55Z"/>'),
    ("Facebook", "https://www.facebook.com/tribecrewhq", '<path d="M13.6 22v-8.2h2.8l.5-3.4h-3.3V8.2c0-1 .45-1.9 1.9-1.9H17V3.4S15.7 3.2 14.4 3.2c-2.7 0-4.4 1.65-4.4 4.6v2.6H7v3.4h3V22h3.6Z"/>'),
]


def footer():
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener" aria-label="TribeCrew op {n}"><svg viewBox="0 0 24 24" width="21" height="21" fill="currentColor" aria-hidden="true">{d}</svg></a></li>' for n, u, d in SOCIALS)
    vac = "".join(f'<li><a href="/vacatures/{v["slug"]}/">{e(v["f"])}</a></li>' for v in VAC)
    zoek = "".join(f'<li><a href="/{z["slug"]}/">{e(z["kaarttitel"])}</a></li>' for z in ZOEKPAGINAS)
    ic = lambda d: f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    pin = ic('<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>')
    mail = ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>')
    plaatsen = "".join(f'<li><a href="/werkgebied/{r["slug"]}/">{pin}{e(r["naam"])}</a></li>' for r in REGIOS)
    return f'''<footer id="contact"{f' data-ph="{POSTHOG}"' if POSTHOG else ""}><div class="w">
  <div class="fg">
    <div class="fmerk"><img src="/img/logo.svg" alt="TribeCrew, één tribe" width="92" height="102" loading="lazy"><p>Nieuwe festival-, evenementen- en horecacrew in heel Brabant. Voor scholieren, tussenjaarders en iedereen die horeca gewoon tof vindt.</p><p class="fslogan"><span>Altijd gastvrij</span><span>Altijd paraat</span></p><ul class="fsoc">{soc}</ul></div>
    <div><h3>Vacatures</h3><ul>{vac}<li><a href="/vacatures/">Alle vacatures</a></li>{zoek}</ul></div>
    <div><h3>Meer weten</h3><ul><li><a href="/bijbaan/">Bijbaan naast school</a></li><li><a href="/tussenjaar/">Werken in je tussenjaar</a></li><li><a href="/horecaliefhebbers/">Voor horecaliefhebbers</a></li><li><a href="/loon/">Loon</a></li><li><a href="/fleks/">Planning met Fleks</a></li><li><a href="/staffable/">Payroll via Staffable</a></li><li><a href="/groeien/">Groeien</a></li><li><a href="/solliciteren/">Zo werkt solliciteren</a></li><li><a href="/over-tribecrew/">Over TribeCrew</a></li></ul></div>
    <div><h3>Contact</h3><ul class="fcontact"><li><a href="{e(wa())}" target="_blank" rel="noopener" aria-label="App Bradley op {GEG["whatsapp"]}">{WA_SVG.format(s=20)}<span>{GEG["whatsapp"]}</span></a></li><li><a href="mailto:{GEG["email"]}">{mail}<span>{GEG["email"]}</span></a></li><li><div>{pin}<span>{GEG["straat"]}<br>{GEG["postcode"]} {GEG["plaats"]}</span></div></li></ul><a class="btn y fknop" href="#aanmelden">Meld je aan</a></div>
  </div>
  <div class="fplaatsen"><h3>Werken in heel Brabant</h3><ul>{plaatsen}<li><a class="alle" href="/werkgebied/">Alle regio's</a></li></ul></div>
  <div class="onder"><span>{e(GEG["handelsnaam"])} · KvK {GEG["kvk"]}</span><span><a href="/privacy/">Privacy voor sollicitanten</a> · <a href="/cookies/">Cookies</a></span></div>
</div></footer>'''


# Meetprogramma PostHog: vul POSTHOG in tools/inhoud.py in met de projectsleutel (phc_...). Leeg = de site meet niks.
STATISTIEK = ('''    <div><dt>Statistieken</dt><dd>Alleen als je ja zegt, meten we met PostHog hoe je de site gebruikt: welke pagina's je bekijkt, waar je tikt en waar iets niet werkt. We kunnen je bezoek ook terugkijken, om te zien waar mensen vastlopen. Wat je in het formulier typt, zoals je naam en woonplaats, wordt daarbij onleesbaar gemaakt en niet meegestuurd. De gegevens staan op servers in de EU en we gebruiken ze alleen om de site beter te maken. Je kunt je keuze hierboven altijd weer aanpassen.</dd></div>'''
              if POSTHOG else
              '''    <div><dt>Statistieken</dt><dd>Die staan nu uit: we meten op dit moment niks. Gaan we dat later doen, dan alleen bij mensen die ja hebben gezegd. We zetten dan hier welk programma we gebruiken en vragen je keuze opnieuw.</dd></div>''')


def meldform(f=""):
    """Aanmelden: de keuzes komen in het WhatsApp-bericht (js/site.js). De site zelf bewaart niks.
    Zonder javascript werkt de knop ook, dan met het standaardbericht."""
    functies = [v["f"] for v in VAC] + ["Weet ik nog niet"]
    f1 = "".join(f'<label><input type="checkbox" name="functie" value="{e(x)}"{" checked" if x == f else ""}><span>{e(x)}</span></label>' for x in functies)
    f2 = "".join(f'<label><input type="radio" name="zoek" value="{e(w)}"><span>{e(t)}</span></label>' for t, w in (
        ("Bijbaan naast school", "een bijbaan naast school"), ("Werk in mijn tussenjaar", "werk in mijn tussenjaar"), ("Werk in de horeca", "werk in de horeca")))
    return f'''<form class="meldform" data-wa="{GEG["wa"]}" data-mail="{GEG["email"]}" autocomplete="on">
    <fieldset><legend>Wat lijkt je leuk? <small>Meer mag</small></legend><div class="chips">{f1}</div></fieldset>
    <fieldset><legend>Wat zoek je? <small>Kies er één</small></legend><div class="chips">{f2}</div></fieldset>
    <div class="chips samen"><label><input type="checkbox" name="samen" value="1"><span>Ik kom samen met een vriend of vriendin</span></label></div>
    <div class="velden"><label>Je naam<input type="text" name="naam" autocomplete="name" maxlength="60"></label><label>Je woonplaats<input type="text" name="plaats" autocomplete="address-level2" maxlength="60"></label></div>
    <div class="voorbeeld ph-no-capture" hidden><small>Dit appje staat straks klaar</small><p></p></div>
    <div class="metwie"><img src="/img/bradley-app.webp" alt="" width="56" height="56" loading="lazy" decoding="async"><p><b>App Bradley</b>Je appje komt bij mij binnen. Heb je eerst een vraag? Stel hem gerust.</p></div>
    <a class="wabtn wa ph-no-capture" href="{e(wa(f))}" target="_blank" rel="noopener">{WA_SVG.format(s=30)}<span>Meld je aan via WhatsApp</span></a>
    <p class="gelukt" role="status"></p>
    <p class="meldnoot">Je verstuurt het appje zelf in WhatsApp. Liever mailen? <a class="meldmail ph-no-capture" href="mailto:{GEG["email"]}?subject=Aanmelding%20TribeCrew">Stuur een mail</a>. Lees ook hoe we met <a href="/privacy/">je gegevens</a> omgaan.</p>
  </form>'''


def team_blok(mensen=None):
    """Muur met de crew. De eerste staat groot, de rest eromheen; groeit vanzelf mee."""
    def mens(i, t):
        beeld = (img(t["img"], t["naam"]) if t.get("img") else f'<b class="l{i % 3}" aria-hidden="true">{e(t["naam"][0])}</b>')
        zin = f'<q>{e(t["tekst"])}</q>' if t.get("tekst") else f'<span>{e(ROLZIN.get(t["rol"], ""))}</span>'
        return f'<li class="mens{" groot" if i == 0 else ""}">{beeld}<div><small>{e(t["rol"])}</small><h3>{e(t["naam"])}</h3>{zin}</div></li>'
    m = "".join(mens(i, t) for i, t in enumerate(TEAM if mensen is None else mensen))
    return f'''<ul class="muur">{m}<li class="mens jij klik"><b aria-hidden="true">Jij?</b><div><small>Crew</small><h3><a href="#aanmelden">Hier kom jij te staan</a></h3><span>Meld je aan en bouw mee</span></div></li></ul>'''


def team_sectie(kort=False):
    onder = '''<div class="muuronder"><p><b>Nu nog met een paar, straks misschien met 300.</b> Dan hangen er hier 300. Iedereen die bij ons werkt krijgt een plek, als je dat zelf leuk vindt.</p><a class="btn ol" href="/team/">Zo zorgen we voor elkaar</a></div>'''
    return sectie("Één team, één taak", team_blok(TEAM[:4] if kort else None) + onder, eb="Het team", id_="team",
                  kop_p="Samen zorgen dat de gast een topavond heeft. Dat doe je met mensen, niet met nummers. Maak kennis.")


def merkbeeld(knop=True):
    k = '<a class="btn p" href="#aanmelden">Meld je aan</a>' if knop else ""
    return f'''<div class="merk">{img("team.webp", "Vijf lachende crewleden in zwarte TribeCrew-shirts bij een festivalpodium")}<div><div><h2>Eén tribe</h2><p>Het team achter de energie.</p></div>{k}</div></div>'''


def meldblok():
    return f'''<section id="aanmelden" class="meld"><div class="w">
  <div class="meldtekst"><span class="eb y">Aanmelden</span><h2>Meld je aan in één minuut</h2>
    <p class="lead">Tik aan wat je leuk vindt en stuur je appje. Binnen 2 werkdagen hoor je van ons.</p>
    <ul class="zonlijst"><li>Ervaring is niet nodig</li><li>Je kunt beginnen vanaf 17 jaar</li><li>Een cv hoeft niet, maar geeft je wel meer kans</li><li>Je loon elke week op je rekening</li></ul></div>
  {meldform()}
</div></section>'''


def groeipad(naar=""):
    """Vier levels met foto. Homepage (naar="/groeien/"): kort en klikbaar. Groeipagina: met de hele uitleg."""
    foto = {"crew": ("level-crew.webp", "Lachend crewlid achter de bar op een festival"),
            "core-crew": ("core-crew.webp", "Vaste kracht achter de bar op een festival"),
            "captain": ("captain.webp", "Captain legt een collega uit wat er moet gebeuren"),
            "chief": ("regiomanager.webp", "Regiomanager met een oortje en een klembord op een festivalterrein")}
    if not naar:
        return "".join(f'<div class="lvl" id="{s}"><span class="dot">{i + 1}</span><div class="kaart"><figure class="f-{s}">{img(*foto[s])}</figure><div><small>Level {i + 1}</small><h3>{n}</h3><p>{k}</p><p>{l}</p></div></div></div>' for i, (s, n, k, l) in enumerate(LEVELS))
    return "".join(f'<div class="lvl klik"><span class="dot">{i + 1}</span><div class="kaart"><figure class="f-{s}">{img(*foto[s])}</figure><div><small>Level {i + 1}</small><h3><a href="{naar}#{s}">{n}</a></h3><p>{k}</p></div></div></div>' for i, (s, n, k, _) in enumerate(LEVELS))


def waband(f="", h2="Zin om erbij te komen?", p="Tik aan wat je leuk vindt en stuur je appje. Binnen 2 werkdagen hoor je van ons.", bouw=False):
    if bouw:  # onderaan de homepage: het formulier staat daar al bovenaan
        stappen = "".join(f'<li><i>{n}</i><div><h3>{t}</h3><p>{p}</p></div></li>' for n, (t, p) in enumerate((
            ("Vul het formulier in", "Tik aan wat je leuk lijkt. Je appje staat daarna klaar, je hoeft het alleen nog te versturen."),
            ("We bellen je", "Binnen 2 werkdagen, voor een kort gesprek over wat je zoekt en wanneer je kunt."),
            ("Je gaat aan de slag", "Past het? Dan kies je de diensten die jou uitkomen.")), 1))
        ic = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        return f'''<div class="waband kies"><div class="w">
  <div><span class="eb y">Aanmelden en contact</span><h2>Zin om erbij te komen? <em>App Bradley gewoon</em></h2><p>Vertel wie je bent en wat je leuk lijkt. Binnen 2 werkdagen hoor je van ons.</p>
    <ul class="lijntjes"><li>{WA_SVG.format(s=24)}<div><small>WhatsApp</small><a href="{e(wa(f))}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></div></li>
    <li>{ic}<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 6 8-6"/></svg><div><small>Mail ons</small><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></div></li>
    <li>{ic}<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg><div><small>Hier werken we</small><a href="/werkgebied/">Heel Brabant</a></div></li></ul></div>
  <div class="stapkaart"><small>In 3 stappen geregeld</small><ol>{stappen}</ol>
    <a class="wabtn" href="#aanmelden"><span>Meld je aan</span></a><p class="klein">Ervaring is niet nodig</p></div>
</div></div>'''
    return f'''<div class="waband metform" id="aanmelden"><div class="w">
  <div><h2>{h2}</h2><p>{p}</p></div>
  {meldform(f)}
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


def faq(items, titel="Vaak gevraagd"):
    d = "".join(f'<details><summary>{e(v)}</summary><div><p>{a}</p></div></details>' for v, a in items)
    return f'''<section class="na" id="vragen"><div class="w">
  <div class="kop"><div><h2>{titel}</h2></div></div>
  <div class="faq">{d}</div>
</div></section>'''


def sectie(h2, inhoud, eb="", id_="", na=True, kop_p="", vlak=False):
    idattr = f' id="{id_}"' if id_ else ""
    ebh = f'<span class="eb y">{e(eb)}</span>' if eb else ""
    kp = f"\n    <p>{kop_p}</p>" if kop_p else ""
    return f'''<section{" class=\"vlak\"" if vlak else " class=\"na\"" if na else ""}{idattr}><div class="w">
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
        <thead><tr><th>Leeftijd</th><th>Uurloon</th><th>All-in<small>met vakantiegeld en vakantie-uren</small></th></tr></thead>
        <tbody>{rij}</tbody>
      </table>'''


def cijfers(items):
    # cijfers zijn feiten om te lezen, geen links (wens gebruiker); het derde veld wordt genegeerd
    d = "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s, _ in items)
    return f'<div class="cijfers">{d}</div>'


STD_CIJFERS = [("Elke week", "Je loon op je rekening", "/loon/#elke-week"), ("Tot €17,98", "Per uur vanaf 21 jaar, inclusief vakantiegeld en vakantie-uren", "/loon/"),
               ("Geen", "Ervaring nodig. We leren het je.", "/bijbaan/"), ("Gestart", "We zijn begonnen, dus je kunt nu instappen", "")]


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
    pre = f'<link rel="preload" as="image" href="{p["preload"]}" fetchpriority="high">\n' if p.get("preload") else ""
    return f'''<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{can}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico?v=3" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=3" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png?v=3">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="TribeCrew">
<meta property="og:title" content="{e(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="TribeCrew: kom bij de crew. Bijbaan in horeca en op festivals in Brabant.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(p.get("og_title", p["title"]))}">
<meta name="twitter:description" content="{e(p["desc"])}">
<meta name="twitter:image" content="{SITE}{OG_IMG}">
{pre}{lds}'''


FONTS = '''<link rel="preload" href="/css/fonts/barlow-condensed-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/css/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link href="/css/fonts.css" rel="stylesheet">'''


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
<link rel="stylesheet" href="/anim.css?v={v}">
<link rel="stylesheet" href="/licht.css?v={v}">
<script src="/thema.js?v={v}"></script>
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
<script src="/js/cookies.js" defer></script>
<script src="/anim.js?v={v}" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ landingspagina's: vaste opbouw
def info_grid(items, naam=""):
    k = "".join(f'<div class="kaart"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in items)
    g = f'<div class="grid2 info">{k}</div>'
    return f'<div class="metfoto">{tegel(naam)}{g}</div>' if naam else g


def afspraken(na=True):
    k = "".join(f'<div class="kaart"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in AFSPRAKEN)
    return sectie("Goed om te weten", f'<div class="grid3 afspraken">{k}</div>', id_="afspraken", na=na)


def landing(pad, nav, p, cr, eb, knop=None, extra="", na_vraag="", ld_extra=(), wa_=None, onder="", eby=False, voor=""):
    """Kop (foto, h1, lead) -> info -> de vraag -> extra secties -> veelgestelde vragen -> WhatsApp."""
    vraag, paras = p["vraag"]
    body = (phero(cr, eb, e(p["h1"]), e(p["lead"]), knop if knop is not None else knoppen(tweede=("/vacatures/", "Bekijk de vacatures")),
                  (p["img"], p["alt"]) if p.get("img") else None, onder, eby=eby)
            + voor + sectie(e(p.get("info_h2", "Zo zit het")), info_grid(p["info"], INFOFOTO.get(pad, "")), na=False)
            + extra
            + blok("Kort antwoord", e(vraag), [e(x) for x in paras], "", id_="antwoord")
            + na_vraag
            + faq(p["faq"]))
    d = dict(pad=pad, nav=nav, title=p["title"], desc=p["desc"], preload=f'/img/{p["img"]}' if p.get("img") else "",
             ld=[*ld_extra, kruimel_ld(cr), faq_ld(p["faq"])], body=body)
    if wa_:
        d["wa"] = wa_
    return d


def regio_rel(behalve=None):
    return rel([("", r["naam"], e(r["kort"]), f'/werkgebied/{r["slug"]}/', f'Werken in {r["naam"]}') for r in REGIOS if r["slug"] != behalve])


def loonblok():
    return f'''<div class="loon"><div class="kaart groot"><div><span class="eb y">Bruto per uur vanaf 1 januari 2027</span>{loontabel()}</div>
      <p style="margin:0">All-in betekent: je uurloon plus 8% vakantiegeld plus je vakantie-uren. Dat komt elke week gewoon mee met je loon.</p></div>
      <div class="lijst"><div class="kaart"><span class="ic" aria-hidden="true"></span><div><h3>Elke week uitbetaald</h3><p>De uren die je deze week werkt, krijg je ook per week uitbetaald.</p></div></div>
      <div class="kaart"><span class="ic" aria-hidden="true"></span><div><h3>Het wettelijk minimumloon</h3><p>Je loon hoort bij je leeftijd. Stijgt het minimumloon, dan stijgt jouw loon mee.</p></div></div>
      <div class="kaart klik"><span class="ic" aria-hidden="true"></span><div><h3><a href="/loon/">Alles over je loon</a></h3><p>Hoe all-in werkt en wat er gebeurt als de nieuwe cao komt.</p></div></div></div></div>'''


def app_blok():
    """Telefoon met een eigen voorbeeldscherm dat de Fleks-app volgt (nagebouwd, geen schermafdruk; voorbeelddiensten) en uitleg eromheen."""
    ico = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
    pin = ico('<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.500a2.500 2.500 0 0 1 0 5Z" fill="currentColor" stroke="none"/>'.replace("500", "5"))
    kal = ico('<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8 2.5V6M16 2.5V6"/>')
    dagen = "".join(f'<i{" class=\"aan\"" if n == 16 else ""}>{d}<b>{n}</b></i>' for d, n in
                    (("za", 16), ("zo", 17), ("ma", 18), ("di", 19), ("wo", 20), ("do", 21), ("vr", 22)))
    diensten = "".join(f'<div class="dienst">{img(f, "")}<em>{s}</em><strong>{t}</strong><span>{pin}{w}</span><span>{kal}{d}</span></div>' for f, s, t, w, d in (
        ("bar.webp", "1 Dienst", "Festival - Bar", "Eindhoven, festivalterrein", "Diensten vanaf 16-01 tot 16-01"),
        ("bediening.webp", "2 Diensten", "Diner - Bediening", "Den Bosch, centrum", "Diensten vanaf 16-01 tot 17-01")))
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
def paginas():
    P = []
    H = ("Home", "/")

    # vacatures-overzicht
    cr = [H, ("Vacatures", "/vacatures/")]
    P.append(landing("vacatures/", "Vacatures", VACATURES, cr, "Vacatures", knop=knoppen(), onder=cijfers(STD_CIJFERS),
                     extra=sectie("Alle vacatures", f'<div class="vacs">{"".join(vac_kaart(v) for v in VAC)}</div>',
                                  kop_p="Tik bij je favoriete functie op Meld je aan. Die staat dan al aangevinkt in het formulier."),
                     na_vraag=sectie("Welke past bij jou?", rel([(d["nr"], d["kaarttitel"], e(d["kaarttekst"]), f'/{d["slug"]}/', "Lees meer") for d in DOELGROEPEN]), eb="Voor wie", vlak=True) + handig()))

    # per vacature
    for v in VAC:
        cr = [H, ("Vacatures", "/vacatures/"), (v["f"], f'/vacatures/{v["slug"]}/')]
        cf = list(STD_CIJFERS)
        if v["extra"]:
            cf[2] = (v["extra"][0], v["extra"][1], "")
        taken = "".join(f"<li>{e(t)}</li>" for t in v["taken"])
        jij = "".join(f"<li>{e(t)}</li>" for t in v["jij"])
        beschrijving = ("".join(f"<p>{e(x)}</p>" for x in [v["lead"]] + v["vraag"][1])
                        + f"<p><strong>Wat ga je doen</strong></p><ul>{taken}</ul><p><strong>Wie ben jij</strong></p><ul>{jij}</ul>"
                        + "<p>Loon per leeftijd, elke week uitbetaald, all-in inclusief vakantiegeld en vakantie-uren. "
                          "Met 17 jaar is dat €9,00 per uur, vanaf 21 jaar €17,98.</p>"
                          "<p>Je werkt vooral op avonden en in het weekend, op dagen die jij doorgeeft, minimaal één dag per week. Ervaring en diploma's zijn niet nodig. Je krijgt €0,23 per kilometer reiskosten.</p>"
                          f"<p>We zoeken mensen uit heel Brabant. TribeCrew is net begonnen. Solliciteren: stuur een appje naar {GEG['whatsapp']} of mail naar {GEG['email']}.</p>")
        job = {
            "@context": "https://schema.org", "@type": "JobPosting",
            "title": v["functie"], "description": beschrijving,
            "identifier": {"@type": "PropertyValue", "name": "TribeCrew", "value": v["slug"]},
            "datePosted": GEPLAATST, "employmentType": "PART_TIME",
            "hiringOrganization": {"@type": "Organization", "@id": ORG_ID, "name": "TribeCrew", "sameAs": SITE + "/", "logo": SITE + "/img/logo-512.png"},
            # thuisbasis plus de hele provincie; applicantLocationRequirements is alleen voor thuiswerk
            "jobLocation": [
                {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": GEG["plaats"], "postalCode": GEG["postcode"],
                                               "addressRegion": GEG["provincie"], "addressCountry": "NL"}},
                {"@type": "Place", "address": {"@type": "PostalAddress", "addressRegion": GEG["provincie"], "addressCountry": "NL"}}],
            "baseSalary": {"@type": "MonetaryAmount", "currency": "EUR",
                           "value": {"@type": "QuantitativeValue", "minValue": LOON_MIN, "maxValue": LOON_MAX, "unitText": "HOUR"}},
            "directApply": True,
            "experienceRequirements": "no requirements", "educationRequirements": "no requirements",
            "industry": "Horeca en evenementen", "workHours": "Avonden en weekenden, in overleg",
            "url": f'{SITE}/vacatures/{v["slug"]}/',
        }
        lijsten = sectie("Wat je doet en wie je bent", f'''<div class="grid2">
    <div class="kaart"><h3>Wat ga je doen</h3><ul class="zonlijst">{taken}</ul></div>
    <div class="kaart"><h3>Wie ben jij</h3><ul class="zonlijst">{jij}</ul></div>
  </div>''', eb="Het werk") + afspraken()
        P.append(landing(f'vacatures/{v["slug"]}/', "Vacatures", v, cr, f'Vacature · {v["tag"]}', knop=knoppen(v["f"]), onder=cijfers(cf),
                         extra=lijsten, ld_extra=[job],
                         na_vraag=sectie("Andere vacatures", vac_rel(v["slug"]), vlak=True),
                         wa_=dict(f=v["f"], h2=v["wa_h2"], p="Vul in wie je bent, dan staat je appje klaar. Je hoeft het alleen nog te versturen.")))

    # doelgroepen
    for d in DOELGROEPEN:
        cr = [H, (d["h1"], f'/{d["slug"]}/')]
        P.append(landing(f'{d["slug"]}/', "Voor wie", d, cr, d["eb"], onder=cijfers(STD_CIJFERS),
                         extra=sectie("Wat je verdient", loonblok(), eb="Loon"),
                         na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True) + handig()))

    # veelgezochte vragen
    for z in ZOEKPAGINAS:
        cr = [H, (z["kaarttitel"], f'/{z["slug"]}/')]
        P.append(landing(f'{z["slug"]}/', "Voor wie", z, cr, z["eb"], onder=cijfers(STD_CIJFERS),
                         extra=sectie("Wat je verdient", loonblok(), eb="Loon"),
                         na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True) + handig(z["slug"])))

    # Fleks (planning) en Staffable (payroll): twee aparte pagina's
    def stapkaarten(items, soort):
        return f'<div class="{soort}">' + "".join(f'<div class="kaart stap"><b>{n:02d}</b><h3>{e(t)}</h3><p>{x}</p></div>' for n, (t, x) in enumerate(items, 1)) + "</div>"

    def uitleglijst(items):
        return '<dl class="uitleg">' + "".join(f"<div><dt>{e(t)}</dt><dd>{x}</dd></div>" for t, x in items) + "</dl>"

    def zoinfo(pad, naam, eb, p, tweede, body):
        cr = [H, (naam, f"/{pad}")]
        P.append(dict(pad=pad, nav="", title=p["title"], desc=p["desc"], preload=f'/img/{p["img"]}' if p.get("img") else "",
                      ld=[kruimel_ld(cr), faq_ld(p["faq"])],
                      body=phero(cr, eb, e(p["h1"]), e(p["lead"]), knoppen(tweede=tweede), (p["img"], p["alt"])) + body
                      + blok("Kort antwoord", e(p["vraag"][0]), [e(x) for x in p["vraag"][1]], "", id_="antwoord")
                      + faq(p["faq"])))

    p = FLEKSPAGINA
    zoinfo("fleks/", "Fleks", "Onze planningsapp", p, ("#stappen", "Zo werkt het"),
           sectie("Alles in één app", app_blok(), eb="De app", na=False, id_="app",
                  kop_p="Geen lijstjes in een groepsapp, maar één plek waar je je diensten en uren terugvindt.")
           + sectie("Aangenomen? Dit regel je eerst", '''<div class="grid3">
    <div class="kaart stap"><b>01</b><h3>Je account in Fleks</h3><p>Je krijgt een uitnodiging en maakt je account aan. Daarmee kun je op diensten reageren.</p></div>
    <div class="kaart stap klik"><b>02</b><h3><a href="/staffable/">Je gegevens bij Staffable</a></h3><p>Je krijgt een uitnodiging om je gegevens door te geven. Die zijn nodig voor je contract en je loon.</p></div>
    <div class="kaart stap"><b>03</b><h3>Klaar voor je eerste dienst</h3><p>Is alles rond, dan kun je aan het werk. Mis je een van de twee, dan kan dat nog niet.</p></div>
  </div>''', eb="Voor je begint", id_="aangenomen", kop_p="Zodra je bent aangenomen, krijg je twee uitnodigingen. Je hebt ze allebei nodig om te kunnen werken.")
           + sectie("Van vrije dag tot gewerkte dienst", stapkaarten(p["stappen"], "grid3 stappen"), eb="Stap voor stap", id_="stappen",
                    kop_p="Zo gaat het elke keer, of je nu één dienst in de maand doet of elk weekend werkt.")
           + sectie("De knoppen onderin", uitleglijst(p["knoppen"]), eb="Wat zit waar", id_="knoppen",
                    kop_p="Deze vijf knoppen zie je onderin de app. Meer hoef je eigenlijk niet te kennen.")
           + sectie("Zo begin je", '''<div class="grid2 metteg">
    ''' + tegel("tussenjaar") + '''
    <div class="kaart"><h3>De app installeren</h3><ul class="zonlijst"><li>Ben je aangenomen, dan krijg je een uitnodiging voor Fleks.</li><li>Zoek op Fleks in de <a href="https://apps.apple.com/nl/app/fleks/id1390468228" target="_blank" rel="noopener">App Store</a> of in Google Play en download de app.</li><li>Maak je account aan en controleer je gegevens.</li><li>Geef door wanneer je kunt werken.</li></ul></div>
    <div class="kaart"><h3>Handig om te doen</h3><ul class="zonlijst"><li>Zet meldingen aan, dan mis je geen nieuwe diensten.</li><li>Houd bij wanneer je kunt. Dan vragen we je niet voor dagen dat je les hebt.</li><li>Kijk de dag ervoor nog even naar de tijd en het adres.</li><li>Kun je toch niet? Meld je af, uiterlijk 48 uur voor je dienst.</li></ul></div>
  </div>''', eb="Aan de slag", id_="beginnen", vlak=True)
           + sectie("En je loon?", '''<div class="grid2">
    <div class="kaart klik"><h3><a href="/staffable/">Staffable regelt je contract en loon</a></h3><p>Fleks is voor je planning. Je contract, je loon en je loonstrook lopen via Staffable, onze payroller.</p><span class="meer">Lees meer over Staffable</span></div>
    <div class="kaart klik"><h3><a href="/loon/">Wat je per uur verdient</a></h3><p>Je loon hangt af van je leeftijd. Alle bedragen staan in de tabel.</p><span class="meer">Bekijk de loontabel</span></div>
  </div>''', eb="Ook goed om te weten"))

    p = STAFFABLEPAGINA
    zoinfo("staffable/", "Staffable", "Onze payroller", p, ("#wie-doet-wat", "Wie doet wat?"),
           sectie("Jij, TribeCrew en Staffable", '''<div class="driehoek">
    <div class="kaart"><small>Jij</small><h3>Je doet het werk</h3><p>Je kiest je diensten, staat op de vloer en leert het vak.</p></div>
    <span class="pijl" aria-hidden="true"></span>
    <div class="kaart"><small>TribeCrew</small><h3>Wij begeleiden je</h3><p>We nemen je aan, plannen je in en geven je uren door.</p></div>
    <span class="pijl" aria-hidden="true"></span>
    <div class="kaart"><small>Staffable</small><h3>Zij betalen je</h3><p>Ze regelen je contract, je loon en alles wat daarbij hoort.</p></div>
  </div>''', eb="Hoe het zit", na=False, kop_p="Je hebt met twee bedrijven te maken. Wij zijn er voor je werk, Staffable voor de papieren en het geld.")
           + sectie("Wie doet wat?", '''<div class="grid2">
    <div class="kaart"><h3>Hiervoor ben je bij TribeCrew</h3><ul class="zonlijst"><li>Solliciteren en kennismaken</li><li>Je planning en je diensten in <a href="/fleks/">Fleks</a></li><li>Uitleg en begeleiding op de vloer</li><li>Een vraag over je uren</li><li><a href="/groeien/">Doorgroeien</a> van Crew tot Chief</li></ul></div>
    <div class="kaart"><h3>Hiervoor zorgt Staffable</h3><ul class="zonlijst"><li>Je arbeidscontract</li><li>Je loon op je rekening</li><li>Je loonstrook en je jaaropgave</li><li>Loonheffing, premies en pensioen</li><li>Begeleiding als je langer ziek bent</li></ul></div>
  </div>''', eb="Taken", id_="wie-doet-wat")
           + sectie("Aangenomen? Dit regel je eerst", '''<div class="grid3">
    <div class="kaart stap klik"><b>01</b><h3><a href="/fleks/">Je account in Fleks</a></h3><p>Je krijgt een uitnodiging en maakt je account aan. Daarmee kun je op diensten reageren.</p></div>
    <div class="kaart stap"><b>02</b><h3>Je gegevens bij Staffable</h3><p>Je krijgt een uitnodiging om je gegevens door te geven. Die zijn nodig voor je contract en je loon.</p></div>
    <div class="kaart stap"><b>03</b><h3>Klaar voor je eerste dienst</h3><p>Is alles rond, dan kun je aan het werk. Mis je een van de twee, dan kan dat nog niet.</p></div>
  </div>''', eb="Voor je begint", id_="aangenomen", kop_p="Zodra je bent aangenomen, krijg je twee uitnodigingen. Je hebt ze allebei nodig om te kunnen werken.")
           + sectie("Van kennismaking tot contract", stapkaarten(p["stappen"], "grid4"), eb="Stap voor stap", id_="stappen",
                    kop_p="Dit regel je één keer, voordat je begint.")
           + sectie("Dit heb je nodig", '''<div class="grid2 metteg">
    ''' + tegel("captain") + '''
    <div class="kaart"><h3>Leg dit klaar</h3><ul class="zonlijst"><li>Een geldig paspoort of een geldige ID-kaart</li><li>Je burgerservicenummer (BSN)</li><li>Je bankpas, voor je rekeningnummer</li><li>Je keuze voor de loonheffingskorting</li></ul></div>
    <div class="kaart"><h3>Let hierop</h3><ul class="zonlijst"><li>Stuur je ID of BSN nooit mee als je solliciteert. We vragen er pas om als je bent aangenomen.</li><li>Lees je contract voordat je tekent.</li><li>Kom je van buiten de EU? Dan is er ook een bewijs nodig dat je in Nederland mag werken.</li><li>Wat er met je gegevens gebeurt, lees je in onze <a href="/privacy/">privacyverklaring</a>.</li></ul></div>
  </div>''', eb="Papieren", id_="nodig", vlak=True)
           + sectie("Zo lees je je loonstrook", uitleglijst(p["loonstrook"]), eb="Je loonstrook", id_="loonstrook",
                    kop_p="Op je loonstrook zie je hoe je loon is opgebouwd. Dit kom je erop tegen."))

    # loon
    cr = [H, ("Loon", "/loon/")]
    loontab = f'''<section class="na"><div class="w">
  <div class="kop"><div><span class="eb y">Loontabel</span><h2>Per uur, per leeftijd</h2></div>
    <p>Bruto bedragen vanaf 1 januari 2027, voor werk zonder vakdiploma.</p></div>
  <div class="loon">
    <div class="kaart groot"><div><span class="eb y">Bruto per uur vanaf 1 januari 2027</span>{loontabel()}</div>
      <p style="margin:0">Ben je 17? Dan kun je ook gewoon achter de bar.</p></div>
    <div class="lijst">
      <div class="kaart" id="elke-week"><span class="ic" aria-hidden="true"></span><div><h3>Elke week uitbetaald</h3><p>De uren die je deze week werkt, krijg je ook per week uitbetaald. Niet een maand wachten.</p></div></div>
      <div class="kaart" id="cao"><span class="ic" aria-hidden="true"></span><div><h3>Het wettelijk minimumloon</h3><p>Je loon hoort bij je leeftijd. Stijgt het minimumloon, dan stijgt jouw loon mee.</p></div></div>
      <div class="kaart" id="all-in"><span class="ic" aria-hidden="true"></span><div><h3>Vakantiegeld en vakantie-uren erbij</h3><p>Je 8% vakantiegeld en je vakantie-uren krijg je elke week meteen mee uitbetaald. Daarom staat in de tabel het all-in bedrag.</p></div></div>
    </div>
  </div>
  <p class="klein">All-in is inclusief 8% vakantiegeld en 9,61% vakantie-uren. Je verdient het wettelijk minimumloon dat bij je leeftijd hoort. Stijgt het minimumloon, dan stijgt jouw loon mee. Voor 2027 is er nog geen nieuwe Horeca-cao. Komt die er, dan passen we het loon aan waar dat moet.</p>
</div></section>'''
    P.append(landing("loon/", "Loon", LOONPAGINA, cr, "Loon", eby=True, extra=loontab,
                     na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True)))

    # groeien
    cr = [H, ("Groeien", "/groeien/")]
    P.append(landing("groeien/", "Over ons", GROEIPAGINA, cr, "Groeien", knop=knoppen(tweede=("/horecaliefhebbers/", "Voor horecaliefhebbers")),
                     voor=sectie("De vier levels", f'<div class="pad vol">{groeipad()}</div>', eb="Groeipad", na=False),
                     extra=""))

    # solliciteren
    cr = [H, ("Solliciteren", "/solliciteren/")]
    st = "".join(f'<div class="kaart stap" id="stap-{i + 1}"><b>0{i + 1}</b><h3>{n}</h3><p>{k}</p><p style="margin-top:12px;color:var(--mut)">{l}</p></div>' for i, (n, k, l) in enumerate(STAPPEN))
    P.append(landing("solliciteren/", "", SOLPAGINA, cr, "Zo werkt het", eby=True,
                     extra=sectie("In vier stappen", f'<div class="grid2 stappen2">{st}</div>'),
                     na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True)))

    # over
    cr = [H, ("Over TribeCrew", "/over-tribecrew/")]
    verhaal = '''<section id="verhaal"><div class="w">
  <div class="verhaal">
    <div>
      <span class="eb y">Ons verhaal</span>
      <h3>Geen los horecateam, maar een crew die voor elkaar gaat</h3>
    </div>
    <div>
      <p class="lead">Mensen leveren is niet zo moeilijk. Een team neerzetten dat echt klopt, dat is het vak. Daar gaan we voor.</p>
      <p>Je kent het misschien: je komt op een klus, je kent niemand, niemand weet wat jij kunt en iedereen doet maar wat. Dan wordt het een lange avond. Voor jou, voor je collega's en ook voor de gast.</p>
      <p>Bij TribeCrew willen we dat anders doen. We werken met een vaste groep mensen die we zelf kennen. Voor elke dienst weet je met wie je staat, wat er van je verwacht wordt en bij wie je terechtkunt. Staat de bar vol, dan springt er iemand bij. Gaat er iets mis, dan lossen we het samen op. Zonder gezeur, zonder wijzen.</p>
      <p>En we willen kwaliteit leveren. Een koud biertje dat goed getapt is, een gast die zich welkom voelt, een bar die er na sluiting netjes bij staat. Dat lukt alleen als je trots bent op wat je doet en als je weet dat je team achter je staat. Dat is de crew die we bouwen.</p>
    </div>
  </div>
</div></section>'''
    over_extra = (blok("Hoi, ik ben Bradley", "Wie er achter zit", [
        "In 2019 begon ik voor mezelf in de horeca en op evenementen. Ik stond achter de bar, liep in de bediening en stuurde teams aan als supervisor. Jarenlang op plekken zoals Noordkade in Veghel, en op festivals en feesten in Brabant.",
        "Wat ik daar heb geleerd? Met de juiste mensen naast je is de drukste avond ook de leukste. Je hebt aan een half woord genoeg, je springt voor elkaar in en je gaat met een goed gevoel naar huis.",
        "Dat gun ik jou ook. Daarom bouw ik met TribeCrew een vaste ploeg waar je je thuis voelt, ook als dit je allereerste baantje is. Tot snel op de vloer!"], "")
        + f'<section class="na"><div class="w">{merkbeeld()}</div></section>'
        + sectie("Waar we voor staan", '''<div class="grid3 waarden">
    <div class="kaart"><h3>Er voor elkaar staan</h3><p>Niemand staat er alleen voor. Is het druk, dan help je elkaar. Heb je een vraag of loop je vast, dan zeg je het en lossen we het samen op.</p></div>
    <div class="kaart"><h3>Kwaliteit leveren</h3><p>We doen het goed of we doen het niet. Op tijd, netjes in je kleding, gastvrij en scherp. Daar mogen klanten ons op aanspreken, en jij ook.</p></div>
    <div class="kaart"><h3>Eerlijk en duidelijk</h3><p>Een vast uurloon per leeftijd, elke week uitbetaald, en één aanspreekpunt via WhatsApp. Geen kleine lettertjes, gewoon afspraken die kloppen.</p></div>
  </div>
  <div class="afspraak">
    <div class="kaart"><span class="eb y">Wat jij van ons mag verwachten</span>
      <ul><li>Een rooster dat past bij jouw school, studie of planning</li><li>Je loon elke week op je rekening</li><li>Een vast team en vaste gezichten op de vloer</li><li>Uitleg en begeleiding, ook als je nog niks weet</li><li>Iemand die je appt en die gewoon terugappt</li></ul></div>
    <div class="kaart"><span class="eb y">Wat wij van jou vragen</span>
      <ul><li>Je komt je afspraken na en bent op tijd</li><li>Je hebt zin in de dienst en bent vriendelijk tegen gasten</li><li>Je helpt je collega's als het druk wordt</li><li>Je durft te vragen als je iets niet weet</li><li>Je laat je plek netjes achter</li></ul></div>
  </div>''', eb="Waarden")
        + '''<section class="na" id="we-beginnen-net"><div class="w"><div class="start">
    <div><span class="eb y">Eerlijk is eerlijk</span><h3>We zijn net begonnen</h3></div>
    <ul>
      <li><span><b>We zijn begonnen.</b> Vanaf januari 2027 bouwen we het rustig op, samen met onze eerste crew.</span></li>
      <li><span><b>Je bent er vanaf het begin bij.</b> Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt.</span></li>
      <li><span><b>Wie nu instapt, groeit mee.</b> Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.</span></li>
    </ul>
  </div></div></section>'''
        + sectie("Vacatures bij TribeCrew", vac_rel(), eb="Kom erbij", kop_p="We zoeken mensen uit heel Brabant, met of zonder ervaring."))
    gegevens = sectie("Bedrijfsgegevens", f'''<div class="kaart" style="max-width:720px"><dl class="gegevens">
    <dt>Naam</dt><dd>{e(GEG["handelsnaam"])}</dd><dt>KvK-nummer</dt><dd>{GEG["kvk"]}</dd>
    <dt>Adres</dt><dd>{GEG["straat"]}, {GEG["postcode"]} {GEG["plaats"]}</dd>
    <dt>WhatsApp</dt><dd><a href="{e(wa())}" target="_blank" rel="noopener">{GEG["whatsapp"]}</a></dd><dt>E-mail</dt><dd><a href="mailto:{GEG["email"]}">{GEG["email"]}</a></dd>
  </dl></div>''', eb="Contact")
    P.append(landing("over-tribecrew/", "Over ons", OVERPAGINA, cr, "Over ons", eby=True, voor=team_sectie() + verhaal,
                     knop='<div class="knoppen"><a class="btn p" href="#aanmelden">Meld je aan</a><a class="btn ol" href="#team">Ontmoet het team</a></div>', ld_extra=[dict(ORG)],
                     onder=cijfers([("2019", "Sinds dan staat Bradley op de vloer", ""), ("Brabant", "Daar zoeken we mensen", ""),
                                    ("Gestart", "We zijn begonnen met onze eerste crew", ""), ("Elke week", "Je loon op je rekening", "")]),
                     extra=over_extra, na_vraag=gegevens))

    # het team
    cr = [H, ("Het team", "/team/")]
    P.append(landing("team/", "Over ons", TEAMPAGINA, cr, "Het team", eby=True,
                     voor=sectie("Dit zijn we", team_blok(), eb="Maak kennis", id_="team", na=False,
                                 kop_p="Nu nog met een paar, en jij kunt erbij."),
                     knop='<div class="knoppen"><a class="btn p" href="#aanmelden">Meld je aan</a><a class="btn ol" href="#team">Bekijk de crew</a></div>',
                     extra=sectie("Vacatures bij TribeCrew", vac_rel(), eb="Kom erbij", kop_p="We zoeken mensen uit heel Brabant, met of zonder ervaring.")))

    # werkgebied: Brabant
    cr = [H, ("Werkgebied", "/werkgebied/")]
    P.append(landing("werkgebied/", "", WERKGEBIED, cr, "Werkgebied · Brabant", onder=cijfers(STD_CIJFERS),
                     extra=sectie("Waar woon jij?", regio_rel(), eb="Regio's",
                                  kop_p="Per regio lees je hoe werken bij TribeCrew er vanuit jouw woonplaats uitziet."),
                     na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True)))
    for r in REGIOS:
        cr = [H, ("Werkgebied", "/werkgebied/"), (r["naam"], f'/werkgebied/{r["slug"]}/')]
        r = dict(r, info_h2=f'Zo werkt het vanuit {r["naam"]}')
        P.append(landing(f'werkgebied/{r["slug"]}/', "", r, cr, f'Werkgebied · {r["naam"]}', onder=cijfers(STD_CIJFERS),
                         na_vraag=sectie("Kies je plek", vac_rel(), eb="Vacatures", vlak=True)
                         + sectie("Andere regio's in Brabant", regio_rel(r["slug"]), eb="Werkgebied")))

    # cookies
    cr = [H, ("Cookies", "/cookies/")]
    P.append(dict(pad="cookies/", nav="", title="Cookies en je keuze aanpassen | TribeCrew",
                  desc="Welke gegevens de website van TribeCrew op je telefoon of computer bewaart, waarvoor dat is en hoe je je cookiekeuze op elk moment aanpast.",
                  ld=[kruimel_ld(cr)],
                  body=phero(cr, "Cookies", "Cookies en jouw keuze", ("We houden het simpel: we meten alleen als jij dat goed vindt, en we verkopen niks. " if POSTHOG else "We houden het simpel: we volgen je niet en verkopen niks. ") + "Hier lees je wat de site bewaart en pas je je keuze aan.", eby=True)
                  + '''<section><div class="w cookiepagina">
  <div class="kaart cookiestand"><h2>Jouw keuze</h2><p data-cookiestand>Je hebt nog geen keuze gemaakt.</p><button class="btn p" type="button" data-cookies>Keuze aanpassen</button></div>
  <h2>Wat de site bewaart</h2>
  <dl class="uitleg">
    <div><dt>Licht of donker</dt><dd>Als je de weergave verandert, onthoudt je browser dat (<code>tc-thema</code>). Dit is nodig om de site te laten werken zoals jij wilt. Het blijft op je eigen toestel, tot je het wist.</dd></div>
    <div><dt>Je cookiekeuze</dt><dd>We onthouden wat je hebt gekozen (<code>tc-cookies</code>), zodat we het niet steeds opnieuw vragen. Na zes maanden vragen we het nog een keer. Ook dit blijft op je eigen toestel.</dd></div>
''' + STATISTIEK + '''
    <div><dt>Reclame</dt><dd>We gebruiken geen reclamecookies en geen volgknoppen van sociale media.</dd></div>
  </dl>
  <h2>Links naar andere sites</h2>
  <p>Tik je op een WhatsApp-knop, dan ga je naar WhatsApp. Daar gelden hun eigen regels. Pas als je daar op versturen drukt, krijgen wij je bericht.</p>
  <h2>Zelf wissen</h2>
  <p>In de instellingen van je browser kun je alles wissen wat een site heeft bewaard. De site werkt daarna gewoon. Wat we met je gegevens doen als je solliciteert, lees je bij <a href="/privacy/">privacy</a>.</p>
</div></section>'''))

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
    items = [("Barkeepers gezocht", "", "/vacatures/bar/"), ("Vanaf 17 jaar", "g", "/loon/"),
             ("Bediening gezocht", "", "/vacatures/bediening/"), ("Maak kennis met het team", "p", "/team/"),
             ("Partycatering gezocht", "", "/vacatures/partycatering/"), ("Heel Brabant", "g", "/werkgebied/"),
             ("Keukenhulp gezocht", "", "/vacatures/keukenhulp/"), ("Geen ervaring? Kom toch", "p", "/bijbaan/")]

    def ul(verborgen):
        ti = ' tabindex="-1"' if verborgen else ""
        return "".join(f'<li{f" class=\"{c}\"" if c else ""}><a href="{h}"{ti}>{e(t)}</a></li>' for t, c, h in items)
    return f'<div class="rij" id="rij"><ul>{ul(False)}</ul><ul aria-hidden="true">{ul(True)}</ul></div>'


def home_kop():
    p = dict(pad="", title="TribeCrew: bijbaan in de horeca en op festivals in Brabant",
             og_title="Kom bij de crew | TribeCrew in Brabant",
             desc="Kom bij de crew van TribeCrew in heel Brabant. Werk in de bediening, achter de bar, bij de catering of in de keuken. Ervaring niet nodig, elke week uitbetaald.",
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
    doc = vervang(doc, "band", band_html())
    doc = vervang(doc, "team", team_sectie(kort=True))
    doc = vervang(doc, "meld", meldblok())
    doc = vervang(doc, "merk", f'<section class="na"><div class="w">{merkbeeld()}</div></section>')
    doc = vervang(doc, "vacatures", f'<div class="vacs" id="lijst">{"".join(vac_kaart(v) for v in VAC)}</div>')
    doc = vervang(doc, "app", app_blok())
    doc = vervang(doc, "wa", waband(bouw=True))
    doc = vervang(doc, "pad", groeipad("/groeien/"))
    doc = vervang(doc, "voet", footer())
    v = css_versie()
    doc = re.sub(r'(?<=")(/css/pagina\.css|/js/site\.js|/anim\.css|/anim\.js|/licht\.css|/thema\.js)(?:\?v=\w+)?(?=\")', lambda m: f"{m.group(1)}?v={v}", doc)
    schrijf(f, doc)
    # basis.css = de stijl van de homepage, met paden vanaf de root
    stijl = re.search(r"<style>\n?(.*?)</style>", doc, re.S).group(1)
    schrijf(ROOT / "css" / "basis.css", "/* Gemaakt door tools/bouw.py uit de <style> van index.html. Niet met de hand aanpassen. */\n" + stijl.replace("url(img/", "url(/img/"))


GEWIJZIGD = []


def omleiding(naar):
    """Oud adres: stuurt door naar de nieuwe pagina, staat niet in de sitemap."""
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>Deze pagina is verhuisd | TribeCrew</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITE}{naar}">
<meta http-equiv="refresh" content="0; url={naar}">
</head>
<body><p>Deze pagina is verhuisd naar <a href="{naar}">{SITE}{naar}</a>.</p></body>
</html>
'''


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
    for oud, nieuw in OMLEIDINGEN.items():
        schrijf(ROOT / oud / "index.html", omleiding(nieuw))
    sitemap(urls)
    schrijf(ROOT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n")
    schrijf(ROOT / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    schrijf(ROOT / ".nojekyll", "")
    print(f"{len(urls)} pagina's in de sitemap. Gewijzigd: {', '.join(GEWIJZIGD) or 'niets'}")


if __name__ == "__main__":
    main()
