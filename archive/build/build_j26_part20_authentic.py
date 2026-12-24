#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 20 (skany #476-#500) — Generator głównej bazy J26:
tworzy main_data_j26_part20.json na bazie main_data_j26_part19.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part19.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 475, f"Oczekiwano 475 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 476,
        "plik": "35_40_0_1_26_476_2063705.jpg",
        "pagina": "fol. 234r (234)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Jan Chordejowski [Chordejowski]; Jan Grabowski [Grabowski]; Antoni Nowacki [Nowacki]; Stanisław Kidaczyk [Kidaczyk]; Kazimierz Barankowicz [Barankowicz]",
        "opis_pozycji": "Inkwizycja Jana Chordejowskiego (zeznanie Jana Grabowskiego o zabraniu 7 kawałków mięsa Nowackiej oraz zeznanie Stanisława Kidaczyka w sprawie przeciw Kazimierzowi Barankowiczowi o pobicie kijem i dobycie szabli); początek wyroku w sprawie Antoniego Nowackiego z żoną przeciw Janowi Chordejowskiemu przed św. Jadwigą 1726 (zabrane mięso, szafel, siekiera na jarmarku w Bychawie, 25 wieprzków).",
        "kwoty_podatki": "2 zł; 3 zł 26 gr; 4 zł 10 gr; 5 zł; 3 zł 6 gr; 24 gr",
        "transkrypcja": (
            "234\n"
            "Sub Eodem Actu 234.\n"
            "Na instancyą Sławetnego Jana Chordejowskiego wysłuchana iest Inkwizycya:\n"
            "1mus Testis Jan Grabowski tacto pectore recognovit: Że wziął mięso Nowackiej za dług... wzięła siedem kawałków...\n"
            "Inquisitia tegoż Jana Chordejowskiego przeciw Kazimierzowi Barankowiczowi: Testis Stanisław Kidaczyk recognovit...\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 4ta ante Festum Sanctae Hedwigis 1726 Anno.\n"
            "W sprawie między Antonim Nowackim i Małżonką jego Aktorami a Pozwanym Janem Chordejowskim o zabranie mięsa, szafel, siekierę w Bychawie na jarmarku... i o 25 wieprzków..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 477,
        "plik": "35_40_0_1_26_477_2064180.jpg",
        "pagina": "fol. 234v (234v)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Antoni Nowacki [Nowacki]; Jan Chordejowski [Chordejowski]; Józef Jardzyk [Jardzyk]; Rotmistrz [Rotmistrz]; Michał Grządka [Grządka]; Paweł Tokarczyk [Tokarczyk]; Stanisław Relianek [Relianek]",
        "opis_pozycji": "Zakończenie wyroku Nowackiego z Chordejowskim (2 zł za mięso, 3 zł 26 gr kosztów prawnych, przysięga o 5 wieprzków, 2 zł za siekierę, więzienie); wyrok w sprawie Pana Rotmistrza przeciw Józefowi Jardzykowi o pobicie (2 zł grzywny, 3 dni więzienia i przeprosiny); protestacja przed św. Jadwigą 1726 Michała Grządki przeciw Pawłowi Tokarczykowi o spasienie 45 snopków tatarki końmi w polu wraz ze Stanisławem Reliankiem.",
        "kwoty_podatki": "2 zł; 3 zł 26 gr; 4 zł 10 gr; 2 zł; 24 gr",
        "transkrypcja": (
            "234v\n"
            "aby pozwany oddał zł 2 Aktorom za wzięcie... za szkodę i omieszkanie zł 3 gr 26... o pięciu wieprzków ma Aktorka przysiąc w piątek... do więzienia pójdzie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie Imci Pana Rotmistrza Aktora a Pozwanym Józefem Jardzykiem o pobicie Aktora... Sąd nakazuje aby pozwany dał zł 2 grzywien i 3 dni w więzieniu siedział i przeprosił.\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Hedwigis 1726 Anno.\n"
            "Michał Grządka solennie się protestował przeciw Pawłowi Tokarczykowi który zajął konie w tatarce Stanisława Relianka i Pawła Tokarczyka (snopków 45)..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 478,
        "plik": "35_40_0_1_26_478_2064150.jpg",
        "pagina": "fol. 235r (235)",
        "rok": 1726,
        "kategoria": "Protestacja / Obdukcja / Kontumacja",
        "osoby_i_podmioty": "Michał Grządka [Grządka]; Wojciech Cielęczyk [Cielęczyk?]; Paweł Tokarczyk [Tokarczyk]; Matyjasz Frustek [Frustek?]; Pinkwas [Pinkwas]; Marcin Kępa [Kępa]; Stanisław Zysk [Zysk]; Paweł Tokarczyk [Tokarczyk]",
        "opis_pozycji": "Zakończenie protestacji Michała Grządki (wzmianka o Wojciechu Cielęczyku i skaleczeniu siekierą przez Tokarczyka); obdukcja w dzień św. Jadwigi 1726 r. Matyjasza Frustka po pobiciu na winiarni Pinkwasa; kary za niestawiennictwo (contumacia) Pawła Tokarczyka w dniu św. Łukasza 1726 r. w sprawach Marcina Kępy i Michała Grządki.",
        "kwoty_podatki": "2 grzywny (x2)",
        "transkrypcja": (
            "235\n"
            "Wojciech [Cielęczyk?] do Pawła Tokarczyka... chciał go uderzyć siekierą...\n"
            "Actum Coram Officio Advocatiali Feria 3tia ipso Festo Sanctae Hedwigis 1726 Anno.\n"
            "Obducya razów pobicia Matyjasza Frustka... na lewej stronie... na winiarni Pinkwasowej na podwórzu...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ipso Festo Sancti Lucae 1726 Anno.\n"
            "Przypozwany na instancyą Marcina Kępy i Michała Grządki Paweł Tokarczyk contumax: poena duarum marcarum parti et Judicio."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 479,
        "plik": "35_40_0_1_26_479_2063681.jpg",
        "pagina": "fol. 235v (235v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Protestacja / Intromisja",
        "osoby_i_podmioty": "Wojciech Wardęga [Wardęga]; Jan Ciełczyk [Ciełczyk?]; Xender Eliaszowicz [Xender Eliaszowicz]; Szmul Wigdorowicz [Szmul Wigdorowicz]; Wojciech Rejek [Rejek]; Moszek Rubinek [Moszek Rubinek]; Szymon Eliaszowicz [Szymon Eliaszowicz]; Rochla Pinkwasowa [Pinkwasowa]; Berko Chayka [Berko Chayka]",
        "opis_pozycji": "Inkwizycja Wojciecha Wardęgi (zeznanie Jana Ciełczyka o omłóceniu półkorca tatarki); relacja woźnego Wojciecha Rejka o pozwie komisarza Zamku Zamojskiego dla żyda Xendra Eliaszowicza przeciw Szmulowi Wigdorowiczowi w sprawie jarmarku w Gorzkowie i terminu w Zamościu (przed Szymonem i Judą 1726); intromisja winiarni sprzedanej przez Moszka Rubinka Szymonowi Eliaszowiczowi i Rochli Pinkwasowej za zgodą Berka Chayki.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "235v\n"
            "Sub Eodem Actu 235v.\n"
            "Na instancyą Wojciecha Wardęgi wysłuchana Inkwizycya: Jan [Ciełczyk?] zeznał że tatarkę omłócili...\n"
            "Actum Coram Officio Advocatiali Feria 2da intra Festum Sanctorum Simonis et Judae 1726 Anno.\n"
            "Na instancyą Niewiernego Xendra Eliaszowicza przeciw Szmulowi Wigdorowiczowi pozew z Sądów Komisarskich Zamku Zamoyskiego przez Wojciecha Rejka Woźnego Miejskiego...\n"
            "Actum Coram Officio Advocatiali Feria 4ta intra Festum Simonis et Judae 1726 Anno.\n"
            "Intromissya Niewiernego Moszka Rubinka jego winiarni którą przedał Szymonowi Eliaszowiczowi y Rochli Pinkwasowej z wiadomością Berka Chayki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 480,
        "plik": "35_40_0_1_26_480_2064165.jpg",
        "pagina": "fol. 236r (236)",
        "rok": 1726,
        "kategoria": "Komplanacja / Dekret",
        "osoby_i_podmioty": "Szymon Eliaszowicz [Szymon Eliaszowicz]; Mikołaj Grzybek [Grzybek?]; Jan Malborski [Malborski]; Adam Potokowicz [Adam Potokowicz]; Mikołaj Okoń [Okoń]; Marcin Kępa [Kępa]; Stanisław Pyzik [Pyzik]; Wojciech Wardęga [Wardęga]; Jan Ciełczyk [Ciełczyk?]",
        "opis_pozycji": "Zakończenie intromisji Szymona Eliaszowicza; komplanacja Mikołaja Grzybka z Janem Malborskim przy Adamie Potokowiczu i Mikołaju Okoniu (wadium 10 grzywien i tydzień więzienia); początek dekretu w sprawie Marcina Kępy i Wojciecha Wardęgi przeciw Stanisławowi Pyzikowi o pobicie chłopca i spalenie 30 snopów tatarki (w tym omłócenie 20 snopów przez Wardęgę przy Janie Ciełczyku).",
        "kwoty_podatki": "10 grzywien (wadium)",
        "transkrypcja": (
            "236\n"
            "Szymona Eliaszowicza...\n"
            "Sub Eodem Actu.\n"
            "Komplanacya Uczciwego Mikołaja [Grzybka?] z Panem Janem Malborskim... przy Sławetnym Adamie Potokowiczu i Mikołaju Okoniu, vadium grzywien 10 i więzienia tydzień.\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum S. Simonis et Judae 1726 Anno.\n"
            "W sprawie między Marcinem Kępą Aktorem a Pozwanym Stanisławem Pyzikiem... Wojciech Wardęga daje akcyą o tatarkę... spalił tatarki snopów 30, omłócił snopów 20 przy Janie [Ciełczyku?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 481,
        "plik": "35_40_0_1_26_481_2063669.jpg",
        "pagina": "fol. 236v (236v)",
        "rok": 1726,
        "kategoria": "Dekret / Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Stanisław Pyzik [Pyzik]; Marcin Kępa [Kępa]; Wojciech Wardęga [Wardęga]; Andrzej Pełka [Pełka]; Adam Głowacki [Głowacki]; Kołodyński [Kołodyński?]; Józef Lwarski [Lwarski?]; Maryanna Wróblowa [Wróblowa?]; Jan Malborski [Malborski]",
        "opis_pozycji": "Zakończenie dekretu przeciw Stanisławowi Pyzikowi (zwrot kosztów i oddanie korca tatarki Wardędze, wadium 10 grzywien); obdukcje po Szymonie i Judzie 1726 r. na czele z Andrzejem Pełką, Adamem Głowackim (przecięty palec) oraz Józefem Lwarskim z miasta Ćmielowa sługą księcia wojewody krakowskiego (?) przeciw panom Kołodyńskim o pobicie w zajeździe; początek zeznań Maryanny Wróblowej o napaści szlachty na gościńcu.",
        "kwoty_podatki": "10 grzywien (wadium)",
        "transkrypcja": (
            "236v\n"
            "aby pozwany Stanisław Pyzik oddał Aktorowi według dekretu... dać korzec tatarki Wojciechowi Wardędze... vadium grzywien 10.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sanctorum Simonis et Judae 1726.\n"
            "Obducio vulnerum H. Andreae Pełka: w głowę na lewej stronie, średni palec... daje winę Panu Kołodyńskiemu [?].\n"
            "Adam Głowacki pokazał ranę na lewej ręce, także ten P. Kołodyński.\n"
            "Józef Lwarski z Miasta Ćmielowa Jaśnie Wielmożnego Imci Księcia... pokazał nos przecięty... daje winę Panom Kołodyńskim obema Braciom.\n"
            "1mus Testis Maryanna [Wróblowa?] recognovit: przyszłam do Rochli... Pani Malborska była... szlachta... bili szablami i kijami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 482,
        "plik": "35_40_0_1_26_482_2063660.jpg",
        "pagina": "fol. 237r (237)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Obdukcja / Dekret / Protestacja",
        "osoby_i_podmioty": "Antoni Słupski [Słupski]; Kołodyński [Kołodyński?]; Stanisław Kielianek [Relianek]; Maryanka Moszkowiczowa [Moszkowiczowa]; Kazimierz Stachowicz [Stachowicz]; Bochniak [Bochniak?]; Bartosz Bagayczyk [Bagayczyk?]; Simon [Simon?]",
        "opis_pozycji": "Drugie zeznanie o napaści Kołodyńskich (Antoni Słupski o zajściu w żydowskim domu i pocięciu szablą); obdukcja Stanisława Kielianka (Relianka) w pociętym żupanie i sukmanie; wyrok w sprawie wdowy Maryanki Moszkowiczowej przeciw Kazimierzowi Stachowiczowi o dług 16 zł 16 gr (przysięga w obecności Marcina Biskupa); protestacja tejże Maryanki przeciw Bochniakowi o dług 15 zł; obdukcja Bartosza Bagayczyka przed św. Marcinem 1726 przeciw Simonowi.",
        "kwoty_podatki": "16 zł 16 gr; 15 zł; 1 zł 8 gr",
        "transkrypcja": (
            "237\n"
            "2dus Testis Antoni Słupski sub Juramento recognovit: będący u Rochli Żydówki... Kołodyński młodszy przyszedłszy... porąbali...\n"
            "Stanisław Kielianek pokazał rany... żupan i sukmana biała przecięta na plecach...\n"
            "Actum Feria 5ta in Vigilia SS. Omnium proxima 1726.\n"
            "W sprawie między Niewierną Maryanką Moszkowiczową wdową a Kazimierzem Stachowiczem o dług zł 16 gr 16... przysiądz mają...\n"
            "Sub Eodem Actu.\n"
            "Niewierna Maryanka Moszkowiczowa protestowała się przeciw Bochniakowi o zł 15...\n"
            "Actum Feria 6ta ante Festum Sancti Martini 1726.\n"
            "Obducya Bartosza Bagayczyka... daje winę Simonowi [?]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 483,
        "plik": "35_40_0_1_26_483_2064232.jpg",
        "pagina": "fol. 237v (237v)",
        "rok": 1726,
        "kategoria": "Prawo miejskie / Taksacja / Inkwizycja",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Błażej Pędowski [Pędowski?]; Mikołaj Grymek [Grymek?]; Adam Zdyb [Zdyb]; Matyjasz Mazurek [Mazurek]; Jędrych Jaroszowski [Jaroszowski?]; Paweł Biegaj [Biegaj]; Jan Chordejowski [Chordejowski]; Jan Kępa [Jan Kępa]; Marcinowa Kępina [Kępina]",
        "opis_pozycji": "Wpisy przyjęcia prawa miejskiego (magdeburskiego): Błażej Pędowski i Mikołaj Grymek za burmistrzostwa Szymona Stankiewicza, Matyjasz Mazurek (30 XI 1726 za Adama Zdyba?) oraz Paweł Biegaj (19 XI 1726); taksacja z 20 XI 1726 zelana (żelaza?) i spódnicy Jaroszowskiego (16 zł i 17 zł 17 gr w ratach do 1727 r.); inkwizycja Jana Chordejowskiego (zeznanie Jana Kępy młodszego o zabraniu postronka żydówce na jarmarku w Józefowie i udziale Marcinowej Kępiny).",
        "kwoty_podatki": "16 zł; 17 zł 17 gr (3 raty po 12 gr?)",
        "transkrypcja": (
            "237v\n"
            "Sub Residentia Famati Simonis Stankiewicz Honesti Blasius [Pędowski?] et Nicolaus [Grymek?] Jus Civile susceperunt...\n"
            "Die ultima 9bris 1726 Anno Sub Residentia Famati Adami Zdyb [?] Mathias Mazurek Jus Civile suscepit...\n"
            "Dnia 20 Listopada [1726]: spódnica iest otaksowana na zł 16... w sumie zł 17 gr 17 (pierwsza rata na Wielkanoc 1727, druga na Kwiaty, trzecia na Świątki)...\n"
            "Die 19 9bris Honestus Paulus Biegaj Jus Civile suscepit...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Jana Chordejowskiego wysłuchana Inkwizycya: Jan Kępa młody recognovit: że Jan Chordejowski w tęż noc one ładował w Józefowie... postronek żydówki zginął..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 484,
        "plik": "35_40_0_1_26_484_2063570.jpg",
        "pagina": "fol. 238r (238)",
        "rok": 1726,
        "kategoria": "Kwitacja / Dekret / Dylacja",
        "osoby_i_podmioty": "Wolak [Wolak]; Matyjasz Koszykowicz [Koszykowicz]; Maryanka [Maryanka]; Jakub Trycaki [Trycaki?]; Jan Chordejowski [Chordejowski]; Marcin Cwoka [Cwoka]; Mazurek [Mazurek]; Kidaczowa [Kidaczowa]",
        "opis_pozycji": "Rozliczenie ratalne braci Wolaków ze szwagrem Matyjaszem Koszykowiczem (36 zł, po 15 zł, tatarki korzec za 5 zł, 4 zł 15 gr) po św. Andrzeju 1726; wyrok w sprawie żydówki Maryanki przeciw Jakubowi Trycakiemu o 5 zł 12 gr (nakaz przysięgi przed św. Barbarą 1726); sprawa Jana Chordejowskiego przeciw Marcinowi Cwoce i żonie o dług po Mazurku i Kidaczowej (dylacja na inkwizycję o 15 wieprzkach i krówce oraz zarzut instygatorstwa).",
        "kwoty_podatki": "36 zł; 15 zł; 5 zł; 4 zł 15 gr; 5 zł 12 gr",
        "transkrypcja": (
            "238\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sancti Andreae Apostoli 1726 Anno.\n"
            "Według dekretu winni Wolacy bracia rodzeni Uczciwemu Matyjaszowi Koszykowiczowi szwagrowi swemu złotych 36... odebrał Koszykowicz zł 15, tatarki korzec zł 5, zł 4 gr 15...\n"
            "Actum Feria 4ta ipso Festo S. Barbarae 1726 Anno.\n"
            "W sprawie między Niewierną Maryanką Aktorką a Pozwanym Jakubem Trycakim [?] o zł 5 gr 12... nakazuje aby pozwany przysiągł...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Janem Chordejowskim a Marcinem Cwoką i Małżonką jego o dług po Mazurku i Kidaczowej... dylacya na inkwizycyą."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 485,
        "plik": "35_40_0_1_26_485_2064272.jpg",
        "pagina": "fol. 238v (238v)",
        "rok": 1727,
        "kategoria": "Manifestacja / Wadium / Dekret",
        "osoby_i_podmioty": "Kazimierz Tokarczyk [Tokarczyk]; Mikołaj Nowaczek [Nowaczek]; Szymon Młynarczyk [Młynarczyk]; Katarzyna Kudrelikowa [Kudrelikowa]; Jan Janicki [Janicki]; Anna Hapaliowa [Hapaliowa]",
        "opis_pozycji": "Dokończenie dylacji Chordejowskiego z Cwoką; manifestacja przed św. Łucją 1726 Kazimierza Tokarczyka przeciw Mikołajowi Nowaczkowi o pobicie żony i nieoddanie poduszki oraz wadium 8 grzywien między nimi; wadium 4 grzywien między Szymonem Młynarczykiem a Katarzyną Kudrelikową; pierwsze akta z 1727 r. (po Oktawie Trzech Króli 1727): wyrok w sprawie podleśniczego Jana Janickiego przeciw Annie Hapaliowej o zabranie 30 snopów zboża z pola (nakaz przysięgi, że była to tylko słoma).",
        "kwoty_podatki": "8 grzywien (wadium); 4 grzywny (wadium)",
        "transkrypcja": (
            "238v\n"
            "Actum Feria 5ta ante Festum S. Luciae Anno 1726.\n"
            "Uczciwy Kazimierz Tokarczyk manifestował się przeciw Mikołajowi Nowaczkowi... małżonkę pobił... poduszki...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Kazimierza Tokarczyka wadium przeciw Mikołajowi Nowaczkowi: grzywien 8.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Szymona Młynarczyka i Katarzyny Kudrelikowej jako się ugodzili: wadium grzywien 4.\n"
            "Actum Coram Officio Advocatiali Feria 2da ipsa Octava Epiphaniae 1727 Anno.\n"
            "W sprawie między Panem Janickim Podleśniczym i Małżonką jego a Pozwaną Anną Hapalową o zboże w snopach wzięte z zapola... ma przysiąc że nie żyto było tylko słoma."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 486,
        "plik": "35_40_0_1_26_486_2064333.jpg",
        "pagina": "fol. 239r (239)",
        "rok": 1727,
        "kategoria": "Dekret / Obdukcja / Protestacja",
        "osoby_i_podmioty": "Anna Hapaliowa [Hapaliowa]; Jan Janicki [Janicki]; Wigdor Markowicz [Wigdor Markowicz]; Rabin Opolski [Rabin Opolski]; Majer Moszkowicz [Majer Moszkowicz]",
        "opis_pozycji": "Zakończenie wyroku Anny Hapaliowej (3 dni więzienia, 2 grzywny, przeprosiny); obdukcja zranionego bezimiennego młodzieńca (we wtorek); protestacja po św. Agnieszce 1727 r. żyda Wigdora Markowicza starszego lubelskiego i obywatela kraśnickiego przeciw Józefowi Rabinowi Opolskiemu o podarcie kwitu na 50 czerwonych złotych z asygnacji wojewody lubelskiego i wrzucenie go w ogień (podpis hebrajski / łaciński Majera Moszkowicza).",
        "kwoty_podatki": "2 grzywny; 50 czerwonych złotych",
        "transkrypcja": (
            "239\n"
            "pozwana w przyszłą środę odprzysięże się... za nieposłuszeństwo... ma pójść na więzienie 3 dni i grzywien ma dać dwie...\n"
            "Actum Coram Officio Composito Feria 3tia: Obducio vulnerum...\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum San. Agnetis 1727 Anno.\n"
            "Przed tymże Urzędem stanąwszy Niewierny Wigdor Markowicz Obywatel Kraśnicki Starszy Lubelski solennie się protestował przeciw Józefowi Rabinowi Opolskiemu, "
            "że oddawszy pomienionemu Rabinowi w Bełżycach za asygnacyą Jaśnie Wielmożnego Pana Wojewody Lubelskiego czerwonych złotych 50... tenże Rabin przyjachawszy do Kraśnika... kartę porwał i w ogień wrzucił.\n"
            "Majer Moszkowicz."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 487,
        "plik": "35_40_0_1_26_487_2063553.jpg",
        "pagina": "fol. 239v (239v)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Lachman Słomowicz [Lachman Słomowicz]; Jan Sępiak [Sępiak?]; Paweł Mazur [Mazurek]; Jan Cwoka [Cwoka]; Leybuś [Laybuś]; Matyjasz Mazurek [Mazurek]",
        "opis_pozycji": "Inkwizycja Lachmana Słomowicza i żony (zeznanie Jana Sępiaka o długu zmarłego Pawła Mazura z aresztu przy Janie Cwoce: 15 gr Leybusiowi i 6 zł 15 gr Lachmanowi); wyrok w sprawie Lachmana Słomowicza przeciw Matyjaszowi Mazurkowi o dług 6 zł 15 gr po zmarłym ojcu (spłata w 3 ratach: Gromniczna 2 zł 15 gr, Śródpoście 2 zł, Kwiaty 2 zł; w razie niewypłacalności więzienie).",
        "kwoty_podatki": "15 gr; 6 zł 15 gr (3 raty: 2 zł 15 gr + 2 zł + 2 zł)",
        "transkrypcja": (
            "239v\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Lachmana Słomowicza i Małżonki jego wysłuchana Inkwizycya:\n"
            "1mus Testis Jan [Sępiak?] recognovit: Na ten czas gdy był Nieb. Paweł Mazur w areszcie za swój uczynek, iam był z Janem Cwoką na warcie... zeznał iż winien Leybusiowi gr 15, Lachmanowi zł 6 gr 15...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Lachmanem Słomowiczem a Matyjaszem Mazurkiem o dług zł 6 gr 15 po nieboszczyku ojcu pozwanego... "
            "Sąd nakazuje aby oddał na raty trzy: pierwsza po NMP Gromnicznej zł 2 gr 15, druga na Śródpoście zł 2, trzecia na Kwiaty zł 2..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 488,
        "plik": "35_40_0_1_26_488_2063529.jpg",
        "pagina": "fol. 240r (240)",
        "rok": 1727,
        "kategoria": "Dylacja / Inkwizycja / Protestacja",
        "osoby_i_podmioty": "Wojciechowa Kaszyna [Kaszyna?]; Marcin Koza [Marcin Koza]; Berek Chayka [Berko Chayka]; Wojciech Bernacki [Bernacki]; Franek Prędota [Prędota]",
        "opis_pozycji": "Dylacja w sprawie Wojciechowej Kaszyny przeciw Marcinowi Kozie o porwanie czapki i pobicie (w wigilię Oczyszczenia NMP 1727); inkwizycja i protestacja po św. Walentym 1727 żyda Berka Chayki przeciw furmanowi Frankowi Prędocie z Turowa (lub Sułkowa) z zeznaniem Wojciecha Bernackiego o umowie na przewóz towaru do Wrocławia po 9 zł od cetnara oraz szkodzie w łańcuchu i owsie (23 zł, 7 zł 15 gr, 6 zł).",
        "kwoty_podatki": "9 zł/cetnar; 23 zł; 7 zł 15 gr; 6 zł; 90 zł (dawne rachunki)",
        "transkrypcja": (
            "240\n"
            "Actum Die Sabbathi in Vigilia Purificationis B.M.V. Anno 1727.\n"
            "W sprawie między Wojciechową [Kaszyną?] Aktorką a Pozwanym Marcinem Kozą o czapkę... daje się dylacya...\n"
            "Actum Coram Officio Advocatiali Feria 5ta ante Festum Sancti Valentini 1727.\n"
            "Na instancyą Niewiernego Berka Chayki wysłuchana Inkwizycya: Wojciech Bernacki recognovit: iak się zgodził Berek Chayka z Frankiem Prędotą furmanem z Kraśnika do Wrocławia na furę od cetnara po zł 9...\n"
            "Sub Eodem Actu.\n"
            "Berek Chayka solennie się protestował przeciw Frankowi Prędocie furmanowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 489,
        "plik": "35_40_0_1_26_489_2064302.jpg",
        "pagina": "fol. 240r (dublet mikrofilmowy)",
        "rok": 1727,
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Wojciechowa Kaszyna [Kaszyna?]; Marcin Koza [Marcin Koza]; Berek Chayka [Berko Chayka]; Wojciech Bernacki [Bernacki]; Franek Prędota [Prędota]",
        "opis_pozycji": "Dublet mikrofilmowy klatki poprzedniej (fol. 240r): te same zapisy dylacji Wojciechowej Kaszyny oraz inkwizycji i protestacji Berka Chayki przeciw furmanowi Frankowi Prędocie.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Dublet mikrofilmowy klatki poprzedniej (fol. 240r).\n"
            "Powtórne zdjęcie karty 240r z dylacją Wojciechowej Kaszyny i protestacją żyda Berka Chayki przeciw furmanowi Frankowi Prędocie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 490,
        "plik": "35_40_0_1_26_490_2064284.jpg",
        "pagina": "fol. 240v (240v)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Dekret / Taksacja / Protestacja",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Walenty Prędota [Prędota]; Grzegorz Pelicowski [Pelicowski?]; Bartosz Rycierz [Rycierz?]; Matyjasz Zagoyski [Zagoyski]; Szapsa Lewkowicz [Szapsa Lewkowicz]; Herszko Wargat [Wargat?]; Berek Ratuszny [Berek Ratuszny]",
        "opis_pozycji": "Dokończenie protestacji Chayki (wzmianka o prezydencie Szymonie Stankiewiczu i zeznanie Walentego Prędoty); wyrok po św. Kazimierzu 1727 w sprawie Grzegorza Pelicowskiego przeciw Bartoszowi Rycierzowi o oskarżenie młodego indyka (24 gr); taksacja zastawionej odzieży Matyjasza Zagoyskiego u Szapsy Lewkowicza (spódnica kitajkowa 16 zł, sznurówka 2 zł, podwikła 2 zł 6 gr, rękawek 1 zł 25 gr — suma 22 zł 1 gr) przez Szymona Stankiewicza i Herszka Wargata; początek protestacji Berka Ratusznego w wigilię Zwiastowania NMP 1727.",
        "kwoty_podatki": "24 gr; 6 grzywien; taksa odzieży: 22 zł 1 gr (16 + 2 + 2/6 + 1/25)",
        "transkrypcja": (
            "240v\n"
            "Sławetnym Szymonem Stankiewiczem Prezydentem... 2dus Testis Walenty Prędota similia recognovit.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum S. Casimiri 1727 Anno.\n"
            "W sprawie Grzegorza [Pelicowskiego?] Aktora przeciw Bartoszowi [Rycierzowi?] o indyka młodego... aby pozwany dał Aktorowi gr 24...\n"
            "Actum Coram Officio Advocatiali Feria 5ta post Festum Sancti Josephi 1727 Anno.\n"
            "Taxa spódnicy kitajkowej zielonej która jest oszacowana zł 16, sznurówka zł 2, podwikła zł 2 gr 6, rękawek zł 1 gr 25, co uczyni summy zł 22 gr 1, te rzeczy są Matyjasza Zagoyskiego zastawione u Szapsy Lewkowicza... Szymon Stankiewicz, Herszko Wargat [?].\n"
            "Actum in Vigilia Annuntiationis B.M.V. 1727: Berek Ratuszny solennie się protestował..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 491,
        "plik": "35_40_0_1_26_491_2063604.jpg",
        "pagina": "fol. 241r (241)",
        "rok": 1727,
        "kategoria": "Protestacja / Dekret / Inkwizycja",
        "osoby_i_podmioty": "Berek Ratuszny [Berek Ratuszny]; Chaimowa [Chaimowa]; Matyjasz Zagoyski [Zagoyski]; Stanisław Wiatrek [Wiatr]; Wojciechowa Kozina [Kozina]; Szymon Wiatrek [Wiatr]; Zoruch [Zoruch]; Jan Wiącek [Wiącek]",
        "opis_pozycji": "Zakończenie protestacji Berka Ratusznego o sprzedaż naczyń żydowskich dla prowentu ratusznego; wyrok po Zwiastowaniu NMP 1727 w sprawie Chaimowej przeciw Matyjaszowi Zagoyskiemu o nieoprawioną siekierę i porwanie się do niej (zwrot 3 gr + 16 gr oraz więzienie); inkwizycja Stanisława Wiatrka przeciw Wojciechowej Kozinie (zeznanie Szymona Wiatrka o pożyczonych 40 zł u Zorucha i kupnie chałupy od Jana Wiącka za 30 zł przed śmiercią brata).",
        "kwoty_podatki": "3 gr; 13 gr; 16 gr; 40 zł; 30 zł",
        "transkrypcja": (
            "241\n"
            "naczynia zakupionych żydowskich wielkosocne w ratuszu sprzedawać dla prowentu ratusznego...\n"
            "Actum Coram Officio Composito Feria 4ta post Festum Annuntiationis B.M.V. 1727.\n"
            "W sprawie między Niewierną Chaimową Aktorką a Pozwanym Matyjaszem Zagoyskim o siekierę... aby pozwany gr 16 oddał i na więzienie poszedł.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Annuntiationis B.M.V. 1727 Anno.\n"
            "Na instancyą Uczciwego Stanisława Wiatrka... przeciw Wojciechowej Kozinie:\n"
            "1mus Testis Szymon Wiatrek recognovit: że w domu Zorucha odliczył mu zł 40... brat nieboszczyk kupował chałupę od Jana Wiącka za zł 30..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 492,
        "plik": "35_40_0_1_26_492_2063532.jpg",
        "pagina": "fol. 241v (241v)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Paweł Wiatrek [Wiatr]; Zoruch [Zoruch]; Boruch [Boruch]; Benedykt Strzałkowski [Strzałkowski]; Kazimierz Kępa [Kępa]",
        "opis_pozycji": "Drugie zeznanie w sprawie Wiatrków (Paweł Wiatrek o zamordowaniu w drodze do Wrocławia brata i syna Borucha oraz zatrzymaniu 40 zł przy Zoruchu); wyrok w sprawie Benedykta Strzałkowicza przeciw Kazimierzowi Kępie o kradzież ze stodoły 3,5 ćwierci jęczmienia i 18 snopów słomy owsianej (zwrot zboża, a za kradzież wspólną z ojcem chłosta postronkami pod pręgierzem na rynku).",
        "kwoty_podatki": "40 zł (zatrzymane u Zorucha); chłosta postronkami pod pręgierzem",
        "transkrypcja": (
            "241v\n"
            "2dus Testis Paweł Wiatrek sub Juramento recognovit: że odliczał Zoruchowi... w drodze zabito i syna Boruchowego... złotych 40 zatrzymane są przy Zoruchowej...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Panem Benedyktem Strzałkowskim Aktorem a Pozwanym Kazimierzem Kępą o kradzież w stodole jęczmienia ćwierci półczwartej i słomy owsianej snopów 18... "
            "Sąd nakazuje aby za ten jęczmień i snopów 18 oddano było Aktorowi... za złodziejstwo zaś które popełnił z ojcem swym... ma wziąć postronków pod pręgą pośrodku rynku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 493,
        "plik": "35_40_0_1_26_493_2064327.jpg",
        "pagina": "fol. 242r (242)",
        "rok": 1727,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Maryanka [Maryanka]; Jan Łodzonek [Łodzonek]; Jan Jarzyński [Jarzyński?]; Antoni Latosiewicz [Latosiewicz?]; Matyjasz Zagoyski [Zagoyski]; Kuźmin Latosiewicz [Latosiewicz?]; Jakub Latosiewicz [Latosiewicz?]; Stanisław Kidacz [Kidacz]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Maryasz Kidacz [Kidacz]; Marcin Kępa [Kępa]",
        "opis_pozycji": "Wyrok po Niedzieli Judica 1727 r. w sprawie żydówki Maryanki przeciw Janowi Łodzonkowi o dług 3 zł 14 gr za ćwierć jęczmienia (zwrot na św. Wojciecha); obszerny wyrok po Wielkanocy 1727 r. w sprawie młodzieńca Jana Jarzyńskiego i Antoniego Latosiewicza przeciw Matyjaszowi Zagoyskiemu o chałupę i ogród po rodzicach (zapis 30 zł, reparacje 10 zł i 26 zł + 8 zł = 70 zł, taksacja przez ławników Wojciecha Tokarza i Jakuba Zyska oraz cieślów Maryasza Kidacza i Marcina Kępę).",
        "kwoty_podatki": "3 zł 14 gr; 30 zł; 10 zł; 26 zł; 8 zł (razem 70 zł)",
        "transkrypcja": (
            "242\n"
            "Actum Coram Officio Advocatiali Feria 2da post Dominicam Judica Anno 1727.\n"
            "W sprawie między Niewierną Maryanką Aktorką a Pozwanym Janem Łodzonkiem o dług złotych 3 gr 14 i ćwierć jęczmienia... na św. Wojciecha oddać ma.\n"
            "Actum Coram Officio Composito Feria 6ta post Festa Solennia Paschae 1727 Anno.\n"
            "W sprawie między Janem Jarzyńskim [?] młodzieńcem i Antonim Latosiewiczem Aktorami a Pozwanym Matyjaszem Zagoyskim o chałupę i ogród... "
            "Sąd po taksacyi przez dwóch ławników Wojciecha Tokarza, Jakuba Zyska y dwóch cieślów Maryasza Kidacza y Marcina Kępy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 494,
        "plik": "35_40_0_1_26_494_2063712.jpg",
        "pagina": "fol. 242v (242v)",
        "rok": 1727,
        "kategoria": "Dekret / Taksa targowa / Inkwizycja / Intromisja",
        "osoby_i_podmioty": "Matyjasz Zagoyski [Zagoyski]; Jan Jarzyński [Jarzyński?]; Augustyn Piotrowczyk [Piotrowczyk]; Wawrzyniec Borosikowski [Borosikowski?]; Jan Jasiewicz [Jasiewicz?]; Kazimierz Stachowicz [Stachowicz]; Jan Grymuza [Grymuza]; Wojciech Lorenc [Lorenc?]; Ewa Więckowska [Więckowska]",
        "opis_pozycji": "Zakończenie wyroku o chałupę Jarzyńskiego (komórka i sień oszacowane na 35 zł, wyprowadzka Zagoyskiego w 2 tygodnie); oficjalna taksa śródpostnego targu zbóż (pszenica ozima 15 zł, jara 12 zł, żyto 10 zł, jęczmień i tatarka 6 zł 15 gr, owies 3 zł 15 gr, groch 4 zł/ćwierć); inkwizycja Augustyna Piotrowczyka (zeznanie Wawrzyńca Borosikowskiego o 3 ćwierciach żyta Jana Jasiewicza po 13 zł 10 gr/korzec); początek intromisji chałupki za Bramą Krakowską ku kościółkowi Loretańskiemu sprzedanej przez Kazimierza Stachowicza i Jana Grymuzę Wojciechowi Lorencowi i Ewie Więckowskiej.",
        "kwoty_podatki": "35 zł; 10 zł; ceny targowe zbóż (15 zł / 12 zł / 10 zł / 6 zł 15 gr / 3 zł 15 gr / 4 zł); żyto po 13 zł 10 gr",
        "transkrypcja": (
            "242v\n"
            "taksacyą szacowali sieni, izby i komorę na zł 35... Matyjasz Zagoyski ma się wyprowadzić za dwie niedziele...\n"
            "Taxa Śródpostnego Targu na różne zboża: Pszenica ozima po zł 15; Pszenica jara po zł 12; pośledniejsza po zł 11; Żyto ozime i jare po zł 10; Jęczmień po zł 6 gr 15; Tatarka po zł 6 gr 15; Owsa korzec po zł 3 gr 15; Groch po zł 4/ćwierć.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Augustyna Piotrowczyka: Sławetny Wawrzyniec Borosikowski [?] zeznał o 3 ćwierciach żyta Jana Jasiewicza po zł 13 gr 10/korzec.\n"
            "Sub Eodem Actu.\n"
            "Intromissya chałupki za Bramą Krakowską ku kościółkowi Loretańskiemu którą sprzedali Kazimierz Stachowicz y Jan Grymuza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 495,
        "plik": "35_40_0_1_26_495_2064185.jpg",
        "pagina": "fol. 243r (243)",
        "rok": 1727,
        "kategoria": "Intromisja / Inkwizycja / Dylacja",
        "osoby_i_podmioty": "Wojciech Lorenc [Lorenc?]; Ewa Więckowska [Więckowska]; Kasper Frankiewicz [Frankiewicz]; Stanisław Relianek [Relianek]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Łodzonek [Łodzonek]; Jakub Zysk [Zysk]; Wojciech Koza [Koza]",
        "opis_pozycji": "Zakończenie intromisji chałupki za Bramą Krakowską na rzecz Wojciecha Lorenca i Ewy Więckowskiej za 40 zł (i po 30 gr do ksiąg); inkwizycja po św. Wojciechu 1727 r. na instancję wójta kraśnickiego Kaspra Frankiewicza (zeznania Stanisława Relianka, ławnika Jakuba Zyska i Wojciecha Kozy o oskarżeniach Jana Łodzonka w domu Szymona Stankiewicza o kradzież 100 zł i okrycie złodziei przez wójta); dylacja Kaspra Frankiewicza z Janem Łodzonkiem.",
        "kwoty_podatki": "40 zł; 30 gr; 100 zł",
        "transkrypcja": (
            "243\n"
            "Wojciechowi Lorencowi [?] y Ewie Więckowskiej Małżonkom za summę zł czterdzieści... po gr 30...\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sancti Adalberti 1727 Anno.\n"
            "Na instancyą Zacnie Sławetnego Kaspra Frankiewicza Wójta Kraśnickiego wysłuchana Inkwizycya:\n"
            "1mus Testis Stanisław Relianek recognovit: Że siedząc w domu Szymona Stankiewicza kazał piwa zagrzać i pito z Janem Łodzonkiem... rzekł że Pan Wójt tak sam złodziej jak i złodzieja okrywa...\n"
            "2dus Testis Jakub Zysk similia recognovit. 3tius Testis Wojciech Koza similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Kasprem Frankiewiczem Wójtem a Janem Łodzonkiem daje się dylacya..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 496,
        "plik": "35_40_0_1_26_496_2064216.jpg",
        "pagina": "fol. 243v (243v)",
        "rok": 1727,
        "kategoria": "Dylacja / Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Rochla [Rochla]; Tomasz Tyrawski [Tyrawski]; Maryanna Tokarzowa [Tokarzowa]; Paweł Rymarczyk [Rymarczyk]; Stanisław Pyzik [Pyzik]; Kazimierz Łysak [Łysak]; Maryanka Szymonowiczowa [Szymonowiczowa]; Marcinowa Kępina [Kępina]; Wojciech Grządka [Grządka]",
        "opis_pozycji": "Dylacja przed św. Filipem i Jakubem 1727 w sprawie żydówki Rochli przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza i straty w 3 korcach pszenicy, 4 korcach żyta, 2 korcach jęczmienia, 1 korcu owsa i gorzałce; dylacja Maryanny Tokarzowej wdowy przeciw Pawłowi Rymarczykowi; obdukcja Stanisławowej Pyzikowej przeciw Kazimierzowi Łysakowi; inkwizycja po św. Filipie i Jakubie 1727 żydówki Maryanki Szymonowiczowej (zeznanie Marcinowej Kępiny o wielkoczwartkowej procesji i Wojciechu Grządce z rękojeścią/kijem).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "243v\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum SS. Apostolorum Philippi et Jacobi 1727 Anno.\n"
            "W sprawie między Niewierną Rochlą Aktorką a Pozwanym Tomaszem Tyrawskim o wywiezienie żyda winiarza... w pszenicy korcy 3, w życie korcy 4, w jęczmieniu kor. 2, owsa korzec 1... daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Maryanną Tokarzową Wdową z synem a Pawłem Rymarczykiem daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Obducya Stanisławowej Pyzikowej... daje winę Kazimierzowi Łysakowi.\n"
            "Actum Feria 6ta post Festum SS. Philippi et Jacobi 1727:\n"
            "Na instancyą Maryanki Szymonowiczowej: Marcinowa Kępina recognovit: iż podczas processyi w Wielki Czwartek... widziała że Wojciech Grządka miał kij w ręku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 497,
        "plik": "35_40_0_1_26_497_2063619.jpg",
        "pagina": "fol. 244r (244)",
        "rok": 1727,
        "kategoria": "Dylacja / Dekret / Manifestacja",
        "osoby_i_podmioty": "Jakub Witkowski [Witkowski]; Wojciech Potyrny [Potyrny]; Zofia Słomowiczowa [Słomowiczowa]; Maryanka [Maryanka]; Maryanna Tokarzowa [Tokarzowa]; Bartosz Mędała [Mędała?]; Paweł Rymarczyk [Rymarczyk]; Jankiel Gorayski [Jankiel Gorayski]; Jan Celej [Celej?]",
        "opis_pozycji": "Dylacja Jakuba Witkowskiego z Wojciechem Potyrnym o wióry/piwo po Zofii Słomowiczowej; dekret w sprawie żydówki Maryanki przeciw Maryannie Tokarzowej o półkorca żyta (po 2 zł za korzec, zapłata 24 gr + półkorca żyta na św. Michała po przysiędze powódki); sprawa Bartosza Mędały z Pawłem Rymarczykiem; dylacja Jankiela Gorayskiego z Janem Celejem o skórę olszową; manifestacja Pawła Rymarczyka przeciw Maryannie Tokarzowej.",
        "kwoty_podatki": "24 gr (i półkorzec żyta); 2 zł/korzec",
        "transkrypcja": (
            "244\n"
            "Sub Eodem Actu 244.\n"
            "W sprawie między Jakubem Witkowskim i małżonką a Wojciechem Potyrnym o piwo które trzyma od Zofii Słomowiczowej daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Niewierną Maryanką Aktorką a Maryanną Tokarzową o żyta półkorca... wzięła gr 24... po przysiędze oddać zł 2 gr 24 i półkorca żyta na św. Michał.\n"
            "Sub Eodem Actu.\n"
            "W sprawie Bartosza Mędały [?] z Pawłem Rymarczykiem...\n"
            "Sub Eodem Actu.\n"
            "W sprawie Jankiela Gorayskiego z Janem Celejem [?] o skórę olszową daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Paweł Rymarczyk manifestował się przeciw Maryannie Tokarzowej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 498,
        "plik": "35_40_0_1_26_498_2063640.jpg",
        "pagina": "fol. 244v (244v)",
        "rok": 1727,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Jakub Witkowski [Witkowski]; Katarzyna Boroniowa [Boroniowa]; Maryasz Borun [Borun]; Wojciech Potyrny [Potyrny]; Maryasz Nowacki [Nowacki]; Lachman Słomowicz [Lachman Słomowicz]; Leyba Cherszkowicz [Leyba Cherszkowicz]; Jan Potokowicz [Potokowicz]",
        "opis_pozycji": "Wyrok przed św. Stanisławem Biskupem 1727 w sprawie Jakuba Witkowskiego i Katarzyny Boroniowej (wdowy po Maryaszu Borunie) przeciw Wojciechowi Potyrnemu o dwie niwki Boruniowskiej alias Szajek i Gurnich zastawione u Lachmana Słomowicza na 13 zł 10 gr (zwrot 26 zł 20 gr po przysiędze); wzajemne protestacje po św. Stanisławie 1727 żyda Leyby Cherszkowicza i Jana Potokowicza o zaginione dwie kaczki i wyrwanie brody.",
        "kwoty_podatki": "13 zł 10 gr; 26 zł 20 gr",
        "transkrypcja": (
            "244v\n"
            "Actum Coram Officio Composito Feria 4ta ante Festum Sancti Stanislai Episcopi 1727 Anno.\n"
            "W sprawie między Jakubem Witkowskim i Katarzyną Boroniową po nieboszczyku Maryaszu Borunie... przeciw Wojciechowi Potyrnemu o dwie niwki Boruniowskiej alias Szajek i Gurnich... "
            "zastawione u Lachmana Słomowicza na 13 zł 10 gr... Sąd nakazuje aby Aktorowie dali pozwanemu złotych 26 gr 20...\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Stanislai Episcopi 1727.\n"
            "Niewierny Leyba Cherszkowicz protestował przeciw Janowi Potokowiczowi o dwie kaczki i wyrwanie brody.\n"
            "Sub Eodem Actu.\n"
            "Jan Potokowicz reprotestował przeciw Leybie Herszkowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 499,
        "plik": "35_40_0_1_26_499_2064241.jpg",
        "pagina": "fol. 245r (245)",
        "rok": 1727,
        "kategoria": "Intromisja / Manifestacja / Elekcja / Dekret",
        "osoby_i_podmioty": "Franciszek Sirawski [Sirawski?]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Ubaldowski [Ubaldowski?]; Chaim Herszkowicz [Chaim Herszkowicz]; Josko Chaimowicz [Chaimowicz]; Maryanka [Maryanka]; Matyjaszowa Tokarzowa [Tokarzowa]; Adam Wilczyński [Wilczyński]; Szymon Stankiewicz [Szymon Stankiewicz]; Szaja Markowicz Koplik [Szaja Koplik]; Tomasz Tyrawski [Tyrawski]",
        "opis_pozycji": "Intromisja placu pustego po Franciszku Sirawskim między domem Ozyjasza Moszkowicza a kamienicą Ubaldowską, sprzedanego żydowi Chaimowi Herszkowiczowi za 36 zł dla syna Joska; manifestacja żydówki Maryanki w sprawie przysięgi przeciw Matyjaszowej Tokarzowej o 5 zł 24 gr; przekazanie rezydencji burmistrzowskiej przez Szymona Stankiewicza Adamowi Wilczyńskiemu (16 V 1727); wyrok w sprawie żyda Szai Markowicza Koplika przeciw Tomaszowi Tyrawskiemu o najętą furę do Kazimierza (10 zł 15 gr, 9 zł 13 gr, kara 2 tygodni więzienia i przeprosiny, apelacja do Zamku Urzędowskiego/Strzeleckiego).",
        "kwoty_podatki": "36 zł (plac); 5 zł 24 gr; 10 zł 15 gr; 9 zł 13 gr",
        "transkrypcja": (
            "245\n"
            "Sub Eodem Actu 245.\n"
            "Intromissya placu pustego quondam nieboszczyka Franciszka [Sirawskiego?]... sprzedanego żydowi Chaimowi Herszkowiczowi za summę zł trzydzieści sześć dla syna Joska...\n"
            "Sub Eodem Actu.\n"
            "Niewierna Maryanka manifestowała się względem przysięgi o zł 5 gr 24 przeciw Matyjaszowej Tokarzowej.\n"
            "Actum Die 16 Maii 1727 Anno.\n"
            "Odebrał Sławetny Adam Wilczyński od Sławetnego Szymona Stankiewicza Rezydencyą.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Szają Markowiczem Koplikiem kupcem a Tomaszem Tyrawskim o najętą furę do Kazimierza za zł 10 gr 15... Sąd nakazuje więzienie 2 tygodnie i przeprosiny; pozwany apellował do Zamku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 500,
        "plik": "35_40_0_1_26_500_2064288.jpg",
        "pagina": "fol. 245v (245v)",
        "rok": 1727,
        "kategoria": "Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Tomasz Tyrawski [Tyrawski]; Stanisław Kielianek [Relianek]; Franciszek Wietrzycki [Wietrzycki]; Lewko Szymonowicz [Lewko Szymonowicz]; Eliasz Cyrulik [Eliasz Cyrulik]; Sebastyjan Sołchowski [Sołchowski?]; Jan Prażski [Prażski?]; Żółkiewski [Żółkiewski]",
        "opis_pozycji": "Zakończenie apelacji Tomasza Tyrawskiego; protestacja po Zielonych Świątkach 1727 Stanisława Kielianka (Relianka) przeciw kotlarzowi Franciszkowi Wietrzyckiemu o uderzenie w twarz i nos przed klasztorem; inkwizycja przed św. Janem Chrzcicielem 1727 żydów Lewka Szymonowicza i Eliasza Cyrulika (zeznanie pracowitego Sebastyjana Sołchowskiego ze wsi Popkowic z dóbr starosty rabsztyńskiego Jana Prażskiego o znalezieniu zawiniątka z kontuszem, żupanem atłasowym i czapką przy drodze na Opatówku do pana Żółkiewskiego).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "245v\n"
            "do Zamku...\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Pentecosten 1727 Anno.\n"
            "Stanisław Kielianek solennie się protestował przeciw Franciszkowi Wietrzyckiemu Kotlarzowi o pobicie przy klasztorze w twarz i nos...\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 2da ante Festum Sancti Joannis Baptistae 1727 Anno.\n"
            "Na affektacyą Niewiernych Lewka Szymonowicza zięcia Eliasza Cyrulika obywatelów kraśnickich wysłuchana iest Inkwizycya:\n"
            "Pracowity Sebastyjan [Sołchowski?] ze wsi Popkowic z dóbr Jana [Prażskiego?] Starosty Rabsztyńskiego [?] zeznał o znalezieniu w worku kontusza fiatkowego, żupana atłasowego niebieskiego..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 501)), "Błąd ciągłości numeracji skanów 1..500"

with open("main_data_j26_part20.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j26_part20.json: łącznie {len(main_data)} skanów (dodano {len(nowe_skany)} nowych).")
