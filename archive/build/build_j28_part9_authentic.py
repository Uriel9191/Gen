#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part9.json (skany #1-#225 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part8.json", "r", encoding="utf-8") as f:
    part8 = json.load(f)

assert len(part8) == 200

part9_records = [
    {
        "nr_skanu": 201,
        "pagina": "fol. 101v",
        "data_rok": "1750",
        "osoby_i_podmioty": "[Krzysztof Czelej] / [Józef Jardzyk] / [Wojciech Koza] / [Wojciech Kępa] / [Marcin Koza] / [Jan Orzuss] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Wojciech Michot] / [Tomek Kępa] / [Tomek Młynarczyk] / [Jakub Rzadkowski] / [Krzysztof Grzymek] / [Antoni Troyczak] / [Wdowa Grzymkowa] / [Maciej Strażniczek] / [Jan Szubattowski] / [Krzysztof Rupak] / [Antoni Wilk] / [Jakub Latosiewicz] / [Józef Gąska] / [Bartek Zdyb] / [Jan Ćwieka] / [Maciej Wilk] / [Wojciech Wardęga] / [Jakub Zimniak] / [Błażej Furman] / [Mikołaj Kawka] / [Wdowa Świetlińska] / [Wojciech Bus] / [Marcin Ćwieka] / [Józef Koza] / [Szymon Rzeszowski] / [Grzegorz Wolak] / [Wojciech Zakoński] / [Wdowa Bogucina] / [Antek Zdyb] / [P. Krzywiński] / [Młynarz Miejski] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1750",
        "opis_sprawy": "Zakończenie Sympli z września 1750 r. (po opuszczonej przez mikrofilm pustej karcie 101r): Kolumna 1 (dokończenie Zarzecza i początek Gór i Podlesia — 19 pozycji, 23 zł 25 gr), Kolumna 2 (dokończenie Gór i Podlesia — 20 pozycji, 10 zł 17 gr) oraz suma łączna: 89 zł 28 gr, z datą 27 IX 1750 r. i podpisem F. Dzierżanowski ŁZL Commisarz.",
        "kwoty_i_podatki": "Kolumna 1: 23 zł 25 gr; Kolumna 2: 10 zł 17 gr; Suma wszystkiey Sympli 1750 r.: 89 zł 28 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry]       Zł | Gr   [KOLUMNA 2: Góry y Podlesie cd.]  Zł | Gr
Krzysztof Czeley ...................  - | 10   Jakub Latosiewicz .................  - | 15
Józef Jardzyk ......................  - | 28   Józef Gąska .......................  1 |  -
Woyciech Koza ......................  - | 18   Bartek Zdyb .......................  - |  8
Woyciech Kępa ......................  - | 10   Jan Ćwieka ........................  1 | 18
Marcin Koza ........................  - | 18   Maciey Wilk .......................  - | 25
Jan Orzuss .........................  - | 18   Woyciech Wardęga ..................  - |  8
Maciey Młynarczyk ..................  - | 18   Jakub Zimniak .....................  - | 10
Stach Piotrowczyk ..................  - | 18   Błażey Furman .....................  - | 20
Góry y Podlesie                                Mikołay Kawka .....................  - | 18
Woyciech Michot ....................  - | 18   Wdowa Świetlińska .................  - |  6
Tomek Kępa .........................  1 | 18   Woyciech Bus ......................  1 |  3
Tomek Młynarczyk ...................  - | 20   Marcin Ćwieka .....................  - | 25
Jakub Rzadkowski ...................  - | 20   Józef Koza ........................  - |  6
Krzysztof Grzymek ..................  1 |  2   Szymon Rzeszowski .................  - | 16
Antoni Troyczak ....................  1 | 10   Grzegorz Wolak ....................  - | 10
Wdowa Grzymkowa ....................  - | 28   Woyciech Zakoński .................  - |  6
Maciek Strażniczek .................  - | 15   Wdowa Bogucina ....................  - |  6
Jan Szubattowski ...................  - | 16   Antek Zdyb ........................  - |  5
Krzysztof Rupak ....................  - | 10   P. Krzywiński .....................  - | 12
Antoni Wilk ........................  - | 25   Młynarz Mieyski ...................  - | 10
                                 fl  23 | 25.                               fl  10 | 17.

Wynosi wszystkiey Sympli Ośmdziesiąt
Dziewięć złotych y groszy Dwadzieścia
ośm którą podpisuię d. 27 7bris
A. 1750. F. Dzierżanowski ŁZL Commisarz.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 202,
        "pagina": "fol. 102r",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Wojciech Frankiewicz] / [Kazimierz Tokarski] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja elekcyjna 22 III 1752",
        "opis_sprawy": "Prolog aktu komisji elekcyjno-rachunkowej z 22 marca 1752 r.: zwołanie sesji w celu corocznej elekcji oraz rozpatrzenia skarg mieszczan na utrudnienia w dochodzeniu sprawiedliwości przed urzędem; rozpoczęcie od rachunków szafarzy Wojciecha Frankiewicza i Kazimierza Tokarskiego.",
        "kwoty_i_podatki": "Brak (prolog aktu z 22 III 1752 r.)",
        "transkrypcja": """Działo się w Kraśniku Dnia
Dwudziestego Drugiego Miesią-
ca Marca Roku Pańskiego
Tysiącznego Siedmsetnego
Pięćdziesiątego Drugiego.

Dla Całości prawa Miastom Ordynacyi Zamoyskiey
nadanego aby coroczna Magistratu była Elekcya,
tudzież dla dogodzenia Niektórych mieszczan
oto rekwiruiących, że w swoich przed Urzędem Kra-
śnickim odżałowaniach, przyzwoitey dostąpić nie mo-
gli sprawiedliwości, czas sposobny do ziechania u-
patrzywszy przystąpiłem naypierwey do rachun-
ków Anteelekcyonalnych z Sław. Woyciechem Frankiewiczem
y Kazimierzem Tokarskim którzy wszelkich
Percept y Expens oddawszy Regestra, tak się w Imię
Pańskie zaczynaią.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 203,
        "pagina": "fol. 102v",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Szymon Marszałkowski] / [Grzegorz Pilaszkiewicz] / [Antoni Tokarz] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Rachunki skarbowe 1750–1752",
        "opis_sprawy": "Percepta (Summa Percepty 2557 zł 7 gr) oraz początek Expensy (Primum Latus 1406 zł 22 gr) za lata 1750–1752: remanent 179 zł 11 gr, 12 sympel po 89 zł 28 gr (za rezydencji Szymona Marszałkowskiego 6, Grzegorza Pilaszkiewicza 3, Antoniego Tokarza 3), prowent ratuszny 90 zł, rzeźnicy 36 zł, szarwarki Żydów 30 zł, pogłówne chrześcijańskie (2 raty 1751) i żydowskie (511 zł 4 gr) oraz 40 zł od Synagogi na puszkarskie.",
        "kwoty_i_podatki": "Summa Percepty: 2557 zł 7 gr; Expensa Primum Latus: 1406 zł 22 gr",
        "transkrypcja": """Percepta Pieniędzy z Uchwalonych Sympel       Złote | Gr
Podano Remanentem po przeszłych rachunkach ..  179 | 11
Za Rezydencyi S. Szymona Marszałkoskiego sta-
  nęła Uchwała na sympel sześć, każda fl 89 gr 28 539 | 18
Za Rezydencyi S. Grzegorza Pilaszkiewicza sta-
  nęła Uchwała na sympel trzy, każda ut supra . 269 | 24
Za Rezydencyi S. Antoniego Tokarza stanęła U-
  chwała na sympel trzy, każda sympla a fl 89 gr 28 269 | 24
Accepit z Ratusza Prowentu za półtora Roku fl  90 |  -
Accepit od Rzeźników z Jatek ................   36 |  -
Szarwarcznego od Żydów ......................   30 |  -
Na ratę Marcową 1751 patuit z Uchwał fl .....  290 | 10
Na ratę Septembrową ejus. patuit z Uchwał fl   301 |  6
Accepit od Żydów pogłównianych Pieniędzy
  na Rat dwie Marcową y Septembrową Ani
  1751 na każdą po fl 255 gr 17 fl ..........  511 |  4
Accepit od Synagogi do Puszkarskiego fl .....   40 |  -
                       Summa Percepty fl .... 2557 |  7.

Expensa
Pogłownego od Chrześcian z Żydami wypłacono
  według Kwitów Deputackich za rat dwie Anni 1751 1022 |  8
Granatyerom Lenungu za miesięcy Zimowych dwa-
  naście to iest 9bri et 10bri 1750 Jan. Feb. Mar. et Ap. 1751 et 1752 194 | -
Puszkarzom według kwitów Im Pana Kassa? za Rat 6
  a 1ma January 1751 ad ultimam Junij 1752 incl. 180 | -
Exekucyi o toż Puszkarskie y na wikt .......   10 | 23
                              Primum Latus .. 1406 | 22.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 204,
        "pagina": "fol. 103r",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Pisarz Trybunału] / [Deputat na Trybunał] / [Sługa Miejski] / [Pisarz Prowentowy] / [Wierzbowski]",
        "kategoria": "Rachunki skarbowe 1750–1752",
        "opis_sprawy": "Kontynuacja Expensy za lata 1750–1752 (Secundum Latus 2016 zł 13 gr): pisarz trybunalski (26 zł 20 gr), deputat na Trybunał (84 zł), solowe według karty Pana Wierzbowskiego (62 zł), honoraria świąteczne i przyjezdnych (90 zł), słudze miejskiemu (48 zł 17 gr), do Decymy Sandomierskiej (10 zł 13 gr), za pergamin na Prawo (25 gr), od podpisania Prawa Mieyskiego (32 zł) oraz podwody skarbowe i miejskie (36 zł 1 gr).",
        "kwoty_i_podatki": "Transport: 1406 zł 22 gr; Secundum Latus: 2016 zł 13 gr (w tym 32 zł za podpisanie Prawa Miejskiego i 25 gr za pergamin)",
        "transkrypcja": """Continuatur Expensa                         Złote | Gr
                                  Transport . 1406 | 22
Panu Pisarzowi Trybunalskiemu pensyi .........  26 | 20
Deputatowi na Trybunał Zamoyski za pięć kad. .  84 |  -
Pisarzowi Mieyskiemu solaryi .................  22 |  -
Solowego według Karty Pana Wierzbowskiego fl .  62 |  -
Dołożono do Pogłownego .......................  41 | 16
Na Honoraria świąteczne y pod bytność Ichm. ..  90 |  -
Żołnierzom przeieżdzaiącym na wikt siano y owies 21 | 24
Kursorom rożnym w interessie Mieyskim y skarb.  27 | 17
Szafarzom konsolacyi za fatygę ...............  11 | 15
Czynszu do Skarbu z Łąki Mieyskiey ...........   4 | 11
Słudze Mieyskiemu Pensyi y Suchedni za 6 o-
  kresów .....................................  48 | 17
Pisarzowi Prowentowemu będącemu na Rewizyi ...   7 |  6
Dołożono do Decymy Sandomirskiey .............  10 | 13
Przy zdawaniu Rezydencyi konsolacyi Pospólstwu   8 | 11
Ludziom od reparacyi bramy ...................  24 | 22
Hyclom przechodzącym przez Miasto ............   - | 24
Od pogrzebu ubogich ..........................   2 | 25
Na Wotywy podczas Elekcyi ....................   3 | 15
Za papier na potrzebę mieyską ................   6 | 20
Konsolacyi Panom Burmistrzom za dwa roki .....  16 |  -
Dołożono do Gęsi na skarb kupuiąc ............   3 |  -
Za Pergamin na Prawo .........................   - | 25
Traczom od wytarcia drzewa do Młyna y bramy ..  17 | 24
Za smołę na potrzebę mieyską .................   1 | 19
Od podpisania Prawa Mieyskiego ...............  32 |  -
Za podwody tak na potrzebę skarbu iako y miasta 36 |  1
                            Secundum Latus .. 2016 | 13.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 205,
        "pagina": "fol. 103v",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Jasperski / Gasponki] / [Beruś] / [Szmul] / [Szymon Marszałkowski] / [Szymon Szankiewicz] / [Grzegorz Pilaszkiewicz] / [Łukasz Krzeszowski] / [Antoni Tokarczyk] / [Michał Krzywiński] / [Stanisław Bryśkiewicz]",
        "kategoria": "Elekcja Magistratu 22 III 1752",
        "opis_sprawy": "Zakończenie Expensy (Summa Expensy z Decessami 2557 zł 7 gr — m.in. spłata długu Im Panu Jasperskiemu 126 zł 20 gr, Berusiowi 130 zł 7 gr, Szmulowi 2 zł, decessy i remanent 32 zł 24 gr) oraz Elekcja Magistratu z 22 marca 1752 r.: wójt Szymon Marszałkowski, radzieccy Szymon Szankiewicz, Grzegorz Pilaszkiewicz, Łukasz Krzeszowski, Antoni Tokarczyk, deputat Michał Krzywiński, pisarz miejski Stanisław Bryśkiewicz.",
        "kwoty_i_podatki": "Transport: 2016 zł 13 gr; Spłaty długów: 258 zł 27 gr; Summa Expensy z Decessami: 2557 zł 7 gr",
        "transkrypcja": """Continuatur Expensa                         Złote | Gr
                                  Transport . 2016 | 13
