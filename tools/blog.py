"""Blog: tips en verhalen van de crew. Daarna `python tools/bouw.py` draaien.

Verhalen zijn van echte mensen die bij ons werken, in hun eigen woorden en met hun toestemming.
Nooit een verhaal, review of cijfer verzinnen. Nieuw verhaal: een blok bij VERHALEN zetten en
de foto's met tools/afbeeldingen.py klaarmaken. Zolang iemand niets heeft verteld, staat diegene er niet.
"""

BLOGPAGINA = {
    "title": "Crew stories: nieuws, verhalen en tips uit de horeca",
    "desc": "Nieuws uit de horeca, verhalen van de crew en tips voor je dienst. Lees wat er verandert voor opdrachtgevers en wat je meeneemt naar je eerste dienst.",
    "h1": "Het leven <em>op de vloer</em>",
    "lead": "Nieuws uit de horeca, verhalen van de mensen die bij ons werken en tips voor je eigen dienst.",
}

# Vragen die klaarstaan in WhatsApp als een crewlid zijn verhaal wil vertellen
VERHAALVRAGEN = ["Hoe ben je bij TribeCrew gekomen?", "Wat doe je het liefst op een dienst?", "Welke dienst vergeet je niet meer?",
                 "Wat vond je lastig in het begin?", "Wat zou je tegen iemand zeggen die twijfelt?"]

VERHALEN = [
    {
        "slug": "bradley", "naam": "Bradley", "rol": "Oprichter", "datum": "2026-12-29",
        "img": "bradley.webp", "alt": "Bradley Shoolbred, oprichter van TribeCrew, in een zwart TribeCrew-shirt",
        "title": "Bradley begon achter de bar en startte TribeCrew",
        "desc": "Bradley staat sinds 2019 in de horeca en op evenementen. Van de bar en de bediening werd hij supervisor. Nu bouwt hij in Oss aan zijn eigen crew.",
        "h1": "Van achter de bar naar een eigen crew",
        "lead": "Ik sta sinds 2019 in de horeca en op evenementen. Nu bouw ik aan TribeCrew, en ik werk zelf nog gewoon mee.",
        "quote": "Met de juiste mensen naast je is de drukste avond ook de leukste.",
        "tekst": [
            ("Eerst zelf op de vloer", [
                "In 2019 begon ik voor mezelf, achter de bar en in de bediening. Ik werkte jarenlang in Veghel, en op festivals en feesten.",
                "Daarna ging ik de bar draaiend houden. Mensen uitleggen wat er moet gebeuren en zorgen dat het blijft lopen als het vol staat."]),
            ("Het team erbij", [
                "Als supervisor werd ik verantwoordelijk voor het team op de vloer. Ook was ik het aanspreekpunt voor de organisatie van het evenement.",
                "Daar leerde ik wat een vast team waard is. Je hebt aan een half woord genoeg. Je springt voor elkaar in en gaat met een goed gevoel naar huis."]),
            ("Waarom TribeCrew", [
                "Je kent het misschien: je komt op een klus en je kent niemand. Dan wordt het een lange avond. Daarom werk ik met een vaste groep mensen die elkaar leert kennen.",
                "Een goed team en een volle tent, daar doe ik het voor. Je komt me gewoon tegen op de vloer."]),
        ],
    },
]

