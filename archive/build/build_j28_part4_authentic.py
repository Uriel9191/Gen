#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part4.json (skany #1-#100 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part3.json", "r", encoding="utf-8") as f:
    part3 = json.load(f)

assert len(part3) == 75

part4_records = [
    {
        "nr_skanu": 76,
        "pagina": "fol. 38r (37/38)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — ordynacja o Ratuszu, pensji pisarza i wagach]",
        "kategoria": "Ordynacja miejska / Ratusz",
        "opis_sprawy": "Dokończenie punktu o prowentach Ratusza z 12 I 1719 r.: kontrakt na 200 zł oraz dwa puste wygony miejskie, pensja pisarza miejskiego 80 zł rocznie (po 20 zł na kwartał), zapłata dla deputata i sługi miejskiego, reparacja dachu i okien Ratusza, przyłączone dochody (solne 60 zł, waga 24 zł, łaniowe 64 zł) oraz zakaz trzymania prywatnych wag powyżej pół kamienia.",
        "kwoty_i_podatki": "Prowent Ratusza: 200 zł; pensja pisarza: 80 zł/rok (20 zł/kwartał); solne: 60 zł; waga: 24 zł; łaniowe: 64 zł",
        "transkrypcja": """dawnym zwyczaiem ma się obracać in Commodum
Magistratu z którego Złotych dwieście Prowentu Ratu-
sza, do tego wynayduie się Rustanków alias Wygonów
dwa, które teraz zasiewaią a Zwierzchności Skarbu Pa[ń]-
skiego tego profitu nie prezentuie. Prowent tedy z
Ratusza y z tych Wygonów ma currere na dalszy
czas za kontraktem Magistratu. Z tego Prowen-
tu Pisarowi Mieyskiemu Pensyi rocznicy Złotych
Ośmdziesiąt, aby sobie co kwartał wybierał po
Złotych Dwadzieścia, a winien dobrego Porządku
w Aktach Mieyskich pod utratą zasług, ieżeliby się
iaki disordo w Xięgach pokazał, co miesiąc na li-
czbę papieru po groszy ośmnaście. Tenże P. Pisarz od
Składek ma bydź wolny względem Pracy y dobrego
in Actis Porządku. Z tegoż Prowentu Ratusznego we-
dług dawnego Postanowienia Pensya iść powinna na
Deputata, iako też Słudze Mieyskiemu czyli iedne-
mu czyli dwiema zapłata. Reszta Prowentu ma się
obracać za Dyspozycyą Sławetnych Wóyta y Rezy-
denta. Reparacyą tegoż Ratusza zalecać się ma Ma-
gistratowi, aby za należytym Dozorem Dach był po-
prawiony y Okna maią przestrzegać, aby Ruinie nie
popadał. Jako zaś według dawnych Komissyi do Ra-
tusza przyłączony był Prowent od Solanów Złotych sześć-
dziesiąt, Od Wagi Złotych Dwadzieścia y Cztery, Ja-
teczne także includitur, Łaniowego Złotych Sześćdzie-
siąt y Cztery, tak y teraz ten Prowent constatur. Po-
nieważ po innych Domach znayduią się wagi, więc
z teraźnieyszą Dyspozycyą takowe zabrane bydź
maią, y żaden większey Wagi nad pół kamienia
mieć niepowinien, którą tylko na Swoie potrzeby
mieć ma, nie ważąc innych przywiezionych Towarów.

Występni iako są Dekretami naszemi karani kto-
rzy naznaczone poeny, Siedzenia wieży y Zapła-
cenia Grzywien, iako Dekreta obloquuntur, tak""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 77,
        "pagina": "fol. 38v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Wawrzyniec Pilaszkiewicz] / [Pinkwas Dawidowicz] / [Krzysztof Mycielski]",
        "kategoria": "Miary miejskie / Długi miejskie",
        "opis_sprawy": "Nakaz wystawienia pod Ratuszem kłody na korce miary lubelskiej, półkorce i ćwierci cechowane herbem Pana Dziedzicznego (nadzór P. Pilaszkiewicza i P. Pisarza). Otwarcie sekcji { DŁUGI MIEYSKIE } z przypomnieniem długu 11 240 zł z 1708 r. i pierwszej pozycji: Pinkwas Dawidowicz (dług z 1706 r. na 1767 zł oraz 606 zł z dekretu Krzysztofa Mycielskiego z 1708 r.).",
        "kwoty_i_podatki": "Długi z 1708 r.: 11240 zł; Pinkwas Dawidowicz: 1767 zł (1706 r.) + 606 zł (1708 r.)",
        "transkrypcja": """w tym zalecamy Sławetnemu Magistratowi, aby
Dekretom kontrawencya niebyła, która ieżeliby subse-
qui miała, ma się w tym Rezydent manifestować.
Znaydował się też w tuteyszym Mieście disOrdo, iż mia-
ry postanowioney na wymierzanie Zbóż niebyło y ka-
żdy według upodobania Swego Miarę miał prywat-
ną: Zalecamy Sławetnemu Magistratowi, aby iako
nayprędzey Kłodę pod Ratuszem na korce miarę Lu-
belską, tudzież na Półkorca y Ćwierć kątę nayprędzey
wystawili. Do wymierzenia zaś Kłody Lubelskiey
naznaczaią się Sławetny P. Pilaszkiewicz y P. Pisarz
a wymierzywszy w Kłodzie Lubelskiey Miarę, maią
tęż Kłodę blachą żelazną obić. Sprawiedliwey
Miary w Saniach do Rynku wyrobionych ma Sła-
wetny Magistrat bez wszelkiey Prywaty doyrzeć
aby Korce, kwarty, byli Sprawiedliwe, z Herbem
Pana Dziedzicznego cechowane.

Aże Długów circa Electionem Anni 1708vi Zostało
Miasto zł 11240. o których przy Elekcyey in Anno
1709no, iako też subsequenter przy Elekcyey in Anno
1711mo et in Ao 1712mo niemasz Mencyi iako są wy-
płacone. Więc teraz z wypłaconych zlikwidowa-
wszy się Miasto, Reszty Długów Specificatur.

DŁUGI MIEYSKIE.
Produkował Starozakonny Pinkwas Dawidowicz
Długu u Miasta Kraśnickiego ab
Anno 1706 na Summę wynoszącą zł 1767. u
Którey Ręką J.W. Jm Dobrodzieia była ap-
probowana. Do tegoż Długu in Anno
1708vo przez Jmci Pana Chryzostoma [Krzysztofa]
Mycielskiego Miecznika Kaliskiego cir-
ca Electionem Ratuynę [?] Instrumentem
Tenże Pinkwas miał długu przyznanego u
Miasta zł 606. który Dług zkompendyowany
efficiebat""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 78,
        "pagina": "fol. 39r (38/39)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Pinkwas Dawidowicz] / [Krzysztof Mycielski] / [Wigdor Herszkowicz] / [Boruch Herszkowicz] / [Icko Moszkowicz]",
        "kategoria": "Długi miejskie",
        "opis_sprawy": "Dalszy wykaz długów miejskich z 12 I 1719 r.: rozliczenie Pinkwasa Dawidowicza (z 2313 zł 11 gr po spłacie 2100 zł zostaje 867 zł 11 gr), Wigdora Herszkowicza (z 500 zł spłacono 200 zł, zostaje 300 zł), Borucha Herszkowicza (127 zł po przysiędze w Bożnicy z 1718 r.) oraz Icka Moszkowicza (z 70 zł + 40 zł zostaje 80 zł). SUMMA: 1394 zł 11 gr.",
        "kwoty_i_podatki": "Pinkwas Dawidowicz: 867 zł 11 gr; Wigdor Herszkowicz: 300 zł; Boruch Herszkowicz: 127 zł; Icko Moszkowicz: 80 zł; SUMMA: 1394 zł 11 gr",
        "transkrypcja": """efficiebat zł 2313. gr 11. Tegoż czasu przyznał Jmć Pan
Miecznik Kaliski, aby od wzwyż pomienionego Dłu-
gu Miasto usq[ue] ad totalem exsolutionem temuż
Pinkwasowi Prowizya wypłacało. Że tedy Anni
a tim Miasto Satisfactionem czyniło, któremu
do dnia dzisieyszego z likwidowanych Regestrów
pokazała się wypłaconych zł 2100. maiąc też
w konsyderacyi, iż ten Dług Częścią z Expensów
na Miasto erogowanych, Częścią z Prowizyi
crevit et Rationem Calamitatis uważaiąc
przyznaiemy temuż Pinkwasowi u Magistra-
tu bez Prowizyi in futurum Długu rzetelnego
ex utraq[ue] Summa tam Provisionali quam Capi-
tali ......................................... zł 867 . 11 .

Wigdorowi Herszkowiczowi circa Electionem
był Dług przyznany przez Jmci Pana Mycielskie-
go Miecznika Kaliskiego in Anno 1708vo zł 500.
Wypłaciło Miasto zł 200. Ten tedy Wigdor
ma rzetelnego Długu u miasta una cum
Prowizione za czas przeszły bez dalszego na
potym Procentu ............................... zł 300 . —

Była Decyzya circa Eandem Electionem
Jm Pana Miecznika Kaliskiego, aby Boruch
Herszkowicz Dług u Magistratu Pretendowany
zł 127. Juramentem Comprobował, który w
Anno 1718vo in Facie Urzędu w Bożnicy
wykonał. Więc wspomniona Kwota iako
przysięgą stwierdzona Boruchowi Herszkowi-
czowi ma bydź od Miasta Zapłacona ........... zł 127 . —

Ma Długu przyznanego Starozakonny Icko
Moszkowicz circa Electionem in Anno 1718 [1708?]
zł 70. Temuż Miasto Zostało Winno za Su-
kno Jm Panu Rybkiemu [?] dane zł 40. więc
realnego Długu ma tenże ...................... zł 80 . —

SUMMA ........................................ zł 1394 . 11 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 79,
        "pagina": "fol. 39v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Herszek Szymowicz] / [Lachman] / [Józef Macała] / [Paweł Stan. Piotrowski] / [Lachman Błona? / Błonewicz?] / [Broszkowski] / [Adam Połokowicz] / [Matyasz Kożuchowski? / Roszowski?] / [Jakub Zycha] / [Jan Zminda] / [Krzysztof Mycielski]",
        "kategoria": "Długi miejskie",
        "opis_sprawy": "Ciąg dalszy rejestru długów z 12 I 1719 r. (Transport 1394 zł 11 gr): Herszek Szymowicz (92 zł), Lachman (34 zł 17 gr), Józef Macała (90 zł z dekretu Piotrowskiego z 1712 r.), Lachman Błona? (35 zł), Broszkowski (nakaz wykupu konia z 1708 r.), Adam Połokowicz (40 zł 22 gr), Matyasz Kożuchowski? (16 zł 14 gr), Jakub Zycha (254 zł 18 gr) oraz Jan Zminda (220 zł z 1708 r. na wygonie na Podlesiu). SUMMA: 1937 zł 22 gr.",
        "kwoty_i_podatki": "Transport: 1394 zł 11 gr; Herszek Szymowicz: 92 zł; Lachman: 34 zł 17 gr; Józef Macała: 90 zł; Lachman Błona?: 35 zł; Połokowicz: 40 zł 22 gr; Kożuchowski?: 16 zł 14 gr; Zycha: 254 zł 18 gr; Zminda: 220 zł; SUMMA: 1937 zł 22 gr",
        "transkrypcja": """Transport Lateris zł 1394 . 11 .

Herszek Szymowicz miał Dekretem Jmci Pana
Oekonoma in Ao 1717mo Długu przysądzonego u
Miasta zł 372. z porachowanego wypłaciło Mia-
sto zł 280. restantis debiti ma tenże u Mia-
sta ........................................... zł 92 . —

Lachmanowi należało u Miasta ab Ao 1710mo
według przyznania zł 311. 15. Wypłaciło
Miasto temuż zł 276. gr 28 Restantis debi-
ti ma u Miasta ............................... zł 34 . 17 .

Na Supplikę Uczciwego Józefa Macały Naka-
zał Dekretem Jmć Pan Piotrowski in Ao
1712do aby mu Magistrat zapłacił zł 90.
ten tedy Dług onemu przyznaje się ............. zł 90 . —

Miał Długu u Miasta Lachman Błona [lub Błonewicz?]
więc zł 77. gr 15. Wypłaciło Miasto zł 42. 15.
Restat do wypłacenia ........................ zł 35 . —

Sławetnego Broszkowskiego koniek wzięty
przed wielu Kommissyami ieszcze ab Ao 1708
przysądzony wykupić iniungitur Magistra-
towi aby był z naypierwszey Składki zapła-
cony.

Adama Połokowicza na Potrzeby Miasta re-
center erogowanych ........................... zł 40 . 22 .

Mathyasza Kożuchowskiego [lub Roszowskiego?] na Potrzebę
Miasta recenter także erogowanych y
zlikwidowanych ................................ zł 16 . 14 .

Jakuba Zycha expensów na Potrzeby Mia-
sta erogowanych y od Magistratu circa
Electionem przyznanych ........................ zł 254 . 18 .

Sławetny Zminda Miał przyznanego Długu
Ręką Jmci Pana Mycielskiego Miecznika
Kaliskiego in Ao 1708vo et gra[tia] Julii appro-
bowanego zł 220. który Dług miał Sobie
extendere na Wygonie na Podlesiu, iakoż
był do tego Czasu in Extenuatione tego Długu
na tym Wygonie, Y lubo by mu już nic od

SUMMA ......................................... zł 1937 . 22 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 80,
        "pagina": "fol. 40r (39/40)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Jan Zminda] / [Broszkowski] / [Krzysztof Mycielski] / [Józef Wilk] / [Stanisław Tarnawski]",
        "kategoria": "Długi miejskie",
        "opis_sprawy": "Zakończenie rejestru długów z 12 I 1719 r. (Transport 1937 zł 22 gr): wygon u Jana Zmindy do św. Michała Archanioła, dług Broszkowskiego z 1708 r. (35 zł), Józef Wilk młynarz miejski (90 zł po moderacji ze 166 zł) oraz Jm Pan Stanisław Tarnawski dzierżawca kraśnicki (80 zł). SUMMA Facit: 2142 zł 22 gr.",
        "kwoty_i_podatki": "Transport: 1937 zł 22 gr; Broszkowski: 35 zł; Józef Wilk: 90 zł; Stanisław Tarnawski: 80 zł; SUMMA Facit: 2142 zł 22 gr",
        "transkrypcja": """Transport Lateris zł 1937 . 22 .

Miasta nienależało Jednak uważaiąc annos cala-
mitatis, że Fruktyfikacya iść pro more nie
mogła Annihilatur, ponieważ na Zimę po-
siał, ma tenże Polę y Wygon trzymać w tym
Roku do Ś. Michała Archanioła, a po Ze-
braniu Prowentu z tegoż Pustkowia ma ustą-
pić in Commodum Miasta dalsze Fruktyfika.

P. Broszkowskiemu circa Electionem An-
ni 1708vo położonego Długu na katarankę [?]
probationem, którą iema testimonium
przez P[ana] Pisarza Mieyskiego, że przysiągł na
ten czas zaraz naznaczamy zapłacić
tenże Dług ................................... zł 35 . —

Józef Wilk Młynarz Mieyski podał z Rege-
strem z Podpisem Sławetnego Magistratu
przyznanego Długu na zł 166. Ale że taxę
nad Zwyczay tak iak in Commodum Mia-
sta zabraney iako y innych Pracy w Rege-
strze specyfikowanych. Więc ex modera-
mine Sądowym unikając Comprobacyi naka-
zuiemy aby mu Miasto Zapłaciło ............... zł 90 . —

Jmci Panu Stanisławowi Tarnawskiemu Dzier-
żawcy Kraśnickiemu Długu pożyczanego ........ zł 80 . —

SUMMA Facit ................................... zł 2142 . 22 .

Których to Długów zasummowanych gdyż
wynika zł 2142. gr 22. Więc nakazu-
iemy Sławetnemu Magistratowi aby
zaraz Kopy nakazali Pospólstwu Składkę
według Symple teraz postanowioney wie-
le raty będzie mogła Sympla pomieścić
y długi wyżey Specyfikowane popłacić aby
daley Miasto Długami obciążone niebyło.
y ukrzywdzeni w Czekaniu Kredytorowie dłużej
nieczekali.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 81,
        "pagina": "fol. 40v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — ordynacja o szarwarkach do młyna i regestrach Synagogi]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Dalsze punkty ordynacji z 12 I 1719 r.: szarwarki do młyna miejskiego (z wyjątkiem Wójta i Rajców), nakaz aby szafarze miejscy i wójtowie przedmiejscy z dziesiętnikami nie brali nic za swoją pracę, ściganie ekscesów w mieście i na przedmieściach oraz nakaz dla Synagogi Kraśnickiej wybrania szafarza żydowskiego do przedstawiania regestrów.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Szarwarki do młyna Mieyskiego aby według
dawnego postanowienia y zwyczaiu wszyscy w
Mieście Mieszkaiący excepto Sławetnego Wóyta
y Rayców odprawowali, tyle razy ile będzie potrze-
ba, także y ci co w Wałach Mieszkaią y Winia-
rze na Winnicach Mieszkaiący, Do których szar-
warków y ŻYDZI parobków swoich wysy-
łać zawsze powinni.

Wydaje się y ta Przestroga Magistratowi teraźniey-
szemu aby tak Szafarze Mieyscy iako y Wóytowie
Przedmieyscy y ich Dziesiętnicy niedługo
by na siebie groszy nic niebrali bez wiadomo-
ści Sławetnego Wóyta y Rezydenta Kraśni-
ckiego z tą Deklaracyą iż ktokolwiek by wziął
nad czego pomienionym Wóytom y Dziesiętnikom
Przedmieyskim, tego Miasto płacić z Uchwał
Pospólstwa nie będzie.

A Ponieważ teraz niektóre excessa pokazały się
y Dekretami są sądzone Więc aby takich uch
Panie Boże ba naymnieyszych na potym
niebyło, tak w Mieście iako y po Przedmie-
ściach pilno Sławetny Magistrat ma przestrze-
gać a gdzieby się iakie o podobnych Exces-
sach Magistrat miał dowiedzieć pilno in-
westygować sądzić y karać ma pilności zale-
ca Sławetnemu Magistratowi.

Że zaś Synagoga Regestrów Swoich niepro-
dukowała Expensy y Percept składaiąc
się, że niepisali ale tylko Zarówno płacili
grosz a grosz z Katolikami. Więc Syna-
godze nakazuie się aby Szafarz sobie czyli
nowego, czyli też Starego approbować mieli.
Który""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 82,
        "pagina": "fol. 41r (40/41)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Szymon Rojski] / [Adam Połokowicz] / [Adam Uszczyński? / Adam Wilk?] / [Kacper Frankowicz]",
        "kategoria": "Długi miejskie / Synagoga",
        "opis_sprawy": "Rozliczenia dodatkowe po elekcji z 12 I 1719 r.: pretensja JM Pana Rojskiego na 260 zł z karty podpisanej przez Adama Połokowicza (wypłacono 94 zł, zostaje 166 zł do spłaty w 4 tygodnie), zwrot 37 zł Adamowi Uszczyńskiemu? [Wilkowi?] wójtowi nowoobranemu, należności pisarza Kacpra Frankiewicza [Frankowicza] (50 zł z 1708 r. i 56 zł za woły) oraz wykaz długów prezentowanych przez Synagogę Kraśnicką (5833 zł 28 gr z 1708 r., 29 zł z 1709 r., 1607 zł 12 gr z 1711 r.).",
        "kwoty_i_podatki": "JM Pan Rojski: 260 zł (wypłacono 94 zł, zostaje 166 zł); Adam Uszczyński?: 37 zł; Kacper Frankowicz: 50 zł + 56 zł; Synagoga Kraśnicka: 5833 zł 28 gr (1708), 29 zł (1709), 1607 zł 12 gr (1711)",
        "transkrypcja": """który do przyszłey Comissyi, aby porządne Regestra
Swoie miał gotowe.

Po przeczytaney Elekcyi in praesentia Magistratu
przyiechał Jmć Pan Royski prezentuiąc kartę od Ma-
gistratu daną y podpisaną Adama Połokowicza
Wóyta przeszłego y Przedmieyskich Wóytów na
Summę zł 260. na którą że Miasto iuż wypłaci-
ło Jmci Panu Royskiemu zł 94. Więc restantis
Summam zł 166. aby Sławetny Magistrat z nay-
pierwszey Składki in Spatio Niedziel 4. zapłacił.

Adamowi Uszczyńskiemu [lub Adamowi Wilkowi?] Wóytowi Nowoobra-
nemu założonych podczas przechodzących Woysk
zł 37. które aby z Składek zapłacone były iniungit[ur].

Także Sławetnemu Kacprowi Frankiewiczowi Pi-
sarzowi Mieyskiemu circa Electionem Anni 1708
zł 50. przyznane tenże Magistrat zapłacić powi-
nien. Oraz Woły na Podwody za Miasto wzięte
circa Electionem Anni 1711mi przyznane według
Punktów tamże in Electione Anni 1712di opisa-
nego, y teraz erogowanych na Potrzeby miasta
zł 56 Magistrat zapłacić powinien.

Item Synagoga Kraśnicka Prezentowała Dług
circa Electionem Anni 1708mi przyznany Zło-
tych N. 5833. gr 28. Item in Ao 1709no circa Ele-
ctionem przyznanego Długu zł 29. Item in Ao
1711 circa Electionem przyznanego Długu Zło-
tych N. 1607. gr 12. Które (iako u przeszłey doło-
żono Elekcyey) pomienioney Synagodze ad feli-
ciora reservatur Solucya et ad iusta tempora.

A Lubo niektórym Kredytorom excepta z ksiąg
mieyskich powydawane niektóre, z Ręki Pań-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 83,
        "pagina": "fol. 41v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Samuel Wierzbowski] / [Jan Żochowski]",
        "kategoria": "Ordynacja miejska / Podpis komisarzy",
        "opis_sprawy": "Zakończenie protokołu i ordynacji z 12 I 1719 r.: zastrzeżenie co do nieskuteczności waloru zaległych długów nieujętych w elekcji oraz własnoręczne podpisy komisarzy ordynackich: Samuel Wierzbowski mpa i Jan Żochowski mpa.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """skiego J.W. Jmci Dobrodzieia approbowane teraz
też ad manus powracały, iednakże iuż są zlikwi-
dowane y niektóre in parte wypłacone, niektó-
rym też iuż y mało należy, nie tedy te Długi
nie maią Waloru tak wielkie na tych Excerp-
tach, ale tylko się maią tego upominać, co
my w teraźnieyszey Elekcyey wyrazili. Re-
gestra zaś tak Mieyskie iako y Przedmiey-
skie w te[y] że Zapieczętowane zosta-
wuią się w Księgach y Regestr Żydowski Cre-
ditorum, ale Waloru mieć niepowin-
ny, ponieważ teraz w Elekcyey się
ich Długi Specyfikuią y nakazuią płacić.

Dat[um] die & Anno ut Supra.

Samuel Wierzbowski mpa.
Jan Żochowski mpa.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 84,
        "pagina": "fol. 42r (41/42)",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski] / [JWP Dzierżawca] / [Lechel / Zechel?] / [Żydówka] / [Stanisław Opatowski] / [Jan Barankowicz]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog i Percepta elekcji z soboty 21 XI 1722 r. (przed świętem św. Katarzyny, obejmującej okres od 12 I 1719 do 21 XI 1722 r.) z komisji ordynata Tomasza Józefa Zamoyskiego: 52 symple po 100 zł 22 gr (5239 zł 18 gr) + późniejsze symple (805 zł 26 gr), pogłówne za 4 lata (3691 zł 28 gr), pożyczki od WJP Dzierżawcy (290 zł), Lechla (65 zł), Żydówki (27 zł), sekwestrowane Opatowskiego (25 zł) i Barankiewicza (17 zł), od Wójta (150 zł 17 gr) oraz prowent z Ratusza za 4 lata po 200 zł (800 zł). Summa Prowentu: 11 782 zł 19 gr.",
        "kwoty_i_podatki": "Symple: 5239 zł 18 gr + 805 zł 26 gr = 6045 zł 14 gr [6245.14?]; pogłówne: 1780 zł 2 gr + 1911 zł 26 gr = 3691 zł 28 gr; pożyczki: 290 zł + 65 zł + 27 zł + 239 zł 26 gr + 25 zł + 17 zł + 10 zł 22 gr + 150 zł 17 gr + 800 zł; Summa Prowentu: 11782 zł 19 gr",
        "transkrypcja": """In Nomine Domini Amen.
Działo się w Mieście Kraśniku w Sobotę blisko przed
Świętem Ś. Katarzyny Roku Pańskiego Tysiącz-
nego Siedmsetnego Dwudziestego Drugiego.

Ponieważ ab Anno 1719no dla rożnego zatrudnienia
Elekcya Magistratu nowego bydź niemogła (lubo quot-
annis według Praw Miastu temu danych) bydź ma
Więc gdy czasu wolnieyszego Pan Bóg użyczył, czyniąc
zadosyć Funkcyi moiey od Jasnie Wielmożnego
Jmci Pana Thomasa na Zamościu Ordynata Za-
moyskiego Płoskirowskiego Grodeckiego &c. Staro-
sty Pułkownika Woysk J.K. Mci y Rzptey Pana
y Dobrodzieia moiego na mnie włożoney a Pana
y Dziedzica Miasta tego, tudzież akceptuiąc Po-
spólstwa Supplikę ukrzywdzonego, tak od PP. Rad-
nych iako y od Synagogi tuteyszey Kraśnickiey
ziechawszy tu do Kraśnika ad rem ipsam to
iest ad excipiendas rationes Perceptorum et Ex-
pensarum Prowentów Miasta y Składek wsze-
lakich przystąpiłem. Które to Percepty a Die
Duodecima January Anni 1719ni ad 21mam
9bris Anni praesentis 1722di są takowe:

Naprzód wybranych Sympel Nro 52
a d. 12 January Anni 1719ni ad diem
7 Juny Anni 1721mi każda Sympla
a zł 100. gr 22 efficit ............ zł 5239 . 18 }
Item a d. 7 Juny 1721mi ad diem 21mam             } 6245 . 14
9bris Anni 1722di Sympel Osm sym-                 }
pla a zł 100. gr 22 efficit ........ zł  805 . 26 }
Pogłównego Lat cztery a d. 12 January An-
ni 1719ni ad 7 Juny 1721mi ......... zł 1780 .  2 }
Item a d. 7 Juny 1721mi ad 21 9bris               } 3691 . 28
Anni 1722di ........................ zł 1911 . 26 }
Zapożyczonych u W. Jmci Pana Dzierżawcy zł 290 . —
Zapożyczonych u Lechla [lub Zechla?] ... zł  65 . —
Zapożyczonych u Żydówki ................ zł  27 . —
Pieniędzy z dawnieyszych Regestrów wybranych zł 239 . 26
Pieniędzy Sekwestrowych Opatowskiego ... zł  25 . —
Pieniędzy Sekwestrowych Barankiewicza .. zł  17 . —
Pieniędzy przybyłych nad Symple od Ludzi przybyłych 10 . 22
Pieniędzy zapożyczonych od P. Wóyta .... zł 150 . 17
Prowentu z Ratusza Rocznie po zł 200 za lat cztery zł 800 . —

Summa wynosząca Prowentu uczyni ...... zł 11782 . 19""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 85,
        "pagina": "fol. 42v",
        "data_rok": "1722",
        "osoby_i_podmioty": "[WJP Dzierżawca] / [Pinkwas Dawidowicz] / [Wigdor Herszkowicz] / [Boruch Herszkowicz] / [Czyżyk / Cyryk?] / [Lachman] / [Maryanka] / [Organista] / [Szkolnik] / [Leybuś] / [Hayka] / [Lubinek] / [Zycha] / [Hirszko Stary] / [Józef Wilk] / [Rochla Hayzykówna] / [Jakub Zycha] / [Rożyński? / Koźmiński?] / [Broszkowski]",
        "kategoria": "Rachunki przedelekcyjne / Expensa",
        "opis_sprawy": "Szczegółowy wykaz Expensy na kwotę 11 782 zł 19 gr z 21 XI 1722 r.: pogłówne chrześcijańskie (2122 zł 18 gr), granadierzy (1335 zł 18 gr), puszkarze (216 zł), parkanowe (270 zł), spłaty długów żydowskich zapisanych u WJP Dzierżawcy (Pinkwas 1010 zł, Wigdor 344 zł, Boruch 162 zł, Czyżyk 65 zł, Lachman 28 zł, Maryanka 87 zł 15 gr, Organista 28 zł, Szkolnik 35 zł, Leybuś, Hayka 38 zł 12 gr, Lubinek 18 zł, Zycha 122 zł = 2029 zł 28 gr), spłaty długów własnych (WJP Dzierżawca 669 zł 5 gr, Hirszko 80 zł, Józef Młynarz 20 zł, Rochla Hayzykówna 48 zł, Jakub Zycha 30 zł, Broszkowski 30 zł), pensje pisarza (160 zł) i deputata (79 zł), reparacja bram i ratusza (125 zł 26 gr) oraz retenta (2035 zł 7 gr i 135 zł 24 gr).",
        "kwoty_i_podatki": "Pogłówne: 2122 zł 18 gr; granadierzy: 1335 zł 18 gr; puszkarze: 216 zł; parkanowe: 270 zł; podwody: 272 zł 9 gr + 60 zł; dług żydowski u Dzierżawcy: 2029 zł 28 gr; Dzierżawca: 669 zł 5 gr; potoczne: 1537 zł 9 gr; retenta: 2035 zł 7 gr + 135 zł 24 gr; Summa expensy: 11782 zł 19 gr",
        "transkrypcja": """Z których to Percept takową Pokazuią Expensę:
Na zapłacenie Pogłównego z Nacyi Chrześcian-
skiey excepto Żydów, którzy per medium
tak Pogłównego iako y wszystkie Podatki
płacą, wypłacili inkluduiąc Kwitowe y
Solaria a data Superius expressa ......... zł 2122 . 18 .
Granadyerom Porcyi Letnich y Zimowych ..... zł 1335 . 18 .
Puszkarzom należytego Solarium ............ zł  216 . —
Parkanowego ............................... zł  270 . —
Na Podwody różne y Posłańcom .............. zł  242 .  9 .
Na Podwody posoł do Szarych [Szarogrodu?] . zł   60 . —
W. Jmci Panu Dzierżawcy zaprzysięgły Dług
Żydowski na który dał Jmć Zboża Ży-
dom, a tego Długu zaciągnęli u nich Chrze-
ścianie podczas Inkurzyi Woysk różnych:
Pinkwasowi zł 1010. Wigdorowi zł 344.
Boruchowi zł 162. Czyżykowi [Cyrykowi?] zł 65. Lachma-
nowi zł 28. Maryance zł 87. 15. Organi-
ście zł 28. Szkolnikowi zł 35. Leybusiowi
Hayce zł 38. 12. Lubinkowi zł 18. Zy-
chowi zł 122 ............................. zł 2029 . 28 .
Temuż W. Jmci Panu Dzierżawcy Długu ...... zł  669 .  5 .
Hirszkowi Staremu Długu ................... zł   80 . —
Józefowi Młynarzowi na Dług ............... zł   20 . —
Rochli Hayzykównie Długu .................. zł   48 . —
Jakubowi Zychowi Długu .................... zł   30 . —
Żydówce Długu zaciągnionego na Jałowicę ... zł   27 . —
Rożyńskiemu [lub Koźmińskiemu?] na Dług ... zł    6 . —
Bronkowskiemu [Broszkowskiemu] na Dług ... zł   30 . —
Prowizyi od Summ pożyczanych .............. zł   36 .  6 .
Magistratowi zasług ....................... zł   24 . —
Deputatowi Pensyi ......................... zł   79 . —
Pisarzowi Zasług .......................... zł  160 . —
Słudze za Barwę buty y Suchedni ........... zł  132 . 15 .
Na reparacyą Bram Ratusza y Jatek ........ zł  125 . 26 .
Stróżom nocnym ............................ zł   18 . —
Straty na Monecie gdy zmieniali ........... zł    9 .  4 .
Na Potoczne Expensa ....................... zł 1537 .  9 .
Na Retentach u Ludzi różnych .............. zł 2035 .  7 .
Pozostałych Retent u Ratusznego ........... zł  135 . 24 .

Summa expensy ............................. zł 11782 . 19 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 86,
        "pagina": "fol. 43r (42/43)",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Kacper Frankowicz] / [Szymon Szankiewicz] / [Giżyński] / [Wawrzyniec Pilaszkiewicz] / [Adam Wilczyński] / [Jan Barankowicz] / [Adam Połokowicz] / [Sadowski] / [Andrzej Jankowicz] / [Adam Głowacki] / [Kazimierz Solecki]",
        "kategoria": "Elekcja Magistratu / Ordynacja",
        "opis_sprawy": "Elekcja Magistratu z 21 XI 1722 r.: wójt Kasper Frankiewicz [Frankowicz], burmistrzowie P. Szankiewicz, P. Giżyński, P. Pielaszkiewicz i P. Wilczyński, lentwójt Jan Barankiewicz, deputat Adam Połokowicz, pisarz P. Sadowski, szafarze Andrzej Jankowicz i Adam Głowacki. Punkty 1–2 ordynacji: sądy co tydzień w Bojaźni Bożej oraz ukaranie poprzednich rajców (Adam Wilczyński, Solecki, Barankiewicz) karą 20 grzywien i 4 niedziel więzienia za zaniedbanie bram i parkanów.",
        "kwoty_i_podatki": "Kara na ustępujących urzędników: 20 grzywien i 4 niedziele więzienia (wzmianka o 2 niedzielach)",
        "transkrypcja": """Po zakończonych tedy modo quo Supra Rachunkach do obra-
nia nowego Magistratu przystąpiliśmy y nakłaniaiąc się
do zdania Pospólstwa y głosów zgodnych, obrani są ci:

Na Urząd Wóytowski Sławetny P[an] Kasper Frankiewicz

Burmistrze { Sławetny P. Szankiewicz
           { Sławetny P. Gizienski [Giżyński]
           { Sławetny P. Pielaszkiewicz
           { Sławetny P. Wilczyński

Lent Wóyt Sławetny P. Jan Barankiewicz
Deputat na Trybunał Zamoyski Sław: P. Adam Połokowicz
Pisarz Sławetny P. Sadowski
Szafarze { Andrzej Jankowicz
         { Adam Głowacki

Którzy wszyscy in facie totius Communitatis observata
Juris solennitate Każdy z osoby swoiey Juramentum ad
Immaginem Crucifixi Domini Nostri JESU CHRISTI
wykonali excepto P. Deputata który w Trybunale Ju-
rament swoy odprawi.

Powinszowawszy tedy nowemu Magistratowi Urzędu
co do dobrego Rządu y porządku tymże Sławetnym tak
P. Wóytowi, iako y PP. Radnym zalecam pilno:

1mo. A naprzód aby tak Sławetny P. Wóyt z Ławicą Swoią iako
y PP. Burmistrze w Boiaźni Bożey Sądy Swoie Dni na-
znaczonych w każdy Tydzień odprawiali, bez faworu albo
Inwidyi pamiętaiąc na przysięgę, którą teraz wykonali.

2do. W przeszłey Elekcyi Anno 1719no expedowancy miał
Sobie dołożono y nakazoną reparacyą Bram, Więzienia
Mieyskiego oparkanienie Miasta Sztachetami że per ne-
gligentiam tego niedoyrzeli nieuczynili punibiles są
tak Sławetny Adam Wilczyński iako y Radni prze-
szli y powinni Każdy z Osoby Swoiey Więzienia Miey-
skiego Niedziel dwie siedzieć, y na też reparacyą, a
nad to gdy Sławetni Solecki y Barankiewicz od Ele-
kcyi dzisieyszey zeszli y tak Miastu iako y Pospól-
stwu za rządy im powierzone nie podziękowali, duplicem
poenam superius expressam ponieść maią to iest Grzy-
wien po Dwadzieścia y po cztery Niedziele więzienie
siedzieć. Teraźnieyszemu zaś Magistratowi Serio się""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 87,
        "pagina": "fol. 43v",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 3–9 ordynacji z 21 XI 1722 r.]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 3–9 ordynacji z 21 XI 1722 r.: naprawa bram i więzienia miejskiego (kara 50 grzywien), składka Synagogi 300 zł na reparację bram i parkanów (ze względu na zajęcie prawie wszystkich domów w Rynku i na ulicach przez Żydów), nowa sympla, zakaz żenienia parobków wiejskich w mieście, spisanie zbiegłych mieszczan i zakaz zaciągania długów w ciągu 12 niedziel bez wiedzy dworu.",
        "kwoty_i_podatki": "50 grzywien (kara za brak naprawy bram); 300 zł (składka Synagogi na bramy i parkany); termin 12 niedziel",
        "transkrypcja": """zaleca, aby uchodząc Sądu podobnego iako nayprędzey