Exekucyi tak o podatki iako też o Granatyrskie
  y inne potrzeby skarbowe ...................  59 |  3
Winiarzowi w kłodce siedzącemu ...............   - | 25
Stróżom pilnuiącym Koni Żołnierskich .........   5 |  9
Długu dawnego Im Panu [Jasponkiemu? / Jasperskiemu?] 126 | 20
Berusiowi długu dawnego ...................... 130 |  7
Szmulowi długu dawnego .......................   2 |  -
Decessu z przeszłego Remanentu ............... 110 | 15
Decessu Teraźnieyszego z Uchwalonych sympel ..  73 | 11
Remanentu na ludziach podano .................  32 | 24
                Summa Expensy z Decessami fl  2557 |  7.

Po zakończonych tedy rachunkach y wysłuchaney przy
konwokacyi wszystkich Mieszczan y Przedmieszczan de
Spiritu Sancto votywie solita praxi do Elekcyi przystą-
piłem, a tak per vota ci są zgodnie na Urzędy obrani,
iako to na Urząd Wóytowski:
  Sł. Szymon Marszałkoski.
Na Urząd Radziecki:
  Sł. Szymon Szankiewicz
  Sł. Grzegorz Pilaszkiewicz
  Sł. Łukasz Krzeszowski
  Sł. Antoni Tokarczyk.
Deputat na Trybunał Zamoy.:
  Sł. Michał Krzywiński.
Pisarz Mieyski:
  Sł. Stanisław Bryśkiewicz.
Na Szafarstwo: Sł. [puste miejsce]
Którzy zaraz in facie totius communitatis według roty...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 206,
        "pagina": "fol. 104r",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Magistrat Kraśnicki]",
        "kategoria": "Ordynacja komisarska 22 III 1752",
        "opis_sprawy": "Przysięga nowego Magistratu i pierwsza część ordynacji z 22 III 1752 r.: gorzkie napomnienie, by przysięgi nauczyli się na pamięć jak pacierza i strzegli świętości dni świątecznych, dobrego rządu, karania występnych oraz czujności przed ogniem pod groźbą manifestacji do Trybunału na instancję Instygatora.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """...w Saxonie opisaney przysięgę wykonali, tylko Deputat na
przyszłą da Bóg po Wniebowstąpieniu Pańskim Trybunału
Zamoyskiego Kadencyą z swoią przysięgą odsyła się.
Powinszowawszy tedy Nowo obranemu Magistratowi szczęśli-
wie y zgodnie zakończoney Elekcyi, nic mi więcey do pamięci
nie przychodzi wyrazu, iako to naypierwey aby wszystkie słowa
w przysiędze swoiey wyrażone dwiema Palcami Panu Jezuso-
wi Ukrzyżowanemu dotrzymać assekurowane obserwowali.
Wszakże straszna y przenikaiąca rzecz poprzysiądz a niedo-
trzymać co nieomyślnie praktykuie się, dla czegoż? zapewne
dlatego że słów tych samych które w przysiędze wymawia-
my bardzo mało, a podobno nic nieuważamy, czyli niero-
zumiemy, a ieżeli cokolwiek zrozumieć chcemy, to tylko w tym
momencie kiedy mówiemy, a wyłowiwszy zaraz zapominamy.
Tak ciężki zawód sumienia y Duszy dla iedney nikczemno-
ści y lenistwa, że tey samey przysięgi iako pacierza nie-
uczemy się. Zaklinam tedy PP. Urzędników na rany
tegoż Jezusa ażeby niezawodnie tey przysięgi iak nay-
doskonalszey Modlitwy na pamięć nauczyli się y rownie
z Przykazaniem Boskim obserwowali y zachowali, Rządy
swoie dobrze prowadzili, swywoli żadney w Mieście nie
dopuszczali, występnych karali, podeyrzanych wypędzali
Dni święte y Kościoła Bożego robić zakazane szanowali,
Dziesięciny sprawiedliwie bez łakomstwa y chitrości
oddawali, Ognia przestrzegali y przestrzegać rozkazowali
w czymkolwiek zaś moiey admonicyi przeciw żądze
pokaże się nieomyślnie biada, albo do Trybunału pozwy
pravia contra negligentes officiales Manifestatione na
Instancyą Instygatora wydać rozkażę.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 207,
        "pagina": "fol. 104v",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Czarna Żydówka] / [Synagoga / Żydzi Kraśniccy] / [Magistrat Kraśnicki]",
        "kategoria": "Dekret karny 22 III 1752",
        "opis_sprawy": "Wyrok w sprawie pożaru sadzy w kominie u Czarnej Żydówki tuż po elekcji z 22 III 1752 r. (tylko łaska Boża ocaliła miasto przed spaleniem mimo wiatru): skazanie jej na tydzień więzienia miejskiego aż do świąt czwartkowych pod karą 500 grzywien, zwolnienie ławników od połowy sympli oraz uregulowanie posługi pachołka miejskiego na koszt Synagogi i Miasta.",
        "kwoty_i_podatki": "Kara na Czarną Żydówkę: 1 tydzień więzienia pod rygorem 500 grzywien; ulga dla ławników: 1/2 sympli",
        "transkrypcja": """A że świeżo po odprawioney iuż Elekcyi u Czarny Ży-
dówki zaięły się Sadze w Kominie, tylko Łaska Pana Boga
że we dnie, a gdyby w nocy przy tak ciężkim wiatrze mogło
by całe miasto pójść w perzynę. Przeto za tak wiel-
kie niedbalstwo y rozpozycyą tak wielu Delegackie-
go napomnienia aby wszelka była ostrożność
y Sadze dwa razy w tydzień wycierano, że tego
wcale niesłuchaią, y sami siebie gubić na Fortu-
nach usiłuią, na przykład inszym żeby tę ostro-
żność ognia obserwowali nakazuię, aby sama czar-
na, ponieważ sam bardziey nabożeństwem w szko-
le niżeli gospodarstwem bawi się, dnia iutrzey-
szego więzienie mieyskie zasiadła y one przez
cały tydzień alias do świąt czwartkowych
kontynuowała pod pięciuset grzywien winy
ieżeliby w czasie naznaczonym nie zasiadła.

Ponieważ Sympla bez excepcyi y bez wytrętu tam na
wszystkich iak należy położona zaczyn Ławników
od płacenia przez połowę z teyże samey uwalniam.

Pachołek że iest na Usłudze Synagogi Kraśnickiey
a Miasto dla siebie dostać Inszego nie może, więc kolej-
no do posługi przez tygodnie albo co trzy dni niech się
obywaią y do zapłaty rowney przykładaią.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 208,
        "pagina": "fol. 105r",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Franciszek Kosidło] / [Janowa Firzerowa] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Wdowa Wolakowa] / [Jakub Ślusarz] / [Maciej Dryga] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Jan Przecławski] / [Janowa Morelowa] / [Matyasz Latosiewicz] / [Wdowa Latosiewiczowa] / [Adam Łożoniak] / [Łukasz Krzeszowski] / [Wawrzyniec Łożoniak] / [Jan Okoń] / [Wojciech Stachowicz] / [Marcin Kwiatkowski] / [Maciejowa Bryczkowa] / [Michał Łożoniak] / [Kazimierz Słomkowski] / [Kazimierz Młynarski] / [Wojciech Wilczek] / [Franciszek Barankiewicz] / [Antoni Połokowicz] / [Antoni Kępa] / [Jan Kępa] / [Wojciech Połokowicz] / [Adam Zandel] / [Wdowa Puczyńska] / [Augustyn Piasecki] / [Wdowa Rachoniowa] / [Andrzejowa Bogucina] / [Maciej Kępa] / [Wojciech Frankiewicz] / [Walenty Jorgiel] / [Tomasz Krasowski] / [Antoni Suliczyński] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Franciszek Panczyk] / [Andrzej Połokowicz] / [Janowa Jardzykowa] / [Andrzejowa Keykowa] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Andrzej Kępa] / [Maciej Walczyński] / [Wdowa Sadowska]",
        "kategoria": "Sympla 1752",
        "opis_sprawy": "Pierwsza strona Sympli z marca 1752 r. (Miasto Kraśnik): Kolumna 1 (25 pozycji, 6 zł 27 gr) oraz Kolumna 2 (26 pozycji, 11 zł 14 gr).",
        "kwoty_i_podatki": "Kolumna 1: 6 zł 27 gr; Kolumna 2: 11 zł 14 gr",
        "transkrypcja": """Sympla Noviter uchwalona przez Nowo obrany Magistrat y
