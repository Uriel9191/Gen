import json

with open("main_data_j24_part9.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 226,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 109r (pag. 109)",
        "data_rok": "1759",
        "data_szczegolowa": "12–15 VI 1759 (Feria 3tia ante Festum Corporis Xti)",
        "kategoria": "Obdukcja Walentego Szafranskiego przeciw Kazimierzowi Młynarskiemu; początek sesji z 15 VI 1759",
        "osoby_i_podmioty": "Walenty Szafrański [Szafranski? / Sołowiński?]; Kazimierz Młynarski (cechmistrz kunsztu szewskiego)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 12 VI 1759 r. (wtorek przed Bożym Ciałem): obdukcja ran Walentego Szafrańskiego [Szafranskiego? / Sołowińskiego?], który oskarża cechmistrza kunsztu szewskiego Kazimierza Młynarskiego o skopanie nogami i podkówkami w gospodzie z groźbą zabicia. Na dole strony nagłówek nowej sesji z 15 VI 1759 r. (Feria 6ta infra Octavam Corporis Xti).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia ante Festum Corporis Xti proxima Anno Domini 1759 [12 VI 1759].\n"
            "Obdukcia uczciwego Walentego Szafranskiego [Szafrańskiego? / Sołowińskiego?], który przyszedłszy do urzędu naszego prezentował "
            "rany swoie zbite y krwawe: naprzód warga cała spuchła y nabrzmiała, nos cały zapuchły, twarz lewa nabrzmiała, z nosa krew "
            "płynęła y ta krew brocząca nayduie się, zęby wierzchnie ruszaią się, na piersiach zdrap krwawy napuchnięcia, y do tego nogami "
            "y podkówkami kował, na głowie fustyguie całe y na wszystkie ciało winę daie uczciwemu Kazimierzowi Młynarskiemu Cechmistrzowi "
            "kunsztu szewskiego, y do tego bił jak mu się podobało, brat się w gospodzie stary, y zaraz mówił: czego mi gorący iasź "
            "y trupa mi zostawisz.\n"
            "Sub eodem.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta infra Octavam Corporis Xti Anno Domini 1759 [15 VI 1759]."
        ),
        "uwagi": "Paginacja 109; początek Partii 10 (skany 226–250).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 227,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 109v",
        "data_rok": "1759",
        "data_szczegolowa": "15–16 VI 1759 (Feria Sabb. infra Octavam Corporis Xti)",
        "kategoria": "Manifestacja Jakuba Jasińskiego przeciw Grzegorzowi Kowalczykowi o grunty Stasiowskie",
        "osoby_i_podmioty": "Jakub Jasiński; Grzegorz Kowalczyk (mieszczanin urzędowski, sukcesor gruntów Stasiowskich)",
        "kwoty_podatki": "grunty Stasiowskie",
        "opis_pozycji": "Manifestacja uczciwego Jakuba Jasińskiego z 15 VI 1759 r. przeciw Grzegorzowi Kowalczykowi, zeszłego mieszczanina urzędowskiego sukcesorowi gruntów nazwanych Stasiowskich, o niestawienie się na termin wyznaczony dekretem, mitrężenie czasu i nałożenie aresztu na sukcesję. Na dole nagłówek sesji z 16 VI 1759 r.",
        "transkrypcja": (
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Jakub Jasiński solennie y jako naysolenniey manifestował "
            "się y protestował przeciw Grzegorza Kowalczyka zeszłego mieszczanina urzędowskiego, a teraznieyszego sukcessora gruntów "
            "nazywanych Stasiowskich, który będąc według dylacyi sądu na dzień dzisiejszy z Dekretu naznaczonego na dzień piątkowy "
            "a stronę do Dekretu stanąć... bydz nie stanął y blisko trzech niedziel manifestanta poniewiera y do tego maiąc na uwadze "
            "manifestant y mitrężenie czasu na dzisiejszy prawny termin manifestant sam stawił, y do tego areszt rzucił od manifestanta "
            "że póty skutku ta sprawa nie weźmie puki finalny nie stanie Dekret wszystkiey sukcessyi o który się upominał...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnic. Feria Sabb. infra Octavam Corporis Xti 1759 anno [16 VI 1759]."
        ),
        "uwagi": "Kontynuacja sporu o grunty Stasiowskie z końca Partii 9.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 228,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 110r (pag. 110)",
        "data_rok": "1759",
        "data_szczegolowa": "16–20 VI 1759 (Feria 4ta ante Festum S. Joannis Baptistae)",
        "kategoria": "Areszt Marcina Morela na domostwo Kazimierza Rachunia; sprawa Walentego Rachunia przeciw szwagrowi Marcinowi Morelowi",
        "osoby_i_podmioty": "Marcin Morel (deputat kraśnicki, zięć/szwagier); Kazimierz Rachuń [Rachoń?]; Walenty Rachuń [Rachoń?]; matka Walentego Rachunia",
        "kwoty_podatki": "domostwo Rachuniowskie",
        "opis_pozycji": "1) Areszt z 16 VI 1759 r. przyjęty od deputata Marcina Morela na domostwo Kazimierza Rachunia [Rachonia?] wobec braku zgody między siostrami i matką co do budynku. 2) Sesja z 20 VI 1759 r.: sprawa Walentego Rachunia [Rachonia?] z asystencją matki przeciw zięciowi Marcinowi Morelowi o tenże areszt domostwa — dylacja na zgodę przez dwóch przyjaciół.",
        "transkrypcja": (
            "Areszt przyjęty od Sławet. Marcina Morela Deputata Krasn. M.K. racyone domostwa Kazimierza Rachunia [Rachonia?] gdyż uczciwy "
            "Rachuń [Rachoń?] z tey nie chcą rozporządzenia między siostrami swymi y matką... do pobudynku w którey materyi wyż wyrażony "
            "areszt kładzie, któren iest przyjęty w urzędzie naszym.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum Sancti Joannis Baptistae Proxima Anno Domini 1759 [20 VI 1759].\n"
            "W sprawie przez uczciwego Walentego Rachunia [Rachonia?] in assistentya matki swoiey aktora sprawy z iedney a pozwanego "
            "Sławet. Marcina Morela zięcia swego M.K. z drugiey racyone aresztu domostwa od pozwanego ażeby aktor nie reperował, daiąc "
            "racyę żeby nie tykał domostwa... Sąd nasz niniejszy obopólny daie dylacyą na przyjaciół ażeby obie strony... pod dwóch "
            "przyiaciół między temiż stronami uczynili zgodę, a gdyby się przyiaciele nie zgodzili obie strony bez pozwu na termin następuiący stawali."
        ),
        "uwagi": "Paginacja 110; spór rodzinny między Rachoniami (Rachuniami) a deputatem Marcinem Morelem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 229,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 110v",
        "data_rok": "1759",
        "data_szczegolowa": "21–22 VI 1759 (Feria 5ta i 6ta ante Festum S. Joannis Baptistae)",
        "kategoria": "Sprzedaż browaru przez starozakonną Chanę Irzakównę braciom Leybusiewiczom za 90 zł; interrogatoria Mikołaja Biegaya przeciw Gadomskiemu",
        "osoby_i_podmioty": "Chana [Hana?] (córka zmarłego Irzaka); Irzak (zmarły); Chłopkowski [Stochowski?]; Herszek Leybusiewicz; Szmul Leybusiewicz; Mikołaj Biegay [Biegaj]; Gadomski (wielmożny pan); Grzegorz Jardzik (świadek)",
        "kwoty_podatki": "90 zł (browar na połowicę)",
        "opis_pozycji": "1) Sesja z 21 VI 1759 r.: zeznanie starozakonnej Chany [Hany?], starszej córki zmarłego Irzaka, o sprzedaży połowy browaru (między Chłopkowskim a ogrodem kościelnym) za 90 zł starozakonnym Herszkowi i Szmulowi Leybusiewiczom, z podpisem hebrajskim. 2) Sesja z 22 VI 1759 r.: początek interrogatoriów Mikołaja Biegaya przeciw wielmożnemu panu Gadomskiemu (zeznanie Grzegorza Jardzika).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnic. Feria 5ta ante Festum Sancti Joannis Baptistae proxima Anno Domini 1759 [21 VI 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Starozakonna Chana [Hana?] Irzaka nieboszczyka starsza curka "
            "zeznała y wyraźnemi słowy wyznała jako prawdziwy swój browar na połowicę leżący między miedzami z iedney strony uczciwy "
            "Chłopkowski [Stochowski?], z drugiey strony ogrodu kościelnego za sumę złotych 90 wiecznemi czasy przedała nic sobie prawa ani "
            "sukcessorów nie zostawuiąc y do tego browaru w intromissyi groszaka starozakonnym Herszkowi Leybusiewiczowi y Szmulowi "
            "Leybusiewiczowi y do tego browaru intromissyi pozwoliła, na co kwitacyą dodaiąc tejże kupioney y wyrażoney kupczyzny uczyniła, "
            "na co dla lepszej wiary ręką własną podpisuie się [podpis hebrajski].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta ante Festum Sancti Joannis Baptistae proxima Anno Domini 1759 [22 VI 1759].\n"
            "Interrogatorya ex Parte Famati Nicolai Biegay Contra Magnificum Dominum Gadomski.\n"
            "Testis Honestus Gregorius Jardzik antoppid. Cras. zeznał jako świadek mówił... [ciąg dalszy na fol. 111r]."
        ),
        "uwagi": "Transakcja browarna w kahale kraśnickim z podpisem hebrajskim oraz spór rajcy z wielmożnym Gadomskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 230,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 111r (pag. 111)",
        "data_rok": "1759",
        "data_szczegolowa": "22–23 VI 1759 (Vigilia S. Joannis Baptistae)",
        "kategoria": "Dokończenie zeznania Grzegorza Jardzika; remonifestacja Grzegorza Kowalczyka; początek obdukcji pasierbicy Antoniego Pałki",
        "osoby_i_podmioty": "Grzegorz Jardzik; Gadomski; Grzegorz Kowalczyk; Jakub Jasiński; Antoni Pałka; Marianna (pasierbica Antoniego Pałki)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Grzegorza Jardzika w sprawie przeciw Gadomskiemu. 2) Remonifestacja Grzegorza Kowalczyka z 22 VI 1759 r. przeciw Jakubowi Jasińskiemu o niestawienie się i mitrężenie czasu. 3) Sesja z 23 VI 1759 r. (wigilia św. Jana Chrzciciela): początek obdukcji dziewczyny Marianny, pasierbicy Antoniego Pałki, przyprowadzonej przez matkę.",
        "transkrypcja": (
            "Pana Gadomskiego bray orał... na odwagę poszło... ponieważ bydło chcieli uprowadzić... Pan Gadomski radził się świadka czyli "
            "dać czyli nie, a świadek na to nic nie odpowiedział. Więcey ten świadek nie zeznał.\n"
            "Sub eodem actu. Przed tymże urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Grzegorz Kowalczyk Possessor "
            "teraznieyszy solennie y jako naysolenniey remonifestował się y protestował przeciw uczciwego Jakuba Jasińskiego, który "
            "uczyniwszy manifest przeciw manifestanta o to że na termin naznaczony nie stanął do sądu, ale widząc z ugodą wyrażonym "
            "manifestant że mówił lubo nie stanął na termin ale na przyszły piątek stanę, lecz manifestant stawiwszy do sądu ale Jakub "
            "Jasiński nie stanął, w którey materyi manifestant maiąc o mitrężenie czasu jako naysołenniey manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicen. Sabbatho in Vigilia Sancti Joannis Baptistae Anno Domini 1759 [23 VI 1759].\n"
            "Obdukcia uczciwego Antoniego Pałki M.K. Pasierbicy na Imię Marianna, którą to dziewczynę matka sama do urzędu naszego "
            "przyprowadziła [ciąg dalszy na fol. 111v]."
        ),
        "uwagi": "Paginacja 111; sesje z 22–23 VI 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 231,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 111v",
        "data_rok": "1759",
        "data_szczegolowa": "23–25 VI 1759 (Feria Secunda post Festum S. Joannis Baptistae)",
        "kategoria": "Dokończenie obdukcji Marianny przeciw Łukaszowi Rymarczykowi; manifestacja Matyasza Piotrowczyka; areszt Zofii Piotrowczykowej",
        "osoby_i_podmioty": "Marianna (pasierbica Pałki); Łukasz Rymarczyk; Matyasz Piotrowczyk; Marcin Piotrowczyk (syn); Matyasz Kilianek; Zofia Piotrowczykowa (wdowa)",
        "kwoty_podatki": "zbiór na gruncie",
        "opis_pozycji": "1) Dokończenie obdukcji pasierbicy Marianny oskarżającej o pobicie Łukasza Rymarczyka. 2) Sesja z 25 VI 1759 r.: manifestacja Matyasza Piotrowczyka przeciw Matyaszowi Kiliankowi o pobicie syna Marcina w rynek i za ucho. 3) Areszt położony przez wdowę Zofię Piotrowczykową na zbiór na jej własnym gruncie.",
        "transkrypcja": (
            "prowadziwszy prezentowała rany zbite y sinie: naprzód pod prawą łopatką raz siny na półtora członka wdłuż, wkoło... na krzyżu "
            "raz siny... nad uchem na prawey stronie, na lewey stronie na krzyżu raz siny, na skroni... smutna twarz cała zbita y krwią "
            "zaszła, na plecy całe y na wszystkie członki fustyguie, winę daie uczciwemu Łukaszowi Rymarczykowi M.K.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda post Festum Sancti Joannis Baptistae 1759 anno [25 VI 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Matyasz Piotrowczyk M.K. solennie y jako naysolenniey "
            "manifestował się y protestował przeciw uczciwego Matyasza Kilianka M.K. o to jako manifestanta bez daney racyi syna na Imię "
            "Marcina bił pięścią y za ucho uderzył, na głowę y na gorące członki ponieważ sponiewierany jest, o który krywdę swoie y syna "
            "swego manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwa Zofia Piotrowczykowa wdowa aresztowała "
            "zbiór na gruncie swoim własnym, któren nie ma [ciąg dalszy na fol. 112r]."
        ),
        "uwagi": "Sesja z 25 VI 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 232,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 112r (pag. 112)",
        "data_rok": "1759",
        "data_szczegolowa": "25 VI 1759",
        "kategoria": "Dokończenie aresztu Zofii Piotrowczykowej; dekret w sprawie Antoniego Pałki przeciw Łukaszowi Rymarczykowi",
        "osoby_i_podmioty": "Zofia Piotrowczykowa; Antoni Pałka; Marianna (pasierbica); Łukasz Rymarczyk",
        "kwoty_podatki": "7 grzywien stronie i sądowi per medium",
        "opis_pozycji": "1) Dokończenie wpisu o areszcie Zofii Piotrowczykowej wdowy. 2) Wyrok w sprawie Antoniego Pałki przeciw Łukaszowi Rymarczykowi o pobicie pasierbicy: sąd skazuje Rymarczyka na 7 grzywien (stronie i sądowi po połowie), dobrowolne więzienie i przeproszenie.",
        "transkrypcja": (
            "nie ma mieć kawałka y żaden zbierać nie powinien puki się nie rozsądzi, y ten areszt przyjęty y na wręcz nie powinien używać "
            "y tykać... nie powinien.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda post Festum Sancti Joannis Baptistae Anno Domini 1759 [25 VI 1759].\n"
            "W sprawie przez uczciwego Antoniego Pałki M.K. aktora sprawy z iedney a pozwanego uczciwego Łukasza Rymarczyka M.K. z drugiey "
            "a to racyone pobicia pasierbicy aktorowey jako obdukcyą świadczy o pobicie opisaney. Lubo pozwany skłonił się do skody "
            "swoiey, ale winy nie wyprowadził... Sąd niniejszy obopólny zważywszy do sprawiedliwości nakazuie ażeby pozwany za niesłuszne "
            "pobicie aktora pasierbicy jako się samo pozwany przed sądem naszym przyznał... ma dać grzywien 7 stronie y sądowi per medium "
            "y do tego aktora przeprosić. Po przeczytanym Dekrecie pozwany ma pójść na dobrowolne więzienie y póty siedzieć będzie puki "
            "strony y sądu nie uspokoi... Aktor kontentował się Dekretem, pozwany kontentował się także."
        ),
        "uwagi": "Paginacja 112; wyrok w sprawie Pałki z Rymarczykiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 233,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 112v",
        "data_rok": "1759",
        "data_szczegolowa": "25–26 VI 1759 (Feria 3tia ante Festum SS. Petri et Pauli)",
        "kategoria": "Rękojmia Andrzeja Zratkowskiego i Andrzeja Rymarczyka; manifestacja przeciw Antoniemu Pałce; obdukcja Łukasza Pałki",
        "osoby_i_podmioty": "Andrzej Zratkowski [Zdratkowski?]; Andrzej Rymarczyk; Łukasz Rymarczyk; Antoni Pałka; Łukasz Pałka",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Poręczenie Sławetnego Andrzeja Zratkowskiego [Zdratkowskiego?] i Andrzeja Rymarczyka za Łukaszem Rymarczykiem, potwierdzone krzyżykami. 2) Manifestacja Andrzeja Zratkowskiego przeciw Antoniemu Pałce o znieważenie (sponiewieranie). 3) Sesja z 26 VI 1759 r.: początek obdukcji Łukasza Pałki.",
        "transkrypcja": (
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławet. Andrzej Zratkowski [Zdratkowski?] M.K. y Andrzej Rymarczyk "
            "za uczciwym Łukaszem Rymarczykiem ręczyli jako et pastanti oddadzą, y dla lepszej wiary y wagi jako nieumieiący pisać znakiem "
            "krzyża świętego utwierdzaią: Andrzej Zratkowski (+), Andrzej Rymarczyk (+).\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławet. Andrzej Zratkowski [Zdratkowski?]... "
            "solennie y jako naysolenniey manifestował się y protestował przeciw uczciwego Antoniego Pałki M.K. o to jako manifestantowi "
            "sponiewierał że ja wasz z miastney... i do tego mówił łotrze...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria 3tia ante Festum SS. Petri et Pauli Apostolorum proxima Anno Domini 1759 [26 VI 1759].\n"
            "Obdukcia uczciwego Łukasza Pałki Mieszcz. Krasnic. który przyszedłszy do urzędu naszego prezentował [ciąg dalszy na fol. 113r]."
        ),
        "uwagi": "Sesja z 26 VI 1759 r.; poręczenie za Łukaszem Rymarczykiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 234,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 113r (pag. 113)",
        "data_rok": "1759",
        "data_szczegolowa": "26 VI 1759",
        "kategoria": "Dokończenie obdukcji Łukasza Pałki przeciw Jakubowi Bieteckiemu; zapis starozakonny o sklepie górnym",
        "osoby_i_podmioty": "Łukasz Pałka; Jakub Bietecki (młynarz grobelny); matka Łukasza Pałki; Szloma [Majer? / Leyzor?] (starozakonny); Helia Herszkówna (żona?)",
        "kwoty_podatki": "sklep górny",
        "opis_pozycji": "1) Dokończenie obdukcji Łukasza Pałki (rany na głowie, skroni, piersiach i łopatce), który o pobicie siebie i znieważenie własnej matki oskarża młynarza grobelnego Jakuba Bieteckiego z żoną. 2) Początek zapisu starozakonnego dotyczącego rozporządzenia domostwem i sklepem górnym (wzmiankowana Helia Herszkówna).",
        "transkrypcja": (
            "prezentował rany swoie: naprzód na głowie na skroni prawey raz zbity siny do krwi, napuchła cała skroń, w tyle głowy guz wielki "
            "napuchły... za uchem lewym guz długości na członka jednego... na piersi prawey raz krwią zaszły y napuchły... na lewey łopatce "
            "raz siny krwią zaszły... cały członki jest zbity y sponiewierany... winę daie uczciwemu Jakubowi Bieteckiemu z żoną młynarzowi "
            "grobelnemu.\n"
            "Sub eodem actu. Także też y matkę własną sponiewierał y bitą za ucho y po piersi, y to matka zeznała jako Jakub Bietecki mówił "
            "że się nie boię tego krzywego... y do tego stydliwe członki pokazała przed ludźmi groźnemi...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi stanąwszy personaliter starozakonny [Szloma? / Majer?]... według rozporządzenia "
            "domostwa zostawił tak górnemi jako y dolnemi zostauiąc... z Helią Herszkówną... do sklepu górnego żadnego życzenia [ciąg dalszy na fol. 113v]."
        ),
        "uwagi": "Paginacja 113; obdukcja przeciw młynarzowi grobelnemu Jakubowi Bieteckiemu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 235,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 113v",
        "data_rok": "1759",
        "data_szczegolowa": "26–27 VI 1759 (Feria 4ta ante Festum SS. Apostolorum)",
        "kategoria": "Podpis hebrajski; sprawa Feygi Słapianki przeciw Antoniemu Petrykowskiemu; zeznanie Matyasza Stróżnika",
        "osoby_i_podmioty": "Feyga Słapianka (starozakonna); Antoni Petrykowski (dawny rajca); Krzysztofowa Grzybowa [Grzybkowa?] (wdowa); Matyasz Stróżnik (świadek); Matyasz Kawka",
        "kwoty_podatki": "naczynia browarne; tatarczysko",
        "opis_pozycji": "1) Dokończenie zapisu starozakonnego z podpisem hebrajskim. 2) Sprawa starozakonnej Feygi z domu Słapianki przeciw dawnemu rajcy Antoniemu Petrykowskiemu o naczynia browarne (dylacja do piątku). 3) Sesja z 27 VI 1759 r.: zeznanie Matyasza Stróżnika na instancję wdowy Krzysztofowej Grzybowej przeciw Matyaszowi Kawce o nieoranie ugoru, a jedynie tatarczyska.",
        "transkrypcja": (
            "od tego zrzeczenie czyni, na co dla lepszej wiary podpisuie się [podpis hebrajski].\n"
            "Sub eodem actu. W sprawie przez starozakonną Feygę de gente Słapiankę aktorkę sprawy z iedney, a pozwanego Sławet. Antoniego "
            "Petrykowskiego Dawnego Raycę z drugiey, a to racyone naczynia browarnego o które się upomina od pozwanego... Sąd nasz daie "
            "dylacyą do dnia piątkowego ażeby aktorka wyprowadziła wizyą y obie strony stawały bez pozwu...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum SS. Appostol. proxima 1759 anno [27 VI 1759].\n"
            "Na instancyą uczciwey Krzysztofowey Grzybowey [Grzybkowej?] wdowy zeznał uczciwy Matyasz Stróżnik M.K. w poselstwie będąc do "
            "uczciwego Matyasza Kawki jako perswadował żeby za zimę ugoru nie brał ani siał, a uczciwy Matyasz Kawka odpowiedział że "
            "nie będzie tykał żadney skiby tylko Tatarczysko które jest za... [ciąg dalszy na fol. 114r]."
        ),
        "uwagi": "Sesja z 27 VI 1759 r.; wzmianka o tatarczysku i naczyniach browarnych.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 236,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 114r (pag. 114)",
        "data_rok": "1759",
        "data_szczegolowa": "27 VI 1759",
        "kategoria": "Kwitacja Feygi Słapianki; dekret Marcina Morela przeciw Walentemu Rachuniowi (deprekacja i wadium 14 grzywien)",
        "osoby_i_podmioty": "Matyasz Stróżnik; Feyga Słapianka; Antoni Petrykowski; Marcin Morel (deputat kraśnicki); Walenty Rachuń [Rachoń?]",
        "kwoty_podatki": "wadium 14 grzywien",
        "opis_pozycji": "1) Dokończenie zeznania Matyasza Stróżnika. 2) Oświadczenie starozakonnej Feygi Słapianki o pozostawieniu browaru przy Antonim Petrykowskim (podpis hebrajski). 3) Dekret w sprawie deputata Marcina Morela przeciw Walentemu Rachuniowi [Rachoniowi?] o zadawanie niegodziwych słów i spłacunku: nakaz przeproszenia (deprekacji) w domu aktora przy dwóch godnych osobach, 2 dni więzienia oraz wadium 14 grzywien.",
        "transkrypcja": (
            "ani orał ugór tylko Tatarczysko pozwolił. Więcey ten świadek nie zeznał.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter starozakonna Feyga de gente Słapianka maiąc "
            "prawą stronę domostwa tudzież y ogniowe naczynie takie o browar jako tymi czasy siedział Sławet. Antoni Petrykowski... "
            "do prawa zostawuie... dla lepszej wiary ręką własną podpisuie się [podpis hebrajski].\n"
            "Sub eodem actu. W sprawie przez Sławet. Marcina Morela Deputata Krasnic. aktora sprawy z iedney, a pozwanego uczciwego "
            "Walentego Rachunia [Rachonia?] M.K. z drugiey, a to racyone aktorowi wymówienia że ojcowa dałem spłacunek domu y pasaru... "
            "Sąd niniejszy obopólny nakazuie ażeby pozwany wziąwszy sobie dwóch godnych osób w dom aktora solenną przez tych samych "
            "uczynił deprekacyą y na potym zgoda między temi stronami; sąd nasz zapisuie jeżeliby kiedy bądź na przyszłość wymówił "
            "sub Vadio grzywien 14 stronie y sądowi per medium y więzienia dni dwa... Obie strony kontentowały się Dekretem."
        ),
        "uwagi": "Paginacja 114; wadium 14 grzywien zabezpieczające zgodę między Morelem a Rachoniem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 237,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 114v",
        "data_rok": "1759",
        "data_szczegolowa": "27 VI 1759",
        "kategoria": "Dekret Andrzeja Zratkowskiego przeciw Walentemu Rachuniowi; dylacja Krzysztofowej Grzybowej przeciw Matyaszowi Kawce",
        "osoby_i_podmioty": "Andrzej Zratkowski [Zdratkowski?] (instygator miejski); Walenty Rachuń [Rachoń?]; Krzysztofowa Grzybowa [Grzybkowa?] (wdowa); Matyasz Kawka",
        "kwoty_podatki": "2 grzywny sądowi per medium",
        "opis_pozycji": "1) Wyrok w sprawie instygatora miejskiego Andrzeja Zratkowskiego [Zdratkowskiego?] przeciw Walentemu Rachuniowi [Rachoniowi?] o pobicie i dyfamację sługi miejskiego: 2 grzywny sądowi, deprekacja w domu aktora przy ludziach godnych oraz dobrowolne więzienie. 2) Sprawa wdowy Krzysztofowej Grzybowej [Grzybkowej?] przeciw Matyaszowi Kawce o ćwierć pola — dylacja do soboty.",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "W sprawie przez Sławet. Andrzeja Zratkowskiego [Zdratkowskiego?] Instygatora mieyskiego aktora sprawy z iedney, a pozwanego "
            "uczciwego Walentego Rachunia [Rachonia?] M.K. z drugiey, a to racyone pobicia aktora y słów niegodziwych wymówienia, a że pozwany "
            "porwał się na mieyskiego sługę... Sąd niniejszy obopólny nakazuie ażeby za pobicie y dyffamacyą aktora pozwany ma dać "
            "grzywien dwie sądowi per medium y osobną aktorowi pozwany uczynić powinien deprekacyą w domu aktora przez ludzi godnych, "
            "y na potym pozwany ma na upomnienie ażeby się nie porywał na urzędnika pod wielką karą y grzywnami... Po przeczytanym "
            "Dekrecie pójść ma na dobrowolne więzienie... Obie strony Dekretem kontentowały się.\n"
            "Sub eodem actu. W sprawie przez uczciwey Krzysztofowey Grzybowey [Grzybkowej?] wdowy aktorki sprawy z iedney, a pozwanego "
            "uczciwego Matyasza Kawki M.K. z drugiey, a to racyone ćwierci pola... którą trzymał pozwany bez lat kilka... Sąd nasz "
            "niniejszy obopólny daie dylacyą [ciąg dalszy na fol. 115r]."
        ),
        "uwagi": "Ochrona prawna instygatora miejskiego jako funkcjonariusza magistratu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 238,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 115r (pag. 115)",
        "data_rok": "1759",
        "data_szczegolowa": "27 VI 1759",
        "kategoria": "Dokończenie dylacji Grzybowej z Kawką; manifestacja wójta Michała Krzywickiego przeciw Stanisławowi Krzeszowskiemu i Antoniemu Okoniowi",
        "osoby_i_podmioty": "Krzysztofowa Grzybowa [Grzybkowa?]; Matyasz Kawka; Michał Krzywicki (wójt kraśnicki); Stanisław Krzeszowski [Kreszowski?] (burmistrz); Antoni Okoń",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie dylacji w sprawie Grzybowej z Kawką (z możliwością zgody przez przyjaciół). 2) Przekreślony początek wpisu wójta. 3) Manifestacja wójta kraśnickiego Michała Krzywickiego wraz z całą wspólnotą ławniczą przeciw burmistrzowi Stanisławowi Krzeszowskiemu [Kreszowskiemu?] i Antoniemu Okoniowi o sprowadzenie stron do domu bez udziału urzędu.",
        "transkrypcja": (
            "do soboty następuiącey ponieważ sąd nasz potrzebuie lepszej informacyi ażeby obie strony bez pozwu stawały...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi stanąwszy personaliter Zacnie Urodzony Woyt Michał Krzywicki cum tota "
            "comunitate sua scabinali solennie y jako naysolenniey manifestował się y protestował przeciwko Sławet. Stanisława [Krzeszowskiego?] "
            "y Antoniego Okonia mieszcz. krasn. o to że pan Stanisław Kres: Burmistrz y Antoni Okoń rzeczy bez urzędu do domu według "
            "Dekretu sprowadzili y strony, y potym napaść czyniąc..."
        ),
        "uwagi": "Paginacja 115; spór kompetencyjny wójta Michała Krzywickiego z burmistrzem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 239,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 115v",
        "data_rok": "1759",
        "data_szczegolowa": "27 VI oraz 27 XI 1759 (Feria 3tia post Festum B.V.M. Praesentat.)",
        "kategoria": "Poręczenie Szymona Krzeszowskiego za Walentym Rachuniem; manifestacja Jankla przeciw krupcerzom; nagłówek sesji listopadowej",
        "osoby_i_podmioty": "Szymon Krzeszowski [Kreszowski?] (ławnik); Walenty Rachuń [Rachoń?]; Andrzej Zratkowski [Zdratkowski?]; Marcin Morel; Jankiel [Krerzuk?] (obywatel kraśnicki); starozakonni krupcerze",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Poręczenie ławnika Szymona Krzeszowskiego [Kreszowskiego?] z 27 VI 1759 r. za Walentym Rachuniem [Rachoniem?] co do wykonania wyroków na rzecz Andrzeja Zratkowskiego i Marcina Morela (podpis krzyżykiem). 2) Manifestacja starozakonnego Jankla [Krerzuka?] przeciw starozakonnym krupcerzom o wybicie czterech szyb i zniszczenie domostwa. 3) Nagłówek nowej sesji z 27 XI 1759 r. (wtorek po Ofiarowaniu NMP).",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Sławetny Szymon Kreszowski [Krzeszowski] L.K. porękomię uczynił za uczciwym Walentym Rachuniem [Rachoniem?] jako co instancya ma "
            "uspokoić według Dekretu tak Sławet. Andrzeja Zratkowskiego tudzież Sławet. Marcina Morela uczynić powinien satysfakcyą według "
            "Dekretu, na co dla lepszej wiary nie umieiąc pisać znakiem krzyża świętego utwierdza: Szymon Kreszowski (+).\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter starozakonny Jankiel Krerzuk [?] obywatel "
            "kraśnicki solennie y jako naysolenniey manifestował się y protestował przeciw starozakonnych krupcerzów, którzy przeciw prawa "
            "uczynili że tłukli zabiwszy pięściami... pod czwarta szyba y prawie domostwo zrujnowali...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia post Festum B.V.M. Praesentat. proxima an. 1759 [27 XI 1759]."
        ),
        "uwagi": "Przejście chronologiczne w księdze z końca czerwca na koniec listopada 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 240,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 116r (pag. 116)",
        "data_rok": "1759",
        "data_szczegolowa": "27 XI 1759 (Feria 3tia post Festum B.V.M. Praesentationis)",
        "kategoria": "Rewizja kotłów z propinacji blinowskiej (Abrachowicz Wolf, skarbnik Broch, administrator Jasielski)",
        "osoby_i_podmioty": "Abrachowicz Wolf (arendarz blinowski); Broch (skarbnik chełmski); Jasielski (szlachetnie urodzony administrator)",
        "kwoty_podatki": "kocioł gorzałczany 79 funtów miedzi; kocioł piwny 45 funtów; 6 gwoździ",
        "opis_pozycji": "Szczegółowa rewizja kotłów z propinacji blinowskiej z podaniem wagi miedzi (79 funtów kocioł gorzałczany, 45 funtów kocioł piwny), które odebrał niewierny Abrachowicz Wolf, arendarz blinowski, za dzierżawy JW Pana Brocha skarbnika chełmskiego, w obecności administratora Jasielskiego. Poniżej nagłówek kolejnego aktu z 27 XI 1759 r.",
        "transkrypcja": (
            "Rewizya była kotłów z propinacyi Blinowskiey, z którey rewizyi była: naprzód imo przywieziony kocioł gorzałczany z pokrywą "
            "z rurami ważył miedzi funtów 79, ćwierć 1, na brudy ulytion... funtów 5; kocioł piwny ważył funtów 45, ćwierć 1 y pół na brudy "
            "wytrąca się funtów 3, który to kotły z propinacyi Blinowskiey odebrał niewierny Abrachowicz Wolf na ten czas arendarz Blinowski "
            "za dzierżawy JWMość Pana Brocha Skarbnika Chełmskiego, która to rewizya była przy Panu Szlachetnie Urodzonym Jasielskim na "
            "ten czas administratorze, y do tego kocioł gorzałczany lubo jest stary powinien reperować y w urzędzie naszym prezentować...\n"
            "Sub eodem actu. Tego kotła gorzałczanego była powtórna rewizya, w którey pokazało się plamaty... y ławki na gwoździów 6 do "
            "reparacyi będącey żadney szkody w kotłach... nie ma.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia post Festum B. V. Mariae Praesentationis proxima Anno Domini 1759 [27 XI 1759]."
        ),
        "uwagi": "Paginacja 116; cenna inwentaryzacja miedzianego sprzętu gorzelnianego z Blinowa.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 241,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 116v",
        "data_rok": "1759",
        "data_szczegolowa": "27–28 XI 1759 (Feria 4ta post Festum B.V.M. Praesentationis)",
        "kategoria": "Sprzedaż pół ćwierci pola na Piaskach przez Annę z Tokarzów Myśliwcową siostrzeńcowi Mateuszowi Rymarczykowi; sprawa Jurandkiewicza z Kawką",
        "osoby_i_podmioty": "Anna Tokarzówna Myśliwcowa; Stanisław Myśliwiec (mąż); Matyasz Tokarz (ojciec); Barbara Bogdanowiczówna (matka); Matusz [Mateusz] Rymarczyk (siostrzeniec); Franciszek Jurandkiewicz (ławnik); Benedykt Kawka",
        "kwoty_podatki": "21 zł (pół ćwierci pola na Piaskach)",
        "opis_pozycji": "1) Zapis sprzedaży z 27 XI 1759 r.: Anna Tokarzówna zamężna za Stanisławem Myśliwcem sprzedaje pół ćwierci pola na przedmieściu Piaski (po rodzicach Matyaszu Tokarzu i Barbarze Bogdanowiczównie) swojemu siostrzeńcowi Mateuszowi Rymarczykowi za 21 zł (podpis krzyżykiem). 2) Sesja z 28 XI 1759 r.: początek interrogatoriów ławnika Franciszka Jurandkiewicza przeciw Benedyktowi Kawce.",
        "transkrypcja": (
            "W.P. stanąwszy personaliter Anna de Giente Tokarzówna zamężnia która jest za Stanisławem Myśliwcem zeznała... iż maiąc "
            "sukcessyą po rodzicach swoich, to jest uczciwym Matyaszu Tokarzu y Barbarze de Giente Bogdanowiczównie przedmieść. kraśnickich, "
            "pół ćwierci pola leżącey na przedmieściu Piaski między miedzami z iedney strony Tarczyńskiey, z drugiey strony Wodakowskiey "
            "wiecznemi czasy przedała y zrezygnowała za sumę złot. 21 z kosztami uczciwemu Mateuszowi Rymarczykowi siestrzeńcowi swemu... "
            "Anna Myśliwcówna (+).\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta post Festum B. V. Mariae Praesentationis proxima Anno 1759 [28 XI 1759].\n"
            "Interrogatorya ex Parte Famati Francisci Jurandkiewicz Scab. Cras. Contra Honestum Bened. Kawkę [ciąg dalszy na fol. 117r]."
        ),
        "uwagi": "Transakcja gruntowa na przedmieściu Piaski i precyzyjna genealogia Anny z Tokarzów Myśliwcowej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 242,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 117r (pag. 117)",
        "data_rok": "1759",
        "data_szczegolowa": "28 XI 1759",
        "kategoria": "Zeznanie Jana Bogaty w sprawie Franciszka Jurandkiewicza przeciw Benedyktowi Kawce (koń, piła i postronek)",
        "osoby_i_podmioty": "Benedykt Kawka; Franciszek Jurandkiewicz; Jan Bogata [Boguta?] (świadek); Piotr Gołębiowski; Banach; Słomkowski",
        "kwoty_podatki": "koń; piła; postronek",
        "opis_pozycji": "Obszerne zeznanie mieszczanina Jana Bogaty [Boguty?] w sprawie Franciszka Jurandkiewicza przeciw Benedyktowi Kawce o utraconego konia, piłę i postronek, z udziałem Piotra Gołębiowskiego, Banacha i Słomkowskiego.",
        "transkrypcja": (
            "Kawkę Civ. Cras. Testis Jan Bogata [Boguta?] Civis Cras. zeznał jako wyszedłszy koń z wody y z piłą... wyrażonego Jurandkiewicza, "
            "potym świadek poszedł szukać naprzód do uczciwego Piotra Gołębiowskiego y tego konia w kilku mieyscach szukał nie znalazł. "
            "Lecz same konie przyszły do domu bez uzdy y pęt... y ten świadek przyszedłszy do domu Słomkowskiego pytał syna na Imię Jędrzeia... "
            "w tym Banach idąc na drodze odpowiedział... pytał się jako y pokazywał rzemień... a ten zeznał... postronek... y z tego dnia "
            "świadek przyszedłszy powtórnie wieczór do domu Słomkowskiego zastał Banacha ładuiącego, y tokał y tego postronka widział że leżał "
            "w kłocku pod ścianą... Banach wyszedłszy mówił na co mi wziął pęto, a świadek odpowiedział wziąłem jak swoie... a Banach "
            "odpowiedział że nie znalazł na drodze... y mówił kiedy znalazł... y urzędnie znaleziono a Banach odpowiedział... a uzdy nie widziałem..."
        ),
        "uwagi": "Paginacja 117; zeznanie świadka Jana Bogaty.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 243,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 117v",
        "data_rok": "1759",
        "data_szczegolowa": "28 XI 1759",
        "kategoria": "Dekret w sprawie Sebastyana Staszewskiego i Jacentego Cichonia z Urzędowa przeciw Grzegorzowi Kowalczykowi o krowę i piłę",
        "osoby_i_podmioty": "Sebastian Staszewski (mieszczanin urzędowski); Jacenty Cichoń (mieszczanin urzędowski); Grzegorz Kowalczyk",
        "kwoty_podatki": "10 zł; 6 zł 3 gr; 4 grzywny sądowi",
        "opis_pozycji": "Wyrok w sprawie mieszczan urzędowskich Sebastyana Staszewskiego i Jacentego Cichonia przeciw Grzegorzowi Kowalczykowi o zwrot krowy i bezprawnie zabraną piłę: sąd nakazuje oddanie piły lub 6 zł 3 gr Staszewskiemu oraz zapłatę 4 grzywien kary (za nieopłacenie robocizny Cichoniowi).",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "W sprawie przez uczciwych Sebastyana Staszewskiego y Jacentego Cichonia mieszcz. urzędowskich aktorów sprawy z iedney, a pozwanego "
            "uczciwego Grzegorza Kowalczyka kowaln. obywat. krasn. z drugiey racyone wziętey krowy aktorowey jako y bezprawnie piły wziętey, "
            "a pozwany przed sądem naszym skłonił się że lubo wziął krowę ale u uczciwego Jacentego Cichonia z gruntu mieyskiego wziął piłę "
            "bez pozwolenia jako się samo przyznał aktor przed sądem naszym... za piłę dał złotych 10... Sąd niniejszy obopólny nakazuie "
            "ażeby aktor piłę zaraz na grunt odniósł, a dopiero krowę odbierze za okazaniem dni trzech, ta reszta pieniędzy sąd nasz umarza, "
            "pozwany zaś za to... Sebastyanowi Staszewskiemu po oddaniu piły oddać powinien złotych 6 gr 3 z prowizyi, aktor zaś za omieszkanie... "
            "ma dać pozwanemu grzywien cztery, ale pieniądze które zarobił Jacenty urzędowski ma się upominać od pozwanego o zwrot krowy..."
        ),
        "uwagi": "Kontakty gospodarcze i sąsiedzkie między Urzędowem a Kraśnikiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 244,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 118r (pag. 118)",
        "data_rok": "1759",
        "data_szczegolowa": "28 XI – 1 XII 1759 (Sabbatho post Festum B.V.M. Praesentationis)",
        "kategoria": "Dylacja Jurandkiewicza z Kawką; rewizja przeciwpożarowa kominów u Złoty i Majera; początek sprawy Gadomskiego",
        "osoby_i_podmioty": "Franciszek Jurandkiewicz (ławnik); Benedykt Kawka; Złota (starozakonny piekarz); Majer Struski (starozakonny); Antoni Suliczyński (ławnik); Adam Zadet (ławnik); Gadomski",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dylacja w sprawie ławnika Franciszka Jurandkiewicza przeciw Benedyktowi Kawce do piątku. 2) Rewizja przeciwpożarowa z 28 XI 1759 r. przeprowadzona przez ławników Antoniego Suliczyńskiego i Adama Zadeta u piekarza Złoty (w sieni gorzały około ścianki) i Majera Struskiego (komin nieoblepiony i wielce niebezpieczny). 3) Sesja z 1 XII 1759 r.: początek sprawy szlachetnego Gadomskiego.",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "W sprawie przez Sławet. Franciszka Jurandkiewicza Ław. Kras. aktora sprawy z iedney, a pozwanego uczciwego Benedykta Kawki M.K. "
            "z drugiey, a to racyone wziętey piły o którą się aktor przed sądem naszym naybarziey skarżył... Sąd niniejszy obopólny daie "
            "dylacyą do piątku następuiącego ażeby pozwany świadków stawił sądowi naszemu...\n"
            "Sub eodem actu. Rewizya była tego dnia naprzód u niewiernego Złoty piekarza, w którey deputowani z urzędu Sławet. Myrowie "
            "Antoni Suliczyński y Adam Zadet zastali w sieni samey że za piecem gorzały około ścianki, y gdy urzędnicy napominali o taki "
            "exces... w izdebce zaś u niewiernego Majera Struskiego w izdebce komin nieopierzony wielce niebezpieczny, gdyż także w "
            "niewierney żydówce komina nie masz y do tego ścianka popsuta y po innych domostwach walnych...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Sabbatho post Festum B. V. Mariae Praesentationis proxima Anno Domini 1759 [1 XII 1759].\n"
            "W sprawie przez Szlachetnie Urodzonego JMości [ciąg dalszy na fol. 118v]."
        ),
        "uwagi": "Paginacja 118; unikalny protokół miejskiej rewizji przeciwpożarowej w domach żydowskich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 245,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 118v",
        "data_rok": "1759",
        "data_szczegolowa": "1–3 XII 1759 (Feria Secunda post Festum B.V.M. Praesentationis)",
        "kategoria": "Dekret Gadomskiego w imieniu chorążyny Łubieńskiej przeciw Mikołajowi Biegayowi o czerwony złoty; przysięga Dominika Frankiewicza",
        "osoby_i_podmioty": "Gadomski (gubernator dóbr); Łubieńska Wybranowska (chorążyna, wdowa); Mikołaj Biegay [Biegaj]; Dominik Frankiewicz (urodzony); Tomasz Michałek",
        "kwoty_podatki": "1 czerwony złoty = 17 zł; 12 zł prowizji za 9 lat",
        "opis_pozycji": "1) Wyrok z 1 XII 1759 r. w sprawie szlachetnego Gadomskiego, gubernatora dóbr JW Pani Chorążyny Łubieńskiej [Lubieńskiej?] Wybranowskiej wdowy, przeciw Mikołajowi Biegayowi o niezwrócony od 9 lat czerwony złoty: sąd nakazuje oddać czerwony złoty wartości 17 zł oraz 12 zł prowizji. 2) Sesja z 3 XII 1759 r.: początek zaprzysiężonego zeznania urodzonego Dominika Frankiewicza w sprawie kwitów Tomasza Michałka.",
        "transkrypcja": (
            "JMości Pana Gadomskiego Gubernatora Dóbr JWiel. JMości Pani Chorążyny Łubieńskiey [Lubieńskiey?] Wybranowskiey wdowy aktora "
            "sprawy z iedney, a pozwanego Sławet. Mikołaja Biegaya M.K. z drugiey, a to racyone pożyczonego czerwonego złotego od lat "
            "kilku... przez lat 9... Sąd nasz niniejszy zważywszy do sprawiedliwości nakazuie ażeby pozwany kapitał oddał, to iest "
            "czerwony złoty który ieden za dzisiejszego obrazy Pana Boga prowizyi dać powinien złot. 12, lubo by należało za lat 9 "
            "dziewięciu złot. 17... dlatego raczy sąd nasz surową przykazać...\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Crasn. Feria Secunda post Festum B. V. Mariae Praesentationis proxima Anno Domini 1759 [3 XII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. y Radzieckimi stanąwszy personaliter urodzony Dominik Frankiewicz sub juramento ante "
            "Immaginem Crucifixi zeznał jako kwity Tomasza Michałka [ciąg dalszy na fol. 119r]."
        ),
        "uwagi": "Przelicznik waluty z 1759 r.: 1 czerwony złoty = 17 zł polskich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 246,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 119r (pag. 119)",
        "data_rok": "1759",
        "data_szczegolowa": "3 XII 1759 (oraz wypis kwitów z 1756 r.)",
        "kategoria": "Dokończenie zeznania Dominika Frankiewicza o kwitach Tomasza Michałka z Batorza na 720 zł; skarga Antoniego Bilskiego na Jankla",
        "osoby_i_podmioty": "Dominik Frankiewicz; Tomasz Michałek (z Batorza); Szloma Herszkowicz (obywatel kraśnicki); Michał Mieszkowski [Mieszowski?]; Antoni Bilski (poddany z Zakrzówka); Jankiel (obywatel kraśnicki)",
        "kwoty_podatki": "720 zł (400 zł + 200 zł + 120 zł)",
        "opis_pozycji": "1) Dokończenie zaprzysiężonego zeznania Dominika Frankiewicza z wypisem skryptu z listopada 1756 r., mocą którego Tomasz Michałek z Batorza spłacił trzy karty dłużne (400, 200 i 120 zł = 720 zł) na rzecz Szlomy Herszkowicza z Bychawy/Kraśnika (podpisali Dominik Frankiewicz, Michał Mieszkowski i krzyżykiem Tomasz Michałek). 2) Skarga pracowitego Antoniego Bilskiego z Zakrzówka na niewiernego Jankla o uderzenie w brew i powiekę.",
        "transkrypcja": (
            "Tomasza Michałka z Batorzki [Batorza] woli temuż niżej opisanemu Tomaszowi Michałkowi wypisał kwity rzetelne w urzędzie naszym "
            "zeznał jako w niżey opisany sposób wypisał, to iest: Roku 1756 dnia listopada. Ja niżej opisany Tomasz Michałek zeznaię "
            "skryptem moim że powinienem oddać Szlomie Herszkowiczowi obywat. krasn. te karty trzy: iedne na złot. czterysta, drugie na "
            "dwieście złotych, trzecie na sto dwadzieścia złotych, która to suma czyni siedm set dwadzieścia dico 720, które to karty "
            "trzy są wypłacone Tomaszowi Michałkowi że waloru nie maią żadnego, a zaś Tomasz Michałek daie Sławet. Szlomie Herszkowiczowi "
            "kwit generalny... w Bychawie w Roku 1756 dnia 29 listopada, na co się podpisuie własnoręcznie: Dominik Frankiewicz. Przy tymże "
            "będący: Michał Mieszowski [Mieszkowski?]. Ja zaś jako nie umieiący pisać kładę znak krzyża świętego: Tomasz Michałek (+).\n"
            "Sub eodem actu. Uczynił pracowity Antoni Bilski ze wsi Zakrzówka przeciw JMci... który nie winnie był niewierny Jankiel "
            "obywatel krasn. za który interes iest skłócony y w głowę uderzył kijem także krew poszła tak z gęby jako y [ciąg dalszy na fol. 119v]."
        ),
        "uwagi": "Paginacja 119; transakcja na 720 zł między Tomaszem Michałkiem z Batorza a Szlomą Herszkowiczem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 247,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 119v",
        "data_rok": "1759",
        "data_szczegolowa": "3 XII 1759",
        "kategoria": "Obdukcja żony Jankla przeciw Antoniemu Bilskiemu; dekret skazujący Bilskiego na 3 grzywny",
        "osoby_i_podmioty": "Antoni Bilski (poddany opata koprzywnickiego ze wsi Zakrzówka); Jankiel (obywatel kraśnicki); Janklowa (żona Jankla); Opat Koprzywnicki",
        "kwoty_podatki": "3 grzywny sądowi per medium",
        "opis_pozycji": "1) Obdukcja ran żony niewiernego Jankla (Janklowej), oskarżającej o pobicie Antoniego Bilskiego, poddanego opata koprzywnickiego ze wsi Zakrzówka. 2) Wyrok w sprawie Jankla przeciw Antoniemu Bilskiemu: sąd nakazuje Bilskiemu zapłacić 3 grzywny sądowi po połowie i uspokoić Jankla pod rygorem więzienia.",
        "transkrypcja": (
            "po plecach y konewką rozbił.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi stanąwszy personaliter niewierna Janklowa żona Jankla prezentowała rany "
            "swoie spuchłe krwawe y sine: naprzód na twarzy lewey raz zapuchły y krwią zaszły na samey jagodzie od uderzenia konewką, "
            "na plecach raz siny krwią zaszły wszerz y wdłuż na cali dwa, którego pobicia daie winę pracowitemu Antoniemu Bilskiemu "
            "poddanemu JWiel. JMości Pana Opata Koprzywnickiego.\n"
            "Sub eodem actu. W sprawie przez niewiernego Jakla [Jankla] obywatela krasn. strony żony pobitey aktora sprawy z iedney, "
            "a pozwanego pracowitego Antoniego Bilskiego poddanego ze wsi Zakrzówka, który niewinnie uderzył zębą konewką tak jagodę "
            "zasiniał y zapuchła także na plecach raz siny y zapuchły jako obdukcya świadczy. Sąd nasz nakazuie ażeby pozwany za pobicie "
            "dał grzywien trzy sądowi per medium, a gdy Jankla nie uspokoi do więzienia pójdzie [ciąg dalszy na fol. 120r]."
        ),
        "uwagi": "Wzmianka o dobrach opata koprzywnickiego w Zakrzówku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 248,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 120r (pag. 120)",
        "data_rok": "1759",
        "data_szczegolowa": "3 XII oraz 10 VII 1759 (Feria 3tia ante Festum SS. Margarithae)",
        "kategoria": "Wpłata grzywien przez Antoniego Bilskiego; wizja ogródka Michała Posuniaka i wycena zabitej samicy Wojciecha Krzeszowskiego",
        "osoby_i_podmioty": "Antoni Bilski; Antoni Suliczyński (ławnik); Michał Posuniak; Jan Szubertowski [Szubartowski] (ławnik); Antoni Pilaszkiewicz (ławnik); Wojciech Krzeszowski [Kreszowski?]",
        "kwoty_podatki": "3 grzywny = 2 zł 16 gr",
        "opis_pozycji": "1) Potwierdzenie wpłaty 3 grzywien (2 zł 16 gr) przez Antoniego Bilskiego (+) w obecności ławnika Antoniego Suliczyńskiego. 2) Sesja z 10 VII 1759 r. (wtorek przed św. Małgorzatą): wizja ogródka Michała Posuniaka dokonana przez ławników Jana Szubertowskiego i Antoniego Pilaszkiewicza (szkody w maku i wycena zabitej samicy/prosięcia Wojciecha Krzeszowskiego).",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Za grzywny dał Antoni Bilski oddał sądowi grzywien złotych 2 gro. 16 na urząd przy Sławet. Antonim Suliczyńskim Ł.K., na co "
            "dla lepszej wiary podpisuie się y znakiem krzyża świętego utwierdza: Antoni Bilski (+).\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia ante Festum SS. Margarithae Virg. et Martiris Proxima 1759 Anno [10 VII 1759].\n"
            "Wizya ogródka uczciwego Michała Posuniaka M.K., do którey wizyi byli Deputowani z urzędu Woytow. Sławet. Myrowie Jan Szubertowski, "
            "Antoni Pilaszkiewicz Ław. Kras., którzy to Myrowie uznali w tym ogródku maku krzaków 8, to iest 4 wyrwanych, ziemi piąty "
            "przyjedzony... w tym ogródku płoty mizerne gdyż się nie tylko stare małe prosięta ale y stare mogą wleźć, gdyż w płotach "
            "dziury... Ciż sami Myrowie wyż wyrażeni zabitey samicy małey uczciwego Woyciecha Kreszowskiego [Krzeszowskiego?] [ciąg dalszy na fol. 120v]."
        ),
        "uwagi": "Paginacja 120; powrót wpisów z lipca 1759 r. po grudniowych.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 249,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 120v",
        "data_rok": "1759",
        "data_szczegolowa": "10–11 VII 1759 (Feria 4ta ante Festum SS. Margarithae)",
        "kategoria": "Wycena szkody Michała Posuniaka; zeznanie Tomasza Pilaszkiewicza w sporze braci o obecność Ziomkowej w domu ojca",
        "osoby_i_podmioty": "Michał Posuniak; Wojciech Krzeszowski [Kreszowski?]; Tomasz Pilaszkiewicz; Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz (ojciec); Stanisław Pilaszkiewicz (brat); Ziomkowa (białogłowa)",
        "kwoty_podatki": "1 zł 20 gr",
        "opis_pozycji": "1) Zakończenie wizji z 10 VII 1759 r.: taksa szkody na 1 zł 20 gr, którą winien zapłacić Michał Posuniak. 2) Sesja z 11 VII 1759 r.: obszerne zeznanie Tomasza Pilaszkiewicza w sprawie z powództwa brata Wawrzyńca przeciw ojcu Grzegorzowi Pilaszkiewiczowi o obecność białogłowy Ziomkowej w jego domu (opis noża zatłuszczonego słoniną, powrotu Stanisława po procesji i zamkniętych drzwi).",
        "transkrypcja": (
            "zabitey otaxowali złot. 1 gro. 20 zł, którey szkody zabicia samicy daie winę uczciwemu Michałowi Posuniakowi M.K.\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Crasn. Feria 4ta ante Festum SS. Margarithae V. et Martiris proxima 1759 Anno [11 VII 1759].\n"
            "Zeznanie uczciwego Tomasza Pilaszkiewicza, który będąc pozwany od brata swego Wawrzyńca strony zadania oycu jakoby miała bydz "
            "Ziomkowa u Sławet. Grzegorza Pilaszkiewicza w domu. Zeznał jako przyszedłszy do domu Tomasz mówił do oyca znalazłszy nóż "
            "zawieszony cały tłustością y chciał chleba ukroić y mówił do oyca: P. Oycze kto to słoninę kraiał, a ociec odpowiedział "
            "nie wiem; y potym Tomasz poszedł do komory y oberwał słoniny którey bez cały połeć ukroiono... y dopiero Tomasz mówił do "
            "Stanisława: ty mi bracie przywiedź czynić ponieważ mi mąkę y słoniny ubywa... a Stanisław odpowiedział ja ci powiem kto tu bierze; "
            "przyszedłszy po processyi powrotem do domostwa rodzica swego... dopiero Stanisław pierwsze drzwi odemknął y przyszedł do "
            "chatupnych drzwi ciągnął, a ociec mówił a ty tu po co, a Stanisław odpowiedział idę po processyi; a Stanisława ociec nie "
            "puścił do chatupy ponieważ wiedział że na środku [ciąg dalszy na fol. 121r]."
        ),
        "uwagi": "Sesja z 11 VII 1759 r.; barwna relacja z życia domowego rodziny burmistrza Pilaszkiewicza.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 250,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 121r (pag. 121)",
        "data_rok": "1759",
        "data_szczegolowa": "11 VII 1759",
        "kategoria": "Dokończenie zeznania Tomasza Pilaszkiewicza i zeznanie Stanisława Pilaszkiewicza o Ziomkowej",
        "osoby_i_podmioty": "Tomasz Pilaszkiewicz; Stanisław Pilaszkiewicz; Grzegorz Pilaszkiewicz (ojciec); Ziomkowa (białogłowa)",
        "kwoty_podatki": "miarka mąki",
        "opis_pozycji": "1) Dokończenie zeznania Tomasza Pilaszkiewicza o wyprowadzeniu białogłowy Ziomkowej tylnymi drzwiami przez ojca, ucieczce jej z miarką mąki i spotkaniu w gospodzie. 2) Zeznanie Stanisława Pilaszkiewicza potwierdzające, że po procesji sam otworzył drzwi i zastał Ziomkową siedzącą w domu ojca.",
        "transkrypcja": (
            "chatupy białogłowa na Imię Ziomkowa stała, y ją wyprowadził Stanisław za drugie drzwi y zatarasował... a Stanisław za węgłem "
            "schronił się y czekał puki ta matrona z chatupy nie wyszła... ociec wyszedłszy na dwór na wszystkie strony oberzał koło "
            "chaty czyli kogo nie masz y wrócił zaraz do chatupy, y ta sama Ziomkowa z chatupy wybiegła, a Stanisław widział że taż "
            "sama... z miarką... mąki... te wszystkie słowa Stanisław przed starszym bratem powiedział, a dopiero Tomasz mówił do Stanisława: "
            "czemużeś ty tey matronie tego nie odebrał, a Stanisław odpowiedział: to matronie nie chciałem oycu publiki y konfuzyi czynić. "
            "Przyszedłszy na gospodę Tomasz y Stanisław w tydzień y potym Ziomkowa do teyże gospody przyszła, a Stanisław mówił do Tomasza: "
            "będę się pytał teyże co miała z chatupy do naszego oyca chodzić, a Stanisław skoczywszy chciał teyże w gębę uderzyć ale ta uciekła...\n"
            "Sub eodem actu. Stanisław zeznał jako przyszedłszy do domu oyca po processyi y sam sobie otworzył drzwi y zastał Ziomkową "
            "siedzącą w domostwie y potym wyszedłszy z chatupy oparł się na ogródku."
        ),
        "uwagi": "Paginacja 121; ostatni skan Partii 10 (skany 226–250 z 339).",
        "link_swa": SWA,
    },
]

data.extend(new_scans)
assert len(data) == 250, f"Expected 250, got {len(data)}"

with open("main_data_j24_part10.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part10.json, liczba rekordów:", len(data))
