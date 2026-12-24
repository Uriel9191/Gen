#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part8.json (skany #1-#200 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part7.json", "r", encoding="utf-8") as f:
    part7 = json.load(f)

assert len(part7) == 175

part8_records = [
    {
        "nr_skanu": 176,
        "pagina": "fol. 88r",
        "data_rok": "1746",
        "osoby_i_podmioty": "[Ksiądz Proboszcz Kraśnicki] / [Żydzi Kraśniccy] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Dekret o świętach 1746",
        "opis_sprawy": "Dekret komisarza Dzierżanowskiego w sprawie skargi JM Xiędza Proboszcza Kraśnickiego na Żydów kurzących gorzałkę w święta uroczyste i niedziele: zakaz pracy po godzinie 6 rano po szabacie pod rygorem zabrania czapki/pokrywy aparatu gorzałczanego do dyspozycji proboszcza oraz zakaz szynkowania przed ranną mszą pod karą 10 funtów wosku do kościoła.",
        "kwoty_i_podatki": "Kara: zabranie pokrywy gorzałczanej; 10 funtów wosku do kościoła za szynkowanie przed ranną mszą",
        "transkrypcja": """Zachodziła Skarga od Imci Xiędza Proboszcza
Kraśnickiego że w Święta uroczyste y Niedziele
kurzą Żydzi Gorzałki. Więc stosuiąc się ad men-
tem dawnieyszych Konstytucyi, tudzież Ordyna-
cyjnego po inszych Miastach zwyczaiu, a oso-
bliwie pryncypalnego Miasta Zamościa
że o szóstey z rana tak w Niedzielę iako
y w Święto Uroczyste wszyscy przestać
roboty powinni; nakazuię serio aby y
tu w Kraśniku dłużey nie ważyli się
kurzyć gorzałki po Szabasie iak do
szóstey z rana. A in quantum po szóstey
godzinie z rana w Niedzielę zastanie któ-
rykolwiek z Kościelnych delegowany
idącą gorzałkę, tedy wolno mu będzie
zabrać czapkę alias pokrywę do dyspo-
zycyi Imci Xiędza Proboszcza. Szyn-
kować także nie powinni aż po raney
mszy pod winą Dziesięciu funtów wo-
sku do Kościoła mocą tego Dekretu.

                            Dzierżanowski.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 177,
        "pagina": "fol. 88v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Komisja elekcyjna 11 II 1749",
        "opis_sprawy": "Prolog aktu komisji elekcyjno-rachunkowej z 11 lutego 1749 r.: wskazanie na blisko trzyletnie rządy jednego Magistratu bez alternaty oraz wielkie retenta z niewypłaconych sympl przedmiejskich, z których pisarz i poborcy nie mogą zamknąć rachunków.",
        "kwoty_i_podatki": "Brak (prolog aktu z 11 II 1749 r.)",
        "transkrypcja": """Działo się w Kraśniku dnia iedena-
stego Miesiąca Lutego Roku Pańskiego
Tysiącznego Siedmsetnego Czterdziestego dziewiątego.

Lubo według Praw y Przywileiów wszyst-
kim Miastom Ordynacyi Zamoyskiey nada-
nych, corocznie Elekcya Nowego Magistra-
tu bywać powinna; iednak dla interessów
pilnieyszych gdy do tey punktual-
ności nie zawsze przychodzi, iako y
tu w Kraśniku iuż półtrzecia Roku na
Urzędach Swoich bez alternaty zostaią, a Pi-
sarz y Poborcy wielkie maią z rachunka-
mi trudności, że z niemi dla retentów
wielkich, przez renitencyą wielu Przed-
mieszczan Symplów niewypławnych, do
końca trafić nie mogą. Zaczyn dla zawo-
du y szkody całego Miasta, widząc bar-
zo potrzebną Elekcyą, ex munere Officij
mej nim do niey przystąpię, wprzód
rachunki Percept y expens wszelkich
w Imię Pańskie zaczynam.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 178,
        "pagina": "fol. 89r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Antoni Petrykowski] / [Wojciech Połokowicz] / [Grzegorz Pilaszkiewicz]",
        "kategoria": "Rachunki skarbowe 1746–1749",
        "opis_sprawy": "Zestawienie Percepty od 20 VII 1746 r. do 11 II 1749 r. (In Summa 3941 zł 2 gr): 18 sympel po 93 zł 15 gr (za rezydencji Szymona Szankiewicza 5 i 4 symple, Antoniego Petrykowskiego 3 i 3 symple, Wojciecha Połokowicza 2 symple, Grzegorza Pilaszkiewicza 6 sympel — razem 23 symple), opłaty rzeźników (54 zł), szarwarki Żydów (140 zł), prowent ratuszny za 2,5 roku (160 zł po kondonacji 15 zł pogorzelisk) oraz 5 rat pogłównego z lat 1746–1748.",
        "kwoty_i_podatki": "Symple: 467.15 + 280.15 + 187 + 374 + 280.15 + 561; Rzeźnicy, Żydzi, Ratusz: 54 + 140 + 160; Pogłówne (5 rat): 269.27 + 272.19 + 291.13 + 304.17 + 298.11; In Summa: 3941 zł 2 gr",
        "transkrypcja": """Rachunek Wszelkich Percept y Expens zaczyna-
iących się a d. 20 Julij Anni 1746 ad d. 11 Febrij
Anni 1749 kończących.

Percepta pieniędzy Symplowych               Złote | Grosze | Sz.
Za Rezydencyi Sławetnego Szymona Szan-
  kiewicza Uchwalono Sympel 5 każda
  sympla wynosząca fl 93 gr 15 eff. fl ...... 467 | 15 | -
Za Rezydencyi S. Antoniego Petrykowskiego
  Uchwalono Sympel 3 a fl 93 gr 15 eff. fl .. 280 | 15 | -
Za Rezydencyi S. Woyciecha Połokowicza
  Uchwalono Sympel 2 a fl 93 gr 15 eff. fl .. 187 |  - | -
Za Rezydencyi S. Szymona Szankiewicza
  Uchwalono Sympel 4 a fl 93 gr 15 eff. fl .. 374 |  - | -
Za Rezydencyi S. Antoniego Petrykowskiego
  Uchwalono Sympel 3 a fl 93 gr 15 eff. fl .. 280 | 15 | -
Za Rezydencyi S. Grzegorza Pilaszkiewicza
  Uchwalono Sympel 6 a fl 93 gr 15 eff. fl .. 561 |  - | -
Od Rzeźników z Jatek .......................  54 |  - | -
Od Żydów za Szarwarki ....................... 140 |  - | -
Prowentu Ratusznego za półtrzecia roku należało
  by się fl 175, a że go miasto Kondonowało fl 15
  ratione pogorzeliska, przeto oddał tylko .. 160 |  - | -

Percepta Pogłownego z Uchwał na Raty ut infra
Na ratę 7bri Ani 1746ti patuit z uchwał ..... 269 | 27 | -
Na ratę Marc. Ani 1747 patuit ............... 272 | 19 | -
Na ratę 7bris Ani 1747 patuit z uchwał ...... 291 | 13 | -
Na ratę Marc. Ani 1748 patuit z uchwał ...... 304 | 17 | -
Na ratę 7bris Ani 1748 patuit z uchwał fl ... 298 | 11 | -

                                In Summa fl . 3941 |  2 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 179,
        "pagina": "fol. 89v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Zultowski] / [Pikusinski] / [Kołubowski?] / [Sługa Miejski] / [Pisarz] / [Deputat Trybunalski] / [Deputat Pogłówniany]",
        "kategoria": "Rachunki skarbowe 1746–1749",
        "opis_sprawy": "Pierwsza karta Expensy za lata 1746–1749 (1mum Latus 2712 zł 8 gr): pogłówne chrześcijańskie za 5 rat (1277 zł 25 gr), puszkarze do Fortecy Zamojskiej za 10 rat (260 zł), pisarz trybunalski (40 zł), lenung granatierów (114 zł), solowe (120 zł), parkanowe (200 zł), podwody solne i żelazne (96 zł 28 gr), deputat trybunalski do Zamościa (138 zł), P. Zultowski (2 zł 4 gr), P. Pikusinski (3 zł 20 gr), wyrżnięcie nowej pieczęci (30 zł), P. Kołubowski? (16 gr) oraz traczom od rżnięcia drzewa do młyna (140 zł).",
        "kwoty_i_podatki": "1mum Latus Expensy: 2712 zł 8 gr",
        "transkrypcja": """Expensa Pieniędzy                           Złote | Grosze
Pogłownego od Chrześcian (excepto Żydów)
  wypłacono według Kwitów Deputackich
  za Rat pięć includendo ratę 7br. 1748 fl .. 1277 | 25
Exekucyi od tegoż pogłównego fl .............    2 | 14
Puszkarzom do Fortecy Zamoyskiey
  za Rat 10 należących fl ....................  260 |  -
Exekutorom od tegoż puszkarskiego fl .........   20 | 10
Pisarzowi Trybunalskiemu pro Ma. fl ..........   40 |  -
Granatyerom Lenungu za 12 miesięcy fl ........  114 |  -
Exekucyi o tenże Lenung fl ...................    6 | 13
Solowego pro Annis 1747 et 1748 fl ...........  120 |  -
Parkanowego za Rok 1748 fl ...................  200 |  -
Za podwody solne, żelazne y inne fl ..........   96 | 28
Kursorom w potrzebie mieysk. y koza-
  kom przeieżdzaiącym z uniwers. fl ..........   43 | 11
Słudze Mieyskiemu na rożne potrze-
  by y Solaria fl ............................   94 | 11
Pisarzowi co pole rewidował pro vict. ........   25 | 17
Deputatowi przy wybieraniu sypp na Eyt. fl ...   18 | 23
Deputatowi Trybunalskiemu do Za. fl ..........  138 |  9
P. Zultowskiemu przeieżdzaiąc do grani. fl ....    2 |  4
P. Pikusinskiemu będąc w Kraśniku fl .........    3 | 20
P. Deputatowi Pogłównianemu do Lubli-
  na pro honorario ...........................   42 | 20
PP. Burmistrzom pro honorario fl .............   24 |  -
Do Kołyli do Decymy z Kwitowym fl ............    3 | 16
PP. Urzędnikom iadąc do granicy fl ...........    3 | 19
Od wyrżnięcia pieczęci nowey y słod. fl ......   30 |  -
P. Kołubowskiemu [?] pro honorario ...........    - | 16
Na Mszą Świętą y Organiście fl ...............    3 | 15
Traczom od rżnięcia drzewa do młyna fl .......  140 |  -
                                1mum Latus ... 2712 |  8.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 180,
        "pagina": "fol. 90r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Czarna Żydówka] / [Wdowa Berkowa] / [Berko Abrahamowicz] / [Pisarz Trybunału]",
        "kategoria": "Rachunki skarbowe 1746–1749",
        "opis_sprawy": "Druga karta Expensy za lata 1746–1749 (2dum Latus expensy 621 zł 22 gr): wydatki na żołnierzy, posiedzenia elekcyjne, majstrów robiących koło jatki i studni (12 zł), strażników miejskich, szafarzy (13 zł 19 gr), proch na Boże Ciało i święta (14 zł 17 gr), spłatę długów żydowskich (Czarney Żydówce 4 zł 24 gr, Wdowie Berkowey 3 zł, Berkowi Abrahamowiczowi 234 zł) oraz potrętów symplowych (189 zł 26 gr).",
        "kwoty_i_podatki": "2dum Latus expensy: 621 zł 22 gr (w tym B. Abrahamowiczowi 234 zł, potrętów symplowych 189 zł 26 gr)",
        "transkrypcja": """                                              Złote | Grosze
Przy zdawaniu Rezydencyi na Sposóf fl .........  8 |  2
Żołnierzom przechodzącym rożnym fl ............  8 | 23
Podbytnon Pana Pisarza Trybunału fl ...........  2 | 16
Na honoraria dla Rożnych ...................... 45 |  9
Podczas Elekcyi pro victualibus ............... 29 | 10
Exekutorom Solowego, Parkanowego y na
  Inne potrzeby Zachowczym fl ................. 41 |  -
Maystrowi co robili koło Jatki y Studni ....... 12 |  -
Za płótno na Worki na pieniądze ...............  - |  7
Strażnikom mieyskim fl ........................  - | 19
Szafarzom dwóma na potrzeby rożne fl .......... 13 | 19
Kobitom od grabienia siana y kosia fl .........  1 |  8
Mistrzowi przechodzącym z chydiami fl .........  1 | 19
Za papier na Potrzebę mieyską fl ..............  - |  9
Na proch na Boże Ciało y święta fl ............ 14 | 17
Kowalowi od naprawy na więźnia ................  - |  4
Od Pochowania ubogich ludzi fl ................  1 | 21
Czarney Żydówce długu za ciąg fl ..............  4 | 24
Wdowie Berkowey długu fl ......................  3 |  -
Berkowi Abrahamowiczowi fl ....................234 |  -
Potrętów Symplowych według Re-
  gestrów podanych fl .........................189 | 26
                    2dum Latus expensy ........621 | 22.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 181,
        "pagina": "fol. 90v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Szymon Rzeszowski] / [Jan Pilaszkiewicz] / [Maciej Łapka] / [Bartłomiej Rzadkowski] / [Antoni Tokarczyk] / [Kazimierz Słomkowski] / [Wojciech Frankiewicz] / [Antoni Wilczek]",
        "kategoria": "Retenta symplów 1746–1748",
        "opis_sprawy": "Zestawienie retentów symplowych za lata 1746–1748 z wykazem poborców w kolumnie Wybory (3tium latus retent symplowych 281 zł 20 gr): Szymon Rzeszowski z Janem Pilaszkiewiczem, Maciej Łapka, Bartłomiej Rzadkowski, Antoni Tokarczyk, Kazimierz Słomkowski z Frankiewiczem oraz Antoni Wilczek.",
        "kwoty_i_podatki": "3tium latus retent symplowych: 281 zł 20 gr",
        "transkrypcja": """Wybory | Retenta Symplów                                  Złote | Gr
Poborcy na Sympel 5 zostali według Regestrów Pisarskich Anni 1746:
  Szymon Rzeszowski z Janem Pilaszkiewiczem .................  8 | 14
  Maciey Łapka ..............................................  7 |  2
  Bartłomiey Rzadkowski .....................................  5 | 15
  Antoni Tokarczyk .......................................... 12 | 25
Poborcy na Sympel 3 zostali według Regestrów Pisarskich Anni 1747:
  Szymon Rzeszowski z Pilaszkiewiczem .......................  3 | 25
  Maciey Łapka .............................................. 12 |  7
  Bartłomiey Rzadkowski ..................................... 10 |  2
  Antoni Tokarczyk ..........................................  9 | 17
Poborcy na Sympel 2 zostali według Regestrów Pisarskich Anni 1747:
  Szymon Rzeszowski z Pilaszkiewiczem ....................... 10 | 14
  Maciey Łapka .............................................. 22 | 14
  Bartłomiey Rzadkowski .....................................  4 | 13
  Antoni Tokarczyk ..........................................  4 | 13
Poborcy na Sympel 4 zostali według Regestrów Pisarskich Anni 1747:
  Szymon Rzeszowski z Pilaszkiewiczem ....................... 12 | 28
  Maciey Łapka ..............................................  9 | 22
  Bartłomiey Rzadkowski .....................................  6 | 19
  Antoni Tokarczyk ..........................................  2 | 22
Poborcy na Sympel 3 zostali według Regestrów Pisarskich Anni 1748:
  Kazimierz Słomkowski z Frankiewiczem ......................  1 | 22
  Maciey Łapka .............................................. 14 | 17
  Bartłomiey Rzadkowski ..................................... 18 |  8
  Antoni Wilczek ............................................ 17 | 15
Poborcy na Sympel 6 zostali według Regestrów Pisarskich Anni 1748:
  Kazimierz Słomkowski z Frankiewiczem ...................... 17 | 23
  Maciey Łapka .............................................. 14 | 28
  Bartłomiey Rzadkowski ..................................... 13 |  8
  Antoni Wilczek ............................................ 40 |  6
                            3tium latus retent symplowych ... 281 | 20.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 182,
        "pagina": "fol. 91r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Maciej Dryga] / [Wojciech Frankowicz] / [Maciej Łapka] / [Bartłomiej Rzadkowski] / [Antoni Tokarczyk] / [Szymon Rzeszowski] / [Antoni Pilaszkiewicz] / [Jan Zdyb] / [Antoni Wilczek] / [Kazimierz Słomkowski] / [Wojciech Frankiewicz]",
        "kategoria": "Retenta pogłównego i bilans 1749",
        "opis_sprawy": "Zestawienie retentów pogłównego za lata 1746–1748 (4tu latus retent Pogłównianych 62 zł) oraz Rekapitulacja Percepty 3941 zł 2 gr (Expensy 2712.8 + 621.22, Retenta 281.20 + 62, Summa Expensy z retentami 3677 zł 20 gr, niedobór do wyrównania Percepty 263 zł 12 gr, Summa iuncta 3941 zł 2 gr).",
        "kwoty_i_podatki": "4tu latus retent Pogłównianych: 62 zł; Summa Expensy z retentami: 3677 zł 20 gr; Niedobór: 263 zł 12 gr; Summa iuncta: 3941 zł 2 gr",
        "transkrypcja": """Wybory | Retenta Pogłownego                               Złote | Gr
Poborcy na Ratę Septembrową zostali według Reg. Anni 1746:
  Maciey Dryga z Woyciechem Frankowiczem ....................  8 | 25
  Maciey Łapka ..............................................  2 |  5
  Bartłomiey Rzadkowski .....................................  - | 18
  Antoni Tokarczyk ..........................................  - |  7
Poborcy na Ratę Marcową zostali według Reg. Anni 1747:
  Szymon Rzeszowski z Anto. Pilaszkiewiczem .................  3 | 12
  Maciey Łapka ..............................................  2 |  5
  Bartłomiey Rzadkowski .....................................  2 | 10
  Antoni Tokarczyk ..........................................  - | 21
Poborcy na Ratę Septembrową zostali według Reg. Anni 1747:
  Szymon Rzeszowski z Pilaszkiewiczem .......................  1 |  7
  Maciey Łapka ..............................................  - | 13
  Bartłomiey Rzadkowski .....................................  7 |  2
  Antoni Tokarczyk ..........................................  1 | 13
Poborcy na Ratę Marcową zostali według Reg. Anni 1748:
  Jan Zdyb z Anto. Pilaszkiewiczem .......................... 12 |  5
  Maciey Łapka ..............................................  - | 11
  Bartłomiey Rzadkowski .....................................  3 | 11
  Antoni Wilczek ............................................  2 |  8
Poborcy na Ratę Septembrową zostali według Reg. Anni 1748:
  Kazimierz Słomkowski z Frankiewiczem ......................  5 |  2
  Maciey Łapka ..............................................  1 |  5
  Bartłomiey Rzadkowski .....................................  6 |  6
  Antoni Wilczek ............................................  - | 24
                            4tu latus retent Pogłównianych .. 62 |  -

Rekapitulacya Percepty 3941. gr 2
  Expensy in primo latere fl .............................. 2712 |  8
          in secundo latere fl .............................  621 | 22
  Retentów symplowych in 3tio latere fl ....................  281 | 20
  Retentów pogłównianych in 4to latere fl ..................   62 |  -
  Summa Expensy z retentami ................................ 3677 | 20
  Niestaie ad complementum Percepty ........................  263 | 12
                                            Summa iuncta ... 3941 |  2.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 183,
        "pagina": "fol. 91v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Szymon Marszałkowski] / [Grzegorz Pilaszkiewicz] / [Antoni Petrykowski] / [Franciszek Połokowicz] / [Mikołaj Biegaj] / [Andrzej Sadowski] / [Magistrat Kraśnicki]",
        "kategoria": "Elekcja Magistratu 11 II 1749",
        "opis_sprawy": "Elekcja nowego Magistratu w dniu 11 lutego 1749 r. po Mszy św. de Spiritu Sancto w kościele farnym, odbyta w domu Sławetnego Szankiewicza: wójt Szymon Marszałkowski (Marszałek), radzieccy Grzegorz Pilaszkiewicz, Antoni Petrykowski, Franciszek Połokowicz, Mikołaj Biegaj, deputat na Trybunał Szymon Szankiewicz, pisarz miejski Andrzej Sadowski.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """Po expedyowanych tedy rachunkach, ogło-
siwszy całemu Miastu y konwokacyą
uczyniwszy Votywy w Kościele Farnym
de Spiritu Sancto wysłuchawszy, y po
niey w Dom Sławetnego Szankiewicza
przyszedłszy, per vota usitata zacza-
wszy od naystarszego do naymłodszego
Cechu, a potym Samego Pospólstwa,
Ci są zgodnie na Urzędy obrani, to iest:
  Na Urząd Wóytowski Sław. Szymon Marszałkowski.
  Na Urząd Radziecki:
    Sław. Grzegorz Pilaszkiewicz
    Sław. Antoni Petrykowski
    Sław. Franciszek Połokowicz
    Sław. Mikołay Biegay.
  Deputat na Trybunał Sław. Szymon Szankiewicz.
  Pisarz Mieyski Sław. Andrzey Sadowski.

Którzy observata juris Solennitate przysięgę
super fidelitatem juxta formam Saxoni-
cam wykonali, a Deputat dzisieyszy na
przyszłą Kadencyą Trybunału z swoią
przysięgą odsyła się, któremu to Ma-
gistratowi Nowo obranemu powinszo-
wawszy, zdrowia dobrego od Pana Boga
życząc, usilnie zalecam co należy do dobre-
go porządku, ażeby według Artykułów...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 184,
        "pagina": "fol. 92r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Magistrat Kraśnicki]",
        "kategoria": "Ordynacja komisarska 11 II 1749",
        "opis_sprawy": "Pierwsza część ordynacji z 11 II 1749 r.: zachowanie powagi burmistrzowskiej (zakaz wdawania się w dyskursy z lekkimi ludźmi i biesiad trunkowych), surowa egzekucja sympli i zaległych retentów (z wyjątkiem zupełnie ubogich) oraz ostrzeżenie przed przerwaniem grobli i niedokończonego upustu przy młynie miejskim.",
        "kwoty_i_podatki": "Brak (przepisy o grobli, upuście i retentach)",
        "transkrypcja": """w prawie opisanych wszystko pełnili, dawne
punkta Delegackie iak się sprawować y rzą-
dzić maią często czytali, Powagę Swoię Bur-
mistrzowską szanować umieli, z lekkiemi
ludźmi w dyskursa nie wdawali się, y z
niemi w Kompanij przy iakimkolwiek
posiedzeniu a osobliwie trunkowym
nie przestawali, upartych Przedmieszcza-
nów w wypłacaniu Symplów nieodwło-
cznie karali, iednak secundum mensu-
ram Winy, na iaką kto zasłuży, Rema-
nenta tak dawnieysze iako y teraźniey-
sze do rachunku podane wszystkiemi
sposobami odebrać starali się et in com-
modum miasta obrócili, temu szczegul-
nie opuściwszy który żadnego mieć nie
może oddania sposobu.

Ponieważ Grobla u młyna ieszcze zupełnie
y fundamentalnie nie iest dokończona,
y upust wcale ladaiako zaczęty y ieszcze
nieskończony, więc przestrzegam aby
mocno pilnować wody, żeby uchoway
Boże szkody nienarobiła, bo in quantum...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 185,
        "pagina": "fol. 92v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Magistrat Kraśnicki]",
        "kategoria": "Ordynacja komisarska 11 II 1749",
        "opis_sprawy": "Dokończenie nakazu naprawy upustu przy młynie oraz szczegółowe uregulowanie szarwarków grobelnych: nakaz spisywania wszystkich gospodarzy na tablicy jak z pańszczyzny i zakaz wysyłania do robót małych dzieci ('co przy domu w piasku gmyrzą'), które tylko zawadzają zamiast pracować.",
        "kwoty_i_podatki": "Brak (ordynacja o szarwarkach grobelnych)",
        "transkrypcja": """...przez iakową dezolacyą Młyn wakował-
by, to całego Miasta będzie utrata
nie Skarbowa, przeto zalecam (gdy mi
się tak zdaie) aby Upust iako nayprę-
dzey a fundamentalnie sporządzić.

Kiedy się trafi Szarwark do roboty iakiey
grobelney, to wielką maią iedni krzy-
wdę, drudzy roskosz, bo iedni którzy
posłuszni wyszlą, a drudzy nie, albo
iedni słusznych ludzi wyprawią, dru-
dzy tylko takie dzieci co przy domu
w piasku gmyrzą. Zaczyn rozkazuiąc
Szarwark, naylepiey mieć każdego na-
pisanego, żeby się tak rachował iak
z Pańszczyzny, nie wyidzie naprzykład
iednego tygodnia, to drugiego (niewy-
mazany z tablicy) będzie musiał, dzie-
ci zaś małych, które bardziey zawadzaią
aniżeli robią, nie przyimować odegnać,
to robota iak będzie od wszystkich
równa, y Panu Bogu y ludziom miła
będzie y spora, nie będzie oraz tak cięż-
kiego dla ludzi uciążenia, y od nich narzekania.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 186,
        "pagina": "fol. 93r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Pisarz (Andrzej Sadowski)]",
        "kategoria": "Ordynacja komisarska 11 II 1749",
        "opis_sprawy": "Nakaz bieżącego rozliczania poborców po każdej uchwale symplów przez Magistrat lub rezydenta z ławnikami oraz nakaz wyjaśnienia w ciągu 4 tygodni brakującej kwoty 263 zł 12 gr z rachunków 1746–1749 (w przeciwnym razie przeszli urzędnicy będą musieli zwrócić tę sumę pospólstwu).",
        "kwoty_i_podatki": "Niedobór do wyjaśnienia lub zwrotu: 263 zł 12 gr",
        "transkrypcja": """Po każdej uchwale Symplów y po wybraniu
onych, powinien Sławetny Magistrat
albo przynaymniey Rezydent z Ławnikami
zasieść y rachunek z poborcami uczynić,
kto czego nie dododał zaraz w tym pun-
kcie napisawszy osobliwy Regestr serio
examinować, dla iakich racyi y przy-
czyn zatrzymał, y w naymnieyszą nie
puszczaiąc dilatią zaraz te podane
od Exaktorów retenta odbierać, upar-
tych exequować, złośliwych więzie-
niem karać y póty w nim trzymać
póki zupełney nie uczyni satysfakcyi.

Porachowawszy Expensę wszystką z retentami
y potrętami, niestaie ad complementum wy-
rażoney w rachunku Percepty fl 263 gr 12
którego decessu PP. Urzędnicy przeszli szu-
kać koniecznie y dochodzić powinni, ieżeli
Pisarz nie opuścił iakiey znaczney expensy
w swoim rachunku. In quantum zaś nie pokaże
się więcey Expensy in spatio czterech tygodni
wynalezioney, tylko ta Sama która iest recen-
ter w Xiędze wyrażona, to Panowie Urzę-
dnicy oddać tenebuntur Pospólstwu tę re-
sztę którey niestaie ut superius expressum fl 263 gr 12.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 187,
        "pagina": "fol. 93v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja i podpis 11 II 1749",
        "opis_sprawy": "Zakończenie ordynacji z 11 II 1749 r.: surowy nakaz kwartalnych rozliczeń z poborcami i pisarzem pod karą czteroniedzielnego siedzenia w Wieży Zamoyskiej oraz podpis komisarza: F. Dzierżanowski ŁZL m.p.",
        "kwoty_i_podatki": "Kara 4 niedziel wieży w Zamościu za zaniedbanie kwartalnych rachunków",
        "transkrypcja": """Ponieważ z oczywistego niedbalstwa Panów
Urzędników ten Decess pokazał się, że rachun-
ku z Pisarzem y Szafarzami czyli Poborcami
co kwartał według zwyczaiu nie czynili, tylko
prawie oślep wybierali pieniądze y expen-
sowali. Zaczyn na dalszy czas pod Winą
czteroniedzielnego w Wieży Zamoyskiey sie-
dzenia serio zalecam y przykazuię ażeby
po każdych ułożonych y wybranych Sym-
plach, formalny między Sobą uczynili
rachunek. Tęż Perceptę Symplową in natura
wyraziwszy w Regestrach, z niey dopiero
Expensę y retent kto czego nie dodał
miarkowali, a tym sposobem robiąc, ieże-
li expens y retenta zgadzać się nie będą
z ułożoną perceptą, to łatwo docho-
dzić w małej kwocie y przy pamięci
w rachunku erroru.

Co zaś do porządku Miasta y ostrożności
w nim wszelkiey należy, dawnieysze
Punkta Delegackie niech Panowie Urzę-
dnicy czytaią y Sacrosancte obserwuią
serio rekommenduię. Te zaś namienione
własną ręką podpisuię. Anno et die ut supra.
                    F. Dzierżanowski ŁZL
                                       m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 188,
        "pagina": "fol. 94r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Franciszek Kosidło] / [Jan Firzer] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Wolakowa wdowa] / [Jakub Ślusarz] / [Maciej Dryga] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Jan Przecławski] / [Jan Morel] / [Maciej Latosiewicz] / [Antoni Zdybik] / [Latosiewiczowa wdowa] / [Adam Łożoniak] / [Łukasz Krzękowski] / [Wawrzyniec Łożoniak] / [Jan Okoń] / [Wojciech Stachowicz] / [Marcin Kwiatkowski] / [Maciej Bryczek] / [Michał Łożoniak] / [Kazimierz Słomkowski] / [Kazimierz Młynarski] / [Kazimierz Barankiewicz] / [Kazimierz Tokarski] / [Wojciech Wilczek] / [Franciszek Barankiewicz] / [Antoni Połokowicz] / [Antoni Kępa] / [Jan Kępa] / [Puczyńska wdowa] / [Augustyn Piasecki] / [Wojciech Frankiewicz] / [Wdowa Lachoniowa] / [Jędrzej Boguła] / [Tomasz Krasowski] / [Antoni Szubciński] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Wdowa Chmurowiczowa] / [Łukasz Macąb] / [Janowa Jardzykowa] / [Jędrzejowa Keykowa] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Jan Fiałkowicz] / [Józefowa Radziwiłowa] / [Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa] / [Wojciech Grządka] / [Piotr Kilianek] / [Paweł Bieniek] / [Bartłomiej Łapka] / [Matyasz Rymarczyk]",
        "kategoria": "Sympla 1749",
        "opis_sprawy": "Pierwsza strona Sympli ułożonej przy dyspozycji z lutego 1749 r. w układzie dwukolumnowym: Kolumna 1 (Miasto Kraśnik — 30 pozycji, 1mum Latt 10 zł 24 gr) oraz Kolumna 2 (dokończenie Miasta i początek Przedmieścia Piasek — 28 pozycji, 2dum Latt 15 zł 1 gr).",
        "kwoty_i_podatki": "Kolumna 1 (1mum Latt): 10 zł 24 gr; Kolumna 2 (2dum Latt): 15 zł 1 gr",
        "transkrypcja": """Sympla noviter Ułożona przy Teraźnieyszey Dyspozycyi, przez
Nowo Obrany Magistrat iako też y przez Taxatorów przysięgłych na Rożne
                                                 potoczne expensa Mieyskie.
[KOLUMNA 1: Miasto Kraśnik]         Zł | Gr   [KOLUMNA 2: Miasto cd., Piasek]   Zł | Gr
Miasto Kraśnik                                Antoni Połokowicz .................  - |  6
Sła. Szymon Szankiewicz ...........  - | 10   Antoni Kępa .......................  1 | 20
Franciszek Kosidło ................  - |  4   Jan Kępa ..........................  - | 27
Jan Firzer ........................  - |  5   Woyciech Połokowicz ...............  - | 20
Stanisław Zdyb ....................  - | 12   Puczyńska Wdowa ...................  - |  6
Jan Zdyb ..........................  - | 10   Augustyn Piasecki .................  - | 20
Antoni Zanieski ...................  - |  8   Woyciech Frankiewicz Szafarz ......  - |  -
Wolakowa Wdowa ....................  - |  5   Wdowa Lachoniowa ..................  - |  8
Jakub Ślusarz .....................  - | 16   Jędrzey Boguła ....................  - |  8
Maciey Dryga ......................  - | 10   Tomasz Krasowski ..................  - |  8
Piotr Połokowicz ..................  - | 20   Antoni Szubciński .................  - | 16
Antoni Latosiewicz ................  - | 14   Balcer Kacimirski .................  - | 15
Jan Przecławski ...................  - | 12   Kazimierz Pilaszkiewicz ...........  - | 15
Jan Morel .........................  - |  4   Wdowa Chmurowiczowa ...............  - |  3
Maciey Latosiewicz ................  1 |  -   Łukasz Macąb ......................  - |  6
Antoni Zdybik .....................  - | 22   Janowa Jardzykowa .................  - | 18
Latosiewiczowa wdowa ..............  - |  3   Jędrzeiowa Keykowa ................  - | 15
Adam Łożoniak .....................  - |  6   Marcin Morel ......................  - |  6
Łukasz Krzękowski .................  - | 10   Antoni Pilaszkiewicz ..............  - | 10
Wawrzyniec Łożoniak ...............  - | 10   Jan Fiałkowicz ....................  - |  8
Jan Okoń ..........................  - |  4   Józefowa Radziwiłowa ..............  - | 12
Woyciech Stachowicz ...............  - | 10   Przedmieście Piasek
Marcin Kwiatkowski ................  - | 10   Paweł Tkaczyk .....................  - | 15
Maciey Bryczek ....................  - | 20   Stanisław Wolak ...................  1 | 13
Michał Łożoniak ...................  - |  6   Antonikowa ........................  - | 15
Kazimierz Słomkowski Szafarz ......  - |  -   Woyciech Grządka ..................  - |  5
Kazimierz Młynarski ...............  - | 12   Piotr Kilianek ....................  1 |  -
Kazimierz Barankiewicz ............  - | 10   Paweł Bieniek .....................  - | 28
Kazimierz Tokarski ................  - | 18   Bartłomiey Łapka ..................  - | 15
Woyciech Wilczek ..................  - | 27   Matyasz Rymarczyk .................  - | 23
Franciszek Barankiewicz ...........  - |  6
                        1mum Latt .. 10 | 24.                         2dum Latt . 15 |  1.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 189,
        "pagina": "fol. 94v",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Wawrzyniec Jeś] / [Jędrzej Jeś] / [Tomasz Nowak] / [Antoni Pyzik] / [Józef Jardzyk] / [Jędrzej Tokarczyk] / [Maciej Taraszkiewicz] / [Wojciech Tokarczyk] / [Jan Laganka] / [Maciej Łapka] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Ćwieka] / [Mikołaj Nowak] / [Pawłowa Tokarczykowa] / [Wdowa Wiatrkowa] / [Wojciech Drąg] / [Jakub Młynarz] / [Łukasz Pełka] / [Antoni Tokarczyk] / [Piotr Tokarczyk] / [Kazimierzowa Tokarczykowa] / [Błażej Rępniak] / [Marcin Jajczyk] / [Jędrzej Jajczyk] / [Jan Garczyński] / [Jakub Pyzik] / [Wojciech Troyczak] / [Józef Troyczak] / [Jan Czelej] / [Decykowa wdowa] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Adamowa Tokarczykowa] / [Marcin Madejczyk] / [Wawrzyniec Starobrat] / [Tomasz Rachoń] / [Kazimierz Ćwieka] / [Szymon Marzec] / [Rodzenkowa wdowa] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Augustyn Piotrowczyk] / [Maciej Piotrowczyk] / [Jan Politanski] / [Sebastyan Kozak] / [Jędrzej Rymarczyk] / [Marcin Rymarczyk] / [Szymon Kołtonek] / [Józef Laska] / [Bartłomiej Rzadkowski] / [Jędrzej Rzadkowski] / [Józef Olichowski] / [Kazimierzowa Łysakowa] / [Dubajowa wdowa] / [Sebastyan Dubajczyk] / [Grzączyna wdowa] / [Grzegorz Grządka] / [Grzegorz Kowal] / [Sebastyan Piorkowski] / [Paweł Biegaj] / [Stanisław Wójcik]",
        "kategoria": "Sympla 1749",
        "opis_sprawy": "Druga strona Sympli z lutego 1749 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Przedmieścia Piasek — 31 pozycji, 3tium Latt 19 zł 23 gr) oraz Kolumna 2 (Przedmieście Zarzecze — 32 pozycje, 4to Latt 19 zł 6 gr).",
        "kwoty_i_podatki": "Kolumna 1 (3tium Latt): 19 zł 23 gr; Kolumna 2 (4to Latt): 19 zł 6 gr",
        "transkrypcja": """[KOLUMNA 1: Piasek cd.]           Zł | Gr   [KOLUMNA 2: Zarzecze]              Zł | Gr
Wawrzyniec Jeś ...................  1 |  3   ZARZECZE
Jędrzey Jeś ......................  - | 15   Decykowa wdowa ....................  - |  5
Tomasz Nowak .....................  - |  9   Grzegorz Jardzyk ..................  - | 20
Antoni Pyzik .....................  - |  5   Jan Wiatrek .......................  - | 18
Józef Jardzyk ....................  - | 15   Adamowa Tokarczykowa ..............  - | 10
Jędrzey Tokarczyk ................  - | 20   Marcin Madeyczyk ..................  - | 10
Maciey Taraszkiewicz .............  - |  9   Wawrzyniec Starobrat ..............  - | 15
Woyciech Tokarczyk ...............  1 |  6   Tomasz Rachoń pogorzelec ..........  - | 15
Jan Laganka ......................  - | 18   Kazimierz Ćwieka ..................  - | 15
Maciey Łapka Wóyt ................  - |  -   Szymon Marzec z matką .............  - | 24
Marcin Zdyb ......................  1 |  8   Rodzenkowa Wdowa ..................  - | 15
Jan Jayczyk ......................  - | 29   Stanisław Kilianek ................  - | 15
Maciey Czeley ....................  - | 18   Piotr Rodzenek ....................  - | 28
Woyciech Ćwieka ..................  - | 14   Augustyn Piotrowczyk ..............  1 | 12
Mikołay Nowak ....................  1 |  8   Maciey Piotrowczyk ................  - | 28
Pawłowa Tokarczykowa .............  - | 15   Jan Politanski ....................  - | 23
Wdowa Wiatrkowa ..................  - | 15   Sebastyan Kozak ...................  - | 18
Woyciech Drąg ....................  - | 18   Jędrzey Rymarczyk .................  - | 19
Jakub Młynarz ....................  - | 22   Marcin Rymarczyk ..................  - | 14
Łukasz Pełka .....................  - | 10   Szymon Kołtonek ...................  - | 23
Antoni Tokarczyk .................  - | 28   Józef Laska .......................  - | 18
Piotr Tokarczyk ..................  - | 10   Bartłomiey Rzadkowski Wóyt ........  - |  -
Kazimierzowa Tokarczykowa ........  - | 20   Jędrzey Rzadkowski ................  - | 28
Błażey Rępniak ...................  - |  9   Józef Olichowski ..................  - | 15
Marcin Jayczyk ...................  - | 18   Kazimierzowa Łysakowa .............  - | 15
Jędrzey Jayczyk ..................  - | 10   Dubajowa Wdowa ....................  - | 20
Jan Garczyński ...................  - | 18   Sebastyan Dubayczyk ...............  - |  5
Jakub Pyzik ......................  - | 15   Grzączyna Wdowa ...................  - | 12
Woyciech Troyczak ................  - |  9   Grzegorz Grządka ..................  - | 10
Józef Troyczak ...................  - | 24   Grzegorz Kowal ....................  - | 14
Jan Czeley .......................  1 | 25   Sebastyan Piorkowski ..............  - | 20
                                             Paweł Biegay ......................  1 |  8
                                             Stanisław Wóycik ..................  - | 18
                       3tium Latt . 19 | 23.                         4to Latt . 19 |  6.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 190,
        "pagina": "fol. 95r",
        "data_rok": "1749",
        "osoby_i_podmioty": "[Krzysztof Czelej] / [Józef Jardzyk] / [Wojciech Koza] / [Wojciech Kępa] / [Marcin Koza] / [Jan Orzuss] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Wojciech Michot] / [Tomasz Kępa] / [Tomasz Młynarczyk] / [Jakub Rzadkowski] / [Krzysztof Grzymek] / [Antoni Troyczak] / [Grzymkowa wdowa] / [Maciej Strażniczek] / [Antoni Tokarczyk] / [Jan Szubattowski] / [Krzysztof Rupak] / [Wdowa Kusakowa] / [Antoni Wilczek] / [Jakub Latosiewicz] / [Józef Gąska] / [Bartłomiej Zdyb] / [Jan Ćwieka] / [Maciej Wilczek] / [Wojciech Wardęga] / [Jakub Zimniak] / [Błażej Furman] / [Mikołaj Kawka] / [Wdowa Świetlińska] / [Wojciech Bus] / [Marcin Ćwieka] / [Józef Koza] / [Szymon Rzeszowski] / [Wojciech Zakoński] / [Wdowa Bogucina] / [Wawrzyniec Jardzyk] / [Jan Krzywiński] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1749",
        "opis_sprawy": "Zakończenie Sympli z lutego 1749 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Zarzecza i początek Gór i Podlesia — 19 pozycji, 5to Latt 13 zł 6 gr) oraz Kolumna 2 (dokończenie Gór i Podlesia — 20 pozycji, 6to Latt 11 zł 23 gr) wraz z sumą łączną: 89 zł 23 gr (słownie: Ośmdziesiąt Dziewięć złotych y groszy Dwadzieścia trzy), podpis Dzierżanowski.",
        "kwoty_i_podatki": "Kolumna 1 (5to Latt): 13 zł 6 gr; Kolumna 2 (6to Latt): 11 zł 23 gr; Suma łączna Sympli 1749 r.: 89 zł 23 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry]     Zł | Gr   [KOLUMNA 2: Góry y Podlesie cd.]  Zł | Gr
Krzysztof Czeley .................  - | 13   Wdowa Kusakowa ..................  - | 10
Józef Jardzyk ....................  - | 28   Antoni Wilczek ....................  1 |  3
Woyciech Koza ....................  - | 18   Jakub Latosiewicz .................  - | 15
Woyciech Kępa ....................  - | 10   Józef Gąska .......................  1 |  -
Marcin Koza ......................  - | 18   Bartłomiey Zdyb ...................  - |  8
Jan Orzuss .......................  - | 18   Jan Ćwieka ........................  1 | 18
Maciey Młynarczyk ................  - | 18   Maciey Wilczek ....................  - | 25
Stanisław Piotrowczyk ............  - | 18   Woyciech Wardęga ..................  - |  8
GÓRY Y PODLESIE                              Jakub Zimniak .....................  - | 10
Woyciech Michot ..................  - | 18   Błażey Furman .....................  - | 20
Tomasz Kępa ......................  1 | 18   Mikołay Kawka .....................  - | 15
Tomasz Młynarczyk Wóyt ...........  - |  -   Wdowa Świetlińska .................  - |  6
Jakub Rzadkowski .................  - | 20   Woyciech Bus ......................  1 |  3
Krzysztof Grzymek ................  1 |  2   Marcin Ćwieka .....................  - | 25
Antoni Troyczak ..................  1 | 10   Józef Koza ........................  - |  6
Grzymkowa Wdowa ..................  - | 20   Szymon Rzeszowski .................  - |  8
Maciey Strażniczek ...............  - | 23   Woyciech Zakoński .................  - | 20
Antoni Tokarczyk .................  - | 28   Wdowa Bogucina ....................  - |  6
Jan Szubattowski .................  - | 16   Wawrzyniec Jardzyk ................  - | 15
Krzysztof Rupak ..................  - | 10   Jan Krzywiński ....................  - | 12
                       5to Latt .  13 |  6.                         6to Latt . 11 | 23.

Całey Sympli wynosi Ośmdziesiąt Dziewięć
złotych y groszy Dwadzieścia trzy którą
podpisuię D. et S. ut supra.
                    Dzierżanowski.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 191,
        "pagina": "fol. 96r",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja elekcyjna 26 IX 1750",
        "opis_sprawy": "Prolog aktu komisji elekcyjno-rachunkowej z 26 września 1750 r. (po opuszczonej przez mikrofilm pustej karcie fol. 95v): uzasadnienie przesunięcia elekcji ważnymi przeszkodami i przystąpienie do rozliczenia percept oraz expens.",
        "kwoty_i_podatki": "Brak (prolog aktu z 26 IX 1750 r.)",
        "transkrypcja": """Działo się w Kraśniku dnia dwu-
dziestego szóstego Miesiąca Września
Roku Pańskiego Tysiącznego Siedm-
setnego Pięćdziesiątego.

Lubo na fundamencie Praw y Przywileiów
od Jaśnie Wielmożnych Antecessorów Dziedzi-
ców nadanych punktualna co rok nowego Ma-
gistratu powinna być Elekcya; ale kiedy ma-
iores legalitates czyli też trudne interessa zie-
chać in tempore nie pozwalaią, przeto nietylko
zwyczay ale y prawo na czas musi być prze-
stąpione. Gdy zaś hoc temporis interstitio spo-
sobność upatrzywszy ex munere Officij mei zie-
chałem, naypierwey do rachunków wszelkich
percept y expens iako się niżey specyfikuią w
Imię Pańskie przystąpiłem.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 192,
        "pagina": "fol. 96v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Antoni Petrykowski] / [Mikołaj Biegaj] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Rachunki skarbowe 1749–1750",
        "opis_sprawy": "Percepta za okres od 11 II 1749 r. do 26 IX 1750 r. (Summa Percepty ogółem 3669 zł 19 gr): 14 sympel po 89 zł 23 gr (za rezydencji Antoniego Petrykowskiego 6 i 2 symple, Mikołaja Biegaja 6 sympel), rzeźnicy (24 zł), prowent ratuszny za półtora roku (90 zł), dawniejsze retenta (111 zł 12 gr), 4 raty pogłównego chrześcijańskiego (1749–1750) oraz 4 raty pogłównego od Synagogi Kraśnickiej (po 255 zł 17 gr = 1022 zł 8 gr).",
        "kwoty_i_podatki": "Symple: 538.18 + 538.18 + 174; Rzeźnicy, Ratusz, Retenta: 24 + 90 + 111.12; Pogłówne chrześcian: 296.7 + 284.22 + 295.9 + 294.15; Pogłówne Synagogi (4 raty): 1022 zł 8 gr; Summa Percepty ogółem: 3669 zł 19 gr",
        "transkrypcja": """Rachunek wszelkich Percept y Expens Zaczynaiący
się a d. 11 February Anni 1749 ad d. 26 7bris Anni 1750 Stawaiący

                                                Złote | Grosze
Za Rezydencyi Sławetnego Antoniego Petrykow-
  skiego stanęła Uchwała na Sympel sześć, Sym-
  pla iedna wynosi fl 89 gr 23 efficit summy fl . 538 | 18
Za Rezydencyi Sławetnego Mikołaia Biegaia
  stanęła Uchwała na Sympel sześć, sympla
  wynosi fl 89 gr 23 efficit summy fl ............ 538 | 18
Za Rezydencyi Sławetnego Antoniego Petrykow-
  skiego stanęła Uchwała na sympel Dwie, sym-
  pla na fl 89 gr 23 efficit summy fl ............ 174 |  -
Od Rzeźników należało z Jatek ..................  24 |  -
Prowentu Ratusznego za półtora Roku należało ....  90 |  -
Z dawnieyszych Retentów wybrali na expens fl .... 111 | 12

Na Ratę marcową Ani 1749 patuit z Uchwał ....... 296 |  7
Na Ratę 7brową Ani 1749 patuit z Uchwał ........ 284 | 22
Na Ratę marcową Ani 1750 patuit z Uchwał ....... 295 |  9
Na Ratę 7brową Ani 1750 patuit z Uchwał ........ 294 | 15
Accepit na Pogłówne od Synagogi Kraśnickiey
  na Rat cztery po fl 255 gr 17 na każdą efficit 1022 |  8

                    Summa Percepty ogółem fl .... 3669 | 19.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 193,
        "pagina": "fol. 97r",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Pisarz Trybunału Zamojskiego] / [Pisarz Skarbowy] / [Deputat na Trybunał] / [Sługa Miejski]",
        "kategoria": "Rachunki skarbowe 1749–1750",
        "opis_sprawy": "Pierwsza karta Expensy za okres 1749–1750 (Latt 3399 zł 13 gr): pogłówne od Chrześcian z Żydami za 4 raty po 511 zł 4 gr (2045 zł 9 gr 6 szel.), puszkarze do Fortecy Zamojskiej za 7 rat (210 zł), pisarz trybunalski (13 zł 20 gr), granatierzy za 3 miesiące (97 zł), solowe za 1749–1750 (120 zł), parkanowe za 1749 (200 zł), kontrybucja do dworu do klucza i gumna (129 zł), deputat na Trybunał (92 zł), nowe księgi w Lublinie i naprawa innych (24 zł 4 gr).",
        "kwoty_i_podatki": "Latt Expensy: 3399 zł 13 gr",
        "transkrypcja": """Expensa Pieniędzy                           Złote | Grosze | Sz.
Pogłownego od Chrześcian z Żydami wypłacono
  według Kwitów Deputackich za Rat cztery
  po fl 511 gr 4 ............................ 2045 |  9 | 6
Exekucyi o toż Pogłówne fl ...................    8 | 23 | -
Puszkarzom do Fortecy Zamoyskiey wypłacono
  według Kwitów JP Karwa. za Rat siedm .......  210 |  - | -
Exekucyi o toż Puszkarskie fl ................    6 | 11 | -
Pisarzowi Trybunalskiemu solarium pro A. 1749 .  13 | 20 | -
Granatyerom Lenungu za trzy miesiące zima
  ani 1749 et Janua. Febr. Mart. et Apr. 1750 .  97 |  - | -
Exekucyi o toż Granatyerskie fl ..............    4 | 20 | -
Solowego pro 1749 et 1750 wypłacono fl .......  120 |  - | -
Parkanowego pro 1749 wypłacono fl ............  200 |  - | -
Za Fury solne, żelazne y rożne w potrzebie m. .   74 | 13 | -
Kursorom w potrzebie mieysk. y Kozakom z Uni.    34 | 10 | -
Sługom mieyskim na rożne potrzeby y solaria ..   66 | 24 | -
P. Pisarzowi Skarbowemu przy Rewizyi Pól fl ...   48 | 16 | 2
Deputatowi na Trybunał Zamoyski na kad. fl ...   92 |  - | -
PP. Deputatom przy Pogłównym pro honorario ....   66 |  - | -
Na Honoraria rożne tak Do dworu pod bytność JP
  Panton [?] iako też y do Klasztoru y Gminy .  129 |  - | -
Na drogę iadąc z pogłównym fl ................   10 | 12 | -
Przy Zdawaniu Rezydencyi Pospólstwu trunku ...    8 | 17 | -
Żołnierzom przechodzącym konnym na wikt fl ...   23 | 17 | -
Przewodnikom dla Żołnierzy za drogę fl .......   10 |  6 | -
Na mszą y organiście przy ustawie Elekc. fl ..    3 |  - | -
Exekucyi o solne, Parkanowe, Gumnie y w inny.
  potrzebach mieyskich wydana fl .............   39 |  6 | -
Od Reparacyi więzienia y maystrowi fl .........    5 | 19 | -
Za ćwieki na potrzebę mieyską fl .............    4 | 17 | -
Szafarzom na potrzeby rożne fl ...............   10 | 18 | -
PP. Burmistrzom roczne honorarium fl .........    8 |  - | -
Za Xięgi nowe w Lublinie y od Reparacyi innych   24 |  4 | -
                                      Latt ... 3399 | 13 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 194,
        "pagina": "fol. 97v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Żydówka Czarna] / [Berko Abrahamowicz] / [Szmulowa Żydówka] / [Eliaszowa Żydówka]",
        "kategoria": "Rachunki skarbowe 1749–1750",
        "opis_sprawy": "Zakończenie Expensy za okres 1749–1750: pogrzeb ubogich zmarłych w bramie (7 zł 23 gr), przepisanie Prawa w Zamościu (4 zł), spłaty dawnych długów (Żydówce Czarney 3 zł 29 gr, Berkowi 25 zł 20 gr, Szmulowey 4 zł 26 gr, Eliaszowey Żydówce 25 zł 1 gr) oraz retenta u ludzi (179 zł 11 gr) — Summa Expensy z Remanentem 3664 zł 22 gr, Decedit 4 zł 27 gr -> Summa Generalis 3669 zł 19 gr.",
        "kwoty_i_podatki": "Transport: 3399 zł 13 gr; Retenta u ludzi: 179 zł 11 gr; Summa Expensy z Remanentem: 3664 zł 22 gr; Decedit: 4 zł 27 gr; Summa Generalis: 3669 zł 19 gr",
        "transkrypcja": """Continuat. Expensa                              Złote | Grosze
                            Transport Lat. fl .. 3399 | 13
Od Pochowania ubogich co w bramie poumierali .    7 | 23
Od przepisywania Prawa w Zamościu fl ...........    4 |  -
Kozłarzom od koszenia łąki na potrzebę mieysk. .    6 | 12
Za papier na potrzebę mieyską fl ...............    3 | 24
Na proch na Boże Ciało fl ......................    7 |  5
Za smołę na potrzebę mieyską fl ................    8 | 20
Hyclom przechodzącym y dla chydożenia miasta fl .    5 | 20
Długu dawnego Żydówce czarney oddano fl ........    3 | 29
Berkowi także dawnego długu fl .................   25 | 20
Szmulowey także dawnego długu fl ...............    4 | 26
Eliaszowey Żydówce także dawnego fl ............   25 |  1
Na Retentach u ludzi do wybrania fl ............  179 | 11

               Summa Expensy z Remanentem fl ... 3664 | 22
               Decedit ad Complementum Percepty .   4 | 27

       Summa Generalis expensy z Rema. y Dece. fl 3669 | 19.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 195,
        "pagina": "fol. 98r",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Wojciech Frankiewicz] / [Kazimierz Słomkowski] / [Tomek Młynarczyk] / [Piotr Kilianek] / [Grzegorz Jardzyk]",
        "kategoria": "Retenta symplów i pogłównego 1750",
        "opis_sprawy": "Szczegółowy wykaz retentów symplów i pogłównego z lat 1749–1750 na łączną sumę 179 zł 11 gr, rozpisany na poborców: Wojciecha Frankiewicza z Kazimierzem Słomkowskim, Tomka Młynarczyka, Piotra Kilianka i Grzegorza Jardzyka.",
        "kwoty_i_podatki": "Suma retentów symplów i pogłównego 1749–1750: 179 zł 11 gr",
        "transkrypcja": """Wybory | Retenta Symplów                                  Złote | Gr
Poborcy na sympel 6 zostali według Regestrów Pisarskich Anni 1749:
  Woyciech Frankiewicz z Kazimierzem Słomkowskim ............ 11 |  2
  Tomek Młynarczyk został ...................................  - |  -
  Piotr Kilianek ............................................  8 |  1
  Grzegorz Jardzyk .......................................... 10 | 24
Poborcy na sympel 6 zostali według Regestrów Pisarskich Ani 1750:
  Woyciech Frankiewicz z Kazi. Słomkowskim ..................  4 |  -
  Tomek Młynarczyk .......................................... 14 | 26
  Piotr Kilianek Został ..................................... 13 | 10
  Grzegorz Jardzyk ..........................................  7 |  3
Poborcy na sympel Dwie zostali według Regestrów Pisarskich An. 1750:
  Woyciech Frankiewicz z Kazi. Słomkowskim ..................  9 | 17
  Tomek Młynarczyk .......................................... 22 | 25
  Piotr Kilianek Został ..................................... 22 | 29
  Grzegorz Jardzyk .......................................... 13 | 25

Wybory | Retenta Pogłownego
Poborcy na Ratę Marcową zostali według Reg. Anni 1749:
  Woyciech Frankiewicz z Kazi. Słomkowskim ..................  - | 20
  Tomek Młynarczyk ..........................................  5 | 20
  Piotr Kilianek ............................................  - |  -
  Grzegorz Jardzyk ..........................................  - | 25
Poborcy na Ratę 7bro. zostali według Reg. A. 1749:
  Woyciech Frankiewicz z Kazi. Słomkowskim ..................  - | 20
  Tomek Młynarczyk ..........................................  - | 29
  Piotr Kilianek ............................................  - | 12
  Grzegorz Jardzyk ..........................................  3 |  6
Poborcy na Ratę Marcową zostali według Reg. A. 1750:
  Woyciech Frankiewicz z Słomkowskim ........................  2 |  6
  Tomek Młynarczyk ..........................................  2 | 24
  Piotr Kilianek ............................................  3 |  2
  Grzegorz Jardzyk ..........................................  5 |  3
Poborcy na Ratę 7bro. zostali według Reg. A. 1750:
  Woyciech Frankiewicz z Kazimierzem Słomkowskim ............  6 | 29
  Tomek Młynarczyk ..........................................  1 | 16
  Piotr Kilianek ............................................  6 |  7
  Grzegorz Jardzyk ..........................................  - |  2
                                                     Suma .. 179 | 11.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 196,
        "pagina": "fol. 98v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Szymon Marszałkowski] / [Grzegorz Pilaszkiewicz] / [Mikołaj Biegaj] / [Antoni Tokarczyk] / [Franciszek Połokowicz] / [Antoni Janicki] / [Magistrat Kraśnicki]",
        "kategoria": "Elekcja Magistratu 26 IX 1750",
        "opis_sprawy": "Elekcja Nowego Magistratu z 26 września 1750 r. po Mszy św. de Spiritu Sancto w kościele farnym: wójt Szymon Szankiewicz, radzieccy Szymon Marszałkowski, Grzegorz Pilaszkiewicz, Mikołaj Biegaj, Antoni Tokarczyk, deputat na Trybunał Franciszek Połokowicz, a do pełnienia funkcji pisarza ('in defectu w mieście zgodnego do tey funkcyi Człowieka') obligowano Szlachetnie Urodzonego Antoniego Janickiego.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """Po Expedyowanych Rachunkach ogłosić rozkazałem przez Bęben