poprzysięgłych Taxatorów na rożne potrzeby Mieyskie.

[KOLUMNA 1: Miasto Kraśnik]         Zł | Gr   [KOLUMNA 2: Miasto Kraśnik cd.]  Zł | Gr
Franciszek Kosidło ................  - |  3   Franciszek Barankiewicz .........  - |  9
Janowa Firzerowa ..................  - |  3   Antoni Połokowicz ...............  - | 15
Stanisław Zdyb ....................  - | 12   Antoni Kępa .....................  1 | 20
Jan Zdyb ..........................  - | 10   Jan Kępa ........................  - | 20
Antoni Zanieski ...................  - |  6   Woyciech Połokowicz .............  - | 20
Wdowa Wolakowa ....................  - |  2   Adam Zandel .....................  - | 20
Jakub Ślusarz .....................  - |  8   Wdowa Puczyńska .................  - |  3
Maciey Dryga ......................  - | 10   Augustyn Piasecki ...............  - | 15
Piotr Połokowicz ..................  - | 10   Wdowa Rachoniowa ................  - |  8
Antoni Latosiewicz ................  - | 10   Andrzeiowa Bogucina .............  - |  6
Jan Przecławski ...................  - | 15   Maciey Kępa .....................  - |  6
Janowa Morelowa ...................  - |  3   Woyciech Frankiewicz ............  - |  4
Matyasz Latosiewicz ...............  1 |  -   Walenty Jorgiel .................  - |  8
Wdowa Latosiewiczowa ..............  - |  6   Tomasz Krasowski ................  - |  8
Adam Łożoniak .....................  - |  6   Antoni Suliczyński ..............  - | 16
Łukasz Krzeszowski ................  - | 10   Balcer Kacimirski ...............  - | 15
Wawrzyniec Łożoniak ...............  - |  6   Kazimierz Pilaszkiewicz .........  - | 15
Jan Okoń ..........................  - |  6   Franciszek Panczyk ..............  - |  6
Woyciech Stachowicz ...............  - | 15   Andrzey Połokowicz ..............  - |  3
Marcin Kwiatkowski ................  - | 12   Janowa Jardzykowa ...............  - | 18
Macieiowa Bryczkowa ...............  - | 10   Andrzeiowa Keykowa ..............  - | 15
Michał Łożoniak ...................  - |  6   Marcin Morel ....................  - | 18
Kazimierz Słomkowski ..............  1 | 10   Antoni Pilaszkiewicz ............  - |  8
Kazimierz Młynarski ...............  - | 20   Andrzey Kępa ....................  - |  3
Woyciech Wilczek ..................  - | 10   Maciey Walczyński ...............  - |  3
                                              Wdowa Sadowska ..................  1 | 10
                                     6 | 27.                                    11 | 14.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 209,
        "pagina": "fol. 105v",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa wdowa] / [Wojciech Grządka] / [Piotr Kilianek] / [Paweł Bieniek] / [Bartłomiej Łapka] / [Mateusz Rymarczyk] / [Andrzej Piotrowczyk] / [Andrzej Jeś] / [Tomasz Nowak] / [Antoni Pyzik] / [Józef Jardzyk] / [Andrzej Tokarczyk] / [Maciej Taraszkiewicz] / [Wojciech Tokarz] / [Jan Laganka] / [Maciej Łapka] / [Jakub Jaczniak] / [Kazimierz Tokarski] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Ćwieka] / [Mikołaj Nowak] / [Pawłowa Tokarzowa] / [Wdowa Wiatrkowa] / [Wojciech Drąg] / [Jakub Bielecki] / [Łukasz Pełka] / [Joachim Karabacz] / [Antoni Tokarz] / [Piotr Tokarz] / [Kazimierzowa Tokarzowa] / [Błażej Rępniak] / [Wojciech Kosatka] / [Marcin Jajczyk] / [Andrzej Jajczyk] / [Jan Garczyński] / [Jakub Pyzik] / [Wojciech Troyczak] / [Józef Troyczak] / [Jan Czelej] / [Wojciech Pełka] / [Bartek Czelej] / [Maciej Decyk] / [Maciej Łysak] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Bartosz Kilianek] / [Marcin Madejczyk] / [Wawrzyniec Starobrat] / [Tomaszowa Rachoniowa]",
        "kategoria": "Sympla 1752",
        "opis_sprawy": "Druga strona Sympli z marca 1752 r. w układzie dwukolumnowym: Kolumna 1 (Przedmieście Piasek — 27 pozycji, 16 zł 16 gr) oraz Kolumna 2 (dokończenie Piasku i początek Przedmieścia Zarzecza — 26 pozycji, 13 zł 15 gr).",
        "kwoty_i_podatki": "Kolumna 1: 16 zł 16 gr; Kolumna 2: 13 zł 15 gr",
        "transkrypcja": """[KOLUMNA 1: Przedmieście Piasek]     Zł | Gr   [KOLUMNA 2: Piasek cd., Zarzecze]  Zł | Gr
Przedmieście Piasek                           Woyciech Drąg .....................  - | 10
Paweł Tkaczyk .....................  - | 15   Jakub Bielecki ....................  - | 10
Stanisław Wolak ...................  1 |  3   Łukasz Pełka ......................  - | 10
Antonikowa Wdowa ..................  - | 15   Joachim Karabacz ..................  - |  5
Woyciech Grządka ..................  - |  5   Antoni Tokarz .....................  - | 20
Piotr Kilianek ....................  - | 20   Piotr Tokarz ......................  - | 10
Paweł Bieniek .....................  - | 20   Kazimierzowa Tokarzowa ............  - | 20
Bartłomiey Łapka ..................  - | 15   Błażey Rępniak ....................  - |  9
Mateusz Rymarczyk .................  - | 23   Woyciech Kosatka ..................  - | 10
Andrzey Piotrowczyk ...............  1 | 10   Marcin Jayczyk ....................  - | 10
Andrzey Jeś .......................  - | 10   Andrzey Jayczyk ...................  - | 10
Tomasz Nowak ......................  - |  9   Jan Garczyński ....................  - | 10
Antoni Pyzik ......................  - | 10   Jakub Pyzik .......................  - | 15
Józef Jardzyk .....................  - | 23   Woyciech Troyczak .................  - |  9
Andrzey Tokarczyk .................  - | 10   Józef Troyczak ....................  - | 24
Maciey Taraszkiewicz ..............  - |  7   Jan Czeley ........................  1 |  6
Woyciech Tokarz ...................  - | 29   Woyciech Pełka ....................  - | 15
Jan Laganka .......................  - | 10   Przedmieście Zarzycze
Maciey Łapka ......................  1 |  3   Bartek Czeley .....................  - | 15
Jakub Jaczniak ....................  - | 10   Maciey Decyk ......................  - | 14
Kazimierz Tokarski ................  - | 25   Maciey Łysak ......................  - | 15
Marcin Zdyb .......................  1 |  8   Grzegorz Jardzyk ..................  - |  9
Jan Jayczyk .......................  - | 29   Jan Wiatrek .......................  - | 18
Maciey Czeley .....................  - | 18   Bartosz Kilianek ..................  - | 10
Woyciech Ćwieka ...................  - | 14   Marcin Madeyczyk ..................  - | 10
Mikołay Nowak .....................  - | 20   Wawrzyniec Starobrat ..............  - | 26
Pawłowa Tokarzowa .................  - | 15   Tomaszowa Rachoniowa ..............  - | 15
Wdowa Wiatrkowa ...................  - | 15
                                    16 | 16.                                    13 | 15.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 210,
        "pagina": "fol. 106r",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Kazimierz Ćwieka] / [Szymon Marzec] / [Stanisław Rodzenek] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Wojciech Zięba] / [Augustyn Piotrowczyk] / [Maciej Piotrowczyk] / [Maciej Rymarczyk] / [Sebastyan Kozak] / [Andrzej Rymarczyk] / [Marcin Rymarczyk] / [Szymon Kołton] / [Józef Laska] / [Bartosz Rzadkowski] / [Andrzej Rzadkowski] / [Józef Olichowski] / [Kazimierzowa Łysakowa] / [Wdowa Dubajowa] / [Sebastyan Dubajczyk] / [Wdowa Grzączyna] / [Grzegorz Grządka] / [Grzegorz Kowal] / [Mikołaj Biegaj] / [Sebastyan Piotrowski] / [Wdowa Biegajowa] / [Stanisław Wójcik] / [Krzysztof Czelej] / [Józefowa Jardzykowa] / [Wojciech Koza] / [Wojciech Kępa] / [Marcin Koza] / [Jan Orzust] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Wdowa Michotowa] / [Szymon Rzionek] / [Tomaszowa Kępina] / [Tomasz Młynarczyk] / [Jakub Rzadkowski] / [Krzysztof Grzymek] / [Antoni Troyczak] / [Wdowa Grzymkowa] / [Matyasz Strażnik] / [Antoni Tokarz (Burmistrz)] / [Antoni Szubattowski] / [Krzysztof Rupak] / [Antoni Wilczek] / [Jakub Latosiewicz] / [Józef Gąska] / [Bartosz Zdyb] / [Jan Ćwieka] / [Maciej Wilczek]",
        "kategoria": "Sympla 1752",
        "opis_sprawy": "Trzecia strona Sympli z marca 1752 r. w układzie dwukolumnowym: Kolumna 1 (Zarzecze cd. — 27 pozycji, 16 zł 6 gr) oraz Kolumna 2 (dokończenie Zarzecza oraz Góry i Podlesie — 26 pozycji, 17 zł 21 gr).",
        "kwoty_i_podatki": "Kolumna 1: 16 zł 6 gr; Kolumna 2: 17 zł 21 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd.]           Zł | Gr   [KOLUMNA 2: Zarzecze, Góry y Podlesie] Zł | Gr
Kazimierz Ćwieka ..................  - | 18   Krzysztof Czeley ..................  - | 15
Szymon Marzec .....................  - |  9   Józefowa Jardzykowa ...............  - | 20
Stanisław Rodzenek ................  - | 18   Woyciech Koza .....................  - | 18
Stanisław Kilianek ................  - | 15   Woyciech Kępa .....................  - | 15
Piotr Rodzenek ....................  - | 18   Marcin Koza .......................  - | 18
Woyciech Zięba ....................  - | 17   Jan Orzust ........................  - | 18
Augustyn Piotrowczyk ..............  - | 23   Maciey Młynarczyk .................  - | 18
Maciey Piotrowczyk ................  - | 22   Stanisław Piotrowczyk .............  - | 18
Maciey Rymarczyk ..................  - | 23   Góry y Podlesie
Sebestyan Kozak ...................  - | 18   Wdowa Michotowa ...................  - | 15
Andrzey Rymarczyk .................  - | 19   Szymon Rzionek ....................  - | 16
Marcin Rymarczyk ..................  - | 14   Tomaszowa Kępina ..................  1 | 18
Szymon Kołton .....................  - | 20   Tomasz Młynarczyk .................  1 |  3
Józef Laska .......................  - | 20   Jakub Rzadkowski ..................  - | 10
Bartosz Rzadkowski ................  - | 18   Krzysztof Grzymek .................  1 |  -
Andrzey Rzadkowski ................  - | 28   Antoni Troyczak ...................  1 | 10
Józef Olichowski ..................  - | 18   Wdowa Grzymkowa ...................  - | 24
Kazimierzowa Łysakowa .............  - | 15   Matyasz Strażnik ..................  - | 15
Wdowa Dubayowa ....................  - | 20   Antoni Tokarz Burmistrz ...........  - |  -
Sebestyan Dubayczyk ...............  - |  8   Antoni Szubartowski ...............  - | 18
Wdowa Grzączyna ...................  - | 10   Krzysztof Rupak ...................  - | 18
Grzegorz Grządka ..................  - | 18   Antoni Wilczek ....................  - | 25
Grzegorz Kowal ....................  - | 14   Jakub Latosiewicz .................  - | 15
Mikołay Biegay ....................  1 | 13   Józef Gąska .......................  1 |  -
Sebestyan Piotrowski ..............  - | 15   Bartosz Zdyb ......................  - |  8
Wdowa Biegaiowa ...................  - | 25   Jan Ćwieka ........................  - |  6
Stanisław Wóycik ..................  - | 18   Maciey Wilczek ....................  - | 24
                                    16 |  6.                                    17 | 21.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 211,
        "pagina": "fol. 106v",
        "data_rok": "1752",
        "osoby_i_podmioty": "[Wojciech Wardęga] / [Jakub Zimniak] / [Grzegorz Wolak] / [Błażej Furman] / [Mikołaj Kawka] / [Wojciech Bus] / [Maciej Ćwieka] / [Józef Koza] / [Wdowa Świetlińska] / [Szymon Krzeszowski] / [Marcinowa Ćwiekowa] / [Łukasz Macąb] / [Wdowa Bogucina] / [Antoni Zdybik] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1752",
        "opis_sprawy": "Zakończenie Sympli z marca 1752 r. (Góry i Podlesie — 14 pozycji: 3 zł 19 gr oraz 3 zł) i Compendium Laterum Sympli (8 części sumujących się do Summa Generalis 93 zł 6 gr — słownie: Dziewięćdziesiąt trzy złotych y groszy sześć), z podpisem F. Grzymała Dzierżanowski Łowczy Ziemi Liwskiey Burgrabia Zamoyski y Opiekun m.p.",
        "kwoty_i_podatki": "Septimum Latus: 3 zł 19 gr; Octavum Latus: 3 zł; Summa Generalis Sympli 1752 r.: 93 zł 6 gr",
        "transkrypcja": """[KOLUMNA 1: Góry y Podlesie cd.]    Zł | Gr   [KOLUMNA 2: Góry y Podlesie cd.]  Zł | Gr
