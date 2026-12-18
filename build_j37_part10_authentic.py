import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part10.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 226,
        "pagina": "fol. 110v",
        "data_rok": "1760 (27 II)",
        "osoby_i_podmioty": "Matyasz Kuśnierczyk (Świadek 5); Maciej Tokarczyk [Matyasz Tokarczyk] (Uczestnik zajścia); Kazimierz Pieczyński (Poszkodowany); Hayka (Żydówka); Walenty Jordel [Valentinus Jardel] (Uczciwy obywatel kraśnicki przysięgły, świadek 6); Matyasz Fruga (Pozwany)",
        "kategoria": "Inkwizycja świadków",
        "opis_sprawy": "Dokończenie zeznań Matyasza Kuśnierczyka (wepchnięcie Pieczyńskiego do komory u żydówki Hayki przez Macieja Tokarczyka). Świadek 6 Walenty Jordel (obywatel kraśnicki przysięgły) zeznał o kłótni w gospodzie i dwukrotnym rzuceniu się Matyasza Frugi z podniesioną ręką na Pieczyńskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 110v]\n"
            "...dopiero Maciey Tokarczyk porwawszy Pieczyńskiego wepchnął do komory, y tenże świadek zeznał że mało czapki mało był pasie gdyz ręka była gęsta do bicia, a żydówka Hayka wołała gwałtu ba co tego człeka biyecie poniewasz wama nic nie winien, więcey ten świadek nie słyszał ani widział.\n"
            "Sub eodem actu\n"
            "Testis 6tus Honestus Valentinus Jardel Civis Cras[nicensis] juratus sub Conscientia ante Imaginem Magni Crucifixi zeznał jako będąc w gospodzie u arendarki przody z sobą wadzili się z daleka ale Matyasz Fruga pobiegłszy do Pieczyńskiego tenże świadek że siedł z otwartą ręką y podniesioną y słyszał uderzenie, ale świadek nie widział ktory ktorego uderzył, w tymże materyi ludzie rozwadzili. Lecz Matyasz Fruga drugim razem z ręką podniesioną poszedł do Pieczyńskiego y wołaiąc ty taki owaki, bity sły-szał tenże świadek uderzenie, ale nie widział ktory ktorego uderzył. Więcey ten świadek nie widział ani zeznał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 227,
        "pagina": "fol. 111r",
        "data_rok": "1760 (29 II)",
        "osoby_i_podmioty": "Szymon Moszkowicz (Starozakonny obywatel kraśnicki, wnioskodawca wizji); Antoni Kołtun (Uczciwy mieszczanin kraśnicki, obwiniony); Antoni Suliczyński (Sławetny ławnik kraśnicki); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, świadek); Andrzej Sarowiak (Przysięgły woźny miejski)",
        "kategoria": "Wizja kradzieży drewna",
        "opis_sprawy": "Wpis z piątku po św. Macieju w roku przestępnym (29 II 1760 r.): wizja wyprowadzona przez starozakonnego Szymona Moszkowicza w sprawie kłód i drzewa zaciągniętych nocą do domostwa mieszczanina Antoniego Kołtuna, w obecności ławnika Antoniego Suliczyńskiego, Antoniego Panka i woźnego Andrzeja Sarowiaka (zaciągnięty areszt na kłody).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 111r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta post Festum Sancti Mathiae Anno Domini 1760.\n"
            "Wizyia wyprowadzona przez Starozakonnego Szyme Moszkowicza obywatela, ktory do Urzędu naszego uprosił sobie ażeby szkoda tegoż była opatrzona strony kradzionych kłud alias drzew leżących pod domostwem wyży wyrażonego, ktory nocnym sposobem były wykradzione przez uczciwego Antoniego Kołtuna Mieszczani[na] Kraśn[ickiego], do ktorego ślad od domostwa Szymona Moszkowicza ciągnie się do domostwa Antoniego Kołtuna, y czyściał Sławetni Antoni Suliczyński Ławnik zeznał, y uczciwy Antoni Panek przedmieszczanin Kraśnicki, y przy tym był woźny Andrzey Sarowiak przysięgły miasta, y tenże areszt uczynił od Urzędu naszego ażeby ta kłoda nie tykana była do rozsądku, y czyż świadkowie mierzyli ślad laskami, jako nie inne tylko te y miasta w Urzędzie naszym prezentowana y zapisana sądzi trzy dobrych."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 228,
        "pagina": "fol. 111v",
        "data_rok": "1760 (25 II)",
        "osoby_i_podmioty": "Szymon Moszkowicz (Starozakonny obywatel kraśnicki, aktor); Antoni Kołtun (Uczciwy mieszczanin kraśnicki, pozwany); Sebastian Zdybł [Sobestyan Zdybł] (Uczciwy zbywca drzewa)",
        "kategoria": "Sprawa o kradzież drewna",
        "opis_sprawy": "Wpis z poniedziałku po I Niedzieli Wielkiego Postu (25 II 1760 r.): sprawa starozakonnego Szymona Moszkowicza przeciw mieszczaninowi Antoniemu Kołtunowi o skradzione drzewo/kłodę (pozwany tłumaczył się, że kupił drzewo od Sebastiana Zdybła; sąd wyznaczył dylację do środy na świadków; ciąg dalszy na fol. 112r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 111v]\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasni[cense] Feria Secunda post Dominicam Quadragesimae Anno Domini 1760.\n"
            "W sprawie przez Starozakonnego Szymona Moszkowicza obywat[ela] Kraśn[ickiego] aktora sprawy z iedney, a pozwanego uczciwego Antoniego Kołtuna Mies[zczanina] Kraśn[ickiego] z drugiey, a to racyą drzewa alias kłud aktorowi od pozwanego skradzionych, jako się aktor skarżył przed Sądem naszym że nie inny kloc tylko moy bom go poznał y gotowem na to sumiennie poprzysiąc, pozwany zaś exkurował się y odwołał się na świadkow jako ia ten kloczek y inne drwa od uczciwego Sobestyana Zdybła kupił, y do tego tego rąbać obiecał stawić Sądowi naszemu. Lecz Sąd nasz obopulny uważaiąc pozwanego że się do tego nie poczuwa daie dylacyą na środę następuiącą ażeby pozwany z tego wywiodł się świadkami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 229,
        "pagina": "fol. 112r",
        "data_rok": "1760 (7 III)",
        "osoby_i_podmioty": "Antoni Kołtun (Pozwany); Szymon Moszkowicz (Aktor); Jan Łypa (Uczciwy przedmieszczanin kraśnicki, aktor); Jakub Zimnik [Jakub Zimniak] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Dylacja / Sprawa o kradzież paszy",
        "opis_sprawy": "Dokończenie dylacji w sprawie Szymona Moszkowicza z Antonim Kołtunem. Poniżej wpis z piątku przed św. Grzegorzem Papieżem (7 III 1760 r.): sprawa Jana Łypy przeciw Jakubowi Zimnikowi o kradzież paszy i owsianki ze stodoły (odroczona do poniedziałku na dowód i odwód).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 112r]\n"
            "...y siebie oczyści jako tego kloca nie skradł a dopiero obie strony bez pozwu stawać powinni, więc na terminie następuiącym dopiero Sądu naszego surowa nastąpi exekucyia.\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasnicensi Feria 6ta ante Festum Sancti Gregoryi Pontificis proxima Anno Domini 1760.\n"
            "W sprawie przez uczciwego Jana Łypy Przedm[ieszczanina] Kraśni[ckiego] aktora sprawy z iedney, a pozwanego uczciwego Jakuba Zimnika Przed[mieszczanina] Kraśni[ckiego] z drugiey, o kradzież paszy tak owsianki jako y jęczmionki wziętey z stodoły aktorowey przez pozwanego jako się aktor skarżył przed Sądem naszym, ale aktor lubo się skarżył lecz żadney nie dał Sądowi naszemu dobrey informacyi y w stodole swoiey powinien pomiarkować według sumienia wiele zginęło paszy, dla tey racyi Sąd nasz daie dylacyą na poniedziałek następuiący ażeby obie strony bez pozwu stawali tak na dowód jako na odwód, a dopiero Sądu naszego nastąpi exekucya surowa."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 230,
        "pagina": "fol. 112v",
        "data_rok": "1760 (7 III)",
        "osoby_i_podmioty": "Jan Łypa (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem); Jakub Zimnik [Jakub Zimniak] (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem)",
        "kategoria": "Ugoda i kwitacja",
        "opis_sprawy": "Ugoda zawarta 7 III 1760 r. między Janem Łypą (+) a Jakubem Zimnikiem (+), w której strony wzajemnie się kwitują ze wszelkich pretensji i zapisują wadium 14 grzywien oraz ćwierć roku wieży na stronę łamiącą zgodę.",
        "kwoty_i_podatki": "14 grzywien + ćwierć roku wieży (wadium)",
        "transkrypcja": (
            "[fol. 112v]\n"
            "Sub eodem actu.\n"
            "Poniewasz uczciwy Jan Łypa Przed[mieszczanin] Kraśnicki jako maiąc racyą do uczciwego Jakuba Zimniaka Przedm[ieszczanina] Kraśni[ckiego] racyą iakiegoś zadania w ktorey materyi wyży wyrażony uczciwy Jan Łypa kwituie, a gdyby ktokolwiek zadał iakie nie poczciwe rzeczy vadium zapisuie się pod grzywnami troie czternaście y wieży ćwierć roku a ieżeliby kiedy ktokolwiek tak strona ta iak y druga w iakieykolwiek materyi lub szkody pod temiż samemi grzywnami zapisuie się y wieżą, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdzaią:\n"
            "Jan Łypa (+)\n"
            "Jakub Zimniak (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 231,
        "pagina": "fol. 113r",
        "data_rok": "1760 (10 III)",
        "osoby_i_podmioty": "Glusia (Starozakonna wdowa, obywatelka kraśnicka, aktorka); Antoni Trujczak [Antoni Trojczak] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Sprawa o dług z karty",
        "opis_sprawy": "Wpis z poniedziałku przed św. Grzegorzem Papieżem (10 III 1760 r.): sprawa starozakonnej Glusi wdowy przeciw Antoniemu Trujczakowi o 18 zł długu na kartę podpisaną przez pozwanego (odroczona do środy na przeprowadzenie rachunku przy świadkach).",
        "kwoty_i_podatki": "18 złt (dług z karty)",
        "transkrypcja": (
            "[fol. 113r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnin[cense] Feria Secunda ante Festum Sancti Gregori Pontificis Anno Domini 1760.\n"
            "W sprawie przez Starozakonną Glusię żydówkę wdowę obywatel[kę] Kraśni[cką] aktorki sprawy z iedney, a pozwanego uczciwego Antoniego Truyczaka Przed[mieszczanina] Kraśnick[iego] z drugiey, a to racyą długu złot 18 na ktoren dług aktorka Sądowi naszemu produkowała kartę z podpisem ręki pozwanego. Sąd nasz uważywszy między stronami kontrowersyą, a że pozwany exkurował się że ia nie na tę kartę dawał tylko na insze pretensye, a aktorka powiedziała że mi pozwany po porachunku winien złot 18. Daie Dylacyą do środy następuiącey a to z tey racyi ażeby aktorka lepsze dokumenta rachunkow stawiła także y pozwany ażeby tych ludzi stawił Sądowi naszemu przy ktorych był porachunek y obie strony bez pozwu stawali, a dopiero surowa Sądu naszego nastąpi exekucyia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 232,
        "pagina": "fol. 113v",
        "data_rok": "1760 (10 III)",
        "osoby_i_podmioty": "Szymon Pniewowski (Sławetny ławnik kraśnicki, aktor); Antoni Trujczak [Antoni Trojczak] (Uczciwy przedmieszczanin kraśnicki, pozwany); Antoni Kołtun (Uczciwy mieszczanin kraśnicki, mistrz szewski, pozwany); Szymon Moszkowicz (Starozakonny obywatel kraśnicki, aktor)",
        "kategoria": "Dekret o dług / Dekret zaoczny",
        "opis_sprawy": "Dekret w sprawie ławnika Szymona Pniewowskiego przeciw Antoniemu Trujczakowi o areszt na 3 zł (pozwany ma oddać 3 zł aktorowi i zapłacić 1 grzywnę sądowi za przełamanie prawa, pod rygorem więzienia). Poniżej początek dekretu zaocznego przeciw mistrzowi szewskiemu Antoniemu Kołtunowi w sprawie Szymona Moszkowicza o skradzione kłody (ciąg dalszy na fol. 114r).",
        "kwoty_i_podatki": "3 złt (dług); 1 grzywna (Sądowi)",
        "transkrypcja": (
            "[fol. 113v]\n"
            "Sub eodem actu\n"
            "W sprawie przez Sławet[nego] Szymona Pniewowskiego Ław[nika] Kraśn[ickiego] aktora sprawy z iedney, a pozwanego uczciwego Antoniego Truyczaka Przed[mieszczanina] Kraśni[ckiego] z drugiey, a to racyą aresztu danego od zwierzchności danego od aktora, y aktor skarżył się że mi za aresztował u pozwanego złot 3 y ten areszt pozwany przyiął, y potym areszt wydał parobkowi zasługi co miał u pozwanego ad minimam y pozwany Prawo przełamał. Sąd nasz skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany instantaneo oddał aktorowi złot 3 za przełamanie Prawa Sądowi dać powinien grzywnę iednę, po przeczytanym Dekrecie pozwany powinien puść na więzienie y siedzieć putey pokiey strony y Sądu nie uspokoi.\n"
            "Sub eodem actu.\n"
            "Poniewasz uczciwy Antoni Kołton mieszczanin Kraśni[cki] kunsztu szewskiego Magister będąc pozwany od Starozakonnego Szymona Moszkowicza obywatela..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 233,
        "pagina": "fol. 114r",
        "data_rok": "1760 (10 III)",
        "osoby_i_podmioty": "Antoni Kołtun (Contumax); Szymon Moszkowicz (Aktor); Beniaminowa (Starozakonna obywatelka kraśnicka, aresztująca); Adam Radła (Sławetny ławnik kraśnicki); Józef Nowak (Uczciwy)",
        "kategoria": "Dekret zaoczny / Areszt / Kwitacja",
        "opis_sprawy": "Dokończenie dekretu zaocznego przeciw Antoniemu Kołtunowi (4 grzywny sądowi per medium i więzienie). Poniżej areszt położony przez żydówkę Beniaminową (pod nieobecność męża) na stajni sławetnego Adama Radły, który mimo wcześniejszej arendy sprzedał ją szwagrowi. Poniżej początek kwitacji z zapłaty 6 zł 15 gr przez Beniaminową dla Adama Radły (ciąg dalszy na fol. 114v).",
        "kwoty_i_podatki": "4 grzywny (Sądowi per medium); 6 złt 15 gr (zapłata za stajnię)",
        "transkrypcja": (
            "[fol. 114r]\n"
            "...obywatela Kraśnickiego racyą kłocow w nocy wziętych, o ktory ślad sam aktor pozwał kilka razy a Antoni Kołton nie stanął do Sądu według Dylacyi więc za nieposłuszeństwo Prawa Maydeburskiego Contumax zostaie, za co stronie dać powinien grzywien cztery Sądowi per medium y wieży za kłudką siedzieć będzie pokiey strony y Sądu nie uspokoi, y siebie kondemnaty nie zniesie aktor od kondemnaty zapisaney oddał grzywnę pod 12.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Starozakonna Beniaminowa obywatelka Kraśnicka w niebytności męża swego areszt położyła na staynię Sław[etnego] Adama Radły, ktory zaarendowawszy tę staynię wziąwszy pieniądze teraz szwagrowi swemu przedał y słowa nie dotrzymał, w ktorey materyi areszt przyięty w Urzędzie naszym do rozsądku.\n"
            "Sub eodem actu\n"
            "Starozakonna Beniaminowa obywatelka Kraśnicka dała złot 6 gro 15 Sławet[nemu] Adamowi Radłowi strony stayni przedaney..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 234,
        "pagina": "fol. 114v",
        "data_rok": "1760 (12 III)",
        "osoby_i_podmioty": "Józef Nowak (Uczciwy); Adam Radła (Sławetny ławnik, podpis); Dominik Frankiewicz (Pan organista kraśnicki, wierzyciel); Szymon Marszałkowski [Szymon Maszałkowski] (Zmarły dłużnik)",
        "kategoria": "Kwitacja / Oblata dokumentu z 1759 r.",
        "opis_sprawy": "Dokończenie kwitacji Adama Radły z odbioru 6 zł 15 gr od Józefa Nowaka. Poniżej wpis ze środy przed św. Józefem (12 III 1760 r.): oblata dokumentu z 20 I 1759 r. przyznającego panu Dominikowi Frankiewiczowi organiście kraśnickiemu prawo odbioru 54 zł 13 gr zaległej pensji za 1758 r. z domostwa pozostałego po zmarłym Szymonie Marszałkowskim (ciąg dalszy na fol. 115r).",
        "kwoty_i_podatki": "6 złt 15 gr (kwitacja); 54 złt 13 gr (zaległość organisty)",
        "transkrypcja": (
            "[fol. 114v]\n"
            "...przedaney y co wziął od uczciwego Jozefa Nowaka złot 6 gro 15 wyży wyrażony Adam Radła oddał rzetelnie y jako rzetelnie odebrał podpisuie się:\n"
            "Adam Radła mp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta ante Festum Sancti Josephi Sponsi B[eatae] V[irginis] Mariae proxima 1760 ano.\n"
            "Roboracya karty.\n"
            "Anno 1759 Die 20 Januaryi Daię Dokument P[anu] Dominikowi Frankiewiczowi Organiście memu, jakom mu z zasług jego własnych z Roku przeszłego 1758 wytrącam za dług mnie należący u Nieboszczyka P[ana] Szymona Marszałkowskiego złotych Polskich 54 gro 13 dico pięćdziesiąt cztery gro 13, ktore to złotych 54 gro 13 ma sobie P[an] Dominik Frankiewicz odebrać z własnego domostwa pozostałego po śmierci sław[etnego] Marszałkowskiego, y dla lepszey wiary temu rękę moią własną podpisuię się Dat[um] w Konwencie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 235,
        "pagina": "fol. 115r",
        "data_rok": "1760 (12 III)",
        "osoby_i_podmioty": "Jakub Melani Materczyński [X. Jakub Melani Materewski?] (Ksiądz proboszcz kraśnicki, podpis); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki, aktor); Matyasz Łapka (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Oblata proboszczowska / Sprawa o grabież",
        "opis_sprawy": "Zakończenie dokumentu z 20 I 1759 r. podpisanego przez ks. Jakuba Melaniego Materczyńskiego [Materewskiego?] proboszcza kraśnickiego. Poniżej sprawa sławetnego burmistrza Grzegorza Pilaszkiewicza przeciw mieszczaninowi Matyaszowi Łapce o wzięcie czapki z domu aktora (pozwany tłumaczył się, że wziął fant nie od aktora, lecz od jego syna; dylacja do piątku).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 115r]\n"
            "...wencie Kraśnickim Die et anno ut supra.\n"
            "X[iądz] Jakub Melani Materczyński [Materewski?] Proboszcz Kraśnicki mp.\n"
            "Co iest do akt ninieyszych przyięto y per extractum wydano.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sławet[nego] Grzegorza Pilaszkiewicza Burm[istrza] Kraśn[ickiego] aktora sprawy z iedney, a pozwanego uczciwego Matyasza Łapki Mieszcza[nina] Kraśni[ckiego] z drugiey, a to racyą wziętey czapki z domu aktora, jako się aktor skarżył przed Sądem naszym, a pozwany exkurował się żem ia aktora grabić nie kazał, tylko skarb kazał y do tego nie do aktora ale syna aktorowego to maiąc miałem racyą żem nie miał być agrawowany, y do tego nie siałem tego gruntu. Sąd nasz obopulny uważywszy między stronami kontrowersyą nakazuie dylacyą do piątku następuiącego, a to z tey racyi żeby pozwany aktora syna nie pozwał y skłoniwszy do tegoż racyi powinien pozwać, a dopiero Sądu naszego nastąpi exekucyia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 236,
        "pagina": "fol. 115v",
        "data_rok": "1760 (12 III)",
        "osoby_i_podmioty": "Glusia (Starozakonna wdowa, obywatelka kraśnicka, aktorka); Antoni Trujczak [Antoni Trojczak] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Sprawa o dług i rozliczenie zboża",
        "opis_sprawy": "Kontynuacja sprawy starozakonnej Glusi wdowy przeciw Antoniemu Trujczakowi o 18 zł długu: rozliczenie spłat w naturze i gotówce (żyta korzec po 10 zł, jęczmienia pół korca, miodu na 14 zł; spór o 4 zł i wycenę korca żyta 10 vs 12 zł). Sąd nakazuje pozwanemu przysięgę w piątek (ciąg dalszy na fol. 116r).",
        "kwoty_i_podatki": "18 złt (dług); 10 złt / 12 złt (żyto); 14 złt (miód)",
        "transkrypcja": (
            "[fol. 115v]\n"
            "Sub eodem actu.\n"
            "W sprawie przez Starozakonną Glusię wdowę obywat[elkę] Kraśni[cką] aktorki sprawy z iedney, a pozwanego uczciwego Antoniego Truyczaka Przed[mieszczanina] Kraśni[ckiego] z drugiey, a to racyą długu złot 18 o ktory aktorka skarżyła się przed Sądem naszym y kartę pisaną Sądowi naszemu produkowała, a pozwany exkurował się żem tyle nie winien poniewasz na ten dług dałem roznego zboża to iest korcy żyta y korzec jęczmienia y pieniędzmi złot 10, y miodu dałem na złot 14, y potym dałem puł korca żyta y puł korca jęczmienia y sama aktorka przyznała tylko w pierwszym zbożu neguie, aktorka że żyto było po złot 10 a jęczmień po złot 8, a pozwany rachuie sobie żyto po złot 12 a jęczmień po złotowych 10, y w tym sprzeczka zostaie złot 4. Lecz aktorka tylko o złotych 8 rekursuie od pozwanego. Sąd nasz ninieyszy obopulny skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany przysiągł w te rotę jako ia na tę kartę dawał y żadnego więcey długu nie winienem oprócz przyznanego złot 8 a na złotych 17 przysięgam..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 237,
        "pagina": "fol. 116r",
        "data_rok": "1760 (12 III)",
        "osoby_i_podmioty": "Antoni Trujczak [Antoni Trojczak] (Pozwany); Glusia (Aktorka); Matyasz Łypa (Uczciwy przedmieszczanin kraśnicki, manifestant); Andrzej Rzatkowski (Sławetny exaktor kraśnicki, pozwany)",
        "kategoria": "Dekret o przysięgę / Manifestacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Glusi wdowy (przysięga wyznaczona na piątek, aktorka powinna prowadzić rejestr trunków i pieniędzy). Poniżej manifestacja przedmieszczanina Matyasza Łypy przeciw exaktorowi kraśnickiemu Andrzejowi Rzatkowskiemu o niestawiennictwo w sądzie w sprawie pobicia.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 116r]\n"
            "...y na to sumiennie tak żem nie winien aktora żadnego szeląga oprócz złotego, y tę przysięgę naznacza Sąd nasz do piątku następuiącego ażeby pozwany trzeźwo przyszedłszy sumiennie poprawił, y odtąd tak aktorka jako y pozwany do siebie mieć pretensyi nie powinni gdyż się raz pretensyie Sąd nasz umarza wiecznemi czasy, a aktorka żeby sobie daie komu lub pieniądze lub trunek powinna reiestrować y rzetelnie opisować, aktorka skontentowała się Dekretem, pozwany także.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter stanąwszy uczciwy Matyasz Łypa Przed[mieszczanin] Kraś[nicki] solenie y iak naysolemniey manifestował się y protestował przeciw Sławet[nego] Andrzeia Rzatkowskiego Exaktora Kraśnickiego, ktory będąc pozwany od aktora strony pobicia nie stanął na termin następuiący. Więc aktor maiąc mitręgę y rowny expens prawny iterum atque iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 238,
        "pagina": "fol. 116v",
        "data_rok": "1760 (13 III)",
        "osoby_i_podmioty": "Szymon Moszkowicz (Starozakonny obywatel kraśnicki, podpis); Antoni Kołtun (Uczciwy mieszczanin kraśnicki, mistrz szewski, podpis krzyżykiem)",
        "kategoria": "Ugoda pod wadium",
        "opis_sprawy": "Wpis z czwartku przed św. Józefem (13 III 1760 r.): ugoda między starozakonnym Szymonem Moszkowiczem (podpis własnoręczny) a mistrzem szewskim Antonim Kołtunem (+) kończąca spór o drewno pod wadium 14 grzywien i 4 tygodni wieży.",
        "kwoty_i_podatki": "14 grzywien + 4 niedziele wieży (wadium)",
        "transkrypcja": (
            "[fol. 116v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 5ta ante Festum Sacti Josephi Sponsi B[eatae] V[irginis] Mariae proxima Anno Domini 1760.\n"
            "Poniewasz Starozakonny Szymon Moszkowicz obywatel Kraśnicki maiąc Prawo z uczciwym Antonim Kołtonem Mieszczan[inem] Kraśn[ickim] kunsztu szewskiego Magistrem strony zadania jakiegoś alias jakiegoś Drewna. Więc wyży wyrażony Szymon Moszkowicz wiecznemi czasy kwituie jako do tegoż Antoniego Kołtuna niema żadney racyi ani na potym sub vadio grzywien dwie czternaście y wieży niedziel 4 a gwarant to by lub cech lub ktoren Mieszczanin lub Przedmieszczanin kiedy kolwiek temu Antoniemu Kołtunowi zadać pod temiż grzywnami y wieżą popada, na co dla lepszey wiary y uwagi rękoma swemi podpisuią się:\n"
            "Szymon Moszkowicz\n"
            "Antoni Kołton znakiem Ś[więtym] utwierdza (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 239,
        "pagina": "fol. 117r",
        "data_rok": "1760 (14 III)",
        "osoby_i_podmioty": "Matyasz Łapka (Uczciwy mieszczanin kraśnicki, aktor); Tomasz Pilaszkiewicz (Uczciwy mieszczanin kraśnicki, pozwany); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki)",
        "kategoria": "Dekret o czynsz z gruntu",
        "opis_sprawy": "Wpis z piątku przed św. Józefem (14 III 1760 r.): sprawa mieszczanina Matyasza Łapki przeciw Tomaszowi Pilaszkiewiczowi o niezapłacony czynsz za sianie gruntu (dekret: aktor odda burmistrzowi Grzegorzowi żupkę, a pozwany zapłaci 1 zł 15 gr czynszu, koszty prawne, 1 grzywnę sądowi i przeprosi aktora).",
        "kwoty_i_podatki": "1 złt 15 gr (czynsz); 1 grzywna (Sądowi)",
        "transkrypcja": (
            "[fol. 117r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 6ta ante Festum Sacti Josephi Sponsi B[eatae] V[irginis] Mariae proxima Anno Domini 1760.\n"
            "W sprawie przez uczciwego Matyasza Łapki Mieszcz[anina] Kraśn[ickiego] aktora sprawy z iedney, a pozwanego uczciwego Tomasza Pilaszkiewicza Mieszcza[nina] Kraśni[ckiego] z drugiey, a to racyą czynszu nie winnie zapłaconego jako się aktor skarżył przed Sądem naszym że na tym gruncie żadney skiby nie siał a pozwany przyznał się że siał. Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby aktor Sławetnemu Grzegorzowi Bur[mistrzowi] oddał żupkę, a pozwany powinien oddać czynsz złot 1 gro 15 y za prawne koszta powinien dać grzywnę iednę y o to wszystko pozwany uczynić powinien deprekacyą, także zaś zostawuiąc pozwanemu ażeby za swoią krzywdę każdego pozwał, po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie pokiey według Sądu pozwany nie uczyni satysfakcyi, obie strony kontentowały się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 240,
        "pagina": "fol. 117v",
        "data_rok": "1760 (14 III)",
        "osoby_i_podmioty": "Matyasz Łypa (Uczciwy młodzian, mieszczanin kraśnicki, aktor); Andrzej Rzatkowski (Sławetny exaktor kraśnicki, pozwany); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Sprawa o zniesławienie",
        "opis_sprawy": "Sprawa młodziana Matyasza Łypy przeciw exaktorowi Andrzejowi Rzatkowskiemu i Łukaszowi Pałce o pomówienie o kradzież młynka (?) — odroczona na poniedziałek celem złożenia inkwizycji przez pozwanych i próby ugody za pośrednictwem przyjaciół.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 117v]\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Matyasza Łypy młodziana mieszczani[na] Kraś[nickiego] z iedney, a pozwanego Sławet[nego] Andrzeia Rzatkowskiego Exaktora Kraśn[ickiego] y uczciwego Łukasza Pałki Przed[mieszczanina] z drugiey, a to racyą zadania aktorowi jakiegoś złodzieystwa na ktore pozwany ma wywieść inkwizycyą. Lubo pozwanemu aktor zadał że młyn wziął, ale się aktor sam przyznał że z tego samego płacił. Sąd nasz obopulny skłoniwszy się do sprawiedliwości daie dylacyą na poniedziałek następuiący ażeby pozwany inkwizycyą rzetelną Sądowi naszemu produkował y obie strony bez pozwu stawali, pod ktorą dylacyą Sąd nasz obopulny nakazuie ażeby obie strony wziąwszy sobie po przyiacielu między sobą uczynili wieczną zgodę, a ieżeli zezwolić przyiaciele nie zgodzą więc obie strony na termin następuiący stawać powinni, a dopiero surowa nastąpi exekucyia.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 241,
        "pagina": "fol. 118r",
        "data_rok": "1760 (14 III)",
        "osoby_i_podmioty": "Glusia (Starozakonna wdowa, obywatelka kraśnicka, podpis); Antoni Trujczak [Antoni Trojczak] (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem); Mikołaj Biegaj [Mikołaj Biegay] (Sławetny dawny rajca, świadek); Dominik Frankiewicz (Organista kraśnicki, podpis własny)",
        "kategoria": "Komplanacja długu",
        "opis_sprawy": "Komplanacja między starozakonną Glusią wdową a Antonim Trujczakiem (+): z 18 zł długu pozwany zapłaci 8 zł w dwóch ratach (po jarmarku kwietniowym i po św. Michale?), pod wadium 8 grzywien i 3 dni wieży; świadkami byli dawny rajca Mikołaj Biegaj i organista Dominik Frankiewicz (podpis własnoręczny).",
        "kwoty_i_podatki": "18 złt -> 8 złt (ugoda); 8 grzywien + 3 dni wieży (wadium)",
        "transkrypcja": (
            "[fol. 118r]\n"
            "Poniewasz Starozakonna Glusia wdowa obywatelka Kraśn[icka] maiąc prawo z uczciwym Antonim Truyczakiem Przedm[ieszczaninem] Kraśn[ickim] maiąc do tegoż racyą strony złot 18 ażeby sumieniem poprawił według Dekretu naznaczonego y karta na te 18 złotych Sądowi była demonstrowana. Więc na termin naznaczony obie strony stanąwszy między sobą uczynili komplanacyą y wieczną zgodę jako komplanatorowie wysadzeni na to naznaczyli ażeby Glusi wdowie uczciwy Antoni Truyczak oddać powinien złot 8, na jarmark kwietniowy na raty po iarmarku a gdyby nie oddał pod grzywnami naznaczyli powtórnie grzywien no 8 Sądowi per medium y wieży dni 3, na co dla lepszey wiary y uwagi obie strony dawszy sobie ręce podpisali się:\n"
            "Glusia wdowa obywat[elka] Kraś[nicka]\n"
            "jako nie umieiący pisać wyży wyrażony znakiem krzyża świętego utwierdza Antoni Truyczak (+)\n"
            "Przy tey komplanacyi byli Sław[etny] Mikołay Biegay Rayca dawny\n"
            "Ja Dominik Frankiewicz Organista Kraśnicki Ręką własną podpisuię się jako przy tym byłem."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 242,
        "pagina": "fol. 118v",
        "data_rok": "1760 (20 III)",
        "osoby_i_podmioty": "Etlina [Helina?] (Starozakonna wdowa, obywatelka kraśnicka, aktorka); Piotrowa Potokowiczowa (Uczciwa mieszczka, pozwana)",
        "kategoria": "Dekret o straconą poszewkę",
        "opis_sprawy": "Wpis z czwartku po św. Józefie (20 III 1760 r.): sprawa starozakonnej wdowy Etlini [Heliny?] przeciw Piotrowej Potokowiczowej o zaginioną poszewkę (zamiast 4 zł żądanych przez aktorkę sąd zasądził 2 zł płatne po jarmarku kwietniowym).",
        "kwoty_i_podatki": "4 złt (roszczenie) -> 2 złt (zasądzone)",
        "transkrypcja": (
            "[fol. 118v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 5ta post Festum Sancti Josephi Sponsi B[eatae] V[irginis] Mariae Anno Domini 1760.\n"
            "W sprawie przez Starozakonną Helinę [Etlinę?] wdowę obywat[elkę] Kraśni[cką] aktorki sprawy z iedney, a pozwaney uczciwey Piotrowey Potokowiczowey Mieszczki, a to racyą poszwy straconey, jako się aktorka skarżyła przed Sądem naszym że pozwana wzięła poszew, ale z poduszki ktora w taksie była złot 4, ale pozwana chciała sumieniem poprawić jako tey poszewki nie widziała. Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby pozwana oddała złot 2 po jarmarku kwietnim na iutrze unikaiąc obrazy Pana Boga y przysięgi, y na potym ażeby pozwana była ostrożna, bo na potym za ten excess będzie karana, obie strony tym Dekretem kontentowały się mocą zwierzchności naszey od Wyszyńskiego wy nam daney przykazuemy.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 243,
        "pagina": "fol. 119r",
        "data_rok": "1760 (20 III)",
        "osoby_i_podmioty": "Augustynowa Piasecka [Marianna Piasecka] (Uczciwa wdowa, aktorka); Paweł Piasecki (Uczciwy mieszczanin tutejszy, pozwany); Teresa Słomkowska [Teresa Słomkowa] (Uczciwa wdowa, obwiniona o pożar); Walenty Biegajczyk (Uczciwy syn Teresy, poręczyciel)",
        "kategoria": "Dylacja / Poręka sądowa",
        "opis_sprawy": "Sprawa wdowy Augustynowej Piaseckiej przeciw Pawłowi Piaseckiemu o bicie i poniewieranie aktorki oraz jej syna i samowolne opuszczenie domostwa bez zgody magistratu (odroczona do jutra na złożenie testamentu i inkwizycji). Poniżej poręka Walentego Biegajczyka za matkę Teresę Słomkowską w sprawie nadpalenia ściany w izbie (ciąg dalszy na fol. 119v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 119r]\n"
            "W sprawie przez uczciwą Augustynową Piasecką wdowę aktorkę sprawy z iedney, a pozwanego uczciwego Pawła Piaseckiego mieszczanina tuteyszego z drugiey, a to racyą poniewierania y bicia aktorki tudziesz y syna iey, y do tego nie wiedzieć z iakiey racyi pozwany wyniosł się z domostwa bez konsensu y opowiedzi Magistratu Woytowskiego. Sąd nasz uważywszy między stronami kontrowersyą daie Dylacyą do dnia iutrzeyszego, a to z tey racyi ażeby na potym między stronami nie była obraza Pana Boga, y do tego ażeby aktorka inkwizycyami dowodziła, y pozwany Testament pokazał Sądowi naszemu, y obie strony bez pozwu stawali na dzień iutrzeyszy, a dopiero surowa nastąpi exekucyia.\n"
            "Sub eodem actu.\n"
            "Poniewasz uczciwy Teresy Słomkowey wdowy zaięła się ściana w izbie y paliła się tak dobrze że się mało pułap y dach nie zaiął, y według Dekretu dawnego dość rzetelnie opisanego że za to powinien być karany słup, więc uczciwy Walenty Biegayczyk rzecz wziął matki swoiey na porękomyą jako do Sądu na-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 244,
        "pagina": "fol. 119v",
        "data_rok": "1760 (24 III)",
        "osoby_i_podmioty": "Walenty Biegajczyk (Poręczyciel, podpis krzyżykiem); Augustyn Piasecki (Zmarły mieszczanin kraśnicki); Paweł Piasecki (Starszy syn Augustyna, kwitujący); Marianna Piasecka [Augustynowa Piasecka] (Macocha, wdowa)",
        "kategoria": "Poręka / Kwitacja spadkowa",
        "opis_sprawy": "Podpis Walentego Biegajczyka (+) pod poręką. Poniżej wpis z poniedziałku po Niedzieli Męki Pańskiej (24 III 1760 r.): oświadczenie Pawła Piaseckiego (starszego syna zmarłego mieszczanina Augustyna Piaseckiego), który kwituje swoją macochę Mariannę Piasecką ze wszystkiego zgodnie z testamentem ojca (ciąg dalszy na fol. 120r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 119v]\n"
            "...szego ma stawić na poniedziałek następuiący, a gwarant by nie stawił sam za to będzie karany, na co dla lepszey wiary jako nie umieiący pisać znakiem krzyża świętego utwierdza:\n"
            "Walenty Biegayczyk (+)\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda post Dominicam Passionis Anno Domini 1760.\n"
            "Poniewasz niży opisany według testamentu oyca swego pie[iężnej] pamięci uczciwego Augustyna Piaseckiego mieszczan[ina] Kraśnick[iego], ktory synowi swemu starszemu na imię Pawłowi oddał y tenże niży opisany rzetelnie do rąk swoich odebrał, y przed Urzędem naszym ninieyszym zeznał rzetelnie od macochy moiey według dyspozycyi oyca mego wszystko odebrał, y tym rozporządzeniem kontentował się, y do tego ażebym nie miał żadney racyi do macochy moiey na imię Maryanny Piasecki wdowy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 245,
        "pagina": "fol. 120r",
        "data_rok": "1760 (24 III)",
        "osoby_i_podmioty": "Antoni Piasecki (Młodszy brat Pawła, sukcesor); Marianna Piasecka [Augustynowa Piasecka] (Wdowa, podpis krzyżykiem); Augustyn Piasecki (Zmarły); Paweł Piasecki (Starszy syn, podpis krzyżykiem); Szymon Pniewowski (Sławetny ławnik kraśnicki); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki); Matyasz Łapka (Uczciwy mieszczanin kraśnicki)",
        "kategoria": "Kwitacja spadkowa",
        "opis_sprawy": "Dokończenie kwitacji Pawła Piaseckiego (+) na rzecz macochy Marianny Piaseckiej (+) i młodszego brata Antoniego Piaseckiego (którzy pozostają sukcesorami domostwa, stodoły i ogrodu wg testamentu Augustyna Piaseckiego), pod wadium 14 grzywien i 3 dni wieży, w obecności ławników Szymona Pniewowskiego i Antoniego Pilaszkiewicza oraz Matyasza Łapki.",
        "kwoty_i_podatki": "14 grzywien + 3 dni wieży (wadium)",
        "transkrypcja": (
            "[fol. 120r]\n"
            "...y do brata mego na imię Antoniego Piaseckiego młodszego brata, ktory z matką w domostwie stodole y ogrodzie został sukcessorem według opisanego Testamentu świętey pamięci uczciwego Augustyna Piaseckiego, więc wiecznemi czasy kwituie jako do macochy moiey nie mam żadney racyi, ani żaden ze mną na potomny czas, a gwarant by się odzywał do tey possesyi za żywota iey zapisuie się vadium grzywien 14 wieży dni 3 Sądowi per medium y obie strony ażeby w miłości Pana Boga żyli a nie wadzili się, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdzaią y podpisuią się:\n"
            "Paweł Piasecki (+)\n"
            "Marianna Piasecka (+)\n"
            "Przy tym rozporządzeniu byli Sławetni Mężowie Szymon Pniewowski, Antoni Pilaszkiewicz Ławni[cy] Kraśn[iccy], uczciwy Matyasz Łapka Mieszczanin Kraśnicki, y przy tym zapisie w Urzędzie Woytowskim byli personaliter.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 246,
        "pagina": "fol. 120v",
        "data_rok": "1760 (24 III)",
        "osoby_i_podmioty": "Błażej Furman [Błażej Furan Jędycarsz?] (Uczciwy przedmieszczanin kraśnicki, zastawiający); Matyasz Pawka (Uczciwy przedmieszczanin kraśnicki, zastawnik); Frydor Kowalczyk [Fiedor Kowalczyk] (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Zastaw roli / Kontrakt",
        "opis_sprawy": "Zastaw dwóch stajek roli na Żytnisku przez Błażeja Furmana (+) przedmieszczanina kraśnickiego dla Matyasza Pawki za 13 zł (na chleb i okrycie grzesznego ciała, z prawem zasiania na wiosnę). Poniżej początek wpisu Frydora Kowalczyka z Przedmieścia Piasków (ciąg dalszy na fol. 121r).",
        "kwoty_i_podatki": "13 złt (zastaw dwóch stajek)",
        "transkrypcja": (
            "[fol. 120v]\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter uczciwy Błażey Furman Jędycarsz [?] Przed[mieszczanin] Kraśn[icki] zeznał w ten niży opisany sposob jako maiąc własną swoią niwkę kupioną na pilną potrzebę swoią to iest na wikt y na odzienie grzesznego ciała, z tey niwki puszcza zastawnym sposobem staiek 2 w śrzodku samym to iest na Żytnisku, Uczciwemu Matyaszowi Pawce Przed[mieszczaninowi] Kraśn[ickiemu] biorąc od niego złotych 13 z kosztami w Urzędzie naszym przez się wziętych do rąk swoich własnych, ktore to dwoie stay wyży wyrażony Matyasz Pawka trzymać powinien do oddania pieniędzy, y w tym allekuruie się że na wiośnie kończy te dwoie stay zasiać powinien, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego wyży wyrażony utwierdza:\n"
            "Błażey Furan Jędycarsz (+)\n"
            "Sub eodem actu\n"
            "Poniewasz uczciwy Frydor Kowalczyk Przed[mieszczanin] Kraśn[icki] sukcessor zostaiący..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 247,
        "pagina": "fol. 121r",
        "data_rok": "1760 (24 III)",
        "osoby_i_podmioty": "Frydor Kowalczyk [Fiedor Kowalczyk] (Rzemieślnik na Piaskach, zbywca/dłużnik); Stasikowie [Stasiakowie?] (Rodzice Frydora); Chaim Jermowicz [Haym Jermowicz] (Starozakonny zleceniodawca); Herszko (Starozakonny stary); Matyasz Łapka (Uczciwy wierzyciel o kożuch)",
        "kategoria": "Kontrakt ciesielski / Zobowiązanie",
        "opis_sprawy": "Dokończenie zobowiązania Frydora Kowalczyka (dziedzica ćwierci na Piaskach po rodzicach Stasikach): zawarł kontrakt ze starozakonnym Chaimem Jermowiczem na wystawienie dwóch izb dla starego Herszka (pobrał 36 zł i 3 zł na robotę; ma skończyć za 4 niedziele pod wadium 14 grzywien lub zwrotu 39 zł i utraty sukcesji); nadto zobowiązuje się wykupić kożuch Matyasza Łapki zastawiony u Żyda za 7 zł (ciąg dalszy na fol. 121v).",
        "kwoty_i_podatki": "36 złt + 3 złt = 39 złt (kontrakt); 14 grzywien (wadium); 7 złt (kożuch)",
        "transkrypcja": (
            "[fol. 121r]\n"
            "...w mieście Kraśniku na przedmieściu Piaski maiący ćwierć swoią własną po Rodzicach swoich Stasikach [Stasiakach?] y ktorą sukcessyą swoią odebrał przez Dekret Urzędny. Więc jako rzemieślnik trac potrzebę swoią y życia swego zkontraktował się z Starozakonnym Haymem Jermowiczem jako ma za niedziel pięć wystawić izby dwie dla starozakonnego Herszka starego, y tenże dał do rąk własnych wyży opisanego Hayma pieniądze, z ktorych rąk odebrał Frydor złot 36, y potym wziął na tę robotę złot 3. Więc nie wystawiwszy tey samey izby za niedziel cztery reszty Herszkowi zapisuie się vadium pod grzywnami czternaście grzywien, albo pod to samo summą złot 39 ieżeli na czas naznaczony nie wystawi pod utratą swoiey sukcessyi wiecznemi czasy. Tudziesz uczciwy Matyasz Łapka maiąc do uczciwego Frydora Kowalczyka strony kożucha..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 248,
        "pagina": "fol. 121v",
        "data_rok": "1760 (31 III)",
        "osoby_i_podmioty": "Frydor Kowalczyk [Fiedor Kowalczyk] (Podpis krzyżykiem); Matyasz Łapka (Wierzyciel); Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem); Jan Łagania (Uczciwy przedmieszczanin kraśnicki, sprzedający woła)",
        "kategoria": "Zobowiązanie / Dług za wołu / Sesja",
        "opis_sprawy": "Podpis Frydora Kowalczyka (+) pod zobowiązaniem zwrotu 7 zł za kożuch. Poniżej zapis długu Mikołaja Nowaka (+) wobec Jana Łagani (winien jeszcze 11 groszy za wołu kupionego na jarmarku kwietniowym). Poniżej nagłówek sesji z poniedziałku po Niedzieli Palmowej (31 III 1760 r.).",
        "kwoty_i_podatki": "7 złt (kożuch); 11 gr (reszta za wołu)",
        "transkrypcja": (
            "[fol. 121v]\n"
            "...za ktorym zaręczył u Żyda w złotych siedmiu, obliguie się tenże sam oddać pod to samo wino, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdza:\n"
            "Frydor Kowalczyk (+)\n"
            "Sub eodem actu\n"
            "Uczciwy Mikołay Nowak Przed[mieszczanin] Kraśnicki poniewasz wziął pod czas iarmarku kwietnego uczciwy Jan Łagania Przed[mieszczanin] za swoiego woła kobyłę wziął y satysfakcyą nie uczynił poniewasz ieszcze winien groszy 11 w ktory materyi ręczył, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdza:\n"
            "Mikołay Nowak (+)\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda Post Dominicam Palmarum Anno Domini 1760."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 249,
        "pagina": "fol. 122r",
        "data_rok": "1760 (31 III)",
        "osoby_i_podmioty": "Szczepan Janowski (Uczciwy złodziej tasiemki); Sebastian Kudelski [Sobestyan Kudelski / Kudetski] (Uczciwy kramarz, poszkodowany); Michał Nowicki (Świadek); Józef Ziatkowski (Świadek); Kazimierz Leśniewski (Świadek); Franciszek Piwowarski (Kramarz, świadek); Jan Szubertowski (Sławetny ławnik kraśnicki)",
        "kategoria": "Areszt za kradzież jarmarczną",
        "opis_sprawy": "Areszt na Szczepanie Janowskim, który podczas jarmarku w Kraśniku skradł z kramu kramarza Sebastiana Kudelskiego 9,5 łokcia żółtej tasiemki (odebranej przez poszkodowanego); urząd zezwala na zatrzymanie go przez urząd miejski na każdym jarmarku przy świadkach: Michale Nowickim, Józefie Ziatkowskim, Kazimierzu Leśniewskim, kramarzu Franciszku Piwowarskim i ławniku Janie Szubertowskim.",
        "kwoty_i_podatki": "9,5 łokcia tasiemki żółtej",
        "transkrypcja": (
            "[fol. 122r]\n"
            "Areszt uczciwego Szczepana Janowskiego ktory podczas iarmarku w mieście naszym Kraśniku skradł z kramu uczciwego Sobestyana Kudelskiego tasiemki żółtey łokci 9 y puł, ktorą to tasiemkę prezentował w Urzędzie naszym y rzetelnie od tegoż wyży wyrażonego odebrał uczciwy Sobestyan Kudelski kramarz, za ktorym Urząd nasz wydawszy kredę wyży wyrażonego Sobestyana Kudelskiego daie temuż w każdym mieście testymonium ażeby na każdym iarmarku Szczepana Janowskiego przez Urząd mieyski exekucował, poniewasz na to ludzie godni w Urzędzie naszym zeznali: naprzod Michał Nowicki, Jozef Ziatkowski, Kazimierz Leśniewski, Franciszek Piwowarski kramarz, Sławetny Jan Szubertowski Ław[nik] Kraśn[icki]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 250,
        "pagina": "fol. 122v",
        "data_rok": "1760 (31 III)",
        "osoby_i_podmioty": "Jan Łagania (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem); Marcin Furtak (Z Borowa, podpis krzyżykiem); Jan Furtak (Ze wsi Borowa, podpis krzyżykiem)",
        "kategoria": "Kwitacja z wymiany wołu",
        "opis_sprawy": "Skrypt kwitacyjny z 31 III 1760 r.: Marcin Furtak (+) i Jan Furtak (+) ze wsi Borowa oświadczają, że odebrali od przedmieszczanina kraśnickiego Jana Łagani (+) chorego wołu i 24 zł, kwitując sprawę pod wadium 2 grzywien.",
        "kwoty_i_podatki": "24 złt (zwrot za wołu); 2 grzywny (wadium)",
        "transkrypcja": (
            "[fol. 122v]\n"
            "Sub eodem actu.\n"
            "My niży na podpisie wyrażeni zeznaiemy tym skryptem iż my maiąc pretensyą do uczciwego Jana Łagani Przed[mieszczanina] Kraśni[ckiego] o ktoremu przedaliśmy wołu schorowanego u ktorego od ponowney niedzieli tegoż wołu trzymał y zymował. Więc Dekret stanął ażeby ci ludzie odebrali wołu a pieniądze oddali złot 24 ktory rzetelnie Jan Łagania odebrał, a na drugi raz żeby był ostrożny naznacza Sąd nasz grzywien dwie a z tey racyi że widząc bydlę kalekie powinien się chronić, na co dla lepszey wiary obie strony tym się kontentuią znakiem krzyża ś[więtego] utwierdzaią iż Jan Łagania jako odebrał pieniądze podpisuie się (+)\n"
            "Marcin Furtak z Borowa (+)\n"
            "Jan Furtak ze wsi Borowa (+)\n"
            "Sub eodem actu Crasnicensi"
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 10 do {OUTPUT_PATH}")