# Nieuws: de nieuwste bovenaan. "voor": "klant" geeft onderaan een knop naar Crew nodig in plaats van het aanmeldformulier. Alleen feiten met een officiële bron, met de datum erbij. Geen beloftes over onze eigen toelating.
NIEUWS = [
    {
        "slug": "wtta-personeel-inhuren", "voor": "klant", "foto": "duo", "foto2": "buffet", "datum": "2027-01-02", "eb": "Voor opdrachtgevers",
        "title": "Wtta 2027: dit verandert er als je personeel inhuurt",
        "desc": "Sinds 1 januari 2027 geldt de Wtta. Lees wat je als opdrachtgever in de horeca nu moet opschrijven en wat er op 1 juli 2027 en 1 januari 2028 verandert.",
        "h1": "Huur je personeel in? Dit verandert er",
        "lead": "Sinds 1 januari 2027 is er een nieuwe wet: de Wtta. Huur je mensen in voor je zaak of evenement, dan krijg je er ook mee te maken.",
        "kort": "De Wtta geldt ook voor bedrijven die mensen inhuren. Dit moet je nu doen, en dit komt er nog aan.",
        "tekst": [
            ("Wat is de Wtta?", ["Voluit is het de Wet toelating terbeschikkingstelling van arbeidskrachten. Een bedrijf dat personeel uitleent, heeft daar straks toestemming voor nodig. Die toestemming heet een toelating, en je vraagt hem aan bij de Nederlandse Autoriteit Uitleenmarkt (NAU).", "De wet gaat dus over de uitlener, maar ook over jou als je mensen inhuurt."]),
            ("Dit moet je nu al doen", ["Schrijf in je administratie op wie je inhuurt en van welk bedrijf diegene komt. Doe dat uiterlijk op de dag dat het werk begint. Je bewaart het minstens 7 jaar, gerekend vanaf het einde van het jaar waarin het werk stopt.", "Huur je crew bij ons, dan krijg je de namen voordat de dienst begint. Zet ze meteen in je administratie, dan ben je klaar."]),
            ("Dit komt er nog aan", ["<ul><li><b>1 juli 2027:</b> naar verwachting gaat het openbare register open. Daarin zoek je op of een bedrijf personeel mag uitlenen.</li><li><b>1 januari 2028:</b> vanaf dan mag je alleen nog mensen inhuren bij een bedrijf met een toelating of een ontheffing, of bij een bedrijf dat onder de overgangsregeling valt. De Arbeidsinspectie controleert dat.</li></ul>", "Huur je dan toch in bij een bedrijf dat niet mag uitlenen, dan kun je zelf ook een boete krijgen."]),
            ("Vraag wie de werkgever is", ["Soms zit er een bedrijf tussen. Dat heet doorlenen. Dan moeten alle bedrijven in die rij aan de regels voldoen. Vraag dus altijd bij wie iemand in dienst is.", "Bij ons is dat een payrollbedrijf dat al meer dan twintig jaar voor de horeca werkt. De regels gelden voor hen en voor ons. Wil je weten hoe het ervoor staat? Vraag het gerust aan Bradley, dan krijg je eerlijk antwoord."]),
            ("Werk je bij ons?", ["Dan hoef jij voor deze wet niks aan te vragen. Dat is werk voor de bedrijven. Hoe je contract en je loon geregeld zijn, lees je op de pagina over <a href=\"/staffable/\">Staffable</a>."]),
        ],
        "bron": 'Dit is een korte uitleg van 2 januari 2027 en geen juridisch advies. Alles staat bij de <a href="https://www.toelatinguitleenmarkt.nl/inleners" target="_blank" rel="noopener">NAU</a> en op het <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/regels-voor-het-uitlenen-en-inlenen-van-personeel-wtta/" target="_blank" rel="noopener">Ondernemersplein</a>.',
    },
]

