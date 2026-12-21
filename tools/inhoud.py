"""Alle tekst en gegevens van de landingspagina's. Pas hier aan, draai daarna `python tools/bouw.py`.

Spelregels: alleen feiten die echt kloppen. Geen reviews, geen namen van opdrachtgevers als referentie,
geen cijfers die we niet kunnen waarmaken, niets over Wtta-toelating of keurmerken.
"""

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
    ("20 jaar", "13,38", "15,73"),
    ("19 jaar", "11,47", "13,49"),
    ("18 jaar", "9,94", "11,69"),
    ("17 jaar", "8,41", "9,89"),
]
LOON_MIN, LOON_MAX = 9.89, 17.98  # all-in, voor JobPosting

# ---------------------------------------------------------------- vacatures
VAC = [
    {
        "slug": "bediening", "wa_h2": "Zin in de bediening?", "f": "Bediening", "functie": "Medewerker bediening",
        "img": "bediening.webp", "alt": "Medewerker bediening met een dienblad", "tag": "Horeca en evenementen",
        "kort": "Gasten ontvangen, serveren en de zaal op orde houden.",
        "title": "Vacature bediening in Oss en omgeving | TribeCrew",
        "desc": "Bijbaan in de bediening op evenementen en in de horeca rond Oss. Ervaring niet nodig, loon volgens de Horeca-cao en elke week uitbetaald.",
        "h1": "Werken in de bediening",
        "lead": "Je ontvangt gasten, brengt drankjes en eten rond en houdt de zaal op orde. Op een feest, bij een diner of gewoon in een drukke zaak.",
        "tekst": [
            "In de bediening loop je de hele dienst tussen de gasten. Je zet tafels klaar, neemt bestellingen op, serveert en ruimt weer af. Bij een evenement kan het ook zijn dat je rondgaat met een dienblad vol drankjes of hapjes.",
            "Je hoeft het nog niet te kunnen. Hoe je een dienblad draagt, hoe je afrekent en wat je doet als het ineens druk wordt, leer je in je eerste diensten. Heb je al eens in de bediening gestaan? Dan is dat mooi meegenomen en zetten we je daar ook graag op in.",
        ],
        "taken": ["Gasten ontvangen en een plek geven", "Drankjes en gerechten serveren", "Tafels afruimen en de zaal netjes houden", "Afrekenen met pin of kassa"],
        "jij": ["Je bent gastvrij en houdt overzicht als het druk wordt", "Ervaring is mooi meegenomen, maar we leren het je ook"],
        "extra": None,
    },
    {
        "slug": "bar", "wa_h2": "Zin om achter de bar te staan?", "f": "Bar", "functie": "Barmedewerker",
        "img": "bar.webp", "alt": "Twee barmedewerkers achter de bar", "tag": "Festivals en horeca",
        "kort": "Tappen, drankjes maken en snel afrekenen.",
        "title": "Vacature barmedewerker in Oss en omgeving | TribeCrew",
        "desc": "Achter de bar op festivals, feesten en in de horeca rond Oss. Vanaf 17 jaar, ervaring niet nodig. Loon volgens de Horeca-cao, elke week betaald.",
        "h1": "Werken achter de bar",
        "lead": "Tappen, drankjes maken en afrekenen, zo snel en vriendelijk dat de rij blijft doorlopen. Op festivals, feesten en in de horeca.",
        "tekst": [
            "Achter de bar draait alles om tempo en overzicht. Je tapt bier, schenkt fris en wijn, maakt drankjes en rekent af. Tussendoor hou je de bar schoon en de koeling gevuld, zodat je niet misgrijpt als het vol staat.",
            "Tappen leer je bij ons snel. Wat je wel moet weten: twijfel je over iemands leeftijd, dan vraag je om een ID. Geen 18, geen alcohol (NIX18). Dat leggen we je allemaal uit voordat je begint.",
        ],
        "taken": ["Bier tappen en drankjes maken", "Snel en vriendelijk afrekenen", "Bar en koeling op peil houden", "Leeftijd checken bij twijfel (NIX18)"],
        "jij": ["Barervaring is mooi meegenomen; tappen leer je bij ons snel", "Je houdt het hoofd koel als het drie rijen dik staat"],
        "extra": ("Vanaf 17", "Ben je 17? Dan kun je ook gewoon achter de bar"),
    },
    {
        "slug": "allround-runner", "wa_h2": "Zin om mee te draaien?", "f": "Allround / runner", "functie": "Allround medewerker / runner",
        "img": "runner.webp", "alt": "Crew bereidt glaswerk voor op een evenement", "tag": "Festivals en evenementen",
        "kort": "Opbouwen, runnen en bijspringen waar het druk is.",
        "title": "Vacature allround / runner op evenementen rond Oss | TribeCrew",
        "desc": "Opbouwen, runnen en bijspringen waar het druk is, op festivals en evenementen rond Oss. Ervaring niet nodig, loon elke week uitbetaald.",
        "h1": "Allround en runner",
        "lead": "Jij zorgt dat alles op de goede plek ligt. Glazen, voorraad, materiaal: raakt er ergens iets op, dan ben jij er al.",
        "tekst": [
            "Als allrounder of runner ben je overal. Je helpt bij de opbouw voordat de gasten er zijn, loopt tijdens het evenement met glazen en voorraad tussen bar, keuken en opslag en springt bij waar het druk is. Na afloop help je mee met afbouwen en opruimen.",
            "Je hoeft niks te kunnen behalve aanpakken. Er wordt flink gelopen, getild en gesjouwd, dus fijn als je daar zin in hebt. En je ziet zelf wat er moet gebeuren, zonder dat iemand het je hoeft te vragen.",
        ],
        "taken": ["Helpen bij opbouw en afbouw", "Runnen: glazen, voorraad en materiaal op de juiste plek", "Bijspringen waar het druk is", "Opruimen en schoonhouden"],
        "jij": ["Je steekt de handen uit de mouwen, ook bij tillen en sjouwen", "Je ziet zelf wat er moet gebeuren"],
        "extra": None,
    },
    {
        "slug": "keukenhulp", "wa_h2": "Zin om in de keuken te helpen?", "f": "Keukenhulp", "functie": "Keukenhulp",
        "img": "keuken.webp", "alt": "Borden worden uitgeserveerd bij een diner", "tag": "Catering en evenementen",
        "kort": "Voorbereiden, afwas en helpen bij de uitgifte.",
        "title": "Vacature keukenhulp bij catering en evenementen | TribeCrew",
        "desc": "Keukenhulp bij catering en evenementen rond Oss: voorbereiden, afwas en uitgifte. Geen ervaring nodig, loon volgens de Horeca-cao, wekelijks betaald.",
        "h1": "Werken als keukenhulp",
        "lead": "Achter de schermen zorg jij dat de keuken blijft draaien. Je helpt met voorbereiden, houdt de afwas bij en helpt bij de uitgifte.",
        "tekst": [
            "In de keuken doe je het werk waar een goede dienst op draait. Groenten snijden, borden klaarzetten, de spoelkeuken bijhouden en alles schoon achterlaten. Bij de uitgifte help je om de borden op tijd de zaal in te krijgen.",
            "Keukenervaring is fijn, maar niet nodig. We leggen je uit hoe het werkt en waar je op moet letten, ook als het om hygiëne gaat. Netjes werken is het belangrijkste.",
        ],
        "taken": ["Helpen met eenvoudige voorbereiding", "Afwas en spoelkeuken draaiend houden", "Keuken en werkplek schoonhouden", "Helpen bij de uitgifte"],
        "jij": ["Keukenervaring is fijn, maar we leggen je alles uit", "Je werkt netjes en hygiënisch, ook als het druk is"],
        "extra": None,
    },
]

