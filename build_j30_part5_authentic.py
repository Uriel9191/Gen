#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 30 (skany 101-125 z 176, pag. 50-63, lata 1738-1750).
Łączy rekordy Partii 1-4 (#1-#100) z nowymi rekordami (#101-#125) do main_data_j30_part5.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part4.json", "r", encoding="utf-8") as f:
    part4 = json.load(f)

records_part5 = [
    {
        "nr_skanu": "101",
        "pagina": "pag. 50",
        "data_rok": "1742–1744",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (wójt z Piasku); Wojciech Troyczak (poborca z Piasku); "
            "Wojciech Czeley (wójt z Piasku); Marcin Zdyb (poborca z Piasku)"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Regestr składek i pogłównego dla Przedmieścia Piasek za lata 1742–1744: Mikołaj Nowaczek wójt (sympla 1 po 24 zł 6 gr / 24 zł 14 gr, sympla 3 — 72 zł 3 gr, marcowe 56 zł 25 gr, sympla 4 — 96 zł 24 gr), Wojciech Troyczak (wrześniowe 55 zł 12 gr), Wojciech Czeley (sympla 3 — 73 zł 12 gr, sympla 1 — 24 zł 14 gr, marcowe i wrześniowe 1743 — 55 zł 24 gr i 59 zł 25 gr) oraz Marcin Zdyb (sympla 4 — 97 zł 24 gr i 112 zł 16 gr, marcowe 1744 — 58 zł 28 gr).",
        "kwoty_i_podatki": "812 zł 27 gr (suma 13 pozycji 1742–1744 na Piasku)",
        "transkrypcja": (
            "50.\n"
            "Przedmieście Piasek\n"
            "Mikołay Nowaczek Woyt wybierał Składkę na Symplę 1 d. 2 Januarii 1742 A[nn]o: 24 / 6\n"
            "Tenże Nowaczek wybierał Składkę na Sympel 3 d. 4 Februarii 1742 A[nn]o: 72 / 3\n"
            "Tenże Nowaczek wybierał Pogłowne Marcowe 1742: 56 / 25\n"
            "Tenże Nowaczek wybierał Składkę na Sympel 4 d. 26 Marca 1742 Roku: 96 / 24\n"
            "Tenże Nowaczek wybierał Składkę na Symplę 1 d. 18 Czerwca 1742 Roku: 24 / 14\n"
            "Na tymże Przedmieściu w Roku 1742 wybierał Pogłowne Wrześniowe Woyciech Troyczak: 55 / 12\n"
            "W tymże Roku 1742 d. 24 8bris wybierał Woyciech Czeley Składkę na Sympel 3: 73 / 12\n"
            "Tenże Czeley Woyt wybierał Składkę na Symplę 1 w Roku 1743 d. 23 Januarii: 24 / 14\n"
            "Tenże Czeley wybierał Pogłowne Marcowe 1743: 55 / 24\n"
            "Tenże Czeley wybierał Pogłowne Wrześniowe: 59 / 25\n"
            "Na tymże Przedmieściu wybierał Marcin Zdyb Składkę na Sympel 4 d. 29 9bris 1743 A[nn]o: 97 / 24\n"
            "Tenże Zdyb wybierał Składkę na Sympel 4 d. 15 Januarii 1744 A[nn]o: 112 / 16\n"
            "Tenże Marcin Zdyb wybierał Pogłowne Marcowe w Roku 1744: 58 / 28"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "102",
        "pagina": "pag. 50v",
        "data_rok": "1742–1744",
        "osoby_i_podmioty": (
            "Andrzej Rymarczyk (wójt z Zarzecza); "
            "Krzysztof Czeley (wójt z Zarzecza); "
            "Szymon Kotron (wójt z Zarzecza)"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Regestr składek i pogłównego dla Przedmieścia Zarzecze za lata 1742–1744: Andrzej Rymarczyk wójt (sympla 1 — 29 zł 13 gr / 28 zł 23 gr, sympla 3 — 88 zł 9 gr, sympla 4 — 117 zł 22 gr, marcowe 51 zł 20 gr, wrześniowe 57 zł 25 gr), Krzysztof Czeley wójt (sympla 3 — 86 zł 9 gr, sympla 1 — 28 zł 23 gr, marcowe i wrześniowe 1743 — 51 zł 5 gr i 56 zł 23 gr) oraz Szymon Kotron wójt (sympla 4 — 116 zł 4 gr i 106 zł 20 gr, marcowe 1744 — 56 zł 26 gr).",
        "kwoty_i_podatki": "876 zł 22 gr (suma 13 pozycji 1742–1744 na Zarzeczu)",
        "transkrypcja": (
            "50v\n"
            "Przedmieście Zarzecze\n"
            "Andrzey Rymarczyk Woyt wybierał Składkę na Symplę 1 d. 2 Januarii 1742 A[nn]o: 29 / 13\n"
            "Tenże Rymarczyk wybierał Składkę na Sympel 3 d. 4 Februarii 1742 A[nn]o: 88 / 9\n"
            "Tenże Rymarczyk wybierał Pogłowne Marcowe w Roku 1742: 51 / 20\n"
            "Tenże Rymarczyk wybierał Składkę na Sympel 4 d. 26 Marca 1742 Roku: 117 / 22\n"
            "Tenże Rymarczyk wybierał Składkę na Symplę 1 d. 18 Czerwca 1742 Roku: 28 / 23\n"
            "Tenże Rymarczyk wybierał Pogłowne Wrześniowe w Roku 1742: 57 / 25\n"
            "Na tymże Przedmieściu wybierał Składkę Krzysztof Czeley Woyt na Sympel 3 d. 24 8bris 1742 A[nn]o: 86 / 9\n"
            "Tenże Czeley wybierał Składkę na Symplę 1 d. 23 Januarii 1743 A[nn]o: 28 / 23\n"
            "Tenże Czeley wybierał Pogłowne Marcowe 1743 Roku: 51 / 5\n"
            "Tenże Czeley wybierał Pogłowne Wrześniowe w Roku 1743: 56 / 23\n"
            "Na tymże Przedmieściu wybierał Szymon Kotron Woyt Składkę na Sympel 4 d. 29 9bris 1743 A[nn]o: 116 / 4\n"
            "Tenże Kotron wybierał Składkę na Sympel 4 d. 15 Janua. 1744: 106 / 20\n"
            "Tenże Kotron wybierał Pogłowne Marcowe w Roku 1744: 56 / 26"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "103",
        "pagina": "pag. 51",
        "data_rok": "1742–1744",
        "osoby_i_podmioty": (
            "Jakub Troyczak (wójt z Gór i Podlesia); "
            "Antoni Tokarczyk (wójt z Gór i Podlesia); "
            "Jan Cwieka (poborca z Gór i Podlesia); "
            "Krzysztof Grzymek (wójt z Gór i Podlesia)"
        ),
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Regestr składek i pogłównego dla Gór i Podlesia za lata 1742–1744: Jakub Troyczak (sympla 1 — 21 zł 17 gr), Antoni Tokarczyk (sympla 3 — 63 zł 6 gr i 64 zł 12 gr, marcowe 53 zł 7 gr i 54 zł 7 gr, sympla 4 — 86 zł 8 gr, sympla 1 — 21 zł 29 gr, wrześniowe 1743 — 52 zł 4 gr), Jan Cwieka (sympla 1 — 21 zł 29 gr, wrześniowe 1742 — 54 zł 6 gr) oraz Krzysztof Grzymek (sympla 4 — 86 zł 26 gr i 84 zł 4 gr, marcowe 1744 — 39 zł 22 gr). (Odwrocie 51v puste niefilmowane).",
        "kwoty_i_podatki": "703 zł 29 gr (suma 13 pozycji 1742–1744 na Górach i Podlesiu)",
        "transkrypcja": (
            "51.\n"
            "Góry y Podlesie\n"
            "Jakub Troyczak Woyt wybierał Składkę na Symplę 1 d. 2 Januarii 1742 A[nn]o: 21 / 17\n"
            "Na tychże Przedmieściach Antoni Tokarczyk Woyt wybierał Składkę na Sympel 3 d. 4ta Februarii 1742 A[nn]o: 63 / 6\n"
            "Tenże Tokarczyk wybierał Pogłowne Marcowe w Roku 1742: 53 / 7\n"
            "Tenże Tokarczyk wybierał Składkę na Sympel 4 d. 26 Marca 1742 Roku: 86 / 8\n"
            "Na tymże Przedmieściu wybierał Składkę na Symplę 1 Jan Cwieka d. 18 Junii 1742 A[nn]o: 21 / 29\n"
            "Tenże Cwieka wybierał Pogłowne Wrześniowe w Roku 1742: 54 / 6\n"
            "Item Antoni Tokarczyk wybierał Składkę na Sympel 3 d. 24 8bris 1742 A[nn]o: 64 / 12\n"
            "Tenże Tokarczyk wybierał Składkę na Symplę 1 d. 23 Januarii 1743 Anno: 21 / 29\n"
            "Tenże Tokarczyk wybierał Pogłowne Marcowe 1743 Rok.: 54 / 7\n"
            "Tenże Tokarczyk wybierał Pogłowne Wrześniowe 1743 Roku: 52 / 4\n"
            "Na tymże Przedmieściu wybierał Krzysztof Grzymek Woyt Składkę na Sympel 4 d. 29 9bris 1743 A[nn]o: 86 / 26\n"
            "Tenże Grzymek wybierał Składkę na Sympel 4 Dnia 15 Stycznia 1744 Roku: 84 / 4\n"
            "Tenże Grz[ymek wybierał Pogłowne] Marcowe w Roku 1744: 39 / 22"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "104",
        "pagina": "pag. 52",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Mosiek Lewkowicz [Mosko Lewkowicz] (starozakonny, nabywca); "
            "Marcyall Blumberg [P. C. A. Blumberg] (wielmożny pan, z Zamościa); "
            "Grzegorz Pilaszkiewicz (burmistrz); Franciszek Potokowicz (burmistrz); "
            "Antoni Petrykowski (burmistrz); Mikołaj Biegay (burmistrz); "
            "Maciej Łaszkowicz (ławnik); Antoni Pilaszkowicz (ławnik); Antoni Szulciński (ławnik); "
            "Jędrzej Świtała (woźny / sługa miejski)"
        ),
        "kategoria": "Intromisja / Aprobata zapisu",
        "opis_sprawy": "Intromisja z piątku po św. Agacie 1750 r. na rzecz Starozakonnego Mośka Lewkowicza do pustego placu za sumę 250 zł na podstawie zapisu aprobowanego w Zamościu 29 stycznia 1750 r. przez Marcyalla Blumberga (własnoręczny podpis: P. C. A. Blumberk mapro); obecni burmistrze Grzegorz Pilaszkiewicz, Franciszek Potokowicz, Antoni Petrykowski, Mikołaj Biegay, ławnicy Maciej Łaszkowicz, Antoni Pilaszkowicz, Antoni Szulciński oraz sługa miejski Jędrzej Świtała.",
        "kwoty_i_podatki": "250 zł (suma zapisu na placu)",
        "transkrypcja": (
            "52.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6 Sanctae Agatae Virginis et Mar. proxima 1750 Anno\n"
            "Przed Urzędem y Aktami Ninieyszemi Woytowskiemi Radzieckiemi przysięgłemi Kraśnickiemi personaliter stanąwszy Starozakonny Mosiek Lewkowicz pokazał Kontrakt przedażny pisany od Starozakonney Szandlowey na półplacu... które półplacu między miedzami z jednej strony Ryfki z drugiej strony... za Summę Złotych 250 aprobowany w Zamku Zamoyskim przez P. C. A. Blumberga... na którey Intromissyi byli Sławetni Mężowie Grzegorz Pilaszkiewicz Franciszek Potokowicz Antoni Petrykowski Mikołaj Biegay Burmistrze Kraśniccy Maciej Łaszkowicz Antoni Pilaszkowicz Antoni Szulciński Ławnicy którzy po trzy kroć obwoławszy przez Opatrznego przysięgłego Jędrzeja Świtałę Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Kopia approbacyi tego zapisu\n"
            "Ten zapis na grunt w Mieście Kraśniku przez Leję Szandlową Mośkowi Lewkowiczowi zeznany y na osoby Jego y Sukcessorow służący w wszystkich punktach y kondycyach approbuie... Datt. Zamościi d. 29 Januarii 1750 Anno\n"
            "P: C: A: Blumberk mapro"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "105",
        "pagina": "pag. 52v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Mosiek Lewkowicz (obywatel kraśnicki, nabywca); "
            "Berek Markowicz; Wulf Berkowicz (syn Berka Markowicza); "
            "Marcyall Blumberg; Grzegorz Pilaszkiewicz (burmistrz); Franciszek Potokowicz (burmistrz); "
            "Antoni Petrykowski (burmistrz); Mikołaj Biegay (burmistrz); "
            "Maciej Łaszkowicz (ławnik); Antoni Pilaszkowicz (ławnik); Antoni Szulciński (ławnik); "
            "Andrzej Sadowski (pisarz); Jędrzej Świtała (woźny); "
            "Jędrzej Marcowicz (strona ugody); Małżonka Jędrzeja Marcowicza; "
            "Józef Bąk (nieboszczyk); Maciej Łapka; Bartłomiej Łapka"
        ),
        "kategoria": "Intromisja / Komplanacja rodzinna",
        "opis_sprawy": "Dwa wpisy z 1750 r.: 1) intromisja dla Mośka Lewkowicza do domostwa i sklepu murowanego przed Szkołą Żydowską należących do Berka Markowicza i syna jego Wulfa Berkowicza za sumę 850 zł (z aprobatą Marcyalla Blumberga); 2) komplanacja z piątku po niedzieli Laetare 1750 r. między Jędrzejem Marcowiczem z żoną (córką z powtórnego małżeństwa Józefa Bąka) a braćmi Łapkami o 13 zł spadkowych i 9 zł wyłożonych na pogrzeb nieboszczyka Józefa Bąka.",
        "kwoty_i_podatki": "850 zł (domostwo i sklep murowany); 13 zł i 9 zł (komplanacja po J. Bąku)",
        "transkrypcja": (
            "52v\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami ninieyszemi przysięgłemi Kraśnickiemi personaliter stanąwszy Starozakonny Mosiek Lewkowicz obywatel kraśnicki pokazał zapis kompromissalny na Berka Markowicza obywatela kraśnickiego y syna jego Wulfa Berkowicza na domostwo y sklep murowany przed Szkołą Żydowską stojące za Summę zaciągnioną Złotych Polskich 850 y Skrypt W. Jmci Pana Marcyalla Blumberga aby była dana Intromissya na to domostwo Mośkowi Lewkowiczowi do którego domostwa byli deputowani Sławetni Mężowie Grzegorz Pilaszkiewicz Franciszek Potokowicz Antoni Petrykowski Mikołaj Biegay Burmistrze Maciej Łaszkowicz Antoni Pilaszkowicz Antoni Szulciński Ławnicy Andrzej Sadowski Pisarz którzy obwoławszy przez Opatrznego przysięgłego Jędrzeja Świtałę pod zieloną ruzgą oddali co jest zapisano.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6 post Dominicam Laetare proxima 1750 Anno\n"
            "Między Uczciwym Jędrzejem Marcowiczem y Żoną Jego spłodzoną z Jozefa Bąka powtórnego małżeństwa z Łapkami z drugiey strony będącemi zaproszonemi za przyjaciół między niemi pomienionemi takowe czynimy rozporządzenie. Lubo było pierwsze rozporządzenie ale uważając że mało tych dzieci z woli Pana Boga żyje a niey nie sprawa za teraznieyszych Złotych 13 na dalszy wikt y śmierć y z temi Złotych dziewięć co dali Łapkowie na pogrzeb nieboszczyka Jozefa Bąka zło: 9 to niema odbierać Jędrzey Marcowicz złotych czterech od Łapków tylko kwituje ma sobie odebrać jako już z tejże będący na tey komplanacyi zaproszonemi nie umie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "106",
        "pagina": "pag. 53",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Antoni Tokarz (przyjaciel ugody); Jan Łukasik (przyjaciel ugody); "
            "Bartłomiej Rzadkowski (przyjaciel ugody); Jędrzej Jay (przyjaciel ugody); "
            "Jędrzej Marcowicz; Żona Jędrzeja Marcowicza; Maciej Łapka; Bartłomiej Łapka"
        ),
        "kategoria": "Komplanacja rodzinna",
        "opis_sprawy": "Zakończenie komplanacji rodzinnej Jędrzeja Marcowicza i jego żony z Maciejem oraz Bartłomiejem Łapkami — własnoręczne znaki krzyża stron i zaproszonych przyjaciół (Antoni Tokarz, Jan Łukasik, Bartłomiej Rzadkowski, Jędrzej Jay). (Odwrocie 53v puste niefilmowane).",
        "kwoty_i_podatki": "brak (jak na skanie #105)",
        "transkrypcja": (
            "53.\n"
            "[...]iący pisać kładziemy znaki krzyża św. z tego strony Jędrzeja Marcowicza Antoni Tokarz (+), Jan Łukasik (+), ze strony Łapków Antoni Tokarz (+), Bartłomiey Rzadkowski (+), Jędrzey Jay (+) mają na to się podpisować kładąc krzyże jako się tą komplanacyą kontentujemy.\n"
            "Jędrzey Marcowicz z żoną swoią (+)\n"
            "Maciej Łapka (+)\n"
            "Bartłomiey Łapka (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "107",
        "pagina": "pag. 54",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Wojciech Rycerz (sołtys ze wsi Dzierzkowic); "
            "Wigdor Leybowicz Czapnik [Niewierny Wigdor Leybowicz Czapnik] (obywatel kraśnicki); "
            "Ksiądz Malan Thaterych [Ksiądz Malan Thaterych?] (proboszcz kraśnicki, kanonik regularny)"
        ),
        "kategoria": "Darowizna długu na rzecz Kościoła",
        "opis_sprawy": "Zeznanie przed Urzędem Wójtowsko-Ławniczym (piątek po Oczyszczeniu NMP 1750 r.) złożone przez uczciwego Wojciecha Rycerza, sołtysa ze wsi Dzierzkowic, o pożyczeniu przed trzema laty 200 zł na budynek Żydowi Wigdorowi Leybowiczowi Czapnikowi; wobec trudności w odzyskaniu długu Rycerz daruje tę sumę Kościołowi Kraśnickiemu na ręce proboszcza kanonika regularnego (podpis krzyżykiem).",
        "kwoty_i_podatki": "200 zł (darowizna długu na Kościół Kraśnicki)",
        "transkrypcja": (
            "54.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Purificationis Gloriosissimae Virginis Mariae Proxima A[nn]o Dni 1750.\n"
            "Przed Urzędem y Aktami Ninieyszemi Woytowskiemi Ławniczemi Przysięgłemi Kraśnickiemi Stanąwszy Personaliter Uczciwy Wojciech Rycerz Sołtys ze wsi Dzierzkowic zeznał y wyrażliwemi słowy wyznał iż mając Dług u Niewiernego Wigdora Leybowicza Czapnika Obywatela Kraśnickiego Złt. Pol. 200 od lat trzech ktorych to Złt. Dwuchset pożyczyłem wyżey pomienionemu Wigdorowi na Budynek ktorych do tych czas nie mogłem odebrać y nie odebrałem gdyż mię tylko zwłóczył y do kosztu przyprowadzał teraz y upominając się. Więc wziąwszy dobrą Intencyą do Chwały P. Boga Kościoła tuteyszego Kraśnickiego aby te pieniądze nie przepadły Odkazuję y daię Wielmoż. Jmci X. Malanemu Thaterychowi [?] Proboszczowi Kraśnickiemu Kanonikowi Regularnemu Montis Laretani ktorego Jmci Xięndza upraszam aby te pieniądze odebrał y na Chwałę P. Boga obrocił gdyżem y Prowizyi Szeląga przez te lata nie wziął na co dla lepszej wiary y pewności jakom te pieniądze wiecznemi czasy darował w Aktach Mieyskich zapisuję nie umiejący pisać znak krzyża św. kładę.\n"
            "Woyciech Rycerz (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "108",
        "pagina": "pag. 54v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Franciszek Barankiewicz (aktor); "
            "Kazimierzowa Barankiewiczowa (pozwana); "
            "Kazimierz Młynarski (zięć pozwanej, pozwany); "
            "Jan Barankiewicz (nieboszczyk, dziad aktora); "
            "Józef Godowski (świadek)"
        ),
        "kategoria": "Dylacja / Inkwizycja / Spór spadkowy",
        "opis_sprawy": "Trzy wpisy z 1750 r. dotyczące procesu spadkowego Franciszka Barankiewicza przeciw Kazimierzowej Barankiewiczowej i jej zięciowi Kazimierzowi Młynarskiemu o ogród i grunta po dziadzie Janie Barankiewiczu: dylacja na okazanie dokumentów, zeznanie świadka Józefa Godowskiego o trzech niwach (Sytarska, Szafrańkowska, Pańgłowska) oraz kontynuacja przewodu.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "54v\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta post Festum Sancti Mathaei Apostoli proxima Anno Dni 1750\n"
            "W sprawie y Akcyey wniesioney przez Uczciwego Franciszka Barankiewicza Aktora sprawy a pozwaną Uczciwą Kazimierzową Barankiewiczową y Kazimierzem Młynarskim zięciem pozwanej ratione Sukcessyi po nieboszczyku Janie Barankiewiczu Dziadem Aktorowem to iest o ogrod y inne grunta o ktory się ogrod upomina aktor więc daie się dylacya do piątku przyszłego aby dokumenta strony obiedwie pokazały lub świadectwa pod ktorą dylacyą strony obiedwie maią stawać przez pozwu.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta post Festum Sancti Casimiri proxima 1750\n"
            "Na Instancyą Uczciwego Franciszka Barankiewicza wysłuchana iest Inkwizycya.\n"
            "1mus Testis Uczciwy Jozef Godowski zeznał iż ja tego wiadomym że Nieboszczyk Jan Barankiewicz stary miał niwek trzy Sytarską jedną druga Szafrańkowska trzecia Pańgłowska więc obadwa Barankiewiczowie obopolnie przedali tak Sytarską jako y Szafrańkowską.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Franciszkiem Barankiewiczem Aktorem Sprawy a Pozwanymi Kazimierzową Barankiewiczową y Kazimierzem Młynarskim zięciem pozwanej ato ratione ogroda po nieboszczyku Starym Barankiewiczu jako się na pierwszym terminie Aktor skarżył..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "109",
        "pagina": "pag. 55",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Franciszek Barankiewicz (protestujący); "
            "Kazimierzowa Barankiewiczowa; Kazimierz Młynarski; "
            "Sebastian Pawlicki (wnioskodawca / aktor); "
            "Maciej Wilczek (świadek); "
            "Krzysztof Rusak (aktor); Jakub Zimniak (pozwany)"
        ),
        "kategoria": "Protestacja / Inkwizycja / Sprawa o kradzież",
        "opis_sprawy": "Cztery wpisy z marca 1750 r.: 1) odesłanie sporu Barankiewiczów do ugody przyjacielskiej; 2) protestacja Franciszka Barankiewicza przeciw Kazimierzowej Barankiewiczowej i Kazimierzowi Młynarskiemu o niestawienie się do zgody; 3) zeznanie Macieja Wilczka na instancję Sebastiana Pawlickiego oczyszczające go z zarzutu złodziejstwa; 4) początek sprawy Krzysztofa Rusaka i Sebastiana Pawlickiego przeciw Jakubowi Zimniakowi o kradzież kury i sprzedaż jej Żydówce.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "55.\n"
            "[...] y dana była dylacya aby dokumenta pokazali na terminie dzisiejszym ale dokumentow nie pokazali y Sąd żadney nima informacyi jakiem prawem ten ogród nabyty y komu należy zatym Sąd tę sprawę oddał na przyjaciół aby mogli Aktora y Pozwaną pogodzić.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi die Sabathi post Festum Sancti Casimiri proxima Anno 1750\n"
            "Przed tymże Sądem y Aktami ninieyszemi stanąwszy Uczciwy Franciszek Barankiewicz solennie się protestował przeciw Uczciwey Kazimierzowey Barankiewiczowey y Kazimierzowi Młynarskiemu zięciowi pozwanej iż mając nakazane z Sądu aby się ludzie pogodzili protestant według nakazania sądowego stawił swoich przyjaciół a pozwana nie stawiła y nie chce stanąć o co iterum atque iterum protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi post Dominicam Laetare Feria Sexta proxima 1750 Anno\n"
            "Na Instancyą Uczciwego Sebastiana Pawlickiego wysłuchana iest Inkwizycya.\n"
            "1mo Uczciwy Maciey Wilczek to zeznał żem ja nie słyszał od Zimniaka ani od niego żem by miał zadawać Pawlickiemu złodziejstwa żadnego.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Krzysztofem Rusakiem y Sebastianem Pawlickim Aktorami a Pozwanym Jakubem Zimniakiem o ukradzenie kury Rusakowey ktorą kurę wzięła Zimniakowa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "110",
        "pagina": "pag. 55v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Jakub Zimniak; Żona Jakuba Zimniaka; Krzysztof Rusak; Sebastian Pawlicki; "
            "Franciszek Barankiewicz (aktor); Kazimierzowa Barankiewiczowa (pozwana); "
            "Kazimierz Młynarski (pozwany); Żona Kazimierza Młynarskiego (pozwana); "
            "Jan Barankiewicz (stary, dziad)"
        ),
        "kategoria": "Dekret / Spór spadkowy",
        "opis_sprawy": "Dwa wpisy z 1750 r.: 1) dokończenie dekretu w sprawie kury Krzysztofa Rusaka i Sebastiana Pawlickiego przeciw Jakubowi Zimniakowi (grzywna 1 i dzień więzienia dla Zimniakowej, przysięga oczyszczająca oraz 1 grzywna dla Rusaka za pobicie gospodyni); 2) początek dekretu w sporze Franciszka Barankiewicza z Kazimierzową Barankiewiczową i Kazimierzem Młynarskim z żoną o ogród po dziadzie starym Janie Barankiewiczu.",
        "kwoty_i_podatki": "1 grzywna Sądowi od Zimniakowej; 1 grzywna Sądowi od Rusaka",
        "transkrypcja": (
            "55v\n"
            "[...] y przedała ią żydówce jako się przysięgą nie wywiedzie żem nie wzięła ale z krzywdy żem nie chciała ustąpić z chałupy to mię to uczyniła. Sąd sprawy wyrozumiawszy nakazuie Zimniakowey aby dała Sądowi grzywnę iedną y więzienia dzień siedziała o zadanie Pawlickiemu jakoby miał kraść czego nie pokazała. Świadek na to ma się Juramentem odwieść jako tego nie mówiła ani to na niego takie y krzywdę Rusak ma dać także grzywnę Sądowi za to co gospodynią bił y więzienie ma siedzieć.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Franciszkiem Barankiewiczem Aktorem Sprawy a Pozwanymi Kazimierzową Barankiewiczową y Kazimierzem Młynarskim y żoną jego Pozwanemi ato ratione ogroda po nieboszczyku Starym Barankiewiczu Dziadu Aktora y pozwanych który ogród był w possessyi przez lat kilkadziesiąt y do tych czas trzymają. Pomienieni Pozwani y odpowiadają że jako mój mąż trzymał tak y ja z dziećmi musi nie upominać poko mój mąż żył. Aktor odpowiada mówiąc nieboszczyk ociec mój y stryj..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "111",
        "pagina": "pag. 56",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Franciszek Barankiewicz; Jan Barankiewicz; Kazimierz Barankiewicz; "
            "Kazimierzowa Barankiewiczowa; "
            "Jan Okoń (aktor); Małżonka Jana Okonia (aktorka); "
            "Maciej Młynarczyk (pozwany)"
        ),
        "kategoria": "Dekret spadkowy / Ugoda o pobicie",
        "opis_sprawy": "Dwa wpisy z wiosny 1750 r.: 1) dokończenie dekretu w sprawie Barankiewiczów — sąd przysądza ogród po dziadzie Franciszkowi Barankiewiczowi (z obowiązkiem zapłaty 8 zł stryjence i 2 zł od Barankiewiczowej, razem 10 zł); 2) początek ugody zawartej przed Urzędem Wójtowsko-Ławniczym (środa po niedzieli Laetare 1750 r.) między Janem Okoniem z żoną a Maciejem Młynarczykiem.",
        "kwoty_i_podatki": "40 zł (dawna sprzedaż ogrodu) / 16 zł (wybrane); 8 zł + 2 zł = 10 zł (spłata w dekrecie)",
        "transkrypcja": (
            "56.\n"
            "[...] moiem przedali niwek dwie to się pieniędzmi dzielili a po śmierci ojca mego to przedał stryj mój ogród jeden y z niwki trzeciey nastawił tym że złotych dwanaście a mnie z tego nie dał nic y ten drugi ogród co jeszcze jest tego chcą przedać a mnie od niego odpychają a to grunta wszystkie były po nieboszczyku Dziadu moiem starym Barankiewiczu. Sąd sprawy zważywszy tak decyduje a ponieważ niwki obopolnie Jan y Kazimierz Barankiewiczowie przedali to się innemi gruntami powinni byli dzielić ale po śmierci Jana Barankiewicza nieboszczyk Kazimierz Barankiewicz przedał ogród za Złotych czterdzieści y wybrał zło 16 a nie dał nic Bratankowi z tych pieniędzy to się ten ogród przysądza Franciszkowi Barankiewiczowi tylko aby dał Franciszek Barankiewicz Stryjence swoiej złotych Ośm Barankiewiczowa aby dała zło 2 Franciszkowi razem złotych dziesięć.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta post Dominicam Laetare proxima Anni 1750.\n"
            "Między Uczciwym Janem Okoniem z Małżonką swoią z iedney, a między Pracowitym Macieiem Młynarczykiem z Drugiey Strony stała się pewna ugoda..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "112",
        "pagina": "pag. 56v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Antoni Petrykowski (ławnik / przyjaciel ugody); Antoni Pilaszkowicz (ławnik / przyjaciel ugody); "
            "Jan Okoń; Janowa Okoniowa; Maciej Młynarczyk; "
            "Marcin Koza; Stanisław Piotrowczyk; Marcin Młynarczyk; "
            "Mikołaj Biegay (podskarbi bracki); Bartłomiej Zdyb (były podskarbi); "
            "Marcin Zdyb (brat Bartłomieja, były podskarbi)"
        ),
        "kategoria": "Ugoda o pobicie / Skarga bracka",
        "opis_sprawy": "Dwa wpisy z 1750 r.: 1) dokończenie ugody Jana Okonia z Maciejem Młynarczykiem o pobicie Janowej Okoniowej (zapłata 5 zł, znaki krzyża stron i przyjaciół: Jan Okoń, Antoni Petrykowski, Antoni Pilaszkowicz, Marcin Koza, Stanisław Piotrowczyk, Marcin Młynarczyk); 2) skarga Mikołaja Biegaja podskarbiego brackiego (piątek po niedzieli Exaudi 1750 r.) przeciw braciom Bartłomiejowi i Marcinowi Zdybiom z Gór o zaległy przez dwa lata (od 1746 r.) wyderkaf bracki w kwocie 3 zł 15 gr.",
        "kwoty_i_podatki": "5 zł (dla Janowej Okoniowej); 3 zł 15 gr (zaległy wyderkaf Bractwa Różańcowego)",
        "transkrypcja": (
            "56v\n"
            "Ugoda w ten niżey opisany sposób ratione pobicia: Na którey Ugodzie byli proszeni Sławetny Antoni Petrykowski Sławetny Antoni Pilaszkowicz Ław: Która Ugoda stała się przy tych mężach takowa: że pobita Janowa Okoniowa będzie w skarbcu darować y ustępne urazy y konfuzyą swoię Matyaszowi Młynarczykowi Jednakże za bolesne y niesłuszne pobicie według uwagi proszących przyjaciół dał pomieniony Maciey Młynarczyk co instanter Janowej Okoniowej Złotych Pięć: Na którey to Ugodzie pomienieni Przyjaciele podpisują się przy wyrażeniu Imion swoich Rękami swemi jako to:\n"
            "Jan Okoń kładzie krzyż (+)\n"
            "Antoni Petrykowski (+)\n"
            "Antoni Pilaszkowicz (+)\n"
            "Marcin Koza (+)\n"
            "Stanisław Piotrowczyk (+)\n"
            "Marcin Młynarczyk (+)\n"
            "Actum Crasnicij Coram Officio Consulari Crasniciensi Composito Jurato Feria 6ta post Dominicam Exaudi Millesimo Septingentesimo Quinquagesimo.\n"
            "Przed Urzędem y Aktami naszemi Radzieckiemi Przysięgłemi Kraśnickiemi Stanąwszy Sławetny Mikołay Biegay Podskarbi Bracki Solennie się żali przeciw Bartłomiejowi y Marcinowi Bratu Jego Zdybiom na Górach, Którzy będąc Podskarbimi w Roku 1746 nie uczynili zadość Wyderkafu do Bractwa należącego przez lat Dwie Złt. 3 groszy 15 które maią oddać in Instanti nie odwłócząc..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "113",
        "pagina": "pag. 57",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (manifestant); Szymon Marszałek (wójt kraśnicki); "
            "Wojciech Potokowicz; Kazimierz Młynarski; Matyasz Kępa (nieboszczyk szwagier); "
            "Józef Godowski; Szymon Frankiewicz"
        ),
        "kategoria": "Manifest / Oskarżenie o kradzież",
        "opis_sprawy": "Manifestacja Sławetnego Grzegorza Pilaszkiewicza przed Urzędem Wójtowsko-Ławniczym (przed Zesłaniem Ducha Świętego 1750 r.) przeciwko wójtowi Szymonowi Marszałkowi, Wojciechowi Potokowiczowi i Kazimierzowi Młynarskiemu o potajemne zmowy po gospodach i wydanie ekstraktu na niwkę po szwagrze Matyaszu Kępie, przy jednoczesnym oskarżeniu Kazimierza Młynarskiego i jego rodziców o kradzież świń Józefowi Godowskiemu i dojnej kozy Szymonowi Frankiewiczowi (ukrytej pod dachem i w chlewku).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "57.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 2da ante Festum Sancti Pentecostes proxima Ao 1750.\n"
            "Ponieważ dostaią mi się słyszeć od Ludzi Różnych mieszczan y Przedmieszczan jako Kazimierz Młynarski w gospodzie krzyczeć zwykł na tę Niwkę którą trzymam po szwagrze swoim Matyaszu Kępie. Więc stanąwszy Sławetny Grzegorz Pilaszkiewicz przed Urzędem Radzieckim Kraśnickim Solennie się manifestuie przeciw Sławetnemu Szymonowi Marszałkowi Woytowi Kraśnickiemu że przez niedziel 7 po Wielkiej Nocy chodząc z Wojciechem Potokowiczem y z Kazimierzem Młynarskim po gospodach radząc sobie jaki sposób wynaleźć żeby mógł Kazimierz Młynarski Niwkę po Matyaszu Kępie odebrać: dodaie wzmiank. Szymon Marszałek jako to jest w księgach zapisano... Więc ja mając słuszną racyą y należytą pretensyą jako po szwagrze swoim do tey Niwki nie słyszałem o żadnej Intromissyi do tey Niwki którą ja już trzymam lat 4... Nadto świadectwo publiczne Ludzi różnych mieszczan y Przedmieszczan którzy wiadomi będą dobrze o tey Akcyi Kazimierza Młynarskiego Ojca y matki jego że pokradli świnie Jozefowi Godowskiemu y P. Szymonowi Frankiewiczowi kozę starą dojną którą podczas święta S. Marcina wprowadził na gorę pod dach gdzie będący Dziadowie żebracy nocując gdy beczała na gorze pytali się co tam koza robi a Kazimierz Młynarski odpowiedział sam ją tam zaprowadził potym w krótkim czasie wyszła wizya od P. Szymona Frankiewicza Woyta która wizya znalazła wieprza zabitego oprawnego w skrzyni zaszytego przy którym dokumen[cie] posłał Urząd po Kazimierza Młynarskiego którego wyrozumiawszy sprawę jego złego uczynku kazano wsadzić do więzienia. Potym P. Frankiewicz rekirował swey kozy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "114",
        "pagina": "pag. 57v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (burmistrz, wnioskodawca); "
            "Jędrzej Kępa (świadek); Maciej Kępa; Kazimierz Młynarski; "
            "Józef Godowski; Domin Młynarski; Adam Sołoniak; "
            "Janowa Barankiewiczowa (wdowa); Szymon Frankiewicz; "
            "Antoni Szulciński (stary ławnik, świadek); Wojciech Potokowicz; Żyd Bruski [Żyd Bruski?]"
        ),
        "kategoria": "Inkwizycja (kradzież bydła i trzody)",
        "opis_sprawy": "Dokończenie manifestacji Grzegorza Pilaszkiewicza oraz dwa pierwsze zeznania w inkwizycji przed św. Antonim 1750 r.: 1) Jędrzej Kępa zeznał, że Maciej Kępa i Kazimierz Młynarski zagnali i zabili siedmioro świń Józefa Godowskiego, dwoje prosiąt Adama Sołoniaka, świnię wdowy Janowej Barankiewiczowej oraz kozę Szymona Frankiewicza (zakopaną pod progiem w chlewku); 2) stary ławnik Antoni Szulciński zeznał o naradach z Wojciechem Potokowiczem i Kazimierzem Młynarskim w gospodzie u Żyda Bruskiego i u Wójta.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "57v\n"
            "[...] niebędący za rozkazaniem statecznym niwki po szwagrze Matyaszu Kępie... Quod Actis praesentibus susceptum.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 6ta ante Festum Sancti Antonii de Padua proxima Ao 1750\n"
            "Na Instancyą Sław. Grzegorza Pilaszkiewicza Burm. Kraś. wysłuchana iest Inkwizycya której tenor sequitur talis.\n"
            "1mus Testis Jędrzey Kępa zeznał iż siedmioro świń Jozefowi Godowskiemu zaganiając alias zatykając do sieni zabijali to iest Maciey Kępa z Kazimierzem Młynarskim y te świnie iedli które Jozef Godowski upominał kilka razy Dominowi Młynarskiemu żeś moje świnie u ciebie zostają y za to odpowiedział Domin na to odpowiedział Godowskiemu ja o tym nie wiem. Potym ciż sami wyżey pomienieni Adamowi Sołoniakowi zabili dwoie prosiąków y zjedli. Także Janowey Barankiewiczowey wdowie w sieni świnię zabili y zjedli. Także Sławetnemu Szymonowi Frankiewiczowi zabił kozę przyprowadziwszy w dom Kazimierz Młynarski y zabili ią w dzień samego S. Marcina którym Matka Młynarskiego widziawszy kozę w mieście na rynku będąc przyszedłszy w dom mówiła Maćku y ty Kazimierzu idźcie y przyprowadźcie ją: ciż usłuchawszy poszli y przyprowadziwszy w dom kozę zabili mięso schowali a skurę z wnętrznościami w dół zakopali w chlewku pod progiem: co pod sumieniem te słowa uderzywszy się w piersi zeznał.\n"
            "2dus Testis Antoni Szulciński stary Ławnik Urzędu Kraśnickiego to pod sumieniem wyznał iż będąc w Gospodzie u Żyda Bruskiego nas trzech to iest Woyciech Potokowicz Kazimierz Młynarski ktory Kazimierz Młynarski prosił Woyciecha Potokowicza aby z nim poszedł do P. Woyta któremu Woyciech powiedział po co ja mam pójść do P. Woyta Młynarski powiedział nie chce mi Extraktu wydać Woyciech się pytał dla czego ma wydać na to Kazimierz odpowiedział wiem ja dla czego bo to wszystko Grzegorz Pilaszkiewicz wojuje..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "115",
        "pagina": "pag. 58",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Józef Godowski (świadek); Matyasz Kępa; Domin Młynarski; "
            "Kazimierz Montowski [Kazimierz Korkowski?] (świadek); "
            "Matyaszowa Kępina (świadek); Adam Sołoniak; Janowa Barankiewiczowa; Szymon Frankiewicz; "
            "Antoni Petrykowski (burmistrz ustępujący); Franciszek Potokowicz (burmistrz obejmujący); "
            "Kazimierzowa Lachuniowa (aktorka); Janowa Jazdykowa (pozwana); "
            "Szymon Bycik [Szymon Bylik?] (ze wsi Stróży, aktor); Marcin Morel (pozwany)"
        ),
        "kategoria": "Inkwizycja / Elekcja prezydencji / Dylacja",
        "opis_sprawy": "Cztery wpisy z lata 1750 r.: 1) dokończenie inkwizycji (zeznania Józefa Godowskiego o zwrocie 8 zł, Kazimierza Montowskiego i Matyaszowej Kępiny przyznającej się do udziału w kradzieży świń i kozy); 2) przekazanie prezydencji przez Antoniego Petrykowskiego Franciszkowi Potokowiczowi na 12 niedziel (po Wniebowzięciu NMP); 3) dylacja w sporze Kazimierzowej Lachuniowej przeciw Janowej Jazdykowej o szkodę w zbożu i złamanie płotu; 4) początek sprawy pracowitego Szymona Bycika ze Stróży przeciw Marcinowi Morelowi o kawałek mięsa.",
        "kwoty_i_podatki": "8 zł (zapłacone Józefowi Godowskiemu)",
        "transkrypcja": (
            "58.\n"
            "3tius Testis Jozef Godowski Mieszczanin Kraśnicki to zeznał pod sumieniem że temu samemu świnie siedmioro Matyasz Kępa z Dominem Młynarskim zjedli kradzionym sposobem które według sądu mieyskiego zapłacili pomienieni Domin Młynarski y Kępa złotych ośm jak musieli.\n"
            "4tus Testis Kazimierz Montowski to zeznał że siedmioro świni pokradli Domin Młynarski z Matyaszem Kępą y z domowemi swemi które zjedli y zapłacili publicznie Jozefowi Godowskiemu.\n"
            "5tus Testis Matyaszowa Kępina toż samo wyznała że Matyasz mąż jey z Kazimierzem Młynarskim pokradli świni siedmioro Jozefowi Godowskiemu y porazbili y pojedli. Tudzież y Adamowi Sołoniakowi świni dwoie pokradłszy z cebrami zabili y pojedli. Także y Janowey Barankiewiczowey z korzyścili świnie jedne którą zabili y jedli przy tym był sam Domin stary Młynarski gospodarz ktory do [...] przedał wnętrzności z tej świni Barankiewiczowey za mąż do wody y z wodą puścił. Tak sama Matyaszowa Kępina y to wyznała że kozę P. Frankiewicza w rynku złapawszy przyprowadziwszy w dzień S. Marcina zaprowadzili na górę gdzie na ten czas był z drugiej strony Domu u Domina Młynarskiego którzy sobie śpiewali a koza też beczała którą popchnął Kazimierz z Kępą w skrzyńkę iedną zabili sprawili y skurę z wnętrznościami za drzwiami w ziemi zakopali pod progiem o którey to kozie sama gospodarz dała informacyą kozę y synowi swemu... które formalia wszystkie pod sumieniem uderzywszy się w piersi wyznała.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum B. V. Mariae Assumptionis proxima 1750\n"
            "Oddał Sławetny Antoni Petrykowski Burmistrz Kraśnicki Prezydencyą swoią Sławetnemu Franciszkowi Potokowiczowi na Niedziel Dwanaście die ut supra.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum B. V. Mariae Assumptionis proxima Ao 1750\n"
            "W sprawie y Akcyey wniesioney przez Uczciwą Kazimierzową Lachuniową Aktorkę Sprawy przeciw Uczciwey Janowey Jazdykowey y syna jey o szkodę uczynioną we zbożu y zadanie złodziejstwa y złamanie płotu: w tey sprawie daie się dylacya do przyszłej środy aby świadectwa obiedwie strony stawiły.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyey wniesioney przez Pracowitego Szymona Bycika ze Stróży przeciw Marcinowi Morelowi y Żonie jego ato ratione mięsa kawałka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "116",
        "pagina": "pag. 58v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Szymon Bycik (aktor); Marcin Morel (pozwany); Małżonka Marcina Morela (pozwana); "
            "Walenty Jorgiel (protestujący / aktor); Krzysztof (chłopiec zbiegły); "
            "Adamowa Tokarczykowa (pozwana); Maryanna; "
            "Kazimierzowa Lachowa [Kazimierzowa Lachuniowa] (aktorka); Janowa Jazdykowa (pozwana)"
        ),
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Cztery wpisy z sierpnia 1750 r.: 1) dokończenie dekretu w sprawie Szymona Bycika przeciw Marcinowi Morelowi o kawałek mięsa (przysięga o 7 gr, 3 grzywny za zadanie, 1 grzywna Sądowi i 3 dni więzienia); 2) protestacja Walentego Jorgiela przeciw zbiegłemu chłopcu Krzysztofowi od Adamowej Tokarczykowej i przeciw pomówieniom o jego „sprzedanie”; 3) dekret między Walentym Jorgielem a Adamową Tokarczykową (kara 30 plag dla chłopca za ucieczkę i oszczerstwa o flaszkę gorzałki); 4) początek dekretu w sprawie Kazimierzowej Lachowej przeciw Janowej Jazdykowej o zadanie złodziejstwa.",
        "kwoty_i_podatki": "7 gr (przysięga); 3 grzywny + 1 grzywna Sądowi (Morel); 30 plag (chłopiec Krzysztof)",
        "transkrypcja": (
            "58v\n"
            "[...] przedwanego w dzień Jarmarczny Panny Nayświętszey Matki w Przedmieściu... iż ten kawałek mięsa... zapłacił... Sąd sprawy wyrozumiawszy że się strony zarzekły więc nakazuje aby w przyszłą środę przysiągł jako oddał za niego groszy 7. Po wykonanym Juramencie ma być wolny... a za zadanie y o mitręgę ma dać grzywien trzy Sądowi także grzywnę iedną y więzienia dzień siedzieć.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Composito Feria 3tia post Festum B. V. Mariae Assumptionis Anno 1750\n"
            "Przed Urzędem y Aktami Radzieckiemi Przysięgłemi Kraśnickiemi Stanąwszy Personaliter Uczciwy Walenty Jorgiel Solennie się protestuie przeciw Uczciwemu Krzysztofowi oddanemu według chłopca Adamowey Tokarczykowej ktorego był wziął z sobą na posługę w drogę który chłopiec w drodze uciekł od pomienionego Walentego w tym że rzekł nie mając żadney pretensyi... zaczął publikować niesłusznemi słowami tegoż Walentego Jorgiela że chłopca zaprzedał... na co się z żalem wielkim iterum atque iterum protestuje.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Composito Feria 3tia ante Festum S. Augustini proxima Ao 1750\n"
            "W Sprawie y Akcyey między Walentym Jorgielem Aktorem sprawy a pozwaną Adamową Tokarczykową strony chłopca ktorego wziął aktor na furę w drogę który chłopiec uciekł od Aktora o ktorego jako syna swego Adamowa Tokarczykowa cytowała do Sądu Radzieckiego ktorego Aktora Sąd kazał wsadzić do więzienia z ktorego przez relacyą wyszedł y pojechał chłopca szukać ktorego stawił który chłopiec przy sądzie wymawiał w oczy Aktorowi żeś mię głodem morzył... Sąd sprawę wyrozumiawszy winnym tegoż chłopca czyni gdyż mu Aktor w oczy przy sądzie mówił żeś mi flaszę gorzałki ukradł y podiadał za co na ławę za to wziąć aby drugi raz tego nie czynił plag 30. Koszta zaś z obydwu stron umarzają się.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwą Kazimierzową Lachową Aktorką a pozwaną Uczciwą Janową Jazdykową o zadanie złodziejstwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "117",
        "pagina": "pag. 59",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Kazimierzowa Lachowa; Janowa Jazdykowa; "
            "Mikołaj Biegay (burmistrz, protestujący); Wojciech Koza (protestujący); Marcin Koza (protestujący); "
            "Wojciech Musioł [Wojciech Musioł?] (pozwany); "
            "Szymon Marszałkowski (wójt kraśnicki, protestujący); Kazimierz Barankiewicz (pozwany); "
            "Maciej Łaszkowicz (protestujący); Matyasz Fruga (pozwany)"
        ),
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Cztery wpisy z 1750 r.: 1) dokończenie dekretu w sprawie Kazimierzowej Lachowej przeciw Janowej Jazdykowej (zwrot 20 snopów lub 6 zł za wieprzka, grzywna i dzień więzienia, wadium 10 grzywien); 2) protestacja Mikołaja Biegaja, Wojciecha Kozy i Marcina Kozy przeciw Wojciechowi Musiołowi o nocne najście z kijem i pobicie Pasieczanów; 3) protestacja wójta Szymona Marszałkowskiego przeciw Kazimierzowi Barankiewiczowi o obelgi w gospodzie żydowskiej; 4) początek protestacji Macieja Łaszkowicza przeciw Matyaszowi Frugie o garnce masła.",
        "kwoty_i_podatki": "20 snopów lub 6 zł (za wieprzka); 1 grzywna; vadium 10 grzywien",
        "transkrypcja": (
            "59.\n"
            "[...] za szkodę dała dwu snopów 20 od ktorych Aktorce zaś ma dać za wieprzka otaksowanego porannego zło: 6 a wieprzka sobie wziąć. A teraz syn pozwanej znieważył młodego czyrmi nie uważając na starą białogłowę za który temat ona dać Sądowi grzywny iednę y siedzieć dzień siedzieć... Zakłada grzywien 10 per medium parti et Judicio y więzienia tydzień... i poty siedzieć poki nie uspokoi się.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi Radzieckiemi Ławniczemi Personaliter Stanąwszy Sław. Mikołay Biegay B. K. y uczciwy Wojciech Koza Marcin Koza Solennie się protestują przeciw Uczciwemu Wojciechowi Musiołowi iż podawszy się za protestanta do sądu sam nie stanął bo nas niesłusznie najachali y znieważa po nocach y chłopow na Pasiece najechawszy z kijami choć dzieci cepami nie bili ale bydlęta dobrze cepami bili y zabrali. A sam Wojciech Musioł z kijem wielkim drogi zastał na Pasieczanów by zabić dla chłopa chama co najedzają na Pasiekę... o co iterum atque iterum protestatur.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Composito Feria 5ta post Festum B. V. Mariae proxima 1750\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi Radzieckiemi Przysięgłemi Kraśnickiemi Stanąwszy Sław: Szymon Marszałkowski W. K. Solennie się protestował przeciw Uczciwemu Kazimierzowi Barankiewiczowi który zapomniawszy bojaźni Bożey y miłości bliźniego wlazłszy na Gospodę Żydowską publikował słowy nieuczciwemi Protestanta Ten Urząd... na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi Radzieckiemi Przysięgłemi Kraśnickiemi Personaliter Stanąwszy Sław. Maciey Łaszkowicz z żalem na przeciw Bacznego Osobę Matyasza Frugę publikował nieuczciwemi słowami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "118",
        "pagina": "pag. 59v",
        "data_rok": "1750",
        "osoby_i_podmioty": (
            "Maciej Łaszkowicz; Matyasz Fruga; "
            "Szymon Marszałkowski (prezydent kraśnicki); "
            "Szymon Frankiewicz (wójt kraśnicki); "
            "Ksiądz Józef Kietliński (prebendarz wilkołaski); "
            "Keliasz Iżycki [Eliasz Stryski?] (starozakonny)"
        ),
        "kategoria": "Protestacja / Elekcja prezydencji / Zeznanie urzędowe",
        "opis_sprawy": "Trzy wpisy z jesieni 1750 r.: 1) dokończenie protestacji Macieja Łaszkowicza przeciw Matyaszowi Frugie o nieoddanie masła i obelgi; 2) objęcie prezydencji przez Szymona Marszałkowskiego na cały kwartał od 1 X 1750 r. (po św. Michale); 3) zeznanie urzędowe wójta Szymona Frankiewicza i prezydenta Szymona Marszałkowskiego z października 1750 r. (po św. Łukaszu) w sprawie zajścia z ks. Józefem Kietlińskim prebendarzem wilkołaskim i Żydem Keliaszem w sieni wójta (z własnoręcznym znakiem krzyża Szymona Frankiewicza i podpisem Szymona Marszałkowskiego).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "59v\n"
            "[...] żądał żeby mu oddał w [...] z [...] y przyrzekł... a tobie zaś do nas y mowę... y po drugie czemu ty nie oddajesz co winien jesteś... o co protestant iterum atque iterum protestatur.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria 4ta post Festum Sancti Michaelis Archangeli proxima 1750\n"
            "W tymże Roku odebrał Prezydencyą Sławetny Szymon Marszałkowski na kwartał cały to iest od 1ma 8bris Anno Domini 1750.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 4ta post Festum S. Lucae Evangelistae proxima Anno Dni 1750.\n"
            "Przed Urzędem y Aktami ninieyszemi Radzieckiemi przysięgłemi Kraśnickiemi Personaliter Stanąwszy Baczny Sławetny Szymon Frankiewicz Woyt Kraśnicki Szymon Marszałkowski Prezydent Kraśnicki będący zdrowi na ciele y umyśle prawdziwie rzetelnie oczywiście zeznali iż jako przyjechawszy do Kraśnika Jmć X. Jozef Kietliński Prebendarz Wilkołaski stanąwszy koniem w sieni Sławetnego Szymona Frankiewicza Woyta Kraśnickiego na popas o ktorym się dowiedziawszy Starozakonny Keliasz Iżycki przyszedł żaląc się przed Jmć X. Kietlińskim temi słowy: Mci Dobrodzieju co ja winien że mię ten Pan w poseł składał y do Prawa Duchownego pociąga kiedy ja sumptanu nie naruszał. Na co wspomniany Jmć X. Kietliński powiedział iż ja ciebie z żadnego obwinienia nie pociągam do Prawa tylko jako ty gospodarz wiesz y widzisz kto mnie u ciebie w stancyi zafundował temi słowami karmił y Stan Duchowny hańbił które słowa jako przy nas wspomniony Jmć X. Prebendarz Wilkołaski mówił tak przed Ninieyszemi Sub Fide bona zeznaiemy Aktami y na to się dla lepszej wiary y wagi własnemi podpisujemy rękami. Datt. ut Supra.\n"
            "Szymon Frankiewicz Woyt Kraśnicki nieumiejący pisma kładzie znak krzyża świętego (+)\n"
            "Szymon Marszałkowski Prezydent Kraśnicki"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "119",
        "pagina": "pag. 60",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Mikołaj Biegay (burmistrz obejmujący); Grzegorz Pilaszkiewicz (burmistrz ustępujący); "
            "Mosiek Abramowicz [Starozakonny Mosiek Abramowicz] (arendarz kraśnicki, protestujący); "
            "Córka Mośka Abramowicza; Małżonka Mośka Abramowicza; "
            "Marcin Szantyka (młodzian ze wsi Stróży, pozwany)"
        ),
        "kategoria": "Elekcja prezydencji / Protestacja / Taksa zboża",
        "opis_sprawy": "Trzy wpisy z 1746 r.: 1) odebranie prezydencji przez Mikołaja Biegaja od Grzegorza Pilaszkiewicza na 3 miesiące (luty–kwiecień); 2) protestacja arendarza kraśnickiego Mośka Abramowicza (poniedziałek po niedzieli Sześćdziesiątnicy 1746 r.) przeciw Marcinowi Szantyce ze wsi Stróży o awanturę weselną, niezapłacenie za kilka kwaterek gorzałki, pobicie córki oraz pobicie i rzucenie o ziemię ciężarnej żony protestanta, co spowodowało poronienie; 3) początek targu śródpostnego zboża z 1746 r. (pszenica ozima po 18 zł).",
        "kwoty_i_podatki": "kilka kwaterek gorzałki; pszenica ozima po 18 zł",
        "transkrypcja": (
            "60.\n"
            "Sławetny Mikołay Biegay Odebrał Prezydencyą od Sławetnego Grzegorza Pilaszkiewicza na Trzy Miesiące pro Februario Martio et Aprili.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Sexagesimam Proxima Anno Domini 1746\n"
            "Przed tymże Urzędem Osobiście stanąwszy Starozakonny Mosiek Abramowicz Arendarz Kraśnicki Solennie z Wielkim Żalem protestował się przeciw pracowitemu Marcinowi Szantyce Młodzianowi ze wsi Stróży który nie miawszy żadney pretensyi do Protestanta przyszedłszy dobrze ze szynku nie prowadząc Protestant. Wszedłszy pomieniony Marcin Szantyka do Izby prosił Małżonki Protestanta aby Wesele Strużskie mogło w Domu Waszym zabawić się gdyż z Arendarzem Strużskim musieli do kogo innego wstąpić y zabawić się a kiedy u Was będziemy się cieszyć to musi pozwolić mówiąc te słowa do Małżonki Protestanta choć nie macie trunku to weźcie gdzie indziey. W tym Protestantowa Małżonka posłała po trunek a nim Wesele przyszło kazał dać tenże Marcin Szantyka kilka kwaterek gorzałki y wypiwszy chciał pójść nie zapłaciwszy. Małżonka tedy Protestantowa upominała się jemu za trunek onże płacić nie chciał y porwał się do bicia y uderzył Córkę Protestanta jako Matka zdjęła się za Córką Córce dawszy pokoy z Matką począł się szarpać w którym szarpaniu się z nią dwa razy nią uderzył o ziemię z którego szarpania y uderzenia o ziemię Protestantowa Małżonka będąc w ciąży szóstego dnia poroniła jako Białogłowa katoliczka przed Sądem naszym zeznała że to jest prawdziwa o ktorym przypadku y inne Białogłowy wiedzą o co iterum atque iterum Protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Laetare Proxima Anno Domini 1746\n"
            "Targ Śródpostny Każdego Zboża Miary Lubelskiey Korzec w jakiey Cenie było:\n"
            "Pszenica Ozima piękna po Złotych Ośmnaście"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "120",
        "pagina": "pag. 60v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (burmistrz obejmujący); "
            "Mikołaj Biegay (burmistrz ustępujący)"
        ),
        "kategoria": "Taksa zboża / Elekcja prezydencji",
        "opis_sprawy": "Trzy wpisy z 1746 r.: 1) dokończenie targu śródpostnego zboża (jara pszenica 16 zł, żyto 12 zł, jęczmień 11 zł, tatarka 10 zł, owies 7 zł, groch 17 zł); 2) przekazanie prezydencji przez Mikołaja Biegaja Franciszkowi Potokowiczowi 2 maja 1746 r. na 3 miesiące; 3) targ z 19 czerwca 1746 r. (niedziela przed św. Janem Chrzcicielem): pszenica ozima 16 zł, żyto 14 zł, jęczmień i tatarka 11 zł, owies 5 zł.",
        "kwoty_i_podatki": "Targ śródpostny 1746: pszenica jara 16 zł, żyto 12 zł, jęczmień 11 zł, tatarka 10 zł, owies 7 zł, groch 17 zł; Targ 19 VI 1746: pszenica ozima 16 zł, żyto 14 zł, jęczmień/tatarka 11 zł, owies 5 zł",
        "transkrypcja": (
            "60v\n"
            "Jara Pszenica po Złotych Szesnaście\n"
            "Żyto Ozime y Jare w Jedney Cenie po Złotych Dwanaście\n"
            "Jęczmień po Złotych Jedenaście\n"
            "Tatarka po Złotych Dziesięć\n"
            "Owies po Złotych Siedm\n"
            "Groch po Złotych Siedmnaście\n"
            "Die 2da Maij Anno Domini 1746 Odebrał Prezydencyą Sławetny Franciszek Potokowicz od Sławetnego Mikołaia Biegaia na trzy miesiące May Czerwiec y Lipiec.\n"
            "Targ w Niedzielę przed Świętym Janem Chrzcicielem Dnia Dziewiętnastego Czerwca w Roku 1746 w jakiey Cenie Zboża były Korzec Miarą Lubelską\n"
            "Pszenica Ozimia po Złotych Szesnaście\n"
            "Żyto Ozime po Złotych Czternaście\n"
            "Jęczmień y Tatarka po Złotych Jedenaście\n"
            "Owies po Złotych Pięć\n"
            "Grochu na Targu nie było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "121",
        "pagina": "pag. 61",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Szymon Marszałek (wójt kraśnicki); "
            "Szymon Frankiewicz (konsul, cechmistrz krawiecki); "
            "Grzegorz Pilaszkiewicz (konsul); "
            "Antoni Petrykowski (konsul, cechmistrz kowalski); "
            "Wojciech Potokowicz [Adalbertus Potokowicz] (konsul); "
            "Jan Morel [Joannes Morel] (ławnik); "
            "Maciej Łaszkowicz [Mathias Łaszkowicz] (ławnik, cechmistrz tkacki); "
            "Stanisław Zdybiowicz (cechmistrz kuśnierski); "
            "Michał Grymuza (cechmistrz szewski)"
        ),
        "kategoria": "Elekcja władz miejskich",
        "opis_sprawy": "Uroczysta elekcja władz miejskich Kraśnika przed św. Małgorzatą 1746 r. (Electio Solennis et Laudabilis): wójt Szymon Marszałek, konsulowie Szymon Frankiewicz, Grzegorz Pilaszkiewicz, Antoni Petrykowski, Wojciech Potokowicz, ławnicy Jan Morel i Maciej Łaszkowicz oraz cechmistrzowie: kuśnierski Stanisław Zdybiowicz, szewski Michał Grymuza, krawiecki Szymon Frankiewicz, kowalski Antoni Petrykowski i tkacki Maciej Łaszkowicz.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "61.\n"
            "Electio Solennis et Laudabilis\n"
            "Coram Actis et Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Margaritae Virginis et Martiris 1746 Anno\n"
            "Praesentibus Famatis Simone Marszałek Advocato Crasnicensi, Simone Frankiewicz, Gregorio Pilaszkiewicz, Antonio Petrykowski, Adalberto Potokowicz Consulibus Crasnicensibus, Joanne Morel, Mathiae Łaszkowicz Scabinis.\n"
            "Archi Magistri seu Cech Magistri:\n"
            "Pellionum: Famatus Stanislaus Zdybiowicz.\n"
            "Sutorum: Famatus Michael Grymuza.\n"
            "Sartorum: Famatus Simon Frankiewicz Consul.\n"
            "Fabrorum: Famatus Antoni Petrykowski Consul.\n"
            "Textorum: Famatus Mathias Łaszkowicz Scabinus."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "122",
        "pagina": "pag. 61v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Maciej Fruga (manifestant / pozwany); "
            "Wojciech Buś [Wojciech Bus] (pozwany / aktor); "
            "Jakub Troyczak (pierwszy mąż żony W. Busia); "
            "Antoni Tokarczyk; "
            "Jakub Gorajski [Niewierny Jakub Gorajski] (rzeźnik); "
            "Jan Chamowicz [Jan Chamowicz?]"
        ),
        "kategoria": "Manifest / Dylacja / Zapis długu",
        "opis_sprawy": "Trzy wpisy z września i października 1746 r.: 1) manifestacja Macieja Frugi przeciw Wojciechowi Busiowi o 20 zł zapisanych testamentem jego żony (wdowy po Jakubie Troyczaku); 2) dylacja w sporze Wojciecha Busia przeciw Maciejowi Frugie o różne pretensje (spodnie, żniwa, trunek weselny); 3) początek oświadczenia rzeźnika Jakuba Gorajskiego o długu 75 zł u Jana Chamowicza zbiegłego do Turowca.",
        "kwoty_i_podatki": "20 zł (zapis testamentowy); 75 zł (dług J. Chamowicza)",
        "transkrypcja": (
            "61v\n"
            "Actum Crasnicij Coram Officio Consulari Crasnicensi Die Sabbathi post Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1746\n"
            "Przed tymże Urzędem Osobiście stanąwszy Uczciwy Maciey Fruga Solennie Manifestował się przeciw Uczciwemu Wojciechowi Busiowi który nie oddawszy sąsiadem Manifestantowi ani się z nim rozsądziwszy ieżeli mu winien to iest albo krocz sum swojch Ofety nierozmowiwszy się z Manifestantem ktora to Manifestant mający pieniądze Złotych Dwadzieścia Testamentem zapisanych Żonie tego teraznieyszey a pierwszego Małżonka nieboszczyka Jakuba Troyczaka Małżonki ktorey jako z [...] wiary Testamentem zapisał na kościele rzeppińskiey którą teraz Sławetny Antoni Tokarczyk otrzymał u ktorego tenże pomieniony Wojciech Bus te Złotych dwadzieścia zaciągnął o co iterum atque Manifestant manifestuie się.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Sancti Mathaei Apostoli et Evangelistae Proxima Anno Dni 1746\n"
            "W Sprawie y Akcyey między Uczciwym Wojciechem Busiem Aktorem strony a Pozwanym Uczciwym Maciejem Frugą ato ratione rożnych pretensyi do siebie mających które punktami strony podały przed Sąd przeciw sobie A ponieważ maią strony w nie których punktach sprzeczkę o spodnie o żniwach y o trunek co na wesele dał pozwany Aktorowi w to maią mieć świadectwo tak Aktor jako y Pozwany. Więc Sąd daie dylacyą do Piątku przyszłego aby strony świadków stawiły y pod dylacyą na termin aby Pozwana strona bez pozwu stawała.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Secunda post Festum Sancti Dionisii Martiris Proxima Anno Dni 1746\n"
            "Przed tymże Urzędem Osobiście stanąwszy Niewierny Jakub Gorajski Rzeźnik który mając dług u Jana Chamowicza który się wyniósł z Kraśnika do Turowca a że nie mając czym płacić tenże dług przekazował na swoiey kwaterze pola to iest Złotych Siedmdziesiąt pięć jako się z świadectwa pokazało a zaś ta kwatera pola nie wystarczy na ten dług gdyż te..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "123",
        "pagina": "pag. 62",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Pawłowa Wiatrkowa (wdowa); Bartłomiejowa Decykowa (wdowa); Jakub Gorajski (rzeźnik); "
            "Grzegorz Pilaszkiewicz (burmistrz obejmujący); Szymon Frankiewicz (burmistrz ustępujący); "
            "Maciej Taraszkiewicz (pogorzelec); Jan Szubartowski (pozwany); "
            "Maciej Fruga (manifestant); Jan Morel; Maciej Łaszkowicz; Andrzej Sadowski (pisarz)"
        ),
        "kategoria": "Kwitacja (podpis hebrajski) / Elekcja prezydencji / Libertacja / Manifest",
        "opis_sprawy": "Pięć wpisów z jesieni 1746 r.: 1) kwitacja Jakuba Gorajskiego (z podpisem hebrajskim) dla wdów Pawłowej Wiatrkowej i Bartłomiejowej Decykowej po wpłacie po 12 zł na poczet długu Jana Chamowicza; 2) odebranie prezydencji przez Grzegorza Pilaszkiewicza od Szymona Frankiewicza na 12 niedziel; 3) libertacja budowlana dla pogorzelca Macieja Taraszkiewicza na 6 niedziel/lat; 4) adnotacja o niestawieniu manifestacji przez Jana Szubartowskiego; 5) manifestacja Macieja Frugi przeciw Janowi Szubartowskiemu o zniesławienie w obecności Jana Morela, Macieja Łaszkowicza i pisarza Andrzeja Sadowskiego.",
        "kwoty_i_podatki": "po 12 zł (spłata długu przez wdowy Wiatrkową i Decykową)",
        "transkrypcja": (
            "62.\n"
            "[...] grunta tanie. Więc Sąd Dekretem nakazał aby na ten dług dały Uczciwe Pawłowa Wiatrkowa y Bartłomiejowa Decykowa Wdowy po Złotych Dwanaście temuż pomienionemu Jakubowi Gorajskiemu które do swych rąk odebrał y te pomienione Wdowy kwituie wiecznemi czasy y ich Sukcessorow jako się nie ma upominać ani u nich ani u ich Sukcessorow o tenże dług Chamowickowski na co swą ręką po Hebraysku podpisuje się. Ostatka długu wolno mu będzie na Jego Osobie poszukiwać.\n"
            "[Podpis hebrajski]\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Lucae Evangelistae Proxima Anno Domini 1746\n"
            "Tegoż Dnia jako Wyżey odebrał prezydencyą Sławetny Grzegorz Pilaszkiewicz od Sławetnego Szymona Frankiewicza na Niedziel dwanaście.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Osobiście stanąwszy Uczciwy Maciey Taraszkiewicz będąc podupadłym przez ogień któren zaczął się budować żądał od pomienionego Urzędu o libertacyą któremu Urząd daie wolność od podatku skarbowego do Roku sześciu Niedziel z tego zaś broń Boże podatku który by był uchwalony od Rzeczypospolitey albo na pospolite... na ten podatek powinien będzie dawać według Uchwały R. P.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Die Sabbathi post Festum Sancti Martini Proxima Ao 1746\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Szubartowski miał się Manifestować ale nie Manifestował.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Fruga solennie z wielkim żalem Manifestował się przeciw Sławetnemu Janowi Szubartowskiemu który Manifestantowi te słowa powiedział żeś ty się posmarował ołowiem ze razy które były widziane od Sławetnego Jana Morela Macieja Łaszkowicza y Andrzeja Sadowskiego Pisarza które słowa oświadczyłem tymże Ławnikom którzy byli u mnie na Wizyi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "124",
        "pagina": "pag. 62v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Maciej Fruga (aktor / protestujący); "
            "Jan Szubartowski (pozwany); "
            "Szymon Marszałkowski (wójt kraśnicki, pozwany)"
        ),
        "kategoria": "Dekret apelacyjny / Protestacja",
        "opis_sprawy": "Dwa wpisy z końca 1746 r.: 1) wyrok Sądów Burmistrzowskich w apelacji z Sądu Wójtowskiego w sprawie Macieja Frugi przeciw Janowi Szubartowskiemu o obelgi i pobicie (aktor ma dać 2 grzywny do Bractwa Różańca Świętego i 2 Sądowi oraz 2 dni więzienia; pozwany aktorowi 7 grzywien, do Bractwa 2, Sądowi 2 i 3 dni więzienia, jako że obaj byli podskarbimi Bractwa Różańca Św.); 2) protestacja przedmieszczanina Macieja Frugi (piątek po św. Łucji 1746 r.) przeciw wójtowi Szymonowi Marszałkowskiemu o napaść w gospodzie.",
        "kwoty_i_podatki": "Aktor: 2 grzywny Bractwu, 2 Sądowi; Pozwany: 7 grzywien aktorowi, 2 Bractwu, 2 Sądowi",
        "transkrypcja": (
            "62v\n"
            "Sub Eodem Actu\n"
            "W sprawie z Woytowskiego y Burmistrzowskiego Sądu Sub Actu Feria Quinta ante Festum Sancti Martini Episcopi Proxima Anno Domini 1746 do Sądów Burmistrzowskich z Appellacyi wniesioney przez Uczciwego Macieja Frugę Aktora Sprawy przeciw Sławetnemu Janowi Szubartowskiemu ratione zadania słow nieuczciwych y pobicia zatem przez Aktora jako się w Inkwizycyach poprzysiężonych w Sądach Woytowskich przesłuchanych y zapisanych które to wszystkie traktując w Sądzie naszym będąc powtórnie przesłuchane. Sądem ninieyszym takowe kary tak na Aktora jako y na Pozwanego naznaczamy ażeby dał Aktor za jego publikę Bractwu Różańca Świętego grzywien dwie Sądowi grzywien dwie więzienia dwa dni. Pozwany Aktorowi ma dać za pobicie y cierpliwość grzywien siedm do Bractwa Różańca Świętego dwie, Sądowi grzywien dwie więzienia trzy dni które to grzywny do Bractwa nieodpuszczenie powinni dać z tey racyi że są Podskarbimi Bractwa Różańca Świętego a takie niesnaski między sobą uczynili. Po przeczytanym Dekrecie maią więzienie zasiąść a po wyjściu z więzienia maią się przy godnych sąsiadach obopolnie przeprosić.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta post Festum Sanctae Luciae Virginis Proxima Anno Domini 1746\n"
            "Przed tymże Urzędem y Aktami Radzieckiemi przysięgłemi Kraśnickiemi personaliter stanąwszy Uczciwy Maciey Fruga Przedmieszczanin Kraśnicki Solennie z wielkim żalem protestował się przeciw Sławetnemu Szymonowi Marszałkowskiemu Woytowi Kraśnickiemu iż przyszedłszy Protestant na gospodę na której był pomieniony Szymon Marszałkowski bez dania okazyi Protestanta chciał bić y nazywał Winiarzu niepowinienem... mię znieważyć y kontusz z ramienia zrzucił co chciał policzek dać Protestantowi co widząc Protestant że go chciał bić prosił się mu mówiąc Panie Woycie daj mi Waszeć pokoy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "125",
        "pagina": "pag. 63",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Fruga (poszkodowany); "
            "Mikołaj Biegay (szafarz, wizytator); Jan Boguta (wizytator); "
            "Tomaszkówna [Tomaszkówna?]; Wojciech Żakowski [Wojciech Łakowski?]; Marcin Cwieka"
        ),
        "kategoria": "Wizja szkody / Taksa zboża",
        "opis_sprawy": "Dwa wpisy z maja 1738 r. (przed i po Zesłaniu Ducha Świętego): 1) urzędowa wizja szkody w życie Macieja Frugi dokonana przez szafarza Mikołaja Biegaja i Jana Bogutę (20 snopów szkody wyrządzonej przez bydło Wojciecha Żakowskiego i Marcina Cwieki, z czego 5 snopów ustępuje Tomaszkówna, a 15 ma oddać Żakowski z Cwieką); 2) Targ Świąteczny zboża z 1738 r. (korzec miarą lubelską: pszenica ozima 10 zł, jara 8 zł, żyto 8 zł, jęczmień i tatarka 6 zł, owies 4 zł).",
        "kwoty_i_podatki": "20 snopów szkody w życie (15 snopów do oddania); Targ 1738: pszenica ozima 10 zł, jara 8 zł, żyto 8 zł, jęczmień/tatarka 6 zł, owies 4 zł",
        "transkrypcja": (
            "63.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria Sexta ante Pentecostes pxa 1738 Anni\n"
            "Wizya szkody w Życie Uczciwego Macieja Frugi na którey Wizyi byli dwóch Mężow Sławetny Mikołay Biegay Szafarz y Uczciwy Jan Boguta którzy uznali tey szkody snopow 20 z tych snopow 20 ustępuie pomieniony Maciey Fruga Tomaszkównie snopow 5 za które snopy obiecała pod czas żniw odrobić te zaś snopow 15 ma oddać Uczciwy Woyciech Żakowski z Marcinem Cwieką jako ich własne bydło zjadło tey szkody narobiło y zajęte iest z tey szkody na co ma świadec[two] pomieniony Fruga jako to bydło jadło w życie od sroka południa aż do wieczora co się najadłszy leżało y przeleżało wży się z nowu jadło.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Pentecostes pxa 1738 Anno\n"
            "Targ Świąteczny Każdego in Genere Zboża Korzec Miary Lubelskiey:\n"
            "Pszenica Ozimia piękna po Złotych 10\n"
            "Jara Pszenica po Złotych 8\n"
            "Żyto Ozimie po Złotych 8\n"
            "Jęczmień y Tatarka po Zło: 6\n"
            "Owies po Złotych 4\n"
            "Grochu nie było na Targu"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part4 + records_part5
with open("/home/ubuntu/workspace/Gen/main_data_j30_part5.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#125) do main_data_j30_part5.json")
