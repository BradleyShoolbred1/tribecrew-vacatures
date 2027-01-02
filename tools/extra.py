"""Wat elke pagina zelf te vertellen heeft. Daarna `python tools/bouw.py` draaien.

Spelregel: een onderwerp staat op één pagina. Past het ook ergens anders, dan verwijzen we ernaar.
Alleen feiten die kloppen. Werktijden van 17-jarigen en belasting terugvragen zijn op 2 januari 2027
nagelezen bij rijksoverheid.nl en belastingdienst.nl. Bedragen komen uit LOON in inhoud.py ({17x5} = loon met 17 jaar, 5 uur).

Vormen:
  ("gids", titel, inleiding, foto, [(kop, tekst)])           foto met een lijst ernaast
  ("keus", titel, inleiding, (kop, [punten]), (kop, [punten])) twee vlakken naast elkaar
  ("som", titel, inleiding, [(klein, groot, tekst)], noot)     bedragen groot in beeld
  ("lijn", titel, inleiding, [(label, kop, tekst)])            vier stappen op een lijn
  ("woorden", titel, inleiding, [(woord, uitleg)])             woordenlijst
  ("vergelijk", titel, inleiding, [koppen], [(naam, link, [1 tot 3], tekst)])
"""

EXTRA = {
    "bijbaan/": [
        ("som", "Wat levert één avond op?", "Stel, je werkt op zaterdag van 18.00 tot 23.00 uur. Dat is vijf uur.",
         [("Je bent 17", "{17x5}", "Genoeg voor een avond uit en nog wat over."), ("Je bent 18", "{18x5}", "Vier zaterdagen is samen {18x20}."), ("Je bent 19", "{19x5}", "Vier zaterdagen is samen {19x20}.")],
         'Bruto, met vakantiegeld en vakantie-uren erbij. Zonder pauze gerekend, want die is onbetaald. Andere uren? <a href="/loon/#rekenen">Reken het zelf uit</a>.'),
        ("gids", "Zo houd je het vol naast school", "Werken moet leuk blijven, ook in een drukke schoolweek.", "duo", [
            ("Zet je toetsweken er nu al in", "Je schoolrooster weet je vaak ver vooruit. Zet de drukke weken meteen in de app, dan vragen we je dan niet."),
            ("Kies je avond slim", "Na een zaterdagavond kun je uitslapen. Na een donderdag zit je vrijdag weer in de les."),
            ("Begin rustig", "Draai eerst een paar diensten en kijk hoe het gaat. Meer werken kan later altijd nog."),
            ("Zeg het als het te veel wordt", "Eén appje en we kijken samen naar je planning. Dat hebben we liever dan dat je met tegenzin komt.")]),
        ("lijn", "Zo ziet een zaterdagavond eruit", "Een voorbeeld, want elke plek heeft zijn eigen tempo.", [
            ("17.45", "Je komt binnen", "Tas weg, schort om. Je hoort waar je staat en wat er vanavond gebeurt."),
            ("18.00", "Alles klaarzetten", "Koeling vol, glazen op hun plek. Dat scheelt straks een hoop geren."),
            ("20.00", "Nu is het druk", "Iedereen wil tegelijk iets. Je doet één ding tegelijk en je collega's ook."),
            ("23.00", "Klaar", "De volgende ploeg neemt het over, of je ruimt samen op. Daarna naar huis.")]),
    ],
    "bijbaan-17-jaar/": [
        ("gids", "School telt ook mee", "De uren die je op school zit, tellen in de wet als werktijd. Dat vergeten veel mensen.", "pauze", [
            ("Op een schooldag", "Heb je zes uur les gehad, dan mag je die dag nog drie uur werken. Zo kom je samen op negen."),
            ("In het weekend", "Dan heb je geen les en kun je een hele dienst draaien. Daarom werk je met 17 het makkelijkst op zaterdag."),
            ("Je pauze", "Werk je meer dan 4,5 uur, dan heb je recht op een half uur pauze achter elkaar."),
            ("Op zondag", "Dat mag alleen als jij het zelf goedvindt. Je hebt minstens 13 zondagen per jaar vrij.")]),
        ("keus", "Wat mag je wel en niet doen?", "Je mag met 17 bijna alles in de horeca. Een paar dingen laten we aan een ander over.",
         ("Dit doe je gewoon", ["Bier tappen en wijn inschenken", "Bestellingen opnemen en afrekenen", "Borden en glazen rondbrengen", "Helpen in de keuken en bij de afwas"]),
         ("Dit doe je niet", ["Werken na 23.00 uur", "Werken met giftige of bijtende stoffen", "Zelf drinken, ook niet na je dienst", "Alcohol geven aan iemand onder de 18"])),
        ("lijn", "En als je 18 wordt?", "", [
            ("Loon", "Je gaat erop vooruit", "Van €10,05 naar €11,88 per uur, alles inbegrepen."),
            ("Tijd", "Je mag later door", "De grens van 23.00 uur geldt dan niet meer. Je kunt dus ook afsluiten."),
            ("School", "Lesuren tellen niet meer mee", "De regels voor jongeren stoppen op je verjaardag."),
            ("Werk", "De rest blijft hetzelfde", "Je eigen plek, je eigen team. Je hoeft je niet opnieuw aan te melden.")]),
    ],
    "tussenjaar/": [
        ("gids", "Drie manieren om je jaar in te delen", "Er is geen goede of foute. Vertel ons wat je plan is, dan denken we mee.", "duo", [
            ("Eerst sparen, dan weg", "Je werkt een paar maanden door en gaat daarna reizen. Geef je vertrekdatum vroeg door, dan houden we er rekening mee."),
            ("Naast een andere baan", "Overdag iets anders, bij ons de avonden en weekenden. Zeg het er wel bij, zodat je niet te veel uren maakt."),
            ("Uitzoeken wat je leuk vindt", "Draai eens mee achter de bar, in de bediening en in de keuken. Zo merk je vanzelf of horeca iets voor je is.")]),
        ("keus", "Handig om vooraf te regelen", "Met een beetje voorbereiding heb je er het hele jaar plezier van.",
         ("Spreek dit met ons af", ["Hoeveel dagen per week je wilt werken", "Wanneer je weg bent of op reis gaat", "Of je daarna wilt blijven, naast je studie", "Wat je dit jaar wilt leren"]),
         ("Regel dit voor jezelf", ["Geld apart voor de weken dat je vrij bent", "Vervoer voor als je laat klaar bent", "Je inschrijving voor volgend jaar", "Je belastingaangifte na afloop van het jaar"])),
        ("lijn", "Zo kan je jaar lopen", "Geen vast plan, wel een idee van wat er kan.", [
            ("Maand 1", "De basis", "Je werkt mee op verschillende plekken en leert het tempo kennen."),
            ("Maand 2 en 3", "Je eigen plek", "Je weet wat je leuk vindt en wordt daar steeds beter in."),
            ("Halverwege", "Even stilstaan", "Bevalt het? Wil je meer werken, minder, of juist iets nieuws leren? We hebben het erover."),
            ("Daarna", "Studeren of verder", "Ga je naar school, dan kun je blijven als bijbaan. Je kent de weg al.")]),
    ],
    "vakantiewerk/": [
        ("som", "Wat verdien je in een week?", "Stel, je werkt drie dagen van zes uur. Dat is achttien uur in een week.",
         [("Je bent 17", "{17x18}", "Na drie weken is dat {17x54}."), ("Je bent 18", "{18x18}", "Na drie weken is dat {18x54}."), ("Je bent 21 of ouder", "{21x18}", "Na drie weken is dat {21x54}.")],
         'Bruto, met vakantiegeld en vakantie-uren erbij en zonder pauze gerekend. Het is een voorbeeld: hoeveel diensten er zijn, hangt af van wat er te doen is.'),
        ("lijn", "Zo ben je op tijd klaar om te beginnen", "Dit is ongeveer hoe het loopt als je je een maand van tevoren meldt.", [
            ("Week 1", "Je stuurt een appje", "Zet erbij in welke weken je kunt en wanneer je zelf weg bent."),
            ("Week 2", "We maken kennis", "We spreken af welke weken je werkt en wat je gaat doen."),
            ("Week 3", "Je papieren", "Je geeft je gegevens door en tekent je contract."),
            ("Week 4", "Je eerste dienst", "Je kiest je diensten in de app en komt alvast een keer meedraaien, als dat past.")]),
        ("keus", "Vakantiewerk of een vaste bijbaan?", "Twijfel je? Dit is het verschil.",
         ("Vakantiewerk past als", ["Je door het jaar geen tijd hebt", "Je in korte tijd wat wilt verdienen", "Je eerst wilt kijken of het bevalt"]),
         ("Een bijbaan past als", ["Je elke week wel een dag kunt", "Je een vast team om je heen wilt", "Je wilt doorgroeien"])),
    ],
    "horeca-zonder-ervaring/": [
        ("lijn", "Je eerste diensten", "Bij de één gaat het sneller dan bij de ander. Dat maakt niet uit.", [
            ("1e dienst", "Kijken en meedoen", "Je leert waar alles staat. Glazen ophalen, tafels afruimen en vooral veel vragen."),
            ("2e dienst", "Zelf iets oppakken", "Je krijgt een eigen plek, zoals de uitgifte of een paar tafels. Je buurman of buurvrouw helpt."),
            ("3e dienst", "Tempo maken", "Je weet de weg en hoeft minder na te denken. Je merkt dat het lekker gaat lopen."),
            ("Daarna", "Kiezen wat bij je past", "Bar, bediening of keuken? Je hebt nu een idee. Zeg het, dan kijken we of het kan.")]),
        ("woorden", "Woorden die je gaat horen", "In de horeca praten ze soms in code. Dit betekent het.", [
            ("Mise en place", "Alles klaarzetten voordat de gasten komen. Meestal zeggen we gewoon mise."),
            ("Fust", "Het vat waar het bier in zit. Is het leeg, dan roep je dat het fust op is."),
            ("Uitgifte", "De plek waar drankjes of borden klaarstaan om mee te nemen."),
            ("Debarrasseren", "Een duur woord voor afruimen."),
            ("Couvert", "Het bestek, glas en servet voor één gast."),
            ("Runner", "Degene die aanvult en heen en weer loopt, zodat de rest door kan."),
            ("Plateau", "Een dienblad. Je draagt het op je vlakke hand, met het zwaarste in het midden."),
            ("Achter!", "Dat roep je als je achter iemand langs loopt. Zo botst er niemand."),
            ("Afsluiten", "Schoonmaken en bijvullen als de laatste gast weg is.")]),
        ("keus", "Hier let een gast op", "Niemand ziet dat je nieuw bent als je deze dingen goed doet.",
         ("Doe dit", ["Kijk iemand aan en zeg gedag", "Zeg dat je eraan komt als het druk is", "Herhaal de bestelling even", "Haal een collega als je iets niet weet"]),
         ("Laat dit", ["Op je telefoon zitten in het zicht", "Met je rug naar de gasten staan", "Gokken wat er in een gerecht zit", "Met lege handen teruglopen"])),
    ],
    "horecaliefhebbers/": [
        ("gids", "Hier komt je ervaring van pas", "Je hoeft bij ons niet te doen alsof je het voor het eerst doet.", "regiomanager", [
            ("Zeg wat je kunt", "Heb je getapt, een wijk gedraaid of een zaal geleid? Vertel het bij het kennismaken, dan zetten we je op een plek die erbij past."),
            ("Help een nieuwe op weg", "Jij weet nog hoe je eerste drukke avond was. Een goede buddy maakt dan het verschil."),
            ("Denk mee", "We zijn net begonnen, dus er ligt nog veel open. Zie je dat iets handiger kan, zeg het dan. Daar doen we iets mee."),
            ("Heb je een vakdiploma?", "Meld het meteen. Onze loontabel gaat over werk zonder vakdiploma, dus dan kijken we samen wat er voor jou geldt.")]),
        ("keus", "Is dit wat je zoekt?", "We zijn er liever vooraf eerlijk over.",
         ("Dit vind je bij ons", ["Steeds een andere plek en een ander publiek", "Een klein team waar je iedereen kent", "Een oprichter die zelf naast je staat", "Ruimte om te groeien terwijl wij groeien"]),
         ("Dit vind je nog niet", ["Elke week een vol rooster", "Een vaste zaak waar je altijd staat", "Alles al tot in de puntjes geregeld", "Diensten in heel Nederland"])),
        ("gids", "Werk je hiernaast nog ergens anders?", "Dat kan prima. Let dan op deze vier dingen.", "spoelen", [
            ("Vertel het je andere baas", "Soms staat er iets over in je contract. Beter even vragen dan er later gedoe over krijgen."),
            ("Loonheffingskorting", "Die gebruik je bij één werkgever, meestal waar je het meest verdient. Anders moet je later terugbetalen."),
            ("Genoeg rust", "Na een late dienst kun je niet vroeg bij je andere werk beginnen. Tussen twee werkdagen hoort 11 uur rust te zitten."),
            ("Geef je drukke weken door", "Dan vragen we je niet voor een zaterdag waarop je al ergens anders staat.")]),
    ],
    "werken-op-festivals/": [
        ("lijn", "Een festivaldag van begin tot eind", "Ieder festival is anders, maar zo gaat het vaak.", [
            ("Vooraf", "Melden en omkleden", "Je laat je ID zien, krijgt je bandje en zoekt je team op."),
            ("Open", "De eerste gasten", "Nog rustig. Mooi moment om je plek en je collega's te leren kennen."),
            ("Piek", "Alles tegelijk", "Na een groot optreden komt iedereen dorst lessen. Dan helpt het dat je een vaste plek hebt."),
            ("Dicht", "Samen opruimen", "De muziek stopt, de bar moet nog schoon. Daarna napraten en naar huis.")]),
        ("keus", "Is festivalwerk iets voor jou?", "Het is mooi werk, maar niet voor iedereen.",
         ("Je vindt het leuk als", ["Je energie krijgt van drukte", "Je tegen wat regen en modder kunt", "Je graag de hele dag op de been bent", "Je met veel mensen wilt samenwerken"]),
         ("Kies liever iets anders als", ["Je vooral rustig contact met gasten zoekt", "Harde muziek je snel te veel is", "Lang staan lastig voor je is", "Je op tijd in bed wilt liggen"])),
        ("gids", "Werken tijdens een festival, niet feesten", "Dat is het grootste verschil met een kaartje kopen.", "tap", [
            ("Je hoort de muziek wel", "Maar je staat achter de bar en niet vooraan. Reken er niet op dat je een optreden helemaal ziet."),
            ("Niet drinken onder werktijd", "Ook geen biertje van een gast. Je werkt met geld en alcohol, dus je hoofd moet helder zijn."),
            ("Regel je terugreis vooraf", "Het is laat, en op en rond een terrein is het druk. Spreek af met wie je rijdt."),
            ("Wat neem je mee?", 'We hebben een <a href="/crew-stories/eerste-festivaldienst/">paklijst gemaakt</a>, van oordoppen tot regenjas.')]),
    ],
    "voor-ouders/": [
        ("gids", "Zo kun je helpen", "Je kind regelt het zelf. Een beetje hulp op de achtergrond is vaak wel fijn.", "pauze", [
            ("Lees het contract samen door", "Snappen jullie iets niet, bel dan even voordat er getekend wordt."),
            ("Spreek af hoe je kind thuiskomt", "Een dienst kan tot 23.00 uur duren. Zorg dat er vooraf een lift, fiets of bus geregeld is."),
            ("Houd de schoolweek in de gaten", 'Met 17 tellen lesuren mee als werktijd. Hoe dat zit, staat bij <a href="/bijbaan-17-jaar/">werken met 17 jaar</a>.'),
            ("Vraag samen belasting terug", "Wie naar school gaat en een bijbaan heeft, kan vaak belasting terugkrijgen. Dat kan tot vijf jaar na afloop van het jaar.")]),
        ("keus", "Wat spreken we met elkaar af?", "Werken is ook leren je afspraken na te komen. Daar helpen we bij.",
         ("Dit mag je van ons verwachten", ["We plannen binnen de regels voor 17-jarigen", "Er is op elke dienst een aanspreekpunt", "We bellen je kind terug als er iets is", "Je kunt ons altijd zelf bellen"]),
         ("Dit vragen we van je kind", ["Zelf appen of bellen, niet via jou", "Op tijd zijn en netjes gekleed", "Zich op tijd afmelden", "Het zeggen als iets niet goed voelt"])),
    ],
    "vacatures/": [
        ("vergelijk", "Vergelijk de vier functies", "Hoe meer bolletjes, hoe meer je ervan krijgt.", ["Gasten", "Lopen", "Tillen"], [
            ("Bediening", "/vacatures/bediening/", [3, 3, 1], "Voor wie graag een praatje maakt."),
            ("Barkeeper", "/vacatures/bar/", [3, 1, 2], "Voor wie van tempo houdt."),
            ("Partycatering", "/vacatures/partycatering/", [2, 3, 3], "Voor wie niet stil kan zitten."),
            ("Keukenhulp", "/vacatures/keukenhulp/", [1, 2, 2], "Voor wie liever achter de schermen werkt.")]),
    ],
    "vacatures/bediening/": [
        ("gids", "Zo loop je een lekkere dienst", "Kleine dingen die je snel onder de knie hebt.", "tussenjaar", [
            ("Zwaar in het midden", "Zet volle glazen in het midden van je dienblad en de lichte eromheen. Bij het afruimen haal je steeds van twee kanten."),
            ("Kijk rond voordat je loopt", "Zie je een lege tafel of een opgestoken hand? Neem het meteen mee, dan loop je de helft."),
            ("Herhaal de bestelling", "Dat kost tien tellen en scheelt je een keer extra lopen."),
            ("Allergie? Altijd vragen", "Weet je niet wat er in een gerecht zit, dan vraag je het aan de keuken. Nooit gokken.")]),
        ("keus", "Past de bediening bij jou?", "",
         ("Ja, als je", ["Makkelijk op mensen afstapt", "Onthoudt wie wat besteld heeft", "Rustig blijft als een gast moppert"]),
         ("Kijk verder als je", ['Liever niet met gasten praat. Kijk dan bij <a href="/vacatures/keukenhulp/">keukenhulp</a>', 'Het liefst op één plek staat. Dan past <a href="/vacatures/bar/">de bar</a> beter'])),
    ],
    "vacatures/bar/": [
        ("gids", "Zo houd je de rij kort", "Een goede bar draait op kleine gewoontes.", "inschenken", [
            ("Zeg wie er aan de beurt is", "Kijk iemand aan en knik. Wie weet dat hij gezien is, wacht rustiger."),
            ("Eerst alles, dan afrekenen", "Vraag de hele bestelling in één keer. Zo hoef je niet vier keer terug."),
            ("Pak in een vaste volgorde", "Fris en wijn eerst, bier als laatste. Dan staat er nog schuim op als de gast het krijgt."),
            ("Tap het goed", 'Hoe dat moet, lees je stap voor stap in <a href="/crew-stories/bier-tappen/">zo tap je een goed biertje</a>.')]),
        ("keus", "Nee zeggen hoort erbij", "Met alcohol schenken heb je een beetje verantwoordelijkheid. Je staat er niet alleen voor.",
         ("Dit doe jij", ["Om een ID vragen als je twijfelt", "Niets schenken onder de 18", "Stoppen als iemand duidelijk te veel op heeft", "Rustig blijven en het kort houden"]),
         ("Dit doet je barhoofd", ["Erbij komen als een gast boos wordt", "Beslissen als jij het niet weet", "Beveiliging inschakelen als die er is"])),
    ],
    "vacatures/partycatering/": [
        ("gids", "Zo zie je het werk", "Het mooiste compliment is dat niemand iets mist.", "buffet", [
            ("Vul aan voor het op is", "Half leeg is het moment om te lopen. Is het leeg, dan ben je te laat."),
            ("Loop nooit met lege handen", "Volle bakken heen, lege glazen terug."),
            ("Til slim", "Zak door je knieën en houd het dicht bij je lijf. Is het te zwaar, dan til je met zijn tweeën."),
            ("Houd het buffet netjes", "Lepel terug in de goede schaal en kruimels weg. Dat ziet een gast meteen.")]),
        ("keus", "Past partycatering bij jou?", "",
         ("Ja, als je", ["Graag bezig bent met je handen", "Zelf ziet wat er moet gebeuren", "Van afwisseling houdt"]),
         ("Kijk verder als je", ['Vooral met gasten wilt praten. Dan past <a href="/vacatures/bediening/">de bediening</a> beter', "Niet goed kunt tillen. Zeg het gerust, dan zoeken we een andere plek"])),
    ],
    "vacatures/keukenhulp/": [
        ("gids", "Zo blijf je de drukte voor", "In een keuken telt orde. Wie netjes werkt, is ook sneller klaar.", "buffet", [
            ("Ruim op terwijl je werkt", "Een schone plank en een lege spoelbak. Dan kom je niet klem te staan als het losbarst."),
            ("Was je handen vaak", "Voor je begint, na rauw vlees of vis en na het afruimen."),
            ("Zeg wat je doet", "Roep het als je achter iemand langs loopt of iets heets draagt. In een kleine keuken is dat normaal."),
            ("Let op je schoenen", "De vloer wordt nat. Kom op dichte schoenen met een goede zool.")]),
        ("keus", "Past de keuken bij jou?", "",
         ("Ja, als je", ["Liever doorwerkt dan praat", "Graag weet wat je taak is", "Wilt zien hoe een kok werkt"]),
         ("Kijk verder als je", ["Slecht tegen warmte en herrie kunt", 'Juist tussen de gasten wilt staan. Kijk dan bij <a href="/vacatures/bediening/">de bediening</a>'])),
    ],
    "loon/": [
        ("som", "Zo wordt €9,94 samen €11,88", "Dit is het uurloon van iemand van 18. Bij een andere leeftijd werkt het net zo.",
         [("Je uurloon", "€9,94", "Dit krijg je voor een uur werken."), ("Vakantiegeld", "€0,80", "Dat is 8% van je uurloon."), ("Vakantie-uren", "€1,14", "Dat is 10,64% over je uurloon en vakantiegeld samen.")],
         "Werk je een dienst van vijf uur, dan is dat bruto {18x5}."),
        ("gids", "Waarom is je netto loon anders?", "Wat je op je rekening krijgt, is meestal iets minder dan de tabel. Dit speelt mee.", "core-crew", [
            ("Er gaat belasting af", "Hoeveel, hangt af van wat je verdient en of je de loonheffingskorting gebruikt."),
            ("Je pauze telt niet mee", "Die is standaard onbetaald. Van een avond van zes uur met een half uur pauze krijg je vijf en een half uur betaald."),
            ("Je kunt geld terugkrijgen", 'Ga je naar school en heb je een bijbaan, dan kun je na afloop van het jaar vaak belasting terugvragen. Dat kan tot vijf jaar later, bij de <a href="https://www.belastingdienst.nl/wps/wcm/connect/nl/jongeren/content/kan-ik-belasting-terugvragen" target="_blank" rel="noopener">Belastingdienst</a>.'),
            ("Het staat op je loonstrook", 'Regel voor regel. Hoe je die leest, staat bij <a href="/staffable/#loonstrook">Staffable</a>.')]),
    ],
    "groeien/": [
        ("gids", "Hoe weet je dat je eraan toe bent?", "We houden geen lijstje met punten bij. Dit zien we wel.", "duo", [
            ("Van Crew naar Core Crew", "Je bent er als je zegt dat je er bent. Je ziet zelf wat er moet gebeuren en nieuwe mensen komen vanzelf naar jou toe."),
            ("Van Core Crew naar Captain", "Je kijkt verder dan je eigen plek. Je blijft rustig als het vastloopt en durft te zeggen wat er moet gebeuren."),
            ("Van Captain naar Chief", "Je zorgt niet alleen voor je dienst van vandaag, maar ook dat volgende week klopt. Crew en klanten bellen jou.")]),
        ("keus", "Wat doe jij en wat doen wij?", "Groeien doe je samen.",
         ("Dit doe jij", ["Zeg dat je meer wilt, we kunnen het niet raden", "Vraag na een dienst wat er beter kon", "Werk ook eens op een plek die je niet kent", "Help iemand die nieuw is"]),
         ("Dit doen wij", ["Eerlijk zeggen waar je staat", "Je laten meekijken met een Captain", "Je niet in het diepe gooien", "Het ook goed vinden als je Crew wilt blijven"])),
    ],
    "werkgebied/": [
        ("gids", "Hoe kom je er?", "Kijk dit na voordat je je aanmeldt voor een dienst.", "terras", [
            ("Met de auto", "Dat is vaak het makkelijkst, zeker als je laat klaar bent. Rijd je samen met een collega, dan is de terugweg ook gezelliger."),
            ("Met het openbaar vervoer", "Tilburg heeft een station. Veghel, Gemert en Zoelen niet, daar ben je op de bus aangewezen."),
            ("Terug na een late dienst", "Kijk vooraf hoe laat de laatste bus of trein gaat. Die is vaak al weg als de bar dichtgaat."),
            ("Lukt het niet?", "Zeg het bij het kennismaken. Dan kijken we welke plek voor jou wel handig is.")]),
        ("som", "Hoe ver is het vanaf Oss?", "Zo ver is het ongeveer in een rechte lijn. Over de weg is het altijd iets verder.",
         [("Veghel", "17 km", "De dichtstbijzijnde plek."), ("Zoelen", "18 km", "Aan de andere kant van de Maas en de Waal."), ("Gemert", "26 km", "Richting de Peel."), ("Tilburg", "37 km", "Het verst weg, wel met de trein te doen.")], ""),
        ("lijn", "Van thuis naar je dienst", "Zo sta je er op tijd en weet je waar je moet zijn.", [
            ("Dag ervoor", "Adres en tijd nakijken", "Die staan in de app. Kijk ook meteen waar je kunt parkeren of uitstapt."),
            ("Vooraf", "Kleding en telefoon", "Zwarte kleding aan, dichte schoenen, telefoon opgeladen. Die heb je nodig om in te checken."),
            ("Onderweg", "Loopt het uit?", "Bel meteen, ook als het maar tien minuten is. Dan kan iemand je plek even overnemen."),
            ("Op de plek", "Melden", "Zoek je aanspreekpunt op. Die laat je zien waar je spullen kunnen liggen en waar je begint.")]),
    ],
    "team/": [
        ("gids", "Bij wie moet je zijn?", "Zo ben je niet drie appjes verder voordat je antwoord hebt.", "cocktail", [
            ("Tijdens je dienst", "Je aanspreekpunt op de vloer. Wie dat is, hoor je voordat je begint."),
            ("Je planning", 'Kijk eerst in <a href="/fleks/">Fleks</a>. Staat het er niet, app dan Bradley.'),
            ("Je loon of contract", 'Daarvoor ga je naar <a href="/staffable/">Staffable</a>. Gaat het over je uren, dan kom je bij ons.'),
            ("Iets wat niet goed voelt", "Een gast die te ver gaat, gedoe met een collega of gewoon een rotdienst. Bel Bradley, ook als je denkt dat het niks is.")]),
        ("keus", "Wat we van elkaar verwachten", "Dit geldt voor iedereen, ook voor Bradley.",
         ("Hier kun je op rekenen", ["Een vraag is nooit dom, ook niet de derde keer", "Fouten bespreken we rustig, en niet waar gasten bij zijn", "Niemand blijft alleen achter met de rommel", "Je hoort het ook als je iets goed doet"]),
         ("Dit vragen we van jou", ["Je bent er als je zegt dat je er bent", "Je helpt ook als het niet jouw klus is", "Je zegt het op tijd als iets niet lukt", "Je praat met iemand en niet over iemand"])),
    ],
    "solliciteren/": [
        ("keus", "Waar hebben we het over?", "Bij het kennismaken is er geen goed of fout antwoord. Het helpt wel als je hier al even over nadenkt.",
         ("Dit vragen wij jou", ["Welke dagen kun je meestal?", "Wat lijkt je leuk, en wat echt niet?", "Heb je al eens in de horeca gewerkt?", "Hoe kom je op je werk en weer thuis?"]),
         ("Dit kun je ons vragen", ["Hoeveel diensten zijn er nu?", "Met wie sta ik op mijn eerste dienst?", "Wanneer krijg ik mijn eerste loon?", "Wat als het toch niet bevalt?"])),
        ("gids", "Een goed appje in vier zinnen", "Je hoeft er geen brief van te maken. Dit is genoeg.", "level-crew", [
            ("Wie je bent", "Je naam, je leeftijd en waar je woont."),
            ("Wat je leuk lijkt", "Eén functie of meer. Weet je het niet, zet dat er dan gewoon bij."),
            ("Wanneer je kunt", "Bijvoorbeeld elk weekend, of alleen in de zomervakantie."),
            ("Waarom horeca", "Eén zin is genoeg. Omdat je van drukte houdt, omdat een vriend er al werkt, het is allemaal goed.")]),
    ],
}
