"""Alle tekst en gegevens van de landingspagina's. Pas hier aan, draai daarna `python tools/bouw.py`.

Spelregels: alleen feiten die echt kloppen. Geen reviews, geen namen van opdrachtgevers of locaties
als klant of referentie, geen cijfers die niet al op de site staan, niets over Wtta-toelating of keurmerken.
Regio: we zoeken mensen uit heel Brabant. Oss is alleen de thuisbasis en het adres.

Elke landingspagina heeft dezelfde opbouw:
  kop (foto, h1, lead) -> info (4 kaarten: wat is het, wat doe je, wat krijg je, hoe gaat het)
  -> de vraag die de pagina beantwoordt -> veelgestelde vragen (6 tot 10) -> WhatsApp.
Een vraag is een tuple (vraag, antwoord). Antwoorden mogen links bevatten.
"""

# Projectsleutel van PostHog (phc_..., openbaar). Leeg = de site meet niks.
POSTHOG = ""

GEG = {
    "merk": "TribeCrew",
    "handelsnaam": "TribeCrew, een handelsnaam van Shoolbred Freelance",
    "bedrijf": "Shoolbred Freelance",
    "kvk": "74853589",
    "straat": "Grutto 178",
    "postcode": "5348 VP",
    "plaats": "Oss",
    "provincie": "Noord-Brabant",
    "whatsapp": "06 11 16 81 59",
    "wa": "31611168159",
    "tel": "+31611168159",
    "email": "info@tribecrew.nl",
    "oprichter": "Bradley Shoolbred",
}

# Leeftijd, uurloon, all-in (bruto per uur vanaf 1 januari 2027, zonder vakdiploma)
LOON = [
    ("21 jaar en ouder", "15,29", "17,98"),
    ("20 jaar", "13,38", "15,74"),
    ("19 jaar", "11,47", "13,49"),
    ("18 jaar", "9,56", "11,24"),
    ("17 jaar", "7,65", "9,00"),
]
LOON_MIN, LOON_MAX = 9.00, 17.98  # all-in, voor JobPosting

# ---------------------------------------------------------------- vaste antwoorden (feiten van de site)
Q = {
    "loon": ("Wat verdien ik?", "Dat hangt van je leeftijd af. Met 21 jaar of ouder krijg je €17,98 per uur all-in, met 20 jaar €15,74, met 19 jaar €13,49, met 18 jaar €11,24 en met 17 jaar €9,00. Alle bedragen staan op de pagina <a href=\"/loon/\">loon</a>."),
    "week": ("Wanneer krijg ik mijn loon?", "Elke week. De uren die je deze week werkt, krijg je ook per week uitbetaald. Niet een maand wachten. <a href=\"/staffable/\">Staffable</a>, onze payroller, maakt het over."),
    "allin": ("Wat betekent all-in?", "Je uurloon plus 8% vakantiegeld plus 9,61% voor je vakantie-uren. Dat sparen we niet voor je op, het komt elke week meteen mee met je loon."),
    "erv": ("Heb ik ervaring nodig?", "Nee. We leren het je op de vloer, samen met mensen die het vak kennen. Heb je al ervaring, dan is dat mooi meegenomen."),
    "tijd": ("Wanneer werk ik?", "Vooral op avonden en in het weekend. Jij geeft in onze <a href=\"/fleks/\">planningsapp</a> door wanneer je kunt, wij plannen daaromheen."),
    "start": ("Wanneer kan ik beginnen?", "We zijn begonnen, dus je kunt nu instappen. Vanaf januari 2027 bouwen we het aantal diensten rustig op. Stuur een appje, dan kijken we samen wanneer jij kunt beginnen."),
    "sol": ("Hoe meld ik me aan?", "Stuur een appje met je naam en de functie die je leuk lijkt. Binnen 2 werkdagen bellen of appen we je voor een kort gesprek. Een cv hoeft niet, maar stuur je er een mee, dan maak je meer kans. Hoe het verder gaat, lees je op <a href=\"/solliciteren/\">solliciteren</a>."),
    "groei": ("Kan ik doorgroeien?", "Ja. Je begint als Crew en kunt doorgroeien naar Core Crew, Captain en Chief. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo. Lees meer bij <a href=\"/groeien/\">groeien</a>."),
    "waar": ("Waar werk ik?", "Op festivals, feesten, evenementen en in de horeca in Brabant. Waar precies, hangt af van het werk. We zoeken mensen uit heel Brabant, van Bergen op Zoom tot Helmond en van Den Bosch tot Eindhoven."),
    "leeftijd": ("Vanaf welke leeftijd kan ik bij jullie werken?", "Onze loontabel begint bij 17 jaar. Ben je jonger en wil je toch iets bij ons doen? App ons even, dan kijken we wat kan."),
    "cao": ("Volgt mijn loon de cao?", "Voor 2027 is er nog geen nieuwe Horeca-cao. Tot die er is, verdien je het wettelijk minimumloon dat bij je leeftijd hoort. Komt er een nieuwe cao, dan passen we het loon aan waar dat moet."),
    "id": ("Wanneer vragen jullie om mijn ID of BSN?", "Pas als je echt aan de slag gaat, niet tijdens het solliciteren. Je gegevens zijn dan nodig voor je contract bij <a href=\"/staffable/\">Staffable</a>, onze payroller."),
    "cv": ("Heb ik een cv nodig?", "Het hoeft niet. Je kunt reageren met alleen een appje. Stuur je wel een cv mee, dan maak je meer kans. We gaan voor kwaliteit, en met een cv zien we sneller wat je al gedaan hebt en waar je goed past. Heb je nog niet gewerkt? Zet er dan je opleiding op en wat je naast school doet, zoals sport of vrijwilligerswerk."),
    "jong": ("Ik ben jonger dan 18. Waar moet ik op letten?", "Voor jongeren onder de 18 gelden wettelijke regels over hoe laat en hoe lang je mag werken en wat voor werk je mag doen. Daar houden we rekening mee als we je inplannen. Ben je 17? Dan kun je ook gewoon achter de bar."),
    "nieuw": ("Jullie zijn nieuw. Wat betekent dat voor mij?", "Dat je er vanaf het begin bij bent. Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt. Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien."),
    "contact": ("Hoe bereik ik jullie?", "Via WhatsApp op 06 11 16 81 59 of per mail op info@tribecrew.nl. Je appt met iemand die gewoon terugappt."),
    "uitleg": ("Krijg ik uitleg voordat ik begin?", "Ja. Voor je eerste dienst weet je waar je moet zijn, hoe laat en wat je gaat doen, en je hebt een vast aanspreekpunt. Op de vloer werk je met mensen die het vak kennen."),
    "reactie": ("Hoe snel krijg ik antwoord?", "Binnen 2 werkdagen. We bellen of appen je voor een kort gesprek."),
    "reis": ("Krijg ik reiskosten?", "Ja, €0,23 per kilometer."),
    "kleding": ("Wat trek ik aan?", "Een zwarte broek en een zwart T-shirt. Zo kom je naar elke dienst."),
    "min": ("Hoeveel moet ik werken?", "Minimaal één dag per week. Welke dag dat is, hangt af van wanneer jij kunt. Je geeft het door in de app, wij plannen daaromheen."),
    "afmeld": ("Kan ik me afmelden voor een dienst?", "Ja, tot 48 uur voordat je dienst begint. Ben je ziek, dan laat je het ons meteen weten, ook als dat later is."),
    "buddy": ("Krijg ik hulp bij mijn eerste dienst?", "Heb je nog weinig ervaring, dan krijg je bij je eerste dienst een buddy. Die laat je zien hoe het werkt en beantwoordt je vragen. Heb je al ervaring, dan kijken we samen wat je nodig hebt."),
    "brabant": ("Moet ik in een bepaalde plaats wonen?", "Nee. We zoeken mensen uit heel Brabant. Bij het kennismaken bespreken we wanneer je kunt en wat je wilt doen."),
}


def q(*keys):
    return [Q[k] for k in keys]


KRIJG = "Een vast uurloon per leeftijd, tot €17,98 per uur vanaf 21 jaar, inclusief vakantiegeld en vakantie-uren. Elke week op je rekening. Daarbij uitleg voor je eerste dienst, een vast aanspreekpunt en vaste collega's."
HOE = "Je appt ons, we bellen of appen binnen 2 werkdagen terug en maken kennis. Daarna plannen we je in op momenten dat jij kunt, meestal op avonden en in het weekend. Je begint als Crew en leert het vak op de vloer."

AFSPRAKEN = [
    ("Antwoord binnen 2 werkdagen", "Stuur je een appje, dan bellen of appen we je binnen 2 werkdagen."),
    ("Minimaal 1 dag per week", "Jij geeft door wanneer je kunt, wij plannen daaromheen."),
    ("€0,23 per kilometer", "Dat krijg je aan reiskosten."),
    ("Zwarte broek, zwart T-shirt", "Zo kom je naar elke dienst."),
    ("Een buddy om te beginnen", "Heb je nog weinig ervaring, dan loopt er bij je eerste dienst iemand met je mee."),
    ("Afmelden tot 48 uur vooraf", "Ben je ziek, dan laat je het ons meteen weten."),
]

# ---------------------------------------------------------------- groeipad en stappen
LEVELS = [
    ("crew", "Crew", "Je eerste diensten. Je leert hoe een bar, een zaal of een festivalterrein draait en wat er van je verwacht wordt.",
     "Iedereen begint hier, met of zonder ervaring. Je draait mee met mensen die het vak kennen en leert de plekken, de gewoontes en je collega's kennen. Vragen stellen hoort erbij."),
    ("core-crew", "Core Crew", "Je bent een vaste kracht. Je kent de plekken en de collega's, je pakt zelf dingen op en helpt nieuwe mensen op weg.",
     "Je hoeft niet meer te vragen wat er moet gebeuren, je ziet het. Nieuwe mensen kijken naar jou en jij laat ze zien hoe we het doen."),
    ("captain", "Captain", "Je stuurt een klein team aan op de vloer. Jij verdeelt de taken, houdt het overzicht en zorgt dat je team lekker draait.",
     "Je staat nog steeds zelf mee te werken, maar je kijkt verder dan je eigen plek. Waar loopt het vast, wie heeft hulp nodig, wie kan even pauze nemen."),
    ("chief", "Chief", "Jij bent de regiomanager. Je bent verantwoordelijk voor de crew en de evenementen in jouw regio, en je werkt elke week zelf mee op de vloer.",
     "Jij zorgt dat het in jouw regio goed loopt, en de crew en de Captains kunnen bij jou terecht. Je blijft wel met je voeten op de vloer: minimaal één à twee keer per week draai je zelf mee, en bij grote evenementen ben je er zeker bij."),
]

