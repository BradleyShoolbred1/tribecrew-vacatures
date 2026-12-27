"""Haalt open diensten uit Fleks en zet ze in data/diensten.json. De site toont ze via js/site.js.

Draait elk uur op GitHub (.github/workflows/fleks.yml). Nodig:
  FLEKS_API_KEY  de sleutel van Fleks, als secret in GitHub. Zet hem nooit in een bestand: deze repo is openbaar.
  FLEKS_LIVE     "ja" om echt te publiceren. Zonder dit telt het script alleen.

Op de site komen alleen functie, plaats, datum en tijd. Nooit de opdrachtgever, het adres, namen of notities.
Ook de logs op GitHub zijn openbaar, dus het script print alleen aantallen en veldnamen.
"""
import json
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BESTAND = Path(__file__).resolve().parent.parent / "data" / "diensten.json"
API = "https://api.external.fleks.works/api/v2/jobs/"
PLAATSEN = ("Veghel", "Gemert", "Tilburg", "Zoelen", "Oss")
FUNCTIES = (("Keukenhulp", r"keuken|afwas|spoel"), ("Partycatering", r"cater|runner|opbouw|afbouw"),
            ("Barkeeper", r"\bbar|tapp?er|barista"), ("Bediening", r"bedien|gastvrouw|gastheer|serve"))
MAX = 60


def lokaal(waarde):
    """'2027-01-15' of een tijdstip met tijdzone -> datum in Nederland."""
    s = str(waarde or "")
    if "T" in s and re.search(r"(Z|[+-]\d\d:?\d\d)$", s):
        from zoneinfo import ZoneInfo
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(ZoneInfo("Europe/Amsterdam")).date()
    return date.fromisoformat(s[:10])


def tijd(waarde):
    m = re.match(r"([01]\d|2[0-3]):([0-5]\d)", str(waarde or ""))
    return m.group(0) if m else ""


def functie(job):
    """Zoekt onze eigen functienaam; andere tekst uit Fleks komt nooit op de site."""
    cat = job.get("jobCategory") or job.get("category") or {}
    namen = [cat.get("name") if isinstance(cat, dict) else cat, job.get("functionName"), job.get("functionDescription"), job.get("title")]
    for naam in namen:
        for f, patroon in FUNCTIES:
            if naam and re.search(patroon, str(naam), re.I):
                return f
    return ""


def lijst(antwoord):
    """Fleks beschrijft de vorm van het antwoord niet, dus zoek de lijst met diensten op."""
    if isinstance(antwoord, list):
        return antwoord
    if isinstance(antwoord, dict):
        for k in ("data", "jobs", "items", "results", "rows"):
            if k in antwoord:
                return lijst(antwoord[k])
    raise ValueError("geen lijst met diensten gevonden")


def omzetten(jobs, vandaag):
    uit, over = [], 0
    for j in jobs:
        try:
            dag = lokaal(j.get("startDate"))
        except ValueError:
            over += 1
            continue
        f, begin = functie(j), tijd(j.get("startTime"))
        plaats = next((p for p in PLAATSEN if p.lower() == str(j.get("city") or "").strip().lower()), "")
        dicht = j.get("isFull") or j.get("isTemplate") or j.get("isArchived") or j.get("archivedAt")
        if not (f and plaats and begin) or dag < vandaag or dicht:
            over += 1
            continue
        rij = {"datum": dag.isoformat(), "begin": begin, "eind": tijd(j.get("endTime")), "functie": f, "plaats": plaats}
        if rij not in uit:
            uit.append(rij)
    uit.sort(key=lambda r: (r["datum"], r["begin"], r["functie"]))
    return uit[:MAX], over


def ophalen(sleutel, vandaag=None):
    """Zonder datum: alles wat Fleks geeft, alleen om te tellen in een proef."""
    q = {"limit": 500}
    if vandaag:
        q.update(startDateMin=vandaag.isoformat(), isFull="false", isTemplate="false", isArchived="false")
    q = urlencode(q)
    with urlopen(Request(f"{API}?{q}", headers={"x-api-key": sleutel, "Accept": "application/json"}), timeout=30) as r:
        return json.load(r)


def main():
    sleutel = os.environ.get("FLEKS_API_KEY", "").strip()
    if not sleutel:
        print("Nog geen FLEKS_API_KEY ingesteld. Er is niks veranderd.")
        return 0
    nu = datetime.now(timezone.utc)
    try:
        jobs = lijst(ophalen(sleutel, nu.date()))
    except HTTPError as ex:
        print(f"Fleks gaf foutcode {ex.code}. De oude lijst blijft staan.")
        return 1
    except (URLError, TimeoutError, ValueError) as ex:
        print(f"Ophalen lukte niet ({type(ex).__name__}). De oude lijst blijft staan.")
        return 1
    diensten, over = omzetten(jobs, nu.date())
    print(f"{len(jobs)} diensten uit Fleks, {len(diensten)} voor op de site, {over} overgeslagen.")
    if jobs and not diensten:
        print("Velden in het antwoord:", ", ".join(sorted(jobs[0])))
    if os.environ.get("FLEKS_LIVE", "").strip().lower() != "ja":
        if not jobs:
            try:
                alles = lijst(ophalen(sleutel))
                print(f"Zonder filter: {len(alles)} diensten in Fleks.")
                if alles:
                    print("Velden:", ", ".join(sorted(alles[0])))
            except (HTTPError, URLError, TimeoutError, ValueError) as ex:
                print(f"Tellen zonder filter lukte niet ({type(ex).__name__}).")
        print("Proef: FLEKS_LIVE staat niet op ja, dus er is niks gepubliceerd.")
        return 0
    oud = json.loads(BESTAND.read_text(encoding="utf-8"))
    # hooguit één keer per dag opslaan als er niks verandert, zodat de site ziet dat de koppeling nog werkt
    if oud["diensten"] != diensten or str(oud["bijgewerkt"])[:10] != nu.date().isoformat():
        nieuw = {"bijgewerkt": nu.strftime("%Y-%m-%dT%H:%M:%SZ"), "diensten": diensten}
        BESTAND.write_text(json.dumps(nieuw, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print("data/diensten.json is bijgewerkt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