Mieszczanom y Przedmieszczanom aby się wszyscy na Zwyczayne
zeszli mieysce gdzie skonwokowani poszedłszy do Kościoła Farne-
go y tam de Spiritu Sancto wysłuchawszy Wotywy, do nowego
obrania Magistratu przystąpili, gdzie per vota wszystkich Ci
są na Urzędy zgodnie nemine contradicente postanowieni:
  a naprzód na Urząd Wóytowski:
    Sławetny Szymon Szankiewicz.
  Na Urząd Radziecki:
    Sławetny Szymon Marszałkowski
    Sławetny Grzegorz Pilaszkiewicz
    Sławetny Mikołay Biegay
    Sławetny Antoni Tokarczyk.
  Deputat na Trybunał:
    Sławetny Franciszek Połokowicz.
  Na pisarstwo in defectu w mieście zgodnego do tey funkcyi
    Człowieka obligowany Szlachetnie Urodzony Antoni Janicki.
  Na Szafarstwo: Sławetny [puste miejsce]

Którzy solito praxi flexis genibus przed Ukrzyżowanym Panem Jezusem
przysięgę według roty w Saxonie wyrażoney na urzędy swoie
wykonali, a Deputat z swoią przysięgą na przyszłą Trybunału
Kadencyą remittitur, któremu to nowo obranemu Magistratowi
powinszowawszy honoru, życzę aby przy dobrym Zdrowiu
y pokoju szczęśliwe swoie przepędzili sukcessa. A iako przy
każdey Elekcyi niektóre punkta co należy do dobrego rządu
przypisuią się, stare zaś przypominać lubo y przy teraźniey-
szey nie zaniedbywaiąc dawnych Zwyczaiów cokolwiek namienię.