STAPPEN = [
    ("App ons", "Stuur een berichtje met je naam en de functie die je leuk vindt.",
     "Tik op Meld je aan en vul het formulier in. Je bericht staat dan klaar in WhatsApp, je hoeft het alleen nog te versturen. Heb je een cv? Stuur die meteen mee, dan maak je meer kans. Weet je nog niet welke functie? Zeg dat gewoon, dan kijken we samen."),
    ("Even bellen", "Binnen 2 werkdagen bellen of appen we je voor een kort gesprek. Gewoon kennismaken, geen examen.",
     "We willen vooral weten wie je bent en wat je zoekt. Heb je een cv meegestuurd, dan nemen we die erbij. Ervaring is mooi meegenomen, maar geen voorwaarde."),
    ("Kennismaken", "We bespreken wanneer je kunt, wat je wilt doen en wat je verdient. Klikt het, dan krijg je een uitnodiging voor Fleks en Staffable.",
     "Je hoort wat je per uur verdient (dat hangt van je leeftijd af) en we spreken af wanneer je beschikbaar bent. Ben je aangenomen, dan maak je een account in <a href=\"/fleks/\">Fleks</a> om op diensten te reageren en geef je je gegevens door aan <a href=\"/staffable/\">Staffable</a> voor je contract en loon. Pas dan hebben we je ID en BSN nodig. Is alles binnen, dan kun je aan het werk."),
    ("Aan de slag", "Je krijgt uitleg voor je eerste dienst en een vast aanspreekpunt. Je uren krijg je elke week uitbetaald.",
     "Voor je eerste dienst weet je waar je moet zijn, hoe laat en wat je gaat doen. Heb je vragen, dan app je met ons. De uren die je werkt, staan elke week op je rekening."),
]

# ---------------------------------------------------------------- vacatures
VAC = [
    {
        "slug": "bediening", "wa_h2": "Zin in de bediening?", "f": "Bediening", "functie": "Medewerker bediening",
        "img": "bediening.webp", "alt": "Lachende medewerker bediening met een dienblad wijn bij een diner", "tag": "Horeca en evenementen",
        "kort": "Gasten ontvangen, serveren en de zaal op orde houden.",
        "title": "Vacature medewerker bediening in Brabant | TribeCrew",
        "desc": "Bijbaan in de bediening op evenementen en in de horeca in heel Brabant. Ervaring niet nodig, tot €17,98 per uur all-in en elke week uitbetaald.",
        "h1": "Medewerker bediening",
        "lead": "Je ontvangt gasten, brengt drankjes en eten rond en houdt de zaal op orde. Op een feest, bij een diner of gewoon in een drukke zaak.",
        "info_h2": "Alles over de bediening",
        "info": [
            ("Wat is het?", "In de bediening ben je het eerste gezicht dat de gast ziet. Je zorgt dat mensen zich welkom voelen, dat ze krijgen wat ze besteld hebben en dat de zaal er netjes bij staat."),
            ("Wat doe je?", "Je zet tafels klaar, neemt bestellingen op, serveert en ruimt weer af. Bij een evenement kan het ook zijn dat je rondgaat met een dienblad vol drankjes of hapjes. Aan het eind reken je af met pin of kassa."),
            ("Wat krijg je?", KRIJG),
            ("Hoe gaat het?", HOE),
        ],
        "taken": ["Gasten ontvangen en een plek geven", "Drankjes en gerechten serveren", "Tafels afruimen en de zaal netjes houden", "Afrekenen met pin of kassa"],
        "jij": ["Je bent gastvrij en houdt overzicht als het druk wordt", "Ervaring is mooi meegenomen, maar we leren het je ook"],
        "vraag": ("Kun je zonder ervaring in de bediening werken?", [
            "Ja. Hoe je een dienblad draagt, hoe je afrekent en wat je doet als het ineens druk wordt, leer je in je eerste diensten. Je werkt samen met mensen die het vak kennen en die je laten zien hoe we het doen.",
            "Wat wel helpt: je bent gastvrij en je houdt overzicht als het druk wordt. Heb je al eens in de bediening gestaan? Dan is dat mooi meegenomen en zetten we je daar ook graag op in.",
        ]),
        "faq": [
            ("Wat doe je precies in de bediening?", "Gasten ontvangen en een plek geven, drankjes en gerechten serveren, tafels afruimen, de zaal netjes houden en afrekenen met pin of kassa."),
            ("Werk ik ook op evenementen?", "Ja. Bediening is er in de horeca en op evenementen. Op een evenement kan het zijn dat je rondgaat met een dienblad vol drankjes of hapjes."),
            ("Moet ik kunnen afrekenen?", "Afrekenen met pin of kassa hoort erbij. Hoe dat werkt, leggen we je uit."),
        ] + q("erv", "loon", "waar", "week", "tijd", "cv", "start", "groei"),
        "extra": None,
    },
    {
        "slug": "bar", "wa_h2": "Zin om achter de bar te staan?", "f": "Barkeeper", "functie": "Barkeeper",
        "img": "bar.webp", "alt": "Lachende barkeeper geeft een biertje aan op een festival, terwijl drie collega's meewerken achter de bar", "tag": "Festivals en horeca",
        "kort": "Tappen, drankjes maken en snel afrekenen.",
        "title": "Vacature barkeeper in Brabant: horeca en festivals | TribeCrew",
        "desc": "Achter de bar op festivals, feesten en in de horeca in heel Brabant. Vanaf 17 jaar, ervaring niet nodig. Tot €17,98 per uur all-in, elke week betaald.",
        "h1": "Barkeeper",
        "lead": "Tappen, drankjes maken en afrekenen, zo snel en vriendelijk dat de rij blijft doorlopen. Op festivals, feesten en in de horeca.",
        "info_h2": "Alles over werken achter de bar",
        "info": [
            ("Wat is het?", "Achter de bar draait alles om tempo en overzicht. Jij zorgt dat iedereen snel zijn drankje heeft, ook als het drie rijen dik staat."),
            ("Wat doe je?", "Je tapt bier, schenkt fris en wijn, maakt drankjes en rekent af. Tussendoor hou je de bar schoon en de koeling gevuld, zodat je niet misgrijpt als het vol staat."),
            ("Wat krijg je?", KRIJG + " Ben je 17? Dan kun je ook gewoon achter de bar."),
            ("Hoe gaat het?", HOE + " Tappen leer je in je eerste diensten."),
        ],
        "taken": ["Bier tappen en drankjes maken", "Snel en vriendelijk afrekenen", "Bar en koeling op peil houden", "Leeftijd checken bij twijfel (NIX18)"],
        "jij": ["Barervaring is mooi meegenomen; tappen leer je bij ons snel", "Je houdt het hoofd koel als het drie rijen dik staat"],
        "vraag": ("Kun je zonder ervaring achter de bar?", [
            "Ja. Tappen leer je bij ons snel. Barervaring is mooi meegenomen, maar geen voorwaarde. Je draait je eerste diensten mee met mensen die het vak kennen.",
            "Wat je wel moet weten: twijfel je over iemands leeftijd, dan vraag je om een ID. Geen 18, geen alcohol (NIX18). Dat leggen we je allemaal uit voordat je begint.",
        ]),
        "faq": [
            ("Vanaf welke leeftijd mag ik achter de bar?", "Vanaf 17 jaar. Voordat je begint, leggen we je uit waar je op moet letten, zoals NIX18."),
            ("Is een barkeeper hetzelfde als een barmedewerker?", "Ja. De officiële naam is barkeeper, in de praktijk zegt bijna iedereen barmedewerker. Het werk is hetzelfde."),
            ("Moet ik cocktails kunnen maken?", "Nee. Je tapt bier, schenkt fris en wijn en maakt drankjes. Wat je moet kunnen, leren we je."),
            ("Wat is NIX18?", "Geen 18, geen alcohol. Twijfel je over iemands leeftijd, dan vraag je om een ID. Dat leggen we je uit voordat je begint."),
            ("Wat als het heel druk wordt?", "Dan hou je het hoofd koel en help je elkaar. Staat de bar vol, dan springt er iemand bij. Niemand staat er alleen voor."),
        ] + q("loon", "waar", "week", "tijd", "cv", "start"),
        "extra": ("Vanaf 17", "Ben je 17? Dan kun je ook gewoon achter de bar"),
    },
    {
        "slug": "partycatering", "wa_h2": "Zin in partycatering?", "f": "Partycatering", "functie": "Medewerker partycatering",
        "img": "runner.webp", "alt": "Twee crewleden op een festival: de een stapelt bekers, de ander draagt een krat drinken", "tag": "Feesten en festivals",
        "kort": "Opbouwen, aanvullen en zorgen dat alles klaarstaat.",
        "title": "Vacature medewerker partycatering in Brabant | TribeCrew",
        "desc": "Opbouwen, aanvullen en afruimen op feesten, festivals en evenementen in heel Brabant. Ervaring niet nodig, loon elke week uitbetaald.",
        "h1": "Medewerker partycatering",
        "lead": "Jij zet het feest klaar en houdt het draaiend. Je bouwt mee op, vult de bar en de buffetten aan en ruimt na afloop weer af.",
        "info_h2": "Alles over partycatering",
        "info": [
            ("Wat is het?", "Partycatering is eten en drinken verzorgen op feesten, festivals en evenementen. Jij zorgt dat glazen, voorraad en materiaal op de goede plek staan, zodat de bar, de keuken en de bediening door kunnen."),
            ("Wat doe je?", "Voor de gasten er zijn, laad je spullen uit, zet je tafels neer en richt je de bar in. Tijdens het feest breng je drankjes, eten en schone glazen waar ze nodig zijn. Na afloop help je met afruimen en afbouwen."),
            ("Wat krijg je?", KRIJG),
            ("Hoe gaat het?", HOE + " Je hoeft niks te kunnen behalve aanpakken."),
        ],
        "taken": ["Helpen bij opbouw en afbouw", "Tafels dekken en de bar inrichten", "Glazen, drank en eten aanvullen", "Afruimen en schoonhouden"],
        "jij": ["Je steekt de handen uit de mouwen, ook bij tillen en sjouwen", "Je ziet zelf wat er moet gebeuren"],
        "vraag": ("Wat doet een medewerker partycatering?", [
            "Je bent er van de opbouw tot het opruimen. Raken de glazen op bij de bar, moet er voorraad uit de opslag of is het buffet bijna leeg? Dan ben jij er al. Op festivals noemen ze dat vaak een runner.",
            "Er wordt flink gelopen, getild en gesjouwd, dus fijn als je daar zin in hebt. Ervaring heb je niet nodig. Na een paar diensten weet je precies waar alles ligt.",
        ]),
        "faq": [
            ("Is dit hetzelfde als runner?", "Ja, op festivals heet dit werk vaak runner. Je loopt met glazen, drank en eten tussen de opslag, de keuken en de bar. De officiële naam is medewerker partycatering."),
            ("Wat is het verschil met de bediening?", "In de bediening ben je vooral bij de gasten: bestellingen opnemen, serveren en afrekenen. In de partycatering zorg je dat alles klaarstaat en aangevuld blijft."),
            ("Is het zwaar werk?", "Er wordt flink gelopen, getild en gesjouwd. Fijn als je daar zin in hebt en de handen uit de mouwen steekt."),
            ("Help ik ook bij opbouw en afbouw?", "Ja. Je helpt bij de opbouw voordat de gasten er zijn en na afloop bij afbouwen en opruimen."),
        ] + q("erv", "loon", "waar", "week", "tijd", "cv", "groei"),
        "extra": None,
    },
    {
        "slug": "keukenhulp", "wa_h2": "Zin om in de keuken te helpen?", "f": "Keukenhulp", "functie": "Keukenhulp",
        "img": "keuken.webp", "alt": "Twee keukenhulpen beleggen broodjes in een cateringkeuken", "tag": "Catering en evenementen",
        "kort": "Voorbereiden, afwas en helpen bij de uitgifte.",
        "title": "Vacature keukenhulp in Brabant: catering en events | TribeCrew",
        "desc": "Keukenhulp bij catering en evenementen in Brabant: voorbereiden, afwas en uitgifte. Geen ervaring nodig, tot €17,98 per uur all-in, wekelijks betaald.",
        "h1": "Keukenhulp",
        "lead": "Achter de schermen zorg jij dat de keuken blijft draaien. Je helpt met voorbereiden, houdt de afwas bij en helpt bij de uitgifte.",
        "info_h2": "Alles over werken als keukenhulp",
        "info": [
            ("Wat is het?", "Als keukenhulp doe je het werk waar een goede dienst op draait. Bij catering en evenementen zorg jij achter de schermen dat de keuken door kan."),
            ("Wat doe je?", "Groenten snijden, borden klaarzetten, de spoelkeuken bijhouden en alles schoon achterlaten. Bij de uitgifte help je om de borden op tijd de zaal in te krijgen."),
            ("Wat krijg je?", KRIJG),
            ("Hoe gaat het?", HOE + " Waar je op moet letten met hygiëne, leggen we je uit."),
        ],
        "taken": ["Helpen met eenvoudige voorbereiding", "Afwas en spoelkeuken draaiend houden", "Keuken en werkplek schoonhouden", "Helpen bij de uitgifte"],
        "jij": ["Keukenervaring is fijn, maar we leggen je alles uit", "Je werkt netjes en hygiënisch, ook als het druk is"],
        "vraag": ("Moet je kunnen koken om keukenhulp te worden?", [
            "Nee. Als keukenhulp help je met eenvoudige voorbereiding, hou je de afwas bij en help je bij de uitgifte. Het koken zelf hoort niet bij je taken als keukenhulp.",
            "Keukenervaring is fijn, maar niet nodig. We leggen je uit hoe het werkt en waar je op moet letten. Netjes en hygiënisch werken is het belangrijkste, ook als het druk is.",
        ]),
        "faq": [
            ("Wat doe je in de spoelkeuken?", "Je houdt de afwas bij, zodat er altijd schone borden, glazen en pannen klaarstaan."),
            ("Waar let je op met hygiëne?", "Netjes en schoon werken, ook als het druk is. Wat er precies belangrijk is, leggen we je uit voordat je begint."),
            ("Help ik ook bij de uitgifte?", "Ja. Bij de uitgifte help je om de borden op tijd de zaal in te krijgen."),
        ] + q("erv", "loon", "waar", "week", "tijd", "cv", "start"),
        "extra": None,
    },
]

