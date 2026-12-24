import json

with open("main_data_j25_part2.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

new_scans = [
    {
        "nr_skanu": 51,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 22v",
        "data_rok": "1689",
        "data_szczegolowa": "15 VII 1689 (Feria Sexta post Octavas Festi Visitationis BMV)",
        "kategoria": "Kwitacja Stanisława Grzebieniowicza z Lublina dla żony Agnieszki z Zofią Szymanową; sprawa Stanisława Sawickiego z Marcinem Młynarczykiem o 5 zł; zeznanie na rzecz Tomasza Pezyka przeciw Andrzejowi Pankowi",
        "osoby_i_podmioty": "Stanisław Grzebieniowicz [Grzebiennik?] (z Lublina); Agnieszka Grzebieniowiczowa (żona); Marcin Łazowski [Łazuk?] (zm., dawny mąż Agnieszki); Stanisław Sawicki; Marcin Młynarczyk [Szymonowicz?]; Tomasz Pezyk [Pezyka?]; Andrzej Panek",
        "kwoty_podatki": "5 zł (zapis w sprawie Sawickiego)",
        "opis_pozycji": "Sesja z 15 VII 1689 r.: 1) Kwitacja urzędowa Stanisława Grzebieniowicza z Lublina wraz z żoną Agnieszką (wdową po śp. Marcinie Łazowskim) z odbioru należności spadkowej i zrzeczenie się pretensji do roli. 2) Sprawa Stanisława Sawickiego przeciw Marcinowi Młynarczykowi o 5 zł długu i pobicie. 3) Zeznanie świadka na rzecz Tomasza Pezyka przeciw Andrzejowi Pankowi w sprawie konia i kradzieży w stajni (nakaz przysięgi za 3 niedziele).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Octauas Festi Visitationis Beatae Mariae Virginis 1689 [15 VII 1689].\n"
            "F. Stanislaus Grzebieniowicz [Grzebiennik?] Ciuis Lublinen[sis] & Agnes Consors eius Quietatio.\n"
            "Przed Urzędem y Aktami SS. oblicznie stanąwszy sławetny Stanisław Grzebieniowicz Mieszczanin Lubelski z żoną swoją Agnieszką pozostałą małżonką niegdyś sławetnego Marcina Łazowskiego [Łazuk?]... kwituią ze wszystkiego...\n"
            "Inter H. Stanislaum Sawicki ct. H. Martinum Młynarczyk [Szymonowicz?].\n"
            "Skarżył się aktor na pozwanego o złotych 5...\n"
            "Testimonium ex parte H. Thomae Pezyk [Pezyka?] con[tra] Andream Panek.\n"
            "Skarżył się aktor na pozwanego... koń w stajni... Sąd nakazuie przysięgę..."
        ),
        "uwagi": "Wpis mieszczanina lubelskiego Stanisława Grzebieniowicza.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 52,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 23r (pag. 23)",
        "data_rok": "1689",
        "data_szczegolowa": "15 VII 1689",
        "kategoria": "Sprawy: Dziewiątczyna z Pankową; Adam Złotnik z Lagunową; Kuczyna z Matyaszem Kłopotem; Marcin Kępa z Adamem Pezykiem; Wojciech Biegaj z Janem Piennikiem",
        "osoby_i_podmioty": "Maryna Dziewiątczyna; Jadwiga Pankowa (żona Andrzeja Panka); Andrzej Panek; Adam Złotnik [Zieleński?]; Lagunowa; Kuczyna [Kuszczyna?]; Matyasz Kłopot [Kłopota?]; Marcin Kępa [Kępkas?]; Adam Pezyk; Wojciech Biegaj [Biegay]; Jan Piennik [Pieniążek?]; Jan Smok [Smoczek?]",
        "kwoty_podatki": "30 zł (zapis w sprawie Marcina z Pawłem); 20 zł",
        "opis_pozycji": "1) Sprawa Dziewiątczyny przeciw Jadwidze żonie Andrzeja Panka o dylację. 2) Sprawa Adama Złotnika przeciw Lagunowej. 3) Sprawa Kuczyny przeciw Matyaszowi Kłopotowi. 4) Sprawa Marcina i Pawła Zuków przeciw Janowi Smokowi o 30 zł długu. 5) Sprawa Marcina Kępy przeciw Adamowi Pezykowi o szkodę w ogrodzie (konia). 6) Sprawa Wojciecha Biegaja przeciw Janowi Piennikowi [Pieniążkowi?] o wygon bydła.",
        "transkrypcja": (
            "Inter Dziewiątczyna ct. H. Pankowa Consortem Andreae Panek.\n"
            "W sprawie o przybycie świadków...\n"
            "Inter H. Adamum Złotnik [Zieleński?] ct. H. Lagunowa als Dzukowa.\n"
            "Inter Kuczyna [Kuszczyna?] ct. Mathiam Kłopot [Kłopota?]...\n"
            "Inter Martinum & Paulum Zuki ct. Ioannem Smok [Smoczek?].\n"
            "W sprawie o niedopłacone złotych 30...\n"
            "Inter H. Martinum Kępa ct. H. Adamum Pezyk.\n"
            "Intentował sprawę Marcin Kępa przeciwko Adamowi Pezykowi o to iż koń na iego grunt wszedł...\n"
            "Inter H. Biegay ct. H. Piennik [Pieniążek?]..."
        ),
        "uwagi": "Paginacja 23.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 53,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 23v",
        "data_rok": "1689",
        "data_szczegolowa": "6 VII 1689 (Feria Quarta post Festum Visitationis BMV)",
        "kategoria": "Sprawa Maryny Wardężanki z Jakubem Wardęgą o pobicie w kościele i za granicę (zeznania Maryny Michaleszkowej i Błażeja Michaleszka); spór Agnieszki Adamowej Żyławskiej z Szymonem Jarockim",
        "osoby_i_podmioty": "Maryna Wardężanka; Jakub Wardęga; Maryna Michałowa Michaleszkowa (świadek); Błażej Michaleszek [Bartosz Michaleszek?] (świadek); Agnieszka Adamowa Żyławska [Rychawska?]; Szymon Jarocki",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 6 VII 1689 r. (lub 13 VII): 1) Sprawa Maryny Wardężanki (córki/siostry?) przeciw Jakubowi Wardędze i jego żonie o pobicie w kościele i przy granicy roli; zeznania świadków: Maryny Michałowej Michaleszkowej oraz Bartosza [Błażeja] Michaleszka o pobiciu między miedzami i zabraniu kija. 2) Sprawa Agnieszki żony Adama Żyławskiego przeciw Szymonowi Jarockiemu o spłacenie roli po rodzicach.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Festum Visitationis Beatae Virginis Mariae 1689 [6 VII 1689].\n"
            "Inter H. Marynam Wardężanka Actricem ct. H. Iacobum Wardęga & Consortem eius.\n"
            "Skarżyła się aktorka na pozwanego... że ona dnia dzisieyszego... została pobita...\n"
            "H. Maryna Michała Michaleszkowa recognouit...\n"
            "H. Bartosz [Błażej] Michaleszek recognouit...\n"
            "Inter H. Agnetem H. Adami Żyławska [Rychawska?] ct. H. Simonem Jarocki...\n"
            "W sprawie między aktorką a pozwanym o spłacenie roli po rodzicach..."
        ),
        "uwagi": "Konflikt rodzinny Wardęgów z zeznaniami sąsiadów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 54,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 24r (pag. 24)",
        "data_rok": "1689",
        "data_szczegolowa": "6 VII 1689",
        "kategoria": "Sprawy: Wojciech Jaworski z Maciejem Lisiem; kontumacja Jakuba Dubayczyka z instancji Żyda Pinchesa; Jan Biegaj z Szymonem Krągowskim i Pawłem Ziomeczkiem o spasienie pszenicy; początek inkwizycji Kiszczynej",
        "osoby_i_podmioty": "Wojciech Jaworski; Maciej Lis; Jakub Dubayczyk; Pinches (żyd); Jan Biegaj; Szymon Krągowski [Krąg?]; Paweł Ziomeczek [Ziomek?]; Regina Tomaszowa Banakowa [Baniakowa?] (świadek); Kiszczyna [Ryszczyna?]; Kuklina",
        "kwoty_podatki": "28 zł (zapis Pinchesa); 2 kopy żyta i 2 kopy pszenicy",
        "opis_pozycji": "1) Sprawa Wojciecha Jaworskiego przeciw Maciejowi Lisiowi o dylację. 2) Kontumacja Jakuba Dubayczyka z instancji Żyda Pinchesa o 28 zł długu. 3) Wyrok w sprawie Jana Biegaja przeciw Szymonowi Krągowskiemu i Pawłowi Ziomeczkowi o spasienie pszenicy i owsa bydłem (nakaz zwrotu 2 kop żyta i 2 kop pszenicy). 4) Początek inkwizycji na rzecz Kiszczyny: zeznanie Reginy żony Tomasza Banakowa o kłótni z Kukliną i zginionych dwóch koszach.",
        "transkrypcja": (
            "Inter H. Albertum Jaworski ct. H. Mathiam Lis & Consortem eius...\n"
            "H. Iacobus Dubayczyk ex instantia Infidelis Pinches contumax o zł 28...\n"
            "Inter H. Ioannem Biegay ct. H. Simonem Krągowski [Krąg?] & Paulum Ziomeczek [Ziomek?].\n"
            "W sprawie o spasienie pszenicy y owsa przez bydło... Sąd nakazuie oddać po dwie kopy żyta y pszenicy...\n"
            "Testimonium ex parte Kiszczyna [Ryszczyna?].\n"
            "H. Regina H. Thomae Banakowa [Baniakowa?]... zeznała: kiedy szłam do kościoła... Kuklina..."
        ),
        "uwagi": "Paginacja 24.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 55,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 24v",
        "data_rok": "1689",
        "data_szczegolowa": "6 VII 1689",
        "kategoria": "Kontumacja Kukliny z instancji Kiszczyny; kwitacja Tomasza Wójcika dla brata Jana Nowaczka oraz wzajemna kwitacja Jana Nowaczka dla Tomasza Wójcika z działu po śp. Katarzynie Kobyłowej",
        "osoby_i_podmioty": "Jakubowa Kuklina; Kiszczyna [Ryszczyna?]; Tomasz Wójcik; Jan Nowaczek (brat Tomasza); Katarzyna Kobyłowa [Kobylska?] (zm., matka); Szymon Kosiński",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Kontumacja Matyaszowej Kukliny z instancji Kiszczyny. 2) Wzajemne kwitacje urzędowe między braćmi Tomaszem Wójcikiem i Janem Nowaczkiem: Tomasz Wójcik kwituje brata Jana Nowaczka z domu i części spadku po zmarłej matce Katarzynie Kobyłowej (przy świadku Szymonie Kosińskim), a Jan Nowaczek zwalnia Tomasza z pretensji do roli i chałupki.",
        "transkrypcja": (
            "H. Kuklina ex instantia Kiszczyna contumax...\n"
            "H. Thomas Wójcik H. Ioannem Nowaczek quietat.\n"
            "Do Urzędu SS. oblicznie przyszedłszy uczciwy Tomasz Wójcik... bratu swoiemu przyrodniemu Janowi Nowaczkowi... z domu y spadku po nieboszczce matce Katarzynie Kobyłowey [Kobylskiej?]... kwituie...\n"
            "H. Ioannes Nowaczek H. Thomam Wójcik quietat..."
        ),
        "uwagi": "Wzajemna ugoda spadkowa przyrodnich braci Tomasza Wójcika i Jana Nowaczka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 56,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 25r (pag. 25)",
        "data_rok": "1689",
        "data_szczegolowa": "6–13 VII 1689 (Feria Quarta post Festum Visitationis BMV)",
        "kategoria": "Kwitacja Jakuba Nowaczka dla brata Jana Nowaczka; kontumacje Andrzeja Nolaka i Zofii Woszczapyńskiej; sprawa Agnieszki Pawłowej Łyżkowej z Marcinem Piekłą; sprawa Maryny Jakubowej Wardężowej z Wojciechem Wardęgą",
        "osoby_i_podmioty": "Jakub Nowaczek; Jan Nowaczek; Katarzyna Kobyłowa (zm., matka); Andrzej Nolak; Stanisław Partyka; Zofia Woszczapyńska [Woszczyńska?]; Agnieszka Pawłowa Łyżkowa; Marcin Piekła; Maryna Jakubowa Wardężowa; Wojciech Wardęga",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Trzeci brat, Jakub Nowaczek, kwituje urzędowo Jana Nowaczka z domu i spadku po matce Katarzynie Kobyłowej. 2) Kontumacja Andrzeja Nolaka z instancji Stanisława Partyki oraz Zofii Woszczapyńskiej. 3) Sesja po Nawiedzeniu NMP (6/13 VII 1689 r.): sprawa Agnieszki żony Pawła Łyżki przeciw Marcinowi Piekłe o spasienie żyta i potłuczenie płotu. 4) Sprawa Maryny żony Jakuba Wardęgi przeciw Wojciechowi Wardędze o dylację i zeznanie (ciąg dalszy na fol. 25v).",
        "transkrypcja": (
            "H. Iacobus Nowaczek quietat Ioannem Nowaczek Fratrem suum.\n"
            "Do Urzędu SS. oblicznie stanąwszy uczciwy Jakub Nowaczek syn niegdyś Katarzyny Kobyłowey... brata swego Jana Nowaczka kwituie...\n"
            "H. Andreas Nolak ex instantia H. Stanislai Partyka contumax...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Festum Visitationis B. V. Mariae p[ro]x[ima] 1689 [6/13 VII 1689].\n"
            "Inter H. Agnetem H. Pauli Łyżka Consortem ct. H. Martinum Piekła.\n"
            "W sprawie o spasienie żyta... y połamanego płotu...\n"
            "Inter H. Marynam H. Iacobi Wardęga Consortem ct. H. Albertum Wardęga..."
        ),
        "uwagi": "Paginacja 25.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 57,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 25v",
        "data_rok": "1689",
        "data_szczegolowa": "11 lub 18 VII 1689 (Feria Secunda ante Festum S. Margarithae)",
        "kategoria": "Dokończenie sprawy Wardęgów (10 zł); zeznanie Anny Szymonowej Skrzypkowej na rzecz Jakuba Wardęgi; sprawa Szymona Turka z Agnieszką Jurkówną o dział po matce",
        "osoby_i_podmioty": "Maryna Wardężowa; Wojciech Wardęga; Anna Szymonowa Skrzypkowa (świadek); Jakub Wardęga; Szymon Turek; Agnieszka Jurkówna (żona Szymona); Katarzyna Jurkówna; Stanisław Taraszek",
        "kwoty_podatki": "10 zł",
        "opis_pozycji": "1) Zakończenie sprawy Maryny Wardężowej z Wojciechem Wardęgą (10 zł zapłaty). 2) Sesja przed św. Małgorzatą (11 lub 18 VII 1689 r.): zeznanie Anny żony Szymona Skrzypka na rzecz Jakuba Wardęgi o obeldze słownej ze strony Maryny Wardężowej. 3) Sprawa Szymona Turka z żoną Agnieszką Jurkówną przeciw Stanisławowi Taraszkowi o podział majątku po matce.",
        "transkrypcja": (
            "[ciąg dalszy sprawy Wardęgów]: ...złotych 10...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda ante Festum S. Margarithae Virginis et Martiris 1689 [11/18 VII 1689].\n"
            "Testimonium ex parte H. Iacobi Wardęga.\n"
            "H. Anna Consors Simonis Skrzypek sub iuramento recognouit...\n"
            "Inter Simonem Turek et Agnetem Jurkówna Coniuges ct. Stanislaum Taraszek...\n"
            "W sprawie o dział... po matce..."
        ),
        "uwagi": "Proces majątkowy rodziny Turków i Taraszków.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 58,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 26r (pag. 26)",
        "data_rok": "1689",
        "data_szczegolowa": "11–18 VII 1689",
        "kategoria": "Dekret sukcesorów Lionika (Maryna Lionikowa i Wojciech Wawrzek); proces Maryny przeciw Jakubowi Lisowi i Łukaszowi Feleyowi o pobicie w łaźni; manifestacja Macieja Kępy przeciw Adamowi Pezykowi",
        "osoby_i_podmioty": "Maryna Lionikowa [Liorikowa?]; Wojciech Wawrzek [Wawrzko?]; Marcin Lionik; Tomasz Lionik; Maryna (aktorka); Jakub Lis; Łukasz Feley [Feleyczyk?]; Maciej Kępa; Adam Pezyk",
        "kwoty_podatki": "12 zł (spadek Lioników); 8 gr i zwrot kosztów",
        "opis_pozycji": "1) Wyrok w sprawie sukcesorów Lionika (Maryna Lionikowa przeciw Wojciechowi Wawrzkowi i Marcinowi Lionikowi) o spadek 12 zł po śp. Tomaszu Lioniku. 2) Wyrok w sprawie Maryny przeciw Jakubowi Lisowi i jego wspólnikowi Łukaszowi Feleyowi o pobicie i poszarpanie w łaźni (nakaz przysięgi oczyszczającej i zwrotu 8 gr kosztów). 3) Manifestacja Macieja Kępy przeciw Adamowi Pezykowi o niestawiennictwo w terminie.",
        "transkrypcja": (
            "Inter H. Marynam Lionikowa [Liorikowa?] ct. H. Albertum Wawrzek [Wawrzko?] & Martinum Lionik Successores olim Thomae Lionik.\n"
            "W sprawie między aktorką a pozwanymi o dom y dział... złotych 12...\n"
            "Inter H. Marynam ct. Iacobum Lis Prolocutorem eius & Lucam Feley.\n"
            "Skarżyła się aktorka na pozwanego iż iey podarty szaty w łaźni... Sąd nakazuie przysięgę y gr 8...\n"
            "H. Mathias Kępa ct. Adamum Pezyk Manifestatio..."
        ),
        "uwagi": "Paginacja 26; na skanie #59 znajduje się dublet fotograficzny tej samej karty.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 59,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 26r (dublet fotograficzny skanu #58)",
        "data_rok": "1689",
        "data_szczegolowa": "11–18 VII 1689",
        "kategoria": "Dublet mikrofilmowy karty fol. 26r: Dekret Lioników, sprawa Maryny z Jakubem Lisem i manifestacja Macieja Kępy",
        "osoby_i_podmioty": "Maryna Lionikowa; Wojciech Wawrzek; Marcin Lionik; Jakub Lis; Łukasz Feley; Maciej Kępa; Adam Pezyk",
        "kwoty_podatki": "12 zł; 8 gr",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 26r co skan #58 (dublet techniczny mikrofilmu nr 110406).",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 26r — treść identyczna ze skanem #58]:\n"
            "Inter H. Marynam Lionikowa ct. H. Albertum Wawrzek & Martinum Lionik... Inter H. Marynam ct. Iacobum Lis... H. Mathias Kępa ct. Adamum Pezyk Manifestatio."
        ),
        "uwagi": "Klatka podwójna (dublet mikrofilmu) powtarzająca skan #58.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 60,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 26v",
        "data_rok": "1689",
        "data_szczegolowa": "15 lub 22 VII 1689 (Feria Sexta ipso die Festi Stae Mariae Magdalenae)",
        "kategoria": "Śledztwo o zgubienie pieniędzy przez Jana Sado w drodze z Budzynia (zeznania Krzysztofa Sado, Stanisława Skubika i samego Jana Sado o kradzieży i czarach); sprawa Tomasza Bębika z Andrzejem Pankiem (zeznanie Żydówki Aftyki)",
        "osoby_i_podmioty": "Jan Sado (poszkodowany z Budzynia); Krzysztof Sado (świadek z Budzynia); Stanisław Skubik (świadek); Skońkowski [Skowroński?]; Tomasz Bębik; Andrzej Panek; Aftyka (żydówka, świadek); Błażej",
        "kwoty_podatki": "zgubione pieniądze w drodze z Budzynia",
        "opis_pozycji": "Sesja w dzień św. Marii Magdaleny (22 VII 1689 r.): 1) Relacja o zgubieniu pieniędzy z drogi przez Jana Sado: zeznania Krzysztofa Sado z Budzynia, Stanisława Skubika oraz relacja urzędowa samego Jana Sado o poszukiwaniach u kramarek w mieście i podejrzeniach w Budzyniu. 2) Sprawa Tomasza Bębika przeciw Andrzejowi Pankowi o 10 zł szkody w stajni oraz zeznanie Żydówki Aftyki o awanturze Panka i zabraniu siekiery.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta ipso Festo Sanctae Mariae Magdalenae 1689 [22 VII 1689].\n"
            "Relacya strony zgubionych pieniędzy H. Ioannis Sado z drogi.\n"
            "Pracowity Krzysztof Sado z Budzynia... zeznał...\n"
            "Pracowity Stanisław Skubik zeznał...\n"
            "Jan Sado y sam oblicznie relacyą uczynił...\n"
            "Inter H. Thomam Bębik ct. H. Andream Panek.\n"
            "Testimonium ex parte Bębik con[tra] Andream Panek.\n"
            "Niewierna Żydówka Żona Aftyka zeznała..."
        ),
        "uwagi": "Ciekawe śledztwo kryminalne w sprawie zgubionych pieniędzy w Budzyniu i na targu w Kraśniku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 61,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 27r (pag. 27)",
        "data_rok": "1689",
        "data_szczegolowa": "22 VII 1689",
        "kategoria": "Sprawy: Andrzej Panek z Tomaszem Bębikiem i Mikołajem Kępką (12 zł); Maciej Kępka z Adamem Pezykiem; Jan Smok z Tomaszem Karpińskim; Maryna Łyżkowa z Wojciechem Wardęgą; obdukcja ran Szymona Paszyki",
        "osoby_i_podmioty": "Andrzej Panek; Tomasz Bębik; Mikołaj Kępka; Maciej Kępka [Kępa?]; Adam Pezyk; Jan Smok [Smoczek?]; Tomasz Karpiński [Karpbrat?]; Maryna (żona Marcina Łyżki/Szerybrata?); Wojciech Wardęga; Szymon Paszyka (syn śp. Tomasza Paszyki); Paweł Słomkowski (ławnik); Stanisław Skurzkiewicz (ławnik); Kacper Stanisławów [Kasperek?]",
        "kwoty_podatki": "12 zł (zapis w sprawie Panka)",
        "opis_pozycji": "1) Sprawa Andrzeja Panka przeciw Tomaszowi Bębikowi i Mikołajowi Kępce o ugodę i 12 zł. 2) Sprawa Macieja Kępki przeciw Adamowi Pezykowi o zagrodę ojcowską. 3) Sprawa Jana Smoka przeciw Tomaszowi Karpińskiemu o 1 zł długu. 4) Sprawa Maryny wdowy po Marcinie Szerybracie przeciw Wojciechowi Wardędze o zaoranie kapusty. 5) Obdukcja ran Szymona Paszyki (syna śp. Tomasza Paszyki) dokonana przez ławników Pawła Słomkowskiego i Stanisława Skurzkiewicza: pobity przez Kacpra Stanisławowa (rany na plecach, barku i ręce).",
        "transkrypcja": (
            "Inter Andream Panek ct. H. Thomam Bębik & Nicolaum Kępka...\n"
            "Inter H. Mathiam Kępka ct. H. Adamum Pezyk...\n"
            "Inter H. Ioannem Smok ct. H. Thomam Karpiński [Karpbrat?]...\n"
            "Inter H. Marynam olim Martini Szerybrat Consortem ct. H. Albertum Wardęga...\n"
            "Obductio Vulnerum H. Simonis Paszyka.\n"
            "Do Urzędu SS. Szymon Paszyka niegdyś Tomasza Paszyki syn... pokazał rany... Paweł Słomkowski, Stanisław Skurzkiewicz przysięgli... widzieli... Kacper Stanisławów..."
        ),
        "uwagi": "Paginacja 27.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 62,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 27v",
        "data_rok": "1689",
        "data_szczegolowa": "27 VII 1689 (Feria Quarta in crastino Festi S. Annae Matris)",
        "kategoria": "Sprawy: Maciej Kępka z Adamem Pezykiem; Krakowiak z Dubayczykiem; Tomasz Bębik z Andrzejem Pankiem i Wojciechem Skrypkiem; Wojciech Wardęga z Jakubem Wardęgą",
        "osoby_i_podmioty": "Maciej Kępka; Adam Pezyk; Krakowiak; Dubayczyk; Tomasz Bębik; Andrzej Panek; Wojciech Skrypek [Skrzypek?]; Wojciech Wróbel [Wróblewski?]; Wojciech Wardęga; Jakub Wardęga",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 27 VII 1689 r. (nazajutrz po św. Annie): 1) Sprawa Macieja Kępki przeciw Adamowi Pezykowi o zniewagę i pobicie. 2) Sprawa Krakowiaka przeciw Dubayczykowi o wydanie krów. 3) Sprawa Tomasza Bębika przeciw Andrzejowi Pankowi (nakaz okazania świadectwa). 4) Sprawa Tomasza Bębika przeciw Wojciechowi Skrypkowi i Wojciechowi Wróblowi o szkodę i świadectwo. 5) Sprawa Wojciecha Wardęgi przeciw Jakubowi Wardędze i jego żonie o zniewagę publiczną.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta in crastino Festi S. Annae Matris A. D. 1689 [27 VII 1689].\n"
            "Inter H. Mathiam Kępka Actorem ct. H. Adamum Pezyk...\n"
            "Inter H. Krakowiak ct. H. Dubayczyk...\n"
            "Inter H. Thomam Bębik Actorem ct. H. Andream Panek...\n"
            "Inter eundem Actorem ct. Albertum Skrypek [Skrzypek?] & Albertum Wróbel...\n"
            "Inter H. Albertum Wardęga ct. Iacobum Wardęga & Consortem eius..."
        ),
        "uwagi": "Sesja z 27 VII 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 63,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 28r (pag. 28)",
        "data_rok": "1689",
        "data_szczegolowa": "27 VII 1689",
        "kategoria": "Sprawa Pawła Chrzanowskiego ze Stanisławem Łazowskim; sprawa Wojciecha Wawrzka z Marcinem Lionikiem; inkwizycja Wojciecha Wardęgi na rzecz Marcina Rymarczyka o bójkę z Żydem Rubinkiem o jęczmień",
        "osoby_i_podmioty": "Paweł Chrzanowski (szlachcic); Stanisław Łazowski [Łazuk?]; Wojciech Wawrzko [Wawrzek?]; Marcin Lionik; Wojciech Wardęga (świadek); Marcin Rymarczyk; Rubinek (żyd kraśnicki)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa Pawła Chrzanowskiego przeciw Stanisławowi Łazowskiemu o zastawoną rzecz (nakaz zwrotu). 2) Sprawa Wojciecha Wawrzka przeciw Marcinowi Lionikowi o łąkę i siano. 3) Zeznanie Wojciecha Wardęgi na rzecz Marcina Rymarczyka o bójce z Żydem Rubinkiem o niekupiony jęczmień przed domem Rymarczyka (Żyd wyrwał kij i ranił Rymarczyka).",
        "transkrypcja": (
            "Inter Paulum Chrzanowski Actorem ct. Stanislaum Łazowski...\n"
            "Inter H. Albertum Wawrzko Actorem ct. H. Martinum Lionik...\n"
            "Testimonium ex parte H. Martini Rymarczyk.\n"
            "H. Albertus Wardęga ad actum... Martini Rymarczyk sub iuramento recognouit: W niedzielę tydzień... z Rymarczykiem o jęczmień... przyszedł Rubinek Żyd Kraśnicki... skoczył do Rymarczyka..."
        ),
        "uwagi": "Paginacja 28; na skanie #64 znajduje się dublet fotograficzny tej samej karty.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 64,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 28r (dublet fotograficzny skanu #63)",
        "data_rok": "1689",
        "data_szczegolowa": "27 VII 1689",
        "kategoria": "Dublet mikrofilmowy karty fol. 28r: Sprawa Chrzanowskiego z Łazowskim oraz zeznanie o bójce Rymarczyka z Żydem Rubinkiem",
        "osoby_i_podmioty": "Paweł Chrzanowski; Stanisław Łazowski; Wojciech Wawrzko; Marcin Lionik; Wojciech Wardęga; Marcin Rymarczyk; Rubinek",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 28r co skan #63 (dublet techniczny mikrofilmu nr 110406).",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 28r — treść identyczna ze skanem #63]:\n"
            "Inter Paulum Chrzanowski ct. Stanislaum Łazowski... Inter Albertum Wawrzko ct. Martinum Lionik... Testimonium ex parte Martini Rymarczyk (Rubinek Żyd)."
        ),
        "uwagi": "Klatka podwójna (dublet mikrofilmu) powtarzająca skan #63.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 65,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 28v",
        "data_rok": "1689",
        "data_szczegolowa": "27–29 VII 1689 (Feria Sexta post Festum S. Annae)",
        "kategoria": "Dekret przeciw Tomaszowi Dudkowi z instancji Cioska; sprawa Wojciecha Bernatowicza rektora szkoły przeciw Śmigłowej o 13 zł z dzwonnego; pozew gromady wsi Stróży przeciw mieszkańcom Kraśnika o szkodę; sprawa Tomasza Witobka z Wojciechem Grymkiem i Jakubem Wróblem",
        "osoby_i_podmioty": "Tomasz Dudek; Ciosek [Czyżek?]; Wojciech Bernatowicz (rektor szkoły kraśnickiej); Śmigłowa [Śmiłowa?]; Jan Badzik (ze wsi Stróży); Jan Knycal [Knycak?]; Biegaj; Stempak; Feley; Stanisław Decyk; Jakub Bębik; Michał Szokomski; Tomasz Witobek; Wojciech Grymek; Jakub Wróbel; Andrzej Panek",
        "kwoty_podatki": "13 zł (zapis rektora szkoły za dzwonne)",
        "opis_pozycji": "1) Kontumacja Tomasza Dudka z instancji Cioska. 2) Sesja z 29 VII 1689 r. (piątek po św. Annie): sprawa Wojciecha Bernatowicza rektora szkoły kraśnickiej przeciw Śmigłowej o 13 zł należności za dzwonne i posługę kościelną. 3) Zbiorowy proces Jana Badzika ze wsi Stróży przeciw mieszczanom kraśnickim (Biegaj, Stempak, Feley, Stanisław Decyk, Jakub Bębik, Michał Szokomski) o szkody w zbożu. 4) Sprawa Tomasza Witobka przeciw Wojciechowi Grymkowi i Jakubowi Wróblowi (nakaz przysięgi). 5) Sprawa Tomasza Bębika przeciw Andrzejowi Pankowi.",
        "transkrypcja": (
            "Decretum con[tra] H. Thomam Dudek ex instantia Ciosek [Czyżek?]...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Festum S. Annae Matris 1689 [29 VII 1689].\n"
            "Inter H. Albertum Bernatowicz Rectorem Scholae Popkovien[sis?] ct. H. Śmigłowa [Śmiłowa?].\n"
            "Skarżył się aktor na pozwaną iż zięć iey Franciszek... o zł 13 za dzwonienie...\n"
            "Inter H. Ioannem Badzik Włodarza de Stróża ct. HH. Ioannem Knycal, Biegay, Stempak, Feley, Stanislaum Decyk, Iacobum Bębik, Michaelem Szokomski...\n"
            "Inter H. Thomam Witobek ct. Albertum Grymek & Iacobum Wróbel...\n"
            "Inter Thomam Bębik ct. Andream Panek..."
        ),
        "uwagi": "Ważna wzmianka o rektorze szkoły Wojciechu Bernatowiczu i włodarzu ze Stróży Janie Badziku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 66,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 29r (pag. 29)",
        "data_rok": "1689",
        "data_szczegolowa": "29 VII – 1 VIII 1689 (Feria Secunda ipso die Festi S. Petri ad Vincula)",
        "kategoria": "Zeznania na rzecz Wojciecha i Jakuba Wardęgów (Jan Radka, Grzegorz Bębik); obdukcja ran Mateusza Siwca pobitego przez Jana Koszyka z Budzynia; wizja pobicia Macieja Lotta",
        "osoby_i_podmioty": "Jan Radka [Rączka?] (świadek); Wojciech Wardęga; Grzegorz Bębik (świadek); Jakub Wardęga; Mateusz Siwiec; Jan Koszyk [Kozioł?] (z Budzynia); Adam Paszkowicz [Adam Łakowski?]; Maciej Lotta [Lott?] alias Koszyk; Paweł Słomkowski (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie sprawy Tomasza Bębika z Andrzejem Pankiem. 2) Zeznanie Jana Radki na rzecz Wojciecha Wardęgi oraz Grzegorza Bębika na rzecz Jakuba Wardęgi. 3) Sesja z 1 VIII 1689 r. (św. Piotra w Okowach): obdukcja ran Mateusza Siwca mieszczanina kraśnickiego pobitego przez pracowitego Jana Koszyka z Budzynia (rany na głowie, ręce i szarpanie za czuprynę). 4) Wizja w domu Macieja Lotta alias Koszyka pobitego przez zięcia (deputowany ławnik Paweł Słomkowski): rany na ramieniu, boku i plecach.",
        "transkrypcja": (
            "[ciąg dalszy sprawy Bębik vs Panek]: ...oddać...\n"
            "Testimonium ex parte Alberti Wardęga: H. Ioannes Radka [Rączka?] recognouit...\n"
            "Testimonium ex parte Iacobi Wardęga: H. Gregorius Bębik recognouit...\n"
            "Actum Crasnicii coram Iudicio Aduocatali Feria Secunda ipso die Festi S. Petri in Vinculis 1689 [1 VIII 1689].\n"
            "Obductio Vulnerum H. Mathiae Siwiec Anteurbani Crasnicen[sis] a Laborioso Ioanne Koszyk [Kozioł?] de Budzyń illatorum.\n"
            "Visio domi una cu[m] Obductione Vulnerum H. Koszyk (Mathias Lotta als Koszyk)... Paweł Słomkowski deputowany..."
        ),
        "uwagi": "Paginacja 29.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 67,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 29v",
        "data_rok": "1689",
        "data_szczegolowa": "12 VIII 1689 (Feria Sexta ante Festum Assumptionis BMV)",
        "kategoria": "Sprawa Elżbiety Bartłomiejowej Łyskówny ze wsi Batorza przeciw Żydowi Szmulowi Lejbowiczowi; niedokończony nagłówek testamentu Stanisława Błaucza",
        "osoby_i_podmioty": "Elżbieta Bartłomiejowa Łyskówna (ze wsi Batorza); Bartłomiej Łyska (zm., mąż); Szmul Lejbowicz [Sanderowicz?] (żyd kraśnicki); Stanisław Błaucz [Bławicz?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie wizji Macieja Lotta. 2) Sesja z 12 VIII 1689 r. (piątek przed Wniebowzięciem NMP): sprawa pracowitej Elżbiety wdowy po śp. Bartłomieju Łysce ze wsi Batorza przeciw Niewiernemu Szmulowi Lejbowiczowi żydowi kraśnickiemu (dylacja i kontumacja pozwanego). 3) Na dole karty wpisany nagłówek 'Testamentum seu Ultima Voluntas H. Stanislai Błaucz [Bławicz?]' bez dalszego tekstu (reszta strony pusta).",
        "transkrypcja": (
            "[ciąg dalszy wizji Macieja Lotta]: ...mąż iego...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Iurato Feria Sexta ante Festum Assumptionis B. V. Mariae 1689 [12 VIII 1689].\n"
            "Do Urzędu SS. Pracowita Elżbieta Pracowitego niegdyś Bartłomieja Łyski ze wsi Batorza pozostała wdowa... przeciwko Niewiernemu Szmulowi Lejbowiczowi [Sanderowiczowi?] Żydowi Kraśnickiemu...\n"
            "Testamentum seu Ultima Voluntas H. Stanislai Błaucz [Bławicz?]."
        ),
        "uwagi": "Niewypełniony nagłówek testamentu na dole karty fol. 29v.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 68,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 30r (pag. 30)",
        "data_rok": "1689",
        "data_szczegolowa": "26 VIII – 5 IX 1689",
        "kategoria": "Sprawa Żyda Erszka Lejbowicza przeciw Szlachcicowi Taborowi z Radomyśla o kradzież konia; manifestacja Żyda Abla przeciw Stanisławowi Baranowskiemu; obdukcja ran młodej Maryny Pietruszki",
        "osoby_i_podmioty": "Erszko Lejbowicz [Herszko?] (żyd); Tabor (szlachcic z Radomyśla); Abel (żyd); Stanisław Baranowski; Maryna Pietruszka (panna); Piotr (ławnik); Stanisław Solecki (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja z 26 VIII 1689 r. (piątek po św. Bartłomieju): proces Niewiernego Erszka Lejbowicza przeciw szlachcicowi Taborowi z miasteczka Radomyśla o kradzież koni z pastwiska i zatrzymanie dwóch złotych w karczmie (nakaz przysięgi oczyszczającej). 2) Manifestacja Żyda Abla przeciw Stanisławowi Baranowskiemu o bezprawne zatrzymanie. 3) Sesja z 5 IX 1689 r. (poniedziałek przed Narodzeniem NMP): obdukcja ran pobitej panny Maryny Pietruszki przez delegowanych ławników (Piotra i Stanisława Soleckiego): guzy na głowie, ręce sine, potłuczenia z winy Bartłomieja Biedronia.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Festum S. Bartholomaei Ap[osto]li 1689 [26 VIII 1689].\n"
            "Inter Infidum Erszko Lejbowicz [Herszko?] ct. Nobilem Tabor de Oppido Radomyśl Inculpat[um].\n"
            "W sprawie między Niewiernym Erszkiem Lejbowiczem aktorem a szlachetnym Taborem z Radomyśla... o pokradzenie koni...\n"
            "Coram Manifestatione Infidelis Iudaei Abel ct. Stanislaum Baranowski...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda ante Festum Natiuitatis B. V. Mariae 1689 [5 IX 1689].\n"
            "Obductio Vulnerum Puellae Marynae Pietruszka.\n"
            "... Stanislaus Solecki Scabinus... widzieli rany na głowie... dała winę Bartłomiejowi..."
        ),
        "uwagi": "Paginacja 30; ciekawy proces między Żydem kraśnickim a szlachcicem z Radomyśla.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 69,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 30v",
        "data_rok": "1689",
        "data_szczegolowa": "12–16 IX 1689 (ante et post Festum Exaltationis S. Crucis)",
        "kategoria": "Kontumacje z instancji Żyda Wydora; sprawa szlachcica Pawła Morawskiego z żoną Katarzyną Dudekówną przeciw Zuzannie Słowikowej; sprawa Jakuba Rymarczykowicza z Marcinem Szymanowczykiem o 24 zł",
        "osoby_i_podmioty": "Wojciech Nogaj; Wydor (żyd); Wawrzyniec Skubisz; Mateusz Wolak; Sebastian Maziarzyk; Paweł Morawski (szlachcic); Katarzyna Dudekówna (żona Pawła Morawskiego); Zuzanna Słowikowa; Jakub Rymarczykowicz (z Budzynia?); Marcin Szymanowczyk; Wawrzyniec Rymarczyk",
        "kwoty_podatki": "3 zł (Maziarzyk); 24 zł (Rymarczykowicz)",
        "opis_pozycji": "1) Sesja z 12 IX 1689 r. (przed Podwyższeniem Krzyża Św.): kontumacje Wojciecha Nogaja, Wawrzyńca Skubisza, Mateusza Wolaka i Sebastiana Maziarzyka (o 3 zł) z instancji Żyda Wydora. 2) Manifestacja szlachcica Pawła Morawskiego wraz z żoną Katarzyną Dudekówną przeciw Zuzannie Słowikowej o zniewagę słowną i kradzież w domu. 3) Sesja z 16 IX 1689 r. (po Podwyższeniu Krzyża Św.): początek procesu Jakuba Rymarczykowicza z Budzynia przeciw Marcinowi Szymanowczykowi o 24 zł długu po Wawrzyńcu Rymarczyku (dokończenie na fol. 31r).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Exposito Bannito Feria Secunda ante Festum Exaltationis Sanctae Crucis 1689 [12 IX 1689].\n"
            "H. Albertus Nogay ex instantia Infidelis Wydor contumax...\n"
            "H. Laurentius Skubisz ex instantia eiusdem contumax...\n"
            "H. Mathaeus Wolak contumax...\n"
            "H. Sebastianus Maziarzyk ex instantia eiusdem o zł 3...\n"
            "Ingenuus Paulus Morawski cu[m] Catharina Dudekówna Consorte sua...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Festum Exaltationis Sanctae Crucis 1689 [16 IX 1689].\n"
            "Inter H. Iacobum Rymarczykowicz Oppidanum Urzędoviensem [?] ct. H. Martinum Szymanowczyk Anteurbanum Crasnicen[sem].\n"
            "W sprawie o zł 24 po Wawrzyńcu Rymarczyku..."
        ),
        "uwagi": "Wpis szlachcica Pawła Morawskiego i jego żony Katarzyny Dudekówny.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 70,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 31r (pag. 31)",
        "data_rok": "1689",
        "data_szczegolowa": "16–19 IX 1689 (Feria Secunda ante Festum S. Matthaei)",
        "kategoria": "Dekret Jakuba Rymarczykowicza z Marcinem Szymanowczykiem (24 zł); sprawa Weroniki z Zuzanną; przysięga oczyszczająca Andrzeja Łożeńskiego z Weroniką; kontumacje Macieja i Nogaja z instancji Wydora",
        "osoby_i_podmioty": "Jakub Rymarczykowicz; Marcin Szymanowczyk; Weronika; Zuzanna [Zuzikowa?]; Andrzej Łożeński; Regina Łożeńska; Andrzej Maciej [Małysz?]; Wydor (żyd); Wojciech Nogaj",
        "kwoty_podatki": "24 zł; 2 grzywny kary; 2 zł (kontumacja)",
        "opis_pozycji": "1) Wyrok w sprawie Jakuba Rymarczykowicza przeciw Marcinowi Szymanowczykowi: nakaz przysięgi i zapłaty 24 zł. 2) Sprawa Weroniki przeciw Zuzannie o dług za chleb i dylację. 3) Sesja z 19 IX 1689 r. (przed św. Mateuszem): wykonanie dekretu — Andrzej Łożeński z żoną Reginą stają do przysięgi przeciw Weronice, sąd karze stronę winną 2 grzywnami. 4) Kontumacje Andrzeja Macieja (o 2 zł) i Wojciecha Nogaja z instancji Żyda Wydora.",
        "transkrypcja": (
            "[ciąg dalszy dekretu Rymarczykowicza]: ...Sąd nakazuie aby dał zł 24...\n"
            "Inter H. Weronika ct. H. Zuzanna [Zuzikowa?]...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda ante Festum S. Matthaei Ap[osto]li et Euangelistae 1689 [19 IX 1689].\n"
            "Inter H. Łożeński ct. Weronika.\n"
            "... Regina Łożeńska z mężem Andrzejem wykonała przysięgę... kara 2 grzywien...\n"
            "H. Andreas Maciej [Małysz?] ex instantia Infidelis Wydor contumax o zł 2...\n"
            "H. Albertus Nogay ex instantia eiusdem contumax..."
        ),
        "uwagi": "Paginacja 31.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 71,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 31v",
        "data_rok": "1689",
        "data_szczegolowa": "26–29 IX 1689 (Transl. S. Stanislai – S. Michaelis)",
        "kategoria": "Kontumacja Dubayczykowej z synem Jakubem z instancji Żyda Jakuba Koptoma (30 zł); protestacja Żyda Abla przeciw Szymonowi Sroce; sprawa Stanisława Deraka o pobicie; sprawa Adama Pezyka z Zofią Kępianką",
        "osoby_i_podmioty": "Dubayczykowa; Jakub Dubayczyk (syn); Jakub Koptom (żyd); Abel (żyd); Szymon Sroka [Szczepanowicz?]; Stanisław Derak [Dera?]; Adam Pezyk; Zofia Kępianka (córka Macieja Kępy); Sebastian Turek [Kudyk?]",
        "kwoty_podatki": "30 zł 15 gr (zapis Koptoma)",
        "opis_pozycji": "1) Kontumacja Dubayczykowej wraz z synem Jakubem z instancji Żyda Jakuba Koptoma o 30 zł 15 gr długu. 2) Sesja w dzień Przeniesienia św. Stanisława (26 IX 1689 r.): protestacja Żyda Abla przeciw Szymonowi Sroce o obelgi i zaczepki. 3) Sprawa Stanisława Deraka przeciw sąsiadowi o pobicie i szkodę na jarmarku. 4) Sesja w dzień św. Michała Archanioła (29 IX 1689 r.): sprawa Adama Pezyka przeciw Zofii Kępiance córce Macieja Kępy (wzmianka o Sebastianie Turku) o obelgę słowną.",
        "transkrypcja": (
            "H. Dubayczykowa cum Iacobo Filio ex instantia Infidelis Iacobi Koptom contumax o zł 30 gr 15...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda pro die Festi Translationis S. Stanislai Ep[iscop]i 1689 [26 IX 1689].\n"
            "Infidelis Abel ct. Simonem Sroka [Szczepanowicz?]...\n"
            "Inter H. Stanislaum Derak [Dera?] & Consortem eius...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta in die Festi S. Michaelis Archangeli 1689 [29 IX 1689].\n"
            "Inter H. Adamum Pezyk Actorem ct. H. Zophiam Mathiae Kępa Filiam Consortem H. Sebastiani Turek..."
        ),
        "uwagi": "Wpisy z przełomu września 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 72,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 32r (pag. 32)",
        "data_rok": "1689",
        "data_szczegolowa": "30 IX 1689 (Feria Sexta post Festum S. Michaelis)",
        "kategoria": "Sprawa Szymona Madeyka z Adamem Złotnikiem; inkwizycja z instancji Pezyka przeciw Kępie (Zofia Młynarczykowska, Jadwiga Buteżyna, Tomasz Szymański); sprawa ławnika Pawła Słomkowskiego z Mateuszem Lisiem",
        "osoby_i_podmioty": "Szymon Madeyek [Madeyczyk?]; Adam Złotnik [Zieleński?]; Zofia Młynarczykowska (ze wsi Kłodnicy?, świadek); Jadwiga Buteżyna [Batczyna?] (świadek); Tomasz Szymański (świadek); Pezyk; Kępa; Paweł Słomkowski (senior ławników); Mateusz Lis",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa Szymona Madeyka przeciw Adamowi Złotnikowi o dylację. 2) Sesja z 30 IX 1689 r. (piątek po św. Michale): zeznania świadków w sporze Pezyka z Kępą — 1. Zofia Młynarczykowska (o kłótni w sklepie i przed drzwiami), 2. Jadwiga Buteżyna (o słowach rzucanych w niedzielę), 3. Tomasz Szymański. 3) Sprawa seniora ławników Pawła Słomkowskiego przeciw Mateuszowi Lisiowi o wypasienie potrawu na łące Zwodowskiey [?].",
        "transkrypcja": (
            "Inter H. Simonem Madeyek [Madeyczyk?] ct. H. Adamum Złotnik...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Festum S. Michaelis Archangeli 1689 [30 IX 1689].\n"
            "Testimonium ex parte Pezyk con[tra] Kępa.\n"
            "1. H. Zophia Młynarczykowska de Villa Kłodnica... recognouit...\n"
            "2. H. Hedvigis Buteżyna [Batczyna?] recognouit...\n"
            "3. H. Thomas Szymański recognouit...\n"
            "Inter F. Paulum Słomkowski Scabinum Seniorem ct. H. Mathiam Lis...\n"
            "W sprawie o wypasienie potrawu na łące..."
        ),
        "uwagi": "Paginacja 32.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 73,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 32v",
        "data_rok": "1689",
        "data_szczegolowa": "3 X 1689 (Feria Secunda in die Festi S. Francisci)",
        "kategoria": "Kontumacje Adama Złotnika i Łukasza Feleya; protestacje Żyda Abla i Żyda Lewka o pobicie przez Sebastiana Dudkowicza; obdukcja Sebastyana Dudkowicza pobitego przez Żyda Lewka w gospodzie",
        "osoby_i_podmioty": "Adam Złotnik; Szymon Madeyek; Łukasz Feley; Zofia Kuszczyna; Abel (żyd); Stanisław Półchłopek; Lewek (żyd); Sebastian Dudkowicz [Dudek?] (szewc)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Kontumacje Adama Złotnika (z instancji Szymona Madeyka) i Łukasza Feleya (z instancji Zofii Kuszczyny). 2) Sesja w dzień św. Franciszka (3/4 X 1689 r.): protestacja Żyda Abla przeciw Stanisławowi Półchłopkowi o pobicie na ulicy oraz protestacja Żyda Lewka przeciw Sebastianowi Dudkowiczowi o pobicie w gospodzie. 3) Rewanżowa obdukcja i protestacja uczciwego Sebastiana Dudkowicza szewca przeciw Żydowi Lewkowi o pobicie w gospodzie i skaleczenie nosa do krwi (okazał rany na czole i nosie).",
        "transkrypcja": (
            "H. Adamus Złotnik ex instantia Simonis Madeyek contumax...\n"
            "H. Lucas Feley ex instantia H. Zophiae Kuszczyna contumax...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda in die Festi S. Francisci Confessoris 1689 [3 X 1689].\n"
            "Do Urzędu SS. oblicznie przyszedłszy Niewierny Żyd Abel protestował się przeciwko Stanisławowi Półchłopkowi...\n"
            "Niewierny Żyd Lewek protestował się przeciwko Sebastianowi Dudkowiczowi [Dudek?] o pobicie na gospodzie...\n"
            "Protestatio Dudkowicza.\n"
            "Uczciwy Sebastian Dudkowicz Szewc protestował się przeciwko Niewiernemu Żydowi Lewkowi o to iż na gospodzie..."
        ),
        "uwagi": "Wzajemne obdukcje z bójki szewca Sebastiana Dudkowicza z Żydem Lewkiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 74,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 33r (pag. 33)",
        "data_rok": "1689",
        "data_szczegolowa": "5 X 1689 (Feria Quarta post Festum S. Francisci)",
        "kategoria": "Manifestacja szlachcica Wolskiego przeciw szlachcicowi Aleksandrowi Trzcieńskiemu o napaść na jarmarku; obdukcja ran Stanisława Deraka pobitego przez Żyda Juchima",
        "osoby_i_podmioty": "Wolski (szlachcic); Aleksander Trzcieński [Trzciński?] (szlachcic z Chruśliny?); Jan Chmielik; Stanisław Derak [Dera?]; Juchim (żyd); Paweł Słomkowski (ławnik); Jan Soból (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 5 X 1689 r. (środa po św. Franciszku): 1) Manifestacja szlachetnego pana Wolskiego przeciw szlachetnemu Aleksandrowi Trzcieńskiemu [Trzcińskiemu?] o napaść z szablą na jarmarku w Kraśniku (okazał krwawe rany na prawej skroni i palcach). 2) Obdukcja ran uczciwego Stanisława Deraka dokonana przez ławników Pawła Słomkowskiego i Jana Sobóla: rana krwawa nad lewą skronią i potłuczenia z winy Żyda Juchima.",
        "transkrypcja": (
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Feria Quarta post Festum S. Francisci Confessoris 1689 [5 X 1689].\n"
            "Nobilis Wolski con[tra] Nobilem Alexandrum Trzcieński [Trzciński?] de Chruślina [?]...\n"
            "Szlachetny P. Wolski... manifestował się przeciwko szlachetnemu Alexandrowi Trzcieńskiemu iż on na jarmarku w Kraśniku... szablą ranił...\n"
            "Obductio Vulnerum H. Stanislai Derak [Dera?].\n"
            "Do Urzędu SS. oblicznie przyszedłszy uczciwy Stanisław Derak... Paweł Słomkowski, Jan Soból ławnicy... widzieli rany... dał winę Żydowi Juchimowi..."
        ),
        "uwagi": "Paginacja 33; pojedynek szlachecki na jarmarku kraśnickim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 75,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 33v",
        "data_rok": "1689",
        "data_szczegolowa": "7 X 1689 (Feria Sexta post Festum S. Francisci)",
        "kategoria": "Protestacja rajcy Grzegorza Guckiego przeciw szlachcicowi Janowi Błędowskiemu o napaść; sprawa byłego rajcy Stanisława Nawrockiego z Wojciechem Szymańskim i Wojciechem Kubą o 25 zł; sprawa Stanisława Deraka z Andrzejem Jaskowiczem",
        "osoby_i_podmioty": "Grzegorz Gucki (rajca); Jan Błędowski [Błędzki?] (szlachcic); Mateusz (sługa/syn?); Stanisław Nawrocki (były rajca); Wojciech Szymański; Wojciech Kuba [Kubicki?]; Stanisław Derak; Andrzej Jaskowicz",
        "kwoty_podatki": "25 zł (zapis w sprawie Nawrockiego)",
        "opis_pozycji": "Sesja z 7 X 1689 r. (piątek po św. Franciszku): 1) Protestacja rajcy Grzegorza Guckiego przeciw szlachcicowi Janowi Błędowskiemu o pobicie na ulicy i ciężkie rany głowy i ucha (obdukcja ran). 2) Sprawa byłego rajcy Stanisława Nawrockiego przeciw Wojciechowi Szymańskiemu i Wojciechowi Kubie o 25 zł za zboże na woły i dług. 3) Sprawa Stanisława Deraka przeciw Andrzejowi Jaskowiczowi o pobicie na przedmieściu (ciąg dalszy na fol. 34r).",
        "transkrypcja": (
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Feria Sexta post Festum S. Francisci Confessoris 1689 [7 X 1689].\n"
            "Famatus Gregorius Gucki Consul z wielkim żalem protestował się przeciwko Urodzonemu Panu Janowi Błędowskiemu [Błędzkiemu?]... iż on dnia wczorayszego... pobił go... rana na wierzchu głowy...\n"
            "Inter F. Stanislaum Nawrocki Civem & Consulem ct. H. Albertum Szymański et Albertum Kuba [Kubicki?].\n"
            "Skarżył się aktor na pozwanych o złotych 25...\n"
            "Inter H. Stanislaum Derak ct. H. Andream Jaskowicz...\n"
            "Skarżył się aktor na pozwanego..."
        ),
        "uwagi": "Ostatni skan Partii 3 J25.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25, f"Oczekiwano 25 skanów, jest {len(new_scans)}"
assert [s["nr_skanu"] for s in new_scans] == list(range(51, 76))

data.extend(new_scans)
assert len(data) == 75, f"Oczekiwano 75 skanów, jest {len(data)}"

with open("main_data_j25_part3.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j25_part3.json:", len(data), "skanów.")