A naprzód Sławetnemu P. Wóytowi teraźnieyszemu serio re-
kommenduię, ażeby zawsze miał Boga w sercu, przysięgę w
Pamięci, a śmierć przed oczyma każdego prawie momentu,
osobliwie podczas sądzenia spraw, żeby ani darem, ani przy-
iaźnią, sumienia swego nie uwodził, ale sprawiedliwie nay-
większego Przyiaciela, lub nieprzyiaciela sądził. Toż samo
zalecam Sławetnym Panom Burmistrzom oraz aby iako nay-
lepszy w mieście trzymali porządek, według punktów przy
dawnieyszych Elekcyach a osobliwie w Roku 1733, 1737, 1738,
1744 wyrażonych, serio pod rygorem na wieczne czasy Utraty
honorów et incapacitatis przykazuię. Ten zaś punkt naybardziey...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 197,
        "pagina": "fol. 99r",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Żydzi Kraśniccy]",
        "kategoria": "Ordynacja komisarska 26 IX 1750",
        "opis_sprawy": "Ordynacja z 26 IX 1750 r.: nakaz posiadania kadzi z wodą, osęka i drabiny przy każdym domu (z groźbą pozwów do sądów marszałkowskich zamojskich), zakaz chodzenia z głowniami i fajkami po mieście podczas jarmarków (groźba wybicia i turmy jak dla hultajów), kara 50 postronków na środku rynku dla winiarzy warzących kocioł w winnicy żydowskiej w niedziele i święta oraz obowiązek cechów dostarczania światła w kościele na Wielką Mszę.",
        "kwoty_i_podatki": "Kary: 50 postronków na środku rynku za pracę w winnicy w święta; więzienie w turmie za fajki na jarmarkach",
        "transkrypcja": """...nowo in memoriam aby przy każdym Domie była kadź wodą na-
lana, osęka dobra y Drabina, wszak recentissime Bóg Wszechmo-
gący przypadku ogniowego ledwo niedopuścił na Miasto y Przedmieścia,
gdy iuż płaty wielkie z ogniem przed Domy padały, a przecie
takie przeklęte Niedbalstwo Żydów y Chrześcian że na tak wielkie
pokilkarazy klęski swoie nie pamiętaią y dla straty kilku-
nastu złotych, większey zguby bo całey fortuny nieuprzedza-
ią, więc o ten porządek ustawicznie na nich przynaglać, a ieżeli
dbać nie będą manifestować się y pozwy wydać do sądów Mar-
szałkowskich Zamoyskich.

Maią także przestrzegać aby biorąc gdzieindziey ogień z głowniami
nie chodzili, w Stodołach Winiarniach trzaskami nie świecili, w
Domach Gościnnych na górę ze świecą po siano nie chodzili,
bo ztąd nayprętsze trafia się nieszczęście. Kto chce światła zażyć,
niechże w latarni trzyma ogień y z nią zawsze chodzi.
Podczas Jarmarków y każdego targu kazać wywołać ażeby
z faykami po mieście kurząc lulkę chodzić nie ważył się,
y ten co wołać będzie niechay to przyda że kto nie będzie posłu-
szny faykę z lybuchem straci y do Turmy wsadzony będzie,
bo słuszny człowiek y podciwy nie zażyie tey lekkości, tylko
hultay albo pijak, dlatego też iako hultaja traktować po-
trzeba.

W Niedziele y Apostolskie Święta któryby Winiarz wa-
żył się Kocioł w Winnicy Żydowskiey nałożyć, nie inszą
naznaczam karę dla niego, tylko żeby zaraz na środku
rynku pięćdziesiąt postronków otrzymał, bo za nieposzano-
wanie Świąt Uroczystych, a naypryncypalniey /: Według
Boskiego przykazania dnia siedmego w tydzień :/ Niedzie-
li różne Bóg przypuszcza kary na ludzi, a nayprędzey ogień.

Cechy wszystkie aby według praw swoich obserwowały artykuły
osobliwie co należy do chwały Pana Boga światła w Kościele żałować
nie powinni y z nim przystoynie podczas Wielki Mszy Świę-
tey klęczyć aż do ostatniego Dzwonienia zacząwszy od Sanctus
ma przestrzegać Magistrat y o to ich upominać.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 198,
        "pagina": "fol. 99v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Antoni Janicki] / [Walenty Jorgiel] / [Szymon Szankiewicz] / [Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja i nota o cenie żyta 1750",
        "opis_sprawy": "Zakończenie ordynacji z 26 IX 1750 r.: rozgraniczenie obowiązków burmistrzów i wójta, pensja kwartalna po 10 zł dla zastępcy pisarza Antoniego Janickiego (wobec 80 zł dla pisarza przysięgłego), nakaz ściągnięcia 179 zł 11 gr retentów, oczyszczenie majstra stolarskiego Walentego Jorgiela z zarzutów Szymona Szankiewicza pod karą 30 grzywien, podpis Dzierżanowskiego oraz notatka cenowa z 20 IX 1750 r.: 'na targu było korzec Żyta po półpięta złotego'.",
        "kwoty_i_podatki": "Pensja A. Janickiego: 10 zł/kwartał; Retenta do wybrania: 179 zł 11 gr; Wina za zniesławienie W. Jorgiela: 30 grzywien; Cena żyta: 4,5 zł/korzec",
        "transkrypcja": """Pan Wóyt do porządku Miasta ynteresować się nie powinien
