#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part5.json (skany #1-#125 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part4.json", "r", encoding="utf-8") as f:
    part4 = json.load(f)

assert len(part4) == 100

part5_records = [
    {
        "nr_skanu": 101,
        "pagina": "fol. 50v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Mikołaj Trzaskawka] / [Błażej Furman] / [Grzegorz Pilaszkiewicz] / [Wdowa Wolakowa] / [Bartosz Zdyb] / [Jan Stolaniak?] / [Franek Jardzyk] / [Augustyn Kłopotek] / [Błażej Stachowicz] / [Michał Łępka] / [Wojciech Potęczny] / [Jan Jardzyk] / [Kazimierzowa Chmurowa] / [Augustyn Zdyb] / [Jakub Witkowski] / [Jakub Krasowski] / [Marcin Bednarz] / [Jędrzej Tkaczyk] / [Michał Grządka] / [Bartosz Antonik] / [Kazimierz Tokarczyk] / [Andrzej Ziętak] / [Adam Głowacki] / [Sebastyan Łapka] / [Matyasz Jeś] / [Wawrzyniec Jeś] / [Marcin Jasiowicz] / [Paweł Tokarczyk] / [Wawrzyniec Rymarczyk] / [Matyaszowa Tokarzowa] / [Szymon Tokarczyk] / [Matyasz Tokarczyk] / [Sebastyan Sowka] / [Wojciech Żak / Celi?] / [Marcinowa Żakowa / Celi?] / [Mikołaj Nowaczek] / [Wojciech Tokarz] / [Bartosz Mędala] / [Adam Tokarczyk] / [Jan Kępa] / [Paweł Rymarczyk] / [Antoni Jajczyk] / [Sebastyan Bartoszek] / [Kazimierz Bartoszek] / [Jakub Zycha] / [Jan Żak / Celi?] / [Stanisław Decyk] / [Paweł Wiatrek] / [Sebastyan Madejczyk] / [Szymon Madejczyk] / [Marcin Wardęga] / [Wojciech Wardęga] / [Wojciech Jardzyk] / [Jan Rodzonek] / [Stanisław Kieliszek] / [Marcin Kępa] / [Augustyn Piotrowczyk] / [Kazimierz Łysak] / [Stanisław Pyzik] / [Wawrzyniec Drąsik] / [Wojciech Wolak] / [Bartosz Decyk] / [Szymon Kołton] / [Bartosz Rzadkowski] / [Józef Kuśmierczyk] / [Wojciech Dubay] / [Wojciech Grząka]",
        "kategoria": "Sympla 1728",
        "opis_sprawy": "Druga strona taryfy podatkowej { Sympla z 2 III 1728 r. } w układzie dwukolumnowym: Kolumna 1 (dokończenie Miasta i Przedmieście Piasek — 39 pozycji, Summa 19 zł 23 gr) oraz Kolumna 2 (dokończenie Piasku i Przedmieście Zarzecze — 37 pozycji, Summa 21 zł 15 gr).",
        "kwoty_i_podatki": "Kolumna 1: 19 zł 23 gr; Kolumna 2: 21 zł 15 gr",
        "transkrypcja": """[KOLUMNA 1: Miasto cd., Piasek]          Złote | Grosze
Mikołay Trzaskawka ....................   -   |   6
Błażey Furman z chałupy ...............   -   |  12
Grzegorz Pilaszkiewicz ................   -   |   6
Tenże z Ćwiklińskiego ogroda ..........   -   |   3
Wdowa Wolakowa ........................   1   |   -
Bartosz Zdyb ..........................   -   |   6
Jan Stolaniak [?] .....................   -   |   6
Franek Jardzyk ........................   -   |  22
Augustyn Kłopotek .....................   -   |   3
Błażey Stachowicz .....................   -   |   6
Michał Łępka ..........................   -   |  15
Woyciech Potęczny .....................   -   |  16
Jan Jardzyk ...........................   -   |  25
Kazimierzowa Chmurowa .................   -   |   9
Augustyn Zdyb .........................   -   |   2
Jakub Witkowski .......................   -   |   3
Jakub Krasowski .......................   -   |   3
Marcin Bednarz ........................   -   |   2
Przedmieście Piasek.
Jędrzey Tkaczyk .......................   -   |  10
Michał Grządka ........................   1   |   -
Tenże z Tokarczyków ...................   -   |  12
Bartosz Antonik .......................   2   |  10
Kazimierz Tokarczyk ...................   -   |  12
Andrzey Ziętak ........................   -   |  15
Adam Głowacki Szafarz .................   -   |   -
Sebastyan Łapka .......................   1   |   -
Matyasz Jeś ...........................   1   |   4
Wawrzyniec Jeś ........................   1   |   -
Marcin Jasiowicz ......................   -   |  20
Paweł Tokarczyk .......................   -   |  12
Wawrzyniec Rymarczyk ..................   1   |   -
Matyaszowa Tokarzowa ..................   -   |  15
Zięć Tokarzowey Stanisław .............   -   |   6
Szymon Tokarczyk ......................   -   |   6
Matyasz Tokarczyk .....................   -   |  24
Tenże z półćwierci Tokarzow ...........   -   |   6
Sebastyan Sowka .......................   1   |   -
Woyciech Celi [Żak] ...................   -   |  12
Marcina Celiowa [Żakowa] ..............   -   |  12
Mikołay Nowaczek ......................   -   |  24
                                 Summa   19   |  23

[KOLUMNA 2: Piasek cd., Zarzecze]       Złote | Grosze
Tenże Nowaczek z Pustey ...............   -   |  12
Tenże na Zarzycu pusto ................   -   |   6
Szaf. Szeszek [?] .....................   -   |   6
Woyciech Tokarz .......................   -   |  24
Tenże na Podlesiu .....................   -   |   6
Bartosz Mędala ........................   1   |   6
Adam Tokarczyk ........................   -   |  20
Kazimierz Tokarczyk ...................   1   |   4
Jan Kępa ..............................   1   |  23
Paweł Rymarczyk .......................   1   |  12
Antoni Jayczyk ........................   -   |  24
Sebastyan Bartoszek ...................   -   |  12
Kazimierz Bartoszek ...................   -   |  12
Jakub Zycha ...........................   1   |   2
Jan Celi [Żak] ........................   1   |   2
Przedmieście Zarzecze.
Stanisław Decik .......................   -   |   4
Paweł Wiatrek .........................   -   |  24
Tenże z Piasku ........................   -   |   6
Sebastyan Madeyczyk ...................   -   |  12
Szymon Madeyczyk ......................   -   |  12
Marcin Wardęga ........................   -   |  24
Woyciech Wardęga ......................   -   |  12
Woyciech Jardzyk ......................   1   |   -
Jan Rodzonek ..........................   -   |  28
Stanisław Kieliszek ...................   1   |   6
Marcin Kępa ...........................   -   |  20
Augustyn Piotrowczyk ..................   1   |   6
Kazimierz Łysak .......................   -   |  24
Stanisław Pyzik .......................   -   |  18
Wawrzyniec Drąsik [Drąs] ..............   1   |   -
Woyciech Wolak ........................   -   |  12
Bartosz Decik .........................   -   |  18
Szymon Kołton .........................   -   |   6
Bartosz Rzadkowski ....................   1   |   -
Józef Kuśmierczyk .....................   -   |  12
Woyciech Dubay ........................   1   |   6
Woyciech Grząka .......................   -   |  24
                                 Summa   21   |  15""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 102,
        "pagina": "fol. 51r (50/51)",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Andrzej Sadowski] / [Tomasz Tyrawski] / [Grzegorz Kowal] / [Mikołaj Biegayczyk] / [Stanisław Biegay] / [Tomasz Trayczak] / [Łukasz Wójcik] / [Tomasz Żak / Celi?] / [Józef Jardzyk] / [Tomasz Kępa] / [Wojciech Koza] / [Grzegorz Janczurek] / [Paweł Kudryś] / [Szymon Młynarczyk] / [Wojciech Piekarczyk] / [Andrzej Szymek] / [Wojciech Mikołajek?] / [Andrzej Pełonek] / [Wojciech Kawka] / [Tomasz Młynarczyk] / [Stanisław Rzadkowski] / [Wdowa Grzymkowa] / [Wdowa Prymkowa?] / [Jakub Trayczak] / [Józef Zdyb] / [Wdowa Tomakowa] / [Bartłomiej Połokowicz] / [Kantor Kościelny] / [Marcin Ćwieka Stary] / [Marcin Zdyb] / [Marcin Ćwieka Młody] / [Marcin Łucak] / [Jan Ćwieka] / [Matyasz Truskawka] / [Bartosz Rymarczyk] / [Marcin Stachowicz] / [Kazimierz Kaźmierski?] / [Kazimierz Błaszkowicz]",
        "kategoria": "Sympla 1728",
        "opis_sprawy": "Zakończenie taryfy podatkowej { Sympla z 2 III 1728 r. } w układzie dwukolumnowym: Kolumna 1 (dokończenie Zarzecza oraz Góry i Podlesie — Summa 15 zł 24 gr) oraz Kolumna 2 (dokończenie Gór i Podlesia oraz Pod Zamce — Summa 5 zł 16 gr). Summa wynosząca Sympli: 76 zł 23 gr.",
        "kwoty_i_podatki": "Kolumna 1: 15 zł 24 gr; Kolumna 2: 5 zł 16 gr; Summa wynosząca Sympli: 76 zł 23 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry y Podlesie]  Złote | Grosze
Andrzey Sadowski .......................   -   |  12
Tomasz Tyrawski ........................   -   |  10
Grzegorz Rycers [?] Kowal ..............   -   |  12
Mikołay Biegayczyk .....................   1   |   6
Stanisław Biegay .......................   -   |  24
Tomasz Trayczak ........................   -   |  24
Łukasz Wóycik ..........................   -   |  24
Tenże z Kałanta ........................   -   |  24
Tomasz Celi [Żak] ......................   -   |  24
Józef Jardzyk ..........................   -   |  24
Tenże z Pustey .........................   -   |  12
Tomasz Kępa ............................   -   |  12
Woyciech Koza ..........................   -   |  24
Tenże z Pustey .........................   -   |  12
Grzegorz Janczarek .....................   -   |  12
Tenże z Pustey .........................   -   |   6
Paweł Kudryś ...........................   -   |  24
Szymon Młynarczyk ......................   -   |  24
Woyciech Piekarczyk ....................   -   |  18
Góry y Podlesie.
Andrzey Grzymek [Szymek] ...............   -   |  10
Woyciech Mikołajek [?] .................   -   |   6
Andrzey Pełonek ........................   -   |  24
Woyciech Kawka .........................   -   |  24
Tomasz Młynarczyk ......................   -   |  24
Stanisław Rzadkowski ...................   -   |  12
Wdowa Grzymkowa ........................   -   |  24
Zasz [?] Prymkowa z Pustey .............   -   |  12
Jakub Trayczak .........................   -   |  24
Tenże z Niwki Tokarz ...................   -   |   6
Tenże na Piasku z Ćwierci ..............   -   |   6
Józef Zdyb z ćwierci ...................   -   |  12
Tenże na Zarzycu .......................   -   |  12
Wdowa Tomakowa .........................   -   |  12
Bart[łomiej] Połokowicz ................   -   |  12
Kantor Kościelny z Niwek ...............   -   |  12
                                 Summa   15   |  24

[KOLUMNA 2: Góry cd., Pod Zamce]       Złote | Grosze
Marcin Ćwieka Stary ....................   -   |  24
Marcin Zdyb ............................   -   |  12
Marcin Ćwieka Młody ....................   1   |   -
Marcin Łucak ...........................   1   |   -
Jan Ćwieka .............................   -   |  24
Matyasz Zięć Truskawki .................   -   |  20
Pod Zamce.
Bartosz Rymarczyk ......................   -   |  10
Marcin Stachowicz ......................   -   |   6
Kazimierz Kaźmierski [?] ...............   -   |  10
Kazimierz Błaszkowicz ..................   -   |  10
                                 Summa    5   |  16

Summa wynosząca Sympli zł 76 gr 23.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 103,
        "pagina": "fol. 51v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Stanisław Opatowski] / [Adam Wilczyński] / [Wawrzyniec Pilaszkiewicz] / [Icko Jarosławski] / [Samuel Wierzbowski]",
        "kategoria": "Długi miejskie / Podpis komisarza",
        "opis_sprawy": "Zakończenie elekcji i ordynacji z 27 II / 2 III 1728 r.: nakaz spłaty długów z uchwalonego podatku (Opatowskiego za chałupę 25 zł, Wilczyńskiemu burmistrzowi 150 zł, Wawrzyńcowi Pielaszkiewiczowi 11 zł, Ickowi Jarosławskiemu prowizji 21 zł) oraz własnoręczny podpis komisarza Samuela Wierzbowskiego.",
        "kwoty_i_podatki": "25 zł; 150 zł; 11 zł; 21 zł",
        "transkrypcja": """A ponieważ po teraźnieyszey Elekcyi znayduią się Długi
które niżey opisane będą więc zalecamy Sławetnemu
Magistratowi aby z uchwalonego Podatku te długi poodda-
wali:

                                         Zapłacone.
Za Chałupę Opatowskiego Sekwestrowych ... zł  25 .
Wilczyńskiemu Burmistrzowi .............. zł 150 .
Wawrzeńcowi Pielaszkiewiczowi Burmistrzowi zł 11 .
Ickowi Jarosławskiemu Prowizyi od Pieniędzy zł 21 .

Te długi zaś wypłaciwszy zaleca się Sławetnemu Ma-
gistratowi aby iuż więcey długów niezaciągali bez
wiadomości z Skarbu pod surowym Sądem. Dat[um]
w Kraśniku die et anno ut supra.

Sam[uel] Wierzbowski mp.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 104,
        "pagina": "fol. 52r (51/52)",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Adam Głowacki] / [Tomasz Tyrawski] / [Pinkwas Dawidowicz] / [Leybuś Boruchowicz] / [Szachna Korzenikowy] / [JM Pan Rotmistrz] / [Icko Dawidowicz] / [Zięć Majerowy] / [Eliasz Arendarz Stróski] / [JM Pan Jeziorkowski] / [Piziński?] / [Berko Moszkowicz]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog i Percepta elekcji z wtorku 28 XI 1730 r. (przed św. Andrzejem, obejmującej okres od 27 II 1728 do 28 XI 1730 r.): Adam Głowacki (16 sympel = 1250 zł 25 gr), Tomasz Tyrawski (10 sympel = 767 zł), pogłówne (2505 zł), pożyczki od Pinkwasa (94 zł i 100 zł), Lejby Boruchowicza (60 zł), Szachny Korzenikowego (236 zł), Rotmistrza (72 zł), Icka Dawidowicza (100 zł), Zięcia Majerowego (100 zł), Eliasza Arendarza Stróskiego (15 zł), Jeziorkowskiego (70 zł), Pizińskiego? z Lublina (23 zł 5 gr), z Ratusza od Berka (150 zł), jateczne (66 zł), łaniowe (160 zł), solowe (165 zł) — Summa Prowentu: 5930 zł. Pierwsze pozycje Expensy (pogłówne 2006 zł).",
        "kwoty_i_podatki": "Symple: 1250 zł 25 gr + 767 zł; pogłówne: 2505 zł; pożyczki i prowenta: 94+60+236+72+100+100+100+15+70+23,5+150+66+160+165; Summa Prowentu: 5930 zł; Expensa pogłównego: 2006 zł",
        "transkrypcja": """In Nomine Domini Amen.
Działo się w Mieście Kraśniku we wtorek przed Świętym
Andrzeiem Roku Tysiącznego Siedmsetnego Trzy-
dziestego Dnia Dwudziestego Osmego Listopada.

PERCEPTA Takowa.
Naprzód wybrał Adam Głowacki Szafarz Sym-
pel Szesnaście, a die 27 February 1728ui
Anni ad diem 28 9bris 1730mi Anni ka-
żda Sympla wynosząca a zł 76 gr 23 efficit .. 1250 . 25
Tomasz Tyrawski Sympel 10. a zł 76 gr 23 efficit 767 . —
Pogłównianych według Regestrów wybrano ...... 2505 . —
Pożyczanych u Pinkwasa Arendarza .............   94 . —
Pożyczanych u Leyby Boruchowicza .............   60 . —
Pożyczanych u Szachny Syna Korzenikowego .....  236 . —
Pożyczanych u Jm Pana Rotmistrza .............   72 . —
Pożyczanych u Icka Dawidowicza ...............  100 . —
Pożyczanych u Pinkwasa Arendarza .............  100 . —
Pożyczanych u Zięcia Majerowego ..............  100 . —
Pożyczanych u Eliasza Arendarza Stróskiego ...   15 . —
Pożyczanych u Jm Pana Jeziorkowskiego ........   70 . —
Pożyczanych u Pizińskiego [?] w Lublinie .....   23 .  5
Z Ratusza od Berka co Rocznie po zł 50 efficit  150 . —
Jatecznego od Rzeźników ......................   66 . —
Łaniowego od tychże ..........................  160 . —
Solowego od Szynkarzów .......................  165 . —

Summa Prowentu wynosząca uczyni ............ zł 5930 . —

Z których to Percept takową Pokazuią Expensę:
Na dopłacenie Pogłównego z Nacyi Chrześciańskiey
excepto Żydów, którzy tertiam Partem płacą Pogłó-
wne y inne Podatki a data ut Superius expressa
za Rath sześć, na Rathę iednę po złotych 316.
gr 4. tymże Groszowego y Kwitowego po zł 19.
gr 16. Na Furę y na drogę Pieniądze odwożąc 12.
efficit Summy za Rath 6. ut Superius ....... zł 2006 . —
                                        SUMMA zł 2006 . —""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 105,
        "pagina": "fol. 52v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[P. Pisarz Tarachowicz?] / [JM Pan Jeziorkowski] / [JM Pan Rotmistrz] / [Pinkwas Dawidowicz] / [Eliasz Arendarz Stróski] / [Leybuś Boruchowicz] / [Szachna Korzenikowy] / [Icko Dawidowicz] / [Zięć Majerowy] / [Adam Głowacki] / [Tomasz Tyrawski] / [Szymon Trzaskawka] / [Józef Sadowski] / [Andrzej Sadowski] / [Jan Kusarczyk?]",
        "kategoria": "Rachunki przedelekcyjne / Expensa",
        "opis_sprawy": "Dokończenie Expensy z 28 XI 1730 r. (Transport 2006 zł): granadierzy (760 zł + 37 zł), puszkarze (200 zł + 264 zł + 55 zł), P. Pisarz Tarachowicz? (66 zł 12,5 gr + 16 zł), Jeziorkowski (70 zł), Rotmistrz (39 zł 19 gr), parkanowe (260 zł), grobelne (300 zł), podwody po kamienie do młynów (60 zł), Pinkwas (62 zł + 100 zł), Eliasz (15 zł), Leybuś Boruchowicz (18 zł + 10 zł 24 gr), Szachna (156 zł), Icko Dawidowicz (100 zł), zięć Majera (100 zł), retenta Głowackiego (73 zł 25,5 gr), Tyrawskiego (74 zł) i Trzaskawki (52 zł), dziesięcina do Sandomierza (29 zł 10 gr), Józef Sadowski (40 zł 20 gr), Deputat Sadowski (20 zł), sługa miejski Jan Kusarczyk? (12 zł). SUMMA: 5241 zł.",
        "kwoty_i_podatki": "Transport: 2006 zł; granadierzy: 760+37 zł; puszkarze: 200+264+55 zł; parkanowe: 260 zł; grobelne: 300 zł; Szachna: 156 zł; retenta: 73,25.5 + 74 + 52 zł; SUMMA: 5241 zł",
        "transkrypcja": """Transport zł 2006

Granadyerom Porcyi Letnich y Zimowych ........ 760 . —
Tymże Granadyerom na Wikt odbieraiąc Porcye ..  37 . —
Puszkarzom za dawne lata zatrzymane Pensy .... 200 . —
Tymże Puszkarzom za lat dwie y kwartałów
trzy na kwartał płacąc a zł 22 efficit ....... 264 . —
Tymże na wikt Podwody y kontentacyi ...........  55 . —
P. Pisarzowi Tarachowiczowi [?] płacąc corocznie po
złotych 25 gr 10 za lat dwie kwartałów 3 .....  66 . 12 1/2
Temuż Im na wikt ziezdzaiąc po pieniądze ......  16 . —
Jm Panu Jeziorkowskiemu Pożyczanych ...........  70 . —
Jm Panu Rotmistrzowi pożyczanych ..............  39 . 19
Parkanowego ................................... 260 . —
Grobelnego .................................... 300 . —
Tymże na wikt odbieraiąc Pieniądze ...........  24 . —
Podwodom czteroma iezdzącym po kamienie
do Młynów Mieyskiego y Krzebiecznego [?] ka-
żdey po złotych 15 efficit ....................  60 . —
Za Ludzi tych co pouchodzili za sol do Piaseck[ich] 10 . 10
Pinkwasowi Arendarzowi Kraśnickiemu ...........  62 . —
Arendarzowi Przeszłemu Stróskiemu .............  15 . —
Leybusiowi Boruchowiczowi ad rationem Sumy .....  18 . —
Temuż Prowizyi od Summy wyż wyrażoney .........  10 . 24
Szachnie Synowi Korzenikowemu Summy ........... 156 . —
Prowizyi Rotmistrzowi Summy ...................   — . —
Pinkwasowi Arendarzowi ........................ 100 . —
Ickowi Dawidowiczowi .......................... 100 . —
Zięciowi Maiera Szkolnika ..................... 100 . —
Tymże Żydom od Pożyczanych Pieniędzy Prowizyi .  18 . —
U Adama Głowackiego na Retentach ..............  73 . 25 1/2
U Tomasza Tyrawskiego na Retentach ............  74 . —
U Szymona Trzaskawki na Retentach .............  52 . —
Dziesięciny do Scholasteryji Sandomierskiey z
Miasta z Przedmieściami .......................  29 . 10
U Józefa Sadowskiego Pieniędzy zostaie wybranych 40 . 20
Deputatowi Sadowskiemu Pensyi y na drogę ......  20 . —
PP. Burmistrzom Donatiwy ......................  60 . —
Posłancom z Uniwersałem do Rzeszowa na
drogę y innym wypłacaiąc ......................  12 . —
Kusarczykowi [?] Janowi Słudze mieyskiemu .....  12 . —

SUMMA ....................................... 5241 . —""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 106,
        "pagina": "fol. 53r (52/53)",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Adam Wilczyński] / [JM X. Proboszcz Kraśnicki] / [Wojciech Leśko?] / [Wawrzyniec Pilaszkiewicz] / [Szymon Szankiewicz] / [Benedykt Strzałkowski] / [Szymon Marszałek] / [Adam Głowacki] / [Andrzej Sadowski] / [Tomasz Tyrawski] / [Stanisław Sidacz]",
        "kategoria": "Elekcja Magistratu / Expensa",
        "opis_sprawy": "Dokończenie Expensy z 28 XI 1730 r. (Transport 5241 zł -> Summa Expensy 5930 zł, w tym podróże Wilczyńskiego do Lublina i Zamościa w procesie z Proboszczem Kraśnickim) oraz Elekcja nowego Magistratu: wójt Wawrzyniec Pilaszkiewicz, radni Szymon Szankiewicz (rezydent), Adam Wilczyński, Benedykt Strzałkowski i Szymon Marszałek, deputat Adam Głowacki, pisarz Andrzej Sadowski, exaktorowie Tomasz Tyrawski i Stanisław Sidacz.",
        "kwoty_i_podatki": "Transport: 5241 zł; papier 2 zł, proch 4 zł, różne 350 zł 10 gr, Wilczyński 20 zł + 10 zł, strażnik 2 zł 20 gr, Pilaszkiewicz 6 zł, łaniowe 64 zł + 40 zł, solne 190 zł; Summa Expensy: 5930 zł",
        "transkrypcja": """Transport zł 5241 .

Za Papier do Protokołu Mieyskiego ............   2 . —
Za Proch na Święta wielkanocne ................   4 . —
Na Różnych Przeiezdzaiących tudzież y Żołnie-
rzom na Exekucyach będących na wiktualia ...... 350 . 10
Wilczyńskiemu iadącemu do Lublina z ludźmi
Podczas Sprawy z Jm X. Proboszczem Kraśnickim .  20 . —
Do Zamościa iadąc do rąk Wilczyńskiego z Aktami
do Przepisania Extraktów w sprawie z Jm X.
Proboszczem Kraśnickim na Expens z Złotych ....  10 . —
Woyciechowi Leśkowi [?] Strażnikowi z Baniowego  2 . 20
Pilaszkiewiczowi na dług Jego .................   6 . —
Baniowego defalkowano że Pogorzeli ............  64 . —
Ciż Baniowego Reszty Pozostali ................  40 . —
Solnego nie brano u Szynkarzów według dawne-
go Postanowienia co Rocznie po zł 60 należy się 190 . —

Summa Expensy Złotych ....................... 5930 . —

Po zakończonych tedy rachunkach według Zwyczaiu anteele-
kcyonalnych wyżey wyrażonych Do Elekcyi nowego Magistratu
Kraśnickiego przystępuię y Od Konwokowanego Pospólstwa tak
z Miasta iako y Przedmieściów odebrałem od każdego osobliwie
Vota, tak na Urząd Wóytowski iako y Radziecki, Stosuiąc się ad
pluralitatem Votorum na Urząd Wóytowski eligitur:

Wóyt Sławetny Wawrzyniec Pilaszkiewicz.

Na Urząd Radziecki { Sławetny Szymon Szankiewicz Rezydent
                    { Sławetny Adam Wilczyński
                    { Sławetny Benedykt Strzałkowski
                    { Sławetny Szymon Marszałek

Deputat na Trybunał Zamoyski Sławetny Adam Głowacki
Pisarz Sławetny Andrzey Sadowski
Exaktorowie { Sławetny Thomasz Tyrawski
            { Sławetny Stanisław Sidacz

Którzy Wyżey wyrażeni na Urzędy noviter obrani Drudzy przez nową Elek-
cyą potwierdzeni Każdy na Urząd Swóy według Rothu w Saxonie""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 107,
        "pagina": "fol. 53v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Adam Głowacki] / [Michał Zdzisław Zamoyski]",
        "kategoria": "Ordynacja miejska / Pożar",
        "opis_sprawy": "Przysięga nowego Magistratu i początek ordynacji z 28 XI 1730 r. za ordynata Michała Zdzisława Zamoyskiego: nakaz ochrony przeciwpożarowej po wielkim pożarze w Kraśniku (szczególnie dotkliwym dla Żydów) — obowiązek posiadania drabiny na dachu i kadzi z wodą w Rynku pod karą 50 grzywien oraz naprawa murów, bram i więzienia z udziałem Synagogi Kraśnickiej.",
        "kwoty_i_podatki": "Kara 50 grzywien (za brak drabiny i kadzi z wodą przeciw pożarowi)",
        "transkrypcja": """opisaney przy obecności Zgromadzonego Pospólstwa Kraśnickie-
