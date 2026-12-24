#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 31 (skany 76-100 z 497, pag. 36-48, rok 1739, wzm. 1733, 1738).
Łączy rekordy Partii 1-3 (#1-#75) z nowymi rekordami (#76-#100) do main_data_j31_part4.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part3.json", "r", encoding="utf-8") as f:
    part3 = json.load(f)

records_part4 = [
    {
        "nr_skanu": "76",
        "pagina": "pag. 36",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Michał Sołoniak (świadek); Antoni Latosiewicz (instygator / aktor); "
            "Marcinowa Ćwiekowa (pozwana); Józefowa Godowska (wspomniana); "
            "Bartłomiej Zdyb (instygator); Wojciechowa Latosiewiczowa [Wojciechowa Latowska?] (świadek); Troyczakowa (wspomniana)"
        ),
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Trzy wpisy z 1739 r.: 1) dokończenie zeznań Michała Sołoniaka na instancję Antoniego Latosiewicza o kłótni Marcinowej Ćwiekowej z Józefową Godowską o obrus; 2) dekret w sprawie Antoniego Latosiewicza przeciw Marcinowej Ćwiekowej o obrus kupiony od obcego człowieka z Janowa lub z Modliborzyc za 1 zł 15 gr i 2 garnczki gorzałki — sąd nakazuje przysięgę aktora w środę; 3) początek inkwizycji na instancję Bartłomieja Zdyba — zeznanie Wojciechowej Latosiewiczowej o sprzeczce z Troyczakową i pobiciu córki Zdybowej w gospodzie (ciąg dalszy na pag. 36v).",
        "kwoty_i_podatki": "1 zł 15 gr oraz 2 garnczki gorzałki (za obrus)",
        "transkrypcja": (
            "36.\n"
            "...w tym się ozwała Marcinowa Cwiekowa do Jozefowey Godowskiey mowiąc ty złodziejko masz moy obrus o ktory ia wiem ktorym kupiła, Jozefowa się iey ozwała to ty sama złodzieyka, a Marcinowa rzekła to my złodzieje we swoiey matce przychodzicie.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Antonim Latosiewiczem Aktorem Sprawy a Pozwaną Uczciwą Marcinową Cwiekową ato ratione Obrusu ktory miał Aktor kupic u iakiegoś Człowieka obcego albo z Janowa albo z Modliborzyc za Złotych 1 y groszy 15 y dwa garnczki gorzałki ktory Obrus pozwana wydała od Aktora, że ten Obrus mieni byc swoy Aktor zaś mieni byc swoy kupiony, że sobie pozwana ten obrus wzięła y przedała a gdy zaś przyjdzie do Urzędu o to na teraz Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby Aktor na Srodę blisko przyszłą w dzień Urzędowy wykonał Jurament iako ten Obrus kupił u Człowieka obcego a nie u pozwaney co ma byc z powołaniem na Jozefową Godowską. Pod temi terminami strony stawać bez pozwow mają.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Bartłomieja Zdyba wysłuchana iest Inkwizycya którey Inkwizycyj sequitur tenor talis:\n"
            "1mus Testis Uczciwa Woyciechowa Latosiewiczowa [Latowska?] tacto pectore iuravit iż przyszedłszy na gospodę słyszała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "77",
        "pagina": "pag. 36v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Wojciechowa Latosiewiczowa [Wojciechowa Latowska?] (świadek); Krzysztof Grzymek (pozwany); "
            "Wojciechowa Kaweyska (siostra Grzymka, pozwana); Bartłomiej Zdyb (aktor, ojciec); Zdybówna (córka Bartłomieja Zdyba); "
            "Jakub Troyczak (wspomniany); Troyczakówna (córka Troyczaka); "
            "Stanisławowa Rządkowska (wdowa, aktorka)"
        ),
        "kategoria": "Inkwizycja / Dekrety",
        "opis_sprawy": "Trzy wpisy z 1739 r.: 1) dokończenie zeznań Wojciechowej Latosiewiczowej o tym, jak Krzysztof Grzymek rozczepił i targał za włosy Zdybównę, a jego siostra Kaweyska uderzyła ją w gębę; 2) wyrok dylacyjny w sprawie Bartłomieja Zdyba z córką przeciw Krzysztofowi Grzymkowi i jego siostrze Wojciechowej Kaweyskiej o pobicie córek Zdyba i Troyczaka — dylacja do środy na stawienie świadków przez pozwanych; 3) dekret w sprawie wdowy Stanisławowej Rządkowskiej przeciw Krzysztofowi Grzymkowi o pobicie matki broniącej swojej córki — nakaz zwrotu kosztów prawnych, 1 grzywny za pobicie i wzięcie dziewczyny na staranie (matka nie ma przeszkadzać, a pozwany nie ma się mścić).",
        "kwoty_i_podatki": "1 grzywna za pobicie + koszta prawne",
        "transkrypcja": (
            "36v\n"
            "...sprzeczkę z Troyczakową y zaraz Krzystof Grzymek przybiegł y rozczepił za włosy Zdybownę y targał a potym siostra tegoż Grzymka Kaweyska zadała iey w gębę.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Bartłomiejem Zdybem y Corką jego Aktorami a Pozwanymi Krzystofem Grzymkiem y Siostrą jego Uczciwą Woyciechową Kaweyską ato ratione pobicia Córki Zdyba y Troyczakowey poniewasz pozwani nie mają na ten czas świadectwa więcey dylacyi prosili na ktorych Sąd nakazał aby na Srodę blisko przyszłą stawili bez pozwow.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwą Stanisławową Rządkowską Wdową Aktorką a Pozwanym Krzystofem Grzymkiem ato ratione pobicia Aktorki broniącey corki swoiey Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany oddał koszta prawne Aktorki y za pobicie dał grzywnę iednę y żeby przy tym corkę wziął do siebie na staranie a Matka nie ma przeszkadzac, ani też pozwany nie ma się mścić nad Aktorką y nad corką pod winą Sądową.\n"
            "A żeby strona iedna drugiey nie przymowiała pod winą dziesięciu grzywien Sądowych."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "78",
        "pagina": "pag. 37",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Nawtol Leyzorowicz (Starozakonny, aktor); Jan Kępa (Uczciwy, pozwany); "
            "Kazimierzowa Bartoszkowa (Uczciwa, wdowa, pozwana); "
            "Bartłomiej Zdyb (aktor); Jakub Troyczak (aktor); Krzysztof Grzymek (pozwany); Wojciechowa Kaweyska (wdowa, pozwana)"
        ),
        "kategoria": "Dekrety cywilne / Długi / Pobicie",
        "opis_sprawy": "Trzy wpisy z 18 lutego 1739 r. (środa przed niedzielą Reminiscere): 1) dekret w sprawie Starozakonnego Nawtola Leyzorowicza przeciw Janowi Kępie o 80 zł długu (oddane 21 zł 26 gr i prowizja za 2 lata — sąd nakazuje spłatę 20 zł w 4 ratach po 5 zł: po Przewodniej Niedzieli po jarmarku urzędowskim, na św. Bartłomieja, po św. Franciszku i na św. Marcin, a z 21 zł 26 gr odlicza 16 zł prowizji za 2 lata, zostawiając 5 zł 26 gr na prowizję bieżącą); 2) dekret Nawtola Leyzorowicza przeciw wdowie Kazimierzowej Bartoszkowej o 16 zł długu (spłata w 2 ratach po 8 zł: na św. Franciszka i św. Marcina); 3) początek dekretu Bartłomieja Zdyba i Jakuba Troyczaka przeciw Krzysztofowi Grzymkowi i wdowie Wojciechowej Kaweyskiej o pobicie córek (dokończenie na pag. 37v).",
        "kwoty_i_podatki": "80 zł długu (20 zł w 4 ratach po 5 zł; 21 zł 26 gr rozliczone: 16 zł prowizji za 2 lata i 5 zł 26 gr na rok bieżący); 16 zł w 2 ratach po 8 zł",
        "transkrypcja": (
            "37.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Reminiscere Proxima 1739no Anno\n"
            "W sprawie y Akcyj między Starozakonnym Nawtolem Leyzorowiczem Aktorem a Pozwanym Uczciwym Janem Kępą ato ratione Złotych 80 długu ktory dług pozwany przyznał że oddał tylko złotych 21 groszy 26 a prowizyą za dwa lata płacił więcey nie dawał Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany oddał złotych dwadzieścia na raty cztery, pierwszą ratę po Przewodniey Niedzieli po Jarmarku Urzędowskim Złotych pięć, drugą ratę na S. Bartłomiej Złotych pięć, trzecią po S. Franciszku Złotych pięć, czwartą na S. Marcin Złotych pięć, a co się tycze złotych 21 gr 26 z tych odlicza Sąd prowizyi za dwa lata złotych szesnaście a zostawa złotych pięć groszy dwadzieścia sześć na prowizyą za rok teraźniejszy.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Starozakonnym Nawtolem Leyzorowiczem Aktorem a Pozwaną Uczciwą Kazimierzową Bartoszkową Wdową ato ratione złotych 16 długu Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwana oddała te złotych szesnaście na dwie raty pierwszą na S. Franciszek złotych 8 drugą na S. Marcin złotych 8.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwemi Bartłomiejem Zdybem y Jakubem Troyczakiem Aktorami a Pozwanymi Uczciwymi Krzystofem Grzymkiem y Woyciechową Kaweyską Wdową ato ratione pobicia Córki Zdyba y Córki Troyczaka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "79",
        "pagina": "pag. 37v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Bartłomiej Zdyb (aktor); Jakub Troyczak (aktor); Krzysztof Grzymek (pozwany); Wojciechowa Kaweyska (wdowa, pozwana); "
            "Zdybówna (córka Zdyba); Troyczakówna (córka Troyczaka); "
            "Szacha Moskowicz (Starozakonny, aktor); Mikołaj Grzymek (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret karny / Długi / Dylacja",
        "opis_sprawy": "Dwa wpisy z lutego 1739 r.: 1) dokończenie dekretu w sprawie Bartłomieja Zdyba i Jakuba Troyczaka przeciw Krzysztofowi Grzymkowi i Wojciechowej Kaweyskiej — Krzysztof Grzymek ma zapłacić Zdybowi 2 grzywny i przeprosić przy sądzie, Kaweyska ma zapłacić Troyczakowi 1 grzywnę i przeprosić w domu, sądowi obie strony po 2 grzywny oraz dzień więzienia; 2) początek dekretu z 20 lutego 1739 r. (piątek przed niedzielą Reminiscere) w sprawie Starozakonnego Szachy Moskowicza przeciw Sławetnemu Mikołajowi Grzymkowi o 1 zł 24 gr (przyznany 1 tynf, sporne 16 gr) oraz 4 zł pożyczki i 12 zł prowizji — dylacja na przysięgę aktora w piątek na 4 zł 16 gr (dokończenie na pag. 38).",
        "kwoty_i_podatki": "2 grzywny (dla B. Zdyba), 1 grzywna (dla J. Troyczaka), 2 grzywny sądowi; 1 zł 24 gr (1 tynf przyznany, 16 gr sporne), 4 zł pożyczki, 12 zł prowizji",
        "transkrypcja": (
            "37v\n"
            "...Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby Krzystof Grzymek dał Bartłomiejowi Zdybowi za pobicie Córki iego Grzywien dwie y przeprosił przy Sądzie, Jakubowi Troyczakowi za pobicie Córki iego ma dać Woyciechowa Kaweyska Grzywnę iednę y przeprosić w domu, Sądowi zaś obie strony mają dać Grzywien dwie y siedzieć dzień w więzieniu. A córki nie mają dawać żadney okazyi do gniewu pod winą Sądową.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Reminiscere Proxima 1739no\n"
            "W sprawie y Akcyj między Starozakonnym Szachą Moskowiczem Aktorem a Pozwanym Sławetnym Mikołajem Grzymkiem ato ratione złotego iednego groszy dwudziestu czterech z których pozwany przyznał ieden tynf a o groszy szesnaście zapiera, tudziesz o złotych cztery pożyczonych y złotych dwanaście prowizyi, w czym Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby Aktor na Piątek blisko przyszły wykonał Jurament na złotych cztery groszy szesnaście..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "80",
        "pagina": "pag. 38",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Szacha Moskowicz (Starozakonny, aktor); Mikołaj Grzymek (Sławetny, pozwany); Andrzej Pionek (wspomniany); "
            "Tomaszewicz [Romaszewicz / Romaszowicz?] (JMć Pan, towarzysz chorągwi JKM, aktor); Stanisław Kilianek (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret / Długi / Zaginienie pieniędzy",
        "opis_sprawy": "Dwa wpisy z lutego 1739 r.: 1) dokończenie sprawy Szachy Moskowicza przeciw Mikołajowi Grzymkowi (sąd umarza prowizję 12 zł; w sprawie 24 zł danych przez Grzymka dla Andrzeja Pionka zamiast 30 zł zostaje 6 zł 10 gr kapitału i 1 zł 16 gr prowizji — nakaz oddania 4 zł po Wniebowzięciu NMP); 2) początek sprawy z 25 lutego 1739 r. (środa przed niedzielą Oculi) JMci Pana Tomaszewicza [Romaszewicza?] towarzysza chorągwi J.K.M. przeciw Stanisławowi Kiliankowi o zaginienie w nocy 5 tynfów i szóstaków bitych z szelągami w woreczku podczas noclegu w domu pozwanego (dokończenie na pag. 38v).",
        "kwoty_i_podatki": "12 zł prowizji (umorzone); 24 zł dane za 30 zł, zostaje 6 zł 10 gr kapitału i 1 zł 16 gr prowizji (nakaz oddania 4 zł); 5 tynfów i szóstaki bite z szelągami",
        "transkrypcja": (
            "38.\n"
            "...a prowizyą dwanaście złotych Sąd umarza. Nadto w sprawie dwudziestu czterech złotych danych przez Grzymka dla Andrzeja Pionka zamiast trzydziestu złotych zostawa kapitału złotych sześć groszy dziesięć y prowizyi złotych ieden groszy szesnaście, z których Sąd nakazuie oddać złotych cztery po Wniebowzięciu Najświętszej Maryi Panny.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Oculi 1739\n"
            "W sprawie y Akcyj między JMcią Panem Tomaszewiczem [Romaszewiczem?] Towarzyszem Chorągwi J.K.M. Aktorem a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione zaginienia pieniędzy to iest tynfow pięciu y szóstakow bitych z szelągami w woreczku które pieniądze Aktorowi nocującemu w domu pozwanego zginęły..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "81",
        "pagina": "pag. 38v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Tomaszewicz [Romaszewicz / Romaszowicz?] (JMć Pan, towarzysz chorągwi JKM, aktor); Stanisław Kilianek (Uczciwy, pozwany z żoną i domownikami); "
            "Lachman Słomowicz (Starozakonny, aktor)"
        ),
        "kategoria": "Dekret dylacyjny / Długi / Zgoda",
        "opis_sprawy": "Trzy wpisy z przełomu lutego i marca 1739 r.: 1) dokończenie sprawy JMci Pana Tomaszewicza przeciw Stanisławowi Kiliankowi — dylacja do dnia jutrzejszego na przysięgę żony i domowników pozwanego o niewinności; 2) wyrok w sprawie Starozakonnego Lachmana Słomowicza przeciw Stanisławowi Kiliankowi o 2 zł długu i 4 garce piwa (nakaz oddania 2 zł oraz 1 zł prowizji, razem 3 zł po jarmarku w Kraśniku; 4 garce piwa sąd umarza, a o siekierę pozwany ma przeprosić); 3) nagłówek sesji z 3 marca 1739 r. (wtorek po niedzieli Oculi, ciąg dalszy na pag. 39).",
        "kwoty_i_podatki": "2 zł długu + 1 zł prowizji = 3 zł; 4 garce piwa (umorzone)",
        "transkrypcja": (
            "38v\n"
            "...na co Sąd między Stronami Sprawy Wyrozumiawszy daie dylacyą do dnia jutrzeyszego aby żona pozwanego z domownikami swymi wykonała Jurament iako o tych pieniądzach nie wiedzą ani ich nie brali.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Starozakonnym Lachmanem Słomowiczem Aktorem a Pozwanym Uczciwym Stanisławem Kiliankiem ato ratione złotych dwóch długu y czterech garncow piwa Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany oddał złotych dwa y ze słuszney prowizyi złoty ieden co uczyni złotych trzy po tutejszym Jarmarku w Kraśniku, a cztery garce piwa Sąd umarza, o siekierę zaś pozwany ma Aktora przeprosić.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia post Dominicam Oculi pxa 1739no Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "82",
        "pagina": "pag. 39",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Litman (Niewierny Żyd, aktor); Stanisław Mendala (Uczciwy, pozwany); "
            "Antoni Winiarz (Uczciwy, aktor z żoną); Mikołaj Grzymek (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret cywilny / Pobicie i grabież",
        "opis_sprawy": "Dwa wpisy z 3 marca 1739 r. (wtorek po niedzieli Oculi): 1) dekret w sprawie Niewiernego Litmana Żyda przeciw Stanisławowi Mendali o 8 fur (pozwany przyznał 6 fur, jedną odrobił, nie dostał od aktora 2 zł do drugiej fury, dał 2 zł i 1 zł 6 gr) — sąd nakazuje pozwanemu odwieźć furę bez prawnych terminów lub oddać 2 zł po jarmarku kwietniowym; 2) początek sprawy Antoniego Winiarza z małżonką przeciw Sławetnemu Mikołajowi Grzymkowi o kożuch wzięty we 3 zł za składkę przed spaleniem miasta oraz o popychanie i szarpanie aktorki, która potem chora leżała i do grzechu przyszła (dokończenie na pag. 39v).",
        "kwoty_i_podatki": "8 fur / 6 fur, 2 zł, 1 zł 6 gr; kożuch we 3 zł za składkę",
        "transkrypcja": (
            "39.\n"
            "W sprawie y Akcyj między Niewiernym Litmanem Żydem Aktorem a Pozwanym Uczciwym Stanisławem Mendalą ato ratione pożyczanych pieniędzy złotych ośmiu pozwanemu, pozwany nie przyznaie tylko zł: 6 tenże pozwany przyznaie iż ze złotych 6 odrobił furami od iedney fury nie dodał mu Aktor złotych dwa do drugiey fury nie dodał zł: tych dwóch y gr 24 tenże pozwany dał Aktorowi złotych ieden y gr 6 Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu widząc strony obiedwie uparte y do Juramentu skłonne więc Sąd unikając obrazy Pana Boga między stronami a do tego widząc pozwanego bardzo podupadłego któremu Sąd nakazuie aby bez żadnych prawnych terminów furę swoią odwiózł za złotych dwa inquantum zaś by fury tych 2 złotych nie odwiózł ma ich Aktorowi oddać po Jarmarku Kwietniowym.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Antonim Winiarzem y Małżonką iego Aktorami a Pozwanym Sław: Mikołajem Grzymkiem ato ratione kożucha wziętego we 3 zł za składkę co pograbienie było przed spaleniem miasta na czynsz y szarwark y strony poszamotania Aktorki na ten czas przez które poszarpanie Aktorka chorą leżała y do grzechu przyszła co się pozwany do tego nie przyznaie aby Aktorkę miał szamotać albo bić iako y sama Aktorka wymawia tylko przyznaie że Moskal bił który chodził z pozwanym który był na ten czas szafarzem. Ten zaś kożuch zagrabiony pozwany zaniósł do klasztoru iako wiadomo iest Urzędowi y podczas zgorzenia klasztoru y całego miasta zgorzał y tak wiele innych rzeczy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "83",
        "pagina": "pag. 39v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Antoni Winiarz (Uczciwy, aktor z żoną); Mikołaj Grzymek (Sławetny, pozwany); "
            "Leybuś Boruchowicz (Starozakonny, aktor); Marcin Latosiewicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret / Dylacja / Taksa zboża",
        "opis_sprawy": "Trzy wpisy z marca 1739 r.: 1) dokończenie dekretu w sprawie Antoniego Winiarza z małżonką przeciw Mikołajowi Grzymkowi — pozwany ma zwrócić co dał za kożuch, przeprosić oboje małżonków, a za kożuch aktorka odbierze 2 zł ze składki; 2) sprawa z 6 marca 1739 r. (piątek przed niedzielą Laetare) Starozakonnego Leybusia Boruchowicza przeciw Marcinowi Latosiewiczowi o 12 zł 4 gr (pozwany przyznaje 2 zł na siekierę i 2 zł na trunnę, twierdząc, że resztę odrobił) — dylacja do środy na regestr; 3) Targ Śródopostny każdego zboża (korzec miary lubelskiej): pszenica ozimia bardzo wyborna 9 zł 10 gr, jara pszenica 6 zł, żyto ozimie i jare 5 zł, jęczmień i tatarka 4 zł, owies 3 zł 10 gr, grochu na targu nie było.",
        "kwoty_i_podatki": "2 zł ze składki za kożuch; 12 zł 4 gr długu (2 zł na siekierę, 2 zł na trunnę); ceny zboża: 9 zł 10 gr, 6 zł, 5 zł, 4 zł, 3 zł 10 gr",
        "transkrypcja": (
            "39v\n"
            "...innych rzeczy którym szacunku nie masz Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu aby dał Aktor [nadpisane: przywrócił] co dał za kożuch lubo iey nie bił iednak powinien był mitygować y przeprosić tak Aktora iako y Aktorkę. Za kożuch zaś lubo nie był więcey odbierze złotych 2 ze składki do Boryszu resztę wydatek swóy.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria 6ta ante Dominicam Laetare pxa 1739 Anno\n"
            "W sprawie y Akcyj między Starozakonnym Leybusiem Boruchowiczem Aktorem a Pozwanym Uczciwym Marcinem Latosiewiczem ato ratione Złotych 12 gr 4 a pozwany nie przyznaie tylko złotych dwa co wziął na siekierę y tarcie dwie co wziął na trunnę y powiada pozwany żem więcey nie winien tylko to co przyznawam y gdybym mu wszystko odrobił więc sprawie daie się dylacya do środy blisko przyszłey aby Aktor z regestrami swemi przyszedł y według regestru co będzie w nim rachowania pod temi terminami ma pozwany stawać bez pozwu.\n"
            "Targ Śródopostny Każdego in genere Zboża w iakiey Cenie było Korzec ieden Miary Lubelskiey:\n"
            "Pszenica Ozimia bardzo Wyborna po Zło: 9 y po gr 10\n"
            "Jara Pszenica po Złotych 6\n"
            "Żyto Ozimie y Jare w iedney cenie po Zło: 5\n"
            "Jęczmień y Tatarka po Złotych 4\n"
            "Owies po Złotych 3 y gr 10\n"
            "Grochu na Targu nie było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "84",
        "pagina": "pag. 40",
        "data_rok": "1739 (wzm. 1733)",
        "osoby_i_podmioty": (
            "Józef Jazdzik (Sławetny, aktor); Jan Koziołek (młodzieniec, pozwany); Grzegorz Kępa (współwinny pobicia z 1733 r.); "
            "Tomasz Szymański (Uczciwy, młynarz podmiejski, protestant z matką żony); Mikołaj Grzymek (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret karny / Protestacja o pobicie",
        "opis_sprawy": "Dwa wpisy z marca 1739 r.: 1) dekret z 11 marca 1739 r. (środa po niedzieli Laetare) w sprawie Sławetnego Józefa Jazdzika przeciw Janowi Koziołkowi młodzieńcowi o okaliczenie w głowę i pobicie po plecach wg obdukcji z 17 sierpnia 1733 r. — pozwany ma dać aktorowi 8 zł, przeprosić publicznie przy urzędzie, dać sądowi 1 grzywnę i siedzieć 1 dzień w więzieniu (z prawem regresu wobec Grzegorza Kępy); 2) początek protestacji z 24 marca 1739 r. (wtorek po Palmowej Niedzieli) Tomasza Szymańskiego młynarza podmiejskiego przeciw Mikołajowi Grzymkowi o pobicie laską w nocy na drodze publicznej oraz uderzenie matki żony protestanta w gębę aż wpadła do sieni w winiarni Lizżey (dokończenie na pag. 40v).",
        "kwoty_i_podatki": "8 zł za okaliczenie dla J. Jazdzika + 1 grzywna sądowi",
        "transkrypcja": (
            "40.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Dominicam Laetare pxa 1739no Anno\n"
            "W sprawie y Akcyj między Sławetnym Jozefem Jazdzikiem Aktorem sprawy a pozwanym Janem Koziołkiem Młodzieńcem ato ratione okaliczenia w głowę Aktora y pobicia po plecach iako Obducia świadczy Sub Actu Feria 2da post Festum Assumptionis in Coelum Gloriossimae Mariae Virginis pxa 1733 Anno Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany dał Aktorowi za okaliczenie y pobicie złotych ośm y żeby Aktora publice przy Urzędzie przeprosił Sądowi pozwany aby dał Grzywnę iednę y w więzieniu aby siedział dzień ieden. A że się pokazało w Obdukcyj że y Grzegorz Kępa bił Aktora więc pozwany za przyściem iego do Kraśnika ma wolne prawo rozsadzić z nim.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia post Dominicam Palmarum pxa 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Tomasz Szymański Młynarz Podmieyski Solennie się protestował przeciw Sławetnemu Mikołaiowi Grzymkowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego protestanta idącego w nocy do swego domu bez dania okazyi na drodze publiczney pogobłował y laską po grzbiecie bił y słowami nieuczciwemi znieważył na ktory hałas Matka Żony protestanta przyszedłszy iako mogąc chciała umitygować którey pomieniony Mikołay Grzymek dał w gębę aż do sieni wpadła w Winiarni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "85",
        "pagina": "pag. 40v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Tomasz Szymański (młynarz podmiejski, protestant); Mikołaj Grzymek (pozwany); "
            "Jerzy Jarecki (mieszczanin miasta Bełżyc, kwitujący); Józef Radomski (szwagier, kwitowany); "
            "Jakub Łysirowicz [Jakub Lysirowicz] (Starozakonny, cyrulik, protestant z żoną i córką); Stanisław Kilianek (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Kwitacja między miastami / Protestacja o pobicie",
        "opis_sprawy": "Trzy wpisy z przełomu marca i kwietnia 1739 r.: 1) dokończenie protestacji Tomasza Szymańskiego ('w winiarni Lizżey, na co ma świadectwo'); 2) kwitacja Jerzego Jareckiego mieszczanina miasta Bełżyc (nieumiejącego pisać, znak krzyża) na rzecz szwagra swego Józefa Radomskiego z wszelkich pretensji posagowych z żony; 3) początek protestacji z 6 kwietnia 1739 r. (poniedziałek po niedzieli Misericordiae) Starozakonnego Jakuba Łysirowicza cyrulika przeciw Stanisławowi Kiliankowi o uderzenie jego córki dwa razy o ziemię i późniejsze najście z żoną izdebki protestanta oraz pobicie go przy obcych ludziach (dokończenie na pag. 41).",
        "kwoty_i_podatki": "Brak (kwitacja z pretensji majątkowych i skarga o pobicie)",
        "transkrypcja": (
            "40v\n"
            "...Lizżey na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażony zeznaię tym skryptem moim iż ia poznawszy musaiącą [?] szwagra swego imieniem nazwanego Jozefa Radomskiego do którego żadney wielkiey pretensyi za te wszystkie pretensye moie biorę iego z żoną z urzędu za pozwoleniem Urzędu Mieyskiego y to wszystko co przy nim zastałem z którego odebrania kwituię y na to swą rękę własną kładę pisać nieumiejący swą ręką własną kładę znak krzyża świętego:\n"
            "Jerzey Jarecki Mieszczanin Miasta Bełżyc +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Misericordiae pxa 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Jakub Łysirowicz Cyrulik Mieszkaiący w Wielkiey Targi [?] protestował przeciw Uczciwemu Stanisławowi Kiliankowi iż on bez dania okazyi corkę protestantową dwa razy uderzył o ziemię y płaszczyk zgomatoną rozbił dowiedziawszy się protestant o tym że corkę iego bił poszedł y przyszedł do Kilianka mówiąc do niego za co wy mnie Stanisławie dziecię bijecie w tym się tenże Stanisław Kilianek protestanta konfundował y psie złodzieiu iak wezmę laszczugą prać co widząc protestant żeby hałas był większy poszedł do swey Izdebki w tym przychodzi Kilianek z swoią żoną do Izdebki protestantowey nie dosyć że go konfundował po rzuceniu ale w iego mieszkaniu powtornie konfundował przy ludziach obcych y iego żona dwa razy padła niepodnosita..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "86",
        "pagina": "pag. 41",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jakub Łysirowicz (protestant); Stanisław Kilianek (pozwany); "
            "Jan Boguta (Uczciwy, obdukowany / instygator); Andrzej Flijbiowicz (burmistrz kraśnicki); "
            "Adam Sołoniak (burmistrz kraśnicki); Szymon Marszałek (deputat najwyższych sądów Trybunału Zamoyskiego); "
            "Józef Latosiewicz (ławnik); Andrzej Sadowski (pisarz); "
            "Michał Truszeloński [Michał Truszelowski?] (Urodzony Pan, pocztowy, świadek); Wojciech Zakowski (pozwany)"
        ),
        "kategoria": "Obdukcja rany / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z kwietnia 1739 r.: 1) dokończenie protestacji Jakuba Łysirowicza ('na protestanta że się musiał krwią złać'); 2) obdukcja Jana Boguty dokonana przez burmistrzów Andrzeja Flijbiowicza i Adama Sołoniaka, deputata Trybunału Zamoyskiego Szymona Marszałka, ławnika Józefa Latosiewicza i pisarza Andrzeja Sadowskiego — rana nad uchem lewym na skroni po uderzeniu kłonicą, wielki ból głowy i głuchota na oba ucha; 3) inkwizycja z 20 kwietnia 1739 r. (poniedziałek przed św. Wojciechem) na instancję Jana Boguty — świadek Urodzony Pan Michał Truszeloński pocztowy zeznaje o kłótni Jana Boguty z Wojciechem Zakowskim o płot i gnój oraz uderzeniu Boguty kłonicą (por. pag. 41v–42).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "41.\n"
            "...na protestanta że się musiał krwią złać.\n"
            "Sub Eodem Actu\n"
            "Na Affektacyą Uczciwego Jana Boguty kondeścendowali Sławetni Mężowie Andrzey Flijbiowicz, Adam Sołoniak Burmistrze Krasniccy, Szymon Marszałek Deputat Naywyższych Sądow Trybunału Zamoyskiego, Jozef Latosiewicz Ławnik, et N. Andrzey Sadowski Pisarz którzy pod przysięgą na Urząd Swóy widzieli raz nad Uchem lewym na skroni dużo napuchły kłonicą uderzony od którego uderzenia uchem lewym krew szła z Ucha lewego Tenże pomieniony obductant utyskuie na głowę że niezmierny ból w głowie czuie y na obadwa ucha nic nie słyszy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sancti Adalberti pxa 1739no Anno\n"
            "Na Instancyą Uczciwego Jana Boguty wysłuchana iest Inkwizycya którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Urodzony Pan Michał Truszeloński Pocztowy Sub Bona Conscientia zeznał przyszedłem z Miasta y zastałem stojącego Jana Bogutę na swym Gruncie przy płocie potym wyszedłszy Woyciech Zakowski y poszedł do płota oparłszy o żerdzi nic nie mówiąc Jan Boguta mówiąc do Zakowskiego ey bój się Boga nie dosypuj gnoiu gnijesz płot moy ale iedziesz y szczysz na niego y rzekł do siebie żeś pijany a drugi mu odpowiedział że tyś nietrzeźwy wziąwszy Zakowski kłonicę ledwo co się go spytał Jan Boguta żona kogo kłonicę bierzesz y w tym punkcie poszedłem do stajni w tym wyjdąc na dwór aż już leży Jan Boguta w swym ogrodzie sadzie przy płocie porzuciwszy tę łopatę podbiegłem do niego podniósłszy Jana Bogutę o sobie podjąłem go trzeźwie y potym mówiłem do Zakowskiego że pamiętaj zaś niewinnie człowieka z świata zgładził y rzekł do mnie co tobie do tego zabitony tego zupełnie potym wstał y na ławę go położył."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "87",
        "pagina": "pag. 41v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Janowa Bogucina (Uczciwa, aktorka); Adamowa Skutczyna (siostra Jana Boguty, aktorka); "
            "Wojciech Zakowski (Uczciwy, pozwany); trzej rękojmie za W. Zakowskiego (Uczciwi); "
            "Wojciechowa Kurdyszowa (Uczciwa, wdowa, aktorka); Józef Jazdzik (Sławetny, pozwany); "
            "Jan Boguta (obdukowany); Andrzej Flijbiowicz (burmistrz); Franciszek Rosidło (burmistrz); "
            "Franciszek Piotrowicz (ławnik); Mikołaj Grzymek (ławnik)"
        ),
        "kategoria": "Dekret dylacyjny / Spór rolny / Wizja chorego",
        "opis_sprawy": "Trzy wpisy z kwietnia 1739 r.: 1) sprawa Janowej Boguciny i Adamowej Skutczyny (siostry Jana Boguty) przeciw trzem rękojmiom za Wojciecha Zakowskiego o uderzenie w głowę kłonicą — dylacja do piątku; 2) wyrok z 24 kwietnia 1739 r. (piątek po św. Wojciechu) w sprawie wdowy Wojciechowej Kurdyszowej przeciw Sławetnemu Józefowi Jazdzikowi o tatarczysko po zmarłym mężu, które pozwany zaorał i zasiał — nakaz odorać 4 dni po przyszłej niedzieli; 3) początek wizji chorowitego Jana Boguty dokonanej przez burmistrzów Andrzeja Flijbiowicza i Franciszka Rosidłę oraz ławników Franciszka Piotrowicza i Mikołaja Grzymka (dokończenie na pag. 42).",
        "kwoty_i_podatki": "4 dni odrobku / odorania tatarczyska",
        "transkrypcja": (
            "41v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwemi Janową Boguciną y Adamową Skutczyną Siostrą Jana Boguty Aktorkami A Pozwanemi Uczciwemi Trzema Mężami rekomizantami za Uczciwego Woyciecha Zakowskiego ato ratione Uderzenia w Głowe kłonicą na Gruncie iego własnym Męża Aktorki A ponieważ Obie strony tak Aktorowa iako y Pozwana proszą o dylacyą do czasu ferowalnego więc Sąd przychylając się do Stron daie dylacyą Stronom Obiema do Piątku blisko przyszłego aby dwóch rekomizantów y pozwany bez pozwow pod temi terminami stawali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Adalberti 1739no Anno\n"
            "W sprawie y Akcyj między Uczciwą Woyciechową Kurdyszową Wdową Aktorką a Pozwanym Sławetnym Jozefem Jazdzikiem ato ratione Tatarczyska stay czworga na których miała Aktorka tatarkę y swego bydlęcia po uprawiała które tatarczysko pozwany pługiem y zasiał Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu aby teraz a naydaley po przyszłey blisko Niedzieli Cztery dni odorał.\n"
            "Sub Eodem Actu\n"
            "Wizya Chorowitego Jana Boguty do którego z Oboynego Urzędu byli deputowani Sławetni Mężowie Andrzey Flijbiowicz Franciszek Rosidło Burmistrze Franciszek Piotrowicz Mikołay Grzymek Ławnicy iż Mężowie widzieli dużo słabego pomienionego Jana Bogutę który utyskował że ciężki ból cierpi w głowie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "88",
        "pagina": "pag. 42",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jan Boguta (poszkodowany); Janowa Bogucina (żona Jana Boguty, aktorka); Adamowa Skutczyna (siostra Jana Boguty, aktorka); "
            "Wojciech Zakowski (pozwany); "
            "Wojciech Wardęga (Uczciwy, instygator); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz)"
        ),
        "kategoria": "Dekret o pobicie / Wizja szkody",
        "opis_sprawy": "Cztery wpisy z przełomu kwietnia i maja 1739 r.: 1) dokończenie wizji Jana Boguty ('wie y po wszystkim ciele'); 2) dekret w sprawie żony i siostry Jana Boguty przeciw Wojciechowi Zakowskiemu o uderzenie kłonicą w głowę wg obdukcji z poniedziałku po niedzieli Misericordiae 1739 r. — pozwany prosił o dylację do zgody, a sąd nakazał mu złożyć 8 zł na staranie o zdrowie chorego; 3) wizja z 28 kwietnia 1739 r. (wtorek przed śś. Filipem i Jakubem) na afektację Wojciecha Wardęgi przez ławników Jana Morela i Mikołaja Grzymka oraz pisarza Andrzeja Sadowskiego: oglądanie chałupy i wykopania dwojga drzewiny z gruntu Wardęgi; 4) nagłówek sesji z 29 kwietnia 1739 r. (środa przed śś. Filipem i Jakubem, ciąg dalszy na pag. 42v).",
        "kwoty_i_podatki": "8 zł na leczenie Jana Boguty",
        "transkrypcja": (
            "42.\n"
            "...wie y po wszystkim ciele.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj ratione uderzonego Jana Boguty kłonicą w głowę nad uchem od którego uderzenia krew z Ucha szła według Obdukcyj zapisaney Sub Actu Feria Secunda post Dominicam Misericordiae pxa 1739no któremu Uczniu dają winę Woyciechowi Zakowskiemu o które uderzenie dały były Akcyą Żona y Siostra tegoż Jana Boguty między któremi stanął Dekret dylatorius Sub Actu Feria Secunda ante Festum S. Adalberti Episcopi pxa 1739no Anno o ktorą dylacyą prosił pomieniony Woyciech Zakowski mówiąc że się stanie to iż abym Jana Bogutę zagodził. A ponieważ do tych czas strony Aktorowey nie zagodził dlatego Sąd widząc że coraz w większey słabości zdrowia zostaie y do ugody przyjść nie chce któremu nie wiedząc co się stanie dlatego dekretuie Sąd nakazuie pozwanemu aby za to uderzenie poszedł za które miał staranie ośm złotych żeby mógł iako nayprędzey przyjść do zdrowia.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum SS Philippi et Jacobi Apostolorum pxa 1739no Anno\n"
            "Na Affektacyą Uczciwego Woyciecha Wardęgi byli deputowani Sław: Mężowie Jan Morel, Mikołay Grzymek Ławnicy Andrzey Sadowski Pisarz na oglądanie Chałupy y Wykopania dwojga drzewiny iako w ogrodzie one się w gront co się pokazało że Chałupę wiatr po obdzierał Jabłonkę iednę y Gruszeczkę iednę wykopaną z gruntu Woyciecha Wardęgi y w ogrodzie nie się także pokazało się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum SS Philippi et Jacobi Apostolorum pxa 1739no Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "89",
        "pagina": "pag. 42v",
        "data_rok": "1739 (wzm. 1738)",
        "osoby_i_podmioty": (
            "Marcin Wardęga (Uczciwy, aktor z żoną); Maciej Wilczek (Uczciwy, pozwany); "
            "Augustyn Popowicz (nieboszczyk, wzm. 1738); "
            "Andrzej Boguta (Uczciwy, zeznający zapis); Maryanna Bogucina (żona Andrzeja Boguty)"
        ),
        "kategoria": "Dekret gruntowy / Zapis testamentowy",
        "opis_sprawy": "Dwa wpisy z kwietnia 1739 r.: 1) dekret w sprawie Marcina Wardęgi z małżonką przeciw Maciejowi Wilczkowi o dwa stajka na niwce kłopotowskiej (zastaw na 11 zł wg karty nieboszczyka Augustyna Popowicza z 1738 r.) oraz wykopanie jabłonki i gruszeczki — jedno stajko pozwany ma ustąpić aktorom na zasiew, drugie trzymać przez dwie lecie jeśli 6 zł nie oddadzą, chałupę zreperować, drzewka wkopać albo nowe dać, plus 2 grzywny sądowi i 1 dzień więzienia; 2) początek zapisu z 30 kwietnia 1739 r. (czwartek przed śś. Filipem i Jakubem) Uczciwego Andrzeja Boguty zdrowego na ciele i umyśle na rzecz żony (dokończenie na pag. 43).",
        "kwoty_i_podatki": "11 zł zastawu (6 zł na wykup stajka); 2 grzywny sądowi",
        "transkrypcja": (
            "42v\n"
            "W sprawie y Akcyj między Uczciwym Marcinem Wardęgą y Małżonką iego Aktorami a Pozwanym Uczciwym Maciejem Wilczkiem ato ratione dwojga stajek na niwce kłopotowskiey na których staykach ma pozwany złotych 11 jako karta świadczy z podpisem ręki nieboszczyka Augustyna Popowicza w Roku 1738 na to stayko dana za te stayko zastawnym sposobem, pozwany powiada że te stayko na wiosnę. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany Aktorom ustąpił iednego stayka do ninieyszego nawożenia drugie zaś stayko pozwany ma trzymać przez dwie lecie a po wyjściu dwóch rokow powinni Aktorowie pozwanemu oddać złotych sześć a inquantum by Aktorowie tych złotych 6 nie oddali to pozwany trzymać ma póki nie oddadzą złotych zaś Sześć na co Sąd pozwanemu za mieszkanie w chałupie w którey się daie za mieszkanie iakowykolwiek reparacyi to ią zdezelował. Za krzaki zaś dwa jabłonkę y gruszeczkę co się ważył pozwany wykopywać z gruntu Aktorow a w swym gruncie wkopać więc ma to drzewko wykopać z swego gruntu a wkopać kiedy były na gruncie Aktorow tym Aktorom ma dać pozwany za koszta prawne y wykopanie drzewiny grzywien dwie Sądowi kary y więzienia dzień siedzieć.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum SS Philippi et Jacobi Apostolorum pxa 1739no Anno\n"
            "Przed tymże Urzędem Oboym przysięgłym y Aktorami przysięgłymi Krasnickiemi personaliter stanąwszy Uczciwy Andrzey Boguta będąc na ciele y umyśle zdrowym ani..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "90",
        "pagina": "pag. 43",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Andrzej Boguta (Uczciwy, zeznający zapis); Maryanna Bogucina [?] (żona Andrzeja Boguty); "
            "Janek Lewicki [Janek Lezowski?] (Niewierny, aktor); Mosiek Lewicki [Mosiek Lezowski?] (Niewierny, aktor); "
            "Piotr Potokowicz (Sławetny, pozwany); "
            "Michał Sołoniak (Uczciwy, protestant); Adam Sołoniak (burmistrz, woźny); brat młodszy Michała Sołoniaka (wspomniany)"
        ),
        "kategoria": "Zapis / Dekret o dług / Protestacja i obdukcja",
        "opis_sprawy": "Trzy wpisy z maja 1739 r.: 1) dokończenie zapisu Andrzeja Boguty na rzecz swojej żony na nieruchomości Bydakowskiej leżącej na Przedmieściu Piaskim po żonie nieboszczce (zapis niedokończony, 'gdyż jego żyć tey cwierci nie chciał, gdyż iest wpis sprecyz.'); 2) dekret z 15 maja 1739 r. (piątek przed Zielonymi Świątkami) w sprawie Niewiernych Janka i Mośka Lezowskich [Lewickich?] przeciw Sławetnemu Piotrowi Potokowiczowi o 3 zł 6 gr za skóry — pozwany ma oddać Jankowi 3 zł 15 gr i Mośkowi 3 zł po jarmarku urzędowskim, a drugą połowę nazajutrz po św. Fabianie; 3) protestacja Michała Sołoniaka oraz obdukcja jego ran (prawa ręka, bok prawy blisko pachwiny pchnięty widłami, twarz gnojem oszpecona) przez woźnego Adama Sołoniaka burmistrza — pobicia dopuścił się brat jego młodszy.",
        "kwoty_i_podatki": "3 zł 6 gr za skóry (nakaz: 3 zł 15 gr Jankowi i 3 zł Mośkowi)",
        "transkrypcja": (
            "43.\n"
            "...żadnym błędem uwiedziony jaśnie jawnie dobrowolnie wyraźnemi y byrzkliwemi słowy wyznał iż on na imię swey żonie na zapisie na Bydakowskiey na Przedmościu Piaskim leżącey po żonie swey nieboszczce Ten zapis dlatego nie iest skończony gdyż jego żyć tey ćwierci nie chciał gdyż iest wpis sprecyzowano.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Pentecostes pxa 1739 Anno\n"
            "W sprawie y Akcyj między Niewiernemi Jankiem y Moskiem Lezowskimi [Lewickimi?] Aktorami a Pozwanym Sław: Piotrem Potokowiczem ato ratione złotych trzech y groszy sześciu winnych Aktorom za skóry Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu aby Jankowi dał złotych 3 gr 15 po Jarmarku Urzędowskim Mośkowi złotych 3 na tenże czas drugą zaś połowę aby oddał pozwany nazajutrz po świętym Fabianie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Michał Sołoniak solennie się z wielkim żalem protestował y swe rany aby zapisane były pomienionego Urzędu prosił które rany takowe są: naprzód na ręce prawey między łokciem y pięścią raz do krwi obity y z skóry obdarty o członek, na teyże ręce drugi raz niewielki zły do krwi obity ale z skóry obdarty. Na boku prawym blisko pachwiny raz siny y krwią zaszły żelazem widłami pchnięty który raz w okrągłości był iako tynf, na lewey ręce raz między pięścią y łokciem do krwi obity y z skóry obdarty na długość tego razu na dwa cale ki. Tenże obduktant pokazał wszystką twarz y oczy to gnojem oszpecony któremu pobicie dał widzieć Urzędowi Adamowi Sołoniakowi Burmistrzowi Krasnickiemu a bratu swemu młodszemu na co obduktant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "91",
        "pagina": "pag. 43v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Syn Rymarzowej wdowy (obdukowany); Rymarzowa (wdowa, matka); syn Kazimierza Łysaka (sprawca pobicia); Kazimierz Łysak (ojciec sprawcy); "
            "Oszyja Moskowicz (Starozakonny, obywatel kraśnicki); Wielmożny JMć Pan Kommissarz (wspomniany); "
            "Jan Ćwiek (Uczciwy, z żoną, manifestujący)"
        ),
        "kategoria": "Obdukcja / Areszt sądowy / Manifestacja",
        "opis_sprawy": "Trzy wpisy z maja/czerwca 1739 r.: 1) obdukcja z 29 maja 1739 r. (piątek po Bożym Ciele) syna wdowy Rymarzowej, którego bydło pasąc pokrwawił syn Kazimierza Łysaka (rozdrapana twarz, skrwawiona koszula, włóczył go za czuprynę i bił pięściami w głowę i po plecach); 2) wpis z 10 czerwca 1739 r. (środa przed św. Antonim Wyznawcą): Starozakonny Oszyja Moskowicz obywatel kraśnicki przywołany z rozkazu Wielmożnego JMci Pana Kommissarza na przysięgę Jana Ćwieka z małżonką o ukradzioną przędzę — Oszyja zaaresztował sprawę do bytności Pana Kommissarza; 3) manifestacja Jana Ćwieka z małżonką przeciw Oszyi Moskowiczowi o przymuszanie do przysięgi i zaaresztowanie sprawy.",
        "kwoty_i_podatki": "Przędza kowana (przedmiot sporu)",
        "transkrypcja": (
            "43v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Corporis Christi Domini pxa 1739\n"
            "Obductio Syna Rymarzowey Wdowy którego pokrwawił bydło pasąc syn Kazimierza Łysaka który miał twarz skrwawioną koszulę iako na piersiach y na podołku to że utyskował na tłuk powiadając że mi go rozdrapał y włocząc mnie za czuprynę y pięściami bił w głowę y po plecach leżącego na ziemi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Antonij Confessoris pxa 1739no Anno\n"
            "Przed tenże Urząd personaliter stanąwszy będąc przywołanym Starozakonny Oszyia Moskowicz Obywatel Krasnicki ażeby był przy Juramencie z rozkazu Wielmożnego JMci Pana Kommissarza Janowi Cwiekce y Małżonce iego nakazanym ato ratione prządku kowanego pomienionemu Oszyi Moskowiczowi ukradzionego który Jurament pomieniony Oszyia Moskowicz przyaresztował do bytności Wielmożnego JMci Pana Kommissarza któremu Cwiekami małżonkami chce się oko w oko o swe pretensye rozsądzić.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Jan Cwieka z Małżonką swoią solennie się manifestowali przeciw Starozakonnemu Oszyi Moskowiczowi iż oni oboie mając w suplice swey naznaczony Jurament aby się odprzysięgli jako prządku kowanego niewidzieli pomienionemu Oszyi Moskowiczowi do którego Juramentu Oszyia Moskowicz aresztował do bytności Wielmożnego JMci Pana Kommissarza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "92",
        "pagina": "pag. 44",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Maciej Kidacz (Uczciwy, protestant / aktor z żoną); Józef Koza (Uczciwy, pozwany)"
        ),
        "kategoria": "Taksa zboża / Protestacja / Dekret dylacyjny",
        "opis_sprawy": "Trzy wpisy z czerwca 1739 r.: 1) Targ w niedzielę przed św. Janem Chrzcicielem (22 czerwca 1739 r.): pszenica ozimia piękna 10 zł, jara 9 zł, żyto ozimie i jare 5 zł, jęczmień i tatarka 4 zł, owies 3 zł 15 gr, grochu nie było; 2) protestacja z 22 czerwca 1739 r. (poniedziałek po 4. niedzieli po Zesłaniu Ducha Św.) Macieja Kidacza z obdukcją ran zadanych kijami/kołami (bok prawy pod piersią, ręka prawa napuchła, noga prawa ze skóry obdartą, bity za czuprynę i włosy wraz z żoną) przez Józefa Kozę; 3) dekret dylacyjny w sprawie Macieja Kidacza z małżonką przeciw Józefowi Kozie o pobicie — dylacja do piątku na dział majątku z udziałem wszystkich uprawnionych.",
        "kwoty_i_podatki": "Ceny zboża: 10 zł, 9 zł, 5 zł, 4 zł, 3 zł 15 gr",
        "transkrypcja": (
            "44.\n"
            "Actum Crasnicij Coram Officio Composito Feria Secunda ante Festum Sancti Joannis Baptistae pxa 1739no\n"
            "Targ w Niedzielę przed Świętym Janem Chrzcicielem Każdego in genere Zboża Korzec Lubelskiey Miary:\n"
            "Pszenica Ozimia piękna po Złotych 10\n"
            "Pszenica Jara piękna po Złotych 9\n"
            "Żyto Ozimie y Jare w iedney cenie po Zło: 5\n"
            "Jęczmień y Tatarka po Zło: 4\n"
            "Owies po Złotych 3 gr 15\n"
            "Grochu na tym targu nie było\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam 4tam post Pentecostes pxa 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Kidacz Solennie się z wielkim żalem protestował y swe rany kułami pobite pokazał dużo utyskuie na bok prawy pod piersią rękę prawą napuchłą nogę prawą z skóry obdartą za czuprynę bity ułożony y żona iego któremu pobiciu y tłuczeniu za włosy dał winę Uczciwemu Jozefowi Kozie.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Maciejem Kidaczem y Małżonką iego Aktorami a Pozwanym Uczciwym Jozefem Kozą ato ratione pobicia Aktorow w tey sprawie daie się dylacya do Piątku blisko przyszłego ponieważ Aktorowie tego pretendują ażeby między niemi podział uczynić Urzędny więc mają wszyscy stanąć bez pozwow którzy do tego podziału należą oraz y każdy z nich który iakie pretensye ma ażeby wypisane z sobą przynosili."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "93",
        "pagina": "pag. 44v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Maciej Latoszewicz (Uczciwy, aktor); Jakub Baroszewicz (pracowity, ze wsi Pasieki, pozwany); "
            "Wojciech Troyczak (Uczciwy, młodzianek, instygator); Wojciechowa Sitarska (Uczciwa, wdowa, matka żony Jana Boguty, pozwana); "
            "Jan Boguta (Uczciwy, zięć pozwanej); Gierszon Eliaszowicz (Niewierny Żyd, przeszły arendarz stróski)"
        ),
        "kategoria": "Dekret cywilny / Sprawa o kradzież na arendzie",
        "opis_sprawy": "Dwa wpisy z 3 lipca 1739 r. (piątek przed 6. niedzielą po Zesłaniu Ducha Św.): 1) dekret w sprawie Macieja Latoszewicza przeciw pracowitemu Jakubowi Baroszewiczowi ze wsi Pasieki o klacz kupioną, która zdechła u pozwanego — sąd nakazuje po połowie szkodować i oddać aktorowi 16 zł 15 gr na jarmarku po św. Franciszku w Wyżnicy; 2) początek sprawy na instancję Wojciecha Troyczaka młodzianka przeciw wdowie Wojciechowej Sitarskiej (matce żony Jana Boguty) obwinionej o wyjęcie pieniędzy pijanemu i śpiącemu na ganku u Niewiernego Gierszona syna Eliaszowego, przeszłego arendarza stróskiego, gdzie służyła za kucharkę — sąd nakazał jej wyspowiadać się i wykonać jurament (dokończenie na pag. 45).",
        "kwoty_i_podatki": "16 zł 15 gr (połowa szkody za zdechłą klacz)",
        "transkrypcja": (
            "44v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Dominicam 6tam post Pentecostes pxa 1739no Anno\n"
            "W sprawie y Akcyj między Uczciwym Maciejem Latoszewiczem Aktorem sprawy a Pozwanym pracowitym Jakubem Baroszewiczem ze Wsi Pasieki ato ratione klaczy która zdechła u pozwanego a ta klacz była kupiona według powieści tak Aktora iako pozwanego którey klaczy lubo nie dał był zaraz tylko in są [?] pozwany potym powtornie znowu Aktor tę klacz odebrał a dał iey co zdechła iako przyznał pozwany że u niego była przez tydzień y robił nią którey nie powinien był pozwany odbierać widząc iż zastał ią y nie robić nią ale ją powinien był zaraz lub nazaiutrz odprowadzić Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby swoy szkupie zdechłey per medium szkodowali to iest ma oddać pozwany Aktorowi złotych 16 gr 15 na Jarmarku po święcie Świętego Franciszka w Wyżnicy co zaś z sobą sprawili na drodze ma pozwany eo instanti Aktorowi oddać.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Woyciecha Troyczaka Młodzianka była przed Sąd nasz przywołana Uczciwa Woyciechowa Sitarska Wdowa a Matka Żony Uczciwego Jana Boguty która będąc obwiniona od pomienionego Woyciecha Troyczaka o iego wyięte pieniądze śpiącemu na ganku podpiłemu będąc na ganku u Niewiernego Gierszona Żyda Eliazsowego Syna a przeszłego Arendarza Struszkiego która to pomieniona Wdowa w tymże za służebną kucharkę służyła więc tey pomienioney Wdowie takowy nasz Sąd przypadł ponieważ się ekskuzowała że nie iest uczyniąca tego aby miała te pieniądze wziąć więc miała się pierwey wyspowiadać a po spowiedzi swóy aby przysięgą jurament wykonała jako nie brała tych pieniędzy ani wie o takowym ktoby wziął więc taż pomieniona Wdowa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "94",
        "pagina": "pag. 45",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (instygator); Wojciechowa Sitarska (wdowa, pozwana); "
            "Wawrzyniec Szadziło (quondam); Ewa Szadziłowa (quondam); "
            "Maciej Szadziło [Matyasz Szadziło] (syn); Maryanna Kidaczowa (córka); Maciej Kidacz (mąż Maryanny); "
            "Zofia Bałassina (córka); Stanisław Bałassa (mąż Zofii); Jadwiga Szadziłówna (córka, panna); "
            "Anna Kozina (córka); Józef Koza (mąż Anny)"
        ),
        "kategoria": "Odesłanie do jurysdykcji dworskiej / Wizja i donacja rodzinna",
        "opis_sprawy": "Dwa wpisy z 3 lipca 1739 r.: 1) dokończenie sprawy Wojciecha Troyczaka przeciw Wojciechowej Sitarskiej — sąd nie przypuścił jej do juramentu i odesłał sprawę do jurysdykcji dworu stróskiego, ponieważ Żydzi do jurysdykcji miejskiej nie należą; 2) wizja chałupki i ogródka na Przedmieściu Podlesiu po zmarłych Wawrzyńcu Szadzile i żonie jego Ewie, oszacowanych na 40 zł, po których zostało 5 dzieci: syn Maciej oraz córki Maryanna (żona Macieja Kidacza), Zofia (żona Stanisława Bałassy), Jadwiga (panna) i Anna (żona Józefa Kozy). Troje dzieci daruje swoje części Józefowi Kozie i Annie z obowiązkiem opieki nad Jadwigą i spłaty długu 18 zł na rzecz Macieia Kidacza (dokończenie na pag. 45v).",
        "kwoty_i_podatki": "40 zł (taksa chałupki i ogródka na Podlesiu); 18 zł długu (14 zł na pogrzeb matki i żony, 4 zł reszty)",
        "transkrypcja": (
            "45.\n"
            "...na dzień piątkowy naznaczony do Juramentu stanęła y Jurament chciała wykonać ale Sąd nasz Jey do Juramentu nie chciał przypuścić odkładając tę sprawę do Jurysdykcyi Dworu Struzkiego ponieważ Żydzi do naszego Sądu Jurysdykcyi nie należą ktorą sprawę odsyłamy na Sąd Dworski.\n"
            "Sub Eodem Actu\n"
            "Wizya Chałupki y Ogrodku małego na Przedmieściu Podlesiu leżących quondam Wawrzyńca Szadziły y Ewy Małżonki iego po których to Małżonkach zmarłych zostało dzieci pięcioro Syn Maciey [zapisane najpierw Matyasz] y Corki cztery dwie są posażnych starszych Maryanna która za Małżonkiem Uczciwym Maciejem Kidaczem druga Zofia Małżonka Uczciwego Stanisława Bałassy trzecia Jadwiga która ieszcze iest panną czwarta Anna a Małżonka Uczciwego Jozefa Kozy która chałupka iest otaksowana y ogrodek Urzędnie złotych 40. Ci zaś pomienieni troje dzieci iako to Syn Maciey, Maryanna y Zofia z Mężami swemi na to zezwalającemi zdrowi będąc na ciele y umyśle nie przymuszeni ani błędem uwiedzeni zeznali y wyrazliwemi słowy wyznali iż my swoje cząstki na nas przypadające daruiemy Uczciwemu Jozefowi Kozie y tego żonie Annie zięciowi y siostrze oraz naszey siostrze Jadwidze która ma siedzieć przy Jozefie y Annie Kozach małżonkach do Woli Bożey y Jey. Na któreych chałupce y ogrodku znayduie się długu przyznanego Macieia Kidacza od którego długu ta chałupka y ogrodek ma wolne spłacenie być to iest złotych ośmnaście które ma Maciey Kidacz u Macieja Szadziły. Co zaś iest powtorne długu Macieja Kidacza złotych 14 które wydał na pogrzeb matki ich y żony swojey a siostry tychże pomienionych więc ma te złotych 14..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "95",
        "pagina": "pag. 45v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Józef Koza (nabywca z żoną Anną); Maciej Szadziło (donator / dłużnik); Maryanna Kidaczowa (donatorka); "
            "Zofia Bałassina (donatorka); Maciej Kidacz (szwagier, wierzyciel); "
            "Kazimierz Barankowicz (Sławetny, protestant); Benedykt Strzałkowski (Sławetny, burmistrz, pozwany)"
        ),
        "kategoria": "Donacja / Zobowiązanie długu / Protestacja",
        "opis_sprawy": "Cztery wpisy z lipca 1739 r.: 1) dokończenie donacji Szadziłów na rzecz Józefa Kozy z podpisami krzyżowymi Macieja Szadziły, Maryanny Kidaczowej i Zofii Bałassiny; 2) skrypt dłużny Macieia Szadziły na 18 zł na rzecz szwagra Macieia Kidacza (12 zł płatne na św. Marcin 1739 r., 6 zł na dalszy czas); 3) protestacja z 16 lipca 1739 r. (czwartek po św. Małgorzacie) Sławetnego Kazimierza Barankowicza przeciw Sławetnemu Benedyktowi Strzałkowskiemu burmistrzowi o uderzenie końcem laski w piersi; 4) nagłówek sesji z 17 lipca 1739 r. (piątek po św. Małgorzacie, ciąg dalszy na pag. 46).",
        "kwoty_i_podatki": "18 zł długu (12 zł na św. Marcin 1739 r., 6 zł później)",
        "transkrypcja": (
            "45v\n"
            "...płacić Jozef Koza z małżonką swoją a naydaley przed S. Michałem bez żadnych prawnych terminow na to zaś uczynienie donacyi czasy wiecznemi przy Urzędzie iako pisać nieumiejętni swemi rękami własnemi znak krzyża świętego położyli:\n"
            "Maciey Szadziło +\n"
            "Maryanna Kidaczowa +\n"
            "Zofia Bałassina +\n"
            "Sub Eodem Actu\n"
            "Niżey na piśmie wyrażony zeznaię skryptem moim iż będąc winnym za ciotkę Uczciwemu Maciejowi Kidaczowi złotych Nro 18 których przy Urzędzie zgodziłem się żem powinien oddać za złotych 18 złotych 14 które takowym sposobem powinien oddać lub żona moia albo moi sukcesorowie na Swięty Marcin w Roku Ninieyszym 1739 złotych 6 złotych zaś ośm na dalszy czas y nie razem powinienem oddać bez wszelkich kosztow y prawnych terminow na co krzyż kładę Maciey Szadziło +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sanc. Margarithae Virginis pxa 1739\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Kazimierz Barankowicz Solennie się z wielkim żalem protestował przeciw Sławetnemu Benedyktowi Strzałkowskiemu Burmistrzowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego protestanta uderzył końcem laski w piersi na co ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae pxa 1739 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "96",
        "pagina": "pag. 46",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Benedykt Strzałkowski (Sławetny, burmistrz, reprotestant); Kazimierz Barankowicz (Sławetny, pozwany); "
            "Piotr Potokowicz (Sławetny, protestant); Lewek Eliaszowicz (Niewierny Żyd, pozwany); "
            "Labawińscy (krewni Lewka z ośmioma mieszczanami)"
        ),
        "kategoria": "Reprotestacja / Protestacja o pobicie w gospodzie",
        "opis_sprawy": "Dwa wpisy z lipca 1739 r.: 1) reprotestacja z 17 lipca 1739 r. Sławetnego Benedykta Strzałkowskiego burmistrza przeciw Sławetnemu Kazimierzowi Barankowiczowi o potrójne znieważenie słowne przy ludziach wiarygodnych ('żebyś takowego burmistrzowstwa córko trzewikowego już nie miał') i o zadanie złodziejstwa; 2) początek protestacji z 28 lipca 1739 r. (wtorek po św. Annie) Sławetnego Piotra Potokowicza przeciw Niewiernemu Lewkowi Eliaszowiczowi i jego krewnym Labawińskim oraz ośmiu mieszczanom o pobicie w domu przy kuflu piwa i gorzałce (rozbicie szklanki, porwanie za czuprynę i wywleczenie ze stołu aż do komory, dokończenie na pag. 46v).",
        "kwoty_i_podatki": "Półkwarty gorzałki i kwarta piwa",
        "transkrypcja": (
            "46.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Benedykt Strzałkowski Burmistrz reprotestował się przeciw Sławetnemu Kazimierzowi Barankowiczowi iż on po trzy razy słowy nieuczciwemi przy ludziach wiary godnych reprotestanta beszcześcił iako to że któremukolwiek Burmistrzowstwu za corką trzewikową już nie mówić okolicznie ale mówił że pysk obije powtore małżonkę reprotestantową napadłszy na rynek także słowy beszcześcił że twóy mąż zadał córce mej niepodciwość powiedał na gospodzie ledwo co zaś protestant z kościoła wyszedł któremu zadał złodzieystwo na co reprotestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sanctae Annae pxa 1739 Anno\n"
            "Przed tymże Urzędem osobiście stanąwszy Sław: Piotr Potokowicz Solennie się protestował przeciw Niewiernemu Lewkowi Eliaszowiczowi y przeciwko iego krewnym którzy do pomocy iemu byli iż protestanta Labawińscy w iego domu z ośmioma mieszczanami któremi tylko półkwarty gorzałki wynił za które zaraz zapłacił potym sobie kazał dać kwartę piwa którey mu dać nie chciano w tym się protestant rozgniewawszy a do tego podpitą będąc tą szklanką gorzałczaną uderzył o ziemię za tę szklankę słusznie nie ekwiwaluiąc od protestanta aby za nią zapłacił. Wszystkich krewnych prawie zebrawszy przyszedłszy do protestanta do stołu za czuprynę pochwyciwszy od stołu pociągnęli aż do komory za czuprynę targali y kułakami bili iedni z przodu a drudzy z tyłu y z bokow..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "97",
        "pagina": "pag. 46v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Piotr Potokowicz (Sławetny, protestant / pozwany); Lewek Eliaszowicz (Starozakonny, reprotestant z żoną i bratową)"
        ),
        "kategoria": "Protestacja / Reprotestacja",
        "opis_sprawy": "Trzy wpisy z przełomu lipca i sierpnia 1739 r.: 1) dokończenie protestacji Piotra Potokowicza przeciw Lewkowi Eliaszowiczowi o targanie za czuprynę i wywleczenie z izby; 2) reprotestacja z 5 sierpnia 1739 r. (środa przed Przemienieniem Pańskim) Starozakonnego Lewka Eliaszowicza przeciw Sławetnemu Piotrowi Potokowiczowi o przyjście nocą mocno podpitego, żądanie czwartego kufla piwa, uderzenie konfuzą/kułakiem? i stłuczenie szkła oraz wypchnięcie go z domostwa; 3) nagłówek sesji z 6 sierpnia 1739 r. (czwartek w dzień Przemienienia Pańskiego, ciąg dalszy na pag. 47).",
        "kwoty_i_podatki": "Trzy kufle piwa (żądany czwarty)",
        "transkrypcja": (
            "46v\n"
            "...tym się nie kontentuiąc już powtornie za czuprynę porwawszy wypchnęli iako złoczyńcę iakiego y to wołali na protestanta żeś cały cech okradł o co się iterum atque iterum protestant protestuie tak o swe targanie y duże tłoczenie za czuprynę y wywleczenie za czuprynę iak z izby tak y z sieni na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Transfigurationis Christi Domini pxa 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Lewek Eliaszowicz Solennie się reprotestował przeciw Sław: Piotrowi Potokowiczowi iż on przyszedłszy w dom protestantów podpitym dużo będąc iuż twardym mrokiem y kazał sobie dać piwa kufel y dali mu piwa trzy kufle ieden po drugim po tym chciał y czwarty kufel piwa a na ten czas dziewka protestantowa utrąciła w zamek klucz y nie mogła mu piwa dać aż poszła żona protestantowa piwa pożyczyć w podle u swey bratowey a że mu zaraz nie dano uderzył konfuzią [?] o ziemię po tym iako żona przyniosła piwo widząc co hałasy czyni a nie było szkła tłucze ale y zabrał się wytargać protestanta nie chciała dać więcey mu piwa co on po tym rozgniewawszy się chciał więcey szkła tłuc protestant też piwa dać nie myśląc długo za co niepysznego wypchnęli z domostwa y zamknęli się na co protestant ma ludzi z tey ktorzy byli przy tym hałasie.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quinta ipso Festo Transfigurationis Christi Domini pxa 1739no Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "98",
        "pagina": "pag. 47",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Leybuś Eliaszowicz [Lewek Eliaszowicz] (Niewierny, instygator); "
            "Maryanna Leszkowiczowa Cieślina (Uczciwa, wdowa, świadek); Piotr Potokowicz (pozwany); "
            "ojciec Leszkowy [ojciec Lewkowy?] (wspomniany)"
        ),
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Dwa wpisy z sierpnia 1739 r.: 1) inkwizycja z 6 sierpnia 1739 r. na instancję Niewiernego Leybusia [Lewka] Eliaszowicza — świadek Uczciwa Maryanna Leszkowiczowa Cieślina wdowa zeznaje o awanturze Piotra Potokowicza w karczmie (wypicie dwóch kufli piwa z starą białogłową i półkwaterek gorzałki, zablokowanie piwnicy, rzucenie garncem i kuflem w dziewkę, uderzenie gospodyni w głowę pięścią i rozerwanie rękawa u koszuli gospodarza, aż świadek pobiegła po ojca Leszkowego/Lewkowego, by go wypchnęli); 2) nagłówek sesji z 11 sierpnia 1739 r. (wtorek po św. Wawrzyńcu, ciąg dalszy na pag. 47v).",
        "kwoty_i_podatki": "Dwa kufle piwa, półkwaterek gorzałki",
        "transkrypcja": (
            "47.\n"
            "Na Instancyą Niewiernego Leybusia [nadpisane: Lewka] Eliaszowicza wysłuchana iest Inkwizycya którey Inkwizycyi sequitur tenor talis:\n"
            "Uczciwa Maryanna Leszkowiczowa Cieślina Wdowa sub Conscientia zeznała iż ia będąc na ten czas kiedy się hałasował Piotr Potokowicz z Lewkiem oto naprzód kazał sobie dać piwa kufel y drugi wypili z starą białogłową którey nie znam a ta białogłowa była dużo podpita także kazał dać półkwaterek gorzałki y wypili potym kazał dać więcey piwa dziewka żydowska poszła do piwnice po piwo y utrąciła klucz y nie mogli otworzyć w tym się Piotr Potokowicz rozgniewawszy a igon [?] łał z garnczkiem kałny od komina iako rzucił kuflem dobrze co mnie samego nie okaliczył po tym gospodarz rzekł że co to robicie nie szaluycie a on za to słowo skoczywszy do gospodarza nuż go zabrać, gospodyni chciała ratować iako męża on gospodynią w głowę pięścią uderzył y za rękaw u koszuli gospodynią porwał y rozerwał rękaw u koszuli w tym pobiegłam do oyca Leszkowego [Lewkowego?] dać znać ociec przyszedł iako słaby rzekł co temu pijakowi czynić y tam słyszała żeby mieli złodzieystwo zadawać Piotrowi Potokowiczowi w ten czas kiedy go wypchnęli aby hałasów nie czynił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sancti Laurentij Martyris pxa 1739 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "99",
        "pagina": "pag. 47v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Jakubowa Biedcka [Biedecka?] (Uczciwa, młynarka grzebienna, protestantka); Paweł Winiarz [Paweł Wiatkowski / Wiątkowski?] (Uczciwy, pozwany); "
            "Marcinowa Ćwiekowa (Uczciwa, świadek); "
            "Szymonowa Truskawina (wdowa po Wojciechu Tokarzu, protestantka); Wojciech Tokarz (Sławetny, niegdy zmarły); "
            "Pawłowa Swieclina [Swieclińska?] (Uczciwa, córka Truskawiny); Franciszek Potokowicz (Sławetny, brat Pawłowej Swiecliny, wuj); "
            "Franciszek Rosidło (Sławetny, rezydent na ten czas, pozwany); żołnierz skarbowy; dwaj strażnicy miejscy; sługa miejski"
        ),
        "kategoria": "Protestacje (zniewaga i konfiskata chleba)",
        "opis_sprawy": "Dwa wpisy z 11 sierpnia 1739 r. (wtorek po św. Wawrzyńcu): 1) protestacja Uczciwej Jakubowej Biedckiej młynarki grzebiennej przeciw Pawłowi Wiatkowi [Wiątkowi?] o wyzywanie od kurew i usiłowanie pobicia kijem na drodze w obecności Marcinowej Ćwiekowej, która kupiła wieprza od protestantki; 2) początek protestacji Uczciwej Szymonowej Truskawiny wdowy (niegdy małżonki Sławetnego Wojciecha Tokarza) wraz z córką Pawłową Swiecliną i Franciszkiem Potokowiczem (bratem jej, wujem) przeciw Sławetnemu Franciszkowi Rosidle rezydentowi o zabranie chleba ze straganu w dzień św. Wawrzyńca przez żołnierza skarbowego, dwóch strażników miejskich i sługę miejskiego (dokończenie na pag. 48).",
        "kwoty_i_podatki": "Wieprz (zakup); chleb zabrany ze straganu",
        "transkrypcja": (
            "47v\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Jakubowa Biedcka Młynarka Grzebienna Solennie się protestowała przeciw Uczciwemu Pawłowi Wiatkowi [Wiątkowi?] który zapomniawszy bojaźni Bożey y miłości bliźniego protestanty zadał zaś kurwy iest co mówiąc nie raz ale kilkadziesiąt razy a nie tylko kurwa mówił ale kurwa nad kurwami y bestya y kijem na drodze zastąpiwszy chciał bić przy którym wywoływaniu tych słów była Uczciwa Marcinowa Ćwiekowa która na ten czas kupione wieprze od protestantki gnała z protestantką.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwa Szymonowa Truskawina Wdowa z Sławetnym niegdy zmarłym Woyciechem Tokarzem Małżonka a teraznieysza Secundi Voti Uczciwa Pawłową Swiecliną córką swoją oraz z Sławetnym Franciszkiem Potokowiczem Bratem rodzonym Pawłowey Swiecliny a wujem rodzonym protestantki która się z wielkim żalem protestowała y z wyżey pomienionemi przeciw Sławetnemu Franciszkowi Rosidle a na ten czas Rezydentowi teraz iż on zapomniawszy bojaźni Bożey y miłości bliźniego w dzień Święty Wawrzyńca Świętego publice na Rynku chleb przedawaiący tenże pomieniony Pan Rezydent przyprowadził z sobą żołnierza skarbowego, strażnikow dwóch mieyskich y sługę mieyskiego któ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "100",
        "pagina": "pag. 48",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Szymonowa Truskawina (protestantka); Pawłowa Swieclina (córka); Franciszek Potokowicz (wuj); Franciszek Rosidło (rezydent, pozwany); "
            "Michał Sołoniak (Uczciwy, protestant); Szymon Marszałek (Sławetny, deputat Trybunału Zamoyskiego, pozwany z żoną); "
            "Maciej Nadrowicz [Maciej Nadrożowicz?] (Uczciwy, mieszczanin zaklikowski, pobity)"
        ),
        "kategoria": "Protestacje (konfiskata chleba i pobicie)",
        "opis_sprawy": "Trzy wpisy z sierpnia 1739 r.: 1) dokończenie protestacji Szymonowej Truskawiny przeciw Franciszkowi Rosidle (o zabranie chleba i znieważenie matki oraz córki); 2) protestacja z 17 sierpnia 1739 r. (poniedziałek po św. Jacku) Uczciwego Michała Sołoniaka przeciw Sławetnemu Szymonowi Marszałkowi deputatowi Trybunału Zamoyskiego o spoliczkowanie i potarganie za włosy zarówno protestanta, jak i Uczciwego Macieja Nadrożowicza mieszczanina zaklikowskiego w dzień niedzielny na gospodzie oraz o wylanie kwaterki gorzałki przez żonę Szymona Marszałka; 3) nagłówek sesji z 20 sierpnia 1739 r. (czwartek po św. Jacku, ciąg dalszy na pag. 48v).",
        "kwoty_i_podatki": "Kwaterka gorzałki (wylana ze szklanki)",
        "transkrypcja": (
            "48.\n"
            "...rym rozkazał aby protestantkę zaraz za chlebem wzięli do matki wydostając ze mnie tę skargę kuławił czym się protestantka nie broniła wziąć ale y owszem za to dziękowała y do nog upadała protestantka z matką swoją któremu rwał nie tylko protestantce ale y matce kurwę zadawał na które sławetny panie mają pomienieni protestanci świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sancti Jacentij Confessoris pxa 1739\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Michał Sołoniak Solennie się z wielkim żalem protestował przeciw Sławetnemu Szymonowi Marszałkowi Deputatowi Naywyższych Sądow Tryb: Zamoy: który protestanta bez dania okazyi policzkował y za włosy targał w Dzień Niedzielny na co protestant ma świadectwo. W tenże dzień na teyże gospodzie siedząc Uczciwy Maciey Nadrożowicz Mieszczanin Zaklikowski którego tenże pomieniony Szymon Marszałek dawszy policzek za włosy targał a to z tey racyi że sobie kazał dać kwaterkę gorzałki którey gorzałki w szklance zostało trzecia część gorzałki w tym przyszła małżonka Sław: Szymona Marszałka podpitą będąc tę gorzałkę w imię szklankę wylała o którey gorzałce tenże mieszczanin Zaklikowski rzekł iey że Pani na co moię gorzałkę wylewasz w swą gorzałkę wejź się markotną uczyniwszy poczęła płakać y z płaczem do męża poszła żaląc się przed nim na tegoż pomienionego mieszczanina Zaklikowskiego którego konfundował po dwakroć od Sław: Szymona Marszałka.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sancti Jacentij Confessoris pxa 1739 Anno"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part3 + records_part4

with open("/home/ubuntu/workspace/Gen/main_data_j31_part4.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j31_part4.json: {len(combined)} rekordów (skany 1-{len(combined)}).")
