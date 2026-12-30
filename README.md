# TribeCrew – tijdelijke vacaturesite

Vacaturesite voor crew (bediening, bar, allround/runner, keukenhulp) zolang de officiële website nog niet af is. Kandidaten reageren met één tik via WhatsApp.

Live op **https://tribecrew.nl** via GitHub Pages (branch `main`). Elke wijziging die je op `main` opslaat staat binnen een paar minuten live.

DNS staat bij Cloud86: vier A- en vier AAAA-records voor `@` naar GitHub Pages en `www` als CNAME naar `bradleyshoolbred1.github.io`. Het bestand `CNAME` in deze repo moet blijven staan.

## Pagina's

| Adres | Wat |
|---|---|
| `/` | homepage (one-pager) |
| `/vacatures/`, `/vacatures/bediening/`, `/bar/`, `/partycatering/`, `/keukenhulp/` | overzicht en één pagina per vacature (met JobPosting voor Google) |
| `/bijbaan/`, `/tussenjaar/`, `/horecaliefhebbers/` | per doelgroep |
| `/loon/`, `/groeien/`, `/solliciteren/`, `/over-tribecrew/` | loontabel, groeipad, zo werkt solliciteren, over Bradley en TribeCrew |
| `/werkgebied/` | waar nu echt diensten zijn (Veghel, Gemert, Tilburg, Zoelen; thuisbasis Oss) |
| `/werkgebied/oss/`, `/veghel/`, `/eindhoven/`, `/den-bosch/`, `/tilburg/`, `/breda/` enzovoort | oude adressen, sturen door naar `/werkgebied/` (noindex, niet in de sitemap) |

Elke landingspagina heeft dezelfde opbouw: kop met foto, h1 en korte lead → info (wat is het, wat doe je, wat krijg je, hoe gaat het) → de vraag die de pagina beantwoordt → 6 tot 10 veelgestelde vragen (ook als FAQPage) → WhatsApp. Alle tekst staat in `tools/inhoud.py`. Noem alleen plaatsen waar nu diensten zijn (PLEKKEN in `inhoud.py`); Oss is thuisbasis en adres.
| `/privacy/` | privacy voor sollicitanten (oude links met `#privacy` sturen hierheen door) |
| `404.html` | pagina voor links die niet bestaan |

## Bestanden

- `index.html`: de homepage, met de hand te bewerken. Stukken tussen `<!--bouw:...-->` en `<!--/bouw:...-->` (kop met SEO-tags, band, vacaturekaarten, WhatsApp-blok, footer) worden door `tools/bouw.py` overschreven.
- `tools/inhoud.py`: **alle tekst en gegevens** van de landingspagina's: contactgegevens, vacatures, loontabel, levels, doelgroepen, plaatsen en de vragen (FAQ).
- `tools/bouw.py`: maakt alle subpagina's, `sitemap.xml`, `robots.txt`, `404.html`, `css/basis.css` en de gemarkeerde stukken van `index.html`.
- `tools/seo-check.py`: controleert alle pagina's (zie hieronder).
- `tools/indexnow.py`: meldt pagina's aan bij Bing via IndexNow.
- `tools/afbeeldingen.py`: maakt WebP-versies van de foto's (heeft Pillow nodig).
- `tools/beeld/`: bron voor de deelafbeelding `img/og.jpg` en de iconen.
- `css/basis.css` (gemaakt, niet aanpassen), `css/pagina.css` (extra stijl voor links en subpagina's), `js/site.js` (menu en "naar boven").
- `anim.css`, `anim.js`: animaties en het inzoomen naar een landingspagina.
- `img/`: logo's en foto's, zie [BRONNEN.md](BRONNEN.md). De site gebruikt de `.webp`-versies.
- `63d7c26a4e8b277ee7c5402786406938.txt`: IndexNow-sleutel. Laten staan.

## Iets aanpassen

1. Tekst van een landingspagina, vacature, loon of contactgegevens: pas `tools/inhoud.py` aan. Tekst op de homepage: pas `index.html` aan (buiten de `bouw`-markeringen).
2. Draai `python tools/bouw.py`. Gewijzigde pagina's krijgen vanzelf een nieuwe datum in de sitemap.
3. Draai `python tools/seo-check.py` en los fouten op tot er `0 fouten` staat.
4. Commit en push naar `main`. Na een paar minuten staat het live.
5. Optioneel: `python tools/indexnow.py` om Bing direct te laten weten dat er iets is veranderd.

Lonen gelden vanaf 1 januari 2027; all-in = uurloon × 1,08 × 1,1064 (8% vakantiegeld, daarover 10,64% vakantie-uren). Pas ze aan in `LOON` in `tools/inhoud.py` én in de sectie `id="loon"` van `index.html`.

Nieuwe foto: zet de `.jpg` in `img/`, draai `python tools/afbeeldingen.py` en dan `python tools/bouw.py`.

## SEO-check

```
python tools/seo-check.py           # alles, met ✓ per controle
python tools/seo-check.py --stil    # alleen fouten en waarschuwingen
python tools/seo-check.py --live    # ook alle pagina's op tribecrew.nl laden (na een push)
```

Wat er gecontroleerd wordt, per pagina: `lang="nl"`, titel (aanwezig, 30–65 tekens, uniek), meta description (70–160 tekens, uniek), canonical (precies één, naar het eigen adres), precies één `h1`, Open Graph en Twitter-kaart, alt-tekst en maten van elke afbeelding, of afbeeldingen bestaan, JSON-LD (geldige JSON; JobPosting met alle verplichte velden, salaris in EUR per uur; BreadcrumbList klopt; FAQPage alleen met vragen die ook zichtbaar op de pagina staan; bedrijf met adres), kapotte interne links en ankers, en of er een WhatsApp-knop op staat. Voor de hele site: sitemap compleet en geldig, `robots.txt` verwijst naar de sitemap, IndexNow-sleutel, CNAME, favicon en te zware afbeeldingen. Exitcode 1 bij fouten.

## Vindbaarheid

- **Google**: sitemap `https://tribecrew.nl/sitemap.xml` indienen in Google Search Console. Vacatures hebben JobPosting-gegevens, zodat ze in Google voor Banen kunnen verschijnen.
- **Bing** (en via Bing ook DuckDuckGo en Ecosia): sitemap indienen in Bing Webmaster Tools. Na wijzigingen `python tools/indexnow.py`.

Lokaal bekijken: start in deze map `python -m http.server` en ga naar http://localhost:8000 (direct openen van `index.html` werkt niet goed, omdat de paden vanaf de root lopen).

Diensten uit Fleks: `tools/fleks-diensten.py` draait elk uur via GitHub Actions en vult `data/diensten.json`. Zie de uitleg bovenin dat script.