go położywszy na Obrazie Pana Jezusa Ukrzyżowanego z
wszelką Uczciwością Juramenta Swoie wykonali. Sławetny
zaś Adam Głowacki Deputat pro praestando Juramento
na Kadencyą Sądów Trybunału Zamoyskiego odsyła się. I
luboby dosyć na tych Przysięgach było Sławetnemu Magistra-
towi pomniąc na tak obowiązane punkta w Rothach Przy-
siąg w Saxonie opisanych które trzeba aby na Codzienney
zawsze Sławetny Rząd Mieyski Kraśnicki miał pamięci: Je-
dnakże niektóre przestrogi y postanowienia niżey wyrażone
Sławetnemu Magistratowi Kraśnickiemu powagą Jaśnie Wiel-
możnego Jmci Pana Michała Zdzisława na Zamościu Ordynata
Zamoyskiego Łowczego Koronnego Miasta Tuteyszego Dzie-
dzica Pana y Dobrodzieia zalecaią się.

Ponieważ na to Miasto w teraźnieyszym Roku nieszczęśliwy napadł
pożar Ognia przez co tak Wielką osobliwie Żydzi mieli szko-
dę. Więc Surowo Iniungit[ur] Sławetnemu Magistratowi Kraśni-
ckiemu aby pilną mieli na ogień attendencyą przestrzegaiąc
aby Każdy w Rynku Dom maiący czyli Katolik czyli Żyd
Drabinę na Swoim miał Dachu, y przed każdym Domem
osobliwie w Rynku kadź stała z wodą na noc napełniona
była a to pod winą Pięćdziesiąt Grzywien na Skarb Pański
dostać się maiących y teraźnieyszą decyzyą na Oporczywe-
go wskazaną.