ARTIKELEN = [
    {
        "slug": "bier-tappen", "foto": "tap", "foto2": "terras", "datum": "2026-12-29", "eb": "Achter de bar",
        "title": "Bier tappen: zo tap je een goed biertje | TribeCrew",
        "desc": "Leer bier tappen in zes stappen. Van een schoon en koud glas tot een nette schuimkraag, met de fouten die bijna iedereen in het begin maakt.",
        "h1": "Zo tap je een goed biertje",
        "lead": "Nog nooit getapt? Met deze zes stappen kom je een heel eind. De rest leer je door het vaak te doen.",
        "kort": "Zes stappen, van een schoon glas tot een nette schuimkraag.",
        "tekst": [
            ("In zes stappen", ["<ol><li><b>Pak een schoon glas.</b> Vet en zeepresten maken het schuim kapot.</li><li><b>Spoel het glas koud om.</b> Dan schuimt het bier minder snel over. Bij plastic bekers op een festival sla je dit over.</li><li><b>Houd het glas schuin</b>, ongeveer 45 graden, vlak bij de tap.</li><li><b>Doe de kraan in één keer helemaal open.</b> Een kraan die half open staat, geeft vooral schuim. Laat het eerste beetje weglopen en houd dan pas je glas eronder.</li><li><b>Zet het glas langzaam recht</b> als het voller wordt. Zo krijg je een schuimkraag van ongeveer twee vingers.</li><li><b>Kraan dicht en afschuimen.</b> Op veel plekken haal je met een spatel het schuim boven de rand weg.</li></ol>"]),
            ("Dit gaat vaak mis", ["<ul><li>Veel te veel schuim? Kijk of de kraan helemaal open staat en of je glas schuin genoeg is.</li><li>Geen schuim? Dan houd je het glas te lang schuin.</li><li>Blijft het schuimen, ook als je het goed doet? Zeg het tegen je barhoofd. Het kan aan het fust of de koeling liggen.</li></ul>"]),
            ("Schenk niet zomaar aan iedereen", ["Onder de 18 krijg je geen alcohol. Twijfel je over iemands leeftijd, dan vraag je om een ID. Koninklijke Horeca Nederland raadt aan om dat bij iedereen onder de 25 te doen. Ook iemand die duidelijk dronken is, schenk je niets meer. Vind je dat lastig om te zeggen? Haal dan je barhoofd erbij."]),
            ("Oefenen doe je op de vloer", ["Je eerste biertjes worden niet perfect en dat geeft niks. Heb je nog weinig ervaring, dan krijg je bij je eerste dienst een buddy die het voordoet. Bekijk ook de <a href=\"/vacatures/bar/\">vacature achter de bar</a>."]),
        ],
        "bron": 'Meer lezen? Koninklijke Horeca Nederland schreef over <a href="https://khn.nl/nieuws/de-kunst-van-het-tappen" target="_blank" rel="noopener">de kunst van het tappen</a> en over <a href="https://khn.nl/kennis/leeftijdsgrens-alcohol-18-jaar" target="_blank" rel="noopener">alcohol en leeftijd</a>.',
    },
    {
        "slug": "achter-de-festivalbar", "foto": "bar", "foto2": "terras", "datum": "2026-12-29", "eb": "Festivals",
        "title": "Werken achter een festivalbar: wie doet wat? | TribeCrew",
        "desc": "Uitgifte, tappen, runner of barhoofd: op een grote festivalbar heeft iedereen een eigen plek. Lees wat je op elke plek doet en waar je begint.",
        "h1": "Wie doet wat achter een festivalbar?",
        "lead": "Op een grote bar loopt niet iedereen door elkaar. Je hebt een vaste plek, en dat maakt een drukke avond een stuk makkelijker.",
        "kort": "Uitgifte, tappen, runner en barhoofd. Dit doe je op elke plek.",
        "tekst": [
            ("De uitgifte", ["Hier sta je bij de gasten. Je neemt de bestelling op, rekent af en geeft de drankjes aan. Je hoeft nog niet te kunnen tappen, dus dit is vaak een goede plek om te beginnen. Goed luisteren en vriendelijk blijven is hier het belangrijkst."]),
            ("De tap", ["Achter de uitgifte wordt getapt en ingeschonken. Jij zorgt dat er steeds drankjes klaarstaan, zodat je collega's niet hoeven te wachten. Hoe je een goed biertje tapt, lees je in <a href=\"/crew-stories/bier-tappen/\">zes stappen</a>."]),
            ("De runner", ["Een runner vult aan: drank in de koeling, bekers, ijs. Je bent veel onderweg en tilt af en toe iets zwaars. Zonder runner staat de bar zo stil."]),
            ("Het barhoofd", ["Het barhoofd verdeelt de plekken, houdt het overzicht en springt bij waar het vastloopt. Is er iets? Dan ga je naar hem of haar toe. Bij ons stuurt een <a href=\"/groeien/#captain\">Captain</a> het team op de vloer aan."]),
            ("Op een kleine bar doe je alles", ["Op een feest of in een café is de bar kleiner. Dan neem je de bestelling op, tap je zelf en ruim je ook op. Zo leer je snel. Per evenement kan het weer anders zijn, dus luister goed naar de uitleg voordat je begint."]),
        ],
        "bron": "",
    },
    {
        "slug": "eerste-festivaldienst", "foto": "schort", "foto2": "pauze", "datum": "2026-12-29", "eb": "Je eerste dienst",
        "title": "Je eerste dienst op een festival: wat neem je mee?",
        "desc": "Wat trek je aan, wat neem je mee en wat kun je verwachten? Een korte lijst voor je eerste dienst op een festival, met tips om de avond goed door te komen.",
        "h1": "Je eerste festivaldienst, dit neem je mee",
        "lead": "Een beetje zenuwachtig is normaal. Met deze lijst sta je in elk geval goed voorbereid klaar.",
        "kort": "Wat je aantrekt, wat er in je tas zit en hoe je de avond doorkomt.",
        "tekst": [
            ("In je tas", ["<ul><li>Je ID. Op veel terreinen moet je die laten zien.</li><li>Oordoppen. Je staat uren bij harde muziek.</li><li>Een opgeladen telefoon, met het adres en de tijd van je dienst.</li><li>Iets te eten en een flesje water voor onderweg.</li><li>Een trui of regenjas. Na zonsondergang koelt het snel af.</li></ul>"]),
            ("Dit trek je aan", ["Bij ons kom je in een zwarte broek en een zwart T-shirt. Doe dichte schoenen aan die je al hebt ingelopen. Je staat en loopt de hele dienst, en een terrein kan modderig zijn."]),
            ("Zo loopt het", ["Je begint voordat het publiek komt. Eerst klaarzetten, dan uitleg en je plek. Daarna wordt het druk, vaak in golven tussen de optredens door. Als de bar dichtgaat, ruim je samen op. Reken er dus op dat je later klaar bent dan de laatste gast. Ben je 17? Dan stop je voor 23.00 uur."]),
            ("Zo kom je de avond goed door", ["<ul><li>Vraag het als je iets niet weet. Dat doet iedereen in het begin.</li><li>Loop niet met lege handen. Er is altijd iets dat mee terug kan.</li><li>Drink water, ook als je geen dorst hebt.</li><li>Neem je pauze echt even weg van de bar.</li></ul>"]),
            ("Je staat er niet alleen voor", ["Heb je weinig ervaring, dan loopt er bij je eerste dienst een buddy met je mee. Waar je moet zijn staat vooraf in <a href=\"/fleks/\">de app</a>. Word je ziek, laat het ons dan meteen weten."]),
        ],
        "bron": "",
    },
]
