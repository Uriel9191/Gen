#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 19 (skany #451-#475) — Generator głównej bazy J26:
tworzy main_data_j26_part19.json na bazie main_data_j26_part18.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part18.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 450, f"Oczekiwano 450 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 451,
        "plik": "35_40_0_1_26_451_2064163.jpg",
        "pagina": "fol. 221v (dublet mikrofilmowy)",
        "rok": 1726,
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Jan Skrzypek [Skrzypek]; Stanisław Mędałka [Mędałka]; Wojciech Jardzyk [Jardzyk]; Pawłowski [Pawłowski]; Maryasz Kidacz [Kidacz]; Błażej Jasiński [Jasiński?]; Katarzyna Jardzykowa [Jardzykowa]; Bartosz Zdyb [Zdyb]; Marcin Ryssak [Ryssak?]",
        "opis_pozycji": "Dublet mikrofilmowy klatki poprzedniej (fol. 221v): te same zapisy inkwizycji Stanisława Relianka (świadek Jan Skrzypek), intromisji gruntu Maryasza Kidacza za 100 zł oraz obdukcji Bartosza Zdyba przeciw Marcinowi Ryssakowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Dublet mikrofilmowy klatki poprzedniej (fol. 221v).\n"
            "Powtórne zdjęcie karty 221v z inkwizycją Stanisława Relianka (wigilia Nawiedzenia NMP 1726), intromisją gruntu sprzedanego przez Maryasza Kidacza Błażejowi Jasińskiemu i Katarzynie Jardzykowej oraz obdukcją Bartosza Zdyba."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 452,
        "plik": "35_40_0_1_26_452_2064242.jpg",
        "pagina": "fol. 222r (222)",
        "rok": 1726,
        "kategoria": "Rachunki / Rejestr",
        "osoby_i_podmioty": "J.M. Pan Trybalski [Trybalski?]",
        "opis_pozycji": "Szczegółowy regestryk kosztów wyrobu gorzałki (4 korce żyta 26 zł, podatek do arendy 9 zł 22 gr, drwa, winiarz, drożdże, anyż — suma 46 zł 17 gr [wg przeliczenia 47 zł 17 gr]) oraz piwa (3 korce żyta 16 zł 15 gr, słód, arenda, młyn, woda, piwowar, kocioł, drwa i chmiel, Żyd ze słomą, płociaki — suma 36 zł 19 gr); spis zastawionych rzeczy Pana Trybalskiego (3 czerwone złote, 92 tynfy, szabla, żupan karmazynowy).",
        "kwoty_podatki": "gorzałka: 46 zł 17 gr (26 + 9/22 + 2 + 2 + 2/15 + 5/10); piwo: 36 zł 19 gr (16/15 + 3/9 + 6/2 + 0/6 + 1/15 + 1/6 + 1 + 2 + 4/10 + 0/16); 3 czerwone złote; 92 tynfy",
        "transkrypcja": (
            "222\n"
            "Regestryk piwa gorzałki słodu: koszt.\n"
            "Cztery korce żyta kosztują zł 26; Podatku do Arendy zł 9 gr 22; Drwa zł 2; Winiarzowi zł 2; Drożdże zł 2 gr 15; Anysz zł 5 gr 10. Summa 46 [zł] 17 [gr].\n"
            "Piwo: Trzy korce kosztują zł 16 gr 15; Słodu żytniego półkorca zł 3 gr 9; Do Arendy zł 6 gr 2; We młynie gr 6; Za wodę zł 1 gr 15; Piwowarowi zł 1 gr 6; Od kotła zł 1; Drwa y chmiel zł 2; Żydowi co dogląda ze słomą zł 4 gr 10; Płociakom co noszą gr 16. Summa 36 [zł] 19 [gr].\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Margarithae 1726 Anno.\n"
            "Regestr pozostałych rzeczy: Czerwonych złotych No 3, Tynfów No 92, Sablia, Szabelka, Suknia karmazynowa... Te są rzeczy Imci Pana Trybalskiego [?]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 453,
        "plik": "35_40_0_1_26_453_2063641.jpg",
        "pagina": "fol. 222v (222v)",
        "rok": 1726,
        "kategoria": "Dylacja / Manifestacja / Wizja",
        "osoby_i_podmioty": "Marcin Ryssak [Ryssak?]; Bartosz Zdyb [Zdyb]; Jędrzejowa Bogacina [Bogacina]; Łukasz Cymbała [Cymbała?]; Marcin Zdyb [Zdyb]; Augustyn Piotrowczyk [Piotrowczyk]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]",
        "opis_pozycji": "Dylacja w sprawie Marcina Ryssaka z Bartoszem Zdybem; manifestacja Jędrzejowej Bogaciny przeciw Łukaszowi Cymbale o niestawiennictwo do sądu; zwolnienie od podatku na rok Marcina Zdyba budującego się na ojcowiźnie (10 VII 1726); wizja szkody w zbożu Augustyna Piotrowczyka na niwie Reliankowskiej przez deputatów Wojciecha Tokarza, Jakuba Zyska i pisarza Andrzeja Sadowskiego (8 kop).",
        "kwoty_podatki": "zwolnienie z podatku na 1 rok",
        "transkrypcja": (
            "222v\n"
            "Sub Eodem Actu 222v.\n"
            "W sprawie między Uczciwym Marcinem Ryssakiem a Pozwanym Bartoszem Zdybem o pobicie się między sobą o szkodę daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Manifestatio Uczciwej Jędrzejowej Bogaciny przeciw Łukaszowi Cymbale [?] że ona stawa do sądu za pozwami a Aktor nigdy nie staje...\n"
            "Sub Eodem Actu.\n"
            "Tenże Urząd uwalnia od podatku do roku jednego Uczciwego Marcina Zdyba który się chce pobudować na ojcowiźnie swej... Datum 10 Julii 1726.\n"
            "Sub Eodem Actu.\n"
            "Wizya zboża zasianego Uczciwego Augustyna Piotrowczyka na niwie Reliankowskiej... Z Urzędu deputowani Sławetni Mężowie Wojciech Tokarz, Jakub Zysk Ławnicy, Andrzej Sadowski Pisarz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 454,
        "plik": "35_40_0_1_26_454_2064254.jpg",
        "pagina": "fol. 223r (223)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dekret / Wizja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Antoni Zając [Zając]; Adam Tokarczyk [Tokarczyk]; Matyjasz Pawłowski [Pawłowski]; Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Michał Grządka [Grządka]; Wojciech Michotek [Michotek]; Andrzej Słowik [Słowik?]",
        "opis_pozycji": "Inkwizycja Stanisława Biegaja przed św. Małgorzatą 1726 (zeznanie Antoniego Zająca o Adamie Tokarczyku i kradzieży obroku dla koni); wyrok w sprawie dworskiego Matyjasza Pawłowskiego przeciw Stanisławowi Reliankowi, Wojciechowi Jardzykowi i Michałowi Grządce o pobicie i dobycie szabli (3 zł, 6 zł wadium, publiczne przeprosiny); wizja szkód w warzywie Wojciecha Michotka i szkodzie Andrzeja Słowika od świń dworskich.",
        "kwoty_podatki": "3 zł; 6 zł (wadium)",
        "transkrypcja": (
            "223\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Margarithae 1726 Anno.\n"
            "Na instancyą Stanisława Biegaja wysłuchana iest Inkwizycya:\n"
            "1mus Testis Antoni Zając tacto pectore recognovit: Że Adam Tokarczyk będąc na szarwarku... usypał obroku Stanisławowi Biegajowi...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Matyjaszem Pawłowskim Dworskim Aktorem a Pozwanymi Stanisławem Reliankiem, Wojciechem Jardzykiem, Michałem Grządką o powadzenie się i szablę... "
            "Sąd nakazuje aby pozwani złożyli Aktorowi zł 3 i publiczną deprekacyą uczynili... wadium zł 6...\n"
            "Sub Eodem Actu.\n"
            "Wizya szkody Uczciwego Wojciecha Michotka w warzywie... y drugi Andrzej [Słowik?] miał szkodę od świń dworskich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 455,
        "plik": "35_40_0_1_26_455_2063581.jpg",
        "pagina": "fol. 223v (223v)",
        "rok": 1726,
        "kategoria": "Protestacja / Manifestacja / Zeznanie",
        "osoby_i_podmioty": "Łukasz Wójcik [Wójcik]; Stanisław Relianek [Relianek]; Stanisław Kidacz [Kidacz]; Stanisław Balasa [Balasa]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Matyjasz Rudkowski [Rudkowski]; Jankiel Gorayski [Jankiel Gorayski]; Wojciech Jardzyk [Jardzyk]",
        "opis_pozycji": "Protestacja Łukasza Wójcika w dzień Rozesłania Apostołów 1726 przeciw Stanisławowi Reliankowi o naruszenie wadium; protestacja Stanisława Kidacza przeciw Stanisławowi Balasie o zadanie złodziejstwa; manifestacja Kazimierza Pilaszkowicza przeciw ojczymowi Matyjaszowi Rudkowskiemu o cudzołóstwo z jego żoną pod Olbięckimi granicami; dobrowolne zeznanie żyda Jankiela Gorayskiego przed Wojciechem Jardzykiem i Łukaszem Wójcikiem po Szkaplerznej NMP 1726.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "223v\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da ipsa Die Divisionis Apostolorum 1726.\n"
            "Przed tymże Urzędem Uczciwy Łukasz Wójcik protestował przeciw Stanisławowi Reliankowi o zadanie słów w dekrecie...\n"
            "Sub Eodem Actu.\n"
            "Protestował się Stanisław Kidacz przeciw Stanisławowi Balasie że on zadał protestantowi złodziejstwo...\n"
            "Sub Eodem Actu.\n"
            "Manifestował się Kazimierz Pilaszkiewicz przeciw ojczymowi swemu Matyjaszowi Rudkowskiemu że ten z żoną i pasierbą jego obcował pod Olbięckimi granicami...\n"
            "Actum Coram Officio Composito Feria 4ta post Festum Beatae Mariae Virginis Scapularis 1726 Anno.\n"
            "Niewierny Jankiel Gorayski dobrowolnie zeznał przed Wojciechem Jardzykiem i Łukaszem Wójcikiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 456,
        "plik": "35_40_0_1_26_456_2063550.jpg",
        "pagina": "fol. 224r (224)",
        "rok": 1726,
        "kategoria": "Dylacja / Dekret",
        "osoby_i_podmioty": "Łukasz Wójcik [Wójcik]; Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Bartosz Zdyb [Zdyb]; Marcin Ryssak [Ryssak?]; Stanisław Kidacz [Kidacz]; Stanisław Balasa [Balasa]",
        "opis_pozycji": "Dylacja w sprawie Łukasza Wójcika z Stanisławem Reliankiem (aby stawił Wojciecha Jardzyka na świadectwo); wyrok między Bartoszem Zdybem a Marcinem Ryssakiem o wzięcie kłody z lasu i wzajemne oskarżenia o kradzież (6 grzywien, 3 dni więzienia, przeprosiny); początek sprawy Stanisława Kidacza przeciw Stanisławowi Balasie przed św. Marią Magdaleną 1726.",
        "kwoty_podatki": "6 grzywien; 3 dni więzienia",
        "transkrypcja": (
            "224\n"
            "Sub Eodem Actu 224.\n"
            "W sprawie między Łukaszem Wójcikiem Aktorem a Pozwanym Stanisławem Reliankiem o powadzenie się... daje się dylacya aby pozwany stawił Wojciecha Jardzyka na świadectwo.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Bartoszem Zdybem Aktorem a Pozwanym Marcinem Ryssakiem o wzięcie kłody... Sąd nakazuje aby pozwany dał Aktorowi za omieszkanie i cierpliwość... "
            "grzywien 6 parti et Judicio y więzienia trzy dni siedzieć...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Mariae Magdalenae 1726 Anno.\n"
            "W sprawie między Stanisławem Kidaczem Aktorem a Pozwanym Stanisławem Balasą o zadanie złodziejstwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 457,
        "plik": "35_40_0_1_26_457_2064344.jpg",
        "pagina": "fol. 224v (224v)",
        "rok": 1726,
        "kategoria": "Dylacja / Manifestacja",
        "osoby_i_podmioty": "Stanisław Kidacz [Kidacz]; Stanisław Balasa [Balasa]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Matyjasz Rudkowski [Rudkowski]; Pilaszkiewiczowa [Pilaszkiewiczowa]",
        "opis_pozycji": "Dylacja w sprawie Stanisława Kidacza z Stanisławem Balasą; obszerna relacja z manifestacji Kazimierza Pilaszkowicza i jego żony przeciw ojczymowi Matyjaszowi Rudkowskiemu o napaści w komorze, przy krowach i w polu pod krzakami.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "224v\n"
            "Daje się dylacya do środy blisko przyszłej...\n"
            "Sub Eodem Actu.\n"
            "Według Manifestacyi Uczciwego Kazimierza Pilaszkowicza byli przypozwani Manifestant y z Małżonką jego względem sprawy przeciw Matyjaszowi Rudkowskiemu... "
            "żona moja powiedziała co mnie napastuje od ojca... Małżonka zaś Manifestanta te słowa powiedziała: że ja w dzień poniedziałkowy krowy dojąc w południe Rudkowski z miasta przyszedł podpity do komorki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 458,
        "plik": "35_40_0_1_26_458_2064326.jpg",
        "pagina": "fol. 225r (225)",
        "rok": 1726,
        "kategoria": "Manifestacja / Zeznanie",
        "osoby_i_podmioty": "Pilaszkiewiczowa [Pilaszkiewiczowa]; Matyjasz Rudkowski [Rudkowski]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]",
        "opis_pozycji": "Dalszy ciąg relacji żony Kazimierza Pilaszkowicza o napaściach ojczyma Matyjasza Rudkowskiego (w środę przy drodze, w piątek przy pieleniu prosa i złożeniu przysięgi małżonkowi przy sakramencie); odpowiedź i obrona Matyjasza Rudkowskiego zaprzeczającego zarzutom pasierbicy.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "225\n"
            "w dzień środy kazał sobie wynieść w połowę drogi ieść... w piątek poszliśmy z mężem do konopi ciupania... przyszedłszy do mnie y pchnął... mężowi swemu przysięgłam...\n"
            "Sub Eodem Actu.\n"
            "Na które Pan Rudkowski będąc pytany z kąd by ta okazya była między nim y pasierbicą jego... pierwszy raz przyszedłszy z miasta podpity... "
            "drugi raz kazałem wynieść pasierbowej... trzeci raz poszedłem do prosa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 459,
        "plik": "35_40_0_1_26_459_2063531.jpg",
        "pagina": "fol. 225v (225v)",
        "rok": 1726,
        "kategoria": "Dylacja / Obdukcja",
        "osoby_i_podmioty": "Matyjasz Rudkowski [Rudkowski]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Krzysztof Zdrodowski [Zdrodowski?]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]",
        "opis_pozycji": "Zakończenie zeznań i dylacja do środy dla kompletu sądowego w sprawie Rudkowskiego z Pilaszkiewiczem; obdukcja przed św. Jakubem 1726 r. Krzysztofa Zdrodowskiego przeciw Grzegorzowi Pilaszkiewiczowi o pobicie siekierą i łopatą w rękę i głowę.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "225v\n"
            "Po wysłuchanej Inkwizycyi daje się dylacya do środy blisko przyszłej obiema stronom aby komplet sądowy w tej sprawie zasiadł...\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Jacobi Apostoli Anno 1726.\n"
            "Przed tymże Urzędem osobiście stanąwszy Krzysztof Zdrodowski [?] będąc dużo pobity od Uczciwego Grzegorza Pilaszkiewicza... "
            "łopatą także dużo zbił i w głowę i w rękę...\n"
            "Actum Coram Officio Advocatiali Feria 6ta in Vigilia Sancti Jacobi Apostoli 1726 Anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 460,
        "plik": "35_40_0_1_26_460_2063652.jpg",
        "pagina": "fol. 226r (226)",
        "rok": 1726,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Adam Potokowicz [Adam Potokowicz]; Matyjasz Kidacz [Kidacz]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Matyjasz Rudkowski [Rudkowski]",
        "opis_pozycji": "Dekret w sprawie Adama Potokowicza i żony przeciw Matyjaszowi Kidaczowi o dług 30 zł / 22 zł (nakaz oddania 8 zł po NMP w Rudowniczyn i rozliczenie komornego po 3 zł rocznie); początek obszernego dekretu w sprawie Kazimierza Pilaszkiewicza przeciw Matyjaszowi Rudkowskiemu (brak dowodu cudzołóstwa, ale nakaz ustąpienia Rudkowskiego ze wszystkimi ruchomościami i dobytkiem z gruntu i domu w ciągu roku, z podziałem żniwa na pół).",
        "kwoty_podatki": "30 zł; 22 zł; 8 zł; 3 zł rocznie",
        "transkrypcja": (
            "226\n"
            "W sprawie między Adamem Potokowiczem i Małżonką jego Aktorami a Pozwanym Matyjaszem Kidaczem o dług zł 30 / 22... "
            "Sąd nakazuje pozwanemu aby oddał po N.P.M. w Rudowniczyn zł ośm, złotych zaś 22 przepadają Aktorom za mieszkanie komorne...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Kazimierzem Pilaszkowiczem i Małżonką jego Aktorami a Pozwanym Panem Matyjaszem Rudkowskim o przenagabanie... "
            "na obiedwie strony nic słusznego nie pokazało... Więc aby pozwany ustąpił Aktorowi z wszystkimi swymi ruchomymi drobiazgami i dobytkiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 461,
        "plik": "35_40_0_1_26_461_2064230.jpg",
        "pagina": "fol. 226v (226v)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Matyjasz Rudkowski [Rudkowski]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]; Jan Więckowski [Więckowski?]; Jan Chordejowski [Chordejowski]; Jan Barankowicz [Barankowicz]; Jan Wiącek [Wiącek]; Szymon Wiatrek [Wiatr]; Jan Grymuza [Grymuza]",
        "opis_pozycji": "Zakończenie dekretu Pilaszkiewicza z Rudkowskim (zwrot taksowanych reparacji stodoły i grzywna na kościół tutejszy do zakrystii na lampę NMP Różańcowej – 6 funtów wosku); protestacja Jana Więckowskiego przeciw Janowi Chordejowskiemu o publiczne obelgi na sądzie; protestacja Jana Barankowicza przeciw Janowi Chordejowskiemu o wjechanie na pole i potrącenie konia i żony; zeznanie Szymona Wiatrka w sprawie Jana Wiącka o ogródek po ojcu i Janie Grymuzie.",
        "kwoty_podatki": "6 funtów wosku (do zakrystii)",
        "transkrypcja": (
            "226v\n"
            "reparacyi jako to stodoły... aby pozwany dał do kościoła tutejszego per medium do zakrystii y do kaplicy N.P.M. Różańcowej funtów wosku sześć.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem stanąwszy Pan Jan Więckowski [Więchowski?] protestował przeciw Sławetnemu Janowi Chordejowskiemu o publiczne obelgi na sądach...\n"
            "Sub Eodem Actu.\n"
            "Stanąwszy Jan Barankowicz solennie protestował przeciw Janowi Chordejowskiemu że wjechał na pole i konia zbił...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Uczciwego Jana Wiącka wysłuchana iest Inkwizycya: Uczciwy Szymon Wiatrek dobrowolnie zeznał że ogródek po ojcu swym... Jan Grymuza wziął i złotych pięć..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 462,
        "plik": "35_40_0_1_26_462_2064172.jpg",
        "pagina": "fol. 227r (227)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Inwentarz / Dekret",
        "osoby_i_podmioty": "Jan Wiącek [Wiącek]; Szymon Solecki [Solecki]; Matyjasz Rudkowski [Rudkowski]; Kazimierz Pilaszkiewicz [Pilaszkiewicz]",
        "opis_pozycji": "Zakończenie zeznania o ogródku sprzedanym Szymonowi Soleckiemu i odkupionym przez Jana Wiącka; szczegółowy spis przekazania dobytku i inwentarza (woły, krowy, jałowice, pług z żelazami, brony, świdry, chlew, stodoła, komora) przez Matyjasza Rudkowskiego Kazimierzowi Pilaszkiewiczowi po św. Annie 1726 r. w wykonaniu dekretu sądowego.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "227\n"
            "odebrał ten ogródek i przedał go Szymonowi Soleckiemu... żona poszła do Bychawy za mąż i u Soleckich ten ogródek odkupił nazad Jan Wiącek.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctae Annae 1726 Anno.\n"
            "Według Dekretu tak Wójtowskiego Radzieckiego y Ławniczego... aby Pan Rudkowski ustąpił Kazimierzowi Pilaszkiewiczowi z dożywocia swego...\n"
            "1mo Wołów parę i półtorej krowy z jałowicą iest już ustąpionych... 2do Pług z żelazami... 3tio Brona w której było gwoździ 16... 4to Łańcuch, świder... 5to Przybudował P. Rudkowski chlew przy chałupie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 463,
        "plik": "35_40_0_1_26_463_2063678.jpg",
        "pagina": "fol. 227v (227v)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Matyjasz Kidacz [Kidacz]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]; Jan Boguta [Boguta]; Jan Jardzyk [Jardzyk]; Wojciech Dubay [Dubay]; Stanisław Biegaj [Biegaj]",
        "opis_pozycji": "Zakończenie spisu podziałowego Rudkowskiego z Pilaszkiewiczem (podział konopi i warzywa); wyrok w sprawie Matyjasza Kidacza i jego córki przeciw Grzegorzowi Pilaszkiewiczowi o pobicie córki na weselu żony pozwanego (6 grzywien, 3 dni więzienia, przeprosiny); protestacja Jana Boguty przeciw Janowi Jardzykowi o uderzenie w gębę i piersi w dzień św. Ignacego 1726; początek inkwizycji Jana Boguty (świadek Wojciech Dubay).",
        "kwoty_podatki": "6 grzywien; 10 grzywien (wadium)",
        "transkrypcja": (
            "227v\n"
            "czynsz dworski powinni będą we dwie strony oddać...\n"
            "Actum Coram Officio Advocatiali Feria 2da in Crastino S. Jacobi Apostoli 1726 Anno.\n"
            "W sprawie między Uczciwym Matyjaszem Kidaczem i Córką jego Aktorami a Pozwanym Grzegorzem Pilaszkiewiczem o pobicie córki Aktora na weselu żony pozwanego... "
            "Sąd nakazuje aby pozwany dał grzywien 6... i więzienia trzy dni siedzieć...\n"
            "Sub Eodem Actu.\n"
            "Protestacya Uczciwego Jana Boguty przeciw Janowi Jardzykowi który protestanta uderzył dwa razy w gębę...\n"
            "Actum Feria 4ta ipso Festo S. Ignatii Confessoris Anno 1726.\n"
            "Inkwizycia Jana Boguty przeciw Janowi Jardzykowi: Testis Wojciech Dubay recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 464,
        "plik": "35_40_0_1_26_464_2064338.jpg",
        "pagina": "fol. 228r (228)",
        "rok": 1726,
        "kategoria": "Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Antoniowa Kowalczykowa [Kowalczykowa?]; Marcinowa Koza [Koza]; Michał Tkaczyk [Tkaczyk]; Tomasz Pająkowski [Pająkowski?]; Matyjasz Charay [Charay?]; Jędrzej Chmiel [Chmiel]; Tomasz Wólkowski [Wólkowski?]; Stanisław Dronka [Dronka?]",
        "opis_pozycji": "Obdukcja Antoniowej Kowalczykowej przeciw Marcinowej Kozinie po św. Ignacym 1726; obszerna obdukcja pracowitego Michała Tkaczyka ze wsi Wilkołaz po ciężkim pobiciu kijem i pięścią na kiermaszu/w karczmie w Stróży (obwiniony Tomasz Pająkowski ze wsi Stróży; opis bójki Matyjasza Charaja z Jędrzejem Chmielem); początek zeznania świadka Stanisława Dronki z Wilkołaza.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "228\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Ignatii 1726.\n"
            "Obducya Uczciwej Antoniowej [Kowalczykowej?] która pokazała rany: oko sinie lewe... temu pobiciu daje winę Marcinowej Kozinie.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Nativitatis B.M.V. [?] 1726.\n"
            "Obducya Pracowitego Michała Tkaczyka ze wsi Wilkołaza który pokazał rany... daje winę Tomaszowi [Pająkowskiemu?] ze wsi Stróży... "
            "Matyjasz Charay ze wsi Wilkołaza z Jędrzejem Chmielem w komorze... Pracowity Stanisław Dronka [?] ze wsi Wilkołaza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 465,
        "plik": "35_40_0_1_26_465_2063564.jpg",
        "pagina": "fol. 228v (228v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Obdukcja / Dekret",
        "osoby_i_podmioty": "Michał Tkaczyk [Tkaczyk]; Matyjasz Charay [Charay?]; Wojciech Pydka [Pydka?]; Jędrzej Chmiel [Chmiel]; Szymkowa Wdowa [Szymkowa Wdowa?]; Radaczowa [Radaczowa?]; Rotmistrz [Rotmistrz]",
        "opis_pozycji": "Zakończenie zeznania Stanisława Dronki z Wilkołaza; obdukcja pracowitego Wojciecha Pydki ze wsi Stróży przeciw Matyjaszowi Charajowi, Jędrzejowi Chmielowi i Michałowi Tkaczykowi; wyrok w sprawie Pana Namiestnika i kompanii rotmistrza polnego skarbu przeciw kobietom miejskim (Radaczowa, Szymkowa Wdowa) za obelgi rzucone na rotmistrza i rzucanie kamieniami w strażników miejskich (4 grzywny na zakrystię kościoła farnego i 2 na urząd).",
        "kwoty_podatki": "4 grzywny (2 do zakrystii, 2 dla sądu)",
        "transkrypcja": (
            "228v\n"
            "recognovit: że widziałem co Michał Tkaczyk przyszedłszy... podniósł z ziemi Matyjasza Charaja...\n"
            "Sub Eodem Actu.\n"
            "Obducya Pracowitego Wojciecha Pydki [?] ze wsi Stróży który pokazał rany... daje winę Wilkołazanom Matyjaszowi Charajowi, Jędrzejowi Chmielowi, Michałowi Tkaczykowi.\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum S. Bartholomaei Apostoli 1726.\n"
            "W sprawie między Imcią Panem Namiestnikiem i Kompanią deputowaną w sprawie Imci Pana Rotmistrza Polnego Skarbu... "
            "Szymkowa Wdowa... i Radaczowa... obrzucały kamieniami i słuchać nie chciały strażników miejskich... Sąd skazał aby grzywien dały 4 (per medium do zakrystii dwie, dwie dla sądu)."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 466,
        "plik": "35_40_0_1_26_466_2063567.jpg",
        "pagina": "fol. 229r (229)",
        "rok": 1726,
        "kategoria": "Dekret / Dylacja",
        "osoby_i_podmioty": "Radaczowa [Radaczowa?]; Szymkowa Wdowa [Szymkowa Wdowa?]; Walenty Salamon [Salamon]; Kazimierz Kępa [Kępa]; Kazimierz Tokarczyk [Tokarczyk]; Mikołaj Nowaczek [Nowaczek]",
        "opis_pozycji": "Zakończenie wyroku na Radaczową i Szymkową Wdowę (pręgierz, 4 grzywny pod chorągwią i przeprosiny rotmistrza); dylacja między Walentym Salamonem a Kazimierzem Kępą o stłuczenie przed św. Bartłomiejem 1726; wyrok w sprawie Kazimierza Tokarczyka przeciw Mikołajowi Nowaczkowi o wyciągnięcie poduszki spod ciężko chorej żony, która wkrótce zmarła (przed św. Augustynem 1726, nakaz zwrotu zastawu i 10 gr + poduszka).",
        "kwoty_podatki": "2 grzywny; 10 gr; 1 zł; 20 tynfów",
        "transkrypcja": (
            "229\n"
            "Radaczowej i Synowi... Szymkowa Wdowa ma pójść na dobrowolne więzienie... pod ciężkimi grzywnami y publiczną deprekacyą Imci Panu Rotmistrzowi...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sancti Bartholomaei Anno 1726.\n"
            "W sprawie między Walentym Salamonem a Kazimierzem Kępą o stłuczenie... daje się dylacya...\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da ante Festum S. Augustini Anno 1726.\n"
            "W sprawie między Kazimierzem Tokarczykiem Aktorem a Pozwanym Mikołajem Nowaczkiem o zastawę... pozwany spod Aktorki poduszki powyciągać kazał... z czego dziecię umarło..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 467,
        "plik": "35_40_0_1_26_467_2064264.jpg",
        "pagina": "fol. 229v (229v)",
        "rok": 1726,
        "kategoria": "Dekret / Wizja / Protestacja",
        "osoby_i_podmioty": "Kazimierz Tokarczyk [Tokarczyk]; Mikołaj Nowaczek [Nowaczek]; Antoni Nowacki [Nowacki]; Adam Potokowicz [Adam Potokowicz]; Andrzej Zdyb [Zdyb]; Jędrzej Jankowicz [Jankowicz]; Mikołaj Okoń [Okoń]; Jan Chordejowski [Chordejowski]",
        "opis_pozycji": "Zakończenie wyroku przeciw Mikołajowi Nowaczkowi (3 dni więzienia i zwrot płótna); wizja szkody w owsie spasionym przez bydło (2 kopy, deputaci Adam Potokowicz i Andrzej Zdyb dla Antoniego Nowackiego); protestacja podcechmistrza Jędrzeja Jankowicza przeciw cechmistrzowi Mikołajowi Okoniowi o nieodbywanie sądów cechowych; protestacja Antoniego Nowackiego i jego żony przeciw Janowi Chordejowskiemu po św. Augustynie 1726.",
        "kwoty_podatki": "2 kopy owsa (szkoda)",
        "transkrypcja": (
            "229v\n"
            "aby na więzienie poszedł... 3 dni... za płótno łokci pięć zapłacił...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między szkodą w owsie spasionym urosła wizya... do 2 kop...\n"
            "Sub Eodem Actu.\n"
            "Wizya szkody uczynionej w owsie u Antoniego Nowackiego: deputowani Adam Potokowicz i Andrzej Zdyb Ławnik.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem stanąwszy Jędrzej Jankowicz solennie się protestował przeciw Mikołajowi Okoniowi że Pan Cechmistrz nigdy nie chce do Cechu przychodzić...\n"
            "Actum Feria 6ta post Festum Sancti Augustini 1726.\n"
            "Antoni Nowacki z Małżonką swoją protestowali przeciw Janowi Chordejowskiemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 468,
        "plik": "35_40_0_1_26_468_2064294.jpg",
        "pagina": "fol. 230r (230)",
        "rok": 1726,
        "kategoria": "Dylacja / Protestacja / Obdukcja / Dekret",
        "osoby_i_podmioty": "Antoni Nowacki [Nowacki]; Marcin Koza [Marcin Koza]; Wojciech Tokarz [Tokarz]; Agnieszka Zdybowa [Zdybowa?]; Marcin Kępa [Kępa]; Stanisław Zysk [Zysk]; Ichim Dawidowicz [Ichim Dawidowicz]; Stanisław Balasa [Balasa]",
        "opis_pozycji": "Zakończenie protestacji Nowackiego o zniewagi; dylacja Antoniego Nowackiego przeciw Marcinowi Kozie przed Narodzeniem NMP 1726; protestacja ławnika Wojciecha Tokarza przeciw Agnieszce Zdybowej i jej synowi; obdukcja syna Marcina Kępy w wigilię Narodzenia NMP 1726 przeciw Stanisławowi Zyskowi o ciężkie pobicie kijem; początek procesu żyda Ichima Dawidowicza przeciw Stanisławowi Balasie po Podwyższeniu Krzyża Św. 1726 o skradzione żyto.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "230\n"
            "słowy nieuczciwymi protestanta zbeształ... mówiąc że cię zabiję...\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da ante Festum Nativitatis B.V.M. 1726.\n"
            "W sprawie Antoniego Nowackiego z Marcinem Kozą i małżonką jego daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Sławetny Wojciech Tokarz Ławnik solennie protestował przeciw Agnieszce [Zdybowej?] i synowi jej...\n"
            "Actum in Vigilia Nativitatis B.M.V. 1726.\n"
            "Obducya syna Uczciwego Marcina Kępy który pokazał rany... daje winę Stanisławowi Zyskowi...\n"
            "Actum Feria 6ta ante Festum Exaltationis S. Crucis 1726.\n"
            "W sprawie między Niewiernym Ichimem Dawidowiczem a Stanisławem Balasą o skradzione żyto..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 469,
        "plik": "35_40_0_1_26_469_2063589.jpg",
        "pagina": "fol. 230v (230v)",
        "rok": 1726,
        "kategoria": "Dekret / Dylacja / Kontumacja",
        "osoby_i_podmioty": "Ichim Dawidowicz [Ichim Dawidowicz]; Stanisław Balasa [Balasa]; Marcin Kępa [Kępa]; Stanisław Relianek [Relianek]; Bartosz Kładkowski [Kładkowski]; Stanisław Kidacz [Kidacz]",
        "opis_pozycji": "Wyrok w sprawie Ichima Dawidowicza przeciw Stanisławowi Balasie o kradzież 30 korcy żyta w winiarni (przysięga winiarza z żoną, zwrot za 14 korcy po 5 zł 10 gr, reszta po 9 zł za korzec, kara stania w kunie w dzień niedzielny od zaczęcia różańca aż po sumie z workiem zawieszonym nad nim); dylacja Marcina Kępy przeciw Stanisławowi Reliankowi; kara za niestawiennictwo (contumacia) Bartosza Kładkowskiego i Stanisława Kidacza.",
        "kwoty_podatki": "5 zł 10 gr / korzec; 9 zł / korzec; kara kuny pod kościołem z workiem",
        "transkrypcja": (
            "230v\n"
            "odebrano żyto korzec y pół... winiarz przyznał że wziął żyta korcy 6... niedostawało korcy 9... "
            "Sąd nakazuje aby Winiarz ze swą małżonką przysiągł... za korcy 17 Aktorowi po zł 5 gr 10... a na długie czasy po zł 9 za korzec... "
            "za popełniony występek aby w dzień niedzielny w kunie siedział od zaczęcia różańca aż po summie a nad nim worek będzie zawieszony.\n"
            "Sub Eodem Actu.\n"
            "W sprawie Marcina Kępy przeciw Stanisławowi Reliankowi daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Przypozwani Bartosz Kładkowski i Stanisław Kidacz nie stawili się: contumaces..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 470,
        "plik": "35_40_0_1_26_470_2063526.jpg",
        "pagina": "fol. 231r (231)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Zofia Kępkowa [Kępkowa?]; Stanisław Relianek [Relianek]; Adam Tokarczyk [Tokarczyk]; Michał Żminda [Żminda]; Laybuś Dawidowicz [Laybuś Dawidowicz]",
        "opis_pozycji": "Wyrok w sprawie Zofii Kępkowej przeciw Stanisławowi Reliankowi o dług 3 zł 20 gr (i przeciwne pretensje o 2 zł 10 gr, z nakazem uderzenia się w piersi przed Krucyfiksem przez pozwanego); rozliczenie tejże powódki z Adamem Tokarczykiem o 3 zł; protestacja po Narodzeniu NMP 1726 Michała Żmindy przeciw żydowi Laybusiowi Dawidowiczowi o zajechanie ulicy z końmi w nocy, pobicie i wyzwiska.",
        "kwoty_podatki": "3 zł 20 gr; 2 zł 10 gr; 3 zł",
        "transkrypcja": (
            "231\n"
            "Sub Eodem Actu 231.\n"
            "W sprawie między Niewiastą Kępkową [?] Aktorką a Pozwanym Stanisławem Reliankiem o dług zł 3 gr 20... "
            "Sąd nakazuje aby pozwany oddał zł 3 gr 20... i aby pozwany uderzył się pięścią w piersi przed Krucyfixem jako niewinien Aktorki.\n"
            "Sub Eodem Actu.\n"
            "Między tąże Aktorką a Adamem Tokarczykiem o dług... tylko zł 3 które obliguje się oddać...\n"
            "Actum in Crastino Nativitatis B.M.V. 1726 Anno.\n"
            "Przed tymże Urzędem Sławetny Michał Żminda solennie się protestował przeciw Niewiernemu Laybusiowi Dawidowiczowi obywatelowi kraśnickiemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 471,
        "plik": "35_40_0_1_26_471_2064320.jpg",
        "pagina": "fol. 231v (231v)",
        "rok": 1726,
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "osoby_i_podmioty": "Michał Żminda [Żminda]; Laybuś Dawidowicz [Laybuś Dawidowicz]; Marcin Kępa [Kępa]; Józef Olchowski [Olchowski]; Stanisław Relianek [Relianek]; Wojciech Zdyb [Zdyb]",
        "opis_pozycji": "Zakończenie protestacji Michała Żmindy przeciw Laybusiowi Dawidowiczowi (pogoń za koniem aż do browaru); inkwizycja Marcina Kępy przed św. Mateuszem 1726 (zeznanie Józefa Olchowskiego o wybiegnięciu Stanisława Relianka z kamieniami i biciu chłopca kijem przy pasieniu bydła); wyrok przeciw Stanisławowi Reliankowi za pobicie chłopca Marcina Kępy (2 zł na leki i koszty, zakaz wypasania w owsie, wzmianka o Wojciechu Zdybie).",
        "kwoty_podatki": "2 zł (na leki)",
        "transkrypcja": (
            "231v\n"
            "wyzwał... uciekał przed nim... gonił aż do drugiego browaru.\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum San. Matthaei Apostoli 1726.\n"
            "Na instancyą Uczciwego Marcina Kępy wysłuchana Inkwizycya:\n"
            "1mus Testis Józef Olchowski recognovit: Że Stanisław z kamieniami z dworu skoczył... chłopca Marcinowego... własnym kijem wziąwszy go bił...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Marcinem Kępą Aktorem a Stanisławem Reliankiem o pobicie chłopca... "
            "Sąd nakazuje aby pozwany dał chłopcu za cierpliwość zł 2... a Wojciech Zdyb..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 472,
        "plik": "35_40_0_1_26_472_2064283.jpg",
        "pagina": "fol. 232r (232)",
        "rok": 1726,
        "kategoria": "Protestacja",
        "osoby_i_podmioty": "Szmul Jakubowicz [Szmul Jakubowicz?]; Herszko Jakubowicz [Herszko Jakubowicz?]; Abram [Abram]; Mandel [Mandel]; Stanowski [Stanowski]; Andrzej Trojczak [Trojczak]; Stanisław Biegaj [Biegaj]",
        "opis_pozycji": "Protestacja żydów przed Podwyższeniem Krzyża Św. 1726 przeciw Abramowi i jego synowi Mandlowi o wybicie okien, pobicie i rozbicie domu (ocalenie przez przybyłego pana rotmistrza Stanowskiego); protestacja Andrzeja Trojczaka przeciw Stanisławowi Biegajowi o zatrzymanie 14 zł ze spadku po ojcu i 30 zł kosztów pogrzebu.",
        "kwoty_podatki": "14 zł; 30 zł (koszty pogrzebu)",
        "transkrypcja": (
            "232\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Crucis 1726 Anno.\n"
            "Przed tymże Urzędem personaliter stanąwszy Żydzi tutejsi protestowali się przeciw Abramowi y synowi jego Mandlowi... "
            "w domu jego okna powybijali... Pan Rotmistrz Stanowski przyszedł...\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem stanąwszy Uczciwy Andrzej Trojczak quondam obywatel kraśnicki solennie się protestował przeciw Stanisławowi Biegajowi o dywizyą gruntu... "
            "aby każdemu sukcesorowi dał zł 14... kiedy ojciec nasz miał pogrzeb wydałem zł 30..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 473,
        "plik": "35_40_0_1_26_473_2063614.jpg",
        "pagina": "fol. 232v (232v)",
        "rok": 1726,
        "kategoria": "Taksacja / Wizja / Protestacja",
        "osoby_i_podmioty": "Stanisław Balasa [Balasa]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]; Marcin Cwoka [Cwoka]; Wojciech Grzankowicz [Grzankowicz?]; Jędrzej Borowski [Borowski]",
        "opis_pozycji": "Zakończenie skargi Andrzeja Trojczaka (spadek po siostrze i dzieciach); taksacja przed św. Mateuszem 1726 r. ruchomości Stanisława Balasy (kontusz błękitny za 22 zł, żupan za 2 zł, kożuch, płachta, kocioł za 24 zł, chałupka zrujnowana za 12 zł — na dług 93 zł 15 gr, w tym kosa za 5 zł, żyta 4 korce po 9 zł); wizja szkody w tatarce Marcina Cwoki (6 kop snopów, podejrzenie o złą wolę Wojciecha Grzankowicza); protestacja Jędrzeja Borowskiego z konsensu szewskiego przeciw cechmistrzowi.",
        "kwoty_podatki": "taksa Balasy: 22 + 2 + 24 + 12 zł na dług 93 zł 15 gr (żyto po 9 zł/korzec)",
        "transkrypcja": (
            "232v\n"
            "siostry mojej najmłodszej... po 14 zł...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum S. Matthaei 1726 Anno.\n"
            "Taxa rzeczy Uczciwego Stanisława Balasy: kontusz błękitny za zł 22, żupan zł 2, kożuch stary zł 2, płachta za 1 zł, kocioł zł 24, chałupka zrujnowana... "
            "Zostaje się długu zł 93 gr 15... żyta 4 korce po zł 9.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum San. Michaelis 1726 Anno.\n"
            "Wizya szkody w tatarce... Sławetni Wojciech Tokarz, Jakub Zysk Ławnicy, Andrzej Sadowski Pisarz u Marcina Cwoki kóp snopów 6... daje winę Wojciechowi [Grzankowiczowi?]...\n"
            "Sub Eodem Actu.\n"
            "Jędrzej Borowski z konsensu szewskiego protestował się przeciw Panu Cechmistrzowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 474,
        "plik": "35_40_0_1_26_474_2064222.jpg",
        "pagina": "fol. 233r (233)",
        "rok": 1726,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Elżbieta Macałowa [Macałowa]; Michał Żminda [Żminda]; Grzegorz Gucki [Gucki]; Kazimierz Barankowicz [Barankowicz]; Jan Chordejowski [Chordejowski]; Jan Barankowicz [Barankowicz]",
        "opis_pozycji": "Wyrok przed św. Michałem 1726 r. w sprawie Elżbiety Macałowej wdowy przeciw Michałowi Żmindzie o ogródek Ruciński (zapisany na 40 zł przez nieboszczyka Grzegorza Guckiego dziada pozwanego przed 32 laty, zasądzona połowa sumy); protestacja po św. Michale 1726 r. Kazimierza Barankowicza przeciw Janowi Chordejowskiemu o publiczne wyzwanie od złodziei wraz z bratem Janem Barankowiczem.",
        "kwoty_podatki": "40 zł (zapis sprzed 32 lat); połowa sumy",
        "transkrypcja": (
            "233\n"
            "Actum Coram Officio Composito Feria 5ta ante Festum Sancti Michaelis 1726.\n"
            "W sprawie między Elżbietą Macałową Wdową Aktorką a Pozwanym Michałem Żmindą o ogródek Ruciński nazwany, "
            "na który dał Nieboszczyk Grzegorz Gucki Dziad pozwanego złotych czterdzieści przed lat 32... Sąd nakazuje aby się pozwany połową tej summy kontentował.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sancti Michaelis 1726 Anno.\n"
            "Przed tenże Urząd stanąwszy Sławetny Kazimierz Barankowicz solennie się protestował przeciw Janowi Chordejowskiemu, "
            "że Jan Chordejowski zadał złodziejstwo protestantowi i bratu jego Janowi Barankowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 475,
        "plik": "35_40_0_1_26_475_2063624.jpg",
        "pagina": "fol. 233v (233v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dylacja / Manifestacja",
        "osoby_i_podmioty": "Antoni Nowacki [Nowacki]; Jan Chordejowski [Chordejowski]; Zofia Kępina [Kępina]; Józefowa Słomina [Słomina?]; Jan Barankowicz [Barankowicz]",
        "opis_pozycji": "Inkwizycja Antoniego Nowackiego przed św. Franciszkiem 1726 przeciw Janowi Chordejowskiemu (zeznanie Zofii Kępiny o zakupie mięsa u Józefowej Słominy na jarmarku i zabraniu postronka żydówce przez Chordejowskiego); dylacja Antoniego Nowackiego z Janem Chordejowskim o zabranie mięsa; manifestacja Jana Chordejowskiego przeciw Janowi Barankowiczowi oraz wzajemne protestacje Nowackiego z Chordejowskim o kradzież postronka i obrzka.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "233v\n"
            "Actum Coram Officio Advocatiali Feria 5ta ante Festum S. Francisci Anno 1726.\n"
            "Na instancyą Antoniego Nowackiego wysłuchana iest Inkwizycya przeciw Janowi Chordejowskiemu:\n"
            "Uczciwa Zofia Kępina recognovit: Żem chodziła z Chordejowskim na jarmark do Józefowej Słominy [?]... Chordejowski wziął od krowy postronek żydówce...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Antonim Nowackim a Janem Chordejowskim o mięsa zabranie daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Sławetny Jan Chordejowski manifestował się przeciw Janowi Barankowiczowi...\n"
            "Sub Eodem Actu.\n"
            "Antoni Nowacki z Małżonką swoją protestowali przeciw Janowi Chordejowskiemu o zadanie kradzieży..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 476)), "Błąd ciągłości numeracji skanów 1..475"

with open("main_data_j26_part19.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j26_part19.json: łącznie {len(main_data)} skanów (dodano {len(nowe_skany)} nowych).")