A Jako dawnemi Elekcyami konserwacya murów iest osaczona Tak
reasumuiąc Dawnieysze Dekreta ma tego Magistrat przestrze-
gać aby te mury osobliwie Bramy y więzienia reparowali y ie-
żeli nowych nie muruiąc przynaymniey dawnieyszym Upadać
nie dali. Jeżeli zaś Magistrat nowo obrany Wieży y Bram
nie poprawi niech Pewien tego będzie że Skarb Pański te
Więzienia swym kosztem naprawi: w którym reparowanym
Sławetni Urzędnicy za nieposłuszeństwo to więzienie osobami
Swemi odnowią: Do którey Reparacyi Murów Bram Wię-
zienia y Synagoga Kraśnicka przyłożyć się będzie powinna.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 108,
        "pagina": "fol. 54r (53/54)",
        "data_rok": "1730",
        "osoby_i_podmioty": "[JM Pan Rotmistrz] / [Szachna Korzenikowy] / [Jakub Piziński? / Biziński?] / [Icko Jarosławski] / [Boruch] / [Syma Żydówka] / [Pinkwas Dawidowicz] / [Ożyja? Starszy Kraśnicki] / [Józef Sadowski] / [Adam Głowacki] / [Tomasz Tyrawski] / [Szymon Trzaskawka]",
        "kategoria": "Długi miejskie / Retenta",
        "opis_sprawy": "Wykaz { Długi do Zapłacenia } z 28 XI 1730 r. (Rotmistrz 42 zł, Szachna Korzenikowy 80 zł, Jakub Piziński? 23 zł 5 gr, Icko Jarosławski 33 zł, Boruch Żyd 42 zł, Syma Żydówka 10 zł, Pinkwas Arendarz 7 zł, Ożyja? Starszy Kraśnicki 120 zł), rozliczenie remanentów po byłych szafarzach (Józef Sadowski 40 zł 20 gr, Adam Głowacki 73 zł 26 gr, Tomasz Tyrawski 74 zł, Szymon Trzaskawka 52 zł) oraz zasady uchwalania składek i prowentu solnego.",
        "kwoty_i_podatki": "Długi: 42 zł; 80 zł; 23 zł 5 gr; 33 zł; 42 zł; 10 zł; 7 zł; 120 zł; Remanenty: 40 zł 20 gr; 73 zł 26 gr; 74 zł; 52 zł",
        "transkrypcja": """A że z Kalkulacyi przeszłey pokazuią się Długi nie dopłacone na
Potrzebę miasta zaciągnione y inne przy pożyczane Więc te długi
tu do oddania y przez Urząd nowo obrany do zapłacenia nieod-
włocznego Specifikuię:

Długi do Zapłacenia.
Jm Panu Rotmistrzowi nie dopłaconego .......... zł  42 . —
Szachnie Korzenikowemu nie dopłaconego ........ zł  80 . —
Jakubowi Pizińskiemu [Bizińskiemu?] nie dopłaconego zł 23 . gr 5
Ickowi Jarosławskiemu zaciągnionych ........... zł  33 . —
Boruchowi Żydowi zaciągnionych ................ zł  42 . —
Symie Żydówce zaciągnione ..................... zł  10 . —
Pinkwasowi Arendarzowi ........................ zł   7 . —
Ożyjowi [?] Starszemu Kraśnickiemu zaciągnionych zł 120 . —

Ponieważ zaś z tychże Przeszłych Rachunków pokazało się iż
u Sławetnego Józefa Sadowskiego przeszłego Szafarza pozostało się
Publicznych pieniędzy z Składek zł 40 y groszy Dwadzieścia Dwie-
ście złotych czterdzieści [40 zł 20 gr]. Więc te Pieniądze powinien oddać na publiczną
potrzebę miasta do rąk Exaktorów Teraźnieyszych.

Z tychże Rachunków iż także przeszli Exaktorowie pokazali na Re-
tentach Weryfikowanych to iest Adam Głowacki złotych Siedm-
dziesiąt y trzy y groszy 26. Tomasz Tyrawski złotych Siedm-
dziesiąt Cztery Szymon Trzaskawka złotych Piećdziesiąt dwa
Więc Zaleca się Magistratowi Nowemu aby te Retenta pomienio-
nym Exaktorom dobierać kazali a dobrane do rąk teraźniey-
szych Szafarzów na Potrzebę Miasta oddali.

Wiele razy maią uchwalać Regestr ieden czyli więcey według
Symple niżey wyrażoney aby ta Uchwała przy Cechmistrzach
Wóytach Przedmieyskich y na iakie Potrzeby mieyskie była
w Aktach Mieyskich zapisana y za czyiey Rezydencyi.

Prowent Solny zdawna należący do Miasta Jeżeli Skarbowey
Soli rozdawać niebędą tedy ten Prowent Miastu należyć
będzie.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 109,
        "pagina": "fol. 54v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[JM X. Proboszcz Kraśnicki] / [Berko Żyd]",
        "kategoria": "Ordynacja miejska / Dziesięciny",
        "opis_sprawy": "Dalsze punkty ordynacji z 28 XI 1730 r.: nakaz oddawania należytych dziesięcin Proboszczowi Kraśnickiemu przez mieszczan i przedmieszczan, kontrola prowentów łaniowego i jatecznego, comiesięczne rachunki exaktorów, sądy miejskie w środy i piątki, obowiązki pisarza, naprawa Ratusza przez Berka Żyda za wiedzą urzędu oraz zakaz sprzedaży nieruchomości prywatnymi skryptami bez wpisu do akt miejskich.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Zaszła tu Querimonia od Przewielebnego Imci Księdza
Proboszcza Kraśnickiego że należytych Dziesięcin z Pól tak
Mieszczanie iako y Przedmieszczanie niechcą oddawać Miasto
Jakoto oddawanie Dziesięcin przy Kopaniu było ogłoszone
Tak gdy się Uporczywi iakowi znaydą Urząd na takowych
Surową exekucyą deklaruie się.

Prowentu Baniowego y Jatecznego aby się żaden
nieważał brać do rąk Swoich Prócz Exaktorów za ich
kwitami z tego Zaś Prowentu do rąk swoich Branego Ciż
Exaktorowie Rachunek uczynić będą powinni.

Ciż Exaktorowie z Prowentów y Expens powinni będą
przed Urzędem tuteyszym przy zdawaniu Rezydencyi
ieden drugiemu rachunek czynić y regestra do kal-
kulacyi anteelekcyonalney konserwować, powinni tego
Exaktorowie pilnować aby Retentów ile możności nie
bywało.

Sprawiedliwości zachowanie zaleca się Sławetnemu Magistra-
towi aby Wóyt z Raycami wraz zasiadaiąc z Ławnikami
Sądy Mieyskie co środa y Piątek w każdy Tydzień Są-
dzili a Gościnną Sprawę Każdego Czasu.

Pisarz Mieyski nie tylko przysięgą obowiązany ale też niniey-
szym postanowieniem obligat[ur] byc posłusznym Urzędowi y na
każdą Rekwizycyą Urzędową pisać wszelkie Transakcye.
Jako też Protokuły pięknie konserwować Tudzież y Sza-
farze regestra czyste y piękne percept y expens mieć
powinni.

Ratusz ponieważ w Ruinę idzie Więc Berkowi Żydowi zaleca
się aby ten Ratusz reparował za Wiadomością Urzędu wiele
na drzewo y na Cieślę y inne potrzeby wyda y ten Regestr ex-
pens koło reparacyi erogowanych aby miał ręką Magistratu
podpisany.

A że przeciw Prawu dzieie się że Jeden drugiemu Domy
Place prywatnie za recznemi Skryptami rezygnuie.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 110,
        "pagina": "fol. 55r (54/55)",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Balcer Kaźmierski?] / [Łukasz Wieczorek] / [Adamowa Połokowiczowa] / [Jan Fiszer?] / [Franciszek Kowal] / [Franciszek Wietrzyk] / [Szymon Dudek] / [Michał Grymuza] / [Andrzej Śmigura] / [Franciszek Wietrzyk?] / [Stanisław Zdyb] / [Jan Zdyb] / [Wojciech Czostkiewicz] / [Marcin Piwowar] / [Wdowa Szymańska] / [Marcin Koza] / [Jan Mordejowski] / [Stanisław Jagiełczyk?] / [Janowa Chudzikowa] / [Młynarka Wdowa] / [Kazimierz Stachowicz] / [Piotr Połokowicz] / [Antoni Latoszowicz] / [Franciszek Pełon?] / [Jan Morel] / [Matyasz Kuzyński] / [Jędrzej Zdybowicz] / [Józef Latoszowicz] / [Michał Posuniak] / [Dominik z Chałupki] / [Mikołaj Okoń] / [Matyasz Nagórny] / [Jan Kępa] / [Kazimierz Barankowicz] / [Jan Barankowicz] / [Wawrzyniec Jardzyk] / [Jan Bogutka] / [Andrzej Bogutka] / [Matyasz Kidacz] / [Szymon Truskawka] / [Mikołaj Truskawka] / [Błażej Furman] / [Grzegorz Pilaszkiewicz] / [Wdowa Wolakowa] / [Bartosz Zdyb] / [Franek Jardzyk] / [Wojciechowa Rusakowa?] / [Błażej Stachowicz] / [Michał Łępka] / [Jan Piatkowski?] / [Kazimierz Tokarczyk]",
        "kategoria": "Sympla 1730",
        "opis_sprawy": "Dokończenie zakazu sprzedaży domów prywatnymi skryptami bez wpisu do ksiąg miejskich oraz pierwsza strona nowej taryfy podatkowej { Regestr Simplowy do Wybierania Exaktorom } z 28 XI 1730 r. w układzie dwukolumnowym (Kolumna 1: 25 pozycji, Kolumna 2: 24 pozycje).",
        "kwoty_i_podatki": "Sympla 1730 (strona 1): 49 pozycji w dwóch kolumnach",
        "transkrypcja": """Więc praecavet[ur] aby się żaden nie ważył tak przedawać ia-
ko y kupować Domów Placów gruntów za prywatnemi Skry-
ptami ale żeby wszelkie kupna Grunta sub rezygnacyę
jako też kontrakty w Aktach mieyskich przed Urzędem zezna-
wane y zapisane od tąd były Deklaruiąc że takowe Skrypta
tak dawnieysze, iako y któreby miały bydź in subse-
quens za nie ważne będą poczytane y dekelaruią się.

Regestr Simplowy do Wybierania Exaktorom.

[KOLUMNA 1]                            Złote | Grosze
Balcer Kaźmierski [?] ................   -   |  10
Łukasz Wieczorek .....................   -   |   3
Adamowa Połokowiczowa ................   -   |   3
Jan Fiszer [?] Kotlarz ...............   -   |   6
Franciszek Kowal .....................   -   |  20
Franciszek Wietrzyk ..................   -   |   3
Szymon Dudek .........................   -   |   3
Michał Grymuza .......................   -   |  10
Śmigura ..............................   -   |   6
Franciszek Wietrzyk [?] ..............   -   |  15
Stanisław Zdyb .......................   -   |   9
Jan Zdyb .............................   -   |   3
Woyciech Czostkiewicz ................   -   |   6
Marcin Piwowar .......................   -   |   6
Wdowa Szymańska ......................   -   |   9
Marcin Koza ..........................   -   |   6
Jan Mordejowski ......................   -   |   6
Stanisław Jagiełczyk [?] .............   -   |  10
Janowa Chudzikowa ....................   -   |  10
Młynarka Wdowa .......................   -   |  10
Kazimierz Stachowicz .................   -   |   3
Piotr Połokowicz .....................   -   |   3
Antoni Latoszowicz ...................   -   |  10
Franciszek Pełon [?] .................   -   |  10
Jan Morel ............................   -   |  10
Matyasz Kuzyński .....................   -   |  [?]
Jędrzey Zdybowicz ....................   -   |  [?]
Józef Latoszowicz ....................   -   |  [?]