Woyciech Wardęga ..................  - |  8   Józef Koza ........................  - |  6
Jakub Zimniak .....................  - | 12   Wdowa Świetlicka ..................  - |  6
Grzegorz Wolak ....................  - |  8   Szymon Krzeszowski ................  - | 26
Błażey Furman .....................  - | 13   Marcinowa Ćwiekowa ................  - | 13
Mikołay Kawka .....................  - | 10   Łukasz Macąb ......................  - |  6
Woyciech Bus ......................  1 | 10   Wdowa Bogucina ....................  - |  6
Maciey Ćwieka .....................  - | 10   Antoni Zdybik .....................  1 |  5
                                     3 | 19.                                     3 |  -.

Compendium Laterum Sympli:
  Primum Latus .....................  6 | 27
  Secundum Latus ................... 11 | 14
  Tertium Latus .................... 16 | 16
  Quartum Latus .................... 13 | 15
  Quintum Latus .................... 16 |  6
  Sextum Latus ..................... 17 | 21
  Septimum Latus ...................  3 | 19
  Octavum Latus ....................  3 |  -
               Summa Generalis fl .. 93 |  6.

Dico Dziewięćdziesiąt trzy złotych y groszy Sześć
którą to Symplę podpisuię Ręką własną
F. Grzymała Dzierżanowski Łowczy Ziemi Liwskiey
                 Burgrabia Zamoyski y Opiekun m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 212,
        "pagina": "fol. 107r",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja elekcyjna 1 IX 1753",
        "opis_sprawy": "Prolog aktu komisji elekcyjno-rachunkowej z 1 września 1753 r.: wyjazd komisarza wywołany doniesieniami o złym nierządzie i bezprecedensowych sporach wewnątrz Magistratu; rozpoczęcie od rachunków szafarza.",
        "kwoty_i_podatki": "Brak (prolog aktu z 1 IX 1753 r.)",
        "transkrypcja": """Działo się w Kraśniku dnia pierw-
szego Miesiąca Września Roku Pań-
skiego Tysiącznego Siedmsetnego
pięćdziesiątego Trzeciego.

Lubo coroczna według prawa w każdym Mie-
ście powinna być Magistratu elekcya, prze-
cież gdy czas nie bywa sposobny do ziechania
częstokroć ob Majores legalitates idzie w pro-
longacyą. Ale kiedy mi zły nierząd Magi-
stratu, y kollizya między niemi nie zwyczay-
na y nie praktykowana insonuit aures,
dla którey koniecznie ziechać musiałem, prze-
to według zwyczaiu przystępuię naprzód do
wysłuchania Rachunków Szafarza z wszel-
kich percept y Expens, które w Imię
Pańskie zaczynam.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 213,
        "pagina": "fol. 107v",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Grzegorz Pilaszkiewicz] / [Szymon Szankiewicz] / [Łukasz Krzeszowski] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Rachunki skarbowe 1752–1753",
        "opis_sprawy": "Percepta za lata 1752–1753 (Summa Glis Percepty 2435 zł 14 gr): 12 sympel (za rezydencji Pilaszkiewicza 3 po 89.23, Szymona Szankiewicza 3 po 93.6, Łukasza Krzeszowskiego 6 po 93.6), pogłówne chrześcijańskie za 2 raty (302.27 i 291.16), pogłówne od Żydów za 2 raty (511 zł 4 gr) oraz 40 zł na puszkarskie, prowent ratuszny za 5 kwartałów (75 zł), jatki rzeźników (32 zł), zaciągnięty dług (42 zł) i remanent (32 zł 24 gr).",
        "kwoty_i_podatki": "Summa Glis Percepty: 2435 zł 14 gr",
        "transkrypcja": """Percepta Pieniędzy Uchwalonych Sympel,
Pogłownego y innych prowentów Mieyskich.      Złote | Gr
Za Rezydencyi Sł. Pilaszkiewicza stanęła u-
  chwała na Sympel trzy a fl 89 gr 23 przed
  przeszłą elekcyą, która że w przeszły nie
  weszła Rachunek z racyi że nie wybra-
  na była, w teraźnieyszy includit .........   269 |  9
Za Rezydencyi Sł. Szymona Szankiewicza sta-
  nęła uchwała na Sympel trzy a fl 93 gr 6 iedna 279 | 18
Za Rezydencyi Sł. Łukasza Krzeszowskiego
  uchwała na Sympel sześć stanęła a fl 93 gr 6 559 |  6
Pro ratha 7bris 1752 Uchwalono pogłównego
  według Regestrów .........................   302 | 27
Pro ratha Martij 1753 Uchwalono tegoż po-
  głównego ..................................   291 | 16
Od Żydów na też rathy accepit pogłównego
  na iedną po fl 255 gr 17 Summa ............   511 |  4
Od tychże za Puszkarskie accepit ...........    40 |  -
z Prowentów ratusza za kwartałów pięć
  do S. Jana 1753 accepit ...................    75 |  -
