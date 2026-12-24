#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 29 (skany 126-150 z 318, fol. 61r-73r, lata 1728-1731).
Łączy rekordy Partii 1-5 (#1-#125) z Partią 6 (#126-#150) i zapisuje 150 rekordów do main_data_j29_part6.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part5.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 125, f"Oczekiwano 125 rekordow z Partii 1-5, jest {len(prev_records)}"

part6_records = [
    {
        "nr_skanu": "126",
        "pagina": "fol. 61r",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Szymon Zawacki (Wielebny ImX., proboszcz kraśnicki); "
            "Augustyn Piotrowczyk (uczciwy, z fol. 60v); "
            "Andrzej Zynkowicz [? / Ignikowicz] (uczciwy, sprzedający); "
            "Magdalena Kagłówna [? / Kozłówna] (żona Andrzeja Zynkowicza); "
            "Wojciech Zdyb (sąsiad za basztą Babą); "
            "Zofia Solecka (sąsiadka); "
            "Stanisław Jankowicz (uczciwy, mieszczanin kraśnicki, nabywca); "
            "Kwasowiczówna (żona Stanisława Jankowicza); "
            "Wawrzyniec Pilaszkiewicz (sławetny, prezydent); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Adam Potokowicz (sławetny, burmistrz); "
            "Stanisław Decyk (uczciwy, wójt przedmiejski); "
            "Jan Chrzanowski (sławetny, pisarz)"
        ),
        "kategoria": "Dokończenie kwitu proboszcza / Rezygnacja ogródka Gołębiowskiego",
        "opis_sprawy": "Dokończenie kwitu ks. Szymona Zawackiego z 8 marca 1728 r. (Augustyn Piotrowczyk ma oddawać co rok do konwentu po 3 zł prowizji); następnie Feria Quarta post Dominicam Palmarum proxima 1728 — uczciwy Andrzej Zynkowicz [? Ignikowicz] i Magdalena z domu Kagłówna [? Kozłówna] małżonkowie sprzedają kawałek gruntu alias ogródek antiquitus nazwany Gołębiowski leżący za murem i za basztą Babą (między Wojciechem Zdybem a drogą pod basztę, od gościńca lubelskiego po ogród Zofii Soleckiej) uczciwemu Stanisławowi Jankowicowi i małżonce z domu Kwasowiczównie za 40 zł polskich (dokończenie na fol. 61v).",
        "kwoty_i_podatki": "3 zł prowizji rocznej dla konwentu; 40 zł polskich (cena ogródka Gołębiowskiego)",
        "transkrypcja": (
            "sobie tylko zostawuję że tenże Augustyn Piotrowczyk z tego Ogrodu bę-\n"
            "dzie powinien oddawać co Rok do Konwentu tegoż po złotych trzy przy-\n"
            "luźnych temporibus iako iest zapisano in Actis Civilibus na co się podpisuję.\n"
            "Działo się w Konwencie Kraśnickim Anno 1728 Die 8 Martii.\n"
            "X. Szymon Zawacki C.R.L. Praep. Crasnic.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria\n"
            "Quarta post Dominicam Palmarum proxima 1728 Ano.\n"
            "Przed Urzędem y Aktami niniejszymi W.Ł.P.K. personaliter stanąwszy\n"
            "Ucciwy Andrzej Zynkowicz [?] y z Małżonką swoją powtórnego Małżeń-\n"
            "stwa Magdaleną de gente Kagłówną [?] zdrowi będąc oboje na Ciele y\n"
            "umyśle nieprzymuszeni ani żadnym błędem uwiedzeni ale jawnie jaśnie\n"
            "dobrowolnie Małżonek sam przez się Małżonka zaś z przytomnością\n"
            "tegoż jako opiekuna dożywotniego oboje jednostajnymi głosy zeznali\n"
            "y wyraźliwemi słowy wyznali iż my kawałek gruntu alias Ogró-\n"
            "dek antiquitus nazwany Gołębiowski leżący za Murem y za Basztą\n"
            "nazwaną Babą między Miedzami z jednej Wojciecha Zdybia a z drugiej\n"
            "strony drogi pod tę Basztę idącej poczynając się od Gościńca publi-\n"
            "cznego Lubelskiego a kończąc się po Ogród Zofii Soleckiej tenże o-\n"
            "gródek przedaliśmy Ucciwemu Stanisławowi Jankowicowi Mieszczani-\n"
            "nowi Kraśnickiemu y Małżonce jego de gente Kwasowiczównie siostrze\n"
            "rodzonej od Syna Kwasowicza za Summę złotych polskich czter-\n"
            "dzieści monety y liczby w Koronie idącej w każdy złoty rachując po\n"
            "groszy 30 gotowych y rzetelnie odliczonych pieniędzy z których odebra-\n"
            "nia pomienionych kupców swoich kwitujemy y wolnymi czynimy\n"
            "y na ich Sukcessorów wiecznymi czasy wlewamy nic sobie prawa ani\n"
            "Sukcessorom swoim niezostawując ale onym ex nunc wolnej real-\n"
            "nej Urzędownej Intromissyi y spokojnej possessyi dopuszczamy Na\n"
            "którą to Intromissyą byli deputowani Urzędowi Sławetni Panowie\n"
            "Wawrzyniec Pilaszkiewicz na ten czas Prezydent, Sław. Adam Wil-\n"
            "czyński, Sław. Adam Potokowicz Burmistrzowie, Ucciwy Stanisław Decyk\n"
            "wójt przedm. przysięgły Jan Chrzanowski Pisarz P.K. którzy zeszłszy do"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "127",
        "pagina": "fol. 61v",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Jan Ślosarczyk (sługa miejski); "
            "Szymon Synkowicz (uczciwy, wdowiec, sprzedający); "
            "Jackowski (właściciel sąsiedniego ogrodu); "
            "Berek Najka (niewierny, właściciel sąsiedniej winiarni); "
            "Kowalczykowski (sąsiad za Bramą Lubelską); "
            "Piotr Potokowicz (uczciwy, nabywca); "
            "Jadwiga Boczkówna (żona Piotra Potokowicza); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Matyjasz Rozyński (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, deputat); "
            "Mikołaj Okoń (sławetny, ławnik); "
            "Andrzej Zdyb (sławetny, ławnik)"
        ),
        "kategoria": "Dokończenie intromisji / Rezygnacja domku z ogródkiem za Bramą Lubelską",
        "opis_sprawy": "Dokończenie intromisji ogródka Gołębiowskiego z fol. 61r przez Jana Ślosarczyka pod zieloną rózgą; następnie Feria 4ta post Festum S. Francisci Confessoris proxima Anno 1728 — uczciwy Szymon Synkowicz wdowiec sprzedaje swój domek z ogródkiem za Bramą Lubelską pod kościołem św. Ducha nad drogą (między ogrodem Jackowskiego a winiarnią niewiernego Berka Najki, do ogródka Kowalczykowskiego) uczciwemu Piotrowi Potokowiczowi i Jadwidze z domu Boczkównie małżonkom za 180 zł polskich (obecni: Wawrzyniec Pilaszkiewicz i Matyjasz Rozyński burmistrzowie, Andrzej Sadowski deputat, Mikołaj Okoń i Andrzej Zdyb ławnicy).",
        "kwoty_i_podatki": "180 zł polskich (cena domku z ogródkiem za Bramą Lubelską)",
        "transkrypcja": (
            "pomienionego ogródka według prawa Maydeburskiego przez Jana\n"
            "Ślosarczyka Sługę Miejskiego po trzykroć obwoławszy pod zieloną ró-\n"
            "zgą oddali. Co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 4ta\n"
            "post Festum S. Francisci Confessoris proxima Anno 1728uo.\n"
            "Przed tymże Urzędem y Aktami niniejszymi oboim przysięgłym\n"
            "Kraśnickim personaliter stanąwszy Ucciwy Szymon Synkowicz\n"
            "wdowiec tu w Kraśniku zdrowy będąc na ciele y umyśle nieprzy-\n"
            "muszony ani żadnym błędem uwiedziony ale jawnie jaśnie dobro-\n"
            "wolnie zeznał y wyraźliwemi słowy wyznał iż on Domek y z Ogród-\n"
            "kiem swój własny tu w Kraśniku za Bramą Lubelską leżący pod ko-\n"
            "ściołem świętego Ducha nad drogą między miedzami z jednej strony mię-\n"
            "dzy Ogrodem Jackowskiego z drugiej strony winiarni Niewiernego Ber-\n"
            "ka Najki poczynający się od drogi a kończący się do ogródka Kowalczykow-\n"
            "skiego ten Domek y z Ogródkiem Szymon Synkowicz przedał dał daro-\n"
            "wał Ucciwemu Piotrowi Potokowiczowi y Jadwidze de gente Boczkównie\n"
            "małżonkom y ich Sukcessorom za Summę złto Polskich 180 monety y li-\n"
            "czby w Koronie idącej w każdy złto rachując po gr 30 gotowych y rze-\n"
            "telnie odliczonych odebranych pieniędzy nic sobie prawa ani własno-\n"
            "ści ani Sukcessorom swoim niezostawuje ale na kupców swoich y ich Suk-\n"
            "cessorów wlewa y wolnych czyni dopuszczając onym tenże domek y z O-\n"
            "gródkiem ex nunc realnej Urzędownej Intromissyi wolno onym będzie tenże do-\n"
            "mek y z Ogródkiem y ich Sukcessorom przedać dać darować y na swój pożytek\n"
            "jaki będą rozumieli najlepszy obrócić na którą to Intromissyą depu-\n"
            "towani byli Sławetni Panowie Wawrzyniec Pilaszkiewicz Matyjasz Ro-\n"
            "zyński Burmistrzowie Andrzej Sadowski Deputat Mikołaj Okoń\n"
            "Andrzej Zdyb Ławnicy P.K. którzy tenże domek z Ogródkiem przez Jana\n"
            "Ślosarczyka Sługę Miejskiego według Prawa Maydeburskiego po\n"
            "trzykroć obwoławszy pod Zieloną rózgą oddali co iest do Akt zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "128",
        "pagina": "fol. 62r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Jan Kozłowicz [? / Kotowicz] (sławetny, ławnik kraśnicki, sprzedający); "
            "Barbara Kozłowiczowa (żona Jana Kozłowicza); "
            "Izrael Markowic (niewierny, właściciel winiarni na Błoniu); "
            "Wojciech Gąda [? / Gajda] (uczciwy, nabywca); "
            "Regina Zagojczonka (żona Wojciecha Gądy); "
            "Adam Potokowicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Szymon Frankiewicz (sławetny, rajca); "
            "Andrzej Sadowski (sławetny, deputat); "
            "Jakub Zysko (sławetny, ławnik i sprzedający); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja chałupki z dwoma ogródkami na Błoniu",
        "opis_sprawy": "Feria 6ta post Dominicam Palmarum proxima Anno Domini 1729 — sławetny Jan Kozłowicz [? Kotowicz] ławnik kraśnicki i Barbara małżonkowie sprzedają swą własną chałupkę z dwoma ogródkami na Błoniu nad ścieżką na Gęście idącą (do winiarni niewiernego Izraela Markowica) uczciwemu Wojciechowi Gądzie [? Gajdzie] i Reginie Zagojczonce małżonkom za 80 zł polskich (obecni: Adam Potokowicz i Adam Wilczyński burmistrzowie, Szymon Frankiewicz rajca, Andrzej Sadowski deputat, Jakub Zysko ławnik, Jan Ślosarczyk sługa miejski); poniżej początek aktu Jakuba Zyski (dokończenie na fol. 62v).",
        "kwoty_i_podatki": "80 zł polskich (cena chałupki z dwoma ogródkami na Błoniu)",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 6ta post\n"
            "Dominicam Palmarum proxima Anno Domini 1729.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskiemi Ławniczemi Kraśnickiemi\n"
            "Osobiście stanąwszy Sławetny Jan Kozłowicz [?] Ławnik Kraś. y Bar-\n"
            "bara Małżonkowie zdrowi będąc na ciele y umyśle nieprzymuszeni\n"
            "ani żadnym błędem uwiedzeni ale jawnie jaśnie dobrowolnie mał-\n"
            "żonek sam przez się małżonka zaś z przytomnością małżonka swe-\n"
            "go jako opiekuna dożywotniego oboje zeznali y wyraźliwemi słowy\n"
            "wyznali iż oni chałupkę swoją własną y z dwiema Ogródkami\n"
            "leżącą na Błoniu nad ścieżką na Gęście idącą jeden ogródek pod tęże\n"
            "chałupkę od ulicy do ścieżki idącej drugi ogródek kończy się do winia-\n"
            "rni Niewiernego Izraela Markowica z domostwem zaś do gościńca\n"
            "takowych wedle tychże Ogródków leżącej tę chałupkę y z Ogródkami\n"
            "przedawszy przedali dali darowali Ucciwemu Wojciechowi Gądzie [?]\n"
            "y Reginie Zagojczonce Małżonkom y ich Sukcessorom za złto Polskich\n"
            "80 gotowych y rzetelnie odliczonych pieniędzy w każdy złto rachując\n"
            "po gr 30 z których odebranych pieniędzy przedawcy kupców swoich y\n"
            "ich Sukcessorów kwitują y wolnych czynią wolno onym będzie tę chałup-\n"
            "kę y z Ogródkami przedać dać darować y na swój pożytek y ich\n"
            "Sukcessorów jaki będą rozumieli obrócić dopuszczając onym dopu-\n"
            "szczając chałupki y z Ogródkami ex nunc realnej Urzędownej\n"
            "Intromissyi y spokojnej possessyi na którą to Intromissyą kondescendo-\n"
            "wali Sławetni Panowie Adam Potokowicz Adam Wilczyński\n"
            "Burmistrze Szymon Frankiewicz Rajca Andrzej Sadowski Deputat\n"
            "Jakub Zysko Ławnik którzy tę chałupkę z Ogródkami według Prawa\n"
            "Maydeburskiego przez Jana Ślosarczyka po trzykroć obwoławszy\n"
            "pod Zieloną ruzgą oddali co iest do Akt niniejszych zapisano.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami niniejszymi Wójtowskiemi y Ławnicze-\n"
            "mi P.K. personaliter stanąwszy Pan Jakub Zysko\n"
            "Ławnik P.K."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "129",
        "pagina": "fol. 62v",
        "data_rok": "1728-1729",
        "osoby_i_podmioty": (
            "Jakub Zysko (ławnik, sprzedający z fol. 62r); "
            "Agnieszka Troyczakówna (żona Jakuba Zyski); "
            "Kminowie Zafranowscy (sąsiedzi na Piasku); "
            "Bartłomiej Bradkowski [? / Białkowski] (uczciwy, nabywca); "
            "Marianna Bradkowska (żona Bartłomieja); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, deputat); "
            "Wojciech Boyko (strażnik miejski); "
            "Zofia Jardzikówna (Kozina / Wiatrkowa, testatorka); "
            "Stanisław Wiatrek (nieboszczyk, 1. mąż Zofii); "
            "Wojciech Koza (uczciwy, 2. mąż Zofii); "
            "Stanisław Biegaj (uczciwy, świadek na Zarzeczu)"
        ),
        "kategoria": "Rezygnacja sznura łąki na Piasku / Zeznanie dożywotnie Zofii Koziny",
        "opis_sprawy": "Dokończenie z fol. 62r (1729 r.): Jakub Zysko i Agnieszka z domu Troyczakówna sprzedają sznur łąki własnej nazwanej Grzebieniowski na Piasku za rzeką pod tamą (wedle Kminów Zafranowskich) uczciwemu Bartłomiejowi Bradkowskiemu [? Białkowskiemu] i Mariannie małżonkom za 21 zł polskich; poniżej wpis z 23 maja 1728 r. na Przedmieściu Zarzeczu: przy burmistrzach Wawrzyńcu Pilaszkiewiczu i Adamie Wilczyńskim oraz świadkach (Stanisław Biegaj, Szymon Wiatrek, Józef Jardzyk) zeznanie Zofii z Jardzików (1. voto po Stanisławie Wiatrku, 2. voto żony Wojciecha Kozy) (dokończenie na fol. 63r).",
        "kwoty_i_podatki": "21 zł polskich (cena sznura łąki Grzebieniowskiej)",
        "transkrypcja": (
            "Agnieszka de gente Troyczakówna Małżonkowie zdrowi będąc na ciele\n"
            "y umyśle nieprzymuszeni ani żadnym błędem uwiedzeni ale jawnie\n"
            "jaśnie dobrowolnie małżonek sam przez się małżonka zaś z przy-\n"
            "tomnością małżonka swego jako opiekuna dożywotniego oboje je-\n"
            "dnostajnymi głosy zeznali y wyraźliwemi słowy wyznali iż oni\n"
            "sznur łąki swojej własnej nazwanej Grzebieniowski leżącej na Pia-\n"
            "sku za rzeką pod tamą wedle Kminów Zafranowskich ten sznur łąki\n"
            "przedali dali darowali Ucciwemu Bartłomiejowi Bradkowskiemu [?] y\n"
            "Maryannie Małżonkom y ich Sukcessorom za złto Polskich 21 mo-\n"
            "nety y liczby w Koronie idącej w każdy złty rachując po gr 30 goto-\n"
            "wych y rzetelnie odliczonych pieniędzy z których odebranych pie-\n"
            "niędzy przedawcy kupców swoich y ich Sukcessorów kwitują y wol-\n"
            "nych czynią dopuszczając onym ex nunc realnej Urzędownej Intromissyi\n"
            "y spokojnej possessyi na którą to Intromissyą kondescendowali Sławet-\n"
            "ni Panowie Wawrzyniec Pilaszkiewicz Adam Wilczyński Burmistrze\n"
            "Andrzej Sadowski Deputat którzy zeszłszy do pomienionego sznura\n"
            "łąki według prawa maydeburskiego przez Wojciecha Bojka straż-\n"
            "nika miejskiego po trzykroć obwoławszy oddali co iest do Akt zapisano.\n"
            "Działo się w Kraśniku na Przedmie-\n"
            "ściu Zarzeczu d. 23 Maii A. 1728.\n"
            "Na Affektacyą Ucciwej Zofii de gente Jardzikówny\n"
            "a Małżonki priori Voti Nieboszczyka Stanisła-\n"
            "wa Wiatrka, Secundi Vero Voti Małżonki Ucci-\n"
            "wego Wojciecha Kozy byli deputowani z Urzędu\n"
            "Przysięgłego Kraśnickiego Sław. Panowie Wawrzy-\n"
            "niec Pilaszkiewicz, Adam Wilczyński Bur-\n"
            "mistrze Kraśniccy, Ucciwi Stanisław Biegaj,"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "130",
        "pagina": "fol. 63r",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Szymon Wiatrek (świadek na Zarzeczu); "
            "Józef Jardzyk (brat rodzony Zofii Koziny); "
            "Zofia Kozina (z Jardzików, 2. voto żona Wojciecha Kozy); "
            "Wojciech Koza (mąż Zofii); "
            "Maryanna Tuderkówna (sprzedająca kwaterę pola)"
        ),
        "kategoria": "Zeznanie dożywotnie / Zapis dla męża Zofii Koziny",
        "opis_sprawy": "Dokończenie zeznania z 23 maja 1728 r. z fol. 62v przy Szymonie Wiatrku i Józefie Jardzyku: chora Zofia Kozina zeznaje, iż przeżyła z mężem Wojciechem Kozą 7 lat i cały wspólny dorobek oddaje mężowi jako przyjacielowi dożywotniemu (zastrzegając, że brat Józef Jardzyk winien jej jeszcze z Popkowic, gdzie była pominięta); mąż kupił i zapłacił kwaterę pola u Maryanny Tuderkówny za 22 zł; podpis znakiem krzyża: Zofia Kozina X.",
        "kwoty_i_podatki": "22 zł polskich (kwatera pola od Maryanny Tuderkówny)",
        "transkrypcja": (
            "Szymon Wiatrek, Józef Jardzyk przy wyżej\n"
            "pomienionych osobach została Ucciwa Zofia\n"
            "Małżonka Wojciecha Kozy. Lubo będąc słabą\n"
            "na zdrowiu, jednak na umyśle, rozumie y pa-\n"
            "mięci dobrej zeznała y wyraźliwemi słowy wy-\n"
            "znała iż będąc żoną Wojciecha Kozy y\n"
            "przyjacielem dożywotnim Lat Siedm, to cokolwiek\n"
            "Mężowi swemu, nic ani Bratu, ani Siostrze\n"
            "ani swoim przyjacielom nie leguję, takie y nic Od-\n"
            "daję cokolwiek nam Bóg dał y staraniem naszym\n"
            "obojga to oddaję Mężowi swemu jako przy-\n"
            "jacielowi dożywotniemu. Długu żadnego nie winnam\n"
            "nikomu tylko Brat mój rodzony Józef Jardzyk\n"
            "winien mi jeszcze temu lat kilkanaście iesteśmy\n"
            "byli w Popkowicach com mu była pominęła. To do-\n"
            "kąd uchowaj Boże na mnie prędkiego zejścia\n"
            "z tego świata nikomu innemu nie leguję po śmierci\n"
            "mojej tylko mężowi swemu. I to zeznaję z cnotliwe-\n"
            "go dorobku kupił y zapłacił kwaterę pola Mary-\n"
            "annie Tuderkównie za którą dał złotych dwa-\n"
            "dzieścia y dwa oprócz kosztów należytych jako\n"
            "zaś pisać nie umiejąca dla lepszej wagi y wia-\n"
            "ry dając rękę moją własną kładę znak krzyża\n"
            "świętego.\n"
            "Zofia Kozina X"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "131",
        "pagina": "fol. 63v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Zofia Kozina (testatorka); "
            "Stanisław Wiatrek (nieboszczyk, 1. mąż Zofii); "
            "Wojciech Koza (2. mąż Zofii); "
            "Jan Bryczek (wierzyciel za sieczkę); "
            "Jan Tokarczyk (wierzyciel za strój); "
            "Stanisław Kilianek (wierzyciel); "
            "Jakub Słobiejko [? / Słobieyko] (wierzyciel/dłużnik)"
        ),
        "kategoria": "Testament ostatniej woli Zofii Koziny",
        "opis_sprawy": "Pierwsza część testamentu Zofii Koziny z 8 maja 1729 r. (dokończenie na fol. 64r): chora poleca duszę Bogu i ciało do kościoła farnego kraśnickiego; na pogrzeb leguje parę wołów po pierwszym mężu Stanisławie Wiatrku, krowę na obiad; mężowi Wojciechowi Kozie zapisuje chałupę, stodołę i kwaterę roli dożywotnie oraz drugą kwaterę przezeń zapłaconą; wylicza długi: Janowi Bryczkowi za sieczkę 13 zł, Janowi Tokarczykowi za strój 7 zł 12 gr, Stanisławowi Kiliankowi 10 zł, oraz wzmiankuje Jakuba Słobiejkę.",
        "kwoty_i_podatki": "13 zł (Jan Bryczek); 7 zł 12 gr (Jan Tokarczyk); 10 zł (Stanisław Kilianek)",
        "transkrypcja": (
            "Ten testament będąca w ciężkiej słabości jednak słowy\n"
            "wyraźliwemi zeznała y dyktowała przy niżej z Urzędu\n"
            "deputowanych mężach w niżej opisany sposób.\n"
            "Ja niżej na podpisie wyrażona będąc ciężką chorobą\n"
            "złożona za co Panu Bogu memu y za dobrodziejstwa Je-\n"
            "go dziękuję ieżeliby zaś Pan Bóg zabrał mnie z tego\n"
            "świata naprzód Panu Bogu duszę moją oddaję ciało\n"
            "zaś ziemi które aby było w kościele farnym Kraśni-\n"
            "ckim po chrześcijańsku pochowane pokornie upraszam.\n"
            "Dobra zaś moje które mam tak ruchome y nieruchome\n"
            "takową z niemi dyspozycyą czynię, na pogrzeb leguję pa-\n"
            "rę wołów które się zostały po nieboszczyku mężu mo-\n"
            "im Stanisławie Wiatrku. Za duszę moją leguję na\n"
            "obiad krowę jedną. Resztę zaś bydła jako cieląt tego\n"
            "y nie dorosłego zapisuję mężowi swemu chałupę z stodo-\n"
            "łą kwaterę jednej roli zapisuję dożywotnie. Drugą\n"
            "zaś kwaterę roli którą zapłacił mąż mój Wojciech Ko-\n"
            "za to mu wolno będzie z nią co chcieć czynić. Ten\n"
            "zaś sprzęt tak rolny jako y około domu należyty a\n"
            "leguję mężowi swemu. Długów żadnych nie winnam\n"
            "co zaś długi które mam u ludzi ze zwyczajnego zarobku:\n"
            "u Jana Bryczka za sieczkę złotych trzynaście,\n"
            "u Jana Tokarczyka za strój mój złotych siedm\n"
            "groszy dwanaście, u Stanisława Kilianka mam zło-\n"
            "tych dziesięć. U Jakuba Słobiejka [?] zostaje się u mnie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "132",
        "pagina": "fol. 64r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Zofia Kozina (testatorka z fol. 63v); "
            "Józef Jardzyk (brat Zofii, dłużnik); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, deputat); "
            "Andrzej Zdybiowicz (sławetny, ławnik); "
            "Stanisław Kilianek (świadek i płatnik legatu); "
            "Wojciech Koza (mąż Zofii, kwitujący)"
        ),
        "kategoria": "Dokończenie testamentu Zofii Koziny / Kwit pogrzebowy",
        "opis_sprawy": "Dokończenie testamentu Zofii Koziny z 8 maja 1729 r. (dług brata Józefa Jardzyka 31 zł, suma długów 39 zł 12 gr zapisana do Bractwa Różańca NMP; obecni: Wawrzyniec Pilaszkiewicz burmistrz, Andrzej Sadowski deputat, Andrzej Zdybiowicz ławnik, Stanisław Kilianek); poniżej kwit z 30 maja 1729 r., w którym Wojciech Koza kwituje Stanisława Kilianka z odbioru 10 zł legowanych na pogrzeb żony.",
        "kwoty_i_podatki": "31 zł (dług Józefa Jardzyka); 39 zł 12 gr (legat dla Bractwa Różańca); 10 zł (kwit pogrzebowy)",
        "transkrypcja": (
            "którą dałam bratu memu Józefowi Jardzykowi z\n"
            "długiem dawnym com opisała w przeszłym testa-\n"
            "mencie złotych trzydzieści y ieden, co mi jeszcze nie\n"
            "oddał. Ten zaś dług wyżej wyrażony na pomienio-\n"
            "nych osób to iest złotych trzydzieści y gr dziewięć-\n"
            "naście razem po mnie Pan Bóg wprost z tego świata\n"
            "zabierze zapisuję do Bractwa Różańca Najświętszej\n"
            "Matki Boskiej. Na to wszystko com kazała napisać\n"
            "przy obecności Sławetnego Wawrzyńca Pilaszkiewi-\n"
            "cza Burmistrza Kraśn., Andrzeja Sadowskiego D.T.Z.,\n"
            "Andrzeja Zdybiowicza Ławnika, Ucciwego Stani-\n"
            "sława Kilianka jako pisać nie umiejąca kładę swą\n"
            "ręką własną znak krzyża świętego. Datt. na Przed-\n"
            "mieściu Zarzeczu Kraśnickim Dnia Osmego Maia\n"
            "Tysiącznego Siedmsetnego Dwudziestego Dziewiątego Roku.\n"
            "Zofia Kozina X\n"
            "Dnia 30 Maia Roku Ninieyszego 1729 Roku.\n"
            "Ja niżej na podpisie wyrażony daję tym skryptem\n"
            "moim żem odebrał od Ucciwego Stanisława Kilianka\n"
            "legowanych pieniędzy do Bractwa na pogrzeb żony\n"
            "mojej złotych dziesięć z których odebrania kwi-\n"
            "tuję na co jako pisać nie umiem kładę swą ręką\n"
            "własną znak krzyża świętego. Die et Anno ut supra.\n"
            "Wojciech Koza +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "133",
        "pagina": "fol. 64v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Piotr Połczyński [? / Pałczyński] (sługa i plenipotent zamku zamojskiego, sprzedający); "
            "Sebastian Kilian (nieboszczyk, opiekunowany); "
            "Wojciech Wolak (sąsiad na Zarzeczu); "
            "Augustyn Piotrowczyk (uczciwy, nabywca); "
            "Jadwiga Olachówna (żona Augustyna Piotrowczyka); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, deputat)"
        ),
        "kategoria": "Rezygnacja ćwierci roli Kilianowskiej na Zarzeczu",
        "opis_sprawy": "Feria 3tia post Festum Visitationis B.V. Mariae prox. Anno 1729 — Piotr Połczyński [? Pałczyński], sługa i plenipotent zamku zamojskiego oraz opiekun nieboszczyka Sebastiana Kiliana (który ciężko chorował i na leczenie u cyrulika w Lublinie oraz pogrzeb wydano 40 zł), za konsensem ekonoma ordynacji sprzedaje ćwierć roli Kilianowską na Przedmieściu Zarzeczu (koło Wojciecha Wolaka, do granic popkowskich) uczciwemu Augustynowi Piotrowczykowi i Jadwidze Olachównej małżonkom za 40 zł (obecni: Wawrzyniec Pilaszkiewicz i Adam Wilczyński burmistrzowie, Andrzej Sadowski deputat; dokończenie na fol. 65r).",
        "kwoty_i_podatki": "40 zł polskich (koszty leczenia/pogrzebu i cena ćwierci Kilianowskiej)",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 3tia\n"
            "post Festum Visitationis B.V. Mariae prox. Anno 1729.\n"
            "Przed tymże Urzędem obojnym przysięgłym Kraśnickim y Aktami niniey-\n"
            "szemi personaliter stanąwszy Sławetny Piotr Połczyński [?] Sługa Zam-\n"
            "kowy Zamojski Plenipotent y Opiekun Nieboszczyka Sebastiana Kili-\n"
            "anka którego tenże wypłaciwszy się z rzemiosła Szewskiego u-\n"
            "tegoż Piotra Połczyńskiego zostawał prymam za czeladnika tenże\n"
            "Sebastian Kilianek w tymże roku zachorował ciężką chorobą chorował\n"
            "kilkanaście niedziel na którego chorobę wszystek koszt nakładu tudzież\n"
            "na cyrulika leczącego podjął w tej chorobie wykurzyć y na pogrzeb koszt\n"
            "swój łożył Piotr Połczyński jako Testimonium pokazał y Konsens Jaśnie\n"
            "Wielmożnego Pana Dobrodzieja naszego także Konsens Imci Pana Eko-\n"
            "noma Ordynacyi Zamojskiej na ćwierć roli nazwanej Kilianowska\n"
            "należąca temuż Nieboszczykowi Sebastianowi Kiliankowi ta ćwierć roli\n"
            "leży na Przedmieściu Zarzeczu między miedzami z jednej między Kmi-\n"
            "nowego z drugiej między Nowego Wojciecha Wolaka poczyna-\n"
            "jąca się od ściany przedmiejskiej a kończąca się do Granic Popkowskich\n"
            "tę ćwierć roli za konsensem Imci Pana Dobrodzieja także Imci Pana Eko-\n"
            "noma odebrał przez Intromissyą Urzędową według Prawa Maydeburskiego tenże\n"
            "Piotr Połczyński w skryptach swoich których pokazał zakładem złto Czterdzie-\n"
            "ści, tę ćwierć roli pomieniony Piotr Połczyński przedał za koszta swoje Ucciwe-\n"
            "mu Augustynowi Piotrowczykowi y Jadwidze Olachównej małżonkom\n"
            "y ich Sukcessorom za Summę złto Czterdzieści gotowych y rzetelnie odliczonych\n"
            "pieniędzy monety y liczby w Koronie idącej w każdy złty rachując po gr 30 z któ-\n"
            "rych odebranych pieniędzy pomieniony przedawca kupców swoich kwituje y ich\n"
            "Sukcessorów y wolnych czyni wolno onym będzie tę ćwierć roli przedać dać darować\n"
            "y na swój pożytek jaki będą rozumieli obrócić którą ćwierć roli dopuszcza onym real-\n"
            "ney Urzędownej Intromissyi na którą to Intromissyą deputowani byli z Urzędu Sławetni\n"
            "Panowie Wawrzyniec Pilaszkiewicz Adam Wilczyński Burmistrze Andrzej Sadowski D."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "134",
        "pagina": "fol. 65r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Andrzej Zdyb (sławetny, deputat Trybunału Zamojskiego); "
            "Jan Ślosarczyk (sługa miejski); "
            "Samuel Wierzbowski (Wielmożny Imć Pan, Ekonom Generalny Ordynacji Zamojskiej)"
        ),
        "kategoria": "Dokończenie intromisji / Taxminata dziesięciny / Ordynacja czynszu piekarzy",
        "opis_sprawy": "Trzy wpisy z 1729 r.: (1) dokończenie intromisji z fol. 64v (deputat Trybunału Zamojskiego Andrzej Zdyb, przez Jana Ślosarczyka pod zieloną rózgą); (2) Oblata Taxminaty Gruntów Miasta Kraśnika z Przedmieściami względem dziesięciny do Scholasterii Sandomierskiej na rok 1729: Miasto Kraśnik łanów 30 (11 zł), Piaseczna Wola alias Piaski łanów 50 (18 zł 10 gr); (3) Rozporządzenie Ekonoma Generalnego Samuela Wierzbowskiego z 12 listopada 1729 r. w sprawie czynszu piekarzy katolickich i żydowskich (po 12 zł na równi).",
        "kwoty_i_podatki": "11 zł (dziesięcina z 30 łanów Kraśnika); 18 zł 10 gr (dziesięcina z 50 łanów Piasków); 12 zł + 12 zł (czynsz piekarzy katolików i Żydów)",
        "transkrypcja": (
            "Deputat Trybunalski Sędzia Trybunału Zamojskiego którzy zeszłszy\n"
            "do pomienionej ćwierci roli według prawa Maydeburskiego przez Jana Ślo-\n"
            "sarczyka po trzykroć obwoławszy pod zieloną rózgą oddali co iest do Akt zapisano.\n"
            "Oblata Taxminaty Gruntów Miasta Kraśnika z Przedmie-\n"
            "ściami.\n"
            "Taxminata Gruntów Miasta Kraśnika z Przedmieściami\n"
            "względem Dziesięciny do Scholasteryi Sandomierskiej na\n"
            "leżący okres Roku teraźniejszego 1729 zaszła kompo-\n"
            "zycya Miasto Kraśnik Łanów 30 złto 11. Piaseczna Wola\n"
            "alias Piaski Łanów 50 złto 18 gr 10.\n"
            "Ponieważ Piekarzów na Czynsz do Skarbu Pańskiego tak\n"
            "Katolików y Żydów przez Wielmożnego Imci Pana Samuela\n"
            "Wierzbowskiego na ten czas Ekonoma Generalnego Całej Or-\n"
            "dynacyi Zamojskiej.\n"
            "Ponieważ Piekarzów Żydów tak się znajduję dwanaście\n"
            "jako y Katolików dwunastu, więc czynsz Pański aby w pół\n"
            "Katolicy to iest złotych dwanaście, w pół Żydzi drugą dwana-\n"
            "ście złto równo płacili przykazuję. Datt. 12 9bris Roku 1729.\n"
            "Samuel Wierzbowski"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "135",
        "pagina": "fol. 65v",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Zymbel Zymbłowicz (niewierny, strona kompromisu); "
            "Herszek Leybusiowic (niewierny, pozwany o pogorzelstwo)"
        ),
        "kategoria": "Kompromis i kwitacja w sprawie pożaru domostwa żydowskiego",
        "opis_sprawy": "Feria Quinta post Festum Sancti Stanislai Episcopi Proxima 1730 — Zymbel Zymbłowicz ze swymi dwoma synami kwituje niewiernego Herszka Leybusiowica z pretensji o domostwo i spalone rzeczy po kompromisie i inkwizycji żydowskiej pod przysięgą (która wykazała brak winy Herszka za pogorzelstwo); obaj kwitują się pod vadium 100 grzywien z podpisami hebrajskimi.",
        "kwoty_i_podatki": "100 grzywien (vadium umowne)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Consula-\n"
            "ri Jurato Crasnicensi Feria Quinta\n"
            "post Festum Sancti Stanislai Episcopi\n"
            "Proxima 1730 Anno.\n"
            "My niżej na podpisach naszych Zymbel Zymbłowicz y z syna-\n"
            "mi swemi dwiema wyrażeni zeznawamy skryptami naszemi\n"
            "iż my mając pretensyą do Niewiernego Herszka Leybusio-\n"
            "wica ratione domostwa w którym mieszkał tenże Herszek\n"
            "Leybusiowic y o inne pretensye rzeczy spalonych w tymże\n"
            "domostwie. Tedyśmy zdali się na kompromis aby nas\n"
            "jako najlepiej mógł zgodzić od którego kompromissu aby\n"
            "żadna strona nie appellowała. Tenże kompromis wy-\n"
            "słuchawszy stron obydwu tak naszej jako y Herszka\n"
            "Leybusiowica tudzież y z inkwizycyi żydowskich pod\n"
            "przysięgą dobrze wyrozumiawszy, pokazało się na Her-\n"
            "szka Leybusiowica że w tej szkodzie pogorzelstwa\n"
            "nic nie iest winien tylko w innych rzeczach jako to\n"
            "w skrzyni mojej którą miałem w tymże domostwie z towa-\n"
            "rem rzeczami. Item miałem Dwoiste Dziesięcioro przykazania\n"
            "Bożego za które tomy y za Dziesięcioro Boże przykazanie\n"
            "stało nam się zadosyć od Herszka Leybusiowica do\n"
            "którego żadnej pretensyi nie mamy y nasi sukcessorowie\n"
            "mieć nie powinni. Którego Herszka wiecznemi czasy kwi-\n"
            "tujemy. Ta kwitacya ma mieć takowy valor aby już\n"
            "wiecznemi czasy nie była ponowiona y w żadnym są-\n"
            "dzie nie kassowana Sub Vadio Sta Grzywien per\n"
            "medium parti et Judicio na pro meliori fide ręka-\n"
            "mi własnemi podpisujemy się Quod Actis praesentibus Connotatum.\n"
            "[podpisy hebrajskie]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "136",
        "pagina": "fol. 66r",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Berek Moskowicz (niewierny, sprzedający); "
            "Rochla Faywłówna (niewierna, żona Berka Moskowicza); "
            "Moszek Abrahamowicz (niewierny, zięć, nabywca); "
            "Frajda Berkowiczówna (niewierna, córka Berka, żona Moszka)"
        ),
        "kategoria": "Rezygnacja domu żydowskiego z pustym placem",
        "opis_sprawy": "Feria Secunda ante Festum Ascensionis Christi Proxima 1730 — niewierni Berek Moskowicz i Rochla Faywłówna małżonkowie sprzedają swój własny dom po rodzicach spadły niewiernemu Moszkowi Abrahamowiczowi zięciowi swemu i Frajdzie córce swojej za 400 zł polskich wraz z pustym placem (dokończenie na fol. 66v).",
        "kwoty_i_podatki": "400 zł polskich (cena domu żydowskiego z placem)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Con-\n"
            "sulari Jurato Crasnicensi Feria Se-\n"
            "cunda ante Festum Ascensionis\n"
            "Christi Proxima Millesimo Septin-\n"
            "gentesimo Trigesimo Anno.\n"
            "Przed tymże Urzędem przysięgłym Kraśnickim personaliter stanąwszy\n"
            "Niewierny Berek Moskowicz y Rochla Faywłówna\n"
            "Małżonkowie zdrowi będąc na ciele y umyśle nie\n"
            "przymuszeni ani żadnym błędem uwiedzeni ale\n"
            "jawnie jaśnie y dobrowolnie sam przez się zeznał\n"
            "y wyznał przy bytności swojej małżonki iż oni\n"
            "swój własny dom naturalnym sposobem po rodzi-\n"
            "cach swoich spadły żadnym długiem nie one-\n"
            "rowany przedali Niewiernemu Moszkowi Abraha-\n"
            "mowiczowi zięciowi swemu y Frajdzie córce swej za\n"
            "summę złotych czterysta do którego domu plac\n"
            "pusty iest ale jako iego meta tegoż placu\n"
            "iest zaznaczona czasy dawnemi. Ciż pomienieni\n"
            "małżonkowie dali darowali y wiecznemi czasy\n"
            "rezygnowali nic sobie prawa ani własności\n"
            "nie zostawując ale na pomienionych kupców\n"
            "swoich wlewając którym wolno będzie dać\n"
            "darować przedać y na swój pożytek iakowy"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "137",
        "pagina": "fol. 66v",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Adam Wilczyński (sławetny, burmistrz); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, deputat Trybunału Zamojskiego); "
            "Wojciech Boyko (opatrzny, sługa miejski); "
            "Abraham Ickowic (niewierny, złotnik kraśnicki); "
            "Majer (niewierny, sąsiad przy Rynku); "
            "Ubaldowski (sąsiad przy Rynku)"
        ),
        "kategoria": "Dokończenie intromisji / Konsens ordynata i pomiar placu Chylińskiego",
        "opis_sprawy": "Dokończenie intromisji domu Berka Moskowicza z fol. 66r (obecni: Adam Wilczyński, Wawrzyniec Pilaszkiewicz, Andrzej Sadowski, przez Wojciecha Bojka); następnie Feria Tertia post Festum Sanctorum Philippi et Jacobi 1730 — okazanie konsensu Ordynata Zamoyskiego z 22 kwietnia 1730 r. na wymierzenie po pożarze placu Chylińskiego dla niewiernego Abrahama Ickowica złotnika kraśnickiego (36 łokci długości od Rynku do muru, 24 łokcie szerokości między placem Majera a Ubaldowskiego; dokończenie na fol. 67r).",
        "kwoty_i_podatki": "Wymiary placu: 36 x 24 łokci",
        "transkrypcja": (
            "obrócić dopuszczając Im ex nunc realnej y spokojnej\n"
            "Urzędownej Intromissyi na której byli Sławetni\n"
            "Panowie Adam Wilczyński Wawrzyniec Pila-\n"
            "szkiewicz Burmistrze Andrzej Sadowski Depu-\n"
            "tat Trybunału Zamoyskiego który Dom\n"
            "przez Opatrznego Wojciecha Bojka według pra-\n"
            "wa Maydeburskiego po trzykroć obwoławszy pod Zie-\n"
            "loną rózgą oddali co iest do Akt niniejszych\n"
            "zapisano y wydano.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cra-\n"
            "snicensi Feria Tertia post Festum Sancto-\n"
            "rum Philippi et Jacobi Apostolorum\n"
            "Proxima 1730 Anno.\n"
            "Przed tymże Urzędem obojnym przysięgłym Kraśnickim personaliter\n"
            "stanąwszy pokazał konsens Jaśnie Wielmożnego Pana Pana\n"
            "y Dziedzica Dóbr Ordynacyi Zamoyskiej sub data\n"
            "22 Aprilis 1730 aby miał wymierzony tenże po-\n"
            "siadacz konsensu niniejszego nazwany Niewierny Abra-\n"
            "ham Ickowic złotnik Kraśnicki na plac nazwany\n"
            "Chyliński któremu według konsensu y skryptu Pan-\n"
            "skiego Urząd obojny przysięgły Kraśnicki ten plac\n"
            "wymierzył y nadał którego placu wzdłuż łokci trzy-\n"
            "dzieści sześć od publicznej drogi z Rynku idącej aż do\n"
            "Muru ale nie do samego bo powinna być droga mię-\n"
            "dzy tym placem wszerz łokci dwadzieścia y cztery z jed-\n"
            "nej strony placu pustego dla Majera z drugiej strony pustego placu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "138",
        "pagina": "fol. 67r",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Ubaldowski (sąsiad przy Rynku); "
            "Freyduśka Judkowiczowa (niewierna, wdowa po Judku Abramowiczu); "
            "Judek Abramowicz (nieboszczyk); "
            "Chaja Judkowiczówna (niewierna, wdowa po Jozefie Lewkowiczu); "
            "Jozef Lewkowicz (nieboszczyk); "
            "Jankiel Berkowicz Boguszowic (niewierny, nabywca); "
            "Zyśmanowa (niewierna, współnabywczyni)"
        ),
        "kategoria": "Dokończenie pomiaru placu / Ustąpienie wdów żydowskich z placu po pożarze",
        "opis_sprawy": "Dokończenie pomiaru placu Chylińskiego z fol. 66v (przy placu Ubaldowskiego w budynek 17 łokci, dla widoku 7 łokci); poniżej Feria 4ta in Vigilia Sanctorum Petri et Pauli Apostolorum 1730 — niewierne wdowy Freyduśka po Judku Abramowiczu (z córką) i Chaja Judkowiczówna po Jozefie Lewkowiczu ustępują z placu po spaleniu na rzecz niewiernego Jankla Berkowicza Boguszowica i Zyśmanowej z proklamacją w Ratuszu i w synagodze, opatrzone podpisami hebrajskimi.",
        "kwoty_i_podatki": "17 łokci i 7 łokci (wymiary przy placu Ubaldowskiego)",
        "transkrypcja": (
            "Ubaldowskiego którego w budynku iest łokci siedmnaście\n"
            "a dla widoku od Ubaldowskiego placu zostawił sobie\n"
            "łokci siedm.\n"
            "Actum Crasnicy Coram Officio Consu-\n"
            "lari Jurato Crasnicensi Feria 4ta\n"
            "in ipsa Vigilia Sanctorum Petri et Pau-\n"
            "li Apostolorum Proxima 1730 Ano.\n"
            "Przed tenże Urząd personaliter veniens Niewierna Freyduśka\n"
            "wdowa po mężu swym Judku Abramowiczu\n"
            "z córką y Chaja Judkowiczówna także wdowa po\n"
            "mężu swoim Jozefie Lewkowiczu której\n"
            "będąc sani mente et corpore wszystkie prawa pomiecha-\n"
            "wszy tak sądy kommissarskie zamkowe jako y inne\n"
            "prawa y sądy sami nie będąc przymuszeni ani\n"
            "żadnym błędem uwiedzeni jawnie jaśnie y dobrowol-\n"
            "nie zeznali y wyraźliwemi słowy wyznali iż one jest\n"
            "wyżej pomienione żydówki przy tymże wyżej wyrażonym\n"
            "Urzędzie przysięgłym kraśnickim recess uczyniły co\n"
            "się tyczy placu spalonego sobie prawa ani własności nie\n"
            "zostawując Niewiernemu Janklowi Berkowicowi Bogu-\n"
            "szowicowi ex gente Terasowskiemu y Zyśmanowej y ich\n"
            "Sukcessorom z rezygnacyą uczyniwszy Urzędową dają\n"
            "darują y wiecznemi czasy rezygnują dopuszczając\n"
            "Im na to miejsce jako w Ratuszu tak\n"
            "y w Białogłowskiej Szkole tamże proklamacyi. Też\n"
            "aci tak się wymieni dopuścili już do wolnej rezy-\n"
            "gnacyi na co jako pisać nie umiejące\n"
            "kładą się swą ręką własną...\n"
            "[podpisy hebrajskie]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "139",
        "pagina": "fol. 67v",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Franciszek Tokarzewski (Wielmożny Imć Pan, kapitan dragonii polowej, dzierżawca wilkołaski); "
            "Andrzej Sadowski (sławetny, deputat Trybunału Zamojskiego); "
            "Franciszek Wiernycki (uczciwy, kotlarz mieszczanin kraśnicki)"
        ),
        "kategoria": "Waga kotła piwnego i baniek gorzałczanych z klucza wilkołaskiego",
        "opis_sprawy": "Feria 6ta post Festum Visitationis Beatissimae Virginis Mariae 1730 — za dzierżawy Franciszka Tokarzewskiego kapitana dragonii polowej z klucza wilkołaskiego przywieziono do wagi przy deputacie Andrzeju Sadowskim i kotlarzu Franciszku Wiernyckim kocioł piwny z dwiema obręczami (85 f.), trzy banie (89 f.) oraz trzy czapki i 9 rur z cyną (47 f.); odtrącono na żelazo, brud i cynę kolejno 15 f., 7 f. i 14 f.",
        "kwoty_i_podatki": "Waga miedzi: 85 f. (kocioł), 89 f. (3 banie), 47 f. (czapki i rury); odtrącenia: 15 f., 7 f., 14 f.",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Con-\n"
            "sulari Feria 6ta post Festum Visi-\n"
            "tationis Beatissimae Virginis Mariae\n"
            "1730.\n"
            "Za Dzierżawy Wielmożnego Imci Pana Franciszka\n"
            "Tokarzewskiego Kapitana Dragonii Polowej JW\n"
            "Imci Pana Ordynata Zamoyskiego Łowczego Wielkiego\n"
            "Koronnego z klucza Wilkołaskiego przywieziono\n"
            "kocioł piwny y banie trzy z czapkami y rurami\n"
            "do wagi przy której wadze był z Urzędu\n"
            "Deputowany Andrzej Sadowski Deputat\n"
            "T.Z. y Ucciwy Franciszek Wiernycki kotlarz\n"
            "Mieszczanin Kraśnicki.\n"
            "Naprzód kocioł piwny ważył y z obręczą\n"
            "y z brudem funtów N° 85.\n"
            "Bań trzy ważyły y z brudem funtów 89 (N° 3)\n"
            "Czapek trzy y rur N° 9 ważyły\n"
            "y z cyną funtów N° 47 (N° 3)\n"
            "Na żelazo y na brud odtrąca się funtów N° 15.\n"
            "Na brud na trzech garncach odtrąca się\n"
            "funtów N° siedm.\n"
            "Na brud y na cynę na czapkach odtrąca się\n"
            "funtów N° 14."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "140",
        "pagina": "fol. 68r",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Wigdor Markowic (niewierny, ojciec Sary); "
            "Eliasz Horennik (niewierny, poprzedni właściciel); "
            "Pinkwas Dawidowicz (niewierny, sąsiad); "
            "Berek Chajka (niewierny, brat Wigdora, sąsiad); "
            "Sara Markowicówna (niewierna, córka Wigdora)"
        ),
        "kategoria": "Oblata zapisu hebrajskiego przekazania placu po pożarze",
        "opis_sprawy": "Dzień średni przed Przemienieniem Pańskim 1730 — oblata tłumaczonego z hebrajskiego na polski zapisu z ksiąg żydowskich pod datą 17 marca 1730 r., w którym niewierny Wigdor Markowic zeznaje, iż kupione przed kilkudziesięciu laty od Eliasza Horennika domostwo (między Pinkwasem Dawidowiczem a bratem Berkiem Chajką) spłonęło, a ponieważ córka jego Sara wyłożyła niegdyś sumę na jego zapłatę i nadal je utrzymuje, oddaje jej cały plac pod budowę (dokończenie na fol. 68v).",
        "kwoty_i_podatki": "Brak (przekazanie placu za wyłożoną sumę na domostwo)",
        "transkrypcja": (
            "Działo się w Kraśniku przed Urzędem Burmistrzowskim\n"
            "Przysięgłym Kraśnickim w Dzień Średni przed\n"
            "Świętem Przemienienia Pańskiego Tysiącznego\n"
            "Siedmsetnego Trzydziestego Roku.\n"
            "Kopia Zapisu z Ksiąg Żydowskich wyjętego przetłumaczo-\n"
            "nego z Hebrajskiego na Polski y oblatowanego w Księgach\n"
            "Mieyskich który Zapis uczyniony iest pod datą 17 Mar-\n"
            "tii 1730 Roku.\n"
            "Osobiście stanąwszy Niewierny Wigdor Markowicz zdrowy\n"
            "będąc na Ciele y Umyśle nieprzymuszony ani żadnym błę-\n"
            "dem uwiedziony jaśnie jawnie y dobrowolnie zeznał temi\n"
            "słowy żem na ten czas kiedym kupił domostwo moje temu\n"
            "lat kilkadziesiąt od Eliasza Horennika leżące między\n"
            "miedzami z jednej strony Pinkwasa Dawidowicza z drugiej\n"
            "Berka Chajki brata mego na ów czas nie stać mnie było\n"
            "na to abym go zapłacił toż domostwo dała tedy córka ma-\n"
            "ła Sara tę summę a według rachunku rzetelnego należa-\n"
            "ła by się tej summy wielka a z miłości swojej dała mnie\n"
            "mieszkać w tymże domu y zażywać jako to szynkami y innemi\n"
            "handlami profitować przez wszystkie lata. Teraz że to domo-\n"
            "stwo pogorzało jeszcze bardziej nie mam jej tak wielkiej sum-\n"
            "my czym płacić więc daję ten plac wszystek za summę jej\n"
            "należącą y wolno córce mojej Sarze czynić z tym placem we-\n"
            "dług jej woli y upodobania budować się na nim dać daro-\n"
            "wać y na swój pożytek jako najlepszy obrócić tak ona sama\n"
            "jako też Sukcessorowie jej albo jej Plenipotent y już ża-\n"
            "den na świecie żadnej pretensyi nie ma do placu tego nie\n"
            "zostawuję..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "141",
        "pagina": "fol. 68v",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Wigdor Markowic (niewierny, z fol. 68r)"
        ),
        "kategoria": "Dokończenie oblaty zapisu żydowskiego",
        "opis_sprawy": "Dokończenie oblatowanego zapisu Wigdora Markowica z fol. 68r („sobie samemu ani własności ani swoim Sukcessorom nie zostawuję... podpisuję”, podpis hebrajski); pozostała część strony pusta.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "sobie samemu ani własności ani swoim Sukcessorom nie zostawuję ani Pleni-\n"
            "potentowi swemu na co się swoją ręką własną podpisuję. Co iest do\n"
            "Akt Niniejszych zapisano.\n"
            "[podpis hebrajski]\n"
            "[Pozostała część karty pusta]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "142",
        "pagina": "fol. 69r",
        "data_rok": "1730",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz (Laurentius Pilaszkiewicz, sławetny, wójt przysięgły); "
            "Szymon Frankiewicz (Simon Frankiewicz, konsul i cechmistrz krawiecki); "
            "Adam Wilczyński (Adamus Wilczyński, konsul); "
            "Benedykt Strzałkowski (Benedictus Strzałkowski, konsul); "
            "Szymon Marszałek (Simon Marszałek, konsul); "
            "Andrzej Zdyb (Andreas Zdyb, cechmistrz kuśnierski); "
            "Michał Grymuza (Michael Grymuza, cechmistrz szewski); "
            "Grzegorz Rycerz (Gregorio Rycerz [? / Ryczerz], cechmistrz kowalski); "
            "Jan Morel (Joannes Morel [? / Nowel], cechmistrz tkacki); "
            "Jan Czelej (wójt na Przedmieściu Piasku)"
        ),
        "kategoria": "Elekcja uroczysta magistratu, cechmistrzów i wójtów",
        "opis_sprawy": "In Nomine Domini Amen. Electio Solennis Laudabilis Feria Tertia ante Festum Sancti Andreae Apostoli 1730 — uroczysta elekcja władz miejskich Kraśnika: wójt Wawrzyniec Pilaszkiewicz, konsulowie (Szymon Frankiewicz, Adam Wilczyński, Benedykt Strzałkowski, Szymon Marszałek), cechmistrzowie (kuśnierzy Andrzej Zdyb, szewców Michał Grymuza, krawców Szymon Frankiewicz, kowali Grzegorz Rycerz, tkaczy Jan Morel [? Nowel]) oraz wójt przedmiejski na Piasku Jan Czelej.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "In Nomine Domini Amen\n"
            "ELECTIO SOLEN-\n"
            "NIS ET LAUDABILIS\n"
            "Coram Actis et Officio Composito\n"
            "Jurato Crasnicensi Jurato Crasnicensi\n"
            "Feria Tertia ante Festum Sancti Andreae\n"
            "Apostoli Tysiącznego Siedmsetnego Trzydzie-\n"
            "stego Roku.\n"
            "Praesentibus Famatis Laurentio Pilaszkiewicz\n"
            "Advocato Jurato Crasnicensi, Simone Fran-\n"
            "kiewicz, Adamo Wilczyński, Benedicto\n"
            "Strzałkowski, Simone Marszałek Consulibus.\n"
            "Archimagistri seu CechMagistri:\n"
            "Pellionum Famatus Andreas Zdyb.\n"
            "Sutorum Michael Grymuza.\n"
            "Sartorum Simon Frankiewicz Consul.\n"
            "Fabrorum Gregorio Ryczerz.\n"
            "Textorum Joannes Morel.\n"
            "Wójtowie Przedmiejscy:\n"
            "Na Przedmieściu Piasku Jan Czeley."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "143",
        "pagina": "fol. 69v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Tomchowa Jaskiówna (niewierna, wdowa, dłużniczka); "
            "Oszyja Moszkowic (niewierny, wierzyciel); "
            "Majer Moszkowic (niewierny, zięć/krewny)"
        ),
        "kategoria": "Zobowiązanie długu żydowskiego na dwie raty (290 zł)",
        "opis_sprawy": "Feria 2da ante Festum Sancti Mathiae Apostoli 1731 — niewierna Tomchowa Jaskiówna wdowa w obecności Oszyi Moszkowica i Majera Moszkowica zeznaje dług według karty z 17 grudnia 1729 r. w wysokości 290 zł polskich i zobowiązuje się spłacić go z prowizją w dwóch ratach po 145 zł (15 lipca 1731 i 15 stycznia 1732) pod zabezpieczeniem swego domostwa (dokończenie na fol. 70r).",
        "kwoty_i_podatki": "290 zł polskich (dług główny z 17 XII 1729); dwie raty po 145 zł + prowizja",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Compo-\n"
            "sito Jurato Crasnicensi Feria 2da an-\n"
            "te Festum Sancti Mathiae Apostoli 1731.\n"
            "Przed tenże Urząd personaliter stanąwszy Niewier-\n"
            "na Tomchowa Jaskiówna wdowa z Niewiernemi Oszyją\n"
            "Moszkowicem y Majerem Moszkowicem zięciem swoim\n"
            "zdrowa będąc na Ciele y Umyśle nieprzy-\n"
            "muszona ani żadnym błędem uwiedziona ale jaśnie\n"
            "jawnie y dobrowolnie zeznała y wyraźliwemi słowy wy-\n"
            "znała iż ona będąc winna Oszyi Moszkowicowi we-\n"
            "dług karty y obrania od niej danego złotych Pol-\n"
            "skich Dwieście Dziewięćdziesiąt która karta była\n"
            "pisana dnia 17 Xbris Roku 1729 y obligowała\n"
            "się płacić prowizyą od pomienionej summy którą sum-\n"
            "mę z prowizyą od daty dzisiejszej zapisuję na swym\n"
            "domostwie która summa ma być zapłacona na\n"
            "dwie raty to iest złotych sto czterdzieści y pięć\n"
            "summy pryncypalnej z prowizyą dawną y teraźniej-\n"
            "szą to iest na dzień 15 Julii Roku Ninieysze-\n"
            "go, drugą zaś ratę na dzień 15 Januarii w Ro-\n"
            "ku 1732 takową summę drugą złto N° 145\n"
            "także z prowizyą dawną y teraźniejszą Inquan-\n"
            "tum bym zaś obron Boże na mnie jakiego ra-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "144",
        "pagina": "fol. 70r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Tomchowa Jaskiówna (niewierna, z fol. 69v); "
            "Oszyja Moszkowic (niewierny, z fol. 69v); "
            "Benedykt Strzałkowski (sławetny, burmistrz kraśnicki); "
            "Jan Czelej (uczciwy, wójt na Piasku); "
            "Michał Żminda (nieboszczyk); "
            "Lachman Słomowic (niewierny, wierzyciel z dekretu)"
        ),
        "kategoria": "Dokończenie zobowiązania / Cesja karty zastawnej na niwce Szafrankowskiej",
        "opis_sprawy": "Dokończenie zobowiązania Tomchowej Jaskiówny wobec Oszyi Moszkowica z fol. 69v; następnie Feria Quarta ante Dominicam Palmarum Proxa 1731 — sławetny Benedykt Strzałkowski burmistrz kraśnicki zeznaje i oddaje zastawną kartę od nieboszczyka Michała Żmindy z 24 maja 1721 r. na 32 zł 15 gr (na niwce Szafrankowskiej) uczciwemu Janowi Czelejowi wójtowi na Piasku, który ma na tejże niwce własny dług 15 zł oraz spłacił według dekretu Lachmanowi Słomowiczowi 26 zł (łącznie 73 zł 15 gr; dokończenie na fol. 70v).",
        "kwoty_i_podatki": "32 zł 15 gr (karta Żmindy) + 15 zł (dług Czeleja) + 26 zł (spłata Lachmanowi Słomowiczowi) = 73 zł 15 gr",
        "transkrypcja": (
            "tusza nie wypłaciła bym to mnie wolno będzie po-\n"
            "mienionemu Oszyi grabić tak w ruchomych rzeczach\n"
            "jako y nieruchomych albo do Domostwa Intromissyą\n"
            "wziąć y puścić komu się będzie podobało aby sum-\n"
            "ma pomieniona y z prowizyą która się będzie na\n"
            "ten czas podobała należała. Tę zaś obligacyą u-\n"
            "czyniłam żem miała wyżej pomienioną summę y\n"
            "z prowizyą oddać w Roku 1730. Co iest do Akt\n"
            "Ninieyszych zapisano.\n"
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria Quarta an-\n"
            "te Dominicam Palmarum Proxa 1731.\n"
            "Przy tymże Urzędzie Sławetny Benedykt Strzałko-\n"
            "wski Burmistrz Kraśnicki słowy wyraźliwemi zeznał\n"
            "y wyznał zastawną kartę własną oddał Ucciwemu\n"
            "Janowi Czelejowi Wójtowi na ten czas w Piasku któ-\n"
            "rą miał od Nieboszczyka Michała Żmindy pod da-\n"
            "tą Dnia 24 Maia Roku 1721 na Złotych Pol-\n"
            "skich Trzydzieści y dwa gr Pietnaście w której summie\n"
            "puścił Nieboszczyk Michał Żminda pomienionemu\n"
            "Panu Strzałkowskiemu w Niwce Szafrankowskiej\n"
            "staje roli poczynającej się od rowu aż do Gurdki.\n"
            "Tenże zaś pomieniony Jan Czeley mając także na\n"
            "tej Niwce dług jako karta od nieboszczyka iest iemu da-\n"
            "na tudzież co zapłacił według Dekretu Lachma-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "145",
        "pagina": "fol. 70v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Jan Czelej (uczciwy, z fol. 70r); "
            "Benedykt Strzałkowski (sławetny, z fol. 70r); "
            "Lachman Słomowic (niewierny, z fol. 70r); "
            "Marcin Panek (uczciwy, sprzedający); "
            "Agnieszka Kłopotówna (żona Marcina Panka); "
            "Stanisław Zielianek (uczciwy, świadek targu)"
        ),
        "kategoria": "Dokończenie cesji zastawnej / Rezygnacja chałupy ze stodołą i ogródkiem",
        "opis_sprawy": "Dokończenie rozliczenia Jana Czeleja i Benedykta Strzałkowskiego z fol. 70r (łącznie 73 zł 15 gr na niwce Szafrankowskiej z obowiązkiem płacenia podatków miejskich i skarbowych); następnie Die Sabbathi in Vigilia Assumptionis B. Virginis Mariae Prox. 1731 — uczciwy Marcin Panek z żoną Agnieszką Kłopotówną sprzedają przy Stanisławie Zielianku chałupę ze stodołą i ogródkiem za 34 zł oprócz litkupu (dokończenie na fol. 71r).",
        "kwoty_i_podatki": "32 zł 15 gr + 15 zł + 26 zł = 73 zł 15 gr (suma na niwce); 34 zł (cena chałupy ze stodołą)",
        "transkrypcja": (
            "nowi Słomowiczowi na co ma kwit od niego ręką jego pod-\n"
            "pisany. Co uczyni summy naprzód którą przejmuje Jan\n"
            "Czelej u Pana Strzałkowskiego złotych N° 32 gr 15.\n"
            "Tenże swego długu ma u Nieboszczyka złotych N° 15.\n"
            "Tenże Jan Czelej oddał Dekretowi zadosyć czyniąc\n"
            "Lachmanowi Słomowiczowi złotych N° 26. Wszystkę sum-\n"
            "mę zkomputowawszy uczyni złotych Siedmdziesiąt y trzy\n"
            "gr Pietnaście w której summie mocen będzie zażywać\n"
            "tej Niwki Szafrankowskiej do rąk póki Jego sum-\n"
            "ma oddana nie będzie wszelkie podatki miejskie\n"
            "z tej Niwki płacić powinien tudzież y skarbowe. Quod Actis\n"
            "Praesentibus Connotatum.\n"
            "Actum Crasnicy Coram Officio Compo-\n"
            "sito Jurato Crasnicensi Die Sabbathi in\n"
            "Vigilia Assumptionis B. Virginis Mariae Proxa 1731.\n"
            "Przed tymże Urzędem Obojnym przysięgłym Kraśnickim\n"
            "y Aktami Niniejszymi będąc z dawnych czasów w\n"
            "ciężkiej niewoli nawiedzony Ucciwy Marcin Panek tu\n"
            "staje z Małżonką swoją Agnieszką Kłopotówną z przytomnością małżonka\n"
            "swego jako Opiekuna swego dożywotniego przeda-\n"
            "li y targ uczynili naprzód przy Ucciwym Stanisławie\n"
            "Zielianku y innych ludziach którzy między sobą targ\n"
            "uczynili za złotych N° 34 okrom kosztów innych\n"
            "urzędowych y litkupu jako zwyczaj anno bywał co\n"
            "uczyni toż kupno tej chałupki y duszę zdobycz włas-\n"
            "nej równym sposobem po podgieraniu z stodołą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "146",
        "pagina": "fol. 71r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Marcin Panek (sprzedający, z fol. 70v); "
            "Agnieszka Kłopotówna (żona Marcina Panka); "
            "Leybus Ayzykowicz (niewierny, właściciel winiarni); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Andrzej Zdybiowicz (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, woźny miejski); "
            "Wawrzyniec Jeś (uczciwy, z Wielkich Łazów?)"
        ),
        "kategoria": "Dokończenie rezygnacji chałupy / Sprawa ćwierci Jesiowskiej",
        "opis_sprawy": "Dokończenie sprzedaży chałupy ze stodołą i ogródkiem przez Marcina Panka i Agnieszkę Kłopotównę za 34 zł (leżących wedle drogi ku Zaklikowu za winiarnią Leybusia Ayzykowicza; obecni: Szymon Marszałek burmistrz, Andrzej Zdybiowicz ławnik, Andrzej Sadowski pisarz, przez Jana Ślosarczyka woźnego); poniżej Feria 4ta ante Festum Sanctae Margarithae Virginis et Martiris proxima 1731 — uczciwy Wawrzyniec Jeś staje przed sądem w sprawie ćwierci pola Jesiowskiej (dokończenie na fol. 71v).",
        "kwoty_i_podatki": "34 zł polskich (dokończenie poprzedniej transakcji)",
        "transkrypcja": (
            "y ogródkiem złotych sto monety y liczby w ten\n"
            "nie idący w każdy złoty rachując po gr N° 30\n"
            "pomienieni Małżonkowie nic sobie prawa niezosta-\n"
            "wują ani własności ani swym Sukcessorom\n"
            "ale na pomienioną kupczynię y jej Sukcessorów\n"
            "wlewają dali darowali y wiecznemi czasy rezygno-\n"
            "wali dając darując y rezygnując wolno będzie jako\n"
            "najlepszy swój pożytek obrócić pomienionej kupczy-\n"
            "ni y jej Sukcessorom do której chałupki stodoł-\n"
            "ki y ogródka leżącego wedle drogi ku Zaklikowu\n"
            "idącej za winiarnią Leybusia Ayzykowicza byli\n"
            "z Urzędu deputowani Sławetni Panowie Szymon\n"
            "Marszałek B.K. Andrzej Zdybiowicz Ławnik\n"
            "Andrzej Sadowski Pisarz którzy według Prawa\n"
            "Maydeburskiego po trzykroć obwoławszy przez o-\n"
            "patrznego Jana Ślosarczyka Woźnego Miejskiego\n"
            "pod Zieloną rózgą oddali. Co iest do Akt Ni-\n"
            "nieyszych zapisano.\n"
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 4ta ante Festum\n"
            "Sanctae Margarithae Virginis et Martiris proxa 1731 Ano.\n"
            "Przed tenże Urząd Obojny przysięgły Kraśnicki z Wiel-\n"
            "kich Łazów [?] przyszedłszy Ucciwy Wawrzyniec Jeś który\n"
            "trzymając ćwierć pola przez lat kilkadziesiąt Jesiowską\n"
            "nazwaną podczas Inkwizycyi ciężkich krzywdy opłacał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "147",
        "pagina": "fol. 71v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Wawrzyniec Jeś (uczciwy, z fol. 71r); "
            "Jan Tkaczyk (nieboszczyk); "
            "Marcin Rymarczyk (nieboszczyk, zastawnik łąki); "
            "Szymon Rymarczyk (wnuk Marcina Rymarczyka)"
        ),
        "kategoria": "Dekret w sprawie łąki pod ćwiercią Jesiowską i długu Rymarczyków",
        "opis_sprawy": "Dokończenie sprawy Wawrzyńca Jesia (fol. 71r): nieboszczyk Jan Tkaczyk zastawił łąkę należącą do ćwierci Jesiowskiej oraz drugą pod ćwiercią Tkaczykowską nieboszczykowi Marcinowi Rymarczykowi w sumie 50 zł; sąd nakazuje, aby Wawrzyniec Jeś oddał Szymonowi Rymarczykowi (wnukowi Marcina) tylko 16 zł (ponieważ przez lata opłacał czynsze i osyp owsa zamiast Tkaczyka) i przysądza mu wieczne używanie tej łąki (dokończenie na fol. 72r).",
        "kwoty_i_podatki": "50 zł (dawny zastaw); 16 zł (zasądzona spłata dla Szymona Rymarczyka); 4 gr czynszu i półkorce owsa",
        "transkrypcja": (
            "a łąki pod tę ćwierć pola nie mając która łąka do tego\n"
            "gruntu przyległa iest y pod tęż ćwierć antiquitas należa-\n"
            "ła tylko nie wiedząc jakim sposobem otrzymał tęże łąkę\n"
            "Nieboszczyk Jan Tkaczyk a potem tenże tę łąkę y drugą\n"
            "łąkę pod ćwiercią Tkaczykowską leżącą zastawił Nieboszczy-\n"
            "kowi Marcinowi Rymarczykowi w summie złotych Pięć-\n"
            "dziesiąt co w tym pomieniony Wawrzyniec Jeś wielką\n"
            "krzywdę mając że ćwierć pola trzymawszy bez łąki jako\n"
            "ciało bez duszy. Sąd nasz Obojny przysięgły Kraśnicki\n"
            "zważywszy sprawę tegoż Wawrzyńca Jesia uważając tak\n"
            "dawne tak y teraźniejsze podatki nakazaliśmy aby pomie-\n"
            "niony Wawrzyniec Jeś oddał Szymonowi Rymarczyko-\n"
            "wi wnukowi Nieboszczyka Marcina Rymarczyka tylko\n"
            "złotych N° 16 a to z tej racyi że przez te lata tak da-\n"
            "wne które opłacał pomieniony Jeś należało było tak\n"
            "Janowi Tkaczykowi jako Marcinowi Rymarzowi Nieboszczy-\n"
            "kom aby co rok przysypowali do osypu owsa półkorce\n"
            "y po groszy N° 4 do czynszu powinni się byli przykładać\n"
            "a przez ten wszystek czas y lata nic nie dawano tylko\n"
            "pomieniony Jeś musiał wszystko opłacać który za to mocen\n"
            "będzie tej łąki zażywać y jego sukcessorowie czasy wiecznemi\n"
            "gdyż niepodobna aby tamte przysypowanie owsa y opłacanie\n"
            "do czynszów za tak wiele lat mieli oddać pomienionemu\n"
            "Jesiowi. Toż my w tym Jesiowi prekaucją uczynili aby żaden\n"
            "nie ważył się jakiejkolwiek lub jego sukcessorom impetycyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "148",
        "pagina": "fol. 72r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Matyjasz Tkaczyk (nieboszczyk / zbiegły do Urzędowa); "
            "Aron Moszkowic (niewierny, zięć Pinkwasowy, sąsiad w bóżnicy); "
            "Berek (niewierny, sąsiad w bóżnicy)"
        ),
        "kategoria": "Dokończenie dekretu / Zapis miejsc w Bóżnicy Kraśnickiej",
        "opis_sprawy": "Dokończenie dekretu dla Wawrzyńca Jesia z fol. 71v (wzmianka o Matyaszu Tkaczyku, który „ukrzywdził Miasto w podatkach y poszedł do Urzędowa za dziada kościelnego”); poniżej Feria Quarta in Vigilia Sancti Laurentii Martiris Proxa 1731 — zapis dwóch miejsc w Bóżnicy Kraśnickiej: jednego w szkole męskiej (przy ścianie północnej wedle Arona Moszkowica zięcia Pinkwasowego) i drugiego w bóżnicy białogłowskiej (wedle miejsca Berka od wschodu słońca przy murze; dokończenie na fol. 72v).",
        "kwoty_i_podatki": "Brak (zapis dwóch miejsc synagogalnych)",
        "transkrypcja": (
            "czynić w tej łące y ogródku aż po gościniec de gente Ma-\n"
            "tyjasza Tkaczyka który tak wiele ukrzywdził Miasto\n"
            "w podatkach y pod inny dzwon poszedł do Urzędowa\n"
            "za Dziada Kościelnego na co My jako zwyczaj miejski\n"
            "Swą Aktą Pieczęcią stwierdzamy y do Ksiąg Wiecznych\n"
            "zapisano y wydano.\n"
            "Actum Crasnicy Coram Officio\n"
            "Composito Jurato Crasnicensi Feria\n"
            "Quarta in Vigilia Sancti Laurentii\n"
            "Martiris Proxa 1731 Anno.\n"
            "My niżej na podpisach naszych wyrażeni zeznawamy\n"
            "skryptem naszym żeśmy mając dwa miejsca\n"
            "w Bóżnicy Kraśnickiej jedno miejsce w męskiej szko-\n"
            "le a drugie w białogłowskiej których miejsce iest\n"
            "na szerz po łokciu jednym tak w męskiej jako y w\n"
            "białogłowskiej szkole które miejsca są naprzód w\n"
            "męskiej przy ścianie od północy wedle miejsca Nie-\n"
            "wiernego Arona Moszkowica zięcia Pinkwasowego\n"
            "drugie miejsce w białogłowskiej wedle miejsca Berka\n"
            "od wschodu słońca przy murze alias Świeczkowskiej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "149",
        "pagina": "fol. 72v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Lewek Michlowicz (niewierny, obywatel kraśnicki, nabywca); "
            "Juda Leyzorowicz (nieboszczyk, obywatel kraśnicki); "
            "Ruchoma Zelmanowiczowa (niewierna, podpisująca kwit); "
            "Maier Judowicz (niewierny, syn Ruchomy)"
        ),
        "kategoria": "Kwitacja z miejsc w Bóżnicy Kraśnickiej",
        "opis_sprawy": "Dokończenie zapisu z fol. 72r: oba miejsca w Bóżnicy Kraśnickiej kupił niewierny Lewek Michlowicz od sukcesorów nieboszczyka Judy Leyzorowicza; po pozwie przed Sądami Komisarskimi w Zamościu (Feria 3tia in Vigilia S. Jacobi Apostoli 1731) Lewek Michlowicz zaspokoił pretensje stron, za co Ruchoma Zelmanowiczowa i jej syn Maier Judowicz (oraz podpisy hebrajskie) kwitują go wieczyście.",
        "kwoty_i_podatki": "Brak (kwitacja po zaspokojeniu pretensji sądowych)",
        "transkrypcja": (
            "Chaycynej które to te dwa miejsca są zapi-\n"
            "sane w księgach żydowskich Kraśnickich Synagogi\n"
            "Kraśnickiej jako ich kupił Niewierny Lewek Mi-\n"
            "chlowicz obywatel kraśnicki u sukcesorów Nieboszczy-\n"
            "ka Judy Leyzorowicza na ten czas obywatela kraśni-\n"
            "ckiego. Co my niżej podpisani mając pretensyą do tych\n"
            "miejsc które posiada pomieniony Lewek y z mał-\n"
            "żonką swoją daliśmy iemu pozew autentyczny\n"
            "wypisany do Najwyższych Sądów Kommissarskich\n"
            "Zamoyskich pod aktem Feria 3tia in Vigilia\n"
            "Sancti Jacobi Apostoli anno nunc currentis 1731. Teraz\n"
            "tym wszystkie pretensye pomieniony Lewek Mi-\n"
            "chlowicz zadosyć uczynił którego z tego pozwu ca-\n"
            "łą wiecznością kwitowaliśmy y te miejsca obadwa po-\n"
            "siadać czasy wiecznemi dopuściliśmy tak pomienionemu\n"
            "Lewkowi Michlowiczowi jako y małżonce jego lub suk-\n"
            "cessorom jego teraz y na potem będącym. Nic sobie pra-\n"
            "wa ani własności nie zostawując ani sukcesorom na-\n"
            "szym teraz y na potem będącym ale na pomienionych\n"
            "kupców naszych wlewamy y ich sukcesorów jako onym\n"
            "te miejsca wolno będzie dać darować przedać y na swój\n"
            "pożytek jako najlepszy jaki będą rozumieli obrócić na co\n"
            "dla lepszej wagi swoimi rękami podpisali-\n"
            "śmy się y do Ksiąg Miejskich wprowadzić\n"
            "kazaliśmy.\n"
            "[podpisy hebrajskie]\n"
            "Ruchoma Zelmanowiczowa\n"
            "Maier Judowicz syn jej"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "150",
        "pagina": "fol. 73r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Oszyja Moszkowic (niewierny, mąż Rochli); "
            "Rochla Ayzykowska (niewierna, córka Ayzyka Herszkowica); "
            "Leybus Ayzykowicz (niewierny, syn Ayzyka); "
            "Wojciech Grzymałowski (sławetny, nieboszczyk); "
            "Teresa Ubaldzionka (żona Wojciecha Grzymałowskiego); "
            "Ayzyk Herszkowic (niewierny, nieboszczyk, nabywca); "
            "Roda Dawidówna (niewierna, żona Ayzyka Herszkowica); "
            "Kielman Ayzykowicz (niewierny, nieboszczyk, syn Ayzyka)"
        ),
        "kategoria": "Dział i rozmiarkowanie spalonego domostwa przy Bramie Lubelskiej",
        "opis_sprawy": "Feria 4ta ante Festum Sancti Laurentii Martiris 1731 — niewierni Oszyja Moszkowic z żoną Rochlą Ayzykowską i Leybus Ayzykowicz zeznają w sprawie domostwa na rogu ku Bramie Lubelskiej (ze sklepem górnym, izbami sklepionymi, sklepikami, komorami i browarem), które przed laty nieboszczyk Wojciech Grzymałowski i Teresa Ubaldzionka sprzedali Ayzykowi Herszkowicowi i Rodzie Dawidównie; po pożarze miasta i śmierci Ayzyka oraz jego syna Kielmana następuje rozmiarkowanie pomiędzy Oszyją a sukcesorami (dokończenie na fol. 73v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jura-\n"
            "to Crasnicensi Feria 4ta ante Festum Sancti\n"
            "Laurentii Martiris 1731 Ano.\n"
            "Przed tymże Urzędem Obojnym przysięgłym Kraśnickim\n"
            "y Aktami Niniejszymi Kraśnickimi osobiście staną-\n"
            "wszy Niewierni Oszyja Moszkowic z Rochlą Ayzykowską\n"
            "małżonką swoją y Leybus Ayzykowicz obywatel kra-\n"
            "śnicki którzy mając turbatyą pomienioną ratione domo-\n"
            "stwa na rogu ku Bramie Lubelskiej stojącego ze wszystki-\n"
            "mi należytościami około tego domu jako to sklepem gór-\n"
            "nym nie sklepionym izbami sklepistemi komorami krom-\n"
            "ami sklepami dwoma dolnemi browarem które to\n"
            "domostwo przedał Sławetny Nieboszczyk Wojciech Grzy-\n"
            "małowski y Teressa Ubaldzionka małżonkowie mie-\n"
            "szczanie kraśniccy Niewiernemu Ayzykowi Herszko-\n"
            "wicowi y Rodzie Dawidównie małżonkom y ich\n"
            "sukcessorom które domostwo w kilkanaście lat podczas\n"
            "pogorzenia Miasta Kraśnika funditus zgorzało y skle-\n"
            "py w ruinę poszły po tymże pomienionym Ayzyku zostało\n"
            "dzieci synów dwóch y córka trzecia to iest Leybus,\n"
            "Kielman który już iest nieboszczykiem a Rochla któ-\n"
            "ra ze swym mężem pomienionym Oszyją połowę\n"
            "to iest część iednę domostwa temuż nieboszczykowi\n"
            "Kielmanowi y jego sukcessorom jako na to dowodną kwi-\n"
            "tacyą mają Oszyja Moszkowic y Rochla Ayzykowska\n"
            "małżonką swoją. Po którym kupnie y śmierci nieboszczyka\n"
            "Kielmana takowe stało się rozmiarkowanie między Oszyją..."
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part6_records
assert len(all_records) == 150, f"Oczekiwano 150 rekordow lacznie, jest {len(all_records)}"

with open("main_data_j29_part6.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordow do main_data_j29_part6.json")