[KOLUMNA 2]                            Złote | Grosze
Michał Posuniak ......................   -   |  10
Dominik z Chałupki ...................   -   |   3
Mikołay Okoń .........................   -   |   6
Matyasz Nagórny ......................   -   |   6
Jan Kępa .............................   1   |  15
Tenże z Synem ........................   -   |  16
Kazimierz Barankowicz ................   -   |  14
Jan Barankowicz ......................   -   |  20
Wawrzyniec Jardzyk ...................   -   |  25
Jan Boguta ...........................   -   |   6
Andrzey Boguta .......................   1   |   3
Matyasz Kidacz .......................   -   |   3
Szymon Truskawka .....................   -   |  18
Mikołay Truskawka ....................   -   |   6
Błażey Furman ........................   -   |  12
Grzegorz Pilaszkiewicz ...............   -   |  12
Wolakowie ............................   -   |  24
Bartosz Zdyb .........................   -   |  12
Franek Jardzyk .......................   -   |  24
Woyciechowa Rusakowa [?] .............   -   |   3
Błażey Stachowicz ....................   -   |   3
Michał Łępka .........................   -   |  22
Jan Piatkowski [?] ...................   -   |  12
Kazimierz Tokarczyk ..................   -   |   6""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 111,
        "pagina": "fol. 55v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jan Jardzyk] / [Kazimierzowa Chmurowa] / [Grzegorzowa Pielaszkiewiczowa] / [Augustyn Zdyb] / [Mikołaj Rzadkowski] / [Marcin Bednarz] / [Józef Godowski?] / [Jakub Węgorkiewicz] / [Marcin Stachowicz] / [Wdowa Potęczna] / [Bartosz Rymarczyk] / [Wojciech Frankowicz] / [Matyasz Ruga?] / [Paweł Tkaczyk] / [Michał Grządka] / [Bartosz Antonik] / [Kazimierz Tokarczyk] / [Andrzej Ziętak] / [Adam Nowacki] / [Sebastyan Łapka] / [Wawrzyniec Jeś] / [Matyasz Jeś] / [Wojciech Jasiowicz] / [Krzysztof Nowaczek] / [Marcin Jasiowicz] / [Szymon Tokarczyk] / [Matyasz Taraszek] / [Stanisław Flisiak] / [Matyaszowa Tokarzowa] / [Jan Łaganka?] / [Matyasz Tkacz] / [Sebastyan Sucha] / [Wojciech Żak / Celi?] / [Wdowa Bartoszowa] / [Sebastyan Sowka] / [Mikołaj Nowaczek] / [Wojciech Tokarz] / [Bartosz Mędala] / [Adam Tokarczyk] / [Młynarz Gniebienny?] / [Paweł Tokarczyk] / [Jan Kępa] / [Pawłowa Rymarzowa] / [Antoni Jajczyk] / [Sebastyan Bartoszek] / [Kazimierz Bartoszek] / [Jakub Zycha] / [Jan Żak / Celi?] / [Stanisław Decyk] / [Paweł Wiatrek] / [Sebastyan Madejczyk] / [Szymon Madejczyk] / [Wdowa Wardężyna] / [Wojciech Wardęga] / [Wojciech Jardzyk] / [Jan Rodzonek] / [Stanisław Kieliszek] / [Piotr Rodzonek] / [Marcin Kępa] / [Augustyn Piotrowczyk] / [Stanisław Pyzik] / [Wawrzyniec Drąsik] / [Wojciech Wolak] / [Bartosz Decyk] / [Szymon Kołton] / [Bartosz Rzadkowski] / [Józef Olechowski]",
        "kategoria": "Sympla 1730",
        "opis_sprawy": "Druga strona taryfy podatkowej { Regestr Simplowy } z 28 XI 1730 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Miasta oraz Przedmieście Piasek — 33 pozycje) oraz Kolumna 2 (dokończenie Piasku oraz Przedmieście Zarzecze — 35 pozycji).",
        "kwoty_i_podatki": "Sympla 1730 (strona 2): 68 pozycji w dwóch kolumnach",
        "transkrypcja": """[KOLUMNA 1: Miasto cd., Piasek]          Złote | Grosze
Jan Jardzyk ...........................   -   |  25
Kazimierzowa Chmurowa .................   -   |   3
Grzegorzowa Pielaszkiewiczowa .........   -   |   6
Augustyn Zdyb .........................   -   |   4
Mikołay Rzadkowski ....................   -   |   4
Marcin Bednarz ........................   -   |   4
Józef Godowski [?] ....................   1   |   6
Jakub Węgorkiewicz ....................   -   |  18
Marcin Stachowicz .....................   -   |  15
Wdowa Potęczna ........................   -   |   2
Bartosz Rymarczyk .....................   -   |  15
Woyciech Frankiewicz ..................   -   |  12
Matyasz Ruga [?] ......................   -   |   4
Przedmieście Piasek.
Paweł Tkaczyk .........................   -   |  10
Michał Grządka ........................   1   |  12
Bartosz Antonik .......................   1   |   6
Kazimierz Tokarczyk ...................   -   |  24
Andrzey Zięta [Ziętak] ................   -   |  15
Adam Nowacki Deputat ..................   -   |   -
Sebastyan Łapka .......................   1   |   -
Wawrzyniec Jeś ........................   1   |   -
Matyasz Jeś ...........................   -   |  18
Woyciech Jasiowicz ....................   -   |  16
Krzych Nowaczek .......................   -   |  16
Marcin Jasiowicz ......................   -   |  24
Szymon Tokarczyk buduiący .............   -   |   -
Matyasz Taraszek ......................   -   |   8
Stanisław Flisiak .....................   -   |   6
Matyaszowa Tokarzowa ..................   -   |  20
Jan Łaganka [?] .......................   -   |  12
Matyasz Tkacz .........................   -   |  20
Sebastyan Sucha .......................   1   |   6
Woyciech Celi [Żak] ...................   1   |   -
Wdowa Bartoszowa ......................   -   |  10

[KOLUMNA 2: Piasek cd., Zarzecze]       Złote | Grosze
Sebastyan Sowka .......................   1   |   6
Woyciech Celi [Żak] ...................   1   |   6
Mikołay Nowaczek ......................   1   |   -
Woyciech Tokarz .......................   1   |   -
Bartosz Mędala ........................   1   |   6
Adam Tokarczyk ........................   -   |  12
Młynarz Gniebienny [?] ................   -   |  12
Kazimierz y Paweł Tokarczykowie .......   -   |  12
Kazimierz Tokarczyk ...................   1   |  12
Jan Kępa ..............................   -   |  24
Pawłowa Rymarzowa .....................   -   |  27
Antoni Jayczyk ........................   1   |   6
Sebastyan Bartoszek ...................   -   |  15
Kazimierz Bartoszek ...................   -   |  15
Jakub Zycha ...........................   1   |   -
Jan Celi [Żak] ........................   1   |   2
Przedmieście Zarzecze.
Stanisław Decyk .......................   -   |  10
Paweł Wiatrek .........................   1   |  22
Sebastyan Madeyczyk ...................   -   |  15
Szymon Madeyczyk ......................   -   |  20
Wdowa Wardężyna .......................   -   |  18
Woyciech Wardęga ......................   -   |  20
Woyciech Jardzyk ......................   1   |   -
Jan Rodzonek ..........................   1   |   -
Stanisław Kieliszek ...................   1   |   4
Piotr Rodzonek ........................   -   |  20
Marcin Kępa ...........................   -   |  24
Augustyn Piotrowczyk ..................   1   |  10
Stanisław Pyzik .......................   -   |  16
Wawrzyniec Drąsik [Drąs] ..............   1   |   -
Woyciech Wolak ........................   -   |  12
Bartosz Decyk .........................   -   |  10
Szymon Kołton .........................   -   |  24
Bartosz Rzadkowski ....................   1   |   -
Józef Olechowski ......................   -   |  12""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 112,
        "pagina": "fol. 56r (55/56)",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Tomasz Dubay] / [Wojciech Grząka] / [Grzegorz Rycers] / [Mikołaj Biegay] / [Tomasz Trayczak] / [Bartosz Trayczak] / [Paweł Biegayczyk] / [Łukasz Wójcik] / [Tomasz Żak / Celi?] / [Józef Jardzyk] / [Tomasz Kępa] / [Wojciech Koza] / [Walek Truskawka?] / [Paweł Kudryś] / [Szymon Młynarczyk] / [Wojciech Piotrowczyk] / [Jan Jajczyk] / [Wojciech Mikołajek?] / [Andrzej Pełonek] / [Wojciech Kawka] / [Tomasz Młynarczyk] / [Stanisław Rzadkowski] / [Paweł Biegayczyk] / [Wdowa Grzymkowa] / [Jakub Trayczak] / [Józef Zdyb] / [Paweł Kępa] / [Marcin Zdyb] / [Marcin Ćwieka Stary] / [Marcin Ćwieka Młody] / [Marcin Łucak] / [Jan Ćwieka] / [Matyasz Truskawka] / [Józef Pazowski?] / [Józef Jardzyk]",
        "kategoria": "Sympla 1730 / Straż nocna",
        "opis_sprawy": "Zakończenie { Regestru Simplowego } z 28 XI 1730 r. (dokończenie Zarzecza oraz Góry i Podlesie w dwóch kolumnach: 18 i 17 pozycji) oraz punkt porządkowy o pożarze w Kraśniku (śmierć bezimiennej białej głowy w ogniu na cmentarzu i przeprowadzone inkwizycje) i ustanowieniu 4 strażników nocnych (2 do północy, 2 od północy do dnia) z pensją po 82 zł na kwartał (328 zł rocznie) ze składek żydowskich.",
        "kwoty_i_podatki": "Straż nocna (4 strażników): 82 zł/kwartał = 328 zł/rok (z placów żydowskich)",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry y Podlesie]  Złote | Grosze
Thomasz Dubay ..........................   1   |   6
Woyciech Grząka ........................   1   |   6
Grzegorz Rycers ........................   -   |  12
Mikołay Biegay .........................   1   |   6
Thomasz Trayczak .......................   -   |  15
Bartosz Trayczak .......................   -   |  16
Paweł Biegayczyk .......................   -   |  24
Łukasz Wóycik ..........................   1   |  16
Thomasz Celi [Żak] .....................   -   |  24
Józef Jardzyk ..........................   1   |   6
Thomasz Kępa ...........................   -   |  12
Woyciech Koza ..........................   1   |   6
Walek Zięć Truskawki [?] ...............   -   |  12
Paweł Kudryś ...........................   -   |  24
Szymon Młynarczyk ......................   -   |  24
Woyciech Piotrowczyk ...................   -   |  24
Jan Jayczyk ............................   -   |  12
Góry y Podlesie.
Woyciech Mikołajek [?] .................   -   |  24

[KOLUMNA 2: Góry y Podlesie cd.]        Złote | Grosze
Andrzey Pełonek ........................   -   |  24
Woyciech Kawka .........................   -   |  24
Thomasz Młynarczyk .....................   -   |  24
Stanisław Rzadkowski ...................   -   |  12
Paweł Biegayczyk .......................   -   |   6
Wdowa Grzymkowa ........................   1   |  18
Jakub Trayczak .........................   1   |   6
Józef Zdyb .............................   1   |   -
Paweł Kępa .............................   -   |  12
Marcin Zdyb ............................   1   |   6
Marcin Ćwieka Stary ....................   -   |  24
Marcin Ćwieka Młody ....................   1   |  16
Marcin Łucak ...........................   1   |   -
Jan Ćwieka .............................   -   |  24
Zięć Truskawki ze Dworu ................   -   |  18
Józef Pazowski [?] .....................   -   |   6
Józef Jardzyk ..........................   -   |  12

NB. Jako zaś iuż się namieniło wyżey że w tym Roku Miasto
Kraśnik nieszczęśliwą przez ogień miało klęskę y iuż zalecona
iest Ostrożność Ognia: Tak gdy Tutayczeysey Białey głowy
pewney tu mieysca bezrozumney nikt nie wiedział śmierci: Jako-
wym sposobem umarła y ciało Iey na Cmen-
tarz niewiedzieć iakim Sposobem zawleczone było O czym solenne
zachodziły Inkwizycye y Przysięg tak wiele nastąpiło.
Więc Zabiegaiąc tak Całości Miasta Jako wszelkim nocnym
Przypadkom: od tey Elekcyi Iuż nie dwóch Strażników ale Czte-
rech Miasto Konserwować będzie takowym Sposobem aby Dwóch
Strażników z Wieczora Opowiedziawszy się Sławetnemu Rezyden-
towi Strzegli pilno Miasta do Północy, Drudzy zaś od Północy
opowiedziawszy się temuż Rezydentowi Strzec będą do Dnia. Za
które ich Straże powinni Ci którzy są na Regestrze wypisani
y ten Regestr ręką Delegacką iest podpisany składać się na
Kwartał po Złotych Ośmy dziesiąt y Dwa Tak aby na Czterech Stró-
żów Summa na rok wynosiła Złotych Trzysta Dwadzieścia Ośm.
Które Pieniądze Cechu mieyskiej od Żydów w Mieście Tak na placach
od Katolików pokupionych Jako y dawniey Żydowskich osia-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 113,
        "pagina": "fol. 56v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Mager Żyd] / [Samuel Wierzbowski] / [Jan Żochowski]",
        "kategoria": "Ordynacja / Konwent Kraśnicki",
        "opis_sprawy": "Zakończenie elekcji i ordynacji z 28 XI 1730 r.: dokończenie artykułu o opłacaniu straży nocnej, zasady wagi miejskiej w Ratuszu (kara 1 zł od funta), dług 26 zł Żyda Magera oraz ugoda (kondescencja) między Miastem a Konwentem Kraśnickim o kapitał 1225 zł z 7% prowizją (do spłaty 791 zł 22,5 gr zaległego wyderkafu w 2 niedziele pod dekretem Trybunału Koronnego). Podpisy komisarzy: Samuel Wierzbowski i Jan Żochowski.",
        "kwoty_i_podatki": "Kara 1 zł od funta za ważenie poza Ratuszem; dług Magera: 26 zł; Konwent Kraśnicki: kapitał 1225 zł (7% prowizji), zaległy wyderkaf 791 zł 22,5 gr",
        "transkrypcja": """dłych według regestru na kogo co położono wybierając przy
