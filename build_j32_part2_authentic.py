#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany 26-50 z 306, pag. 11r-23r, lata 1745-1746).
Łączy rekordy Partii 1 (#1-#25) z nowymi rekordami (#26-#50) do main_data_j32_part2.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

with open("/home/ubuntu/workspace/Gen/main_data_j32_part1.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

records_part2 = [
    {
        "nr_skanu": "26",
        "pagina": "pag. 11",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Stanisław Wójcik (pozwany); Krzysztof Godowski (Imć Pan, Gubernator Popkowic); "
            "Tomasz Młynarczyk (Uczciwy, aktor); Antoni Troyczak (Uczciwy, pozwany); "
            "Jakub Cerulik (Niewierny, aktor); Maciej Fruga (Uczciwy, pozwany); "
            "Szymon Eliaszowicz (Starozakonny, aktor); Wojciech Żakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Wyrok o zboże popkowickie / Sprawa Młynarczyka vs Troyczak / Sprawa Jakuba Cerulika vs Fruga / Dług u Szymona Eliaszowicza",
        "opis_sprawy": (
            "1) Dokończenie dekretu Imć Pana K. Godowskiego przeciw Stanisławowi Wójcikowi (nakaz odwiezienia żyta do Dworu Popkowickiego, 8 grzywien do kaplicy Matki Najświętszej Różańcowej i 4 grzywny sądowi + tydzień więzienia). "
            "2) Dekret w sprawie Uczciwego Tomasza Młynarczyka przeciw Uczciwemu Antoniemu Troyczakowi o szkodę w owsie (`Feria Sexta post Festum SS. Simonis et Judae 1745` — aktor ma przysiąc, że zajął konie w owsie, a nie w tatarce). "
            "3) Sprawa Niewiernego Jakuba Cerulika przeciw Uczciwemu Maciejowi Frudze o `10 zł` za kurację w chorobie (dylacja do środy na okazanie spisu proszków i leków). "
            "4) Początek sprawy Starozakonnego Szymona Eliaszowicza przeciw Uczciwemu Wojciechowi Żakowskiemu o `19 zł 15 gr`."
        ),
        "kwoty_i_podatki": "8 grzywien (kaplicy) + 4 grzywny (sądowi); 10 zł (kuracja u Jakuba Cerulika); 19 zł 15 gr (dług Żakowskiego)",
        "transkrypcja": (
            "11.\n"
            "a osobliwie Urzędowi powinien był donieść a Urząd do głowy garnąwszy za zdrowe przechowanie takową karę winną popadł któremu Sąd nakazuie ażeby to żyto odwiózł do Dworu Popkowskiego y oddał z wiadomością Imć Pana Gubernatora tamże danego Dworu y dał grzywien ośm za przestępstwo przykazania Bożego do kaplice Matki Nayświętszey Różańcowey aby dał grzywien cztery y Sądowi grzywien cztery y więzienia za kłótnię tydzień aby siedział.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctorum Simonis et Judae Apostolorum Proxima 1745\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Młynarczykiem Aktorem a Pozwanym Uczciwym Antonim Troyczakiem oto ratione szkody w owsie poczynioney do którey szkody Urządna Wizya wychodziła zauważyli aby był Antoni Troyczak Aktorowi półkorca owsa y koszta prawne wrócił. A że zaś z świadectwa pokazało się iakoby Aktor koni tych Pozwanego nie z owsa zaiął tylko z tatarki, a Aktor niedarł ale po kilka razy powiedział żem z owsa Troyczakowe konie zaiął na co y Juramentem nosić żem gotów poprawie Sąd tedy Aktorowi nakazuie ażeby w przyszłą środę przysiągł w tę rotę przysięgi iako Troyczakowe konie z owsa swego zaiął po wykonanym Juramencie ma mu pozwany owsa półkorca oddać y koszta prawne wrócić y przy sądzie przeprosić.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Cerulikiem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione zapłaty za kuracyą Pozwanego w chorobie leżącego za którą pretenduie Aktor od Pozwanego złotych dziesięć Pozwany zaś powiada że mi proszków dawał białych niedrogich takich y du... tymże Aktorowi których dwa garce ośm Sąd tedy niemaiąc niewiedzieć sił mogły te proszki kosztować więc w tey sprawie daie dyllacyi do środy blisko przyszłey aby sobie Aktor regestrzykiem spisał który raz y proszków dawał y co stało Pozwanego w chorobie leżącego dobit albo y sporządzał Pozwany zaś ma na termin wyżey wyrażony stanąć bez pozwu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Szymonem Eliaszowiczem Aktorem a Pozwanym Uczciwym Wojciechem Żakowskim oto ratione złotych dziewiętnastu y groszy piętnaście które Aktor pretenduie u Pozwanego naprzód gotowemi pieniędzmi zło: 11 item za tatarek porachowali się zło: 5..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "27",
        "pagina": "pag. 11v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Szymon Eliaszowicz (aktor); Wojciech Żakowski (pozwany); "
            "Maryna Piorunkówna (obdukantka, służebna); Stanisław Wójcik (Uczciwy, obwiniony / pozwany); "
            "Jadwiga Piorunkowa Wdowa (Uczciwa, matka Maryny, aktorka)"
        ),
        "kategoria": "Dekret Szymona Eliaszowicza vs Żakowski (19 zł 15 gr) / Obdukcja i proces o pobicie służebnej Maryny Piorunkówny",
        "opis_sprawy": (
            "1) Dokończenie dekretu Szymona Eliaszowicza vs Wojciech Żakowski (rozliczenie żelaza, trunków i faski miodu na łączną sumę `19 zł 15 gr`; pozwany ma zapłacić po św. Marcinie albo wydać fanty). "
            "2) Obdukcja Maryny Piorunkówny (`Feria Tertia post Festum Commemorationis Omnium Fidelium Defunctorum 1745`), której łopatkę prawą i ramię zbił Uczciwy Stanisław Wójcik, tak że ciało było jak wątroba czerwone krwią zaszłe. "
            "3) Początek dekretu w sprawie Uczciwej Jadwigi Piorunkowej wdowy (z córką Maryną) przeciw Uczciwemu Stanisławowi Wójcikowi o to pobicie (dokończenie na #28)."
        ),
        "kwoty_i_podatki": "19 zł 15 gr (11 zł + 5 zł + 1 zł 28 gr + 2 zł 17 gr?)",
        "transkrypcja": (
            "11v\n"
            "z których item pozwany wziął pożyczanym sposobem na żelazo zło: 1 y groszy 28, item zabrał trunków pozwany trunku za zło: 2 y gr 17 co wszystkiego długu uczyni zło: 19 y gr 15, Pozwany zaś tych dwóch złotych y groszy 17 neguie żem niebrał trunku te zaś pieniądze brane według powieści Aktorowey są brane każdego niedziel 17 Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu a lubo by się należało aby Surminem [przysięgą?] poprawił Aktor o te złotych dwa y groszy 17 których pozwany neguie ale Sąd uważaiąc że iuż czas niemały iako pieniędzy wziął gotowych więc Sąd nakazuie ażeby Pozwany złotych dziewiętnaście y groszy piętnaście oddał w przyszłą niedzielę po świętym Marcinie po odebraniu zło: 19 y gr: 15 ma mu Aktor iego fanty wydać a inquantum by zaś według terminu naznaczonego pozwany w oddaniu niepoczuwał się... to te fanty ma Aktor u kogo innego zastawić y swoie pieniądze wyżey wyrażone odebrać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Commemorationis Omnium Fidelium Defunctorum Proxima Anno Dni 1745to\n"
            "Obdukcya Maryny Piorunkówny która takowe pokazała razy: łopatkę prawą od ramienia aż do łokcia y boku krew tak zbita była rana wedle ran że ciało takowe było iako wątroba czerwone krwią zaszłe któremu pobiciu daie winę Uczciwemu Stanisławowi Wójcikowi który za warkocz pochwyciwszy o ziemię uderzył y na ziemi leżącą bił wyżey pomienione razy pozadawał y na prawym ramieniu... osiąganych razów pięć y na ręce prawey między łokciem y pięścią raz ieden sini krwią zaszły tak obdukantka lubo tak ciężko zbita na te razy tak ciężkie bita niemal ustami iako na głowę ze iey karku nakręcał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Jadwigą Piorunkową Wdową z córką Maryną zbitą Aktorkami a Pozwanym Uczciwym Stanisławem Wójcikiem oto ratione zbicia córki Aktorki iako się obdukcya zapisana świadczy którą Pozwany bez racyi niewinnie pobił mówiąc zaś na mnie świadczyła niesłusznie o żyto które pocztowi wzięli sposobem złodzieyskim..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "28",
        "pagina": "pag. 12",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jadwiga Piorunkowa (aktorka); Maryna Piorunkówna (córka, zbita); Stanisław Wójcik (pozwany); "
            "Szacha Moskowicz (Starozakonny, aktor); Józef Cieśla (Uczciwy, pozwany) z małżonką; "
            "Katarzyna Kępina (Uczciwa, aktorka); Zofia Ćwikowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Wyrok na S. Wójcika (7 grzywien + 4 grzywny) / Dekret Szachy Moskowicza vs Józef Cieśla / Sprawa Kępiny vs Ćwikowa",
        "opis_sprawy": (
            "1) Dokończenie dekretu Piorunkowej vs Stanisław Wójcik: za ciężkie pobicie dziewczyny pozwany ma dać 7 grzywien na smarowanie i cierpliwość, sądowi 4 grzywny i 3 dni więzienia, a Maryna ma dosłużyć do swego czasu i otrzymać zasługę. "
            "2) Dekret w sprawie Starozakonnego Szachy Moskowicza przeciw Uczciwemu Józefowi Cieśli i małżonce o `5 zł` długu (spłata w 2 ratach po 2 zł 15 gr po św. Marcinie i po Trzech Królach, `Feria Sexta post Festum Omnium Sanctorum 1745`). "
            "3) Dekret w sprawie Uczciwej Katarzyny Kępiny przeciw Uczciwej Zofii Ćwikowej o `3 zł 15 gr` zapłacone garncarzowi w Urzędowie za dług pozwanej (pozwana idzie do więzienia do czasu zapłaty lub rękojmi)."
        ),
        "kwoty_i_podatki": "7 grzywien (Marynie) + 4 grzywny (sądowi); 5 zł (2 x 2 zł 15 gr); 3 zł 15 gr (dług garncarzowi w Urzędowie)",
        "transkrypcja": (
            "12.\n"
            "na polach popkowskich którym bierze tak Maryna niewolakowała aby byli przyszli do niey y wóz z wołmi z pola wzięli na którym wozie za Pozwanego iako gospodarza na iego pole żyto bronami ułożyli. Sąd tedy sprawy wyrozumiawszy między stronami widząc być niewinną o te pobicie tak ciężko a niewinnie córkę Aktorki za które pobicie nakazuie aby Pozwany dał za cierpliwość y na smarowanie tak ciężko zbitych razów y na witor gdyż dla tak ciężko zbitych razów kilkanaście czasów robić niebędzie mocną teyże córce Aktórczyney więc ma iey dać grzywien siedm Sądowi grzywien cztery y więzienia aby za kłótnię siedział trzy dni. Teraz Maryna powinna iść do gospodarza y dosługować do czasu swego z gospodarzem nieznacznego którey zaś iey zasługi powinien będzie Pozwany zapłacić bez żadney retorsyi iako się z nią zgodził.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Omnium Sanctorum Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Starozakonnym Szachą Moskowiczem Aktorem a Pozwanym Uczciwym Józefem Cieślą y Małżonką iego oto ratione złotych piąciu które Pozwanego małżonka będąc wdową winna czasu u Aktora y iego małżonki częścią pieniędzy gotowych tudzież y trunem [trunkiem?] nabrała które to zło: pięć pozwanego małżonka przyznaie. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby Pozwany z małżonką swoją oddał Aktorom te zło: pięć na dwie raty po zło: dwa y po groszy piętnaście iednę ratę po świętym Marcinie nazaiutrz a drugą ratę po świętych Trzech Królach które raty punktualnie bez żadney odwłoki dalszey powtórnie Ninieyszym Dekretem nakazuiemy aby były wypłacone.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Katarzyną Kępiną Aktorką a Pozwaną Uczciwą Zofią Ćwikową oto ratione złotych trzech y groszy piętnastu które Pozwana winna garncarzowi za wisły w Urzędowie a Aktorkę zaaresztowano za te zło: 3 y groszy 15 y musiała Aktorka ten dług za Pozwaną zapłacić. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby Pozwana poszła na więzienie za dług z którego do tąd niebędzie wypuszczona poko nie odda albo poko się niezaręczy słuszną rękomią na który czas odda Aktorce z którey rękomi aby była kontenta Aktorka za wiadomością y pozwoleniem Sądu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "29",
        "pagina": "pag. 12v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jędrzej Sadowski (Sławetny, aktor); Marcin Koza (Uczciwy, pozwany); Grzegorz Grymuza (wzm.); "
            "Maciej Latoszowicz (Sławetny, obdukant); "
            "Michał Grymuza (Sławetny, protestant) z małżonką; Jędrzej Potokowicz (Uczciwy, pasierb / obwiniony)"
        ),
        "kategoria": "Spór o kradzione snopy żyta Sadowskiego vs Koza / Obdukcja M. Latoszowicza / Protestacja Grymuzów przeciw pasierbowi Potokowiczowi",
        "opis_sprawy": (
            "1) Sprawa Sławetnego Jędrzeja Sadowskiego przeciw Uczciwemu Marcinowi Kozie o żyto w snopach skradzione przez pasierba pozwanego i złożone do stodoły (dylacja do środy dla stawienia Grzegorza Grymuzy). "
            "2) Obdukcja Sławetnego Macieja Latoszowicza (`Die Sabbathi post Festum S. Martini 1745`): pobity kijem i za czuprynę przez Marcina Kozę, który zadał mu jeszcze złodziejstwo snopków pana Lenczowskiego (na co obdukant uderzył go w gębę). "
            "3) Protestacja Sławetnego Michała Grymuzy i jego małżonki przeciw Uczciwemu Jędrzejowi Potokowiczowi (pasierbowi jego, synowi matki) o popchnięcie matki o ziemię i podrapanie ojczyma po szyi i ręce (`Feria Secunda post Festum S. Stanislai Kostka 1745`)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "12v\n"
            "[W sprawie] y Akcyi między Sławetnym Jędrzeiem Sadowskim Aktorem... a Pozwanym Marcinem Kozą oto ratione żyta w snopach nocnym sposobem skradzionego które żyto Pozwanego pasierb ukradłszy złożył do stodoły Pozwanego na co świadectwo iest iako tego żyta było ze... Sąd w tey sprawie daie dyllacyi do środy przyszłey aby Aktor stawił świadectwo iakie żyto przywiózł Grzegorz Grymuza także... temu nakazuiemy ażeby swego pasierba stawił na termin wyznaczony.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sancti Martini Episcopi Proxima Anno Dni 1745\n"
            "Obdukcya Sławetnego Macieia Latoszowicza który takowe pokazał razy: na policzku prawym drapów cztery na drugim policzku y pod szyią drapów siedm na plecy y głowę y kark. Obdukant użalał się na plecy co kijmi bito a na głowę... że włożyli za czuprynę któremu pobiciu daie winę Obdukant Uczciwemu Marcinowi Kozie, tenże obdukant protestował się przeciw temuż Kozie że obdukantowi idącemu po podwórzu mówił te słowa: Koza ze mnie ogryzłeś w rzece kiedy cię obaczę na które słowa mu Obdukant odpowiedział żeś miły bracie nic nie iestem winien ale ieżeli się go bardzo usiłujesz to niechay cię trzesie, o które słowa rozgniewał się Marcin Koza y zadał złodzieystwo obdukantowi żeś snopki kradł Pana Lenczowskiego do czego się nieczuie obdukant y niemaiąc kim świadczyć że mu złodzieystwo zadał dał mu obdukant w gębę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Festum Sancti Stanislai Kostka Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Michał Grymuza z Małżonką swoią z wielkim żalem protestowali się przeciw Uczciwemu Jędrzejowi Potokowiczowi protestantowemu pasierbowi swemu a małżonka zaś protestanta przeciw synowi swemu własnemu który zapomniawszy boiaźni Bożey y miłości bliźniego matkę swoię za rękę pchnął aż o ziemię upadła. Czwarty raz... w kuchni za piersi dał. Oyczynowi zaś razy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "30",
        "pagina": "pag. 13",
        "data_rok": "1745 (wzm. 1744)",
        "osoby_i_podmioty": (
            "Michał Grymuza z małżonką; Jędrzej Potokowicz; "
            "Jan Szczebuz [Szczerba?] (pracowity, ze wsi Stojeszyna? Stróży?, aktor); Józef Radziwit (Uczciwy, pozwany) z małżonką; "
            "Oszyia Moskowicz (Starozakonny, aktor); Balcer Racinowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie protestacji Grymuzy / Dekret chłopa ze wsi o tatarkę / Dekret Oszyi Moskowicza vs Racinowski (46 zł z 1744 r.)",
        "opis_sprawy": (
            "1) Dokończenie protestacji Michała Grymuzy (3 drapy na szyi i zdarty naskórek na ręce prawej zadane przez pasierba Jędrzeja Potokowicza). "
            "2) Dekret w sprawie pracowitego Jana Szczebuza [Szczerby?] ze wsi przeciw Uczciwemu Józefowi Radziwitowi o trzy korce tatarki po 5 zł (łącznie `15 zł`; żona pozwanego wzięła tatarkę na jarmarku bez zapłaty; pozwany osadzony w więzieniu do oddania `15 zł`, `Feria Quarta post Festum S. Stanislai Kostka 1745`). "
            "3) Dekret w sprawie Starozakonnego Oszyi Moskowicza przeciw Uczciwemu Balcerowi Racinowskiemu o `46 zł` zasądzonych jeszcze w `1744 r.` (pozwany prosił o zwłokę do Nowego Lata z powodu ubóstwa, lecz sąd przyznał aktorowi intromisję na grunt i niwkę pozwanego)."
        ),
        "kwoty_i_podatki": "15 zł (3 korce tatarki po 5 zł); 46 zł (dług z 1744 r. na gruncie Racinowskiego)",
        "transkrypcja": (
            "13.\n"
            "...kowe pokazał drapów na szyi trzy ieden do krwi przedrapany a dwa krwią zaszły, na prawey ręce członka u palca skazuiącego do krwi z skóry zdarty tenże oyczym koszulę zdartą prezentował y za czuprynę targał y pobił o co iterum atque iterum protestowali się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Stanislai Kostka Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Pracowitym Janem Szczebuzem ze wsi [Stojeszyna?] Aktorem a Pozwanym Uczciwym Józefem Radziwitem oto ratione tatarki trzech korcy po złotych pięć facit złotych piętnaście którą to tatarkę wzięła małżonka Pozwanego... na ratunku... że przywiezie a ta tatarka była Pańska za tę zaś tatarkę upomina się Pan Aktorowi Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby poszedł na więzienie z którego więzienia niebędzie wypuszczony poko nie odda zło: piętnaście.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Oszyią Moskowiczem Aktorem sprawy a Pozwanym Uczciwym Balcerem Racinowskim oto ratione złotych czterdziestu sześciu Aktorowi winnych y Dekretem przysądzonych sub Actu Feria Secunda ante Dominicam Cantate Proxima Anno Domini 1744 ażeby był Pozwany oddał Aktorowi dwiema ratami po zło: dwadzieścia któren dług miał być oddany na Święto Trzech Królów na początku Roku Ninieyszego a do tych czas nie oddał Pozwany y grosza iednego tym się exkuzuiąc żem dużo podupadł żadnego sposobu niemaiącym do oddania tenże Pozwany Aktora uprasza przy Sądzie ażeby chciał poczekać do Nowego Tygodnia mówiąc że mam chów wieprzków których będę chował na ten dług. Sąd tedy między stronami sprawy wyrozumiawszy lubo by iuż nienależało drugiego Dekretu ferować iednak uważaiąc na czasy teraźnieysze więc powtórnie nakazuie ażeby Aktor teraz wziął Intromissyą do gruntu alias do niwki Pozwanego którą niwkę w tymże długu wolno będzie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "31",
        "pagina": "pag. 13v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Maciej Latoszowicz (Sławetny, aktor); Marcin Koza (Uczciwy, pozwany); "
            "Stanisławowa Kiliankowa (Sławetna, aktorka); Maciej Bielecki (Uczciwy, pozwany); "
            "Janowa Ćwikowa (Uczciwa, aktorka); Szymon Krzyżowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Spór Latoszowicza vs Koza / Dekret Kiliankowej vs Bielecki (o kradzioną płachtę) / Dekret Ćwikowej vs Krzyżowski (o przędzę)",
        "opis_sprawy": (
            "1) Dylacja w sprawie Sławetnego Macieja Latoszowicza przeciw Uczciwemu Marcinowi Kozie o pobicie i zadanie złodziejstwa. "
            "2) Dekret w sprawie Sławetnej Stanisławowej Kiliankowej przeciw Uczciwemu Maciejowi Bieleckiemu o skradzioną płachtę z płotu (którą widziano u pozwanego; pozwany przyznał że kupił na Dziadkach, a pomówił aktorkę o chustkę i zapaskę; sąd nakazał przeprosić aktorkę dwoma mieszczanami i zakazał dalszego zniesławiania). "
            "3) Początek dekretu Uczciwej Janowej Ćwikowej przeciw Uczciwemu Szymonowi Krzyżowskiemu o przędzę zgrzebną oddaną do wyrobienia na łokci 105 (pozwany twierdzi że było 100 łokci i oddał 90, spór o brakujące łokcie)."
        ),
        "kwoty_i_podatki": "105 łokci vs 100 łokci płótna zgrzebnego (oddane 90 łokci)",
        "transkrypcja": (
            "13v\n"
            "komu innemu ponieważ się Pozwany niepoczuwa aby dług był oddany.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Macieiem Latoszowiczem Aktorem a Pozwanym Uczciwym Marcinem Kozą oto ratione pobicia Aktora y zadania złodzieystwa a ponieważ pomienione strony zabieraią się do świadków więc Sąd daie w tey sprawie dyllacyi do Piątku przyszłego aby strony świadków stawiły Pozwany zaś ma stanąć bez pozwu na termin wyżey wyrażony.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Stanisławową Kiliankową Aktorką a Pozwanym Uczciwym Macieiem Bieleckim oto ratione płachty którey Aktorowi zginęła z płotu na wiosnę ta zaś płachta była powieszona na garce u Aktora y powiedziała Aktorka żem ią kupiła u Dziadków o którą to płachtę nieraz pytano się tak Pozwanego iako żony Pozwanego a oni niepowiedzieli Aktorka o czym była powinna powiedzieć że iest u mnie płachta alem ią kupiła przy którey to płachcie posądził Pozwany Aktorkę że ponieważ mi wzięła płachtę to mi wzięła y zapaskę y chustkę gdzie iedno tam y drugie iako w tych rzeczach godnym człekiem obszytał. Sąd między stronami sprawy wyrozumiawszy unikaiąc obrazy Pana Boga nakazuie aby Pozwany Aktorkę dwiema mieszczanami przeprosił o zadanie chustki y zapaski na dalszy zaś czas Sąd nakazuie Pozwanemu aby iuż więcey nieużywał Aktorce a inquantum by wymawiał lub iego małżonka powinna będzie Aktorka oświadczyć y sądowi donieść za co będzie grzywnami karany.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Janową Ćwikową Aktorką a Pozwanym Uczciwym Szymonem Krzyżowskim oto ratione przędzy zgrzebney którą dała do wyrobienia Pozwanemu na łokci sto pięć Pozwany nieprzyznaie że było na łokci sto y w tym maią sprzeczkę Aktor z Pozwanym że pozwany powiada że odesłał płótna łokci dziewięćdziesiąt a Aktorka nieprzyznaie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "32",
        "pagina": "pag. 14",
        "data_rok": "1745 (wzm. 1746)",
        "osoby_i_podmioty": (
            "Janowa Ćwikowa (aktorka); Szymon Krzyżowski (pozwany); "
            "Stanisław Wójcik (Uczciwy, kwitujący/zobowiązany); Podskarbowie Bractwa Różańca Świętego (wzm.); "
            "Maciej Latoszowicz (Sławetny, instancyonujący); Antoni Szulciński (Uczciwy, 1mus Testis); Marcin Koza (obwiniony); "
            "Antoniowa Nowacka (Uczciwa, aktorka); Marcin Morel (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie dekretu Ćwikowej / Zastaw wosku dla Bractwa Różańca Św. / Inkwizycja Latoszowicza vs Koza / Sprawa o kaczki i gęsi (apelacja do Komisarza)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Janowej Ćwikowej vs Szymon Krzyżowski (nakaz oddania jeszcze 15 łokci płótna, a 10 łokci sąd odtrąca za wyrobienie). "
            "2) Zobowiązanie Uczciwego Stanisława Wójcika przed Podskarbimi Bractwa Różańca Świętego o oddanie `4 funtów wosku` na kwiaty w roku 1746 zamiast 4 grzywien kary z dekretu. "
            "3) Inkwizycja z instancji Sławetnego Macieja Latoszowicza przeciw Marcinowi Kozie (`Feria Sexta post Festum S. Stanislai Kostka 1745`, 1mus Testis Uczciwy Antoni Szulciński o bójce u Leybusia o snopki Pana Lenczowskiego). "
            "4) Dekret w sprawie Uczciwej Antoniowej Nowackiej przeciw Uczciwemu Marcinowi Morelowi o zabicie w jęczmieniu młodych kaczek i gąsiąt (2 zł odszkodowania; strony apelowały do W. Imć Pana Komisarza)."
        ),
        "kwoty_i_podatki": "15 łokci płótna (Ćwikowa); 4 funty wosku na kwiaty dla Bractwa Różańca Św. w 1746 r.; 2 zł (za kaczki i gąsięta)",
        "transkrypcja": (
            "14.\n"
            "...znaie tylko łokci ośmdziesiąt. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby Aktorce oddał bez żadnego prawa y sporu łokci płótna piętnaście, łokci zaś dziesięć Sąd wytrąca za wyrobienie.\n"
            "Sub Eodem Actu\n"
            "Według Dekretu nakazanego Uczciwemu Stanisławowi Wójcikowi ażeby grzywien dał do kaplice Matki Nayświętszey Różańcowey w Kraśniku cztery o które grzywien oddanie pomieniony Stanisław Wójcik uprosił się u Panów Podskarbich Bractwa Różańca Św. iako odda za te grzywien cztery funtów wosku cztery na kwiaty w Roku Teraznieyszym przyszłym 1746 na co swoią ręką iako pisać nieumieiętny swą ręką Znak Krzyża ś. położył Stanisław Wójcik +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Stanislai Kostka Proxima Anno Dni 1745\n"
            "Na Instancyą Sławetnego Macieja Latoszowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Antoni Szulciński recognovit że wyszedłem z chałupy y widziałem iż się Macieia Latoszowicza za czuprynę ciągnie Marcin Koza a zabity bity, w tym przyszedłszy oddarłem ręce Kozie od czupryny Macieowey a żona mnie iego w gębę dała dwa razy aż mi czapka spadła na ziemię potym poszłem Macieja Latoszowicza do Leybusia y kazał dać Maciey Latoszowicz gorzałki półkwaterek w tym przyszedł Koza y mówi a ty psie bracie zasłużyłeś to u mnie żeś psa bracie korlarzu za tym słowem chciał go Koza uderzyć w gębę a Maciey mu dał w gębę y rzekł mu nasz na świadectwo żebyś mi dowodził snopków Pana Lenczowskiego potym go wzięto żydy do domu y poszło nas troie razem.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Antoniową Nowacką Aktorką a Pozwanym Uczciwym Marcinem Morelem oto ratione zabicia młynarstwa młodych kaczek y gąsiąt dwoyga który drobiąg pozabijał Pozwany w jęczmieniu... lecz niemnia szkody dwa snopki te zaś kaczki y gąsięta... pozabierała które powinno było odesłać Pozwanemu. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby za te kaczki y gąsięta dał Pozwany Aktorce złotych dwa co instanti y strony przy sądzie aby się spólnie przeprosiły tym dekretem strony niekontentowały się appellowały do Wielmożnego Imci Pana Kommissarza y Dobrodzieia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "33",
        "pagina": "pag. 14v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Marcin Koza (Uczciwy, instancyonujący); Maciej Janczorek (pracowity ze wsi Wilkołaza, 1mus Testis); Maciej Latoszowicz (Sławetny, obwiniony); Szczepan Guz (2dus Testis); "
            "Franciszek Potokowicz (Sławetny, Burmistrz kraśnicki, protestant) z małżonką Jadwigą; Maciej Fruga (Uczciwy, obwiniony)"
        ),
        "kategoria": "Inkwizycja Marcina Kozy vs Latoszowicz / Dylacja o snopki Pana Lenczowskiego / Protestacja burmistrza Potokowicza vs Maciej Fruga",
        "opis_sprawy": (
            "1) Inkwizycja z instancji Uczciwego Marcina Kozy przeciw Sławetnemu Maciejowi Latoszowiczowi: pracowity Maciej Janczorek ze wsi Wilkołaza i Szczepan Guz zeznali o bójce pod kościołem i w karczmie u Leybusia oraz wyzwiskach o snopki Pana Lenczowskiego. "
            "2) Dylacja do piątku w sprawie o pobicie i zadanie złodziejstwa między Kozą a Latoszowiczem. "
            "3) Protestacja Sławetnego Franciszka Potokowicza Burmistrza kraśnickiego i Jadwigi małżonki jego przeciw Uczciwemu Maciejowi Frudze o napaść na dom, targanie żony za włosy i uderzenie w policzek aż spuchł (`Feria Tertia ante Festum S. Catharinae 1745`)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "14v\n"
            "Na Instancyą Uczciwego Marcina Kozy wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "Pracowity Maciey Janczorek ze wsi Wilkołaza sub Juramento zeznał że idąc po pobiciu z Marcinową Kozinką... staliśmy na ulicy z czego im poszło niewiem widziałem kiedy się bili na podwórzu przyszedłszy Maciey Latoszowicz do Marcina Kozy dał mu w gębę a Marcin go za twarz ścisnął przybiegłszy wziął Marcina Kozę za czuprynę... wreszcie upadł potym przyszedł Janczorek y rozwadził ich, potym poszliśmy do Leybusia Skrzeskiego [?] tam mu Maciey Latoszowicz piwem w oczy, on mu odpowiedział albo ia to kurwa y wołali na się ty kołtarzu a Koza wymawiał na Macieja Latoszowicza o snopki Pana Lenczowskiego tam że my posiedzieli y iuż idąc do domu dogonił go w bramie y tam mu dał w gębę Marcinowi potym za bramę się wyprowadzili y tam się bili alem ia iuż niewidział tylkom słyszał co Zofia wołała gwałtu.\n"
            "2dus Testis Szczepan Guz zeznał żem nie słyszał z czego im poszło ieno widział y na tom przyszedł kiedy się bili, y com widział że mu oczy zalał piwem y wołał na niego ty kołtarzu a Marcin wołał o snopki Pana Lenczowskiego.\n"
            "Sub Eodem Actu\n"
            "Po wysłuchaney Inkwizycyi o pobicie y zadanie złodzieystwa Marcin Koza Maciejowi Latoszowiczowi o snopki Pana Lenczowskiego którego to zadania złodzieystwa to pobicie między niemi stało się. Otóż zadanie tychże snopków daie Sąd dyllacyi do piątku przyszłego aby Marcin Koza na dowód miał świadków na termin wyżey wyrażony.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Sanctae Catharinae Virginis et Martyris Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Franciszek Potokowicz Burmistrz kraśnicki y Jadwiga małżonka iego solennie z wielkim żalem protestowali się przeciw Uczciwemu Maciejowi Frudze iż on zapomniawszy boiaźni Bożey y miłości bliźniego protestantom małżonkom po kilka razy napaść daie y małżonkę protestantową za włosy zruciwszy nakrycie z głowy targał y policzek dał od którego uderzenia na policzku... sini y krwią zaszły zaś protestanta na głowę... od uderzenia za włosy o co iterum atque iterum protestuią się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "34",
        "pagina": "pag. 15",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Maciej Fruga (Uczciwy, reprotestant); Franciszek Potokowicz (Sławetny, Burmistrz, obwiniony) z małżonką; "
            "Antoni Szulciński (Uczciwy, protestant); Wojciech Potokowicz (Sławetny, Cechmistrz kunsztu szewskiego, obwiniony); "
            "Michał Pefsoniak (Sławetny, protestant); Adam Pefsoniak (Sławetny, protestant); Wawrzyniec Pefsoniak (protestant)"
        ),
        "kategoria": "Reprotestacja Frugi vs burmistrz Potokowicz / Protestacje Szulcińskiego i braci Pefsoniaków przeciw cechmistrzowi W. Potokowiczowi",
        "opis_sprawy": (
            "1) Reprotestacja Uczciwego Macieja Frugi przeciw Sławetnemu Franciszkowi Potokowiczowi Burmistrzowi (o pobicie przez burmistrza i jego żonę za słowa: 'Panie Burmistrzu bądź Waszeć łaskawy abyś Waszeć dał za dusze zmarłych tych Sukcessów w których Waszeć chałupie siedzisz'). "
            "2) Protestacja Uczciwego Antoniego Szulcińskiego przeciw Sławetnemu Wojciechowi Potokowiczowi cechmistrzowi kunsztu szewskiego o policzkowanie i targanie za czuprynę za próbę apelacji do sądu. "
            "3) Protestacja Sławetnych Michała, Adama i Wawrzyńca Pefsoniaków przeciw cechmistrzowi Wojciechowi Potokowiczowi o bezprawne wezwanie do cechu, bicie obyczajami po grzbiecie i piersiach, wyrywanie włosów oraz podbicie oka Adamowi (`Feria Quarta ante Festum S. Catharinae 1745`)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "15.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami Wójtowskiemi przysięgłemi kraśnickiemi osobiście stanąwszy Uczciwy Maciej Fruga z wielkim żalem reprotestował się przeciw Sławetnemu Franciszkowi Potokowiczowi iż on reprotestantowi w roku przeszłym dał pięścią w piersi aż na... długi w znak upadł, a teraz dnia wczorayszego reprotestantowi dał dwa policzki y z żoną swoią pochwyciwszy za czuprynę włożyli tenże reprotestant prezentował nos zakrwawiony y nad iagodą raz do krwi z skóry zbity, na szyi drapów y w tyle głowy drapów pięć, y włosy y kołtuny z głowy oderwali na karku uszkodzenie że mu karku nadwerężyli, które to pobicie z tey mowy stało się że reprotestant rzekł do pomienionego Franciszka Potokowicza: Panie Burmistrzu bądź Waszeć łaskawy abyś Waszeć dał na... za dusze zmarłych tych sukcessorów w których Waszeć chałupie siedzisz o które słowa sprzeciwił się y za temi słowami zaraz policzki dawał y bił. O co iterum atque iterum reprotestant reprotestuie się.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem osobiście stanąwszy Uczciwy Antoni Szulciński solennie się z wielkim żalem protestował przeciw Sławetnemu Wojciechowi Potokowiczowi Cechmistrzowi kunsztu szewskiego który niemaiąc słuszney racyi do protestanta bez miłosierdzia kazał policzkować y za czuprynę włożyć niedosyć na tym do trzeciego razu potładali y bili obyczaiami o co iterum atque iterum protestuie się na co ma świadectwo że chciał apelować do sądu y za to go kazał Pan Cechmistrz policzkować y bić.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Catharinae Virg. et Mar. Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetni Michał Adam y Wawrzyniec Pefsoniakowie z wielkim żalem solennie się protestowali przeciw Sławetnemu Wojciechowi Potokowiczowi Cechmistrzowi kunsztu szewskiego który pozbrawszy protestantów do cechu bez żadnego Prawa y Sądu pomieniony Pan Cechmistrz kazał policzkować y krwawić tym się niekontentuiąc ze krwi kazawszy pocierać po tym tychże protestantów niemiłosiernie bez liczby plagi obyczaiami po trzy razy po plecach y piersi pognietli włosy z głowy oberwali. Adamowi Pefsoniakowi oko lewe podbili od którego podbicia sinie opuchło y krwią zaszło..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "35",
        "pagina": "pag. 15v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wawrzyniec Pefsoniak (protestant); "
            "Eliasz Moskowicz (Niewierny, aktor); Jan Młynarz Podmłyński (Jan Szubartowski, Uczciwy, pozwany); "
            "Berek Markowicz (Niewierny, aktor); Franciszek Goździk [Kosik?] (Sławetny, kowal?, pozwany); "
            "Wojciech Potokowicz (Sławetny, Cechmistrz kunsztu szewskiego, manifestant); Michał Grymuza (Sławetny, Vice-Cechmistrz, manifestant); Antoni Szulciński (Uczciwy, obwiniony)"
        ),
        "kategoria": "Spór Eliasza Moskowicza vs Jan Młynarz o żyto / Dekret Berka Markowicza vs Franciszek Goździk / Manifestacja cechmistrzów vs Szulciński",
        "opis_sprawy": (
            "1) Dokończenie protestacji Wawrzyńca Pefsoniaka (opuchnięta i zaszła krwią twarz). "
            "2) Sprawa Niewiernego Eliasza Moskowicza przeciw Uczciwemu Janowi Młynarzowi Podmłyńskiemu o półkorca żyta powierzonego do zmielenia (dylacja do tygodnia na oddanie półkorca mąki pytlowej). "
            "3) Dekret w sprawie Niewiernego Berka Markowicza przeciw Sławetnemu Franciszkowi Goździkowi [Kosikowi?] o `39 zł` długu (pozwany wyliczał odrobienie robotą kowalską na `17 zł 5 gr`; sąd nakazał zapłacić połowę długu `5 zł 15 gr 2 szel.` za dwie niedziele). "
            "4) Początek manifestacji Sławetnego Wojciecha Potokowicza cechmistrza i Michała Grymuzy vice-cechmistrza kunsztu szewskiego przeciw Uczciwemu Antoniemu Szulcińskiemu o znieważenie praw cechowych i nazwanie Michała Grymuzy złodziejem (`Feria Sexta post Festum S. Catharinae 1745`)."
        ),
        "kwoty_i_podatki": "Półkorca mąki pytlowej; 39 zł -> odrobione 17 zł 5 gr -> zasądzone 5 zł 15 gr 2 szel.",
        "transkrypcja": (
            "15v\n"
            "...po krzyżu Wawrzyniec Pefsoniak prezentował uderzoną twarz od play sinią y krwią zaszłą o co iterum atque iterum ciż protestanci protestuią się.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Eliaszem Moskowiczem Aktorem a Pozwanym Uczciwym Janem Młynarzem Podmłyńskim oto ratione półkorca żyta które na fundum idąc Pozwany przez Miasto wziął od Aktora do zmielenia na pytel na swóy wóz y iako Młynarzowi oddał do rąk iego, czego Pozwany nie neguie mówiąc żem wziął ale niewiem gdzie się podziało gdyżem nazaiutrz wyiechał po kamienie za Wisłę. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu aby oddał Aktorowi półkorca mąki pytlowaney od Aktu dzisieyszego za tydzień a ponieważ zaś Pozwany zeznaje że ten worek w którym było żyto ledaco był y ledwo co się zawiązało żyto w nim więc ma Aktorowi... ten iż mąkę oddać na termin wyżey wyrażony.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Berkiem Markowiczem Aktorem a Pozwanym Sławetnym Franciszkiem Goździkiem [Kosikiem?] oto ratione długu zło: trzydziestu y groszy dziewiętnastu a Pozwany swym regestrem pokazał że odrobił robotą kowalską zło: siedmnaście y groszy pięć co robota Pozwanego przewyższa dług Aktorów na które kilka złotych Pozwany zabiera się na przysięgę. Sąd między stronami sprawy wyrozumiawszy widząc być Pozwanego podupadłym na fortunie tedy unikaiąc obrazy Pana Boga a do tego że ten dług iest od kilkunastu lat a lubo pozwany zabiera się do Juramentu iednak Sąd mu nienaznacza przysięgi ale nakazuie aby per medium tego długu zapłacił Pozwany Aktorowi to iest aby oddał od Aktu dzisieyszego za niedziel dwie zło: pięć groszy dziewięć szelągów dwa a inquantum by nieoddał Pozwany na termin wyżey wyrażony to go będzie wolno Aktorowi za pozwoleniem Urzędnym pograbić.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Catharinae Virg. et Mart. Proxima Anno Dni 1745\n"
            "Przed Urzędem osobiście stanąwszy Sławetni Wojciech Potokowicz Cechmistrz kunsztu szewskiego y Michał Grymuza Vice Cechmistrz manifestowali się przeciw Uczciwemu Antoniemu Szulcińskiemu że w cechu będący prawie... w braci zadawał że ten to zrobił y ukradł na wóz na gospodzie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "36",
        "pagina": "pag. 16",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Cechmistrz); Michał Grymuza (Vice-Cechmistrz); Antoni Szulciński (Uczciwy, aktor); "
            "Michał Pefsoniak (Uczciwy, aktor); Adam Pefsoniak (Uczciwy, aktor); Wawrzyniec Pefsoniak (Uczciwy, aktor); "
            "Maciej Latoszowicz (Sławetny, manifestant); Marcin Koza (Uczciwy, obwiniony); "
            "Jędrzej Jankowicz (Sławetny, 1mus Testis); Augustyn Jazdzyk (brat młodszy w cechu); Antoni Okoń (obwiniony o bicie); Panowie Cechmistrzowie (wzm.)"
        ),
        "kategoria": "Dylacja cechu szewskiego / Manifestacja Latoszowicza vs Koza / Inkwizycja w sprawie bójki w cechu szewskim",
        "opis_sprawy": (
            "1) Dokończenie manifestacji przeciw Szulcińskiemu (zarzut nazwania Michała Grymuzy złodziejem). "
            "2) Dylacja do środy w sprawie Pefsoniaków i Szulcińskiego przeciw cechmistrzowi Wojciechowi Potokowiczowi (bo cechmistrzowie zajęci są jarmarkiem). "
            "3) Manifestacja Sławetnego Macieja Latoszowicza przeciw Marcinowi Kozie o niestawienie świadka z Wilkołaza w sprawie o snopki. "
            "4) Inkwizycja z instancji Antoniego Szulcińskiego oraz Michała, Adama i Wawrzyńca Pefsoniaków (`Feria Quarta post Festum S. Andreae 1745`): 1mus Testis Sławetny Jędrzej Jankowicz zeznał, że przy składce na schyłek braterski w domu cechmistrza Antoni Okoń uderzył w twarz Michała i Adama Pefsoniaków, a następnie z rozkazu cechmistrzów zamykano skrzynkę i bito Szulcińskiego (dokończenie na #37)."
        ),
        "kwoty_i_podatki": "Składka braterska do skrzynki cechowej (1 grzywna)",
        "transkrypcja": (
            "16.\n"
            "...oycu zmarłym Manifestantów Michała Grymuza gadał że był złodziey na co Manifestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Pefsoniakami y Uczciwym Antonim Szulcińskim Aktorami a Pozwanym Sławetnym Wojciechem Potokowiczem Cechmistrzem kunsztu szewskiego oto ratione pokrwawienia pobicia y za włosy włóczenia w cechu w tey sprawie daie Sąd dyllacyi do środy przyszłey ponieważ teraz Panowie Cechmistrzowie około swych rzemieślników są zatrudnieni skarżąc na tę sprawę zaproszeni będą z obydwu stron pomieniony zaś Sławetny Wojciech Potokowicz ma stanąć bez pozwu na wyżey pomieniony termin Aktorowie maią świadectwo stawić z kąd się ta Akcya wszczęła.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Maciey Latoszowicz manifestował się przeciw Uczciwemu Marcinowi Kozie iż będąc temu Dekretowi nakazano ażeby na dzisieyszy termin stawił na dowód świadectwo iako... Manifestant M... z pola brał na któren termin Koza sam niestanął ani świadectwa niestawił o co się Manifestant iterum atque iterum manifestuie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1745to\n"
            "Na Instancyą Uczciwych Antoniego Szulcińskiego Michała Adama y Wawrzyńca Pefsoniaków wysłuchana iest Inkwizycya:\n"
            "1mus Testis Sławetny Jędrzej Jankowicz tacto pectore zeznał iż udawaiący się do cechu Augustyn Jazdzyk któremu był za opiekuna Antoni Szulciński, potym prawa wynieśli do komory do stołu osobnego y kazali Antoniemu Szulcińskiemu na swoie mieysce, tam się odezwał Szulciński do Michała Pefsoniaka tylkom niesłyszał o co, potym wyszedłszy z stoła Antoni Okoń y dał policzek Michałowi Pefsoniakowi na ten policzek nic mu nierzekł ale się odezwał Adam Onże w tym razie uderzył Adama w gębę, potym rzekł Michał do Szulcińskiego bój że się Boga coś my iuż potępieni a ty nad nami wygrywasz a tyś sam niepewny coś... pogotował y nas prosisz na nie. W tym Panowie Cechmistrze..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "37",
        "pagina": "pag. 16v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jędrzej Jankowicz (1mus Testis); Augustyn Jazdzyk (2dus Testis); Antoni Szulciński; Michał, Adam i Wawrzyniec Pefsoniakowie; Antoni Okoń; Jan Okoń; "
            "Wojciech Potokowicz (Starszy Cechmistrz); Michał Grymuza (Młodszy Cechmistrz)"
        ),
        "kategoria": "Inkwizycja w sprawie bójki w cechu szewskim (c.d.) / Początek dekretu Szulcińskiego i Pefsoniaków vs Cechmistrze",
        "opis_sprawy": (
            "1) Dokończenie zeznań Sławetnego Jędrzeja Jankowicza oraz zeznania 2dus Testis Augustyna Jazdzyka o wyprowadzeniu Szulcińskiego i braci Pefsoniaków z izby cechowej, wywleczeniu za czuprynę z powrotem i pobiciu na stołku obyczajami, gdy Antoni Okoń i Jan Okoń także bili (przy czym cechmistrzowie nie rozkazali Okoniowi bić). "
            "2) Początek dekretu w sprawie Antoniego Szulcińskiego oraz Michała, Adama i Wawrzyńca Pefsoniaków przeciw Starszemu i Młodszemu Cechmistrzom kunsztu szewskiego o pobicie w cechu bez schyłku braterskiego (dylacja do piątku na okazanie kopii praw cechowych)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "16v\n"
            "...uważyli sobie kazali Szulcińskiemu przed stół wyniść. Potym te Prawa wynieść z komory, iako wyniósłszy Prawa kazali na ustęp Szulcińskiemu y Pefsoniakom. Z ustępu przyszedłszy Szulcińskiemu Panowie Cechmistrze kazali konia wystawić bez schyłku braterskiego nieradzący się ich y karę odnieść, potym znowu Michała na Michale Adama na ostatku Wawrzyńca któren spał na łóżku słyszał kiedy się przemawiali, tylko się w ten czas ocucił kiedy go bito którego także położyli y bili. W tym Szulciński podziękowawszy poszedł we drzwi, y kazali Panowie Cechmistrze na powtór wziąć go potym wzięli za czuprynę z biczach y obyczaiem wciągnęli do izby którego to przyprowadziwszy powtórnie dziękował Panom Cechmistrzom, położyli się na stołku mówiąc coś ci mnie zdrowia zbawili dobić mnie do ostatka potym u tego stołka nogi się ułamały na którym stołku siedziało nas braci trzech, ale iuż powtórnie niebili, y w prędce wszyscy bracia rozeszli się. A to się zaś tycze że bił Antoni Okoń y policzkował tego mu Panowie Cechmistrzowie nierozkazywali.\n"
            "2dus Testis Augustyn Jazdzyk zeznał że ia udaiący się podpił sobie tylkom to widział że Jan Okoń wziąwszy Szulcińskiego za włosy y wepchnął go do izby, wybiegłszy Jan Okoń do sieni dał mu w gębę y za kark ia rzeknąwszy a wonże tam z tymi poczciwemi... kucharz y tam siedziat... y tam niewiem co się w izbie działo.\n"
            "Actum Crasnicij Coram Officio Composito sub Actu Superiori\n"
            "W sprawie y Akcyi między Uczciwemi Antonim Szulcińskim Michałem Adamem y Wawrzyńcem Pefsoniakami Aktorami a Pozwanemi Sławetnemi Wojciechem Potokowiczem y Michałem Grymuzą Starszym y Młodszym Cechmistrzami kunsztu szewskiego oto ratione pobicia Aktorów w cechu A ponieważ pokazało się z Inkwizycyi że Panowie Cechmistrzowie bez schyłku braterskiego kazali karać Aktorów zaczym Sąd w tey sprawie daie dyllacyi do Piątku blisko przyszłego do pokazania kopii praw iako ie maią opisane dla informacyi Sądu czyli się godzi sądzić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "38",
        "pagina": "pag. 17",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Cechmistrz, instancyonujący / pozwany); Michał Grymuza (Cechmistrz, pozwany); "
            "Michał Pefsoniak (1mus Testis / aktor); Adam Pefsoniak (aktor); Wawrzyniec Pefsoniak (aktor); Antoni Szulciński (aktor); "
            "Augustyn Jazdzyk (wzm.); Antoni Okoń (obwiniony / pozwany); Piotr Potokowicz (Sławetny, 2dus Testis)"
        ),
        "kategoria": "Inkwizycja cechmistrza W. Potokowicza (zeznania Michała Pefsoniaka i Piotra Potokowicza) / Spór w cechu szewskim",
        "opis_sprawy": (
            "1) Dokończenie dylacji do piątku na okazanie praw cechowych. "
            "2) Inkwizycja z instancji Sławetnego Wojciecha Potokowicza cechmistrza kunsztu szewskiego (`Feria Sexta post Festum S. Andreae 1745`): 1mus Testis Michał Pefsoniak zeznał szczegółowo o wpłacie przez Augustyna Jazdzyka 2 grzywien (1 dla cechmistrzów, 1 dla braci), wezwaniu Adama Pefsoniaka o zwrot 3 grzywien braciom, o wtrąceniu się Antoniego Okonia, który uderzył Adama w gębę i wywołał gniew Szulcińskiego; 2dus Testis Piotr Potokowicz potwierdził, że nie było schyłku braterskiego do ukarania Szulcińskiego i Pefsoniaków. "
            "3) Początek ostatecznego dekretu przeciw cechmistrzom i Antoniemu Okoniowi (dokończenie na #39)."
        ),
        "kwoty_i_podatki": "2 grzywny (wpisowe Augustyna Jazdzyka); 3 grzywny (dług Adama Pefsoniaka wobec braci)",
        "transkrypcja": (
            "17.\n"
            "...Cechmistrzów sądzić tego y kazać karać bez schyłku braterskiego Sąd poinformowawszy się z kopii Praw do finalnego skutku tę sprawę przyprowadzi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1745\n"
            "Na Instancyą Sławetnego Wojciecha Potokowicza Cechmistrza kunsztu szewskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Michał Pefsoniak tacto pectore recognovit iż ia będący w cechu na ten czas Brat imieniem nazwany Augustyn Jazdzyk udawał się do cechu y według Prawa oddał należytość to iest grzywien dwie iednę na Panów Cechmistrzów a drugą na Panów Braci, strony to Bracia podzielili tę grzywnę. Cechmistrze do Braci rzekli dać trzy grzywny Adamowi Pefsoniakowi a Bracia zaś odpowiedzieli za co mamy dawać jeszcze on nam powinien dać na które Braci mówił Adam Pefsoniak Panowie Bracia będę cię wasz zastał teraz niemam gdyżem nierobił, ale iak zarobię to oddam, y w tym się poczęli zamawiać, więc rzekł Pan Cechmistrz młodszy zatkay... chłopcze gębę, na ten czas młodszego niebyło, skoczywszy Antoni Okoń zamiast zatkania dał mu policzek po kilka razy, Antoni Szulciński siedząc za stołem począł się cieszyć z bicia Adamowego mówiąc te słowa dobrze wam tak iak bracia swoich kilka złotych... powinniscie u drzwi stać, ia nie rzekłem do niego to się z... bidy uciey se a ty sam tenże iest ponury coś za któremi słowami Pan Cechmistrz począł mówić cicho tego niebędzie, potym Szulciński na dwor chciał wyniść a Pan Cechmistrz rzekł łapay go młodszy y złapawszy do izby wciągnęli konia wystawili y obyczaiem bili po trzy razy Wawrzyńca, potym nas z Adamem, a Szulcińskiego po dwa razy do izby wciągali ale tylko raz bili.\n"
            "2dus Testis Sławetny Piotr Potokowicz zeznał będący pytany od Sądu czyli był braterski schyłek aby byli karani wyżey pomienieni Antoni Szulciński y trzech braci Pefsoniaków, odpowiedział że niebyło schyłku żadnego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Antonim Szulcińskim Michałem Adamem y Wawrzyńcem Pefsoniakami Aktorami sprawy a Pozwanemi Sławetnym Wojciechem Potokowiczem... y Uczciwym Antonim Okoniem oto ratione pobicia Aktorów..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "39",
        "pagina": "pag. 17v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Antoni Szulciński (aktor); Michał, Adam i Wawrzyniec Pefsoniakowie (aktorzy); "
            "Wojciech Potokowicz (Cechmistrz, pozwany); Antoni Okoń (pozwany); "
            "Dawid Rzeźnik (Niewierny, aktor); Michał Grymuza (Sławetny, pozwany); "
            "Łukasz Trzeczowski (Uczciwy, poręczyciel); Szymon Trzeczowski (brat Łukasza); Jan Liszka [Lisiak?] (Uczciwy)"
        ),
        "kategoria": "Wyrok na cechmistrza W. Potokowicza (wosk do ołtarza św. Anny) i apelacja do Trybunału Zamoyskiego / Dekret Dawida Rzeźnika vs Grymuza",
        "opis_sprawy": (
            "1) Dokończenie dekretu w sprawie cechu szewskiego: sąd uznał, że cechmistrz W. Potokowicz ukarał braci bez schyłku braterskiego wbrew artykułom cechowym, skazał go na oddanie wosku do ołtarza św. Anny (po 1 grzywnie?) oraz po 2 grzywny każdemu z aktorów, 2 grzywny sądowi i 2 dni więzienia, a Antoniego Okonia na 2 grzywny do ołtarza św. Anny (2 funty wosku?), 3 grzywny sądowi i 3 dni więzienia oraz przeprosiny. Po przeczytaniu dekretu cechmistrz **apelował do Najwyższych Sądów Trybunału Zamoyskiego**. "
            "2) Dekret Niewiernego Dawida Rzeźnika przeciw Sławetnemu Michałowi Grymuzie o `13 zł` za towar (spłata w 2 ratach po 6 zł 15 gr po św. Tomaszu i po Trzech Królach). "
            "3) Rękojmia Uczciwego Łukasza Trzeczowskiego za brata swego Szymona, że odda Janowi Liszce 15 łokci płótna zgrzebnego przed Bożym Narodzeniem."
        ),
        "kwoty_i_podatki": "Wosk do ołtarza św. Anny + grzywny (2 grzywny aktorom, 2/3 grzywny sądowi); 13 zł (2 x 6 zł 15 gr); 15 łokci płótna",
        "transkrypcja": (
            "17v\n"
            "własney racyi popełnioney niebyło na ten czas aby byli karani, y iako się z Inkwizycyi pokazało że bez schyłku braterskiego kazał onych Aktorów położyć Pan Cechmistrz do którego bicia naywiększym motorem był Antoni Okoń gdyż Pan Cechmistrz nakazał nie temu ale młodszemu aby zatkał czapką gębę Aktorowi a on zamiast zatkania policzkował y krwawił, czego był Pan Cechmistrz powinien bronić y niedopuszczać policzkować oczy podbiiać y krew rozlewać. Sąd między stronami sprawy wyrozumiawszy y one skonfrontowawszy tudzież z Inkwizycyi przesłuchawszy a ponieważ w szóstym punkcie praw swoich iest opisano aby żadnego brata cechowego za iaki kolwiek występek popełniony niebył karany bez schyłku braterskiego za które nieobserwowanie praw y popędliwość ma dać Pan Cechmistrz wosku do Ołtarza Anny Świętey funtów dwa y Aktorom każdemu na osobę za cierpliwość koszta zło: y koszta prawne po grzywien dwie, Sądowi grzywien dwie y w więzieniu dwie nocy aby siedział z którego zaś niema schodzić poko według Dekretu zadość nieuczyni. Antoni zaś Okoń że naywiększym był motorem do tego bicia gdyż był y policzkował z ukorwieniem za to ma dać tychże których policzkował po grzywien dwie do Ołtarza Anny Świętey wosku funtów dwa Sądowi grzywien trzy y więzienia trzy dni siedzieć. Ci zaś Pozwani iako to Pan Cechmistrz ma przez dwóch Braci Cechowych przy kongregacyi Braci Wszystkich przeprosić Aktorów, a Antoni Okoń sam swoią osobą przeprosić Aktorów każdego z osoby. Po przeczytaniu tego Dekretu Appellował Pan Cechmistrz do Naywyższych Sądów Trybunału Zamoyskiego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Dawidem Rzeźnikiem Aktorem a Pozwanym Sławetnym Michałem Grymuzą oto ratione złotych trzynaście za towar któren dług Pozwany iest dawno winnym Sąd nakazuie Pozwanemu aby dwiema ratami ten dług oddał po złotych sześć y po groszy piętnaście iedną ratę po świętym Tomaszu nazaiutrz a drugą ratę nazaiutrz po świętych Trzech Królach.\n"
            "Sub Eodem Actu\n"
            "Uczciwy Łukasz Trzeczowski ręczył za Szymona brata swego iako odda Janowi Liszce [Lisiakowi?] płótna zgrzebnego łokci piętnaście przed świętami Bożego Narodzenia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "40",
        "pagina": "pag. 18",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Leyba Mojżeszowicz (nieboszczyk); Leybusiowa Wdowa (Niewierna, zbywczyni); Kupidyn (wzm.); Herszek Lewkowicz (Niewierny, nabywca) z żoną Rifką; "
            "Franciszek Potokowicz (Burmistrz); Grzegorz Pilaszkiewicz (Burmistrz); Jan Morel (ławnik); Andrzej Sadłowski (pisarz); Wojciech Płaza (sługa miejski); "
            "Chaimek Moskowicz (Niewierny, obywatel kraśnicki, aresztujący); Rubin Leybusiowicz (Niewierny, obywatel kraśnicki, aresztujący); Rabin Kraśnicki (wzm.); "
            "Sebastian Chmiel (pracowity, protestant); Maciej Latoszowicz (Sławetny, obwiniony); Antoni Szulciński (obwiniony); Marcin Morel (obwiniony); Łukasz Maculon (obwiniony)"
        ),
        "kategoria": "Intromisja na plac Ząmbkowski na ul. Lubelskiej (50 zł) / Areszt Chaimka i Rubina do Rabina Kraśnickiego / Protestacja Chmiela o pobicie",
        "opis_sprawy": (
            "1) Intromisja na plac pusty w ulicy Lubelskiej za wrotami leżący nazwany *Ząmbkowski* po nieboszczyku Leybie Mojżeszowiczu, sprzedany przez Niewierną Leybusiową wdowę Niewiernemu Herszkowi Lewkowiczowi i jego żonie Rifce za `50 zł` (`Feria Quinta in Vigilia Festi Immaculatae Conceptionis BMV 1745`, przy burmistrzach Franciszku Potokowiczu i Grzegorzu Pilaszkiewiczu, ławniku Janie Morelu, pisarzu Andrzeju Sadłowskim i słudze Wojciechu Płazie). "
            "2) Areszt założony przy intromisyi przez Niewiernych Chaimka Moskowicza i Rubina Leybusiowicza, aby nie wydawać skryptu z Urzędu do czasu rozsądzenia u **Rabina Kraśnickiego** z Herszkiem Lewkowiczem. "
            "3) Protestacja pracowitego Sebastiana Chmiela przeciw Sławetnemu Maciejowi Latoszowiczowi i jego pomocnikom (Antoni Szulciński, Marcin Morel, Łukasz Maculon) o pobicie pod okiem, na nosie i rzucanie o ziemię (`Feria Quinta post Festum Immaculatae Conceptionis BMV 1745`)."
        ),
        "kwoty_i_podatki": "50 zł (plac Ząmbkowski na ul. Lubelskiej)",
        "transkrypcja": (
            "18.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi in Vigilia Festi Immaculatae Conceptionis Beatissimae Mariae Virginis Proxima Anno Domini 1745to\n"
            "Intromissya do placu pustego w Ulicy Lubelskiey za wrotami leżącego nazwanym to placu nazwanym Ząmbkowskim a quondam od Leyby Mojżeszowicza kupionym Niewierna Leybusiowa Wdowa, Niewiernemu Herszkowi Lewkowiczowi y Rifce małżonce iego y ich sukcessorom za summę złotych polskich pięćdziesiąt przedała dała darowała y wiecznemi czasy zrezygnowała łokci ośm na szerokość w tymże placu na długość zaś od okopu podewnia tak długo iak izba iest też y komora zbudowana iest pomienionego Herszka Lewkowicza na którey intromissyi byli Sławetni Mężowie Franciszek Potokowicz Grzegorz Pilaszkiewicz Burmistrze Jan Morel Ławnik Andrzej Sadłowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Wojciecha Płazę Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierni Chaimek Moskowicz y Rubin Leybusiowicz Obywatele Kraśniccy aresztowali iak na plac podczas obwoływania intromissyi tak y w Urzędzie Oboygim aby na ten plac żadnego skryptu niewydawać z ksiąg mieyskich poko się nie rozsądzą u Rabina Kraśnickiego ciż pomienieni z Herszkiem Lewkowiczem.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Immaculatae Conceptionis B.M.V. Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy pracowity Sebastyan Chmiel z wielkim żalem protestował się przeciw Sławetnemu Macieiowi Latoszowiczowi który protestantowi pokazał takowe razy nad okiem lewym dwa rany do krwi z skóry zbitych na samey brwi o... niepodbite y krwią zaszłe na nosie drapów dwa małych... na policzku prawym znak... tenże protestant na szyi y na głowie użalił się że za czuprynę włożyli a kułakami bili pomieniony Latoszowicz z pomocnikami swoimi z Antonim Szulcińskim y Marcinem Morelem y Łukaszem Maculonem."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "41",
        "pagina": "pag. 18v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Józef Koza (Uczciwy, aktor); Jan Szubartowski (Uczciwy, pozwany); "
            "Sebastian Chmiel (pracowity, aktor); Maciej Latoszowicz (Sławetny, pozwany); "
            "Franciszek Potokowicz (Sławetny, instancyonujący / aktor); Piotrowa Potokowiczowa (Sławetna, 1mus Testis); Maciej Fruga (Uczciwy, pozwany); Franciszkowa Potokowiczowa (żona Franciszka)"
        ),
        "kategoria": "Dylacja Józefa Kozy vs Szubartowski / Dylacja Chmiela vs Latoszowicz / Inkwizycja i sprawa Franciszka Potokowicza vs Maciej Fruga",
        "opis_sprawy": (
            "1) Dylacja do dnia jutrzejszego w sprawie Uczciwego Józefa Kozy przeciw Uczciwemu Janowi Szubartowskiemu o zagrabienie tatarki (świadek: żona aktora w sprawie usypania worka ludzkiego zboża we młynie, `Feria Sexta post Festum Immaculatae Conceptionis BMV 1745`). "
            "2) Dylacja do środy w sprawie pracowitego Sebastiana Chmiela przeciw Sławetnemu Maciejowi Latoszowiczowi o pobicie na gospodzie. "
            "3) Inkwizycja z instancji Sławetnego Franciszka Potokowicza przeciw Maciejowi Frudze: Sławetna Piotrowa Potokowiczowa zeznała o kłótni o sukcesorów chałupy, dwukrotnym spoliczkowaniu Frugi przez Potokowicza oraz rzuceniu się Frugi na Franciszkową Potokowiczową (ciągnięcie za włosy od szynkwasu do komina)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "18v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Immaculatae Conceptionis Gloriosissimae Mariae Virginis Proxima Anno Domini 1745\n"
            "W sprawie y Akcyi między Uczciwym Józefem Kozą Aktorem a Pozwanym Uczciwym Janem Szubartowskim oto ratione zagrabienia tatarki którey Pozwany zagrabił z tey racyi że ma na to świadka iako Aktorowa żona mieląc we młynie usypała z worka ludzkiego zboża którego świadka ma pozwany stawić na dzień iutrzeyszy sam też Pozwany na termin iutrzeyszy ma stanąć bez pozwu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Pracowitym Sebastianem Chmielem Aktorem a Obwinionym Sławetnym Macieiem Latoszowiczem oto ratione pobicia się między sobą na gospodzie. W tey sprawie daie Sąd dyllacyi do środy przyszłey aby strony obiedwie stawiły świadectwo na termin wyżey wyrażony.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Franciszka Potokowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "Sławetna Piotrowa Potokowiczowa zeznała żem niesłyszała z czego się między niemi stała okazya tylkom to słyszała że mówił Franciszek Potokowicz do Macieia Frugi czyś ty sukcessor tey chałupy a Fruga odpowiedział że ia za tym słowem dał mu Franciszek Potokowicz policzek, potym znowu niewiem iakiemi słowami przemówili się y za temi słowami skoczywszy po drugi raz dał mu policzek y u trzeciego razu policzka dawał Frudze sama zaś Franciszkowa... ty kurwo... słowami wziął za włosy y ciągnął od szynkwasu aż do kołka izby powtórnie u komina dał iey w gębę aż na ziemię upadła y za włosy pochwycił y ciągnął.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione pobicia się na gospodzie. W tey sprawie daie Sąd dyllacyi do środy przyszłey ażeby Aktorowana strona swoie świadectwo stawiła z czego się ta okazya między niemi wszczęła tym też pozwany ma stanąć bez pozwu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "42",
        "pagina": "pag. 19",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Szubartowski (Uczciwy, aktor); Józef Koza (Uczciwy, pozwany) z małżonką; "
            "Wojciech Składka [Składnik?] (pracowity, aktor) z córką Maryną; Jakub Troyczak (nieboszczyk, ojciec?); Antoni Troyczak (Uczciwy, pozwany); "
            "Piorunowa Żydówka [Pieronowa?] (Niewierna, aktorka); Maciej Fruga (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret Szubartowskiego vs Koza (przysięga o zboże we młynie) / Dekret Wojciecha Składki vs Antoni Troyczak / Sprawa Piorunowej Żydówki vs Fruga",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Jana Szubartowskiego przeciw Uczciwemu Józefowi Kozie i małżonce o podejrzenie usypania 2 kwart? zboża ludzkiego we młynie (`Die Sabbathi post Festum Immaculatae Conceptionis BMV 1745` — sąd nakazał pozwanej przysiąc na rodał/w rotę przysięgi, że nie usypywała cudzego zboża, a zboże pozostaje u aktora). "
            "2) Dekret w sprawie pracowitego Wojciecha Składki [Składnika?] i córki jego Maryny przeciw Uczciwemu Antoniemu Troyczakowi o kwaterę pola po nieboszczyku Jakubie Troyczaku i zwrot wiana/odzieży (`Feria Quarta post Festum S. Luciae 1745` — sąd nakazał pozwanemu oddać Marynie wóz i wszystkie rzeczy wniesione oraz zakazał pociągać ją do długów ojca). "
            "3) Początek sprawy Niewiernej Piorunowej Żydówki przeciw Uczciwemu Maciejowi Frudze o `6 zł` długu (dokończenie na #43)."
        ),
        "kwoty_i_podatki": "6 zł (dług Frugi u Piorunowej Żydówki)",
        "transkrypcja": (
            "19.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Immaculatae Conceptionis Gloriosissimae Mariae Virginis Proxima Anno Dni 1745to\n"
            "W sprawie y Akcyi między Uczciwym Janem Szubartowskim Aktorem a Pozwanym Uczciwym Józefem Kozą y małżonką iego oto ratione że iakoby miała Pozwanego żona mielący we młynie ludzkiego zboża 2 kwarty usypać czego się Pozwani zapieraią y mówią że nie iesteśmy tego uczynkami mówiąc że to bałotowowa która świadczyła że to z złości. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu aby w przyszłą środę przysięgli w tę rotę przysięgi iako mielący swoie zboże we młynie żadnego ludzkiego zboża z worków nieubierała ani usypowała po wykonanym Juramencie niemaią mieć iuż żadney napaści ani zadawania złodzieystwa to zaś zboże które ma u siebie Aktor aby oddał Pozwanemu dziś.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Luciae Virginis Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między pracowitym Wojciechem Składką [Składnikiem?] y Maryną córką iego Aktorami po nieboszczyku Jakubie Troyczaku Aktorami a Pozwanym Uczciwym Antonim Troyczakiem oto ratione że ma Aktorka testamentem zapisano od nieboszczyka męża swego kwaterę pola z połowicy... w którey żyta staiło dwoie które żyto Aktorka zebrała y zasiała na zimę, zaś Aktorka przez... w półroczu to dała iey Pozwany na swą stronę tatarki stayko. Teraz zaś Aktor żali się z córką swoią na Pozwanego że przed ludźmi powiada że iakoby miała wynosić z domu iako y w oczy w domu mówi że prosiętom świnie mięso daie. A ponieważ Aktor z córką swoią upraszaią Sądu mówiąc że lubo no człowiek podupadły ale ia córki swoiey niewyręczę a do tego y córka iego unika iakiey napotym napaści od Pozwanego więc Sąd stosuiąc się do Testamentu y w niczym go niekasuiąc Pozwanemu nakazuie ażeby iey wóz oddał y wszystkie rzeczy co tylko wniosła w dom tak bydła iako też odzienia, o kwaterze zaś pola którą Sąd na dalszy czas odkłada zapatruiąc się iako się będzie powodzić. Powtórnie temuż Pozwanemu Sąd nakazuie ażeby do żadnych długów niepociągał Maryny macochy swoiey ponieważ y w testamencie niemasz opisanego aby ią miała do... przykładać.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Pioronową Żydówką Aktorką a Pozwanym Uczciwym Macieiem Frugą oto ratione długu złotych sześciu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "43",
        "pagina": "pag. 19v",
        "data_rok": "1745 (wzm. 1746)",
        "osoby_i_podmioty": (
            "Piorunowa Żydówka (aktorka); Maciej Fruga (pozwany); "
            "Saul Wigdorowicz (Niewierny, aktor); Antoni Troyczak (Uczciwy, pozwany); Jakub Troyczak (nieboszczyk); Józef Troyczak (syn Jakuba, chory); Maciej Bryczek (wzm.); "
            "Zofia Jusiówna [Susiówna?] Dziewka (1mus Testis); Franciszek Potokowicz (Sławetny, Burmistrz, aktor) z żoną; Maciej Fruga (pozwany)"
        ),
        "kategoria": "Dekret Piorunowej Żydówki vs Fruga / Dylacja Saula Wigdorowicza vs Troyczak / Inkwizycja i dekret Potokowicza vs Fruga",
        "opis_sprawy": (
            "1) Dokończenie dekretu Piorunowej Żydówki vs Maciej Fruga (pozwany twierdził że dał nieboszczykowi mężowi 4 szóstaki bite; sąd nakazał oddać resztę `2 zł 2 gr 1 szel.` po święcie Trzech Króli `1746 r.`). "
            "2) Sprawa Niewiernego Saula Wigdorowicza przeciw Uczciwemu Antoniemu Troyczakowi o dług zaciągnięty przez nieboszczyka Jakuba Troyczaka (dylacja do wyzdrowienia chorego syna Józefa Troyczaka, który rachował się z aktorem przy Macieju Bryczku). "
            "3) Inkwizycja z instancji Macieja Frugi (`1mus Testis` Zofia Jusiówna dziewka zeznała o uderzeniu Franciszkowej Potokowiczowej u Eliasza w izbie) oraz początek dekretu w sprawie Sławetnego Franciszka Potokowicza przeciw Maciejowi Frudze (dokończenie na #44)."
        ),
        "kwoty_i_podatki": "6 zł -> zasądzone 2 zł 2 gr 1 szel. (na Trzech Króli 1746 r.)",
        "transkrypcja": (
            "19v\n"
            "...których Pozwany neguie mówiąc żem się porachował z mężem iey nieboszczykiem na których cztery... na którym mu dał cztery szóstaki bite co nieraz mówił żem więcey niewinien na co się y w piersi uderzył Sąd tedy nakazuie Pozwanemu ażeby resztę długu oddał po święcie Świętych Trzech Królów w Roku przyszłym 1746 nazaiutrz zło: dwa groszy dziewięć szeląg ieden.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem Aktorem a Pozwanym Uczciwym Antonim Troyczakiem oto ratione długu przez nieboszczyka Jakuba Troyczaka brata Pozwanego zaciągnionego a ponieważ Józef syn Aktorów był przed śmiercią u tegoż nieboszczyka Jakuba Troyczaka y z nim się rachował iako samo Pozwany zeznaje y z Macieiem Bryczkiem iż się dług z tymże Józefem ociec ich porachował, a że zaś teraz tenże Józef iest chorym więc Sąd daie dyllacyi dotąd poko Józef nieozdrowieie aby zaraz przed sądem na siłę się porachowali z nieboszczykiem Troyczakiem.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Macieia Frugi wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Zofia Jusiówna Dziewka zeznała że idąc od krów z mlekiem y słyszałam hałas w izbie u Eliasza po tym wlazłam do izby widziałam że uderzył Fruga Franciszkową czyli w gębę czyli w głowę aż upadła y w tym razie uderzywszy wyszedł na dwór ale niewiem z kąd się hałas między niemi stanął.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem sprawy a Pozwanym Uczciwym Macieiem Frugą oto ratione powadzenia się y pobicia na gospodzie iako ich protestacye y reprotestacye świadczą na które to powadzenie z którego się bitwa stanęła swóy to klecno niemasz iakie słowa mógł mówić uraźliwe Maciej Fruga Aktorowi, tylko się sam wymawiał przed Sądem że iakoby nic więcey niemówił do Aktora tylko rzekłem że Panie Burmistrzu ponieważ Waszeć siedzisz w chałupie w tey to by niezawadziło aby Waszeć dał za dusze zmarłych skrzynek Wózku o które słowa sprzeciwiwszy się Aktor Pozwanego policzkował także małżonka słowy beształ y biła. Sąd między stronami sprawy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "44",
        "pagina": "pag. 20",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (aktor) z żoną; Maciej Fruga (pozwany); "
            "Maciej Latoszowicz (Sławetny, instancyonujący); Marcin Morel (Uczciwy, 1mus Testis); Sebastian Chmiel (obwiniony); Mucha (wzm.); Jan Wójt (wzm.); "
            "Jan Szubartowski (Uczciwy, młynarz, manifestant); Józef Koza (Uczciwy, obwiniony)"
        ),
        "kategoria": "Dokończenie dekretu Potokowicza vs Fruga / Inkwizycja Latoszowicza vs Chmiel / Manifestacja młynarza Szubartowskiego vs Koza",
        "opis_sprawy": (
            "1) Dokończenie dekretu Franciszka Potokowicza vs Maciej Fruga: ponieważ Fruga dał okazję do bitwy, sąd skazał go na 2 grzywny sądowi i 2 dni więzienia, a Potokowicza za policzkowanie na gospodzie (gdzie urząd burmistrzowski powinien być cierpliwym i prosić o sąd na pozwanego, a nie bić po gospodach) na 2 grzywny pozwanemu, 2 grzywny sądowi, 2 dni więzienia i przeprosiny w domu Frugów. "
            "2) Inkwizycja z instancji Sławetnego Macieja Latoszowicza (`1mus Testis` Marcin Morel zeznał o bójce w gospodzie między Latoszowiczem a Sebastianem Chmielem, z udziałem Muchy i rozganianiem przez Jana Wójta). "
            "3) Manifestacja Uczciwego Jana Szubartowskiego młynarza przeciw Uczciwemu Józefowi Kozie o niestawienie się żony Kozy do wyznaczonej przysięgi."
        ),
        "kwoty_i_podatki": "Fruga: 2 grzywny sądowi; Burmistrz Potokowicz: 2 grzywny pozwanemu + 2 grzywny sądowi",
        "transkrypcja": (
            "20.\n"
            "wyrozumiawszy nakazuie Pozwanemu ponieważ się z niego okazya do bitwy wszczęła gdyż niepowinien był mówić na gospodzie a do tego popijaniu za co ma dać Sądowi grzywien dwie y więzienia dwa dni siedzieć. Aktor zaś że policzki dawał pozwanemu aż krew z nosa zadawał gdy każdy Urząd na sobie Burmistrzowski powinien być cierpliwym być y prosić o Sąd na pozwanego a kłótni nieczynić... Urzędnikom nieczynić po gospodach a lubo się pokazało z Inkwizycyi że pozwany dał policzek Aktorce y za włosy targał ale y Aktorka też niepowinna była mieszać się bić y besztać słowy nieuczciwemi, iednak Sąd nakazuie Pozwanemu ażeby ią dwiema mieszczkami godnemi w domu iey przeprosił.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Macieia Latoszowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Marcin Morel zeznał że na gospodzie siedzący z Macieiem Latoszowiczem y przyszedł Chmiel do Latoszowicza częstował go gorzałką a on pić niechciał od niego, stale mnie na gorzałkę a on mu odpowiedział iakiś mi Pan lepszy ia niżli ty możesz być większy kiep iako tu w tym się wzieli o to słowo tys kiep ty sam kiep w tym się pochwyciwszy powalił go przez kołki na ziemię iam ich chciał rozerwać w tym mnie uchwycił Zych z Stróży za piersi y niedał mi ich rozwadzać potym ia iednak rozwadiłem ich z Muchą potym się darli do siebie aż odpychał dostał go Chmiel dwa razy w głowę z tej przestrzeni potym przyszedł Pan Wójt y rozegnał potym idąc my iuż po pobiciu wołał Chmiel psie Maziarzu wróć się do pić gorzałki y to wołał chojca nas.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem personaliter stanąwszy Uczciwy Jan Szubartowski Młynarz solennie się manifestował przeciw Uczciwemu Józefowi Kozie że będąc Dekretem nakazano aby na dzień dzisieyszy rano stawali do Juramentu do którego niestaneli aż wieczór samey komorze przyszła o które niestawienie się według Dekretu iterum atque iterum Manifestant manifestuie się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "45",
        "pagina": "pag. 20v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Szubartowski (młynarz, aktor); Józef Koza (pozwany) z małżonką; "
            "Maciej Latoszowicz (Sławetny, aktor); Marcin Koza (Uczciwy, pozwany); Grzegorz Grymuza (wzm.); "
            "Maciej Fruga (Uczciwy, protestant); Franciszek Potokowicz (Sławetny, obwiniony)"
        ),
        "kategoria": "Dekret Szubartowskiego vs Koza (kradzież zboża na koszu we młynie) / Dekret Latoszowicza vs Koza / Protestacja Frugi vs Potokowicz",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Jana Szubartowskiego przeciw Uczciwemu Józefowi Kozie i małżonce o usypanie zboża z worka ludzkiego na koszu we młynie (`Feria Sexta post Festum S. Luciae 1745` — ponieważ żona uciekła przed przysięgą, sąd skazał pozwanego na oddanie zboża, 3 grzywny aktorowi, 2 grzywny sądowi, 3 dni więzienia i przeprosiny). "
            "2) Sprawa Sławetnego Macieja Latoszowicza przeciw Uczciwemu Marcinowi Kozie o zadanie złodziejstwa snopków Pana Lenczowskiego (z powodu niestawienia świadka Grymuzy pozwany skazany na 2 grzywny sądowi i odroczony do po Trzech Królach). "
            "3) Protestacja Uczciwego Macieja Frugi przeciw Sławetnemu Franciszkowi Potokowiczowi o niewypłacenie zasądzonych 2 grzywien."
        ),
        "kwoty_i_podatki": "3 grzywny (aktorowi) + 2 grzywny (sądowi) od J. Kozy; 2 grzywny sądowi od M. Kozy; 2 grzywny (spór Frugi z Potokowiczem)",
        "transkrypcja": (
            "20v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Luciae Anno 1745\n"
            "W sprawie y Akcyi między Uczciwym Janem Szubartowskim Aktorem a Pozwanym Uczciwym Józefem Kozą y małżonką iego oto ratione usypania z worka ludzkiego jęczmienia iako się pokazało że mielący we młynie Pozwanego żona usypała y do swego zboża na kosz wsuła do którego grzechu czuiąc się być winną a do Juramentu prawie przez gwałt namagała się. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby to zboże które teraz we młynie zginęło o które iest przekonana Pozwanego żona ażeby pozwany oddał komu się będzie należało Aktorowi za iego koszta y omieszkanie aby dał grzywien trzy Sądowi grzywien dwie więzienia trzy dni aby siedział z więzienia wyszedłszy maią oboie Aktora w domu iego przeprosić.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Macieiem Latoszowiczem Aktorem a Pozwanym Uczciwym Marcinem Kozą oto ratione zadania o snopki Imć Pana Lenczowskiego że iakoby miał Aktor kazać na wóz Grymuzie na ten czas za parobka u niego służącemu wziąć y do domu zawieść. Na który dowód o to zadanie snopków iuż dwie dyllacye były iako miał tegoż Grymuzę stawić a do tych czas niestawia o co manifestował Aktor za Pozwanego ze tydzień od tygodnia zwłóczy. Sąd między stronami zważywszy sprawę y widząc wielkie nieposłuszeństwo Prawu Pozwanego któremu Sąd nakazuie ażeby poszedł na więzienie y Sądowi aby grzywien dwie dał. A ponieważ zaś sprawy odroczyć dziś dnia będą y sądzić się niebędą aż po Świętych Trzech Królach więc Pozwany ma czasu długiego aż do tego dnia kiedy się powinien starać o to aby stawił tegoż Grymuzę.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami ninieyszemi osobiście stanąwszy Uczciwy Maciey Fruga solennie się z wielkim żalem protestował przeciw Sławetnemu Franciszkowi Potokowiczowi iż będąc dekretem nakazano aby Sądowi grzywien dał dwie które oddał według dekretu pomieniony zaś Franciszek Potokowicz według dekretu Pozwanemu grzywien nieoddał o co się protestant iterum atque iterum protestuie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "46",
        "pagina": "pag. 21",
        "data_rok": "1745 / 1746",
        "osoby_i_podmioty": (
            "Dominik Frankiewicz (Pan, organista i plenipotent Konwentu Kraśnickiego); Konwent Kraśnicki (skarżący); "
            "Cechmistrzowie Kraśniccy (krawcy, kuśnierze, szewcy, kowale, pozwani); Jan Boguta (wzm.); "
            "Jan Biniafzewski [Biniaszewski?] (Uczciwy, protestant); Łukasz Maculon (Uczciwy, obwiniony); "
            "Zofia Rymarzówna Wdowa (Uczciwa, po Pawle); Paweł (nieboszczyk, pierwszy mąż Zofii); Błażej Młodzian (drugi mąż Zofii); Szymon (brat Zofii, na Podolu); Maryanna (siostra Zofii, na Podolu)"
        ),
        "kategoria": "Skarga Konwentu na cechy o zaniedbanie służby kościelnej / Novus Annus 1746 / Protestacja Biniafzewskiego vs Maculon / Zapis Zofii Rymarzówny",
        "opis_sprawy": (
            "1) Skarga wniesiona przez IchMciów Księży Konwentu Kraśnickiego przez organistę Pana Dominika Frankiewicza przeciw cechmistrzom kraśnickim (krawcom, kuśnierzom, szewcom, kowalom) o 4 punkty: że młodsi nie doglądają posługi w kościele, na msze za dusze zmarłych nie bywają, z wachlami w święta nie wychodzą, a na *Te Deum Laudamus* w Wigilię Bożego Narodzenia, jutrznię i w młodzianki nie wyszli (`Feria Quinta ante Festum Circumcisionis 1745`). "
            "2) **Novus Annus 1746** (`In Crastino post Festum SS. Trium Regum 1746`): protestacja Uczciwego Jana Biniafzewskiego [Biniaszewskiego?] przeciw Uczciwemu Łukaszowi Maculonowi o wyrwanie czupryny i rozdarcie żupana. "
            "3) Zapis testamentowy Uczciwej Zofii Rymarzówny wdowy po nieboszczyku Pawle (`Die Sabbathi post Festum SS. Trium Regum 1746`), idącej za mąż za Uczciwego Błażeja Młodziana, zabezpieczający mu `20 zł` na kwaterze pola Rymarzowskiej na Piasku (dokończenie na #47)."
        ),
        "kwoty_i_podatki": "20 zł (zapis na kwaterze Rymarzowskiej na Piasku)",
        "transkrypcja": (
            "21.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Festum Circumcisionis Christi Domini Proxima Anno Domini 1745\n"
            "W sprawie wniesioney od IchMciów Księży Konwentu Kraśnickiego do Urzędu Oboiego kraśnickiego przez Pana Dominika Frankiewicza Organistę plenipotenta swego przeciw Panom Cechmistrzom kraśnickim przeciw którym są cztery punkta: 1mo że młodsi nie doglądaią ani ich starsi choć posługi w kościele nieczynią, 2do że mszy świętych według Cechu niemaią y na nich niebywaią co iest uszczerbek duszom zmarłych, 3tio iż z wachlami podczas świąt wielkich niewychodzą wszyscy osobliwie krawcy kuśnierze szewcy y kowale a osobliwie że niewyszli na Te Deum Laudamus w Wigilią Bożego Narodzenia na Jutrznię w Boże Narodzenie na Summę w Młodzianki 4to że szewcy y insi w święta uroczyste robią aż ku południowi y odwieczora iako w święto tenże robił Bogutka na co będzie świadectwo w tey sprawie daie Sąd dyllacyi po Świętych Trzech Królach nazaiutrz na dzień piątkowy.\n"
            "Novus Annus 1746\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi in Crastino post Festum Sanctorum Trium Regum Anno Dni 1746\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jan Biniafzewski [Biniaszewski?] protestował się przeciw Uczciwemu Łukaszowi Maculonowi który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta bez dania okazyi czuprynę wydarł które włosy prezentował z głowy wydarte, drap na głowie rogu... na żupanie od łokcia do pięści sukno zdarte na co protestant ma świadectwo iako był bity y za czuprynę włożony temuż protestantowi czapkę pomieniony Łukasz Macul wziął o co iterum atque iterum protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Sanctorum Trium Regum Proxima Anno Dni 1746\n"
            "Przed tymże Urzędem Oboym y Aktami Ninieyszemi osobiście stanąwszy Uczciwa Zofia Rymarzówna Wdowa niegdy zmarłego Pawła... primi voti córka którey nieboszczyk ociec testamentem zapisał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "47",
        "pagina": "pag. 21v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Zofia Rymarzówna Wdowa; Błażej Młodzian (Uczciwy, drugi mąż Zofii); Szymon i Maryanna (bracia/siostry, zbiegli w głodnych latach); "
            "Laskowa Wdowa (Niewierna, aktorka); Kazimierz Leśniowski (Uczciwy, kramarz, pozwany) z żoną; "
            "Rochla z Pinkwasów Eliaszowiczowa (Niewierna, żona Szymona Eliaszowicza, testatorka); Szymon Eliaszowicz (Niewierny, obywatel kraśnicki); Pinkwas Dawidowicz (nieboszczyk, ojciec Rochli); Rabin Szczebrzeski (wzm.)"
        ),
        "kategoria": "Zapis Zofii Rymarzówny / Dekret Laskowej wdowy vs kramarz Leśniowski / Testament Rochli Pinkwasówny (1000 zł)",
        "opis_sprawy": (
            "1) Dokończenie zapisu Zofii Rymarzówny (zapis `20 zł` na kwaterze pola Rymarzowskiej na Piasku dla męża Błażeja Młodziana, ponieważ bracia Szymon i Maryanna odeszli w głodnych latach do Podola). "
            "2) Dekret w sprawie Niewiernej Laskowej wdowy przeciw Uczciwemu Kazimierzowi Leśniowskiemu kramarzowi i jego żonie o pas półczerwonego złotego zaginiony w izdebce (`Feria Secunda post Dominicam Primam post Epiphaniam 1746` — sąd nakazał pozwanemu przysiąc z żoną w piątek). "
            "3) Dyspozycja testamentowa Niewiernej Rochli z Pinkwasów (żony Szymona Eliaszowicza obywatela kraśnickiego), która w słabości zdrowia rozporządziła przypadającą jej częścią spadku `1000 zł` z dekretu **Rabina Szczebrzeskiego** i duchownych kraśnickich po ojcu nieboszczyku Pinkwasie Dawidowiczu na dwie córki i wnuków (dokończenie na #48)."
        ),
        "kwoty_i_podatki": "20 zł (kwatera Rymarzowska); półczerwonego złotego (wartość pasa); 1000 zł (spadek Rochli po Pinkwasie Dawidowiczu)",
        "transkrypcja": (
            "21v\n"
            "...[z] gruntu Rymarzowskiego złotych dwadzieścia także y siedlisko na rzece... a drugie zło: 20 te zaś zło: 40 mieli spłacać bracia ich Szymon y Maryanna [Maryasz?], którzy podczas głodnych latów poszli w Podole y tamże mieszkaią. A ponieważ przez tak długie lata do własności nieprzychodzą a taż pomieniona Zofia ten grunt opłaca. Teraz tedy idąc za mąż za Uczciwego Błażeja występnia Młodziana więc temuż na kwaterze pola Rymarzowskiey na Piasku leżącey te złotych dwadzieścia zapisuie którey to kwatery pola mocen będzie zażywać do tąd poko mu spłacone te zło: 20 niebędą na co iako pisać nieumieiętna swą ręką własną Znak Krzyża Świętego położyła Zofia Rymarzówna +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Primam post Epiphaniam Anno Dni 1746\n"
            "W sprawie y Akcyi między Niewierną Laskową Wdową Aktorką a Pozwanym Uczciwym Kazimierzem Leśniowskim Kramarzem oto ratione że nosiła pozwany z żoną swoią w izdebce u Aktorki z tey izdebki zginął iey pas valoris według powieści Aktorki półczerwonego złotego taż Aktorka powiada na Pozwanego y na iego małżonkę że oni wzięli czego pozwany nieprzyznaie y mówienie w stem tego uczynił. Sąd między stronami sprawy wyrozumiawszy a ponieważ Aktorka żadnego uymnieyszego lica niema na Pozwanego więc bliższym czyni Pozwanego do odprzysiężenia się któremu Sąd nakazuie ażeby z żoną przysiągł w piątek przyszły w tę rotę przysięgi iako tey żupy ani brali ani o takowym wiedzą ktoby ią wziął po wykonanym Juramencie ma być wolnym od wszelkiey napaści od Aktorki.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Niewierney Rochli de gente Pinkwasówny a Niewiernego Szymona Eliaszowicza Obywatela kraśnickiego Małżonki kondyscendowali Zacnie Sławetni niżey na podpisach swoich wyrażeni w dom iey widzący słabość zdrowia zostaiącey która zeznała przed temiż mężami iż z podziału dostało mi się na część moią złotych tysiąc iak iest według dekretu Rabina Szczebrzeskiego y Duchownych Kraśnickich która to summa pomieniona według Testamentu Nieboszczyka Pinkwasa Dawidowicza oyca mego miała się dostać na mnie y na dzieci moie. Więc ia lubo przy słabości zdrowia zostaię ale na umyśle y dobrzy rozsądku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "48",
        "pagina": "pag. 22",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Rochla z Pinkwasów Eliaszowiczowa (testatorka); Szymon Marszałek (Wójt kraśnicki); Franciszek Potokowicz (Burmistrz); Andrzej Sadłowski (Pisarz); "
            "Bartłomiej Siejda (pracowity); Teresa z Biegayów Siejdzina (żona Bartłomieja, wdowa po Stanisławie Biegayu); Stanisław Biegay (nieboszczyk); Stefan Biegay (syn Stanisława); "
            "Mikołaj Biegay (Sławetny, brat/stryj? nabywca); Jakub Bielecki (młynarz grzebienny, świadek); Tomasz Rachoń (świadek); Bartosz Rzadkowski (świadek)"
        ),
        "kategoria": "Testament Rochli Pinkwasówny (podpisy urzędowe) / Ugoda spadkowa Siejdów z Mikołajem Biegayem (20 zł)",
        "opis_sprawy": (
            "1) Zakończenie dyspozycji testamentowej Rochli Pinkwasówny (przekazanie `1000 zł` wnukom od dwóch córek; poświadczyli podpisami wójt `Szymon Marszałek W.K.`, burmistrz `Franciszek Potokowicz B.K.` oraz pisarz `A. Sadłowski P.P.K.`). "
            "2) Ugoda i rezygnacja przed Urzędem: pracowity Bartłomiej Siejda i Teresa z Biegayów (wdowa po Stanisławie Biegayu) wraz z synem Stefanem Biegayem odebrali od Sławetnego Mikołaja Biegaya `20 zł` za trzecią część półłanka Pysikowskiego i zrzekli się wszelkich praw do tej kwatery (świadkowie: Jakub Bielecki młynarz grzebienny, Tomasz Rachoń, Bartosz Rzadkowski)."
        ),
        "kwoty_i_podatki": "1000 zł (spadek Rochli Pinkwasówny); 20 zł (spłata trzeciej części półłanka Pysikowskiego)",
        "transkrypcja": (
            "22.\n"
            "będąca tę summę pomienioną odkazuię wnukom moim od dwóch córek moich aby im ta summa dostała się które zeznanie dla lepszey wagi y wiary własnemi rękami naszemi podpisuiemy y zwyczaiem mieyskim Pieczęcią stwierdzamy co iest do Akt ninieyszych zapisano:\n"
            "Szymon Marszałek W. K. | Franciszek Potokowicz B. K. | A. Sadłowski P. P. K.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy pracowity Bartłomiey Sieyda y Teresa primi voti nieboszczyka Stanisława Biegaya małżonka secundi voti pomienionego Bartłomieia Sieydy małżonka wespół z synem swoim z nieboszczykiem Stanisławem Biegayem spłodzonym to iest Stefanem Biegayem do którego to Stefana Biegaya powtórnego małżeństwa syna według Testamentu oycowskiego dostała się na niego część trzecia półłanka Pysikowskiego za którą część spłacunek ciż pomienieni Bartłomiey Sieyda oyczym y Teresa Sieyczyna matka własna z synem Stefanem Biegayem odebrali według ugody przy ludziach wiary godnych uczynioney przy Uczciwych Jakubie Bieleckim młynarzu grzebiennym Tomaszu Rachoniu Bartoszu Rzadkowskim złotych dwadzieścia którą to kwaterę trzecią ciż pomienieni y z Stefanem synem swoim na ten spłacunek zezwalaiącym Sławetnemu Mikołaiowi Biegayowi y iego sukcessorom wiecznemi czasy za złotych dwadzieścia przedaią targ daruią y rezygnuią nic sobie prawa ani własności do teyże kwatery niezostawuią ale na pomienionego Mikołaia Biegaya y iego sukcessorów wlewaią z których to odebrania zło: 20 kwituią y wolnem czynią iż wolno będzie dać przedać darować y zażywać temuż pomienionemu Biegayowi z swoimi sukcessorami wiecznemi czasy dopuszczaiąc mu do teyże kwatery wolney realney urzędney Intromissyi y spokoynego wiecznemi czasy używania na co dla lepszey wagi iako pisać nieumieiętni swemi rękami kładziemy Znaki Krzyża Świętego Bartłomiey Sieyda + Teresa Sieyczyna + Stefan Biegay +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "49",
        "pagina": "pag. 22v",
        "data_rok": "1746 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Jędrzej Jajczyk (Uczciwy); Marcin Jajczyk (Uczciwy); Grzegorz Jaszczyk [Jajczyk?] (szwagier); "
            "Dawid Abramowicz (Niewierny, rzeźnik, aktor); Antoni Okoń (Uczciwy, pozwany); "
            "Wojciech Potokowicz (Sławetny); Antoni Szulciński (Uczciwy)"
        ),
        "kategoria": "Dział spadkowy Jajczyków / Dekret Dawida Abramowicza vs Antoni Okoń (12 zł) / Zapis wadium 20 grzywien Potokowicza z Szulcińskim",
        "opis_sprawy": (
            "1) Wyznaczenie komisji (dwóch mężów urzędowych i czterech sąsiadów) do podziału budynków, gruntów, dobytku i długów po ojcu między Uczciwymi braćmi Jędrzejem i Marcinem Jajczykami oraz ich szwagrem Grzegorzem Jaszczykiem (`Feria Quarta post Dominicam Primam post Epiphaniam 1746`). "
            "2) Dekret w sprawie Niewiernego Dawida Abramowicza rzeźnika przeciw Uczciwemu Antoniemu Okoniowi o `12 zł` (spłata w 2 ratach po 6 zł po Nawróceniu św. Pawła i na Śródpoście). "
            "3) Zapis wzajemnego **wadium 20 grzywien** (po połowie stronie i sądowi) między Sławetnym Wojciechem Potokowiczem a Uczciwym Antonim Szulcińskim po przeprosinach z dekretu z `1745 r.`, zakazujący wywoływania złodziejstwa kaczki i wznawiania dawnego sporu cechowego."
        ),
        "kwoty_i_podatki": "12 zł (2 x 6 zł, Dawid Abramowicz vs Okoń); wadium 20 grzywien (Potokowicz i Szulciński)",
        "transkrypcja": (
            "22v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Primam post Epiphaniam Anno Dni 1746\n"
            "W sprawie y Akcyi między Uczciwemi Jędrzeiem y Marcinem Jayczykami tudzież y Grzegorzem Jaszczykiem szwagrem ich któregomo sukcessyą po oycu ich sądową maią y chcą ażeby między niemi rozporządzenie uczynić, ażeby wiedzieli czym się ma który opiekiać Sąd tedy na ich affektacyą wysadzić deklaruie dwóch urzędnych mężów ciż pomienieni ażeby do tychże dwóch urzędnych mężów przybrali czterech sąsiadów którzy maią uważnie co się zostało tak z budynków gruntów dobytku y innych rzeczy iako też y długów tak domowych iako też y rolnych, które miłosierdzkiemi rzeczami ażeby według uwagi podzielili tychże dwóch braci iako też y szwagrowi ażeby naznaczyli dać za spódnicę którą obiecał iego żonie a córce swey nieboszczyk ociec sprawie ciż zaś urzędni oraz y z sąsiadami maią przyjść do Sądu y oznaymić komu co naznaczyli.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Dawidem Abramowiczem Rzeźnikiem Aktorem a Pozwanym Uczciwym Antonim Okoniem oto ratione złotych dwunastu Aktorowi winnych, Sąd Pozwanemu nakazuie ażeby dwiema ratami po złotych sześć oddał pierwszą ratę nazaiutrz po Nawróceniu Świętego Pawła drugą ratę na Śródpoście które raty punktualnie obiedwie Pozwany aby oddał Ninieyszym Dekretem nakazuiemy.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem przepraszaiąc z Dekretu ferowanego sub Actu Feria Sexta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1745 Sławetny Wojciech Potokowicz y Uczciwy Antoni Szulciński którzy sami między sobą Vadium założyli, gdyby miał ten Wojciech Potokowicz na Antoniego Szulcińskiego wywoływać złodzieystwo kaczki to powinien będzie grzywien dziesięć, Antoni zaś Szulciński gdyby miał iakie słowa nieuczciwe gdzie kolwiek mówić lub okazyą tey sprawy która iuż iest Dekretem Sądu naszego wszczynać y odnawiać powinien będzie dać grzywien dwadzieścia które to grzywny z obu stron powinny się będą dostać per medium parti et judicio na co iako pisać nieumieiętni Znaki Krzyża Świętego położyli: Wojciech Potokowicz + Antoni Szulciński +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "50",
        "pagina": "pag. 23",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Jakub Cerulik (Niewierny, aktor); Maciej Fruga (Uczciwy, pozwany); "
            "Saul Wigdorowicz (Niewierny, aktor); Bartłomiej Rzadkowski (Uczciwy, pozwany); "
            "Szachna Moskowicz (Starozakonny, aktor); Antoni Maliszowski [Malikowski?] (Uczciwy, pozwany); Franciszek Potokowicz (wzm., za Bartłomieja Rzadkowskiego?)"
        ),
        "kategoria": "Dekret Jakuba Cerulika vs Fruga (przysięga o leki, 10 zł) / Sprawa Saula Wigdorowicza vs Rzadkowski / Sprawa Szachny Moskowicza",
        "opis_sprawy": (
            "1) Dekret w sprawie Niewiernego Jakuba Cerulika przeciw Uczciwemu Maciejowi Frudze o `10 zł` za kurację (stawianie baniek, puszczanie krwi, flaszeczki z wódką i proszki; pozwany dał już 2 zł 16 gr; sąd nakazał cerulikowi przysiąc w bożnicy na rodał o wydaniu leków na 10 zł, po czym Fruga dopłaci `8 zł`, `Feria Sexta post Dominicam Primam post Epiphaniam 1746`). "
            "2) Dekret w sprawie Niewiernego Saula Wigdorowicza przeciw Uczciwemu Bartłomiejowi Rzadkowskiemu o `15 zł` z asekuracji (pozwany twierdzi że dał już `9 zł`, sąd nakazuje oddać brakujące `6 zł` lub sprawę rozstrzygną Starsi Synagogi Kraśnickiej). "
            "3) Początek sprawy Starozakonnego Szachny Moskowicza przeciw Uczciwym Antoniemu Maliszowskiemu [Malikowskiemu?] i Franciszkowi Potokowiczowi o dług zaciągnięty za skarbowe pieniądze (pozostało `21 zł 13 gr` / `20 zł 13 gr`, do rozliczenia na #51)."
        ),
        "kwoty_i_podatki": "10 zł (kuracja Jakuba Cerulika: 2 zł 16 gr oddane, 8 zł zasądzone); 15 zł (Wigdorowicz vs Rzadkowski); 21 zł 13 gr (Szachna Moskowicz)",
        "transkrypcja": (
            "23.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Primam post Epiphaniam Anno Dni 1746\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Cerulikiem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione kuracyi pozwanego za którą sobie pretenduie Aktor y za różne medykamenta złotych dziesięć na to mu dał pozwany złoty dwa y groszy szesnaście teraz zł 16 powiada Aktor żem stawiał bańki y krew puszczał. Sąd między stronami sprawy niemogąc dojść do dokumentu żadnego gdyż Aktor powiada żem wydał różnych okładów po pełney flaszeczce y proszków różnych zadawałem czego pozwany neguie mówiąc że mi niedawał tak wielom y do tego powiada pozwany że mi te iego medykamenta nic niepomogły któregom musiał porzucić y udać się do innego cerulika. Więc Sąd Aktorowi nakazuie ażeby w Bożnicy na Rodale według roty w zakonie opisaney przysiągł in hanc Juramenti rotam iako te wszystkie medykamenta kosztowały złotych 10 po wykonanym Juramencie ma Pozwany Aktorowi dać złotych ośm ponieważ iuż dał zł 2 ten ma Jurament wykonać w Piątek przyszły.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem Aktorem a Pozwanym Uczciwym Bartłomieiem Rzadkowskim oto ratione złotych 15 winnych Aktorowi na któren dług dał pozwany asekuracyą iuż temu lat... od dziś dnia za dni sześć iako miał pozwany na trzy raty po złotych pięć wypłacać Aktor się przed Sądem żali iako szeląga od Pozwanego niema którey nie wziął, Pozwany zaś powiada żem dał na tę kartę złotych dziewięć, Sąd tedy między stronami sprawy wyrozumiawszy pozwanemu nakazuie aby na więzieniu posiedział z którego niewynidzie poko się nieugodzi z Aktorem w złotych 15 według asekuracyi a że zaś pozwany powiada że dał zł 9 Aktorowi ma się z nim rozsądzić u Starszych Synagogi Kraśnickiey ponieważ pozwany wiedział że dawno maią między sobą tę to niesnaskę bez świadków y żadnego pisma te złotych 9 oddawał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Szachną Moskowiczem Aktorem a Pozwanymi Uczciwemi Antonim Maliszowskim [Malikowskim?] y Franciszkiem Potokowiczem oto ratione złotych 40 [20?] winnych Aktorowi iako ich ze skarbowych rąk na ten dług świadczy na któren dług Aktorowi dali złotych dwadzieścia y ieden y groszy trzynaście zostało jeszcze winnych złotych... y groszy dwa. Sąd między stronami sprawy wyrozumiawszy..."
        ),
        "link_swa": LINK_SWA,
    },
]

data = part1 + records_part2
out_path = "/home/ubuntu/workspace/Gen/main_data_j32_part2.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(data)} rekordów (skany 1-{len(data)}).")