# ---------------------------------------------------------------- groeipad
LEVELS = [
    ("crew", "Crew", "Je eerste diensten. Je leert hoe een bar, een zaal of een festivalterrein draait en wat er van je verwacht wordt.",
     "Iedereen begint hier, met of zonder ervaring. Je draait mee met mensen die het vak kennen en leert de plekken, de gewoontes en je collega's kennen. Vragen stellen hoort erbij."),
    ("core-crew", "Core Crew", "Je bent een vaste kracht. Je kent de plekken en de collega's, je pakt zelf dingen op en helpt nieuwe mensen op weg.",
     "Je hoeft niet meer te vragen wat er moet gebeuren, je ziet het. Nieuwe mensen kijken naar jou en jij laat ze zien hoe we het doen."),
    ("captain", "Captain", "Je stuurt een klein team aan op de vloer. Jij verdeelt de taken, houdt het overzicht en zorgt dat je team lekker draait.",
     "Je staat nog steeds zelf mee te werken, maar je kijkt verder dan je eigen plek. Waar loopt het vast, wie heeft hulp nodig, wie kan even pauze nemen."),
    ("chief", "Chief", "Je leidt de hele crew op een evenement. Je bent het aanspreekpunt op locatie en zorgt dat de dienst van begin tot eind goed loopt.",
     "Van de briefing aan het begin tot de laatste check bij het afsluiten: jij houdt het geheel in de gaten en bent het eerste aanspreekpunt voor de crew en de mensen op locatie."),
]

