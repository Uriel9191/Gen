#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 31 (skany 1-25 z 497, metryki + okładka + pag. 1-10v, lata 1738, wzm. 1720-1736, 1959).
Tworzy main_data_j31_part1.json (25 rekordów).
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

records_part1 = [
    {
        "nr_skanu": "1",
        "pagina": "Okładka / Metryka początkowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów (metryka początkowa mikrofilmu AP Lublin)",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Początkowa metryka mikrofilmowa Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 15, nr mikrofilmu 110364, Lab. Mikrofilm. Arch. Dokum. Mechaniczne — Początek, dn. 21 X 1959 r.).",
        "kwoty_i_podatki": "Nr tomu 15, mikrofilm 110364 (21 X 1959)",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 15\n"
            "NR MIKROFILMU 110364\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Początek\n"
            "DN. 21 M-C 10 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryczka archiwalna",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów (metryczka przygotowania akt do mikrofilmowania)",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Formularz Wojewódzkiego Archiwum Państwowego w Lublinie (Wzór 1 — Metryczka akt): Księga m. Kraśnika Dekreta Manifesta, Wizje, sygnatura archiwalna 15, data przygotowania 2 IV 1959 r., ilość zdjęć 485, nr książki kontrolnej 110.364.",
        "kwoty_i_podatki": "Sygn. 15, 485 zdjęć, nr kontrolny 110.364",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w LUBLINIE ul. Narutowicza 10, tel. 37-19 | Wzór 1 | METRYCZKA AKT\n"
            "1. Nazwa Archiwum\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Dekreta Manifesta, Wizje\n"
            "3. Sygnatura archiwalna: 15\n"
            "4. Data przygotowania akt do mikrofilmowania: 2.IV.1959 r.\n"
            "5. Ilość zdjęć: 485\n"
            "6. Nr książki kontrolnej: 110.364"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów (karta informacyjna mikrofilmu)",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta informacyjna dla jednostki Kraśnik 15: łączna ilość zdjęć 485, wykaz stron pustych niefilmowanych: 243v; wymiary dokumentu 32,5 x 19,5 cm.",
        "kwoty_i_podatki": "Wymiary 32,5 x 19,5 cm; niefilmowana strona 243v",
        "transkrypcja": (
            "Kraśnik 15\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 485\n"
            "Wykaz stron pustych niefilmowanych: 243v,\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm. wysokość x szerokość: 32,5 x 19,5"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Okładka przednia",
        "data_rok": "1738–1745",
        "osoby_i_podmioty": "Brak podmiotów (okładka księgi z naklejką tytułową)",
        "kategoria": "Oprawa / Kodykologia",
        "opis_sprawy": "Okładka przednia księgi nr 15 z oryginalną etykietą kancelaryjną: 'Miasto Krasnik. Dekreta Manifesta Wizye Intromissye Rezygnacye do Bractwa Rożańca Swiętego od Roku 1738 do 1745. Nro 15.'",
        "kwoty_i_podatki": "Księga Nro 15 (1738–1745)",
        "transkrypcja": (
            "Miasto Krasnik\n"
            "Dekreta Manifesta Wizye Intromissye Rezygnacye do Bractwa Rożańca Swiętego od Roku 1738 do 1745.\n"
            "Nro 15.\n"
            "[U góry dopisek:] No onucy [?] 460"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "pag. 1",
        "data_rok": "1738 (wzm. XIX w.)",
        "osoby_i_podmioty": (
            "J. Dolinowski (sędzia pokoju powiatu kraśnickiego XIX w.); "
            "Wojciech Matyasik (pracowity ze Skorczyc, aktor); Tomasz Rępka [Tomasz Kępka?] (młodzian, pozwany)"
        ),
        "kategoria": "Dekret / Kradzież na jarmarku",
        "opis_sprawy": "Karta tytułowa księgi dekretów urzędu wójtowskiego i ławniczego z 8 stycznia 1738 r. (z XIX-wieczną adnotacją J. Dolinowskiego SPP) oraz pierwszy wyrok: sprawa pracowitego Wojciecha Matyasika ze wsi Skorczyc przeciw młodzianowi Tomaszowi Rępce o wzięcie worka z sań podczas jarmarku w dzień Trzech Króli (w worku kobiałka z płótnem za 9 zł, rękawice za 1 zł 15 gr, gorzałka za 25 gr, płótno drelichowe i dwa worki próżne — nakaz przysięgi w piątek oraz więzienia i 2 grzywien Sądowi).",
        "kwoty_i_podatki": "Płótno 9 zł, rękawice 1 zł 15 gr, gorzałka 25 gr; 2 grzywny Sądowi",
        "transkrypcja": (
            "Pag. 1.\n"
            "Laudetur Jesus Christus Amen\n"
            "Księga Dekretow Urzędu Woytowskiego y Ławniczych Przysiężnych Krasnickich poczynaiących się Die 8va Januarij Anno Domini 1738\n"
            "[Dopisek XIX w.:] Konspekta Ewan. Sądu Kraśn. J. Dolinski SPP\n"
            "W sprawie y Akcyi między pracowitym Woyciechem Matyasikiem ze wsi Skorczyc Aktorem Sprawy a Pozwanym Tomaszem Rępką Młodzianem ato ratione wzięcia worka z rożnemi rzeczami które rzeczy w tymże worku wziął Pozwany z sani Aktorowych w dzień SSS Trzech Krolow podczas Jarmarku przy którym worku na tychże saniach była kobiałka duża z płótnem za które Złotych Dziewięć, rękawice za Złoty 1 y gr 15, gorzałki za groszy 25 y rzeczy do zjedzenia do którey kobiałki pozwany nie przyznaie się że jako jey nie widział ani brał tylko się przyznał do worka y to mówiąc żem go nie brał na saniach alem na ziemi podniosł w którym worku było płótna drelichowego łokci kilka barotka próżna y workow 2 prożnych które to rzeczy co były w tymże worku oddał Aktorowi. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwany jurament wykonał w Piątek blisko przyszły in hanc juramenti rotam jako tey kobiałki nie brał ani jey widział ani wie o takowym ktoby ją wziął za to zaś że się ważył brać worek a choć by y znalazł a nie oświadczył y nie pokazał komu co w nim było za to ma w więzieniu siedzieć od dziś dnia aż do Piątku y koszta prawne Aktorowi pozwany wrócić ma Sądowi grzywien dwie z więzienia zaś nie wynidzie póko tak koszta tak y grzywny oddane będą."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "pag. 1 (dublet mikrofilmu)",
        "data_rok": "1738 (wzm. XIX w.)",
        "osoby_i_podmioty": (
            "J. Dolinowski (sędzia pokoju powiatu kraśnickiego XIX w.); "
            "Wojciech Matyasik (pracowity ze Skorczyc, aktor); Tomasz Rępka [Tomasz Kępka?] (młodzian, pozwany)"
        ),
        "kategoria": "Dublet mikrofilmu / Dekret",
        "opis_sprawy": "Powtórna klatka (dublet mikrofilmu) karty pag. 1: karta tytułowa księgi dekretów z 8 stycznia 1738 r. oraz dekret w sprawie Wojciecha Matyasika ze Skorczyc przeciw Tomaszowi Rępce.",
        "kwoty_i_podatki": "Płótno 9 zł, rękawice 1 zł 15 gr, gorzałka 25 gr; 2 grzywny Sądowi",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 1 — pełna treść jak na skanie #5:]\n"
            "Pag. 1.\n"
            "Laudetur Jesus Christus Amen\n"
            "Księga Dekretow Urzędu Woytowskiego y Ławniczych Przysiężnych Krasnickich poczynaiących się Die 8va Januarij Anno Domini 1738\n"
            "W sprawie y Akcyi między pracowitym Woyciechem Matyasikiem ze wsi Skorczyc Aktorem Sprawy a Pozwanym Tomaszem Rępką Młodzianem ato ratione wzięcia worka z rożnemi rzeczami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "pag. 1v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szymon Marszałek (burmistrz kraśnicki, protestant / instygator / aktor); "
            "Wojciech Wilczyński (pozwany z żoną); Wojciechowa Wilczyńska (pozwana); "
            "Augustynowa Piasecka (świadek)"
        ),
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_sprawy": "Trzy wpisy ze stycznia 1738 r. w sprawie zniesławienia burmistrza Szymona Marszałka i jego żony przez Wojciecha Wilczyńskiego i jego żonę: 1) protestacja burmistrza przeciw Wilczyńskim o pomówienie na rynku o kradzież kury; 2) inkwizycja — świadek Augustynowa Piasecka zeznaje o rozmowie z Wojciechową Wilczyńską i mokrych piórach wyjętych z kieszeni; 3) początek dekretu sądowego (dokończenie na pag. 2).",
        "kwoty_i_podatki": "Sprawa o zniesławienie (pomówienie o kradzież kury)",
        "transkrypcja": (
            "1v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Agnetis Virginis pxa 1738\n"
            "Przed tymże Urzędem personaliter stanąwszy Zacnie Sławetny Szymon Marszałek Burmistrz Kraśnicki Solennie się z wielkim żalem protestował przeciw Uczciwemu Woyciechowi Wilczyńskiemu y Małżonce jego iż oni zapomniawszy bojaźni Bożey y miłości bliźniego Protestantowi zadali y Małżonce jego że kurę zjedli kradzionym sposobem tychże pomienionych Wilczyńskich nawet y na Rynku publikowała Małżonka Wilczyńskiego Protestantow na co mają Protestanci świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali Feria 4ta ante Festum Conversionis Sancti Pauli Apostoli pxa 1738 Anno\n"
            "Na Instancyą Sławetnego Szymona Marszałka wysłuchana iest Inkwizycyia cujus inquisitionis sequitur tenor talis:\n"
            "1mus Testis Uczciwa Augustynowa Piasecka sub conscientia zeznała że przyszła w dom moy Uczciwa Woyciechowa Wilczyńska y wyjęła z kieszeni piór mokrych y pokalanych y powiedziała że to już nie pierwszą kurę mnie Marszałkowie zjedli na com jey nic nie odpowiedziała. Powtórnie znowu z domu swego przybiegła do mnie mówiąc na co ty mnie mego czeladnika przechowuiesz na com jey tak odpowiedziała żem ja nie wiedziała o twey dziewczynie żeby na gorze mojej spała albo się y skryła którey się wymówić nie mogłam abym o dziewczynie wiedziała albo moy mąż. Co ona w mym domu wołała na mnie że ponieważ ty przechowujesz moję dziewczynę toś cie wy kury moje pojedli.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras: Feria 4ta ante Festum Purificationis Gloriosissimae Mariae Virginis Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Zacnie Sławetnym Szymonem Marszałkiem Burmistrzem Aktorem Sprawy a Pozwanym Uczciwym Woyciechem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "pag. 2",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szymon Marszałek (burmistrz, aktor); Wojciech Wilczyński (pozwany z żoną); "
            "Miernik (Żyd podmiejski, aktor); Błażej Sędorowicz [Błażej Sęderowicz?] (pozwany z żoną); "
            "Mikołaj Biegay (właściciel stodoły); Sebastyan Kozaczek (poszkodowany)"
        ),
        "kategoria": "Dekrety / Wizja kradzieży",
        "opis_sprawy": "Trzy wpisy z lutego 1738 r.: 1) dokończenie dekretu Szymona Marszałka vs Wojciech Wilczyński i żona (nakaz 1 grzywny aktorowi, 1 grzywny Sądowi, dnia więzienia i przeprosin w domu aktorowym); 2) sprawa Niewiernego Miernika podmiejskiego przeciw Błażejowi Sędorowiczowi i żonie jego o 6 zł za parobczaka w młynie (nakaz 3 zł po jarmarku urzędowskim na Wstępny Tydzień); 3) wizja 12 snopów żyta znalezionych w stodole Mikołaja Biegaja, wyniesionych nocą ze stodoły Sebastyana Kozaczka.",
        "kwoty_i_podatki": "1 grzywna aktorowi, 1 grzywna Sądowi; 6 zł długu (nakaz 3 zł); 12 snopów żyta",
        "transkrypcja": (
            "2.\n"
            "...ciechem Wilczyńskim y Małżonką jego ato ratione zadania Aktorowi że kurę z swoją Małżonką kradzionym sposobem zjedli które słowa mówiła Małżonka pozwanego jako się z Inkwizycyi pokazało. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwany za swą Małżonkę która publikowała y zadała a nie dokazała za którą penę ma dać Aktorowi za koszta grzywnę jednę, Sądowi grzywnę jednę y więzienia dzień aby siedział z którego nie wynidzie póko grzywny nie będą oddane tak stronie jako y Sądowi po wyjściu zaś z więzienia aby pozwani ludźmi godnemi Urzędowemi Aktorowi w domu ich deprekacyą uczynili.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Miernikiem podmiejskim Aktorem a Pozwanym Uczciwym Błażejem Sędorowiczem y Małżonką jego ato ratione Złotych Sześciu które wziął kradzionym sposobem parobczak pozwanych we młynie z którym parobczakiem przyszedł była pozwana który parobczak uszedł. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwani Aktorowi dali Złotych Trzy po Jarmarku Urzędowskim na Wstępny Tydzień na drugich zaś Trzech Złotych ma Aktor szkodować że nie powinien pieniędzy lada jako odchodzić gdyż z tym położeniem naylepszego zepsuie.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras: Feria Secunda ante Festum Sancti Valentini pxa 1738 Anno\n"
            "Visio Żyta znalezionego w Stodole Sławetnego Mikołaia Biegaia które Kradzionym sposobem w Snopach wyniesiono nocnym sposobem z Stodoły Uczciwego Sebastyana Kozaczka którego Żyta Snopow znaleźli No 12."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "pag. 2v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Markus Josekowicz (Żyd, aktor); Kacper Żyworowski [Kacper Zyworowski] (magister kunsztu ciesielskiego, pozwany); "
            "Gierszon Lautowicz [Gierszon Cautowicz?] (Żyd, aktor); Ickowa Ofcykowiczowa (Żydówka, aktorka); Maciej Fruga (pozwany)"
        ),
        "kategoria": "Dekret ciesielski / Sprawa o dług",
        "opis_sprawy": "Dwa wpisy z marca 1738 r.: 1) sprawa Markusa Josekowicza przeciw cieśli Kacprowi Żyworowskiemu o niedobudowanie ścianek, podłogi i przyciesi w izbie i komorze oraz o ganek za 10 zł i taczki/piwo (sąd nakazuje dokończenie robót przed św. Janem lub wybudowanie ganku za 8 zł); 2) początek sprawy Gierszona Lautowicza i Ickowej Ofcykowiczowej przeciw Maciejowi Frudze o dług za zboże (ciąg dalszy na pag. 3).",
        "kwoty_i_podatki": "Rozliczenia ciesielskie: 5 zł za odrzwia, 2 zł za komin, 10 zł za ganek (8 zł / 4 zł)",
        "transkrypcja": (
            "2v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Dominicam Laetare Proxima 1738vo Anno\n"
            "W sprawie y Akcyi między Starozakonnym Markusem Josekowiczem Aktorem a Pozwanym Uczciwym Kacprem Żyworowskim Magistrem Kunsztu Ciesielskiego ato ratione niedobudowania w sieni scianki y podłogi w komorze jako miał pozwany według kontraktu wybudować a że zaś między Stronami sprzeczka iż się słownie wymówili aby przyciesi y odrzwi były dębowe czego pozwana strona neguie że się nie podjął aby przyciesi były sosnowe a nie dębowe y których w kontrakcie nie masz takie miały być czyli sosnowe czyli dębowe co już pozwana strona za przyciesi od Aktora nic nie pretenduie ale za odrzwi jako się strony zgodzili między sobą że co będą kosztowały krom roboty tom powinien per medium zapłacić. Za które odrzwi według powieści pozwanego należało by się przez połowę Zło: 5 item pozwany pretenduie od Aktora od komina Złotych 2 niedopłaconych y Złoty 1 zaparty co uczyniłoby Zło: 8. Item tenże Aktor zgodził się z pozwanym aby mu wybudował ganek w izbie za który się ganek zgodzili się za Zło: 10 y do tego garniec gorzałki y naczynia piwa 20. Sąd między Stronami sprawę wyrozumiawszy nakazuie pozwanemu aby według kontraktu co tylko się należy tak odrzwi jako kominow y dynow czyli wyłuczył... natych aby to wszystko przed Swiętym Janem wybudował tudzież y ganek od tych zaś Zło: 8 Sąd odcina Zło 2 unikając obrazy Boskiey aby Aktor pozwanemu dał Złotych 4 na oprawę drzewa a Złotych 4 przy zakończeniu roboty. Od wybudowania zaś ganku jako się zgodzili take żeby oddano było ponieważ już pozwany wziął zadatku Zło 2.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnem Gierszonem Lautowiczem y Ickową Ofcykowiczową Aktorami a Pozwanym Uczciwym Maciejem Frugą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "pag. 3",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Gierszon Lautowicz (Żyd, aktor); Ickowa Ofcykowiczowa (Żydówka, aktorka); Maciej Fruga (pozwany); "
            "Eliasz Moskowicz (Żyd, obywatel kraśnicki, instygator); "
            "Józef Suchodolski (JMć Pan); Alexander Wronowski (JMć Pan)"
        ),
        "kategoria": "Dekret o dług / Wizja podpalenia",
        "opis_sprawy": "Dwa wpisy z marca 1738 r.: 1) dokończenie sprawy Gierszona Lautowicza i Ickowej Ofcykowiczowej przeciw Maciejowi Frudze o 45 zł długu za 2 korce żyta po 18 zł i pół korca jęczmienia (rozłożenie na 4 raty: 12 zł 15 gr, 12 zł 15 gr, 10 zł, 10 zł pod rygorem egzekucji na chałupie); 2) kondescencja Urzędu Wójtowskiego na instancję Eliasza Moskowicza do oglądania podłożonego ognia za murem na dwóch słupach (dziura w dachu, koszula z węglem i sznurkiem — pożar owsa ugasili nocujący Ich Mość Panowie Józef Suchodolski i Alexander Wronowski).",
        "kwoty_i_podatki": "45 zł długu za żyto i jęczmień (4 raty: 12 zł 15 gr + 12 zł 15 gr + 10 zł + 10 zł)",
        "transkrypcja": (
            "3.\n"
            "...Maciejem Frugą ato ratione przyznanego długu za korcy dwa żyta po Złotych 18 korzec y półkorca jęczmienia co czyni Złotych 45. Sąd między Stronami sprawę wyrozumiawszy nakazuie pozwanemu aby pomieniony dług wypłacał czteroma ratami pierwsza rata na Swięty w Roku Ninieyszym Zło: 12 y groszy 15, druga rata na Swięty Serwacy Zło: 12 y gr 15, trzecia rata na Wniebowzięcie Nayswiętszey Panny Maryi Zło: 10, czwarta rata na Swięty Franciszek Zło: 10 które raty aby pozwany punktualnie wypłacał bez żadney odwłoki y dalszych prawnych terminow pod wolną exekucyą Aktorom gdyby się pozwany w oddawaniu nie poczuwał. A że zaś Sąd mając w tym uwagę że broń Boże jakiego przypadku na pozwanego aby nie mógł przez ten upadek oddać więc ten dług mają Aktorowie rekenisować na chałupie.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras: Feria Sexta ante Dominicam Laetare Proxima 1738 Anno\n"
            "Na Instancyą Starozakonnego Eliasza Moskowicza Obywatela Kraśnickiego Kondescendował Urząd Woytowski na oglądanie ognia podłożonego z czwartku na piątek którego ognia takowe jest w niżej spisany sposob:\n"
            "To iest będąc drabina za murem na dwoch słupach tych słupow na wysokość połokci 4 po tey drabinie wleziono na dach y wydarto guntow trzy y tą dziurą wrzucono w koszulę węgla uwiniętego y sznurkiem skręconego z którego wrzucenia zajął się owies w snopach y począł się już wielkim płomieniem palić w tym wyszła kobieta zamykać wrot aż się pali w tym powybiegały y zugaszono już było około północy y to Bog dał że nocowali Ich Mość Panowie JMPan Józef Suchodolski y JMPan Alexander Wronowski którzy się długo w noc zabawiali bo żeby nie oni byli się tak długo nie zabawiali to by był ogień..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "pag. 3v",
        "data_rok": "1738 (wzm. 1736)",
        "osoby_i_podmioty": (
            "Leybuś Łyżkowicz (Żyd, wierzyciel); Furman z Bychawy [Furman z Bychowa?] (dłużnik); "
            "Maciej Kamiński (JMć Pan, administrator klucza kraśnickiego); "
            "Kazimierz Pilaszkiewicz (dłużnik z 1736 r.); Tomasz Błasikowicz [Tomasz Błaszkowicz] (intromitowany); "
            "Franciszek Kosidło (burmistrz kraśnicki); Stanisław Kidacki (burmistrz); Franciszek Potokowicz (ławnik); "
            "Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski)"
        ),
        "kategoria": "Taksa konia / Intromisja",
        "opis_sprawy": "Dwa wpisy z wiosny 1738 r.: 1) urzędowa taksa konia gniadego (12 zł) przy udziale administratora klucza kraśnickiego Macieja Kamińskiego, który dostał się Leybusiowi Łyżkowiczowi za furmana z Bychawy (2 zł długu za owies i siano); 2) intromisja Tomasza Błasikowicza na połowę niwki Kazimierza Pilaszkiewicza za 46 zł 12 gr długu z dekretu 1736 r. za zarżniętą krowę żydowską, dokonana w obecności Franciszka Kosidły, Stanisława Kidackiego, Franciszka Potokowicza, Andrzeja Sadowskiego i sługi miejskiego Andrzeja Gawlika (ciąg dalszy na pag. 4).",
        "kwoty_i_podatki": "Taksa konia 12 zł (dług 2 zł); intromisja na 46 zł 12 gr",
        "transkrypcja": (
            "3v\n"
            "...niepostrzeżony y Bog wie co by się było działo gdyż wiatr duży był.\n"
            "Sub Eodem Actu\n"
            "Taxa konia z kara gniadego dużo ochudzonego y obitego tak boki tak y grzbiet ślepego na jedno oko y starego który koń takowym sposobem dostał się do Starozakonnego Leybusia Łyżkowicza iż będąc winien furman z miasta Bychawy za owies y siano temuż Leybusiowi Złotych dwie za którego furmana ręczył brat jego rodzony który przeciw zdrajcy z łukawia pomieniony Leybuś Łyżkowicz upominał się aby oddał Złotych 9 które przyrzekł za brata swego nie mając tych pieniędzy oddać za czym tego konia wziął z wiadomością Urzędu y JMci Pana Macieja Kamińskiego Administratora Klucza Kraśnickiego którego konia wstawiwszy przez niedziel dwie obawiając się jakiego przypadku na tego konia y prosił o taxę urzędną który iest otaxowany Złotych 12.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Resurrectionis Christi Domini Proxima 1738 Anno\n"
            "Intromissya na połowę niwki Kaźmirza Pilaszkiewicza który w Roku 1736 krowę był zarżnął żydowską za którą krowę Żydowi dał inną krowę Uczciwy Tomasz Błasikowicz któremu Urząd pomieniony nakazał Dekretem aby Sub Actu Feria Secunda ante Festum Catharinae Virginis et Martiris pxa 1736 Anno aby za tęż krowę wziął połowę pod wolną Intromissyą do oddania Summy Złotych 46 y gr 12 krom innych kosztow. Na którey Intromissyi byli Sławetni Mężowie Franciszek Kosidło Burmistrz Kraśnicki y Stanisław Kidacki, Franciszek Potokowicz Ławnik, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "pag. 4",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Andrzej Gawlik (sługa miejski); Stanisław Sidacz (sąsiad); Jan Rodzonek (sąsiad); "
            "Michał Grymuza (sprzedawca z żoną Jadwigą); Jadwiga Grymuzina (sprzedawczyni); "
            "Piotr Potokowicz (nabywca z żoną Jadwigą); Jadwiga Potokowiczowa (nabywczyni); "
            "Franciszek Kosidło (burmistrz); Stanisław Kidacki (burmistrz); Franciszek Potokowicz (ławnik); Andrzej Sadowski (pisarz); "
            "Franciszek Tomecki (składający skrypt)"
        ),
        "kategoria": "Intromisja / Skrypt kwitacyjny",
        "opis_sprawy": "Trzy wpisy z kwietnia 1738 r.: 1) dokończenie intromisji przez Andrzeja Gawlika; 2) intromisja do staje w niwce Grymozińskiej (od płota Stanisława Sidacza między Ogrodem Partyczyńskim a niwką Jana Rodzonka), sprzedanego przez Michała i Jadwigę Grymuzów Piotrowi i Jadwidze Potokowiczom za 24 zł (przy udziale burmistrzów Franciszka Kosidły i Stanisława Kidackiego, ławnika Franciszka Potokowicza, pisarza Andrzeja Sadowskiego i sługi miejskiego Andrzeja Gawlika); 3) skrypt kwitacyjny Franciszka Tomeckiego (podpisany krzyżem) o przeproszeniu przez mieszczanina kraśnickiego za doznaną konfuzję.",
        "kwoty_i_podatki": "24 zł za staje w niwce Grymozińskiej",
        "transkrypcja": (
            "4.\n"
            "...po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Dominicam Conductus Proxima 1738 Anno\n"
            "Intromissya do staia w niwce Grymozińskiej które staje ciągnie się od płota Sławetnego Stanisława Sidacza a kończy się podług pierwszej za tymże stajem między miedzami z jednej strony ogrodu Partyczyńskiego z drugiej strony niwki Jana Rodzonka które staje w niwce pomienioney przedał Sławetny Michał Grymuza y Jadwiga Małżonka jego Sławetnemu Piotrowi Potokowiczowi y Jadwidze Małżonce jego czasy wiecznemi za summę Złotych 24 którego staja pomienieni kupcy y jego sukcessorowie mocni będą przedać dać darować y na swój pożytek jako naylepszy obracać. Na którey Intromissyi byli Sławetni Mężowie Franciszek Kosidło, Stanisław Kidacki Burmistrzowie, Franciszek Potokowicz Ławnik, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali co iest do Akt Ninieyszych zapisano.\n"
            "Ja niżej na podpisie wyrażony zeznaję tym skryptem moim iż ja będąc w okazji potkała mnie konfuzyia od Mieszczanina Kraśnickiego który mnie mieszczanin z ludźmi godnemi przeprosił y jam mu przy tychże ludziach darowałem dla miłości Pana Boga y nie mam żadney pretensyi do niego ani mieć nie powinien nie tylko do tego mieszczanina ale y do całego Miasta którey pretensyi kwituje y na to jako pisać nieumiejętny kładę znak krzyża świętego:\n"
            "Franciszek Tomecki +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "pag. 4v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Łapka (poszkodowany / aktor); Stanisław Kilianek (pozwany z żoną i synami, instygator); "
            "Janowa Rodzonkowa (świadek)"
        ),
        "kategoria": "Obdukcja / Dekret dylacyjny / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z kwietnia 1738 r. w sprawie pobicia Macieja Łapki przez Stanisława Kilianka z żoną i synami: 1) obdukcja ran na głowie, prawym oku, lewej jagodzie i plecach od kija z płota oraz zakrwawionej białej sukmany; 2) wyrok dylacyjny nakazujący obu stronom stawienie świadectw; 3) początek inkwizycji na instancję Stanisława Kilianka — zeznanie świadka Janowej Rodzonkowej (ciąg dalszy na pag. 5).",
        "kwoty_i_podatki": "Obdukcja pobicia (rany głowy, oka, jagody i pleców)",
        "transkrypcja": (
            "4v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sancti Adalberti Proxima 1738\n"
            "Obductio Uczciwego Macieia Łapki który takowe pokazał razy na rogu głowy na lewej stronie rana na prawym oku druga rana na jagodzie lewej które rany kijem z płota przeciwne od którego poranienia wszystka twarz zkrwawiona y sukmana biała temu zaś pobiciu daie winę Uczciwemu Stanisławowi Kiliankowi z żoną jego y synami jego którzy go za czuprynę włóczyli.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 6ta post Festum Sancti Adalberti Proxima 1738vo Anno\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Łapką Aktorem Sprawy a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione pobicia Aktora jako obductia jego świadczy które strony tak Aktorowa jako y Pozwana stanęły do Sądu bez świadectwa bez którego świadectwa Sąd sądzić nie może a do tego że strony do fundamentalnej racyi nie wypowiadają z kąd by się ten hałas y bitwa między niemi wszczęła. Co Sąd między Stronami zważywszy nakazuie aby strony obiedwie tak Aktorowa jako y Pozwana na dzień jutrzeyszy stawiali y sami pod temi terminami aby bez pozwow stawali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi post Festum Sancti Marci Evangelistae 1738 Anno\n"
            "Na Instancyą Uczciwego Stanisława Kilianka wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwa Janowa Rodzonkowa tacto pectore recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "pag. 5",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Janowa Rodzonkowa (świadek); Augustyn Piotrowczyk (świadek z żoną); "
            "Maciej Łapka (poszkodowany); Zosia (córka?); Stanisław Kilianek (pozwany z synem); "
            "Janowa Gaykowa [Janowa Gajkowa] (świadek)"
        ),
        "kategoria": "Inkwizycja (zeznania świadków)",
        "opis_sprawy": "Dokończenie inkwizycji w sprawie bójki Macieja Łapki i Stanisława Kilianka: zeznania Janowej Rodzonkowej i Augustyna Piotrowczyka o zwadzie w gospodzie i znieważeniu córki/chłopca oraz zeznanie Janowej Gaykowej (z ramienia Łapki) o schwytaniu Łapki za czuprynę przez Kilianka u Żyda za szynkiem i uderzeniu go kijem przez syna Kiliankowego.",
        "kwoty_i_podatki": "Zeznania świadków bójki",
        "transkrypcja": (
            "5.\n"
            "...iż będąc na gospodzie we środę tam się zabawiali jako wielcy ludzie między któremi był U. Augustyn Piotrowczyk y z żoną swoją co Augustynowa zaręczo rzekła do Matyasza Łapki: Figiu figiu synu malutka córeczkę hańbią U. Stanisław Kilianek odezwał się: nie powiedź że ich ma dwie, w tym się Łapka sprzeciwił jej y skoczywszy do Kilianka pchnął aż upadł o ziemię, potym Łapka przysiadłszy Kilianka pięściami bił co ich Augustyn rozwadził co się zaś na sieniach działo tom nie widziała jest dy kupa ludzi była y żołnierzow.\n"
            "2dus Testis Uczciwy Augustyn Piotrowczyk tacto pectore zeznał iż moja żona rzekła żartem do Matyasza Łapki: synu malutki zadwisz to ci ją dam na co się odezwał Kilianek nie powiedź że ich ma dwie jednę duszę drugą dłuższą woliż dłuższą w domu którey zrobiłoś chłopca. Łapka począł mówić z żartem a Kilianek odpowiadał zrobiłoś y było tego kilka razy potym Łapka Kiliankowi dał w gębę. Kilianek się porwał do niego drzeć potym go na ziemię pchnął y na ziemi go bił y na dworze drugi raz Łapka Kilianka pchnął aż konika przewrócił co zaś Kilianek ma siniak pod okiem to się o ławę uderzył kiedy Łapka pchnął był.\n"
            "Testimonium ex parte Macieia Łapki:\n"
            "1mus Testis Uczciwa Janowa Gaykowa zeznała iż za szynkiem z Łapką tom widziała że się Kilianek postał w mieście na łusku u Żyda w tym idąc na brzemię Kilianek za nami Łapka się rozmawiał z Pocztowym a Kilianek przybiegłszy uchwycił za czuprynę Łapkę co się obadwa wywrócili y darli się na ziemi, syn Kilianków przybiegłszy uderzył Łapkę kijem."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "pag. 5v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Łapka (aktor); Stanisław Kilianek (pozwany z żoną i synem); "
            "Adam Sołoniak (aktor); Wawrzyniec Sołoniak (aktor); Michał Sołoniak (pozwany)"
        ),
        "kategoria": "Dekrety (pobicie i rozliczenie rodzinne)",
        "opis_sprawy": "Dwa wpisy z kwietnia–maja 1738 r.: 1) wyrok w sprawie Macieja Łapki przeciw Stanisławowi Kiliankowi (syn pozwanego zadał dwie rany na drodze, a żona pozwanego rzucała kamieniami/kijem; wcześniej Łapka popchnął Kilianka w gospodzie; sąd nakazuje Kiliankowi 6 grzywien na koszty cyrulika, 2 grzywny Sądowi, 2 dni więzienia, przeprosiny oraz vadium 10 grzywien i tydzień za kłodką); 2) początek sprawy braci Adama i Wawrzyńca Sołoniaków z matką przeciw Michałowi Sołoniakowi o 40 zł, 3 korce 3 ćwierci żyta, 1 korzec 1 ćwierć tatarki i 2 korce 2 ćwierci jęczmienia (dokończenie na pag. 6).",
        "kwoty_i_podatki": "6 grzywien cyrulikowi, 2 grzywny Sądowi, vadium 10 grzywien; 40 zł i zboże",
        "transkrypcja": (
            "5v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Łapką Aktorem sprawy a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione okaliczenia Aktora na drodze idącego do chałupy któremu ran dwie zadał syn pozwanego. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyą przesłuchawszy ponieważ się na pozwanego z Inkwizycyi okazało że wywoływał na Aktora żoną ran dwie y woli nie słusznej niż słusznej za które zadanie lubo Aktor na gospodzie popchnął pozwanego y pchał aż na ziemię upadał z którego popychania siniaka pod okiem dostał o które popychanie y popychania tudzież siniaka zadanie powinien się był rozrządzić w Urzędzie nie sądzić a że się ważył pozwany sam sprawiedliwość czynić y zastąpiwszy na drodze publiczney bić y kaliczyć co raz Boże zabicia było albo wiecznego okaliczenia. Za które poranienie Sąd nakazuie pozwanemu aby dał Aktorowi za jego cierpliwość koszta y cyrulikowi grzywien 6, Sądowi grzywien dwie y więzienia dwa dni siedzieć z którego nie wynidzie póko zadosyć nie uczyni tak stronie jako y Sądowi po wyjściu z więzienia mają się strony przeprosić przy ludziach vadium nakładając która by strona stronie okazyą dać miała w tey Akcyi ta strona ma dać grzywien 10 per medium parti et Judicio y więzienia tydzień za kłodką siedzieć.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Feria Quarta ante Festum Sanctorum Filippi et Jacobi pxa 1738 Anno\n"
            "W sprawie y Akcyi między Sławetnym Adamem y Wawrzyńcem Sołoniakami y Matką ich Aktorami a Pozwanym Uczciwym Michałem Sołoniakiem ato ratione Zło: 40, żyta kor: 3 ćw 3, tatarki kor: 1 ćw 1, jęczmienia kor: 2 ćw 2..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "pag. 6",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Adam Sołoniak (aktor); Wawrzyniec Sołoniak (aktor); Michał Sołoniak (pozwany); "
            "Franciszek Dzierżanowski (komisarz Ordynacji Zamojskiej); Maciej Kamiński (administrator klucza kraśnickiego)"
        ),
        "kategoria": "Dekret rodzinny / Kopia listu komisarza",
        "opis_sprawy": "Dwa wpisy z maja 1738 r.: 1) dokończenie dekretu Sołoniaków (ojciec nieboszczyk pomagał budować chałupę, w której siedziała matka; sąd nakazuje Michałowi Sołoniakowi spłatę 40 zł w 4 ratach po 10 zł na św. Serwacy, Wniebowzięcie NMP, św. Franciszek i św. Marcin, zboże umarza się, a matka może mieszkać gdzie chce); 2) początek kopii listu komisarza generalnego Ordynacji Zamojskiej W. JMci Pana Franciszka Dzierżanowskiego do administratora klucza kraśnickiego Macieja Kamińskiego (ciąg dalszy na pag. 6v).",
        "kwoty_i_podatki": "40 zł w 4 ratach po 10 zł",
        "transkrypcja": (
            "6.\n"
            "...owsa kor 1 ćw 3, pszenice ćw 1 co pozwany nie przyznaje tylko Zło 20 a strony zboża taką odpowiedź daie że się w domu rozeszło cośmy wszyscy jedli. I w tym mają pretensyą Aktorowie do Pozwanego że nieboszczyk ociec pomagał około chałupy robić y prawił y wspólnie z Pozwanym budował lubo prawdą że ich ociec nieboszczyk do śmierci swej w tey chałupie mieszkał y do tych czas matka ich siedziała którą teraz pozwany z chałupy wygania y nie chce jey klikować a choć tak wielo zboża w domu jego wyszło którego sam mógł naywięcey partycypować. Sąd między Stronami sprawę wyrozumiawszy nakazuie ponieważ pozwany matkę swą nie chce mieć u siebie kiedy zboża nie masz tudzież y pieniędzy nie cenić więc pozwany aby dał (za pracę co budował chałupę) matce swej Złotych 40 na rat 4 pierwsza rata na św. Serwacy Zło 10, druga na Wniebowzięcie Nayswiętszey Panny Maryi Zło: 10, trzecia na Swięty Franciszek Zło 10, czwarta rata na Swięty Marcin Zło: 10. Zboże zaś Sąd umarza ponieważ się pokazało że wszyscy jedli matce zaś Sąd mieszkania nie naznacza którey wolno mieszkać gdzie chce tylko już pozwanemu nie przeszkadzać a pozwany też ma te raty wypłacać bez żadney kłótni y prawa ninieyszym Dekretem nakazuiemy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sancti Stanislai Episcopi pxa 1738 Anno\n"
            "Kopia Listu W. J. Mci Pana Franciszka Dzierżanowskiego Kommissarza Całey Ordynacyi Zamoy. do JMci Pana Macieja Kamińskiego pisanego:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "pag. 6v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Franciszek Dzierżanowski (komisarz Ordynacji Zamojskiej); Maciej Kamiński (administrator klucza kraśnickiego); "
            "Nawtol Leyzorowicz (Żyd, wierzyciel); Stanisław Myśliwiec (zbiegły dłużnik)"
        ),
        "kategoria": "List komisarza / Taksa mienia / Dyspozycja",
        "opis_sprawy": "Trzy wpisy z kwietnia–maja 1738 r.: 1) dokończenie listu komisarza F. Dzierżanowskiego z 25 kwietnia 1738 r. w sprawie Nawtola Leyzorowicza i niwki zbiegłego chłopa; 2) urzędowa taksa gruntów i chałupy zbiegłego Stanisława Myśliwca (chałupa 100 zł, ogród z nawozem i płotami 100 zł, niwka na nasienie jednego staje 60 zł — razem 260 zł); 3) początek dyspozycji administratora Macieja Kamińskiego w sprawie długów Stanisława Myśliwca (ciąg dalszy na pag. 7–7v).",
        "kwoty_i_podatki": "Taksa mienia S. Myśliwca: chałupa 100 zł, ogród 100 zł, niwka 60 zł (razem 260 zł)",
        "transkrypcja": (
            "6v\n"
            "Mnie Wielce Mc. Panie y Bracie\n"
            "Jako naylepiey uspokoy WMM Pan Żyda Nawtola Leyzorowicza w sprawie niwki od którey chłop uszedł, ponieważ ja nie wierzę relacyi tylko na skuteczną zdaję WMM Pana decyzyą y rozsądek, albo żeby mu wolno było tę niwkę zasiewać albo też komu trafiającemu się zbyć a zatym jestem z 25 Aprilis 1738 WMM Panu życzliwy Brat y sługa Dzierżanowski.\n"
            "Sub Eodem Actu\n"
            "Taxa Gruntow y Chałupy Uczciwego Stanisława Myśliwca:\n"
            "1mo Chałupa osadowana Złotych 100\n"
            "Ogród na którym Chałupa z nawozem y płotami Złotych 100\n"
            "Niwka z nawozem stay na nasiey jednego Złotych sześćdziesiąt\n"
            "Na które grunta kondescendował Urząd oboyny z Magistrami kunsztu ciesielskiego którzy tę chałupę z ogrodem y niwkę otaxowali Złotych Dwieście Sześćdziesiąt.\n"
            "Sub Eodem Actu\n"
            "Zjachawszy JMć Pan Maciey Kamiński Administrator Klucza Kraśnickiego do Miasta Kraśnika z Dyspozycyi W. J. Mci Pana Franciszka Dzierżanowskiego Kommissarza Generalnego Całey Ordynacyi Zamoyskiey y za listem pisanym Sub Data 25 Apr in Anno 1738. Takową uczynił Dyspozycyą z konsensem samychże kredytorow u których pozaciągał Uczciwy Stanisław Myśliwiec branych pieniędzy na żydowską prowizyą których długow nie pooddawawszy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "pag. 7",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Stanisław Myśliwiec (zbiegły dłużnik); Semocha (Żydówka, wierzycielka); "
            "Nawtol Leyzorowicz (Żyd, wierzyciel); Ofzyja Moskowicz [Ozyjasz Moskowicz?] (Żyd, wierzyciel); "
            "Symon Mazurowicz [Symfon Mazurowicz?] (wierzyciel)"
        ),
        "kategoria": "Dyspozycja wierzycielska",
        "opis_sprawy": "Ciąg dalszy dyspozycji administratora Macieja Kamińskiego w sprawie długów zbiegłego Stanisława Myśliwca: rozliczenie z Semochą Żydówką (40 zł długu, po potrąceniu zboża i słomy za 69 zł dopłata 7 zł dla innych kredytorów), Nawtolem Leyzorowiczem (120 zł + 3 zł farygi = 119 zł po korekcie), Ofzyją (56 zł wg rejestru lub 80 zł za wymiar, przyznano z kosztami 49 zł) oraz Symonem Mazurowiczem (40 zł — ciąg dalszy na pag. 7v).",
        "kwoty_i_podatki": "Wierzytelności: Semocha 40 zł (+69/-7 zł), Nawtol Leyzorowicz 120 zł (+3 zł), Ofzyja 49 zł, Symon Mazurowicz 40 zł",
        "transkrypcja": (
            "7.\n"
            "...oraz y prowizyi swą chudobę y grunta porzuciwszy niewiadomym sposobem uszedł z Kraśnika. Którey to Dyspozycyi sequitur tenor talis:\n"
            "1mo Semocha Żydówka która została winna pomieniony Stanisław Myśliwiec według samego jego zeznania y regestrem swoim produkowania któremu co winien został teyże Semochy należy się Złotych 40 na te Złotych 40 zabrała z niwki zboże które jey iest obrachowane według targu po czemu na ten czas zboża in genere były za które zboże y słomę obrachowano co wzięła Złotych 69 należało by się jey dodać Zło 3. Ale że fakryfikowała za zboża a do tego że nie wystarczają grunta pomienionego Stanisława Myśliwca do wypłacenia innym kredytorom (jako się wszystkim odtrąca według proporcyi) teyże Semochy naznacza się aby dodała kredytorom innym Zło 7.\n"
            "2do Nawtolowi Leyzorowiczowi winien Zło 120 temuż za farygę koszta y omieszkania starając się o konsens w interessie innych kredytorow dla tego nie wykrąca się temuż Zło 3 należy się mu Zło 119.\n"
            "3tio Ofzyi winien tenże Myśliwiec według regestru jego Zło 56 a Ofzyja zaś rachuje sobie za wymiar brany y pszenicę krom trunkow Zło 80 temuż Ofzyi nie przyznaje się tylko y z kosztami jego Złotych 49.\n"
            "Symfonowi Mazurowiczowi winien był Złotych 40 na co wziął..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "pag. 7v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Symon Mazurowicz [Symfon Mazurowicz?] (wierzyciel); Żyd spod Zamościa (wierzyciel); "
            "Stanisław Myśliwiec (zbiegły dłużnik); Nawtol Leyzorowicz (Żyd, wierzyciel); Ofzyja Moskowicz (Żyd, wierzyciel); "
            "Stanisław Wolak [Stanisław Wolaczek?] (nabywca niwki); Maciej Kamiński (administrator klucza kraśnickiego)"
        ),
        "kategoria": "Dyspozycja wierzycielska",
        "opis_sprawy": "Zakończenie dyspozycji administratora Macieja Kamińskiego w sprawie masy majątkowej Stanisława Myśliwca: rozliczenie bydła Symona Mazurowicza (36 zł taksy -> 20 zł -> należy się 24 zł), długu 96 zł u Żyda spod Zamościa (60 zł + 36 zł), przekazanie chałupy i ogrodu (200 zł) Nawtolowi Leyzorowiczowi i Ofzyi Moskowiczowi z obowiązkiem spłaty 36 zł Żydowi spod Zamościa, oraz przekazanie niwki (40 zł) Stanisławowi Wolakowi za dopłatą 22 zł. Własnoręczny podpis administratora: M. J. Kamiński.",
        "kwoty_i_podatki": "Chałupa i ogród 200 zł, niwka 40 zł (dopłata 22 zł), spłata Żydowi spod Zamościa 36 zł",
        "transkrypcja": (
            "7v\n"
            "...tenże Symfon Mazurowicz bydła dwoje według taxy w Złotych 36 któremu wytrąca się Zło 20 ex quo że wziął w prędzym czasie to bydło y w cenie na ten czas nie było drogiey któremu się należy Zło 24.\n"
            "4to Żydowi z pod Zamościa winien pomieniony Stanisław Myśliwiec Zło 96 za żyto na którego żyto według regestru opisanego że jakoś by miał wracać pomieniony Stanisław Myśliwiec Złotych 60 których Zło 60 ma rekenisować u pomienionego Stanisława Myśliwca Złotych zaś 36 mają mu być oddane jako się kupiec trafi na chałupę y ogród które chałupę y ogród otaxowano Zło 200 naznacza się aby Nawtol Leyzorowicz z Ofzyją Moskowiczem w swych długach przyjęli a temu z pod Zamościa Żydowi aby oddali Zło 36.\n"
            "Niwkę zaś naznacza się Uczciwemu Stanisławowi Wolakowi aby ją w swym długu trzymał na którey ma Zło 40 od tych Zło 40 odtrąca się Zło 2 więc ma zapłacić Złotych 22 komu się będzie należało. Inne zaś długi in quantum by się miały jakieś kolwiek po tey Dyspozycyi na potym pokazywać to mają być rekenisowane na osobie pomienionego Stanisława Myśliwca ponieważ jego grunta nie wystarczają. Tę zaś Dyspozycyą dla lepszey wagi przy Urzędzie Oboynym przysięgłym z Kraśnickim ręką moją własną podpisuję Quod Actis praesentibus connotatur.\n"
            "M. J. Kamiński"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "pag. 8",
        "data_rok": "1738 (wzm. 1720)",
        "osoby_i_podmioty": (
            "Pinkwas Dawidowicz (Żyd, wierzyciel); Wojciech Czostkowicz (dłużnik z żoną Anną); "
            "Anna Czostkowiczowa [Anna Letopscowna] (żona Wojciecha); Jakub Letop (nieboszczyk, ojciec Anny); "
            "Antoni Wilgocki (świadek); Wojciech Tokarz (świadek); Jakub (Żyd, przedmieszczanin kraśnicki, świadek); "
            "Adam Wilczyński (wójt kraśnicki 1720)"
        ),
        "kategoria": "Kopia karty dłużnej (wzm. 1720)",
        "opis_sprawy": "Oblata z maja 1738 r. kopii karty dłużnej z 20 maja 1720 r. zawartej za rezydencji wójta Adama Wilczyńskiego między Pinkwasem Dawidowiczem a małżonkami Wojciechem i Anną z Letopów Czostkowiczami o spłatę 100 zł długu po nieboszczyku Jakubie Letopie (rodzicu żony) w 6 ratach rocznych po 16 zł 20 gr (świadkowie: Antoni Wilgocki, Wojciech Tokarz i Jakub Żyd).",
        "kwoty_i_podatki": "100 zł długu (6 lat po 16 zł 20 gr rocznie)",
        "transkrypcja": (
            "8.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Sancti Stanislai Episcopi Proxima 1738vo Anno\n"
            "Kopia Karty danej między Niewiernym Pinkwasem Dawidowiczem Żydem a Uczciwym Woyciechem Czostkowiczem y Anną de gente Letopscowną Małżonkami z drugiej strony którey Karty alias postanowienia sequitur tenor talis:\n"
            "Iż Niewierny Pinkwas Dawidowicz mając dług u Nieboszczyka Jakuba Letopa Rodzica Małżonki Woyciecha Czostkowicza Złotych Polskich Sto set w którym to długu pomieniony Pinkwas Dawidowicz Urzędnie odebrał Intromissyą na chałupę y grunt z sadem pozostały po Nieboszczyku Jakubie Letopie do którey to chałupy y gruntu cale nie miał nic gdyż to był grunt y chałupa nieboszczki Matki Małżonki Woyciecha Czostkowicza postanowiwszy z Małżonką swoją jako do swojej possessyi onym naturalnym sposobem należącej pobierają się y zgodzili się strony obie zwyż wyrażone przy ludziach niżej wyrażonych Panie Antonim Wilgockim, Uczciwych zaś Woyciechu Tokarzu, Jakubie Żydzie Przedmieszczanach Kraśnickich, za Złotych Polskich Sto monety y liczby w Koronie idącey w każdy złoty rachując po gr 30 które to pieniądze mają wypłacić Woyciech y Anna Czostkowiczowie Małżonkowie za rokow sześć od dnia dzisiejszego na każdy rok po Złotych Szesnascie groszy dwadziescia, co sobie strony obiedwie we wszystkim dotrzymać deklarowały y rękami się własnemi podpisują. Działo się na Rezydencyi Sławetnego Adama Wilczyńskiego Woyta na ten czas Kraśnickiego Dnia Dwudziestego Maia Roku 1720 na którym postanowieniu ręką swoją pomieniony Pinkwas podpisał się Quod Actis praesentibus connotatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "pag. 8v",
        "data_rok": "1738 (wzm. 1726, 1736)",
        "osoby_i_podmioty": (
            "Pinkwas Dawidowicz (Żyd, kwitujący); Wojciech Czostkowicz (kwitowany / wierzyciel); "
            "Anna Czostkowiczowa (kwitowana / wierzycielka); Kasper Frankiewicz (wójt kraśnicki 1726); "
            "Kazimierz Pilaszkiewicz (dłużnik); Magdalena Pilaszkiewiczowa (dłużniczka)"
        ),
        "kategoria": "Kopia kwitacji (1726) / Kopia karty zastawnej (1736)",
        "opis_sprawy": "Dwie oblaty na pag. 8v: 1) kopia kwitacji Pinkwasa Dawidowicza z 10 kwietnia 1726 r. za rezydencji wójta Kaspra Frankiewicza z odebranych 100 zł od Wojciecha i Anny Czostkowiczów (z podpisem po hebrajsku); 2) początek kopii karty z 2 marca 1736 r. na 26 zł długu zaciągniętego u Wojciecha i Anny Czostkowiczów przez Kazimierza i Magdalenę Pilaszkiewiczów z zastawem staja roli na niwce na drugiej od ogrodu i obowiązkiem dawania po 3 zagony na warzywo rocznie (ciąg dalszy na pag. 9).",
        "kwoty_i_podatki": "100 zł pokwitowanych (1726); 26 zł długu z zastawem staja roli i 3 zagonów na warzywo (1736)",
        "transkrypcja": (
            "8v\n"
            "Sub Eodem Actu\n"
            "Kopia Kwitacyi z Odebranych Złotych Sto:\n"
            "Niżej na podpisie wyrażeni zeznajemy z podpisem ręki naszey iż się nam zadosyć stało według tey Karty Urzędnie danej od Uczciwego Woyciecha Czostkowicza y Anny Małżonki z których odebrania długu naszego pomienionych oboje Małżonkow oboje kwituiemy y rękami się własnemi podpisuiemy. Działo się w Kraśniku na Rezydencyi Sławetnego P. Kaspra Frankiewicza Woyta na ten czas Kraśnickiego na którey Kwitacyi podpisał się Datt. d. 10 Aprilis 1726 Anno:\n"
            "Kasper Frankiewicz Woyt Kraśnicki\n"
            "Tudzież pomieniony Pinkwas Dawidowicz swą ręką własną po hebrejsku podpisał się.\n"
            "Sub Eodem Actu\n"
            "Kopia Karty roborowaney na Złotych 26 daney Uczciwym Woyciechowi y Annie Czostkowiczom:\n"
            "My niżej na podpisach naszych wyrażeni znamy skryptem naszym iż my będąc winni dług to iest Złotych 26 dico dwadziescia szesc Uczciwym Woyciechowi Czostkowiczowi y Annie Małżonkom którego to długu na pilną potrzebę naszą zaciągnęliśmy teraz będąc ciężko podupadłemi y zruinowanemi nie mając innego sposobu do oddania w tymże długu puszczamy staje roli na niwce naszey drugiej od ogroda y do tego staja na warzywo co rocznie w ogrodzie zagonow trzy dawać którego to staja pomienieni Czostkowiczowie Małżonkowie mocni będą zażywać póko ich summa wyżey wyrażona oddana nie będzie bez żadney turbacyi albo prawnych terminow..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "pag. 9",
        "data_rok": "1738 (wzm. 1736)",
        "osoby_i_podmioty": (
            "Kazimierz Pilaszkiewicz (dłużnik); Magdalena Pilaszkiewiczowa (dłużniczka); Mateusz (brat Kazimierza); "
            "Szymonowa Tokarczykowa (wdowa, protestantka); Jan Ragaska (pozwany z żoną); Maciej Taraszek (świadek)"
        ),
        "kategoria": "Kopia karty zastawnej (1736) / Protestacja",
        "opis_sprawy": "Dwa wpisy: 1) dokończenie kopii karty zastawnej Kazimierza i Magdaleny Pilaszkiewiczów z 2 marca 1736 r. (wspomniany brat Mateusz); 2) protestacja wdowy Szymonowej Tokarczykowej (maj 1738 r.) przeciw Janowi Ragasce i jego żonie o pobicie dwojga jej dzieci (małoletniego chłopca, który miał sińce od łopatki i krwią zaszłe ciało) na jej własnej łące — widział to świadek Maciej Taraszek (dokończenie na pag. 9v).",
        "kwoty_i_podatki": "Zastaw roli za 26 zł (1736)",
        "transkrypcja": (
            "9.\n"
            "...staja powinni będziemy niżej wyrażeni opłacać jako to podatki mieyskie y wszelkie powinności odbywać krom rocznego czynszu dworskiego który pomienieni Czostkowiczowie Małżonkowie według pomierkowania z tey całej teyże niwki powinni będą do nas przykładać się. W tym także obliguiemy się pomienionych Czostkowiczow Małżonkow jako ich powinni będziemy bronić zastępować y oswobodzać od wszelkich impetycyi różnych osob a osobliwie od brata naszego Mateusza którego my powinni będziemy ugodzić ażeby w niwczym nie naruszał pomienionych Czostkowiczow Małżonkow na co dla lepszey wiary tey karcie daney jako pisać nieumiejętni swemi własnemi znaki krzyża świętego kładziemy. Dattum w Kraśniku d. 2 Marca 1736 Anno.\n"
            "Kazimierz Pilaszkiewicz + , Magdalena Pilaszkiewiczowa +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Sancti Stanislai Episcopi pxa 1738vo Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwa Szymonowa Tokarczykowa Wdowa Solennie się z wielkim żalem y płaczem protestowała przeciw Uczciwemu Janowi Ragasce który zapomniawszy bojaźni Bożey y miłości bliźniego na jey własney łące dzieci dwoje tenże Ragaska z żoną swoją zbili co protestantka chłopca małoletniego prezentowała który takowe miał razy od łopatki sinie y krwią zaszłe y naytow tenże chłopiec utyskował że tenże Ragaska uszy głowę obił y pięściami boki z żoną te dzieci bili które pobicie widział y zeznał Uczciwy Maciey Taraszek że na jey własney łące te dzieci pobili jeszcze się protestantka żaląc się przed tymże Ragaską żeś ty moje dzieci pobił bez miłosierdzia na co jej odpowiedział..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "pag. 9v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szymonowa Tokarczykowa (wdowa, aktorka); Jan Ragaska (pozwany z żoną); "
            "Jan Godłowski (pan pocztowy, poszkodowany); Krotlicz [?] (JMć Pan towarzysz chorągwi); "
            "Leon Krzeczowski (rotmistrz J.K.M.); Cynerowicz (JMć Pan z komendy); "
            "Tomasz Rępka (pozwany); Grzegorz Rępka (brat); Antoni Rępka (brat)"
        ),
        "kategoria": "Protestacja / Dekret / Obdukcja wojskowa",
        "opis_sprawy": "Trzy wpisy z maja 1738 r.: 1) dokończenie protestacji Szymonowej Tokarczykowej przeciw Janowi Ragasce; 2) wyrok w sprawie Szymonowej Tokarczykowej przeciw Janowi Ragasce o pobicie dzieci (2 grzywny aktorowi, 1 grzywna Sądowi, 2 dni więzienia za kłodką i przeprosiny); 3) obdukcja pana Jana Godłowskiego pocztowego chorągwi rotmistrza J.K.M. Leona Krzeczowskiego w obecności JMci Pana Cynerowicza delegowanego od komendy — rany na głowie i rozcięty palec zadane kijem przez braci Tomasza, Grzegorza i Antoniego Rępków.",
        "kwoty_i_podatki": "2 grzywny aktorowi, 1 grzywna Sądowi",
        "transkrypcja": (
            "9v\n"
            "...że mi się tak chciało y smutną twarz na nie wypisawszy y lutować się jej kazał.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Die Sabbathi post Festum Sancti Stanislai Episcopi pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwą Szymonową Tokarczykową Wdową Aktorką a Pozwanym Uczciwym Janem Ragaską ato ratione pobicia dzieci Aktorki jako obductia iest widziana y zapisana tych razow które pozwany pozadawał a do tego nie na teyże łące jako y z Inkwizycyi pokazało się że niewinnie te dzieci pobił pozwany z żoną swoją. Sąd zważywszy wielką krzywdę tych dzieci y bol więc nakazuie aby pozwany dał Aktorkce za cierpliwość tych dzieci koszta prawne y omieszkania grzywien dwie nieodpuszczonych y grosza jednego Sądowi grzywnę jednę y więzienia za kłodką dni dwa z którego nie wynidzie póko zadosyć nie uczyni tak Aktorkce jako y Sądowi po wyjściu z więzienia aby Aktorkę z sąsiadami swemi przeprosił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Ascensionis in Caelum Christi Domini Proxima 1738vo Anno\n"
            "Obductio Pana Jana Godłowskiego Pocztowego JMci Pana Krotlicza Towarzysza Chorągwi JMci Pana Leona Krzeczowskiego Rotmistrza J.K.M. przy tey Obductyi będącego JMci Pana Cynerowicza od kommendy deputowanego który to pomieniony P. Godłowski takowe pokazał razy na głowie na lewej stronie raz kijem przecięty wzdłuż na członek aż do kości któremu okaliczeniu daie winę Tomaszowi, Grzegorzowi y Antoniemu Rępkom braci rodzonym."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "pag. 10",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Michał Grymuza (manifestant); Piotr Potokowicz (pozwany); "
            "Marcin Zdyb (aktor); Paweł Tokarczyk (pozwany)"
        ),
        "kategoria": "Manifestacja / Dekret o pobicie",
        "opis_sprawy": "Dwa wpisy z maja 1738 r.: 1) manifestacja Michała Grymuzy przeciw Piotrowi Potokowiczowi o niedotrzymanie umowy na staje pola w niwce Grymuzinskiey za 18 zł (4 zł przed jarmarkiem, 2 skóry warte 6 zł — dał tylko jedną, i 8 zł po jarmarku — manifestant zrywa targ i wraca do swej własności); 2) początek sprawy Marcina Zdyba przeciw Pawłowi Tokarczykowi o pobicie syna aktorowego za szkodę (ciąg dalszy na pag. 10v).",
        "kwoty_i_podatki": "18 zł za staje pola (4 zł + 2 skóry warte 6 zł + 8 zł)",
        "transkrypcja": (
            "10.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniensi Feria Sexta post Festum Ascensionis in Caelum Christi Domini pxa 1738 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Sławetny Michał Grymuza Solennie się manifestował przeciw Sławetnemu Piotrowi Potokowiczowi iż on zgodziwszy się z Manifestantem kupnym sposobem czasy wiecznemi na staje pola w niwce Grymuzinskiey za Złotych Osmnascie które mu deklarował przy ludziach wiary godnych oddać takowym sposobem przed jarmarkiem miał oddać Zło 4 które oddał Manifestantowi temuż Manifestantowi miał oddać skór dwie które miały być warte Zło 6 a na to nie dał tylko jednę y to insuper których rad słowo przy ludziach deklarował. Złotych zaś miał oddać po jarmarku osm y tych nie oddaie ani myśli. Więc Manifestant ponieważ pomieniony Piotr Potokowicz słowa swego nie dotrzymał ani że nie oddał na czas naznaczony wraca się do swey własności do tegoż pomienionego staja w niwce y targ zrzuca deklarując co wziął oddać y koszta wszystkie wrócić.\n"
            "Actum Crasnicij Coram Officio Aduocatiali Jurato Crasniciensi Feria Secunda ante Pentecostes pxa 1738\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Zdybem Aktorem sprawy a Pozwanym Uczciwym Pawłem Tokarczykiem ato ratione pobicia Aktorowego syna pozwany powiada że go pobił za szkodę a Aktor świadectwo ma jako tey szkody ledwo by na pół snopa było y to jeszcze dawne popasienie a druga przy gościńcu że mógł kto inszy popaść..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "pag. 10v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Marcin Zdyb (aktor); Paweł Tokarczyk (pozwany); "
            "Szapsa Lewkowicz (Żyd, obdukowany); Stanisław Mendała (pozwany); "
            "Michał Grymuza (protestant); Mikołaj Biegay (szafarz, pozwany)"
        ),
        "kategoria": "Dekret / Obdukcja / Wygon na Podlesiu / Protestacja",
        "opis_sprawy": "Cztery wpisy z maja 1738 r.: 1) dokończenie sprawy Marcina Zdyba przeciw Pawłowi Tokarczykowi o pobicie syna (nakaz 1 grzywny, 2 zł kosztów i dnia więzienia); 2) obdukcja Szapsy Lewkowicza pobitego laską świdwową na rynku przez Stanisława Mendałę; 3) uchwała Urzędu Obojnego pozwalająca Przedmieszczanom z Przedmieścia Podlesia na zasiewanie prosa na wygonie pod lasem przez 2 lata z obowiązkiem rozgrodzenia po dwóch latach; 4) początek protestacji Michała Grymuzy przeciw szafarzowi Mikołajowi Biegajowi o najście z sługą miejskim (ciąg dalszy na pag. 11).",
        "kwoty_i_podatki": "1 grzywna i 2 zł kosztów; pozwolenie na zasiew prosa na 2 lata",
        "transkrypcja": (
            "10v\n"
            "...Sąd między Stronami sprawę wyrozumiawszy nakazuie aby dał za pobicie syna Aktorowego jako obductia świadczy że ma siniaka na boku na ręce y za targanie za czuprynę grzywnę jednę y za koszta Złotych dwa y więzienia dzień jeden z którego nie wynidzie póko Aktora nie uspokoi gdyż powinien się był pozwany jako o szkodę upomnieć a nie bić gdyż broń Boże nieszczęścia jakiego w takowym razie miał by y syna żywego nie zapłacić.\n"
            "Sub Eodem Actu\n"
            "Obductio Starozakonnego Szapsy Lewkowicza który takowe pokazał razy na lewej ręce raz sini blisko dłoni napuchły y krwią zality tegoż pomienionego obducenta uderzył laską świdwową razow kilka jako się obductant wymawia że niewinnie na rynku pobity został któremu pobiciu daie winę Uczciwemu Stanisławowi Mendale.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem Oboynym przysięgłym Krasnickim personaliter stanąwszy Przedmieszczanie z Przedmieścia Podlesia żądali od pomienionego Urzędu aby im Urząd pozwolił na wygonie pod samym lasem zasiać prosem na których prośbę Urząd pomieniony pozwala zasiewać przez dwa roki a po wyjściu dwoch lat aby rozgrodzili ażeby sobie nie poczytywali własności na dalsze czasy.\n"
            "Actum Crasnicij Coram Officio Aduocatiali Jurato Crasniciensi Feria Sexta ante Pentecostes pxa 1738vo Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Sławetny Michał Grymuza Solennie się protestował przeciw Sławetnemu Mikołajowi Biegajowi Szafarzowi iż on przyszedłszy w dom Protestanta z sługą mieyskim..."
        ),
        "link_swa": LINK_SWA,
    },
]

with open("/home/ubuntu/workspace/Gen/main_data_j31_part1.json", "w", encoding="utf-8") as f:
    json.dump(records_part1, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records_part1)} rekordów (#1-#25) do main_data_j31_part1.json")