z Jatek od Rzeźników pro simili tempore .....    32 |  -
Długu zaciągnionego po przeszłey elekcyi ...    42 |  -
Remanentem podano po przeszłey elekcyi ......    32 | 24
                      Summa Glis Percepty ...  2435 | 14.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 214,
        "pagina": "fol. 108r",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Deputat na Trybunał] / [Pisarz Trybunału Zamojskiego] / [Sługa Miejski]",
        "kategoria": "Rachunki skarbowe 1752–1753",
        "opis_sprawy": "Pierwsza karta Expensy za lata 1752–1753 (1mum Latt Expensy 1932 zł 6 gr): pogłówne za 2 raty (1022 zł), granatierzy za 12 miesięcy (97 zł), parkanowe 1753 (200 zł), puszkarze za 4 kwartały (120 zł), deputat na Trybunał (60 zł), pisarz trybunalski (13 zł 10 gr), fury do Suchyniowa (60 zł 21 gr), kamienie młyńskie do młyna miejskiego i grzebienia (16 zł 15 gr), słudze miejskiemu (45 zł 16 gr).",
        "kwoty_i_podatki": "1mum Latt Expensy: 1932 zł 6 gr",
        "transkrypcja": """Expensa                                      Złote | Gr
Pogłownego pro Ratha 7br. 1752 et pro ratha
  Martij 1753 według kwitów zapłacono fl ...  1022 |  -
Za pieniążków pogłównianych 24 zapłacono .....    - | 24
Porcyi Granadyerskich za miesięcy 12 pro 9br
  et 10br in 1752, Jan. Febr. Mar. et Apr. 1753 97 |  -
Parkanowego oddano za kwitem pro 1753 ........   200 |  -
Puszkarzom za kwartałów 4 includendo Joannis
  Anni 1753 ..................................   120 |  -
Exekucyi o toż Puszkarskie .................    20 | 28
Deputatowi Trybunalskiemu za cztery kadencye
  includendo Ascensionis 1753 ................    60 |  -
Pisarzowi Trybunalskiemu pro 1752 ..........    13 | 10
Na exekucye o różne podatki oraz wygania-
  iącym na Fury etc. .........................    43 |  9
Za Fury do Suchyniowa y w mieyskich potrzeb. .    60 | 21
Na drogę iadącym po kamienie Młyńskie do
  Młynów Mieyskiego y Grzebienia .............    16 | 15
Kursorom w rożnych potrzebach ...............    20 |  8
Na drogi z podatkami y do Zamościa w miey-
  skim interessie ............................    29 | 10
Słudze Mieyskiemu na barwę, chusty, buty
  y wikt, Suchedni ...........................    45 | 16
Konsolacyi pospólstwu przy schadzkach y zda-
  waniu rezydencyi ...........................    14 |  4
Na rewizyą Skarbową 1752 w Okresie expensy .    24 | 22
Na przechodzących Żołnierzy expensy ........    33 | 12
Konsolacyi dla Burmistrzów za Rok ..........     8 |  -
Na honoraria rożnym IchMciom ...............    73 | 29
                        1mum Latt Expensy ...  1932 |  6.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 215,
        "pagina": "fol. 108v",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Laskowski] / [Pisarz Miejski] / [Deputat na Trybunał] / [Jasperski / Gasperski]",
        "kategoria": "Rachunki skarbowe 1752–1753",
        "opis_sprawy": "Druga karta Expensy za lata 1752–1753 (Latus Expensy 2270 zł 10 gr): m.in. manifest do Lublina przeciwko chorągwi (7 zł 10 gr), żelazo i robota koło haków do szubienicy i skubli do więzienia (4 zł 26 gr), JP Laskowskiemu z punktami ordynacji (1 zł 16 gr), pensja pisarza miejskiego (32 zł), spłata długu JP Jasperskiemu (79 zł) i córce (12 zł 22 gr), decessy z sympel i pogłównego (75 zł 5 gr).",
        "kwoty_i_podatki": "Transport: 1932 zł 6 gr; Latus Expensy: 2270 zł 10 gr",
        "transkrypcja": """Dalsza Expens                                Złote | Gr
                          Transport Lateris .  1932 |  6
Szafarzom za fatygę konsolacyi ...............    14 | 23
Na pogrzeb dla ubogich ......................     3 | 26
Woźnemu z pozwami ............................     3 |  -
Za papier na Mieyską potrzebę ................     3 |  9
Chyclom przez Miasto przechodzącym ...........     - | 24
Za proch na Boże Ciało y Wielkanoc ...........     6 | 16
Czynszu z łąki mieyskiey y za robotnika ......     5 | 11
Na młocków do Tatar ..........................     7 | 22
z Manifestem do Lublina przeciwko chorągwi ...     7 | 10
Przystawcy do ładunku z ludźmi ...............     2 | 14
Za żelazo y robotę koło haków do Szubienice
  y skubli do więzienia ......................     4 | 26
Za trzusło w zagrabieniu zginione ............     1 |  -
Prowizyi od pieniędzy ........................     2 | 10
Dołożono do narzucenia na kurczęta ...........     - | 15
JP Laskowskiemu z punktami ordynacyi .........     1 | 16
Pisarzowi Mieyskiemu przy nastaniu ...........     4 |  -
Na wotywę ....................................     4 | 15
P. Deputatowi przy oddawaniu pogłównego
  na honorarium ..............................    16 | 24
Kwitowego temuż P. Deputowi ..................    16 |  -
Pisarzowi Mieyskiemu do naznaczoney Solucyi
  melioracyi .................................    32 |  -
Długu dawnego JP [Gasperskiemu? / Jasperskiemu?] 79 |  -
Długu dawnego [Apteli?] Córce ................    12 | 22
Decessu z przeszłego Remanentu ...............    32 | 24
Decessu z teraźnieyszych Uchwalonych Sympel
  y pogłównego ...............................    75 |  5
                              Latus Expensy .  2270 | 10.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 216,
        "pagina": "fol. 109r",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Szymon Marszałkowski] / [Szymon Szankiewicz] / [Łukasz Krzeszowski] / [Antoni Tokarczyk] / [Antoni Petrykowski] / [Marcin Morelowski] / [Marcin Jodłowski]",
        "kategoria": "Elekcja Magistratu 1 IX 1753",
        "opis_sprawy": "Zamknięcie Expensy za 1752–1753 (Summa Expensy Glis 2414 zł 26 gr, reszta przy szafarzach 21 zł 11 gr 2 szel.) oraz Elekcja z 1 września 1753 r.: wobec braku ludzi w mieście potwierdzono dotychczasowych urzędników (wójt Szymon Marszałkowski, burmistrze Szymon Szankiewicz, Łukasz Krzeszowski, Antoni Tokarczyk, Antoni Petrykowski), deputatem wybrano Marcina Morelowskiego, a pisarzem Urodzonego Marcina Jodłowskiego.",
        "kwoty_i_podatki": "Transport: 2270 zł 10 gr; Remanent na ludziach: 107 zł 4 gr + 21 zł 4 gr + 16 zł; Summa Expensy Glis: 2414 zł 26 gr; Przy szafarzach: 21 zł 11 gr 2 szel.",
        "transkrypcja": """Dalsza Expens                                Złote | Gr
                          Transport Lateris .  2270 | 10
Remanet u Awnera ratusznego z Łaźnika ........    16 |  -
Remanet na ludziach z uchwalonych sympel te-
  raźnieyszych ...............................   107 |  4
Remanet pogłównego z teraźnieyszych uchwał ...    21 |  4
                         Summa Expensy Glis .  2414 | 26
          Zostaie przy Szafarzach p futuro Calculo 21 | 11. 2

Po zakończonych tedy Rachunkach y wysłuchaney przy
konwokacyi wszystkich mieszczan y Przedmieszczan de
Spiritu Sancto wotywie, solita praxi do elekcyi no-
wego Magistratu przystąpiłem, a tak per vota ci są
zgodnie na Urzędy obrani, Jako na Urząd:
  Wóytowski: Sł. Szymon Marszałkowski.
  Na urząd Burmistrzowski:
    Sł. Szymon Szankiewicz
    Sł. Łukasz Krzeszowski
    Sł. Antoni Tokarczyk
    Sł. Antoni Petrykowski.
  Na Deputacyą: Sł. Marcin Morelowski.
  Na Pisarstwo Mieyskie: Urodzony Marcin Jodłowski.
  Na Szafarstwo: Sł. [puste miejsce]

Którzy zaraz in facie Totius Communitatis solita pra-
xi ad Imaginem Crucifixi Domini Nostri Jesu Christi
według opisaney w Saxonie Rothę przysięgę wykonali.
A że tak upadło w ludzi Miasto Kraśnik, że tych samych
Burmistrzów y Wóyta Mieszczanie y Przedmieszczanie
zgromadzeni na teraźnieyszey Elekcyi potwierdzić
musieli, przeto tychże samych obranych Panów
Urzędników przestrzegam y serio napominam...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 217,
        "pagina": "fol. 109v",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki] / [Marcin Jodłowski]",
        "kategoria": "Ordynacja i podpis 1 IX 1753",
        "opis_sprawy": "Ordynacja z 1 IX 1753 r.: napomnienie urzędników przeciwko pijaństwu i zasiadaniu z prostakami do kufla, obrona prawdziwych sierot i wdów ('ale nie pijących'), nakaz czytania Saxona przez pisarza miejskiego (Marcina Jodłowskiego) dwa razy w tygodniu po dwie godziny na prywatnej sesji dla wyrozumienia prawa oraz poszanowania świąt i niedziel; podpis F. Dzierżanowski ŁZL BZ m.p.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """...aby takiemi Niehukami iakiemi się in tractu funkcyi swoich
