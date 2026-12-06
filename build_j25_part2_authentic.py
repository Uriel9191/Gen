import json

with open("main_data_j25_part1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

new_scans = [
    {
        "nr_skanu": 26,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 10v",
        "data_rok": "1689",
        "data_szczegolowa": "21–23 III 1689 (Feria 2da et 4ta post Dominicam Laetare)",
        "kategoria": "Obdukcja młynarza Bartłomieja Witobka przeciw synowi Adamowi o pobicie; sprawa Józefa Kowala z Wojciechem Biegajem; sprawa Marcina Badzika z Tomaszem Bębikiem; zeznanie Jadwigi Tuszkowej w sporze Łożeńskiego z Janaszkiewiczem",
        "osoby_i_podmioty": "Bartłomiej Witobek [Wilobek?] (młynarz gróbowy/grobelny); Adam Witobek (syn Bartłomieja); Józef Kowal; Wojciech Biegaj [Biegay]; Marcin Badzik [Badziak?]; Tomasz Bębik [Bebik?]; Stanisław Łożeński [Łosieński?]; Janaszkiewicz; Jadwiga Tomaszowa Tuszkowa [Tuszków?] (świadek); Jakubowa Kuklina",
        "kwoty_podatki": "24 gr",
        "opis_pozycji": "1) Sesja z 21 III 1689 r.: obdukcja i protestacja młynarza Bartłomieja Witobka [Wilobka?] przeciw własnemu synowi Adamowi o pobicie kijem i przewrócenie na ziemię przy zajeździe. 2) Wyrok w sprawie Józefa Kowala przeciw Wojciechowi Biegajowi o 24 gr na potrzebę młynarską i dłużną. 3) Sprawa Marcina Badzika przeciw Tomaszowi Bębikowi o niedokonanie zlecenia do Lublina i stratę 1 zł. 4) Sesja z 23 III 1689 r.: zeznanie Jadwigi Tomaszowej Tuszkowej w sprawie Stanisława Łożeńskiego przeciw Janaszkiewiczowi o zajście w domu żydowskim przy piwie.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Laetare Quadrages[imalis] p[ro]x[ima] 1689 [21 III 1689].\n"
            "Obductio H. Bartholomaei Witobek [Wilobek?] Molendinatoris cum H. Adamo Filio Suo.\n"
            "Do Urzędu y Akt SS. oblicznie przyszedłszy Pan Bartłomiey Witobek [Wilobek?] Młynarz Grobelny z wielkim żalem protestował się y żałował przeciwko synowi swemu Adamowi Witobkowi o to iż on zapomniawszy boiaźni Bożey... na drodze ranił... wybił... powaliwszy na ziemię nie iako ojca ale iako zbójcę... prawa Boskiego... Sąd obduktował...\n"
            "Inter H. Iosephum Kowal ct. H. Albertum Biegay.\n"
            "Skarżył się aktor na pozwanego Wojciecha Biegaja że on zatrzymuje na potrzebę młynarską gr 24... Sąd nakazuie aby oddał...\n"
            "Inter H. Martinum Badzik [Badziak?] ct. H. Thomam Bębik [Bebik?].\n"
            "Skarżył się aktor na pozwanego o to iż miał mu sprawę do Lublina... zł 1...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Iurato Crasnicen[si] Feria Quarta post Dominicam Laetare Quadrages[imalis] p[ro]x[ima] 1689 [23 III 1689].\n"
            "Testimonium ex parte H. Stanislai Łożeński ct. Janaszkiewicz.\n"
            "1. H. Jadwiga H. Thomae Tuszkowa [Tuszków?]... zeznała: weszłam w dom żydowski gdym piła piwo... przyszła Kuklina y Janaszkiewicz..."
        ),
        "uwagi": "Ciężka sprawa pobicia ojca (młynarza) przez syna.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 27,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 11r (pag. 11)",
        "data_rok": "1689",
        "data_szczegolowa": "23–30 III 1689 (Feria Quarta post Dominicam Judica)",
        "kategoria": "Dokończenie zeznania Jadwigi Tuszkowej; sprawa Michała Piotrowskiego z Marcinem Skrzypkiem; kontumacja Macieja Kotuli z instancji Marcina Skarbka; sprawa Jakuba Gnyki z Szymonem Kujatem; protestacja Łożeńskiego z żoną przeciw Janaszkiewiczowi",
        "osoby_i_podmioty": "Jadwiga Tuszkowa; Michał Piotrowski [Piotrowczyk?]; Marcin Skrzypek; Maciej Kotula [Kotul?]; Marcin Skarbek [Skarbnik?]; Jakub Gnyka [Gnycki?]; Szymon Kujat [Kujak?]; Stanisław Łożeński [Łosieński?]; Wojciech Janaszkiewicz",
        "kwoty_podatki": "1 zł 15 gr (zapis w sprawie Gnyki)",
        "opis_pozycji": "1) Zakończenie zeznania Jadwigi Tuszkowej. 2) Sprawa Michała Piotrowskiego przeciw Marcinowi Skrzypkowi o kamień wosku i szkodę. 3) Kontumacja Macieja Kotuli z instancji Marcina Skarbka. 4) Sesja z 30 III 1689 r.: sprawa Jakuba Gnyki przeciw Szymonowi Kujatowi o 1 zł 15 gr za chleb i szkodę. 5) Sprawa Stanisława Łożeńskiego i jego żony przeciw Wojciechowi Janaszkiewiczowi i jego żonie o pobicie i zniewagę.",
        "transkrypcja": (
            "[ciąg dalszy zeznania Tuszkowej]: ...mówił że iest stara... więcey nie wiem.\n"
            "Inter H. Michaelem Piotrowski [Piotrowczyk?] ct. H. Martinum Skrzypek.\n"
            "W sprawie między aktorem a pozwanym o kamień wosku...\n"
            "H. Mathias Kotula [Kotul?] ex instantia Martini Skarbek [Skarbnik?] contumax...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Judica Quadrages[imalis] p[ro]x[ima] 1689 [30 III 1689].\n"
            "Inter Infidum... [Iacobum Gnyka?] ct. H. Simonem Kujat [Kujak?].\n"
            "Skarżył się aktor na pozwanego o zł 1 gr 15...\n"
            "Inter H. Stanislaum Łożeński & Consortem eius Actores ct. F. Albertum Janaszkiewicz & Consortem eius.\n"
            "W sprawie o pobicie y zniewagę na terminie dzisieyszym..."
        ),
        "uwagi": "Paginacja 11.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 28,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 11v",
        "data_rok": "1689",
        "data_szczegolowa": "1 IV 1689 (Feria Sexta post Dominicam Judica)",
        "kategoria": "Sprawa Szymona Wójcika ze Stanisławem Taraszkiem o zapis na domu; zbiorcza kontumacja mieszczan kraśnickich z instancji Stanisława Babrawskiego",
        "osoby_i_podmioty": "Szymon Wójcik [Wojcik?]; Stanisław Taraszek [Taraszczek?]; Tomasz Dudek [Dudkowicz?]; Tomasz Kłopot [Kłopota?]; Maciej Świtek [Świt?]; Ignacy Pizanka [Pisanka?]; Boguta; Marcin Piekła [Pukła?]; Tomasz Lionik; Stanisław Babrawski [Babrawczyk?]; Wojciech Krawczyk; Paweł Słowik",
        "kwoty_podatki": "6 zł (z zapisu); 12 gr (zapis w kontumacji)",
        "opis_pozycji": "Sesja z 1 IV 1689 r.: 1) Sprawa Szymona Wójcika przeciw Stanisławowi Taraszkowi o zapis długu na domu sprzed kilku lat (nakaz okazania dokumentu w piątek). 2) Zbiorcza kontumacja Tomasza Dudka, Tomasza Kłopota, Macieja Świtka, Ignacego Pizanki, Boguty, Marcina Piekły i Tomasza Lionika z instancji Stanisława Babrawskiego (wzmianka o Wojciechu Krawczyku i Pawle Słowiku).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Dominicam Judica Quadrages[imalis] p[ro]x[ima] 1689 [1 IV 1689].\n"
            "Inter H. Simonem Wójcik [Wojcik?] ct. H. Stanislaum Taraszek [Taraszczek?].\n"
            "W sprawie na terminie dzisieyszym między aktorem a pozwanym o zapis na domu... Sąd nakazuie na piątek...\n"
            "H. Thomas Dudek, Thomas Kłopot, Mathias Świtek [Świt?], Ignacy Pizanka [Pisanka?], Boguta, Martinus Piekła, Thomas Lionik ex instantia H. Stanislai Babrawskiego [Babrawczyk?] Contumaces.\n"
            "... in quorum contumaciam decernitur executio tam in bonis quam in persona..."
        ),
        "uwagi": "Zbiorcza egzekucja kontumacyjna 7 mieszczan.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 29,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 12r (pag. 12)",
        "data_rok": "1689",
        "data_szczegolowa": "1–4 IV 1689",
        "kategoria": "Dział majątkowy sukcesorów śp. Jakuba Smosnowskiego (rajcy kraśnickiego) — podział domu na Rynku i gruntów w Budzyniu między wdowę Marynę, pasierbów i zięciów",
        "osoby_i_podmioty": "Jakub Smosnowski (zm., rajca kraśnicki); Maryna Smosnowska (wdowa); Tomasz Łętkowski [Łękowski?] (pasierb/zięć); Wojciech (syn?); Bartłomiej Półchłopek [Półchłopkowski?]; Maryna (żona Bartłomieja, córka Smosnowskiego); Tomasz Półchłopek; Paweł Słomkowski (ławnik); Tomasz Paszkowicz (ławnik); Franciszek Opalski (pisarz); Jan Nowaczek; Stanisław Bakałarczyk; Wojciech Tokarczyk; Zofia (córka Smosnowskiego)",
        "kwoty_podatki": "1 zł 15 gr; 2 zł; 25 lat (zapis dożywocia)",
        "opis_pozycji": "Obszerny dział majątkowy i inwentarz spadkowy po zmarłym rajcy kraśnickim Jakubie Smosnowskim: wdowa Maryna (późniejsza żona Stanisława Bakałarczyka?) wraz z córkami i zięciami (Wojciech Tokarczyk, Bartłomiej Półchłopek, Stanisław Bakałarczyk) w obecności ławników Pawła Słomkowskiego i Tomasza Paszkowicza oraz pisarza Franciszka Opalskiego dokonują podziału domu w Rynku przy murze kościelnym, stodoły, ogrodów i gruntów w Budzyniu (wzmianka o Janie Nowaczku, dożywociu wdowy i spłacie po 2 zł).",
        "transkrypcja": (
            "Inter Successores olim F. Iacobi Smosnowski Diuisio Bonorum.\n"
            "Do Urzędu y Akt SS. oblicznie przyszedłszy F. Maryna sławetnego niegdyś Jakuba Smosnowskiego Raycy Kraśnickiego małżonka pozostała... z przytomnością sławetnego Tomasza Łętkowskiego [Łękowski?]... w domu na Rynku... po nieboszczyku mężu pozostałym... Wzmianka o gruntach w Budzyniu... Bartłomiej Półchłopek [Półchłopkowski?] z żoną Maryną... Stanisław Bakałarczyk... Paweł Słomkowski, Tomasz Paszkowicz ławnicy y Franciszek Marcin Opalski Pisarz... Andrzej Kępa... Matyasz Brzostek... Jan Nowaczek... dożywocie na Budzyniu..."
        ),
        "uwagi": "Paginacja 12; bardzo ważny akt własnościowy i genealogiczny rodziny rajcy Smosnowskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 30,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 12v",
        "data_rok": "1689",
        "data_szczegolowa": "4–6 IV 1689 (Feria 2da post Ramispalmarum et Feria 4ta Magna)",
        "kategoria": "Protestacja Żyda Lejby przeciw Tomaszowi Łazuchowi; sprawa Feliksa Krzemińskiego z Tomaszem Dudkiem; sprawa Żyda Zelmana z Matyaszkiem Becem o 26 zł długu",
        "osoby_i_podmioty": "Lejba [Leyba] (żyd); Tomasz Łazuch [Łazuk?]; Feliks Krzemiński [Szlachcic?]; Justyna Dudkowa; Zelman (żyd z Rzeczycy); Matyaszek Bec [Bec? / Bęc?]",
        "kwoty_podatki": "26 zł (zapis długu)",
        "opis_pozycji": "1) Sesja z 4 IV 1689 r. (Wielki Poniedziałek): protestacja Żyda Lejby przeciw Tomaszowi Łazuchowi o pobicie w łaźni i zniewagę. 2) Sprawa Feliksa Krzemińskiego przeciw Justynie Dudkowej o szkody. 3) Sesja z 6 IV 1689 r. (Wielka Środa): sprawa Żyda Zelmana z Rzeczycy (w imieniu Żyda z Kraśnika) przeciw Matyaszkowi Becowi [Bęcowi?] o 26 zł długu z wyroku zamkowego (nakaz spłaty do niedzieli).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Ramispalmarum 1689 [4 IV 1689].\n"
            "Do Urzędu y Akt SS. oblicznie przyszedłszy Leyba Żyd... protestował się przeciwko Tomaszowi Łazuchowi [Łazuk?]...\n"
            "F. Krzemiński ct. Justyna Dudkowa...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta Magna 1689 [6 IV 1689].\n"
            "Inter Infidum Zelman Iudaeum de Villa Rzeczyca ct. H. Mathiam Bec [Bęc?].\n"
            "Skarżył się aktor na pozwanego o zł 26 długu z wyroku..."
        ),
        "uwagi": "Wpisy z Wielkiego Tygodnia 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 31,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 13r (pag. 13)",
        "data_rok": "1689",
        "data_szczegolowa": "21–22 IV 1689 (Feria 5ta et 6ta post Dominicam Conductus Paschae)",
        "kategoria": "Obdukcja pobitego syna Jakuba Moskowicza (Abraama); oblata kwitu synagogi kraśnickiej od szlachcica Andrzeja Węglińskiego (1688/1689); sprawa Wojciecha Kuczyńskiego z Marcinem Becem",
        "osoby_i_podmioty": "Jakub Moskowicz (żyd kraśnicki); Abraam Moskowicz (syn Jakuba); Maciej Jozefowicz (starszy synagogi kraśnickiej); Andrzej Węgliński (szlachcic); Wojciech Kuczyński [Kruszyński?] (ze wsi Rzeczycy); Marcin Bec [Bec? / Bęc?]",
        "kwoty_podatki": "prowizja roczna kahału za rok 1688",
        "opis_pozycji": "1) Sesja z 21 IV 1689 r.: obdukcja ran małoletniego Abraama, syna Żyda kraśnickiego Jakuba Moskowicza, któremu na ulicy złamano lub wybito palec u ręki. 2) Oblata kwitu dla synagogi kraśnickiej złożona przez starszego synagogi Macieja Jozefowicza — kwit wystawiony w Rudce przez szlachcica Andrzeja Węglińskiego (w dzień św. Wojciecha 1688 r.) potwierdzający zapłatę prowizji przez kahał kraśnicki od św. Wojciecha do św. Wojciecha. 3) Sesja z 22 IV 1689 r.: sprawa Wojciecha Kuczyńskiego ze wsi Rzeczycy przeciw Marcinowi Becowi.",
        "transkrypcja": (
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Feria Quinta post Dominicam Conductus Paschae 1689 [21 IV 1689].\n"
            "Obductio Infidelis Iacobi Moskowicz.\n"
            "Do Urzędu y Akt SS. oblicznie przyszedłszy Niewierny Jakub Moskowicz Żyd Kraśnicki... okazał rany syna swego Abraama chłopca małoletniego... palec średni u prawey ręki...\n"
            "Oblata Quietationis Synagogae Crasnicen[sis] a G. Węgliński.\n"
            "Ad Off[iciu]m et Acta praesen[tia] ueniens Infidelis Maciej Jozefowicz Senior Synagogae Crasnicen[sis] obtulit eidem Off[ici]o Quietationem a Gnoso Andrea Węgliński... de actu et data in Villa Rudka die Festo S. Adalberti Archiepiscopi 1688...\n"
            "'Daię ten kwit mój Starszym Żydom Zboru Kraśnickiego że mi się dosyć stało względem prowizyi którą mi wypłacili w roku 1688... Andrzej Węgliński mp.'\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Dominicam Conductus Paschae 1689 [22 IV 1689].\n"
            "Inter H. Albertum Kuczyński [Kruszyński?] de Villa Rzeczyca ct. H. Martinum Bec..."
        ),
        "uwagi": "Paginacja 13; bardzo cenny wpis dotyczący finansów kahału kraśnickiego i szlachty (Andrzej Węgliński).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 32,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 13v",
        "data_rok": "1689",
        "data_szczegolowa": "25–27 IV 1689 (Feria 2da et 4ta post Dominicam Misericordiae)",
        "kategoria": "Sprawy: Jędrzej Łyżkowski z Szymonem Dudkiem; Walenty Półchłopek z Janem Świniarzem; Andrzej Panek z Kępiną o dług na jarmark św. Józefa; Kuklina z Teresą Pilaszkiewiczową; Kazimierz Kosiński z Katarzyną Borowikową o czary",
        "osoby_i_podmioty": "Jędrzej Łyżkowski [Jędrzejowska?]; Szymon Dudek [Dudkowicz?]; Walenty Półchłopek; Jan Świniarz; Andrzej Panek; Kępina; Jakubowa Kuklina; Teresa Pilaszkiewiczowa (żona Macieja); Kazimierz Kosiński; Katarzyna Borowikowa; Maciej Borowik",
        "kwoty_podatki": "1 zł 15 gr (Półchłopek); 2 zł 20 gr (Panek)",
        "opis_pozycji": "1) Sprawa Jędrzeja Łyżkowskiego przeciw Szymonowi Dudkowi o zniewagę. 2) Sprawa Walentego Półchłopka przeciw Janowi Świniarzowi o 1 zł 15 gr (wyrok spłaty po jarmarku w Radawcu?). 3) Sesja z 25 IV 1689 r.: sprawa Andrzeja Panka przeciw Kępinie o 2 zł 20 gr długu zaciągniętego na jarmarku św. Józefa. 4) Sprawa Kukliny przeciw Teresie żonie Macieja Pilaszkiewicza. 5) Sesja z 27 IV 1689 r.: głośna sprawa Kazimierza Kosińskiego przeciw Katarzynie Borowikowej i jej synowi Maciejowi Borowikowi o zadanie czarów w podarku (dylacja do sądu wójtowskiego/burmistrzowskiego).",
        "transkrypcja": (
            "Inter H. Andream Łyżkowski [Jędrzejowska?] ct. H. Simonem Dudek...\n"
            "Inter H. Valentinum Półchłopek ct. H. Ioannem Świniarz... o zł 1 gr 15...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Misericordiae 1689 [25 IV 1689].\n"
            "Inter H. Andream Panek ct. H. Kępina...\n"
            "Inter H. Kuklina ct. H. Theresiam F. Mathiae Pilaszkiewicz Consortem...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Misericordiae 1689 [27 IV 1689].\n"
            "Inter H. Casimirum Kosiński ct. H. Catharinam Borowikowa et Mathiam Borowik...\n"
            "W sprawie przed acta przeciwko pozwaney intentowaney a to o zadanie czarów w podarku..."
        ),
        "uwagi": "Proces o zadanie czarów (Kosiński vs Borowikowa) w kwietniu 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 33,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 14r (pag. 14)",
        "data_rok": "1689",
        "data_szczegolowa": "27 IV – 2 V 1689",
        "kategoria": "Dokończenie sprawy o czary (Kosiński vs Borowikowa); sprawa Pawła Chrzanowskiego z Janem Świdnickim; kontumacja Żyda Prazgiego z Franciszkiem Sadowskim; sprawa chłopa ze wsi Rzeczycy z Tomaszem Paszkowiczem; Szymon Wójcik ze Stanisławem Taraszkiem",
        "osoby_i_podmioty": "Kazimierz Kosiński; Katarzyna Borowikowa; Paweł Chrzanowski (szlachcic); Jan Świdnicki [Miednicki?]; Prazgi (żyd); Franciszek Sadowski; Tomasz Paszkowicz (ławnik); Szymon Wójcik; Stanisław Taraszek; Jan Wiatrek; Sebastian Jakub; Sebastian Maziarz; Wojciech Dudek; Szymonowa Winiarka",
        "kwoty_podatki": "2 zł, 5 zł, 4 zł 15 gr, 5 zł 20 gr (wykaz należności)",
        "opis_pozycji": "1) Zakończenie sesji z 27 IV 1689 r. w sprawie o czary (dylacja na 3 dni na świadków). 2) Sprawa szlachcica Pawła Chrzanowskiego przeciw Janowi Świdnickiemu o dług z domu. 3) Sprawa Żyda Prazgiego przeciw Franciszkowi Sadowskiemu o 2 zł. 4) Sesja z 29 IV 1689 r.: spór chłopa ze wsi Rzeczycy z ławnikiem Tomaszem Paszkowiczem o kilka sztuk drzewa. 5) Sesja z 2 V 1689 r.: sprawa Szymona Wójcika przeciw Stanisławowi Taraszkowi o zapis na karcie (nakaz przysięgi) oraz lista wypłat/należności (Jan Wiatrek 2 zł, Sebastian Jakub 5 zł, Sebastian Maziarz 4 zł 15 gr, Szymonowa Winiarka 5 zł 20 gr, Wojciech Dudek 5 zł).",
        "transkrypcja": (
            "[ciąg dalszy sprawy Kosiński vs Borowikowa]: ...do trzech dni na świadki...\n"
            "Inter Gnosum Paulum Chrzanowski ct. H. Ioannem Świdnicki [Miednicki?]...\n"
            "Inter Infidum Prazgi ct. F. Franciscum Sadowski...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Dominicam Misericordiae 1689 [29 IV 1689].\n"
            "Inter H. Laboriosum de Villa Rzeczyca ct. F. Thomam Paszkowicz...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Jubilate 1689 [2 V 1689].\n"
            "Inter Simonem Wójcik ct. Stanislaum Taraszek...\n"
            "A. H. Ioannes Wiatrek r[aci]one zł 2, Sebastianus Iacub r[aci]one zł 5, Sebastianus Maziarz r[aci]one zł 4 gr 15, H. Simonowa Winiarka r[aci]one zł 5 gr 20, Albertus Dudek zł 5..."
        ),
        "uwagi": "Paginacja 14.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 34,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 14v",
        "data_rok": "1689",
        "data_szczegolowa": "4 V 1689 (Feria Quarta post Dominicam Jubilate)",
        "kategoria": "Inkwizycja z instancji Kazimierza Koszykowskiego przeciw Borowikowej o czary (zeznania Grzegorza Pęcławskiego, Jana Nolaka, Maryny Dąbkowej i Mateusza Krawca)",
        "osoby_i_podmioty": "Kazimierz Koszykowski [Kosiński?]; Katarzyna Borowikowa; Grzegorz Pęcławski [Pecławski?] (świadek); Jan Nolak (młodzieniec, świadek); Maryna Dąbkowa [Krakowa?] (świadek); Mateusz Krawiec (świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 4 V 1689 r.: obszerna inkwizycja z instancji Kazimierza Koszykowskiego [Kosińskiego?] przeciw Katarzynie Borowikowej w sprawie podejrzenia o czary. Zeznają kolejno świadkowie: 1. Grzegorz Pęcławski (o chorobie i kołtunach Koszykowskiego), 2. Jan Nolak młodzieniec (o tajemniczym woreczku i kłótniach z Borowikową), 3. Maryna Dąbkowa [Krakowa?] (o kłótni z Borowikową na weselu i chorobie dzieci), 4. Mateusz Krawiec (o kołtunie i chorobie w domu).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Jubilate 1689 [4 V 1689].\n"
            "Testimonium ex parte H. Casimiri Koszykowski [Kosiński?] ct. Borowikowa.\n"
            "1. H. Gregorius Pęcławski [Pecławski?]... zeznał...\n"
            "2. H. Ioannes Nolak młodzieniec... zeznał...\n"
            "3. H. Maryna Dąbkowa [Krakowa?]... zeznała...\n"
            "4. H. Mathaeus Krawiec... zeznał..."
        ),
        "uwagi": "Zeznania czterech świadków w procesie o czary.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 35,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 15r (pag. 15)",
        "data_rok": "1689",
        "data_szczegolowa": "4 V 1689",
        "kategoria": "Dekret oczyszczający w sprawie Kazimierza Koszykowskiego przeciw Borowikowej o czary; sprawy burmistrza Szymona Kosińskiego o zaległe czynsze wyderkafowe (27 zł 15 gr)",
        "osoby_i_podmioty": "Stanisław Soból [Sobek?] (5. świadek); Kazimierz Koszykowski [Kosiński?]; Maciej Borowik; Katarzyna Borowikowa; Szymon Kosiński (burmistrz i skarbnik bractwa); Anna Tokarzowa; wdowa Butekowa [Rutkowa?]",
        "kwoty_podatki": "27 zł 15 gr (zaległy wyderkaf bractwa)",
        "opis_pozycji": "1) Zeznanie 5. świadka Stanisława Sobóla w sprawie o czary oraz wyrok sądu w sprawie Kazimierza Koszykowskiego przeciw Maciejowi i Katarzynie Borowikowym: z braku jednoznacznych dowodów sąd uwalnia Borowikową od zarzutu czarów pod warunkiem złożenia przysięgi oczyszczającej i nakazuje zgodę sąsiedzką. 2) Sprawa burmistrza i skarbnika bractwa Szymona Kosińskiego przeciw Annie Tokarzowej o zatrzymany wyderkaf od domu na gruntach (27 zł 15 gr). 3) Sprawa tegoż Kosińskiego przeciw wdowie Butekowej o czynsz z ogrodu.",
        "transkrypcja": (
            "5. H. Stanislaus Soból [Sobek?]... zeznał...\n"
            "Inter H. Casimirum Koszykowski ct. H. Mathiam Borowik & Catharinam.\n"
            "W sprawie o czary... Sąd uwolnił pozwaną ab impetitione actoris... nakazuie zgodę...\n"
            "Inter F. Simonem Kosiński Proconsulem et Thesaurarium Confraternitatis ct. H. Annam Tokarzowa.\n"
            "W sprawie o zatrzymany wyderkaff od domu... złotych 27 gr 15...\n"
            "Inter eundem ct. H. Viduam Butekowa [Rutkowa?].\n"
            "W sprawie o ogród y czynsz..."
        ),
        "uwagi": "Paginacja 15; uniewinniający wyrok w procesie o czary.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 36,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 15v",
        "data_rok": "1689",
        "data_szczegolowa": "4–6 V 1689 (Feria Sexta post Dominicam Jubilate)",
        "kategoria": "Sprawa Dereszkowej z Lagunową o warzenie piwa; sprawa kuśnierza Łukasza Moraza z ławnikiem Tomaszem Paszkowiczem o bójkę na jarmarku w Dzierzkowicach",
        "osoby_i_podmioty": "Dereszkowa [Derakowa?]; Lagunowa; Łukasz Moraz (kuśnierz ze wsi Dzierzkowic); Tomasz Paszkowicz (ławnik i kuśnierz kraśnicki); Stanisław Skurzkiewicz (ławnik, relacja)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa Dereszkowej przeciw Lagunowej o potwarz przy warzeniu piwa i słodach. 2) Sesja z 6 V 1689 r.: skarga kuśnierza Łukasza Moraza ze wsi Dzierzkowic (relacja ławnika Stanisława Skurzkiewicza) przeciw ławnikowi i cechmistrzowi kuśnierzy kraśnickich Tomaszowi Paszkowiczowi o pobicie i znieważenie na jarmarku w Dzierzkowicach w poniedziałek po niedzieli Przewodniej.",
        "transkrypcja": (
            "Inter H. Dereszkowa [Derakowa?] ct. H. Lagunowa.\n"
            "Skarżyła się aktorka Dereszkowa na pozwaną Lagunową...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali in Praesentia Dni Consulis Feria Sexta post Dominicam Jubilate 1689 [6 V 1689].\n"
            "Inter H. Lucam Moraz de Villa Dzierzkowice Pellionem ct. Famatum Thomam Paszkowicz Scabinum & Magistrum Pellionum Crasnicen[sem].\n"
            "F. Stanislaus Skurzkiewicz Scabinus Juratus relacyą uczynił: W Poniedziałek po niedzieli Przewodniey na jarmarku w Dzierzkowicach... Łukasz Moraz z swoim towarem... Tomasz Paszkowicz..."
        ),
        "uwagi": "Spór między kuśnierzem wiejskim z Dzierzkowic a cechmistrzem kraśnickim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 37,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 16r (pag. 16)",
        "data_rok": "1689",
        "data_szczegolowa": "6–9 V 1689 (Feria Secunda post Dominicam Cantate)",
        "kategoria": "Zeznanie Jakuba Szczepanowskiego w sprawie Moraza; spór Kozłowskiego z Nowikiem; kontumacja Wojciecha Nogaja z instancji Kosińskiego; inkwizycja Grzegorza Pilaszkiewicza w sprawie Moraza z Paszkowiczem",
        "osoby_i_podmioty": "Jakub Szczepanowski [Szczepański?] (świadek); Łukasz Moraz; Tomasz Paszkowicz; Kozłowski; Nowik; Wojciech Nogaj [Nogay]; Szymon Kosiński (rajca); Grzegorz Pilaszkiewicz (ławnik/świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zeznanie Jakuba Szczepanowskiego w sprawie Łukasza Moraza z Tomaszem Paszkowiczem (dylacja na świadków). 2) Wpis w sprawie Kozłowskiego z Nowikiem o przysięgę. 3) Kontumacja Wojciecha Nogaja z instancji rajcy Szymona Kosińskiego o zaległy wyderkaf. 4) Sesja z 9 V 1689 r.: zeznanie Grzegorza Pilaszkiewicza (ławnika) na instancję Łukasza Moraza przeciw Tomaszowi Paszkowiczowi o kłótni na jarmarku w Dzierzkowicach.",
        "transkrypcja": (
            "H. Iacobus Szczepanowski [Szczepański?]... recognouit sub iuramento...\n"
            "Inter H. Lucam Moraz ct. F. Thomam Paszkowicz...\n"
            "Inter Kozłowski & Nowik Decretum iuramenti...\n"
            "H. Albertus Nogay ex instantia F. Kosiński contumax...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Cantate 1689 [9 V 1689].\n"
            "Testimonium ex parte H. Lucae Moraz ct. Fam. Thomam Paszkowicz.\n"
            "F. Gregorius Pilaszkiewicz Ławnik recognouit: W Poniedziałek po niedzieli Przewodniey na jarmarku..."
        ),
        "uwagi": "Paginacja 16.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 38,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 16v",
        "data_rok": "1689",
        "data_szczegolowa": "9 V 1689",
        "kategoria": "Dekret sądu w sprawie Łukasza Moraza z Dzierzkowic przeciw ławnikowi Tomaszowi Paszkowiczowi; wpis wyderkafu Jakuba Wardęgi na rzecz ks. Malachiasza Nichnowskiego (25 zł)",
        "osoby_i_podmioty": "Łukasz Moraz (kuśnierz z Dzierzkowic); Tomasz Paszkowicz (ławnik); ks. Malachiasz Nichnowski (kanonik regularny, prowizor czynszów kościoła parafialnego); Jakub Wardęga; Magdalena (córka/żona Wardęgi?)",
        "kwoty_podatki": "25 zł (wyderkaf na czwartej części roli Wardężyńskiej)",
        "opis_pozycji": "1) Wyrok końcowy w sporze kuśnierza Łukasza Moraza z Dzierzkowic przeciw ławnikowi Tomaszowi Paszkowiczowi: nakaz przysięgi oczyszczającej i zgody braterskiej. 2) Wpis łaciński ks. Malachiasza Nichnowskiego, kanonika regularnego i prowizora czynszów kościoła parafialnego kraśnickiego, potwierdzający wykupienie/zabezpieczenie 25 zł wyderkafu na czwartej części roli zwanej Wardężyńska przez Jakuba Wardęgę (bez dalszych pretensji). 3) U dołu nagłówek (dokończony na kolejnej karcie?): 'Die Festi Beatissimi Virginis Mariae'.",
        "transkrypcja": (
            "Inter H. Lucam Moraz Pellionem de Villa Dzierzkowice ct. Famatum Thomam Paszkowicz...\n"
            "W sprawie wyżey napisaney między Łukaszem Morazem... a Tomaszem Paszkowiczem... Sąd... nakazuie przysięgę y zgodę braterską...\n"
            "Adm. Rndus Malachias Nichnowski Canonicus Regularis Lateranensis Provisor Censuum Eccl[esi]ae Parochialis Crasnicen[sis]...\n"
            "quietat H. Iacobum Wardęga ex summa florenorum 25... in quarta parte agri dicta Wardężyńska...\n"
            "Die Festi Beatae Mariae Virginis [?]."
        ),
        "uwagi": "Pełne brzmienie nazwiska księdza Malachiasza Nichnowskiego (wyjaśnia skrócony zapis ze skanu #10).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 39,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 17r (pag. 17)",
        "data_rok": "1689",
        "data_szczegolowa": "11 V 1689 (Feria Quarta post Dominicam Cantate)",
        "kategoria": "Kontumacja Wojciecha Lisa z instancji Sobóla; wizja gruntu na instancję Szymona Kosińskiego; wyderkaf Stanisława Skurzkiewicza dla Konwentu (25 zł); kwitacja Maryny z Bakałarzewa dla siostry Zofii Tokarczykowej",
        "osoby_i_podmioty": "Wojciech Lis; Soból; Szymon Kosiński (rajca i starszy bractwa); Marcin Łyżwa [Łyżwik?]; Stanisław Skurzkiewicz; Maryna Skurzkiewiczowa; Wojciech Biskupi [Biskupski?]; Maryna (żona Stanisława Bakałarzewskiego, córka Jakuba Mroczkowskiego); Zofia Tokarczykowa (siostra Maryny); Wojciech Tokarczyk; Jakub Mroczkowski (zm.)",
        "kwoty_podatki": "25 zł (wyderkaf Konwentu na dobrach Skurzkiewicza)",
        "opis_pozycji": "Sesja z 11 V 1689 r.: 1) Kontumacja Wojciecha Lisa z instancji Sobóla. 2) Sprawa Marcina Łyżwy z instancji... 3) Wizja szkody i gruntu z instancji Szymona Kosińskiego (starszego bractwa różańcowego). 4) Zapis wyderkafu: sławetny Stanisław Skurzkiewicz z żoną Maryną obciążają swoje dobra czynszem wyderkafowym od sumy 25 zł na rzecz Konwentu Kraśnickiego po śp. Wojciechu Biskupim. 5) Kwitacja Maryny (żony Stanisława Bakałarzewskiego, córki śp. Jakuba Mroczkowskiego) z działu spadkowego na rzecz jej siostry Zofii i jej męża Wojciecha Tokarczyka.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Cantate 1689 [11 V 1689].\n"
            "H. Albertus Lis ex instantia Infidi... [Soból?] contumax...\n"
            "Diligentia H. Martini Łyżwa [Łyżwik?]...\n"
            "Visio ex parte S. Kosiński in fundo...\n"
            "Famatus Stanislaus Skurzkiewicz una cum Consorte sua Maryna... Conuentui Crasnicen[si] Censum Reemptionalem inscribit a florenis 25 pro Festo S. Alberti Episcopi...\n"
            "Bakałarzewska Tokarczykowey Sorori suae Quietatio.\n"
            "Przed Urzędem SS. oblicznie stanąwszy uczciwa Maryna sławetnego niegdyś Jakuba Mroczkowskiego Raycy Kraśnickiego córka... z małżonkiem swoim Stanisławem Bakałarzewskim... kwituie siostrę swoią Zofię y Wojciecha Tokarczyka..."
        ),
        "uwagi": "Paginacja 17; zapis wyderkafu na rzecz Konwentu oraz dział rodzinny córek rajcy Mroczkowskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 40,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 17v",
        "data_rok": "1689",
        "data_szczegolowa": "18 lub 25 V 1689 (Feria Quarta post Dominicam Rogationum / Exaudi)",
        "kategoria": "Sprawy: Marcin Kępa z Pawłem Saszkiem; Dziewiątkowa z Pankową; Jan Zagórski z Wawrzyńcem Filipkiem i pasierbem; Jadwiga Batczyna z Adamem Pezykiem; ks. Malachiasz Nichnowski przeciw Janowi Witobkowi i Agnieszce Kubeckiej",
        "osoby_i_podmioty": "Marcin Kępa; Paweł Saszek [Saszko?]; Dziewiątkowa [Dziewiątczyna?]; Pankowa; Jan Zagórski; Wawrzyniec Filipek; pasierb Filipka; Jadwiga Batczyna [Buteżyna?]; Adam Pezyk; Jan Witobek [Wilobek?]; Agnieszka Kubecka; ks. Malachiasz Nichnowski",
        "kwoty_podatki": "czynsz wyderkafowy",
        "opis_pozycji": "Sesja z 18/25 V 1689 r.: 1) Sprawa Marcina Kępy przeciw Pawłowi Saszkowi o obrazy i zniewagę. 2) Sprawa Dziewiątkowej przeciw Pankowej (dylacja na świadków). 3) Sprawa Jana Zagórskiego przeciw Wawrzyńcowi Filipkowi i jego pasierbowi o pobicie małego chłopca w ogrodzie. 4) Sprawa Jadwigi Batczyny przeciw Adamowi Pezykowi o zniewagę. 5) Kontumacja Jana Witobka i Agnieszki Kubeckiej z instancji ks. Malachiasza Nichnowskiego o czynsz wyderkafowy.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Rogationum [Exaudi] 1689 [18/25 V 1689].\n"
            "Inter H. Martinum Kępa ct. H. Paulum Saszek [Saszko?]...\n"
            "Inter H. Dziewiątczyna ct. H. Pankowa...\n"
            "Inter Ioannem Zagórski ct. H. Laurentium Filipek & Privignum eius...\n"
            "Inter H. Hedvigim Batczyna [Buteżyna?] Viduam ct. H. Adamum Pezyk...\n"
            "H. Ioannes Witobek et H. Agnes Kubecka ex instantia Adm. Rnd. Malachiae Nichnowski Canonici Regularis Lateranensis r[aci]one census et wyderkaffii..."
        ),
        "uwagi": "Liczne sprawy sąsiedzkie i egzekucje czynszowe z maja 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 41,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 18r (pag. 18)",
        "data_rok": "1689",
        "data_szczegolowa": "27 V 1689 (Feria Sexta post Dominicam Exaudi)",
        "kategoria": "Wyrok w sprawie komisarza Krzysztofa Orzechowskiego i ławnika Jana Guckiego przeciw Marcinowi Kłopotowi ze wsi Zakrzówka; zeznanie Józefa Kępki na rzecz Adama Łabędzia; sprawa Marcina Kępy z Sebastianem Maziarzykiem; początek inkwizycji Pankowej",
        "osoby_i_podmioty": "Krzysztof Orzechowski [Orzeszowski?] (administrator/pisarz); Jan Gucki [Grzegorz Gucki?] (ławnik); Marcin Kłopot [Kłopocik?] (ze wsi Zakrzówka); Adam Łabędź [Łabęcki?]; Jadwiga Batczyna; Józef Kępka (świadek); Marcin Kępa; Sebastian Maziarzyk [Małyszewicz?]; Pankowa; Kałaczyńska [Bałaczyńska?]; Wawrzyniec Filipek (świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Wyrok w sprawie szlachetnego Krzysztofa Orzechowskiego i rajcy Grzegorza [Jana?] Guckiego przeciw Marcinowi Kłopotowi ze wsi Zakrzówka o zabranie z lasu drzewa i desek na gonty (sąd skazuje pozwanego na zwrot lub odrobek i przysięgę). 2) Sesja z 27 V 1689 r.: zeznanie Józefa Kępki na rzecz Adama Łabędzia przeciw Jadwidze Batczynie. 3) Sprawa Marcina Kępy przeciw Sebastianowi Maziarzykowi o niedosyćuczynienie. 4) Początek inkwizycji na rzecz Pankowej przeciw Kałaczyńskiej (zeznanie Wawrzyńca Filipka).",
        "transkrypcja": (
            "Inter Nobilem Christophorum Orzechowski [Orzeszowski?]... & Famatum Gregorium Gucki... ct. Martinum Kłopot [Kłopocik?] de Villa Zakrzówek...\n"
            "W sprawie niżej opisaney... o zabranie z lasu drzewa y desek... Sąd nakazuie zwrot...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Dominicam Exaudi 1689 [27 V 1689].\n"
            "Testimonium ex parte H. Adami Łabędź [Łabęcki?] ct. Hedvigim Batczyna.\n"
            "H. Iosephus Kępka recognouit...\n"
            "Inter H. Martinum Kępa ct. H. Sebastianum Maziarzyk [Małyszewicz?]...\n"
            "Testimonium ex parte Pankowa ct. Kałaczyńska [Bałaczyńska?].\n"
            "H. Laurentius Filipek sub iuramento recognouit..."
        ),
        "uwagi": "Paginacja 18; na skanie #42 znajduje się dublet fotograficzny tej samej karty.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 42,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 18r (dublet fotograficzny skanu #41)",
        "data_rok": "1689",
        "data_szczegolowa": "27 V 1689",
        "kategoria": "Dublet mikrofilmowy karty fol. 18r: Dekret Krzysztofa Orzechowskiego z Marcinem Kłopotem i inkwizycje z 27 V 1689 r.",
        "osoby_i_podmioty": "Krzysztof Orzechowski; Grzegorz Gucki; Marcin Kłopot; Adam Łabędź; Jadwiga Batczyna; Józef Kępka; Marcin Kępa; Sebastian Maziarzyk; Pankowa; Wawrzyniec Filipek",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 18r co skan #41 (dublet techniczny mikrofilmu nr 110406).",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 18r — treść identyczna ze skanem #41]:\n"
            "Inter Nobilem Christophorum Orzechowski & Famatum Gregorium Gucki ct. Martinum Kłopot de Villa Zakrzówek... Actum Feria Sexta post Dominicam Exaudi 1689 [27 V 1689]."
        ),
        "uwagi": "Klatka podwójna (dublet mikrofilmu) powtarzająca skan #41.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 43,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 18v",
        "data_rok": "1689",
        "data_szczegolowa": "27 V 1689",
        "kategoria": "Dokończenie inkwizycji Pankowej; sprawa Maryny Dziewiątczyny z Jadwigą Pankową; wyrok w sprawie Jana Zagórskiego z Wawrzyńcem Filipkiem o pobicie chłopca; sprawa bractwa różańcowego (Szymon Kosiński vs Wojciech Nogaj)",
        "osoby_i_podmioty": "Wawrzyniec Filipek; Pankowa; Maryna Dziewiątczyna; Jadwiga Pankowa; Jan Zagórski; Jadwiga Batczyna; Adam Pezyk; Szymon Kosiński (skarbnik bractwa różańcowego); Wojciech Nogaj; Majer (żyd, syn Jakuba Koptoma?)",
        "kwoty_podatki": "wyderkaf bractwa Różańca Świętego",
        "opis_pozycji": "1) Zakończenie zeznania Wawrzyńca Filipka dla Pankowej. 2) Sprawa Maryny Dziewiątczyny przeciw Jadwidze Pankowej (dylacja na świadków). 3) Wyrok w sprawie Jana Zagórskiego przeciw Wawrzyńcowi Filipkowi o pobicie i poszarpanie odzieży w ogrodzie (sąd nakazuje przysięgę Filipka). 4) Wpis w sprawie Jadwigi Batczyny przeciw Adamowi Pezykowi. 5) Sprawa skarbnika bractwa NMP Różańcowej Szymona Kosińskiego przeciw Wojciechowi Nogajowi o wyderkaf bractwa. 6) U dołu nagłówek obdukcji Żyda Majera (ciąg dalszy zaginiony/na nast. karcie).",
        "transkrypcja": (
            "[ciąg dalszy zeznania Filipka]: ...do miasta...\n"
            "Inter H. Marynam Dziewiątczyna ct. H. Hedvigim Pankowa...\n"
            "Inter H. Ioannem Zagórski ct. H. Laurentium Filipek.\n"
            "W sprawie o pobicie y poszarpanie w ogrodzie... Sąd nakazuie przysięgę...\n"
            "H. Hedvigis Batczyna ex parte H. Adami Pezyk...\n"
            "Inter Honoratum Simonem Kosiński Proconsulem et Thesaurarium Confraternitatis B. V. Mariae Rosariae ct. Honestum Albertum Nogay.\n"
            "W sprawie o zaległy czynsz na imienie... wyderkaff Bractwa Różańcowego...\n"
            "Obductio Vulnerum Infidelis Majer..."
        ),
        "uwagi": "Wpis bractwa różańcowego (Confraternitas B. V. Mariae Rosariae).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 44,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 19r (pag. 19)",
        "data_rok": "1689",
        "data_szczegolowa": "1–8 VI 1689 (Pentecostes – SS. Trinitatis)",
        "kategoria": "Inkwizycja Anny Drągowej dla Dziewiątczyny; protestacja Wojciecha Nogaja; sprzedaż zagrody za 160 zł przez byłego rajcę Stanisława Nawrockiego Maciejowi i Piotrowi Kępom",
        "osoby_i_podmioty": "Anna Drągowa (żona Macieja Drąga, świadek); Dziewiątczyna; Pankowa; Wojciech Nogaj; Stanisław Nawrocki (były rajca kraśnicki); Maciej Kępa; Piotr Kępa (przedmieszczanie kraśniccy)",
        "kwoty_podatki": "160 zł (cena zagrody zwanej Kaczmarską / Kaczkowską)",
        "opis_pozycji": "1) Sesja z 1 VI 1689 r. (środa po Zesłaniu Ducha Świętego): zeznanie Anny żony Macieja Drąga w sprawie Dziewiątczyny przeciw Pankowej. 2) Sesja z 6 VI 1689 r. (poniedziałek po Trójcy Świętej): protestacja Wojciecha Nogaja przeciw bractwu różańcowemu o bezprawne egzekucje. 3) Sesja z 8 VI 1689 r. (środa po Trójcy Świętej): rezygnacja i sprzedaż przez sławetnego byłego rajcę Stanisława Nawrockiego gruntu/zagrody zwanej Kaczmarską na przedmieściu kraśnickim za 160 zł na rzecz uczciwych Macieja i Piotra Kępów (początek wpisu).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Expositi Bannito... Feria Quarta post Festum Solenne Pentecostes 1689 [1 VI 1689].\n"
            "Testimonium ex parte Dziewiątczyna ct. Pankowa.\n"
            "H. Anna Mathiae Drąg Consors... recognouit...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Festum SS. et Individuae Trinitatis 1689 [6 VI 1689].\n"
            "Protestatio H. Alberti Nogay...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali... Feria Quarta post Festum SS. et Individuae Trinitatis 1689 [8 VI 1689].\n"
            "F. Stanislaus Nawrocki Civis & Consul Antiquus Crasnicen[sis] Honestis Mathiae et Petro Kępom Anteurbanis Crasnicen[sibus] areolam dictam Kaczmarska [Kaczkowska?] vendit pro summa florenorum 160, de qua quietat..."
        ),
        "uwagi": "Paginacja 19; transakcja nieruchomościowa byłego rajcy Stanisława Nawrockiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 45,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 19v",
        "data_rok": "1689",
        "data_szczegolowa": "8 VI 1689",
        "kategoria": "Dokończenie sprzedaży za 160 zł oraz druga sprzedaż zagrody zwanej Kraczkowska przez Stanisława Nawrockiego dla tychże Macieja i Piotra Kępów za 500 zł",
        "osoby_i_podmioty": "Stanisław Nawrocki (były rajca); Maciej Kępa; Piotr Kępa; Matyaszowa Kępina; Szymon Kosiński",
        "kwoty_podatki": "500 zł (cena zagrody Kraczkowska)",
        "opis_pozycji": "1) Dokończenie rezygnacji zagrody Kaczmarskiej za 160 zł przez Stanisława Nawrockiego. 2) Kolejna transakcja z tego samego dnia (8 VI 1689 r.): tenże Stanisław Nawrocki sprzedaje i rezygnuje tymże Maciejowi i Piotrowi Kępom większą zagrodę z domem i ogrodem zwaną Kraczkowska (przy gościńcu sandomierskim) za sumę 500 zł, kwitując z odbioru pieniędzy.",
        "transkrypcja": (
            "[ciąg dalszy rezygnacji za 160 zł]: ...z wszelką mocą... do ksiąg wpisano...\n"
            "Idem eisdem Areolam dictam Kraczkowska vendit Summa Flor. 500.\n"
            "Przed Urzędem SS. oblicznie stanąwszy sławetny Pan Stanisław Nawrocki... dom, ogród y wszelkie przynależytości... przy gościńcu sandomierskim... za summę złotych pięćset w monecie... sprzedał y zrezygnował uczciwym Maciejowi y Piotrowi Kępom... ut supra ad finem."
        ),
        "uwagi": "Wysoka transakcja nieruchomościowa (łącznie 660 zł: 160 + 500 zł).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 46,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 20r (pag. 20)",
        "data_rok": "1689",
        "data_szczegolowa": "8–13 VI 1689",
        "kategoria": "Manifestacja Dziewiątczyny przeciw Pankowej; inkwizycja o bójkę na jarmarku w Urzędowie (Stanisław Paciorek, Szymon Łyżka, Tomasz Kuczyński, Józef Pikuła) z zeznaniem Jakuba Kaczki",
        "osoby_i_podmioty": "Dziewiątczyna; Pankowa; Stanisław Paciorek [Paciorek?]; Szymon Łyżka [Łyżwik?]; Tomasz Kuczyński; Matyasz Górka [Górka?]; Józef Pikuła [Pikut?]; Jakub Kaczka (świadek); Antoni Chmielowski",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Manifestacja Dziewiątczyny przeciw Pankowej o odroczenie sprawy. 2) Obszerny protokół inkwizycji (z 1689 r., w księgach wójtowskich): przed urzędem stawili się Szymon Kosiński [Stanisław Paciorek?], Tomasz Kuczyński i Matyasz Górka, skarżąc się na Szymona Łyżkę, Józefa Pikułę i Stanisława Pikułę o napaść i pobicie na jarmarku w Urzędowie / Modliborzycach w poniedziałek Świąteczny. Pierwszy świadek, pracowity Jakub Kaczka, zeznaje szczegółowo o kłótni przed kramem Antoniego Chmielowskiego i pobiciu kijami przez braci Pikułów.",
        "transkrypcja": (
            "H. Dziewiątczyna ct. Pankowa Manifestatio...\n"
            "Działo się w Kraśniku przed Urzędem Wójtowskim Ławniczym y Radzieckim w księgach naszych po Święcie Zesłania Ducha Ś. Roku 1689.\n"
            "... Stanisław Paciorek, Szymon Kosiński, Tomasz Kuczyński y Matyasz Górka... przeciw Szymonowi Łyżce y Józefowi Pikule...\n"
            "1 Testis Pracowity Jakub Kaczka... zeznał: W Poniedziałek Świąteczny poszedłem na jarmark do Modliborzyc... przed kramem Antoniego Chmielowskiego... Łyżka uderzył Paciorka... Pikuła porwał kij..."
        ),
        "uwagi": "Paginacja 20; bardzo barwny opis awantury jarmarcznej w Modliborzycach.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 47,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 20v",
        "data_rok": "1689",
        "data_szczegolowa": "13 VI 1689",
        "kategoria": "Dalszy ciąg inkwizycji o bójkę na jarmarku w Modliborzycach: zeznania Stanisława Barana i Stanisława Rzepki",
        "osoby_i_podmioty": "Stanisław Pikuła; Józef Pikuła; Stanisław Paciorek; Szymon Łyżka; Stanisław Baran (z Kłodnicy?, świadek); Stanisław Rzepka (z Batorza/Kalinowa?, świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Kontynuacja zeznań świadków o bójce w Modliborzycach: 1) Zakończenie zeznania Jakuba Kaczki. 2) 2. świadek pracowity Stanisław Baran ze wsi Kłodnicy [?] potwierdza, że na jarmarku w Modliborzycach Paciorek został otoczony przez Pikułów i Łyżkę. 3) 3. świadek Stanisław Rzepka z Kalinowa [?] opisuje szczegółowo bójkę między Paciorkiem a Łyżką i braćmi Pikułami (uderzenie w głowę aż krew poszła, obrona kija).",
        "transkrypcja": (
            "[ciąg dalszy 1. świadka]: ...Pikuła Stanisław uciekł...\n"
            "2 Testis Pracowity Stanisław Baran... zeznał: w Poniedziałek Świąteczny poszedłem na jarmark do Modliborzyc... widziałem iak Paciorek z Szymonem Łyżką... Pikuła Józef...\n"
            "3 Testis Stanisław Rzepka z Kalinowa [Kalinówki?]... zeznał: w Poniedziałek Świąteczny poszedłem na jarmark do Modliborzyc... Szymon Łyżka uderzył Paciorka..."
        ),
        "uwagi": "Kontynuacja inkwizycji o bójce na jarmarku w Modliborzycach.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 48,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 21r (pag. 21)",
        "data_rok": "1689",
        "data_szczegolowa": "13–17 VI 1689 (Feria 6ta post Octavas Corporis Christi)",
        "kategoria": "Sprawa Tomasza Wójcika z Janem Nowaczkiem; dokończenie inkwizycji o bójkę w Modliborzycach (zeznania Adama Porczyka, Sebastyana Gąski ze wsi Soli i Stanisława Kowalika)",
        "osoby_i_podmioty": "Tomasz Wójcik [Wojak?]; Jan Nowaczek; Paweł Kuna [Kuma?]; Adam Porczyk [Gorczyk?] (ze wsi Modliborzyc, świadek); Sebastian Gąska (ze wsi Soli/Polichny?, świadek); Stanisław Kowalik (świadek); Szymon Łyżka; Józef Pikuła",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja z 17 VI 1689 r. (piątek po oktawie Bożego Ciała): sprawa Tomasza Wójcika przeciw Janowi Nowaczkowi o porwanie na ulicy i zwrot należności (wzmianka o Pawle Kunie). 2) Dalszy ciąg inkwizycji z Modliborzyc: 4. świadek pracowity Adam Porczyk z Modliborzyc, 5. świadek pracowity Sebastian Gąska ze wsi Polichny [Soli?] oraz 6. świadek Stanisław Kowalik zeznają o udziale Szymona Łyżki i braci Pikułów w bójce z Paciorkiem.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Octauas Festi Smi Corporis Christi 1689 [17 VI 1689].\n"
            "Inter H. Thomam Wójcik [Wojak?] Actorem ct. H. Ioannem Nowaczek.\n"
            "W sprawie między aktorem Tomaszem Wójcikiem... a Janem Nowaczkiem... o Paweł Kuna...\n"
            "Continuatio Inquisitionis in causa Paciorek:\n"
            "4 Testis Pracowity Adam Porczyk [Gorczyk?] de Villa Modliborzyce... zeznał...\n"
            "5 Testis Pracowity Sebastian Gąska de Villa Polichna [Sól?]... zeznał...\n"
            "6 Testis Stanisław Kowalik... zeznał..."
        ),
        "uwagi": "Paginacja 21; łącznie 6 świadków w sprawie modliborzyckiej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 49,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 21v",
        "data_rok": "1689",
        "data_szczegolowa": "17–20 VI 1689 (Feria Secunda post Octavas Corporis Christi)",
        "kategoria": "Kontumacja Jakuba Dubayczyka z instancji Żyda Moszka; spór Jakuba Lisa z Witobkiem, Dudkiem i Wolakiem o drogę; sprawa Żyda Jakuba Koptoma z Jackiem Maziarzem o 28 zł; sprawa sukcesorów Smosnowskiego",
        "osoby_i_podmioty": "Jakub Dubayczyk [Dubaczyk?]; Moszek Lejbowicz (żyd); Jakub Lis; Jan Witobek; Andrzej Dudek; Andrzej Wolak; Paweł Surka [Sówka?]; Wojciech Skubisz; Tomasz Żebik [Dębicki?]; Jakub Koptom (żyd); Jacek Maziarz [Małysz?]; sukcesorowie Jakuba Smosnowskiego",
        "kwoty_podatki": "28 zł (zapis Koptoma)",
        "opis_pozycji": "1) Kontumacja Jakuba Dubayczyka z instancji Żyda Moszka Lejbowicza. 2) Sesja z 20 VI 1689 r. (poniedziałek po oktawie Bożego Ciała): skarga Jakuba Lisa przeciw sąsiadom — Janowi Witobkowi, Andrzejowi Dudkowi, Andrzejowi Wolakowi, Pawłowi Surce, Wojciechowi Skubiszowi i Tomaszowi Żebikowi — o zaoranie miedzy i starej drogi. 3) Sprawa Żyda Jakuba Koptoma przeciw Jackowi Maziarzowi o 28 zł długu z zastawu sprzed 10 lat (dylacja do czwartku). 4) Odroczenie sprawy sukcesorów śp. Jakuba Smosnowskiego i ponowna kontumacja Jakuba Dubayczyka z instancji Moszka Żyda.",
        "transkrypcja": (
            "H. Iacobus Dubayczyk [Dubaczyk?] ex instantia Infidelis Moszko Lejbowicz contumax...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Octauas Festi Smi Corporis Christi 1689 [20 VI 1689].\n"
            "Inter H. Iacobum Lis Actorem ct. HH. Ioannem Witobek, Andream Dudek, Andream Wolak, Paulum Surka, Albertum Skubisz, Thomam Żebik & alios...\n"
            "Skarżył się aktor o zaoranie miedzy y dawney drogi...\n"
            "Inter Infidum Iacobum Koptom ct. H. Hiacinthum Maziarz [Małysz?].\n"
            "Skarżył się aktor na pozwanego o zł 28...\n"
            "Inter eosdem Successores olim Iacobi Smosnowski...\n"
            "H. Iacobus Dubayczyk ex instantia Infidelis Moszko Iudaei contumax..."
        ),
        "uwagi": "Zbiorowy spór graniczny sąsiadów z Jakubem Lisem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 50,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 22r (pag. 22)",
        "data_rok": "1689",
        "data_szczegolowa": "20 VI 1689",
        "kategoria": "Sprawa Tomasza Wójcika z Janem Nowaczkiem; wyrok rajcy Szymona Kosińskiego z Maciejem Kaczką; obligacja na 30 zł między Stanisławem Taraszkiem z żoną Katarzyną Jurkówną a Pawłem Turkiem i Szymonem Krysikiem",
        "osoby_i_podmioty": "Tomasz Wójcik; Jan Nowaczek; Szymon Kosiński (rajca); Maciej Kaczka [Paczka?]; Stanisław Taraszek; Katarzyna Jurkówna (żona Stanisława Taraszka); Paweł Turek (brat Katarzyny?); Szymon Krysik [Krysiak?]; Wojciech Taraszek; Tomasz Taraszek (zm., teść?); Lewek (żyd, zm.)",
        "kwoty_podatki": "2 zł kary; 30 zł długu + 1 zł 15 gr odsetek rocznych",
        "opis_pozycji": "1) Sprawa Tomasza Wójcika przeciw Janowi Nowaczkowi o pobicie i należność. 2) Wyrok w sprawie rajcy Szymona Kosińskiego przeciw Maciejowi Kaczce o zniewagę i kłótnię (kara 2 zł na ratusz). 3) Obligacja długu: Stanisław Taraszek z żoną Katarzyną Jurkówną (córką śp. Stanisława Turka, z pomocą Pawła Turka) w asystencji Szymona Krysika i Wojciecha Taraszka zapisują dług 30 zł po śp. Żydzie Lewku z rocznym czynszem 1 zł 15 gr na kwaterze roli dziedzicznej.",
        "transkrypcja": (
            "Inter H. Thomam Wójcik ct. H. Ioannem Nowaczek...\n"
            "Inter F. Simonem Kosiński Proconsulem ct. H. Mathiam Kaczka [Paczka?]...\n"
            "H. Stanislaus Taraszek et Catharina Jurkówna Coniuges cum H. Paulo Turek...\n"
            "Do Urzędu y Akt SS. oblicznie przyszedłszy uczciwa Katarzyna Jurkówna niegdyś Stanisława Turka córka... z małżonkiem swoim Stanisławem Taraszkiem... zapisuią summę złotych trzydziestu... z prowizyą po zł 1 gr 15 na rok... na kwaterze roli dziedziczney..."
        ),
        "uwagi": "Paginacja 22; ostatni skan Partii 2 J25.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25, f"Oczekiwano 25 skanów, jest {len(new_scans)}"
assert [s["nr_skanu"] for s in new_scans] == list(range(26, 51))

data.extend(new_scans)
assert len(data) == 50, f"Oczekiwano 50 skanów, jest {len(data)}"

with open("main_data_j25_part2.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j25_part2.json:", len(data), "skanów.")
