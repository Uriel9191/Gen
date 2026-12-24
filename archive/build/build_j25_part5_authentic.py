# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part4.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

assert len(data) == 100, f"Oczekiwano 100 skanów w part4, jest {len(data)}"

swa_url = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

part5_records = [
    {
        "nr_skanu": 101,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 46r (pag. 46)",
        "data_rok": "1689",
        "data_szczegolowa": "18 XI 1689",
        "kategoria": "Spory cywilne i szkody",
        "osoby_i_podmioty": "Jan Knotek, Jan Kłoda, Tomasz Jagiełek, Jan Tkaczyk, Stanisław Bakalarczyk, Jan Baranowicz, Wojciech Jarząbek, Maryna Skarbniczka [Skarbnikowa?], Anna Drągowa",
        "kwoty_podatki": "10 zł 15 gr (ze skanu #100)",
        "opis_pozycji": "1) Zakończenie wyroku ze skanu #100 (wypłata 10 zł 15 gr). 2) Sprawa Jana Knotka przeciw Janowi Kłodzie i Tomaszowi Jagiełkowi o spasienie kopy siana. 3) Sprawa Jana Tkaczyka przeciw Stanisławowi Bakalarczykowi o szkodę. 4) Sprawa Jana Baranowicza przeciw Wojciechowi Jarząbkowi o spasienie siana (dylacja). 5) Sprawa Maryny Skarbniczki [Skarbnikowej?] przeciw Annie Drągowej o zniewagę słowną.",
        "transkrypcja": """...iako nie pozwany zapina ł 5/10 wyjdzie y która powinna mu pozwany oddać złotych 10 groszy 15... co się w skarb tego zakonne dobra albo i w co mu drugiego zachować a nie prawo sarkować.

Inter H. Joannem Knotek et H. H. Joannem Kłoda ac Thomam Jagiełek Citt.
W sprawie o spasienie kopy siana przez bydło pozwanych... Sąd nakazuje według taksy sąsiedzkiej szkodę powetować i restytucję uczynić.

Inter H. Joannem Tkaczyk et H. Stanislaum Bakalarczyk Citt.
W sprawie o szkodę i żądanie szkody... Sąd odsyła sprawę na termin bliższy.

Inter Fam. Joannem Baranowicz et H. Albertum Jarząbek
W sprawie o spasienie siana... Sąd daje dylację na świadectwo do poniedziałku bliskiego.

Inter H. Marinnam Skarbniczka [Skarbnikowa?] et H. Annam Drągowa
W sprawie o zniewagę słowną i świadectwa... odłożone do terminu bliskiego.""",
        "uwagi": "Na marginesie lewym notatki sumaryczne do wpisów.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 102,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 46v",
        "data_rok": "1689",
        "data_szczegolowa": "18 XI 1689",
        "kategoria": "Sprawy kryminalne i remissy",
        "osoby_i_podmioty": "Maciej Łyspiak [Łyspik?], Tomasz Bębik, Wawrzyniec Łukaszów [Łukasik?], Stanisław Derak, Jan Sado, Jan Knotek, Jan Serminek [Serwinek?] z Wilkołaza, Stanisław Latas z Wilkołaza, Maciej Sawarz, Jakub Serwinek, Stanisław Serwinek, Jan Karabał [Karaban?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Odroczenie sprawy Macieja Łyspiaka przeciw Tomaszowi Bębikowi. 2) Sprawa Wawrzyńca Łukaszowa przeciw Stanisławowi Derakowi. 3) Kontumacja Jana Sado z instancji Jana Knotka. 4) Diligentia (relacja pilności) pracowitego Jana Serminka [Serwinka?] ze wsi Wilkołaza: stawienie się do wykonania przysięgi w sprawie przeciw Stanisławowi Latasowi w obecności świadków z Wilkołaza.",
        "transkrypcja": """Inter H. Matthiam Łyspiak [Łyspik?] nec non H. Joannem ... et Thomam Bębik
W sprawie zniewagi... odłożone do niedzieli bliskiej.

Inter H. Laurentium Łukaszów [Łukasik?] et H. Stanislaum Derak Cit.
W sprawie o szkodę... Sąd nakazuje stawić się na terminie bliskim.

H. Joannes Sado ex instantia H. Joannis Knotek Contumax
Pozwany nie stawił się na terminie i został skazany zaocznie (condemnatus).

Diligentia Laboriosi Joannis Serminek [Serwinek?] de Wilkołaz
Oblicznie przed Urzędem... Jan Serminek [Serwinek?] parobek ze wsi Wilkołaza opowiedział przeciwko Pracowitemu Stanisławowi Latasowi z Wilkołaza, iż gotów był wykonać jurament w obecności pracowitych Macieja Sawarza, Jakuba Serwinka, Stanisława Serwinka, Jana Karabała [Karaban?] i innych ludzi z Wilkołaza; ponieważ Stanisław Latas nie stawił się do wysłuchania juramentu i poszedł do domu swego, Jan Serminek czyni relację pilności.""",
        "uwagi": "Kontynuacja głośnej sprawy wilkołaskiej ze skanu #98.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 103,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 47r (pag. 47)",
        "data_rok": "1689",
        "data_szczegolowa": "23 XI – 28 XI 1689",
        "kategoria": "Długi, przysięgi i spory",
        "osoby_i_podmioty": "Jan Serminek [Serwinek?], Jakub Wardęga, Jan Oksiowski [Okszewski?], Stanisław Bakalarczyk, Jan Tkaczyk, Beata Nowaczka",
        "kwoty_podatki": "4 zł, 8 gr",
        "opis_pozycji": "1) Dokończenie relacji pilności Jana Serminka. 2) Sesja 23 XI 1689 r. (środa przed św. Katarzyną): sprawa Jakuba Wardęgi przeciw Janowi Oksiowskiemu o 4 zł długu (nakaz przysięgi) oraz sprawa Stanisława Bakalarczyka przeciw Janowi Tkaczykowi o zginioną świnię (wzmiankowana Beata Nowaczka). 3) Sesja 28 XI 1689 r. (poniedziałek po św. Katarzynie): wykonanie przysięgi przez Jakuba Wardęgę na 4 zł i 8 gr kosztów.",
        "transkrypcja": """...manifestum facit...
Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta ante Festum Sanctae Catharinae Virginis et Martyris [23 XI] Anno 1689.
Inter H. Jacobum Wardęga et H. Joannem Oksiowski [Okszewski?] Cit.
Skarży się aktor na pozwanego, że mu został dłużen fl. 4... Sąd nakazuje przysięgę na terminie bliskim.

Inter H. Stanislaum Bakalarczyk et H. Joannem Tkaczyk Cit.
Skarży się aktor na pozwanego, iż mu świnia zginęła od lat dwie... wzmianka o sąsiadach i Beacie Nowaczce; odłożone do terminu bliskiego.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Secunda post Festum S. Catharinae Virginis et Martyris [28 XI] 1689.
Inter H. Jacobum Wardęga Actor. et H. Joannem Oksiowski [Okszewski?] Citt.
Wykonanie juramentu przez aktora Jakuba Wardęgę przed sądem na fl. 4 oraz gr 8 kosztów sądowych.""",
        "uwagi": "Dwie sesje sądowe na jednej karcie (23 XI i 28 XI 1689).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 104,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 47v",
        "data_rok": "1689",
        "data_szczegolowa": "28 XI 1689",
        "kategoria": "Zeznania świadków i spory",
        "osoby_i_podmioty": "Jan Knotek, Jan Kłoda, Tomasz Jagiełek, Jan Tkaczyk, Stanisław Bakalarczyk, Szymon Urząd [Urzędzik?], Madejczyk, Paweł Nowaczek, Jan Jasionek, Dąbcowa, Katarzyna Sławnikowa [Słomnikowa?], Joachym (Żyd), Tomasz Starobrat",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Odroczenie sprawy Jana Knotka z Janem Kłodą i Tomaszem Jagiełkiem. 2) Zeznania świadków na instancję Jana Tkaczyka w sprawie o świnię (Szymon Urząd o psie Madejczyka oraz Paweł Nowaczek). 3) Sprawa Jana Jasionka przeciw Dąbcowej. 4) Sprawa Katarzyny Sławnikowej przeciw Janowi Jasionkowi. 5) Sprawa Żyda Joachyma przeciw Tomaszowi Starobratowi.",
        "transkrypcja": """Inter H. Joannem Knotek et H. Joannem Kłoda ac Thomam Jagiełek
Na terminie dzisiejszym do wykonania juramentu aktora... odłożone do terminu bliskiego.

Testimonium ex parte Tkaczyka
H. Simon Urząd [Urzędzik?] sub juramento recognovit: iż w sobotę wieczór świnia przyszła do domu jego i tam pies Madejczyka pogryzł ją...
H. Paulus Nowaczek sub conscientia recognovit w tejże sprawie o świni Tkaczyka i Bakalarczyka...

Inter H. Joannem Jasionek et H. Dąbcowa
Skarga aktora o obmowę i zniewagę... odłożone na termin bliski.

Inter H. Catharinam Sławnikowa [Słomnikowa?] et H. Joannem Jasionek
W sprawie o obmowę i pobicie... odłożone na termin bliski.

Inter Infidelem Joachym Hebraeum et H. Thomam Starobrat Citt.
Skarga aktora Żyda Joachyma przeciw Tomaszowi Starobratowi o dług i rzecz zaginioną...""",
        "uwagi": "Rozpoczęcie serii zeznań w sporze Tkaczyka z Bakalarczykiem o świnię.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 105,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 48r (pag. 48)",
        "data_rok": "1689",
        "data_szczegolowa": "30 XI – 2 XII 1689",
        "kategoria": "Obdukcje i procesy",
        "osoby_i_podmioty": "Bartłomiej Wilczek (młynarz z Głębocznicy), Józef Wilczek (małoletni), Adam Soból (ławnik), Jan Tkaczyk, Stanisław Bakalarczyk, Joachym (Żyd), Tomasz Starobrat",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie wpisu ze skanu #104. 2) Sesja 30 XI 1689 r. (św. Andrzeja): obdukcja ran małoletniego Józefa Wilczka, syna pracowitego Bartłomieja Wilczka młynarza z Głębocznicy, dokonana przez ławnika Adama Sobola. 3) Sesja 2 XII 1689 r. (piątek po św. Andrzeju): odroczenie sprawy Jana Tkaczyka ze Stanisławem Bakalarczykiem oraz wyrok zaoczny w sprawie Żyda Joachyma przeciw Tomaszowi Starobratowi.",
        "transkrypcja": """...przyczyna z Wardęgą... odłożone na termin bliski.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quinta in Festo S. Andreae Apostoli [30 XI] 1689. Obductio Wilczek.
Pracowity Bartłomiej Wilczek Młynarz z Głębocznicy zadał do Urzędu niniejszego aby rany syna jego Józefa Małoletniego widziane oglądane i zapisane były; na którego affektacyą z ramienia Urzędu deputowani byli ławnik przysięgły Adam Soból i pisarz; widzieli na lewej stronie głowy nad uchem ranę przebitą krwawą, na plecach i do boku tłuczone...

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Sexta post Festum S. Andreae Apostoli [2 XII] Anno 1689.
Inter H. Joannem Tkaczyk et H. Stanislaum Bakalarczyk Citt.
W sprawie między aktorem a pozwanym o świnię... odłożone do poniedziałku bliskiego.

Inter Infidelem Joachym Judaeum Actorem et Thomam Starobrat Cit.
Na terminie dzisiejszym... sąd nakazuje pozwanemu oddać rzecz zatrzymaną i zadośćuczynić aktorowi.""",
        "uwagi": "Obdukcja młynarza z Głębocznicy potwierdza zasięg jurysdykcji sądu na pobliskie młyny i wsie.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 106,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 48v",
        "data_rok": "1689",
        "data_szczegolowa": "2 XII – 5 XII 1689",
        "kategoria": "Długi, szpitale i remissy",
        "osoby_i_podmioty": "Jan Szymanowczyk, Jan Grott [Grot], Pławikowa, Jan Jasionek, Prowizorowie Szpitala Św. Ducha, Stefan Mroźny [Mrocha?], Stanisław Mroźny [Mrocha?], Stanisław Latas z Wilkołaza, Jan Serminek [Serwinek?] z Wilkołaza",
        "kwoty_podatki": "2 zł 10 gr, 15 zł, 3 zł 15 gr, 2 zł",
        "opis_pozycji": "1) Sprawa Jana Szymanowczyka przeciw Janowi Grottowi o 2 zł 10 gr. 2) Sprawa Pławikowej przeciw Janowi Jasionkowi i jego żonie. 3) Proces Prowizorów Szpitala Św. Ducha przeciw Stefanowi Mroźnemu [Mrocha?] i Stanisławowi Mroźnemu o zaległe czynsze szpitalne (15 zł, 3 zł 15 gr, 2 zł). 4) Sesja 5 XII 1689 r. (wigilia św. Mikołaja): ponowna relacja pilności Jana Serminka w sprawie przeciw Stanisławowi Latasowi z Wilkołaza.",
        "transkrypcja": """Inter H. Joannem Szymanowczyk et H. Joannem Grott [Grot]
Skarży się aktor na pozwanego o fl. 2 gr 10... odłożone do świadectwa.

Inter Pławikowa et H. Joannem Jasionek et Consortem eius
Skarży się aktorka na pozwanego... iż dokumenta nie ma...

Inter Provisores S. Spiritus et H. Stephanum Mroźny [Mrocha?] et Consortem et H. Stanislaum Mroźny [Mrocha?]
W sprawie o zaległe prowizje na szpital Św. Ducha fl. 15, fl. 3 gr 15 od nieboszczyka Stanisława i fl. 2 od żony... Sąd nakazuje spłatę zaległości szpitalnych.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Secunda in Vigilia Festi S. Nicolai Episcopi [5 XII] 1689.
Inter Laboriosum Stanislaum Latas [Serminek?] et Laboriosum Joannem Serminek [Serwinek?] de Wilkołaz
Na terminie dzisiejszym do wykonania przysięgi stanął Jan Serminek przeciwko Stanisławowi Latasowi i opowiedział pilność.""",
        "uwagi": "Ważny wpis dotyczący prowizorów Szpitala Św. Ducha w Kraśniku.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 107,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 49r (pag. 49)",
        "data_rok": "1689",
        "data_szczegolowa": "5 XII 1689",
        "kategoria": "Zeznania świadków i wyroki",
        "osoby_i_podmioty": "Sebastian Żyto [Żyta], Jan Świętek, Łukasz Dudek, Jan Żyto, Maciej Lutyk [Luty?], Jakub Kmieć [Kmieciak?] (młodzian), Stanisław Bakalarczyk, Jan Tkaczyk",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zeznania świadków na instancję Sebastiana Żyty (Jan Świętek, Maciej Lutyk oraz młodzian Jakub Kmieć) w sprawie bójki przed chałupą Młynarza między Janem Żytą a Łukaszem Dudkiem. 2) Wyrok w sprawie Stanisława Bakalarczyka przeciw Janowi Tkaczykowi o świnię.",
        "transkrypcja": """Testimonium ex parte Sobestiani Żyta [Żyto]
H. Joannes Świętek ex instantia H. Lucae Dudek [Żyta] recognovit: w tej sprawie z Młynarzem a z żoną tamże... przyszedł Łukasz i uderzył go...
H. Matthaeus Lutyk [Luty?] de verbo ad verbum recognovit: nic nie wiem ani słyszałem.
H. Jacobus Kmieć [Kmieciak?] Młodzian recognovit: przed chałupą Młynarza hałas był i Jan Żyto syna Sebastiana Żyty uderzył...

Inter H. Stanislaum Bakalarczyk et H. Joannem Tkaczyk Citt.
W sprawie na terminie dzisiejszym o świnię... ponieważ Jan Tkaczyk złożył przysięgę i świadectwo, sąd rozstrzyga spór o świnię i koszty.""",
        "uwagi": "Zakończenie wielosesyjnego sporu o świnię między Bakalarczykiem a Tkaczykiem (zob. też #108).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 108,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 49v",
        "data_rok": "1689",
        "data_szczegolowa": "7 XII – 9 XII 1689",
        "kategoria": "Spory cywilne i kontumacje",
        "osoby_i_podmioty": "Szymon Sado, Tomasz Jaszek [Jaszczyk?], Jakub Młynarczyk, Bartłomiej Wilk, Józef Żaba, Jan Rycerz, Anna Kochanowa, Stanisław Bakalarczyk, Jan Tkaczyk",
        "kwoty_podatki": "15 gr",
        "opis_pozycji": "1) Sesja 7 XII 1689 r. (wigilia Niepokalanego Poczęcia NMP): zeznanie Jakuba Młynarczyka w sprawie Szymona Sado z Tomaszem Jaszkiem (wyrok na 15 gr kosztów), dylacja w sprawie Bartłomieja Wilka z Józefem Żabą oraz kontumacja Jana Rycerza z instancji Anny Kochanowej. 2) Sesja 9 XII 1689 r. (nazajutrz po Niepokalanym Poczęciu NMP): wykonanie przysięgi w sprawie Stanisława Bakalarczyka z Janem Tkaczykiem.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta in Vigilia Festi Immaculatae Conceptionis B.V. Mariae [7 XII] 1689.