pokazali być zaprzestali, po szalonemu nie sądzili,
oraz iak sądzić y kogo kiedykolwiek poznali, swoie Urzędy
szanowali, z podleyszemi do Kufla nie zasiadali, w rzeć
się z niemi alias w poufałość y konfidencyą czyli pobra-
tyństwo nie wdawali, kolegów swoich szanowali, Sądzić
żadnego nie ważyli się, iako wyraźne uczy prawo, że Par
super parem non habet potestatem, defekta iednak
ktoregokolwiek y wszelkie nieprzystoyne akcye notowali,
y o nie ubi de jure venerit rozsądzili się, boiaźń Boską,
trzeźwość, w sądzeniu spraw pilność, y prędką akce-
leracyą zachowali, w protellacye na wyciągnienie ko-
sztów y wyniszczenie z fortuny nie puszczali, Sierot
prawdziwych y Wdów / ale nie pijących / według możno-
ści bronili y protekcyą dawali, wszelkiey w mieście
y po Przedmieściach swywoli upatrowali, niedopu-
szczali y za nią karali, oraz cokolwiek się tyczy Inte-
ressów boni ordinis sacrosancte obserwowali, y do
exekucyi przyprowadzali. Sakson czyli porządek
Prawa, dwa razy w tydzień uczyniwszy sobie pry-
watną Sessyą, Pisarzowi Mieyskiemu przez dwie
godzin powoli dla dobrego wyrozumienia czytać
naznaczyli y co czytać będzie pilnie y uważnie
słuchali, na ostatek Świąt uroczystych y Niedzieli
osobliwie iak się pod czas żniw trafia nie gwałcili;
a gdy te wszystkie przestrogi będą prae oculis y con-
tinuo w myśli y uczynku praesentes, y żadna skażi-
telność na żadnego nie pokaże się, Pan Bóg wzaiem-
nie wszelkie actus pobłogosławi.

                    F. Dzierżanowski ŁZL BZ m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 218,
        "pagina": "fol. 110r",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Michał Matuszkowicz] / [Janowa Firzerowa] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Wdowa Wolakowa] / [Jakub Ślusarz] / [Maciej Dryga] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Jan Przecławski] / [Antoni Kawęcki] / [Wdowa Latosiewiczowa] / [Adam Łożoniak] / [Łukasz Krzeszowski] / [Wawrzyniec Łożoniak] / [Jan Okoń] / [Wojciech Stachowicz] / [Marcin Kwiatkowski] / [Maciejowa Bryczkowa] / [Michał Łożoniak] / [Kazimierz Słomkowski] / [Kazimierz Młynarski] / [Wojciech Wilczek] / [Franciszek Barankiewicz] / [Antoni Połokowicz] / [Jan Kępa] / [Antoni Kępa] / [Wojciech Połokowicz] / [Adam Zandel] / [Wdowa Puczyńska] / [Augustyn Piasecki] / [Wdowa Rachoniowa] / [Andrzejowa Bogucina] / [Maciej Kępa] / [Wojciech Frankiewicz] / [Walenty Jorgiel] / [Tomasz Krasowski] / [Antoni Suliczyński] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Franciszek Panczyk] / [Andrzej Połokowicz] / [Andrzejowa Jardzykowa] / [Andrzejowa Keykowa] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Andrzej Kępa] / [Maciej Walaszczyński] / [Wdowa Sadowska] / [Antoni Kołton] / [Grzegorz Pilaszkiewicz]",
        "kategoria": "Sympla 1753",
        "opis_sprawy": "Pierwsza strona Sympli z września 1753 r. (Miasto Kraśnik) w układzie dwukolumnowym: Kolumna 1 (26 pozycji, 1mum Latus 7 zł 16 gr) oraz Kolumna 2 (26 pozycji, 2dum Latus 10 zł 10 gr).",
        "kwoty_i_podatki": "Kolumna 1 (1mum Latus): 7 zł 16 gr; Kolumna 2 (2dum Latus): 10 zł 10 gr",
        "transkrypcja": """Sympla noviter uchwalona przez nowo obrany Ma-
gistrat y poprzysiężonych taxatorów na Mieyskie potrzeby.

[KOLUMNA 1: Miasto Kraśnik]         Zł | Gr   [KOLUMNA 2: Miasto Kraśnik cd.]  Zł | Gr
Michał Matuszkowicz ...............  - |  6   Antoni Połokowicz ...............  - | 15
Janowa Firzerowa ..................  - |  3   Jan Kępa ........................  - | 20
Stanisław Zdyb ....................  - | 12   Antoni Kępa .....................  1 | 10
Jan Zdyb ..........................  - |  5   Woyciech Połokowicz .............  - | 20
Antoni Zanieski ...................  - |  6   Adam Zandel .....................  - | 20
Wdowa Wolakowa ....................  - |  2   Wdowa Puczyńska .................  - |  3
Jakub Ślusarz .....................  - |  8   Augustyn Piasecki ...............  - | 12
Maciey Dryga ......................  - | 20   Wdowa Rachoniowa ................  - |  8
Piotr Połokowicz ..................  - |  8   Andrzeiowa Bogucina .............  - |  4
Antoni Latosiewicz ................  - | 10   Maciey Kępa .....................  - |  6
Jan Przecławski ...................  - | 15   Woyciech Frankiewicz ............  - |  8
Antoni Kawęcki ....................  - |  5   Walenty Jorgiel .................  - |  8
Wdowa Latosiewiczowa (1) ..........  - |  3   Tomasz Krasowski ................  - |  8
Wdowa Latosiewiczowa (2) ..........  - |  6   Antoni Suliczyński ..............  - |  8
Adam Łożoniak .....................  - |  6   Balcer Kacimirski ...............  - | 15
Łukasz Krzeszowski ................  - |  -   Kazimierz Pilaszkiewicz .........  - | 15
Wawrzyniec Łożoniak ...............  - |  8   Franciszek Panczyk ..............  - |  6
Jan Okoń ..........................  - |  6   Andrzey Połokowicz ..............  - |  3
Woyciech Stachowicz ...............  - | 12   Andrzeiowa Jardzykowa ...........  - | 15
Marcin Kwiatkowski ................  - | 12   Andrzeiowa Keykowa ..............  - | 15
Macieiowa Bryczkowa ...............  - | 10   Marcin Morel ....................  - |  9
Michał Łożoniak ...................  - |  6   Antoni Pilaszkiewicz ............  - |  4
Kazimierz Słomkowski ..............  1 | 10   Andrzey Kępa ....................  - |  3
Kazimierz Młynarski Szafarz .......  - |  -   Maciey Walaszczyński ............  - |  3
Woyciech Wilczek ..................  - | 10   Wdowa Sadowska ..................  - | 10
Fran. Barankiewicz ................  - |  9   Antoni Kołton ...................  - |  6
                                              Grzegorz Pilaszkiewicz ..........  1 |  -
                        1mum Latus . 7 | 16.                        2dum Latus . 10 | 10.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 219,
        "pagina": "fol. 110v",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa wdowa] / [Wojciech Grządka] / [Piotr Kilianek] / [Paweł Bieniek] / [Bartłomiej Łapka] / [Mateusz Rymarczyk] / [Andrzej Piotrowczyk] / [Andrzej Jeś] / [Tomasz Nowak] / [Antoni Pyzik] / [Józef Jardzyk] / [Andrzej Tokarczyk] / [Maciej Taraszkiewicz] / [Wojciech Tokarz] / [Jan Laganka] / [Maciej Łapka] / [Jakub Jaczniak] / [Kazimierz Tokarski] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Ćwieka] / [Mikołaj Nowak] / [Pawłowa Tokarzowa] / [Wdowa Wiatrkowa] / [Wojciech Drąg] / [Jakub Bielecki] / [Łukasz Pełka] / [Joachim Karabacz] / [Antoni Tokarz] / [Piotr Tokarz] / [Kazimierzowa Tokarzowa] / [Błażej Rępniak] / [Wojciech Kosatka] / [Andrzej Jajczyk] / [Marcin Jajczyk] / [Jan Garczyński] / [Jakub Pyzik] / [Wojciech Troyczak] / [Józef Troyczak] / [Jan Czelej] / [Wojciech Pełka] / [Bartek Czelej] / [Maciej Decyk] / [Maciej Łysak] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Bartosz Kilianek] / [Wawrzyniec Starobrat] / [Tomaszowa Rachoniowa] / [Kazimierz Ćwieka] / [Szymon Marzec] / [Marcin Madejczyk] / [Stanisław Rodzenek] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Wojciech Zięba] / [Augustyn Piotrowczyk] / [Maciej Piotrowczyk] / [Maciej Rymarczyk] / [Marcin Rymarczyk] / [Szymon Kołton] / [Józef Laska] / [Bartosz Rzadkowski] / [Andrzej Rzadkowski]",
        "kategoria": "Sympla 1753",
        "opis_sprawy": "Druga strona Sympli z września 1753 r. w układzie dwukolumnowym: Kolumna 1 (Przedmieście Piasek — 34 pozycje, 3tium Latus 21 zł 17 gr) oraz Kolumna 2 (dokończenie Piasku i Przedmieście Zarzecze — 33 pozycje, 4tum Latt 19 zł 2 gr).",
        "kwoty_i_podatki": "Kolumna 1 (3tium Latus): 21 zł 17 gr; Kolumna 2 (4tum Latt): 19 zł 2 gr",
        "transkrypcja": """[KOLUMNA 1: Przedmieście Piasek]     Zł | Gr   [KOLUMNA 2: Piasek cd., Zarzecze]  Zł | Gr