Sławetnym Magistracie y Żydach Starszych co kwartał wy-
płacać powinni.

Prowent z Wagi w Ratuszu Kraśnickim zostający Jako zdawna
in Publicum Miasta Kraśnika należał tak nie czyniąc Preiu-
dicium Prawom Miastu nadanym Tenże Prowent do Dyspozycyi
Rządu Mieyskiego na publiczne potrzeby powinien się obracać y
Ważenie Tak Wosków, Łoiów, Tiutuniów, Alantów, Wółów y innych
Towarów w Ratuszu nie po innych Domach być ma, Ktoby zaś
ważył się Fantami, albo też Wosku y inne towary u kupców
Kraśnickich bez wagi Ratuszney kupować takowy doświadcza-
ny od każdego funta zapłaci Magistratowi Kraśnickiemu po
Złotemu Jednemu.

Aże po spisanych Długach odezwał się z Swoim Długiem niewierny
Żyd Mager któremu Miasto Winno Złotych Dwadzieścia Sześć
y tego Długu Sławetny Magistrat nie Zapiera: Więc ten dług
przyznany Urząd Kraśnicki z Składek Mieyskich pomienionemu
Kredytorowi Wypłacić będzie powinien.

Na Ostatek Kiedy Dekretem Kondescensyonalnym między J.W.
Jmcią Dobrodzieiem y Pospólstwem Nacyi Chrześcianskiey Kra-
śnickiey z iedney, a Konwentem Kraśnickim z drugiey Strony Ro-
ku przeszłego Die Tertia Exaltationis Sanctae
Crucis Ferowanym [dopisek na marginesie: y Dekretem Trybunału Koronnego tegoż Roku approbowanym]:
Summa Tysiąc Dwieście pięć złotych przez
Mieszczanów Kraśnickich do Zapłacenia Konwentowi lub Płace-
nia od niey od Sta złotych po Siedmiu prowizyi nakazana: Która
to Summa Tysiąc Dwadzieścia pięć złotych od Dawnieyszych Miesz-
czanów Kraśnickich z Konwentu Kraśnickiego od lat Sta: po kilkunastu
Dziesięt złotych zaciągniona była Których Dłużników Regestr
y Zapisów Książka ręką delegacką iest podpisana y przy Magi-
stracie dla dochodzenia Sukcessorów onych Dłużników (którzyby
tę Summę złożyć y zapłacić powinni) zostawiona, Więc nim ta
Summa Kapitalna Tysiąc Dwadzieścia pięć złotych będzie złożona:
Magistrat starać się ma aby in Spatio Dwóch niedziel złotych Siedm-
set Dziewięćdziesiąt Jeden y groszy 22 1/2 na Zapłacenie Konwentowi Kraśnickiemu
Wyderkafu złożone były: sub executione.

Samuel Wierzbowski mp.
Jan Żochowski mpa.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 114,
        "pagina": "fol. 57r (56/57)",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Stanisław Sidacz] / [Tomasz Tyrawski] / [Grzegorz Pilaszkiewicz] / [Antoni Latoszowicz] / [Stanisław Decyk] / [Jan Żak / Celi?] / [Jan Kęmpa] / [Franciszek Jardzyk]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog i pierwsza część Percepty elekcji z 4 IX 1733 r. (obejmującej rachunki od 8 XI 1730 do 4 IX 1733 r.): rozliczenia exaktorów Stanisława Sidacza i Tomasza Tyrawskiego (20 sympel -> 395 zł 1 gr), Grzegorza Pilaszkiewicza i Latoszowicza (10 sympel -> 187 zł 17 gr), Stanisława Decyka z Zarzecza (30 sympel -> 412 zł 19 gr), Jana Celi? [Żaka] z Piasku (20 sympel -> 447 zł 22 gr), Jana Kęmpy (10 sympel -> 105 zł 15 gr) i Franciszka Jardzyka (20 sympel -> 381 zł 20 gr). Latus: 1930 zł 4 gr.",
        "kwoty_i_podatki": "Sidacz i Tyrawski: 395 zł 1 gr; Pilaszkiewicz i Latoszowicz: 187 zł 17 gr; Decyk: 412 zł 19 gr; Celi?: 447 zł 22 gr; Kęmpa: 105 zł 15 gr; Jardzyk: 381 zł 20 gr; Latus: 1930 zł 4 gr",
        "transkrypcja": """L. J. Ch. Amen.
Działo się w Kraśniku Dnia Czwartego Września
Roku Pańskiego Tysiącznego Siedmsetnego Trzy-
dziestego Trzeciego.

Ponieważ a Die Octava Novembris Anni Millesimi
Septingentesimi Trigesimi (lubo Corocznie bydź
powinna) nie było Elekcyi Magistratu, a to że nie
obserwuiąc Panowie Radni Dekretu Delegackiego
Rachunków nietylko miesięcznych, iako maią Sobie
naznaczono aby przy zdawaniu Rezydencyi zawsze
Rachunki z Exaktorami expedyowane były ale y
kwartałowych a ieszcze y Rocznych niemieli goto-
wych, lubo tak wiele razy mieli o tym nakazowa-
nie. Zapobiegaiąc dalszym Nieporządakom, a skwier-
czącego Pospólstwa Proźbie zadosyć czyniąc, a
bardziey Samey słuszności, lubo przy Szczupłym
y roboczym czasie też Rachunki ante Elekcyo-
nalne ziechawszy ad Fundum (według rozkazu
Jaśnie Wielmożnego Jmci Dobrodzieia) kazawszy
stanąć Exaktorom niżey wyrażonym takowym są
uczynione Sposobem:

Stanisław Sidacz z Tyrawskim wybierali
Sympel 20 Sympla a zł 17 gr 3 należało
zł 520. Na Retentach z Potrętami zosta-
ło zł 124 Wybranych ......................... zł  395 .  1 .

Grzegorz Pilaszkiewicz z Latoszewiczem wy-
bierali Sympel 10 a zł 17 gr 3. Należało
zł 260 Na Retentach zł 72 gr 13 Wybrano ..... zł  187 . 17 .

Stanisław Decyk z Przedmieścia Zarzycza
wybierał Sympel 30 a zł 28 gr 14 Należa-
ło zł 754. Na Retentach z Potrętem
zł 341. Wybranych ........................... zł  412 . 19 .

Jan Celi [Żak] z Przedmieścia Piasku wybierał
Sympel 20 a zł 26. Należało zł 520. Na
Retentach z Potrętem zł 148. 9. Wybranych .... zł  447 . 22 .

Jan Kęmpa wybierał Sympel 10. a zł 26 Na-
leżało zł 260. Na Retentach zł 154. gr 15
Wybranych ................................... zł  105 . 15 .

Franciszek Jardzyk wybierał Sympel 20
a zł 14 gr 6 Należało zł 404 Na Reten-
tach zł 62 Wybranych ........................ zł  381 . 20 .
                                       Latus   zł 1930 .  4 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 115,
        "pagina": "fol. 57v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Marcin Łucak] / [Pinkwas Dawidowicz] / [Szachna Korzenikowy] / [P. Tarachowicz?] / [JM X. Proboszcz Kraśnicki] / [JM Pan Rotmistrz] / [Icko Jarosławski] / [Szkolnik] / [Ickówna] / [Leybuś Boruchowicz] / [Ożyja?] / [Boruch] / [Stanisław Decyk] / [Jan Cegley? / Żak?] / [Jan Kęmpa] / [Franciszek Jardzyk]",
        "kategoria": "Rachunki przedelekcyjne",
        "opis_sprawy": "Dokończenie Percepty (Marcin Łucak 103 zł 20 gr, pogłówne 1316 zł 22 gr, łaniowe 120 zł, jateczne 40 zł, Ratusz 120 zł, Pinkwas 90 zł, Szachna 72 zł -> Summa Percepty: 3802 zł 16 gr) oraz pełna Expensa z 4 IX 1733 r.: pogłówne (979 zł), granadierzy (752 zł), puszkarze (206 zł), parkanowe (230 zł), P. Tarachowicz? pisarz Trybunału (35 zł), pisarz miejski (160 zł), Proboszcz Kraśnicki (60 zł), Rotmistrz (26 zł), spłaty wierzycieli żydowskich (Pinkwas 98 zł, Icko Jarosławski 30 zł 8 gr, Leybuś Boruchowicz 58 zł, Ożyja? 93 zł, Szachna 316 zł), reszty u Franka Jardzyka któremu regestra spłonęły (96 zł 26 gr) oraz potoczne expensa (547 zł 29 gr). Summa Expensy: 3802 zł 16 gr.",
        "kwoty_i_podatki": "Percepta: 1930 zł 4 gr + 103 zł 20 gr + 1316 zł 22 gr + 120 + 40 + 120 + 90 + 72 = 3802 zł 16 gr; Expensa: 979 + 752 + 206 + 230 + 21 + 35 + 160 + 38 + 60 + 26 + 98 + 30,8 + 8 + 14 + 58 + 93 + 20 + 316 + 2,23 + 6,24 + 3,26 + 96,26 + 547,29 = 3802 zł 16 gr",
        "transkrypcja": """Transport Percepty ........ zł 1930 .  4
Marcin Łucak wybierał Sympel 10 a
zł 14. 6 Na Retentach zł 38 gr 10.
Wybranych ................................... zł  103 . 20
Pogłównianych wybrano według Regestrów ...... zł 1316 . 22
Baniowego ................................... zł  120 . —
Jatecznego .................................. zł   40 . —
Z Ratusza ................................... zł  120 . —
Od Pinkwasa pożyczonych ..................... zł   90 . —
U Szachny pożyczonych ....................... zł   72 . —

Summa Percepty Pieniędzy .................... zł 3802 . 16

Z tey Percepty takowa się pokazuie Expensa:
Pogłównego za Kwitami zapłacono ............. zł  979 . —
Granadyerom Porcyi Letnich y Zimowych ....... zł  752 . —
Puszkarzom .................................. zł  206 . —
Parkanowego ................................. zł  230 . —
Deputatowi na Trybunał Zamoyski ............. zł   21 . —
P. Tarachowiczowi Pisarzowi Trybunału
     Zamoyskiego Pensyi ..................... zł   35 . —
Pisarzowi Salarium za Lat dwie .............. zł  160 . —
Słudze mieyskiemu Salarium .................. zł   38 . —
Jmci Xiędzu Proboszczowi Długu .............. zł   60 . —
P. Rotmistrzowi Długu ....................... zł   26 . —
Pinkwasowi Długu ............................ zł   98 . —
Ickowi Jarosławskiemu Długu ................. zł   30 .  8
Szkolnikowi Długu ........................... zł    8 . —
Ickównie Długu .............................. zł   14 . —
Leybusiowi Boruchowi Długu .................. zł   58 . —
Ożyi [?] Długu .............................. zł   93 . —
Boruchowi Długu ............................. zł   20 . —
Szachnie Długu z dawnym y z Prowizyą ........ zł  316 . —
Reszty u Stanisława Decyka .................. zł    2 . 23
Reszty u Jana Cegleia [Żaka] ................ zł    6 . 24
Reszty u Jana Kęmpy ......................... zł    3 . 26
Reszty u Franka Jardzyka allegat że
     mu Regestra zgorzały ................... zł   96 . 26
Na Expensa Potoczne, na Granadyerów na
Wikt y Puszkarzów kwitowego od Pie-
niędzy Pogłównianych na Exekucyą o
Parkanowe y na Fury &c. ..................... zł  547 . 29

