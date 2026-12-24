import json

with open("main_data_j24_part8.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 201,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 97r (pag. 97)",
        "data_rok": "1759",
        "data_szczegolowa": "23 V 1759",
        "kategoria": "Zeznanie Jana Gajczyka; zapis niestawiennictwa Kazimierza Ćwieka oraz rękojmia Matyasza Łapki i Matyasza Rachonia",
        "osoby_i_podmioty": "Jan Gajczyk (świadek); Andrzej Piotrowczyk; Bartłomiej Cekey; Bartłomiej Kilianek; Matyasz Surowiak; Kazimierz Ćwiek; Matyasz Łapka; Matyasz Rachoń; Paweł Gatkowski",
        "kwoty_podatki": "ćwierć roli",
        "opis_pozycji": "1) Zeznanie Jana Gajczyka w sprawie siania na ćwierci przez Andrzeja Piotrowczyka, z wzmianką o Bartłomieju Cekeyu, Bartłomieju Kilianku i Matyaszu Surowiaku. 2) Zapis niestawiennictwa Kazimierza Ćwieka na termin wyznaczony dekretem oraz poręczenie i podpis krzyżykami przez Matyasza Łapkę i Matyasza Rachonia przeciw Kazimierzowi Ćwiekowi (w obecności Pawła Gatkowskiego).",
        "transkrypcja": (
            "Testis Honestus Joannes Gajczyk zeznał sub conscientia jako przy tym był kiedy Bartłomiej Cekey i Bartłomiej Kilianek "
            "pytali Andrzeja Piotrowczyka dlaczego siał na tey ćwierci, a Matyasz Surowiak powiedział że to ja pozwolił siać, "
            "więcey ten świadek nie zeznał.\n"
            "Sub eodem actu. Ponieważ uczciwy Kazimierz Ćwiek według Dekretu naszego na dzień dzisiejszy nie stawił się, "
            "przeto zapisuiemy niestawiennictwo jego y na potym dalszą egzekucyą...\n"
            "Sub eodem actu. Stanąwszy przed urzędem naszym Matyasz Łapka y Matyasz Rachoń ręczą przeciw Kazimierzowi Ćwiekowi... "
            "Matyasz Łapka (+), Matyasz Rachoń (+), Paweł Gatkowski."
        ),
        "uwagi": "Paginacja 97; ciąg dalszy księgi z 23 V 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 202,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 97v",
        "data_rok": "1759",
        "data_szczegolowa": "23 V 1759",
        "kategoria": "Kondemnata na Antoniego Trypraka w sprawie Wawrzyńca Wróbla; rezygnacja ze schedy Stanisława Pilaszkiewicza",
        "osoby_i_podmioty": "Wawrzyniec Wróbel; Antoni Tryprak; Stanisław Pilaszkiewicz; Grzegorz Pilaszkiewicz (ojciec); Tomasz Pilaszkiewicz (brat)",
        "kwoty_podatki": "3 grzywny stronie; 3 grzywny sądowi; scheda po ojcu i matce",
        "opis_pozycji": "1) Kondemnata na niestawiennictwo Antoniego Trypraka w sprawie Wawrzyńca Wróbla o pobicie żony i najście domu — sąd przysądza 3 grzywny stronie i 3 grzywny sądowi. 2) Zapis dobrowolnego zrzeczenia się i ustąpienia schedy po matce i ojcu przez Stanisława Pilaszkiewicza z zachowaniem zgody braterskiej.",
        "transkrypcja": (
            "W sprawie przez uczciwego Wawrzyńca Wróbla M.K. aktora z iedney a pozwanego uczciwego Antoniego Trypraka z drugiey "
            "o pobicie żony aktora y nayście domu, ponieważ pozwany prawnie zapozwany nie stawił się, sąd nasz za niestawiennictwo "
            "kondemnatę na pozwanym zakłada: grzywien 3 stronie y grzywien 3 sądowi.\n"
            "Sub eodem actu. Stanąwszy personaliter przed urzędem naszym uczciwy Stanisław Pilaszkiewicz dobrowolnie zeznał, "
            "iż schedy po matce y po oycu swoim ustępuie y zrzeka się z zachowaniem braterskiey zgody."
        ),
        "uwagi": "Początek wielowątkowego sporu rodzinnego Pilaszkiewiczów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 203,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 98r (pag. 98)",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759 (Feria 6ta post Festum Ascensionis Domini)",
        "kategoria": "Podpis Stanisława Pilaszkiewicza; obdukcja Jana Wolaczka przeciw Andrzejowi Tokarzowi; sprawa Izydora Stachy",
        "osoby_i_podmioty": "Stanisław Pilaszkiewicz; Jan Wolaczek [Wołaczek? / Wolak?] (młodzian); Andrzej Tokarz; Izydor Stacha (mieszczanin urzędowski); Kazimierz Mazurski [?]",
        "kwoty_podatki": "ćwierć sukcesji",
        "opis_pozycji": "1) Podpis krzyżykiem Stanisława Pilaszkiewicza pod rezygnacją z fol. 97v. 2) Wpis sesji sądowej z 25 V 1759 r.: obdukcja ran młodziana Jana Wolaczka [Wołaczka? / Wolaka?] pobitego po obu rękach przez Andrzeja Tokarza. 3) Początek sprawy Izydora Stachy mieszczanina urzędowskiego przeciw Kazimierzowi Mazurskiemu [?] o ćwierć sukcesji (dylacja do poniedziałku).",
        "transkrypcja": (
            "Stanisław Pilaszkiewicz (+).\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta post Festum Ascensionis Domini 1759 anno [25 V 1759].\n"
            "Obdukcia młodziana uczciwego Jana Wolaczka [Wołaczka? / Wolaka?] M.K., który prezentował rany swoie na ręce lewey y prawey "
            "sine y spuchłe od pobicia, o co oskarża uczciwego Andrzeja Tokarza.\n"
            "Sub eodem actu. W sprawie przez uczciwego Izydora Stachy mieszczanina urzędowskiego aktora z iedney, a pozwanego "
            "Kazimierza Mazurskiego [?] z drugiey, a to racyone ćwierci sukcesyi... Sąd nasz daie dylacyą do poniedziałku za tydzień "
            "[ciąg dalszy na fol. 98v]."
        ),
        "uwagi": "Paginacja 98; nowa sesja sądowa z 25 V 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 204,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 98v",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759",
        "kategoria": "Dokończenie sprawy Izydora Stachy; interrogatoria Grzegorza Pilaszkiewicza (zeznania Piotrowej Potokowiczowej i Janowej Okoniowej)",
        "osoby_i_podmioty": "Izydor Stacha; Kazimierz Mazurski [?]; Grzegorz Pilaszkiewicz; Maciej [?] (zięć); Piotrowa Potokowiczowa (świadek); Janowa Okoniowa (świadek); Wawrzyniec Pilaszkiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie sprawy Izydora Stachy przeciw Kazimierzowi Mazurskiemu [?] — dylacja na przyjaciół. 2) Interrogatoria ze strony Sławetnego Grzegorza Pilaszkiewicza przeciw Maciejowi [?] zięciowi: zeznanie 1. świadka Piotrowej Potokowiczowej o kłótniach w domu Pilaszkiewiczów oraz początek zeznania 2. świadka Janowej Okoniowej o rozmowach przeciw Wawrzyńcowi Pilaszkiewiczowi.",
        "transkrypcja": (
            "...dylacyą na przyjaciół do poniedziałku za tydzień.\n"
            "Sub eodem actu. Interrogatorya ex Parte Famati Gregoryi Pilaszkiewicz Contra Mathiam [zięcia?].\n"
            "1ma Testis Honesta Piotrowa Potokowiczowa zeznała jako słyszała kłótnie Grzegorza Pilaszkiewicza z matką y zięciem Maciejem [?]...\n"
            "2dus Testis Janowa Okoniowa zeznała jako słyszała w domu Grzegorza Pilaszkiewicza różne mowy przeciw Wawrzyńcowi Pilaszkiewiczowi "
            "[ciąg dalszy na fol. 99r]."
        ),
        "uwagi": "DUBLET MIKROFILMOWY (identyczna karta fol. 98v jak na skanie #205).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 205,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 98v",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759",
        "kategoria": "Dublet mikrofilmowy karty fol. 98v (sprawa Stachy oraz interrogatoria Grzegorza Pilaszkiewicza)",
        "osoby_i_podmioty": "Izydor Stacha; Kazimierz Mazurski [?]; Grzegorz Pilaszkiewicz; Maciej [?]; Piotrowa Potokowiczowa; Janowa Okoniowa; Wawrzyniec Pilaszkiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "Powtórna klatka mikrofilmowa karty fol. 98v ze skanu #204: zakończenie dylacji w sprawie Izydora Stachy przeciw Kazimierzowi Mazurskiemu [?] oraz interrogatoria Grzegorza Pilaszkiewicza z zeznaniami Piotrowej Potokowiczowej i Janowej Okoniowej.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 98v — treść tożsama ze skanem #204]: "
            "...dylacyą na przyjaciół... Interrogatorya ex Parte Famati Gregoryi Pilaszkiewicz Contra Mathiam... "
            "1ma Testis Honesta Piotrowa Potokowiczowa... 2dus Testis Janowa Okoniowa..."
        ),
        "uwagi": "DUBLET MIKROFILMOWY (powtórne ujęcie karty fol. 98v ze skanu #204).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 206,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 99r (pag. 99)",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759",
        "kategoria": "Dokończenie zeznania Janowej Okoniowej; interrogatoria Wawrzyńca Pilaszkiewicza przeciw ojcu (zeznanie Kazimierza Młynarskiego)",
        "osoby_i_podmioty": "Janowa Okoniowa (świadek); Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz (ojciec); Kazimierz Młynarski (świadek); Mateusz Kramarz (ojciec panny młodej); Waszka [Waszkowska?] (żona Grzegorza?)",
        "kwoty_podatki": "posag; wesele; suknia",
        "opis_pozycji": "1) Dokończenie zeznania Janowej Okoniowej w sprawie Grzegorza Pilaszkiewicza. 2) Interrogatoria z powództwa uczciwego Wawrzyńca Pilaszkiewicza przeciw ojcu Grzegorzowi Pilaszkiewiczowi: obszerne zeznanie Sławetnego Kazimierza Młynarskiego pod przysięgą przed Krucyfiksem o dziewosłębach u Mateusza Kramarza, obietnicach posagu i sukni składanych przez Grzegorza Pilaszkiewicza i jego nieboszczkę żonę.",
        "transkrypcja": (
            "męża mego day na Mszę Świętą za duszę świętey pamięci, ale to nie słyszała żadney racyi dalszey dyspozycyi, tylko nieboszczyk "
            "uchwyciwszy syna swego starszego Tomasza: a moy synku! Więcey ta nie słyszała ani żadney racyi widziała.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Laurentyi Pilaszkiewicz Contra Famatum Gregorium Pilaszkiewicz Parentem.\n"
            "Testis Famatus Kasimierus Młynarski sub Conscientia ante Immaginem Crucifixi zeznał: Będąc świadek proszony w dziewosłęby "
            "od Grzegorza Pilaszkiewicza, ażeby ożenił syna swego do kramarczanki, słyszał na tychże dziewosłębach mówiąc tak Grzegorza "
            "Pilaszkiewicza jako y żony jego nieboszczki y mówili oboje te słowa do oyca teyże kramarczanki a niewiasty teraznieyszey, "
            "ażeby dał curkę swoią za syna. Lecz nieboszczyk ociec teyże synowey na Imię Mateusz [Kramarz] odpowiedział: P. Grzegorzu ja nimam "
            "curki do wydania bo niemam oczym ani wesela sprawić ani posagu oczym widzysz to; a nieboszczka Grzegorza Pilaszkiewicza żona "
            "mówiła: lubo moia curka pomarła nie bierzecie za nie Waszki [Waszkowskiej?] ale za curkę swoią, ale mam suknię u skrzyni swoiey "
            "to nie ci sprawię a iakąż w moiey żupce chodziła, a ieżeli nie sprawię tego [ciąg dalszy na fol. 99v]."
        ),
        "uwagi": "Paginacja 99; niezwykle barwny zapis staropolskich dziewosłębów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 207,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 99v",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759",
        "kategoria": "Dokończenie zeznania Kazimierza Młynarskiego; zeznanie Antoniego Kotona; protest Andrzeja Kosa i szwagrów przeciw sąsiadom",
        "osoby_i_podmioty": "Kazimierz Młynarski; Antoni Koton (świadek); Grzegorz Pilaszkiewicz; Wawrzyniec Pilaszkiewicz; Andrzej Kos; Wojciech Kocharz [?]; Andrzej Piotrowczyk; Bartłomiej [Żmijka? / Curka?] (karczmarz)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Kazimierza Młynarskiego. 2) Zeznanie 2. świadka Antoniego Kotona o bójce na gospodzie, podczas której Grzegorz Pilaszkiewicz z żoną rzucili się na syna Wawrzyńca, a ten broniąc się złapał za laskę. 3) Protest Andrzeja Kosa ze szwagrami Wojciechem Kocharzem [?] i Andrzejem Piotrowczykiem przeciw Bartłomiejowi [karczmarzowi?] i sąsiadom o zajmowanie bydła i wypasanie świniami.",
        "transkrypcja": (
            "sukna nie sprawię to w tey chcę. Więcey ten świadek nie zeznał.\n"
            "2dus Testis Honestus Antonius Koton będąc na gospodzie zeznał jako widział że Grzegorz Pilaszkiewicz porwał się do syna "
            "y uderzył, a matka tegoż łopatą [łogamą?], a syn Pilaszkiewicza broniąc się chciał złamać laskę, ale nie złamał, ale go nie "
            "widział żeby matkę albo oyca miał uderzyć. Więcey ten świadek nie widział ani słyszał.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Andrzej Kos ze szwagrami swymi "
            "Wojciechem Kocharzem [?] y Andrzejem Piotrowczykiem sobie niezgadających się manifestowali y protestowali przeciw uczciwego "
            "Bartłomieja [karczmarza?] y innych sąsiadów którzy to zajmowali bydło, a Andrzej Piotrowczyk swymi świniami wypasał na swoim polu..."
        ),
        "uwagi": "Kontynuacja sesji z 25 V 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 208,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 100r (pag. 100)",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759",
        "kategoria": "Dylacja w sprawie Pilaszkiewiczów; nadanie sznura pustego Antoniemu Łukaszowi; areszt gruntowy Grzegorza Kowalskiego",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz (burmistrz); Antoni Łukasz (dawny rajca); Antoni Pilaszkiewicz (zmarły); Grzegorz Kowalski nazwany Stasiów",
        "kwoty_podatki": "sznur pusty bez sukcesorów; 2 ćwierci i kwatera w polu",
        "opis_pozycji": "1) Dylacja do poniedziałku w sprawie Wawrzyńca Pilaszkiewicza przeciw ojcu, burmistrzowi Grzegorzowi Pilaszkiewiczowi, aby strony stawiły się z lepszymi dokumentami. 2) Nadanie przez Magistrat dla dawnego rajcy Antoniego Łukasza sznura pustego bez sukcesorów po zmarłym Antonim Pilaszkiewiczu od rowu do drogi lubelskiej (dożywotnio). 3) Wpis aresztu na 2 ćwierci i kwaterę w polu na prośbę Grzegorza Kowalskiego nazwanego Stasiów.",
        "transkrypcja": (
            "W sprawie przez uczciwego Wawrzyńca Pilaszkiewicza M.K. aktora sprawy z iedney, a pozwanego Sławet. Grzegorza Pilaszkiewicza "
            "Burm. Krasn. z drugiey, a aktora oyca, a to racyone ranney różnicy między sobą. Sąd nasz obopólny daie dylacyą do poniedziałku "
            "następującego, ażeby obie strony z lepszymi stawali dokumentami...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi stanąwszy personaliter Sławet. Antoni Łukasz Dawny Rajca uprosił sobie "
            "nadanie na sznur pusty bez sukcesorów po niegdyś Sławet. Antonim Pilaszkiewiczu z drugiey strony pustego sznuru, a ten sznur "
            "od rowu do drogi Lublińskiej [Luckinskiej?]. Magistrat nasz pozwolił ad vitae tempora non successivo modo.\n"
            "Sub eodem actu. Stanąwszy personaliter uczciwy Grzegorz Kowalski nazwany Stasiów uprosił sobie areszt na grunta i wsie to iest "
            "ćwierci 2 y kwaterę w polu, który areszt przyjęty, pusty [?]."
        ),
        "uwagi": "Paginacja 100; ciekawy przykład nadania pustego sznura 'ad vitae tempora'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 209,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 100v",
        "data_rok": "1759",
        "data_szczegolowa": "28 V 1759 (Feria Secunda ante Festum Pentecostes)",
        "kategoria": "Interrogatoria Pilaszkiewiczów: zeznania Elżbiety Pużalskiej i początek zeznania Matyasza Pruzińskiego",
        "osoby_i_podmioty": "Grzegorz Pilaszkiewicz (rajca); Wawrzyniec Pilaszkiewicz; matka żony Wawrzyńca; Elżbieta Pużalska [Puzalska?] (świadek); Matyasz Pruziński [Prusiński?] (świadek); żona Grzegorza Pilaszkiewicza",
        "kwoty_podatki": "słonina; dziesięć grzywien [?]",
        "opis_pozycji": "Sesja z 28 V 1759 r. (poniedziałek przed Zielonymi Świątkami): 1) Interrogatoria Grzegorza Pilaszkiewicza przeciw matce żony Wawrzyńca — zeznanie Elżbiety Pużalskiej [Puzalskiej?] o słyszanych wyzwiskach i sporze o słoninę. 2) Interrogatoria Wawrzyńca Pilaszkiewicza przeciw ojcu — początek obszernego zeznania Matyasza Pruzińskiego [Prusińskiego?] o swatach i obietnicach składanych pannie młodej przez Grzegorza Pilaszkiewicza i jego żonę.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Pentecostes proxima Anno Domini 1759 [28 V 1759].\n"
            "Interrogatorya ex Parte Famati Gregoryi Pilaszkiewicz Cons. Cras. Contra Honesti Laurentyi uxoris matrem.\n"
            "Testis Honesta Elisabet Pużalska [Puzalska?] uxorata Civis Cras. zeznała jako będąc w mieście słyszała że matka Wawrzyńca "
            "Pilaszkiewicza żony łając mówiła: Sławet. Grzegorz Pilaszkiewicz mówiąc te słowa żaden k... syn mnie... a ja jemu słoninę dawał...\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Laurentyi Pilaszkiewicz Contra Famatum Gregorium Pilaszkiewicz Parentem.\n"
            "Testis Honestus Matyasz Pruziński [Prusiński?] Civis Cras. zeznał jako po dwa razy Wawrzyniec Pilaszkiewicz przychodził "
            "w komplemencie do żony swoiey teraznieyszey, raz sam o sobie mówił a drugi raz z bratem, potym matka Wawrzyńca Pilaszkiewicza "
            "przyszła sama, mówiąc w te słowa: miła curko u mnie żadney krzywdy nie będziecie mieli y do tego świadka namówili oboje tak "
            "Grzegorz Pilaszkiewicz jako y żona ażeby poszedł z nimi mówić w małżeństwie, by powtórnie Grzegorz Pilaszkiewicz przyszedłszy "
            "w dom świadka obligował [ciąg dalszy na fol. 101r]."
        ),
        "uwagi": "Sesja z 28 V 1759 r. (Feria 2da ante Festum Pentecostes).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 210,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 101r (pag. 101)",
        "data_rok": "1759",
        "data_szczegolowa": "28 V 1759",
        "kategoria": "Dokończenie zeznania Matyasza Pruzińskiego w sprawie zaręczyn i posagu Wawrzyńca Pilaszkiewicza",
        "osoby_i_podmioty": "Matyasz Pruziński [Prusiński?] (świadek); Grzegorz Pilaszkiewicz; żona Grzegorza Pilaszkiewicza; Mateusz Kramarz (ojciec panny młodej); Wawrzyniec Pilaszkiewicz",
        "kwoty_podatki": "12 talarów bitych; ogród; 100 / 120 złotych [?]",
        "opis_pozycji": "Dokończenie zeznania Matyasza Pruzińskiego [Prusińskiego?] o pertraktacjach przedślubnych: obietnicy 12 talarów bitych, płaczu ojca panny młodej Mateusza Kramarza, deklaracjach Grzegorza Pilaszkiewicza w obecności świadka co do ogrodu i posagu oraz późniejszych sporach.",
        "transkrypcja": (
            "ażeby tę Panię namówił y do tego mówił że mamy dwanaście talarów bitych to sprawię wesele, lubo świadek przyznał że po "
            "sierocie nima całość... a Grzegorz Pilaszkiewicz mówił do świadka że wszystko będzie przy tey synowey takie iakie y ogród "
            "y co miał po żonie zaymie... a ta sama upadła do nóg oycowskich y to mówiła że mamy zakończyć wesele y żupę sprawię...\n"
            "a potym sam Grzegorz Pilaszkiewicz posłał po wódkę y częstował jako świadków ludzi y synowę. Powróciwszy ociec synowey z drogi "
            "na Imię Mateusz Kramarz poczot [?] płakał jak się dowiedział że o curkę stara się syn Grzegorza Pilaszkiewicza, potym "
            "Grzegorz Pilaszkiewicz z żoną swoią przyszli w dom świadka gdy się powiedział ociec curki u małżeństwa y samo Grzegorz "
            "Pilaszkiewicz ludzi godnych sprowadził y przy tych ludziach zrękowiny uczynił y deklarował co wprzód wyrażał, lubo nie mam "
            "curki ale na imię tego syna... średniego syna... powiedział Grzegorz Pilaszkiewicz żony swoiey niech się tym kontentuie... "
            "Więcey ten świadek nie zeznał.\n"
            "Sub eodem actu."
        ),
        "uwagi": "Paginacja 101; niezwykle szczegółowy obraz obyczajowości mieszczańskiej (zrękowiny, wódka, posag).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 211,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 101v",
        "data_rok": "1759",
        "data_szczegolowa": "28–29 V 1759 (Feria 3tia ante Festum Pentecostes)",
        "kategoria": "Dylacja w sprawie Pilaszkiewiczów o papiery; obdukcja pobicia Andrzeja Marcowicza przez Bartłomieja Łatę",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz (burmistrz); Tomasz Pilaszkiewicz; Stanisław Pilaszkiewicz; Andrzej Marcowicz (młodzian); Bartłomiej Łata (winiarz)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dylacja do środy w sprawie Wawrzyńca Pilaszkiewicza przeciw ojcu Grzegorzowi Pilaszkiewiczowi, aby obie strony sprowadziły papiery znajdujące się u Tomasza i Stanisława. 2) Sesja z 29 V 1759 r. (wtorek przed Zielonymi Świątkami): początek szczegółowej obdukcji ran sinych i krwawych młodziana Andrzeja Marcowicza (oko prawe, jagoda, nos).",
        "transkrypcja": (
            "W sprawie przez uczciwego Wawrzyńca Pilaszkiewicza M.K. aktora sprawy z iedney, a pozwanego Sławet. Grzegorza Pilaszkiewicza "
            "Burm. a aktora oyca z drugiey, a to racyone różnych pretensyi, jako obie strony sądowi naszemu produkowali, y gdzie niektóre "
            "punkta... a osobliwie pozwany aktora ociec o papiery u tegoż aktora upomina się, a aktor odwiódł się że u tamtych braci "
            "zostaią. Sąd nasz obopólny daie dylacyą do środy następuiącey, ażeby obie strony o papiery Tomasza y Stanisława pozwali y potym "
            "obie strony bez pozwu stawali na termin następuiący...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria 3tia ante Festum Pentecostens Anno Domini 1759 [29 V 1759].\n"
            "Obdukcia uczciwego Andrzeja Marcowicza mł:, który przyszedłszy do urzędu naszego prezentował rany swoie sine y krwawe: "
            "naprzód oko prawe krwawe y zasiniałe y zapuchłe, od tego oka jagoda cała zapuchła y zasiniała długości y szerokości na półtora "
            "członka dużego, na teyże stronie prawey zdrapów małych krwawych 9, nad samym nosem między brwiami raz krwawy długości [ciąg dalszy na fol. 102r]."
        ),
        "uwagi": "Sesja z 29 V 1759 r.; początek bardzo dokładnej obdukcji lekarsko-sądowej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 212,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 102r (pag. 102)",
        "data_rok": "1759",
        "data_szczegolowa": "29 V 1759",
        "kategoria": "Dokończenie obdukcji Andrzeja Marcowicza; protest Bartłomieja Łaty o porwanie się do karabinu",
        "osoby_i_podmioty": "Andrzej Marcowicz; Bartłomiej Łata (winiarz)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie obdukcji Andrzeja Marcowicza (raz pod brwią, lewe oko, wargi, piersi, żebra, bok), który o pobicie oskarża uczciwego Bartłomieja Łatę winiarza. 2) Protest Bartłomieja Łaty przeciw Andrzejowi Marcowiczowi, że ten w domu manifestanta porwał się do nabitego karabinu i chciał strzelić, po czym Łata wyrwał mu broń i prezentował w urzędzie rurę na kółko.",
        "transkrypcja": (
            "na członku wielkim koło tego rani, nad brwią prawą raz jeden sino zapuchły... oko lewe zasiniałe y twarz od tego oka zasiniała "
            "y zapuchła... wargi nabrzmiałe, piersi na lewey stronie do skóry zdarte długości na półtora członka... wszystkie członki od "
            "bicia... uderzenie na piersi od kolana... lewy bok cały krwią skrwawiony, y obie poły winne daie uczciwemu Bartłomiejowi Łacie winiarzowi.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Bartłomiej Łata solennie y jako "
            "naysolenniey manifestował się y protestował przeciw uczciwego Andrzeja Marcowicza, który zapomniawszy boiaźni P. Boga y miłości "
            "bliźniego będąc w domostwie manifestanta naprzód do karabina porwał się y chciał strzelić, któren był nabity, y manifestant "
            "wyrwawszy karabin po tym wykręcił y w urzędzie prezentował rurę na kółko, patyczki u prawey ręki do krwi nakłute... [ciąg dalszy na fol. 102v]."
        ),
        "uwagi": "Paginacja 102; wzmianka o broni palnej (karabin nabity, rura na kółko).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 213,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 102v",
        "data_rok": "1759",
        "data_szczegolowa": "29–30 V 1759 (Feria 4ta ante Festum Pentecostes)",
        "kategoria": "Dokończenie protestu Bartłomieja Łaty; interrogatoria Jana Szubertowskiego przeciw Stanisławowi Bryszkiewiczowi (zeznanie Józefa Putka)",
        "osoby_i_podmioty": "Bartłomiej Łata; Andrzej Marcowicz; Jan Szubertowski [Szubartowski] (ławnik); Stanisław Bryszkiewicz (rajca); Józef Putek (świadek); Andrzej Sadowski (pisarz kraśnicki); Antoni Pawłowski",
        "kwoty_podatki": "chałupka; droga do młyna",
        "opis_pozycji": "1) Dokończenie protestu Bartłomieja Łaty przeciw Andrzejowi Marcowiczowi (groźba zabicia w obrębie domu jak psa). 2) Sesja z 30 V 1759 r. (środa przed Zielonymi Świątkami): interrogatoria ławnika Jana Szubertowskiego przeciw rajcy Stanisławowi Bryszkiewiczowi — zeznanie 1. świadka Józefa Putka o chałupce, w której wcześniej mieszkał pisarz Andrzej Sadowski, reparacjach, zagrodzonej drodze do młyna oraz zabitych kotach (wzmiankowany Antoni Pawłowski).",
        "transkrypcja": (
            "karkiem ruszyć nie może, na głowie fustygując... wymówił uczciwy Andrzej Marcowicz w domostwie manifestanta mówiąc te słowa: "
            "że cię zabiję w twoim obrębie jako psa, y drugie domostwa przeciąg... o której materyi manifestant inkwizycyami dowodzić będzie...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria 4ta ante Festum Pentecostens [30 V 1759].\n"
            "Interrogatorya ex Parte Famati Joannis Szubertowski Scabini Crasn. Contra Famatum Stanislaum Bryszkiewicz Cons. Cras.\n"
            "Testis 1mus Honestus Josephus Putek Civis Crasn. sub Juramento ante Imaginem Crucifixi zeznał: Jako świadek stary pamięta "
            "Jana Szubertowskiego w chałupce w którey teraz mieszka Stanisław Bryszkiewicz, a przedtym mieszkał Sławet. Andrzej Sadowski "
            "Pisarz kraśnicki, ale z tey racyi ustąpił tey chałupki Jan Szubertowski gdyż nie miał się gdzie podzieć a ta chałupka do młyna "
            "pod mieyskiego należy, y tę chałupkę Jan Szubertowski z Andrzejem Sadowskim reparowali y drugie Jan Szubertowski w tey chałupce "
            "naprzód reperował; tenże świadek zeznał jako przy pobiciu nie był tylko że widział że droga była do młyna zagrodzona y potym "
            "Jan Szubertowski... świadkiem y Antonim Pawłowskim jako były koty zabite [ciąg dalszy na fol. 103r]."
        ),
        "uwagi": "Sesja z 30 V 1759 r.; wzmianka o dawnym pisarzu Andrzeju Sadowskim i drodze do młyna.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 214,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 103r (pag. 103)",
        "data_rok": "1759",
        "data_szczegolowa": "30 V 1759",
        "kategoria": "Dokończenie zeznania Józefa Putka; manifestacja Kazimierza Młynarskiego przeciw wójtowi Michałowi Ignacemu Krzywickiemu; sprawa Marcowicza i Łaty",
        "osoby_i_podmioty": "Józef Putek; Stanisław Bryszkiewicz; Jan Szubertowski [Szubartowski]; Kazimierz Młynarski (cechmistrz kunsztu szewskiego); Michał Ignacy Krzywicki (wójt kraśnicki); Andrzej Marcowicz; Bartłomiej Łata",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Józefa Putka o grodzeniu przez Stanisława Bryszkiewicza i odejściu Jana Szubertowskiego. 2) Manifestacja cechmistrza szewskiego Kazimierza Młynarskiego przeciw Zacnie Urodzonemu Panu Michałowi Ignacemu Krzywickiemu wójtowi kraśnickiemu o uderzenie w piersi i rękę oraz wybicie laską z ławicy. 3) Początek wyroku w sprawie Andrzeja Marcowicza przeciw Bartłomiejowi Łacie.",
        "transkrypcja": (
            "zabite, y ten świadek widział że drugim jako w święto grodził Stanisław Bryszkiewicz y potym Jan Szubertowski oświadczywszy "
            "się wyszedł y odszedł. Więcey ten świadek nie widział y to zeznał świadek że oświadczył się że mnie zagrodził całego...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy uczciwy Kazimierz Młynarski Cechmistrz kunsztu szewskiego M.K. "
            "solennie y jako naysolenniey manifestował się y protestował przeciw Zacnie Urodzonego P. Michała Ignacego Krzywickiego Woyta "
            "Krasnic. o to jakoby miał manifestanta uderzyć w piersi, rękę y laską wybić z ławicy własney... o co manifestant przyszedłszy "
            "z obdukcyą inkwizycyami dowodzić ma...\n"
            "Sub eodem actu. W sprawie przez uczciwego Andrzeja Marcowicza mł: aktora sprawy z iedney a pozwanego uczciwego Bartłomieja Łaty "
            "M.K. z drugiey, a to racyone pobicia aktora jako obdukcya świadczy... [ciąg dalszy na fol. 103v]."
        ),
        "uwagi": "Paginacja 103; rzadka manifestacja cechmistrza przeciw samemu wójtowi Michałowi Ignacemu Krzywickiemu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 215,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 103v",
        "data_rok": "1759",
        "data_szczegolowa": "30 V 1759",
        "kategoria": "Dekret w sprawie Andrzeja Marcowicza przeciw ojczymowi Bartłomiejowi Łacie",
        "osoby_i_podmioty": "Andrzej Marcowicz (pasierb); Bartłomiej Łata (ojczym)",
        "kwoty_podatki": "7 grzywien sądowi per medium; na 2 Msze Święte",
        "opis_pozycji": "Wyrok w sprawie Andrzeja Marcowicza przeciw Bartłomiejowi Łacie: sąd nakazuje pozwanemu za pobicie dać 7 grzywien (sądowi w połowie), a aktorowi za wywołanie zajścia i porwanie się na ojczyma z kijem i karabinem — dać na dwie Msze Święte, ustąpić z domu ojczyma przed niedzielą, przeprosić go w urzędzie i zaniechać kłótni małżeńskich.",
        "transkrypcja": (
            "sprawiedliwości nie czynić y prawie na zabójstwo zabijać y za gardło dusić jako się samo pozwany przed sądem naszym przyznał... "
            "Lecz na to pozwany żadnych dokumentów nie stawił żeby pozwanego miał strzelić tylko wiwat chciał wystrzelić, y orędowanie "
            "sobie ieden drugiemu mówiąc jak aktor: że ja ciebie zabiję jako psa, toż samo pozwany mówił aktorowi y do tego dołożył "
            "że ciebie zabiję jak psa... Sąd niniejszy obopólny zważywszy wszelkie do sprawiedliwości nakazuie: żeby pozwany za pobicie "
            "aktora ma dać grzywien 7 sądowi per medium. Aktor zaś że z niego poszła okazyą y porwał się na pozwanego ojczyma y z karabinem "
            "wojował ma dać na Mszę Świętą dwie, y tych słuchać y pokutować, y aktor powinien wypełnić w tym tygodniu z domostwa pozwanego "
            "przed niedzielą dla obawy P. Boga ustąpić, y do tego oyczyma w urzędzie przeprosić powinien... y na potym matka curkę swoią "
            "napominać powinna y wespół między małżeństwem kłótni nie czynić. Po przeczytanym Dekrecie tak aktor jako y pozwany według "
            "Dekretu uczynić powinni..."
        ),
        "uwagi": "Z wyroku jasno wynika pokrewieństwo: Bartłomiej Łata jest ojczymem Andrzeja Marcowicza.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 216,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 104r (pag. 104)",
        "data_rok": "1759",
        "data_szczegolowa": "30 V 1759",
        "kategoria": "Zakończenie sprawy Marcowicza z Łatą; zeznanie Stanisława Pilaszkiewicza o papierach u brata Tomasza; manifestacja Wawrzyńca Pilaszkiewicza przeciw ojcu",
        "osoby_i_podmioty": "Andrzej Marcowicz; Bartłomiej Łata; Stanisław Pilaszkiewicz; Grzegorz Pilaszkiewicz (burmistrz, ojciec); Tomasz Pilaszkiewicz (starszy brat); Wawrzyniec Pilaszkiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie dekretu Marcowicza z Łatą (obie strony kontentują się dekretem). 2) Zeznanie Stanisława Pilaszkiewicza, że wszystkie papiery ojca Grzegorza Pilaszkiewicza zostają u starszego brata Tomasza, a nie u Wawrzyńca. 3) Manifestacja Wawrzyńca Pilaszkiewicza przeciw ojcu, burmistrzowi Grzegorzowi Pilaszkiewiczowi, o wielokrotne odkładanie sprawy i nieoddanie dokumentów.",
        "transkrypcja": (
            "aktora ponieść powinien... ponieważ w tey materyi skargi nie wniósł. Po przeczytanym Dekrecie tak aktor jako y pozwany maiąc "
            "się na dobrowolne... obie strony kontentowały się Dekretem.\n"
            "Sub eodem actu. Zeznanie uczciwego Stanisława Pilaszkiewicza jako zeznał przed sądem naszym jako papiery wszystkie oyca naszego "
            "Sławet. Grzegorza Pilaszkiewicza zostaią u starszego brata Tomasza, y to rzetelnie przed sądem naszym wyznał, ale nie u Wawrzyńca.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Wawrzyniec Pilaszkiewicz solennie "
            "y jako naysolenniey manifestował się y protestował przeciw Sławet. Grzegorza Pilaszkiewicza oyca swego Burm. Krasn., który "
            "będąc kilka razy pozwany do sądu naszego manifestanta na odwołki tylko... by coraz inne racye dawał y do skutku sprawy "
            "nie dał dopuścić, a manifestanta syna swego wniwecz obrócił y do tych czas obraca y sąd cały bez kilka niedziel mitrężył chcąc "
            "manifestantowi skutek uczynić y kilka razy Sławet. Grzegorz Pilaszkiewicz przy urzędzie ustępował mówiąc do sądu że odstępuie "
            "od sprawy ponieważ papiery nie są mi oddane [ciąg dalszy na fol. 104v]."
        ),
        "uwagi": "Paginacja 104; kulminacja sporu Wawrzyńca Pilaszkiewicza z ojcem Grzegorzem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 217,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 104v",
        "data_rok": "1759",
        "data_szczegolowa": "30–31 V 1759 (Feria 5ta ante Festum Pentecostes)",
        "kategoria": "Dokończenie manifestacji Wawrzyńca Pilaszkiewicza; przysięga obywatelska Grzegorza Kowalskiego; zeznanie poddanego z Rzeczycy",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz; Tomasz Pilaszkiewicz (brat); Grzegorz Kowalski [Kowalczyk?]; Antoni [Pastusiak? / Karczewski?] (poddany z Rzeczycy); Jan Szubertowski [Szubartowski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie manifestacji Wawrzyńca Pilaszkiewicza (zeznanie brata Tomasza o papierach). 2) Sesja z 31 V 1759 r. (czwartek przed Zielonymi Świątkami): przysięga miejska (obywatelska) Grzegorza Kowalskiego (Kowalczyka?) jako posiadającego sukcesję po rodzicach w Kraśniku, potwierdzona znakiem krzyża. 3) Słabo czytelne zeznanie pracowitego Antoniego poddanego z Rzeczycy [?] o ranach i sprawie Jana Szubertowskiego.",
        "transkrypcja": (
            "ale manifestant brata swego przywiodłszy do sądu, który zeznał że papiery zostaią u starszego brata Tomasza, w którey materyi "
            "manifestant oświadcza się y protestuie.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria 5ta ante Festum Pentecostens Anno Domini 1759 [31 V 1759].\n"
            "Ponieważ uczciwy Grzegorz Kowalski [lub Kowalczyk?] lubo mieszkając w..., jako maiąc sukcessyą po rodzicach swoich w Kraśniku "
            "do teyże posesyi wraca się y chce być tuteyszym mieszczaninem y na mieyskie przysiągł, na co dla lepszej wiary jako nieumieiący "
            "pisać znakiem krzyża ś. kładzie: Grzegorz Kowalski (+).\n"
            "Sub eodem actu. Pracowity Antoni [Pastusiak?] z Rzeczycy [?] poddany... zeznał jako przychowana rana po... Jan Szubertowski... "
            "więcey ten świadek nie zeznał."
        ),
        "uwagi": "Sesja z 31 V 1759 r.; przyjęcie prawa miejskiego przez Grzegorza Kowalskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 218,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 105r (pag. 105)",
        "data_rok": "1759",
        "data_szczegolowa": "31 V 1759",
        "kategoria": "Sprawa szlachetnego Wojciecha Judnickiego przeciw Marcinowi Morelowi o zbiega Wojciecha Pastusiaka",
        "osoby_i_podmioty": "Wojciech Judnicki (administrator włości); Łazęcki (miecznik winogrodzki [?]); Marcin Morel (deputat kraśnicki); Wojciech Pastusiak [?] (zbiegły parobek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Wyrok w sprawie szlachetnie urodzonego Wojciecha Judnickiego, administratora włości JW Pana Łazęckiego miecznika winogrodzkiego [?], przeciw deputatowi kraśnickiemu Marcinowi Morelowi o zbiegłego parobka Wojciecha Pastusiaka [?]. Sąd nakazuje Morelowi odprzysiąc się według roty, że parobka nie przetrzymywał i nie wie, gdzie przebywa.",
        "transkrypcja": (
            "W sprawie przez Szlachetnie Urodzonego JPana Woyciecha Judnickiego Administratora Włości JW Pana Łazęckiego Miecznika Winogrodzkiego [?] "
            "aktora sprawy z iedney a pozwanego Sławet. Marcina Morela Deputata Krasn. z drugiey, a to racyone poddanego zbiega z włości "
            "JW Pana Miecznika Winogrodzkiego [?], któren to poddany na Imię Woyciech Pastusiak [?] zostawał u pozwanego... przez wyż "
            "wyrażonego Plenipotenta JPana Woyciecha Judnickiego... Sąd niniejszy... nakazuie ażeby pozwany odprzysiągł się w te słowa:\n"
            "Ja N.N. przysięgam P. B. Wszechmogącemu w Trójcy Ś. Jedynemu y wszystkim Świętym, jako ja tego parobka nie przetrzymywałem, "
            "ani wiem gdzie jest, y gdzie poszedł, o tym nie wiem gdzie zostaiący u mnie do tego czasu, w moim nie postał domostwie, "
            "y tegoż parobka przez żadnych ludzi nie przestrzegałem, choć miał uchodzić y do tego siekierę mnie wziął pojechawszy do lasa, "
            "y choćby ma gdzie się o tym dowiedział powinienem o tym [ciąg dalszy na fol. 105v]."
        ),
        "uwagi": "Paginacja 105; rzadka sprawa szlachecka o zbiegłego chłopa przed sądem miejskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 219,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 105v",
        "data_rok": "1759",
        "data_szczegolowa": "31 V – 8 VI 1759 (Feria 6ta ante Festum SS. Trinitatis)",
        "kategoria": "Zakończenie przysięgi Morela; dekret w sprawie Antoniego Okonia i Posuniaków o znieważenie ks. Kaptarskiego",
        "osoby_i_podmioty": "Wojciech Judnicki; Marcin Morel; Antoni Okoń (młodszy); Marcin Posuniak; Antoni Posuniak; Michał Posuniak (młodszy); ks. Kaptarski (duchowny)",
        "kwoty_podatki": "koszty prawne; 2 dni więzienia; grzywna sądowi",
        "opis_pozycji": "1) Zakończenie roty przysięgi w sprawie Wojciecha Judnickiego przeciw Marcinowi Morelowi (umorzenie sprawy po przysiędze). 2) Sesja z 8 VI 1759 r. (piątek przed Świętą Trójcą): dekret na Antoniego Okonia oraz Marcina, Antoniego i Michała Posuniaków za niegodziwe słowa wobec ks. Kaptarskiego — przeproszenie (deprekacja) wraz z całym magistratem, zwrot kosztów przez Michała Posuniaka oraz 2 dni więzienia i grzywna sądowi.",
        "transkrypcja": (
            "znać dać do wiadomości JPana Judnickiego y na to sprawiedliwie przysięgam, y niniejszą pretensyą do pozwanego... umarza się "
            "ponieważ summę poprawił.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria 6ta ante Festum SS. Trinitatis proxima 1759 anno [8 VI 1759].\n"
            "Lubo pozwani Sławet. Antoni Okoń M.K. y uczciwy Marcin, Antoni, Michał Posuniakowie M.K. wymówili się z niegodziwemi słowy "
            "przeciwko Honorowemu [X.] Kaptarskiemu, będąc w sprawie wyrażeni oskarżeni do sądu naszego, uprosili sobie prawie całego "
            "Magistratu ażeby za dyshonor ten przeprosić y zadość uczynić w słowach... deprekacyą uczynić. Jakoż sami sobą uczynili "
            "deprekacyą JMci X. Kaptarskiemu y do tego cały Magistrat za tychże uczynił deprekacyą; zaś za prawne koszta różne JMci X. "
            "powinni pozwani co postai oddać to iest Michał Posuniak, a gdyby nie oddali powinni pójść na więzienie na dni dwa y póty "
            "siedzieć będą póki JMci X. aktora nie uspokoią. Sądowi zaś za nieposłuszeństwo prawa dać powinni po grzywnie."
        ),
        "uwagi": "Sesja z 8 VI 1759 r.; zbiorowa deprekacja mieszczan i magistratu wobec duchownego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 220,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 106r (pag. 106)",
        "data_rok": "1759",
        "data_szczegolowa": "8–11 VI 1759 (Feria Secunda ante Festum Corporis Xti)",
        "kategoria": "Sprawa Łukasza Krzeszowskiego przeciw Marcinowi Morelowi o niwkę; obdukcja Szymona Bieteckiego",
        "osoby_i_podmioty": "Łukasz Krzeszowski [Kreszowski]; Marcin Morel (deputat kraśnicki); Szymon Bietecki [Pietecki?] (cieśla); Jan Szubertowski [Szubartowski] (ławnik)",
        "kwoty_podatki": "niwka",
        "opis_pozycji": "1) Sprawa z 8 VI 1759 r. Sławetnego Łukasza Krzeszowskiego [Kreszowskiego] przeciw Marcinowi Morelowi o zasiew niwki i areszt — dylacja do poniedziałku. 2) Sesja z 11 VI 1759 r. (poniedziałek przed Bożym Ciałem): obdukcja ran cieśli Szymona Bieteckiego [Pieteckiego?] dokonana przez delegowanych ławników Marcina Morela i Jana Szubertowskiego.",
        "transkrypcja": (
            "Sub eodem actu. W sprawie przez Sławet. Łukasza Kreszowskiego [Krzeszowskiego] M.K. aktora sprawy z iedney, a pozwanego "
            "Sławet. Marcina Morela Deput. Krasn. z drugiey, a to racyone kalumnii... niwki którą czynił aktor y zasiał na zimę... "
            "Sąd nasz daie dylacyą na poniedziałek, ponieważ aktor sądowi naszemu dokumenta aresztu nie produkował... ażeby widziawszy "
            "sobie po przyiacielsku między temiż przypadek... a gdyby te strony nie zgody bez pozwu na termin następuiący stawić powinni.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria Secunda ante Festum Corporis Xti Anno Domini 1759 [11 VI 1759].\n"
            "Obdukcia uczciwego Szymona Bieteckiego [Pieteckiego?] cieśli M.K., do którego z urzędu deputowani Sławet. Marcin Morel, "
            "Jan Szubertowski Ławnicy, którzy urząd uważywszy rany pobite: naprzód bok prawy zapuchły cały, na jagodzie... zdrapów krwawych, "
            "dwie jagody zasiniałe... y bark cały [ciąg dalszy na fol. 106v]."
        ),
        "uwagi": "Paginacja 106; sesja z 11 VI 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 221,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 106v",
        "data_rok": "1759",
        "data_szczegolowa": "11 VI 1759",
        "kategoria": "Dokończenie obdukcji Szymona Bieteckiego; interrogatoria Jakuba Jasińskiego przeciw Kazimierzowi Tokarskiemu; zapis starozakonnego Szlomy",
        "osoby_i_podmioty": "Szymon Bietecki [Pietecki?]; Jakub Jasiński; Kazimierz Tokarski; Marianna Laskówna [?] (świadek); Wojciech Tokarz (świadek); Wojciech Jasiński; żona Kazimierza Tokarskiego; Szloma [Zelman?] (starozakonny)",
        "kwoty_podatki": "kwatera pola",
        "opis_pozycji": "1) Dokończenie obdukcji Szymona Bieteckiego [Pieteckiego?]. 2) Interrogatoria Jakuba Jasińskiego przeciw Kazimierzowi Tokarskiemu o kwaterę pola: zeznania Marianny Laskówny [?] (pamiętającej chlew i dom Jasińskiego sprzed blisko 60 lat) oraz Wojciecha Tokarza (o rozmowach z żoną Tokarskiego i Wojciechem Jasińskim o kwaterze i domu Stasiowym/Kowalczykowym). 3) Początek zeznania starozakonnego Szlomy [Zelmana?] w sprawie długu i plenipotencji.",
        "transkrypcja": (
            "y boki fustyguie, tudzież plecy oskarża... pobicie było suchemi razami.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Jacobi Jasiński Contra Honestum Casimirum Tokarski Civ. Cras. ratione sąsiadztwa.\n"
            "Testis 1mus Honesta Marianna Laskówna [?] uxorata Civis Cras. zeznała jako bywaiąc w domu nieboszczyka Jasińskiego wdowy "
            "widziała że na tey kwaterze był chlew obrócony drzwiami do chałupy Jasińskich lat temu blisko 60. Więcey ten świadek nie zeznał.\n"
            "Testis 2dus Honestus Adalbertus Tokarz Oppid. Cras. zeznał jako będąc świadek u nieboszczki Jasińskiej żony Kazimierza "
            "Tokarskiego, która była z domu Stasiów, a teraz zowią Kowalczykowie, słyszał świadek ustnie nieboszczki żony Kazimierza "
            "Tokarskiego mówiącey do Woyciecha Jasińskiego: Bracie, po moiey śmierci ponieważ potomstwa nie masz garń się do kwatery "
            "pola Jasińskiego... Więcey ten świadek nie zeznał.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter starozakonny Szloma [Zelman?] wyznaiąc zeznał "
            "jako do długu swoich własnych zostawił plenipotencyą starozakonney [ciąg dalszy na fol. 107r]."
        ),
        "uwagi": "Cenne zeznanie sięgające pamięcią 60 lat wstecz (ok. 1700 r.) oraz powiązania rodzinne Stasiów–Kowalczyków–Tokarskich–Jasińskich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 222,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 107r (pag. 107)",
        "data_rok": "1759",
        "data_szczegolowa": "11 VI 1759",
        "kategoria": "Dokończenie zapisu starozakonnego; interrogatoria Marcina Morela przeciw Łukaszowi Krzeszowskiemu o niwkę Sotecką",
        "osoby_i_podmioty": "Szloma [Zelman?] (starozakonny); Marcin Morel (deputat kraśnicki); Łukasz Krzeszowski [Kreszowski] (rajca kraśnicki); Jan Szubertowski [Szubartowski] (ławnik, świadek); Kazimierz Młynarski (świadek)",
        "kwoty_podatki": "niwka Sotecka",
        "opis_pozycji": "1) Dokończenie zapisu starozakonnego Szlomy [Zelmana?] z plenipotencją dla wdowy na odbiór długu według rejestru. 2) Interrogatoria deputata Marcina Morela przeciw rajcy Łukaszowi Krzeszowskiemu [Kreszowskiemu] o areszt niwki Soteckiej: zeznania ławnika Jana Szubertowskiego (o zaaresztowaniu niwki na prośbę opiekunów i zasianiu dwóch stajów) oraz Kazimierza Młynarskiego (jako opiekuna).",
        "transkrypcja": (
            "nerdbey wdowie siestrzenicy swoiey ażeby według oddanego rejestru na co dla lepszej wiary ręką swoią podpisuię się [podpis hebrajski].\n"
            "Sub eodem actu. Interrogatorya ex Parte Famati Martini Morel Deput. Cras. Contra Famatum Lucam Kreszowski [Krzeszowski] Cons. Cras. "
            "ex parte aresti niwki Soteckiey.\n"
            "Testis Famatus Joannes Szubertowski Scab. Cras. zeznał jako aresztował według żądania nieboszczki Soteckiey niwki, ażeby "
            "Sławet. Marcin Morel nie siał do rozsądku y tey niwki nie orał, tylko iedne staje przed aresztem zasiane było, a drugie staje "
            "za pozwoleniem y Dekretem urzędu pozwolili zasiać ponieważ rola była zorana przed aresztem. Więcey ten świadek nie zeznał.\n"
            "Testis 2dus Honestus Casimirus Młynarski Civis Crasn. zeznał jako niwki nazwaney Soteckiey będąc opiekunem nie pozwolił siać "
            "Sławet. Marcinowi Morelowi y rzetelnie zeznał jako pierwszego staja y drugiego y o tym nie wie... Więcey nie pamięta."
        ),
        "uwagi": "Paginacja 107; podpis hebrajski starozakonnego wierzyciela oraz spór o niwkę Sotecką.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 223,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 107v",
        "data_rok": "1759",
        "data_szczegolowa": "11 VI 1759",
        "kategoria": "Dekret w sprawie Łukasza Krzeszowskiego przeciw Marcinowi Morelowi o niwkę Sotecką (apelacja); początek interrogatoriów Jakuba Jasińskiego",
        "osoby_i_podmioty": "Łukasz Krzeszowski [Kreszowski] (burmistrz); Marcin Morel (deputat); Jakub Jasiński; Kazimierz Tokarski; Bartłomiej Tokarski",
        "kwoty_podatki": "niwka Sotecka; 2 staja; podział zbioru (1 snop do 2)",
        "opis_pozycji": "1) Wyrok w sprawie burmistrza Łukasza Krzeszowskiego [Kreszowskiego] przeciw deputatowi Marcinowi Morelowi o niwkę Sotecką nabytą przez powoda, na której pozwany zasiał dwa staja: sąd nakazuje proporcjonalny podział zbioru (dwa snopy pozwanemu, jeden powodowi) i zwrot niwki po żniwach; pozwany apeluje do sądów najwyższych. 2) Początek interrogatoriów Jakuba Jasińskiego przeciw Kazimierzowi i Bartłomiejowi Tokarskim o kwaterę pola.",
        "transkrypcja": (
            "W sprawie przez Sławet. Łukasza Kreszowskiego [Krzeszowskiego] Burm. Krasn. aktora sprawy z iedney, a pozwanego Sławet. Marcina "
            "Morela Deput. Krasnickiego M.K. z drugiey, a to racyone niwki Soteckiey nazwaney którą kupił aktor, na którey niwce pozwany "
            "zasiał prima vice na zimę stay dwoie, iedne staje przed aresztem opiekunów, a drugie po areszcie y Dekrecie sądzonym za pozwoleniem "
            "opiekuna zasiał, w którey materyi aktor teraz będąc naturalnym sukcesorem upomina się ażeby zbierał zboże które pozwany zasiał... "
            "Sąd nasz niniejszy obopólny nakazuie ażeby z tego zbioru zboża które zasiał pozwany w tym stay dwoie ma zbierać aktor snop ieden "
            "a pozwany dwa, y obopólnie tak aktor do zbioru przykładać się powinien... a po tym pozwany interesować się do niwki nie powinien "
            "maiący zwierzchność... Aktor kontentował się Dekretem, pozwany appellował do naywyższych sądów.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Jacobi Jasiński Contra Honestos Bartłomiejum [i Kazimierza] Tokarskich strony "
            "kwatery pola nazwaney Jasińskowey [ciąg dalszy na fol. 108r]."
        ),
        "uwagi": "Ciekawy wyrok o podziale plonu z zasianej niwki (1:2) oraz apelacja do wyższych sądów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 224,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 108r (pag. 108)",
        "data_rok": "1759",
        "data_szczegolowa": "11 VI 1759",
        "kategoria": "Zeznanie Matyasza Tarasińskiego; dekret w sprawie Grzegorza Kowalczyka przeciw Kazimierzowi Tokarskiemu o posesję Stasiowską",
        "osoby_i_podmioty": "Matyasz Tarasiński [Tarczyński?] (świadek); Jakub Jasiński; Kazimierz Tokarski; Grzegorz Kowalczyk",
        "kwoty_podatki": "24 zł / 25 zł; posesja Stasiowska",
        "opis_pozycji": "1) Zeznanie Matyasza Tarasińskiego [Tarczyńskiego?] w sprawie kwatery pola Jasińskiego i Tokarskiego. 2) Dekret w sprawie Grzegorza Kowalczyka (i jego brata) przeciw Kazimierzowi Tokarskiemu o posesję Stasiowską — sąd nakazuje powodowi spłacić pozwanemu 25 zł za nakłady, po czym Kowalczyk obejmie sukcesję i będzie opłacał podatki.",
        "transkrypcja": (
            "Jasińskowey. Testis Honestus Matias Tarasiński [Tarczyński?] oppid. Cras. zeznał jako y uczciwy Tokarz y na to sumienie gotów "
            "poprawić ponieważ na tey kwaterze tylko cztere sztuki zostaią... Więcey ten świadek nie zeznał.\n"
            "Sub eodem actu. W sprawie przez uczciwego Grzegorza Kowalczyka y brata jego teraznieyszego urzędowskiego mieszczanina aktora "
            "sprawy z iedney, a pozwanego uczciwego Kazimierza Tokarskiego mieszcz. krasn. z drugiey, a to racyone posesyi nazwaney Stasiowey "
            "[Kowalczykowey], o którą się teraz aktor od pozwanego upomina... Sąd niniejszy obopólny zważywszy do sprawiedliwości tak "
            "decyduie, ażeby aktor pozwanemu zadość czyniąc dać powinien zł 25, wtenczas kiedy będzie odbierał sukcessyą y wszelkie "
            "pretensye pozwanego sąd nasz umarza, a do tey sukcessyi naturalnym sąd nasz czyni aktora sukcesorem. Zaś zaś co się tyczy "
            "posiadania pozwanego... podatki tudzież y grzywny i inne onera odprawić powinien [ciąg dalszy na fol. 108v]."
        ),
        "uwagi": "Paginacja 108; ustalenie sukcesji Stasiowskiej dla Grzegorza Kowalczyka za spłatą 25 zł.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 225,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 108v",
        "data_rok": "1759",
        "data_szczegolowa": "11 VI 1759",
        "kategoria": "Dokończenie dekretu Kowalczyka z Tokarskim; darowizna sukcesji Franciszka Kowalczyka dla brata Grzegorza; zobowiązanie spłaty 25 zł",
        "osoby_i_podmioty": "Grzegorz Kowalczyk; Kazimierz Tokarski; Jakub Jasiński; Franciszek Kowalczyk (mieszczanin urzędowski, brat); Józef Miłkowski (świadek); Wojciech Jagielski (świadek)",
        "kwoty_podatki": "25 zł (na św. Michała)",
        "opis_pozycji": "1) Dokończenie dekretu między Grzegorzem Kowalczykiem a Kazimierzem Tokarskim (z wzmianką o Jakubie Jasińskim i kwaterze Jasińskowskiej). 2) Dobrowolna darowizna i rezygnacja Franciszka Kowalczyka, mieszczanina urzędowskiego, ze swojej części sukcesji po ojcu na rzecz brata Grzegorza Kowalczyka (w obecności świadków Józefa Miłkowskiego i Wojciecha Jagielskiego). 3) Zobowiązanie Grzegorza Kowalczyka do wypłaty 25 zł Kazimierzowi Tokarskiemu na św. Michała.",
        "transkrypcja": (
            "sukcessor teraznieyszy od ugodzenia... z Kazimierzem Tokarskim po odebraniu zł 25 nie ma się więcey do sukcessyi interesować... "
            "kwatery Jasińskowey... a gdy Jakub Jasiński do poniedziałku następuiącego to iest na termin naznaczony zechce sobie dochodzić...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Franciszek Kowalczyk mieszczanin "
            "urzędowski zeznał jako bratu swemu rodzonemu swoią sukcessyą po oycu swoim należącą wiecznemi czasy darował y zrezygnował "
            "wyż wyrażonemu Grzegorzowi Kowalczykowi, na co dla lepszej wiary y wagi jako nieumieiący pisać znakiem krzyża świętego utwierdza: "
            "Franciszek Kowalczyk (+).\n"
            "Przy tey donacyi byli uczciwi: Józef Miłkowski mieszcz. urzęd. (+), Woyciech Jagielski mieszcz. urzęd. (+).\n"
            "Zaś według Dekretu naznaczonego zł 25 powinien oddać Grzegorz Kowalczyk uczciwemu Kazimierzowi Tokarskiemu na święty ś. Michała, "
            "na co dla lepszej wiary y wagi jako nieumieiący pisać znakiem krzyża świętego utwierdza: Grzegorz Kowalczyk (+)."
        ),
        "uwagi": "Ostatni skan Partii 9 (skany 201–225); podpisy krzyżykami trzech mieszczan urzędowskich i Grzegorza Kowalczyka.",
        "link_swa": SWA,
    },
]

data.extend(new_scans)
assert len(data) == 225, f"Expected 225, got {len(data)}"

with open("main_data_j24_part9.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part9.json, liczba rekordów:", len(data))