na mieysca wywalonych Murów około Miasta Sztache-
tami te Dziury pozastawiane były, a obudowawszy, aby by-
ła tych Parkanów Konserwacya, żeby z Domków Za-
tylnych z Winiarni nierozbierano y nie palono.

3tio. Bramy obiedwie y Więzienie Mieyskie które iuż zna-
czne są tak w Murach iako y w Dachach zrujnowane
aby reparowane były Sławetnemu Magistratowi zale-
ca się pod Winą Grzywien pięćdziesiąt irremissibiliter
na każdego z Osoby.

4to. Na którą to reparacyą tak Bram iako y Parkanów
ponieważ visibiliter iest że Place Domy Chrześcian-
skie tak w Rynku mało nie wszystkie iako y po Ulicach
Żydzi osiedli, aby cała Synagoga złożyła y do rąk
Która oddała tak na Rzemieślnika iako y na Mate-
ryą Złotych Trzysta Serio nakazuie się aby in Spa-
tio Niedziel Dwunastu wypłacili pod Surową Exeku-
cyą, wszakże to dla ich Samych Konserwacyi y ozdoby.

5to. Ponieważ po przeszłey Elekcyi dotąd Sympla postano-
wiona trwała, Więc y teraz novo postanowiona Sym-
pla aby nienaruszona była do Roku y do dalszey
Elekcyi.

