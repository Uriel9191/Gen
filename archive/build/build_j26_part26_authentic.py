#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 26 (skany #626-#650) — Generator głównej bazy J26:
tworzy main_data_j26_part26.json na bazie main_data_j26_part25.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part25.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 625, f"Oczekiwano 625 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 626,
        "plik": "35_40_0_1_26_626_2063620.jpg",
        "pagina": "fol. 306r (306)",
        "rok": 1732,
        "kategoria": "Intromisja / Dekret / Manifestacja / Inkwizycja",
        "osoby_i_podmioty": "Benedykt Świątkowski [Świątkowski]; Andrzej Zdyb [Zdyb]; Andrzej Sadowski [Sadowski]; Marcin Cwieka [Cwieka]; Jan Barankowicz [Barankowicz]; Jan Chordejowski [Chordejowski]; Maryasz Struga [Struga]; Paweł Wiatrek [Wiatrek]; Jerzy Celej [Celej]; Marcinowa Wardężyna [Wardęga]",
        "opis_pozycji": "Dokończenie intromisji z poprzedniego skanu (obecni burmistrz Benedykt Świątkowski, ławnik Andrzej Zdyb, pisarz Andrzej Sadowski); dekret (środa przed Zielonymi Świątkami 1732) Marcina Cwieki z żoną przeciw Janowi Barankowiczowi i żonie o dług 12 zł (8 zł i 4 zł); manifestacja Jana Chordejowskiego przeciw Maryaszowi Strudze; inkwizycja (piątek przed Zielonymi Świątkami 1732) z instancji Pawła Wiatrka — zeznanie Jerzego Celeja o kłótni Marcinowej Wardężyny z wujem Pawłem Wiatrkiem na wołowej skórze.",
        "kwoty_podatki": "12 zł; 8 zł; 4 zł",
        "transkrypcja": (
            "306\n"
            "Swiątkowski B. K., Andrzej Zdybiowicz Ł. K., Andrzej Sadowski.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Pentecostes 1732 Ano.\n"
            "W sprawie y Akcyi między Ucciwym Marcinem Cwieką y Małżonką Jego Aktorami a Pozwanym Sław. Janem Barankowiczem y Małżonką Jego ato ratione długu zł: Nro 12 co sobie Aktorowie pretendują u Pozwanych zł: ośm co Pozwany wziął z Bratem swym a złotych 4 z sam pozwanego za stariną dawno został których Pozwany neguie Sąd Ninieyszy Sprawy między stronami wyrozumiawszy nakazuie aby Pozwany oddał Aktorom po Świętym Janie trzeciego dnia zł: 8 a między temi tygodniami aby się pozwany z Bratem swym rozsądził a złotych zaś 4 Aktorka ma Jurament wykonać po odebraniu ośmiu złotych a Pozwany powinien będzie bez żadney turbacyi y prawnych terminów pod zakładem więzienia tydzień siedzieć. Strony zaś poswarku iest dyllatia do przyszłego.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem Manifestował się Sław: Jan Chordejowski przeciw Maryaszowi Strudze który Manifestantowi według dekretu zadość nieuczynił.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta ante Pentecostes 1732 Ano.\n"
            "Na Instancyą Ucciwego Pawła Wiatrka wysłuchana iest Inkwizycya którey Inkwizycyi tenor takowy:\n"
            "Ucciwy Jerzy Celey tacto pectore recognovit będąc u Wuias o potrzebie swoiey potem idąc już do Chałupy niewiem z kąd się poswar wszczął między Marcinową Wardężyną y Wuiem tylko to słyszał co wołała Wardężyna na Wuia ty złodzieiu... y innemi słowami wołali oboie na siebie co tych słów... by... y na wołowey skórze."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 627,
        "plik": "35_40_0_1_26_627_2064215.jpg",
        "pagina": "fol. 306v (306v)",
        "rok": 1732,
        "kategoria": "Dekret / Inkwizycja / Rezygnacja",
        "osoby_i_podmioty": "Paweł Wiatrek [Wiatrek]; Marcinowa Wardężyna [Wardęga]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Stanisławowa Wilkowa [Wilk]; Maryasz Struga [Struga]; Moszek Gorayski [Moszek Gorayski]; Rochla Zelikówna [Rochla Zelikówna]; Jędrzej Jankowicz [Jankowicz]; Magdalena Śmigurówna [Śmigura?]",
        "opis_pozycji": "Dekret Pawła Wiatrka przeciw Marcinowej Wardężynie o poswar po pobiciu córki (wadium 6 grzywien i tydzień więzienia, przeprosiny); inkwizycja z instancji Leybusia Ayzykowicza — zeznanie Stanisławowej Wilkowej młynarki podmiejskiej o słodzie Maryasza Strugi; początek rezygnacji z placu i spalonej w pożarze miasta chałupy przez Jędrzeja Jankowicza i Magdalenę Śmigurównę na rzecz Moszka Gorayskiego i Rochli Zelikówny za dług 200 zł.",
        "kwoty_podatki": "6 grzywien; 200 zł",
        "transkrypcja": (
            "Sub Eodem Actu 306v\n"
            "W sprawie y Akcyi między U: Pawłem Wiatrkiem Aktorem a Pozwaną U: Marcinową Wardężyną ato ratione poswaru między sobą iako się między z Inkwizycyi pokazało który poswar z tego się stanął że pobił pozwanej córkę że sama sobie sprawiedliwość uczyniła a sąsiadów do tey szkody niewiódł Pozwana zaś winna że wołała na Aktora złodzieystwo y kurewstwo Sąd Ninieyszy między stronami zważywszy nakazuie uważając na dalsze czasy aby między sobą spokoynie siedzieli więc obiedwie strony aby dały po grzywnie sądowi y więzienia po dniu iednym a by pozwana publice przeprosiła. Vadia na potem któraby strona stronie okazyą dać miała ta strona ma dać Grzywien 6 y więzienia tydzień siedzieć które Grzywny maią się obrócić połowę stronie y sądowi drugą połowę.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Niewiernego Leybusia Ayzykowicza wysłuchana iest Inkwizycya:\n"
            "Stanisławowa Wilkowa Młynarka podmieyska Sub Juramento pectorali iż Maryasz Struga... będąc ja Wdową... mój mąż teraźnieyszy y Mikołaj Maik...\n"
            "Sub Eodem Actu.\n"
            "Na placu matygo w żytach leżącego na którym placu teraz a tym na chałupie która podczas Miasta Spalenia się zgorzała na tymże domostwie y placu według taxy ma dług Starozakonny Mosiek Gorayski y Rochla Zelikówna Małżonkowie złotych Nro 200 u Ucciwego Jędrzeja Jankowicza y Magdaleny Śmigurówny Małżonków którzy pomienieni Małżonkowie niemaiąc już czym wypłacić tego długu dobrowolnie czasy wiecznemi rezygnowali y już nic więcey upominać się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 628,
        "plik": "35_40_0_1_26_628_2064243.jpg",
        "pagina": "fol. 307r (307)",
        "rok": 1732,
        "kategoria": "Rezygnacja / Dekret",
        "osoby_i_podmioty": "Jędrzej Jankowicz [Jankowicz]; Moszek Gorayski [Moszek Gorayski]; Michał Posoniak [Posoniak]; Kazimierzowa Solicka [Solicki]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]",
        "opis_pozycji": "Dokończenie rezygnacji Jędrzeja Jankowicza dla Moszka Gorayskiego (spalenie chałupy); dekret Moszka Gorayskiego przeciw Michałowi Posoniakowi o 36 zł 22 gr długu zapisanego za Kazimierzową Solicką na chałupie (Moszek ma wejść jako komornik do chałupy aż do wyliczenia sumy, a Posoniak ustąpić z chałupy Solickiej, bo w niej przez niemały czas partycypował).",
        "kwoty_podatki": "36 zł 22 gr; 5 zł",
        "transkrypcja": (
            "307\n"
            "...małżonków nie powinien się będzie upominać gdyż mu niedał przedać Chałupy przed spaleniem y taxę deklarował oddać Gorayski.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Moszkiem Gorayskim Aktorem a Pozwanym Ucciwym Michałem Posoniakiem ato ratione długu to iest o złotych Nro 36 gr 22 które przyjął pozwany za Sław. Kazimierzową Solicką także zapisał się na swoiey Chałupie Aktorowi iako powinna będzie oddać bez wszelkiey kłótni y prawnych terminów iak się powróci od Męża zaraz do Chałupy która Solicka do tych czas tego długu nieoddała ale w rękomię wprawiła Pozwanego a do tego pozwanemu winna skrom długu Gorayskiego złotych 5 co płacił za nią Ozyi Moskowiczowi. Sąd Ninieyszy między Stronami zważywszy y one dobrze skrutyniowawszy aby Aktor ten pomieniony dług zł: według Zapisu na Chałupę danego aby sobie wszedł... wprowadzić do Chałupy za komornika y utrzymywać póko mu summa nie będzie effektywnie wyliczona. Pozwany zaś za swój dług ma... fantować lub w swym długu którą powinien w Cechu odebrać od Kazimierzowey Solickiey po którym odebraniu ma... aby się eo instanti rugował z Chałupy Solickiey co na piąciu złotych lubo będzie szkodował ale musi przebaczyć że tey chałupy był partycypantem przez czas niemały."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 629,
        "plik": "35_40_0_1_26_629_2063639.jpg",
        "pagina": "fol. 307v (307v)",
        "rok": 1732,
        "kategoria": "Inkwizycja kryminalna / Obdukcja",
        "osoby_i_podmioty": "Jan Muszka [Muszka?]; Maryna Smoczkówna [Smoczek?]; Rożysz [Rożysz?]",
        "opis_pozycji": "Proces kryminalno-obyczajowy (sobota przed Świętą Trójcą 1732): dobrowolne wyznanie («confessio») Jana Muszki ze wsi Suchyni o grzech kazirodztwa z własną stryjeczną rodzoną siostrą Maryną Smoczkówną (zeznania obojga o wspólnym pożyciu przez dwa lata i poronieniu podczas choroby); obdukcja ran (poniedziałek po Świętej Trójcy 1732) poddanego J.W.P. Rożysza [?] pociętego szablą w skroń i rękę.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Festum SSS Trinitatis 1732 Ano. 307v\n"
            "Będąc uczynek z tey Akcyi Jana Muszki ze wsi Suchyni który z swoią stryieczną rodzoną siostrą grzech popełnił która... która z woli y rozkazu Pańskiego będąc pytany na Dobrowolney Konfessacie te słowa powiedział żem był podpiły y na ziemi położywszy Ona wnocy przyszedłszy do mnie sama mnie napastowała do tegoż uczynku co teyże nocy sprawę z nią miałem razy trzy. I powtóre był pytanym na osobliwym mieyscu toż samo powiedział żem więcey uczynku z nią niemiał tylko cielesne dotykania iak Ona mówi tak y Ja. Powtórnie będąc przywołana Maryna Smoczkówna która powiedziała żem to czyniła z nim przez lat dwie kilka razy tego było nie... y pamiętać powtórnie będąc na Mieyscu które... która powiedziała żem zachorowała... będąc przy opławie... śpiecy pracy przez opławy to mi się rozeszło zabere y... zrozumiałam że mi nie będzie nic toż samo robił ze Muszką.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria prima post Festum SSS Trinitatis 1732 Ano.\n"
            "Obductio poddanego J. W. P. Rożysza który takowe pokazał rany na skroni prawey... dwa ieden przecięty drugi... palec... uderzony ręką... szablą przecięty... do kości któremu pobiciu daie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 630,
        "plik": "35_40_0_1_26_630_2063670.jpg",
        "pagina": "fol. 308r (308)",
        "rok": 1732,
        "kategoria": "Inkwizycja / Manifestacja",
        "osoby_i_podmioty": "Stanisław Rolak [Rolak?]; Stanisław Kaniak [Kaniak?]; Jan Chordejowski [Chordejowski]; Maryasz Struga [Struga]",
        "opis_pozycji": "Inkwizycja (poniedziałek po Świętej Trójcy 1732) w sprawie bójki z szablą na gospodzie — zeznania Stanisława Rolaka i Stanisława Kaniaka o piciu gorzałki i cięciu szablą przez plecy przez Taraszka; powtórna manifestacja (środa przed Bożym Ciałem 1732) Jana Chordejowskiego przeciw Maryaszowi Strudze o niestawienie się na termin dekretu.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da post Festum SSS Trinitatis 1732 Ano. 308\n"
            "Na instancyą J. W. P. wysłuchana iest Inkwizycya:\n"
            "1mus Testis Stanisław Rolak Sub Juramento recognovit iż ia będąc na gospodzie y sam... z niemi na mostku żem siedział... stołu usiadłszy y przed domem... że... z tą gorzałką wylał na mnie y po... nic tam... tylko... podniósłszy uderzył szablą przez plecy y po... Taraszkowic usiadł z ławą y... y tam się z sobą ścigali y do ziemi...\n"
            "Sub Eodem Actu.\n"
            "2dus Testis Stanisław Kaniak to zeznał że... Taraszkowic... uderzył pod... y do niego... w tem... poszedłem więcey co tam robili...\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum Corporis Christi 1732 Ano.\n"
            "Przed tenże Urząd Oboyny przysięgły Kraśnicki personaliter stanąwszy Sław. Jan Chordeiowski powtórną uczynił Manifestacyą przeciw U: Maryaszowi Strudze... przypozwanym iak do Dekretu... przeszłey Manifestacyi stangł a pozwany nie... iego iest Contumax in Cujus Contumationem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 631,
        "plik": "35_40_0_1_26_631_2064166.jpg",
        "pagina": "fol. 308v (308v)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Maryasz Taraszek [Taraszek?]; Wojciech Jardzyk [Jardzyk]; Celej [Celej]",
        "opis_pozycji": "Dokończenie poprzedniego dekretu zaocznego (wina 3 grzywien i 2 dni więzienia); dekret między pocztowym Jmci Pana Rotmistrza a Maryaszem Taraszkiem [?] o poderznięcie palca dobyta szablą podczas pijatyki gorzałki (nakaz zapłaty 4 zł za cierpliwość oraz cyrulikowi, 2 dni więzienia razem z Wojciechem Jardzykiem i Celejem, i uroczysta deprekacja w gospodzie Pana Rotmistrza); nagłówek z piątku w oktawie Bożego Ciała 1732 r.",
        "kwoty_podatki": "3 grzywny; 4 zł",
        "transkrypcja": (
            "308v\n"
            "...poena Trium Marcarum per medium... y więzienia dwa dni siedzieć.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Pocztowym Imci Pana Rotmistrza Aktorem a Pozwanym Maryaszem Taraszkiem ato ratione poderznięcia palca szablą którą dobył był pocztowy tę szablę y zbieraiąc pozwany poderznięty palec Aktorowi co Aktor przesłuchawszy z Inkwizycyi że się tylko z małej rzeczy stało co gorzałki pół... nieostrożnie wylał w gębę pozwany... gorzałkę chciał odkupić a z tegoż Aktorowi palcami y palec poderznięto co Pozwanemu dopomogło bicie y mocowani byli do bicia Sąd... między stronami nakazuie aby Maryasz dał zł: 4 za cierpliwość Aktorowi... to widząc ten chałas a niebronił... do pobicia ma dać Cyrulikowi złat... dał sym łupniom y chałasom ma... Celej y z Woyciechem Jardzykiem... Sądowi y więzienia aby siedzieli... siedzieć póko nie uspokoi tak Aktora tak... iść ma... Sąd po wyjściu zaś z więzienia aby godnemi ludźmi solenną deprekacyą w Gospodzie Imci Panu Rotmistrzowi uczynili.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta infra Octavam Corporis Christi Proxima 1732 Ano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 632,
        "plik": "35_40_0_1_26_632_2064237.jpg",
        "pagina": "fol. 309r (309)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Marcin Zdyb [Zdyb]; Józef Zdyb [Zdyb]; Marcin Pussak [Pussak?]",
        "opis_pozycji": "Dekret (w oktawę Bożego Ciała 1732, prawy dolny róg karty oderwany) w sprawie braci rodzonych Marcina i Józefa Zdybów przeciw Marcinowi Pussakowi [?] o 9 miarek soli (nakaz zapłaty 9 groszy z miarki ze składki albo pospolitych pieniędzy); początek drugiego dekretu przeciw Grzegorzowi... (10 zł 9 gr, 3 zł 14 gr za drogę do Torunia [lub Janowa?]).",
        "kwoty_podatki": "9 gr; 10 zł 9 gr; 3 zł 14 gr",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi In Octava Festum S. Corporis Christi 1732 Ano. 309\n"
            "W sprawie y Akcyi między Ucciwym Marcinem y Józefem Zdybami Bracią Rodzonemi Aktorami a Pozwanym Ucciwym Marcinem Pussakiem ato ratione soli dwóch miarek które czyli wzięte czyli niewzięte pozwany na Aktorów składa których miarek pozwani nieprzyznają... Miarki Nro 9 między któremi sobie miał... Sąd Ninieyszy Sprawy między stronami wyrozumiawszy aby Aktorom oddał za ich... in hanc Juramenti Rotham... nie wzięli tylko miarek Nro 9... naszemu Juramentowi nie zapłacił z składki albo pospolitych pieniędzy... groszy pieniędzy aby oddał... Aktorom pooddawał.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między... a Pozwanym U. Grzegorzem... do siebie naręczonych... złotych Nro 10 gr 9... Nro 3 gr 14 za drogę do Janowa [lub Torunia?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 633,
        "plik": "35_40_0_1_26_633_2063663.jpg",
        "pagina": "fol. 309v (309v)",
        "rok": 1732,
        "kategoria": "Dekret / Manifestacja",
        "osoby_i_podmioty": "Marcinowa Kępina [Kępa]",
        "opis_pozycji": "Karta mocno uszkodzona (duży ubytek lewego i dolnego fragmentu): dokończenie dekretu i manifestacji z poprzedniej strony; dekret (środa po święcie... 1732) w sprawie wdowy Kępiny o zaginione lub pobite bydło/świnie oraz kwotę 9 zł 22 gr (częściowo nieczytelne z powodu ubytku papieru).",
        "kwoty_podatki": "9 zł 22 gr",
        "transkrypcja": (
            "309v\n"
            "...[ubytek lewej części karty] Manifestacyi...\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum Sancti... Proxima 1732 Ano.\n"
            "W sprawie y Akcyi między Ucciwą... wdową Kępiną ato ratione... w... na rozprawie... świadectwo stawiła... [ubytek papieru] ...złotych 9 gr 22..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 634,
        "plik": "35_40_0_1_26_634_2064275.jpg",
        "pagina": "fol. 310r (310) [przeskok 1732 → 1733 r.]",
        "rok": 1733,
        "kategoria": "Dekret / Dylacja / Inkwizycja",
        "osoby_i_podmioty": "Stanisław Mendalka [Mendal]; Walenty Tokarczyk [Tokarczyk]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Marcinowa Kępina [Kępa]",
        "opis_pozycji": "Dokończenie dekretu z 1732 r. o pasaniu bydła; dylacja Stanisława Mendalki przeciw Walentemu Tokarczykowi (aby stawili ojca); poniżej przeskok chronologiczny do listopada 1733 r. («Feria 2da ante Festum S. Martini Episcopi 1733 Ano»): inkwizycja w sprawie Augustyna Piotrowczyka przeciw Stanisławowi Reliankowi o zdechłą świnię — zeznania 1. świadka Marcina Kępy (Piotrowczyk bez kija w ręku) i 2. świadka Marcinowej Kępiny (słyszała wołanie «lu lu»).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "310\n"
            "Sąd tedy zważywszy między stronami nakazuie aby pozwana poszła na więzienie w którym siedzieć ma... y aby dała... Sądowi a inquantum odda Aktorowi za pozwanego... powinna pozwana upominać Aktorowi od pasania bydła.\n"
            "Sub Eodem Actu.\n"
            "Dana iest dyllacya do poniedziałku blisko przyszłego aby stawali bez pozwów na poniedziałek blisko przyszły z świadkami y pod temi terminami aby stawali bez pozwów.\n"
            "Sub Eodem Actu.\n"
            "Daie się dyllacyi do poniedziałku blisko przyszłego Obiema Stronom to iest między Stanisławem Mendalką Aktorem a Pozwanym Walentym Tokarczykiem aby stawili Oyca y Matkę do Sądu bez których sprawa być niemoże y żaden rozsądek y pod temi terminami aby bez pozwów Obie Strony stawały.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 2da ante Festum Sancti Martini Episcopi 1733 Ano.\n"
            "1mus Testis U. Marcin Kępa tacto pectore hæc Formalia recognovit że on wyszedłszy za wrota w swey chałupie prawda że... za nim biegł ale tegom niesłyszał aby świnia miała... ale o świnie prawda rzekł rzekł wołały ale Augustyn Piotrowczyk kawałka kija niemiał na ten czas kiedy wyszedł za wrota.\n"
            "2dus Marcinowa Kępina zeznała żem słyszała głosy lu lu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 635,
        "plik": "35_40_0_1_26_635_2063571.jpg",
        "pagina": "fol. 310v (310v)",
        "rok": 1733,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Marcinowa Kępina [Kępa]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]",
        "opis_pozycji": "Dokończenie zeznania Marcinowej Kępiny; szczegółowy dekret (1733 r.) Augustyna Piotrowczyka przeciw Stanisławowi Reliankowi o zdechłą świnię dwukrotnie zawleczoną bez wiedzy urzędu na podwórze aktora (świnia przepada, 1 grzywna sądowi, zwrot kosztów i przeprosiny sąsiadami godnymi w domu Piotrowczyka albo tydzień więzienia).",
        "kwoty_podatki": "1 grzywna",
        "transkrypcja": (
            "310v\n"
            "...tegom niewidziała żeby zabił... po... y... posłyszała po dworze Reliankowem.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Augustynem Piotrowczykiem a Pozwanym Stanisławem Reliankiem ato ratione świni zdechłey którą świnię zawleczono na podwórze Aktora niewiedząc czyią ręką która świnia była zawleczona po dwa razy Aktor zaś... bo są świadectwa tudzież Wizye Urzędu po dwa razy naprzód raz będąca świnia zawleczona którey świni oglądano na obiedwie boki uszy brzych y nogi żadnego skaliczenia niewidzieli gdyż go nigdy to z Inkwizycyi zaś niepokazało się aby miał Aktor dawać albo zabijać gdyż kawałka kija w ręku niemiał na ten czas kiedy ta świnia zdechłą została, lubo z Inkwizycyi na partye Stanisława Relianka pokazało się że iako miano dawać y wołano lu lu ale nie było tylko dwoie prosiąt złożonych które na podwórze poszły Stanisława Relianka a tego niewidziano aby świnię miano bić albo też Wizye miały widzieć na tey świni skaliczenia. Sąd tedy uważywszy w tym konfuzyą Aktorowi że Jemu świnia po dwa razy na podwórze będąc zawleczona iako Gospodarz ubogi obawiaiąc się z niey racyi mogła zachorować gdy się zachorowała była świnia u Aktora którą pozwany wziął do siebie tedyż Sąd nakazuie aby tę świnię oddał gdyż o to nikt nieprosił aby ią wikoował y do siebie brał... a o szkodę świni nakazuie się pozwanemu aby się Aktorowi nieupominał zaś za to że się ważył pozwany bez komissu Urzędnego nieopowiedaiąc się po dwa razy świnię ważył się zawłóczyć za to świnia swoica przepada y Sądowi aby Grzywnę iedną dał tudzież prawne koszta Aktorowi wrócił y deprekacyą z sąsiadami godnemi aby w domu Jego pozwany uczynił a inquantum by tego nieuczynił powinien będzie za taką tydzień siedzieć y koszta... oddawać."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 636,
        "plik": "35_40_0_1_26_636_2063554.jpg",
        "pagina": "fol. 311r (311)",
        "rok": 1733,
        "kategoria": "Obdukcja / Dekret",
        "osoby_i_podmioty": "Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Stanisław Pyzik [Pyzik]; Marcinowa Kępina [Kępa]; Łukasz Wójcik [Wójcik]; Bartosz Mendalka [Mendal]; Walenty Tokarczyk [Tokarczyk]; Stanisław Mendalka [Mendal]",
        "opis_pozycji": "Obdukcja ran Augustyna Piotrowczyka (pobicie na plecach i łopatkach oraz skalana sukmana) przeciw Stanisławowi Reliankowi i Stanisławowi Pyzikowi; dekret (środa po św. Stanisławie Kostce 1733) o niewykonanie poprzedniego dekretu przez Stanisława Relianka (dylacja na świadków Marcinową Kępinę i Łukasza Wójcika); początek dekretu Bartosza Mendalki z żoną i Walentego Tokarczyka przeciw Stanisławowi Mendalce o 2 talary.",
        "kwoty_podatki": "1 grzywna; 2 talary",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali... Sancti Martini... 1733 Ano. 311\n"
            "Obductio Ucciwego Augustyna Piotrowczyka który takowe pokazał rany na plecach na samym pacierzu raz wzdłuż na trzy członki krwią zaszłe łopatki obiedwie spuchłe y krwią zaszłe y wszystkie plecy utyskuie... kto tylko z nich... nie wie który któremu pobiciu daie winę Stanisławowi Reliankowi y Stanisławowi Pyzikowi który obducenta przewracał a Relianek bił y sukmanę na nim skalali.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Festum San: Stanislai Kostkae 1733 Ano.\n"
            "A ponieważ będąc dyskretnie osądzonym Ucciwy Stanisław Relianek y nieoddał tego iako iest w dekrecie napisano sub Actu Feria 2da ante Festum Sancti Martini Episcopi 1733 A[nn]o tego niewykonawszy za to w damni Grzywnę Sądowi Aktorowi y deprekacyi uczynienia co zamiast deprekacyi uczynienia albo dania Grzywien Aktorowi... Ucciwy Stanisław Relianek z Stanisławem Pyzikiem żoną będąc Reliankowa y Marcinowa Kępina y Łukasz Wóycik o to pobicie daie się dyllacyi do dnia iutrzeyszego aby Ucciwy stawił tych którzy byli iako ma być Stanisław Relianek Sąd zaś o niewykonanie satisfakcyi według dekretu Ucciwemu Augustynowi Piotrowczykowi tym czasem aby toż samo wykonał a inquantum się pokaże z Inkwizycyi o pobicie Sąd zważyć chce y osądzić.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwemi Bartoszem Mendalką Małżonką Jego y Walentym Tokarczykiem Aktorami a Pozwanym U. Stanisławem Mendalką ato ratione talarów dwóch..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 637,
        "plik": "35_40_0_1_26_637_2064331.jpg",
        "pagina": "fol. 311v (311v)",
        "rok": 1733,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Bartosz Mendalka [Mendal]; Walenty Tokarczyk [Tokarczyk]; Stanisław Mendalka [Mendal]; Augustyn Piotrowczyk [Piotrowczyk]; Łukasz Wójcik [Wójcik]; Stanisław Relianek [Relianek]; Stanisław Pyzik [Pyzik]; Maryasz Latosiewicz [Latosiewicz]; Marcin Latosiewicz [Latosiewicz]; Janowa Małborska [Małborski]; Antoni Pilaszkiewicz [Pilaszkiewicz]",
        "opis_pozycji": "Dokończenie dekretu Bartosza Mendalki i Walentego Tokarczyka przeciw Stanisławowi Mendalce (12 zł z gruntu, dalsze rozliczenie szwagrów w poniedziałek); inkwizycja (piątek po św. Stanisławie Kostce 1733) z instancji Augustyna Piotrowczyka — zeznania Łukasza Wójcika (o krzykach i biciu Piotrowczyka przez Relianka i Pyzika w sadzie) oraz Maryasza Latosiewicza (o napaści Janowej Małborskiej i Antoniego Pilaszkiewicza na chałupę Marcina Latosiewicza przed weselem).",
        "kwoty_podatki": "12 zł",
        "transkrypcja": (
            "311v\n"
            "...albo w niedzielę... którey zaś... drogę pozwany sam żyto zagrodził tego Sąd uznał aby... 12... Walkowi Tokarczykowi... żeby Sąd uważał by... oddać ale uważając na Mendalki podupadek... na Gruncie nakazuie aby oddane były z gruntu stary zaś Mendalka z żoną swoią aby stawali da Bóg w poniedziałek blisko przyszły iako niewiedzą y strony rozporządzenia gruntem co się szwagrowie wadzą.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Feria 6ta post Festum Sancti Stanislai Kostkae 1733.\n"
            "Na Instancyą Ucciwego Augustyna Piotrowczyka wysłuchana iest Inkwizycya Ucciwy Łukasz Wuycik tacto pectore recognovit żem ia wraz szedł z Reliankiem y z Pyzikiem y dwie niewiasty idąc na drodze nastąpili leżącego w xiężym sadzie tom słyszał że Relianek y z Pyzikiem wołali w tym kupnie niemiedwa wołali... na Augustyna a iam z daleka szedł za niemi tegom niewidział aby bili tylkom głos słyszał gwałtu wołaiąc Piotrowczyk.\n"
            "Sub Eodem Actu.\n"
            "Ucciwy Maryasz Latosiewicz Sub Juramento pectorali zeznał będąc w swey Chałupie wieczorny gdy przyszedł Marcin Latosiewicz do... tegom wpuścił do Chałupy y swemi rękami zaparłszy się... przybiegłszy za nim U: Janowa Małborska we drzwi biła pięściami temi słowy wołała wynidź ty psie Maciorzu złodzieiu za coś mnie bił po tym zaś przyszedłszy Antoni Pilaszkiewicz te słowa rzekła do niego po co ty drzwi wybijasz Ona Antoniemu odpowiedziała że kołacz iako do Brata swego. Co ia do swey chałupy wpuściłem Antoniego Pilaszkiewicza a On... chałasów aby mu nierobiła prawda ręką odepchnął ją On ją odepchnął ale się niewywróciła y poszła na Wesele po małey chwili iako drużbami będąc poszli na Wesele iakom niebył przy pierwszym chałasie tak y przy konkluzyi bicia się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 638,
        "plik": "35_40_0_1_26_638_2064306.jpg",
        "pagina": "fol. 312r (312)",
        "rok": 1733,
        "kategoria": "Inkwizycja / Dylacja",
        "osoby_i_podmioty": "Wojciechowa Czostkowiczowa [Czostkowicz?]; Janowa Małborska [Małborski]; Jan Małborski [Małborski]; Marcin Latosiewicz [Latosiewicz]; Antoni Pilaszkiewicz [Pilaszkiewicz]; Stanisławowa Zdybiowa [Zdyb]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Stanisław Pyzik [Pyzik]",
        "opis_pozycji": "Zeznanie Wojciechowej Czostkowiczowej [?] (widziała rozczepioną Małborską na weselu); dylacja Jana Małborskiego i żony przeciw Marcinowi Latosiewiczowi i Antoniemu Pilaszkiewiczowi o pobicie na weselu; zeznania Stanisławowej Zdybiowej i drugiego świadka o pobiciu leżącego Augustyna Piotrowczyka w sadzie księżym przez Stanisława Relianka i Stanisława Pyzika; dylacja na przysięgę o zabitą świnię (Relianek z żoną i trzecia Marcinowa Kępina).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 312\n"
            "Ucciwa Woyciechowa Czostkowiczowa zeznała... w komorze było kiedy się ten Chałas uczynił z Sław. Franciszkiem... wyszedłszy z komory na Chałas widziałam rozczepioną Małborską ale niewiem kto ią rozczepił.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Janem Małborskim Aktorem y Małżonką Jego a Pozwanym Marcinem Latosiewiczem y Antonim Pilaszkiewiczem ato ratione pobicia Aktora y Małżonki Jego rozczepienia na Weselu Sąd niemaiąc świadectwa do fundamentalnego z kąd by się między stronami wszczęła więc Sąd nakazuie Ucciwemu Małborskiemu nakazuie aby świadków z swey strony stawił z kąd by się Chałas wszczął którym stronom na dowodzenie y odwodzenie się tego chałasu daie dyllacyi do poniedziałku blisko przyszłego które strony aby bez pozwów pod temi terminami stawały.\n"
            "Sub Eodem Actu.\n"
            "Ucciwa Stanisławowa Zdybiowa zeznała żem tylko głos słyszała Gwałtu wołaiący Augustyn na Piotrowczyka że Stanisławie Ratuy mnie oto mnie zabijaą Stanisław Relianek z Stanisławem Pyzikiem.\n"
            "Sub Eodem Actu.\n"
            "Idąc Stanisław Relianek z Stanisławem Pyzikiem dobrowolnie... przez się wyznał żem tylko raz ieden uderzył U: Augustyna Piotrowczyka leżącego w Sadzie Xiężym o Stanisławie Relianku czyli bił czyli nie tegom niewidział.\n"
            "Sub Eodem Actu.\n"
            "W tey sprawie daie Sąd dyllacyi Stronom dwiema to iest U: Augustynowi Piotrowczykowi aby miał zapłatę za świnię zabitą Stanisławowi Reliankowi. Stanisław zaś Relianek z Swą żoną maią przysiądz da Bóg doczekawszy poniedziałku blisko przyszłego iako pomieniony Augustyn Piotrowczyk lub z Jego Domu ktokolwiek tę świnię zabił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 639,
        "plik": "35_40_0_1_26_639_2063522.jpg",
        "pagina": "fol. 312v (312v)",
        "rok": 1733,
        "kategoria": "Dylacja / Inkwizycja",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Marcinowa Kępina [Kępa]; Jan Małborski [Małborski]; Tomasz Dziński [Dziński?]; Antoni Pilaszkiewicz [Pilaszkiewicz]; Marcin Latosiewicz [Latosiewicz]; Katarzyna Bogucianka [Bogucianka?]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Pyzik [Pyzik]; Paweł [Paweł]",
        "opis_pozycji": "Dokończenie dylacji Piotrowczyka z Reliankiem (przysięga żony Relianka i trzecia Marcinowa Kępina); inkwizycja (poniedziałek przed św. Katarzyną 1733) z instancji Jana Małborskiego — zeznanie Tomasza Dzińskiego [?] szewczyka o bójce u Malborskich z udziałem Antoniego syna Pana Wójta (Antoniego Pilaszkiewicza) i Marcina z kijem; skarga Augustyna Piotrowczyka przeciw Stanisławowi Reliankowi o zabicie świni, pobicie w sadzie księżym i oskarżenie o kradzież snopków przez parobka Pawła.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "312v\n"
            "...według Uwagi powinien będzie zapłacić... Ucciwy Stanisław Relianek Piotrowczykowi tę przysięgę z żoną swoią wraz wykonać gdyż na ten czas byli oboie y trzecia Marcinowa Kępina z swego sumienia niechce zawodzić o którey sumieniu iest subposito że dobrego sumienia że fałszywie niechce Jego zawodzić więc Obiedwie Strony maią reflektować a osobliwie do przysięgi przystępuiących aby sumienia niezawodzili y pod temi terminami bez pozwów aby stawali na termin naznaczony.\n"
            "Actum Crasnicy Coram Officio Advocatiali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Catharinae 1733 Ano.\n"
            "Na instancyą Ucciwego Jana Małborskiego wysłuchana iest Inkwizycya Tomasz Dziński Szewczyk tacto pectore recognovit iakom niebył z początku okazyi z kąd się wszczęła alem się za ścianą zachował kiedy się chałasowali tom słyszał że mówił Jan Małborski nieda... z siebie żartować a po prostu łepić iak się pochwycili troie Małborscy y Antoni Syn Pana Wuyta za czupryny Marcin wybiegszy z sieni uderzył Małborskiego raz y dziewczycy także... Katosią Bogucinką iam skoczył zanim wydarłem mu kiy y mówiłem za cims ty bijesz więcey niewidziałem po tym aby się bili albo chałasowali.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Augustynem Piotrowczykiem Aktorem a Pozwanym Ucciwym Stanisławem Reliankiem ato ratione zadania Aktorowi naprzód zabicia świni item pobicia Jego leżącego w sadzie Xiężym podpitego którego zdybawszy Relianek z Pyzikiem y ze dwiema Matronami tudzież zadania Aktorowi złodzieystwa snopków że iakoby miał kraść sąsiadom które zabicie świni y kradzenie snopków iako by się miał mówić Paweł parobek Aktorów będąc na Inkwizycyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 640,
        "plik": "35_40_0_1_26_640_2063739.jpg",
        "pagina": "fol. 313r (313)",
        "rok": 1733,
        "kategoria": "Dylacja / Inkwizycja / Dekret",
        "osoby_i_podmioty": "Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Katarzyna Bogucianka [Bogucianka?]; Jan Małborski [Małborski]; Marcin Latosiewicz [Latosiewicz]; Antoni Pilaszkiewicz [Pilaszkiewicz]; Tomasz Dziński [Dziński?]",
        "opis_pozycji": "Dokończenie sprawy Piotrowczyka z Reliankiem (dylacja na komplanację przez dwóch ludzi); zeznanie Katarzyny Bogucianki [?] o bójce u Malborskich z Marcinem Latosiewiczem i Antonim Pilaszkiewiczem (Tomek Szewczyk dogonił go z kijem); początek dekretu Jana Małborskiego i żony przeciw Marcinowi Latosiewiczowi i Antoniemu Pilaszkiewiczowi (wybijanie drzwi przez Małborską).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "313\n"
            "...czym y nieraz ale po trzy kroć razy... któremu Sąd nakazuie aby dziś dnia przysiągł... a swego Gospodarza aby miał kraść snopki... także y o świnię iako Jey niebił tylko co poswar... ale na ten czas było świni więcey Sąd daie dyllacyi Obiem Stronom do środy blisko przyszłey aby pozwany to iest Relianek zagodził Piotrowczyka we wszystkiem w Jego pretensyach z ludźmi będącemi na Komplanacyi przeprosił których sobie maią wziąć z obu stron... a gdy zaś niestanie skutek na Komplanacyi na czwartek bez pozwów aby stawali y z komplanatorami do Sądu między któremi finalny dekret Sąd deklaruie uczynić.\n"
            "Sub Eodem Actu.\n"
            "Katarzyna Bogucianka Sub bona Conscientia wyznała że w izbie się naprzód powadzili Małborska z Marcinem Latosiewiczem będąc dużo podpitą ale niewiem z kąd im się ten Chałas wszczął Małborski chcąc Oycem moim świadczyć ale był dużo podpitym y rzekłam do Oyca że się w to niewsadzaycie ta sprawa wytoczyła się na dwór za czupryny się wodzić z Antonim Pilaszkiewiczem Marcin Latosiewicz wybiegszy z sieni z kijem uderzył raz Małborskiego przez plecy y mnie się dostało w tym razie w rękę aż mi guz wyskoczył Tomek Szewczyk dogonił Jego y kiy mu wydarł.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między U: Janem Małborskim y Małżonką Jego Aktorami a Pozwanemi Marcinem Latosiewiczem naprzód Antoni Pilaszkiewicz lubo się spolnie bili z sobą y za czupryny wodzić ale iako się z Inkwizycyi pokazało że Małborski kazał swey Małżonce dać w gębę co się ta sprawa wytoczyła na Dwór wespół z Antonim Pilaszkiewiczem co się zaś tycze nachodzenia chałupy y prawie z szukaniem napaści iako się pokazało z Inkwizycyi że schodziła Małborska drzwi wybijaiąc y wołaiąc po..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 641,
        "plik": "35_40_0_1_26_641_2064097.jpg",
        "pagina": "fol. 313v (313v)",
        "rok": 1733,
        "kategoria": "Dekret / Zapis",
        "osoby_i_podmioty": "Jan Małborski [Małborski]; Marcin Latosiewicz [Latosiewicz]; Antoni Pilaszkiewicz [Pilaszkiewicz]; Andrzej Sadowski [Sadowski]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Bartosz Rzadkowski [Rzadkowski]; Mikołaj Okuń [Okuń]",
        "opis_pozycji": "Dokończenie dekretu Jana Małborskiego z Marcinem Latosiewiczem i Antonim Pilaszkiewiczem (Latosiewicz za uderzenie kijem ma dać 2 zł, przeprosić i dać 1 grzywnę sądowi, a Małborski ma przeprosić Antoniego Pilaszkiewicza); zapis (piątek po św. Katarzynie 1733) z posiedzenia wójtowsko-ławniczego przez pisarza Andrzeja Sadowskiego i Bartosza Rzadkowskiego (oraz Mikołaja Okunia) o sprawie Piotrowczyka z Reliankiem.",
        "kwoty_podatki": "2 zł; 1 grzywna",
        "transkrypcja": (
            "313v\n"
            "...ty złodzieiu Marian pijany będąc... uwagi powinien być... na ten czas lepszey Uwagi będąc żonatym Oświadczywszy się a osobliwie na Weselu chałasów nieczynić z swą Małżonką Jednakże Sąd przychyliwszy się do sprawiedliwości aby panowie... na każdym mieyscu starszego a nie młodszego czyli są starsi czyli nie a do tego że się ważył Marcin Latosiewicz z sieni wybiec y uderzyć kijem Małborskiego a bron Boże w zły raz aby był uderzył za to ma dać Aktorowi złotych dwa y deprekacyą aby Jemu uczynił w domu Sądowi Grzywnę iedną a inquantum by zaś Grzywien tych nieoddał dobrowolnie siedzieć będzie więzienia dni ieden z Antonim zaś Pilaszkiewiczem aby się strona przeciwna przeprosiła gdyż się z Inkwizycyi pokazało że wołał Małborski day mu w pysk Antoniemu Pilaszkiewiczowi y spolnie się broniąc za czupryny wodzić.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 6ta post Festum Sanctae Catharinae V. et M. 1733.\n"
            "Będąc deputowanym Andrzej Sadowski Pisarz Mieyski... na przeczytanie Inkwizycyi między Ucciwemi Augustynem Piotrowczykiem y Stanisławem Reliankiem ratione świni y trzeci raz będąc przy wyżey deputowanych U: Bartosz Rzadkowski tymże Osobom Wyżey Wyrażonym zadał fałsz iakby niesłusznie oglądali y Sąd niesłusznie osądził co nietylko raz ale y po drugi mówił U: Stanisław Relianek w domu Augustyna Piotrowczyka. To zeznał Sław: Mikołaj Okuń że to mówiono na tey Komplanacyi y zadał Stan: Relianek iako iest wyżey wyrażono."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 642,
        "plik": "35_40_0_1_26_642_2064092.jpg",
        "pagina": "fol. 314r (314)",
        "rok": 1733,
        "kategoria": "Protestacja / Dekret",
        "osoby_i_podmioty": "Łukasz Wójcik [Wójcik]; Mikołaj Biegajczyk [Biegajczyk]; Paweł Biegajczyk [Biegajczyk]; Mikołaj Okuń [Okuń]; Adam Posoniacki [Posoniacki]; Michał Grymuza [Grymuza]",
        "opis_pozycji": "Solenna protestacja Łukasza Wójcika przeciw braciom rodzonym Mikołajowi i Pawłowi Biegajczykom (wyrwanie włosów z głowy, rozdrapanie prawej jagody i podbicie koło uszu); dekret w sprawie cechmistrza Mikołaja Okunia i podcechmistrza kunsztu szewskiego przeciw Adamowi Posoniackiemu o 10 zł pożyczonych Michałowi Grymuzie na piwnicę i słomę bez profitu dla cechu przez 4 lata (nakaz oddania 10 zł cechowi).",
        "kwoty_podatki": "10 zł",
        "transkrypcja": (
            "Sub Eodem Actu 314\n"
            "Przed tenże Urząd Osobiście Stanąwszy Ucciwy Łukasz Wóycik solennie się protestował przeciw Ucciwym Mikołajowi y Pawłowi Biegajczykom Braci rodzonym którzy nie postępuiąc sobie według przykazania Bożego aby bliźniego szanować. Ale zamiast szanowania takowe pomienionemu protestantowi zadali razy naprzód włosy z głowy wydarli, Jagodę prawą od ucha począwszy aż do Nosa y wespół z Okiem y Brewiami sinio krwawo podbili po Obudwuch Uszach y za Uszami zdrapane razy kilka paznokciami y lewego Ucha koniec sini y krwią zaszły Na co protestant ma świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Sławetny Mikołaj Okuń Cechmistrz y z Podcechmistrzem kunsztu Szewskiego żalili się że Ucciwy Adam Posoniacki pożyczył Sław. Michałowi Grymuzie złotych Nro 10 na piwnicę y na słomę od których pieniędzy Michał Grymuza żadnego profitu nieuczynił Cechowi przez lat Nro 4 Sąd tedy nakazał pozwanemu Adamowi Posoniackiemu aby dał do Cechu należytych sztuki y kolacyi zł: Nro 10 a co zaś pożyczanym sposobem dał Michałowi Grymuzie ma się upominać u niegoż lub na Gruncie lub na Jego fortunie aby patrzył y upominał się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 643,
        "plik": "35_40_0_1_26_643_2063812.jpg",
        "pagina": "fol. 314v (314v)",
        "rok": 1733,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Franciszek Potokowicz [Potokowicz]; Błażejowski [Błażejowski]; Łukasz Wójcik [Wójcik]; Paweł Biegajczyk [Biegajczyk]; Mikołaj Biegajczyk [Biegajczyk]; Stanisław Bryczek [Bryczek]",
        "opis_pozycji": "Zeznanie (środa po Niepokalanym Poczęciu NMP 1733) Franciszka Potokowicza byłego ławnika (siedział z panem Błażejowskim, słyszał sprzeczkę Łukasza Wójcika z Pawłem i Mikołajem Biegajczykami o wieprza oraz o Stanisławie Bryczku); dekret Łukasza Wójcika przeciw Mikołajowi i Pawłowi Biegajczykom o złamaną nogę wieprza i bójkę w gospodzie (1 grzywna dla aktora za publikowanie, a Biegajczykowie po grzywnie i więzienie do wieczora za pobicie).",
        "kwoty_podatki": "3 grzywny",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Festum Immaculatae Conceptionis Beatissimae Virginis Mariae 1733. 314v\n"
            "1mus Testis Sław: Franciszek Potokowicz quondam Ławnik to zeznał Sub Juramento pectorali że niewie z kąd Okazya się wszczęła ale tom widział siedząc z Panem Błażejowskim y słyszałem że się przemawiali między sobą Łukasz Wuycik z Pawłem Biegajczykiem o wieprza co zadał Łukaszowi Wuycikowi że o... my świnie za tym słowem zerwali się z sobą y na ziemię się wywrócili do tego bicia przybiegszy Mikołaj Biegayczyk z niemi między sobą bili się. Item widziałem że w tey Okazyi kopnął Stanisław Bryczek nogą Łukasza Wuycika.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Łukaszem Wuycikiem Aktorem a Pozwanemi Ucciwemi Mikołajem y Pawłem Biegajczykami ato ratione wieprza okaliczonego iako Aktor wymawiał Pawłowi Biegajczykowi że Jego dziewczyna nagnała na płot y iako miał ten wieprzek nogę złamać którego wieprza żadney Urzędney nie było noty aby miano okaliczyć Aktorowego wieprza Ale zaś na Gospodzie Aktor z Pozwanemi powadził się o tegoż wieprza z którego... iest teraz cały... Sąd zważywszy między stronami kontrowersye z Inkwizycyi przesłuchawszy naprzód Aktor ma dać grzywnę Sądowi za to że o wieprza publikował na Gospodzie pozwanego Pawła Biegajczyka a Sądowi zaś się wyżey namieniło o tym okaliczeniu niedał znać. Do tego pobicia Sąd Aktora winnym czyni że się nie Urzędnie upominał ale po piiacku na Gospodzie. Ale zaś niebędąc cierpliwemi pozwani widząc podpitego Aktora razy pozadawali iako Obductant prezentował za które razy maią dać po Grzywnie Aktorowi y więzienia aby do wieczora siedzieli po wyjściu z więzienia maią oddać Aktorowi Grzywny y Deprekacyą z obu stron aby sobie przy Urzędzie uczynili Vadia się niezapisuie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 644,
        "plik": "35_40_0_1_26_644_2063998.jpg",
        "pagina": "fol. 315r (315)",
        "rok": 1733,
        "kategoria": "Inkwizycja / Dylacja / Dekret",
        "osoby_i_podmioty": "Adam Posoniacki [Posoniacki]; Jadwiga Strażniczonka [Strażniczonka?]; Pawłowa Beszowska [Beszowska?]; Antoniowa Nowacka [Nowacki]; Kazimierzowa Solicka [Solicki]; Maryasz Kępa [Kępa]; Mikołaj Przepada [Przepada]; Grzegorz Rzepka [Rzepka]",
        "opis_pozycji": "Inkwizycja z instancji Adama Posoniackiego o kradzież chust — zeznania Jadwigi Strażniczonki [?] przed Pawłową Beszowską [?], Antoniową Nowacką i Kazimierzową Solicką o niewinnym posądzeniu Maryasza Kępy i przerabianiu czepców i chust; dylacja Adama Posoniackiego i ojca żony Mikołaja przeciw Grzegorzowi Rzepce; początek dekretu (środa po Niepokalanym Poczęciu NMP 1733) pracowitego Mikołaja Przepada z żoną i zięciem Adamem Posoniackim przeciw Grzegorzowi Rzepce i żonie o skradzione chusty.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 315\n"
            "Na Instancyą Ucciwego Adama Posoniackiego wysłuchana iest Inkwizycya że przyszedłszy na rynek Jadwiga Strażniczonka zeznała przed Pawłową Beszowską y Antoniową Nowacką co słyszała y wdową Solicką które słowa powiedziała przed temiż trzema wymaznemi że nic niewinnie Kępę Maryasza posądzali a gdzie indziey się nayduie że czepce y Chusty przeszywali a osobliwie pytała się Pawłowa Beszowska że miła Jadwiś powiedz mi kto to przeszywał teraz niepowiem chyba potem aż się muszę dopytywać albo doglądać o więcey.\n"
            "Sub Eodem Actu.\n"
            "2da Testis Jadwiga Strażniczonka powiedziała że idąc po podcieniu po drodze... gadały między sobą że niewinnie posądził o Chusty Posoniackiego Maryasza Kępę ale gdzie indziey te Chusty przerabiają te słowa w oczy sobie wymawiały Pawłowa Beszowska, Antoniowa Nowacka y Kazimierzowa Solicka wdowa na te słowa tacto pectore zeznały iako mówiła Jadwiga Strażniczonka.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi Stronom dwiema daie się dyllacyi to iest między Ucciwym Adamem Posoniackim Mikołajem Oycem żony Jego y Grzegorzem Rzepką daie się dyllacyi do Czwartku iutrzeyszego aby strony Obiedwie pod temi terminami stawały bez pozwów z rana.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Festum Immaculatae Conceptionis Beatissimae Virginis Mariae 1733 Ano.\n"
            "W sprawie y Akcyi między Pracowitym Mikołajem Przepadem y Małżonką Jego wespół z Zięciem swym U: Adamem Posoniackim y Małżonką Jego Aktorami a Pozwanym Grzegorzem Rzepką y Małżonką..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 645,
        "plik": "35_40_0_1_26_645_2063845.jpg",
        "pagina": "fol. 315v (315v)",
        "rok": 1733,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Mikołaj Przepada [Przepada]; Adam Posoniacki [Posoniacki]; Grzegorz Rzepka [Rzepka]; Jadwiga Strażniczonka [Strażniczonka?]; Maryasz Kępa [Kępa]; Ozyjowa [Ozyjowa]; Maryna [Maryna]; Jędrzejowa Jankowiczowa [Jankowicz]; Lenartowa [Lenartowa?]",
        "opis_pozycji": "Dokończenie dekretu Mikołaja Przepada i Adama Posoniackiego z Grzegorzem Rzepką (Grzegorz Rzepka i żona mają przysiąc w piątek, lecz pozwana apelowała do Sądu Radzieckiego); protestacja (poniedziałek po św. Łucji 1733) Żydówki Ozyjowej z dziewką katoliczką Maryną przeciw Jędrzejowej Jankowiczowej o rzucanie kamieniami (przy odprowadzaniu pijanej starej Lenartowej!).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "315v\n"
            "...iego ato ratione Chust pokradzieniu że iakoby mieli pozwani kradzionym sposobem wziąć Adamowi Posoniackiemu co dochodząc swey zguby doszły Jegoż takowe wieści od Matron trzech które na Inkwizycyi pytane iako zeznały Sub Juramento pectorali że słyszały od Jadwigi Strażniczonki iakoby miał niewinnie posądzić Maryasza Kępę Adam Posoniacki a ta zguba gdzie indziey się znayduie gdyż te chusty gdzie indziey przeszywają iako się z Inkwizycyi pokazało że mówiła Jadwiga Strażniczonka która słów zaparła się żem tylko o czepcach przerabianiu mówiła. A do tego... tych kobiet niewiem z kąd ani ich znam co mówiły na podcieniu Sąd Ninieyszy nakazuie aby naprzód Strażniczonka Jurament wykonała iako tych białychgłów niezna ani wie które mówiły Item maią przysiądz Grzegorz Rzepka z żoną swoją iż nie są uczynkami tych chustach Adama Posoniackiego którą przysięgę maią wykonać dnia iutrzeyszego to iest w Piątek aby z rana do przysięgi stawali strony przysięgi maią słuchać lub Mikołaj Przepada lub Adam Posoniacki syn. Dekretem strona pozwana niekontentowała się ale sobie appellowała do Sądu Radzieckiego.\n"
            "Actum Crasnicy Coram Officio Advocatiali Jurato Crasnicensi Feria 2da post Festum Sanctae Luciae 1733 Ano.\n"
            "Przed tenże Urząd personaliter stanąwszy Starozakonna Ozyjowa z dziewką swoią katoliczką Maryną solennie się protestowały przeciw Ucciwey Jędrzejowey Jankowiczowey która zapomniawszy Boiaźni Bożey y miłości bliźniego po dwa razy kamieniem cisnąwszy na tęż Marynę raz cisnąwszy gdyby za drzwi nieumknęła toby była kamieniem uderzyła powtóre odprowadzając podpitą starą Lenartową niewiedząc o niczem protestantka idąc nazad odprowadziwszy sukę łotra niech ożeniona będąc... rzuciła na nich y mówiła protestantce do suki chocam suka chocam sukew na wypadłszy z kamieniami napadłszy w błoto uderzywszy y drewnem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 646,
        "plik": "35_40_0_1_26_646_2063905.jpg",
        "pagina": "fol. 316r (316)",
        "rok": 1733,
        "kategoria": "Protestacja / Inkwizycja / Reprotestacja",
        "osoby_i_podmioty": "Szymon Frankiewicz [Frankiewicz]; Jan Fissier [Fissier?]; Rochla [Rochla]; Wilczyński [Wilczyński]; Pilaszkiewicz [Pilaszkiewicz]; Paweł Wilkoś [Wilkoś]; Mikołaj Grymek [Grymek]",
        "opis_pozycji": "Dokończenie protestacji Ozyjowej; protestacja (środa po św. Łucji 1733) burmistrza Szymona Frankiewicza przeciw Janowi Fissierowi kotlarzowi, który w gospodzie u Rochli przy kwarcie piwa krytykował załogę zaciągniętą przez Wilczyńskiego i Pilaszkiewicza oraz mówił o wojnie sukcesyjnej («Idzie teraz królowiec Fryderych w trzydziestu tysięcy na koronacyą do Krakowa a Panowie Polscy pobrali pieniądze od niego, ani teraz za Fryderyka ani za Leszczyńskiego...»), za co Frankiewicz uderzył go w policzek; zeznanie świadka Pawła Wilkosia mieszczanina biłgorajskiego; początek reprotestacji Jana Fissiera kotlarza przeciw Frankiewiczowi i Mikołajowi Grymkowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "316\n"
            "...głowę obiła czyli szyię.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Festum S. Luciae Virginis et Martiris 1733 Ano.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław: Szymon Frankiewicz solennie się protestował przeciw Ucciwemu Janowi Fissierowi Kotlarzowi który protestant idąc z środy wstąpił do Rochli kazał sobie dać piwa kwartę przyszedłszy Jan Kotlarz podpiłym zaczął mowę naprzód o załodze że wy w Kraśniku niepotrzebną taką załogę zaciągnęli Wilczyński z Pilaszkiewiczem a Burmistrze iedzą y piią za nic Idzie teraz królowiec Fryderych w trzydziestu tysięcy na Koronacyą do Krakowa a Panowie Polscy pobrali pieniądze od niego ani teraz za Fryderykiem ani za Leszczyńskim a pożywi ich za te dwie braci Polski za które słowa dał protestant w policzek Janowi kotlarzowi po uderzeniu w policzek szelmował protestanta y inne słowa nieucciwe wołał na które słowa uszczypliwe sprzeciwił się protestant dostało się Jemu więcey na co protestant ma świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Sław. Szymona Frankiewicza Burmistrza Kras: wysłuchana iest Inkwizycya Ucciwy Paweł Wilkoś Mieszczanin Biłgorayski tacto pectore recognovit że mówił Jan Kotlarz co wy za załogę macie iakbym także na załodze mógł bym być którego słowa o tę załogę niedokumentalnie pamiętam gdym nie bardzo uważał także w Oczy... Panu Frankiewiczowi y Fryderyku mówił żeście pieniądze pobrali od... co sprzeciwiwszy się tych... skoczył po laskę uderzył laską ale nieliczył siłę razy.\n"
            "Sub Eodem Actu.\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwy Jan Fissier Kotlarz reprotestował się przeciw Sław: Szymonowi Frankiewiczowi B: K: y Mikołajowi Grymkowi który pokazał takowe razy mów..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 647,
        "plik": "35_40_0_1_26_647_2063976.jpg",
        "pagina": "fol. 316v (316v)",
        "rok": 1733,
        "kategoria": "Reprotestacja / Dekret",
        "osoby_i_podmioty": "Jan Fissier [Fissier?]; Szymon Frankiewicz [Frankiewicz]; Mikołaj Grymek [Grymek]; Bartosz Zdyb [Zdyb]; Jędrzej Jankowicz [Jankowicz]; Ozyjowa [Ozyjowa]",
        "opis_pozycji": "Dokończenie reprotestacji Jana Fissiera kotlarza przeciw Frankiewiczowi i Grymkowi (rana głowy przecięta laską, ręka lewa, wyrwanie za czuprynę); dekret (piątek przed św. Tomaszem 1733) Bartosza Zdyba przeciw Jędrzejowi Jankowiczowi i żonie o prowadzenie ludzi do studni i na ławkę u wody (zrzucenie córki aktora do wody, wadium 6 grzywien i tydzień więzienia); dekret Żydówki Ozyjowej przeciw Jędrzejowi Jankowiczowi i żonie o dług 18 zł 10 gr (3 zł 24 gr zapłacone, 5 par trzewików za 4 zł 20 gr).",
        "kwoty_podatki": "1 grzywna; 6 grzywien; 18 zł 10 gr; 3 zł 24 gr; 4 zł 20 gr",
        "transkrypcja": (
            "316v\n"
            "...dwu ieden na Głowie przecięty laską... rana na ręce lewey blisko łokcia także na paznokieć... ręka załokciem odłoni aż do pięści sinia zapuchła y krwią zaszła mało... płatków białych tylko sinia reprotestant także zabił... Grymkowi że go kilka razy za czuprynę wziąwszy y o ziemię uderzał aż reprotestant Gwałtu wołał.\n"
            "Sub Actu Feria 6ta ante Festum Sancti Thomae 1733 Anno.\n"
            "W sprawie y Akcyi między Ucciwym Bartoszem Zdybem Aktorem a Pozwanym Ucciwym Jędrzeiem Jankowiczem y Małżonką Jego w tym Sąd znowionie pozwanego albo Małżonkę Jego że już nieraz niedwa do studni ludzi niewinnych przyprowadza y do ławki u wody biie choć nie iey iest iako się pokazało że na ławce piorącą Córkę Aktora naprzód chusty zrzuciła w wodę y Jej samej w gębę uderzyła co się Córka Aktora wymawiała y prosiła się pozwanej aby Jey Chust niezrucała Sąd ninieyszy nakazuie aby oddał Jędrzey Jankowicz koszta prawne Aktorowi, Sądowi Grzywnę iedną y deprekacyą aby pozwany z swą Małżonką uczynili Aktorom przy Urzędzie na potem gdyby miała się wdzierać do ławki a nie swey ma dać Grzywien Nro 6 y więzienia tydzień siedzieć kiedy chce prać niech sobie ławkę zbuduie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Starozakonną Ozyiową Aktorką a Pozwanym Ucc: Jędrzeiem Jankowiczem y Małżonką Jego ato ratione długu zł: Nro 18/10 na który dług dał pozwany Aktorce zł: 3/24 Item dała pozwana Aktorce trzewików par 5 złotym iednym... darowaną za parę iedną którą par zaś za kwotę zł: 4/20 tych Aktorów nieprzyznaie Sąd zważywszy między stronami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 648,
        "plik": "35_40_0_1_26_648_2063950.jpg",
        "pagina": "fol. 317r (317) [1733 i początek 1734 r.]",
        "rok": 1734,
        "kategoria": "Dekret / Obdukcja",
        "osoby_i_podmioty": "Ozyjowa [Ozyjowa]; Jędrzej Jankowicz [Jankowicz]; Kazimierz Adamski [Adamski]; Paweł [Paweł]; Marcin Latosiewicz [Latosiewicz]; Stanisław Kidacki [Kidacki]; Józef Chaimowicz [Józef Chaimowicz]; Rocha Jakubowiczowa [Rocha Jakubowiczowa]; Antoni Kępa [Kępa]; Wojciech Boguciński [Boguciński?]; Tomasz Dziewiński [Dziewiński?]",
        "opis_pozycji": "Dokończenie dekretu Ozyjowej z Jędrzejem Jankowiczem (dwie raty po 3 zł, przeprosiny dziewki i zwrot 20 gr); obdukcja (środa po Bożym Narodzeniu 1733) Kazimierza Adamskiego towarzysza kunsztu szewskiego i Stanisława Kidackiego przeciw Pawłowi towarzyszowi o pobicie u Jędrzeja Jankowicza i Marcina Latosiewicza; pierwszy wpis z 1734 r. (środa po I Niedzieli po Trzech Królach 1734): dekret Józefa Chaimowicza i Rochy Jakubowiczowej przeciw sześciu ludziom (Antoni Kępa, Marcin Latosiewicz, Wojciech parobek Boguciński, Tomasz Dziewiński, Paweł Szewczyk, Jędrzej Jankowicz i Kazimierz Adamski Szewczyk) o wybicie okien w mróz.",
        "kwoty_podatki": "3 zł; 20 gr",
        "transkrypcja": (
            "317\n"
            "...trowersye nakazuie aby Aktorce dał pozwany dwiema ratami po złotych trzy iedną na Trzy Króle drugą na Gromnice złotych trzy unikaiąc obrazy Bożey bez wszelkiey turbacyi y prawnych terminów powinni dać nieunikaiąc żadnego terminu co się zaś tycze o pobicie dziewki Aktorowey którą dziewkę aby przeprosiła y do... wróciła zł: Nro 20 a dziewka niech niebiie ludzkiey chudoby gdyż... się kosztuie chudoba.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Crasnicensi Feria 4ta post Festa Solennia Nativitatis Christi 1733 Ano.\n"
            "Obductio Kazimierza Adamskiego Towarzysza Kunsztu Szewskiego który Obducent takowe pokazał razy naprzód Oko lewe sinie y krwią zaszłe na okiem prawym y za uchem podrapanych razów kilka nayznacznieyszych dwa raz na członku ieden na paznogcie razów zaś małych zdrapanych było cztery y za włosy targano któremu pobiciu daie Pawłowi Towarzyszowi który pobił u Jędrzeia Jankowicza y Marcinowi Latosiewiczowi przy tey Akcyi dostało się Sław: Stanisławowi Kidackiemu w rękę prawą we dwóch mieyscach... krwi przeciętych na paznogcie temuż także pobiciu daie winę pomienionemu Pawłowi.\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Dominicam 1mam Epiphaniae 1734to Ano.\n"
            "W sprawie y Akcyi między Niewiernymi Józefem Chaimowiczem y Rochą Jakubowiczową Małżonkami Aktorami a Pozwanemi sześcią ludźmi to iest Antonim Kępą, Marcinem Latosiewiczem, Woyciechem Parobkiem Bogucińskim, Tomaszem Dziewińskim, Pawłem Szewczykiem, Jędrzeiem Jankowiczem, Kazimierzem Adamskim Szewczykiem tym Sąd Sąd..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 649,
        "plik": "35_40_0_1_26_649_2063887.jpg",
        "pagina": "fol. 317v (317v)",
        "rok": 1734,
        "kategoria": "Dekret / Protestacja / Manifestacja",
        "osoby_i_podmioty": "Józef Chaimowicz [Józef Chaimowicz]; Michał Grymuza [Grymuza]; Mikołaj Okuń [Okuń]; Szymon Marszałek [Marszałek]; Andrzej Zdyb [Zdyb]; Józef Latosiewicz [Latosiewicz]; Jan Morel [Morel]; Andrzej Sadowski [Sadowski]; Adam Posoniak [Posoniak]",
        "opis_pozycji": "Dokończenie dekretu Józefa Chaimowicza (po 6 zł na naprawę okien wybitych w mróz, 3 zł sądowi na grzywny, po 1 zł 15 gr od każdego na stronę); protestacja Michała Grymuzy przeciw cechmistrzowi szewskiemu Mikołajowi Okuniowi o zelżenie słowne; manifestacja Michała Grymuzy przeciw Mikołajowi Okuniowi o oddanie rachunków cechu szewskiego za 10 lat (percepty 94 zł 9 gr, expensy 94 zł 10 gr, sprzecznych 38 zł 8 gr; obecni: burmistrzowie Szymon Marszałek, Andrzej Zdybiowicz, ławnik Józef Latosiewicz, były cechmistrz Jan Morel, Andrzej Sadowski).",
        "kwoty_podatki": "6 zł; 3 zł; 1 zł 15 gr; 94 zł 9 gr; 94 zł 10 gr; 38 zł 8 gr; 1 zł 20 gr",
        "transkrypcja": (
            "317v\n"
            "...żywszy strony iako Aktorowie że przez tako wielki czas podczas mrozu bez okna siedzieli więc aby pozwani dali Aktorowi na okno naprawienie złotych sześć złotych trzy Sądowi na Grzywny każdy z swey strony aby dał po złotemu iednemu y gr 15... się zostawuie Kazimierzowi Adamskiemu o Jego pobicie póko niestawi świadectwa a tym czasem co iest naznaczono na niego aby oddał a tym czasem maią iść na więzienie póko się nie ręczą albo eo instanti nieoddadzą.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże personaliter stanąwszy Sław: Michał Grymuza solenną uczynił z wielkim żalem protestacyą przeciw Sławetnemu Mikołajowi Okuniowi Cechmistrzowi kunsztu Szewskiego który protestantowi zadał że po śmierci sławy wziął ty uczni... na co protestant ma świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Manifestował się Sławetny Michał Grymuza przeciw Sław. Mikołajowi Okuniowi iż manifestant dał z siebie rachunek przy deputowanych z Urzędu dwóch Bur: Szymonie Marszałku, Andrzeiu Zdybiowiczu, Józefie Latosiewiczu Ławniku, Sław: Janie Morelu Cechmistrzu Ławniku quondam y Andrzeiu Sadowskim tudzież Braci wszystkich Cechowych którzy przyznali bracia wespół z Sław. Mikołajem Okuniem expensy wydaney manifestanta zł: Nro 94 gr 9 percepty było przyznaney na tę expensę zł: Nro 94/10 sprzecznych zł: 38 gr 8 z pieniędzmi Adama Posoniaka od skór zabranych od szewców młodszych zł: 1/20. W tey sprawie daie się dyllacyi do Piątku blisko przyszłego aby Sław. Mikołaj Okuń przy Braci wszystkich Cechowych oddał rachunek za lat Nro 10 w tych dniach nim sprawa agitować się będzie do którey Sprawy aby Sław. Okuń stawał y z bracią aby Jemu przyznał co wydał przez te czasy y bez pozwów y dyllacyi aby stawał z rana na piątek po tymże."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 650,
        "plik": "35_40_0_1_26_650_2063851.jpg",
        "pagina": "fol. 318r (318)",
        "rok": 1734,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Michał Grymuza [Grymuza]; Mikołaj Okuń [Okuń]; Adam Posoniacki [Posoniacki]; Stanisław Kidacki [Kidacki]",
        "opis_pozycji": "Dekret (piątek po św. Agnieszce 1734) w sprawie Michała Grymuzy byłego cechmistrza szewskiego przeciw Mikołajowi Okuniowi dawnemu i obecnemu cechmistrzowi o rejestry rachunkowe cechu za 9,5–10 lat (uznanie percept i expens przewyższających pretensję o 28 zł 3 gr, 10 zł Adama Posoniaka, 3 zł 24 gr kosztów oraz 2 grzywny dla Grymuzy i dla Stanisława Kidackiego podcechmistrza).",
        "kwoty_podatki": "28 zł 3 gr; 10 zł; 3 zł 24 gr; 2 grzywny",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sanctae Agnetis 1734 Ano. 318\n"
            "W sprawie y Akcyi między Sławetnym Michałem Grymuzą quondam Cechmistrzem Szewskim Aktorem a Pozwanym Sławetnym Mikołajem Okuniem a dawnieyszym Cechmistrzem iako Aktor, Gdyż Aktor niebędąc przestrzeżony miał od Cechmistrza Starszego iako od Braci Cechowych pomieniony Aktor y Cechmistrz Regestra miał percept y expens które regestra iako mógł za półtrzecia lat wydał Jemu przyznanych przy Urzędnych Mężach z Urzędu deputowanych y braci Cechowych tegoż kunsztu podpisanemi iako przyznali perceptę Aktorowi y expensą ieszcze superatę nad pretensyą do Aktorów zostało się zł: Nro 28 gr 3 krom zł: Nro 10 Adama Posoniaka. Pozwany zaś Sław: Mikołaj Okuń Cechmistrz przeszły y teraźnieyszy według dekretu dyllationis do pokazania regestrów za lat Nro 9½ a żadnego dokumentu z rachunków niepokazał y Braci wszystkich Cechowych poruszył y do omieszkania y kosztów iako Aktora tak wszystkich Braci przyprowadził. Item tych regestrów wydania zadał Aktorowi Pozwany według Manifestacyi przy Świadectwie że żaden los po śmierci... rządt co się na niego niepokazało Sąd tedy nakazuie aby Pozwany swych dokumentów niepokazawszy Aktora y innych braci Cechowych do omieszkania przyprowadził których kosztów Urzędnie przyznanych zł: 3 gr 24 pokazał excepto omieszkania y innych potocznych wydatków za to ma dać pozwany Aktorowi Grzywien dwie tak Sław: Stanisławowi Kidackiemu Podcechmistrzowi tegoż kunsztu za pobicie..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert len(main_data) == 650, f"Oczekiwano 650 skanów, jest {len(main_data)}"

with open("main_data_j26_part26.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j26_part26.json: łącznie 650 skanów (dodano 25 nowych).")
