import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part9.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 201,
        "pagina": "fol. 98v",
        "data_rok": "1760 (6 II)",
        "osoby_i_podmioty": "Jan Śliwa [Jan Śliski?] (Aktor); Józef Nowak (Uczciwy opiekun ojca); Józef Nowak (Uczciwy przedmieszczanin, aktor); Jan Ćwich (Uczciwy teść, pozwany)",
        "kategoria": "Dylacja / Sprawa o ćwierć pola",
        "opis_sprawy": "Dokończenie sprawy Jana Śliwy (dylacja do poniedziałku; do tego czasu Józef Nowak ma utrzymywać ojca). Poniżej sprawa Józefa Nowaka przeciw teściowi Janowi Ćwichowi o ćwierć pola, którą aktor kupił za własne pieniądze i opłacał ze skarbowego przez 5 lat (ciąg dalszy na fol. 99r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 98v]\n"
            "...ten świat się wybieraicy, y do tego komplanacyo w aktach naszych zapisano u ktory Sąd nasz dubium ma, dla ktorey racyi nakazuie dylacyo do poniedziałku następuiącego ażeby pozwani przed Sąd nasz stawali komplanacyo y oraz kto komplanacyo po obstał y oyca swego pozwani sustentować do terminu naznaczonego nie kłucąc się y do tego obie strony bez pozwu stawać pokiey, poniewasz Jozef Nowak według dylacyi wziął oyca y sustentował do dnia dzisieyszego w niczym nie szkodendo.\n"
            "Sub eodem actu\n"
            "W sprawie przez uczciwego Jozefa Nowaka aktora sprawy z iedney, a uczciwego Jana Ćwicha oyca żony swoiey, iako się aktor skarżył przed Sądem naszym że za sobie ćwierć pola kupił y z tey ćwierci czyn z skarbowego wypłacał y przez ciężary odprawował iako y ociec sam przyznał że rzetelnie zapłacił y zadosyć uczynił przed Sądem naszym y z pięcio lat czynsze zebrał y nic się w niczym nie dołożył po tym tak uczynił iako y w innych powinnościach. Sąd nasz uważywszy między stronami kontrowersyo nakazuie ażeby..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 202,
        "pagina": "fol. 99r",
        "data_rok": "1760 (7 II)",
        "osoby_i_podmioty": "Józef Nowak (Aktor); Jan Ćwich (Ojciec żony, pozwany); Wojciech Wiatrek [Wojciech Wiatr] (Uczciwy przedmieszczanin kraśnicki, poszkodowany)",
        "kategoria": "Dekret o pole / Obdukcja pobicia",
        "opis_sprawy": "Dokończenie dekretu w sprawie Józefa Nowaka z Janem Ćwichem (aktor ma trzymać ćwierć pola jako własny zakup, lecz z miłosierdzia powinien utrzymywać ojca poza kosztami pogrzebu). Poniżej wpis z czwartku po Oczyszczeniu NMP (7 II 1760 r.): początek obdukcji Wojciecha Wiatrka z ranami pod lewym okiem, na nosie, jagodzie i brodzie (ciąg dalszy na fol. 99v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 99r]\n"
            "...ażeby aktor trzymał ćwierć pola poniewasz sobie za własne pieniądze kupił y jego prawdziwym Sąd nasz uznał sukcessorem, lubo by ociec za niewdzięczność powinien by być karany ale na jego interes y sieroctwo uważa, y dlatego w żadne pretensye, oprócz pogrzebu wniść y oyca ile można sustentować powinien z miłosierdzia.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 5ta post Festum Purificationis B[eatae] V[irginis] Mariae 1760.\n"
            "Obdukcyia uczciwego Woyciecha Wiatrka P[rzedmieszczanina] K[raśnickiego], ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe y sine, naprzod pod lewym okiem na nosie zdrap krwawy długością na puł cala dużego, pod tym zdrapem raz mały krwawy, na teyże stronie na iagodzie raz od siekiery krwawy długością na cal wielki, pod nosem na teyże stronie zdrap krwawy na pół cala małego długością y szerokością, na końcu nosa na teyże stronie zdrap krwawy, pod iagodą zdrap-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 203,
        "pagina": "fol. 99v",
        "data_rok": "1760 (7 II)",
        "osoby_i_podmioty": "Wojciech Wiatrek [Wojciech Wiatr] (Poszkodowany); Joachim Karabasz [Joachim Karabacz?] (Uczciwy przedmieszczanin kraśnicki, obwiniony)",
        "kategoria": "Obdukcja pobicia (wzajemna)",
        "opis_sprawy": "Dokończenie obdukcji Wojciecha Wiatrka (zdrapy na brodzie, garle, karku, zsiniała lewa twarz, rana na dużym palcu prawej ręki; wina na Joachima Karabasza). Poniżej obdukcja Joachima Karabasza przedmieszczanina kraśnickiego (rany na czole, nosie i lewej stronie; ciąg dalszy na fol. 100r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 99v]\n"
            "...pow małych dwa a ieden duży długością y szerokością na puł cala, na brodzie na teyże stronie zdrap od pazurow krwawy długością na członku jednym, na garle na teyże stronie zdrap krwawy od pazurow długością na członku małym, na drugiey stronie prawey razow 6 krwawych małych, na głowie raz krwawy długością y szerokością na calu małym długością na dużym, na lewey stronie nad okiem y pod okiem zdrap krwawy ieden długością na członku małym, pod pierśią razow krwawych dwa, na karku razow krwawych małych dwa, twarz lewa skrwawiona y napuchła, na głowie fatyguie, na prawey ręce raz krwawy mały na palcu dużym, winę daiąc uczciwemu Jachimowi Karabaszowi Przedmieszczaninowi Kraśni[ckiemu].\n"
            "Sub eodem actu\n"
            "Obdukcyia uczciwego Joachima Karabasza Przed[mieszczanina] Kraśni[ckiego], ktory przyszedłszy do Urzędu naszego prezentował rany swoie sine y krwawe, naprzod na czole zdrap krwawy ieden na calu małym, zdrapow małych dwa krwawych, na nosie zdrap krwa-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 204,
        "pagina": "fol. 100r",
        "data_rok": "1760 (8 II)",
        "osoby_i_podmioty": "Joachim Karabasz [Joachim Karabacz?] (Poszkodowany); Wojciech Wiatrek [Wojciech Wiatr] (Obwiniony); Jan Szubertowski (Sławetny ławnik kraśnicki); Antoni Pilaszkiewicz (Sławetny ławnik); Szymon Pniewowski (Sławetny ławnik kraśnicki); Herszko Szymonowicz (Starozakonny ziemski lubelski, aktor); Adamowa Tokarczykowa (Uczciwa pozwana)",
        "kategoria": "Obdukcja pobicia / Sprawa o chusty",
        "opis_sprawy": "Dokończenie obdukcji Joachima Karabasza (wina na Wojciecha Wiatrka, przy ławnikach Janie Szubertowskim, Antonim Pilaszkiewiczu i Szymonie Pniewowskim). Poniżej wpis z piątku po Oczyszczeniu NMP (8 II 1760 r.): sprawa starozakonnego Herszka Szymonowicza ziemskiego lubelskiego przeciw Adamowej Tokarczykowej o zginione dwie chusty (72 złt vs 40 złt; ciąg dalszy na fol. 100v).",
        "kwoty_i_podatki": "72 złt (roszczenie); 40 złt (uznana wartość)",
        "transkrypcja": (
            "[fol. 100r]\n"
            "...na calu jednym długością, na lewey stronie zdrapow krwawych małych 5, na prawey stronie razow bardzo zdrapanych nie dobrze, ramię lewe napuchłe, na głowie y kark fatyguie winę daiąc uczciwemu Woyciechowi Wiatrowi P[rzedmieszczaninowi] K[raśnickiemu], na tey obdukcyi byli Sławetni Mężowie Jan Szubertowski, Antoni Pilaszkiewicz, Szymon Pniewowski Ław[nicy] Kraś[niccy], na prawey ręce raz krwawy ieden.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 6ta post Festum Purificationis B[eatae] V[irginis] Mariae 1760 Anno.\n"
            "W sprawie przez Starozakonnego Herszka Szymonowicza ziemskiego Lubelskiego aktora sprawy z iedney, a pozwaney Uczciwey Adamowey Tokarczykowey z drugiey, a to racyą zginionych chust dwoch iakoby aktorka miała dać sztuk 72 o co się aktorka skarżyła, a pozwana stawaiąc w obronie swoiey przysięgać gotowa że nie wzięła tylko 40, Sąd nasz Woytowski Ławniczy uważywszy wszelkie cyrkumstancye nakazuie ażeby pozwana od-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 205,
        "pagina": "fol. 100v",
        "data_rok": "1760 (9 II)",
        "osoby_i_podmioty": "Herszko Szymonowicz (Aktor); Adamowa Tokarczykowa (Pozwana); Chabaś Ickowicz [Chabaś Jerkowicz?] (Starozakonny aktor); Joachim Karabasz [Joachim Karabacz?] (Pozwany); Jakubowa Wróblowa [Jakubowa Wrublowa] (Uczciwa mieszczka kraśnicka, poszkodowana)",
        "kategoria": "Dekret / Sprawa o dług / Obdukcja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Herszka Szymonowicza (przysięga pozwanej wyznaczona na poniedziałek). Poniżej sprawa starozakonnego Chabasia Jerkowicza przeciw Joachimowi Karabaszowi o 16 złt wziętych pieniędzy (dylacja do poniedziałku). Poniżej wpis z soboty po Oczyszczeniu NMP (9 II 1760 r.): początek obdukcji Jakubowej Wróblowej mieszczki kraśnickiej (ciąg dalszy na fol. 101r).",
        "kwoty_i_podatki": "16 złt (dług)",
        "transkrypcja": (
            "[fol. 100v]\n"
            "...przysięgała w te rotę iakom ia więcey nie wzięła od aktora tylko chust 40 nie więcey, y ta przysięga naznacza Sąd nasz na dzień poniedziałkowy ażeby stanęła bez pozwu, także aktor powinien stanąć y słuchać, powinien obie strony kontentować się Dekretem.\n"
            "Sub eodem actu\n"
            "W sprawie przez Starozakonnego Chabasia Jerkowicza aktora sprawy z iedney, a z drugiey strony Joachima Karabasza P[rzedmieszczanina] K[raśnickiego], a to racyą wziętych pieniędzy złot 16, o co się upomina aktorem być słusznie y potym na aktora złość i z nim nie poiechał. Sąd nasz uważywszy między stronami cyrkumstancye daie dylacyą do poniedziałku następuiącego ażeby obie strony porachowały się dobrze rzetelnie bez pozwu stawali na termin następuiący.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Die Sabatho post Festum Purificationis B[eatae] V[irginis] Mariae Anno 1760.\n"
            "Obdukcyia uczciwey Jakubowey Wrublowey M[ieszczki] K[raśnickiej], ktora przyszedłszy do Urzędu naszego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 206,
        "pagina": "fol. 101r",
        "data_rok": "1760 (9 II)",
        "osoby_i_podmioty": "Jakubowa Wróblowa [Jakubowa Wrublowa] (Mieszczka kraśnicka, poszkodowana); Wawrzyniec Wróbel [Wawrzyniec Wrubel] (Uczciwy przedmieszczanin kraśnicki); Żona Wawrzyńca Wróbla (Poszkodowana); Antoni Suliczyński (Sławetny ławnik kraśnicki); Franciszka Rogulczanka (Panna, poszkodowana)",
        "kategoria": "Obdukcja pobicia",
        "opis_sprawy": "Dokończenie obdukcji Jakubowej Wróblowej oraz żony Wawrzyńca Wróbla (liczne siniaki i zdrapy na ramieniu i łopatce, w obecności ławnika Antoniego Suliczyńskiego). Poniżej początek obdukcji panny Franciszki Rogulczanki (zbita i posiniaczona prawa ręka od ramienia po łokieć; ciąg dalszy na fol. 101v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 101r]\n"
            "...naszego prezentowała rany swoie krwawe y sine: naprzod na lewey stronie zdrapow dwa krwawych po członku jednym, na prawym ramieniu raz zbity y krwią zaszły y zasiniały długością na członkow dwa szerokością na trzy, na łopatce lewey raz zbity krwią zaszły y zasiniały długością na członkow trzy dużych, szerokością na członka jednego, na ramieniu lewym raz zbity zasiniały, y krwią zaszły długością y szerokością na członku jednym winy nie daie, uczciwemu Wawrzyńcowi Wrublowi Przed[mieszczaninowi] Kraśn[ickiemu] y żona jego także narzekała na biodra zbite y pięć członki, przy tey obdukcyi był Sławet[ny] Antoni Suliczyński Ławnik y do tego przy pobiciu zadano że iest psiego narodu.\n"
            "Sub eodem actu\n"
            "Obdukcyia Franciszki Rogulczanki Panny, ktora przyszedłszy do Urzędu naszego prezentowała rany swoie krwawe y sine: naprzod prawa ręka od ramienia po sam łokieć zbita, zasiniała y krwią zaszła y napuchła, pod łokciem także..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 207,
        "pagina": "fol. 101v",
        "data_rok": "1760 (14 II)",
        "osoby_i_podmioty": "Franciszka Rogulczanka (Panna, poszkodowana); Stanisław Pelach [Stanisław Pilaszkiewicz?] (Uczciwy obwiniony); Józef Nowak (Uczciwy płacący); Jan Ćwich (Uczciwy kwitujący, podpis krzyżykiem); Szymon Pniewowski (Sławetny ławnik kraśnicki)",
        "kategoria": "Obdukcja pobicia / Kwitacja",
        "opis_sprawy": "Dokończenie obdukcji Franciszki Rogulczanki (wina na żonę Stanisława Pelacha [Pilaszkiewicza?]). Poniżej kwitacja Jana Ćwicha (+) z odbioru 2 zł 23 gr od Józefa Nowaka za robotę przy ławniku Szymonie Pniewowskim. Poniżej nagłówek sesji z czwartku przed św. Walentym (14 II 1760 r.).",
        "kwoty_i_podatki": "2 złt 23 gr (kwitacja)",
        "transkrypcja": (
            "[fol. 101v]\n"
            "...także raz sini krwią zaszły y napuchły prawie cała ręka spuchła, na lewey ręce od ramienia do samego łokcia z karkiem zasiniała, y krwią zaszła y napuchła, winę daiąc uczciwego Stanisława Pelacha [Pilaszkiewicza?] żonie iako tego pobicia była przyczyną.\n"
            "Sub eodem actu\n"
            "Uczciwy Jozef Nowak rzecz uczciwego Jana Ćwicha zapłacił pieniężmi za robotę za ktorą pretensyą sobie urosił y przed Sądem naszym na Szymona rybka wyżej według dobrey zgody odebrał złot 2 gro 23 y iako żadney pretensyi dotychczas nie ma do iednego kresu wygranego znakiem krzyża świętego utwierdza:\n"
            "Jan Ćwicha (+)\n"
            "Przy tey zgodzie był Sławet[ny] Szymon Pniewowski Ławn[ik] Kraśni[cki].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 5ta ante Festum Sancti Valentini Martiris Anno Domini 1760."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 208,
        "pagina": "fol. 102r",
        "data_rok": "1760 (14 II)",
        "osoby_i_podmioty": "Jan Pachołek (Pachołek miejski kraśnicki, poszkodowany); Mateusz Cieślak (Obwiniony o pobicie); Matyasz Cieślak (Mąż żony); Żona Matyasza Cieślaka (Sprawczyni bicia żydówki); Żydówka popłowa (Wdowa, poszkodowana); Andrzej Łęcki (Pielgrzym z Radomyśla Wielkiego, manifestant); Andrzej Posuchowski (Towarzysz z Radomyśla Wielkiego); Paweł Gruszczyński (Sługa ks. kanonika Jaślańskiego, z Warszawy); Ksiądz Kanonik Jaślański (Duchowny)",
        "kategoria": "Obdukcja pobicia / Sprawa pielgrzymów",
        "opis_sprawy": "Obdukcja pachołka miejskiego Jana (pobity podczas bicia Żydów w nocy przez Mateusza Cieślaka; również żona Matyasza Cieślaka zbiła żydówkę wdowę popłową o zginione postronki). Poniżej relacja pielgrzymów z Radomyśla Wielkiego: Andrzeja Łęckiego i Andrzeja Posuchowskiego o kłótni na jarmarku św. Walentego z Pawłem Gruszczyńskim z Warszawy (sługą ks. kanonika Jaślańskiego), który pobił Łęckiego (ciąg dalszy na fol. 102v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 102r]\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Jan Pachołek miasta Kraśnika solenie y iak naysole[mniey] prezentował rany swoie krwawe y rękę lewą skaleczoną, kożuch na ramieniu skrwawiony, zdarty y ramię nie słabe rozdarte, także w nocy bił Żydow w rezydencyi, woyta w domu nie respektuiąc na Pana Boga. Woyt Mateusz Cieślak krzywdnicki także żydowkę wdowę popłową żona Matyasza Cieślaka biła rany w nocy na mieście, poniewasz teyże żydówce zginęło łóżek kilka postronkow.\n"
            "Sub eodem actu\n"
            "Peregrinat Andrzey Łęcki przechodzący przez miasto Kraśnik z towarzyszem swoim Andrzeiem Posuchowskim z miasta Radomyśla Wielkiego rodem pod czas jarmarku na Święto ś[w.] Walentego męczennika, osobliwie Andrzey Posuchowski porwał chultaya nie chędogiego na imię Pawła Gruszczyńskiego rodem z Warszawy, ktory służył u Jegomości X[iędza] Kanonika Jaślańskiego, którego okradł y wyraźnie w Urzędzie naszym temuż wymawiano, y wyży wyrażonego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 209,
        "pagina": "fol. 102v",
        "data_rok": "1760 (15 II)",
        "osoby_i_podmioty": "Andrzej Łęcki (Pielgrzym, podpis); Andrzej Posuchowski (Towarzysz, podpis krzyżykiem); Paweł Gruszczyński (Skazany na grzywny); Starosta Lubelski (JWP wystawiający dyspozycję); Stuski (WJMP Łowczy Lubelski)",
        "kategoria": "Dekret / Dyspozycja Starosty Lubelskiego",
        "opis_sprawy": "Dokończenie sprawy pielgrzymów (Gruszczyński za pobicie i wytarganie za czuprynę Andrzeja Łęckiego ma dać 2 grzywny po połowie sądowi i poszkodowanemu; podpisy Andrzeja Łęckiego i Andrzeja Posuchowskiego). Poniżej wpisana dyspozycja JWP Starosty Lubelskiego do wójta kraśnickiego nakazująca wydanie poddanego z przedmieścia dla WJMP Stuskiego Łowczego Lubelskiego z żoną, dziećmi i dobytkiem (ciąg dalszy na fol. 103r).",
        "kwoty_i_podatki": "2 grzywny (sądowi i staruszkowi per medium)",
        "transkrypcja": (
            "[fol. 102v]\n"
            "...Andrzeia Łęckiego tenże pobił y skrwawił y za czuprynę targał, za to penę sądową otrzymał, poniewasz powinien dać temuż staruszkowi grzywnę dwie sądowi przez połowę, na co dla lepszey wiary ręce sami wyży wyrażeni:\n"
            "Andrzy Łęcki\n"
            "nie umiejący pisać Andrzey Posuchowski znak krzyża Świętego kładzie (+)\n"
            "Sub eodem actu\n"
            "Panie Woycie Miasta Kraśnika.\n"
            "Zaszła Dyspozycyia J[aśnie] W[ielmożnego] Jegomości Pana Starosty Lubelskiego do mnie, aby tego człowieka na Przedmieściu mieszkaiącego wydać dla W[ielmożnego] J[ego]m[ości] P[ana] Stuskiego Łowczego Lubel[skiego] z żoną z dziećmi z dobytkiem, y cokolwiek mieć może swoiego nic nie zatrzymuiąc. Więc y ja władzą moią serio przykazuię ażeby przez wszelkiey sprzeczki tego momentu za odebraniem tey karty wydać, na co dla..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 210,
        "pagina": "fol. 103r",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "L. Zgliczyński (Podpisujący dyspozycję); Stanisław Pilaszkiewicz (Uczciwy obywatel kraśnicki, oskarżyciel); Franciszka Rogulczanka (Panna, pozwana); Łucja Siemiatkowska [Lucia Siemiatkowska] (Urodzona zamężna, świadek 1)",
        "kategoria": "Dyspozycja / Inkwizycja świadków",
        "opis_sprawy": "Zakończenie listu z 15 II 1760 r. podpisanego przez L. Zgliczyńskiego. Poniżej wpis z soboty po św. Walentym (16 II 1760 r.): inkwizycja ze strony Stanisława Pilaszkiewicza przeciw pannie Franciszce Rogulczance — zeznanie 1. świadka szlachcianki Łucji Siemiatkowskiej o wtargnięciu Rogulczanki do komory i domu Pilaszkiewicza (ciąg dalszy na fol. 103v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 103r]\n"
            "...dla lepszey wiary rękę swoią podpisuię. Dat[um] Wołbienice [?] die 15ta Febr[uarii] 1760 anno.\n"
            "Locus Sigilli et manus prop[riae] L. Zgliczyński mp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Die Sabatho post Festum Sancti Valentini Martiris proxima 1760 ano.\n"
            "Interogatoryia ex parte Honesti Stanislai Pilaszkiewicz Civis Crasn[icensis] Contra Franciscam Rogulczanka Virg[inem].\n"
            "Testis Lucia Siemiatkowska uxorata nobilis sub Conscientia zeznała jako będąc świadek u Stanisława Pilaszkiewicza naprzod słyszała że przyszedłszy Panna Rogulczanka do Domu Stanisł[awa] Pilaszkiewicza gdzie mieszkała komorą z pachołkiem y potym poszła po wudkę dla tegoż, a gdy przyszedłszy nie zastała pachołka poszedłszy do komory szukać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 211,
        "pagina": "fol. 103r [dublet mikrofilmowy]",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Brak nowych podmiotów (dublet mikrofilmowy skanu #210)",
        "kategoria": "Dublet mikrofilmowy (fol. 103r)",
        "opis_sprawy": "Klatka mikrofilmowa będąca powtórnym zdjęciem karty fol. 103r (identyczna treść jak na skanie #210).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 103r — dublet mikrofilmowy skanu #210]\n"
            "...dla lepszey wiary rękę swoią podpisuię. Dat[um] Wołbienice [?] die 15ta Febr[uarii] 1760 anno.\n"
            "Locus Sigilli et manus prop[riae] L. Zgliczyński mp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Die Sabatho post Festum Sancti Valentini Martiris proxima 1760 ano.\n"
            "Interogatoryia ex parte Honesti Stanislai Pilaszkiewicz Civis Crasn[icensis] Contra Franciscam Rogulczanka Virg[inem].\n"
            "Testis Lucia Siemiatkowska uxorata nobilis sub Conscientia zeznała jako będąc świadek u Stanisława Pilaszkiewicza naprzod słyszała że przyszedłszy Panna Rogulczanka do Domu Stanisł[awa] Pilaszkiewicza gdzie mieszkała komorą z pachołkiem y potym poszła po wudkę dla tegoż, a gdy przyszedłszy nie zastała pachołka poszedłszy do komory szukać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 212,
        "pagina": "fol. 103v",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Łucja Siemiatkowska (Świadek 1); Franciszka Rogulczanka (Panna, aktorka/pozwana); Stanisław Pilaszkiewicz (Uczciwy mieszczanin kraśnicki, pozwany); Żona Stanisława Pilaszkiewicza (Uczestniczka zajścia); Jakub Pawski [Jacobus Pawski] (Młodzian, świadek 2)",
        "kategoria": "Inkwizycja świadków / Sprawa o pobicie",
        "opis_sprawy": "Dokończenie zeznań Łucji Siemiatkowskiej (Rogulczanka wzięła wrzeciono z szafy i uderzyła żonę Pilaszkiewicza po obu rękach) oraz zeznanie 2. świadka młodziana Jakuba Pawskiego. Poniżej skarga Franciszki Rogulczanki przeciw Stanisławowi Pilaszkiewiczowi i jego żonie o pobicie (ciąg dalszy na fol. 104r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 103v]\n"
            "...szuka Rogulczanka poszła do komory y wyniosła faskę y chciała się wyprowadzić, ale tego dnia nie wyprowadziła się y mówiła po kilka razy nazewnątrz w amburz naszym kułaczkiem y do tego raz iedeno podniosła spodnicę ale szmat na twarz nie pokazała, lecz nazaiutrz przyszedłszy Franciszka Rogulczanka poszła do szafy wzięła wrzeciono y z tey racyi zwadka wszczęła się poniewasz mówiąc Rogulczanka idź do diabła a Stanisława żona porwawszy galantem uderzyła Rogulczankę razy po oboch rękach, więcey ten świadek nie widział ani słyszał.\n"
            "Secundus Testis Juvenis Jacobus Pawski sub Conscientia zeznał toż samo co wyży wyrażony świadek zeznał.\n"
            "Sub eodem actu\n"
            "W sprawie przez Franciszkę Rogulczankę Pannę aktorkę sprawy z iedney, a pozwanego uczciwego Stanisława Pilaszkiewicza mies[zczanina] Kraśni[ckiego] y żony jego z drugiey, a to racyą pobicia aktorki od żony pozwanego galantem iako się aktorka skarżyła, a pozwany stawaiąc w obronie swoiey z żoną exkurował..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 213,
        "pagina": "fol. 104r",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Franciszka Rogulczanka (Aktorka); Stanisław Pilaszkiewicz (Pozwany); Szymon Gajewski [Szymon Fajewski?] (Uczciwy mistrz szewski, manifestant); Grzegorz Gajewski [Grzegorz Fajewski?] (Czeladnik szewski, młodzian, poszkodowany); Matyasz Lonart [Maciej Lonart] (Młodzian, pozwany)",
        "kategoria": "Dylacja / Manifestacja o pobicie",
        "opis_sprawy": "Dokończenie sprawy Franciszki Rogulczanki (odroczenie na piątek dla zbadania świadków). Poniżej manifestacja mistrza szewskiego Szymona Gajewskiego oraz jego czeladnika Grzegorza Gajewskiego przeciw młodzianowi Matyaszowi Lonartowi o pobicie czeladnika w gospodzie (ciąg dalszy na fol. 104v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 104r]\n"
            "...kurował się lubo moia żona biła, ale za dyfamacyą nie słuszną. Sąd nasz Woytowski Ławniczy uważywszy między stronami kontrowersyą daie dylacyą na piątek następny poniewasz pozwany jeszcze się odwołał na świadectwo, w ktorey materyi obie strony bez pozwu stawać powinni, a dopiero surowa nastąpi exekucyia.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Szymon Gaiewski [Faiewski?] kunsztu szewskiego Magister oraz z czeladnikiem swoim młodzianem na imię Grzegorzem Gaiewskim, solenie y iak naysolemniey manifestowali y protestowali przeciw Matyaszowi Lonartowi młodzianowi, ktory zapomniawszy Boiaźni Pana Boga y miłości bliźniego nie pamiętaiąc na Prawo Maydeburskie ktore wielkiemi iest zaostrzone karami nie wiedzieć z iakiey racyi Manifestanta czeladnika na gospodzie wprzudy w gębę uderzył y potym w głowę ręką y..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 214,
        "pagina": "fol. 104v",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Szymon Gajewski (Mistrz szewski); Matyasz Lonart [Maciej Lonart] (Pozwany); Kazimierz Pieczyński (Urodzony mistrz murarski, poszkodowany); Matyasz Fruga (Uczciwy pozwany); Paweł Fruga (Syn Matyasza, pozwany); Antoni Okoń (Sławetny mieszczanin kraśnicki, pozwany); Jan Wróbel [Jan Wrubel] (Uczciwy mieszczanin kraśnicki, pozwany); Adam Posuniak (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Manifestacja o pobicie",
        "opis_sprawy": "Dokończenie manifestacji Szymona Gajewskiego przeciw Matyaszowi Lonartowi (groźby i wyzwiska). Poniżej manifestacja urodzonego mistrza murarskiego Kazimierza Pieczyńskiego przeciw Matyaszowi Frudze, jego synowi, Antoniemu Okoniowi, Janowi Wróblowi i Adamowi Posuniakowi o pobicie w gospodzie bez przyczyny (ciąg dalszy na fol. 105r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 104v]\n"
            "...potym niegodziwemi słowy Matyasz Lonart chciał bić mówiąc te słowa y do tego mówił żeś mię ostrzegł iakby ręką albo głową w mur, ty chultaiu kłuko, pucz za łeb szarpał, w ktorey materyi Manifestant inkwizycyami dowodzić będzie, o ktorą krzywdę swoią iterum atque iterum manifestat et protestat.\n"
            "Sub eod[em] actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter urodzony Kazimierz Pieczyński kunsztu Mularskiego Magister solenie y iak naysolemniey manifestował się y protestował przeciw uczciwych Matyasza y syna jego Frugow, tudziesz przeciw Sławet[nego] Antoniego Okonia, Jana Wrubla, Adama Posuniaka Mies[zczan] Kraśni[ckich], ktorzy zapomniawszy Boiaźni Pana Boga y miłości bliźniego bez dania żadney okazyi Manifestanta na gospodzie będąc nie daiąc żadney okazyi bili y nogami tłukli, jako y Manifestant rany swoie pokazał y obdukcyą uczynił prezentuiąc skrwawione na twarzy, oprócz na całym ciele pobitym będąc y prawie na całe członki fatygował, a do tego Matyasz Fruga..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 215,
        "pagina": "fol. 105r",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Kazimierz Pieczyński (Mistrz murarski, manifestant); Matyasz Fruga (Pozwany); Moszek Chaimowicz (Starozakonny rzeźnik, obywatel kraśnicki, aktor); Percia (Starozakonna obywatelka kraśnicka, aktorka); Andrzej Łypa (Uczciwy pozwany); Żona Andrzeja Łypy (Praczka)",
        "kategoria": "Manifestacja / Sprawa o chusty",
        "opis_sprawy": "Dokończenie manifestacji Kazimierza Pieczyńskiego (Matyasz Fruga wołał „bijcie, zabijcie jak psa”, zdarli mu czapkę i szaty). Poniżej sprawa starozakonnego rzeźnika Moszka Chaimowicza i Perci przeciw Andrzejowi Łypie o koszule i inne chusty dane jego żonie do prania (dylacja do środy).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 105r]\n"
            "...wołał na to: biycie zabiycie iak psa, włożywszy tak dobrze to Manifestanta że aż na ziemi upadł y czapkę wzięli, w ktorey materyi o tak wielką krzywdę swoię Manifestant inkwizycyami dowodzić będzie y iako naysolemniey iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "W sprawie przez Starozakonnego Moszka Chaimowicza Rzeźnika y Perci obywat[elów] Kraśni[ckich] aktorow sprawy z iedney, a pozwanego uczciwego Andrzeia Łypy z drugiey, a to racyą koszul y innych chust do prania danych, iako aktor skarżył się że rzetelnie dał do prania, a pozwanego żona exkurowała się że mi takie dane y do tego odwołała się na to, iako pierwsze chusty protestowała się y tego świadka stawić ma Sądowi naszemu. Sąd nasz uważywszy między stronami kontrowersyą daie dylacyą do środy następuiącey y do tego ażeby obie strony bez pozwu stawali, a dopiero surowa nastąpi exekucyia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 216,
        "pagina": "fol. 105v",
        "data_rok": "1760 (16 II)",
        "osoby_i_podmioty": "Matyasz Fruga (Contumax); Kazimierz Pieczyński (Urodzony mistrz murarski, aktor); Antoni Pilaszkiewicz (Sławetny ławnik); Szymon Pniewowski (Sławetny ławnik kraśnicki); Adam Radła (Sławetny ławnik); Franciszka Rogulczanka (Panna, aktorka); Stanisław Pilaszkiewicz (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret zaoczny / Sprawa o pobicie",
        "opis_sprawy": "Dekret zaoczny (pro inobedientia) przeciw Matyaszowi Frudze w sprawie urodzonego Kazimierza Pieczyńskiego (grzywny dla strony i sądu oraz wieża przy ławnikach Antonim Pilaszkiewiczu, Szymonie Pniewowskim i Adamie Radle). Poniżej kontynuacja sprawy Franciszki Rogulczanki przeciw Stanisławowi Pilaszkiewiczowi o pobicie (ciąg dalszy na fol. 106r).",
        "kwoty_i_podatki": "grzywny (stronie i Sądowi per medium)",
        "transkrypcja": (
            "[fol. 105v]\n"
            "Sub eodem actu\n"
            "Poniewasz uczciwy Matyasz Fruga nie stanął za pozwem na instancyą urodzonego Kazimierza Pieczyńskiego kunsztu Mularskiego Magistra, więc pro inobediencia Sąd nasz nakazuie party grzywien cztery Sądowi per medium y wieży siedzieć będzie pokiey strony y Sądu nie uspokoi, przy tey kondemna[cie] zapisu byli Sławet[ni] Mężowie Antoni Pilaszkiewicz, Szymon Pniewowski Ław[nicy] Kraś[niccy], Adam Radła.\n"
            "Sub eodem actu\n"
            "W sprawie przez Franciszkę Rogulczankę Pannę aktorkę sprawy z iedney, a pozwanego uczciwego Stanisława Pilaszkiewicza Mies[zczanina] Kraś[nickiego], a to racyą pobicia aktorki od żony pozwanego iako obdukcyia świadczy, y do tego inkwizycyą wyprowadzono o banie że aktorka była motorką do pobicia. Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 217,
        "pagina": "fol. 106r",
        "data_rok": "1760 (23 II)",
        "osoby_i_podmioty": "Stanisław Pilaszkiewicz (Pozwany); Franciszka Rogulczanka (Aktorka)",
        "kategoria": "Dekret o pobicie / Sesja sądowa",
        "opis_sprawy": "Dokończenie dekretu w sprawie Franciszki Rogulczanki przeciw Stanisławowi Pilaszkiewiczowi (pozwany ma zapłacić 3 grzywny sądowi per medium i przeprosić aktorkę, lecz ponieważ aktorka sama sprowokowała zajście, ma zapłacić 1 grzywnę; kara 14 grzywien i 4 tygodnie wieży na przyszłość za wznowienie kłótni). Poniżej nagłówek sesji z soboty przed św. Maciejem Apostołem (23 II 1760 r.).",
        "kwoty_i_podatki": "3 grzywny (Sądowi per medium); 1 grzywna (aktorka); 14 grzywien + 4 niedziele wieży (wadium)",
        "transkrypcja": (
            "[fol. 106r]\n"
            "...pozwany za pobicie aktorki ma dać grzywien trzy Sądowi per medium, a że zaś aktorka była motorką do pobicia swego y do tego że nieuczciwe słowa mówiła y wyzywała się ma dać za to grzywnę iedną, y do tego pozwany żonę swoią powinien się z aktorką przeprosić powinni, po przeczytanym Dekrecie pozwany ma puść na więzienie y puty siedzieć będzie pokiey strony y Sądu nie uspokoi choćby powinien dać więcey pozwany grzywien tylko że aktorka sobie sama winna że była okazyą do złego, aktorka skontentowała się Dekretem, y na potym ieżeliby kto kolwiek z tey racyi zaczął niepoczciwe rzeczy o prać zapisuie się grzywien dwie czternaście y wieży siedzieć będzie niedziel cztery ieżeliby strona pozwana kiedy kolwiek ponowiła.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Sabatho ante Festum Sancti Mathiae Apostoli proxima 1760."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 218,
        "pagina": "fol. 106v",
        "data_rok": "1760 (23 II)",
        "osoby_i_podmioty": "Kazimierz Pieczyński (Urodzony podmajstrzy konwentu kraśnickiego, poszkodowany)",
        "kategoria": "Obdukcja pobicia",
        "opis_sprawy": "Obdukcja urodzonego Kazimierza Pieczyńskiego podmajstrzego konwentu kraśnickiego z 23 II 1760 r. — szczegółowy opis licznych ran krwawych, siniaków i opuchlizn na skroniach, pod oczami, na karku, piersiach i obu rękach (ciąg dalszy na fol. 107r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 106v]\n"
            "Obdukcyia Urodzonego Kazimierza Pieczyńskiego pod Maystrego Konwentu Kraśnickiego, ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe y sine: naprzod na prawey stronie nad skronią raz sini krwią zaszły długością na członku, szerokością na małym, nad okiem prawym raz zbity y krwią zaszły długością na członku małym, pod skronią na teyże stronie zdrap mały krwawy, na lewey stronie nad skronią raz krwawy długością na członku szerokością na małym, pod okiem lewym razow trzy krwawych, na teyże stronie pod skronią raz krwawy mały, kark cały prawie skręcony y zapuchły, na piersiach na lewey stronie raz sini krwią zaszły długością na członek ieden szerokością na małym, na samey piersi na teyże stronie raz sini krwią zaszły długością na członek wielki szerokością na puł członka, na lewey ręce nad łokciem razow dwa sinich y krwią zaszłych, na prawey stronie na samym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 219,
        "pagina": "fol. 107r",
        "data_rok": "1760 (26 II)",
        "osoby_i_podmioty": "Kazimierz Pieczyński (Poszkodowany); Matyasz Fruga (Obwiniony); Jan Wróbel [Jan Wrubel] (Zięć Frugi, mieszczanin kraśnicki, obwiniony); Antoni Okoń (Zięć Frugi, mieszczanin kraśnicki, obwiniony); Paweł Fruga (Syn Matyasza, mieszczanin kraśnicki, obwiniony); Adam Posuniak (Mieszczanin kraśnicki, obwiniony); Ordynat Zamoyski [Państwo Ordynacyi Zamoyskiey] (Zwierzchność); Jakub Wojciechowski (Uczciwy manifestant); Marianna Wojciechowska (Żona Jakuba, manifestantka); Jan Szubertowski (Sławetny młynarz podmiejski, ławnik kraśnicki, pozwany); Agnieszka Wojciechowska (Córka Jakuba i Marianny); Michał Grzesik [Michał Gręśka?] (Kandydat do małżeństwa)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Dokończenie obdukcji Kazimierza Pieczyńskiego (wina na Matyasza Frugę, jego zięciów Jana Wróbla i Antoniego Okonia, syna Pawła Frugę oraz Adama Posuniaka). Poniżej wpis z wtorku po św. Maciejem (26 II 1760 r.): manifestacja Jakuba Wojciechowskiego z żoną Marianną przeciw ławnikowi i młynarzowi podmiejskiemu Janowi Szubertowskiemu oraz Matyaszowi Frudze o namawianie ich córki Agnieszki do zamążpójścia (ciąg dalszy na fol. 107v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 107r]\n"
            "...samym ramieniu raz zbity y krwią zaszły zaczerwony od ramienia niż łokcia y ta ręka spuchła, na plecu całe y piersi gniotę, poniewasz bity kołkami nogami y prawie na całe fatyguie głowę y członki, winę daie Uczciwemu Matyaszowi Frudze y zięciom jego Janowi Wrublowi, Antoniemu Okoniowi y synowi Pawłowi Frudze Mieszczanom Kraśnickim y Adamowi Posuniakowi przysięgłym miastu y Prawu y Panu Dziedzicznemu y Sukcessorom Państwa Ordynacyi Zamoyskiey. Co iest do akt ninieyszych przyięto y per extractum wydano.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tercia post Festum Sancti Mathiae Apostoli Anno Domini 1760.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Jakub Woyciechowski z żoną swoią Marianną solenie y iak naysolemniey manifestował się y protestował przeciw Sławet[nego] Jana Szubertowskiego Młynarza podmieyskiego Ławn[ika] Kraśni[ckiego] tudzież na Matyasza Frugę Mies[zczanina] Kraśni[ckiego] oto iako corkę naszę na imię Agnieszkę przody..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 220,
        "pagina": "fol. 107v",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Jan Szubertowski (Ławnik, pozwany); Michał Grzesik [Michał Gręśka?] (Kandydat); Agnieszka Wojciechowska (Córka manifestantów); Matyasz Fruga (Pozwany); Wechna (Arendarka żydówka); Hayka (Żydówka w chałupie); Augustyn Macała (Młodzian, aktor); Agnieszka Kawecka (Uczciwa wdowa, pozwana)",
        "kategoria": "Manifestacja / Sprawa cechowa",
        "opis_sprawy": "Dokończenie manifestacji Wojciechowskich przeciw Szubertowskiemu i Frudze (o bezprawne swatanie Agnieszki za Michała Grzesika i pobicie jej przez Matyasza Frugę w chałupie żydówki Hayki słowami „co masz zarabiać kurwo, bestyo”). Poniżej wpis ze środy po św. Macieju (27 II 1760 r.): sprawa młodziana Augustyna Macały przeciw wdowie Agnieszce Kaweckiej o robotę i naczynia rzemieślnicze (ciąg dalszy na fol. 108r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 107v]\n"
            "...Jan Szubertowski namawiał do małżeństwa za Michała Gręśka przez gwałt, ale ta corka Manifestanta nie chciała puść za tegoż y z tey racyi konfuzyą w gospodzie była nakarmiona, więc teraz uczciwy Matyasz Fruga nie wiedzieć z iakiey racyi na corkę Manifestanta nastąpił poniewasz w gospodzie u arendarki Wechny żydowki pod miarę z kawalerem konfuzyą nakarmił gdyż prawie iey zadał kurestwo, więc powtórnie tenże Matyasz Fruga na gospodzie u Hayki żydowki bez dania racyi przy ludziach godnych uderzył kilka razy w gębę mówiąc te słowa co masz zarabiać kurwo bestyo z tym przestawać, w ktorey materyi Manifestant maiąc krzywdę corki swoiey tak pobicia niesłusznego tudziesz dyfamacyi iako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta post Festum Sancti Mathiae proxima Anno Domini 1760.\n"
            "W sprawie przez młodziana Augustyna Macała aktora sprawy z iedney, a pozwaney uczciwey Agnieszki Kawecki wdowy z drugiey, a to racyą aktora roboty ludzkiey tudziesz naczynia rzemieślniczego od pozwaney tudziesz o uderzenie dwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 221,
        "pagina": "fol. 108r",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Augustyn Macała (Młodzian, aktor); Agnieszka Kawecka (Wdowa, pozwana); Szymon Gajewski (Uczciwy mistrz szewski, aktor); Grzegorz Gajewski (Czeladnik szewski, aktor); Maciej Lonart [Maciej Lonarczyk] (Pozwany)",
        "kategoria": "Odesłanie do cechu / Dekret o pobicie",
        "opis_sprawy": "Dokończenie sprawy Augustyna Macały przeciw Agnieszce Kaweckiej (odesłana do sądu cechowego). Poniżej sprawa mistrza szewskiego Szymona Gajewskiego i jego czeladnika Grzegorza Gajewskiego przeciw Maciejowi Lonartowi o pobicie w tańcu w twarz i głowę (dekret: pozwany ma dać 3 grzywny sądowi per medium, a czeladnik za wszczynanie hałasu 1 grzywnę; ciąg dalszy na fol. 108v).",
        "kwoty_i_podatki": "3 grzywny (pozwany Sądowi per medium); 1 grzywna (czeladnik za hałas)",
        "transkrypcja": (
            "[fol. 108r]\n"
            "...dwa razy w gębę y nogą uderzenie tudziesz o inne krzywdy, a osobliwie że ta sprawa powinna bydź przody w Cechu osądzona. Więc Sąd nasz obopulny remysę oddaie do Cechu dla inkwizycyi by nie mieli w Cechu sprawiedliwości dopiero do Sądu naszego stawać powinni iak na Sądzie naszym nastąpi exekucyia.\n"
            "Sub eodem actu\n"
            "W sprawie przez uczciwego Szymona Gaiewskiego y czeladnika jego Grzegorza Gaiewskiego aktorow sprawy z iedney, a pozwanego Macieia Lonarczyka z drugiey, a to racyą uderzenia aktora czeladnika w gębę y w głowę iako manifest świadczy że Manifestanta czeladnika z głowy spadła y okominę głowy uderzył, iako się y sam pozwany przyznał w izbie naszey, lecz pozwany exkurował się że mi aktora czeladnik w tańcu przeszkadzał, zabigał y ustępował. Lecz Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby pozwany za pobicie aktora czeladnika y uderzenie w gębę y w głowę ma dać grzywien trzy Sądowi per medium a osobliwie pozwany nie powinien sobie czynić sprawiedliwości y hałasow czynić y zabuystwa, aktora zaś czeladnik że był motorem do hałasu y przeszkadzania w tańcu pozwa-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 222,
        "pagina": "fol. 108v",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Szymon Gajewski (Mistrz szewski); Maciej Lonart [Maciej Lonarczyk] (Pozwany); Kazimierz Pieczyński (Uczciwy oskarżyciel); Matyasz Fruga (Pozwany); Antoni Okoń (Pozwany); Jan Wróbel [Jan Wrubel] (Pozwany); Adam Posuniak (Pozwany); Matyasz Łypa (Młodzian, lat 25, świadek 1); Hayka (Żydówka, gospoda)",
        "kategoria": "Dekret / Inkwizycja świadków",
        "opis_sprawy": "Dokończenie dekretu w sprawie Gajewskiego (1 grzywna od czeladnika, pozwany idzie na więzienie dobrowolne). Poniżej inkwizycja ze strony Kazimierza Pieczyńskiego przeciw Matyaszowi Frudze, Antoniemu Okoniowi, Janowi Wróblowi i Adamowi Posuniakowi: Świadek 1 Matyasz Łypa (lat 25) zeznał o kłótni przy stole w gospodzie żydówki Hayki i wepchnięciu Pieczyńskiego do komory.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 108v]\n"
            "...nemu ma dać za to grzywnę iednę y na potym ażeby aktora czeladnik nikogo nie zaczepiał, po przeczytanym Dekrecie pozwany ma puść na więzienie dobrowolne y puty siedzieć będzie pokiey strony y Sądu nie uspokoi, obie strony kontentowały się Dekretem.\n"
            "Sub eodem actu\n"
            "Interogatoryia ex Parte Honesti Casimiri Pieczyński Contra Honestum Mathiam Fruga, Antonium Okoń, Joannem Wrubel, Adamum Posuniak Cives Crasni[censes].\n"
            "Testis primus Matyasz Łypa Juvenis annorum 25 sub Conscientia ante Imaginem Crucifixi zeznał. Jako będąc świadek w gospodzie słyszał ze stołu siedzących za stołem Matyasza Frugę, Antoniego Okonia, Jana Wrubla, Adama Posuniaka mówiących, y ten świadek to słyszał że czynsz mówili trzeba składać za wudkę a dać, ale tenże świadek słyszał hałas y bity, ale nie wiedział kogo biią tylko widział że Kazimierz Pieczyński leżał do komory u Hayki żydówki przed drzwiami y umawiał się z Matyaszem Frugą, a w tym tenże świadek nie wiedział kto do komory wepchnął, ażeby nie bity był więcey, poniewasz na niego znowu do pobicia porwali się, więcey ten świadek nie zeznał.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 223,
        "pagina": "fol. 109r",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Matyasz Tokarczyk [Matyas Tokarczyk] (Młodzian, lat 20, świadek 2); Kazimierz Pieczyński (Poszkodowany); Żona Jana Wróbla (Uczestniczka zajścia); Antoni Okoń (Pozwany); Hayka (Żydówka); Michał Krasowski (Młodzian, lat 18, świadek 3); Jan Wróbel [Jan Wrubel] (Pozwany)",
        "kategoria": "Inkwizycja świadków",
        "opis_sprawy": "Ciąg dalszy inkwizycji w sprawie Kazimierza Pieczyńskiego: Świadek 2 Matyasz Tokarczyk (lat 20) widział jak Pieczyński był bity na ziemi, żona Jana Wróbla prosiła o zaprzestanie bicia, a Antoni Okoń wepchnął Pieczyńskiego do komory, gdy Hayka wołała gwałtu; Świadek 3 Michał Krasowski (lat 18) słyszał u Hayki, że pobito Pieczyńskiego i jak Jan Wróbel mówił do żony (ciąg dalszy na fol. 109v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 109r]\n"
            "2dus Testis Matyas Tokarczyk Juvenis annorum dico 20 sub Conscientia ante Imaginem Crucifixi zeznał. Jako świadek będąc w tey gospodzie przyszedłszy z drugi zastał bicie Kazimierza Pieczyńskiego y tenże świadek widział że Pieczyński był skrwawiony na ziemi a Jana Wrubla żona wołała na męża prosi was nie biycie go, a ten świadek widząc krzywdę Pieczyńskiego odepchnął Antoniego Okonia, a Pieczyńskiego porwawszy nie źle wciągnął go do komory ażeby więcey nie był bity, a żydówka Hayka wołała gwałtu y otworzyła komorę. Więcey ten świadek nie zeznał ani widział.\n"
            "Sub eodem actu\n"
            "3tius Testis Michał Krasowski Juvenis annorum 18 sub Conscientia ante Imaginem Crucifixi zeznał. Jako świadek idąc do gospody Pawłowey tenże świadek poszedł do Hayki y pytał się kogo to bito a odpowiedziano Kazimierza Pieczyńskiego, a ten świadek pytał się gdzie iest, odpowiedziano że iest w komorze, a Jan Wrubel mówił do żony do gorszy przyszło okazyi bo by ia mu więcey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 224,
        "pagina": "fol. 109v",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Michał Krasowski (Świadek 3); Hiacynt Fiser [Chiacintus Fiser] (Młodzian, lat 24, świadek 4); Hayka (Żydówka); Kazimierz Pieczyński (Poszkodowany); Matyasz Fruga (Pozwany)",
        "kategoria": "Inkwizycja świadków",
        "opis_sprawy": "Dokończenie zeznań Michała Krasowskiego. Świadek 4 Hiacynt Fiser (lat 24) zeznał, że zastał Pieczyńskiego w komorze u Hayki, szukał jego czapki i rozmawiał z Matyaszem Frugą, który zażądał przeprosin za oddanie czapki (ciąg dalszy na fol. 110r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 109v]\n"
            "...więcey dał tylko na siebie żono uważ bo by ia temu pszubratowi więcey dał. Więcey ten świadek nie widział ani słyszał.\n"
            "Sub eodem actu\n"
            "Testis 4tus Chiacintus Fiser Juvenis annorum 24 sub Conscientia ante Imaginem Crucifixi zeznał. Jako ten świadek zastał u Hayki żydowki siedzącego w komorze y mówił pódź do izby szukaymy czapki, ale świadek nie znalazł czapki, y mówił do świadka Pieczyński przynieś mi wudki kwartę, y ten świadek poszedł przyniósł z pitała y prosił o czapkę Pieczyńskiemu, y tenże świadek chodził do Matyasza Frugi po czapkę ale Matyasz Fruga mówił albo ty jego chłopiec co się pytasz o jego czapkę, potym tenże świadek z zegarkiem poszedł do Matyasza Frugi mówiąc o Pieczyńskiego czapkę y na to Matyasz Fruga odpowiedział mów że mu tak niech do nas przydzie y niech nas przeprosi ieżeli chce czapkę odebrać, więc ten świadek przyszedłszy powtórnie od Matyasza Frugi mówił do Pieczyńskiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 225,
        "pagina": "fol. 110r",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Hiacynt Fiser (Świadek 4); Matyasz Fruga (Pozwany); Kazimierz Pieczyński (Poszkodowany); Matyasz Kuśnierczyk (Młodzian, lat 19, świadek 5); Antoni Okoń (Pozwany); Jan Wróbel [Jan Wrubel] (Pozwany); Adam Posuniak (Pozwany)",
        "kategoria": "Inkwizycja świadków",
        "opis_sprawy": "Dokończenie zeznań Hiacynta Fisera (Pieczyński odmówił przeprosin, a Fruga drwił by kupił sobie 7 łokci płótna na kości). Świadek 5 Matyasz Kuśnierczyk (lat 19) zeznał, że w tańcu Antoni Okoń porwał Pieczyńskiemu czapkę rysiową i rzucił go o ziemię, a Jan Wróbel i Adam Posuniak kopali go nogami przy krzyku Matyasza Frugi „bijcie dobrze!” (ciąg dalszy na fol. 110v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 110r]\n"
            "...że Matyasz Fruga mówił niech tych ludzi przeprosi aż mu czapkę oddadzą, y tenże świadek zeznał że Pieczyński mówił że ia o iak łaskę nie stoję niczym się nie boię przepraszać nie będę niech by wielcy, potym Matyasz Fruga mówił do świadka mówże mu niech sobie kupi siedm miar płótna na kości żeby z niego nie wyleciały, więcey ten świadek nie zeznał ani widział.\n"
            "Sub eodem actu\n"
            "Testis 5tus Matyasz Kuśnierczyk Juvenis annorum 19 sub Conscientia ante Imaginem Crucifixi zeznał. Jako świadek tańcuiąc widział że Antoni Okoń szedł z izby do Pieczyńskiego do sieni, Pieczyński chciał uść ale Okoń porwał czapkę rysiową y uchwycił go za czuprynę y obalił go pod komin, a dopiero Jan Wrubel y synowie Adama Posuniaka z teyże koterii byli Pieczyńskiego na ziemi y nogami kopali, a Matyasz Fruga wołał biycie dobrze y nie dopuszczaycie ludziom, a dopiero..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 9 do {OUTPUT_PATH}")