6to. May tego Magistrat przestrzegać, aby ze Wsiów pobliz-
szych Parobcy Chłopscy na Przedmieściach y w mieście
nieżenili się y nieosiadali, ale mieszczanin czy Przedmie-
szczanin w Mieście lub na Przedmieściu a Chłop we Wsi
niech się żeni y osiada.

7mo. Zeszłych Mieszczan y Przedmieszczan wszystkich w
przeszłych czasiech Sławetny Magistrat ma wykon-
notować de Nomine et Cognomine y wypisać gdzie się
kto znayduie y ten Regestr do Skarbu oddać PP.
Radni powinni.

8vo. Długi wszystkie niżey specyfikowane Sławetny Ma-
gistrat in spatio Niedziel Dwunastu aby Składkę
uczyniwszy y wybrawszy popłacił. Innych zaś Długów
aby się nieważyli PP. Radni y Sławetny Wóyt na
Miasto zaciągać by naymnieyszych bez wiadomo-
ści Skarbu albo Dworu, pod Sądem Surowym przy-
kazuie się.

9no. Ponieważ Długów po przeszłey Elekcyi niemało iest
popłaconych, iak się wyżey wyraziło, a na nie które""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 88,
        "pagina": "fol. 44r (43/44)",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 10–14 ordynacji z 21 XI 1722 r.]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 10–14 ordynacji z 21 XI 1722 r.: równy podział podatków połowę Chrześcianie / połowę Synagoga (z zaznaczeniem że Żydostwo opanowało handel i szynki, a na Kazimierzu z woli Ordynata ma płacić połowę), zakaz trzymania kucharek chrześcijańskich przez Żydów i hałasów publicznych (kara 100 grzywien), dochód Ratusza na pisarza i bramy, zapłata stróżom nocnym oraz wysłanie 2 ławników do Lublina po miarę korca i półkorca (kara 15 grzywien).",
        "kwoty_i_podatki": "100 grzywien (za kucharki chrześcijańskie i hałasy); 15 grzywien (za nieprawidłowe miary)",
        "transkrypcja": """Długi Kredytorowie Assekuracyi Mieyskich niepoodda-
wali składaiąc się że im pogineli, Więc iuż na wyżey wy-
rażone Długi wypłacone choć by się u kogo iaka karta
wynalazła Waloru mieć niepowinna.

10mo. Zapatruiąc się zaś na inne niektóre Miasta w Pań-
stwie Dziedzicznym J.W. Jmci Dobrodzieia, że z Chrze-
ścianstwem Nacya Żydowska do wszelkich mieyskich
Ciężarów y Podatków zarówno należą y płacą. Więc y
tuteysza Synagoga nietylko z tey racyi, że tak powin-
na płacić iak w innych Miastach, ale y z tey racyi
że w Mieście tak w Rynku iako y po Ulicach y w Ty-
łach mało co iuż Chrześcian ale samo Żydowstwo całe
Miasto osiadło handle szynki sami prawie maią na
Kazimierzu Powagą Samego J.W. Jmci Dobrodzieia
aby Mieszczanie Katolicy y Przedmieszczanie na
wszelkie Podatki y onera Mieyskie połowę a Synago-
ga połowę zawsze płaciła.

11mo. W przeszłey Elekcyi dołożono iest Sławetnemu Magi-
stratowi aby przestrzegał, żeby Kucharki Chrześciańskie
u Żydów niesłużyły propter Scelera Superius expressa.
Więc y teraźnieyszemu Magistratowi zaleca się aby
tegoż przestrzegał zakazował y niedopuszczał iako y
Hałasów tumultów publicznych aby Żydzi nieczynili po
Mieście pod Winą Grzywien Sta irremissibiliter na
Skarb dostać się maiących.

12mo. Prowent Ratuszny ponieważ iest znaczny więc we-
dług dawnego Postanowienia y zwyczaiu Magistratowi
Pisarzowi zapłaciwszy resztę na reparacyą Bram nazna-
cza się y Ratusza. Pisarz zaś powinien Akta porząd-
nie pisać Uchwały zapisować, Regestra Szafarzów co
Miesiąc porządnie przepisywać aby do Elekcyi przy-
szłey miał rzetelne Regestra do podania Ichmćm PP. Kom-
missarzom.

13tio. Słudze zaś Mieyskiemu y Stróżom nocnym z Uchwały
Pospólstwa Zapłata bydź powinna, do czego osobliwie na Stró-
żów nocnych per medium Synagoga przyłożyć się powinna.

14to. Miara Mieyska ponieważ z Lubelską się niezgadza Więc
zalecam Sławetnemu Magistratowi aby dwóch Ławników
posłali do Lublina a tam Korzec y półkorca wymierzywszy
takową miarę tu w Kłodzie wymierzyli, żeby wszyscy
Kupuiący w Kłodzie Ratuszney mierzyli, po Domach zaś
aby miary inney niebyło, pod Winą grzywien pietnastu.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 89,
        "pagina": "fol. 44v",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Berko Moszkowicz] / [Hayzyk Stary] / [Lachman] / [Józef Wilk] / [Kacper Frankowicz] / [Adam Wilczyński] / [Pinkwas Dawidowicz] / [Szymon Rojski] / [WJP Dzierżawca] / [Jan Barankowicz] / [Stanisław Opatowski] / [Moszek Gorayski] / [Wawrzyniec Pilaszkiewicz]",
        "kategoria": "Ordynacja / Regestr długów przyznanych",
        "opis_sprawy": "Punkty 15–18 ordynacji z 21 XI 1722 r. (kontrola wagi u Berka Moszkowicza pod karą 50 grzywien, naprawa gościńców, składanie pieniędzy u wójta, kolejność miesięcznych rezydencji burmistrzów) oraz { REGESTR DŁUGÓW PRZYZNANYCH }: Hayzyk Stary (29 zł), Lachman (21 zł 17 gr), Józef Wilk (50 zł), Kasper Frankiewicz wójt (50 zł + 80 zł za pisarstwo + 20 zł za woły), Adam Wilczyński (32 zł i 150 zł 17 gr), Pinkwas Dawidowicz (62 zł), Jm P. Bojski [Rojski] (32 zł), WJP Dzierżawca (142 zł + 20 zł), sekwestrowanych Barankiewicza (17 zł) i Opatowskiego (25 zł), Moszek Gorayski (10 zł), Wawrzyniec Pielaszkiewicz (40 zł). Summa: 835 zł 7 gr.",
        "kwoty_i_podatki": "50 grzywien (za nieuczciwą wagę); długi: 29 zł; 21 zł 17 gr; 50 zł; 50 zł; 80 zł; 20 zł; 32 zł; 62 zł; 32 zł; 142 zł; 20 zł; 17 zł; 25 zł; 10 zł; 150 zł 17 gr; 40 zł; Summa: 835 zł 7 gr",
        "transkrypcja": """15to. A ponieważ Magistrat arenduie Ratusz Berkowi
