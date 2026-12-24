#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 Jednostki 29 (skany 151-175 z 318, fol. 73v-85v, lata 1731-1734, 1741).
Łączy rekordy Partii 1-6 (#1-#150) z Partią 7 (#151-#175) i zapisuje 175 rekordów do main_data_j29_part7.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part6.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 150, f"Oczekiwano 150 rekordow z Partii 1-6, jest {len(prev_records)}"

part7_records = [
    {
        "nr_skanu": "151",
        "pagina": "fol. 73v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Leybus Ayzykowicz (niewierny, z fol. 73r); "
            "Oszyja Moszkowic (niewierny, szwagier Leybusia, z fol. 73r); "
            "Ayzyk Herszkowic (nieboszczyk, ojciec Leybusia); "
            "Pinkwas Dawidowicz (niewierny, sąsiad sklepu)"
        ),
        "kategoria": "Dokończenie działu spalonego domostwa przy Bramie Lubelskiej",
        "opis_sprawy": "Szczegółowy podział zabudowań i placu przy Bramie Lubelskiej między Leybusem Ayzykowiczem a szwagrem Oszyją Moszkowicem: Leybus otrzymuje izbę wielką tylną z sienią, kuchnię murowaną na górze, dwa sklepy podziemne oraz plac do budowania browaru; Oszyja otrzymuje trzy nisze podziemne w tejże piwnicy, dwa sklepy górne z kramniczką i jatką drewnianą naprzeciw sklepu Ayzyka i Pinkwasa Dawidowicza oraz izbę z komorą i kuchenką przy wrotach tylnych.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "y Leybusiem Ayzykowicem a szwagrem Oszyją żeby\n"
            "się żadna strona do niczego więcej nie interesowała tylko\n"
            "do tego jako między sobą zapisy mają obwarowane. Na-\n"
            "przód Leybusiowi należy się Izba Wielka tylnia z sienią do\n"
            "gościa kuchnia murowana na górze nad izbą do połowy\n"
            "sieni wolno jemu będzie co chcieć chować. Temuż Leybu-\n"
            "siowi w piwnicy należą się dwa sklepy podziemne górniej-\n"
            "sze a co zaś są trzy nisze podziemne w tejże piwnicy\n"
            "te zaś wszystkie należą Oszyi Moszkowicowi. Teraz sobie obie-\n"
            "dwie strony obwarowały między sobą aby się Leybus Ay-\n"
            "zykowicz nie ważył do tych dwóch sklepów kupca albo\n"
            "kogo innego z winem przyjmować. Teraz Leybus ma\n"
            "plac wolny do budowania browaru a co zaś zostanie\n"
            "placu od browaru aby wolno było obiema tak Oszyi\n"
            "jako Leybusiowi na tymże pustym kawałku placu co\n"
            "chcieć trzymać y składać lub drwa lub chlewek ja-\n"
            "ki dla bydła postawić tylko aby okien nie zaciemniać dla\n"
            "widoku w izbie. Do Oszyi zaś należy naprzód skle-\n"
            "pów dwa górnych przy których sklepach kramniczka\n"
            "mała drewniana na przodzie wedle sklepu Ayzykowego\n"
            "zięcia Pinkwasa Dawidowicza tamże ex opposite na przo-\n"
            "dzie kramnica izba z komorą y kuchenką drewnianą\n"
            "przy tejże izbie w sieni. Temuż Oszyi Moszkowicowi przyna-\n"
            "leży się izba przy wrotach tylnych od Bramy Lubelskiej\n"
            "z komorą w sieni y kuchenką. Co się zaś tycze repara-\n"
            "cyi około tego domostwa aby każdy tak na wierzchu\n"
            "jak na dole reparować powinien będzie nad swoim"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "152",
        "pagina": "fol. 74r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Leybus Ayzykowicz (niewierny, z fol. 73v); "
            "Oszyja Moszkowic (niewierny, z fol. 73v); "
            "Grzymałowscy (nieboszczyki, poprzedni właściciele); "
            "Andrzej Grzymałowski (uczciwy, mieszczanin janowski, syn)"
        ),
        "kategoria": "Dokończenie działu i komplanacja z Andrzejem Grzymałowskim",
        "opis_sprawy": "Dokończenie działu z fol. 73v (wspólna naprawa dachu i ochrona Oszyi w razie postoju chorągwi); wzmianka o pozwie syna nieboszczyków Grzymałowskich, Andrzeja Grzymałowskiego mieszczanina janowskiego, przed Trybunał Zamojski przeciwko Leybusiowi i Oszyi oraz zawartej tam komplanacji i kwitacji w aktach zamojskich (intromisja na fol. 74v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "budynkiem gdzie co komu należy nad korommi zaś\n"
            "inquantum by jakiej reparacyi na potem potrzeba było\n"
            "tak z przodku jako z tyłu to powinni będą per me-\n"
            "dium reparować. Gdyby zaś pod czas inkursyi a-\n"
            "lbo y podczas pokoju w tymże domie stanęła\n"
            "jaka chorągiew tak sobie wymówili y opisali aby Oszy-\n"
            "ja do tego nie należał y ażeby nie był od Leybusia przykła-\n"
            "dem albo obroków albo siana tylko prosto aby siedział\n"
            "jako iaki komornik na ten czas. Po uczynionych\n"
            "między sobą obiedwie strony zapisach co stronie obie-\n"
            "dwie ziścić y dotrzymać deklarowali co iest opisano.\n"
            "Zaszedł zaś pozew od nieboszczyków Grzymałowskich\n"
            "małżonków a syna ich Ucciwego Andrzeja Grzyma-\n"
            "łowskiego mieszczanina janowskiego który będąc na ten\n"
            "czas małoletnim kiedy rodzice jego toż domostwo\n"
            "przedali przyszedłszy do lat perfecyi wydał pozew\n"
            "na Trybunał Najwyższy Zamojski pomienionym\n"
            "Leybusiowi y Oszyi małżonkom którzy nie wcho-\n"
            "dząc w dalsze prawne terminy y expensa większe tam-\n"
            "że w Zamościu pokomplanowali się y tenże pomieniony\n"
            "Andrzej Grzymałowski ze wszystkich pretensyi kwito-\n"
            "wał która kwitacya iest w Aktach Zamoyskich\n"
            "zapisana y per extractum wydana y ich do wol-\n"
            "nej intromissyi przypuścił dziś czasy wiecznemi\n"
            "dać darować przedać której mocni będą y mają być aby\n"
            "im wolno było jako najlepszy pożytek jaki będą rozu-\n"
            "mieli obrócić na której Urzędownej y realnej Intromissyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "153",
        "pagina": "fol. 74v",
        "data_rok": "1731-1734",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Andrzej Zdybiowicz (sławetny, ławnik); "
            "Jan Morel (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, woźny miejski); "
            "Leta Tobiaszówna (niewierna, wdowa, sprzedająca); "
            "Szapsa Lewkowicz (starozakonny, sąsiad w bóżnicy); "
            "Zięć Boruchowy (starozakonny, sąsiad w bóżnicy); "
            "Boruchowa (wdowa, sąsiadka w bóżnicy); "
            "Berek Felix (niewierny, sąsiad w bóżnicy); "
            "Leybus Wulwowicz (starozakonny, nabywca)"
        ),
        "kategoria": "Dokończenie intromisji / Sprzedaż dwóch ławek w Bóżnicy Kraśnickiej",
        "opis_sprawy": "Dokończenie intromisji z fol. 74r (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Adam Wilczyński, Benedykt Strzałkowski, Szymon Marszałek, ławnicy Andrzej Zdybiowicz i Jan Morel, pisarz Andrzej Sadowski, przez Jana Ślosarczyka woźnego miejskiego); poniżej Feria 6ta ipso Festo Translationis Sancti Stanislai Episcopi et Martiris Roku 1734 — niewierna Leta Tobiaszówna wdowa sprzedaje dwa miejsca alias ławki w Bóżnicy Kraśnickiej (w szkole męskiej i białogłowskiej) starozakonnemu Leybusiowi Wulwowiczowi (dokończenie na fol. 75r).",
        "kwoty_i_podatki": "Brak (summa pewna do rąk odebrana)",
        "transkrypcja": (
            "byli Sławetni Panowie Wawrzyniec Pilaszkiewicz Wójt Kra-\n"
            "śnicki Szymon Frankiewicz Adam Wilczyński Benedykt\n"
            "Strzałkowski Szymon Marszałek Burmistrze Andrzej Zdybiowicz\n"
            "Jan Morel Ławnicy Andrzej Sadowski Pisarz którzy zeszedłszy\n"
            "do pomienionego domu po trzykroć obwoławszy przez Opatrznego\n"
            "Jana Ślosarczyka Woźnego Miejskiego pod Zieloną rózgą\n"
            "oddali. Co iest do Akt Niniejszych zapisano.\n"
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 6ta ipso Festo Translationis\n"
            "Sancti Stanislai Episcopi et Martiris Roku 1734.\n"
            "Przed tenże Urząd Obojny przysięgły Kraśnicki personaliter\n"
            "stanąwszy Niewierna Leta Tobiaszówna wdowa zdro-\n"
            "wa będąc na ciele y umyśle nieprzymuszona ani żadnym\n"
            "błędem uwiedziona jaśnie jawnie dobrowolnie\n"
            "zeznała y wyraźliwemi słowy wyznała iż ona dwa\n"
            "miejsca alias ławki w Bóżnicy Kraśnickiej w mę-\n"
            "skiej y białogłowskiej szkole leżące, w męskiej szko-\n"
            "le wedle starozakonnego Szapsy Lewkowicza z jednej\n"
            "z drugiej strony Zięcia Boruchowego, w białogłowskiej\n"
            "zaś szkole wedle Boruchowej wdowy z jednej strony\n"
            "z drugiej Berka Felixa przedała czasy wiecznemi za sum-\n"
            "mę pewną do rąk swoich odebraną y rzetelnie odli-\n"
            "czoną starozakonnemu Leybusiowi Wulwowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "154",
        "pagina": "fol. 75r",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Leybus Wulwowicz (starozakonny, z fol. 74v); "
            "Dina Peysakówna (żona Leybusia Wulwowicza); "
            "Dawid (zięć Lety Tobiaszówny); "
            "Marchas Abramowicz (zięć Lety Tobiaszówny); "
            "Kopel Zymbłowic [? / Szymblowic] (syn Lety Tobiaszówny)"
        ),
        "kategoria": "Dokończenie sprzedaży ławek w Bóżnicy Kraśnickiej",
        "opis_sprawy": "Dokończenie sprzedaży dwóch ławek w Bóżnicy z fol. 74v na rzecz Leybusia Wulwowicza i jego żony Diny Peysakówny za zgodą zięciów Dawida i Marchasa Abramowicza oraz syna Kopla Zymbłowica [? Szymblowica] według skryptów w księgach żydowskich.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "y Dinie Peysakównie małżonce jego y ich sukcesorom któ-\n"
            "rych miejsc mocni będą zażywać dać przedać darować y\n"
            "na swój pożytek jako najlepszy jaki będą rozumieli\n"
            "obracać bez żadnej przeszkody różnych osób tak po-\n"
            "bliższych jako y odległych jako synowie y zięciowie\n"
            "na to przedanie pozwolili to iest Dawid zięć\n"
            "drugi zięć Marchas Abramowicz y syn Kopel Zymbłowic\n"
            "według ich skryptów w żydowskich księgach zapisanych\n"
            "jako już do tych miejsc nie mają nic gdyż pomienionej\n"
            "przedawczyni te miejsca są od nich w dzieleniu zapisane\n"
            "Co iest do Akt Niniejszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "155",
        "pagina": "fol. 75v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Chaja Juszkówna (niewierna, wdowa, obywatelka kraśnicka, sprzedająca); "
            "Tamchan Moszkowic (niewierny, krawiec, sąsiad); "
            "Marek Szczebrzeski (niewierny, bakałarz, sąsiad); "
            "Rozia Chaimowa (Ruzia Chaimowa, niewierna, wdowa, nabywczyni)"
        ),
        "kategoria": "Rezygnacja domku pod murem z pustym placem",
        "opis_sprawy": "Sub Eodem Actu (1734) — niewierna Chaja Juszkówna wdowa obywatelka kraśnicka sprzedaje swój domek w tyłach pod murem z placem pustym długości 27,5 łokcia (między domkiem krawca Tamchana Moszkowica a Markiem Szczebrzeskim bakałarzem) niewiernej Rozi Chaimowej wdowie (od 25 lat tam mieszkającej) za 130 zł polskich z kosztami (dokończenie na fol. 76r).",
        "kwoty_i_podatki": "130 zł polskich z kosztami (cena domku z placem pod murem)",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Niniejszymi Wójtowskiemi\n"
            "y Ławniczemi przysięgłemi Kraśnickiemi Oblicznie sta-\n"
            "nąwszy Niewierna Chaja Juszkówna Wdowa Obywatelka\n"
            "Kraśnicka zdrowa będąc na Ciele y Umyśle nieprzymuszo-\n"
            "na ani żadnym błędem uwiedziona jaśnie jawnie dobro-\n"
            "wolnie zeznała y wyraźliwemi słowy wyznała iż ona swój\n"
            "domek w tyłach pod murem y z placem pustym którego dom-\n"
            "ku y placu iest łokci długości dwadzieścia y półsiodma na szero-\n"
            "kość zaś jako inne domki zatylne na tejże pierzei mię-\n"
            "dzy domkami z jednej Tamchana Moszkowica krawca z dru-\n"
            "giej strony Marka Szczebrzeskiego bakałarza, niewier-\n"
            "nej Rozi Chaimowej wdowie y jej sukcesorom już od lat dwudziestu\n"
            "pięciu jako zapisy żydowskie świadczą przedała dała\n"
            "darowała y wiecznemi czasy rezygnowała a to za summę\n"
            "złotych polskich y z kosztami sto trzydzieści monety\n"
            "y liczby w Koronie idącej w każdy złoty rachując po gro-\n"
            "szy trzydzieści gotowych y rzetelnie odebranych pieniędzy\n"
            "z których odebranych y rzetelnie odliczonych pieniędzy\n"
            "pomieniona przedawczyni przez tę kupczynię swoją\n"
            "y jej sukcesorów kwituje y wolną czyni wieczne milcze-\n"
            "nie. Pozwalając tejże kupczyni swojej y jej sukcesorom\n"
            "rzetelnej intromissyi y spokojnej possessyi którego dom-\n"
            "ku y placu mocna będzie taż kupczyni y jej sukcesoro-\n"
            "wie zażywać budować się przedać dać darować y na swój\n"
            "pożytek jaki będzie rozumiała najlepszy obracać bez wszelakiej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "156",
        "pagina": "fol. 76r",
        "data_rok": "1734, 1741",
        "osoby_i_podmioty": (
            "Chaja Juszkówna (niewierna, z fol. 75v); "
            "Rozia Chaimowa (Ruzia Chaimowa, niewierna, z fol. 75v); "
            "Haim (niewierny, strona kompromisu); "
            "Noson [? / Mojżesz] (niewierny, strona kompromisu); "
            "I. A. Blumberg (komisarz / zwierzchność zamkowa)"
        ),
        "kategoria": "Dokończenie rezygnacji / Aprobata kompromisu z 1741 r.",
        "opis_sprawy": "Dokończenie rezygnacji Chai Juszkówny dla Rozi Chaimowej z fol. 75v; poniżej oblata aprobaty kompromisu z 21 kwietnia 1741 r. między Haimem a Nosonem Żydami kraśnickimi podpisana przez I. A. Blumberga, zezwalająca wdowie Ruzi Chaimowej na budowę na pustym placu pod murem niedaleko Bramy Lubelskiej bez przeszkody sąsiada (na dole podpis hebrajski).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "przeszkody różnych osób tak pobliższych jako y odległych. Sub-\n"
            "mittuje pomieniona przedawczyni tęż kupczynię swoją y jej\n"
            "sukcessorów od wszelakiej impetycyi prawnej różnych osób\n"
            "że będzie potrzeba zastępować y ewodować według Pra-\n"
            "wa Maydeburskiego. Quae quidem donatio et resignatio ad-\n"
            "missa et confirmata est habens debere vim et robur perpetuae\n"
            "firmitatis in omnibus punctis et clausulis actis praesentibus inserta et solidata.\n"
            "Kopia Kompromissu approbowanego.\n"
            "Ten kompromiss między Haimem y Nosonem Żydami kraśni-\n"
            "ckiemi zawarty y opisany we wszystkich punktach y kondy-\n"
            "cyach Władzą Zwierzchności Zamkowej approbuję tak ażeby\n"
            "Ruzia Chaimowa pozostała wdowa na placu pustym\n"
            "pod murem będącym niedaleko Bramy Lubelskiej jako swo-\n"
            "im własnym budowała się żadnej nie mając przeszkody\n"
            "od swego sąsiada. Datt. w Kraśniku d. 21 Aprilis A° 1741.\n"
            "I. A. Blumberg\n"
            "[podpis hebrajski]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "157",
        "pagina": "fol. 76v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Maciej Ruczyński (sławetny, rajca stary kraśnicki, sprzedający); "
            "Jan Morel (Jan Moryl, sławetny, sąsiad za Bramą Lubelską); "
            "Andrzej Zdybiowicz (sławetny, sąsiad i ławnik); "
            "Matyjasz Latoszewicz (uczciwy, nabywca); "
            "Katarzyna Piechowiczówna (żona Matyjasza Latoszewicza); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz)"
        ),
        "kategoria": "Rezygnacja domku z ogródkiem za Bramą Lubelską",
        "opis_sprawy": "Feria Secunda ante Festum Sanctae Mariae Magdalenae Proxima 1731 — sławetny Maciej Ruczyński rajca stary kraśnicki sprzedaje swój domek z ogródkiem za Bramą Lubelską przy drodze publicznej (między miedzami Jana Moryla i Andrzeja Zdybiowicza) uczciwemu Matyjaszowi Latoszewiczowi i Katarzynie Piechowiczównie małżonkom za 94 zł polskich (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Adam Wilczyński, Benedykt Strzałkowski, Szymon Marszałek, ławnicy Wojciech Tokarz, Jan Morel, pisarz Andrzej Sadowski; intromisja na fol. 77r).",
        "kwoty_i_podatki": "94 zł polskich (cena domku z ogródkiem za Bramą Lubelską)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria Secunda ante\n"
            "Festum Sanctae Mariae Magdalenae\n"
            "Proxima 1731 A°.\n"
            "Przed tymże Urzędem Obojnym przysięgłym Kraśnickim y\n"
            "Aktami Niniejszymi Obojnymi przysięgłemi Kraśnickiemi\n"
            "personaliter stanąwszy Sławetny Maciej Ruczyński Rajca\n"
            "stary Kraśnicki zdrowy będąc na ciele y umyśle nieprzymu-\n"
            "szony ani żadnym błędem uwiedziony ale jaśnie jawnie\n"
            "y dobrowolnie zeznał y wyraźliwemi słowy wyznał iż on Do-\n"
            "mek z Ogródkiem swój własny nikomu nie zawiedziony ani ża-\n"
            "dnym długiem onerowany leżący za Bramą Lubelską przy\n"
            "drodze publicznej wedle miedzy Sław. Jana Moryla z jednej\n"
            "strony z drugiej strony Sławetnego Andrzeja Zdybiowicza tenże pomie-\n"
            "niony Maciej Ruczyński przedał Ucciwemu Matyjaszowi Latoszewiczowi\n"
            "y Katarzynie Piechowiczównie małżonkom y ich sukcessorom za summę zło-\n"
            "tych Polskich Dziewięćdziesiąt y cztery monety y liczby w Koronie idącej\n"
            "w każdy złoty rachując po gr N° 30 gotowych y rzetelnie odliczonych\n"
            "y odebranych pieniędzy nic sobie prawa ani własności ani swoim sukcesso-\n"
            "rom nie zostawując ale na kupców swoich y ich sukcessorów wlewa\n"
            "który to pomieniony przedawca kupców swoich y ich sukcessorów z ode-\n"
            "branych pieniędzy zupełnie kwituje y wolnych czyni czasy wiecznemi\n"
            "dopuszczając im realnej Urzędownej Intromissyi y spokojnej possessyi w tenże do-\n"
            "mek y z Ogródkiem którym kupcom y ich sukcessorom wolno będzie\n"
            "ten domek y ogródek przedać dać darować y na swój pożytek jaki będą\n"
            "rozumieli jako najlepszy obrócić na której Intromissyi byli Sławetni\n"
            "Panowie Wawrzyniec Pilaszkiewicz Wójt Kraśnicki, Szymon Frankiewicz,\n"
            "Adam Wilczyński, Benedykt Strzałkowski, Szymon Marszałek B.K.\n"
            "Wojciech Tokarz, Jan Morel Ławnicy, Andrzej Sadowski Pisarz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "158",
        "pagina": "fol. 77r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Jan Ślosarczyk (opatrzny, sługa miejski); "
            "Chaja Toruchowa (niewierna, wdowa, aktorka); "
            "Oszyja Moszkowic (niewierny, pozwany)"
        ),
        "kategoria": "Dokończenie intromisji / Dekret komisarski Chaja Toruchowa vs Oszyja Moszkowic",
        "opis_sprawy": "Dokończenie intromisji z fol. 76v przez Jana Ślosarczyka pod zieloną rózgą; poniżej dekret Sądu Komisarskiego Delegatów z 20 listopada 1731 r. między niewierną Chają Toruchową wdową (aktorką) a Oszyją Moszkowicem (pozwanym) w sprawie membranu z 1727 r. na 210 zł, komplanacji żydowskiej na 89 zł i spłaty 29 zł przed Urzędem Wójtowskim (dokończenie na fol. 77v).",
        "kwoty_i_podatki": "210 zł (membran z 1727 r.); 89 zł (komplanacja); 29 zł (wpłata Toruchowej)",
        "transkrypcja": (
            "który to domek z ogródkiem przez Opatrznego Jana Ślosarczyka\n"
            "Sługę Miejskiego według Prawa Maydeburskiego po trzykroć obwo-\n"
            "ławszy pod Zieloną rózgą oddali. Co iest do Akt Niniejszych\n"
            "zapisano.\n"
            "Działo się w Mieście Kraśniku Dnia Dwudziestego Miesiąca\n"
            "Listopada Roku Pańskiego 1731wszego.\n"
            "Między Niewierną Chają Toruchową Wdową Obywatelką Kra-\n"
            "śnicką Aktorką przez siebie personaliter z jednej, a Niewiernym\n"
            "Oszyją Moszkowicem Obywatelem także Kraśnickim pozwanym\n"
            "także personaliter z drugiej strony.\n"
            "Sąd Kommissarski Delegatów niżej wyrażony kontrowersyi stron\n"
            "wyżej wyrażonych wysłuchawszy y pilno zważywszy. Lubo Aktorka\n"
            "Chaja Toruchowa pretensyą sobie wydania Membranu od pozwa-\n"
            "nego Oszyi Moszkowica po wypłaceniu summy pryncypalnej\n"
            "złotych dwóchset dziesięciu, w Roku Tysiącznym Siedmsetnym\n"
            "Dwudziestym Siódmym na siebie pozwanemu danego. Jednak gdy\n"
            "między stronami zaszło pomiarkowanie żydowskie\n"
            "w Roku Tysiącznym Siedmsetnym Trzydziestym blisko przeszłym\n"
            "aby pomieniona Toruchowa summę kapitalną złotych dwieście dzie-\n"
            "sięć z prowizyą rachując od sta po złotych trzy na summę o-\n"
            "śmdziesiąt dziewięć złotych wyprowadziła wraz z summą dwieście dziewięćdzie-\n"
            "siąt złotych przez tychże żydów kraśnickich wynalezioną pomienionemu\n"
            "Oszyi Moszkowicowi zapłaciła. Więc stosując się do komplanacyi mię-\n"
            "dzy stronami zaszłej jako też y submissyi przed Urzędem Wójtowskim\n"
            "y Radzieckim Kraśnickim Feria 2da ante Festum Sancti Mathiae\n"
            "Apostoli Anno praesenti 1731mo przez aktorkę Oszyiowi pozwanemu\n"
            "danej. Ponieważ zaś Toruchowa summy pryncypalnej złotych dwieście\n"
            "dziesięć zapłaciła jako sądowi Oszyiowi to przyznał. Sąd ni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "159",
        "pagina": "fol. 77v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Chaja Toruchowa (niewierna, z fol. 77r); "
            "Oszyja Moszkowic (niewierny, z fol. 77r); "
            "Samuel Wierzbowski (komisarz i ekonom generalny)"
        ),
        "kategoria": "Dokończenie dekretu komisarskiego / Rozliczenie pogłównego (taryfa 1676)",
        "opis_sprawy": "Dokończenie dekretu dla Chai Toruchowej i Oszyi Moszkowica (nakaz zapłaty 97 zł 20 gr na 15 sierpnia 1732 r. i zwrotu oryginalnego membranu pod vadium 300 grzywien); poniżej niezwykle ważny dekret komisarza Samuela Wierzbowskiego w sprawie podatku pogłównego na taryfę 1676 r. (511 zł 4 gr 12 den. z Kraśnika, wykazujący 201 katolików i 126 Żydów w mieście i na przedmieściach, z nakazem płacenia przez Synagogę per medium oraz udziału w naprawie dróg i mostów na stawach i młynach; dokończenie na fol. 78r).",
        "kwoty_i_podatki": "97 zł 20 gr (reszta spłaty Toruchowej); 300 grzywien (vadium); 511 zł 4 gr 12 den. (pogłówne wg taryfy 1676); 201 katolików vs 126 Żydów",
        "transkrypcja": (
            "nieyszy nakazuje aby Toruchowa Aktorka Oszyiowi Pozwanemu\n"
            "ostatnią złotych dziewięćdziesiąt siedm y groszy dwadzieścia na dzień\n"
            "piętnaście sierpnia w Roku Da Pan Bóg przyszłym Tysiącznym Siedm-\n"
            "setnym Trzydziestym Drugim przed księgami miejskimi kraśnickimi\n"
            "zupełnie zapłaciła, na którym terminie pozwany Oszyja Membran ory-\n"
            "ginalny pomienionej aktorze oddać y kwitować z kontentacyi powinien będzie.\n"
            "A strona potrzebująca winy żadnej nie ma pod karą\n"
            "grzywien trzysta przed tymże sądem trybunału Zamojskiego ex quo\n"
            "parte contraveniente przy uczynieniu manifestacyi szukana będzie.\n"
            "W intencji zaś mającej łaskę Pana Jana Zamoyskiego...\n"
            "Resolując Płacenie Podatku Pogłównego na Taryffę Koronną\n"
            "Anni 1676ti postanowionego z Miasta Kraśnika tak od Chrześci-\n"
            "jan jako y Żydów summy pięćset jedenaście złotych groszy cztery\n"
            "y denarów dwanaście należącego. Miarkując z regestrów podanych\n"
            "tak osób katolickich jako y żydowskich. Lubo się Gospodarów ka-\n"
            "tolików w Mieście y po Przedmieściach teraz znajduje dwieście jeden osób\n"
            "a Żydów osób sto dwadzieścia sześć, jednak uważając iż Żydzi w\n"
            "Kraśniku domy niektóre katolickie posiadli y większemi bawią się\n"
            "handlami. Stosując się przy tym do dawniejszych dekretów, a oso-\n"
            "bliwie in A° 1714mo w poniedziałek przed świętem świętej\n"
            "Małgorzaty Panny y Męczenniczki w księgach zapisanego na podatek\n"
            "pogłówniany summy złotych pięćset jedenaście groszy cztery y dena-\n"
            "rów dwanaście na jedną ratę wynoszącej Synagoga Kraśnicka per\n"
            "medium y na expensa około tego podatku do Chrześcijan przykładać\n"
            "się równie powinna. Co się tycze expensy Katolików na repara-\n"
            "cyą dróg na stawach do grobli y młynów erogowanych do któ-\n"
            "rej expensy Synagoga jak allegat skarb Chrześcijański albo\n"
            "mało albo cale nic nie przykładają się. Ponieważ pospolstwo chrze-\n"
            "ścijańskie mają szarwarki powinne czynić zaczem Chrześcijanie w mieście..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "160",
        "pagina": "fol. 78r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Samuel Wierzbowski (komisarz i ekonom generalny); "
            "Jan Kołtowicz [? / Kochowski] (podpisujący); "
            "Michał Zdzisław Zamoyski (Ordynat Zamoyski, Łowczy Koronny); "
            "Gabryel Maiewski (obywatel kraśnicki); "
            "Herszek Eliaszowic (niewierny, nabywca domu)"
        ),
        "kategoria": "Dokończenie dekretu o pogłówne / Konsens na dom ratuszny i Ratusz",
        "opis_sprawy": "Dokończenie dekretu o pogłówne i szarwarki z fol. 77v (podpisy Samuela Wierzbowskiego i Jana Kołtowicza [?]); poniżej rozporządzenie z 23 listopada 1731 r.: wobec niedotrzymania przez Synagogę Kraśnicką obietnicy zwrotu sumy Gabryelowi Maiewskiemu za jego dom w Rynku (sprzedawany Herszkowi Eliaszowicowi), Ordynat Michał Zdzisław Zamoyski nadał Herszkowi Eliaszowicowi domostwo ratuszne, a dom Gabryela Maiewskiego w Rynku przeznaczono pospólstwu chrześcijańskiemu na Ratusz (z opłatą 50 zł od Synagogi na poprawę Ratusza).",
        "kwoty_i_podatki": "50 zł polskich (opłata Synagogi na poprawę Ratusza)",
        "transkrypcja": (
            "y po przedmieściach rezydujący sami drogi reparować y groble\n"
            "oddać powinni. Kamienie zaś do młynów gdy Chrześcijanie zwozić\n"
            "będą, Synagoga Kraśnicka ten szarwark do młyna redu-\n"
            "cyi y spustu gdy z młynów dwie wygody mają osobliwym\n"
            "dniem na równi po Chrześcijańskim wystawiwszy ludzi trzydziestu\n"
            "sub poena nieuchronnej niepłacy złotych czterech z woli Pańskiej od-\n"
            "bywać powinna. Samuel Wierzbowski mp.\n"
            "Jan Kołtowicz [?]\n"
            "W Mieście Kraśniku d. 23 9bris Anno 1731.\n"
            "Ponieważ po pierwszym konsensie od Jaśnie Wielmożnego Imci Pana\n"
            "Michała Zdzisława w Zamościu Ordynata Zamoyskiego Łowczego\n"
            "Koronnego Miasta Kraśnika Pana Dziedzicznego, Panu Gabryelowi\n"
            "Maiewskiemu do sprzedania domu swojego Niewiernemu Herszko-\n"
            "wi Eliaszowicowi danym, Synagoga Kraśnicka deklarowała się\n"
            "pomienionemu Herszkowi Eliaszowicowi summę na kupno domu\n"
            "tegoż od Maiewskiego umówioną wrócić y zapłacić z tą przestro-\n"
            "gą aby w tym domu katolika konserwowali która to zapłata\n"
            "tego domu przez Synagogę Kraśnicką mimo że była in moram milita-\n"
            "ną. Niektórych starszych Żydów przeciwko Herszkowi Eliaszowicowi.\n"
            "Teraz zaś gdy Jaśnie Wielmożny Imć Dobrodziej dał temuż Herszkowi\n"
            "Eliaszowicowi konsens na domostwo Ratuszne ile nieżadnym w\n"
            "użycie w Kraśniku zostające a domostwo Pana Gabryela\n"
            "Maiewskiego w Rynku będące y do Ratusza przystojniejsze\n"
            "y okazalsze tymże konsensem swoim dnia 22 miesiąca listo-\n"
            "pada roku niniejszego 1731wszego spisanym pospolstwu chrze-\n"
            "ścijańskiemu Miasta Kraśnika wiecznemi czasy applicował.\n"
            "Na poprawę tego domu na Ratusz vigore consensus deklaro-\n"
            "wanego Synagoga Kraśnicka złotych pięćdziesiąt Radnym\n"
            "Kraśnickim ex nunc wyliczyć oddać powinna. Co się w woli Pa-\n"
            "ńskiej deklaruje. Samuel Wierzbowski mp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "161",
        "pagina": "fol. 78v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Jakub Zysko (sławetny, przedmieszczanin kraśnicki, testator); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Agnieszka Troyczakówna (żona Jakuba Zyski); "
            "Stanisław Zysko (nieboszczyk, brat Jakuba); "
            "Katarzyna (siostra Jakuba Zyski)"
        ),
        "kategoria": "Testament sławetnego Jakuba Zyski",
        "opis_sprawy": "Testament i dyspozycja sławetnego Jakuba Zyski przedmieszczanina kraśnickiego z 20 lutego 1731 r. (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Benedykt Strzałkowski i Szymon Marszałek, pisarz Andrzej Sadowski): żonie Agnieszce zapisuje ćwierć roli, domostwo i stodołę dożywotnie oraz statki domowe i rolne i dobytek; wzmacnia zakaz ingerencji krewnych (siostry Katarzyny i siostrzenic wywianowanych), natomiast drugą ćwierć roli po nieboszczyku bracie Stanisławie i siostrze Katarzynie przeznacza na sprzedaż (dokończenie na fol. 79r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Testament y dyspozycya Sławetnego Jakuba Zyska Przedmie-\n"
            "szczanina Kraśn. Dnia 20 Lutego 1731 Roku.\n"
            "Na Affektacyą pomienionego Zyska kondescendowali Sławetni\n"
            "Panowie Wawrzyniec Pilaszkiewicz Wójt Kraśnicki Bene-\n"
            "dykt Strzałkowski Szymon Marszałek Burmistrze Andrzej\n"
            "Sadowski Pisarz przy których y sąsiadach niżej wyrażo-\n"
            "nych takową dyspozycyą uczynił. Naprzód podziękowawszy Panu\n"
            "Bogu za łaski y dobrodziejstwa Jego na mnie chorym wy-\n"
            "lane duszę moją grzeszną oddaję w ręce Boskie, ciało zaś\n"
            "jako z ziemie oddaję ziemi. Żonie zaś mojej ćwierć roli\n"
            "siedzianej domostwo stodołę y inne pobudynki odkazuję aby\n"
            "jej nikt z sukcessorów po mojej śmierci do zgonu życia jej\n"
            "w niwczym nie przeszkadzał ani odbierać nie ważył się gdyż\n"
            "ta ćwierć roli iest prawdziwa moja naturalnym sposobem po ro-\n"
            "dzicach moich spadła y cokolwiek rzeczy może być tak ru-\n"
            "chomych jako y nieruchomych aby się żaden z krewnych mo-\n"
            "ich po śmierci mej nie ważył się odbierać ani jakich tato\n"
            "tom czynić. Statki zaś tak domowe jako rolne aby żona miała\n"
            "w swej dyspozycyi tudzież y dobytek jakokolwiek krowy ko-\n"
            "ni parę to aby żonie było gdyż my się tego wszystkiego po\n"
            "kilka razy z sobą dorabiali. Siostrze siostrzenicom którym zado-\n"
            "syć uczyniłem według mojej możności wywianowałem y to aby to\n"
            "nikt w niwczym nie przeszkadzał. Drugą zaś ćwierć roli która\n"
            "się została po nieboszczyku Stanisławie bracie moim rodzonym\n"
            "y siostrze Katarzynie tę ćwierć przy pomienionych mężach..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "162",
        "pagina": "fol. 79r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Jakub Zysko (testator, z fol. 78v); "
            "Agnieszka Troyczakówna (żona Jakuba Zyski); "
            "Paweł Rymarz (nieboszczyk, dłużnik); "
            "Lachman Słomowic (niewierny, wierzyciel); "
            "Rochla (niewierna, wierzycielka); "
            "Benedykt Strzałkowski (sławetny, opiekun testamentu); "
            "Szymon Marszałek (sławetny, opiekun testamentu); "
            "Stanisław Kilianek (uczciwy, opiekun testamentu); "
            "Bartosz Bradkowski (uczciwy, opiekun testamentu); "
            "Jan Czelej (uczciwy, opiekun żony); "
            "Mikołaj Biegaj (uczciwy, opiekun żony); "
            "Wojciech Troyczak (brat żony, ojciec wychowanków)"
        ),
        "kategoria": "Dokończenie testamentu Jakuba Zyski",
        "opis_sprawy": "Dokończenie testamentu Jakuba Zyski z 20 lutego 1731 r. (oraz potwierdzenie z 23 listopada): dług na kwaterze Łyskowskiej u nieboszczyka Pawła Rymarza (23 zł) daruje siostrzeńcom; wylicza długi (Lachman Słomowic 7 zł 10 gr, Rochla 20 zł); wyznacza opiekunów (Benedykt Strzałkowski, Szymon Marszałek, Stanisław Kilianek, Bartosz Bradkowski, a dla żony Jan Czelej i Mikołaj Biegaj); trojgu dzieciom po bracie żony Wojciechu Troyczaku (z których dwoje wychował, a trzecie zmarło) zapisuje po śmierci swojej i żony domostwo, stodołę i ćwierć roli pod warunkiem dochowania opieki do śmierci.",
        "kwoty_i_podatki": "23 zł (dług P. Rymarza); 7 zł 10 gr (dług Lachmana Słomowica); 20 zł (dług Rochli)",
        "transkrypcja": (
            "takową z nią dyspozycyą czynię aby na przykład po śmierci mojej\n"
            "chciał ją kto kupić to te pieniądze aby były wszystkie oddane do\n"
            "Kaplicy Najświętszej Panny Marii Różańcowej Kraśnickiej. Jednak\n"
            "aby ta ćwierć poszła w dom krewnych moich. Miałem długu\n"
            "prawdziwego na kwaterze Łyskowskiej u nieboszczyka Pawła Rymarza\n"
            "które mi oddano miały być to iest złto N° 23 teraz ich moim\n"
            "siostrzeńcom y siostrzenicom daruję jednak aby za duszę moją\n"
            "swego czasu dobrze uczynili. Długów żadnych nie winienem okrom\n"
            "Lachmanowi Słomowicowi złotych siedm y gr N° 10. Rochli zaś\n"
            "jestem winien za miód rozlany jeszcze złto N° 20 a karczemnej\n"
            "płacy aby oddała żona po śmierci zaś swojej nie wiedząc czasu obieram\n"
            "sobie za opiekunów Sław. Benedykta Strzałkowskiego, Szymona\n"
            "Marszałka na ten czas B.K. Ucciwych Stanisława Kilianka,\n"
            "Bartosza Bradkowskiego. Item żonie mojej za żywota swego\n"
            "obieram za opiekunów Ucciwych Jana Czeleja, Mikołaja Biegaja.\n"
            "Po uczynieniu tej mojej dyspozycyi przy wyżej wyrażonych mę-\n"
            "żach iż ja wziąwszy dzieci troje po bracie żony mojej Wojcie-\n"
            "chu Troyczaku których z dzieciństwa wychowałem dwóch a trze-\n"
            "cie pomarło którym takową obligacyą my oboje czyniemy że\n"
            "po naszej śmierci mają być sukcessorami tegoż domostwa\n"
            "stodoły y gruntu ćwierci roli ale sobie to warujemy aby też y\n"
            "oni nas nie odstępowali aż póki żyć będziemy na co na extra-\n"
            "kcie tego testamentu y dyspozycyi jako pisać nie umiejący zna-\n"
            "ki krzyża św. położyli Jakub Zysko + Agnieszka Troyczakó-\n"
            "wna małżonka Jakuba Zyska +. Item Dnia 23 Listopada\n"
            "powtórną uczynił dyspozycyą będąc na zdrowiu przy zdrowym\n"
            "zrozumieniu że jako przed tym prosił zapisać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "163",
        "pagina": "fol. 79v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Jakub Zysko (testator, z fol. 79r); "
            "Michał Zdzisław Zamoyski (Jan Michał Zdzisław Ordynat Zamoyski); "
            "Samuel Wierzbowski (ekonom generalny); "
            "Hercek Eliaszowic (niewierny, nabywca domostwa za Ratuszem); "
            "Basia Lewkowiczówna (niewierna, żona Hercka Eliaszowica); "
            "Gabryel Maiewski (z fol. 78r)"
        ),
        "kategoria": "Dokończenie testamentu / Intromisja domostwa za Ratuszem dla Hercka Eliaszowica",
        "opis_sprawy": "Dokończenie dopisku do testamentu Jakuba Zyski (fol. 79r); poniżej Feria 2da in Crastino post Festum Sanctae Catharinae Virginis et Martiris 1731 — na rozkaz Ordynata Michała Zdzisława Zamoyskiego i ekonoma Samuela Wierzbowskiego urząd kraśnicki oddaje niewiernemu Herckowi Eliaszowicowi i Basi Lewkowiczównie inne domostwo nadane za Ratusz (po tym, jak poprzednie przekazano na Ratusz i Gabryelowi Maiewskiemu; dokończenie na fol. 80r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "rament punktów które y teraz powtórnie approbuje aby tak po mej\n"
            "śmierci działo się co dla lepszej wagi na ekstrakcie podpisali się\n"
            "tego testamentu ci wszyscy którzy przy nim byli. Co iest do Akt\n"
            "Miejskich zapisano.\n"
            "Actum Crasnicy Coram Officio Composito Ju-\n"
            "rato Crasnicensi Feria 2da in Crastino post\n"
            "Festum Sanctae Catharinae Virginis et\n"
            "Martiris 1731 Anno.\n"
            "Tenże Urząd Obojny przysięgły Kraśnicki czyniąc za-\n"
            "dosyć woli y rozkazowi JW Imci Pana Michała Zdzisła-\n"
            "wa na Zamościu Ordynata Zamoyskiego L.W.K. Pana\n"
            "y Dziedzica Miasta Kraśnika tudzież także y rozka-\n"
            "zowi W. Imci Pana Samuela Wierzbowskiego Ekonoma Gene-\n"
            "ralnego Ordynacyi Zamoyskiej aby my Urząd Kraśnicki\n"
            "ustąpili Ratusza tego do prowentu Miejskiego z dawnych\n"
            "czasów nadanego Niewiernemu Herckowi Eliaszowicowi\n"
            "y Basi Lewkowiczównie małżonkom y ich sukcessorom\n"
            "a tego zaś iest inne domostwo na Ratusz nadane blisko ko-\n"
            "ścioła leżące w którym domostwie obwaruje się Synago-\n"
            "ga Kraśnicka dla jakiej inwektywy gdyby tam Żyd mie-\n"
            "szkał więc deklarowała Panu Maiewskiemu oddać summę\n"
            "między sobą umówioną jako we wszystkim satysfakcyą uczyni-\n"
            "li po którym uczynieniu według woli y rozkazu Pańskie-\n"
            "go przypuściliśmy do wolnej y urzędownej intromissyi y spokojnej\n"
            "possessyi pomienionego Hercka Eliaszowica y Basię Le-\n"
            "wkowiczównę y ich sukcessorów teraz y na potem będą-\n"
            "cych przy której intromissyi oddaliśmy toż domo..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "164",
        "pagina": "fol. 80r",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Hercek Eliaszowic (niewierny, z fol. 79v); "
            "Basia Lewkowiczówna (niewierna, z fol. 79v); "
            "Toruchowa (niewierna, wdowa, sąsiadka); "
            "Juda Berkowic (niewierny, sąsiad); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, sługa miejski); "
            "Leybus Ayzykowicz (niewierny, zeznający)"
        ),
        "kategoria": "Dokończenie intromisji domostwa / Zeznanie Leybusia Ayzykowicza o ławkach",
        "opis_sprawy": "Dokończenie intromisji domostwa za Ratuszem dla Hercka Eliaszowica i Basi Lewkowiczówny (plac od uliczki do fary między domem Toruchowej wdowy a węgłem Judy Berkowica; obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Benedykt Strzałkowski, Szymon Marszałek, ławnik Wojciech Tokarz, pisarz Andrzej Sadowski, przez Jana Ślosarczyka); poniżej Feria 2da ante Festum Sancti Nicolai Episcopi 1731 — Leybus Ayzykowicz zeznaje w sprawie dwóch miejsc w Bóżnicy (dokończenie na fol. 80v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "stwo ze wszystkimi okolicznościami jako to kramnicą komo-\n"
            "rą izbą y placem poczynającym się od uliczki która idzie do far-\n"
            "nego kościoła z jednej strony między domem Toruchowej wdowy\n"
            "a kończy się aż do węgła Judy Berkowica między temi do-\n"
            "mami iest kawałek placu pod oknami ku Judzie aby się\n"
            "Juda do tego placu nie interesował. Którego domostwa\n"
            "y placu pomieniony Hercko Eliaszowic y Basia Lewkowiczó-\n"
            "wna małżonkowie y ich sukcessorowie mocni będą zaży-\n"
            "wać czasy wiecznemi dać darować przedać murować y na\n"
            "swój pożytek jaki będą rozumieli jako najlepszy obrócić.\n"
            "Na której intromissyi kondescendowali Sławetni Panowie Wa-\n"
            "wrzyniec Pilaszkiewicz Wójt Kraśnicki, Szymon Frankiewicz,\n"
            "Benedykt Strzałkowski, Szymon Marszałek Burmistrzowie,\n"
            "Wojciech Tokarz Ławnik, Andrzej Sadowski Pisarz którzy\n"
            "przyszedłszy do pomienionego domostwa według Prawa\n"
            "Maydeburskiego przez Opatrznego Jana Ślosarczyka sługę miej-\n"
            "skiego po trzykroć obwoławszy pod zieloną rózgą oddali.\n"
            "Quod Actis Praesentibus Connotatum.\n"
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 2da ante\n"
            "Festum Sancti Nicolai Episcopi 1731.\n"
            "Przed tymże Urzędem y Aktami Niniejszymi Obojnymi\n"
            "Kraśnickiemi personaliter stanąwszy Leybus Ayzykowicz\n"
            "będąc na ciele y umyśle zdrowym ani żadnym błędem\n"
            "uwiedziony ale jawnie jaśnie y dobrowolnie zeznał y wyra-\n"
            "źliwemi słowy wyznał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "165",
        "pagina": "fol. 80v",
        "data_rok": "1731",
        "osoby_i_podmioty": (
            "Leybus Ayzykowicz (niewierny, z fol. 80r); "
            "Ayzyk (nieboszczyk, ojciec Leybusia); "
            "Lewek Biały (niewierny, nabywca z 1709 r.); "
            "Izrael Melichowic (niewierny, nabywca); "
            "Sara Wigdorowiczówna (niewierna, żona Izraela Melichowica)"
        ),
        "kategoria": "Kwitacja Leybusia Ayzykowicza z dwóch miejsc w Bóżnicy",
        "opis_sprawy": "Dokończenie zeznania Leybusia Ayzykowicza z fol. 80r: ojciec jego nieboszczyk Ayzyk sprzedał w 1709 r. dwa miejsca w szkole męskiej i białogłowskiej Lewkowi Białemu, ten zaś sprzedał je Izraelowi Melichowicowi i Sarze Wigdorowiczównie; po sporze przed Sądami Komisarskimi w Zamościu Leybus dobrowolnie kwituje Sarę Wigdorowiczównę z wszelkich pretensji do tych dwóch miejsc; na dole podpis hebrajski (dokończenie na fol. 81r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "że ojciec mój nieboszczyk Ayzyk czyli przez swoją pod-\n"
            "upadłość czyli na swoją pilną potrzebę przedał dwa miej-\n"
            "sca w szkole męskiej y białogłowskiej Niewiernemu Le-\n"
            "wkowi Białemu jako w księgach żydowskich iest za-\n"
            "pisano w roku 1709. Tenże pomieniony Lewek przedał\n"
            "innemu Żydowi te ławki poszły znowu do trzecich rąk\n"
            "to iest Izraela Melichowica y Sary Wigdorowiczównej mał-\n"
            "żonków y ich sukcessorów lub ich plenipotentów. A ja\n"
            "zaś będąc na ten czas w niedoskonałym rozumie ojcu\n"
            "memu nieprzytomny teraz zaś jako sukcessor\n"
            "biorąc się do wykupna swej własnej possessyi wydałem\n"
            "pozew pomienionej Sarze y Lewkowi Białemu do Naj-\n"
            "wyższych Sądów Kommissarskich Zamoyskich. Tamże co tej\n"
            "sprawy nie przypuszczając do sądu dobrowolnie zgodziliśmy\n"
            "się co ja teraz przy Urzędzie Obojnym przysięgłym Kra-\n"
            "śnickim zeznaję y kwituję pomienioną Sarę Wigdorowiczó-\n"
            "wnę y jej sukcessorów z imieniem wszystkich sukcesso-\n"
            "rów ojca mego nieboszczyka którychkolwiek należeć mo-\n"
            "gą teraz y na potem y już nic prawa ani własności ani\n"
            "sukcessorom moim nie zostawuję ale na pomienioną Sarę\n"
            "Wigdorowiczównę wlewam daję daruję przedaję y wiecznemi\n"
            "czasy rezygnuję której wolno będzie jako najlepszy pożytek\n"
            "jaki będzie rozumiała obrócić czyli jej samej czyli też\n"
            "sukcessorom jej a gdyby zaś na potem z sukcessorów moich\n"
            "lub bratnich albo też z innych krewnych moich mieli by się\n"
            "do tych sukcessorów odzywać albo sobie jakie pretensye rościć\n"
            "do pomienionej Sary y jej sukcessorów ja powinienem zastępować...\n"
            "[podpis hebrajski]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "166",
        "pagina": "fol. 81r",
        "data_rok": "1731-1732",
        "osoby_i_podmioty": (
            "Leybus Ayzykowicz (niewierny, z fol. 80v); "
            "Sara Wigdorowiczówna (niewierna, z fol. 80v); "
            "Wulf Mendlowicz (niewierny, szwagier); "
            "Mendel (nieboszczyk, ojciec Wulfa); "
            "Maryanka Szymonowa (niewierna, wdowa); "
            "Moszek (niewierny, syn Maryanki Szymonowej)"
        ),
        "kategoria": "Dokończenie kwitacji / Oblata kompromisu żydowskiego (80 zł)",
        "opis_sprawy": "Dokończenie kwitacji z fol. 80v; poniżej Feria 6ta post Dominicam Secundam SSS. Trium Regum Proxa 1732 — oblata przetłumaczonego z hebrajskiego kompromisu między szwagrami Wulfem Mendlowiczem a wdową Maryanką Szymonową i jej synem Moszkiem w sprawie zapisu po nieboszczyku Mendlu oraz dekretu na 80 zł (dokończenie na fol. 81v).",
        "kwoty_i_podatki": "80 zł polskich (kwota dekretu na rzecz Wulfa / Maryanki)",
        "transkrypcja": (
            "kich impetycyj jako y prawnych terminów uspokajać. We\n"
            "wszystkim aby pomieniona Sara y jej sukcessorowie nie by-\n"
            "li szkodni y szeląga jednego y owszem aby spokojnie\n"
            "zażywała z swemi sukcessorami tych ławek czasy\n"
            "wiecznemi co ja w niedosku uczynieniu jako iest wyżej\n"
            "wyrażono na fortunie mojej wszystkiej y rzeczach wszy-\n"
            "stkich tak ruchomych jako y nieruchomych na co swą rę-\n"
            "ką własną w Aktach Miejskich zapisałem się.\n"
            "Co iest do Akt Niniejszych zapisano.\n"
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 6ta post Dominicam\n"
            "Secundam SSS. Trium Regum Proxa 1732 Anno.\n"
            "Kopia Kompromissu w Aktach Miejskich obla-\n"
            "towanego y z Hebrajskiego na Polski przetłumaczonego.\n"
            "Sprawy y pretensyi które były między szwagrami dwó-\n"
            "ma to iest Wulfem Mendlowiczem z jednej strony a\n"
            "z drugiej strony Maryanką Szymonową wdową y synem\n"
            "jej Moszkiem a to ratione zapisu co miał pomieniony\n"
            "Wulf od ojca niebo. żony swojej że po śmierci jego powin-\n"
            "ni się dzielić synowie po dwie części a córce która iest\n"
            "spłodzona z nieboszczykiem aby połowę części jednej wziąć\n"
            "do której części pomieniony Wulf upominał się aby\n"
            "mu oddana była. Druga zaś pretensya tegoż Wulfa\n"
            "że podawał dekret że mu powinna oddać Maryanka\n"
            "złto N° 80. Tedy się te strony obiedwie zdały na..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "167",
        "pagina": "fol. 81v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Wulf Mendlowicz (niewierny, z fol. 81r); "
            "Maryanka Szymonowa (niewierna, z fol. 81r); "
            "Moszek (niewierny, syn Maryanki, z fol. 81r); "
            "Lachman Słomowic (niewierny, rozjemca Wulfa); "
            "Majer Moszkowic (niewierny, rozjemca Maryanki); "
            "Pinkwas Szmulowicz (niewierny, mediator)"
        ),
        "kategoria": "Dokończenie kompromisu żydowskiego",
        "opis_sprawy": "Dokończenie kompromisu z fol. 81r: rozjemcy Lachman Słomowic (ze strony Wulfa) i Majer Moszkowic (ze strony Maryanki) oraz mediator Pinkwas Szmulowicz pogodzili strony; Wulf zrzeka się wszelkich pretensji do Maryanki i Moszka, ich domostwa, winiarni, placów pustych oraz miejsc w szkole męskiej i białogłowskiej (dokończenie na fol. 82r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "kompromis na którym kompromissie byli zaproszeni\n"
            "z strony Wulfowej Lachman Słomowic a z strony Ma-\n"
            "ryanczynej y syna jej Majer Moszkowic sędzia\n"
            "między temi stronami obiema mediator Pinkwas Szmu-\n"
            "lowicz tenże kompromis tę sprawę pogodził y stało się Wul-\n"
            "fowi zadosyć według ugody który Wulf nie sobie\n"
            "ani prawa ani własności nie zostawuje ani żadnej pre-\n"
            "tensyi do pomienionej Maryanki jako y syna jej\n"
            "Moszka tudzież do domostwa winiarni placów pu-\n"
            "stych w szkole tak męskiej jako y białogło-\n"
            "wskiej y innych rzeczy ruchomych y nieruchomych.\n"
            "Sam przez się miał by się upominać tenże Wulf\n"
            "albo jego małżonka lub jego sukcessorowie teraz y na\n"
            "potem będący albo by też jakiekolwiek miał poka-\n"
            "zać jakiekolwiek karty lub jego sukcessorowie na\n"
            "przeciw Maryanki y syna jej Moszka lub ich sukcesso-\n"
            "rów te karty żadnego waloru w żadnym sądzie\n"
            "mieć nie powinny y kassowane być mają. To sobie zaś\n"
            "Moszek obwarował gdyby Wulf jakiekolwiek karty\n"
            "pokazał naprzeciw Moszkowi lub jego sukcessorów po\n"
            "śmierci matki swojej Maryanki żeby matka z swego\n"
            "posagu miała co darować Wulfowi a miał by mieć jaką\n"
            "pretensyą tak do Moszka lub jego sukcessorów tak y wyżej\n"
            "wyrażonych rzeczy ta karta także żadnego waloru\n"
            "mieć nie powinna. Ratione zaś dekretu co ma Wulf..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "168",
        "pagina": "fol. 82r",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Wulf Mendlowicz (niewierny, z fol. 81v); "
            "Pinkwas Dawidowicz (niewierny, sąsiad); "
            "Moszek (syn Maryanki, z fol. 81v); "
            "Berek Moskowicz (niewierny, zeznający); "
            "Rochla Faywłowiczówna (niewierna, żona Berka Moskowicza); "
            "Moyżesz Abramowicz (niewierny, zięć Berka); "
            "Sara Berkowiczówna (niewierna, córka Berka); "
            "Moszek Korzennik (niewierny, wierzyciel)"
        ),
        "kategoria": "Dokończenie kompromisu / Zapis miejsc w Bóżnicy dla zięcia Moyżesza Abramowicza",
        "opis_sprawy": "Dokończenie kompromisu z fol. 81v (podpis hebrajski); poniżej Feria 2da ante Festum Sancti Mathiae Apostoli 1732 — niewierni Berek Moskowicz i Rochla Faywłowiczówna małżonkowie zeznają, iż ich zięć Moyżesz Abramowicz i córka Sara wspierali ich w upadku przez kilkanaście lat i spłacili Moszkowi Korzennikowi 300 zł za miejsca w Bóżnicy (łącznie 500 zł; dokończenie na fol. 82v).",
        "kwoty_i_podatki": "300 zł polskich (spłata Moszkowi Korzennikowi); 500 zł polskich (łączna suma nakładów)",
        "transkrypcja": (
            "na plac pusty Pinkwasa Dawidowicza ten de-\n"
            "kret obligował się oddać Moszkowi synowi Maryan-\n"
            "nemu y powinien będzie oddać na co się podpisał\n"
            "swą ręką własną.\n"
            "[podpis hebrajski]\n"
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 2da ante Festum Sancti Ma-\n"
            "thiae Apostoli 1732 Anno.\n"
            "Przed tymże Urzędem Obojnym przysięgłym y Akta-\n"
            "mi Niniejszymi personaliter stanąwszy Niewierny Be-\n"
            "rek Moskowicz y Rochla Faywłowiczówna małżonko-\n"
            "wie zdrowi będąc na ciele y umyśle nieprzymuszeni a-\n"
            "ni żadnym błędem uwiedzeni ale jawnie jaśnie y dobro-\n"
            "wolnie zeznali y wyraźliwemi słowy wyznali iż zięć nasz\n"
            "Moyżesz Abramowicz y Sara córka nasza w ciężkim\n"
            "upadku naszym po kilka razy spendowali summę\n"
            "kilka set złotych którą my ojcowie różnemi czasy\n"
            "u nich zabrali tudzież prawie nas żywili przez\n"
            "kilkanaście lat na co mieli dokumenta od nas do tego\n"
            "wyliczyli realnej summy Moszkowi Korzennikowi złotych\n"
            "N° 300 a to za miejsca w Bóżnicy Synagogi Kraśnickiej\n"
            "tak w męskiej jako y białogłowskiej szkole wykupując\n"
            "któreśmy byli zastawili u tegoż Mośka Korzennika\n"
            "na naszą pilną potrzebę wyniosła tedy summa złotych\n"
            "N° 500 tak nam pożyczanych jako co wykupili miej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "169",
        "pagina": "fol. 82v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Berek Moskowicz (niewierny, z fol. 82r); "
            "Rochla Faywłowiczówna (niewierna, z fol. 82r); "
            "Moyżesz Abramowicz (niewierny, z fol. 82r)"
        ),
        "kategoria": "Dokończenie zapisu miejsc w Bóżnicy dla Moyżesza Abramowicza",
        "opis_sprawy": "Dokończenie zapisu z fol. 82r: Berek Moskowicz i Rochla Faywłowiczówna potwierdzają w aktach miejskich donację miejsc w Bóżnicy Kraśnickiej zięciowi Moyżeszowi Abramowiczowi i jego sukcesorom (dokonaną przed ośmioma laty w księgach żydowskich) z mocą sądową jak w Najwyższych Sądach Komisarskich w Zamościu.",
        "kwoty_i_podatki": "Brak (potwierdzenie sumy 500 zł z fol. 82r)",
        "transkrypcja": (
            "sca więc my będąc w starości y do tego podupadli nie mając sposo-\n"
            "bu do oddania tak wielkiej summy uczyniliśmy w księgach\n"
            "żydowskich donacyą y rezygnacyą tych miejsc zięciowi już\n"
            "temu lat ośm więc y teraz toż samo zapisujemy w Aktach\n"
            "Miejskich aby się te miejsca jak za żywota naszego tak y\n"
            "po śmierci nikomu innemu tylko zięciowi y jego sukcesso-\n"
            "rom dostały których miejsc mocni będą czasy wiecznemi\n"
            "zażywać dać darować przedać zastawić lub na swój jako\n"
            "będą rozumieli pożytek obrócić nic sobie prawa ani własno-\n"
            "ści nie zostawując ani innym sukcessorom swoim\n"
            "ponieważ za tak wielką summę kupili który zapis ma\n"
            "mieć taki walor jak by się stało w Najwyższych Są-\n"
            "dach Kommissarskich Zamoyskich o co uniżenie uprasza-\n"
            "my jeżeliby po śmierci naszej miał jaką przeszkodę od kogo-\n"
            "kolwiek z sukcessorów naszych pomienionemu Moyżeszowi\n"
            "zięciowi naszemu lub jego sukcessorom teraz y na potem\n"
            "będącym czynić w jakimkolwiek sądzie jegoż bronić\n"
            "y zastępować według świętej sprawiedliwości. Co iest do\n"
            "Akt Niniejszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "170",
        "pagina": "fol. 83r",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Mosiek Ickowicz (niewierny, obywatel kraśnicki); "
            "Zelman Leybowicz (niewierny, obywatel kraśnicki); "
            "Marek Iłotowicz [? / Hotowicz] (niewierny, obywatel kraśnicki); "
            "Szmul Moszkowicz (nieboszczyk, ojciec żon); "
            "Mirlle (żona jednego z zeznających); "
            "Chasia (siostra Mirlle); "
            "Moszek Eliaszowic (niewierny, arendarz stróski, nabywca)"
        ),
        "kategoria": "Aprobata sprzedaży dwóch ławek w Bóżnicy dla Moszka Eliaszowica",
        "opis_sprawy": "Feria Secunda ante Festum Sancti Servatii 1732 — w domu wójta Wawrzyńca Pilaszkiewicza niewierni Mosiek Ickowicz, Zelman Leybowicz i Marek Iłotowicz [? Hotowicz] zeznają, iż dwie ławki w Bóżnicy Kraśnickiej po nieboszczyku Szmulu Moszkowiczu (ojcu ich żon Mirlle i Chasi) zostały oddane żonie jego na posag, a ta sprzedała je Moszkowi Eliaszowicowi arendarzowi stróskiemu (dokończenie na fol. 83v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito\n"
            "Jurato Crasnicensi Feria Secunda ante\n"
            "Festum Sancti Servatii 1732 Anno.\n"
            "Przed tymże Urzędem y Aktami Niniejszymi Kraśnickiemi\n"
            "w domu Sławetnego Pana Wawrzyńca Pilaszkie-\n"
            "wicza Wójta na ten czas Kraśnickiego personali-\n"
            "ter stanąwszy Niewierni Mosiek Ickowicz, Zelman\n"
            "Leybowicz, Marek Iłotowicz [?] obywatele quondam\n"
            "Kraśniccy zdrowi będąc na ciele y umyśle nie-\n"
            "przymuszeni ani żadnym błędem uwiedzeni ale\n"
            "jawnie jaśnie y dobrowolnie zeznali y wyraźliwe-\n"
            "mi słowy wyznali iż te ławki dwie w Bóżnicy\n"
            "Kraśnickiej tak w męskiej jako y białogłowskiej\n"
            "szkole które należały nieboszczykowi Szmulowi Mo-\n"
            "szkowiczowi rodzicowi małżonek naszych to iest\n"
            "Mirlle y Chasi siostry jej. A po śmierci jego\n"
            "nie mając innego sposobu do wypłacenia posagu żo-\n"
            "nie jego a pasierbicy naszych małżonek jejże\n"
            "zapisanego puściliśmy te ławki w summie. Ona zaś\n"
            "teraz przedała te ławki Moszkowi Eliaszowicowi\n"
            "arendarzowi na ten czas stróskiemu y zapisała te miej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "171",
        "pagina": "fol. 83v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Moszek Eliaszowic (niewierny, z fol. 83r); "
            "Hodyśka Wulwówna (niewierna, żona Moszka Eliaszowica); "
            "Regina Kaczorkowiczówna (wdowa po Jakubie Wójciku, sprzedająca); "
            "Jakub Wójcik (nieboszczyk, kucharz klasztorny)"
        ),
        "kategoria": "Dokończenie aprobaty ławek / Rezygnacja ogródka przy murze",
        "opis_sprawy": "Dokończenie aprobaty z fol. 83r na rzecz Moszka Eliaszowica i Hodyśki Wulwównej z podpisami hebrajskimi; poniżej Feria 6ta Ipso Festo Sancti Joannis Nepomuceni Confessoris Proxa 1732 — Regina Kaczorkowiczówna wdowa po Jakubie Wójciku kucharzu klasztornym zeznaje sprzedaż ogródka przy murze (dokończenie na fol. 84r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "pomienionemu w księgach żydowskich Kraśnickich.\n"
            "Tedyśmy wyżej wyrażeni y w aktach miejskich swoimi rę-\n"
            "kami własnemi podpisani powtórnie zeznajemy y approbuje-\n"
            "my tego przedania y zapisu jej że słusznie przedała jako\n"
            "swoje własne do których ławek ani my ani sukcessorowie\n"
            "nasi teraz y na potem będący nic sobie prawa ani własno-\n"
            "ści nie zostawujemy ani sukcessorom naszym interessować się\n"
            "nie powinni będziemy ani sukcessorowie nasi ale na pomie-\n"
            "nionego Moszka Eliaszowica y Hodyśkę Wulwównę y ich\n"
            "sukcessorów teraz y na potem będących wlewamy którym wolno\n"
            "będzie dać darować przedać y na swój pożytek jako naj-\n"
            "lepszy jaki będą rozumieli pożytek obrócić która według\n"
            "naszego zeznania czasy wiecznemi dała przeda-\n"
            "ła y rezygnowała. Na nas zaś takową obligacyą czynimy\n"
            "inquantum by jaką pretensyą chciała mieć wnuczka do\n"
            "Moszka Eliaszowica toż my niżej podpisani powinni\n"
            "będziemy onej zadosyć uczynić ażeby Mosiek Eliaszowic\n"
            "spokojnie z swemi sukcessorami czasy wiecznemi zaży-\n"
            "wać mógł tych ławek. Co iest do Akt Niniejszych za-\n"
            "pisano y wydano.\n"
            "[podpisy hebrajskie]\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cra-\n"
            "snicensi Feria 6ta Ipso Festo Sancti Joannis Nepomu-\n"
            "ceni Confessoris Proxa 1732 Ano.\n"
            "Przed tymże Urzędem y Aktami przysięgłemi Kraśnickie-\n"
            "mi personaliter stanąwszy Regina Kaczorkowiczówna nie-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "172",
        "pagina": "fol. 84r",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Regina Kaczorkowiczówna (z fol. 83v); "
            "Hercek Eliaszowic (niewierny, nabywca); "
            "Basia Lewkowiczówna (niewierna, żona Hercka Eliaszowica); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Franciszek Lorenycki [? / Lorenscki] (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, woźny miejski); "
            "Eliasz Moszkowic (niewierny, obywatel kraśnicki); "
            "Chaia Jakubowa (niewierna, żona Eliasza Moszkowica)"
        ),
        "kategoria": "Dokończenie rezygnacji ogródka / Konsens na plac dla Eliasza Moszkowica",
        "opis_sprawy": "Dokończenie z fol. 83v: Regina Kaczorkowiczówna sprzedaje ogródek przy murze ku uliczce do furtki nazwany Paigkowski [? Pająkowski] starozakonnemu Herckowi Eliaszowicowi i Basi Lewkowiczównie za 15 zł polskich (obecni: Wawrzyniec Pilaszkiewicz wójt, Adam Wilczyński, Szymon Frankiewicz, Szymon Marszałek burmistrzowie, Franciszek Lorenycki ławnik, Andrzej Sadowski pisarz, przez Jana Ślosarczyka woźnego); poniżej Feria 2da ante Pentecostes Proxa 1732 — Eliasz Moszkowic i Chaia Jakubowa małżonkowie okazują konsens Wojewody Smoleńskiego (dokończenie na fol. 84v).",
        "kwoty_i_podatki": "15 zł polskich (cena ogródka Paigkowskiego przy murze)",
        "transkrypcja": (
            "boszczyka Jakuba Wójcika kucharza klasztornego mał-\n"
            "żonka przedała ogródek leżący przy murze ku uliczce która\n"
            "idzie z miasta do furtki nazwany Paigkowski [?] staro-\n"
            "zakonnemu Herckowi Eliaszowicowi y Basi Lewkowiczó-\n"
            "wnie małżonkom y ich sukcessorom za summę złotych Pol-\n"
            "skich N° 15. Taż pomieniona Regina Kaczorkowiczówna\n"
            "dała przedała darowała y rezygnowała kupcom swoim\n"
            "y ich sukcessorom czasy wiecznemi którzy mocni będą\n"
            "dać darować przedać lub na inszy pożytek jako najlepszy\n"
            "jaki będą rozumieli obrócić, dopuszczając im realnej\n"
            "Urzędownej Intromissyi y spokojnej possessyi na którą intro-\n"
            "missyą kondescendowali Sław. Panowie Wawrzyniec Pi-\n"
            "laszkiewicz Wójt Kraśnicki Adam Wilczyński Szymon\n"
            "Frankiewicz Szymon Marszałek Bur. Kra. Franciszek\n"
            "Lorenycki Ław: Andrzej Sadowski Pisarz którzy według\n"
            "Prawa Maydeburskiego po trzy kroć obwoławszy przez\n"
            "Opatrznego Jana Ślosarczyka Woźnego Miejskiego pod\n"
            "Zieloną rózgą oddali. Co iest do Akt Niniejszych zapisa-\n"
            "no.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cra-\n"
            "snicensi Feria 2da ante Pentecostes Proxa 1732 Anno.\n"
            "Przed tymże Urzędem y Aktami Niniejszymi przysięgłe-\n"
            "mi Kraśnickiemi personaliter stanąwszy Starozakonny Eli-\n"
            "asz Moszkowic obywatel kraśnicki y Chaia Jakubowa mał-\n"
            "żonkowie którzy pokazawszy konsens z woli Jaśnie Wielmo-\n"
            "żnego Imci Pana Wojewody Smoleńskiego Pana y Dziedzica..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "173",
        "pagina": "fol. 84v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Samuel Wierzbowski (Wielmożny Imć Pan, ekonom generalny); "
            "Izrael Noszyn [? / Nofsyn] (niewierny, sprzedający domek); "
            "Sara Majerówna (niewierna, żona Izraela Noszyna); "
            "Eliasz Moszkowic (niewierny, nabywca z fol. 84r); "
            "Chaia Jakubowa (niewierna, żona Eliasza Moszkowica); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Andrzej Zdybiowicz (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, woźny miejski)"
        ),
        "kategoria": "Pomiar placu i intromisja domku po Izraelu Noszynie",
        "opis_sprawy": "Dokończenie z fol. 84r: z rozkazu ekonoma Samuela Wierzbowskiego urząd kraśnicki wymierzył kawałek placu wedle domku Izraela Noszyna [? Nofsyna] i Sary Majerównej małżonków, którzy swój domek sprzedali Eliaszowi Moszkowicowi i Chai Jakubównej za 260 zł polskich (obecni: Wawrzyniec Pilaszkiewicz wójt, Adam Wilczyński i Benedykt Strzałkowski burmistrzowie, Andrzej Zdybiowicz ławnik, Andrzej Sadowski pisarz, przez Jana Ślosarczyka); na dole nagłówek aktu z Feria Sexta post Octavam Corporis Christi 1732 (ciąg dalszy na fol. 85r).",
        "kwoty_i_podatki": "260 zł polskich (cena domku Izraela Noszyna)",
        "transkrypcja": (
            "Miasta Kraśnika tudzież z rozkazu Wielmożnego Imci\n"
            "Pana Samuela Wierzbowskiego Ekonoma Generalnego Ordy-\n"
            "nacyi Zamoyskiej aby Urząd Kraśnicki wymierzył kawałek\n"
            "placu w przegięciu y rozelina wedle domku Izraela Noszyna\n"
            "y Sary Majerównej małżonków który domek przedali po-\n"
            "mienionemu Eliaszowi Moszkowicowi y Chai Jakubównie\n"
            "małżonkom y ich sukcessorom czasy wiecznemi za summę\n"
            "złotych polskich dwieście sześćdziesiąt monety y liczby w koro-\n"
            "nie idącej w każdy złoty rachując po gr N° 30 dali przedali y re-\n"
            "zygnowali nic sobie prawa ani własności ani swoim sukcessorom\n"
            "nie zostawili ale na pomienionych kupców swoich y ich sukce-\n"
            "ssorów wlewają. Na które wymierzenie y naznaczenie kawałka placu\n"
            "kondescendowali Sław: Panowie Wawrzyniec Pilaszkiewicz Wójt\n"
            "Kraśnicki Adam Wilczyński, Benedykt Strzałkowski Bur: Kra:\n"
            "Andrzej Zdybiowicz Ławnik Andrzej Sadowski Pisarz po\n"
            "którym wymierzeniu oraz y intromissyą otrzymał pomieniony\n"
            "Eliasz y z małżonką swoją jak na ten kawałek placu tak\n"
            "y do tego domku co kupili od Izraela na której intromissyi wy-\n"
            "żej pomienieni Sław. Panowie którzy według Prawa Maydebur-\n"
            "skiego po trzy kroć obwoławszy przez Opatrznego Jana Ślosarczy-\n"
            "ka Woźnego Miejskiego pod Zieloną rózgą oddali. Co iest do\n"
            "Akt Niniejszych zapisano y wydano.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Cra-\n"
            "snicensi Feria Sexta post Octavam Corporis Christi\n"
            "Proxa 1732 Anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "174",
        "pagina": "fol. 85r",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Jaroszewa Chudzikowa (uczciwa, wdowa z domu Boroniówna, sprzedająca); "
            "Oszyja Moszkowic (niewierny, nabywca); "
            "Rochla Ayzykowówna (niewierna, żona Oszyi Moszkowica); "
            "Eliasz Moszkowic (starozakonny, sąsiad); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jakub Zysko (sławetny, ławnik); "
            "Jan Morel (sławetny, ławnik)"
        ),
        "kategoria": "Rezygnacja ogrodu za dług żyta (30 zł)",
        "opis_sprawy": "Dokończenie z fol. 84v: uczciwa Jaroszewa Chudzikowa wdowa z domu Boroniówna, będąc za żyto winna według dekretu z 1732 r. Oszyi Moszkowicowi i Rochli Ayzykowównie, nie mogąc oddać ani zapłacić, sprzedaje im ogród między miedzami Eliasza Moszkowica i winiarni kupców (ciągnący się do sadu szpitalnego) za 30 zł (obecni: Adam Wilczyński i Benedykt Strzałkowski burmistrzowie, Wojciech Tokarz, Jakub Zysko i Jan Morel ławnicy; intromisja na fol. 85v).",
        "kwoty_i_podatki": "30 zł polskich (cena ogrodu za dług żyta)",
        "transkrypcja": (
            "Przed tymże Urzędem Obojnym przysięgłym Kraśnickim osobiście\n"
            "stanąwszy Ucciwa Jaroszewa Chudzikowa Wdowa de\n"
            "gente Boroniówna która będąc za żyto winna we-\n"
            "dług dekretu naznaczonego sub Actu Feria Quarta\n"
            "ante Festum Sanctorum Apostolorum Philippi et Jacobi\n"
            "blisko przeszłego 1732 Anno starozakonnemu Oszyi Moszko-\n"
            "wicowi y Rochli Ayzykowównie małżonkom. A że zaś nie mo-\n"
            "gąc tak superius wyrażonej jak żytem oddać, jako y\n"
            "pieniędzmi za żyto zapłacić. Więc czym mogę\n"
            "dług wypłacam że ogród mając między miedzami dwie-\n"
            "ma z jednej starozakonnego Eliasza Moszkowica z dru-\n"
            "giej strony pomienionych kupców winiarni, który ogródek\n"
            "ciągnie się do sadu szpitalnego. Za to żyto pomienio-\n"
            "ne oddaję kupcom swoim superius expressis ten ogró-\n"
            "dek sprzedaję od kupców odebrała y zapłacony ten\n"
            "dług który ogródek otrzymali pomienieni kupcowie\n"
            "y z kosztami za summę złto N° 30. Taż superius expressa\n"
            "przedawczyni czasy wiecznemi przedała dała darowała\n"
            "nic sobie własności ani prawa ani swym sukcessorom nie zostawu-\n"
            "jąc ale na pomienionych kupców y ich sukcessorów\n"
            "dopuszczając im ex nunc Urzędownej Intromissyi y spol-\n"
            "nej possessyi. Na której Intromissyi byli Sław. Panowie\n"
            "Adam Wilczyński Benedykt Strzałkowski B.K. Woj-\n"
            "ciech Tokarz Jakub Zysko Jan Morel Ławnicy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "175",
        "pagina": "fol. 85v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Jan Ślosarczyk (opatrzny, woźny miejski); "
            "Perec Boruchowicz (starozakonny, brat Leybusia); "
            "Leybus Boruchowicz (starozakonny, brat Pereca); "
            "Oszyja Moszkowic (niewierny, nabywca ławek); "
            "Boruchowa (nieboszczka, poprzednia właścicielka ławki)"
        ),
        "kategoria": "Dokończenie intromisji / Zamiana i rezygnacja miejsc w Bóżnicy Kraśnickiej",
        "opis_sprawy": "Dokończenie intromisji z fol. 85r przez Jana Ślosarczyka woźnego miejskiego; poniżej Feria 4ta Ipso Festo Sanctae Hadwigis Virginis et Martiris 1732 — starozakonny Perec z bratem Leybusiem Boruchowiczem rezygnują na rzecz Oszyi Moszkowica z miejsc alias ławek w szkole męskiej (po prawej stronie ołtarza z Dziesięciorgiem Przykazań, z zachowaniem 3 ćwierci łokcia dla Leybusia) oraz w szkole białogłowskiej po nieboszczce Boruchowej (zamiana z Oszyją Moszkowicem; dokończenie na fol. 86r).",
        "kwoty_i_podatki": "Brak (zamiana miejsc w bóżnicy)",
        "transkrypcja": (
            "którzy według Prawa Maydeburskiego po trzykroć obwo-\n"
            "ławszy przez Opatrznego Jana Ślosarczyka Woźnego Miey-\n"
            "skiego pod Zieloną rózgą oddali.\n"
            "Actum Crasnicy Coram Officio Composito Jura-\n"
            "to Crasnicensi Feria 4ta Ipso Festo Sanctae Hadwigis\n"
            "Virginis et Martiris Roku 1732 Anno.\n"
            "Przed tenże Urząd Obojny przysięgły Kraśnicki y Aktami Oboj-\n"
            "nemi przysięgłemi Kraśnickiemi personaliter stanąwszy\n"
            "Starozakonny Perec z Bratem swym Leybusiem Borucho-\n"
            "wiczowie zdrowi będąc na ciele y umyśle nieprzymusze-\n"
            "ni ani żadnym błędem uwiedzeni jaśnie jawnie\n"
            "y dobrowolnie zeznali y wyraźliwemi słowy wyznali\n"
            "iż oni czynią y uczynili rezygnacyą czasy wiecznemi\n"
            "na miejsca alias ławki w szkole męskiej której iest wzdłuż\n"
            "trzy ćwierci łokcia leżące od wschodu słońca po pra-\n"
            "wej stronie ołtarza gdzie chowają Dziesięcioro Przyka-\n"
            "zania Bożego przy którym ołtarzu zostać się ma miejsce\n"
            "także trzy ćwierci łokcia Leybusiowi Boruchowiczowi\n"
            "teraz zaś trzy ćwierci które rezygnowali Oszyi Moszkowicowi\n"
            "które są przyległe blisko tegoż Oszyi jegoż miejsca alias\n"
            "ławki z dawna jemu należącego tudzież w szkole bia-\n"
            "łogłowskiej miejsce nieboszczykowej Boruchowej należą-\n"
            "ce na wschodzie słońca leżące y na toż samo miey-\n"
            "sce pomienieni wyżej czynią rezygnacyą y donacyą\n"
            "czasy wiecznemi. Oszyja zaś Moszkowic rezygnuje\n"
            "na odmian tych miejsc w tymże położeniu y przy tej..."
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part7_records
assert len(all_records) == 175, f"Oczekiwano 175 rekordow lacznie, jest {len(all_records)}"

with open("main_data_j29_part7.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordow do main_data_j29_part7.json")
