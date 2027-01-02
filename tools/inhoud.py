"""Alle tekst en gegevens van de landingspagina's. Pas hier aan, draai daarna `python tools/bouw.py`.

Spelregels: alleen feiten die echt kloppen. Geen reviews, geen namen van opdrachtgevers of locaties
als klant of referentie, geen cijfers die niet al op de site staan, niets over Wtta-toelating of keurmerken.
Regio: noem alleen plaatsen waar nu echt klanten en diensten zijn (Bradley, 26 dec 2026: Veghel, Gemert, Tilburg, Zoelen; geen klantnamen). Oss is de thuisbasis.
Komt er een plaats bij, zet hem dan in PLEKKEN en WERKGEBIED. Nooit een stad noemen omdat er veel mensen op zoeken.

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

# Waar nu werk is: staat in de kop, de lopende band, het blok onderaan, de footer en de gegevens voor Google
PLEKKEN = [("Veghel", "Noord-Brabant"), ("Gemert", "Noord-Brabant"), ("Tilburg", "Noord-Brabant"), ("Zoelen", "Gelderland")]
PLEK = "Veghel, Gemert, Tilburg en Zoelen"
# Ligging voor de kaart op /werkgebied/ (breedte, lengte, naam rechts, links of onder de stip). Oss is het beginpunt.
LIGGING = {"Oss": (51.765, 5.518, "r"), "Veghel": (51.617, 5.548, "l"), "Gemert": (51.556, 5.690, "r"), "Tilburg": (51.560, 5.091, "o"), "Zoelen": (51.910, 5.410, "l")}

# Leeftijd, uurloon, all-in (bruto per uur vanaf 1 januari 2027, zonder vakdiploma). Bron: opgave Staffable, 30-12-2026; all-in = uurloon x 1,08 x 1,1064
LOON = [
    ("21 jaar en ouder", "15,29", "18,27"),
    ("20 jaar", "13,38", "15,99"),
    ("19 jaar", "11,47", "13,71"),
    ("18 jaar", "9,94", "11,88"),
    ("17 jaar", "8,41", "10,05"),
]
LOON_MIN, LOON_MAX = 10.05, 18.27  # all-in, voor JobPosting

# ---------------------------------------------------------------- vaste antwoorden (feiten van de site)
Q = {
    "loon": ("Wat verdien ik?", "Dat hangt van je leeftijd af. Met 21 jaar of ouder krijg je €18,27 per uur all-in, met 20 jaar €15,99, met 19 jaar €13,71, met 18 jaar €11,88 en met 17 jaar €10,05. Alle bedragen staan op de pagina <a href=\"/loon/\">loon</a>."),
    "week": ("Wanneer krijg ik mijn loon?", "Elke week. Je hoeft dus geen maand te wachten. <a href=\"/staffable/\">Staffable</a>, onze payroller, maakt het over."),
    "allin": ("Wat betekent all-in?", "Je uurloon plus 8% vakantiegeld, en over dat bedrag nog 10,64% voor je vakantie-uren. Dat sparen we niet voor je op, het komt elke week meteen mee met je loon."),
    "erv": ("Heb ik ervaring nodig?", "Nee. We leren het je op de vloer, samen met mensen die het vak kennen. Heb je al ervaring, dan is dat mooi meegenomen."),
    "tijd": ("Wanneer werk ik?", "Vooral op avonden en in het weekend. Jij geeft in onze <a href=\"/fleks/\">planningsapp</a> door wanneer je kunt, wij plannen daaromheen."),
    "start": ("Wanneer kan ik beginnen?", "Je kunt nu instappen. Vanaf januari 2027 bouwen we het aantal diensten rustig op. Stuur een appje, dan kijken we samen wanneer jij kunt beginnen."),
    "sol": ("Hoe meld ik me aan?", "Stuur een appje met je naam en de functie die je leuk lijkt. Binnen 2 werkdagen bellen of appen we je voor een kort gesprek. Een cv hoeft niet, maar stuur je er een mee, dan maak je meer kans. Hoe het verder gaat, lees je op <a href=\"/solliciteren/\">solliciteren</a>."),
    "groei": ("Kan ik doorgroeien?", "Ja. Je begint als Crew en kunt doorgroeien naar Core Crew, Captain en Chief. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo. Lees meer bij <a href=\"/groeien/\">groeien</a>."),
    "waar": ("Waar werk ik?", "In Veghel, Gemert, Tilburg en Zoelen, op evenementen, feesten en in de horeca. Onze thuisbasis is Oss. Bij elke dienst staat vooraf waar je moet zijn. Meer lees je bij <a href=\"/werkgebied/\">waar we werken</a>."),
    "leeftijd": ("Vanaf welke leeftijd kan ik bij jullie werken?", "Onze loontabel begint bij 17 jaar. Ben je jonger en wil je toch iets bij ons doen? App ons even, dan kijken we wat kan."),
    "cao": ("Volgt mijn loon de cao?", "Voor 2027 is er nog geen nieuwe Horeca-cao. Tot die er is, verdien je minstens het wettelijk minimumloon dat bij je leeftijd hoort. Met 17 en 18 jaar krijg je meer. Komt er een nieuwe cao, dan passen we het loon aan waar dat moet."),
    "id": ("Wanneer vragen jullie om mijn ID of BSN?", "Pas als je echt aan de slag gaat, niet tijdens het solliciteren. Je gegevens zijn dan nodig voor je contract bij <a href=\"/staffable/\">Staffable</a>, onze payroller."),
    "cv": ("Heb ik een cv nodig?", "Het hoeft niet. Je kunt reageren met alleen een appje. Stuur je wel een cv mee, dan maak je meer kans. We gaan voor kwaliteit, en met een cv zien we sneller wat je al gedaan hebt en waar je goed past. Heb je nog niet gewerkt? Zet er dan je opleiding op en wat je naast school doet, zoals sport of vrijwilligerswerk."),
    "jong": ("Ik ben jonger dan 18. Waar moet ik op letten?", "Voor jongeren onder de 18 gelden wettelijke regels over hoe laat en hoe lang je mag werken en wat voor werk je mag doen. Daar houden we rekening mee als we je inplannen. Ben je 17? Dan kun je ook gewoon achter de bar."),
    "nieuw": ("Jullie zijn nieuw. Wat betekent dat voor mij?", "Dat je er vanaf het begin bij bent. Je denkt mee over hoe we het doen en kent iedereen die er na jou bij komt. Met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien."),
    "contact": ("Hoe bereik ik jullie?", "Via WhatsApp op 06 11 16 81 59 of per mail op info@tribecrew.nl. Je appt met iemand die gewoon terugappt."),
    "uitleg": ("Krijg ik uitleg voordat ik begin?", "Ja. Voor je eerste dienst weet je waar je moet zijn, hoe laat en wat je gaat doen, en je hebt een vast aanspreekpunt. Op de vloer werk je met mensen die het vak kennen."),
    "reactie": ("Hoe snel krijg ik antwoord?", "Binnen 2 werkdagen. We bellen of appen je voor een kort gesprek."),
    "reis": ("Krijg ik reiskosten?", "Ja, €0,23 per kilometer."),
    "kleding": ("Wat trek ik aan?", "Een zwarte broek en een zwart T-shirt. Zo kom je naar elke dienst."),
    "min": ("Hoeveel moet ik werken?", "Minimaal één dag per week. Welke dag dat is, hangt af van wanneer jij kunt. Je geeft het door in de app, wij plannen daaromheen. Wil je alleen in de vakantie werken? Dan spreken we dat apart met je af."),
    "afmeld": ("Kan ik me afmelden voor een dienst?", "Ja, tot 48 uur voordat je dienst begint. Ben je ziek, dan laat je het ons meteen weten, ook als dat later is."),
    "buddy": ("Krijg ik hulp bij mijn eerste dienst?", "Heb je nog weinig ervaring, dan krijg je bij je eerste dienst een buddy. Die laat je zien hoe het werkt en beantwoordt je vragen. Heb je al ervaring, dan kijken we samen wat je nodig hebt."),
}


def q(*keys):
    return [Q[k] for k in keys]



AFSPRAKEN = [
    ("Vier plekken", "Je werkt in Veghel, Gemert, Tilburg of Zoelen. Vooraf weet je waar."),
    ("Minimaal 1 dag per week", "Jij geeft door wanneer je kunt. Alleen vakantiewerk? Dat spreken we apart af."),
    ("€10,05 tot €18,27 per uur", "Met 17 jaar €10,05, vanaf 21 jaar €18,27, alles inbegrepen. Elke week betaald, plus €0,23 per kilometer reiskosten."),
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
     "Tik op Meld je aan en vul het formulier in. Je bericht staat dan klaar in WhatsApp, je hoeft het alleen nog te versturen. Heb je een cv? Stuur die meteen mee. Weet je nog niet welke functie? Zeg dat gewoon, dan kijken we samen."),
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
        "img": "bediening.webp", "alt": "Twee lachende medewerkers bediening met dienbladen vol drankjes op een feest", "tag": "Horeca en evenementen",
        "kort": "Gasten ontvangen, serveren en de zaal op orde houden.",
        "title": "Vacature medewerker bediening in Veghel en Tilburg | TribeCrew",
        "desc": "Bijbaan in de bediening op evenementen en in de horeca in Veghel, Gemert, Tilburg en Zoelen. Geen ervaring nodig, tot €18,27 per uur all-in, elke week betaald.",
        "h1": "Medewerker bediening",
        "lead": "Je ontvangt gasten, brengt drankjes en eten rond en houdt de zaal op orde. Op een feest, bij een diner of gewoon in een drukke zaak.",
        "taken": ["Gasten ontvangen en een plek geven", "Drankjes en gerechten serveren", "Tafels afruimen en de zaal netjes houden", "Afrekenen met pin of kassa"],
        "jij": ["Je bent gastvrij en houdt overzicht als het druk wordt", "Ervaring is mooi meegenomen, maar we leren het je ook"],
        "vraag": ("Kun je zonder ervaring in de bediening werken?", [
            "Ja. Hoe je een dienblad draagt, hoe je afrekent en wat je doet als het ineens druk wordt, leer je in je eerste diensten. Je werkt samen met mensen die het vak kennen en die je laten zien hoe we het doen.",
            "Wat wel helpt: je bent gastvrij en je houdt overzicht als het druk wordt. Heb je al eens in de bediening gestaan? Dan is dat mooi meegenomen en zetten we je daar ook graag op in.",
        ]),
        "faq": [
            ("Werk ik ook op evenementen?", "Ja. Bediening is er in de horeca en op evenementen. Op een evenement kan het zijn dat je rondgaat met een dienblad vol drankjes of hapjes."),
            ("Moet ik kunnen afrekenen?", "Afrekenen met pin of kassa hoort erbij. Hoe dat werkt, leggen we je uit."),
        ] + q("erv", "loon", "waar", "week", "tijd", "cv", "start", "groei"),
        "extra": None,
    },
    {
        "slug": "bar", "wa_h2": "Zin om achter de bar te staan?", "f": "Barkeeper", "functie": "Barkeeper",
        "img": "bar.webp", "alt": "Barman in het zwart tapt een biertje", "tag": "Festivals en horeca",
        "kort": "Tappen, drankjes maken en snel afrekenen.",
        "title": "Vacature barkeeper in Veghel, Gemert en Tilburg | TribeCrew",
        "desc": "Achter de bar op feesten en in de horeca in Veghel, Gemert, Tilburg en Zoelen. Vanaf 17 jaar, geen ervaring nodig. Tot €18,27 per uur all-in, elke week betaald.",
        "h1": "Barkeeper",
        "lead": "Tappen, drankjes maken en afrekenen, zo snel en vriendelijk dat de rij blijft doorlopen. Op festivals, feesten en in de horeca.",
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
            ("Wat als het heel druk wordt?", "Dan hou je het hoofd koel en help je elkaar. Staat de bar vol, dan springt er iemand bij. Niemand staat er alleen voor."),
        ] + q("loon", "waar", "week", "tijd", "cv", "start"),
        "extra": ("Vanaf 17", "Ben je 17? Dan kun je ook gewoon achter de bar"),
    },
    {
        "slug": "partycatering", "wa_h2": "Zin in partycatering?", "f": "Partycatering", "functie": "Medewerker partycatering",
        "img": "runner.webp", "alt": "Medewerker dekt een lange tafel met glazen en bloemen voor een diner", "tag": "Feesten en festivals",
        "kort": "Tafels dekken, aanvullen en zorgen dat alles klaarstaat.",
        "title": "Vacature partycatering in Veghel, Gemert en Tilburg | TribeCrew",
        "desc": "Tafels dekken, aanvullen en afruimen op feesten en evenementen in Veghel, Gemert, Tilburg en Zoelen. Ervaring niet nodig, loon elke week uitbetaald.",
        "h1": "Medewerker partycatering",
        "lead": "Jij zet het feest klaar en houdt het draaiend. Je dekt de tafels, vult de bar en de buffetten aan en ruimt na afloop weer af.",
        "taken": ["Tafels dekken en de bar inrichten", "Buffet, borden en glazen klaarzetten", "Glazen, drank en eten aanvullen", "Afruimen en schoonhouden"],
        "jij": ["Je steekt de handen uit de mouwen, ook bij tillen en sjouwen", "Je ziet zelf wat er moet gebeuren"],
        "vraag": ("Wat doet een medewerker partycatering?", [
            "Je bent er van het klaarzetten tot het opruimen. Raken de glazen op bij de bar, moet er voorraad uit de opslag of is het buffet bijna leeg? Dan ben jij er al. Op festivals noemen ze dat vaak een runner.",
            "Er wordt flink gelopen, getild en gesjouwd, dus fijn als je daar zin in hebt. Ervaring heb je niet nodig. Na een paar diensten weet je precies waar alles ligt.",
        ]),
        "faq": [
            ("Is dit hetzelfde als runner?", "Ja, op festivals heet dit werk vaak runner. Je loopt met glazen, drank en eten tussen de opslag, de keuken en de bar. De officiële naam is medewerker partycatering."),
            ("Wat is het verschil met de bediening?", "In de bediening ben je vooral bij de gasten: bestellingen opnemen, serveren en afrekenen. In de partycatering zorg je dat alles klaarstaat en aangevuld blijft."),
        ] + q("erv", "loon", "waar", "week", "tijd", "cv", "groei"),
        "extra": None,
    },
    {
        "slug": "keukenhulp", "wa_h2": "Zin om in de keuken te helpen?", "f": "Keukenhulp", "functie": "Keukenhulp",
        "img": "keuken.webp", "alt": "Twee koks met zwart schort maken samen hapjes klaar", "tag": "Catering en evenementen",
        "kort": "Voorbereiden, afwas en helpen bij de uitgifte.",
        "title": "Vacature keukenhulp in Veghel, Gemert en Tilburg | TribeCrew",
        "desc": "Keukenhulp in Veghel, Gemert, Tilburg en Zoelen: voorbereiden, afwas en uitgifte. Geen ervaring nodig, tot €18,27 per uur all-in, wekelijks betaald.",
        "h1": "Keukenhulp",
        "lead": "Achter de schermen zorg jij dat de keuken blijft draaien. Je helpt met voorbereiden, houdt de afwas bij en helpt bij de uitgifte.",
        "taken": ["Helpen met eenvoudige voorbereiding", "Afwas en spoelkeuken draaiend houden", "Keuken en werkplek schoonhouden", "Helpen bij de uitgifte"],
        "jij": ["Keukenervaring is fijn, maar we leggen je alles uit", "Je werkt netjes en hygiënisch, ook als het druk is"],
        "vraag": ("Moet je kunnen koken om keukenhulp te worden?", [
            "Nee. Als keukenhulp help je met eenvoudige voorbereiding, hou je de afwas bij en help je bij de uitgifte. Het koken zelf hoort niet bij je taken.",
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
    "img": "pauze.webp", "alt": "Drie collega's in witte blouse, grijs schort en zwart pak voor de deur van de zaak",
    "title": "Vacatures horeca en evenementen, Veghel en Tilburg | TribeCrew",
    "desc": "Vacatures in Veghel, Gemert, Tilburg en Zoelen: bediening, bar, partycatering en keukenhulp. Ervaring niet nodig, elke week uitbetaald.",
    "h1": "Vacatures in de horeca",
    "lead": "Medewerker bediening, barkeeper, medewerker partycatering of keukenhulp. Je hebt geen ervaring nodig en je mag je vrienden meenemen.",
    "vraag": ("Welke vacature past bij jou?", [
        "Hou je van contact met gasten, dan past de bediening. Hou je van tempo en staat de rij je niet in de weg, kies dan de bar. Ben je graag bezig en steek je de handen uit de mouwen, dan is partycatering iets voor jou. Liever achter de schermen? Dan is keukenhulp je plek.",
            ]),
    "faq": [
        ("Ik zoek werk als runner, barmedewerker of afwasser. Waar moet ik zijn?", "Runner valt bij ons onder <a href=\"/vacatures/partycatering/\">partycatering</a>, barmedewerker is <a href=\"/vacatures/bar/\">barkeeper</a> en de afwas hoort bij <a href=\"/vacatures/keukenhulp/\">keukenhulp</a>. We gebruiken de officiële functienamen uit de horeca, dan weet je precies waar je op solliciteert."),
        ("Kan ik allround medewerker worden?", "Nieuwe mensen op weg helpen hoort bij Core Crew. Je begint dus in een van de vier functies en van daaruit kun je <a href=\"/groeien/\">doorgroeien</a>."),
        ("Kan ik meer dan één functie doen?", "Ja, dat kan. Zeg in je appje gewoon wat je allemaal leuk lijkt. Bij het kennismaken bespreken we wat je wilt doen."),
    ] + q("erv", "loon", "reis", "min", "waar", "week", "tijd", "leeftijd", "start", "sol"),
}

# ---------------------------------------------------------------- doelgroepen
DOELGROEPEN = [
    {
        "slug": "bijbaan", "nr": "Je zit op school", "kaarttitel": "Een bijbaan die past",
        "kaarttekst": "Werk op avonden en in het weekend, naast je studie of school. Jij geeft door wanneer je kunt, wij plannen daaromheen.",
        "img": "terras.webp", "alt": "Medewerker met een dienblad vol cocktails op een zonnig terras met parasols",
        "title": "Bijbaan in de horeca voor scholieren | TribeCrew",
        "desc": "Bijbaan naast school of studie? Werk op avonden en in het weekend in Veghel, Gemert, Tilburg of Zoelen. Geen ervaring nodig, elke week je loon.",
        "eb": "Voor scholieren en studenten", "h1": "Horecabijbaan naast school",
        "lead": "Je zit op school of je studeert en je wilt er wat bij verdienen. Bij TribeCrew werk je op avonden en in het weekend, op momenten dat het jou uitkomt.",
        "info_h2": "Een bijbaan bij TribeCrew",
        "info": [
            ("Wat is het?", "Een bijbaan in de horeca en op evenementen, naast school of je studie. Je werkt in Veghel, Gemert, Tilburg of Zoelen."),
            ("Wat doe je?", "Je kiest wat je leuk lijkt: bediening, bar, partycatering of keukenhulp. Ben je 17? Dan kun je ook gewoon achter de bar."),
            ("Wat krijg je?", "Een uurloon dat van je leeftijd afhangt: €10,05 per uur all-in met 17 jaar, €11,88 met 18 en €13,71 met 19. Elke week op je rekening."),
            ("Hoe gaat het?", "Jij geeft door wanneer je kunt, wij plannen daaromheen. Heb je een toetsweek of een drukke periode op school? Dan geef je dat gewoon door."),
        ],
        "vraag": ("Kun je als scholier zonder ervaring een bijbaan in de horeca krijgen?", [
            "Ja. Ervaring heb je niet nodig. We leren je wat je moet weten en je werkt samen met mensen die het vak kennen. Na een paar diensten weet je precies hoe het loopt.",
            "Ben je jonger dan 18? Dan gelden er wettelijke regels over hoe laat en hoe lang je mag werken en wat voor werk je mag doen. Daar houden we rekening mee als we je inplannen.",
        ]),
        "faq": [
            ("Hoeveel moet ik werken naast school?", "Minimaal één dag per week. Jij geeft door wanneer je kunt, wij plannen daaromheen. Zo past het naast school of je studie. Wil je alleen in de vakantie werken? Kijk dan bij <a href=\"/vakantiewerk/\">vakantiewerk</a>."),
            ("Kan ik in een toetsweek minder werken?", "Ja. Geef het op tijd door, dan houden we daar rekening mee in de planning."),
        ] + q("erv", "week", "reis", "jong", "leeftijd", "cv", "sol"),
    },
    {
        "slug": "tussenjaar", "nr": "Je hebt een tussenjaar", "kaarttitel": "Een jaar werken en leren",
        "kaarttekst": "Spaar voor je reis of je studie en doe ondertussen ervaring op. Hoeveel diensten er zijn, hangt af van het werk. Daar zijn we eerlijk over.",
        "img": "tussenjaar.webp", "alt": "Ober met zwart schort neemt een bestelling op bij gasten",
        "title": "Werken in je tussenjaar: horeca en festivals | TribeCrew",
        "desc": "Werken in je tussenjaar? Lees wat je bij TribeCrew kunt doen, wat je per leeftijd verdient en hoeveel diensten je kunt verwachten. Elke week uitbetaald.",
        "eb": "Voor je tussenjaar", "h1": "Werken in je tussenjaar",
        "lead": "Een jaar tussen school en studie, of gewoon een jaar om te werken en te sparen. Bij ons doe je ervaring op in de horeca en krijg je je loon elke week.",
        "info_h2": "Je tussenjaar bij TribeCrew",
        "info": [
            ("Wat is het?", "Werken op feesten, evenementen en in de horeca, met een vaste crew. Je meldt je aan voor de diensten die er zijn en die bij je passen."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Je kiest wat je leuk vindt en je leert het vak op de vloer."),
            ("Wat krijg je?", "Met 18 jaar €11,88 per uur all-in, met 19 jaar €13,71, met 20 jaar €15,99 en vanaf 21 jaar €18,27. Je vakantiegeld en vakantie-uren krijg je elke week meteen mee, dus je ziet precies wat je hebt verdiend."),
            ("Hoe gaat het?", "Je appt ons, we bellen terug en maken kennis. Je geeft door wanneer je kunt, wij plannen daaromheen."),
        ],
        "vraag": ("Kun je in je tussenjaar fulltime bij TribeCrew werken?", [
            "Dat kunnen we nu nog niet beloven. We zijn net begonnen en de ene week is er meer te doen dan de andere. Zoek je een volle werkweek, zeg dat dan bij het kennismaken. Dan hoor je eerlijk wat we wel en niet voor je hebben. Ernaast ergens anders werken mag ook.",
            "Je vakantiegeld en vakantie-uren krijg je elke week al mee. Zet dus zelf iets opzij voor je vrije weken.",
        ]),
        "faq": [
            ("Wat heb ik er later aan?", "Werken in een team, overzicht houden als het druk wordt en omgaan met gasten. Dat leer je op de vloer, en dat neem je mee naar je studie of je volgende baan."),
        ] + q("loon", "week", "erv", "groei", "start"),
    },
    {
        "slug": "horecaliefhebbers", "nr": "Je bent gek op horeca", "kaarttitel": "Doorgroeien in het vak",
        "kaarttekst": "Hou je van de sfeer, de drukte en het team? Dan kun je bij ons doorgroeien van Crew naar Captain of zelfs Chief.",
        "img": "tap.webp", "alt": "Barkeeper in het zwart aan het werk achter een bar met biertaps",
        "title": "Werken in de horeca en doorgroeien | TribeCrew",
        "desc": "Gek op horeca? Bij TribeCrew werk je in een vaste crew op festivals, evenementen en in de horeca, en kun je doorgroeien van Crew tot Chief.",
        "eb": "Voor horecaliefhebbers", "h1": "Horeca is je ding",
        "lead": "Hou je van de sfeer, de drukte en het team? Dan zit je bij TribeCrew goed. We bouwen aan een vaste ploeg en je kunt doorgroeien van Crew tot Chief.",
        "info_h2": "Horeca als vak",
        "info": [
            ("Wat is het?", "Een crew van mensen die van horeca houden en elkaar kennen. We werken op feesten, evenementen en in de horeca in Veghel, Gemert, Tilburg en Zoelen."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Heb je al eens achter de bar gestaan of in de bediening gewerkt, dan zetten we je daar graag op in. En je helpt nieuwe mensen op weg."),
            ("Wat krijg je?", "Je loon elke week uitbetaald, een vaste groep collega's en een groeipad van Crew naar Core Crew, Captain en Chief."),
            ("Hoe gaat het?", "Iedereen begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo."),
        ],
        "vraag": ("Kun je bij TribeCrew doorgroeien in de horeca?", [
            "Ja. Je begint als Crew. Daarna word je Core Crew: een vaste kracht die nieuwe mensen op weg helpt. Als Captain stuur je een klein team aan op de vloer, en als Chief ben je regiomanager en verantwoordelijk voor een hele regio. Ook dan sta je nog elke week zelf op de vloer.",
            "Bij TribeCrew staat de baas zelf ook op de vloer. Oprichter Bradley doet dit werk al sinds 2019 en draait nog steeds mee. Je werkt dus met mensen die weten hoe een drukke dienst voelt.",
        ]),
        "faq": [
            ("Werk ik met vaste collega's?", "Dat is wel de bedoeling. We bouwen een vaste groep, zodat je vaker met dezelfde collega's werkt, de plekken kent en weet wat je aan elkaar hebt."),
            ("Wie zit er achter TribeCrew?", "Bradley Shoolbred. Zelf ook een horecaliefhebber, die nog altijd meedraait op de vloer. Op <a href=\"/over-tribecrew/\">over ons</a> lees je zijn verhaal."),
        ] + q("cao", "loon", "week", "nieuw"),
    },
]

# ---------------------------------------------------------------- losse pagina's
LOONPAGINA = {
    "img": "tussenjaar.webp", "alt": "Ober met zwart schort neemt een bestelling op bij gasten",
    "title": "Horeca loon 2027 per leeftijd: wat verdien je? | TribeCrew",
    "desc": "Wat verdien je bij TribeCrew? Bekijk het uurloon per leeftijd, tot €18,27 all-in per uur en elke week uitbetaald.",
    "h1": "Wat verdien je in de horeca?",
    "lead": "Hier zie je per leeftijd wat je per uur krijgt. Vakantiegeld en vakantie-uren krijg je meteen mee, en je krijgt alles elke week uitbetaald.",
    "vraag": ("Hoeveel verdien je per uur bij TribeCrew?", [
        "Met 21 jaar of ouder verdien je €15,29 per uur. Daar komt 8% vakantiegeld bij, en over dat bedrag nog 10,64% voor je vakantie-uren. Samen is dat €18,27 per uur all-in.",
        "Ben je jonger, dan hangt het af van je leeftijd: €15,99 met 20 jaar, €13,71 met 19, €11,88 met 18 en €10,05 met 17, steeds all-in. Bij de meeste werkgevers spaar je vakantiegeld op en krijg je het één keer per jaar. Bij ons zit het gewoon elke week in je loon.",
    ]),
    "faq": [
        ("Waarom hangt mijn loon van mijn leeftijd af?", "Zo werkt het wettelijk minimumloon in Nederland: tot je 21e loopt het per jaar op."),
        ("Krijg ik toeslagen?", "In de bedragen op deze pagina zit geen toeslag voor de avond of het weekend. Of er voor jouw diensten een toeslag geldt, hoor je bij het kennismaken. Het staat ook in je contract, dus je weet het voordat je begint."),
    ] + q("allin", "week", "reis", "leeftijd"),
}

CREWPAGINA = {
    "img": "duo.webp", "alt": "Twee lachende collega's in het zwart achter de bar",
    "title": "Crew login: naar je diensten | TribeCrew",
    "desc": "Werk je bij TribeCrew? Log in en bekijk je diensten, geef je beschikbaarheid door of regel iets met ons.",
    "h1": "Naar je diensten",
    "lead": "Bekijk waar en hoe laat je werkt en geef door wanneer je kunt.",
}

FLEKSPAGINA = {
    "img": "runner.webp", "alt": "Medewerker dekt een lange tafel met glazen en bloemen voor een diner",
    "title": "Fleks: de planningsapp van TribeCrew | Zo werkt het",
    "desc": "Bij TribeCrew regel je je diensten in de Fleks-app: beschikbaarheid doorgeven, diensten kiezen, inchecken en je uren bijhouden. Zo werkt het.",
    "h1": "Je planning op zak",
    "lead": "Bij TribeCrew plannen we met Fleks. In die app geef je door wanneer je kunt, kies je je diensten en houd je je uren bij. Hier lees je stap voor stap hoe dat gaat.",
    "stappen": [
        ("Je wordt ingepland", "Wij kijken wie er het beste past en plannen je in. Je krijgt daar een melding van. Pas als je bent ingepland, is de dienst van jou."),
        ("Bereid je voor", "Bij je dienst staat wat je moet weten: het adres, hoe laat je er moet zijn, wat je aandoet en bij wie je je meldt."),
        ("Check in en uit", "Ben je er? Dan check je in met je telefoon. Aan het eind check je weer uit. Zo staan je tijden meteen goed."),
        ("Je uren worden nagekeken", "We kijken je uren na en geven ze door aan <a href=\"/staffable/\">Staffable</a>, dat je loon betaalt. Klopt er iets niet? Laat het weten, dan passen we het aan."),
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
        ("Moet ik elke dienst aannemen?", "Nee, maar we rekenen erop dat je minimaal één dag per week werkt, behalve als we vakantiewerk met je hebben afgesproken. Je geeft zelf door wanneer je kunt en je meldt je aan voor de diensten die bij je passen."),
        ("Ik ben ingepland, maar ik kan toch niet. Wat nu?", "Tot 48 uur voor je dienst kun je je afmelden. Ben je later of word je ziek, app of bel ons dan meteen."),
        ("Ik ben vergeten in of uit te checken. Is dat erg?", "Nee, maar laat het wel even weten. Dan zetten we je tijden goed voordat je uren worden doorgegeven."),
        ("Hoe zit het met mijn pauze?", "Je pauze is standaard onbetaald en gaat van je uren af. Is het op een dienst anders gelopen, dan kun je in de app een aanpassing aanvragen."),
        ("Kan ik onkosten doorgeven?", "Ja. Heb je kosten gemaakt die we van tevoren hebben afgesproken, zoals een OV-reis, dan dien je die in de app in met een foto van je bonnetje."),
        ("Ik ben niet zo handig met apps. Lukt het dan wel?", "Ja. We lopen het samen met je door, en daarna is het vooral een kwestie van een paar keer doen. Kom je er niet uit, dan app je ons."),
    ],
}

STAFFABLEPAGINA = {
    "img": "level-crew.webp", "alt": "Jonge medewerker bediening met een dienblad bij lachende gasten",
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
        ("Loonheffing", "De belasting over je loon. Die rekent Staffable voor je uit en betaalt die aan de Belastingdienst."),
        ("Pensioen en premies", "Wat er voor je pensioen en verzekeringen wordt ingehouden, als dat voor jou geldt."),
        ("Vakantiegeld en vakantie-uren", "Wat je daarvoor hebt gekregen. We betalen het meteen uit met je loon."),
        ("Netto", "Wat je echt op je rekening krijgt."),
    ],
    "vraag": ("Wie is je baas: TribeCrew of Staffable?", [
        "Op papier is Staffable je werkgever. Daar teken je je contract en daar komt je loon vandaan. Dat heet payroll.",
        "In de praktijk werk je bij TribeCrew. Wij hebben je aangenomen, plannen je in en staan met je op de vloer. Gaat er iets niet goed of wil je doorgroeien, dan praat je met ons.",
        "Waarom we het zo doen? Contracten, belasting en ziekmeldingen moeten kloppen. Staffable doet dat al meer dan twintig jaar voor horecabedrijven. Zo houden wij tijd over voor de crew.",
    ]),
    "faq": [
        ("Heb ik minder rechten als ik via een payroller werk?", "Nee. Je hebt een gewone arbeidsovereenkomst, met dezelfde wettelijke bescherming als wanneer je direct bij een werkgever in dienst bent. Welk uurloon je krijgt, staat op de pagina <a href=\"/loon/\">loon</a>."),
        ("Kost het mij geld dat Staffable ertussen zit?", "Nee. De kosten voor Staffable betaalt TribeCrew. Die gaan niet van je loon af."),
        ("Wanneer moet ik mijn gegevens doorgeven?", "Zodra je bent aangenomen. Je krijgt dan een uitnodiging, net als voor <a href=\"/fleks/\">Fleks</a>. Doe het liefst meteen, want pas als alles binnen is, kun je je eerste dienst draaien."),
        ("Wat voor contract krijg ik?", "Dat hangt af van hoeveel je wilt werken. Bij losse diensten hoort meestal een oproepcontract: dan heb je geen vast aantal uren per week. Je hoort wat voor jou geldt voordat je tekent."),
        q("week")[0],
        ("Waar vind ik mijn loonstrook en jaaropgave?", "In de app waar Staffable mee werkt. Die heet Tigris. Onderin tik je op Loonstrook. Je krijgt van Staffable te horen hoe je inlogt."),
        ("Wat is loonheffingskorting?", "Korting op de belasting over je loon. Je houdt er netto meer aan over. Je mag de korting maar bij één werkgever tegelijk gebruiken. Heb je twee banen, kies dan meestal de baan waar je het meest verdient."),
        ("Wat doe ik als ik ziek ben?", "Laat het eerst ons weten, dan regelen we je dienst. Bel daarna voor 10.00 uur met Staffable op 043 205 10 01. Zij regelen de ziekmelding verder met je."),
        ("Is Staffable hetzelfde als Fleks?", "Nee. <a href=\"/fleks/\">Fleks</a> is de app waarin je je diensten kiest en je uren bijhoudt. Staffable regelt je contract en je loon."),
    ],
}

GROEIPAGINA = {
    "img": "bar.webp", "alt": "Barman in het zwart tapt een biertje",
    "title": "Doorgroeien van Crew tot Chief | TribeCrew",
    "desc": "Bij TribeCrew begin je als Crew en groei je door naar Core Crew, Captain en Chief. Zo werkt het groeipad, stap voor stap en in je eigen tempo.",
    "h1": "Van Crew tot Chief",
    "lead": "Je begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je bij ons door. Stap voor stap, in je eigen tempo.",
    "vraag": ("Hoe groei je door van Crew naar Chief?", [
        "Door te laten zien dat je het kunt en wilt. Als Crew leer je hoe een bar, een zaal of een festivalterrein draait. Als Core Crew pak je zelf dingen op en help je nieuwe mensen op weg. Als Captain stuur je een klein team aan, en als Chief ben je regiomanager en verantwoordelijk voor een hele regio.",
        "We bouwen nu onze eerste crew op. Wie nu instapt, groeit mee: met elke nieuwe plek en elk nieuw evenement komen er kansen bij om door te groeien.",
    ]),
    "faq": [
        ("Staat een Chief zelf nog op de vloer?", "Ja, dat vinden we belangrijk. Een Chief draait minimaal één à twee keer per week zelf mee en is er zeker bij als er een groot evenement is. Zo blijf je weten hoe het werk echt gaat."),
        ("Heb ik ervaring nodig om door te groeien?", "Nee. Iedereen begint als Crew en leert het vak op de vloer, van mensen die het zelf elke week doen."),
    ] + q("nieuw", "start"),
}

SOLPAGINA = {
    "img": "runner.webp", "alt": "Medewerker dekt een lange tafel met glazen en bloemen voor een diner",
    "title": "Solliciteren bij TribeCrew: van appje tot eerste dienst",
    "desc": "Solliciteren bij TribeCrew gaat via WhatsApp. Stuur je naam en de functie die je leuk vindt, wij bellen terug. Een cv hoeft niet, maar geeft je wel meer kans.",
    "h1": "Van appje tot eerste dienst",
    "lead": "Solliciteren bij TribeCrew is simpel. Je stuurt een appje, we bellen terug en maken kennis. Een cv hoeft niet, maar met een cv maak je meer kans.",
    "vraag": ("Heb ik een cv nodig?", [
        "Het hoeft niet, je kunt reageren met alleen een appje. Stuur je wel een cv mee, dan maak je meer kans, want dan zien we sneller wat je al gedaan hebt en waar je goed past.",
        "Heb je nog niet gewerkt? Zet er dan je opleiding op en wat je naast school doet, zoals sport of vrijwilligerswerk.",
    ]),
    "faq": [
        ("Wat gebeurt er met mijn gegevens?", "We gebruiken ze alleen voor je sollicitatie. Hoe lang we ze bewaren en wat je rechten zijn, lees je in onze <a href=\"/privacy/\">privacyverklaring</a>."),
    ] + q("min", "afmeld", "id", "start"),
}

# Het team: op de homepage, op /team/ en op /over-tribecrew/. Iedereen die bij ons werkt mag erop,
# maar alleen echte mensen die het zelf goed vinden. Iemand toevoegen: foto in img/ zetten,
# tools/afbeeldingen.py draaien en hier een regel erbij. "tekst" is een eigen zin van die persoon.
TEAM = [
    {"naam": "Bradley Shoolbred", "rol": "Oprichter", "img": "bradley.webp",
     "tekst": "Een goed team en een volle tent, daar doe ik het voor. Je komt me gewoon tegen op de vloer."},
    # "tekst" is iets persoonlijks van die persoon zelf, nooit een functieomschrijving; zonder tekst staan er alleen naam en level
    {"naam": "Kevin van Krugten", "rol": "Chief", "img": "kevin.webp"},
    {"naam": "Gideon", "rol": "Core Crew"},
    {"naam": "Robert", "rol": "Core Crew"},
]

TEAMPAGINA = {
    # geen foto bovenaan: hier staan alleen echte mensen, geen modellen
    "title": "Het team van TribeCrew: maak kennis met de crew",
    "desc": "Maak kennis met de crew van TribeCrew. Iedereen die bij ons werkt, krijgt hier een eigen plek, van de eerste bijbaan tot regiomanager. Eén team, één taak.",
    "h1": "Eén team, één taak",
    "lead": "Samen zorgen dat de gast een topavond heeft. Daarom krijgt iedereen hier een eigen plek.",
    "info_h2": "Zo zorgen we voor elkaar",
    "info": [
        ("Je eerste dienst", "Afhankelijk van je ervaring krijg je een buddy. Die laat je zien waar alles staat en je kunt alles vragen."),
        ("Je naam", "We willen weten wie je bent, wat je leuk vindt en waar je goed in bent. Voor elke dienst weet je met wie je staat."),
        ("Als het druk wordt", "Dan springt er iemand bij. Loopt er iets mis, dan lossen we het samen op."),
        ("Als je meer wilt", "Je begint als Crew en kunt doorgroeien naar Core Crew, Captain en Chief. We kijken samen wat bij je past."),
    ],
    "vraag": ("Kom ik ook op deze pagina?", [
        "Ja, als jij dat leuk vindt. Iedereen die bij ons werkt krijgt een eigen plek, van je eerste bijbaan tot regiomanager. Nu zijn we nog met een paar.",
        "Je kiest zelf je foto en wat erbij staat. Wil je er liever niet op, of er later weer af? Eén appje en het is geregeld.",
    ]),
    "faq": [
        ("Moet ik met mijn foto op de site?", "Nee, je kiest zelf. Zonder foto kan ook: dan staat je voorletter er. En wil je er helemaal niet op, dan is dat ook goed."),
        ("Bij wie kan ik terecht als er iets is?", "Bij je aanspreekpunt op de vloer. En je kunt Bradley altijd appen."),
        ("Kan ik samen met een vriend of vriendin komen?", "Ja, leuk. Zet het erbij als je je aanmeldt, dan kijken we of jullie samen kunnen beginnen."),
    ] + q("buddy", "nieuw"),
}

OVERPAGINA = {
    "img": "bradley.webp", "alt": "Bradley Shoolbred, oprichter van TribeCrew, in een zwart TribeCrew-shirt",
    "title": "Over TribeCrew en oprichter Bradley Shoolbred | TribeCrew",
    "desc": "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca uit Oss, opgericht door Bradley Shoolbred. Hij staat zelf sinds 2019 op de vloer.",
    "h1": "Eén tribe, ontstaan op de vloer",
    "lead": "TribeCrew is een nieuwe crew voor festivals, evenementen en horeca. Opgericht door Bradley Shoolbred, die zelf ook gewoon meewerkt.",
    "vraag": ("Wat voor bedrijf is TribeCrew?", [
        "We zorgen voor mensen achter de bar, in de bediening, in de keuken en bij de catering. Daarvoor bouwen we aan een vaste ploeg die elkaar kent en op elkaar kan rekenen.",
        "Vanaf januari 2027 bouwen we het rustig op. Wie nu instapt, is er vanaf het begin bij.",
    ]),
    "faq": [
        ("Waar zit TribeCrew?", "Onze thuisbasis is Oss. We werken nu <a href=\"/werkgebied/\">in Veghel, Gemert, Tilburg en Zoelen</a>."),
        ("Sinds wanneer bestaat TribeCrew?", "We zijn begonnen rond de jaarwisseling van 2026 op 2027 en bouwen nu onze eerste crew op."),
        ("Wat betekent \"Eén tribe\"?", "Dat je erbij hoort. We bouwen aan een vaste groep mensen die elkaar kennen en voor elkaar gaan."),
    ] + q("nieuw", "contact"),
}

# Labels onder de knoppen op de homepage: (tekst, link)
STICKERS = [("Vanaf 17", "/bijbaan-17-jaar/"), ("Kom met vrienden", "#aanmelden"), ("Ervaring niet nodig", "/horeca-zonder-ervaring/"),
            ("1 team", "/team/")]

# Hoe een dienst verloopt, per functie: (klaarzetten, als het druk is, afsluiten)
DIENST = {
    "bediening": ("Je zet de tafels klaar en hoort wat er vandaag op de kaart staat.", "Je brengt drankjes en eten rond, ruimt tafels af en houdt je gasten in de gaten.", "Je maakt de zaal weer netjes. Daarna check je uit en staan je uren erin."),
    "bar": ("Je vult de koeling, zet glazen klaar en kijkt waar alles staat.", "Tappen, inschenken en afrekenen. Raakt er iets op, dan vult een collega aan.", "Bar schoon, koeling bijgevuld. Daarna check je uit en staan je uren erin."),
    "partycatering": ("Je dekt de tafels, richt de bar in en zet het buffet klaar.", "Glazen, drank en eten aanvullen, zodat de rest door kan.", "Je ruimt af en maakt alles weer schoon. Daarna check je uit en staan je uren erin."),
    "keukenhulp": ("Je zet spullen klaar en helpt met de eenvoudige voorbereiding.", "Je helpt bij de uitgifte en houdt de afwas en spoelkeuken draaiend.", "Je maakt de keuken en je werkplek schoon. Daarna check je uit en staan je uren erin."),
}

# Tijdlijn van Bradley op Over ons
TIJDLIJN = [
    ("2019", "Eerste diensten", "Voor mezelf begonnen. Achter de bar en in de bediening."),
    ("Bar", "De bar draaiend houden", "Mensen uitleggen wat er moet gebeuren en zorgen dat het blijft lopen als het vol staat."),
    ("Vloer", "Supervisor", "Verantwoordelijk voor het team op de vloer en het aanspreekpunt voor de organisatie van het evenement."),
    ("Nu", "TribeCrew", "Mijn eigen crew, met mensen die ik zelf ken."),
]

# Voorbeeldgesprek bij Solliciteren (verzonnen, staat er ook bij). True = de sollicitant
GESPREK = [
    (True, "Hoi TribeCrew! Ik wil me graag aanmelden. Achter de bar lijkt me leuk. Ik ben 18 en woon in Uden. Groetjes, Sam"),
    (False, "Hoi Sam, leuk dat je appt! Kunnen we morgen even bellen?"),
    (True, "Ja, na 16.00 uur kan ik. Mag een vriend van mij zich ook aanmelden?"),
    (False, "Tuurlijk! Laat hem ons ook een appje sturen."),
    ("tijd", "Na het kennismaken"),
    (False, "Leuk dat je erbij komt! Je krijgt een uitnodiging voor Fleks en Staffable. Daarna kun je je aanmelden voor je eerste dienst. Bij je eerste dienst loopt er een buddy met je mee."),
    (True, "Top, ik ga meteen kijken!"),
]

# ---------------------------------------------------------------- waar we werken
# Eén pagina, alleen plaatsen waar nu diensten zijn. Losse stadspagina's zijn weg: daar is nog geen vast werk.
WERKGEBIED = {
    "img": "duo.webp", "alt": "Twee lachende collega's in het zwart achter de bar",
    "title": "Horecawerk in Veghel, Gemert, Tilburg en Zoelen | TribeCrew",
    "desc": "TribeCrew werkt nu in Veghel, Gemert, Tilburg en Zoelen, met Oss als thuisbasis. Lees ook wat het betekent als je verder weg woont.",
    "h1": "Hier werken we nu",
    "lead": "In Veghel, Gemert, Tilburg en Zoelen. Je ziet hier alleen de plekken waar nu echt werk is.",
    "info_h2": "Waar het werk is",
    "info": [
        ("Veghel", "Hier staan we nu het vaakst, op evenementen en in de horeca."),
        ("Gemert", "Feesten en evenementen."),
        ("Tilburg", "Catering en horeca."),
        ("Zoelen", "Feesten en evenementen. Het ligt in Gelderland, vlak bij Tiel."),
    ],
    "vraag": ("Hebben jullie ook diensten in Eindhoven, Den Bosch of Breda?", [
        "Nee, daar hebben we nu geen vaste diensten. Er kan een keer een losse klus zijn, maar daar kun je niet op rekenen. Komt er een plek bij waar we vaker werken, dan zetten we die op deze pagina.",
        "Woon je daar en wil je wel naar een van onze plekken reizen, dan kun je je gewoon aanmelden.",
    ]),
    "faq": [
        ("Moet ik in de buurt wonen?", "Nee. Vertel bij het kennismaken hoe je reist, dan kijken we samen of het past."),
        ("Weet ik vooraf waar ik moet zijn?", "Ja. Bij elke dienst in <a href=\"/fleks/\">Fleks</a> staat het adres. Je ziet dat voordat je je aanmeldt voor de dienst."),
    ],
}

# Voor ouders die meekijken: alleen feiten die ook elders op de site staan
OUDERS = {
    "img": "bradley.webp", "alt": "Bradley Shoolbred, oprichter van TribeCrew, in een zwart TribeCrew-shirt",
    "title": "Voor ouders: werken bij TribeCrew vanaf 17 jaar | TribeCrew",
    "desc": "Wil je zoon of dochter bij TribeCrew werken? Lees wie we zijn, wat iemand van 17 mag doen, hoe laat de dienst stopt en hoe contract en loon geregeld zijn.",
    "h1": "Werkt je kind straks bij ons?",
    "lead": "Goed dat je even meekijkt. Hier lees je met wie je te maken hebt, wat iemand van 17 mag doen en hoe we het contract en het loon regelen.",
    "info_h2": "Wat je wilt weten",
    "info": [
        ("Wie zijn wij?", "TribeCrew is een nieuwe horecacrew uit Oss. Ik werk sinds 2019 in de horeca en op evenementen, en ik werk zelf mee. Heb je een vraag, dan bel of app je gewoon met mij.", "Hoi, ik ben Bradley"),
        ("Hoe laat stopt de dienst?", "Onder de 18 mag je niet werken tussen 23.00 en 6.00 uur. De dienst stopt dus voor 23.00 uur, ook als het feest doorgaat. Daarna is er minstens 12 uur rust.", "Voor 23.00"),
        ("En school?", "Je kind geeft zelf door op welke dagen het kan. Wettelijk is het maximum met 17 jaar 9 uur per dag, en over vier weken gemiddeld 40 uur per week.", "Gaat voor"),
        ("Mag dat, achter de bar?", "Alcohol schenken mag in de horeca vanaf 16 jaar. Zelf drinken mag niet onder de 18. We leren iedereen hoe je om een legitimatie vraagt.", "Ja, dat mag"),
        ("Wie let er op?", "Wie weinig ervaring heeft, krijgt bij de eerste dienst een buddy. Daarna werk je samen met mensen die het vak kennen. Gevaarlijk werk mag niet met 17.", "Een buddy"),
        ("Wat verdient mijn kind?", "Per uur met 17 jaar, inclusief vakantiegeld en vakantie-uren. Met 18 jaar is dat €11,88. Het loon komt elke week, met €0,23 per kilometer reiskosten.", "€10,05"),
    ],
    "vraag": ("Hoe zit het met het contract?", [
        "Je kind krijgt een gewone arbeidsovereenkomst via Staffable, onze payroller. Staffable regelt ook de loonstrook en de belasting. Op de vloer werkt je kind met TribeCrew.",
    ]),
    "faq": [
        ("Welke gegevens hebben jullie nodig?", "Voor de aanmelding alleen een naam, een leeftijd en een woonplaats. Een ID en BSN zijn pas nodig als je kind is aangenomen. Hoe we daarmee omgaan, staat in onze <a href=\"/privacy/\">privacyverklaring</a>."),
        ("Hoe komt mijn kind er en weer thuis?", "Dat bespreken we bij het kennismaken. We werken in Veghel, Gemert, Tilburg en Zoelen. Het adres van een dienst staat vooraf in <a href=\"/fleks/\">de app</a>, dus je weet altijd waar het is."),
        ("Mijn kind is ziek. Wat nu?", "Laat het ons meteen weten, dan regelen we de dienst. De ziekmelding zelf loopt via <a href=\"/staffable/\">Staffable</a>."),
        ("Kan ik eerst zelf met jullie praten?", "Natuurlijk. App of bel Bradley op 06 11 16 81 59."),
    ],
}

# Oude adressen die nu doorsturen
OMLEIDINGEN = {
    "vacatures/allround-runner/": "/vacatures/partycatering/",
    "app-en-payroll/": "/fleks/",
    "blog/": "/crew-stories/",
    "blog/bier-tappen/": "/crew-stories/bier-tappen/",
    "blog/achter-de-festivalbar/": "/crew-stories/achter-de-festivalbar/",
    "blog/eerste-festivaldienst/": "/crew-stories/eerste-festivaldienst/",
    "blog/bradley/": "/crew-stories/bradley/",
    "werkgebied/oss/": "/werkgebied/",
    "werkgebied/uden/": "/werkgebied/",
    "werkgebied/veghel/": "/werkgebied/",
    "werkgebied/oss-uden-veghel/": "/werkgebied/",
    "werkgebied/den-bosch/": "/werkgebied/",
    "werkgebied/eindhoven/": "/werkgebied/",
    "werkgebied/tilburg/": "/werkgebied/",
    "werkgebied/breda/": "/werkgebied/",
}


# ---------------------------------------------------------------- pagina's voor veelgezochte vragen
# Alleen feiten van de site zelf; de regels voor jongeren komen van ondernemersplein.overheid.nl (dec 2026).
ZOEKPAGINAS = [
    {
        "slug": "werken-op-festivals", "kaarttitel": "Werken op festivals", "kaarttekst": "Welk werk er is, hoe een dienst loopt en wanneer je je het beste kunt melden.",
        "img": "duo.webp", "alt": "Twee lachende collega's in het zwart achter de bar",
        "title": "Werken op festivals: zo kom je erbij | TribeCrew",
        "desc": "Werken op een festival? Bar, bediening, catering of keuken. Vanaf 17 jaar, ervaring niet nodig en elke week je loon. Lees hoe het werkt.",
        "eb": "Festivalwerk", "h1": "Werken op festivals",
        "lead": "Muziek, drukte en samen met je crew de avond draaien. TribeCrew bouwt nu de ploeg op. Op welke festivals we staan, is nog niet bekend.",
        "info_h2": "Zo ziet festivalwerk eruit",
        "info": [
            ("Wat kun je doen?", "Achter de bar tappen en afrekenen, in de partycatering zorgen dat alles aangevuld blijft (op festivals heet dat vaak runner), in de bediening of in de keuken helpen. Je kiest wat je leuk lijkt."),
            ("Hoe loopt een dienst?", "Je weet vooraf waar je moet zijn, hoe laat en bij wie je je meldt. Je krijgt uitleg, je werkt met je crew de drukte door en je ruimt samen op."),
            ("Wat krijg je?", "Een uurloon per leeftijd: van €10,05 per uur all-in met 17 jaar tot €18,27 vanaf 21 jaar. Elke week op je rekening."),
            ("Wanneer melden?", "Nu al. De meeste festivals zijn van het voorjaar tot het einde van de zomer. Meld je op tijd, dan kun je kennismaken voordat de drukte begint."),
        ],
        "vraag": ("Hoe kom je aan werk op een festival?", [
            "Stuur ons een appje met je naam en wat je leuk lijkt. We bellen of appen je terug, maken kennis en regelen je contract. Daarna geef je in de Fleks-app door wanneer je kunt werken en kies je je diensten.",
            "Ervaring heb je niet nodig. Rustig starten kan ook: begin in de partycatering of in de bediening bij een kleiner feest en pak later een drukke festivalbar mee. Wie nu instapt, is er vanaf het begin bij.",
        ]),
        "faq": [
            ("Welke functie past bij mij op een festival?", "Hou je van tempo en contact met gasten, dan is <a href=\"/vacatures/bar/\">de bar</a> iets voor jou. Loop je liever rond en wil je van alles doen, kijk dan bij <a href=\"/vacatures/partycatering/\">partycatering</a>. Sta je liever achter de schermen, dan is <a href=\"/vacatures/keukenhulp/\">keukenhulp</a> een goede plek."),
            ("Wat neem je mee naar een festivaldienst?", "Je zwarte broek en zwarte T-shirt, dichte schoenen waar je lang op kunt staan, je ID en genoeg water. Is er meer nodig, dan hoor je dat vooraf."),
            ("Kan ik samen met vrienden werken?", "Meld je allebei aan en tik in het formulier aan dat je samen komt. Als het past in de planning, kijken we of jullie samen ingedeeld kunnen worden. Beloven kunnen we dat niet."),
            ("Weten jullie al op welke festivals ik sta?", "Nog niet. Zodra diensten bekend zijn, zie je ze in <a href=\"/fleks/\">Fleks</a>."),
        ] + q("leeftijd", "week", "erv", "sol"),
    },
    {
        "slug": "bijbaan-17-jaar", "kaarttitel": "Bijbaan met 17 jaar", "kaarttekst": "Wat je mag doen, hoe laat je mag werken en wat je verdient.",
        "img": "level-crew.webp", "alt": "Jonge medewerker bediening met een dienblad bij lachende gasten",
        "title": "Bijbaan 17 jaar in de horeca: regels en loon 2027 | TribeCrew",
        "desc": "Ben je 17 en zoek je een bijbaan in de horeca? Lees wat je mag doen, tot hoe laat je mag werken en wat je verdient. Ook achter de bar.",
        "eb": "Vanaf 17 jaar", "h1": "Bijbaan in de horeca als je 17 bent",
        "lead": "Bij TribeCrew kun je met 17 in de bediening, in de partycatering, in de keuken en ook gewoon achter de bar aan de slag.",
        "info_h2": "Dit mag en dit verdien je",
        "info": [
            ("Wat mag je doen?", "Bijna al het werk in de horeca. Achter de bar alcohol schenken mag ook, want daarvoor moet je minstens 16 zijn. Zelf drinken mag niet onder de 18. Gevaarlijk werk mag je niet doen."),
            ("Wat verdien je?", "Met 17 jaar €8,41 per uur. Met 8% vakantiegeld en je vakantie-uren erbij is dat €10,05 all-in, elke week uitbetaald. Word je 18, dan gaat dat naar €11,88."),
        ],
        "vraag": ("Mag je met 17 jaar achter de bar werken?", [
            "Ja. Vanaf 16 jaar mag je in de horeca alcohol schenken. Bij TribeCrew kun je vanaf 17 jaar achter de bar staan. Je werkt samen met mensen die ervaring hebben en je krijgt eerst uitleg.",
            "Verkoop je alcohol, dan check je de leeftijd van je gast. Onder de 18 krijgt niemand alcohol mee, ook niet als het een bekende is. Hoe je dat netjes doet, leren we je.",
        ]),
        "faq": [
            ("Mag ik met 17 jaar op een festival werken?", "Ja, zolang je dienst voor 23.00 uur stopt. Daar plannen we op. Lees ook hoe <a href=\"/werken-op-festivals/\">werken op festivals</a> eruitziet."),
            ("Ik ben 16. Kan ik ook komen werken?", "Onze loontabel begint bij 17 jaar. App ons gerust, dan kijken we wat er kan of houden we contact tot je 17 bent."),
            ("Mijn ouders willen meer weten. Waar kunnen ze kijken?", "Op <a href=\"/voor-ouders/\">de pagina voor ouders</a>. Daar staat wie we zijn, hoe laat je dienst stopt en hoe je contract en loon geregeld zijn."),
            ("Waar staan deze regels?", "Op <a href=\"https://ondernemersplein.overheid.nl/wetten-en-regels/regels-voor-arbeid-door-jongeren/\" rel=\"noopener\">Ondernemersplein van de overheid</a>. Verandert er iets, dan houden we ons aan de nieuwe regels."),
        ] + q("erv", "week", "cv", "sol"),
    },
    {
        "slug": "vakantiewerk", "kaarttitel": "Vakantiewerk", "kaarttekst": "Werken in de zomer, met kerst of rond carnaval, en daarna doorgaan als je wilt.",
        "img": "buffet.webp", "alt": "Cateraar met schort achter een buffet onder lampjes",
        "title": "Vakantiewerk in de horeca in Veghel en Tilburg | TribeCrew",
        "desc": "Vakantiewerk in Veghel, Gemert, Tilburg of Zoelen? Werk op evenementen, feesten en in de horeca. Vanaf 17 jaar, zonder ervaring en elke week je loon.",
        "eb": "In je vakantie", "h1": "Vakantiewerk in de horeca",
        "lead": "Vrij van school en zin om te verdienen? Werk in je vakantie in de horeca en op evenementen. Jij geeft door wanneer je kunt.",
        "info_h2": "Werken in je vakantie",
        "info": [
            ("Ga je zelf nog weg?", "Geef die weken door, dan plannen we je dan niet in."),
            ("Wat doe je?", "Bediening, bar, partycatering of keukenhulp. Je krijgt uitleg voor je begint, dus ervaring is niet nodig."),
            ("Wat verdien je?", "Een uurloon per leeftijd: €10,05 per uur all-in met 17 jaar, €11,88 met 18, €13,71 met 19, €15,99 met 20 en €18,27 vanaf 21."),
            ("En daarna?", "Bevalt het, dan blijf je gewoon in de crew. Je draait dan mee op avonden en in het weekend, naast school of je studie."),
        ],
        "vraag": ("Wanneer moet je je aanmelden voor vakantiewerk?", [
            "Het liefst een paar weken voordat je vakantie begint. Dan is er tijd om kennis te maken, je contract te regelen en je alvast een keer mee te laten draaien als er dan een dienst is.",
            "Voor de zomer kun je je in het voorjaar al melden. Hoeveel diensten er in een vakantie zijn, hangt af van wat er te doen is.",
        ]),
        "faq": [
            ("Kan ik alleen in de vakantie werken?", "Ja. Normaal vragen we minimaal één dag per week, maar voor vakantiewerk maken we een uitzondering. Zeg het als je je meldt, dan spreken we af in welke weken je werkt."),
            ("Hoeveel uur kan ik werken?", "Dat hangt af van wat er te doen is en van je leeftijd. Ben je 17, dan gelden er <a href=\"/bijbaan-17-jaar/\">regels voor je werktijden</a>."),
            ("Krijg ik ook vakantiegeld als ik kort werk?", "Ja. Je 8% vakantiegeld en je vakantie-uren zitten elke week al bij je loon. Je hoeft er dus niet op te wachten."),
        ] + q("week", "erv", "leeftijd", "sol"),
    },
    {
        "slug": "horeca-zonder-ervaring", "kaarttitel": "Horeca zonder ervaring", "kaarttekst": "Nog nooit in de horeca gewerkt? Zo begin je en dit leer je als eerste.",
        "img": "terras.webp", "alt": "Medewerker met een dienblad vol cocktails op een zonnig terras met parasols",
        "title": "Werken in de horeca zonder ervaring | TribeCrew",
        "desc": "Horecawerk zonder ervaring? Bij TribeCrew leer je het op de vloer, samen met mensen die het vak kennen. Lees hoe je eerste diensten gaan.",
        "eb": "Eerste keer horeca", "h1": "Horecawerk zonder ervaring",
        "lead": "Iedereen heeft een eerste dienst. Je hoeft nog niks te kunnen met een dienblad of een tap. Wel moet je zin hebben, op tijd komen en vragen durven stellen.",
        "info_h2": "Zo begin je",
        "info": [
            ("Wat moet je kunnen?", "Op tijd komen, vriendelijk zijn en aanpakken. De rest leer je op de vloer, van mensen die het vak kennen."),
            ("Wat leer je eerst?", "Een dienblad dragen, een biertje tappen, een tafel afruimen en gasten groeten. Na een paar diensten gaat dat vanzelf."),
            ("Wie helpt je?", "Bij je eerste dienst loopt er een buddy met je mee. Die laat je zien hoe het werkt. Weet je iets niet, dan vraag je het. Dat is heel normaal."),
            ("Wat verdien je?", "Hetzelfde als ieder ander van jouw leeftijd zonder vakdiploma: €10,05 per uur all-in met 17 jaar tot €18,27 vanaf 21 jaar. Elke week op je rekening."),
        ],
        "vraag": ("Welke horecafunctie is het makkelijkst om mee te beginnen?", [
            "Partycatering en keukenhulp zijn fijn om mee te starten. Bij partycatering breng, haal en vul je aan, en zie je meteen hoe een bar of zaal werkt. In de keuken help je met voorbereiden, uitgifte en de afwas.",
            "Wil je liever direct tussen de gasten staan, dan kan dat ook in de bediening of achter de bar. Je krijgt uitleg en begint met de simpele dingen.",
        ]),
        "faq": [
            ("Wat zet ik in mijn cv als ik nog niet gewerkt heb?", "Je opleiding en wat je naast school doet, zoals een sport, vrijwilligerswerk of helpen bij een vereniging. Daar zien we ook aan of je kunt samenwerken."),
            ("Heb ik een diploma nodig?", "Nee, je hebt geen horecadiploma nodig om bij ons te beginnen."),
            ("Kan ik daarna meer gaan doen?", "Ja. Wie het kan en wil, groeit door van Crew naar Core Crew, Captain en Chief. Lees meer over <a href=\"/groeien/\">doorgroeien</a>."),
        ] + q("buddy", "uitleg", "leeftijd", "week", "sol"),
    },
]

# Voor klanten die mensen zoeken. Geen prijzen, klantnamen of beloftes over aantallen; niets over Wtta of keurmerken.
KLANTEN = {
    "img": "bediening.webp", "alt": "Twee lachende medewerkers bediening met dienbladen vol drankjes op een feest",
    "title": "Horecapersoneel voor je evenement of zaak | TribeCrew",
    "desc": "Mensen nodig voor de bar, bediening, catering of keuken? TribeCrew werkt in Veghel, Gemert, Tilburg en Zoelen. App Bradley en hij zegt eerlijk wat er kan.",
    "h1": "Horecapersoneel dat er zin in heeft",
    "lead": "Voor achter de bar, in de bediening, bij de catering en in de keuken. Vertel wat je nodig hebt, dan hoor je binnen 24 uur of het kan.",
    "kort": [
        ("Binnen 24 uur", "hoor je of het kan"),
        ("Vanaf 3 uur", "per persoon, per dienst"),
        ("Prijs vooraf", "voordat je ja zegt"),
        ("Eén nummer", "je belt of appt met Bradley"),
    ],
    # (foto, titel, tekst, denk aan, keuze in het formulier)
    "soorten": [
        ("cocktail", "Feest of bruiloft", "Jij viert het mee met je gasten. Wij zorgen dat de glazen vol zijn en de lege van tafel gaan.", ["Bar", "Bediening", "Garderobe"], "feest"),
        ("inschenken", "Evenement of festival", "Veel gasten tegelijk en een rij die door moet lopen. Daar zijn genoeg handen voor nodig, voor en achter de bar.", ["Bar", "Runner", "Captain"], "evenement"),
        ("terras", "Café, restaurant of terras", "Een druk weekend, mooi weer of een gat in je rooster. Onze mensen draaien mee met jouw eigen team.", ["Bediening", "Bar", "Afwas"], "zaak"),
        ("buffet", "Diner of catering", "Tafels dekken, het buffet aanvullen, uitserveren en na afloop weer netjes achterlaten.", ["Partycatering", "Bediening", "Keukenhulp"], "diner"),
    ],
    # (foto, titel, tekst, taken, naam in het formulier)
    "functies": [
        ("bar", "Achter de bar", "Houdt de rij in beweging en maakt er een praatje bij.", ["Tappen, inschenken en afrekenen", "De koeling aanvullen voordat hij leeg is", "Bij twijfel om een ID vragen"], "Bar"),
        ("level-crew", "Bediening", "Vaak de eerste die je gasten zien en de laatste die gedag zegt.", ["Bestellingen opnemen en uitserveren", "Zien wie er droogstaat, ook zonder opgestoken hand", "Afruimen terwijl het feest doorgaat"], "Bediening"),
        ("runner", "Partycatering", "Van een lege zaal naar een gedekte tafel, en weer terug.", ["Tafels dekken en bar inrichten", "Buffet en glazen aanvullen", "Na afloop opruimen"], "Partycatering"),
        ("keuken", "Keukenhulp", "Zorgt dat de kok kan koken en de borden de deur uit gaan.", ["Helpen met voorbereiden", "Helpen met uitgeven", "De afwas laten doorlopen"], "Keukenhulp"),
    ],
    # zonder foto, onder de vier kaarten
    "meer": [
        ("Runner", "Loopt met glazen, drank en eten tussen de opslag, de keuken en de bar."),
        ("Gastheer of gastvrouw", "Je gasten worden bij de deur begroet, ook als jij nog binnen bezig bent."),
        ("Garderobe", "Scheelt een rij bij de deur, vooral als iedereen tegelijk naar huis wil."),
        ("Afwas", "Voorkomt dat je halverwege de avond zonder schone glazen staat."),
        ("Specialist", "Zoek je een cocktailbartender, een barista of iemand voor de kassa? Dat kan in overleg."),
    ],
    # keuzes in het aanvraagformulier
    "kies": ["Bediening", "Bar", "Partycatering", "Keukenhulp", "Runner", "Gastheer of gastvrouw", "Garderobe", "Afwas", "Captain", "Chief", "Specialist in overleg"],
    # (waarde, naam op de knop, in het appje: ik zoek mensen voor ...)
    "soortkies": [("feest", "Feest of bruiloft", "mijn feest of bruiloft"), ("evenement", "Evenement of festival", "mijn evenement"),
                  ("zaak", "Café, restaurant of terras", "mijn zaak"), ("diner", "Diner of catering", "een diner of catering"), ("anders", "Iets anders", "")],
    "bradley": {
        "h2": "Je belt met iemand die zelf in de horeca staat",
        "p": ["Bradley werkt sinds 2019 op de vloer. Hij weet hoe het is als de bar vol staat, de glazen opraken en er ook nog een vat leeg is. Daarom vraagt hij eerst hoe jouw avond eruitziet, en dan pas hoeveel mensen je wilt.",
              "TribeCrew is nieuw. Dat zeggen we er gewoon bij. Je hoort dus eerlijk wat er kan. Lukt het niet op jouw datum, dan weet je dat op tijd en kun je verder zoeken."],
    },
    # leiding op de vloer: (foto, naam, wanneer, tekst, voordelen, naam in het formulier)
    "leiding_h2": "Wie houdt het overzicht?",
    "leiding_p": "Jij wilt bij je gasten zijn en niet de hele avond vragen van personeel beantwoorden. Neem daarom leiding mee.",
    "leiding": [
        ("regiomanager", "Captain", "Vanaf ongeveer 8 mensen", "Een Captain werkt gewoon mee en stuurt ondertussen de ploeg aan.",
         ["Verdeelt de taken en houdt het overzicht", "Ziet waar het druk wordt en schuift mensen door", "Jij hebt één iemand op de vloer voor al je vragen"], "Captain"),
        ("chief", "Chief", "Voor grote evenementen", "Een Chief is verantwoordelijk voor de hele crew, ook als die op meer plekken staat. Kevin van Krugten is onze Chief.",
         ["Houdt alle bars en plekken tegelijk in de gaten", "De Captains kunnen bij de Chief terecht, en jij ook", "Gaat er iets mis, dan pakt de Chief het op en kun jij door"], "Chief"),
    ],
    # zorg van een klant en ons antwoord
    "alsdan": [
        ("Wat als er iemand ziek wordt?", "Dan bellen we je meteen en zoeken we vervanging. Jij hoeft niet zelf rond te bellen."),
        ("Wat als het niet goed gaat met iemand?", "Zeg het meteen tegen de Captain, of bel Bradley. Daar mag je ons op aanspreken, en dan lossen we het samen op."),
        ("Weet de crew wel wat ze moeten doen?", "Ja. Ze krijgen vooraf uitleg over de plek, de taken en jouw huisregels. Wie net begint, heeft een buddy naast zich."),
        ("Wat als jullie het niet kunnen?", "Dan hoor je dat meteen. We beloven alleen wat we waar kunnen maken."),
    ],
    # zekerheid voor een opdrachtgever. Staffable noemen we hier bewust niet bij naam.
    # LET OP: de regel over de overgangsregeling is opgegeven door Bradley op 2 januari 2027, de bevestiging hebben we niet gezien.
    "zeker_h2": "Dit is al <em>geregeld</em>",
    "zeker_p": "Je haalt mensen in huis die je nog niet kent. Dan wil je weten dat het goed zit, op de vloer en op papier.",
    "zeker": [
        ("Jij krijgt er geen personeelszaken bij", "Onze crew staat niet bij jou op de loonlijst.", [
            ("Contract", "Iedereen heeft een contract voordat hij bij jou begint."),
            ("Loon en belasting", "Loon, belasting, premies en pensioen worden voor je geregeld. Het zit in de prijs."),
            ("Ziek", "Het loon bij ziekte is niet voor jouw rekening."),
            ("Ervaring", "De loonadministratie ligt bij een partij die dat al meer dan twintig jaar voor de horeca doet."),
        ]),
        ("Je weet wie er staat", "Ook als het je eerste keer met ons is.", [
            ("Gecheckt", "Van iedereen is het ID gecontroleerd voor de eerste dienst."),
            ("Namen vooraf", "Je weet wie er komt en hoe laat, en kunt dat meteen in je administratie zetten."),
            ("Leeftijd", "Is iemand 17, dan plannen we binnen de regels voor die leeftijd."),
        ]),
    ],
    "gedaan_h3": "Wat we al doen",
    "gedaan": [
        ("4", "plekken waar we nu werken: Veghel, Gemert, Tilburg en Zoelen"),
        ("2019", "sinds dat jaar staat Bradley zelf op de vloer"),
        ("Wtta", "we vallen onder de overgangsregeling van de nieuwe wet voor het uitlenen van personeel"),
    ],
    "stappen": [
        ("Jij vertelt wat je zoekt", "Vul hieronder je aanvraag in, of bel gewoon even. Weet je nog niet hoeveel mensen je nodig hebt? Dan denken we mee."),
        ("We bellen binnen 24 uur", "We nemen je avond door: wat er moet gebeuren, hoe laat, en of we er de juiste mensen voor hebben."),
        ("Je krijgt een voorstel", "Met de functies, de tijden en de prijs. Ben je akkoord, dan plannen we de crew in en krijg je de namen."),
        ("De crew staat er", "In zwarte kleding en met uitleg over jouw plek. Wie bij ons begint, loopt de eerste dienst met een buddy mee."),
    ],
    "wij": ["Vooraf zeggen wie ervaring heeft en wie nog leert", "Doorgeven wie er komt en hoe laat", "Crew in zwarte kleding, of in die van jou",
            "Uitleg vooraf over de plek, de taken en je huisregels", "De uren bijhouden in onze planning", "Vervanging zoeken als er iemand uitvalt"],
    "jij": ["Wat voor avond het is en hoeveel gasten je verwacht", "Waar de crew zich meldt en kan parkeren", "Wat er geschonken en geserveerd wordt", "Wie er op de dag zelf het aanspreekpunt is", "Of jij een maaltijd regelt bij een dienst vanaf 6 uur",
            "Of er iets bijzonders is, zoals een allergie of een eigen kassa"],
    "zonder": [("Geen aanbetaling", "Je betaalt achteraf, binnen 14 dagen na de factuur."), ("Geen rekening die niet klopt", "Na de dienst teken jij de uren af. Die uren komen op de factuur."),
               ("Geen toeslag in het weekend", "Ook voor een avond of nacht betaal je niet extra. Alleen op een feestdag ligt de prijs hoger.")],
    # rekenhulp: per klus een voorbeeldzin om mee te beginnen, een eigen tip en het aantal gasten per medewerker (vuistregel).
    # (waarde, op de knop, op de bon, voorbeeldzin, tip, gasten, uren, keuze in het formulier, {functie: gasten per medewerker}, wat er vooraf aan staat)
    "klussen": [
        ("festival", "Evenement of festival", "Jouw evenement", "Een festival met 200 bezoekers, van 14.00 tot 22.00 uur", "Een rij die door moet lopen en koeling die nooit leeg mag zijn. Daar zetten we de meeste mensen op.", 200, 8, "evenement",
         {"Bar": 55, "Runner": 120, "Bediening": 60, "Garderobe": 150}, ["Bar", "Runner"]),
        ("strand", "Strand of terras", "Jouw strandtent of terras", "Een drukke dag op het strand met 120 gasten, van 13.00 tot 20.00 uur", "De zon breekt door en ineens zit alles vol. Wij lopen mee met je eigen team, zodat niemand lang hoeft te wachten.", 120, 7, "zaak",
         {"Bediening": 25, "Bar": 55, "Keukenhulp": 80, "Afwas": 100}, ["Bediening", "Bar"]),
        ("feest", "Bruiloft of feest", "Jouw feest", "Een bruiloft met 100 gasten, van 19.00 tot 01.00 uur", "Jij hoort op de dansvloer te staan en niet achter de bar. Wij houden de glazen vol.", 100, 6, "feest",
         {"Bediening": 25, "Bar": 55, "Garderobe": 100, "Afwas": 100}, ["Bediening", "Bar"]),
        ("borrel", "Bedrijfsborrel", "Jouw borrel", "Een bedrijfsborrel met 80 gasten, van 16.00 tot 20.00 uur", "Rondgaan met drankjes en hapjes, en daarna alles weer netjes. Jij hebt tijd voor je gasten.", 80, 4, "evenement",
         {"Bediening": 25, "Bar": 55, "Garderobe": 100}, ["Bediening", "Bar"]),
        ("diner", "Diner of catering", "Jouw diner", "Een diner voor 60 gasten, van 17.00 tot 22.00 uur", "Alle borden tegelijk op tafel vraagt meer handen dan je denkt. Daarom rekenen we hier met meer bediening.", 60, 5, "diner",
         {"Bediening": 12, "Bar": 50, "Keukenhulp": 50, "Afwas": 60}, ["Bediening", "Keukenhulp"]),
        ("zaak", "Gat in je rooster", "Jouw zaak", "Ik mis 2 mensen in de bediening, van 17.00 tot 22.00 uur", "Iemand ziek of een drukker weekend dan gedacht? Vraag dan alleen de plek die je mist.", 50, 5, "zaak",
         {"Bediening": 25, "Bar": 55, "Keukenhulp": 80, "Afwas": 100}, ["Bediening"]),
    ],
    # ruime richtprijzen per uur, altijd minstens 5 euro ertussen. Nooit een vast tarief op de site zetten.
    "richtprijs": {"crew": ("Crew", 30, 36, "Bediening, bar en keukenhulp"), "captain": ("Captain", 34, 40, "Werkt mee en stuurt de ploeg aan"), "chief": ("Chief", 39, 46, "Verantwoordelijk voor de hele crew")},
    "wtta_h2": "Nieuwe regels <em>voor inhuren</em>",
    "wtta_p": "Sinds 1 januari 2027 is er een nieuwe wet: de Wtta. Die geldt voor bedrijven die personeel uitlenen, en ook voor jou als je als bedrijf personeel inhuurt. Dit moet je weten.",
    "wtta": [
        ("Nu al", "Schrijf op wie je inhuurt", "Zet in je administratie wie er komt werken en van welk bedrijf. Doe dat uiterlijk op de dag dat het werk begint, en bewaar het minstens 7 jaar.", "Je krijgt de namen van ons voordat de dienst begint."),
        ("Vanaf 1 juli 2027", "Kijk in het register", "Dan gaat naar verwachting een openbaar register open. Daarin zie je welke bedrijven personeel mogen uitlenen.", "Je kunt ons daar dan ook opzoeken. Wij sturen je de link."),
        ("Vanaf 1 januari 2028", "Huur alleen in bij wie mag uitlenen", "Dat is een bedrijf met een toelating of een ontheffing, of een bedrijf dat onder de overgangsregeling valt. Doe je dat niet, dan kun je een boete krijgen.", "Wij vallen nu onder de overgangsregeling."),
    ],
    # lijn met afzeggen: (wanneer, wat betaal je, uitleg)
    "afzeggen": [
        ("Tot 4 dagen vooraf", "Gratis", "Plannen veranderen. Zeg het op tijd en je betaalt niks."),
        ("Binnen 4 dagen", "50%", "De crew is dan al ingepland voor jouw dienst."),
        ("Binnen 48 uur", "100%", "Zo kort van tevoren is er voor hen bijna geen andere dienst meer."),
    ],
    "faq": [
        ("Kan ik later minder mensen nemen?", "Ja. Tot 4 dagen vooraf kost dat niks. Daarna gelden dezelfde regels als bij afzeggen, met minimaal 3 uur per persoon.", "plan"),
        ("Hoe ver van tevoren moet ik aanvragen?", "Liefst 7 dagen vooraf, dan hebben we tijd om de juiste mensen te vinden. Is het korter dag? Bel gerust, dan kijken we wat er nog kan.", "plan"),
        ("Wat kost het?", "Dat hangt af van de functies, de tijden en het aantal mensen. Reken voor crew op ongeveer €30 tot €36 per persoon per uur, zonder btw en reiskosten. In de <a href=\"#kosten\">rekenhulp</a> zie je wat dat voor jouw avond betekent. De echte prijs staat in je voorstel, en die zie je voordat je akkoord geeft.", "prijs"),
        ("Hoeveel mensen heb ik nodig?", "Reken bij een borrel ongeveer op één iemand in de bediening per 25 gasten, bij een buffet één per 20 tot 25 en bij een diner aan tafel één per 10 tot 15. Achter de bar is dat ongeveer één per 50 tot 60 gasten. Het blijft een vuistregel, dus we kijken altijd met je mee.", "plan"),
        ("Komen er reiskosten bij?", "Ja, voor de rit vanaf Oss, heen en terug. Ze staan apart op je voorstel, zodat je precies ziet waar je voor betaalt.", "prijs"),
        ("Wat kost het op een feestdag?", "Dan ligt de prijs hoger. Hoeveel dat is, staat vooraf in je voorstel. Het gaat om nieuwjaarsdag, beide paasdagen, Koningsdag, Hemelvaartsdag, beide pinksterdagen en beide kerstdagen. Begint de dienst op zo'n dag, dan telt de hele dienst mee.", "prijs"),
        ("Hoe betaal ik?", "Achteraf, binnen 14 dagen na de factuur. Een aanbetaling hoeft niet. Na de dienst teken je eerst de uren af, zodat je weet dat de rekening klopt.", "prijs"),
        ("Betaal ik door als er iemand ziek is?", "Nee. Je betaalt alleen de uren van wie er echt staat. Valt er bij ons iemand uit, dan rekenen we die uren niet.", "prijs"),
        ("Wanneer heb ik een Captain of Chief nodig?", "Een Captain raden we aan vanaf ongeveer 8 mensen. Een Chief is handig bij een groot evenement, of als de crew op meer plekken tegelijk staat.", "crew"),
        ("Waar werken jullie?", "Nu in <a href=\"/werkgebied/\">Veghel, Gemert, Tilburg en Zoelen</a>. Is jouw evenement ergens anders? Vraag het gerust, dan kijken we of het past.", "plan"),
        ("Hoeveel mensen kunnen jullie sturen?", "Dat hangt af van de datum en de functies. We zijn net begonnen, dus we beloven liever minder dan te veel.", "crew"),
        ("Hebben jullie mensen ervaring?", "Dat verschilt per persoon. Vertel wat je zoekt, dan zeggen we vooraf wie er ervaring heeft en wie nog leert.", "crew"),
        ("Werken er ook mensen onder de 18?", "Dat kan, we nemen mensen aan vanaf 17 jaar. Zij stoppen voor 23.00 uur. Daar houden we rekening mee in de planning.", "regels"),
        ("Kan de crew onze eigen kleding dragen?", "Ja, dat kan. Zorg dan dat de kleding er voor de dienst is. Anders komen ze in het zwart, met dichte zwarte schoenen.", "crew"),
        ("Kan ik zelf diensten inplannen?", "Ja. Huur je vaker mensen in, dan krijg je toegang tot onze planning. Daar zet je zelf een dienst in. Hij staat vast zodra wij hem bevestigen.", "plan"),
        ("Doen jullie ook op- en afbouw?", "Nee. Een tent opzetten of een podium bouwen doen we niet. Tafels dekken, een bar inrichten en na afloop opruimen wel.", "plan"),
        ("Wat is de Wtta?", "Een wet voor bedrijven die personeel uitlenen en inhuren. Vanaf 1 januari 2028 mag je alleen nog mensen inhuren bij een bedrijf dat mag uitlenen. Lees <a href=\"/crew-stories/wtta-personeel-inhuren/\">wat dat voor jou betekent</a>.", "regels"),
        ("Wat moet ik zelf bewaren?", "Wie er bij je kwam werken en van welk bedrijf. Dat bewaar je minstens 7 jaar, gerekend vanaf het einde van het jaar waarin het werk stopt.", "regels"),
    ],
}

# Per vacature drie dingen die alleen bij dat werk horen (bovenaan de pagina). Geen bedragen.
WERKPUNTEN = {
    "bediening": [("Gasten", "Jij bent vaak de eerste die ze zien en de laatste die gedag zegt."), ("Samen", "Wordt het druk in de zaal, dan neemt een collega een tafel over."),
                  ("Leren", "Dienblad, bestellen, afrekenen. Dat leer je in je eerste diensten.")],
    "bar": [("Vanaf 17", "Ook met 17 jaar sta je gewoon achter de bar."), ("Tempo", "De rij blijft lopen omdat iedereen weet waar hij staat."),
            ("Tappen", "Nog nooit gedaan? Dat leer je bij ons snel.")],
    "partycatering": [("Klaarzetten", "Je begint bij lege tafels en maakt er een feest van."), ("Bezig zijn", "Halen, brengen en aanvullen. Stilstaan doe je weinig."),
                      ("Samen", "Klaarzetten en afruimen doe je met de hele ploeg.")],
    "keukenhulp": [("Achter", "Je werkt achter de schermen, maar zonder jou gaat er geen bord uit."), ("Ritme", "Voorbereiden, uitgeven, afwassen. Je weet wat er komt."),
                   ("Samen", "Een keuken draait alleen als je elkaar helpt.")],
}

# Contact (/contact/): opzet uit het ontwerp in Figma, met onze eigen plekken
CONTACT = {
    "title": "Contact met TribeCrew: bel, app of mail Bradley",
    "desc": "Zoek je crew of wil je bij ons werken? Bel, app of mail Bradley van TribeCrew in Oss. Bekijk ook waar we nu werken: Veghel, Gemert, Tilburg en Zoelen.",
    "lead": "Twijfel je nog, of wil je het gewoon regelen? Eén appje is genoeg om te beginnen. Bradley leest het zelf.",
    "deuren": [
        ("crew", "Voor opdrachtgevers", "Ik zoek <br>crew", "Binnen 24 uur weet je of het kan. Je zit nergens aan vast.", "#bericht"),
        ("werk", "Vanaf 17 jaar", "Ik wil <br>werken", "Een cv hoeft niet. Je hoort binnen 2 werkdagen van ons.", "/#aanmelden"),
    ],
    "plek_h2": "Hier zijn we <em>actief</em>",
    "plek_p": "Oss is onze thuisbasis. Op deze vier plekken staan we nu met onze crew.",
    "elders": "Is jouw feest of zaak ergens anders? Vraag het gerust. We zeggen eerlijk of het lukt.",
    "bericht_h2": "Eén appje <em>en het loopt</em>",
    "bericht_p": "Vul in wat je al weet, de rest komt later. Dit gebeurt er daarna:",
    # waarde, tekst op de knop, onderwerp in het bericht, wat er daarna gebeurt
    "over": [
        ("crew", "Ik zoek crew", "crew voor mijn evenement of zaak", [
            ("Binnen 24 uur antwoord", "Je hoort eerlijk of we het kunnen. Ook als het niet lukt."),
            ("Een voorstel met de prijs", "Je ziet wie er komt, hoe laat en wat het kost."),
            ("Jij beslist", "Pas als je ja zegt, plannen we de crew in."),
        ]),
        ("werk", "Ik wil werken", "werken bij TribeCrew", [
            ("Binnen 2 werkdagen antwoord", "Je hoort van ons of er een plek is die bij je past."),
            ("We maken kennis", "Je vertelt wat je leuk vindt en wanneer je kunt."),
            ("Je eerste dienst", "Heb je nog weinig ervaring, dan loopt er iemand met je mee."),
        ]),
        ("anders", "Iets anders", "", [
            ("Bradley leest je bericht", "Je komt niet in een keuzemenu terecht."),
            ("Je krijgt antwoord", "Via WhatsApp of mail, net wat jij hebt gebruikt."),
        ]),
    ],
    "twijfel_h2": "Twijfel <em>je nog?</em>",
    "twijfel": [
        ("crew", "Je zoekt crew", "inschenken", "Zet je aanvraag klaar", "#bericht", [
            ("Zit ik meteen ergens aan vast?", "Nee. Je krijgt eerst een voorstel met de prijs, en daarna beslis je pas."),
            ("Wat als mijn feest niet doorgaat?", "Tot 4 dagen vooraf annuleer je gratis."),
            ("Wat als er iemand ziek wordt?", "Dan bellen we je meteen en zoeken we vervanging."),
            ("Moet ik vooraf betalen?", "Nee. Je betaalt achteraf, binnen 14 dagen na de factuur."),
        ]),
        ("werk", "Je wilt werken", "buddy", "Meld je aan", "/#aanmelden", [
            ("Ik heb nog nooit in de horeca gewerkt", "Dat is niet erg. Bij je eerste dienst loopt er een buddy met je mee."),
            ("Ik kan maar één dag per week", "Dat is genoeg. Jij geeft zelf door wanneer je kunt."),
            ("Heb ik een cv nodig?", "Nee. Heb je er wel een, dan maak je meer kans."),
            ("Wanneer krijg ik mijn geld?", "Elke week staat je loon op je rekening."),
        ]),
    ],
    "faq": [
        ("Hoe snel krijg ik antwoord?", "Zoek je crew, dan hoor je binnen 24 uur of het kan. Heb je gesolliciteerd, dan reageren we binnen 2 werkdagen."),
        ("Kan ik langskomen?", "Ja, maar spreek het eerst even af. We zijn vaak op een klus, en dan sta je voor een dichte deur."),
        ("Ik werk al bij TribeCrew. Waar moet ik zijn?", "Je diensten staan in <a href=\"/fleks/\">Fleks</a> en je loon en contract lopen via <a href=\"/staffable/\">Staffable</a>. Voor al het andere app je Bradley."),
    ],
}