Moszkowiczowi, więc pilno ma mieć Sławetny Magi-
strat animadwersyą, aby Waga y Miara w Ratuszu
była prawdziwa. Arendarz zaś Ratuszny Kamień
funty miarę aby miał Sprawiedliwą y prawdziwą pod
Winą Grzywien Pięćdziesiąt.

16to. Goścince po Przedmieściach y Ulicach aby ponaprawia-
ne były tak dla Gości iako y Furmanów przeieżdzaią-
cych którzy Pożytek czynią Miastu serio zaleca się
Sławetnemu Magistratowi.

17mo. Po uchwaloney Składce każdej y wydanym Regestrze
Szafarze z Miasta wybrane Pieniądze y Wóytowie z
Przedmieściów, aby żadnego Grosza nie expensuiąc u Sła-
wetnego Wóyta zawsze deponowali, a gdy potrzeba bę-
dzie na co expensować lub Dług albo Podatek płacić
Sławetny P. Wóyt z Panem Rezydentem innych PP.
Burmistrzów Konwokowawszy, Podatek lub Dług
lub Expensę zapłaci, y w Regestr zaraz Pisarzowi
zapisać każe, PP. zaś Burmistrze na żadne Expensa
do rąk Swoich od Exaktorów ani od Wóytów Pieniędzy
brać nie będą.

18vo. Rezydencyę PP. Radni iako są położeni w Elekcyi
po Miesiącu w koley trzymać będą nieprzedłużaiąc
czasu nad Miesiąc tak aby do Roku Każdy z PP.
Radnych razy trzy miał Rezydencyą.

REGESTR DŁUGÓW PRZYZNANYCH.
Hayzykowi Staremu ........................... zł  29 . —
Lachmanowi .................................. zł  21 . 17 .
Józefowi Wilkowi ............................ zł  50 . —
Kasprowi Frankiewiczowi Wóytowi ............. zł  50 . —
Temuż Zasług za Pisarstwo Dwuletnie ......... zł  80 . —
Temuż za Woły wzięte dla Moskwy ............. zł  20 . —
Adamowi Wilczyńskiemu ....................... zł  32 . —
Pinkwasowi Dawidowiczowi .................... zł  62 . —
Jm P. Boyskiemu [Rojskiemu] ................. zł  32 . —
W. Jmci Panu Dzierżawcy ..................... zł 142 . —
Temuż W. Jmci Panu Dzierżawcy za Sznury
     na pod Zamecz spasioną ................. zł  20 . —
Seqwestrowych Jana Barankiewicza Starego .... zł  17 . —
Seqwestrowych za Chałupę Opatowskiego ....... zł  25 . —
Moszkowi Gorayskiemu za mięso ............... zł  10 . —
Adamowi Wilczyńskiemu ....................... zł 150 . 17 .
Wawrzeńcowi Pielaszkiewiczowi ............... zł  40 . —