# ---------------------------------------------------------------- stappen (zo werkt het)
STAPPEN = [
    ("App ons", "Stuur een berichtje met je naam en de functie die je leuk vindt.",
     "Tik op een van de WhatsApp-knoppen op de site. Je bericht staat dan al klaar, je zet er alleen nog je naam onder. Weet je nog niet welke functie? Zeg dat gewoon, dan kijken we samen."),
    ("Even bellen", "We bellen of appen je terug voor een kort gesprek. Gewoon kennismaken, geen examen.",
     "We willen vooral weten wie je bent en wat je zoekt. Een cv hoeft niet. Ervaring is mooi meegenomen, maar geen voorwaarde."),
    ("Kennismaken", "We bespreken wanneer je kunt, wat je wilt doen en wat je verdient. Klikt het, dan regelen we de rest.",
     "Je hoort wat je per uur verdient (dat volgt de Horeca-cao en hangt van je leeftijd af) en we spreken af wanneer je beschikbaar bent. Om een kopie van je ID of je BSN vragen we pas als je echt bij ons in dienst komt."),
    ("Aan de slag", "Je krijgt uitleg voor je eerste dienst en een vast aanspreekpunt. Je uren krijg je elke week uitbetaald.",
     "Voor je eerste dienst weet je waar je moet zijn, hoe laat en wat je gaat doen. Heb je vragen, dan app je met ons. De uren die je werkt, staan elke week op je rekening."),
]