Summa Expensy Pieniędzy ..................... zł 3802 . 16""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 116,
        "pagina": "fol. 58r (57/58)",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Andrzej Sadowski] / [Benedykt Strzałkowski] / [Wawrzyniec Pilaszkiewicz] / [Szymon Szankiewicz] / [Adam Wilczyński] / [Szymon Marszałek] / [Jędrzej Zdybowicz]",
        "kategoria": "Elekcja Magistratu / Kara sądowa",
        "opis_sprawy": "Sąd przedelekcyjny z 4 IX 1733 r.: skazanie pisarza Andrzeja Sadowskiego i burmistrza Benedykta Strzałkowskiego na 2 niedziele więzienia miejskiego oraz po 14 grzywien kary za niewykonywanie obowiązków pisarskich i zniewagę urzędu ('co tobie do tego alboś ty komisarz czy ty będziesz rachunków słuchał'). Następnie po wotywie w kościele obrano nowy Magistrat: wójt Wawrzyniec Pilaszkiewicz, radni Szymon Szankiewicz, Adam Wilczyński, Szymon Marszałek i Jędrzej Zdybowicz.",
        "kwoty_i_podatki": "Kara na Strzałkowskiego i Sadowskiego: 2 niedziele więzienia i po 14 grzywien (połowa miastu, połowa sądowi)",
        "transkrypcja": """Po zakończonych tedy modo quo Supra anteelekcyonal-
nych Rachunkach nim do obrania Nowego Magistratu
przystąpi się (Ponieważ w Dekrecie przy przeszłey
Elekcyi iest specialiter obwarowano aby Rachunki
Miesięczne przy każdey Rezydencyi Pisarze zaw-
sze in praesentia wszystkich PP. Radnych Cechmistrzów
Wóytów z Przedmieściów były zawsze expedyowane.
Regestra Percept y Expens podpisowane Retenta
aby zawsze były weryfikowane po każdey uchwale.
Uchwały na Exakcyą iak wiele Sympel wybierać
maią Exaktorowie y na iaką potrzebę, y za czy-
iey Exakcyi w Protokuł aby były wpisowane. Gdy
od przeszłey Elekcyi do dziś Dnia żadney Uchwały
zapisaney niemasz, Rachunku żadnego nieuczyniono
Retent nieweryfikowano (o co gdy PP. Radni
byli pytani, złożyli się że Sławetny Sadowski Pi-
sarz niechciał ani Uchwał zapisować ani Ra-
chunków Exaktorom pisać a brał Swoie Pensyą
należytą) ieszcze z Sławetnym Strzałkowskim in-
nym Burmistrzem odpowiadali obadwa co tobie
do tego alboś ty kommissarz czy ty będziesz Ra-
chunków słuchał bez co tak Dyspozycya Delega-
ckich Dekretów iako y Nierząd w Mieście y ze-
psowanie drugich. Więc tych obudwu tak Sławe-
tnego Strzałkowskiego iako y Sadowskiego Sąd
winnymi bydź uznaie nakazuie aby tak Sła-
wetny Strzałkowski jako y Sadowski obadwa Wię-
zienie mieyskie od daty Dzisieyszey za Tydzień za-
siadszy przez Niedziel dwie kontynuowali y przy
Wyjściu z Więzienia aby każdy z nich z Osoby Swo-
iey Grzywien Czternaście na potrzebę mieyską a
Sądowi ninieyszemu per medium in instanti zapła-
cili co maią uczynić pod Winą Banicyi wiecznej y
drugiey takowey kwoty na nich założoney.

Po skończoney tedy Wotywce w kościele tuteyszym Kra-
śnickim in Vocato Spiritu Sancto do Elekcyi Solita
praxi przystąpiwszy na Urzędy przez Vota całego
Miasta y Przedmieszczan są ci Obrani:

Na Urząd Wóytowski Sławetny Wawrzyniec Pi-
laszkiewicz.

Na Urząd Radziecki { Sławetny Szymon Szankiewicz
                    { Sławetny Adam Wilczyński
                    { Sławetny Szymon Marszałek
                    { Sławetny Jędrzey Zdybowicz""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 117,
        "pagina": "fol. 58v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Andrzej Sadowski] / [Mikołaj Okoniewicz] / [Grzegorz Pilaszkiewicz] / [Mikołaj Grzymek] / [Wawrzyniec Pilaszkiewicz]",
        "kategoria": "Elekcja Magistratu / Ordynacja",
        "opis_sprawy": "Dokończenie składu Magistratu z 4 IX 1733 r.: pisarz Andrzej Sadowski, deputat na Trybunał Zamoyski Mikołaj Okoniewicz, szafarze Grzegorz Pilaszkiewicz i Mikołaj Grzymek. Przysięga na Rotę z Saxonów oraz punkty 1–2 ordynacji (sądy wójtowskie co środę z ławnikami, sądy radzieckie co piątek rano).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Na Pisarstwo mieyskie Jędrzey Sadowski
Deputat na Trybunał Zamoyski Sławetny Mi-
kołay Okoniewicz.
Szafarze { Grzegorz Pilaszkiewicz
         { Mikołay Grzymek.

Który wszyscy in facie totius Communitatis ad Ima-
ginem Crucifixi Domini Nostri JESU Christi fle-
xis genibus Rotę w Saxonie opisaną super fi-
delitatem Urzędów Swoich poprzysięgli excepto
P. Mikołaia Okoniewicza Deputata Ten z
wykonaniem Juramentu na Trybunał Zamoy-
ski odsyła się.

Tak tedy nowo obranemu Magistratowi iako y całe-
mu Pospólstwu Zdrowia dobrego, y przy pożą-
danym Pokoiu Szczęśliwych Sukcessów powinszo-
wawszy co do dobrego porządku całości Miasta
y aby Ruiny ubogie Pospólstwo nie miało Oppres-
syi Szkody y krzywdy aby Pospólstwo nie cier-
piało Zacnie Sławetnemu Magistratowi vigo-
re Commissi J. W. Jmci Dobrodzieia a Pana
y Dziedzica Miasta tego mnie danego posta-
nawiam y Opisuię —

1mo. Aby Sławetny P. Pilaszkiewicz Wóyt z Sławetnemi
Ławnikami ze Czterema a Sam Piąty y z P. Pisa-
rzem Mieyskim, a in casu odiechania z Domów Ła-
wników gdy by ich tak wiele bydź niemogło to
y ze dwoma ieżeli iaka niewielka będzie spra-
wa Sądy Swoie co Tydzień w każdą Srodę ex-
cepto Gościnnych, bo te zawsze instantanee bydź
powinny, trzeźwo po Nabożeństwie z rana odprawować
y co z Sądów tych Akcydentów mieć będzie
Sam Sobie proportionatim za pracę wziąwszy
wespół z Sobą pracuiącym udzielał.

2do. Panowie Radni tymże Sposobem co Tydzień w każ-
dy Piątek Sądy Swoie trzeźwo z rana po Nabożeń-
stwie z przytomnością P. Pisarza według Pana
Boga y Sprawiedliwości pamiętaiąc na Przysięgi
Swoie, jako się obowiązali, aby odprawowali, y ci
z Akcydentów Sądowych wszyscy na Sądach
zasiadaiący aby partycypowali.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 118,
        "pagina": "fol. 59r (58/59)",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 3–5 ordynacji z 4 IX 1733 r.]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 3–5 ordynacji z 4 IX 1733 r.: comiesięczne rachunki exaktorów przed wójtem, cechmistrzami i dziesiętnikami przedmiejskimi, zapisywanie uchwał w protokole pod karą 50 grzywien oraz naprawa bram, murów, parkanów i więzienia miejskiego (kara 30 grzywien dla Magistratu i składka 300 zł na Synagogę Kraśnicką).",
        "kwoty_i_podatki": "50 grzywien (za brak wpisu uchwały do protokołu); 30 grzywien (za brak naprawy bram i murów); 300 zł (składka Synagogi Kraśnickiej)",
        "transkrypcja": """3tio. Ciż PP. Radni zdawaiąc Rezydencyą po Miesiącu
przy prezencyi Sław. P. Wóyta, aby z Exaktorami
Rachunki czynili tak z Percept iako y Expens zwo-
ławszy do tych Rachunków Cechmistrzów y z Przed-
mieściów Dziesiętników, y ieżeliby czego Exakto-
rowie niedobrali aby Retenta weryfikowali y do
wybierania podpisowali także y Rachunki podpiso-
wane aby podpisowali, y do Skrzynki Mieyskiey
chowali aby Regestra Percept y Expens do przy-
szłey Elekcyi mieli porządne y prawdziwe. Przy
tychże zdawaniach Rezydencyi aby za publiczne
Składki PP. Radni nieczestowali się y ieżeliby co
Szafarze expensowali z Pieniędzy Składkowych
to im przyjęto nie będzie przy Rachunkach Ge-
neralnych.

4to. Ile razy potrzeba będzie uczynić Składkę aby PP.
Radni y P. Wóyt konwokowawszy Cechmistrzów y
Dziesiętników z Przedmieściów pomiarkowawszy po-
trzebę aby Uchwały na siła Symplów potrzeba
będzie uchwały to zaraz Uchwałę w Protokuł za-
pisali y Regestrem co ma Exaktor wybierać poda-
li y tenże Regestr podpisali Exaktorom co
maią uczynić pod Utratą Urzędów y pod Grzywnami
każdego z Osoby Grzywien Pięćdziesiąt irremissibi-
liter na potrzebę Miasta dostać się maiących.

5to. A lubo w dawnieyszych Elekcyach położono iest aby
Sławetny Magistrat miał attendencyą w Reparacyą
Spustoszałych Bram, Murów, Parkanów, y Więzie-
nia Mieyskiego, a to wszystko y teraz podlega
znaczney ruinie. Więc aby tak w Bramach Mu-
rach y Parkanach (w których się znayduią powy-
walane częściami dziury) tudzież y w Więzie-
niu aby poreparowane były zaleca się Sławetne-
mu Magistratowi pod utraceniem Urzędów Swoich
y pod Winą Grzywien Trzydziestu na potrzebę
Mieyską założonych. Na którą iednak reparacyą
(iako się oczywiscie pokazuie) tak Bram Parka-
nów około Miasta, iż Żydzi własnie iak
niemal całe Miasto na Placach a oraz y w Do-
mach Katolickich posiedli, aby do rąk Exakto-
rów złożyli y oddali Złotych Trzysta in Spatio
Niedziel Dwunastu pod Surową Exekucyą
wszakże to dla Samychże ich ozdoby ponieważ
tych Złotych Trzechset w dawnieyszey Elekcyi dołożo-
nych nie wypłacili.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 119,
        "pagina": "fol. 59v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 6–10 ordynacji z 4 IX 1733 r.]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 6–10 ordynacji z 4 IX 1733 r.: zakaz żenienia się parobków chłopskich w mieście, spłata długów w ciągu 12 niedziel, zakaz służby kucharek chrześcijańskich u Żydów (kara 50 grzywien na magistrat i na każdego Żyda), prowent ratuszny na pensję pisarza oraz 20 zł na kwartał dla dwóch stróżów nocnych (opłacanych ze składki żydowskiej) i naprawa gościńców.",
        "kwoty_i_podatki": "50 grzywien (za kucharki chrześcijańskie u Żydów); 20 zł na ćwierć roku dla 2 stróżów nocnych",
        "transkrypcja": """6to. Ma y tego Sławetny Magistrat przestrzegać
aby ze Wsiów poblizszych Parobcy Chłopscy na Przed-
mieściach y w Mieście nieżenili się y nieosiadali ia-
ko iuż y w dawnieyszych Elekcyach dołożono ale
Mieszczanin czy Przedmieszczanin w Mieście, lub
na Przedmieściu, a Chłop we Wsi niech się żeni y
osiada.

7mo. Długi wszystkie niżey Specyfikowane dawnieysze
aby in Spatio Niedziel Dwunastu uchwaliwszy
Składkę Sławetny Magistrat wypłacił a in-
nych Długów Srogo nieważył się zaciągać
bez wiadomości Skarbu albo Dworu pod Są-
dem Surowym ostrzega się.

8vo. A ponieważ w przeszłych Elekcyach dołożono aby
wszystkie Onera w Podatkach do Skarbu Pań-
skiego należących Żydzi zarówną płacili kie-
dy niemal całe Miasto posiedli przez co Chrze-
ścianie maią krzywdę y teraz się postanawia
także aby Kucharki Chrześcianki u Żydów nie
służyły propter Scelera przykazuie się y Atten-
dencya w tym Sławetnemu Magistratowi na-
kazuie się, pod Winą Grzywien na Magistrat
na Skarb J. W. Jmci Dobrodzieia dostać się
maiących Pięćdziesiąt, y na każdego Żyda
który Kucharkę Chrześciankę trzymać będzie
tyleż się zakłada.

9no. Prowent Ratuszny (iako iest dołożono w daw-
nych Elekcyach) że iest znaczny, według dawne-
go Postanowienia Magistratu Pisarzowi z
tego Prowentu zapłacić każe a resztę na
Potrzebę Mieyską y reparacyą Ratusza
z którego Prowentu przy przyszłey da Pan
Bóg Elekcyi Sławetny Magistrat da Ra-
chunek. Stróżom zaś Nocnym dwoma
na Ćwierć Roku po Złotych Dwadzieścia
aby z uchwały Swoiey Żydzi kazali płacić, y
resztę im pozostałą z dawnych Lat także
y Słudze Mieyskiemu.

10mo. Goścince po Przedmieściach aby ponaprawiane
były, tak dla Gości y Furmanów przeieżdzaiących""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 120,
        "pagina": "fol. 60r (59/60)",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Saulek Wigdorowicz]",
        "kategoria": "Ordynacja miejska / Pożar i prawo",
        "opis_sprawy": "Punkty 11–16 ordynacji z 4 IX 1733 r.: kolejność miesięcznych rezydencji radnych, składanie pieniędzy u wójta, nowa sympla, naprawa Ratusza (kara 20 grzywien), ochrona przeciwpożarowa (drabiny, kadzie wody oraz nakaz zburzenia komina w izbie na piętrze u Saulka Wigdorowicza pod karą 100 grzywien) oraz nakaz zakupu księgi Saxona alias Porządku w ciągu tygodnia pod karą 20 grzywien.",
        "kwoty_i_podatki": "20 grzywien (za brak naprawy Ratusza); 100 grzywien (za komin u Saulka Wigdorowicza); 20 grzywien (za brak zakupu Saxona)",
        "transkrypcja": """którzy Pożytek czynią Miastu serio się Sławet-
nemu Magistratowi zaleca.

11mo. Rezydencyą PP. Radni, iako są położeni w Elek-
cyi po miesiącu iednym w koley trzymać będą
nie przedłużaiąc nic czasu nad Miesiąc, tak aby
do Roku każdy z PP. Radnych miał razy trzy
Rezydencyą.