Summa zł 835 . 7 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 90,
        "pagina": "fol. 45r (44/45)",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Berko Moszkowicz] / [Szymon Szankiewicz] / [Gabryel Kowal] / [Andrzej Jankowicz] / [Wawrzyniec Roski? / Broski?] / [Andrzej Śmigura] / [Franciszek Połokowicz] / [Wawrzyniec Pilaszkiewicz] / [Adam Połokowicz] / [Benedykt Strzałkowski] / [Łukasz Wienczurek] / [Stanisław Zdyb] / [Wojciech Czostkiewicz] / [Wdowa Szymańska] / [Marcin Koza] / [Sebastyan Kotlarz] / [Marcin Panek] / [Jan Grymuza] / [Szymon Jankowicz] / [Matyasz Zagórski? / Zagoyski?] / [Jan Morel] / [Matyasz Kuzyński] / [Kazimierz Solecki] / [Matyasz Nagórny] / [Mikołaj Okoń] / [Józef Ząbek] / [Jan Chrzanowski] / [Kazimierz Barankowicz] / [Jan Barankowicz] / [Jan Kęmpa] / [Kacper Frankowicz] / [Błażej Stachowicz] / [Kazimierz Smarowicz?] / [Michał Kęmpka] / [Wojciech Potęczny? / Postny?] / [Jan Jardzyk] / [Tomasz Kmieć? / Kneć?] / [Jan Chudzik] / [Matyasz Maziarczyk] / [Matyasz Pruszka] / [Wawrzyniec Panek] / [Jan Pyzik] / [Marcin Hudzik] / [Walek Szymański] / [Andrzej Tkaczyk] / [Michał Grządka] / [Bartosz Antonik] / [Wdowa Szpakowa] / [Wawrzyniec Tokarczyk] / [Andrzej Ziętaczek?] / [Adam Głowacki] / [Sebastyan Łapka] / [Jan Jeś] / [Matyasz Jeś] / [Marcin Jasiowicz] / [Wojciech Jasiowicz] / [Jan Taraszek? / Tarabzek?] / [Matyaszowa Tokarzowa]",
        "kategoria": "Długi miejskie / Sympla 1722",
        "opis_sprawy": "Dokończenie rejestru długów (Berko Moszkowicz 434 zł -> Summa Facit 1269 zł 7 gr) oraz pierwsza strona taryfy podatkowej { SYMPLA przy Elekcyi nowego Magistratu Miasta Kraśnika cum attinentiis in Anno 1722do d. 21 9bris postanowiona } w układzie dwukolumnowym: Kolumna 1 (Miasto i Na Podwalu: 29 osób, Summa 10 zł 27 gr) oraz Kolumna 2 (dalsze Miasto, Winiarze, Przedmieście Piasek: 29 osób, 17 zł 4 gr).",
        "kwoty_i_podatki": "Berko Moszkowicz: 434 zł (potrącić 135 zł 22 gr); Summa Facit długów: 1269 zł 7 gr; Sympla 1722 (kol. 1): 10 zł 27 gr; (kol. 2): 17 zł 4 gr",
        "transkrypcja": """Transportata Lateris Summa ........... zł 835 . 7
Berkowi Moszkowiczowi Długu dawnieyszemi
Kommissyami przyznanego y ręką J. W. Jmci
Dob[rodzieia] approbowanego ........... zł 434 . —
Aże tenże Berko pozostał z Rachunków Cztero-
letnich z Arendy Ratusza Magistratowi
zł 135. gr 22. Więc te zł 135. gr 22. in vim
Prowizyi temu się potrącaią, inney zaś Pro-
wizyi niepowinien od Miasta pretendować
ponieważ w Ratuszu Mieyskim ma Swoie
Commoditates.
                               Summa Facit zł 1269 . 7

SYMPLA przy Elekcyi nowego Magistratu Miasta
Kraśnika cum attinentiis in Anno 1722do d. 21 9bris postanowiona

[KOLUMNA 1: Miasto & Na Podwalu]       Złote | Grosze
Miasto.
Szymon Szankiewicz Burmistrz ..........   -   |   -
Gabryel Kowal .........................   -   |  16
Andrzej Jankowicz Szafarz .............   -   |   -
Wawrzyniec Roski [Broski?] buduiący ...   -   |   6
Andrzej Śmigura .......................   -   |   6
Franciszek Połokowicz .................   -   |  10
Wawrzyniec Pielaszkiewicz Burmistrz Ber   -   |   -
Adam Połokowicz Deputat ...............   -   |   -
Benedykt Strzałkowski .................   -   |  15
Łukasz Wienczurek .....................   -   |   6
Na Podwalu.
Stanisław Zdyb ........................   -   |  15
Woyciech Czostkiewicz .................   -   |  10
Wdowa Szymańska .......................   -   |   6
Marcin Koza ...........................   -   |  15
Sebastyan Kotlarz .....................   -   |  26
Marcin Panek ..........................   -   |  15
Jan Grymuza ...........................   -   |  10
Szymon Jankowicz ......................   -   |  15
Matyasz Zagoyski [Zagórski?] ..........   -   |  15
Jan Morel .............................   -   |   8
Matyasz Kuzyński ......................   -   |  12
Kazimierz Solecki .....................   1   |  10
Matyasz Nagórny buduiący ..............   -   |  10
Mikołay Okoń buduiący .................   -   |  12
Józef Ząbek ...........................   -   |  18
Jan Chrzanowski .......................   -   |   4
Kazimierz Barankiewicz ................   -   |  12
Jan Barankiewicz ......................   -   |  15
Jan Barankiewicz Stary ................   -   |  10
                                 Summa   10   |  27

[KOLUMNA 2: Miasto cd., Winiarze, Piasek] Złote | Grosze
Jan Kęmpa .............................   1   |  15
Kasper Frankiewicz Wóyt ...............   -   |   -
Błażey Stachowicz .....................   -   |   6
Kazimierz Smarowicz [?] ...............   -   |  15
Michał Kęmpka .........................   -   |  20
Woyciech Potęczny [Postny?] ...........   -   |  20
Jan Jardzyk ...........................   -   |  26
Winiarze.
Tomasz Kmieć [Kneć?] ..................   -   |   4
Jan Chudzik ...........................   -   |   8
Matyasz Maziarczyk ....................   -   |   3
Matyasz Pruszka .......................   -   |   3
Wawrzyniec Panek ......................   -   |  16
Jan Pyzik .............................   -   |   6
Marcin Hudzik .........................   -   |   4
Walek Szymański .......................   -   |   4
Przedmieście Piasek.
Andrzey Tkaczyk .......................   -   |  16
Michał Grządka ........................   1   |  12
Bartosz Antonik .......................   1   |   -
Szpakowa Wdowa ........................   -   |  10
Wawrzyniec alias Tokarczyk ............   -   |  16
Andrzey Ziętaczek [?] .................   -   |  20
Adam Głowacki Szafarz .................   -   |   -
Sebastyan Łapka .......................   1   |   8
Jan Jeś ...............................   1   |  20
Matyas Jeś ............................   -   |  20
Marcin Jasiowicz ......................   -   |  20
Tamże Woyciech Jasiowicz ..............   -   |  12
Jan Tarabzek [Taraszek?] ..............   -   |  20
Matyaszowa Tokarzowa ..................   1   |  10
                                 Summa  [17]  |  [4]""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 91,
        "pagina": "fol. 45v",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Maryasz Tkacz] / [Szymon Brodzik] / [Sebastyan Sucha] / [Marcin Żak] / [Mikołaj Nowaczek] / [Wojciech Tokarz] / [Bartosz Decyk] / [Bartosz Mędala] / [Andrzej Tokarczyk] / [Kazimierz Tokarczyk] / [Jan Kęmpa] / [Paweł Rymarczyk] / [Antoni Jajczyk] / [Kazimierz Bartoszek] / [Jakub Zycha] / [Jan Żak] / [Krzysztof Nowaczek] / [Tomasz Trayczak] / [Stanisław Decyk] / [Paweł Wiatrek] / [Sebastyan Madejczyk] / [Szymon Salamon] / [Marcin Wardęga] / [Wojciech Jardzyk] / [Jan Rodzonek] / [Stanisław Kieliszek] / [Marcin Kęmpka] / [Augustyn Piotrowczyk] / [Kazimierz Łysak] / [Stanisław Pyzik] / [Wawrzyniec Drąsik] / [Adam Plewnik] / [Bartosz Rzadkowski] / [Wojciech Dubay] / [Andrzej Sadowski] / [Wojciech Grząka] / [Szymon Wiatrek] / [Stanisław Biegay] / [Łukasz Wójcik] / [Tomasz Soley] / [Józef Jardzyk] / [Wojciech Koza] / [Wdowa Janczurkowa] / [Paweł Kudryś] / [Szymon Młynarczyk] / [Wojciech Piotrowczyk] / [Andrzej Szymek] / [Andrzej Pełonek] / [Jakub Trayczak] / [Stanisław Rzadkowski] / [Wojciech Kawka] / [Wdowa Grzymkowa] / [Wdowa Tomakowa] / [Tomasz Zdyb] / [Marcin Ćwieka Stary] / [Marcin Ćwieka Młody] / [Marcin Łucak] / [Adam Wilczyński] / [Franek Jardzyk] / [Bartosz Zdyb] / [Jan Gurela?] / [Matyasz Zięc Truskawka] / [Paweł Mazurek] / [Wdowa Wolakowa] / [Matyasz Kidacz] / [Szymon Truskawka] / [Wdowa Strażniczka] / [Wawrzyniec Jardzyk] / [Andrzej Boguta] / [Marcin Kęmpa] / [Wdowa Chodowa] / [Jan Posuniak] / [Marcin Zdybik] / [Grzegorzowa Pielaszkowiczowa] / [Łukasz Starobracik] / [Stanisław Bałara] / [Andrzej Zdyb] / [Jan Kowalik] / [Józef Piwowar] / [Marcin Piwowar] / [Jan Bogutka] / [Kazimierz Stachowicz] / [Szymon Dudek] / [Józef Macała] / [Stanisław Koczon] / [Wawrzyniec Kozioł] / [Marcin Bednarz] / [Jan Mordyowski] / [Tomasz Sawka] / [Marcin Pesla] / [Wdowa Antoniego Pesli] / [Matyasz Woźnica] / [Szymon Mularz] / [Wojciech Wardęga] / [Józef Młynarz]",
        "kategoria": "Sympla 1722",
        "opis_sprawy": "Druga strona taryfy podatkowej { Sympla z 21 XI 1722 r. } w układzie dwukolumnowym: Kolumna 1 (reszta Piasku, Przedmieście Zarzecze i Góry Podlesie — 47 osób, Summa 48 zł 17 gr) oraz Kolumna 2 (dalsze Góry i Podlesie — 48 osób, Summa 23 zł 21 gr). Sympla wszystka wynosi Summy zł 100 gr 10.",
        "kwoty_i_podatki": "Kolumna 1: 48 zł 17 gr; Kolumna 2: 23 zł 21 gr; Sympla wszystka: 100 zł 10 gr",
        "transkrypcja": """[KOLUMNA 1: Piasek cd., Zarzecze, Góry]   Złote | Grosze
Maryasz Tkacz buduiący ...............   -   |  15
Szymon Brodzik .......................   -   |  10
Sebastyan Sucha ......................   -   |  10
Marcin Żak [Celi?] ...................   1   |  20
Mikołay Nowaczek .....................   -   |  20
Woyciech Tokarz ......................   2   |   -
Bartosz Decyk ........................   -   |  20
Bartosz Mędala .......................   2   |   -
Andrzey Tokarczyk ....................   -   |  12
Kazimierz Tokarczyk ..................   1   |  10
Jan Kęmpa ............................   2   |   -
Paweł Rymarczyk ......................   1   |  15
Antoni Jayczyk .......................   1   |   -
Kazimierz Bartoszek ..................   -   |  20
Jakub Zycha ..........................   -   |  15
Jan Żak [Celi?] ......................   -   |  27
Krzysztof Nowaczek ...................   -   |   6
Thomasz Trayczak .....................   -   |  20
Przedmieście Zarzecze.
Stanisław Decyk ......................   -   |  12
Paweł Wiatrek buduiący ...............   1   |   -
Sebastyan Madeyczyk ..................   -   |  20
Szymon Salamon .......................   -   |  20
Marcin Wardęga .......................   -   |  20
Woyciech Jardzyk .....................   1   |  20
Jan Rodzonek .........................   1   |  10
Stanisław Kieliszek ..................   1   |  20
Marcin Kęmpka ........................   1   |   -
Augustyn Piotrowczyk .................   1   |  20
Kazimierz Łysak ......................   -   |  26
Stanisław Pyzik ......................   1   |   -
Wawrzyniec Drąsik ....................   1   |  10
Adam Plewnik .........................   -   |  20
Bartosz Rzadkowski ...................   1   |  10
Woyciech Dubay buduiący ..............   1   |  10
Andrzey Sadowski Pisarz ..............   -   |   -
Woyciech Grząka ......................   1   |   -
Szymon Wiatrek buduiący ..............   -   |  15
Stanisław Biegay .....................   1   |  20
Łukasz Wóycik ........................   1   |  20
Tomasz Soley .........................   -   |  26
Józef Jardzyk ........................   2   |   -
Woyciech Koza ........................   1   |  15
Janczurkowa Wdowa ....................   -   |  10
Paweł Kudryś .........................   -   |  26
Szymon Młynarczyk ....................   1   |   -
Woyciech Piotrowczyk .................   1   |   -
Góry Podlesie.
Andrzey Grzymek [Szymek] .............   -   |  20
                                 Summa  48   |  17

