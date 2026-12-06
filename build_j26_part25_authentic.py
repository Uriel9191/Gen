#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 25 (skany #601-#625) — Generator głównej bazy J26:
tworzy main_data_j26_part25.json na bazie main_data_j26_part24.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part24.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 600, f"Oczekiwano 600 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 601,
        "plik": "35_40_0_1_26_601_2064246.jpg",
        "pagina": "fol. 294v (294v)",
        "rok": 1732,
        "kategoria": "Kwitacja / Zapis",
        "osoby_i_podmioty": "Tomasz Tyrawski [Tyrawski]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Mendel Abramowicz [Mendel Abramowicz]; Dawid Abramowicz [Dawid Abramowicz?]; Jankiel Abramowicz [Jankiel Abramowicz?]; Zelik [Zelik?]",
        "opis_pozycji": "Kwitacja (piątek po św. Macieju Apostołu 1732) z własnoręcznym podpisem Tomasza Tyrawskiego dla Ozyjasza Moszkowicza i jego żony z sumy 62 zł 15 gr według dekretu starszych synagogi kraśnickiej; akt zrzeczenia się przez Mendla Abramowicza (po św. Kazimierzu 1732) części majątku na rzecz braci Dawida i Jankla oraz szwagra Zelika.",
        "kwoty_podatki": "62 zł 15 gr",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sancti Mathiae Apostoli 1732 Ano. 294v\n"
            "Przed tymże Urzędem Osobiście Stanąwszy Tomasz Tyrawski y Ozyia Moskowicz ze swą Małżonką który to pomieniony Tyrawski zaszedłszy z pomienionemi Małżonkami w prawne Terminy których według Dekretu naznaczonego Starszych Synagogi Kraśnickiey że naznaczono w Dekrecie aby Tyrawskiemu wydali zł: Nro 62 gr 15. Co przy Urzędzie oddali według Dekretu y tychże pomienionych Małżonków kwitował iako żadney niema do nich iuż krzywdy czasy Wiecznemi ani Sukcessorowie Jego na co iako mu się stało zadość ręką moią własną podpisuję się:\n"
            "Tomasz Tyrawski\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasniciensi die 26 post Festum Sancti Casimiri 1732 Ano:\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Mendel Abramowicz który oddał pasyą Bratu swemu rodzonemu Dawidowi y Janklowi Bratu y Zelikowi Szwagrowi swoim zeznał y u wrażliwiami słowy wyznał iż tych pomienionych więcey... zrzecze wszelkich pretensyiey y sukcessorów ich niezostawuiąc sobie żadnego prawa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 602,
        "plik": "35_40_0_1_26_602_2064149.jpg",
        "pagina": "fol. 294v (294v) — dublet mikrofilmowy skanu #601",
        "rok": 1732,
        "kategoria": "Kwitacja / Zapis (Dublet)",
        "osoby_i_podmioty": "Tomasz Tyrawski [Tyrawski]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Mendel Abramowicz [Mendel Abramowicz]; Dawid Abramowicz [Dawid Abramowicz?]; Jankiel Abramowicz [Jankiel Abramowicz?]; Zelik [Zelik?]",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 294v (powtórne sfotografowanie strony z #601 na mikrofilmie 110405): kwitacja Tomasza Tyrawskiego dla Ozyjasza Moszkowicza na 62 zł 15 gr oraz akt zrzeczenia się Mendla Abramowicza.",
        "kwoty_podatki": "62 zł 15 gr",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 294v — identyczna treść jak na skanie #601]\n"
            "294v\n"
            "Tomasz Tyrawski y Ozyia Moskowicz... zł: Nro 62 gr 15... Tomasz Tyrawski. Actum Crasnicy... die 26 post Festum Sancti Casimiri 1732 Ano: Niewierny Mendel Abramowicz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 603,
        "plik": "35_40_0_1_26_603_2063686.jpg",
        "pagina": "fol. 295r (295)",
        "rok": 1732,
        "kategoria": "Zapis / Obdukcja / Dekret",
        "osoby_i_podmioty": "Mendel Abramowicz [Mendel Abramowicz]; Antoni Nowacki [Nowacki]; Anna Nowacka [Nowacki]; Stanisław Wilczyński [Wilczyński]; Mikołaj Nowaczek [Nowaczek]; Wawrzyniec Drąś [Drąś]",
        "opis_pozycji": "Dokończenie aktu Mendla Abramowicza z podpisem hebrajskim; obdukcja ran Antoniego Nowackiego winiarza i jego żony Anny (przecięcie palca nożem i rany na twarzy) przeciw Stanisławowi młynarzowi podmiejskiemu (Wilczyńskiemu); dekret (w święto św. Grzegorza 1732) Mikołaja Nowaczka przeciw Wawrzyńcowi Drąsiowi o zgnojenie i spasienie żyta w stodole (zwrot półkopy żyta i korca żyta, 3 grzywny sądowi i 2 dni więzienia).",
        "kwoty_podatki": "3 grzywny",
        "transkrypcja": (
            "295\n"
            "...który kupił... szwagrowskiego... podpisuie ręką własną [podpis w alfabecie hebrajskim].\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 3tia... Ano 1732.\n"
            "Obductio uczciwego Antoniego Nowackiego winiarza y żony iego Anny które takowe pokazali rany naprzód na lewey stronie na nosie raz zdarte na półtora członka y tam na brodzie raz zdrapany pod samą wargą y ten żona iego takowe rany pokazała na prawey ręce nad wielkim palcem nożem przebita... za co pobiciu daie winę Młynarzowi Podmieyskiemu.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Ipso Festo Sancti Gregorii 1732 Ano.\n"
            "W sprawie y Akcyi między Ucciwym Mikołajem Nowaczkiem Aktorem a Pozwanym Ucciwym Wawrzyńcem Drąsiem ato ratione żyta pognieienia Aktorowi y świniami czyli końmi spasienia które Aktor złożył w stodole iako w swoiey a pozwany ze trzody po kilka razy przegraniaiąc żyto po okruszał y na Dworze słomę pognoił Sąd Ninieyszy Sprawy między stronami zważywszy nakazuie widząc tak znaczną szkodę a przez udanie pozwanego aby pozwany Aktorowi oddał półkopy żyta które zgnieione y zginęło za zgnoienie zaś żyta kopy od ziemie iako się z Inkwizycyi pokazało aby dał pozwany Aktorowi żyta korzec y Grzywny Sądowi trzy nieodpuszczonych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 604,
        "plik": "35_40_0_1_26_604_2064343.jpg",
        "pagina": "fol. 295v (295v)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Mikołaj Nowaczek [Nowaczek]; Wawrzyniec Drąś [Drąś]; Antoni Nowacki [Nowacki]; Anna Nowacka [Nowacki]; Stanisław Wilczyński [Wilczyński]; Zelik Mendlowicz [Zelik Mendlowicz?]; Adamowa Głowacka [Głowacki]",
        "opis_pozycji": "Dokończenie dekretu Mikołaja Nowaczka z Wawrzyńcem Drąsiem (2 dni więzienia, wadium 10 grzywien i tydzień więzienia); dekret Antoniego Nowackiego i małżonki przeciw Stanisławowi Wilczyńskiemu młynarzowi podleskiemu (2 grzywny sądowi, 3 grzywny stronie, publiczna deprekacja oraz kara więzienia dla obu stron za wszczynanie hałasów przed chałupą); początek dekretu Zelika [?] Mendlowicza przeciw Adamowej Głowackiej o 16 zł i 5 zł długu po mężu.",
        "kwoty_podatki": "10 grzywien; 5 grzywien; 16 zł; 5 zł",
        "transkrypcja": (
            "295v\n"
            "...y więzienia dwa dni z którego niewyidzie aż się zaręczy iako ma uspokoić. Vadia na potem któraby strona stronie miała dać okazyą ta ma dać Grzywien 10 per medium parti et Judicio y więzienia tydzień siedzieć za takową.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Antonim Nowackim y Małżonką Jego Aktorami a Pozwanym Ucciwym Stanisławem Wilczyńskim Młynarzem Podleskim ato ratione powadzenia się między sobą y skaliczenia Aktorki nożem w palec... to iednak ten chałas wszczął się przed chałupą pozwanego y na iego podwórzu chciał bić Aktor pozwanego y Jego Małżonkę iako się z Inkwizycyi pokazało Sąd Ninieyszy Sprawy między stronami zważywszy y Inkwizycye przesłuchawszy nakazuie aby pozwany dał Sądowi Grzywien dwie y Stronie trzecią za koszta swoiey zaś Obie dwie zchybiwszy się iedna do drugiey aby sobie publiczną przy Urzędzie deprekacyą uczyniły. Po uczynioney deprekacyi ma Antoni Nowacki odeyść na więzienie że nie tylko sam chałasów narobił ale y żonę skazał iść na stronę aby chałasów nie robiła także y Stanisław młynarz poszedł na więzienie y do tąd nie wyidzie aż się zaręczy iako uspokoi.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Zelikiem Mendlowiczem Aktorem a Pozwaną Ucciwą Adamową Głowacką ato ratione długu którego zaciągnął Nieb. Mąż Jey u Aktora naprzód wziął taler bity potem wziął trzech złotych na sukną... za złotych pięć co uczyni summy złotych Nro 16 prowizyi Aktor od Jedynastu złotych upomina za półtora lata Sąd zważywszy aby sumy y z prowizyą złotych 16 a złotych 5 za trunek unikaiąc obrazy Boskiey aby pozwany oddał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 605,
        "plik": "35_40_0_1_26_605_2063540.jpg",
        "pagina": "fol. 296r (296)",
        "rok": 1732,
        "kategoria": "Dekret / Poręczenie",
        "osoby_i_podmioty": "Zelik Mendlowicz [Zelik Mendlowicz?]; Adamowa Głowacka [Głowacki]; Wawrzyniec Drąś [Drąś]; Stanisław Zdyb [Zdyb]; Niewierna Maryanka [Maryanka]; Piotr Potokowicz [Potokowicz]; Stanisław Relianek [Relianek]",
        "opis_pozycji": "Dokończenie dekretu przeciw Adamowej Głowackiej (suma 18 zł 15 gr [lub 17 zł 15 gr?]); rękojmia Stanisława Zdyba za Wawrzyńca Drąsia (3 grzywny sądowi i pół kopy żyta w piątek); dekret (piątek po św. Józefie 1732) Niewiernej Maryanki wdowy przeciw Piotrowi Potokowiczowi o dług za trunki (10 zł 29 gr i 5 zł 18 gr, przysięga w bóżnicy na Rodale); dekret Maryanki przeciw Stanisławowi Reliankowi o dług przyznany 11 zł 10 gr (w 2 ratach po 5 zł 20 gr, po jarmarku jesiennym i na św. Serwacy, wadium 2 grzywny).",
        "kwoty_podatki": "18 zł 15 gr; 3 grzywny; 10 zł 29 gr; 5 zł 18 gr; 11 zł 10 gr; 5 zł 20 gr; 2 grzywny",
        "transkrypcja": (
            "296\n"
            "...złotych dwa y gr 15 facit tedy Summy którą będzie powinna... płacić za... złotych Nro 18 [lub 17] gr 15 bez żadney odwłoki y prawnych terminów.\n"
            "Sub Eodem Actu.\n"
            "Rękoimia Uczciwego Wawrzyńca Drąsia za którego ręczył Uczciwy Stanisław Zdyb iako uczyni zadość w Grzywnach Sądowi da... odda w piątek y pół kopy żyta iako odda Aktorowi.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sancti Josephi 1732 Ano.\n"
            "W sprawie y Akcyi między Niewierną Maryanką wdową Aktorką a Pozwanym Uczciwym Piotrem Potokowiczem ato ratione długu za trunek który pozwany nabrał którego długu narachowała Aktorka zł: 10 gr 29 a pozwany nieprzyznaie tylko złotych dwa... sprzeczka o złotych pięć y gr 18 co pozwany nieprzyznaie Sąd Ninieyszy Sprawy między stronami wysłuchawszy nakazuie aby Aktorka przysięgła w Bóżnicy na Rodale we środę blisko przyszłą a pozwany aby eo instanti zł: 8 oddał... z sprzecznemi iako y przyznanemi.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Maryanką Aktorką a Pozwanym Uczciwym Stanisławem Reliankiem ato ratione długu przyznanego złotych Nro 11 gr 10 co sobie strony obiedwie przyznały Sąd Ninieyszy Sprawy między stronami zważywszy nakazuie aby pozwany już bez żadnych dalszych prawnych... pod zakładem Grzywien dwóch gdy nie odda Sądowi i Stronie na raty na dwie raty zł: 11 gr 10 pierwsza rata po Jarmarku Jesiennym Kraśnickim nazaiutrz zł: 5 gr 20 druga rata zł: 5 gr 20 na św. Serwacy które Grzywny per medium parti et Judicio ratione zaś rękoimii za Pyzkiem aby pozwany dał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 606,
        "plik": "35_40_0_1_26_606_2063583.jpg",
        "pagina": "fol. 296v (296v)",
        "rok": 1732,
        "kategoria": "Dekret / Taksa / Dylacja",
        "osoby_i_podmioty": "Józefowa Macułowa [Macuła?]; Jan Fijałkowicz [Fijałkowicz]; Stanisław Wolańczyk [Wolańczyk]; Jakub Brześ [Brześ?]; Adamowa Tokarczykowa [Tokarczyk]; Tomasz Trojczak [Trojczak]; Matyjasz Tokarz [Tokarz]",
        "opis_pozycji": "Dokończenie poprzedniego wpisu; dekret Józefowej Macułowej wdowy przeciw Janowi Fijałkowiczowi o zagnojenie i zasianie ogrodu oraz naprawę płotów; oficjalna taksa «Targ Śrzodopostny każdego Zboża miarą Lubelską» (w Niedzielę Laetare 1732): pszenica ozima 9 zł, jara 9 zł, żyto ozime i jare 6 zł, groch 8 zł, jęczmień 4 zł, tatarka 4 zł 10 gr, owies 2 zł 10 gr; dylacja (środa po Niedzieli Laetare 1732) Stanisława Wolańczyka z małżonką przeciw Jakubowi młynarzowi grzebiennemu o 14 zł na staje pola; początek dylacji Tomasza Trojczaka przeciw Matyjaszowi Tokarzowi o kwaterę na Piasku.",
        "kwoty_podatki": "9 zł; 6 zł; 8 zł; 4 zł; 4 zł 10 gr; 2 zł 10 gr; 14 zł",
        "transkrypcja": (
            "296v\n"
            "...w poniedziałek przyszły stawił Pyzka y z nim się rozsądził.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Jozefową Macułową wdową Aktorką a Pozwanym Ucciwym Janem Fijałkowiczem ato ratione ogroda który ogród zagnoił pozwany Sąd Ninieyszy Sprawy między stronami zważywszy nakazuie aby pozwany iako zagnoił aby zasiał z trawy y krzaków ieżeli da Bóg co na nich to po tym inna droga będzie y kto to trzymać będzie a iednak aby pozwany płoty poprawiał aby szkody ludziom niebyło.\n"
            "Actum Crasnicy Coram Officio Composito Ipsa Dominica Laetare 1732 Ano.\n"
            "Targ Śrzodopostny każdego Zboża miarą Lubelską:\n"
            "Pszenicy ozimey z burzaki po zł: Nro 9.\n"
            "Jarey po zł: Nro 9.\n"
            "Żyta ozimego lub Jarego po zł: Nro 6.\n"
            "Grochu po zł: Nro 8.\n"
            "Jęczmienia po zł: Nro 4.\n"
            "Tatarki po zł: Nro 4 gr 10.\n"
            "Owsa po zł: Nro 2 gr 10.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Dominicam Laetare 1732.\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Wolańczykiem y Małżonką Jego Aktorami a Pozwanym Ucciwym Jakubem Młynarzem Grzebiennym y Małżonką Jego ato ratione pożyczenia pieniędzy zł: 14 na staje pola które pole zasiali pozwani w tey sprawie daie się dylacyi do Piątku blisko przyszłego aby strony Obiedwie stawiły do Sądu iako to Adamową Tokarczykową y innych wiadomych kiedy Nieb. pożyczał te pieniądze y sam aby bez pozwów pod temi terminami stawali.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Tomaszem Troyczakiem Aktorem a Pozwanym Ucciwym Matyjaszem Tokarzem ato ratione kwatery..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 607,
        "plik": "35_40_0_1_26_607_2064261.jpg",
        "pagina": "fol. 297r (297)",
        "rok": 1732,
        "kategoria": "Dylacja / Inkwizycja / Dekret",
        "osoby_i_podmioty": "Tomasz Trojczak [Trojczak]; Matyjasz Tokarz [Tokarz]; Antoni Tokarz [Tokarz]; Wojciech Tokarz [Tokarz]; Mikołaj Biegaj [Biegaj]; Stanisław Wolańczyk [Wolańczyk]; Wojciech Celej [Celej]; Michał Grzęda [Grzęda]; Adam Tokarczyk [Tokarczyk]; Jakub Brześ [Brześ?]",
        "opis_pozycji": "Dokończenie dylacji Tomasza Trojczaka z Matyjaszem Tokarzem o kwaterę na Piasku po żonie (świadkowie Antoni i Wojciech Tokarze oraz Mikołaj Biegaj); inkwizycja (piątek po Niedzieli Laetare 1732) z instancji Stanisława Wolańczyka — zeznanie Wojciecha Celeja o 10 zł i 4 zł (14 zł) pożyczonych przez Michała Grzędę/Adama Tokarczyka na role tokarskie; dekret Stanisława Wolańczyka z żoną przeciw Jakubowi młynarzowi grzebiennemu i żonie o staje pola zasianego tatarką i żytem.",
        "kwoty_podatki": "10 zł; 14 zł",
        "transkrypcja": (
            "297\n"
            "...na Piasku leżącey która się należy w Sukcessyi po żonie Aktorowi którą kwaterę pola pozwani przez lat cztery zasiewali y odziewali... teraz kłótnią... na co Aktor ma świadectwo iako mieli spłacić w tey sprawie daie się dylacyi do Piątku blisko przyszłego aby Aktor stawił Antoniego y Woyciecha Tokarza a Tomasz Troyczak aby stawił Mikołaja Biegaia pod temi terminami aby stawali bez pozwów pod Grzywnami gdyby który z nich niestangł.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 6ta post D[omi]nicam Laetare 1732 Ano.\n"
            "Na instancyą Uczciwego Stanisława Wolańczyka wysłuchana iest Inkwizycya cuius inquisitionis sequitur tenor talis:\n"
            "Uczciwy Woyciech Celey bona conscientia zeznał żem to słyszał y widział że aż do nóg upadał Nieb. Michałowi Grzędzie [nadpisane: Adamowi Tokarczykowi] prosząc aby mu pożyczył y wygodził zł: Nro 10 w których puścił mu staje pola na roli Tokarskiey do oddania pieniędzy miał trzymać które staje pola trzy razy... za gościncem Item dał mu żyta korzec żyta ale za półkorca zapłacił y owsa korzec co uczyni wszystkiego zł: 14.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Stanisławem Wolańczykiem y Małżonką Jego Aktorami a Pozwanym Ucciwym Jakubem Młynarzem Grzebiennym y Małżonką Jego ato ratione staia pola na które pożyczył Nieb. Grzegorzowi albo Adamowi Tokarczykowi zł: 14 do oddania pieniędzy to staje zasiewaiąc Aktor na którym miał tatarkę a bez opowiedzi zasiał pozwany na zimę żytem Sąd Ninieyszy Sprawy między stronami wyrozumiawszy nakazuie aby Aktor pozwanemu oddał żyta ćwierć i staje pola za staje aby mu oddał na iarę żyto y rawłokt tenże pozwany aby się więcey nieważył przeszkadzać aż do oddania pieniędzy aby sobie spokoynie trzymał za swe pieniądze Aktor które dał Nieboszczykowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 608,
        "plik": "35_40_0_1_26_608_2064282.jpg",
        "pagina": "fol. 297v (297v)",
        "rok": 1732,
        "kategoria": "Dekret / Manifestacja / Protestacja",
        "osoby_i_podmioty": "Niewierna Maryanka [Maryanka]; Antoni Krasnowski [Krasnowski?]; Piotr Potokowicz [Potokowicz]; Mikołaj Nowaczek [Nowaczek]; Wawrzyniec Drąś [Drąś]; Jan Małborski [Małborski]; Janowa Chudzikowa [Chudzik]",
        "opis_pozycji": "Dekret Maryanki wdowy przeciw Antoniemu Krasnowskiemu [lub Kaszowskiemu?] o kufę pożyczoną bratu; manifestacja Maryanki przeciw Piotrowi Potokowiczowi o niestawienie się do słuchania przysięgi mimo trzykrotnego stawienia; dekret Mikołaja Nowaczka przeciw Wawrzyńcowi Drąsiowi o kilkadziesiąt groszy (15 gr przed spowiedzią wielkanocną, wadium 10 grzywien i tydzień więzienia); skarga (piątek przed Niedzielą Palmową 1732) Jana Małborskiego i żony z krwawiącym fartuchem przeciw wdowie Janowej Chudzikowej o pobicie i uderzenie w nos.",
        "kwoty_podatki": "15 gr; 10 grzywien",
        "transkrypcja": (
            "Sub Eodem Actu 297v\n"
            "W sprawie y Akcyi między Szymonową [nadpisane: Wdową] Maryanką Aktorką a Pozwanym Ucciwym Antonim Krasnowskim ato ratione kufy którey pożyczył pozwany bratu swemu Sąd Ninieyszy nakazuie aby kufę odebrał od Brata y oddał Maryance y dna aby swym kosztem kazał wprawić iako co się w niey chowało.\n"
            "Sub Eodem Actu.\n"
            "Taż Maryanka Manifestowała się przeciw Ucciwemu Piotrowi Potokowiczowi która Manifestantka stawała do Juramentu według Dekretu po trzy razy a pomieniony Potokowicz niestangł do słuchania.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Mikołajem Nowaczkiem Aktorem a Pozwanym Ucciwym Wawrzyńcem Drąsiem ato ratione kilkudziesiąt groszy które maią między sobą Sąd zważywszy między stronami nakazuie dla zgody między niemi aby Aktora dalszey niebyło niedziela y spowiedzi Wielkanocney Ma oddać Wawrzyniec Drąś Miśkowi Nowaczkowi gr 15 a na potem Vadia zakładają się na Strony Obiedwie któraby Strona Stronie okazyą dać miała tak w Rynku pola albo stodoły ta strona ma dać Grzywien nieodpuszczonych Nro 10 per medium parti et Judicio y więzienia zakładów tydzień siedzieć teraz zaś aby się publice przy Urzędzie przeprosili iako Oni sami także y Małżonkowie Ich.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta ante Dominicam Palmarum 1732.\n"
            "Ucciwy Jan Małborski y z Małżonką swoią personaliter stanąwszy... krwią zaszły fartuch przed sobą prezentowała z nosa którey krwi... za okazyą Ucciwey Janowey Chudzikowey co z tyłu przybiegłszy... uchwyciła Janową Małborską uderzyła nosem... na co świadectwo ma Jan Małborski z czego okazyą stała się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 609,
        "plik": "35_40_0_1_26_609_2063612.jpg",
        "pagina": "fol. 297v (297v) — dublet mikrofilmowy skanu #608",
        "rok": 1732,
        "kategoria": "Dekret / Manifestacja / Protestacja (Dublet)",
        "osoby_i_podmioty": "Niewierna Maryanka [Maryanka]; Antoni Krasnowski [Krasnowski?]; Piotr Potokowicz [Potokowicz]; Mikołaj Nowaczek [Nowaczek]; Wawrzyniec Drąś [Drąś]; Jan Małborski [Małborski]; Janowa Chudzikowa [Chudzik]",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 297v (powtórne sfotografowanie strony z #608 na mikrofilmie 110405): dekrety Maryanki wdowy, Mikołaja Nowaczka z Wawrzyńcem Drąsiem oraz skarga Jana Małborskiego przeciw Janowej Chudzikowej.",
        "kwoty_podatki": "15 gr; 10 grzywien",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 297v — identyczna treść jak na skanie #608]\n"
            "297v\n"
            "W sprawie y Akcyi między Wdową Maryanką... Antonim Krasnowskim... Maryanka Manifestowała się przeciw Piotrowi Potokowiczowi... Mikołajem Nowaczkiem a Wawrzyńcem Drąsiem... Jan Małborski przeciw Janowey Chudzikowey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 610,
        "plik": "35_40_0_1_26_610_2063534.jpg",
        "pagina": "fol. 298r (298)",
        "rok": 1732,
        "kategoria": "Areszt / Intromisja / Protestacja",
        "osoby_i_podmioty": "Kazimierz Barankowicz [Barankowicz]; Grzegorz Rzepka [Rzepka]; Agnieszka Czorówna [Czorówna?]; Jan Barankowicz [Barankowicz]; Małgorzata Zdybiówna [Zdyb]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Benedykt Świątkowski [Świątkowski]; Andrzej Zdyb [Zdyb]; Andrzej Sadowski [Sadowski]; Marcinowa Cwiekowa [Cwieka]; Jan Chordejowski [Chordejowski]; Matyjasz Struga [Struga]",
        "opis_pozycji": "Areszt (środa po Niedzieli Palmowej 1732) Kazimierza Barankowicza na niwkę pooraną przez Grzegorza Rzepkę; intromisja niwki szafrankowskiej sprzedanej przez Kazimierza Barankowicza i Agnieszkę Czorównę (oraz Jana Barankowicza) Grzegorzowi Rzepce i Małgorzacie Zdybiównie za 20 zł (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrz Benedykt Świątkowski, ławnik Andrzej Zdyb, pisarz Andrzej Sadowski); protestacja Marcinowej Cwiekowej przeciw Janowi Barankowiczowi i żonie o zadanie złodziejstwa i zelżenie w stodole; początek protestacji (poniedziałek przed św. Wojciechem 1732) Jana Chordejowskiego przeciw Matyjaszowi Strudze.",
        "kwoty_podatki": "20 zł",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Dominicam Palmarum 1732 Ano. 298\n"
            "Przed tymże Urzędem osobiście stanąwszy Sław. Kazimierz Barankowicz Aresztował Niwkę swoię którą poorał Ucciwy Grzegorz Rzepka aż pomienionego Barankowicza uspokoi y Urzędny Zapis na tę niwkę otrzyma.\n"
            "Sub Eodem Actu.\n"
            "Intromissya Niwki szafrankowskiej na rowach leżącey którą przedali Sław. Kazimierz Barankowicz y Agnieszka Czorówna Małżonkowie [nadpisane: y Anny Kałamonki, Jan Barankowicz] Ucciwemu Grzegorzowi Rzepce y Małgorzacie Zdybiównie Małżonkom za Summę złotych Nro 20 na którey Intromissyi byli z Urzędu Sławetni Mężowie Wawrzyniec Pilaszkiewicz Wóyt Kraśnicki, Benedykt Świątkowski Bur:, Andrzej Zdybiowicz Ławnik, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy pod Zieloną rózgą oddali.\n"
            "Sub Eodem Actu.\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwa Marcinowa Cwiekowa solennie się protestowała przeciw Sławetnemu Janowi Barankowiczowi y Małżonce Jego którzy zapomniawszy Boiaźni Bożey y miłości bliźniego protestantkę słowy nieucciwemi przy ludziach obelżyli złodzieystwo z gęsi zadali y kurewstwo... w ich stodole kurwiła y inne słowa na co protestantka ma świadectwo.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum Sancti Adalberti 1732.\n"
            "Przed tymże Urzędem Oboym przysięgłym Kraśnickim personaliter stanąwszy solennie się protestował Sławetny Jan Chordejowski przeciw Ucciwemu Matyjaszowi Strudze który zapomniawszy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 611,
        "plik": "35_40_0_1_26_611_2064315.jpg",
        "pagina": "fol. 298v (298v)",
        "rok": 1732,
        "kategoria": "Protestacja / Dekret / Dylacja",
        "osoby_i_podmioty": "Jan Chordejowski [Chordejowski]; Matyjasz Struga [Struga]; Niewierna Maryanka [Maryanka]; Michał Grymuza [Grymuza]; Kazimierz Solicki [Solicki]; Mikołaj Skanga [Skanga]",
        "opis_pozycji": "Dokończenie protestacji Jana Chordejowskiego przeciw Matyjaszowi Strudze (pobicie żony i rany na głowie); trzy dekrety (piątek po św. Wojciechu 1732) Niewiernej Maryanki wdowy: 1) przeciw Michałowi Grymuzie o dług 32 zł 15 gr w 4 ratach (6 zł na św. Kiliana, 10 zł na Wniebowzięcie NMP, 8 zł na św. Franciszka, 8 zł 15 gr na św. Marcina); 2) dylacja przeciw sukcesorom i żonie nieboszczyka Kazimierza Solickiego o 60 zł na niwce; 3) przeciw Mikołajowi Skandze o dług 22 zł [21 zł] z 5 zł zapłaconymi w 3 ratach.",
        "kwoty_podatki": "32 zł 15 gr; 6 zł; 10 zł; 8 zł; 8 zł 15 gr; 60 zł; 21 zł; 5 zł",
        "transkrypcja": (
            "298v\n"
            "...wszy Boiaźni Bożey y miłości bliźniego tegoż protestanta... y Jego Małżonkę uderzywszy w gębę rozkrwawił y słowy nieucciwemi znieważył złodzieystwo zadał lice prawe protestantowi do krwi zbił głowę z włosia obdarł co protestant na wszystko ciało narzekał a naybardziey na głowę y na... ruszyć niemógł na co świadectwo protestant ma.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sancti Adalberti 1732.\n"
            "W sprawie y Akcyi między Niewierną Maryanką Wdową Aktorką a Pozwanym Sław. Michałem Grymuzą ato ratione długu przyznanego Aktorce złotych Nro 32 gr 15 którą Summę Ninieyszym Dekretem nakazuie aby był oddany na raty 4: pierwsza na św. Kilian złotych sześć zapłacił, 2gą ratę na Wniebowzięcie Nayświętszey Panny Maryi złotych Nro 10, Trzecią ratę na św. Franciszek zł: Nro 8, Czwartą ratę na św. Marcin złotych Ośm... aby były bez dalszych Prawnych terminów oddawane według terminów naznaczonych.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Maryanką wdową Aktorką a Pozwanemi Sukcessorami siostrami y żoną Nieb: Kazimierza Solickiego ato ratione długu na Niwce zł: Nro 60 które Aktorka ma y dokument pokazała w tey sprawie daie się dylacyi stronom obiema ponieważ się na pozwaną bierze że ma mieć dokument iako się już stała komplanacya do środy blisko przyszłey aby bez pozwów strony obiedwie stawały pod temi terminami.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niew: Maryanką wdową a Aktorką a Pozwanym Sław: Mikołajem Skangą ato ratione długu zł: Nro 22 które Aktorka przyto pretenduie u pozwanego, pozwany nieprzyznaie tylko zł: Nro 21. Item pozwany powiada że dał Aktorce złotych Nro 5 Sąd między stronami kontrowersye zważywszy nakazuie aby pozwany oddał trzema ratami po zł siedm pierwszą na..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 612,
        "plik": "35_40_0_1_26_612_2064292.jpg",
        "pagina": "fol. 299r (299)",
        "rok": 1732,
        "kategoria": "Dekret / Dylacja / Protestacja",
        "osoby_i_podmioty": "Niewierna Maryanka [Maryanka]; Mikołaj Skanga [Skanga]; Kazimierz Barankowicz [Barankowicz]; Józef Godowski [Godowski?]; Andrzej Zdyb [Zdyb]; Esterka Boruchowa [Esterka Boruchowa]; Leybuś Boruchowicz [Leybuś Boruchowicz]; Samuel Wierzbowski [Wierzbowski]",
        "opis_pozycji": "Dokończenie dekretu Maryanki wdowy przeciw Mikołajowi Skandze; dylacja Maryanki przeciw Kazimierzowi Barankowiczowi o 6 zł (do porachowania z Józefem Godowskim [?]); dekret Maryanki przeciw Andrzejowi Zdybiowiczowi o 6 zł 15 gr (w dwóch ratach); protestacja wdowy Esterki Boruchowej przeciw pasierbowi Leybusiowi Boruchowiczowi o złamanie dekretu generalnego ekonoma Ordynacji Zamojskiej Samuela Wierzbowskiego i wyrzucenie jej z winiarni.",
        "kwoty_podatki": "6 zł; 6 zł 15 gr",
        "transkrypcja": (
            "299\n"
            "...św. Kilian 2gą na święto Nayświętszey Panny Maryi w Pułkowicach, Trzecią na św. Franciszek owych złotych zaś sześć sprzecznych aby Aktorka przysięgła nazaiutrz po św. Świętego Marcina a pozwany inquantum przysięże aby eo instanti oddał.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między tąż Maryanką Aktorką a Pozwanym Ucciwym Kazimierzem Barankowiczem ato ratione długu zł: 6 w tey sprawie daie się dylacyi do środy blisko przyszłey aby się Józef Godowski z Pozwanym dobrze porachował chcąc aby był wolny z rękomii y pozwany także aby się porachował w tych dniach z Aktorką y bez żadnych pozwów aby stawały strony obiedwie.\n"
            "Sub Eodem Actu.\n"
            "Między tąż Maryanką Aktorką a Pozwanym Sław. Andrzeiem Zdybiowiczem ato ratione zł 6 gr 15 iako się sam podpisał w Regestrze Aktorki Sąd przykazuie Pozwanemu aby oddał na dwie raty iedną na św. Serwacy 2gą na św. Kilian.\n"
            "Sub Eodem Actu.\n"
            "Na Affektacyą Niewierney Esterki Boruchowey Wdowy która solennie się z wielkim żalem protestowała przeciw Leybusiowi Boruchowiczowi Pasierbowi swemu iż zapomniawszy Boiaźni Bożey y nieuważając że już dekret między niemi stanął w Szczebrzeszynie z Rozkazu Wielmożnego Imci Pana Samuela Wierzbowskiego Ekonoma Generalnego Ord: Zam: po Dekrecie naznaczonym iako ma protestantka aby sobie spokoynie siedziała Leybuś temuż Dekretowi contrawencyą uczynił że w Winiarni garnce zatarasowane wyjął y rurami do tego ieszcze protestantce odgrażał że iak do Winiarni protestantka przyidzie to Jey obiecuie Nogi poprzetrącać na co Urząd kondescendował do teyże Winiarni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 613,
        "plik": "35_40_0_1_26_613_2063588.jpg",
        "pagina": "fol. 299v (299v)",
        "rok": 1732,
        "kategoria": "Areszt / Intromisja",
        "osoby_i_podmioty": "Leyba Herszkowicz [Leyba Herszkowicz]; Fendel Zymbolowicz [Fendel Zymbolowicz?]; Stanisław Kowalski [Kowalski?]; Kazimierzowa Solicka [Solicki]; Michał Posoniak [Posoniak]; Jadwiga Posoniakowa [Posoniak]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Wilczyński [Wilczyński]; Benedykt Świątkowski [Świątkowski]; Szymon Marszałek [Marszałek]; Andrzej Sadowski [Sadowski]; Mikołaj Okuń [Okuń]; Jan Ślusarczyk [Ślusarczyk]",
        "opis_pozycji": "Dokończenie protestacji Esterki Boruchowej; areszt (poniedziałek przed św. Filipem i Jakubem 1732) Leyby Herszkowicza na budowę domu przez Żyda Fendla Zymbolowicza [?] na placu niegdyś Żmindińskim; intromisja gruntu kowalskiego po zmarłym Stanisławie Kowalskim [?] pod łaźnią żydowską przy chałupie Kazimierzowej Solickiej dla Michała i Jadwigi Posoniaków (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Adam Wilczyński, Benedykt Świątkowski, Szymon Marszałek, pisarz Andrzej Sadowski, ławnik Mikołaj Okuń, woźny Jan Ślusarczyk); początek sesji ze środy przed św. Filipem i Jakubem 1732.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "299v\n"
            "...tey ieszcze... ale prawda iest... garnców miał dać do naprawy ale winiarz... powiedział żebym za wieczór był robił małym garem ze dwanaście albo więcey y protestantce niedał do Winiarni zajrzeć ani Córce Jey.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum SS. Philippi et Jacobi Apostolorum 1732.\n"
            "Przed tenże Urząd personaliter stanąwszy Niew. Leyba Herszkowicz przyaresztował budowanie Domu na placu niegdy Żmindińskim na którym placu zaczął budować się Niew. Fendel Zymbolowicz.\n"
            "Sub Eodem Actu.\n"
            "Intromissya na Grunt Kowalski po niegdy Zmarłym Ucciwym Stanisławie Kolińskim [lub Kowalskim] który leży wedle łaźni żydowskiey z iedney strony miedzy y Chałupy Kazimierzowey Solickiey wdowy który to ogródek niebędąc do niego żadnego Sukcessora tenże ogródek przez Urząd Oboyny przysięgły Kraśnicki U. Michałowi Posoniakowi y Jadwidze Małżonkom y Ich Sukcessorom czasy wiecznemi gdyż pomieniony Posoniak niema kawałka gruntu aby się miał budować na którey Intromissyi byli zacni Sław. Mężowie Wawrzyniec Pilaszkiewicz Wóyt Kraś:, Adam Wilczyński, Benedykt Świątkowski, Szymon Marszałek B. K., Andrzej Sadowski Pisarz, Mikołaj Okuń Ławnik którzy zszedszy z Urzędem na tenże kawałek ogródka po trzy kroć obwoławszy przez Jana Ślusarczyka Woźnego Mieyskiego pod Zieloną rózgą oddali.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum Sanctorum Apostolorum Philippi et Jacobi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 614,
        "plik": "35_40_0_1_26_614_2064203.jpg",
        "pagina": "fol. 300r (300)",
        "rok": 1732,
        "kategoria": "Dekret / Dylacja",
        "osoby_i_podmioty": "Kazimierzowa Solicka [Solicki]; Michał Posoniak [Posoniak]; Niewierna Maryanka [Maryanka]; Kazimierz Barankowicz [Barankowicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Wojciech Łoza [Łoza]; Jan Barankowicz [Barankowicz]",
        "opis_pozycji": "Dekret Kazimierzowej Solickiej wdowy przeciw Michałowi Posoniakowi o komorne przez półczwarty lat (10 zł rocznie = 9 zł 5 gr, składki 13 zł 4 gr, Rochli 36 zł — razem 58 zł 9 gr, aktorka ma oddać 25 zł za 2 niedziele); dylacja Niewiernej Maryanki wdowy przeciw Kazimierzowi Barankowiczowi o 10 zł długu; początek dekretu wójta Wawrzyńca Pilaszkiewicza i cechu kuśnierskiego przeciw Kazimierzowi Barankowiczowi o 50 zł legowanych na łatę od nieboszczyka Wojciecha Łozy (zapisanych przez ojca Jana Barankowicza na niwce Pajczowskiej).",
        "kwoty_podatki": "10 zł; 9 zł 5 gr; 13 zł 4 gr; 36 zł; 58 zł 9 gr; 25 zł; 50 zł",
        "transkrypcja": (
            "300\n"
            "W sprawie y Akcyi między Kazimierzową Solicką Wdową Aktorką a Pozwanym Ucciwym Michałem Posoniakiem ato ratione komornego co mieszkał przez lat półczwarty w chałupie Aktorowey którego komornego Sąd uważył po złotych Nro 10 na Rok naprzód był pozwany złotych Nro 9 gr 5 komornego Item składki wydał zł Nro 13 gr 4, za pieszczonego wypłacił zł Nro 36 Rochli co Suma skomputowawszy zł Nro 58 gr 9 Sąd zważywszy między stronami na tem nie... Aktorka by pozwanemu oddała złotych Nro 25 in spatio niedziel dwóch o co aby się Aktorka starała aby uspokoiła pozwanego pozwany swą Summę odebrawszy aby ustąpił z Jey domu.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Maryanką wdową Aktorką a Pozwanym Ucciwym Kazimierzem Barankowiczem ato ratione długu złotych Nro 10 co sobie Aktorka pretenduie u pozwanego pozwany tego długu neguie y powiada żem Aktorce nic niewinien Sąd Ninieyszy Sprawy między stronami zważywszy nakazuie aby pozwany od piątku blisko przyszłego za tydzień Jurament wykonał iako Aktorce nic niewinien... a między temi dniami aby się pozwany z Summieniem reflektował ieżeliby był co winien Aktorce aby przed Juramentem uspokoił a duszy swey aby niezabijał.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sławetnym Wawrzyńcem Pilaszkiewiczem Wóytem Kraśnickim a przysięgłym Cechmistrzem Kunsztu Kuśnierskiego y Innemi Bracią tegoż Cechu Aktorami a Pozwanym Ucciwym Kazimierzem Barankowiczem ato ratione złotych Nro 50 którą Sumę zaciągnął wziął z rąk pomienionego Wawrzyńca Pilaszkiewicza a ta Suma była legowana na łatę od Nieboszczyka Woyciecha Łozy do tegoż Cechu. Tenże pomieniony Nieb: Jan Barankowicz tey Summy nie oddał za żywota swego ale ją zapisał na Niwce nazwaney Payczowskiej którą niwkę trzyma syn tego pomienionego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 615,
        "plik": "35_40_0_1_26_615_2063632.jpg",
        "pagina": "fol. 300v (300v)",
        "rok": 1732,
        "kategoria": "Dekret / Intromisja",
        "osoby_i_podmioty": "Kazimierz Barankowicz [Barankowicz]; Jan Barankowicz [Barankowicz]; Wawrzyńcowa Pyzikowa [Pyzik]; Janowa Chudzikowa [Chudzik]; Szymon Marszałek [Marszałek]; Wojciech Tokarz [Tokarz]; Andrzej Zdyb [Zdyb]; Jan Morel [Morel]; Andrzej Sadowski [Sadowski]; Jan Ślusarczyk [Ślusarczyk]",
        "opis_pozycji": "Dokończenie dekretu cechu kuśnierskiego przeciw Kazimierzowi Barankowiczowi (przypuszczenie cechu do intromisji na niwkę Pajczowską); dekret między Wawrzyńcową Pyzikową a Janową Chudzikową o 4 korce żyta (Chudzikowa przyznała się do półtrzeciej ćwierci — nakaz połowy szkody, po dniu więzienia i po grzywnie); intromisja niwki Pajczowskiej z dekretu (obecni burmistrz Szymon Marszałek, ławnicy Wojciech Tokarz, Andrzej Zdyb, Jan Morel, pisarz Andrzej Sadowski, woźny Jan Ślusarczyk).",
        "kwoty_podatki": "2 grzywny",
        "transkrypcja": (
            "300v\n"
            "...Kazimierz Barankowicz y tenże Nieboszczyk Jan Barankowicz swą ręką własną w Protokole Mieyskim tę Summę na teyże Niwce zapisał Sąd między stronami zważywszy kontrowersye nakazuie ponieważ pozwany przez te lata z tey niwki nie chce płacić widerkaufu ani długu Nieb: niepłacił tudzież i Summy pryncypalney oddać pozwany niechce Więc Sąd przypuszcza do wolney wzięcia Intromissyi tenże Cech Kuśnierski którzy mocni maią być w trzymaniu tey Niwki póki ta Suma oddana nie będzie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między dwiema Niewiastami Wawrzyńcową Pyzikową y Janową Chudzikową ato ratione czterech korcy żyta które zginęły Pyzikowey co ona powiada na Chudzikową że do niey corka Pyzikowey ponosiła do którego żyta Chudzikowa nieprzyznaie się tylko do półtrzeciej ćwierci Sąd między niemi zważywszy sprawy nakazuie aby połowę szkodowały unikaiąc obrazy Boskiey iedno Chudzikowa wiedząc że matka kradnie a znać niedała resztę worków dawała Matka zaś połowę powinna płacić y odrabiać że się za wczasu w tym niepostrzegła y złodzieia przy sobie trzymała za co strony winę popadły aby więzienia dzień siedziały y po iedney Grzywnie dały z którego niewyidą aż się zaręczą kiedy maią oddać to zboże maią.\n"
            "Sub Eodem Actu.\n"
            "Intromissya Niwki Payczowskiej na którą Niwkę z Dekretu Urząd deputował Sław: Szymona Marszałka B. K., Woyciecha Tokarza, Andrzeia Zdybiowicza, Jana Morela Ławników, Andrzeia Sadowskiego Pisarza którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jana Ślusarczyka pod Zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 616,
        "plik": "35_40_0_1_26_616_2063703.jpg",
        "pagina": "fol. 301r (301)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Benedykt Świątkowski [Świątkowski]; Szymon Marszałek [Marszałek]; Rzatkowski [Rzatkowski]; Janicki [Janicki]; Herszko [Herszko]",
        "opis_pozycji": "Dekret (piątek przed Znalezieniem Św. Krzyża 1732) Benedykta Świątkowskiego przeciw Szymonowi Marszałkowi (z dopiskiem: «i małżonce») o długi i rozliczenia z Panem Rzatkowskim i Panem Janickim (18 zł, 11 zł za przemyta, 15 zł przyznanych = 44 zł; 49 zł dla Pana Janickiego; 5 i 3 kopy jęczmienia po 4 zł = 23 zł; dylacja na przyprowadzenie Żyda Herszka do inkwizycji).",
        "kwoty_podatki": "18 zł; 11 zł; 15 zł; 44 zł; 49 zł; 9 zł; 24 zł; 23 zł; 10 zł; 17 zł",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta ante Festum Inventionis Sanctae Crucis 1732. 301\n"
            "W sprawie y Akcyi między Sław. Benedyktem Swiątkowskim Aktorem a Pozwanym Sław. Szymonem Marszałkiem y Małżonką Jego ato ratione długu który Aktor zakłada Aktor u Pozwanego naprzód złotych Nro 18 przy... przemyty zł: Nro 11 których pozwany neguie na złotych Nro 18 teraznieyszą takową replikę dał że ia sług swoich posłałem z końmi z rozrządzeniem waćpan z Panem Rzatkowskim mało albo nic nieprzychodziło Item na złotych Nro 11 takową replikę dał że się Pan Rzatkowski Tam... y Miski z solą miał y dla tego za przemyta statuował... krom przyznanego długu zł: Nro 15 co uczyni Sumy zł: Nro 44... długu co winien pozwany Panu Janickiemu zł: Nro 49 Sąd zważywszy między stronami kontrowersye wyrozumiawszy nakazuie aby pozwany dał za złotych Nro 18 które wziął na część Aktora tych złotych Nro 18 aby per medium Aktorowi dał zł: Nro 9 Item o złotych Nro 11 przemyty daie Urząd dyllacyą do Przyiazdu Żyda Herszka y wprowadzenia Niedziela na Inkwizycyą Item długu przyznanego zł: Nro 15 y teraznieyszego Dekretem nakazanych zł: Nro 9 co uczyni zł: Nro 24 Ale zaś Aktor podiął płacić za pozwanego zł: Nro 49 Panu Janickiemu a na to niedał tylko złotych Nro 4 w którym długu pozwany puścił w Niwce część na wieczność na którey niwce miał jęczmienia kop Nro 5 y po zagonach... Aktor w teyże niwce kawałek pola na którym miał kop jęczmienia Nro 3... kor. 5 kop 3... wytrąca się Aktorowi... za który jęczmień należy się po korcu 2 kopy rachuiąc po złotych 4 co uczyni złotych Nro 23 z tego się... za zawiślaków zł: Nro 10 to zostaie się złotych Nro 17 y z kopami Pana Janickiego... Dylacyi jako Sąd zważy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 617,
        "plik": "35_40_0_1_26_617_2064198.jpg",
        "pagina": "fol. 301v (301v)",
        "rok": 1732,
        "kategoria": "Protestacja / Obdukcja / Wizja",
        "osoby_i_podmioty": "Szymon Tokarski [Tokarski]; Kazimierzowa Pielaszkiewiczowa [Pilaszkiewicz]; Benedykt Rzatkowski [Rzatkowski]; Janowa Jardzykowa [Jardzyk]; Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Szymon Marszałek [Marszałek]; Franciszek Wilczyński [Wilczyński]; Jan Rodzonek [Rodzonek]",
        "opis_pozycji": "Protestacja (poniedziałek przed św. Serwacym 1732) Szymona Tokarskiego przeciw Kazimierzowej Pilaszkiewiczowej o zniewagę w gospodzie i zadanie złodziejstwa; obdukcja ran parobka Benedykta Rzatkowskiego (guz nad uchem prawym, oczy podbite, krew z nosa, dwa siniaki na łopatkach); obdukcja ran ciężarnej Janowej Jardzykowej (palec prawej ręki rozcięty do kości, rana łopatki, pod biodrem i goleń); skarga Stanisława Relianka przeciw Wojciechowi Jardzykowi o szkodę w życie (wizja przez burmistrza Szymona Marszałka, Franciszka Wilczyńskiego i Jana Rodzonka).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum San: Servatii 1732. 301v\n"
            "Przed tymże Urzędem Osobiście Stanąwszy U. Szymon Tokarski solennie się protestował przeciw Ucciwey Kazimierzowey Pilaszkiewiczowey która zapomniawszy Boiaźni Bożey protestanta na Gospodzie znieważyła y złodzieystwo jemu zadała na co protestant ma świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Obductio Parobka Sław: Benedykta Rzatkowskiego który obducent takowe pokazał rany naprzód na głowie guz nad uchem prawym oczy obiedwa dużo popodbijane sinie y krwią zaszłe z nosa krwią był zbroczony na łopatkach obuch miał siniaków dwa y na inne razy nieznakomite utyskuie na co świadkowie są z kąd się okazya wszczęła.\n"
            "Sub Eodem Actu.\n"
            "Obductio U: Janowey Jardzykowey która takowe pokazała rany naprzód palec na prawey ręce sam członek rozcięty aż do kości na prawey łopatce raz sini duży pod biodrą lewą na miękiszynie raz sini na piądz w szerz y wzdłuż na nodze prawey goleni prawie wpół między kostką y kolanem sinia y krwią te wszystkie zaszły y na wszystko ciało utyskuie a jeszcze będąc brzemienną y blisko czasu.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Ucciwego Stanisława Relianka który przyszedłszy z wielkim żalem protestował się przeciw Woyciechowi Jardzykowi któremu protestantowi prawie chcący szkodę w życie uczynił którey szkody uważyli z Urzędu deputowani Sław: Mężowie Szymon Marszałek B. K., Franciszek Wilczyński Ł. K., Jan Rodzonek którzy szkodę byta wypasioney w życie przez półtora stayka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 618,
        "plik": "35_40_0_1_26_618_2064181.jpg",
        "pagina": "fol. 302r (302)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Jędrzej Leśniowski [Leśniowski]; Mateusz Leśniowski [Leśniowski]; Józef Okrasiński [Okrasiński]",
        "opis_pozycji": "Dekret (środa po św. Serwacym 1732) między rzemieślnikami jarmarcznymi: Jędrzejem Leśniowskim mieszczaninem radomyślskim [lub radomskim] z synem Mateuszem i kolegami przeciw Józefowi Okrasińskiemu mieszczaninowi urzędowskiemu (mediacja mimo nieokazania praw mistrzowskich: nakaz złożenia półgarca gorzałki i 2 talarów? do kościoła kraśnickiego na Mszę Świętą, wadium 15 grzywien na Józefa Okrasińskiego za niepokojenie po jarmarkach i odpustach); nagłówek z piątkowej sesji w święto św. Jana Nepomucena 1732 r.",
        "kwoty_podatki": "15 grzywien",
        "transkrypcja": (
            "302\n"
            "...na co miało dobry byt że swemi... szkodę czynił.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum Sancti Servatii 1732 Ano.\n"
            "W sprawie y Akcyi między Ucciwym Jędrzeiem Leśniowskim Mieszczaninem Radomyślskim y Mateuszem Synem Jego y Innemi kolegami którzy na ten czas z bractwem na Jarmarku byli na ten Akt wyżey wyrażony między temi stanąwszy także z bractwem Ucciwy Józef Okrasiński Mieszczanin Urzędowski pomienieni Aktorowie nie nie mówiąc w Jarmark aż nazaiutrz przypozwali do Sądu Naszego między któremi takową mediacyą uczyniliśmy gdyż Aktorowie praw swych niepokazali ani swego wyzwolenia ani też Mistrzostwa. Jednakże aby był Bractwa szanowany między niemi na każdym jarmarku nakazaliśmy wystawić gorzałki półgarca między tychże Aktorów y Ich kolegów tudzież do Kościoła Naszego Kraśnickiego na Mszą Świętą dać łatę. Między któremi Osobami Vadia na potem założyliśmy inquantum by turbowali Aktorowie lub inni kramarze po Jarmarkach pomienionego Józefa Okrasińskiego na takowego założyliśmy Grzywien Nro 15 nieodpuszczonych co pokornie upraszając we wszystkich Miastach y Miasteczkach lub też odpustach aby na każdym mieyscu mogli pacifice swoie towary przedawać co iest do Ninieyszych zapisano y wydano.\n"
            "Actum Crasnicy Feria 6ta ipso Festo Sancti Joannis Nepomuceni Confessoris 1732 Ano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 619,
        "plik": "35_40_0_1_26_619_2063672.jpg",
        "pagina": "fol. 302v (302v)",
        "rok": 1732,
        "kategoria": "Dylacja / Dekret",
        "osoby_i_podmioty": "Jakub Trojczak [Trojczak]; Andrzej Pcionek [Pcionek]; Szymon Tokarski [Tokarski]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Marcinowa Cwiekowa [Cwieka]; Jan Barankowicz [Barankowicz]",
        "opis_pozycji": "Dylacja Jakuba Trojczaka przeciw Andrzejowi Pcionkowi (ugoda przez dwóch ludzi); dekret Szymona Tokarskiego przeciw Kazimierzowi Pilaszkiewiczowi i żonie o publiczne zadanie złodziejstwa (2 grzywny, 2 dni więzienia i przeprosiny w domu przez godnych ludzi); dylacja Marcinowej Cwiekowej przeciw Janowi Barankowiczowi o zadanie złodziejstwa i kurewstwa.",
        "kwoty_podatki": "2 grzywny",
        "transkrypcja": (
            "Sub Eodem Actu 302v\n"
            "W sprawie y Akcyi między Ucciwym Jakubem Troyczakiem Aktorem a Pozwanym Ucciwym Andrzeiem Pcionkiem ato ratione między niemi różnych okazyi Sąd onychże spuszcza na komplanacyą aby sobie wzięli po dwóch ludzi y między sobą finalną zgodę uczynili a inquantum by zaś ta sprawa do skutku nieprzyszła to się znowu powtórnie w Sądzie agitować będzie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Szymonem Tokarskim Aktorem a Pozwanym P. Kazimierzem Pilaszkiewiczem y Małżonką Jego ato ratione zadania złodzieystwa Aktorowi y innemi słowy zbesztania publice przy ludziach iako się z Inkwizycyi pokazało a do tego że Aktor żadney okazyi niedał Małżonce pozwanego Sąd Ninieyszy Sprawy między stronami zważywszy y Inkwizycyi przesłuchawszy nakazuie aby pozwany za swą Małżonkę co Jey wstrzymywać nie umie Więc takową winę ma odnieść naprzód ma dać Grzywien dwie per medium parti et Judicio y więzienia dwa dni siedzieć za taką z którego niewyidzie aż uspokoi iako Urząd tak y stronę po wyjściu zaś z więzienia aby deprekacyą godnemi ludźmi w Domu Ich uczynili Aktorom a na potem aby spokoynie między sobą się niewadzili pod Grzywnami ciężkiemi.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwą Marcinową Cwiekową Aktorką a Pozwanym Sław. Janem Barankowiczem ato ratione zadania złodzieystwa zadana y kurewstwa Aktorce w tey sprawie daie się dylacyi do tygodnia do piątku blisko przyszłego aby strony obiedwie świadków stawiły..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 620,
        "plik": "35_40_0_1_26_620_2063603.jpg",
        "pagina": "fol. 303r (303)",
        "rok": 1732,
        "kategoria": "Dekret / Intromisja",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Regina Tenorowiczówna [Tenorowicz?]; Herszek Eliaszowicz [Herszek Eliaszowicz]; Basia Lewkowiczówna [Lewkowicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Wilczyński [Wilczyński]; Szymon Frankiewicz [Frankiewicz]; Szymon Marszałek [Marszałek]; Franciszek Wilczyński [Wilczyński]; Andrzej Sadowski [Sadowski]; Jan Ślusarczyk [Ślusarczyk]",
        "opis_pozycji": "Dokończenie dylacji z poprzedniej karty; dekret Stanisława Relianka przeciw Wojciechowi Jardzykowi o szkodę w życie (zwrot 30 snopów żyta z wizji oraz 2 grzywny za niedopilnowanie bydła); intromisja ogródka Pańskiego przy murze ku sadzawce miejskiej sprzedanego przez sukcesorkę Reginę Tenorowiczównę [?] Herszkowi Eliaszowiczowi i Basi Lewkowiczównie za 15 zł (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Adam Wilczyński, Szymon Frankiewicz, Szymon Marszałek, ławnik Franciszek Wilczyński, pisarz Andrzej Sadowski, woźny Jan Ślusarczyk).",
        "kwoty_podatki": "30 snopów; 2 grzywny; 15 zł",
        "transkrypcja": (
            "303\n"
            "...iako y kurewstwa.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Reliankiem Aktorem a Pozwanym Ucciwym Woyciechem Jardzykiem ato ratione szkody w życie poczynioney którą szkodę uznali z Urzędu deputowani iako są wyżey wyrażeni strony szkody w tym życie uznali snopów Nro 30 które żyto powinien pozwany oddać bez żadnego prawa y turbacyi pod grzywnami da Bóg zdrowego ratione zaś zadania sobie złodzieystwa daie się dyllacyi do Piątku blisko przyszłego aby strony świadków obiedwie stawiły na Pozwanego zaś Sąd zakłada Grzywny nieodpuszczonych dwie za to że będąc Gospodarzem zamiast przestrzegania szkody samże będąc przy bydle y szkodę uczynił które Grzywny maią się dostać per medium parti et Judicio y na więzienie ma iść póki tych 2 grzywnach nie uspokoi.\n"
            "Sub Eodem Actu.\n"
            "Intromissya ogródka nazwanego Pańskiego przy Murze leżącego blisko Furtki ku sadzawce Mieyskiey idącey przedała ten ogródek iako Sukcessorka Ucciwa Regina Tenorowiczówna Niew: Herckowi Eliaszowiczowi y Basi Lewkowiczownie Małżonkom za Summę złotych Nro 15 y z kosztami na którey Intromissyi byli Sław: Mężowie Wawrzyniec Pilaszkiewicz Wóyt Kras:, Adam Wilczyński, Szymon Frankiewicz, Szymon Marszałek B. K., Franciszek Wilczyński Ław:, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jana Ślusarczyka Woźnego Mieyskiego pod Zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 621,
        "plik": "35_40_0_1_26_621_2064279.jpg",
        "pagina": "fol. 303v (303v)",
        "rok": 1732,
        "kategoria": "Dylacja / Nadanie",
        "osoby_i_podmioty": "Marcin Walaguski [Walaguski?]; Jan Barankowicz [Barankowicz]; Marcinowa Cwiekowa [Cwieka]; Icek Jarosławski [Icek Jarosławski]; Icek Mendlowicz [Icek Mendlowicz]; Hodyca Jarosławska [Hodyca Jarosławska?]; Michał Posoniak [Posoniak]",
        "opis_pozycji": "Dylacja (poniedziałek po Wniebowstąpieniu Pańskim 1732) Marcina Walaguskiego [?] mieszczanina urzędowskiego przeciw Janowi Barankowiczowi o pomówienie Marcinowej Cwiekowej o romans w stodole; nadanie wieczyste przez urząd dawnej winiarni za furtką przy łaźni żydowskiej po zmarłym Icku Jarosławskim («w księgach miejskich wieczystych kilku niemogło wynaleźć») na rzecz Icka Mendlowicza i Hodycy Jarosławskiej [?] z obowiązkiem płacenia po 20 gr widerkaufu do Michała Posoniaka.",
        "kwoty_podatki": "20 gr",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da post Festum Ascensionis Domini 1732. 303v\n"
            "W sprawie y Akcyi między Sław. Marcinem Walaguskim Mieszczaninem Urzędowskim Aktorem a Pozwanym Sław. Janem Barankowiczem ato ratione zadania kurewstwa U. Mar. Cwiekowey że iakoby Aktor miał mieć sprawę z oną w stodole pozwanego w tey sprawie iako iest wyżey w Akcie dylacya do piątku blisko przyszłego dana aby tak Aktor stawał swey sławy się upominaiąc takie pozwani bez żadnego pozwu tudzież U. Marcinowa aby świadków stawiła na zeznanie na Gospodzie.\n"
            "Sub Eodem Actu.\n"
            "Będąc z dawna Winiarnia Nieb: Icka Jarosławskiego za Furtką przy Łaźni Żydowskiey leżąca na którą winiarnię będąc od tychże w księgach Sukcessorowie pomienionego Icka żadnego dokumentu do Roku teraznieyszego niepokazali od kogo kupili y iakim sposobem ma winiarnię. Co Urząd szukał w Księgach Mieyskich wieczystych kilku niemógł wynaleźć. Więc teraz tenże kawałek puszcza Urząd Niewiernemu Ickowi Mendlowiczowi y Hodyce Jarosławskiey jego Córce y Ich Sukcessorom Czasy Wiecznemi z którego kawałka będą powinni pomienieni płacić per medium z Michałem Posoniakiem po gr Nro 20 Widerkaufu do którego placu żaden z Sukcessorów Icków Jarosławskich interessować się nie powinien będzie gdyż na to nic niespondowali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 622,
        "plik": "35_40_0_1_26_622_2064323.jpg",
        "pagina": "fol. 304r (304)",
        "rok": 1732,
        "kategoria": "Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Niewierna Maryanka [Maryanka]; Marcin Chudzik [Chudzik]; Pinkwas [Pinkwas]; Stanisław Wilk [Wilk]; Maryasz Struga [Struga]; Jan Małborski [Małborski]; Matyjasz Koszykowicz [Koszykowicz]",
        "opis_pozycji": "Skarga (piątek po Wniebowstąpieniu Pańskim 1732) Niewiernej Maryanki o zaginiony słód we młynie podmiejskim przy winiarzu Marcinie Chudziku; protestacja i inkwizycja z instancji Pinkwasa przeciw Stanisławowi Wilkowi młynarzowi podmiejskiemu o 2 spusty gorzałki i rzucenie się z siekierą (zeznanie 1. świadka Maryasza Strugi o pracy pasierba młynarza Marcina i pożyczeniu słodu Janowi Małborskiemu i Matyjaszowi Koszykowiczowi).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Ascensionis Domini 1732 Ano. 304\n"
            "Na Affektacyą Niewierney Maryanki która wnosiła skargę że iey zginęło ćw: słodu we młynie podmieyskim co winiarz iey imieniem nazwany Marcin Chudzik Sub Juramento pectorali iako zginął ten słód gdyż musiał do Przydeczka dosypować.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Niew. Pana Pinkwasa iest protestacya zapisana iż Ucciwy Stanisław Wilk Młynarz pod Mieyski wykupit w winiarni Jey spustów Gorzałki dwa na co świadectwo pomieniony protestant ma. Tenże protestant iterum protestował się co Młynarz mówił winiarzowi aby kamień na ten pożycz na kuszę, chciał Młynarz aby ludzkiego zboża kamień odmełł co Winiarz niechciał dać zboża ludzkiego a Młynarz słowy nieucciwemi Jego zbeształ y siekierę porwawszy chciał rozciąć y gonił za nim z siekierą.\n"
            "1mus Testis Ucciwy Maryasz Struga Sub Juramento pectorali hæc Formalia recognovit Iż Ucciwy Stanisław że... się dwa spusty gorzałki wyrobił w teyże winiarni... ia niewiem z kąd wziął pięć ćw: słodu... ia Jemu Szóstey pożyczył na wieczne nie oddanie. Tenże ratował się drugiego winiarza... wysypował Swiadkowi szkoda w tym była y musiał swą pracą y za Arendarzowi Pinkwasowi będąc u niego Winiarzem nagradzać.\n"
            "Tenże Testis Ternio zeznał że Syn Młynarki starszy Marcin pasierb Młynarzów Męki przedał ćw: 2 iednę Janowi Małborskiemu drugą ćw: Matyjaszowi Koszykowi Trzecią ćw: pożyczył sobie worka niewiem gdzie gdyż Ja onemu pożyczyć niechciałem tom widział Męki różne zboża zmieloną..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 623,
        "plik": "35_40_0_1_26_623_2063536.jpg",
        "pagina": "fol. 304v (304v)",
        "rok": 1732,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Maryasz Struga [Struga]; Marcin Goliński [Goliński]; Jan Rodzonek [Rodzonek]; Wojciech Jardzyk [Jardzyk]; Regina [Regina]; Abramek [Abramek]; Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Marcinowa Wardężyna [Wardęga]",
        "opis_pozycji": "Dokończenie zeznania Maryasza Strugi; inkwizycja z instancji pisarza urzędowskiego Marcina Golińskiego w sprawie zabłąkanego wołu ze stada Pana Wojewody Kijowskiego: zeznania 1. świadka Jana Rodzonka (o nocnym zagnaniu wołu z Wojciechem Jardzykiem i siostrą Reginą do chlewa i sprzedaży Żydowi Abramkowi), 2. świadka Stanisława Relianka (o 2 bitych talarach danych Golińskiemu), 3. świadka Marcina Kępy (o 2 bitych talarach dla Golińskiego i zakazie wobec Marcinowej Wardężyny).",
        "kwoty_podatki": "2 bite talary",
        "transkrypcja": (
            "304v\n"
            "...co z chował tenże pasierb który mękę pokazał mi... y niewiem komu ją przedał.\n"
            "Sub Eodem Actu.\n"
            "Na Affektacyą Sław. Marcina Golińskiego Pisarza Urzędowskiego wysłuchana iest Inkwizycya oraz z Uczynioną Manifestacyą ato ratione Wołu który się zabłąkał przeganiając stado J.W. Imci Pana Woiewody Kijowskiego.\n"
            "1mus Testis U. Jan Rodzonek to zeznał że... swoich pobiegłszy y nocował u tegoż świadka y te słowa mówiła przed nim w domu Jego że Siostra Regina zacięła Wołu między ścięgnia zagnata y wepchnęła do chlewa tego wołu trzymali przez dwie nocy w chlewie y na trzecią noc przedali Żydowi Abramkowi.\n"
            "2dus Testis U. Stanisław Relianek hæc Formalia recognovit że ia słysząc od Rodzonka że wół... w pożarłem aby chabanie... na skrzywdzie... poszedłszy do Rodzonka... że ty nie stoisz o swą sławę na takową publikę od... że ci zadaie kradziestwo Wołu Chabańskiego na to mi za... nic nieodpowiedział tylko niechay szuka co zaś strony... że iakoby dał Panu Golińskiemu dwa bite talery... za to aby go niewydawał że iakoby ukradł wołu tom słyszał od U. Marcina Kępy że ia słyszałem od pewnego człowieka na toms gotow przysiądz iako prawda iest gdyż na to swe woły y dobre a do tego młode przedał.\n"
            "Sub Eodem Actu.\n"
            "3tius Testis Ucciwy Marcin Kępa Sub Juramento zeznał żem słyszał od Jana Rodzonka iako dał dwa bite talary Marcinowi Golińskiemu któremu gębę zatkał aby strony Wołu nic niemówił także y Wardężynie Marcinowey gębę zatkał aby na niego nie... te słowa mówiła przed Reliankiem którem zeznał młynarzowi y to zeznał że te słowa w domu moim słyszał od Rodzonka."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 624,
        "plik": "35_40_0_1_26_624_2064178.jpg",
        "pagina": "fol. 305r (305)",
        "rok": 1732,
        "kategoria": "Manifestacja / Dekret / Inkwizycja",
        "osoby_i_podmioty": "Marcin Goliński [Goliński]; Jan Barankowicz [Barankowicz]; Jan Chordejowski [Chordejowski]; Matyjasz Struga [Struga]; Marcin Cwieka [Cwieka]; Michał Grymuza [Grymuza]; Stanisław Kidacki [Kidacki]; Marcinowa Cwiekowa [Cwieka]; Janowa Barankowiczowa [Barankowicz]; Kazimierz Barankowicz [Barankowicz]",
        "opis_pozycji": "Manifestacja Marcina Golińskiego przeciw Janowi Barankowiczowi o zniewagi i niestawienie świadków; dekret Jana Chordejowskiego przeciw Matyjaszowi Strudze o zniewagę żony w gospodzie i uderzenie w gębę (przeprosiny dwoma ludźmi godnymi w domu, wadium 6 grzywien i więzienie); inkwizycja z instancji Marcina Cwieki i małżonki — zeznania 1. świadka Michała Grymuzy i 2. świadka Stanisława Kidackiego o kłótni Marcinowej Cwiekowej z Janową Barankowiczową o dług Kazimierza Barankowicza i kopiec w stodole.",
        "kwoty_podatki": "6 grzywien",
        "transkrypcja": (
            "Sub Eodem Actu 305\n"
            "Przed tymże Urzędem Osobiście się manifestował przeciw Sław. Marcin Goliński solennie się manifestował przeciw Sław. Janowi Barankowiczowi który zadawszy manifestantowi nie ucciwe słowa y będy iako przypozwany między któremi stanęła dyllacya na dzień dzisieyszy aby świadectwo na to co zadał Manifestantowi pokazał świadków y sam niestangł ale w drogę poiechał.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sław. Janem Chordeiowskim Aktorem a Pozwanym Ucc: Matyjaszem Strugą ato ratione powadzenia się między sobą że Aktorową Małżonkę na Gospodzie wołał publice na pozwanego złodzieystwo za którą publikę pozwany uderzył w gębę. Sąd Ninieyszy Sprawy między stronami zważywszy nakazuie aby Pozwany dwiema ludźmi godnemi w domu dwiema przeprosił y koszta prawne wrócił Vadia na potem między stronami któraby strona stronie okazyą dać miała albo cokolwiek wymyślać winien dać Grzywien Nro 6 per medium parti et Judicio y więzienia... siedzieć.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą U: Marcina Cwieki y Jego Małżonki wysłuchana iest Inkwizycya:\n"
            "1mus Testis Sław. Michał Grymuza to zeznał że tego niepamiętam tylko co się wadzili między sobą tom słyszał ale niewiem o co.\n"
            "2dus Testis Sław. Stanisław Kidacki hæc Formalia recognovit żem słyszał co się powadziły Marcinowa Cwiekowa z Janową Barankowiczową strony długu co winien Barankowiczowie Cwiekowey co Barankowicz tak powiedział Jey że ci ten dług..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 625,
        "plik": "35_40_0_1_26_625_2063717.jpg",
        "pagina": "fol. 305v (305v)",
        "rok": 1732,
        "kategoria": "Inkwizycja / Wizja / Intromisja",
        "osoby_i_podmioty": "Stanisław Kidacki [Kidacki]; Marcinowa Cwiekowa [Cwieka]; Jan Barankowicz [Barankowicz]; Kazimierz Barankowicz [Barankowicz]; Marcin Goliński [Goliński]; Antoni Wilgocki [Wilgocki]; Szymon Wiatrek [Wiatrek]; Łukasz Wójcik [Wójcik]; Paweł [Paweł]; Tomasz Celej [Celej]; Eliasz Moszkowicz [Eliasz Moszkowicz]; Chana Ickówna [Ickówna?]; Izrael Rossynowicz [Izrael Rossynowicz?]; Sara Majerówna [Majer]; Chaim Ickowicz [Chaim Ickowicz]; Samuel Wierzbowski [Wierzbowski]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Wilczyński [Wilczyński]; Benedykt Świątkowski [Świątkowski]",
        "opis_pozycji": "Dokończenie zeznania Stanisława Kidackiego (udział Marcina Golińskiego i kłótnia w stodole) oraz zeznanie Antoniego Wilgockiego; wizja szkody w życie (poniedziałek przed Zielonymi Świątkami 1732) przez Szymona Wiatrka i Łukasza Wójcika (36 snopów u Tomasza Celeja); intromisja domu Eliasza Moszkowicza i Chany Ickówny kupionego od Izraela Rossynowicza [?] i Sary Majerówny za 240 zł z przydaniem kawałka placu między domem Chaima Ickowicza z rozkazu generalnego ekonoma Ordynacji Zamojskiej Samuela Wierzbowskiego (obecni: wójt Wawrzyniec Pilaszkiewicz, Adam Wilczyński, Benedykt Świątkowski).",
        "kwoty_podatki": "36 snopów; 240 zł",
        "transkrypcja": (
            "305v\n"
            "...powinien zapłacić Kazimierz Barankowicz y w tym chałasie chciała... uderzyć Barankowiczowa Cwiekową a sam Barankowicz niedał uderzyć wsiedłszy tylko zostały na siebie kurewną ale bardziey Barankowicz na Cwiekową o złodzieystwo z łydy darmo zadawał żem twóy kopiec nalazł w stodole w zapolu w ten czas kiedy chrustem się sprawowałem a na ten czas Marcin Goliński trzymał to drzewo co matka go pięściami biła postrzegłszy co kopca niema na głowie go ostatni raz Barankowicza że z tobą w moiey stodole kurwił coś mi stodołę opaskudziła.\n"
            "2dus Testis Pan Antoni Wilgocki hæc similia recognovit.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cras: Feria 2da ante Pentecostes 1732.\n"
            "Visia Szkody poczynioney bydłem w życie którey szkody... Ucciwi Szymon Wiatrek, Łukasz Wóycik zaproszeni sąsiedzi snopów Nro 36 tey szkody narobił Paweł... Tomasza Celeia.\n"
            "Sub Eodem Actu.\n"
            "Intromissya do Domu Eliasza Moszkowicza y Chany Ickówny Małżonków który Domek kupili pomienieni Małżonkowie od Izraela Rossynowicza y Sary Majerówny Małżonków za Summę złotych Nro 240 z kosztami do tego Domu z woli Jaśnie W. Imci Pana Naszego Dziedzica Kraśnickiego tudzież rozkazu W. Imci Pana Samuela Wierzbowskiego Ekonoma Generalnego Całey Ordynacyi Zamoy: iest przydany kawałek gruntu placu między domkiem Chaima Ickowicza y iest urzędnie wymierzony obwołany y naznaczony pod Zieloną rózgą oddany na którey Intromissyi byli Sław: Mężowie Wawrzyniec Pilaszkiewicz W. K., Adam Wilczyński, Benedykt [Świątkowski]..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert len(main_data) == 625, f"Oczekiwano 625 skanów, jest {len(main_data)}"

with open("main_data_j26_part25.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j26_part25.json: łącznie 625 skanów (dodano 25 nowych).")
