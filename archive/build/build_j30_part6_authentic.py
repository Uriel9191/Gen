#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 30 (skany 126-150 z 176, pag. 63v-75v, lata 1738-1746).
Łączy rekordy Partii 1-5 (#1-#125) z nowymi rekordami (#126-#150) do main_data_j30_part6.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part5.json", "r", encoding="utf-8") as f:
    part5 = json.load(f)

records_part6 = [
    {
        "nr_skanu": "126",
        "pagina": "pag. 63v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Michoń (wizytator); Andrzej Pionek (wizytator); "
            "Tomaszowa Młynarczykowa (wdowa, strona); Wojciechowa Kaweyska [Wojciechowa Kaweyka?] (strona); "
            "Jan Chodejowski (protestant); Maciej Fruga (pozwany); "
            "Lachmanowa Słomowiczowa (aktorka, Żydówka); Adamowa Wardężyna (wdowa, pozwana)"
        ),
        "kategoria": "Wizja urzędowa / Protestacja / Dekret",
        "opis_sprawy": "Trzy wpisy z czerwca 1738 r.: 1) wizja urzędowa Wojciecha Michonia i Andrzeja Pionka dotycząca płota podciętego przy domku pod Górami między wdową Tomaszową Młynarczykową a Wojciechową Kaweyską (nakaz oddania na połowę); 2) protestacja Jana Chodejowskiego przeciw Maciejowi Frudze o wyprowadzenie się z komornego za 4 zł przed św. Janem i lżenie żony; 3) dekret w sprawie Lachmanowej Słomowiczowej przeciw wdowie Adamowej Wardężynie o dług 13 zł 18 gr (ciąg dalszy na pag. 64).",
        "kwoty_i_podatki": "4 zł komornego (2 zł zapłacone); 13 zł 18 gr długu",
        "transkrypcja": (
            "63v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Festum Sanctorum Viti et Modesti pxa 1738 Anno\n"
            "Wizya płota podciętego na domek pod Gorami przez Mężow Urodzonych y Uczciwych Woyciecha Michonia y Andrzeja Pionka którzy uznali że z racyi tego płota na połowę dać tak Wdowie Tomaszowey Młynarczykowey iako y Woyciechowey Kaweyskiey podług słuszności.\n"
            "Sub Eodem Actu\n"
            "Stanąwszy przed tymże Urzędem y Aktami ninieyszemi Sławetny Jan Chodeyowski Solennie się protestował przeciw Uczciwemu Maciejowi Frugie o to iż wyprowadził się z komornego za zł 4 na rok ugodzonego z których 2 zł tylko zapłacił przed Św. Janem nie dosiedziawszy czasu y nad to żonę protestanta lżył y znieważał.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta post Festum Sanctorum Viti et Modesti pxa 1738 Anno\n"
            "W sprawie y Akcyi między Niewierną Lachmanową Słomowiczową Aktorką a Uczciwą Adamową Wardężyną Wdową Pozwaną ratione długu Złotych 13 y groszy 18 z którego długu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "127",
        "pagina": "pag. 64",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szaul Wigdorowicz [Szauł Wigdorowicz] (deputowany Synagogi Kraśnickiej, aktor); "
            "Mosiek Abramowicz (deputowany Synagogi Kraśnickiej, aktor); "
            "Synagoga Kraśnicka (strona); Tomasz Błaszkowicz [Tomasz Błasikowicz?] (pozwany); "
            "Marcin Kępa (nieboszczyk); Szapsa Lewkowicz (Żyd, aktor z żoną); Stanisław Kilianek (pozwany)"
        ),
        "kategoria": "Dekret / Spór o grunt / Sprawa o dług",
        "opis_sprawy": "Początek nowej księgi dekretów z 1738 r. (Laudetur Jesus Christus Amen / Liber Decretorum inceptum in Anno Domini 1738 Feria Sexta post Festum SS Trium Regum): 1) sprawa deputowanych Synagogi Kraśnickiej Szauła Wigdorowicza i Mośka Abramowicza przeciw Tomaszowi Błaszkowiczowi o chałupkę na Podwalu stojącą na okopisku żydowskim (pozwany powołuje się na nieboszczyka Marcina Kępę, który postawił ją jeszcze za pierwszej żony swojej; sąd udziela dylacji do wtorku); 2) sprawa Szapsy Lewkowicza z żoną przeciw Stanisławowi Kiliankowi o 5 zł długu i spaloną siekierę (nakaz oddania 4 zł po jarmarku bełżyckim po Gromnicach).",
        "kwoty_i_podatki": "5 zł długu (nakaz oddania 4 zł oraz zwrotu siekiery)",
        "transkrypcja": (
            "64.\n"
            "Laudetur Jesus Christus Amen\n"
            "Liber Decretorum inceptum in Anno Domini Millesimo Septingentesimo Trigesimo Octavo Feria Sexta post Festum SS Trium Regum\n"
            "W sprawie y Akcyi między Starozakonnemi Szaułem Wigdorowiczem y Mośkiem Abramowiczem Deputowanemi od Synagogi Kraśnickiey Aktorami a Pozwanym Uczciwym Tomaszem Błaszkowiczem o Chałupkę na Podwalu stojącą na Okopisku Żydowskim na którą to Chałupkę Pozwany odpowiada iż Nieboszczyk Marcin Kępa jeszcze za pierwszą Żoną swoją postawił. Sąd między Stronami dylacyą do Wtorku naznacza.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta ante Dominicam Tertiam post Festum Sanctorum Trium Regum 1738 Anno\n"
            "W sprawie y Akcyi między Starozakonnym Szapsą Lewkowiczem z Żoną swoją Aktorami a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione Złotych 5 długu y siekiery spalonej. Sąd między Stronami wyrozumiawszy nakazuie aby Pozwany Aktorowi Złotych 4 po Jarmarku Bełżyckim po Gromnicach oddał y siekierę spaloną wrócił."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "128",
        "pagina": "pag. 64v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szaułowa Wigdorowiczowa (Żydówka, aktorka); Jasiowicz (sprzedawca drabinki); "
            "Kacper Żyworowski [Kacper Zyworowski?] (pozwany z żoną); "
            "Kulikowski (towarzysz chorągwi J.K.M., aktor); "
            "Krzeczkowski [Leon Krzeczowski] (rotmistrz J.K.M.); Maciej Fruga (pozwany)"
        ),
        "kategoria": "Dekret / Sprawa o pobicie i zniewagę",
        "opis_sprawy": "Dwa dekrety z lutego 1738 r.: 1) sprawa Szaułowej Wigdorowiczowej przeciw Kacprowi Żyworowskiemu i jego żonie o drabinkę kupioną u Jasiowicza (nakaz dniowego więzienia i przeprosin); 2) sprawa towarzysza chorągwi Jmć Pana Krzeczowskiego rotmistrza J.K.M. — Jmć Pana Kulikowskiego — przeciw Maciejowi Frudze o uderzenie na akcie weselnym ('żem rozumiał że służba śpi'; nakaz więzienia, przeprosin i grzywny).",
        "kwoty_i_podatki": "Więzienie dzienne, deprekacja i grzywna",
        "transkrypcja": (
            "64v\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Secunda ante Festum Purificationis Gloriosissimae Mariae Virginis proxima 1738 Anno\n"
            "W sprawie y Akcyi między Starozakonną Szaułową Wigdorowiczową Aktorką a Pozwanym Kacprem Żyworowskim y Żoną jego o drabinkę kupioną u Jasiowicza. Sąd nakazuie Pozwanemu dniowe więzienie y aby Aktorkę przeprosił.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta post Festum Sanctae Agathae 1738\n"
            "W sprawie y Akcyi między Jmć Panem Kulikowskim Towarzyszem Chorągwi Jmć Pana Krzeczowskiego Rotmistrza J.K.M. Aktorem a Pozwanym Maciejem Frugą o uderzenie na Weselnym Akcie na co Pozwany odpowiada żem rozumiał że służba śpi. Sąd między Stronami nakazuie Pozwanemu więzienie, deprekacyą y grzywnę."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "129",
        "pagina": "pag. 65",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Brzozowski (towarzysz chorągwi J.K.M., aktor); "
            "Leon Krzeczowski (rotmistrz J.K.M.); Mikołaj Okuń (deputat Trybunału Zamoyskiego, pozwany); "
            "Franciszek Kosidło (gospodarz pocztowy); "
            "Szacha Moskowicz (Żyd, aktor); Jan Kępa (pozwany)"
        ),
        "kategoria": "Dekret / Sprawa wojskowo-miejska / Dług",
        "opis_sprawy": "Dwa wpisy z lutego 1738 r.: 1) sprawa Jmć Pana Brzozowskiego towarzysza chorągwi Leona Krzeczowskiego rotmistrza J.K.M. przeciw Mikołajowi Okuniowi deputatowi najwyższych sądów Trybunału Zamoyskiego o kłótnię przy gospodzie pocztowej u Franciszka Kosidły i dobycie szabli (nakaz więzienia dziennego, przeprosin i 3 grzywien Sądowi); 2) sprawa Szachy Moskowicza przeciw Janowi Kępie o dług 31 zł za jagły (dokończenie na pag. 65v).",
        "kwoty_i_podatki": "3 grzywny Sądowi; 31 zł długu za jagły",
        "transkrypcja": (
            "65.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Die Sabbathi post Festum Sanctae Agathae pxa 1738\n"
            "W sprawie y Akcyi między Jmć Panem Brzozowskim Towarzyszem Chorągwi Jmć Pana Leona Krzeczowskiego Rotmistrza J.K.M. Aktorem a Pozwanym Sławetnym Mikołajem Okuniem Deputatem Naywyższych Sądow Trybunału Zamoyskiego ato ratione kłótni przy Gospodzie Pocztowey u Franciszka Kosidły y przy próbie dobycia szabli. Sąd między Stronami wyrozumiawszy nakazuie Pozwanemu więzienie dzienne, deprekacyą y grzywien trzy Sądowi.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta ante Dominicam Reminiscere Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Starozakonnym Szachą Moskowiczem Aktorem a Pozwanym Janem Kępą ato ratione długu Złotych 31 za jagły..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "130",
        "pagina": "pag. 65v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szacha Moskowicz (Żyd, aktor); Jan Kępa (pozwany); "
            "Eliasz Moskowicz (Żyd, aktor); Adam Sołoniak (przeszły cechmistrz szewski, pozwany); "
            "Stanisław Kidacki (przeszły cechmistrz szewski, pozwany); Piotr Potokowicz (obecny cechmistrz szewski); "
            "Agnieszka Racimirszczanka (panna, urodzona, aktorka); Antoni Petrykowski (pozwany)"
        ),
        "kategoria": "Dekret / Sprawy o długi i depozyt",
        "opis_sprawy": "Trzy dekrety z przedpościa 1738 r.: 1) dokończenie dekretu dla Szachy Moskowicza przeciw Janowi Kępie (rozłożenie 31 zł na 3 raty: 8 zł na św. Jana, 8 zł na św. Michała, 15 zł na Gromniczną); 2) sprawa Eliasza Moskowicza przeciw przeszłym cechmistrzom szewskim Adamowi Sołoniakowi i Stanisławowi Kidackiemu o 11 zł 26 gr za wosk i trunek dla cechu (nakaz spłaty przez obecnego cechmistrza Piotra Potokowicza w dwóch ratach po 5 zł 28 gr); 3) sprawa urodzonej panny Agnieszki Racimirszczanki przeciw Antoniemu Petrykowskiemu o dwie nici koralików oddanych na przechowanie za 6 zł (nakaz oddania po 3 zł w dwie raty).",
        "kwoty_i_podatki": "31 zł (8 + 8 + 15 zł); 11 zł 26 gr (2 x 5 zł 28 gr); 6 zł za koraliki (2 x 3 zł)",
        "transkrypcja": (
            "65v\n"
            "...ktory dług Złotych 31 Pozwany Jan Kępa ma oddać Starozakonnemu Szasze Moskowiczowi na trzy raty to iest Złotych 8 na Św. Jana, Złotych 8 na Św. Michała, Złotych 15 na Gromniczną.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta ante Dominicam Laetare Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Starozakonnym Eliaszem Moskowiczem Aktorem a Sławetnemi Adamem Sołoniakiem y Stanisławem Kidackim przeszłemi Cechmistrzami Kunsztu Szewskiego Pozwanemi ato ratione długu Złotych 11 groszy 26 za wosk y trunek na raty Cechu. Sąd nakazuie obecnemu Cechmistrzowi Piotrowi Potokowiczowi aby wypłacił po Złotych 5 groszy 28 na Św. Józefa y po Jarmarku Kwietnim.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Urodzoną Agnieszką Racimirszczanką Panną Aktorką a Pozwanym Uczciwym Antonim Petrykowskim o dwie nici koralikow oddanych na przechowanie w Złotych 6 kupione. Sąd nakazuie Pozwanemu oddać po Złotych 3 w dwie raty."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "131",
        "pagina": "pag. 66",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (wójt kraśnicki, aktor); Tomasz Rzęd (pozwany); Antoni Rzęd (pozwany); "
            "Jan Kępka (nieboszczyk); Maciej Piasecki (nieboszczyk); Wojciech Fijałkowicz (nieboszczyk); Jan Fijałkowicz (wspomniany)"
        ),
        "kategoria": "Dekret gruntowy / Taksa zboża",
        "opis_sprawy": "Dwa wpisy z marca 1738 r.: 1) sprawa wójta kraśnickiego Szymona Frankiewicza przeciw Tomaszowi i Antoniemu Rzędom o 6 zagonów na niwie Piaseckiej (wspomnieni nieboszczycy Jan Kępka, Maciej Piasecki i Wojciech Fijałkowicz oraz Jan Fijałkowicz); 2) Targ Śródpostny każdego in genere zboża korca miary lubelskiey (pszenica ozimia 14 zł, jara 12 zł, żyto ozime i jare 10 zł, jęczmień z tatarką po 8 zł, owies 5 zł, grochu na targu nie było).",
        "kwoty_i_podatki": "6 zagonów na niwie Piaseckiej; Targ Śródpostny 1738: pszenica ozimia 14 zł, jara 12 zł, żyto 10 zł, jęczmień/tatarka 8 zł, owies 5 zł",
        "transkrypcja": (
            "66.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Szymonem Frankiewiczem Woytem Kraśnickim Aktorem a Uczciwemi Tomaszem y Antonim Rzędami Pozwanemi o 6 zagonow na Niwie Piaseckiey gdzie wspominani są Nieboszczyk Jan Kępka, Nieboszczyk Maciej Piasecki, Nieboszczyk Woyciech Fijałkowicz y Jan Fijałkowicz.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da post Dominicam Laetare Proxima 1738 Anno\n"
            "Targ Śródpostny Każdego in Genere Zboża Korzec Miary Lubelskiey:\n"
            "Pszenica Ozimia bardzo piękna po Złotych 14\n"
            "Jara po Zło: 12\n"
            "Żyto Ozime y Jare po Zło: 10\n"
            "Jęczmień z Tatarką w jednej cenie korzec po 8\n"
            "Owies po Zło: 5\n"
            "Grochu na Targu nie było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "132",
        "pagina": "pag. 66v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Antoni Żelinski [Antoni Zelinski?] (protestant); Piotr Potokowicz (pozwany); "
            "Jakub Gorayski (Żyd, aktor); Kazimierz Stachowicz (pozwany); "
            "Stanisław Kidacki (aktor)"
        ),
        "kategoria": "Protestacja / Dekrety o długi",
        "opis_sprawy": "Trzy wpisy z marca 1738 r.: 1) protestacja Antoniego Żelinskiego przeciw Piotrowi Potokowiczowi o bezprawne grabienie z jatki i prowadzenie do niewinnych kosztów; 2) sprawa Jakuba Gorayskiego przeciw Kazimierzowi Stachowiczowi o 49 zł długu (pozwany przyznaje 10 zł ojcu aktora; sąd nakazuje spłatę 30 zł w ratach lub intromisję w ogródek i sadek przy Winiarniach); 3) sprawa Stanisława Kidackiego (z Piotrem Potokowiczem) w sprawie stawarskiej za młodzieniaszkiem o 2 zł i 2 pary trzewików (dokończenie na pag. 67).",
        "kwoty_i_podatki": "49 zł dochodzonego długu (nakaz 30 zł); 2 zł i 2 pary trzewików",
        "transkrypcja": (
            "66v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta in Crastino post Festum Sancti Josephi pxa 1738 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Antoni Żelinski z wielkim żalem Solennie się protestował przeciw Sławetnemu Piotrowi Potokowiczowi który zapomniawszy bojaźni Bożey y miłości bliźniego Protestanta niewinnego exekucyami y grabić każe za Wosko z Jatki Oto Protestant y powtóre protestuie się że go niewinie grabi y do niewinnych kosztów przyprowadza.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta ante Dominicam Judica Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Gorayskim Aktorem a Pozwanym Uczciwym Kazimierzem Stachowiczem ato ratione długu Aktorowego Złotych 49 na który dług Aktor miał kartę ale powiada Aktor że zgorzała którego długu Pozwany neguie, jednak będąc pozwany różnemi sposobami napomniony y strofowany coś przyznał żem tak wielkiego długu nie winien tylko Złotych 10 y to nie jemu samemu ale Oycu jego. Sąd między Stronami sprawę wyrozumiawszy nie mogąc się zkąd informować gdyże między Stronami sprzeczka iest unikając obrazy Pana Boga Stronom obiema nakazuie aby Pozwany Aktorowi Złotych 30 w ratach oddał, widząc Sąd dużo zubożałego Pozwanego że ich nie może tak w prędkim czasie wypłacić tedy Złotych 30 in quantum nie wypłaci w tych ratach więc ich ma Aktor rekenisować na gruncie to iest Ogródku y Sadku przy Winiarniach.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Stanisławem Kidackim Aktorem w sprawie stawarskiej za Młodzieniaszkiem ato ratione nie oddania pomienionemu Młodzieniaszkowi Złotych dwóch y dwóch par trzewikow które były jako trzewiki tak złotych pięćdziesiąt nakazane aby oddał był pozwany Młodzieniaszkowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "133",
        "pagina": "pag. 67",
        "data_rok": "1738 (wzm. 1716)",
        "osoby_i_podmioty": (
            "Stanisław Kidacki (aktor); Piotr Potokowicz (cechmistrz szewski, pozwany); "
            "Antoni Szulcinski (aktor); Antoni Stachowicz (spadkobierca jatki); "
            "Szymon Frankiewicz (wójt kraśnicki, aktor z żoną Maryanną); Maryanna Frankiewiczowa [Maryanna Piasecka] (aktorka); "
            "Tomasz Kępa (pozwany); Antoni Kępa (pozwany); Jan Kępa (nieboszczyk); Anna Pyzikowna [Anna Kępina] (nieboszczka); Matyasz Piasecki (nieboszczyk)"
        ),
        "kategoria": "Dekrety cechowe i gruntowe",
        "opis_sprawy": "Trzy dekrety z marca 1738 r.: 1) dokończenie sprawy Stanisława Kidackiego (nakaz 2 zł 28 gr po jarmarku kwietnim i 2 par trzewików dla młodzieniaszka); 2) sprawa Antoniego Szulcinskiego przeciw cechmistrzowi szewskiemu Piotrowi Potokowiczowi o grabienie z jatki po nieboszczce żonie legowanej testamentem Antoniemu Stachowiczowi (sąd uwalnia od wosku do cechu, nakazuje tylko podatki do jatki); 3) początek sprawy wójta Szymona Frankiewicza z małżonką Maryanną przeciw Tomaszowi i Antoniemu Kępom synom zmarłego Jana Kępy o trzecią część niwki Sitarzskiego za 120 zł z dekretu 1716 r. (dalszy ciąg na pag. 67v).",
        "kwoty_i_podatki": "2 zł 28 gr i 2 pary trzewików; 120 zł z dekretu z 1716 r.",
        "transkrypcja": (
            "67.\n"
            "...ley Stronami sprawę z Inkwizycyi wyrozumiawszy nakazuie po uważeniu że za tak małą kwotę pozywać się kazał y do niepotrzebnych kosztów przyprowadza przez jego upór więc ma dać po Jarmarku Kwietnim Zło: 2 y gr 28 pomienionemu Młodzieniaszkowi a dwie par trzewikow po Niedzieli blisko przyszłey.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Antonim Szulcinskim Aktorem a Pozwanym Sławetnym Piotrem Potokowiczem Cechmistrzem Kunsztu Szewskiego ato ratione grabienia y exekwowania Aktora z Jatki którą trzymał przed tym za Nieboszczki Żony swojey na którey Jatce żadnego wosku nie masz y taż Jatka iest Testamentem legowana Antoniemu Stachowiczowi który jeszcze za chłopa robi y niema czym z tey Jatki należącego podatku płacić a do tego na Jatkę pozwala sobie pomieniony Antoni Stachowicz do wzrostu swego. Sąd między Stronami sprawę wyrozumiawszy y z Braci Cechowych przesłuchawszy że nie masz na tey Jatce żadnego długu ani wosku więc y teraz aby Aktor wosku nie dawał, co zaś wszelkie podatki które się należą krom wosku do Cechu aby Aktor oddawał jako y inni bracia.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Zacnie Sławetnym Szymonem Frankiewiczem Woytem Kraśnickim z Maryanną Małżonką swoją Aktorami a Pozwanemi Uczciwemi Tomaszem y Antonim Kępami niegdy zmarłego Jana Kępy synami ato ratione trzeciey części niwki nazwaney Sitarzskiego którą niwkę dał był Nieboszczyk Jan Kępa z Anną Pyzikowną małżonką swoją Nieboszczykowi Matyaszowi Piaseckiemu Oycu pomienioney Maryanny Aktorczyny Złotych 120 jako się w Dekrecie pokazało Sub Actu Feria 6ta post Festum SS Omnium 1716 Anno..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "134",
        "pagina": "pag. 67v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Kępa (nieboszczyk); Maryanna Frankiewiczowa [Maryanna Piasecka] (aktorka); "
            "Szymon Frankiewicz (wójt, aktor); Tomasz Kępa (pozwany); Antoni Kępa (pozwany); "
            "Jan Czeley (świadek); Paweł Wiatrka [Paweł Wiatr?] (świadek); Augustyn Piotrowczyk [Augustyn Piotrowczyka] (świadek); "
            "Jan Fijałkowicz (wspomniany)"
        ),
        "kategoria": "Dekret gruntowy / Zeznania świadków",
        "opis_sprawy": "Dokończenie dekretu w sprawie Szymona i Maryanny Frankiewiczów przeciw Tomaszowi i Antoniemu Kępom o trzecią część niwki Sitarzskiego i 6 zagonów: zeznania wiarygodnych świadków Jana Czeleya, Pawła Wiatrki i Augustyna Piotrowczyka potwierdzających wykup 6 zagonów od Jana Fijałkowicza; sąd nakazuje oddanie 120 zł albo dopuszczenie do wolnej intromisji (zapisanej na pag. 68).",
        "kwoty_i_podatki": "120 zł do oddania lub intromisja; 6 zagonów na niwce",
        "transkrypcja": (
            "67v\n"
            "...iż po śmierci ważył się Nieboszczyk Jan Kępa kupować tę trzecią część niwki pomienioney bez wiadomości Urzędu tudzież Opiekunow samym Sukcessorom pomienioney Maryannie Aktorkce y iey braci na ten czas jeszcze żyiącym których Sukcessorow w tymże Dekrecie Sąd bliższych uznał aby pomienioną summę Zło 120 oddali a niwkę jako swoię odebrali. Ratione zaś sześciu zagonow które zagony wchodzą w tę część z części Aktorow którą wykupili do których zagonow Aktor wyprowadzał Wizyą Uczciwych Mężow Przedmieszczanow Kraśnickich Jana Czeleya, Pawła Wiatrka, Augustyna Piotrowczyka y innych którzy zeznali dobrze znaią żywszy że te zagony należą do tey części którą Aktorowie wykupili od Jana Fijałkowicza. Sąd między Stronami sprawę wyrozumiawszy y one scrutyniowawszy stosuiąc się do dawnego Dekretu w którym bliższych czyli Sukcessorow do wykupna y oddania Zło 120 więc y ninieyszym Dekretem approbuie Sąd aby wzięli chęć Aktorowie aby oddali tymże pomienionym pozwanym co zaś sześć zagonow które zachodzą w niwkę część według uwagi pomienionych mężow więc do tych zagonow pozwani ani żaden z Sukcessorow ich nie powinni się interessować czasy wiecznemi ale zaś te zagony sześć są zasiane żytem na zimę które żyto aby sobie ciż pozwani zebrali. Po przeczytanym Dekrecie Aktorowie z swemi Sukcessorami pomienionych pozwanych Sukcessorow Nieboszczyka Jana Kępy y Sukcessorow tychże pozwanych przypuszczaią do wolney Intromissyi deklaruiąc się przy pomienionym Urzędzie Radzieckim jako już wolno będzie tą częścią czynić jako chcą y ich Sukcessorom."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "135",
        "pagina": "pag. 68",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Kępa (nieboszczyk); Anna Pyzikowna (nieboszczka); Matyasz Piasecki (nieboszczyk); "
            "Szymon Frankiewicz (wójt); Maryanna Frankiewiczowa (żona wójta); "
            "Tomasz Kępa (intromitowany); Antoni Kępa (intromitowany); "
            "Franciszek Kosidło (burmistrz); Stanisław Kidacki (burmistrz); Mikołaj Okuń (ławnik); Adam Sołoniak (ławnik); "
            "Andrzej Janowski (pisarz); Andrzej Gawlik (sługa miejski); "
            "Berek Markowicz (Żyd, obywatel kraśnicki); Abramowicz (gubernator józefowski, JW Pan); Herszek Abramowicz (Żyd)"
        ),
        "kategoria": "Intromisja urzędowa / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z marca 1738 r.: 1) intromisja Tomasza i Antoniego Kępów do trzeciej części niwki Sitarzskiego (po nieboszczykach Janie Kępie i Annie de gente Pyzikownie oraz Matyaszu Piaseckim) za zgodą Szymona i Maryanny Frankiewiczów za 120 zł, dokonana pod zieloną rózgą przez sługę miejskiego Andrzeja Gawlika w obecności burmistrzów Franciszka Kosidły i Stanisława Kidackiego, ławników Mikołaja Okunia i Adama Sołoniaka oraz pisarza Andrzeja Janowskiego; 2) inkwizycja na instancję Berka Markowicza obywatela kraśnickiego przed gubernatorem józefowskim Abramowiczem w sprawie pomówienia przez Herszka Abramowicza o próbę wywiezienia rabina józefowskiego 10 marca 1738 r. (ciąg dalszy na pag. 68v).",
        "kwoty_i_podatki": "120 zł sumy wykupnej",
        "transkrypcja": (
            "68.\n"
            "Sub Eodem Actu\n"
            "Intromissya do trzeciey części niwki Sitarzskiego na którą dał był Nieboszczyk Jan Kępa z Anną de gente Pyzikowną Nieboszczykowi Matyaszowi Piaseckiemu Złotych Sto Dwadzieścia w Roku 1716 a że dotychczas nie mogli byli przyść pomienieni Kępowie Małżonkowie jako y Sukcessorowie tego do tych czas że ta summa miała być oddana wyżey wyrażona ale zaś będąc teraz naybliższemi Sukcessorami Sławetny Szymon Frankiewicz z Maryanną Małżonką swoją ze swą dobrą wolą przypuszczaią do wolney Intromissyi y spokoyney Possessyi w teyże summie wyżey wyrażoney jako czasy wiecznemi interessować się już więcey do tey niwki pomienieni Frankiewiczowie Małżonkowie ani Sukcessorowie ich. Ale na Sukcessorow pomienionych Kępów Małżonkow zlewaią to iest na Tomasza y Antoniego Kępów Braci którym wolno będzie przedać dać darować y na swój pożytek jaki będą rozumieli obracać. Na którey Intromissyi byli Sławetni Mężowie Franciszek Kosidło, Stanisław Kidacki Burmistrzowie, Mikołay Okuń, Adam Sołoniak Ławnicy, Andrzej Janowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Andrzeja Gawlika Sługę Mieyskiego pod Zieloną ruzgą oddali co iest do Akt Ninieyszych zapisano.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Secunda post Dominicam Judica Proxima 1738vo Anno\n"
            "Na Instancyą Starozakonnego Berka Markowicza Obywatela Kraśnickiego wysłuchana iest Inkwizycyia ratione udania przed Wielmożnym Jmć Panem Abramowiczem Gubernatorem Józefowskim iż pomieniony Berek Markowicz będąc w Józefowie w targu 10 Marca w Roku Ninieyszym 1738 który miał prawo swoje u Rabina Józefowskiego z Starozakonnym Herszkiem Abramowiczem y który śmiał udać że jakoby miał wyprowadzić Rabina przeszłego Józefowskiego. Tenże pomieniony Berek przed pomienionym Urzędem justyfikował się żem przed..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "136",
        "pagina": "pag. 68v",
        "data_rok": "1738 (wzm. 1737)",
        "osoby_i_podmioty": (
            "Berek Markowicz (Żyd, obywatel kraśnicki); Arendarz dzierzkowski (wspomniany); "
            "Jan Pęka (świadek); Bartosz Bańka (świadek); Jakub Kędziora (świadek); "
            "Nawtol Leyzorowicz (Żyd, obywatel kraśnicki, instygator); "
            "Franciszek Potokowicz (ławnik kraśnicki, świadek); Stanisław Myśliwiec (wspomniany); Stanisław Wolaczek (dłużnik)"
        ),
        "kategoria": "Inkwizycja / Zeznania świadków",
        "opis_sprawy": "Dwa wpisy z marca/kwietnia 1738 r.: 1) dokończenie justyfikacji Berka Markowicza — świadkowie Jan Pęka, Bartosz Bańka i Jakub Kędziora zeznają pod sumieniem, że Berek przyjechał od Wyżnicy przez Dzierzkowice wóz zostawiwszy u arendarza dzierzkowskiego i nie wywoził rabina (który sam w nocy uszedł); 2) inkwizycja na instancję Nawtola Leyzorowicza — ławnik kraśnicki Franciszek Potokowicz zeznaje pod przysięgą o rozmowie ze Stanisławem Myśliwcem na jarmarku w Piaskach na św. Tomasza Apostoła 1737 r. w sprawie karty dłużnej Stanisława Wolaczka (chciał oddawać szelągami zamiast dobrą monetą).",
        "kwoty_i_podatki": "Dług Stanisława Wolaczka z karty dłużnej (spór o monetę: szelągi vs dobra moneta)",
        "transkrypcja": (
            "68v\n"
            "...był w Dzierzkowicach u Arendarza Dzierzkowskiego na którym wozie jechał do Józefowa y na zad jadący wóz zostawiłem a wierzchem przyjechał jako był od tak wielu ludzi widziany kiedy przyjechał tak od Wyżnicy jako też y Kraśnickich jako to Jan Pęka, Bartosz Bańka, z Wglonic Jakub Kędziora którzy pod sumieniem zeznali jako prawdę wie przed wieczorem przez Wyżnicę przejechał a wienowem w Kraśniku stanął. Na które nieprawne udanie jeżeliby tego potrzeba było deklaruie więcej świadectwa stawić jako nie iest tego uczynku aby miał wywozić tegoż Rabina gdyż on za dnia przyjechał a ten Rabin aż w nocy uszedł.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Tertia post Dominicam Conductus Proxima 1738vo Anno\n"
            "Na Instancyą Starozakonnego Nawtola Leyzorowicza Obywatela Kraśnickiego wysłuchana iest Inkwizycyia którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Sławetny Franciszek Potokowicz Ławnik Kraśnicki pod przysięgą na Urząd swój zeznał iż będąc w Piaskach na Jarmarku na Święto Świętego Tomasza Apostoła w Roku przeszłym 1737mym widziałem się z Stanisławem Myśliwcem zgadaliśmy się z sobą strony długow które pozostał winien w Kraśniku jako to strony Nawtola Leyzorowicza iż za jego pieniądze kupiłem niwkę, sam mu rzekł na to jak to może być kiedyś ty dał kartę Stanisławowi Wolaczkowi na tęż samę niwkę, a on mi to odpowiedział cożem miał czynić kiedym się nie miał zkąd poratować, a potym oddawałem mu temuż Wolaczkowi pieniędze szelągami których ode mnie nie chciał wziąć tylko chciał dobrą monetą jako mi pożyczał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "137",
        "pagina": "pag. 69",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Benedykt Strzatkowski [Benedikt Strzatkowski] (dłużnik); "
            "Mikołaj Biegay (rękomizant); Jan Czeley (rękomizant); "
            "Mosiek Korzennik (Żyd, obywatel kraśnicki, wierzyciel)"
        ),
        "kategoria": "Zastaw gruntu / Poręczenie długu",
        "opis_sprawy": "Wpis z kwietnia 1738 r. (nazajutrz po św. Wojciechu): Benedykt Strzatkowski puszcza swoim rękomizantom Mikołajowi Biegajowi i Janowi Czeleyowi swoją kupioną niwkę nazwaną Barankowską aż do oddania 50 zł długu gotowymi pieniędzmi zaciągniętego u Starozakonnego Mośka Korzennika obywatela kraśnickiego, z własnoręcznym podpisem dłużnika ('Benedikt Strzatkowskij').",
        "kwoty_i_podatki": "50 zł długu gotowymi pieniędzmi (zastaw niwki Barankowskiej)",
        "transkrypcja": (
            "69.\n"
            "Actum Crasnicij Coram Officio Consulari in Crastino post Festum Sancti Adalberti Episcopi pxa 1738 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Sławetny Benedykt Strzatkowski za którego przyrzęczyli dwoch Mężow Sławetny Mikołay Biegay y Uczciwy Jan Czeley długu gotowemi pieniędzmi wziętego u Starozakonnego Mośka Korzennika Obywatela Kraśnickiego Złotych Pięćdziesiąt. A że zaś pomieniony Sławetny Benedykt Strzatkowski przez upadek swój tego długu nie wypłacił do dziś dnia, którym to rękomizantom pomieniony Mosiek Korzennik dokuczał o oddanie pomienioney summy. Więc tenże pomieniony Benedykt Strzatkowski wypuszczając z rękomii pomienionych Mężow co kolwiek od tey summy należało się prowizyi tylko, a zaś co się tycze samey summy uprosił sobie tychże pomienionych rękomizantow aby za niego tę summę pomienioną oddali na co ciż rękomizanci radzi nieradzi przystać musieli którym rękomizantom pomieniony Benedykt Strzatkowski puszcza swą własną kupioną niwkę nazwaną Barankowską do oddania pomienioney summy. Którzy maią zasiewać w teyże summie Złotych Pięćdziesiąt nic a nic winnego nie zabierając więcey ani przekazując żadnego długu na tę pomienioną niwkę aby sobie aż wyżey pomienieni Mężowie spokoynie zasiewali do tąd póki ich summa oddana nie będzie. Na co dla lepszey wagi swą ręką własną podpisał się:\n"
            "Benedikt Strzatkowskij"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "138",
        "pagina": "pag. 69v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Czostkowicz (instygator, aktor z żoną); Kazimierz Słomkowski (świadek); "
            "Jan Jajczyk (pozwany)"
        ),
        "kategoria": "Inkwizycja / Dekret o pobicie i obrazę",
        "opis_sprawy": "Dwa wpisy z maja 1738 r. (piątek po św. Stanisławie): 1) inkwizycja na instancję Wojciecha Czostkowicza i jego małżonki — świadek Kazimierz Słomkowski zeznaje, że podczas orania 3 skib na warzywo przyszedł Jan Jajczyk ze strykiem, wyzywał Czostkowiczów od 'biegunów obierzy światów' i zamierzył się strykiem; 2) dekret sądowy w sprawie między Wojciechem Czostkowiczem i jego żoną a Janem Jajczykiem o 3 zagony i zbesztanie (nakaz przeprosin, zwrotu kosztów prawnych, grzywny sądowi i dnia więzienia — dokończenie na pag. 70).",
        "kwoty_i_podatki": "3 zagony na warzywo; koszty prawne, grzywna Sądowi i dzień więzienia",
        "transkrypcja": (
            "69v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta post Festum Sancti Stanislai Episcopi pxa 1738 Anno\n"
            "Na Instancyą Uczciwego Woyciecha Czostkowicza y Małżonki jego wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Kazimierz Słomkowski tacto pectore zeznał iż ja będąc najętym na oranie pomienionym Czostkowicom Małżonkom którym zoorałem szaic porym doorawszy prosili mnie abym im wyorał zagony na warzywo na których zagonach trzy skiby zoorałem przyszedłszy Jan Jajczyk z strykiem na co ty moją pracę orzesz ty bestyjo kurwo co tego było kilka razy wy biegunowie obierzy świecie do gruntow się interessuiecie a podatkow płacić nie płacicie y strykiem się zamierzał ale nie uderzył a Czostkowiczowa nic mu nie mówiła.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Woyciechem Czostkowiczem y Małżonką jego Aktorami a Pozwanym Uczciwym Janem Jajczykiem ato ratione zbesztania Aktorki jako się z Inkwizycyi pokazało strony trzech zagonow które zagony pozwany położył na zimę od którego orania tych zagonow pozwany pług zegnał. Sąd między Stronami sprawę wyrozumiawszy ponieważ się pokazało na obiedwie strony że temu hałasowi winni tedy Aktorowie w tym winni że pozwanemu za pokładanie tych zagonow nie zapłacili ani mu się opowiedzieli lubo nie iest Sukcessorem. Jakoż y pozwany w tym iest winnym że się ważył publikować słowy nieuczciwemi Sprawiedliwości u Urzędu nie żądając za którą publikę Aktorow ma ludźmi przeprosić y koszta prawne wrócić y Sądowi grzywnę aby dał, więzienia dzień siedzieć z którego zchodzić nie ma póki nie uspokoi tak Aktorow jako y Sąd. Do tych zaś trzech zagonow maią sobie ludzi wziąć aby uznali co za pokładanie ich opłacić się należało aby Aktorowie pozwanemu oddali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "139",
        "pagina": "pag. 70",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Czostkowicz (aktor); Jan Jajczyk (pozwany); "
            "Franciszek Potokowicz (protestant); Józef Latosiewicz [Józef Latusiewicz / Józef Latośkiewicz?] (cechmistrz tkacki, pozwany); "
            "Maciej Latosiewicz [Maciej Latośkiewicz?] (wspomniany); "
            "Szymon Marszałek (rezydent); Stanisław Kidacki (ustępujący rezydent); "
            "Grzegorz Rycerz (pozwany); Zalesowski [Ziezowski?] (wspomniany); Wojciech Zakowski (wspomniany)"
        ),
        "kategoria": "Protestacje / Rezydencja magistratu",
        "opis_sprawy": "Cztery wpisy z lipca–września 1738 r.: 1) dokończenie dekretu W. Czostkowicza vs J. Jajczyk; 2) protestacja Franciszka Potokowicza przeciw Józefowi Latosiewiczowi cechmistrzowi kunsztu tkackiego o brak sprawiedliwości w cechu w sprawie zniewagi żony przez czeladnika Macieja Latosiewicza; 3) odebranie rezydencji przez Szymona Marszałka od Stanisława Kidackiego na 4 niedziele (4 sierpnia 1738); 4) protestacja Józefa Latosiewicza przeciw Grzegorzowi Rycerzowi o zniewagę przy gospodzie (ciąg dalszy na pag. 70v).",
        "kwoty_i_podatki": "Rezydencja 4-niedzielna (4 sierpnia 1738)",
        "transkrypcja": (
            "70.\n"
            "...y aby Aktor co instanti oddał pozwanemu y aby się publice przy Urzędzie przeprosili.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Quinta ante Festum Sanctae Margaritae Virginis et Martiris pxa 1738\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Franciszek Potokowicz Solennie się protestował przeciw Sławetnemu Józefowi Latosiewiczowi Cechmistrzowi Kunsztu Tkackiego ato ratione iż protestant dawał po trzy razy na Cech żądając Sprawiedliwości o zniewagę Małżonki protestanta którey znieważył Czeladnik Uczciwego Macieja Latosiewicza, pomieniony Józef Latosiewicz nie chciał przyjść na Cech y Sprawiedliwości nie chciał uczynić o co iterum atque iterum protestował się na które to słowa wzięte na protestantkę ma świadectwo.\n"
            "W Roku 1738 Dnia 4 Sierpnia Odebrał Rezydencyą Sław. Szymon Marszałek od Sław. Stanisława Kidackiego na Niedziel Cztery.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Secunda post Festum Sancti Idzi Abbatis Proxima 1738 Anno\n"
            "Przed tenże Urząd osobiście stanąwszy Sławetny Józef Latusiewicz Solennie się protestował z wielkim żalem przeciw Uczciwemu Grzegorzowi Rycerzowi który protestanta tylko co wyszedłszy na Gospodę Zalesowskiego... iuz protestant idąc do Chałupy swey co ledwo wlazłszy zaraz w tym punkcie począł protestanta Uczciwy Zakowski złemi słowy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "140",
        "pagina": "pag. 70v",
        "data_rok": "1738–1739",
        "osoby_i_podmioty": (
            "Józef Latosiewicz [Józef Latusiewicz] (protestant); Grzegorz Rycerz (pozwany); Wojciech Zakowski (wspomniany); "
            "Marcin Wardęga (aktor z żoną); Maciej Wileski [Maciej Wilecki?] (pozwany); "
            "Wojciech Swietlinski [Wojciech Switliński] (siewca żyta); "
            "Paweł Swietlinski (protestant); Marcinowa Russakowa (pozwana)"
        ),
        "kategoria": "Protestacje / Dekret o zbiory",
        "opis_sprawy": "Trzy wpisy z 1738 i lipca 1739 r.: 1) dokończenie protestacji Józefa Latosiewicza przeciw Grzegorzowi Rycerzowi i Wojciechowi Zakowskiemu o obelgi i zniewagę w gospodzie i przed izbą; 2) dekret w sprawie Marcina Wardęgi z małżonką przeciw Maciejowi Wileskiemu o żyto zasiane przez Wojciecha Swietlinskiego przed ślubem aktora (sąd nakazuje podział plonów i wspólne żęcie po połowie ze Swietlinskim); 3) początek protestacji Pawła Swietlinskiego przeciw Marcinowej Russakowej (dokończenie na pag. 71).",
        "kwoty_i_podatki": "Podział zżętego żyta po połowie",
        "transkrypcja": (
            "70v\n"
            "...coś nie masz z sukni obdarli na co protestant y słowa nie rzekł kiedy nawidział oczyma mowił, albo się wywarował był złemi słowy y nie pięknemi że począł mowić przeciw Urzędowi temi słowy jak wy Sędziowie żebyście zjedli regiment diabłow zjedli, ale potym postrzegłszy się miarkował, a pomieniony Grzegorz Rycerz był słowy nieuczciwemi protestanta ty kipiu kurwo nie zarobiona masz coś ty za jeden, ieszcze wyszedłszy na środek izby do wszystkich ludzi mowił że protestant nie iest tylko świnia jedyna co protestant cierpliwie znosząc świadczył pismo tymże samym od którego słowa nieuczciwe słyszał y Woyciechem Zakowskim.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda post Festum Sanctae Annae Proxima 1739no Anno\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Wardęgą y Małżonką jego Aktorami a Pozwanym Uczciwym Maciejem Wileskim ato ratione Żyta zasianego staia jednego które pozwany zasiał na polu Woyciecha Swietlinskiego do którego pola Aktor nie należał kiedy to żyto siano gdyż się był jeszcze nie ożenił z teraźnieyszą Małżonką swoją. Sąd między Stronami sprawę wyrozumiawszy nakazuie ponieważ Aktorowie maią na tym polu zasiane od grad aby Aktorowie wzięli czwarty snopek z tego staja y w kupie aby wyżęli do którego żęcia powinien Swietlinski dać żniwakow dwoje a Pozwany z Aktorami po równym żniwaku.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Festum Sanctae Annae pxa 1739no Anno\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi personaliter stanąwszy Uczciwy Paweł Swietlinski Solennie z wielkim..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "141",
        "pagina": "pag. 71",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Paweł Swietlinski (protestant); Marcinowa Russakowa (pozwana); "
            "Wojciech Potokowicz (majster, aktor); Dominik Młynarski (ojciec ucznia, pozwany z żoną); "
            "Augustyn Piotrowczyk (aktor); Wojciech Jajczyk (pozwany); "
            "Wojciech Cyganowski (quondam pocztowy, aktor); Antoni Petrykowski (pozwany z żoną)"
        ),
        "kategoria": "Protestacja / Dekrety rzemieślnicze i cywilne",
        "opis_sprawy": "Cztery wpisy z 1739 r.: 1) dokończenie protestacji Pawła Swietlinskiego przeciw Marcinowej Russakowej o zbesztanie słowy nieuczciwemi; 2) dekret w sprawie majstra Wojciecha Potokowicza przeciw Dominikowi Młynarskiemu i żonie jego o syna i ucznia oddanego na naukę rzemiosła na 3 lata, który po chorobie odszedł (nakaz zwrotu ucznia do magistra albo zwrotu kosztów); 3) sprawa Augustyna Piotrowczyka przeciw Wojciechowi Jajczykowi o powadzenie się (przeproszenie na ustępie); 4) początek sprawy Wojciecha Cyganowskiego przeciw Antoniemu Petrykowskiemu i małżonce jego (dokończenie na pag. 71v).",
        "kwoty_i_podatki": "Termin 3-letniej nauki rzemiosła",
        "transkrypcja": (
            "71.\n"
            "...żalem protestował przeciw Uczciwey Marcinowey Russakowey która protestanta słowy nieuczciwemi zbeształa na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Festum Exaltationis Sanctae Crucis proxima 1739no Anno\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Potokowiczem Aktorem a Pozwanym Uczciwym Dominikiem Młynarskim y Małżonką jego ato ratione syna pozwanych a ucznia aktorowego którego Aktorowi oddali pozwani do nauki rzemiosła na lat trzy któremu uczniowi deklarował jako y inszym w tymże rzemiośle uczniom a że zaś był zachorował tenże uczeń aktorowi y na czas lubo pokazał wziąć rodzicom do siebie teraz z łaski Bożey przyszedł do siebie a do tego że był zachorował nie z okazyi magistrowskiey. Więc Sąd nakazuie aby pozwani a rodzice tego ucznia do magistra oddali y nie pochlebiali a in quantum by miał ten uczeń a ich syn miał odeyść od magistra a nie doterminować czasu swego tedy te koszta wszystkie które ma Aktor powinni będą wrócić y za naukę jego jako starsze wypowiedział przed Sądem co umie zrobić.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta post Festum Exaltationis Sanctae Crucis pxa 1739 Anno\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym Uczciwym Woyciechem Jajczykiem ato ratione powadzenia się z sobą o które powadzenie się na ustępie przeprosili się.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta post Festum Sancti Francisci Confessoris pxa 1739 Anno\n"
            "W sprawie y Akcyi między Panem Woyciechem Cyganowskim quondam Pocztowym Aktorem a Pozwanym Uczciwym Antonim Petrykowskim y Małżonką jego ato ratione..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "142",
        "pagina": "pag. 71v",
        "data_rok": "1739, 1741",
        "osoby_i_podmioty": (
            "Wojciech Cyganowski (aktor); Antoni Petrykowski (pozwany z żoną); Marcin (nieboszczyk, 1. mąż pozwanej); "
            "Mikołaj Nowaczek (wierzyciel); Wojciech Tokarczyk (wierzyciel); "
            "Stanisław Mendała (nieboszczyk); Mendalina (nieboszczka żona Mendały)"
        ),
        "kategoria": "Dekret o dług / Rozliczenie spadkowe",
        "opis_sprawy": "Dwa wpisy z października 1739 i lutego 1741 r.: 1) dokończenie sprawy Wojciecha Cyganowskiego przeciw Antoniemu Petrykowskiemu i jego żonie o 8 zł pożyczone jej pierwszemu mężowi Marcinowi (majątek po nim rozszedł się u Żydów; sąd nakazuje pozwanym oddać 2 zł oprócz 15 gr już zapłaconych); 2) początek rozliczenia długów po nieboszczyku Stanisławie Mendali między Mikołajem Nowaczkiem (który zapłacił 24 zł i 4 zł 24 gr na pogrzeby Mendały i jego żony, wziął rzeczy warte 9 zł, po spaleniu pozostał za 4 zł — saldo 24 zł 24 gr) a Wojciechem Tokarczykiem (19 zł 9 gr za żyto, gdy Mendała siedział w więzieniu w Zamościu — ciąg dalszy na pag. 72).",
        "kwoty_i_podatki": "8 zł długu (nakaz 2 zł ponad 15 gr); pogrzeb Mendały 24 zł i 4 zł 24 gr; rzeczy 9 zł / 4 zł; saldo Nowaczka 24 zł 24 gr; dług Tokarczyka 19 zł 9 gr",
        "transkrypcja": (
            "71v\n"
            "...pożyczonych ośmiu złotych porzyczonych które Aktor pożyczył nieboszczykowi mężowi pierwszego małżeństwa pozwanej przy którym pożyczaniu pozwana nie była więc odmarkowała na nieboszczyka męża swego że co pożyczał y do tego pozwana powiada że jakoby z Aktorem połowę tych ośmiu złotych przepił co się Aktor wymawia żem z nim nie pił, od pożyczenia tych ośmiu złotych deklarował był dać nieboszczyk potym sześć łokci dać na żupan. Sąd między Stronami sprawę wyrozumiawszy y one scrutyniowawszy widząc Sąd o tym dobrze że się po nieboszczyku mężu nie zostało ani gruntu ani d... bydła wszystkiego jeszcze co było z odzienia to wszystko u Żydow pozastawiał y u nich poprzepadało. Który teraz teraźnieyszy mąż sierotę ubogą pojął, a do tego że przy tym pożyczaniu nie była. Jednak Sąd nakazuie aby pozwani Aktorowi oddali per medium tych ośmiu złotych teraz aby oddali złotych dwa a na św. Marcin złotych jeden gr 15 ponieważ już dali Aktorowi gr 15 na Złotych 4 ma Aktor szkodować co się ratował prowizyi kosztami a Bóg fortunę dał w niepewne ręce ani się zawierał o dług nieboszczykowi nie upominał.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Dominicam Reminiscere pxa Anno Domini 1741\n"
            "W sprawie y Akcyi między Uczciwemi Mikołajem Nowaczkiem y Wojciechem Tokarczykiem którzy mając dług przyznany u Nieboszczyka Stanisława Mendali naprzod Mikołay Nowaczek pokazał takowy dług że dał na pogrzeb Nieboszczyka Stanisława Mendali Zło: 24 na co świadectwo stawił item tenże Nowaczek dał na pogrzeb tego samego Stanisława Mendali Zło: 4 y gr 24 co uczyni Zło: 28 y gr 24 na to zaś tenże Nowaczek wziął po żonie Mendalinej a siostrze żony swojey chusty spodniczkę y kożuch które rzeczy warte były jako sami Nowaczkowie przyznali Zło: 9 a ponieważ te rzeczy zgorzały tylko ćwiek został przy tych Nowaczkach za który Zło: 4 więc ich Sąd odtrąca zostaje tylko Zło 24 y gr 24. Woyciech zaś Tokarczyk pokazał takowy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "143",
        "pagina": "pag. 72",
        "data_rok": "1741 (wzm. 1733)",
        "osoby_i_podmioty": (
            "Wojciech Tokarczyk (wierzyciel); Stanisław Mendała (nieboszczyk); Mikołaj Nowaczek (wierzyciel, opiekun); "
            "Antoni Jajczyk (taksator); Jan Kępa (taksator); Kazimierz Łachon (taksator); "
            "Sebastyan Sowa (taksator); Paweł Tokarczyk (taksator); Wojciech Czeley (taksator); "
            "Maryanna Tokarczykowa (siostra rodzona S. Mendały); Mendalonka (córka S. Mendały)"
        ),
        "kategoria": "Taksa majątku / Sprawa spadkowa",
        "opis_sprawy": "Trzy wpisy z lutego–kwietnia 1741 r.: 1) dokończenie sprawy długów po Stanisławie Mendali (powołanie dekretu z 1733 r., nakaz oszacowania koni i pozostałości); 2) wyznanie szacunku i taksy pozostałych rzeczy po nieboszczyku Mendali (para koni 48 zł, wóz okowany 6 zł, chałupina na opalenie 6 zł, stodoła 30 zł, chlew 4 zł) dokonane przez sąsiadów Antoniego Jajczyka, Jana Kępę, Kazimierza Łachona, Sebastyana Sowę, Pawła Tokarczyka i Wojciecha Czeleya; 3) początek sprawy między Mikołajem Nowaczkiem z żoną (opiekunami córki Mendalonki) a Maryanną Tokarczykową (siostrą rodzoną Mendały) o 64 zł 20 gr za sprzedane konie i wóz (ciąg dalszy na pag. 72v).",
        "kwoty_i_podatki": "19 zł 9 gr za żyto; taksa mienia: konie 48 zł, wóz 6 zł, chałupina 6 zł, stodoła 30 zł, chlew 4 zł (sprzedaż koni i wozu: 64 zł 20 gr)",
        "transkrypcja": (
            "72.\n"
            "...dług z Dekretu przysądzony za żyto Zło 19 y gr 9 które żyto zjadł nieboszczyk Mendała kiedy siedział w więzieniu w Zamościu Sub Actu Feria 2da post Festum Sancti Joannis Baptistae 1733 Anno. Sąd między niemi uznawszy kontrowersyą że mało co zostało po nieboszczyku Stanisławie Mendali tylko koni para y te bardzo mizernych więc Sąd nakazuie tymże aby sobie wzięli po dwoch ludzi a choćby po trzech ażeby ci ludzie taksowali te konie y cokolwiek zostało po tymże nieboszczyku Stanisławie Mendali z takowym dalszym Dekretem Sąd ninieyszy otwarnie komu się co dostać ma.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum Sancti Casimiri pxa Anno Dni 1741\n"
            "Z Dekretu wyżey wyrażonego Wyznanie Szacunku y Taksy pozostałych rzeczy po Nieboszczyku Mendali:\n"
            "Naprzod koni para otaksowana Złotych 48\n"
            "Wóz dużo zdeszelowany Zło: 6\n"
            "Chałupina opalanki tyle same Zło: 6\n"
            "Stodoła Zło: 30\n"
            "Chlew co przy Stodole Zło: 4\n"
            "Na tey uwadze byli Sąsiedzi:\n"
            "Z Strony Mikołaja Nowaczka: Antoni Jajczyk, Jan Kępa, Kazimierz Łachon.\n"
            "Z Strony Wojciecha Tokarczyka: Sebastyan Sowa, Paweł Tokarczyk, Woyciech Czeley.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Sancti Adalberti pxa Anno Dni 1741 Anno\n"
            "W sprawie między Uczciwym Mikołajem Nowaczkiem y Małżonką jego siostrą rodzoną nieboszczki żony Stanisława Mendali a z niegdy Uczciwą Maryanną Tokarczykową a siostrą rodzoną nieboszczyka Stanisława Mendali, po tymże Stanisławie Mendalce została córka która iest w opiece u Mikołaja Nowaczka y małżonki jego a ciotki rodzonej teyże pozostałej Mendalonki, po tymże Mendalce zostało para koni y wóz które są otaksowane y przedane oraz y wóz za Złotych Sześćdziesiąt Cztery y groszy Dwadzieścia z których..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "144",
        "pagina": "pag. 72v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (opiekun z żoną); Stanisław Mendała (nieboszczyk); "
            "Maryanna Tokarczykowa (siostra rodzona S. Mendały); Mendalonka (córka S. Mendały)"
        ),
        "kategoria": "Dekret działowy / Taksa zboża",
        "opis_sprawy": "Dwa wpisy z 1741 r.: 1) dokończenie dekretu działowego po Stanisławie Mendali między Mikołajem Nowaczkiem i żoną jego a Maryanną Tokarczykową (rozliczenie 33 zł 22 gr długu i kosztów dwóch pogrzebów, przyznanie kawałka roli i pobudynków w opiekę dla córki po Mendali do jej dorosłości); 2) Targ Srodopostny w Roku 1741 (pszenica ozimia piękna 18 zł, pszenica jara 15 zł, żyto ozime i jare 14 zł, jęczmień i tatarka 12 zł, owies 8 zł, grochu na targu nie było).",
        "kwoty_i_podatki": "33 zł 22 gr rozliczenia spadkowego (6 zł 17 gr pozostałości); Targ Srodopostny 1741: pszenica ozima 18 zł, jara 15 zł, żyto 14 zł, jęczmień/tatarka 12 zł, owies 8 zł",
        "transkrypcja": (
            "72v\n"
            "...pieniędzy oddał Mikołay Nowaczek za długi przyznane y dekretem przysądzone Złotych Trzydzieści y groszy 28 zostanie się przy nim Złotych Trzydzieści y Trzy y groszy 22 z tych 33 Złotych y groszy 22 Sąd nakazuie ażeby przy nim zostało na dług jego dawny y przysądzony Złotych 20 które wydał na dwa pogrzeby naprzod na żonę Mendalczyną jako y na jego samego pogrzeb, z tychże pieniędzy aby dał siostrze rodzonej Nieb. Mendalki już Dekretem dawno przysądzony dług za żyto Złotych Dwanaście, nie dostaje im jeszcze na długi Złotych 11 y gr 11 Nowaczkowi Zło 4 y gr 24, a siostrze Mendalinej Zło 6 gr 17 na te zaś Zło 6 gr 17 została się brona, siekiera... krowa y inne statki drewniane przy niey zostają. Więc o te Zło 6 y gr 17 nie powinna się będzie upominać ani na gruncie rekuperować. Kawałek zaś roli y pobudynki według testamentu nieboszczyków rodziców ich Sąd przysądza y w niwczym nie odmienia, jednakże Sąd przysądza ażeby na ten Rok 1741 siostra nieboszczyka Mendalki miała w tey spalonej chałupie pomieszkanie y w stodole aby kącik miała na schowanie takie będzie miała, Mikołajowi Nowaczkowi y jego małżonce w opiekę oddaie naprzód córkę po nieboszczyku Mendalce grunt y pobudynki ażeby w ruinę nie poszły do wzrostu tey córki na przyszłe zaś czasy aby taż siostra Mendalczyna więcey się nie interessowała do ziemi siedzianej żeby swoją kwaterę pustą zasiewała.\n"
            "Targ Srodopostny w Roku 1741\n"
            "Pszenica Ozimia piękna po Złotych Ośmnascie\n"
            "Pszenica Jara po Złotych Piętnascie\n"
            "Żyto Ozimie y Jare w iedney cenie po Złotych Czternascie\n"
            "Jęczmień y Tatarka po Złotych Dwanascie\n"
            "Owies po Złotych Ośmiu\n"
            "Grochu na Targu nie było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "145",
        "pagina": "pag. 73",
        "data_rok": "1742–1743",
        "osoby_i_podmioty": "Brak podmiotów (wykazy taks zbóż z lat 1742–1743)",
        "kategoria": "Taksa zboża",
        "opis_sprawy": "Cztery wykazy cen zbóż z lat 1742–1743: 1) Targ Srodopostny 1742 (pszenica ozima 16 zł, jara 13 zł, żyto 11 zł, jęczmień i tatarka 8 zł, owies 4 zł); 2) Targ na św. Jana Chrzciciela 1742 (pszenica ozima bez kostrzewy 15 zł, żyto ozime 12 zł, jęczmień/tatarka 8 zł, owies 4 zł, grochu nie było); 3) Targ 29 lipca 1742 (pszenica ozima bardzo piękna 13 zł, pośledniejsza 12 zł, żyto 9 zł 15 gr / z kostrzewą 9 zł, jęczmień/tatarka 7 zł 10 gr, owies 3 zł); 4) Targ Srodopostny 1743 (pszenica ozima na wybór 13 zł, jara 10 zł, żyto 8 zł, jęczmień 6 zł, tatarka 5 zł, owies 4 zł, grochu nie było).",
        "kwoty_i_podatki": "1742: pszenica ozima 13–16 zł, żyto 9–12 zł; 1743: pszenica ozima 13 zł, żyto 8 zł",
        "transkrypcja": (
            "73.\n"
            "Targ Srodopostny w Roku 1742\n"
            "Pszenica Ozimia piękna po Złotych Szesnascie\n"
            "Pszenica Jara na Wybor po Złotych Trzynascie\n"
            "Żyto Ozimie y Jare po Złotych Jedenascie\n"
            "Jęczmień y Tatarka po Złotych Osm\n"
            "Owies po Złotych Cztery\n"
            "Targ w Dzień Niedzielny w Swięto Swiętego Jana Chrzciciela w Roku 1742\n"
            "Pszenica Ozimia piękna y bz kostrzewy po Zło: Piętnascie\n"
            "Żyto Ozimie po Złotych Dwanascie\n"
            "Jęczmień y Tatarka po Złotych Osm\n"
            "Owies po Złotych Cztery\n"
            "Grochu nie było na Targu\n"
            "Targ w Piątą Niedzielę po Swiętym Janie Chrzcicielu to iest Dnia 29 Lipca w Roku 1742\n"
            "Pszenica Ozimia bardzo piękna po Złotych Trzynascie\n"
            "dito poślednieysza po Złotych Dwanascie\n"
            "Żyto Ozimie y Jare po Złotych Dziewięć y po groszy piętnascie\n"
            "dito poślednieysze z kostrzewą po Złotych Dziewięć\n"
            "Jęczmień y Tatarka po Złotych Siedm y po groszy dziesięć\n"
            "Owies po Złotych Trzy\n"
            "Targ Srodopostny w Roku 1743\n"
            "Pszenica Ozimia na Wybor po Złotych Trzynascie\n"
            "Jara Pszenica po Złotych Dziesięć\n"
            "Żyto Ozimie y Jare po Złotych Osm\n"
            "Jęczmień po Złotych Szesc\n"
            "Tatarka po Złotych Pięć\n"
            "Owies po Złotych Cztery\n"
            "Grochu na Targu nie było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "146",
        "pagina": "pag. 73v",
        "data_rok": "1743–1744",
        "osoby_i_podmioty": "Brak podmiotów (wykazy taks zbóż i nasion z lat 1743–1744)",
        "kategoria": "Taksa zboża",
        "opis_sprawy": "Trzy wykazy cen zbóż i nasion (korzec miary lubelskiey) z lat 1743–1744: 1) Targ 23 czerwca 1743 (pszenica ozima 11 zł, żyto 7 zł, jęczmień/tatarka 5 zł, owies 3 zł 10 gr); 2) Targ Srodopostny 1744 (pszenica ozima 12 zł, jara 10 zł, żyto 6 zł, jęczmień/tatarka 4 zł, owies 3 zł, grochu nie było); 3) Targ 21 czerwca 1744 (pszenica ozima 14 zł, jara 12 zł, żyto 7 zł, jęczmień/tatarka 4 zł 10 gr, owies 3 zł 10 gr, nasienie lniane 8 zł, nasienie konopne 6 zł, grochu nie było).",
        "kwoty_i_podatki": "1743: pszenica ozima 11 zł, żyto 7 zł; 1744: pszenica ozima 12–14 zł, żyto 6–7 zł, lniane 8 zł, konopne 6 zł",
        "transkrypcja": (
            "73v\n"
            "Targ w Dzień Niedzielny przed Swiętym Janem Dnia 23 Czerwca 1743 Roku w takiey cenie Zboża były korzec Miary Lubelskiey\n"
            "Pszenica Ozimia po Złotych Jedenascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Pięć\n"
            "Owies po Złotych Trzy y groszy Dziesięć\n"
            "Targ Srodopostny W Roku 1744\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Jara Pszenica po Złotych Dziesięć\n"
            "Żyto Ozimie po Złotych Szesc\n"
            "Jęczmień y Tatarka w iedney cenie po Zło: Cztery\n"
            "Owies po Złotych Trzy\n"
            "Grochu na tym Targu nie było\n"
            "Targ W Dzień Niedzielny przed Swiętym Janem Chrzcicielem Dnia 21 Czerwca w Roku 1744 w takiey cenie były Zboża korzec Miary Lubelskiey\n"
            "Pszenica Ozimia po Złotych Czternascie\n"
            "Jara Pszenica po Złotych Dwanascie\n"
            "Żyto Ozimie y Jare po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Cztery y po groszy 10\n"
            "Owies po Złotych Trzy y po groszy dziesięć\n"
            "Grochu na tym Targu nie było\n"
            "Lniane nasienie po Złotych Osm korzec jeden\n"
            "Konopne nasienie po Złotych Szesc"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "147",
        "pagina": "pag. 74",
        "data_rok": "1744–1745",
        "osoby_i_podmioty": (
            "Szymon Marszałek (wójt kraśnicki, protestant); Jan Morel (ławnik, pozwany); "
            "Antoni Petrykowski (rezydent); Franciszek Potokowicz (ustępujący rezydent); "
            "Grzegorz Pitaszkiewicz (rezydent); Mikołaj Biegay (rezydent)"
        ),
        "kategoria": "Protestacja / Rezydencje magistratu",
        "opis_sprawy": "Cztery wpisy z lat 1744–1745: 1) protestacja wójta kraśnickiego Szymona Marszałka przeciw ławnikowi Janowi Morelowi o najście domu w stanie podpiłym w obecności trzech burmistrzów i trzech ławników i lżenie za wsadzenie syna do kłody z dekretu (1744); 2) odebranie rezydencji przez Antoniego Petrykowskiego od Franciszka Potokowicza (30 lipca 1744); 3) odebranie rezydencji przez Grzegorza Pitaszkiewicza od Antoniego Petrykowicza (2 listopada 1744); 4) odebranie rezydencji przez Mikołaja Biegaja od Grzegorza Pitaszkiewicza (4 lutego 1745).",
        "kwoty_i_podatki": "Trzy kolejne objęcia rezydencji magistrackich (30 VII 1744, 2 XI 1744, 4 II 1745)",
        "transkrypcja": (
            "74.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Dominicam Septimam post Pentecostes Proxima Anno Domini 1744\n"
            "Przed tymże Urzędem osobiście stanąwszy Zacnie Sławetny Szymon Marszałek Woyt Kraśnicki Solennie się z wielkim żalem protestował przeciw Sławetnemu Janowi Morelowi Ławnikowi który zapomniawszy bojaźni Bożey y miłości bliźniego podczas agitujących się Sądow będąc podpiłym przyszedłszy w dom protestanta przy bytności trzech Burmistrzow y trzech Ławnikow jako prędko wszedłszy zaraz odezwał się gniewem temi słowy do protestanta: Panie Woycie za coś mi kazał syna za kłodkę wsadzić na co mu protestant odpowiedział że z Dekretu nakazanego y za jego nieposłuszeństwo gdyż mu kazano iść na dobrowolne więzienie a on nie poszedł. Te słowa rzekł Panie Woycie ażebyś się swego tego nie zawstydził y z temi którzy byli na tym Dekrecie o co iterum atque iterum protestant protestuie się.\n"
            "W Roku 1744 Dnia 30 Lipca Odebrał Rezydencyą Sławetny Antoni Petrykowski od Sławetnego Franciszka Potokowicza.\n"
            "W Roku 1744 Dnia 2 Listopada Odebrał Rezydencyą Sławetny Grzegorz Pitaszkiewicz od Sławetnego Antoniego Petrykowskiego.\n"
            "W Roku 1745 Dnia 4 Lutego Odebrał Rezydencyą Sławetny Mikołay Biegay od Sławetnego Grzegorza Pitaszkiewicza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "148",
        "pagina": "pag. 74v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Czubartowski (młynarz podmiejski, aktor / instygator); Krzysztof Grzymek (pozwany); "
            "Tomasz Młynarczyk (świadek); Wojciech Michotek (wspomniany)"
        ),
        "kategoria": "Dekret / Apelacja / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z przedpościa 1745 r.: 1) sprawa apelacyjna między Janem Czubartowskim a Krzysztofem Grzymkiem o pobicie na gospodzie i na drodze oraz zniewagę słowną (sąd potwierdza dekret wójtowski w sprawie grzywien, a w sprawie potwarzy nakazuje Czubartowskiemu stawić świadectwo za tydzień); 2) inkwizycja na instancję Jana Czubartowskiego młynarza podmiejskiego — świadek Tomasz Młynarczyk zeznaje o zajściu w mieście przed szynkiem z Krzysztofem Grzymkiem i Wojciechem Michotkiem (dokończenie na pag. 75).",
        "kwoty_i_podatki": "Grzywny z dekretu wójtowskiego",
        "transkrypcja": (
            "74v\n"
            "Novus Annus 1745tus\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta ante Dominicam Oculi Proxima Anno Domini 1745to\n"
            "W sprawie y Akcyi między Uczciwym Janem Czubartowskim Aktorem sprawy a między Uczciwym Krzysztofem Grzymkiem ato ratione pobicia Pozwanego y razow sinych y krwią zaszłych tak na gospodzie jako też y na drodze zadanych od Aktora y czeladnika jego Pozwanemu o które zadanie y słuszne zastąpienie stanął Dekret w Urzędzie Woytowskim ażeby był grzywny Aktor y z czeladnikiem jego oddał Pozwanemu których to grzywien tudzież ninieyszego Dekretu nie odsyłamy ażeby nie miał wykonać według Dekretu Aktor.\n"
            "Ponieważ Aktor wnosi przed Sąd nasz skargę swoję że tu w obronie prawa mieyskiego jako niedawno do Miasta ze wsi przychodzień ubożego żona ciężkie miała kalumnie y słyszane z ust pomienionego Krzysztofa Grzymka że mnie publikował słowy nieuczciwemi y wyzwał na pojedynki bez dania okazyi jemu które to moje pobliski niewinnie słyszało tak wielu ludzi któremi lubo tego nie udowadniałem, ale tego mi przed Sądem przysięgą com kalumnie odniosł... My tedy na wniesioną skargę Jana Czubartowskiego przeciw Krzysztofowi Grzymkowi o kalumnie tak na drodze y gdziekolwiek mogły stać sądem naszym nakazuiemy Janowi Czubartowskiemu aby świadectwo stawił ad octavam od tego Piątku za tydzień tymczasem stronom obiema nakazuiemy aby przez ten czas żadney zwadki nie czynili między sobą.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta ante Dominicam Laetare Proxima Anno Dni 1745to\n"
            "Na Instancyą Uczciwego Jana Czubartowskiego Młynarza Podmieyskiego wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Tomasz Młynarczyk tacto pectore recognovit iż z Miasta szedłem z Krzysztofem Grzymkiem y z Woyciechem Michotkiem y mowił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "149",
        "pagina": "pag. 75",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Krzysztof Grzymek (pozwany); Jan Czubartowski (młynarz podmiejski, aktor); Wojciech Michotek (wspomniany); "
            "Franciszek Potokowicz (rezydent); Mikołaj Biegay (ustępujący rezydent); Antoni Petrykowski (rezydent)"
        ),
        "kategoria": "Dekret / Apelacja / Taksa zboża / Rezydencje",
        "opis_sprawy": "Cztery wpisy z 1745 r.: 1) dokończenie inkwizycji i dekret w sprawie Jana Czubartowskiego przeciw Krzysztofowi Grzymkowi (Grzymek skazany na 10 grzywien dla aktora i 4 grzywny Sądowi za publikę, Czubartowski ma przeprosić Grzymka; Czubartowski apeluje do Najwyższych Sądów Trybunału Zamojskiego, a Grzymek żąda zwrotu kosztów cyrulika); 2) Targ Srodopostny 1745 (pszenica ozima 16 zł, jara 12 zł, żyto ozime 11 zł, jęczmień 8 zł, tatarka 8 zł, owies 4 zł, groch bardzo piękny 18 zł); 3) odebranie rezydencji przez Franciszka Potokowicza od Mikołaja Biegaja na maj–lipiec (4 maja 1745); 4) odebranie rezydencji przez Antoniego Petrykowskiego od Franciszka Potokowicza na sierpień–październik 1745 r.",
        "kwoty_i_podatki": "10 grzywien aktorowi, 4 grzywny Sądowi; Targ Srodopostny 1745: pszenica ozima 16 zł, żyto 11 zł, groch 18 zł",
        "transkrypcja": (
            "75.\n"
            "...Krzysztof Grzymek do mnie y do Michotka: Ten Młynarz ten kiep chciał mi po wozie na batach... Więcey słow choć mówił do Michotka tom nie uważał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Czubartowskim Aktorem sprawy a Pozwanym Uczciwym Krzysztofem Grzymkiem ato ratione po kilka razy zelżenia na gospodzie y na drodze jako się z Inkwizycyi pokazało na Pozwanego że publikował Aktora z którego publikowania stanęła się zwadka y bić się za którą publikę ma dać Pozwany Aktorowi grzywien Dziesięć y Sądowi grzywien Cztery, a lubo Aktor appellował do Sądu naszego od Sądu Woytowskiego o grzywny pomienionemu Krzysztofowi Grzymkowi za jego pobicie tak na gospodzie jako y na drodze zastępowania więc to wszystko co iest Dekretem Woytowskim nakazano aby we wszystkich punktach Jan Czubartowski y z czeladnikiem jego uspokoił Krzysztofa Grzymka do którego uspokojenia ma czasu Jan Czubartowski do Poniedziałku przyszłego. Tym Dekretem Jan Czubartowski nie kontentował się appellował do Naywyższych Sądow Kommissyi Trybunału Zamoyskiego, Krzysztof zaś Grzymek ten punkt wniósł że po Dekrecie Woytowskim nie mogąc wycierpieć bolu rany do cerulika musiał się udać y powinien płacić cerulikowi.\n"
            "Targ Srodopostny w Roku 1745 Każdego in genere zboża Miary Lubelskiey korzec przedawany był:\n"
            "Pszenica Ozimia po Złotych Szesnascie\n"
            "Pszenica Jara po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Jedenascie\n"
            "Jęczmień po Złotych Osm\n"
            "Tatarka po Złotych Osm\n"
            "Owies po Złotych Cztery\n"
            "Groch bardzo piękny po Złotych Osmnascie\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta post Festum Inventionis Sanctae Crucis proxima Ano Dni 1745to\n"
            "W Roku wyżey wyrażonym Dnia 4tego Maia odebrał Rezydencyą Sławetny Franciszek Potokowicz od Sławetnego Mikołaia Biegaia na Trzy Miesiące pro Maio Junio et Julio.\n"
            "W tymże Roku odebrał Rezydencyą Sławetny Antoni Petrykowski od Sław. Franciszka Potokowicza pro Mensibus Augusto 7bri et 8bri."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "150",
        "pagina": "pag. 75v",
        "data_rok": "1745–1746",
        "osoby_i_podmioty": (
            "Maciej Piotrowczyk (protestant z żoną); Marcin Morel (pozwany); "
            "Grzegorz Pitaszkiewicz (rezydent); Antoni Petrykowski (ustępujący rezydent)"
        ),
        "kategoria": "Protestacja / Taksa zboża / Rezydencja",
        "opis_sprawy": "Cztery wpisy z lat 1745–1746: 1) protestacja Macieja Piotrowczyka z żoną przeciw Marcinowi Morelowi o porąbanie siekierą dwóch kół w wozie, gdy przyszli po koryto do rżnięcia świni (1745); 2) Targ Zboża w pierwszą niedzielę po św. Janie Chrzcicielu 1745 (pszenica ozima 16 zł, żyto ozime 12 zł, jęczmień 8 zł, tatarka 9 zł, owies 5 zł, grochu nie było); 3) odebranie rezydencji przez Grzegorza Pitaszkiewicza od Antoniego Petrykowskiego na listopad–styczeń (listopad 1745); 4) nagłówek aktu z początku 1746 r. (przed Oczyszczeniem NMP; ciąg dalszy na pag. 76).",
        "kwoty_i_podatki": "Targ po św. Janie 1745: pszenica ozima 16 zł, żyto 12 zł, jęczmień 8 zł, tatarka 9 zł, owies 5 zł",
        "transkrypcja": (
            "75v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda post Dominicam Pentecostes Proxima Anno Dni 1745to\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Piotrowczyk solennie z wielkim żalem z małżonką swoją protestowali się przeciw Uczciwemu Marcinowi Morelowi. Ciż Protestanci zajachawszy do Chałupy kędy kupił Marcin Morel po koryto świnie. Sama żona Protestantka poszła do izby y mowiła do Marcina Morela żeśmy przyjachali po koryto gdyż nam potrzebne, które zaraz począł się umawiać mówiąc że się y mnie zdadzą y rzekł że ja wam koła porąbię w tym poszła Protestantka do swego męża y mowiła że nie day koryta podźmy do Jana koryta opowiedzieć się. Jeszcze był Protestant z chlewa nie wyciągnął koryta, Marcin Morel przybiegłszy do woza tylko uchwycił z siekierą y porąbał dwa koła przednie jedno poślednie drugie któren wóz potępiony tamże u niego zostawili o co się protestanci iterum atque iterum protestuią.\n"
            "Targ Zboża w Krasniku w pierwszą Niedzielę po Swiętym Janie Chrzcicielu w Roku Ninieyszym 1745:\n"
            "Pszenica Ozimia po Złotych Szesnascie\n"
            "Żyto Ozimie po Złotych Dwanascie\n"
            "Jęczmień po Złotych Osm\n"
            "Tatarka po Złotych Dziewięć\n"
            "Owies po Złotych Pięć\n"
            "Grochu na tym targu nie było\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia post Diem Commemorationis Omnium Fidelium Defunctorum Ano Dni 1745to\n"
            "Odebrał Rezydencyą Sławetny Grzegorz Pitaszkiewicz od Sławetnego Antoniego Petrykowskiego na Trzy Miesiące 9bri Xbri et Januario.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Purificationis Beatissimae Virginis Mariae Proxima Anno Dni 1746"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part5 + records_part6
with open("/home/ubuntu/workspace/Gen/main_data_j30_part6.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#150) do main_data_j30_part6.json")
