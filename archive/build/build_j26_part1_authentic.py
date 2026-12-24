# -*- coding: utf-8 -*-
import json

swa_url = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

records = [
    {
        "nr_skanu": 1,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "Metryka początkowa mikrofilmu",
        "data_rok": "1959",
        "data_szczegolowa": "1 XI 1959 (metryka mikrofilmu)",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie (metryka mikrofilmu nr 110405)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Metryka początkowa mikrofilmu nr 110405 wykonana w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dnia 1 XI 1959 r. dla Akta Miasta Kraśnika, Nr tomu 13.",
        "transkrypcja": """WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN
AKTA MIASTA: KRAŚNIKA
NR TOMU 13
NR MIKROFILMU 110405
LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
Początek
DN. 1 M-C 11 ROK 1959 r.""",
        "uwagi": "Pierwsza klatka mikrofilmu nr 110405 (powtórzona jako dublet na skanie #2).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 2,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "Metryka początkowa (dublet)",
        "data_rok": "1959",
        "data_szczegolowa": "1 XI 1959 (dublet skanu #1)",
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Brak nowych osób (dublet techniczny skanu #1)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga klatka fotograficzna metryki początkowej mikrofilmu nr 110405 (dublet techniczny skanu #1).",
        "transkrypcja": """[Dublet fotograficzny metryki początkowej ze skanu #1: AKTA MIASTA KRAŚNIKA, NR TOMU 13, NR MIKROFILMU 110405, DN. 1 M-C 11 ROK 1959 r.]""",
        "uwagi": "Dublet klatki tytułowej mikrofilmu.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 3,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "Metryczka akt (Wzór Nr 1)",
        "data_rok": "1959",
        "data_szczegolowa": "13 IV 1959 (data przygotowania do mikrofilmowania)",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kwoty_podatki": "—",
        "opis_pozycji": "Metryczka akt (Wzór Nr 1) z 13 IV 1959 r.: Księga m. Kraśnika różnych czynności cywilnych, sygn. arch. 13, ilość zdjęć 815, nr książki kontrolnej 110.405.",
        "transkrypcja": """Wojewódzkie Archiwum Państwowe w Lublinie, ul. Narutowicza 10, tel. 37-18. Wzór Nr 1.
METRYCZKA AKT
Wypełnia archiwum:
1. Nazwa Archiwum: [stempel WAP Lublin]
2. Nazwa zespołu lub zbioru: Księga m. Kraśnika różnych czynności cywiln.
3. Sygnatura archiwalna: 13
4. Data przygotowania akt do mikrofilmowania: 13. IV. 1959 r.
5. Ilość zdjęć: 815
6. Nr książki kontrolnej: 110.405""",
        "uwagi": "W paczce cyfrowej znajduje się 835 skanów (na metryczce archiwalnej z 1959 r. wpisano 815 zdjęć).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 4,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "data_szczegolowa": "1959 (karta informacyjna)",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kwoty_podatki": "—",
        "opis_pozycji": "Karta informacyjna dla Kraśnik 13: łączna ilość zdjęć 815, wykaz stron pustych niefilmowanych (2v, 31v, 118v, 385v, 408v, 409v, 411) oraz wymiary woluminu 22,5 x 20 cm.",
        "transkrypcja": """Kraśnik 13
KARTA INFORMACYJNA
Łączna ilość zdjęć: 815
Wykaz stron pustych niefilmowanych:
2v, 31v, 118v, 385v, 408v, 409v, 411.
Wymiary dokumentu, wymiar jednostki archiwalnej w cm. wysokość x szerokość: 22,5 x 20.""",
        "uwagi": "Kluczowa lista stron pustych pominiętych przy mikrofilmowaniu.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 5,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "Okładka przednia",
        "data_rok": "1701",
        "data_szczegolowa": "1701–1737 (1791)",
        "kategoria": "Okładka i inwentaryzacja",
        "osoby_i_podmioty": "Brak osób (okładka księgi Nr 13)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Przednia okładka księgi: Nr 13, Książka różnych czynności gruntnych miasta Kraśnika z lat 1701–1737 (z dopiskiem 1791), wykazem 410 kart oraz dziewiętnastowieczną adnotacją inwentarzową cyrylicą (По описи № 465).",
        "transkrypcja": """Nr 13.
Książka różnych czynności gruntnych miasta Kraśnika
z lat
[dopisek cyrylicą:] По описи № 465
1701–1719–1723–1724–1726–1727–1728–1730–1731–1732–1733–1734–1736–1737–1791.
Kart 410.""",
        "uwagi": "Okładka wyjaśnia chronologiczny skok w księdze między 1701 r. a 1719 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 6,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 1r",
        "data_rok": "1701",
        "data_szczegolowa": "3 I 1701 (Feria Secunda post Circumcisionis)",
        "kategoria": "Protestacje i kradzieże",
        "osoby_i_podmioty": "Jakub Golec z Zakrzowa, Jakub Soliński [Goliński?], Wojciech Oleśko [Błesik?], Lejb [Moszko?] (Żyd arendarz)",
        "kwoty_podatki": "60 zł, 10 zł",
        "opis_pozycji": "Sesja 3 I 1701 r.: uroczysta protestacja Jakuba Golca z Zakrzowa (w obecności Jakuba Solińskiego i Wojciecha Oleśki) w sprawie gniadego konia ukradzionego w karczmie na Popówku i odkupionego za 60 zł od Żyda arendarza, a zatrzymanego przez furmanów jadących z Żydami sandomierskimi.",
        "transkrypcja": """Actum Coram Officio Advocatali et Scabinali Crasniciensi Feria Secunda post Festum Circumcisionis Christi Domini proxima Anno 1701 [3 I 1701].
Do Urzędu i Akt niniejszych w osobie swojej przyszedłszy uczciwy Jakub Golec z Zakrzowa w przytomności Jakuba Solińskiego [Goliński?] y Wojciecha Oleśki [Błesik?] także z Zakrzowa sąsiadów solennie protestował się, iż on konia gniadego w roku dziesiątym będącego w tydzień przed świętem Narodzenia Pańskiego roku niedawno przeszłego u furmanów jadących z Żydami sandomierskimi ukradzionego odebranego, którego konia jako za prawdziwym dowodem kupionego za złotych sześćdziesiąt (fl. 60) od Żyda Lejba [Moszko?] arendarza, u pomienionego Jakuba Golca z Zakrzowa lat dwie i pół roku; ponieważ furman powiedział się, iż fl. 10 i gonił z Lublina do Kraśnika... manifestuje się.""",
        "uwagi": "Pierwszy wpis protokołów z 1701 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 7,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 1v",
        "data_rok": "1701",
        "data_szczegolowa": "3 I – 10 I 1701",
        "kategoria": "Obdukcje i protestacje",
        "osoby_i_podmioty": "Maciej Pietrowczyk, Szymon Tokarczyk, Baruch (Żyd karczmarz), Jakub (Żyd), Kasper Baran",
        "kwoty_podatki": "1 talar bity, 8 szóstaków, 24 gr, 3 zł",
        "opis_pozycji": "1) Protestacja i obdukcja ran Macieja Pietrowczyka pobitego w nocy przez Szymona Tokarczyka w domu karczmarza Barucha. 2) Sesja 10 I 1701 r. (poniedziałek po Trzech Królach): obdukcja ran Żyda Jakuba pobitego i obrabowanego na drodze z jarmarku przez pracowitego Kaspra syna Barana (utrata talara bitego, 8 szóstaków, orłówki, 24 gr i 3 zł).",
        "transkrypcja": """Sub Eodem Actu.
Videatur protestatio facta H. Mathiae Pietrowczyk z przedmieścia przeciwko Simonowi Tokarczykowi za krzywdy, iż on w nocy przyszedłszy do domu Barucha karczmarza okazyjnie znieważył i pobił; z weryfikacją okazał rany pod okiem prawym siny, na palcu i wytarganie za włosy...

Anno 1701 Feria Secunda post Festum Trium Regum [10 I 1701].
Przed Urzędem stawił się Jakub Żyd obywatel kraśnicki i okazał rany na łopatce prawej, pod ramieniem i na boku, które mu zadał na drodze jadącemu z jarmarku pracowity Kasper syn Barana, zabrawszy mu w woreczku talar bity, ośm szóstaków, orłówkę, szelągów gr 24 i fl. 3.

Actum coram Officio Feria Secunda post Festum SS. Trium Regum proxima Die 10 Januarii A. 1701.""",
        "uwagi": "Kontynuacja sesji z 10 I 1701 r. na skanie #8.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 8,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 2r (pag. 2)",
        "data_rok": "1701",
        "data_szczegolowa": "10 I 1701",
        "kategoria": "Protestacje i najścia",
        "osoby_i_podmioty": "Aron Mojżeszowicz (Żyd), Antoni Grymuza [Jan?], Jan Barankiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "Skarga starozakonnego Arona Mojżeszowicza obywatela kraśnickiego przeciw Antoniemu Grymuzie i młodzianowi Janowi Barankiewiczowi o nocne najście na dom z gołymi szablami, wyłamanie drzwi oraz zabranie wódki i rzeczy z komory.",
        "transkrypcja": """Do Urzędu niniejszego w osobie swojej przyszedłszy Starozakonny Aron Mojżeszowicz Obywatel Kraśnicki protestował się przeciwko Antoniemu [Janowi?] Grymuzie i Janowi Barankiewiczowi młodzianowi, oto iż oni z innemi przytomnemi w nocy gwałtem naszli na dom, wyłamali drzwi, ludzi rozegnali, gospodarzowi wódki wzięli, szablami gołemi po izbie naśladowali aż do komory wpadli i rzeczy domowe zabierali. Prout latius in copia.""",
        "uwagi": "Według Karty Informacyjnej (#4) odwrocie fol. 2v było puste i niefilmowane.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 9,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 3r (pag. 3)",
        "data_rok": "1719",
        "data_szczegolowa": "1719 (1 II – 24 VI 1719)",
        "kategoria": "Długi i zeznania",
        "osoby_i_podmioty": "Tomasz Pękalski [Kędzierski?] (kowal), Stanisław Bałata [Bołata?], Łukasz Dziewiński, Tomasz Bębik (rajca), Wojciech Łukman, Stanisław Królik, Stanisław Biegaj, Maciej Kępa",
        "kwoty_podatki": "4 zł",
        "opis_pozycji": "Początek akt z 1719 r. (brzeg karty uszkodzony): 1) Zeznanie kowala Tomasza Pękalskiego w sprawie Stanisława Bałaty (wzmiankowani Łukasz Dziewiński i rajca Tomasz Bębik). 2) Wyrok w sprawie Wojciecha Łukmana przeciw Stanisławowi Królikowi o 4 zł długu. 3) Zeznanie Macieja Kępy w inkwizycji Stanisława Biegaja.",
        "transkrypcja": """[1719 — prawy górny brzeg karty uszkodzony]
Sub Eodem Actu
Stanąwszy osobiście uczciwy Tomasz Pękalski [Kędzierski?] kowal zeznaje względem Stanisława Bałaty [Bołata?]... Łukasz Dziewiński i rajca Tomasz Bębik...

Actum coram Officio Advocatali Feria Sexta ipso die Festi S. Joannis Baptistae [24 VI 1719?]
W sprawie między Wojciechem Łukmanem aktorem a pozwanym Stanisławem Królikiem o dług fl. 4... Sąd nakazuje pozwanemu oddać w dwóch niedzielach.

Sub Eodem Feria Sexta in Vigilia Purificationis B.V.M. [1 II 1719?]
Inquisitio H. Stanislai Biegaj: pierwszy świadek Maciej Kępa pod przysięgą zeznał, iż Wojtek na Brodzie siedział...""",
        "uwagi": "Przeskok chronologiczny z 1701 na 1719 r. potwierdzony na okładce (#5).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 10,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 3v",
        "data_rok": "1719",
        "data_szczegolowa": "1719",
        "kategoria": "Kontumacje i spory cywilne",
        "osoby_i_podmioty": "Jan Chudzyński [Chudzicki?], Stanisław Bała, Jan Grymuza, Adam Głowacki [Słomkowski?], Sebastian Biegaj, Łukasz Kurkowski [Kowalczyk?], Jan Żydowski, Górniakowa, Szymon Skowron, Stanisław Biegaj",
        "kwoty_podatki": "14 zł",
        "opis_pozycji": "Seria wpisów z 1719 r.: 1) Dylacja w sprawie Jana Chudzyńskiego ze Stanisławem Bałą o 14 zł i Jana Grymuzy. 2) Kontumacje z powództwa Adama Głowackiego i Sebastiana Biegaja. 3) Sprawa Łukasza Kurkowskiego przeciw Janowi Żydowskiemu o zabitą świnię (zeznanie Górniakowej o służącym Szymona Skowrona). 4) Protestacja Stanisława Biegaja.",
        "transkrypcja": """Sub Eodem Actu
Między Janem Chudzyńskim [Chudzicki?] a Stanisławem Bałą o fl. 14 i Janem Grymuzą — dylacja do złożenia dokumentów.
Sub Eodem Actu: Między Adamem Głowackim [Słomkowski?] a Józefem... kontumacja.
Sub Eodem Actu: Między Sebastianem Biegajem a Janem... kontumacja.
Sub Eodem Actu: Między Łukaszem Kurkowskim [Kowalczyk?] a Janem Żydowskim o zabitą świnię — dylacja do piątku na świadectwo.
Sub Eodem Actu: Górniakowa zeznała o służącym Szymona Skowrona, który pognał i zabił świnię.
Sub Eodem Actu: Protestatio H. Stanislai Biegaj contra H. Stanislaum...""",
        "uwagi": "Dolny i lewy brzeg karty lekko postrzępiony.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 11,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 4r (pag. 4)",
        "data_rok": "1719",
        "data_szczegolowa": "13 III / 20 III 1719",
        "kategoria": "Spory rolne i wyroki",
        "osoby_i_podmioty": "Kazimierz Solecki (burmistrz), Jan Biela, Marjanka Moszkowa (Żydówka), Andrzej Krygał [Szczygieł?]",
        "kwoty_podatki": "85 zł (zboże), 27 zł (koszty), 10 zł",
        "opis_pozycji": "1) Proces burmistrza Kazimierza Soleckiego przeciw Janowi Bieli o bezprawne zasianie pola i zbiór zboża (rozliczenie plonów wartości 85 zł i kosztów 27 zł, nakaz zapłaty 10 zł i zwrotu roli na jarmarku świętokrzyskim). 2) Sprawa Żydówki Marjanki Moszkowej przeciw Andrzejowi Krygałowi o sprzedaż żyta dworskiego.",
        "transkrypcja": """Actum Coram Officio Consulari Crasniciensi die Sabathi... 1719.
W sprawie między Sławetnym Panem Kazimierzem Soleckim Burmistrzem aktorem a pozwanym uczciwym Janem Bielą ratione zasiania pola aktorowego... wyliczono plon: pszenicy kop 4 facit fl. 24 gr 15, jarej fl. 3, tatarki kop 10 facit fl. 50, owsa fl. 7 gr 15, facit Summa fl. 85; na uprawę i sprzątanie fl. 27; sąd nakazuje aby pozwany dał aktorowi fl. 10 i oddał rolę na jarmarku świętokrzyskim.

Actum Coram Officio Composito Crasniciensi Feria 2da ante Dominicam Laetare [13 III / 20 III 1719]
W sprawie między niewierną Marjanką Moszkową aktorką a pozwanym Andrzejem Krygałem [Szczygieł?] ratione przedania żyta dworskiego...""",
        "uwagi": "Szczegółowa wycena plonów pszenicy, tatarki i owsa z 1719 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 12,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 4v",
        "data_rok": "1719",
        "data_szczegolowa": "13 III 1719",
        "kategoria": "Ugody i spory cywilne",
        "osoby_i_podmioty": "Marjanka Moszkowiczowa (Żydówka), Andrzej Krygał, Łukasz Kowalczyk, Stanisław Zielonka [Zięba?], Szymon Szostkowski, Jan Grymuza, Jan Kępa [Knap?], Jan Zielonek, Kazimierz Żywak [Rybak?], Józef Wilk, Franciszek Łomnicki, Kazimierz Barankiewicz, Jan Biela, Łukasz Szaja",
        "kwoty_podatki": "36 zł (20 zł + 16 zł)",
        "opis_pozycji": "1) Dokończenie sprawy Marjanki Moszkowej z Andrzejem Krygałem. 2) Dylacje: Łukasz Kowalczyk vs Stanisław Zielonka, Szymon Szostkowski vs Jan Grymuza, Marjanka Moszkowiczowa vs Jan Kępa, Jan Zielonek vs Kazimierz Żywak. 3) Ugoda (complanatio) między Kazimierzem Barankiewiczem a Janem Bielą o tatarkę i dług 36 zł (spłata 20 zł na św. Bartłomieja), zawarta przez Józefa Wilka, Franciszka Łomnickiego i Łukasza Szaję.",
        "transkrypcja": """...zakaz na dni 3...
Sub Eodem Actu: Dilatio protestationis H. Lucae Kowalczyk contra H. Stanislaum Zielonka [Zięba?] ratione uderzenia obuchem.
Sub Eodem Actu: Między Szymonem Szostkowskim a Janem Grymuzą dylacja.
Sub Eodem Actu: Między niewierną Marjanką Moszkowiczową a Janem Kępą [Knap?] dylacja.
Sub Eodem Actu: Między Janem Zielonkiem a Kazimierzem Żywakiem [Rybak?] dylacja.
Sub Eodem Actu: Józef Wilk i Franciszek Łomnicki jako pełnomocnicy Kazimierza Barankiewicza, Jana Bieli i Łukasza Szai zawarli ugodę o dług fl. 36 (fl. 20 na św. Bartłomieja, reszta na św. Michała).""",
        "uwagi": "Liczne dylacje sądu łączonego (Officium Compositum).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 13,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 5r (pag. 5)",
        "data_rok": "1703",
        "data_szczegolowa": "30 IV 1703 / 17 III 1719",
        "kategoria": "Transakcje majątkowe i spłaty",
        "osoby_i_podmioty": "Wojciech Kostecki (syn), Mateusz Kostecki, Wojciech Kostecki (zm.), Jan Zamoyski (burmistrz), Jan Kostecki (burmistrz), Bartłomiej Kostecki, Agnieszka Tokarzówna, Agnieszka Barankiewiczówna, Józef Wilk, Marjanna Moszkowiczowa, Kostecka (wdowa), Sobocina, Kraszkiewiczowa, Piotrowa Dawidowiczowa, Stanisław Solecki (burmistrz), Stefan Pietraszko, Tomasz Dębicki, Tomasz Żabka, Tomasz Janiewicz (wójt), Bartłomiej Kołysz [Stopa?]",
        "kwoty_podatki": "237 zł (100+10+30+30+9+10+22+7 zł)",
        "opis_pozycji": "1) Akt sprzedaży roli na Przedmieściu Piaski z 30 IV 1703 r. (karta wszyta do księgi): Wojciech i Mateusz Kosteccy (w asystencji burmistrza Jana Zamoyskiego) sprzedają rolę Bartłomiejowi Kosteckiemu i Agnieszce Tokarzównie za 237 zł z wyliczeniem spłat dla 8 wierzycieli i krewnych (w obecności burmistrza Stanisława Soleckiego i wójta Tomasza Janiewicza). 2) Dopisek z 17 III 1719 r.: protestacja Bartłomieja Kołysza z Piasków o kradzież zboża.",
        "transkrypcja": """Actum Coram Officio Advocatali Crasniciensi Feria 2da post Festum S. Adalberti Episcopi et Martyris [30 IV] Anno 1703.
Przed Urzędem stanęli Wojciech i Mateusz Kosteccy synowie nieboszczyka Wojciecha Kosteckiego z pomocą burmistrza Jana Zamoyskiego: sprzedali rolę na Przedmieściu Piaski między miedzami burmistrza Jana Kosteckiego i Jana Żabki Bartłomiejowi Kosteckiemu i Agnieszce Tokarzównie małżonkom za sumę fl. 237 (do rąk Agnieszki Barankiewiczówny fl. 100, Janowi Zamoyskiemu fl. 10, Józefowi Wilkowi fl. 30, Marjannie Moszkowiczowej fl. 30, Kosteckiej wdowie fl. 9, Sobocinie fl. 10, Kraszkiewiczowej fl. 22, Piotrowej Dawidowiczowej fl. 7). Podpisy: Stanisław Solecki burmistrz, Stefan Pietraszko, Tomasz Dębicki, Tomasz Żabka, Tomasz Janiewicz wójt.

Actum Feria Sexta ante Dominicam Laetare [17 III] Anno 1719.
Dilatio protestationis laboriosi Bartholomaei Kołysz [Stopa?] z Piasków ratione pokradzionego zboża.""",
        "uwagi": "Karta z 1703 r. wszyta między akta z 1719 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 14,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 5v",
        "data_rok": "1719",
        "data_szczegolowa": "15 III 1719 (Feria Quarta ante Laetare)",
        "kategoria": "Długi i spory cywilne",
        "osoby_i_podmioty": "Jan Zielonek, Kazimierz Żywak, Marjanna Żywakowa, Bartłomiej Zielonek (zm.), Marjanka (Żydówka), Józef Gołąb [Grzela?], Katarzyna Grzelkowa [Gołębiowa?], Szymon Truszkowski, Błażej Stachoń [Stachowicz?], Kazimierz Barankiewicz, Stanisław Sokołowski, Lejbko Markowicz (Żyd), Chaim (Żyd), Paweł Sokół, Jakub Lejbowicz (Żyd)",
        "kwoty_podatki": "23 zł, 5 zł 15 gr",
        "opis_pozycji": "Sesja 15 III 1719 r.: 1) Wyrok w sprawie Jana Zielonka przeciw Kazimierzowi i Marjannie Żywakom o 23 zł długu po śp. Bartłomieju Zielonku i ustąpienie z chałupy pod Gajorami. 2) Sprawy Żydówki Marjanki przeciw Józefowi Gołębiowi i Błażejowi Stachoniowi o po 5 zł 15 gr. 3) Dylacje Katarzyny Grzelkowej z Szymonem Truszkowskim oraz Kazimierza Barankiewicza ze Stanisławem Sokołowskim. 4) Oświadczenie Żydów Lejbka Markowicza i Chaima przeciw Pawłowi Sokołowi i Jakubowi Lejbowiczowi.",
        "transkrypcja": """Actum Coram Officio Advocatali Crasniciensi Feria Quarta ante Dominicam Laetare [15 III 1719].
Między Janem Zielonkiem a Kazimierzem Żywakiem i Marjanną małżonkami ratione długu fl. 23 po śp. Bartłomieju Zielonku — sąd nakazuje wypłatę fl. 23 i ustąpienie z chałupy pod Gajorami.
Sub Eodem Actu: Między niewierną Marjanką a Józefem Gołębiem [Grzela?] o fl. 5 gr 15 — nakaz zapłaty.
Sub Eodem Actu: Między Katarzyną Grzelkową [Gołębiowa?] a Szymonem Truszkowskim — dylacja.
Sub Eodem Actu: Między niewierną Marjanką a Błażejem Stachoniem [Stachowicz?] o fl. 5 gr 15 — nakaz zapłaty.
Sub Eodem Actu: Między Kazimierzem Barankiewiczem a Stanisławem Sokołowskim — dylacja.
Sub Eodem Actu: Niewierni Lejbko Markowicz i Chaim oświadczają się przeciw Pawłowi Sokołowi i Jakubowi Lejbowiczowi.""",
        "uwagi": "Intensywna sesja dłużna sądu wójtowskiego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 15,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 6r (pag. 6)",
        "data_rok": "1719",
        "data_szczegolowa": "17 III – 24 III 1719",
        "kategoria": "Taksa zbożowa, przyjęcia i spory",
        "osoby_i_podmioty": "Stanisław Bębik, Biegajowa, Stanisław Biegaj, Augustyn Piotrowski, Kazimierz Żywak, Jakub Zieliński, Wawrzyniec Kożuchowski, Lachman Eliaszowicz (Żyd), Maciej Mrożewski, Józef Szymek [Szymczyk?], ks. Michał Żmijewski, Grzegorz Tomaszewski, Jan Barankiewicz (burmistrz), Kasper Stankiewicz (pisarz), Szymon Tarnowski (wójt), Łukasz Biegaj",
        "kwoty_podatki": "Taksa: żyto 5 zł 15 gr, pszenica 9 zł 15 gr / 9 zł, jęczmień 4 zł 20 gr, tatarka 4 zł, owies 2 zł 9 gr, groch 11 zł",
        "opis_pozycji": "1) Zeznanie obwinionego Stanisława Bębika o kradzieży 6 garncy pszenicy Biegajowej. 2) Przyjęcie do prawa na Piaskach Stanisława Biegaja i Augustyna Piotrowskiego (poręka Kazimierza Żywaka). 3) Sesja 17 III 1719 r.: sprawy Jakuba Zielińskiego, kontumacja Macieja Mrożewskiego z instancji Żyda Lachmana Eliaszowicza, intromisja w długu ks. Michała Żmijewskiego (burmistrz Jan Barankiewicz, pisarz Kasper Stankiewicz, wójt Szymon Tarnowski). 4) Taksa zboża z 19 III 1719 r. (Niedziela Laetare).",
        "transkrypcja": """Actum Coram Officio Composito Crasniciensi Feria Sexta post Dominicam Laetare [24 III 1719].
Obwiniony Stanisław Bębik dobrowolnie zeznał, iż wziął 6 garncy pszenicy Biegajowej.
Sub Eodem Actu: Nowo obrani Stanisław Biegaj i Augustyn Piotrowski z rękojemcą Kazimierzem Żywakiem na Przedmieściu Piaski osiadają.
Actum Feria Sexta ante Dominicam Laetare [17 III] 1719: dylacja Jakuba Zielińskiego z Wawrzyńcem Kożuchowskim; kontumacja Macieja Mrożewskiego z instancji Lachmana Eliaszowicza; dylacja Józefa Szymka [Szymczyk?]; intromisja ks. Michała Żmijewskiego przez Grzegorza Tomaszewskiego, burmistrza Jana Barankiewicza, pisarza Kaspra Stankiewicza, wójta Szymona Tarnowskiego i Łukasza Biegaja.
Actum Dominicam Laetare proxima [19 III] 1719. Taksa zboża różnego rodzaju:
Żyto ozime korzec lubelski po fl. 5 gr 15; Pszenica ozima piękna po fl. 9 gr 15; Pszenica obiata po fl. 9; Jęczmień po fl. 4 gr 20; Tatarka po fl. 4; Owies po fl. 2 gr 9; Groch piękny po fl. 11.""",
        "uwagi": "Cenny wykaz cen urzędowych zbóż na korcu lubelskim z marca 1719 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 16,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 6v",
        "data_rok": "1719",
        "data_szczegolowa": "20 III 1719 (Feria 2da post Laetare)",
        "kategoria": "Spory, kradzieże i wyroki",
        "osoby_i_podmioty": "Katarzyna Gołąbkowa, Józef Gołąbek, Jan Gołąbek (zm.), Tomasz Lach, Mateusz Zielonek, Stanisław Biegaj, Szymon Witek, Józef Rymarczyk, Stanisław Bębik, Jakub Szczęch, Jan Witek",
        "kwoty_podatki": "2 zł 10 gr, 1 zł 10 gr, 3 zł, 2 zł, 1 zł 15 gr",
        "opis_pozycji": "Sesja 20 III 1719 r.: 1) Dylacja Katarzyny Gołąbkowej przeciw Józefowi Gołąbkowi o sukcesję po Janie Gołąbku. 2) Wyrok w sprawie Tomasza Lacha przeciw Mateuszowi Zielonkowi (redukcja długu z 2 zł 10 gr do 1 zł 10 gr). 3) Wyrok karny przeciw Stanisławowi Bębikowi za kradzieże zboża u Stanisława Biegaja, Szymona Witka, Józefa Rymarczyka, Jakuba Szczęcha i Jana Witka (zamiana pręgierza na rózgi lub wygnanie przez wzgląd na młodość i dzieci).",
        "transkrypcja": """Actum Coram Officio Composito Crasniciensi Feria 2da post Dominicam Laetare [20 III 1719].
Między Katarzyną Gołąbkową wdową a Józefem Gołąbkiem ratione sukcesji po śp. Janie Gołąbku — dylacja do piątku.
Sub Eodem Actu: Między Tomaszem Lachem a Mateuszem Zielonkiem — redukcja długu z fl. 2 gr 10 na fl. 1 gr 10.
Sub Eodem Actu: Między Stanisławem Biegajem, Szymonem Witkiem, Józefem Rymarczykiem, Jakubem Szczęchem i Janem Witkiem a obwinionym Stanisławem Bębikiem ratione pokradzionego zboża (fl. 3, fl. 2, fl. 1 gr 15, fl. 2, fl. 2) — sąd łaskawie daruje szubienicę i pręgierz przez wzgląd na młodość i dziatki, skazując na rózgi lub wygnanie.""",
        "uwagi": "Przykład miarkowania kary kryminalnej (łagodzenie wyroku ze względu na wiek i rodzinę).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 17,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 7r (pag. 7)",
        "data_rok": "1719",
        "data_szczegolowa": "24 III 1719 (Feria Sexta post Laetare)",
        "kategoria": "Kradzieże, zeznania i transakcje",
        "osoby_i_podmioty": "Icek Jarosławski (Żyd), Jakub Łazkiewicz [Łaszewski?], Stanisław Biegaj, Jakub Zieliński (kantor), Adam Zalewski (zm.), Zofia Zalewska (zm.), Moszko (Żyd), Łazar [Lajzer] (Żyd), Marcin Mrożek, Józef Goziński, Szymon Wiatr",
        "kwoty_podatki": "142 zł, 12 zł, 10 zł 15 gr",
        "opis_pozycji": "Sesja 24 III 1719 r.: 1) Zgłoszenie przez Żyda Icka Jarosławskiego kradzieży 14 sztuk pasamanów aksamitnych i jedwabnych oraz koronek wartości 142 zł z jarmarku św. Franciszka w 1718 r., wraz z zeznaniem Jakuba Łazkiewicza o wykupieniu części pasamanów od Stanisława Biegaja za 10 zł 15 gr. 2) Sprzedaż części ogrodu po śp. Adamie i Zofii Zalewskich przez kantora Jakuba Zielińskiego Żydom Moszkowi i Łazarowi za 12 zł. 3) Oświadczenie Marcina Mrożka przeciw Józefowi Gozińskiemu i Szymonowi Wiatrowi.",
        "transkrypcja": """Actum Feria Sexta post Dominicam Laetare proxima [24 III] 1719.
Niewierny Icek Jarosławski Żyd przedłożył spis rzeczy skradzionych w r. 1718 w dzień św. Franciszka na jarmarku kraśnickim: sztuk 14 pasamanów czarnych aksamitnych, jedwabnych i złoconych, pasów dwa i koronek par 4 za fl. 6, facit Summa fl. 142.
1mus Testis: niewierny Jakub Łazkiewicz [Łaszewski?] zeznał o wykupieniu pasamanów od Stanisława Biegaja za fl. 10 gr 15.

Sub Eodem Actu: Sławetny Jakub Zieliński kantor kościoła kraśnickiego jako opiekun nieletnich po śp. Adamie Zalewskim i Zofii sprzedał część ogrodu kupieckiego za fl. 12 gotowych niewiernym Moszkowi i Łazarowi małżonkom.
Sub Eodem Actu: Marcin Mrożek oświadcza się przeciw Józefowi Gozińskiemu i Szymonowi Wiatrowi.""",
        "uwagi": "Wzmianka o kantorze kościoła kraśnickiego Jakubie Zielińskim oraz procesie o pasamany za 142 zł.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 18,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 7v",
        "data_rok": "1719",
        "data_szczegolowa": "24 III – 28 IV 1719",
        "kategoria": "Mandaty ordynackie i spory",
        "osoby_i_podmioty": "Tomasz Józef Zamoyski (ordynat), Jan Barankiewicz, Icek Jarosławski (Żyd), Wojciech Wąsowik, Adam Głowacki, Szymon Baroń, Stanisław Biegaj",
        "kwoty_podatki": "50 zł",
        "opis_pozycji": "1) Mandat/pozew ordynata Tomasza Józefa Zamoyskiego (24/28 III 1719 r.) do mieszczan i urzędu kraśnickiego w sprawie Jana Barankiewicza przeciw Ickowi Jarosławskiemu o stawienie się przed sądami komisarskimi zamojskimi. 2) Sesja 28 IV 1719 r.: sprawa Wojciecha Wąsowika przeciw Adamowi Głowackiemu o spłatę 50 zł dla Szymona Baronia oraz początek wyroku w sprawie Icka Jarosławskiego ze Stanisławem Biegajem.",
        "transkrypcja": """Actum Feria 3tia post Dominicam Judica Quadragesimalis [28 III] 1719.
Tomasz Józef na Zamościu Zamoyski Ordynat Dziedzic Kraśnicki... rozkazuje urzędowi i mieszczanom kraśnickim w sprawie Jana Barankiewicza przeciwko Ickowi Jarosławskiemu stawić się z dokumentami w Kancelarii Sądów Komisarskich Zamoyskich (z 24 III 1719).

Actum Coram Officio Advocatali Crasniciensi Feria Sexta ante Festum SS. Philippi et Jacobi Apostolorum [28 IV] 1719.
Między Wojciechem Wąsowikiem a Adamem Głowackim o dług fl. 50 dla Szymona Baronia...
Sub Eodem Actu: Między niewiernym Ickiem Jarosławskim a Stanisławem Biegajem ratione pasamanów...""",
        "uwagi": "Wpis oblaty mandatu ordynata Tomasza Józefa Zamoyskiego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 19,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 8r (pag. 8)",
        "data_rok": "1719",
        "data_szczegolowa": "25 IV – 28 IV 1719",
        "kategoria": "Wyroki i transakcje majątkowe",
        "osoby_i_podmioty": "Icek Jarosławski (Żyd), Stanisław Biegaj, Katarzyna Lisowa, Jakub Lis (zm.), Jakub Lis (syn), Zofia Lisówna, Borowski, Jan Tusz, Rozalia [Walentyna?]",
        "kwoty_podatki": "142 zł, 100 zł",
        "opis_pozycji": "1) Dokończenie wyroku w sprawie Icka Jarosławskiego przeciw Stanisławowi Biegajowi o pasamany wartości 142 zł (nakaz przysięgi oczyszczającej dla Biegaja z żoną i synem oraz nagana dla Żyda za niezgłoszenie wykupu; apelacja aktora). 2) Sesja 25 IV 1719 r.: sprzedaż pół roli pustej na Górach przez wdowę Katarzynę Lisową i jej syna Jakuba Lisa na rzecz Rozalii za 100 zł.",
        "transkrypcja": """...facit Summa fl. 142... Sąd nakazuje Stanisławowi Biegajowi z żoną i synem starszym wykonać przysięgę oczyszczającą w piątek bliski, a Ickowi Jarosławskiemu gani, iż wykupu nie oznajmił urzędowi (Actor appellavit).

Actum Feria 3tia post Festum S. Adalberti Episcopi et Martyris [25 IV 1719].
Katarzyna Lisowa wdowa po śp. Jakubie Lisie wraz z synem Jakubem Lisem i córką Zofią sprzedali i zrezygnowali pół roli pustej na Przedmieściu Góry (między miedzami Borowskiego a Jana Tusza) za sumę złotych 100 (fl. 100) uczciwej Rozalii [Walentyna?]...""",
        "uwagi": "Apelacja w sprawie kradzieży pasamanów i transakcja na Przedmieściu Góry.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 20,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 8v",
        "data_rok": "1719",
        "data_szczegolowa": "25 IV 1719",
        "kategoria": "Transakcje, inkwizycje i bójki",
        "osoby_i_podmioty": "Katarzyna Lisowa, Rozalia [Walentyna?], Jan Barankiewicz (wójt), Mateusz Zagórski (ławnik), Szymon Frankiewicz, Kasper Stankiewicz (pisarz), Szymon Mrożewski, Michał Kępa, Jan Sardzik [Sordzik?], Wojciech Sardzik [Sordzik?], Bartłomiej Rymarczyk, Wiktor",
        "kwoty_podatki": "100 zł",
        "opis_pozycji": "1) Dokończenie sprzedaży pół roli na Górach (intromisja dokonana przez wójta Jana Barankiewicza, ławnika Mateusza Zagórskiego, Szymona Frankiewicza i pisarza Kaspra Stankiewicza). 2) Inkwizycja w procesie Michała Kępy przeciw Janowi i Wojciechowi Sardzikom o zaoranie roli po panu Wiktorze i pobicie małoletniego syna (zeznanie Bartłomieja Rymarczyka).",
        "transkrypcja": """...intromisja przez wójta Jana Barankiewicza, ławnika Mateusza Zagórskiego, Szymona Frankiewicza i pisarza Kaspra Stankiewicza...

Actum Coram Officio Consulari Crasniciensi die Sabbathi 1719.
Inquisitio H. Michaelis Kępa contra H. Joannem Sardzik [Sordzik?]
1mus Testis Bartłomiej Rymarczyk tacto pectore recognovit: gdy stał z chłopcem Michała Kępy na polu, przyszedł Jan Sardzik z bratem i bił chłopca biczem i kijem za oranie roli po panu Wiktorze.

W sprawie między Michałem Kępą a Wojciechem i Janem Sardzikami ratione zaorania roli i pobicia syna małoletniego...""",
        "uwagi": "Kontynuacja wyroku w sprawie Sardzików na skanie #21.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 21,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 9r (pag. 9)",
        "data_rok": "1719",
        "data_szczegolowa": "3 V 1719 (die Inventionis S. Crucis)",
        "kategoria": "Wyroki karne i obdukcje",
        "osoby_i_podmioty": "Michał Kępa, Jan Sardzik, Wojciech Sardzik, Stanisław Kielianek, Jakub Świętek, Bartłomiej Rymarczyk, Gydo Moszkowicz (Żyd)",
        "kwoty_podatki": "6 grzywien, 4 grzywny, 10 zł (vadium)",
        "opis_pozycji": "1) Wyrok w sprawie Michała Kępy: skazanie Jana Sardzika na 6 grzywien dla miasta, 4 grzywny dla sądu i tydzień więzienia za pobicie chłopca, oraz uwolnienie Wojciecha Sardzika z zakładem pokoju 10 zł. 2) Protestacja Michała Kępy o groźby ze strony Sardzików oraz rękojmie (Stanisław Kielianek, Jakub Świętek, Bartłomiej Rymarczyk). 3) Sesja 3 V 1719 r.: obdukcja ran Żyda Gyda Moszkowicza.",
        "transkrypcja": """...Sąd skazuje Jana Sardzika na grzywien 6 miastu, 4 sądowi i tydzień więzienia za pobicie chłopca, a Wojciecha Sardzika uwalnia pod vadium fl. 10.
Sub Eodem Actu: Michał Kępa protestuje się przeciw Sardzikom o groźby zabójstwa; rękojemcy Stanisław Kielianek, Jakub Świętek i Bartłomiej Rymarczyk.

Actum Coram Officio Advocatali Crasniciensi die Inventionis S. Crucis [3 V] 1719. Obductio Vulnerum Infidi Gydo Moszkowicz
Na prawym oku w powiece rana rozdarta krwawa, na boku i łopatce podarte...""",
        "uwagi": "Surowy wyrok więzienia i grzywien za pobicie małoletniego przy orce.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 22,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 9v",
        "data_rok": "1719",
        "data_szczegolowa": "5 V – 9 V 1719",
        "kategoria": "Zeznania, rękojmie i Trybunał Zamoyski",
        "osoby_i_podmioty": "Jakub Banach, Wojciech Golecki [Golkowski?], Adam Głowacki, Wawrzyniec Pastuszek, Wawrzyniec Wiatr (zm.), Szymon Bajon, Stanisław Biegaj, Jan Jarosławski",
        "kwoty_podatki": "10 zł, 14 zł, 12 zł",
        "opis_pozycji": "1) Poręka Jakuba Banacha za Wojciecha Goleckiego w sprawie pobicia Żyda. 2) Sesja 5 V 1719 r. (piątek przed św. Stanisławem): inkwizycja Adama Głowackiego z zeznaniami Wawrzyńca Pastuszka i Szymona Bajona o długach śp. Wawrzyńca Wiatra (10 zł, 14 zł, 12 zł). 3) Protestacja Stanisława Biegaja przeciw Janowi Jarosławskiemu. 4) Obwieszczenie o sądach Trybunału Zamoyskiego i komisji z 9 V 1719 r. przy łaźni żydowskiej.",
        "transkrypcja": """Sub Eodem Actu: Pracowity Jakub Banach gumienny ręczył za Wojciecha Goleckiego [Golkowski?] w sprawie pobicia Żyda.

Actum Feria 6ta ante Festum S. Stanislai [5 V] 1719. Inquisitio H. Adami Głowacki
1mus Testis Wawrzyniec Pastuszek zeznał o pożyczonych fl. 10 i oddanych fl. 14 śp. Wawrzyńcowi Wiatrowi.
2dus Testis Szymon Bajon zeznał o fl. 12 na uprawę roli.

Sub Eodem Actu: Stanisław Biegaj manifestował się przeciw Janowi Jarosławskiemu o pobicie żony i syna.
Sprawy Zamoyskie po Wniebowstąpieniu Pańskim sądzić się będą... komisja z dnia 9 maja z Kancelarii Trybunału Zamoyskiego przy łaźni żydowskiej i Kubińskiej.""",
        "uwagi": "Informacja o sesjach Trybunału Zamoyskiego i topografii łaźni żydowskiej.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 23,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 10r (pag. 10)",
        "data_rok": "1719",
        "data_szczegolowa": "9 V – 10 V 1719",
        "kategoria": "Transakcje żydowskie i spory",
        "osoby_i_podmioty": "Eliasz Moszkowicz (Żyd), Ofsia Moszkowicz (Żyd), Jan Barankiewicz (burmistrz), Jadwiga Bogutynia, Jakub Kazanka, Chaim Eliaszowicz (Żyd), Mosiek (Żyd)",
        "kwoty_podatki": "1700 zł (700 zł + 400 zł + 200 zł + 1000 zł, prowizja 15 zł)",
        "opis_pozycji": "1) Sesja 9 V 1719 r. (wtorek po św. Stanisławie): manifestacja Żyda Eliasza Moszkowicza przeciw Ofsi Moszkowiczowi w sprawie kupna domu za 1700 zł (z udziałem burmistrza Jana Barankiewicza i ekonoma). 2) Sesja 10 V 1719 r.: dylacja Jadwigi Bogutyni z Jakubem Kazanką o sukcesję oraz remanifestacja Ofsi Moszkowicza przeciw Eliaszowi Moszkowiczowi w sprawie spłaty 1700 zł.",
        "transkrypcja": """Actum Feria 3tia post Festum S. Stanislai [9 V 1719].
Videnda Manifestationis Infidelis Eliasza Moszkowicza contra Infidelem Ofsię Moszkowicz ratione domu kupionego za fl. 1700 (fl. 700, fl. 400, fl. 200, fl. 1000 u ekonoma)...

Actum Feria 4ta Composito post Festum S. Stanislai [10 V 1719].
Między Jadwigą Bogutynią a Jakubem Kazanką o sukcesję — dylacja do piątku.
Sub Eodem Actu: Niewierny Ofsia Moszkowicz złożył remanifestację przeciw Eliaszowi Moszkowiczowi o dom za fl. 1700 (wzmiankowani Chaim Eliaszowicz i Mosiek).""",
        "uwagi": "Wysoka transakcja nieruchomościowa między kupcami żydowskimi (1700 zł).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 24,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 10v",
        "data_rok": "1719",
        "data_szczegolowa": "12 V – 16 V 1719",
        "kategoria": "Podatki miejskie i zeznania",
        "osoby_i_podmioty": "Ofsia Moszkowicz, Eliasz Moszkowicz, Michał Żmigrodzki, Jadwiga Bogutynia, Jakub Kazanka, Katarzyna Olejowa [Olesiowa?], Stanisław Derak, Marjanna Drożdżowa [Brodzińska?], Stefan Traskowski (zm.), Zofia Szymanczykowa",
        "kwoty_podatki": "Składka 300 zł: Miasto/Góry/Podlesie 95 zł, Piaski 108 zł 17 gr, Zarzyce 95 zł 9 gr (Latus 299 zł 12 gr)",
        "opis_pozycji": "1) Dokończenie remanifestacji Ofsi Moszkowicza. 2) Uchwalenie składki podatkowej 300 zł z 12 V 1719 r. na rezydencję J.P. Michała Żmigrodzkiego (Miasto, Góry i Podlesie 95 zł, Piaski 108 zł 17 gr, Zarzyce 95 zł 9 gr). 3) Sesja 12 V 1719 r.: zeznania świadków (Katarzyna Olejowa, Marjanna Drożdżowa, Zofia Szymanczykowa) i dekret w sprawie Jadwigi Bogutyni przeciw Jakubowi Kazance o sukcesję po Deraku.",
        "transkrypcja": """...nie miał prawa...
Dnia 12 Maia Składka uchwalona na fl. 300 na Rezydencją J.P. Michała Żmigrodzkiego:
Miasto y Przedmieście Góry y Podlesie: fl. 95
Piaski: fl. 108 gr 17
Zarzyce: fl. 95 gr 9
Latus: fl. 299 gr 12 [gr 16?]

Actum Feria 6ta post Festum S. Stanislai [12 V] 1719.
W sprawie Jadwigi Bogutyni z Jakubem Kazanką:
1mus Testis Katarzyna Olejowa [Olesiowa?] zeznała o sprzedaży gruntu przez Stanisława Deraka.
2dus Testis Marjanna Drożdżowa [Brodzińska?] zeznała o testamencie Derakowej i śp. Stefanie Traskowskim.
3tius Testis Zofia Szymanczykowa zeznała o dawnej umowie.
Dekret nakazujący przysięgę na piątek przyszły.""",
        "uwagi": "Kontrola matematyczna składki z 12 V 1719 r.: 95 zł + 108 zł 17 gr + 95 zł 9 gr = 298 zł 26 gr (w źródle wpisano Latus fl. 299 gr 12).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 25,
        "sygnatura_arch": "35/40/0/1/26",
        "pagina": "fol. 11r (pag. 11)",
        "data_rok": "1719",
        "data_szczegolowa": "16 V 1719 (Feria 4ta ante Ascensionis)",
        "kategoria": "Spory spadkowe i protestacje",
        "osoby_i_podmioty": "Wojciech Wąsowik, Adam Głowacki, Wawrzyniec Wiatr (zm.), Jędrzej Boguta, Jakub Kazanka",
        "kwoty_podatki": "15 grzywien (vadium)",
        "opis_pozycji": "Sesja 16 V 1719 r.: 1) Wyrok w sprawie Wojciecha Wąsowika przeciw Adamowi Głowackiemu o suknie i sukcesję po śp. Wawrzyńcu Wiatrze (nakaz oddania sukni i spłaty komory pod zakładem 15 grzywien). 2) Protestacja Adama Głowackiego przeciw Wojciechowi Wąsowikowi o zniewagę. 3) Wyrok w sprawie Jędrzeja Boguty z żoną przeciw Jakubowi Kazance o ogród po śp. Piotrowej.",
        "transkrypcja": """Actum Coram Officio Advocatali Crasniciensi Feria 4ta ante Festum Ascensionis D.N.J. Christi [16 V 1719].
W sprawie między Wojciechem Wąsowikiem aktorem a pozwanym Adamem Głowackim i małżonką jego ratione sukien i sukcesji pozostałej po nieboszczyku Wawrzyńcu Wiatrze bracie małżonki aktorowej — sąd nakazuje oddać suknię we wtorek przyszły i zapłacić za komorę pod vadium grzywien 15.
Sub Eodem Actu: Videnda protestationis H. Adami Głowacki contra H. Albertum Wąsowik o zniewagę.
Sub Eodem Actu: W sprawie między Jędrzejem Bogutą i małżonką a Jakubem Kazanką ratione ogrodu po nieboszczce Piotrowej — sąd przyznaje prawo do ogrodu po wykazaniu działu.""",
        "uwagi": "Ostatni skan Partii 1 (25/835).",
        "link_swa": swa_url
    }
]

with open('main_data_j26_part1.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part1.json: {len(records)} skanów.")
