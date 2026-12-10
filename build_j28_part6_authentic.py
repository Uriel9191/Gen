#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part6.json (skany #1-#150 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part5.json", "r", encoding="utf-8") as f:
    part5 = json.load(f)

assert len(part5) == 125

part6_records = [
    {
        "nr_skanu": 126,
        "pagina": "fol. 63v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Wojciech Jardzyk] / [Kazimierz Łysak] / [Pinkwas (nieboszczyk)]",
        "kategoria": "Rachunki skarbowe 1737",
        "opis_sprawy": "Dokończenie rozliczenia poborców za rok 1737 { Transport Summa 5035 zł 6 gr }: rozliczenie Wojciecha Jardzyka i Kazimierza Łysaka, zamknięcie łączne { SUMMA Percepty zł 5705. 17 } oraz nakaz spłacenia długu nieboszczykowi Pinkwasowi za zboże dawane przedmieszczanom.",
        "kwoty_i_podatki": "Transport: 5035 zł 6 gr; W. Jardzyk: percepta 59 zł 25 gr, expensa 46 zł 25 gr, retenta 13 zł; K. Łysak: percepta 610 zł 23 gr, expensa 421 zł 16 gr, retenta 189 zł 7 gr; Summa Percepty: 5705 zł 17 gr",
        "transkrypcja": """Transport Summa 5035. 6.
                                              Percepta | Expensa | Retenta
Woyciech Jardzyk poborca z przedmieścia
Gór y Podlesia złożył Regestr percepty
podług którego miał wybrać .............    59 | 25 |   - |  - |  - |  -
Z tego expensował ....................     - |  - |  46 | 25 |  - |  -
Na retentach zostało .................     - |  - |   - |  - | 13 |  -

Kazimierz Łysak poborca z Zarzecza
złożył Regestr percepty podług którego
miał wybrać ..........................   610 | 23 |   - |  - |  - |  -
Z tego expensował ....................     - |  - | 421 | 16 |  - |  -
Na retentach zostało .................     - |  - |   - |  - |189 |  7
SUMMA Percepty zł ....................  5705. 17.

Ponieważ nieboszczyk Pinkwas maiący
dług za zboże które dawał Przedmieszczanom
który na publicznym Regestrze był położony
a tego Regestru nie masz u Sław. Magistratu
zaleca się tedy aby Sław. Magistrat z Szafarzami
ten dług Pinkwasowi nieboszczykowi
albo Sukcessorom iego zapłacił z skarbu
mieyskiego lub z retentów.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 127,
        "pagina": "fol. 64r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Pan Miecznik Ekonom Generalny (nieboszczyk)] / [Mikołaj Grzymek] / [Magistrat Kraśnicki]",
        "kategoria": "Dekret przedelekcyjny XII 1737",
        "opis_sprawy": "Orzeczenie komisarskie z grudnia 1737 r. powołujące się na dawny dekret nieboszczyka Pana Miecznika Ekonoma Generalnego z 3 IX 1733 r. w sprawie karania nieposłusznych poborców (14 grzywien i 2 niedziele więzienia) oraz wyrok skazujący Mikołaja Grzymka na powtórne więzienie po Nowym Roku 1738 i podwójną grzywnę.",
        "kwoty_i_podatki": "Kara z 1733 r.: 14 grzywien i 2 niedziele więzienia; kara na M. Grzymka: podwójna grzywna",
        "transkrypcja": """Ponieważ Sąd przed Elekcyą Sław. Magistratu
w Roku 1737 w miesiącu Grudniu zasiadaiący
uważył Dekret przez nieboszczyka Pana
Miecznika Ekonoma Generalnego Dnia 3 Września
w Roku 1733 ferowany w którym na Poborców
y inszych Urzędników którzyby się do
oddania rachunków nie stawili winy czternastu
grzywien y dwóch niedziel więzienia założono
przeto Sąd teraźnieyszy przychylaiąc się do
pomienionego Dekretu, Ponieważ Mikołay
Grzymek nie stawił się ani rachunku nie oddał
skazuie go na drugie więzienie nazaiutrz po
Nowym Roku 1738 y na podwoyną grzywnę
żeby drudzy przykład mieli.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 128,
        "pagina": "fol. 64r (dublet)",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Pan Miecznik Ekonom Generalny (nieboszczyk)] / [Mikołaj Grzymek] / [Magistrat Kraśnicki]",
        "kategoria": "Dublet mikrofilmu",
        "opis_sprawy": "DUBLET MIKROFILMU skanu #127 (identyczna klatka fol. 64r z dekretem przeciwko Mikołajowi Grzymkowi z XII 1737 r.).",
        "kwoty_i_podatki": "Brak (dublet klatki #127)",
        "transkrypcja": """[DUBLET MIKROFILMU SKANU #127 — fol. 64r]

Ponieważ Sąd przed Elekcyą Sław. Magistratu
w Roku 1737 w miesiącu Grudniu zasiadaiący
uważył Dekret przez nieboszczyka Pana
Miecznika Ekonoma Generalnego Dnia 3 Września
w Roku 1733 ferowany w którym na Poborców
y inszych Urzędników którzyby się do
oddania rachunków nie stawili winy czternastu
grzywien y dwóch niedziel więzienia założono
przeto Sąd teraźnieyszy przychylaiąc się do
pomienionego Dekretu, Ponieważ Mikołay
Grzymek nie stawił się ani rachunku nie oddał
skazuie go na drugie więzienie nazaiutrz po
Nowym Roku 1738 y na podwoyną grzywnę
żeby drudzy przykład mieli.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 129,
        "pagina": "fol. 64v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Wawrzyniec Pilaszkiewicz] / [Szymon Szankiewicz] / [Szymon Marszałek] / [Jędrzej Zdybowicz] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Dekret przedelekcyjny XII 1737",
        "opis_sprawy": "Zarzuty przeciwko ustępującemu Magistratowi (Wawrzyńcowi, Szymonowi Szankiewiczowi, Szymonowi Marszałkowi, Jędrzejowi Zdybowiczowi) o dopuszczanie do pieczenia chleba i pędzenia gorzałki u Żydów w niedziele i święta, trzymanie katolickich kucharek u Żydów, brak drabin i kadzi przeciwpożarowych oraz zaniedbanie parkanów i czterech strażników nocnych.",
        "kwoty_i_podatki": "Brak bezpośrednich kwot (ordynacje porządkowe i przeciwpożarowe)",
        "transkrypcja": """Co się zaś tyczy przeszłego Magistratu
to iest Wawrzyńca [Pilaszkiewicza], Szymona Szankiewicza,
Szymona Marszałka, Jędrzeia Zdybowicza, którzy
na Urzędzie będąc wielkie nieporządki w Mieście
dopuścili, osobliwie że w Niedziele y Święta
uroczyste piekli chleb Żydzi y gorzałkę pędzili
y kucharki Katolickie w domach swoich trzymali,
także że drabin, kadzi z wodą y osęków przy
domach nie mieli y parkanów około Miasta
nie naprawiali ani czterech Stróżów nocnych
nie trzymali; przeto Sąd komisarski surowo
im to gani y pod wielkiemi winami zakazuie
na potem takich bezprawiów dopuszczać.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 130,
        "pagina": "fol. 65r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Ksiądz Proboszcz Kraśnicki] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Dekret karny XII 1737",
        "opis_sprawy": "Wyrok na ustępujący Magistrat: więzienie od dnia Świętych Młodzianków (28 XII) do Nowego Roku 1738, leżenie krzyżem przez całą ranną Mszę przed ołtarzem NMP oraz oddanie 50 funtów wosku do dyspozycji JM Księdza Proboszcza; w drugiej części karty rozpoczęcie skargi mieszczan przeciwko Żydom o naruszanie świąt.",
        "kwoty_i_podatki": "50 funtów wosku na kościół do rąk JM Księdza Proboszcza",
        "transkrypcja": """Za takie tedy nieporządki y przestępstwa
pomieniony Magistrat skazuie się na więzienie
od Dnia Świętych Młodzianków aż do Nowego
Roku 1738, po którym więzieniu powinni będą
leżeć krzyżem przez całą Mszą ranną przed
Ołtarzem Nayświętszey Panny y oddać
pięćdziesiąt funtów wosku do dyspozycyi
JM Księdza Proboszcza Kraśnickiego.

W sprawie zaś między Sławetnym Magistratem
y wszystkiem Pospólstwem Miasta Kraśnika
a Niewierną Synagogą Żydowską o gwałcenie
Świąt uroczystych, pieczenie chleba, pędzenie
gorzałki y trzymanie czeladzi Katolickiey
w domach żydowskich...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 131,
        "pagina": "fol. 65v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Synagoga / Żydzi Kraśniccy] / [Ksiądz Proboszcz Kraśnicki] / [Magistrat Kraśnicki]",
        "kategoria": "Dekret przeciwko Synagodze XII 1737",
        "opis_sprawy": "Dokończenie dekretu na Synagogę kraśnicką: kara 200 grzywien na reparację kościoła kraśnickiego do rąk JM Xiędza Proboszcza za 2 niedziele, 14 grzywien sądowi oraz cztery niedziele więzienia za brak drabin, kadzi z wodą i nieopłacanie strażników nocnych.",
        "kwoty_i_podatki": "200 grzywien na reparację kościoła; 14 grzywien sądowi; 4 niedziele więzienia",
        "transkrypcja": """...ponieważ się to iawnie pokazało,
przeto Sąd komisarski skazuie Niewierną
Synagogę na dwieście grzywien winy na
reparacyą Kościoła Kraśnickiego do rąk JM
Xiędza Proboszcza za dwie niedziele oddać
mianych, tudzież na czternaście grzywien
Sądowi y na cztery niedziele więzienia dla
całey Synagogi w Starszych swoich za to
że ani drabin, ani kadzi z wodą nie maią,
ani Stróżów nocnych nie opłacaią, odsyłaiąc
ich we wszystkiem do dawnych Ordynacyi.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 132,
        "pagina": "fol. 66r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Szymon Szankiewicz] / [Szymon Marszałek] / [Jędrzej Zdybowicz] / [Franciszek Kowal] / [Stanisław Sidacz / Sidacki] / [Mikołaj Okoń / Okoniewicz] / [Andrzej Sadowski] / [Franciszek Połokowicz] / [Mikołaj Grzymek] / [Grzegorz Pilaszkiewicz] / [Wojciech Wilczyński] / [Mikołaj Biegaj] / [F. Grzymała Dzierżanowski]",
        "kategoria": "Elekcja Magistratu XII 1737",
        "opis_sprawy": "Akt elekcji nowego Magistratu Miasta Kraśnika na rok 1738 przeprowadzony w grudniu 1737 r. przez komisarza F. Grzymałę Dzierżanowskiego: wójt Szymon Szankiewicz, burmistrze Szymon Marszałek, Jędrzej Zdybowicz, Franciszek Kowal, Stanisław Sidacz, deputat Mikołaj Okoń, pisarz Andrzej Sadowski, ławnicy Franciszek Połokowicz i Mikołaj Grzymek, szafarze Grzegorz Pilaszkiewicz i Wojciech Wilczyński (oraz dopisek o Mikołaju Biegaju).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """ELEKCYA MAGISTRATU MIASTA KRAŚNIKA.
Na Urząd Wóytowski:
  Sławetny Szymon Szankiewicz.
Na Urząd Burmistrzowski:
  Sławetny Szymon Marszałek
  Sławetny Jędrzey Zdybowicz
  Sławetny Franciszek Kowal
  Sławetny Stanisław Sidacz [Sidacki].
Deputat na Trybunał Zamoyski:
  Sławetny Mikołay Okoń [Okoniewicz].
Pisarz Mieyski:
  Sławetny Andrzey Sadowski.
Ławnicy:
  Sławetny Franciszek Połokowicz
  Sławetny Mikołay Grzymek.
Szafarze Mieyscy:
  Grzegorz Pilaszkiewicz
  Woyciech Wilczyński.

[Dopisek na dole:]
Szafarze Mikołay Biegay, Grzegorz Pilaszkiewicz.

F. Grzymała Dzierżanowski K. Kommissarz m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 133,
        "pagina": "fol. 66v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Pan Kommissarz] / [Pan Administrator]",
        "kategoria": "Brudnopis przekreślony",
        "opis_sprawy": "Krótka przekreślona 4-linijkowa nota na górze karty fol. 66v dotycząca komisji i administratora; pozostała część karty czysta.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """[Przekreślone:]
Z Commisyi W. Im. Pana Kommissarza
... Im. Pan Administrator ...
[reszta strony czysta]""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 134,
        "pagina": "fol. 67r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Szymon Marszałek] / [Benedykt Strzałkowski] / [Eliasz Moszkowicz] / [Jakub Szlomowicz] / [Synagoga / Żydzi Kraśniccy] / [F. Grzymała Dzierżanowski]",
        "kategoria": "Dekret komisarski 3 I 1738",
        "opis_sprawy": "Dekret z 3 stycznia 1738 r. w sprawie między burmistrzem Szymonem Marszałkiem i Benedyktem Strzałkowskim (aktorami) a Eliaszem Moszkowiczem i Jakubem Szlomowiczem od całej Synagogi (pozwanymi) o 300 zł na parkany oraz 324 zł z taryfy komisarskiej; nakaz zapłaty 14 grzywien stronie i sądowi oraz zweryfikowania kwitu na 300 zł parkanowego.",
        "kwoty_i_podatki": "300 zł na parkany; 324 zł z taryfy komisarzy; 14 grzywien winy stronie i sądowi",
        "transkrypcja": """Działo się Dnia trzeciego Stycznia Roku Pańskiego
Tysiącznego Siedmsetnego Trzydziestego Ósmego.

W sprawie między Sławetnymi Szymonem Marszałkiem
Burmistrzem y Benedyktem Strzałkowskim Aktorami
a Niewiernymi Eliaszem Moszkowiczem y Jakubem
Szlomowiczem od całey Synagogi Kraśnickiey
Pozwanymi o trzysta złotych na parkany y trzysta
dwadzieścia cztery złote z taryfy Kommissarzów
zatrzymane: Sąd komisarski nakazuie pozwanym
zapłacić czternaście grzywien stronie y Sądowi
oraz przedłożyć kwit na pomienione trzysta
złotych parkanowego pod surową exekucyą...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 135,
        "pagina": "fol. 67v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[F. Grzymała Dzierżanowski] / [Synagoga / Żydzi Kraśniccy]",
        "kategoria": "Dekret komisarski 3 I 1738",
        "opis_sprawy": "Dokończenie i podpis komisarza F. Grzymały Dzierżanowskiego pod dekretem z 3 stycznia 1738 r.; dolna część karty czysta.",
        "kwoty_i_podatki": "Brak (ciąg dalszy sentencji ze skanu #134)",
        "transkrypcja": """...a gdzieby się kwit rzetelny nie znalazł,
wtedy pomienioną summę do Skarbu Mieyskiego
nieodwłocznie wyliczyć powinni będą. Datt ut supra.

F. Grzymała Dzierżanowski K. Kommissarz m.p.

[reszta strony czysta]""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 136,
        "pagina": "fol. 68r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Tomasz Antoni Zamoyski] / [F. Grzymała Dzierżanowski] / [Stefan Sawicz] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja elekcyjna 30 XII 1738",
        "opis_sprawy": "Początek aktu komisji elekcyjno-rachunkowej z 30 grudnia 1738 r. zwołanej z mocy ordynata Tomasza Antoniego Zamoyskiego (starosty płoskirowskiego, pułkownika wojsk JKM) po ubiegłorocznej komisji pana Dzierżanowskiego; zapowiedź rozliczenia szafarzy, egzaktorów i sympl przedmiejskich za rok 1738.",
        "kwoty_i_podatki": "Brak (intytulacja i wstęp do rachunków za rok 1738)",
        "transkrypcja": """Działo się w Kraśniku Dnia Trzydziestego Miesiąca
Grudnia Roku Pańskiego Tysiącznego Siedm-
setnego Trzydziestego Ósmego.

Obserwuiąc Sacrosancta Prawa Ordynacyi Zamoy-
skiey tudzież funkcyi moiey na mnie przez JWo
Imci Pana Thomasza Antoniego na Zamościu
Ordynata Zamoyskiego Płoskirowskiego
&c. Starostę Pułkownika Woysk IKMci y całey
Rzepltey Pana y Dobrodzieia mego na mnie wło-
żoney, Zwyczaiem Antecessorów moich na teyże fun-
kcyi Kommissarskiey będących Idąc, a chcąc żeby dłu-
gie Jednego Magistratu Rządy y Szafarstwa Szafarzów
publice takowey nie przyniosły krzywdy, Ziecha-
wszy tu do Miasta Kraśnika Invocato Supremi
Numinis Auxilio Naprzód od Rachunków z Szafarza-
mi tak z tymi którzy circa Electionem Roku prze-
szłego przez Imci Pana Dzierżanowskiego Kommissa-
rza postanowione były iako też y z innemi którzy pra-
cticato modo wybierali Zaczynam Rachunek in Or-
dine do Elekcyi Zacnie Sławetnego Magistratu
Miasta Kraśnika z Rożnych Składek y Sympel
na Pospólstwo y Przedmieścia uchwalonych, z Sza-
farzów y Exaktorów za Rok ieden 1738my a w tymże
Roku 1738 Ultimis diebus tj. 30 Xbris w takowy niżey
opisany sposób Expedyowany.

Percepta Sympel y rożnych Podatków z Przed-
mieścia Wybieranych ab Anno 1737mo do Dnia
dzisiejszego tj. 30 Grudnia Roku 1738go.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 137,
        "pagina": "fol. 68v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Mikołaj Biegaj] / [Jan Czeleja] / [Matyasz Taraszkiewicz] / [Bartosz Białkowski]",
        "kategoria": "Rachunki skarbowe 1738",
        "opis_sprawy": "Pierwsza część zestawienia percepty, ekspensy i retentów za rok 1738 { Summa Lateris 1516 zł, 1302 zł 17 gr }: rozliczenia Mikołaja Biegaja ze składek, 7 sympel i pogłównego, nieokreślonego z imienia egzaktora z 3 sympel, pogłównego i 6 sympel, a także Jana Czelei i Matyasza Taraszkiewicza z Podlesiem oraz Bartosza Białkowskiego z przedmieścia Zarzecza.",
        "kwoty_i_podatki": "M. Biegaj: składka 35.10 (exp. 19.18, ret. 15.22), 7 sympel 125.9 (exp. 93.2, ret. 32.7), pogłówne 117 (exp. 87.20, ret. 29.10); Exaktor: 3 symple 53.21 (exp. 25.6, ret. 28.15), pogłówne 129 (exp. 110.11, ret. 18.19), 6 sympel 105 (exp. 102.6, ret. 22.24?); J. Czeleja i M. Taraszkiewicz: 413.25 (exp. 410.18, ret. 134.18); B. Białkowski: 456.25 (exp. 111.21); Summa Lateris: 1516 zł / 1302 zł 17 gr",
        "transkrypcja": """Który iako Poborca wybierał każdego rezerwę specyfikuię
                                           Percepta | Expensa
Mikołay Biegay według uchwaloney Składki
in Anno 1738 miał wybrać ..................   35. 10 |   -
Na to Expensy pokazał .....................    -     |  19. 18
Na Retentach Zostało ......................    -     |  15. 22
Tenże Mikołay Biegay na uchwalonych sym-
pel siedm Rachuiąc Symplę a fl 17 gr 22 po-
winien był wybrać .........................  125.  9 |   -
Na to wybrał tylko y expensę pokazał ......    -     |  93.  2
Na Retentach Zostało ......................    -     |  32.  7
Tenże na Pogłowne powinien był wybrać .....  117.  - |   -
Na to Wybrał ..............................    -     |  87. 20
Na Retentach Zostało niedobranych .........    -     |  29. 10
Tenże Exaktor na trzy Symple miał wybrać ..   53. 21 |   -
Wybrał tylko na to ........................    -     |  25.  6
Zostało na Retentach ......................    -     |  28. 15
Tenże Exaktor na pogłowne według uchwały wy-
brał in Anno 1738vo .......................  129.  - |   -
Na to wybrał Exaktor ......................    -     | 110. 11
Na Retentach Zostało ......................    -     |  18. 19
W tymże Roku 1738vo na uchwalone Sympel
Sześć in determinio Roku wynoszące ........  105.  - |   -
Na to Wybrał ..............................    -     | 102.  6
Na Retentach niedobranych .................    -     |  22. 24
Item według Uchwał wybranych pieniędzy przez
Pana Czeleią y Matyasza Taraszkiewicza z Rado-
mianów [?] z Przedmieścia Piaskowego pokazała się Summa  413. 25 | -
Z tych na Expensy Wydali ..................    -     | 410. 18
Na Retentach Zostało u Ludzi ..............    -     | 134. 18
Percepta z Przedmieścia nazwanego Zarzecza przez
Bartosza Białkowskiego Exaktora według uchwał
Magistratu Wybrana ........................  456. 25 | 111. 21
                   Summa Lateris .......... 1516.    | 1302. 17.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 138,
        "pagina": "fol. 69r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Bartosz Białkowski] / [Kawiec Wołczko? / Karzec Wołczko?] / [Szymon Szankiewicz] / [Strzałkowski] / [Andrzej Zdybowicz] / [Franciszek Kowal] / [Adam Łożoniak] / [Andrzej Sadowski] / [Szymon Marszałek] / [Grzegorz Pilaszkiewicz] / [Wojciech Wilczyński]",
        "kategoria": "Elekcja Magistratu XII 1738",
        "opis_sprawy": "Zamknięcie rachunków za 1738 r. (Bartosz Białkowski i egzaktor z Gór i Podlesia, Summa Percepty, Expensy y Retentów 1843 zł 20 gr / 2167 zł 25 gr) oraz akt elekcji nowego Magistratu na rok 1739 (30 XII 1738 r.): wójt Szymon Szankiewicz, burmistrze Strzałkowski, Andrzej Zdybowicz, Franciszek Kowal, Adam Łożoniak, pisarz Andrzej Sadowski, deputat Szymon Marszałek, szafarze Grzegorz Pilaszkiewicz i Wojciech Wilczyński.",
        "kwoty_i_podatki": "Transport: 1516 / 1302.17; B. Białkowski expensa: 447.15; Góry i Podlesie: percepta 327.20, expensa 315.14, retenta 102.20; Summa Percepty, Expensy y Retentów: 1843.20 / 2167.25",
        "transkrypcja": """                                        Percepta | Expensa
                            Transport   1516.    | 1302. 17.
Wyexpensowanych przez pomienionego Białkowskiego ..   -     |  447. 15
Percepta z Przedmieścia Góry y Podlesia nazwa-
nych przez [Kawca Wołczka? / Karca Wołczka?] Exaktora według
Uchwał Wybrana pokazuje się w Roku 1738mym ......  327. 20 |  315. 14
Na Retentach Zostało .............................    -     |  102. 20
Summa Percepty Expensy y Retentów fl 1843. 20 | 2167. 25

Po Zakończonych tedy z Szafarzami Rachunkach
Observata omni Sollennitate do Obrania Nowego Ma-
gistratu cum Auxilio Spiritus S. przystąpiłem
Jakoż tak ex pluralitate votorum Jako też ex Ca-
pacitate Obrani są.
  A naprzód na Urząd Wóytowski:
    Sławetny Szymon Szankiewicz.
  Na Urząd Burmistrzowski:
    Sławetny Strzałkowski
    Sławetny Andrzey Zdybowicz
    Sławetny Franciszek Kowal
    Sławetny Adam Łożoniak.
  Pisarz: Andrzey Sadowski.
  Deputat na Trybunał: Szymon Marszałek.
  Szafarze: Grzegorz Pilaszkiewicz
            Woyciech Wilczyński.

Ci tedy Wszyscy in Facie totius Communitatis ad Ima-
ginem Crucifixi Christi Domini nostri flexis genibus
                                             Rota...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 139,
        "pagina": "fol. 69v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Szymon Marszałek] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja komisarska 30 XII 1738",
        "opis_sprawy": "Przysięga nowego Magistratu (z wyłączeniem deputata Szymona Marszałka, którego przysięga odsyła się na Trybunał Zamoyski) oraz początek obszernej ordynacji komisarza Stefana Sawicza: krytyka niejasnych regestrów, wprowadzenie obowiązku wydawania kwitów przez egzaktorów pod rygorem nieważności pretensji oraz zapowiedź uregulowania trybu poboru pogłównego.",
        "kwoty_i_podatki": "Brak bezpośrednich kwot (przepisy o kwitach i regestrach podatkowych)",
        "transkrypcja": """Rotą w Saxonie opisaną super fidelitatem Urzę-
dów swoich poprzysięgli Excepto P. Szymona Mar-
szałka Deputata Ten z wykonaniem Juramentu
na Trybunał Zamoyski Odsyła się.

Po Zakończoney Szczęśliwie Assistente Ducha S. ope-
ra Magistratu Miasta Tuteyszego Elekcyi Ex-
pedyowanych od postanowionych Exaktorów
Regestrów tak Perceptowych Jako Expensowych
Kalkulacyi; Naprzód gdy talia Coram me interve-
nit Katago Rerum, Jako się in speculo tego
Protokułu zanotowanych uczę y Zapatruię Rachun-
kach, że tam Szafarzna układaiąc na Pospól-
stwo Symple Zwykła Każdego Czasu przy poda-
waniu Regestrów swoich trzecią część Zawsze
prawie podawać Summy na Retentach, a Je-
dnakże Zupełnie Expensom czynią satisfakcyą
Więc imposterum ne oriatur talia ztąd questio y tym
niby pod Płaszczykiem prawdy kolorem dotąd u-
kryte Revelentur Arcana. Z władzy moiey
postanawiam teraz y na potym będącym Sła-
wetnym Exaktorom Aby gdy odbierać będą we-
dług ustanowionych Symplów tak na publi-
czne Jako y na potoczne Expensa od Pospól-
stwa pieniężne powinności maią każdemu z
Odebraney Kwoty dawać z podpisem Ręki swoiey
Kwit, też zaś Kwity każdy dotrzymać tenetur pod
Annihilowaniem Importancyi do Każdey Zawsze
Elekcyi y tam gdzie każą produkować będzie.
Że zaś niesforność Magistratu w Dyspozycyach...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 140,
        "pagina": "fol. 70r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Deputaci] / [Żydzi Kraśniccy]",
        "kategoria": "Ordynacja komisarska 30 XII 1738",
        "opis_sprawy": "Ciąg dalszy ordynacji z 30 XII 1738 r.: nakaz terminowego przygotowania pogłównego na tydzień przed terminem (dla uniknięcia kosztów egzekucji), napomnienie Magistratu o konieczności przestrzegania wiary katolickiej oraz zawieszenie surowszych kar za dawniejsze przewinienia pod warunkiem poprawy i zakazu uchybień przeciwko świętom niedzielnym.",
        "kwoty_i_podatki": "Brak bezpośrednich kwot (dyscyplina pogłównego i karność miejska)",
        "transkrypcja": """do Większych ubogi lud przyprowadza expens,
z nierychłego na Pogłowne Wybierania pienię-
dzy, a ztąd sama sobie szlubiąc na exekucyi
nie małe Czyni depensy. Więc pod wróceniem
ponoszących nie winnie szkód Czynię takową dyspo-
zycyą, aby przed Tygodniem Czasu Zwykłego Sło-
żywszy Pogłowne, mieli w gotowości do oddania
albo gdzie się Znaydować będą PP. Deputaci odwie-
zienia. Zapatruiąc się zaś na chwalebne Ante-
cessorów moich dyspozycye Magistratowi temu
Stanowione Jedne in Emolumentum Ozdoby Mia-
sta, Drugie ex Zelo Wiary Świętey Katolickiey
non modico Rigore obwarowane, a Zważywszy per-
tinacem Populum, że gdzie Ich honesta w konwer-
wacyi fortun obserwa de lege Wiary Świętey po-
winna Regere Virtus, nie pamiętaiąc że ta abu-
siva et licentiosa w Uporze swoim potestas
Często Ogniową plagą per tangentem manum
Domini premitur, Jednak to w sobie inhabitua-
tum exhaereditare nie chcą. Zaczem ad mentem
ferowanych in antecessum Dekretów powinna by
de Jure extendi na nich duplicata poena ale
gdy fortiter przez Wypełnienie niżey adjuncto-
rum proszą nad sobą o kompassyą w Czym biorąc
rationem Aegestatis de extenso Rigore manum
meam moveo ea tamen praecautione aby takowe
nie działy się scandala Zakazuię żeby tuteyszy
Magistrat partykularną maiąc animadwersyą
w dni niedzielne Prawem Bożym nakazane Apostol-
skiey...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 141,
        "pagina": "fol. 70v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Żydzi Kraśniccy] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja komisarska 30 XII 1738",
        "opis_sprawy": "Dalszy ciąg ordynacji z 30 XII 1738 r.: zakaz pieczenia chleba, pędzenia gorzałki i trzymania kucharek katolickich u Żydów w święta (pod utratą urzędu na wieczne czasy), obowiązek utrzymania 4 strażników nocnych, naprawy parkanów, dróg i bram miejskich oraz nakaz posiadania przy każdym domu drabiny, kadzi z wodą i osęka w ciągu 6 niedziel pod karą 300 grzywien.",
        "kwoty_i_podatki": "Kara 300 grzywien (na reparację ratusza i skarb) za brak sprzętu przeciwpożarowego",
        "transkrypcja": """skiey Uroczystości chlebów [s] ani Gorzałek kurzyć,
Kucharek Katolickich trzymać w Domach Ży-
dowskich Jako perfida Genti Nociva et scandali-
zanti nie dopuszczał. Pod Rygorem na Wieczne
Czasy z Potomkami swemi tych honorów utraty
et incapacitatis. Strażników Czterech Konserwacya
dla Częstego w tym Mieście Ognia panowania
a tego przestrzegania praecommittitur, Że zaś da-
wni Fundatores nie na to Rynki Miast swoich
Erexere, aby potym z tym nie porządkiem dissi-
pari miały, ale bardziey pro Gloria Imion swo-
ich et Ornamentum Civium w nich Mieszkaia-
cych, a przeto Zaniedbałych Resuscitando Dy-
spozycyę Nakazuię Aby Parkany in suo esse in
Circumferentia Miasta Jak in antecessum bywa-
ły Reparować, do nich nadpsute y Wyrwane Drogi
naprawiać, Bramy w dobrym porządku y Coro-
cznie ich Reparacyą nie dopuszczaiąc większey
Dezolaeyi reparować, dla lepszego od przeież-
dżających całemu Miastu pożytku, ktora aby
Restauracya skutkiem samym Ampliari mo-
gła Corocznie, a przez Częste przypadkowe O-
gnie devastari nie chciała, Stosuiąc się do
Dekretów nakazanych y po innych Miastach
Obserwuiących porządków, Injungo Żeby przy
każdym Domie Drabina, Kadź wodą nalana,
Osęk przyzwoity Znaydował się, In spatio Nie-
dziel Sześciu a Data Wydanego Edyktu, pod ka-
rą Trzechset Grzywien tak na Reparacyą Ratu-
sza...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 142,
        "pagina": "fol. 71r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Pisarz Miejski (Andrzej Sadowski)] / [Żydzi Kraśniccy]",
        "kategoria": "Ordynacja komisarska 30 XII 1738",
        "opis_sprawy": "Kontynuacja ordynacji z 30 XII 1738 r.: zaostrzenie kar (konfiskata majątku i wieczne wygnanie dla chrześcijan i Żydów nieposłusznych), nakaz sprawowania urzędu burmistrzowskiego kwartałami z rozliczeniem rezydenta, obowiązek płacenia sympli przez Pisarza Miejskiego z pól i gruntów ponad pensję łanową oraz zakaz łowienia ludzi na biegarów pod karą 100 grzywien.",
        "kwoty_i_podatki": "Kara 100 grzywien na Skarb za łowienie ludzi na biegarów; konfiskata fortuny i exilium za nieposłuszeństwo",
        "transkrypcja": """sza tuteyszego, Jako też na Skarb per Renitentes
bez wszelkiey defalki płacenia maiącą, Czego wszyst-
kiego Serio Magistrat Tuteyszy animadwertować
y nie posłusznych do Sądów moich Kommissarskich
ad Instantiam sui pro poenis w tym Dekrecie adjun-
ctis pozwać tenetur pod utratą Urzędu swego
a przez to Confiscationem tak Chrześciańskiey
Jako Żydowskiey Nacyi Fortun, ac perpetui Exilij
któryby się taki nie posłuszny Znaydował.

W tym się też ostrzega Sławetnych Burmistrzów,
a Żeby nie Miesiącami Urząd swóy sprawowali
Ale Kwartałami, a przy Expiracyi Kwartału
Każdy który będzie Rezydentem porządny
ma uczynić Rachunek.

Pisarz Mieyski że ma swoie Łaniowe Salari-
um, Więc z pol y Gruntów quocung. titulo na-
zwanych, których tylko Zażywa, rowno y we-
dług Uchwały Symplę płacić na wszelkie
Składki powinien.

A na ostatek doyrzy y tego Sławetny Magistrat
a Żeby w Mieście nikt nie ważył się ludzi co
Ich Biegarami Zowią, O których Jakie podey-
rzenie naymnieysze będzie, Konserwować pod winą
Sta Grzywien na Skarb się dostać maiących.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 143,
        "pagina": "fol. 71v",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Mikołaj Biegaj] / [Jan Czeleja] / [Matyasz Taraszkiewicz] / [Rzadkowski] / [Witecha] / [Żydzi Kraśniccy] / [Magistrat Kraśnicki]",
        "kategoria": "Remanenta i długi 30 XII 1738",
        "opis_sprawy": "Zestawienie remanentów gotówkowych przy szafarzach i egzaktorach (Mikołaj Biegaj 30 zł 17 gr, Jan Czeleja i Matyasz Taraszkiewicz 3 zł 6 gr, Rzadkowski 9 zł 21 gr 6 szel., Witecha 11 zł 26 gr — razem 55 zł 10 gr), nakaz ściągnięcia retentów z ludzi oraz uregulowania rzetelnych długów zaciągniętych u Żydów i innych wierzycieli w ciągu 2 niedziel.",
        "kwoty_i_podatki": "Remanenta: M. Biegaj 30 zł 17 gr; J. Czeleja i M. Taraszkiewicz 3 zł 6 gr; Rzadkowski 9 zł 21 gr 6 szel.; Witecha 11 zł 26 gr; Summa: 55 zł 10 gr",
        "transkrypcja": """Remanenta przy Szafarzach y Exaktorach po-
zostałe y aktualnie Wybrane a nie expensowa-
ne Jako to u Mikołaia Biegaia Złotych fl 30 gr 17.
U Jana Czeleya y Matyasza Taraszkiewicza Zł 3 gr 6.
U Rzadkowskiego Złotych Dziewięć gr 21 szeląg 6.
U Witecha Złotych 11 gr 26. Których to Remanen-
tów Summa wynosi Złotych Pięćdziesiąt pięć gro-
szy Dziesięć Dico 55 gr 10. Ten nowo Obrany Zacny
Magistrat Odebrać tenetur in Commodum Miasta O-
brócić Salvo Calculo na przyszłey da Pan Bóg
Elekcyi. A in quantum by przez Powóz jaki Magi-
strat nie odebrał pomienioney summy, to sami
In duplo publice Zapłacą.

Retenta z Sympel Uchwalonych a na Ludziach po-
zostałe secundum posse wybierać Sławetny Magistrat
przy każe previo Calculo z Exaktorów.

A że Znayduią się Długi rzetelne u Żydów y In-
nych w pilney potrzebie Miasta Zaciągnione y
Dekretami Różnemi przyznane, a dotąd per re-
nitentiam nie Wypłacone. Więc Serio Zaleca się Ma-
gistratowi Teraźnieyszemu a Żeby In spatio Nie-
dziel dwóch przyłożywszy pilnego Starania od
daty każdemu co mu się należy, pod surową do sa-
mego Magistratu exekucyą, y nie przyjęciem Żad-
nych Expens na tęż Exekucyą erogowanych, y pod
Inszemi Winami Sądem moim Kommissarskim
Arbitralnemi.

Konkluduiąc Zaleca się Sławetnemu Magistrato-
wi...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 144,
        "pagina": "fol. 72r",
        "data_rok": "1738",
        "osoby_i_podmioty": "[Stefan Sawicz] / [Jan Firzer] / [Domin Młynarski] / [Magistrat Kraśnicki]",
        "kategoria": "Podpis komisarza 30 XII 1738",
        "opis_sprawy": "Zakończenie dekretu i ordynacji z 30 XII 1738 r. podpisem Stefana Sawicza (Kommissarz Generalny m.p.) oraz dodatkowa klauzula na marginesie (podpisana S. Sawicz) oddalająca bezpodstawne zarzuty Jana Firzera przeciwko przeszłemu Magistratowi i Dominowi Młynarskiemu.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """...wi Cautere [?] et pilnować in Rebus gerendis z wszel-
kich Cyrkumstancyi pochodzących, a Czasem Całey
Publice szkodzić mogących, a żeby przykładnie się
Sprawuiąc na Urzędzie swoim na Następnym Sądzie
Boskim Rachunku nie oddali.

Stefan Sawicz m.p.
Kommissarz Generalny
m.p.

[Dopisek na lewym marginesie ręką komisarza:]
A że Jan Firzer nic nie
wyprobował co zadał
przeszłemu Magistratowi
swoią propozycyą, iako też y
Domin Młynarski, Za co lubo
by karani być powinni, lecz
maiąc wzgląd supra Aegestatem
kondonuie się Im kara, ieżeliby
zaś kiedy mieli takowe Zeznania
czynić przeszłemu Magistrato-
wi wszelkie winy y kary su-
rowey nie uydą, Datt ut supra.
                    S. Sawicz""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 145,
        "pagina": "fol. 72v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Stefan Sawicz] / [Tomasz Antoni Zamoyski] / [Mikołaj Biegaj] / [Jan Czeleja] / [Matyasz Taraszkiewicz] / [Magistrat Kraśnicki]",
        "kategoria": "Komisja elekcyjna 25 IV 1744",
        "opis_sprawy": "Otwarcie nowej komisji elekcyjno-rachunkowej w sobotę 25 kwietnia 1744 r. (dzień św. Marka Ewangelisty) przez Stefana Sawicza, miecznika buskiego i komisarza generalnego Ordynacji Zamojskiej; wyjaśnienie zwłoki po roku 1738 oraz rozpoczęcie od rewizji dawnych remanentów (sprostowanie błędu sumowania o 30 zł na rzecz Mikołaja Biegaja; 3 zł 6 gr u Jana Czelei i Matyasza Taraszkiewicza).",
        "kwoty_i_podatki": "M. Biegaj: zamiast 95.28 zsumowano 65.28 (error 30 zł), do oddania 17 gr; J. Czeleja i M. Taraszkiewicz: 3 zł 6 gr; Latus: 3 zł 23 gr",
        "transkrypcja": """Działo się w Mieście Kraśniku Dnia Dwudziestego Piąte-
go Miesiąca Kwietnia, to iest w Dzień Sobotni Święta Świę-
tego Marka Ewangelisty, Roku Pańskiego, Tysiącznego Siedm-
setnego, Czterdziestego Czwartego.

Luboli powyrzniętey Dyspozycyi ieszcze w Roku Tysiącznym Siedm-
setnym Trzydziestym Ósmym przez Im Pana Sawicza Mie-
cznika Buskiego, Ordynacyi Zamoyskiey na ten Czas Gene-
ralnego Kommissarza z Funkcyi Ekonomiczney od Jaśnie
Wielmożnego Imci Pana Tomasza Antoniego na Zamościu
Ordynata Zamoyskiego, Płoskirowskiego, Tarnawatkowskiego &c.
Starosty, Pana y Dobrodzieia moiego mnie powierzaney: tak da-
wno przynależało by było uczynić Elekcyą nowego Magistratu,
iednak gdy do tego dla ustawicznych trudności około futemporis [?]
maiory importantia przystąpić nie mogłem, aż dopiero dnia dzisiey-
szego Bristo Satisfaciendo muneri Officij mei more Antecessorum
meorum, Zezwanych Ichm Panów Burmistrzów, Deputatów,
ante omnia do Przed Elekcyonalnych y Szafarzów y Exakto-
rów, z wszelkich Percept y Expens w latach Supra wyrażo-
nych Całey Lublice Miasta Kraśnika Nacyi Chrześciańskiey
przystąpiłem Rachunków w takowy niżey wyrażony Sposób.

PERCEPTA takowa.
                                           Złote | Grosze
U Sławetnego Mikołaia Biegaia Szafarza dawnego przez
Im Pana Sawicza przeszłego Ordynacyi Zamoyskiey Kom-
missarza położonych do odzyskania w Dyspozycyi Jego
zł. 30 gr 17, na które gdy tenże Sam Sławetny Biegay
remonstruie Regestra Expensowe za Szafarstwa swe-
go, Ręką Im Pana Sawicza laterowane; w których per
Errorem miasto Zasummowania Złotych 95. gr. 28. zasum-
mowano było Złotych 65. gr. 28. y słychać pokazuie oczy-
wiście Erroru Złotych 30: przeto tylko Pomieniony Biegay
importować do teraźnieyszych Szafarzów powinien ....   - | 17
U Pana Czeleia y Matyasza Taraszkiewicza Wóytów Przed-
mieyskich zostawało Pieniędzy do wypłacenia ...........   3 |  6
                                          Latus ....   3 | 23.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 146,
        "pagina": "fol. 73r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Mikołaj Okoń] / [Jan Sroka] / [Andrzej Sadowski] / [Augustyn Piotrowczyk] / [Stanisław Kilianek] / [Antoni Tokarczyk (z Zalków)] / [Antoni Tokarczyk (z Piasku)] / [Jan Czeleja] / [Franciszek Kosidło] / [Jan Firzer] / [Szymon Dudek] / [Stanisław Zdyb] / [Michał Szymura] / [Jan Zdyb] / [Antoni Zanieski] / [Matyasz Wolak] / [Jakub Ślusarz] / [Stanisław Paprzyk] / [Matyasz Drąga] / [Piotr Połokowicz] / [Antoni Latosiewicz]",
        "kategoria": "Sympla 1744",
        "opis_sprawy": "Ustanowienie 8 zaprzysiężonych koekwatorów / taksatorów z Miasta i Przedmieść (Mikołaj Okoń, Jan Sroka, Andrzej Sadowski pisarz; Augustyn Piotrowczyk, Stanisław Kilianek, Antoni Tokarczyk z Zalków, Antoni Tokarczyk z Piasku, Jan Czeleja) oraz początek nowej Sympli miasta Kraśnika z 1744 r. (Kolumna 1: 7 pozycji, Latus 2 zł 14 gr; Kolumna 2: 6 pozycji z Miasta).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 2 zł 14 gr; Kolumna 2 pozycje: 6 gr, 10 gr, 10 gr, 22 gr, 22 gr, ...",
        "transkrypcja": """Ażeby zaś przymus tak Bożemu iako y Swiętemu według Boga y Sumienia
... przywłaszczać żadnemu Stawowi ani Prowentom Skarbowym krzywdy aby czynić nie dać...
... dla czego od dawnego Magistratu ... w tym mieyscu ...
... ażeby się schodzili Osoby Pana Boga w siebie takto w Mieście ia-
ko y w Przedmieściach przestrzegali, Kosztów niepotrzebnych Pospólstwa
osobliwie na Pijatyki nie czynili...
... ażeby z Łaski Pana Boga y Pana ...
... w zgodzie y dobrym Porządku ...
... bo dawnieyszych czasów Symplę uchwalać, kto co miał da-
wać na Symplę Nowo Obrany Magistrat z Cechmistrzami y Ławni-
kami y z innemi Przedmieszczanami zwykli byli stanowić Jednak
... od takowego otaxowania nie kontentne było, y owszem
... ztąd powstawały między Pospólstwem y Przedmieścia-
mi wielkie Emulacye, zazdrości, złości, kłótnie y hałasu:
przeto za zdaniem Stołecznego Miasta Zamościa, idąc do ułożenia
y otaxowania tey Sympli wyznaczam Coaequatorów ośmiu tych
Sławetnych: Mikołaia Okonia, Jana Sroka, Andrzeia Sadowskie-
go Pisarza; z Przedmieściów zaś z Podlesia Rzeczyckich: Augustyna
Piotrowczyka, Stanisława Kilianka, Antoniego Tokarczyka z Zalkia,
Antoniego Tokarczyka z Piasku, Jana Czeleia. Którzy to una-
nimibus vocibus całe przystało Pospólstwo bez naymnieyszey kontradik-
cyi y ci wszyscy w Przytomności całego Pospólstwa super fidelitatem
ułożenia y otaxowania tey Sympli każdego według włosey Placów,
Pól, Ogrodów, handlów y Fortuny każdego nikogo nie ochraniaiąc
przysięgli, którą totaliter ułożoną y otaxowaną dla wiadomości ka-
żdego co kto będzie miał dawać inseruię.

Sympla noerter [?] przez Coaequatorów seu Taxatorów przysięgłych
przy teraźnieyszey Dyspozycyi ułożona y uformowana na Po-
datki, Składki Publiczne, Potoczne, Skarbowe, takowe occurent:

MIASTO                          Złote | Grosze
Franciszek Kosidło .............   -  |   6
Jan Fyrzer .....................   -  |  10
Szymon Dudek ...................   -  |   6
Stanisław Zdyb .................   -  |  10
Michał Szymura .................   -  |   6
Jan Zdyb .......................   -  |  10
Antoni Zanieski ................   -  |  12?
                         Latus..   2  |  14.

Transport ......................   2  |  14
Matyasz Wolak ..................   -  |   6
Jakub Ślusarz ..................   -  |  10
Stanisław Paprzyk ..............   -  |  10
Matyasz Drąga ..................   -  |  22
Piotr Połokowicz ...............   -  |  22
Antoni Latosiewicz .............   -  |  [10?]
                         Latus..   -  |   -""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 147,
        "pagina": "fol. 73v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Wdowa Zychowska] / [Jan Kość] / [Matyasz Latosiewicz] / [Wdowa Zdybowiczowa] / [Wdowa Latosiewiczowa] / [Adam Łożoniak] / [Wawrzyniec Łożoniak] / [Mikołaj Okoń] / [Sidaczowa wdowa] / [Grzegorz Kępa] / [Antoni Kępa] / [Franciszek Barankiewicz] / [Kazimierz Barankiewicz] / [Kazimierz Młynarski] / [Dominik Młynarski] / [Kazimierz Ponikowski] / [Wojciech Wilczyński] / [Wojciech Połokowicz] / [Strzałkowska wdowa] / [Witkowa wdowa] / [Andrzej Boguła] / [Grzegorz Puczyński] / [Augustyn Piasecki] / [Kazimierz Lachon] / [Balcer Kacimirski] / [Antoni Szubciński] / [Józef Cieśla] / [Chmurowiczowa wdowa] / [Jan Jardzyk] / [Łukasz Macąb] / [Jędrzejowa Keykowa] / [Antoni Pilaszkiewicz] / [Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa wdowa] / [Kazimierzowa Tokarczykowa] / [Wojciech Grządka] / [Jan Pašek] / [Paweł Bieniek] / [Bartłomiej Rząd...] / [Wawrzyniec Jeś] / [Tomasz Nowak] / [Matheusz Rymarczyk] / [Jaśkiewiczowa Komor...] / [Wojciech Tokarczyk] / [Jan Laganka] / [Antoni Tokarczyk] / [Matyasz Łapka] / [Jan Jajczyk] / [Marcin Zdyb] / [Matyasz Czeleja] / [Mikołaj Nowaczek] / [Pawłowa Tokarczykowa] / [Wiatrkowa wdowa] / [Walkowa wdowa] / [Jakub Młynarz] / [Kazimierz Tokarczyk] / [Jan Kępa] / [Wojciech Troyczak] / [Jędrzej Rzadkowski] / [Antoni Jajczyk] / [Jan Garczyński] / [Zofia Bartoszkówna] / [Józef Troyczak] / [Jan Czeleja] / [Grzegorz Jardzyk] / [Decykowa wdowa] / [Jan Wiatrek] / [Tomasz Łachan] / [Łukasz Wardęga] / [Kazimierz Ćwieka] / [Jardzikowa wdowa] / [Rodzenkowa wdowa] / [Stanisław Kilianek] / [Piotr Rodzenek] / [Augustyn Piotrowczyk] / [Jan Politanski]",
        "kategoria": "Sympla 1744",
        "opis_sprawy": "Druga strona Sympli 1744 r. w układzie dwukolumnowym: Kolumna 1 (dokończenie Miasta i początek Przedmieścia Piasek — 39 pozycji, Latus 26 zł 12 gr) oraz Kolumna 2 (dokończenie Piasku i początek Przedmieścia Zarzecza — 39 pozycji, Latus 52 zł 26 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 26 zł 12 gr; Kolumna 2 Latus: 52 zł 26 gr",
        "transkrypcja": """[KOLUMNA 1: Miasto cd., Piasek]          Złote | Grosze
                            Transport..   5   |  17
Wdowa Zychowska .......................   -   |   6
Jan Kość ..............................   -   |   6
Matyasz Latosiewicz ...................   1   |   2
Wdowa Zdybowiczowa ....................   -   |  [6]
Wdowa Latosiewiczowa ..................   -   |   3
Adam Łożoniak .........................   -   |  12
Wawrzyniec Łożoniak ...................   -   |  10
Mikołay Okoń ..........................   -   |   6
Sidaczowa wdowa .......................   -   |  10
Grzegorz Kępa .........................   -   |  20
Antoni Kępa ...........................   1   |  10
Franciszek Barankiewicz ...............   -   |  10
Kazimierz Barankiewicz ................   -   |  20
Kazimierz Młynarski ...................   -   |   5
Dominik Młynarski .....................   -   |  10
Kazimierz Ponikowski ..................   1   |   -
Woyciech Wilczyński ...................   1   |   -
Woyciech Połokowicz ...................   -   |  12
Strzałkowska wdowa ....................   -   |  10
Witkowa wdowa .........................   -   |  10
Andrzey Boguła ........................   -   |  10
Grzegorz Puczyński ....................   -   |  12
Augustyn Piasecki .....................   -   |  20
Kazimierz Lachon ......................   -   |  10
Balcer Kacimirski .....................   -   |  15
Antoni Szubciński .....................   -   |  15
Józef Cieśla ..........................   -   |  20
Chmurowiczowa wdowa ...................   -   |   3
Jan Jardzyk ...........................   1   |  10
Łukasz Macąb ..........................   -   |   4
Jędrzeiowa Keykowa ....................   -   |  12
Antoni Pilaszkiewicz ..................   -   |   3
PRZEDMIEŚCIE PIASEK
Paweł Tkaczyk .........................   -   |  20
Stanisław Wolak .......................   1   |  20
Antonikowa wdowa ......................   -   |  10
Kazimierzowa Tokarczykowa .............   -   |  15
Woyciech Grządka ......................   -   |   3
Jan Pašek .............................   1   |   -
Paweł Bieniek .........................   1   |   -
                               Latus ..  26   |  12.

[KOLUMNA 2: Piasek cd., Zarzecze]       Złote | Grosze
                            Transport..  26   |  12
Bartłomiey [Rząd...] ..................   -   |  10
Wawrzyniec Jeś ........................   1   |   5
Tomasz Nowak ..........................   -   |  10
Matheusz Rymarczyk ....................   -   |   3
Jaśkiewiczowa [Komor...] ..............   -   |   [6]
Woyciech Tokarczyk ....................   -   |  12
Jan Laganka ...........................   -   |  10
Antoni Tokarczyk ......................   -   |  15
Matyasz Łapka .........................   1   |   -
Jan Jayczyk ...........................   -   |  25
Marcin Zdyb ...........................   1   |   -
Matyasz Czeleia .......................   -   |  10
Mikołay Nowaczek ......................   1   |  15
Pawłowa Tokarczykowa ..................   -   |  15
Wiatrkowa wdowa .......................   -   |  15
Walkowa wdowa .........................   -   |  15
Jakub Młynarz .........................   -   |  20
Kazimierz Tokarczyk ...................   -   |  25
Jan Kępa ..............................   1   |  10
Woyciech Troyczak .....................   -   |  10
Jędrzey Rzadkowski ....................   -   |  20
Antoni Jayczyk ........................   1   |   -
Jan Garczyński ........................   1   |   -
Zofia Bartoszkówna ....................   -   |  12
Józef Troyczak ........................   -   |  15
Jan Czeleia ...........................   1   |  25
PRZEDMIEŚCIE ZARZECZA
Grzegorz Jardzyk ......................   -   |  10
Decykowa wdowa ........................   -   |   5
Jan Wiatrek ...........................   -   |  15
Tomasz Łachan .........................   -   |  15
Łukasz Wardęga ........................   -   |  10
Kazimierz Ćwieka ......................   -   |  12
Jardzikowa Wdowa ......................   -   |  25
Rodzenkowa Wdowa ......................   -   |  20
Stanisław Kilianek ....................   -   |  25
Piotr Rodzenek ........................   1   |  10
Augustyn Piotrowczyk ..................   1   |  15
Jan Politanski ........................   -   |  15
                               Latus ..  52   |  26.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 148,
        "pagina": "fol. 74r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Mikołaj Przepań] / [Sebastyan Kosaczek] / [Jędrzej Rymarczyk] / [Marcin Rymarczyk] / [Szymon Kieliszek] / [Jędrzej Przybylski] / [Bartłomiej Rzadkowski] / [Józef Olichowski] / [Kazimierz Łysak] / [Dubacowa wdowa] / [Wojciech Grządka] / [Grzegorz Kowal] / [Tomasz Troyczak] / [Paweł Biegaj] / [Stanisław Wójcik] / [Krzysztof Czelej] / [Józef Jardzyk] / [Wojciech Koza] / [Marcin Koza] / [Paweł Rudzeń] / [Młynarczekowa wdowa] / [Stanisław Piotrowczyk] / [Wojciech Michot] / [Tomasz Kępa] / [Tomasz Młynarczyk] / [Krzysztof Grzymek] / [Jakub Troyczak] / [Mikołaj Grzymek] / [Matyasz Strażniczek] / [Andrzej Ziętak] / [Antoni Tokarczyk] / [Kusakowa wdowa] / [Antoni Wilczyński] / [Józef Łapka] / [Bartłomiej Zdyb] / [Jan Ćwieka] / [Matyasz Wilczyński] / [Wojciech Wardęga] / [Błażej Furman] / [Mikołaj Kawka] / [Świetliczka wdowa] / [Szustakowa wdowa] / [Józef Koza] / [Marcin Ćwieka] / [Wojciech Zakoński] / [Jan Boguta] / [Wawrzyniec Jardzyk] / [Jakub Latosiewicz]",
        "kategoria": "Sympla 1744",
        "opis_sprawy": "Zakończenie Sympli 1744 r. (Przedmieście Zarzecze cd. oraz Góry y Podlesie): Kolumna 1 (22 pozycje, Latus 69 zł 21 gr), Kolumna 2 (26 pozycji, Summa Generalis 109 zł 20 gr), a poniżej ordynacja zakazująca szafarzom dopisywania retentów z tej sympli oraz nakazująca jawne zeznawanie wszelkich transakcji zbycia lub zastawu placów i gruntów w aktach miejskich (podpis komisarza zatarty: Ks. 12...).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 69 zł 21 gr; Summa Generalis: 109 zł 20 gr (słownie: Złotych Sto Dziewięć, groszy Dwadzieścia)",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry y Podlesie]  Złote | Grosze
                            Transport fl ..  52   |  26
Mikołay Przepań ...........................   -   |  10
Sebestyan Kosaczek ........................   1   |   -
Jędrzey Rymarczyk .........................   -   |  20
Marcin Rymarczyk ..........................   -   |  10
Szymon Kieliszek ..........................   -   |  25
Jędrzey Przybylski ........................   -   |  15
Bartłomiey Rzadkowski .....................   1   |  10
Józef Olichowski ..........................   -   |  20
Kazimierz Łysak ...........................   -   |  20
Dubacowa wdowa ............................   -   |  25
Woyciech Grządka ..........................   -   |  20
Grzegorz Kowal ............................   -   |  15
Tomasz Troyczak ...........................   -   |  20
Paweł Biegay ..............................   1   |  15
Stanisław Wóycik ..........................   -   |  20
Krzysztof Czeley ..........................   -   |  20
Józef Jardzyk .............................   1   |  10
Woyciech Koza .............................   1   |   -
Marcin Koza ...............................   -   |  20
Paweł Rudzeń ..............................   -   |  20
Młynarczekowa wdowa .......................   -   |  15
Stanisław Piotrowczyk .....................   -   |  20
GÓRY Y PODLESIE
                               Latus ......  69   |  21.

[KOLUMNA 2: Góry y Podlesie]               Złote | Grosze
                            Transport fl ..  69   |  21
Woyciech Michot ...........................   -   |  20
Tomasz Kępa ...............................   1   |  20
Tomasz Młynarczyk .........................   -   |  25
Krzysztof Grzymek .........................   1   |   6
Jakub Troyczak ............................   1   |  20
Mikołay Grzymek ...........................   -   |  20
Matyasz Strażniczek .......................   -   |  20
Andrzey Ziętak ............................   -   |   3
Antoni Tokarczyk ..........................   1   |   -
Kusakowa wdowa ............................   -   |  25
Antoni Wilczyński .........................   1   |   5
Józef Łapka ...............................   -   |  25
Bartłomiey Zdyb ...........................   -   |  12
Jan Ćwieka ................................   1   |  10
Matyasz Wilczyński ........................   -   |  25
Woyciech Wardęga ..........................   -   |  25
Błażey Furman .............................   -   |  20
Mikołay Kawka .............................   -   |  10
Świetliczka wdowa .........................   -   |   8
Szustakowa wdowa ..........................   -   |   7
Józef Koza ................................   -   |   6
Marcin Ćwieka .............................   1   |   -
Woyciech Zakoński .........................   -   |  25
Jan Boguta ................................   -   |  15
Wawrzyniec Jardzyk ........................   -   |  25
Jakub Latosiewicz .........................   -   |  15
                        Summa Generalis ... 109   |  20.
        Dicitur Złotych Stodziesięć bez iednego, groszy Dwadzieścia.

Według tey tedy ułożoney Taxy, nikogo nie ochraniaiąc, Sławetni
Exaktorowie et Szafarze będą się starali, żeby co do Szeląga wybie-
rali; a in quantum będą potrzebowali pomocy do odzyskania y wybie-
rania tych Sympel Sławetny Magistrat dodać im ma Exekucyą,
Retent zaś z tych Sympel żadnych Szafarze nie będą mieli poda-
wać Ponieważ ta Sympla przez Przysięgłych Taxatorów ułożona;
do tego ieżeliby się za Rządu teraźnieyszego Magistratu trafić mia-
ło, żeby który z Mieszczan lub Przedmieszczan miał czy to Domo-
stwo, czy Ogród, czy Plac lub Grunt iakowy z którego teraz w Sym-
pli iest otaxowany przedać, albo zastawić; to iuż nie ten co teraz iest
położony w Sympli do płacenia z tego ducta proportione kwotę płacić
powinien, ale ten który tego nabywać będzie; Dlaczego Niedowinie-
nie clandestino y potaiemnie Zapisy y transakcye wszelkie w Aktach
Mieyskich zeznawać każdy powinien; czego ma Sławetny Magistrat
pilno przestrzegać y Potaiemnych y Polubownych transakcyi nie ma
nikomu przysądzać y przyznawać.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 149,
        "pagina": "fol. 74v",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Antoni Latosiewicz] / [Jan Firzer] / [Franciszek Kowal] / [Michał Szymura] / [Andrzej Sadowski] / [Kazimierz Stachowicz] / [Andrzej Połokowicz] / [Antoni Sulkowski] / [Szymon Szankiewicz] / [Szymon Marszałek] / [Stanisław Zdyb] / [Jan Zdyb] / [Antoni Zanieski] / [Matyasz Wolak] / [Stanisław Janczyk]",
        "kategoria": "Regestr pogłównego 1744",
        "opis_sprawy": "Ordynacja komisarza o sposobie wybierania podatku pogłównego przez wójtów przedmiejskich (w całości do rąk szafarzy za kwitami), wyznaczenie rocznego salarium dla Sławetnego Magistratu po 20 zł na osobę oraz początek Regestru Pogłównego z roku 1744 (Miasto: 8 osób w kolumnie 1 — Latus 11 zł 26 gr, 7 osób w kolumnie 2 — Latus 24 zł 22 gr).",
        "kwoty_i_podatki": "Salarium Magistratu: po 20 zł rocznie na osobę; Regestr Pogłównego Miasto Kol. 1: 11 zł 26 gr; Kol. 2: 24 zł 22 gr",
        "transkrypcja": """Że zaś gdy się iaki trafi iakowy Podatek do wybierania zwykły Cech-
mistrze w Mieście, a Wóytowie po Przedmieściach one wybierać, a iż na tym
wielka krzywda Publice dzieie się, kiedy na wybieraniu Wóytowie y in-
ni Exaktorowie z tychże Samych Podatków Szafarze y Wóytowie Expen-
są czynią zbytnią; Zaczem teraz ustanawia się, ażeby Wóytowie Przed-
mieyscy sami tylko wybierali Podatki po Przedmieściach, a z tych
naymnieyszego Szeląga nie ważyli się expensować, ale te w całey
do Rąk Szafarzów Za Kwitami Ich oddawać powinni pod ciężkim na
nich przy przyszłey da Pan Bóg Dyspozycyi winnym Sądzie, Szafarze
zaś od którego co odbiorą Wóyta, kwitować y dowód tenże powinien do
swoich Regestrów każdy podatek rzetelnie zapisać maią, Że zaś
taki Szafarze tak dalece w urzędzie swoim nie są doskonali; przeto im
Regestra Percept wszelkich y Expens, każdej Uchwały y każdego
Podatku Sławetny Pisarz Sadowski Sumiennie rzetelnie y spra-
wiedliwie spisywać powinien. Na co zaś przy przyszłey da Pan
Bóg Dyspozycyi y Rygorowego wykona Jako w spisanych Rege-
strów, ani Publica, ani Miasta, y Samych Szafarzów bynaymniey
nie zawiódł, y nie oszukał. Ażeby zaś w tym rzetelniey sprawiedliwość
w sądownictwie oświadczona była za przyszłą Funduszu Sławet-
ny Magistrat każdemu z osobna Rekognicyą Roczną po Złotych
Dwadzieścia fl 20 ma zapłatę, Magistrat otrzymać z Podat-
ków Publicznych. Szafarze zaś maią się starać aby na Pijaty-
ki y inne niepotrzebne Expensa Pieniędzy Skarbowych nie szafowali
którzy Równą Pensyą mieć będą.
Że zaś Regestr Pogłownego uformowany być [tu?] nie może
ponieważ podczas incidencyi tego ludzie et adesse et abesse zwy-
kli więc po interim Regestr Raty Pierwszey Marcowey Roku
teraźnieyszego A. 1744 Nacyi Chrześciańskiey Percepta
y Komputuie się in scripto na który pomieniony Podatek Raty
pierwszey wybierano Regestr Pogłownego.

MIASTO                   Rata | Marzec      Transport      Złote | Grosze
Antoni Latosiewicz .....  1   |  1          Szymon Szankiewicz  2  | 10
Jan Fyrzer .............  2   | 17          Szymon Marszałek .  1  |  1
Franciszek Kowal .......  1   |  1          Stanisław Zdyb ...  2  |  2
Michał Szymura .........  1   |  1          Jan Zdyb .........  2  |  2
Andrzey Sadowski .......  1   |  1          Antoni Zanieski ..  2  |  2
Kazimierz Stachowicz ...  1   |  1          Matyasz Wolak ....  1  |  1
Andrzey Połokowicz .....  2   |  2          Stanisław Janczyk.  2  |  2
Antoni Sulkowski .......  2   |  2
                 Latus.. 11   | 26.                  Latus .. 24   | 22.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 150,
        "pagina": "fol. 75r",
        "data_rok": "1744",
        "osoby_i_podmioty": "[Jakub Ślusarz] / [Matyasz Drąga] / [Michał Gierka] / [Wojciech Brygida] / [Jan Młynarz] / [Piotr Połokowicz] / [Antoni Latosiewicz] / [Zychowa wdowa] / [Matyasz Latosiewicz] / [Szymonowa Zdybowiczowa] / [Latosiewiczowa wdowa] / [Antoni Szubciński] / [Marcin Korol] / [Dominik Młynarski] / [Adam Łożoniak] / [Michał Łożoniak] / [Łukasz Fundoniak] / [Wawrzyniec Łożoniak] / [Wojtowiczówna] / [Jan Okoń] / [Antoni Okoń] / [Sidaczowa wdowa] / [Łukaszowa Ponikowska] / [Franciszek Barankiewicz] / [Franciszek Janczyk] / [Kazimierz Młynarczyk] / [Franciszek Połokowicz] / [Wojciech Połokowicz] / [Antoni Kępa] / [Grzegorz Pilaszkiewicz] / [Wdowa Witkowa] / [Andrzej Boguła] / [Adamowa Tokarczykowa] / [Wojciech Wilczyński] / [Augustyn Piasecki] / [Kazimierz Lachon] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Jan Jardzyk] / [Chmurowiczowa wdowa] / [Antoni Pilaszkiewicz] / [Łukasz Macąb] / [Michał Winniczek] / [Adam Skakba] / [Antoni Winniczek] / [Stanisław Balysa] / [Garczarek Winniczek] / [Sobkowa Stachowiczowa] / [Marcinowa Łysina] / [Łukaszowa Wieczorkowa] / [Zdybiowa wdowa] / [Dudkowa Woźniczówna] / [Agnieszka Kaczkówna] / [Krzyska Kaczkówna] / [Anna Gorczyczonka] / [Jadwiga Banachówna] / [Zysikówna wdowa] / [Petryna Boguczonka] / [Walenty Rogalski] / [Paweł Tkaczyk] / [Stanisław Wolak] / [Antonikowa wdowa] / [Jan Pašek] / [Paweł Bieniek] / [Matyasz Łapka] / [Bartosz Łapka] / [Tomasz Nowak] / [Wawrzyniec Jeś] / [Matheusz Rymarczyk] / [Szymonowa Tokarczykowa] / [Wojciech Tokarczyk] / [Jan Laganka] / [Antoni Tokarczyk] / [Jan Jajczyk] / [Marcin Zdyb] / [Matyasz Czeleja] / [Wojciech Czeleja] / [Mikołaj Nowaczek]",
        "kategoria": "Regestr pogłównego 1744",
        "opis_sprawy": "Druga strona Regestru Pogłównego z roku 1744 w układzie dwukolumnowym: Kolumna 1 (dokończenie Miasta — 42 pozycje, Latus 92 zł 15 gr) oraz Kolumna 2 (dokończenie Miasta z komornicami i wdowami oraz początek Przedmieścia Piasek — 39 pozycji, Latus 137 zł 17 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 92 zł 15 gr; Kolumna 2 Latus: 137 zł 17 gr",
        "transkrypcja": """[KOLUMNA 1: Miasto cd.]                    Rata | Marzec
                            Transport fl .. 24  | 22
Jakub Ślusarz ............................   2  |  2
Matyasz Drąga ............................   2  |  2
Michał Gierka ............................   1  |  1
Woyciech Brygida .........................   2  |  2
Jan Młynarz ..............................   3  |  3
Piotr Połokowicz .........................   2  |  2
Antoni Latosiewicz .......................   2  |  2
Zychowa wdowa ............................   -  | 15
Matyasz Latosiewicz ......................   1  |  1
Szymonowa Zdybowiczowa ...................   -  | 15
Latosiewiczowa wdowa .....................   -  | 15
Antoni Szubciński ........................   2  |  2
Marcin Korol .............................   2  |  2
Dominik Młynarski ........................   1  |  1
Adam Łożoniak ............................   2  |  2
Michał Łożoniak ..........................   1  |  1
Łukasz Fundoniak .........................   1  |  1
Wawrzyniec Łożoniak ......................   2  |  2
Tamże Wóytowiczówna ......................   1  |  1
Jan Okoń .................................   2  |  2
Antoni Okoń ..............................   2  |  2
Sidaczowa wdowa ..........................   -  | 16
Łukaszowa Ponikowska .....................   -  | 16
Franciszek Barankiewicz ..................   1  |  1
Tamże Komornica ..........................   2  |  2
Franciszek Janczyk .......................   2  |  2
Kazimierz Młynarczyk .....................   2  |  2
Franciszek Połokowicz ....................   1  |  1
Tamże Syn Jego ...........................   2  |  2
Woyciech Połokowicz ......................   2  |  2
Tamże Czeladnik ..........................   -  | 16
Antoni Kępa ..............................   2  |  2
Grzegorz Pilaszkiewicz ...................   1  |  1
Wdowa Witkowa ............................   1  |  1
Andrzey Boguła ...........................   1  |  1
Adamowa Tokarczykowa .....................   1  |  1
Woyciech Wilczyński ......................   3  |  3
Augustyn Piasecki ........................   2  |  2
Kazimierz Lachon .........................   2  |  2
Balcer Kacimirski ........................   1  |  1
Kazimierz Pilaszkiewicz ..................   2  |  2
                                Latus ....  92  | 15.

[KOLUMNA 2: Miasto cd., Przedmieście Piasek]  Rata | Marzec
                            Transport fl .. 92  | 15
Jan Jardzyk ...............................  2  |  2
Chmurowiczowa wdowa .......................  1  |  1
Antoni Pilaszkiewicz ......................  2  |  2
Łukasz Macąb ..............................  2  |  2
Michał Winniczek ..........................  2  |  2
Adam Skakba ...............................  2  |  2
Antoni Winniczek ..........................  1  |  1
Stanisław Balysa ..........................  1  |  1
Garczarek Winniczek .......................  1  |  1
Sobkowa Stachowiczowa .....................  1  |  1
Marcinowa Łysina z Córką ..................  1  | 10
Łukaszowa Wieczorkowa .....................  1  |  1
Zdybiowa wdowa ............................  1  |  1
Dudkowa Woźniczówna .......................  1  |  1
Kaczkówna Agnieszka .......................  1  |  1
Krzyska Kaczkówna .........................  1  |  1
Anna Gorczyczonka .........................  1  |  1
Jadwiga Banachówna ........................  1  |  1
Zysikówna wdowa ...........................  1  |  1
Petryna Boguczonka ........................  1  |  1
Walenty Rogalski ..........................  2  |  2
PRZEDMIEŚCIE PIASEK
Paweł Tkaczyk .............................  2  |  2
Stanisław Wolak ...........................  2  |  2
Antonikowa wdowa ..........................  1  |  1
Jan Pašek .................................  2  |  2
Paweł Bieniek .............................  2  |  2
Matyasz Łapka .............................  2  |  2
Bartosz Łapka .............................  2  |  2
Tomasz Nowak ..............................  2  |  2
Wawrzyniec Jeś ............................  2  |  2
Tamże Komornica ...........................  1  |  1
Matheusz Rymarczyk ........................  2  |  2
Szymonowa Tokarczykowa ....................  1  |  1
Woyciech Tokarczyk ........................  2  |  2
Jan Laganka ...............................  2  |  2
Antoni Tokarczyk ..........................  2  |  2
Jan Jayczyk ...............................  2  |  2
Marcin Zdyb ...............................  2  |  2
Matyasz Czeleia ...........................  2  |  2
Woyciech Czeleia ..........................  1  |  1
Mikołay Nowaczek ..........................  2  |  2
                                Latus .... 137  | 17.""",
        "link_swa": LINK_SWA,
    },
]

assert len(part6_records) == 25

all_records = part5 + part6_records
assert [int(r["nr_skanu"]) for r in all_records] == list(range(1, 151))

out_path = "/home/ubuntu/workspace/Gen/main_data_j28_part6.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordów do {out_path}")
