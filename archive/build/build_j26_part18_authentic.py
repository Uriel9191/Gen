#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 18 (skany #426-#450) — Generator głównej bazy J26:
tworzy main_data_j26_part18.json na bazie main_data_j26_part17.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part17.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 425, f"Oczekiwano 425 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 426,
        "plik": "35_40_0_1_26_426_2063928.jpg",
        "pagina": "fol. 210r (210)",
        "rok": 1726,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Matyjasz Wileński [Wileński?]; Jan Grotka [Grotka]; Berko Ramorsny [Ramorsny?]; Marcinowa Pantowa [Pantowa?]; Mar: Cwikowa [Cwikowa?]; Antoni Wilgocki [Wilgocki]; Marcinowa Kowkowa [Kowkowa?]; Rochna [Rochna]; Marek [Marek]",
        "opis_pozycji": "Zakończenie wyroku między Matyjaszem Wileńskim a Janem Grotką (wadium 12 grzywien); inkwizycja żyda Berka Ramorsnego z zeznaniem Marcinowej Pantowej oraz szlachetnego Antoniego Wilgockiego przeciw Marcinowej Kowkowej i Rochnie o obronę strony żydowskiej.",
        "kwoty_podatki": "12 grzywien (wadium)",
        "transkrypcja": (
            "210\n"
            "Obadwa pójść na więzienie... wadium 12 grzywien nieodpuszczonych... aby pozwany Aktorowi oddał.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Berka Ramorsnego wysłuchana jest Inkwizycia:\n"
            "1mus Testis Uczciwa Marcinowa Pantowa sub Juramento recognovit: "
            "Że ja u [Wideralka?] siedząc... do wkupie Mar: Cwikową żym widziała... y pieróg zabiwszy przyniosła...\n"
            "Sub Eodem Actu.\n"
            "Na tegoż instancyą Urodzony Antoni Wilgocki to zeznał: "
            "Że Marcinowa Kowkowa mówiła przyszedłszy do Rochli przed Urzędem że bardziej stronę żydowską trzymają niż nasze... y przeciw Berkowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 427,
        "plik": "35_40_0_1_26_427_2063967.jpg",
        "pagina": "fol. 210v (210v)",
        "rok": 1726,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Lachman Słomowicz [Lachman Słomowicz]; Michał Piotrowczyk [Piotrowczyk]; Adam Lesiecki [Lesiecki?]; Laybuś Ryzykowicz [Ryzykowicz]; Paweł Rymarczyk [Rymarczyk]; Maryanna Koszykowa [Koszykowa]; Andrzej Kurek [Kurek]",
        "opis_pozycji": "Wyrok w sprawie Lachmana Słomowicza przeciw sukcesorom zmarłego Michała Piotrowczyka o 7 zł (nakaz przysięgi od Adama Lesieckiego); inkwizycja Laybusia Ryzykowicza z zeznaniem Pawła Rymarczyka o kłótni Maryanny Koszykowej z Andrzejem Kurkiem i kradzieży 24 zł.",
        "kwoty_podatki": "7 zł; 24 zł",
        "transkrypcja": (
            "210v\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Josephi 1726.\n"
            "W sprawie między Niewiernym Lachmanem Słomowiczem i Małżonką jego Aktorami a Pozwanymi Sukcessorami Nieboszczyka Michała Piotrowczyka o złotych No 7... "
            "Sąd nakazuje aby Aktorowie od Adama Lesieckiego przysięgli...\n"
            "Actum Coram Officio Composito Feria 6ta ante Dominicam Laetare 1726 Anno.\n"
            "Na instancyą Niewiernego Laybusia Ryzykowicza wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Paweł Rymarczyk recognovit: Że będąc u Leybusia słyszałem i widziałem że Maryanna Koszykowa siedząc z Andrzejem Kurkiem... rzekła: złodzieju coś mi ukradł złotych No 24..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 428,
        "plik": "35_40_0_1_26_428_2063945.jpg",
        "pagina": "fol. 211r (211)",
        "rok": 1726,
        "kategoria": "Dekret / Dylacja / Elekcja",
        "osoby_i_podmioty": "Szymon Olchowski [Olchowski]; Maryna Piotrowczykowa [Piotrowczykowa]; Augustyn Piotrowczyk [Piotrowczyk]; Leybuś Chayka [Leybuś Chayka]; Jan Grymuza [Grymuza]; Kazimierz Stachowicz [Stachowicz]; Laybuś Ryzykowicz [Ryzykowicz]; Matyjasz Koszykowicz [Koszykowicz]; Adam Wilczyński [Wilczyński]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]",
        "opis_pozycji": "Wyrok w sprawie Szymona Olchowskiego przeciw Marynie Piotrowczykowej o 70 zł za nabożeństwo po jej zmarłym mężu (rozliczenie długów z Augustynem Piotrowczykiem); kara niestawiennictwa dla Jana Grymuzy i Kazimierza Stachowicza w sprawie Leybusia Chayki; dylacja Laybusia Ryzykowicza z Matyjaszem Koszykowiczem; przekazanie rezydencji burmistrzowskiej Adamowi Wilczyńskiemu (30 III 1726).",
        "kwoty_podatki": "70 zł; 16 gr; 7 zł; 3 zł; 4 zł; 2 grzywny",
        "transkrypcja": (
            "211\n"
            "Sub Eodem Actu 211.\n"
            "W sprawie między Szymonem Olchowskim Dziadkiem Szpitalnym Aktorem a Pozwaną Maryną Piotrowczykową o złotych siedemdziesiąt za nieboszczyka Małżonka... "
            "za nabożeństwo 1 zł 4 gr i na 16 gr schować szpital powinien.\n"
            "Sub Eodem Actu.\n"
            "Taż Wdowa Piotrowczykowa wzięła złotych No 7... dług zagodził u Augustyna Piotrowczyka...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Leybusia Chayki pozwani Jan Grymuza y Kazimierz Stachowicz... poena duarum marcarum...\n"
            "Sub Eodem Actu.\n"
            "Między Leybusiem Ryzykowiczem a Matyjaszem Koszykowiczem daje się dylacya...\n"
            "Odebrał Sławetny Adam Wilczyński Rezydencyą od Sławetnego Wawrzyńca Pilaszkowicza Dnia 30 Marca."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 429,
        "plik": "35_40_0_1_26_429_2063904.jpg",
        "pagina": "fol. 211v (211v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dylacja / Dekret",
        "osoby_i_podmioty": "Laybuś Ryzykowicz [Ryzykowicz]; Józef Kowalski [Kowalski]; Matyjasz Koszykowicz [Koszykowicz]; Leybusiowa [Leybusiowa]; Ignacy Grabowski [Grabowski]; Szymon Okoński [Okoński]; Wojciech Grządka [Grządka]",
        "opis_pozycji": "Inkwizycja Laybusia Ryzykowicza (zeznania Józefa Kowalskiego i Ignacego Grabowskiego o żydówce Leybusiowej „co się ochrzciła”); dylacja Szymona Okońskiego z Wojciechem Grządką; sprawa Laybusia Ryzykowicza przeciw Matyjaszowi Koszykowiczowi o zadanie złodziejstwa (nakaz przysięgi w bóżnicy na rodał).",
        "kwoty_podatki": "6 grzywien; 2 zł",
        "transkrypcja": (
            "211v\n"
            "Actum Coram Officio Composito post Dominicam Laetare Anno 1726.\n"
            "Na instancyą Niewiernego Laybusia Ryzykowicza wysłuchana Inkwizycya:\n"
            "1mus Testis Józef Kowalski recognovit: Żem słyszał od Matyjasza Koszykowicza... w tych pieniądzach nikt nie podsiadł tylko ta dziwka Leybusiowa co się ochrzciła.\n"
            "2dus Testis Ignacy Grabowski similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Szymonem Okońskim a Wojciechem Grządką daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Niewiernym Laybusiem Ryzykowiczem a Matyjaszem Koszykowiczem o zadanie złodziejstwa... "
            "Sąd nakazuje aby Aktor przysiągł w Bóżnicy na rodale..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 430,
        "plik": "35_40_0_1_26_430_2063877.jpg",
        "pagina": "fol. 212r (212)",
        "rok": 1726,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Laybuś Ryzykowicz [Ryzykowicz]; Matyjasz Koszykowicz [Koszykowicz]; Szymon Olchowski [Olchowski]; Wojciech Grządka [Grządka]; Tomasz Olchowski [Olchowski]",
        "opis_pozycji": "Dokończenie dekretu Laybusia Ryzykowicza z Matyjaszem Koszykowiczem (grzywna 4, 3 dni więzienia, apelacja pozwanego do Asesorii Zamku Zamojskiego); początek procesu Szymona Olchowskiego przeciw Wojciechowi Grządce o pustą ćwierć roli Sobocińskiej (zapis z 1699 r. na 240 zł dla Tomasza Olchowskiego).",
        "kwoty_podatki": "4 grzywny; 240 zł (zapis z 1699 r.); 40 zł; 30 zł",
        "transkrypcja": (
            "212\n"
            "publiczną deprekacyą uczynił... grzywien 4 per medium parti... siedzieć trzy dni... Tym dekretem Pozwana Strona niekontentowała się, apellowała do Asessoryi Zamku Zamoyskiego.\n"
            "Actum Coram Officio Composito Feria 4ta post Dominicam Laetare 1726 Anno.\n"
            "W sprawie między Szymonem Olchowskim Aktorem a Pozwanym Wojciechem Grządką o grunt ćwierci roli nazwanej Sobocińskiej... "
            "dane Nieboszczykowi Tomaszowi Olchowskiemu synowi Aktora za summę zł No 240 in Anno 1699 in Vigilia Sanctae Catharinae... odebrał Wojciech Grządka zł 30 a na siostrę jego zł 40..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 431,
        "plik": "35_40_0_1_26_431_2064024.jpg",
        "pagina": "fol. 212v (212v)",
        "rok": 1726,
        "kategoria": "Dekret / Zapis",
        "osoby_i_podmioty": "Szymon Olchowski [Olchowski]; Wojciech Grządka [Grządka]; Jan Barankowicz [Barankowicz]; Wojciech Szafrankowicz [Szafrankowicz]",
        "opis_pozycji": "Zakończenie wyroku w sprawie Szymona Olchowskiego i Wojciecha Grządki o spłatę ćwierci Sobocińskiej (raty do szpitala i na św. Ducha, apelacja do Trybunału Zamojskiego); zeznanie i dług Jana Barankowicza w cechu kuśnierskim (50 zł na gruntach przy niwce Fotowskiej i od Wojciecha Szafrankowicza).",
        "kwoty_podatki": "10 zł; 6 zł; 3 zł; 2 zł; 30 zł; 50 zł (dług cechowy)",
        "transkrypcja": (
            "212v\n"
            "aby dał Aktor zł 10, zł 6 na szpital... na św. Ducha po zł 2, pozwany zaś Aktorowi ma oddać zł 30... Strona pozwana apellowała do Trybunału Zamoyskiego.\n"
            "Sub Eodem Actu.\n"
            "W tymże Urzędzie stanąwszy Sławetny Jan Barankowicz Pojdajcin zeznał... "
            "pieniędzy cechowych z konsensu kuśnierskiego... złotych pięćdziesiąt... na gruntach to iest na staje za niwką swoją między niwką Fotowską z drugiej strony..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 432,
        "plik": "35_40_0_1_26_432_2063949.jpg",
        "pagina": "fol. 213r (213)",
        "rok": 1726,
        "kategoria": "Kwitacja / Zapis",
        "osoby_i_podmioty": "Jan Barankowicz [Barankowicz]; Stanisław Zdyb [Zdyb]; Andrzej Zdyb [Zdyb]; Jan Zdyb [Zdyb]",
        "opis_pozycji": "Dalszy ciąg zapisu 50 zł do cechu kuśnierskiego z podpisem Jana Barankowicza (P.K.); ugoda spadkowa braci rodzonych Stanisława i Andrzeja Zdybów po zmarłych rodzicach (wypłata 10 zł i zastrzeżenie działu z bratem Janem, z krzyżykiem Andrzeja Zdyba).",
        "kwoty_podatki": "50 zł; 10 zł",
        "transkrypcja": (
            "213\n"
            "do oddania summy pryncypalnej zł No 50... do cechu kuśnierskiego... Jan Barankowicz P.K. [autograf].\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Bracia Rodzeni Stanisław y Andrzej Zdybiowie którzy zgodę uczynili między sobą po rodzicach swych... "
            "wziął za swą sukcessyą złotych No 10... z bratem swym Janem pomiarkować będą powinni... Kładę znak krzyża świętego: Andrzej Zdyb +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 433,
        "plik": "35_40_0_1_26_433_2063888.jpg",
        "pagina": "fol. 213v (213v)",
        "rok": 1726,
        "kategoria": "Dylacja / Dekret / Protestacja",
        "osoby_i_podmioty": "Paweł Tokarczyk [Tokarczyk]; Kazimierz Tokarczyk [Tokarczyk]; Matyjasz Janikowski [Janikowski?]; Grzegorz Rycierz [Rycierz]",
        "opis_pozycji": "Dylacja oraz dekret w sprawie braci Pawła i Kazimierza Tokarczyków o wzajemne oskarżenia o kradzież garnca gorzałki (przeprosiny i 6 grzywien wadium); protestacja przed Wielkanocą 1726 pracowitego Matyjasza Janikowskiego przeciw Grzegorzowi Rycierzowi o pobicie pod jarmark.",
        "kwoty_podatki": "6 grzywien (wadium)",
        "transkrypcja": (
            "213v\n"
            "Actum Coram Officio Composito Feria 6ta post Dominicam Laetare 1726 Anno.\n"
            "W sprawie między Pawłem Tokarczykiem a Kazimierzem Tokarczykiem o zadanie złodziejstwa... daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Pawłem Tokarczykiem a Kazimierzem Tokarczykiem Braćmi Rodzonymi... o ztoczenie garnca czyli półtoraka... "
            "Sąd nakazuje aby się obiedwie strony przy Urzędzie przeprosiły... grzywien 6...\n"
            "Actum Coram Officio Advocatiali ante Festum Paschae 1726 Anno.\n"
            "Przed Urzędem Pracowity Matyjasz Janikowski [?] solennie się protestował przeciw Grzegorzowi Rycierzowi przedmieszczaninowi kraśnickiemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 434,
        "plik": "35_40_0_1_26_434_2064132.jpg",
        "pagina": "fol. 214r (214)",
        "rok": 1726,
        "kategoria": "Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Matyjasz Janikowski [Janikowski?]; Grzegorz Rycierz [Rycierz]; Kazimierz Grządka [Grządka?]; Bartosz Zdyb [Zdyb]; Wawrzyniec Jardzyk [Jardzyk]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Gołęb [Gołęb?]; Matyjasz Kołacz [Kołacz?]",
        "opis_pozycji": "Zakończenie skargi Matyjasza Janikowskiego o pobicie na jarmarku; protestacja przed Wielkanocą 1726 szlachetnego Kazimierza Grządki przeciw Bartoszowi Zdybowi i Wawrzyńcowi Jardzykowi o zatrzymanie konia za cugle na rynku; protestacja Szymona Stankiewicza o najście domu i zniewagi przez Wawrzyńca Jardzyka; początek inkwizycji wójta Jana Gołębia z Piasków (zeznanie Matyjasza Kołacza o leśnym).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "214\n"
            "bił dwiema szynami żelaza podczas jarmarku...\n"
            "Actum Coram Officio Composito Feria 5ta ante Festa Solennia Resurrectionis Christi 1726.\n"
            "Przed tymże Urzędem Szlachetny Kazimierz Grządka [?] protestował przeciw Bartoszowi Zdybowi i Wawrzyńcowi Jardzykowi, którzy protestanta konia złapawszy za cugle na rynku znieważyli...\n"
            "Sub Eodem Actu.\n"
            "Sławetny Szymon Stankiewicz protestował się o najście domu swego przez Wawrzyńca Jardzyka...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Jana Gołębia [?] Wójta z Przedmieścia Piaski wysłuchana iest Inkwizycya: Pracowity Matyjasz Kołacz [?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 435,
        "plik": "35_40_0_1_26_435_2063760.jpg",
        "pagina": "fol. 214v (214v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Protestacja / Intromisja",
        "osoby_i_podmioty": "Andrzej Kurek [Kurek]; Marcinowa Kępina [Kępina]; Mikołajowa Okoniowa [Okoniowa]; Adam Potokowicz [Adam Potokowicz]; Matyjasz Kidacz [Kidacz]; Kasper Frankiewicz [Frankiewicz]; Stanisław Kidacz [Kidacz]; Wojciech Zdyb [Zdyb]",
        "opis_pozycji": "Zakończenie inkwizycji o leśnym u Andrzeja Kurka; protestacja Marcinowej Kępiny przeciw Mikołajowej Okoniowej o rozdrapanie ust na rynku; protestacja Adama Potokowicza przeciw Matyjaszowi Kidaczowi o wyzwiska i nieoddanie długu (wspomniany Kasper Frankiewicz); intromisja Stanisława Kidacza na ogród zwany Kanaskowski (30 zł długu Wojciecha Zdyba).",
        "kwoty_podatki": "2000 zł (szacunek?); 30 zł (dług na ogrodzie)",
        "transkrypcja": (
            "214v\n"
            "leśnym... poszedłszy do Andrzeja Kurka...\n"
            "Sub Eodem Actu.\n"
            "Uczciwa Marcinowa Kępina solennie się protestowała na rynku przeciw Mikołajowej Okoniowej... rozdrapała i wargę z wierzchu skrwawiła...\n"
            "Sub Eodem Actu.\n"
            "Protestacya Adama Potokowicza przeciw Matyjaszowi Kidaczowi że na małżonkę protestanta porwał się i lżył... Sławetny Kasper Frankiewicz...\n"
            "Sub Eodem Actu.\n"
            "Intromissia Uczciwego Stanisława Kidacza, który ogródek mając na nim dług... żony jego Wojciech Zdyb ab antiquo ten ogródek nazywał się Kanaskowski, na którym było zł No 30..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 436,
        "plik": "35_40_0_1_26_436_2063776.jpg",
        "pagina": "fol. 215r (215)",
        "rok": 1726,
        "kategoria": "Intromisja / Dylacja / Inkwizycja",
        "osoby_i_podmioty": "Marcin Koza [Marcin Koza]; Stanisław Grymuza [Grymuza]; Wojciech Zdyb [Zdyb]; Józef Latosiewicz [Latosiewicz?]; Adam Potokowicz [Adam Potokowicz]; Matyjasz Kidacz [Kidacz]; Jan Malborski [Malborski]; Kazimierz Stachowicz [Stachowicz]",
        "opis_pozycji": "Dokończenie intromisji po Marcinie Kozie i Stanisławie Grymuzie (dług u Wojciecha Zdyba); intromisja Józefa Latosiewicza na ogród za Bramą Lubelską po rodzicach; dylacja Adama Potokowicza przeciw Matyjaszowi Kidaczowi o 22 zł długu; początek inkwizycji Jana Malborskiego po św. Stanisławie 1726 (świadek Kazimierz Stachowicz o procesji Wielkiego Czwartku).",
        "kwoty_podatki": "22 zł (dług)",
        "transkrypcja": (
            "215\n"
            "Marcina Kozy, który po zmarłym Stanisławie Grymuzie wziął wdowę... długu u Wojciecha Zdyba...\n"
            "Sub Eodem Actu.\n"
            "Uczciwy Józef Latosiewicz [?] mając ogród swój za Bramą Lubelską po swych własnych rodzicach... intromissyą wyprowadził...\n"
            "Actum Coram Officio Composito Die Sabbathi post Festum Sancti Stanislai 1726 Anno.\n"
            "W sprawie między Adamem Potokowiczem i małżonką przeciw Matyjaszowi Kidaczowi o dług zł 22... daje się dylacya...\n"
            "Actum Coram Officio Composito Feria 4ta in Octava Sancti Stanislai 1726 Anno.\n"
            "Na instancyą Jana Malborskiego wysłuchana iest Inkwizycya:\n"
            "1mus Testis Kazimierz Stachowicz recognovit: Że podczas Wielkiego Czwartku w nocy będąc ja w kaplicy widziałem że Malborski z swą małżonką..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 437,
        "plik": "35_40_0_1_26_437_2064065.jpg",
        "pagina": "fol. 215v (215v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dylacja / Dekret",
        "osoby_i_podmioty": "Szymon Dudek [Dudek]; Jan Malborski [Malborski]; Jan Chordejowski [Chordejowski]; Marcin Koza [Marcin Koza]; Jan Chudzik [Chudzik]; Matyjasz Kidacz [Kidacz]; Boruch [Boruch]; Stanisław Biegaj [Biegaj]",
        "opis_pozycji": "Drugie zeznanie w sprawie Malborskiego (Szymon Dudek); dylacja Jana Chordejowskiego przeciw Marcinowi Kozie; dekret w sprawie Jana Chudzika przeciw Matyjaszowi Kidaczowi o 71 zł długu (w tym 12 zł synowi Boruchowemu i 3 korce żyta za 9 zł, spłata w 4 ratach po 12 zł 15 gr do 1727 r.); początek sprawy Stanisława Biegaja.",
        "kwoty_podatki": "71 zł; 12 zł; 9 zł; 50 zł (4 raty po 12 zł 15 gr)",
        "transkrypcja": (
            "215v\n"
            "2dus Testis Szymon Dudek sub Juramento recognovit: Że Malborski szedł z małżonką swoją...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Sławetnym Janem Chordejowskim a Marcinem Kozą o zadanie słów różnych... daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Uczciwym Janem Chudzikiem i małżonką przeciw Matyjaszowi Kidaczowi o dług zł 71... "
            "synowi Boruchowemu złotych 12 prowizyi, żyta korcy trzy za które zł 9, Aktorowi się należy zł 50... "
            "ratami płacić po zł 12 gr 15 (na NMP w Rudowniczyn, Trzech Króli 1727, Kwiaty, św. Jerzy)...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Stanisławem Biegajem Aktorem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 438,
        "plik": "35_40_0_1_26_438_2064089.jpg",
        "pagina": "fol. 215v (dublet mikrofilmowy)",
        "rok": 1726,
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Szymon Dudek [Dudek]; Jan Malborski [Malborski]; Jan Chordejowski [Chordejowski]; Marcin Koza [Marcin Koza]; Jan Chudzik [Chudzik]; Matyjasz Kidacz [Kidacz]; Stanisław Biegaj [Biegaj]",
        "opis_pozycji": "Dublet mikrofilmowy klatki poprzedniej (fol. 215v): te same zapisy zeznań Szymona Dudka, dylacji Chordejowskiego z Kozą oraz dekretu Chudzika przeciw Kidaczowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Dublet mikrofilmowy klatki poprzedniej (fol. 215v).\n"
            "Powtórne zdjęcie karty 215v z zeznaniem Szymona Dudka, dylacją Jana Chordejowskiego i wyrokiem ratalnym Jana Chudzika przeciw Matyjaszowi Kidaczowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 439,
        "plik": "35_40_0_1_26_439_2063806.jpg",
        "pagina": "fol. 216r (216)",
        "rok": 1726,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Grzegorz Janowski [Janowski?]; Jan Malborski [Malborski]; Lawek Abramowicz [Lawek Abramowicz]; Mikołaj Okoń [Okoń]; Marcin Kołyski [Kołyski?]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]",
        "opis_pozycji": "Wyrok w sprawie Stanisława Biegaja przeciw Grzegorzowi Janowskiemu o zamianę konia (ogier za wałacha, więzienie i przeprosiny); inkwizycja Jana Malborskiego (zeznanie żyda Lawka Abramowicza o zajściu z procesją w nocy Wielkiego Czwartku); dekret cechowy cechmistrza Mikołaja Okonia i Marcina Kołyskiego przeciw Grzegorzowi Pilaszkiewiczowi o niestawiennictwo w cechu (1 zł 10 gr, wosk i tydzień więzienia).",
        "kwoty_podatki": "1 zł 10 gr; 20 zł (wosk?); 20 zł",
        "transkrypcja": (
            "216\n"
            "a Pozwanym Grzegorzem Janowskim [?] o konia... pozwanego był ogier a u Aktora był wałach... Sąd nakazuje aby pozwany poszedł na więzienie... i przeprosił.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Pana Malborskiego wysłuchana iest Inkwizycya:\n"
            "1mus Testis Niewierny Lawek Abramowicz Obywatel Kraśnicki to zeznał: Że podczas processyi w nocy w Wielki Czwartek... za chłopcem do Bramy...\n"
            "Actum Coram Officio Advocatiali Feria 6ta post octavam S. Stanislai Anno 1726.\n"
            "W sprawie między Sławetnym Mikołajem Okoniem i Marcinem Kołyskim Cechmistrzami Szewskimi... przeciw Grzegorzowi Pilaszkiewiczowi... aby oddał na ten koszt zł 20 i tydzień więzienia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 440,
        "plik": "35_40_0_1_26_440_2063600.jpg",
        "pagina": "fol. 216v (216v)",
        "rok": 1726,
        "kategoria": "Komplanacja / Obdukcja",
        "osoby_i_podmioty": "Jan Chordejowski [Chordejowski]; Marcin Koza [Marcin Koza]; Szymon Lulakowski [Lulakowski?]; Michał Grządka [Grządka]; Adam Potokowicz [Adam Potokowicz]; Jan Zdyb [Zdyb]; Adam Płownik [Płownik]; Andrzej Pionek [Pionek]",
        "opis_pozycji": "Komplanacja między Janem Chordejowskim pisarzem a Marcinem Kozą o ugodę i grunt kupiony od Jana Koszyka za 10 zł (mediatorzy kantor Szymon Lulakowski, Michał Grządka, Adam Potokowicz, Jan Zdyb); obdukcja Adama Płownika (przed Zielonymi Świątkami 1726) po pobiciu kłonicą przez Andrzeja Pionka.",
        "kwoty_podatki": "10 zł; 6 zł",
        "transkrypcja": (
            "216v\n"
            "Sub Eodem Actu 216v.\n"
            "Między Sławetnym Janem Chordejowskim Pisarzem z jednej a Marcinem Kozą z drugiej strony... na komplanacyą Sławetnego Jana Chordejowskiego: "
            "Szymon Lulakowski [?] Kantor, Michał Grządka... Adam Potokowicz... Jan Zdyb z przedmieścia Zarzecza... aby Jan Chordejowski do tego gruntu... targował za zł 10... a Marcinowi Kozie aby dał kosztu zł 6...\n"
            "Actum Coram Officio Advocatiali Feria 2da in Hebdomada ante Pentecosten 1726 Anno.\n"
            "Obducya Uczciwego Adama Płownika który pokazał rany na prawej stronie głowy, guz nad skronią... "
            "Obducent daje winę Uczciwemu Andrzejowi Pionkowi który go bił kłonicą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 441,
        "plik": "35_40_0_1_26_441_2064295.jpg",
        "pagina": "fol. 217r (217)",
        "rok": 1726,
        "kategoria": "Obdukcja / Dekret",
        "osoby_i_podmioty": "Wojciech Chomula [Chomula]; Jędrzej Chomula [Chomula]; Wojciech Steczyk [Steczyk]; Matyjasz Grotko [Grotko]; Szczepan Steczyk [Steczyk]; Jędrzej Młynarczyk [Młynarczyk]; Adam Głowacki [Głowacki]; Rynas [Rynas?]",
        "opis_pozycji": "Szczegółowa obdukcja pracowitych Wojciecha Chomuli i jego syna Jędrzeja ze wsi Wyżnica (lub Wólka) przed Wniebowstąpieniem 1726 r. po ciężkim pobiciu kijami przez Wojciecha Steczyka, Matyjasza Grotkę i Szczepana; sprawa pracowitego Jędrzeja Młynarczyka przeciw Adamowi Głowackiemu o zabraną jałowicę (oddaną do dworu burgrabiemu).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "217\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Solenne Ascensionis Christi 1726 Anno.\n"
            "Obducya Pracowitych Wojciecha Chomuli y Syna Jego Jędrzeja ze wsi... którzy pokazali rany na głowie, na łopatkach, siniaki... "
            "Syn jego Jędrzej pokazał rany na głowie... O pobiciu dają winę Pracowitym Wojciechowi Steczykowi, Matyjaszowi Grotkowi, Szczepanowi...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Pracowitym Jędrzejem Młynarczykiem Aktorem a Pozwanym Uczciwym Adamem Głowackim o wzięcie Aktorowi jałowicy... do Imci Pana Burgrabiego na ten czas klucza kraśnickiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 442,
        "plik": "35_40_0_1_26_442_2064303.jpg",
        "pagina": "fol. 217v (217v)",
        "rok": 1726,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Jędrzej Młynarczyk [Młynarczyk]; Adam Głowacki [Głowacki]; Jan Chordejowski [Chordejowski]; Marcin Koza [Marcin Koza]; Stanisław Grymuza [Grymuza]; Ignacy Więckowski [Więckowski]",
        "opis_pozycji": "Zakończenie dekretu Jędrzeja Młynarczyka z Adamem Głowackim o jałowicę (4 zł za dwie niedziele, przedawnienie 14 lat); obszerny wyrok w sprawie Jana Chordejowskiego przeciw Marcinowi Kozie o ogródek Więckowski (sukcesor Ignacy Więckowski, ojczym Stanisław Grymuza, zwrot kosztów 16 zł 29 gr, 8 zł i 10 zł).",
        "kwoty_podatki": "4 zł; 16 zł 29 gr; 8 zł; 4 zł; 10 zł",
        "transkrypcja": (
            "217v\n"
            "aby dał Aktorowi pozwany zł 4 za niedziel dwie... przez lat 14 nie upominał się...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Sławetnym Janem Chordejowskim Aktorem a Pozwanym Uczciwym Marcinem Kozą o ogródek Więckowski, "
            "którego ogródka będzie sukcesor Ignacy Więckowski ojczymem męża nieboszczyka Stanisława Grymuzy... "
            "kosztów ma zł 16 i gr 29... aby pozwany Aktorowi dał per medium zł 8... sukcesorowi zaś... zł 4, potym się zgodził z Aktorem na zł 10..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 443,
        "plik": "35_40_0_1_26_443_2063528.jpg",
        "pagina": "fol. 218r (218)",
        "rok": 1726,
        "kategoria": "Dekret / Kwit / Nadanie",
        "osoby_i_podmioty": "Jan Chordejowski [Chordejowski]; Marcin Koza [Marcin Koza]; Jan Barankowicz [Barankowicz]; Tomasz Trojczak [Trojczak]; Jan Chudzik [Chudzik]; Samson Dawidowicz [Samson Dawidowicz]; Jan Potokowicz [Potokowicz]",
        "opis_pozycji": "Apelacja od wyroku w sprawie ogródka Więckowskiego (wadium 14 grzywien na reparację murów, apelacja do Trybunału Najwyższego); kwit urzędowy pisarza Jana Barankowicza dla Marcina Kozy z 6 zł 15 gr (zapis Tomasza Trojczaka i Jana Chudzika); nadanie przez komisarzy ordynata zamojskiego pustego placu (za 21 zł) żydowi Samsonowi Dawidowiczowi obok Jana Potokowicza przed Zielonymi Świątkami 1726.",
        "kwoty_podatki": "14 grzywien (wadium); 6 zł 15 gr; 21 zł",
        "transkrypcja": (
            "218\n"
            "wadium... grzywien 14 per medium parti, drugą połowę na reparacyą murów... apellowały do Trybunału Najwyższego.\n"
            "Sub Eodem Actu.\n"
            "Niżej na podpisie wyrażony daję kwit urzędny Uczciwemu Marcinowi Kozie... złotych sześć gr 15... między stronami z jednej strony Tomasza Trojczaka z drugiej strony Jana Chudzika... Barankowicz P.K. [autograf].\n"
            "Actum Coram Officio Composito Feria 2da ante Pentecosten 1726 Anno.\n"
            "Tenże Urząd za wolą Jaśnie Wielmożnego Imci Pana Ordynata... i Ichmościów Panów Komisarzów... wymierzył plac pusty... z drugiej strony Jana Potokowicza... Samsonowi Dawidowiczowi y Jegoż Małżonce..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 444,
        "plik": "35_40_0_1_26_444_2064195.jpg",
        "pagina": "fol. 218v (218v)",
        "rok": 1726,
        "kategoria": "Protestacja / Dekret",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Wojciech Kawka [Kawka]; Adam Płownik [Płownik]; Andrzej Pionek [Pionek]",
        "opis_pozycji": "Protestacja Stanisława Biegaja przeciw Wojciechowi Kawce o pobicie syna na pastwisku i stłuczenie chłopca; dekret w sprawie Adama Płownika przeciw Andrzejowi Pionkowi o pobicie o konwie piwa i kufel (3 grzywny, 3 dni więzienia, przeprosiny i wadium 6 grzywien).",
        "kwoty_podatki": "3 grzywny; 6 grzywien (wadium)",
        "transkrypcja": (
            "218v\n"
            "Actum Coram Officio Advocatiali Feria [?] ante Pentecosten 1726 Anno.\n"
            "Przed tymże Urzędem stanąwszy Uczciwy Stanisław Biegaj solennie się protestował przeciw Uczciwemu Wojciechowi Kawce, który syna protestanta... uderzywszy biczyskiem zbił...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Uczciwym Adamem Płownikiem Aktorem a Pozwanym Andrzejem Pionkiem o zapłacenie za piwo... za garca piwa y za kufel... "
            "Sąd nakazuje aby pozwany dał Aktorowi grzywien trzy y w więzieniu trzy dni siedzieć... i przeprosił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 445,
        "plik": "35_40_0_1_26_445_2063693.jpg",
        "pagina": "fol. 219r (219)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Młynarz Podleski [Podleski?]; Antoni Nowacki [Nowacki]; Marcin Koza [Marcin Koza]",
        "opis_pozycji": "Inkwizycja Stanisława Biegaja (świadek młynarz podleski o szkodzie na łąkach i sianie od świń i bydła); wyrok w sprawie Antoniego Nowackiego z małżonką przeciw Marcinowi Kozie o kontrakt mieszkania (20 zł za mieszkanie, 10 zł na podatki miejskie od 1725 do św. Marcina 1726, rozliczenie 5 zł i 10 zł 22 gr).",
        "kwoty_podatki": "6 grzywien; 20 zł; 10 zł; 5 zł; 10 zł 22 gr",
        "transkrypcja": (
            "219\n"
            "No 6 y więzienia tydzień siedzieć...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Pentecosten 1726 Anno.\n"
            "Na instancyą Uczciwego Stanisława Biegaja wysłuchana iest Inkwizycya:\n"
            "Uczciwy Młynarz Podleski [?] recognovit: Żem był na oglądanie szkody... zrywania świniego i bydlęcego...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Antonim Nowackim i Małżonką jego Aktorami a Pozwanymi Marcinem Kozą i Małżonką jego o mieszkanie według kontraktu... "
            "w pierwszym roku to iest 1725 za złotych dwadzieścia, połowę zł 10 na podatki miejskie... do św. Marcina w roku 1726... aby oddał zł 5..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 446,
        "plik": "35_40_0_1_26_446_2063634.jpg",
        "pagina": "fol. 219v (219v)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Antoni Nowacki [Nowacki]; Marcin Koza [Marcin Koza]; Stanisław Relianek [Relianek]; Matyjasz Korczak [Korczak]; Jan Dawidowicz [Dawidowicz]; Stanisław Biegaj [Biegaj]; Wojciech Kawka [Kawka]",
        "opis_pozycji": "Zakończenie dekretu Nowackiego z Kozą (10 zł 22 gr po przysiędze); protestacja Stanisława Relianka w dzień niedzielny Świąteczny 1726 r. przeciw dworskiemu Matyjaszowi Korczakowi i jego ojcu o pobicie i dobycie szabli w gospodzie u Jana Dawidowicza (uszkodzenie palca lewej ręki); dekret w sprawie Stanisława Biegaja przeciw Wojciechowi Kawce o pobicie syna i szkody na pasiekach i polach.",
        "kwoty_podatki": "10 zł 22 gr",
        "transkrypcja": (
            "219v\n"
            "Małżonka pozwanego po wykonanej przysiędze Aktorowi ma oddać złotych 10 gr 22/1.\n"
            "Stało się w Dzień Niedzielny Świąteczny w Roku 1726.\n"
            "Personaliter stanąwszy Uczciwy Stanisław Relianek protestował się... przeciw Matyjaszowi Korczakowi Dworskiemu, który przyszedłszy na gospodę do Jana Dawidowicza... "
            "ojciec tego wyrostka dał mu za ucho a syn dobywszy szabli chciał protestanta przebić... w palec główny u lewej ręki...\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Pentecosten 1726 Anno.\n"
            "W sprawie między Stanisławem Biegajem Aktorem a Pozwanym Wojciechem Kawką o pobicie syna Aktora i szkodę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 447,
        "plik": "35_40_0_1_26_447_2064206.jpg",
        "pagina": "fol. 220r (220)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Wojciech Kawka [Kawka]; Jakub Trojczak [Trojczak]; Stanisław Relianek [Relianek]; Stanisław Mędałka [Mędałka]; Marcin Koza [Marcin Koza]; Antoni Nowacki [Nowacki]",
        "opis_pozycji": "Zakończenie dekretu Biegaja z Kawką (wolno paść na pustych polach bez szkody); wyrok między Stanisławem Biegajem a Jakubem Trojczakiem o szynę żelaza (odkupienie szyny i zwrot 20 gr); protestacja Stanisława Relianka przeciw Stanisławowi Mędałce o zniewagę żony i pobicie; protestacja Marcina Kozy z żoną przeciw żonie Antoniego Nowackiego o publiczne obelgi w dzień poniedziałkowy Świąteczny.",
        "kwoty_podatki": "20 gr",
        "transkrypcja": (
            "220\n"
            "pozwany Aktorowi aby wrócił... wolno każdemu przedmieszczaninowi paść bydło bez szkody.\n"
            "Sub Eodem Actu.\n"
            "W sprawie Stanisława Biegaja Aktora a Pozwanego Jakuba Trojczaka o szynę żelaza Aktorowego... aby pozwany szynę żelaza Aktorowi odkupił a Aktor aby pozwanemu gr 20 wrócił...\n"
            "Sub Eodem Actu.\n"
            "Stanisław Relianek solennie się protestował przeciw Stanisławowi Mędałce który małżonkę protestanta między ludźmi znieważył...\n"
            "Sub Eodem Actu.\n"
            "Osobiście stanąwszy Marcin Koza z Małżonką swoją protestował o konfuzyą małżonki swojej przeciw małżonce Antoniego Nowackiego w dzień poniedziałkowy Świąteczny..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 448,
        "plik": "35_40_0_1_26_448_2064233.jpg",
        "pagina": "fol. 220v (220v)",
        "rok": 1726,
        "kategoria": "Dekret / Inwentarz / Rejestr",
        "osoby_i_podmioty": "Marcin Koza [Marcin Koza]; Antoni Nowacki [Nowacki]; Matyjasz Frustek [Frustek?]; Kazimierz Olchowski [Olchowski?]; Jan Jardzyk [Jardzyk]; Jan Boguta [Boguta]; Jakub Gostyński [Gostyński?]",
        "opis_pozycji": "Kary w sprawach Marcina Kozy z Antonim Nowackim oraz Matyjasza Frustka z Kazimierzem Olchowskim (przed św. Trójcą 1726); szczegółowy spis rzeczy odebranych złodziejowi (294 zł gotówki, kontusz sukna francuskiego z guzikami, żupan atłasowy majowy, 22 łokcie i 35 łokci płótna, 2 sztuki atłasu niebieskiego, 2 chorągwie kościelne z napisem IHS i S.M.N.P., 4 kobierce, 4 srebrne łyżki); dekret Jana Jardzyka z Janem Bogutą o okaleczoną świnię (10 zł).",
        "kwoty_podatki": "2 grzywny; 1 grzywna; 294 zł (odebrane złodziejowi); 32 zł; 10 zł",
        "transkrypcja": (
            "220v\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 6ta ante Festum SS. Trinitatis Anno 1726.\n"
            "Na instancyą Marcina Kozy przeciw Antoniemu Nowackiemu...\n"
            "Na instancyą Matyjasza Frustka przeciw Kazimierzowi [Olchowskiemu?]...\n"
            "Sub Eodem Actu.\n"
            "Opis rzeczy odebranych Złodziejowi y pieniędzy których iest złotych 294... szóstek iest No 32, kontusz francuskiego sukna z guzikami, żupan atłasowy majowy... "
            "płótna dwoistego dwa kawałce w jednym łokci 22 w drugim 35, atłasu kawałek cielistego... dwie chorągwie kościelne... na jednej stronie Imię Jezus na drugiej stronie S.M.N.P.... i łyżki srebrne...\n"
            "Actum Coram Officio Advocatiali Feria 2da post SS. Trinitatem 1726 Anno.\n"
            "W sprawie między Janem Jardzykiem a Janem Bogutą o świnię... aby dał Aktorowi złotych No 10..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 449,
        "plik": "35_40_0_1_26_449_2063662.jpg",
        "pagina": "fol. 221r (221)",
        "rok": 1726,
        "kategoria": "Obdukcja / Protestacja / Intromisja",
        "osoby_i_podmioty": "Antoniowa Nowacka [Nowacka]; Marcinowa Koza [Koza]; Paweł Tokarczyk [Tokarczyk]; Mikołaj Nowaczek [Nowaczek]; Antoni Wilgocki [Wilgocki]; Kazimierz Stachowicz [Stachowicz]; Ewa Stachowiczowa [Stachowiczowa]",
        "opis_pozycji": "Obdukcja Antoniowej Nowackiej przeciw Marcinowej Kozie; obdukcja Pawła Tokarczyka przed Bożym Ciałem 1726 r. przeciw Mikołajowi Nowaczkowi; protestacja Mikołaja Nowaczka z żoną przeciw Pawłowi Tokarczykowi i jego żonie o pobicie na polu i wyzwiska o czary („ty czarownico wiedźmo coś mi mleko zabrała”); intromisja chałupki sprzedanej przez szlachetnego Antoniego Wilgockiego Kazimierzowi i Ewie Stachowiczom za 46 zł (po Bożym Ciele 1726).",
        "kwoty_podatki": "46 zł (chałupka)",
        "transkrypcja": (
            "221\n"
            "Sub Eodem Actu.\n"
            "Obducya Uczciwej Antoniowej Nowackiej która pokazała za głowy raz nad okiem prawym... daje winę Marcinowej Kozinie...\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Corporis Christi 1726 Anno.\n"
            "Obducya Uczciwego Pawła Tokarczyka który pokazał rękę... obdartą i brew przeciętą... daje winę Mikołajowi Nowaczkowi.\n"
            "Sub Eodem Actu.\n"
            "Mikołaj Nowaczek z Małżonką swoją protestował się przeciw Pawłowi Tokarczykowi... i żona Pawła Tokarczyka przybiegłszy... mówiła: ty czarownico wiedźmo coś mi mleko zabrała...\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Corporis Christi 1726 Anno.\n"
            "Intromissya chałupki którą sprzedał Urodzony Pan Antoni Wilgocki Kazimierzowi Stachowiczowi y Ewie Małżonkom za summę złotych No 46..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 450,
        "plik": "35_40_0_1_26_450_2063682.jpg",
        "pagina": "fol. 221v (221v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Intromisja / Obdukcja",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Jan Skrzypek [Skrzypek]; Stanisław Mędałka [Mędałka]; Wojciech Jardzyk [Jardzyk]; Pawłowski [Pawłowski]; Maryasz Kidacz [Kidacz]; Błażej Jasiński [Jasiński?]; Katarzyna Jardzykowa [Jardzykowa]; Bartosz Zdyb [Zdyb]; Marcin Ryssak [Ryssak?]",
        "opis_pozycji": "Inkwizycja Stanisława Relianka w wigilię Nawiedzenia NMP 1726 (zeznanie Jana Skrzypka z Rzeczycy Księżej o zwadzie Relianka ze Stanisławem Mędałką, Wojciechem Jardzykiem i Pawłowskim, który dobył szabli); intromisja gruntu z chałupą i stodołą sprzedanych przez Maryasza Kidacza Błażejowi Jasińskiemu i Katarzynie Jardzykowej za 100 zł (po Nawiedzeniu NMP 1726); obdukcja Bartosza Zdyba przeciw Marcinowi Ryssakowi.",
        "kwoty_podatki": "100 zł (grunt z chałupą i stodołą)",
        "transkrypcja": (
            "221v\n"
            "Actum Coram Officio Advocatiali In Vigilia Visitationis B.M.V. 1726 Anno.\n"
            "Na instancyą Uczciwego Stanisława Relianka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Jan Skrzypek ze wsi Rzeczycy Księżej sub Juramento recognovit: "
            "Że widziałem że się wadził Relianek z Stanisławem Mędałką a Wojciech Jardzyk... popchnął Pawłowskiego... Pawłowski dobywszy gołej szabli... Wojciech Jardzyk szablę mu wykręcił...\n"
            "Actum Coram Officio Composito post Festum Visitationis B.M.V. 1726 Anno.\n"
            "Intromissya gruntu alias niwki z chałupą i stodołą... który to grunt sprzedał Maryasz Kidacz Błażejowi [Jasińskiemu?] y Katarzynie Jardzykowej Małżonkom za zł No 100...\n"
            "Sub Eodem Actu.\n"
            "Obducya Bartosza Zdyba który pokazał rany... daje winę Marcinowi Ryssakowi [?]."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 451)), "Błąd ciągłości numeracji skanów 1..450"

with open("main_data_j26_part18.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j26_part18.json: łącznie {len(main_data)} skanów (dodano {len(nowe_skany)} nowych).")