tylko PP. Burmistrze według Prawa Magdeburskiego na wet
wszelkie requiryią, skarbowe nikt inszy expedyować ma
tylko PP. Burmistrze a osobliwie kto ma Rezydencyą temu o
wszelkich Interessach wiedzieć należy, a spólni PP. Burmistrze
z Panem Wóytem aby sprawiedliwość nieupadała composito ju-
dicio zgadzać się maią, y na sprawy zasiadać.

In defectu Pisarza przysięgłego ponieważ tym czasem P. Janickiego
zażywać będą, do pisania, deklaruie mu y punktualnie z skarbowych
pieniędzy wydawać zawsze o kwartał po Złotych Dziesięć, a gdy się
trafi zgodny y zalecony Pisarz to według dawnych Zwyczaiów y
ustaw powinien mieć naznaczonego Salarii fl Ośmdziesiąt.

Ponieważ Exaktorowie pokazali rzetelnych retentów u ludzi Sto
Siedmdziesiąt Dziewięć złotych groszy iedynaście, więc te naypierwey
y iako nayprędzey kazać wybierać ażeby przed ułożonemi na
przyszłe expensa mieyskie symplami Retentowemi wybranemi
pieniędzmi dług świeżo zaciągniony niezawodnie był oddany.
Ktoby zaś był sprzeczny w oddaniu retentów a miał sposób do sa-
tysfakcyi takiego nietylko zagrabić kazać, ale gdy w tygodniu
zostawiony fant nie wykupi Samego do więzienia wsadzić y trzymać póki nie wy-
płaci, bo dla uporczywych nie powinni zgodni sąsiedzi szkody
ponosić.