12do. Jako w dawnieyszych Elekcyach dołożono aby po
każdey uchwaloney Składce z Miasta y Przedmie-
ściów Szafarze wybrane Pieniądze, aby żadnego Gro-
sza nie expensuiąc u Sław. P. Wóyta przy PP. Ra-
dnych deponowali, a gdy potrzeba nagła przypa-
dnie zeszedszy się tak Sławetny Magistrat y
Exaktorowie u Sław: P. Wóyta zapłacą, y kwit
do przyszłego Rachunku y Elekcyi odbiorą z wy-
płaconey Summy.

13tio. A że y przeszłey Elekcyi Sympla uformowana
dotąd trwała, Więc y teraz nowo postanowiona
Sympla aby nienaruszona była do Roku y dal-
szey Elekcyi.

14to. Ratusz ponieważ znaczney potrzebuie reparacyi
który Sławetnemu Magistratowi zaleca się aby
uchwaliwszy Składkę y Przedmieszczanom kazawszy
Drzewa przywieść in instanti kazali reparować
pod Winą Grzywien Dwudziestu na potrzebę miey-
ską założoney.

15to. A ponieważ y w dawnieyszey Elekcyi dołożono, że
Miasto tak znaczną przez Ogień poniosło ruinę,
Więc y w teraźnieyszey Elekcyi toż Samo się reas-
sumuie aby Drabina przy każdym Domie była
kadź Wody y kominów aby niebyło chociaż
w Izbach na drugim Piętrze jako się znayduie
y teraz u Saulka Wigdorowicza, który komin a-
by zaraz zrucony był zaleca się pod zakła-
dem na niego zaraz Grzywien Stu połowę
na Skarb J. W. Jmci Dobrodzieia, a połowa na
potrzebę Mieyską dostać się maiących.

16to. Zaleca się Sławetnemu Magistratowi aby zaraz
Saxon w przyszłym Tygodniu alias Porządek
kupili, pod Winą Grzywien Dwudziestu na potrze-
bę mieyską dostać się maiących.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 121,
        "pagina": "fol. 60v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Balcer Kaźmierski?] / [Łukasz Wieczorek] / [Adamowa Połokowiczowa] / [Jan Fiszer] / [Franciszek Kowal] / [Franciszek Wietrzyk] / [Szymon Dudek] / [Michał Grymuza] / [Stanisław Zdyb] / [Jan Zdyb] / [Wojciech Czostkiewicz] / [Marcin Piwowar] / [Wdowa Szymańska] / [Marcin Koza] / [Jan Mordejowski] / [Stanisław Sidacz] / [Stanisław Jagiełczyk?] / [Szymon Jankowicz] / [Stanisław Młynarz] / [Matyasz Pruga?] / [Piotr Połokowicz] / [Antoni Latoszowicz] / [Kazimierzowa Rokicka?] / [Jan Morel] / [Matyasz Latoszewicz] / [Andrzej Zdybowicz] / [Józef Latoszowicz] / [Michał Posuniak] / [Adam Posuniak] / [Wdowa Solecka] / [Mikołaj Okoń] / [Matyasz Nagórny]",
        "kategoria": "Ordynacja / Sympla 1733",
        "opis_sprawy": "Punkty 17–18 ordynacji z 4 IX 1733 r. (upomnienie dla pisarza miejskiego z pensją 60 zł, obowiązki deputata na 4 kadencjach z pensją 15 zł na każdą) oraz pierwsza strona nowej taryfy podatkowej { Sympla przy Elekcyi nowego Magistratu uformowana y postanowiona } w układzie dwukolumnowym (Kolumna 1: Miasto i Podwale za Miastem — 18 pozycji; Kolumna 2: Podwale cd. — 15 pozycji).",
        "kwoty_i_podatki": "Pensja pisarza: 60 zł; pensja deputata: 15 zł/kadencję; Sympla 1733 (strona 1): 33 pozycje",
        "transkrypcja": """17mo. Pisarz mieyski ponieważ się przeszłey Ele-
kcyi negligenter sprawował teraz się mu Admoni-
cya daie, aby Protokuły miał porządne y pięknie
według porządku pisane, osobliwie Wóytowski a
osobliwie Radziecki y w Radzieckim Protokole
aby Uchwały wszystkie na iakąkolwiek potrzebę
uchwalone wpisował, któremu Pensyi naznacza
się Złotych Sześćdziesiąt.

18vo. P. Deputat aby każdey Kadencyi nie opuścił Swo-
iey zaleca się któremu gdy na Kadencyą Swoię
na Trybunał Zamoyski poiedzie, aby Sławetny
Magistrat kazał zapłacić Złotych piętnaście
a gdy zaś niepoiedzie na którą Kadencyą to
od tey Solucyi Miasto wolne tych Kadencyi
bywa zawsze na Rok każdy cztery.

Sympla przy Elekcyi nowego Magistratu u-
formowana y postanowiona niżey się wyraża.

[KOLUMNA 1: Miasto & Podwale za Miastem] Złote | Grosze
Miasto.
Balcer Kaźmierski [?] ...................   -   |   8
Łukasz Wieczorek ........................   -   |   3
Adamowa Połokowiczowa ...................   -   |   3
Jan Fiszer Kotlarz ......................   -   |   4
Franciszek Kowal ........................   -   |   6
Franciszek Wietrzyk .....................   -   |   4
Szymon Dudek ............................   -   |   6
Michał Grymuza z Chału-
py y Niwek dwóch ........................   -   |  12
Podwale za Miastem.
Stanisław Zdyb z Ogrodów ................   -   |  10
Jan Zdyb ................................   -   |   4
Woyciech Czostkiewicz z Chału-
py Ogroda y Niwki Tokarz ................   -   |  15
Marcin Piwowar ..........................   -   |   5
Wdowa Szymańska .........................   -   |   3
Marcin Koza z Chałupy ...................   -   |   6
Jan Mordeyowski .........................   -   |   6
Stanisław Sidacz z Chał. y Ogr. .........   -   |   8
Stanisław Janczyk [Jagiełczyk?] z Chał. y Ogr. - |   4
Szymon Jankowicz z Chału.
y Ogródka Borunio .......................   -   |   8

[KOLUMNA 2: Podwale cd.]                 Złote | Grosze
Stanisław Młynarz .......................   -   |   -
Podmiey z Chałupy .......................   -   |   -
Panko y Ogro ............................   -   |   6
Tenże z kwatery Salik ...................   -   |   6
Matyasz Pruga [?] .......................   -   |   -
z Ogródka y z Ćwier-
ci Spocińskiey z
Spólnikami ..............................   -   |   9
Piotr Połokowicz ........................   -   |  10
Antoni Latoszowicz ......................   -   |  10
Kazimierzowa Rokicka [?] ................   -   |   4
Jan Morel ...............................   -   |   3
Matyasz Latoszewicz .....................   -   |   7
Andrzey Zdybowicz Burmistrz .............   -   |   -
Józef Latoszowicz .......................   -   |   6
Michał Posuniak .........................   -   |   6
Adam Posuniak z Niwki ...................   -   |   6
Tenże z Jarzyczynego ....................   -   |   2
Wdowa Solecka ...........................   -   |   6
Mikołay Okoń Deputat ....................   -   |   -
Matyasz Nagórny .........................   -   |   6""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 122,
        "pagina": "fol. 61r (60/61)",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Synowie Jana Kępy] / [Tomasz Kępa] / [Antoni Kępa] / [Kazimierz Barankowicz] / [Jan Barankowicz] / [Dominik] / [Józef Godowski?] / [Jakub Węgorek] / [Augustyn Zdyb] / [Benedykt Strzałkowski] / [Andrzej Boguta] / [Augustyn Piasecki] / [Kazimierz Kaźmierski] / [Kazimierz Pilaszkiewicz] / [Antoni Szulczyński] / [Wdowa Chmielowiczowa] / [Michał Kęmpka] / [Jan Frankowicz] / [Kazimierz Tokarczyk] / [Bartosz Rymarczyk] / [Jan Jardzyk] / [Paweł Tkaczyk] / [Stach Wolak] / [Bartosz Antonik] / [Wojciech Grządka] / [Andrzej Ziętak] / [Adamowa Głowacka] / [Wdowa Łapina] / [Wawrzyniec Jeś] / [Maryasz Jeś] / [Wojciech Jasiowicz] / [Krzych Nowaczek] / [Marcin Jasiowicz] / [Szymon Tokarczyk] / [Matyasz Taraszek] / [Stanisław Flisiak] / [Matyaszowa Wdowa] / [Jan Łaganka?] / [Matyasz Tkacz] / [Sebastyan Sucha] / [Wojciech Żak / Celi?] / [Mikołaj Nowaczek] / [Wojciech Tokarz] / [Bartosz Mędala] / [Adamowa Tokarczykowa] / [Jakub Młynarz] / [Paweł Tokarczyk] / [Jan Kęmpka] / [Pawłowa Rymarzowa] / [Antoni Jajczyk] / [Sebastyan Bartoszek] / [Kazimierz Bartoszek] / [Jakub Zycha] / [Jan Żak / Celi?] / [Stanisław Decyk] / [Paweł Wiatrek] / [Sebastyan Madejczyk] / [Szymon Madejczyk] / [Wdowa Wardężyna] / [Wojciech Wardęga] / [Wojciech Jardzyk] / [Jan Rodzonek] / [Stanisław Kieliszek] / [Piotr Rodzonek] / [Marcin Kępa] / [Augustyn Piotrowczyk] / [Stanisław Pyzik] / [Wawrzyniec Drąsik] / [Jędrzej Rymarczyk] / [Wawrzyniec Rymarczyk] / [Bartosz Decyk] / [Szymon Kołtonek] / [Bartosz Rzadkowski] / [Józef Olechowski] / [Wojciech Dubay] / [Kazimierz Łysak] / [Wojciech Grząka] / [Tomasz Tyrawski] / [Grzegorz Rycers] / [Mikołaj Biegay] / [Wojciech Pyzik] / [Tomasz Trayczak]",
        "kategoria": "Sympla 1733",
        "opis_sprawy": "Druga strona taryfy podatkowej { Sympla z 4 IX 1733 r. } w układzie dwukolumnowym: Kolumna 1 (dokończenie Podwala oraz Przedmieście Piasek — 44 pozycje) oraz Kolumna 2 (dokończenie Piasku oraz Przedmieście Zarzecze — 42 pozycje).",
        "kwoty_i_podatki": "Sympla 1733 (strona 2): 86 pozycji w dwóch kolumnach",
        "transkrypcja": """[KOLUMNA 1: Podwale cd., Piasek]          Złote | Grosze
Jana Kępy Synowie ......................   -   |   6
Tomasz Kęmpa ...........................   -   |   6
Antoni Kęmpa ...........................   -   |  18
Ciż z Ćwierci ..........................   -   |  10
Kazimierz Barankiewicz .................   -   |  10
Tenże gdzie Stodoła ....................   -   |   4
Jan Barankiewicz .......................   -   |  18
Dominik z Chałupki .....................   -   |   3
Józef Godowski [?] .....................   1   |   -
Jakub Węgorek ..........................   -   |  12
Augustyn Zdyb ..........................   -   |   6
Benedykt Strzałkowski ..................   1   |   -
Andrzey Boguta buduiący ................   -   |   -
Augustyn Piasecki ......................   -   |   4
Kazimierz Kaźmierski ...................   -   |   6
Kazimierz Pilaszkiewicz ................   -   |   6
Antoni Szulczyński .....................   -   |  15
Wdowa Chmielowiczowa ...................   -   |   2
Michał Kęmpka ..........................   -   |  10
Jan Frankiewicz ........................   -   |  10
Kazimierz Tokarczyk ....................   -   |   6
Bartosz Rymarczyk ......................   -   |  20
Jan Jardzyk ............................   -   |  20
Przedmieście Piasek.
Paweł Tkaczyk ..........................   -   |   8
Stach Wolak ............................   1   |  10
Bartosz Antonik ........................   1   |   -
Kazimierz Tokarczyk ....................   -   |  20
Woyciech Grządka .......................   -   |   6
Andrzey Ziętak .........................   -   |  20
Adamowa Głowacka .......................   -   |  12
Wdowa Łapina ...........................   1   |   5
Wawrzyniec Jeś .........................   1   |  20
Maryasz Jeś ............................   -   |  24
Woyciech Jasiowicz .....................   -   |  12
Krzych Nowaczek ........................   -   |   6
Marcin Jasiowicz .......................   -   |  20
Szymon Tokarczyk buduiący ..............   -   |   -
Matyasz Taraszek .......................   -   |   8
Stanisław Flisiak ......................   -   |   6
Matyaszowa Wdowa .......................   -   |  20
Jan Łaganka [?] ........................   -   |  12
Matyasz Tkacz ..........................   -   |  20
Sebastyan Sucha ........................   1   |   6
Woyciech Czeley [Żak] ..................   1   |   -

