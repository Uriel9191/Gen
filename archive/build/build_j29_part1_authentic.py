#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 29 (skany 1-25 z 318, metryki, okładka, fol. 1r-10v, lata 1709-1715).
Zapisuje 25 rekordow (#1-#25) do main_data_j29_part1.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

records = [
    {
        "nr_skanu": "1",
        "pagina": "Metryka początkowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryka mikrofilmu WAP Lublin]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta tytułowa mikrofilmu nr 110362 Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 13), sporządzona w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dnia 12 IX 1959 r.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 13\n"
            "NR MIKROFILMU 110362\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 12 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryka mikrofilmu",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryczka mikrofilmowa]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Metryczka archiwalna przygotowania akt do mikrofilmowania z 2 IV 1959 r. (Księga m. Kraśnika Protokół Donacji i Rezygnacji, sygnatura archiwalna 13, ilość zdjęć 307, nr książki kontrolnej 110362).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "METRYKA AKT\n"
            "1. Nazwa Archiwum: [...]\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Protokół Donacyi i Rezygnacyi\n"
            "3. Sygnatura archiwalna: 13\n"
            "4. Data przygotowania akt do mikrofilmowania: 2.IV.1959 r.\n"
            "5. Ilość zdjęć: 307\n"
            "6. Nr książki kontrolnej: 110362"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — karta informacyjna]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta informacyjna mikrofilmu dla jednostki Kraśnik 13: łączna ilość zdjęć 307, wykaz stron pustych niefilmowanych (k. 154v), wymiary dokumentu 31 x 20 cm.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Kraśnik 13\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 307\n"
            "Wykaz stron pustych niefilmowanych: 154v.\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm. wysokość x szerokość: 31 x 20."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Oprawa przednia",
        "data_rok": "1713–1749",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — oprawa księgi miejskiej]",
        "kategoria": "Oprawa i tytuł księgi",
        "opis_sprawy": "Przednia okładka księgi z naklejką tytułową (Protokół Donacji, Rezygnacji i innych Rezolucji poczynający się od Roku 1713 a kończący się w Roku 1749).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Protokuł [...] Donacyi, Rezygnacyi [...]\n"
            "i innych Rezolucyi poczynający się\n"
            "od Roku 1713 a kończący się w Roku 1749\n"
            "[Protocollon Civitatis Crasnicensis? ...]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "Karta korzystania",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryczka udostępniania akt]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta korzystania z akt Wojewódzkiego Archiwum Państwowego w Lublinie (druk NDAP-6-16) z nagłówkiem: Księga Grodzka Lubelska [przekreślone] m. Kraśnika – 13 (pusta tabela udostępnień Lp. 1–9).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "Księga [przekreślone: Grodzka Lubelska] m. Kraśnika – 13.\n"
            "Lp. | Imię i nazwisko | Temat pracy | Data i podpis\n"
            "1–9 [pusta tabela udostępnień]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "fol. 1r",
        "data_rok": "1713",
        "osoby_i_podmioty": (
            "Ejtla Lewkowiczówna (wdowa po Jakubie Herszkowicu, Żydówka, powódka); "
            "Jakub Herszkowic (zabity arendarz olbięcki, Żyd); "
            "Piotr Aleksander Lubieński (administrator dóbr Olbięcina); "
            "Mikołaj Węgorowski (łowczy ziemi łukowskiej, dzierżawca/pan dóbr); "
            "Jakub Jarołek (poddany ze wsi Kotara, oskarżony); "
            "Paweł Greymek (poddany ze wsi Kotara, oskarżony); "
            "Sąd Komisarski z ramienia Ordynata Zamoyskiego"
        ),
        "kategoria": "Sprawa kryminalna / Dekret komisarski",
        "opis_sprawy": "Rozpoczęcie sprawy kryminalnej przed Sądem Komisarskim w Kraśniku (poniedziałek po Niedzieli Quadragesimali Oculi 1713 r.) z oskarżenia Ejtli Lewkowiczówny, wdowy po zabitym arendarzu olbięckim Jakubie Herszkowicu, przy udziale Piotra Aleksandra Lubieńskiego administratora olbięckiego z ramienia Mikołaja Węgorowskiego łowczego łukowskiego, przeciwko poddanym ze wsi Kotara: Jakubowi Jarołkowi i Pawłowi Greymkowi o pobicie i zabicie Jakuba Herszkowica 4 grudnia roku przeszłego na drodze pod Kraśnikiem oraz o zaginione pieniądze.",
        "kwoty_i_podatki": "30 kop zboża (zaległość arendarska za 4 lata)",
        "transkrypcja": (
            "Działo się w Kraśniku w Poniedziałek po Niedzieli Kwadregesimalney\n"
            "Oculi nazwanej najbliższy Roku Pańskiego\n"
            "Tysiąc siedmsetnego trzy nastego.\n"
            "[na marginesie prawym: Sąd Komisarski ...]\n"
            "W sprawie Niewiernej Ejtli Lewkowiczowny, niewiernego Jakuba Herszko-\n"
            "wica zabitego Arendarza Olbięckiego pozostałej Małżonki, [...]\n"
            "w przytomności Jm Pana Piotra Aleksandra Lubieńskiego Admini-\n"
            "stratora tychże Dóbr Olbięcina z ramienia WJm Pana Mikołaja Węgo-\n"
            "rowskiego Łowczego Ziemie Łukowskiej zesłanego, Chłopom Praco-\n"
            "witym Jakubowi Jarołkowi y Pawłowi Greymkowi poddanym z Wsi\n"
            "Kotara intentowanej o zabicie męża swego pomienionego Jakuba\n"
            "Herszkowica iadącego na ten czas przez Kraśnik do Lublina w Nad[...]\n"
            "y po towar [...] Dnia Czwartego Grudnia w\n"
            "Roku przeszłym. Aktorka popierała win Criminalnych na pomie-\n"
            "nionych obwinionych, z osobna Pan Podstarości restitutionem [...] że ten\n"
            "nieboszczyk przez lat cztery nieczynił rachunku z Arendy za zboża korcy\n"
            "dwa [...] y za kopów trzydzieści Wielmożnemu Jm Panu Łowczemu\n"
            "został winien, z osobna że przy tym zabitym Żydzie zginęło złotych pół-\n"
            "tora sta, które wniósł z sobą dla Jegomci na ten czas w Lublinie zostaią-\n"
            "cego. Inculpati iustifikuiąc się tym się bronili że oni tego Żyda ani znać\n"
            "ani cokolwiek mieć do niego, tylko że za nimi kupa Żydów z Kraśni-\n"
            "ka aż za Figurę y targowisko o iakiś excess do którego się nie znali\n"
            "[...], oni też odpierając pograli się za nimi ku Miastu gdzie nieboszczyk nad\n"
            "rzeczką porwawszy się za barki z Greymkiem y drudzy Żydzi w rękach\n"
            "iego bić go poczęli; tam w obronie tego Greymka Jakub Jarołek uderzył\n"
            "Żyda kiiem w głowę y tak się stało nieszczęście. Pieniędzy zaś żadnych\n"
            "przy nieboszczyku nie brali bo zaraz na zad ku domowi odeszli, a Żydzi\n"
            "nieboszczyka okryli [?] i tam nie wiedzą czy były iakie pieniądze przy\n"
            "nim y kto ich od niego zabrał.\n"
            "Sąd tedy Komisarski\n"
            "z ramienia WJm Pana Ordynata za rekwizycyą wyż mianowaną\n"
            "WJm Pana Łowczego Łukowskiego na grunt zesłany [...]\n"
            "wdowę, strony y iustyfikacyą obwinionych wysłuchawszy [...]\n"
            "świadków przysięgłych z dobrowolnymi kontestatami [...]\n"
            "lubo się zdaje że z inkwizycyi y konfesat pokazuje iż naypierwej\n"
            "pracowity Jakub Jarołek wyieżdżaiąc tu z miasta po targu [...]\n"
            "[dokończenie na fol. 1v]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "fol. 1v",
        "data_rok": "1713",
        "osoby_i_podmioty": (
            "Samuel (arendarz popkowski, Żyd); "
            "Paweł Greymek (poddany ze wsi Kotara, skazany na 40 plag); "
            "Jakub Jarołek (poddany ze wsi Kotara, skazany na odkupienie głowy przez 1 rok i 6 niedziel w kajdanach w zamku/dworze olbięckim); "
            "Jakub Herszkowic (zabity Żyd); "
            "Paweł Jan Cichowski (starosta szczebrzeski, podskarbi ordynacji i komisarz); "
            "Mikołaj Węgorowski (łowczy ziemi łukowskiej)"
        ),
        "kategoria": "Sprawa kryminalna / Dekret komisarski",
        "opis_sprawy": "Dokończenie dekretu Sądu Komisarskiego w sprawie zabicia Żyda Jakuba Herszkowica: skazanie Pawła Greymka na 40 plag natychmiast, a Jakuba Jarołka (powołując się na precedens Trybunału Koronnego w Jarosławiu z 1711 r.) na 1 rok i 6 niedziel pracy w kajdanach we dworze olbięckim przy wiktcie dworskim; nakaz przysięgi dla Żydów w sprawie zaginionych 500 zł; odesłanie pretensji arendarskich Łowczego Łukowskiego przeciwko wdowie i sukcesorom do grodu lubelskiego.",
        "kwoty_i_podatki": "500 zł (do przysięgi o zaginięcie przy zabitym); 40 plag (kara dla P. Greymka)",
        "transkrypcja": (
            "a zastawszy w bramie niewiernego Samuela Arendarza Popkowskiego\n"
            "z wozem [...] niczego, gdy mu zaś drugi mówił aby temu ustąpił, że go\n"
            "minąć nie mógł, a do gospody kwapił, uderzył go tedy przez plecy laską\n"
            "y chłopa co go wiózł, a potym konie pognał sam sobie czyniąc dla\n"
            "wymienienia, y przez to dał okazyą tumultu że pogoń żydowska była\n"
            "za nim tak daleko, aż na wygón ku Wilkołazu. Jednak iż ta tak mała\n"
            "okazya mogła być bez tak wielkiego hałasu, gdyby sprawiedliwość\n"
            "szła we Dworze Wilkołackim za uderzenie, ci też chłopi obwinie-\n"
            "ni do tych uchodzili nieszczęścia kiedy byli aż na wygonie za figurą ku wsi\n"
            "swoiey a przecie pokoju od Żydów nie mieli: przecięż wyskoczył nad spo-\n"
            "sób obrony swoiey bo pracowity Greymek [nadpisane: pogoniwszy za Żydami] skoczywszy za rzekę dał\n"
            "okazyą do dalszego hałasu, gdzie będąc od Żydów oblężony przez [...] przez nieboszczyka\n"
            "[na marginesie: Jakuba Herszkowica za brodę uchwyciwszy] więc do tego pracowitego Jakuba Jarołka że tegoż Jakuba kiiem śmier-\n"
            "telnie w głowę uderzył. Więc Sąd pomienione okoliczności zważywszy\n"
            "naprzód pracowitego Greymka na 40 plag dekretuie aby mu były po-\n"
            "strónkami odliczone a to zaraz natychmiast. Pracowitego zaś Jakuba\n"
            "Jarołka iako manualem homicidam przychylaiąc się do preiudicatum Prze-\n"
            "świetnego Sądu Trybunalskiego Koronnego w Jarosławiu Roku Tysiąc\n"
            "Siedmset Jedynastego w podobney sprawie o zabicie Żyda Krzeszowskiego\n"
            "na ów czas ferowanego tak sądzi aby odkupuiąc głowę swoię przez\n"
            "Rok y sześć niedziel w kaydanach u panów we Dworze Olbięckim\n"
            "przy wiktcie dworskim wyrabiał się którego zaraz Jm Panu Podstaroście-\n"
            "mu Sąd wydaie z tą prekaucyą aby go głodem nie umorzono. Co się\n"
            "zaś tycze pieniędzy półtorasta [albo pięćset] zł złotych przy nieboszczyku zabitym rzekomo\n"
            "wziętych, o które [...] Żydzi obwinionych do przysięgi [...] z wyż\n"
            "pomienionych świadectw Sąd wynayduie aby przysięgli in instanti w ten\n"
            "rok iż tych pieniędzy przy nieboszczyku nie widzieli ani wiedzą kto ich\n"
            "wziął. Na ostatek co się tycze pretensyi Szlachetnego W. Jm Pana\n"
            "Łowczego względem rachunku z Arendy długu za zboże y skopy u niebo-\n"
            "szczyka te nie do obwinionych ale do żony y sukcesorów nieboszczyka\n"
            "Arendarza iako maiących dziedzictwo swoje w miasteczku Jegomci tym\n"
            "Sąd reguluie, a obwinionych od tey sprawy wolnymi czyni. A ponie-\n"
            "waż powodowa strona tym Dekretem nie kontentowała się więc ią Sąd\n"
            "odsyła ad forum competens Grodu Lubelskiego abo gdzie się wola\n"
            "Wielmożnego Jm Pana Łowczego Łukowskiego.\n"
            "Paweł Jan Cichowski Starosta Szczebrzeski, Podskarbi\n"
            "Ordynacyi y Komisarz mpa."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "fol. 2r",
        "data_rok": "1713",
        "osoby_i_podmioty": (
            "Lewek Biechawski (Lewkowicz, Żyd, poszkodowany); "
            "Bartłomiej Młynarczyk (pracowity, z Iżbicy, sprawca); "
            "Adam Krolowicz (przyjaciel ze strony Żyda); "
            "Samuel Moszkowicz (przyjaciel ze strony Żyda); "
            "Kacper Frankiewicz (pisarz, przyjaciel ze strony Bartłomieja); "
            "Grzegorz Markowicz (przyjaciel ze strony Bartłomieja)"
        ),
        "kategoria": "Komplanacja / Ugoda o pobicie i szkody",
        "opis_sprawy": "Komplanacja z 17 II 1713 r. między niewiernym Lewkiem Biechawskim a pracowitym Bartłomiejem Młynarczykiem z Iżbicy o pobicie przed plagą na drodze z Kraśnika do Iżbicy i o szkody w towarach (100 łokci płótna, korzenie, suknie, buty, gotówka 50 zł) szacowane na 295 zł 15 gr; po mediacji przyjaciół ugodzono się na 93 zł 15 gr płatne w czterech ratach.",
        "kwoty_i_podatki": "140 zł (płótno); 12 zł (korzenie); 40 zł (suknia); 6 zł (tytuń i inne); 2 zł 15 gr (buty); 50 zł (gotówka); 15 zł (koszty); suma pretensji 295 zł 15 gr; ugoda na 93 zł 15 gr w ratach: 33 zł 15 gr, 20 zł, 20 zł, 20 zł",
        "transkrypcja": (
            "Działo się w Kraśniku Dnia Siedmnastego Miesiąca Lutego Roku\n"
            "Tysiącznego Siedmsetnego Trzynastego.\n"
            "Stała się Komplanacya Między Niewiernym Lewkowiczem,\n"
            "Pracowitym Bartłomiejem Młynarczykiem Poddanym [...]\n"
            "w sposób niżej opisany, a to z tych wyż wyrażonych przyczyn iż\n"
            "tenże Lewkowicz Biechawski przed plagą idąc z Kraśnika do\n"
            "Iżbice miał kat od upomienionego Bartłomieja Młynarczyka tam\n"
            "wielki miał hałas z towarem swoim z różnych gatunków ręcznego\n"
            "statku pisząc sto łokci płótna, w kramkach łokci stu, kózło grzybow dwo-\n"
            "ich funtów czterech; za to sobie pretendował summy złto: sto\n"
            "czterdzieści, Item w korzeniach złto: Dwanaście, w suknie złto: Czterdzieści\n"
            "w tytuniu y innych rzeczach złto: Sześć, buty złto: Dwa groszy piętna-\n"
            "ście, pieniędzy gotowych złto: pięćdziesiąt, w koszuli y w czapce\n"
            "złto: pięć, kosztów wymiarkowanych złto: piętnaście, co wszystko\n"
            "razem czyni summy złto: Dwieście Dziewięćdziesiąt y pięć groszy pię-\n"
            "tnaście. Więc tedy niżej wyrażeni przyjaciele od Niewierne-\n"
            "go Żydka Lewkowicza Adam Krolowicz, Niewierny Samuel Mosz-\n"
            "kowicz, od Pracowitego zaś Bartłomieja Młynarczyka, Kasper\n"
            "Frankiewicz, Niewierny Grzegorz Markowicz zważywszy rzecz mię-\n"
            "dzy stronami aby do dalszych kosztów strony obiedwie nie przypro-\n"
            "wadzały się przydaniu w tym od obojga stron, co kolwiek niżey\n"
            "szey między stronami alias rozjemcami tym się kontentować mają,\n"
            "i tedy kazaliśmy aby Bartłomiej Młynarczyk dał złto:\n"
            "Dziewięćdziesiąt y trzy groszy piętnaście Żydkowi Lewko-\n"
            "wiczowi którą Summę ma płacić ratami, pierwszą ratę złto:\n"
            "Trzydzieści y trzy groszy piętnaście na Święty Maciej Anno\n"
            "nunc currentis 1713tio: Drugą ratę złto: Dwadzieścia na Kwiaty\n"
            "Trzecią ratę złto: Dwadzieścia na Świątki, Ostatnią ratę złto:\n"
            "Dwadzieścia na Święty Jan Chrzciciel. Który to Summę po-\n"
            "winien będzie oddać przez żadnych terminów prawnych.\n"
            "Inquantum nie odda na termin naznaczony każdej raty"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "fol. 2v",
        "data_rok": "1713 / 1709",
        "osoby_i_podmioty": (
            "Adam Krolowicz (rozjemca); "
            "Kasper Frankiewicz (pisarz, rozjemca); "
            "Grzegorz Boguta (uczciwy, aktor); "
            "Kazimierz Boguta (pozwany, brat Grzegorza); "
            "Piotr Boguta (trzeci brat, nieobecny); "
            "Franciszek Sędzik (uczciwy, aktor); "
            "Jan Soponiak (uczciwy, szwagier pozwanego); "
            "Tomasz Sędzik (nieboszczyk, ojciec)"
        ),
        "kategoria": "Dekrety wójtowskie / Sprawy spadkowe",
        "opis_sprawy": "Dokończenie komplanacji z 1713 r. (podpisy Adama Krolowicza i Kaspra Frankiewicza), a następnie dwa wpisy z 1709 r.: (1) przed środą przed św. Wojciechem 1709 r. sprawa Grzegorza Boguty przeciwko bratu Kazimierzowi Bogucie o podział gruntu po matce i zwrot kosztów jej pogrzebu (z zachowaniem trzeciej części dla nieobecnego brata Piotra); (2) przed wtorkiem przed św. Stanisławem 1709 r. sprawa Franciszka Sędzika przeciwko szwagrowi Janowi Soponiakowi o sukcesję pozostałą po nieboszczyku Tomaszu Sędziku.",
        "kwoty_i_podatki": "połowa sumy wydanej na pogrzeb matki (do oddania przez pozwanego)",
        "transkrypcja": (
            "by Dworskiej Egzekucyi podpadać będzie. Którą to Kompla-\n"
            "nacyą obiedwie strony kontentowały się. Dan w Kraśniku Anno\n"
            "et die ut sup. A co dla lepszej wiary z drugi strony niżej wyra-\n"
            "żeni podpisujemy się.\n"
            "Adam Krolowicz MK [znak]\n"
            "Kasper Frankiewicz\n"
            "Actum Coram Officio Advocatiali Crasnicensi\n"
            "Feria 4ta ante Festum S. Adalberti 1709 Ao.\n"
            "W sprawie Między Uczciwym Grzegorzem Bogutą Akto-\n"
            "rem, Pozwanym zaś Kazimierzem Bogutą, wniósł Aktor\n"
            "skargę przeciw pozwanemu iż nieboszczkę matkę naszą\n"
            "swoim kosztem pochowawszy przy kościele Farnym w gruncie\n"
            "którym matka nasza za moje koszta i pracę z budo-\n"
            "wała abym one sobie trzymał, około którego Gruntu niemałą\n"
            "pracę podjąwszy należycie nawozem zwiozszy niemałym kosztem\n"
            "moim teraz brat mi onego broni i nieda mi go zażywać. Pozwany\n"
            "zaś odpowiedział lubo Brat mój Grzegorz Matkę naszą pochował\n"
            "to słusznie ponieważ ruchomości pozabierał. Sąd niniejszy sprawę\n"
            "między stronami wyrozumiawszy ponieważ ich trzech jest Braci rodzo-\n"
            "nych na których każdemu część po Matce należeć powinna udział\n"
            "a Brata trzeciego Piotra ad praesens niemasz któremu należy część,\n"
            "aż onego przyjdzie, idzie teraz urząd powinien condescendować wydzielić\n"
            "na trzech Braci, czas praesentes trzecią część będzie podzielić do po-\n"
            "wrotu Brata trzeciego Piotra będą zażywać. Powydzielonym zaś gruncie\n"
            "powinien pozwany medietatem Summy wydanej na pogrzeb Matki A-\n"
            "ktorowi oddać. Którym to Dekretem strony obiedwie kontentowały się.\n"
            "Actum Feria 3tia ante Festum S. Stanislai Anno 1709:\n"
            "W sprawie Między Uczciwym Franciszkiem Sędzikiem Aktorem,\n"
            "Pozwanym zaś Uczciwym Janem Soponiakiem Szwagrem Aktorowym\n"
            "ratione Sukcessyi pozostałej po nieboszczyku Tomaszu Sędziku\n"
            "Oycu ich, wniósł Aktor skargę przeciwko pozwanemu że dobra wszystkie\n"
            "pozostałe po nieboszczyku rodzicu naszym dotychczas trzyma\n"
            "onych zażywa ani dotychczas iak z gruntów pozostałych także\n"
            "bydła"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "fol. 3r",
        "data_rok": "1709",
        "osoby_i_podmioty": (
            "Franciszek Sędzik (uczciwy, aktor); "
            "Jan Soponiak (uczciwy, szwagier pozwanego); "
            "Tomasz Sędzik (nieboszczyk, ojciec); "
            "Jan Barankowicz (podwójci); "
            "Mateusz Kowacki (burmistrz); "
            "Kazimierz (wzmiankowany o grunt)"
        ),
        "kategoria": "Sprawa spadkowa / Podział majątku",
        "opis_sprawy": "Dokończenie sprawy Franciszka Sędzika przeciwko szwagrowi Janowi Soponiakowi o sukcesję po Tomaszu Sędziku (bydło, dwie krowy, kwatera, chata, stodoła, 7 zagonów w Sulanku, sukmany); sąd deputował Jana Barankowicza podwójciego i Mateusza Kowackiego burmistrza do podziału majątku na trzy części (dla aktora, żony pozwanego i trzeciej siostry). Poniżej wpis z piątku przed Zielonymi Świątkami 1709 r.: manifestacja Franciszka Sędzika z dekretu przeciwko Janowi Soponiakowi.",
        "kwoty_i_podatki": "4 złote (za krowę); 4 zł (za przywłaszczenie); po 10 grzywien (vadium)",
        "transkrypcja": (
            "Bydła innego tudzież ruchomych rzeczy, zboża ozimego kilka\n"
            "bieróg [kóp], na ostatek stodoły, przedał chlewów trzy, komory i in-\n"
            "ne naczynia gospodarskie niczego własnego żyta który siedzi [...] sam\n"
            "mam [...] żądam za kół zupełny rachunek. Zapytał mnie Pozwany od-\n"
            "powiedział iż cokolwiek było zboża w polu to było wspólne z Ojcem, na\n"
            "czym co zaś pretenduie sobie u mnie Ojciec której siedem kóp temu przy-\n"
            "znaię, krowy trzy które mi z nich sam zapłacił [...] krowę jedną zastała barć.\n"
            "Szwagierowie też jego dwie Owce [...] tylko uległ do obory wszystkie padło [...] jako\n"
            "ludziom świadomo wiary godnym, krowa ta zdechła [...] zapłacę za krowę złto:\n"
            "Cztery, chałupę tę przedałem z prawem Kazimierzowi broniąc Gruntu,\n"
            "tego którego się on dopomina y co mi jeszcze należy [...] stra-\n"
            "ciłem przy tym że i inne rzeczy iak obiedwie tak ciężkich podziemnych [...]\n"
            "dobra mnie wypowiedzieć. Sąd niniejszy kontrowersyi stron obie-\n"
            "dwu należycie wysłuchawszy nakazuje aby strony obiedwie [...] zgodzi-\n"
            "ły się z sobą z urzędu Wójtowskiego Panów przybrawszy Sąsiadów\n"
            "należycie onych iak w niwie tudzież w Sulanku na trzy części\n"
            "podzielili gdyż ta pozostała Sukcessya po rodzicu należy iak Aktorowi\n"
            "z Bratem też Żonie pozwanego i Siostrze na który podział deputo-\n"
            "wani z Urzędu Wójtowskiego Sław. Jan Barankowicz Podwójci, Sław.\n"
            "Matyasz Kowacki Burmistrz, y z Sąsiadami wszystkich podzielili na\n"
            "trzy części w niwie dostało im po siedem zagonów, w Sulanku po\n"
            "kwaterze, Chałupa najmłodszej córce, Stodoła obiema siostrom w pół,\n"
            "Zaspokoiwszy Aktor niezbytnie wolne schowanie powinien mieć w tej\n"
            "stodole, pozwany zaś powinien na wszelkie pretensye przysiąc iż tak\n"
            "z kotłem iak na swoją potrzebę nic nie obrócił z pozostałych rzeczy po nie-\n"
            "boszczyku rodzicu i z której siedem żyta i sukmany które winien A-\n"
            "ktorowi. Vadium między nimi kładą strona stronie do dalszych. Kto\n"
            "nie okazyą dać miała ma dać grzywien 10 parti et Judicio więzie-\n"
            "nia w krasne dwa Niedziel.\n"
            "Actum Feria 6ta ante Festum Solennia Pentecostes 1709:\n"
            "Uczciwy Franciszek Sędzik z Dekretu Ferowanego sub Actu Feri-\n"
            "a 3tia ante Festum S. Stanislai Manifestował się przed niniejszym\n"
            "Sądem na przeciw Uczciwemu Janowi Soponiakowi z bratem [...]\n"
            "Dekretu superius specificati naznaczoną przysięgę na dzień [...]\n"
            "tenże które Aktor miał przeciwko niemu On ani przysiągł [...]\n"
            "nał na termin Okon naznaczony ale jeszcze Aktora y z [...] się"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "fol. 3v",
        "data_rok": "1709 / 1711",
        "osoby_i_podmioty": (
            "Franciszek Sędzik (aktor); "
            "Jan Soponiak (pozwany); "
            "Kazimierz Zielianek (uczciwy, brat rodzony); "
            "Stanisław Zielianek (uczciwy, brat rodzony); "
            "Bartłomiej Zielianek (uczciwy, brat rodzony); "
            "Wawrzyniec Zielianek (nieboszczyk, ojciec); "
            "Łukasz Zielianek (czwarty brat, nieobecny); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Szczepan Kostkowicz (sławetny, burmistrz); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Tomasz Dąbek (uczciwy, wójt przysięgły)"
        ),
        "kategoria": "Dział majątkowy / Kwitacja",
        "opis_sprawy": "Dokończenie sprawy Sędzika z Soponiakiem (skazanie na 20 grzywien i 4 niedziele więzienia). Następnie dział z 1709 r. między braćmi Kazimierzem, Stanisławem i Bartłomiejem Zieliankami po zmarłym ojcu Wawrzyńcu Zielianku (Stanisław i Bartłomiej zatrzymują chałupę, spłacając Kazimierzowi 50 zł w dwóch ratach po 25 zł w latach 1710 i 1711, a nieobecnemu Łukaszowi w razie powrotu po 37 zł). Poniżej kwitacja z 1711 r., w której Kazimierz Zielianek kwituje brata Stanisława z odbioru 25 zł. Na dole nagłówek aktu z 1711 r. (ciąg dalszy na fol. 4r).",
        "kwoty_i_podatki": "20 grzywien (vadium); 50 zł (spłata dla Kazimierza w dwóch ratach po 25 zł na 1710 i 1711); 37 zł (część dla Łukasza); 25 zł (kwitacja)",
        "transkrypcja": (
            "Tudzież i Sąd spropagował bo [...] któremi przysądziwszy\n"
            "sprawę pozwolił powysłuchać na ostatek y samego Soponiaka\n"
            "kazał zdać Sąd niniejszy żądaiąc [...] z dalszym nie [...] między\n"
            "stronami Vadium zakłada Grzywien 20. do dyspozycyi Sądu\n"
            "y więzienia w krasne Niedziel Cztery.\n"
            "Actum Coram Officio Advocatali Feria 6ta ante\n"
            "Festum S. Joannis Baptistae proxima 1709:\n"
            "Przed Sądem y Aktami niniejszymi Urzędu P.S. Osobiście stanąwszy\n"
            "Uczciwi Kazimierz, Stanisław, Bartłomiej Zieliankowie Bracia Ro-\n"
            "dzeni zdrowi będąc na ciele y umyśle nie przymuszeni ale iasnie\n"
            "dobrowolnie zeznali słowy wyrzekliwemi wyznali iż za onym w po-\n"
            "dziale pozostałej Sukcessyi po Nieboszczyku Wawrzyńcu Zielianku Ro-\n"
            "dzicu ich zadoyść uczyniono, Na które podział deputowani byli Sławet-\n"
            "ni PP. Jan Barankowicz Podwójci, Szczepan Kostkowicz Burmistrz, Kacper\n"
            "Frankiewicz Pisarz, Uczciwy Tomasz Dąbek Wójt przysięgły z obyczaju Do-\n"
            "broczyńca, Naprzód Kazimierzowi Starszemu powinni spłacić Stanisław y\n"
            "Bartłomiej złto: 50. które maią oddać na dwie raty pierwszą ratę na Świąt-\n"
            "ki tych Królów złto: 25 w Roku 1710. Drugą ratę na S. Jan Chrzciciel w Ro-\n"
            "ku 1710. Stanisławowi Stodoła y chata wielka przy chałupie, Bartło-\n"
            "miejowi Chałupa y chlewy, mały kwaternik roli Stanisławowi y Kazimie-\n"
            "rzowi po kwaterze także z statkami ręcznymi do Gospodarstwa należącymi obie-\n"
            "ma aput należy; zaś należy do surowej Sukcessyi trzech należy aby każdy\n"
            "z nich po części miał, Łukaszowi którego teraz niemasz ieżeliby się w dobrym\n"
            "zdrowiu powrócił powinni będą ci wyż wyrażeni oddać onemu złto: 37.\n"
            "swoich części y do domu przyjąć co będzie należało iemu udział bez ża-\n"
            "dnych turbacyi y terminów prawnych.\n"
            "Actum Feria 4ta ante Festum S. Joannis Baptistae 1711:\n"
            "Przed tymże Sądem personaliter stanąwszy Uczciwy Kazimierz Zielianek\n"
            "praesentibus recognoscit iż mu się zadosyć stało od Uczciwego Stanisława\n"
            "Zielianka Brata iego w dysponowaniu Sukcessyi wyż wyrażonej po Rodzicach\n"
            "ich podzielonych złto: 25. Których odebranych pieniędzy Dn. Stanisława\n"
            "y iego Sukcessorów kwituie y wolnymi czyni sobie prawa żadnego nie zo-\n"
            "stawiając ani swoim Sukcessorom czasy zapisano y do Akt niniejszych przy-\n"
            "jęto.\n"
            "Actum Coram Officio Advocatali Crasnicensi Feria 6ta\n"
            "post Festum S. Josephi Confessoris proxima Anno 1711:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "fol. 4r",
        "data_rok": "1711 / 1713",
        "osoby_i_podmioty": (
            "Szczepan Kostkowicz (sławetny, podwójci, opiekun); "
            "Tomasz Żelechowicz (sławetny, ławnik, opiekun); "
            "Adam Żelech (nieboszczyk); "
            "Zofia Żelechowa (nieboszczka, żona Adama); "
            "Jakub Rzeźnik (niewierny, Młochion, nabywca); "
            "Katarzyna Żelechówna (starsza córka); "
            "Marianna Żelechówna (córka); "
            "Agnieszka Kędzierska (uczciwa, wdowa po Stanisławie Radzińskim); "
            "Stanisław Radziński (nieboszczyk); "
            "Stanisław Skrzyniarczyk alias Łabos (sąsiad); "
            "Szmolak (Żyd, właściciel chałupy); "
            "Mateusz Nagórny (uczciwy, nabywca); "
            "Marianna Gontarzówna (małżonka Mateusza Nagórnego)"
        ),
        "kategoria": "Sprzedaż nieruchomości / Opieka nad sierotami",
        "opis_sprawy": "Dwa akty zbycia nieruchomości: (1) z 1711 r. — opiekunowie dzieci nieboszczyków Adama i Zofii Żelechów (Szczepan Kostkowicz podwójci i Tomasz Żelechowicz ławnik) sprzedają chałupę po nich pozostałą niewiernemu Jakubowi Rzeźnikowi za 40 zł (z przeznaczeniem na spłatę długów Tomasza Żelechowica, mszę św., wykup sukienki z zastawu oraz dla córek Katarzyny i Marianny); (2) z 1713 r. (piątek przed Wniebowstąpieniem) — Agnieszka Kędzierska, wdowa po Stanisławie Radzińskim, sprzedaje grunt na końcu ogrodu Stanisława Skrzyniarczyka alias Łabosa aż do chałupy Żyda Szmolaka za 12 zł polskich Mateuszowi Nagórnemu i Mariannie Gontarzównie małżonkom.",
        "kwoty_i_podatki": "40 zł (cena chałupy Żelechów, w tym 5 zł dla Tomasza Żelechowica, 5 zł na mszę św., 13 zł na wykup sukienki); 12 zł polskich po 30 gr (cena gruntu Radzińskiej)",
        "transkrypcja": (
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Sławetni PP. Szczepan Kostkowicz Podwójci y Tomasz Żelechowicz Ławnik\n"
            "PP. Opiekunowie po niegdy Uczciwym Adamie Żelechu y Zofiej Małżon-\n"
            "kami zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem\n"
            "uwiedzeni ale iawnie iasnie dobrowolnie zeznali y wyrzekliwemi słowy\n"
            "wyznali iż oni będąc obrani opiekunami do tych wyrażonych Nieboszczyków\n"
            "Adama y Zofiej Małżonków Chałupę po nich pozostałą przedali Niewiernemu\n"
            "Jakubowi Rzeźnikowi Młochionowi za tymi jako będącemu za Summę złto: 40.\n"
            "polskich po monety y liczby w koronie idącej. Których pieniędzy takowy uczy-\n"
            "nili dyspozyt do rąk dla Starszej Córki Katarzyny pomienionych Małżon-\n"
            "ków dali do rąk Tomasza Żelechowica zł. 5. [więcej] sierocie pomienionej Żelechowej do-\n"
            "ręczyli zł. 10. na Mszę Świętą zł. 5. należących do Kwestora S.P. Różańcowej zł. 5.\n"
            "na wykupienie sukienki z zastawy zł. 13. od których powinien paniankom\n"
            "należących zł. 1. do oddania pieniędzy Mariannie należącej, które ich do dobra-\n"
            "nia pieniędzy pomienionego Kupca opiekunowie kwitują wiecznymi czasy\n"
            "nic nie zostawując na pomienione Córki żadnego dziedzictwa ale napomienionego\n"
            "Kupca zupełnie zlewają dopuszczając mu ex nunc realnej intromissyi y spokojnej\n"
            "possessyi wolno będzie pomienionemu Kupcowi pomienioną chałupę przedać dać\n"
            "darować y na swój pożytek iaki będzie rozumiał obrócić. Co się zapisało.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta\n"
            "ante Festum Ascensionis D.I. Christi proxima 1713 Ao.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Uczciwa Agnieszka Kędzierska niegdy Uczciwego Stanisława Radzińskie-\n"
            "go pozostała Małżonka Wdowa zdrowa będąc na ciele y umyśle nie przy-\n"
            "muszona ani żadnym błędem uwiedziona ale iawnie iasnie dobrowolnie\n"
            "zeznała y wyrzekliwemi słowy wyznała iż Ona Grunt swój\n"
            "własny nikomu nie zawiedziony leżący w końcu Ogrodu Stanisława\n"
            "Skrzyniarczyka alias Łabosa ciągnący się do chałupy Żyda Szmolaka my-\n"
            "dlarza, las swój do miejsca Sławetnego Jana Szyszko należące-\n"
            "go [...] y przedała za zł. 12. Polskich w każdy złoty rachując po gr\n"
            "30. Uczciwemu Mateuszowi Nagórnemu y Mariannie Gontarzównie\n"
            "Małżonkom nic sobie prawa ani własności y Sukcessorom swoim nie\n"
            "zostawiając ale napomienionych Kupców swoich y ich Sukcessorów\n"
            "wlewa y kwituje dopuszczając im ex nunc realnej intromissyi y spokoj-\n"
            "nej possessyi wolno będzie pomienionym Kupcom pomieniony grunt przedać\n"
            "dać darować y na swój pożytek iaki będą rozumieli obrócić. Obiecując\n"
            "pomieniona przedawczyni za [...]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "fol. 4v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Wojciech Radomski (uczciwy, sprzedający); "
            "Stanisław Radomski (nieboszczyk, brat); "
            "Piotr Bieniecki (nabywca); "
            "Jan Jabłkowski (nabywca); "
            "Mateusz Kotara (uczciwy, mąż Barbary); "
            "Barbara Bakałarczykówna (żona Mateusza Kotary); "
            "Szymon Piotrowczyk (chory, dłużnik); "
            "Marianna Lusiewiczówna (żona Szymona Piotrowczyka); "
            "Jan Barankowicz (podwójci); "
            "Kacper Frankiewicz (pisarz); "
            "Franciszek Dąbrowski (uczciwy, sąsiad); "
            "Szydłowska (sąsiadka)"
        ),
        "kategoria": "Sprzedaż spadku / Zapis długu na roli",
        "opis_sprawy": "Dwa akty z 1714 r.: (1) w piątek przed św. Stanisławem 1714 r. Wojciech Radomski sprzedaje swoją część sukcesji po bracie Stanisławie Radomskim: chałupę z ogrodem Piotrowi Bienieckiemu za 20 zł oraz grunt Janowi Jabłkowskiemu za 25 zł; (2) we wtorek po Niedzieli Judica 1714 r. urząd przybył do chorego Szymona Piotrowczyka, gdzie ten wraz z żoną Marianną Lusiewiczówną zeznał dług 60 zł polskich u Mateusza i Barbary Kotarów i zapisał im na zabezpieczenie kawałek roli zwanej Piotrowszczyzna na Przedmieściu przy granicach Franciszka Dąbrowskiego i Szydłowskiej.",
        "kwoty_i_podatki": "20 zł (chałupa z ogrodem dla Bienieckiego); 25 zł (grunt dla Jabłkowskiego); 60 zł polskich (dług Piotrowczyków u Kotarów)",
        "transkrypcja": (
            "Actum Feria 6ta ante Festum S. Stanislai Episcopi et\n"
            "Martyris proxima Anno 1714o.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter stanąwszy\n"
            "Uczciwy Wojciech Radomski młodzieniec zdrowy będąc na ciele y umy-\n"
            "śle nie przymuszony ani żadnym błędem uwiedziony ale iawnie iasnie\n"
            "dobrowolnie zeznał y wyrzekliwemi słowy wyznał iż on dobra włas-\n"
            "ne iemu po Nieboszczyku Stanisławie Radomskim bracie iego Sukcessyą\n"
            "należącą w Miasteczku Kraśniku leżące to iest Chałupę z Ogrodem dla Piotra\n"
            "Bienieckiego którą są przedał za cenę złto: 20. którą zostawił Panu Bieniec-\n"
            "kiemu od Nieboszczyka Wojciecha Radomskiego, drugą część zostawił u Pana Jana\n"
            "Jabłkowskiego to iest Grunt Jakuba Jabłkowskiego złto: 25. za którą sumę małą czę-\n"
            "ść dla Radomskiego tenże gruncie pomieniona dobra przysądzono y daruiąc po-\n"
            "mieniony Wojciech Radomski Sławetnemu Panu Janowi Skowrońskiemu mieszczani-\n"
            "nowi Kraśnickiemu Bratu swemu rodzonemu y Sukcessorom iego na la-\n"
            "ta nie zostawiając żadnego syna ani Sukcessorów swoich ale napomienione-\n"
            "go Pana Jana Skowrońskiego y Sukcessorów iego wlewa, do którego wnosi y wlewa\n"
            "pomienione dobra swoich y Sukcessorów iego wolno będzie te dobra przedać dać\n"
            "darować y na swój pożytek iaki będą rozumieli obrócić i obiecuię się tych\n"
            "długów aby pomieniony Pan Paweł Skowroński lub Sukcessorowie iego z [...] zł. 45.\n"
            "przeciw pomienionego Wojciecha Radomskiego długu płacili. Co się zapisało.\n"
            "Actum Feria 3tia post Dnicam Judica Quadragesimalem Anno 1714:\n"
            "Do Urzędu y Akt niniejszych U.S.A. oblicznie stanąwszy Uczciwy Mateusz\n"
            "Kotara y Barbara de gente Bakałarczykówna Małżonkowie żądali pozwola-\n"
            "niemi być aby z kondescendował w Dom Uczciwego Szymona Piotrowczyka P. U.\n"
            "dla rewizyi aby on dał przyznać dług zbyty pomienionym Małżonkom\n"
            "y Barbary Małżonkom. Cuius affectationi iuxta radę Urząd niniejszy pod-\n"
            "nieść raczył w Dom pomienionego Szymona Piotrowczyka Starostych Panów\n"
            "Jana Barankowicza Podwójciego naszego y Kacpra Frankiewicza Pisarza\n"
            "którzy przyszedłszy w Dom do pomienionego Szymona Piotrowczyka zastała go na\n"
            "ciele słabego ale na umyśle zdrowego będąc nie przymuszony ani żadnym błędem\n"
            "uwiedziony tym sposobem z Małżonką y Marianną de gente Lusiewiczówna\n"
            "Małżonka iego oboje zeznali y wyrzekliwemi słowy wyznali iż są powinni\n"
            "Uczciwym Mateuszowi y Barbarze Kotarom Małżonkom złto: 60. Polskich goto-\n"
            "wych y rzetelnie odliczonych pieniędzy monety y liczby w Koronie idącej, które\n"
            "pożyczając po zł. 30 których to pieniędzy wątpliwej napisanej y gwałtownej na\n"
            "tę potrzebę pożyczył długu przy tak wielkim ubóstwie y nie byli w stanie\n"
            "żeby oddać y wypłacić, ale tym pomienionym długu daią im Rolę kawa-\n"
            "łek swój własny nikomu nie zawiedziony antiquitus nazwany Piotrowszczy-\n"
            "zna leżąca na Przedmieściu na pisanym łanie między miedzami jednej strony nie-\n"
            "boszczyka Franciszka Dąbrowskiego z drugiej miedza pomienionego Maty-\n"
            "asza Kotara rozciągająca się od granicy Szydłowskiej skłaniając do granicy\n"
            "Sławetnego [?] i w tej jako z dawna iego wymierzona kwaterze zbywa\n"
            "pomieniony Mateusz y Barbara Kotarowie Małżonkowie y ich Sukcessorom"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "fol. 5r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Mateusz Kotara (nabywca); "
            "Barbara Kotarowa (nabywczyni); "
            "Szymon Piotrowczyk (dłużnik); "
            "Marianna Piotrowczykowa (żona Szymona); "
            "Sebastian Madejczyk (uczciwy, brat); "
            "Szymon Madejczyk (uczciwy, brat); "
            "Jadwiga Madejczykówna (siostra); "
            "Marianna Madejczykówna (siostra); "
            "Józef Madejczyk (nieboszczyk, ojciec); "
            "Jakub Szyszka (wójt); "
            "Tomasz Jaworek (podwójci); "
            "Michał Piotrowczyk (przysiężny); "
            "Wojciech Wardęga (sąsiad); "
            "Ejzyk Moszkowic (niewierny, obywatel kraśnicki); "
            "Andrzej Petrykowski (sławetny, mieszczanin kraśnicki, świadek 1)"
        ),
        "kategoria": "Dział majątkowy / Śledztwo w sprawie pożaru",
        "opis_sprawy": "Dokończenie zapisu długu Szymona Piotrowczyka dla Kotarów; następnie dział majątku z 1714 r. (piątek po Wniebowstąpieniu) po zmarłym Józefie Madejczyku między dziećmi Sebastianem, Szymonem, Jadwigą i Marianną Madejczykami (z udziałem wójta Jakuba Szyszki, podwójciego Tomasza Jaworka i przysiężnego Michała Piotrowczyka); wreszcie początek dochodzenia z poniedziałku po Wniebowstąpieniu 1714 r. na żądanie Ejzyka Moszkowica o pożar w jego domu — zeznanie 1. świadka Andrzeja Petrykowskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "mocni będą zażywać przedać dać darować y na swój pożytek iaki będą chcieli\n"
            "najlepszy obrócić bez żadnej przeszkody mając od tej pollicytacyi [...]\n"
            "gdyby zaś wyż pomienieni Szymon y Marianna Małżonkowie nie odkupiwszy\n"
            "nie sobie żadnego prawa ani własności do pomienionego gruntu ani Sukcessorom\n"
            "swoim nie zostawują, ale napomienionych Mateusza y Barbary Kotarów Małżon-\n"
            "ków y ich Sukcessorów wlewają y oddają. Którą dyzpozycyą one czasu realnej\n"
            "intromissyi y spokojnej possessyi iest do Akt przyjęto y zapisano.\n"
            "Actum Feria 6ta post Ascensionis Dni Jesu Christi 1714to.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. oblicznie stanąwszy Uczciwi\n"
            "Sebastian, Szymon Madejczykowie y Jadwiga, Marianna Siostry ich ro-\n"
            "dzone zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym błę-\n"
            "dem uwiedzeni ale iawnie iasnie dobrowolnie zeznali y wyrzekliwemi\n"
            "słowy wyznali iż oni zadosyć uczynili w podziale Sukcessyi pozostałej\n"
            "po Nieboszczyku Józefie Madejczyku Rodzicu ich. Do którego to\n"
            "dzieci do którego podziału uprosili sobie przyjaciół Uczciwego Jakuba\n"
            "Szyszkę Wójta y Sławetnego Tomasza Jaworka Podwójciego miasta\n"
            "tutejszego, Uczciwego Michała Piotrowczyka także Spadkobiercę z tejże\n"
            "wsi. Którzy między nimi takowy porządek uczynili i podzieliwszy. Naprzód\n"
            "Starszemu Synowi Sebastianowi Madejczykowi Roli kwatery wedle miedzy\n"
            "Uczciwego Pawła Kwaśnika z stodołką i ogrodem, młodszemu Szymonowi Madejczyko-\n"
            "wi drugiej kwatery roli z chałupą także z ogrodem i stodołą, zaś siostrom\n"
            "dwiema pomienionych Madejczyków Starszej Siostrze Jadwidze Kielian-\n"
            "kowej z drugiej części roli kwatera z ogrodem, młodszej Siostrze Ma-\n"
            "riannie druga kwatera roli podle miedzy Uczciwego Wojciecha Wardęgi\n"
            "także z ogrodem. Co się do Akt niniejszych przyjęto i zapisano.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 2da post\n"
            "Festum Ascensionis Domini D.I. Christi prox. 1714.\n"
            "Testimonium exparte Infidelis Eyko Moszkowic\n"
            "Na żądanie Niewiernego Eyka Moszkowica Obywatela Kraśnickiego\n"
            "będąc do Sądu niniejszego U.S.A. pozwani niżej opisani świadkowie\n"
            "na wydanie prawdziwego świadectwa którzy stanąwszy oblicznie przed\n"
            "Sądem każdy z nich z osobna będąc obowiązani przysięgą cielesną według pra-\n"
            "wa przez podniesienie dwóch palców ku niebu takowe świadectwo wydał:\n"
            "1mus Testis: Famatus Andreas Petrykowski Mieszczanin Kraśnicki o przedmieście\n"
            "należący przysięgą cielesną przez położenie ręki na piersiach takowe świade-\n"
            "ctwo wydał to iest w Zaduszny [przedostatni] dzień po świętach do dnia uczy-\n"
            "niłem kiedy gwałtu ktoś zawołał [...] wyszedłem y słyszałem [...]\n"
            "na górze [...] y gwałt [...] ale dymu było wiele"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "fol. 5v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Szymon Solski (uczciwy, świadek 2); "
            "Stanisław Kacperek (uczciwy, świadek 3); "
            "Tomasz Jaworek (uczciwy, świadek 4); "
            "Hana Baranowiczówna (niewierna, służebnica Ejzyka Moszkowica, świadek 5); "
            "Ejzyk Moszkowic (Żyd, poszkodowany); "
            "Pan Bieńkowski (wzmiankowany)"
        ),
        "kategoria": "Śledztwo w sprawie pożaru / Zeznania świadków",
        "opis_sprawy": "Dalsze zaprzysiężone zeznania świadków w sprawie pożaru u Ejzyka Moszkowica: 2. świadek Szymon Solski (widział żonę Ejzyka w sieni i dym), 3. świadek Stanisław Kacperek (szedł do kościoła na nabożeństwo, widział dym i powiadomił Pana Bieńkowskiego), 4. świadek Tomasz Jaworek (widział ogień na górze nad izbą i ratował z sąsiadami), 5. świadek Hana Baranowiczówna służebnica Ejzyka (zeznała pod przysięgą o ogniu na górze i ratowaniu dzieci z domu Ejzykowego).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "żydowskie ten ogień był na górze y odynienia niedaleko słyszałem Żydów\n"
            "krzyk [...]\n"
            "2dus Testis: Honestus Simon Solski recognovit wyiechałem sobie na drogę y u-\n"
            "jrzałem przed Domem Ejzyka Moszkowica dym z góry y zawołałem na ludzi [...]\n"
            "z sieni y pytałem się czego [...] pomienionego nie powiedział ale bie-\n"
            "żał do Pana Bieńkowskiego [...] do Pana Dzięcielego słyszałem na górze ogień\n"
            "że ogień na górze, pytałem się skąd się to wzięło, powiedzieli mi [...] iest\n"
            "od Pana z sieni.\n"
            "3tius Testis: Uczciwy Stanisław Kacperek recognovit do dnia w dzień codzienny\n"
            "szedłem do Kościoła na Nabożeństwo, poszedłem przez Ejzyka na po-\n"
            "łudniu, weszła w sień widzę z sieni dym nią idzie y ludzi pełno wołali,\n"
            "pytałem się czego nawołują, ona do mnie nic nie rzekła tylko otworzyła\n"
            "tam trochy na płomieniu [...] biegał z końmi do studni [...] nie\n"
            "go spytał dokąd to idziesz, on rzekł oto się zapaliło u Żyda Ejzyka [...]\n"
            "wody do sieni [...] do sieni y z sieni [...] tam stąpał co tam słyszałem\n"
            "wieli dzieci z góry o ogień y poszedłem do Kościoła y dogoniłem Pana\n"
            "Bieńkowskiego y powiedziałem mu co się stało w domu Ejzyka powiedział [...]\n"
            "zaczęło y dym [...] ogień z domu się walił z pod rynny.\n"
            "4tus Testis: Uczciwy Tomasz Jaworek recognovit szedłem sobie do Kościoła w dzień\n"
            "codzienny [...] przyjechałem do miasta słyszałem u Ejzyka szum na po-\n"
            "łudniu spytałem się czego [...] nie wiedzieć ona weszła do mnie złe z gorącej\n"
            "izby pobiegłem na górę widziałem ogień na górze nad izbą z drzwiczkami\n"
            "było nie mało dymu [...] wróciłem na górę y ratowałem iakom mógł\n"
            "nosiłem na górę moi ludzie tam gasili kowalikiem widziałem domu onego przy-\n"
            "sła [...] do swego ratuj bo zgorzejem niezeznaniem [...] nie przy-\n"
            "patrował bo do tego czasu nie było alem ratował ile mogłem.\n"
            "5tus Testis: Niewierna Hana Baranowiczówna służebnica Eyka Moszkowica Sub Juramento\n"
            "recognovit że tam natenczas z gospodynią swoją Żydówką kończyła\n"
            "[...] o ogień zaraz wezwała w sieni gorzało [...] dym obudził [...]\n"
            "z gorącej sieni [...] ogień z dymem [...] pościelą [...]\n"
            "y dzieci [...] uciekać do sieni słyszałem\n"
            "ogień na górze to prawda o spaleniu u Ejzyka i słyszeliśmy\n"
            "że bez [...] czego [...] z tym ogniem z sieni ma iść do\n"
            "niej nie zechce [...] w tym Żydówka poszła do Domu swego y\n"
            "tam [...] z Domu Eykowego z Dziećmi z naszymi\n"
            "ludźmi przybiegli [...] ludzie ratować iak mogli\n"
            "ludzie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "fol. 6r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Jan Kowalski (uczciwy, świadek 6); "
            "Bojarski (wzmiankowany, sąsiad); "
            "Dąbrowski (wzmiankowany, sąsiad); "
            "Paweł Krowicki alias Bunykiel (uczciwy, mieszczanin kraśnicki, sprzedający); "
            "Elżbieta Madejówna alias Organiścianka (żona Pawła Krowickiego); "
            "Mateusz Nagórny (sąsiad); "
            "Franciszek Gołdowski (uczciwy, sąsiad); "
            "Jan Szyszkowicz (uczciwy, nabywca); "
            "Jadwiga Szyszkowiczowa (żona Jana); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Józef Wilk (młynarz, w sprawie)"
        ),
        "kategoria": "Śledztwo w sprawie pożaru / Sprzedaż chałupy",
        "opis_sprawy": "Dokończenie zeznań o pożarze u Ejzyka Moszkowica (6. świadek Jan Kowalski o gaszeniu ognia i sąsiadach Bojarskim i Dąbrowskim). Następnie z poniedziałku przed św. Antonim Padewskim 1714 r.: Paweł Krowicki alias Bunykiel i Elżbieta Madejówna sprzedają chałupę swoją przy płotach Mateusza Nagórnego do domu Franciszka Gołdowskiego za 30 zł polskich Janowi i Jadwidze Szyszkowiczom małżonkom (obecni Jan Barankowicz i Kacper Frankiewicz). Na dole krótki wpis z poniedziałku przed św. Janem Chrzcicielem 1714 r. dotyczący Józefa Wilka z młyna.",
        "kwoty_i_podatki": "30 zł polskich po 30 gr (cena chałupy Krowickich)",
        "transkrypcja": (
            "6tus Testis: Uczciwy Jan Kowalski recognovit że [...] słyszałem [...]\n"
            "pobiegłem przed Dom [...] Żydowicy dym [...] przybiegłem do\n"
            "izby [...] przybiegł [...] do Domu pośpieszyłem dla [...] ludzi\n"
            "gdy [...] zgorzało [...] na [...] pobiegłem do Studni [...] nie-\n"
            "wiedzieli [...] ogień [...] ratowałem\n"
            "[...] od Bojarskiego y Dąbrowskiego przybiegli na ratunek [...]\n"
            "y pomogłem gasić [...] zgorzało [...] dymu [...] ogień\n"
            "nie wiem [...] zgorzało [...] ale [...] na ratunek\n"
            "[...]\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria\n"
            "2da ante Festum S. Antoni de Padua proxima 1714to.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Uczciwy Paweł Krowicki alias Bunykiel Mieszczanin Kraśnicki\n"
            "z przytomnością pracowitej Małżonki swoiej Elżbiety Madejowny alias\n"
            "Organiścianki zdrowi będąc na ciele y umyśle nie przymuszeni ani\n"
            "żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie małżonek z przy-\n"
            "tomnością Małżonki swoiej iako opiekuna\n"
            "dożywotniego zeznali y wyrzekliwemi słowy wyznali iż oni chałupę swoię\n"
            "własną nikomu nie zawiedzioną w mieście leżącą z placem własnym\n"
            "podług płotów Mateusza Nagórnego ciągnącą się do domu Franciszka\n"
            "Gołdowskiego przedali z długą [...] na plac [...] y przeda-\n"
            "li z dobrą wolą y zezwoleniem Uczciwemu Janowi Szyszkowiczowi y\n"
            "Jadwidze de gente Krowickiej Małżonkom za Summę Złotych Polskich\n"
            "Trzydzieści rachując po groszy 30. których to odebraniu pieniędzy\n"
            "oni pomienieni Małżonkowie Kupców swoich wiecznymi czasy kwitują nie\n"
            "zostawiając sobie prawa ani własności ani Sukcessorom swoim ale na pomienionych\n"
            "Kupców swoich y ich Sukcessorów wlewają dopuszczając im ex\n"
            "nunc realnej intromissyi y spokojnej possessyi. Na które [...] de-\n"
            "putowani byli Sławetni Panowie Jan Barankowicz Podwójci, Kacper\n"
            "Frankiewicz Pisarz y którzy przyszedłszy widzieli wolną y\n"
            "niezawiedzioną pomienioną chałupę, przedać dać darować y obrócić\n"
            "na swój pożytek iaki będą rozumieli wolno będzie. Co się zapisało.\n"
            "Actum Feria 2da ante Festum S. Joannis Baptistae proxima 1714.\n"
            "Na instancyą Sławetnego Pana Józefa Wilka z Młynarza Kraśnickiego\n"
            "[...] Dekretu U.S.A. oblicznie [...]\n"
            "y pomienionym sposobem [...]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "fol. 6v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Pinkus Dawidowicz (niewierny, arendarz kraśnicki); "
            "Szymon Gałka (mieszczanin, dłużnik/zastawca); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Józef Zieliński (sławetny, ławnik); "
            "Tomasz Żelechowicz (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Ks. Antoni Skotnicki (wielebny, proboszcz kraśnicki); "
            "Lejzor Zyman (niewierny, dłużnik); "
            "Icko Jakubowicz (niewierny, protestujący); "
            "Andrzej Petrykowski (sławetny, pozwany); "
            "Józef Wilk (uczciwy, aktor); "
            "Marcin Pawłek (uczciwy, pozwany); "
            "Walenty Budzisławski (uczciwy, aktor); "
            "Paweł Szymańczyk (pozwany); "
            "Sebastian Szymańczyk (pozwany)"
        ),
        "kategoria": "Zastaw / Protestacje / Sprawy o długi",
        "opis_sprawy": "Pięć wpisów z czerwca–lipca 1714 r.: (1) dokończenie sprawy z fol. 6r; (2) zapis zastawu chałupy Szymona Gałki u arendarza Pinkusa Dawidowicza na 150 zł; (3) rekwizycja ks. proboszcza Antoniego Skotnickiego przeciwko Żydowi Lejzorowi o należność kościoła św. Ducha; (4) protestacja Icka Jakubowica przeciwko Andrzejowi Petrykowskiemu o pobicie/szkodę na 14 zł; (5) sprawa Józefa Wilka przeciwko Marcinowi Pawłkowi o dług 9 zł (nakaz zapłaty 4 zł 9 gr); (6) początek sprawy Walentego Budzisławskiego przeciwko Pawłowi i Sebastianowi Szymańczykom o dług.",
        "kwoty_i_podatki": "150 zł (zastaw na chałupie Sz. Gałki); 14 zł (szkoda w protestacji I. Jakubowica); 9 zł i 4 zł 9 gr (dług M. Pawłka)",
        "transkrypcja": (
            "[dokończenie wpisu z fol. 6r ...]\n"
            "Sub Eodem Actu\n"
            "Na instancyą Niewiernego Pinkusa Dawidowicza Arendarza Kraśnickiego\n"
            "Sąd niniejszy U.S.A. deputował na oddanie chałupy z gruntem niegdy\n"
            "Szymona Gałki o długu złto: 150 na których to sumę iest zapisana-\n"
            "mi Urzędu PP. Jana Barankowicza Podwójciego, Józefa Zielińskiego,\n"
            "Tomasza Żelechowicza Ławników, Kaspra Frankiewicza Pisarza [...]\n"
            "obowiązani od dobrania długu oddać, za co obiecawszy bez żadnej\n"
            "ekskuzacyi Kraśnickiego co iest zapisano.\n"
            "Actum Feria 2da post Festum S. Joannis Baptistae proxima 1714to.\n"
            "Na affectacyą Wielebnego Jmci X. Antoniego Skotnickiego Proboszcza Kraśnickiego\n"
            "ieszcze w sprawie przeciwko Niewiernemu Lejzorowi o dług Świętego Ducha\n"
            "Kraśnickiego, bo [...] przyniesie [...]\n"
            "Actum Feria 4ta post Festum S. Joannis Baptistae\n"
            "Videnda protestationis Infidelis Ickus Jakubowic contra Famatum Andream\n"
            "Petrykowski [...]\n"
            "który zabił [...] bydło [...] zł. 14 in cuius [...]\n"
            "Actum Coram Officio Composito die Sabbatho post Festum S. Petri\n"
            "Apostoli proxima Anno 1714.\n"
            "W sprawie Między Uczciwym Józefem Wilkiem Aktorem, a pozwanym\n"
            "Uczciwym Marcinem Pawłkiem ratione długu zł. 9 i przemienia [...]\n"
            "pozwany przyznał złto: 14, a to [...] zł. 4 i groszy 9. między niemi\n"
            "Sąd niniejszy sprawę między niemi przesłuchawszy nakazał\n"
            "iż aby pozwany [...] zapłacił [...] bez żadnych [...]\n"
            "kosztów po [...] S. Macieja [...]\n"
            "Sub Eodem Actu\n"
            "W sprawie Między Uczciwym Walentym Budzisławskim Aktorem, a pozwa-\n"
            "nymi Uczciwymi Pawłem et Sebestianem Szymańczykami ratione długu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "fol. 7r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Walenty Budzisławski (uczciwy, aktor i świadek 1); "
            "Paweł Szymańczyk (pozwany); "
            "Sebastian Szymańczyk (pozwany); "
            "Mateusz Kugiel (uczciwy, świadek 2); "
            "Fabian Gąsiorek (uczciwy/niewierny, aktor); "
            "Jędrzej Petrykowski (sławetny, cechmistrz, pozwany)"
        ),
        "kategoria": "Sprawy o długi / Zeznania o bójce / Sprawa cechowa",
        "opis_sprawy": "Dokończenie sprawy Walentego Budzisławskiego z Pawłem i Sebastianem Szymańczykami o dług (nakaz zapłaty 12 zł + 9 gr i kosztów). Następnie zeznania dwóch świadków (Walenty Budzisławski i Mateusz Kugiel) ze środy po św. Piotrze 1714 r. w sprawie zajścia między Żydem a chłopem na drodze (pobicie i zaginięcie 12 zł). Na dole początek sprawy Fabiana Gąsiorka przeciwko Jędrzejowi Petrykowskiemu cechmistrzowi o zabranie skór i pobicie.",
        "kwoty_i_podatki": "12 zł i 9 gr, suma 16 zł (sprawa Szymańczyków); 12 zł (sprawa z Żydem)",
        "transkrypcja": (
            "złto: 12. których był zaciągnął [...] pozwanych po nieboszczyku [...]\n"
            "w obecności [...] Sąd\n"
            "niniejszy sprawę między stronami przesłuchawszy nakazał aby po-\n"
            "zwani oddali Aktorowi kosztu złto: 12 y gr 9 [...]\n"
            "Summę złto: 16 [...] do dalszego [...] podług [...]\n"
            "dekretu [...] się.\n"
            "Actum Feria 4ta post Festum S. Petri Apostoli prox. 1714.\n"
            "Testimonium exparte Infidelis Ickus Gierszow\n"
            "1mus Testis: Uczciwy Walenty Budzisławski recognovit że wczoraj rano przy-\n"
            "szedł Żyd jakiś z chłopem [...] y poszedł [...] dla [...]\n"
            "piszę małą skórkę [...] y nie ma [...] y poszedł\n"
            "[...] do Żydowa z temi słowami o tym [...] słyszałem\n"
            "biegli za nim y [...] mówił [...] w rzemieślniczej [...]\n"
            "On na to odpowiedział czego wy u mnie chcecie albo [...] a ten\n"
            "cechmistrz od słów tych [...] Żyda za rękę chwy-\n"
            "cił y [...], a Żyd odpowiedział ale miał położyć na stole [...]\n"
            "leżał [...] skórzany wierzch [...] skórzany [...] daj-\n"
            "cie mi pokój bo mnie krew [...] w ramię [...] sobie niesprawied-\n"
            "liwie [...] rzekł Żyd do chłopa [...] wziął\n"
            "skórkę, pieniądze y chciał im płacić [...] od niego po gr 12 [...]\n"
            "skóry [...] skór nie chciał wziąć ieden a drugi [...] zapał Żyd\n"
            "[...] y uciekał Żyd za nim gonił [...] skórzany wierzch\n"
            "Żyd rzekł tego się więcej porwawszy uderzył o ziemię skórzany\n"
            "darowski poszedł do Miasta [...] y poszedł za nimi do [...]\n"
            "2dus Testis: Uczciwy Mateusz Kugiel recognovit że w ten dzień [...] przy-\n"
            "szedł za nimi [...] naprzód się napił [...] powiedział [...]\n"
            "że na drodze [...] dał [...] y poszedł z Górą [...] ale\n"
            "[...] tego nie wiem co miał pieniędzy iak wiele.\n"
            "Sub Eodem Actu\n"
            "W sprawie Między Uczciwym Fabianem Gąsiorkiem Akto-\n"
            "rem A pozwanym Jędrzejem Petrykowskim Cechmistrzem ze-\n"
            "znając słusznie wniósł Aktor skargę przeciw pozwanemu\n"
            "że miałem skóry które iedne poniósł z chłopem na sprzedaż do\n"
            "Jarmarku miałem ia nieść do Żydowa ale nie opowiedział u\n"
            "Cechmistrza dałem gr 4 od Cechmistrza postawiony [...]\n"
            "ków którzy mnie poszarpali z którymi [...] brali pieniądz"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "fol. 7v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Fabian Gąsiorek (aktor); "
            "Jędrzej Petrykowski (cechmistrz, pozwany); "
            "Kacper Gąsiorek (wzmiankowany); "
            "Jan Żmiendza (sławetny, burmistrz kraśnicki); "
            "Szymon Kociński (nieboszczyk); "
            "Jan Majewski (nieboszczyk); "
            "Komisarze Ordynacji"
        ),
        "kategoria": "Sprawa cechowa / Konsens na pusty dom",
        "opis_sprawy": "Dokończenie sprawy Fabiana Gąsiorka przeciwko cechmistrzowi Jędrzejowi Petrykowskiemu o zarekwirowane skóry i 14 zł (apelacja do wójta). Poniżej wpis z poniedziałku po św. Piotrze 1714 r.: Urząd Wójtowski oraz Komisarze dają konsens burmistrzowi kraśnickiemu Janowi Żmiendzy na objęcie i wyremontowanie pustego domu po nieboszczyku Szymonie Kocińskim (wcześniej dzierżonego przez nieboszczyka Jana Majewskiego), w zamian za płacenie podatków miejskich i czynszu kościelnego.",
        "kwoty_i_podatki": "14 zł (za skóry w sprawie Gąsiorka); podatki miejskie i czynsz kościelny z domu po Kocińskim",
        "transkrypcja": (
            "że mi w tej okazyi zginęły. Pozwany na to odpowiedział iż nie wiedziałem\n"
            "że według prawa y przywilejów naszych [...] nie opowiedział skóry\n"
            "bez kupca [...] na targu [...] y przydał się [...]\n"
            "y poszedł [...] on [...] do tego [...] Sąd niniejszy sprawę między\n"
            "stronami wyrozumiawszy [...] słusznej nakazuiąc\n"
            "pozwanemu [...] żeby z [...] Żyda z nich wyłożył u\n"
            "niego Kacper Gąsiorek [...] kiedy albo [...] zginąć [...] na to za-\n"
            "wary [...] jeden z [...] dni Aktorowi [...] że nie ma [...]\n"
            "aby dni in [...] Sąd [...] nie ma [...]\n"
            "na pieniądze za tę skórę wzięte naprzód [...]\n"
            "tak blisko przysięgi [...] za skórę wziętą [...] sprawiedliwie\n"
            "zginęło zł. 14 po wykonanej przysiędze ma pozwany oddać złto: 14. Który-\n"
            "mi [...] nie kontentował się ale prosił appellacyi do Pana Wójta co\n"
            "Sąd dozwolił pozwanemu.\n"
            "Actum Feria 2da post Festum S. Petri Apostoli proxima 1714to.\n"
            "Urząd Wójtowski niniejszy Kraśnicki Na affektacyą Sławetnego\n"
            "Jana Żmiendzy Burmistrza na ten czas Kraśnickiego Consens daie\n"
            "na Dom pusty pozostały po Nieboszczyku Szymonie Kocińskim od [...]\n"
            "Panów P.P. Kommisarzów aby on należycie spory [...] podatki miej-\n"
            "skie y Czynsz Kościelny tudzież do Skarbu nie ginęło do Ksiąg niniejszych\n"
            "przyimuje y zapisać rozkazał którego Consensu iest tenor takowy:\n"
            "My niżej podpisani wiadomo czynimy tym Scriptem z Władzy Urzędu\n"
            "Naszego Kommisarskiego wyż danego Iż pozwalamy Sławetnemu Jano-\n"
            "wi Żmiendzy Burmistrzowi od prawa tutejszemu reparować Dom\n"
            "pusty w pół opadły po Nieboszczyku Szymonie Kocińskim przez Nie-\n"
            "boszczyka Jana Majewskiego odebrany y przez niego aż ad fata swoie zaży-\n"
            "wany, a teraz pustką stoiący Miasto szpecący z którego y podatki miej-\n"
            "skie y Czynsz Kościelny od Summy zapisanej dotychczas przepadał\n"
            "a na ostatek y powinności Skarbowe ginęły. Żeby tedy miasto nie miało\n"
            "żadnej praeiudicyi w reparowaniu tego Domostwa y spokojnym onego\n"
            "zażywaniu niniejszym Skryptem omni meliori modo pomienionemu\n"
            "Sławetnemu Żmiendzy cauemus z tą kondycyą aby naprzód Rewizyą\n"
            "Urzędową tego Domostwa uczynił y w Księgach Wójtowskich zapisał\n"
            "dla pokazania na potym in quali statu te dobra odbierał a po tym wszystkie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "fol. 8r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Jan Żmiendza (sławetny, burmistrz kraśnicki); "
            "Jan Majewski (nieboszczyk); "
            "Samuel Cieńkowski (komisarz); "
            "Świętosław Szukowski (komisarz); "
            "Andrzej Scionek (uczciwy, protestujący); "
            "Jan Słomka (sławetny, pozwany); "
            "Paweł Łejek (uczciwy, sprzedający); "
            "Agnieszka Hadzikówna (żona Pawła Łejka); "
            "Jakub Wardęga (nieboszczyk, sąsiad); "
            "Mikołaj Piotrowczyk (uczciwy, sąsiad); "
            "Kazimierz Łejek (uczciwy, nabywca); "
            "Katarzyna Piotrowczykówna (żona Kazimierza Łejka)"
        ),
        "kategoria": "Konsens komisarski / Protestacja / Sprzedaż roli",
        "opis_sprawy": "Dokończenie skryptu komisarskiego z 28 VI 1714 r. dla burmistrza Jana Żmiendzy (podpisy: Samuel Cieńkowski i Świętosław Szukowski). Następnie protestacja Andrzeja Scionka przeciwko Janowi Słomce o pobicie w domu wójtowskim. Poniżej sprzedaż z piątku przed św. Marią Magdaleną 1714 r.: Paweł i Agnieszka z Hadzików Łejkowie sprzedają połowę roli Kopielińska na Przedmieściu Zatyłu (między miedzami nieboszczyka Jakuba Wardęgi i Mikołaja Piotrowczyka) za 76 zł polskich po 30 gr Kazimierzowi i Katarzynie z Piotrowczyków Łejkom małżonkom.",
        "kwoty_i_podatki": "76 zł polskich po 30 gr (cena połowy roli Kopielińskiej)",
        "transkrypcja": (
            "reparacyej koszta na nie skwitowanych regestrze prawnym do-\n"
            "których Ksiąg Wójtowskich podał y wbudował żeby pomienionemu\n"
            "Sławetnemu Żmiendzy niniejszy zego zadeklarowali krewnych nieboszczyka\n"
            "Majewskiego z tego Domostwa [...] którego tenże Majewski żadnego\n"
            "nie miał [...] w spokoynem trwaniu y prawem skwitował [...]\n"
            "wiecznie niepowinien będzie. Którą to Deklaracyą naszą podpisuiemy\n"
            "naszych Pieczęci y Ręką przyciśnieniami. Dan w Kraśniku Dnia\n"
            "Dwudziestego Ósmego Miesiąca Czerwca Roku Pańskiego 1714.\n"
            "Samuel Cieńkowski mppa [pieczęć]\n"
            "Świętosław Szukowski mppa [pieczęć]\n"
            "Actum Coram Offo: Feria 2da post Festum Divisionis\n"
            "SS. Apostolorum proxima Anno 1714.\n"
            "Videnda protestationis H. Andreae Scionek contra Famatum Joannem\n"
            "Słomka który ratione pobicia protestanta w domu wójtowskim y\n"
            "wołał na protestanta ty mój druhu będziesz złodzieiem iak nie będę\n"
            "miał z siebie sprawiedliwości to cię do Zamościa zawiozę [...] więzienia\n"
            "co iest zapisano.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cras-\n"
            "nicensi Feria 6ta ante Festum S. Mariae Magdalenae\n"
            "proxima Anno 1714to. Uczciwi Paweł y Agnieszka Hadzikówna\n"
            "Małżonkowie [nadpisane: Uczciwym Kazimierzowi y Katarzynie Małżonkom ...]\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście sta-\n"
            "nąwszy Uczciwa Agnieszka Hadzikówna z przytomnością Pawła\n"
            "Łeyka męża swego iako opiekuna dożywotniego zdrowi będąc na\n"
            "ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni a-\n"
            "le iawnie iasnie dobrowolnie zeznali y wyrzekliwemi słowy wy-\n"
            "znali iż oni połowicę roli własnej antiquitus nazwanej Kopielińska,\n"
            "[na marginesie: niezawiedzioną ...] leżąca na Przedmieściu Zatyłu między miedzami z jednej strony mie-\n"
            "dza uczciwego Nieboszczyka Jakuba Wardęgi z drugiej miedza uczciwego\n"
            "Mikołaja Piotrowczyka pomienionej Agnieszce Hadzikównie teraz\n"
            "niegdy Łeykowej naturalnym sposobem po Matce iey należąca\n"
            "oni przedali wiecznymi czasy resignowali Uczciwym Kazimierzowi y\n"
            "zieliankowi y Katarzynie de gente Piotrowczykówna Małżonkom za\n"
            "Summę Złotych Polskich 76. w każdy Złoty rachując po gr 30. których to\n"
            "odebranych y rzetelnie odliczonych pieniędzy pomienieni Paweł y\n"
            "Agnieszka Łeykowie Małżonkowie pomienionych Kazimierza y Ka-\n"
            "tarzynę"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "fol. 8v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Paweł Łejek (sprzedający); "
            "Agnieszka Łejkowa (sprzedająca); "
            "Kazimierz Łejek (nabywca); "
            "Katarzyna Łejkowa (nabywczyni); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Szymon Mogiła (sąsiad); "
            "Ks. Latermanowicz (jmć, aktor); "
            "Tomasz Zdąbek (uczciwy, pozwany); "
            "Marianna (niewierna, aktorka); "
            "Stanisław Kaczanowski (pozwany); "
            "Michał Dębowski (urodzony/szlachetny); "
            "Jan Szymański (pracowity); "
            "Icko Moszkowic (niewierny, dłużnik)"
        ),
        "kategoria": "Sprzedaż roli / Sprawy o długi i szkody",
        "opis_sprawy": "Dokończenie sprzedaży roli przez Pawła i Agnieszkę Łejków (obecni deputowani Jan Barankowicz podwójci i Kacper Frankiewicz pisarz, wzmianka o sąsiedzie Szymonie Mogile). Następnie trzy wpisy z lipca–sierpnia 1714 r.: (1) sprawa ks. Latermanowica przeciwko Tomaszowi Zdąbkowi o wzięcie kamienia młyńskiego na olej; (2) sprawa niewiernej Marianny przeciwko Stanisławowi Kaczanowskiemu o zwrot długu (odłożona dla zeznań świadków); (3) manifestacja urodzonego Michała Dębowskiego i pracowitego Jana Szymańskiego przeciwko Żydowi Ickowi Moszkowicowi o dług 40 zł.",
        "kwoty_i_podatki": "40 zł (dług Icka Moszkowica)",
        "transkrypcja": (
            "zielianków Małżonków Kupców swoich kwitują nic sobie prawa ani\n"
            "Sukcessorom nie zostawując ale napomienionych zielianków Kupców swo-\n"
            "ich y ich Sukcessorów wlewają dopuszczając im ex nunc realnej\n"
            "spokojnej intromissyi y wolnej possessyi na którą to intromissyą by-\n"
            "li deputowani z Urzędu Wójtowskiego Sławetni PP. Jan Baranko-\n"
            "wicz Podwójci Miejski Kraśnicki y Kacper Frankiewicz Pisarz\n"
            "należący do Kraśnickich Ksiąg Miejskich. Szymonem Mogiłą\n"
            "który skazał za grunt pomieniony według zwyczaju y pra-\n"
            "wa popisywawszy podzielić się gruntem przez tegoż męża i go-\n"
            "go oddali y do Akt niniejszych zapisem wykazali pomienionym Ka-\n"
            "zimierzowi y Katarzynie zieliankom Małżonkom. Co się zapisało.\n"
            "Actum Feria 3tia in Vigilia S. Jacobi Apostoli prox. 1714to.\n"
            "W sprawie między Jmcią X. Latermanowiczem Aktorem a Uczciwym To-\n"
            "maszem Zdąbkiem ratione wzięcia Kamienia Młyńskiego na olej przez\n"
            "pozwanego od Aktora do oddania nakazania której Dni kierować dał\n"
            "pozwany przyznał się że w nocy dwie między stronami spotykał.\n"
            "Sąd niniejszy sprawę między stronami przychylając nakazuje aby\n"
            "Aktor na niego Grzegorz [...] który jest sąsiad z [...] i\n"
            "ponieważ pozwany oddał tego kamienia na czas naznaczony\n"
            "nakazuje zaś onego kierunek [...] na przyszły Sąd [...] a-\n"
            "żeby blisko przybył w tę niedzielę na przyszłą Aktor kamienia tego\n"
            "przez tylko sześć godzin dać w ten kamień [...] brać po-\n"
            "winien [...] w który dzień na czas nie odda naznaczony.\n"
            "Actum Feria 6ta post Festum S. Annae proxima Anno 1714to.\n"
            "Między Niewierną Marianną Aktorką a pozwanym Stanisławem Kaczanowskim\n"
            "ratione długu zabranych od Niewiernej Aktorki datur dilatio ad Feriam 2dam\n"
            "proxime venturam aby strony obiedwie świadków stawiły.\n"
            "Actum Feria 6ta post Festum S. Petri in Vinculis prox. 1714to.\n"
            "Videnda Manifestationis Generosi Michaelis Dębowski et Laboriosum Joan-\n"
            "nis Szymański contra Infidelem Ickum Moszkowic ratione długu zł. 40 na storenniat [?]\n"
            "że Żyd przed sądem prosił o przyjęcie iakom ten dług zł. 40 winien był Jana Szy-\n"
            "mańskiego Obywatela który [...] słusznie przyjęcia y zapłacenia długu Żyd nie stanął\n"
            "według Dekretu iakoby powinien a [...] do kosztów przyprowadza iako szerzej [...]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "fol. 9r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Marianna Orzikowa (uczciwa, protestująca); "
            "Stanisław Gębski (uczciwy, pozwany); "
            "Adam Potokowicz (sławetny, wójt kraśnicki); "
            "Józef Wilk (szynkarz, poszkodowany); "
            "Józef Dobrowolski (deputowany); "
            "Mateusz Stolarski (burmistrz); "
            "Kazimierz Boguta (ławnik); "
            "Franciszek Dębowski (ławnik); "
            "Wojciech Kazimierczak (wzmiankowany); "
            "Michał Piotrowczyk (wzmiankowany); "
            "Jan Łukowski (szlachetny, sługa Jmci Pana Starosty); "
            "Jan Pisarz (sławetny); "
            "Jan Żmiendza (sławetny, burmistrz)"
        ),
        "kategoria": "Protestacje / Oględziny ran i ciała / Zajście w mieście",
        "opis_sprawy": "Cztery wpisy z 1714 r.: (1) protestacja Marianny Orzikowej przeciwko Stanisławowi Gębskiemu o pobicie; (2) w sobotę po Wniebowzięciu NMP 1714 r. na żądanie wójta Adama Potokowicza oględziny ran szynkarza Józefa Wilka dokonane przez burmistrza Mateusza Stolarskiego i ławników Kazimierza Bogutę oraz Franciszka Dębowskiego; (3) tego samego dnia oględziny zabitego Żyda na drodze za figurą murowaną w kierunku Stróży (15 gr na pogrzeb); (4) przed św. Marcinem 1714 r. relacja z zajścia z udziałem szlachetnego Jana Łukowskiego sługi starościńskiego przeciwko Żydom i mieszczanom w obecności burmistrza Jana Żmiendzy.",
        "kwoty_i_podatki": "15 gr (na pogrzeb zabitego Żyda)",
        "transkrypcja": (
            "Actum Coram Offo Advocatiali Crasnicensi Feria 6ta post Festum As-\n"
            "sumptionis B.V. Mariae proxima Anno 1714.\n"
            "Videnda protestationis H. Mariannae Orzikowa contra H. Stanislaum\n"
            "Gębski ratione pobicia protestanta in cuius verificationis pokazała ra-\n"
            "ny głowa potłuczona pokrwawiona na głowie bardzo boleśnie.\n"
            "Actum Coram Officio Advocatiali Crasnicensi die Sabbatho post\n"
            "Festum Assumptionis B.V. Mariae prox. 1714.\n"
            "Na żądanie Sławetnego Adama Potokowicza Wójta Kraśnickiego na offe-\n"
            "rowaną Józefa Wilka szynkarza królewskiego deputowani byli na oględziny\n"
            "Urzędnicy Sławetni J.D. Jan Dobrowolski, Mateusz Stolarski Burmistrz,\n"
            "Kazimierz Boguta, Franciszek Dębowski Ławnicy Kraśniccy którzy\n"
            "przyszedłszy na miejsce oględzin ran widzieli: Naprzód Ociec na swoje oczy widział [...]\n"
            "zraniony bardzo [...] z nabiegiem chore oczy [...] na sianie z [...]\n"
            "w [...] ręce [...] potłuczony [...] przed [...]\n"
            "kazał położyć [...] iedno poparzone na drugiej po temu [...] poparzone\n"
            "Baniaczowi [...] poddanemu [...] Bojarowskiego.\n"
            "Sub Eodem Actu\n"
            "Item na drodze za Figurą murowaną ciągnącej się do Stróży Panowie Widzieli\n"
            "Żyda samego leżącego na wozie na powroście pobitego i potłuczonego y którego\n"
            "na miejsce wzięli Żydzi na pogrzeb 15 gr odłożyli [...] ku [...]\n"
            "do tegoż [...] wdowę [...] Kazimierzowi, Michałowi Piotrowczykom\n"
            "Michałowi Piotrowczykowi z oświadczeniem.\n"
            "Actum Feria Quinta ante Festum S. Martini proxima 1714.\n"
            "Na affektacyą Szlachetnego Jana Łukowskiego sługi Jmci Pana Staro-\n"
            "sty tutejszego do Ksiąg niniejszych zeznanie daje iż Pan Pisarz za-\n"
            "brał z Michałem [...] z rozkazania swego niemi pożyczał [...] z\n"
            "kilka posiedzeńskiego popychu czyli Concordat Żydowski lege praesens\n"
            "przeciw [...] Żydowskiemi, w czym Pan Łukowski odpowiadał\n"
            "że nie ma z [...] sprawą z Panem Pisarzem [...] przyprowadził Sła-\n"
            "wetnego Pana Jana Żmiendzę Burmistrza i powiedział iż byli tam\n"
            "[...] ale i [...] Burmistrz powiedział [...] na [...] iak\n"
            "[...] przed pomienionego Żydowskiego y przykazał aby nie odstępował\n"
            "Żydowskiego [...] opowiadając [...] że Łukowski [...] aby\n"
            "[...] y nie [...] w mieście [...] przed [...]\n"
            "[...] że był [...] z Łukowskim [...]\n"
            "zapewnił [...] co [...] co [...] Kraśnickich [...] 27 [...]\n"
            "w r. 1714."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "fol. 9v",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Katarzyna Dąbrowska (uczciwa, protestująca); "
            "Maciej Tkaczyk (uczciwy, pozwany); "
            "Sebastian Małek (uczciwy, protestujący); "
            "Icko (niewierny, pozwany); "
            "Jan Skawiński (uczciwy, aktor); "
            "Marcin Słota (uczciwy, pozwany); "
            "Ejzyk Śmigła (niewierny, aktor); "
            "Jan Dragań (uczciwy, pozwany); "
            "Kasia Eliaszowiczowa (niewierna, aktorka); "
            "Józef Ząbek (uczciwy, pozwany); "
            "Marcin Kempa (uczciwy, pozwany); "
            "Marianna Moszkowiczowa (niewierna, aktorka); "
            "Jan Kłopotek (uczciwy, pozwany); "
            "Wojciech Kłopotek (nieboszczyk); "
            "Marcin Piecha (uczciwy, manifestujący); "
            "Jan Grymuza (uczciwy, pozwany i aktor); "
            "Marcin Słupczyk (uczciwy, pozwany)"
        ),
        "kategoria": "Protestacje / Kontumacje / Sprawy o długi",
        "opis_sprawy": "Siedem krótkich wpisów sądowych z października 1714 r.: (1) protestacja Katarzyny Dąbrowskiej przeciwko Maciejowi Tkaczykowi o pobicie (rany na głowie i lewej ręce); (2) protestacja Sebastiana Małka przeciwko Żydowi Ickowi o pobicie; (3) sprawa Jana Skawińskiego przeciwko Marcinowi Słocie o 16 zł; (4) kara kontumacji 2 grzywien na Jana Dragania z powództwa Ejzyka Śmigły; (5) kara kontumacji 2 grzywien na Józefa Ząbka i Marcina Kempę z powództwa Kasi Eliaszowiczowej; (6) sprawa Marianny Moszkowiczowej przeciwko Janowi Kłopotkowi o dług 11 zł 6 gr na pogrzeb Wojciecha Kłopotka i 6 zł na pospólstwo; (7) manifestacja Marcina Piechy przeciwko Janowi Grymuzie oraz pozew Jana Grymuzy przeciwko Marcinowi Słupczykowi.",
        "kwoty_i_podatki": "16 zł (dług M. Słoty); 2 grzywny (kara J. Dragania); 2 grzywny (kara J. Ząbka i M. Kempy); 11 zł 6 gr + 6 zł (dług J. Kłopotka)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Crasnicensi Feria 2da post Fe-\n"
            "stum S. Francisci Confessoris proxima Anno 1714.\n"
            "Videnda protestationis H. Catharinae Dąbrowska contra H. Mathiam\n"
            "Tkaczyk ratione pobicia protestantis in cuius verificatione pokazała rany\n"
            "naprzód pokłute palce na prawej ręce, na grzbiecie ręki podniesione\n"
            "na [...] z draśnięciem [...] pod lewą ręką, [...] nad łokciem na prawej\n"
            "ręce [...] nad lewą ręką na barku, [...] sini [...] na lewej\n"
            "ręce [...] na łopatce rany krwawe [...] na lewej ręce nad łok-\n"
            "ciem na [...] z boku sini [...] w krzyżach [...] rany na lewej stronie [...]\n"
            "y na karku [...] na plecach co się zapisało.\n"
            "Sub Eodem Actu\n"
            "Videnda protestationis H. Sebastiani Małek contra Infidelem Ickum [...]\n"
            "który ratione [...] pobicia protestanta [...] iż miał\n"
            "zabić [...] pobił [...] do krwi [...] sinych [...] bez [...]\n"
            "razów [...] co iest zapisano.\n"
            "Actum Feria 6ta post Festum S. Francisci prox. 1714 Ao.\n"
            "W sprawie Między Uczciwym Janem Skawińskim Aktorem a pozwanym Uczciwym Marcinem Słotą\n"
            "ratione długu zł. 16 które dał do schowania [...] pozwanemu który przy-\n"
            "znał że ma te pieniądze y dać obiecał [...] Sąd niniejszy\n"
            "zważywszy nakazuje aby Aktor z żoną przysiągł a pozwany oddał\n"
            "w tydzień pod [...] na dzień zł. 16. in instanti.\n"
            "Sub Eodem\n"
            "Na instancyą Niewiernego Eyka Śmigły Uczciwy Jan Dragań Contumax in cuius contuma-\n"
            "ciam decernitur poena duo Marcarum Parti et Judicio.\n"
            "Actum Feria 4ta ante Festum S. Lucae Evangelistae proxima 1714to.\n"
            "Na instancyą Niewiernej Kasi Eliaszowiczowej Uczciwi Józef Ząbek y Marcin Kem-\n"
            "pa Contumaces in cuius Contumaciam decernitur poena duo Marcarum parti et Ju-\n"
            "dicio per medium.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewierną Marianną Moszkowiczową Aktorką a pozwanym Uczciwym\n"
            "Janem Kłopotkiem ratione długu zł. 11 gr 6 na pogrzeb nieboszczyka Wojciecha Kło-\n"
            "potka y zł. 6 na pospólstwo zaciągnionych zł. 6. Sąd niniejszy sprawę mię-\n"
            "dzy stronami wysłuchawszy nakazuje aby pozwany dług zł. 11 gr 6 na\n"
            "dzień przyszły oddał pod przymusem [...] do wójta.\n"
            "Actum Coram Offo Advocatiali Crasnicensi Feria 2da post Festum S. Lucae Evange-\n"
            "listae 1714.\n"
            "Videnda Manifestationis H. Martini Piecha contra H. Joannem Grymuza\n"
            "ratione [...] porwania manifestanta do domu swego nieprawdziwego\n"
            "y do turm [...] przyprowadzenia z [...] manifestuje się że\n"
            "nieprawdziwie o kradzież obwiniony [...]\n"
            "Sub Eodem Actu\n"
            "Na instancyą Uczciwego Jana Grymuzy Aktora Uczciwy Marcin Słupczyk poz-\n"
            "wany"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "fol. 10r",
        "data_rok": "1714",
        "osoby_i_podmioty": (
            "Jan Grymuza (uczciwy, aktor); "
            "Marcin Słupczyk (uczciwy, pozwany i świadek 2); "
            "Jadwiga Dębkówna (uczciwa, wdowa, aktorka); "
            "Sebastian Szymańczyk (uczciwy, pozwany); "
            "Katarzyna Dąbrowska (uczciwa, wdowa, aktorka); "
            "Maciej Tkaczyk (uczciwy, pozwany); "
            "Jakub Siedlak (uczciwy, świadek 1); "
            "Wawrzyniec Tkaczyk (uczciwy, świadek 2); "
            "Bartłomiej Zdebik (uczciwy, świadek 1); "
            "Marcin Piecha (uczciwy, oskarżony)"
        ),
        "kategoria": "Kontumacje / Zeznania świadków o pobiciu i kradzieży żyta",
        "opis_sprawy": "Dokończenie kontumacji Marcina Słupczyka (3 grzywny kary) oraz kontumacja Sebastiana Szymańczyka z powództwa wdowy Jadwigi Dębkówny (2 grzywny kary). Następnie zeznania dwóch świadków (Jakub Siedlak i Wawrzyniec Tkaczyk) w sprawie pobicia Katarzyny Dąbrowskiej przez Macieja Tkaczyka, a poniżej zeznania świadków (Bartłomiej Zdebik i Marcin Słupczyk) w sprawie Jana Grymuzy przeciwko Marcinowi Piechowi o kradzież żyta z komory po powrocie z Janowa.",
        "kwoty_i_podatki": "3 grzywny (kara M. Słupczyka); 2 grzywny (kara S. Szymańczyka)",
        "transkrypcja": (
            "wany Contumax in cuius Contumaciam decernitur poena 3 Marcarum par-\n"
            "ti et Judicio per medium gdy nie stanął na pozew przez sługę miejskiego po-\n"
            "winien na termin.\n"
            "Sub Eodem Actu\n"
            "Na instancyą Uczciwej Jadwigi Dębkówny Wdowy Uczciwy Sebastian Szymańczyk Contumax\n"
            "in cuius Contumaciam decernitur poena duo Marcarum parti et Judicio [...]\n"
            "pozwany przez sługę miejskiego [...] nie stanął.\n"
            "Sub Eodem Actu\n"
            "Testimonium exparte H. Catharinae Dąbrowska Viduae contra H. Mathiam Tkaczyk.\n"
            "1mus Testis: Honestus Jacobus Siedlak recognovit widziałem kiedy Maciej Tkaczyk [...]\n"
            "bił [...] pobiegł do Dąbrowskiej porwawszy [...]\n"
            "w [...] głowę [...] kijem zbił Dąbrowską [...] y\n"
            "[...] bił [...] Dąbrowską [...] w ręce [...]\n"
            "2dus Testis: H. Laurentius Tkaczyk recognovit przyprowadził [...]\n"
            "na Macieja [...] bił [...] nie odpowiedział [...]\n"
            "pobiegł do izby [...] Dąbrowskiej dał [...] y pobił ją [...]\n"
            "w [...] do Dąbrowskiej [...] iak [...] nie\n"
            "mogłem do niego [...] tylko bił [...]\n"
            "Sub Eodem Actu\n"
            "Testimonium exparte H. Joanni Grymuza contra H. Martinum Piecha\n"
            "1mus Testis: Uczciwy Bartłomiej Zdebik zeznał Sub Juramento recognovit\n"
            "iż byliśmy na Jarmarku w Janowie nazad powracając Marcin Piecha\n"
            "[...] przedemną [...] tylko złości [...] komorę [...]\n"
            "gnał do Zamościa [...] do niego poszedł y u nas z komory [...] przed [...]\n"
            "do niego poszedł u nas [...] z komory [...] słyszałem\n"
            "że Grymuzie zginęło żyto [...] tam to żyto widział pod [...]\n"
            "kiedy oni przyjechali [...] podnieśli go z ziemi y [...]\n"
            "na furę spuścił [...] zeszliśmy się razem po tym [...]\n"
            "2dus Testis: Uczciwy Marcin Słupczyk Sub Juramento recognovit iż na ten czas\n"
            "szedłem [...] na przedmieście [...] widziałem kiedy Piecha z Mar-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "fol. 10v",
        "data_rok": "1714 / 1715",
        "osoby_i_podmioty": (
            "Marcin Słupczyk (świadek); "
            "Marcin Piecha (uczciwy, pozwany); "
            "Jan Grymuza (uczciwy, aktor); "
            "Wojciech Kłopotek (uczciwy, świadek); "
            "Matyjasz Kowacki (uczciwy, sprzedający); "
            "Jan Żmiendza (sławetny, burmistrz kraśnicki, sąsiad); "
            "Bartłomiej Kociński (uczciwy, sąsiad); "
            "Jan Brodowicz (uczciwy, nabywca)"
        ),
        "kategoria": "Zeznania świadków / Wyrok o kradzież żyta / Sprzedaż roli",
        "opis_sprawy": "Dokończenie zeznań Marcina Słupczyka, zeznanie Wojciecha Kłopotka w sprawie Marcina Piechy (wożenie żyta ze Stróży), a następnie wyrok w sprawie Jana Grymuzy przeciwko Marcinowi Piechowi o skradzione żyto ozime (nakaz przysięgi dla pozwanego i synów). Poniżej wpis z środy po Oczyszczeniu NMP 1715 r.: Matyjasz Kowacki sprzedaje w domu burmistrza Jana Żmiendzy część swojej roli Piaskowej (między miedzami Jana Żmiendzy i Bartłomieja Kocińskiego) Janowi Brodowiczowi (dokończenie na fol. 11r).",
        "kwoty_i_podatki": "18 korcy żyta ozimego (przedmiot sporu o kradzież); podatki (z roli Piaskowej)",
        "transkrypcja": (
            "cinem brali żyto [...] gdzie było żyto\n"
            "tam się podniósł y ciągnął [...] żyta snopek y [...] złączył\n"
            "spuścił snopek żyta na ziemię y wziął snopek [...] poszedł do Matki\n"
            "której powiedziano [...] żyto [...] Marcin Piecha [...] do mnie [...]\n"
            "powiedziałem że nie było tam tego [...] to żyto było.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Janem Grymuzą Aktorem a pozwanym Uczciwym Marci-\n"
            "nem Piechą [...] datur dilatio ad Feriam 2dam proxime\n"
            "venturam aby pozwany stawił świadków na niedzielę iak miał [...] przy [...]\n"
            "Actum Feria 2da post Festum S. Lucae Evangelistae\n"
            "Testimonium ex parte H. Martini Piecha\n"
            "Uczciwy Wojciech Kłopotek Sub Juramento recognovit iżem przywiezłem\n"
            "żyta [...] w tym czasie [...] było żyto dwie [...] z Stróży\n"
            "żyto na pospólstwo [...] w ten czas przewieźliśmy żyta z Stróży do [...]\n"
            "położyliśmy na [...] tego nie wiem gdzie to żyto podziali bo nie byłem przy [...]\n"
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Janem Grymuzą Aktorem a pozwanym Uc-\n"
            "zciwym Marcinem Piechą ratione zginionego żyta ozimego korcy 18 [...]\n"
            "Sąd niniejszy sprawę między stronami przesłuchawszy przy Stróży [...]\n"
            "nakazuje aby pozwany z synami swymi przysiągł w tak [...] iż\n"
            "żyta kradzionego nie brali ani wiedzą o tym kto [...]\n"
            "do stodoły [...] przysiąc ma [...] Dekret i strony [...]\n"
            "kontentowały się.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 4ta post\n"
            "Festum Purificationis B.V. Mariae proxima 1715 Anno.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Uczciwy\n"
            "Matyjasz Kowacki zdrowy będąc na ciele y umyśle lubo chory na ciele nie przymu-\n"
            "szony ani żadnym błędem uwiedziony ale iawnie iasnie dobrowolnie zeznał y wy-\n"
            "rzekliwemi słowy wyznał w domu Sławetnego Jana Żmiendzy iż on część roli swoiej\n"
            "własnej wydzielonej w dziedzinie antiquitus nazwanej Piaskowa leżąca między mie-\n"
            "dzami z jednej strony Sławetnego Jana Żmiendzy Burmistrza Kraśnickiego\n"
            "z drugiej Uczciwego Bartłomieja Kocińskiego podgraniczający się od Gościńca\n"
            "Sandomierskiego skłoniwszy się do ścieżki poprzecznej leżącej do [...]\n"
            "Uczciwego Jana Brodowicza [...] przedał na pilną potrzebę podatki iak kró-\n"
            "lewskie [dokończenie na fol. 11r]"
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(records) == 25, f"Oczekiwano 25 rekordow, jest {len(records)}"

with open("main_data_j29_part1.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j29_part1.json (25 rekordow, skany #1-#25).")