Sławetny Walenty Jorgiel Przedmieszczanin y Mayster kunsztu
sztolarskiego w zadanych słownych obiekcyach przez Zacnie
Sławetnego Pana Szymona Szankiewicza Wóyta Teraźnieyszego
nienaruszonym w dalsze czasy na sławie y honorze zostawać
powinien, y w Cechu aby mu nikt zarzucać naymnieyszey
słowem pod winą trzydziestu grzywien nie ważył się.

                            Dzierżanowski.

Dnia dwudziestego września
na targu było korzec Żyta po
półpięta złotego, co dla pamięci
wyrażam y podpisuię
                    D m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 199,
        "pagina": "fol. 100r",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Franciszek Kosidło] / [Jan Firzer] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Wdowa Wolakowa] / [Jakub Ślusarz] / [Maciej Dryga] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Jan Przecławski] / [Jan Morel] / [Maciej Latosiewicz] / [Wdowa Latosiewiczowa] / [Adam Łożoniak] / [Łukasz Krzękowski] / [Wawrzyniec Łożoniak] / [Jan Okoń] / [Wojciech Stachowicz] / [Marcin Kwiatkowski] / [Maciej Bryczek] / [Michał Łożoniak] / [Kazimierz Słomkowski] / [Kazimierz Młynarski] / [Kazimierz Tokarski] / [Wojciech Wilk] / [Franciszek Barankiewicz] / [Antoni Połokowicz] / [Antoni Kępa] / [Jan Kępa] / [Wojciech Połokowicz] / [Adam Zayda] / [Puczyńska wdowa] / [Augustyn Piasecki] / [Wojciech Frankiewicz] / [Wdowa Lachoniowa] / [Jędrzej Boguła] / [Tomek Krasowski] / [Antoni Szubciński] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Wdowa Chmurowiczowa] / [Łukasz Macąb] / [Franciszek Panczyk] / [Andrzej Połokowicz] / [Janowa Jardzykowa] / [Jędrzejowa Keykowa] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Jan Fiałkowicz] / [Józefowa Radziwiłowa] / [Maciej Walczyński] / [Wdowa Sadowska] / [Franciszek Połokowicz] / [Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa] / [Wojciech Grządka] / [Piotr Kilianek] / [Paweł Bieniek] / [Bartłomiej Łapka] / [Matyasz Rymarczyk]",
        "kategoria": "Sympla 1750",
        "opis_sprawy": "Pierwsza strona Sympli z września 1750 r. w układzie dwukolumnowym: Kolumna 1 (Miasto Kraśnik — 32 pozycje, 12 zł 25 gr) oraz Kolumna 2 (dokończenie Miasta i początek Przedmieścia Piasek — 30 pozycji, 13 zł 25 gr).",
        "kwoty_i_podatki": "Kolumna 1: 12 zł 25 gr; Kolumna 2: 13 zł 25 gr",
        "transkrypcja": """Sympla noviter ułożona przy teraźnieyszey Dyspozycyi
przez nowo obrany Magistrat iako też y przysięgłych Taxa-
torów na rożne potrzeby Mieyskie ut infra.
[KOLUMNA 1: Miasto Kraśnik]         Zł | Gr   [KOLUMNA 2: Miasto cd., Piasek]   Zł | Gr
Miasto Kraśnik                                Adam Zayda ........................  - | 15
Franciszek Kosidło ................  - |  4   Puczyńska Wdowa ...................  - |  6
Jan Firzer ........................  - |  5   Augustyn Piasecki .................  - | 15
Stanisław Zdyb ....................  - | 12   Woyciech Frankiewicz Szafarz ......  - |  -
Jan Zdyb ..........................  - | 10   Wdowa Lachoniowa ..................  - |  8
Antoni Zanieski ...................  - |  8   Jędrzey Boguła ....................  - |  8
Wdowa Wolakowa ....................  - |  5   Tomek Krasowski ...................  - |  8
Jakub Ślusarz .....................  - | 12   Antoni Szubciński .................  - | 16
Maciey Dryga ......................  - | 15   Balcer Kacimirski .................  - | 15
Piotr Połokowicz ..................  - | 20   Kazimierz Pilaszkiewicz ...........  - | 15
Antoni Latosiewicz ................  - | 14   Wdowa Chmurowiczowa ...............  - |  3
Jan Przecławski ...................  - | 15   Łukasz Macąb ......................  - |  6
Jan Morel .........................  - |  4   Franciszek Panczyk ................  - |  3
Maciey Latosiewicz ................  1 |  -   Andrzey Połokowicz ................  - |  3
Wdowa Latosiewiczowa ..............  - |  3   Janowa Jardzykowa .................  - | 18
Adam Łożoniak .....................  - |  6   Jędrzeiowa Keykowa ................  - | 15
Łukasz Krzękowski .................  - | 10   Marcin Morel ......................  - |  6
Wawrzyniec Łożoniak ...............  - | 10   Antoni Pilaszkiewicz ..............  - |  8
Jan Okoń ..........................  - |  4   Jan Fiałkowicz ....................  - |  8
Woyciech Stachowicz ...............  - | 10   Józefowa Radziwiłowa ..............  - |  6
Marcin Kwiatkowski ................  - | 10   Maciey Walczyński .................  - |  6
Maciey Bryczek ....................  - | 10   Wdowa Sadowska ....................  1 |  5
Michał Łożoniak ...................  - |  6   Sła. Franciszek Połokowicz ........  - | 20
Kazimierz Słomkowski ..............  1 | 10   Przedmieście Piasek
Kazimierz Młynarski ...............  - | 10   Paweł Tkaczyk .....................  - | 15
Kazimierz Tokarski Szafarz ........  - |  -   Stanisław Wolak ...................  1 |  3
Woyciech Wilk .....................  - | 17   Antonikowa ........................  - | 15
Franciszek Barankiewicz ...........  - |  6   Woyciech Grządka ..................  - |  5
Antoni Połokowicz .................  - |  6   Piotr Kilianek ....................  1 |  8
Antoni Kępa .......................  1 | 20   Paweł Bieniek .....................  - | 28
Jan Kępa ..........................  - | 29   Bartłomiey Łapka ..................  - | 15
Woyciech Połokowicz ...............  - | 26   Matyasz Rymarczyk .................  - | 23
                                fl  12 | 25.                               fl  13 | 25.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 200,
        "pagina": "fol. 100v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Andrzej Biedroński] / [Jędrzej Jeś] / [Tomek Nowak] / [Antoni Pyzik] / [Józef Jardzyk] / [Jędrzej Tokarczyk] / [Maciej Barankiewicz] / [Wojciech Tokarczyk] / [Jan Laganka] / [Maciej Łapka] / [Jakub Jaczniak] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Ćwieka] / [Mikołaj Nowak] / [Pawłowa Tokarczykowa] / [Wdowa Wiatrkowa] / [Wojciech Drąg] / [Jakub Młynarz] / [Łukasz Pełka] / [Jachim Kłopot] / [Antoni Tokarczyk] / [Piotr Tokarczyk] / [Kazimierzowa Tokarczykowa] / [Błażej Rępniak] / [Wojciech Kozatka] / [Marcin Jajczyk] / [Jędrzej Jajczyk] / [Jan Garczyński] / [Jakub Pyzik] / [Wojciech Troyczak] / [Maciej Decyb] / [Józef Troyczak] / [Jan Czelej] / [Bartek Czelej] / [Marcin Rymarczyk] / [Wdowa Decykowa] / [Maciej Łysak] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Marcin Madejczyk] / [Wawrzyniec Starobrat] / [Tomasz Lachon] / [Kazimierz Ćwieka] / [Szymon Marzec] / [Wdowa Rodzenkowa] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Wojciech Zięba] / [Augustyn Piotrowczyk] / [Maciej Piotrowczyk] / [Maciej Rymarczyk] / [Sobek Kozak] / [Jędrzej Rymarczyk] / [Szymon Kołtonek] / [Józef Laska] / [Bartek Rzadkowski] / [Jędrzej Rzadkowski] / [Józef Olichowski] / [Kazimierzowa Łysakowa] / [Dubajowa wdowa] / [Sobek Dubajczyk] / [Wdowa Grzączyna] / [Grzegorz Grządka] / [Grzegorz Kowal] / [Sobek Piotrowski] / [Paweł Biegaj] / [Stanisław Wójcik]",
        "kategoria": "Sympla 1750",
        "opis_sprawy": "Druga strona Sympli z września 1750 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Przedmieścia Piasek — 35 pozycji, 21 zł 8 gr) oraz Kolumna 2 (Przedmieście Zarzecze — 34 pozycje, 19 zł 1 gr; ciąg dalszy na fol. 101v w Partii 9).",
        "kwoty_i_podatki": "Kolumna 1: 21 zł 8 gr; Kolumna 2: 19 zł 1 gr",
        "transkrypcja": """[KOLUMNA 1: Piasek cd.]           Zł | Gr   [KOLUMNA 2: Zarzecze]              Zł | Gr