[KOLUMNA 2: Góry i Podlesie cd.]          Złote | Grosze
Andrzey Pełonek ......................   -   |  20
Jakub Trayczak .......................   1   |   -
Stanisław Rzadkowski .................   -   |  20
Woyciech Kawka .......................   -   |  20
Grzymkowa Wdowa ......................   -   |  10
Tomakowa Wdowa .......................   -   |  20
Tomasz Zdyb ..........................   -   |  10
Marcin Ćwieka Stary ..................   1   |   -
Marcin Ćwieka Młody ..................   -   |  25
Marcin Łucak .........................   -   |  20
Adam Wilczyński liber ................   -   |   -
Franek Jardzyk .......................   1   |  10
Bartosz Zdyb .........................   -   |  26
Jan Gurela [?] buduiący .............   -   |  26
Matyasz Zięć Truskawki ...............   -   |  26
Paweł Mazurek ........................   -   |  10
Wolakowa Wdowa .......................   1   |  10
Matyasz Kidacz .......................   -   |  12
Szymon Truskawka .....................   1   |  12
Wdowa Strażniczka uboga ..............   -   |  10
Wawrzyniec Jardzyk ...................   -   |  26
Andrzey Boguta buduiący ..............   1   |  10
Marcin Kęmpa .........................   -   |  15
Chodowa Wdowa ........................   -   |   6
Jan Posuniak .........................   -   |  10
Marcin Zdybik ........................   -   |   6
Grzegorzowa Pielaszkowiczowa .........   -   |   3
Łukasz Starobracik ...................   -   |   3
Stanisław Bałara .....................   -   |   4
Andrzey Zdyb .........................   -   |   6
Jan Kowalik ..........................   -   |   6
Józef Piwowar u Psotki wiersza [?] ...   -   |   6
Marcin Piwowar .......................   -   |   6
Jan Bogutka ..........................   -   |   6
Kazimierz Stachowicz .................   -   |   6
Szymon Dudek .........................   -   |   6
Józef Macała .........................   -   |   3
Stanisław Koczon .....................   -   |   3
Wawrzyniec Kozioł ....................   -   |   3
Marcin Bednarz .......................   -   |   6
Jan Mordyowski .......................   -   |   6
Tomasz Sawka .........................   -   |   6
Marcin Pesla .........................   -   |   6
Wdowa Antoni Pesli ...................   -   |   3
Matyasz Woźnica ......................   -   |   3
Szymon Mularz ........................   -   |   3
Woyciech Wardęga .....................   -   |  10
Józef Młynarz Mieyski ................   -   |   6
                                 Summa  23   |  21

Sympla wszystka wynosi Summy zł 100 gr 10.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 92,
        "pagina": "fol. 46r (45/46)",
        "data_rok": "1722",
        "osoby_i_podmioty": "[Berko Felix] / [Samuel Wierzbowski] / [Tomasz Józef Zamoyski]",
        "kategoria": "Ordynacja / Dekret ordynacki",
        "opis_sprawy": "Zakończenie ordynacji z 21 XI 1722 r.: odesłanie pretensji Synagogi Kraśnickiej (5833 zł 2 gr, 29 zł, 1607 zł 14 gr) do decyzji Ordynata, konfiskata domu Berka Felixa (z pastwiska i dekretu poprzedniej komisji), podpis komisarza Samuela Wierzbowskiego oraz własnoręczna rezolucja ordynata Tomasza Józefa Zamoyskiego z 30 I 1723 r. o proporcjonalnym rozkładzie długów między katolików i Żydów.",
        "kwoty_i_podatki": "Roszczenia Synagogi: 5833 zł 2 gr (1708), 29 zł (1709), 1607 zł 14 gr (1711); data rezolucji ordynackiej: 30 I 1723 r.",
        "transkrypcja": """Pretendowała Synagoga Kraśnicka aby Długi u Chrześcian
całego Pospólstwa maiące, dawnieyszemi Kommissyami
przyznane circa Electiones, iako to circa Electionem Anni
1708vi przyznana im Summa za Miasto wydana Zło-
tych Pięć Tysięcy Osmset Ośmdziesiąt Trzy groszy dwa
dziesta Osm [?], circa Electionem 1709ni Złotych Dwadzie-
ścia Dziewięć, Item circa Electionem 1711. Złotych Ty-
siąc Sześćset Siedm groszy czternaście, ale uważaiąc
że w Mieście iuż bardzo mało Mieszczan zostało
którzy by implacie y prawie sami Żydzi wszystko Miasto
osiedli tak Domy jako y Place Chrześciańskie. Uważaiąc
że Chrześcianie Żydom tey Summy wypłacić niemogą.
Więc pro resolutione tego Punktu Miasto odsyłam do
Klemencyi J.W. Jmci Dobrodzieia. Szynkowanie Go-
rzałek w Niedziele y w Święta z rana aż do iedena-
stey dawnieyszemi Kommissyami zakazane, y teraz
zaleca się Sławetnemu Magistratowi żeby przestrze-
gał, aby Żydzi nie szynkowali z rana y nie kurzyli
Gorzałek.

Berek Felix przeszłą Kommissyą osądzony y Dom
Jego Konfiskowany ponieważ per temerarium
Ausum Żydzi przeciwko Dekretowi Kommissarskie-
mu libere sobie dysponowali do Decyzyi J.W.
Jmci Dobrodzieia reservatur. [dopisek: Dom Berka Felixa na Pana odebrać zlecam]
Te tedy Punkta wszystkie wyżey wyrażone dobrego
porządku postanowione aby Sławetny Magistrat
obserwował y do Samego Skutku przyprowadził
Serio zaleca się.

Regestra wszystkie Percept y Expens porachowaw-
szy podpisawszy Miastu zapieczętowane oddaię.

Samuel Wierzbowski mpa [dopisek: y ninieysze Żydowskich
do karmików nie narażam bo ci na Karbku y Taksy
robią aby bez szkody to mogą począć]

Na te długi się przychylam przed niestarać się które Żydzi u
Chrześcian w Miasteczku Kraśniku pretenduią y maią przez
Kommissye przyznane sobie, więc tych pretensyi Deliguję aby
proportione Dueta Catholicy Żydom co na nich przypadnie
Zapłacili, ostatek zaś ma przepaść, ponieważ Żydzi Ka-
tolickie posiedli grunty y place więc y siebie y Katolików
oskupowali, to tylko Katolicy maią swoię część zapła-
cić według proporcyi. Dat. Zamość d. 30 Jan[uarii] 1723.

T. Zamoyski mp.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 93,
        "pagina": "fol. 46v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Michał Zdzisław Zamoyski] / [WJP Borysowski?] / [JM Pan Błażejowski] / [Icko Jarosławski] / [Rochla Żydówka] / [Maryanka Żydówka] / [Wanat] / [Icko Dawidowicz] / [JM Pan Jeziorkowski]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog i pierwsza część Percepty z piątku 27 II 1728 r. (blisko przed św. Kazimierzem) z ramienia nowego ordynata Michała Zdzisława Zamoyskiego, Łowczego Koronnego. Rozliczenie okresu 21 XI 1722 – 27 II 1728 r.: 72 symple po 100 zł 10 gr (7224 zł), pogłówne (1508 zł 12 gr), pożyczki od dzierżawcy Borysowskiego (1600 zł), Błażejowskiego (152 zł), Icka Jarosławskiego (261 zł), Rochli Żydówki (20 zł), Maryanki Żydówki (29 zł), Wanata z Urzędowa (10 zł), Icka Dawidowicza (90 zł) i administratora Jeziorkowskiego (50 zł). SUMMA: 14 220 zł 27 gr.",
        "kwoty_i_podatki": "72 symple: 7224 zł; pogłówne: 1508 zł 12 gr; Borysowski: 1600 zł; Błażejowski: 152 zł; Icko Jarosławski: 261 zł; Rochla: 20 zł; Maryanka: 29 zł; Wanat: 10 zł; Icko Dawidowicz: 90 zł; Jeziorkowski: 50 zł; SUMMA: 14220 zł 27 gr",
        "transkrypcja": """In Nomine Domini Amen.
Działo się w Mieście Kraśniku w Piątek blisko przed Świę-
tem Kazimierza Roku Tysiącznego Siedmsetnego
Dwudziestego Ósmego, Dnia 27 Lutego.

Ponieważ ab Anno 1722do dla rożnego zatrudnienia
Elekcya Magistratu nowego bydź niemogła (lubo quot-
annis według Praw Miastu temu danych) bydź ma
więc gdy czasu wolnieyszego Pan Bóg użyczył czyniąc
zadosyć Funkcyi moiey od Jaśnie Wielmożnego Jmci Pa-
na Michała na Zamościu Ordynata Zamoyskiego Łow-
czego Koronnego Pana y Dobrodzieia moiego na mnie wło-
żoney a Pana y Dziedzica Miasta tego, tudzież akceptuiąc
Pospólstwa ukrzywdzonego tak od PP. Radnych iako też y
od Synagogi tuteyszey Kraśnickiey ziechawszy tu do Miasta
Kraśnika ad rem ipsam to iest ad excipiendas rationes
Perceptorum et Expensarum Prowentów Miasta y Składek
wszelakich przystąpiłem, które to Percepty a die 21 9bris
Anni 1722di ad diem 27 February Anni 1728ui są
takowe:

Naprzód wybranych Sympel in Nro 72. a die 21 9bris
Anni 1722di ad diem 27 February Anni 1728ui
każda Sympla wynosząca po zł 100. gr 10 efficit zł 7224 . 15 [?]
Pogłównego według Regestrów wybrano ............. zł 1508 . 12
Pożyczanych u Wiel: Jm Pana Borysowskiego na ten
czas Dzierżawcy będącego ........................ zł 1600 . —
Pożyczanych u Jm Pana Błażejowskiego podczas
Kommissyi y na dopłacenie Pogłównego ............ zł  152 . —
U Icka Jarosławskiego na Grobelne y na Grana-
dyerów konnych in vim Porcyi .................... zł  261 . —
U Rochli Żydówki na dopłacenie Pogłównego ....... zł   20 . —
U Maryanki Żydówki na Granadyerów konnych ....... zł   29 . —
Od Wanata z Urzędowa Interesu ................... zł   10 . —
U Icka Dawidowicza na woły dla Jaśnie Wiel-
możnego Jmci Dobrodzieia ........................ zł   90 . —
Pożyczanych u Jm Pana Jeziorkowskiego Admini-
stratora Stróskiego na Granadyerów y Puszka-
rzów ............................................ zł   50 . —