Inter H. Simonem Sado et H. Thomam Jaszek [Jaszczyk?] Citt. Testimonium.
H. Jacobus Młynarczyk recognovit o szkodzie w ziarnie i snopach... Dekret: Sąd nakazuje Tomaszowi Jaszkowi oddać szkodę i groszy 15 kosztów.

Inter H. Bartholomaeum Wilk et H. Josephum Żaba
Dylacja do piątku bliskiego.

H. Joannes Rycerz ex instantia H. Annae Kochanowa Contumax
Z relacji przysięgłego sługi miejskiego pozwany nie stawił się i został skazany zaocznie (condemnatur).

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Sexta in Crastino Festi Immaculatae Conceptionis B.V. Mariae [9 XII] 1689.
Inter Stanislaum Bakalarczyk et Joannem Tkaczyk
Na terminie dzisiejszym do wykonania przysięgi stanął Jan Tkaczyk z bratem swoim...""",
        "uwagi": "Dwie sesje grudniowe z 7 i 9 XII 1689 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 109,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 50r (pag. 50)",
        "data_rok": "1689",
        "data_szczegolowa": "9 XII – 12 XII 1689",
        "kategoria": "Obdukcje i długi",
        "osoby_i_podmioty": "Anna Kochanowa, Jan Rycerz, Wojciech Nogaj, Paweł Słomkowski (ławnik), Sebastian Szynkarz [Świętek?]",
        "kwoty_podatki": "10 zł",
        "opis_pozycji": "1) Wyrok w sprawie Anny Kochanowej przeciw Janowi Rycerzowi o 10 zł. 2) Sesja 12 XII 1689 r. (poniedziałek po Niepokalanym Poczęciu NMP): wzajemne obdukcje ran pracowitego Wojciecha Nogaja oraz Sebastiana Szynkarza [Świętka?] przeprowadzone przy udziale ławnika Pawła Słomkowskiego.",
        "transkrypcja": """Inter H. Annam Kochanowa et H. Joannem Rycerz Citt.