# ---------------------------------------------------------------- doelgroepen
DOELGROEPEN = [
    {
        "slug": "bijbaan", "nr": "Je zit op school", "kaarttitel": "Een bijbaan die past",
        "kaarttekst": "Werk op avonden en in het weekend, naast je studie of school. Jij geeft door wanneer je kunt, wij plannen daaromheen.",
        "img": "bediening.webp", "alt": "Medewerker bediening met een dienblad",
        "title": "Bijbaan in de horeca voor scholieren in Oss | TribeCrew",
        "desc": "Bijbaan naast school of studie? Werk op avonden en in het weekend bij TribeCrew in Oss en omgeving. Geen ervaring nodig, elke week je loon.",
        "eb": "Voor scholieren en studenten", "h1": "Bijbaan naast school",
        "lead": "Je zit op school of je studeert en je wilt er wat bij verdienen. Bij TribeCrew werk je op avonden en in het weekend, op momenten dat het jou uitkomt.",
        "secties": [
            ("Werken als het jou uitkomt", [
                "Jij geeft door wanneer je kunt, wij plannen daaromheen. Heb je een toetsweek of een drukke periode op school? Dan geef je dat gewoon door.",
                "Ervaring heb je niet nodig. We leren je wat je moet weten en je werkt samen met mensen die het vak kennen. Na een paar diensten weet je precies hoe het loopt.",
            ]),
            ("Jonger dan 18?", [
                "Voor jongeren onder de 18 gelden wettelijke regels over hoe laat en hoe lang je mag werken en wat voor werk je mag doen. Daar houden we rekening mee als we je inplannen. Ben je 17? Dan kun je ook gewoon achter de bar.",
            ]),
        ],
        "faq": [
            ("Wat verdien ik als scholier?", "Dat hangt van je leeftijd af. Met 17 jaar krijg je €9,89 per uur all-in, met 18 jaar €11,69 en met 19 jaar €13,49. All-in betekent inclusief vakantiegeld en vakantie-uren. Alle bedragen staan op de pagina <a href=\"/loon/\">loon</a>."),
            ("Hoeveel moet ik werken?", "Jij geeft door wanneer je kunt, wij plannen daaromheen. Zo past het naast school of je studie."),
            ("Heb ik ervaring nodig?", "Nee. We leren het je. Heb je al eens in de horeca gewerkt, dan is dat mooi meegenomen."),
            ("Wanneer krijg ik mijn loon?", "Elke week. De uren die je deze week werkt, krijg je ook per week uitbetaald."),
        ],
    },
    {
        "slug": "tussenjaar", "nr": "Je hebt een tussenjaar", "kaarttitel": "Veel draaien, goed verdienen",
        "kaarttekst": "Pak zoveel diensten als je wilt, spaar voor je reis of je studie en doe ondertussen ervaring op waar je later nog wat aan hebt.",
        "img": "runner.webp", "alt": "Crew bereidt glaswerk voor op een evenement",
        "title": "Werken in je tussenjaar: horeca en festivals | TribeCrew",
        "desc": "Tussenjaar en zin om veel te werken? Bij TribeCrew uit Oss pak je zoveel diensten als je wilt, tot €17,98 all-in per uur, elke week uitbetaald.",
        "eb": "Voor je tussenjaar", "h1": "Werken in je tussenjaar",
        "lead": "Een jaar tussen school en studie, of gewoon een jaar om te werken en te sparen. Pak zoveel diensten als je wilt en zie je spaarrekening elke week groeien.",
        "secties": [
            ("Sparen voor je reis of je studie", [
                "Je loon krijg je elke week, inclusief je vakantiegeld en je vakantie-uren. Dat sparen we niet voor je op, het komt meteen mee. Zo zie je precies wat je hebt verdiend.",
                "Ben je 21 of ouder, dan verdien je €17,98 per uur all-in. Voor jongere leeftijden staat alles in de <a href=\"/loon/\">loontabel</a>.",
            ]),
            ("Ervaring waar je later wat aan hebt", [
                "Werken in een team, overzicht houden als het druk wordt, omgaan met gasten: dat leer je op de vloer. Bevalt het, dan kun je bij ons <a href=\"/groeien/\">doorgroeien</a> naar Core Crew of Captain.",
                "En je bent er vanaf het begin bij. TribeCrew start in januari 2027 en we bouwen nu onze eerste crew op.",
            ]),
        ],
        "faq": [
            ("Kan ik veel diensten draaien?", "Je pakt zoveel diensten als je wilt. Hoeveel dat er worden, hangt af van wat er te doen is. We starten in januari 2027 en bouwen het werk samen met de crew op."),
            ("Krijg ik vakantiegeld?", "Ja, maar niet pas in mei. Je 8% vakantiegeld en je vakantie-uren krijg je elke week meteen mee uitbetaald. Daarom noemen we het all-in bedrag."),
            ("Heb ik ervaring nodig?", "Nee. We leren het je op de vloer, samen met mensen die het vak kennen."),
        ],
    },
    {
        "slug": "horecaliefhebbers", "nr": "Je bent gek op horeca", "kaarttitel": "Doorgroeien in het vak",
        "kaarttekst": "Hou je van de sfeer, de drukte en het team? Dan kun je bij ons doorgroeien van Crew naar Captain of zelfs Chief.",
        "img": "bar.webp", "alt": "Twee barmedewerkers achter de bar",
        "title": "Horeca is je ding: groei door bij TribeCrew in Oss | TribeCrew",
        "desc": "Gek op horeca? Bij TribeCrew uit Oss werk je in een vaste crew op festivals, evenementen en in de horeca en groei je door van Crew tot Chief.",
        "eb": "Voor horecaliefhebbers", "h1": "Horeca is je ding",
        "lead": "Hou je van de sfeer, de drukte en het team? Dan zit je bij TribeCrew goed. Je werkt met vaste gezichten en je kunt doorgroeien van Crew tot Chief.",
        "secties": [
            ("Ervaring? Mooi meegenomen", [
                "Heb je al eens achter de bar gestaan of in de bediening gewerkt? Dan zetten we je daar ook graag op in. Iedereen begint als Crew, en wie laat zien dat het werk goed in de vingers zit, groeit vanzelf door.",
                "Bij TribeCrew staat de baas zelf ook op de vloer. Bradley werkt sinds 2019 in de horeca en op evenementen, achter de bar, in de bediening en als supervisor. Je werkt dus met mensen die weten hoe een drukke dienst voelt.",
            ]),
            ("Een vaste crew", [
                "We bouwen een vaste groep. Zo werk je vaker met dezelfde collega's, ken je de plekken en weet je wat je aan elkaar hebt. Staat de bar vol, dan springt er iemand bij.",
            ]),
        ],
        "faq": [
            ("Begin ik met ervaring ook als Crew?", "Ja, iedereen begint als Crew. Laat je zien dat je het kunt en wilt, dan groei je door, in je eigen tempo. Met ervaring zetten we je graag in op de plek waar je die hebt."),
            ("Hoe ziet het groeipad eruit?", "Crew, Core Crew, Captain en Chief. Op de pagina <a href=\"/groeien/\">groeien</a> lees je wat elk level inhoudt."),
            ("Volgt mijn loon de cao?", "Ja. Je loon volgt de KHN Horeca-cao en je krijgt het elke week uitbetaald."),
        ],
    },
]

