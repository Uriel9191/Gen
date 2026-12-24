#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 30 (skany 26-50 z 176, pag. 10v-22, rok 1734).
Łączy rekordy Partii 1 (#1-#25) z nowymi rekordami (#26-#50) do main_data_j30_part2.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part1.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

records_part2 = [
    {
        "nr_skanu": "26",
        "pagina": "pag. 10v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Matyjasz Fruga [Matyasz Fruga]; Michał Grymuta; Mikołaj Okun [Mikołay Okun]; "
            "Antoni Szulciński (świadek); Maryanka [Maryanka?]; "
            "Maryaszowa Frudzyna [Maryaszowa Frudzyna?]; Rochla [Rochla?]; "
            "Stanisław Sidaczyk (obdukant); Marcin Łaszkowicz (pozwany); "
            "Szymonowa Synkowiczowa (pozwana)"
        ),
        "kategoria": "Inkwizycja / Obdukcja / Protestacja",
        "opis_sprawy": "Cztery wpisy z początku 1734 r.: 1) dokończenie zeznania o słowach Mikołaja Okunia przeciw Michałowi Grymucie oraz zeznanie Antoniego Szulcińskiego; 2) przyznanie się Maryaszowej Frudzyny do wrzucenia słoninki z garncem w studnię Rochliną; 3) obdukcja ran Stanisława Sidaczyka (włosy wytargane, twarz przebita do zębów, dwa palce lewej ręki skaleczone) z obwinieniem Marcina Łaszkowicza; 4) protestacja Matyasza Frugi przeciw Szymonowej Synkowiczowej o posądzenie o kradzież żupana i wina z winiarni.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "10v\n"
            "[...] y mowię Matyaszowi Frugie żeby niech prosi Pana Boga Michał Grymuta aby mnie diabli wzięli gdyż ja nie czynił tak złego jako Jego Ojciec.\n"
            "2dus Testis Uczciwy Antoni Szulciński zeznał żem słyszał u Maryanki co mowił Mikołay Okun na Michała Grymutę że to on to ale nie wiem z jakiej racyi gdyż było wiele ludzi a do tego był podpiły.\n"
            "Sub Eodem Actu\n"
            "Uczciwa Maryaszowa Frudzyna przyznała się że wrzuciła słoninkę z garncem w studnią Rochliną.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi die Sabbathi 1734 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Stanisław Sidacz[yk] także pokazał rany: głowę z włosow wytarganą na lewey stronie pod wąsem kijem twarz przebitą do zębów na wylot, na średnim palcu na członku średnim raz czyli zbity czyli zębami zgryziony, na lewey ręce dwa palce skaleczonych ieden lewy drugi pierścieniowy lewy dużo w samey przegięcinie skaleczony y przecięty do kości. Obducens ustękami na barki y prawie na wszystko ciało od pobicia któremu pobiciu daie winę Marcinowi Łaszkowiczowi że Obducentowi w Bramie na drodze zastąpił y gdyby insi ludzie nie przybiegli byli to by mogło było więcey dostać.\n"
            "Sub Eodem Actu\n"
            "Personaliter stanąwszy U. Matyasz Fruga solennie się protestował przeciw U. Szymonowey Synkowiczowey że zadała protestantowi ze sklepu żupan y wino co z tego winiarni na co takie zadanie protestantowi ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "27",
        "pagina": "pag. 11",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Kazimierz Stachowicz (protestujący); Mikołaj Okun (cechmistrz szewski, pozwany); "
            "Michał Grymuta; Augustyn Piotrowczyk (wnioskodawca); "
            "Leyzor Dawidowicz [Niewierny Leyzor Dawidowicz] (świadek); "
            "Wojtek Strażnik Miejski [Wojciech Strażnik]; "
            "Jędrzej Kowalczyk (syn Jakuba Kieliszka); Jakub Kieliszek (nieboszczyk, kołodziej)"
        ),
        "kategoria": "Protestacja / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z marca 1734 r.: 1) protestacja Kazimierza Stachowicza przeciw cechmistrzowi Mikołajowi Okuniowi (w Środę Popielcową), który mając spór z Michałem Grymutą o pieniądze cechowe, zaprosił go do domu, pobił po twarzy i za włosy targał przy udziale synów; 2) początek inkwizycji na instancję Augustyna Piotrowczyka — zeznanie Żyda Leyzora Dawidowicza o nocnym przyjściu strażnika Wojtka, Jędrzeja Kowalczyka (syna kołodzieja Jakuba Kieliszka) i trzeciego towarzysza po wódkę i śledzie.",
        "kwoty_i_podatki": "kilka groszy utargu",
        "transkrypcja": (
            "11.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 4ta ipso die Cinerum Proxo 1734 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Kazimierz Stachowicz solennie protestował przeciw Sławetnemu Mikołajowi Okuniowi Cechmistrzowi Kunsztu Szewskiego ktory zapomniawszy bojaźni Bożey y miłości bliźniego mając dawną asyą przeciw Sławetnemu Michałowi Grymucie o niewyrachowanie się z pieniędzy cechowych o ktore pieniądze był Dekret. Zaprosiwszy Kazimierza Stachowicza do swego domu kilka razy dał protestantowi w policzek y za włosy targał nawet synowie jego wrzucili go y zbił na co świadectwo ma protestant.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum Annuntiationis Beatissimae Virginis Mariae Proxo 1734 A[nn]o\n"
            "Na Instancyą Uczciwego Augustyna Piotrowczyka wysłuchana iest Inkwizycya\n"
            "1mus Testis Niewierny Leyzor Dawidowicz zeznał że przyszedł Wojciech Bojek Strażnik Miejski do mnie po północku począł kołatać y kołatał mówiąc że otwórzcie Panie Leyzor ma cie piwo y wódkę jam po głosie jego poznawszy rzekłem mu albo by za dnia nie miał czasu zabawić się a On odpowiedział otwórz nam to zawadzi co kilka groszy utargujesz w tym się odezwał innym otwórz Jędrzej Kowalczyk z Bojkami otwórz dam ci zaraz bity zaraz. Jam otworzył y weszło ich trzech dwóch y Strażnik trzeci ieden Jędrzej Kowalczyk syn nieboszczyka Jakuba Kieliszka kołodzieja w tym sobie kazali dać wódki kwaterkę potym prosili o śledzia y o chleb..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "28",
        "pagina": "pag. 11v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Leyzor Dawidowicz; Wojtek Strażnik [Wojciech Bojek Strażnik]; "
            "Jędrzej Kowalczyk; Mikołaj Biegańczyk [Mikołay Biegańczyk]; "
            "Pietrak; Dawid; Szyja [Szyja?]; Judka; Rochla [Rochla?]"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Ciąg dalszy inkwizycji na instancję Augustyna Piotrowczyka: dokończenie zeznania Leyzora Dawidowicza (kwaterki wódki, półgarnca piwa, 4 śledzie, zaśnięcie Jędrzeja Kowalczyka) oraz obszerne zeznanie drugiego świadka — strażnika miejskiego Wojciecha Bojka (Wojtka) o nocnej wędrówce z Mikołajem Biegańczykiem, Jędrzejem Kowalczykiem, Pietrakiem i Dawidem przez domy Szyi, Judki i Rochli z piciem miodu i gorzałki.",
        "kwoty_i_podatki": "4 śledzie, kwaterki wódki, półgarnca piwa, flasza miodu i półgarnca gorzałki",
        "transkrypcja": (
            "11v\n"
            "[...] potym kazali dać kwaterkę drugą y piwa półgarnca y Żydowi dali śledziów Nro 4 potym znowu kazali sobie dać dwa śledzie iednego ziedli a drugiego schowali, potym zaś jak mi pieniądze liczyli za wódkę śledzie chleb y piwo wespoł się składali widziałem u nich w workach pieniądze potym prosił mnie o słomę Jędrzej Kowalczyk abym mu ją przyniosł słomy przyniosłszy Kowalczyk położył się a ten z nich odszedł potym się wrócił wedle niego alem tego nie słyszał kiedy odeszli tylko słomę zdybał.\n"
            "2dus Testis Wojtek Strażnik to zeznał że siedziałem pod Szyią przyjechał z Lublina Mikołay Biegańczyk y składał przyszli do mnie Jędrzej Kowalczyk y Pietrak spytali się mnie kto tu siedzi odpowiedziałem że ja a też to Wojciechu póydziesz z nami napić się jam odpowiedział że już Żydzi śpią my najdziemy gdzie świecą a Dawid przyszedłszy do mnie rzekł póydź jeno bo mi cię potrzeba poszedłem za nim do Izby u Szyi w komórce sobie nieświeciło się y kazał mi sobie usiąść a On poszedł z Izby ja siedząc nie wiedząc czego mówiłem sam do siebie że pewnie On u tych [...] drugich sol kupnie ja poszedłszy do sieni nazad tam się świeciło y słyszałem co się z Żydowską sprzeczają mówiąc do Żydowskiej ponieważ żeś nie kontenta zaraz to my tamtego patrzyć będziemy co raf. tu do ciebie zaprowadził y potym poszedłem do Judy y słuchał pod oknem co tam gadali y mnie iść kazał do Rochli y tam słyszałem że się sprzeczali o flaszę miodu y półgarnca gorzałki ja poszedłszy do Rochli y wróciłem się aż Oni idą y wyjąwszy flaszę gorzałki z zapazuchy poczęstowali mnie y tak mi mówili ieżeli by co jak przypadło to nie powiaday o nas y nie kazali ktorym obiecałem że nie powiem potym mając gorzałkę tabaki się im zachciało..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "29",
        "pagina": "pag. 12",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Wojtek Strażnik; Śmigielski Żyd; Jędrzej Kowalczyk; "
            "Mikołaj Biegańczyk (świadek); Dawid; Augustyn Piotrowczyk; "
            "Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); "
            "Józef Łaszkowicz (ławnik); Andrzej Sadowski (pisarz); "
            "Kazimierzowa Solecka (wdowa, aktorka); Mosko Gorajski (pozwany)"
        ),
        "kategoria": "Inkwizycja / Wizja urzędowa / Dylacja",
        "opis_sprawy": "Cztery wpisy z marca 1734 r.: 1) dokończenie zeznania Wojtka Strażnika o wizycie u Żyda Śmigielskiego (3 gorzałki, 3 piwa, 4 śledzie); 2) zeznanie Mikołaja Biegańczyka o wozie w sieni i wychodzeniu Dawida do kramnic; 3) wizja urzędowa sieni i wyłupanych ulów na instancję Augustyna Piotrowczyka (8 starych i 2 młode ule, z których Żydówka kupiła w nocy miód z plastrami); 4) początek sprawy wdowy Kazimierzowej Soleckiej przeciw Moskowi Gorajskiemu o zaginioną pierzynę.",
        "kwoty_i_podatki": "3 gorzałki, 3 piwa, 4 śledzie; 8 starych i 2 młode ule miodu",
        "transkrypcja": (
            "12.\n"
            "[...] poszliśmy do Śmigielskiego Żyda tam Żyd poszedł do Leyzora y kazali mi kołatać jam kołatał y otworzył ale mu obiecywał Jędrzej Kowalczyk szóstak bity tam siedm sobie kazali dać trzy gorzałki kwaterki trzy piwa półgarnca y mnie dali śledziów 4.\n"
            "3tius Testis Uczciwy Mikołay Biegańczyk to zeznał że w nocy nie wiem jak długo w noc było przyjechałem z Lublina y zastaliśmy otworzone drzwi wrota y wjechałem do sieni po tym cofnąłem wóz y do Izby poszedłem wyszedłszy z Izby aż otworzone drzwi zdybałem y obaczyliśmy że nam z woza nic nie zginęło sukno odkręcając y składając z woza tom widział że do czwartego razu wychodził Dawid na miasto do kramnic y z miasta do kramnic.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Augustyna Piotrowczyka żądając po dwa razy Urzędu deputowani naprzód na rewizyą do sieni szukania miodu Sław: Mężowie Szymon Marszałek Andrzej Zdybiowicz Burmistrze Jozef Łaszkowicz Ławnik Andrzej Sadowski Pisarz y przy woytach trzech przedmieyskich ktorzy widzieli miod w fasie jego prawdziwy jako się Żydówka przyznała że kupiła w nocy y z tego miodu z plastrami wzięła na znak śrebel gury od plec jako są pszczoły wyłupane. Powtórna była Wizya do Ulow wyłupanych ktorych widzieli Ośm Starych ze szczętem wyłupanych młodych dwoie zepsutych z ktorych nic nie będzie gdyż nie było miodu ale kijem pospychali w nie.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 6ta post Festum Beatissimae Virginis Mariae Proxo 1734 Anno\n"
            "W Sprawie y Akcyey między Kazimierzową Solecką Wdową Aktorką a Pozwanym Moskiem Gorajskim ato ratione zginienia pierzyny Aktorce zastawney grabieżow wziętey ktory sprawie daie się dylacyą do Poniedziałku blisko przyszłego aby świadectwo..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "30",
        "pagina": "pag. 12v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Kazimierzowa Solecka (wdowa); "
            "Matyjasz Fruga [Matyasz Fruga] (protestujący); "
            "Stanisław Wilczyński [Stanisław Młynarz] (młynarz podmiejski, pozwany); "
            "Marcin (pasierb młynarza Stanisława); Adam Sołoniak; Michał Sołoniak"
        ),
        "kategoria": "Protestacja / Taksa zboża (Targ śródpostny)",
        "opis_sprawy": "Trzy wpisy z marca 1734 r.: 1) dokończenie dylacji w sprawie pierzyny Kazimierzowej Soleckiej; 2) protestacja Matyasza Frugi przeciw młynarzowi podmiejskiemu Stanisławowi Wilczyńskiemu o zniewagę i rzucenie półgarncówką niemal do krwi, przy okazji próśb pasierba Marcina o wpisanie do cechu szewskiego (u Adama lub Michała Sołoniaka); 3) Targ śródpostny różnego zboża z 1734 r. (pszenica ozima 6 zł 15 gr, jara 4 zł 10 gr, żyto 3 zł, jęczmień z tatarką 2 zł, owies 1 zł 20 gr, groch 6 zł).",
        "kwoty_i_podatki": "Targ śródpostny: pszenica ozima 6 zł 15 gr, jara 4 zł 10 gr, żyto 3 zł, jęczmień/tatarka 2 zł, owies 1 zł 20 gr, groch 6 zł",
        "transkrypcja": (
            "12v\n"
            "[...] dowod stawiła Kazimierzowa Solecka jaka ta pierzyna była jak miękkiej wielka była y czyli poszwy całe były.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da ante Dominicam Oculi Proxima 1734to Anno\n"
            "Przed tenże Urząd osobiście stanąwszy Uczciwy Matyasz Fruga uczynił solenną protestacyą przeciw Uczciwemu Stanisławowi Młynarzowi ktory protestanta słowy nieuczciwemi lżył y rzucił ciśnąwszy na niego półgarcówką za łokciem prawie mu do krwi nie uczynił że ten raz był drwią zaderwawiony. A z tey okazyi to się między niemi stało pobicie y hałas że uprosił pasierb Stanisława Młynarza Podmieyskiego aby protestant do kunsztu szewskiego jego zaciągnął aby mógł być zapisanym y o to tenże pasierb imieniem Marcin prosił pomienionego protestanta żeby był zapisanym czyli to albo u Adama czyli u Michała Sołoniakow z czego się między niemi hałas stanął y ma świadectwo protestant jako na niego pomieniony Stanisław Wilczyński Młynarz jego konfundował y półgarcówką na niego cisnął.\n"
            "Targ Srodopostny rożnego Zboża Pszenica Ozimia była bardzo piękna po złotych sześć gr Nro 15 Jara pszenica piękna po złotych cztery gr 10 Żyto Ozime y Jare w iedney cenie po złotych trzy Jęczmień z Tatarką w iedney cenie po złotych dwa Owies po złotym iednym y gr Nro 20 Groch po złotych sześć korzec ieden bardzo piękny y nierdzawy ten targ jest zapisany w Roku 1734tym."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "31",
        "pagina": "pag. 13",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Mikołaj Grymek (szafarz, wnioskodawca); "
            "Kazimierz Tokarczyk (świadek); Jan Fijałkowicz; "
            "Rochla [Rochlina?]; Franciszek Kowal; "
            "Franciszek Kosidło (świadek); "
            "Jakub Gorajskiego syn [Niewierny Jakub Gorajskiego syn] (świadek); Lewkowic"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Inkwizycja z piątku przed Niedzielą Palmową 1734 r. na instancję szafarza Mikołaja Grymka w sprawie bójki z Janem Fijałkowiczem na podsieniu u kramnic: zeznania Kazimierza Tokarczyka (o uderzeniu w gębę i wyrwaniu podstawki spod kramnicy), Franciszka Kosidły oraz początek zeznania Żyda Jakuba syna Gorajskiego spod sklepu Lewkowica.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "13.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta ante Dominicam Passionis Proxima 1734 Anno\n"
            "Na instancyą Sław: Mikołaia Grymka Szafarza wysłuchana iest Inkwizycya.\n"
            "1mus Testis Uczciwy Kazimierz Tokarczyk to zeznał Sub Juramento pectorali iż Jan Fijałkowicz y z Grymkiem poszli się przymowiać na podsieniu u kramnic ktore słowa Jan Fijałkowicz te mowił w niwecz nas obracają jako Oni nas w niwecz obracają tak my ich będziemy w tym Mikołay Grymek rzekł te słowa do niego day pokoy a to byś lepszą składkę oddał w tym Fijałkowicz odpowiedział albo ci to rzekł woytowi dawno ty na mnie siedzisz aż Grymek rzekł do niego czyś ty pijany czy nie day mi pokoy, Fijałkowicz rzekł ty psie albo się ciebie boję albo mnie bić będziesz za ktore słowa Grymek uderzył go w gębę y poszedł do Izby Fijałkowicz wziąwszy podstawkę z podkramnicy y zastawiwszy się w sieni u drzwi ktory podstawek Żydzi mu odebrali potym po wydarciu podstawka połamał łokieć Rochlinie y przyszedł do Izby zanim Grymek się zpytał czego takowego ty w tym leżem przyszedłeś a w tym dał mu złapawszy za kij w gębę y czuprynę pochwycił y popchnął ku drzwiom więcej się nie bawiąc szedłem do chałupy z Franciszkiem Kowalem y gwałt słyszeliśmy co Fijałkowicz wołał do ktorego Fijałkowicza przyszedłszy ja y z Franciszkiem Kowalem nikogo nie zastałem u niego tylko On w błocie leżał a gwałtu wołał.\n"
            "2dus Testis Sław. Franciszek Kosidło sub Juramento na Urząd swoy haec formalia recognovit.\n"
            "3tius Testis Niewierny Jakub Gorajskiego syn to zeznał żem szedł z Ratusza aż idzie siedział człowiek pod sklepem Lewkowica..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "32",
        "pagina": "pag. 13v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Jakub Gorajskiego syn; Mikołaj Grymek; Krzysztof Grymek; "
            "Tomek Młynarczyk [Tomasz Młynarczyk] (świadek); Rochla; "
            "Maryanka Wdowa [Niewierna Maryanka Wdowa] (aktorka); "
            "Stanisław Kilianek (pozwany); Jan Fijałkowicz (aktor)"
        ),
        "kategoria": "Inkwizycja / Dylacja / Dekret",
        "opis_sprawy": "Trzy wpisy z wiosny 1734 r.: 1) dokończenie zeznania Jakuba syna Gorajskiego (o obydwu Grymkach u Rochli) oraz zeznanie 4. świadka Tomasza Młynarczyka o bójce Jana Fijałkowicza z Mikołajem Grymkiem i odebraniu podstawka przez Żydów; 2) sprawa Maryanki Wdowy przeciw Stanisławowi Kiliankowi o 4 zł 7 gr długu z dawnego dekretu i 6 gr spornych (nakaz oddania po jarmarku kwietnim); 3) początek dekretu w sprawie Jana Fijałkowicza przeciw Mikołajowi Grymkowi.",
        "kwoty_i_podatki": "4 zł 7 gr (dług Kilianka Maryance Wdowie); 6 gr (sporne)",
        "transkrypcja": (
            "13v\n"
            "[...] tego z kijem nie wiedziałem kto by siedział rzekłem niech będzie pochwalony Pan Bóg y przyszedłem do Rochli zastałem Grymkow y Tomka Młynarczyka y rzekłem do nich iż się tam coś za ołtarz podkramnicą siedzi z kijem oni wyszli ale tego nie widziałem żeby go ścigał ktory z Grymkow albo bił tylko co mu kij pod kramnicą wydarł gdyż Obadwa Grymkowie byli w kupie wraz stali ze mną pod kamienicą.\n"
            "4tus Testis Tomasz Młynarczyk zeznał żem nie był z początku y nie wiem z kąd się okazyą wzięła tylkom to widział że go Grymek Mikołay w gębę uderzył potym z kijem to iest z podstawkiem od kramnicy przyszedłszy do sieni ten siełma kanalia za co mnie od tego uderzył [...] ja jego za moie raz zabił y to zeznał że go dwa razy w gębę uderzył Grymek ale już z drugim kijem do Izby przyszedł był gdyż mu podstawek Żydzi wydarli tego m[nie] nie widział żeby bili Grymkowie na dworze Fijałkowicza albo się ktory za nim pognał gdyżem nierychło wyszedł na Dwor.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Niewierną Maryanką Wdową Aktorką a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione długu przyznanego złotych cztery z dawnego dekretu y gr 7 sprzecznych złotych sześć y gr 1 Sąd nakazuie aby pozwany oddał po Jarmarku kwietnim złotych cztery y gr 7 a co zaś sprzecznych iest zło: 6 gr Sąd daie dyllacyą aż po świętach aby się tak Aktorka jako y pozwany dobrze porachowali.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Janem Fijałkowiczem Aktorem a Pozwanym Sław: Mikołajem Grymkiem ato ratione pobicia Aktora y pokrwawienia jego ponieważ że z Inkwizycyi listu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "33",
        "pagina": "pag. 14",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Marcin Okulski (przysięgły z Opola); Jan Fijałkowicz (aktor); "
            "Mikołaj Grymek (pozwany); Krzysztof Grymek (pozwany)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": "Dokończenie dekretu w sprawie Jana Fijałkowicza przeciw Mikołajowi i Krzysztofowi Grymkom: po okazaniu obrażeń przed przysięgłym z Opola Marcinem Okulskim sąd nakłada na braci Grymków i aktora grzywny (Sądowi, do Kaplicy Matki Najświętszej Różańcowej i na Zamek), a Fijałkowicza skazuje dodatkowo na 7 dni wieży za krzykliwe odgrażanie się kijem i lżenie.",
        "kwoty_i_podatki": "grzywny (Sądowi, do Kaplicy Matki Najświętszej Różańcowej i na Zamek); 7 dni wieży dla Jana Fijałkowicza",
        "transkrypcja": (
            "14.\n"
            "[...] Imć Pana Marcina Okulskiego y Samego Osoby ad praesens do Sądu Opolskiego przysięgłego Kraśnickiego przybywszy z ust swoich zeznał jako pomienionego Aktora z czeladnikiem swoim zbroił. Ktorego wziąwszy do stancyi swoiey widział że skrwawionego na twarzy posiniałego oczy popodbijane. Więc uważając Okrutnych Stron przeciwko sobie zawzięte słowa któremi się publicznie szkalowali jako się z Inkwizycyi pokazało. Sąd tedy Ninieyszy nakazuie aby pozwani bracia rodzeni dali Aktorowi za jego cierpliwość także pozwani jako y Aktor Strona Stronie po grzywnie to jest Mikołay Grymek grzywnę iedną Krzysztof Grymek 1 także Sądowi do Kaplice Matki Nayswiętszey Rożańcowej jako y na Zamek y stronie Aktorowey. Aktor zaś pozwanym po grzywnie y do Kaplice Nayswiętszey Panny Rożańcowej jako y Sądowi y na Zamek Grzywnę, a że zaś za jego publikę exorbitantnie szkalowanie od powieści przeciwko Mikołajowi Grymkowi y porywanie się do bićej kijem. Więc za to Sąd ninieyszy nakazuie aby pomieniony Aktor sine Intromissione ab Actu hodierna die zasiadł na wieżę w ktorym więzieniu powinien expleri dni totalnych siedm y z tego więzienia nie ma schodzić poko zadość tak Stronie Sądowi Kościołowi Zamkowi zadość nie uczyni. Grymkowie zaś pod takąż parą y przy ześciu Aktora swego soluty Grzywny y deprekacyą między sobą przy Urzędzie uczynić powinni będą inquantum by zaś strona przeciwko stronie w niedosyć uczynieniu manifestowała się w dalszym processie odpowiedzieć ma."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "34",
        "pagina": "pag. 14v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (burmistrz obejmujący); Andrzej Zdybiowicz (burmistrz ustępujący); "
            "Marek Jozefowicz [Niewierny Marek Jozefowicz]; Jan Kępa Stary (nieboszczyk); "
            "Jan Jazdyk; Mikołaj Okun (cechmistrz starszy); Stanisław Sidacki (cechmistrz młodszy); "
            "Kazimierz Adamski"
        ),
        "kategoria": "Elekcja prezydencji / Taksa zastawów / Manifest cechowy",
        "opis_sprawy": "Cztery wpisy z kwietnia i maja 1734 r.: 1) objęcie prezydencji przez Szymona Frankiewicza od Andrzeja Zdybiowicza (19 IV 1734); 2) taksa 5 łokci granatowego sukna na spodnie po nieboszczyku Janie Kępie Starym, zastawionego przez Marka Jozefowicza w 8 zł (po 88 niedzielach wycenione na 10 zł 25 gr); 3) taksa granatowego żupana z 24 guzikami cynowymi Jana Jazdyka za 9 zł; 4) manifestacja 8 braci cechu szewskiego przeciw cechmistrzom Mikołajowi Okuniowi i Stanisławowi Sidackiemu o skasowanie dekretu przeciw Kazimierzowi Adamskiemu.",
        "kwoty_i_podatki": "8 zł (zastaw sukna J. Kępy) / taksa 10 zł 25 gr; 9 zł (taksa żupana J. Jazdyka)",
        "transkrypcja": (
            "14v\n"
            "Dnia 19 Aprilis 1734 Roku Odebrał Sław Szymon Frankiewicz Prezydencyą od Sław Andrzeja Zdybiowicza.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta post Festa Solennia Resurrectionis Christi Domini 1734 Anno\n"
            "Przed tymże Urzędem prezentował Niewierny Marek Jozefowicz Sukna Granatowego podczarnego na spodnie łokci pięć przykładu ktore sukno już po zszywane poły róg zastawił Nieboszczyk Jan Kępa Stary według powieści Marka Jozefowicza w złotych ośmiu do dziś dnia iest już Niedziel Nro 88 to sukno iest otaksowane po złotych dwa gr Nro 5 facit zło: 10 gr 25.\n"
            "Sub Eodem Actu\n"
            "Taxa Żupana Granatowego należycie wytartego Sznorek Włoskowy Guziki Cynowe Nro 24 ten Otaksowany za złotych Nro 9 ktory leżał lat pułtora ten żupan był Jana Jazdyka.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 3tia post Festum Inventionis Sanctae Crucis 1734 Anno\n"
            "Przed tymże Urzędem manifestowali się Osmiu braci z Cechu Kunsztu Szewskiego przeciw Sławetnym tegoż kunsztu to iest Mikołajowi Okuniowi y Stanisławowi Sidackiemu Cechmistrzom Starszemu y Młodszemu iż według dekretu jaki był ferowany z Młodszych braci przeciw Kazimierzowi Adamskiemu ktory był uderzył Sław..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "35",
        "pagina": "pag. 15",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Antoni Szulciński; Stanisław Sidacki; Mikołaj Okun; "
            "Augustyn Piotrowczyk (aktor); "
            "Stanisław Ścibor [Stanisław Syciej / Ścicior?] (pozwany); "
            "Katarzyna Piotrowczykowa (siostra aktora, żona pozwanego); "
            "Pinkwas Dawidowicz (starozakonny, obywatel kraśnicki)"
        ),
        "kategoria": "Manifest cechowy / Dekret / Prośba o pomiar gruntu",
        "opis_sprawy": "Trzy wpisy z maja 1734 r.: 1) dokończenie manifestacji braci szewskich przeciw cechmistrzom z apelacją do sądów radzieckich (wzmianka Antoniego Szulcińskiego); 2) dekret w sprawie Augustyna Piotrowczyka przeciw szwagrowi Stanisławowi Ściborowi i siostrze Katarzynie Piotrowczykowej o dług 26 zł zapisany na karcie, z jednoczesnym użytkowaniem ogrodu Rymarczykowskiego i stajka pola za czynsz dworski (1 zł 1 gr rocznie); 3) prośba Żyda Pinkwasa Dawidowicza o wymierzenie gruntu za parkanem na skład drzewa.",
        "kwoty_i_podatki": "26 zł (dług na karcie); 1 zł 1 gr (czynsz dworski roczny z ogrodu i stajka)",
        "transkrypcja": (
            "15.\n"
            "[...] Uczciwego Antoniego Szulecińskiego Tenże dekret pomienioni Pan Cechmistrz y Podcechmistrz skassowali ktory manifestantowie z Appellacyą do Radzieckich Sądow udali się o co iterum atque iterum manifestowali się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum Sancti Servatij 1734to Anno\n"
            "W Sprawie y Akcyey między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym U: Stanisławem Ściborem y Małżonką Jego Katarzyną Piotrowczykowską Siostrą Aktora ktorzy to pozwani zaciągnęli u pomienionego Aktora według Karty dawno na siebie y przyznania ich że zaciągnęli na pilną potrzebę swoią w ktorey karcie było opisano że w złotych dwudziestu sześciu y do oddania tych pieniędzy puścili pozwani Aktorowi Ogrod Rymarczykowski wedle Ogroda Hadzikowskiego y na Zazarzeczu pola stajko iedno do tego że mieli pozwani płacić czynsz dworski jak z ogroda y z stayka co według karty opisania się słowa swego nie dotrzymali gdyż przez lat siedm czynsz płacił po złotemu y groszu jednemu. Sąd Ninieyszy sprawy między Stronami przesłuchawszy nakazuie aby pozwani na przyszły Rok co rocznie czynsz za ten płacili dworski y stayko to które zasiewał aby od tego Aktu co koronie zasiewał dotąd poko wyżey wyrażona Summa oddana nie będzie co Ninieyszym Dekretem nakazuiemy aby w niwczym nie przeszkadzał pozwany z swą Małżonką jako w ogrodzie tak w tym stayku.\n"
            "Sub Eodem Actu\n"
            "Widząc ciężką krzywdę w tym Starozakonnego Pinkwasa Da-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "36",
        "pagina": "pag. 15v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Pinkwas Dawidowicz; Jan Sobczyk [Jan Sobczyk?] (ze wsi Księżej Rzeczycy, aktor); "
            "Jędrzej Pionek (pozwany)"
        ),
        "kategoria": "Pomiar gruntu / Dekret",
        "opis_sprawy": "Dwa wpisy z maja 1734 r.: 1) zakończenie pomiaru gruntu za starym parkanem dla Pinkwasa Dawidowicza na skład drzewa bez uszczerbku gruntu gromadzkiego (18 łokci wzdłuż od słupa, 12 łokci w poprzek); 2) dekret w sprawie pracowitego Jana Sobczyka ze wsi Księżej Rzeczycy przeciw uczciwemu Jędrzejowi Pionkowi o bezpodstawne zarzucenie na gospodzie kradzieży broni — skazany na funt wosku do Bractwa Różańcowego, 1 grzywnę Sądowi, rewokację i noc w więzieniu (vadium 12 grzywien).",
        "kwoty_i_podatki": "1 funt wosku do Bractwa Różańcowego; 1 grzywna Sądowi; vadium 12 grzywien (6 dla Bractwa, 3 stronie, 3 Sądowi)",
        "transkrypcja": (
            "15v\n"
            "[...]widowicza Obywatela Kraśnickiego że drzewa ze Ksiąg rocznym sposobem jaki do chałup tak do Młyna nie ma więc uprosił Urzędu Oboynego przysięgłego Kraśnickiego aby Onemuż wymierzyć gruntu na Sparkanie nie aby sa parkanem drzewa mogł składać ktory wymierzyli Urząd bez uszczerbku Gromadzkiego takowego gruntu na ktorym żadney paszy nie masz tylko błotko y lganica ktorego to gruntu wymierzyli od parkanu starego od słupa wzdłuż łokci Osiemnaście w poprzek łokci Dwanaście.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta ante Festum Sancti Servatij proxima 1734to\n"
            "W Sprawie y Akcyey między pracowitym Janem Sobczykiem ze Wsi Księżej Rzeczyce Aktorem a Pozwanym Uczciwym Jędrzejem Pionkiem ato ratione zadania Aktorowi na gospodzie złodziejstwa że mu broń ukradł ktorego złodziejstwa pozwany Aktorowi dowieść nie mogł ale się w pokorę Aktorowi podawszy y Sądowi żem to prawda mówił alem to słyszał od niepewnego a do tegom był podpiły. Sąd lubo był podpiły nakazuie aby uczynił rewokacyą mowiąc temi słowy żem to niesłusznie mówił y raz drugi y trzeci. Za to zaś ma dać funt wosku do Bractwa Nayświętszey Matki Różańcowej Sądowi grzywnę iedną y publiczną deprekacyą przy sądzie tudzież zeznać aby Aktorowi czynił po uczynieniu deprekacyi ma iść na więzienie w ktorym ma siedzieć do wieczora y noc. Na potym Vadia któraby Strona Stronie miała zadawać o tę broń złodziejstwo albo kto inszy ta Strona ma dać lub kto inszy Grzywien Nro 12 do Bractwa Różańca Nayświętszey Matki 6, grzywien sześć parti et Judicio drugie sześć y więzienia za kłótnię Niedziel dwie siedzieć."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "37",
        "pagina": "pag. 16",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (burmistrz ustępujący); Adam Wilczyński (burmistrz obejmujący); "
            "Jan Kępa; Marcinowa Cwickowa (siostra Jana Kępy); "
            "Jan Borzęcki (administrator); Wawrzyniec Pilaszkiewicz (wójt kraśnicki); "
            "Szymon Marszałek (burmistrz); Jędrzej Boguta (protestujący); Żona Jędrzeja Boguty"
        ),
        "kategoria": "Elekcja prezydencji / Komplanacja / Protestacja",
        "opis_sprawy": "Trzy wpisy z 15 maja 1734 r. (piątek po św. Serwacym): 1) oddanie prezydencji przez Szymona Frankiewicza Adamowi Wilczyńskiemu na 4 niedziele; 2) komplanacja między Janem Kępą a Marcinową Cwickową (bratem i siostrą) o zastaw na 6 zł 12 gr przy obecności administratora Jana Borzęckiego, wójta Wawrzyńca Pilaszkiewicza i burmistrzów (własnoręczne podpisy); 3) protestacja Jędrzeja Boguty z żoną przeciw Marcinowej Cwickowej o zadanie złodziejstwa.",
        "kwoty_i_podatki": "6 zł 12 gr (do zapłaty przez Jana Kępę Marcinowej Cwickowej)",
        "transkrypcja": (
            "16.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta post Festum Sancti Servatij proxima 1734\n"
            "Oddał Prezydencyą Sławetny Szymon Frankiewicz Sławetnemu Adamowi Wilczyńskiemu dnia 15 Maia na niedziel cztery.\n"
            "Sub Eodem Actu\n"
            "Stała się complanacya Uczciwego Jana Kępy y Marcinowey Cwickowey Strony iedna strona y druga za zgodą ktory dług y przykrycie sobie mieli, przy bytności J: M: P: Administratora, y Pana Woyta Wawrzyńca Pilaszkiewicza, Adama Wilczyńskiego, Szymona Frankiewicza, Szymona Marszałka Burmistrzów, ktorzy to wyżey wyrażeni Mężowie to zważyli aby Jan Kępa dał zło 6 y gr 12 Marcinowey Cwickowey, pomieniona Marcinowa Cwickowa w tey pretensyi nie powinna sobie więcej rościć długu do Jana Kępy Brata swego rodzonego, ale bracią od niego zło: Nro 6 gr 12, zastaw Jana Kępy powinna wykupić y oddać do trzech dni naywięcey od aktu ninieyszego na co się podpisuiemy własnemi rękami:\n"
            "Jan Borzęcki mp\n"
            "Wawrzyniec Pilaszkiewicz Woit krasnicki\n"
            "Adam Wilczyński B. K.\n"
            "Szymon Frankiewicz B. K.\n"
            "Szymon Marszałek B. K.\n"
            "Sub Eodem Actu\n"
            "Stanąwszy personaliter Uczciwy Jędrzej Boguta y z żoną swoią protestowali się na przeciw Uczciwey Marcinowey Cwickowey o zadanie złodziejstwa na ktore zadanie ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "38",
        "pagina": "pag. 16v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Japsz Leskowicz [Japsz Leybowicz] (aktor); "
            "Josko Jazdik [Josko Jazdyk] (pozwany); "
            "Augustyn Piotrowczyk"
        ),
        "kategoria": "Dekret / Komplanacja",
        "opis_sprawy": "Dwa wpisy z maja 1734 r.: 1) sprawa Niewiernego Japsza Leskowicza przeciw Niewiernemu Joskowi Jazdikowi o kartę na 82 zł (po odliczeniu 12 garcy miodu po 3 zł = 36 zł i rozliczeniu 40 zł prowizji oraz 28 zł długu, sąd zasądza pozostałe 52 zł płatne w dwóch ratach po 26 zł na św. Trójcę i św. Bartłomieja); 2) komplanacja z 20 V 1734 r. między Augustynem Piotrowczykiem a Japszem na 30 zł.",
        "kwoty_i_podatki": "82 zł (karta długu); 36 zł (12 garcy miodu po 3 zł); 52 zł (reszta w 2 ratach po 26 zł); 30 zł (komplanacja)",
        "transkrypcja": (
            "16v\n"
            "Actum Coram Officio Composito Feria 6 post Festum Sancti Joannis [?] proxima 1734\n"
            "W Sprawie y Akcyey między Niewiernym Japszem Leskowiczem Aktorem a Pozwanym Niewiernym Joskiem Jazdikiem ato ratione daney karti na zło Nro 82 jako karta opiewa a ktory nie zapłacił jako się opisał y w prowizyi nie uspokoił jako miał co tydzień odwozić po dwie kwarty tylko dał na to borug za zło: dwadzieścia sześć miodu garcy dwanaście po złotych trzy garniec co suma czyni 36 roga do korona co iednak zło: Nro 68 tey sumy wrócawszy zadał zło: 40 na prowizyą co miał dwa roki zofija iść nadto zło: 28 reszty długu winien zło: Nro 52. Sąd Ninieyszy Sprawy wyrozumiawszy a one zdeklarowawszy na raty lubo widząc ciężkość teraznieyszą, aby na dwie raty wyżej wyrażoną Sumę wypłacił pierwszą ratę po zielonych świątkach na św. Trójcę zło: 26 drugą ratę na Święty Bartłomiey zło Nro 26 z żadney ktorney y prawnych terminow a inquantum by nie uspokoił według na termin naznaczony tego Urząd każe po ciężar.\n"
            "Działo się dnia 20 Maia Roku 1734. Stała się Complanacia w Sprawie Między Uczciwym Augustynem Piotrowczykiem z iedney strony a Niewiernym Japszem z drugiey strony oddał zło: 30."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "39",
        "pagina": "pag. 17",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Wojciech Wiatrowicz; Córka Wojciecha Wiatrowicza; Jan Jazdyk; "
            "Szymon Frankiewicz (burmistrz); Szymon Marszałek (burmistrz); "
            "Andrzej Zdybiowicz (burmistrz); Mikołaj Okun (ławnik); "
            "Józef Łaszkowicz (ławnik); Franciszek Kosidło (ławnik); "
            "Michał Zdzisław Zamoyski (ordynat zamoyski, wojewoda smoleński)"
        ),
        "kategoria": "Wizja i podział gruntu / Taksa zboża / Uniwersał ordynacki",
        "opis_sprawy": "Trzy wpisy z końca maja 1734 r.: 1) urzędowe rozmiarkowanie ogrodu między córką Wojciecha Wiatrowicza a Janem Jazdykiem przez burmistrzów i ławników (połowa od ulicy do kościoła Loreto); 2) Targ każdego zboża z 30 V 1734 r. (pszenica ozima 6 zł 15 gr, jara 4 zł 15 gr, żyto 3 zł, jęczmień/tatarka 2 zł 10 gr, owies 1 zł 20 gr); 3) Uniwersał Ordynata Michała Zdzisława Zamoyskiego (wojewody smoleńskiego) z Zamku Zamoyskiego nakazujący miastom, wsiom i posesorom wysłanie ludzi pieszych z rydlami na 3 tygodnie do sypania fortyfikacji Zamościa.",
        "kwoty_i_podatki": "Targ z 30 V 1734: pszenica ozima 6 zł 15 gr, jara 4 zł 15 gr, żyto 3 zł, jęczmień/tatarka 2 zł 10 gr, owies 1 zł 20 gr",
        "transkrypcja": (
            "17.\n"
            "Sub Eodem Actu\n"
            "Wizya do pomiarkowania według testamentu nieboszczyka Wojciecha Wiatrowica jako ich pomiarkował dzieci swoje Córkę swoią y Jana Jazdyka tymże nie mogąc się między sobą pomiarkować poszli do Urzędu aby ich rozsądził Urząd tedy [...] z urzędu na rozmierzenie ogrodu miedzy niemi w ktorym rozmiarkowaniu byli Sławetny Mężowie Szymon Frankiewicz Szymon Marszałek Andrzej Zdybiowicz Burmistrze Mikołay Okun Jozef Łaszkowicz Franciszek Kosidło Ławnicy ktorzy to wyżey wyrażeni Mężowie rozdzielili połowę ogroda przypada od ulicy idącey do kościoła Loreto z ogrodu starszego P. Łukasza [...] z drugiey strony wedle ogroda Maciałowego przypada.\n"
            "Dnia 30 Maia 1734 Roku w Niedzielę przed Bożym Wstąpieniem\n"
            "Targ Każdego Zboża: Ozimia pszenica zło: 6/15 Jara pszenica bardzo piękna po zło: 4/15 Żyto Ozime y Jare zło 3 Jęczmień y Tatarka w cenie iedney po zło: 2 gr 10 Owies po złotemu 1 gr 20 Grochu na tym targu nie było.\n"
            "Michał Zdzisław na Zamościu Ordynat Zamoyski Wojewoda Smoleński\n"
            "Ponieważ iest ta powinność dawna y Prawem Opisana aby z Całey Włości Ordynackiey to iest ex Circumferentia do fortyfikacyi Miasta Zamościa ludzie do roboty schodzili się więc Wszystkim jako po Miastach y Miasteczkach Magistratom Wsiach Woytom Partykularzach rożnym Ich Mciom Panom Possessorom Oznajmuię bo za trzy tygodnie razem do sypania z rydlami ludzi pieszych naydaley za dni pięć odsyłali przykazuię aby przy rewidencyi nie była z łotem exekucya na co się podpisuię Datt. w Zamku Zamoyskim\n"
            "M: Zamoyski W: Smo:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "40",
        "pagina": "pag. 17v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Pan Kozutek; Wojciechowa Troskowiczowa (świadek); "
            "Stanisławowa Wilczyńska (młynarka podmiejska, pozwana); "
            "Mosiek Szymonowicz [Niewierny Mosiek Szymonowicz] (protestujący); "
            "Mikołaj Grymek (pozwany); Mosiek Hoplikowicz"
        ),
        "kategoria": "Taksa / Inkwizycja / Dekret / Protestacja",
        "opis_sprawy": "Cztery wpisy z czerwca 1734 r.: 1) dokończenie taksy kontusza tureckiego Pana Kozutka (8 zł); 2) zeznanie Wojciechowey Troskowiczowej o klątwach i obmowach rzucanych przez młynarkę podmiejską; 3) dekret skazujący Stanisławową Wilczyńską na 15 grzywien nieodpuszczonych (po 5 do Kaplicy Różańcowej, stronie i Sądowi) i 2 niedziele więzienia; 4) protestacja Mośka Szymonowicza przeciw Mikołajowi Grymkowi o zbicie konia przy obecności Mośka Hoplikowicza.",
        "kwoty_i_podatki": "8 zł (taksa kontusza); 15 grzywien kary (5 do Kaplicy, 5 stronie, 5 Sądowi)",
        "transkrypcja": (
            "17v\n"
            "[...] sadła zielonego tureckiego kontusza Pana Kozutka dobrze przechodzonego y wytartego ktory kontusz otaksowany złotych Ośm.\n"
            "Actum Crasnicij Coram Officio Consulari die Sabbathi ante Pentecostes Proxima 1734 Anno\n"
            "Na instancyą Urzędu y innych ludzi wysłuchana iest Inkwizycya Uczciwa Wojciechowa Troskowiczowa zeznała żem słyszała z ust Młynarki podmieyskiey co mówiła że jeżeli mnie nie miną grzywny które mi naznaczyli z Udania Grzegorza y Męża Waszego będę suszyć środy y piątki ażeby uschła z dzieciami za moie udanie.\n"
            "Sub Eodem Actu\n"
            "Lubo będąc karana Stanisławowa Wilczyńska Młynarka podmieyska iednak że dosyć iey ten występek występku y karę wyrzucał na oczy albo ją publikował takowy będzie karany że powinien będzie dać grzywien nieodpuszczonych Nro 15 y więzienia za kłótnię Niedziel dwie siedzieć a inquantum by zaś takowy albo takowa miała mówić y wyrzucać aby nie było na czym patrzeć takowąż karę ma otrzymać publiczną że zaś grzywny maią się obrócić per medium parti et do Kaplice Nayświętszey Matki Różańcowej grzywien 5 Stronie 5 Sądowi 5.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 3tia ante Festum Corporis Christi Proxima 1734to Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Mosiek Szymonowicz protestował się przeciw Mikołajowi Grymkowi że protestant wziąwszy furę tandetną Grymka przyszedłszy b[...]ł konia nie mówiąc protestant Grymkowi złego słowa protestanta zbił za to tylko co się ujął przy Mośku Hoplikowiczu na co świadectwo ma protestant."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "41",
        "pagina": "pag. 17v (dublet mikrofilmu)",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Pan Kozutek; Wojciechowa Troskowiczowa; Stanisławowa Wilczyńska; "
            "Mosiek Szymonowicz; Mikołaj Grymek; Mosiek Hoplikowicz"
        ),
        "kategoria": "Dublet mikrofilmowy",
        "opis_sprawy": "Powtórna klatka mikrofilmowa (dublet) strony pag. 17v ze skanu #40: taksa kontusza Pana Kozutka (8 zł), inkwizycja i dekret na Stanisławową Wilczyńską (15 grzywien) oraz protestacja Mośka Szymonowicza przeciw Mikołajowi Grymkowi.",
        "kwoty_i_podatki": "8 zł; 15 grzywien (jak na skanie #40)",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty 17v — treść identyczna ze skanem #40]\n"
            "17v\n"
            "[...] sadła zielonego tureckiego kontusza Pana Kozutka dobrze przechodzonego y wytartego ktory kontusz otaksowany złotych Ośm.\n"
            "Actum Crasnicij Coram Officio Consulari die Sabbathi ante Pentecostes Proxima 1734 Anno\n"
            "Na instancyą Urzędu y innych ludzi wysłuchana iest Inkwizycya Uczciwa Wojciechowa Troskowiczowa zeznała żem słyszała z ust Młynarki podmieyskiey co mówiła że jeżeli mnie nie miną grzywny które mi naznaczyli z Udania Grzegorza y Męża Waszego będę suszyć środy y piątki ażeby uschła z dzieciami za moie udanie.\n"
            "Sub Eodem Actu\n"
            "Lubo będąc karana Stanisławowa Wilczyńska Młynarka podmieyska iednak że dosyć iey ten występek występku y karę wyrzucał na oczy albo ją publikował takowy będzie karany że powinien będzie dać grzywien nieodpuszczonych Nro 15 y więzienia za kłótnię Niedziel dwie siedzieć... grzywien 5 Stronie 5 Sądowi 5.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 3tia ante Festum Corporis Christi Proxima 1734to Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Mosiek Szymonowicz protestował się przeciw Mikołajowi Grymkowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "42",
        "pagina": "pag. 18",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Mosiek Szymonowicz (wnioskodawca); "
            "Stanisław Sidacz [Stanisław Sidaczyk] (świadek); "
            "Mikołaj Grymek (szafarz); Mosiek Hoplikowicz; "
            "Syn Maryanczyn [Mosiek syn Maryanczyn]; Bartoszek; Paweł Wiatrek; "
            "Paweł Wilk (człowiek gościnny, świadek); "
            "Łukasz Wójcik (świadek); Leyzor"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Trzy zaprzysiężone zeznania świadków na instancję Mośka Szymonowicza w sprawie bójki między szafarzem Mikołajem Grymkiem a Mośkiem Hoplikowiczem i synem Maryanczynym: 1) Stanisław Sidacz zeznał o kłótni o szafarstwo („dam mu taler bity, abym szafarzem nie był”), uderzeniu syna Maryanczynego w gębę i interwencji Bartoszka z laską przy biernej postawie Pawła Wiatrka; 2) Paweł Wilk (gościnny); 3) Łukasz Wójcik przy karczmie Leyzora.",
        "kwoty_i_podatki": "taler bity (wzmiankowany w kłótni)",
        "transkrypcja": (
            "18.\n"
            "Sub Eodem Actu\n"
            "Na instancyą Niewiernego Moska Szymonowicza wysłuchana iest Inkwizycya.\n"
            "1mus Testis Stanisław Sidacz Sub Juramento pectorali to zeznał że konia wziął Grymek na Strużę w Interesie ućciwskim Mosiek Hoplikowicz począł mówić na coś mi konia wziął a On odpowiedział albo ci go wyjęli wszak to tylko na Strużę pożal się Hoplikowiczu na szafarza Grymka został żeś niedawno tym szafarzem został a brenka ci wzięła y siłą sobie powalasz co się między sobą słowy umawiali rożnemi na Grymka wołał Hoplikowicz ty ślepy niedawnoś tym Panem został y niedługo możeż być Grymek mowił do niego na mowę tego na moie miejsce dam mu taler bity abym szafarzem nie był co się przemawiając Grymek chciał uderzyć Hoplikowicza a Mosiek syn Maryanczyn uchwycił go za ramię On się obróciwszy uderzył w gębę Syna Maryanczynego alem w tym razie nie widział skrwawionego aż wyszedł od Leyzora tom widział co mu z wargi sika y tom widział że Bartoszek uderzył w głowę razy laską już uchodzącego do Leyzora Paweł Wiatrek do bicia nie porywał się tylko z daleka kiwał że daycie pokoy.\n"
            "2dus Testis Paweł Wilk Człowiek gościnny zeznał tak samo zeznał co Szafarz uderzył w gębę a On go za piersi uchwycił y poczęli się między sobą szarpać na ten hałas zbiegło się Żydów kupa co z między nich nie widać było kto kogo bił.\n"
            "Sub Eodem Actu\n"
            "3tius Testis Uczciwy Łukasz Woycik zeznał sub Juramento pectorali żem widział y słyszał ty psie że wołał Hoplik na szafarza ty psie na dawnoś tym szafarzem został y długo nim będziesz a On mu odpowiedział weź do tysiąc diabłow to szafarstwo ode mnie słowo od słowa sobie mówiąc więcey y wadząc się w tym [...] dał mu w gębę Maryanczyn syn przybiegłszy za co go bijesz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "43",
        "pagina": "pag. 18v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Łukasz Wójcik; Bartoszek; Syn Maryanczyn; "
            "Mikołaj Grymek (wnioskodawca/protestujący); Jakub Węgorek (świadek); "
            "Mosiek Hoplikowicz; Boruszek; Marcin Piwowar (świadek); "
            "Paweł Wiatrek (świadek); Jmć Pan Rotmistrz; Antoni Jayczyk (świadek)"
        ),
        "kategoria": "Inkwizycja / Protestacja",
        "opis_sprawy": "Cztery wpisy z czerwca 1734 r.: 1) dokończenie zeznania Łukasza Wójcika; 2) zeznania świadków na instancję Mikołaja Grymka (Jakub Węgorek o gonitwie z Hoplikowiczem i synem Maryanczynym przed sienią Boruszka, Marcin Piwowar i Paweł Wiatrek); 3) protestacja Mikołaja Grymka przeciw synowi Maryanczynowi (słudze Rotmistrza) o pobicie w domu materowym; 4) początek zeznania 4. świadka Antoniego Jayczyka z 23 VI 1734 r. (wigilia św. Jana Chrzciciela).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "18v\n"
            "[...] któryś mu konia wziął poczęli się przemawiać za barki się uchycili y wyprowadzili z podsienia na Miasto alem tego nie widział aby go Grymek miał uderzyć w gębę bo się Żydzi zbiegli to przed kupą nie mogł widzieć y tom widział że Bartoszek laską uderzył syna Maryanczynego raz albo ze trzy razy przez kapelusz więcey nie widziałem.\n"
            "Sub Eodem Actu\n"
            "Na instancyą Mikołaia Grymka Jakub Węgorek zeznał że Mosiek Hoplik biegł za nim za Grymkiem y dopędzał go za coś mi konia wziął przybiegłszy przed sienią Boruszka Maryanczyn syn nie wiedzieć zkąd się wziął słowo od słowa poczęli się wadzić Syn Maryanczyn uchwycił Grymka za piersi a Grymek go w gębę potym jak się pozbiegali to kułakami spychali po bokach.\n"
            "2dus Testis Uczciwy Marcin Piwowar to zeznał że się przemawiał Grymek z Hoplikiem strony konia y wołał na niego ty ślepaków niedawnoś tym szafarzem się sobie powalasz Maryanczyn syn nie wiedzieć zkąd się wziął rękę na szafarza począł więcey wołać w tym go szafarz w gębę uderzył a On go za piersi potym się zbiegli kułakami po bokach szturchali alem tego nie uważał ktory gdyż ta kupa wielka była y tom widział co się biją migał alem nie widział żeby kogo się biło.\n"
            "3tius Testis Uczciwy Paweł Wiatrek Similia recognovit.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Mikołay Grymek protestował się przeciw Maryanczynemu synowi że z namowy jego w domu materowym protestanta nachodząc plecy zbił Jmci Pana Rotmistrza sługa.\n"
            "Actum Crasnicij Coram Officio Composito in Vigilia Sancti Joannis Baptistae 1734 Anno\n"
            "4tus Testis Uczciwy Antoni Jayczyk sub Juramento pectorali reco-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "44",
        "pagina": "pag. 19",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Antoni Jayczyk; Mikołaj Grymek; Mosiek Hoplikowicz; Syn Maryanczyn; Bartoszek; "
            "Benedykt Strzałkowski (wnioskodawca); Pani Chmarowiczowa (wdowa, świadek); "
            "Pani Sadowska; Marcinowa Stachowiczowa; "
            "Jan Fiszer [Jan Kotlarz / Jan Fisior] (wnioskodawca); "
            "Icko Chemiowicz [Niewierny Icko Chemiowicz] (świadek); "
            "Kazimierzowa Pilaszkiewiczowa"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Trzy wpisy z czerwca i lipca 1734 r.: 1) dokończenie zeznania Antoniego Jayczyka (Hoplik i dwaj wnukowie Noracha z synem Maryanczynym przeciw Grymkowi); 2) zeznanie wdowy Pani Chmarowiczowej na instancję Benedykta Strzałkowskiego o rozmowie z Panią Sadowską i Marcinową Stachowiczową; 3) dwie zaprzysiężone relacje na instancję Jana Fiszera (Kotlarza) — zeznania Żyda Icka Chemiowicza i drugiego Żyda o przyłapaniu Jana Kotlarza i Kazimierzowej Pilaszkiewiczowej na kupie za oknem w chałupie.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "19.\n"
            "[...]gnovit że Grymek idąc po cechu Hoplik zastąpił na drodze ty psie złodzieju nie dawnoś tym szafarzem y niedługo będziesz słowo od słowa przemawiali potym dał Hoplik szafarzowi w gębę przybiegli dwoch Norachow wnuki y Maryanczyn syn z tyłu go uchwycili y nie dali bić szafarzowi Hoplika Bartoszek także przybiegłszy prowadził w tumulcie Żydow alem nie widział aby miał kogo bić.\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Na instancyą Sławetnego Benedykta Strzałkowskiego wysłuchana iest Inkwizycya przez panią Chmarowiczową wdowę zeznała że idąc spotkała P. Sadowska prosiła mię abym się rozmówiła z Marcinową Stachowiczową ieżeli by nie najmli na chałupę na ogrod tam uczynito ale mi odpowiedziała ni miałaby w roboty nie chce mi się za goty ogrod chałupę żadną nie żadna mojego potrzeba.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum Sanctae Mariae Magdalenae Proxima 1734 Anno\n"
            "Na instancyą Uczciwego Jana Fiszera wysłuchana iest Inkwizycya.\n"
            "1mus Niewierny Icko Chemiowicz zeznał żem z początku nie był tylko na chałupie za okna moje na dwór wybiegł przyszedłszy widziałem że oboie na kupie leżeli On na wierzchu a Ona na spodzie oboie wołali iedno na drugie puść mnie puść mnie.\n"
            "2dus Testis także Żyd to zeznał że idąc Sianas wybrał do chałupy niskie widziałem co się hałasowali Jan Kotlarz z Kazimierzową Pilaszkiewiczową potym Ona wziąwszy talerz cisnęła na niego potym się pochwyciwszy za czuprynę powalił się na ziemię on wierzchu leżał a ona na spodzie a iedno na drugie wołali puść mnie puść mnie ty pieski."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "45",
        "pagina": "pag. 19v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Pani Tomaszkowska (świadek); Kazimierzowa Pilaszkiewiczowa; Jan Kotlarz; "
            "Grzegorz Bitka (poddany z Rzeczycy Ziemiańskiej); "
            "Marcin Zdyb (poddany z Rzeczycy Ziemiańskiej); "
            "Jan Skrzypek [Pracowity Jan Skrzypek] (świadek); "
            "Maryanka; Grzegorz Kowal [Grzegorz Rycyk]; Tkacz"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Dwa wpisy z lipca 1734 r.: 1) zeznanie 3. świadka Pani Tomaszkowskiej o kłótni i rzuceniu półgarncówki między Janem Kotlarzem a Kazimierzową Pilaszkiewiczową; 2) początek inkwizycji przed św. Jakubem Apostołem 1734 r. na instancję dwóch poddanych ze wsi Rzeczycy Ziemiańskiej (Grzegorza Bitki i Marcina Zdyba) — obszerne zeznanie pracowitego Jana Skrzypka o bójce w karczmie Maryanki z Grzegorzem Kowalem.",
        "kwoty_i_podatki": "półkwaterka i kwaterka gorzałki",
        "transkrypcja": (
            "19v\n"
            "3tius Testis Pani Tomaszkowska to zeznała żem przyszła o potrzebie Kazimierzowej Pilaszkiewiczowej y z innym chciała dać Kazimierzowa Pilaszkiewiczowa półkwaterka gorzałki w tym w izbie tam zastałem Jana Kotlarza y tego żonę Kazimierzowa Pilaszkiewiczowa piła do Jana Kotlarza mówiąc przepijasz mnie za śniadzielne coś mi zadał nie słusznie nie [...] On tenże półkwaterka pił do kogo inszego y wyszedłszy kazał dać kwaterkę gorzałki pił do niej mówiąc pod waruj [...] żonę [...] obłąpił aby wybiegła gdyżem ja to często mówił potym wyszłam y nie wiem co się działo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6ta ante Festum Sancti Jacobi Apostoli 1734 Anno\n"
            "Na instancyą stron dwóch to iest dwóch poddanych ze Wsi Rzeczyce Ziemiańskiey y Przedmieszczan Kraśnickich.\n"
            "1mus Testis Pracowity Jan Skrzypek sub Juramento flexis genibus positisque duobus digitis ad Imaginem Crucifixi Domini Jesu Christi jakom przyszedł do Maryanki z Bitką Grzegorzem potym siedzieliśmy u stołu przyszedł do nas Zdyb Marcin po Zdybie y kazałem dać gorzałki poczęstowałem Zdybia potym przyszedł Grzegorz Kowal poczęstowałem jego wódką y siadł sobie przed nami potym wypiwszy tę wódkę kazałem dać y drugą kwaterkę pitwę do Bitki Grzegorza Bitka pił do żony swoiey a uczynił pił do żony moiej żona moia piła do Zdybia Tkacza potym [...] Tkacz Grzegorza Kowala chciał pić czyli do mnie czyli do Bitki a Grzegorz Kowal mówił na co mnie mijasz czemu do mnie nie pijesz a On mu tak odpowiedział ja nie mogę do ciebie pić gdyż to nie moia gorzałka [...] a Grzegorz Kowal pochwycił go czuprynę tenże tegoż y wywrócili się na łóżko potym zerwawszy się y na dwór się wyprowadzili jako Bitkę wyprowadzili przez komorę y poszedłem nie widziałem jak się tam działo na dworze. Potym wyprowadziwszy Bitkę do sieni poszedłem do Jmci Pana..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "46",
        "pagina": "pag. 20",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Jmć Pan Administrator; Grzegorz Kowal [Grzegorz Rycyk]; Michał Grymek; "
            "Krzysztof Grymek; Błaszyk z Budzynia; "
            "Adam Chudzik (ze wsi Rzeczycy Ziemiańskiej, świadek); "
            "Kazimierz Kusara (parobek Pana Majowskiego, świadek); Pan Majowski; "
            "Marcin Koro z Pasieki (świadek); Zysak z Sułowa; "
            "Michał Wronowski (pan wsi Rzeczycy Ziemiańskiej); "
            "Grzegorz Bitka (aktor); Marcin Zdyb (aktor); "
            "Wojciech Grymek (pozwany); Wielmożny Jmć Pan Ekonom z Kamienia"
        ),
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Dokończenie inkwizycji w sprawie bójki z poddanymi ze wsi Rzeczycy Ziemiańskiej: 1) relacja o przybyciu Administratora przed karczmę Maryanki; 2) zeznanie Adama Chudzika (o biciu Zdybia przez Kowala, Michała i Krzysztofa Grymków); 3) zeznanie Kazimierza Kusary (parobka Pana Majowskiego); 4) zeznanie Marcina Kora z Pasieki (o Zysaku z Sułowa i Zdybie); 5) początek dekretu w sprawie poddanych Michała Wronowskiego (Grzegorza Bitki i Marcina Zdyba) przeciwko Grzegorzowi Rycykowi (Kowalowi), Wojciechowi, Michałowi i Krzysztofowi Grymkom w obecności Administratora i Ekonoma z Kamienia.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "20.\n"
            "[...] Administratora Debiuta Imenickiego uskarżając się na przedmieściu kraśnickim. Jmć Pan Administrator wsiadłszy na konia do domu jadący stanął przed Maryanką kazał wywołać Kowala y Michała ktorych upomniał aby hałasow nie czynili a po odjeździe powtórnie bili Zdybia Kowal Michał y Błaszyk z Budzynia.\n"
            "2dus Testis Adam Chudzik ze Wsi Rzeczyce Ziemiańskiey Sub Juramento zeznał ja widział co Bitkę uderzył w gębę kilka razy aż upadł pod ławę przyszedłszy Michał y podciągnął za ławę co zaś na dworze widziałem że Zdybia bili Kowal Michał Grymek Krzysztof.\n"
            "3tius Testis Przedmieszczanin Kazimierz Kusara parobek Imć Pana Majowskiego Sub Juramento flexis genibus positisque duobus digitis ad Imaginem Crucifixi Domini Nostri Jesu Christi zeznał żem widział co Grzegorzowi Kowalowi dał Marcin Zdyb z Rzeczyce w gębę pierwszy y przywalił na łóżku Kowala y jego żonę rozczopił aż wołała na mnie Kazimierzu ratuj Michał ich rozwadził potym rozwadziwszy łancuszkiem zaciął kilka razy przez plecy Kowala Zdyb y półgarcówką głowę przeciął y tom widział co Kobieta stołkiem uderzyła Michała ale nie wiem kto się ta kobieta zowie Bitczycha.\n"
            "4tus Testis Marcin Koro z Pasieki zeznał żem widział na Dworze co bił przedtem Michała Zysak z Sułowa a dopuścił Zdybia a Oni się trzymali za czuprynę potym z sobą do Izby poszli.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Pracowitemi ze Wsi Rzeczyce Ziemiańskiey Jmci Pana Michała Wronowskiego poddanemi to iest Grzegorzem Bitką Marcinem Zdybem Aktorami a Pozwanemi Ućciwemi Grzegorzem Rycykiem Wojciechem Michałem Krzysztofem Grymkami ato ratione pobicia się między sobą Sąd między stronami kontrowersye wyrozumiawszy y Inkwizycye poprzysiężone z obydwoch stron przesłuchawszy przy Prezencyi Ich Mci Pana Administratora Klucza Kraśnickiego z Kamienia Wielmożnego Jmci Pana Ekonoma na tę Sprawę zesłanego na iedno zgodnemi słowy zmówiwszy się tak decyduie y nakazuie:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "47",
        "pagina": "pag. 20v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Grzegorz Kowal [Grzegorz Rycyk]; Grzegorz Bitka; Marcin Zdyb; "
            "Michał Grymek; Krzysztof Grymek; Aleksander Wronowski [Jmć Pan Wronowski]; "
            "Jmć Pan Administrator Klucza Kraśnickiego; Błaszyk z Budzynia; Jmć Pan Tokarski; "
            "Antoni Szulciński (aktor); Małżonka Antoniego Szulcińskiego (aktorka); "
            "Kazimierz Stachowicz (pozwany); Marcin (brat Kazimierza Stachowicza, nieboszczyk); "
            "Jakub Zysko (taksator); Barankowicz (taksator); Matyasz Nagurny (taksator); Matyasz Sidacz (taksator)"
        ),
        "kategoria": "Dekret / Taksa nieruchomości",
        "opis_sprawy": "Dwa wpisy z lipca 1734 r.: 1) dokończenie dekretu w sprawie bójki z poddanymi z Rzeczycy — grzywny dla poszkodowanych, Sądu, Zamku i Kaplicy Różańcowej, więzienie (tydzień / 3 dni) i przeprosiny Aleksandra Wronowskiego, oraz odesłanie Błaszyka z Budzynia do sądu Pana Tokarskiego; 2) początek dekretu w sporze Antoniego Szulcińskiego z małżonką przeciw Kazimierzowi Stachowiczowi o chałupę i ogród obciążone wyderkafem i długami pogrzebowymi rodziców (wycena przez 5 taksatorów m.in. Jakuba Zyskę, Barankowicza, Matyasza Nagurnego i Matyasza Sidacza na 70 zł).",
        "kwoty_i_podatki": "grzywny: Kowal (4+2+2+1+1), Michał (1+1+3+4+5), Krzysztof (1+2); 37 zł 15 gr (leki ojca), 30 zł (pogrzeb matki), 40 zł 15 gr (pogrzeb ojca); taksa chałupy z ogrodem 70 zł",
        "transkrypcja": (
            "20v\n"
            "Lubo się z Inkwizycyi pokazało że obiedwie Strony pobite są jednak z strony pozwaney okazyą się wszczęła do bitwy naprzód Grzegorz Kowal ma dać Grzegorzowi Bitce ma dać grzywien 4 Tenże Sądowi ma dać gr. 2 Tenże na Zamek Pański ma dać grzywien 2 Do Kaplice Nayswiętszey Matki Rożańcowej grzywnę 1 Marcinowi Zdybowi 1. Michał Grzegorzowi Bitce ma dać grzywnę 1 Zdybowi 1 Sądowi 3 na Zamek 4 do Kapli Matki Nayswiętszey Rożańcowej 5. Krzysztof Grymek ma dać grzywnę jedną Sądowi 2 na Zamek. Więzienia maią siedzieć Grzegorz Kowal z Michałem tydzień Krzysztof Grymek trzy dni y deprekacyą aby publiczną przy Urzędzie y przy bytności Jmci Pana Administratora Klucza Kraśnickiego aby uczynili Jmci Panu Alexandrowi Wronowskiemu y stronie aby przeprosił. O Błaszyka zaś ma karę odebrać od Jmci Pana Tokarskiego za rekwizycyą Jmci Pana Wronowskiego którego Sąd uprasza że się także pokazało z Inkwizycyi na Marcina Zdybia że y On bił pozwanych który aby mógł być skaranym.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Antonim Szulecińskim y Małżonką Jego Aktorami a Pozwanym Uczciwym Kazimierzem Stachowiczem ato ratione chałupy y ogroda którą chałupę y ogród wyderkaffem onerowany legował synowi swojemu nieboszczyk za jej dożywocie przez pół trzecia lata y obligowanie aby go po śmierci pochował. Sąd między Stronami kontrowersye przesłuchawszy y dobrze wyrozumiawszy rachując na wikt nieboszczyka Oyca na mocy gr 3 na dzień na rok by czyniło zło 37 y gr 15 na pogrzeb Matki Nieboszczki wydała Aktorka jako sobie pretenduje zło 30 okrom leguminy co dawała do domu. Ten pogrzeb Oyca Nieboszczyka kosztował zło 40 gr 15. Widząc Sąd że nie podobna temuż tak wielkiey Summy oddać Aktorom a do tego ta Chałupa tego nie warta z Ogrodem gdyż onerowany Wyderkaffem którą Chałupę y Ogrod otaksowali Pięciu Mężow złotych siedmdziesiąt Jakub Zysko, Barankowicz, Matyasz Nagurny, Matyasz Sidacz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "48",
        "pagina": "pag. 21",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Antoni Szulciński; Kazimierz Stachowicz; Marcin (nieboszczyk brat); "
            "Augustyn Piasecki (mieszczanin); "
            "Mośko Abramowicz [Mośko Abramowicz]; Józefowa Surowska; "
            "Mośko Józefowicz [Mośko Józefowicz]; Marcin Zdyb; Andrzej Synkowicz"
        ),
        "kategoria": "Dekret / Libertacja / Taksa zastawów",
        "opis_sprawy": "Cztery wpisy z sierpnia 1734 r. (wtorek przed św. Dominikiem): 1) zakończenie dekretu w sprawie Szulcińskiego i Stachowicza (zapłata 5 zł na elekcję po Wniebowzięciu NMP i zrzeczenie się pretensji do chałupy po bracie Marcinie); 2) libertacja budowlanego zwolnienia dla Augustyna Piaseckiego od składek i podatków do św. Jana Chrzciciela 1735 r.; 3) taksa żupki bagazyowej Józefowej Surowskiej u Mośka Abramowicza (6 zł, zastaw 3 zł 10 gr); 4) taksa zastawów u Mośki Józefowicza: spódnicy harasowej i sznurówki Marcina Zdybia (7 zł 15 gr) z niebieskim kontuszem z czarnymi baranami (9 zł) oraz drugiej spódnicy harasowej Andrzeja Synkowicza (7 zł).",
        "kwoty_i_podatki": "5 zł (dla Szulcińskiego); 6 zł / zastaw 3 zł 10 gr (żupka Surowskiej); 7 zł 15 gr (spódnica) + 9 zł (kontusz Zdybia); 7 zł (spódnica Synkowicza)",
        "transkrypcja": (
            "21.\n"
            "[...] i Bogutela którego to pozwanemu Sąd nakazuie aby dali Aktorowi któremu deklaracya waro była złotych pięć na donacyą y Sługę ma dać po Jarmarku w Kraśniku po w Niebowzięciu Nayswiętszey Panny Maryi. Aktor zaś z [...] aby się nie mieszali do tey Chałupy y Ogroda nie interesował się ani Jego sukcesorowie gdyż Marcin nieboszczyk jako zapisał jako też obligował się przy dworu testamentem Chałupy y Ogroda bratu swojemu Nieboszczyku Marcinowi Bratu Jego jako w niwczym przeszkadzać nie będzie.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 3tia ante Festum Sancti Dominici Confessoris 1734to Anno\n"
            "Według dawnego zwyczaju że który kolwiek albo z Mieszczan albo z Przedmieszczan budował się więc dawano iemuż libertacyą na Rok Sześć Niedziel od Składek Skarbowych okrom Czynszu Dworskiego y podatku Rzeczypospolitey. Więc y my Urząd Radziecki uwalniamy od Składek Wszystkich Uczciwego Augustyna Piaseckiego że nie powinien będzie płacić Składek aż od Świętego Jana Chrzciciela w Roku da Bóg przyszłym 1735.\n"
            "Sub Eodem Actu\n"
            "Taxa Jubki bagazyowey zastawney u Moska Abramowicza którą zastawiła Józefowa Surowska y iest otaksowana za złotych sześć od lat trzech zastawiona w złotych Nro 3 gr 10.\n"
            "Sub Eodem Actu\n"
            "Taxa Spódnicy Harasowey zastawney u Moski Józefowicza którą zastawił y sznurówki kałamaikowey z żabkami te są otaksowane spodnica złotych siedm y gr 15 sznurówka złoty ieden ta zastawa iest Marcina Zdybia y kontusz niebieski baranami czarnemi podszyty otaksowany złotych dziewięć.\n"
            "U tegoż Moska Józefowicza spodnica druga także harasowa Andrzeja Synkowicza otaksowana złotych siedm."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "49",
        "pagina": "pag. 21v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (burmistrz obejmujący); Andrzej Zdybiowicz (burmistrz ustępujący); "
            "Maryanna Fruga; Marcin Zdyb; "
            "Adam Wilczyński (burmistrz); Szymon Marszałek (burmistrz); Andrzej Sadowski (pisarz); "
            "Ksiądz Palkowski [Jmć Ksiądz Palkowski] (przeor konwentu kraśnickiego); "
            "Maryanna Wilkowa [Maryanna Brzeska] (żona Stanisława Wilka młynarza); "
            "Łukasz Poręba (delator); Stanisław Wilk (młynarz miejski)"
        ),
        "kategoria": "Elekcja prezydencji / Wizja / Kasacja dekretu",
        "opis_sprawy": "Trzy wpisy z sierpnia 1734 r.: 1) objęcie prezydencji przez Szymona Frankiewicza od Andrzeja Zdybiowicza na 4 niedziele; 2) wizja ogrodu na skargę Maryanny Frugi przeciw Marcinowi Zdybiowi o skaleczenie wieprza przez nieszczelny płot; 3) początek rezolucji kasacyjnej w sprawie przeora konwentu kraśnickiego ks. Palkowskiego przeciw Maryannie Wilkowej (niegdyś Brzeskiej, obecnie żonie młynarza miejskiego Stanisława Wilka) z delacji Łukasza Poręby — potępienie bezprawnego wyroku sądu miejskiego skazującego ją na pręgierz i plagi bez inkwizycji i obecności męża.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "21v\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da ante Festum Sancti Laurentij Martiris Proxo 1734 Anno\n"
            "Tegoż Dnia Odebrał Sławetny Szymon Frankiewicz Prezydencyą od Sławetnego Andrzeja Zdybiowicza na Niedziel Cztery.\n"
            "Sub Eodem Actu\n"
            "Wizya Ogroda w ktorym kandelabrow się szarych różnych wniście znajdowało w którey szkodzie skaleczył siekierą wieprzka Uczciwey Maryanny Frugi Uczciwemu Marcinowi Zdybiowi w którey szkodzie co żywo lezi dla płota że nie zagrodzi na swoiey kwaterze Marcin Zdyb na którey wizyi byli Panowie Adam Wilczyński Szymon Marszałek Andrzej Zdybiowicz Burmistrze Andrzej Sadowski Pisarz.\n"
            "Ponieważ w Sprawie Jmci Xięndza Palkowskiego Prieora Konwentu Kraśnickiego Aktora a Pozwaney Maryanny Wilkowej y osobiście (illegitime bo sine assistentia Męża y bez przypozwania) stawaiącey in causa quasi facti bez Inkwizycyi należącey ad simplicem tylko delationem Łukasza Poręby Dekret w Sądach Mieyskich Kraśnickich Feria sexta post Dominicam Rogationum Millesimo Septingentesimo Trigesimo Quarto variis contentionibus na Pręgierz a post na Plagi napisany; aby na mieyscu nienależycia ludzi żyjących y secundum dementa za Dekretami z świata schodzących alias pod Pręgą aby był exekwowany y ta Młynarka aby tam pod Pręgą karana była: Co się y stało ex rationibus superius expressis bez dobrej reflexyi Osob na ten Dekret zasiadających y Exekucya in juste wypełniona, a podciwie żyjącym ludziom z utratą sławy dobrey uczyniona, a nienależycie y tey kary nie zasłużonym. Gdy przy supplice uczciwego Stanisława Wilka y Maryanny niegdy Brzeskiey a teraznieyszego Uczciwego Wilka Młynarza Mieyskiego Żony podaney z Indagacyi należytey ludźmi maiąc zupełną informacyą lubo była popędliwość czyli fawor jaki w Sądach Panowie Radni że non secundum gradus Juris et demerita ale prawie favorabiliter sądzić powinni byli..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "50",
        "pagina": "pag. 22",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Samuel Wierzbowski (ekonom generalny Ordynacji Zamoyskiej); "
            "Stanisław Wilk (młynarz miejski); Maryanna Wilkowa (młynarka)"
        ),
        "kategoria": "Rezolucja / Kasacja dekretu",
        "opis_sprawy": "Zakończenie dekretu kasacyjnego Ekonoma Generalnego Samuela Wierzbowskiego z 21 sierpnia 1734 r. w Kraśniku: napomnienie Panów Radnych do sprawiedliwego sądzenia pod utratą urzędów, całkowite skasowanie i wymazanie z ksiąg miejskich niesprawiedliwego dekretu przeciw Maryannie Wilkowej, przywrócenie czci jej, mężowi Stanisławowi Wilkowi i dzieciom oraz ustanowienie surowych kar (grzywien i więzienia dla mieszczan i Żydów, a plag i grzywien dla chłopów) za wszelkie przypominanie tego wyroku.",
        "kwoty_i_podatki": "kary grzywien i więzienia (dla mieszczan/Żydów) lub plagi i grzywny (dla chłopów)",
        "transkrypcja": (
            "22.\n"
            "[...] powinni byli karani, mając jednak pewne respekty winnych Panów Sądowych opuszcza się. Nakazuię aby na potym Panowie Radni w Sądach swoich ostrożnemi y sprawiedliwemi byli faworami ani respektami ile gdzie idzie o Chwałę Boską, o Prawdę y o Honor bliźniego nie uwodzili się, a sprawiedliwość maiąc przed Oczami Sąd Ostatni Sędziego P. Boga mieli (a to pod Utratą Urzędow swoich). Ten zaś Dekret de Actu wyżey wyrażony aby z ksiąg nikomu nie był wydawany czytany ani publikowany y aby był eliminowany Sławetnemu Magistratowi zalecam. Ta zaś Młynarka injuste et sine ulla ratione karana przy wszelkiey swojej podciwości z Mężem swoim y Dziećmi tak pierwszego jako y teraznieyszego Małżeństwa nienaruszonych: Primo Dekret powyższy de Actu wyrażony skassowawszy y annihulowawszy tey Rezolucyą zostawuię. Nakazuiąc ad ultimum że ieżeliby kto kiedy tey Młynarce albo Jey Mężowi albo ich Dzieciom miał tym Dekretem zarzucać y ich konfundować takiego ieżeli Mieszczanin Chrześcijanin albo Żyd Sąd Mieyski grzywnami obfitemi y więzieniem ieżeli Chłop ze wsi zwierzchność Dworska plagami y grzywnami karać maią. Datum w Mieście Kraśniku Dnia Dwudziestego Pierwszego Miesiąca Sierpnia Roku Pańskiego Tysiąc Siedmsetnego Trzydziestego Czwartego.\n"
            "Samu[el] Wierzbowski"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part1 + records_part2
with open("/home/ubuntu/workspace/Gen/main_data_j30_part2.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#50) do main_data_j30_part2.json")
