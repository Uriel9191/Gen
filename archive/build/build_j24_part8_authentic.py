import json

with open("main_data_j24_part7.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 176,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 85v",
        "data_rok": "1758",
        "data_szczegolowa": "22 XI 1758",
        "kategoria": "Zeznania Łukasza Krzeszowskiego i Jana Szubartowskiego w sprawie ławnika Adama Zadeta przeciw Marcinowi Morelowi",
        "osoby_i_podmioty": "Łukasz Krzeszowski (rajca, świadek); Adam Zadet [Zadka?] (ławnik); Marcin Morel (ławnik); Walenty Łafranski; Jan Szubartowski (ławnik, świadek); Szczepan [Szupstak?]",
        "kwoty_podatki": "pół kwarty miodu; pół garnca gorzałki",
        "opis_pozycji": "Zeznania rajcy Łukasza Krzeszowskiego oraz początek zeznania ławnika Jana Szubartowskiego z 22 XI 1758 r. w sprawie ławnika Adama Zadeta przeciw ławnikowi Marcinowi Morelowi o kłótnię i uderzenie w gębę aż do krwi podczas poczęstunku miodem i gorzałką w gospodzie w obecności Walentego Łafranskiego.",
        "transkrypcja": (
            "Scabi. Crasn. Testis Famatus Lucas Krzeszowski Cons. Cras. zeznał sub juramento officii sui będąc w gospodzie Sławet. Łukasza Krzeszowskiego "
            "świadek jako widział że Sławet. Adam Zadet prosił napoju... gorzałki, a bez miodu oddał... Marcin Morel mówiąc że ja nie piję, "
            "a po tym Adam Zadet wołał na tydzień... day pół kwarty miodu dla mego sąsiada, ale Marcin Morel dziękował y nie chciał pić. "
            "Na to Adam Zadet odpowiedział że nie raz waszeci do mnie kazał dać łeb lub w gębę... W tym Marcin Morel mówił pijże wasze do mnie... "
            "a po tym Marcin Morel... pochować... tenże świadek słyszał że Jan Szubartowski mówił winyście Cechmistrzom winiarskim, ale Walenty Łafranski "
            "mówił... tylko pół garnca gorzałki dać y pochować... a po tym Adam Zadet poszedł do Morela... a po tym Marcin Morel rzuciwszy się "
            "uderzył w gębę Adama Zadta że go krwią oblała... a po tym Szczepan [Szupstak?] widział... Testis Famatus Joannes Szubartowski Scab. Cras. "
            "Hoc ipsum recognovit."
        ),
        "uwagi": "Kontynuacja sprawy ławników Zadeta i Morela ze skanu #175.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 177,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 86r (pag. 86)",
        "data_rok": "1759",
        "data_szczegolowa": "11 V 1759 (Feria 6ta post S. Stanislai)",
        "kategoria": "Dekret w sprawie Mikołaja Nowaka przeciw Łukaszowi Pełce; początek sprawy Michała Machowicza przeciw Józefowi Kańkowskiemu",
        "osoby_i_podmioty": "Mikołaj Nowak; Łukasz Pełka; Michał Machowicz [Stachowicz?]; Wietcha [Wojciech?]; Józef Kańkowski [Kusik?]",
        "kwoty_podatki": "3 grzywny pozwanemu; 1 grzywna sądowi",
        "opis_pozycji": "1) Wyrok z 11 V 1759 r. (Feria 6ta post Festum S. Stanislai Pontificis) w sprawie Mikołaja Nowaka przeciw Łukaszowi Pełce o pobicie: sąd skazuje powoda (za wcześniejsze uderzenie Pełki) na 3 grzywny pozwanemu, a pozwanego na 1 grzywnę sądowi i obu na dobrowolne więzienie. 2) Początek sprawy pracowitych Michała Machowicza [Stachowicza?] i Wietchy [Wojciecha?] ze wsi Czernięcin [?] przeciw Józefowi Kańkowskiemu [Kusikowi?].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 6ta post Festum Sancti Stanislai Pontificis proxima 1759 anno [11 V 1759].\n"
            "W sprawie przez uczciwego Mikołaja Nowaka P. K. aktora sprawy z jednej a pozwanego uczciwego Łukasza Pełki z drugiey a to racyone pobicia "
            "aktora jako y obdukcyą świadczy pozwany stawiając w obronie swoiey skłonił się przed sądem naszym że miał zadać złodzieystwo... "
            "Sąd nasz obopólny zważywszy wszelkie circumstancye nakazuie ażeby aktor za pobicie pozwanego gdzie nie raz razów trzy w gębę ma dać grzywien 3 "
            "pozwanemu, pozwany zaś za uderzenie chustką ma dać grzywnę jednę sądowi... po przeczytanym Dekrecie aktor powinien pójść na dobrowolne więzienie "
            "y poty siedzieć będzie puki stronie y sądowi nie uspokoi.\n"
            "Sub eodem actu. W sprawie Pracowitych Michała Machowicza [lub Stachowicza?] y Wietchy [Wojciecha?] z wioski... [ciąg dalszy na fol. 86v]."
        ),
        "uwagi": "Paginacja 86; wyrok w głośnej sprawie Nowaka z Pełką.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 178,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 86v",
        "data_rok": "1759",
        "data_szczegolowa": "11 V 1759",
        "kategoria": "Dokończenie sprawy Michała Machowicza; wyrok Piotrowej Potokowiczowej przeciw Antoniemu Tryprakowi o beczkę kapusty i skrzynię",
        "osoby_i_podmioty": "Michał Machowicz [Stachowicz?]; Józef Kańkowski [Kusik?]; Piotrowa Potokowiczowa; Antoni Tryprak; Sobecka (nieboszczka siostra)",
        "kwoty_podatki": "2 grzywny sądowi; 1 grzywna sądowi; beczka kapusty i skrzynia",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie Michała Machowicza przeciw Józefowi Kańkowskiemu [Kusikowi?] (2 grzywny sądowi, dobrowolne więzienie). 2) Dekret w sprawie Piotrowej Potokowiczowej przeciw Antoniemu Tryprakowi o beczkę kapusty i skrzynię po nieboszczce Sobeckiej (siostrze aktorki): sąd nakazuje zwrot skrzyni i kapusty, opłatę 1 grzywny sądowi oraz zawarcie wieczystej zgody.",
        "transkrypcja": (
            "[Dokończenie z fol. 86r:] ...Ciechanów [Czernięcin?]... aktora sprawy z jednej a pozwanego Jozefa Kańkowskiego [lub Kusika?] z drugiey "
            "a to racyone ubliżenia słów... Sąd nasz obopólny zważywszy wszelkie circumstancye nakazuie ażeby pozwany za violencyą y prawne koszta "
            "ma dać grzywien dwie sądowi per mediam... po przeczytanym Dekrecie pozwany ma pójść na dobrowolne więzienie y poty siedzieć będzie puki "
            "strony y sądu nie uspokoi.\n"
            "Sub eodem actu. W sprawie przez uczciwey Piotrowey Potokowiczowey P. K. aktorki sprawy z jednej a pozwanego uczciwego Antoniego Trypraka P. K. "
            "z drugiey a to racyone beczki kapusty y skrzyni po nieboszczce Sobeckiej a siostrze aktorki... Sąd nasz obopólny nakazuie ażeby aktorka "
            "zasiadłszy z siostrą... pozwany oddać powinien to jest z kapustą y skrzynkę... y mizerię aktorka ma dać pozwanemu grzywnę jednę...\n"
            "Obie strony tym się Dekretem kontentowały się."
        ),
        "uwagi": "Odwrocie skanu #177; wyrok o ruchomości po zmarłej Sobeckiej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 179,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 87r (pag. 87)",
        "data_rok": "1759",
        "data_szczegolowa": "13 II 1759 (Feria 3tia in Vigilia S. Valentini)",
        "kategoria": "Dokończenie obdukcji ran (oskarżenie Pisarza Krasnostawskiego); manifestacja Antoniego Pawłowskiego przeciw Siemaszowskiemu",
        "osoby_i_podmioty": "Pisarz Krasnostawski (szlachetnie urodzony); Antoni Pawłowski; Wojciech Siemaszowski; żona Wojciecha Siemaszowskiego",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie obdukcji ran na skroni, nosie i wardze z oskarżeniem szlachetnie urodzonego P. Pisarza Krasnostawskiego o uderzenie szablą. 2) Manifestacja z 13 II 1759 r. (Feria 3tia in Vigilia S. Valentini Martyris) Antoniego Pawłowskiego przeciw Wojciechowi Siemaszowskiemu i jego żonie o znieważenie na ulicy ('chłopie').",
        "transkrypcja": (
            "...na skroni raz nad okiem zbity y krwawy na półtora cala wielkiego, y od tego pobicia krew do przez całe usta... z samego nosa płynęła "
            "y do tego warga zbita krwią zaszła y napuchła. Winę daje Szlachetnie Urodzonemu W. J. Mości P. Pisarzowi Krasnostawskiemu który sam "
            "był w mieście swoją ręką y do tego szablą uderzył niewinnego... głowa cała zbita y... wytargana.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnice. Feria 3tia in Vigilia Sancti Valentini Martyris anno 1759 [13 II 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Antoni Pawłowski P. K. solennie y jak naysolemniey manifestował się "
            "y protestował przeciw uciwego Wojciecha Siemaszowskiego y żony jego miesz. kras. którego żona przyszedłszy do izby sądowej naprzód poczęła "
            "szkalować manifestanta że ty u mnie będąc na chlebie moim zrobiłeś chłopie... w tey materyi aby manifestant dowodził [ciąg dalszy na fol. 87v]."
        ),
        "uwagi": "Paginacja 87; skany #179 i #180 stanowią dublet mikrofilmowy karty fol. 87r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 180,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 87r (pag. 87, dublet mikrofilmowy)",
        "data_rok": "1759",
        "data_szczegolowa": "13 II 1759",
        "kategoria": "Dublet mikrofilmowy karty fol. 87r (obdukcja przeciw Pisarzowi Krasnostawskiemu; manifestacja Pawłowskiego)",
        "osoby_i_podmioty": "Pisarz Krasnostawski; Antoni Pawłowski; Wojciech Siemaszowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 87r (identyczny z klatką #179): dokończenie obdukcji ran od szabli Pisarza Krasnostawskiego oraz manifestacja Antoniego Pawłowskiego z 13 II 1759 r. przeciw Wojciechowi Siemaszowskiemu i jego żonie.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 87r – zob. #179:] ...na skroni raz nad okiem zbity y krwawy... Winę daje Szlachetnie Urodzonemu W. J. Mości "
            "P. Pisarzowi Krasnostawskiemu który szablą uderzył...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnice. Feria 3tia in Vigilia S. Valentini 1759 [13 II 1759]. "
            "Manifestacja Antoniego Pawłowskiego przeciw Wojciechowi Siemaszowskiemu i żonie jego."
        ),
        "uwagi": "Powtórna ekspozycja mikrofilmowa karty fol. 87r (dublet skanu #179).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 181,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 87v",
        "data_rok": "1759",
        "data_szczegolowa": "13 II 1759",
        "kategoria": "Dokończenie manifestacji Antoniego Pawłowskiego; obdukcja Tomasza Gozdzyka [Gozdzickiego?]",
        "osoby_i_podmioty": "Antoni Pawłowski; Wojciech Siemaszowski; Bartnicki; Kierlik [Bielik?]; Tomasz Gozdzyk [Gozdzicki?]; syn Tomasza Gozdzyka; Andrzej Majewski [Majerowicz?]",
        "kwoty_podatki": "20 złp (wspomniane)",
        "opis_pozycji": "1) Dokończenie manifestacji Antoniego Pawłowskiego przeciw Wojciechowi Siemaszowskiemu (wspomniany Bartnicki i 20 złp). 2) Obdukcja ran mieszczanina Tomasza Gozdzyka [Gozdzickiego?] (rany nad prawym okiem, pod okiem, na uchu, na łopatce prawej oraz na lewej ręce syna) z oskarżeniem Andrzeja Majewskiego [Majerowicza?].",
        "transkrypcja": (
            "[Dokończenie z fol. 87r:] ...dowodził, a to w tey materyi poszło że uciwa Siemaszowska wiesza... z ludźmi Bartnickim towarzyszem... "
            "urodzony Kierlik [Bielik?] przynał że nie winien złot. 20 Siemaszowski... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Obdukcya uciwego Tomasza Gozdzyka [Gozdzickiego?] miesz. kras. który przyszedłszy personaliter do urzędu naszego prezentował "
            "rany swoie krwawe sine y zapuchłe: naprzód nad prawym okiem koło brwi guz siny krwią zaszły na pół członka, jagoda y prawie twarz cała napuchła "
            "y krwią zaszła, pod okiem lewym... siniak na cal jeden... nos krwawy siny... ucho prawe krwią zaszłe, całe zasiniałe, na prawey stronie na głowie "
            "guz na pół kwaterki y włosy wydarte... cały grzbiet był zbity, na łopatce prawey zapuchłe... tenże syn jegoż nos zkrwawiony, na lewey stronie "
            "raz do krwi zbity... [ciąg dalszy na fol. 88r]."
        ),
        "uwagi": "Dokończenie obdukcji Tomasza Gozdzyka na skanie #182.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 182,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 88r (pag. 88)",
        "data_rok": "1759",
        "data_szczegolowa": "16 II 1759 (Feria 6ta post S. Valentini)",
        "kategoria": "Dokończenie obdukcji Gozdzyka; interrogatoria Bratkowskiego przeciw Pankowi; ugoda Antoniego Okonia z Marcinem Kwiatkowskim",
        "osoby_i_podmioty": "Tomasz Gozdzyk [Gozdzicki?]; Andrzej Majewski [Majerowicz?]; Andrzej Bratkowski; Antoni Panek; Antoni Tokarczyk (dawny rajca, świadek); Marcin Rymarczyk [Rymar]; Antoni Okoń; Marcin Kwiatkowski",
        "kwoty_podatki": "7 grzywien",
        "opis_pozycji": "1) Dokończenie obdukcji Tomasza Gozdzyka (oskarżenie Andrzeja Majewskiego [Majerowicza?]). 2) Interrogatoria z 16 II 1759 r. (Feria 6ta post Festum S. Valentini) Andrzeja Bratkowskiego przeciw Antoniemu Pankowi: zeznaje dawny rajca Antoni Tokarczyk o uderzeniu Marcina Rymarczyka [Rymara] w gospodzie i udziale Bratkowskiego. 3) Ugoda sądowa między Antonim Okoniem a Marcinem Kwiatkowskim (7 grzywien za pobicie i deprekacja).",
        "transkrypcja": (
            "[Dokończenie z fol. 87v:] ...włosy... że krew idzie, winę daje uciwemu Andrzejowi Majewskiemu [lub Majerowiczowi?]... ponieważ jako nie znali "
            "bili jakiej broni przy sobie nie miał.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta Post Festum Sancti Valentini proxima anno Domini 1759 [16 II 1759].\n"
            "Interrogatorya ex Parte Famati Andreae Bratkowski Civis Cras. Contra Honestum Antonium Panka. Testis Famatus Antonius Tokarczyk Cons. antiqus "
            "zeznał jako będąc świadek w pewney gospodzie widział że Marcina Rymarczyka [Rymara] trzy razy w łeb uderzył z tyłu, ale Andrzeja Bratkowskiego "
            "nie widział żeby go uderzył tylko że mu czapka spadła... więcej świadek nie widział ani słyszał.\n"
            "Sub eodem actu. Ponieważ między sobą mieli stawet. Antoni Okoń z uciwym Marcinem Kwiatkowskim miesz. kras. sprawę strony pobicia "
            "y Dekret stanął ażeby Sławet. Antoni Okoń dał grzywien 7, które oddał według dekretu... [ciąg dalszy na fol. 88v]."
        ),
        "uwagi": "Paginacja 88; dokończenie ugody na skanie #183.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 183,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 88v",
        "data_rok": "1759",
        "data_szczegolowa": "16 II 1759",
        "kategoria": "Ugody z wadium 14 grzywien: Antoni Okoń z Marcinem Kwiatkowskim oraz Andrzej Bratkowski i Marcin Rymarczyk z Antonim Pankiem",
        "osoby_i_podmioty": "Antoni Okoń; Marcin Kwiatkowski; Michał Matuszkiewicz; Pilaszkiewicz; Andrzej Bratkowski; Marcin Rymarczyk [Rymar]; Antoni Panek",
        "kwoty_podatki": "14 grzywien wadium (w obu ugodach)",
        "opis_pozycji": "1) Dokończenie ugody Antoniego Okonia z Marcinem Kwiatkowskim przy Michale Matuszkiewiczu i Pilaszkiewiczu pod wadium 14 grzywien (podpisy krzyżykami). 2) Ugoda Andrzeja Bratkowskiego i Marcina Rymarczyka z Antonim Pankiem o pobicie i wyzwiska zawarta przez przyjaciół pod wadium 14 grzywien (podpisy krzyżykami wszystkich trzech stron).",
        "transkrypcja": (
            "[Dokończenie z fol. 88r:] ...przy uciwych Michale Matuszkiewiczu y przy Stanisławie Pilaszkiewiczu braci cechowych, a gdyby kiedy strona "
            "stronę pobudzała... pod grzywnami dwiema... czternaście sądowi per mediam y wieży niedziel cztery...\n"
            "Antoni Okoń (+), Marcin Kwiatkowski (+).\n"
            "Sub eodem actu. Ponieważ Sławetny Andrzey z uciwym Marcinem Rymarem maiąc prawo z uciwym Antonim Pankiem strony pobicia tudzież zadania "
            "złodzieystwa y innych kalumnij wyżej wyrażonym Andrzejowi Bratkowskiemu y Marcinowi Rymarowi. Więc sobie strony przez przyjaciół godnych "
            "uczynili między sobą wieczną zgodę jako żadna strona żadney do siebie nie ma pretensyi... pod grzywnami czternaście sądowi przez połowę... "
            "Andrzey Bratkowski (+), Marcin Rymarczyk (+), Antoni Panek (+)."
        ),
        "uwagi": "Podwójna ugoda z 16 II 1759 r. ze znakami krzyża wszystkich stron.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 184,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 89r (pag. 89)",
        "data_rok": "1759",
        "data_szczegolowa": "12 V i 14 V 1759",
        "kategoria": "Intromisja Szymona Nowackiego w ogródek od Antoniego Suliczyńskiego za 30 złp; manifestacja Matyasza Deika przeciw Wojciechowi Ćwiekowi",
        "osoby_i_podmioty": "Szymon Nowacki; Antoni Suliczyński; Wawrzyniec (wdowa, sąsiadka); Szymon Krzeszowski (ławnik); Michał Ignacy Krzywicki (wójt i pisarz); Łukasz Krzeszowski (burmistrz); Jan Szubartowski (ławnik); Matyasz Deik; Wojciech Ćwiek",
        "kwoty_podatki": "30 złp (cena ogródka)",
        "opis_pozycji": "1) Intromisja z 12 V 1759 r. (Sabbato ante S. Joannis Nepomuceni) Szymona Nowackiego w ogródek kupiony od Antoniego Suliczyńskiego za 30 złp (między miedzami sprzedawcy, domku wdowy Wawrzyńcowej i gruntu ławnika Szymona Krzeszowskiego) przy wójcie Michale Ignacym Krzywickim i burmistrzu Łukaszu Krzeszowskim. 2) Początek manifestacji z 14 V 1759 r. (Feria 2da ante S. Joannis Nepomuceni) Matyasza Deika przeciw Wojciechowi Ćwiekowi o pobicie w gospodzie.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Sabatho ante Festum Sancti Joannis Nepomuceni Proxima anno Domini 1759 [12 V 1759].\n"
            "Intromissya uciwego Szymona Nowackiego m. k. który kupił ogródek u Sławet. Antoniego Suliczyńskiego m. k. za sumę złotych polskich 30 "
            "z kosztami między miedzami z jednej Sław. przedawcy, z drugiey strony uciwey Wawrzyńcowej wdowy domku y ogroda, w tyle w nosie od góry "
            "y gruntu Sławet. Szymona Krzeszowskiego Ław., a ciągnie się ten grunt y ogródek po rzeczkę nad stawisko. Na tey intromissyi byli Zacnie Sławetni "
            "Urodz. Michał Ignacy Krzywicki Woyt y Pisarz na ten czas, Sławet. Łukasz Krzeszowski Burm. Kras., Jan Szubartowski, Szymon Krzeszowski Ław. Kras.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Sancti Joannis Nepomuceni proxima 1759 anno [14 V 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Matyasz Deik P. K. solennie y jak naysolemniey manifestował się "
            "y protestował przeciw uciwego Wojciecha Ćwieka P. K. oto jako manifestanta niewinnie na gospodzie uderzył w gębę razy [ciąg dalszy na fol. 89v]."
        ),
        "uwagi": "Paginacja 89; topografia przedmieścia nad stawiskiem i rzeczką.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 185,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 89v",
        "data_rok": "1759",
        "data_szczegolowa": "14 V 1759",
        "kategoria": "Manifestacja cechmistrza Młynarskiego i Jakuba Pawłowskiego przeciw Piotrowej Potokowiczowej; intromisja Szymona Nowackiego za 20 złp",
        "osoby_i_podmioty": "Matyasz Deik; Wojciech Ćwiek; Matyasz Łysak [Łyżik?]; Kazimierz Młynarski (cechmistrz szewski); Jakub Pawłowski (urodzony, towarzysz szewski); Piotrowa Potokowiczowa (Zofia); Szymon Nowacki; Wawrzyńcowa Posuniakowa (wdowa); Michał Ignacy Krzywicki",
        "kwoty_podatki": "20 złp (cena placu)",
        "opis_pozycji": "1) Dokończenie manifestacji Matyasza Deika przeciw Wojciechowi Ćwiekowi (obecny Matyasz Łysak [Łyżik?]). 2) Manifestacja cechmistrza szewskiego Kazimierza Młynarskiego i towarzysza kunsztu szewskiego urodzonego Jakuba Pawłowskiego przeciw żonie Piotra Potokowicza (Zofii) o publiczne wyzwiska. 3) Początek intromisji Szymona Nowackiego w plac kupiony od wdowy Wawrzyńcowej Posuniakowej za 20 złp.",
        "transkrypcja": (
            "[Dokończenie z fol. 89r:] ...y do tego kolanem raz uderzył, wywróciwszy na ziemię manifestanta przy ktorym to pobiciu był uciwy Matyasz Łysak "
            "[Łyżik?] który przybył do izby manifestanta, inkwizycyami dowodzić będzie... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Sławet. Kazimierz Młynarski Cech[mistrz] kunsztu szewskiego "
            "Magister oraz z młodzianem urodz. Jakubem Pawłowskim kunsztu szewskiego Towarzyszem solennie y jak naysolemniey manifestowali się "
            "przeciw uciwey Piotrowey Potokowiczowey [Zofii] Piotra Potokowicza żony która zapomniawszy boiaźni Pana Boga y miłości bliźniego śmiała "
            "manifestanta czeladnika skatować mówiąc przy tym manifestantowi ty durniu lutakowski... Cechmistrzowi y swemu majstrowi... iterum manifestat.\n"
            "Sub eodem actu. Intromissya wyprowadzona przez uciwego Szymona Nowackiego który kupił plac... u uciwey Wawrzyńcowej Posuniakowey wdowy "
            "za sumę złp 20 z kosztami na tey intromissyi byli Zacnie Sław. Michał Ignacy Krzywicki [ciąg dalszy na fol. 90r]."
        ),
        "uwagi": "Odwrocie skanu #184; dalszy ciąg listy urzędników na skanie #186.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 186,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 90r (pag. 90)",
        "data_rok": "1759",
        "data_szczegolowa": "15 V i 23 V 1759",
        "kategoria": "Manifestacja ławnika Antoniego Suliczyńskiego przeciw rajcy Wojciechowi Potokowiczowi; początek remanifestacji Potokowicza",
        "osoby_i_podmioty": "Łukasz Krzeszowski (burmistrz); Szymon Krzeszowski; Antoni Pilaszkiewicz; Adam Zadet [Zadka?] (ławnik); Antoni Suliczyński (ławnik); Wojciech Potokowicz (dawny rajca)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie intromisji Szymona Nowackiego (obecni burmistrz Łukasz Krzeszowski, Szymon Krzeszowski, Antoni Pilaszkiewicz, Adam Zadet ławnik). 2) Manifestacja z 15 V 1759 r. (Feria 3tia ante S. Joannis Nepomuceni) ławnika Antoniego Suliczyńskiego przeciw dawnemu rajcy Wojciechowi Potokowiczowi o znieważenie na ulicy i w gospodzie. 3) Początek manifestacji z 23 V 1759 r. (Feria 4ta ante Ascensionis) Wojciecha Potokowicza dawnego rajcy.",
        "transkrypcja": (
            "[Dokończenie z fol. 89v:] ...Woyt y Pisarz na ten czas aktualny, Sławet. Łukasz Krzeszowski Bur., Szymon Krzeszowski, Antoni Pilaszkiewicz, "
            "Adam Zadet [Zadka?] Ław.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia ante Festum Sancti Joa[nnis] Nepomuceni proxima 1759 anno [15 V 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Sławet. Antoni Suliczyński Ł. K. solennie y jak naysolemniey manifestował się "
            "y protestował przeciw Sławet. Wojciecha Potokowicza Dawnego Raycy który zapomniawszy boiaźni Pana Boga y miłości bliźniego śmiał manifestanta "
            "naprzód na ulicy, a po tym na gospodzie niegodziwemi słowy szkalować... w którey materyi manifestant inkwizycyami będzie dowodził... "
            "iterum atque iterum manifestat et protestat.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum Ascensionis Xti anno Domini 1759 [23 V 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Sławet. Wojciech Potokowicz [ciąg dalszy na fol. 90v]."
        ),
        "uwagi": "Paginacja 90; początek ostrego sporu majątkowego Suliczyńskiego z Potokowiczem o niwkę Koszykowską.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 187,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 90v",
        "data_rok": "1759",
        "data_szczegolowa": "23 V 1759",
        "kategoria": "Manifestacja Wojciecha Potokowicza przeciw Antoniemu Suliczyńskiemu o niwkę Koszykowską (50 złp); sprawa o znieważenie",
        "osoby_i_podmioty": "Wojciech Potokowicz (dawny rajca); Antoni Suliczyński (ławnik)",
        "kwoty_podatki": "50 złp (niwka Koszykowska)",
        "opis_pozycji": "1) Dokończenie manifestacji Wojciecha Potokowicza przeciw ławnikowi Antoniemu Suliczyńskiemu o sprzedaną niwkę Koszykowską za 50 złp i odmowę wydania intromisji. 2) Sprawa Antoniego Suliczyńskiego przeciw Wojciechowi Potokowiczowi o znieważenie i naruszenie honoru — dylacja do poniedziałku na przedstawienie inkwizycji.",
        "transkrypcja": (
            "[Dokończenie z fol. 90r:] ...Rayca Dawny solennie y jak naysolemniey manifestował się y protestował przeciw Sławet. Antoniego Suliczyńskiego "
            "Ław. Kras. oto jako manifestantowi przedawszy niwkę nazwaną Koszykowską za sumę złotych 50 zdawszy słowo manifestantowi przy ludziach godnych "
            "że nikomu inszemu... teraz mówi do manifestanta Antoni Suliczyński z pisarzem tobie komie jak z twoich rąk wyszła niech się tobie dostanie... "
            "Manifestant chce wyprowadzić intromissyą... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. W sprawie przez Sławet. Antoniego Suliczyńskiego Ł. K. aktora sprawy z jednej a pozwanego Sławet. Wojciecha Potokowicza "
            "Dawnego Raycy y miesz. kras. z drugiey a to racyone kalumnii... Sąd nasz obopólny zważywszy wszelkie między stronami kontrowersye daie Dylacyą "
            "od aktu dzisieyszego do przyszłego poniedziałku... ażeby obie strony bez pozwu na termin następujący stawać powinny."
        ),
        "uwagi": "Odwrocie skanu #186; kontynuacja zeznań na skanie #188/#189.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 188,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 91r (pag. 91)",
        "data_rok": "1759",
        "data_szczegolowa": "23 V 1759",
        "kategoria": "Interrogatoria Wojciecha Potokowicza przeciw Antoniemu Suliczyńskiemu o niwkę Koszykowską (zeznają Antoni Potokowicz i Kazimierz Młynarski)",
        "osoby_i_podmioty": "Wojciech Potokowicz; Antoni Suliczyński; Antoni Potokowicz (brat Wojciecha, świadek); Piotrowy Potokowicz; Kazimierz Młynarski (świadek)",
        "kwoty_podatki": "50 złp (niwka Koszykowska)",
        "opis_pozycji": "1) Interrogatoria Wojciecha Potokowicza przeciw Antoniemu Suliczyńskiemu: zeznają brat Antoni Potokowicz (o pertraktacjach dotyczących niwki Koszykowskiej za 50 złp i roli Piotrowego Potokowicza) oraz drugi świadek Kazimierz Młynarski. 2) Sprawa Antoniego Suliczyńskiego przeciw Wojciechowi Potokowiczowi o niwkę Koszykowską za 50 złp.",
        "transkrypcja": (
            "Sub eodem actu. Interrogatorya ex Parte Famati Adalberti Potokowicz Cons. antiq. Contra Famatum Antonium Suliczyński Stab. Cras.\n"
            "Testis Famatus Antonius Potokowicz... zeznał jako ten świadek słyszał od brata swego Wojciecha mówiąc poradzić w sprawie, przyszedł do mnie "
            "Suliczyński odkupić sobie niwkę Koszykowską ponieważ mamy na nię kupca, a świadek bratu swemu odpowiedział może się jak chce ale nie słyszał "
            "świadek ust Suliczyńskiego tylko z ust brata swego... y po tym Wojciech Potokowicz poszedłszy pieniądze oddał Sulikowi na niwkę... "
            "Piotrowy Potokowicz mówił... do rąk swego brata... w terminie mówiąc co nam po intromissyi y kosztach... więcej ten świadek nie zeznał.\n"
            "Testis Secundus Famatus Kazimierz Młynarski Hoc ipsum recognovit ut superius primus testis recognovit.\n"
            "Sub eodem actu. W sprawie przez Sławetnego Antoniego Suliczyńskiego Ł. K. aktora sprawy z jednej a pozwanego Sławet. Wojciecha Potokowicza "
            "Dawnego Raycy z drugiey a to racyone kupioney niwki Koszykowskiej którą kupił pozwany u aktora za złotych 50 [ciąg dalszy na fol. 91v]."
        ),
        "uwagi": "Paginacja 91; skany #188 i #189 stanowią dublet mikrofilmowy karty fol. 91r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 189,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 91r (pag. 91, dublet mikrofilmowy)",
        "data_rok": "1759",
        "data_szczegolowa": "23 V 1759",
        "kategoria": "Dublet mikrofilmowy karty fol. 91r (interrogatoria Potokowicza przeciw Suliczyńskiemu)",
        "osoby_i_podmioty": "Wojciech Potokowicz; Antoni Suliczyński; Antoni Potokowicz; Kazimierz Młynarski",
        "kwoty_podatki": "50 złp",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 91r (identyczny z klatką #188): zeznania Antoniego Potokowicza i Kazimierza Młynarskiego w sprawie niwki Koszykowskiej między Wojciechem Potokowiczem a Antonim Suliczyńskim.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 91r – zob. #188:] Interrogatorya ex Parte Famati Adalberti Potokowicz Cons. antiq. Contra Famatum Antonium "
            "Suliczyński Stab. Cras. Testis Famatus Antonius Potokowicz; Testis Secundus Famatus Kazimierz Młynarski. Sprawa Antoniego Suliczyńskiego "
            "przeciw Wojciechowi Potokowiczowi o niwkę Koszykowską za złotych 50."
        ),
        "uwagi": "Powtórna ekspozycja mikrofilmowa karty fol. 91r (dublet skanu #188).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 190,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 91v",
        "data_rok": "1759",
        "data_szczegolowa": "25 V 1759 (Feria 5ta post S. Joannis Nepomuceni)",
        "kategoria": "Dokończenie sprawy Suliczyńskiego z Potokowiczem; intromisja Antoniego Suliczyńskiego w niwkę Koszykowską za 50 złp",
        "osoby_i_podmioty": "Antoni Suliczyński; Wojciech Potokowicz; Szymon Krzeszowski (sąsiad i ławnik); Łukasz Krzeszowski (burmistrz); Jan Szubartowski (ławnik); Franciszek Barankiewicz; Adam Zadet [Zadka?]",
        "kwoty_podatki": "50 złp (niwka Koszykowska)",
        "opis_pozycji": "1) Dokończenie sprawy Suliczyńskiego z Potokowiczem (dylacja do poniedziałku na zgodę przez przyjaciół). 2) Intromisja z 25 V 1759 r. (Feria 5ta post Festum S. Joannis Nepomuceni) wyprowadzona przez Antoniego Suliczyńskiego w niwkę Koszykowską sprzedaną Wojciechowi Potokowiczowi za 50 złp (między miedzami Szymona Krzeszowskiego i sprzedawcy, przy Łukaszu Krzeszowskim, Janie Szubartowskim, Szymonie Krzeszowskim, Franciszku Barankiewiczu i Adamie Zadecie).",
        "transkrypcja": (
            "[Dokończenie z fol. 91r:] ...rzetelnie między temiż stronami była zgoda. Sąd nasz niniejszy obopólny zważywszy między temi stronami brony "
            "y składki płacenia... daie Dylacyą do poniedziałku następującego ażeby obie strony dokumentami... stawali... na przyjaciół ażeby obie strony "
            "wziąwszy sobie po przyjacielu ugodę między temiż uczynili zgodę...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnic. Feria 5ta post Festum Sancti Joannis Nepomuceni Martiris proxima anno Domini 1759 [25 V 1759].\n"
            "Intromissya wyprowadzona przez Sławetnego Antoniego Suliczyńskiego M. K. który przedał niwkę nazwaną Koszykowską Sławet. Wojciechowi Potokowiczowi "
            "M. K. za sumę złotych polskich 50 złotych z kosztami ta niwka leży między miedzami z jednej Sławet. Szymona Krzeszowskiego z drugiey strony Sławet. "
            "Antoniego Suliczyńskiego przedawcy... na tey intromissyi byli Sławet. Panowie Łukasz Krzeszowski B. K., Jan Szubartowski, Szymon Krzeszowski, "
            "Franciszek Barankiewicz, Adam Zadet [Zadka?] Ł. K."
        ),
        "uwagi": "Odwrocie skanu #188/#189; szczęśliwy finał sporu w postaci urzędowej intromisji za 50 złp.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 191,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 92r (pag. 92)",
        "data_rok": "1754",
        "data_szczegolowa": "6 V 1754 (Feria 2da ante S. Stanislai)",
        "kategoria": "Testimonium dla starozakonnego Irzaka Wydorowicza o spłacie 1500 złp długu Imci Panu Grabkowskiemu",
        "osoby_i_podmioty": "Irzak Wydorowicz (starozakonny obywatel kraśnicki); Grabkowski (Imci Pan); Bogucki (Imci Pan)",
        "kwoty_podatki": "1500 złp długu; 100 złp prowizji; 50 złp kwitu",
        "opis_pozycji": "Testimonium sądowe z 6 V 1754 r. (Feria 2da ante Festum S. Stanislai) wystawione dla starozakonnego Irzaka Wydorowicza obywatela kraśnickiego poświadczające, że z sumy 1500 złp należnej Imci Panu Grabkowskiemu pozostała tylko prowizja 100 złp, na którą Wydorowicz okazał kwit na 50 złp od Imci Pana Boguckiego.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnic. Feria Secunda ante Festum Sancti Stanislai Episcopi et Pontificis Anno 1754 [6 V 1754].\n"
            "Karta Roborowana w urzędzie naszym W. L. Ja niżej na podpisie daję te moie Testimonium starozakonnemu Irzakowi Wydorowiczowi obywatelowi kras. "
            "Jako on będąc winien złotych polskich 1500 Jmci Panu Grabkowskiemu... wypłacił rzetelnie ze wszystkim z którey sumy została prowizya zł 100 "
            "na które złotych 100 wyżej wyrażony Irzak dał nową kartę Jmci Panu Grabkowskiemu... aby Jmci Pan Grabkowski oddał kartę na tysiąc pięćset "
            "złotych temuż samemu Irzakowi y te złotych 100 powinien Irzak Wydorowicz wypłacić we dwóch ratach... w trzecim roku miał kwit na zł 50 "
            "od Jmci P. Boguckiego. Przyjechawszy do Kraśnika Jmci Pan Grabkowski upominał się o resztę pieniędzy od Irzaka Wydorowicza... [ciąg dalszy na fol. 92v]."
        ),
        "uwagi": "Paginacja 92; starszy wpis z maja 1754 r. dotyczący wielkiego kredytu kupieckiego (1500 złp).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 192,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 92v",
        "data_rok": "1759",
        "data_szczegolowa": "6 V 1754, 19 V i 21 V 1759",
        "kategoria": "Dokończenie testimonium dla Irzaka Wydorowicza (1754); manifestacja Wawrzyńca Wróbla przeciw Antoniemu Tryprakowi (1759)",
        "osoby_i_podmioty": "Irzak Wydorowicz; Grabkowski; Bogucki; Michał Ignacy Krzywicki (notariusz); Wawrzyniec Wróbel; Antoni Tryprak",
        "kwoty_podatki": "40 złp; 60 złp",
        "opis_pozycji": "1) Dokończenie testimonium z 1754 r. dla Irzaka Wydorowicza (kwit na 40/60 złp od Boguckiego) z własnoręcznym podpisem Michała Ignacego Krzywickiego. 2) Manifestacja z 19 V 1759 r. (Sabbato ante Ascensionis) Wawrzyńca Wróbla przeciw Antoniemu Tryprakowi o pobicie żony i córki na gruncie za wpuszczenie bydła i wołów w pszenicę. 3) Nagłówek roków z 21 V 1759 r.",
        "transkrypcja": (
            "[Dokończenie z fol. 92r:] ...oddać Irzakowi, w czym ja niżej wyrażony poszedłszy do P. Grabkowskiego upraszałem go ażeby oddał kwit złotych 40 "
            "tylko złot. 60 przyjął na co przystał według kwitu dawnego od Imci P. Boguckiego, na co dla lepszej wiary ręką własną podpisuję się:\n"
            "Michał Ignacy Krzywicki not. Cras. mpp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Die Sabatho ante Festum Ascensionis Domini 1759 anno [19 V 1759].\n"
            "Przed urzędem y aktami niniejszemi stanąwszy personaliter uciwy Wawrzyniec Wrubel P. K. solennie y jak naysolemniey manifestował y protestował "
            "przeciw uciwego Antoniego Trypraka P. K. oto jako ten manifestanta żonę y córkę na gruncie jego za... o ziemię uderzył tak dobrze że jak ma "
            "manifestanta żona y córka na rękach nakrupę... a to z racyi tey kłótni poszło że uciwy Antoni Tryprak bydło szkodę zrobił w pszenicy y jako "
            "z swoiey pracy manifestanta żona y córka woły zagnali na podworze swoie... iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Ascensionis Domini 1759 anno [21 V 1759]."
        ),
        "uwagi": "Autograf Michała Ignacego Krzywickiego przy dokończeniu wpisu z 1754 r. i przejście do maja 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 193,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 93r (pag. 93)",
        "data_rok": "1759",
        "data_szczegolowa": "21 V 1759",
        "kategoria": "Obdukcja Walentowej Kwietniowej; zeznanie Pawła Gatkowskiego z Urzędowa o sprzedaży placu i sadku Kazimierzowi Ćwiekowi",
        "osoby_i_podmioty": "Walentowa Rzędna [Jędrzejowa?] Kwietniowa (pracowita); Daca (z Przewłoki?); Piotr (ojciec i syn); Paweł Gatkowski [Białkowski?] (mieszczanin urzędowski); Kazimierz Ćwiek; Panek; siostra Pawła Gatkowskiego",
        "kwoty_podatki": "plac i sadek",
        "opis_pozycji": "1) Obdukcja ran pracowitej Walentowej Rzędnej [Jędrzejowej?] Kwietniowej (piersi skrwawione, ręce pobite kijem, podarta koszula i chustka) z oskarżeniem Dacy, matki i Piotrów ojca i syna. 2) Stawiennictwo sławetnego Pawła Gatkowskiego [Białkowskiego?] mieszczanina urzędowskiego, który sprzedał Kazimierzowi Ćwiekowi plac i sadek z zastrzeżeniem co do swojej ślepej siostry.",
        "transkrypcja": (
            "Obdukcya wyprowadzona przez Pracowitą Walentową Rzędną [Jędrzejową?] Kwietniową która przyszedłszy do urzędu naszego prezentowała rany "
            "swoie krwawe: naprzód na piersiach cała skrwawiona, uderzył trzy razy kijem, y strona jedna nabrzmiała, ręce obie skrwawione tudzież "
            "koszula szarpana, chustka y rantuch, do tego winę daie Dacy z Przewłoki [?] y Piotrom oycu y synowi.\n"
            "Sub eodem actu. Przed urzędem y aktami W. L. stanąwszy personaliter Sławet. Paweł Gatkowski [lub Białkowski?] mieszczanin urzędowski jako "
            "przedał uciwemu Kazimierzowi Ćwiekowi P. K. plac y sadek z gruszami... jako w sąsiedztwie... ale po śmierci... że jest ślepa na oboie oczy "
            "dlatego raczy wyrządzić... gdyż dla słabego zdrowia przedał... oświadczył się przed P. Panka... na dzień po jarmarku... ażeby nie miał krzywdy."
        ),
        "uwagi": "Paginacja 93; wzmianka o ślepej siostrze mieszczanina urzędowskiego Pawła Gatkowskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 194,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 93v",
        "data_rok": "1759",
        "data_szczegolowa": "21 V 1759",
        "kategoria": "Zapisanie obrony Wojciecha Gyszki; sprawa Wojciecha Hajduka i Grzegorza Madejskiego przeciw Wojciechowi Ćwiekowi o konie",
        "osoby_i_podmioty": "Wojciech Gyszka [Pyszka?]; Tomasz Młynarczyk; Matyasz Stark [Stach?]; Wojciech Hajduk (poddany Starosty); Grzegorz Madejski (brat, poddany Starosty); Wojciech Ćwiek",
        "kwoty_podatki": "3 złp na konia",
        "opis_pozycji": "1) Stawiennictwo Wojciecha Gyszki [Pyszki?] przed Tomaszem Młynarczykiem i Matyaszem Starkiem [Stachem?]. 2) Sprawa z 21 V 1759 r. pracowitych Wojciecha Hajduka i Grzegorza Madejskiego (braci, poddanych Imci Pana Starosty) przeciw Wojciechowi Ćwiekowi o kupno koni i kobyły podczas jarmarku: sąd nakazuje zapłacić 3 złp i pozostawić konia w areszcie.",
        "transkrypcja": (
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Wojciech Gyszka [Pyszka?] P. K. uprosił sobie... przy tym byli "
            "uciwi Tomasz Młynarczyk Przedmieszczanin, Matyasz Stark [Stach?] P. K.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Ascensionis Domini 1759 [21 V 1759].\n"
            "W sprawie przez Pracowitych Wojciecha Hayduka y Grzegorza Madeyskiego braci poddanych W. Jmci Pana Starosty... z jednej strony a pozwanego "
            "uciwego Wojciecha Ćwieka P. K. z drugiey a to racyone konia y kobyły kupionych podczas jarmarku lubo tak... że to konie były... "
            "ale y aktor Wojciech Hayduk przyznał się przed sądem naszym że... drugi zaś aktor Grzegorz Madeyski... pozwany stawiając w obronie swoiey "
            "tak powiedział... Sąd niniejszy nakazuje ażeby pozwany konia odebrał... a aktor Grzegorz Madeyski... pozwanemu złot. 3, a konie strony "
            "[ciąg dalszy na fol. 94r]."
        ),
        "uwagi": "Sprawa targowa z jarmarku kraśnickiego między poddanymi starostwa a mieszczaninem Wojciechem Ćwiekiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 195,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 94r (pag. 94)",
        "data_rok": "1759",
        "data_szczegolowa": "21 V 1759",
        "kategoria": "Rekwizycja Kasztelana Kryńskiego o zbiegłych poddanych; intromisje Piotra Tokarza i Józefa Jardzika",
        "osoby_i_podmioty": "Wojciech Ćwiek; Grzegorz Madejski; Kasztelan Kryński Sławnyński [?]; Łabik Aronowicz (zbiegły); Jan Ogrodniczek (zbiegły); Józef Kuchtak (zbiegły); Piotr Tokarz (młodzian); Kazimierz Tokarski; Andrzej Gajczyk; Piotr Kilianek; Antoni Pyszka; Łukasz Krzeszowski; Jan Szubartowski; Szymon Krzeszowski; Adam Zadet [Zadka?]; Józef Jardzik; Antoni Kuleszowski [Pilaszkiewicz?]",
        "kwoty_podatki": "50 złp (ćwierć roli)",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie o konie. 2) Rekwizycja Wielmożnego Pana Kasztelana Kryńskiego Sławnyńskiego [?] w sprawie zbiegłych poddanych z rusi: Łabika Aronowicza (w zielonym żupanie), Jana Ogrodniczka i Józefa Kuchtaka (w niebieskiej barwie). 3) Intromisja młodziana Piotra Tokarza w całą ćwierć roli kupioną od Kazimierza Tokarskiego za 50 złp (między miedzami Andrzeja Gajczyka, Piotra Kilianka i Antoniego Pyszki). 4) Intromisja Józefa Jardzika przy tymże urzędzie.",
        "transkrypcja": (
            "[Dokończenie z fol. 93v:] ...pozwany ma wziąć do siebie y trzymać do czasu... poki nie nastąpi decyzya sądowa.\n"
            "Sub eodem actu. Zaszła rekwizycia od Wiel. Imci Pana Kasztelana Kryńskiego Sławnyńskiego [?] któremu Łabik Aronowicz uciekł... "
            "w żupanie zielonym, gacki złote... Jan Ogrodniczek w niebieskiey barwie, Jozef Kuchtak w niebieskiey barwie młodzi ludzie z wsi Trzydnika [Rzeczycy], "
            "w której materyi Imość zaniosł skargę jeżeliby tych dezerterów poimać przy wyrażeniu Imci Pana... żeby wydać.\n"
            "Sub eodem actu. Intromissya wyprowadzona przez uciwego Piotra Tokarza młodziana który kupił ćwierć całą od uciwego Kazimierza Tokarskiego "
            "miesz. kras. za sumę złotych polskich 50 z kosztami która ćwierć leży między miedzami z jednej Andrzeja Gayczyka [Piotra Kilianka], "
            "z drugiey Antoniego Pyszki. Na tey intromissyi byli Sławet. Panowie Łukasz Krzeszowski, Jan Szubartowski, Szymon Krzeszowski, Adam Zadet [Zadka?] Ław. Kras.\n"
            "Sub eodem actu. Na intromissyi uciwego Jozefa Jardzika byli ciż sami: Antoni Kuleszowski [Pilaszkiewicz?] P. K., Jan Szubartowski, "
            "Szymon Krzeszowski, Adam Zadet [Zadka?] Ław. Kras."
        ),
        "uwagi": "Paginacja 94; list gończy ('rekwizycia') kasztelana z opisem ubioru zbiegłych poddanych.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 196,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 94v",
        "data_rok": "1759",
        "data_szczegolowa": "21 V 1759",
        "kategoria": "Sprawa Wawrzyńca Pilaszkiewicza przeciw Grzegorzowi Pilaszkiewiczowi; manifestacja Pawła Gatkowskiego przeciw Kazimierzowi Ćwiekowi",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz; Paweł Gatkowski [Białkowski?]; Kazimierz Ćwiek",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Sprawa Wawrzyńca Pilaszkiewicza przeciw sławetnemu Grzegorzowi Pilaszkiewiczowi o wcześniejsze skargi przed sądem (dylacja do piątku). 2) Manifestacja sławetnego Pawła Gatkowskiego mieszczanina urzędowskiego przeciw Kazimierzowi Ćwiekowi, który nie zapłacił za kupiony plac i chatkę oraz uciekł przed sądem do dworu.",
        "transkrypcja": (
            "Sub eodem actu. W sprawie przez uciwego Wawrzyńca Pilaszkiewicza P. K. aktora sprawy z jednej a pozwanego Sławet. Grzegorza Pilaszkiewicza "
            "P. K. z drugiey a to racyone różnych przed sądem skarg... Sąd nasz niniejszy obopólny zważywszy wszelkie circumstancye daie Dylacyą "
            "do piątku następującego ażeby obie strony inkwizycyami... stawali dokumentami...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Sławet. Paweł Gatkowski [Białkowski?] m. u. solennie "
            "y jak naysolemniey manifestował się y protestował przeciw uciwego Kazimierza Ćwieka P. K. który przedawszy plac manifestantowi jako po sąsiedzku... "
            "za manifestantem uważając że tak bez chatki na obie oczy nie widzi... y gdy przyszło do urzędu naszego protestował się y dał rękę... "
            "manifestant trzy dni tutaj tenże czekając decyzyi y zgody, a tenże uciwy Kazimierz Ćwiek nie stanął do sądu y przeciw prawu uczynił się "
            "do dworu udał... [ciąg dalszy na fol. 95r]."
        ),
        "uwagi": "Odwrocie skanu #195; ciąg dalszy manifestacji Gatkowskiego na skanie #197.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 197,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 95r (pag. 95)",
        "data_rok": "1759",
        "data_szczegolowa": "22 V 1759 (Feria 3tia ante Ascensionis)",
        "kategoria": "Manifestacja starozakonnej Heleny po Herszku przeciw Piotrowej Potokowiczowej; libertacja podatkowa Grzegorza Wolaka",
        "osoby_i_podmioty": "Paweł Gatkowski; Kazimierz Ćwiek; Helena [Helka?] (starozakonna wdowa po Herszku); Herszek (zmarły mąż); Piotrowa Potokowiczowa; Grzegorz Wolak; Jan Łysy [?]; Adam Zadet [Zadka?] (ławnik)",
        "kwoty_podatki": "zwolnienie od podatków miejskich na 1 rok (tylko skarbowe)",
        "opis_pozycji": "1) Dokończenie manifestacji Pawła Gatkowskiego przeciw Kazimierzowi Ćwiekowi. 2) Manifestacja z 22 V 1759 r. (Feria 3tia ante Ascensionis) starozakonnej Heleny [Helki?] wdowy po Herszku przeciw Piotrowej Potokowiczowej o uderzenie w gębę i spuchnięcie lewej twarzy. 3) Libertacja podatkowa dla Grzegorza Wolaka na cały rok (zwolnienie od wszelkich miejskich podatków i ciężarów dworskich z obowiązkiem opłaty wyłącznie podatków skarbowych) przy Janie Łysym i ławniku Adamie Zadecie.",
        "transkrypcja": (
            "[Dokończenie z fol. 94v:] ...w którey materyi manifestant maiąc tak krzywdę y do prawnych kosztów przyprowadziwszy... iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia ante Festum Ascensionis Domini 1759 [22 V 1759].\n"
            "Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Starozakonna Helena [lub Helka?] wdowa po niegdy Herszku solennie "
            "y jak naysolemniey manifestowała się y protestowała przeciw uciwey Piotrowey Potokowiczowey która manifestantkę nie mając żadney racyi "
            "uderzyła w gębę tak że twarz lewa napuchła y zsiniała... iterum manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Grzegorz Wolak P. K. uprosił sobie libertacyą na rok cały "
            "y niedziele 6 którego uwalniamy od wszelkich podatków mieyskich y ciężarów dworskich tylko skarbowe... y kratki... odprawić powinien, "
            "przy tey libertacyi byli uciwy Jan Łysy [?] y Sławetny Adam Zadet [Zadka?] Ławnik Kras."
        ),
        "uwagi": "Paginacja 95; ciekawa roczna libertacja podatkowa dla Grzegorza Wolaka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 198,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 95v",
        "data_rok": "1759",
        "data_szczegolowa": "22 V 1759",
        "kategoria": "Dekret w sprawie Pawła Gatkowskiego przeciw Kazimierzowi Ćwiekowi o szkapę sprzedaną na jarmarku",
        "osoby_i_podmioty": "Paweł Gatkowski [Białkowski?]; Kazimierz Ćwiek",
        "kwoty_podatki": "1 złp 15 gr (do zapłaty za szkapę); 3 grzywny powodowi; 3 grzywny sądowi",
        "opis_pozycji": "Wyrok z 22 V 1759 r. w sprawie Pawła Gatkowskiego mieszczanina urzędowskiego przeciw Kazimierzowi Ćwiekowi o sprzedaż szkapy podczas jarmarku i zapłatę: sąd skazuje Kazimierza Ćwieka za niedotrzymanie słowa i nieposłuszeństwo wobec sądu na 3 grzywny powodowi, 3 grzywny sądowi, zwrot 1 złp 15 gr oraz klaczy.",
        "transkrypcja": (
            "Sub eodem actu. W sprawie przez Sławet. Pawła Gatkowskiego mieszczanina urzędowskiego aktora sprawy z jednej a pozwanego uciwego "
            "Kazimierza Ćwieka P. K. z drugiey racyone szkapy przedaney podczas jarmarku. Lubo aktor stawił się przed sądem naszym... y drugiego dnia... "
            "a pozwany stawiając w obronie swoiey... gdy będąc wołany do sądu pytany czy kobyłę czy klacz przedał... powiedział że za taką bestyą "
            "przysięgać nie będę... Sąd niniejszy obopólny zważywszy wszelkie okoliczności nakazuie ażeby pozwany za prawne koszta y omieszkanie aktorowi "
            "ma dać grzywien trzy, sądowi per mediam... za niedotrzymanie słowa... także aktorowi zł 1 y gro. 15 dać powinien y klacz którą przedał "
            "odebrać powinien... [ciąg dalszy na fol. 96r]."
        ),
        "uwagi": "Dokończenie dekretu na skanie #199.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 199,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 96r (pag. 96)",
        "data_rok": "1759",
        "data_szczegolowa": "22 V 1759",
        "kategoria": "Dokończenie dekretu przeciw Kazimierzowi Ćwiekowi; manifestacja Stanisława Pilaszkiewicza przeciw bratu Wawrzyńcowi",
        "osoby_i_podmioty": "Kazimierz Ćwiek; Paweł Gatkowski; Stanisław Pilaszkiewicz; Wawrzyniec Pilaszkiewicz (brat rodzony); Grzegorz Pilaszkiewicz (ojciec)",
        "kwoty_podatki": "7 grzywien magistratowi; 20 złp schedy ojcowskiej",
        "opis_pozycji": "1) Dokończenie dekretu przeciw Kazimierzowi Ćwiekowi (dodatkowe 7 grzywien magistratowi i 1 dzień w wieży za nieposłuszeństwo). 2) Manifestacja Stanisława Pilaszkiewicza przeciw rodzonemu bratu Wawrzyńcowi Pilaszkiewiczowi o wyzwiska wobec żony w gospodzie ('ty kurwo') oraz spór o 20 złp schedy ojcowskiej i podział pola z ojcem.",
        "transkrypcja": (
            "[Dokończenie z fol. 95v:] ...y za nieposłuszeństwo zaś y przymówienie prawa... dać Jurysdykcyi grzywien 7, Magistratowi y w wieży ma siedzieć "
            "dzień jeden po przeczytanym Dekrecie... y według dekretu wszystkich pieniędzy pozwany nie oddał... aktor kontentował się Dekretem y na cały "
            "urząd podpisał się y nigdzie nie apelował.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Stanisław Pilaszkiewicz P. K. solennie y jak naysolemniey "
            "manifestował się y protestował przeciw uciwego Wawrzyńca Pilaszkiewicza brata swego oto jako bez żadney racyi manifestanta żonę w gospodzie "
            "nieuczciwemi słowy szkalował mówiąc te słowa: ty kurwo... a do tego ma niemały żal że gdy po matce naszej wziąwszy pieniądze od ojca swego... "
            "ojca swego nie szanuje, gdzie ojciec naznaczył po złotych 20... a bracia rodzeni wzięli y na swoy pożytek obrócili, y do tego na czynszowym "
            "polu [ciąg dalszy na fol. 96v]."
        ),
        "uwagi": "Paginacja 96; ciąg dalszy manifestacji Stanisława Pilaszkiewicza na skanie #200.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 200,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 96v",
        "data_rok": "1759",
        "data_szczegolowa": "22–23 V 1759 (Feria 4ta in Vigilia Ascensionis)",
        "kategoria": "Dokończenie manifestacji Stanisława Pilaszkiewicza; plenipotencja Pawła Gatkowskiego dla Jana Piestawskiego; nagłówek z 23 V 1759 r.",
        "osoby_i_podmioty": "Stanisław Pilaszkiewicz; Wawrzyniec Pilaszkiewicz; Paweł Gatkowski [Białkowski?]; Jan Piestawski; Kazimierz Ćwiek; Jan Szubartowski; Szymon Marszałkowski",
        "kwoty_podatki": "6 złp (na wino); 20 gr",
        "opis_pozycji": "1) Dokończenie manifestacji Stanisława Pilaszkiewicza przeciw bratu Wawrzyńcowi o zajęcie zagonu w polu i wydatek 6 złp i 20 gr. 2) Plenipotencja/kwitacja sławetnego Pawła Gatkowskiego mieszczanina urzędowskiego dla sławetnego Jana Piestawskiego mieszczanina kraśnickiego (podpis krzyżykiem). 3) Wpis o Kazimierzu Ćwieku z udziałem Jana Szubartowskiego i dawnego Szymona Marszałkowskiego. 4) Nagłówek roków z 23 V 1759 r. (Feria 4ta in Vigilia Ascensionis Domini).",
        "transkrypcja": (
            "[Dokończenie z fol. 96r:] ...polu brat moy Wawrzyniec zasiadł prosem, którego manifestant prosił ażeby ustąpił a Wawrzyniec gotowy jest "
            "zostać... do tego manifestant... na pilną potrzebę dał zł 6 y 20 gr... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter Sławet. Paweł Gatkowski mieszczanin urzędowski zeznał "
            "według Dekretu swoiey sprawiedliwości jako nie dochowawszy żadney peremptoryi y żadney satysfakcyi... daie plenipotencyą Sławet. Janowi "
            "Piestawskiemu miesz. kras. ażeby tey sprawy atentował... jako nie umiejący pisać znakiem krzyża świętego stwierdza:\n"
            "Paweł Gatkowski (+).\n"
            "Sub eodem actu. Uciwego Kazimierza Ćwieka niegodziwy... wydał Sławet. Jan Szubartowski Ł. K. jako siostrę swoją wyposażył... "
            "stało się za Sławet. Szymona Marszałkowskiego.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta in Vigilia Ascensionis Domini 1759 [23 V 1759]."
        ),
        "uwagi": "Zamyka Partię 8 na karcie fol. 96v z podpisem krzyżykiem Pawła Gatkowskiego.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25
data.extend(new_scans)
assert len(data) == 200

with open("main_data_j24_part8.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part8.json, liczba rekordów:", len(data))