Paweł Tkaczyk .....................  - | 15   Błażey Rępniak ....................  - | 18
Stanisław Wolak ...................  1 |  3   Woyciech Kosatka ..................  - | 10
Antonikowa wdowa ..................  - | 15   Andrzey Jayczyk ...................  - | 10
Woyciech Grządka ..................  - | 15   Marcin Jayczyk ....................  - | 10
Piotr Kilianek ....................  - | 20   Jan Garczyński ....................  - | 18
Paweł Bieniek .....................  - | 20   Jakub Pyzik .......................  - | 15
Bartłomiey Łapka ..................  - | 15   Woyciech Troyczak .................  - |  9
Mateusz Rymarczyk .................  - | 23   Józef Troyczak ....................  - | 24
Andrzey Piotrowczyk ...............  - | 25   Jan Czeley ........................  - | 10
Andrzey Jeś .......................  - | 19   Woyciech Pełka ....................  - | 15
Tomasz Nowak ......................  - |  9   Zarzycze
Antoni Pyzik ......................  - | 10   Bartek Czeley .....................  - | 18
Józef Jardzyk .....................  - | 23   Maciey Decyk ......................  - | 14
Andrzey Tokarczyk .................  - | 10   Maciey Łysak ......................  - | 15
Maciey Taraszkiewicz ..............  - |  7   Grzegorz Jardzyk ..................  - | 20
Woyciech Tokarz ...................  - | 24   Jan Wiatrek .......................  - | 18
Jan Lagana ........................  - | 18   Bartosz Kilianek ..................  - | 10
Maciey Łapka ......................  1 |  3   Wawrzyniec Starobrat ..............  - | 28
Jakub Jaczniak ....................  - | 18   Tomaszowa Rachoniowa ..............  - | 15
Kazimierz Tokarski ................  - | 15   Kazimierz Ćwieka ..................  - | 18
Marcin Zdyb .......................  - | 22   Szymon Marzec .....................  - |  9
Jan Jayczyk .......................  - | 29   Marcin Madeyczyk ..................  - | 10
Maciey Czeley .....................  - | 10   Stanisław Rodzenek ................  - | 18
Woyciech Ćwieka ...................  - | 19   Stanisław Kilianek ................  - | 15
Mikołay Nowak .....................  - | 20   Piotr Rodzenek ....................  - | 18
Pawłowa Tokarzowa .................  - | 15   Woyciech Zięba ....................  - | 17
Wdowa Wiatrkowa ...................  - | 15   Aug. Piotrowczyk ..................  - | 23
Woyciech Drąg .....................  - | 15   Maciey Piotrowczyk ................  - | 22
Jakub Bielecki ....................  - | 10   Maciey Rymarczyk ..................  - | 23
Łukasz Pełka ......................  - | 20   Marcin Rymarczyk ..................  - | 14
Joachim Karabacz ..................  - |  9   Szymon Kołton .....................  - | 20
Antoni Tokarz .....................  - | 28   Józef Laska .......................  - | 18
Piotr Tokarz ......................  - | 10   Bartosz Rzadkowski ................  - | 12
Kazimierzowa Tokarzowa ............  - | 20   Andrzey Rzadkowski ................  - | 26
                       3tium Latus . 21 | 17.                         4tum Latt . 19 |  2.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 220,
        "pagina": "fol. 111r",
        "data_rok": "1753",
        "osoby_i_podmioty": "[Sebastyan Kozak] / [Andrzej Rymarczyk] / [Józef Olichowski] / [Wdowa Łysakowa] / [Wdowa Dubajowa] / [Sobek Dubajczyk] / [Wdowa Grzączyna] / [Grzegorz Grządka] / [Grzegorz Kowal] / [Mikołaj Biegaj] / [Sebastyan Piotrowski] / [Wdowa Biegajowa] / [Stach Wójcik] / [Krzysztof Czelej] / [Józefowa Jardzykowa] / [Wojciech Koza] / [Wojciech Kępa] / [Wawrzyniec Biegaj] / [Stanisław Bryśkiewicz] / [Marcin Koza] / [Jan Orzust] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Wdowa Michotowa] / [Szymon Rzionek] / [Tomaszowa Kępina] / [Tomasz Młynarczyk] / [Jakub Rzadkowski] / [Krzysztof Grzymek] / [Antoni Troyczak] / [Wdowa Grzymkowa] / [Matyasz Strażnik] / [Antoni Tokarz] / [Jan Szubartowski] / [Krzysztof Rupak] / [Antoni Wilczek] / [Jakub Latosiewicz] / [Józef Gąska] / [Bartosz Zdyb] / [Jan Ćwieka] / [Maciej Wilczek] / [Wojciech Wardęga] / [Jakub Zimniak] / [Grzegorz Wolak] / [Błażej Furman] / [Wojciech Bus] / [Maciej Ćwieka] / [Józef Koza] / [Świetlicka wdowa] / [Szymon Krzeszowski] / [Marcinowa Ćwiekowa] / [Łukasz Macąb] / [Bogucina wdowa] / [Antoni Zdybik] / [Mikołaj Kawka] / [Wojciech Bieniakowski] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1753",
        "opis_sprawy": "Zakończenie Sympli z września 1753 r.: Kolumna 1 (Zarzecze cd. i Góry y Podlesie — 30 pozycji, 5tum Latt 17 zł 16 gr), Kolumna 2 (Góry y Podlesie cd. — 26 pozycji, 6tum Latt 13 zł 11 gr) oraz Kompozycja łączna 6 części na Summa Glis Symplów 89 zł 12 gr (słownie: Ośmdziesiąt dziewięć złotych gr dwanaście), podpis Dzierżanowski ŁZL BZ.",
        "kwoty_i_podatki": "5tum Latt: 17 zł 16 gr; 6tum Latt: 13 zł 11 gr; Summa Glis Symplów 1753 r.: 89 zł 12 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry]       Zł | Gr   [KOLUMNA 2: Góry y Podlesie cd.]  Zł | Gr
Sebestyan Kozak ...................  - | 18   Wdowa Grzymkowa ...................  - | 15
Andrzey Rymarczyk .................  - | 19   Matyasz Strażnik ..................  - | 20
Józef Olichowski ..................  - | 18   Antoni Tokarz .....................  - |  -
Wdowa Łysakowa ....................  - | 15   Jan Szubartowski ..................  - |  5
Wdowa Dubayowa ....................  - | 18   Krzysztof Rupak ...................  - | 24
Sobek Dubayczyk ...................  - |  8   Antoni Wilczek ....................  - | 25
Wdowa Grzączyna ...................  - | 16   Jakub Latosiewicz .................  - | 15
Grzegorz Grządka ..................  - |  -   Józef Gąska .......................  1 |  -
Grzegorz Kowal ....................  - | 14   Bartosz Zdyb ......................  - |  8
Mikołay Biegay ....................  1 |  -   Jan Ćwieka ........................  1 |  -
Sebestyan Piotrowski ..............  - | 15   Maciey Wilczek ....................  - | 24
Wdowa Biegaiowa ...................  - | 18   Woyciech Wardęga ..................  - |  8
Stach Wóycik ......................  - | 18   Jakub Zimniak .....................  - | 12
Krzysztof Czeley ..................  - | 15   Grzegorz Wolak ....................  - |  8
Józefowa Jardzykowa ...............  - | 20   Błażey Furman .....................  - | 10
Woyciech Koza .....................  - | 18   Woyciech Bus ......................  1 |  6
Woyciech Kępa .....................  - | 15   Maciey Ćwieka .....................  - | 10
Wawrzyniec Biegay .................  - | 18   Józef Koza ........................  - |  6
Stanisław Bryśkiewicz .............  - | 10   Świetlicka wdowa ..................  - |  6
Marcin Koza .......................  - | 18   Szymon Krzeszowski ................  - | 20
Jan Orzust ........................  - | 18   Marcinowa Ćwiekowa ................  - | 13
Maciey Młynarczyk .................  - | 18   Łukasz Macąb ......................  - |  6
Stanisł. Piotrowczyk ..............  - | 18   Bogucina wdowa ....................  - |  6
Góry y Podlesie                                Antoni Zdybik .....................  1 |  5
Wdowa Michotowa ...................  - | 15   Mikołay Kawka .....................  - | 18
Szymon Rzionek ....................  - | 16   Woyciech Bieniakowski .............  - |  6
Tomaszowa Kępina ..................  1 | 20                        6tum Latt .. 13 | 11.
Tomasz Młynarczyk .................  - | 20
Jakub Rzadkowski ..................  - | 15   Compon.:
Krzysztof Grzymek .................  - | 15     1mum Latus ......................  7 | 16
Antoni Troyczak ...................  1 | 10     2dum Latus ...................... 10 | 10
                        5tum Latt .. 17 | 16     3tium Latus ..................... 21 | 17
                                                 4tum Latus ...................... 19 |  2
                                                 5tum Latus ...................... 17 | 16
                                                 6tum Latus ...................... 13 | 11
                                              Summa Glis Symplów ................. 89 | 12.
Tę Symplę ośmdziesiąt dziewięć zł gr dwanaście wynosiącą podpisuię
                                              Dzierżanowski ŁZL BZ.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 221,
        "pagina": "fol. 111v",
        "data_rok": "1755",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Komisja śledcza 5 V 1755",
        "opis_sprawy": "Akt z 5 maja 1755 r. spisany w następstwie ustawicznych suplik mieszczan i przedmieszczan o wielkie krzywdy czynione przez urząd: rewizja regestrów wykazała 3839 zł 27 gr 2 szel. percepty, 3058 zł 13 gr 2 szel. expensy, 205 zł 18 gr retentów oraz aż 575 zł 26 gr brakującej gotówki ('tak że nec vestigium summy utraconey').",
        "kwoty_i_podatki": "Percepta: 3839 zł 27 gr 2 szel.; Expensa: 3058 zł 13 gr 2 szel.; Retenta: 205 zł 18 gr; Niedobór gotówki: 575 zł 26 gr",
        "transkrypcja": """Działo się w Kraśniku Dnia piątego
miesiąca Maia Roku Pańskiego Ty-
siącznego Siedmsetnego Pięćdziesiątego piątego.

Na ustawiczne suppliki y skargi od Mieszczanów
y Przedmieszczanów do mnie zachodzące, o wielkie
krzywdy przez Urząd Kraśnicki poczynione, gdy
prawie przymuszony Ich prośbami do obrania
nowego Magistratu ziechać musiałem, naypierwey
do rachunków anteelekcyonalnych z wszelkich
Percept y expens Publicznych y prywatnych
Mieyskich z Exaktorami niżey wyrażonemi
przystąpiłem, z których doskonale przeyrza-
nych Regestrów, ponieważ wszystkiey z Sym-
pel percepty laudo publico do wybrania na-
znaczoney Trzy tysiące ośmset trzydzieści
dziewięć złotych groszy dwadzieścia siedm y
szelągów dwa pokazało się, a z tych expensy
Trzy tysiące pięćdziesiąt ośm złotych groszy trzy-
naście y szelągów dwa, Retentów u rożnych lu-
dzi przez niedbalstwo Urzędników Dwieście pięć
złotych groszy ośmnaście ieszcze niewybranych,
a gotowych pieniędzy cale niestaiących Pięćset
siedmdziesiąt pięć złotych y groszy Dwadzieścia
sześć, tak że nec vestigium summy utraconey.
Przeto nietylko Urząd, ale y Exaktorowie...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 222,
        "pagina": "fol. 112r",
        "data_rok": "1755",
        "osoby_i_podmioty": "[Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja śledcza 5 V 1755",
        "opis_sprawy": "Dokończenie dekretu z 5 maja 1755 r.: zawieszenie elekcji Magistratu przez komisarza F. Dzierżanowskiego i nakaz wiernego przepisania regestrów na czysto (munde) wraz z retentami i decesami bez najmniejszego fałszu do czasu ponownego przyjazdu; dolna część karty czysta z drobnymi próbami pióra.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """...żeby na nagłe rachunków słuchanie żadney nie mieli racyi