# ---------------------------------------------------------------- werkgebied
PLAATSEN = [
    {
        "slug": "oss", "naam": "Oss",
        "title": "Bijbaan in de horeca en op evenementen in Oss | TribeCrew",
        "desc": "TribeCrew komt uit Oss. Bijbaan in de bediening, achter de bar, als runner of in de keuken? Geen ervaring nodig, elke week uitbetaald.",
        "h1": "Werken in Oss", "kort": "Onze thuisbasis. Hier is TribeCrew begonnen.",
        "lead": "Oss is onze thuisbasis. Hier is TribeCrew begonnen en van hieruit bouwen we vanaf januari 2027 onze eerste crew op.",
        "secties": [
            ("Dichtbij de basis", [
                "Woon je in Oss of in een van de dorpen eromheen? Dan zit je dicht bij waar het allemaal begint. Je appt ons, we bellen of appen je terug en dan maken we kennis.",
                "We zoeken mensen voor de bediening, de bar, als allrounder of runner en in de keuken. Ervaring is niet nodig. Je werkt op festivals, feesten en in de horeca, op avonden en in het weekend.",
            ]),
            ("Van hieruit gegroeid", [
                "Bradley, de oprichter van TribeCrew, werkt sinds 2019 als zelfstandige in de horeca en op evenementen in Brabant. Met TribeCrew bouwt hij vanuit Oss aan een vaste crew: mensen die elkaar kennen en samen een goede dienst draaien.",
            ]),
        ],
        "faq": [
            ("Moet ik in Oss wonen?", "Nee. We zoeken crew in Oss en omgeving, dus ook in <a href=\"/werkgebied/den-bosch/\">Den Bosch</a>, <a href=\"/werkgebied/uden/\">Uden</a> en <a href=\"/werkgebied/veghel/\">Veghel</a>."),
            ("Werk ik dan ook in Oss?", "Dat hangt af van het evenement of de zaak. We werken in Oss en omgeving, op festivals, feesten en in de horeca."),
        ],
    },
    {
        "slug": "den-bosch", "naam": "Den Bosch",
        "title": "Bijbaan in de horeca en op evenementen in Den Bosch | TribeCrew",
        "desc": "Woon of studeer je in Den Bosch? TribeCrew uit Oss zoekt crew voor bediening, bar, runner en keuken. Ervaring niet nodig, elke week je loon.",
        "h1": "Werken vanuit Den Bosch", "kort": "Om de hoek van Oss. Fijn als je hier studeert.",
        "lead": "Den Bosch ligt om de hoek van Oss en hoort bij ons werkgebied. Woon je in de stad of in Rosmalen, dan ben je welkom in de crew.",
        "secties": [
            ("Werk dat om je rooster heen past", [
                "Studeer je in Den Bosch? Dan wil je werk dat zich aanpast aan je rooster, niet andersom. Bij TribeCrew geef je zelf door wanneer je kunt en plannen wij daaromheen.",
                "Je verdient volgens de KHN Horeca-cao en je krijgt elke week betaald, inclusief vakantiegeld en vakantie-uren. Ben je 21 of ouder, dan is dat €17,98 per uur all-in.",
            ]),
            ("Een crew uit de buurt", [
                "TribeCrew is een nieuwe crew uit Oss, opgericht door Bradley Shoolbred, die sinds 2019 op festivals en feesten in Brabant staat. We beginnen in januari 2027 en wie nu instapt, groeit mee.",
            ]),
        ],
        "faq": [
            ("Werk ik ook in Den Bosch zelf?", "Dat hangt af van waar het werk is. We komen uit Oss en werken in Oss en omgeving; Den Bosch hoort daar bij."),
            ("Ik studeer, kan ik flexibel werken?", "Ja. Jij geeft door wanneer je kunt, wij plannen daaromheen."),
        ],
    },
    {
        "slug": "veghel", "naam": "Veghel",
        "title": "Bijbaan in de horeca en op evenementen in Veghel | TribeCrew",
        "desc": "Werken in de horeca of op evenementen vanuit Veghel en Meierijstad? TribeCrew uit Oss zoekt crew. Ervaring niet nodig, elke week betaald.",
        "h1": "Werken vanuit Veghel", "kort": "Midden in Meierijstad, tussen Oss, Uden en Den Bosch.",
        "lead": "Woon je in Veghel of ergens anders in Meierijstad? Dan hoor je bij ons werkgebied. TribeCrew komt uit Oss en zoekt crew in de hele regio.",
        "secties": [
            ("Werk in de regio", [
                "Veghel ligt tussen Oss, Uden en Den Bosch in, en hoort daarmee gewoon bij de regio waar we crew zoeken. Je werkt op festivals, feesten en in de horeca, op avonden en in het weekend. Jij geeft door wanneer je kunt, wij plannen daaromheen.",
                "Bradley, de oprichter, staat sinds 2019 zelf op de vloer in Brabant. Hij weet hoe een goede dienst loopt en wat er gebeurt als een team niet op elkaar is ingespeeld. Daarom bouwen we een vaste crew met vaste gezichten.",
            ]),
            ("Wat je kunt doen", [
                "Je kiest zelf wat je leuk lijkt: bediening, bar, allround en runner of keukenhulp. Ervaring heb je niet nodig. Je loon volgt de Horeca-cao en je krijgt het elke week.",
            ]),
        ],
        "faq": [
            ("Kan ik vanuit Veghel bij TribeCrew werken?", "Ja. Veghel hoort bij ons werkgebied, samen met Oss, Den Bosch en Uden."),
            ("Hoe meld ik me aan?", "Stuur ons een appje met je naam en de functie die je leuk lijkt. We bellen of appen je terug voor een kort gesprek. Hoe dat verder gaat, lees je op <a href=\"/solliciteren/\">solliciteren</a>."),
        ],
    },
    {
        "slug": "uden", "naam": "Uden",
        "title": "Bijbaan in de horeca en op evenementen in Uden | TribeCrew",
        "desc": "Woon je in Uden of Maashorst? TribeCrew uit Oss, de buren dus, zoekt crew voor bar, bediening, runner en keuken. Geen ervaring nodig.",
        "h1": "Werken vanuit Uden", "kort": "De buren van Oss. Dichterbij wordt het niet.",
        "lead": "Uden is de buurman van Oss. Woon je in Uden of ergens anders in Maashorst, dan zit je vlak bij onze thuisbasis.",
        "secties": [
            ("Elke keer een andere plek, wel dezelfde crew", [
                "Bij TribeCrew werk je niet op één vaste plek. Je staat op festivals, op feesten en in de horeca. Wat wel hetzelfde blijft, zijn je collega's: we bouwen een vaste groep, zodat je weet met wie je staat.",
                "Je hoeft geen ervaring te hebben. Je begint als Crew en leert het vak op de vloer, van mensen die het zelf elke week doen.",
            ]),
            ("Wat je verdient", [
                "Je loon volgt de KHN Horeca-cao en hangt af van je leeftijd. Vakantiegeld en vakantie-uren krijg je meteen mee, elke week. In de <a href=\"/loon/\">loontabel</a> zie je precies wat je per uur krijgt.",
            ]),
        ],
        "faq": [
            ("Hoort Uden bij jullie werkgebied?", "Ja. We zoeken crew in Oss en omgeving, en Uden ligt daar pal naast."),
            ("Vanaf welke leeftijd kan ik beginnen?", "Onze loontabel begint bij 17 jaar. Ben je jonger en wil je toch iets bij ons doen? App ons even, dan kijken we wat kan."),
        ],
    },
]
