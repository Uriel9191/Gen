#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part7.json (skany #1-#175 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part6.json", "r", encoding="utf-8") as f:
    part6 = json.load(f)

assert len(part6) == 150

part7_records = [
    {
        "nr_skanu": 151,
        "pagina": "fol. 75v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Pawłowa wdowa] / [Kazimierz Tokarczyk] / [Walkowa wdowa] / [Grzegorz Jardzyk] / [Andrzej Jajczyk] / [Jan Kępa] / [Wdowa Kusakowa] / [Andrzej Rzadkowski] / [Szymanówna] / [Wojciech Troyczak] / [Jan Garczyński] / [Józef Troyczak] / [Jakub Młynarz] / [Zofia Bartoszkówna] / [Stachowa Decykowa] / [Jan Czelej] / [Tomasz Lachon] / [Kazimierz Ćwieka] / [Rodzenkowa córka] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Augustyn Piotrowczyk] / [Jan Politanski] / [Jaśkiewiczówna] / [Wardęga] / [Sebastyan Kosaczek] / [Andrzej Rymarczyk] / [Marcin Rymarczyk] / [Decykówna] / [Andrzej Przybylski] / [Tomasz Zdyb] / [Bartłomiej Rzadkowski] / [Józef Olichowski] / [Kazimierz Łysak] / [Dubasowa wdowa] / [Wojciech Grządka] / [Grzegorz Kowal] / [Mikołaj Biegaj] / [Pani Zawadzka] / [Tomasz Troyczak] / [Paweł Biegaj] / [Stanisław Wójcik] / [Krzysztof Czelej] / [Szymon] / [Józef Jardzyk] / [Jan Wiatrek] / [Wojciech Koza] / [Marcin Koza] / [Paweł Kudrel] / [Młynarczykowa wdowa] / [Stanisław Piotrowczyk] / [Wojciech Michot] / [Tomasz Kępa] / [Tomasz Młynarczyk] / [Krzysztof Grzymek] / [Rzadkowczyk] / [Sołtyska wdowa] / [Rzadkowska wdowa] / [Jakub Troyczak] / [Mikołaj Grzymek] / [Matyasz Strażniczek] / [Andrzej Ziętak] / [Antoni Tokarczyk] / [Antoni Wilczyński] / [Frankowa Jardzykowa] / [Józef Łapka] / [Anka Wardężanka] / [Bartosz Zdyb] / [Jan Ćwieka] / [Matyasz Wilczyński] / [Wojciech Wardęga] / [Błażej Furman] / [Mikołaj Kawka] / [Wdowa Szustakowina] / [Świetlińska wdowa] / [Matyasz Sidacz] / [Józef Koza] / [Marcin Ćwieka]",
        "kategoria": "Regestr pogłównego 1744",
        "opis_sprawy": "Trzecia strona Regestru Pogłównego raty marcowej 1744 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Przedmieścia Piasek oraz Przedmieście Zarzecze — 37 pozycji, Latus 215 zł 20 gr) oraz Kolumna 2 (dokończenie Zarzecza oraz Góry i Podlesie — 41 pozycji, Latus 282 zł 3 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 215 zł 20 gr; Kolumna 2 Latus: 282 zł 3 gr",
        "transkrypcja": """[KOLUMNA 1: Piasek cd., Zarzecze]       Rata | Marzec
                            Transport .. 137 | 17
Pawłowa wdowa ..........................  -  | 16
Kazimierz Tokarczyk ....................  2  |  2
Walkowa Wdowa ..........................  1  |  1
Grzegorz Jardzyk .......................  2  |  2
Andrzey Syn Jayczyków ..................  1  |  1
Jan Kępa ...............................  2  |  2
Wdowa Kusakowa .........................  -  | 16
Andrzey Rzadkowski .....................  2  |  2
Tamże Szymanówna .......................  1  |  1
Woyciech Troyczak ......................  2  |  2
Jan Garczyński .........................  2  |  2
Józef Troyczak .........................  2  |  2
Jakub Młynarz ..........................  2  |  2
Zofia Bartoszkówna .....................  1  |  1
Stachowa Decykowa ......................  1  |  1
Jan Czeley .............................  1  |  1
PRZEDMIEŚCIE ZARZECZA
Tomasz Łachon ..........................  1  |  1
Kazimierz Ćwieka .......................  2  |  2
Rodzenkowa Córka .......................  1  |  1
Stanisław Kilianek .....................  1  |  1
Piotr Rodzenek .........................  2  |  2
Augustyn Piotrowczyk ...................  3  |  3
Politanski .............................  1  |  1
Tamże Jaśkiewiczówna ...................  -  | 15
Tamże Wardęga ..........................  -  | 15
Sebestyan Kosaczek .....................  2  |  2
Andrzey Rymarczyk ......................  2  |  2
Marcin Rymarczyk .......................  2  |  2
Tamże Decykówna ........................  1  |  1
Andrzey Przybylski .....................  2  |  2
Tomasz na Zdybowskiego .................  1  |  1
Bartłomiey Rzadkowski ..................  1  | 16
Józef Olichowski .......................  2  |  2
Kazimierz Łysak ........................  2  |  2
Dubasowa wdowa .........................  1  |  1
Woyciech Grządka .......................  1  |  1
Grzegorz Kowal .........................  2  |  2
Mikołay Biegay .........................  2  |  2
                                Latus .. 215 | 20.

[KOLUMNA 2: Zarzecze cd., Góry y Podlesie] Rata | Marzec
                            Transport .. 215 | 20
Pani Zawadzka ..........................  1  |  1
Tomasz Troyczak ........................  2  |  2
Paweł Biegay ...........................  3  |  3
Stanisław Wóycik .......................  2  |  2
Krzysztof Czeley .......................  2  |  2
Tamże Szymon ...........................  1  |  1
Józef Jardzyk ..........................  1  |  1
Jan Wiatrek ............................  2  |  2
Woyciech Koza ..........................  2  |  2
Marcin Koza ............................  2  |  2
Paweł Kudrel ...........................  2  |  2
Młynarczykowa wdowa ....................  -  | 16
Stanisław Piotrowczyk ..................  2  |  2
GÓRY Y PODLESIE
Woyciech Michot ........................  2  |  2
Tomasz Kępa ............................  2  |  2
Tomasz Młynarczyk ......................  2  |  2
Krzysztof Grzymek ......................  2  |  2
Tamże Rzadkowczyk ......................  -  | 16
Sołtyska wdowa .........................  -  | 16
Rzadkowska wdowa .......................  -  | 16
Jakub Troyczak .........................  2  |  2
Mikołay Grzymek ........................  1  |  1
Matyasz Strażniczek ....................  2  |  2
Andrzey Ziętak .........................  1  |  1
Antoni Tokarczyk .......................  2  |  2
Antoni Wilczyński ......................  2  |  2
Frankowa Jardzykowa ....................  -  | 16
Józef Łapka ............................  2  | 17
Anka Wardężanka ........................  1  |  1
Bartosz Zdyb ...........................  2  |  2
Jan Ćwieka .............................  3  |  3
Matyasz Wilczyński .....................  2  |  2
Woyciech Wardęga .......................  2  |  2
Błażey Furman ..........................  2  |  2
Mikołay Kawka ..........................  2  |  2
Wdowa Szustakowina .....................  -  | 15
Świetlińska wdowa ......................  -  | 15
Matyasz Sidacz .........................  1  |  1
Józef Koza .............................  2  |  2
Marcin Ćwieka ..........................  2  |  2
                                Latus .. 282 |  3.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 152,
        "pagina": "fol. 76r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Wojciech Zakoński] / [Jan Boguta] / [Wawrzyniec Jardzyk] / [Jakub Latosiewicz] / [Magistrat Kraśnicki] / [Żydzi Kraśniccy]",
        "kategoria": "Regestr pogłównego i ordynacja 1744",
        "opis_sprawy": "Zakończenie Regestru Pogłównego 1744 r. (Góry i Podlesie: Wojciech Zakoński, Jan Boguta, Wawrzyniec Jardzyk, Jakub Latosiewicz; Summa Generalis 289 zł 10 gr) oraz ordynacja komisarza o wcześniejszym spisywaniu regestrów pogłównego (na 3 tygodnie przed św. Michałem albo przed marcem), zwoływaniu pospólstwa przy uchwalaniu sympel, bezwzględnym egzekwowaniu retentów fantami oraz porządku sądów wójtowskich i radzieckich (z zakazem tumultów i krzyków).",
        "kwoty_i_podatki": "Summa Generalis Pogłównego: 289 zł 10 gr (Dwieście ośmdziesiąt dziewięć, groszy dziesięć)",
        "transkrypcja": """[KOLUMNA 1]                 Złote | Grosze     [KOLUMNA 2]                 Złote | Grosze
Transport ................  282   |   3        Transport ................  286   |   7
Woyciech Zakoński ........    2   |   2        Wawrzyniec Jardzyk .......    2   |   2
Jan Boguta ...............    2   |   2        Jakub Latosiewicz ........    1   |   1
                   Latus..  286   |   7.            Summa Generalis .....  289   |  10.
                                               Dicitur Złotych Dwieście
                                               ośmdziesiąt Dziewięć groszy Dziesięć.

Że tedy iako się wyżey namieniło z tey kaźdey Rathie Pogłownego
nieiednakowe Summy wynikać mogą, przeto wcześnie na Tygodni
Trzy przed Sietnastym Dniem Marca albo Septembra Sławetny
Wóyt z Magistratem tudzież z wyżey pomienionemi Coaequato-
rami Regestr Pogłownego iako nayśumienniey nikogo nie ochra-
niaiąc tak y z Przedmieścia ułożą y Szafarzom do wybrania po-
dadzą przestrzegaiąc tego aby Exekucyi chorągwianey nie sprowa-
dzić Miastu, ale in tempore każdej Rathy wypłacone było.

Uchwały Sympel na wypadaiące Podatki wszelkie tak skarbowe
iako y potoczne nie pierwey będzie potrzeba Symplą wybierać konwo-
kowawszy Sławetny Wóyt Urząd Radziecki, Cechmistrzów, Ławników
y Wóytów Przedmieyskich, opowiedziawszy potrzebę tey Uchwały
na iakową Intencyą po trzeźwiu z rana obrachować powinni; także
Uchwałę w Xięgi zapisać maią, y po wybraney owey uchwale Ra-
chunek rzetelny z wyrażeniem każdej Expensy co, kędy y na co
Szafarze wydali, y obracali z temiż Szafarzami uczynić y w Xięgi
wpisać.

A gdyby przy wybieraniu Sympel y Pogłownego był kto uparty w odda-
waniu że naymnieysze Retenta tak z Sympel iako y z Pogłownego
nie będą żadne Exaktorom seu Szafarzom przyjmowane Praesentibus
deklaruie się. Więc takowego y to grożnie pozwala się y aby ludziom
ciąże nie ginęły na regestrach Szafarze notować będą co czyiego
będzie. A ktoby zaniedbał do Niedziel Czterech swoiey wykupić cią-
że w upomienionym czasie takowemu Pozew do Sądu Magistrat
wydać rozkaże taxę tey ciąży uczyni y sprzedać pozwoli, a co bę-
dzie nad składkę na owey ciąży temu czyia ciąża nie opiiaiąc go
rzetelnie oddać rozkaże.

Porządek Sądów tak Wóytowskiego z Ławnikami, iako y Radzieckiego
według wczesności, bogoboyności, uczciwości stron
wzaiemnie od stron obserwowany naprzód Chrystusa Pana na side
sądzącego, a potem Sądu Samego ma być zachowany: naybar-
dziey żeby Żony z Mężami do Sądów nie przystępowały, z tych
sądów wyuzdanych, bez żadnych nayprzod tumultów, hałasów, biesiad
y zniewagi, utrzymuiąc się. Żydów zaś ieżeliby która miała spra-
wę...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 153,
        "pagina": "fol. 76v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Wierzbowski] / [Magistrat Kraśnicki] / [Żydzi Kraśniccy]",
        "kategoria": "Ordynacja komisarska 1744",
        "opis_sprawy": "Dokończenie ordynacji komisarskiej z 1744 r.: regulacja sądów z udziałem Żydów, przywołanie dyspozycji ekonoma JP Wierzbowskiego z roku 1728 w sprawie utraty dawnych praw miejskich, nakaz zakupu polskiego Saxona in Quarto w ciągu ćwierci roku (ponieważ łaciński jest niezrozumiały), zakaz sprzedawania i zastawiania gruntów chrześcijańskich Żydom bez konsensu Ordynata oraz polecenie wizji bram, baszt, murów i dróg miejskich w 6 niedziel.",
        "kwoty_i_podatki": "Brak bezpośrednich kwot (ordynacja prawno-porządkowa)",
        "transkrypcja": """w Sądzie y ta do Sądu mieć dawnieysze Prawo powinna przestrzegać
... y zachowanego Sądu chwała Maiestat Sławetny Wóyt z
Ławnikami, iako y Sławetni Burmistrze dawnieyszemi Dyspozycyami
opisane zachować maią. Kto zaś będzie w którymkolwiek razie targać się
na Sąd lub w Sądzie krzyczeć, referuię się do dawnych Dyspozycyi
... nie posłusznych Sądowi...

Kiedy zaś od lat kilkunastu czyli kilkudziesiąt nie wiem za iakiem
sposobem zatracone iest Prawo Miasta Kraśnika służące, które
iest de necessitate potrzebne Miastu do zaszczytu ich samych Powagi y
Dobra Pospolitego, więc do tego Punktu reassumuiąc Punkt Noto-
wy do Im Pana Wierzbowskiego na ten Czas Ekonoma Ordynacyi
Zamoyskiey przy Dyspozycyi w Roku 1728 uczynioney Serio zaleca
się y przykazuie teraźnieyszemu Nowo obranemu Magistratowi
aby usilnie o to Prawo ad normam innych Praw Miast Ordy-
nackich u Jaśnie Wielmożnego Pana Dobrodzieia teraźnieyszego
starać się nie zaniedbali pod wielkiem Sądem y Grzywnami na Sam
teraźnieyszy Magistrat.

Lubo zaś maią dwa Saxony ieden Polski drugi Łaciński, obydwa
in Folio iednak gdy te Miastu non conveniunt ponieważ z nich
ani się czego nauczyć mogą ani o Fundamentach iak kto ma przy-
sięgać na iakie Urzędy informować się nie mogą, przeto zaleca się
Magistratowi teraźnieyszemu aby z Składek Publicznych pro
commodo communitatis Saxon in Quarto seu Porządek Prawa
Magdeburskiego między Ćwiercią Roku od Aktu ninieyszego
kupili.

Weymę także Sławetny Magistrat ostrzega aby żadnych Gruntów,
Placów, Ogrodów, Domostw chatup Katolickich Żydom bez konsen-
su wyraźnego Jaśnie Wielmożnego Im Dobrodzieia sprzedawać,
zastawiać, Arendować y sami się nie ważyli Mieszczanom y
Przedmieszczanom tegoż czynić nie dozwalali pod surową Karą
na Sam teraźnieyszy Magistrat.

Ponieważ zaś Bramy, Baszty, Mury koło Miasta, Parkany nie-
tylko za Przeszłego Magistratu ale y za dawnieyszego są poruy-
nowane y do tych czas nie są reparowane, o co aby teraźnieyszy
Magistrat nie był w przeszłym czasie penowany, Pozwala mu się
ażeby sobie wizyą tych przez Ławników uczynił y Xięgi zapi-
sał naydaley między Tygodniami Sześciu...
Których to Bram, Baszt, więzienia y wieży Mieyskiey, Murów y Par-
kanów koło Miasta, Dróg, Gościńców, Ulic po Mieście y Przedmie-
ściach według Dyspozycyi Im Pana Wierzbowskiego Ekonoma
teyże Xięgi opisanych bez odwłoki po następowały teraźnieysze...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 154,
        "pagina": "fol. 77r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Rzadkowski] / [Matyasz Wilczyński] / [Wojciech Wilczyński] / [Grzegorz Pilaszkiewicz] / [Matyasz Latosiewicz] / [Antoni Petrykowski] / [Matyasz Taraszkiewicz] / [Matyasz Łapka] / [Mikołaj Nowaczek] / [Wojciech Czeleja] / [Marcin Zdyb] / [Mikołaj Nowak] / [Bartłomiej Rzadkowski] / [Andrzej Rymarczyk] / [Krzysztof Czelej] / [Szymon Kołton] / [Jakub Troyczak] / [Antoni Tokarczyk] / [Jan Ćwieka] / [Krzysztof Grzymek]",
        "kategoria": "Rachunki skarbowe ok. 1744",
        "opis_sprawy": "Pierwsza część zestawienia percepty z sympel, podwodnego solnego i pogłównego na 8 rat (przed komisarzem Jakubem Piotrowskim): rozliczenia Rzadkowskiego, Matyasza Wilczyńskiego, szafarzy miejskich Wojciecha Wilczyńskiego i Grzegorza Pilaszkiewicza (25 sympel = 856 zł 21 gr), Matyasza Latosiewicza i Antoniego Petrykowskiego (2 symple = 95 zł 6 gr), oraz poborców z Piasku, Zarzecza, Gór i Podlesia (Latus 5119 zł 1 gr).",
        "kwoty_i_podatki": "Transport: 3 zł 23 gr; W. Wilczyński i G. Pilaszkiewicz (25 sympel): 856 zł 21 gr; M. Latosiewicz i A. Petrykowski (2 symple): 95 zł 6 gr; Latus: 5119 zł 1 gr",
        "transkrypcja": """                                              Złote | Grosze
                                Transport Lat.   3  |  23
U Rzadkowskiego wóyta przedmieyskiego .........   9  |  21
U Matyasza Wilczyńskiego wóyta przedmieyskiego
  zostawało złotych 11 gr 26 do szafarza oddał
  złotych 5 gr 2, Reszty u niego zostaie fl 6 gr 24 ... 5 | 2
Wybranych Sympel przez Sławet. Woyciecha Wilczyńskiego y
  Grzegorza Pilaszkiewicza Szafarzów Mieyskich in No 25 każ-
  da Sympla wynosząca po Złotych 23 gr 22 efficit ... 856 | 21
Item Matt. Latosiewicz y Antoni Petrykowski Sympel 2 ... 95 | 6
Item Szafarze na Podwody Solne z Miasta wybrali tylko ... 6 | -
Matyasz Taraszkiewicz Wóyt Przeszły z Przedmieścia
  z Piasku wybierał Sympel 2 Każda a fl 29 gr 8 efficit .. 96 | 27
Item Matyasz Łapka wybierał Sympel in No 7 ............. 169 | 12
Item Mikołay Nowaczek wybierał Sympel No 17 ............ 411 | 12
Item Woyciech Czeley wybierał Sympel in No 4 ...........  96 | 24
Item Marcin Zdyb wybierał Sympel in No 4 ...............  96 | 24
Item tenże wybierał według osobliwego Regestru ........ 112 | -
Item Mikołay Nowak na Podwody Solne wybierał ...........  20 | 24
Z Zarzecza Przedmieścia Bartłomiey Rzadkowski wy-
  bierał Sympel in No 11 każda wynosząca a fl 29 gr 13 ... 323 | 23
Item Andrzey Rymarczyk wybierał Sympel in No 17 ........ 500 | 11
Item Krzysztof Czeley wybierał Sympel in No 4 .......... 117 | 22
Item Szymon Kołton wybierał Sympel No 4 ................ 117 | 22
Item Andrzey Rymarz na Podwody Solne wybrał tylko ......  19 | 26
Item Szymon Kołton według osobliwego Regestru wybierał . 106 | 20
Z Gór y Podlesia Matyasz Wilczyński wybierał Sympel 4
  każda wynosząca po Złotych in No zł 24 gr 17 efit ....  96 | 8
Item Bartłomiey Zdyb wybierał Sympel in No 7 ........... 150 | 29
Item Jakub Troyczak wybierał Sympel in No 9 ............ 194 | 3
Item Antoni Tokarczyk wybierał Sympel in No 11 ......... 237 | 7
Item Jan Ćwieka wybierał Sympel in No 1 ................  21 | 17
Item Krzysztof Grzymek wybierał Sympel No 4 ............  86 | 8
Item Jakub Troyczak wybrał na Podwody Solne ............  19 | 4
Item Krzysztof Grzymek wybierał według osob. Regestru ..  84 | 4
Sławet. Wilczyński z Pilaszkiewiczem Szafarze wybierali
  z Miasta Pogłówne na Rath ośm ....................... 907 | 6
Item z Miasta Antoni Petrykowski z drugim na Rathę 1 ... 106 | 20
                                           Latus ....... 5119 | 1""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 155,
        "pagina": "fol. 77v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Antoni Petrykowski] / [Jan Firzer] / [Matyasz Taraszkiewicz] / [Matyasz Łapka] / [Mikołaj Nowaczek] / [Wojciech Troyczak] / [Wojciech Czelej] / [Marcin Zdyb] / [Bartłomiej Rzadkowski] / [Andrzej Rymarczyk] / [Krzysztof Czelej] / [Szymon Kołton] / [Matyasz Wiatrek] / [Bartłomiej Zdyb] / [Jakub Troyczak] / [Antoni Tokarczyk] / [Jan Ćwieka] / [Krzysztof Grzymek] / [Stefan Sawicz]",
        "kategoria": "Rachunki skarbowe ok. 1744",
        "opis_sprawy": "Dokończenie percepty pogłównego z Miasta i przedmieść (Piasek, Zarzecze, Podlesie) — łączna SUMMA PERCEPTY 7315 zł 21 gr 1 szel. — oraz początek Expensy (puszkarze za 22 kwartały 528 zł, dragonia nadworna 520 zł, JM Pan Sawicz od elekcji 116 zł, podwody winne 240 zł, podwody krymsolowe 60 zł, grobelne 140 zł; Latus 1797 zł 15 gr).",
        "kwoty_i_podatki": "SUMMA PERCEPTY: 7315 zł 21 gr 1 szel.; Expensa Latus: 1797 zł 15 gr",
        "transkrypcja": """                                             Złote | Grosze | Sz.
                               Transport fl. 5119  |   1    | -
Item na Rathę 1 Antoni Petrykowski sam wybierał .. 109 | 15 | -
Item na Rathę 1 Jan Firzer wybierał ............... 109 | 12 | -
Na Przedmieściu na Piasku Taraszkiewicz na Rathę 1 . 69 | 20 | -
Item Matyasz Łapka wybierał na Rath in No 3 ....... 206 |  6 | -
Item Mikołay Nowaczek wybierał na Rath No 3 ....... 185 | 17 | -
Item Woyciech Troyczak wybierał na Rathę 1 ........  55 | 12 | -
Item Woyciech Czeley wybierał na Rath 2 ........... 115 | 19 | -
Item Marcin Zdyb wybierał na Rathę 1 ..............  50 | 28 | -
Na Zarzeczu Rzadkowski wybierał na Rath 4 ......... 202 | 13 | -
Item Andrzey Rymarczyk na Rath wybierał 4 ......... 235 |  9 | -
Item Krzysztof Czeley wybierał na Rath 2 .......... 107 | 28 | -
Item Szymon Kołton brał na Rathę 1 ................  56 | 26 | -
Na Podlesiu Matyasz Wiatrek na Rathę 1 ............  60 |  - | -
Item Bartłomiey Zdyb na Rath 3 .................... 171 |  - | -
Item Jakub Troyczak na Rath 2 ..................... 122 |  3 | -
Item Antoni Tokarczyk na Rath 3 ................... 159 | 18 | -
Item Jan Ćwieka brał na Rathę 1 ...................  51 |  6 | -
Item Krzysztof Grzymek na Rathę 1 .................  39 | 26 | -
               SUMMA PERCEPTY fl ............... 7315 | 21 | 1.
    Dicitur Siedm Tysięcy Trzysta Piętnaście Złotych Groszy
    Dwadzieścia Jeden Pieniądz ieden.

Którey takową pokazuią Expensę:
Puszkarzom za kwartałów Dwadzieścia y Dwa
  rachuiąc za ieden kwartał po fl 22 za kwitami .. 528 |  - | -
Dla tychże Puszkarzów zieżdzaiących po te Pienią-
  dze pro Victualibus y za Fury wydano ........... 107 | 15 | -
Na Porcye Dragonyi Nadworney za kwitami wypłaco-
  no ad diem 20 Marty Anni Praesentis ........... 520 |  - | -
Dla tychże zieżdzaiących pro Victualibus iako też
  za Owies y Siano dla koni ......................  20 |  - | -
JM Panu Sawiczowi od Elekcyi Nowego Magistratu ... 116 |  - | -
Dla tegoż Jmci pro Victualibus za Owies y Siano ..  30 |  - | -
Za Podwody Winne za kwitem wypłacili ............. 240 |  - | -
Za Podwód krymsolowych za kwitem wydali ...........  60 |  - | -
Grobelnego z Miasta y Przedmieściami za kwitem ... 140 |  - | -
                                      Latus fl ... 1797 | 15 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 156,
        "pagina": "fol. 78r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Taroczkiewicz] / [Derbedrasiewicz] / [Pinkwasowa Stara] / [Arendarz Kraśnicki] / [Szachna Bakałarz] / [Szachna (syn korzennik)] / [Berek Chajka] / [Szloma Wigdorowicz] / [Jarosławski Żyd]",
        "kategoria": "Rachunki skarbowe ok. 1744",
        "opis_sprawy": "Dokończenie Expensy (SUMMA Generalis Expensy 7315 zł 21 gr 1 szel. równoważąca Perceptę wraz z retentami): m.in. parkanowe 140 zł, P. Taroczkiewiczowi pisarzowi Trybunału 26 zł 20 gr, P. Derbedrasiewiczowi pisarzowi sądów 40 zł, pogłówne za 11 rat (oprócz Żydów) 2811 zł 7 gr, deputatowi na Trybunał 175 zł 27 gr, wyderkaf do kościoła 12 zł 15 gr, spłaty długów (Pinkwasowa Stara 30 zł, Szachna Bakałarz 145 zł 15 gr, Szloma Wigdorowicz 152 zł, Berek Chajka 12 zł, Jarosławski 29 zł), defalki pogorzelcom 157 zł 23 gr oraz niedobranych na retentach 996 zł 1 gr.",
        "kwoty_i_podatki": "Transport: 1797 zł 15 gr; Pogłówne 11 rat: 2811 zł 7 gr; Spłaty długów żydowskich: ok. 390 zł; Retenta niedobrane: 996 zł 1 gr; SUMMA Generalis Expensy: 7315 zł 21 gr 1 szel.",
        "transkrypcja": """                                             Złote | Grosze | Sz.
                               Transport ....... 1797 | 15 | -
Parkanowego z Miasta y Przedmieściami za kwitem .. 140 |  - | -
P. Taroczkiewiczowi Pisarzowi Trybunału Zamoyskiego 26 | 20 | -
P. Derbedrasiewiczowi itidem Pisarzowi tych Sądów . 40 |  - | -
Pogłównego za Rath 11 za każdą płacę według kwitów
  po Złotych 255 gr 17 oprócz Żydów ............. 2811 |  7 | -
Kwitowego na każdą Rathę po Tynfów 3 efficit ....  42 | 24 | -
Posłańcom odwożąc te Pogłówne na drogi wydano ...  35 |  - | -
Deputatowi na Trybunał Zamoyski wydano .......... 175 | 27 | -
W zdawaniu Rezydencyi ieden drugiemu przy przy-
  niesieniu Praw za Trunki .......................   5 |  - | -
Wyderkafu z Pustych Pól do kościoła Kraśnickiego .  12 | 15 | -
Przy odbieraniu Czynszów iako też y przy spisaniu
  Rewizyi w Kluczu Kraśnickim pro Victualibus y na obrok 10 | - | -
Prowizyi od Pożyczanych Pieniędzy wypłacono ......  30 |  - | -
Na Honorarium dla rożnych Imciów ................. 139 |  - | -
Słudze Mieyskiemu na boty y sukmanę ..............  22 | 12 | -
Pinkwasowey Starey zatrzymanego Długu ............  30 |  - | -
Arendarzowi Kraśnickiemu Długu ...................   3 |  - | -
Ruskiey? Żydowi zaległego długu ..................  12 |  - | -
Szachnie Bakałarzowi zaległego długu ............. 145 | 15 | -
Szachnie synowi korzennikowemu ...................  10 |  - | -
Berkowi Chayce Żydowi ............................  12 |  - | -
Salowi [Szlomie?] Wigdorowiczowi Żydowi .......... 152 |  - | -
Jarosławskiemu Żydowi ............................  29 |  - | -
Posłańcom z Przechodzącemi Żołnierzami wysełaiąc
  iako też y w Mieyskim Interessie na drogi ......  64 | 26 | -
Za Podwody po kamienie do Młynów iezdząc iako
  też y z przechodzącemi Żołnierzami tudzież y w
  Mieyskich Interessach wysełaiących ............. 154 |  - | -
Wóytom Przedmieyskim defalkowano w Symplach
  tudzież y innym Pogorzałym Ludziom ............. 157 | 23 | -
Na Exekucye wybieraiąc Podatki przez te lata ..... 101 |  - | -
Niedobranych u ludzi bo iedni pogorzeli drudzy też
  zubozeli y wymarli ............................. 996 |  1 | -
              SUMMA Generalis Expensy ........... 7315 | 21 | 1.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 157,
        "pagina": "fol. 78v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Szymon Marszałek] / [Franciszek Połokowicz] / [Antoni Petrykowski] / [Grzegorz Pilaszkiewicz] / [Mikołaj Biegaj] / [Szymon Szankiewicz] / [Andrzej Sadowski] / [Józef Sadowski] / [Michał Łożoniak] / [Magistrat Kraśnicki]",
        "kategoria": "Elekcja Magistratu ok. 1744",
        "opis_sprawy": "Zatwierdzenie rozliczenia retentów (wobec wymarcia i zubożenia części płatników poborcy otrzymują kwitację pod warunkiem przekazania regestrów pod pieczęcią miejską) oraz Elekcja Nowego Magistratu Miasta Kraśnika: wójt Szymon Marszałek, radzieccy Franciszek Połokowicz, Antoni Petrykowski, Grzegorz Pilaszkiewicz, Mikołaj Biegaj, deputat na Trybunał Zamoyski Szymon Szankiewicz, pisarz miejski Andrzej Sadowski, egzaktorowie / szafarze Józef Sadowski i Michał Łożoniak.",
        "kwoty_i_podatki": "Wspomniane retenta z regestrów bliskie 1000 zł",
        "transkrypcja": """Po wysłuchanych tedy modo ut supra tak z Sympel iako y Pogłówne-
go tudzież innych Potocznych Uchwał z Poborców y Wóytów Przed-
mieyskich Rachunkach; Luboli ciż sami Poborcy znaczney Summy
na Retentach u ludzi Regestrami przed całey Publice weryfikowa-
nemi Produkuią blisko do Tysiąca Złotych Polskich Jednak gdy
tych przez wymarcie ludzi niektórych, inszych zaś przez rożne
inszych przez zubożenie niektórych pogorzenie Exekucyować tru-
dno przeto też ten Regestr Retentowy nie zostawuie, ale się ma-
ią dokumenta Mieyskie Pieczętować Pomienionym Poborcom z
którymi ... ponieważ ... między Mieyskich nie zostało, przeto Praesentibus wszystkich
Kwituie się. Jako zaś wszystkie Sprawy nasze in Dei Nomi-
ne zaczynane być powinny, tak po wysłuchaniu Wotywy de
Spiritu Sancto ad Sollennitatem Elekcyi Nowego Magistratu
przystąpiłem; ex Votis tedy tak od Przeszłego Magistratu iak od
Cechów, Pospólstwa Całego y Wóytów Przedmieyskich tudzież od
Synagogi suo ordine prolatis prawdziwie Dictante Spiritu San-
cto, Na Urzędy Miasta tuteyszego są obrani:
  Na Urząd Wóytowski Sławet. Szymon Marszałek.
  Na Urząd Radziecki Sławetni:
    Franciszek Połokowicz
    Antoni Petrykowski
    Grzegorz Pilaszkiewicz
    Mikołay Biegay.
  Deputat na Trybunał Zamoyski Sław. Szymon Szankiewicz.
  Pisarz Mieyski Sławetny Andrzey Sadowski.
  Exaktorowie seu Szafarze: Józef Sadowski, Michał Łożoniak.

Ci tedy nowo obrani Urzędnicy, osobliwie Sławetni Antoni Pe-
trykowski, Grzegorz Pilaszkiewicz y Mikołay Biegay wprzód
na Urzędy Ławników, a potym zaś in facie Całego Pospólstwa
na Urzędy swoie Wóytowski, Radzieckie, Pisarski y Exaktorski
observata Juramentorum Sollennitate Rothami w Saxonie
opisanemi przysięgi swoie wykonali; Sławetny tylko Szymon
Szankiewicz Deputat ze swoią Przysięgą na Naypierwszą Ka-
dencyą Trybunału Zamoyskiego de more et consuetudine do tegoż
Sądowego wykonania Juramentu odsyła się. Któremu to Nowe-
mu Magistratowi Urzędów ich życzę od Pana Boga wszelkie Bero-
slawieństwo oraz napominam aby pamiętaiąc na Przysięgę Swoią
w Sądach swoich iako naylepiey się obchodzili, miłość wzaiemną,
uczciwość, rewerencyą ieden drugiemu należytą zachowali...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 158,
        "pagina": "fol. 79r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Wierzbowski] / [Żydzi Kraśniccy] / [Magistrat Kraśnicki] / [Ksiądz Proboszcz Kraśnicki]",
        "kategoria": "Ordynacja komisarska ok. 1744",
        "opis_sprawy": "Ordynacja komisarska z tej samej sesji: przywołanie dyspozycji ekonoma JP Wierzbowskiego przeciw zbytniemu uciskaniu ubogich, zakaz pieczenia chleba i kurzenia gorzałki w święta oraz trzymania kucharek katolickich u Żydów, nakaz posiadania drabin i osęków przeciw ogniowi, napomnienie o nadmiernym pobieraniu wyderkafu (brano po 8 zł od 100 zł zamiast nakazanych dekretem 7 zł dla kościoła kraśnickiego), nakaz rzetelnych kadencji burmistrzów, szarwarków do młyna miejskiego i punktualnego wypłacania pensji deputatowi, słudze, stróżowi oraz szafarzom.",
        "kwoty_i_podatki": "Wyderkaf do kościoła: 7 zł od 100 zł (zamiast bezprawnie branych 8 zł)",
        "transkrypcja": """...my Nowo Obranemu Magistratowi serio zaleca się.
Jako zaś wiele w innych Delegatów Dyspozycyach a naybardziey w dawney
Pana Wierzbowskiego Ekonoma danye obszernie maią sobie opisane dla
dla Pospólstwa tudzież donoszą w Niedziele y Święta Urzędnicy Cechowi
że Żydzi gorzałki warzą, chleb pieką, y kucharki Katolickie w domach
trzymaią, także za niewydaniem Stróżom nocnym, y respektem przestrzegania Ognia Drabin przy Domostwach na
Dachy, Kadzi z wodami przed Domami, Osęków etc. aby uchoway
Boże pod czas ognia do ratowania ocalenia na te Punkta wszystkie
teraźnieyszemu Nowo obranemu Magistratowi do wynalezienia
y wypełnienia reassumuiąc y serio przykazuię aby te nie raz ale kilka
razy przeczytawszy do Skutku przyprowadzili y przywiedli.
Kiedy zaś tak Żydzi iako y Katolicy tak są nieostrożni ludzie i tyle
razy ztąd ruiny znaczney podupadli że chodząc po Rynku po-
między Domami Stodołami, Chlewami etc. z lulkami y sami go-
spodarze w nocy z łuczywem pozwalaią Zaczem zabiegaiąc dal-
szemu ztąd nieszczęściu przykazuię Nowo obranemu Magistrato-
wi aby miał o tym pilny Dozór y przezorność y o tym się pilnie do-
wiadował. Ktoby zaś był zuchwały y takowego to więzieniem, grzy-
wnami, a nareszcie plagami na rynku karał nikomu nie
folguiąc.

Że zaś według Dekretów Trybunalskich y kondescensyonalnych z nie-
których Placów, Ogrodów, Domostw etc. przychodzi Summę pła-
cić Wyderkafu od Sta Złotych po Siedmiu Złotych które sam
Magistrat wybierać zwykł y Kościołowi Kraśnickiemu za kwita-
mi oddawać A że niektórzy ludzie z Przeszłych Burmistrzów
ważyli się wybierać po Złotych ośm więc aby teraźnieyszy Ma-
gistrat nie ważył się od Złotych sta po złotych ośm wybierać ale
po złotych siedm tylko według Dekretu napominam.

Sławetni Burmistrze rezydencye każdy swoie aby według opi-
sania w dawnieyszych Dyspozycyach obrządkiem należytym
odprawowali iniungitur.

Respektem Szarwarków do Reparacyi Młyna Mieyskiego etiam re-
spektem Winniarzów aby ich od roboty nie odrywać reassumuntur
Punkta S. P. Im Pana Wierzbowskiego Ekonoma Annorum 1719 et 1722
nakazuiąc Magistratowi aby według tych sprawowali się.
Pensye Deputatowi, Słudze y Stróżowi Mieyskim, Szafarzom, aby
punktualnie według zgody postanowienia y zwyczaiu dawnego
wypłacenie corocznie z Składek Publicznych tego Magistrat tera-
źnieyszy mieć będzie animadwersyą y przestrogę.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 159,
        "pagina": "fol. 79v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Szachna Bakałarz] / [Blumberg (Marszałek)] / [Żydzi Kraśniccy] / [Magistrat Kraśnicki] / [Derbedrasiewicz] / [Jakub Piotrowski]",
        "kategoria": "Dekret i podpis komisarza ok. 1744",
        "opis_sprawy": "Uregulowanie pożyczki 110 zł zaciągniętej przez Magistrat u Szachny Bakałarza (Żyda kraśnickiego) na sprawę kościelną — zmniejszenie narosłej 8-letniej prowizji przez komisarza do 50 zł za zgodą Szachny, przypomnienie Żydom o równej partycypacji w podatkach z katolikami i odesłanie prośby Magistratu do Marszałka JP Blumberga, zachowanie kwitów wojennych (dragonyi, saskich, porcyjnych, parkanowych) oraz podpis komisarza Jakuba Piotrowskiego Ekonoma.",
        "kwoty_i_podatki": "Kapitał długu u Szachny Bakałarza: 110 zł; uzgodniona prowizja: 50 zł",
        "transkrypcja": """Szachnie Bakałarzowi Żydowi kraśnickiemu na sprawę kościoł-
kowi pożyczył był Złotych 110 od których na ten czas pozwolił
był Magistrat Prowizyi na Tydzień po Złotemu iednemu od Sta
który kapitał z teyże prowizyi przez lat ośm przeszły Magistrat zastawił
y in parte z Prowizyi wypłacił gdy tedy pomienioną Prowizyą
według asekuracyi dopominaią się, z teraźnieyszym Nowo obra-
nym Magistratem za Summę Złotych Pięćdziesiąt przy przytomno-
ści moiey zgodził się więc te według kartki moiey temuż Żydo-
wi daney na Termin oddać będzie powinien z pieniędzy Mieyskich.
Że Nacya Katolicka Miasta Kraśnika do Żydów ma swoie Preten-
sye ażeby według dawnieyszych ImPP. Delegatów Dyspozycyi
do wszelkich Podatków iako to Pogłównego, Parkanowego, Repa-
racyi Murów, Bram, Parkanów, Młyna, Grobli, Dróg, Ulic, Gościńców
etc. byli Żydzi zarówno do Katolików przykładnemi; Którzy Ży-
dzi przez Instrument J. W. Im Dobrodzieia do Dyspozycyi
Im Pana Blumberga Marszałka są dysponowani, Sławetny Magistrat te-
raźnieyszy gdy Im Pan Blumberg Marszałek na Dyspozycyą
swoię do Żydów Kraśnickich ziechać o to wszystko Im Pana
Marszałka Imieniem całego Miasta y Pospólstwa upraszać będą
y ad mentem Dyspozycyi dawnieyszych Respektem ostrożności
Ognia, Drabin, Kadzi z wodami, Osęków, Stróżów nocnych etc.
iniunkcyą iego przez swoią Dyspozycyą supplikować maią.
Przy teraźnieyszey Woycie zastawuią się Kwity Pogłówniany
ostatniey Rathy Marcowey, Puszkarzki, Dragonyi Nadworney
Porcyalny, Grobelnego, Parkanowego, Podwód winnych, Pod-
wód Sołowych et c. P. Derbedraszewicza Pisarza Trybunału Za-
moyskiego.
Którą to Dyspozycyą do wykonania Sławetnemu Magistratowi
Kraśnickiemu własną podpisuię ręką. Datt ut supra.
                                Jakub Piotrowski Ekon.
                                                       m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 160,
        "pagina": "fol. 80r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Tomasz Antoni Zamoyski] / [Jędrzej Sadowski] / [Magistrat Kraśnicki] / [Żydzi Kraśniccy]",
        "kategoria": "Komisja elekcyjna 11 VII 1746",
        "opis_sprawy": "Otwarcie nowej komisji elekcyjno-rachunkowej 11 lipca 1746 r. z mocy ordynata Tomasza Zamoyskiego (już jako Wojewody Lubelskiego), wywołane skargami pospólstwa chrześcijańskiego i żydowskiego, że przez trzy lata urzędnicy sami rządzą i obracają symple; rozpoczęcie od rachunków pisarza miejskiego Jędrzeja Sadowskiego i egzaktorów.",
        "kwoty_i_podatki": "Brak (prolog aktu z 11 VII 1746 r.)",
        "transkrypcja": """Działo się w Kraśniku Jede-
nastego Dnia Lipca Ty-
siącznego Siedmsetnego Czter-
dziestego Szustego Roku.

Nietylko ex munere funkcyi na mię przez
JW. Imci Pana Thomasza na Zamościu
Ordynata Zamoyskiego Wojewody Lubelskie-
go Pana y Dobrodzieia włożoney obseruiąc
Prawa Ordynacyi Zamoyskiey tu do Miasta
Kraśnika na Obranie Nowego Magistratu zie-
chałem, ale też niektórych z Pospólstwa tak
Nacyi Chrześciańskiey iako y Żydowskiey, an-
nuendo Affectationi że iuż trzeci Rok iak rzą-
dy swoie prowadzą Urzędnicy aby wiedzieli ia-
kim sposobem uchwalone przez ten czas obróci-
ły się Symple; przystąpiłem naprzód iuxta praxim
antiquam do Rachunków wszelkich Percept
y Expens, z których Sławetny Jędrzey Sadowski
Pisarz mieyski z rożnemi Exaktorami taką
iako niżey oddaią racyą:""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 161,
        "pagina": "fol. 80v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Franciszek Połokowicz] / [Antoni Petrykowski] / [Mikołaj Biegaj] / [Grzegorz Pilaszkiewicz] / [Kamiński] / [Bractwo Ś. Różańca]",
        "kategoria": "Rachunki skarbowe 1744–1746",
        "opis_sprawy": "Tabela percepty za okres od 5 IV 1744 r. do 11 VII 1746 r.: wpływy z sympel za rezydencji Franciszka Połokowicza (3 symple, 272 zł 3 gr), Antoniego Petrykowskiego (5 sympel, 451 zł 25 gr), Mikołaja Biegaja (4 symple, 366 zł 10 gr; 3 symple, 269 zł 3 gr), Grzegorza Pilaszkiewicza (3 symple, 268 zł 18 gr), pożyczki u JP Kamińskiego (114 zł) i Bractwa Ś. Różańca (12 zł 10 gr), opłaty od rzeźników z jatek (40 zł), od Żydów za szarwarki (74 zł), prowent ratuszny za 2 lata po 70 zł (140 zł) oraz 4 raty pogłównego z lat 1744–1746 -> In Summa Percepty 3167 zł 25 gr.",
        "kwoty_i_podatki": "Symple: 272.3 + 451.25 + 366.10 + 268.18 + 269.3; Pożyczki i prowent: 114 + 40 + 74 + 12.10 + 140; Pogłówne (4 raty): 304.14 + 262.22 + 270.5 + 284.5; In Summa Percepty: 3167 zł 25 gr",
        "transkrypcja": """Rachunek wszelkich Percept y Expens zaczy-
naiących się a d. 5 Aprilis Anni 1744 ad
d. 11 Julij Ani 1746 konczących:

Percepta Pieniędzy Symplowych.              Złote | Grosze | Sz.
Za rezydencyi Sławetnego Franciszka Połoko-
  wicza uchwalono Sympel trzy, każdą
  należałoby rachować według ułożenia
  przy przeszłey Elekcyi po fl 109 gr 20
  ale że dwóch czyli trzech Gospodarzów
  uchybiono y nie położono do Regestru
  Symplowego zaczyn według podanych
  Regestrów Pisarskich kładzie się Summy fl ... 272 | 3  | -
Za rezydencyi Sław. Antoniego Petrykowskiego
  uchwalono Sympel pięć, które similiter
  według Regestrów Pisarskich kładą się fl .... 451 | 25 | -
Za Rezydencyi Sław. Mikołaia Biegaia uchwa-
  lono Sympel cztery które simili modo kładą się 366 | 10 | -
Za Rezydencyi Sławetnego Grzegorza Pilaszkowi-
  cza uchwalono Sympel trzy, które simili
  modo kładą się .............................. 268 | 18 | -
Za Rezydencyi Sławetnego Mikołaia Biegaia
  uchwalono Sympel trzy ........................ 269 |  3 | -
Pożyczono u JPa Kamińskiego ................... 114 |  - | -
Od Rzeźników z Jatek ..........................  40 |  - | -
Od Żydów za Szarwarki .........................  74 |  - | -
Pożyczonych u Bractwa S. Różańca ..............  12 | 10 | -
Prowentu Ratusznego na Rok fl 70 eff. ......... 140 |  - | -

Percepta Pogłównego z uchwał, na Raty ut infra
Na Ratę prbl. Sept. 1744 patuit z uchwały ..... 304 | 14 | -
Na Ratę Mar. 1745 patuit ...................... 262 | 22 | -
Na 7br. Ani eiusdem patuit .................... 270 |  5 | -
Na Ratę Marcową Ani 1746 patuit ............... 284 |  5 | -

            In Summa Percepty fl ............. 3167 | 25 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 162,
        "pagina": "fol. 81r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Jakub Piotrowski] / [Będziński]",
        "kategoria": "Rachunki skarbowe 1744–1746",
        "opis_sprawy": "Pierwsza karta Expensy za okres 1744–1746: puszkarzom do Fortecy Zamojskiej za 9 kwartałów (216 zł + 42 zł 1 gr 2 szel.), dragonii nadwornej za 12 miesięcy zimowych 1745–1746 (194 zł + 6 zł 17 gr), podwody po wino do Węgier 1744 (240 zł), podwody solne (120 zł), parkanowe 1745 (200 zł), pogłówne za 4 raty po 256 zł (1024 zł), JP Piotrowskiemu od elekcji (144 zł) i Będzińskiemu pisarzowi jego (12 zł 15 gr) — Latus 2220 zł 12 gr 2 szel.",
        "kwoty_i_podatki": "Expensa Latus: 2220 zł 12 gr 2 szel.",
        "transkrypcja": """Expensa Pieniędzy                           Złote | Grosze | Sz.
Puszkarzom do Fortecy Zamoyskiey za
  kwartałów dziewięć według kwitów
  JP Kapitana Ławe [?] wypłacono ad 7br.
  Anni 1746 inclusive fl .................... 216 |  - | -
Dla tychże Puszkarzów expensy rożney
  tudzież za Podwody fl .....................  42 |  1 | 2
Lepungu Dragonyi Nadworney z miesięcy
  zimowych dwanaście to iest Ani 1745
  et 1746 wypłacono według kwitów fl ........ 194 |  - | -
Na tychże expensy patet fl .................   6 | 17 | -
Za podwody po Wino do Węgier p 1744 fl ...... 240 |  - | -
Za Podwody solne wypłacono p 1745 fl ........ 120 |  - | -
Parkanowego p 1745 według kwitu fl .......... 200 |  - | -
Exekucyi na wikt otoż Parkanowe fl ..........   2 |  6 | -
Pogłównego od Chrześcian (excepto Żydów)
  wypłacono według kwitów Deputackich
  za Rath cztery includendo Ratham
  Martij A. 1746 na każdą po fl 256 fl ..... 1024 |  - | -
Na Exekutorów otoż Pogłówne, iako też na
  podarunki &c. y na drogę odwożąc ..........  15 | 21 | -
Na drogę temu co odwoził pieniądze Parkanowe .   3 |  9 | -
JP Piotrowskiemu od uczynioney Elekcyi fl ... 144 |  - | -
Będzyńskiemu Pisarzowi Jego od pisania
  y co napił fl .............................  12 | 15 | -
                                   Latus - fl 2220 | 12 | 2.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 163,
        "pagina": "fol. 81v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Scholasteria Sandomierska] / [Strażnik Miejski] / [Sługa Miejski] / [Pisarz Trybunału Zamojskiego] / [Deputat na Trybunał]",
        "kategoria": "Rachunki skarbowe 1744–1746",
        "opis_sprawy": "Druga karta Expensy (Continuatur expensa Pieniędzy): honoraria (60 zł 22 gr), pisarz prowentowy (11 zł 7 gr), fury pod żołnierzy (30 zł 9 gr), posłańcy (24 zł), rekruty do garnizonu (10 zł 23 gr), exekucja z Scholasterii Sandomierskiej (4 zł), egzekutorowie (42 zł), Pisarz Trybunału Zamojskiego (26 zł 20 gr), Deputat na Trybunał (105 zł), Strażnik Miejski (4 zł), Sługa Miejski stary i nowotny (52 zł 20 gr 1 szel.), trunek przy przeniesieniu Ksiąg Miejskich (1 zł 15 gr) — Latus 2661 zł 23 gr.",
        "kwoty_i_podatki": "Transport: 2220 zł 12 gr 2 szel.; Latus: 2661 zł 23 gr",
        "transkrypcja": """Continuatur expensa Pieniędzy               Złote | Grosze | Sz.
                         Transport Lati fl  2220 | 12 | 2
Na honoraria dla rożnych patet fl ...........  60 | 22 | -
Na Pisarza Prowentowego podczas rewizyi fl ..  11 |  7 | -
Za Fury pod Żołnierzy &c. fl ................  30 |  9 | -
Posłańcom w Interessach Mieyskich z uni-
  wersałami, jako też za owies na potrzebę ...  24 |  - | -
Kozakom y innym przeieżdzaiącym z li-
  stami &c. pro Victualibus fl ..............   8 |  - | -
Na Żołnierzy rożnych przechodzących fl ......  22 |  - | -
Na Tatarów przeieżdzaiących expensy fl ......   2 | 18 | -
Na Exekucyą z Scholasteryi Sandomirskiey ....   4 |  - | -
Dla Rekrutów do Garnizonu p victualibus .....  10 | 23 | -
Na Deputatów czynszowych expensy fl .........  19 |  6 | -
Prowizyi od pożyczanych pieniędzy fl ........  14 | 20 | -
Mistrzowi y Hyclowi przechodzącym fl ........   2 |  - | -
Exekutorom Składki Symplowe y
  Pogłówniane tudzież potoczne expensy fl ...  42 |  - | -
Pisarzowi Trybunału Zamoysk. solutum fl .....  26 | 20 | -
Deputatowi na Trybunał Zamoyski fl .......... 105 |  - | -
Strażnikowi Mieyskiemu fl ...................   4 |  - | -
Słudze Mieyskiemu tak Staremu
  iako y nowotnemu na suchedni &c. fl .......  52 | 20 | 1
Za trunek przy przeniesieniu Ksiąg Mieysk. ..   1 | 15 | -
                                   Latus fl  2661 | 23 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 164,
        "pagina": "fol. 82r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Michałek] / [Szachna Bakałarz] / [Ratuszny] / [Berek Żyd] / [Maliński] / [Szymon Eliaszowicz] / [Abcio] / [Kisiel]",
        "kategoria": "Rachunki skarbowe 1744–1746",
        "opis_sprawy": "Zakończenie Expensy (Summa Expensy z Retentami 3153 zł 10 gr 1 szel.): donatywa dla burmistrzów (16 zł), drzewa na młyn (7 zł 28 gr), reparacja Bramy (13 zł 21 gr 1 szel.), pochowanie ubogich zmarłych (2 zł 1 szel.), wyrobienie kłody z dachem do mierzenia zbóż (9 zł 12 gr), wypłacenie długów (Szachna Bakałarz 50 zł, Ratuszny z łaźni 18 zł, Żyd Berek 2 zł, P. Maliński 27 zł, Szymon Eliaszowicz 5 zł, Abcio 6 zł 3 gr, Kisiel 1 zł 28 gr) oraz potrącenia i retenta (99 zł 20 gr, 180 zł 8 gr, 26 zł 21 gr).",
        "kwoty_i_podatki": "Transport: 2661 zł 23 gr; Spłata długów: 110 zł 1 gr; Retenta symplowe: 180 zł 8 gr; Retenta pogłówniane: 26 zł 21 gr; Summa Expensy z Retentami: 3153 zł 10 gr 1 szel.",
        "transkrypcja": """Continuatur Expensa Pieniędzy                Złote | Grosze | Sz.
                             Transport fl .. 2661 | 23 | -
Za Trakt y Trunek na Boże Ciało y święta fl .  10 | 14 | -
Za Papier na potrzebę Mieyską fl ............   5 |  5 | -
Za Wagę nową do Ratusza fl ..................   7 | 15 | -
PP. Burmistrzom Donatywy według
  dawnego zwyczaiu na rok a fl 8 eff. fl ....  16 |  - | -
Michałkowi od rżnięcia drzewa na Młyn
  tudzież Majstrowi od obrabiania fl .........   7 | 28 | -
Na reparacyą Bramy patet expensy fl .........  13 | 21 | 1
Za Siano na potrzebę Mieyską fl .............   3 |  - | -
Za Płótno na Worki pieniężne ................   - |  9 | -
Od pochowania Ubogich zmarłych fl ...........   2 |  - | 1
Za kłodę y Majstrowi od wyrobienia do
  mierzania Zbóż, miary, iako też y dach
  nad nią postawiony fl .....................   9 | 12 | -
[Wypłacenie Długów:]
  Szachnie Bakałarzowi fl ...................  50 |  - | -
  Ratusznemu temu z Łaźnie fl ...............  18 |  - | -
  Żydowi Berkowi fl .........................   2 |  - | -
  P. Malińskiemu fl .........................  27 |  - | -
  Szymonowi Eliaszowiczowi fl ...............   5 |  - | -
  Abciowi długu fl ..........................   6 |  3 | -
  Kisielowi długu fl ........................   1 | 28 | -
Potrętów Symplowych y Pogłównianych
  według Regestrów podanych fl ..............  99 | 20 | -
Retentów Symplowych ut infra fl ............. 180 |  8 | -
Retentów Pogłównianych fl ...................  26 | 21 | -
                  Summa Expensy z Retentami  3153 | 10 | 1.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 165,
        "pagina": "fol. 82v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Michał Łożoniak] / [Józef Sadowski] / [Szymon Kołtonek] / [Krzysztof Grzymek] / [Maciej Dryga] / [Maciej Zdyb] / [Augustyn Piasecki] / [Łukasz Macąb] / [Marcin Zdyb] / [Antoni Tokarczyk] / [Maciej Bryczek] / [Tomasz Krasowski] / [Tomasz Lachon]",
        "kategoria": "Justyfikacja retentów 1746",
        "opis_sprawy": "Szczegółowa justyfikacja retentów z sympel (In Summa Rett Symplow 180 zł 8 gr) oraz początek justyfikacji retentów pogłównianych (Latt Rett 11 zł 10 gr) z podziałem na poszczególnych poborców z lat 1744–1746 (m.in. Michał Łożoniak, Józef Sadowski, Szymon Kołtonek, Krzysztof Grzymek, Maciej Dryga, Łukasz Macąb, Marcin Zdyb, Antoni Tokarczyk, Maciej Bryczek, Tomasz Krasowski, Tomasz Lachon).",
        "kwoty_i_podatki": "In Summa Rett Symplow: 180 zł 8 gr; Justificatio Retentów Pogłównianych (cz. 1): 11 zł 10 gr",
        "transkrypcja": """Justyfikacya Retent supra wyrażonych        Złote | Grosze
Michał Łożoniak y Józef Sadowski zostali fl ..  1 |  1
Szymon Kołtonek fl ...........................  2 | 20
Krzysztof Grzymek fl .........................  6 |  4
Maciey Dryga y Józef Sadowski fl .............  9 | 14
Maciey Zdyb fl ...............................  6 |  2
Szymon Kołtonek fl ...........................  8 | 26
Augustyn Piasecki fl .........................  4 | 13
Maciey Dryga y Łukasz Macąb fl ............... 12 |  7
Marcin Zdyb fl ...............................  3 | 26
Szymon Kołtonek fl ...........................  5 |  5
Antoni Tokarczyk fl ..........................  6 |  6
Maciey Bryczek, Tomasz Krasowski fl ..........  - | 15
Marcin Zdyb fl ...............................  2 | 15
Tomasz Lachon fl .............................  3 | 16
Antoni Tokarczyk fl ..........................  2 | 16
Maciey Bryczek y Tomasz Krasowski fl ......... 42 | 10
Marcin Zdyb fl ............................... 13 | 14
Tomasz Lachon fl ............................. 19 |  -
Antoni Tokarczyk fl .......................... 30 |  8
                    In Summa Rett Symplow .... 180 |  8.

Justificatio Retentów Pogłównianych:
Marcin Zdyb pozostał fl ......................  1 | 28
Szymon Kołtonek fl ...........................  1 |  9
Krzysztof Grzymek fl .........................  - |  8
Maciey Dryga, Józef Sadowski fl ..............  1 | 20
Marcin Zdyb fl ...............................  1 |  9
Szymon Kołtonek fl ...........................  4 | 26
                                  Latt Rett fl 11 | 10.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 166,
        "pagina": "fol. 83r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Maciej Dryga] / [Łukasz Macąb] / [Marcin Zdyb] / [Szymon Kołtonek] / [Antoni Tokarczyk] / [Maciej Bryczek] / [Tomasz Krasowski] / [Tomasz Lachon] / [Szymon Marszałek] / [Szymon Szankiewicz] / [Grzegorz Pilaszkiewicz] / [Antoni Petrykowski] / [Wojciech Połokowicz] / [Mikołaj Okoń] / [Andrzej Sadowski]",
        "kategoria": "Elekcja Magistratu 11 VII 1746",
        "opis_sprawy": "Dokończenie retentów pogłównianych (In Summa Rett Pogłównianych 26 zł 21 gr, niedobór percepty 14 zł 6 gr 2 szel.) oraz uroczysta Elekcja Nowego Magistratu z 11 lipca 1746 r. po Mszy św. de Spiritu Sancto w kościele farnym: wójt Szymon Marszałek, radzieccy Szymon Szankiewicz, Grzegorz Pilaszkiewicz, Antoni Petrykowski, Wojciech Połokowicz, deputat na Trybunał Zamoyski Mikołaj Okoń, pisarz miejski Andrzej Sadowski.",
        "kwoty_i_podatki": "In Summa Rett Pogłównianych: 26 zł 21 gr; Niedobór percepty: 14 zł 6 gr 2 szel.",
        "transkrypcja": """Continuantur Retenta Pogłówniane            Złote | Grosze | Sz.
                               Transport fl .. 11  | 10 | -
Maciey Dryga, Łukasz Macąb fl ................  3  |  3 | -
Marcin Zdyb fl ...............................  2  |  9 | -
Szymon Kołtonek fl ...........................  -  | 12 | -
Antoni Tokarczyk fl ..........................  -  |  6 | -
Maciey Bryczek, Tomasz Krasowski fl ..........  6  | 27 | -
Marcin Zdyb fl ...............................  -  |  6 | -
Tomasz Lachon fl .............................  1  | 29 | -
Antoni Tokarczyk fl ..........................  -  |  9 | -
               In Summa Rett Pogłównianych fl  26  | 21 | -
Niestaie do zupełney Percepty fl ............. 14  |  6 | 2.

Po których wysłuchanych Rachunkach ogłosiwszy przez
bęben wszystkich tak z Miasta iako y Przedmieścia
konwokacyą po wysłuchaney w Kościele Farnym de
Spiritu Sancto Votywie ad solennitatem Elekcyi
nowego Magistratu per vota consequenter od nay-
starszych aż do naymłodszych idące, przystąpiłem
z których nemine contradicente na Urzędy swoie
Ci są obrani toiest:
  Na Urząd Wóytowski:
    Sławetny Szymon Marszałek.
  Na Urząd Radziecki:
    Sławetny P. Szymon Szankiewicz
    Sławetny P. Grzegorz Pilaszkiewicz
    Sławetny Antoni Petrykowski
    Sławetny Woyciech Połokowicz.
  Deputat na Trybunał Zamoyski:
    Sław. Mikołay Okoń.
  Pisarz Mieyski:
    Sław. Andrzey Sadowski.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 167,
        "pagina": "fol. 83v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Ksiądz Proboszcz Kraśnicki] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Ordynacja komisarska 11 VII 1746",
        "opis_sprawy": "Przysięga nowego Magistratu i początek ordynacji z 11 lipca 1746 r.: sprawowanie sądów wyłącznie w piątki z rzetelną rejestracją spraw i wydawaniem pozwów na 3 dni przed terminem, napomnienie w sprawie naruszania świąt uroczystych i niedziel w następstwie skargi JM Księdza Proboszcza Kraśnickiego (kurzenie gorzałki, pieczenie chleba, koszenie i zwózka zboża w święta — tym razem darowano karę z dopiskiem 'Kondonuie się Dzierżanowski').",
        "kwoty_i_podatki": "Brak (przepisy sądowe i skarga proboszcza)",
        "transkrypcja": """Ci wszyscy wyrażeni observata Juris Sollennitate Przysięgę
super fidelitatem wykonali; któremu to Magistratowi
nowo obranemu tudzież Staremu dobrze y szczęśli-
wie rządzącemu powinszowawszy, Zdrowia od Pana
Boga y pomyślnych życzę Sukcessów, tę naypierwszą
daię praecustodycyą ażeby Straszny Sąd Pański y na
zbawienie Dusz swoich pamiętali w niczym we-
dług wykonaney przysięgi nie przestąpili, nieod-
włoczną sprawiedliwość osobliwie Wdowom y Sie-
rotom czynili, miłosierdzie dla upadającego Bliź-
niego świadczyli; Sądy swoie nie w inszy Dzień
ale tylko Piątkowy w zgodzie y trzeźwości Expe-
dyowali, Wpisy Spraw wszystkich porządkiem
konnotować kazali, y porządkiem od naypierszego
wpisu zacząwszy sądzili, Pozwy przynaymniey
na trzeci dzień przed terminem a litu suerulanton [?]
wydawali z wszelką uwagą y reflexyą nieskwap-
liwie konnotuiąc każdego Sentencyą sądzili.

Że zaś tak wiele Delegackich pozachodziło Dekretów
aby Urząd miał wzgląd y pilność na uszanowanie
Świąt Uroczystych y niedzieli żeby według Przyka-
zania Boskiego gwałcone przez różne roboty nie
były, a tego cale nie uważali czyli przez rozpozy-
cyą Delegatów, czyliteż przez Niedbalstwo swoie
gdy y teraz pozachodziły querimonie od Imci Xiędza
Proboszcza Kraśnickiego że podczas Świąt Gorzałki
kurzą, Chleb pieką, podczas Żniw Przedmieszcza-
nie kosami tną, żną y zboża Zwożą, a maiąc moc
y władzę nad takiemi zaraz nie karzą, przeto
Ten Punkt Dekretu tylko pro hac sola vice
                        kondonuie się Dzierżanowski.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 168,
        "pagina": "fol. 84r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Lejbuś Chaimek] / [Szachna Moszkowicz] / [Szymon Szankiewicz]",
        "kategoria": "Dekrety komisarskie 11 VII 1746",
        "opis_sprawy": "Dalszy ciąg ordynacji i dekretów z 11 VII 1746 r.: kara kamienia wosku na ołtarz NMP i 14 grzywien sądowi za niedopilnowanie świąt (oraz zapowiedź kary wieży przez ćwierć roku na przyszłość), nakaz zakupu księgi Saxon seu Porządek w ciągu 4 tygodni pod karą 100 grzywien oraz rozpoczęcie sprawy z suplikacji Lejbusia Chaimka o niesprawiedliwe pobieranie 8 zł wyderkafu z połowy placu Giżycowskiego (podczas gdy drugą połowę trzyma Szachna Moszkowicz, a ogród za bramą Szymon Szankiewicz).",
        "kwoty_i_podatki": "Kary: kamień wosku na ołtarz, 14 grzywien sądowi, kara 100 grzywien za brak Saxona; spór o 8 zł rocznego wyderkafu",
        "transkrypcja": """Sąd Delegacki Urząd przeszły winnemi być uzna-
ie nakazuiąc ażeby in spatio tygodnia na ozdobę
Ołtarza Matki Nayświętszey kamień Wosku, a Są-
dowi Delegackiemu Grzywien czternaście in instanti
oddali. Jeżeli by zaś teraźnieyszy Urząd tak był nie-
dbały w dalsze czasy nie przestrzegał ludzi bezbożnych
Święta gwałcących et in recenti nie karał, tedy przy
przyszłey da Bóg Elekcyi iak prędko zaydą Skar-
gi na całe ćwierć Roku wieżą zasiądą y na
żadne Urzędy promowowani nie będą, w czym
daie się przestroga mocą ninieyszego Dekretu.

A ponieważ w przeszłym punkcie Delegackim doczytałem
się że nakazano Saxon seu porządek dla rożney
do Sądów informacyi naydaley w ćwierć roku kupić,
a dotychczas nie maią go y nie starali się podobno
o niego, zaczyn y w tey mierze winnym cały Urząd
uznaię nakazuiąc ażeby za rozpozycyą Delega-
ckich punktów dwoie czternaście Grzywien in in-
stanti oddali, y ten Porządek in spatio czterech ty-
godni pod winą Sta grzywien kupili. Sed condonatur.

Supplikował Leybuś Chaimek że od lat trzynastu z Placu
Giżycowskiego płaci Wyderkaffu corocznie po złotych
ośm, a niewinnie, ponieważ się z informacyi dawnych
Akt y zapisów evidenter pokazało że ten Leybuś Chaimek
tylko na półplacu siedzi, na drugim półplacu Szachna
Moszkowicz, a Sławetny Szymon Szankiewicz za
Bramą Ogród trzyma a iest dołożono w Zapisie
że z Placu całego y ogroda ośm złotych wyderkaffu
corocznie płacić należy; Zaczyn widząc krzywdę...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 169,
        "pagina": "fol. 84v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Lejbuś Chaimek] / [Szymon Szankiewicz] / [Szachna Moszkowicz] / [Bractwo Różańcowe] / [Jakub Zycha (nieboszczyk)] / [Mikołaj Grzymek (nieboszczyk)] / [Mikołajowa Grzymkowa] / [Maciej Strug]",
        "kategoria": "Dekrety komisarskie 11 VII 1746",
        "opis_sprawy": "Dokończenie dekretu dla Lejbusia Chaimka (Szymon Szankiewicz i Szachna Moszkowicz mają mu zwrócić w 2 tygodnie 69 zł 10 gr nadpłaconego wyderkafu — po 34 zł 20 gr każdy — a odtąd płacić po 2 zł 10 gr rocznie) oraz sprawa Bractwa Różańcowego (podskarbi Maciej Strug) przeciwko burmistrzowi Szymonowi Szankiewiczowi o 25 zł z legacji nieboszczyka Jakuba Zychy (z przysięgą Mikołajowej Grzymkowej co do nieboszczyka Mikołaja Grzymka).",
        "kwoty_i_podatki": "Zwrot dla L. Chaimka: 69 zł 10 gr (po 34 zł 20 gr od S. Szankiewicza i Sz. Moszkowicza), bieżący czynsz po 2 zł 10 gr; spór Bractwa Różańcowego o 25 zł",
        "transkrypcja": """Leybusia Chaimka nietylko że płacił cały Wyderkaff
za Inszych, ale że go grabili y Jubka Żony iego z
futrem dwa roki leżąc zgniła, nakazuię ażeby
Sławetny Szankiewicz Burmistrz teraźnieyszy y
Szachna Moszkowicz przypadaiące na nich do pła-
cenia części po złotych dwa y groszy dwadzieścia za
lat trzynaście oddali Leybusiowi Chaimkowi in spatio
dwóch tygodni złotych sześćdziesiąt dziewięć groszy
dziesięć, to iest każdy z osoby swoiey po złotych Trzy-
dzieści cztery groszy dwadzieścia, od tych zaś żeby
Wyderkaff na Złotych Siedm według Dekretu wycho-
dził, tak Leybuś Chaimek, Szachna Moszkowicz iako
y Sławetny Szymon Szankiewicz po złotych dwa y po
groszy dziesięć oddawać będą powinni mocą
tego Dekretu.

Zaszła także querimonia od Bractwa Różańcowego
na Sławetnego Szymona Szankiewicza Burmistrza
że od Nieboszczyka Jakuba Zycha legowane były złotych
trzydzieści, z których dostało się w ręce P. Szankiewicza
dwadzieścia pięć złotych, a lubo P. Szankiewicz alleguie
że tych Samych dał pożyczanym sposobem Nieboszczy-
kowi Mikołaiowi Grzymkowi, lecz kiedy na to żadnego
nie pokazuie dokumentu, y przez Prawo Brackie Mi-
kołaiowa Grzymkowa przysięgła w tę Rotę iż nie wie
o tym żeby Nieboszczyk mąż iey miał te pieniądze
na swoie Gospodarstwo obrócić, y nie słyszała żeby
Ich miał drugim razem pożyczać, Similiter Maciey
Strug Podskarbi Bractwa poprzysiągł że te dwadzie-
ścia pięć złotych nie poszły na Expensę Bractwa...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 170,
        "pagina": "fol. 85r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Mikołaj Grzymek (nieboszczyk)] / [Mikołajowa Grzymkowa] / [Antoni Tokarczyk] / [Magistrat Kraśnicki] / [Żydzi Kraśniccy]",
        "kategoria": "Dekrety i ochrona ppoż. 11 VII 1746",
        "opis_sprawy": "Wyrok w sprawie Bractwa Różańcowego (Szymon Szankiewicz ma oddać 25 zł podskarbiemu w ciągu 6 tygodni, z prawem dochodzenia ich od Grzymkowej lub Antoniego Tokarczyka), nakaz dokończenia reparacji bram miejskich oraz dramatyczne wezwanie do wykopania studni na środku Rynku (2/3 kosztów Żydzi, 1/3 Chrześcianie) i utrzymania drabin oraz osęków przy każdym domu w obliczu pożarów w kilkunastu miastach w tym roku.",
        "kwoty_i_podatki": "25 zł do zwrotu na Bractwo Różańcowe; koszt studni w Rynku: 2/3 Żydzi, 1/3 Chrześcianie",
        "transkrypcja": """...a zaś Sławetny Szymon Szankiewicz wzaiemnie zabie-
rał się z całym Domem ad evasionem juratoriam iako
tych pieniędzy od Nieboszczyka Grzymka nie odbierał.
Więc zważywszy obydwóch Stron kontrowersye ale
naybardziey konsyderuiąc że przysięga na przysięgę
wychodzić nie powinna, tak decyduię ażeby Sła-
wetny Szankiewicz nie tak za powinność iako
bardziey za nieostrożność że nie pokazał żadnego
od Grzymka dokumentu oddał na Chwałę Boską
te złotych dwadzieścia pięć in spatio sześciu tygo-
dni do rąk Podskarbiego Brackiego, a tych samych
dwudziestu pięciu złotych czyto u Grzymkowey wdo-
wy czyliteż gdzie indziey każdego czasu Sławet-
nemu Szankiewiczowi oraz respektem nieuszanowa-
nia od Antoniego Tokarczyka po Zakończoney
Elekcyi in Foro competenti salva repetitio zachowu-
ie się.

Dokończenie reparacyi Bram serio nakazuie się teraźniey-
szemu Magistratowi ażeby per incuriam większa szkoda
nie nastąpiła.

O kilkunastu Miastach w tym Roku pogorzałych słysząc iak wielki
żal we wszystkich ta klęska wzbudziła a uchoway Panie Boże
podobnego w Kraśniku nieszczęścia dopieroby tysiącami
znalazło się lamentów żeśmy żadney ostrożności nie za-
chowali, Zaczem na miłość Boską zaklinam władzą De-
legacką y Kommissarską nakazuię ażeby przy każdym
Domu Drabina y Osęka znaydowała się, a in supplementum
Studnią koniecznie na środku Rynku wybrać zalecam,
na którą Żydzi dwie części ponieważ całe Miasto osiedli
a Chrześcianie iedną część expensować powinni. Gdyby
zaś nie znaydowała się Drabina y osęka przy przyszłey...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 171,
        "pagina": "fol. 85v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja i podpis 11 VII 1746",
        "opis_sprawy": "Zakończenie ordynacji z 11 lipca 1746 r.: nakaz ściągnięcia remanentów na rzecz studni rynkowej, rozstrzygnięcie skargi na piekarzy i piekarki wypiekające zbyt mały chleb pszenny i żytni (nakaz wypieku próbnego z jednej ćwierci mąki przy ławniku i oddawania niedoważonego chleba na Szpital), podpis komisarza: Franciszek Grzymała Dzierżanowski Łowczy Ziemi Liwskiej Commisarz Glny m.p.",
        "kwoty_i_podatki": "Brak (przepisy o taksie chleba i remanentach na studnię)",
        "transkrypcja": """Elekcyi u którego, tedy upominam że się do żadnego sądu
referować nie będę, ale zaraz kolejno do kuny sadzać
każę.

Remanenta tak ułożonych sympel osobliwie ostatniey
iako też y Pogłówniane ażeby przez wszelkie spo-
soby wybrać starali się, bo też same remanenta
w przyszłą indukowane będą Perceptę y żaden
in posterum remanent akceptowany do Expensy
nie będzie, te zaś Remanenta gdy się wybiorą
na naypierwszą Miasta potrzebę tudzież y na
Studnią obrócone być powinny.

Od wielu zaszła skarga że chleb tak Pszenny iako y Żytny nad
wszystkie okoliczne Miasta naymnieyszy wypiekaią na prze-
daż Piekarki co y sam widząc swoiemi oczyma przyznałem.
Zaczyn władzą Delegacką nakazuię ażeby iednę Ćwierć
mąki przy jednym Ławniku wiary Godnym Urząd teraz-
nieyszy Piekarce którey sposobney wyrobić y wypiec rozka-
zał, a odtrąciwszy proporcyonalnie za pracę Zarobek po-
miarkowali iaki na dalsze czasy wypiekać będą powinny.
In quantum by zaś do swego zwyczaiu wróciły się y mały
chleb nie taki iak próba pokazała wypiekały, aby za-
raz zabrać y na Szpital oddać bez powrotu nazad
zalecam.

Inszych punktów nie piszę tylko do dawnieyszych w prze-
szłey Elekcyi wyrażonych referuię się którym aby
czynili zadosyć, pod utratą Urzędów swoich na
dalsze czasy przestrzegam.

Franciszek Grzymała Dzierżanowski Łowczy Ziemi Liwskiey
                                Commisarz Glny m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 172,
        "pagina": "fol. 86r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Franciszek Kosidło] / [Jan Firzer] / [Szymon Dudek] / [Michał Szymura] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Maciej Wolak] / [Jakub Ślusarz] / [Stanisław Janczyk] / [Maciej Dryga] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Zychowska wdowa] / [Jan Morel] / [Maciej Latosiewicz] / [Józef Sadowski] / [Latosiewiczowa wdowa] / [Adam Łożoniak] / [Łukasz Krzękowski] / [Wawrzyniec Łożoniak] / [Antoni Okoń] / [Jan Okoń] / [Sidaczowa wdowa] / [Maciej Bryczek] / [Dominik Młynarski] / [Kazimierz Ponikowski] / [Kazimierz Młynarski] / [Kazimierz Barankiewicz] / [Witkowa wdowa] / [Wojciech Wilczyński] / [Franciszek Połokowicz] / [Franciszek Barankiewicz] / [Antoni Połokowicz] / [Antoni Kępa] / [Jan Kępa] / [P. Puczyńska] / [Augustyn Piasecki] / [Wojciech Frankowicz] / [Lachoniowa wdowa] / [Jędrzej Boguła] / [Tomasz Krasowski] / [Antoni Szubciński] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Chmurowiczowa wdowa] / [Łukasz Macąb] / [Janowa Jardzykowa] / [Jędrzejowa Keykowa] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Jan Fiałkowicz] / [Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa wdowa] / [Wojciech Grządka] / [Jan Pašek] / [Paweł Bieniek] / [Bartłomiej Łapka] / [Mateusz Rymarczyk] / [Wawrzyniec Jeś] / [Jędrzej Jeś] / [Tomasz Nowak] / [Teresa Jaśkiewiczówna] / [Maryna Jaśkiewiczówna] / [Szymonowa Tokarczykowa] / [Maciej Taraszkiewicz]",
        "kategoria": "Sympla 1746",
        "opis_sprawy": "Pierwsza strona nowej Sympli miasta Kraśnika z lipca 1746 r. ułożonej przez nowy Magistrat i przysięgłych taksatorów: Kolumna 1 (Miasto y koło Miasta — 35 pozycji, Latt 12 zł 4 gr) oraz Kolumna 2 (dokończenie Miasta i początek Przedmieścia Piasek — 32 pozycje, Latt 17 zł 14 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latt: 12 zł 4 gr; Kolumna 2 Latt: 17 zł 14 gr",
        "transkrypcja": """Sympla noviter ułożona przy teraźnieyszey dyspozycyi, przez nowoobrany
Magistrat iako też y przez Taxatorów przysięgłych, na rożne potoczne expensa
                                                                   Mieyskie.
[KOLUMNA 1: Miasto y koło Miasta]       Zł | Gr   [KOLUMNA 2: Miasto cd., Piasek]       Zł | Gr
Miasto y koło Miasta                              Antoni Kępa .........................  1 | 20
Franciszek Kosidło ....................  - |  4   Jan Kępa ............................  1 |  -
Jan Firzer ............................  - |  4   P. Puczyńska ........................  - | 15
Szymon Dudek ..........................  - |  4   Augustyn Piasecki ...................  - | 26
Michał Szymura ........................  - |  4   Woyciech Frankowicz .................  - |  4
Stanisław Zdyb ........................  - | 18   Lachoniowa wdowa ....................  - |  8
Jan Zdyb ..............................  - |  8   Jędrzey Boguła ......................  - |  8
Antoni Zanieski .......................  - | 10   Tomasz Krasowski ....................  - |  8
Maciey Wolak ..........................  - |  6   Antoni Szubciński ...................  - | 16
Jakub Ślusarz .........................  - | 18   Balcer Kacimirski ...................  - | 15
Stanisław Janczyk .....................  - |  8   Kazimierz Pilaszkiewicz .............  - | 10
Maciey Dryga ..........................  - | 16   Chmurowiczowa wdowa .................  - |  3
Piotr Połokowicz ......................  - | 20   Łukasz Macąb ........................  - |  4
Antoni Latosiewicz ....................  - | 15   Janowa Jardzykowa ...................  - | 25
Zychowska wdowa .......................  - |  6   Jędrzeiowa Keykowa ..................  - | 15
Jan Morel .............................  - |  4   Marcin Morel ........................  - |  6
Maciey Latosiewicz ....................  1 |  -   Antoni Pilaszkiewicz ................  - |  3
Józef Sadowski z swego Gruntu y Zięcinnego - | 18  Jan Fiałkowicz ......................  - |  3
Latosiewiczowa wdowa ..................  - |  3   Przedmieście Piasek
Adam Łożoniak .........................  - |  6   Paweł Tkaczyk .......................  - | 18
Łukasz Krzękowski .....................  - | 10   Stanisław Wolak .....................  1 | 25
Wawrzyniec Łożoniak ...................  - | 10   Antonikowa wdowa ....................  - | 15
Antoni Okoń ...........................  - |  4   Woyciech Grządka ....................  - |  5
Jan Okoń ..............................  - |  3   Jan Pašek ...........................  - | 28
Sidaczowa wdowa .......................  - | 10   Paweł Bieniek .......................  - | 28
Maciey Bryczek ........................  - | 10   Bartłomiey Łapka ....................  - | 12
Dominik Młynarski .....................  - |  8   Mateusz Rymarczyk ...................  - | 23
Kazimierz Ponikowski ..................  1 |  -   Wawrzyniec Jeś ......................  1 |  3
Kazimierz Młynarski ...................  - | 12   Jędrzey Jeś .........................  - |  5
Kazimierz Barankiewicz ................  - | 10   Tomasz Nowak ........................  - |  9
Witkowa wdowa .........................  - | 10   Teresa Jaśkiewiczówna ...............  - | 10
Woyciech Wilczyński ...................  - | 27   Maryna Jaśkiewiczówna ...............  - |  5
Franciszek Połokowicz .................  - |  6   Szymonowa Tokarczykowa ..............  - | 20
Franciszek Barankiewicz ...............  - |  6   Maciey Taraszkiewicz ................  - |  9
Antoni Połokowicz .....................  - |  6
                                Latt fl 12 |  4.                                Latt fl 17 | 14.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 173,
        "pagina": "fol. 86v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Wojciech Tokarczyk] / [Jan Laganka] / [Maciej Łapka] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Czelej] / [Mikołaj Nowaczek] / [Pawłowa Tokarczykowa] / [Walkowa wdowa] / [Wojciech Drąg] / [Jakub Młynarz] / [Antoni Tokarczyk] / [Błażej Rępniak] / [Kazimierzowa Tokarczykowa] / [Marcin Jajczyk] / [Jędrzej Jajczyk] / [Jan Garczyński] / [Zofia Bartoszkówna] / [Józef Troyczak] / [Wojciech Troyczak] / [Jan Czelej] / [Decykowa wdowa] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Tomasz Lachon] / [Marcin Madejczyk] / [Wawrzyniec Starobrat] / [Łukasz Wardęga] / [Kazimierz Ćwieka] / [Jardzykowa wdowa] / [Rodzenkowa wdowa] / [Stanisław Kilianek] / [Augustyn Piotrowczyk] / [Maciej Piotrowczyk] / [Jan Politanski] / [Sebastyan Kozak] / [Jędrzej Rymarczyk] / [Marcin Rymarczyk] / [Szymon Kołtonek] / [Józef Laska] / [Bartłomiej Rzadkowski] / [Jędrzej Rzadkowski] / [Józef Olichowski] / [Kazimierz Łysak] / [Dubajowa wdowa] / [Wojciech Grządka] / [Grzegorz Kowal] / [Mikołaj Biegaj] / [Tomasz Troyczak] / [Paweł Biegaj] / [Stanisław Wójcik] / [Krzysztof Czelej] / [Józef Jardzyk] / [Wojciech Koza] / [Wojciech Kępa] / [Marcin Koza] / [Paweł Kudrel] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Wojciech Michot] / [Tomasz Kępa] / [Tomasz Młynarczyk] / [Jakub Rzadkowski] / [Krzysztof Grzymek] / [Antoni Troyczak]",
        "kategoria": "Sympla 1746",
        "opis_sprawy": "Druga strona Sympli z lipca 1746 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Przedmieścia Piasek i początek Zarzecza — 33 pozycje, Latt 22 zł 28 gr) oraz Kolumna 2 (dokończenie Zarzecza i początek Gór i Podlesia — 33 pozycje, Latt 25 zł 13 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latt: 22 zł 28 gr; Kolumna 2 Latt: 25 zł 13 gr",
        "transkrypcja": """[KOLUMNA 1: Piasek cd., Zarzecze]       Zł | Gr   [KOLUMNA 2: Zarzecze cd., Góry]       Zł | Gr
Woyciech Tokarczyk ....................  1 | 10   Augustyn Piotrowczyk ................  1 |  8
Jan Laganka ...........................  - | 18   Maciey Piotrowczyk ..................  - | 28
Maciey Łapka ..........................  1 |  3   Jan Politanski ......................  - | 23
Marcin Zdyb ...........................  1 |  8   Sebestyan Kozak .....................  - | 18
Jan Jayczyk ...........................  - | 29   Jędrzey Rymarczyk ...................  - | 19
Maciey Czeley .........................  - | 10   Marcin Rymarczyk ....................  - |  9
Woyciech Czeley .......................  - | 19   Szymon Kołtonek .....................  - | 23
Mikołay Nowaczek ......................  1 |  8   Józef Laska .........................  - | 18
Pawłowa Tokarczykowa ..................  - | 15   Bartłomiey Rzadkowski ...............  1 |  4
Walkowa wdowa .........................  - | 15   Jędrzey Rzadkowski ..................  - | 10
Woyciech Drąg .........................  - | 18   Józef Olichowski ....................  - | 15
Jakub Młynarz .........................  1 |  -   Kazimierz Łysak .....................  - | 18
Antoni Tokarczyk ......................  1 | 13   Dubajowa wdowa ......................  - | 25
Błażey Rępniak ........................  - |  9   Woyciech Grządka ....................  - | 22
Kazimierzowa Tokarczykowa .............  - | 20   Grzegorz Kowal ......................  - | 14
Marcin Jayczyk ........................  - | 18   Mikołay Biegay ......................  1 |  3
Jędrzey Jayczyk .......................  - | 10   Tomasz Troyczak .....................  - | 20
Jan Garczyński ........................  - | 28   Paweł Biegay ........................  1 | 13
Zofia Bartoszkówna ....................  - | 15   Stanisław Wóycik ....................  - | 18
Józef Troyczak ........................  - | 24   Krzysztof Czeley ....................  - | 18
Woyciech Troyczak .....................  - |  9   Józef Jardzyk .......................  1 |  8
Jan Czeley ............................  1 | 25   Woyciech Koza .......................  - | 18
Zarzycze                                          Woyciech Kępa .......................  - | 10
Decykowa wdowa ........................  - |  5   Marcin Koza .........................  - | 18
Grzegorz Jardzyk ......................  - | 20   Paweł Kudrel ........................  - | 18
Jan Wiatrek ...........................  - | 18   Maciey Młynarczyk ...................  - | 18
Tomasz Łachon .........................  - | 18   Stanisław Piotrowczyk ...............  - | 28
Marcin Madeyczyk ......................  - | 10   Góry y Podlesie
Wawrzyniec Starobrat ..................  - | 10   Woyciech Michot .....................  - | 18
Łukasz Wardęga ........................  - | 10   Tomasz Kępa .........................  1 | 18
Kazimierz Ćwieka ......................  - | 10   Tomasz Młynarczyk ...................  1 |  6
Jardzykowa wdowa ......................  - | 20   Jakub Rzadkowski ....................  - |  5
Rodzenkowa wdowa ......................  - | 15   Krzysztof Grzymek ...................  1 |  2
Stanisław Kilianek ....................  - | 18   Antoni Troyczak .....................  1 | 10
                                Latt fl 22 | 28.                                Latt fl 25 | 13.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 174,
        "pagina": "fol. 87r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Grzymkowa wdowa] / [Maciej Strażniczek] / [Andrzej Ziętak] / [Jan Bednarz] / [Jakub Latosiewicz] / [Kusakowa wdowa] / [Antoni Wilczyński] / [Józef Łapka] / [Bartłomiej Zdyb] / [Jan Ćwieka] / [Maciej Wilczyński] / [Wojciech Wardęga] / [Błażej Furman] / [Mikołaj Kawka] / [Szarotkińska wdowa] / [Wojciech Bus] / [Józef Koza] / [Marcin Ćwieka] / [Szymon Rzeszowski] / [Wojciech Zakoński] / [Bogucina wdowa] / [Wawrzyniec Jardzyk] / [Michał Dąbrowski] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1746",
        "opis_sprawy": "Zakończenie Sympli z lipca 1746 r. (Góry i Podlesie — 24 pozycje, Latus 15 zł 16 gr) oraz zsumowanie wszystkich pięciu części: 15.16 + 12.4 + 17.14 + 22.28 + 25.13 = 93 zł 15 gr (słownie: złotych dziewięćdziesiąt y trzy, groszy piętnaście) z podpisem Dzierżanowski ŁZL.",
        "kwoty_i_podatki": "Latus: 15 zł 16 gr; Summa łączna Sympli 1746 r.: 93 zł 15 gr (15.16 + 12.4 + 17.14 + 22.28 + 25.13)",
        "transkrypcja": """[Góry y Podlesie cd.]                     Zł | Gr
Grzymkowa wdowa .......................  - | 15
Maciey Strażniczek ....................  - | 23
Andrzey Ziętak ........................  - |  3
Antoni Tokarczyk ......................  - | 28
Jan Bednarz ...........................  - | 20
Jakub Latosiewicz .....................  - | 15
Kusakowa wdowa ........................  - | 20
Antoni Wilczyński .....................  1 |  3
Józef Łapka ...........................  - | 25
Bartłomiey Zdyb .......................  - |  8
Jan Ćwieka ............................  1 | 18
Maciey Wilczyński .....................  - | 20
Woyciech Wardęga ......................  - | 15
Błażey Furman .........................  - | 20
Mikołay Kawka .........................  - | 15
Szarotkińska wdowa ....................  - |  8
Woyciech Bus ..........................  1 |  3
Józef Koza ............................  - |  6
Marcin Ćwieka .........................  1 |  6
Szymon Rzeszowski .....................  - | 12
Woyciech Zakoński .....................  - | 20
Bogucina wdowa ........................  - |  6
Wawrzyniec Jardzyk ....................  - | 25
Michał Dąbrowski ......................  - | 12
                               Latus ... 15 | 16
                               Latt .... 12 |  4
                               Latt .... 17 | 14
                               Latt .... 22 | 28
                               Latt .... 25 | 13
           Wynosi Sympla iedna ........ 93 | 15.
Dico złotych dziewięćdziesiąt y trzy,
groszy piętnaście.
                       Dzierżanowski ŁZL.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 175,
        "pagina": "fol. 87v",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Berko Abrahamowicz] / [Arendarz Kraśnicki] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Dekret uniewinniający 24 X 1746",
        "opis_sprawy": "Dekret komisarza F. Grzymały Dzierżanowskiego z 24 października 1746 r. oddalający oskarżenie części pogorzelców przeciwko Berkowi Abrahamowiczowi o nieostrożne zaprószenie ognia, od którego spłonęło miasto (majstrowie ciesielscy zeznali pod przysięgą, że budując dom arendarza widzieli ogień wybuchający z komina, a Berko przebywał wtedy w Ułanowie).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """Działo się dnia Dwudziestego Czwartego
Października Roku Pańskiego Tysią-
cznego Siedmsetnego Czterdziestego Szóstego.

Zachodziła od niektórych pogorzałych que-
rela na Berka Abrahamowicza, że z nieostro-
żności w Domu iego przez nieprzygaszone
węgle miała się ściana naypierwey zapalić a
potym y całe Miasto, którą relacyą Dziewka
służebna przed niektoremi kobietami a żali
czyniła; czego gdy żadnym dokumentem
ani dowodem nie wyprobowano, tylko May-
strowie kunsztu Ciesielskiego pod przysię-
gą zeznali, iako buduiąc Dom Arendarza
Kraśnickiego widzieli że z komina ogień
wybuchnął. Zaczyn gdy takowe przypad-
kowe nieszczęśliwości po rożnych pra-
ktykuią się Miastach, a za nie iednak
rekompensy nie przysądzaią, Więc y Berko
Abrahamowicz (ile kiedy nie był na
ten czas w Domu lecz w Ułanowie) wolny
od tey mniemaney pretensyi zostawać
powinien Mocą tego Dekretu.

F. Grzymała Dzierżanowski ŁZL. e. P. T. Z. Commisarz.""",
        "link_swa": LINK_SWA,
    },
]

assert len(part7_records) == 25

all_records = part6 + part7_records
assert [int(r["nr_skanu"]) for r in all_records] == list(range(1, 176))

out_path = "/home/ubuntu/workspace/Gen/main_data_j28_part7.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordów do {out_path}")
