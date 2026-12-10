#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 31 (skany 101-125 z 497, pag. 48v-60v, lata 1739-1740).
Łączy rekordy Partii 1-4 (#1-#100) z nowymi rekordami (#101-#125) do main_data_j31_part5.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part4.json", "r", encoding="utf-8") as f:
    part4 = json.load(f)

records_part5 = [
    {
        "nr_skanu": "101",
        "pagina": "pag. 48v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Stanisławowa Rządkowska (Uczciwa, wdowa, protestantka); Tomaszowa Młynarczykowa (Uczciwa, pozwana); "
            "Tomasz Młynarczyk (Uczciwy, pozwany / obdukowany); Mikołaj Grzymek (Sławetny, pozwany); Krzysztof Grzymek (Sławetny, pozwany)"
        ),
        "kategoria": "Protestacja / Obdukcja pobicia",
        "opis_sprawy": "Dwa wpisy z przełomu sierpnia i września 1739 r.: 1) protestacja z 20 sierpnia 1739 r. wdowy Stanisławowej Rządkowskiej przeciw Tomaszowej Młynarczykowej o pobicie pięściami w głowę i w gębę oraz targanie za włosy (z powodu dziewczyny, która wlazła na gruszkę protestantki i trzęsła ją świniom), a także przeciw Tomaszowi Młynarczykowi o gnojenie stodoły, rozebranie komory w stodole i wywiezienie konopi; 2) początek obdukcji z 1 września 1739 r. (po św. Idzim) Tomasza Młynarczyka pobitego kijem po plecach w nocy, oskarżającego braci rodzonych Mikołaja i Krzysztofa Grzymków (dokończenie na pag. 49).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "48v\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Stanisławowa Rządkowska Wdowa Solennie się z wielkim żalem protestowała przeciw Uczciwey Tomaszowey Młynarczykowey iż ona zapomniawszy bojaźni Bożey y miłości bliźniego protestantkę zbiła pięściami w głowę w gębę y w kark za włosy rozczepiwszy targała od którego uderzenia krew z nosa szła ato z tey racyi było to pobicie że Młynarczykowey dziewczyna wlazła na gruszkę protestantczynę y gruszki trzęsła świniom swoim protestantka poczęła dziewczynie mówić aby tego nie czyniła, na to Młynarczykowa wypadłszy y zbiła na co protestantka ma świadectwo taż protestantka protestuje przeciw Uczciwemu Tomaszowi Młynarczykowi że iey stodołę gnoi iako spodem tak y z wierzchu y komorkę w stodole rozebrał y drzewo nie wie gdzie podział także y o gnóy protestowała że się do miłosierdzia Bożego zebrał a nie dał iey go na konopie brać ale go wywiózł na swoie pole.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria... [post Festum Sancti Egidii] Abbatis pxa 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Tomasz Młynarczyk będąc ciężko zbitym na różne rany po plecach kijem który takowe pokazał razy: oczy obie sine zapuchłe y krwią zaszłe na lewy nos ten na powiece wierzchney y spodniey drapow dwa, twarz wszystka opuchła sinia y krwią zaszła po naybardziey iagody na plecach y łopatce siniaków dwa któremu pobiciu daię winę Sław: Mikołaiowi y Krzysztofowi Grzymkom Braci rodzonym którzy obduktanta dogoniwszy na polu idącego do chałupy swoiey bili y żonę obduktantową..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "102",
        "pagina": "pag. 49",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (obdukowany / instygator); Mikołaj Grzymek (pozwany); Krzysztof Grzymek (pozwany); "
            "Maciej Wilczek (przedmieszczanin kraśnicki, taksator); Szymon Kołtoniak (przedmieszczanin kraśnicki, taksator); "
            "Antoni Szewczyk (parobek Wojciechowej Kaweyskiej, pozwany); Wojciechowa Kaweyska (wdowa); "
            "JMć Pan Politański (poszkodowany w owsie); Grzegorz Płaszczewicz [Grzegorz Płaszczenkowicz?] (Sławetny, pozwany); "
            "Józef Latosiewicz (Sławetny, poszkodowany w tatarce); Wojciech Wilczyński (Sławetny, pozwany); Andrzej Boguta (Uczciwy, pozwany); "
            "Mikołaj Przepał (pracowity, ze wsi Budzyna, świadek)"
        ),
        "kategoria": "Wizje szkód polowych / Inkwizycja",
        "opis_sprawy": "Pięć wpisów z września 1739 r.: 1) dokończenie obdukcji Tomasza Młynarczyka; 2) wizja szkody w owsie (18 snopów na niwce Stargorskiej) przez Macieja Wilczka i Szymona Kołtoniaka — wina przypisana Antoniemu Szewczykowi parobkowi wdowy Kaweyskiej; 3) wizja szkody w owsie JMci Pana Politańskiego (5 snopów) — wina przypisana Grzegorzowi Płaszczewiczowi; 4) wizja szkody w tatarce Józefa Latosiewicza (6 snopów) — wina przypisana Wojciechowi Wilczyńskiemu, Grzegorzowi Płaszczewiczowi i Andrzejowi Bogucie; 5) początek inkwizycji z 2 września 1739 r. na instancję Tomasza Młynarczyka — świadek pracowity Mikołaj Przepał ze wsi Budzyna (dokończenie na pag. 49v).",
        "kwoty_i_podatki": "18 snopów owsa, 5 snopów owsa, 6 snopów tatarki (szkody polowe)",
        "transkrypcja": (
            "49.\n"
            "...za włosy pochwyciwszy prowadził ią prawie iako przez staję pola, na ten hałas przybiegła żona iakubowa [? Tomaszowa] Młynarczykowa, Sław: Mikołay Grzymek onegoż pochwyciwszy za ramię kijem po plecach bił mówiąc swoiey żonie do domu idź.\n"
            "Sub Eodem Actu\n"
            "Wizya Szkody w Owsie poczynioney do którey szkody wychodzili Uczciwi Maciey Wilczek y Szymon Kołtoniak Przedmieszczanie Krasniccy którzy szkody uznali snopów w niwce Stargorskiey snopów 18 y iak w tymże owsie było więcey szkody ale iey nie miarkowali którey szkodzie dali winę Antoniemu Szewczykowi parobkowi Woyciechowey Kaweyskiey Wdowy.\n"
            "Sub Eodem Actu\n"
            "Wizya Szkody w Owsie JM Pana Politańskiego którzy szkody uznali mężow pięciu snopkow 5 którey szkodzie dali winę Sław: Grzegorzowi Płaszczewiczowi [Płaszczenkowiczowi?] w którym owsie JM Pan Politański zajął woły y krowy.\n"
            "Sub Eodem Actu\n"
            "Wizya w Tatarce Sławetnego Jozefa Latosiewicza którzy szkody uznali Ciż Mężowie snopow półkopy [6?] którey szkodzie dali winę Sławetnym Woyciechowi Wilczyńskiemu y Grzegorzowi Płaszczewiczowi y Uczciwemu Andrzejowi Bogucie którym pomienionego Latosiewicza z teyże tatarki zaganiała do domu ich świnie y oświadczała niemiż samemi prosząc ich aby więcey nie puszczali.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sancti Egidii Abbatis 1739no Anno\n"
            "Na Instancyą Uczciwego Tomasza Młynarczyka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor talis:\n"
            "1mus Testis Pracowity Mikołay Przepał ze wsi Budzyna..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "103",
        "pagina": "pag. 49v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Mikołaj Przepał (ze wsi Budzyna, świadek); Tomasz Młynarczyk (instygator z żoną); "
            "Krzysztof Grzymek (pozwany); Mikołaj Grzymek (pozwany); Wawrzyniec Sołoniak (wspomniany); Stanisław Sidacz (wspomniany); "
            "Stanisławowa Bałassina (Uczciwa, świadek); Jakub Troyczak (wspomniany); Szymon Winiarz (wspomniany)"
        ),
        "kategoria": "Inkwizycja / Dekret dylacyjny",
        "opis_sprawy": "Dwa wpisy z 2 września 1739 r.: 1) dokończenie zeznań Mikołaja Przepała z Budzyna (jak bracia Krzysztof i Mikołaj Grzymkowie wyłamali żerdzie w płotach Wawrzyńca Sołoniaka i Stanisława Sidacza, dogonili Tomasza Młynarczyka na niwie Modrzeńskiej i zbili go oraz jego żonę kijem kilkanaście razy) oraz zeznanie 2. świadka Uczciwej Stanisławowej Bałassiny o bójce w gospodzie na Stróżce, gdzie pili Krzysztof Grzymek, Jakub Troyczak, Szymon Winiarz z żoną i Tomasz Młynarczyk z żoną; 2) dekret dylacyjny do piątku na stawienie świadectwa przez obie strony.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "49v\n"
            "...tacto pectore recognovit iż koło mnie przeszedł Tomasz Młynarczyk y rzekł niech będzie pochwalony Jezus Chrystus y poszedł sobie ścieżką w górę z żoną w krótkim czasie biegnie za nim Krzysztof Grzymek y wołał poczekay hultaju sprawię cię y ułomał żerdź z płotu Wawrzyńca Sołoniaka y biegt za nim dogonił go na niwie Modrzeństowskiey tam się pochwycili nie długim czasem biegnie Mikołay Grzymek y ułomał żerdź z płotu Stanisława Sidacza, Krzysztof Grzymek rzucił się z Młynarczykiem a Mikołay brat potym Mikołay przyszedł bić uchwycił Młynarczyka a Krzysztof potym bił samą zaś Młynarczykową za włosy mąż broniący potym padł Krzysztof Grzymek a Mikołay Grzymek kijem uderzył kilkanaście razy mówiąc do domu a żona nie rób hałasu.\n"
            "2dus Testis Uczciwa Stanisławowa Bałassina to zeznała iż będąc w gospodzie na Struszkiey tam gorzałkę pili Krzysztof Grzymek, Jakub Troyczak, Szymon Winiarz z żoną y Tomasz Młynarczyk z żoną tego nie wiem z iakiego świata rzeczy koło ciekłych przemiawiali swoiey rzeczy dwoje Krzysztof Grzymek odpowiedział Młynarczykowi y twoy dobytek chodzi tam się poczęli znieważać Młynarczykowa pierwey uderzyła Krzysztofa Grzymka y Krzysztof ią na powtór uderzył y w tym się zerwali obie do siebie Tomasz Młynarczyk za żonę zdjąwszy się znowu z Krzysztofem pochwycili.\n"
            "Sub Eodem Actu\n"
            "Ponieważ Strony Obiedwie świadectwa nie stawili przy których się obydwie wzięły więc w tey sprawie daie się dylacya do Piątku blisko przyszłego aby strony świadectwo stawili y sami aby bez pozwu pod temi terminami stawali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "104",
        "pagina": "pag. 50",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (Uczciwy, z żoną); Mikołaj Grzymek (Sławetny); Krzysztof Grzymek (Sławetny); "
            "Szymon Winiarz (Uczciwy, wspomniany)"
        ),
        "kategoria": "Komplanacja / Ugoda sądowa",
        "opis_sprawy": "Dwa wpisy z września 1739 r.: 1) komplanacja z 4 września 1739 r. (piątek po św. Idzim) między Tomaszem Młynarczykiem z małżonką a braćmi rodzonymi Mikołajem i Krzysztofem Grzymkami — bracia Grzymkowie zapłacą Młynarczykowi 6 zł kosztów prawnych i mieszkania, przeproszą się wzajemnie pod vadium 12 grzywien (po połowie stronie i sądowi) oraz 2 niedziel więzienia; Tomasz Młynarczyk zastrzega sobie prawo osobne z Szymonem Winiarzem; 2) nagłówek sesji z 16 września 1739 r. (środa po Podwyższeniu Krzyża Św., ciąg dalszy na pag. 50v).",
        "kwoty_i_podatki": "6 zł kosztów prawnych; vadium 12 grzywien (po połowie stronie i sądowi)",
        "transkrypcja": (
            "50.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Egidii Abbatis pxa 1739no Anno\n"
            "Między Uczciwym Tomaszem Młynarczykiem y Małżonką iego z iedney a między Sławetnymi y Uczciwymi Mikołajem y Krzysztofem Grzymkami z drugiey strony Komplanacya w niżey opisany sposób. Iż będąc pobitym razami suchemi a żadney rany nie mając pomieniony Tomasz Młynarczyk za które pobicie sami zgodnie przystąpiwszy do zgody pomienieni wyżey za ręce wziąwszy się zgodzili się między sobą aby Grzymkowie bracia rodzeni dali pomienionemu Tomaszowi Młynarczykowi za iego pobicie koszta prawnego y mieszkania złotych sześć przy których odebraniu przeprosili się tak iż już do siebie żadney urazy nie mają, y mieć na potym deklaruią strony obiedwie. A inquantum by przy szłego czasu na potym mieli się o tęż samą akcyą zwadzić się albo się mścić ieden na drugim ta strona ma dać nieodpuszczonych grzywien 12 które się ma ią dostać per medium parti et Iudicio y więzienia siedzieć niedziel dwie. Tomasz Młynarczyk lubo się zgodził z pomienionemi Grzymkami iednakże sobie zostawił prawo ażeby miał przyszłego czasu z Uczciwym Szymonem Winiarzem w Urzędzie karać gdyż żadney nie miał pretensyi do niego a wmieszał do pierwszey akcyi na gospodzie.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Exaltationis Sanctae Crucis Proxima 1739 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "105",
        "pagina": "pag. 50v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Wojciech Koza (Uczciwy, aktor); Paweł Wiątek [Paweł Wiatek?] (Uczciwy, pozwany); Józef Jazdzik (wspomniany); "
            "Wawrzyniec Sołoniak (Uczciwy, protestant); Piotrowa Potokowiczowa (Sławetna, pozwana); Piotr Potokowicz (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret gruntowy / Protestacja i Ugoda",
        "opis_sprawy": "Trzy wpisy z 16 września 1739 r.: 1) dekret w sprawie Wojciecha Kozy przeciw Pawłowi Wiatkowi o groch na sznurze przyorany i zasiany owsem przez pozwanego — sąd nakazuje podział zasiewu (2 części aktorowi, 1 część pozwanemu, od sznura Józefa Jazdzika), opłacenie czynszu dworskiego przez aktora i kosztów po połowie; 2) protestacja Wawrzyńca Sołoniaka przeciw Sławetnej Piotrowej Potokowiczowej o wyzwiska ('wy psy złodzieje żeście owies pokradli'); 3) ugoda między Wawrzyńcem Sołoniakiem a Piotrem Potokowiczem (żona Potokowicza przeprosiła Sołoniaka, vadium 10 grzywien i tydzień więzienia na przyszłość, dokończenie na pag. 51).",
        "kwoty_i_podatki": "Czynsz dworski + koszta prawne po połowie; vadium 10 grzywien",
        "transkrypcja": (
            "50v\n"
            "W sprawie y Akcyj między Uczciwym Woyciechem Kozą Aktorem a Pozwanym Uczciwym Pawłem Wiatkiem ato ratione że Aktor wsiał groch na sznurze który trzymał pozwany tenże groch pozwany przyorawszy posiał owsem y zawlókł co Sąd zmiarkowawszy że strony obie naspor uczyniły za co by winę Sądowi popadły którą winę Sąd im daruie y między niemi takowe pomiarkowanie czyni ażeby Aktor dwie części tego zasiewu wziął a pozwany część iednę a żeby się między zagonami wzdłuż brali. Pozwanemu Sąd nakazuie ażeby tę część brał od sznura Jozefa Jazdzika ato zaś pozwany zorał y zawlókł za które oranie y włóczenie ażeby Aktor jego czynsz dworski zapłacił koszta prawne ażeby wespół płacili ponieważ obie strony winni.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Wawrzyniec Sołoniak z wielkim żalem solennie protestował przeciw Sław: Piotrowey Potokowiczowey która protestanta słowy nieuczciwemi beszcześciła mówiąc wy psy złodzieje żeście owies pokradli nie dosyć coście z postronkami po niego zaszli ale lepiey było wozem zajechać y zabrać.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Wawrzyńcem Sołoniakiem y Sławetnym Piotrem Potokowiczem stała się ugoda w tey Akcyi że Sławetnego Piotra Potokowicza małżonka zadała była że iey owsa snopkow wziął kilka y swemi świniami ten owies spasł czego mu niedokazała nie mogła gdyż się omyłka że zamiast za które zadanie a niedokazanie gdyż prawda tego nie była uczynioną przeprosiła pomienionego Wawrzyńca Sołoniaka między sobą końcem tego na potym zakładają się in..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "106",
        "pagina": "pag. 51",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Wawrzyniec Sołoniak (aktor); Piotr Potokowicz (pozwany); "
            "Wojciech Chudzik (pracowity, ze wsi Skorczyc, protestant); Marcin Zdyb (Uczciwy, pozwany); Dominik Młynarski (Uczciwy, wspomniany); "
            "Wojciech Wardęga (Uczciwy, sprzedający); Tomasz Rachoń (Uczciwy, nabywca); Krystyna Rachoniowa (żona Tomasza Rachonia); "
            "Jędrzejowa Wardężyna (sąsiadka); Wojciech Szadzikowski [Wojciech Szadziłowski?] (sąsiad); "
            "Benedykt Strzałkowski (burmistrz); Szymon Marszałek (deputat N.S.T.); Józef Latosiewicz (ławnik); Andrzej Sadowski (pisarz); sługa miejski"
        ),
        "kategoria": "Ugoda / Protestacja o kradzież / Intromisja nieruchomości",
        "opis_sprawy": "Trzy wpisy z października 1739 r.: 1) dokończenie ugody W. Sołoniaka z P. Potokowiczem (vadium 10 grzywien i tydzień więzienia); 2) protestacja z 12 października 1739 r. (poniedziałek przed św. Jadwigą) pracowitego Wojciecha Chudzika ze wsi Skorczyc przeciw Marcinowi Zdybowi o pas kałamaykowy zginiony na noclegu u Dominika Młynarskiego, który to pas znalazł się u Zdyba; 3) intromisja z 15 października 1739 r. (w dzień św. Jadwigi) ćwierci pola zwanej Wardężyńska z chałupką, sadzikiem i ogrodem (między miedzami Jędrzejowej Wardężyny i Wojciecha Szadzikowskiego), sprzedanej przez Wojciecha Wardęgę Tomaszowi Rachoniowi i żonie jego Krystynie za 40 zł — wwiązanie pod zieloną rózgą przez burmistrza Benedykta Strzałkowskiego, deputata Szymona Marszałka, ławnika Józefa Latosiewicza, pisarza Andrzeja Sadowskiego i sługę miejskiego.",
        "kwoty_i_podatki": "Vadium 10 grzywien; 40 zł za ćwierć pola Wardężyńską z chałupką",
        "transkrypcja": (
            "51.\n"
            "...quantum by miał mu zadawać powinien będzie grzywien dać grzywien 10 per medium parti et Iudicio y więzienia tydzień siedzieć.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Hedvigis pxa 1739 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy pracowity Woyciech Chudzik ze Wsi Skorczyc Solennie się protestował przeciw Uczciwemu Marcinowi Zdybowi iż protestant porzucił pas kałamaykowy w przeszłey u pomienionego Zdyba a ten pas na noclegu nocującemu protestantowi u Uczciwego Dominika Młynarskiego ukradziono czego protestant dochodzić chce Urzędnie iakim sposobem ten pas dostał się do pomienionego Zdyba.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ipso Festo Sanctae Hedvigis Virginis pxa 1739 Anno\n"
            "Intromissya ćwierci pola nazwaney Wardężyńska z Chałupką niewielką z sadzikiem y ogrodem do tey ćwierci należącym między miedzami z iedney Uczciwey Jędrzejowey Wardężyney ćwierci Wawrzyńskiey z drugiey strony Woyciecha Szadzikowskiego leżąca którą ćwierć pola przedał Uczciwy Woyciech Wardęga Uczciwemu Tomaszowi Rachoniowi y Krystynie Małżonce iego y ich sukcesorom czasy wiecznemi za summę złotych czterdzieści dat darował y wiecznemi czasy zrezygnował rekursu. Intromittujący byli Sławetni Mężowie Benedykt Strzałkowski Burmistrz, Szymon Marszałek Deputat N.S.T., Jozef Latosiewicz Ławnik, Andrzey Sadowski Pisarz którzy podług prawa Maydeburskiego wwiązali przez Opatrznego Sługę Mieyskiego pod zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "107",
        "pagina": "pag. 51v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Bartłomiej Zdyb (Uczciwy, pozwany); Wojciech Chudzik (ze wsi Skorczyc, instygator); "
            "Antoni Stachowicz (młodzianek w kunszcie szewskim u M. Sołoniaka); Michał Sołoniak (Uczciwy, mistrz szewski); "
            "Jan Chordejowski (Sławetny, protestant); Michał Grymuza (Sławetny, pozwany z żoną); Kazimierzowa Stachowiczowa (pozwana)"
        ),
        "kategoria": "Zeznanie o kradzieży pasa / Protestacja",
        "opis_sprawy": "Dwa wpisy z października 1739 r.: 1) zeznanie z 16 października 1739 r. (piątek po św. Jadwidze) Bartłomieja Zdyba na instancję Wojciecha Chudzika ze Skorczyc, że pas kałamaykowy kupił za 1 zł 15 gr od młodzianka Antoniego Stachowicza terminującego w kunszcie szewskim u Michała Sołoniaka (który twierdził, że znalazł pas nocą w bramie lubelskiej); 2) protestacja z 19 października 1739 r. (poniedziałek po św. Łukaszu) Sławetnego Jana Chordejowskiego przeciw Sławetnemu Michałowi Grymuzie z żoną i Kazimierzowej Stachowiczowej o zaległe 5 zł z 20 zł za furę śliw oraz o pobicie przy upominaniu się o zapłatę.",
        "kwoty_i_podatki": "1 zł 15 gr za pas; 20 zł za furę śliw (15 zł zapłacone, 5 zł zaległe)",
        "transkrypcja": (
            "51v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Sanctae Hedwigis Virginis pxa 1739 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Bartłomiey Zdyb będąc pozwanym zeznał na instancyą pracowitego Woyciecha Chudzika ze wsi Skorczyc zeznał żem ia ten pas kupił u Antoniego Stachowicza młodzianka który na ten czas terminował w kunszcie szewskim u Uczciwego Michała Sołoniackiego któremu dał za ten pas złoty ieden y groszy 15, powiadając tenże Antoni Stachowicz żem ten pas w Bramie Lubelskiey w nocy nogami namacał zaś pomieniony Woyciech Chudzik powiada że mi ten pas ukradziono na noclegu u Dominika Młynarskiego.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras. Feria Secunda post Festum Sancti Lucae Evangelistae pxa 1739\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Jan Chordejowski solennie się protestował przeciw Michałowi Grymuzie iż on zapomniawszy bojaźni Bożey y miłości bliźniego że protestant swą własną pracą zarobiwszy pomienionemu Michałowi Grymuzie y iego małżonce furę śliw na którey było korcy pięć za którey 5 korcy zgodził się protestant z Michałem Grymuzą y iego małżonką za złotych 20 na które zł 20 wziął protestant zło: 15 o których pięć protestant upominając się pomienionym Grymuzom małżonkom do ciężkiey konfuzyi przyprowadzili by tłukąc y pobili iako iego y małżonkę iego, Kazimierzową Stachowiczową także na to że protestanta słowa nieuczciwe ty kurwo bestyo tłukąc y pchnęła ią aż padła z ławy którey złoty spadło wszystko co miała na głowie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "108",
        "pagina": "pag. 52",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jan Chordejowski (Sławetny, aktor z żoną); Michał Grymuza (Sławetny, pozwany); Kazimierz Stachowicz (Uczciwy, pozwany z żoną); "
            "Jakub Latosiewicz (pracowity, ze wsi Pasieki, aktor); Jakub Troyczak (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o dług i pobicie / Dylacja",
        "opis_sprawy": "Dwa wpisy z przełomu października i listopada 1739 r.: 1) dekret z 31 października 1739 r. (sobota po śś. Szymonie i Judzie) w sprawie Jana Chordejowskiego przeciw Michałowi Grymuzie i Kazimierzowi Stachowiczowi — Grymuza ma dopłacić za śliwy i gruszki brakujące 5 zł (po 2 zł 15 gr w dwóch ratach), a Kazimierz Stachowicz za pobicie przez swą żonę ma przeprosić aktora z małżonką, zwrócić koszta prawne, zapłacić grzywnę sądowi i siedzieć dzień w więzieniu; 2) początek sprawy z 18 listopada 1739 r. (środa przed św. Elżbietą) pracowitego Jakuba Latosiewicza ze wsi Pasieki przeciw Jakubowi Troyczakowi o zaginioną radlicę (dokończenie na pag. 52v).",
        "kwoty_i_podatki": "5 zł dopłaty za owoce (2 raty po 2 zł 15 gr); grzywna sądowi + koszta prawne",
        "transkrypcja": (
            "52.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sanctorum Simonis et Judae Apostolorum pxa 1739\n"
            "W sprawie y Akcyj między Sław: Janem Chordejowskim Aktorem a Pozwanemi Sławetnym Michałem Grymuzą y Uczciwym Kazimierzem Stachowiczem ato ratione zapłacenia za śliwy które Michał Grymuza wziął od Aktora owocu według powieści Aktora za złotych 20 na co pozwany przyznał że nie było śliw tylko korcy dwa gruszek przy czym pozwany że było półszósty ćwierci na te zł 20 wziął Aktor od pozwanego zło: 15 a lubo pozwany powiada że gruszki pogniły y nie mógł ich zbyć o które gruszki zataił się przed Aktorem y te gruszki prezentuje przed nim które gruszki Aktor chciał w błoto wyrzucić jednakże Sąd nakazuie pozwanemu aby dał Aktorowi do tego owocu złotych dwa y gr 15 dnia jutrzeyszego na drugich zaś dwóch zł: 2 y gr 15 ma Aktor sfolgować ratione zaś sprawy z Kazimierzem Stachowiczem że się małżonki z sobą popiwszy się powadziły y pobiły przy którym powadzeniu się nie był Kazimierz Stachowicz a do tego że przy tey okazyi nikt nie był aby mógł być świadkiem dla lepszey informacyi Sądu więc o to pobicie Sąd nakazuie aby Kazimierz Stachowicz za swą małżonkę przeprosił Aktora y iego małżonkę y koszta prawne aby Aktorowi wrócił całe koszta ma mu dać grzywnę iednę Sądowi drugą że małżonki swey nie trzyma w karności y więzienia aby dzień siedział da Bóg po niedzieli.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras. Feria Quarta ante Festum Sanctae Elisabethae pxa 1739no Anno\n"
            "W sprawie y Akcyj między pracowitym Jakubem Latosiewiczem ze wsi Pasieki Aktorem a Pozwanym Uczciwym Jakubem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "109",
        "pagina": "pag. 52v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jakub Latosiewicz (ze wsi Pasieki, aktor); Jakub Troyczak (Uczciwy, pozwany z córką); Wojciech Latosiewicz (kowal, wspomniany); "
            "Jakub Węgorkiewicz [Jakub Węgorkowicz?] (Uczciwy, aktor); Adam Sołoniak (Sławetny, pozwany z bratem); "
            "Rochla (Żydówka, wierzycielka); JMć Ksiądz Przeor (wspomniany)"
        ),
        "kategoria": "Dylacja / Dekret rozliczeniowy",
        "opis_sprawy": "Dwa wpisy z listopada 1739 r.: 1) dokończenie sprawy Jakuba Latosiewicza przeciw Jakubowi Troyczakowi o zaginioną radlicę z wozu — dylacja do piątku na stawienie kowala Wojciecha Latosiewicza i córki Troyczaka; 2) początek wyroku z 23 listopada 1739 r. (poniedziałek przed św. Katarzyną) w sprawie Jakuba Węgorkiewicza przeciw Adamowi Sołoniakowi o rozliczenie 14 zł przyrzeczonych na wesele syna oraz wzajemne rozrachunki (16 zł Żydówce Rochli, 2 zł na trzewiki, buty łyszowskie i pantofle dla JMci Księdza Przeora od depozytu, 3 zł za podszewkę i żupka zastawiona i sprzedana bratu pozwanego, dokończenie na pag. 53).",
        "kwoty_i_podatki": "14 zł na wesele; 16 zł Rochli; 8 zł, 9 zł, 2 zł za trzewiki, 3 zł za podszewkę, 8 zł 3 gr",
        "transkrypcja": (
            "52v\n"
            "...Jakubem Troyczakiem ato ratione zginioney radlicy starey z wozu którey był przyszedł na gospodę a tey radlicy nie było pozwanego do nayprawy w tey sprawie daie się dylacya Stronom Obiema do Piątku blisko przyszłego aby stawili Woyciecha Latosiewicza kowala y córkę swoią pozwany gdyż na ten czas byli kiedy ta radlica zginęła pozwana strona aby bez pozwu stawała pod temi terminami.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras. Feria Secunda ante Festum Sanctae Catharinae V et M. pxa 1739\n"
            "W sprawie y Akcyj między Uczciwym Jakubem Węgorkiewiczem Aktorem sprawy a Pozwanym Sław: Adamem Sołoniakiem ato ratione przyrzeczonych zło: 14 za Aktora które zaciągnął Aktor z bratem na wesele Aktor z których 14 nabrał trzewikow na zło: 2 co czyni zło 16 na które zło: 16 dał Aktor miedziane Rochli zło: 8. Aktorowi item Aktor dał pozwanemu zło: 9 y zostało bity, pozwany nie przyznaie tylko zło: 8 odebranych od Aktora y to pozwany powiada żem dał Rochli złotych 11 także pozwany ma pretensyą do Aktora że mu służba przez dwie niedziel z kołata okazyi że pozwany podkupił buty łyszowskie y pantofle JMci Księdzu Przeorowi od schowania depozytu Aktorowego Sąd między Stronami zważywszy kontrowersye przysądza pozwanemu za buty za pantofle za miód ptynki, za półkwarty gorzałki y za cedułę y te zło: 3 nie przyznaie coś co dał Aktor bez bytności pozwanego co to uczyni zło: 8 gr 3. O zastaw żupkę zaś którą pozwany zastawił był a potym z zastawu wykupiwszy z bratem swoim w którey brat iego chodził y dużo zdezelował za którą zdezelowanie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "110",
        "pagina": "pag. 53",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jakub Węgorkiewicz (aktor); Adam Sołoniak (pozwany); "
            "Maciej Chatas [Maciej Chataś / Hałas?] (leśny); Wielmożny JMć Pan Kommissarz (wspomniany); "
            "Andrzej Pionek (Uczciwy, protestant); Berek Szczebrzeski (Niewierny Żyd, pozwany)"
        ),
        "kategoria": "Dekret / Złożenie miar urzędowych / Protestacja",
        "opis_sprawy": "Trzy wpisy z przełomu listopada i grudnia 1739 r.: 1) dokończenie dekretu J. Węgorkiewicza vs A. Sołoniaka — sąd uznał 6 zł, które pozwany ma dać aktorowi natychmiast, zwrócić żupkę, a za sprzedanie żupki bratu bez rady zapłacić sądowi 2 grzywny; 2) wpis z 3 grudnia 1739 r. (czwartek przed św. Mikołajem): leśny Maciej Chatas oddał do urzędu kwart blaszanych miedzianych 7, kwaterówek 8, półkwaterków 8, według skryptu JMci Pana Kommissarza (3 kwarty, 2 kwaterówki, 2 półkwaterki do miasta); 3) początek protestacji z 9 grudnia 1739 r. (środa po Niepokalanym Poczęciu NMP) Andrzeja Pionka przeciw Berkowi Szczebrzeskiemu o wypchnięcie przez próg na wznak i potłuczenie twarzy podczas targowania krup i jagieł w wigilię NMP (dokończenie na pag. 53v).",
        "kwoty_i_podatki": "6 zł dla J. Węgorkiewicza + 2 grzywny sądowi; oddane miary urzędowe (kwarty, kwaterówki, półkwaterki)",
        "transkrypcja": (
            "53.\n"
            "...Sąd uznał zło 6. Aktorowi zaś nakazuie aby dał zło 2 pozwanemu eo instanti, żupkę zaś pozwany ma oddać Aktorowi. A że zaś pozwany ważył się żupkę przedawać bratu swemu bez rady ma Sądowi dać grzywien dwie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum Sancti Nicolai Episcopi pxa 1739 Anno\n"
            "Przed tenże Urząd stanąwszy Leśny Maciey Chatas który oddał do Urzędu kwart blaszanych [nadpisane: zmiedzianych] siedm kwaterówek ośm półkwaterków ośm tenże Leśny niedodał według skryptu W. JMci Pana Kommissarza Dobrodzieja do miasta kwart trzech kwaterówek dwóch y półkwaterków dwóch na które odebranie daliśmy nasz skrypt temuż pomienionemu Leśnemu.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Immaculatae Conceptionis Beatissimae Mariae Virginis pxa 1739 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Andrzey Pionek Solennie się z wielkim żalem protestował przeciw Niewiernemu Berkowi Szczebrzeskiemu iż on zapomniawszy bojaźni Bożey protestanta wziąwszy za piersi wypchnął za drzwi od którego pchnięcia protestant upadł na wznak przez próg jako długi z którego upadnienia tak ciężkiego protestant ruptus został y na twarzy obroniaty to pchnięcie dostało się protestantowi w dzień poniedziałkowy w wigilią Matki Najświętszey z takowey okazyi że podróżny człowiek przedawał leguminy krup woli y jagieł za którą leguminę dał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "111",
        "pagina": "pag. 53v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Andrzej Pionek (Uczciwy, na Przedmieściu Górach, protestant / kwitujący); Krystyna Pionkowa (żona Andrzeja Pionka); "
            "Berek Szczebrzeski (Niewierny Żyd, z żoną, pozwany / kwitowany)"
        ),
        "kategoria": "Protestacja / Ugoda i kwitacja",
        "opis_sprawy": "Dwa wpisy z grudnia 1739 r.: 1) dokończenie protestacji Andrzeja Pionka przeciw Berkowi Szczebrzeskiemu ('oddaj moie pieniądze com dał a day mi pokój'); 2) ugoda z 17 grudnia 1739 r. (czwartek po św. Łucji) spisana na Przedmieściu Górach w domu Andrzeja Pionka w obecności urzędników: żona Berka Szczebrzeskiego wypłaciła Pionkowi 15 zł na koszty i leczenie, za co Andrzej Pionek wraz z żoną Krystyną Pionkową i dziećmi skwitowali Berka z wszelkich pretensji, nawet na wypadek śmierci ze słabości (podpisano znakami krzyża).",
        "kwoty_i_podatki": "15 zł wypłacone za leczenie i ugodę",
        "transkrypcja": (
            "53v\n"
            "...mu drobną bić a o czym nie wiedział aby ten Żyd miał u tegoż człowieka targować któremu Żydowi mówił protestant że oddaj moie pieniądze com dał a day mi pokój.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Festum Sanctae Luciae Virginis pxa 1739 Anno\n"
            "Na Affektacyą Uczciwego Andrzeja Pionka Przedmieszczanina Krasnickiego kondeścendowali w dom iego Sławetni Mężowie niżey na podpisach wyrażeni y swemi rękami własnemi podpisani będąc proszeni od małżonki iego imieniem męża swego na ugodę ratione popchnięcia w domu Niewiernego Berka Szczebrzeskiego przez tegoż samego Berka przed którym którym popchnięciem był pomieniony Pionek słabym przez czas niemały, a po tym popchnięciu w większey słabości został za które popchnięcie zgodził się pomieniony Pionek z małżonką swoją przy swych dzieciach obecnemi przy tey zgodzie będącemi za złotych piętnaście krom innych kosztów które przed tym małżonka Berka Szczebrzeskiego spendowała na tegoż Pionka które złotych 15 zaraz do rąk odebrał z którego odebrania kwituie, y to deklaruie że żadney pretensyi nie mam do tego Berka Szczebrzeskiego ani mieć nie powinienem nie tylko za żywota mego ale y broń Panie Boże śmierci na mnie z tey słabości to się żona moia ani dzieci moie nie powinny upominać ani żadney pretensyi mieć do niego lub do małżonki iego. Na co jako pisać nieumiejętni swą ręką własną kładą znaki krzyża świętego:\n"
            "Datt: na Przedmieściu Górach d. 17 Xbris 1739 Anno\n"
            "Andrzey Pionek + Krystyna Pionkowa +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "112",
        "pagina": "pag. 54",
        "data_rok": "1739–1740",
        "osoby_i_podmioty": (
            "Benedykt Strzałkowski (burmistrz); Szymon Marszałek (deputat N.S.T.Z.); Andrzej Sadowski (pisarz); "
            "Jakub Troyczak (świadek); Tomasz Młynarczyk (świadek); "
            "Mordka Józefowicz (Niewierny Żyd, aktor); Walenty Rogulski (Uczciwy, pozwany)"
        ),
        "kategoria": "Ugoda / Dekret o dług gorzałczany",
        "opis_sprawy": "Trzy wpisy z przełomu 1739 i 1740 r.: 1) lista świadków ugody A. Pionka z B. Szczebrzeskim (Benedykt Strzałkowski burmistrz, Szymon Marszałek deputat, Andrzej Sadowski pisarz, Jakub Troyczak, Tomasz Młynarczyk); 2) dekret z 23 grudnia 1739 r. (środa przed Bożym Narodzeniem) w sprawie Niewiernego Mordki Józefowicza przeciw Walentemu Rogulskiemu o dwa spusty gorzałki i dług 9 zł 16 gr za słód gorzałczany w młynie — sąd nakazuje pozwanemu odrabiać koszty w gorzelni i co tydzień oddawać 1 zł jak inni winiarze; 3) nagłówek na rok 1740 z 8 stycznia 1740 r. (piątek po Trzech Królach, ciąg dalszy na pag. 54v).",
        "kwoty_i_podatki": "9 zł 16 gr długu (spłata po 1 zł tygodniowo)",
        "transkrypcja": (
            "54.\n"
            "Przy tey zgodzie którzy byli Benedykt Strzałkowski Bur: Kras:, Szymon Marszałek Deputat Naywyższych Sądow Tryb: Zamoy:, Andrzey Sadowski Pisarz, Jakub Troyczak, Tomasz Młynarczyk.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Nativitatis Christi Domini 1739 Anno\n"
            "W sprawie y Akcyj między Niewiernym Mordką Jozefowiczem Aktorem a Pozwanym Uczciwym Walentym Rogulskim ato ratione dwóch spustow gorzałki winnych Aktorowi na które dwa spusty gorzałki ma pozwany zaniósłszy słodu gorzałczanego we młynie korcy półtora od których dwóch spustow należy się wszystkiego tak kwiatowego y do żerupki za drwa drożdże y robotę złotych 9 gr 16 Sąd między Stronami Sprawy Wyrozumiawszy widząc Sąd pozwanego że nie ma eo instanti zkąd oddać Aktorowi tych zł: 9 gr 16 więc od słodu w gorzelni dwa spusty wszystkiey żupki co ma spendować Aktor krom roboty pozwanego któremu Sąd nakazuie aby te koszta pozwany odrabiał do tego póki nie odrobi y w tym Sąd napomina pozwanego ażeby roboty koło gorzałki pilnował a żeby co tydzień punktualnie oddawał iako y inni winiarze oddaią.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Epiphaniarum pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "113",
        "pagina": "pag. 54v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Łukasz Macalski [Łukasz Maculski?] (Uczciwy, obdukowany); Antoni Latosiewicz (pozwany); Szymon Dudek (pozwany); "
            "Piotr Potokowicz (pozwany); Antoni Szulciński (pozwany); "
            "Pawłowa Kendrelowa (Uczciwa, aktorka); Wojciech Troyczak (Uczciwy, pozwany); dziad szpitalny (wspomniany); Zyskowa [Łyskowa?] (nieboszczka)"
        ),
        "kategoria": "Obdukcja pobicia / Dekret spadkowy",
        "opis_sprawy": "Trzy wpisy otwierające rok 1740 (Novus Annus 1740): 1) obdukcja z 8 stycznia 1740 r. Łukasza Macalskiego (oko lewe podbite sine i krwią zaszłe, 7 drapów na lewym policzku, czupryna wyrwana, tłuczony kolanami i pięściami), oskarżającego Antoniego Latosiewicza, Szymona Dudka, Piotra Potokowicza i Antoniego Szulcińskiego; 2) dekret z 29 stycznia 1740 r. (piątek po Nawróceniu św. Pawła) w sprawie Pawłowej Kendrelowej przeciw Wojciechowi Troyczakowi o skrzynię wziętą przez dziada szpitalnego z winiarni Lipsey na trumnę po śmierci matki pozwanego — nakaz oddania aktorce 4 zł po jarmarku urzędowskim, bez dalszych roszczeń do sukcesji po nieboszczce Zyskowej; 3) nagłówek sesji z 15 lutego 1740 r. (poniedziałek po św. Walentym, ciąg dalszy na pag. 55).",
        "kwoty_i_podatki": "4 zł za skrzynię na trumnę",
        "transkrypcja": (
            "54v\n"
            "Novus Annus 1740\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Epiphaniam pxa 1740 Anno\n"
            "Obductio Uczciwego Łukasza Macalskiego który takowe pokazał razy oko lewe podbite sine y krwią zaszłe na policzku lewym drapow siedm czuprynę wyrwaną za którą powalili tłuczyli kolanami kopali y pięściami bili któremu pobiciu dał winę Antoniemu Latosowiczowi, Szymonowi Dudkowi, Piotrowi Potokowiczowi y Antoniemu Szulcińskiemu na co świadectwo obduktant ma.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Conversionis Sancti Pauli Apostoli pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwą Pawłową Kendrelową Aktorką a Pozwanym Woyciechem Troyczakiem ato ratione skrzyni którą miała Aktorka w schowaniu w winiarni Lipsey którą to skrzynię wziął nieboszczyk tenże dziad szpitalny za trunnę którą dał był na śmierć Matki pozwanego Sąd między Stronami Sprawy Wyrozumiawszy między niemi nakazuie pozwanemu aby Aktorce dał złotych cztery po Jarmarku Urzędowskim Aktorka odebrałszy te zł: 4 aby się nie interesowała do żadney sukcesyi po nieboszczce Zyskowey a siostrze swoiey ponieważ nieboszczka za żywota swego powiedziała aby żadney krewney nic nie dawać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Festum Sancti Valentini Confessoris pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "114",
        "pagina": "pag. 55",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Sebastian (pracowity, parobek, aktor); Wojciech Zalewski (Uczciwy, pozwany); "
            "Oszyja Moskowicz (Starozakonny, aktor); Icek Moskowicz (syn Oszyi, aktor); Adam Sołoniak (Sławetny, pozwany / instygator); "
            "Stanisław Sidacz (Sławetny, świadek); Rochla (nieboszczka, żona Oszyi)"
        ),
        "kategoria": "Dekret o zasługi parobka / Dylacja / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z lutego 1740 r.: 1) dekret z 15 lutego 1740 r. w sprawie pracowitego Sebastiana parobka przeciw Wojciechowi Zalewskiemu o zasługi (sukmana, kopa żyta, para nowych butów i para chust) — pozwany ma dać sukmanę, na św. Maciej oddać kopę żyta, a buty i chusty sąd umarza za chorobę parobka u gospodarza; 2) sprawa z 17 lutego 1740 r. (środa po św. Walentym) Starozakonnego Oszyi Moskowicza z synem Ickiem przeciw Adamowi Sołoniakowi o długi i niwkę — dylacja do piątku na świadków oddawania długu nieboszczce żonie aktora; 3) początek inkwizycji z 19 lutego 1740 r. na instancję Adama Sołoniaka — świadek Sławetny Stanisław Sidacz zeznaje o spłacaniu nieboszczce Rochli po 3 zł i 4 zł za zastawioną pierzynkę (ciąg dalszy na pag. 55v).",
        "kwoty_i_podatki": "Sukmana, kopa żyta (zasługi); 3 zł i 4 zł za zastawioną pierzynkę",
        "transkrypcja": (
            "55.\n"
            "W sprawie y Akcyj między pracowitym Sebastyjanem Parobkiem Aktorem sprawy a Pozwanym Uczciwym Woyciechem Zalewskim ato ratione sukmany, kopy żyta, butów pary nowych y chust pary które to rzeczy ma Aktor zasłużone u pozwanego których rzeczy pozwany nie neguie ale się z tym wymawia że Aktor służąc u mnie chorował czas niemały. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany Aktorowi sukmanę kupił dla Boga doczekać na Święty Maciey y kopę żyta aby oddał buty zaś y chusty Sąd umarza za mitręgę pozwanego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Sancti Valentini Confessoris pxa 1740 Anno\n"
            "W sprawie y Akcyj między Starozakonnym Oszyią Moskowiczem y Synem iego Ickiem Aktorami a Pozwanym Sław: Adamem Sołoniakiem ato ratione długów za łożonych zaręczonych y za niwkę które pozwany winien w tey sprawie daie się dylacya do Piątku blisko przyszłego aby pozwany świadectwo stawił przy których oddawał nieboszczce żonie Aktorowey tenże pozwany aby bez pozwu na termin naznaczony stanął.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Valentini pxa 1740 Anno\n"
            "Na Instancyą Sław: Adama Sołoniackiego wysłuchana iest Inkwizycyą którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Sław: Stanisław Sidacz zeznał iż przy mnie oddawał ten Adam Sołoniak nieboszczce Rochli raz kiedy pierzynkę zastawiła oddał zło: 3 a drugi raz zło: 4."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "115",
        "pagina": "pag. 55v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Antoni Szulciński (Uczciwy, świadek); Adam Sołoniak (Sławetny, instygator / pozwany); "
            "Chaimowa (wspomniana); Michał Dzięgielewski (Pan, świadek); Rochla (nieboszczka); "
            "Oszyja Moskowicz (Starozakonny, aktor); Węgorek [Jakub Węgorkiewicz?] (wspomniany)"
        ),
        "kategoria": "Inkwizycja / Dekret o długi",
        "opis_sprawy": "Dwa wpisy z 19 lutego 1740 r.: 1) dokończenie inkwizycji na instancję Adama Sołoniaka — zeznania 2. świadka Antoniego Szulcińskiego (zastaw 10 par trzewików u Chaimowej za 8 zł i oddanie 3 zł) oraz 3. świadka Pana Michała Dzięgielewskiego (trzykrotne posyłanie z listem na egzekucję od nieboszczki Rochli oraz spłata 8 zł i 3 zł reszty); 2) początek wyroku w sprawie Starozakonnego Oszyi Moskowicza przeciw Adamowi Sołoniakowi o dług 13 zł 6 gr, 2 zł 10 gr 1/2 oraz 18 zł długu przypisanego za Węgorkiem (dokończenie na pag. 56).",
        "kwoty_i_podatki": "10 par trzewików za 8 zł, 3 zł; 13 zł 6 gr + 2 zł 10 gr + 18 zł za Węgorka (oddane 14 zł i 2 zł)",
        "transkrypcja": (
            "55v\n"
            "2dus Testis Uczciwy Antoni Szulciński zeznał że zastawił trzewików par 10 u Chaimowey na te trzewiki wziął Adam Sołoniak zło: 8 a tem przy tym nie był kiedy oddawał te zło: 8 powtore zeznał tenże Szulciński że przy mnie już reszty oddał zło: 3.\n"
            "3tius Testis Pan Michał Dzięgielewski Sub Bona Conscientia zeznał żem po trzy razy był z listy na egzekucyą do Adama Sołoniaka od nieboszczki Rochli do Łęgu [Zęgu?] a po wszystkie trzy razy nie ustępowałem z egzekucyi potem w takim momencie od oney gdyż tam miał rozkaz abym bez egzekucyi nie ustępował iednakże o tym słyszałem y widziałem że przy mnie zastawiono pierzynę w zło: 3 y trzewików par 10 w zło: 8 które pieniądze oddano ale nie przy mnie także y po trzeci zło: 3 reszty gdyż po oddaniu tey reszty pamiętam co mnie zaprosił na wódkę gdyż mi ona kazała ustąpić mówiąc do mnie że mnie już uspokoił.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Starozakonnym Oszyją Moskowiczem Aktorem Sprawy a Pozwanym Sław: Adamem Sołoniakim ato ratione długu który pozwany winien był Aktorowi naprzód zło: 13 gr 6 y z strunami na które zło: 10 gr 6 pozwany powiedział żem nie winien tylko złotych... item długu przypisanego za Węgorka złotych 18. Na ten dług pozwany powiada żem oddał zło: 14 a dwa złotych oddał Węgorek iako Aktor przyznaie te zło: 2, między niemi o dwa złotych sprzeczka y o groszy 5, mówiąc pozwany że com przyrzekł tom oddał z tego wszystkiego długu oddanego Aktor neguie tylko przyznał Aktor pozwanemu żem ode-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "116",
        "pagina": "pag. 56",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Oszyja Moskowicz (Starozakonny, aktor); Adam Sołoniak (Sławetny, pozwany); Węgorek [Jakub Węgorkiewicz?] (wspomniany); "
            "Maciej Bryczek [Maciej Bryczko?] (Uczciwy, obdukowany); synowie Mikołaja Okunia (dwaj, sprawcy pobicia); Mikołaj Okuń (Sławetny, ojciec sprawców)"
        ),
        "kategoria": "Dekret o przysięgę / Obdukcja pobicia",
        "opis_sprawy": "Dwa wpisy z lutego 1740 r.: 1) dokończenie dekretu Oszyja Moskowicz vs Adam Sołoniak — sąd nakazuje pozwanemu za tydzień wykonać jurament, że ani dawnego długu, ani za Węgorka prócz 2 zł nie jest winien, a na niwkę ma zapłacić 11 zł 20 gr; 2) obdukcja z 22 lutego 1740 r. (poniedziałek przed św. Maciejem) Uczciwego Macieja Bryczka (zdrapana i zapuchła twarz po prawej stronie, 4 drapy, wyrwane włosy, pogryziony palec u lewej ręki aż pazur zlazł, wybita prawa ręka), który oskarża dwóch synów Sławetnego Mikołaja Okunia.",
        "kwoty_i_podatki": "7 zł 20 gr + 4 zł (3 pary trzewików) = 11 zł 20 gr na niwkę",
        "transkrypcja": (
            "56.\n"
            "...brał od niego zło: 7 gr 20 y trzy pary trzewików za które przyjął zło: 4 co uczyni zło: 11 gr 20 te zaś zło 11 gr 20 pozwany powiada żem dał Aktorowi na niwkę a długu mu nie winien tylko złotych dwa. Sąd między Stronami Sprawy Wyrozumiawszy y one skrutynizowawszy ponieważ pozwany nie raz ale kilka razy będzie pytany jeżeli uspokoił oddał a żeby Bożey obrazy nie było. Więc Sąd nakazuie ażeby przysiągł od aktu dzisiejszego za tydzień in hunc Juramenti rotam iakom Aktorowi długu nie winien dawnego swego ani przypisanego za Węgorka okrom zło: 2 przyznanych, y na to ma przysiąc jako te zło 11 y gr 20 dał Aktorowi na niwkę po wykonanym Juramencie ma Aktor te zło: 11 gr 20 na niwkę przyjąć a od długu dawnego iak swego tak y Węgorkowego ma być pozwany od Aktora wolny.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Mathiae Apostoli pxa 1740 Anno\n"
            "Obductio Uczciwego Macieja Bryczka który pokazał twarz zdrapaną na prawey stronie y zapuchłą których drapow kilka było a dwa naywiększe których na długość na trzy członki z głowy włosy lezły od tłoczenia za czuprynę y na głowę utyskuie obduktant od bicia pięściami w głowę założeniem plecy gdyż na ziemi bili któremu pobiciu dał winę synom dwóm Sławetnego Mikołaia Okunia. Tenże obduktant pokazał palec główny u lewey ręki zębami ukąszony zkrwawiony od którego ukąszenia pazur bez mała nie zlezie temuż obduktantowi prawą rękę w pięści wybili."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "117",
        "pagina": "pag. 56v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Leybuś Boruchowicz (Niewierny Żyd, wierzyciel); Franciszek Jędrzejowski [Franciszek Jędrzeyowski?] (zastawca); "
            "Ezra Liberman (Starozakonny, obywatel kraśnicki, instygator / manifestant); Bartłomiej Wołek (pracowity, ze wsi Wilkołaza, świadek); "
            "Szapsa Lewkowicz (Starozakonny, pozwany)"
        ),
        "kategoria": "Taksa zastawu / Inkwizycja / Manifestacja",
        "opis_sprawy": "Trzy wpisy z przełomu lutego i marca 1740 r.: 1) taksa krótkiej żupki granatowej zniemieckiej z zastawu Franciszka Jędrzejowskiego u Niewiernego Leybusia Boruchowicza (leżącej kilkanaście niedziel), oszacowanej na 3 zł 15 gr; 2) inkwizycja z 24 lutego 1740 r. (środa przed św. Maciejem) na instancję Starozakonnego Ezry Libermana — świadek Bartłomiej Wołek z Wilkołaza zeznaje o bójce Ezry z drugim Żydem koło bożnicy i wyrwaniu chustki; 3) początek manifestacji z 2 marca 1740 r. (piątek przed św. Kazimierzem) Ezry Libermana przeciw Szapsy Lewkowiczowi o pobicie wieczorem na drodze, kopanie i wyrwanie chustki z pieniędzmi i tytoniem (dokończenie na pag. 57).",
        "kwoty_i_podatki": "3 zł 15 gr (taksa zastawnej żupki)",
        "transkrypcja": (
            "56v\n"
            "Sub Eodem Actu\n"
            "Taksa żupki krótkiey granatowey zniemieckiey do zapinania takowey ptórney podszytey dużo przechodzoney y nie nowej już roku kilkanaście niedziel w zastawie leżącey u Niewiernego Leybusia Boruchowicza a ten zastaw iest Franciszka Jędrzeyowskiego iest otaksowana zło: 3 gr 15.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Mathiae Apostoli 1740\n"
            "Na Instancyą Starozakonnego Ezry Libermana Obywatela Krasnickiego wysłuchana iest Inkwizycya którey Inkwizycyi tenor talis:\n"
            "1mus Testis pracowity Bartłomiey Wołek ze wsi Wilkołaza tacto pectore zeznał iż idąc mimo bożnicy żydowskiey koło ogrodu tom widział że Ezra szedł z iednego podcienia a drugi Żyd z drugiego podcienia ku niemu po tym zaraz pochwyciwszy y wywrócił na ziemię po tym przeżegnawszy go do góry wyrwał mu z zapasa chustkę ale nie wiem z czym iak mu wyrwał począł wołać na ziemi gwałtu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 6ta ante Festum Sancti Casimiri pxa 1740\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Ezra Liberman solennie się z wielkim żalem manifestował przeciwko Starozakonnemu Szapsy Lewkowiczowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego manifestantowi idącemu na drodze wieczorem twardym do domu swego pochwyciwszy dwa razy dał w gębę aż upadł o ziemię po tym ten żyd nogami kopał y wydarł manifestantowi pieniądze z chustką za trzy kamienie tytoniu y spodek nowy z głowy w którey to pieniądze wysypał a chustki z sobą wziął w tym razie broniąc się manifestant pomienionego Szapsę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "118",
        "pagina": "pag. 57",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Ezra Liberman (Starozakonny, manifestant); Szapsa Lewkowicz (pozwany z synem i żoną); Szloma Kuchta [Szloma Boruchowicz?] (wspomniany); "
            "Adam Sołoniak (Sławetny, aktor); Bartłomiej Flijbi [Bartłomiej Flijbiowicz?] (Uczciwy, pozwany); Wojciech Ćwika [Wojciech Ćwiek?] (Uczciwy, pozwany); "
            "Tomasz Trogażak Młynarczyk [Tomasz Młynarczyk] (wspomniany); "
            "Leybuś Boruchowicz (aktor); Stanisław Bałassa (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Manifestacja / Dekrety i dylacje",
        "opis_sprawy": "Cztery wpisy z marca 1740 r.: 1) dokończenie manifestacji Ezry Libermana przeciw Szapsy Lewkowiczowi i jego synowi (ugryzienie w palec i wywiezienie fantów do Stróży, gdzie żona Szapsowa i Szloma nie dopuścili urzędu do sklepu); 2) wyrok z 9 marca 1740 r. (środa przed św. Grzegorzem) w sprawie Adama Sołoniaka przeciw Bartłomiejowi Flijbiowi i Wojciechowi Ćwice o siekierę zagrabioną w podatku (wartą 4 zł dla Tomasza Młynarczyka) — nakaz przysięgi pozwanych w piątek; 3) sprawa Leybusia Boruchowicza przeciw Stanisławowi Bałassie o niedodane 16 garcy gorzałki do spustów i 2 zł 3 gr — dylacja do piątku na stawienie się z żoną; 4) nagłówek sesji z 11 marca 1740 r. (piątek przed św. Grzegorzem, ciąg dalszy na pag. 57v).",
        "kwoty_i_podatki": "4 zł (siekiera); 16 garcy gorzałki i 2 zł 3 gr",
        "transkrypcja": (
            "57.\n"
            "...ukąsił manifestanta zębami w palec główny u lewey ręki. Item tenże manifestant powtornie manifestował się przeciw temuż Szapsy że syn iego komornik y namówił ażeby go z gruntu zrujnował taką stratę uczynił że mu zabrał karpy pod z chustami, żydostwo y inne naczynia nocnym sposobem co to wszystko powynoszono do Szapsy na co dla lepszego dokumentu urząd wyprowadził manifestant którzy widzieli rzeczy w sieni w Stróży u Szapsy a inney rzeczy nie dopuściła szukać żona Szapsowa y sklepu Szloma Kuchta odemknąć.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sancti Gregorij Papae pxa 1740 Anno\n"
            "W sprawie y Akcyj między Sławetnym Adamem Sołoniakiem Aktorem sprawy a Pozwanemi Uczciwemi Bartłomiejem Flijbiem y Woyciechem Ćwiką ato ratione siekiery zagrabioney w podatku za którą sobie pretenduje Tomasz Trogażak Młynarczyk zło: 4 która siekiera zginęła z warsztatu iakowym sposobem co Aktor ma porozumienie na pozwanych których Sąd nakazuie aby się odprzysięgli jako tey siekiery nie wzięli w Piątek da Bóg przyszły po wykonanym Juramencie ma Aktor w siekierze uspokoić Tomasza Młynarczyka.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Leybusiem Boruchowiczem Aktorem a Pozwanym Uczciwym Stanisławem Bałassą ato ratione niedodanych 16 garcy gorzałki do spustow y pieniędzy za trunek zło 2 gr 3 na to wszystko ma pozwany u Aktora zł 6 w tey sprawie daie się dylacya do Piątku blisko przyszłego ażeby pozwany stanął bez pozwu z żoną swoją dla przyznania długu pieniężnego za trunek.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Sancti Gregorij Papae pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "119",
        "pagina": "pag. 57v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Leybuś Boruchowicz (Niewierny Żyd, aktor); Stanisław Bałassa (Uczciwy, winiarz, pozwany); "
            "Maryanna (Niewierna, służebnica Szapsy Lewkowicza, protestantka); Szapsa Lewkowicz (pracodawca Maryanny); "
            "Hamiel [Daniel / Kamiel?] (służebny młynarza przedmiejskiego, pozwany)"
        ),
        "kategoria": "Dekret o dług / Protestacja o pobicie i poszczucie psem",
        "opis_sprawy": "Dwa wpisy z marca 1740 r.: 1) dekret z 11 marca 1740 r. w sprawie Niewiernego Leybusia Boruchowicza przeciw winiarzowi Stanisławowi Bałassie o 16 garcy gorzałki i 9 zł 3 gr długu — sąd nakazuje pozwanemu oddać aktorowi 11 zł 20 gr w 2 ratach po 5 zł 20 gr (pierwsza natychmiast, druga po świątkach lub odrobkiem); 2) protestacja z 14 marca 1740 r. (poniedziałek przed św. Józefem) Niewiernej Maryanny służebnicy Szapsy Lewkowicza przeciw służebnemu młynarza przedmiejskiego, że po przywiezieniu mąki ze młyna do Szapsy zginęła z szafy zastawa, a gdy poszła do młyna prosić o zwrot za 12 gr, ten uderzył ją 17 razy pięścią w głowę, porwał 2 sznury korali z szyi i poszczuł psem (pokazała pogryzione dziury na prawej i lewej nodze).",
        "kwoty_i_podatki": "11 zł 20 gr (2 raty po 5 zł 20 gr); 12 gr za zwrot zastawy",
        "transkrypcja": (
            "57v\n"
            "W sprawie y Akcyj między Niewiernym Leybusiem Boruchowiczem Aktorem a Pozwanym Uczciwym Stanisławem Bałassą Winiarzem ato ratione garcy 16 wódki gorzałki y długu winnego 9 gr 3 czego wszystkiego pozwany neguie tak gorzałki iako y długu, a do tego powiada pozwany że ma zarobionych pieniędzy od spustow 15 po gr 10 facit zło 5 y od wódków robienia zł 1 gr 2 na co Aktor powiada że ieszcze przed tym wybrał nim zarobił Sąd między Stronami kontrowersyą przesłuchawszy ponieważ z obydwu stron nie może Sąd fundamentalney precyzyi wyrozumieć więc unikając obrazy Pana Boga Sąd nakazuie ażeby pozwany Aktorowi oddał per medium tak za gorzałkę tak y długu pieniężnego co ma oddać zło: 11 gr 20 dwiema ratami po zło: 5 gr 20 pierwszą ratę eo instanti a drugą albo żeby mu odrobił albo pieniędzmi oddał a naydaley po Świątkach.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Josephi pxa 1740 Anno\n"
            "Przed tymże osobiście stanąwszy Niewierna Maryianna służebnica Szapsy Lewkowicza solennie się z wielkim żalem [nadpisane: z płaczem] protestowała przeciw Hamielowi [Danielowi?] służebnemu Młynarza Przedmieyskiego który przywiózłszy mąkę ze młyna do Szapsy Lewkowicza nikogo niebędąc zginęła z szafy wszystka zastawa co protestantka w prędce postrzegła że zginęła, ale on iako prędko mąkę złożył pojechał, protestantka poszła do młyna y prosiła tego służebnego młynarzowego ażeby iey wrócił zastawę któremu chciała dać za zwrócenie gr 12 zamiast oddania siedmnaście razy iey dał pięścią w głowę y włosy y korali dwie nici z szyi oberwał sama nie wie protestantka nie dosyć na tym że pobił, ale y psem szczuł która prezentowała obie nogi na prawey nodze dwie dziurami z skóry zdrapania nogą, na lewey nodze dziur dwie zębami przebitych przy którym biciu był oboie młynarz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "120",
        "pagina": "pag. 58",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Nawtol Leyzorowicz (Starozakonny, aktor); Maciej Latosiewicz (Uczciwy, pozwany); Mikołaj Grzymek (wspomniany); "
            "Stanisławowa Rządkowska (Uczciwa, wdowa, aktorka); Tomasz Młynarczyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o dług / Spór sąsiedzki",
        "opis_sprawy": "Dwa wpisy z marca 1740 r.: 1) dekret z 18 marca 1740 r. (piątek przed św. Józefem) w sprawie Starozakonnego Nawtola Leyzorowicza przeciw Maciejowi Latosiewiczowi o 5 zł 11 gr dawnej prowizji oraz 2 zł 23 gr bieżącej prowizji od 5 zł — 5 zł 11 gr ma być rozstrzygnięte przysięgą aktora z Mikołajem Grzymkiem, a przyznane 2 zł 23 gr pozwany ma oddać po przyszłej niedzieli bez odwłoki; 2) początek sprawy z 30 marca 1740 r. (środa przed niedzielą Judica) wdowy Stanisławowej Rządkowskiej przeciw Tomaszowi Młynarczykowi o 30 fur gnoju, rozwaloną komórkę przy stodole oraz chowanie się w stodole przez 3 lata (dokończenie na pag. 58v).",
        "kwoty_i_podatki": "5 zł 11 gr + 2 zł 23 gr prowizji; 30 fur gnoju",
        "transkrypcja": (
            "58.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Sancti Josephi pxa 1740 Anno\n"
            "W sprawie y Akcyj między Starozakonnym Nawtolem Leyzorowiczem Aktorem a Pozwanym Uczciwym Maciejem Latosiewiczem ato ratione złotych pięciu groszy 11 dawney prowizyi od złotych pięciu, których pozwany neguie żem nie winien, item Aktor pretenduje sobie u pozwanego prowizyi od pięciu złotych którey prowizyi się należy zło: 2 gr 23 to pozwany przyznaie, Sąd między Stronami Sprawy Wyrozumiawszy nakazuie ponieważ Aktor ma przysądzony podekstem Jurament z Mikołajem Grzymkiem więc ma razem wykonać y na te złotych 5 gr 11 złotych zaś 2 gr 23 przyznanych ażeby pozwany po blisko przyszłey niedzieli oddał bez żadney odwłoki y dalszych prawnych terminow.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Judica pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwą Stanisławową Rządkowską Wdową a Pozwanym Uczciwym Tomaszem Młynarczykiem ato ratione chowania się w stodole w którey się pozwany z bydłem swoiem już przez trzy lata, tudzież Aktorka pretenduje sobie fur gnoiu 30, item Aktorka powiada że pozwany komórkę rozwalił przy stodole którey którą pozwany nie neguie mówiąc żem rozebrał gdyż słupki były pognity. Tenże pozwany na pretensyą takową replikę daie naprzód o chowanie się w stodole, że w oney chałupie chowała się z mężem swym chowała się Aktorka przez czas niemały, a za to chowanie nic nie dała item na gnóy tak odpowiada że moia żona dawała iey chleba mąki y innego pożywienia pod czas głodnych czasow czego Aktorka neguie y takową replikę daie że ia teraz to oddam Sąd między Stronami Sprawy wyro-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "121",
        "pagina": "pag. 58v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Stanisławowa Rządkowska (wdowa, aktorka); Tomasz Młynarczyk (pozwany); "
            "Szapsa Lewkowicz (Starozakonny, remanifestant); Ezra Liberman (Starozakonny, pozwany z synem)"
        ),
        "kategoria": "Dekret / Taksa zboża / Remanifestacja",
        "opis_sprawy": "Trzy wpisy z marca/kwietnia 1740 r.: 1) dokończenie dekretu S. Rządkowska vs T. Młynarczyk — pozwany ma dać aktorce za chowanie i gnój półkorca żyta/jęczmienia i miarę tatarki, z prawem odebrania zwrotu bez dalszego pozywania; 2) Targ Śródopostny w mieście Kraśniku (korzec miary lubelskiey): pszenica ozimia bardzo piękna na wybór 10 zł 15 gr, jara piękna bez wyki i kąkolu 8 zł, zwykła jara 6 zł, żyto ozimie i jare 5 zł, jęczmień i tatarka 4 zł, owies 3 zł 20 gr, grochu nie było; 3) początek remanifestacji Starozakonnego Szapsy Lewkowicza przeciw Ezrze Libermanowi — zaprzecza pobiciu na drodze i oskarża syna Ezry o znoszenie kradzionych rzeczy nocą i w dzień (dokończenie na pag. 59).",
        "kwoty_i_podatki": "Ceny zboża: 10 zł 15 gr, 8 zł, 6 zł, 5 zł, 4 zł, 3 zł 20 gr",
        "transkrypcja": (
            "58v\n"
            "...zumiawszy y one skrutynizowawszy nakazuie pozwanemu ażeby Aktorce dał za chowanie się y za gnóy zboża półkorca na wybór żyta korzec y tatarki miarę y na tym ażeby złożyli, pozwany zaś ma wolne prawo odebrać y o chowanie się z innemi stronami Aktorki ażeby iey już do prawa nie pociągał.\n"
            "Targ Śródopostny w iakiey Cenie Każdego Zboża był Korzec Miary Lubelskiey w Mieście Kraśniku:\n"
            "Pszenica Ozimia bardzo piękna na wybór po Zło: 10 gr 15\n"
            "Jara Pszenica piękna bez wyki y kąkolu po Złotych 8\n"
            "Co zaś zwykła pszenica jara po Zło: 6\n"
            "Żyto Ozimie y Jare w iedney cenie po Zło: 5\n"
            "Jęczmień y Tatarka w cenie iedney po Zło: 4\n"
            "Owies po Zło: 3 gr 20\n"
            "Grochu na Targu nie było\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Szapsa remanifestował się przeciw Starozakonnemu Ezrze Libermanowi z tego się ekskuzując że mnie to spotkało iako bym ia miał onemu na drodze zastępować iego bić y pieniądze iemu wziąć, czego nie byłem ani jestem winien na co mam świadectwo katolickich ludzi którzy się na ten czas w mym domu bawili trunek pijąc, iterum remanifestował się przeciw temuż Ezrowi Libermanowi że syn iego do niego znosił rzeczy kradzione sposobem złodzieyskim w dzień któremu dała żona remanifestanta iako ciotka rodna na widzę, że ociec iego wniwecz fortunę zruinował y w długach ciężkich został, a te rzeczy chciał wyprowadzić z domu sposoby niewieście które za swoją żoną wziął tudzież po matce swey nieboszczce pozostałe..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "122",
        "pagina": "pag. 59",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Szapsa Lewkowicz (Niewierny Żyd, instygator z żoną); Ezra Liberman (pozwany z synem); "
            "Michał Szyszka (Uczciwy, magister kunsztu ciesielskiego, świadek); Sebastian Tuszyński (Sławetny/Urodzony, świadek); "
            "Kłyszowski (wspomniany); Kucharz Żołądkowski (wspomniany); "
            "Kazimierz Pilaszkiewicz (Uczciwy, piwowar, świadek); stary Izrael (właściciel browaru); żołnierze skarbowi (wspomniani)"
        ),
        "kategoria": "Remanifestacja / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z 1 kwietnia 1740 r. (piątek przed niedzielą Judica): 1) dokończenie remanifestacji Szapsy Lewkowicza przeciw Ezrze Libermanowi i jego synowi; 2) inkwizycja na instancję Niewiernego Szapsy Lewkowicza — zeznania 1. świadka Michała Szyszki mistrza ciesielskiego (o przyjściu syna Ezry z chłopcem komorniczynym), 2. świadka Sebastiana Tuszyńskiego (o rozmowie z Kłyszowskim i kucharzem żołądkowskim oraz o obecności 4 Żydów i sendyka w izbie) oraz 3. świadka Kazimierza Pilaszkiewicza piwowara w browarze starego Izraela (o kłótni Szapsy z Ezrą i interwencji żołnierzy skarbowych, ciąg dalszy na pag. 59v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "59.\n"
            "...y te same rzeczy które synowi swemu dał y darował żeby takie rzeczy wywieźć nawet y łóżko syn wziął y kazał przynieść do domu mego o czym żona moia nie pozwalała y wypychała go na co remanifestant ma świadectwo iako mu złodzieystwo zadał o to łóżko.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Dominicam Judica 1740\n"
            "Na Instancyą Niewiernego Szapsy Lewkowicza wysłuchana iest Inkwizycyą którey Inkwizycyi tenor talis:\n"
            "1mus Testis Uczciwy Michał Szyszka Magister Kunsztu Ciesielskiego tacto pectore zeznał żem przyszedł przed wieczorem do Szapsy y kazałem sobie dać piwa tom widział że przyniósł syn Ezrow z chłopcem komorniczynym y postawili go u drzwi w izbie tom słyszał że mówiła Szapsowa żona po polsku y po żydowsku po coś przyniósł wyrzuć do diabła nazaiutrz rano przyszedłem tom to łóżko w sieni zdybał.\n"
            "2dus Testis Urodzony Sebastyjan Tuszyński zeznał że przyszło nas trzech do Szapsy Kłyszowski y Kucharz Żołądkowski kazaliśmy sobie dać gorzałki kwaterkę w tym usłyszałem krzyk na dworze y rzekłem do Kłyszowskiego że coś za krzyk na dworze po małey chwili zeszło się do izby Żydow czterech między niemi y sendyk y poczęli z sobą gadać coś my się pytali o co to gadaią Szapsa się odezwał że na mnie mówią iakobym ia się ten hałas uczynił a lem ia tam nie był gdyżem u piwa dziecię piastował alem tego nie uważał czy był na ten czas w izbie swey kiedy hałas był na dworze, y to zeznał że żona Szapsowa w izbie nie była kiedy ten hałas był.\n"
            "3tius Testis Uczciwy Kazimierz Pilaszkiewicz Piwowar zeznał że ia piwo robiąc w browarze u starego Izraela tom widział y słyszał że się Szapsa z Ezrą wadzili y popychali się ale tego nie wiem o co y tom słyszał że stary Izrael rzekł do żołnierzow skarbowych ażeby wy-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "123",
        "pagina": "pag. 59v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Kazimierz Pilaszkiewicz (piwowar, świadek); Kazimierz Kłyszowski (Uczciwy, dzwonnik kościelny, świadek); "
            "Jakub Kędziora (świadek); Szapsa Lewkowicz (instygator); Ezra Liberman (wspomniany); "
            "Marek Eliaszowicz (Niewierny, obywatel kraśnicki, protestant); arendarze kraśniccy z 1740 r. (Niewierni, pozwani)"
        ),
        "kategoria": "Inkwizycja / Protestacja o słód i piwo",
        "opis_sprawy": "Dwa wpisy z kwietnia 1740 r.: 1) dokończenie inkwizycji Szapsy Lewkowicza — zakończenie zeznań Kazimierza Pilaszkiewicza (o popchnięciu przez żołnierza) oraz zeznania 4. świadka Kazimierza Kłyszowskiego dzwonnika kościelnego i 5. świadka Jakuba Kędziory potwierdzające obecność Szapsy w izbie podczas hałasu na dworze; 2) protestacja z 21 kwietnia 1740 r. (czwartek przed niedzielą Conductus) Niewiernego Marka Eliaszowicza obywatela kraśnickiego przeciw Niewiernym arendarzom trzymającym arendę w 1740 r. o zabranie piwa uwarzonego ze słodu zmielonego jeszcze przed świętami (6 korcy słodu).",
        "kwoty_i_podatki": "6 korcy słodu piwnego (5 korcy pozostało do warzenia)",
        "transkrypcja": (
            "59v\n"
            "...pchnąć Waszeci tego napaśnika y tom widział że żołnierka popchnęła go aż się wywrócił y inny to oświadczył ale nie wiem za co go popchnęła.\n"
            "4tus Testis Uczciwy Kazimierz Kłyszowski Dzwonnik Kościelny zeznał żem przyszedł do Szapsy ze dwiema kucharzami klasztornym y żydowskim kazaliśmy sobie dać wódki przy którym posiedzeniu rozmawialiśmy o chorobach y o innych rzeczach tom widział że Szapsa po izbie krzątał się po czym przyszedł z dworu ten człowiek z hałasem do izby na ten czas kiedy ten hałas był na dworze gdyż ten hałas wprost się stał iak skoro my przyszli do Szapsy.\n"
            "5tus Testis Jakub Kędziora zeznał żem w ten dzień był słaby kiedy hałas był na dworze y leżałem za piecem na ten czas kiedy przyszedł Kłyszowski y kucharz do których wyszedłem z sieni y mnie wołali do siebie mówiąc do mnie że rozmawiajmy żeby kto swój żałował się bić że ona krzyczała com to uważał że Szapsa był w izbie swoiey dziecię piastując na ręku w tym czasie prędko z zapieca wyszedłem na izbę w prędkim czasie przyszedł sendyk y z Żydami którzy do siebie mówili ale nie wiem o co.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Dominicam Conductus pxa 1740 Anno\n"
            "Przed tymże Urzędem y Aktami ninieyszemi personaliter stanąwszy Niewierny Marek Eliaszowicz Obywatel Krasnicki Solennie się protestował przeciw Niewiernym Arendarzom teraz w Roku Ninieyszym 1740 Arendę trzymającym iż protestantowie zmleli słodu piwnego przed świętami nim pytel zadeklarował na tenże świętami tego słodu protestantowie zrobili po trosze dwa razy piwa gdyż sklepu nie mają, a od tych dwóch razy po trosze piwa zrobienia zostało się im słodu korcy pięć, z którego słodu po świętach kazali piwo zrobić y to piwo Arendarze kazali protestantom zabrać, czym się protestantowie wymawiali żeśmy z innego słodu nie robili piwa tylko z tych korcy 6 które przed święty mleli."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "124",
        "pagina": "pag. 60",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Manel Abramowicz (Niewierny, obywatel kraśnicki, donator); Leia Abramowiczowa (żona Manela, donatorka); "
            "Feydza [Feyga] (córka Manela i Lei, wdowa, obdarowana)"
        ),
        "kategoria": "Donacja nieruchomości (żydowska)",
        "opis_sprawy": "Dwa wpisy z maja 1740 r.: 1) zapis/donacja z 17 maja 1740 r. (wtorek po niedzieli Cantate) przed urzędem wójtowskim i ławniczym przez Niewiernych Manela Abramowicza i żonę jego Leję Abramowiczową obywateli kraśnickich na rzecz córki swej Feydzy wdowy — ustępują jej kawałek placu blisko furtki ku mogiłkom żydowskim ze zrębem na izdebkę bez powały i dachu (szerokości 7 łokci od ściany Manela do pustego placu przy drodze), z prawem dobudowania i wieczystą własnością oraz zastrzeżeniem mieszkania dla rodziców do śmierci; 2) nagłówek sesji z 20 maja 1740 r. (piątek przed niedzielą Rogationum, ciąg dalszy na pag. 60v).",
        "kwoty_i_podatki": "Plac ze zrębem na izdebkę (7 łokci szerokości)",
        "transkrypcja": (
            "60.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Dominicam Cantate pxa 1740 Anno\n"
            "Przed tymże Urzędem Wóytowskim y Aktami Wóytowskiemi y Ławniczemi przysięgłemi Krasnickiemi personaliter stanąwszy Niewierni Manel Abraamowicz y Leia Abramowiczowa Małżonka iego Obywatele Krasniccy zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale jaśnie jawnie y dobrowolnie zeznali y słowy wyrazliwemi wyznali iż oni puszczaią Feydze Corce Swey Wdowie plac kawałek blisko furtki ku mogiłkom żydowskim leżący na którym placu iest zrąb na izdebkę zbudowany bez powały y dachu, którego zrębu iest łokci na szerokość półósma placu pustego krom zrębu łokci na długość półczternasta tegoż placu niezabudowanego na szerokość tego zrębu wyższey łokci siedm od ściany pomienionego Manella Abramowicza aż do pustego placu do drogi. Więc ci pomienieni małżonkowie pomienioney Feydze Corce swoiey tenże kawałek placu y z tym zrębem z pozwoleniem ich dobudować jako swóy własny czasy wiecznemi daią daruią y wiecznemi czasy rezygnuią, to sobie ciż pomienieni małżonkowie ażeby do śmierci swey wolne pomieszkanie przy teyże Feydze corce swey. To deklaruiąc teyże Feydze corce swey że my cokolwiek winni komu jesteśmy to my powinni każdego uspokoić ani innym dzieciom z tego kawałka placu y zrębu nie płacić [?] ale iey wolno będzie dać przedać darować y na swóy pożytek iaki będzie rozumiała z swemi sukcesorami obracać to iest do Akt Ninieyszych zapisano y wydano.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 6ta ante Dominicam Rogationum pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "125",
        "pagina": "pag. 60v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Icek Ezerowicz [Izrael Ezerowicz / Marek Abramowicz] (Niewierny, obywatel kraśnicki, instygator); "
            "Zofija Dzięgielowska (żołnierka, świadek); stary Izrael (wspomniany); Ezra Liberman (pozwany); "
            "Skirka Łucina [Skirwa Łucina?] (wdowa, świadek); "
            "Paweł Czapliński (Uczciwy, obdukowany / instygator); Marcin Latosiewicz (Uczciwy, pozwany); Stanisław Bałassa (Uczciwy, świadek)"
        ),
        "kategoria": "Inkwizycja / Obdukcja pobicia",
        "opis_sprawy": "Trzy wpisy z maja 1740 r.: 1) inkwizycja z 20 maja 1740 r. na instancję Niewiernego Icka Ezerowicza — 1. świadek Zofija Dzięgielowska żołnierka zeznaje, jak mieszkając z mężem u starego Izraela była świadkiem napaści Ezry Libermana na dzieciątko mające na szyi mosiężne bieżmany i wilczy kieł w mosiądz oprawny, oraz awantury z żoną w browarze; 2. świadek Skirka Łucina wdowa zeznaje o zabraniu przez Ezrę niewielkiej cynowej miski; 2) obdukcja z 23 maja 1740 r. (poniedziałek przed Wniebowstąpieniem) Pawła Czaplińskiego (rana cięta na czole, uderzenia kijem w głowę, rana małego palca, zdarta skóra lewej ręki i wyrwana czupryna), oskarżającego Marcina Latosiewicza; 3) początek inkwizycji z 27 maja 1740 r. (piątek po Wniebowstąpieniu) na instancję Pawła Czaplińskiego — 1. świadek Stanisław Bałassa (ciąg dalszy na pag. 61).",
        "kwoty_i_podatki": "Brak (mosiężne bieżmany, wilczy kieł w mosiądzu, miska cynowa)",
        "transkrypcja": (
            "60v\n"
            "Na Instancyą Niewiernego Icka Ezerowicza [przekreślone: Izraela Ezerowicza / Marka Abramowicza] Obywatela Krasnickiego wysłuchana iest Inkwizycyą:\n"
            "1mus Testis Zofija Dzięgielowska Żołnierka zeznała iż ia mieszkając z mężem moim u Izraela starego iednego czasu przyszedł do izby Ezra Liberman, a dziewka iego niewiastka leżała w kołibce w tym przyszedłszy Ezra do dziecięcia które miało na szyi mosiężne bieżmany y wilczy kieł w mosiądz oprawny to wisi na to rzemusz dziecięciu na szyi na grubym powrozku tenże Ezra pochwyciwszy za te bieżmany aż dziecię już śliny toczyło matka tego dziecięcia poczęła krzyczeć a niewiastka iego którą szarpał co ia widząc z mężem moim krzywdę ich poczęliśmy narzekać na niego po tym Ezra nas z mężem począł konfundować czego nie mogąc ścierpieć ażem go z izby wypchnęła po małej chwili powrócił do browaru y tam przyszedłszy do browaru ciężko mnie konfundował y publikował którego my ztamtąd wypchnąć musieli.\n"
            "2dus Testis Skirka Łucina Wdowa zeznała że przyszedł Ezra y wziął miskę niewielką cynową o którą się poczęli z Żydem przemawiać o gom nie rozumiała o co którym musiał wziąć y pokazać się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Ascensionis Christi Domini pxa 1740 Anno\n"
            "Obductio Uczciwego Pawła Czaplińskiego który pokazał takowe razy na czole raz przecięty wzdłuż na członek y na twarzy w głowie uderzono kijem w żyłę na prawey ręce na małym palcu raz przecięty do kości na lewey ręce raz z skóry zbity między łokciem y pięścią y włosy z czupryny prezentował któremu pobiciu dał winę Uczciwemu Marcinowi Latosiewiczowi na co obduktant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Ascensionis in Coelum Christi Domini pxa 1740 Anno\n"
            "Na Instancyą Uczciwego Pawła Czaplińskiego wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor talis:\n"
            "1mus Testis Uczciwy Stanisław Bałassa tacto pectore rew..."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part4 + records_part5

with open("/home/ubuntu/workspace/Gen/main_data_j31_part5.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j31_part5.json: {len(combined)} rekordów (skany 1-{len(combined)}).")