Po otrzymanej kontumacji stanąwszy Jan Rycerz... Sąd nakazuje oddać Annie Kochanowej fl. 10 w ciągu trzech dni.

Obductio Vulnerum Nogay. Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Secunda post Festum Immaculatae Conceptionis B.V.M. [12 XII] Anno 1689.
Do Urzędu i Akt niniejszych oblicznie przyszedłszy pracowity Wojciech Nogaj żądał aby rany jego widziane oglądane i zapisane były; deputowani byli ławnik przysięgły Paweł Słomkowski i pisarz: na prawej stronie nosa zadrapanie, na lewej stronie twarzy, na prawej ręce palec średni spuchnięty i na głowie guz...

Obductio Vulnerum H. Sobestiani Szynkarz [Świętek?]
Do Urzędu oblicznie przyszedłszy Sebastian Szynkarz [Świętek?] okazał rany przez ławnika Pawła Słomkowskiego i pisarza oglądane na prawej stronie głowy krwawe i zadrapania...""",
        "uwagi": "Wzajemne obdukcje po bójce domowej między Wojciechem Nogajem a Sebastianem Szynkarzem.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 110,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 50v",
        "data_rok": "1689",
        "data_szczegolowa": "12 XII 1689",
        "kategoria": "Spory cywilne i zeznania",
        "osoby_i_podmioty": "Sebastian Szynkarz [Świętek?], Andrzej Tworek [Twardoszek?], Jan Knotek, Bartłomiej Wróbel [Witek?], Jan Żaba, Wojciech Żaba, Derakowa, Maciej Łatka, Sebastian Maślanek [Maślanka], Sebastian Szpilla [Szpilka], Mikołaj Żyto",
        "kwoty_podatki": "20 zł, 40 zł",
        "opis_pozycji": "1) Dokończenie obdukcji ze skanu #109. 2) Sprawa Andrzeja Tworka przeciw Janowi Knotkowi o obligację. 3) Sprawa Bartłomieja Wróbla i Jana Żaby przeciw Wojciechowi Żabie. 4) Sprawa Derakowej przeciw Maciejowi Łatce o czynsz i komorne (20 zł i 40 zł). 5) Relacja Sebastiana Maślanka na rzecz Sebastiana Szpilli o kłótni i bójce przy piwie i gorzałce w jego domu.",
        "transkrypcja": """...żeby mu raz te pieniądze...