[KOLUMNA 2: Piasek cd., Zarzecze]       Złote | Grosze
Tamże Gajek [?] ........................   -   |  12
Mikołay Nowaczek .......................   1   |   -
Woyciech Tokarz ........................   1   |   6
Bartosz Mędala .........................   1   |   6
Adamowa Tokarczykowa liber .............   -   |   -
Jakub Młynarz ..........................   -   |  12
Kazim. y Paweł Tokarczykowie ...........   -   |  12
Kazim. Tokarczyk .......................   -   |  24
Jan Kęmpka Wóyt ........................   -   |   -
Pawłowa Rymarzowa ......................   -   |  24
Antoni Jayczyk .........................   1   |   6
Sebastyan Bartoszek ....................   -   |  24
Kazimierz Bartoszek ....................   -   |  15
Jakub Zycha ............................   -   |  24
Jan Czeley [Żak] .......................   1   |   6
Przedmieście Zarzecze.
Stanisław Decyk Wóyt ...................   -   |  10
Paweł Wiatrek ..........................   1   |   -
Sebastyan Madeyczyk ....................   -   |  12
Szymon Madeyczyk .......................   -   |  20
Wdowa Wardężyna ........................   -   |   6
Woyciech Wardęga .......................   -   |  20
Woyciech Jardzyk .......................   1   |   6
Jan Rodzonek ...........................   -   |  24
Stanisław Kieliszek ....................   1   |   -
Piotr Rodzonek .........................   -   |  22
Marcin Kępa ............................   -   |  12
Augustyn Piotrowczyk ...................   1   |   9
Stanisław Pyzik ........................   -   |  12
Wawrz. Drąs [Drąsik] ...................   1   |   -
Jędrzey Rymarczyk ......................   -   |  12
Wawrz. Rymarczyk .......................   -   |  12
Bartosz Decyk ..........................   -   |  12
Szymon Kołtonek ........................   1   |   -
Bartosz Rzadkowski .....................   1   |   -
Józef Olechowski .......................   -   |  12
Woyciech Dubay .........................   1   |   6
Kazimierz Łysak ........................   -   |  12
Woyciech Grząka ........................   1   |   6
Tomasz Tyrawski ........................   -   |   6
Grzegorz Rycers ........................   -   |  12
Mikołay Biegay .........................   1   |   6
Woyciech Pyzik .........................   -   |   6
Tomasz Trayczak ........................   -   |  15""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 123,
        "pagina": "fol. 61v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Bartosz Trayczak] / [Paweł Biegayczyk] / [Łukasz Wójcik] / [Tomasz Żak / Celi?] / [Józef Jardzyk] / [Tomasz Kępa] / [Wojciech Koza] / [Walek Zięć Janczurkowy] / [Paweł Kudryś] / [Szymon Młynarczyk] / [Wojciech Piotrowczyk] / [Jan Jajczyk] / [Wojciech Michoł?] / [Andrzej Pełonek] / [Wojciech Kawka] / [Tomasz Młynarczyk] / [Stanisław Rzadkowski] / [Wdowa Grzymkowa] / [Jakub Trayczak] / [Matyasz Strażniczek] / [Paweł Kępka] / [Józef Zdyb] / [Marcin Zdyb] / [Marcin Ćwieka Stary] / [Marcin Łucak] / [Franek Jardzyk] / [Bartosz Zdyb] / [Jan Ćwieka] / [Matyasz Truskawka] / [Wojciechowa Rusakowa?] / [Michał Wolak] / [Piotr Wolak] / [Błażej Jedynacz?] / [Szymon Truskawka] / [Marcin Ćwieka Młody] / [Wojciech Żakowski?] / [Jan Bogutka] / [Wawrzyniec Jardzyk] / [Matyasz Kidacz] / [Rochla z Niwki] / [Antoni Wilgocki] / [Jakub Giżyński] / [Pinkwas Dawidowicz] / [Icko Jarosławski] / [Zięć Chemiowy?] / [JM Pan Borzęcki] / [Leyzor] / [Samuel Wierzbowski]",
        "kategoria": "Sympla 1733 / Długi",
        "opis_sprawy": "Zakończenie { Sympli z 4 IX 1733 r. } (dokończenie Zarzecza oraz Góry i Podlesie w dwóch kolumnach: 25 i 16 pozycji — Summa Sympli: 76 zł 21 gr), rejestr długów do zapłacenia (Jakub Giżyński 25 zł 5 gr, Pinkwas Dawidowicz 108 zł, Icko Jarosławski 29 zł 15 gr, zięć Chemiowy? 17 zł 15 gr, dług Skarbowy przez JM Pana Borzęckiego 60 zł oraz dawny dług Leyzora) i podpis komisarza Samuela Wierzbowskiego.",
        "kwoty_i_podatki": "Summa Sympli: 76 zł 21 gr; Długi: Giżyński 25 zł 5 gr, Pinkwas 108 zł, Icko Jarosławski 29 zł 15 gr, zięć Chemiowy? 17 zł 15 gr, Borzęcki 60 zł",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry y Podlesie]  Złote | Grosze
Bartosz Trayczak .......................   -   |   8
Paweł Biegayczyk .......................   1   |   -
Łukasz Wóycik ..........................   1   |  12
Tomasz Czeley [Żak] ....................   -   |  20
Józef Jardzyk ..........................   1   |   6
Tomasz Kępa ............................   -   |   6
Woyciech Koza ..........................   -   |  18
Walek Zięć Janczurków ..................   -   |  18
Paweł Kudryś ...........................   -   |  20
Szymon Młynarczyk ......................   -   |  22
Woyciech Piotrowczyk ...................   -   |  18
Jan Jayczyk ............................   -   |  12
Góry y Podlesie.
Woyciech Michoł z Matką [?] ............   -   |  20
Andrzey Pełonek ........................   -   |  20
Woyciech Kawka .........................   -   |  24
Tomasz Młynarczyk ......................   -   |  24
Stanisław Rzadkowski ...................   -   |  10
Wdowa Grzymkowa ........................   -   |  24
Jakub Trayczak .........................   -   |  24
Tenże z Ćwierci y Niwki ................   -   |  15
Matyasz Strażniczek ....................   -   |  12
Paweł Kępka ............................   -   |   6
Józef Zdyb .............................   1   |   -
Marcin Zdyb ............................   -   |  18

[KOLUMNA 2: Góry y Podlesie cd.]        Złote | Grosze
Marcin Ćwieka Stary ....................   -   |  12
Marcin Łucak Wóyt ......................   -   |   -
Franek Jardzyk .........................   -   |  12
Bartosz Zdyb ...........................   -   |  12
Jan Ćwieka .............................   -   |  24
Matyasz Zięć Truskawki .................   -   |  18
Woyciechowa Rusakowa [?] ...............   -   |   6
Michał y Piotr Wolacy ..................   -   |  18
Błażey Jedynacz [?] ....................   -   |  10
Szymon Truskawka .......................   -   |  20
Marcin Ćwieka Młody ....................   -   |  22
Woyciech Żakowski [?] buduiący się .....   -   |   -
Jan Bogutka ............................   -   |  10
Wawrzyniec Jardzyk .....................   -   |   6
Matyasz Kidacz .........................   -   |   3
Rochla z Niwki od Organisty maiącey ....   -   |   6
Antoni Wilgocki z Niwki y Ogroda .......   -   |   9

Summa Sympli wynosząca złotych Siedmdzie-
siąt y Sześć, y groszy Dwadzieścia ieden.

Długi do zapłacenia należące które Sławe-
tny Magistrat zapłacić tenetur:
Jakubowi Gizińskiemu Długu ............. zł  25 .  5
Pinkwasowi Dawidowiczowi ............... zł 108 . —
Ickowi Jarosławskiemu .................. zł  29 . 15
Zięciowi Chemiowemu [Chmielowemu?] ..... zł  17 . 15
Długu Skarbowi należącego którego z
Solnych Pieniędzy zaciągnęli oddać
powinni do rąk Jm Pana Borzęckiego ..... zł  60 . —
Leyzorowi dawnego Długu co się z pora-
chunku z nim pokaże Magistrat do-
płacić ma.

Samuel Wierzbowski mp.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 124,
        "pagina": "fol. 62r (61/62)",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Tomasz Antoni Zamoyski]",
        "kategoria": "Elekcja / Prolog ordynacki",
        "opis_sprawy": "Prolog elekcji i kalkulacji z wtorku 17 XII 1737 r. (przed św. Tomaszem Apostołem) z komisji ordynata Tomasza Antoniego Zamoyskiego, starosty płoskirowskiego i pułkownika wojsk JKM, wyjaśniający 4-letnią przerwę w elekcjach od 1733 r. z powodu 'nieszczęśliwey w Oyczyźnie rewolucyi' (wojny o sukcesję polską). (Kolejna strona 62v pusta, niefilmowana).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Działo się w Kraśniku dnia Siedmnastego Gru-
dnia we Wtorek przed Ś. Thomaszem Apo-
stołem Roku Pańskiego Tysiącznego Siedm-
setnego Trzydziestego Siódmego.

Ponieważ przez lat cztery nie tylko dla nieszczęśliwey
w Oyczyźnie rewolucyi, ale też y innych partyku-
larnych przyczyn, tak Antecessor moy, iako y Ja
ob multas alias legalitates do obrania nowego Ma-
gistratu ziechać nie mogłem, więc teraz (lubo in de-
clivio Roku) upatrzywszy czas y sposobność, ex mune-
re officii mei et potestate od J.W. Jmci Pana Thomasza
na Zamościu Ordynata Zamoyskiego Starosty Płoski-
rowskiego Pułkownika Woysk J.K. M. y Rzeczypos[politej]
daney przystąpiłem do niego, oraz ad excipiendas
rationes perceptorum et expensorum z Prowen-
tów Miasta, y Składek różnych do dnia dzisiey-
szego zasummowanych, krótkey nie żałuię pra-
cy, y onę w Imię Pańskie zaczynam.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 125,
        "pagina": "fol. 63r (62/63)",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Mikołaj Grzymek] / [Sebastyan Bartoszek] / [Paweł Wiatrek] / [Tomasz Młynarczyk] / [Józef Zdyb] / [Kazimierz Tokarczyk] / [Stanisław Decyk] / [Stanisław Kieliszek] / [Bartosz Rzadkowski]",
        "kategoria": "Rachunki przedelekcyjne / Przedmieścia",
        "opis_sprawy": "Zestawienie { PERCEPTA Sympel y rożnych Podatków z Przedmieścia wybieranych } za okres od 1733 r. do 18 XII 1737 r.: rozliczenia 9 poborców przedmiejskich (Mikołaj Grzymek 1257+197+597 zł, Sebastyan Bartoszek 488 zł 27 gr, Paweł Wiatrek 538 zł 10 gr, Tomasz Młynarczyk 861 zł 29 gr, Józef Zdyb 303 zł 26 gr, Kazimierz Tokarczyk 221 zł 4 gr, Stanisław Decyk 167 zł 5 gr, Stanisław Kieliszek 204 zł 3 gr, Bartosz Rzadkowski 198 zł 22 gr). SUMMA Percepty: 5035 zł 6 gr.",
        "kwoty_i_podatki": "Grzymek: 1257 + 197 + 597 zł (exp. 1936 zł); Bartoszek: 488 zł 27 gr; Wiatrek: 538 zł 10 gr; Młynarczyk: 861 zł 29 gr; Zdyb: 303 zł 26 gr; Tokarczyk: 221 zł 4 gr; Decyk: 167 zł 5 gr; Kieliszek: 204 zł 3 gr; Rzadkowski: 198 zł 22 gr; SUMMA Percepty: 5035 zł 6 gr",
        "transkrypcja": """PERCEPTA Sympel y rożnych Podatków z
Przedmieścia wybieranych ab Anno 1733tio do
Dnia dzisieyszego 18. Grudnia w Roku 1737mym
które iak który Poborca wybierał każdego seorsive Specifikuię:
                                              Percepta | Expensa
Mikołay Grzymek według uchwał odebrał ....... zł 1257 .
     z Przedmieściów tenże odebrał .......... zł  197 .
     Pożyczanych przez Magistrat ............ zł  597 .
     Na te Summę Expensy Pokazał ............          | zł 1936 .
     Do zapłacenia Kredytorom u Magistratu zostaie      | zł  597 .
Sebastyan Bartoszek według uchwał należało .. zł  488 . 27
     Na tę Summę expensy Pokazał ...........          | zł  300 . 18
     Na Retentach u ludzi zostaie ...........          | zł  188 . 10
Paweł Wiatrek według uchwał należało ........ zł  538 . 10
     Na to Expensy Pokazał ..................          | zł  374 . 28
     Na Retentach u ludzi ...................          | zł  163 . 12
Tomasz Młynarczyk według uchwał ............. zł  861 . 29
     Na to Expensy Pokazał ..................          | zł  722 . 17
     Na Retentach u ludzi zostaie ...........          | zł  139 . 12
Józef Zdyb według uchwał należało ........... zł  303 . 26
     Na to expensy Pokazał ..................          | zł  224 . —
     Na Retentach u ludzi zostaie ...........          | zł   79 . 26
Kazimierz Tokarczyk należało ................ zł  221 .  4
     Na to expensy Pokazał ..................          | zł  205 .  4
     Na Retentach u ludzi ...................          | zł   16 . —
Stanisław Decyk według uchwał ............... zł  167 .  5
     Na to expensy Pokazał ..................          | zł  131 .  2
     Na Retentach u ludzi zostaie ...........          | zł   36 .  3
Stanisław Kieliszek według uchwał ........... zł  204 .  3
     Na to expensy Pokazał ..................          | zł  168 . 14
     Na Retentach u ludzi zostaie ...........          | zł   35 . 19
Bartosz Rzadkowski według uchwał ............ zł  198 . 22
     Na to expensy Pokazał ..................          | zł  165 .  6
     Na Retentach u ludzi zostaie ...........          | zł   33 . 16

SUMMA Percepty .............................. zł 5035 .  6 .""",
        "link_swa": LINK_SWA,
    },
]

all_data = part4 + part5_records
assert len(all_data) == 125

with open("/home/ubuntu/workspace/Gen/main_data_j28_part5.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(all_data)} rekordów do main_data_j28_part5.json")