Andrzey Biedroński ...............  1 | 10   ZARZECZE
Jędrzey Jeś ......................  - | 10   Bartek Czeley .....................  - | 10
Tomek Nowak ......................  - |  9   Marcin Rymarczyk ..................  - |  5
Antoni Pyzik .....................  - | 10   Wdowa Decykowa ....................  - |  9
Józef Jardzyk ....................  - | 18   Maciey Łysak ......................  - | 15
Jędrzey Tokarczyk ................  - | 20   Grzegorz Jardzyk ..................  - | 20
Maciey Barankiewicz ..............  - |  7   Jan Wiatrek .......................  - | 18
Woyciech Tokarczyk ...............  - |  6   Marcin Madeyczyk ..................  - | 10
Jan Laganka ......................  - | 26   Wawrzyniec Starobrat ..............  - | 26
Maciey Łapka .....................  2 |  3   Tomasz Łachon .....................  - | 15
Jakub Jaczniak ...................  - | 10   Kazimierz Ćwieka ..................  - | 18
Marcin Zdyb ......................  1 |  8   Szymon Marzec .....................  - |  9
Jan Jayczyk ......................  - | 29   Wdowa Rodzenkowa ..................  - | 18
Maciey Czeley ....................  - | 18   Stanisław Kilianek ................  - | 15
Woyciech Ćwieka ..................  - | 14   Piotr Rodzenek ....................  - | 20
Mikołay Nowak ....................  1 |  8   Woyciech Zięba ....................  - | 17
Pawłowa Tokarczykowa .............  - | 15   Augustyn Piotrowczyk ..............  - | 23
Wdowa Wiatrkowa ..................  - | 15   Maciey Piotrowczyk ................  - | 28
Woyciech Drąg ....................  - |  9   Maciey Rymarczyk ..................  - | 23
Jakub Młynarz ....................  - | 22   Sobek Kozak .......................  - | 18
Łukasz Pełka .....................  - | 10   Jędrzey Rymarczyk .................  - | 19
Jachim Kłopot ....................  - |  5   Marcin Rymarczyk ..................  - |  9
Antoni Tokarczyk .................  - | 28   Szymon Kołtonek ...................  - | 23
Piotr Tokarczyk ..................  - | 10   Józef Laska .......................  - | 18
Kazimierzowa Tokarczykowa ........  - | 20   Bartek Rzadkowski .................  - | 18
Błażey Rępniak ...................  - | 18   Jędrzey Rzadkowski ................  - | 28
Woyciech Kozatka .................  - | 10   Józef Olichowski ..................  - | 15
Marcin Jayczyk ...................  - | 18   Kazimierzowa Łysakowa .............  - | 12
Jędrzey Jayczyk ..................  - | 10   Dubajowa Wdowa ....................  - | 25
Jan Garczyński ...................  - | 18   Sobek Dubayczyk ...................  - |  5
Jakub Pyzik ......................  - | 15   Wdowa Grzączyna ...................  - |  8
Woyciech Troyczak ................  - |  9   Grzegorz Grządka ..................  - | 20
Maciey Decyb .....................  - |  5   Grzegorz Kowal ....................  - |  4
Józef Troyczak ...................  - | 24   Sobek Piotrowski pogorzelec .......  - |  -
Jan Czeley .......................  1 | 25   Paweł Biegay ......................  - | 19
                                             Stanisław Wóycik ..................  - | 18
                               fl  21 |  8.                               fl  19 |  1.""",
        "link_swa": LINK_SWA,
    },
]

assert len(part8_records) == 25

all_records = part7 + part8_records
assert [int(r["nr_skanu"]) for r in all_records] == list(range(1, 201))

out_path = "/home/ubuntu/workspace/Gen/main_data_j28_part8.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordów do {out_path}")
