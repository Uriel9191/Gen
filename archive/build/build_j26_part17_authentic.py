#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 17 (skany #401-#425) — Generator głównej bazy J26:
tworzy main_data_j26_part17.json na bazie main_data_j26_part16.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part16.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 400, f"Oczekiwano 400 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 401,
        "plik": "35_40_0_1_26_401_2063933.jpg",
        "pagina": "fol. 198r (198)",
        "rok": 1725,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Kazimierz Młynarczyk [Młynarczyk]; Dawny [Dawny?]; Jan Łodzonek [Łodzonek]; Wojciech Jardzyk [Jardzyk]",
        "opis_pozycji": "Dekret w sprawie Kazimierza Młynarczyka z Dawnym o suknię; solenna protestacja i reprotestacja Jana Łodzonka z Wojciechem Jardzykiem o pobicie małżonki przy młynie.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 198.\n"
            "W sprawie y Akcyi między Kazimierzem Młynarczykiem Aktorem a Pozwanym Dawnym o zaniesione Suknie. "
            "Sąd niniejszy wysłuchawszy nakazuje aby pozwany Aktorowi oddał Suknię dobrowolnie, a co kolwiek ma pretensyi pozwany do Aktora na potym ma wolne prawo.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctorum Simonis et Judae 1725 Anno.\n"
            "Personaliter stanąwszy Uczciwy Jan Łodzonek 1725 Anno Protestował przeciw Uczciwemu Wojciechowi Jardzykowi we Młynie przy ludziach słów nieuczciwych wywołanych...\n"
            "Sub Eodem Actu 198.\n"
            "Przeciw protestacyi wyżej wyrażonej reprotestował się Uczciwy Wojciech Jardzyk, że On podługszy z swą Małżonką przed wrota protestanta, protestanta za włosy uchwyciwszy o ziemię uderzyła..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 402,
        "plik": "35_40_0_1_26_402_2064036.jpg",
        "pagina": "fol. 198v (198v)",
        "rok": 1725,
        "kategoria": "Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Wojciech Jardzyk [Jardzyk]; Jan Łodzonek [Łodzonek]; Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Paweł Wiatrek [Wiatr]; Bartłomiej Dąbrowski [Dąbrowski?]",
        "opis_pozycji": "Ciąg dalszy reprotestacji w sprawie bójki u młyna oraz inkwizycja w sprawie Stanisława Relianka (2 XI 1725 r.) z zeznaniami Wojciecha Jardzyka.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "198v\n"
            "na protestanta że szkody miały świnie... Protestanta konia poiwszy ze dwora... "
            "w młynie Małżonka protestanta miała ukraść kury i żyto...\n"
            "Actum Coram Officio Advocatiali Die Commemorationis Animarum 1725 Anno [2 XI 1725].\n"
            "Na instancyą Uczciwego Stanisława Relianka wysłuchana Inkwizycia, której Inkwizycyi iest tenor taki:\n"
            "1mus Testis Uczciwy Wojciech Jardzyk Sub Juramento haec Formalia recognovit: "
            "Że my siedząc u [Janka?] Rzewińskiego z Stanisławem Reliankiem potym przyszedł Uczciwy Paweł Wiatrek, częstowaliśmy go..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 403,
        "plik": "35_40_0_1_26_403_2063866.jpg",
        "pagina": "fol. 198v (dublet mikrofilmowy)",
        "rok": 1725,
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Wojciech Jardzyk [Jardzyk]; Paweł Wiatrek [Wiatr]",
        "opis_pozycji": "Dublet mikrofilmowy klatki poprzedniej (fol. 198v): ten sam zapis reprotestacji u młyna oraz początku inkwizycji Stanisława Relianka z 2 XI 1725 r.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Dublet mikrofilmowy klatki poprzedniej (fol. 198v).\n"
            "Ciąg dalszy reprotestacji o szkodę w młynie oraz początek inkwizycji z dnia 2 XI 1725 r. na instancyą Stanisława Relianka (świadek Wojciech Jardzyk, Paweł Wiatrek)."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 404,
        "plik": "35_40_0_1_26_404_2064054.jpg",
        "pagina": "fol. 199r (199)",
        "rok": 1725,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Paweł Wiatrek [Wiatr]; Szymon Madeyczyk [Madeyczyk]; Wiatrkowa [Wiatrkowa]; Ewa Woźniakówna [Woźniakówna]; Błażejowski [Błażejowski]; Madeykowski [Madeykowski?]; Szymon Madeyczyk [Madeyczyk]",
        "opis_pozycji": "Ciąg dalszy inkwizycji Stanisława Relianka przeciw Pawłowi Wiatrowi i Szymonowi Madeyczykowi oraz zeznanie Ewy Woźniakówny o sporze o pasienie bydła na polu Pana Błażejowskiego i tatarkę.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "199\n"
            "Paweł Wiatrek powiedział: żym bił chłopca... Szymon Madeyczyk przybywszy uderzył go dwa razy w róg, Wiatrkowa... wydarła mu bicz, żonę zaś Pawłową widziałem co ją popchnął Relianek...\n"
            "Sub Eodem Actu.\n"
            "Ewa Woźniakówna Sub Juramento haec Formalia recognovit: "
            "Że ja żęłam z ludźmi na ćwierci Madeykowskiej [Madeyczykowskiej?] u Pana Błażejowskiego, tam dzieci pasły bydło na Pana Błażejowskiego polu, Wiatrkowy chłopiec... "
            "Szymon Madeyczyk obaczywszy niesłuszność co ty bydło zganiasz... wydarłszy bicz od chłopca Wiatrkowego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 405,
        "plik": "35_40_0_1_26_405_2063790.jpg",
        "pagina": "fol. 199v (199v)",
        "rok": 1725,
        "kategoria": "Inkwizycja / Elekcja / Obdukcja",
        "osoby_i_podmioty": "Paweł Wiatrek [Wiatr]; Stanisław Relianek [Relianek]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Szymon Stankiewicz [Szymon Stankiewicz]; Marcin Bąkowski [Bąkowski]; Tomasz Kowalski [Kowalski]; Stanisław Sadowski [Sadowski]",
        "opis_pozycji": "Zakończenie inkwizycji (31 X 1725 dylacja) w sprawie Pawła Wiatrka i Relianka; przekazanie rezydencji burmistrzowskiej przez Wawrzyńca Pilaszkowicza Szymonowi Stankiewiczowi przed św. Katarzyną; obdukcja czeladnika Marcina Bąkowskiego u Tomasza Kowalskiego przeciw Stanisławowi Sadowskiemu.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "199v\n"
            "porzucił bicz y poszedł do domu... Szymka za piersi uderzył... my to widziawszy wołaliśmy stój co robisz zabijesz go...\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Wiatrkiem Aktorem a Pozwanym Stanisławem Reliankiem... Feria 4ta in Vigilia Omnium Sanctorum [31 X 1725] daje się dylacya do poniedziałku...\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum Sanctae Catharinae 1725 Anno.\n"
            "Dzień w dzień oddał Sławetny Pilaszkowicz Burmistrz Sławetnemu Szymonowi Stankiewiczowi Rezydencyą.\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Catharinae 1725.\n"
            "Obducya Uczciwego Marcina Bąkowskiego kunsztu kowalskiego czeladnika, który rany pokazał w głowie na lewej stronie uderzony u niewiernego Lachmana..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 406,
        "plik": "35_40_0_1_26_406_2063745.jpg",
        "pagina": "fol. 200r (200)",
        "rok": 1725,
        "kategoria": "Obdukcja / Wizja / Dylacja",
        "osoby_i_podmioty": "Marcin Bąkowski [Bąkowski]; Stanisław Sadowski [Sadowski]; Matyjasz Rudkowski [Rudkowski]; Wojciech Tokarz [Tokarz]; Łukasz Wójcik [Wójcik]; Puszkarski [Puszkarski?]; Kazimierski [Kazimierski?]; Matyjasz Koszykowicz [Koszykowicz]; Sebastyjan Stachowicz [Stachowicz]",
        "opis_pozycji": "Dalszy ciąg obdukcji Marcina Bąkowskiego przeciw Stanisławowi Sadowskiemu; wizja kradzieży pszenicy Matyjasza Rudkowskiego przez Wojciecha Tokarza i Łukasza Wójcika (12 XI 1725); obdukcja pobicia Matyjasza Koszykowicza przez Sebastyjana Stachowicza.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "200\n"
            "na paznogciu krwawym... dał winę Obducent Stanisławowi Sadowskiemu.\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Catharinae 1725 Anno.\n"
            "W sprawie między Marcinem Bąkowskim Aktorem a Pozwanym Stanisławem Sadowskim... daje się dylacya...\n"
            "Actum Feria 2da in Crastino Sancti Martini 1725 [12 XI 1725].\n"
            "Na instancyą Matyjasza Rudkowskiego byli deputowani z Urzędu na wizyą Sławetny Wojciech Tokarz i Łukasz Wójcik, którzy zeznali że widzieli co tej pszenicy zginęło w stodole aż do płotu Kazimierskiego...\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctae Catharinae 1725 Anno.\n"
            "Obducya Uczciwego Matyjasza Koszykowicza, który pokazał rany na głowie na samym środku... dał winę Sebastyjanowi Stachowiczowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 407,
        "plik": "35_40_0_1_26_407_2064143.jpg",
        "pagina": "fol. 200v (200v)",
        "rok": 1725,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Marcin Bąkowski [Bąkowski]; Kazimierz Słosiński [Słosiński]; Cetla [Cetla]; Lachman Słomowicz [Lachman Słomowicz]; Marcin Kowalczyk [Kowalczyk]; Kotlarczyk [Kotlarczyk]; Matyjasz Rudkowski [Rudkowski]; Kazimierz Kazimierski [Kazimierski]",
        "opis_pozycji": "Inkwizycja Marcina Bąkowskiego (świadek Kazimierz Słosiński Cetla o bójce u Lachmana Słomowicza z Kowalczykiem); sprawa Matyjasza Rudkowskiego przeciw Kazimierzowi Kazimierskiemu i jego żonie o kradzież pszenicy (nakaz przysięgi).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "200v\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctae Catharinae 1725 Anno.\n"
            "Na instancyą Marcina Bąkowskiego wysłuchana jest Inkwizycia:\n"
            "1mus Testis Uczciwy Kazimierz Słosiński Cetla sub Juramento recognovit: "
            "Że my siedząc u niewiernego Lachmana Słomowicza z żoną moją... widziałem że Marcina Kowalczyka uderzył... uciekł do Kotlarczyka.\n"
            "Actum Coram Officio Advocatiali ante Festum Sancti Andreae Apostoli 1725.\n"
            "W sprawie między Matyjaszem Rudkowskim Aktorem a Pozwanym Kazimierzem Kazimierskim i Małżonką jego o pszenicę z stodoły...\n"
            "Sąd nakazuje aby pozwany z Małżonką swoją i z synem przysięgła..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 408,
        "plik": "35_40_0_1_26_408_2064115.jpg",
        "pagina": "fol. 201r (201)",
        "rok": 1725,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Kazimierz Kazimierski [Kazimierski]; Malborski [Malborski]; Jakubowa Witkowska [Witkowska]; Słojan [Słojan]; Stachowicz [Stachowicz]",
        "opis_pozycji": "Zakończenie dekretu przeciw Kazimierzowi Kazimierskiemu (grzywna 15 zł, tydzień więzienia w ratuszu); inkwizycja i wyrok w sprawie Malborskiego przeciw Słojanowi i jego córce o publiczne zniewagi na rynku.",
        "kwoty_podatki": "15 zł (grzywna)",
        "transkrypcja": (
            "201\n"
            "po wykonanej przysiędze Aktor czyni publiczną deprekayą... grzywien No 15 per medium parti et Judicio y więzienia tydzień w Zamku siedzieć.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Imci Pana Malborskiego wysłuchana jest Inkwizycia:\n"
            "Uczciwa Jakubowa Witkowska recognovit: że słyszała kłótnie między Słojanem i Stachowiczem... do Małżonki Pana Malborskiego...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Panem Malborskim i Małżonką jego Aktorami a Pozwanym Słojanem i Małżonką jego i córką o zniewagi publiczne... "
            "Sąd nakazuje aby pozwany z małżonką poszedł na więzienie i publiczną deprekacyą uczynił... a córka ma dać grzywien 15..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 409,
        "plik": "35_40_0_1_26_409_2063720.jpg",
        "pagina": "fol. 201v (201v)",
        "rok": 1725,
        "kategoria": "Dylacja / Protestacja / Inkwizycja",
        "osoby_i_podmioty": "Kazimierz Barankowicz [Barankowicz]; Michał Żminda [Żminda]; Szymon Stankiewicz [Szymon Stankiewicz]; Matyjasz Rudkowski [Rudkowski]; Kazimierz Kazimierski [Kazimierski]; Adam Głowacki [Głowacki]; Andrzej Kurek [Kurek]; Matyjasz Liduch [Liduch?]; Marcin Bąkowski [Bąkowski]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]; Lachman [Lachman]",
        "opis_pozycji": "Sprawa Kazimierza Barankowicza z Michałem Żmindą o 12 zł (dylacja); protestacja Matyjasza Rudkowskiego przeciw Kazimierskiemu (29 XI 1725); protestacja Adama Głowackiego przeciw Andrzejowi Kurkowi o podłożenie ognia pod chałupę (30 XI 1725); inkwizycja Matyjasza Liducha przeciw Marcinowi Bąkowskiemu (świadek Grzegorz Pilaszkiewicz).",
        "kwoty_podatki": "12 zł / 10 zł",
        "transkrypcja": (
            "201v\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Kazimierzem Barankowiczem Aktorem a Pozwanym Michałem Żmindą o zł 12... daje się dylacya do poniedziałku.\n"
            "Actum sub Residentia Famati Simonis Stankiewicz in Vigilia Sancti Andreae 1725 Anno [29 XI 1725].\n"
            "Pan Matyjasz Rudkowski solennie się protestował po dekrecie przeciw Kazimierskiemu o obelgi.\n"
            "Actum in Crastino Sancti Andreae 1725 Anno [30 XI 1725].\n"
            "Uczciwy Adam Głowacki protestował się przeciw Andrzejowi Kurkowi że w nocy podłożył ogień pod chałupę...\n"
            "Actum Coram Officio Composito Feria 2da ante Festum Sancti Nicolai 1725 Anno.\n"
            "Na instancyą Uczciwego Matyjasza Liducha [?] wysłuchana Inkwizycia przeciw Marcinowi Bąkowskiemu... 1mus Testis Grzegorz Pilaszkiewicz: byłem w Lachmana kłócili się z Bąkowskim i rozwadzaliśmy ich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 410,
        "plik": "35_40_0_1_26_410_2063796.jpg",
        "pagina": "fol. 202r (202)",
        "rok": 1725,
        "kategoria": "Inkwizycja / Dylacja / Dekret",
        "osoby_i_podmioty": "Mikołaj Trzaskawka [Trzaskawka]; Lachman [Lachman]; Marcin Kowalczyk [Kowalczyk]; Laybuś [Laybuś]; Jędrych Jankowicz [Jankowicz]; Eliasz Moszkowicz [Eliasz Moszkowicz]; Matyjasz Frustek [Frustek?]",
        "opis_pozycji": "Zeznanie Mikołaja Trzaskawki o bójce u Lachmana (Marcin Kowalczyk); dylacja między Laybusiem a Jędrychem Jankowiczem; dekret w sprawie żyda Eliasza Moszkowicza przeciw Matyjaszowi Frustkowi o worek i dług za żyto oraz gorzałkę (15 zł, 3 zł 15 gr, 12 zł).",
        "kwoty_podatki": "15 zł; 3 zł 15 gr; 12 zł",
        "transkrypcja": (
            "202\n"
            "2dus Testis Mikołaj Trzaskawka sub Juramento haec formalia recognovit: "
            "Siedzieliśmy u Lachmana w karczmie... przyszedł Marcin Kowalczyk... potym poszli w taniec i zacięli się...\n"
            "Sub Eodem Actu.\n"
            "Między Niewiernym Laybusiem i małżonką jego Aktorami a Jędrychem Jankowiczem Pozwanym daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Niewiernym Eliaszem Moszkowiczem Aktorem a Pozwanym Matyjaszem Frustkiem o gorzałki szóstek [?], żyta korca pańskiego zł 15, zboża pszennego złotego 3 gr 15... "
            "Sąd nakazuje aby Aktor z małżonką dług swój zaręczony zł 12 przysiągł w bóżnicy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 411,
        "plik": "35_40_0_1_26_411_2064082.jpg",
        "pagina": "fol. 202v (202v)",
        "rok": 1725,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Marcin Bąkowski [Bąkowski]; Jan Liduch [Liduch?]; Łukasz Toporek [Toporek]; Piotr Potokowicz [Potokowicz]; Andrzej Zynkowicz [Zynkowicz]; Lisowski [Lisowski]; Kazimierz Kazimierski [Kazimierski]",
        "opis_pozycji": "Dekret w sprawie Marcina Bąkowskiego przeciw Janowi Liduchowi o pobicie (nakaz przysięgi); inkwizycja Łukasza Toporka (świadek Piotr Potokowicz o kradzieży hebla/świdra w domu podcechmistrza w czasie kolacyi); wykonanie przysięgi przez żonę Kazimierza Kazimierskiego.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "202v\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Marcinem Bąkowskim kowalczykiem Aktorem a Pozwanym Janem Liduchem o pobicie Aktora... Sąd nakazuje aby pozwany przysiągł w środę...\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Nicolai 1725 Anno.\n"
            "Na instancyą Uczciwego Łukasza Toporka wysłuchana Inkwizycia:\n"
            "1mus Testis Piotr Potokowicz recognovit: Żem był posłany z starszymi do domu Łukasza Toporka szukać świdra [?], który zginął w domu podcechmistrza... poszli szukać do Lisowskiego i znaleźli w szafie.\n"
            "Sub Eodem Actu.\n"
            "Uczciwy Kazimierz Kazimierski według dekretu ferowanego aby Małżonka jego przysięgła z synem swym... uczyniła zadosyć."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 412,
        "plik": "35_40_0_1_26_412_2064109.jpg",
        "pagina": "fol. 203r (203)",
        "rok": 1725,
        "kategoria": "Dekret / Kwitacja",
        "osoby_i_podmioty": "Łukasz Toporek [Toporek]; Andrzej Zynkowicz [Zynkowicz]; Lisowski [Lisowski]; Kazimierz Barankowicz [Barankowicz]; Michał Żminda [Żminda]; Leybuś Bochner [Leybuś Bochner]",
        "opis_pozycji": "Dekret w sprawie cechowej Łukasza Toporka przeciw Andrzejowi Zynkowiczowi o oskarżenie o kradzież śpiewu/przedmiotu i najście z młodszymi (kara 6 grzywien, 3 dni więzienia i przeprosiny w cechu); sprawa Kazimierza Barankowicza z Michałem Żmindą o 12 zł; zeznanie żyda Leybusia Bochnera o długu u Jabłońskiego.",
        "kwoty_podatki": "6 grzywien; 12 zł / 10 zł",
        "transkrypcja": (
            "203\n"
            "W sprawie między Uczciwym Łukaszem z Małżonką jego Aktorami a Pozwanym Andrzejem Zynkowiczem o zadanie Aktorowi podczas kolacyi śpiewu... "
            "Sąd nakazuje aby dał grzywien 6 per medium parti et Judicio y więzienia trzy dni siedzieć... i publiczną deprekayą w cechu uczynił.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Sławetnym Kazimierzem Barankowiczem Aktorem a Michałem Żmindą o zł 12...\n"
            "Sub Eodem Actu.\n"
            "Niewierny Leybuś Bochner personaliter stanąwszy... recognovit że z Jabłońskim..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 413,
        "plik": "35_40_0_1_26_413_2063738.jpg",
        "pagina": "fol. 203v (203v)",
        "rok": 1725,
        "kategoria": "Prawo miejskie / Taksacja / Dekret",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Stanisław Bzdzik [Bzdzik]; Szymon Jankowicz [Szymon Jankowicz]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Chordejowski [Chordejowski]; Herszko Wulf [Herszko Wulf]; Matyjasz Krzyżak [Krzyżak]; Dubiński [Dubiński]; Piotr Boćkowski [Boćkowski?]",
        "opis_pozycji": "Przyjęcie prawa miejskiego (magdeburskiego) przez Stanisława Bzdzika (18 VII 1725); taksacja kontusza sukna francuskiego (20 zł) i obdukcja okaleczonej ręki Matyjasza Krzyżaka przez mistrza Szymona Stankiewicza, Jana Chordejowskiego i żydów krawców (przed 21 XII 1725); dekret w sprawie Dubińskiego z Piotrem Boćkowskim o 15 zł.",
        "kwoty_podatki": "20 zł (taksa kontusza); 15 zł",
        "transkrypcja": (
            "203v\n"
            "Anno Domini 1725 18 Julii Sub Residentia Famati Laurentii Pilaszkowicz Honestus Stanislaus Bzdzik Petitor Suburbanus Jus Civile suscepit Juramentum...\n"
            "Actum Coram Officio Advocatiali in Residentia Famati Simonis Jankowicz ante Festum Sancti Thomae Apostoli 1725 Anno.\n"
            "Taksa kontusza soledynowego sukna francuskiego... za wolą Imci Pani Dzierżawczyni Oszacowali Sławetni Mistrzowie Szymon Stankiewicz, Jan Chordejowski i inni Bracia Cechowi jako i Niewierny Herszko Wulf za zł 20... "
            "Pracowity Matyjasz Krzyżak... był okaleczony na palcu u lewej ręki...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Niewiernym Dubińskim Aktorem a Piotrem Boćkowskim o zł 15..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 414,
        "plik": "35_40_0_1_26_414_2063978.jpg",
        "pagina": "fol. 204r (204)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Protestacja / Obdukcja",
        "osoby_i_podmioty": "Tomasz Żminda [Żminda?]; Paweł Tokarczyk [Tokarczyk]; Tomasz Czeliga [Czeliga?]; Kępina [Kępina]; Stanisław Zysk [Zysk]; Wojciech Galant [Galant]; Kazimierz Łysak [Łysak]",
        "opis_pozycji": "Pierwsze akta z 1726 r. (przed i po Trzech Królach): inkwizycja Tomasza o pobicie żony i sióstr (świadek żołnierz z kompanii rotmistrza); protestacja przeciw Janowej Kępinie i jej synom o pobicie matki i żony; obdukcja pobitego Wojciecha Galanta przeciw Kazimierzowi Łysakowi.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "204\n"
            "Actum Coram Officio Advocatiali Feria [?] ante Festum Trium Regum 1726 Anno.\n"
            "Na instancyą Uczciwego Tomasza wysłuchana Inkwizycya... 1mus Testis Żołnierz z kompanii Imci Pana Rotmistrza... widział że żonę bił...\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum SS. Trium Regum 1726 Anno.\n"
            "Przed tymże Urzędem protestował przeciw Uczciwej Janowej Kępinie i Synom jej... za włosy ciągnęli i nogami bili...\n"
            "Sub Eodem Actu.\n"
            "Będąc prawie za nieżywego przywieziony Wojciech Galant skarżył na jednego Uczciwego Kazimierza Łysaka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 415,
        "plik": "35_40_0_1_26_415_2063918.jpg",
        "pagina": "fol. 204v (204v)",
        "rok": 1726,
        "kategoria": "Protestacja / Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Wojciech Blinowiak [Blinowiak]; Jędrych Czapka [Czapka]; Kazimierz Łysak [Łysak]; Stanisław Gąska [Gąska]; Andrzej Szygowski [Szygowski]; Błażej Widomski [Widomski]; Wojciech Łysak [Łysak]; Tomasz Widomski [Widomski]; Tomasz Łysak [Łysak]; Józef Jardzyk [Jardzyk]",
        "opis_pozycji": "Protestacja i obdukcja Wojciecha Blinowiaka włodarza stróskiego; kradzież czapki Jędrychowi Czapce w karczmie u Łysaka (2 zł); obdukcja Stanisława Gąski; obdukcja Andrzeja Szygowskiego, Błażeja i Tomasza Widomskich przeciw Wojciechowi i Tomaszowi Łysakom; początek inkwizycji ze wsi Zakrzów (świadek Józef Jardzyk).",
        "kwoty_podatki": "2 zł (czapka)",
        "transkrypcja": (
            "204v\n"
            "Wojciech Blinowiak Stróski Włodarz także się protestował y swe rany pokazał...\n"
            "Sub Eodem Actu.\n"
            "Będąc niewinnym Jędrych Czapka podczas chałasu w domu... czapka zginęła... u Kazimierza Łysaka za zł 2...\n"
            "Sub Eodem Actu.\n"
            "Pracowity Stanisław Gąska przyszedł z swym bratem w głowę kijem uderzony... daje winę Kazimierzowi Łysakowi.\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem stanąwszy Pan Andrzej Szygowski z Pracowitym Błażejem Widomskim pokazali rany... przeciw Wojciechowi Łysakowi i Tomaszowi Łysakowi...\n"
            "Actum Coram Officio Composito.\n"
            "Na instancyą Pracowitych Widomskiego i Brata jego ze wsi Zakrzowa wysłuchana Inkwizycya... 1mus Testis Uczciwy Józef Jardzyk..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 416,
        "plik": "35_40_0_1_26_416_2063841.jpg",
        "pagina": "fol. 205r (205)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Protestacja / Testament",
        "osoby_i_podmioty": "Józef Jardzyk [Jardzyk]; Galant [Galant]; Stanisław Jardzyk [Stanisław Jardzyk]; Adam Potokowicz [Adam Potokowicz]; Matyjasz Fedak [Fedak?]; Jan Dawidowicz [Dawidowicz]; Matyjasz Rudkowski [Rudkowski]",
        "opis_pozycji": "Dalszy ciąg zeznań Józefa Jardzyka i Stanisława Jardzyka o zajściu w karczmie w Zakrzowie w dzień św. Marcina; protestacja Adama Potokowicza przeciw Matyjaszowi Fedakowi o zniewagi u Jana Dawidowicza; stawienie się Matyjasza Rudkowskiego w sprawie rozporządzenia testamentowego małżonki (25 I 1726).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "205\n"
            "że przyszedłszy sobie w dzień św. Marcina we wsi Zakrzowie do Maryanki... Młynarz i Stary Galant tańcowali... "
            "potym Galant poszedł na dwór i przyprowadził syna... z Widomskimi się stała bójka...\n"
            "2dus Testis Uczciwy Stanisław Jardzyk similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "Protestatio Sławetnego Adama Potokowicza przeciw Uczciwemu Matyjaszowi Fedakowi [?] o słowa nieuczciwe na gospodzie u Jana Dawidowicza...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Conversionis Sancti Pauli 1726 [25 I 1726].\n"
            "Do tegoż Urzędu Pan Matyjasz Rudkowski przystąpiwszy Małżonkę swą w dużej słabości będącą prosił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 417,
        "plik": "35_40_0_1_26_417_2063986.jpg",
        "pagina": "fol. 205v (205v)",
        "rok": 1726,
        "kategoria": "Testament / Manifestacja",
        "osoby_i_podmioty": "Matyjasz Rudkowski [Rudkowski]; Maryanna Stokarowa [Stokarowa]; Anna Pilaszkiewiczowa [Pilaszkiewiczowa]; Adam Potokowicz [Adam Potokowicz]; Andrzej Sadowski [Sadowski]; Andrzej Zdyb [Zdyb]; Stanisław Biegaj [Biegaj]; Michał Rozniata [Rozniata]; Jan Sobieszczański [Sobieszczański]; Stanisław Sobieszczański [Sobieszczański]; Szmul Libman [Libman?]; Jam Obywatel [Jam?]",
        "opis_pozycji": "Zapis majątkowy i testamentowy Matyjasza Rudkowskiego na rzecz żony (po pierwszej żonie Annie Pilaszkiewiczowej, woły, krowy, zboże, dług 6 zł u Maryanny Stokarowej; świadkowie Adam Potokowicz, pisarz Andrzej Sadowski, ławnik Andrzej Zdyb, wójt Stanisław Biegaj); manifestacja szlachetnych Michała Rozniaty i Jana oraz Stanisława Sobieszczańskich przeciw żydom Libmanowi i Jamowi o napaść z szablą i toporem na podcieniu (po 25 I 1726).",
        "kwoty_podatki": "6 zł",
        "transkrypcja": (
            "205v\n"
            "imieniem Małżonki swego aby była rozporządzona... na rolach zasianych... zł 6 u Pani Maryannowej Stokarowej... "
            "Po żonie zaś mej nieboszczce Annie Pilaszkiewiczowej... jest synów dwóch... wołów parę sprzedał... krów dwie, jałowica... "
            "Praesentes byli Sławetni Mężowie Adam Potokowicz, Andrzej Sadowski Pisarz, Andrzej Zdyb Ławnik, Stanisław Biegaj Wójt.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Conversionis Sancti Pauli 1726 Anno.\n"
            "Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzeni Ichmość Panowie Michał Rozniata, Jan Sobieszczański i Pan Stanisław Bracia Rodzeni "
            "solennie się manifestowali przeciw Niewiernemu Libmanowi i Jamowi Obywatelowi tutejszemu... na podcieniu w dzień niedzielny szablą i toporem rąbać chcieli..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 418,
        "plik": "35_40_0_1_26_418_2064015.jpg",
        "pagina": "fol. 206r (206)",
        "rok": 1726,
        "kategoria": "Manifestacja / Inkwizycja",
        "osoby_i_podmioty": "Michał Rozniata [Rozniata]; Stanisław Sobieszczański [Sobieszczański]; Michał Sobieszczański [Sobieszczański]; Tomasz Tyrawski [Tyrawski]; Marcin Koza [Marcin Koza]; Eliasz Cyrulik [Eliasz Cyrulik]; Łukasz Wójcik [Wójcik]",
        "opis_pozycji": "Podpisy własnoręczne Michała Rozniaty i Michała Sobieszczańskiego pod manifestacją (z aresztem szabli do dalszej inkwizycji); inkwizycja Tomasza Tyrawskiego w sprawie bójki u Leybusia (zeznania Marcina Kozy, żyda Eliasza Cyrulika i Łukasza Wójcika, 5 II 1726).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "206\n"
            "palec wybił... na co świadectwo mają... własnoręcznie podpisali: Michał Rozniata Sobieszczański [autograf].\n"
            "Ta szabla do dalszej inkwizycji i rozsądku w areszcie zostaje: Pan Michał Sobieszczański.\n"
            "Actum Feria 3tia ipso Festo Sanctae Agathae 1726 Anno [5 II 1726].\n"
            "Na instancyą Uczciwego Tomasza Tyrawskiego wysłuchana jest Inkwizycya:\n"
            "1mus Testis Uczciwy Marcin Koza recognovit: u Leybusia kiedy hałas czynili z Tyrawskiego jeden uderzył go w gębę...\n"
            "2dus Testis Niewierny Eliasz Cyrulik to zeznał: Panowie Szlachta za czupryny trzymali i w podwórzu się walali...\n"
            "3tius Testis Uczciwy Łukasz Wójcik recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 419,
        "plik": "35_40_0_1_26_419_2063865.jpg",
        "pagina": "fol. 206v (206v)",
        "rok": 1726,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Krzysztof Cetlyczyk [Cetlyczyk?]; Marcin Koza [Marcin Koza]; Józef Jeżowski [Jeżowski]; Tomasz Tyrawski [Tyrawski]; Łukasz Wójcik [Wójcik]",
        "opis_pozycji": "Zeznanie Krzysztofa Cetlyczyka; dekret w sprawie szlachetnego Józefa Jeżowskiego przeciw Tomaszowi Tyrawskiemu o publiczne pobicie na rynku przed Leybusiem (kara 10 grzywien, 3 dni więzienia i przeprosiny); sprawa Marcina Kozy przeciw Łukaszowi Wójcikowi (6 II 1726).",
        "kwoty_podatki": "10 grzywien",
        "transkrypcja": (
            "206v\n"
            "4tus Testis Krzysztof Cetlyczyk [?] recognovit jako i Marcin Koza.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Szlachetnym Panem Józefem Jeżowskim Aktorem a Pozwanym Tomaszem Tyrawskim o pobicie Aktora w błocie przed Leybusiem publicznie na rynku... "
            "Sąd skazuje pozwanego na grzywien No 10, siedzenie 3 dni i publiczną deprekacyą.\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum Sanctae Agathae 1726 [6 II 1726].\n"
            "W sprawie między Marcinem Kozą Aktorem a Pozwanym Łukaszem Wójcikiem o powadzenie się w gospodzie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 420,
        "plik": "35_40_0_1_26_420_2063723.jpg",
        "pagina": "fol. 207r (207)",
        "rok": 1726,
        "kategoria": "Dekret / Rachunki / Poręczenie",
        "osoby_i_podmioty": "Marcin Koza [Marcin Koza]; Łukasz Wójcik [Wójcik]; Stanisław Grymuza [Grymuza]; Lochla [Lochla]; Abram Stary [Abram Stary]; Zorayski [Zorayski?]; Laybuś Ryzykowicz [Ryzykowicz]; Maryanka [Maryanka]; Onuś Maryanczyn [Maryanczyn?]; Córka Izraelowa [Izraelowa]; Wigdor [Wigdor]; Wojciech Zdyb [Zdyb]; Lisowski [Lisowski]; Adam Składka [Składka?]; Marcin Cwoka [Cwoka]; Szymon Truskawka [Truskawka]",
        "opis_pozycji": "Zakończenie sprawy Marcina Kozy z Łukaszem Wójcikiem (grzywna 4 zł, tydzień więzienia); rejestr spłaconych długów Marcina Kozy za żonę (wdowę po Stanisławie Grymuzie) u 11 wierzycieli żydowskich i chrześcijańskich (suma 101 zł 7 gr); poręczenie Szymona Truskawki za sługę Adama Składkę u Marcina Cwoki.",
        "kwoty_podatki": "4 zł; suma długów 101 zł 7 gr (5 + 2/20 + 45 + 2/2 + 11 + 4 + 1 + 0/15 + 14 + 3 + 13 zł)",
        "transkrypcja": (
            "207\n"
            "aby się przy sądzie przeprosili... grzywien 4 i więzienia tydzień siedzieć.\n"
            "Sub Eodem Actu.\n"
            "Regestr Oblatowany długów które płacił Uczciwy Marcin Koza z swey własney pracy... za żonę swoją a nieboszczyka Stanisława Grymuzy:\n"
            "1mo Lochli wypłacił zł 5; 2do Abramowi Staremu zł 2 gr 20; 3tio Zorayskiemu z prowizyą zł 45; 4to Ryzykowiczowi Laybusiowi zł 2 gr 2; "
            "5to Maryance zł 11; 6to Onususi Maryanczyney zł 4; Corce Izraelowey Starszey zł 1; 8 Wigdorowi za miód y flaszy gr 15; "
            "9no Woyciechowi Zdybiowi zł 14; 10mo Lisowskiemu zł 3; 11 Maryanczyney Corce zł 13. Summa facit Zło: No 101 / 7.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem sługa Adam Składka u Uczciwego Marcina Cwoki w suspicyi... prosił Szymona Truskawki na rękojmię..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 421,
        "plik": "35_40_0_1_26_421_2064127.jpg",
        "pagina": "fol. 207v (207v)",
        "rok": 1726,
        "kategoria": "Poręczenie / Kontrakt / Protestacja",
        "osoby_i_podmioty": "Adam Składka [Składka?]; Marcin Cwoka [Cwoka]; Szymon Truskawka [Truskawka]; Wojciech Rejek [Rejek]; Szymon Stankiewicz [Szymon Stankiewicz]; Mikołaj Bzdzik [Bzdzik]; Michał Żminda [Żminda]",
        "opis_pozycji": "Zakończenie poręczenia z krzyżykami niepiśmiennych Szymona Truskawki i Adama Składki; przyjęcie na strażnikostwo Wojciecha Rejka za 32 zł na rok (przed św. Maciejem 1726); protestacja organmistrza Mikołaja Bzdzika przeciw Michałowi Żmindzie o pobicie w izbie przy piciu piwa.",
        "kwoty_podatki": "32 zł (pensja strażnika na rok)",
        "transkrypcja": (
            "207v\n"
            "Szymon Truskawka za niego odpowiada... Kładą znaki krzyża świętego: Szymon Truskawka +, Adam Składka +.\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Mathiae 1726 Anno.\n"
            "Pod tymże Aktem Uczciwy Wojciech Rejek przystał na strażnikostwo który się ujednał za złotych 32 na rok.\n"
            "Sub Residentia Famati Simonis Stankiewicz Feria 5ta ante Festum Sancti Mathiae [1726].\n"
            "Przed tymże Urzędem personaliter stanąwszy Pan Mikołaj Bzdzik Organmistrz solennie się protestował przeciw Sławetnemu Michałowi Żmindzie, "
            "który protestanta w izbie najachawszy, piwa na głowę i za włosy targał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 422,
        "plik": "35_40_0_1_26_422_2064071.jpg",
        "pagina": "fol. 208r (208)",
        "rok": 1726,
        "kategoria": "Protestacja / Zarządzenie / Dekret",
        "osoby_i_podmioty": "Michał Żminda [Żminda]; Mikołaj Bzdzik [Bzdzik]; Szymon Stankiewicz [Szymon Stankiewicz]; Leybusiowa [Leybusiowa?]; Kasper Frankiewicz [Frankiewicz]",
        "opis_pozycji": "Dalszy ciąg protestacji organmistrza Mikołaja Bzdzika przeciw Michałowi Żmindzie (napaść u Szymona Stankiewicza); rozkaz komisarza biskupa krakowskiego o zakazie służby dziewek i kobiet chrześcijańskich u Żydów (z incydentem zamknięcia żydówki w komorze i wyzwiskami); początek dekretu w sprawie wójta Kaspra Frankiewicza.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "208\n"
            "Żminda zbesztawszy słowy nieuczciwymi protestanta... przyszedł do Sławetnego Szymona Stankiewicza... i tam powtórnie stolarzowi dał dwa razy w gębę.\n"
            "Actum Coram Officio Composito Feria 6ta ante Festum S. Mathiae Apostoli 1726.\n"
            "Przed tymże Urzędem posłany z Urzędu Ławnik z Strażnikami Miejskimi aby dziewki y kobiety do więzienia pobrali, aby Żydom nie służyły, mając Urząd rozkaz od Imci Biskupa Krakowskiego y w Kommissyi opisany aby żaden Żyd nie ważył się trzymać Katoliczek w domu do usług... "
            "żydówka... do komory zamknęła i słowy nieuczciwymi zbeształa...\n"
            "Actum Coram Officio Composito Feria 6ta 1726 Anno. 208.\n"
            "W sprawie między Zacnie Sławetnym Panem Kasprem Frankiewiczem Wójtem na ten czas Kraśnickim Aktorem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 423,
        "plik": "35_40_0_1_26_423_2063814.jpg",
        "pagina": "fol. 208v (208v)",
        "rok": 1726,
        "kategoria": "Dekret / Zapis / Elekcja",
        "osoby_i_podmioty": "Kasper Frankiewicz [Frankiewicz]; Michał Żminda [Żminda]; Michał Wolak [Wolak]; Piotr Wolak [Wolak]; Matyjasz Koszykowicz [Koszykowicz]; Szymon Stankiewicz [Szymon Stankiewicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]",
        "opis_pozycji": "Wyrok w sprawie wójta Kaspra Frankiewicza przeciw Michałowi Żmindzie za targnięcie się z pięścią jak na ojca (więzienie w Bramie Krakowskiej, 6 grzywien, publiczne przeprosiny); ugoda ratalna braci Michała i Piotra Wolaków z Matyjaszem Koszykowiczem (24 zł w 6 ratach, po 5 zł?); przekazanie rezydencji burmistrzowskiej przez Szymona Stankiewicza Wawrzyńcowi Pilaszkowiczowi (23 II 1726).",
        "kwoty_podatki": "6 grzywien; 24 zł (6 rat)",
        "transkrypcja": (
            "208v\n"
            "a Pozwanym Sławetnym Michałem Żmindą o rzucenie się i targnięcie z pięścią jak na Ojca swego... "
            "Sąd nakazuje aby pozwany na Bramie Krakowskiej w więzieniu siedział i grzywien sześć dał (parti 4, sądowi 2) i publiczną deprekacyą uczynił.\n"
            "Sub Eodem Actu.\n"
            "Będąc winnymi Uczciwi Michał i Piotr Wolacy Bracia Rodzeni Uczciwemu Matyjaszowi Koszykowiczowi zł 24... wypłacać w ratach sześciu (pierwsza na kwiaty 1726, druga ś. Jerzy, trzecia św. Jan, czwarta Narodzenie NMP, piąta św. Michał, szósta św. Marcin)...\n"
            "Sub Eodem.\n"
            "Oddał Rezydencyą Sławetny Szymon Stankiewicz Rezydencyą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 424,
        "plik": "35_40_0_1_26_424_2064001.jpg",
        "pagina": "fol. 209r (209)",
        "rok": 1726,
        "kategoria": "Dylacja / Intromisja / Dekret",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Mikołaj Bzdzik [Bzdzik]; Michał Żminda [Żminda]; Jędrych Kurpiński [Kurpiński?]; Jędrych Kozłowski [Kozłowski]; Marcin Koza [Marcin Koza]; Jan Chordejowski [Chordejowski]; Barbara Chordejowska [Chordejowska]; Mikołaj Okon [Okoń]; Berko [Berko]; Maryanna Brzeżkowa [Brzeżkowa?]",
        "opis_pozycji": "Zapis przekazania rezydencji Pilaszkowiczowi (23 II 1726); dylacja Mikołaja Bzdzika z Michałem Żmindą (z udziałem księży Jędrycha Kurpińskiego i Jędrycha Kozłowskiego); intromisja i sprzedaż ogródka Więckowskiego alias Grymuzińskiego przez Mikołaja Okonia Janowi i Barbarze Chordejowskim za 44 zł; początek sprawy żyda Berka przeciw Maryannie Brzeżkowej o pobicie.",
        "kwoty_podatki": "44 zł (ogródek)",
        "transkrypcja": (
            "209\n"
            "Sławetnemu Wawrzyńcowi Pilaszkowiczowi Dnia 23 Febr: 1726 Anno.\n"
            "Actum Coram Officio Composito Feria 4ta post Festum San. Mathiae Apostoli 1726 Anno.\n"
            "W sprawie między Panem Mikołajem Bzdzikiem Aktorem a Sławetnym Michałem Żmindą... Imść X. Jędrych Kurpiński [?] i Imść X. Jędrych Kozłowski... daje się dylacya...\n"
            "Actum Coram Officio Composito Feria 6ta ante Dominicam Cinerum 1726 Anno.\n"
            "Intromissia Ogródka Więckowskiego ab ante Grymuzińskiego leżącego na błoniu między chałupą Marcina Kozy a Jana Chordejowskiego... sprzedał Sławetny Mikołaj Okoń... kupili Jan Chordejowski y Barbara Małżonkowie za summę Złotych No 44.\n"
            "Actum Coram Officio Composito Feria 4ta ante Dominicam Reminiscere 1726 Anno.\n"
            "W sprawie między Niewiernym Berkiem Aktorem a Pozwaną Maryanną Brzeżkową [?] o pobicie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 425,
        "plik": "35_40_0_1_26_425_2063835.jpg",
        "pagina": "fol. 209v (209v)",
        "rok": 1726,
        "kategoria": "Dylacja / Dekret",
        "osoby_i_podmioty": "Berko [Berko]; Maryanna Brzeżkowa [Brzeżkowa?]; Maryanna Wolakowa [Wolakowa]; Jan Grotka [Grotka]; Matyjasz Wileński [Wileński?]; Jan Grotka [Grotka]; Mazurkowski [Mazurkowski?]",
        "opis_pozycji": "Dalszy ciąg sprawy Berka z Maryanną Brzeżkową; dylacja w sprawie Maryanny Wolakowej przeciw Janowi Grotce; dekret w sprawie Matyjasza Wileńskiego przeciw Janowi Grotce o rozliczenie kontrybucji (7 zł), półkorca żyta (1 zł 22 gr), osepki, owsa i jęczmienia po śmierci żony oraz szkody w stodole i na miedzy Mazurkowskiej (nakaz przysięgi).",
        "kwoty_podatki": "7 zł (kontrybucja); 1 zł 22 gr (półkorzec żyta)",
        "transkrypcja": (
            "209v\n"
            "powiada że pozwana biła... daje się obiemu stronom dylacya.\n"
            "Actum Coram Officio Composito Feria 5ta ante Dominicam Reminiscere 1726 Anno.\n"
            "Między Uczciwą Maryanną Wolakową a Pozwanym Uczciwym Janem Grotką daje się dylacya...\n"
            "Actum Coram Officio Composito ante Dominicam Reminiscere in Crastino Feria 6ta 1726 Anno.\n"
            "W sprawie między Uczciwym Matyjaszem Wileńskim [?] a Pozwanym Uczciwym Janem Grotką o różne pretensye: "
            "1mo Na łaskę kontrybucyi wziął pozwany zł 7; Item Żyta półkorca za niego zł 1 gr 22... Owsa i jęczmienia po śmierci i w osepce... o miedzę u Mazurkowskiej... "
            "Sąd nakazuje aby pozwany przysiągł w środę blisko przyszłą..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 426)), "Błąd ciągłości numeracji skanów 1..425"

with open("main_data_j26_part17.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j26_part17.json: łącznie {len(main_data)} skanów (dodano {len(nowe_skany)} nowych).")