y pro gravamine nie uznali, tę Elekcyą Magistratu
gdy mię większa gdzie indziey ziechania zachodzi lega-
litas suspenduię, a captato tempore ziechać na nię
deklaruię, surowo przykazuiąc ażeby przez ten
czas o iak naydoskonalsze a sprawiedliwe starali się
Regestra munde przepisane, retenta y decessa
wiernie skonnotowane, przy których weryfikacyi
aby się naymnieyszy fałsz nie pokazał przestrzegam.

                    F. Dzierżanowski ŁZL""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 223,
        "pagina": "fol. 112v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Krzywiński] / [Stanisław Bryśkiewicz] / [Łukasz Krzeszowski] / [Szymon Szankiewicz] / [Antoni Petrykowski] / [Antoni Tokarz]",
        "kategoria": "Komisja elekcyjna 9 V 1757",
        "opis_sprawy": "Akt z 9 maja 1757 r. wykonujący dwuletni dekret z 5 V 1755 r. w sprawie skorygowania rachunków z lat 1753–1755 spisanych przez dawnego pisarza miejskiego Krzywińskiego, teraz przy udziale pisarza Stanisława Bryśkiewicza; pierwsza strona Percepty (Latus facit 2508 zł 25 gr 2 szel.): remanenty, symple z lat 1753–1756 za rezydencji Łukasza Krzeszowskiego, Szymona Szankiewicza, Antoniego Petrykowskiego i Antoniego Tokarza (2056 zł 6 gr), prowent ratuszny i brukowe.",
        "kwoty_i_podatki": "Remanenta: 165 zł 19 gr 2 szel.; Symple 1753–1756: 2056 zł 6 gr; Prowent ratuszny: 160 zł; Brukowe: 120 zł; Latus facit: 2508 zł 25 gr 2 szel.",
        "transkrypcja": """Działo się w Kraśniku dnia Dziewiątego
Miesiąca Maja Roku Pańskiego Tysią-
cznego Siedmsetnego Pięćdziesiątego siódmego.

Dwuletni do Skutku przyprowadzaiąc Dekret d. 5 Maij A. 1755 na-
pisany, ażeby niedoskonałe rachunki od Roku 1753 do Roku
1755 przez Pana Krzywińskiego na ten czas Pisarza
Mieyskiego iako naylepiey były wykorygowane, do nich
naypierwey przed Elekcyą Nowego Magistratu przystę-
puię, y od Sł. Bryśkiewicza Pisarza Mieyskiego który
y za siebie do dnia dzisieyszego y za Pana Krzywińskiego
z lat dawnieyszych tey pracy podiął się, Regestra wszelkich
Percept y expens odbieram y w Imię Pańskie zaczynam.

Percepta Pieniędzy                          Złote | Gr | Sz
Po przeszłey elekcyi remanentu zostało z Ra-
  tusza u Awnera fl 16, z Uchwał Symplowych
  fl 107 gr 4, z Uchwał pogłównego fl 21 gr 4,
  Szafarze zostali winni fl 21 gr 11 sz. 2 ...  165 | 19 | 2
[Symplowych uchwał:]
  1753 d. 6 7br. Sł. Krzeszowskiego na Sympel
    nro 6 a fl 89 gr 12 ......................  536 | 12 | -
  1754 d. 6 Junij Sł. Szankiewicza na Symplę
    iednę fl 89 gr 12 ........................   89 | 12 | -
  It. eod. d. 14 9br. Sł. Krzeszowskiego na
    sympel nro 6 a fl 89 gr 12 ...............  536 | 12 | -
  1756 d. 23 Febr. Sł. Petrykowskiego na Sympel
    n. 5 .....................................  447 |  - | -
  It. eod. d. 15 Maij Sł. Tegoż na Sympel dwie  178 | 24 | -
  It. eod. d. 10 9br. Sł. Tokarza na Sympel 3   268 |  6 | -
  [Suma sympel: 2056 zł 6 gr]
Prowentu Ratusza od S. Jana 1753 ad S. Jana
  1757 per fl 40 .............................  160 |  - | -
Prowentu Brukowego pro simili tempore per fl 30 120 |  - | -
                                Latus facit .  2508 | 25 | 2.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 224,
        "pagina": "fol. 113r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Synagoga / Żydzi Kraśniccy] / [Bartłomiej (pisarz Trybunału)] / [Deputat na Trybunał]",
        "kategoria": "Rachunki skarbowe 1753–1757",
        "opis_sprawy": "Zamknięcie Percepty za lata 1753–1757 (Percepty Summa 7335 zł 29 gr 2 szel. — w tym 8 rat pogłównego chrześcijańskiego 2597 zł 10 gr oraz 8 rat pogłównego od Żydów 2044 zł 16 gr i 96 zł do puszkarskiego) oraz początek Ratio tey Percepty (Lateris Suma 5422 zł 2 gr): 8 rat pogłównego wypłaconych po 511 zł 4 gr (4089 zł 2 gr), granatierzy za 4 lata (388 zł), parkanowe 1756 (200 zł), puszkarskie za 16 kwartałów (480 zł), pisarz trybunalski (40 zł) i deputat na Trybunał (225 zł).",
        "kwoty_i_podatki": "Percepty Summa: 7335 zł 29 gr 2 szel.; Ratio Lateris Suma: 5422 zł 2 gr",
        "transkrypcja": """                                            Złote | Gr | Sz
                          Transport Lateris .  2508 | 25 | 2
Z Jatek od Rzeźników pro simili tempore na
  Rok po fl 24 ...............................   96 |  - | -
[Pogłównego uchwalone:]
  1753 Septembris ............................  317 |  7 | -
  1754 Martij ................................  308 | 10 | -
  Eodem Septembris ...........................  332 | 18 | -
  1755 Martij ................................  319 | 13 | -
  Eodem Septembris ...........................  330 |  9 | -
  1756 Martij ................................  332 | 20 | -
  Eodem Septembris ...........................  333 |  8 | -
  1757 Martij ................................  315 | 25 | -
  [Suma pogłównego chrześcijańskiego: 2597 zł 10 gr]
Od Żydów na toż pogłówne per medium Ta-
  ryffy na ratę na każdą po fl 255 gr 17 ..... 2044 | 16 | -
Od tychże Żydów do Puszkarskiego każdego po
  fl nro 6 więc do kwartałów 16 suma ..........   96 |  - | -
                              Percepty Summa . 7335 | 29 | 2.

Ratio tey Percepty:
Pogłównego za rat ośm to iest a ratha Sep-
  tembris 1753 z ratą marcową 1757 według
  kwitów wypłacono po fl 511 gr 4 ............ 4089 |  2 | -
Granadyerskiey porcyi za lat cztery it. 1754,
  1755, 1756 et 1757 według kwitów wypłacono
  po fl 97 ...................................  388 |  - | -
Parkanowego do Skarbu pro 1756 należącego ...  200 |  - | -
Puszkarskiego za kwartałów 16 a Joannis 1753
  cum Joannis A. 1757 po fl 30 ...............  480 |  - | -
Pisarzowi Trybunalskiemu p 1754, 1755 et 1756
  nad Bartłomiejowe należącey pensyi ex conto
  dni pro ex Synagogi po fl 13. 10 ...........   40 |  - | -
Deputatowi z Miasta tuteyszego na Trybunał
  Zamoyski za kadencyi N. 15 a Conversionis
  1753 cum Conversionis 1757 po fl 15 in Summa  225 |  - | -
                                 Lateris Suma  5422 |  2 | -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 225,
        "pagina": "fol. 113v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Jardzykówna] / [Sługa Miejski] / [Szafarz]",
        "kategoria": "Rachunki skarbowe 1753–1757",
        "opis_sprawy": "Druga karta Expensy za lata 1753–1757 (Latus efficit 6700 zł 26 gr 2 szel.): m.in. egzekucje skarbowe (77 zł 6 gr), honoraria świąteczne (83 zł 22 gr), wydatki na Jardzykównę siedzącą w więzieniu (21 zł 27 gr), naprawę bramy i więzienia (16 zł 11 gr), siekierę zginioną w zastawie (1 zł 8 gr), strawne szafarza po 10 gr na tydzień (69 zł 10 gr), spłatę długów miejskich (271 zł 4 gr) i ściągnięte remanenta (147 zł 27 gr 2 szel.).",
        "kwoty_i_podatki": "Transport: 5422 zł 2 gr; Latus efficit: 6700 zł 26 gr 2 szel.",
        "transkrypcja": """                                            Złote | Gr | Sz
                          Transport Lateris .  5422 |  2 | -
Kwitowego przy pogłównym za ośm rath .........   64 |  - | -
Na honoraria zaś oddaiąc toż pogłówne ......   37 | 15 | -
Do tegoż pogłównego za pien. 12 przy racie ...    1 |  6 | -
Na zieżdzaiących Puszkarzów expens z fur-
  nym y ordynansem ...........................   69 | 21 | -
Na exekucye o Skarbowe y Mieyskie podat-
  ki oraz wyganiaiąc na szarwarki ............   77 |  6 | -
Na podwody w Skarbowych interessach ..........   28 |  9 | -
Na fur pod kamienie do Młyna .................   16 |  3 | -
Na kursory w skarbowey y mieyskiey pot. ......   35 |  6 | -
Na drogi iadąc w potrzebach Miasta ...........   56 |  - | -
Na honoraria świąteczne rożnym ...............   83 | 22 | -
Expensy pod czas przeszłey Elekcyi ...........   30 | 26 | -
Na rewizyą pół y wybieranie czynszów .........   36 | 24 | -
Na konsolacyą dla Pospólstwa przy prze-
  niesieniach rezydencyi etc. ................   44 | 13 | -
Za papier na mieyską potrzebę ................   14 | 12 | -
Na hycle miasto chędożących ..................   14 |  - | -
Na Jardzykównę w Więzieniu siedzącą ..........   21 | 27 | -
Czynszu z zbieraniem z łąki naispy na
  mieyską potrzebę ...........................    8 |  6 | -
Na różnych przeieżdzaiących tak ze skar-
  bu iako y gościnnych .......................   23 | 21 | -
Reparacya bramy y więzienia ..................   16 | 11 | -
Do pieniędzy za sól dołożono .................    3 |  - | -
Do decymalnych similiter .....................    2 | 15 | -
Kwitowego zaś od Seym. .......................    1 |  8 | -
Za siekierę w Zastawie zginioną ..............    1 |  8 | -
Słudze mieyskiemu na barwę buty etc. .........   62 | 11 | -
Temuż strawnego po gr 10 na tydzień ..........   69 | 10 | -
Temuż za mieyskim podatkiem chodząc ..........    - | 11 | -
P. Szafarzowi na melioracyą zasług p fl 24 ...   96 |  - | -
Na pogrzeby Ubogich ..........................   10 | 20 | -
Długu dawno zaciągnionego in defectu
  na rożne mieyskie interesa wypłacono .......  271 |  4 | -
Remanentu przeszłego zostało było fl 165. 19. 2
  na które tylko wybrać mogli ob egestatem
  fl 10 gr 26 więc na decess .................  147 | 27 | 2
                         Latus efficit fl ...  6700 | 26 | 2.""",
        "link_swa": LINK_SWA,
    },
]

assert len(part9_records) == 25

all_records = part8 + part9_records
assert [int(r["nr_skanu"]) for r in all_records] == list(range(1, 226))

out_path = "/home/ubuntu/workspace/Gen/main_data_j28_part9.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordów do {out_path}")