SUMMA ........................................... zł 14220 . 27 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 94,
        "pagina": "fol. 47r (46/47)",
        "data_rok": "1728",
        "osoby_i_podmioty": "[JM Pan Rotmistrz] / [Moszek Szymonowicz] / [Leybuś Hayzykowicz] / [Moszek Szymszewicz] / [WJP Borysowski?] / [JM Pan Błażejowski] / [Szymon Rojski] / [JM Pan Jeziorkowski] / [Kacper Frankowicz] / [Adam Wilczyński] / [Wawrzyniec Pilaszkiewicz] / [Adam Połokowicz] / [Pinkwas Dawidowicz] / [Berko Moszkowicz] / [Lachman Szlomowicz] / [Józef Wilk] / [Moszek Gorayski]",
        "kategoria": "Rachunki przedelekcyjne",
        "opis_sprawy": "Dokończenie Percepty z 27 II 1728 r. (pożyczki od JM Pana Rotmistrza 52 zł 15 gr, Moszka Szymonowicza 150 zł, Leybusia Hayzykowicza 60 zł, Moszka Szymszewicza 72 zł, od Synagogi na mury 300 zł, retenta ratuszne 135 zł 24 gr, prowent Ratusza za 5 lat i kwartał 1050 zł -> Summa Prowentu: 16 049 zł 6 gr) oraz pierwsza część Expensy (pogłówne 2555 zł 20 gr, granadierzy 1646 zł 13 gr, puszkarze 409 zł, parkanowe 200 zł, WJP Borysowski 1289 zł 3 gr, Błażejowski 167 zł, Bojski [Rojski] 44 zł 15 gr, Frankiewicz 142 zł 23 gr, Pinkwas 104 zł, Berko 234 zł -> Summa: 8020 zł 7 gr).",
        "kwoty_i_podatki": "Transport: 14220 zł 27 gr; Summa Prowentu: 16049 zł 6 gr; Expensa: pogłówne 2555 zł 20 gr, granadierzy 1646 zł 13 gr, puszkarze 409 zł, parkanowe 200 zł, Borysowski 1289 zł 3 gr, Berko 234 zł; Summa częściowa Expensy: 8020 zł 7 gr",
        "transkrypcja": """Transport .......................... zł 14220 . 27

Pożyczanych u Jm Pana Rotmistrza w Kraśniku będącego
Czerwonych złotych trzy na Granadyerów konnych zł   52 . 15
U Moszka Szymonowicza na Podwody poselskie ... zł  150 . —
U Leybusia Hayzykowicza na Granadyerów konnych  zł   60 . —
Item u Moszka Szymszewicza na Granadyerów y Puszkarzów 72 . —
Od Synagogi Kraśnickiey na Reparacyą murów y Bram 300 . —
Retent Pozostało u Ratusznego według Rachunku 1722 135 . 24
Z Ratusza Prowentu co Rocznie po zł 200. za lat Pięć y
ienden Kwartał uczyni Summy .................. zł 1050 . —

Summa wynosząca Prowentu uczyni ............... zł 16049 .  6

Z których to Percept takową Pokazuią Expensę:
Na dopłacenie Pogłównego z Nacyi Chrześciańskiey
excepto Żydów którzy per medium tak Pogłówne
iako y wszystkie Podatki płacą wypłacili a
data superius expressa za Rath 10 zapłacili na
Rathę iednę po zł 255 groszy 17 efficit ..... zł 2555 . 20
Groszowego od Pogłównianych Pieniędzy .......... zł   65 . —
Kwitowego Przy oddawaniu Pieniędzy ............ zł   22 . —
Wliczonych Pieniędzy Pogłównianych ............ zł   21 . 29
Na wikt tymże odbieraiąc Pieniądze Pogłównia-
ne w Mieście bez ten czas expensy iest ........ zł   96 . 22
Granadyerom Porcyi Letnich y Zimowych ......... zł 1646 . 13
Puszkarzom należytego Solarium ................ zł  409 . —
Parkanowego ................................... zł  200 . —
W. Jmci Panu Borysowskiemu Dzierżawcy na ten
czas będącemu zaciągnionego długu wypłacili ... zł 1289 .  3
Jmci Panu Błażejowskiemu długu zaciągnionego
wypłacili y z Prowizyą ...................... zł  167 . —
Jmci Panu Boyskiemu [Rojskiemu] z Prowizyą ..... zł   44 . 15
Jmci Panu Jeziorkowskiemu Administratorowi .... zł   50 . —
Jmci Panu Rotmistrzowi pożyczanych Pieniędzy .. zł   55 .  5
Kasprowi Frankiewiczowi Wóytowi długu ......... zł  142 . 23
Adamowi Wilczyńskiemu Burmistrzowi ............ zł   35 . 15
Wawrzyńcowi Pielaszkiewiczowi Burmistrzowi .... zł   29 . —
Adamowi Połokowiczowi Deputatowi .............. zł   20 . —
Pinkwasowi Dawidowiczowi długu dawnego ........ zł  104 . —
Berkowi Moszkowiczowi Ratusznemu .............. zł  234 . —
Lachmanowi Szlomowiczowi długu ................ zł   21 . 17
Józefowi Wilkowi długu dawnego ................ zł   14 . —
Moszkowi Gorayskiemu długu .................... zł   20 . —

SUMMA ......................................... zł 8020 .  7""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 95,
        "pagina": "fol. 47v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Icko Dawidowicz] / [Icko Jarosławski] / [Rochla Żydówka] / [Maryanka Żydówka] / [Szymon Moszkowicz] / [Leybuś Hayzykowicz] / [WJP Borysowski?] / [Berko Moszkowicz] / [P. Sadowski] / [Adam Połokowicz] / [Adam Wilczyński]",
        "kategoria": "Rachunki przedelekcyjne / Expensa",
        "opis_sprawy": "Dokończenie Expensy z 27 II 1728 r. (Transport 8020 zł 7 gr): spłaty dla Icka Dawidowicza (101 zł 29 gr), Icka Jarosławskiego (261 zł + 26 zł 3 gr), Lechli Żydówki (50 zł), Maryanki Żydówki (29 zł 3 gr), Szymona Moszkowicza (200 zł), Leybusia Hayzykowicza (62 zł), na bramy i mury (260 zł), podwody i pogorzelców budzyńskich (1220 zł), retenta (1252 zł i 900 zł), potoczne expensa (2433 zł 26 gr) oraz wydatki Berka Ratusznego (m.in. P. Sadowski pisarz 290 zł, Adam Połokowicz 120 zł, barwa sługi i stróżów 120 zł 10 gr, Boże Ciało 54 zł). SUMMA EXPENSY: 16 049 zł 6 gr.",
        "kwoty_i_podatki": "Transport: 8020 zł 7 gr; spłaty Żydom: 101 zł 29 gr, 261 zł, 26 zł 3 gr, 50 zł, 29 zł 3 gr, 200 zł, 62 zł; bramy i mury: 260 zł; podwody i pogorzelcy: 1220 zł; retenta: 1252 zł + 900 zł; potoczne: 2433 zł 26 gr; P. Sadowski: 290 zł; SUMMA EXPENSY: 16049 zł 6 gr",
        "transkrypcja": """Transport ...................... zł 8020 .  7

Ickowi Dawidowiczowi długu z Prowizyą ........ zł  101 . 29
Ickowi Jarosławskiemu co pożyczył na Granadyerów kon-
nych y na Grobelne wypłacone ................. zł  261 . —
Temuż Ickowi Prowizyi od Pieniędzy ............ zł   26 .  3
Lechli Żydówce co pożyczyła na dopłacenie Pogłównego tu-
dzież długu za wóytostwa P. Wilczyńskiego p[rzydano] zł   50 . —
Maryance Żydówce zaciągnionego długu wypłacili  zł   29 .  3
Szymonowi Moszkowiczowi długu z Prowizyą ...... zł  200 . —
Leybusiowi Hayzykowiczowi długu z Prowizyą .... zł   62 . —
Na Reparacyą Bram y Murów około miasta ........ zł  260 . —
Pożyczonych na Podwody różne iako też Pogorzelcom Bu-
dzyńskim z Sympel wyżey wyrażonych ........... zł 1220 . —
Na Retentach pozostałych u Ludzi według Symplów zł 1252 . —
Na Retentach pozostałych Pogłównianych ........ zł  900 . —
Na Potoczne Expensa ........................... zł 2433 . 26
Jmć P. Borysowskiemu Berko Ratuszny wypłacił z
Jatek Rzeźnickich na okupno ................... zł   90 . —
Za wóytostwa P. Wilczyńskiego długu Berka Ratusznego zł   23 . —
Niedotrzymiąc do Roku Ratusza defalki ma ...... zł   25 . —
Pisarzowi Mieyskiemu P. Sadowskiemu zasług .... zł  290 . —
P. Wóytowi y PP. Burmistrzom z Ratusza ....... zł   40 . —
Adamowi Połokowiczowi Deputatowi .............. zł  120 . —
Z Uniwersałami Poselcowi do Rzeszowa na Try-
bunał Zamoyski Posłańcom ...................... zł   24 . —
Za Sukmany Boty y na Suplement tak Słudze
Mieyskiemu iako też Strażnikom wydano ........ zł  120 . 10
Na Reparacyą Ratusza wydał na Rzemieślnika
iako też Gonty, Gwoździe, y za łatę y okna ... zł   72 . 22
Żydom w Mieście którzy chędożyli .............. zł   10 . 18
Za Siano podczas Kommissyi y Papier y za Procą
na Boże Ciało y na inne expensa według Regestru zł   54 . —
Niedobranych z Jatek Rzeźnickich .............. zł   95 . —
Niedobranych z Szeflowego od Szynkarzów ....... zł  203 . —

SUMMA EXPENSY ................................ zł 16049 .  6

Naddanych przez Pana Wóyta zł 100 teraz
in Apprecio 1728ui od Berka Ratusznego cur[rens]
zostaie na koniec Expens według Regestrów Ra-
chunkowych i to się Pokazało.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 96,
        "pagina": "fol. 48r (47/48)",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Kacper Frankowicz] / [Wawrzyniec Pilaszkiewicz] / [Adam Połokowicz] / [Adam Wilczyński] / [Maciej Kuzyński] / [Andrzej Sadowski] / [Jan Chrzanowski] / [Adam Nowacki] / [Józef Zadała? / Ladała?]",
        "kategoria": "Elekcja Magistratu / Ordynacja",
        "opis_sprawy": "Elekcja nowego Magistratu Kraśnika z 27 II 1728 r.: wójt Kasper Frankiewicz [Frankowicz], burmistrzowie Wawrzyniec Pielaszkiewicz, Adam Połokowicz, Adam Wilczyński i Maciej Kuzyński, deputat na Trybunał Zamoyski Andrzej Sadowski, pisarz miejski Jan Chrzanowski, szafarze Adam Nowacki i Józef Zadała? [Ladała?]. Przysięga oraz punkt 1. ordynacji o odzyskaniu odpisów zagubionych przywilejów miejskich z archiwum zamkowego w Zamościu.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Po zakończonych modo ut superius Rachunkach do obrania no-
