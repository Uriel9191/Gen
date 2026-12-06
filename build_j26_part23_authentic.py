#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 23 (skany #551-#575) — Generator głównej bazy J26:
tworzy main_data_j26_part23.json na bazie main_data_j26_part22.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part22.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 550, f"Oczekiwano 550 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 551,
        "plik": "35_40_0_1_26_551_2063803.jpg",
        "pagina": "fol. 270v (270v)",
        "rok": 1728,
        "kategoria": "Dekret / Komplanacja",
        "osoby_i_podmioty": "Marian Rzeczycki [Rzeczycki]; Matyjasz Latosiewicz [Latosiewicz]; Matyjasz Kruczek [Kruczek]; Leyba Herszkowicz [Leyba Herszkowicz]; Maryasz Mariańczyk [Mariańczyk]",
        "opis_pozycji": "Dokończenie dekretu Mariana Rzeczyckiego (przeprosiny po przysiędze); dekret (środa po Niedzieli Misericordiae 1728) Matyjasza Latosiewicza przeciw Matyjaszowi Kruczkowi o pobicie i 5 zł 23 gr za jedenaście niedziel i dzień robocizny oraz przeproszenie; dekret Leyby Herszkowicza przeciw Matyjaszowi Kruczkowi o 4 korce żyta z dekretu z 1723 r. (przysięga Kruczka, że oddał dwa korce); początek komplanacji Maryasza Mariańczyka z Matyjaszem Kruczkiem.",
        "kwoty_podatki": "5 zł 23 gr",
        "transkrypcja": (
            "270v\n"
            "Po wykonanym Juramencie powinni Pozwani eo instanti przeprosić Pana Rzeczyckiego na potem vadia zakłada Sąd ninieyszy któraby strona miała to ponowić.\n"
            "Actum Coram Officio Advocatiali Crasn: Feria 4ta post Dominicam Misericordiae proxima Ao 1728.\n"
            "W sprawie y Akcyi między U. Matyjaszem Latosiewiczem Aktorem a Pozwanym Matyjaszem Kruczkiem ato ratione pobicia y o musztuk żyta, na Matyjasza Latosiewicza niedziel iedynaście... po groszy 15 należy temu złotych 5 gr 15 y dawniey reszty gr 8 co uczyni zł: 5 gr 23. Sąd ninieyszy nakazuie aby Pozwany oddał Aktorowi za tydzień od dnia dzisieyszego. O pobicie zaś sam sobie winien Aktor że bez opowiedzi poszedł nie podziękowawszy za chleb, iednak Pozwany żeby Aktorowi boty oddał za cierpliwość y koszta prawne żeby nadgrodził oddał y przeprosić Aktora.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Leybą Herszkowiczem Aktorem a Pozwanym Matyjaszem Kruczkiem ato ratione żyta korcy czterech iako iest w Dekrecie opisane sub Actu Feria 4ta post festa solennia Pentecostes Ao 1723. Pozwany powiada że żyta korcy oddał dwa a korzec zapłacił pozostałe korzec czwarty przyznaje że winien. Sąd ninieyszy sprawy obuch stron wysłuchawszy y dekret przeczytawszy ponieważ pozwany neguie że oddał dwa korca a trzeci zapłacił... ma na to jurament wykonać na piątek blisko przyszły, korzec zaś przyznany ma oddać w Niedzielę przyszłą y koszta prawne.\n"
            "Sub Eodem Actu.\n"
            "Między Uczciwym Maryaszem Mariańczykiem z iedney a między Uczciwym Matyjaszem Kruczkiem z drugiey strony stała się między wyżey pomienionemi osobami dobrowolna Komplanacya w niżej opisany sposób ato ratione pobicia Aktora..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 552,
        "plik": "35_40_0_1_26_552_2063732.jpg",
        "pagina": "fol. 271r (271)",
        "rok": 1728,
        "kategoria": "Komplanacja / Przysięga / Protestacja",
        "osoby_i_podmioty": "Leyba Herszkowicz [Leyba Herszkowicz]; Matyjasz Kruczek [Kruczek]; Moszek Jakubowicz [Moszek Jakubowicz]; Łukasz Wójcik [Wójcik]; Stanisław Medal [Medal]",
        "opis_pozycji": "Komplanacja (piątek po Niedzieli Misericordiae 1728) Leyby Herszkowicza z Matyjaszem Kruczkiem w sprawie 4 korcy żyta (ugoda na 2 korce i 2 ćwierci); przysięga żyda Moszka Jakubowicza wraz z dwoma innymi Żydami i dwoma mieszczanami na instancję Sukcesorów z Urzędowa o odebraniu 30 tynfów zaginionych w Urzędowie (z własnoręcznym podpisem Moszka); protestacja (poniedziałek po Niedzieli Cantate 1728) Łukasza Wójcika przeciw Stanisławowi Medalowi młodzianowi o pobicie i zniewagę.",
        "kwoty_podatki": "30 tynfów",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Crasn: Feria 6ta Misericordiae proxima 1728. 271\n"
            "Z dekretu ferowanego we środę przeszłą między Niewiernym Leybą Herszkowiczem y Matyjaszem Kruczkiem o korcy cztery żyta korzec przyznany a o trzy miał przysiądz stała się Komplanacya za korcy żyta dwa y ćwierci dwie które ma oddać w Niedzielę przyszłą korzec ieden y ćwierć iednę a korzec y ćwierć drugą na zamek po św. Franciszku w jesieni bez żadney kłótni y prawa.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Panów Sukcesorów z Urzędowa według dekretu ktory mieli przywieziony prosili aby Żyd Imieniem Niewierny Mosiek Jakubowicz przybrawszy do siebie dwóch innych Żydów z nimi przysiągł, co pomieniony przybrawszy dwóch Żydów do siebie wszyscy trzey przysięgli według rothy w zakonie opisaney in hanc Juramenti rotham Actor przysiągł że oni na ten czas kiedy mnie bito w Urzędowie temi zginęło tynfów Nro 30, y ci z nim dwóch innych Obywatelów Kraśnickich przysięgli że te Nro 30 tynf: okno zginęły, który przysiągłszy odebrał Niew. Mosiek Jakubowicz od wyżey pomienionych Ich Mciów eo instanti tynfów Nro 30 których odebraniu kwituie na co się podpisał swoią własną ręką.\n"
            "Actum Coram Officio Advocatiali Crasnic: Feria Secunda post Dominicam Cantate proxima Ao 1728.\n"
            "Uczciwy Łukasz Wójcik solennie się protestował przeciwko Niewiernemu [Uczciwemu] Stanisławowi Medalowi młodzianowi który zapomniawszy Boiaźni Bożey y miłości bliźniego protestanta bez żadney okazyi pod rygorem protestanta pobił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 553,
        "plik": "35_40_0_1_26_553_2064099.jpg",
        "pagina": "fol. 271v (271v)",
        "rok": 1728,
        "kategoria": "Dylacja / Dekret",
        "osoby_i_podmioty": "Mikołaj Truszkowski [Truszkowski?]; Wojciech Jardzyk [Jardzyk]; Jan Chudzikowski [Chudzikowski]; Maryanka [Maryanka]; Józef Gadowski [Gadowski]; Piotr Wolak [Wolak]; Szymon Kykta [Kykta?]; Juda Moszkowicz [Juda Moszkowicz]; Lewko [Lewko]",
        "opis_pozycji": "Dylacja Mikołaja Truszkowskiego młodziana przeciw Wojciechowi Jardzykowi i małżonce; dylacja Jana Chudzikowskiego przeciw wdowie młynarce grzebiennej o 20 zł za koła; dylacja Maryanki przeciw Józefowi Gadowskiemu; dekret Maryanki przeciw Piotrowi Wolakowi o 3 zł 5 gr; dekret (środa po Niedzieli Cantate 1728) Maryanki przeciw Szymonowi Kykcie o 45 kwart gorzałki prostej, 5 korcy słodu piwnego (po 1 zł 18 gr, zapłacone 4 zł 16 gr, reszta 7 zł); początek sprawy Judy Moszkowicza przeciw Lewkowi.",
        "kwoty_podatki": "20 zł; 3 zł 5 gr; 1 zł 18 gr; 4 zł 16 gr; 7 zł",
        "transkrypcja": (
            "Sub Eodem Actu 271v\n"
            "Między U. Mikołajem Truszkowskim Młodzianem Aktorem a pozwanym Woyciechem Jardzykiem y Małżonką Jego daie się Dylacyi do przyszłey środy aby stawili świadectwo z obydwu stron y stanęli w terminie nam Aktor o publikę a Pozwany z Małżonką o szarpanie iey.\n"
            "Sub Eodem Actu.\n"
            "Między U. Janem Chudzikowskim Aktorem a pozwaną U. młynarką grzebienną wdową ato ratione długu złotych 20 za koła kute daie się dylacyi do czterech Niedziel.\n"
            "Sub Eodem Actu.\n"
            "Między Niewierną Maryanką a U. Józefem Gadowskim daie się dylacyi z obydwu stron do przyszłey środy aby świadectwo stawili pod temi terminami a osobliwie Dama na.\n"
            "W Sprawie y Akcyi między Niewierną Maryanką aktorem a pozwanym Piotrem Wolakiem ato ratione długu zł: trzech y groszy 5 które to przyznane a ośm groszy neguie... pozwani oddali na Niedzielę blisko przyszłą te złotych trzy.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 4ta post Dominicam Cantate proxima Ao 1728.\n"
            "W sprawie y Akcyi między niewierną Maryanką Aktorką a pozwanym Szymonem Kyktą ato ratione gorzałki prostey kwart 45 słodu piwnego... korcy 5 należy za gorzałkę zł 12... dał na to korce słodu za niego zł 4 gr 16 restat zł: 7... Pozwany neguie że mniey nie wziął... ma na piątek blisko przyszły wykonać iako mniey nie brał tego słodu a złotych 7 przepadł które ma oddać po wykonaney przysiędze.\n"
            "Sub Eodem Actu.\n"
            "Między Niewiernym Judą Moszkowiczem z iedney strony a niewiernym Lewkiem y Niekraszem z drugiey strony o dług..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 554,
        "plik": "35_40_0_1_26_554_2063906.jpg",
        "pagina": "fol. 272r (272)",
        "rok": 1728,
        "kategoria": "Ugoda / Inkwizycja / Intromisja / Dekret",
        "osoby_i_podmioty": "Juda Moszkowicz [Juda Moszkowicz]; Lewko [Lewko]; Wojciech Koza [Koza]; Szymon Wiatrek [Wiatrek]; Stanisław Wiatrek [Wiatrek]; Paweł Wiatrek [Wiatrek]; Wojciech Jardzyk [Jardzyk]; Maryanna Jardzykówna [Jardzyk]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Wilczyński [Wilczyński]; Jan Chrzanowski [Chrzanowski]; Jan Jardzyk [Jardzyk]; Jan Ślusarczyk [Ślusarczyk]; Lachman Słomowicz [Lachman Słomowicz]",
        "opis_pozycji": "Zakończenie ugody Judy Moszkowicza z Lewkiem o 40 zł; inkwizycja (piątek po Zielonych Świątkach 1728) z instancji Wojciecha Kozy — zeznanie Szymona Wiatrka o przedśmiertnym testamencie brata Stanisława Wiatrka (wóz dla młodszego brata Pawła, dla żony i teścia Wojciecha Jardzyka za rolę 25 zł, 1,5 korca grochu i tatarki); intromisja kwatery kupionej przez Wojciecha Kozę od Maryanny Jardzykówny za 26 zł (obecni burmistrzowie Wawrzyniec Pilaszkiewicz i Adam Wilczyński, pisarz Jan Chrzanowski, Szymon Wiatrek, Jan Jardzyk, woźny Jan Ślusarczyk); początek dekretu Lachmana Słomowicza przeciw Jędrzejowej młynarce grzebiennej.",
        "kwoty_podatki": "40 zł; 25 zł; 26 zł",
        "transkrypcja": (
            "272\n"
            "...tę zgodę dobrowolną między stronami która zaraz przy Urzędzie stała się takowa kopia...\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festa Pentecostes proxima Ao 1728.\n"
            "Na instancyą Uczciwego Woyciecha Kozy Inkwizyeya stała się w ten sposób którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Szymon Wiatrek tacto pectore hæc formalia recognovit Iż będąc przy śmierci Nieboszczyka Stanisława Wiatrka rodzonego brata mego który na moich rękach umarł te słowa mówił do mnie przed śmiercią: Bracia moi kochani daycież pokój żonie moiey gdyż my się z sobą oboie dorabiali kawałka chleba tylko Bratu młodszemu Pawłowi kazał dać wóz, więcey niechciał nikomu dać to zeznał. Dał Nieboszczykowi Woyciechowi Jardzykowi rodzicowi żony swoiey za pastwę roli pustey zł: 25 Grochu półkorca y tatarki Stanisław Wiatrek Brat moy.\n"
            "Actum Coram Officio Composito Crasnicen: Feria 6ta post Festa Pentecostes proxima 1728.\n"
            "Intromissya Kwatery leżącey wraz z domostwem którą to kwaterę Uczciwy Woyciech Koza Przedmieszczanin Kraśnicki z Małżonką swoią kupił u Maryanny Jardzykówny za Summę Złotych Polskich 26. Na którą Intromissyą deputowani byli z Urzędu Sławetni Mężowie: Sław. Wawrzyniec Pilaszkiewicz, Sław. Adam Wilczyński Burmistrzowie, Jan Chrzanowski Pisarz P. R. y przy innych Osobach iako to był Szymon Wiatrek, Jan Jardzyk y inni którzy tam byli przytomni mieszczanie którzy tejże wspomnianey kwatery według Prawa Maydeburskiego przez Jana Ślusarczyka sługę mieyskiego po trzy kroć obwoławszy pod zieloną rózgą oddali.\n"
            "Actum Coram Officio Composito Feria 2da ante Festum S. Antonii Proxima 1728 Ano.\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem Aktorem a Pozwaną U. Jędrzejową Młynarką Grzebienną..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 555,
        "plik": "35_40_0_1_26_555_2063970.jpg",
        "pagina": "fol. 272v (272v)",
        "rok": 1728,
        "kategoria": "Dekret / Manifestacja / Komplanacja / Obdukcja",
        "osoby_i_podmioty": "Lachman Słomowicz [Lachman Słomowicz]; Kazimierz Banek [Banek]; Jan Małborski [Małborski]; Bartosz Medal [Medal]; Paweł Rymarczyk [Rymarczyk]; Adam Potokowicz [Potokowicz]; Marcin Rymarczyk [Rymarczyk]; Janowa Jardzykowa [Jardzyk]; Rymarczykowa [Rymarczyk]",
        "opis_pozycji": "Dokończenie dekretu Lachmana Słomowicza z Jędrzejową młynarką grzebienną (12 zł 15 gr oraz 7 zł — łącznie 19 zł 15 gr, przysięga w bóżnicy kraśnickiej); manifestacja Kazimierza Banka przeciw Janowi Małborskiemu o niestawienie się przed urzędem; komplanacja z 15 VI 1728 w domu prezydenta Adama Potokowicza między Bartoszem Medalem a Pawłem Rymarczykiem o 60 zł długu po nieboszczyku Marcinie Rymarczyku (20 zł zapłacone, 40 zł w 2 ratach na Wniebowzięcie NMP i na św. Bartłomiej); obdukcja ran Janowej Jardzykowej pobitej przez Rymarczykową i syna.",
        "kwoty_podatki": "12 zł 15 gr; 7 zł; 19 zł 15 gr; 60 zł; 20 zł; 40 zł",
        "transkrypcja": (
            "Sub Eodem Actu 272v\n"
            "...długu swego zł: Nro 19 gr 15 których Pozwana neguie, tylko Pozwana przyznaje złotych Nro 7. Sąd Ninieyszy Sprawy między Stronami wyrozumiawszy nakazuie aby Aktor z żoną swoią przysiągł w Bóżnicy Krasn: in hanc Juramenti rotham, iako został winien pozwany... złotych Nro 12 gr 15... który przysiągłszy ma wykonać nazaiutrz po św. Janie Chrzcicielu... z wyżey wspomnianemi zł: Nro 19 gr 15 po wykonaney przysiędze ma pozwana oddać Aktorowi eo instanti.\n"
            "Actum Coram Officio Composito Crasn: Feria 4ta post Festum S. Antonii Confessoris proxima Ao 1728.\n"
            "Stanąwszy personaliter przed Urzędem Oboim Krasn: Uczciwy Kazimierz Banek Mieszczanin Krasnicki Manifestował się przeciwko U. Janowi Małborskiemu który niesłuchał terminu z Urzędu oboiego iest Contumax. Sub Eodem Actu.\n"
            "Stała się Complanacya Roku 1728 die 15 Junii.\n"
            "Między Uczciwym Bartoszem Medalem y Małżonką iego z iedney a Uczciwym Pawłem Rymarczykiem y Małżonką iego z drugiey stała się dobrowolna Complanacya y nieodmienna w niżej opisany sposób ato ratione długu według Dekretu. Więc między sobą dawszy sobie ręce przy Urzędzie oboim w Domu Sław. P. Adama Potokowicza na ten czas Prezydenta ratione długu po Nieboszczyku Marcinie Rymarczyku złotych 60 zapłacił złotych 20 a powinien oddać złotych 40, które to pieniądze dzielą się na dwie Raty. Pierwsza Rata na Wniebowzięcie Matki Nayświętszey powinna być oddana zł: 20, a druga rata na św. Bartłomiej także zł: 20, a inquantum by nie oddał zupełną summę to iest złotych 60 Uczciwy Paweł Rymarczyk powinien oddać Sąd Ninieyszy oboim nakazuie.\n"
            "Sub Eodem Actu.\n"
            "Obductio Uczciwey Jardzykowey Janowey która takowe pokazała rany naprzód ręka Lewa stłuczona nad łokciem spuchła y sina... na dłoni... w głowę y sama Rymarczykowa y z synem swoim trzymaiąc włosy dobiła y targała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 556,
        "plik": "35_40_0_1_26_556_2063996.jpg",
        "pagina": "fol. 273r (273)",
        "rok": 1728,
        "kategoria": "Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Maryanka Moszkowiczowa [Moszkowicz]; Abram Moszek [Abram Moszek]; Pinkwas Dawidowicz [Pinkwas Dawidowicz]; Stanisław Relianek [Relianek]; Sebestyjan Bartoszek [Bartoszek]; Adam Tokarczyk [Tokarczyk]; Krzysztof Rogatek [Rogatek]",
        "opis_pozycji": "Protestacja (po św. Janie Chrzcicielu 1728) wdowy Maryanki Moszkowiczowej z synem Abramem Moszkiem przeciw Pinkwasowi Dawidowiczowi o wbudowanie się na drogę publiczną między domem Pinkwasa a placem Zydowskim; inkwizycja (środa po św. Piotrze i Pawle 1728) z instancji Stanisława Relianka — zeznanie 1. świadka Sebestyjana Bartoszka o kłótni u Jakuba na gospodzie z Adamem Tokarczykiem i Krzysztofem Rogatkiem (rzucenie oskarżeń o czarownicę i proch pod podeszwą).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "273\n"
            "Actum Coram Off. Composito... Feria 6ta post Festum S. Joannis Confessoris proxima Anno 1728.\n"
            "Przed tymże Urzędem y Aktami ninieyszemi Oboiemi stanąwszy Niewierna Maryanka Moszkowiczowa wdowa z synem Abramem Moszkiem solennie protestowali się naprzeciw Niewiernemu Pinkasowi Dawidowiczowi oto iż Pinkas Dawidowicz wbudował się w drogę publiczną leżącą między Domami Pinkasa Dawidowicza y Placem protestantów nazwanym Zydowski, gdzie protestanci posłali... Burmistrzowskiej i woytowskiej aby się nieważył budować do rozprawy między sobą, on tego niesłuchał gdzie y Urząd condepenował narazuiący protestantów...\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cras: Feria 4ta post Festum Sancti Petri et Pauli Apostolorum Proxima 1728.\n"
            "Na instancyą Uczciwego Stanisława Relianka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Sebestyjan Bartoszek Sub Juramento hæc Formalia recognovit Ia w dzień Niedzielny siedząc u Jakuba na Gospodzie tamże zgadali strony Czarownic Adam Tokarczyk powiadał o Czarownicy co za czarownica... na Towarzyszach, tam także siedząc przy... na Rzeczyce y z żoną swoią pytał go... widziałeś z Mastarz... oraz... Miasta zrobiwszy na tory... co Adam Tokarczyk do niego rzekł iam tego niewidział ani... o tym powiadam... rzekł do niego ponieważ niewidziałeś to lepiey y ludzi przy sobie nie zabawiaj, Krzysztof Rogatek przyszedłszy do Tokarczyka rzekł do niego że ludzi nieznieważay, a On mu odpowiedział że idź y ty dziadu do Diabła, potem Relianek przyszedł rzekł do Tokarczyka że to tego z nieważasz y karzesz do Diabła to iusz nikt dobry nie idzie tylko ty sam... sprawit poczęli się między sobą wadzić, Relianek rzekł że ia sobie takie mogę zrobić iak ten proch co pod podeszwą stoi y kopnął nogą o ziemię, na to odpowiedział Tokarczyk że ponieważ... ale ty sam z... obura nie stoi cały..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 557,
        "plik": "35_40_0_1_26_557_2063846.jpg",
        "pagina": "fol. 273v (273v)",
        "rok": 1728,
        "kategoria": "Dekret / Wizja / Obdukcja",
        "osoby_i_podmioty": "Wawrzyniec Koza [Koza]; Wojciech Koza [Koza]; Zofia Celejowa [Celej]; Maryanna Celejówna [Celej]; Jan Celej [Celej]; Wojciech Celej [Celej]; Marcin Celej [Celej]; Wojciech Kawka [Kawka]; Kasper Frankiewicz [Frankiewicz]; Adam Potokowicz [Potokowicz]; Adam Wilczyński [Wilczyński]; Jan Grymuza [Grymuza]; Andrzej Zdyb [Zdyb]; Jan Chrzanowski [Chrzanowski]; Jakub Trojczak [Trojczak]; Stanisław Rzatkowski [Rzatkowski]; Andrzej Pasionek [Pasionek]; Tomasz Młynarczyk [Młynarczyk]; Tomasz Gołąb [Gołąb]; Szymon Wiatrek [Wiatrek]; Eliasz Bratuła [Bratuła?]",
        "opis_pozycji": "Dokończenie zeznania Sebestyjana Bartoszka; dekret Wawrzyńca i Wojciecha Kozów oraz Zofii Celejowej wdowy z córką Maryanną przeciw Janowi i Wojciechowi Celejom o spadek po zmarłym Marcinie Celeju; wizja gruntowa (poniedziałek po św. Piotrze i Pawle 1728) w sprawie Wojciecha Kawki o zagrodzenie w Błoniu / wygonie (obecni z urzędu: wójt Kasper Frankiewicz, burmistrzowie Adam Potokowicz i Adam Wilczyński, ławnicy Jan Grymuza i Andrzej Zdyb, pisarz Jan Chrzanowski oraz mieszczanie Jakub Trojczak, Stanisław Rzatkowski, Andrzej Pasionek, Tomasz Młynarczyk, Tomasz Gołąb, Szymon Wiatrek); obdukcja ran Eliasza Bratuły (piątek po św. Kilianie 1728).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "273v\n"
            "...do siebie na obiad ani na wieczerzą niechcąc za co mię to się napije.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Wawrzyńcem y Woyciechem Kozami y Zofią Celeiową Wdową y Córką Maryanną Kozą Aktorami a Pozwanemi Janem y Woyciechem Celeiami ato ratione Sukcessyi pozostałey po Nieboszczyku Marcinie Celeiu... Sąd ninieyszy sprawy między stronami przesłuchawszy... oświadczył aby pozwani cokolwiek iest pozostałego po Nieboszczyku Marcinie iak zboża... dzielili... z oddania... podatki które należały... do Ratusza płacić będą powinny... także do Dworu Skutki... z dziatkami swemi zaś swoią pieniędzy... ieżeliby miał Woyciech Celey iaką turbacyą od Aktorów lub od kogo kolwiek to będzie powinien odprzysiądz.\n"
            "Actum Coram Officio Composito Crasnicensi Feria 2da post Festum SS. Appostolorum Petri et Pauli 1728.\n"
            "Od Urzędu y Akt ninieyszych oboich Rzeczypospolitey Kraśnickich personaliter stanąwszy Uczciwy Woyciech Kawka żądał po ninieyszym Urzędzie aby kondescendował na Wizyą do Błonia... jego któremu wyszli Uczciwi Jakub Trojczak, Stanisław Rzatkowski, Andrzej Pasionek, Tomasz Młynarczyk... Urząd ninieyszy na tę Wizyą Kondescendował: Sławetni Mężowie Kasper Frankiewicz Wóyt, Adam Potokowicz, Adam Wilczyński Burmistrze, Jan Grymuza, Andrzej Zdziebłowski Ławnicy, Jan Chrzanowski Pisarz, Uczciwi Tomasz Gołąb, Szymon Wiatrek którzy zeszedszy do pomienioney szkody uznali że Uczciwy Woyciech Kawka ogrodził się niesłusznie w błoniu alias wygonie gdzie mu Urząd wymierzył iako się ma pogrodzić, iednak Urząd... postanowił iż wielka krzywda ludziom wszystkim... ponieważ ludzi starszych aby postawić wedle dawnego zwyczaju aby było wymierzone...\n"
            "Actum Coram Officio Composito Jurato Crasn: Feria 6ta post Festum S. Kiliani proxima 1728 Ano.\n"
            "Obductio Vulnerum Niewiernego Eliasza Gryulika [lub Bratuły] który takowe pokazał rany: na lewey stronie na farcy... na boku... na członku rana przecięta samym wąsem od bicia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 558,
        "plik": "35_40_0_1_26_558_2063874.jpg",
        "pagina": "fol. 274r (274)",
        "rok": 1728,
        "kategoria": "Komplanacja / Dylacja / Protestacja",
        "osoby_i_podmioty": "Kazimierz Sokorski [Sokorski?]; Antoni Chudy [Chudy]; Andrzej Sadowski [Sadowski]; Adam Potokowicz [Potokowicz]; Kazimierz Stachowicz [Stachowicz]; Szymon Dudek [Dudek]; Jan Potokowicz [Potokowicz]; Maryasz Barcewicz [Barcewicz?]",
        "opis_pozycji": "Komplanacja (po św. Kilianie 1728) Kazimierza Sokorskiego [?] z Antonim Chudym, który zadał Sokorskiemu złodziejstwo (Chudy publicznie przeprosił, wadium 14 grzywien i degradacja z kupiectwa oraz 4 niedziele więzienia); dylacja (piątek po św. Małgorzacie 1728) Andrzeja Sadowskiego z Jakubem... o zadanie niepoczciwego wyrazu; protestacja prezydenta Adama Potokowicza przeciw starszemu cechmistrzowi szewskiemu, podcechmistrzowi oraz Kazimierzowi Stachowiczowi i Szymonowi Dudkowi (z synem Janem Potokowiczem cechmistrzem — o narzucenie Maryasza Barcewicza? i pobicie syna w rezydencji).",
        "kwoty_podatki": "14 grzywien",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasnicensi post Festum S. Kiliani proxima 1728. 274\n"
            "Między Uczciwym Kazimierzem Sokorskim z iedney a Uczciwym Antonim Chudym z drugiey strony stała się Komplanacya w niżej opisany sposób iż Antoni Chudy zadał niesłusznie Kazimierzowi Sokorskiemu złodzieystwo iakoby miał w Żydowie spodnie karmazynowe ukraść ale się to pokazało na Motyńca... czego mu deklaruie Antoni Chudy... że Kazimierz Sokorski... przed Urzędem y kolegach swoich przeprosił. Vadium inquantum by temu Kazimierzowi Sokorskiemu o niepoczciwość y złodzieystwo gdzie by kolwiek zadane było iako na Jarmarkach w Miasteczkach... Sąd Ninieyszy nakazuie... Czternaście grzywien y z tego kupiectwa degradowany będzie, powinien y więzienia Niedziel Cztery koszta prawne aby Kazimierzowi Sokorskiemu oddane były.\n"
            "Actum Coram Officio Jurato Composito Crasnicensi Feria 6ta post Festum S. Margarethae V. et Martyris proxima ano 1728.\n"
            "Między Uczciwym Andrzeiem Sadowskim Aktorem a pozwanym Jakubem... ratione zadania niepoczciwego y zniewagi daie się dylacyi do przyszłego blisko poniedziałku aby strony obiedwie stanęły na termin naznaczony bez pozwów pod temi terminami.\n"
            "Sub Eodem Actu.\n"
            "Protestacya Sław. P. Adama Potokowicza na ten czas Prezydenta Krasn: który z wielkim żalem solennie się protestował przeciw Starszemu Cechmistrzowi Szewskiemu y Podcechmistrzowi tegoż rzemiosła y przeciw Uczciwym Kazimierzowi Stachowiczowi y Szymonowi Dudkowi którzy nie szanuiąc iako Oyca swego Sław. Jana Potokowicza Cechmistrza y ze swym Podcechmistrzem y wyżey pomienionemi osobami poszli do niego aby człowieka imieniem nazywanego Maryasza Barcewicza szewca... pobił tegoż zagodzili y syna swoiego osobą chodzili do syna swego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 559,
        "plik": "35_40_0_1_26_559_2064029.jpg",
        "pagina": "fol. 274v (274v)",
        "rok": 1728,
        "kategoria": "Obdukcja / Dylacja / Protestacja",
        "osoby_i_podmioty": "Adam Potokowicz [Potokowicz]; Stanisław Relianek [Relianek]; Jakub Żyłka [Żyłka?]; Andrzej Łożczyna [Łożczyna?]; Wojciech Tokarz [Tokarz]; Adam Tokarczyk [Tokarczyk]; Zofia Szymonowa [Szymonowa]; Stanisław Pyzek [Pyzek]",
        "opis_pozycji": "Dokończenie protestacji Adama Potokowicza; obdukcja ran Stanisława Relianka (przed św. Marią Magdaleną 1728: lewa ręka, łopatka, lewa noga, podarty granatowy żupan); dylacja Jakuba Żyłki [?] z Andrzejem Łożczyną [?] młynarzem grzebiennym na czas robót żniwnych; protestacja ławnika Wojciecha Tokarza (środa po św. Wawrzyńcu 1728) przeciw Adamowi Tokarczykowi o zelżenie i zagnanie świń na suchyńskie pole; początek obdukcji Zofii Szymonowej przeciw Stanisławowi Pyzkowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "274v\n"
            "...w rezydencyi ciężko znieważyli którzy mówili że... w konfraterni co on robi na wsi rzemieślników albo dworze... roznosił od siebie po Żydach... Sław. Panami słowami znieważyli.\n"
            "Actum Coram Officio Composito Jurato Feria 2da ante Festum S. Mariae Magdalenae proxima Ao 1728.\n"
            "Obductio Vulnerum Honesti Stanislai Relianek który takowe przed Sądem Oboim pokazał rany: Lewa ręka począwszy od pięści spuchła sina y krwią zaszła, aż za łokieć dalej od łokcia sinych... na łopatce sinych razów sześć. Item na nodze Lewey pokazał razów sinych pięć na chromey pięście. Żupan granatowy stary podarty na Lewey pole. Na co Stanisław Relianek na te rany zadane bardzo przed Sądem litował y żalił się.\n"
            "Sub Eodem Actu.\n"
            "Między Uczciwym Jakubem Żyłką Aktorem a pozwanym Andrzejem Łożczyną Młynarzem Grzebiennym daie się dylacya ab Actu hodierno aż po robotach żniwnych a to ratione zniewagi wielkiey między sobą uczynioney we młynie. Sąd Ninieyszy Oboiny Krasnicki stronom obu ma na skazanie aby się więcey nie wadzili y zniewagi takiey nie wznawiali aż do rozprawy do Aktu naznaczonego.\n"
            "Actum Coram Officio Composito Jurato Crasn: Feria quarta post Festum S. Laurentii 1728.\n"
            "Przed Urzędem y Aktami stanąwszy personaliter Sław. Woyciech Tokarz Ławnik R. K. solennie się protestował przeciw Uczciwemu Adamowi Tokarczykowi iż on zapomniawszy Boiaźni Bożey słowami nieuczciwemi iako Aktora tak y żonę iego... znieważył, Matkę Ojców ich zmarłych z grobów poruszał y inne co mógł wymyślić słowa nieuczciwe wołał, świnie zaiąwszy ze wsi zagnał aż na suchyńskie pole w zboże na co protestant do Aktu przyszłego obliguie się stawić świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Obductio Vulnerum Uczciwey Szymonowey starey... przeciwko Stanisławowi Pyzkowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 560,
        "plik": "35_40_0_1_26_560_2064114.jpg",
        "pagina": "fol. 275r (275)",
        "rok": 1728,
        "kategoria": "Obdukcja / Manifestacja / Dekret",
        "osoby_i_podmioty": "Zofia Szymonowa [Szymonowa]; Fait Joskowicz [Fait Joskowicz]; Złotnik Faitowicz [Złotnik Faitowicz?]; Matyjasz Mariańczyk [Mariańczyk]; Matyjasz Kruczek [Kruczek]",
        "opis_pozycji": "Dokończenie obdukcji Zofii Szymonowej (3 rany, potłuczona noga); solenna manifestacja żyda Faita Joskowicza krawca i obywatela kraśnickiego przeciw własnemu synowi Złotnikowi (który bił ojca, wytargał pół brody, zadał 3 rany w głowę, najechał go na drodze do Janowca z czeladzią i przywiózł z Lublina od starszych lubelskich list libertacyjny do synagogi kraśnickiej); początek dekretu (sobota przed św. Bartłomiejem 1728) Matyjasza Mariańczyka z żoną przeciw Matyjaszowi Kruczkowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "275\n"
            "...chromey pięście na... Item na lewey... pokazywała przed... na plecach... w podołku...\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem Woytowskim przysięgłym Krasnickim stanąwszy personaliter Niewierny Fait Joskowicz Krawiec y obywatel Kraśnicki solennie manifestował się przeciwko Synowi swemu Złotnikowi który zapomniawszy Boiaźni Bożey y miłości bliźniego Manifestanta bił kaliczył, za brodę targał y połowę brody wyrwał, o ziemię uderzywszy... w głowę trzy rany uczynił z tego pobicia Manifestant u cyrulika dwie Niedzieli kuruye się, aż do tego czasu na terazy narzeka, do tego Manifestanta roboty zbawił który bez trzy Cwierci Roku z gotowego z dziećmi żył a na czas Jurey Rzemieślnicki czekał na te kilka Niedziel kiedy się robota zaczyna krawiecka przed suknami żydowskiemi y radnemu na robotę do Janowca zastąpili Manifestantowi na drodze y pobili na błoniu przedmiejskim y tak pobity musiał się nazad do Domu zwrócić. Gdzie według ich Praw delegowany był u starszych według Dekretu... wywiózł sobie Libertacyą do Synagogi Kraśnickiey że bez tego Dekretu nic nie było. A Manifestant kontentował się tym Dekretem starszych Kraśnickich y o to reię Manifestuie na co Manifestant obliguie się Inkwizycyą stawić...\n"
            "Actum Coram Officio Composito die Sabbathi ante Festum S. Bartholomaei proxima Ao 1728.\n"
            "W sprawie między U. Matyjaszem Mariańczykiem y Małżonką iego Aktorami a pozwanym U. Matyjaszem Kruczkiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 561,
        "plik": "35_40_0_1_26_561_2063714.jpg",
        "pagina": "fol. 275v (275v)",
        "rok": 1728,
        "kategoria": "Dekret / Elekcja",
        "osoby_i_podmioty": "Matyjasz Mariańczyk [Mariańczyk]; Matyjasz Kruczek [Kruczek]; Stanisław Bałas [Bałas?]; Adam Wilczyński [Wilczyński]; Adam Potokowicz [Potokowicz]; Jan Potokowicz [Potokowicz]; Marcin Stachowicz [Stachowicz]; Mikołajewski [Mikołajewski?]",
        "opis_pozycji": "Dokończenie dekretu Matyjasza Mariańczyka przeciw Matyjaszowi Kruczkowi i Stanisławowi Bałasowi [?] o korzec żyta i 3 zł 25 gr (2 grzywny, 3 dni więzienia i przeprosiny); elekcja z 23 sierpnia 1728 r. (wigilia św. Bartłomieja): «Tegoż dnia odebrał Sławetny Pan Adam Wilczyński Prezydencyą od Sławetnego P. Adama Potokowicza», oraz wybranie szafarzy do wybierania pogłównego na wrzesień: Jana Potokowicza radnego i Marcina Stachowicza ławnika; początek relacji Jmci Pana Rotmistrza o oddaniu konia Jmci Panu Mikołajewskiemu [lub Miłkowskiemu].",
        "kwoty_podatki": "3 zł 25 gr; 2 grzywny",
        "transkrypcja": (
            "275v\n"
            "...Stanisławem Bałasem ato ratione na korzec żyta... miała upomnieć żona Matyjasza Kruczka ia powiedział przed nim Stanisław Bałas że korzec żyta... 3 zł gr 25... Aktorom złotych 3... Sąd Ninieyszy między stronami wysłuchawszy y dobrze skrutyniowawszy nakazuie aby Aktorka w blisko przyszłą środę przysięgła... za korzec pieniądze w ten czas... kiedy żyto pozwani szukali, po wykonaney przysiędze Pozwani będą powinni Aktorkę oddać pieniądze zł: 3 gr 25 y koszta prawne. A za to że się powadził swywolnie w Domu Aktorów także powinni Pozwani dać grzywien 2 y więzienia po trzy dni z więzienia a wyiść nie powinni póki się przeprosić y wadium na potem aby się więcey nie wadzili.\n"
            "Actum Coram Officio Advocatiali et Scabinali Composito Jurato Crasnicensi In Vigilia ipso Festo Bartholomaei Apostoli proxima 1728 Ano ipso die 23 Augusti.\n"
            "Tegoż dnia odebrał Sławetny Pan Adam Wilczyński Prezydencyą od Sławetnego P. Adama Potokowicza.\n"
            "Tegoż Dnia Obrani są na Szafarstwo Do Wybierania Pogłównego Jesiennego na Miesiąc September nazwany w Roku ut supra Sławetni Mężowie Honesti... Sławetny Jan Potokowicz Rad[ny], Sławetny Ławnik Marcin Stachowicz aby oni fideliter odebrali Pogłowne według dyspozycyi z Regestrów.\n"
            "Actum Coram Officio Composito Jurato Crasn: Feria quarta post Festum S. Bartholomaei Apostoli proxima 1728.\n"
            "Jmci Pan Rotmistrz oddaje Konia którego konia ludzie iego złapali w polu y trzymali w stadzie między końmi na paszy oddaie go Jmci P. Mikołajewskiemu który iest ordynowany do tych koni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 562,
        "plik": "35_40_0_1_26_562_2063821.jpg",
        "pagina": "fol. 276r (276)",
        "rok": 1728,
        "kategoria": "Inwentarz / Protestacja / Dylacja / Obdukcja / Dekret",
        "osoby_i_podmioty": "Romanowski [Romanowski]; Paweł Biegajczyk [Biegajczyk]; Paweł Żydowski [Żydowski?]; Stanisław Brześ [Brześ]; Jan Potokowicz [Potokowicz]; Maryan Cegłowski [Cegłowski]; Jan Jardzyk [Jardzyk]; Wawrzyniec Rymarczyk [Rymarczyk]; Kazimierz Kaźmierski [Kaźmierski]; Grzegorz Jardzyk [Jardzyk]; Wawrzyniec Pasek [Pasek]; Kazimierz Drozd [Drozd]",
        "opis_pozycji": "Opis maści i znaków konia Jmci Pana Mostka Trybunalskiego; widzenie protestacji szlachetnego Pana Romanowskiego przeciw Pawłowi Biegajczykowi o zniewagę na targu; dylacja między Pawłem Żydowskim [?] a Stanisławem młynarzem podmiejskim o pobicie żony; widzenie protestacji Jana Potokowicza przeciw Maryanowi Cegłowskiemu; obdukcja ran Jana Jardzyka przeciw Wawrzyńcowi Rymarczykowi; dekret (piątek po św. Bartłomieju 1728) Kazimierza Kaźmierskiego przeciw Grzegorzowi Jardzykowi o zaginioną świnię (świadkowie Wawrzyniec Pasek i Kazimierz Drozd).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "276\n"
            "które konie są Jmci Pana Mostka Trybunalskiego ze Koniuszego. Ten koń iest takowey Maści znaku żadnego niemaiący na sobie: iest maści żabelowatey, oczy białe, iakby... grzywa po części wypadła samym środkiem tylko na bok wisi.\n"
            "Sub Eodem Actu.\n"
            "Videnda Protestationis Szlachetnego Pana Romanowskiego Przeciwko Uczciwemu Pawłowi Biegajczykowi, ato ratione zniewagi y wielkiey publiki podczas targu między ludźmi na co wielki tumult ludzi zbiegał się na tę publikę, co daley Protestanta in Actis pokaże Inkwizycya.\n"
            "Sub Eodem Actu.\n"
            "Między Uczciwym Pawłem Żydowskim [lub Jankiem?] Aktorem a Pozwanym Stanisławem Młynarzem Podmeyskim z Małżonką Jego daie się Dylacyi do Piątku blisko przyszłego ato ratione pobicia żony Aktora y zniewagi aby z obu stron świadectwo stawili sub termino.\n"
            "Sub Eodem Actu.\n"
            "Videnda Protestationis Sławetnego Pana Jana Potokowicza przeciwko Uczciwemu Maryanowi Cegłowskiemu ato ratione zniewagi w Rynku między ludźmi y publiki wielkiey czego Protestant... in Judicio będzie się upominał.\n"
            "Sub Eodem Actu.\n"
            "Obductio Vulnerum Honesti Joannis Jardzyk który pokazał takową ranę na gambie... na prawey skroni... rana na boku prawym... czemu daie winę Uczciwemu Wawrzyńcowi Rymarczykowi.\n"
            "Actum Coram Officio Composito Jurato Crasn: proxima Feria 6ta post Festum S. Bartholomaei Apostoli 1728.\n"
            "W sprawie y Akcyi między U. Kazimierzem Kaźmierskim Aktorem a Pozwanym Grzegorzem Jardzykiem ato ratione świni zginioney. Sąd Ninieyszy... wysłuchawszy... nakazuie... aby Aktor sam... przysiągł, a Pozwany aby na tydzień do więzienia poszedł po wykonaney przysiędze... y świnię oddał.\n"
            "Sub Eodem Actu.\n"
            "Testes strony U. Wawrzyniec Pasek... Kazimierz Drozd hæc formalia recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 563,
        "plik": "35_40_0_1_26_563_2064078.jpg",
        "pagina": "fol. 276v (276v)",
        "rok": 1728,
        "kategoria": "Przysięga / Protestacja / Poręczenie / Manifestacja",
        "osoby_i_podmioty": "Kazimierz Kaźmierski [Kaźmierski]; Kazimierzowa Pielaszkiewiczowa [Pilaszkiewicz]; Jan Jardzyk [Jardzyk]; Wojciech Jardzyk [Jardzyk]; Bartłomiej Rzadkowski [Rzadkowski]; Szymon Frankiewicz [Frankiewicz]; Stanisław Relianek [Relianek]; Walenty Tokarczyk [Tokarczyk]; Stanisław Zdyb [Zdyb]; Paweł Żurawski [Żurawski]",
        "opis_pozycji": "Przysięga (poniedziałek po św. Augustynie 1728) Kazimierza Kaźmierskiego z małżonką i Kazimierzowej Pielaszkiewiczowej o zaginioną świnię przeciw Janowi Jardzykowi (wadium 6 grzywien i tydzień więzienia); protestacja Wojciecha Jardzyka i Bartłomieja Rzadkowskiego przeciw Janowi Jardzykowi o napaść; poręczenie Szymona Frankiewicza i Stanisława Relianka za Walentego Tokarczyka (wywiedzenie poddanego ze wsi Popkowic); manifestacja Szymona Frankiewicza przeciw Stanisławowi Zdybowi o niestawienie się do sądu; początek zeznania Pawła Żurawskiego (przed Narodzeniem NMP 1728).",
        "kwoty_podatki": "6 grzywien",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 2da post Festum Sancti Augustini Episcopi proxima Anno 1728. 276v\n"
            "Uczciwy Kazimierz Kaźmierski y z Małżonką swoią według Dekretu ferowanego sub Actu Feria 6ta post Festum S. Bartholomaei Apostoli przysięgli in hanc Juramenti Rotham iako własna świnia nasza własna iest u Jana Jardzyka która się zginęła... na Kaźmierskiego y Pielaszkiewiczową przysięgły na te słowa iak słyszały kiedy... Jana Jardzyka na Miedzy swego że ty... świnie... przechodził.\n"
            "Sub Eodem Actu.\n"
            "Vadium między Stronami Kazimierzem Kaźmierskim y Małżonką Jego y Janem Jardzykiem y Małżonką któraby strona stronie okazyi dała... maią dać Grzywien 6 per medium stronie y sądowi y więzienia tydzień.\n"
            "Sub Eodem Actu.\n"
            "Uczciwi Woyciech Jardzyk, Bartłomiey Rzadkowski skarżyli Jana Jardzyka... napastował iako się niema miec na Kaźmierskich y Małżonkę swoią.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem y Aktami Oboiego Urzędu przysięgłego Kraśnickiego personaliter stanąwszy Sław. Szymon Frankiewicz... y U. Stanisław Relianek wyręczyli U. Walentego Tokarczyka z więzienia do Tygodnia, który to pomieniony Tokarczyk według Inkwizycyi wysłuchaney wywieść poddanego ze wsi Popkowic, w którym tygodniu dał rękę... iako się powinien starać będzie oto aby się o nim wywiedział, inquantum zaś po wyjściu tygodnia nie wywiedzie się Rękoimia wolna ma być a Tokarczyk do dalszey decyzyi Skarbowey ma na więzienie zapięcie.\n"
            "Sub Eodem Actu.\n"
            "Sławetny P. Szymon Frankiewicz solennie przed Urzędem Oboim manifestował się przeciwko U. Stanisławowi Zdybowi Przedmieszczaninowi Kraśnickiemu iż on nie stanął do sądu na termin naznaczony.\n"
            "Actum Feria 2da ante Festum B. M. Virginis Nativitatis proxima 1728.\n"
            "Paweł Żurawski ze wsi Rzeczycy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 564,
        "plik": "35_40_0_1_26_564_2063836.jpg",
        "pagina": "fol. 277r (277)",
        "rok": 1728,
        "kategoria": "Inkwizycja / Protestacja / Przysięga",
        "osoby_i_podmioty": "Paweł Żurawski [Żurawski]; Abramek [Abramek?]; Franciszek Wróblewski [Wróblewski?]; Jan Potokowicz [Potokowicz]; Kazimierz Kaźmierski [Kaźmierski]; Judyta Kaźmierska [Kaźmierski]; Kazimierzowa Pielaszkiewiczowa [Pilaszkiewicz]",
        "opis_pozycji": "Dokończenie zeznania Pawła Żurawskiego (wtargnięcie Żyda z szablą do domu, rąbanie po izbach i komorze); protestacja (wtorek w wigilię Narodzenia NMP 1728) Franciszka Wróblewskiego [?] kotlarza przeciw Janowi Potokowiczowi cechmistrzowi kowalskiemu o zniewagę w cechu, zdjęcie czapki, uderzenie przez najmłodszego w cechu i zarzut że jest chłopcem a nie wyzwolonym; wykonanie przysięgi Kazimierza Kaźmierskiego z żoną Judytą i Kazimierzową Pielaszkiewiczową o ukradzioną świnię.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "277\n"
            "...Żyda Abramka... pod kluczem... sub Juramento zeznał że kołatali... y wołał otwórz goście iakby żyd na mnie... otwórz sam niechciał otworzyć. Nocowała na ten czas stara Białogłowa w tymże Domu żyd na nią wołał Gospodarz aby otworzyła ale nie byli wszyscy... taż stara białogłowa otworzyła iak tylko otworzyła zaraz tenże żyd z szablą po izbach aż do kumory powchodził a on z szablą po izbie pokumonie po ławach po stole y gdzie się mu podobało. Nic więcey nie widziałem co się daley działo.\n"
            "Actum Feria Tertia in Vigilia Nativitatis B. M. Virginis proxima 1728 Ano.\n"
            "Do Urzędu y Akt Ninieyszych Woytowskich Ławniczych Przysięgłych Kraśnickich stanąwszy personaliter Uczciwy Franciszek Wróblewski Kotlarz solenniter z wielkim żalem Protestował się przeciwko Sławetnemu Janowi Potokowiczowi Cechmistrzowi Kunsztu Kowalskiego że on zapomniawszy Boiaźni Bożey y miłości Bliźniego poczciwości powagi swoiey Cechowey słowami nieuczciwemi Protestanta znieważył niewinnie, insuper czapkę kazał Protestantowi zdjąć a zaraz za tym okiem kazał Najmłodszemu w Cechu Protestantowi w gębę policzek dać, nad to ieszcze Jan Potokowicz Cechmistrz plus ultra postąpiwszy sobie, gdyż Protestantowi zadał żeby miał być chłopiec a nie wyzwolony z Magistrów.\n"
            "Sub Eodem Actu.\n"
            "Według Dekretu ferowanego sub Actu Feria 6ta post Festum S. Bartholomaei Uczciwy Kazimierz Kaźmierski y z Małżonką Swoią Judytą y Kazimierzowa Pielaszkiewiczowa ato ratione ukradzioney świnie Przysięgę wykonali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 565,
        "plik": "35_40_0_1_26_565_2064012.jpg",
        "pagina": "fol. 277v (277v)",
        "rok": 1728,
        "kategoria": "Obdukcja / Wizja / Dylacja / Dekret",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Bartłomiej Relianek [Relianek]; Paweł Wiatrek [Wiatrek]; Kazimierzowa Pielaszkiewiczowa [Pilaszkiewicz]; Jan Jardzyk [Jardzyk]; Szymon Frankiewicz [Frankiewicz]; Andrzej Zdyb [Zdyb]; Jan Chrzanowski [Chrzanowski]; Błażej Stachowicz [Stachowicz]; Stanisław Biegaj [Biegaj]; Józef Tyrawski [Tyrawski]; Łukasz Wójcik [Wójcik]; Leybuś Herszkowicz [Leybuś Herszkowicz]; Stanisław Bałas [Bałas?]",
        "opis_pozycji": "Obdukcja (24 IX 1728) złamanej prawej nogi Bartłomieja, małoletniego syna Stanisława Relianka przedmieszczanina kraśnickiego (zepchnięty ze szranku przez syna Pawła Wiatrka); wizja szkody w tatarce Kazimierzowej Pielaszkiewiczowej przez bydło i konie Jana Jardzyka (deputowani: były burmistrz Szymon Frankiewicz, ławnik Andrzej Zdyb, pisarz Jan Chrzanowski, oraz Błażej Stachowicz — wyceniono na 40 snopów); dylacja (po św. Michale 1728) Stanisława Biegaja przeciw Józefowi Tyrawskiemu (świadek Łukasz Wójcik); początek dekretu (po św. Franciszku 1728) Leybusia Herszkowicza przeciw Stanisławowi Bałasowi.",
        "kwoty_podatki": "40 snopów",
        "transkrypcja": (
            "Actum post Festum Sancti Mathaei Apostoli Die Dominica in Conspectu totius Magistrati Jurati Crasnicensi Factum Judicium Magno 1728 anno die 24 Septembris. 277v\n"
            "Obductio Vulnerum Uczciwego Stanisława Relianka Przedmieszczanina Kraśnickiego syna iego własnego którego właśnie na rękach swoich przyniósł do Urzędu, imię iego iest Bartłomiej małoletni u którego takowy raz iest uznany: przy Goleniu noga prawa piszczel iest złamana, daie winę uczciwemu Pawłowemu Wiatrowemu synowi iego że go zepchnął z góry na szranku y noga dostała się... synowi Uczciwego Stanisława Relianka.\n"
            "Sub Eodem Actu.\n"
            "Na wizyą w tatarce w polu będącey na pniu stojącey uczynioney przez szkodę a to od Uczciwego Jana Jardzyka który umyślnie wypuszczał świnie, konie, bydła y inny dobytek na szkodę, przeciw Kazimierzowa Pielaszkiewiczowa przed Urzędem deputowanym na tę wizyą ledwie nie sub juramento na tego Jana Jardzyka mówiła y wyznawała że on umyślnie tę szkodę w tatarce jej zrobił. Na którą to wizyą Deputowani byli z Urzędu Sławetni Mężowie Sław. Szymon Frankiewicz Przeszły Burmistrz Kraśnicki z Radziec, Sław. Andrzej Zdybiowski Ławnik Przysięgły Kraśn:, Sław. Jan Chrzanowski Pisarz Przysięgły Kraśn: przy Błażeiu Stachowiczu którzy uznali szkody w tejże rzeczonej tatarce ani mniey ani więcey na snopów czterdzieści z Dekretu.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria sexta post Festum S. Michaelis Archangeli 1728 Ao.\n"
            "Między Uczciwym Stanisławem Biegaiem Aktorem a Pozwanym Józefem Tyrawskim daie się dylacyi do środy blisko przyszłey po św. Franciszku aby tak Aktor iak y Pozwany z obydwu stron stawili świadectwo do Sądu y Aktu naznaczonego według szkody uczynioney y Łukasza Wójcika który był na tey wizyi.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum S. Francisci Confessoris 1728.\n"
            "W Akcyi między Niewiernym Leybusiem Herszkowiczem a Pozwanym Stanisławem Bałasem winien mu iego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 566,
        "plik": "35_40_0_1_26_566_2063961.jpg",
        "pagina": "fol. 278r (278)",
        "rok": 1728,
        "kategoria": "Dekret / Dylacja / Intromisja",
        "osoby_i_podmioty": "Leybuś Herszkowicz [Leybuś Herszkowicz]; Stanisław Bałas [Bałas?]; Stanisław Biegaj [Biegaj]; Grzegorz Rzeczycki [Rzeczycki]; Kazimierzowa Pielaszkiewiczowa [Pilaszkiewicz]; Jan Jardzyk [Jardzyk]; Jan Rodzic [Rodzic]; Piotr Potokowicz [Potokowicz]; Jadwiga Wołokówna [Wołok]",
        "opis_pozycji": "Dokończenie dekretu Leybusia Herszkowicza przeciw Stanisławowi Bałasowi (suma 50 zł 15 gr, przysięga w bóżnicy na Rodale na 40 zł i zwrot 10 zł 15 gr); dekret Stanisława Biegaja przeciw Grzegorzowi Rzeczyckiemu kowalowi o znieważenie żony Biegajowej (6 grzywien i tydzień więzienia); dylacja Kazimierzowej Pielaszkiewiczowej z Janem Jardzykiem; intromisja domu z ogrodem za Bramą Lubelską pod kościółkiem św. Ducha sprzedanego przez wdowca Jana Rodzica Piotrowi Potokowiczowi i Jadwidze Wołokównie za 200 zł.",
        "kwoty_podatki": "40 zł; 10 zł 15 gr; 50 zł 15 gr; 6 grzywien; 200 zł",
        "transkrypcja": (
            "278\n"
            "Gorzałki spustów 6, spust ieden po złotych 4, przyznanych półtora a o półpięta u Pozwanego sprawa... słodu piwnego kor. 2, samego zł 2, słodu gorzałczanego mielonego... z czego zł 3 gr 15. Za półtora spusta przyznanych złotych 10 gr 15, za sprzężne półpięta spusta y słód y pszennego złotych 40 Summa facit zł: 50 gr 15. Sąd Ninieyszy Sprawy z obydwu stron wysłuchawszy nakazuie aby Aktor przysiągł w Bóżnicy na Rodale w Piątek blisko przyszły na złotych 40. Po wykonaney przysiędze Pozwany powinien oddać Aktorowi zł: 10 gr 15 przyznanych. A złotych 40 Pozwany powinien będzie Aktorowi na Raty wypłacać... na Komplanacyą.\n"
            "Sub Eodem Actu.\n"
            "W Sprawie y Akcyi między U. Stanisławem Biegaiem Aktorem a Pozwanym Grzegorzem Rzeczyckim Kowalem ato ratione zniewagi żony... iako przeklinała Biegałowa... Sąd ninieyszy sprawy między stronami przesłuchawszy nakazuie aby się strony pojednały eo instanti, a ponieważ vadium na potem która strona stronie do dalszey kłótni dała ma dać Grzywien 6 per medium stronie y sądowi y więzienia tydzień.\n"
            "Sub Eodem Actu.\n"
            "W Sprawie między Uczciwą Kazimierzową Pielaszkiewiczową Aktorką a pozwanym Janem Jardzykiem daie się dylacyi do piątku blisko przyszłego aby Aktorka stawiła świadectwo iako... pozwanego.\n"
            "Sub Eodem Actu.\n"
            "Intromissya Domu z Ogrodem leżącym Za Bramą Lubelską Pod Kościołkiem S. Ducha nad Drogą który to Dom z ogrodem będącemu Naturalnym sposobem przy własnym... z jego pieniędzy wybudowany to iest Uczciwemu Janowi Rodzicowi Wdowcowi który ten dom sprzedał Uczciwemu Piotrowi Potokowiczowi y Jadwidze Wołokównie Małżonkom y ich Sukcessorom za Summę Złotych Polskich Currenti Moneta in Regno Złotych Dwieście Nro 200 na którey Intromissyi z Urzędu Deputowani byli Sławetni Mężowie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 567,
        "plik": "35_40_0_1_26_567_2063922.jpg",
        "pagina": "fol. 278v (278v)",
        "rok": 1728,
        "kategoria": "Intromisja / Donacja",
        "osoby_i_podmioty": "Matyjasz Kozyński [Kozyński]; Andrzej Sadowski [Sadowski]; Mikołaj Okuń [Okuń]; Andrzej Zdyb [Zdyb]; Jan Chrzanowski [Chrzanowski]; Szymon [Szymon]; Pinkwas [Pinkwas]; Bartosz Czajka [Czajka]; Jan Grymuza [Grymuza]; Ewa Grymuzowa [Grymuza]; Kazimierz Stachowicz [Stachowicz]; Ewa Stachowiczowa [Stachowicz]",
        "opis_pozycji": "Dokończenie intromisji z poprzedniego skanu (obecni burmistrz Matyjasz Kozyński, deputowany Andrzej Sadowski, ławnicy Mikołaj Okuń i Andrzej Zdyb, pisarz Jan Chrzanowski); donacja domu z ogrodem za Bramą Lubelską naprzeciw św. Ducha (między miedzami Szymona zięcia Pinkwasowego i Bartosza Czajki) uczyniona przez ławnika Jana Grymuzę i Ewę zięciowi Kazimierzowi Stachowiczowi i córce Ewie Grymuzównie (z zastrzeżeniem dożywocia dla rodziców oraz wadium 20 grzywien i 2 niedziel więzienia).",
        "kwoty_podatki": "20 grzywien",
        "transkrypcja": (
            "278v\n"
            "...Sław. Matyjasz Kozyński Burmistrz, Andrzej Sadowski Dep[utowany], Mikołaj Okuń, Andrzej Zdyb Ławnicy którzy to oddali oświadczając po trzy kroć przez woźnego Jana Ślusarczyka.\n"
            "Sub Eodem Actu infra-scripto\n"
            "Donatio Domu y Ogrodu leżących za Bramą Lubelską naprzeciw św. Ducha między miedzami z iedney strony Szymona Zięcia Pinkwasowego z drugiey strony Bartosza Czayki Tenże Superius wyrażony Dom y z ogrodem Condonował Sław: Jan Grymuza Ławnik y Ewa Małżonkowie Uczciwemu Kazimierzowi Stachowiczowi y Ewie Grymuzównie Małżonkom jako swemu Zięciowi w którym Domu mocni będą mieszkać do Wieku Swego z swemi Sukcessorami, krom Domu reparacyi pilney potrzebuje... widzieli Sław: Mężowie inferius położeni którzy byli na Intromissyi. Jednak to sobie obwarowali pomienieni Rodzice aby w tym Domu mieli pomieszkanie do czasu życia swojego o czym widząc y w niweczym obligowali się nieprzeszkadzać jako swemu Zięciowi. Pomienionego zaś Kazimierza Stachowicza Szwagier jako Młodzian y ten aby także miał skłonienie w tymże Domu do dalszego rozporządzenia między sobą y postanowienia się strony ab utraque parte zakładają między sobą Vadia którego by się miała okazya do kłótni dziać, powinna będzie ta Strona dać Grzywien irremissibiles Nro 20 y więzienia siedzieć dwie niedziele. Co iednak pomienieni Grymuzowie y z synem swym aby w niweczym nieprzeszkadzali ale za Gospodarza aby był tego Domostwa wyżey pomieniony Kazimierz Stachowicz y z Małżonką swoią y z ich Sukcessorami przy którey donacyi byli Sław. Mężowie z Urzędu deputowani..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 568,
        "plik": "35_40_0_1_26_568_2063892.jpg",
        "pagina": "fol. 279r (279)",
        "rok": 1728,
        "kategoria": "Donacja / Inkwizycja / Komplanacja",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Maryasz Rzeczycki [Rzeczycki]; Andrzej Sadowski [Sadowski]; Andrzej Edybik [Edybik?]; Mikołaj Okuń [Okuń]; Jan Potokowicz [Potokowicz]; Kazimierz Stachowicz [Stachowicz]; Jan Stachowicz [Stachowicz]; Stanisław Brześ [Brześ]; Łukasz Wójcik [Wójcik]; Józef Jardzyk [Jardzyk]; Jakub Trojczak [Trojczak]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Pyzek [Pyzek]",
        "opis_pozycji": "Dokończenie donacji z poprzedniego skanu (obecni: Wawrzyniec Pilaszkiewicz, Maryasz Rzeczycki, Andrzej Sadowski, Andrzej Edybik, Mikołaj Okuń ławnicy, Jan Potokowicz; zapis o długu i czynszach dworskich, kościelnych i miejskich dla Jana Stachowicza); inkwizycja z instancji Stanisława Brzesia młynarza podleskiego (poniedziałek przed św. Jadwigą 1728) — zeznania Łukasza Wójcika i Józefa Jardzyka o braku szkody w tatarce oraz zuchwałej odpowiedzi Jakuba Trojczaka; komplanacja Augustyna Piotrowczyka ze Stanisławem Pyzkiem o skradzionego prosiaka (przeprosiny i wadium 2 niedziele więzienia).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "279\n"
            "Sław. Wawrzyniec Pilaszkiewicz, Maryasz Rzeczycki, A. Sadowski Dep: P. Ław: A. Edybik, Mikołaj Okuń Ławnicy, U. Jan Potokowicz przy których pomienionych wyżey Osobach oddano to Domostwo. Długi zaś które by się miały znaydować na tym Domostwie dawne, te długi płacić nie powinni płacić Kazimierz Stachowicz y z Małżonką swoią. Okrom iednego Czynszu Dworskiego Podatków Mieyskich, y Widerkaufu Kościelnego tey Chałupy y Ogroda to powinien będzie oddawać U. Jan Stachowicz y z Małżonką swoią.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum S. Hedvigis 1728 Ano.\n"
            "Na Affektacyą U. Stanisława Brzesia Młynarza Podleskiego wysłuchana iest Inkwizycya będące uproszeni U. Łukasz Wuycik y z Józefem Jardzykiem od pomienionego Stanisława Brzesia na uznanie szkody w Tatarce którzy przyszedłszy do tatarki żadney szkody w niey nie widzieli gdyż była posieczona ale pokosy w swey należytości całe położone były całe z traty, y w tey tatarce żadney szkody uznać nie mogli. Co zeznał U. Łukasz Wuycik że przyszedłszy U. Jakub Trojczak do nich to powiedział alias takie responsoria oddał że będąc pytany na coś ty świnie młynarzowe bił bo oni się także obrano y bitwem że mi dokuczały świnie, y Pan Bóg mi to dał żem zabił.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem stała się Komplanacya między U. Augustynem Piotrowczykiem y Stanisławem Pyzkiem ato ratione Ars: Spormienia który parsiok pomienionemu Piotrowczykowi z kłody ukradł y dał przechować Pyzkowi, w którey sprawie przeprosił U. Piotrowczyka publicznie przy Osobach Prawnych. Jednak Urząd Vadia na potem na Pyzka zakłada takowe inquantum by się pokazało na niego żeby miał chować kradzione rzeczy powinien będzie więzienia Niedziel dwie siedzieć w stronie więzienia publicznego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 569,
        "plik": "35_40_0_1_26_569_2063939.jpg",
        "pagina": "fol. 279r (279) — dublet mikrofilmowy skanu #568",
        "rok": 1728,
        "kategoria": "Donacja / Inkwizycja / Komplanacja (Dublet)",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Maryasz Rzeczycki [Rzeczycki]; Andrzej Sadowski [Sadowski]; Andrzej Edybik [Edybik?]; Mikołaj Okuń [Okuń]; Jan Potokowicz [Potokowicz]; Kazimierz Stachowicz [Stachowicz]; Jan Stachowicz [Stachowicz]; Stanisław Brześ [Brześ]; Łukasz Wójcik [Wójcik]; Józef Jardzyk [Jardzyk]; Jakub Trojczak [Trojczak]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Pyzek [Pyzek]",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 279r (powtórne sfotografowanie strony z #568 na mikrofilmie 110405): dokończenie donacji Grymuzów dla Stachowiczów, inkwizycja Stanisława Brzesia młynarza podleskiego przeciw Jakubowi Trojczakowi oraz komplanacja Augustyna Piotrowczyka ze Stanisławem Pyzkiem.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 279r — identyczna treść jak na skanie #568]\n"
            "279\n"
            "Sław. Wawrzyniec Pilaszkiewicz, Maryasz Rzeczycki, A. Sadowski Dep: P. Ław: A. Edybik, Mikołaj Okuń Ławnicy, U. Jan Potokowicz przy których pomienionych wyżey Osobach oddano to Domostwo... Actum Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum S. Hedvigis 1728 Ano. Na Affektacyą U. Stanisława Brzesia Młynarza Podleskiego... Sub Eodem Actu. Komplanacya między U. Augustynem Piotrowczykiem y Stanisławem Pyzkiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 570,
        "plik": "35_40_0_1_26_570_2064013.jpg",
        "pagina": "fol. 279v (279v)",
        "rok": 1728,
        "kategoria": "Dekret / Dylacja / Protestacja",
        "osoby_i_podmioty": "Mikołaj Grymek [Grymek]; Leybuś Eyzykowicz [Leybuś Ayzykowicz]; Jakub Łysko [Łysko]; Józef Gołąb [Gołąb]; Adam Tokarz [Tokarz]; Marcin Pełka [Pełka]; Tomasz Gołąb [Gołąb]; Łukasz Rzepielik [Rzepielik?]; Kazimierz Stachowicz [Stachowicz]; Jan Potokowicz [Potokowicz]",
        "opis_pozycji": "Skazanie zaocznie Mikołaja Grymka na instancję Leybusia Eyzykowicza (środa przed św. Marcinem 1728: dwie grzywny i 3 dni więzienia); dylacja (poniedziałek w oktawie św. Marcina 1728) Jakuba Łyski przeciw Józefowi Gołębiowi o 2 zł powoźnego od Adama Tokarza i podwodne (świadkowie Marcin Pełka i wdowa Tokarczykowa); dylacja Tomasza Gołębia przeciw Łukaszowi Rzepielikowi [?] o pobicie; protestacja Kazimierza Stachowicza przeciw Janowi Potokowiczowi cechmistrzowi kowalskiemu [szewskiemu] o zelżenie i uderzenie pod nosem.",
        "kwoty_podatki": "2 grzywny; 2 zł",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasn: Feria Quarta ante Festum S. Martini Pontificis proxima 1728. 279v\n"
            "Będąc przypozwany U. Mikołaj Grymek na Instancyą Niewiernego Leybusia Eyzykowicza za niestawieniem się niestangł za co iest Contumax. In Cuius Contumationem decernit pœna duo Marcarum per medium Parti et Judicio y więzienia trzy dni.\n"
            "Actum Coram Officio Composito Jurato Crasn: Feria 2da infra octavam Sancti Martini Episcopi proxima 1728 Ano.\n"
            "Między Uczciwym Jakubem Łyskiem Aktorem a Pozwanym Uczciwym Józefem Gołębiem ato ratione zadania powoźnego złotych dwóch od Adama Tokarza... który mówił abyś ty posłał Podwód pod Jakuba Łyska gdyż na niego należy podwoda, w tym się daie dylacya do środy blisko przyszłey aby pozwani stawili świadectwo Marcina Pełkę y Rękałą... y dawa Tokarczykowa na powtórnego świadka na środę blisko przyszłą pod temi terminami.\n"
            "Sub Eodem Actu.\n"
            "Między Uczciwym Tomaszem Gołębiem Aktorem y Księży [Uczciwym] Łukaszem Rzepielikiem ato ratione pobicia Aktora iako obdukcya opiewa daie się dylacya stronom obiema aby... wieli Inkwizycyą na środę blisko przyszłą... między nimi ma być uczyniona do tego pobicia.\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem ninieyszym stanąwszy Uczciwy Kazimierz Stachowicz solennie z wielkim żalem protestował się naprzeciw Panu Janowi Potokowiczowi Cechmistrzowi Cechu Krasnickiego iż on zapomniawszy Boiaźni Bożey y miłości bliźniego protestanta zelżył y pobił niewinnie... pod nosem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 571,
        "plik": "35_40_0_1_26_571_2063872.jpg",
        "pagina": "fol. 280r (280)",
        "rok": 1728,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Łukasz Wójcik [Wójcik]; Tomasz Gołąb [Gołąb]; Stanisław Jedlicki [Jedlicki?]; Stanisław Biegaj [Biegaj]; Wojciech Celejczyk [Celejczyk]",
        "opis_pozycji": "Inkwizycja (piątek przed św. Katarzyną 1728) z instancji Łukasza Wójcika przeciw Tomaszowi Gołębiowi na gospodzie: zeznanie 1. świadka Stanisława Jedlickiego [?] (picie wódki u Stanisława Biegaja i Łukasza Wójcika, wyproszenie Tomasza Gołębia za naprzykrzanie się i bójka za piecem) oraz początek zeznania 2. świadka Wojciecha Celejczyka.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 6ta ante Festum Sanctae Catharinae proxima Anno 1728. 280\n"
            "Na Instancyą Uczciwego Łukasza Wóycika iest wysłuchana Inkwizycya ratione powadzenia się z Tomaszem Gołębiem na Gospodzie.\n"
            "1mus Testis Uczciwy Stanisław Jedlicki zeznał Sub Juramento hæc formalia recognovit: przyszedłem do domu moiey żony, przyszedł do mnie y prosił na półkwaterek wódki, zastaliśmy tam Tomasza Gołębia, Stanisława Biegaja, Łukasza Wóycika, pili wódkę za swe pieniądze, kupiła białogłowa u Stanisława Biegaja... poszła na stypę u Łukasza Wóycika tam sobie popradniali, Łukasz Wóycik rzekł do Stanisława Biegaja, idźtem... zaraz póydziemy, ieszcze... prosili, mówili nie idźcież... więc nie iedziem Stanisław Biegaj poszedł sam ale nie wiem dokąd bo ia niepiję się spiał tylko upiłem się tam popołudniu, Gołębiej Tomasz Gołąb rzekł do Wóycika wypraś... mnie go puszczą a później niedaleko z Łukaszem rzekł... nie ty Tomasz odejdź kiedy mi rzekł... niegdyś... sobie chłopie Gołąb rzekł tyś iest nie tuteyszy... ciągnie... to ludzie... potem przyszła później nie zaraz... Wóycik się rozgniewał y poszedł do niego, tam na to rzekł Gołębiowi Tomasz z... co z niego należy że nie miał nieść... y przeprosił po tym dość... rzekł Wóycik przyszedłszy rzekł do niego żebym nie prosił... boię go kazał aby mi go nie mawiał... żaden tak nie słyszał z Gołębiami mówił... choć go patki nie bił... poszarpał się z nim... w... od... powiedź... przyszedłszy do domu... więcey nie widziałem.\n"
            "2dus Testis Uczciwy Woyciech Celejczyk Sub Juramento hæc formalia recognovit: przyszedłem z Stanisławem Jedlickim którego prosił na półkwaterek wódki... do domku tam zastaliśmy Tomasza Gołębia Łukasza Woycika Stan: Biegaja pili wódkę z sobą... powadzili się Tomasz Gołąb z Łukaszem Woycikiem któremu mówił Gołąb za co ty patki moie wybił a swoie nie kładziesz, Łukasz Wóycik... z tem dawać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 572,
        "plik": "35_40_0_1_26_572_2063895.jpg",
        "pagina": "fol. 280v (280v)",
        "rok": 1728,
        "kategoria": "Inkwizycja / Komplanacja / Taksa / Dylacja",
        "osoby_i_podmioty": "Wojciech Celejczyk [Celejczyk]; Paweł Tokarski [Tokarski]; Jędrzej Pcion [Pcion]; Zofia Pcionowa [Pcion]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Szymon Hankiewicz [Hankiewicz?]; Wojciech Łapkowicz [Łapkowicz?]; Jan Chudy [Chudy]",
        "opis_pozycji": "Dokończenie zeznania Wojciecha Celejczyka i zeznanie 3. świadka Pawła Tokarskiego; komplanacja z własnoręcznymi krzyżykami Jędrzeja Pciona przedmieszczanina lubelskiego i jego żony Zofii z Ozyjaszem Moszkowiczem doktorem zamojskim w sprawie gorzałki i najmu mieszkania; taksa spódnicy sukiennej granatowej z katanki przerobionej przez cechmistrza krawieckiego Szymona Hankiewicza [?]; dylacja (piątek w wigilię św. Barbary 1728) Wojciecha Łapkowicza [?] przeciw Janowi Chudemu (złożenie przysięgi w kolejnym wpisie).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "280v\n"
            "...w... z... na... z... z...\n"
            "3tius Testis Uczciwy Paweł Tokarski Sub Juramento similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "Między Uczciwym Jędrzeiem Pcionem Przedmieszczaninem Lubelskim z Przedmieścia z iedney a Niewiernym Ozyjaszem Moszkowiczem Doktorowiczem Zamoyskim stała się między niemi dobrowolna Komplanacya ato ratione gorzałki... głańskiego którey zeznał Jędrzey Pcion tego koszta nie wykupił od Moszkowicza musiał gdzie indziey na mieszkanie odiechać teraz się stała... przy Komplanacyi y... że Jędrzeyowi Pcionowi y Małżonce Jego niemaią już żadney pretensyi do Moszkowicza iak teraz tak y na tym... podpisuią się nieumiejący pisać kładziemy znaki krzyża św.\n"
            "+ Jędrzey Pcion + Zofia Małżonka Jego.\n"
            "Actum Coram Officio Advocatiali... Feria 4ta in Vigilia S. Barbarae.\n"
            "Taxa Spódnice Sukienney Granatowey z Katanki przerobioney według iey iest półtora łokcia... krawiecki...\n"
            "Taxa: Sławetny Szymon Hankiewicz Cechmistrz Krawiecki taxował ją zł:...\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 6ta in Vigilia S. Barbarae Virginis et Martyris [1728].\n"
            "Między Uczciwym Woyciechem Łapkowiczem Aktorem a Pozwanym Janem Chudym... daie się Sąd Ninieyszy obydwu Dylacyi na... aby strony obiedwie stawiły się... na blisko przyszły Piątek... ten się z sprawą skończy się ich małżonki nie swarzyły żeby silentium między sobą zachowały... Które Sąd Ninieyszy... przy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 573,
        "plik": "35_40_0_1_26_573_2063952.jpg",
        "pagina": "fol. 281r (281) [przeskok do 1731 r.]",
        "rok": 1731,
        "kategoria": "Dekret / Intromisja",
        "osoby_i_podmioty": "Wojciech Łapkowicz [Łapkowicz?]; Jan Chudy [Chudy]; Maryanna Potorska [Potorska?]; Franciszek Potokowicz [Potokowicz]; Sebestyjan Turczyński [Turczyński]; Błażej Świątkowski [Świątkowski?]; Wojciech Tokarz [Tokarz]; Jan Morel [Morel?]; Andrzej Sadowski [Sadowski]",
        "opis_pozycji": "Dokończenie dekretu z poprzedniej karty (zapłata 30 zł za chałupę, przysięga 4 osób); wpis z dopisanym rokiem 1731 na górze karty (luka chronologiczna 1729–1730): dekret (środa po św. Andrzeju 1731) Maryanny Potorskiej przeciw Franciszkowi Potokowiczowi o spaloną chałupę zastawioną w 40 zł przez nieboszczyka Sebestyjana Turczyńskiego (zwolnienie z długu, prawo zabrania drzewa i intromisja na spalony plac); intromisja Maryanny Potorskiej na spalony ogród i plac (obecni burmistrz Błażej Świątkowski, ławnik Wojciech Tokarz i Jan Morel, pisarz Andrzej Sadowski).",
        "kwoty_podatki": "30 zł; 40 zł",
        "transkrypcja": (
            "1731. 281\n"
            "...co Juramentem Cztery Osoby wykonały Sąd Ninieyszy sprawę między stronami wyrozumiawszy nakazuie aby Pozwany dał Aktorowi Złotych Nro 30 eo instanti za chałupy... a inquantum by zaś nie oddał eo instanti ma iść na więzienie z którego nie wyidzie aż się zaręczy iako Aktorowi uspokoić będzie powinien. Tym Dekretem obiedwie strony kontentowały się.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum Sancti Andreae Apostoli 1731 Ano.\n"
            "W sprawie y Akcyi między Uczciwą Maryanną Potorską Aktorką a Pozwanym Uczciwym Franciszkiem Potokowiczem ato ratione chałupy którą Pozwany zastawił w złotych Nro 40 u Aktorki w którey chałupie Aktorka z Mężem swym Nieb: Sebestyjanem Turczyńskim mieszkała po śmierci zaś Męża swego dobrowolnie z tey chałupy nieuciekaiąc ani przeszkody czyniąc w Mieście nie poszła do Zadzikowa a chałupy nikomu nie oddała albo komornika w teyże Chałupie z swego ramienia nie osadziła... Sąd Ninieyszy Sprawy między stronami przesłuchawszy y one skrutyniowawszy nakazuie aby Aktorka to drzewo... nie... oddała lub Żydom lub komu innemu y na plac... wolną intromissyą na ten plac dać. Pozwany zaś interessować się nie ma... cokolwiek podupadli y na potem interessować się nie maią do tego placu.\n"
            "Sub Eodem Actu\n"
            "Intromissya Uczciwey Maryanny Potorskiey na Spalony Ogród Uczciwego Franciszka Potokowicza y na ten Plac na którym taż Chałupa stała którey według dekretu Wyżey Wyrażonego Wolno... także spalonku przedać taki y plac y już się nie maią więcey interessować do tego placu Uczciwy Franciszek Potokowicz z Małżonką swoią y Ich Sukcessorowie chyba oddawszy zł: Nro 40 które by mieli na tę Chałupę na którey Intromissyi byli Sław: Błażej Swiątkowski Bur[mistrz], Woyciech Tokarz, Jan Morel Ławnicy, Andrzej Sadowski Pisarz."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 574,
        "plik": "35_40_0_1_26_574_2063767.jpg",
        "pagina": "fol. 281v (281v)",
        "rok": 1731,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Augustyn Piotrowczyk [Piotrowczyk]; Kazimierz Łysak [Łysak]; Szymon Harabiaszek [Harabiaszek?]; Anna Kobasiówna [Kobaś?]; Wojciech Piotrowczyk [Piotrowczyk]; Leybuś [Leybuś]",
        "opis_pozycji": "Dekret (1731 r.) w sprawie Augustyna Piotrowczyka przeciw Kazimierzowi Łysakowi o sukcesję po nieboszczce żonie (z pierwszego małżeństwa z Szymonem Harabiaszkiem [?] z matki Anny Kobasiówny): rozliczenie spustoszonej chałupy (po 15 latach mieszkania bez reparacji) i kwatery pola, wypłata 13 zł dla aktora i 13 zł dla brata Wojciecha na obiad, nakaz wypłaty 8 zł przez Piotrowczyka Łysakowi, 25 zł dla dwóch synów po dojściu lat, oraz 11 zł dla Żyda Leybusia.",
        "kwoty_podatki": "13 zł; 8 zł; 25 zł; 11 zł",
        "transkrypcja": (
            "Sub Eodem Actu 281v\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym U. Kazimierzem Łysakiem ato ratione Sukcessyi po Nieboszczce Żonie swoiey która była spłodzona w powtórnem Małżeństwie z Szymonem Harabiaszkiem zrodzona z Matki Anny Kobasiówny którego to Pozwanego przypadała dwoista połowa chałupy co Pozwany mieszkaiąc przez lat pietnaście albo więcey żadney reparacyi koło tey Chałupy nieuczynił y owszem według Wizyi teraznieyszey tę chałupę spustoszył, a kwaterę zaś pola odebrał Aktor y onę zasiewa czyli Brat Jego Woyciech co pozwany dał Aktorowi zł: Nro 13 a drugich Trzynaście oddał Woyciechowi Bratu Aktora y Obiadu niesprawił za siostrę swą co według Obligacyi swoiey y Matki żony iego nieuczynił tylko Aktor wraz Obiad sprawił iak za Matkę tak y Siostrę za który Obiad y Msze Święte y inne wydatki potrącić sobie Aktor... Sąd Ninieyszy Sprawy między stronami wysłuchawszy y one skrutyniowawszy nakazuie aby Augustyn Piotrowczyk oddał Kazimierzowi Łysakowi złotych pięć [lub ośm] zaś... wytrąca się za spustoszenie chałupy... w takowey całości powinien będzie oddać według Wizyi teraznieyszey. Kwatera zaś pola który miał Obiad sprawić pozwany a nie sprawił tę kwaterę pola ma trzymać Aktor do czasu dorosłych które się zostały dwóch synów po Nieb: Siostrze Aktora którzy dorosłszy ieżeli będą chcieli swą kwaterę po Matce odebrać aby dali Aktorowi zł: Nro 25, których pieniędzy Nro 11 aby Kazimierz wypłacił a Augustyn żydowi Leybusiowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 575,
        "plik": "35_40_0_1_26_575_2064137.jpg",
        "pagina": "fol. 282r (282)",
        "rok": 1731,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Augustyn Piotrowczyk [Piotrowczyk]; Kazimierz Łysak [Łysak]; Leybuś [Leybuś]; Michał Grymuza [Grymuza]; Mikołaj Okuń [Okuń]",
        "opis_pozycji": "Dokończenie dekretu z poprzedniej karty (zapis Leybusiowi, wadium 10 grzywien i 2 niedziele więzienia); dekret (sobota po św. Andrzeju 1731) Augustyna Piotrowczyka przeciw Kazimierzowi Łysakowi o 2,5 korca owsa do siania i 4 zł 15 gr rachunków pogrzebowych po siostrze (nakaz oddania 5 korcy owsa po niedzieli); początek protestacji (poniedziałek przed św. Mikołajem 1731) cechmistrza kowalskiego Michała Grymuzy przeciw Mikołajowi Okuniowi.",
        "kwoty_podatki": "10 grzywien; 4 zł 15 gr",
        "transkrypcja": (
            "282\n"
            "...Leybusiowi aby się o tym spodziewał że będzie z Żydem zagrozonym Vadia na potem między Stronami któraby Strona Stronie miała dać iaką okazyą do zwadki ta strona ma dać Grzywien Nro 10 parti et Judicio per medium y więzienia za takową podciwością Niedziel dwie siedzieć.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Sancti Andreae Apostoli 1731 Ano.\n"
            "W sprawie y Akcyi między U. Augustynem Piotrowczykiem Aktorem a Pozwanym Uczciwym Kazimierzem Łysakiem ato ratione Owsa korcy dwóch y pół piąciu... pożyczył Aktor do siania a drugie pije dał... za Pozwanego. Pozwany sobie pretenduie za pogrzeb siostry Aktorowey iako się pokazało z rachunków zł: 4 gr 15. Sąd Ninieyszy między stronami zważywszy unikaiąc obrazy Boskiey aby strony albo ta albo ta nieprzysięgały a do tego że między niemi sprzeczka iako powiada pozwany na Aktora że mu kwatery zabraniał siać na ten czas Aktor staie... Aktor także neguie że pozwany na pogrzeb niewydał... do zł czterdziestu. Więc my ninieyszym Sądem nakazuiemy umarzaiąc wszystkie przeciwne interessa tylko aby pozwany oddał Aktorowi korcy pięć owsa co mu dał... po tey Niedzieli przyszłey.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum Sancti Nicolai Episcopi 1731 Ano.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Michał Grymuza Cechmistrz Kunsztu Kowalskiego z wielkim żalem solennie się protestował przeciw Mikołajowi Okuniowi który zapomniawszy..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert len(main_data) == 575, f"Oczekiwano 575 skanów, jest {len(main_data)}"

with open("main_data_j26_part23.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j26_part23.json: łącznie 575 skanów (dodano 25 nowych).")
