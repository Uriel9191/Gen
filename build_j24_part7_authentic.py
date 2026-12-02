import json

with open("main_data_j24_part6.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 151,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 72v",
        "data_rok": "1759",
        "data_szczegolowa": "14 IX 1759",
        "kategoria": "Dokończenie manifestacji Grzegorza Pilaszkiewicza; interrogatoria braci Pełków przeciw Mikołajowi Nowakowi i Wojciechowi Ćwiekowi",
        "osoby_i_podmioty": "Grzegorz Pilaszkiewicz; Tomasz Pilaszkiewicz (syn); Wawrzyniec Pilaszkiewicz (syn); Łukasz Pełka (brat rodzony); Wojciech Pełka (brat rodzony); Mikołaj Nowak; Wojciech Ćwiek; Aleksander Pająkowski [Puławski? / Bajalski?] (świadek)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie manifestacji Grzegorza Pilaszkiewicza przeciw synom Tomaszowi i Wawrzyńcowi Pilaszkiewiczom (naruszanie spokoju domowego i najście na chałupę). 2) Interrogatoria braci rodzonych Łukasza i Wojciecha Pełków przeciw Mikołajowi Nowakowi i Wojciechowi Ćwiekowi: zeznaje Aleksander Pająkowski [Puławski? / Bajalski?] o uderzeniu Łukasza Pełki przez Ćwieka w gospodzie.",
        "transkrypcja": (
            "[Dokończenie z fol. 72r:] ...burmistrz kras. solennie y jak naysolemniey manifestował się przeciw uczciwych Tomasza y Wawrzyńca "
            "Pilaszkiewiczów synów swoich oto jako przyszedłszy do urzędu naszego aresztowali... że gdy nie będą pozwani... a osobliwie Wawrzyńca "
            "który z żoną matką manifestanta na każdym miejscu niegodziwemi słowy szkaluje... także y synowie na domostwo następują... o który krzywdę "
            "swoją manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Lucae Pełka et Adalberti Pełka Fratres Germanos Contra Honestos Nicolaum Nowak et Adalbertum Ćwiek.\n"
            "Testis Honestus Alexander Pająkowski [lub Puławski / Bajalski?] Civis Crasnicensis sub consciencia ante Imaginem Crucifixi zeznał: "
            "będąc w izbie w gospodzie u żydówki... widział że Wojciech Ćwiek kilka razy uderzył w gębę Łukasza Pełkę... a Łukasz Pełka porwawszy "
            "Nowaka za barki uderzył o ziemię... y do tego... [ciąg dalszy na fol. 73r]."
        ),
        "uwagi": "Ciąg dalszy zeznania Aleksandra Pająkowskiego na skanie #152.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 152,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 73r (pag. 73, u dołu 72)",
        "data_rok": "1759",
        "data_szczegolowa": "14 IX 1759",
        "kategoria": "Dokończenie zeznań Pełków; dylacja w sprawie Nowaka i Ćwieka; sprawa Majera Lewkowicza przeciw Matyaszowi Syce",
        "osoby_i_podmioty": "Aleksander Pająkowski [Puławski?]; Mikołaj Nowak; Wojciech Ćwiek; Łukasz Pełka; Wojciech Pełka; Majer Ilia [Elia?] Lewkowicz (Żyd); Matyasz Syka [Łyka?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania Aleksandra Pająkowskiego o bójce Nowaka i Ćwieka z braćmi Pełkami. 2) Sprawa Mikołaja Nowaka i Wojciecha Ćwieka przeciw Łukaszowi i Wojciechowi Pełkom o pobicie — dylacja na poniedziałek. 3) Sprawa starozakonnego Majera Lewkowicza przeciw Matyaszowi Syce [Łyce?] o wybicie okna i naczyń glinianych.",
        "transkrypcja": (
            "[Dokończenie z fol. 72v:] ...gwałtu wołał... ale świadek nie widział żeby Nowak bił... Łukasza Pełkę w łeb, po tym potreci raz Nowak "
            "przyskoczywszy do Nowaka... a Wojciech Pełka bronił... więcej świadek nie widział ani słyszał.\n"
            "Sub eodem actu. W sprawie przez uczciwych Mikołaja Nowaka y Woyciecha Ćwieka P. K. aktorów sprawy z jednej a pozwanych uczciwych "
            "Łukasza Pełki y Woyciecha Pełki braci rodzonych z drugiey o racyone pobicia między sobą y pokaleczenia. Sąd nasz obopólny zważywszy "
            "wszelkie circumstancye daie Dylacyą na poniedziałek następujący po niedzieli tey ażeby obie strony dokumentami... stawali... a osobliwie "
            "Woyciech Pełka żeby stawił świadectwo na te słowa jako Woyciech Ćwiek miał dyfamować Woyciecha Pełkę.\n"
            "Sub eodem actu. W sprawie przez Starozakonnego Majera Ilia [Elia?] Lewkowicza obyw. krasnic. aktora sprawy z jednej a pozwanego "
            "Matyasza Syki [lub Łyki?] miesz. krasnic. z drugiey o zaciągnione szkody aktora jako okno wybite y gliniane naczynia... [ciąg dalszy na fol. 73v]."
        ),
        "uwagi": "Paginacja 73 (u dołu cyfra 72); sprawa żydowskiego mieszkańca Majera Lewkowicza o wybicie okna i naczyń.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 153,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 73v",
        "data_rok": "1759",
        "data_szczegolowa": "14 IX 1759",
        "kategoria": "Dokończenie sprawy Majera Lewkowicza; interrogatoria Mikołaja Nowaka i Wojciecha Ćwieka przeciw Łukaszowi Pełce",
        "osoby_i_podmioty": "Majer Lewkowicz; Matyasz Syka [Łyka?]; Mikołaj Nowak; Wojciech Ćwiek; Łukasz Pełka; Wojciech Pełka; Mikołaj Kawka (świadek); Antoni Tokarczyk (świadek)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie sprawy Majera Lewkowicza przeciw Matyaszowi Syce [Łyce?] (dylacja do środy na ugodę przez przyjaciół). 2) Interrogatoria Mikołaja Nowaka i Wojciecha Ćwieka przeciw Łukaszowi Pełce: zeznają Mikołaj Kawka (o kradzieży w gospodzie i kłótni z Pełką) oraz Antoni Tokarczyk (o bójce Nowaka z Łukaszem Pełką i Wojciecha Pełki z Ćwiekiem).",
        "transkrypcja": (
            "[Dokończenie z fol. 73r:] ...dlatego sąd nasz daie Dylacyą do środy następującey ażeby obie strony wzięli sobie przyjaciół między sobą "
            "y uczynili zgodę, a gdyby przez przyjaciół nie zgodziły się na termin następujący stawać.\n"
            "Sub eodem actu. Interrogatorya ex parte Nicolai Nowak et Adalberti Ćwiek Contra Lucam Pełka.\n"
            "Testis Honestus Nicolaus Kawka Civis Crasn. zeznał jako będąc w gospodzie Mikołay Nowak skarżył się przed świadkiem że mnie okradziono "
            "a Łukasz Pełka odpowiedział że najbliższy uciwy Pełka... więcej ten świadek nie zeznał...\n"
            "Testis 2dus Honestus Antoni Tokarczyk zeznał jako świadek będąc w gospodzie widział że ten Nowak uderzył w gębę Łukasza Pełkę "
            "po tym popchnął... a Łukasz Pełka uderzył Nowaka o ziemię y przydusił Nowaka... a Woyciech Pełka rozwadzał brata swego z Mikołajem Nowakiem... "
            "w tym razie Woyciech Pełka Woyciecha Ćwieka uderzył w gębę razy dwa..."
        ),
        "uwagi": "Kontynuacja sprawy bójki między Nowakiem i Ćwiekiem a braćmi Pełkami.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 154,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 74r (pag. 74)",
        "data_rok": "1759",
        "data_szczegolowa": "30 IV 1759 (Feria 2da ante Philippi et Jakobi)",
        "kategoria": "Manifestacja Jędrzeja Anclarka przeciw Matyaszowi Kuśnierczykowi; sprawa o grunty po Jardzikowej",
        "osoby_i_podmioty": "Jędrzej Anclarek [Anczarek? / Janówek?]; Matyasz Kuśnierczyk [Kuśmierczyk?]; Zofia Jardakowa [Jardzikowa?] (wdowa); Drelichowska [Dutkowska?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Manifestacja z 30 IV 1759 r. (Feria 2da ante Festum SS. Philippi et Jakobi) Jędrzeja Anclarka [Anczarka?] przeciw Matyaszowi Kuśnierczykowi [Kuśmierczykowi?] o zabranianie siewu i bezprawne roszczenia do gruntów po Jardzikowej. 2) Początek sprawy Jędrzeja Janówka [Anclarka?] przeciw wdowie Zofii Jardakowej [Jardzikowej?] i Matyaszowi Kuśnierczykowi o grunty po Drelichowskiej [Dutkowskiej?].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum SS. Philippi et Jakobi Apostolorum 1759 anno [30 IV 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwy Jędrzey Anclarek [lub Anczarek?] P. K. solennie y jak naysolemniey "
            "manifestował się y protestował przeciw uciwego Matyasza Kuśnierczyka [lub Kuśmierczyka?] oto jako mając pretensyą do tejże strony sady "
            "Jardzikowey powtornego małżeństwa że teraz manifestantowi nie daie siać, a manifestant mając pretensyą sprawiedliwą przed sądem pokaże "
            "swoie krzywdy gdyż jest sukcesorem matki ukrzywdzoney... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. W sprawie przez uciwego Jędrzeja Janówka [Anclarka?] P. K. aktora sprawy z jednej a pozwaney uciwey Zofij Jardakowey "
            "[Jardzikowey?] wdowy y Matyasza Kuśnierczyka z drugiey a to racyone sukcesyi Drelichowskiey [lub Dutkowskiej?] [ciąg dalszy na fol. 74v]."
        ),
        "uwagi": "Paginacja 74; spór o sukcesję gruntów po Jardzikowej z kwietnia 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 155,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 74v",
        "data_rok": "1759",
        "data_szczegolowa": "30 IV 1759",
        "kategoria": "Dokończenie sprawy Janówka; kondemnata na Antoniego Panka w sprawie Mikołaja Nowaka",
        "osoby_i_podmioty": "Jędrzej Janówek [Anclarek?]; Zofia Jardakowa [Jardzikowa?]; Matyasz Kuśnierczyk; Mikołaj Nowak; Antoni Panek [Pączek?]; Adam Zadet [Zadka?] (ławnik); Józef Jardzik [Jardak?]",
        "kwoty_podatki": "7 grzywien stronie i 7 grzywien sądowi (kondemnata)",
        "opis_pozycji": "1) Dokończenie sprawy Jędrzeja Janówka [Anclarka?] przeciw Zofii Jardakowej i Matyaszowi Kuśnierczykowi (dylacja do środy dla zgody przez przyjaciół). 2) Kondemnata z 30 IV 1759 r. za niestawiennictwo Antoniego Panka na pozew Mikołaja Nowaka (kara 7 grzywien stronie i 7 grzywien sądowi w obecności ławnika Adama Zadeta i Józefa Jardzika).",
        "transkrypcja": (
            "[Dokończenie z fol. 74r:] ...do której sukcesyi aktor ma wielkie pretensye... odbywał ciężary y podatki dawał. Sąd nasz uważywszy wszelkie "
            "pretensye daie Dylacyą do środy następującey pod którą Dylacyą sąd nasz nakazuje ażeby wziąwszy sobie po przyjacielu wszystkie pretensye "
            "uspokoili sprawiedliwie... a dopiero sądu naszego surowa nastąpi exekucya.\n"
            "Sub eodem actu. Ponieważ według Prawa Maydeburskiego za pozwem uciwego Mikołaja Nowaka P. K. nie stanął uciwy Antoni Panek P. K. "
            "więc w kondemnatę takową jako y sąd na niego według sądu naznacza... grzywien 7 stronie y 7 sądowi per mediam... "
            "Przy tey kondemnacie był Sławetny Adam Zadet [Zadka?] Ławnik y uciwy Jozef Jardzik [Jardak?] P. K."
        ),
        "uwagi": "Powołanie się na prawo magdeburskie w dekrecie kondemnaty (kara kontumacyjna 7+7 grzywien).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 156,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 75r (pag. 75, u dołu 74)",
        "data_rok": "1759",
        "data_szczegolowa": "2 V 1759 (Feria 3tia post Philippi et Jakobi)",
        "kategoria": "Areszt pieniędzy za wołu od poddanego Jakuba Wyrzyckiego; obdukcja Sebestyana Szweda",
        "osoby_i_podmioty": "Sebastyan Zdyb [Zdybł?]; Grzegorz Wolak; Jakub Wyrzycki [Wierzbicki?]; Michał Matuszkiewicz; Sebastyan Szwed [Suchanski?] (ze wsi Urzędowa)",
        "kwoty_podatki": "pieniądze za wołu",
        "opis_pozycji": "1) Wpis z 2 V 1759 r. (Feria 3tia post Festum SS. Philippi et Jakobi): Sebastyan Zdyb [Zdybł?] i Grzegorz Wolak kupiwszy wołu u poddanego Imci Pana Jakuba Wyrzyckiego [Wierzbickiego?] aresztują pieniądze u Michała Matuszkiewicza do decyzji Imci Pana Wyrzyckiego. 2) Obdukcja ran pracowitego Sebestyana Szweda [Suchanskiego?] ze wsi Urzędowa [Wierzbicy?] (rany na nosie, twarzy, policzkach i brodzie).",
        "transkrypcja": (
            "Actum Coram officio advocatiali et Scabinali Jurato Crasnicensi Feria 3tia post Festum SS. Philippi et Jakobi anno 1759 [2 V 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwy Sebastyan Zdyb y uciwy Grzegorz Wolak kupiwszy wołu u poddanego "
            "J. W. Pana Jakuba Wyrzyckiego [lub Wierzbickiego?] że upodobała się... przy wyrażeniu poddanemu wołu y te mając pretensyą do uciwego "
            "Michała Matuszkiewicza P. K. dla tey racyi zaarestował pieniądze Jmci Panu Jakubowi Wyrzyckiemu poki rozsądek nie stanie.\n"
            "Sub eodem actu. Obdukcya Pracowitego Sebestyana Szweda [lub Suchanskiego?] ze wsi Urzędowa [Wierzbicy?] który przyszedłszy do urzędu naszego "
            "Woytowskiego prezentował rany swoie zbite y krwawe: naprzód nos zbity krwią zbroczony y napuchły, twarz cała krwią zbroczona y napuchła, "
            "po prawej stronie zdrap. krwawy na członek jeden... na lewey stronie na jagodzie zdrap. krwawy... nad brodą zdrapów dwa krwawych... [ciąg dalszy na fol. 75v]."
        ),
        "uwagi": "Paginacja 75 (u dołu cyfra 74); dokończenie obdukcji Sebestyana Szweda na skanie #157.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 157,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 75v",
        "data_rok": "1759",
        "data_szczegolowa": "2 V 1759 (Feria 4ta ante Inventionis S. Crucis)",
        "kategoria": "Dokończenie obdukcji Sebestyana Szweda; manifestacja Mikołaja Nowaka przeciw braciom Pełkom",
        "osoby_i_podmioty": "Sebastyan Szwed; Matyasz Zarzycki [Łazarczyk?]; Mikołaj Nowak; Łukasz Pełka; Wojciech Pełka",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie obdukcji Sebestyana Szweda (krew na sukmanach, oskarżenie uczciwego Matyasza Zarzyckiego [Łazarczyka?]). 2) Manifestacja z 2 V 1759 r. (Feria 4ta ante Festum Inventionis S. Crucis) Mikołaja Nowaka przeciw braciom rodzonym Łukaszowi i Wojciechowi Pełkom o pobicie, kopanie nogami i trzykrotne uderzenie o ziemię.",
        "transkrypcja": (
            "[Dokończenie z fol. 75r:] ...na sukmanach dwóch krew była, winę daie pobicia tego uciwemu Matyaszowi Zarzyckiemu [lub Łazarczykowi?] P. K.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum Inventionis S[anctae] Crucis anno Domini 1759 [2 V 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwy Mikołaj Nowak P. K. solennie y jak naysolemniey manifestował się "
            "przeciw uciwych Łukasza Pełki y Woyciecha Pełki braci rodzonych którzy zapomniawszy boiaźni Pana Boga y miłości bliźniego manifestanta "
            "nie słusznie zbili y nogami kopali y trzy razy o ziemię uderzyli jako na lewey stronie razów krwawych znaki pokazuią: jeden nad skronią, "
            "drugi na samej skroni, trzeci na końcu brwi... y całą głowę, także też na piersiach całe skopane nogami, także też na lewey stronie "
            "raz krwawy na nosie... iterum atque iterum manifestat et protestat."
        ),
        "uwagi": "Odwrocie skanu #156; kontynuacja konfliktu Nowaka z braćmi Pełkami.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 158,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 76r (pag. 76)",
        "data_rok": "1756",
        "data_szczegolowa": "9 VI i 17 XII 1756",
        "kategoria": "Inkwizycja Marcina Morela przeciw Walentemu Rachoniowi; początek inkwizycji Kazimierza Młynarskiego przeciw Adamowi Posuniakowi",
        "osoby_i_podmioty": "Jan Lubartowski; Jan Piestawski; Marcin Morel; Walenty Rachoń; Antoni Kowalski (świadek); Kazimierz Młynarski; Adam Posuniak",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie inkwizycji o skardze u Starosty (Jan Lubartowski, Jan Piestawski). 2) Inkwizycja z 17 XII 1756 r. (Feria 6ta post S. Luciae) sławetnego Marcina Morela przeciw Walentemu Rachoniowi: zeznaje Antoni Kowalski o zabraniu wołu. 3) Nagłówek inkwizycji z 9 VI 1756 r. (Feria 4ta ante SS. Trinitatis) Kazimierza Młynarskiego przeciw Adamowi Posuniakowi.",
        "transkrypcja": (
            "[Dokończenie z poprzedniej karty:] ...żeby mu Młynarz powiedział... Jan Lubartowski miał z Lubartowem y z Żydami sprawy przed mieszczanami... "
            "gdzie Starosta decyzyą napisał... Jan Piestawski zeznał jako będąc w gospodzie Jan Piestawski mówił do Jana Lubartowskiego... słowa diable...\n"
            "Inqwisitiones ex Parte Famati Martini Morel Contra Valentinum Rachoń f. 6ta post Festum Sanctae Luciae Virg. et Mart. proxima 1756 anno [17 XII 1756].\n"
            "Testis 1mus Antonius Kowalski sub Juramento positis in Cruce digitis recognovit Jako będąc na ustępie słyszał że P. Marcin Morel mówił "
            "do Walentego Rachonia: co zrobiłeś złotnikiem boś zabrał wołu... a Walenty Rachoń odpowiedział...\n"
            "Actum Coram Officio Composito Jurato Cras: Feria 4ta ante Festum SS. Trinitatis anno 1756 [9 VI 1756].\n"
            "Inqwisitiones ex Parte Famati Casimiri Młynarski Contra Honestum Adamum Posuniak [ciąg dalszy na fol. 76v]."
        ),
        "uwagi": "Paginacja 76; na dole przeskok do akt z 9 VI 1756 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 159,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 76v",
        "data_rok": "1756",
        "data_szczegolowa": "9 VI 1756",
        "kategoria": "Zeznania Antoniego Grymuzy i Wojciecha Stacha w sprawie cechmistrza Kazimierza Młynarskiego przeciw Adamowi Posuniakowi",
        "osoby_i_podmioty": "Antoni Grymuza (świadek); Adam Posuniak; Wojciech Stach [Stacho?] (świadek); Walenty Łafranski; Wawrzyniec Posuniak; Antoni Dudek; Kazimierz Młynarski (cechmistrz)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Inkwizycja cechmistrza Kazimierza Młynarskiego przeciw Adamowi Posuniakowi: zeznają sławetny Antoni Grymuza oraz uczciwy Wojciech Stach [Stacho?] o awanturze w gospodzie z udziałem Walentego Łafranskiego, Wawrzyńca Posuniaka i Antoniego Dudka oraz o wyzwiskach Adama Posuniaka wobec cechmistrza Młynarskiego ('co to za kiep nie cechmistrz').",
        "transkrypcja": (
            "1mus Testis Famatus Antoni Grimura [Grymuza] recognovit sub consciencyja Hoc ipsum recognovit quod et ex Parte Honesti Adami Posuniak "
            "więcey nie słyszał.\n"
            "2dus Testis Honestus Adalbertus Stach [lub Stacho?] recognovit sub consciencyja zeznał jako Adam Posuniak przyszedłszy do Gospody "
            "wyrwał się po izbie y poszedł, po tym przyszedłszy Walenty Łafranski powiadał że Adam Posuniak pod drzwiami stał y słuchał mowy gadających, "
            "po tym Adam Posuniak przyszedłszy powtornie do teyże Gospody y wypił porcyą wódki. Po tym przyszedł Wawrzyniec Posuniak do teyże gospody "
            "y... mówił jest ten Dudek co... a cechmistrz Kazimierz Młynarski słysząc to mowił trzeba by dać świadectwo... Antoni Dudek... "
            "Adam Posuniak stanąwszy naprzeciw Kazimierza Młynarskiego y mowił te słowa: co to za kiep nie cechmistrz, coprygiot... jakiego złodzieja! "
            "a Kazimierz Młynarski odpowiedział słuchayże ty sam kpisz że nie daiesz wiary naszym Cechmistrzom..."
        ),
        "uwagi": "Barwna relacja z kłótni cechowej w gospodzie w czerwcu 1756 r. (ciąg dalszy na skanie #161).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 160,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 77r (pag. 77, u dołu 76)",
        "data_rok": "1756",
        "data_szczegolowa": "10 XII 1756 i 1 VII 1757",
        "kategoria": "Inkwizycja Wojciecha Ćwieka przeciw Jakubowi Bielickiemu o worki w młynie; inkwizycja Antoniego Łosia przeciw Wojciechowi Potokowiczowi",
        "osoby_i_podmioty": "Wojciech Ćwiek; Jakub Bielicki; Mikołaj Nowak (świadek); Wojciech Burek [Kurek?]; Antoni Łoś; Wojciech Potokowicz; Kazimierz Młynarski (świadek); P. Jabłoński [?]",
        "kwoty_podatki": "20 złp (praca)",
        "opis_pozycji": "1) Inkwizycja z 10 XII 1756 r. (post S. Nicolai) Wojciecha Ćwieka przeciw Jakubowi Bielickiemu: zeznaje Mikołaj Nowak o kłótni o worki i zboże w młynie oraz bójce przed młynem z udziałem Wojciecha Burka [Kurka?]. 2) Inkwizycja z 1 VII 1757 r. (In Vigilia Visitationis) Antoniego Łosia przeciw Wojciechowi Potokowiczowi: zeznaje Kazimierz Młynarski o zapłacie za pracę (20 złp) i sporze o podymne/komorne.",
        "transkrypcja": (
            "Inqwisitiones ex Parte Adalberti Ćwieka contra Honestum Jacobum Bielicki d. 10 Xbris 1756 post Festum S. Nicolai proxima.\n"
            "Testis Honestus Nicolaus Nowak sub Consciencia recognovit Jako słyszał że przyszedłszy Wojciech Ćwiek mowił Jakubowi Bielickiemu "
            "weźmijże sobie te zboże... na co odpowiedział Jakub Bielicki... co worki w młynie rozrywają... wyszli przed młyn y porwali się... "
            "na który gwałt przybiegłszy Wojciech Burek [lub Kurek?] y żona jego rozwadzili ich... więcej nie widział ani słyszał.\n"
            "Inqwisitio ex Parte Antonij Łoś Contra Famatum Adalbertum Potokowicz In Vigilia Visitationis B. V. Mariae 1757 Anno [1 VII 1757].\n"
            "1mus Testis Casimirus Młynarski sub Juramento recognovit Jako słyszał że Wojciech Potokowicz mowił Antoniemu Łosiowi żeś... wielką szkodę "
            "za moią pracę co mi winien... po kilkanaście razy odłożywszy... odday moie pieniądze... P. Jabłoński [?]..."
        ),
        "uwagi": "Paginacja 77 (u dołu 76); na jednej karcie dwie inkwizycje z grudnia 1756 i lipca 1757 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 161,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 77v",
        "data_rok": "1756",
        "data_szczegolowa": "9 VI 1756",
        "kategoria": "Dokończenie inkwizycji o napaści Posuniaków na cechmistrza Kazimierza Młynarskiego i rozdarciu futra",
        "osoby_i_podmioty": "Adam Posuniak; Kazimierz Młynarski (cechmistrz); Wawrzyniec Posuniak; Michał Posuniak",
        "kwoty_podatki": "brak (rozdarcie futra)",
        "opis_pozycji": "Dokończenie relacji zeznania o napaści Adama, Wawrzyńca i Michała Posuniaków na cechmistrza Kazimierza Młynarskiego w gospodzie: próba porwania za czuprynę, uderzenia w głowę i rozdarcie futra Wawrzyńcowi Posuniakowi w obronie własnej.",
        "transkrypcja": (
            "[Dokończenie z fol. 76v:] ...Posuniak skoczył do Kazimierza Młynarskiego, a Kazimierz Młynarski odepchnął Adama Posuniaka od siebie "
            "aż na ziemię upadł, y po tym zerwawszy się z ziemi Adam Posuniak y do tego Wawrzyniec Posuniak, Michał Posuniak bywszy na pogotowiu "
            "porwali się wszyscy do Kazimierza Młynarskiego do bicia, a Kazimierz Młynarski wszystkich odepchnął... po tym Adam Posuniak z Wawrzyńcem "
            "bratem swoim skoczyli do bitwy Kazimierza Młynarskiego, a Michał Posuniak przyszedłszy z tyłu chciał wziąć za czuprynę Młynarskiego, "
            "ale Młynarski podniósł głowę y zadał go pięściami... osobliwie Adam Posuniak mówił ty psie sobako... na koniec Wawrzyniec uchwyciwszy "
            "za nogi Kazimierza Młynarskiego... a Młynarski... rozdarł futro Wawrzyńcowi... bracie day mi pokój... a po tym Młynarski widząc że... "
            "futro rozdarte musiał zapłacić za futro y ustąpić z gospody."
        ),
        "uwagi": "Kontynuacja zeznań ze skanu #159; bardzo plastyczny opis bójki Posuniaków z cechmistrzem Młynarskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 162,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 78r (pag. 78)",
        "data_rok": "1759",
        "data_szczegolowa": "7 V 1759 (Feria 2da ante S. Stanislai)",
        "kategoria": "Donacja placu Bartłomieja Łatki; początek donacji wdowy Zofii Ćwikowej dla syna Marcina Jajczyka",
        "osoby_i_podmioty": "Bartłomiej Łatka [Łatko?]; Marianna Łacina [Łatkowa?] (żona); Haim Jakubowicz (Żyd kupiec); Zofia Ćwikowa (wdowa); Marcin Jajczyk",
        "kwoty_podatki": "60 złp (donacja placu)",
        "opis_pozycji": "1) Dokończenie wcześniejszej manifestacji o szkodę w sądzie wójtowskim. 2) Zapis donacji Bartłomieja Łatki i jego żony Marianny darujących plac od okopu Żyda kupca Haima Jakubowicza za odebrane 60 złp (podpisy krzyżykami). 3) Początek donacji z 7 V 1759 r. (Feria 2da ante Festum S. Stanislai) wdowy Zofii Ćwikowej na rzecz syna Marcina Jajczyka.",
        "transkrypcja": (
            "...remu nadać... tyle ugodził urząd nasz woytowski... woli manifestanta... okazał do dalszey Decyzyi skarbowey w którey ma "
            "tenże manifestant wielką krzywdę przeciwko wyżej wyrażonemu... manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwy Bartłomiey Łatka [Łatko?] y z małżonką swoją "
            "Marianną zdrowi na ciele y umyśle... zeznali jako plac... darowali od okopu... do okopu kupca starozakonnego Hayma Jakubowicza... "
            "który... odebrał solennie złot. 60 y wieczną donacyą uczynili wiecznemi czasy...\n"
            "Bartłomiey Łatka (+), Maryna Łacina [Łatkowa?] (+).\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 2da ante Festum Sancti Stanislai Episcopi anno Domini 1759 [7 V 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwa Zofiya wdowa Ćwikowa zdrowa na ciele... zeznała jako daruje "
            "uciwemu Marcinowi Jayczykowi... podpisuie się: Zofiya Ćwikowa (+) [ciąg dalszy na fol. 78v]."
        ),
        "uwagi": "Paginacja 78; dwie donacje nieruchomościowe z maja 1759 r. ze znakami krzyża stron.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 163,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 78v",
        "data_rok": "1759",
        "data_szczegolowa": "7 V 1759",
        "kategoria": "Podpisy Ćwików i intromisja Marcina Jajczyka w niwkę za 100 złp; odebranie pasa Andrzejowi Nowickiemu w sekwestrze",
        "osoby_i_podmioty": "Wojciech Ćwik; Matyasz Ćwik; Krzysztof Ćwik; Marianna Ćwikowa; Katarzyna Ćwikówna; Marcin Jajczyk; Zofia Ćwikowa; Stanisław Wolak (sąsiad); Antoni Potokowicz (sąsiad); Łukasz Krzeszowski (burmistrz); Jan Szubartowski (ławnik); Antoni Pilaszkiewicz (ławnik); Andrzej Nowicki",
        "kwoty_podatki": "100 złp (cena niwki); pas żółty",
        "opis_pozycji": "1) Podpisy synów i córek rodziny Ćwików (Wojciech, Matyasz, Krzysztof, Marianna, Katarzyna) potwierdzających donację matki. 2) Intromisja Marcina Jajczyka w niwkę kupioną od wdowy Zofii Ćwikowej za 100 złp (między miedzami Stanisława Wolaka i Antoniego Potokowicza) w obecności burmistrza Łukasza Krzeszowskiego oraz ławników Jana Szubartowskiego i Antoniego Pilaszkiewicza. 3) Oświadczenie Andrzeja Nowickiego o odebraniu mu pasa żółtego w sekwestrze przez urząd.",
        "transkrypcja": (
            "[Dokończenie z fol. 78r:] Także synowie jako nie umiejący pisać znakiem krzyża świętego stwierdzają:\n"
            "Woyciech Ćwik (+), Matyasz Ćwik (+), Krzysztof Ćwik, Marianna Ćwikowa, Katarzyna Ćwikówna.\n"
            "Sub eodem actu. Intromissya wyprowadzona przez uciwego Marcina Jayczyka P. K. który kupił niwkę u uciwey Zofij Ćwikowey wdowy y sukcessorow "
            "za złotych sto między miedzami z jednej uciwego Stanisława Wolaka, z drugiey strony sławetnego Antoniego Potokowicza, na tey intromissyi "
            "byli Sławetni panowie Łukasz Krzeszowski Burm., Jan Szubartowski, Antoni Pilaszkiewicz Ław. Kras.\n"
            "Sub eodem actu. Jako będąc w sekwestrze Andrzey Nowicki w Kraśniku przez urząd odebrano mu pas żółty y teraz nazad odebrał y jako nie ma "
            "żadney racyi do urzędu naszego jako nie umiejący pisać znakiem krzyża świętego stwierdza:\n"
            "Andrzey Nowicki (+)."
        ),
        "uwagi": "Pełna genealogia rodziny Ćwików i sąsiedztwo gruntów przy intromisji Marcina Jajczyka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 164,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 79r (pag. 79)",
        "data_rok": "1759",
        "data_szczegolowa": "5 V 1759",
        "kategoria": "Zeznanie o sporze Pełki z Ćwiekiem; areszt Józefa Kozy; manifestacja i obdukcja Łukasza Pełki przeciw Mikołajowi Nowakowi",
        "osoby_i_podmioty": "Wojciech Pełka [Petka?]; Wojciech Ćwiek; Józef Koza; Sebastyan Piątkowski; Łukasz Pełka; Mikołaj Nowak; Łukasz Mazur",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania o sporze Wojciecha Pełki [Petki?] z Ćwiekiem. 2) Areszt złożony przez Józefa Kozę na sznur Sebestyana Piątkowskiego do czasu podziału. 3) Manifestacja Łukasza Pełki przeciw Mikołajowi Nowakowi o pobicie i zniesławienie u Łukasza Mazura ('to nie diabeł był tylko on sam'). 4) Obdukcja ran Łukasza Pełki (za uchem, pod okiem i nad brodą).",
        "transkrypcja": (
            "...kilka razy, że uderzenie poszło z tego że Woyciech Pełka [Petka?] mówił niegodziwe słowa czego na naszą gospodę następujecie... "
            "więcey ten świadek ani widział ani słyszał.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Jozef Koza aresztował sznur na stawisku uciwemu "
            "Sebestyanowi Piątkowskiemu który teraz ma stać lub orać poki się nie rozdzieli.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Łukasz Pełka P. K. solennie y jak naysolemniey "
            "manifestował się y protestował przeciw uciwego Mikołaja Nowaka oto jako będąc u Łukasza Mazura mówił przeciw manifestanta... "
            "że to nie dyiabeł był tylko on sam który mnie w sadzawkę wprowadził... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Obdukcya uciwego Łukasza Pełki który przyszedłszy do urzędu naszego prezentował rany swoie krwawe: naprzód na lewey stronie "
            "za uchem raz zbity krwawy długości na członku jednym... nad uchem... [ciąg dalszy na fol. 79v]."
        ),
        "uwagi": "Paginacja 79; wątek oskarżeń o diabła/sadzawkę i obdukcja Łukasza Pełki.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 165,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 79v",
        "data_rok": "1759",
        "data_szczegolowa": "5 V 1759 (Sabbato ante S. Stanislai)",
        "kategoria": "Dokończenie obdukcji Łukasza Pełki; manifestacja Sebestyana Piątkowskiego przeciw Józefowi Kozie o sznur roli",
        "osoby_i_podmioty": "Łukasz Pełka; Mikołaj Nowak; Sebastyan Piątkowski; Józef Koza",
        "kwoty_podatki": "15 lat posiadania sznura",
        "opis_pozycji": "1) Dokończenie obdukcji Łukasza Pełki (rany pod okiem lewym, nad brodą, stłuczenie lewej ręki i prawej ręki) z oskarżeniem Mikołaja Nowaka. 2) Manifestacja z 5 V 1759 r. (Sabbato ante Festum S. Stanislai) Sebestyana Piątkowskiego przeciw Józefowi Kozie o bezpodstawny areszt i wdzieranie się na sznur posiadany spokojnie od 15 lat z opłacaniem czynszu.",
        "transkrypcja": (
            "[Dokończenie z fol. 79r:] ...ucho zranione do krwi, na pół członka małego pod okiem lewym raz krwawy długości na członek jeden... "
            "nad brodą raz jeden krwawy... na lewey ręce stłuczona ręka pod łokciem... na prawey ręce palec wielki obrzmiały... winę daie uciwemu "
            "Mikołajowi Nowakowi P. K.\n"
            "Actum Coram officio advocatiali et scabinali Jurato Crasn. Ipso die Sabatho ante Festum Sancti Stanislai Episcopi anno 1759 [5 V 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Sebestyan Piątkowski P. K. prawie dorobnik y teraz budujący y starający się "
            "o kawałek chleba solennie y jak naysolemniey manifestował się y protestował przeciw uciwego Jozefa Kozy P. K. który niewinnie aresztował "
            "manifestantowi sznur nastawisku uprawiony y ten manifestant od lat 15 ma do skarbu czynsz płaci tudzież... a ten sznur należy do mieyskiego gruntu..."
        ),
        "uwagi": "Odwrocie skanu #164; ważny spór o sznur roli na przedmieściu/stawisku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 166,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 80r (pag. 80)",
        "data_rok": "1760",
        "data_szczegolowa": "1760",
        "kategoria": "Zeznania Antoniego Bugalskiego i Wojciecha Nowaczka o pobiciu Andrzeja Bratkowskiego przez Stefana Biegaja i Szymona Franka",
        "osoby_i_podmioty": "Stefan Biegaj; Szymon Franek [Franko]; Andrzej Bratkowski; Antoni Bugalski (świadek); Wojciech Nowaczek (świadek); Andrzej Plinder [Flinder?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Inkwizycja w sprawie pobicia Andrzeja Bratkowskiego: zeznają drugi świadek Antoni Bugalski (o szarpaniu i biciu Bratkowskiego przez Stefana Biegaja i Szymona Franka oraz tumulcie chłopów z Rzeczycy/Stróży) oraz trzeci świadek Wojciech Nowaczek (o uderzeniu Andrzeja Plindra [Flindra?] i powaleniu Antoniego Bugalskiego przez Szymona Franka).",
        "transkrypcja": (
            "[Dokończenie z poprzedniej karty:] ...wargi Stefana Biegaja z Szymonem Frankiem... więcej ten świadek nie zeznał y mówił do Stefana Biegaja "
            "y do Szymona... co pokilka razy powtarzał świadek.\n"
            "Testis 2dus Honestus Antonij Bugalski Civis Crasn. sub Consciencia ante Imaginem Crucifixi zeznał: jako będąc przy bitwie Andrzeja Bratkowskiego "
            "od Stefana Biegaja y Szymona Franka jako szarpali y bili Andrzeja Bratkowskiego, tenże świadek bronił, ale czyji... byli y rebelię czynili "
            "pomieście... a dopiero tumult chłopstwa ze Stróży wołali... aż chłopi z Rzeczycy gonili z piętnastu...\n"
            "Testis 3tius Honestus Adalbertus Nowaczek ante oppidum Crasn. sub juramento ante Imaginem Crucifixi sub consciencia zeznał: jako będąc świadek "
            "przy tey bitwie widział że gonił Szymon Franek Antoniego Bugalskiego a po tym Andrzeja Plindra [lub Flindra?] żonę uderzył w ziemię... "
            "Szymon Franek przyszedłszy powalił na ziemię... [ciąg dalszy na fol. 80v]."
        ),
        "uwagi": "Paginacja 80; kontynuacja zeznań o tej samej sprawie także na skanie #171.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 167,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 80v",
        "data_rok": "1760",
        "data_szczegolowa": "18 VI 1760 (Feria 4ta ante S. Joannis Bapt.)",
        "kategoria": "Interrogatoria Adama Zadeta; interrogatoria kustosza Kanoników Laterańskich ks. Smirza Wirnera o długu Jana Tokarza",
        "osoby_i_podmioty": "Wojciech Nowaczek; Adam Zadet [Zadka?] (ławnik); Grzegorz Jardak; Bartłomiej Kilianek; Antoni Tokarz; Smircz [Smircius] Wirner (kustosz kraśnicki Kanoników Regularnych Laterańskich); Jan Szubartowski (ławnik, świadek); Jan Tokarz (nieboszczyk); Matyasz Fruzinski [Fruga?]",
        "kwoty_podatki": "20 złp; 13 złp; 5 złp podymnego",
        "opis_pozycji": "1) Dokończenie zeznania Wojciecha Nowaczka. 2) Nagłówek interrogatoriów ławnika Adama Zadeta przeciw Grzegorzowi Jardakowi, Bartłomiejowi Kiliankowi i Antoniemu Tokarzowi. 3) Interrogatoria z 18 VI 1760 r. (Feria 4ta ante S. Joannis Bapt.) ks. Smirza Wirnera kustosza Kanoników Regularnych Laterańskich w Kraśniku: zeznają ławnik Jan Szubartowski (o 20 złp i 13 złp długu zmarłego Jana Tokarza na chacie zwanej Wolakowską, z wzmianką o Matyaszu Fruzinskim [Frudze?]) oraz Antoni Tokarz (o pożyczce i 5 złp podymnego).",
        "transkrypcja": (
            "[Dokończenie z fol. 80r:] ...Tokarza rozwadzał... więcej ten świadek nie zeznał ani widział.\n"
            "Sub eodem actu. Interrogatorya ex Parte Famati Adami Zadet Scab. Cras. Contra Honestos Gregorium Jardak, Bartholomaeum Kilianek et Famatum Anto: Tokarz.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum S. Joannis Bapt. proxima 1760 anno [18 VI 1760].\n"
            "Interrogatorya ex parte Pel[e]R[everendi] Domini Smirci [Smircii?] Wirner Custodis fidei Sid. Crasnic. Can[onicorum] Lateran[ensium].\n"
            "Testis Famatus Joannes Szubartowski Scab. Cras. który zeznał jako nieb[oszczyk] Jan Tokarz umierając iż na chacie y ogrodzie nazwanej Wolakowskiey "
            "mam zł 20... przyszedłszy do nieboszczyka Jana Tokarza... y mówił że ja dam zł 13, a Jan Tokarz odpowiedział że mi day do ręki... "
            "co y samo Matyasz Fruzinski [lub Fruga?] konfirmował...\n"
            "Antoni Tokarz z płaczu zeznał jako na chacie Wolakowskiey przy tej [ciąg dalszy na fol. 81r]."
        ),
        "uwagi": "Wpis z udziałem kustosza Kanoników Regularnych Laterańskich ks. Smirza Wirnera (1760).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 168,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 81r (pag. 81)",
        "data_rok": "1760",
        "data_szczegolowa": "18 VI i 17 IX 1760",
        "kategoria": "Sprawa Michała Posuniaka przeciw Szymonowi Nowackiemu; interrogatoria młodziana Jana Tokarza o spadek",
        "osoby_i_podmioty": "Antoni Tokarz; Michał Posuniak; Szymon Nowacki; Zofia Pawłowska (świadek); Katarzyna Posuniakowa (wdowa, świadek); Wawrzyniec Posuniak; Jan Tokarz (młodzian); Jan Tokarz (nieboszczyk); Mikołaj Nowak (świadek)",
        "kwoty_podatki": "5 złp podymnego; 20 złp po zmarłym Janie Tokarzu",
        "opis_pozycji": "1) Dokończenie zeznania Antoniego Tokarza (5 złp podymnego). 2) Interrogatoria Michała Posuniaka przeciw Szymonowi Nowackiemu: zeznają Zofia Pawłowska (o wyzwiskach 'złodzieje Posuniaki' i rzuceniu kamieniem) oraz wdowa Katarzyna Posuniakowa (o pogoni Nowackiego za synem z kamieniem). 3) Interrogatoria z 17 IX 1760 r. młodziana Jana Tokarza o 20 złp zeznanych przed śmiercią przez Jana Tokarza (zeznaje Mikołaj Nowak).",
        "transkrypcja": (
            "[Dokończenie z fol. 80v:] ...pożyczonego y podymnego zł 5.\n"
            "Sub eodem actu. Interrogatorya ex parte Honesti Michaelis Posuniak Civis Cras. Contra Honestum Symonem Nowacki Civ. Cras.\n"
            "Testis 1mus Zofya Pawłowska Coniugata sub Consciencia ante Imaginem Crucifixi zeznała jako świadek jadąc... Wawrzyńcowi... złodzieje Posuniaki "
            "będziecie mnie kradli a syn Posuniaków stał we drzwiach, a Symon Nowacki porwawszy kamienia uderzył we drzwi...\n"
            "Testis 2dus Katarzyna Posuniakowa Vidua zeznała jako ten świadek widział że Symon Nowacki gonił za synem z kamieniem y po tym uderzył kamieniem "
            "o ścianę tak dobrze że się kamień rozleciał.\n"
            "D. 17 7bris 1760 anno [17 IX 1760]. Interrogatorya ex parte Honesti Joannis Tokarz Juvenis. Zeznania kwatery pola o którey nieboszczyk Jan Tokarz "
            "umierając zeznał że na tey kwaterze pola zostało zł 20.\n"
            "Testis Honestus Nicolaus Nowak Civ. Cras. zeznał to samo co wyżej wyrażony Antoni Tokarz ponieważ y bydło do domu..."
        ),
        "uwagi": "Paginacja 81; sprawa spadkowa młodego Jana Tokarza z 17 IX 1760 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 169,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 81v",
        "data_rok": "1760",
        "data_szczegolowa": "17 IX i 24 X 1760",
        "kategoria": "Dokończenie sprawy Jana Tokarza; interrogatoria Szymona Nowackiego przeciw Michałowi Posuniakowi; nagłówek z 24 X 1760 r.",
        "osoby_i_podmioty": "Jan Janczyk [Jajczyk?] (świadek); Tomasz Bartoszek; Wawrzyniec Tokarz; Pulherka [?]; Szymon Nowacki; Michał Posuniak; Michałowa Posuniakowa; Zofia Okoniowa (świadek); Adam Posuniak (świadek); Antoniowa Pawłowska; Wojciech Koc [Koca?]; Andrzej Panek; Wawrzyniec Anczarek [Anclarek?]",
        "kwoty_podatki": "5 złp (dla Pulherka)",
        "opis_pozycji": "1) Zeznanie drugiego świadka Jana Janczyka [Jajczyka?] w sprawie Jana Tokarza o kupnie pola u Tomasza Bartoszka dla Wawrzyńca Tokarza i długu 5 złp. 2) Interrogatoria Szymona Nowackiego przeciw Michałowi Posuniakowi (zeznają Zofia Okoniowa i Adam Posuniak, wspominając Antoniową Pawłowską). 3) Nagłówek z 24 X 1760 r. (Feria 6ta post S. Joannis Canty) w sprawie Wojciecha Koca przeciw Andrzejowi Pankowi i Wawrzyńcowi Anczarkowi.",
        "transkrypcja": (
            "Testis 2dus Jan Janczyk [lub Jajczyk?] P. K. zeznał jako o teyże roli pola nazywa Piłakowskie [?] wianie dana y kupił u Tomasza Bartoszka "
            "kupił dla Wawrzyńca Tokarza y ten świadek słyszał że dał Pulherce [?]... 5 złp, więcej ten świadek nie zeznał.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Symonis Nowacki Contra Honestum Michaelem Posuniak.\n"
            "Testis Honesta Zofya Okoniowa Coniugata sub Consciencia ante Imaginem Crucifixi zeznała jako będąc w gospodzie słyszała że trzeba by syna "
            "wyprawić, a Michałowa powiedziała niechże swego wyprawi... a Nowacki rzuciwszy do Michałowej mowił te słowa masz na to świadectwo...\n"
            "Testis Honestus Adamus Posuniak to samo zeznał co y uczciwa Antoniowa Pawłowska.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta post Festum Sancti Joannis Canty 1760 anno [24 X 1760].\n"
            "Interrogatorya ex Parte Honesti Adalberti Koca [?] Contra Honestos Andream Panka [?] et Laurentium Anczarków."
        ),
        "uwagi": "Kontynuacja skanu #168 i nagłówek z 24 X 1760 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 170,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 82r (pag. 82)",
        "data_rok": "1760",
        "data_szczegolowa": "20 II i 3 XI 1760",
        "kategoria": "Inkwizycja Wawrzyńca Biegaja przeciw Stanisławowi Krzyżkowi; interrogatoria tenutariusza Walentego Zakrzewskiego",
        "osoby_i_podmioty": "Wawrzyniec Biegaj; Stanisław Krzyżek [?]; Maciej Kępa (świadek); Walenty Zakrzewski [Zaleski?] (tenutariusz dóbr OO. Franciszkanów); Bracia św. Franciszka (Franciszkanie); Wojciech Potokowicz (świadek); Słomkowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Inkwizycja z 3 XI 1760 r. Wawrzyńca Biegaja przeciw Stanisławowi Krzyżkowi [?]: zeznaje Maciej Kępa o uderzeniu kijem przez Biegaja i szamotaniu za barki. 2) Interrogatoria z 20 II 1760 r. (Feria 4ta ante S. Mathiae) wielmożnego Walentego Zakrzewskiego [Zaleskiego?], tenutariusza OO. Franciszkanów kraśnickich: zeznaje Wojciech Potokowicz o parze koni Słomkowskiego i koniach żydowskich na drodze.",
        "transkrypcja": (
            "D. 3tia 9bris 1760 anno [3 XI 1760]. Inqwisitio ex Parte Honesti Laurentij Biegay Contra Honestum Stanislaum Krzyżek [?].\n"
            "Testis Honestus Mathias Kępa zeznał ante Imaginem Crucifixi jako Wawrzyniec Biegay uderzył kijem Stanisława... y ten świadek widział "
            "że Stanisław Biegaja żonę... trzymał za barki czyli za gardło... więcey ten świadek nie widział ani słyszał.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum Sancti Mathiae proxima 1760 anno [20 II 1760].\n"
            "Interrogatorya ex Parte Magnifici Dni Valentini Zakrzewski [lub Zaleski?] protunc Tenutarij Reverendorum Dom. Sancti Francisci Fratrum.\n"
            "Testis Famatus Adalbertus Potokowicz sub Consciencia ante Imaginem Crucifixi zeznał jako jadąc w drodze widział że koni para była "
            "Słomkowskiego, z drugą parą żydowskich, ale w opiece czyjej... nie zeznał."
        ),
        "uwagi": "Paginacja 82; wzmianka o tenutariuszu dóbr OO. Franciszkanów kraśnickich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 171,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 82v",
        "data_rok": "1760",
        "data_szczegolowa": "10 X 1760 (Feria 6ta ante SS. Hedvigis et Teresiae)",
        "kategoria": "Inkwizycja Jana Wójcika przeciw Zdybom; interrogatoria Andrzeja Bratkowskiego przeciw Flisakowi, Frankowi i Biegajczykowi",
        "osoby_i_podmioty": "Jan Wójcik [Wuycik]; Franciszek Zdyb; Marcin Zdyb; Stanisław Pełka (świadek); Andrzej Bratkowski; Andrzej Flisak; Szymon Franek; Stefan Biegaj [Biegayczyk]; Matyasz Fruga (świadek); Franek Syproni [?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Inkwizycja Jana Wójcika przeciw ziemianom Franciszkowi i Marcinowi Zdybom: zeznaje Stanisław Pełka o pobiciu Wójcika na drodze. 2) Interrogatoria z 10 X 1760 r. (Feria 6ta ante Festa SS. Hedvigis et Teresiae) Andrzeja Bratkowskiego przeciw pracowitym Andrzejowi Flisakowi, Szymonowi Frankowi i Stefanowi Biegajczykowi: zeznaje pierwszy świadek Matyasz Fruga o wyrwaniu kija i pobiciu Bratkowskiego.",
        "transkrypcja": (
            "Inqwisitiones ex parte Jonis [Joannis?] Wuycik [Wójcik] Contra Honestos Franciscum et Martinum Zdyb ziemian.\n"
            "Testis Honestus Stan. Pełka sub Juramento ante Imaginem Crucifixi zeznał jako widział Jana skrwawionego y sukmanę zdartą nie wiedząc "
            "od kogo, w tym gwałt usłyszawszy świadek poszedł y zastał że Franciszek y Marcin zastąpili na drodze y uciekłszy wziąwszy za czuprynę "
            "a po tym kolanami bił, więcey ten świadek nie zeznał.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta ante Festa SS. Hedvigis et Teresiae 1760 anno [10 X 1760].\n"
            "Interrogatorya ex parte Famati Andreae Bratkowski Civis Cras. Contra Laboriosos Andream Flisak, Symonem Franka et Stefanum Biegayczyk et alios.\n"
            "Testis 1mus Honestus Mathias Fruga sub Juramento ante Imaginem Crucifixi zeznał jako widział świadek że nayprzód Stefan Biegay y Franek "
            "Syproni [?] przyszli do Andrzeja Bratkowskiego... Stefan Biegay porwawszy... po tym Szymon Franko przyszedłszy na pomoc poczęli wyrywać kija "
            "a po tym Andrzeja Bratkowskiego szarpali, o ziemię uderzyli... y mówili nie ruszay kija."
        ),
        "uwagi": "Uzupełnienie zeznań w sprawie pobicia Andrzeja Bratkowskiego (zob. skan #166).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 172,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 83r (pag. 83)",
        "data_rok": "1760",
        "data_szczegolowa": "10 X 1760",
        "kategoria": "Zeznania o sukcesji lubelskiej i intromisji do dwóch kwart pola; inkwizycja Macieja Reychty syna Jadwigi Dutkowskiej",
        "osoby_i_podmioty": "Mikołaj Biegaj (świadek); Wojciech Koza; Anczarkowie; Pastuszka; Krzysztof Cebej (świadek); Zofia Jardzikowa (świadek); Jadwiga Dutkowska; Maciej Reychta [Rychta?] (syn); Michał Józef Panek; Łukasz Pełka",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Zeznania świadków Mikołaja Biegaja, Krzysztofa Cebeja i Zofii Jardzikowej o spadku siostrzenicy z Lublina (mąż młynarz, Wojciech Koza, Anczarkowie, pochówek Pastuszki i brak intromisji do dwóch kwart pola). 2) Inkwizycja pracowitego Macieja Reychty [Rychty?] syna Jadwigi Dutkowskiej o pobicie przy drodze przez Michała Józefa Panka i Łukasza Pełkę.",
        "transkrypcja": (
            "Testis Famatus Nicolaus Biegay Civ. sub juramento zeznał jako przyjechawszy nieboszczki bratowej siostrzenica z Lublina upominała się "
            "o kwaterę pola, jako poszła za mąż za młynarza w Lublinie... pan Wojciech Koza dał... ale Anczarkowie do tey ćwierci nie są sukcessorowie "
            "tak do Pastuszki jako y do... rzeczy do Lublina intromissyi do dwóch kwarty nie wyprowadził... że Pastuszkę pochował y pogrzeb sprawił...\n"
            "Testis 2dus Honestus Krzysztof Cebey zeznał to samo wyżej wyrażony Mikołay Biegay, więcey ten świadek nie zeznał gdyż... nie wyprowadził "
            "na ćwierć pola.\n"
            "Testis 3tius Zofija Jardzikowa to samo zeznała co wyżej wyrażeni, o intromissyi ten świadek nie zeznał ani więcey nie słyszał.\n"
            "Sub eodem actu. Inqwisycya wyprowadzona przez pracowitego Jadwigi Dutkowskiey syna na imię Macieja Reychty [lub Rychty?] który niewinnie "
            "był bity na prawey ręce a po tym kijem... w tey racyi manifestował się y protestował co widział Pracowity Michał Jozef Panek [?] "
            "winę daie uczciwemu Łukaszowi y Wojciechowi Pełkom przed. krasnic."
        ),
        "uwagi": "Paginacja 83; po niej w księdze następuje karta oznaczona numerem 84 (skan #173).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 173,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 84r (pag. 84)",
        "data_rok": "1760",
        "data_szczegolowa": "1760",
        "kategoria": "Sprawa testamentu Łucji Kazimierzowej Sobeckiej i praw kościoła farnego kraśnickiego",
        "osoby_i_podmioty": "Tomasz Naramowski (Jaśnie Wielmożny Pan); Łucja Kazimierzowa Sobecka; Stanisław Bryszkiewicz; Jan Szubartowski; Wojciech Potokowicz; Kazimierz Młynarski (cechmistrz szewski); Marcin Morel",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Krótkie dokończenie zeznania o furach i bydlętach. 2) Sprawa dotycząca dawnego dekretu Trybunału Koronnego (z zakazem zapisywania dóbr miejskich bez zgody sądu i z wzmianką o kościele farnym kraśnickim oraz Jaśnie Wielmożnym Panu Tomaszu Naramowskim) oraz testamentu zmarłej Łucji Kazimierzowej Sobeckiej spisanego przy Stanisławie Bryszkiewiczu, Janie Szubartowskim, Wojciechu Potokowiczu i cechmistrzu szewskim Kazimierzu Młynarskim, z pytaniem opiekunów do Marcina Morela o trzymaną niwkę Sobeckiej.",
        "transkrypcja": (
            "[Dokończenie z poprzedniej karty:] ...fury także mitręgi y dni stoące y expensa... na potrzeby tak bydląt... w niwę bydlęta obrócił.\n"
            "Sub eodem actu. Ponieważ według Dekretu Dawnego Jas. Oświeconego Trybunału Koronnego stanęło ażeby żaden mieszczanin przed mieszczaninem "
            "nie zapisował dóbr żadnych ani zastawiał... do kościoła Farnego kraśnickiego podlegające, gdyż jest pro judicatu Jaśnie Wiel. Jmci Pana "
            "Tomasza Naramowskiego... W której Materyi Łucya Kazimierzowa Sobecka będąc w słabym zdrowiu uczyniła Testament przy Sławet. mężach "
            "Stanisławie Bryszkiewiczu y Janie Szubartowskim y Wojciechu Potokowiczu y Kazimierzu Młynarskim kunsztu szewskiego Cechmistrzu miasta kras. "
            "osobiście jako opisał Testament że najbliższych sobie obrała opiekunów wyżej wyrażonych Sławet. Jana Szubartowskiego, Wojciecha Potokowicza, "
            "Kazimierza Młynarskiego do mizerney swoiey Fortuny która pozostała, lecz gdy ci opiekunowie pozwali osobliwie Sławet. Marcina Morela "
            "z jakiey racyi trzyma niwkę Sobecką [ciąg dalszy na fol. 84v]."
        ),
        "uwagi": "Paginacja 84; niezwykle ważne powołanie się na dekret Trybunału Koronnego i dobra kościoła farnego w sprawie testamentu Sobeckiej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 174,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 84v",
        "data_rok": "1760",
        "data_szczegolowa": "1760",
        "kategoria": "Dokończenie sprawy testamentu Łucji Sobeckiej i ugoda opiekunów o pogrzeb i dług 40 złp",
        "osoby_i_podmioty": "Marcin Morel; Wojciech Strawiński [Krasnowski?]; Rzewuski [?] (Jaśnie Wielmożny Pan); Piotrowa Potokowiczowa (siostra rodzona Sobeckiej); Szymon Szajowski [Srajowski?]; Wojciech Buś [Ruś?]; Jadwiga Potokowiczowa",
        "kwoty_podatki": "40 złp (zastaw niwki i dług)",
        "opis_pozycji": "Dokończenie sprawy testamentu Łucji Sobeckiej: Marcin Morel wykazuje zastaw na 40 złp od sukcesora Wojciecha Strawińskiego [Krasnowskiego?]. Z powodu niezaakceptowania testamentu przez zwierzchność (Jaśnie Wielmożnego Pana Rzewuskiego) opiekę obejmują siostra rodzona zmarłej wdowy Sobeckiej — Piotrowa Potokowiczowa (Jadwiga Potokowiczowa) oraz Szymon Szajowski [Srajowski?], zobowiązując się do pochowania ciała i spłaty 40 złp długu (znaki krzyża Jadwigi Potokowiczowej i Szymona Szajowskiego).",
        "transkrypcja": (
            "[Dokończenie z fol. 84r:] ...nazwaną, tenże odpowiedział pozwany przez Sobecką, odpowiedział że ja trzymam w zastawie od Woyciecha Strawińskiego "
            "[lub Krasnowskiego?] sukcessora złotych 40, dla czego stanął Dekret... jako tą niwką powinni się opiekować wyżej wyrażeni opiekunowie, "
            "ale iż ten Dekret y Testament nie jest akceptowany od Jas. Wiel. Imci Pana Rzewuskiego [?]... do tey opieki staje siostra rodzona zmarłej "
            "wdowy Sobeckiey uciwa Piotrowa Potokowiczowa y z uciwym Szymonem Szajowskim [Srajowskim?]... że grzesznego ciała nie ma pochować za co mieli "
            "dług uciwego Woyciecha Busia [Rusia?] na pogrzeb ponieważ Piotrowa Potokowiczowa... ma ię u siebie złotych 40 aresztował Szymon Szajowski... "
            "y w fortunie swoiey podpisują się... niwka zaś Sobecka nazwana zostawiona jest do rozsądku Jas. Wiel. Imci Pana y całego Ordynacyi Zamoyskiej...\n"
            "Jadwiga Potokowiczowa (+), Szymon Szajowski (+)."
        ),
        "uwagi": "Kontynuacja z fol. 84r; dokończenie warunków spłaty na skanie #175.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 175,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 85r (pag. 85)",
        "data_rok": "1758",
        "data_szczegolowa": "22 XI 1758 (Feria 4ta ante S. Catharinae)",
        "kategoria": "Dokończenie ugody Potokowiczowej i Szajowskiego; manifestacja Wojciecha Busia przeciw Łukaszowi Krzeszowskiemu; nagłówek z XI 1758 r.",
        "osoby_i_podmioty": "Jadwiga Potokowiczowa; Szymon Szajowski [Srajowski?]; Wojciech Buś [Paszkowski?]; Łukasz Krzeszowski; Adam Zadet [Zadka?] (ławnik); Marcin Morel (ławnik)",
        "kwoty_podatki": "40 złp; 2 złp",
        "opis_pozycji": "1) Dokończenie ugody Jadwigi Potokowiczowej i Szymona Szajowskiego w sprawie spłaty sumy na Nawrócenie św. Pawła i intromisji Wojciecha Busia [Paszkowskiego?] (podpisy krzyżykami). 2) Manifestacja Wojciecha Busia przeciw sławetnemu Łukaszowi Krzeszowskiemu o bezprawne manifestowanie się na domostwo Szymona Szajowskiego. 3) Nagłówek roków z 22 XI 1758 r. (Feria 4ta ante Festum S. Catharinae) w sprawie ławnika Adama Zadeta przeciw ławnikowi Marcinowi Morelowi.",
        "transkrypcja": (
            "[Dokończenie z fol. 84v:] ...jako tę sumę złot. 40 ma oddać na za rok przyszły na święto Nawrócenia S. Pawła, y od tey sumy obiecuie "
            "prowizyi złot. 2... a gdyby nie oddali sumy złotych 40... do oddania pieniędzy... dają do possessyi uciwemu Woyciechowi Busiowi [Paszkowskiemu?] "
            "pod intromissyą do Dworu...\n"
            "Jadwiga Potokowiczowa (+), Szymon Szajowski (+).\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Woyciech Buś [Paszkowski?] miesz. kras. solennie "
            "y jak naysolemniey manifestował się y protestował przeciw Sławet. Łukasza Krzeszowskiego oto iż ten nie wiedzieć z jakiey racyi przeciwko "
            "manifestantowi uczynił manifest ponieważ niwki nie kupował ani na nie dawał pieniędzy tylko na domostwo uciwego Szymona Szajowskiego...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum Sanctae Catharinae Virginis et Martiris Proxima 1758 anno [22 XI 1758].\n"
            "Interrogatorya ex Parte Famati Adami Zadet Scabini Cras. Contra Famatum Martinum Morel Scab."
        ),
        "uwagi": "Paginacja 85; zamyka spór o schedę Sobeckiej i otwiera sprawę ławników Zadeta i Morela z XI 1758 r.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25
data.extend(new_scans)
assert len(data) == 175

with open("main_data_j24_part7.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part7.json, liczba rekordów:", len(data))