wego Magistratu (kazańszy konwokować Miasta Pospólstwo
Przedmieściów tudzież Cechy obwieszczony toż u naypierwszey
Przystąpieniem nakłoniwszy się ad vota tak dawnieyszych Burmi-
strzów Chrześcian, Cechmistrzów, całego Pospólstwa tudzież Przed-
mieszczan z których każdy osobności tak na Wóyta iako y
Burmistrzów wydawał obrani są ci:

Na Urząd Wóytowski Zacnie Sławetny
Kasper Frankiewicz

Burmistrze { Sławetny Wawrzyniec Pielaszkiewicz
           { Sławetny Adam Połokowicz
           { Sławetny Adam Wilczyński
           { Sławetny Maciey Kuzyński

Na Trybunał Zamoyski Sławetny Andrzey Sadowski Deputat.
Na Pisarstwo Mieyskie obrany iest Jan Chrzanowski.
Adam Nowacki  }
Józef Zadała  } Szafarze alias Exactores.

Ci tedy wszyscy Noviter Electi observata Juris Solennitate
każdy na swoy urząd sub fidelitate (excepto Deputa który
ad Praestandam Juramentum officij Suj na Trybunał się Za-
moyski odsyła) flexis Genibus in facie Communitatis Ju-
rament wykonali którym Powinszowawszy co należy Urzę-
du dobrego do dobra Pospolitego utrzymania Pospólstwa zalecam
y ten Dekretem electionis Imieniem samego Jaśnie Wielmożne-
go Jmci Dobrodzieia:

1mo. Ponieważ Prawa te PP. Radnym zaleciłbym aby o Prawo które
iest fundamentem tak Powagi Miasta iako y Dobra Pospolite-
go w Mieście, a to sami niewiedzą iak go stracili y od lat kil-
kunastu niemaią nie tylko Oryginału ale nawet et copiam Praw
niemaią ani Produkuią u J.W. Jaśnie Wielmożnego Jmci Do-
brodzieia starać się a tego neglexerant za co powinni by bydź
karani. Teraźnieyszemu Sławetnemu Magistratowi Propter
et Principali zaleca się aby dla utrzymania ich samych y ubo-
gich z Pospólstwa omnino starać się Supplikuiąc do Jaśnie Wiel-
możnego Jmci Dobrodzieia Pana swego Dziedzicznego aby z Kleno-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 97,
        "pagina": "fol. 48v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski]",
        "kategoria": "Ordynacja miejska / Prawo magdeburskie",
        "opis_sprawy": "Punkty 2–5 ordynacji z 27 II 1728 r.: nakaz kupienia w ciągu 6 niedziel księgi Saxona alias Porządku Prawa Magdeburskiego ze składki pospolitej pod karą 6 grzywien, odbywanie sądów wójtowskich i radzieckich raz w tygodniu, zakaz zbędnych wydatków na podarki i podwody oraz przypomnienie deklaracji T. Zamoyskiego z 30 I 1723 r. o proporcjonalnym rozkładzie długów między katolików i Żydów.",
        "kwoty_i_podatki": "Kara 6 grzywien (za brak zakupu Prawa Magdeburskiego w ciągu 6 niedziel)",
        "transkrypcja": """acyi Swoiey Pańskiey ad normam inszych Miast w Państwie Or-
dynacyi Zamoyskiey y im Prawa nadawał.

2do. A kiedy dla dobrego Porządku nie którzy też dla objaśnienia
Prawa żadnego Saxona alias Porządku Prawa Magde-
burskiego niemaią z czego by się tak w Sądach Wóytowskich
y Radzieckich przy wydawaniu Sentencyi informować mogli, a
ten w stachaniu Przysiąg ieżeliby takich potrzeba było rze-
telniey wyciągowali. Więc Teraźnieyszemu Magistratowi
zaleca się, aby in Spatio Niedziel Sześciu sub poena Grzy-
wien Piętnastu na każdego z osoby ich irremissibiliter za-
łożonych z Składki pospolitey ten Saxon alias Porządek
Prawa Magdeburskiego kupili y on pro commodo communi-
tatis chowali.

3tio. Ponieważ zaś szczupłość ta znayduie się w Mieście Po-
spólstwa dlaczego niemogą bydź zagęszczone sądy tak Ław-
towskie iako y Radzieckie Sądy, więc do wszelkich Sądów
tak Urząd Wóytowski z Ławnikami iako y Radziecki na
raz zasiadać maią które mogą dwa razy w Tydzień raz w ka-
żdy Srodę y Piątek z rana o 8mey odprawować y sądzić,
chyba żeby się trafiła Gosczinna sprawa iaka tę na przy-
wódzkę do niepotrzebnych kosztów Gościa każdego czasu
rozsądzić maią.

4to. Ponieważ teraz Pokazało się w teraźnieyszych Rachun-
kach tak wszelka expensa Potoczna iako to Doratwy tu-
dzież y różne wiktualia na przeieżdzaiących. Zaczem
zaleca się Sławetnemu Magistratowi aby tych Expen[s]
niebyło bo to iest uciemiężenia Pospólstwa, więc nie-
potrzebney Expensy iako to niepotrzebne darowizny, iardy
Podwody gdy co się niesłusznego Pokaże w przyszłych
Rachunkach to PP. Radni de proprio z osoby swoiey
Pospólstwu rekompensować będzie musiał.

5to. Jest też w tey Księdze po wyżey Die 30 January 1723tio Ao
Deklaracya J.P. Jaśnie Wielmożnego Jmci Dobrodzieia aby
według żydowskiej Siedmtysięcy Pięćset Dziewięćset czter-
dzieści Polskich PP. Mieszczanie ad Proportionem osiadłości
Swoiey w Mieście quantitatem iaka się Pokaże oddali co""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 98,
        "pagina": "fol. 49r (48/49)",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 5–8 ordynacji z 27 II 1728 r.]",
        "kategoria": "Ordynacja miejska / Straż i jatki",
        "opis_sprawy": "Dokończenie punktu 5. (rewizja komorników, winnic i żydowskich domów) oraz punkty 6–8 ordynacji z 27 II 1728 r.: straż nocna przeciw ogniowi i złodziejom (1 stróż od Chrześcian, 1 od Żydów), zakaz żenienia się parobków wiejskich w mieście i przedmieściach oraz nakaz sprzedaży mięsa przez rzeźników wyłącznie w jatkach przy Ratuszu.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """że dotychczas non subsecutum, a Żydzi równą Kwestią to iest spół-
nie z Chrześciany grosz a grosz na każdy Składkę mięszka-
iąc uważaią iż Żydów aż za dosyć y długi tak wielkie
myślami. Przyznanego y stwierdzonego Ku odbieraniu z Po-
spólstwa do Składek przykładać muszą, iako y na Kośtownie Po-
dowe. Więc Sławetnemu Magistratowi pilno zalecam aby uczy-
niwszy rewizyą tak w Mieście iako y koło miasta po Wałach
mieszkaiących Katolików tudzież po Przedmieściach y w
Winnicach Winniarzów Siedzę tędy Gospodarza tak w Mieście
iako y po Przedmieściach z Żonami z Synami czeladzią Ko-
mornikami Katolików wynalazszy może założyć y Żydostwa
we wszystkich Domach Chałupkach Gospodarzów Synów Ży-
dów komorników Starzecych wszystkie osoby w komput pora-
chowawszy na osoby kwotę na Pogłówne należącą rozmiarko-
wali y uważaiąc precię osób tak Chrześciańskiey iako y Ży-
dowskiey dostatnieyszy aby więcey płacili niż ubożsi.

6to. Ponieważ dla wszelkiego bezpieczeństwa iest Straż no-
cna Potrzebna tak dla ognia iako też y Złodzieia, iakoż
było dawnieyszemi Elekcyami zalecono aby ieden Stróż
od Chrześcian a drugi od Żydów toż się y teraz zaleca Ma-
gistratowi żeby ieden od Chrześcian drugi od Żydów in
quantum zaś zaniedbał by o tym Strażce tedy się po-
zwala Żydom aby go trzymali y płacili iednemu de
proprio a drugiemu z Baniowego co należy do Magistratu.

7mo. Ma y tego Magistrat przestrzegać aby się niepozwalali
ze Wsiów Parobkom tak w Mieście iako też y na Przed-
mieściu żenić a niechay się w Mieście Mieszczanina
Przedmieszczanin na Przedmieściu ponieważ przez
to Wsie Pustaszeią a w Mieście z takich Pożytku niema.

8vo. Ponieważ Jatki blisko Ratusza Rzeźnickie są do mie-
dziania wystawione są z których Rzeźnicy Mięsne
dawać a Magistratowi Jateczne płacić powinni więc Serio
wszystkim Rzeźnikom przykazuiemy aby się żaden Rze-
źnik na Siedzeniu mięsa nie ważył Przedawać ale w Jat-
kach a ieżeliby się a data pokazac miał na którego
y Rytowie równie z osób składali aby kwota do Grodu
należąca od Niech wynikała.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 99,
        "pagina": "fol. 49v",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — przepisy o winiarzach, pisarzu i parkanach]",
        "kategoria": "Ordynacja miejska / Winiarze",
        "opis_sprawy": "Dokończenie ordynacji z 27 II 1728 r.: kara 20 grzywien za sprzedaż mięsa poza jatkami, przepisy o Winiarzach (niepociąganie do wart miejskich, ochrona przeciwpożarowa winnic), obowiązki i pensja pisarza oraz deputata, konserwacja parkanów naprawionych za składkę żydowską, pensja sługi miejskiego i nadzór nad więzieniem.",
        "kwoty_i_podatki": "Kara 20 grzywien (dla rzeźników); wspomniana dawna składka żydowska na parkany",
        "transkrypcja": """żeby mięso na siedzeniu przedawać miał takowy każdy Grzy-
wien Dwadzieścia inremissibiliter Połowy na Skarb a Po-
łowy na potrzeby Miasta zapłacić powinien.

Winiarze tak na winnicach iako y Żydowskich robiący
ponieważ robią in Emolumentum Skarbu y na wygodę Mia-
sta, aby do żadnych Usług mieyskich ani na warty do PP.
Radnych ani do więźniów nie byli pociągani zaleca
się Sławetnemu Magistratowi maiąc y to w respekty
aby Strzeż Boże gdy Winiarz odeidzie Strzeż Boże żeby
się ogień nie pokazał przez co by tak Miasto iako y Przed-
mieście w reynę pójść miało.

Pisarzowi Mieyskiemu Pensya naznaczona iest w da-
wnych Elekcyach tudzież y Deputatowi aby Pisarz
należycie swoiey funkcyi jako y Deputat należycie swey
strzegał aby każdy swoią funkcyą odbierał y należycie
pilnował to iest aby Deputat żadney kadencyi nie
opuszczał a Pisarz aby należycie tak Regestra jako
też y Protokuł aby należycie Dekreta indukował.

Gdy zaś Przeszłą Elekcyą nakazanych wypłacili Żydzi Zło-
tych kilkaset na Reparacyą Parkanów, iż po części są
Parkany reparowane więc y to Rekommenduię Sła-
wetnemu Magistratowi aby miał na tym animadwer-
syą żeby te Parkany w ruynę nie poszły y nie porozbierano
ich.

Słudze mieyskiemu przez któregosy Miasto obeyść nie
może aby zdawna Pensya postanowiona wypłacona
była.

Więzienie Mieyskie aby dobrą opatrznością mieli to się za-
leca Sławetnemu Magistratowi.

Postanowiony Regestr do wypłacenia Składek na wszelkie
potrzeby mieyskie aby był wybrany bez wszelkich retent
zalecam Sławetnemu Magistratowi aby to miał w""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 100,
        "pagina": "fol. 50r (49/50)",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Michał Zminda] / [Szymon Szankiewicz] / [Wdowa Szczygłowa? / Sabigłowa?] / [Benedykt Strzałkowski] / [Łukasz Wieczorek] / [Adam Połokowicz] / [Wawrzyniec Pilaszkiewicz] / [Stasar Połokowicz?] / [Jędrzej Szankiewicz] / [Szymon Dudek] / [Jan Połokowicz] / [Stanisław Zdyb] / [Jan Zdyb] / [Wojciech Czostkiewicz] / [Marcin Piwowar] / [Wdowa Szymańska] / [Marcin Koza] / [Jan Mordelowski? / Gordelowski?] / [Stanisław Sidaczyk?] / [Jan Chudzik] / [Marcin Panek] / [Matyasz Traszka] / [Jan Grymuza] / [Kazimierz Stachowicz] / [Szymon Jankowicz] / [Antoni Latoszowicz] / [Matyasz Zagayski] / [Jan Moryk? / Morys?] / [Maciej Kuzyński] / [Jędrzej Zdybowicz] / [Józef Latoszowicz] / [Michał Posuniak] / [Mikołaj Okoń] / [Matyasz Nagórny] / [Jan Kępa] / [Kazimierz Barankowicz] / [Jan Barankowicz] / [Wawrzyniec Jardzyk] / [Jan Bogutka] / [Jędrzej Bogutka] / [Wdowa Strażnicka] / [Szymon Trzaskawka]",
        "kategoria": "Sympla 1728",
        "opis_sprawy": "Zakończenie ordynacji z 27 II 1728 r. (comiesięczne rachunki szafarzy) oraz pierwsza strona nowej taryfy podatkowej { Sympla przy Elekcyi Nowego Magistratu Miasta Kraśnika cum attinentiis in Anno 1728uo d. 2 Mar[tii] postanowiona } z 2 III 1728 r. w układzie dwukolumnowym: Kolumna 1 (23 pozycje, SUMMA 5 zł 20 gr) oraz Kolumna 2 (23 pozycje, SUMMA 7 zł 9 gr).",
        "kwoty_i_podatki": "Kolumna 1: 5 zł 20 gr; Kolumna 2: 7 zł 9 gr",
        "transkrypcja": """animadwersyi y Szafarzów doglądał (Ponieważ Szafarze Pen-
syą swoią za to maią).

Rachunki co miesiąc z wybranych Składek y Expensy in Prae-
sentia Całego Magistratu aby zawsze Szafarze czynili
gdzie każdy Rezydent za swoiey Rezydencyi Regestr podpisywać
powinien będzie.

Te tedy Punkta y Przestrogi Sławetny Magistrat Serio ma
mieć animadwersyi każdy swoiey tak P. Wóyt jako y Ra-
dni przestrzegać maią pod utratą Urzędów pod Sądem y Po-
zwami.

Sympla przy Elekcyi Nowego Magistratu Miasta
Kraśnika cum attinentiis in Anno 1728uo d. 2 Mar[tii] postanowiona

[KOLUMNA 1]                            Złote | Grosze
Michał Zminda ........................   -   |  23
Tenże z Szafrankowskiey ..............   -   |  15
Szymon Szankiewicz ...................   -   |  10
Wdowa Sabigłowa [Szczygłowa?] .......   -   |   6
Benedykt Strzałkowski ................   -   |  24
Łukasz Wieczorek .....................   -   |   2
Adam Połokowicz Burmistrz ............   -   |   -
Wawrzyniec Pielaszkiewicz Burmistrz ..   -   |   -
Stasar z Chałupy Połokowicza .........   -   |   3
Jędrzey Szankiewicz ..................   -   |  12
Szymon Dudek .........................   -   |   6
Jan Połokowicz .......................   -   |  20
Stanisław Zdyb .......................   -   |  12
Jan Zdyb tamże .......................   -   |   3
Woyciech Czostkiewicz ................   -   |  15
Marcin Piwowar .......................   -   |   3
Wdowa Szymańska ......................   -   |   3
Marcin Koza z chałupy ................   -   |   8
Jan Mordelowski [Gordelowski?] .......   -   |   6
Stanisław Sidaczyk [?] ...............   -   |   6
Jan Chudzik ..........................   -   |   8
Marcin Panek .........................   -   |   3
Matyasz Traszka ......................   -   |   8
                                 SUMMA   5   |  20

[KOLUMNA 2]                            Złote | Grosze
Jan Grymuza ..........................   -   |  12
Kazimierz Stachowicz .................   -   |   3
Szymon Jankowicz .....................   -   |   6
Antoni Latoszowicz ...................   -   |  10
Matyasz Zagayski .....................   -   |   2
Jan Moryk [Morys?] z chałupy .........   -   |   6
Mat. Kuzyński Burmistrz ..............   -   |   -
Jędrzey Zdybowicz ....................   -   |   8
Józef Latoszowicz ....................   -   |   6
Michał Posuniak ......................   -   |   6
Mikołay Okoń .........................   -   |   6
Matyasz Nagórny ......................   -   |   6
Jan Kępa .............................   -   |  10
Tenże z Niwek y Ogroda ...............   1   |   6
Tenże wedle Xiężey Izbi ..............   -   |   8
Kazimierz Barankiewicz ...............   -   |   6
Jan Barankiewicz .....................   -   |  25
Wawrzyniec Jardzyk ...................   1   |   1
Jan Bogutka ..........................   -   |  10
Jędrzey Bogutka ......................   -   |  10
Tenże z Niwek ........................   -   |  22
Wdowa Strażnicka .....................   -   |   3
Szymon Trzaskawka ....................   -   |  10
                                 SUMMA   7   |   9""",
        "link_swa": LINK_SWA,
    },
]

all_data = part3 + part4_records
assert len(all_data) == 100

with open("/home/ubuntu/workspace/Gen/main_data_j28_part4.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(all_data)} rekordów do main_data_j28_part4.json")
