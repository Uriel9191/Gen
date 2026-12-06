#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 15 (skany #351-#375) Jednostki 26 (Akta Miasta Kraśnika, 1698-1737).
Łączy Partię 14 (skany 1-350) z pełnymi, dyplomatycznymi transkrypcjami
i analizami skanów #351-#375 (fol. 173r-185r).
"""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
PART14_JSON = os.path.join(BASE_DIR, "main_data_j26_part14.json")
PART15_JSON = os.path.join(BASE_DIR, "main_data_j26_part15.json")
SYGN = "35/40/0/1/26 (Nr 13)"
SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

NEW_SCANS = [
    {
        "nr_skanu": 351,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 173r (pag. 173)",
        "data_rok": "1724",
        "data_szczegolowa": "26 X – 8 XI 1724",
        "kategoria": "Dekrety karne i inkwizycje",
        "osoby_i_podmioty": "Wawrzyniec Kępa [Wawrzyniec Kępa]; Marcin Kępa [Kępa]; Józef Jardzyk [Jardzyk]; Jan Rodzonek [Rodzonek]; Stanisław Relianek [Relianek]; Paweł Wiatr [Wiatr]",
        "kwoty_podatki": "grzywien 2 (do kościoła, zakrystii i Bractwa Różańcowego)",
        "opis_pozycji": "1) Dokończenie wyroku w sprawie [Wawrzyniec Kępa] przeciw [Marcin Kępa] (nakaz publicznej deprekacji przy urzędzie oraz 2 grzywien do zakrystii i Bractwa Różańcowego za zaniesione z pól popkowskich snopki, zaś o woły odesłano do dworu z udziałem [Józef Jardzyk] i [Jan Rodzonek]). 2) 8 XI 1724 (Feria 4ta ante Festum S. Martini): inkwizycja z instancji [Stanisław Relianek] — zeznaje [Paweł Wiatr] (Wiater) o rozmowie w swoim domu, gdy [Jan Rodzonek] zarzucił Reliankowi zabranie 40 snopów tatarki.",
        "transkrypcja": (
            "...złodzieystwa Aktor na pozwanego o pieniądze pospolskie pozwany zaś na Aktora o tatarkę y o woły lubo się pokazało w inkwizycyi naprzod że sobie był kupił bydło za pospolskie pieniądze ale ich oddał za co nie powinien być panowany Aktor zaś że ważył brac snopow 4 iako się z inkwizycyi pokazało co samo mu za to by mieć niecę kop 14 z pol Popkowskich więc za snopki 4 ma dać grzywien 2 do kościoła per medium do Zakrystyi y do Bractwa Różańcowego N. Matki. O woły zaś lubo pozwany zadał Aktorowi iako się pokazało z inkwizycyi że to ma mieć w uściku z U. Jozefem Jardzykiem [Jardzyk] a on nie staje będąc przypozwany żadną ratą więc maią wolne prawo z niemi Aktor o tatarki zadanie kop 14 z U. Janem Rodzonkiem [Rodzonek] Pozwany zaś o woły z Jozefem Jardzykiem [Jardzyk] a teraz publiczną deprekacyą ma się uczynić przy Urzędzie tak Aktor z pozwanym iako y małżonki ich y maią na daley zgodne z sobą żyć dekretem Ninieyszym nakazuiemy.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Martini Pro. 1724 Ano [8 XI 1724].\n"
            "Na instancyą Uciwego Stan. Relianka [Relianek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "Uciwy Paweł Wiatrek [Wiatr] sub juramento hac formalia recognovit: iż słyszałem od U. Jana Rodzonka [Rodzonek] w Ulicy moiey przyszedłszy do mnie gadaliśmy o rzeczy aż w tym po tym Jan Rodzonek [Rodzonek] rzekł że ten pryncypał co robi naylepszego oto wiozł tatarki snopow Nro 40 iam mu mówił Janie day pokoy nie mow takich rzeczy na co odpowiedział już za co wynikł tego nazad w gębę brać będę już za to nieprzed wdowę to opowiedziałem i U. Stan. Reliankowi [Relianek] to opowiedział że mówił tak przeciw tobie Jan Rodzonek."
        ),
        "uwagi": "Paginacja 173 u góry i u dołu. Wyrok w sporze Kępów uregulował zarówno kwestie sąsiedzkie, jak i odszkodowanie kościelne.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 352,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 173v",
        "data_rok": "1724",
        "data_szczegolowa": "8 XI 1724",
        "kategoria": "Sprawy cywilne i długi",
        "osoby_i_podmioty": "Stanisław Brzezin [Brzezin]; Paweł Kudrelik [Kudrelik]; Lachman Ayzykowicz [Lachman Ayzykowicz]; Stanisław Balasa [Balasa]; Kazimierz Bakałarczyk [Bakałarczyk]; Adam Płownik [Płownik]; Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Józef Jardzyk [Jardzyk]; Jan Rodzonek [Rodzonek]",
        "kwoty_podatki": "zł 39 gr 20; zł 20; zł 9; grzywien 2",
        "opis_pozycji": "Cztery wpisy z 8 XI 1724 r.: 1) dylacja w sprawie młynarza [Stanisław Brzezin] z małżonką przeciw [Paweł Kudrelik] i jego żonie o zniewagę przy młynie i łajanie o kradzież; 2) dylacja dla niewiernego [Lachman Ayzykowicz] przeciw [Stanisław Balasa] o dług zł 39 gr 20 z piły bednarskiej (pozwany przyznaje zł 20); 3) wyrok dla pracowitego [Kazimierz Bakałarczyk] przeciw [Adam Płownik] o zdartą sukmanę (zł 9 albo przysięga pozwanego w poniedziałek po ś. Marcinie); 4) początek sprawy [Stanisław Relianek] przeciw [Marcin Kępa] o zadanie złodziejstwa tatarki z udziałem [Józef Jardzyk] i [Jan Rodzonek].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Stanisławem Brzezinem Młynarzem Podmieyskim [Brzezin] y Małżonką iego Aktorami a Pozwanym Uciwym Pawłem Kudrelikiem [Kudrelik] y Małżonką iego oto ratione obrazy publiczney łania na rynkow na Aktorow o kradzież iako się w inkwizycyi pokazało iż łajała pozwana na Aktorow w tey sprawie daie się dylacyi do piątką blisko przyszłego aby swiadectwo stawili obiedwie strony. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Ayzykowiczem [Lachman Ayzykowicz] Aktorem a Pozwanym Stanisławem Balassą [Balasa] oto ratione długu zł 39 gr 20 y piły bednarskiey na ten dług nie przyznaie pozwany tylko łatwie zł Nro 20 w tey sprawie daie się dylacyi obuma stronom aby Aktor stawił swiadectwo iako miał przyznać pozwany Aktorowi długu zł 20 a pozwany zaś od niego ma stawić swiadectwo. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Pracowitym Kazimierzem Bakałarczykiem [Bakałarczyk] Aktorem a Pozwanym U. Adamem Płownikiem [Płownik] oto ratione sukmany ktorą pozwany zdjął z Kudrelika [Kudrelik] w tey nie dobrze sumkowaney Aktor nie chciał zdegmować pozwanemu za drogę sukmanę oszacowano za zł Nro 9 iako się w inkwizycyi pokazało y onej sukmanie miało być zł 9. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y inkwizycyą przeczytawszy nakazuie aby pozwany darą sukmany według taxy zł Nro 9 oddał Aktorowi w poniedziałek blisko przyszły na trzeci dzień po św. Marcinie bez ktorych zaś iako ich nie brał tey sukmany ma przysiąc przy oddaniu pieniędzy za sukmany y koszta prawne wrocić powinien pozwany Aktorowi. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Stanisławem Reliankiem [Relianek] Aktorem a Pozwanym U. Marcinem Kępą [Kępa] oto ratione słowa zadania złodzieystwa Aktorowi ktore pozwany zadał Aktorowi pozwany zaś ma na siebie tylko tych dwoch iako to Uciwego Jardzyka [Jardzyk] y Jana Rodzonka [Rodzonek] o woły od Jardzyka o tatarkę od Jana Rodzonka..."
        ),
        "uwagi": "Ostatnia sprawa Stanisława Relianka przeciw Marcinowi Kępie przechodzi na fol. 174r (skan #353).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 353,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 174r (pag. 174)",
        "data_rok": "1724",
        "data_szczegolowa": "8 XI 1724",
        "kategoria": "Dekrety karne",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Józef Jardzyk [Jardzyk]; Jan Rodzonek [Rodzonek]",
        "kwoty_podatki": "grzywien 2 (do zakrystii i kaplicy NMP); grzywien 14 (po połowie stronie i sądowi)",
        "opis_pozycji": "Wyrok w sprawie [Stanisław Relianek] przeciw [Marcin Kępa], [Józef Jardzyk] i [Jan Rodzonek] o pomówienie o kradzież 12 kop tatarki z pól popkowskich. Sąd skazuje [Marcin Kępa] na tydzień więzienia, [Stanisław Relianek] za 4 snopy tatarki na 2 grzywny do zakrystii i kaplicy NMP, a [Jan Rodzonek] i [Józef Jardzyk] na odwołanie zarzutów przy sądzie i sąsiadach, po 1 grzywnie sądowi oraz po 3 dni więzienia, z vadium 14 grzywien i dwóch niedziel więzienia.",
        "transkrypcja": (
            "...ktorey pozwanemu to powiedzieli aby Aktorowi zadał y poprzysięgły Aktorom chcieli będąc zaś na inkwizycyi przypozwani ale bez z tatarki naprzod U. Jozef Jardzyk [Jardzyk] zaparł się tego co mówił a o mnie gadał pozwanym o wołach powtóre zaś będąc przypozwany U. Jan Rodzonek [Rodzonek] gdy był pytany z strony tatarki nic więcej nie zeznał tylko snopow Nro 4 że widział co wiozł na kłosiu wasz także Stanisław Relianek [Relianek] a rozgłosili z pozwanym między ludźmi iakoby miał Aktor znieść kop Nro 12 tatarki złodzieyskim sposobem z pol Popkowskich od granic Krasnickich. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y inkwizycye przeczytawszy nakazuie aby U. Mar. Kępa [Kępa] że zadał Aktorowi o kradzież iakoby miał tatarki kop 12 kradzionym sposobem a niedostawił Aktorowi tylko Nro 4 iako się w inkwizycyi pokazało ma za to w więzieniu siedzieć tydzień, Aktor zaś za tę tatarkę do kościoła ma oddać grzywien 2 per medium do zakrystyi y kaplicy M.B. Pozwany zaś Uciwy Jan Rodzonek [Rodzonek] obadwa tak wiela kop kradzionym sposobem nawiezionych a nie dostawił tego iako się y sam do tego przyznał sub juramento przy sądzie na ten czas przyznał że nie widział tylko snopow 4 za to ma rewokacyą uczynić przy sądzie po rewokacyi deprekacyą przy sąsiadach zwołanych aby przeprosił Aktorowi y Małżonce iego w domu ich. O woły zaś U. Jozef Jardzyk [Jardzyk] co przedtąd iako się w inkwizycyi pokazało a tego się zaparł ma uczynić rewokacyą przy sądzie y deprekacyą in instanti koszta zaś ktore kolwiek maią Aktorowie pozwanym powinni onym wrócić U. Jozef Jardzyk z Janem Rodzonkiem y grzywien sądowi po iedney aby oddali do więzienia trzy dni aby siedzieli z ktorego nie wynidą aż zadość według dekretu uczynią. Ten dekret ma zayść po jarmarku nazaiutrz. Vadia napotym ktora by strona stronie okazyą dała ma dać grzywien Nro 14 per medium parti et Judicio y więzienia niedziel dwie siedzieć za zamek z tego."
        ),
        "uwagi": "Paginacja 174 u góry i u dołu. Bardzo precyzyjny wyrok rozdzielający kary dla wszystkich czterech uczestników sporu o tatarkę i woły.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 354,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 174v",
        "data_rok": "1724",
        "data_szczegolowa": "8 XI – 10 XI 1724",
        "kategoria": "Inkwizycje i długi",
        "osoby_i_podmioty": "Jan Iwanicki [Iwanicki]; Marcin Kępa [Kępa]; Maryanna Potokowa [Potokowa]; Wojciech Drabina [Drabina]; Stanisław Brzezin [Brzezin]; Tomaszowa Jancorkowa [Jancorkowa]; Lachman Ayzykowicz [Lachman Ayzykowicz]; Stanisław Balasa [Balasa]; Maryanna Bednarka [Bednarka]",
        "kwoty_podatki": "korcy 2 żyta; zł 39 gr 20; zł 15 gr 19; zł 24 gr 3",
        "opis_pozycji": "Trzy wpisy z 8–10 XI 1724 r.: 1) inkwizycja podstarościego [Jan Iwanicki] — [Marcin Kępa] zeznaje pod przysięgą na krucyfiks o pożyczeniu dwóch kop żyta na wiosnę, wymłóceniu ich z dworskim człowiekiem (2 korce) przy świadkach [Maryanna Potokowa] i [Wojciech Drabina]; 2) 10 XI 1724 (Feria 6ta ante Festum S. Martini): zeznanie [Tomaszowa Jancorkowa] z instancji młynarza [Stanisław Brzezin] o zabiciu kanki w domu młynarki; 3) początek wyroku w sprawie [Lachman Ayzykowicz] przeciw winiarzowi [Stanisław Balasa] o dług zł 39 gr 20 i piłę [Maryanna Bednarka] (uznane zł 15 gr 19, sporne zł 24 gr 3).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Na instancyą Panow Iwanickiego [Iwanicki] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis U. Marcin Kępa [Kępa] sub juramento ad Imaginem Crucifixi Dni Jesu Christi iż ia pożyczyłem u Pana Iwanickiego [Iwanicki] kop żyta dwoch na wiosnę tych snopow spichnych ktore kupił był to się działo za Pana Stanisława po tym za żyta wziąwszy z owsnego y rzekłem do Pana Iwanickiego że mam to żyto ktorem pożyczył u Waszci na co mi tak powiedział że niech tam będzie u Was do ktorego czasu tak sobie czas upatrzcie abyście go omłocili na tym dopomocy dam człowieka do młocki po tym zymłóciłem go z dwukopy y namłóciło się kor. 2. A po tym powiedziałem że to żyto wymłóciłem y przy tym stała Maryanna Potokowa [Potokowa] y Jędrek Drabina [Drabina].\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Martini Prox. 1724 [10 XI 1724].\n"
            "Na instancyą Stanisława Brzezina [Brzezin] Młynarza Podmieyskiego wysłuchana iest inkwizycya.\n"
            "Uciwa Tomaszowa Jancorkowa [Jancorkowa] tacto pectore hac formalia recognovit: iż ia siedząc na rynku przyszedłszy stara dorina rzekła przedemną żem ia miała kankę kilkuo a tylko mi się z tego stało dwoie albo słyszałam od kowalki że zabiła Młynarka kankę y tę kankę miała mieć w domu swym.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między N. Lachmanem Ayzykowiczem [Lachman Ayzykowicz] Aktorem a Pozwanym Stanisławem Balassą [Balasa] Winiarzem oto ratione długu zł 39 gr 20 y piły Maryanny Bednarki [Bednarka] Pozwany przyznaie długu zł 15 gr 19 a o zł 24 gr 3 sprzecza o piłę zaś pozwany powiada że ią ukradziono..."
        ),
        "uwagi": "Dokończenie wyroku między Lachmanem Ayzykowiczem a Stanisławem Balasą przechodzi na fol. 175r (skan #355).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 355,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 175r (pag. 175)",
        "data_rok": "1724",
        "data_szczegolowa": "10 XI – 15 XI 1724",
        "kategoria": "Wyroki cywilne i protestacje",
        "osoby_i_podmioty": "Lachman Ayzykowicz [Lachman Ayzykowicz]; Stanisław Balasa [Balasa]; Maryanna Bednarka [Bednarka]; Stanisławowa Reliankowa [Reliankowa]; Kudrelikowa [Kudrelikowa]; Stanisław Brzezin [Brzezin]; Paweł Kudrelik [Kudrelik]; Błażejowski [Błażejowski]; Berek Baruchowicz [Berek Baruchowicz]",
        "kwoty_podatki": "zł 15 gr 19; zł 24 gr 3",
        "opis_pozycji": "Cztery wpisy z 10–15 XI 1724 r.: 1) dokończenie dekretu dla [Lachman Ayzykowicz] przeciw [Stanisław Balasa] (spłata zł 15 gr 19 po jarmarku, przysięga pozwanego na zł 24 gr 3 oraz oddanie piły [Maryanna Bednarka]); 2) zeznanie [Stanisławowa Reliankowa] z instancji młynarza o słowach [Kudrelikowa] w sprawie kaczek; 3) wyrok w sprawie [Stanisław Brzezin] z małżonką przeciw [Kudrelikowa] o posądzenie o kradzież kaczek — 1 dzień więzienia za kłótkę i deprekacja przy sąsiadach; 4) 15 XI 1724 (Feria 4ta post Festum S. Martini): początek protestacji przeciw niewiernemu [Berek Baruchowicz] o zatrzymanie pieniędzy na rynku i zniewagę.",
        "transkrypcja": (
            "Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany oddał Aktorowi zł Nro 15 gr 19 w poniedziałek nazaiutrz po Jarmarku a o sprzeczne zaś zł 24 gr 3 ma pozwany z małżonką swą przysiąc od dnia dzisieyszego za tydzień o piłę ktorą ukradziono aby pozwany uspokoił Maryannę Bednarkę [Bednarka] za niedziel dwie albo piłę zastać oddał albo pieniędzmi zapłacił y koszta Aktorowi aby pozwany wrócił. Sub Eodem Actu.\n\n"
            "Uciwa Stanisławowa Reliankowa [Reliankowa] tacto pectore hac formalia recognovit: iż ia tom słyszała od Kudrelikowey [Kudrelikowa] alom z daleka stała bliżey była Ballasina ale chociaż z daleka swoie uszy słyszałam że mówiła Kudrelikowa ze mi tylko od siedmiorga kaczek zostało dwoie a młynarka mi ich poradła. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między P. Stanisławem Brzezinem Młynarzem Podmieyskim [Brzezin] Aktorem a Pozwaną Kudrelikową [Kudrelikowa] oto ratione zniewagi Aktorowey Małżonki okaczki że ich okradła iakosz w inkwizycyi się pokazało że tylko publice w dzień wolny to zniewagę robiła do ktory się kaczki Pan Błażejowski [Błażejowski] przyznał. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie pozwanej aby to iż sławę posiła na więzienie na dzień ieden y kosztami wrócić Aktorowi aby wróciła za to iż nie dokazała Aktorowi y Małżonce iego iako by ich kaczki pobiła z więzienia zaś nie wynidzie aż odda koszta Aktorowi po wyściu aby deprekacyą uczyniła przy sąsiadach w domu ich.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum Sancti Martini Prox. 1724 Ano [15 XI 1724].\n"
            "Przed tymże Urzędem solennie przyszedłszy protestował się przeciwko Niewiernemu Berkowi Baruchowiczowi [Berek Baruchowicz] iż on daiąc ono po trzy kroc razy na rynku pod wozem za wołow powieci ktorych pieniędzy zuchwali przy tym po do krotki zaś zotrzymiał tam takiemi..."
        ),
        "uwagi": "Paginacja 175 u góry i u dołu. Dokończenie protestacji przechodzi na fol. 175v (skan #356).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 356,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 175v",
        "data_rok": "1724",
        "data_szczegolowa": "15 XI – 20 XI 1724",
        "kategoria": "Taksacje, kontumacje i inkwizycje",
        "osoby_i_podmioty": "Stanisław Balasa [Balasa]; Kielman [Kielman]; Jakub Zysk [Zysk]; Stanisław Biegaj [Biegaj]; Wojciech Jardzyk [Jardzyk]; Stanisław Relianek [Relianek]; Piotr Chrapowicki [Chrapowicki]; Jan Kępa [Jan Kępa]; Karczmarz z Budzynia [Karczmarz z Budzynia]; Ewa Bartoszowa Młynarczykowa [Młynarczykowa]",
        "kwoty_podatki": "zł 39 gr 20; zł 18",
        "opis_pozycji": "Cztery wpisy z 15–20 XI 1724 r.: 1) dokończenie manifestacji o podkasaną suknię; 2) taksacja krowy [Stanisław Balasa] zajętej z dekretu dla niewiernego [Kielman] za dług zł 39 gr 20 (wyceniona na zł 18 przez deputowanych [Jakub Zysk], [Stanisław Biegaj], [Wojciech Jardzyk] i [Stanisław Relianek]); 3) kontumacja na instancję ks. [Piotr Chrapowicki], kaznodziei konwentu kraśnickiego, przeciw [Jan Kępa] o nieposłuszeństwo dekretowi (kara 3 dni więzienia); 4) ok. 20 XI 1724 (Feria post Festum S. Elisabethae): początek inkwizycji na instancję niewiernego [Karczmarz z Budzynia] — zeznanie wdowy [Ewa Bartoszowa Młynarczykowa] o wyjeździe karczmarza do dworu z pieniędzmi.",
        "transkrypcja": (
            "...rano według dekretu a stanąwszy manifestacyą uczynił na ktorą manifestacyą podskoczywszy się z nim to mi powiedział a teraz podiąwszy swą suknię tarł swoią manifestacyą tam tym. Sub Eodem Actu.\n\n"
            "Taxa krowy U. Stanisława Balassy [Balasa] z dekretu naznaczonego aby oddał Niewiernemu Kielmanowi [Kielman] dług zł 39 gr 20 sprzecznych y przyznanych że zaś według dekretu nie oddał więc Urząd kazał otaxować na ktorą taxę byli deputowani z Urzędu Sław. Jakub Zysko [Zysk] Uciwi Stan. Biegay [Biegaj] Woyciech Jardzyk [Jardzyk] Stanisław Relianek [Relianek] ktorą krowę otaxowali zł Nro 18 gdyż ta krowa była stara y zębów żadnego nie miała a do tego wzrostu niewielkiego była.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Imci Xiędza Piotra Chrapowickiego [Chrapowicki] Kaznodziei Konwentu Kanonikow Regularnych Lateraneńskich Konwentu Krasnickiego wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "Będąc przypozwany Uciwy Jan Kępa [Jan Kępa] trzema pozwami do Akt nie stanął pro pospositione decreti decernitur poena in personam ipsius aby więzienia trzy dni siedział z ktorego nie wynidzie aż według dekretu satisfactionem uczyni.\n\n"
            "Actum Coram Officio Advocatiali Feria post Festum S. Elisabethae Pro. 1724 Ano [ok. 20 XI 1724].\n"
            "Na instancyą Niewiernego Karczmarza z Budzynia [Karczmarz z Budzynia] wysłuchana iest inkwizycya.\n"
            "1mus Testis Ewa Bartoszowa Młynarczykowa [Młynarczykowa] Wdowa sub juramento hac formalia recognovit: iż ia przyszedłszy do karczmy po drodze w tym karczmarz ubierał się do dwora y pieniądze przy mnie wyniosł y liczył sobie ich tego nie wiem wiele ich miał y do tego wziął samey parobka na..."
        ),
        "uwagi": "Dalszy ciąg zeznania Ewy Bartoszowej Młynarczykowej przechodzi na fol. 176r (skan #357).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 357,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 176r (pag. 176)",
        "data_rok": "1724",
        "data_szczegolowa": "22 XI 1724",
        "kategoria": "Dekrety karne i protestacje",
        "osoby_i_podmioty": "Ewa Bartoszowa Młynarczykowa [Młynarczykowa]; Karczmarz z Budzynia [Karczmarz z Budzynia]; Stanisław Biegaj [Biegaj]; Wojciech Koza [Koza]; Maryanna Trojczakówna [Trojczakówna]; Wolakowa Wdowa [Wolakowa Wdowa]; Piotr Wolak [Wolak]; Jędrzej Mrozowski [Mrozowski]",
        "kwoty_podatki": "zł 4 gr 15; zł 1 gr 19",
        "opis_pozycji": "Trzy wpisy z 22 XI 1724 r.: 1) dokończenie zeznania [Ewa Bartoszowa Młynarczykowa] o napaści żołnierzy na [Karczmarz z Budzynia] jadącego do dworu; 2) 22 XI 1724 (Feria 4ta ante Festum S. Catharinae): wyrok w sprawie [Stanisław Biegaj] przeciw [Wojciech Koza] z małżonką o zniewagę złodziejską zmarłego ojca (wzmianka o służbie u kapitana i u [Maryanna Trojczakówna]) — kara 3 dni więzienia, przeprosiny przy sąsiadach, 2 Msze św. za duszę zmarłego oraz rozliczenie służby [Maryanna Trojczakówna] (zł 4 gr 15 i zł 1 gr 19 na parę trzewików); 3) protestacja wdowy [Wolakowa Wdowa] (z synem [Piotr Wolak]) przeciw [Jędrzej Mrozowski] o pobicie syna na zaręczynach.",
        "transkrypcja": (
            "...koniu do Miasta wybierając się do Miasta przyiechali ludzie aż począł żołnierz niewielkiego wzrostu począł mówić do niego Karczmarza ty Żydzie czemu do dwora nie idziesz po tym ledwo te słowa wymówiwszy kanczukiem po nim pojechał do drugiego żołnierza a drugie wozy ze wsi pojechali widziawszy Żyda że sprawiedliwości nie miał uderzył mnie po plecach w tym ia z karczmy poszłam y do domu.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Catharinae Proxima 1724 Ano [22 XI 1724].\n"
            "W sprawie y Akcyi między U. Stanisławem Biegayem [Biegaj] Aktorem a Pozwanym U. Woy. Kozą [Koza] y Małżonką iego oto ratione zniewagi Aktora naprzód że mu zadał pozwany Aktorowi że niewierny nie poczciwego tylko albo złodzieia albo kurwy indzież y jego oyca nieboszczyka że go zobaczyli w bramie za to że służył u pana kapitana za gospodynią zborze mu porabiał tudzież Maryanny Troyczakowney [Trojczakówna] ktora była osadzona w więzieniu z mowy pozwanych ktorą wyręczył Aktor iako żonę żony swoiey y one do tych czas trzyma u siebie według nakazania sądu. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie pozwanemu aby za tę zniewagę Aktora pozwany więzienia trzy dni siedział po wyściu zaś z więzienia aby go przeprosił w domu iego przy sąsiadach godnych za niesłuszne zaś gadanie o zmarłym rodzicu Aktora aby dał na dwie Msze swięte za duszę iego zaś Maryannie Troyczakowney [Trojczakówna] aby zapłacił za inny co roku iako się zgodzili z nią za zł 10 na rok cały więc wytrąciwszy za czas przeszły należy zł 4 gr 15 zapłacić zł 1 gr 19 trzewikow parę teyże sąd uważa koszta prawne aby pozwany Aktorowi wrocił. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwa Wolakowa Wdowa [Wolakowa Wdowa] solennie się protestowała przeciw Jędrzeiowi [Mrozowski] iż ona posłała syna swego Piotra [Piotr Wolak] y z córką małżonką Antoniego Mrozowskiego [Mrozowski] ktora była u nich dla chałasow od niego zagnita syn przyszedłszy protestantki y siostry swey..."
        ),
        "uwagi": "Paginacja 176 u góry i u dołu. Wyrok zasądzający 2 Msze św. za znieważenie pamięci zmarłego ojca Stanisława Biegaja. Protestacja Wolakowej przechodzi na fol. 176v (skan #358).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 358,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 176v",
        "data_rok": "1724",
        "data_szczegolowa": "22 XI – 1 XII 1724",
        "kategoria": "Kontumacje i protestacje",
        "osoby_i_podmioty": "Jędrzej Mrozowski [Mrozowski]; Piotr Wolak [Piotr Wolak]; Józef Zdyb [Zdyb]; Lewko Abramowicz [Lewko Abramowicz]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Chordejowski [Chordejowski]",
        "kwoty_podatki": "grzywien 2",
        "opis_pozycji": "Cztery wpisy z 22 XI – 1 XII 1724 r.: 1) dokończenie protestacji o pobiciu [Piotr Wolak] w nos przez [Jędrzej Mrozowski]; 2) 24 XI 1724 (Feria 6ta ante Festum S. Catharinae): kontumacja [Józef Zdyb] na pozew niewiernego [Lewko Abramowicz] (2 dni więzienia i 2 grzywny); 3) 27 XI 1724 (Feria 2da ante Festum S. Andreae): protestacja sław. [Szymon Stankiewicz] przeciw [Jan Chordejowski] o najście domu w towarzystwie żony i podbicie lewego oka; 4) druga protestacja [Szymon Stankiewicz] o obelgę w niedzielę przy wyjściu z kościoła Św. Ducha ('ty psie bracie... burmistrzem został, coś szkołę żydowską postawił w mieście').",
        "transkrypcja": (
            "...w tym chciał żonę swą bić przy oczach brata iey brat się odezwał do niego także y strony dziecięcia poczęli mówić onże skoczywszy do syna protestantki wywrocił na ziemię w nos pięścią uderzył aż go krew oblała y nogą kolanem w bok uderzył.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Catharinae Proxima 1724 Ano [24 XI 1724].\n"
            "Będąc przypozwany U. Jozef Zdyb [Zdyb] trzema pozwami od Niewiernego Lewka Abramowicza [Lewko Abramowicz] a nie stawił się Contumax in cuius contumacionem decernitur poena więzienia dwa dni siedzieć y grzywien dwie per medium parti et Judicio.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Andreae Prox. 1724 Ano [27 XI 1724].\n"
            "Przed tymże Urzędem Sławetny Szymon Stankiewicz [Szymon Stankiewicz] personaliter stanąwszy solennie się protestował przeciw Janowi Chordejowskiemu [Chordejowski] iż on w dom protestanta przyszedłszy małżonkę protestanta w domu ich własnych w gębie uderzył y oko lewe z tego uderzenia podpił ktore iest sine y krwią zaszłe. Sub Eodem Actu.\n\n"
            "Tenże przeciw wyżey wyrażonemu powtore protestował się o publikę swoią idąc w dzień niedzielny z kościoła od Świętego Ducha publice wołała nań ty psie bracie niegodzienś był mego dziecięcia na rękach nosić lepiej ci było nosić psa niż moie dziecię za co burmistrzem został coś szkołę żydowską postawił w mieście y cokolwiek ślina mogła słow nieuczciwych do gęby przywieść to wszystko wynurzyła y publicznie wołała na co protestant ma swiadectwo tak wiela.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Andreae Ap. Proxima 1724 [1 XII 1724]."
        ),
        "uwagi": "Nadzwyczaj cenna wzmianka w obeldze sąsiedzkiej o roli burmistrza Szymona Stankiewicza przy postawieniu szkoły żydowskiej w Kraśniku.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 359,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 177r (pag. 177)",
        "data_rok": "1724",
        "data_szczegolowa": "1 XII 1724",
        "kategoria": "Protestacje i obdukcje",
        "osoby_i_podmioty": "Jan Grymuza [Grymuza]; Kazimierz Trochowicz [Trochowicz]; Mikołaj Okoń [Okoń]; Adamowa Płownikowa [Płownikowa]; Mikołaj Nowaczyk [Nowaczyk]; Wojciech Wolarczyk [Wolarczyk]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 1 XII 1724 r.: 1) protestacja sław. [Jan Grymuza] z małżonką i [Kazimierz Trochowicz] z córką przeciw ławnikowi [Mikołaj Okoń] o publiczne wyzwiska ('kurwo') na drodze i porwanie córki za głowę; 2) dodatkowa protestacja [Jan Grymuza] przeciw [Mikołaj Okoń] o wyzwiska złodziejskie mimo wcześniejszego dekretu; 3) protestacja uczciwej [Adamowa Płownikowa] przeciw [Mikołaj Nowaczyk] o nocne najście około północy, rozbicie pieca i uderzenie pługiem w głowę, gębie i ręce; 4) początek protestacji [Wojciech Wolarczyk] przeciw [Mikołaj Nowaczyk] o najście z groźbą podpalenia chałupy.",
        "transkrypcja": (
            "Personaliter stanąwszy Sław. Jan Grymuza [Grymuza] y z Małżonką y z Kazimierzem Trochowiczem [Trochowicz] solennie się protestował przeciw Sław. Mikołaiowi Okoniowi [Okoń] iż na publiczney drodze zetknąwszy z córką protestanta onże rzekł ty kurwo w tym słowo od słowa poczęli się za to słowo wadzić a małżonka idąc także do domu zadney okazyi nie daiąc hałas przyszedłszy ktory córkę za głowę pochwyciwszy za głowę rozczepili ktorey protestanta córka pobiegła rozczepiona do domu. Sub Eodem Actu.\n\n"
            "Tenże iterum protestował się przeciw temuż iż on mu zadał złodzieystwo lubo prawda że on był poszedł z protestantem ale na to iest dekret y wadia iako wszystko z nich uspokoił. Sub Eodem Actu.\n\n"
            "Przed Urzędem solennie przyszedłszy protestowała się Uciwa Adamowa Płownikowa [Płownikowa] przeciw Mikołaiowi Nowaczykowi [Nowaczyk] ktory w nocy iusz około północy przyszedłszy do domu iey na iey syna koszulę podarł ktory prezentowała po tym ułomawszy sztachet zerdzi piec okrutny protestanki rozbił y chciał przez gwałt do izby wleść co mu przeszkadzałam broniąc aby się złego większy hałas nie stał pług leżący pod ścianą na protestankę obalił ktory pług oną w głowę uderzył aż o ziemię padła y oną w gębę na prawey stronie podłe samego nozdrza rozbił y w rękę prawą na łokciu także ranę uczynił. Sub Eodem Actu.\n\n"
            "Woyciech Wolarczyk [Wolarczyk] przeciw temuż protestował się nie przyszedłszy do domu powtore w domie hałasy czynił y mówił przeciw niemu ty psie ty skurwysynu y co ślina mu do gęby przyniosła..."
        ),
        "uwagi": "Paginacja 177 u góry i u dołu. Dokończenie protestacji Wojciecha Wolarczyka przechodzi na fol. 177v (skan #360).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 360,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 177v",
        "data_rok": "1724",
        "data_szczegolowa": "4 XII 1724",
        "kategoria": "Inkwizycje i wyroki",
        "osoby_i_podmioty": "Wojciech Wolarczyk [Wolarczyk]; Józefowa Macałowa [Macałowa]; Matyjasz Maruszczyk [Maruszczyk]; Szymon Stankiewicz [Szymon Stankiewicz]; Szymon Rzemieślnik [Rzemieślnik]; Janowa Chordejowska [Chordejowska]; Wolakowa Wdowa [Wolakowa Wdowa]; Antoni Mrozowski [Mrozowski]",
        "kwoty_podatki": "zł 30; zł 15; zł 9; zł 6 gr 15",
        "opis_pozycji": "Cztery wpisy z 4 XII 1724 r. (Feria 2da ante Festum S. Nicolai): 1) dokończenie protestacji [Wojciech Wolarczyk] (o poparzonych rękach przy obronie przed spaleniem chałupy); 2) dylacja dla [Józefowa Macałowa] przeciw [Matyjasz Maruszczyk] o pobicie dziewczyny przez dzieci; 3) inkwizycja burmistrza [Szymon Stankiewicz] — [Szymon Rzemieślnik] (Łomnicki) zeznaje o pójściu od kościoła Św. Ducha za [Janowa Chordejowska], która wyzywała burmistrza aż do domu; 4) wyrok w sprawie [Wolakowa Wdowa] z synem przeciw [Antoni Mrozowski] o dług zł 30 (spłacono zł 15, reszta zł 15 w dwóch ratach po zł 9 i zł 6 gr 15) oraz 3 dni więzienia i przeproszenie matki za pobicie powódki.",
        "transkrypcja": (
            "...wołał na protestanta y gdyby chałupy nie spalił broniąc protestant ręce mu poparzył.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Nicolai Proxima 1724 Ano [4 XII 1724].\n"
            "W sprawie y Akcyi między U. Wdową Macałową [Macałowa] Aktorką a Pozwanym Matyaszem Maruszczykiem [Maruszczyk] oto ratione pobicia dziewczyny przez dzieci ich między sobą iako się pozwany przyznał sam do tego że dziewczynę uderzył pięścią czyli trzy tylę razy daie się dylacyi obuma stronom do poniedziałku blisko przyszłego aby swiadectwo stawiły. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Szymona Stankiewicza [Szymon Stankiewicz] B. wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Pan Szymon Łomnicki [Rzemieślnik] tacto pectore hac formalia recognovit: iż ia idąc z kościoła od Swiętego Ducha po iedney stronie Sław. Szymon Stankiewicz a po drugiey tam się swarła na Szymona Stankiewicza Janowa Chordejowska [Chordejowska] aż iey przyszedł Sław. Szymon Stankiewicz do domu W. Koła tylko tym tylko słyszał że rzekła przeciw Sław. Szymonowi Stankiewiczowi aż do bramy więcey nie słyszałem. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między U. Wolakową Wdową [Wolakowa Wdowa] y Synem iey Aktorami a Pozwanym Uciwym Antonim Mrozowskim [Mrozowski] oto ratione pobicia Aktorki y Matki Małżonki iego y o dług zł 30 Aktor pozwany przyznaie że oddał złotych 15 restat ieszcze zł 15 gr 15. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany oddał ten dług na dwie racie po Św. Trzech Krolach nazaiutrz aby oddał zł 9 drugą zaś ratę aby oddał na Srodopoście zł 6 gr 15 o pobicie zaś Aktorki aby więzienia trzy dni siedział y matkę publice aby przeprosił godnemi ludźmi y koszta prawne Aktorowi oddał. Vadia napotym in quantum by się ważył pozwany onże albo iaką publikę albo zniewagę Aktorom uczynić powinien będzie siedzieć więzienia tydzień."
        ),
        "uwagi": "Zakończenie sprawy wdowy Wolakowej z Antonim Mrozowskim; dalszy ciąg inkwizycji Szymona Stankiewicza na fol. 178r (skan #361).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 361,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 178r (pag. 178)",
        "data_rok": "1724",
        "data_szczegolowa": "4 XII 1724",
        "kategoria": "Inkwizycje i nieruchomości",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Józefowa Macałowa [Macałowa]; Janowa Chordejowska [Chordejowska]; Jan Chordejowski [Chordejowski]; Jan Barankowicz [Barankowicz]; Laybuś Markowicz Chayko [Laybuś Markowicz Chayko]; Szymon Jankowicz [Szymon Jankowicz]; Jan Kowalik [Kowalik]; Berek Chayko [Berek Chayko]",
        "kwoty_podatki": "zł 10; zł 20; zł 30",
        "opis_pozycji": "Trzy wpisy z 4 XII 1724 r.: 1) zeznanie drugiego świadka [Józefowa Macałowa] w inkwizycji [Szymon Stankiewicz] o obelgach [Janowa Chordejowska] w rynku ('idzie moskiewski chodak', 'przechrztę żydowską sobie bułanią kazał postawić'); 2) protestacja [Szymon Stankiewicz] przeciw [Jan Chordejowski] o próbę zaprzania się publicznej zniewagi przez żonę za czasów [Jan Barankowicz]; 3) wymierzenie i intromisja ogródka kowalikowskiego na rzecz niewiernego [Laybuś Markowicz Chayko] między miedzami [Szymon Jankowicz] i drogą od łaźni żydowskiej do młyna miejskiego (dług zł 20 po Żydzie [Jan Kowalik] z dopłatą zł 10, wymiary: 112 łokci od drogi, 62 łokcie od winiarni [Berek Chayko], 35 łokci wszerz).",
        "transkrypcja": (
            "Item na instancyą Sław. Szymona Stankiewicza [Szymon Stankiewicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "2dus Testis U. Jozefowa Macałowa [Macałowa] Wdowa sub juramento hac formalia recognovit: iż przyszła na rynek Sław. Szymona Stankiewicza małżonka te słowa mówiła Janowa Chordejowska [Chordejowska] na nią że idzie moskiewski chodak po tym iusz szedł syn tego nie pamiętam z kim mówiła znowu przeciw niemu idzie przechrzta żydowską sobie bułanią kazał postawić. Sub Eodem Actu.\n\n"
            "Tenże protestował się iż się przed nim przyznał Sław. Jan Chordejowski [Chordejowski] przed tym że nie ma z siebie tego aktora ani tey publiki ktorą iego małżonka uczyniła tylko z Sław. P. Barankowicza [Barankowicz] Bur. przeszłego. Sub Eodem Actu.\n\n"
            "Na instancyą Niewiernego Laybusia Markowicza Chayki [Laybuś Markowicz Chayko] descendował Urząd Oboygą na wymierzenie y oddanie Ogrodka nazwanego Kowalikowski leżącego między miedzami Ogrodka Szymona Jankowicza [Szymon Jankowicz] z iedney strony z drugiey strony publiczney drogi idącey od łaźni żydowskiey do Młyna Mieyskiego ktory to ogrodek na dwoie rozdzielony iedną połowę Zoruchowey długu drugą zaś połowę w długu w złotych 10 a ostatek dopłacił U. Janowi Kowalikowi [Kowalik] y Małżonce iego kosztow zł 10 co uczyni wszystkiey summy zł 30 tenże Urząd kazał wymierzyć przy sobie tenże Ogrodek po iedney stronie od rzeki drogi wzdłuż iest go łokci Nro 112 po drugiey stronie rzeki wzdłuż od Winiarni Berka Chayki [Berek Chayko] łokci Nro 62 wszerz zaś łokci od miedzy do drogi publiczney 35 rzeki idącey między tymi kawałki y z dołem łokci 18."
        ),
        "uwagi": "Paginacja 178 u góry i u dołu. Bardzo precyzyjny pomiar geodezyjny ogrodu kowalikowskiego nad rzeką przy młynie miejskim i winiarni Berka Chayki.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 362,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 178v",
        "data_rok": "1724",
        "data_szczegolowa": "4 XII 1724",
        "kategoria": "Inkwizycje i bójki",
        "osoby_i_podmioty": "Paweł Mazurek [Mazurek]; Jan Posorub [Posorub]; Starowski [Starowski]; Marcin Zdyb [Zdyb]; Franek Jardzyk [Jardzyk]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Inkwizycja z instancji [Paweł Mazurek] w sprawie nocnej bójki z kidaczami (pobiciem żony z podbitym okiem i skargi do wójta): 1) [Jan Posorub] zeznaje o powrocie od pana [Starowski] z Brzozówki około północy i napotkaniu Mazurka pod lipą bijącego się z kidaczową; 2) [Marcin Zdyb] zeznaje o wybiegu z dziewką [Franek Jardzyk] z ogrodu koporowskiego około północy i pogoni za uciekającą przez płot kidaczową.",
        "transkrypcja": (
            "Na instancyą Pawła Mazurka [Mazurek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Jan Posorub [Posorub] sub juramento hac formalia recognovit: iż ia będąc najęty od Pana Starowskiego [Starowski] abym odwoził iego panią do Brzozowey y tam iak powróciliśmy nazad w nocy Pan Starowski mi mówił abym u niego przenocował iam do domu poszedł nocować nie chciał w tym idąc do domu w nocy iusz blisko północy aż pod lipą stał Mazurek [Mazurek] z kidaczową obłapili go w poły a oni ią za szyię szanowali się nie mogłem ich przechodzić musiałem iść do domu a oni się zostali a tamże co się działo w roku 1728.\n"
            "Tenże powtóre zeznał przeciw temuż iż siekierą gonił córkę kidaczową y w gębę iey dał w domu iego to się działo.\n"
            "Tenże po trzecie zeznał iż się przyszedł skarżyć do Pana Woyta aż kidacz corka y syn do Pana Woyta na Mazurka o pobicie żony iego to iey oko podbił prosząc o sprawiedliwość y na mnie naprawił Mazurkow ze Stróży aby mnie pobili iako y pobili proszę Waszci aby go wsadzić Pan Woyt się pytał gdzie on iest co powiedział kidacz że pijany po tym Pan Woyt do jutra kazał zaczekać aż się wyszumia iutro pośli po niego to się wyrozumie zkąd okazya y za co ich pobili kidacz zaś prosił Pana Woyta aby go spytał żony iego kto iey oczy po podbijał Pan Woyt zaś posłał mnie do niego aby przyszedł do niego to odpowiedział że nie poydę bom bardzo słaby.\n"
            "2dus Testis U. Marcin Zdyb [Zdyb] sub juramento recognovit: iż ia zastałem w nocy blisko północka z dziewką Franka Jardzyka [Jardzyk] co oni wybiegli z sobą z ogroda koporowskiego z pod Wierzby my się lękli rozumieliśmy że wilcy po tym biegliśmy za niemi aż my dogonili kidaczową a on uciekł przez płot po tym zaś oni minąwszy a on znowu wylazł z płota do niey..."
        ),
        "uwagi": "Wpis zawiera wyraźnie dopisany z boku błędny rok 1728 w zeznaniu, choć cała karta i ciąg dalszy należą do grudnia 1724 r. Dalsze zeznania na fol. 179r (skan #363).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 363,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 179r (pag. 179)",
        "data_rok": "1724",
        "data_szczegolowa": "4 XII 1724",
        "kategoria": "Inkwizycje i obyczajowość",
        "osoby_i_podmioty": "Marcin Zdyb [Zdyb]; Matyjasz Łyś [Łyś]; Marcin Kuślak [Kuślak]; Franek Jardzyk [Jardzyk]; Paweł Mazurek [Mazurek]; Bartosz Zdyb [Zdyb]; Michał Welak [Welak]; Matyjasz Truskawa [Truskawa]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Kontynuacja zeznań świadków w sprawie [Paweł Mazurek] i kidaczowej: 1) dokończenie zeznania [Marcin Zdyb] (z młodym [Matyjasz Łyś] widzieli parę pod gruszą u Zyskowskiego); 3) [Marcin Kuślak] (idąc w nocy po lekarstwo dla chorej żony, gonił parę spod stodoły aż do Żydów); 4) [Franek Jardzyk] (widział parę na piwie w stodole i na mieście oraz zakrwawioną dziewczynę pobitą przez Mazurka); 5) [Bartosz Zdyb], [Michał Welak] i [Matyjasz Truskawa] potwierdzający ich częste schadzki i picie w mieście.",
        "transkrypcja": (
            "...powtóre zeznał iż w nocy także ze mną idąc z Matyaszem Łysiem [Łyś] szwagrem swym toż my widzieli że stali pod gruszą tam Zyskowskiego y tak wielokrotnie widziałem że z wody do gospody nie szedł to po niej wstąpił y z sobą do Miasta razem z Miasta także razem z sobą.\n"
            "3tius Testis U. Marcin Kuślak [Kuślak] sub juramento recognovit: iż w nocy idąc iusz było ze dwie albo trzeciy godziny w noc po dla swey żony chorey tom się spotkał pod stodołą tegoż ziemi o dwóch minutach w mescam się zaś o trzy niż godzinie nimym się do kazał do Żydow szedł nazad ażem ich dogonił dował upytać z bliska od tego mieysca gdziem ich spotkał na starey dworo ledwo iak mnie postrzegli ona pobiegła za swoią chałupę on także za swoią chałupę y tak wiele razy widziałem iak w gospodzie co z sobą pijali tak się z sobą wodzili.\n"
            "4tus Testis U. Fran. Jardzyk [Jardzyk] recognovit: iż w nocy sam raz kury piały czy ze młyna idąc czyli z Miasta tom ich spotkał pod Cwiklińskiego stodołą bywała na piwie cicha Tokaria także y w mieście widziałem ich na noc co z sobą pijali y do chałupy po nich wstępował.\n"
            "powtóre zeznał że widziałem skrwawioną dziewczynę krew na niej płynęła do swego oyca co ty pobił Mazurek [Mazurek] pytał o co odpowiedziała że mnie Mazurek pobił tam sobie na drodze na ten czas czasu.\n"
            "5tus Testis U. Bartosz Zdyb [Zdyb] że widziałem ich po kilka razy że do izby wstępował y w mieście często gęsto we dnie tak w nocy że z sobą pijali y z sobą chodzili.\n"
            "6tus Testis Michał Welak [Welak] hac similia recognovit.\n"
            "7mus Testis U. Matyasz Zięć Truskawin [Truskawa] similia recognovit."
        ),
        "uwagi": "Paginacja 179 u góry i u dołu. Siedmiu świadków potwierdzających nocne schadzki i bójkę.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 364,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 179v",
        "data_rok": "1724",
        "data_szczegolowa": "11 XII 1724",
        "kategoria": "Inkwizycje i bójki",
        "osoby_i_podmioty": "Jan Poradzka [Poradzka]; Paweł Sępnik [Sępnik]; Poniatowski [Poniatowski]; Wojciech Pyzik [Pyzik]; Szymon Stankiewicz [Szymon Stankiewicz]; Michał Żminda [Żminda]; Jan Chordejowski [Chordejowski]",
        "kwoty_podatki": "zł 5 gr 15",
        "opis_pozycji": "Dwa wpisy z 11 XII 1724 r. (Feria 2da post Festum B.M.V. Immaculatae Conceptionis): 1) inkwizycja z instancji pracowitego [Jan Poradzka] ze wsi Rudnik — pracowity [Paweł Sępnik] ze wsi Szydłowa zeznaje o bójce chłopów w Wilkołazach, gdzie [Wojciech Pyzik] wyrwał woreczek z pieniędzmi (zł 5 gr 15) synowi pana [Poniatowski] i uderzył go w gębę; 2) inkwizycja burmistrza [Szymon Stankiewicz] — sław. [Michał Żminda] zeznaje o wyjściu z kościoła Św. Ducha, gdy żona [Jan Chordejowski] goniła za burmistrzem od bramy aż w rynek z obelgami ('ty stary złodzieju... lepiej ci było psa za ogon wodzić').",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da post Festum Beatissimae Mariae Virginis Immaculatae Conceptionis Proxima 1724 Ano [11 XII 1724].\n"
            "Na instancyą Pracowitego Jana Poradzki [Poradzka] ze wsi Rudnik wysłuchana iest inkwizycya.\n"
            "1mus Testis Pracowity Paweł Sępnik [Sępnik] ze wsi Szydłowa sub juramento recognovit: iż ia na ten czas będąc w Wilkołazie kiedy się Wilkołazcy chłopi bili po tym pieniądze wypadły chłopu z rąk podnosił Pana Poniatowskiego [Poniatowski] syn ia widząc iż on te pieniądze podniosł szedłem za nim y myślałem sobie azą się mnie tych pieniędzy co dostanie te pieniądze były we zgrzebnym woreczku w biegszy Woyciech Pyzik [Pyzik] brat koszykow te pieniądze wydarł synowi Pana Poniatowskiego y dał mu dwa razy w gębę z tego tumultu z ktory wsi Wilkołazanie z Raminga zebrali po plecach ktorych pieniędzy było złotych Nro 5 gr 15. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Szymona Stankiewicza [Szymon Stankiewicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Michał Zminda [Żminda] tacto pectore recognovit: idąc z kościoła od Swiętego Ducha tego nie wiem czy szła od Swiętego Ducha kościoła czyli z domu Sław. Jana Chordejowskiego [Chordejowski] małżonka idąc za nim wołała ty złodzieju psie niebieszczę u kurwy do mego męża zdychał coś go z czapki otruł y oczy mu popodbijał lepiey ci było psa za ogon wodzić niż moie dziecię na rękach swych tego było po kilka razy y inszych słow nieuczciwych od Bramy aż w rynek wołała czego nie uważałem, ten zaś słyszał że Sław. Szymon mówił idź ty picy flaku idź sobie lepiey flaki tkać. Sub Eodem Actu."
        ),
        "uwagi": "Barwne relacje z bójki chłopskiej w Wilkołazach oraz kłótni małżonki ławnika Chordejowskiego z burmistrzem Stankiewiczem na trasie od kościoła Św. Ducha do rynku.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 365,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 180r (pag. 180)",
        "data_rok": "1724",
        "data_szczegolowa": "11 XII – 13 XII 1724",
        "kategoria": "Szkody polne i wyroki",
        "osoby_i_podmioty": "Andrzej Boguta [Boguta]; Marcin Tarasowicz [Tarasowicz]; Jakub Tokarz [Tokarz]; Maryanna Tokarzowa [Tokarzowa]; Jan Taraszek [Taraszek]; Andrzej Sadowski [Sadowski]; Jakub Zysk [Zysk]; Stanisław Relianek [Relianek]; Boruchowa [Boruchowa]; Mazurek [Mazurek]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Chordejowski [Chordejowski]",
        "kwoty_podatki": "1 kopa tatarki",
        "opis_pozycji": "Trzy wpisy z 11–13 XII 1724 r.: 1) wyrok w sprawie [Andrzej Boguta] przeciw [Marcin Tarasowicz], [Jakub Tokarz], [Maryanna Tokarzowa] i [Jan Taraszek] o szkodę w tatarce oszacowaną na kopę przez [Andrzej Sadowski] i [Jakub Zysk] (nakaz oddania kopy tatarki bez odwłoki); 2) 13 XII 1724 (ipso Festo S. Luciae): zeznanie [Stanisław Relianek] o pobiciu [Mazurek] przez żonę [Boruchowa] na polach z pod Kumina i rąbaniu drzewa za ścianą przez jej męża; 3) początek wyroku w sprawie burmistrza i cechmistrza [Szymon Stankiewicz] z małżonką przeciw ławnikowi [Jan Chordejowski] z małżonką o wzajemne pobicie i obelgi od kościoła Św. Ducha.",
        "transkrypcja": (
            "W sprawie y Akcyi między Uciwym Andrzeiem Bogutą [Boguta] Aktorem a Pozwanemi U. Marcinem Tarasowiczem [Tarasowicz] Jakubem Tokarzem [Tokarz] Maryanną Tokarzową [Tokarzowa] y Janem Taraszkiem [Taraszek] oto ratione szkody w tatarce do ktorey szkody na visią deputowani byli z Urzędu Andrzej Sadowski [Sadowski] Pisarz Jakub Zysko [Zysk] Ławnik co y przy wizyi uznania tey szkody był U. Jan Taraszek [Taraszek]. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwani bez odwłoki od dnia za tydzień dali Aktorowi kopę tatarki pomiarkowawszy się między sobą ktory mu większą szkodę czynili y koszta prawne aby Aktorowi złożyli y do rąk iego oddali.\n\n"
            "Actum Coram Officio Advocatiali Ipso Festo Sanctae Luciae Proxima 1724 Ano [13 XII 1724].\n"
            "Uciwy Stan. Relianek [Relianek] sub juramento hac formalia recognovit: iż z Boruchową [Boruchowa] na tego czas tak y Mazurek [Mazurek] także był pobity skoczywszy wziętą polaną z pod kumina przez kidaczową po plecach a mąż iey rąbał drwa za ścianą. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sławetnym Szymonem Stankiewiczem [Szymon Stankiewicz] Bur. y Małżonką iego Aktorami a Pozwanym Sław. Janem Chordejowskim [Chordejowski] Ław. y Małżonką iego oto ratione pobicia pozwanego ktorego Aktor w domu swym pobił pozwanego zaś małżonkę Aktora iako obductio opisana iest tudzież y publiki Aktora przez małżonkę pozwanego publice na rynku podczas targu w dzień niedzielny przy tak wielu ludzi idących z kościoła od Św. Ducha. Sąd Ninieyszy sprawy między stronami wysłuchawszy y inkwizycye protestacye y obdukcya przeczytawszy y one zruinowawszy nakazuie aby pozwany Aktora y małżonkę iego iako burmistrza y cechmistrza w domu iego z ludźmi godnemi przeprosił lubo iest pobity od cechmistrza ale że też niegodziło się pozwanemu gębę dowodzić cechmistrzowi..."
        ),
        "uwagi": "Paginacja 180 u góry i u dołu. Wyrok na Jana Chordejowskiego przechodzi na fol. 180v (skan #366).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 366,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 180v",
        "data_rok": "1724",
        "data_szczegolowa": "14 XII 1724",
        "kategoria": "Dekrety karne i obyczajowe",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Jan Chordejowski [Chordejowski]; Katarzyna Gwizdałowa [Gwizdałowa]; Maryanna Wolarczykowa [Wolarczykowa]; Leybuś Chayko [Leybuś Chayko]; Matyjasz Wolarczyk [Matyjasz Wolarczyk]",
        "kwoty_podatki": "3 funty wosku; grzywien 14; 4 funty wosku; grzywien 4",
        "opis_pozycji": "Dwa ważne dekrety z 14 XII 1724 r.: 1) dokończenie wyroku w sprawie [Szymon Stankiewicz] przeciw [Jan Chordejowski] — 3 funty wosku (po 1 funcie do zakrystii, Bractwa Różańcowego NMP i cechu krawieckiego), 3 dni więzienia dla żony pozwanego, przeprosiny oraz vadium 14 grzywien i 2 dni więzienia; 2) 14 XII 1724 (in Crastino S. Luciae): surowy wyrok obyczajowy w sprawie nierządnej [Katarzyna Gwizdałowa] (mającej męża) oraz rajfurki [Maryanna Wolarczykowa], która sprowadzała ją nie w szpitalu, lecz w winiarni [Leybuś Chayko] — Gwizdałowa skazana na pręgierz na czterech rogach miasta po 30 plag i wypędzenie z miasta, a [Matyjasz Wolarczyk] (za żonę) na 4 funty wosku do zakrystii i kaplicy NMP, 4 grzywny sądowi i tydzień więzienia.",
        "transkrypcja": (
            "...braci cechowych iako się od pozwanego małżonki Aktora w domu ich własnych dostało na co obductio była. O publikę zaś od małżonki pozwanego iako się w inkwizycyi pokazało ma dać pozwany wosku funtow Nro 3 ktory wosk tak się obrócić ma: funt do zakrystyi, funt drugi do Bractwa Różańca N. Matki, trzeci funt do Cechu Krawieckiego za tę panę gdyż się Bog przykazał starszego blizniego kochać a do tego starszego szanować. Małżonka pozwanego ma więzienia siedzieć dni 3 z ktorego więzienia wyszedłszy ma przeprosić Aktora 4ma ludźmi godnemi, koszta prawne takie mogą być między niemi umarzaią się. Vadia napotym między stronami ktora by strona stronie okazyą dała miała y wspominać dawne rzeczy nie tylko oni sami lubo z boku kto inszy takowy powinien dać grzywien Nro 14 ktore grzywny tak się obrócić maią per medium stronie y sądowi y więzienia niedziel dwie siedzieć.\n\n"
            "Actum Coram Officio Composito post Festum in Crastino Sanctae Luciae Proxima 1724 Ano [14 XII 1724].\n"
            "W sprawie y Akcyi niesłuszney y niepoczciwey ktorą popełniła Katarzyna Gwizdałowa [Gwizdałowa] maiąc męża swego dostała dziewka z Maryanną Wolarczykową [Wolarczykowa] iako się y sama dobrowolnie przyznała iż się to iey dostało nie w szpitalu ale w winiarni Leybusia Chayki [Leybuś Chayko] y tamże ten grzech z nią popełniła za ktorą panę Sąd Ninieyszy nakazuie aby była karana na czterech rogach Miasta na każdym rogu po trzydzieści plag aby wiena za rogami y z trudnością za męża aby poszła maiąc tylko tym czasem do niedzieli. Matyasz zaś Wolarczyk [Matyjasz Wolarczyk] aby oddał za tę panę funtow wosku Nro 4 per medium do zakrystyi y do kaplicy Nayświętszey M. P. krzyżem aby leżał w ławie przez trzy dni na sumach to iest zaczynając nazaiutrz po Bożym Narodzeniu aż do skończenia swiąt grzywien 4 sądowi aby oddał y więzienia tydzień aby siedział z ktorego nie wynidzie aż zadosyć dekretowi uczyni."
        ),
        "uwagi": "Wyjątkowo surowy wyrok obyczajowy (chłosta na czterech rogach miasta oraz pokuta krzyżem w kościele przez trzy dni świąt Bożego Narodzenia) oraz wzmianka o wosku dla cechu krawieckiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 367,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 181r (pag. 181)",
        "data_rok": "1725",
        "data_szczegolowa": "14 XII 1724 – 9 I 1725",
        "kategoria": "Wyroki obyczajowe, długi i szkody",
        "osoby_i_podmioty": "Katarzyna Gwizdałowa [Gwizdałowa]; Sobestyjan Pastuch [Pastuch]; Kasperyna Białowiczowa [Białowiczowa]; Matyjasz Zagoyski [Zagoyski]; Tomasz Zdyb [Zdyb]; Mikołaj Okoń [Okoń]; Jan Grymuza [Grymuza]",
        "kwoty_podatki": "zł 35; zł 68 gr 10; zł 17 gr 10; zł 17; zł 19",
        "opis_pozycji": "Cztery wpisy z przełomu 1724/1725 r.: 1) dokończenie sprawy [Katarzyna Gwizdałowa], która przyznała się do cudzołóstwa z [Sobestyjan Pastuch] ze Szydłowa/Modliborzyc; 2) 9 I 1725 (Feria 6ta post Festum SS. Trium Regum 1725): wyrok w sprawie niewiernej [Kasperyna Białowiczowa] (Kasperzyny Lewkowiczowej) przeciw [Matyjasz Zagoyski] z małżonką o dług zł 35 z 1722 r. wraz z lichwą (po potrąceniu na szelągi łącznie kapitał z prowizją zł 68 gr 10 w 4 ratach: na Środopoście zł 17 gr 10, na św. Wojciecha zł 17, na Świątki zł 17, po św. Kilianie zł 19 i zwrot fantów); 3) początek wyroku w sprawie [Tomasz Zdyb] przeciw [Mikołaj Okoń], [Jan Grymuza] i innym o szkody polne.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi Katarzyny [Gwizdałowa] ktora także przystąpiła z bratem przy szanie z Uciwego Sobestyana Pastucha [Pastuch] Modliborza iako się sama dobrowolnie przyznała że z nikim inszym nie grzeszyła tylko z nim.\n\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sanctorum Trium Regum Pro. 1725 Ano [9 I 1725].\n"
            "W sprawie y Akcyi między Niewierną Kasperyną Białowiczową [Białowiczowa] Lewkowiczową Aktorką a Pozwanymi U. Maty. Zagoyskim [Zagoyski] y Małżonką iego oto ratione długu zł 35 ktorego zaciągnęli pozwani od Aktorki na pilną potrzebę swą w Roku 1722 gotowemi pieniędzmi ktory to dług pozwani przyznali y przyrzekli pozwani też iey przyobiecali dawać od tey summy lichwy Aktorce po półgroszka od złotego. Sąd Ninieyszy między stronami sprawy wyrozumiawszy y one zruinowawszy a do tego uważając na zniszczenie się pozwanych po szelągu rachunek od którego tylko za 30 co uczyni kapitału z prowizyą złotych 68 gr 10. Więc nakazuie aby pozwani Aktorce oddawali ratami tę summę czteroma pierwszą ratę na Srodopoście w Roku Ninieyszym zł 17 gr 10, drugą ratę na Swięty Woyciech zł 17, trzecią ratę na Swiątki zł 17, czwartą ratę nazaiutrz po jarmarku Krasnickim na Swięty Kilian zł 19 przy oddaniu ostatniey raty aby Aktorka oddała pozwanym te fanty ktore iey dali w zastaw pozwani dali pozwani zaś aby oddawali raty według czasu naznaczonego bez żadnych prawnych terminow y koszta prawne aby pozwani Aktorce oddali. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Tomaszem Zdybiem [Zdyb] Aktorem a Pozwanemi Sławetnemi Mikołaiem Okoniem [Okoń] Janem Grymuzą [Grymuza] y Innemi ktorych pozwani maią na reie..."
        ),
        "uwagi": "Paginacja 181 u góry i u dołu. Pierwszy akt z 1725 r. (9 I 1725), regulujący lichwę żydowską (po półgroszka od złotego). Dokończenie sprawy Zdyba przechodzi na fol. 181v (skan #368).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 368,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 181v",
        "data_rok": "1725",
        "data_szczegolowa": "9 I – 22 I 1725",
        "kategoria": "Szkody polne, inkwizycje i obdukcje",
        "osoby_i_podmioty": "Tomasz Zdyb [Zdyb]; Jan Chordejowski [Chordejowski]; Paweł Mazurek [Mazurek]; Maryanna Kidaczowa [Kidaczowa]; Józefowa Macałowa [Macałowa]; Jan Saczka [Saczka]; Zięć Laydzikowy [Zięć Laydzikowy]; Sękowiczowa [Sękowiczowa]",
        "kwoty_podatki": "1 kopa grochu; 1 kopa owsa; 50 snopów tatarki",
        "opis_pozycji": "Cztery wpisy ze stycznia 1725 r.: 1) dokończenie wyroku dla [Tomasz Zdyb] (nakaz zwrotu szkód z rejestru w grochu, owsie i 50 snopach tatarki w ciągu tygodnia); 2) ok. 17 I 1725 (Feria 4ta ante Festum S. Agnetis): sprawa instygatora [Jan Chordejowski] przeciw obwinionym [Paweł Mazurek] i [Maryanna Kidaczowa] o złą akcję i grzechy cielesne mimo posiadania żony przez Mazurka; 3) 22 I 1725 (Feria 2da post Festum S. Agnetis): inkwizycja [Józefowa Macałowa] — pracowity [Jan Saczka] zeznaje o bójce w domu z [Zięć Laydzikowy], gdzie pobito kobietę w głowę obiema rękami; 4) obdukcja ran [Józefowa Macałowa] (prawe oko sine, lewy policzek, trzy palce) zadanych przez [Sękowiczowa] i zięcia.",
        "transkrypcja": (
            "...strze Nro 16 oto ratione szkody swinmi y bydłem poczynioney y uznaney według visyi naprzod w grochu kopę w owsie kopę w tatarce snopow 50 a powyżey szkodę większą czynili. Sąd Ninieyszy sprawy między stronami wysłuchawszy nakazuie aby pozwani według regestru z tych osob powyżbierawszy w ten tydzień od dnia dzisieyszego Aktorowi oddali y na koszta prawne aby się złożyli y do rąk Aktora oddali.\n\n"
            "Actum Coram Officio Composito et Scabino Feria 4ta ante Festum Sanctae Agnetis Virginis et Martyris Pro. 1725 Ano [17 I 1725].\n"
            "W sprawie y Akcyi między Sław. Janem Chordejowskim [Chordejowski] Instygatorem ktory włożony skargę przeciw Obwinionym Pawle Mazurku [Mazurek] y Maryannie Kidaczowey [Kidaczowa] oto ratione złych Akcyi y niecnoty przez przydan boskich ktorzy zaś on żonę maiący z dnia na dzień y oni między sobą.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctae Agnetis Proxima 1725 [22 I 1725].\n"
            "Na instancyą Uciwey Jozefowey Macałowey [Macałowa] wysłuchana iest inkwizycya.\n"
            "Pracowity Jan Saczka [Saczka] retorowy tacto pectore hac formalia recognovit: iż idąc z Zięciem Laydzikowym [Zięć Laydzikowy] nad iachałem na chałupę gdzie się wadzili między sobą strony chłopca tenże chciał ią bić co mi się po łeb w głowę obiema rękami y w tę stronę tego nie mialem siłę razy mógł uderzyć.\n\n"
            "Sub Eodem Actu.\n"
            "Obductio Uciwey Jozefowey Macałowey [Macałowa] ktora takowe pokazała razy naprzod oko prawe sine krwią zaszłe na boku lewym raz siny y krwią zaszły na trzy członki wzdłuż wszerz na dłoń czubku ktoremu pobiciu daie winę Uciwey iey... y Sękowiczowey [Sękowiczowa] okrom innych razow y pobicia ią paskud."
        ),
        "uwagi": "Wyraźna funkcja 'instygatora' miejskiego pełniona przez Jana Chordejowskiego w sprawie obyczajowej Mazurka i Kidaczowej.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 369,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 182r (pag. 182)",
        "data_rok": "1725",
        "data_szczegolowa": "10 II 1725",
        "kategoria": "Inkwizycje i pożary",
        "osoby_i_podmioty": "Andrzej Boryszowski [Boryszowski]; Szymon Wróblowski [Wróblowski]; Grzegorz Ziembarski [Ziembarski]; Antoni Mrozowski [Mrozowski]; Andrzej Sadowski [Sadowski]; Szymańska Wdowa [Szymańska Wdowa]; Wawrzyniec Laskowski [Laskowski]; Bartosz Kładkowski [Kładkowski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Inkwizycja przeprowadzona 10 II 1725 r. w obecności wielmożnego pana [Andrzej Boryszowski], stolnika tarnowskiego i burgrabiego klucza kraśnickiego, oraz obu urzędów kraśnickich z instancji [Szymon Wróblowski] i [Grzegorz Ziembarski] w sprawie podpalenia domu sław. [Antoni Mrozowski] na gościńcu publicznym (gdzie nikt nie mieszkał prócz w kominie ognia): 1) pisarz [Andrzej Sadowski] (widział furmanów świecących świecami w sieni i ogień w drążkach); 2) syn wdowy [Szymańska Wdowa] (z [Wawrzyniec Laskowski] wołali na ratunek i posłali po winiarza [Bartosz Kładkowski]); 3) [Bartosz Kładkowski] (widział ogień w pośrodku komórki pełnej siana, słomy i owsa).",
        "transkrypcja": (
            "Działo się w Krasniku przy Prezencyi Wielmożnego Imci Pana Andrzeia Boryszowskiego [Boryszowski] Stolnika Tarnowskiego Burgrabiego Klucza Krasnickiego tudzież przy Oboym Urzędzie Oboygym Krasnickim Dnia 10 Lutego w Roku 1725.\n"
            "Na instancyą Ichmosciow Pana Szymona Wroblowskiego [Wróblowski] tudzież Imci Pana Grzegorza Ziembarskiego [Ziembarski] iest wysłuchana Inkwizycya oto ratione podpalenia domu Sław. Antoniego Mrozowskiego [Mrozowski] na Goscincu publicznym leżącego ktory to dom podpalono w pierwszy dzień w ktorym domie nie było okrom na kominie ognia iako w sieni tako y w kuchni. Ktorey Inkwizycyi iest tenor takowy.\n"
            "1mus Testis Andrzej Sadowski [Sadowski] pod przysięgą na Urząd swoy zeznaię iż ia będąc tam na ten czas kiedy furmani z tegoż ognia w sieni nie palili tylko swicami świecili w tym z domu poszedłszy do swego we trzech dniach drapieżny ogień się pokazał.\n"
            "2dus Testis Syn Uciwey Szymańskiey Wdowy [Szymańska Wdowa] edyc. et Testis z Uciwego Wawrzyńca Laskowskiego [Laskowski] do młyna powodzili iż się ogień palił od Sadowskiego [Sadowski] aż dali znać głosem wielkim wołając Panie Antoni gorzesz także we wrota bijąc w tym się furmani porwawszy gwałt poczęli wołać po tym zaś posłaliśmy do winiarza Bart. Kładkowskiego [Kładkowski] onemu daliśmy znać.\n"
            "4tus Testis Uciwy Bart. Kładkowski [Kładkowski] tacto pectore recognovit: iż się ogień w pośrodku komórki palił gdzie siana słomy owsa y sieczki z teyże komory na blachę stayni ogień uderzył y dopomagał tenże oni furman zaprzeczał ale przed wielkim ogniem ledwośmy poczęli..."
        ),
        "uwagi": "Paginacja 182 u góry i u dołu. Rzadki akt dochodzenia przeciw podpaleniu z udziałem burgrabiego klucza kraśnickiego Andrzeja Boryszowskiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 370,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 182v",
        "data_rok": "1725",
        "data_szczegolowa": "15 III – 23 IV 1725",
        "kategoria": "Administracja, taksacje i nieruchomości",
        "osoby_i_podmioty": "Jakub Giziński [Giziński]; Szymon Stankiewicz [Szymon Stankiewicz]; Herszek Laybusiowicz [Herszek Laybusiowicz]; Szymon Wiatrek [Wiatr]; Grzegorz Rycierz [Rycierz]; Jadwiga Rycierzowa [Rycierzowa]; Wojciech Tokarz [Tokarz]; Jan Grymuza [Grymuza]; Andrzej Sadowski [Sadowski]; Jakub Świętek [Świętek]; Jan Bulej [Bulej]; Stanisław Decyk [Decyk]; Michał Żminda [Żminda]; Jakub Zysk [Zysk]; Stanisław Biegaj [Biegaj]",
        "kwoty_podatki": "zł 22; zł 47 gr 10; zł 12; zł 59 gr 10; zł 60; zł 18",
        "opis_pozycji": "Cztery wpisy z marca–kwietnia 1725 r.: 1) 15 III 1725: objęcie rezydencji burmistrzowskiej przez sław. [Jakub Giziński] po [Szymon Stankiewicz]; 2) 6 IV 1725 (Feria 6ta post Festa Resurrectionis Christi): taksacja konia (zł 22) i dwóch homontów (zł 12) zatrzymanych za długi furmana (łącznie zł 59 gr 10 z długiem [Herszek Laybusiowicz] zł 47 gr 10 i jego szwagra zł 12); 3) 26 III 1725 (Feria 2da post Festum Annuntiationis B.M.V.): intromisja kwatery roli Pyzikowskiej z chałupą i stodołą sprzedanej przez [Szymon Wiatrek] małżonkom [Grzegorz Rycierz] i [Jadwiga Rycierzowa] za zł 60; 4) 23 IV 1725 (Feria 2da ante Festum SS. Apostolorum Philippi et Jacobi): intromisja łąki sprzedanej przez [Jakub Świętek] [Jan Bulej] za zł 18 między miedzami [Stanisław Decyk] i [Michał Żminda] (przy [Stanisław Biegaj], [Szymon Stankiewicz], [Jakub Zysk], [Andrzej Sadowski]).",
        "transkrypcja": (
            "Feria 15 Martii [15 III 1725].\n"
            "Die ima Martii 1725 Ano Sławetny Jakub Gizinski [Giziński] Odebrał Rezydencyą od Sław. Szymona Stankiewicza [Szymon Stankiewicz].\n\n"
            "Actum Coram Officio Composito Feria 6ta post Festa Solemnia Resurrectionis Christi Proxima 1725 [6 IV 1725].\n"
            "Przed tenże Urząd z rozkazu W. Jmci Pana Dzierżawcy N. Herszek Laybusiowicz [Herszek Laybusiowicz] przyprowadził konia do taxy ktorego konia otaxowano za zł 22 ktorym to alias u furmana tenże pomieniony Herszek ma zł Nro 47 gr 10 szwagier iego ma u tegoż furmana zł 12 w ktorym długu zostawił u niego kumantow dwa ktore homonta otaxowali zł Nro 12 co wszystkiey summy uczyni ktorą maią u tegoż furmana zł 59 gr 10.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 2da post Festum Annuntiationis B.M.V. Proxima 1725 Ano [26 III 1725].\n"
            "Intromissia kwatery Roli nazwanego Pyzikowskiego ktory kwaterę przedał U. Szymon Wiatrek [Wiatr] U. Grzegorzowi Rycierzowi [Rycierz] y Jadwidze [Rycierzowa] Małżonkom z chałupą y stodołą y z wszelkim cokolwiek około chałupy z płotami etc. za złotych Nro 60 na ktorey intromissyi byli z Urzędu deputowani Sław. Szymon Stankiewicz [Szymon Stankiewicz] B., Sław. Woyciech Tokarz [Tokarz] Jan Grymuza [Grymuza] Ławnicy et Andrzej Sadowski [Sadowski] Pisarz.\n\n"
            "Actum Coram Officio Composito Feria 2da ante Festum Sanctorum Apostolorum Philippi et Jacobi Proxima 1725 Ano [23 IV 1725].\n"
            "Intromissia Łąki U. Jakuba Swiętka [Świętek] ktorą przedał Uci. Janowi Buleiowi [Bulej] za zł Nro 18 leżący między miedzami Uciwych Stanisława Decyka [Decyk] od grobli z drugiey strony Sławetnego Michała Zmindy [Żminda] na ktorey intromissyi byli Sław. Szymon Stankiewicz [Szymon Stankiewicz] B.K., Jakub Zysko [Zysk] Ławnik Andrzej Sadowski [Sadowski] Pisarz Uciwi Stanisław Biegay [Biegaj] Stan. Decyk [Decyk]."
        ),
        "uwagi": "Przekazanie rezydencji burmistrzowskiej oraz precyzyjne taksacje końskie i transakcje gruntowe z wiosny 1725 r.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 371,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 183r (pag. 183)",
        "data_rok": "1725",
        "data_szczegolowa": "14 V 1725",
        "kategoria": "Protestacje i nieruchomości",
        "osoby_i_podmioty": "Mikołaj Okoń [Okoń]; Jan Potokowicz [Potokowicz]; Kazimierz Stankiewicz [Kazimierz Stankiewicz]; Tomasz Trojczak [Tomasz Trojczak]; Stanisław Biegaj [Biegaj]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Grymuza [Grymuza]",
        "kwoty_podatki": "zł 28 (dwie połówki po zł 14)",
        "opis_pozycji": "Trzy wpisy z ok. 14 V 1725 r. (Feria 2da ante Pentecostes): 1) protestacja sław. [Mikołaj Okoń] przeciw [Jan Potokowicz] o pobicie w gębę aż do upadku przy upominaniu się o kałamarz; 2) dodatkowa protestacja [Mikołaj Okoń] przeciw [Kazimierz Stankiewicz] o zabranie gorzałki i piwa na zł 2 bez zgody cechmistrza oraz wyzywanie cechu; 3) intromisja pustej ćwierci roli Trojczakowskiej (leżącej między miedzami Kondupowskiej a drugimi) sprzedanej przez sukcesorów [Tomasz Trojczak] małżonkom [Stanisław Biegaj] i Mariannie za zł 28, przekazana przez urząd w celu zagospodarowania z udziałem burmistrza [Szymon Stankiewicz], [Mikołaj Okoń] i [Jan Grymuza].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da ante Pentecostes Proxima 1725 Ano [14 V 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Mikołay Okon [Okoń] Cechmistrz Szewski solennie się protestował przeciw Uciwemu Janowi Potokowiczowi [Potokowicz] iż on protestantowi dwa razy dał w gębę aż onemu upadł a to z tey racii tylko co przyszedł protestant do domu iego o kałamarz się upominał swoy własny ktorego kałamarza oddać nie chciał y ieszcze go pobił. Sub Eodem Actu.\n\n"
            "Tenże iterum protestował się przeciw Uciwemu Kazimierzowi Stankiewiczowi [Kazimierz Stankiewicz] iż bez konsensu cechmistrza wziął sobie gorzałki y piwa na zł półtrzecia y w cechu przeciw cechmistrzowi nikomu nie daiąc nic mówić każdego za wasze palce przymawiał y cechowi całemu. Sub Eodem Actu.\n\n"
            "Intromissia Nazwaney Ćwierci Troyczakowska leżącey między miedzami z iedney strony Kondupowskiey z drugiey strony Uciwemi tegoż Tomasza Troyczaka [Tomasz Trojczak] ktorą ćwierć przedali Sukcessorowie tegoż wyżey wyrażonego Uciwemu Stanisławowi Biegayowi [Biegaj] y Maryannie Małżonkom y ich Sukcessorom za summę złotych Polskich in currenti moneta Nro 28 od ktorey summy obliguią Uciwy S. Biegay [Biegaj] Sukcessorom dwiema po złotych Nro 14 uczyni zł Nro 28 z resztami tey zaś summy obliguie się oddać wszystkim Sukcessorom ktorym się będzie należało gdyż ta ćwierć pola leży pusto przez kilka lat żadnego nie czyniła profitu tak Skarbowi tudzież Miastu co uważywszy Panowie Radni na ten czas będący a do tego będąc wspokrewieństwie bliskim Uciwy Stan. Biegay [Biegaj] aby się to nie wahało we wszystkich powinnościach onego iako krewnego bliskiego słusznie uczynili y nakazali aby ich pospłacał iako y ciż sami do tey sukcesyi należący dobrowolnie pozwolili y pieniądze każdy na swą część odebrali na ktorey intromissyi byli z Urzędu deputowani..."
        ),
        "uwagi": "Paginacja 183 u góry i u dołu. Dokończenie listy deputowanych przechodzi na fol. 183v (skan #372). Ważne wystąpienie Mikołaja Okonia jako cechmistrza szewskiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 372,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 183v",
        "data_rok": "1725",
        "data_szczegolowa": "14 V – 18 V 1725",
        "kategoria": "Obdukcje, spory i protestacje",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Mikołaj Okoń [Okoń]; Jan Grymuza [Grymuza]; Andrzej Sadowski [Sadowski]; Łukasz Wójcik [Wójcik]; Józef Jardzyk [Jardzyk]; Jan Chordejowski [Chordejowski]; Paweł Tokarczyk [Tokarczyk]; Jan Błażejowski [Błażejowski]; Jan Potokowicz [Potokowicz]",
        "kwoty_podatki": "zł 2; grzywien 6",
        "opis_pozycji": "Cztery wpisy z 14–18 V 1725 r.: 1) dokończenie intromisji ćwierci Trojczakowskiej (deputowani [Szymon Stankiewicz], [Mikołaj Okoń], [Jan Grymuza], [Andrzej Sadowski], świadkowie [Łukasz Wójcik] i [Józef Jardzyk]); 2) 16 V 1725 (Feria 4ta ante Pentecostes): obdukcja rany krwawej w lewym uchu sław. [Jan Chordejowski] zadanej kijem przez [Paweł Tokarczyk] wraz z wyzwiskami; 3) 18 V 1725 (Feria 6ta ante Pentecostes): wyrok w sprawie [Jan Błażejowski] przeciw [Jan Potokowicz] z małżonką o zlekceważenie czynszu (zł 2 za dwa lata) i nocne wyprowadzenie rzeczy przez ścianę — nakaz zwrotu czynszu i wyprowadzonego mienia pod karą 6 grzywien i 2 dni więzienia; 4) dylacja i protestacja cechmistrza [Mikołaj Okoń] przeciw [Jan Potokowicz] o obelgę 'ukradł Pinkwasowi krowę'.",
        "transkrypcja": (
            "...Szymon Stankiewicz [Szymon Stankiewicz] Bur., Sławetni Mikołay Okon [Okoń] Jan Grymuza [Grymuza] Ławnicy, Andrzej Sadowski [Sadowski] Pisarz z sąsiadow Uciwi Łukasz Woycik [Wójcik] Jozef Jardzyk [Jardzyk].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Pentecostes Proxima 1725 [16 V 1725].\n"
            "Obductio Sław. Jana Chordejowskiego [Chordejowski] ktory pokazał takowy raz na lewym uchu krwawy biały kijem przecięty y słowami nieuczciwemi zbesztany temi słowy żeś niegodzien bez duszenika y po świecie chodzić ryk żeś instygował na ludzkie dusze tylko by upomnieć uczy osetnować ktoremu pobiciu daie winę U. Pawłowi Tokarczykowi [Tokarczyk] na co swiadectwo ma.\n\n"
            "Actum Coram Officio Composito Feria 6ta ante Pentecostes Proxima 1725 Ano [18 V 1725].\n"
            "W sprawie y Akcyi między Janem Błażejowskim [Błażejowski] Aktorem a Pozwanym Uciwym Janem Potokowiczem [Potokowicz] y Małżonką iego oto ratione kilku czynszu złotych dwoch przeszłorocznych y teraz bez opowiedzi zasiali tę niwkę także drzwi z zawiasami żelaznemi od komory ktore drzwi z chałupy pozwanych zginęły gdyż bez opowiedzi z chałupy się wyprowadzili tudzież ze się przysiągł pozwanego małżonka tak znów ta będąc w sądzie y Aktorowi powiedziała że ia do sądu za pozwem nie stanę. Sąd Ninieyszy sprawy między stronami wysłuchawszy y one zruinowawszy nakazuie aby czynsz złotych dwa przeszłorocznych pozwany Aktorowi co in instanti oddali stawili niwkę ponieważ violenter zasiali in quantum sobie nie uproszą Aktora aby im pozwolił zebrać to Aktor aby zboże y oranie pozwanym wrocił a zboże zebrał drzwi zaś aby pozwany oddał Aktorowi aby nie miał żadnej aspiracyi z pospólstwa sądu aby dał pozwany grzywien sześć y więzienia dwa dni aby siedział z ktorego nie wynidzie aż wszystko uspokoi. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sław. Mikołaiem Okoniem [Okoń] Ławnikiem y Cechmistrzem Aktorem a Pozwanym Uciwym Janem Potokowiczem [Potokowicz] oto ratione posadzenia się między sobą z okazyi braci cechowych w tey sprawie daie się dylacyi do środy blisko przyszłey aby Aktor wszystkich braci cechowych stawił do sprawy. Sub Eodem Actu.\n\n"
            "Videnda protestationis Sław. Mikołay Okon [Okoń] personaliter stanąwszy solennie się protestował przeciw U. Janowi Potokowiczowi [Potokowicz] iż zadał protestantowi że ukradł Pinkwasowi krowę."
        ),
        "uwagi": "Zażarty konflikt wewnątrz cechu szewskiego między cechmistrzem Mikołajem Okoniem a Janem Potokowiczem.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 373,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 184r (pag. 184)",
        "data_rok": "1725",
        "data_szczegolowa": "18 V – 23 V 1725",
        "kategoria": "Dekrety cechowe",
        "osoby_i_podmioty": "Jan Potokowicz [Potokowicz]; Mikołaj Okoń [Okoń]",
        "kwoty_podatki": "grzywien 8 (4 powodowi, 4 sądowi)",
        "opis_pozycji": "1) Reprotestacja [Jan Potokowicz] przed braćmi cechowymi, jakoby został namówiony do oskarżenia cechmistrza [Mikołaj Okoń] o krowę Pinkwasa. 2) 23 V 1725 (Feria 4ta post Pentecostes): wyrok w sprawie cechmistrza szewskiego [Mikołaj Okoń] przeciw [Jan Potokowicz] o pobicie w domu przy upominaniu się o kałamarz i obrazę w cechu — skazanie Potokowicza na 4 grzywny powodowi, 4 sądowi, tydzień więzienia w ratuszu i przeproszenie z ludźmi godnymi; co do konia, zwalnia się pozwanego od impetycji, a cechmistrzowi zostawia wolne prawo w sprawie zarzutu o krowę Pinkwasa.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Videnda reprotestationis Uciwy Jan Potokowicz [Potokowicz] reprotestował się przed Bracią Cechowych iż oni go namówili aby Cechmistrzowi zadał iako ukradł Pinkwasowi krowę y mówili żeś źle uczynił coś z nim dobrze przystąpił a dobrze zrobił.\n\n"
            "Actum Coram Officio Composito Feria 4ta post Pentecostes Proxima 1725 Ano [23 V 1725].\n"
            "W sprawie y Akcyi między Sław. Mikołaiem Okuniem [Okoń] Cechmistrzem na ten czas Rzemiosła Szewskiego Aktorem a Pozwanym Uciwym Janem Potokowiczem [Potokowicz]. Skarżył się Aktor na pozwanego oto iż on winny z bracią cechową bez rozkazu cechmistrza pieniądze z skrzynki cechowej ktore do skrzynki należały na wesele czy na przepicie sobie potrzebne obrócić a co będąc za tym z drugiey swey konfuzyi sam swoią osobą siedząc do pozwanego pytał się z czyim rozkazem braliście trunki na wesele za skrzynkowe y przy tym upominając się o kałamarz swoy własny przy ktorym upominaniu pozwany Aktora uderzył dwa razy. Pozwany na to odpowiedział iż przyszedłszy do domu mego Mikołay Okon a cechmistrz nasz z gniewem wielkim począł się upominać o kałamarz a iem tak powiedział nie mogę dać kałamarza gdyż iest w skrzynce jutro braci cechowych oddam y pod ręką wychodząc z domu mego wołał publice ty złodzieju kurwisonie wozisz kobyłko co y powtóre mi mówił y na dworze a skoro uwierzywszy uderzyłem go dwa razy. Sąd Ninieyszy sprawy między stronami wysłuchawszy y one zruinowawszy nakazuie aby pozwany nie ważył się cechmistrza uderzyć nie uważając tego u siebie że tak w cechu tak y w cechu obranym dać grzywien Nro 8 Aktorowi 4 Sądowi 4 y więzienia zasłużonego tydzień z ktorego wynidzie nie ma aż grzywny uspokoi wyszedłszy z więzienia ma Aktora pozwany z godnemi ludźmi w domu iego przeprosić. Ratione zaś konia na ktorym pozwany przyiechał będąc w młodym y niedoskonałym rozumie co to było wszystkim wiadomo że tego konia żadnego zadnego pożytku nie miał ale go do dwora y z kulbaką wziął y po dziś dzień tam został tego się nikt nie upomina y dotychczas nie upomina więc od tey impetycyi teraz iest wolny tak od Aktora iako od braci cechowych y innych ludzi gdyż się może kto ieszcze o to upominać a kto by mu zaś kiedykolwiek to zadał nie powinien się pozwany sam mścić ale oświadczywszy przed Urzędem uskarżać się Aktor zaś o zadaniu krowy że ią ukradł Pinkwasowi wolne będzie miał prawo z pozwanym napotym."
        ),
        "uwagi": "Paginacja 184 u góry i u dołu. Bardzo ciekawy spór o nadużycia w skrzynce cechu szewskiego (wykorzystanie składek na wesele) oraz kałamarz cechowy.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 374,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 184v",
        "data_rok": "1725",
        "data_szczegolowa": "25 V – 26 V 1725",
        "kategoria": "Kwitacje, nieruchomości i spory",
        "osoby_i_podmioty": "Józef Jardzyk [Jardzyk]; Adam Płownik [Płownik]; Mikołaj Okoń [Okoń]; Jan Potokowicz [Potokowicz]; Wojciech Wolak [Wolak]; Sobestyjan Kuślak [Kuślak]; Bartosz Decyk [Decyk]; Wojciech Tokarz [Tokarz]; Jan Grymuza [Grymuza]; Andrzej Zdyb [Zdyb]; Andrzej Sadowski [Sadowski]; Matyjasz Krug [Krug]; Stanisław Pyzik [Pyzik]",
        "kwoty_podatki": "zł 15; zł 4; zł 50; grzywien 2; grzywien 6",
        "opis_pozycji": "Cztery wpisy z 25–26 V 1725 r.: 1) 25 V 1725 (Feria 6ta ante Festum SS. Trinitatis): kwitacja [Józef Jardzyk] z odbioru zł 15 od szwagra [Adam Płownik] za część kwatery płownikowskiej przypadającej na żonę (z obowiązkiem dopłaty zł 4 drugiej siostrze żony, z krzyżykiem nieumiejącego pisać Jardzyka); 2) dylacja dla cechmistrza [Mikołaj Okoń] przeciw [Jan Potokowicz] na świadków o krowę Pinkwasa; 3) intromisja części półłanka płownikowskiego sprzedanego przez [Adam Płownik] małżonkom [Wojciech Wolak] (z udziałem [Sobestyjan Kuślak], [Bartosz Decyk] oraz ławników [Wojciech Tokarz], [Jan Grymuza], [Andrzej Zdyb] i pisarza [Andrzej Sadowski]) za zł 50; 4) 26 V 1725 (Die Sabbathi): wyrok dla [Matyjasz Krug] przeciw [Stanisław Pyzik] o zniewagę o kradzież z komory — 2 grzywny sądowi, tydzień więzienia, przeprosiny oraz vadium 6 grzywien.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctissimae Trinitatis Proxima 1725 Ano [25 V 1725].\n"
            "Ja niżej na podpisie wyrażony ręką moią z krzyżykiem moim iż odebrałem od Uciwego Adama Płownika [Płownik] Szwagra mego zł Nro 15 z części kwatery pola Płownikowskiego na żonę moią w sukcesyi należących iako żony moiey a siostry zwyż wyrażonego z ktorych złotych Nro 15 powinien będę drugiey siostrze żony moiey oddać y wypłacić zł 4. Teraz zaś z odebrania tych zł 15 zwyż wyrażonego szwagra naszego y z sukcesyi kwituię na co dla lepszy wagi ręką moią własną iako pisać nieumiejący kładę znak krzyża świętego.\n"
            "Jozef Jardzyk [Jardzyk] +\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sław. Mikołaiem Okuniem [Okoń] Cechmistrzem a Pozwanym Uciwym Janem Potokowiczem [Potokowicz] oto ratione zadania Aktorowi że ukradł krowę Pinkwasowi w ktorey sprawie dotychczas pozwany nie stawił aby zaś tych od ktorych słyszał Akcyą w tey sprawie daie się dylacyi do poniedziałku blisko przyszłego aby stawił tych braci od ktorych słyszał y zadał Aktorowi. Sub Eodem Actu.\n\n"
            "Intromissia nazwanego Płownikowskiego Półłanka rozdzielonego na trzy części to iest naypierwey braciom trzy części iako sukcessorom starszym przedał Uciwy Adam Płownik [Płownik] Uciwemu Woyciechowi Wolakowi [Wolak] za summę złotych polskich in currenti moneta Nro 50 leżącego między miedzami Sobestyana Kuślaka [Kuślak] z iedney strony y z drugiey strony U. Bartosza Decyka [Decyk] na ktorey intromissyi z Urzędu deputowani byli Woyciech Tokarz [Tokarz] Jan Grymuza [Grymuza] Andrzej Zdyb [Zdyb] Ławnicy Andrzej Sadowski [Sadowski] Pisarz.\n\n"
            "Actum Coram Officio Consulari Die Sabbathi Proxima 1725 Ano [26 V 1725].\n"
            "W sprawie y Akcyi między Uciwym Matyaszem Krugiem [Krug] Aktorem a Pozwanym Stanisławem Pyzikiem [Pyzik] oto ratione zniewagi Aktora y zadania że z komory wyłupał iako się z inkwizycyi pokazało. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany za to iż tego nie dokazał co zadał Aktorowi dał sądowi grzywien 2 y więzienia trzy dni siedział za matkę Aktora przy ludziach godnych aby..."
        ),
        "uwagi": "Znak krzyżyka niepiśmiennego Józefa Jardzyka pod kwitacją spadkową; dokończenie wyroku dla Matyjasza Kruga przechodzi na fol. 185r (skan #375).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 375,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 185r (pag. 185)",
        "data_rok": "1725",
        "data_szczegolowa": "26 V – 4 VI 1725",
        "kategoria": "Administracja, przysięgi i inkwizycje",
        "osoby_i_podmioty": "Matyjasz Krug [Krug]; Stanisław Pyzik [Pyzik]; Jakub Giziński [Giziński]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Matyjasz Pełka [Pełka]; Stanisław Skowroński [Skowroński]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Bochner [Bochner]; Gabryel Hendel [Hendel]",
        "kwoty_podatki": "grzywien 6; zł 32",
        "opis_pozycji": "Cztery wpisy z 26 V – 4 VI 1725 r.: 1) dokończenie wyroku dla [Matyjasz Krug] przeciw [Stanisław Pyzik] (przeproszenie w domu, vadium 6 grzywien i tydzień więzienia); 2) przekazanie rezydencji burmistrzowskiej przez sław. [Jakub Giziński] na ręce sław. [Wawrzyniec Pilaszkowicz]; 3) 30 V 1725 (Feria 4ta ante Festum Corporis Christi): przysięga [Matyjasz Pełka] jako strażnika zamkowego na skradzioną sukmanę (zł 32), czapkę i pas żydowski; 4) 4 VI 1725 (Feria 2da infra Octavam Corporis Christi): inkwizycja klasztoru kraśnickiego w sprawie ubierania ołtarzy na Boże Ciało przez cechy — zeznają [Stanisław Skowroński] i ślusarz [Jan Bochner] o rozmowie z kowalem z Budzynia i [Szymon Stankiewicz] przed kamienicą Żmindy na temat konfliktu przy ubieraniu ołtarza z [Gabryel Hendel].",
        "transkrypcja": (
            "...prosił w domu iego y koszta prawne Aktorowi przywrócił. Vadia napotym ktora by strona stronie okazyą dała ta strona ma dać grzywien 6 po połowie sądowi y stronie y więzienia tydzień siedzieć.\n\n"
            "Sub Eodem Actu.\n"
            "Sław. Jakub Gizinski [Giziński] oddał rezydencyą Sław. Wawrzyńcowi Pilaszkowiczowi [Pilaszkowicz].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Corporis Christi Proxima 1725 [30 V 1725].\n"
            "Matyasz Pełka [Pełka] przysiągł na Strazarzkowstwo przyobiecano mu za dwie par butow sukmany złotych Nro 32 z czego sobie powinien będzie sprawiać y wszystkie necessaria sprawić sobie iako to czapkę pas żółty.\n\n"
            "Actum Coram Officio Composito Feria 2da infra Octavam Corporis Christi Proxima 1725 Ano [4 VI 1725].\n"
            "Na instancyą W. Imci Xięży Kanonikow Regularnych Konwentu Krasnickiego wysłuchana iest inkwizycya.\n"
            "W dzień środy po procesyi przed Bożym Ciałem siedziałem z kowalem z Budzynia y prosiłem go na piwo do siebie przyszedłszy z kładką izba zamkniona była więc poszliśmy do Kochli y zgadaliśmy o ubieraniu ołtarzow gdzie kowal spytał się mnie gdzie będą ołtarze ubierać iam powiedział że pod Zmindą y przed domem przed kamienicą y przed Potokowskim na co kowal to rzekł to taki przed Gabryelem ołtarza nie będziesz to ani godzin ani chwilik niechay dać y niech ołtarze ubierą chociaż na środku rynku przed korcami niedaleko pręgierza.\n"
            "2dus Testis Uciwy Stanisław Skowronski [Skowroński] sub juramento recognovit: iż ia przyszedłszy do Kochli zastałem tam Sław. Szymona Stankiewicza [Szymon Stankiewicz] y z kowalem Budzynskim gorzałkę pili między sobą z mowy ołtarzow ubierania co Pan Stankiewicz mówił że będzie Wasz ołtarz przed Zmindą a dla czego nie ma być przed Gabryelem kowal na to rzekł za to iak tam u niego nie będzie ubiranego to skarg u mnie u korcow.\n"
            "3tius Testis Uciwy Jan Bochner [Bochner] sub juramento hac formalia recognovit: iż po procesyi przyszedłem do kowala izby a Pan Stankiewicz z kowalem siedzieli na ławie pod Zmindą po tym rzekł kowal podźmy gdzie na gorszą kłótnię napiimy się Pan Stankiewicz podźmy do mnie iest y u mnie gorzałka tam była izba zamknięta z tamtąd szli do Kochli idąc zgadali się strony ubierania ołtarzow przyszedłszy do Kochli rzekł kowal ponieważ ołtarza nie każą ubierać przed gospodą naszego..."
        ),
        "uwagi": "Ostatni skan Partii 15 (375/835). Unikatowy opis sporów między rzemieślnikami o lokalizację ołtarzy na procesję Bożego Ciała w rynku kraśnickim oraz rota przysięgi strażnika miejskiego.",
        "link_swa": SWA_LINK,
    },
]


def main():
    with open(PART14_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_scans = {int(item["nr_skanu"]) for item in data}
    added = 0
    for item in NEW_SCANS:
        if int(item["nr_skanu"]) not in existing_scans:
            data.append(item)
            added += 1

    data.sort(key=lambda x: int(x["nr_skanu"]))
    assert len(data) == 375, f"Oczekiwano 375 skanów, otrzymano {len(data)}"

    with open(PART15_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {PART15_JSON}: łącznie {len(data)} skanów (dodano {added} nowych).")


if __name__ == "__main__":
    main()
