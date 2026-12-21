# TribeCrew – tijdelijke vacaturesite

One-page site voor crew (bediening, bar, allround/runner, keukenhulp) zolang de officiële website nog niet af is. Kandidaten reageren met één tik via WhatsApp.

## Bestanden

- `index.html`: de hele site (opmaak, tekst en script in één bestand)
- `img/`: logo's en foto's, zie [BRONNEN.md](BRONNEN.md)

## Iets aanpassen

- **Contactgegevens** (WhatsApp, e-mail, KvK, adres): bovenaan het script in `index.html`, bij `const GEG`.
- **Vacatures**: in het script bij `const VAC`. Elke vacature heeft een foto, taken en "wie ben jij".
- **Bewegende band**: in het script bij `const BAND`.
- **Lonen**: in de sectie `id="loon"` in `index.html`. Bedragen gelden vanaf 1 januari 2027; all-in = uurloon × 1,1761 (8% vakantiegeld + 9,61% vakantie-uren).
- **Privacyverklaring**: openen met `#privacy` achter de link.

Lokaal bekijken: open `index.html` in je browser, of start in deze map `python -m http.server` en ga naar http://localhost:8000.
