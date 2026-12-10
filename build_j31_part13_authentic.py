#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 Jednostki 31 (skany 301-325 z 497, pag. 146-158, lata 1742-1744, wzm. 1657, 1726).
Łączy rekordy Partii 1-12 (#1-#300) z nowymi rekordami (#301-#325) do main_data_j31_part13.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part12.json", "r", encoding="utf-8") as f:
    part12 = json.load(f)

records_part13 = [
    {
        "nr_skanu": "301",
        "pagina": "pag. 146",
        "data_rok": "1743 (wzm. 1657)",
        "osoby_i_podmioty": (
            "Jasiewiczowa (wdowa, aktorka); Jakub Bielecki (młynarz grzebienny, pozwany); "
            "Jan Jayczyk (pozwany, stający do przysięgi); Marcin Zdyb (aktor, darujący jurament); "
            "Jan Konduk [Korduk?] (mieszczanin urzędowski, zeznający); Barbara Kondukowa (małżonka Jana Konduka, zeznająca); "
            "Paweł Biegaj (krewny Konduków, nabywca ćwierci na Zarzeczu); "
            "Samuel Wierzbowski (Wojewoda Brzeski, konsens z 1657 r.)"
        ),
        "kategoria": "Dekrety / Darowanie przysięgi / Cesja ćwierci Kondukowskiej",
        "opis_sprawy": (
            "1) Dokończenie dekretu w sprawie Jasiewiczowej wdowy przeciw Jakubowi Bieleckiemu młynarzowi grzebiennemu (ćwiartki żyta suchego i ćwiartki jęczmienia bez miary). "
            "2) Stawienie Jana Jayczyka do nakazanej przysięgi o siekierę przeciw Marcinowi Zdybowi, któremu aktor jurament darował z zastrzeżeniem vadium 10 grzywien. "
            "3) Dobrowolne zeznanie uczciwych Jana Konduka [Korduka?] i Barbary Kondukowej mieszczan urzędowskich o odstąpieniu ćwierci Kondukowskiej na Zarzeczu (z konsensu Samuela Wierzbowskiego Wojewody Brzeskiego z 1657 r.) na rzecz krewnego Pawła Biegaja."
        ),
        "kwoty_i_podatki": "vadium 10 grzywien; ćwiartek żyta i jęczmienia",
        "transkrypcja": (
            "146\n"
            "...ćwiartek żyta suchego y ćwiartek ięczmienia bez miary...\n"
            "Sub eodem Actu\n"
            "Stanął iako zawżdy za nakazem Sądu Woytowskiego Jan Jayczyk do wykonania iuramentu o siekierę przeciwko Marcinowi Zdybowi, któremu to Janowi Jayczykowi Marcin Zdyb pomieniony tenże iurament darował, obostrzaiąc sobie vadium grzywien dziesięć, ieżeliby która strona którey miała zadać lubo wymawiać.\n"
            "Sub eodem Actu\n"
            "Stanąwszy przed tymże Urzędem osobiście Uczciwi Jan Konduk [Korduk?] y Barbara Kondukowa małżonkowie Mieszczanie Urzędowscy, którzy zeznali dobrowolnie że ćwierć Kondukowską na Zarzeczu leżącą, którą za konsensem Samuela Wierzbowskiego Woiewody Brzeskiego w roku 1657 danym trzymali, dobrowolnie odstępuią krewnemu swemu Pawłowi Biegaiowi, na co się krzyżami własną ręką podpisali: Jan Konduk +, Barbara Kondukowa +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "302",
        "pagina": "pag. 146v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Antoni Binacki (Pan, Eleemozynarz, protestant); Wojciech Żakowski (pozwany); "
            "Jakub Bielecki (aktor); Wojciech Tokarczyk (pozwany); Żona Wojciecha Tokarczyka [Żona Jakuba Bieleckiego?]; "
            "Ks. Józef Falkowski (kaznodzieja Konwentu Kraśnickiego); Ks. Tomasz Banaszowski (Prepozyt Kraśnicki)"
        ),
        "kategoria": "Protestacja o pobicie / Dekret o gąsięta / Wizja w Szpitalu Św. Ducha",
        "opis_sprawy": (
            "1) Protestacja Pana Antoniego Binackiego Eleemozynarza przeciw Wojciechowi Żakowskiemu o uderzenie w gębę i kark oraz zniewagę („że ty nie z ślubną żoną chodzisz”). "
            "2) Dekret Jakuba Bieleckiego przeciw Wojciechowi Tokarczykowi o poduszenie 9 gąsiąt przez psa (nakaz zapłaty 3 zł za 6 gąsiąt, gdyż 3 darowała żona). "
            "3) Początek wizji na instancję ks. Józefa Falkowskiego kaznodziei Konwentu Kraśnickiego z ramienia ks. Tomasza Banaszowskiego Prepozyta Kraśnickiego."
        ),
        "kwoty_i_podatki": "3 zł (za 6 gąsiąt)",
        "transkrypcja": (
            "146v\n"
            "Przed tymże Urzędem osobiście stanąwszy Pan Antoni Binacki Eleemozynarz z wielkim żalem protestował się przeciwko Woyciechowi Żakowskiemu o to że on zapomniawszy boiaźni Bożey y miłości bliźniego na drodze publiczney uderzył protestanta w gębę y w kark, tudzież zadał mu że ty nie z ślubną żoną chodzisz, na co ma świadków.\n"
            "Sub eodem Actu\n"
            "W sprawie y akcyi między Uczciwym Jakubem Bieleckim Aktorem a Pozwanym Uczciwym Woyciechem Tokarczykiem o poduszenie gąsiąt dziewięciu przez psa pozwanego. Sąd nakazał aby pozwany zapłacił za sześć gąsiąt złotych trzy, ponieważ trzy darowała żona.\n"
            "Actum Crasnicij coram Officio Advocatiali et Scabinali Jurato...\n"
            "Wizya na instancyą Wielebnego X. Józefa Falkowskiego Kaznodziei Konwentu Kraśnickiego z ramienia Wielebnego X. Tomasza Banaszowskiego Prepozyta Kraśnickiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "303",
        "pagina": "pag. 147",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Herszek Oszyiowicz (Niewierny, obwiniony o oderwanie Krucyfiksu); "
            "Ks. Józef Falkowski (kaznodzieja Konwentu Kraśnickiego); Ks. Tomasz Banaszowski (Prepozyt Kraśnicki); "
            "Szymon Szankiewicz (Wójt Kraśnicki); Szymon Marszałek (Deputat Trybunału Zamoyskiego); "
            "Adam Pefsoniak (Burmistrz); Franciszek Dościdło (Burmistrz); Jan Morel (Ławnik); "
            "Maciej Kamiński (JM Pan, Administrator Klucza Kraśnickiego); "
            "Maciej Zdyb (1mus Testis, parobczak u gospodarza szpitalnego); Maciej Masłowczyk (wzm. o pożyczeniu woza)"
        ),
        "kategoria": "Wizja i inkwizycja o oderwanie Krucyfiksu",
        "opis_sprawy": (
            "Dokończenie wizji na ścianie Szpitala Św. Ducha, gdzie Niewierny Herszek Oszyiowicz w 4. niedzielę Adwentu 1743 r. oderwał Krucyfiks (obecni: Wójt Szymon Szankiewicz, Deputat Szymon Marszałek, Burmistrze Adam Pefsoniak i Franciszek Dościdło, Ławnik Jan Morel oraz Administrator Klucza Kraśnickiego Maciej Kamiński). "
            "Inkwizycja: 1mus Testis Maciej Zdyb parobczak służący u gospodarza szpitalnego, idąc do Macieja Masłowczyka pożyczyć woza, widział Żyda odrywającego krucyfiks i rzucającego go na ścieżkę."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "147\n"
            "...w czwartą Niedzielę Adwentu Roku Pańskiego 1743 gdzie Niewierny Herszek Oszyiowicz oderwał Krucyfix ze ściany Szpitala Świętego Ducha. Przy obecności Sławetnych Szymona Szankiewicza Woyta, Szymona Marszałka Deputata Trybunału Zamoyskiego, Adama Pefsoniaka y Franciszka Dościdła Burmistrzów, Jana Morela Ławnika tudzież JMci Pana Macieia Kamińskiego Administratora Klucza Kraśnickiego.\n"
            "Inkwizycya na instancyą pomienionych Wielebnych Xięży:\n"
            "1mus Testis Maciey Zdyb parobczak służący u Gospodarza Szpitalnego zeznał pod przysięgą że idąc do Macieia Masłowczyka pożyczyć woza widział tego Żyda iako Krucyfix ze ściany oderwał y na ścieżkę rzucił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "304",
        "pagina": "pag. 147v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Maciej Zdyb (1mus Testis, parobczak szpitalny); Stanisław Bryczek (2dus Testis, Gospodarz Szpitalny); "
            "Herszek Oszyiowicz (Niewierny, obwiniony); Ks. Józef Falkowski (instancja); Ks. Tomasz Banaszowski (instancja)"
        ),
        "kategoria": "Inkwizycja i punkty dowodowe o niepoczytalność Herszka Oszyiowicza",
        "opis_sprawy": (
            "1) Dokończenie zeznania 1. świadka Macieja Zdyba (złapali Żyda idącego w winiarni i zaprowadzili do klasztoru). "
            "2) 2dus Testis Stanisław Bryczek Gospodarz Szpitalny. "
            "3) Punkty do wypytania świadków katolików i Żydów na instancję ks. Józefa Falkowskiego i ks. Tomasza Banaszowskiego dotyczące choroby psychicznej i szaleństwa Herszka Oszyiowicza (czy dawno szalony, czy chciał się topić, czy wpadł w sklep, czy w bożnicy przykazanie podarł lub ławki łamał)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "147v\n"
            "...y złapali tegoż Żyda idącego w winiarni y zaprowadzili go do Klasztoru.\n"
            "2dus Testis Stanisław Bryczek Gospodarz Szpitalny zeznał pod przysięgą zgodnie z pierwszym świadkiem.\n"
            "Punkta do wypytania świadków tak Katolików iako y Żydów na instancyą Wielebnych Xięży Józefa Falkowskiego y Tomasza Banaszowskiego względem pomienionego Herszka Oszyiowicza:\n"
            "1mo. Jeżeli ten Żyd dawno szalony iest y ieżeli go znaią od dawna?\n"
            "2do. Jeżeli kiedy chciał się topić albo w sklep wpadł?\n"
            "3tio. Jeżeli w bożnicy przykazanie podarł albo ławki łamał y insze szaleństwa wyrabiał?"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "305",
        "pagina": "pag. 148",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Adamowa Pefsoniakowa (pozwana); Michałowa [Bratoś / Bratek?] (aktorka); "
            "Kazimierz Młynarski (2dus Testis); Franciszek Potokowicz (3tius Testis, sadzący kapustę); "
            "Jan Jazdzyk (aktor); Dziewczyna służebna Jana Jazdzyka (poszkodowana); Łukasz Macał (pozwany)"
        ),
        "kategoria": "Inkwizycja o rzucenie talerzem / Obdukcja i dekret o pobicie służebnej",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji o rzuceniu talerzem przez Adamową Pefsoniakową na Michałową (2dus Testis Kazimierz Młynarski, 3tius Testis Franciszek Potokowicz sadzący kapustę). "
            "2) Feria Sexta post Octavam Corporis Christi 1744: Obdukcja dziewczyny służebnej Jana Jazdzyka pobitej kijem w domu Jazdzyka przez Łukasza Macała. "
            "3) Dekret Jana Jazdzyka przeciw Łukaszowi Macałowi: 3 grzywny dziewczynie, 2 grzywny sądowi, 2 dni więzienia, przeprosiny oraz vadium 10 grzywien."
        ),
        "kwoty_i_podatki": "3 grzywny (dziewczynie), 2 grzywny (sądowi), vadium 10 grzywien",
        "transkrypcja": (
            "148\n"
            "2dus Testis Kazimierz Młynarski zeznał iako widział gdy Adamowa Pefsoniakowa rzuciła talerzem na Michałową.\n"
            "3tius Testis Franciszek Potokowicz zeznał iż sadząc kapustę słyszał zwadę y widział toż rzucenie.\n"
            "Actum Crasnicij Feria Sexta post Octavam Corporis Christi Anno Dni 1744.\n"
            "Obdukcya dziewczyny służebney Uczciwego Jana Jazdzyka pobitey kiiem w domu tegoż Jazdzyka przez Uczciwego Łukasza Macała.\n"
            "W sprawie y akcyi między Uczciwym Janem Jazdzykiem Aktorem a Pozwanym Uczciwym Łukaszem Macałem o pobicie służebney. Sąd nakazał aby pozwany dał dziewczynie grzywien trzy, sądowi grzywien dwie, w więzieniu siedział dni dwa, aktora przeprosił pod vadium grzywien dziesięciu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "306",
        "pagina": "pag. 148v",
        "data_rok": "1744 / 1743",
        "osoby_i_podmioty": (
            "Adam Pefsoniak (Sławetny, aktor); Małżonka Adama Pefsoniaka (aktorka); "
            "Michał Bratek [Bratosz?] (pozwany); Małżonka Michała Bratka [Bratosza?] (pozwana); "
            "Łukasz Macał (protestant); Jan Jazdzyk (pozwany); "
            "Jan Morel (Ławnik); Franciszek Potokowicz (Ławnik); Mikołaj Przepada (Pracowity, obecny); "
            "Leyba Czapnik (Niewierny, aktor); Jakub Latoszowicz (pastuch trzody miejskiej, pozwany); Jędrzej Wójtowski (pastuch trzody miejskiej, pozwany)"
        ),
        "kategoria": "Dekret o zadanie kradzieży pszenicy / Protestacja / Dekret o zabicie kozy",
        "opis_sprawy": (
            "1) Dekret Sławetnego Adama Pefsoniaka i małżonki przeciw Michałowi Bratkowi [Bratoszowi?] i małżonce o zadanie kradzieży pszenicy (5 funtów wosku do ołtarza św. Anny od pozwanego, a 4 grzywny sądowi i 6 dni za kłodą dla małżonki aktora za publiczne zniewagi). "
            "2) Protestacja Łukasza Macała przeciw Janowi Jazdzykowi o nazwanie rzezimieszkiem (przy ławnikach Janie Morelu, Franciszku Potokowiczu i pracowitym Mikołaju Przepadzie). "
            "3) Feria Sexta ante Festum Sancti Petri Apostoli 1743: Początek dekretu Niewiernego Leyby Czapnika przeciw Jakubowi Latoszowiczowi i Jędrzejowi Wójtowskiemu pastuchom trzody miejskiej o zabicie kozy."
        ),
        "kwoty_i_podatki": "5 funtów wosku (do ołtarza św. Anny), 4 grzywny (sądowi)",
        "transkrypcja": (
            "148v\n"
            "W sprawie y akcyi między Sławetnym Adamem Pefsoniakiem y małżonką iego Aktorem a Pozwanym Michałem Bratkiem y małżonką o zadanie kradzieży pszenicy. Sąd nakazał pozwanemu pięć funtów wosku do ołtarza Świętey Anny, a małżonce aktora za publiczne zniewagi grzywien cztery sądowi y sześć dni za kłodą.\n"
            "Sub eodem Actu\n"
            "Protestował się Łukasz Macał przeciwko Janowi Jazdzykowi o nazwanie rzezimieszkiem przy obecności Sławetnych Jana Morela, Franciszka Potokowicza Ławników y Pracowitego Mikołaia Przepady.\n"
            "Actum Crasnicij Feria Sexta ante Festum Sancti Petri Apostoli Anno Dni 1743.\n"
            "W sprawie y akcyi między Niewiernym Leybą Czapnikiem Aktorem a Pozwanymi Jakubem Latoszowiczem y Jędrzeiem Woytowskim pastuchami trzody mieyskiey o zabicie kozy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "307",
        "pagina": "pag. 149",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Leyba Czapnik (Niewierny, aktor); Jakub Latoszowicz (pastuch, pozwany); Jędrzej Wójtowski (pastuch, pozwany); "
            "Paweł Biegaj (poręczyciel); Maryanna Stanisławowa Wilczyńska (przeszła młynarka kraśnicka, teraźniejsza bełżycka, aresztowana); "
            "Leybuś Ayzykowicz (Niewierny, wierzyciel); "
            "Dawid (rzeźnik, aktor); Mosiek (rzeźnik, aktor); Jakub (rzeźnik, aktor); Antoni Tokarczyk (pozwany)"
        ),
        "kategoria": "Dekret o kozę / Zapis poręczenia za młynarkę / Dekret rzeźników o cielę",
        "opis_sprawy": (
            "1) Dokończenie dekretu Niewiernego Leyby Czapnika przeciw pastuchom Jakubowi Latoszowiczowi i Jędrzejowi Wójtowskiemu (nakaz przysięgi pastuchów). "
            "2) Zapis poręczenia Pawła Biegaja za Maryannę Stanisławową Wilczyńską przeszłą młynarkę kraśnicką a teraźniejszą bełżycką, aresztowaną przez Niewiernego Leybusia Ayzykowicza o 22 zł i 2 skóry bydlęce (podpisy krzyżami: Paweł Biegaj +, Maryanna Wilczyńska +). "
            "3) Początek dekretu rzeźników Dawida, Mośka i Jakuba przeciw Antoniemu Tokarczykowi o cielę kupione za 6 zł na Pańskim Dzieńcu w Lublinie."
        ),
        "kwoty_i_podatki": "22 zł i 2 skóry bydlęce (dług Wilczyńskiej), 6 zł (cielę)",
        "transkrypcja": (
            "149\n"
            "...Sąd nakazał pastuchom aby przysięgę wykonali iako tey kozy nie zabili.\n"
            "Sub eodem Actu\n"
            "Stanąwszy Paweł Biegaj dobrowolnie zaręczył za Maryannę Stanisławową Wilczyńską przeszłą młynarkę kraśnicką a teraźnieyszą bełżycką, aresztowaną przez Niewiernego Leybusia Ayzykowicza o złotych dwadzieścia dwa y dwie skóry bydlęce. Podpisali się krzyżami: Paweł Biegaie +, Maryanna Wilczyńska +.\n"
            "Sub eodem Actu\n"
            "W sprawie y akcyi między Niewiernymi rzeźnikami Dawidem, Mośkiem y Jakubem Aktorami a Pozwanym Uczciwym Antonim Tokarczykiem o cielę kupione za złotych sześć na Pańskim Dzieńcu w Lublinie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "308",
        "pagina": "pag. 149v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Dawid (rzeźnik, aktor); Mosiek (rzeźnik, aktor); Jakub (rzeźnik, aktor); Antoni Tokarczyk (pozwany); "
            "Leybuś Ayzykowicz [Czyżykowicz?] (Niewierny, gospodarz zakładu); Żona Leybusia Ayzykowicza; "
            "Maciej Kapuściński (mieszczanin urzędowski, protestant); Szymon Dudek (pozwany); Wawrzyniec Pefsoniak (pozwany)"
        ),
        "kategoria": "Dekret rzeźników vs Antoni Tokarczyk / Protestacja o pobicie talerzem",
        "opis_sprawy": (
            "1) Dokończenie dekretu rzeźników Dawida, Mośka i Jakuba przeciw Antoniemu Tokarczykowi (zakład 4 zł i flaszka miodu u Leybusia Ayzykowicza / Czyżykowicza i jego żony; nakaz oddania 4 zł zakładu, flaszki miodu i 2 zł rzeźnikom, 4 grzywny Dworowi, 2 grzywny sądowi, 4 dni więzienia). "
            "2) Protestacja w dzień św. Kiliana [8 VII] 1743 r. Macieja Kapuścińskiego mieszczanina urzędowskiego przeciw Szymonowi Dudkowi i Wawrzyńcowi Pefsoniakowi o pobicie talerzem w głowę (talerz na dwoje rozłupany), przekąszenie palca i 8 policzków."
        ),
        "kwoty_i_podatki": "4 zł zakładu + flaszka miodu + 2 zł (rzeźnikom), 4 grzywny (Dworowi), 2 grzywny (sądowi)",
        "transkrypcja": (
            "149v\n"
            "...gdzie zakład był o złotych cztery y flaszkę miodu u Leybusia Ayzykowicza y żony iego. Sąd nakazał aby pozwany oddał rzeźnikom złotych cztery zakładu, flaszkę miodu y złotych dwa, Dworowi grzywien cztery, Sądowi grzywien dwie, a w więzieniu siedział dni cztery.\n"
            "Actum Crasnicij Ipso Festo Sancti Kiliani Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Maciey Kapuściński Mieszczanin Urzędowski protestował się przeciwko Szymonowi Dudkowi y Wawrzyńcowi Pefsoniakowi o pobicie talerzem w głowę aż się talerz na dwoie rozłupał, przekąszenie palca y ośm policzków."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "309",
        "pagina": "pag. 150",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wawrzyniec Pefsoniak (protestant); Marcinowa Ćwiekowa (pozwana); "
            "Wawrzyniec Jazdzyk (protestant); Augustyn Piasecki (protestant); Dawid Zoruchowicz (Niewierny, pozwany); "
            "Stanisław Kilianek (wizytator szkody); Mikołaj Nowaczek (wizytator szkody); "
            "Adam Pefsoniak (Burmistrz, pozwany zaocznie); Michał Pefsoniak (brat rodzony Adama, aktor)"
        ),
        "kategoria": "Protestacje o zniewagi i szkodę końską / Dekret zaoczny braci Pefsoniaków",
        "opis_sprawy": (
            "1) Protestacja przed św. Małgorzatą 1743 r. Wawrzyńca Pefsoniaka przeciw Marcinowej Ćwiekowej o zniewagi na rynku i w gospodzie, przez co stracił woreczek z 6 zł. "
            "2) Protestacja Wawrzyńca Jazdzyka i Augustyna Piaseckiego przeciw Dawidowi Zoruchowiczowi i innym Żydom o szkodę końską na Suchyńskich półłankach (30 snopów żyta, 6 prosa, 4 grochu — wizytatorowie Stanisław Kilianek i Mikołaj Nowaczek). "
            "3) Skazanie zaocznie (contumax) burmistrza Adama Pefsoniaka w sprawie przeciw bratu rodzonemu Michałowi Pefsoniakowi na 6 grzywien i tydzień więzienia."
        ),
        "kwoty_i_podatki": "6 zł (utracony woreczek); 30 snopów żyta, 6 prosa, 4 grochu; 6 grzywien (kara zaoczna)",
        "transkrypcja": (
            "150\n"
            "Przed tymże Urzędem przed Świętą Małgorzatą Roku Pańskiego 1743 protestował się Wawrzyniec Pefsoniak przeciwko Marcinowey Ćwiekowey o zniewagi w rynku y na gospodzie, przez co woreczek z sześcią złotych stracił.\n"
            "Sub eodem Actu\n"
            "Protestowali się Wawrzyniec Jazdzyk y Augustyn Piasecki przeciwko Dawidowi Zoruchowiczowi y inszym Żydom o szkodę końską na Suchyńskich półłankach w życie snopów trzydzieści, w prosie sześć, w grochu cztery, co wizytowali Stanisław Kilianek y Mikołay Nowaczek.\n"
            "Sub eodem Actu\n"
            "W sprawie między Michałem Pefsoniakiem Aktorem a Bratem iego rodzonym Adamem Pefsoniakiem Burmistrzem Pozwanym. Ponieważ pozwany nie stanął, Sąd skazał go zaocznie (contumax) na grzywien sześć y tydzień więzienia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "310",
        "pagina": "pag. 150v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Adam Pefsoniak (Burmistrz, apelujący); Michał Pefsoniak (aktor); "
            "Maciej Latoszowicz (protestant / pozwany); Antoni Latoszowicz (pozwany / protestant); "
            "Franciszek Potokowicz (Sławetny, manifestant); Paweł Świetliński (szwagier Franciszka Potokowicza, pozwany); "
            "Berek Markowicz (Niewierny, wzm. o wyjściu z jego izby)"
        ),
        "kategoria": "Apelacja do Trybunału Zamoyskiego / Manifestacje i obdukcje",
        "opis_sprawy": (
            "1) Apelacja Adama Pefsoniaka od dekretu zaocznego do Trybunału Zamoyskiego. "
            "2) W dzień NMP Szkaplerznej [16 VII] 1743 r.: Manifestacja Macieja Latoszowicza przeciw Antoniemu Latoszowiczowi o nachodzenie w chałupie oraz wzajemna obdukcja Antoniego Latoszowicza przeciw Maciejowi Latoszowiczowi. "
            "3) Manifestacja Sławetnego Franciszka Potokowicza przeciw szwagrowi Pawłowi Świetlińskiemu o zniewagę przy wyjściu z izby Berka Markowicza (porównanie do psa leżącego pod ławą i starego kpa)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "150v\n"
            "...od którego dekretu Adam Pefsoniak appellował do Trybunału Zamoyskiego.\n"
            "Actum Crasnicij Ipso Festo Beatissimae Virginis Mariae de Monte Carmelo Anno Dni 1743.\n"
            "Manifestował się Maciey Latoszowicz przeciwko Antoniemu Latoszowiczowi o nachodzenie w chałupie, a nawzaiem Antoni Latoszowicz uczynił obdukcyą przeciwko Maciejowi Latoszowiczowi.\n"
            "Sub eodem Actu\n"
            "Manifestował się Sławetny Franciszek Potokowicz przeciwko szwagrowi swemu Pawłowi Świetlińskiemu iż przy wyjściu z izby Berka Markowicza znieważył go słowy, przyrównywaiąc do psa leżącego pod ławą y starego kpa."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "311",
        "pagina": "pag. 151",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Maciej Frug (poszkodowany / protestant); Jakub Troyczak (przypisany o szkodę / taksator); "
            "Mikołaj Grzymek (Ławnik, deputowany); Andrzej Sadowski (Pisarz, deputowany); Bartłomiej Rzadkowski (deputowany); "
            "Soszykowa [Łukaszowa?] Kępina (aktorka); Tomasz Młynarczyk (pozwany / świadek); "
            "Wawrzyniec Jazdzyk (taksator); Antoni Tokarczyk (taksator); "
            "Tomaszowa Kępina (pozwana); Dziewczyna Tomaszowej Kępiny (pastuszka); Córka Tomasza Młynarczyka (pastuszka)"
        ),
        "kategoria": "Wizja i taksy szkód polnych / Dekret o skaleczenie wieprzka",
        "opis_sprawy": (
            "1) Wizja szkody w owsie (10 snopów) i w życie (2 snopy) Macieja Fruga przypisanej Jakubowi Troyczakowi (deputowani: Mikołaj Grzymek ławnik, Andrzej Sadowski pisarz, Bartłomiej Rzadkowski). "
            "2) Dekret ze środy przed św. Piotrem w Okowach 1743 r. w sprawie Soszykowej [Łukaszowej?] Kępiny przeciw Tomaszowi Młynarczykowi o skaleczenie wieprzka w oborze (9 zł + 2 dni więzienia). "
            "3) Taksa szkody w marchwi (4 zł) na instancję Tomasza Młynarczyka (Jakub Troyczak, Wawrzyniec Jazdzyk, Antoni Tokarczyk). "
            "4) Początek protestacji Macieja Fruga przeciw Tomaszowej Kępinie o wypasanie zboża przez 5 sztuk bydła (dziewczyna Kępiny i córka Młynarczyka)."
        ),
        "kwoty_i_podatki": "9 zł (wieprzek), 4 zł (taksa marchwi); 10 snopów owsa, 2 snopy żyta",
        "transkrypcja": (
            "151\n"
            "Wizya szkody w owsie snopów dziesięć y w życie snopów dwa Macieia Fruga przypisaney Jakubowi Troyczakowi przez Mikołaia Grzymka Ławnika, Andrzeia Sadowskiego Pisarza y Bartłomieia Rzadkowskiego.\n"
            "Actum Feria Quarta ante Festum Sancti Petri ad Vincula Anno Dni 1743.\n"
            "W sprawie między Soszykową [Łukaszową?] Kępiną Aktorką a Tomaszem Młynarczykiem o skaleczenie wieprzka w oborze. Sąd nakazał złotych dziewięć y dni dwa więzienia.\n"
            "Taxa szkody w marchwi na instancyą Tomasza Młynarczyka na złotych cztery przez Jakuba Troyczaka, Wawrzyńca Jazdzyka y Antoniego Tokarczyka.\n"
            "Protestował się Maciey Frug przeciwko Tomaszowey Kępinie o wypasanie zboża przez pięć sztuk bydła, które pasły dziewczyna Kępiny y córka Młynarczyka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "312",
        "pagina": "pag. 151v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Maciej Frug (protestant); Tomaszowa Kępina (pozwana); Tomasz Młynarczyk (świadek); "
            "Jakub Latoszowicz (aktor, pastuch trzody miejskiej); Józef Zysko [Zysko] (pozwany); "
            "Wojciech Ćwieka (młodzian, syn Wojciecha Ćwieki, pozwany); Wojciech Ćwieka (ojciec)"
        ),
        "kategoria": "Obdukcja i dekret o pobicie pastuchów na wygonie miejskim",
        "opis_sprawy": (
            "1) Dokończenie protestacji Macieja Fruga przeciw Tomaszowej Kępinie (świadek Tomasz Młynarczyk). "
            "2) W poniedziałek przed Przemienieniem Pańskim [5 VIII] 1743 r.: Obdukcja Jakuba Latoszowicza pobitego przez syna Wojciecha Ćwieki i Józefa Zyskę. "
            "3) W dzień Przemienienia Pańskiego [6 VIII] 1743 r.: Dekret Jakuba Latoszowicza przeciw Józefowi Zysce i Wojciechowi Ćwiece młodzianowi o pobicie pastuchów trzody miejskiej na wygonie miejskim (Józef Zysko: 3 grzywny aktorowi, 2 grzywny sądowi, 2 dni więzienia; Wojciech Ćwieka: 2 grzywny aktorowi, 1 grzywna sądowi, 2 dni więzienia)."
        ),
        "kwoty_i_podatki": "Józef Zysko: 3 grzywny (aktorowi) + 2 grzywny (sądowi); Wojciech Ćwieka: 2 grzywny (aktorowi) + 1 grzywna (sądowi)",
        "transkrypcja": (
            "151v\n"
            "...na co ma świadka Tomasza Młynarczyka.\n"
            "Actum Crasnicij Feria Secunda ante Festum Transfigurationis Domini Anno Dni 1743.\n"
            "Obdukcya Jakuba Latoszowicza pobitego przez syna Woyciecha Ćwieki y Józefa Zyskę.\n"
            "Actum Ipso Festo Transfigurationis Domini Anno Dni 1743.\n"
            "W sprawie y akcyi między Jakubem Latoszowiczem Aktorem a Józefem Zyską y Woyciechem Ćwieką młodzianem o pobicie pastuchów trzody mieyskiey na wygonie mieyskim. Sąd nakazał aby Józef Zysko dał aktorowi grzywien trzy, sądowi grzywien dwie y w więzieniu siedział dni dwa; Woyciech zaś Ćwieka aktorowi grzywien dwie, sądowi grzywnę iednę y w więzieniu siedział dni dwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "313",
        "pagina": "pag. 152",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Jakub Latoszowicz (aktor); Józef Zysko (pozwany); Wojciech Ćwieka (pozwany); "
            "Michał Grymuza (młodszy cechmistrz szewski, protestant / aktor); Piotr Potokowicz (pozwany); "
            "Jędrzejowa Zdybiowiczowa (wdowa, protestantka); Córka Jędrzejowej Zdybiowiczowej; "
            "Adam Pefsoniak (pozwany); Małżonka Adama Pefsoniaka (pozwana); Żydówka Leybusiowa (nabywczyni gęsi)"
        ),
        "kategoria": "Protestacja cechmistrza szewskiego / Protestacja o zajęcie gęsi / Dylacja",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jakuba Latoszowicza przeciw Zysce i Ćwiece. "
            "2) Przed św. Bartłomiejem 1743 r.: Protestacja młodszego cechmistrza szewskiego Michała Grymuzy przeciw Piotrowi Potokowiczowi o trzykrotne uderzenie w policzek i dług 2 zł 5 gr (od Zielonych Świątek za dwie pary podszycia). "
            "3) Protestacja Jędrzejowej Zdybiowiczowej wdowy przeciw Adamowi Pefsoniakowi i jego żonie o zajęcie gęsi przedanych z córką Żydówce Leybusiowej. "
            "4) Początek dylacji w sprawie Michała Grymuzy przeciw Piotrowi Potokowiczowi."
        ),
        "kwoty_i_podatki": "2 zł 5 gr (dług za dwie pary podszycia)",
        "transkrypcja": (
            "152\n"
            "...y pod vadium zwykłym.\n"
            "Przed Świętym Bartłomieiem Roku Pańskiego 1743.\n"
            "Protestował się młodszy cechmistrz szewski Michał Grymuza przeciwko Piotrowi Potokowiczowi o trzykrotne uderzenie w policzek tudzież o dług złotych dwa y groszy pięć od Zielonych Świątek za dwie pary podszycia.\n"
            "Sub eodem Actu\n"
            "Protestowała się Jędrzeiowa Zdybiowiczowa wdowa przeciwko Adamowi Pefsoniakowi y żonie iego o zaięcie gęsi przedanych z córką Żydówce Leybusiowey.\n"
            "W sprawie między Michałem Grymuzą Aktorem a Piotrem Potokowiczem Pozwanym Sąd daie dyllacyą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "314",
        "pagina": "pag. 152v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Michał Grymuza (cechmistrz szewski, aktor); Piotr Potokowicz (pozwany); "
            "Stanisław Kidacz (2dus Testis); Jan Boguta (obecny); Antoni Szulciński (obecny); "
            "Jędrzejowa Zdybiowiczowa (wdowa, aktorka); Kazimierz Słomkowski (aktor); Małżonka Kazimierza Słomkowskiego (aktorka); "
            "Adam Pefsoniak (pozwany); Małżonka Adama Pefsoniaka (pozwana); Leybuś Eliaszowicz (Niewierny, nabywca gęsi)"
        ),
        "kategoria": "Inkwizycja i dekret w cechu szewskim / Sprawa o dwie gęsi",
        "opis_sprawy": (
            "1) Inkwizycja na instancję Michała Grymuzy (1mus Testis w obecności Stanisława Kidacza, Jana Boguty i Antoniego Szulcińskiego o szyciu skór u Piotra Potokowicza; 2dus Testis Stanisław Kidacz). "
            "2) Dekret Michała Grymuzy przeciw Piotrowi Potokowiczowi: 1 funt wosku do cechu, 2 grzywny aktorowi, 1 grzywna sądowi, więzienie, a dług odesłany do cechu. "
            "3) Początek dekretu w sprawie Jędrzejowej Zdybiowiczowej wdowy i Kazimierza Słomkowskiego z małżonką przeciw Adamowi Pefsoniakowi i jego żonie o dwie gęsi sprzedane Niewiernemu Leybusiowi Eliaszowiczowi."
        ),
        "kwoty_i_podatki": "1 funt wosku (do cechu), 2 grzywny (aktorowi), 1 grzywna (sądowi)",
        "transkrypcja": (
            "152v\n"
            "Inkwizycya na instancyą Michała Grymuzy przy obecności Stanisława Kidacza, Jana Boguty y Antoniego Szulcińskiego względem szycia skór u Piotra Potokowicza; 2dus Testis Stanisław Kidacz.\n"
            "Sąd między Michałem Grymuzą Aktorem a Piotrem Potokowiczem nakazał pozwanemu funt ieden wosku do cechu, aktorowi grzywien dwie, sądowi grzywnę iednę y więzienie, a dług do cechu odesłał.\n"
            "W sprawie y akcyi między Jędrzeiową Zdybiowiczową wdową y Kazimierzem Słomkowskim z małżonką Aktorami a Pozwanym Adamem Pefsoniakiem y żoną iego o dwie gęsi przedane Niewiernemu Leybusiowi Eliaszowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "315",
        "pagina": "pag. 153",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Jędrzejowa Zdybiowiczowa (wdowa, aktorka); Kazimierz Słomkowski (aktor); Małżonka Kazimierza Słomkowskiego (aktorka); "
            "Adam Pefsoniak (pozwany); Małżonka Adama Pefsoniaka (pozwana); "
            "Józef Godowski (komplanator / arbiter); Michał Grymuza (komplanator / arbiter); "
            "Antoni Petrykowski (komplanator / arbiter); Maciej Latoszowicz (komplanator / arbiter)"
        ),
        "kategoria": "Dylacja na komplanację / Komplanacja arbitrów vs Adam Pefsoniak",
        "opis_sprawy": (
            "1) Dokończenie sprawy o dwie gęsi (Pefsoniakowie zabrali gęsi, zarzucili złodziejstwo i połamali im nogi — dylacja na komplanację po dwóch sąsiadów). "
            "2) W wigilię św. Bartłomieja [23 VIII] 1743 r.: Komplanacja czterech arbitrów (Józef Godowski, Michał Grymuza, Antoni Petrykowski, Maciej Latoszowicz) w sprawie Kazimierza Słomkowskiego i Jędrzejowej Zdybiowiczowej przeciw Adamowi Pefsoniakowi — kara dla Pefsoniaka: 2 grzywny do Kaplicy Różańcowej, 2 grzywny stronie, 2 grzywny sądowi, 3 dni więzienia, przeprosiny i zwrot gęsi."
        ),
        "kwoty_i_podatki": "2 grzywny (Kaplica Różańcowa), 2 grzywny (stronie), 2 grzywny (sądowi)",
        "transkrypcja": (
            "153\n"
            "...gdzie Pefsoniakowie zabrawszy gęsi zadali złodzieystwo y nogi im połamali, na co Sąd daie dyllacyą na komplanacyą po dwóch sąsiadów.\n"
            "Actum in Vigilia Sancti Bartholomaei Apostoli Anno Dni 1743.\n"
            "Komplanacya przez czterech arbitrów uczyniona w sprawie Kazimierza Słomkowskiego y Jędrzeiowey Zdybiowiczowey przeciwko Adamowi Pefsoniakowi, na mocy którey Adam Pefsoniak ma dać grzywien dwie do Kaplicy Różańcowey, stronie grzywien dwie, sądowi grzywien dwie, w więzieniu siedzieć dni trzy, przeprosić y gęsi powrócić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "316",
        "pagina": "pag. 153v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Adam Pefsoniak (apelujący / pozwany); Józef Godowski (komplanator, manifestant); "
            "Michał Grymuza (komplanator, manifestant); Antoni Petrykowski (komplanator, manifestant); "
            "Maciej Latoszowicz (komplanator, manifestant); Szymon Szankiewicz (Wójt); "
            "Piotr Potokowicz (Sławetny, protestant); Antoni Dudkowicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Apelacja / Manifestacja komplanatorów o zniewagę / Protestacja",
        "opis_sprawy": (
            "1) Dokończenie komplanacji: Adam Pefsoniak nie kontentował się wyrokiem i apelował do Komisarza; podpisy krzyżami komplanatorów: Józef Godowski +, Michał Grymuza +, Antoni Petrykowski +, Maciej Latoszowicz +. "
            "2) Manifestacja tychże czterech komplanatorów przeciw Adamowi Pefsoniakowi o zniewagę w sądzie wójtowskim przy wójcie Szymonie Szankiewiczu i dwóch ławnikach („kazał diabła zjeść mówiąc nieraz diabła zjedzcie i waszą taką ugodę”). "
            "3) Początek protestacji Sławetnego Piotra Potokowicza przeciw Uczciwemu Antoniemu Dudkowiczowi."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "153v\n"
            "...od którey komplanacyi Adam Pefsoniak nie kontentuiąc się appellował do Kommissarza. Komplanatorowie podpisali się: Józef Godowski +, Michał Grymuza +, Antoni Petrykowski +, Maciey Latoszowicz +.\n"
            "Sub eodem Actu\n"
            "Manifestowali się ciż czterey komplanatorowie przeciwko Adamowi Pefsoniakowi iż w Sądzie Woytowskim przy Woycie Szymonie Szankiewiczu y dwóch Ławnikach znieważył ich mówiąc nieraz: diabła ziedźcie y waszą taką ugodę.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem protestował się Sławetny Piotr Potokowicz przeciwko Uczciwemu Antoniemu Dudkowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "317",
        "pagina": "pag. 154",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Franciszek Jazdzyk (Uczciwy, Eleemozynarz Bractwa Różańca Św., aktor); "
            "Bartłomiej Zdyb (Uczciwy, aktor); Wojciech Zakowski (Uczciwy, pozwany); Franciszek Zakowski (Uczciwy, pozwany); "
            "Maciej Frug (Uczciwy, protestant); Maryna (wzm. w zniewadze); Kaśka (wzm. w zniewadze); "
            "Jakub Ceralik (Niewierny, protestant)"
        ),
        "kategoria": "Dylacja / Protestacja o zarzut czarów / Protestacja o pobicie / Dekret o poranienie",
        "opis_sprawy": (
            "1) Dylacja do dnia jutrzejszego w sprawie Uczciwych Franciszka Jazdzyka i Bartłomieja Zdyba przeciw Uczciwemu Wojciechowi Zakowskiemu o pobicie i poranienie nocne na drodze z miasta do domu. "
            "2) Feria Quinta in Vigilia Sancti Matthaei [20 IX] 1742: Protestacja Uczciwego Macieja Fruga przeciw Wojciechowi Zakowskiemu o zniewagę na gospodzie i pomówienie o czary („że ty chowasz u siebie babę która cię uczy czarować... idź do Maryny aby do Kaski”). "
            "3) Protestacja Niewiernego Jakuba Ceralika przeciw Wojciechowi Zakowskiemu o pobicie bez rany („po coś ty do dziada chodził chciałeś mu głowę rozegnać”) i zelżenie („złemi duchami karmił”). "
            "4) Początek dekretu Franciszka Jazdzyka Eleemozynarza Bractwa Różańca Świętego Kraśnickiego przeciw Franciszkowi i Wojciechowi Zakowskim o poranienie w nocy (nakaz przysięgi dla aktora)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "154\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Franciszkiem Jazdzykiem y Bartłomieiem Zdybem Aktorami. A Pozwanemu Uczciwemu Woyciechowi Zakowskiemu oto ratione w nocy pobicia y poranienia Aktorów na drodze z Miasta do Domu idących w tey Sprawie daie Sąd dyllacyą do dnia iutrzeyszego ażeby Strony obiedwie pod temi Terminami stawały.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta in Vigilia Sancti Mathaei pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Frug solennie się protestował z wielkim żalem przeciw Uczciwemu Woyciechowi Zakowskiemu iż on zapomniawszy boiaźni Bożey y miłości bliźniego bez żadney dania okazyi na gospodzie zadał protestantowi że ty chowasz u siebie babę która cię uczy czarować tego ci dokażę, y to mówił na protestanta że się ładno dzieje kiedy się pod miedzą siedzi idź do Maryny aby do Kaski które słowa protestant ludźmi wiary godnemi oświadczy.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem protestował się Niewierny Jakub Ceralik przeciw Uczciwemu Woyciechowi Zakowskiemu który protestanta idącego po pod cieni... kurowało... bez rany go ić po coś ty do dziada chodził chciałeś mu głowę rozegnać y inszemi słowy nieobyczaynemi słowy znieważał y złemi duchami karmił na co ma świadectwo.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Franciszkiem Jazdzykiem Eleemozynarzem Bractwa Różańca Świętego Kraśnickiego Aktorem Sprawy. A Pozwanym Uczciwym Franciszkiem y Woyciechem Zakowskiem oto ratione poranienia Aktora w nocy idącego z miasta do swego domu któremu Aktorowi według wymowy przed Sądem w oczy Pozwanemu żeś mnie ty a nie kto inny poranił a Pozwany się tego zapiera żem ani cię widział ani bił. Więc Sąd nie mogąc słusznego dokumentu powziąć ponieważ świadectwa nie masz gdyż to w nocy się działo Zaczem Sąd nakazuie ażeby pomieniony Aktor przysiągł in hanc Juramenti rotam iako nie kto inny iego uranił tylko pozwany. Któremu Aktorowi rota przysięgi takowa ma bydź wykonana Ja Franciszek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "318",
        "pagina": "pag. 154v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Franciszek Jazdzyk (Eleemozynarz Bractwa Różańca Św., aktor); "
            "Bartłomiej Zdyb (aktor); Wojciech Zakowski (pozwany); "
            "Bractwo Różańca Świętego (poszkodowane o skrwawienie kapy i złamanie laski)"
        ),
        "kategoria": "Przysięga i dekret o napaść nocną oraz znieważenie kapy brackiej",
        "opis_sprawy": (
            "1) Dokończenie przysięgi Franciszka Jazdzyka (że idąc w nocy obok chałupy Wojciecha Zakowskiego, został przez niego uderzony dwa razy kijem w głowę i trzeci raz w rękę). "
            "2) Dekret Uczciwych Franciszka Jazdzyka i Bartłomieja Zdyba przeciw Uczciwemu Wojciechowi Zakowskiemu o pobicie, poranienie, pokrwawienie kapy brackiej i złamanie laski. Sąd skazał na: grzywnę aktorowi i grzywnę sądowi + 2 dni więzienia za uderzenie laską między łopatki, a przede wszystkim za nocną napaść i krzywdę bracką: kamień wosku i 5 grzywien Bractwu Różańca Św., 5 grzywien Franciszkowi Jazdzykowi, 5 grzywien sądowi, 3 grzywny Bartłomiejowi Zdybowi za skaleczenie w głowę oraz 2 dni więzienia (początek nakazu przeprosin przechodzi na pag. 155)."
        ),
        "kwoty_i_podatki": "1 grzywna + 1 grzywna; kamień wosku + 5 grzywien (Bractwu Różańca Św.), 5 grzywien (Jazdzykowi), 5 grzywien (sądowi), 3 grzywny (Zdybowi)",
        "transkrypcja": (
            "154v\n"
            "przysięgam Panu Bogu Wszechmogącemu że ia idąc do swey chałupy w nocy y miiaiąc chałupę Woyciecha Zakowskiego słyszałem głos iego że gadał na swym podworzu ale nie wiem z kim w tym wybiegłszy za mną y mnie dwa razy uderzył kiiem w głowę a trzeci raz w rękę na ziemi leżącego a nie kto inny y on mnie uranił y od niego krew wylewała a nie od kogo innego. Tenże pomieniony Franciszek po trzy razy przyklękał y palce dwa na Krucyfixie pokładał a Zakowski go podnosił z ziemi.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Franciszkiem Jazdzykiem y Bartłomieiem Zdybem Aktorami. A Pozwanym Uczciwym Woyciechem Zakowskim oto ratione poranienia y pobicia Aktorów idących w nocy na drodze publiczney do swych domów iako ich Obdukcya iest zapisana o poranieniu y pobiciu y o pokrwawieniu kapy brackiey y laski złamania. Sąd między stronami sprawy wyrozumiawszy y inkwizycye przesłuchawszy ponieważ się pokazało z inkwizycyi na Bartłomieia Zdyba że uderzył na gospodzie tąże laską między łopatki Woyciecha Zakowskiego od którego uderzenia nie spadała gdyż była zaapprobowana y dobrze oglądana, za które uderzenie Woyciechowi Zakowskiemu ma dać grzywnę iednę y sądowi drugą y w więzieniu aby siedział dwa dni. Woyciechowi zaś Zakowskiemu Sąd nakazuie ponieważ się ważył nocnym sposobem po łotrowsku zastępować na drodze publiczney niewinnego czyli winnego ranić y kaliczyć nie szukaiąc sprawiedliwości na Bartłomieia Zdyba do którego miał racyą o uderzenie laską bracką na gospodzie, za które pokaliczenie pokrwawienie tak aktorów tudzież kapy brackiey y laski złamanie, ma dać naprzód do Bractwa Różańca Świętego przez co ma bractwo wielką szkodę że pomieniony Franciszek Jazdzyk Eleemozynarz przez niedziel dwie z puszką nie chodził y ieszcze musieli bractwo na niego sumpt łożyć y kuracyą go uleczyć aby dał do tegoż Bractwa wosku kamień y za krzywdę bracką grzywien pięć, Franciszkowi Jazdzykowi za iego niewinną cierpliwość y omieszkanie grzywien pięć, Sądowi grzywien pięć, Bartłomiejowi Zdybowi za skaleczenie w głowę ma dać grzywien trzy y w więzieniu aby siedział za kłodą niedziel dwie aż do którego niewynidzie poki nie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "319",
        "pagina": "pag. 155",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wojciech Zakowski (pozwany, apelujący, kwitowany); Franciszek Jazdzyk (aktor); Bartłomiej Zdyb (aktor); "
            "Komisarz Generalny Ordynacyi Zamoyskiej (Wielmożny JMć Pan, instancja apelacyjna); "
            "Szymek Sołtys Prąskowski (wstawiający się za Zakowskim); X. Szymkowski (Przeor i Promotor Różańca Świętego w Kraśniku, podpis); "
            "Wojciech Grzesek (Uczciwy, protestant); Marcin Ćwiek (pozwany); "
            "Paweł Świetliński (Uczciwy, protestant); Augustyn Piasecki (pozwany)"
        ),
        "kategoria": "Apelacja / Kwitacja Bractwa Różańca Św. / Protestacje o kradzież zboża",
        "opis_sprawy": (
            "1) Dokończenie dekretu przeciw Wojciechowi Zakowskiemu (nakaz przeprosin Promotora Brackiego, Starszych Bractwa i strony; apelacja pozwanego do Komisarza Generalnego Ordynacyi Zamoyskiej). "
            "2) Feria Quarta ante Festum Sancti Francisci Confessoris [3 X] 1742: Kwitacja Wojciecha Zakowskiego po zapłaceniu grzywien Bractwu Różańca Św., stronie i sądowi oraz uwolnienie z więzienia za instancją Szymka Sołtysa Prąskowskiego (podpis własnoręczny: X. Szymkowski Przeor y Promotor Różańca Świętego w Kraśniku mpp). "
            "3) Feria Sexta post Festum Sancti Francisci [5 X] 1742: Protestacja Uczciwego Wojciecha Grzeska przeciw Marcinowi Ćwiekowi o kradzież 50 snopów jarej pszenicy z niwki (w stodole Ćwieki znaleziono 20 snopów). "
            "4) Początek protestacji Uczciwego Pawła Świetlińskiego przeciw Augustynowi Piaseckiemu o zabranie snopów pszenicy."
        ),
        "kwoty_i_podatki": "50 snopów jarej pszenicy (skradzionych), 20 snopów (odnalezionych)",
        "transkrypcja": (
            "155\n"
            "...iako iest dekretem nakazano a po wyjściu z więzienia aby przeprosił IMci Xięży Promotora Brackiego y Starszych tegoż Bractwa tudzież stronę aby przeprosił. Tym dekretem pozwany nie kontentował się appellował do Wielmożnego IMci Pana Kommissarza Generalnego Ordynacyi Zamoyskiey.\n"
            "Actum Crasnicij coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Francisci Confessoris pta Anno Dni 1742.\n"
            "Z dekretu nakazanego ferowanego sub Actu Feria Quinta in Vigilia Sancti Mathaei Apostoli Anno Dni 1742 będąc w więzieniu za kłodą osadzonym Uczciwy Woyciech Zakowski któremu grzywny są nakazane aby płacił do Bractwa Różańca Świętego Kraśnickiego, Bractwu, stronie y sądowi które grzywny oddał co się komu należało, z których odebrania grzywien iest kwitowany. A że zaś za poważną instancyą do Urzędu przez Uczciwego Szymka Sołtysa Prąskowskiego... za pomienionym Woyciechem Zakowskim ażeby był od więzienia wolny, które więzienie darowały mu y strony... przychylaiący się Sąd także y z swey strony daruie na co dla lepszey wagi IMć Xiądz Przeor y Promotor ręką własną podpisał się: X. Szymkowski Przeor y Promotor Różańca Świętego w Kraśniku mpp.\n"
            "Actum Crasnicij coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Francisci Confessoris pta Anno Dni 1742.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Woyciech Grzesek solennie się protestował przeciw Marcinowi Ćwiekowi który protestantowi zabrał kradzionym sposobem z niwki pszenice jarey snopów pięćdziesiąt, którey pszenicy wynalazło się w stodole nowey Marcina Ćwieki snopów dwadzieścia, którą będący na wizyi z Urzędu deputowani kazali przeliczyć co y powtóre protestant przeciw temuż pomienionemu protestuie się.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Paweł Świetliński z wielkim żalem protestował się przeciw Augustynowi Piaseckiemu który protestantowi zabrał snopami pszenicę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "320",
        "pagina": "pag. 155v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Paweł Świetliński (protestant); Augustyn Piasecki (pozwany); "
            "Szloma Czapnik (Żyd kraśnicki, aktor); Jakub Wojciechowski (Uczciwy, pozwany); Mosiek Eliaszowicz (Żyd, wzm. o sadku); "
            "Wulf Moskowicz (Niewierny, obywatel kraśnicki, protestant); Jan Boguta (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o zabicie krowy w sadku / Protestacja o pobicie na drodze",
        "opis_sprawy": (
            "1) Dokończenie protestacji Pawła Świetlińskiego przeciw Augustynowi Piaseckiemu (znaleziono pod tatarką w kopie 1 snop, a w pszenicy 2 snopy). "
            "2) Dekret Szlomy Żyda Kraśnickiego Czapnika przeciw Uczciwemu Jakubowi Wojciechowskiemu o stłuczenie i zabicie krowy w najętym sadku od Żyda Mośka Eliaszowicza (brak świadków; sąd zakazuje przysięgi i nakazuje pozwanemu oddać aktorowi 8 zł w tej instancji, a aktor ma mięso, skórę i wszystko z krowy sprzedać lub zjeść). "
            "3) Feria Sexta post Dominicam Sacratissimi Rosarii [12 X] 1742: Początek protestacji Niewiernego Wulfa Moskowicza obywatela kraśnickiego przeciw Uczciwemu Janowi Bogucie o pobicie na drodze publicznej jadącego do lasu po chrust do kuczki i zabranie tatarki na pokosach."
        ),
        "kwoty_i_podatki": "8 zł (za krowę)",
        "transkrypcja": (
            "155v\n"
            "którey naleziono w kopie pod tatarką pomienionego Piaseckiego snopów iedno a w pszenicy snopów dwa.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Szlomą Żydem Kraśnickim Czapnikiem Aktorem a Pozwanym Uczciwym Jakubem Woyciechowskim oto ratione krowy Aktorowey którą Aktor w sadek naięty który naiął u Żyda Mośka Eliaszowicza wganiał zdrową a Pozwany ią zawsze wyganiał, taż krowa niewiedząc z iakiey racyi że ostała bardzo chorą aż ią Aktor musiał kazać dorżnąć. Co Aktor na kogo innego nie ma porozumienia aby ią miał bić tylko na Pozwanego że on ią stłukł ponieważ na mięsie rany są zaiaśniałe które urzędni mężowie widzieli y tenże Aktor chce iuramentem poprawić iako ią nie kto inny stłukł tylko Pozwany, także y Pozwany chce się odprzysiądz iako iednak iey nie bił. Sąd między stronami sprawy wyrozumiawszy ponieważ strony obiedwie na to świadectwa żadnego nie maią, więc unikaiąc obrazy Pana Boga z obu stron nakazuie ponieważ się pokazało na Pozwanego że tę krowę ile razy wygnał Aktor a on ią zawsze wyganiał czego nie powinien był czynić ponieważ Aktor naięty miał sadek to mu wolno było paść w tym sadku. Więc pozwany ma dać Aktorowi eo instanti złotych ośm a Aktor ma sobie mięso, skórę y wszytko z tey krowy poprzydać czyli zieść.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Dominicam Sacratissimi Rosarii pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Wulf Moskowicz Obywatel Kraśnicki solennie się z wielkim żalem protestował przeciw Uczciwemu Janowi Bogucie który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta na drodze publiczney iadącego do lasu po chrust do kuczki zbił, nogami skopał, grzbietem mówiąc na protestanta że tatarkę na pokosach zabrał a protestant się iustyfikował... kto protestant na siebie grzywny wielkie żeby się na niego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "321",
        "pagina": "pag. 156",
        "data_rok": "1742 (wzm. 1726)",
        "osoby_i_podmioty": (
            "Wulf Moskowicz (Niewierny, protestant); Jan Boguta (pozwany); Michał (Woźny klasztorny, świadek); "
            "Kazimierz Barankowicz (Sławetny, aktor, syn Jana Barankowicza); "
            "Antoni Tokarczyk (Uczciwy, pozwany); Zofia Tokarczykowa (primo voto po Józefie Zdybiu, secundo voto Antoniego Tokarczyka małżonka, pozwana); "
            "Józef Zdyb (nieboszczyk, pierwszy mąż Zofii); Wojciech Szafrankowicz (niegdy zmarły, zbywca niwki); "
            "Jan Barankowicz (nieboszczyk, ojciec Kazimierza); Cech Kuśnierski (wierzyciel 50 zł); Rymarze (wierzyciele 30 zł)"
        ),
        "kategoria": "Dekret o niwkę Barankowiczowską i długi cechowe",
        "opis_sprawy": (
            "1) Dokończenie protestacji Wulfa Moskowicza przeciw Janowi Bogucie (świadek Michał Woźny klasztorny). "
            "2) Sub eodem actu [12 X 1742]: Dekret w sprawie Sławetnego Kazimierza Barankowicza przeciw Uczciwemu Antoniemu Tokarczykowi i Zofii (primo voto po nieboszczyku Józefie Zdybiu, secundo voto Antoniego Tokarczyka małżonce) o niwkę Barankowiczowską kupioną od niegdy zmarłego Wojciecha Szafrankowicza, obciążoną 50 zł długu do Cechu Kuśnierskiego (zapis Jana Barankowicza ojca aktora w aktach miejskich z Feria Quarta post Dominicam Laetare 1726 r.) i 30 zł długu rymarskiego od lat 60 (karta zagorzała). Sąd nakazuje aktorowi oddać pozwanym 50 zł, odcinając 20 zł za trzymanie niwki przez lat 60 (po 10 na rok), a po odebraniu 10 zł pozwani mają z niej ustąpić."
        ),
        "kwoty_i_podatki": "50 zł (dług Cechu Kuśnierskiego), 30 zł (dług rymarski), 20 zł (odcięte za 60 lat), 10 zł (do zapłaty przed ustąpieniem)",
        "transkrypcja": (
            "156\n"
            "pokazało że tatarki zabrał, na które bicie ma protestant świadectwo Michała Woźnego Klasztornego.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Kazimierzem Barankowiczem Aktorem Sprawy. A Pozwanym Uczciwym Antonim Tokarczykiem y Zofią pierwszego małżeństwa nieboszczyka Józefa Zdybia a powtórnego pomienionego Antoniego Tokarczyka małżonką oto ratione roli tey to niwki Barankowickiey kupioney od niegdy zmarłego Woyciecha Szafrankowicza, w którey niwce iest stay czworo, w teyże niwce iest na staiach troygu długu do Cechu Kuśnierskiego złotych pięćdziesiąt iako zapisem swym obwarował nieboszczyk Jan Barankowicz ociec aktora w Aktach Mieyskich gdzie ręką swoią własną podpisał się sub Actu Feria Quarta post Dominicam Laetare proxima Anno Dni 1726. Na tym zaś czwartym staiu było długu przez tegoż nieboszczyka Jana Barankowicza zaciągnionego od rymarzów złotych trzydzieści iako syn aktor przyznaje od lat sześćdziesiąt, y to staie do tych czas w tymże długu pomieniona Zofia z mężem swym trzymaią a żadnego dokumentu nie maią ani przed Sądem pokazali mówiąc że nam karta zgorzała. O czym od Sądu był pytany pomieniony Kazimierz Barankowicz iakim sposobem była ta karta pisana czyli do wytrzymania czyli do oddania tych zł 30. Sąd między stronami sprawy wyrozumiawszy y one zratynowawszy ponieważ to staie roli ieszcze za oyca nieboszczyka aktorowego to staie było trzymane a nie upominał się ani go wykupował tudzież y za possessyi aktorowey do tych czas trzymane iest a do tego że aktor z tym się odezwał że nie mogę przysięgać iakim sposobem ta karta była pisana czyli do oddania czyli do wytrzymania. Więc Sąd tedy nie maiąc słusznego y dowodnego dokumentu ani informacyi, unikaiąc między stronami obrazy Pana Boga nakazuie aktorowi aby oddał pozwanym małżonkom złotych pięćdziesiąt, a złotych dwadzieścia Sąd odcina za trzymanie przez lat 60 po groszy 10 na rok, po odebra-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "322",
        "pagina": "pag. 156v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Kazimierz Barankowicz (aktor, apelujący / zeznający / deputowany); Agnieszka Barankowiczowa (zeznająca); "
            "Anna Młynarska (córka Kazimierza i Agnieszki Barankowiczów, zeznająca); "
            "Jakub Latoszowicz (Uczciwy, nabywca niwki / deputowany); Antoni Tokarczyk (pozwany); Zofia Tokarczykowa (pozwana); "
            "Cech Kuśnierski (50 zł); Dominik Frankiewicz (Sławetnie Urodzony, poszkodowany); "
            "Józef Latoszowicz (Sławetny, Ławnik, deputowany); Mikołaj Grzymek (Ławnik, deputowany); Andrzej Sadowski (Pisarz, deputowany); "
            "Grzegorz Pilaszkiewicz (Sławetny, winowajca szkody); Augustyn Piasecki (Uczciwy, winowajca szkody); Kazimierz Rachoń (winowajca szkody)"
        ),
        "kategoria": "Apelacja / Donacja niwki Barankowiczowskiej / Wizja tatarki",
        "opis_sprawy": (
            "1) Dokończenie dekretu Barankowicza vs Tokarczykowie (strona aktorowa nie kontentowała się wyrokiem i apelowała do Najwyższych Sądów Trybunału Zamoyskiego). "
            "2) Dobrowolne zeznanie Kazimierza Barankowicza, Agnieszki Barankowiczowej i ich córki Anny Młynarskiej o ustąpieniu niwki Barankowiczowskiej (między Popowską a Barankowiczowską niwką) na rzecz Uczciwego Jakuba Latoszowicza za sumę 66 zł (16 zł do rąk własnych, 50 zł do Cechu Kuśnierskiego); podpisy krzyżami. "
            "3) Wizja tatarki popasionej Sławetnie Urodzonego Dominika Frankiewicza przez deputowanych (Józef Latoszowicz, Mikołaj Grzymek ławnicy, Andrzej Sadowski pisarz, Kazimierz Barankowicz i Jakub Latoszowicz) — winni szkody: Sławetny Grzegorz Pilaszkiewicz, Uczciwy Augustyn Piasecki i Kazimierz Rachoń."
        ),
        "kwoty_i_podatki": "10 zł (z dekretu); 66 zł (donacja niwki: 16 zł do rąk + 50 zł do Cechu Kuśnierskiego)",
        "transkrypcja": (
            "156v\n"
            "niu złotych 10 aby z staia pozwani ustąpili y więcey się nie upominali aktorowi. Tym dekretem strona aktorowa nie kontentowała się ale appellowała do Naywyższych Sądów Trybunału Zamoyskiego.\n"
            "Sub eodem Actu\n"
            "Niżey na podpisach naszych wyrażeni zeznaiemy dobremi rękami że my Uczciwemu Jakubowi Latoszowiczowi naszey niwki nazwaney Barankowiczowskiey leżącey między miedzami z iedney Popowskiey niwki z drugiey strony Barankowiczowskiey przedali za summę złotych sześćdziesiąt sześć krom kosztów do rąk naszych wzięliśmy zł szesnaście a złotych pięćdziesiąt powinien będzie oddać do Cechu Kuśnierskiego do którey niwki przypuściliśmy pomienionego Jakuba Latoszowicza do wieczney intromissyi y iuż się nie powinniśmy interessować do tey niwki ani żadney przeszkody czynić tak my sami iako y Anna córka nasza która będąc przy daniu tey karty iako pisać nieumieiętna swą ręką znak krzyża świętego położyła iako donacyą uczyniła: Kazimierz Barankowicz +, Agnieszka Barankowiczowa, Anna Młynarska +.\n"
            "Sub eodem Actu\n"
            "Wizya tatarki popasioney Sławetnie Urodzonego Dominika Frankiewicza, do którey szkody naoglądania byli deputowani Sławetni mężowie Józef Latoszowicz, Mikołay Grzymek Ławnicy, Andrzej Sadowski Pisarz y do nich uproszony Sławetny Kazimierz Barankowicz y Uczciwy Jakub Latoszowicz, którzy szkody uznali kopę tatarki oddać, temu zaś spasieniu daią winę pomieniony Frankiewicz Sław. Grzegorzowi Pilaszkiewiczowi, Uczciwemu Augustynowi Piaseckiemu y Kazimierzowi Rachoniowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "323",
        "pagina": "pag. 157",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Kazimierz Barankowicz (Sławetny, manifestant); Grzegorz Pilaszkiewicz (Sławetny, pozwany); "
            "Dominik Frankiewicz (Sławetnie Urodzony, Organista, manifestant); "
            "Augustyn Piotrowczyk (Uczciwy, poszkodowany w tatarce); Sebastian Kozaczek (wskazany na pag. 157v)"
        ),
        "kategoria": "Manifestacje o pobicie i odbicie koni / Wizja tatarki",
        "opis_sprawy": (
            "1) Sabbathi post Dominicam Sacratissimi Rosarii [13 X] 1742: Manifestacja Sławetnego Kazimierza Barankowicza przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi o pobicie kijem przy kopach na własnym gruncie (obdukcja ran: za czuprynę, po głowie, obiedwie ręce, łopatki, noga nad kolanem). "
            "2) Manifestacja Sławetnie Urodzonego Dominika Frankiewicza Organisty przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi o gwałtowne odbicie koni ze szpitala (gdzie zostały zamknięte do komornika z zajętej tatarki) i odgrażanie się. "
            "3) Ipso Festo Sanctae Hedwigis [15 X] 1742: Początek wizji tatarki spasionej bydłem Uczciwego Augustyna Piotrowczyka (4 kopy 48 snopów tatarki)."
        ),
        "kwoty_i_podatki": "4 kopy 48 snopów tatarki (w tym 2 kopy 40 niespasionej, 1 kopa 14 potarganej)",
        "transkrypcja": (
            "157\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Sabbathi post Dominicam Sacratissimi Rosarii pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Kazimierz Barankowicz z wielkim żalem manifestował się przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi który zapomniawszy boiaźni Bożey y miłości bliźniego manifestanta na swym gruncie nocuiącego przy kopach naszedszy pomieniony Grzegorz Pilaszkiewicz wziął z tyłu za czuprynę, kiiem razy takowe pozadawał, na ręce obiedwie stłukł które od stłuczenia od palców aż do łokciów opuchłe y między łokciami sinie, na łopatkach siniaków dwa krwią zaszłych na dłoń wielkich, y trzeci siniak między łopatkami, lewa noga nad kolanem stłuczona y spuchła, na bok prawy manifestant utyskuie od kopania nogą. De iterum atq iterum manifestuie się na co manifestant ma świadectwo którzy świadkowie na gwałt przybiegli.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście Sławetnie Urodzony Dominik Frankiewicz Organista manifestował się przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi oto że pomieniony manifestant zaiął konie z swey tatarki które zaprowadził do szpitala y tam ich zamknął do komornika, tenże pomieniony Grzegorz Pilaszkiewicz ważył się wrota poruinować y konie wziął a mimo konie wziąt do izby przyszedł do manifestanta począł się wadzić y odgrażać mówiąc że mnie popamiętasz a ia cię y koni dać.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Ipso Festo Sanctae Hedwigis pta Anno Dni 1742.\n"
            "Wizya tatarki spasioney bydłem Uczciwego Augustyna Piotrowczyka którey tatarki według powieści pomienionego Augustyna Piotrowczyka kop 4 snopów 48, z tey tatarki wybrało się niespasioney kop dwie snopów czterdzieści, potarganey kopa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "324",
        "pagina": "pag. 157v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Augustyn Piotrowczyk (Uczciwy, poszkodowany); Sebastian Kozaczek (Uczciwy, winowajca spasienia); "
            "Paweł Świetliński (Uczciwy, aktor); Augustyn Piasecki (Uczciwy, pozwany); Koczonowny (urzędnik z dworu/miasta); "
            "Dominik Frankiewicz (Sławetnie Urodzony, aktor); Grzegorz Pilaszkiewicz (Sławetny, pozwany); "
            "Kazimierz Rachoń (Uczciwy, pozwany)"
        ),
        "kategoria": "Wizja tatarki / Dekret o pszenicę z nakazem przysięgi / Dylacja",
        "opis_sprawy": (
            "1) Dokończenie wizji tatarki Augustyna Piotrowczyka (winowajcą spasienia Uczciwy Sebastian Kozaczek). "
            "2) Feria Sexta post Festum Sancti Lucae [19 X] 1742: Dekret Uczciwego Pawła Świetlińskiego przeciw Uczciwemu Augustynowi Piaseckiemu o 9 snopów pszenicy znalezionych pod tatarką i 2 snopy w pszenicy (przyprowadzone przez koczonownego). Sąd nakazuje pozwanemu odprzysiąc się samo trzec z dwoma sąsiadami, a tymczasem osadza go w więzieniu aż zapłaci koczonownemu. "
            "3) Dylacja do środy w sprawie Sławetnie Urodzonego Dominika Frankiewicza przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi o spasienie tatarki (aby wezwani zostali też Uczciwi Kazimierz Rachoń i Augustyn Piasecki)."
        ),
        "kwoty_i_podatki": "9 snopów + 2 snopy pszenicy; taksa koczonownego",
        "transkrypcja": (
            "157v\n"
            "iedna snopów czternaście któremu spaseniu daie winę Uczciwemu Sebastyanowi Kozaczkowi.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Lucae Apostoli et Evangelistae pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Świetlińskim Aktorem Sprawy a Pozwanym Uczciwym Augustynem Piaseckim oto ratione pszenicy snopów dziewięciu które Aktor wynalazł pod tatarką pozwanego snopów siedm y w pszenicy iego dwa snopki, do którey pszenice pozwany nie przyznaie się exkuzuiąc się żem o tey pszenicy nie wiedział ani mię karał tylko koczonowny który był pozwany przyprowadził z Urzędem iako to dzieią tey pszenice y kazał ią osadzić a oney pieczy żadney nie miał ani iey zwieść dawał. Sąd między stronami sprawy wyrozumiawszy ponieważ tenże koczonowny słuszney y dowodney inkwizycyi nie uczynił a uotta złodzieiska więc Sąd nakazuie pozwanemu ażeby pozwany samo trzec odprzysiągł się ze dwiema sąsiadami w przysięgę srogą iako tey koczonownemu nie karał brać pszenice ani namawiał na to aby brała, po wykonanym iuramencie ma sobie Aktor pszenicę odebrać tudzież swoich kosztów na tegoż koczonownego swego czasu rekwirować, Pozwanemu zaś Sąd nakazuie ażeby koczonownemu zapłacił który pokosowano u więzienia zato że więzienia osadzić dał a o nim żadney pieczy nie miał.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnie Urodzonym Dominikiem Frankiewiczem Aktorem Sprawy a Pozwanym Sławetnym Grzegorzem Pilaszkiewiczem oto ratione wypasienia tatarki Aktorowey któremu wypasieniu Aktor daie winę trzema mężom Uczciwym Pozwanemu iednemu y Uczciwym Kazimierzowi Rachoniowi y Augustynowi Piaseckiemu w tey sprawie daie Sąd dyllacyą do środy blisko przyszłey ażeby ci trzech wyżey wyrażeni dali pozwy tym o których wiedzą że w tey tatarce szkodę czynili ponieważ się przy Sądzie wymawiaią że nie tylko nasz dobytek w tey tatarce szkodę czynił, ci zaś pozwani maią bez pozwu na termin wyżey wyrażony stawać pod temi terminami."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "325",
        "pagina": "pag. 158",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Urząd Wójtowski i Ławniczy Kraśnicki (manifestant); Stanisław Kidacz (Sławetny, obwiniony o obrazę sądu); "
            "Paweł Świetliński (Uczciwy, aktor); Maciej Frug (Uczciwy, pozwany); Antoni Tokarczyk (wskazany w sprawie wieprzaka); "
            "Augustyn Piotrowczyk (Uczciwy, aktor); Sebastian Kozaczek (Uczciwy, pastuch, pozwany); "
            "Szymon Jettonek (świadek, 10 snopów); Olechowski (świadek, 6 snopów); Półchrzęsty (świadek, 4 snopy); Jędrzej Rymarczyk (świadek, 3 snopy)"
        ),
        "kategoria": "Manifestacja sądu przeciw Kidaczowi / Dylacja / Dekret o spasienie tatarki",
        "opis_sprawy": (
            "1) Manifestacja Urzędu Wójtowskiego i Ławniczego przeciw Sławetnemu Stanisławowi Kidaczowi za przyjście pijanym bez pozwu do izby sądowej podczas sądów i obrazę sądu („zadał Sądowi że niesłusznie sądzicie”). "
            "2) Feria Quarta ante Festum Sanctorum Simonis et Judae [24 X] 1742: Dylacja do piątku w sprawie Pawła Świetlińskiego przeciw Maciejowi Frugowi o zabicie wieprzaka (pozwany dał pozew Antoniemu Tokarczykowi). "
            "3) Dekret Uczciwego Augustyna Piotrowczyka przeciw Uczciwemu Sebastianowi Kozaczkowi o spasienie tatarki (1 kopa 14 snopów; jako pastuch wyganiał bydło w tatarkę; zeznania o zajęciu bydła: Szymon Jettonek 10 snopów, Olechowski 6, Półchrzęsty 4, Jędrzej Rymarczyk 3 — nakaz zwrotu 1 kopy tatarki, 1 grzywny sądowi i aresztu za niestawiennictwo)."
        ),
        "kwoty_i_podatki": "1 kopa 14 snopów tatarki (w tym 1 kopa do oddania); 1 grzywna (sądowi)",
        "transkrypcja": (
            "158\n"
            "Tenże Urząd Woytowski y Ławniczy solennie się manifestowali przeciw Sławetnemu Stanisławowi Kidaczowi który przyszedł w dom Woytowski podczas Sądów agituiących się bez żadnego pozwu ani nie miawszy żadney okazyi, będąc bardzo pijanym, zadał Sądowi że niesłusznie sądzicie co to nieraz mówił ale po kilku razy powtarzał że niesłusznie sądzicie.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctorum Simonis et Judae Apostolorum pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Świetlińskim Aktorem Sprawy a Pozwanym Uczciwym Macieiem Frugiem oto ratione zabicia wieprzaka którego pozwany z swoiey szkody zabił w tey sprawie daie Sąd dyllacyą do piątku blisko przyszłego ażeby pozwany dał pozew Antoniemu Tokarczykowi ponieważ przy nim tego prosiaka zabił y od niego darownym sposobem wyszedł pozwany zaś bez pozwu ażeby na termin wyżey wyrażony stawał.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym Uczciwym Sebastyanem Kozaczkiem oto ratione spasienia tatarki kopy iedney y snopów 14 iako się według wizyi urzędney pokazało. Sąd między stronami sprawy wyrozumiawszy ponieważ się podiął pasać pozwany bydło aktorowe a w ten dzień kiedy tę tatarkę spasiono nie kazał bydła paść ani swego ani aktorowego na co się aktor spuścił że pozwany będzie pasł ponieważ go nie opowiedział że bydło ono miał piecze więc Sąd nakazuie ażeby pozwany dał snopów 35: Szymon Jettonek sno. 10, Olechowski sno. 6, Półchrzęsty sno. 4, Jędrzey Rymarczyk sno. 3, snopów zaś 14 wytrąca się na bydło aktorowe, za koszta zaś Sąd przysądza aktorowi ziadki. Te zaś snopy tatarki ażeby od wyżey wyrażonych Sebastyan Kozaczek poodbierał y aktorowi ażeby kopę tatarki oddał. Za nieposłuszeństwo zaś że za pierwszym pozwem nie stanął ma dać sądowi grzywnę iednę y w więzieniu aby dzień siedział."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part12 + records_part13
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part13.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