Inter H. Andream Tworek [Twardoszek?] et H. Joannem Knotek Citt.
W sprawie o obligację... pozwany ma odpowiedzieć na terminie.

Inter H. Bartholomaeum Wróbel [Witek?] Joannem Żaba et H. Albertum Żaba Citt.
W sprawie między stronami... odłożone na bliższy termin.

Inter H. Derakowa et H. Matthiam Łatka Citt.
W sprawie o nieoddane pieniądze według umowy fl. 20 i fl. 40... Sąd nakazuje pozwanemu oddać fl. 40 na raty.

Relatio H. Sobestiani Maślanek [Maślanka] ex parte H. Sobestiani Szpilla [Szpilka]
H. Sobestianus Maślanek recognovit o zajściu w domu Sebastiana Szpilli, gdzie pili piwo i gorzałkę z Mikołajem Żytą, o kłótni i bójce przy stole...""",
        "uwagi": "Obszerna relacja obyczajowa z szynku Sebastiana Szpilli.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 111,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 51r (pag. 51)",
        "data_rok": "1689",
        "data_szczegolowa": "12 XII – 14 XII 1689",
        "kategoria": "Kontumacje i długi",
        "osoby_i_podmioty": "Wojciech Wilk, Sebastian Szynkarz [Świętek?], Stanisław Loreński [Lorek?], Drozdowa, Wojciech Nogaj, Sebastian Różycki [Szynkarz?], Maciej Biernatek, Jan Kowalczyk, Jakub Kopłowicz [Kapłowicz?] (Żyd), Wojciech Pabiańczyk [Babiańczyk?]",
        "kwoty_podatki": "2 zł 24 gr, 4 zł, 5 zł 10 gr",
        "opis_pozycji": "1) Kontumacja Wojciecha Wilka z instancji Sebastiana Szynkarza. 2) Kontumacja Stanisława Loreńskiego z instancji Drozdowej. 3) Sesja 14 XII 1689 r. (środa po św. Łucji): sprawa Wojciecha Nogaja przeciw Sebastianowi Różyckiemu [Szynkarzowi?] o pobicie, sprawa Macieja Biernatka przeciw Janowi Kowalczykowi o spadek/dług 2 zł 24 gr oraz sprawa Żyda Jakuba Kopłowicza przeciw Wojciechowi Pabiańczykowi o 4 zł pożyczki na żyto i 5 zł 10 gr.",
        "transkrypcja": """H. Albertus Wilk ex instantia Sobestiani Szynkarza [Świętek?] Contumax
Pozwany nie stawił się i został skazany zaocznie.

H. Stanislaus Lorenski [Lorek?] ex instantia H. Drozdowa Contumax
Pozwany nie stawił się i został skazany zaocznie.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Quarta in Crastino Festi Sanctae Luciae Virginis et Martyris [14 XII] 1689.
Inter H. Albertum Nogaj et H. Sobestianum Różycki? [Szynkarz?]
Skarży się aktor na pozwanego o pobicie na ulicy... Sąd nakazuje świadectwo na terminie bliskim.

Inter H. Matthiam Biernatek et H. Joannem Kowalczyk
W sprawie o przypadłe z sumy spadkowej fl. 2 gr 24... Sąd nakazuje pozwanemu oddać aktorowi dług.

Inter Infidelem Jacobum Kopłowicz [Kapłowicz?] et H. Albertum Pabiańczyk [Babiańczyk?]
Skarży się aktor Żyd Jakub Kopłowicz na pozwanego o pożyczone fl. 4 na pięć ćwierci żyta oraz fl. 5 gr 10... Sąd nakazuje oddać żyto lub pieniądze.""",
        "uwagi": "Kontynuacja konfliktu Wojciecha Nogaja oraz pożyczka żyta u Żyda Jakuba Kopłowicza.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 112,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 51v",
        "data_rok": "1689",
        "data_szczegolowa": "14 XII 1689",
        "kategoria": "Długi i prawo miejskie",
        "osoby_i_podmioty": "Sebastian Łopatka (syn), Stefan Łopatka (ojciec, zm.), Wojciech Zasa [Zając?]",
        "kwoty_podatki": "120 zł, 110 zł",
        "opis_pozycji": "Wielki proces o dawny dług 120 zł (110 zł) między Sebastianem Łopatką (sukcesorem śp. Stefana Łopatki) a Wojciechem Zasą [Zającem?], z rozprawą prawną nad zarzutem przedawnienia (praescriptio) według prawa miejskiego magdeburskiego.",
        "transkrypcja": """Inter H. Sobestianum Łopatka Filium et H. Stephani Łopatka et H. Albertum Zasa [Zając?].