VACATURES = {
    "img": "crew.webp", "alt": "Medewerker met een dienblad vol glazen",
    "title": "Vacatures horeca en evenementen in Brabant | TribeCrew",
    "desc": "Vier vacatures in heel Brabant: medewerker bediening, barkeeper, medewerker partycatering en keukenhulp. Ervaring niet nodig, elke week uitbetaald.",
    "h1": "Horecavacatures in Brabant",
    "lead": "Medewerker bediening, barkeeper, medewerker partycatering of keukenhulp. Je hebt geen ervaring nodig, je ziet vooraf wat je verdient en je krijgt het elke week uitbetaald.",
    "info_h2": "Werken bij TribeCrew",
    "info": [
        ("Wat is het?", "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca. We zijn begonnen en zoeken mensen uit heel Brabant voor vier functies."),
        ("Wat doe je?", "Dat hangt af van je plek: gasten bedienen, achter de bar staan, een feest opbouwen en aanvullen, of helpen in de keuken. Je werkt vooral op avonden en in het weekend."),
        ("Wat krijg je?", KRIJG),
        ("Hoe gaat het?", "Tik op Meld je aan en vul in wat je leuk lijkt. Je bericht staat dan klaar in WhatsApp, je hoeft het alleen nog te versturen. Daarna bellen we je voor een kort gesprek."),
    ],
    "vraag": ("Welke vacature past bij jou?", [
        "Hou je van contact met gasten, dan past de bediening. Hou je van tempo en staat de rij je niet in de weg, kies dan de bar. Ben je graag bezig en steek je de handen uit de mouwen, dan is partycatering iets voor jou. Liever achter de schermen? Dan is keukenhulp je plek.",
        "Weet je het nog niet? Zeg dat gewoon in je appje. Bij het kennismaken bespreken we wat je wilt doen en kijken we samen.",
    ]),
    "faq": [
        ("Ik zoek werk als runner, barmedewerker of afwasser. Waar moet ik zijn?", "Runner valt bij ons onder <a href=\"/vacatures/partycatering/\">partycatering</a>, barmedewerker is <a href=\"/vacatures/bar/\">barkeeper</a> en de afwas hoort bij <a href=\"/vacatures/keukenhulp/\">keukenhulp</a>. We gebruiken de officiële functienamen uit de horeca, dan weet je precies waar je op solliciteert."),
        ("Kan ik allround medewerker worden?", "Als allround medewerker help je ook collega's op weg, dus daar begin je niet mee. Je start in een van de vier functies en van daaruit kun je <a href=\"/groeien/\">doorgroeien</a>."),
        ("Kan ik meer dan één functie doen?", "Zeg in je appje gewoon wat je allemaal leuk lijkt. Bij het kennismaken bespreken we wat je wilt doen."),
    ] + q("erv", "loon", "reis", "min", "waar", "week", "tijd", "leeftijd", "start", "sol"),
}

