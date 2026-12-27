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
from collections import Counter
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


def moment(waarde):
    """Tijdstip met tijdzone -> Nederlandse tijd. Anders None."""
    s = str(waarde or "")
    if "T" in s and re.search(r"(Z|[+-]\d\d:?\d\d)$", s):
        from zoneinfo import ZoneInfo
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(ZoneInfo("Europe/Amsterdam"))
    return None


def lokaal(waarde):
    """'2027-01-15' of een tijdstip met tijdzone -> datum in Nederland."""
    m = moment(waarde)
    return m.date() if m else date.fromisoformat(str(waarde or "")[:10])


def klok(job, los, samen):
    """Fleks zet de tijd in startDate/endDate; een los tijdveld gaat voor als het er is."""
    m = moment(job.get(samen))
    return tijd(job.get(los)) or (m.strftime("%H:%M") if m else "")


def vorm(waarde):
    """Laat alleen de vorm zien, nooit de waarde: 2027-01-15T10:00 -> 9999-99-99A99:99."""
    if isinstance(waarde, dict):
        return "{" + ", ".join(sorted(waarde)) + "}"
    if isinstance(waarde, str):
        return re.sub(r"[A-Za-z]", "A", re.sub(r"\d", "9", waarde))[:30]
    return type(waarde).__name__


def tellen(alles, vandaag):
    """Voor de proef: waarop vallen diensten af? Alleen aantallen."""
    def dag(j):
        try:
            return lokaal(j.get("startDate"))
        except ValueError:
            return None
    dagen = [dag(j) for j in alles]
    print("Vanaf vandaag:", sum(1 for d in dagen if d and d >= vandaag), "| voorbij:", sum(1 for d in dagen if d and d < vandaag),
          "| geen datum:", dagen.count(None))
    for k in ("isFull", "isArchived", "isTemplate"):
        print(f"{k}:", sum(1 for j in alles if j.get(k)))
    print("Plaats bekend:", sum(1 for j in alles if str(j.get("city") or "").strip().lower() in [p.lower() for p in PLAATSEN]),
          "| functie herkend:", sum(1 for j in alles if functie(j)))
    straks = [j for j, d in zip(alles, dagen) if d and d >= vandaag]
    print("Straks: vol", sum(1 for j in straks if j.get("isFull")), "| archief", sum(1 for j in straks if j.get("isArchived")),
          "| open", sum(1 for j in straks if not j.get("isFull") and not j.get("isArchived")),
          "| daarvan plaats en functie bekend", len(omzetten(straks, vandaag)[0]))
    for naam, groep in (("alles", alles), ("straks", straks)):
        for veld in ("startDate", "endDate"):
            print(f"Uren {veld} {naam}, zoals Fleks ze geeft:", dict(sorted(Counter(str(j.get(veld))[11:13] for j in groep).items())))
    for j in alles:
        if isinstance(j.get("jobCategory"), list) and j["jobCategory"]:
            print("Vorm functie:", vorm(j["jobCategory"][0]))
            break
    print("Vormen: startDate", vorm(alles[0].get("startDate")), "| endDate", vorm(alles[0].get("endDate")), "| jobCategory", vorm(alles[0].get("jobCategory")))


def tijd(waarde):
    m = re.match(r"([01]\d|2[0-3]):([0-5]\d)", str(waarde or ""))
    return m.group(0) if m else ""


def functie(job):
    """Zoekt onze eigen functienaam; andere tekst uit Fleks komt nooit op de site."""
    cat = job.get("jobCategory") or job.get("category") or []
    cats = [c.get("name") if isinstance(c, dict) else c for c in (cat if isinstance(cat, list) else [cat])]
    namen = [*cats, job.get("functionName"), job.get("functionDescription"), job.get("title")]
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
        f, begin = functie(j), klok(j, "startTime", "startDate")
        plaats = next((p for p in PLAATSEN if p.lower() == str(j.get("city") or "").strip().lower()), "")
        dicht = j.get("isFull") or j.get("isTemplate") or j.get("isArchived") or j.get("archivedAt")
        if not (f and plaats and begin) or dag < vandaag or dicht:
            over += 1
            continue
        rij = {"datum": dag.isoformat(), "begin": begin, "eind": klok(j, "endTime", "endDate"), "functie": f, "plaats": plaats}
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
        if not jobs and os.environ.get("GITHUB_EVENT_NAME") != "schedule":  # alleen bij een proef met de hand
            try:
                alles = lijst(ophalen(sleutel))
                print(f"Zonder filter: {len(alles)} diensten in Fleks.")
                if alles:
                    tellen(alles, nu.date())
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