W sprawie między aktorem Sebastianem Łopatką o dług dawny złotych 120, zapisany niegdyś w księgach ławniczych...
Rozprawa prawna: Sąd przesłuchawszy obie strony zważywszy tak długie milczenie i zarzut przedawnienia (praescriptio) z dawna, powołując się na artykuły prawa magdeburskiego o dawności ziemskiej i miejskiej oraz sumę fl. 110...""",
        "uwagi": "Unikatowy przykład cytowania zasad przedawnienia prawa magdeburskiego w księdze wójtowskiej.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 113,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 52r (pag. 53)",
        "data_rok": "1689",
        "data_szczegolowa": "14 XII – 16 XII 1689",
        "kategoria": "Wyroki i spory cywilne",
        "osoby_i_podmioty": "Sebastian Łopatka, Wojciech Zasa [Zając?], Sebastian Maćkowczyk, Jan Jasionek, Zuzanna Dąbcowa, Jakub (syn Dąbcowej), Szymon Madejczyk, Jan Tkaczyk, Wojciech (syn Tkaczyka)",
        "kwoty_podatki": "110 zł / 120 zł",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie Łopatki przeciw Zasie (wzmianka o Sebastianie Maćkowczyku). 2) Sprawa Jana Jasionka przeciw Zuzannie Dąbcowej i jej synowi Jakubowi o pobicie i szkodę. 3) Sesja 16 XII 1689 r. (piątek po św. Łucji): niewypełniony nagłówek sprawy Szymona Madejczyka przeciw Janowi Tkaczykowi i jego synowi Wojciechowi.",
        "transkrypcja": """...umarł pozwany... nieopodal... Sebastian Maćkowczyk... Wojciech Zasa... dekret jest zapisany i do akt przyjęty.

Inter H. Joannem Jasionek et H. Susannam Dąbcowa et Jacobum Filium eius
Skarży się aktor na pozwaną i jej syna o pobicie i szkodę... Sąd nakazuje stronom pokój i zadośćuczynienie.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Sexta post Festum S. Luciae Virginis et Martyris [16 XII] Anno 1689.
Inter H. Simonem Madejczyk et Joannem Tkaczyk et Albertum Filium eius
[reszta strony pod nagłówkiem pozostała pusta].""",
        "uwagi": "Błąd paginacji oryginalnej (po pag. 51v skok na pag. 53). Na dole nagłówek bez wpisu.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 114,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 52v (pag. 53b)",
        "data_rok": "1689",
        "data_szczegolowa": "1689 [1689 / 1690?]",
        "kategoria": "Cechy i jarmarki",
        "osoby_i_podmioty": "Cech szewski miasta Janowa, Marcin Łapilla [Szpilla?] (cechmistrz janowski), Paweł Srok [Sroka], Stanisław Błech [Błachy?] (cechmistrz kraśnicki), Wojciech Siennicki, Cech szewski miasta Kraśnika",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Manifestacja cechu szewskiego miasta Janowa (cechmistrz Marcin Łapilla) przeciw cechowi szewskiemu w Kraśniku (cechmistrzowie Paweł Srok i Stanisław Błech) o szykany i konfiskaty obuwia na jarmarkach kraśnickich. 2) Początek postępowania ugodowego (complanatio) między cechem janowskim (Wojciech Siennicki) a cechem kraśnickim (Stanisław Błech).",
        "transkrypcja": """Actum Crasnicij coram Officio Advocatali et Scabinali Feria Secunda post Trium Regum Anno 1689 [1689 / 1690?].
Manifestatio Contubernij Sutorum Civitatis Janoviensis
Sławetny Marcin Łapilla [Szpilla?] mieszczanin i cechmistrz cechu szewskiego miasta Janowa imieniem całego cechu swego manifestował się przeciwko sławetnym Pawłowi Srokowi [Sroka] i Stanisławowi Błechowi [Błachy?] cechmistrzom i całemu cechowi szewskiemu miasta Kraśnika, iż na jarmarkach w Kraśniku czynią im przeszkody, grabieże i aggravacje...

Inter Contubernium Sutorum Civitatis deff. F. Albertum Siennicki et magnum Cechmistrza Janoviensem nec non totius Contubernij et Hon. Stanislaum Błechi [Błech] Cechmistrza Civitatis Crasniciensis
W sprawie między sławetnym Wojciechem Siennickim imieniem cechu janowskiego a Stanisławem Błechem cechmistrzem i całym cechem szewskim kraśnickim o wolność sprzedaży na jarmarkach... strony przystąpiły do ugody (complanatio)...""",
        "uwagi": "W nagłówku pisarz wpisał 'post Trium Regum Anno 1689', choć przy podpisach ugody na skanie #115 widnieje rok 1689.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 115,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 53r (pag. 54)",
        "data_rok": "1689",
        "data_szczegolowa": "1689 [1689 / 1690?]",
        "kategoria": "Cechy i jarmarki",
        "osoby_i_podmioty": "Paweł Zamak, Wojciech Łoś, Wojciech Łapilla, Andrzej Szydłowski, Stanisław Grymuza, Paweł Słomkowski, Marcin Krzyżewski (starszy cechu kraśnickiego), Jan Szawiec [Szwiec], Marcin Słomka, Jan Grymuza (cechmistrz janowski)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Dokończenie i podpisanie uroczystej ugody (Complanatio) między cechem szewskim janowskim a cechem szewskim kraśnickim w sprawie wzajemnej wolności handlu obuwiem na jarmarkach w Kraśniku i w Janowie, z podpisami starszych cechowych obu miast.",
        "transkrypcja": """...i grzywny na sławetny cech kraśnicki...
Hinc in continenti coram eodem Officio... Paulus Zamak, Albertus Łoś, Albertus Łapilla, Andreas Szydłowski... Stanislaus Grymuza, Paulus Słomkowski...
Complanatio inter utrumque Contubernium Sutorum:
Bracia cechowi janowscy w mieście Kraśniku na jarmarkach kraśnickich mogą swobodnie obuwie przedawać bez żadnej przeszkody i grabieży, a nawzajem bracia cechowi kraśniccy w Janowie na jarmarku janowskim bez przeszkody...
Podpisy: 1689 Marcin Krzyżewski starszy cechu kraśnickiego, Jan Szawiec [Szwiec], Marcin Słomka, Jan Grymuza cechmistrz janowski, Paweł Słomkowski.""",
        "uwagi": "Kluczowy dokument dziejów rzemiosła i kontaktów handlowych Kraśnik–Janów Lubelski.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 116,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 54r (pag. 55)",
        "data_rok": "1690",
        "data_szczegolowa": "11 I 1690 (Feria Quarta post Trium Regum)",
        "kategoria": "Elekcja magistratu",
        "osoby_i_podmioty": "Dorota z Leszkowa Zamoyska (kasztelanowa kijowska), Stefan Zamoyski (zm. kasztelan kijowski), Stanisław Koszkowski [Roszkowski?] (komisarz), Jakub Michał Łobowski (administrator), Michał Wawrzykiewicz [Hawryłkiewicz?] (pisarz), Szymon Rosiński (rajca), Grzegorz Gucki (rajca), Paweł Słomkowski (rajca), Stanisław Grymuza (rajca), Walenty Florian Janaszkiewicz (wójt), Stanisław Solecki (ławnik), Stanisław Szyrkiewicz [Szwedzic?] (ławnik), Tomasz Łukomski [Jaskowicz?] (ławnik), Adam Potocki (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Uroczysta Elekcja Magistratu Miasta Kraśnika na rok 1690 (11 I 1690 r.) odbyta w domu rajcy Szymona Rosińskiego z ramienia kasztelanowej kijowskiej Doroty z Leszkowa Zamoyskiej przez komisarza Stanisława Koszkowskiego i administratora Jakuba Michała Łobowskiego. Wybrano rajców (Szymon Rosiński, Grzegorz Gucki, Paweł Słomkowski, Stanisław Grymuza), wójta (Walenty Florian Janaszkiewicz) oraz potwierdzono ławników (Stanisław Solecki, Stanisław Szyrkiewicz, Tomasz Łukomski, Adam Potocki).",
        "transkrypcja": """Novus Annus Domini 1690. Utinam feliciter inchoatur.
