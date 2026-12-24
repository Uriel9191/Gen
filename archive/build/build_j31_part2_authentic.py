#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 31 (skany 26-50 z 497, pag. 11-23, rok 1738, wzm. 1725).
Łączy rekordy Partii 1 (#1-#25) z nowymi rekordami (#26-#50) do main_data_j31_part2.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part1.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

records_part2 = [
    {
        "nr_skanu": "26",
        "pagina": "pag. 11",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Michał Grymuza (protestant z żoną); Mikołaj Biegay (szafarz, pozwany); "
            "Maciej Fruga (poszkodowany); Franciszek Potokowicz (ławnik, wizytator / protestant); Mikołaj Grzymek (ławnik, wizytator / protestant); "
            "Andrzej Sadowski (pisarz, wizytator); Józef Godowski (taksator); Wawrzyniec Zazdryk [Wawrzyniec Zuzdryk?] (taksator); "
            "Wojciech Żakowski (pozwany); Marcin Cwieka (pozwany); Jędrzey Tomaszewicz [Jędrzey Tomaszowicz?] (pozwany)"
        ),
        "kategoria": "Protestacje / Wizja szkody",
        "opis_sprawy": "Trzy wpisy z maja 1738 r.: 1) dokończenie protestacji Michała Grymuzy przeciw szafarzowi Mikołajowi Biegajowi o grabienie brzemiennej żony na pogotowie 10 gr; 2) wizja szkody w życie Macieja Frugi dokonana przez ławników Franciszka Potokowicza i Mikołaja Grzymka, pisarza Andrzeja Sadowskiego oraz Józefa Godowskiego i Wawrzyńca Zazdryka (uznano 15 snopów szkody: 10 do oddania przez Wojciecha Żakowskiego i Marcina Cwiekę, 5 przez Jędrzeja Tomaszewicza); 3) początek protestacji ławników przeciw Wojciechowi Żakowskiemu o zniewagę podczas wizji (ciąg dalszy na pag. 11v).",
        "kwoty_i_podatki": "10 gr pogotowego; 15 snopów szkody w życie (10 + 5 snopów)",
        "transkrypcja": (
            "11.\n"
            "...gdzie protestanta nie zdybali tylko żonę jego tenże protestant będący winnym pogotowego gr 10 za które kazał słudze grabież wziąć w tym małżonka protestantowa chciała wydrzeć koszule słudze która będąc w ciąży blisko na czasie gdzie się wydzierając poszarpała która zaraz mówiła do szafarza pamiętaycież że broń Boże jakiego przypadku to na nikogo inszego narzekać nie będę tylko na was jako by stał taki casus że dziecię nieżywe porodziła na którym dziecięciu skurczem miejscami pogonita.\n"
            "Sub Eodem Actu\n"
            "Wizya Szkody w Życie Uczciwego Macieia Frugi do którey szkody byli deputowani Sławetni Mężowie Franciszek Potokowicz, Mikołay Grzymek Ławnicy, Andrzey Sadowski Pisarz ciż Mężowie przybrali do siebie Uczciwych Józefa Godowskiego y Uczciwego Wawrzyńca Zazdryka którzy pomienieni pięciu mężow uznali szkody w życie snopow 15 na snopow 10 powinni się pomiarkować do oddania pomienionemu Frudze Uczciwy Woyciech Żakowski z Uczciwym Marcinem Cwieką, snopow zaś 5 powinien będzie pomienionemu Frudze Tomaszewicz pod czas żniw albo się szkoda większa znayduie w życie ale pomienieni mężowie tey szkody nie przyznali gdyż dawne spasienie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Sławetni Franciszek Potokowicz Ławnik y Mikołay Grzymek Ławnik Solennie się protestowali przeciw Uczciwemu Woyciechowi Żakowskiemu strony będąc deputowani z ramienia Zacnie Sławetnego Pana Woyta na wizyą do szkody w życie pomieniony Woyciech Żakowski..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "27",
        "pagina": "pag. 11v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (ławnik, protestant); Mikołaj Grzymek (ławnik); Wojciech Żakowski (pozwany); "
            "Maciej Fruga (protestant); Marcin Cwieka (wspomniany); "
            "Michał Grymuza (dłużnik); Piotr Potokowicz (wierzyciel z żoną Jadwigą); Jadwiga Potokowiczowa (wierzycielka)"
        ),
        "kategoria": "Protestacje / Obligacja zastawna",
        "opis_sprawy": "Trzy wpisy z maja 1738 r.: 1) dokończenie protestacji ławników Franciszka Potokowicza i Mikołaja Grzymka przeciw Wojciechowi Żakowskiemu o znieważenie przy wizji; 2) protestacja Macieja Frugi przeciw Wojciechowi Żakowskiemu o obelgi po wizji szkody 15 snopów żyta (wspomniany Marcin Cwieka); 3) obligacja zastawna Michała Grymuzy dla Piotra i Jadwigi Potokowiczów na 26 zł 15 gr z puszczeniem niwki na trzy lata aż do r. 1740 (podpis krzyżem: Michał Grymuza +).",
        "kwoty_i_podatki": "15 snopów żyta; obligacja 26 zł 15 gr na 3 lata (do 1740 r.)",
        "transkrypcja": (
            "11v\n"
            "...począł zębami zgrzytać na Sław. Franciszka Potokowicza y ledwo co w gębę nie dał temu zastępcy sądzącemu mówiąc że boday cię za swój sąd taki szatan synu w żydzie wszystkich którzy na tey wizyi byli konfundował w domu Zacnie Sławetnego Pana Woyta czego wypisać nie można ale ciż sami swoję zniewagę ustnie przed Sądem opowiedzą każdy z osobna.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Uczciwy Maciey Fruga personaliter stanąwszy Uczciwy Solennie się protestował przeciw Uczciwemu Woyciechowi Żakowskiemu iż temu będąc przyznanych snopow 15 za szkodę uczynioną w życie po przeczytaniu y nakazaniu snopow do oddania na dwoch ich po piąciu na Żakowskiego y na Marcina Cwiekę tegoż pomienionego protestanta słowy nieuczciwemi publikował y skurwysynu szelmo y inszemi słowy nieuczciwemi publikował wołając zemsty żeby cię było pioruny zabiły o co protestant iterum atque iterum protestował się na które słowa słychane tych wszystkich ma którzy byli na tey wizyi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Pentecostes Proxima 1738\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Michał Grymuza będąc na ciele y umyśle zdrowy nie przymuszony jasnie jawnie dobrowolnie zeznat iż on zaciągnął y pożyczył sposobem długu u Sławetnego Piotra Potokowicza y Jadwigi Małżonki jego Złotych Dwadziescia szesc y gr 15 w której summie puszcza pomieniony Michał Grymuza pomienionym Małżonkom niwkę koło kowalki na górze w prowizyi do oddania pomienionych Zło 26 gr 15 na lat trzy którą niwkę ma używać bez żadney kłótni od ninieyszego Roku aż do Roku 1740 na co jako pisać nieumiejący swą ręką własną znak krzyża świętego położył:\n"
            "Michał Grymuza +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "28",
        "pagina": "pag. 12",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Michał Grymuza (sprzedawca); Adam Sołoniak (nabywca z żoną Ewą); Ewa Sołoniakowa [Ewa Przypadowska?] (nabywczyni); "
            "Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (burmistrz); Stanisław Kidacki (burmistrz); "
            "Józef Łaszkowicz (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski); "
            "Mikołaj Nowaczek (aktor); Tomasz Nowaczek (pozwany)"
        ),
        "kategoria": "Intromisja / Dekret spadkowy",
        "opis_sprawy": "Dwa wpisy z maja 1738 r.: 1) intromisja do niwki Grymuzinskiej na Przedmieściu Górach należącej Michałowi Grymuzie po jego rodzicach, sprzedanej Adamowi Sołoniakowi i Ewie de gente Przypadowskiej za 70 zł (obecni burmistrzowie Szymon Marszałek, Andrzej Zdybiowicz, Franciszek Kosidło, Stanisław Kidacki, ławnicy Józef Łaszkowicz i Mikołaj Grzymek, pisarz Andrzej Sadowski i sługa miejski Andrzej Gawlik); 2) początek sprawy braci rodzonych Mikołaja i Tomasza Nowaczków o podział ćwierci pola, chałupy i stodoły po rodzicach i spłatę trzeciej siostry (40 zł spłacone przez Mikołaja — ciąg dalszy na pag. 12v).",
        "kwoty_i_podatki": "70 zł za niwkę Grymuzińską na Górach; 40 zł spłaty siostry",
        "transkrypcja": (
            "12.\n"
            "Sub Eodem Actu\n"
            "Intromissya do Niwki Grymuzińskiej na Przedmieściu Gorach leżącej naturalnym sposobem Sławetnemu Michałowi Grymuzie po jego rodzicach należącej którą przedał pomieniony Michał Grymuza Sławetnemu Adamowi Sołoniakowi y Ewie de gente Przypadowskiej Małżonce jego y ich Sukcessorom za summę Złotych Siedmdziesiąt gotowych rzetelnie odliczonych pieniędzy na którey Intromissyi byli Sławetni Mężowie Szymon Marszałek, Andrzey Zdybiowicz, Franciszek Kosidło, Stanisław Kidacki Burmistrzowie, Józef Łaszkowicz, Mikołay Grzymek Ławnicy, Andrzey Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Sanctae Trinitatis pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Mikołajem Nowaczkiem Aktorem a Pozwanym Uczciwym Tomaszem Nowaczkiem Bracią rodzoną ato ratione podziału ćwierci pola chałupy y stodoły do którego podziału było ich dwoch braci wyżey pomienionych y trzecia siostra którato ćwierć pola chałupa y stodoła były dobra macierzyste taż siostra poszedłszy za mąż pretendowała spłacenia z teyże ćwierci chałupy y stodoły którey spłacił tenże pozwany z starszego brata Mikołaja co Urząd wysadził ludzi wiary godnych sąsiadow bliskich tegoż gruntu którzy przysądzili teyże siostrze ich ex quo że macierzyste dobra były aby Mikołay Nowaczek spłacił za kwaterę pola za połowę chałupy y połowę stodoły którey dał tenże pomieniony Mikołay Nowaczek Zło: 40 jako go Urzędnie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "29",
        "pagina": "pag. 12v",
        "data_rok": "1738 (wzm. 1725)",
        "osoby_i_podmioty": (
            "Wojciech Właczek [Wojciech Wolaczek?] (nieboszczyk, szwagier Nowaczków 1725); Teresa Właczkowa (siostra Nowaczków 1725); "
            "Mikołaj Nowaczek (aktor); Tomasz Nowaczek (pozwany); "
            "Michał Grymuza (aktor z żoną); Mikołaj Biegay (szafarz, pozwany)"
        ),
        "kategoria": "Dekret spadkowy / Sprawa karna",
        "opis_sprawy": "Dwa wpisy z maja 1738 r.: 1) dokończenie sprawy braci Mikołaja i Tomasza Nowaczków (powołanie kwitacji siostry Teresy z mężem nieboszczykiem Wojciechem Właczkiem z 14 maja 1725 r.; rozliczenie spalonej w 1738 r. stodoły ze zbożem aktora, 37 zł na parę wołów i 16 zł za cielca — nakaz dopłaty 10 zł na św. Franciszek i ustąpienia Tomasza z kwatery); 2) początek sprawy Michała Grymuzy z małżonką przeciw szafarzowi Mikołajowi Biegajowi o nieżywego dziecięcia porodzenie (ciąg dalszy na pag. 13).",
        "kwoty_i_podatki": "10 zł dopłaty bratu (wzm. 37 zł, 8 zł, 16 zł, 24 zł)",
        "transkrypcja": (
            "12v\n"
            "...kwitowała z mężem swym nieboszczykiem Wojciechem Właczkiem w Roku 1725 Dnia 14 Maia na co jako pisać nieumiejętni na teyże kwitacyi swemi rękami znaki krzyża świętego położyli jako już nie mają mieć żadney pretensyi do kwatery pola, połowy chałupy y połowy stodoły ani sukcessorowie ich z tey siostry Teresy pochodzących. Do drugiej kwatery połowy chałupy y połowy stodoły pomienieni bracia należą a że się pokazało z dokumentow aktorowych że żadnego szeląga nie dał tey Teresie pozwany a do tego że wziął pozwany od aktora parę wołkow za które wziął Zło: 37 z tych pieniędzy kupił pozwany ciołka za Zło: ośm którego aktor pielęgnował y zimował tenże aktor tegoż ciołka przedał za którego wziął Zło: 16. Sąd między Stronami sprawę wyrozumiawszy y one straty nowawszy ponieważ się pokazało że po ich ojcu żadnego dobra nie zostało krom tey ćwierci chałupy y stodoły która stodoła w Roku Ninieyszym zgorzała z nieokazyi aktora któremu niemało zboża zgorzało. Więc Sąd nakazuie aby aktor dał pozwanemu bratu swemu Złotych 10 w Roku Ninieyszym 1738 po Swięcie Sw. Franciszka nazajutrz do tych złotych 24 które pozwanemu zostały oddanych po którym odebraniu Złotych 10 powinien będzie pozwany dewolwować aktorowi jako już nie ma mieć żadney pretensyi ani jego sukcessorowie do czwartey części ćwierci pola także y chałupiny ponieważ już zgniła, także y do łąki pozwany nie ma się interessować gdyż tego nie warta co za nię dał y z kłopotami starając się o nię.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Michałem Grymuzą z Małżonką jego Aktorami a Pozwanym Sławetnym Mikołajem Biegajem Szafarzem ato ratione nieżywego dziecięcia porodzenia Aktorce z którey okazyi daie winę Aktorka pozwanemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "30",
        "pagina": "pag. 13",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Michał Grymuza (aktor); Mikołaj Biegay (szafarz, pozwany); "
            "Mikołaj Nowaczek (strona ugody); Tomasz Nowaczek (strona ugody); "
            "Krzysztof Nowaczek (nieboszczyk stryj); Wojciech Właczek [Wojciech Wolaczek?] (nieboszczyk)"
        ),
        "kategoria": "Dekret dylacyjny / Ugoda braterska",
        "opis_sprawy": "Dwa wpisy z maja 1738 r.: 1) dokończenie sprawy Michała Grymuzy przeciw szafarzowi Mikołajowi Biegajowi o grabienie przy studni i poronienie — sąd udziela dylacji do poniedziałku bez pozwów; 2) ugoda braci rodzonych Mikołaja i Tomasza Nowaczków w obecności Urzędu Obojnego o dwie kwatery pola na Przedmieściu Piasku (kwaterę Nowaczkowską po rodzicach i kwaterę Kowalską po stryju Krzysztofie Nowaczku, z przywołaniem spłaty nieboszczyka Wojciecha Właczka — dokończenie i intromisja na pag. 13v).",
        "kwoty_i_podatki": "Podział dwóch kwater roli na Piasku (Nowaczkowskiej i Kowalskiej)",
        "transkrypcja": (
            "13.\n"
            "...że pozwany kazał pograbić słudze mieyskiemu co się w tym pozwany wymawia że anim kazał grabić słudze anim się kazał szarpać Aktorce y tego nie wiem z kąd by się ten casus stał nikt się nie widział żadnego zbytecznego szarpania nie było ani się wywrócenia na ziemię. Sąd między Stronami sprawę wyrozumiawszy nie mając słusznego dokumentu bierze na deliberacyą y daie dylacyą stronom do Poniedziałku blisko przyszłego aby strony na Poniedziałek pod temi terminami stawały bez pozwow.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Mikołajem Nowaczkiem z jednej a między Uczciwym Tomaszem Nowaczkiem bracią rodzoną z drugiej strony stała się przy Urzędzie Oboynym przysięgłym Kraśnickim ugoda w niżej opisany sposob iż będące kwatera pola na Przedmieściu Piasku leżąca nazwana Nowaczkowska po ich rodzicach należąca. Item druga kwatera także Nowaczkowska nazwana po śmierci nieboszczyka stryja Krzysztofa Nowaczka bracie stryiecznym tychże pomienionych Mikołaja y Tomasza Nowaczkow które to kwatery dwie obiecali się po połowie kwater. Ciż pomienieni takową ugodę uczynili między że pomieniony Tomasz Nowaczek ustępuie tego połowy kwatery która się należała po rodzicach temu czasy wiecznemi obliguie się y kwituje Mikołaja brata swego iż już nie ma żadney pretensyi do tey kwatery z chałupiną położenia ani do łąki którą odkupił Mikołay od nieboszczyka Wojciecha Właczka ani sukcessorowie moi któren to Mikołajowi bratu memu y jego sukcessorom wolno będzie przedać dać darować lub na swój pożytek jako naylepszy obracać. Który zaś drugiey kwatery pola która się została po pomienionym nieboszczyku stryju Krzysztofie Nowaczku a bracie stryiecznym do tey tedy połowy kwatery przypuszcza czasy wiecznemi Uczciwy Mikołay Nowaczek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "31",
        "pagina": "pag. 13v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (strona ugody); Tomasz Nowaczek (strona ugody); "
            "Stanisław Kidacki (burmistrz); Franciszek Potokowicz (ławnik, aktor); Mikołaj Grzymek (ławnik, aktor); "
            "Adam Sołoniak (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski); "
            "Wojciech Żakowski (pozwany); Maciej Fruga (manifestant)"
        ),
        "kategoria": "Intromisja / Dekret dylacyjny / Manifestacja",
        "opis_sprawy": "Trzy wpisy z maja 1738 r.: 1) dokończenie ugody i intromisja obu braci Nowaczków na obu kwaterach na Piasku przez sługę miejskiego Andrzeja Gawlika w obecności burmistrza Stanisława Kidackiego, ławników Franciszka Potokowicza, Mikołaja Grzymka i Adama Sołoniaka oraz pisarza Andrzeja Sadowskiego; 2) dylacja w sprawie ławników Franciszka Potokowicza i Mikołaja Grzymka przeciw Wojciechowi Żakowskiemu o zniewagę przy wójcie; 3) początek manifestacji ławników i Macieja Frugi przeciw Wojciechowi Żakowskiemu o niestawienie się w poniedziałek (ciąg dalszy na pag. 14).",
        "kwoty_i_podatki": "Intromisja braterska na Piasku",
        "transkrypcja": (
            "13v\n"
            "...brata swego Tomasza nic sobie prawa ani dziedzictwa nie zostawując ani sukcessorom swoim ale obadwa bracia tak Mikołaj od brata stryiecznego kwatery ręczy czyni czasy wiecznemi czasy. Jako też y Tomasz od tey kwatery co po rodzicach toż samo czyni. Dla lepszey wagi tego zapisu obiedwie strony do wolney urzędney Intromissyi przypuściły się na którey Intromissyi byli Sławetni Mężowie Stanisław Kidacki Burmistrz, Franciszek Potokowicz, Mikołay Grzymek, Adam Sołoniak Ławnicy, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy na obudwoch kwaterach przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Die Sabbathi ante Festum SSS Trinitatis pxa 1738 Anno\n"
            "W sprawie y Akcyi między Sławetnemi Franciszkiem Potokowiczem y Mikołajem Grzymkiem Ławnikami Aktorami y Pozwanym Uczciwym Woyciechem Żakowskim ato ratione nie uczciwych słow wołania na Aktorow w domu Sławetnego Pana Woyta w tey sprawie daie się dylacyia do poniedziałku blisko przyszłego aby Aktorowie świadectwo stawili strona zaś pozwana aby bez pozwu pod temi terminami stawała.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Festum SSS Trinitatis pxa 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetni Franciszek Potokowicz, Mikołay Grzymek Ławnicy y Uczciwy Maciey Fruga Solennie się manifestowali przeciw Uczciwemu Woyciechowi Żakowskiemu iż on według Dekretu naznaczonego dylacyionis na dzień poniedziałkowy nie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "32",
        "pagina": "pag. 14",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (pozwany); Michał Grymuza (kwitujący); Mikołaj Biegay (kwitowany); "
            "Józef Latosiewicz (ławnik); Franciszek Potokowicz (ławnik, instygator); Mikołaj Grzymek (ławnik, instygator); Adam Sołoniak (ławnik); "
            "Maciej Fruga (instygator); Wawrzyniec Zazdryk (świadek); Józef Godowski (wspomniany świadek); Maciej Latosiewicz (protestant)"
        ),
        "kategoria": "Manifestacja / Kwitacja / Inkwizycja / Protestacja",
        "opis_sprawy": "Cztery wpisy z przełomu maja i czerwca 1738 r.: 1) dokończenie manifestacji przeciw Wojciechowi Żakowskiemu; 2) kwitacja Michała Grymuzy dla Mikołaja Biegaja przy ławnikach Józefie Latosiewiczu, Franciszku Potokowiczu, Mikołaju Grzymku i Adamie Sołoniaku; 3) inkwizycja na instancję ławników i Macieja Frugi — świadek Wawrzyniec Zazdryk zeznaje o obelgach Wojciecha Żakowskiego na urząd i Boga podczas wizji 15 snopów szkody w życie (wspomniany Józef Godowski); 4) początek protestacji Macieja Latosiewicza przeciw Marcinowej Ćwiekowej (dokończenie na pag. 14v).",
        "kwoty_i_podatki": "15 snopów szkody",
        "transkrypcja": (
            "14.\n"
            "...stawił jako jest Aktorom nakazano aby bez pozwow stawał.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Michał Grymuza słowy wyrazliwemi zeznał y wyznał iż ja mając pewny interes do Sławetnego Mikołaia Biegaja według protestacyi uczynioney zadosyć mi się stało y dla miłości Pana Boga darowałem przy Sławetnych Mężach to iest Józefie Latosiewiczu, Franciszku Potokowiczu y Mikołaju Grzymku, Adamie Sołoniaku Ławnikach.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnych Panow Ławnikow y Macieia Frugi wysłuchana iest Inkwizycyia którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Wawrzyniec Zazdryk tacto pectore recognovit iż ja będąc proszony na wizyą do szkody w życie którey szkody uznano snopow 15 y przyszedłszy do Sądu Woytowskiego zapisali po zapisie przeczytali który co usłyszawszy Woyciech Żakowski począł mówić: bodaj was ta Nayswiętsza Matka pokarała y z krzaka na upadł z takiem sądem żeby was piorun zabił co tego było kilka razy y wielkiej pomsty prosił czego nie można pamiętać y mówić że przeciwko Panu Bogu było y Sądowi y czapkę kilka razy bił o ziemię w domu sądowym co słysząc Pan Józef Godowski rzekł te słowa do mnie: diabli tu po nas byli bo co im mówi to y nas samych tycze się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Corporis Christi pxa 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Latosiewicz z wielkim żalem Solennie się pro-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "33",
        "pagina": "pag. 14v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Latosiewicz (protestant / instygator); Marcinowa Ćwiekowa [Marcinowa Cwiekowa] (pozwana); "
            "Franciszek Potokowicz (świadek); Maryanna Latosiewiczowa (żona Macieja); "
            "Szapsa Lewkowicz (Żyd, zastawnik); Antoni Latosiewicz (właściciel kożucha); "
            "Marek (Żyd, przysięgający); Maciej Kamiński (administrator klucza kraśnickiego); Lubiska [Lubicka?] (JMć Panna); "
            "Antoni Janicki (urodzony)"
        ),
        "kategoria": "Protestacja / Inkwizycja / Taksa / Jurament / Intromisja",
        "opis_sprawy": "Pięć wpisów z czerwca 1738 r.: 1) dokończenie protestacji Macieja Latosiewicza przeciw Marcinowej Ćwiekowej o pomówienie na rynku o rozkradanie pieniędzy z pogorzeliska; 2) zeznanie świadka Franciszka Potokowicza potwierdzające obelgi Marcinowej Ćwiekowej wobec Maryanny Latosiewiczowej; 3) taksa kożucha niebieskiego padukowego Antoniego Latosiewicza zastawionego u Szapsy Lewkowicza za 10 zł (otaksowany na 8 zł); 4) przysięga Żyda Marka w bożnicy na rodał przed administratorem Maciejem Kamińskim w sprawie 6 zł od JMci Panny Lubiskiej; 5) początek intromisji do chałupki po Antonim Nowaczku przez urodzonego pana Antoniego Janickiego (dokończenie na pag. 15).",
        "kwoty_i_podatki": "Taksa kożucha 8 zł (zastaw 10 zł); przysięga o 6 zł",
        "transkrypcja": (
            "14v\n"
            "...testował przeciw Uczciwej Marcinowej Ćwiekowej która zapomniawszy bojaźni Bożey y miłości bliźniego wołała na Małżonkę protestantową że ty pieniądze rozkradasz z pogorzeliska y inszemi słowy publicznemi beształa na co protestant ma świadkow.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą wyżey wyrażonego protestanta wysłuchana iest Inkwizycyia. Sławetny Franciszek Potokowicz pod przysięgą na Urząd swój zeznał iż ja zamykając słyszałem będąc na Rynku tom słyszał że Marcinowa Ćwiekowa wołała na Maryannę Latosiewiczową że ty pieniądze pogorzeliskowe rozkradasz że ty chleb pieczesz bułki y zaraz przedajesz a choć wyszedł to przedać nie może co się zeszło dużo temu się po ulicy ludzie przysłuchali.\n"
            "Sub Eodem Actu\n"
            "Taxa kożucha niebieskiego padukowego z sznurkiem zuperskim zastawionego u Starozakonnego Szapsy Lewkowicza w Złotych 10 u którego to kożucha tenże kożuch otaxowany Zło: ośm ten zaś kożuch był Uczciwego Antoniego Latosiewicza.\n"
            "Sub Eodem Actu\n"
            "Według rozkazu JMci Pana Kamińskiego Administratora Klucza Kraśnickiego Żyd Marek wykonał teraz nie przysięgę w bożnicy na rodał według roty w zakonie opisanej in hanc juramenti rotam jako mi się od Jmości Panney Lubiskiej należy od roboty lubo by się należało więcey niż to tych sześć złotych na Złotych 6 Jurament wykonany.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Corporis Christi pxa 1738 Anno\n"
            "Intromissya do chałupki matki Antoniego Nowaczka która została winna pewnej dług Urodzonemu Panu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "34",
        "pagina": "pag. 15",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Antoni Janicki (urodzony, sprzedawca); Maciej Fruga (nabywca z żoną Zofią); Zofia Frugowa [Zofia Chruscielowna] (nabywczyni); "
            "Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (burmistrz / pozwany); Franciszek Potokowicz (ławnik); Mikołaj Grzymek (ławnik); "
            "Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski); "
            "Antoni Rydzinski [Antoni Rybiński?] (JMć Pan z żoną); Żydówka Łaskowna [?] (gospodyni); Szymon Marszałek (protestant)"
        ),
        "kategoria": "Intromisja / Kradzież / Protestacja",
        "opis_sprawy": "Trzy wpisy z czerwca 1738 r.: 1) dokończenie intromisji chałupki po Antonim Nowaczku sprzedanej przez urodzonego Antoniego Janickiego Maciejowi Frudze i Zofii z Chruścielów za 18 zł (obecni burmistrzowie Andrzej Zdybiowicz i Franciszek Kosidło, ławnicy Franciszek Potokowicz i Mikołaj Grzymek, pisarz Andrzej Sadowski i sługa miejski Andrzej Gawlik); 2) notatka o nocnej kradzieży z piątku na sobotę u Żydówki Łaskownej, gdzie okradziono nocujących JMci Pana Antoniego Rydzinskiego z żoną i konwisarzy z Niemiec przez podkop pod przycieś; 3) początek protestacji Szymona Marszałka przeciw burmistrzowi Franciszkowi Kosidle o zniewagę na gospodzie (ciąg dalszy na pag. 15v).",
        "kwoty_i_podatki": "18 zł za chałupkę",
        "transkrypcja": (
            "15.\n"
            "...Antoniemu Janickiemu taż Pani Nowaczka dała tąż na tę chałupkę oraz plenipotencyą jako wolno przedać tę chałupkę którą to chałupkę pomieniony Pan Janicki przedał Uczciwemu Maciejowi Frudze y Zofii de gente Chruscielownie Małżonce jego czasy wiecznemi za summę y kłopotami Złotych Osmnascie na którey Intromissyi byli Sławetni Mężowie Andrzey Zdybiowicz, Franciszek Kosidło Burmistrzowie, Franciszek Potokowicz, Mikołay Grzymek Ławnicy, Andrzey Sadowski Pisarz którzy według prawa po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Teyże nocy z Piątku na Sobotę nocując u Żydówki Łaskownej JMć Pan Antoni Rydzinski z Jmością swoją także nocowali konwisarze z Niemiec których podkopawszy się pod przycieś do sieni złodzieje okradli tak Jmć Pana Rydzinskiego jako y tych konwisarzow u których to łaskawy Urząd kazał rewizyą uczynić we wszystkich dygrach co tylko w donosie ich jest a nic się nie pokazało.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Octavam Corporis Christi pxa 1738vo Anno\n"
            "Przed tymże Urzędem Woytowskim y Ławniczym przysięgłemi Kraśnickiemi personaliter stanąwszy Zacnie Sławetny Pan Szymon Marszałek Solennie się z wielkim żalem protestował przeciw Sławetnemu Franciszkowi Kosidle Burmistrzowi Kraśnickiemu który zapomniawszy bojaźni Bożey y miłości bliźniego protestanta słowy zkonfundował bez dania okazyi na gospodzie siedząc z Sławetnym Panem Woytem nadszedłszy pomieniony Franciszek Kosidło począł publikować temi słowy gdzież ty był jeszcze nie był w tym polu co ja sławnie durniu nazywać będę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "35",
        "pagina": "pag. 15v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szymon Marszałek (protestant); Franciszek Kosidło (burmistrz, pozwany); "
            "Pawłowa Kendralowa [Pawłowa Gendralowa?] (aktorka); Łukaszowa Wójcikowa (wdowa, pozwana); "
            "Maciej Latosiewicz (aktor); Marcinowa Ćwiekowa (pozwana); Janowa Ćwiekowa (pozwana)"
        ),
        "kategoria": "Protestacja / Dekrety",
        "opis_sprawy": "Trzy wpisy z czerwca 1738 r.: 1) dokończenie protestacji Szymona Marszałka przeciw burmistrzowi Franciszkowi Kosidle; 2) wyrok w sprawie Pawłowej Kendralowej przeciw wdowie Łukaszowej Wójcikowej, której syn zabił na drodze wieprza aktorki (nakaz zapłacenia 3 zł przez pozwaną za syna oraz zagrodzenia dziury przez aktorkę); 3) początek sprawy Macieja Latosiewicza przeciw Marcinowej i Janowej Ćwiekowym o kalumnie na rynku (dokończenie na pag. 16).",
        "kwoty_i_podatki": "3 zł za zabitego wieprza",
        "transkrypcja": (
            "15v\n"
            "...cie się pienił póki cię nie wypędzę do Urzędu w ty piernacie z kałkierem co tego niepodobna opisać co mówił ale świadectwo swe któremi protestant oświadczył zeznają którzy publicznie przy tak wiela ludziach iterum atque iterum protestował się.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Pawłową Kendralową Aktorką a Pozwaną Uczciwą Łukaszową Wójcikową wdową ato ratione potłuczenia wieprza Aktorki którego syn pozwanej na drodze zbił aż jucha z pyska szła y kij opuścił z którego pobicia wieprz od soboty iść nie chce. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwana dała za syna swego Zło: 3 ponieważ mu swywoli dopuszcza y obronności nie ma że lubo w szkodzie był ten wieprz ale woytowie na Aktorkę że dziury nie chciała zagrodzić po przeczytanym Dekrecie ma Aktorka odeyść na więzienie wolne z którego zejść nie ma póko nie uspokoi Aktorki a po zejściu z więzienia mają się strony obiedwie przeprosić.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sanctorum Viti et Modesti pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Latosiewiczem Aktorem Sprawy a Pozwanemi Marcinową y Janową Ćwiekowemi Małżonkami ato ratione zadania Aktorowej Małżonce publice na Rynku że się pogorzeliskowe pieniądze rozkradają y inszemi słowy publicznemi koło tego przy Sądzie słow wymówionych że nie tylko to ale gorszego do Aktora mówiąc pozwana Marcinowa Ćwiekowa o które słowa powtórnie się Aktor protestował. Sąd między Stronami sprawę wyrozumiawszy ponieważ widzi że się pozwana odwołuje że nie ma świadkow..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "36",
        "pagina": "pag. 16",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Latosiewicz (aktor); Marcinowa Ćwiekowa (pozwana); "
            "Jan Kępa (przedmieszczanin, dłużnik); Szymon Bańka (wierzyciel); Szacha Moskowicz (Żyd, wierzyciel)"
        ),
        "kategoria": "Dekret dylacyjny / Obligacja zastawna",
        "opis_sprawy": "Dwa wpisy z czerwca 1738 r.: 1) dokończenie dylacji w sprawie Macieja Latosiewicza przeciw Marcinowej Ćwiekowej (do środy na stawienie świadków); 2) obligacja zastawna przedmieszczanina kraśnickiego Jana Kępy dla Szymona Bańki na 60 zł długu (z czego 31 zł wzięte na spłatę Szachy Moskowicza), z puszczeniem niwki nazwanej Piaseckiej na 3 lata (dokończenie na pag. 16v).",
        "kwoty_i_podatki": "60 zł długu (w tym 31 zł dla Szachy Moskowicza), zastaw niwki Piaseckiej na 3 lata",
        "transkrypcja": (
            "16.\n"
            "...tego ale tak wielu ludzi. Więc Sąd nakazuie pozwanej w tey sprawie dylacyą do środy blisko przyszłey aby Marcinowa Ćwiekowa stawiła takie wielu ludzi aby innego ażeby mogła wymówić Aktorowi jako z pogorzeliska pieniędzmi y żyje y sami też pozwani mają stawić z między swoimi terminami oraz y z temi ludźmi niedowolnie otepiony że.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi personaliter stanąwszy Uczciwy Jan Kępa Przedmieszczanin Kraśnicki będąc zdrowy na ciele y umyśle nie przymuszony ani żadnym błędem uwiedziony jasnie jawnie y dobrowolnie zeznat y wyrazliwemi słowy wyznał iż on gotowych y przez się odebranych z rąk Sławetnego Szymona Bańki odliczonej sumy Złotych Szesćdziesiąt pomieniony Jan Kępa wziął także sposobem pożyczanym od Starozakonnego Szachy Moskowicza Obywatela teraz Złotych Trzydzieści y jeden które to Zło: 31 wypłacił Szasze Moskowiczowi pomieniony Szymon Bańka co uczyni Złotych 91 w której summie wyżey wyrażonej Zło: 91 pomieniony Jan Kępa puszcza swą niwkę własną nazwaną Piasecką trójgłową staje nadługości ciągnącey się z jednej strony pod las z drugiej przez niwkę idącą której niwki będzie mocen zażywać pomieniony Szymon Bańka z sukcessorami swemi póki temu summie wyżey wyrażonej oddana nie będzie, lub też więcey summy komu innemu puścić. Z tey zaś niwki pomieniony Szymon Bańka według umowy z Janem Kępą ze czterech powinien płacić czynsz skarbowy y gołębiowe podatki zaś mieyskie y inne powinności na placu pomieniony Jan Kępa który deklarował przy Urzędzie że naydalej trzech lat jako sum-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "37",
        "pagina": "pag. 16v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Kępa (dłużnik); Maciej Latosiewicz (aktor); Marcinowa Ćwiekowa (pozwana); "
            "Franciszek Potokowicz (ławnik, instygator); Mikołaj Grzymek (ławnik, instygator); Andrzej Sadowski (pisarz, instygator); "
            "Józef Godowski (świadek)"
        ),
        "kategoria": "Obligacja / Dekret / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z czerwca 1738 r.: 1) dokończenie obligacji Jana Kępy (podpis krzyżem: Jan Kępa +); 2) wyrok w sprawie Macieja Latosiewicza przeciw Marcinowej Ćwiekowej o kalumnię na rynku (nakaz 3 grzywien aktorowi, 2 grzywien Sądowi, 2 dni więzienia, przeprosin i vadium 12 grzywien oraz tydzień więzienia); 3) początek inkwizycji na instancję ławników Franciszka Potokowicza i Mikołaja Grzymka oraz pisarza Andrzeja Sadowskiego przeciw Wojciechowi Żakowskiemu — zeznanie Józefa Godowskiego (ciąg dalszy na pag. 17).",
        "kwoty_i_podatki": "3 grzywny aktorowi, 2 grzywny Sądowi, vadium 12 grzywien",
        "transkrypcja": (
            "16v\n"
            "...własną wykupię na którym zeznaniu długu przyznanego podpisał się jako pisać nieumiejący swą ręką własną znak krzyża świętego położył:\n"
            "Jan Kępa +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sanctorum Viti et Modesti pxa 1738vo Anno\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Latosiewiczem Aktorem Sprawy a Pozwaną Uczciwą Marcinową Ćwiekową ato ratione publice wołania na Rynku na Małżonkę Aktorową że się pieniądze pogorzeliskowe rozkradają których słow sama pozwana przyznała że mówiła te słowa na które słowa świadectwo nie powinna Sądowi sądowemu Sub Actu Feria Secunda ante Festum Sanctorum Viti et Modesti a że tego nie udowodniła Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwana dała Aktorowi za nieuczciwą kalumnią śmiechu y koszta prawne grzywien trzy Sądowi grzywien 2 y więzienia dwa dni siedzieć z którego schodzić nie ma póki nie uspokoi Aktora y Sąd a odprawienia więzienia aby z ludźmi w domu Aktora przeprosiła y Małżonkę jego vadium zapornym gdyby miała pozwana o też z pogorzeliska pieniądze na Aktora y na jego Małżonkę wołać ma dać grzywien 12 per medium parti et Judicio y więzienia tydzień siedzieć.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnych Franciszka Potokowicza, Mikołaia Grzymka Ławnikow y Andrzeja Sadowskiego Pisarza wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetny Józef Godowski zeznał iż ja będąc pro-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "38",
        "pagina": "pag. 17",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Józef Godowski (świadek); Wojciech Żakowski (pozwany); "
            "Franciszek Potokowicz (ławnik, aktor); Mikołaj Grzymek (ławnik, aktor); Andrzej Sadowski (pisarz, aktor); "
            "Wawrzyniec Zazdryk (wspomniany); Maciej Fruga (wspomniany)"
        ),
        "kategoria": "Inkwizycja / Dekret o zniewagę urzędu",
        "opis_sprawy": "Dwa wpisy z czerwca 1738 r.: 1) dokończenie zeznań Józefa Godowskiego o obelgach rzucanych przez Wojciecha Żakowskiego na ławników i pisarza w domu wójtowskim ('bodaj was Bóg skarał... żeby was grom zabił'); 2) początek wyroku w sprawie ławników Franciszka Potokowicza i Mikołaja Grzymka oraz pisarza Andrzeja Sadowskiego przeciw Wojciechowi Żakowskiemu o znieważenie podczas wizji 15 snopów szkody w życie Macieja Frugi (dokończenie na pag. 17v).",
        "kwoty_i_podatki": "15 snopów szkody (5 snopów na Żakowskiego)",
        "transkrypcja": (
            "17.\n"
            "...szonym na wizyą do żyta co na zapisie według sumienia uznałem słyszałem w domu Zacnie Sławetnego Pana Woyta iż Woyciech Żakowski publikował temi słowy albo wy ślepi bodaj was Bog skarał i rzucił potym czapkę o ziemię rzucił kurwa suka mać sub... ja dobry jako y wy srać mi żeby was grom zabił żebyście regiment diabłow zjedli co tego nie raz nie dwa było także o stół bił ręką za którym biciem w stół odezwał się Pisarz mieyski w pysku się uderz a nie w stół Woyciech Żakowski odpowiedział lepiej u mnie pysk jak u ciebie taksę ty sam.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnemi Franciszkiem Potokowiczem, Mikołajem Grzymkiem Ławnikami y Andrzejem Sadowskim Pisarzem Aktorami a Pozwanym Uczciwym Woyciechem Żakowskim ato ratione zbesztania słowy nieuczciwemi w domu Zacnie Sławetnego Pana Woyta który w ten czas nie był praesens w domu swoim ale z ramienia jego byli deputowani Aktorowie na wizyą szkody poczynioney w życie którzy Aktorowie według przysięgi na Urząd swój przybrawszy do siebie dwoch mężow wiary godnych y gospodarzow to iest Józefa Godowskiego y Wawrzyńca Zazdryka ciż pięciu mężow uznali szkody snopow 15 która wizya iest zapisana Sub Actu Feria Sexta ante Pentecostes Anni praesentis 1738mi w której wizyi pokazało się na Pozwanego aby dał snopow żyta pięć tym się nie kontentując beszcześcił jako się z Inkwizycyi pokazało. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyą przesłuchawszy nakazuie Pozwanemu aby dał za taką ciężką konfuzyą y postpozycyą Urzędu Oboynego jako Woytowskiego Ławniczego y Radzieckiego aby..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "39",
        "pagina": "pag. 17v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (pozwany); Franciszek Potokowicz (aktor); Mikołaj Grzymek (aktor); Andrzej Sadowski (aktor); "
            "Kazimierzowa Tokarczykowa (przedmieszczanka z Piasku, protestantka); Maciejowa (wdowa, wspominana)"
        ),
        "kategoria": "Dekret / Protestacja o pobicie",
        "opis_sprawy": "Dwa wpisy z przełomu czerwca i lipca 1738 r.: 1) dokończenie wyroku dla ławników i pisarza przeciw Wojciechowi Żakowskiemu (2 grzywny do Kaplicy Matki Najświętszej Różańcowej, 2 grzywny Dworowi Stróżkiemu, 4 grzywny aktorom, 4 grzywny Sądowi, tydzień więzienia i przeprosiny przed Urzędem Obojnym); 2) protestacja Kazimierzowej Tokarczykowej z Przedmieścia Piasku przeciw Wojciechowi Żakowskiemu o pobicie w gospodzie w obecności wdowy Maciejowej (pięścią w usta i głowę, targanie za włosy).",
        "kwoty_i_podatki": "2 grzywny Kaplicy Różańcowej, 2 grzywny Dworowi Stróżkiemu, 4 grzywny aktorom, 4 grzywny Sądowi",
        "transkrypcja": (
            "17v\n"
            "...dał grzywien 2 do Kaplicy Matki Nayswiętszey Różańcowej, Dworowi Stróżkiemu grzywien 2, Aktorom grzywien 4, Sądowi grzywien cztery y więzienia tydzień siedzieć z którego zchodzić nie ma póko nie uspokoi grzywnami w Dekrecie nakazanemi po uspokojeniu w grzywnach y więzienia odsiedzeniu ma pozwany Urzędowi Oboynemu deprekacyą uczynić.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi in Crastino post Festum Visitationis Gloriosissimae Virginis MARIAE pxa 1738 Anno\n"
            "Przed tymże Urzędem Woytowskim y Ławniczym przysięgłym Kraśnickim personaliter stanąwszy Uczciwa Kaźmierzowa Tokarczykowa Przedmieszczanka z Przedmieścia Piasku Solennie się z wielkim żalem protestowała przeciw Uczciwemu Woyciechowi Żakowskiemu iż on zapomniawszy bojaźni Bożey y miłości bliźniego nie szanując tak wielkiej uroczystości Matki Boskiey protestantkę co tylko wszedłszy na gospodę z Jaworką Maciejową rzekł tenże pomieniony Woyciech Żakowski do protestantki: gadaj że teraz do mnie bo ja teraz mam czas co mu protestantka odpowiedziała co ja mam do ciebie gadać kiedym do ciebie chodziła kilka razy w dom twój a wszystkie mi obiecywał pług posłać orać a do tych nie posłałeś jako iest. Te słowa protestantka wymówiła natychmiast dał jej w gębę w same usta pięścią od którego uderzenia krew się rzuciła nosem y gębą y wargę spodnią zewnątrz y z wierzchu przeciął na zęby które dwie rany były na paznogieć szerokości y długie której krwi protestantka nacedziła fartuch duży y koszulę y fartuch prezentowała dużo zkrwawione tym się nie kontentując jeszcze powtórnie dał w głowę protestantkę aż wy wszystko z krwią z głowy spadło potym za włosy wziąwszy targał aż ją ludzie obronili które mi oświadczywszy odeszła."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "40",
        "pagina": "pag. 18",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (protestant); Wojciech Potokowicz (syn Franciszka, protestant); "
            "Piotr Potokowicz (cechmistrz starszy szewski, pozwany); Michał Grymuza (cechmistrz młodszy szewski, pozwany); "
            "Pawłowa Swietlińska (aktorka z synem Antonim); Antoni Tokarz (syn W. Tokarza i P. Swietlińskiej, aktor); "
            "Wojciech Tokarz (nieboszczyk); Paweł Tokarczyk (pasierb, pozwany); Maryanna Smorzonowska (nieboszczka 1. żona W. Tokarza); "
            "Kazimierz Tokarz (syn W. Tokarza); Sebastyan Madeyczyk (nieboszczyk zięć W. Tokarza)"
        ),
        "kategoria": "Protestacja cechowa / Sprawa spadkowa",
        "opis_sprawy": "Dwa wpisy z lipca 1738 r.: 1) protestacja Franciszka Potokowicza z synem Wojciechem przeciw starszemu i młodszemu cechmistrzom szewskim Piotrowi Potokowiczowi i Michałowi Grymuzie o osądzenie syna bez inkwizycji oraz zakazanie pracy w cechu (apelacja do Sądu Wójtowskiego); 2) początek procesu spadkowego Pawłowej Swietlińskiej (wcześniej żony nieboszczyka Wojciecha Tokarza) i jej syna Antoniego przeciw pasierbowi Pawłowi Tokarczykowi o podział majątku po Wojciechu Tokarzu (czworo dzieci z 1. małżeństwa z Maryanną de gente Smorzonowską: Paweł, Kazimierz i dwie córki, z których jedna była za nieboszczykiem Sebastyanem Madeyczykiem — ciąg dalszy na pag. 18v).",
        "kwoty_i_podatki": "Spór o dział spadkowy po Wojciechu Tokarzu",
        "transkrypcja": (
            "18.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sanctae Margarithae Virginis et Martiris pxa 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Franciszek Potokowicz z Woyciechem synem swoim Solennie się protestowali przeciw Sławetnemu Piotrowi Potokowiczowi y Michałowi Grymuzie Starszemu y Młodszemu Cechmistrzom Kunsztu Szewskiego iż oni z bracią swemi cechowymi bez inkwizycyi poprzysiężoney osądzili syna protestantowego który się ujął za szkalowanie matki swej którym dekretem pomienieni protestanci nie kontentowali się ale sobie appellowali do Sądu Woytowskiego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi ante Festum Sanctae Margarithae Virginis et Martiris pxa 1738 Anno\n"
            "W sprawie y Akcyi między Sławetną Pawłową Swietlińską niegdy zmarłego Woyciecha Tokarza pierwszego małżeństwa małżonką z synem jey Antonim z nieboszczykiem Tokarzem spłodzonym Aktorami a Pozwanym Uczciwym Pawłem Tokarczykiem pasierbem Aktorki o tym których dzieci było czworo pierwszego małżeństwa synow dwoch y córek dwie które wyszły z nieboszczki Maryanny de gente Smorzonowskiey nieboszczykowi Tokarzowi spłodzonych z których czworga dzieci umarł syn Kazimierz y córka która była za nieboszczykiem Sebastyanem Madeyczykiem po których zmarłych tak synie tak y córce zostały dzieci. To zaś dzieci czworo nieboszczyk Woyciech Tokarz pierwszego małżeństwa tak y powtórnego lubo nie na pismie ale ustnie takie rozporządzenie uczynił które rozporządzenie przy Sądzie strony przyznały sobie dobrowolnie tak Aktorowa jako..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "41",
        "pagina": "pag. 18v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Tokarz (nieboszczyk); Paweł Tokarczyk (pozwany); Kazimierz Tokarz (nieboszczyk); "
            "Maryanna Potokowiczowna (z domu Potokowiczówna); Małgosia (siostra Maryanny); "
            "Wawrzyniec (nieboszczyk brat W. Tokarza); Antoni Tokarz (syn, aktor); Rosia Kendrowna [Zosia Kendrowna?] (wierzycielka); "
            "Szymon Truskawka (nieboszczyk); Pawłowa Swietlińska (aktorka)"
        ),
        "kategoria": "Dekret spadkowy",
        "opis_sprawy": "Ciąg dalszy rozporządzenia i dekretu po nieboszczyku Wojciechu Tokarzu: podział ćwierci z budynkami dla Pawła (z obowiązkiem spłaty sióstr po 12 zł), kwatery na pustej i łąki dla Kazimierza (obciążonej 16 zł dla Maryanny de gente Potokowiczowny od Małgosi siostry swojej), ćwierci po bracie Wawrzyńcu na 40 zł dla syna Antoniego oraz niwki kupionej z teraźniejszą żoną obciążonej długami 120 zł (80 zł Rosi Kendrowny, 30 zł Bractwu i 10 zł Żydowi), z przywołaniem nieboszczyka Szymona Truskawki (dokończenie na pag. 19).",
        "kwoty_i_podatki": "12 zł spłaty sióstr; 16 zł M. Potokowiczowny; 40 zł Antoniemu; 120 zł długu (80 + 30 + 10 zł)",
        "transkrypcja": (
            "18v\n"
            "...y pozwany. Które to rozporządzenie takowe uczynił nieboszczyk Tokarz: Pawłowi synowi przy młodszemu z pierwszej żony dał ćwierć z pobudynkami którey to ćwierci y pobudynkow aby spłacił córkom moim a siostrom swoim po Złotych Dwanascie każdej lub ich sukcessorom. Kazimierzowi synowi starszemu kwaterę pola na pustej ćwierci także y łąki kwaterę drugą zaś na którey ma żona moja Maryanna de gente Potokowiczowna Złotych 16 co pożyczyła Małgosi siostrze mojej, tę aby trzymała do oddania 16 Złotych. Ćwierć zaś po nieboszczyku Wawrzyńcu bracie moim według testamentu ojca naszego aby mi był spłacił Zło: 40 których nie oddał więc to Złotych 40 leguję synowi memu Antoniemu powtórnego małżeństwa na teyże ćwierci. Niwkę zaś kupioną z teraźnieyszą żoną moją na którey niwce długu Rosi Kendrowny Złotych Osmdziesiąt, do Bractwa Złotych 30, Żydowi Zło 10 facit Zło 120. Ten dług aby był wypłacony z niwki y puszczony do którey niwki aby się nie interessowali pierwszego małżeństwa synowie ani córki, jako y córka która iest z teraźnieyszey żony spłodzona która była za nieboszczykiem Szymonem Truskawką y ta się nie ma interessować gdyż iest wywianowana. Sąd między Stronami sprawę wyrozumiawszy y one straty nowawszy stosując się do rozporządzenia nieboszczyka Woyciecha Tokarza jako obie strony tak Aktorowa jako y pozwana przyznały nakazuiemy ninieyszym Dekretem aby pozwany nie interessował się do kwatery pola na którey ma Aktorka Zło: 16 ani ćwierci Wawrzyńcowskiey na którey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "42",
        "pagina": "pag. 19",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Antoni Tokarz (aktor); Kazimierz Tokarz (nieboszczyk); Paweł Tokarczyk (pozwany); Pawłowa Swietlińska (aktorka); "
            "Maciej Fruga (protestant / ręczyciel); Marcin Latosiewicz (szwagier, pozwany); "
            "Mikołaj Grzymek (ręczyciel); Marcin Cwieka (ręczyciel); Jan Cwieka (ręczyciel); Jakub Troyczak (ręczyciel); "
            "Wojciechowa Kaweyska (uwięziona); Kazimierz Cwieka (uwięziony)"
        ),
        "kategoria": "Dekret spadkowy / Protestacja / Rękojmia",
        "opis_sprawy": "Trzy wpisy z lipca 1738 r.: 1) dokończenie dekretu Pawłowej Swietlińskiej przeciw Pawłowi Tokarczykowi (40 zł dla Antoniego, kwatera po nieboszczyku Kazimierzu do wzrostu dzieci i areszt za samowolne zebranie siana); 2) protestacja Macieja Frugi przeciw szwagrowi Marcinowi Latosiewiczowi o pobicie jego żony na Winiarni Szpitalnej oraz szarpanie i podrapanie samego protestanta; 3) początek poręczenia pięciu mężów (Mikołaja Grzymka, Marcina Cwieki, Jana Cwieki, Jakuba Troyczaka i Macieja Frugi) za osadzonych w więzieniu Wojciechową Kaweyską i Kazimierza Cwiekę (podpisy na pag. 19v).",
        "kwoty_i_podatki": "40 zł Antoniemu",
        "transkrypcja": (
            "19.\n"
            "...iest legowanych Złotych 40 Antoniemu, tey zaś kwatery pola która iest po nieb: Kazimierzu tę ma trzymać pozwany do pewnego czasu do wzrostu dzieci za niepostpozycyą aresztu Urzędnego że się ważył siano zebrać ma na niedzielę siedzieć do dnia jutrzeyszego do sumy y deprekacyą uczynić Aktorce.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Sanctae Mariae Magdalenae Proxima 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Fruga Solennie się protestował przeciw Uczciwemu Marcinowi Latosiewiczowi Szwagrowi swemu który zapomniawszy bojaźni Bożey y miłości bliźniego przyszedłszy do Winiarni Szpitalney podpiłym protestantową małżonkę bił w głowę pięścią aż gwałtu wołała zawołała nad nią będącego czego dzieci protestantowe poprzestraszał kurwstwo na nią wołał co usłyszawszy protestant gwałtu żony y dzieci porwawszy się ze snu jako się z nim do tego przyznaie że go uderzył w gębę wziąwszy za czuprynę a on na protestanta kaftan podarł y za czuprynę wziął na szyi drapy pozadawał złodzieystwo wołał ty skurwysynie garbarzu łamie pstrok na które wołanie słow y bicie ma świadectwo protestant.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy pięciu Mężow Sławetny Mikołay Grzymek, Uczciwi Marcin Cwieka, Jan Cwieka, Jakub Troyczak, Maciey Fruga którzy ręczyli za dwoje ludzi osadzonych ato ratione za grzech popełniony to iest Woyciechowey Kaweyskiey y Kazimierza Cwieki ciż pomienieni Mężowie obliguią się tychże do sprawy stawić kiedy tego będzie potrzeba a in quantum by nie stawili też sami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "43",
        "pagina": "pag. 19v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (ręczyciel); Marcin Cwieka (ręczyciel); Jan Cwieka (ręczyciel); Jakub Troyczak (ręczyciel); Maciej Fruga (ręczyciel); "
            "Kazimierz Barankiewicz (aktor); Józefowa Zdybiowa (wdowa, pozwana); "
            "Augustynowa Zdybiowa (wdowa, protestantka); Grzegorz Kępa (pozwany); "
            "Kazimierz Pilaszkiewicz (instygator); Tomasz Błasikowicz [Tomasz Błaszkowicz] (instygator)"
        ),
        "kategoria": "Rękojmia / Dekret dylacyjny / Protestacja / Kondescencja",
        "opis_sprawy": "Cztery wpisy z lipca 1738 r.: 1) dokończenie rękojmi z podpisem Mikołaja Grzymka i krzyżami Marcina Cwieki, Jana Cwieki, Jakuba Troyczaka i Macieja Frugi; 2) sprawa Kazimierza Barankiewicza przeciw wdowie Józefowej Zdybiowej o staje roli zastawione ojcu aktorowemu (dylacja do piątku na okazanie dokumentów); 3) protestacja wdowy Augustynowej Zdybiowej przeciw Grzegorzowi Kępie o niestawienie się do spowiedzi i przysięgi mimo pozwu; 4) początek kondescencji na instancję Kazimierza Pilaszkiewicza i Tomasza Błasikowicza na sad (ciąg dalszy na pag. 20).",
        "kwoty_i_podatki": "Spór o zastawne staje roli",
        "transkrypcja": (
            "19v\n"
            "...więzienie deklarują popadać y za nichże odpowiadać na co jako pisać nieumiejętni swemi rękami kładą znaki krzyża świętego:\n"
            "Mikołay Grzymek, Marcin Cwieka + , Jan Cwieka + , Jakub Troyczak + , Maciey Fruga +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Dominicam post Pentecostes pxa 1738 Anno\n"
            "W sprawie y Akcyi między Sławetnym Kaźmierzem Barankiewiczem Aktorem a Pozwaną Uczciwą Józefową Zdybiową wdową ato ratione staia roli w niwce którą pozwana po rodzicach swoich to staje w zastawie trzyma na które staje Aktorowie dali pieniądze nieboszczykowi ojcu Aktorowemu. A ponieważ pozwana do Sądu bez dokumentow stanęła więc Sąd w tey sprawie daie dylacyą do Piątku blisko przyszłego aby na Piątek stanęła z dokumentami y świadectwami którzy mogą pamiętać jakim sposobem y w czym to staje roli zastawione iest z któremi dokumentami aby pozwana bez pozwu pod terminami stawała.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwa Augustynowa Zdybiowa wdowa Solennie się protestowała przeciw Uczciwemu Grzegorzowi Kępie iż on wziąwszy pozew którego pozwu nie słuchawszy odjechał w drogę y według roty dla Urzędu jego takiej miał aby poszedł y wyspowiadał się potym do juramentu stawał czego nie uczynił o co iterum atque iterum protestantka protestuie się.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Kaźmirza Pilaszkiewicza y Uczciwego Tomasza Błasikowicza kondescendował Urząd przybrawszy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "44",
        "pagina": "pag. 20",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Kazimierz Barankiewicz (taksator); Jan Cwieka (taksator); "
            "Mikołaj Grzymek (ręczyciel); Krzysztof Grzymek (ręczyciel); Maciej Fruga (ręczyciel); Maciej Latosiewicz (ręczyciel); "
            "Wojciechowa Kaweyska (uwięziona); Kazimierz Cwieka (młodzian, oskarżony); Katarzyna Kaweyna [Katarzyna Kaweyska] (wdowa, oskarżona)"
        ),
        "kategoria": "Taksa sadu / Rękojmia / Dekret obyczajowy",
        "opis_sprawy": "Trzy wpisy z początku sierpnia 1738 r.: 1) dokończenie taksacji sadu Pilaszkiewiczowskiego przez Kazimierza Barankiewicza i Jana Cwiekę (jedna gruszka Małgorzatka i śliwy na 4 zł); 2) poręczenie braci Mikołaja i Krzysztofa Grzymków oraz Macieja Frugi i Macieja Latosiewicza za uwięzioną Wojciechową Kaweyską (podpis Mikołaja Grzymka i krzyże pozostałych); 3) początek dekretu w sprawie karnej przeciw młodzianowi Kazimierzowi Cwiece i wdowie Katarzynie Kaweynej o grzech cielesny w pokrewieństwie (dokończenie na pag. 20v).",
        "kwoty_i_podatki": "Taksa owoców sadu: 4 zł",
        "transkrypcja": (
            "20.\n"
            "...do siebie Uczciwych dwoch Mężow Kaźmierza Barankiewicza y Jana Cwiekę na otaxowanie sadu Pilaszkiewiczowskiego w którym sadzie mało będąc owocu tylko jedna gruszka Małgorzatka y śliwy na których mało śliw który iest otaxowany Złotych Cztery.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi ipso Festo Sancti Petri in Vinculis pxa 1738vo Anno\n"
            "Przed tenże Urząd Oboyny personaliter stanąwszy Sławetny Mikołay y Uczciwy Krzysztof Grzymkowie bracia rodzeni przybrawszy do siebie Uczciwych Macieia Frugę y Macieia Latosiewicza którzy to pomienieni Mężowie wyręczyli z więzienia Uczciwą Woyciechowę Kaweyską od sprawy pomienionych Grzymkow rodzonej którzy ciż pomienieni obliguią się stawić do sprawy kiedy tego będzie potrzeba a in quantum by zaś nie mieli stawić wszelką penę na siebie zabierają na co swemi rękami krzyża świętego położyli nie będąc pisania umiejętni:\n"
            "Mikołay Grzymek, Maciey Fruga + , Krzysztof Grzymek + , Maciey Latosiewicz +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Transfigurationis Domini Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Kaźmierzem Cwieką Młodzianem y Katarzyną Kaweyną wdową którzy się dopuścili grzechu cielesności będąc w pokrewieństwie do którego grzechu popełnionego z sobą dobrowolnie przyznali się. Sąd zważywszy tak wielką obrazę Pana Boga za przestępstwo jego mandatow a do tego że będąc wdową dziatki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "45",
        "pagina": "pag. 20v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Katarzyna Kaweyna (wdowa, skazana); Kazimierz Cwieka (skazany); "
            "Marcin Cwieka (ręczyciel); Jan Cwieka (ręczyciel); Bartłomiej Zdyb (ręczyciel); Maciej Fruga (ręczyciel)"
        ),
        "kategoria": "Dekret karno-obyczajowy / Rękojmia",
        "opis_sprawy": "Dwa wpisy z sierpnia 1738 r.: 1) dokończenie wyroku na Katarzynę Kaweynę (45 grzywien kary: 10 do zakrystii, 15 do Bractwa NMP Różańcowej, 10 na skarb i 10 Sądowi oraz leżenie krzyżem przez 5 świąt w kaplicy Przemienienia Pańskiego) i Kazimierza Cwiekę (6 grzywien do kaplicy Różańcowej, 6 Dworowi, 9 Sądowi, 8 na reparację więzienia, 3 ubogim do szpitala św. Ducha oraz stanie przed wielkim ołtarzem przez 4 niedziele podczas sumy); 2) początek rękojmi braci Marcina i Jana Cwieków, Bartłomieja Zdyba i Macieja Frugi za grzywny Kazimierza Cwieki (podpisy na pag. 21).",
        "kwoty_i_podatki": "45 grzywien kary (K. Kaweyna: 10 + 15 + 10 + 10); 32 grzywny kary (K. Cwieka: 6 + 6 + 9 + 8 + 3)",
        "transkrypcja": (
            "20v\n"
            "...mająca za którą penę tak wielką Sąd naznacza teyże pomienioney Kaweynej lubo by Sąd Dekret surowszy powinien była ponieść ale Sąd mając komizeracyą na dziatki jey z nieboszczykiem mężem jey spłodzone aby przez upadek matki swey w ruinę nie poszły. Więc ma dać grzywien taż Kaweyna z osoby swey 45 które to grzywny tak się obrócić mają: naprzod do zakrystyi grzywien 10, do Bractwa Matki Nayswiętszey Różancowey 15, na Skarb grzywien 10, Sądowi grzywien 10 y aby przez świąt pięć jedno po drugim nachodzące leżała krzyżem w kaplicy Przemienienia Pańskiego. Kaźmierz zaś Cwieka w takową penę popada który aby dał do kaplice Matki Nayswiętszey Różancowej grzywien 6, Dworowi grzywien 6, Sądowi 9, na reparacyą więzienia grzywien 8, ubogim do Szpitala Swiętego Ducha grzywien 3 y aby leżał przed wielkim ołtarzem pod czas sumy przez niedziel 4. Tym zaś obojgu pomienionym Sąd nakazuie pod surowym Sądem aby się już więcey obrazy Bożey między niemi nie działo aby taż Kaweyna jako mogąc z kąd wziąć zasługi jemu oddała y służyć u niego ani robić nie ma. Po przeczytanym Dekrecie mają oboje pójść na więzienie z którego nie wynidą póko się nie zaprzą jako te grzywny będą uspokojone co instanti.\n"
            "Sub Eodem Actu\n"
            "Przed tenże personaliter stanąwszy Uczciwi Mężowie Marcin y Jan Cwiekowie bracia rodzeni, Bartłomiej Zdyb, Maciey Fruga. Ciż pomienieni Mężowie wyręczyli z więzienia Kaźmierza Cwiekę oraz obligowali się oddać grzywny które są naznaczone w Dekrecie Aktorom Urzędowym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "46",
        "pagina": "pag. 21",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Marcin Cwieka (ręczyciel); Jan Cwieka (ręczyciel); Bartłomiej Zdyb (ręczyciel); Maciej Fruga (ręczyciel); "
            "Walenty Rogulski (właściciel ogrodu / pozwany); Stanisław Kilianek (taksator); Sebastyan Sówka (taksator); Marcin Zdyb (taksator); "
            "Bartosz Osadkowski (taksator); Augustyn Piotrowczyk (właściciel wołu / obdukowany); "
            "Mikołaj Okuń (deputat Trybunału Zamojskiego, protestant); Michał Sołoniak (pozwany); Adam Sołoniak (pozwany)"
        ),
        "kategoria": "Rękojmia / Wizja szkód / Obdukcja / Protestacja cechowa",
        "opis_sprawy": "Cztery wpisy z sierpnia 1738 r.: 1) dokończenie rękojmi za grzywny K. Cwieki (krzyże Marcina i Jana Cwieków, Bartłomieja Zdyba i Macieja Frugi); 2) wizja szkody w ogrodzie Rogulskiego w burakach i maku (taksatorzy Stanisław Kilianek, Sebastyan Sówka, Marcin Zdyb i Bartosz Osadkowski uznali buraków ćwierć i maku snopek po wole Augustyna Piotrowczyka); 3) obdukcja Augustyna Piotrowczyka skaleczonego na ręce przedniej w ogrodzie przez Walentego Rogulskiego z bratem; 4) początek protestacji Mikołaja Okunia deputata Trybunału Zamojskiego o podrapanie i strzaskanie laski przez braci Michała i Adama Sołoniaków w domu Piotra Potokowicza (ciąg dalszy na pag. 21v).",
        "kwoty_i_podatki": "Szkoda w ogrodzie: ćwierć buraków i snopek maku",
        "transkrypcja": (
            "21.\n"
            "...komu się będzie należało na co jako pisać nieumiejętni swemi rękami własnemi znaki krzyża świętego położyli:\n"
            "Marcin Cwieka + , Jan Cwieka + , Bartłomiey Zdyb + , Maciey Fruga +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ipso Festo Transfigurationis Domini pxa 1738 Anno\n"
            "Wizya w ogrodzie Rogulskiego szkody w burakach y w maku którey szkody uznali burakow ćwierć y maku snopek Uczciwi Stanisław Kilianek, Sebastyan Sówka, Marcin Zdyb, Bartosz Osadkowski którey szkodzie uczynił wół Uczciwego Augustyna Piotrowczyka.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem prezentował Uczciwy Augustyn Piotrowczyk skulu skaleczonego kuławego na ręce przedniej któremu okaliczeniu daie winę pomieniony Augustyn Piotrowczyk Walentemu Rogulskiemu iż on w ogrodzie bił z bratem swoim.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi post Festum Assumptionis Beatissimae Mariae Virginis Proxima 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Mikołay Okuń Deputat Naywyższych Sądow Trybunału Zamoyskiego Solennie się protestował y krwawe razy pokazał na lewym policzku drapow dwa długich na dwa członki y brodę podrapaną od uderzenia krwią ciekła także laskę swą prezentował potrzaskaną któremu pobiciu daie winę Uczciwemu y Sławetnemu Sołoniakom braci rodzonej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "47",
        "pagina": "pag. 21v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Piotr Potokowicz (cechmistrz szewski); Mikołaj Okuń (deputat, pozwany); Michał Sołoniak (protestant); Adam Sołoniak (protestant); "
            "Kazimierzowa Pilaszkiewiczowa (obdukowana / pozwana); Wojciech Czostkowicz (pozwany / protestant z żoną)"
        ),
        "kategoria": "Protestacje cechowe / Obdukcja / Kontraprotestacja",
        "opis_sprawy": "Cztery wpisy z sierpnia 1738 r.: 1) dokończenie protestacji Mikołaja Okunia (w domu cechmistrza Piotra Potokowicza przy kongregacji braci cechowych); 2) kontraprotestacja braci Michała i Adama Sołoniaków przeciw Mikołajowi Okuniowi o pobicie (9 razów w głowę Michałowi, 1 Adamowi) i obelgi ('wy psy huńce złodzieje'); 3) obdukcja Kazimierzowej Pilaszkiewiczowej o pobicie w twarz i włóczenie za włosy na własnym polu przez Wojciecha Czostkowicza z małżonką; 4) kontraprotestacja Wojciecha Czostkowicza przeciw Kazimierzowej Pilaszkiewiczowej o dwukrotne spoliczkowanie go.",
        "kwoty_i_podatki": "Zajścia cechowe i graniczne",
        "transkrypcja": (
            "21v\n"
            "...którzy pokonali w domu Sławetnego Piotra Potokowicza Cechmistrza Kunsztu Szewskiego przy kongregacyi braci cechowych.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy y Sławetny Michał y Adam Sołoniacy Bracia rodzeni Solennie się protestowali przeciw Sławetnemu Mikołajowi Okuniowi który protestantowi Michałowi Sołoniakowi dał razow dziewięć w głowę a Adamowi raz na tychże protestantow wołał wy psy huńce złodzieje niecnotliwi z kąd żeście się wzięli kadukiem duchy co tego było wołania nie raz na Adama ty skurwysynu psie huńcu y nie z tego człowieku podcciwy natym że chałasie dostał Michał razow dwa jeden na czole na palec zbity y na głowie skóra zbita wzdłuż na palec a w szersz na półtora członka na którego wołanie y publikowanie mają świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sancti Bartholomaei Apostoli pxa 1738 Anno\n"
            "Obductio Uczciwej Kaźmirzowey Pilaszkiewiczowey która pokazała twarz zkrwawioną fartuch zkrwawiony któremu zkrwawieniu daie winę Uczciwemu Woyciechowi Czostkowiczowi iż obducentkę na jej własnym polu pięścią w twarz y ręce obducentkę małżonka pomienionego Czostkowicza na ziemi za włosy włóczyła y pięściami na ziemi oboje bili na co obducentka ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Woyciech Czostkowicz Solennie się protestował przeciw Uczciwej Kaźmirzowey Pilaszkiewiczowey iż ona protestantowi dała w policzek prawy po dwa razy od którego uderzenia krew z nosa ciekła y policzek spuchły pokazał y twarz zkrwawioną na co..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "48",
        "pagina": "pag. 22",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (poszkodowany); Sebastyan Kozaczek (winowajca szkody); "
            "Wawrzyniec Joś (aktor); Kazimierz Tkarczyk [Kazimierz Tokarczyk?] (pozwany); "
            "Maciej Łosiejowski [Maciej Rosiejowski?] (aktor z żoną); Michał Grymuza (pozwany)"
        ),
        "kategoria": "Wizja szkody / Dekret / Sprawa o dług",
        "opis_sprawy": "Cztery wpisy z sierpnia 1738 r.: 1) dokończenie protestacji Wojciecha Czostkowicza; 2) wizja szkody w życie jarym i owsie Mikołaja Nowaczka (12 snopów żyta i 8 snopów owsa — oskarżony Sebastyan Kozaczek); 3) wyrok w sprawie Wawrzyńca Josia przeciw Kazimierzowi Tkarczykowi o ćwierć jęczmienia i pszenicy jarej zasianej na staje roli (nakaz oddania 10 snopów z 40); 4) początek sprawy Macieja Łosiejowskiego z żoną przeciw Michałowi Grymuzie o 29 zł długu (ciąg dalszy na pag. 22v).",
        "kwoty_i_podatki": "12 snopów żyta i 8 snopów owsa; 10 snopów pszenicy; 29 zł długu",
        "transkrypcja": (
            "22.\n"
            "...protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Wizya Szkody w życie jarym y w owsie Uczciwego Mikołaia Nowaczka do teyże szkody kondescendował Urząd którzy uznali w życie jarym snopow 12 w owsie snopow 8 którey szkodzie daie winę Uczciwemu Sebastyanowi Kozaczkowi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sancti Bartholomaei pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Wawrzyńcem Josiem Aktorem sprawy a Pozwanym Uczciwym Kaźmierzem Tkarczykiem ato ratione ćwierci jęczmienia który Aktor dał pozwanemu na staje roli na którym staju siał Aktor pszenicę ozimą w roku przeszłym y one zebrał w roku zaś teraznieyszym siał pszenicę jarą co mu pozwany nie dozwalał siać gdyż miał spólnika kogo inszego a Aktor tego nie słuchając zasiał toż staje na którym staju zebrał zagonow pięćdziesiąt a pozwany zebrał półćwiartek na których półćwiartku zagonow iest pszenice snopow 40. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwany z tych snopow 40 dał Aktorowi sno: 10 jęczmień zaś Sąd umarza którego już pozwany nie ma oddawać Aktorowi ponieważ pożytek brał przez dwa lata Aktor się też więcey do tego staja nie ma interessować.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Łosiejowskim y Małżonką jego Aktorami a Pozwanym Sławetnym Michałem Grymuzą ato ratione długu przyznanego Złotych Dwadziescia y 9 który dług zaciągnął pozwany z swoją Małżonką..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "49",
        "pagina": "pag. 22v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Łosiejowski (aktor); Michał Grymuza (pozwany); "
            "Mikołaj Nowaczek (poszkodowany / podejrzany o szkodę?); Mikołaj Grzymek (ławnik, wizytator); Andrzej Sadowski (pisarz, wizytator); "
            "Bartosz Rządkowski (taksator); Jan Cwieka (taksator); "
            "Sebastyan Kozaczek (winowajca); Augustyn Piotrowczyk (winowajca); Wojciech Jarząb [Wojciech Juzbyt?] (winowajca); Janowa Rodzonkowa (winowajczyni)"
        ),
        "kategoria": "Dekret o dług / Wizja szkody",
        "opis_sprawy": "Dwa wpisy z sierpnia 1738 r.: 1) dokończenie dekretu Macieja Łosiejowskiego przeciw Michałowi Grymuzie (nakaz natychmiastowej zapłaty 3 zł oraz 6 zł w dwóch ratach po 3 zł na św. Mateusz i św. Franciszek, pod rygorem więzienia i vadium 6 grzywien); 2) kondescencja ławnika Mikołaja Grzymka, pisarza Andrzeja Sadowskiego oraz Bartosza Rządkowskiego i Jana Cwieki na wizję szkody w owsie Mikołaja Nowaczka (1,5 kopy owsa zjedzonego przez świnie Sebastyana Kozaczka, Augustyna Piotrowczyka, Wojciecha Jarząba i Janowej Rodzonkowej).",
        "kwoty_i_podatki": "3 zł + 6 zł (2 x 3 zł), vadium 6 grzywien; 1,5 kopy owsa szkody",
        "transkrypcja": (
            "22v\n"
            "...pozwani dali byli kartę przy komplanatorach na której się komplanatorowie podpisali którey karty Aktorowie nie kontentują się y o ten dług między niemi poswary były. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwani Aktorowi dali co instanti Złotych 3 Złotych zaś sześć mają pozwani oddać na dwie raty po Złotych 3 pierwsza na Swięty Mateusz Zło: 3 druga rata na św. Franciszek Zło: 3 które raty mają być punktualnie wypłacane pod siedzeniem więzienia z którego dotąd wypuszczony nie będzie póko nie uspokoi Aktorow vadium zaś na potym która by strona stronie okazyą dać miała ta ma dać grzywien 6 per medium parti et Judicio y więzienia trzy dni za kłodką siedzieć a teraz publice przy Urzędzie mają się strony przeprosić.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Mikołaia Nowaczka kondescendował Urząd Woytowskiego deputowani na oglądanie szkody w owsie poczynioney z którey szkody wychodzili Sławetny Mikołay Grzymek Ławnik, Andrzey Sadowski Pisarz ciż przybrali do siebie mieszkających Przedmieszczanow Uczciwych Bartosza Rządkowskiego y Jana Cwiekę którzy uznali tego szkody owsa półtorey kopy którey szkodzie daie winę pomieniony Mikołay Nowaczek Uczciwym Sebastyanowi Kozaczkowi, Augustynowi Piotrowczykowi, Woyciechowi Jarząbowi, Janowey Rodzonkowey iż oni ciekły świniami y w tym ten owies spasli y w niwecz obrócili y w ziemię wdeptali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "50",
        "pagina": "pag. 23",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (aktor); Sebastyan Kozaczek (pozwany); "
            "Wojciech Żakowski (instygator / nabywca gruntu); Jan Boguta (pozwany o słup); Antoni Boguta (sprzedawca gruntu, zeznający)"
        ),
        "kategoria": "Dekret (szkoda) / Wizja / Zeznanie graniczne",
        "opis_sprawy": "Trzy wpisy z końca sierpnia 1738 r.: 1) wyrok w sprawie Mikołaja Nowaczka przeciw Sebastyanowi Kozaczkowi o 12 snopów żyta jarego i 8 snopów owsa oraz 1,5 kopy owsa z pozostałymi sąsiadami (nakaz zwrotu i 1 grzywny kosztów); 2) kondescencja na grunt Wojciecha Żakowskiego w sprawie podciętego słupa u wrót przez Jana Bogutę; 3) zeznanie Antoniego Boguty pod dobrą świadomością, że sprzedał Wojciechowi Żakowskiemu grunt ze stodołą, chałupą i wkopanym słupem, do którego Jan Boguta nie ma żadnych praw.",
        "kwoty_i_podatki": "12 snopów żyta, 8 snopów owsa, 1,5 kopy owsa, 1 grzywna kosztów",
        "transkrypcja": (
            "23.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Bartholomaei Apostoli Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Mikołajem Nowaczkiem Aktorem sprawy a Pozwanym Uczciwym Sebastyanem Kozaczkiem ato ratione poczynienia szkody w jarym życie y w owsie którey szkody lubo znaczniejsza była ale Urząd nie przyznał tylko w jarym życie snopow 12 a w owsie snopow 8 którą szkodę Sąd przykazuie pozwanemu aby co instanti oddana była Aktorowi y za koszta prawne co kolwiek spendował y spendować będzie grzywnę jednę aby dał Aktorowi.\n"
            "Te zaś półtorey kopy owsa jako są przyznane aby pozwani między sobą pomiarkowali się y złożywszy aby oddali Aktorowi od dziś dnia za tydzień y koszta prawne grzywnę jednę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sanctae Reginae Virginis pxa 1738 Anno\n"
            "Na Instancyą Uczciwego Woyciecha Żakowskiego kondescendował Urząd na grunt pomienionego Woyciecha Żakowskiego na którym gruncie widział Urząd słup podcięty w miedzy u wrot wchodząc na podwórze któremu podcięciu daie winę Uczciwemu Janowi Bogucie na co pomieniony Żakowski świadectwo jako ten słup stał w tymże mieyscu kiedy chałupę kupił y zgroził.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Antoni Boguta sub bona conscientia zeznał żem ja Uczciwemu Woyciechowi Żakowskiemu przedał jako grunt z stodołą z chałupą y z tym słupem do którego słupa Jan Boguta nie ma nic gdyż ja swemi rękami ten słup wkopałem y..."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part1 + records_part2
with open("/home/ubuntu/workspace/Gen/main_data_j31_part2.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#50) do main_data_j31_part2.json")
