import json

with open("main_data_j24_part12.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 301,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 146r (pag. 146)",
        "data_rok": "1749",
        "data_szczegolowa": "21 III 1749 (Feria Sexta ante Dominicam Passionis)",
        "kategoria": "Dekret Reiny Gąsiorczykowej z Budzynia przeciw zięciowi Wawrzyńcowi Jesiowi o kwaterę Pilachowską; zastaw ogródka Rymarzowskiego",
        "osoby_i_podmioty": "Reina Gąsiorczykowa (z Budzynia); Jakub Jarmiak [Jóźwiak?] (zięć); Wawrzyniec Jeś (zięć); Augustyn Piotrowczyk; Jędrzej Rymarczyk; Marcin Rymarczyk",
        "kwoty_podatki": "70 zł (obiad żałobny); 10 zł; 26 zł (zastaw z 1727 r.)",
        "opis_pozycji": "1) Wyrok z 21 III 1749 r. w sprawie pracowitej Reiny Gąsiorczykowej ze wsi Budzynia i jej zięcia Jakuba Jarmiaka [Jóźwiaka?] przeciw zięciowi Wawrzyńcowi Jesiowi o kwaterę pola zwaną Pilachowską (zapisaną testamentem z 10 XI 1729 r. wraz z obowiązkiem sprawienia obiadu za 70 zł): sąd utrzymuje Wawrzyńca Jesia przy kwaterze. 2) Początek rezygnacji sukcesorów ogródka Rymarzowskiego zastawionego w 1727 r. za 26 zł Augustynowi Piotrowczykowi.",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Passionis Proxima Anno Domini 1749 [21 III 1749].\n"
            "W sprawie y akcyi między pracowitą Reiną Gąsiorczykową ze wsi Budzynia aktorką y Jakubem Jarmiakiem [Jóźwiakiem?] zięciem jej, "
            "a pozwanym uczciwym Wawrzyńcem Jesiem przedmieszczaninem kraśnickim a to racyone kwatery pola nazwaney quondam Pilachowską "
            "którą kwaterę testamentem zapisała pomienionemu Wawrzyńcowi Jesiowi zięciowi swemu sub actu die 10 9bris Anno Domini 1729... "
            "sprawił obiad za duszę tak matki żony swey pierwszego małżeństwa jako też za duszę żony swey y córki za który obiad spendował "
            "pomieniony Wawrzyniec Jeś złotych siedmdziesiąt... na które mu są dekretem przyznane sub actu Feria Sexta ante Dominicam Oculi "
            "Anno Domini 1742... za donacyą złotych dziesięć... Sąd tedy między stronami sprawy wyrozumiawszy y dokumenta przeczytawszy... "
            "przysądzamy Wawrzyńcowi Jesiowi... aby tę kwaterę trzymał y zażywał jako swoią własną wiecznemi czasy.\n"
            "Sub Eodem Actu. My niżey na podpisie wyrażeni sukcessorowie ogródka Rymarzowskiego leżącego wedle Szarikowskiey [Sządzikowskiey?] "
            "łąki któren ogródek iest zastawny w złotych dwudziestu sześciu jako karta świadczy w roku 1727 dana uczciwemu Augustynowi "
            "Piotrowczykowi... [ciąg dalszy na fol. 146v]."
        ),
        "uwagi": "Paginacja 146; początek Partii 13 (skany 301–325); wzmianka o testamencie z 1729 r. i dekrecie z 1742 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 302,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 146v",
        "data_rok": "1749",
        "data_szczegolowa": "21–23 III 1749",
        "kategoria": "Zapis ogródka Rymarzowskiego; sprawa Jankla Rzeźnika z Marcinem Rymarczykiem; inkwizycje Wojciecha Tokarczyka i cyrulika Herszka Eljaszowicza",
        "osoby_i_podmioty": "Augustyn Piotrowczyk; Jędrzej Rymarczyk; Marcin Rymarczyk; Jankiel Rzeźnik; Wojciech Tokarczyk; Wojciech Buś (świadek); Bartłomiej [Czolej?]; Tużyński [Suzyński?]; Herszek Eljaszowicz (cyrulik); Paweł Żabka (z Polichny, świadek); Estera Cyrulikowa (żona Herszka); Jakub Cyrulik; Gierszyn (syn Jakuba Cyrulika)",
        "kwoty_podatki": "3 zł; półgarca miodu",
        "opis_pozycji": "1) Dokończenie zapisu ogródka Rymarzowskiego dla Augustyna Piotrowczyka (podpisy krzyżykami Jędrzeja i Marcina Rymarczyków). 2) Wyrok w sprawie Jankla Rzeźnika przeciw Marcinowi Rymarczykowi o 3 zł za krowę i obiecane cielę. 3) Zeznanie Wojciecha Busia na instancję Wojciecha Tokarczyka. 4) Zeznanie Pawła Żabki ze wsi Polichny i protest Estery Cyrulikowej przeciw Jakubowi Cyrulikowi i jego synowi Gierszynowi o zranienie kamieniem w głowę.",
        "transkrypcja": (
            "Augustynowi Piotrowczykowi którego ogródka żaden szukać z swemi sukcessorami wiecznemi czasy... nie będziemy powinni... "
            "Jędrzey Rymarczyk (+), Martinus Rymarczyk (+), Marcin Rymarczyk (+).\n"
            "Sub Eodem Actu. W sprawie y akcyi między Niewiernym Janklem Rzeźnikiem aktorem a pozwanym uczciwym Marcinem Rymarczykiem "
            "a to racyone przyobiecanego cielęcia... za krowę... Sąd nakazuie... na mać pozwanemu aktorowi złotych trzy teraz zaraz.\n"
            "Sub Eodem Actu. Na Instancyą Uczciwego Wojciecha Tokarczyka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Wojciech Buś zeznał żem słyszał od Bartłomieja [Czoleja?] co się przede mną chwalił żem kupił Panu Tużyńskiemu "
            "[Suzyńskiemu?] półgarca miodu...\n"
            "Sub Eodem Actu. Na Instancyą Niewiernego Herszka Eljaszowicza Cyrulika wysłuchana iest Inkwizycya:\n"
            "1mus Testis Pracowity Paweł Żabka ze wsi Polichny zeznał żem przyjechał w swey potrzebie do Cyrulika... żona Cyrulikowa z izby "
            "wyszła, do niey przybiegłszy syn Jakuba Cyrulika Gierszyn cisnął kamieniem na żonę Cyrulikową y uraził ją w głowę.\n"
            "Sub Eodem Actu. Przed tymże Urzędem personaliter stanąwszy Niewierna Estera [Saska?] małżonka Herszka Cyrulika solennie z wielkim "
            "płaczem protestowała się przeciw Niewiernemu Jakubowi Cyrulikowi y Gierszynowi synowi Jakuba Cyrulika [ciąg dalszy na fol. 147r]."
        ),
        "uwagi": "Zatarg dwóch rodzin cyrulików żydowskich w Kraśniku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 303,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 147r (pag. 147)",
        "data_rok": "1749",
        "data_szczegolowa": "24 III 1749 (Feria Secunda post Dominicam Passionis)",
        "kategoria": "Dekret Wojciecha Tokarczyka przeciw Bartłomiejowi Łapce o dług sprzed 58 lat; proces Mikołaja Biegaya o skradziony pniak pszczół",
        "osoby_i_podmioty": "Estera Cyrulikowa; Wojciech Tokarczyk; Bartłomiej Łapka; Matyasz Tokarczyk (zmarły); Jan Tkaczyk (zmarły); Mikołaj Biegaj [Biegay]; Bartłomiej Czolej [Czołoj?]; Kazimierzowa Tokarczykowa (wdowa); Jan Tokarczyk",
        "kwoty_podatki": "30 zł (sprzed 58 lat) -> 29 zł; 2 grzywny aktorowi; 1 grzywna sądowi",
        "opis_pozycji": "1) Dokończenie protestu Estery Cyrulikowej. 2) Sesja z 24 III 1749 r.: wyrok w sprawie Wojciecha Tokarczyka przeciw Bartłomiejowi Łapce o 30 zł pożyczonych przez Matyasza Tokarczyka Janowi Tkaczykowi przed 58 laty na staje pola na Rabińcu (nakaz spłaty 29 zł i grzywny za fałszywe podanie przed rewizorem). 3) Początek procesu Mikołaja Biegaya przeciw Bartłomiejowi Czolejowi i wdowie Kazimierzowej Tokarczykowej o pniak pszczół wycięty nocą z choiny przy granicy popkowskiej.",
        "transkrypcja": (
            "zapomniawszy boiaźni Bożey y miłości bliźniego bez dania okazyi kamieniem ranił w głowę... ranę prezentowała na lewey stronie nad skronią.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Passionis Proxima Anno Domini 1749 [24 III 1749].\n"
            "W sprawie y akcyi między uczciwym Wojciechem Tokarczykiem aktorem a pozwanym uczciwym Bartłomiejem Łapką a to racyone złotych "
            "trzydziestu... Matyasz Tokarczyk wuj aktorów nieboszczykowi Janowi Tkaczykowi pożyczonym sposobem na staje pola na Rabińcu "
            "od lat pięćdziesiąt ośmiu do oddania pieniędzy... Sąd nakazuie pozwanemu ażeby po świętym Wojciechu w roku ninieyszym nazajutrz "
            "oddał aktorowi złotych dwadzieścia y dziewięć... za to zaś udanie y niewinny koszt aktorowi ma dać pozwany grzywien dwie y "
            "sądowi grzywnę iedną...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Sławetnym Mikołajem Biegajem aktorem a pozwanym uczciwym Bartłomiejem Czolejem y "
            "uczciwą Kazimierzową Tokarczykową wdową a to racyone pniaka pszczół które pszczoły wlazły do ula a ten ul był na zacięgach "
            "na choinie przy granicy Popkowskiey, któren pniak pszczół wziął nocnym sposobem z Janem Tokarczykiem [ciąg dalszy na fol. 147v]."
        ),
        "uwagi": "Paginacja 147; sprawa długu sięgającego 58 lat wstecz (ok. 1691 r.) oraz kradzieży pszczół z barci.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 304,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 147v",
        "data_rok": "1749",
        "data_szczegolowa": "24 III, 10 IV i 15 IV 1749 (Feria 5ta post Pascha; Feria 3tia post Conductus)",
        "kategoria": "Dekret na Bartłomieja Czoleja; obdukcja Wojciecha Łączki; kompromis starszych synagogi kraśnickiej z Ickiem Jarosławskim (wadium 100 grzywien)",
        "osoby_i_podmioty": "Mikołaj Biegaj; Bartłomiej Czolej; Kazimierzowa Tokarczykowa; Wojciech Łączka; Józef Koza; Tomasz Młynarczyk; Jakub Młynarzowy; Icek Oszya; Dawid Leyzorowicz; Berek Abraamowicz; Icek Jarosławski; Abuś",
        "kwoty_podatki": "4 grzywny do kaplicy Różańcowej; 2 grzywny aktorowi; 3 grzywny sądowi; 4 zł 20 gr; wadium 100 grzywien",
        "opis_pozycji": "1) Wyrok na Bartłomieja Czoleja (4 grzywny do kaplicy Różańcowej, 2 aktorowi, 3 sądowi) oraz na Kazimierzową Tokarczykową (zwrot 4 zł 20 gr). 2) Sesja z 10 IV 1749 r.: obdukcja Wojciecha Łączki pobitego za Józefem Kozą przez Tomasza Młynarczyka i Jakuba Młynarzowego. 3) Sesja z 15 IV 1749 r.: kompromis starszych synagogi kraśnickiej (Icek Oszya, Dawid Leyzorowicz, Berek Abraamowicz) z Ickiem Jarosławskim pod wadium 100 grzywien na skarb (arbitrzy Dawid Leyzorowicz i Abuś).",
        "transkrypcja": (
            "Sąd nakazuie ażeby dał aktorowi grzywien cztery [?], do kaplicy Różańcowey grzywien cztery, w kościele grzywien dwie, sądowi "
            "grzywien trzy... Kazimierzowey Tokarczykowey... ma pójść na więzienie póki nie odda złotych czterech y gro. 20.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta post Pascha Proxima Anno Dni 1749 [10 IV 1749].\n"
            "Obdukcia Uczciwego Wojciecha Łączki który takowe rany prezentował: na rogu głowy raz krwawy... bok prawy począwszy od łopatki "
            "aż do pasa sini... któremu pobiciu daie winę Tomaszowi Młynarczykowi y Jakubowi Młynarzowemu którego obductanta we dwóch "
            "mieyscach tu w mieście dogoniwszy na drodze za Józefem Kozą bili.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia post Dominicam Conductus Proxima Anno Dni 1749 [15 IV 1749].\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonni Icek Oszya, Dawid Leyzorowicz, Berek Abraamowicz Starsi Synagogi "
            "Kraśnickiey imieniem wszystkich starszych y całego pospólstwa synagogi kraśnickiey zeznali przed pomienionym Urzędem iż się "
            "zdają na kompromis z Ickiem Jarosławskim wiernym, który kompromis obrali sobie Dawida Leyzorowicza z strony starszych a z "
            "Icka zaś Jarosławskiego strony obrany Abuś, którzy to wyż wyrażeni na ten kompromis maią przybrać za superarbitra według swoiey woli... "
            "[ciąg dalszy na fol. 148r]."
        ),
        "uwagi": "Sesje z 10 i 15 IV 1749 r.; ważny akt arbitrażu wewnątrz kahału kraśnickiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 305,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 148r (pag. 148)",
        "data_rok": "1749",
        "data_szczegolowa": "15–17 IV 1749 (Feria 4ta post Conductus; Feria 5ta ante Misericordiae)",
        "kategoria": "Dokończenie kompromisu synagogi (podpisy hebrajskie); sprawa Rodzonka i Tkaczyka z Rymarczykiem o niwkę na Piaskach; obdukcja Agnieszki Pietrzykowej",
        "osoby_i_podmioty": "Icek Oszya; Dawid Leyzorowicz; Berek Abraamowicz; Icek Jarosławski; Stanisław Rodzonek; Antoni Tkaczyk (szwagier); Jędrzej Rymarczyk; Bartosz Rymarczyk (zmarły); Janowa Rodzonkowa (wdowa); Agnieszka Pietrzykowa Cieślina; pasierbica; Szymon [Stanisław Wójcik]",
        "kwoty_podatki": "wadium 100 grzywien; 30 zł -> 4 zł za duszę Rymarzów i 20 zł Jędrzejowi Rymarczykowi",
        "opis_pozycji": "1) Dokończenie kompromisu synagogi z Ickiem Jarosławskim (wadium 100 grzywien na 3 lata, podpisy hebrajskie). 2) Sesja z 16 IV 1749 r.: wyrok w sprawie Stanisława Rodzonka i jego szwagra Antoniego Tkaczyka (działających w imieniu matki Janowej Rodzonkowej) przeciw Jędrzejowi Rymarczykowi o staje roli na Piaskach zwane Pętlikowskie [Piotrkowskie?] sprzedane przed 56 laty przez nieboszczyka Bartosza Rymarczyka (nakaz zapłaty 4 zł za duszę Rymarzów i 20 zł Jędrzejowi Rymarczykowi). 3) Sesja z 17 IV 1749 r.: początek obdukcji Agnieszki Pietrzykowej Cieślinej i jej pasierbicy.",
        "transkrypcja": (
            "któraby strona tym kompromisem nie kontenta ta strona ma dać nieodpuszczonych grzywien sto na skarb... na to dla lepszej wagi y "
            "wiary... dwoma rękami podpisuiemy się [podpisy hebrajskie].\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Conductus Proxima Anno Dni 1749 [16 IV 1749].\n"
            "W sprawie y akcyi między uczciwym Stanisławem Rodzonkiem y uczciwym Antonim Tkaczykiem szwagrem iego aktorami a pozwanym uczciwym "
            "Jędrzejem Rymarczykiem a to racyone staia roli na Piaskach zwanego Pętlikowskie [Piotrkowskie?]... miał nieboszczyk Bartosz "
            "Rymarczyk u zięcia pozwanego złotych trzydzieści jako karta opiewa od lat pięćdziesiąt sześciu... aktorowie imieniem matki "
            "swoiey Janowey Rodzonkowey wdowy... Sąd nakazuie... złotych cztery maią bydz oddane za duszę Rymarzów a złotych dwadzieścia "
            "aby oddane były Jędrzejowi Rymarczykowi...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Misericordiae Proxima Anno Dni 1749 [17 IV 1749].\n"
            "Obductio Agnieszki Pietrzykowej Cieśliney która pokazała takowe rany y pasierbica iey: naprzód Agnieszka Cieślina pokazała raz "
            "w oko prawe tak stłuczone że oko krwią zaszło... pasierbicę zaś wziąwszy za włosy uderzył o ziemię y uderzył podkówką w głowę "
            "y przeciął podkówką głowę aż do kości [ciąg dalszy na fol. 148v]."
        ),
        "uwagi": "Paginacja 148; kolejne odniesienie do transakcji sprzed 56 lat (ok. 1693 r.) oraz podpisy hebrajskie.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 306,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 148v",
        "data_rok": "1749",
        "data_szczegolowa": "17–18 IV 1749 (Feria Sexta ante Dominicam Misericordiae)",
        "kategoria": "Dekret Szymona Pietrzyka przeciw Stanisławowi Wójcikowi; dylacja Ewy Tokarzówny; sprawa Antoniego Tokarza przeciw Jędrzejowi Rymarczykowi",
        "osoby_i_podmioty": "Agnieszka Pietrzykowa; Szymon Pietrzyk (mąż); córka Pietrzyków; Stanisław Wójcik [Woycik]; Ewa Tokarzówna; Wojciech Wilczyński; Antoni Tokarz; Jędrzej Rymarczyk; Marcin Rymarczyk (zmarły)",
        "kwoty_podatki": "7 grzywien aktorowi; 3 grzywny sądowi; 3 dni więzienia; 20 zł w sekwestrze",
        "opis_pozycji": "1) Zakończenie obdukcji Agnieszki Pietrzykowej wskazujące jako sprawcę Stanisława Wójcika. 2) Wyrok z 18 IV 1749 r. w sprawie Szymona Pietrzyka i jego żony przeciw Stanisławowi Wójcikowi o pobicie żony i rozcięcie głowy córce: 7 grzywien aktorowi, 3 grzywny sądowi i 3 dni więzienia. 3) Dylacja w sprawie Ewy Tokarzówny przeciw Wojciechowi Wilczyńskiemu. 4) Początek sprawy Antoniego Tokarza przeciw Jędrzejowi Rymarczykowi o testament po zmarłym Marcinie Rymarczyku i 20 zł w sekwestrze.",
        "transkrypcja": (
            "którym pobiciu daią winę uczciwemu Stanisławowi Woycikowi [Wójcikowi].\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Misericordiae Proxima Anno Domini 1749 [18 IV 1749].\n"
            "W sprawie y akcyi między uczciwym Szymonem Pietrzykiem y małżonką iego aktorami a pozwanym uczciwym Stanisławem Woycikiem "
            "a to racyone pobicia tak aktora małżonki jako też y córki ich którey głowę przeciął... Sąd nakazuie pozwanemu ażeby za "
            "cierpliwość y za koszt prawny dał grzywien siedm, sądowi grzywien trzy y więzienia za klatką aby trzy dni siedział...\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwą Ewą Tokarzówną panną aktorką a pozwanym Sławetnym Wojciechem Wilczyńskim "
            "a to racyone gruntu y chałupy... sąd daie dylacyą do poniedziałku blisko przyszłego...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Sławetnym Antonim Tokarzem aktorem a pozwanym uczciwym Jędrzejem Rymarczykiem "
            "a to racyone testamentu y dokumentów po nieboszczyku Marcinie Rymarczyku o które się upomina aktor u pozwanego... y o pieniądze "
            "których iest w sekwestrze z niwki Potykowskiey [?] danych według dekretu zł 20... [ciąg dalszy na fol. 149r]."
        ),
        "uwagi": "Sesja z 18 IV 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 307,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 149r (pag. 149)",
        "data_rok": "1749",
        "data_szczegolowa": "18, 21 i 28 IV 1749 (Feria 2da ante i post Dominicam Jubilate)",
        "kategoria": "Rozliczenie spadku po Marcinie Rymarczyku; sprawa Antoniego Tokarczyka z Józefem Łysym o kobyłkę; sprawa Augustyna Piotrowczyka z Piotrem Rodzonkiem",
        "osoby_i_podmioty": "Antoni Tokarz; Jędrzej Rymarczyk; Mateusz Rymarczyk; synowie Wawrzyńca Rymarczyka; Wojciech Żakowski [Żukowski?]; Antoni Tokarczyk; Józef Łysy [Gęsty?]; Augustyn Piotrowczyk; Piotr Rodzonek; Marcin Kępa",
        "kwoty_podatki": "20 zł (4 zł + 4 zł + 12 zł) i 8 zł; 16 zł (za sznur)",
        "opis_pozycji": "1) Rozliczenie spadku po Marcinie Rymarczyku: po 4 zł dla Mateusza Rymarczyka i synów Wawrzyńca, 12 zł dla Jędrzeja Rymarczyka oraz 8 zł długu dla Wojciecha Żakowskiego [Żukowskiego?]. 2) Sesja z 21 IV 1749 r.: sprawa Antoniego Tokarczyka przeciw Józefowi Łysemu [Gęstemu?] o kobyłkę kupioną na jarmarku urzędowskim, która przerwała się w drodze (nakaz przysięgi powoda). 3) Sesja z 28 IV 1749 r.: początek sprawy Augustyna Piotrowczyka przeciw Piotrowi Rodzonkowi o sznur na Kożuszynie [Kożuchowie?] puszczony Marcinowi Kępie za 16 zł.",
        "transkrypcja": (
            "Sąd nakazuie pozwanemu ażeby wprzód na przyszły tydzień tych papierów u siebie nie ma... teraz złotych dwadzieścia maią iść w podział "
            "z których ma się dostać Mathaeuszowi Rymarczykowi zł 4, synom nieboszczyka Wawrzyńca zł 4, Jędrzejowi Rymarczykowi ma się dostać "
            "zł 12, a to z tey racyi że dał jako karta świadczy... Wojciechowi Żakowskiemu [Żukowskiemu?] złotych ośm...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Dominicam Jubilate Proxima Anno Dni 1749 [21 IV 1749].\n"
            "W sprawie y akcyi między Sławetnym Antonim Tokarczykiem aktorem a pozwanym uczciwym Józefem Łysym [Gęstym?] a to racyone kobyłki "
            "kupioney u pozwanego w jarmark urzędowski... odprowadził nazad pozwanemu we środę... nakazuie aktorowi aby przysiągł jako się "
            "tey kobyłce nic stało u aktora...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Jubilate Proxima Anno Dni 1749 [28 IV 1749].\n"
            "W sprawie y akcyi między uczciwym Augustynem Piotrowczykiem aktorem a pozwanym uczciwym Piotrem Rodzonkiem a to racyone sznuru "
            "na Kożuszynie [Kożuchowie?] na który sznur dał pozwany Marcinowi Kępie gotowemi pieniędzmi... co uczyni zł 16... [ciąg dalszy na fol. 149v]."
        ),
        "uwagi": "Paginacja 149; sesje z 21 i 28 IV 1749 r.; wzmianka o jarmarku urzędowskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 308,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 149v",
        "data_rok": "1749",
        "data_szczegolowa": "28 IV 1749",
        "kategoria": "Dwa dekrety w sprawie półtorej ćwierci i chałupy Ewy Tokarzówny, Wojciecha Ćwieka i Wojciecha Wilczyńskiego",
        "osoby_i_podmioty": "Augustyn Piotrowczyk; Piotr Rodzonek; Ewa Tokarzówna; Wojciech Ćwiek; Wojciech Wilczyński",
        "kwoty_podatki": "44 zł 10 gr; 20 zł; 3 zł; 2 grzywny sądowi",
        "opis_pozycji": "1) Dokończenie dylacji Piotrowczyka z Rodzonkiem. 2) Wyrok w sprawie Ewy Tokarzówny i Wojciecha Ćwieka przeciw Wojciechowi Wilczyńskiemu o podział półtorej ćwierci i chałupy (Ewa ma spłacić 44 zł 10 gr, a Wojciech Ćwiek oddać 20 zł i 3 zł Wilczyńskiemu). 3) Wyrok na Wojciecha Ćwieka (2 grzywny sądowi i 1 dzień więzienia) za samowolne zabranie i omłócenie wspólnego owsa bez widza.",
        "transkrypcja": (
            "czy uprawny czyli nieuprawny iest... pozwany też ma stanąć na termin wyżey wyrażony bez pozwu.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwą Ewą Tokarzówną y Wojciechem Ćwiekiem aktorami a pozwanym Sławetnym Wojciechem "
            "Wilczyńskim a to racyone podziału między niemi to iest półtory ćwierci y chałupy... pokazało się z porachunku że mu się "
            "należy spłacić złotych czterdzieści cztery y gro. 10 które ma pomieniona Ewa Tokarzówna spłacić a ćwierć pola przykupić y z "
            "chałupą trzymać... z których to zł 20 Wojciech Ćwiek ma oddać Wojciechowi Wilczyńskiemu zł trzy...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Sławetnym Wojciechem Wilczyńskim aktorem a pozwanym uczciwym Wojciechem Ćwiekiem "
            "a to racyone owsa zasianego przez nieboszczyka... a za violencyą zaś że się ważył bez widza owies brać y omłócić także bez "
            "widza za tę winę ma dać sądowi grzywien dwie y więzienia dzień aby siedział."
        ),
        "uwagi": "Szczegółowy podział majątkowy i kara za samowolny omłot.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 309,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 150r (pag. 150)",
        "data_rok": "1749",
        "data_szczegolowa": "5, 12 i 14 V 1749 (Feria 2da post Cantate; post Rogationum; Feria 4ta post Rogationum)",
        "kategoria": "Dekret Boniakowicza z Jarabkiem; sprawa Jędrzejowej Wójtowej z Budzynia; początek sprawy Jankla Wigdorowicza z Katarzyną Okrasinską",
        "osoby_i_podmioty": "Jan Boniakowicz [Beniakowicz?]; Krzysztof Jarabek [Jarebek?]; Jędrzejowa Wójtowa [Bójkowa?] (z Budzynia); Helena Strzałkowska; Marianna Strzałkowska; Szymon Bańka (zmarły); Jankiel Wigdorowicz; Katarzyna Okrasinska [Krasinska?] (wdowa z Urzędowa)",
        "kwoty_podatki": "1 + 1 + 2 + 2 grzywny; 9 zł długu (umorzone)",
        "opis_pozycji": "1) Sesja z 5 V 1749 r.: wyrok na Krzysztofa Jarabka [Jarebka?] za pobicie Jana Boniakowicza i zbicie więzienia (łącznie 6 grzywien kar i naprawa więzienia). 2) Sesja z 12 V 1749 r.: oddalenie pozwu pracowitej Jędrzejowej Wójtowej [Bójkowej?] z Budzynia przeciw małoletnim sukcesorkom Strzałkowskich Helenie i Mariannie o 9 zł za zboże po Szymonie Bańce. 3) Sesja z 14 V 1749 r.: początek sprawy Jankla Wigdorowicza przeciw wdowie Katarzynie Okrasinskiej z Urzędowa o dług za towar kramarski.",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Cantate Proxima Anno Dni 1749 [5 V 1749].\n"
            "W sprawie y akcyi między uczciwym Janem Boniakowiczem [Beniakowiczem?] aktorem sprawy a pozwanym Krzysztofem Jarabkiem [Jarebkiem?] "
            "uczciwego Pawła synem a to racyone pobicia aktora... nakazuie ażeby pozwany dał aktorowi za niewinne krwi rozlanie y pobicie "
            "tudzież y koszta grzywnę iedną y ażeby go przeprosił, sądowi grzywnę iedną; za zepsowanie zaś więzienia ma dać na naprawę "
            "więzienia grzywien dwie, sądowi że się ważył więzienie psować ma dać grzywien dwie.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Rogationum Proxima Anno Dni 1749 [12 V 1749].\n"
            "W sprawie y akcyi między pracowitą Jędrzejową Wójtową [Bójkową?] ze wsi Budzynia aktorką a pozwanemi uczciwemi Heleną y Marianną "
            "sukcessorkami nieboszczyków Strzałkowskich małżonków a to racyone długu złotych dziewięciu za zboże które to zboże dał nieboszczyk "
            "Szymon Bańka pozwanych rodzicom... sąd zł dziewięć umarza ponieważ żadnych gruntów nie używaią...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Rogationum Proxima Anno Dni 1749 [14 V 1749].\n"
            "W sprawie y akcyi między Niewiernym Janklem Wigdorowiczem aktorem a pozwaną uczciwą Katarzyną Okrasinską [Krasinską?] wdową "
            "mieszczką miasta Urzędowa... że mąż wziął różnego towaru kramarskiego [ciąg dalszy na fol. 150v]."
        ),
        "uwagi": "Paginacja 150; sesje z 5, 12 i 14 V 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 310,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 150v",
        "data_rok": "1749",
        "data_szczegolowa": "14 V 1749 (uniwersał z 7 V 1749)",
        "kategoria": "Dekret Wigdorowicza z Okrasinską; kopia Uniwersału Trybunalskiego z Zamościa dla miast Ordynacji Zamojskiej o zszycie ksiąg",
        "osoby_i_podmioty": "Jankiel Wigdorowicz; Katarzyna Okrasinska [Krasinska?]; Łukasz Derberdaszowicz [Derberdowicz?] (notariusz Trybunału Zamojskiego)",
        "kwoty_podatki": "8 zł 15 gr (4 zł + 4 zł 15 gr)",
        "opis_pozycji": "1) Dokończenie dekretu Jankla Wigdorowicza przeciw Katarzynie Okrasinskiej (spłata 8 zł 15 gr w dwóch ratach). 2) Kopia Uniwersału Trybunalskiego datowanego w Zamościu 7 V 1749 r. (przesłanego z Janowa do Kraśnika 14 V 1749 r.) nakazującego wójtom i burmistrzom miast Ordynacji Zamojskiej (Turobin, Goraj, Janów, Krzeszów, Tarnogród, Kraśnik, Tomaszów, Józefów) zebranie i zszycie seksternów ksiąg miejskich i przywiezienie ich na Trybunał do Zamościa, podpisana przez notariusza Łukasza Derberdaszowicza.",
        "transkrypcja": (
            "Sąd nakazuie pozwanej ażeby złotych ośm y groszy piętnaście oddała aktorowi dwiema ratami: pierwszą ratę na Wniebowzięcie Matki "
            "Najświętszej złotych cztery, drugą ratę na święto świętego Franciszka Wyznawcy złotych cztery y groszy piętnaście.\n"
            "Kopia Uniwersału Trybunalskiego z Miasta Janowa przez Kursora przysłanego Dnia 14 Maia w Roku 1749 do Kraśnika.\n"
            "Zacnie Sławetnym Woytom y Burmistrzom Miast Ordynacyi Zamoyskiey jako to Turobina, Goraja, Janowa, Krzeszowa, Tarnogroda, "
            "Kraśnika, Tomaszowa, Józefowa podaie się do wiadomości iż uważając Trybunał Zamoyski wielką trudność tak przeszłey kadencyi jako "
            "też y innych... aby magistraty w każdym mieście pozbierawszy y należycie koordynowawszy sexterna skompendyowane oprawić kazali "
            "y księgi akt swoich spraw y zapisów wszystkich... na blisko następuiącą kadencyą do Zamościa przywozili y na ratuszu prezentowali...\n"
            "Dat. in Cancellaria Judiciorum Supremorum Tribunalitiorum Zamoscensium Die 7ma May 1749 Anno. Lucas Derberdaszowicz Notarius Actuarius."
        ),
        "uwagi": "Unikatowy dokument ustrojowy: uniwersał Trybunału Zamojskiego nakazujący oprawę ksiąg miejskich w 8 miastach Ordynacji.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 311,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 151r (pag. 151)",
        "data_rok": "1749",
        "data_szczegolowa": "16 V 1749 (Feria Sexta ante Dominicam Exaudi)",
        "kategoria": "Sprawa Zofii Jardzykowej z zięciem Szymonem Marcem; zeznanie Wojciecha Łątkowskiego i sprawa podpalenia przeciw Janowi Ćwiekowi; sprawa młynarska",
        "osoby_i_podmioty": "Zofia Jardzykowa [Jazdzykowa] (wdowa); Szymon Marzec (zięć); Jakub Maziarczyk; Wojciech Łątowski [Łątkowski?] (świadek); Janowa Ćwiekowa; Jan Ćwiek; Antoni Wilczyński; Tomasz Młynarczyk; Jakub Kosarz [Tokarz?]; Zofia Komornica; Paweł Jankowski [Jarkowski?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja z 16 V 1749 r.: dylacja w sprawie wdowy Zofii Jardzykowej przeciw zięciowi Szymonowi Marcowi na stawienie synów do podziału. 2) Zeznanie Wojciecha Łątkowskiego na instancję Jakuba Maziarczyka o próbach ugody podejmowanych przez Jana Ćwieka i jego żonę. 3) Dylacja w sprawie Antoniego Wilczyńskiego i Jakuba Maziarczyka przeciw Janowi Ćwiekowi i jego żonie o spalenie domostw na przysięgę świadków. 4) Początek sprawy Tomasza Młynarczyka, Jakuba Kosarza i Zofii Komornicy przeciw Pawłowi Jankowskiemu.",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Exaudi Proxima Anno Domini 1749 [16 V 1749].\n"
            "W sprawie y akcyi między uczciwą Zofią Jardzykową [Jazdzykową] wdową aktorką a pozwanym uczciwym Szymonem Marcem zięciem iey "
            "a to racyone podziału w ćwierci pola w chałupie y innych pobudynkach... daie sąd dylacyą do środy przyszłey ażeby synowie stanęli...\n"
            "Sub Eodem Actu. Na Instancyą Uczciwego Jakuba Maziarczyka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Wojciech Łątowski [Łątkowski?] zeznał żem był proszony od Janowey Ćwiekowey po dwa razy... abym perswadował "
            "Jakubowi Maziarczykowi aby mię zaniechał... co y po trzeci raz byłem od Jana Ćwieka proszony...\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Antonim Wilczyńskim y Jakubem Maziarczykiem aktorami sprawy a pozwanemi "
            "Janem Ćwiekiem y małżonką iego a to racyone spalenia ich domostw y chudoby ich... sąd daie dylacyą do piątku przyszłego aktorom "
            "aby świadectwo stawili do wykonania juramentu.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Tomaszem Młynarczykiem, Jakubem Kosarzem y Zofią Komornicą aktorami sprawy "
            "a pozwanym Pawłem Jankowskim [Jarkowskim?] [ciąg dalszy na fol. 151v]."
        ),
        "uwagi": "Paginacja 151; przygotowanie procesu karnego o podpalenie z 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 312,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 151v",
        "data_rok": "1749",
        "data_szczegolowa": "16, 21 i 23 V 1749 (Feria 4ta i 6ta ante Pentecostes)",
        "kategoria": "Sprawa o zboże w młynie; dekret kaprala Dąbrowolskiego przeciw Adamowej Tokarczykowej o krzyżyk srebrny; taksa dwóch żupanów Jana Ćwieka",
        "osoby_i_podmioty": "Paweł Jankowski [Jarkowski?]; Dąbrowolski [Dobrowolski?] (kapral J.K.M.); Adamowa Tokarczykowa; Eliasz Krawiec; Jan Ćwiek; Jan Klimek; Katarzyna Ćwiekówna",
        "kwoty_podatki": "1 zł 15 gr (krzyżyk); 1 + 1 grzywna; taksa żupanów: 8 zł 15 gr i 7 zł",
        "opis_pozycji": "1) Dokończenie dylacji w sprawie zboża we młynie. 2) Sesja z 21 V 1749 r.: wyrok w sprawie kaprala Dąbrowolskiego [Dobrowolskiego?] przeciw Adamowej Tokarczykowej o sprzedaż srebrnego krzyżyka i pierścionka złotnikowi za 1 zł 15 gr (1 grzywna aktorowi, 1 sądowi i więzienie). 3) Wycena (taksa) dwóch żupanów Jana Ćwieka zastawionych u krawca Eliasza (niebieski 8 zł 15 gr, granatowy 7 zł). 4) Sesja z 23 V 1749 r.: początek czwartego przesłuchania Jana Klimka o Katarzynie Ćwiekównie.",
        "transkrypcja": (
            "a to racyone zginionego zboża we młynie... daie sąd dylacyą do piątku przyszłego...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Pentecostes Proxima Anno Dni 1749 [21 V 1749].\n"
            "W sprawie między Panem Dąbrowolskim [Dobrowolskim?] Kapralem tey Kompanii J.K.M. aktorem a pozwaną uczciwą Adamową Tokarczykową "
            "a to racyone krzyżyka y pierścionka małego które srebro pozwana namówiwszy się z małżonką aktorową... przedała złotnikowi za "
            "złoty ieden y groszy piętnaście... Sąd nakazuie pozwanej ażeby za te konszachty dała aktorowi grzywnę iedną sądowi grzywnę iedną...\n"
            "Sub Eodem Actu. Taxa dwóch żupanów jednego niebieskiego dużo przechodzonego a drugiego granatowego: niebieski żupan otaxowany "
            "złotych ośm y groszy piętnaście, granatowy złotych siedm — te żupany są uczciwego Jana Ćwieka a w zastawie są u Eliasza Krawca "
            "zięcia manelowego.\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Pentecostes Proxima Anno Dni 1749 [23 V 1749].\n"
            "W sprawie y akcyi po czwarte stanąwszy Jan Klimek przed Urzędem był pytany czyli prawdziwie widział że ogień niosła Katarzyna "
            "córka Jana Ćwieka pod połą u parciantki [ciąg dalszy na fol. 152r]."
        ),
        "uwagi": "Sesje z 21 i 23 V 1749 r.; wycena zastawionych żupanów Jana Ćwieka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 313,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 152r (pag. 152)",
        "data_rok": "1749",
        "data_szczegolowa": "23 V 1749",
        "kategoria": "Przysięga Jana Klimka i zeznanie Franciszki Maziarczykowej; rejestr strat spalonych u Antoniego Wilczyńskiego i Jakuba Maziarczyka",
        "osoby_i_podmioty": "Jan Klimek; Katarzyna Ćwiekówna; Franciszka Maziarczykowa (wdowa); Antoni Wilczyński; Jakub Maziarczyk; Jan Ćwiek; Józef Gąska",
        "kwoty_podatki": "straty pożarowe: chałupa, stodoła, 2 kopy i 30 snopów żyta, 10 kop jęczmienia, tatarka, 8 korcy owsa, groch, siemię konopne",
        "opis_pozycji": "1) Zaprzysiężone zeznanie Jana Klimka potwierdzające, że widział Katarzynę Ćwiekównę niosącą ogień pod połą parciantki. 2) Zeznanie wdowy Franciszki Maziarczykowej, że Katarzyna ognia do niej nie przyniosła. 3) Początek wyroku w sprawie Antoniego Wilczyńskiego i Jakuba Maziarczyka przeciw Janowi Ćwiekowi o podpalenie, wraz ze szczegółowym spisem spalonego dobytku (zboże w kopach, stodoła, chałupy, chlewy).",
        "transkrypcja": (
            "zeznawał do czwartego razu... na co przysiągł jako widział że ogień niosła pod połą.\n"
            "Sub Eodem Actu. Przed tymże Urzędem osobiście stanąwszy uczciwa wdowa Franciszka Maziarczykowa której chałupa spaliła się "
            "zeznała pod sumieniem że Katarzyna córka Jana Ćwieka nie przyniosła do mnie ognia ani ją widziała kiedy zgorzał Antoni Wilczyński.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Antonim Wilczyńskim y Jakubem Maziarczykiem aktorami sprawy a pozwanym Janem "
            "Ćwiekiem a to racyone podpalenia aktorów których podpaliła Katarzyna córka Jana Ćwieka jako się przy Urzędzie w oczy Jan Klimek "
            "parobek Józefa Gąski wymawiał... i na to przysiągł in manibus Juramenti... W którym to pogorzelisku zgorzało Antoniemu "
            "Wilczyńskiemu chałupa z stodołą, w teyże stodole było żyta niemłóconego kop dwie y snopów 30, młóconego żyta korcy trzy, "
            "jęczmienia niemłóconego kop dziesięć... tatarki korcy siedm, owsa korcy ośm, grochu korzec, siemienia ćwierć konopnego... "
            "Jakubowi Maziarczykowi który się zajął od Wilczyńskiego zgorzała chałupa przy chałupie zapole małe, chlew y komorka, tatarki "
            "niemłóconey kop... [ciąg dalszy na fol. 152v]."
        ),
        "uwagi": "Paginacja 152; dokładny inwentarz strat pożarowych gospodarstw kraśnickich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 314,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 152v",
        "data_rok": "1749",
        "data_szczegolowa": "23 V 1749",
        "kategoria": "Wyrok w sprawie podpalenia przez Katarzynę Ćwiekównę (odstąpienie od spalenia żywcem z powodu niepoczytalności, odszkodowanie 190 zł od rodziców)",
        "osoby_i_podmioty": "Jakub Maziarczyk; Jan Ćwiek; Anna Ćwiekowa (żona Jana); Antoni Wilczyński; Krzysztof Grzymek; Katarzyna Ćwiekówna; Antek [Ćwiek?]",
        "kwoty_podatki": "150 zł Wilczyńskiemu; 40 zł Maziarczykowi; 10 grzywien sądowi",
        "opis_pozycji": "Dokończenie wyroku w sprawie podpalenia: po odnotowaniu dalszych strat (beczka kapusty, pług, poduszka, a nawet krowa Wilczyńskiego od Krzysztofa Grzymka zjedzona przez wilki na drodze po pożarze) sąd orzeka, że Katarzyna Ćwiekówna za udowodnione podpalenie powinna zostać spalona żywcem, lecz ze względu na jej stan umysłu i niedozór rodziców skazuje Jana Ćwieka na zapłatę 150 zł Antoniemu Wilczyńskiemu, 40 zł Jakubowi Maziarczykowi, 10 grzywien sądowi oraz dwa tygodnie więzienia.",
        "transkrypcja": (
            "kop trzydzieści, jęczmienia korcy trzy, prosa garcy dziewięć... beczka kapusty wielka... pług bez żelaza... poduszka... Pozwany zaś "
            "Jan Ćwiek z Anną małżonką swoją stawając w obronie swoiey powiadają iż nie z naszey ani z córki... skądże żalił się Antoni "
            "Wilczyński że nie maiąc czym żywić bydła musiałem porozdawać po sąsiadach y między tego bydła uciekła krowa od Krzysztofa Grzymka... "
            "na drodze ją wilcy zjedli...\n"
            "Sąd między stronami sprawy wyrozumiawszy... takową decyzyą czyni: naprzód Antoni Wilczyński ma przysiąc samo trzeci... jako z "
            "nieostrożności ten pożar ogniowy stanął się. Katarzyna zaś córka Jana Ćwieka gdyby była zdrowa tak na umyśle jak y na ciele "
            "ponieważ się na nią pokazało z świadectwa poprzysiężonego powinna bydz żywcem spalona według prawa opisanego. Jednak za "
            "nieopatrzność Jey rodziców że iey nie mieli w pilnym dozorze za czym maią tę szkodę płacić, to iest: Antoniemu Wilczyńskiemu... "
            "maią dać złotych sto pięćdziesiąt, Jakubowi Maziarczykowi maią dać złotych czterdzieści, sądowi grzywien dziesięć, w więzieniu "
            "ma siedzieć Jan Ćwiek... niedziel dwie... [ciąg dalszy na fol. 153r]."
        ),
        "uwagi": "Wyjątkowej wagi wyrok karny z 1749 r. dotyczący niepoczytalności sprawczyni podpalenia.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 315,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 153r (pag. 153)",
        "data_rok": "1749",
        "data_szczegolowa": "23 V 1749",
        "kategoria": "Przysięga Antoniego Wilczyńskiego; taksa majątku i dział spadkowy rodziny Jardzyków (277 zł / 227 zł) z zięciem Szymonem Marcem",
        "osoby_i_podmioty": "Antoni Wilczyński; Maciej Wójcik [?]; Zofia Jardzykowa (wdowa); Wojciech Jardzyk (zmarły); Szymon Marzec (zięć); Grzegorz Jardzyk; Antoni Jardzik; Józef Jardzyk; Kazimierz Ćwiek",
        "kwoty_podatki": "taksa 277 zł (po odliczeniu 50 zł na pogrzeb -> 227 zł, po 56 zł 22,5 gr)",
        "opis_pozycji": "1) Wykonanie przysięgi przez Antoniego Wilczyńskiego z Maciejem Wójcikiem [?]. 2) Szczegółowa taksa gruntów i budynków po Wojciechu Jardzyku na żądanie wdowy Zofii Jardzykowej (łącznie 277 zł, w tym niwka Kamykowska alias Kępińska 104 zł, ćwierć siedziana 70 zł, chałupa 30 zł). 3) Podział 227 zł (po odliczeniu 50 zł za woły na pogrzeb ojca) między synów Grzegorza, Antoniego i Józefa oraz zięcia Szymona Marca (po 56 zł 22,5 gr), z zastrzeżeniem dożywocia matki.",
        "transkrypcja": (
            "Sub Eodem Actu. Wykonał Antoni Wilczyński z Maciejem Wójcikiem [?] przysięgę.\n"
            "Taxa gruntów y budynków nieboszczyka Wojciecha Jardzyka y Zofii Jardzykowej Wdowy: naprzód gruntów Kurasowska [Sządzikowska?] "
            "złotych trzydzieści, ogródek pod Zamczyskiem złotych dwadzieścia, ćwierć pola siedziana złotych siedmdziesiąt, niwka Kamykowska "
            "alias Kępińska złotych sto cztery, chałupa ze dwiema chlewami złotych trzydzieści, stodoła o dwu zapolkach złotych ośm, trzecie "
            "zapole nowo przybudowane złotych piętnaście.\n"
            "Sub Eodem Actu. Stanąwszy osobiście przed Urzędem Obojnym uczciwa Zofia Jardzykowa żądała... ażeby za żywota swego uczyniła "
            "podział między trzema synami y córką w gruntach y pobudynkach... co uczyni złotych dwieście siedmdziesiąt siedm. Z tey summy "
            "wytrąca się za woły które przedano na pogrzeb oyca ich złotych pięćdziesiąt... zostanie się summy... złotych dwieście dwadzieścia "
            "siedm, z tey summy ma się każdemu dostać po złotych pięćdziesiąt sześć y po groszy dwadzieścia dwa y pół grosza. A że zaś "
            "Szymon Marzec zięć pomienioney Jardzykowej bierze w podziale pół ćwierci pola, chałupę ze dwiema chlewami y stodołę starą... "
            "ma tedy spłacić szwagrom swoim to iest Grzegorzowi zł siedm, Antoniemu zł trzy, Józefowi zł trzy... [ciąg dalszy na fol. 153v]."
        ),
        "uwagi": "Paginacja 153; wzorcowy podział spadkowy z wyceną nieruchomości i dożywociem wdowy.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 316,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 153v",
        "data_rok": "1749",
        "data_szczegolowa": "23 i 28 V 1749 (Feria 4ta post Pentecostes)",
        "kategoria": "Podpisy pod działem Jardzyków; skarga Nechy Eliaszowej na Matyasza Brudziaka; zeznanie Łukasza Pełki o kłótniach Marcina Madeyczyka",
        "osoby_i_podmioty": "Grzegorz Jardzyk; Zofia Jardzykowa; Szymon Marzec; Antoni Jardzik; Necha Eliaszowa (obywatelka kraśnicka); Matyasz Brudziak (winiarz); Marcin Madeyczyk; Łukasz Pełka (świadek); Mikołaj Nowaczek",
        "kwoty_podatki": "2 garnki gorzałki",
        "opis_pozycji": "1) Podpisy pod działem Jardzyków: Grzegorz Jardzyk (+), Zofia Jardzykowa (+), Szymon Marzec (+), Antoni Jardzik (własnoręcznie). 2) Prezentacja dwóch garnków gorzałki skradzionych przez winiarza Matyasza Brudziaka żydówce Nesze Eliaszowej. 3) Sesja z 28 V 1749 r. (środa po Zielonych Świątkach): początek zeznania Łukasza Pełki o kłótniach małżeńskich Marcina Madeyczyka z żoną o mąkę, mleko i śmietanę.",
        "transkrypcja": (
            "Grzegorz Jardzyk (+), Zof. Jardzyk (+), Szymon Marzec (+), Antoni zaś swą ręką podpisał się: Antoni Jardzik.\n"
            "Sub Eodem Actu. Przed tymże Urzędem personaliter stanąwszy Niewierna Necha Eliaszowa obywatelka kraśnicka prezentowała gorzałkę "
            "we dwóch garcach... którą Matyasz Brudziak winiarz kradzionym sposobem wziął pomienioney Nesze Eliaszowey.\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Pentecostes Proxima Anno [1749] [28 V 1749].\n"
            "Na Instancyą Uczciwego Marcina Madeyczyka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Łukasz Pełka zeznał pod summieniem że Marcina Madeyczyka małżonka iednego dnia trzy razy wstawiała wodę "
            "na rozczynienie... ani piekła chleba bo iey mąki nie dał, po tym Mikołaj Nowaczek chorując postrzegli Marcina Madeyczyka że "
            "rzeczy wynosi oycowskiey żony iego... y poszła matka do tey chałupy... a miał siekierę na ręce... jednego czasu powadzili się "
            "strony mleka że y z śmietaną... [ciąg dalszy na fol. 154r]."
        ),
        "uwagi": "Sesja z 28 V 1749 r.; autograf Antoniego Jardzika oraz obraz sporów domowych Madeyczyków.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 317,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 154r (pag. 154)",
        "data_rok": "1749",
        "data_szczegolowa": "28 V 1749",
        "kategoria": "Dokończenie zeznania Łukasza Pełki; dekret Mikołaja Nowaczka z małżonką przeciw zięciowi Marcinowi Madeyczykowi",
        "osoby_i_podmioty": "Łukasz Pełka; Mikołaj Nowaczek; małżonka Mikołaja Nowaczka; córka Nowaczków (żona Madeyczyka); Marcin Madeyczyk (zięć)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Łukasza Pełki (o pobiciu żony przez Madeyczyka kijem i zajęciu bydła przez rodziców). 2) Początek dekretu w sprawie Mikołaja Nowaczka i jego małżonki przeciw zięciowi Marcinowi Madeyczykowi o częste bicia córki: sąd napomina teściów, by nie przechowywali córki u siebie, a zięciowi zakazuje hałasów i bicia pod rygorem kar cielesnych.",
        "transkrypcja": (
            "mleko zjadł, ona mu też ten garnek y z mlekiem pokazując wydart iey garnek z ręki y cisnął na nią y kijem ją... dwa razy między "
            "plecy... w piątek przyszedł ociec z żoną swoją y zaięli bydło do siebie...\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Mikołajem Nowaczkiem y małżonką iego aktorami a pozwanym uczciwym Marcinem "
            "Madeyczykiem zięciem aktorów a to racyone częstych poswarów y bicia córki aktorów a żony pozwanego... Sąd między stronami sprawy "
            "wyrozumiawszy nakazuie naprzód aktorom ażeby córki nie przechowywali u siebie nie zawsze wierzyli kiedy z płaczem przyjdzie "
            "córka... ale powinni surowo córce przykazać żeby z mężem mieszkała y męża za męża miała. Także y zięciowi sąd nakazuie ażeby "
            "według przysięgi swoiey miał żonę w uczciwości... a ieżeliby się broń Boże miał jaki hałas pokazywać aby miał żony nie mieć "
            "w uczciwości to będzie grzywnami cielesnemi karany to iest ma wziąć plag sto [ciąg dalszy na fol. 154v]."
        ),
        "uwagi": "Paginacja 154; sądowa mediacja w konflikcie teściów z zięciem (zagrożenie karą 100 plag).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 318,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 154v",
        "data_rok": "1749",
        "data_szczegolowa": "28–30 V 1749 (Feria 5ta post Pentecostes; Feria 6ta ante Trinitatis)",
        "kategoria": "Zakończenie dekretu Madeyczyka; sprawa Jana Fiatkowicza z Łukaszem Macatem; dwie wizje szkody w zbożu Pana Dąbrowskiego",
        "osoby_i_podmioty": "Marcin Madeyczyk; Jan Fiatkowicz; Łukasz Macat; Jan Michał Dąbrowski; synowie Wawrzyńca Wróbla; Wawrzyniec Wróbel; Mikołaj Biegaj (burmistrz); Jan Szubartowski; Antoni Suliczyński; Antoni Pilaszkiewicz; Andrzej Sadowski (pisarz); Łukasz Krzeszowski; Tomasz Młynarczyk",
        "kwoty_podatki": "3 grzywny sądowi; 1 dzień więzienia; 15 snopów vs 4 snopy i ćwierć snopka",
        "opis_pozycji": "1) Zakończenie dekretu Madeyczyka (3 grzywny sądowi, dzień więzienia i przeproszenie teściów). 2) Dylacja w sprawie Jana Fiatkowicza przeciw Łukaszowi Macatowi o pobicie. 3) Wizja szkody z 29 V 1749 r. w zbożu Jana Michała Dąbrowskiego (15 snopów żyta) przypisana synom Wawrzyńca Wróbla. 4) Powtórna wizja z 30 V 1749 r. na instancję Wróbla dokonana przez burmistrza Mikołaja Biegaya, ławników Jana Szubartowskiego, Antoniego Suliczyńskiego, Antoniego Pilaszkiewicza i pisarza Andrzeja Sadowskiego (wykazująca tylko 4 snopy i 4. część snopka) oraz dylacja na pozwanie Łukasza Krzeszowskiego i Tomasza Młynarczyka.",
        "transkrypcja": (
            "Pozwanemu zaś sąd naznacza winę za nieuszanowanie rodziców... ma dać sądowi grzywien trzy y w więzieniu ma siedzieć dzień "
            "ieden y po wyjściu z więzienia ma rodziców przeprosić.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Janem Fiatkowiczem aktorem a pozwanym uczciwym Łukaszem Macatem a to racyone "
            "pobicia aktora daie sąd dylacyą do piątku...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Pentecostes Proxima Anno 1749 [29 V 1749].\n"
            "Wizya szkody poczynioney w zbożu w święto jęczmienia wypasionego żyta snopów piętnaście którey szkody daie winę uczciwego "
            "Wawrzyńca Wróbla synom Pan Michał Dąbrowski.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Trinitatis Proxima Anno 1749 [30 V 1749].\n"
            "Na Instancyą Uczciwego Wawrzyńca Wróbla deputowani byli Sławetni Mężowie na wizyą do szkody w jęczmieniu y życie Pana "
            "Dąbrowskiego: Mikołay Biegay Burm., Jan Szubartowski, Antoni Szuliczyński [Suliczyński], Antoni Pilaszkiewicz Ławnicy, "
            "Andrzej Sadowski Pisarz którzy uznali szkody w jęczmieniu snopów cztery y czwartą część snopka. Sąd zaś zważywszy sprawę "
            "między Panem Dąbrowskim y Wawrzyńcem Wróblem daie dylacyą do środy przyszłey ażeby Wawrzyniec Wróbel dał pozew do sądu "
            "Sławetnemu Łukaszowi Krzeszowskiemu y Tomaszowi Młynarczykowi."
        ),
        "uwagi": "Rozbieżność między dwiema wizjami szkody u Pana Dąbrowskiego (15 snopów vs 4,25 snopka).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 319,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 155r (pag. 155)",
        "data_rok": "1749",
        "data_szczegolowa": "30 V 1749",
        "kategoria": "Dekret w sprawie szkody Pana Dąbrowskiego (kara na Łukasza Krzeszowskiego i Tomasza Młynarczyka za zawyżenie taksy); dekret o zginione zboże we młynie",
        "osoby_i_podmioty": "Dąbrowski; Wawrzyniec Wróbel; Łukasz Krzeszowski; Tomasz Młynarczyk; Jakub Wojciechowski; Zofia Komornica",
        "kwoty_podatki": "2 grzywny sądowi; 1 grzywna Wróblowi; 4 snopy jęczmienia; półtora korca i 3 ćwierci żyta; ćwierć jęczmienia",
        "opis_pozycji": "1) Wyrok w sprawie Pana Dąbrowskiego przeciw Wawrzyńcowi Wróblowi: za niesprawiedliwe zawyżenie szkody (do 2 kop jęczmienia i 15 snopów żyta) Łukasz Krzeszowski i Tomasz Młynarczyk skazani zostają na po 1 grzywnie sądowi oraz 3. grzywnę Wróblowi na koszty, zaś Wróbel ma oddać Dąbrowskiemu 4 snopy jęczmienia i ćwierć snopka żyta. 2) Początek dekretu w sprawie Jakuba Wojciechowskiego, Tomasza Młynarczyka i Zofii Komornicy o zginione we młynie zboże.",
        "transkrypcja": (
            "Sub Eodem Actu. W sprawie y akcyi między Panem Dąbrowskim aktorem a pozwanym uczciwym Wawrzyńcem Wróblem a to racyone uczynioney "
            "szkody w jęczmieniu y życie do którey szkody na uznanie byli zaproszeni od aktora Sławetny Łukasz Krzeszowski y uczciwy Tomasz "
            "Młynarczyk którzy szkody uznali w jęczmieniu kop dwie y żyta snopów piętnaście... Sąd między stronami sprawy wyrozumiawszy y "
            "szkodę zważywszy którą niesprawiedliwie Łukasz Krzeszowski z Tomaszem Młynarczykiem Panu Dąbrowskiemu przyznali... za czym "
            "maią dać pamiętnego Łukasz Krzeszowski z Tomaszem Młynarczykiem sądowi po grzywnie iedney, trzecią grzywnę maią dać za niewinnej "
            "tak wielkiey szkody uznanie Wawrzyńcowi Wróblowi za koszta, Panu Dąbrowskiemu zaś Wawrzyniec Wróbel ma dać według dzisieyszey "
            "wizyi jęczmienia snopów 4 y żyta 4tą część snopka.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Jakubem Wojciechowskim, Tomaszem Młynarczykiem y Zofią Komornicą którym "
            "zginęło we młynie zboża: półtora korca Jakubowi Wojciechowskiemu żyta, ćwierci dwie Młynarczykowi żyta y jęczmienia ćwierć "
            "jedną, Zofii Komornicy ćwierć żyta, a te zboża były w workach [ciąg dalszy na fol. 155v]."
        ),
        "uwagi": "Paginacja 155; ukaranie taksatorów za zawyżoną wycenę szkody rolnej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 320,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 155v",
        "data_rok": "1749",
        "data_szczegolowa": "30–31 V i 11 VI 1749 (Sabbatho ante Trinitatis; Feria 4ta ante Octavam Corporis Christi)",
        "kategoria": "Dokończenie dekretu młynarskiego (Jan Szubartowski); protest szlachcica Stryńskiego przeciw Mikołajowi Biegajowi; sprawa Izraela Ayzykowicza z Józefem Gąską",
        "osoby_i_podmioty": "Jan Szubartowski (gospodarz młyna); Jakub Wojciechowski; Tomasz Młynarczyk; Zofia Komornica; Stryński (szlachetnie urodzony); Mikołaj Biegaj; Izrael Ayzykowicz; Józef Gąska; Motek",
        "kwoty_podatki": "3 ćwierci zboża i worki; faska miodu",
        "opis_pozycji": "1) Dokończenie dekretu młynarskiego: Jan Szubartowski jako gospodarz młyna ma oddać poszkodowanym 3 ćwierci zboża i worki (z wolnym dochodzeniem na mierniku u starszych synagogi kraśnickiej) oraz zakaz pytlowania bez opowiedzi młynarzowej. 2) Sesja z 31 V 1749 r.: protest szlachetnie urodzonego pana Stryńskiego przeciw Mikołajowi Biegajowi o pobicie służebnej niewiasty przy wołach. 3) Sesja z 11 VI 1749 r.: początek sprawy starozakonnego Izraela Ayzykowicza przeciw Józefowi Gąsce o faskę kwaśnego miodu.",
        "transkrypcja": (
            "Jan Szubartowski gdyby nie miał młyna żyta to by był powinien sam nagradzać szkody... ma Jan Szubartowski y za miernika trzy "
            "ćwierci zboża oddać y worki a z miernikiem ma wolne prawo u Starszych Synagogi Kraśnickiey, na po tym zaś według wymowy "
            "arendarzów nie ma się ważyć miernik ani młynarczyk pytlować bez opowiedzi młynarzowey...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi ante Dominicam Trinitatis Proxima Anno Dni 1749 [31 V 1749].\n"
            "Przed Urzędem personaliter stanąwszy Szlachetnie Urodzony Pan Stryński z wielkim żalem protestował się przeciw Sławetnemu "
            "Mikołajowi Biegajowi który protestantowę niewiastę służebną przy wołach napadł y zbił pięścią...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Octavam Corporis Christi Proxima Anno Dni 1749 [11 VI 1749].\n"
            "W sprawie y akcyi między Niewiernym Izraelem Ayzykowiczem aktorem a pozwanym uczciwym Józefem Gąską a to racyone faski miodu... "
            "tenże miód aktor chciał przedać Niewiernemu Motkowi, onże kupić nie chciał mówiąc że tenże miód nie zda się gdyż iest kwaśny... "
            "[ciąg dalszy na fol. 156r]."
        ),
        "uwagi": "Sesje z 31 V i 11 VI 1749 r.; regulamin pracy młyna i zakaz samowolnego pytlowania.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 321,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 156r (pag. 156)",
        "data_rok": "1749",
        "data_szczegolowa": "11 i 13 VI 1749 (Feria 6ta post Octavam Corporis Christi)",
        "kategoria": "Dylacja w sprawie miodu; inkwizycja arendarki Wechny przeciw Żydówce Reyzie (Eliasz Gorajski, Zelman, Mosiek); zeznanie Michała Wolaka ze wsi Rzeczyca Księża",
        "osoby_i_podmioty": "Izrael Ayzykowicz; Józef Gąska; Wechna (wdowa arendarka kraśnicka); Eliasz Gorajski (świadek); Dawid Michlowicz; Reyza (żydówka); Abciowa; Dawidowa; Zelman (strażnik żydowski); Mosiek (strażnik żydowski); Michał Wolak (ze wsi Rzeczyca Księża, świadek)",
        "kwoty_podatki": "2 garnce miodu",
        "opis_pozycji": "1) Dylacja w sprawie miodu Izraela Ayzykowicza z Józefem Gąską. 2) Sesja z 13 VI 1749 r.: inkwizycja na instancję arendarki kraśnickiej wdowy Wechny — zeznanie Eliasza Gorajskiego o rozmowie u Dawida Michlowicza z Żydówką Reyzą (która przyznała przed strażnikami Zelmanem i Mośkiem, że z namowy Abciowej i Dawidowej miała pomawiać siostrę arendarki przed rabinem). 3) Zeznanie Michała Wolaka z Rzeczycy Księżej na instancję Józefa Gąski o podbieraniu miodu z ula w niedzielę Świąteczną.",
        "transkrypcja": (
            "Sąd między stronami sprawy wyrozumiawszy daie dylacyą do piątku blisko przyszłego ażeby pozwany stawił tego człowieka...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Octavam Corporis Christi Proxima Anno Dni 1749 [13 VI 1749].\n"
            "Na Instancyą Niewierney Wechny Wdowy Arendarki Kraśnickiey wysłuchana iest Inkwizycya:\n"
            "1mus Testis Niewierny Eliasz Gorajski to zeznał że wstąpiłem do Dawida Michlowicza na kwartę piwa zastałem tam Żydówkę Reyzę "
            "przychodząc pytałem iey czy to prawda jakoby miała siostra arendarki sypiać z chłopami, y to powiedziała że mi się to nie "
            "przyśniło anim widziała tylko mnie Żydówki namówiły żebym mówiła przed starszemi Żydami y przed rabinem że siostra arendarczyna "
            "sypia z chłopami y kazały mi się bić przed szkołą kamieniami... to prawda że iey Abciowa y Dawidowa kazała bić się kamieniami, "
            "którą wyżey wyrażoną y strażnicy żydowscy Zelman y Mosiek zeznali...\n"
            "Sub Eodem Actu. Na Instancyą Uczciwego Józefa Gąski wysłuchana iest Inkwizycya: Pracowity Michał Wolak ze wsi Rzeczycy Księżey "
            "zeznał żem był u Józefa Gąski w samą Świąteczną Niedzielę... poszliśmy na ul... nakładliśmy tego miodu dwa garnce..."
        ),
        "uwagi": "Paginacja 156; sesja z 13 VI 1749 r.; spór wewnątrz gminy żydowskiej o pomówienie obyczajowe.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 322,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 156v",
        "data_rok": "1749",
        "data_szczegolowa": "13 VI 1749",
        "kategoria": "Manifestacja arendarki Wechny Janklowej i jej siostry Chai przeciw Żydówce Reyzie i starszym synagogi o zniesławienie przed ślubem",
        "osoby_i_podmioty": "Wechna Janklowa (wdowa arendarka kraśnicka); Chaja (siostra Wechny, panna młoda); Reyza (obywatelka kraśnicka); mąż Chai; starsi synagogi kraśnickiej; Abciowa",
        "kwoty_podatki": "—",
        "opis_pozycji": "Obszerna manifestacja starozakonnej Wechny Janklowej, wdowy arendarki kraśnickiej, wraz z siostrą Chają przeciw Żydówce Reyzie, która rozpowiadała przed 18 starszymi synagogi i po gospodach wymyślony sen zniesławiający pannę Chaję, przez co mąż Chai zaczął z nią źle mieszkać, a starsi chcieli wygnać dwóch Żydów z miasta; Reyza przyznała przed Żydami, że uczyniła to z namowy Abciowej.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami Ninieyszemi W.L. Przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierna Wechna Janklowa Wdowa "
            "Arendarka Kraśnicka z Chają Siostrą swoją solennie z wielkim żalem manifestowały się przeciw Niewierney Żydówce Reyzie "
            "Obywatelce Kraśnickiey która nie wiedząwszy na żadney złey akcyi ani siostry moiey w wielką publikę podała mnie y siostrę moią "
            "jakoby się iey miało przyśnić teyże Żydówce Reyzie że moia siostra grzech płodziła będąc jeszcze panną. Taż Żydówka z tymże "
            "snem poszła do starszych synagogi kraśnickiey y z wielkim płaczem przed niemi moią siostrę dyffamowała iż iest niepoczciwa... "
            "Dowiedziawszy mąż siostry moiey o takowey publice począł z nią źle mieszkać... Starsi zaś zamiast uczynienia zgody między niemi "
            "to zasiadłszy według powieści pomienioney Reyzy żydówki osób ośmnaście tegoż męża siostry moiey examinowali... wymówiło się "
            "dwóch Żydów aby z miasta wyjechała... która tym Żydom odpowiedziała że ja tego nie mam ani ze snu ani z widzenia ale z namowy "
            "żydowskiey tylko o jednej się Abciowej wymówiła... [ciąg dalszy na fol. 157r]."
        ),
        "uwagi": "Wyjątkowy obraz sądu kahalnego (18 starszych synagogi) i ochrony czci niewieściej przed urzędem miejskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 323,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 157r (pag. 157)",
        "data_rok": "1749",
        "data_szczegolowa": "13 i 16 VI 1749 (Feria Secunda post Dominicam 3tiam post Pentecostes)",
        "kategoria": "Dokończenie manifestacji Wechny i Chai; obdukcja, inkwizycja i początek dekretu Piotra Mazurka z Ziemiańskiej Rzeczycy przeciw Janowi Tokarczykowi i Józefowi Jardzykowi",
        "osoby_i_podmioty": "Wechna Janklowa; Chaja; Weliszowa Berkowa (służebna); Piotr Mazurek (z Ziemiańskiej Rzeczycy); Jan Tokarczyk; Józef Jardzyk; Marianna Dęgalowa (świadek); Wojciech Ćwiek; chłopiec Marianny Dęgalowej",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie manifestacji Wechny i Chai (wzmianka o służebnej dziewce Weliszowej Berkowej przed weselem). 2) Sesja z 16 VI 1749 r.: obdukcja pracowitego Piotra Mazurka ze wsi Ziemiańska Rzeczyca pobitego przez Jana Tokarczyka i Józefa Jardzyka. 3) Zeznanie Marianny Dęgalowej o bójce w kupie (z udziałem Wojciecha Ćwieka, który bronił Mazurka, i pobiciu jej samej kijem w głowę przez Józefa Jardzyka). 4) Początek dekretu w tej sprawie.",
        "transkrypcja": (
            "dzieli prześcieradło y na męża iey... o teyże samej dziewka służebna Weliszowa Berkowa przed weselem siostry moiey szemrała "
            "że iest niepoczciwa...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Tertiam post Pentecostes Proxima Anno Dni 1749 [16 VI 1749].\n"
            "Obductio pracowitego Piotra Mazurka ze wsi Ziemiańskiey Rzeczycy który takowe pokazał razy: na głowie razów dwa ieden do krwi "
            "przecięty... na ramionach razów dwa sinich... na łopatce raz sini na boku lewym któremu pobiciu daie winę Janowi Tokarczykowi "
            "y Józefowi Jardzykowi...\n"
            "Sub Eodem Actu. Na Instancyą wyżey wyrażonego obductanta wysłuchana iest Inkwizycya:\n"
            "1mus Testis Maryanna Dęgalowa zeznała iż stali w kupie Jan Tokarczyk, Józef Jardzyk, Wojciech Ćwiek y Piotr Mazurek wadzili się "
            "z sobą, potem go Jan Tokarczyk pchnął Mazurka y przybiegłszy Józef Jardzyk uderzył go w głowę drewnem przetupnym... potem "
            "Wojciech Ćwiek chcąc bronić tego Mazurka... a Józef Jardzyk na ziemi Mazurka bili... potem tymże kijem uderzył matkę w głowę...\n"
            "Sub Eodem Actu. W sprawie y akcyi między pracowitym Piotrem Mazurkiem aktorem sprawy a pozwanym uczciwym Józefem Jardzykiem "
            "[ciąg dalszy na fol. 157v]."
        ),
        "uwagi": "Paginacja 157; sesja z 16 VI 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 324,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 157v",
        "data_rok": "1749",
        "data_szczegolowa": "16 VI 1749",
        "kategoria": "Dekret na Józefa Jardzyka i poręczenie za nim; manifestacja Grzegorza Pilaszkiewicza przeciw szafarzowi Wojciechowi Frankiewiczowi",
        "osoby_i_podmioty": "Piotr Mazurek; Józef Jardzyk; Jan Tokarczyk (zbiegły); Grzegorz Jardzyk (ręczyciel); Tomasz Młynarczyk (ręczyciel); Grzegorz Pilaszkiewicz; Wojciech Frankiewicz (szafarz)",
        "kwoty_podatki": "6 grzywien aktorowi i na cyrulika; 4 grzywny sądowi",
        "opis_pozycji": "1) Wyrok na Józefa Jardzyka: 6 grzywien dla Piotra Mazurka na cyrulika i cierpliwość, 4 grzywny sądowi i więzienie (sprawa z Janem Tokarczykiem odłożona z powodu jego ucieczki). 2) Poręczenie Grzegorza Jardzyka i Tomasza Młynarczyka za wypuszczeniem Józefa Jardzyka z więzienia. 3) Manifestacja Sławetnego Grzegorza Pilaszkiewicza przeciw szafarzowi Wojciechowi Frankiewiczowi o publiczne lżenie podcieniem za szkody na Podlesiu.",
        "transkrypcja": (
            "zranienia aktora w głowę... Sąd między stronami sprawy wyrozumiawszy... na Józefa Jardzyka nakazuie ażeby dał aktorowi za "
            "cierpliwość, koszt, omieszkanie y na cyrulika grzywien sześć, sądowi grzywien cztery y na więzienie ma iść... Z Janem zaś "
            "Tokarczykiem sprawa odkłada się do dalszego czasu ponieważ zbiegł.\n"
            "Sub Eodem Actu. Przed tymże Urzędem osobiście stanąwszy uczciwi Grzegorz Jardzyk y Tomasz Młynarczyk prosili pomienionego "
            "Urzędu ażeby za ich rękojmią był z więzienia wypuszczony... Józef Jardzyk...\n"
            "Sub Eodem Actu. Przed tymże Urzędem personaliter stanąwszy Sławetny Grzegorz Pilaszkiewicz solennie z wielkim żalem protestował "
            "się przeciw Sławetnemu Wojciechowi Frankiewiczowi Szafarzowi który zapomniawszy boiaźni Bożey y uszanowania jako bliźniego y w "
            "urzędzie starszego od siebie, przez podcienie idącego protestanta słowy nieuczciwemi zbeształ mówiąc do protestanta: ażebyś mi "
            "szkody nie czynił na Podlesiu, synowie moi bardzo mi szkodę czynią... [ciąg dalszy na fol. 158r]."
        ),
        "uwagi": "Rękojmia za skazanego Józefa Jardzyka oraz konflikt w elicie miejskiej między Pilaszkiewiczem a szafarzem Frankiewiczem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 325,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 158r (pag. 158)",
        "data_rok": "1749",
        "data_szczegolowa": "16 VI 1749",
        "kategoria": "Dokończenie manifestacji Pilaszkiewicza; manifestacja Eliasza Moskowicza i syna Szmula przeciw Berkowi Abraamowiczowi o zatrzymanie transportu do Wrocławia",
        "osoby_i_podmioty": "Grzegorz Pilaszkiewicz; Wojciech Frankiewicz; Eliasz Moskowicz; Szmul Eliaszowicz (syn Eliasza); Berek Abraamowicz (starszy synagogi kraśnickiej); Szymon Krzeszowski (ławnik); Abciowa; Kasperski (gubernator klucza kraśnickiego)",
        "kwoty_podatki": "zastaw 3 czerwone złote; żądanie 6 czerwonych złotych",
        "opis_pozycji": "1) Dokończenie manifestacji Grzegorza Pilaszkiewicza przeciw Wojciechowi Frankiewiczowi. 2) Obszerna manifestacja starozakonnych Eliasza Moskowicza i jego syna Szmula przeciw starszemu synagogi kraśnickiej Berkowi Abraamowiczowi: wskutek bójki dzieci Berek rzucił klątwę na furmanów kraśnickich i zatrzymał z pachołkami skarbowymi transport towarów Szmula udającego się do Wrocławia (przy udziale ławnika Szymona Krzeszowskiego), aż interweniował gubernator klucza kraśnickiego pan Kasperski i nakazał kupców wypuścić.",
        "transkrypcja": (
            "mi protestant rzekł... a na rynku mnie przed Żydami konfunduiesz, a on znowu rzekł protestantowi żeś tam... boś ty iest "
            "największy szkodnik... iterum atque iterum protestant protestuie się.\n"
            "Sub Eodem Actu. Przed Urzędem y Aktami Ninieyszemi W.L. Przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierni Eliasz "
            "Moskowicz y Szmul syn iego obywatele kraśniccy solennie z wielkim żalem manifestowali się przeciw Niewiernemu Berkowi "
            "Abraamowiczowi Starszemu Synagogi Kraśnickiey o to iż powadziwszy się między sobą dzieci: wnuczek Eliaszów a syn Szmulów "
            "z synem Berka Abraamowicza... przed tym nim się w drogę z towarem swoim do Wrocławia wybierał Szmul Eliaszowicz... "
            "Słuchając rozkazu starszych Szmul położył zastaw na trzy czerwone złote a Berek nie położył... tylko się sam Berek został "
            "z ławnikiem Szymonem Krzeszowskim zięciem Abciowej y siostrzeńcem Berkowym... żydowskim furmanom obywatelom kraśnickim pod "
            "klątwą Berek zakazał aby się z Kraśnika nie ruszali póki Szmul sześciu czerwonych złotych nie odda... y pachołków skarbowych "
            "postawił aby się nie mogli ruszyć... Udali się do IMci Pana Kasperskiego Gubernatora Klucza Kraśnickiego któren to Berkowi "
            "przykazał aby byli kupcy wypuszczeni... pod wolną appellacyą do Sądów Kommissarskich Zamku Zamoyskiego..."
        ),
        "uwagi": "Paginacja 158; ostatni skan Partii 13 (skany 301–325 z 339); kapitalne źródło do handlu dalekosiężnego Kraśnik–Wrocław!",
        "link_swa": SWA,
    },
]

data.extend(new_scans)
assert len(data) == 325, f"Expected 325, got {len(data)}"

with open("main_data_j24_part13.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part13.json, liczba rekordów:", len(data))