Et in primis Deo auspicate Electio Solennis et Laudabilis totius Magistratus Civilis Civitatis Crasniciensis Feria Quarta post Festum Sanctorum Trium Regum proxima [11 I 1690] In Domo Famati Simonis Rosiński Consulis Crasniciensis Celebrata.

Ex Brachio Illris et Magnificae Dorotheae de Leszkow olim Illris et Magnifici Stephani Zamoyski Castellani Kijoviensis Consortis derelictae Viduae Bonorum Crasniciensium Dominae Clementissimae et Admissis Generosus Stanislaus de Koszki Koszkowski [Roszkowski?] Commissarius ad hunc actum et Generosus Jacobus Michael Łobowski eorundem Bonorum Administrator et Michael Wawrzykiewicz [Hawryłkiewicz?] elegerunt et constituerunt pro hoc anno Duos Consules Residentes Famatos Simonem Rosiński et Gregorium Gucki. Ipsi ac Famatus Advocatus cum sua Sede Judiciaria ac tota Communitas Unanimi voce elegerunt et constituerunt Fam. Paulum Słomkowski, qui quidem tres Electi adsciverunt sibi Quartum Consulem, Scilicet Fam. Stanislaum Grymuza. Advocatus vero et Judex Ordinarius Ipse ac Famatus Dominus Valens Janaszkiewicz, qui a tot multis annis hoc Officium summa cum laude dexteritate et prudentia semper prosecutus est. Scabini Antiqui FF. Stanislaus Solecki, Stanislaus Szyrkiewicz [Szwedzic?], Thomas Łukomski [Jaskowicz?], Adamus Potocki confirmati sunt.""",
        "uwagi": "Otwarcie roku sądowego 1690 z pełnym składem magistratu kraśnickiego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 117,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 55r (pag. 56)",
        "data_rok": "1690",
        "data_szczegolowa": "18 I – 27 I 1690",
        "kategoria": "Spory cywilne i areszt",
        "osoby_i_podmioty": "Błażej Bzmielak [Czmielak?], Wojciech Bębik, Tomasz Bębik, Andrzej Danko [Danek], Jan Tkacz [Tkaczyk], Maciej Rymarczyk, Maciej Siwiec",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja 18 I 1690 r. (środa przed św. Fabianem i Sebastianem): sprawa Błażeja Bzmielaka przeciw Wojciechowi Bębikowi o pobicie oraz sprawa Tomasza Bębika przeciw Andrzejowi Dankowi o dawny dług. 2) Sesja 27 I 1690 r. (piątek po Nawróceniu św. Pawła): skarga Macieja Rymarczyka i uwięzienie Jana Tkacza za pobicie i krzywdę wyrządzoną na weselu Macieja Siwca.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta ante Festum SS. Fabiani et Sebastiani Martyrum [18 I] Anno 1690.
Inter H. Blasium Bzmielak [Czmielak?] Actorem et H. Albertum Bębik Cit.
Skarży się aktor na pozwanego o pobicie i obelgi... Sąd nakazuje dowód ze świadków.

Inter H. Thomam Bębik Actorem et H. Andream Danko [Danek] Citt.
W sprawie między aktorem a pozwanym o dawny dług... odłożone do niedzieli bliskiej.

Actum Crasnicij Feria Sexta post Festum Conversionis S. Pauli Apostoli [27 I] 1690.
H. Joannes Tkacz [Tkaczyk] ex instantia H. Matthiae Rymarczyk Incarceratus
Actor do pomienionego Rymarczyka o pobicie na weselu Macieja Siwca... pozwany Tkacz uwięziony w areszcie miejskim.""",
        "uwagi": "Początek wielowątkowej sprawy bójki na weselu Macieja Siwca (ciąg dalszy na #120–#123).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 118,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 55v (pag. 56v)",
        "data_rok": "1690",
        "data_szczegolowa": "27 I 1690",
        "kategoria": "Obdukcje",
        "osoby_i_podmioty": "Jan Mrokomier [Mrokomierza?], Tomasz Maślonka, Stanisław Solecki (ławnik), Stanisław Szyrkiewicz (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Obdukcja ran Jana Mrokomiera, mieszczanina kraśnickiego, pobitego przez Tomasza Maślonkę i jego pomocników, spisana przez ławników Stanisława Soleckiego i Stanisława Szyrkiewicza.",
        "transkrypcja": """Obductio Vulnerum H. Joannis Mrokomier [Mrokomierza?]
Do Urzędu i Akt niniejszych oblicznie przyszedłszy sławetny Jan Mrokomier mieszczanin kraśnicki żądał aby rany jego widziane oglądane i zapisane były; na którego żądanie z ramienia Urzędu i ławy deputowani byli ławnicy przysięgli Stanisław Solecki i Stanisław Szyrkiewicz; widzieli na prawej stronie głowy nad czołem dwie rany krwawe, na lewej stronie trzy rany, na lewej ręce ranę kłutą oraz sińce na plecach i nodze zadane przez Tomasza Maślonkę i jego pomocników.""",
        "uwagi": "Wzmianka o ławnikach nowo potwierdzonych na elekcji 1690 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 119,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 56r (pag. 57)",
        "data_rok": "1690",
        "data_szczegolowa": "I/II 1690",
        "kategoria": "Transakcje majątkowe",
        "osoby_i_podmioty": "Aleksander Mautenberk [Mautenberger?], Stanisław Solecki",
        "kwoty_podatki": "100 zł",
        "opis_pozycji": "Niewypełniony nagłówek transakcji sprzedaży ogrodu przez Aleksandra Mautenberka szlachetnemu/sławetnemu Stanisławowi Soleckiemu i jego małżonce za sumę 100 zł (reszta karty pusta).",
        "transkrypcja": """H. Alexander Mautenberk [Mautenberger?] Generoso Stanislao Solecki et Consorti eius Hortum vendit pro Summa florenorum 100.
[reszta karty pozostała niezapisana].""",
        "uwagi": "Częsty w księgach wójtowskich przypadek wpisania samego tytułu transakcji bez jej rozwinięcia.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 120,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 56v (pag. 57v)",
        "data_rok": "1690",
        "data_szczegolowa": "15 II 1690 (Feria Quarta post Invocavit)",
        "kategoria": "Zeznania świadków i bójki",
        "osoby_i_podmioty": "Jan Tkacz [Tkaczyk], Maciej Rymarczyk, Maciej Siwiec, Anna Hanfowiczowa [Stankowiczowa?], Wawrzyniec Hanfowicz, Michał Piotrowczyk, Paweł Madej, Szymon Nowak, Jakub Wójcik",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja 15 II 1690 r. (środa po niedzieli Invocavit): 1) Sprawa Jana Tkacza przeciw Maciejowi Rymarczykowi o bójkę na weselu Macieja Siwca. 2) Sprawa Anny Hanfowiczowej przeciw Michałowi Piotrowczykowi o zniewagę. 3) Zeznania świadków na instancję Jana Tkacza: Paweł Madej, Szymon Nowak i Jakub Wójcik o bójce na weselu młodego Siwca.",
        "transkrypcja": """Actum Crasnicij coram Judicio Advocatali et Scabinali Crasniciensi Feria Quarta post Dominicam Invocavit Quadragesimalis [15 II] Anno 1690.
Inter H. Joannem Tkacz [Tkaczyk] et H. Matthiam Rymarczyk Citt.
W sprawie między aktorem a pozwanym o bójkę na weselu Macieja Siwca... Sąd dopuszcza dowód ze świadków.

Inter H. Annam H. Laurentij Hanfowicz [Stankowicz?] Consortem et H. Michaelem Piotrowczyk
Skarży się aktorka na pozwanego o zniewagę słowną... odłożone do piątku bliskiego.

Testimonium ex parte H. Joannis Tkacz contra H. Rymarczyk
H. Paulus Madej ex instantia Joannis Tkacz recognovit: podczas wesela Siwcowego byliśmy w izbie... Rymarczyk z Tkaczem kłócili się i Rymarczyk gonił za nim...
H. Simon Nowak adactus recognovit: słyszał hałas i widział jak Rymarczyk gonił Tkacza...
H. Jacobus Wójcik adactus recognovit: na weselu Siwca młodego piliśmy... Rymarczyk uderzył Tkacza i potem na dworze go bił, aż ludzie rozdzielili...""",
        "uwagi": "Barwne zeznania obyczajowe o przebiegu wesela mieszczańskiego w Kraśniku w 1690 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 121,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 57r (pag. 58)",
        "data_rok": "1690",
        "data_szczegolowa": "15 II – 17 II 1690",
        "kategoria": "Zeznania świadków i bójki",
        "osoby_i_podmioty": "Jakub Wójcik, Andrzej Żelejski [Zieliński?], Wojciech Skarżyk [Skarżyński?], Maciej Rymarczyk, Jan Tkacz, Andrzej Jesionek, Staszkowy syn [Siwiec]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznań Jakuba Wójcika oraz zeznania Andrzeja Żelejskiego i Wojciecha Skarżyka na rzecz Jana Tkacza. 2) Sesja 17 II 1690 r. (piątek po Invocavit): początek zeznań świadków strony przeciwnej na instancję Macieja Rymarczyka — zeznanie Andrzeja Jesionka o przejściu weselników do gospody i bójce.",
        "transkrypcja": """...żadnego hałasu między niemi...
H. Andreas Żelejski [Zieliński?] adactus recognovit: że nie widział żadnego hałasu między nimi...
H. Albertus Skarżyk [Skarżyński?] adactus recognovit: siedziałem za stołem i nie widziałem kłótni...

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Sexta post Dominicam Invocavit [17 II] Anno 1690.
Testimonium ex parte H. Matthiae Rymarczyk
H. Andreas Jesionek ex instantia H. Matthiae Rymarczyk adactus recognovit: na weselu Staszkowego [Siwcowego] syna szliśmy po ślubie z weselem do Moska [karczmy], tam według zwyczaju tańcowali... przyszedł Jan Tkacz i zaciął Rymarczyka, a ten uciekł do gospody...""",
        "uwagi": "Konfrontacja zeznań świadków obu stron konfliktu weselnego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 122,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 57v (pag. 58v)",
        "data_rok": "1690",
        "data_szczegolowa": "17 II – 20 II 1690",
        "kategoria": "Zeznania świadków i spory",
        "osoby_i_podmioty": "Maciej Rymarczyk, Jan Tkaczyk, Regina Staszkówna [Siwcówna?], Tomasz Staszek, Michał Lechwarzyk, Anna Kilianowa, Wojciech Kilian, Starobratowa, Katarzyna Liniwnica [Lisówna?], Anna Tarnowska, Szymon Tarnowski, Michał Bohowski [Dobrowolski?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dalsze zeznania na instancję Macieja Rymarczyka (Jan Tkaczyk oraz Regina Staszkówna żona Tomasza Staszka). 2) Zeznania na instancję Michała Lechwarzyka (Anna Kilianowa żona Wojciecha Kiliana oraz Katarzyna Liniwnica). 3) Sesja 20 II 1690 r. (poniedziałek po Reminiscere): początek sprawy Anny Tarnowskiej (żony Szymona) przeciw Michałowi Bohowskiemu.",
        "transkrypcja": """Testimonium ex parte H. Matthiae Rymarczyk
H. Joannes Tkaczyk ex instantia H. Matthiae Rymarczyk recognovit: na weselu Siwcowego syna... widziałem jak Rymarczyk uderzył w izbie...
Regina Staszkówna [Siwcówna?] żona Tomasza Staszka recognovit: widziała na weselu jak Rymarczyk bił się z Tkaczem i poszedł do domu...

Testimonium ex parte H. Michaelis Lechwarzyk
H. Anna H. Alberti Kilian Consors recognovit: w sprawie między Kilianem a Starobratową nic złego nie słyszała...
H. Catharina Liniwnica [Lisówna?] recognovit: to samo potwierdziła...

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Secunda post Dominicam Reminiscere Quadragesimalis [20 II] 1690.
Inter H. Annam H. Simonis Tarnowski Consortem et H. Michaelem Bohowski [Dobrowolski?]
W sprawie o krzywdę i dług... odłożone do niedzieli bliskiej.""",
        "uwagi": "Na sesji z 20 II 1690 r. zapada finał procesu weselnego (skan #123).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 123,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 58r (pag. 59)",
        "data_rok": "1690",
        "data_szczegolowa": "20 II 1690",
        "kategoria": "Ugody i długi",
        "osoby_i_podmioty": "Anna Tarnowska, Michał Bohowski, Tomasz Różyk [Różycki?], Jan Tkacz [Tkaczyk], Maciej Rymarczyk, Wojciech Kudrelik, Andrzej Dunaj [Danek?]",
        "kwoty_podatki": "2 miary żyta",
        "opis_pozycji": "1) Dokończenie sprawy Tarnowskiej z Bohowskim. 2) Zeznanie Tomasza Różyka na rzecz Macieja Rymarczyka. 3) Dobrowolna ugoda sądowa (complanatio) między Janem Tkaczem a Maciejem Rymarczykiem kończąca spór o bójkę na weselu. 4) Sprawa Wojciecha Kudrelika przeciw Andrzejowi Dunajowi o 2 miary żyta.",
        "transkrypcja": """...do niedzieli bliskiej.

Testimonium ex parte H. Matthiae Rymarczyk
H. Thomas Różyk [Różycki?] adactus recognovit: na weselu Siwcowego syna poszliśmy do Moska na piwo... Rymarczyk siedział przy stole, a Tkacz przyszedł i bili się przed gospodą...

Inter Joannem Tkacz Actorem ex parte et Matthiam Rymarczyk Actorem ex altera parte
Ponieważ strony obydwie przed Urzędem dobrowolnie się pogodziły (complanatio) i jedna drugiej krzywdy odpuściła, sąd ugodę potwierdza pod zakładem pokoju.

Inter H. Albertum Kudrelik et H. Andream Dunaj [Danek?]
W sprawie o dwie miary żyta pożyczonego... Sąd nakazuje pozwanemu oddać aktorowi żyto lub zapłacić.""",
        "uwagi": "Zakończenie wielowątkowego sporu weselnego Tkacza z Rymarczykiem ugodą stron.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 124,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 58v",
        "data_rok": "1690",
        "data_szczegolowa": "II 1690",
        "kategoria": "Długi i kontumacje",
        "osoby_i_podmioty": "Wigdor [Wydor] (Żyd), Tomasz Rzędkowski [Dąbkowski?], Judka Szłomowicz [Satmowicz?] (Żyd), Stefan Malczewczyk [Malarczyk?], Wojciech Grąbkowski [Grąbka?]",
        "kwoty_podatki": "6 zł 25 gr, 33 zł 25 gr, 20 zł, 14 zł 6 gr, 6 zł, 27 zł",
        "opis_pozycji": "Seria spraw kredytowych i kontumacji z powództwa wierzycieli żydowskich: 1) Żyd Wigdor przeciw Tomaszowi Rzędkowskiemu o 6 zł 25 gr (z dawnych 33 zł 25 gr po spłacie 20 zł). 2) Żyd Judka Szłomowicz przeciw temuż o 14 zł 6 gr. 3) Kontumacja Stefana Malczewczyka z instancji Żyda Judki o 6 zł. 4) Kontumacja Wojciecha Grąbkowskiego z instancji Żyda Wigdora o 27 zł.",
        "transkrypcja": """Inter Infidelem Wigdor [Wydor] et Fam. Thomam Rzędkowski [Dąbkowski?] Citt.
W sprawie o dług ręczny fl. 6 gr 25 od kwoty fl. 33 gr 25, z czego pozwany spłacił fl. 20... Sąd nakazuje Żydowi Wigdorowi przysiąc, po czym pozwany ma mu zapłacić fl. 6 gr 25.

Inter Infidelem Judka Szłomowicz [Satmowicz?] et eundem Rzędkowski? [Jakubowicz?]
W sprawie o fl. 14 gr 6 z zapisu... Sąd nakazuje oddać aktorowi fl. 14 gr 6 po przysiędze.

H. Stephanus Malczewczyk [Malarczyk?] ex instantia Infidelis Judka Szłomowicz [Satmowicz?] Contumax
Pozwany nie stawił się o dług fl. 6 i został skazany zaocznie.

H. Albertus Grąbkowski [Grąbka?] ex instantia Infidelis Wigdora [Wydor] Contumax
Pozwany nie stawił się o dług fl. 27 i został skazany zaocznie.""",
        "uwagi": "Przegląd operacji kredytowych kraśnickich kupców żydowskich z mieszczanami.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 125,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 59r (pag. 60)",
        "data_rok": "1690",
        "data_szczegolowa": "II 1690",
        "kategoria": "Transakcje majątkowe",
        "osoby_i_podmioty": "Wawrzyniec Dukietka [Dudiatka?], Barbara Dukietkowa [Marianna?], Tomasz Różyk [Różycki?]",
        "kwoty_podatki": "70 zł (taksa 5 zł 10 gr)",
        "opis_pozycji": "Uroczysta rezygnacja i sprzedaż części roli na Przedmieściu Kraśnickim przez uczciwego Wawrzyńca Dukietkę i jego żonę Barbarę [w nagłówku: Marianna?] na rzecz Tomasza Różyka [Różyckiego?] i jego żony za sumę 70 zł polskich, z zastrzeżeniem dożywotniego pomieszkania dla sprzedającego.",
        "transkrypcja": """H. Laurentius Dukietka [Dudiatka?] una cum Marianna [Barbara?] Consorte Sua Certam partem agri H. Thomae Różyk [Różycki?] et Consorti eius pro Summa Florenorum Septuaginta [70] resignat (taksa: fl. 5 gr 10).

Przed Urzędem i Aktami niniejszymi oblicznie stanąwszy uczciwy Wawrzyniec Dukietka [Dudiatka?] z Przedmieścia Kraśnickiego i Barbara Żona jego zdrowi na ciele i umyśle, nieprzymuszeni ani żadnym błędem uwiedzeni, dobrowolnie zeznali, iż oni własną swoją część roli na Przedmieściu Kraśnickim między miedzami z jednej strony Różakowskiej a z drugiej Zamoyskiej leżącą, sławetnemu Tomaszowi Różykowi [Różycki?] i małżonce jego za sumę siedemdziesiąt złotych polskich (70 zł) dobrej monety sprzedali, dali i darowali wiecznymi czasy... z zastrzeżeniem pomieszkania do śmierci dla sprzedającego w tejże chacie.""",
        "uwagi": "Na marginesie lewym taksa kancelaryjna: fl. 5 gr 10. Rozbieżność imienia żony między nagłówkiem łacińskim (Marianna) a tekstem polskim (Barbara).",
        "link_swa": swa_url
    }
]

data.extend(part5_records)

with open('main_data_j25_part5.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j25_part5.json: {len(data)} skanów.")