# ---------------------------------------------------------------- doelgroepen
DOELGROEPEN = [
    {
        "slug": "bijbaan", "nr": "Je zit op school", "kaarttitel": "Een bijbaan die past",
        "kaarttekst": "Werk op avonden en in het weekend, naast je studie of school. Jij geeft door wanneer je kunt, wij plannen daaromheen.",
        "img": "terras.webp", "alt": "Lachende medewerker bediening met een dienblad vol drankjes op een festivalterras",
        "title": "Bijbaan in de horeca voor scholieren in Brabant | TribeCrew",
        "desc": "Bijbaan naast school of studie? Werk op avonden en in het weekend bij TribeCrew, in heel Brabant. Geen ervaring nodig, elke week je loon.",
        "eb": "Voor scholieren en studenten", "h1": "Horecabijbaan naast school",
        "lead": "Je zit op school of je studeert en je wilt er wat bij verdienen. Bij TribeCrew werk je op avonden en in het weekend, op momenten dat het jou uitkomt.",
        "info_h2": "Een bijbaan bij TribeCrew",
        "info": [
            ("Wat is het?", "Een bijbaan in de horeca en op evenementen, naast school of je studie. Op festivals, feesten, evenementen en in de horeca in Brabant."),
            ("Wat doe je?", "Je kiest wat je leuk lijkt: bediening, bar, partycatering of keukenhulp. Ben je 17? Dan kun je ook gewoon achter de bar."),
            ("Wat krijg je?", "Een uurloon dat van je leeftijd afhangt: €9,00 per uur all-in met 17 jaar, €11,24 met 18 en €13,49 met 19. Elke week op je rekening."),
            ("Hoe gaat het?", "Jij geeft door wanneer je kunt, wij plannen daaromheen. Heb je een toetsweek of een drukke periode op school? Dan geef je dat gewoon door."),
        ],
        "vraag": ("Kun je als scholier zonder ervaring een bijbaan in de horeca krijgen?", [
            "Ja. Ervaring heb je niet nodig. We leren je wat je moet weten en je werkt samen met mensen die het vak kennen. Na een paar diensten weet je precies hoe het loopt.",
            "Ben je jonger dan 18? Dan gelden er wettelijke regels over hoe laat en hoe lang je mag werken en wat voor werk je mag doen. Daar houden we rekening mee als we je inplannen.",
        ]),
        "faq": [
            ("Wat verdien ik als scholier?", "Dat hangt van je leeftijd af. Met 17 jaar krijg je €9,00 per uur all-in, met 18 jaar €11,24 en met 19 jaar €13,49. All-in betekent inclusief vakantiegeld en vakantie-uren. Alle bedragen staan op de pagina <a href=\"/loon/\">loon</a>."),
            ("Hoeveel moet ik werken?", "Minimaal één dag per week. Jij geeft door wanneer je kunt, wij plannen daaromheen. Zo past het naast school of je studie."),
            ("Kan ik in een toetsweek minder werken?", "Ja. Geef het op tijd door, dan houden we daar rekening mee in de planning."),
        ] + q("erv", "week", "reis", "jong", "leeftijd", "cv", "sol"),
    },
    {
        "slug": "tussenjaar", "nr": "Je hebt een tussenjaar", "kaarttitel": "Veel draaien, goed verdienen",
        "kaarttekst": "Pak zoveel diensten als je wilt, spaar voor je reis of je studie en doe ondertussen ervaring op waar je later nog wat aan hebt.",
        "img": "tussenjaar.webp", "alt": "Lachende medewerker zet een drankje neer bij gasten op een zonnig terras",
        "title": "Werken in je tussenjaar: horeca en festivals | TribeCrew",
        "desc": "Tussenjaar en zin om veel te werken? Bij TribeCrew pak je zoveel diensten als je wilt, in heel Brabant, tot €17,98 all-in per uur, elke week uitbetaald.",
        "eb": "Voor je tussenjaar", "h1": "Werken in je tussenjaar",
        "lead": "Een jaar tussen school en studie, of gewoon een jaar om te werken en te sparen. Pak zoveel diensten als je wilt en zie je spaarrekening elke week groeien.",
        "info_h2": "Je tussenjaar bij TribeCrew",
        "info": [
            ("Wat is het?", "Een jaar werken op festivals, feesten, evenementen en in de horeca, met een vaste crew. Je pakt zoveel diensten als je wilt."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Je kiest wat je leuk vindt en je leert het vak op de vloer."),
            ("Wat krijg je?", "Met 21 jaar of ouder €17,98 per uur all-in. Je vakantiegeld en vakantie-uren krijg je elke week meteen mee, dus je ziet precies wat je hebt verdiend."),
            ("Hoe gaat het?", "Je appt ons, we bellen terug en maken kennis. Je geeft door wanneer je kunt, wij plannen daaromheen."),
        ],
        "vraag": ("Kun je in je tussenjaar veel werken en sparen?", [
            "Je pakt zoveel diensten als je wilt. Hoeveel dat er worden, hangt af van wat er te doen is. TribeCrew is net begonnen en we bouwen het werk samen met de crew op.",
            "Wat je verdient, krijg je elke week, inclusief je vakantiegeld en vakantie-uren. Dat sparen we niet voor je op, het komt meteen mee. Zo groeit je spaarrekening elke week.",
        ]),
        "faq": [
            ("Kan ik veel diensten draaien?", "Je pakt zoveel diensten als je wilt. Hoeveel dat er worden, hangt af van wat er te doen is. We zijn net begonnen en bouwen het werk samen met de crew op."),
            ("Krijg ik vakantiegeld?", "Ja, en niet pas in mei. Je 8% vakantiegeld en je vakantie-uren krijg je elke week meteen mee uitbetaald. Daarom noemen we het all-in bedrag."),
            ("Wat heb ik er later aan?", "Werken in een team, overzicht houden als het druk wordt en omgaan met gasten. Dat leer je op de vloer, en dat neem je mee naar je studie of je volgende baan."),
        ] + q("loon", "week", "erv", "groei", "start"),
    },
    {
        "slug": "horecaliefhebbers", "nr": "Je bent gek op horeca", "kaarttitel": "Doorgroeien in het vak",
        "kaarttekst": "Hou je van de sfeer, de drukte en het team? Dan kun je bij ons doorgroeien van Crew naar Captain of zelfs Chief.",
        "img": "bar.webp", "alt": "Lachende barkeeper geeft een biertje aan op een festival, terwijl drie collega's meewerken achter de bar",
        "title": "Werken in de horeca in Brabant en doorgroeien | TribeCrew",
        "desc": "Gek op horeca? Bij TribeCrew werk je in een vaste crew op festivals, evenementen en in de horeca in Brabant en groei je door van Crew tot Chief.",
        "eb": "Voor horecaliefhebbers", "h1": "Horeca is je ding",
        "lead": "Hou je van de sfeer, de drukte en het team? Dan zit je bij TribeCrew goed. Je werkt met vaste gezichten en je kunt doorgroeien van Crew tot Chief.",
        "info_h2": "Horeca als vak",
        "info": [
            ("Wat is het?", "Een crew van mensen die van horeca houden en elkaar kennen. Op festivals, feesten, evenementen en in de horeca in Brabant."),
            ("Wat doe je?", "Heb je al eens achter de bar gestaan of in de bediening gewerkt? Dan zetten we je daar ook graag op in. En je helpt nieuwe mensen op weg."),
            ("Wat krijg je?", "Je loon elke week uitbetaald, een vaste groep collega's en een groeipad van Crew naar Core Crew, Captain en Chief."),
            ("Hoe gaat het?", "Iedereen begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo."),
        ],
        "vraag": ("Kun je bij TribeCrew doorgroeien in de horeca?", [
            "Ja. Je begint als Crew. Daarna word je Core Crew: een vaste kracht die nieuwe mensen op weg helpt. Als Captain stuur je een klein team aan op de vloer, en als Chief ben je regiomanager en verantwoordelijk voor een hele regio. Ook dan sta je nog elke week zelf op de vloer.",
            "Bij TribeCrew staat de baas zelf ook op de vloer. Oprichter Bradley doet dit werk al sinds 2019 en draait nog steeds mee. Je werkt dus met mensen die weten hoe een drukke dienst voelt.",
        ]),
        "faq": [
            ("Begin ik met ervaring ook als Crew?", "Ja, iedereen begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo. Met ervaring zetten we je graag in op de plek waar je die hebt."),
            ("Hoe ziet het groeipad eruit?", "Crew, Core Crew, Captain en Chief. Op de pagina <a href=\"/groeien/\">groeien</a> lees je wat elk level inhoudt."),
            ("Werk ik met vaste collega's?", "Dat is wel de bedoeling. We bouwen een vaste groep, zodat je vaker met dezelfde collega's werkt, de plekken kent en weet wat je aan elkaar hebt."),
            ("Wie zit er achter TribeCrew?", "Bradley Shoolbred. Zelf ook een horecaliefhebber, die nog altijd meedraait op de vloer. Op <a href=\"/over-tribecrew/\">over ons</a> lees je zijn verhaal."),
        ] + q("cao", "loon", "week", "nieuw"),
    },
]

# ---------------------------------------------------------------- losse pagina's
LOONPAGINA = {
    "img": "crew.webp", "alt": "Medewerker met een dienblad vol glazen",
    "title": "Horeca loon 2027 per leeftijd: wat verdien je? | TribeCrew",
    "desc": "Wat verdien je bij TribeCrew? Bekijk het uurloon per leeftijd, tot €17,98 all-in per uur en elke week uitbetaald.",
    "h1": "Wat verdien je in de horeca?",
    "lead": "Geen verrassingen: je ziet hier per leeftijd wat je per uur krijgt. Vakantiegeld en vakantie-uren krijg je meteen mee, en je krijgt alles elke week uitbetaald.",
    "info_h2": "Zo zit je loon in elkaar",
    "info": [
        ("Wat is het?", "Een vast bedrag per uur dat van je leeftijd afhangt. Je verdient het wettelijk minimumloon dat bij je leeftijd hoort."),
        ("Wat krijg je?", "Een uurloon plus 8% vakantiegeld plus 9,61% voor je vakantie-uren. Samen is dat het all-in bedrag in de tabel."),
        ("Wanneer krijg je het?", "Elke week. De uren die je deze week werkt, krijg je ook per week uitbetaald. Niet een maand wachten."),
        ("Hoe gaat het verder?", "Stijgt het minimumloon, dan stijgt jouw loon mee. Voor 2027 is er nog geen nieuwe Horeca-cao. Komt die er, dan passen we het loon aan waar dat moet."),
    ],
    "vraag": ("Hoeveel verdien je per uur bij TribeCrew?", [
        "Met 21 jaar of ouder verdien je €15,29 per uur. Daar komt 8% vakantiegeld bij en 9,61% voor je vakantie-uren. Samen is dat €17,98 per uur all-in.",
        "Ben je jonger, dan hangt het af van je leeftijd: €15,74 met 20 jaar, €13,49 met 19, €11,24 met 18 en €9,00 met 17, steeds all-in. Bij de meeste werkgevers spaar je vakantiegeld op en krijg je het één keer per jaar. Bij ons zit het gewoon elke week in je loon.",
    ]),
    "faq": [
        ("Krijg ik vakantiegeld in mei?", "Nee, je krijgt het elke week meteen mee. Daarom staat in de tabel het all-in bedrag."),
        ("Zijn dit bruto bedragen?", "Ja. Het zijn bruto bedragen per uur, vanaf 1 januari 2027, voor werk zonder vakdiploma."),
        ("Waarom hangt mijn loon van mijn leeftijd af?", "Zo werkt het wettelijk minimumloon in Nederland: tot je 21e loopt het per jaar op."),
        ("Volgt mijn loon de Horeca-cao?", "Stijgt het minimumloon, dan stijgt jouw loon mee. Voor 2027 is er nog geen nieuwe Horeca-cao. Komt die er, dan passen we het loon aan waar dat moet."),
        ("Krijg ik toeslagen?", "Welke afspraken voor jou gelden, bespreken we bij het kennismaken. Ze staan ook in je contract, dus je weet het voordat je begint."),
    ] + q("allin", "week", "reis", "leeftijd"),
}

FLEKSPAGINA = {
    "img": "runner.webp", "alt": "Twee crewleden op een festival: de een stapelt bekers, de ander draagt een krat drinken",
    "title": "Fleks: de planningsapp van TribeCrew | Zo werkt het",
    "desc": "Bij TribeCrew regel je je diensten in de Fleks-app: beschikbaarheid doorgeven, diensten kiezen, inchecken en je uren bijhouden. Zo werkt het.",
    "h1": "Je planning op zak",
    "lead": "Bij TribeCrew plannen we met Fleks. In die app geef je door wanneer je kunt, kies je je diensten en houd je je uren bij. Hier lees je stap voor stap hoe dat gaat.",
    "stappen": [
        ("Geef door wanneer je kunt", "Je zet in de app op welke dagen je kunt werken. Heb je tentamens of ga je op vakantie? Dan geef je dat ook door, en plannen we je niet in."),
        ("Kies een dienst", "Bij Open jobs staan de diensten die nog open zijn. Je ziet de plek, de datum, de tijd en wat je gaat doen. Lijkt het je wat? Dan meld je je aan. Je kunt er een opmerking bij zetten."),
        ("Je wordt ingepland", "Wij kijken wie er het beste past en plannen je in. Je krijgt daar een melding van. Pas als je bent ingepland, is de dienst van jou."),
        ("Bereid je voor", "Bij je dienst staat wat je moet weten: het adres, hoe laat je er moet zijn, wat je aandoet en bij wie je je meldt."),
        ("Check in en uit", "Ben je er? Dan check je in met je telefoon. Aan het eind check je weer uit. Zo staan je tijden meteen goed."),
        ("Je uren worden nagekeken", "We kijken je uren na en geven ze door aan <a href=\"/staffable/\">Staffable</a>, dat je loon betaalt. Klopt er iets niet? Laat het weten, dan passen we het aan."),
    ],
    "knoppen": [
        ("Open jobs", "Alle diensten waar nog plek is. Hier meld je je aan."),
        ("Mijn jobs", "De diensten waar jij voor bent ingepland of je voor hebt aangemeld."),
        ("Agenda", "Je dagen op een rij, zodat je ziet wanneer je werkt."),
        ("Notificaties", "Je meldingen, bijvoorbeeld over een nieuwe dienst of een andere tijd."),
        ("Meer", "Al het andere, zoals je eigen gegevens."),
    ],
    "vraag": ("Moet je zelf je diensten kiezen of word je ingepland?", [
        "Allebei een beetje. Jij geeft door wanneer je kunt en meldt je aan voor diensten die je leuk vindt. Wij maken daar een planning van en zorgen dat er een goed team staat.",
        "Je hoeft dus niet elke week op dezelfde dagen te werken. Heb je een drukke maand op school, dan geef je minder dagen door. Heb je juist veel tijd, dan kun je je voor meer diensten aanmelden.",
        "Sta je eenmaal ingepland, dan rekenen we op je. Je collega's doen dat ook.",
    ]),
    "faq": [
        ("Kost de app geld?", "Nee, de Fleks-app is gratis. Hij werkt op iPhone en Android."),
        ("Wanneer krijg ik toegang?", "Zodra je bent aangenomen. Je krijgt dan een uitnodiging, maakt je account aan en kunt daarna op diensten reageren. Om te <a href=\"/solliciteren/\">solliciteren</a> heb je de app niet nodig, een appje is genoeg."),
        ("Kan ik meteen werken als mijn Fleks-account klaar is?", "Nog niet helemaal. Je gegevens moeten ook bij <a href=\"/staffable/\">Staffable</a> binnen zijn, want zij maken je contract. Regel je het allebei meteen, dan kun je het snelst beginnen."),
        ("Moet ik elke dienst aannemen?", "Nee, maar we rekenen erop dat je minimaal één dag per week werkt. Je geeft zelf door wanneer je kunt en je meldt je aan voor de diensten die bij je passen."),
        ("Ik ben ingepland, maar ik kan toch niet. Wat nu?", "App of bel ons zo snel mogelijk. Hoe eerder we het weten, hoe makkelijker we iemand anders vinden."),
        ("Ik ben vergeten in of uit te checken. Is dat erg?", "Nee, maar laat het wel even weten. Dan zetten we je tijden goed voordat je uren worden doorgegeven."),
        ("Hoe zit het met mijn pauze?", "Je pauze is standaard onbetaald en gaat van je uren af. Is het op een dienst anders gelopen, dan kun je in de app een aanpassing aanvragen."),
        ("Kan ik onkosten doorgeven?", "Ja. Heb je kosten gemaakt die we van tevoren hebben afgesproken, zoals een OV-reis, dan dien je die in de app in met een foto van je bonnetje."),
        ("Ik ben niet zo handig met apps. Lukt het dan wel?", "Ja. We lopen het samen met je door, en daarna is het vooral een kwestie van een paar keer doen. Kom je er niet uit, dan app je ons."),
        ("Staat mijn loon ook in Fleks?", "Fleks is voor je planning en je uren. Voor je contract, je loon en je loonstrook moet je bij <a href=\"/staffable/\">Staffable</a> zijn."),
    ],
}

STAFFABLEPAGINA = {
    "img": "crew.webp", "alt": "Medewerker met een dienblad vol glazen",
    "title": "Staffable: onze payroller voor contract en loon | TribeCrew",
    "desc": "Werk je bij TribeCrew, dan regelt Staffable je contract, je loon en je loonstrook. Lees wat een payroller doet en wat jij daarvan merkt.",
    "h1": "Je contract en loon goed geregeld",
    "lead": "Je werkt bij TribeCrew, maar je contract en je loon lopen via Staffable. Dat is onze payroller. Hier lees je wat dat betekent, wat je van ze krijgt en bij wie je moet zijn met een vraag.",
    "stappen": [
        ("We maken kennis", "Je solliciteert gewoon bij TribeCrew. Klikt het, dan bespreken we wat je gaat doen, wanneer je kunt en wat je verdient."),
        ("Je geeft je gegevens door", "Ben je aangenomen, dan krijg je een uitnodiging om je gegevens door te geven, zoals je ID en je bankrekening. Zonder die gegevens kun je nog niet werken."),
        ("Je tekent je contract", "Je krijgt je contract van Staffable. Lees het rustig door. Snap je iets niet, vraag het dan voordat je tekent."),
        ("Je gaat aan de slag", "Vanaf dan plannen wij je in via <a href=\"/fleks/\">Fleks</a>. Staffable zorgt dat je loon op je rekening komt."),
    ],
    "loonstrook": [
        ("Je uren", "Hoeveel uur je hebt gewerkt en wat je per uur verdient."),
        ("Bruto", "Je loon voordat de belasting eraf gaat. De bedragen in onze <a href=\"/loon/\">loontabel</a> zijn ook bruto."),
        ("Loonheffing", "De belasting over je loon. Die rekent Staffable voor je uit en betaalt ze aan de Belastingdienst."),
        ("Pensioen en premies", "Wat er voor je pensioen en verzekeringen wordt ingehouden, als dat voor jou geldt."),
        ("Vakantiegeld en vakantie-uren", "Wat je daarvoor hebt gekregen of opgebouwd."),
        ("Netto", "Wat je echt op je rekening krijgt."),
    ],
    "vraag": ("Wie is je baas: TribeCrew of Staffable?", [
        "Op papier is Staffable je werkgever. Daar teken je je contract en daar komt je loon vandaan. Dat heet payroll.",
        "In de praktijk werk je bij TribeCrew. Wij hebben je aangenomen, plannen je in en staan met je op de vloer. Gaat er iets niet goed of wil je doorgroeien, dan praat je met ons.",
        "Waarom we het zo doen? Contracten, belasting en ziekmeldingen moeten kloppen. Staffable doet dat al meer dan twintig jaar voor horecabedrijven. Zo houden wij tijd over voor de crew.",
    ]),
    "faq": [
        ("Wat is een payroller?", "Een bedrijf dat op papier de werkgever is en alles rond je contract en loon regelt. Het werk zelf doe je bij het bedrijf dat je heeft aangenomen, in dit geval TribeCrew."),
        ("Heb ik minder rechten als ik via een payroller werk?", "Nee. Je hebt een gewone arbeidsovereenkomst, met dezelfde wettelijke bescherming als wanneer je direct bij een werkgever in dienst bent. Welk uurloon je krijgt, staat op de pagina <a href=\"/loon/\">loon</a>."),
        ("Kost het mij geld dat Staffable ertussen zit?", "Nee. De kosten voor Staffable betaalt TribeCrew. Die gaan niet van je loon af."),
        ("Wanneer moet ik mijn gegevens doorgeven?", "Zodra je bent aangenomen. Je krijgt dan een uitnodiging, net als voor <a href=\"/fleks/\">Fleks</a>. Doe het liefst meteen, want pas als alles binnen is, kun je je eerste dienst draaien."),
        ("Wat voor contract krijg ik?", "Dat hangt af van hoeveel je wilt werken. Bij losse diensten hoort meestal een oproepcontract: dan heb je geen vast aantal uren per week. Je hoort wat voor jou geldt voordat je tekent."),
        q("week")[0],
        ("Waar vind ik mijn loonstrook en jaaropgave?", "In de app waar Staffable mee werkt. Die heet Tigris. Onderin tik je op Loonstrook. Je krijgt van Staffable te horen hoe je inlogt."),
        ("Wat is loonheffingskorting?", "Korting op de belasting over je loon. Je houdt er netto meer aan over. Je mag de korting maar bij één werkgever tegelijk gebruiken. Heb je twee banen, kies dan meestal de baan waar je het meest verdient."),
        ("Wat doe ik als ik ziek ben?", "Laat het eerst ons weten, dan regelen we je dienst. Bel daarna voor 10.00 uur met Staffable op 043 205 10 01. Zij regelen de ziekmelding verder met je."),
        ("Bij wie moet ik zijn met een vraag?", "Gaat het over je werk of je planning, dan app je ons. Gaat het over je contract of loonstrook, dan kun je Staffable mailen via support@staffable.com. Weet je het niet? Vraag het ons, dan zoeken we het samen uit."),
        ("Is Staffable hetzelfde als Fleks?", "Nee. <a href=\"/fleks/\">Fleks</a> is de app waarin je je diensten kiest en je uren bijhoudt. Staffable regelt je contract en je loon."),
    ],
}

GROEIPAGINA = {
    "img": "team.webp", "alt": "Crewleden in TribeCrew-shirts bij een festivalpodium",
    "title": "Doorgroeien van Crew tot Chief | TribeCrew",
    "desc": "Bij TribeCrew begin je als Crew en groei je door naar Core Crew, Captain en Chief. Zo werkt het groeipad, stap voor stap en in je eigen tempo.",
    "h1": "Van Crew tot Chief",
    "lead": "Je begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je bij ons door. Stap voor stap, in je eigen tempo.",
    "info_h2": "Zo werkt het groeipad",
    "info": [
        ("Wat is het?", "Een groeipad met vier levels: Crew, Core Crew, Captain en Chief. Iedereen begint als Crew, met of zonder ervaring."),
        ("Wat doe je?", "Hoe hoger je komt, hoe meer overzicht je houdt. Van je eigen plek, naar nieuwe mensen op weg helpen, naar een team aansturen, tot de verantwoordelijkheid voor een hele regio."),
        ("Wat krijg je?", "Meer verantwoordelijkheid en meer overzicht. Je leert het vak van alle kanten kennen, van de vloer tot de leiding over een regio."),
        ("Hoe gaat het?", "In je eigen tempo. Laat je zien dat je het kunt en wilt, dan groei je bij ons door."),
    ],
    "vraag": ("Hoe groei je door van Crew naar Chief?", [
        "Door te laten zien dat je het kunt en wilt. Als Crew leer je hoe een bar, een zaal of een festivalterrein draait. Als Core Crew pak je zelf dingen op en help je nieuwe mensen op weg. Als Captain stuur je een klein team aan, en als Chief ben je regiomanager en verantwoordelijk voor een hele regio.",
        "TribeCrew is net begonnen en we bouwen nu onze eerste crew op. Wie nu instapt, groeit mee: met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.",
    ]),
    "faq": [
        ("Begint iedereen als Crew?", "Ja. Je begint als Crew, ook als je al ervaring hebt. Met ervaring zetten we je wel graag in op de plek waar je die hebt."),
        ("Hoe snel kan ik doorgroeien?", "In je eigen tempo. Laat je zien dat je het kunt en wilt, dan groei je bij ons door. Stap voor stap."),
        ("Staat een Chief zelf nog op de vloer?", "Ja, dat vinden we belangrijk. Een Chief draait minimaal één à twee keer per week zelf mee en is er zeker bij als er een groot evenement is. Zo blijf je weten hoe het werk echt gaat."),
        ("Heb ik ervaring nodig om door te groeien?", "Nee. Iedereen begint als Crew en leert het vak op de vloer, van mensen die het zelf elke week doen."),
    ] + q("nieuw", "start"),
}

SOLPAGINA = {
    "img": "runner.webp", "alt": "Twee crewleden op een festival: de een stapelt bekers, de ander draagt een krat drinken",
    "title": "Solliciteren bij TribeCrew: van appje tot eerste dienst",
    "desc": "Solliciteren bij TribeCrew gaat via WhatsApp. Stuur je naam en de functie die je leuk vindt, wij bellen terug. Een cv hoeft niet, maar geeft je wel meer kans.",
    "h1": "Van appje tot eerste dienst",
    "lead": "Solliciteren bij TribeCrew is simpel. Je stuurt een appje, we bellen terug en maken kennis. Een cv hoeft niet, maar met een cv maak je meer kans.",
    "info_h2": "Zo solliciteer je",
    "info": [
        ("Wat is het?", "Solliciteren via WhatsApp. Je vult een kort formulier in en je bericht staat klaar, je hoeft het alleen nog te versturen."),
        ("Wat doe je?", "Je stuurt je naam en de functie die je leuk vindt, en je cv als je die hebt. Weet je het nog niet? Zeg dat gewoon, dan kijken we samen."),
        ("Wat krijg je?", "Een kort gesprek om kennis te maken. Je hoort wat je verdient, we spreken af wanneer je kunt en je krijgt een vast aanspreekpunt."),
        ("Hoe gaat het?", "Appje, even bellen, kennismaken en aan de slag. Hieronder staan de vier stappen."),
    ],
    "vraag": ("Hoe solliciteer je bij TribeCrew?", [
        "Stuur een appje naar 06 11 16 81 59 met je naam en de functie die je leuk vindt. Binnen 2 werkdagen bellen of appen we je voor een kort gesprek. Gewoon kennismaken, geen examen.",
        "In dat gesprek bespreken we wanneer je kunt, wat je wilt doen en wat je verdient. Klikt het, dan maak je een account in Fleks, geef je je gegevens door aan Staffable en krijg je uitleg voor je eerste dienst.",
    ]),
    "faq": [
        ("Is het gesprek een sollicitatiegesprek?", "Het is gewoon kennismaken, geen examen. We willen vooral weten wie je bent en wat je zoekt."),
        ("Wat bespreken we bij het kennismaken?", "Wanneer je kunt, wat je wilt doen en wat je verdient. Klikt het, dan krijg je een uitnodiging voor Fleks en Staffable."),
        ("Moet ik al weten welke functie ik wil?", "Nee. Zeg in je appje gewoon wat je leuk lijkt of dat je het nog niet weet. Dan kijken we samen."),
        ("Wat gebeurt er met mijn gegevens?", "We gebruiken ze alleen voor je sollicitatie. Hoe lang we ze bewaren en wat je rechten zijn, lees je in onze <a href=\"/privacy/\">privacyverklaring</a>."),
    ] + q("reactie", "min", "reis", "kleding", "buddy", "afmeld", "cv", "id", "start", "contact"),
}

# Het team: op de homepage, op /team/ en op /over-tribecrew/. Iedereen die bij ons werkt mag erop,
# maar alleen echte mensen die het zelf goed vinden. Iemand toevoegen: foto in img/ zetten,
# tools/afbeeldingen.py draaien en hier een regel erbij. "tekst" is een eigen zin van die persoon.
TEAM = [
    {"naam": "Bradley Shoolbred", "rol": "Oprichter", "img": "bradley.webp",
     "tekst": "Een goed team en een volle tent, daar doe ik het voor. Je komt me gewoon tegen op de vloer."},
    # nog geen foto of zin: dan verschijnt de eerste letter groot, met wat iemand in die rol doet
    {"naam": "Kevin Kruchten", "rol": "Chief"},
    {"naam": "Gideon", "rol": "Core Crew"},
    {"naam": "Robert", "rol": "Core Crew"},
]
ROLZIN = {
    "Chief": "Regiomanager, en elke week zelf op de vloer",
    "Captain": "Stuurt een klein team aan op de vloer",
    "Core Crew": "Vaste kracht, helpt nieuwe mensen op weg",
    "Crew": "Draait mee op de vloer",
}

TEAMPAGINA = {
    # geen foto bovenaan: hier staan alleen echte mensen, geen modellen
    "title": "Het team van TribeCrew: maak kennis met de crew",
    "desc": "Maak kennis met de crew van TribeCrew. Iedereen die bij ons werkt, krijgt hier een eigen plek, van de eerste bijbaan tot regiomanager. Eén team, één taak.",
    "h1": "Één team, één taak",
    "lead": "Samen zorgen dat de gast een topavond heeft. Dat doe je met mensen, niet met nummers. Daarom krijgt iedereen hier een eigen plek.",
    "info_h2": "Zo zorgen we voor elkaar",
    "info": [
        ("Je eerste dienst", "Afhankelijk van je ervaring krijg je een buddy. Die laat je zien waar alles staat en je kunt alles vragen."),
        ("Je naam", "We willen weten wie je bent, wat je leuk vindt en waar je goed in bent. Voor elke dienst weet je met wie je staat."),
        ("Als het druk wordt", "Dan springt er iemand bij. Loopt er iets mis, dan lossen we het samen op."),
        ("Als je meer wilt", "Je begint als Crew en kunt doorgroeien naar Core Crew, Captain en Chief. We kijken samen wat bij je past."),
    ],
    "vraag": ("Kom ik ook op deze pagina?", [
        "Ja, als jij dat leuk vindt. Iedereen die bij ons werkt krijgt een eigen plek, van je eerste bijbaan tot regiomanager. Nu zijn we nog met een paar. Zijn we straks met 300, dan staan er hier 300.",
        "Je kiest zelf je foto en wat erbij staat. Wil je er liever niet op, of er later weer af? Eén appje en het is geregeld.",
    ]),
    "faq": [
        ("Moet ik met mijn foto op de site?", "Nee, je kiest zelf. Zonder foto kan ook: dan staat je voorletter er. En wil je er helemaal niet op, dan is dat ook goed."),
        ("Met wie sta ik op mijn eerste dienst?", "Dat weet je van tevoren. Afhankelijk van je ervaring krijg je een buddy die je op weg helpt."),
        ("Bij wie kan ik terecht als er iets is?", "Bij je buddy of de Captain op de vloer, en je kunt Bradley altijd appen."),
        ("Kan ik samen met een vriend of vriendin komen?", "Ja, leuk. Zet het erbij als je je aanmeldt, dan kijken we of jullie samen kunnen beginnen."),
    ] + q("buddy", "nieuw"),
}

OVERPAGINA = {
    "img": "bradley.webp", "alt": "Bradley Shoolbred, oprichter van TribeCrew, in een zwart TribeCrew-shirt",
    "title": "Over TribeCrew en oprichter Bradley Shoolbred | TribeCrew",
    "desc": "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca in Brabant, opgericht door Bradley Shoolbred. Hij staat zelf sinds 2019 op de vloer.",
    "h1": "Eén tribe, ontstaan op de vloer",
    "lead": "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca in Brabant. Opgericht door Bradley Shoolbred, die zelf ook gewoon meewerkt.",
    "info_h2": "Wie we zijn",
    "info": [
        ("Wat is het?", "Een nieuwe crew voor festivals, evenementen en horeca. We zijn net begonnen, hebben onze thuisbasis in Oss en zoeken mensen uit heel Brabant."),
        ("Wie zit erachter?", "Bradley Shoolbred uit Oss, samen met een klein team dat nu groeit. Hij kent de horeca van binnenuit en staat zelf ook op de vloer."),
        ("Waar staan we voor?", "Er voor elkaar staan, kwaliteit leveren en vaste gezichten. Je bent geen nummer op een lijst, je hoort erbij. Daar staat \"Eén tribe\" voor."),
        ("Hoe werken we?", "Met een vaste groep mensen die we zelf kennen. Voor elke dienst weet je met wie je staat, wat er van je verwacht wordt en bij wie je terechtkunt."),
    ],
    "vraag": ("Wat voor bedrijf is TribeCrew?", [
        "TribeCrew is een crew voor festivals, evenementen en horeca. We zorgen voor mensen achter de bar, in de bediening, in de keuken en bij de catering. We doen dat met een vaste ploeg die elkaar kent en op elkaar kan rekenen.",
        "We zijn net begonnen: vanaf januari 2027 bouwen we het rustig op. Wie nu instapt, is er vanaf het begin bij.",
    ]),
    "faq": [
        ("Wie heeft TribeCrew opgericht?", "Bradley Shoolbred. Hij werkt al sinds 2019 in de horeca en op evenementen in Brabant."),
        ("Waar zit TribeCrew?", "Onze thuisbasis is Oss. Van daaruit zoeken we mensen uit heel Brabant."),
        ("Sinds wanneer bestaat TribeCrew?", "We zijn begonnen rond de jaarwisseling van 2026 op 2027 en bouwen nu onze eerste crew op."),
        ("Wat betekent \"Eén tribe\"?", "Dat je geen nummer bent, maar erbij hoort. We werken met een vaste groep mensen die elkaar kennen en voor elkaar gaan."),
        ("Wat zijn de bedrijfsgegevens?", "TribeCrew is een handelsnaam van Shoolbred Freelance, KvK-nummer 74853589, Grutto 178, 5348 VP Oss."),
    ] + q("nieuw", "contact"),
}

# ---------------------------------------------------------------- werkgebied (Brabant)
WERKGEBIED = {
    "img": "team.webp", "alt": "Crewleden in TribeCrew-shirts bij een festivalpodium",
    "title": "Werken in de horeca en op evenementen in heel Brabant | TribeCrew",
    "desc": "TribeCrew zoekt mensen uit heel Brabant: Den Bosch, Eindhoven, Tilburg, Breda en Oss, Uden en Veghel. Ervaring niet nodig, elke week uitbetaald.",
    "h1": "Werken in heel Brabant",
    "lead": "We zoeken mensen uit heel Brabant. Onze thuisbasis is Oss, maar je hoeft daar niet te wonen om bij de crew te horen.",
    "info_h2": "Ons werkgebied",
    "info": [
        ("Wat is het?", "TribeCrew is een nieuwe crew voor festivals, feesten, evenementen en horeca in Brabant. We zijn net begonnen."),
        ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Je werkt vooral op avonden en in het weekend."),
        ("Wat krijg je?", KRIJG),
        ("Hoe gaat het?", "Waar je precies werkt, hangt af van het werk. Bij het kennismaken bespreken we wanneer je kunt en wat je wilt doen."),
    ],
    "vraag": ("Kun je bij TribeCrew werken als je niet in Oss woont?", [
        "Ja. Oss is onze thuisbasis en ons adres, maar we zoeken mensen uit heel Brabant. Of je nu in Den Bosch ('s-Hertogenbosch), Eindhoven, Tilburg, Breda, Helmond of een dorp daartussen woont: je bent welkom.",
        "We werken op festivals, feesten, evenementen en in de horeca. Waar precies, hangt af van het werk. TribeCrew is net begonnen en we bouwen het werk samen met de crew op.",
    ]),
    "faq": [
        ("Waarom staat jullie adres in Oss?", "Oss is onze thuisbasis. Daar zit het bedrijf. Van daaruit zoeken we mensen uit heel Brabant."),
        ("Ik woon in Helmond, Waalwijk, Boxtel, Roosendaal of Bergen op Zoom. Kan dat ook?", "Ja. We zoeken mensen uit heel Brabant, dus ook daar. App ons waar je woont en wanneer je kunt, dan kijken we samen wat past."),
        ("Werk ik altijd bij mij in de buurt?", "Dat hangt af van waar het werk is. Bij het kennismaken bespreken we wanneer je kunt en wat je wilt doen."),
    ] + q("brabant", "waar", "erv", "loon", "start"),
}

REGIOS = [
    {
        "slug": "den-bosch", "naam": "Den Bosch", "img": "terras.webp", "alt": "Lachende medewerker bediening met een dienblad vol drankjes op een festivalterras",
        "title": "Bijbaan in de horeca en op evenementen in Den Bosch | TribeCrew",
        "desc": "Woon of studeer je in Den Bosch of Rosmalen? TribeCrew zoekt crew voor bediening, bar, catering en keuken. Ervaring niet nodig, elke week je loon.",
        "h1": "Horecabijbaan in Den Bosch", "kort": "De hoofdstad van Brabant, vlak bij onze thuisbasis.",
        "lead": "Den Bosch is de hoofdstad van Brabant en ligt vlak bij Oss, waar TribeCrew vandaan komt. Woon of studeer je in Den Bosch of Rosmalen? Dan ben je welkom in de crew.",
        "info": [
            ("Wat is het?", "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca. We zoeken mensen uit heel Brabant, en Den Bosch ligt bij ons om de hoek."),
            ("Wat doe je?", "Je kiest wat je leuk lijkt: bediening, bar, partycatering of keukenhulp. Je werkt vooral op avonden en in het weekend."),
            ("Wat krijg je?", "Je loon elke week uitbetaald, inclusief vakantiegeld en vakantie-uren. Met 21 jaar of ouder is dat €17,98 per uur all-in."),
            ("Hoe gaat het?", "Je appt ons, we bellen terug en maken kennis. Studeer je? Dan geef je door wanneer je kunt en plannen wij om je rooster heen."),
        ],
        "vraag": ("Kun je naast je studie in Den Bosch bij TribeCrew werken?", [
            "Ja. Jij geeft door wanneer je kunt, wij plannen daaromheen. Heb je tentamens of een drukke periode, dan geef je dat gewoon door.",
            "Ervaring heb je niet nodig. Je leert het vak op de vloer, van mensen die het zelf elke week doen, en je werkt met een vaste groep collega's.",
        ]),
        "faq": [
            ("Zoeken jullie mensen in Den Bosch?", "Ja. We zoeken mensen uit heel Brabant, en Den Bosch ligt dicht bij Oss, onze thuisbasis."),
            ("Werk ik dan ook in Den Bosch?", "Dat hangt af van waar het werk is. We werken op festivals, feesten, evenementen en in de horeca in Brabant."),
            ("Ik woon in Rosmalen. Kan dat ook?", "Zeker. Rosmalen hoort bij Den Bosch en ligt nog dichter bij Oss."),
        ] + q("loon", "erv", "start"),
    },
    {
        "slug": "eindhoven", "naam": "Eindhoven", "img": "bar.webp", "alt": "Lachende barkeeper geeft een biertje aan op een festival, terwijl drie collega's meewerken achter de bar",
        "title": "Bijbaan in de horeca en op evenementen in Eindhoven | TribeCrew",
        "desc": "Woon of studeer je in Eindhoven? TribeCrew zoekt mensen uit heel Brabant voor bediening, bar, catering en keuken. Geen ervaring nodig, wekelijks betaald.",
        "h1": "Horecabijbaan regio Eindhoven", "kort": "De grootste stad van Brabant, vol studenten.",
        "lead": "Eindhoven is de grootste stad van Brabant. Woon of studeer je in Eindhoven of in de regio eromheen? We zoeken mensen uit heel Brabant, dus ook uit Eindhoven.",
        "info": [
            ("Wat is het?", "Werk in de horeca en op evenementen, bij een nieuwe crew die net begonnen is. Onze thuisbasis is Oss, maar we zoeken crew in heel Brabant."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Je kiest zelf wat je leuk lijkt en leert het op de vloer."),
            ("Wat krijg je?", "Je loon hangt van je leeftijd af en staat elke week op je rekening. Vakantiegeld en vakantie-uren zitten er meteen bij."),
            ("Hoe gaat het?", "Een appje is genoeg. Bij het kennismaken bespreken we wanneer je kunt en wat je wilt doen."),
        ],
        "vraag": ("Kun je vanuit Eindhoven bij TribeCrew werken?", [
            "Ja. We zoeken mensen uit heel Brabant. Waar je precies werkt, hangt af van het werk. Dat bespreken we samen bij het kennismaken.",
            "Studeer je aan de TU/e of Fontys? Dan is een bijbaan die zich aanpast aan je rooster handig: jij geeft door wanneer je kunt, wij plannen daaromheen.",
        ]),
        "faq": [
            ("Werkt TribeCrew in Eindhoven?", "We zoeken mensen uit heel Brabant, ook uit Eindhoven. Waar het werk is, verschilt per evenement of zaak. We zijn net begonnen en bouwen het werk samen met de crew op."),
            ("Komen jullie uit Eindhoven?", "Nee, onze thuisbasis is Oss. Van daaruit zoeken we crew in heel Brabant."),
            ("Ik studeer in Eindhoven. Past dit naast mijn studie?", "Ja. Je werkt vooral op avonden en in het weekend, en jij geeft door wanneer je kunt."),
        ] + q("loon", "week", "erv"),
    },
    {
        "slug": "tilburg", "naam": "Tilburg", "img": "keuken.webp", "alt": "Twee keukenhulpen beleggen broodjes in een cateringkeuken",
        "title": "Bijbaan in de horeca en op evenementen in Tilburg | TribeCrew",
        "desc": "Woon of studeer je in Tilburg? TribeCrew zoekt crew voor bediening, bar, catering en keuken in heel Brabant. Geen ervaring nodig, elke week je loon.",
        "h1": "Horecabijbaan regio Tilburg", "kort": "Studentenstad in Midden-Brabant.",
        "lead": "Tilburg is een echte studentenstad, en studenten zoeken werk dat om hun rooster heen past. Woon of studeer je in Tilburg of eromheen? Dan zoeken we jou ook.",
        "info": [
            ("Wat is het?", "TribeCrew is een nieuwe crew voor festivals, feesten, evenementen en horeca, met de thuisbasis in Oss. We zoeken mensen uit heel Brabant."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Ervaring is niet nodig, we leren het je op de vloer."),
            ("Wat krijg je?", "Een vaste crew met vaste gezichten, uitleg voor je eerste dienst en je loon elke week op je rekening."),
            ("Hoe gaat het?", "Stuur een appje met je naam en wat je leuk lijkt. Een cv erbij hoeft niet, maar geeft je wel meer kans. Daarna volgt een kort gesprek om kennis te maken."),
        ],
        "vraag": ("Kun je als student in Tilburg een bijbaan bij TribeCrew krijgen?", [
            "Ja. Studeer je aan Tilburg University, Fontys of ergens anders in de stad, dan kun je bij ons werken op momenten dat het jou uitkomt. Jij geeft door wanneer je kunt, wij plannen daaromheen.",
            "Wat je verdient hangt van je leeftijd af, en je krijgt elke week betaald. Waar je precies werkt, hangt af van het werk; dat bespreken we bij het kennismaken.",
        ]),
        "faq": [
            ("Zoeken jullie mensen in Tilburg?", "Ja. We zoeken mensen uit heel Brabant, ook uit Tilburg en omgeving."),
            ("Is dit een bijbaan naast mijn studie?", "Dat kan prima. Je werkt vooral op avonden en in het weekend, en jij geeft door wanneer je kunt."),
            ("Hoe gaat het eerste contact?", "Gewoon via WhatsApp. Je stuurt een appje en we bellen of appen je terug voor een kort gesprek."),
        ] + q("loon", "erv", "start"),
    },
    {
        "slug": "breda", "naam": "Breda", "img": "crew.webp", "alt": "Medewerker met een dienblad vol glazen",
        "title": "Bijbaan in de horeca en op evenementen in Breda | TribeCrew",
        "desc": "Woon of studeer je in Breda? TribeCrew zoekt crew uit heel Brabant voor bediening, bar, catering en keuken. Ervaring niet nodig, elke week uitbetaald.",
        "h1": "Horecabijbaan regio Breda", "kort": "De grootste stad van West-Brabant.",
        "lead": "Breda is de grootste stad van West-Brabant. Woon of studeer je in Breda? We zoeken mensen uit heel Brabant, dus ook uit Breda en omgeving.",
        "info": [
            ("Wat is het?", "Werken op festivals, feesten, evenementen en in de horeca, bij een nieuwe crew die net van start is gegaan."),
            ("Wat doe je?", "Je kiest je plek: bediening, bar, partycatering of keukenhulp. Met ervaring zetten we je graag in waar je die hebt."),
            ("Wat krijg je?", "Ervaring op de vloer, een groeipad van Crew tot Chief en je loon elke week uitbetaald."),
            ("Hoe gaat het?", "Je appt ons, we bellen terug en maken kennis. Jij geeft door wanneer je kunt, wij plannen daaromheen."),
        ],
        "vraag": ("Is werken bij TribeCrew handig als je in Breda hospitality of events studeert?", [
            "Dat kan een mooie aanvulling zijn. Op de vloer zie je hoe een dienst echt loopt: overzicht houden als het druk wordt, samenwerken in een team en omgaan met gasten. En wie laat zien dat het werk goed in de vingers zit, kan bij ons doorgroeien naar Captain of Chief.",
            "Ook zonder zo'n studie ben je welkom. Ervaring heb je niet nodig, we leren het je.",
        ]),
        "faq": [
            ("Zoeken jullie mensen in Breda?", "Ja. We zoeken mensen uit heel Brabant, ook uit Breda en de rest van West-Brabant."),
            ("Werk ik dan in Breda?", "Dat hangt af van waar het werk is. Bij het kennismaken bespreken we wanneer je kunt en wat je wilt doen."),
            ("Kan ik doorgroeien naar een leidinggevende rol?", "Ja. Als Captain stuur je een klein team aan op de vloer, als Chief ben je regiomanager en verantwoordelijk voor een hele regio. Zie <a href=\"/groeien/\">groeien</a>."),
        ] + q("loon", "week", "tijd"),
    },
    {
        "slug": "oss-uden-veghel", "naam": "Oss, Uden en Veghel", "img": "runner.webp", "alt": "Twee crewleden op een festival: de een stapelt bekers, de ander draagt een krat drinken",
        "title": "Bijbaan in de horeca in Oss, Uden en Veghel | TribeCrew",
        "desc": "Woon je in Oss, Uden of Veghel? Daar zit onze thuisbasis. TribeCrew zoekt crew voor bediening, bar, catering en keuken. Geen ervaring nodig.",
        "h1": "Horecabijbaan in Oss, Uden en Veghel", "kort": "Onze thuisbasis in Noordoost-Brabant.",
        "lead": "Oss is onze thuisbasis. Hier is TribeCrew begonnen, en Uden en Veghel liggen er vlak naast. Woon je in Oss, Maashorst of Meierijstad? Dan zit je dicht bij de basis.",
        "info": [
            ("Wat is het?", "Hier is TribeCrew begonnen. Van hieruit bouwen we nu een vaste crew op, met mensen uit heel Brabant."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp, op festivals, feesten, evenementen en in de horeca."),
            ("Wat krijg je?", KRIJG),
            ("Hoe gaat het?", "Je appt ons, we bellen of appen je terug en dan maken we kennis. Jij geeft door wanneer je kunt."),
        ],
        "vraag": ("Kun je vanuit Oss, Uden of Veghel bij TribeCrew werken?", [
            "Ja, en dan zit je dicht bij de basis. Bradley, de oprichter, werkt sinds 2019 in de horeca en op evenementen in Brabant. Met TribeCrew bouwt hij vanuit Oss aan een vaste crew: mensen die elkaar kennen en samen een goede dienst draaien.",
            "Ervaring heb je niet nodig. Je begint als Crew en leert het vak op de vloer.",
        ]),
        "faq": [
            ("Waar zit TribeCrew?", "In Oss. Van daaruit zoeken we mensen uit heel Brabant."),
            ("Ik woon in Uden of Veghel. Hoort dat erbij?", "Ja. Uden en Veghel liggen vlak naast Oss, en we zoeken mensen uit heel Brabant."),
            ("Werk ik dan ook in Oss?", "Dat hangt af van het evenement of de zaak. We werken op festivals, feesten, evenementen en in de horeca in Brabant."),
        ] + q("loon", "erv", "start"),
    },
]

# Oude adressen die nu doorsturen
OMLEIDINGEN = {
    "vacatures/allround-runner/": "/vacatures/partycatering/",
    "app-en-payroll/": "/fleks/",
    "werkgebied/oss/": "/werkgebied/oss-uden-veghel/",
    "werkgebied/uden/": "/werkgebied/oss-uden-veghel/",
    "werkgebied/veghel/": "/werkgebied/oss-uden-veghel/",
}


# ---------------------------------------------------------------- pagina's voor veelgezochte vragen
# Alleen feiten van de site zelf; de regels voor jongeren komen van ondernemersplein.overheid.nl (dec 2026).
ZOEKPAGINAS = [
    {
        "slug": "werken-op-festivals", "kaarttitel": "Werken op festivals", "kaarttekst": "Welk werk er is, hoe een dienst loopt en wanneer je je het beste kunt melden.",
        "img": "team.webp", "alt": "Crewleden in TribeCrew-shirts bij een festivalpodium",
        "title": "Werken op festivals in Brabant: zo kom je erbij | TribeCrew",
        "desc": "Werken op een festival in Brabant? Bar, bediening, catering of keuken. Vanaf 17 jaar, ervaring niet nodig en elke week je loon. Lees hoe het werkt.",
        "eb": "Festivalwerk", "h1": "Werken op festivals in Brabant",
        "lead": "Muziek, drukte en samen met je crew de avond draaien. TribeCrew bouwt nu de ploeg op voor festivals, feesten en evenementen in heel Brabant.",
        "info_h2": "Zo ziet festivalwerk eruit",
        "info": [
            ("Wat kun je doen?", "Achter de bar tappen en afrekenen, in de partycatering zorgen dat alles aangevuld blijft (op festivals heet dat vaak runner), in de bediening of in de keuken helpen. Je kiest wat je leuk lijkt."),
            ("Hoe loopt een dienst?", "Je weet vooraf waar je moet zijn, hoe laat en bij wie je je meldt. Je krijgt uitleg, je werkt met je crew de drukte door en je ruimt samen op."),
            ("Wat krijg je?", "Een uurloon per leeftijd: van €9,00 per uur all-in met 17 jaar tot €17,98 vanaf 21 jaar. Elke week op je rekening."),
            ("Wanneer melden?", "Nu al. De meeste festivals zijn van het voorjaar tot het einde van de zomer. Wie eerder begint, heeft dan al diensten gedraaid en kent de crew."),
        ],
        "vraag": ("Hoe kom je aan werk op een festival in Brabant?", [
            "Stuur ons een appje met je naam en wat je leuk lijkt. We bellen of appen je terug, maken kennis en regelen je contract. Daarna geef je in de Fleks-app door wanneer je kunt werken en kies je je diensten.",
            "Ervaring heb je niet nodig. Rustig starten kan ook: begin in de partycatering of in de bediening bij een kleiner feest en pak later een drukke festivalbar mee. TribeCrew is net begonnen, dus je bent er vanaf het begin bij.",
        ]),
        "faq": [
            ("Welke functie past bij mij op een festival?", "Hou je van tempo en contact met gasten, dan is <a href=\"/vacatures/bar/\">de bar</a> iets voor jou. Loop je liever rond en wil je van alles doen, kijk dan bij <a href=\"/vacatures/partycatering/\">partycatering</a>. Sta je liever achter de schermen, dan is <a href=\"/vacatures/keukenhulp/\">keukenhulp</a> een goede plek."),
            ("Wat neem je mee naar een festivaldienst?", "Dichte schoenen waar je lang op kunt staan, je ID en genoeg water. Wat je aantrekt en wat je nog meer meeneemt, hoor je voor je dienst van ons."),
            ("Kan ik samen met vrienden werken?", "Meld je allebei aan en tik in het formulier aan dat je samen komt. Als het past in de planning, kijken we of jullie samen ingedeeld kunnen worden. Beloven kunnen we dat niet."),
            ("Weten jullie al op welke festivals ik sta?", "Nog niet. We zijn net begonnen en bouwen het werk nu op. Zodra diensten bekend zijn, zie je ze in <a href=\"/fleks/\">Fleks</a>."),
        ] + q("leeftijd", "week", "erv", "sol"),
    },
    {
        "slug": "bijbaan-17-jaar", "kaarttitel": "Bijbaan met 17 jaar", "kaarttekst": "Wat je mag doen, hoe laat je mag werken en wat je verdient.",
        "img": "bar.webp", "alt": "Lachende barkeeper geeft een biertje aan op een festival, terwijl drie collega's meewerken achter de bar",
        "title": "Bijbaan 17 jaar in de horeca: regels en loon 2027 | TribeCrew",
        "desc": "Ben je 17 en zoek je een bijbaan in de horeca in Brabant? Lees wat je mag doen, tot hoe laat je mag werken en wat je verdient. Ook achter de bar.",
        "eb": "Vanaf 17 jaar", "h1": "Bijbaan in de horeca als je 17 bent",
        "lead": "Met 17 mag je meer dan je denkt. Bij TribeCrew kun je in de bediening, in de partycatering, in de keuken en ook gewoon achter de bar aan de slag.",
        "info_h2": "De regels op een rij",
        "info": [
            ("Wat mag je doen?", "Bijna al het werk in de horeca. Achter de bar alcohol schenken mag ook, want daarvoor moet je minstens 16 zijn. Zelf drinken mag niet onder de 18. Gevaarlijk werk mag je niet doen."),
            ("Tot hoe laat?", "Je mag niet werken tussen 23.00 en 6.00 uur en je hebt minstens 12 uur rust per dag. Jouw dienst stopt dus op tijd, ook als het feest doorgaat."),
            ("Hoeveel uur?", "Maximaal 9 uur per dag en 45 uur per week, en over vier weken gemiddeld niet meer dan 40 uur per week. School gaat altijd voor."),
            ("Wat verdien je?", "Met 17 jaar €7,65 per uur. Met 8% vakantiegeld en je vakantie-uren erbij is dat €9,00 all-in, elke week uitbetaald. Word je 18, dan gaat dat naar €11,24."),
        ],
        "vraag": ("Mag je met 17 jaar achter de bar werken?", [
            "Ja. Vanaf 16 jaar mag je in de horeca alcohol schenken. Bij TribeCrew kun je vanaf 17 jaar achter de bar staan. Je werkt samen met mensen die ervaring hebben en je krijgt eerst uitleg.",
            "Verkoop je alcohol, dan check je de leeftijd van je gast. Onder de 18 krijgt niemand alcohol mee, ook niet als het een bekende is. Hoe je dat netjes doet, leren we je.",
        ]),
        "faq": [
            ("Mag ik met 17 jaar op een festival werken?", "Ja, zolang je dienst voor 23.00 uur stopt. Daar plannen we op. Lees ook hoe <a href=\"/werken-op-festivals/\">werken op festivals</a> eruitziet."),
            ("Ik ben 16. Kan ik ook komen werken?", "Onze loontabel begint bij 17 jaar. App ons gerust, dan kijken we wat er kan of houden we contact tot je 17 bent."),
            ("Kan ik werken in een toetsweek?", "Dat bepaal je zelf. Geef je toetsweek op tijd door, dan houden we er rekening mee."),
            ("Waar staan deze regels?", "Op <a href=\"https://ondernemersplein.overheid.nl/wetten-en-regels/regels-voor-arbeid-door-jongeren/\" rel=\"noopener\">Ondernemersplein van de overheid</a>. Verandert er iets, dan houden we ons aan de nieuwe regels."),
        ] + q("erv", "week", "cv", "sol"),
    },
    {
        "slug": "vakantiewerk", "kaarttitel": "Vakantiewerk", "kaarttekst": "Werken in de zomer, met kerst of rond carnaval, en daarna doorgaan als je wilt.",
        "img": "runner.webp", "alt": "Twee crewleden op een festival: de een stapelt bekers, de ander draagt een krat drinken",
        "title": "Vakantiewerk in de horeca en op evenementen Brabant | TribeCrew",
        "desc": "Vakantiewerk in Brabant? Werk in je vakantie op evenementen, feesten en in de horeca. Vanaf 17 jaar, zonder ervaring en elke week je loon.",
        "eb": "In je vakantie", "h1": "Vakantiewerk in Brabant",
        "lead": "Vrij van school en zin om te verdienen? In vakanties is er in de horeca en op evenementen vaak juist veel te doen. Jij geeft door wanneer je kunt.",
        "info_h2": "Werken in je vakantie",
        "info": [
            ("Wanneer?", "In de zomer, met kerst, rond carnaval of in een andere vakantie. Ga je zelf nog weg? Geef die weken door, dan plannen we je dan niet in."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. In een vakantie draai je vaker achter elkaar, dus je leert het werk snel."),
            ("Wat verdien je?", "Een uurloon per leeftijd: €9,00 per uur all-in met 17 jaar, €11,24 met 18, €13,49 met 19, €15,74 met 20 en €17,98 vanaf 21."),
            ("En daarna?", "Bevalt het, dan blijf je gewoon in de crew. Je draait dan mee op avonden en in het weekend, naast school of je studie."),
        ],
        "vraag": ("Wanneer moet je je aanmelden voor vakantiewerk?", [
            "Het liefst een paar weken voordat je vakantie begint. Dan is er tijd om kennis te maken, je contract te regelen en je alvast een keer mee te laten draaien.",
            "Voor de zomer kun je je in het voorjaar al melden. TribeCrew is net begonnen en we bouwen het werk nu op. Hoeveel diensten er in een vakantie zijn, hangt af van wat er te doen is.",
        ]),
        "faq": [
            ("Kan ik alleen in de vakantie werken?", "Ja, geef dat aan als je je meldt. We zoeken vooral mensen die vaker mee willen draaien, maar we kijken graag wat er past."),
            ("Hoeveel uur kan ik werken?", "Dat hangt af van wat er te doen is en van je leeftijd. Ben je 17, dan gelden er <a href=\"/bijbaan-17-jaar/\">regels voor je werktijden</a>."),
            ("Krijg ik ook vakantiegeld als ik kort werk?", "Ja. Je 8% vakantiegeld en je vakantie-uren zitten elke week al bij je loon. Je hoeft er dus niet op te wachten."),
        ] + q("week", "erv", "leeftijd", "sol"),
    },
    {
        "slug": "horeca-zonder-ervaring", "kaarttitel": "Horeca zonder ervaring", "kaarttekst": "Nog nooit in de horeca gewerkt? Zo begin je en dit leer je als eerste.",
        "img": "terras.webp", "alt": "Lachende medewerker bediening met een dienblad vol drankjes op een festivalterras",
        "title": "Werken in de horeca zonder ervaring in Brabant | TribeCrew",
        "desc": "Horecawerk zonder ervaring in Brabant? Bij TribeCrew leer je het op de vloer, samen met mensen die het vak kennen. Lees hoe je eerste diensten gaan.",
        "eb": "Eerste keer horeca", "h1": "Horecawerk zonder ervaring",
        "lead": "Iedereen heeft een eerste dienst. Je hoeft nog niks te kunnen met een dienblad of een tap. Wel moet je zin hebben, op tijd komen en vragen durven stellen.",
        "info_h2": "Zo begin je",
        "info": [
            ("Wat moet je kunnen?", "Op tijd komen, vriendelijk zijn en aanpakken. De rest leer je op de vloer, van mensen die het vak kennen."),
            ("Wat leer je eerst?", "Hoe je een dienblad draagt, een biertje tapt, een tafel afruimt en gasten groet. Kleine dingen, die je na een paar diensten vanzelf doet."),
            ("Wie helpt je?", "Je hebt een vast aanspreekpunt en je werkt samen met de crew. Weet je iets niet, dan vraag je het. Dat is heel normaal."),
            ("Wat verdien je?", "Hetzelfde als ieder ander van jouw leeftijd zonder vakdiploma: €9,00 per uur all-in met 17 jaar tot €17,98 vanaf 21 jaar. Elke week op je rekening."),
        ],
        "vraag": ("Welke horecafunctie is het makkelijkst om mee te beginnen?", [
            "Partycatering en keukenhulp zijn fijn om mee te starten. Bij partycatering breng, haal en vul je aan, en zie je meteen hoe een bar of zaal werkt. In de keuken help je met voorbereiden, uitgifte en de afwas.",
            "Wil je liever direct tussen de gasten staan, dan kan dat ook in de bediening of achter de bar. Je krijgt uitleg en begint met de simpele dingen.",
        ]),
        "faq": [
            ("Wat als ik een fout maak?", "Dat gebeurt iedereen. Er valt een keer een glas en je vergeet een keer een bestelling. Zeg het, dan lossen we het samen op."),
            ("Wat zet ik in mijn cv als ik nog niet gewerkt heb?", "Je opleiding en wat je naast school doet, zoals een sport, vrijwilligerswerk of helpen bij een vereniging. Daar zien we ook aan of je kunt samenwerken."),
            ("Heb ik een diploma nodig?", "Nee, je hebt geen horecadiploma nodig om bij ons te beginnen."),
            ("Kan ik daarna meer gaan doen?", "Ja. Wie het kan en wil, groeit door van Crew naar Core Crew, Captain en Chief. Lees meer over <a href=\"/groeien/\">doorgroeien</a>."),
        ] + q("buddy", "uitleg", "leeftijd", "week", "sol"),
    },
]
