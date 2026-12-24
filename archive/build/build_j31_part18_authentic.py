#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 18 Jednostki 31 (skany 426-450 z 497, pag. 208v-220v, rok 1744, wzm. 1745).
Łączy rekordy Partii 1-17 (#1-#425) z nowymi rekordami (#426-#450) do main_data_j31_part18.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part17.json", "r", encoding="utf-8") as f:
    part17 = json.load(f)

records_part18 = [
    {
        "nr_skanu": "426",
        "pagina": "pag. 208v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Sebastian Kozak (obwiniony); Bartłomiej Rzadkowski (1mus Testis); "
            "Adam Pefsoniak (Sławetny, instancja / pozwany); Antoni Szulciński (Uczciwy, 1mus Testis); Marcin Morel (Uczciwy, aktor); "
            "Franciszek Potokowicz (Sławetny, instancja); Tomasz Młynarczyk (Uczciwy, 1mus Testis); Jakub Troyczak (wzm.); "
            "Wilgoczanka (wzm. o złożeniu 60 czerwonych zł i 4 tynfów)"
        ),
        "kategoria": "Dokończenie inkwizycji / Dekret Morela vs Pefsoniak o depozyt Wilgoczanki",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji o zniewagi Sebastiana Kozaka wobec cechu szewskiego. "
            "2) Inkwizycja na instancję Sławetnego Adama Pefsoniaka (1mus Testis Uczciwy Antoni Szulciński o upominaniu się o pieniądze Wilgoczanki od Marcina Morela). "
            "3) Inkwizycja na instancję Sławetnego Franciszka Potokowicza (1mus Testis Uczciwy Tomasz Młynarczyk o słowach Jakuba Troyczaka względem 32 zł w szafie). "
            "4) Dekret Uczciwego Marcina Morela przeciw Sławetnemu Adamowi Pefsoniakowi o zniewagi na Rynku w związku z depozytem Wilgoczanki (60 czerwonych zł i 4 tynfy; sąd odracza sprawę do przyjścia Wilgoczanki ze żniwa i zakłada vadium 10 grzywien oraz 2 niedziele więzienia)."
        ),
        "kwoty_i_podatki": "32 zł (w szafie); 60 czerwonych zł + 4 tynfy (depozyt Wilgoczanki); vadium 10 grzywien",
        "transkrypcja": (
            "208v\n"
            "na szewców... że psy złodzieie ciągną skórowie iak się udam to ich na wał za łeb powłóczemy.\n"
            "Na instancyą Sławetnego Adama Pefsoniaka wysłuchana iest inkwizycya: 1mus Testis Uczciwy Antoni Szulciński zeznał że przyszedł Adam Pefsoniak do mnie po rzep... którem mu był winien... słyszał że rzekł Marcin Morel do Adama Pefsoniaka upominay wasze swoiey żonce co mi wymawia pieniądze wilkockie a ia o nich nie wiem.\n"
            "Na instancyą Sławetnego Franciszka Potokowicza wysłuchana inkwizycya: 1mus Testis Uczciwy Tomasz Młynarczyk zeznał że mówił Jakub Troyczak Franciszkowi Potokowiczowi na co wy ludzie ciemierzycie w szafie macie złotych 32... alem żadnego besztania nie słyszał bom był podpity.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Morelem Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione zbesztania słowy nieuczciwemi małżonki aktora na Rynku które zbesztanie stało z racyi pieniędzy schowania Wilgoczeńskich... że miał mieć pieniądze czerwone złote które to ze Wilgoczanki u siebie 60 czerwonych zł... Sąd tedy sprawy wyrozumiawszy ponieważ taż Wilgoczanka na żniwo poszła ażeby była wymówiła aktorom... daie Sąd dyllacyą do przyścia ze żniwa Wilgoczanki... zakłada vadium grzywien dziesięć y więzienia dwu niedzielnym."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "427",
        "pagina": "pag. 209",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Dawid Abramowicz (Niewierny, aktor); Jakub Latoszowicz (Uczciwy, pozwany); "
            "Izrael Piekarz (Niewierny, aktor); "
            "Michał Szymański (Uczciwy, obdukcja); Żona Michała Szymańskiego (obdukcja); Szymańscy małżonkowie (obwinieni); "
            "Antoni Szulciński (Uczciwy, nabywca); Elżbieta Szulcińska (małżonka Antoniego); Stanisław Partyka (Uczciwy, zbywca); "
            "Herszko Eliaszowicz (Starozakonny, obywatel kraśnicki, manifestant); Eliasz Herszkowicz (syn Herszka)"
        ),
        "kategoria": "Dekrety długowe / Obdukcja Szymańskich / Intromisja ogrodu Partyczyńskiego / Manifestacja o włamanie",
        "opis_sprawy": (
            "1) Dekret Niewiernego Dawida Abramowicza przeciw Uczciwemu Jakubowi Latoszowiczowi o 7 zł (spłata w dwóch ratach po 3 zł 15 gr na św. Franciszek i św. Marcin). "
            "2) Dekret Niewiernego Izraela Piekarza przeciw Uczciwemu Jakubowi Latoszowiczowi o 5 zł 12 gr (sąd nakazuje aktorowi dopłacić 3 zł do zastawnej sukmany otaksowanej na 7 zł, z odcięciem 1 zł 12 gr). "
            "3) Obdukcja Uczciwego Michała Szymańskiego i jego żony pobitych przez Szymańskich małżonków. "
            "4) Intromisja Uczciwego Antoniego Szulcińskiego i Elżbiety małżonki na ogród Partyczyński za 24 zł od Uczciwego Stanisława Partyki. "
            "5) Początek manifestacji Starozakonnego Herszka Eliaszowicza z synem Eliaszem Herszkowiczem przeciw Starozakonnemu Abciowi Moskowiczowi."
        ),
        "kwoty_i_podatki": "7 zł (2 x 3 zł 15 gr); 5 zł 12 gr (sukmana za 7 zł); 24 zł (ogród Partyczyński)",
        "transkrypcja": (
            "209\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Dawidem Abramowiczem Aktorem a Pozwanym Uczciwym Jakubem Latoszowiczem oto ratione złotych siedmiu które pozwany aktorowi przyznał... Sąd... nakazuie ażeby pozwany dwiema ratami oddał aktorowi te złotych siedm: iedna rata na ś. Franciszek zł 3 gr 15 a druga rata na ś. Marcin zł 3 gr 15...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Izraelem Piekarzem Aktorem a Pozwanym Uczciwym Jakubem Latoszowiczem oto ratione złotych pięciu y groszy dwanaście... za który dług pograbił aktor pozwanego kazał wziąć sukmanę... Sąd... nakazuie ażeby aktor do tey sukmany dodał pozwanemu złotych trzy a sukmany wolno mu będzie komu chcieć przedać którą teraz Sąd otaxował zł siedm...\n"
            "Sub eodem Actu\n"
            "Obdukcya Uczciwego Michała Szymańskiego y żony iego którzy takowe pokazali razy... któremu pobiciu daią winę Szymańskim małżonkom.\n"
            "Sub eodem Actu\n"
            "Intromissya Uczciwego Antoniego Szulcińskiego y Elżbiety małżonki iego na ogród Partyczyński do którey intromissyi przypuścił Uczciwy Stanisław Partyka któren odebrał według taxy za ten ogród zł dwadzieścia cztery krom kosztów.\n"
            "Sub eodem Actu\n"
            "Przed tenże Urząd osobiście stanąwszy Starozakonny Herszko Eliaszowicz Obywatel Kraśnicki z Eliaszem Herszkowiczem synem swoim solennie się manifestowali przeciw Starozakonnemu Abciowi Mo-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "428",
        "pagina": "pag. 209v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Herszko Eliaszowicz (manifestant); Eliasz Herszkowicz (zięć Abcia, manifestant); "
            "Abcia Moskowicz (obywatel kraśnicki, pozwany); Leja Abciowa (małżonka Abcia, pozwana); "
            "Kamiński (JMć Pan, Administrator Klucza Kraśnickiego); "
            "Szymon Marszałek (Sławetny, Wójt Kraśnicki, wizytator); Antoni Petrykowski (Sławetny, Rezydent, wizytator); "
            "Mikołaj Grzymek (Sławetny, Ławnik, wizytator); Maciej Latoszowicz (Sławetny, Ławnik, wizytator); "
            "Bartłomiej Rzadkowski (Uczciwy); Żona Bartłomieja Rzadkowskiego (obdukcja); Córka Bartłomieja Rzadkowskiego (obdukcja)"
        ),
        "kategoria": "Manifestacja i wizja włamania Abcia Moskowicza do sklepu zięcia / Obdukcja Rzadkowskich",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Herszka i Eliasza Eliaszowiczów przeciw Abciowi Moskowiczowi i jego żonie Lei Abciowej o odbicie sklepu w biały dzień podczas kongresu, wyłupanie skrzyni z 20 czerwonymi zł, pierścieniem za 6 czerwonych zł i membranami na 1300 zł oraz rozsypanie korzeni; wizja przeprowadzona przez administratora JM Pana Kamińskiego, wójta Szymona Marszałka, rezydenta Antoniego Petrykowskiego i ławników Mikołaja Grzymka oraz Macieja Latoszowicza. "
            "2) Feria Quinta ante Festum Assumptionis BVM [13 VIII] 1744: Obdukcja żony i córki Uczciwego Bartłomieja Rzadkowskiego pobitych przez Kazimierza Stachowicza."
        ),
        "kwoty_i_podatki": "20 czerwonych zł, pierścień za 6 czerwonych zł, membrany na 1300 zł",
        "transkrypcja": (
            "209v\n"
            "skowiczowi Obywatelowi Kraśnickiemu... iż on zapomniawszy boiaźni Bożey y miłości bliźniego a do tego bliskiego zięcia swego... pomienionemu Niewiernemu Eliaszowi Herszkowiczowi miał swe towary w sklepie u tegoż Abcia Moskowicza, tenże Abcia Moskowicz z Leią małżonką swoią... sklep odbili y skrzynkę wyłupali w którey to skrzynce było czerwonych złotych dwadzieścia y pierścień kamieniami sadzony... który ważył czerwonych złotych sześć, y do tego trzy membrany na złotych tysiąc trzysta to wszystko Leja Abciowa zabrała... y korzenie tak wiele podczas tego rabunku w sklepie porozsypywała. Na co manifestanci wizyą urzędną ubili JM Pana Kamińskiego Administratora Klucza Kraśnickiego wyprowadzili którzy przyszedłszy widzieli skrzynkę odbitą, folg ieden złamany... y korzenie porozsypywane... na tey wizyi Sławetni Mężowie Szymon Marszałek Wóyt, Antoni Petrykowski Rezydent, Mikołay Grzymek, Maciey Latoszowicz Ławnicy...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Festum Assumptionis in Caelum Gloriosissimae Mariae Virginis pta Anno Dni 1744.\n"
            "Obdukcya Uczciwego Bartłomieia Rzadkowskiego małżonki y córki którego naprzód matka a żona pomienionego Rzadkowskiego pokazała raz siny na lewey ręce..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "429",
        "pagina": "pag. 210",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Kazimierz Stachowicz (Uczciwy, obwiniony); Żona i córka Bartłomieja Rzadkowskiego; "
            "Franciszek Potokowicz (Sławetny, Burmistrz, wizytator); Józef Jazdzyk (Sławetny, Ławnik, wizytator); "
            "Szymon Jettonek (gospodarz owsa); Stanisław Kilianek (wskazany); Augustyn Piotrowczyk (wskazany); "
            "Piotr Rodzonek (wskazany); Jazdzykowa (wdowa, wskazana); Syn Jazdzykowej wdowy; Tomasz Rachoń (wskazany); "
            "Jędrzej Leśniowski (Uczciwy, mieszczanin miasta Józefowa, aktor); "
            "Józef Ziółkowski (Uczciwy, mieszczanin z Ożarowa?, pozwany); Michał Nowicki (Uczciwy, mieszczanin, pozwany); "
            "Jan Leśniowski (ojciec Jędrzeja)"
        ),
        "kategoria": "Wizja owsa na Sznurze / Proces Jędrzeja Leśniowskiego z Józefowa o pomówienie o kradzież kontusza",
        "opis_sprawy": (
            "1) Dokończenie obdukcji Rzadkowskich (wskazanie na Kazimierza Stachowicza). "
            "2) Feria Secunda post Dominicam 12mam post Pentecostes [17 VIII] 1744: Wizja szkody w owsie na Sznurze na Relucinie (2 kopy owsa Szymona Jettonka zjedzone przez świnie Stanisława Kilianka, Augustyna Piotrowczyka, Piotra Rodzonka, Jazdzykowej wdowy i Tomasza Rachonia — wizytowali burmistrz Franciszek Potokowicz i ławnik Józef Jazdzyk). "
            "3) Proces Uczciwego Jędrzeja Leśniowskiego mieszczanina miasta Józefowa przeciw Uczciwym Józefowi Ziółkowskiemu i Michałowi Nowickiemu o zadanie kradzieży kontusza w mieście Ożarowie w zajeździe u Żyda (aktor przedstawił testimonium urzędowe z miasta Wielkiego Opatowa z 24 lipca 1744 r., że wziął kontusz po pijanemu przez pomyłkę ze wspólnego kołka i od razu go oddał)."
        ),
        "kwoty_i_podatki": "2 kopy owsa (szkoda)",
        "transkrypcja": (
            "210\n"
            "uderzony razów dwa y gubkę na ulicy w błocie skatał któremu pobiciu daią winę Uczciwemu Kazimierzowi Stachowiczowi na co świadectwo maią.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Duodecimam post Pentecostes proxima Anno Dni 1744.\n"
            "Wizya szkody w owsie na Sznurze na Relucinie do którey uznania szkody wychodzili Sławetni Franciszek Potokowicz Burmistrz y Józef Jazdzyk Ławnik którzy szkody uznali w tymże owsie kop dwie, temu zaś wypasieniu świniami daie winę Szymon Jettonek iako gospodarz tego owsa Uczciwym Stanisławowi Kiliankowi, Augustynowi Piotrowczykowi, Piotrowi Rodzonkowi, Jazdzykowey wdowie... Tomaszowi Rachoniowi...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Leśniowskim Mieszczaninem Miasta Józefowa Aktorem Sprawy a Pozwanemi Uczciwemi Józefem Ziółkowskim y Michałem Nowickim o zadanie złodzieystwa aktorowi że kontusz ukradł Żydowi opatowskiemu nocuiącemu w mieście Ożarowie... pokazał aktor testimonium urzędne z Miasta Wielkiego Opatowa... że pomieniony aktor nie z umysłu złodzieyskiego wziął był Żydowi opatowskiemu, ale będąc podpiłym... się omylił tenże aktor że zamiast sukmany swoiey wziął na się gdyż na iednym kołku leżały y to wziąwszy ten kontusz publice niósł y zaraz go oddał a swóy wziął..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "430",
        "pagina": "pag. 210v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jędrzej Leśniowski (aktor); Józef Ziółkowski (kramarz, pozwany); Michał Nowicki (pozwany); Jan Leśniowski (ojciec); "
            "Piotr Dudkowicz (Sławetny, mieszczanin urzędowski, aktor); Franciszek Panczyk (Uczciwy, pozwany); Jan Okoń (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret oczyszczający Jędrzeja Leśniowskiego / Sprawa o sztychowe",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jędrzeja Leśniowskiego vs Józef Ziółkowski (kramarz) i Michał Nowicki: sąd skazuje każdego z pozwanych na 2 grzywny aktorowi i 2 grzywny sądowi oraz publiczne przeproszenie aktora i jego ojca pod vadium 15 grzywien aktorowi i 6 grzywien sądowi. "
            "2) Sprawa Sławetnego Piotra Dudkowicza mieszczanina miasta Urzędowa przeciw Uczciwym Franciszkowi Panczykowi i Janowi Okoniowi o 6 gr za sztychowe i zabór trzewików (nakaz przysięgi dla aktora w piątek i wydania zaboru przez pozwanych)."
        ),
        "kwoty_i_podatki": "2 grzywny + 2 grzywny (od każdego z pozwanych), vadium 15 grzywien + 6 grzywien; 6 gr (sztychowe)",
        "transkrypcja": (
            "210v\n"
            "w testimonium opatowskim sub data 24 Julii in Anno praesenti... Sąd nasz dla admonicyi y pamięci ażeby nakazać ażeby Józef Ziółkowski kramarz dał aktorowi grzywien dwie y sądowi grzywien dwie, Michał Nowicki ma dać aktorowi grzywien dwie y sądowi grzywien dwie... maią ciż pozwani aktora przeprosić publice przy Urzędzie... a potym y przed ojcem jego... Na potym zaś vadium między stronami... po grzywien piętnaście aktorowi y sądowi... po grzywien sześć.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Piotrem Dudkowiczem Mieszczaninem Miasta Urzędowa Aktorem a Pozwanemi Uczciwemi Franciszkiem Panczykiem y Janem Okoniem oto ratione sześciu groszy które się należały za sztychowe dać... a oni powiadaią żeś szeląga nie brali od niego... wzięli aktorowi pozwani zabór trzewików par... Sąd nakazuie ażeby aktor w piątek przyszły tu w Kraśniku przysiągł in hanc iuramenti rotam iako oddał sztychowego groszy 6 pozwanym, a po wykonanym iuramencie... maią pozwani zabór wydać aktorowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "431",
        "pagina": "pag. 211",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Lisowski (Uczciwy, protestant); "
            "Janowa Jazdzykowa (wdowa, zgłaszająca obdukcję); Syn Janowej Jazdzykowej (pobity); Grzegorz Jazdzyk (obwiniony); "
            "Żydówka (protestantka); Antoninowa Latoszowiczowa (Uczciwa, pozwana); "
            "Maciej Latoszowicz (Sławetny, wizytator); Antoni Tokarczyk (Uczciwy, wizytator); Stanisław Pryczek (poszkodowany); Józef Gąska (winowajca)"
        ),
        "kategoria": "Obdukcje / Protestacja Żydówki / Wizja szkody w owsie Stanisława Pryczka",
        "opis_sprawy": (
            "1) Protestacja i obdukcja Uczciwego Tomasza Lisowskiego o poranienie ręki prawej kijem i wyrwanie włosów z głowy. "
            "2) Obdukcja syna Janowej Jazdzykowej wdowy pobitego kijem przez Grzegorza Jazdzyka (dziewięć razy na rękach, plecach i ramionach, rozcięty palec i zbite kolana). "
            "3) Feria Quarta ante Festum S. Bernardi [19 VIII] 1744: Protestacja Żydówki przeciw Uczciwej Antoninowej Latoszowiczowej o pobicie w domu i podarcie koszuli. "
            "4) Feria Sexta post Festum S. Bartholomaei [28 VIII] 1744: Wizja szkody w owsie Stanisława Pryczka (50 snopów zjedzonych, winny Józef Gąska — wizytatorowie Maciej Latoszowicz i Antoni Tokarczyk)."
        ),
        "kwoty_i_podatki": "50 snopów owsa (szkoda)",
        "transkrypcja": (
            "211\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Tomasz Lisowski z wielkim żalem solennie się protestował y krwawe y sine pokazał na ręce prawey... kiiem przecięty... y włosy z głowy prezentował które mu wydarto...\n"
            "Sub eodem Actu\n"
            "Przed tenże Urząd przyszła Janowa Jazdzykowa Wdowa z synem swoim pobitym kiiem których razów sinich y krwią zaszłych po rękach po plecach y po ramionach dziewięć y na szyi raz do krwi przecięty na członek y kolanami zbity któremu pobiciu daie winę Grzegorzowi Jazdzykowi.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Bernardi Abbatis pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Żydówka protestowała się z wielkim żalem przeciw Uczciwey Antoninowey Latoszowiczowey która protestantkę w domu swoim pochwyciwszy za oczy mie y biła na ziemi leżącą pięściami po głowie y koszuli rękaw podarty y od ramienia oderwany...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Bartholomaei Apostoli pta Anno Dni 1744.\n"
            "Wizya szkody w owsie Stanisława Pryczka do którey szkody uznania wychodzili Sławetny Maciey Latoszowicz y Uczciwy Antoni Tokarczyk teyże szkody uznali snopów 50 temu spaseniu daią winę Uczciwemu Józefowi Gąsce."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "432",
        "pagina": "pag. 211v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Agnieszka Kuskówna [Kuśkówna?] (protestantka); Kazimierz Młynarski (Uczciwy, pozwany); "
            "Stanisław Kilianek (Uczciwy, wizytator); Szymon Jettonek (wizytator); Maryanna Strzałkowska (Sławetna, poszkodowana); Oszyia Moskowicz (Niewierny, winowajca); "
            "Jędrzej Kępa (Uczciwy, protestant / instancja); Jan Okoń (Uczciwy, pozwany); Antoni Okoń (pozwany); Żona Jędrzeja Kępy; "
            "Józef Godowski (Sławetny, 1mus Testis); Bartosz Rzadkowski (uczestnik zajścia); Jędrzej Potokowicz (uczestnik); Michał Pefsoniak (gospodarz)"
        ),
        "kategoria": "Protestacja Agnieszki Kuskówny / Wizja szkody / Protestacja i inkwizycja Jędrzeja Kępy vs Okoniowie",
        "opis_sprawy": (
            "1) Protestacja Agnieszki Kuskówny przeciw Uczciwemu Kazimierzowi Młynarskiemu o okrwawienie i podarcie koszuli. "
            "2) Wizja szkody w ogrodzie Sławetnej Maryanny Strzałkowskiej (1 kopa grochu, 15 snopów prosa, 15 główek kapusty) dokonanej przez krowy Niewiernego Oszyi Moskowicza (wizytowali Stanisław Kilianek i Szymon Jettonek). "
            "3) Protestacja i początek inkwizycji Uczciwego Jędrzeja Kępy przeciw Uczciwym Janowi i Antoniemu Okoniom o pobicie przy domu Michała Pefsoniaka (1mus Testis Sławetny Józef Godowski o sprzeczce Kępy z Bartoszem Rzadkowskim, uderzeniu przez Jędrzeja Potokowicza i napaści Okoniów)."
        ),
        "kwoty_i_podatki": "1 kopa grochu, 15 snopów prosa, 15 główek kapusty",
        "transkrypcja": (
            "211v\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Agnieszka Kuskówna z wielkim żalem protestowała się przeciw Uczciwemu Kazimierzowi Młynarskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego bez dania okazyi protestantkę okrwawił dawszy iey trzy razy... y o ziemię uderzył y przy ramek u koszuli rozdarł.\n"
            "Sub eodem Actu\n"
            "Wizya szkody w grochu kapuście y prosie którey uznali Uczciwi Stanisław Kilianek y Szymon Jettonek: w grochu kopę iednę, w prosie snopów 15, główek kapusty 15 któremu popasieniu krowami daią winę Sławetna Maryanna Strzałkowska Niewiernemu Oszyi Moskowiczowi.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Jędrzey Kępa z wielkim żalem protestował się przeciw Uczciwym Janowi y Antoniemu Okoniom którzy zapomniawszy boiaźni Bożey y miłości bliźniego protestanta za czuprynę włóczyli y włosy wydarli... y żonę protestanta chcieli bić ale uciekła ledwo Okoniom...\n"
            "Na instancyą Uczciwego Jędrzeia Kępy wysłuchana iest inkwizycya:\n"
            "1mus Testis Sławetny Józef Godowski zeznał iż Jędrzey Kępa nie wiem o co przemawiali się z Bartoszem Rzadkowskim którego uderzył dwa razy w głowę... Jędrzey Potokowicz Jędrzeia Kępę tak zaraz skoczyli Okoniowie uchwycili za czuprynę nuż drzeć y bić potym skoczyliśmy y nie daliśmy bić, wyszedłszy ia na dwór Michała Pefsoniaka przyszedł do mnie Antoni Okoń..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "433",
        "pagina": "pag. 212",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Józef Godowski (1mus Testis); Michał Pefsoniak (2dus Testis); Antoni Szulciński (3tius Testis); Jędrzej Kępa (instancja); Antoni Okoń (pozwany); "
            "Józef Gąska (Uczciwy, protestant); Marcin Morel (Uczciwy, pozwany); "
            "Jakub Bielecki (Uczciwy, protestant); Sebastian Kozak (Uczciwy, pozwany); Dziewczyna Kozaka [Zosia Jasiębina]; Stanisław Kilianek (taksator); Tomasz Rachoń (taksator); "
            "Maciej Frug (Uczciwy, protestant); Jakub Wojciechowski (Uczciwy, ślusarz, pozwany)"
        ),
        "kategoria": "Dokończenie inkwizycji Kępy / Protestacje: Gąska vs Morel, Bielecki vs Kozak, Frug vs Wojciechowski",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji Jędrzeja Kępy (2dus Testis Michał Pefsoniak, 3tius Testis Antoni Szulciński). "
            "2) Feria Quarta post Festum S. Egidii [2 IX] 1744: Protestacja Uczciwego Józefa Gąski przeciw Uczciwemu Marcinowi Morelowi o zabranie szkapy z pola (przez co pozwano protestanta, że nie pojechał na wózbę). "
            "3) Feria Secunda ante Festum Nativitatis BVM [7 IX] 1744: Protestacja Uczciwego Jakuba Bieleckiego przeciw Uczciwemu Sebastianowi Kozakowi, którego dziewczyna Zosia Jasiębina użęła sierpem cielę w życie (taksa 18 zł przez Stanisława Kilianka i Tomasza Rachonia). "
            "4) Feria Quinta post Festum Nativitatis BVM [10 IX] 1744: Początek protestacji Uczciwego Macieja Fruga przeciw Uczciwemu Jakubowi Wojciechowskiemu o zniewagi."
        ),
        "kwoty_i_podatki": "18 zł (taksa cielęcia)",
        "transkrypcja": (
            "212\n"
            "rzekł do mnie a co będziesz świadczył na ramanie gdybym nie rzekł... to by mnie był uderzył.\n"
            "2dus Testis Michał Pefsoniak haec formalia recognovit.\n"
            "3tius Testis Antoni Szulciński zeznał żem nie był z początku alem przyszedł na hałas y widziałem że za czuprynę wodzili Jędrzeia Kępę y bili...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Sancti Egidii pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Józef Gąska solennie protestował się przeciw Uczciwemu Marcinowi Morelowi iż on protestantowi wziął szkapę na polu y na ulicy po polach ieździł którey szkapy nie puścił aż trzeciego dnia przez co protestanta pociągano że do wózby nie poiachał...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Nativitatis Beatissimae Mariae Virginis pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Jakub Bielecki solennie się z wielkim żalem protestował przeciw Uczciwemu Sebastyanowi Kozakowi którego dziewczyna czyli córka... Zosia Jasiębina tegoż protestanta cielę sierpem odrębiła w życie... które cielę otaxowali złotych 18 Uczciwi Stanisław Kilianek y Tomasz Rachoń.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Nativitatis Beatissimae Mariae Virginis pta Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Frug z wielkim żalem protestował się przeciw Uczciwemu Jakubowi Wojciechowskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta po dwa razy słowy nieuczciwemi pokonfundował..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "434",
        "pagina": "pag. 212v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Maciej Frug (protestant / aktor); Jakub Wojciechowski (ślusarz, pozwany); Żona Jakuba Wojciechowskiego; "
            "Walenty Rogulski (Uczciwy, 1mus Testis); Leybuś Eliaszowicz (Niewierny, 2dus Testis)"
        ),
        "kategoria": "Dokończenie protestacji, inkwizycja i początek dekretu Fruga vs Wojciechowski",
        "opis_sprawy": (
            "1) Dokończenie protestacji Macieja Fruga przeciw Jakubowi Wojciechowskiemu i jego żonie (zarzuty „ty psie złodzieju... pokaż mi metrykę”, próba pobicia córki Fruga). "
            "2) Feria Sexta [11 IX] 1744: Inkwizycja na instancję Macieja Fruga: 1mus Testis Walenty Rogulski (słyszał obelgi małżonki ślusarza na Fruga); 2dus Testis Niewierny Leybuś Eliaszowicz (potwierdził obelgi rzucane przez ślusarza przez 3 godziny, tak że córka Fruga musiała iść przez sad do miasta). "
            "3) Początek dekretu Macieja Fruga przeciw Jakubowi Wojciechowskiemu o zniewagi."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "212v\n"
            "wał pomieniony Woyciechowski y z żoną swoią że ty w winiarni siedzisz a z chałupy uciekasz a my cię opłacamy y obrabiamy, ty psie złodzieiu parszywy... ty pieczkosiu pokaż mi metrykę, tegoż protestanta córkę chcieli bić oboie Woyciechowscy małżonkowie aż ledwo uciekła...\n"
            "Actum in Crastino Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta pta Anno Dni 1744.\n"
            "Na instancyą Uczciwego Macieia Fruga wysłuchana iest inkwizycya:\n"
            "1mus Testis Walenty Rogulski tacto pectore recognovit że małżonka ślusarza wołała na Frugę ty psie pieczkosiu nie dawno ci parchy z głowy zdarty...\n"
            "2dus Testis Niewierny Leybuś Eliaszowicz zeznał że wołał samo ślusarz na Frugę ty złodzieiu pieczkosiu... tego wołania było ze trzy godziny tak że y to zeznał że drogi nie dał ślusarz pójść do miasta aż musiała przez sad iść.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Macieiem Frugą Aktorem Sprawy a Pozwanym Uczciwym Jakubem Woyciechowskim oto ratione wołania słów nieuczciwych na aktora y zadawania złodzieystwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "435",
        "pagina": "pag. 213",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Maciej Frug (aktor); Jakub Wojciechowski (pozwany); "
            "Berek Markowicz (Starozakonny, instancja); Eliasz Moskowicz (Starozakonny, instancja); Syn Eliasza Moskowicza; "
            "Franciszek Potokowicz (Sławetny, Burmistrz, deputowany); Mikołaj Okoń (Sławetny, Ławnik, deputowany); Jan Morel (Sławetny, Ławnik, deputowany); "
            "Antoni Tokarczyk (Uczciwy, instancja); Szymon Marszałek (Sławetny, Wójt Kraśnicki)"
        ),
        "kategoria": "Dekret Fruga vs Wojciechowski / Sprawa zagrodzenia drogi do winiarni / Taksa świni",
        "opis_sprawy": (
            "1) Dokończenie dekretu Macieja Fruga przeciw Jakubowi Wojciechowskiemu: aktor okazał w sądzie swoją metrykę, a sąd skazał pozwanego na 3 grzywny aktorowi, 4 grzywny sądowi, 3 dni więzienia za kłodą i przeprosiny aktora (a pozwany ma prawo okazać swoje listowe i metrykę za zarzut partactwa). "
            "2) Deputacja burmistrza Franciszka Potokowicza oraz ławników Mikołaja Okonia i Jana Morela na instancję Starozakonnych Berka Markowicza i Eliasza Moskowicza z synem przeciw Jakubowi Wojciechowskiemu, który zagrodził przejście przed swoją chałupą do winiarni — nakaz rozrzucenia zagrodzenia. "
            "3) Feria Tertia post Festum S. Mathaei [22 IX] 1744: Taksa pokaleczonej świni Antoniego Tokarczyka na 12 zł (deputowani z ramienia wójta Szymona Marszałka: Jan Morel i Maciej Latoszowicz ławnicy)."
        ),
        "kwoty_i_podatki": "3 grzywny (aktorowi) + 4 grzywny (sądowi); 12 zł (taksa świni)",
        "transkrypcja": (
            "213\n"
            "takowe iako aktorowa metryka którą prezentował w Sądzie świadczy... Sąd między stronami sprawy wyrozumiawszy y inkwizycyą przesłuchawszy nakazuie ażeby za te publici dał pozwany aktorowi grzywien trzy, sądowi grzywien cztery y więzienia ażeby trzy dni siedział za kłodą a po wyściu z więzienia ażeby deprekacyą pozwany aktorowi uczynił... A że zaś aktor przy poswarze zadał pozwanemu że iest partacz y z miasta wypędzony na co powinien swoie listowe pokazać y metrykę...\n"
            "Sub eodem Actu\n"
            "Na instancyą Starozakonnych Berka Markowicza, Eliasza Moskowicza y syna tego z Urzędu Wóytowskiego byli deputowani Sławetni Mężowie dobrze wiadomi y pamiętni Franciszek Potokowicz Burmistrz, Mikołay Okoń, Jan Morel do chałupy Uczciwego Jakuba Woyciechowskiego który czego nie bywało przed swą chałupą zagrodził którędy przed nie tylko piechotą iako ścieżką przechodzili ale y wierzchem przeieżdżało... Urząd Wóytowski kazał rozrzucić.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sancti Mathaei Apostoli pta Anno Dni 1744.\n"
            "Na instancyą Uczciwego Antoniego Tokarczyka byli deputowani z ramienia Sławetnego Szymona Marszałka Wóyta Kraśnickiego na otaxowanie pokaleczoney świni którą Sławetni Mężowie otaxowali Jan Morel y Maciey Latoszowicz Ławnicy zł 12..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "436",
        "pagina": "pag. 213v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Tokarczyk (Uczciwy, instancja); Jakub Bielecki (Uczciwy, obwiniony); Jan Czelej (Uczciwy, 1mus Testis); Łukasz Młynarz; "
            "Maciej Frug (Uczciwy, strona); Jakub Wojciechowski (Uczciwy, strona)"
        ),
        "kategoria": "Inkwizycja o zbicie świni luśnią / Zapis vadium między Frugą a Wojciechowskim",
        "opis_sprawy": (
            "1) Dokończenie taksy świni Antoniego Tokarczyka (wina przypisana Uczciwemu Jakubowi Bieleckiemu). "
            "2) Inkwizycja na instancję Antoniego Tokarczyka: 1mus Testis Uczciwy Jan Czelej zeznał, że świnia przeszła przez łąkę młynarzową i wlazła w tatarkę czaplińską, skąd wypędził ją parobek z psem, a Jakub Bielecki bił ją luśnią dwiema nawrotami aż na zabicie. "
            "3) Zapis vadium 12 grzywien między Maciejem Frugą a Jakubem Wojciechowskim (na prośbę stron po dekrecie o pokój sąsiedzki — połowa stronie, połowa sądowi i 2 dni za kłodą; podpisy krzyżami: Maciey Frug +, Jakub Woyciechowski +). "
            "4) Nagłówek: Feria Secunda ante Festum S. Michaelis [28 IX] 1744."
        ),
        "kwoty_i_podatki": "vadium 12 grzywien (połowa stronie, połowa sądowi)",
        "transkrypcja": (
            "213v\n"
            "...któremu pokaliczeniu pomieniony Antoni Tokarczyk daie winę Uczciwemu Jakubowi Bieleckiemu.\n"
            "Sub eodem Actu\n"
            "Na instancyą Uczciwego Antoniego Tokarczyka wysłuchana inkwizycya:\n"
            "1mus Testis Uczciwy Jan Czeley zeznał że widziałem że świnia tegoż Antoniego Tokarczyka przeszła przez łąkę młynarzową y wlazła w tatarkę czaplińską... wygnała tę świnię z tatarki... poszedł z psem y wyścewał na łąkę... y tam ią luśnią bił dwiema nawrotami iuż na zabicie...\n"
            "Sub eodem Actu\n"
            "Według dekretu ferowanego sub Actu Feria Sexta post Festum Nativitatis BVM pta Anno Dni 1744 między Uczciwym Macieiem Frugą Aktorem a Pozwanym Uczciwym Jakubem Woyciechowskim któren zaspokoił aktora we wszystkim także y Sąd, ciż wyżey pomienieni samiż prosili Sądu Oboynego Urzędu aby między niemi było vadium zapisane dla lepszego pokoju... Zakłada vadium która by z nich strona miała na potym dać okazyą... ma dać nieodpuszczonych grzywien dwanaście... połowę stronie drugą połowę sądowi y więzienia za kłodą ma siedzieć niedziel dwie... kładą znaki krzyża świętego: Maciey Frug +, Jakub Woyciechowski +.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Michaelis pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "437",
        "pagina": "pag. 214",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciechowa Jazdzykowa (Uczciwa, obdukcja / aktorka); Tomasz Rachoń (Uczciwy, pozwany / obdukcja); Małżonka Tomasza Rachonia (pozwana / obdukcja); "
            "Grzegorz Jazdzyk (Uczciwy, obwiniony); "
            "Błażej Jedeniarz (Uczciwy, przedmieszczanin kraśnicki, zeznający); Mikołaj Okoń (Sławetny, były zastawnik sznura)"
        ),
        "kategoria": "Obdukcje i dylacja Jazdzykowej vs Rachoń / Początek zeznania Błażeja Jedeniarza o sznurze",
        "opis_sprawy": (
            "1) Obdukcja Uczciwej Wojciechowey Jazdzykowey (siniaki na ramieniu lewym i goleni od Tomasza Rachonia i jego żony). "
            "2) Dylacja do środy w sprawie Wojciechowey Jazdzykowey przeciw Tomaszowi Rachoniowi o pobicie. "
            "3) Obdukcja Uczciwego Tomasza Rachonia i jego małżonki (zbite palce, rana na nosie, siniaki na plecach od Grzegorza Jazdzyka). "
            "4) Feria Sexta post Festum S. Michaelis [2 X] 1744: Początek zeznania Uczciwego Błażeja Jedeniarza przedmieszczanina kraśnickiego o puszczeniu sznura roli za 7 zł (wcześniej oddał go Sławetnemu Mikołajowi Okoniowi, a teraz z powodu odległości i małego pożytku puszcza innemu)."
        ),
        "kwoty_i_podatki": "7 zł (zastaw sznura roli)",
        "transkrypcja": (
            "214\n"
            "Obdukcya Uczciwey Wojciechowey Jazdzykowey która takowe pokazała razy: na ramieniu lewym raz siny y krwią zaszły, drugi raz na goleni lewey siny które razy zadali Uczciwy Tomasz Rachoń z małżonką.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Woyciechowką Jazdzykową Aktorką a Pozwanym Uczciwym Tomaszem Rachoniem oto ratione pobicia się między sobą... daie Sąd dyllacyą do środy przyszłey ażeby obiedwie strony stawiły świadectwo...\n"
            "Sub eodem Actu\n"
            "Obdukcya Uczciwego Tomasza Rachonia który takowe pokazał razy: u lewey ręki palce dwa u iednego członek zbity... nos prawy... przecięty, na plecy utyskuie y na boki... któremu pobiciu daie winę Uczciwemu Grzegorzowi Jazdzykowi y za czuprynę darł... Tegoż obduktanta małżonka pokazała na plecach dwa siniaki krwią zaszłych.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Michaelis pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Błażey Jedeniarz Przedmieszczanin Kraśnicki któren dawszy na sznur zastawisku Sławetnemu Mikołaiowi Okoniowi złotych siedm tenże sznur temuż pomienionemu Błażeiowi Jedeniarzowi puścił do oddania tych złotych siedmiu któren to sznur trzyma od lat kilkunastu. Teraz tedy tenże Błażey Jedeniarz będący potrzebny grosza a do tego że w odległości mieszka od tegoż sznura..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "438",
        "pagina": "pag. 214v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Błażej Jedeniarz (zeznający); Jan Szubartowski (Uczciwy, młynarz podmłyński, nabywca); Mikołaj Okoń (wzm. o spalonym konsensie); "
            "Maciej Puzyński [Puczyński?] (Pan, zgłaszający); Teressa Latoszowiczowa (Panna, siostrzenica Puzyńskiego); Służebna dziewka (obwiniona); "
            "Walenty Rozmarynowski (Uczciwy, magister stolarski, obdukcja); Maciej Latoszowicz (Sławetny, obwiniony); Antoni Okoń (obwiniony); "
            "Wojciech Jakubowski [Wojciechowski] (Uczciwy, ślusarz, protestant)"
        ),
        "kategoria": "Zapis sznura Janowi Szubartowskiemu / Obdukcja stolarza Rozmarynowskiego / Protestacja ślusarza",
        "opis_sprawy": (
            "1) Dokończenie zeznania Błażeja Jedeniarza: puszcza sznur za 7 zł Uczciwemu Janowi Szubartowskiemu młynarzowi podmłyńskiemu (konsens u Mikołaja Okonia zgorzał; podpis krzyżem: Błażey Jedeniarz +). "
            "2) Feria Secunda post Festum S. Francisci [5 X] 1744: Skarga Pana Macieja Puzyńskiego z siostrzenicą Panną Teressą Latoszowiczową o pobicie w oko przez służebną dziewkę na ławie przy wodzie. "
            "3) Feria Tertia post Festum S. Francisci [6 X] 1744: Obdukcja Uczciwego Walentego Rozmarynowskiego magistra kunsztu stolarskiego pobitego w twarz przez Sławetnego Macieja Latoszowicza i Antoniego Okonia. "
            "4) Protestacja Uczciwego Wojciecha [Jakuba?] Wojciechowskiego ślusarza przeciw Sławetnemu Maciejowi Latoszowiczowi o uderzenie w policzek."
        ),
        "kwoty_i_podatki": "7 zł (zastaw sznura)",
        "transkrypcja": (
            "214v\n"
            "szcza takimże prawem Uczciwemu Janowi Szubartowskiemu młynarzowi podmłyńskiemu który blisko tegoż sznura mieszka w teyże samey summie iako dał pomienionemu Okoniowi na któren sznur miał konsens ale mu zgorzał, te zaś zł siedm przy pomienionym Urzędzie odebrał z których odebrania kwituie pomienionego Jana Szubartowskiego na co iako pisać nieumieiętny kładzie znak krzyża świętego: Błażey Jedeniarz +.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sancti Francisci Confessoris pta Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Pan Maciey Puzyński z Teressą Latoszowiczową Panną siostrzenicą swoią którey bez dania okazyi służebna dziewka w prawe oko kijem uderzyła od którego uderzenia oko sinie y krwią zaszłe, też obduktantkę pobita na ławie wodę biorącey.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sancti Francisci Confessoris pta Anno Dni 1744.\n"
            "Obdukcya Uczciwego Walentego Rozmarynowskiego stolarskiego kunsztu magistra na instancyą iego są zapisane rany: drapów dwa na lewym policzku y sam policzek zapuchły od uderzenia ręką dwa razy od Sławetnego Macieia Latoszowicza a trzeci raz od Antoniego Okonia...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Woyciech [Jakub] Woyciechowski Ślusarz solennie się protestował przeciw Sławetnemu Macieiowi Latoszowiczowi który protestantowi dał policzek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "439",
        "pagina": "pag. 215",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Walenty Rozmarynowski (Uczciwy, magister stolarski, aktor); Maciej Latoszowicz (Sławetny, pozwany); Jakub Wojciechowski (Uczciwy, ślusarz); "
            "Antoni Petrykowski (Sławetny, Rezydent i Cechmistrz kunsztu kowalskiego, manifestant); "
            "Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego i Cechmistrz kunsztu krawieckiego, pozwany); "
            "Szymon Dudek (Uczciwy, aktor); Maciej Kidacz (Uczciwy, pozwany); Stanisław Koczon (nieboszczyk); Boryszowski (nieboszczyk Pan, dzierżawca)"
        ),
        "kategoria": "Dylacja Rozmarynowskiego / Manifestacja Rezydenta Petrykowskiego / Spór o niwkę Kanaszkowską",
        "opis_sprawy": (
            "1) Dylacja do dnia jutrzejszego w sprawie Walentego Rozmarynowskiego magistra stolarskiego przeciw Sławetnemu Maciejowi Latoszowiczowi o pobicie na gospodzie (oraz odroczenie sprawy Jakuba Wojciechowskiego). "
            "2) Manifestacja Sławetnego Antoniego Petrykowskiego Rezydenta i Cechmistrza kunsztu kowalskiego przeciw Sławetnemu Szymonowi Szankiewiczowi Deputatowi Trybunału Zamoyskiego i Cechmistrzowi kunsztu krawieckiego o publiczną zniewagę u Żydówki Łaskowej („że wasze prawa nic nie ważne jedno niemi utryć...”). "
            "3) Feria Quinta post Festum S. Francisci [8 X] 1744: Dylacja do piątku w sprawie Uczciwego Szymona Dudka przeciw Uczciwemu Maciejowi Kidaczowi o niwkę Kanaszkowską po dziadzie aktora (pozwany powołuje się na spłatę 75 zł długu za Stanisława Koczana nieboszczykowi Panu Boryszowskiemu dzierżawcy)."
        ),
        "kwoty_i_podatki": "75 zł (wzm. długu Stanisława Koczana)",
        "transkrypcja": (
            "215\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Walentym Rozmarynowskim Magistrem kunsztu stolarskiego Aktorem Sprawy a Pozwanym Sławetnym Macieiem Latoszowiczem oto ratione pobicia aktora na gospodzie... Sąd daie dyllacyą stronam aż do dnia iutrzeyszego aby strony stawiły świadectwo... A że zaś przy pomienionym aktorze dostał się policzek Uczciwemu Jakubowi Woyciechowskiemu więc tę sprawę Sąd za nim odkłada na dalszy czas.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Antoni Petrykowski na ten czas Rezydent Kraśnicki y Cechmistrz kunsztu kowalskiego solennie się z wielkim żalem manifestował przeciw Sławetnemu Szymonowi Szankiewiczowi Deputatowi Trybunału Zamoyskiego y Cechmistrzowi kunsztu krawieckiego który na gospodzie u Żydówki Łaskowey publice w oczy pomienionemu manifestantowi powiedział że wasze prawa nic nie ważne iedno niemi utryć...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sancti Francisci Confessoris pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Szymonem Dudkiem Aktorem a Pozwanym Uczciwym Macieiem Kidaczem oto ratione niwki Kanaszkowskiey do którey niwki aktor interessuie się iako po dziadu swoim... Pozwany zaś powiada żem płacił z tey niwki nieboszczykowi Panu Boryszowskiemu dzierżawcy długu za Stanisława Koczana złotych siedmdziesiąt pięć... Sąd... daie dyllacyą do piątku blisko przyszłego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "440",
        "pagina": "pag. 215v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Mosiek Rzeźnik (Niewierny, aktor); Piotr Potokowicz (Sławetny, pozwany); "
            "Maciej Kidacz (Uczciwy, instancja / pozwany); Kazimierz Barankowicz (Sławetny, 1mus Testis); "
            "Boryszowski (nieboszczyk Pan); Stanisław Koczan (nieboszczyk); Szymon Dudek (aktor); Babka Kanaszkowa (wzm.)"
        ),
        "kategoria": "Dekret Mośka Rzeźnika vs Potokowicz / Inkwizycja i dylacja o niwkę Kanaszkowską",
        "opis_sprawy": (
            "1) Dekret Niewiernego Mośka Rzeźnika przeciw Sławetnemu Piotrowi Potokowiczowi o 30 zł długu: spłata w dwóch ratach po 15 zł (za tydzień i za 2 niedziele pod rygorem więzienia). "
            "2) Feria Sexta post Festum S. Francisci [9 X] 1744: Inkwizycja na instancję Uczciwego Macieja Kidacza: 1mus Testis Sławetny Kazimierz Barankowicz słyszał, że Kidacz płacił dług nieboszczykowi Panu Boryszowskiemu za nieboszczyka Stanisława Koczana, ale nie był przy liczeniu. "
            "3) Dylacja w sprawie Szymona Dudka przeciw Maciejowi Kidaczowi o niwkę Kanaszkowską (poszukiwanie dokumentów w księgach miejskich zamiast przysięgi)."
        ),
        "kwoty_i_podatki": "30 zł (2 raty po 15 zł); 75 zł (wzm. długu Koczana)",
        "transkrypcja": (
            "215v\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem a Pozwanym Sławetnym Piotrem Potokowiczem oto ratione długu złotych trzydzieści za skóry brane iako sobie strony przyznały... Więc Sąd nakazuie ażeby pozwany od aktu dzisieyszego za tydzień połowę zł 15 a drugie złotych piętnaście za niedziel dwie... powinien będzie w więzieniu zasiąść...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Francisci Confessoris pta Anno Dni 1744.\n"
            "Na instancyą Uczciwego Macieia Kidacza wysłuchana iest inkwizycya: 1mus Testis Sławetny Kazimierz Barankowicz zeznał żem słyszał co płacił dług nieboszczykowi Panu Boryszowskiemu Maciey Kidacz za nieb. Stanisława Koczana alem przy tym nie był kiedy liczył y dokumentalne tego nie wiem...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Szymonem Dudkiem Aktorem a Pozwanym Uczciwym Macieiem Kidaczem ratione niwki Kanaszkowskiey... iż babka iego powiedziała że żadnego długu na tey niwce nie masz... za tego zaś nieb. Koczana płacił dług zł 75. Więc w tey sprawie daie Sąd dyllacyą do dalszego czasu ażeby dokumenta w księgach szukać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "441",
        "pagina": "pag. 216",
        "data_rok": "1744 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Maryanna Rodzonkowa (Uczciwa, wdowa z Przedmieścia Zarzecza, zeznająca); "
            "Jan Czubartowski (Uczciwy, młynarz podmłyński, dzierżawca / pełnomocnik); Jędrzej Rymarczyk (Uczciwy, posiadacz dwojga stajów); "
            "Berek Markowicz (Starozakonny, aktor); Wojciech Tokarczyk (Uczciwy, pozwany); Matka Wojciecha Tokarczyka (nieboszczka); "
            "Józef Godowski (Sławetny, świadek); Jan Jayczyk (świadek)"
        ),
        "kategoria": "Dzierżawa niwki Pysikowskiej na Górach / Dekret Berka Markowicza vs Wojciech Tokarczyk",
        "opis_sprawy": (
            "1) Feria Quarta ante Festum S. Hedwigis [14 X] 1744: Zeznanie Uczciwej Maryanny Rodzonkowej wdowy z Przedmieścia Zarzecza o puszczeniu niwki Pysikowskiej na Przedmieściu Górach Uczciwemu Janowi Czubartowskiemu młynarzowi podmłyńskiemu na przyszłe lata aż do św. Jana Chrzciciela 1745 r. za pół korca żyta rocznie i opłacanie podatków (z pełnomocnictwem do ugody z Jędrzejem Rymarczykiem o dwoje stajów). "
            "2) Feria Sexta post Festum S. Hedwigis [16 X] 1744: Początek dekretu Starozakonnego Berka Markowicza przeciw Uczciwemu Wojciechowi Tokarczykowi o 9 zł 11 gr długu po matce nieboszczce (świadkowie Sławetny Józef Godowski i Jan Jayczyk)."
        ),
        "kwoty_i_podatki": "pół korca żyta rocznie; 9 zł 11 gr (dług Berka Markowicza)",
        "transkrypcja": (
            "216\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Hedwigis Virginis et Martyris pta Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Maryanna Rodzonkowa Wdowa z Przedmieścia Zarzecza zdrowa będąc na ciele y umyśle... zeznała iż będąc osierociałą y podupadłą nie mogąc gruntów swoich zasiewać, więc niwkę swoią nazwaną Pysikowską na Przedmieściu Górach leżącą spuszcza do czasu pewnego Uczciwemu Janowi Czubartowskiemu młynarzowi podmłyńskiemu z którym się zgodziła że iey powinien będzie dawać żyta co rocznie iako sukcesorce pół korca na przyszłe lata... czynsz z czworga stajów od pomienionego Jana Czubartowskiego... aż do Świętego Jana Chrzciciela w roku przyszłym 1745... a że zaś na tey niwce trzyma Uczciwy Jędrzey Rymarczyk staje dwoie w samym środku... daie... Janowi Czubartowskiemu plenipotencyą ażeby... zgodził się z Jędrzeiem Rymarczykiem...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Hedwigis Virginis et Martyris pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Starozakonnym Berkiem Markowiczem Aktorem a Pozwanym Uczciwym Woyciechem Tokarczykiem oto ratione złotych dziewięciu y groszy iedenaście iako aktor powiada że matka nieboszczka pozwanego gotowemi y trunkiem nabrała iako y dwóch mężów przed Sądem zeznali: Sławetny Józef Godowski... y drugi Jan Jayczyk..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "442",
        "pagina": "pag. 216v",
        "data_rok": "1744 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Berek Markowicz (aktor); Wojciech Tokarczyk (pozwany); Matyaszowa Tokarzowa (nieboszczka matka); Wawrzyniec Pefsoniak (wzm.); Wawrzyniec Jazdzyk (wzm.); "
            "Lema Sapszyna (Niewierna, aktorka); Tomaszowa Kępina (Uczciwa, pozwana); Józefowa Kozina (wzm.); "
            "Jankiel Słomowicz (Niewierny, obywatel kraśnicki, aktor); Jeyza [Jozy] Matyaszek (Niewierny, obywatel kraśnicki, aktor); "
            "Stanisław Relga (Sławetny, mieszczanin urzędowski, pozwany)"
        ),
        "kategoria": "Dekret Berka Markowicza / Sprawa o spódniczkę / Sprawa ze Stanisławem Relgą z Urzędowa",
        "opis_sprawy": (
            "1) Dokończenie dekretu Berka Markowicza vs Wojciech Tokarczyk (nakaz zapłaty 4 zł 21 gr po św. Marcinie i 4 zł 20 gr po Trzech Królach 1745 r.). "
            "2) Dekret Niewiernej Lemy Sapszyny przeciw Uczciwej Tomaszowej Kępinie o 15 zł za spódniczkę (po połowie: 7 zł 15 gr po św. Marcinie, wolne prawo o Józefową Kozinę). "
            "3) Feria Tertia ante Festum S. Ursulae [20 X] 1744: Dekret Niewiernych Jankla Słomowicza i Jeyzy [Jozego] Matyaszka obywateli kraśnickich przeciw Sławetnemu Stanisławowi Reldze mieszczaninowi urzędowskiemu o niedokończenie budynku za 48 zł (wyliczenie tynfów i groszy; nakaz oddania 1 zł 10 gr aktorom)."
        ),
        "kwoty_i_podatki": "4 zł 21 gr + 4 zł 20 gr (dług Tokarczyka); 7 zł 15 gr (spódniczka); 48 zł (kontrakt budowlany, zwrot 1 zł 10 gr)",
        "transkrypcja": (
            "216v\n"
            "...Sąd... nakazuie ażeby pozwany dwiema ratami oddał po połowie: pierwsza rata nazaiutrz po Świętym Marcinie zł 4 y gr 21, druga rata zł 4 y gr 20 po SS. Trzech Królach w roku przyszłym 1745...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Lemą Sapszyną Aktorką a Pozwaną Uczciwą Tomaszową Kępiną oto ratione spódniczki którą aktorka wysłała Józefowey Kozinie... Sąd nakazuie ażeby tak aktorka iak y pozwana po połowie szkodowały zaczem ma dać pozwana aktorce po Świętym Marcinie nazaiutrz zł 7 y gr 15...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Ursulae Virginis et Martyris pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernemi Janklem Słomowiczem y Jeyzą Matyaszkiem Obywatelami Kraśnickiemi Aktorami Sprawy a Pozwanym Sławetnym Stanisławem Relgą Mieszczaninem Urzędowskim oto ratione że zkontraktowawszy z pomienionemi aktorami ażeby był budynku dokończył za złotych 48... Sąd... nakazuie... oddać aktorom zł 1 y gr 10."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "443",
        "pagina": "pag. 217",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (Uczciwy, aktor); Jan Boguta (Uczciwy, pozwany); "
            "Wawrzyńcowa Jazdzykowa (Uczciwa); Bartłomiej Piasecki (nieboszczyk, brat aktora); Córka Jana Boguty (sierota); "
            "Leybuś Ayzykowicz (Niewierny, aktor); Jakub Troyczak (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o niwkę Ślusarzowską / Dekret Leybusia Ayzykowicza vs Jakub Troyczak",
        "opis_sprawy": (
            "1) Ipso Festo S. Ursulae [21 X] 1744: Dekret Uczciwego Augustyna Piaseckiego przeciw Uczciwemu Janowi Bogucie o niwkę Ślusarzowską (którą Uczciwa Wawrzyńcowa Jazdzykowa zapisała żonie pozwanego z nieboszczykiem Bartłomiejem Piaseckim w wianie, po której została jedyna córka): sąd nakazuje podzielić niwkę po połowie wzdłuż do czasu zamążpójścia córki. "
            "2) Feria Sexta post Festum S. Ursulae [23 X] 1744: Dekret Niewiernego Leybusia Ayzykowicza przeciw Uczciwemu Jakubowi Troyczakowi o 14 zł (5 zł przyznane w niedzielę, a na 9 zł spornych przysięga aktora w bożnicy na rodał i zwrot zabranej sukmany)."
        ),
        "kwoty_i_podatki": "14 zł (5 zł + przysięga na 9 zł)",
        "transkrypcja": (
            "217\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Ipso Festo Sanctae Ursulae Virginis et Martyris pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piaseckim Aktorem a Pozwanym Uczciwym Janem Bogutą oto ratione niwki Ślusarzowskiey którą Uczciwa Wawrzyńcowa Jazdzykowa matka nieboszczki żony pozwanego z nieboszczykiem Bartłomiejem Piaseckim spłodzoney w wianie ieyże y zięciowi urzędnie zapisała, a że zaś pomarła taż córka... z którey iest córka iedna... Sąd zważywszy... nakazuie Sąd aby sobie ludzi urzędnych wzięli którzy będą tę moc mieli podzielić ich tą niwką po połowie wzdłuż... aż do tąd poko się nie trafi teyże córce za mąż iść.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Ursulae Virginis et Mart. pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Jakubem Troyczakiem oto ratione złotych 14... Sąd... nakazuie pozwanemu ażeby przyznanych złotych pięć oddał aktorowi w przyszłą niedzielę, na złotych zaś dziewięć ma aktor przysiądz w bożnicy na rodale... a po odebraniu zł 9 ma aktor sukmanę wrócić pozwanemu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "444",
        "pagina": "pag. 217v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (Niewierny, aktor); Tomaszowa Kępina (Uczciwa, pozwana); Mąż Tomaszowej Kępiny; "
            "Szymon (Starozakonny, Hospitalny Synagogi Kraśnickiej, aktor); Antoni Okoń (Uczciwy, pozwany); "
            "Jakub Troyczak (Uczciwy, pozwany); Tomasz Młynarczyk (Uczciwy, pozwany); Józef Koza (wzm. dług)"
        ),
        "kategoria": "Dekret Leybusia vs Kępina / Spór o kurę szpitalnika żydowskiego / Rękojmia za Józefa Kozę",
        "opis_sprawy": (
            "1) Dekret Niewiernego Leybusia Ayzykowicza przeciw Uczciwej Tomaszowej Kępinie o 22 zł (nakaz zapłaty 4 zł po św. Marcinie i 4 zł po Trzech Królach oraz przysięgi na 2 zł). "
            "2) Sprawa Starozakonnego Szymona Hospitalnego Synagogi Kraśnickiej przeciw Uczciwemu Antoniemu Okoniowi o pobicie w domu po targu i o kurę (nakaz stawienia świadków przez obie strony na przyszły piątek). "
            "3) Sprawa Uczciwej Tomaszowej Kępiny przeciw Uczciwym Jakubowi Troyczakowi i Tomaszowi Młynarczykowi o wyręczenie z więzienia Józefa Kozy (nakaz osadzenia rękojemców w więzieniu, aż stawią Józefa Kozę). "
            "4) Nagłówek: Feria Quinta post Festum SS. Simonis et Judae [29 X] 1744."
        ),
        "kwoty_i_podatki": "22 zł (12 zł oddane, 8 zł zasądzone: 4 zł + 4 zł, 2 zł sporne)",
        "transkrypcja": (
            "217v\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwaną Uczciwą Tomaszową Kępiną oto ratione zł 22 które pozwany pretenduie u męża pozwaney... Sąd nakazuie pozwaney aby po Świętym Marcinie nazaiutrz oddała aktorowi zł 4 a drugie złotych 4 po Świętych Trzech Królach także nazaiutrz, a o których dwa ma się aktor dobrze porachować z mężem pozwaney...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Szymonem Hospitalnym Synagogi Kraśnickiey Aktorem Sprawy a Pozwanym Uczciwym Antonim Okoniem oto ratione pobicia aktora którego pozwany pobił w domu swoim... a o tę kurę Sądowi nie można wiedzieć którey zaisto była czyli aktorowa czyli pozwanego. Sąd... nakazuie stronom aby świadectwo stawili o pobicie... na przyszły piątek.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Tomaszową Kępiną Aktorką a Pozwanemi Uczciwemi Jakubem Troyczakiem y Tomaszem Młynarczykiem oto ratione wyręczenia z więzienia Józefa Kozy któren był wsadzony z dekretu... Sąd... nakazuie ażeby rękojemcy pomienieni poszli na więzienie poki nie maią schodzić z więzienia poki aż maią stawić Józefa Kozę do sprawy na przyszły piątek.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sanctorum Simonis et Judae Apostolorum pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "445",
        "pagina": "pag. 218",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy, odbudowujący pogorzelisko); "
            "Wawrzyniec Jazdzyk (syn Jana Jazdzyka z pierwszego małżeństwa, aktor); Jan Jazdzyk (nieboszczyk, ojciec); "
            "Macocha Wawrzyńca Jazdzyka (wdowa, pozwana); Troje dzieci z powtórnego małżeństwa"
        ),
        "kategoria": "Libertacja pogorzelca Wojciecha Troyczaka / Dekret Wawrzyńca Jazdzyka vs macocha",
        "opis_sprawy": (
            "1) Libertacja od podatków miejskich (z wyjątkiem czynszu, osepów i podatków Rzeczypospolitej) na 60 niedziel dla nowo budującego się pogorzelca Uczciwego Wojciecha Troyczaka, który zaczął się budować po zniszczeniu przez ogień. "
            "2) Sprawa Uczciwego Wawrzyńca Jazdzyka (syna nieboszczyka Jana Jazdzyka z pierwszego małżeństwa) przeciw macosze (której ojciec zapisał testamentem majątek i trojgu dzieciom z drugiego małżeństwa) o zasługi żniwne i pamiątkę po ojcu: nakaz wypłaty 15 zł przed św. Marcinem za roboty żniwne (ciąg dalszy na pag. 218v)."
        ),
        "kwoty_i_podatki": "60 niedziel libertacji; 15 zł (dla Wawrzyńca Jazdzyka)",
        "transkrypcja": (
            "218\n"
            "Według zwyczaiu dawnego iako bywało iż nowobudujący się żądaią od Urzędu Oboynego Kraśnickiego libertacyi od podatków potocznych y do skarbu należących powinności krom innych iako to czynszu y osypu od których Urząd uwolnić nie może także y od podatków Rzeczypospolitey. Zaczem na instancyą Uczciwego Woyciecha Troyczaka będącego przez ogień zruinowanego któren się budować zaczął temuż pomienionemu Urząd daie libertacyą do sześciudziesiąt niedziel...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między żalącym się przed Urzędem Oboynym Wawrzyńcem Jazdzykiem synem nieboszczyka Jana Jazdzyka pierwszego małżeństwa spłodzonym który nie będąc przy śmierci oyca swego nieboszczyka onemuż testamentem nic nie zapisał, albo cokolwiek było tak w ruchomych rzeczach iako też y w nieruchomych to wszystko zapisał żonie powtórnego małżeństwa y dzieciom troygu z tąż żoną powtórną spłodzonym... Urząd... nakazuie macosze iego ażeby mu teraz za iego robotę żniwną... złotych piętnaście przed Świętym Marcinem dała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "446",
        "pagina": "pag. 218v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wawrzyniec Jazdzyk (aktor); Macocha Wawrzyńca Jazdzyka (pozwana); "
            "Jakub Bielecki (Uczciwy, aktor); Sebastian Kozak (Uczciwy, pozwany); Dziewczyna Sebastiana Kozaka; "
            "Leybuś Ayzykowicz (Niewierny, aktor); Stanisław Wójcik (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie dekretu Jazdzyka / Dekrety: Bielecki vs Kozak, Leybuś Ayzykowicz vs Wójcik",
        "opis_sprawy": (
            "1) Dokończenie dekretu Wawrzyńca Jazdzyka vs macocha (po śmierci macochy ma nastąpić równy dział między dziećmi). "
            "2) Feria Sexta post Festum SS. Simonis et Judae [30 X] 1744: Dekret Uczciwego Jakuba Bieleckiego przeciw Uczciwemu Sebastianowi Kozakowi o okaliczenie cielęcia przez dziewczynę pozwanego sierpem w życie (otaksowane przez dwóch sąsiadów na 8 zł — pozwany ma oddać 8 zł i zatrzymać cielę, natomiast skarga o zjedzenie owsa oddalona z braku świadków). "
            "3) Początek dekretu Niewiernego Leybusia Ayzykowicza przeciw Uczciwemu Stanisławowi Wójcikowi o 27 zł ze skryptu (po odliczeniu 14 zł i 6 zł za korzec jęczmienia)."
        ),
        "kwoty_i_podatki": "8 zł (za cielę); 27 zł (dług ze skryptu, po odliczeniu 14 zł i 6 zł)",
        "transkrypcja": (
            "218v\n"
            "pretensyi względem statków rolnych y domowych także y w bydlętach... nakazuie że macocha powinna będzie równy podział między dziećmi uczynić.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctorum Simonis et Judae Apostolorum pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Bieleckim Aktorem a Pozwanym Uczciwym Sebastyanem Kozakiem oto ratione okaliczenia cielęcia aktorowego któremu dziewczyna pozwanego sierpem żyłę przecięła w owsie... otaxowali to cielę złotych ośm. Sąd... nakazuie pozwanemu ażeby według taxy sąsiedzkiey oddał aktorowi złotych ośm w niedzielę blisko przyszłą a to cielę za swe własne ażeby sobie trzymał...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Stanisławem Wóycikiem oto ratione złotych 27 na które pozwany dał kartę... oddał pozwany aktorowi zł 14 został się był ieszcze winien zł 6, item tenże pozwany dał aktorowi ięczmienia korzec za który sobie rachuie pozwany zł 6..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "447",
        "pagina": "pag. 219",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (aktor); Stanisław Wójcik (pozwany); "
            "Augustyn Jazdzyk (Uczciwy, aktor); Wawrzyniec Pefsoniak (Uczciwy, pozwany); Pan Cechmistrz; "
            "Stanisław Kilianek (Uczciwy, protestant); Małżonka Stanisława Kilianka (obdukcja)"
        ),
        "kategoria": "Dekret Leybusia vs Wójcik / Dekret o żupan i pas terminatora / Obdukcja żony Kilianka",
        "opis_sprawy": (
            "1) Dokończenie dekretu Leybusia Ayzykowicza vs Stanisław Wójcik (nakaz zapłaty 13 zł po św. Marcinie i zwrotu karty). "
            "2) Dekret Uczciwego Augustyna Jazdzyka przeciw Uczciwemu Wawrzyńcowi Pefsoniakowi o wydanie żupana i pasa (aktor terminował u pozwanego przez półtora roku z trzech lat zapisanych, uciekł i ojciec miał dać 3 tynfy, a pozwany żądał 15 zł kosztów fur i cechu; sąd nakazuje aktorowi zapłacić 15 zł pozwanemu, a do tego czasu żupan i pas mają pozostać w depozycie u Pana Cechmistrza). "
            "3) Feria Tertia post Diem Commemorationis Fidelium Defunctorum [3 XI] 1744: Początek protestacji i obdukcji Uczciwego Stanisława Kilianka z małżonką pobitą w oczy, nos i twarz."
        ),
        "kwoty_i_podatki": "13 zł (dług Wójcika); 15 zł (koszta terminu); 3 tynfy; 7 zł (koszta zapisu)",
        "transkrypcja": (
            "219\n"
            "na teyże karcie maią sprzeczkę o złotych 4 które odłożyli do rozsądku Urzędnego. Sąd... nakazuie pozwanemu ażeby dał aktorowi y ze sprzecznym długiem złotych 13 po iarmarku nazaiutrz po Świętym Marcinie a po odebranych zł 13 nie ma iuż mieć żadney pretensyi aktor do pozwanego y powinien mu będzie lygę oddać y kartę podrzeć.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Jazdzykiem Aktorem a Pozwanym Uczciwym Wawrzyńcem Pefsoniakiem oto ratione nie wydania w cechu aktorowi żupana y pasa którego... zapisany aktor do rzemiosła na trzy lata... tenże aktor terminuiąc przez półtora lata swywolnie uszedł wziąwszy pozwanemu żupan y pas... Sąd... nakazuie ażeby aktor pozwanemu dał za wszystkie iego pretensye złotych 15 które złotych 15 oddawszy nie ma aktorowi żałować pozwany... y ten zabór oddać któren zabór ma być dotąd u Pana Cechmistrza poko aktor nie uczyni satisfakcyi pozwanemu w tych zł 15.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Diem Commemorationis Fidelium Defunctorum pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Kilianek y z małżonką solennie z wielkim żalem protestowali y obdukcyą uczynili która razy takowe pokazała: oczy popodbijane y krwią zaszłe, nos z skóry zbity napuchły siny y krwią zaszły..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "448",
        "pagina": "pag. 219v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (protestant); Małżonka Stanisława Kilianka (obdukcja); Sebastianowa Kozakowa (Uczciwa, obwiniona); "
            "Zofia Jayczykówna (Uczciwa, aktorka); Jędrzej Pasierb (Uczciwy, pozwany); Ojciec Jędrzeja Pasierba (nieboszczyk); "
            "Michał Pefsoniak (Sławetny, dłużnik); WJMć Pan Wybranowski (wierzyciel); Adam Pefsoniak (Sławetny, poręczyciel); Józef Godowski (Sławetny, poręczyciel); "
            "Stanisław Kilianek (aktor); Małżonka Stanisława Kilianka (aktorka); Sebastian Kozak (Uczciwy, pozwany); Małżonka Sebastiana Kozaka (pozwana)"
        ),
        "kategoria": "Dokończenie obdukcji / Dekret o zasługi żniwne / Poręka za Michała Pefsoniaka / Dylacja",
        "opis_sprawy": (
            "1) Dokończenie protestacji Stanisława Kilianka (małżonka pobita nahajką na gospodzie trzebickiej przez Uczciwą Sebastianową Kozakową i zelżona). "
            "2) Feria Quarta post Festum Omnium Sanctorum [4 XI] 1744: Dekret Uczciwej Zofii Jayczykówny przeciw Uczciwemu Jędrzejowi Pasierbowi o zasługi za 12 niedziel roboty u nieboszczyka ojca pozwanego (nakaz wypłaty 8 zł na przyszłą niedzielę). "
            "3) Feria Sexta post Festum Omnium Sanctorum [6 XI] 1744: Rękojmia Sławetnych Adama Pefsoniaka i Józefa Godowskiego za Sławetnego Michała Pefsoniaka osadzonego w więzieniu za dług skór do wyprawy dla WJM Pana Wybranowskiego (podpisy krzyżami: Adam Pefsoniak +, Józef Godowski +). "
            "4) Dylacja do piątku w sprawie Uczciwego Stanisława Kilianka z małżonką przeciw Uczciwemu Sebastianowi Kozakowi z małżonką o pobicie."
        ),
        "kwoty_i_podatki": "8 zł (zasługi żniwne Zofii Jayczykówny)",
        "transkrypcja": (
            "219v\n"
            "...y wszystka twarz napuchła y nahayką razów trzy uderzona któremu pobiciu daie winę Uczciwey Sebastyanowey Kozakowey która obduktantce razy pozadawała na gospodzie trzebickiey y słowami publicznemi zniewalała...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Omnium Sanctorum pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwą Zofią Jayczykówną Aktorką a Pozwanym Jędrzeiem Pasierbem oto ratione zasługi aktorki za którą zabiła się przed Sądem naszym iż przez lato robiła przy oycu pozwanego przez niedziel 12... nakazuie Sąd aby dał pozwany aktorce złotych ośm w niedzielę przyszłą y koszta prawne.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Omnium Sanctorum proxima Anno Dni 1744.\n"
            "Będąc w więzieniu mieyskim Sławetny Michał Pefsoniak o dług WJMci Pana Wybranowskiego któremu dane były do wyprawy skóry... ręczyli Sławetni Adam Pefsoniak y Józef Godowski iako te skóry wszystkie które mu dano do wyprawy ma wyprawić y oddać na niedzielę pierwszą po Świętym Marcinie... położyli Adam Pefsoniak +, Józef Godowski +.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem y małżonką iego aktorami a pozwanemi Uczciwym Sebastyanem Kozakiem y małżonką iego oto ratione pobicia aktorki... Sąd daie dyllacyą do piątku przyszłego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "449",
        "pagina": "pag. 220",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jakub Troyczak (Uczciwy, skazany zaocznie); Leybuś Ayzykowicz (Niewierny, aktor); "
            "Jędrzej Piasecki (Sławetny, Cechmistrz kunsztu szewskiego miasta Janowa, manifestant); "
            "Jakub Żyć (Uczciwy, mieszczanin janowski, manifestant); Sebastian Graboś (Uczciwy, mieszczanin janowski, manifestant); "
            "Wojciech Brożek (Uczciwy, mieszczanin janowski, manifestant); Kazimierz Wszelaki (Uczciwy, mieszczanin janowski, manifestant); "
            "Jakub Lazarz (Pracowity, ze wsi Wyżnicy, obwiniony); Stanisław Lazarz (Pracowity, ze wsi Wyżnicy, obwiniony)"
        ),
        "kategoria": "Dekret zaoczny na Jakuba Troyczaka / Wielka manifestacja szewców janowskich o napad w Wyżnicy",
        "opis_sprawy": (
            "1) Skazanie zaocznie (contumax) Uczciwego Jakuba Troyczaka na 2 grzywny i więzienie za niestawiennictwo do słuchania przysięgi Niewiernego Leybusia Ayzykowicza na 9 zł. "
            "2) Feria Quinta post Festum S. Martini [12 XI] 1744: Manifestacja i obdukcja pięciu mieszczan i szewców z miasta Janowa — Sławetnego Jędrzeja Piaseckiego cechmistrza oraz Uczciwych Jakuba Życia, Sebastiana Grabosia, Wojciecha Brożka i Kazimierza Wszelakiego — przeciw pracowitym Jakubowi i Stanisławowi Lazarzom ze wsi Wyżnicy o napad z pałkami, ciężkie pobicie i rabunek pieniędzy, butów, czapki, pasa, żupana i 2 wozów (ciąg dalszy na pag. 220v)."
        ),
        "kwoty_i_podatki": "2 grzywny (zaoczne) + 9 zł; zrabowane buty, żupan, czapka, pas i pieniądze",
        "transkrypcja": (
            "220\n"
            "Sub eodem Actu\n"
            "Będąc Uczciwy Jakub Troyczak dekretem osądzony ażeby był stanął w piątek do słuchania przysięgi Leybusia Ayzykowicza... na termin nie stanął contumax... 2 grzywny... y więzienie...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sancti Martini Episcopi proxima Anno Dni 1744.\n"
            "Przed tymże Urzędem y aktami wóytowskiemi y ławniczemi kraśnickiemi personaliter stanąwszy Sławetny Jędrzey Piasecki Cechmistrz kunsztu szewskiego miasta Janowa, Uczciwy Jakub Żyć, Uczciwy Sebastyan Graboś, Uczciwy Woyciech Brożek, Uczciwy Kazimierz Wszelaki mieszczanie ianowscy solennie z wielkim żalem manifestowali się przeciw pracowitym Jakubowi y Stanisławowi Lazarzom ze wsi Wyżnicy którzy zapomniawszy boiaźni Bożey y miłości bliźniego manifestantów bez dania okazyi... pałkami stłukli y poranili... W tymże pomienionym manifestantom w tym tumulcie pozabierano: naprzód Jędrzeiowi Piaseckiemu wzięto par butów dwie y pieniędzy za par butów 9... Jakubowi Życiowi czapkę y pas y z butów wyrwać chcieli temuż wzięto z woza par butów sześć, Woyciechowi Brożkowi wzięto par butów sześć..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "450",
        "pagina": "pag. 220v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Sebastian Graboś (poszkodowany); Kazimierz Wszelaki (poszkodowany); "
            "Paweł Kowalus (Pracowity, mieszczanin z miasta Modliborzyc, manifestant); Agnieszka Kowalusówna (córka Pawła, pobita); "
            "Jakub Lazarz (ze wsi Wyżnicy, obwiniony); Stanisław Lazarz (ze wsi Wyżnicy, obwiniony); "
            "Kazimierzowa Plitankowiczowa (Uczciwa, protestantka); Jakub Bielecki (Uczciwy, pozwany); Małżonka Jakuba Bieleckiego (pozwana); "
            "Jakub Bielecki (protestant); Kazimierzowa Pilaszkiewiczowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Dokończenie manifestacji o napad w Wyżnicy / Manifestacja Pawła Kowalusa / Protestacje sąsiedzkie",
        "opis_sprawy": (
            "1) Dokończenie rabunku na szewcach janowskich (Sebastianowi Grabosiowi 2 pary butów za 3 zł 15 gr i płachtę, Kazimierzowi Wszelakiemu 3 pary butów). "
            "2) Manifestacja pracowitego Pawła Kowalusa mieszczanina z miasta Modliborzyc z córką Agnieszką przeciw Jakubowi i Stanisławowi Lazarzom z Wyżnicy, którzy napadli na nich pod gospodą po pobiciu szewców janowskich, zranili córkę w głowę i zrabowali zapaskę i obrus. "
            "3) Protestacja Uczciwej Kazimierzowej Plitankowiczowej przeciw Uczciwemu Jakubowi Bieleckiemu i jego żonie o pobicie i odkąszenie kciuka zębami przez żonę. "
            "4) Protestacja Uczciwego Jakuba Bieleckiego z małżonką przeciw Uczciwej Kazimierzowej Pilaszkiewiczowej o pobicie w twarz aż do krwi."
        ),
        "kwoty_i_podatki": "3 zł 15 gr (buty Grabosia) + płachta; 3 pary butów Wszelakiego",
        "transkrypcja": (
            "220v\n"
            "Sebastyanowi Grabosiowi wzięto par butów dwie za zł 3 y groszy piętnaście y płachtę, Kazimierzowi Wszelakiemu wzięto butów trzy iako nam się ta szkoda stała...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem y aktami wóytowskiemi przysięgłemi kraśnickiemi osobiście stanąwszy Paweł Kowalus mieszczanin z miasta Modliborzyc z Agnieszką córką swoią z wielkim żalem manifestowali się przeciw pracowitym Jakubowi y Stanisławowi Lazarzom z Wyżnicy którzy uczyniwszy wielką bitwę zmówiwszy się z chłopami y uczynili wielki tumult y bili szewców ianowskich... idąc do gospody... dogoniwszy y pałkami stłukli manifestantowi głowę do krwi przecięli... pomieniona Agnieszka iako na oycu się położyła... głowę do krwi pałką przecięli po plecach po rękach stłukli... y zdarli z niey dwie płachty obrusik y zapaskę.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Kazimierzowa Plitankowiczowa z wielkim żalem protestowała się przeciw Uczciwemu Jakubowi Bieleckiemu y małżonce iego którzy... kuczem na rogu głowy uczynili guz, małżonka zaś tego protestanta rękę... dwa razy aż krew z nosa ciecia y zębami... skórek odkąsiła.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jakub Bielecki z małżonką swoią protestowali się przeciw Uczciwey Kazimierzowey Pilaszkiewiczowey iż małżonkę iego w twarz biła aż pokrwawiła..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part17 + records_part18
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part18.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
