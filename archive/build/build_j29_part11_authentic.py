#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 11 Jednostki 29 (skany #251-#275 z 318, fol. 121v-133v, 1730-1744).
Wczytuje main_data_j29_part10.json (250 rekordów) i dopisuje 25 pełnych transkrypcji -> main_data_j29_part11.json (275 rekordów).
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part10.json', encoding='utf-8') as f:
    records = json.load(f)

assert len(records) == 250, f"Oczekiwano 250 rekordów z Partii 10, jest {len(records)}"

part11_records = [
    {
        "nr_skanu": 251,
        "obraz": "35_40_0_1_29_251_2068929.jpg",
        "pagina_folio": "fol. 121v",
        "data_rok": "1740",
        "osoby_i_podmioty": "Nosyn Moskowicz; Chaim Moskowicz (brat); Rejza Moskowiczówna (siostra); Benedykt Strzałkowski (burmistrz); Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski)",
        "kategoria": "Darowizna i intromisja (z tekstem hebrajskim)",
        "opis_sprawy": "Dokończenie rozdziału i sprzedaży trzech nieruchomości Nosyna Moskowicza (1740): plac pusty za 12 zł, domostwo za 40 zł, winiarnia za 315 zł (z zastrzeżeniem przeciw bratu Chaimowi i siostrze Rejzie). Intromisja w obecności burmistrzów Benedykta Strzałkowskiego, Franciszka Kosidły, Adama Soponiaka, ławników Jana Morela, Józefa Laszkowicza, pisarza Andrzeja Sadowskiego i sługi miejskiego Andrzeja Surowiaka. Na dole karty 6 wierszy oryginalnego tekstu hebrajskiego.",
        "kwoty_i_podatki": "12 zł (plac pusty); 40 zł (domostwo); 315 zł (winiarnia)",
        "transkrypcja": """Sukcessorom ze Wszystkiem Prawem y Dziedzictwem tak jako Ro-
dzice iego trzymali przedał dał darował y Wiecznemi Czasy
rezygnował Plac pusty wyżey wyrażony za Summę Złotych Dwana-
ście [popr. z Dziesięć], Domostwo za Summę Złotych Czterdzieści [popr. z Trzydzieści], Winiar-
nię za Summę Złotych Trzysta piętnaście te Summy są wyliczo-
ne krom kosztów monety y liczby w Koronie idącey w każdy Zło-
ty rachuiąc po groszy Trzydzieści gotowych odliczonych y odebra-
nych pieniędzy Z których Odebrania przedawca pomienionych Ku-
pców swoich y ich Sukcessorów kwituie y Wolnymi czyni nic
Sobie Prawa ani Sukcessorom Swoim ani bratu Swemu Chaimo-
wi ani Rejzie siostrze Swey niezostawuiąc ale na pomienionych
Kupców Małżonków y ich Sukcessorów wlewaiąc Wiecznemi Cza-
sy. Dopuszczaiąc im w tenże Plac pusty w Domostwo y w Winiarnię
Urzędowey realney Intromissyey y Spokoynego Używania, Którego
Placu Domostwa y Winiarni mocni będą jako swych Własnych ciż
Kupcowie zażywać y na swoy pożytek iaki będą chcieli naylepszy
y swoich Sukcessorów obracać bez żadney przeszkody różnych
osób Submittuie tenże Przedawca Kupców Swoich od Wszelakich
impetycyey Według Prawa Maydeburskiego ile tego będzie po-
trzeba oswobodzać bronić y zastępować. Na którey Intro-
missyey byli Sławetni Mężowie Benedykt Strzałkowski, Fran-
ciszek Kosidło, Adam Soponiak Burmistrzowie Krasniccy, Jan
Morel, Józef Laszkowicz Ławnicy Andrzej Sadowski Pisarz którzy We-
dług Prawa Maydeburskiego po trzy kroć obwoławszy przez Opa-
trznego Andrzeia Surowiaka Sługę Mieyskiego pod Zieloną
rozgą Oddali Co iest do Akt Ninieyszych Zapisano
[Poniżej 6 wierszy zapisu w języku hebrajskim]""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 252,
        "obraz": "35_40_0_1_29_252_2068940.jpg",
        "pagina_folio": "fol. 122r",
        "data_rok": "1740",
        "osoby_i_podmioty": "Helena Sadowska; Andrzej Sadowski (mąż, pisarz miejski); Tomasz Tyrawski (brat/szwagier); Maciej Łatoszewicz [? / Laszkowicz] (sąsiad); Starsi Bractwa Mogiłek Żydowskich",
        "kategoria": "Sprzedaż ogrodu po pożarze",
        "opis_sprawy": "Akt z środy po św. Piotrze i Pawle 1740 r.: pogorzelcy Helena Sadowska z mężem Andrzejem Sadowskim (pisarzem miejskim), dotknięci przypadkowym ogniem, w którym spłonęło wszystko tak, że nie zostało im kawałka chleba i ledwo dzieci z ognia wyniesiono, sprzedają ogródek z kilkunastu śliwinami przy ogrodzie Foxowskim (należącym im z bratem Tomaszem Tyrawskim po rodzicach, między Mogiłkami Żydowskimi za furtką ku Podlesiu a Maciejem Łatoszewiczem [?]) Starszym Bractwa Mogiłek Żydowskich za 50 złp.",
        "kwoty_i_podatki": "50 złp (cena ogródka przy Mogiłkach Żydowskich)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria
Quarta post Festum Sanctorum Petri et Pauli Apostolorum
proxima Anno Dni 1740
Przed Urzędem Oboygym y Aktami Wóytowskiemi przysięgłemi Oblicznie sta-
nąwszy my przedawcy Małżonkowie niżey na podpisie Wyrażeni bę-
dąc Ogniem przypadkowym od Pana Boga nawiedzeni przez tak
ciężką służebney Ręki [?], y nie maiąc innego sposobu do bytu
domowego, przynaymniey tym czasem ażeby Stodoła, lubo przy te-
raźnieyszey naszey ciężkiey mizeryey y upadku, kiedy nam Chle-
ba kawałka nie zostało ani żadnego pożywienia, tudzież Wszystkie
rzeczy tak ruchome iako y nieruchome w perzynę poszły, ledwo
co aby dziatki z Ognia wyniesiono. Za co podziękowawszy Panu
Bogu że iesteśmy Zdrowi na Ciele y Umyśle nieprzymuszeni ani
żadnym błędem uwiedzeni, iaśnie jawnie dobrowolnie Mał-
żonek Sam przez się z przytomnością Małżonki moiey Swoiey
Sposób iednostaynemi Słowy Zeznaliśmy y Wyznali Iż my
Ogródek z kilkunastu śliwinami do tego Ogródka należącemi
quondam Foxowski nazwany Nam Małżonkom y Tomaszowi
Tyrawskiemu Szwagrowi memu a Bratu rodzonemu Żony moiey
po Rodzicach naszych naturalnym Sposobem w podział per
medium należący, żadnym długiem nieonerowany, Wedle dro-
gi pospolitey ciągnący się od Miasta ku Podlesiowi między
miedzami z iedney Mogiłek Żydowskich za furtką Mieyską
ku Podlesiowi z drugiey Strony Ucciwego Macieia Łatoszewicza [? / Laszkowicza]
leżący tak iako iest w Sobie Ograniczony. Starozakonnym Star-
szym Bractwa do Mogiłek należącym przedaliśmy dali da-
rowali y Wiecznemi Czasy imieniem naszym y Sukcessorów
naszych, a to za Summę Złotych Polskich Pięćdziesiąt Któ-
rey monety y liczby w Koronie idącey w każdy Złoty rachując
po groszy 30 gotowych y Zupełnie wyliczonych pieniędzy
Z którey Summy Wyżey Wyrażoney nos na wszystkie Urzędy""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 253,
        "obraz": "35_40_0_1_29_253_2069049.jpg",
        "pagina_folio": "fol. 122v",
        "data_rok": "1740",
        "osoby_i_podmioty": "Helena Sadowska; Andrzej Sadowski (pisarz); Tomasz Tyrawski (brat/szwagier); Starsi Bractwa Mogiłek Żydowskich",
        "kategoria": "Rezygnacja ogrodu (dokończenie)",
        "opis_sprawy": "Dokończenie sprzedaży ogródka ze śliwinami dla Starszych Bractwa Mogiłek Żydowskich (1740), z zastrzeżeniem zabezpieczenia przed roszczeniami brata/szwagra Tomasza Tyrawskiego (u którego Sadowscy mają pożyczonych 20 zł na kartę podpisaną jego ręką). Podpisy: Andrzej Sadowski pisarz przysięgły kraśnicki oraz Helena Sadowska krzyżykiem.",
        "kwoty_i_podatki": "20 zł (pożyczka dana Tomaszowi Tyrawskiemu na kartę)",
        "transkrypcja": """y litkup my przedawcy spendowaliśmy, z których pieniędzy Ode-
brania y rzetelnego odliczenia my Przedawcy pomienionych Ku-
pców naszych teraz y napotym będących Kwituiemy y Wolne-
mi czynimy Wiecznemi Czasy, nic Sobie Prawa ani Własno-
ści ani Potomkom naszym niezostawuiąc ale na pomie-
nionych Kupców Swoich y ich następców wlewamy. Dopu-
szczając im realney Urzędowey Intromissyey y spokoyney
possessyey bez żadney przeszkody różnych Osób którego
Kupna y Ogródka z Śliwinami mocni będą pomienieni Ku-
pcy y po nich następujący Starsi tegoż Bractwa Mogiłek
Zażywać przedać dać darować y na swoy pożytek iaki bę-
dą chcieli Obracać. Submittuiemy się też my Przedawcy
Kupców swoich Od Wszelkich Impetycyey różnych Osób ile
od pomienionego Tomasza Tyrawskiego lub od iego Sukcesso-
rów Szwagra mego a brata Żony moiey u którego mamy
pożyczonych Złotych Dwadzieścia na które mamy na
my Kartę od niego y iego ręką podpisaną Zastępować bronić
y oswobodzać Według Prawa Maydeburskiego Quae quidem
Resignatio Maioris firmitatis Gratia est Actis praesentibus
inserta et solidata
Andrzej Sadowski
Pisarz przysięgły krasni-
cki
Helena Sadowska iako pi-
sać nieumiejąca kładę
Znak Krzyża Świętego X""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 254,
        "obraz": "35_40_0_1_29_254_2068978.jpg",
        "pagina_folio": "fol. 123r",
        "data_rok": "1740 / 1730",
        "osoby_i_podmioty": "Jakub Markowicz; Czarna z Pinkwasów (żona Jakuba); Marek Łazarz [?] (tłumacz); Pinkwas Dawidowicz (nieboszczyk); Starsi Synagogi Kraśnickiej; Rabin Szczebrzeski [? / Przedborski]",
        "kategoria": "Oblata donacji z hebrajskiego",
        "opis_sprawy": "Akt z poniedziałku przed św. Wawrzyńcem 1740 r.: Jakub Markowicz i Czarna z Pinkwasów małżonkowie oblatują w aktach miejskich z hebrajskiego na polski przetłumaczoną (przez Marka Łazarza [?]) kopię donacji z 1730 r. od sukcesorów zmarłego Pinkwasa Dawidowicza dla zięcia Jakuba Markowicza (w obecności Starszych Synagogi Kraśnickiej), powołującą się na dekret rabina Szczebrzeskiego [?] i Sądu Duchownego Kraśnickiego w sprawie podziału domu i winiarni po spłaceniu długów Pinkwasa przez zięcia.",
        "kwoty_i_podatki": "Brak kwot (spłata długów po Pinkwasie Dawidowiczu)",
        "transkrypcja": """Actum Crasnicii Coram Officio Advocatiali
et Scabinali Jurato Crasnicensi Feria Secunda ante
Festum Sancti Laurentii Martyris pxa Anno
Domini 1740
Przed tymże Urzędem personaliter Stanąwszy Starozakon-
ny Jakub Markowicz y Czarna de gente Pinkwasówna
Małżonka iego Obywatele Krasniccy żądali od pomienio-
nego Urzędu ażeby mieli Swoy Zapis Oblatowany
w Aktach Mieyskich przysięgłych krasnickich który
Zapis iest de Verbo ad Verbum z Hebrayskiego na
Polski [przetłumaczony przez Marka Łazarza / tłumacza?] którego Zapisu sequitur tenor talis
Kopia Donacyey y Rezygnacyey od Sukcessorów Wszy-
stkich Nieboszczyka Pinkwasa Dawidowicza dana
Wnięciu [Zięciu] tegoż Pinkwasa to iest Jakubowi
Markowiczowi przy przytomności Starszych Syna-
gogi Krasnickiey
Lubo prawda iuż stanął Dekret ten od Sławetnego Pa-
na Rabina Szczebrzeskiego [? / Przedborskiego] tudzież od Sądu Ducho-
wnych krasnickich, w ten czas kiedy był tenże R-
bin destynowany z rozkazu J. W. IMci Pana Miłości-
wego y Dobrodzieia naszego, dla pomiarkowania po-
działu Domu, Winiarni, także ławek w Szkole mię-
dzy nami iako iest Wyrażony Dekret w rękach każde-
go z nas Osobno, ale iednym stylem pisany. Więc nie
trzeba by to potwierdzenia od nas, iednak obawiając
się trzeba na potym w Odległych Czasach mogły by się znay-
dować iakie papiery dane któremu z nas od Oyca nasze-
go Pinkwasa które mogą Kontrować Dekretowi wyżey""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 255,
        "obraz": "35_40_0_1_29_255_2069033.jpg",
        "pagina_folio": "fol. 123v",
        "data_rok": "1740 / 1730",
        "osoby_i_podmioty": "Jakub Markowicz; Pinkwas Dawidowicz; Wigdorowski (sąsiad); Chaja Pinkwasowa (sąsiadka); Szymon Eliaszowicz (sąsiad w bóżnicy)",
        "kategoria": "Oblata donacji (opis majątku i ławek)",
        "opis_sprawy": "Dokończenie kopii donacji dla Jakuba Markowicza: przekazanie całego placu po domu ojcowskim spalonym w ogniu (między domem Wigdorowskim a domem Chai Pinkwasowej) ze sklepami górnym i dolnym, browarem, naczyniami i dwoma kotłami miedzianymi (wielkim i małym) oraz dwóch ławek w bóżnicy — jednej w szkole męskiej przy murze od wschodu słońca podle miejsca Szymona Eliaszowicza, drugiej w szkole białogłowskiej przy murze od zachodu w kącie do ściany północnej.",
        "kwoty_i_podatki": "Brak kwot (plac, sklepy, browar, 2 kotły, 2 ławki w bóżnicy)",
        "transkrypcja": """wyrażonemu, tedy my wszyscy na podpisie wyrażeni zgodziliś-
my się na iedno ażeby każdy z nas takowy Papier Osobli-
wie miał w rękach Swoich Zgodziłem nas wszystkich, Ponie-
waż Szwagier Nasz Jakub Markowicz Swoich Własnych
pieniędzy dał tak wiele na Zapłacenie y uspokojenie kre-
dytorów Nieb. Oyca naszego Pinkwasa iako iest wyra-
żono w Dekrecie. Więc Wszystek Plac gdzie Oycowski
Dom był przed ogniem budowany wszerz ten ma Plac mi-
dzę z iedney Strony Domu Wigdorowskiego a z drugiey
Strony Domu Chai Pinkwasowey, a w wzdłuż po
rzynasie z Rynku równo innych Placów, a na tyle
także ciągnie się równo innych Placów teyże Pierzey.
Tedy ten wyrażony Plac Wszystek wzdłuż y wszerz tak
Ze Sklepy Górny y dolny na tymże Placu które Zostały po
Ogniu, także gdzie Browar był Wybudowany, y wszelkie
naczynia do Browaru należące, kotły dwa Miedzia-
ne Wielki y Mały, także Mieysce gdzie była Szaba-
sowa [?] przeciwko Browaru to wszystko iuż Wiecznemi Cza-
sy należeć będą Jakubowi Markowiczowi Szwagrowi
naszemu y Sukcessorom iego napotym będącym, nie zosta-
wuiemy sobie żadnego Prawa ani Wolności ani żadney
pretensyey niemamy tako do Domu iako y do innych rze-
czy Wyrażonych. Także Ławek dwie iedna w Szkole
Męskiey przy Murze od wschodu Słońca podle Miey-
sca które się należy Szymonowi Eliaszowiczowi do sa-
mego muru na północ. Druga Ławka w Szkole Bia-
łogłowskiey także przy murze od Zachodu w kącie
do ściany północney. Tedyż te dwie Ławki należą""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 256,
        "obraz": "35_40_0_1_29_256_2069003.jpg",
        "pagina_folio": "fol. 124r",
        "data_rok": "1730 / 1740",
        "osoby_i_podmioty": "Jakub Markowicz; Szendla Moskowiczowa (żona nieb. Pinkwasa); Ayzik Moskowicz; Lowa Aizikowa; Szymon Eliaszowicz; Rechla (żona Szymona); Mordko Abramowicz (wnuk); Chaia Herszkowiczowa; Dawid (syn Chai); Wulw (syn Chai); Sentiman [?] (syn Chai); Wulw Berek (wnuk); Leybuś Berkowicz (wnuk); Lachman Zelikowicz (syndyk, świadek); Nausel Leyzorowicz (świadek)",
        "kategoria": "Oblata donacji (podpisy sukcesorów)",
        "opis_sprawy": "Zakończenie oblaty z 17 grudnia 1730 r. na rzecz Jakuba Markowicza (zrzeczenie się wszelkich roszczeń i obrona przed sądami komisarskimi, zamkowymi, miejskimi i żydowskimi) wraz z listą podpisów żony i sukcesorów nieboszczyka Pinkwasa oraz świadków (syndyka Lachmana Zelikowicza i Nausela Leyzorowicza).",
        "kwoty_i_podatki": "Brak kwot (zrzeczenie się praw i podpisy sukcesorów)",
        "transkrypcja": """temuż Jakubowi Szwagrowi Wiecznemi Czasy iemu y Suk-
cessorom iego nie zostawuiąc Sobie żadnego Prawa, a choćby
potym naydowały iakie kolwiek papiery w rękach którego z
nas powinni być annihilowane y za nic zaważone po któ-
rych żaden Sąd nie ma się Interesować Sędziów Innych
y Owszem upraszamy Każdego Sądu lub Naywyższego Są-
dów Kommissarskich Zamk. Zamy. lub też Mieyskich
lub też Żydowskich, ieżeliby który z nas albo z
Sukcessorów naszych napotym będących miał rościć So-
bie iaką kolwiek pretensyę, lub ustną lub iakim Doku-
mentem onego iakim kolwiek Sposobem przyczyny albo
korzygować Donacyę wyżey Wyrażoną, Wszyscy my
powinniśmy stanąć przeciw niemu a utrzymać Stronę Jaku-
ba Szwagra Naszego na fundamencie słusznym, a ie-
żeliby tenże Jakub Szwagier nasz, miał iaki kolwiek
koszt łożyć lub mały lub Wielki broniąc się aby się
utrzymał przy Prawie Swoim, tedy każdy z nas powi-
nien oddać pomiarkowawszy co się na niego należeć
będzie statecznie gotowemi pieniędzmi bez Wszel-
kiey odłogi y wymów. Co dotrzymać deklaruiemy y obo-
wiązuiemy się pod przysięgą. Kassuiąc Wszystkie Mani-
festacye y Protestacye ieżeliby który uczynił zaraz
w iakim kolwiek Prawie Co dla lepszej Wiary y wagi
y Waloru Sami się naszemi rękami Własnemi podpisuiemy
Datt. w Krasniku d. 17 Xbris 1730mo Ano
Szendla Moskowiczowa Żona Nieb. Pinkwasa
Ayzik Moskowicz y Lowa Żona Aizikowa
Szymon Eliaszowicz y Rechla Żona iego
Mordko Abramowicz Wnuk Pinkwasów
Chaia Herszkowiczowa z Synami Dawidem Wulwem y Sentimanem [?]
Wulw Berek y Leybuś Berkowiczowie Wnukowie Pinkwasowi
Lachman Zelikowicz syndyk, Nausel Leyzorowicz Świadkowie
iako się wyżey wyrażeni przy nich podpisali""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 257,
        "obraz": "35_40_0_1_29_257_2068986.jpg",
        "pagina_folio": "fol. 124v",
        "data_rok": "1740",
        "osoby_i_podmioty": "Kazimierz Stachowicz; Ewa z Grymuzińskich (żona Kazimierza); Szymon Eliaszowicz (sąsiad); Marek Jozefowicz (sąsiad); Jakub Markowicz; Czarna z Pinkwasów",
        "kategoria": "Sprzedaż połowy ogrodu",
        "opis_sprawy": "Akt z poniedziałku przed św. Wawrzyńcem 1740 r.: Kazimierz Stachowicz i Ewa z Grymuzińskich małżonkowie sprzedają połowę ogrodu Grymuzińskiego po rodzicach (między winiarniami Szymona Eliaszowicza i Marka Jozefowicza, wedle drogi do winiarni) starozakonnym Jakubowi Markowiczowi i Czarnej z Pinkwasów małżonkom za 75 złp.",
        "kwoty_i_podatki": "75 złp (cena połowy ogrodu Grymuzińskiego)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito
Jurato Crasnicensi Feria Secunda ante Fe-
stum Sancti Laurentii Martyris pxa
Anno Domini 1740
Przed tymże Urzędem Oboygym przysięgłym krasnickim y Akta-
mi Ninieyszemi przysięgłemi krasnickiemi oblicznie stanąwszy
Ucciwy Kazimierz Stachowicz y Ewa de gente Grymuzionka
Małżonka iego Oboie Zdrowi na Ciele y Umyśle nieprzy-
muszeni ani żadnym błędem Uwiedzeni iaśnie jawnie do-
browolnie Słowy Wymowliwemi Małżonek sam przez się z przy-
tomnością Małżonki Swey Oboie zeznali y Wyznali Iż Oni
Swoiego połowę Ogroda nazwanego Grymuziński natural-
nym Sposobem po ich Rodzicach Onym należący nikomu
niezawiedziony ani żadnym długiem onerowany, Mię-
dzy Winiarniami z iedney Niewiernego Szymona Eliaszowicza
z drugiey Strony Niewiernego Marka Jozefowicza wedle
drogi którą Sobie Zostawił Szymon Eliaszowicz dla
przejazdu do Swey Winiarni leżący Ze Wszystkim Prawem
Państwem y Dziedzictwem iako sami trzymali, przedali
y Wiecznie rezygnowali Starozakonnemu Jakubowi
Markowiczowi y Czarney de gente Pinkwasównie Mał-
żonce iego y ich Sukcessorom a to za Summę Złotych
Polskich y z kosztami Siedmdziesiąt pięć monety y licz-
by w Koronie idącey w każdy Złoty rachując po groszy 30
gotowych y odliczonych pieniędzy Z którey Summy po-
mienieni przedawcy Małżonkowie zgodne iednostay-
nemi głosy przerzeczonych Kupców Swoich y ich Suk-
cessorów kwituią y Wolnemi Czynią Wiecznemi Czasy""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 258,
        "obraz": "35_40_0_1_29_258_2068984.jpg",
        "pagina_folio": "fol. 125r",
        "data_rok": "1740–1741",
        "osoby_i_podmioty": "Kazimierz Stachowicz; Ewa z Grymuzińskich; Jakub Markowicz; Czarna z Pinkwasów; Benedykt Strzałkowski (burmistrz); Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (woźny miejski); Ezera Libermanowicz [?]; Sara Moskowiczówna (żona Ezery)",
        "kategoria": "Intromisja / Sprzedaż domu żydowskiego",
        "opis_sprawy": "Zakończenie sprzedaży połowy ogrodu Grymuzińskiego (z wyłączeniem ostatniej chałupki z komórką w rogu ogrodu; intromisja z udziałem burmistrzów Benedykta Strzałkowskiego, Franciszka Kosidły, Adama Soponiaka, ławników Jana Morela i Józefa Laszkowicza, pisarza Andrzeja Sadowskiego i woźnego Andrzeja Gawlika). Poniżej akt z wtorku przed Oczyszczeniem NMP 1741 r.: Ezera Libermanowicz [?] i Sara Moskowiczówna (powtórnego małżeństwa) rozpoczynają sprzedaż swego domu...",
        "kwoty_i_podatki": "Brak kwot (wyłączenie chałupki; początek aktu z 1741 r.)",
        "transkrypcja": """y zaraz ex nunc pomienioną połowę Ogroda przerzeczonym Ku-
pcom Swoim w realną y spokoyną possessyą puszczaią, Nic Sobie
Prawa ani Własności do pomienionego połowy Ogroda (krom
Jedney Chałupki która w Rogu tegoż Ogroda stoi bez
Ziemi tylko z Komórką która na ten Czas iest spustoszała do
którey Chałupki Kawałka Gruntu należeć nie powinno krom
Okapu iednego w Około Chałupki,) ani Sukcessorom Swoim
nie zostawuią ale na pomienionych Kupców Swoich y ich
Sukcessorów wlewaiąc Którego pomienionego połowy Ogro-
da mocni będą przerzeczeni Kupcowie y ich Sukcessorowie
Zażywać przedać dać darować y na swoy pożytek iaki
będą rozumieli naylepszy Obracać bez żadney przeszko-
dy różnych Osób tak poblizszych iako y Odległych
Na którey Intromissyey byli Sławetni Mężowie Benedykt
Strzałkowski Franciszek Kosidło Adam Soponiak
Burmistrze Krasniccy Jan Morel Józef Laszkowicz Ła-
wnicy Andrzej Sadowski Pisarz którzy Według Pra-
wa Maydeburskiego po trzy kroć Obwoławszy przez Opa-
trznego Andrzeia Gawlika Woźnego Mieyskiego pod
Zieloną rozgą Oddali Co iest do Akt Ninieyszych Za-
pisano
Actum Crasnicii Coram Officio Composito Jurato Crasni-
censi Feria Tertia ante Festum Purificationis Beatissimae
Mariae Virginis proxima Anno Dni 1741
Przed tymże Urzędem Oboygym przysięgłym krasnickim personaliter
Stanąwszy Starozakonny Ezera Libermanowicz [?] y Sara Mosko-
wiczówna powtórnego Małżeństwa, Małżonkowie Zdrowi będąc na
Ciele y Umyśle nieprzymuszeni Oboie ani żadnym błędem uwiedzie-
ni Spólnie zeznali y wyrażliwemi słowy wyznali. Iż Oni Dom Swoy""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 259,
        "obraz": "35_40_0_1_29_259_2069016.jpg",
        "pagina_folio": "fol. 125v",
        "data_rok": "1741",
        "osoby_i_podmioty": "Ezera Libermanowicz [?]; Sara Moskowiczówna; Izrael Eliaszowicz (sąsiad); Leyzor Dawidowicz (sąsiad); Sławetny Leyzerowicz [? / Szawel]; Estera Majerowiczówna (żona); Benedykt Strzałkowski (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Szymon Marszałek (deputat Trybunału Zamoyskiego); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski); Kazimierz Stachowicz; Ewa z Grymuzińskich",
        "kategoria": "Sprzedaż domu w Rynku / Sprzedaż chałupy",
        "opis_sprawy": "Dokończenie sprzedaży domu z półplacem w Rynku (między Izraelem Eliaszowiczem a Leyzorem Dawidowiczem) przez Ezerę Libermanowicza i Sarę Moskowiczównę dla Sławetnego [? Szawła] Leyzerowicza i Estery Majerowiczówny za 50 czerwonych złotych (intromisja: burmistrz Benedykt Strzałkowski, ławnicy Jan Morel, Józef Laszkowicz, Szymon Marszałek deputat Najwyższych Sądów Trybunału Zamoyskiego, pisarz Andrzej Sadowski, sługa miejski Andrzej Surowiak). Poniżej akt z piątku po Oczyszczeniu NMP 1741 r.: Kazimierz Stachowicz i Ewa z Grymuzińskich sprzedają swą ostatnią chałupkę.",
        "kwoty_i_podatki": "50 czerwonych złotych (cena domu z półplacem w Rynku)",
        "transkrypcja": """Własny swoim kosztem wybudowany za Półplacu tu w Rynku między
Domami na ten Czas pustemi z iedney Niewiernego Izraela Eliaszowicza
z drugiey Strony Niewiernego Leyzora Dawidowicza leżący tak jako iest
w Sobie Ograniczony, Niewiernemu Sławetnemu [? Szawłowi] Leyzerowiczowi y Esterze
Maierowiczównie Małżonce iego z Domu z Półplacem pomieniony Kupiec mo-
cen będzie zażywać przedać dać darować y Wiecznemi Cza-
sy rezygnowali a to za Summę Czerwonych Złotych Pięćdziesiąt goto-
wych y zupełnie odliczonych pieniędzy, Krom Kosztów Z których Odebra-
nia y rzetelnego odliczenia pomienieni Przedawcy Kupców swoich y ich
Sukcessorów Kwituią y Wolnymi czynią wiecznemi Czasy nic sobie Pra-
wa ani Potomkom Swoim niezostawuiąc ale na pomienionych Kupców
Swoich y ich Sukcessorów wlewaiąc, Dopuszczaiąc oraz rzetelney Urzę-
dowey Intromissyey y spokoyney Possessyey bez żadney przeszkody Wsze-
lakich Osób Którego Kupna y Domu z Półplacem pomieniony Kupiec mo-
cen będzie zażywać przedać dać darować y na Swoy pożytek iaki
będzie chciał naylepszy obracać. A nadto Submittuie się też pomie-
niony Przedawca Kupca swego od Wszelakiey Impetycyey prawney ró-
żnych Osób tak poblizszych iako y odległych tudzież y od długów
zastępować y Oswobodzać ile tego potrzeba będzie. Na którey In-
tromissyey byli Sławetni Mężowie Benedykt Strzałkowski Burmistrz
Kras. Jan Morel Józef Laszkowicz Ławnicy, Szymon Marszałek
Deputat Naywyższych Sądów Trybunatu Zamoyskiego Andrzej Sa-
dowski Pisarz którzy Według Prawa Maydeburskiego po trzy-
kroć Obwoławszy przez Opatrznego Andrzeia Surowiaka Sługę
Mieyskiego pod Zieloną rozgą Oddali. Quod Actis praesentibus Con-
notatum
Actum Crasnicii Coram Officio Composito Jurato Cra-
snicensi Feria Sexta post Festum Purificationis
Beatissimae Mariae Virginis pxa Anno Dni 1741
Przed tymże Urzędem Oboygym personaliter Stanąwszy Ucciwy
Kazimierz Stachowicz y Ewa de gente Grymuzionka Małżon-
ka iego Oboie Zdrowi na Ciele y Umyśle nieprzymuszeni ani ża-
dnym błędem zawiedzeni, ale iaśnie jawnie dobrowolnie Zezna-
li y Wyraźliwemi słowy Wyznali Iż Oni maiąc pilną tego po-
trzebę tęż iuż ostatnią Chałupkę y z tym Gruntem na którym""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 260,
        "obraz": "35_40_0_1_29_260_2069050.jpg",
        "pagina_folio": "fol. 126r",
        "data_rok": "1741",
        "osoby_i_podmioty": "Kazimierz Stachowicz; Ewa z Grymuzińskich; Jakub Markowicz; Czarna z Pinkwasów; Andrzej Boguta (przedmieszczanin); Zofia z Staniuchów [?] (żona Andrzeja); Ćwikliński (sąsiad); Kamiński (sąsiad); Grzegorz Prystański [? / Pryszemski]; Petronella z Frankiewiczów (żona Grzegorza)",
        "kategoria": "Sprzedaż chałupki / Sprzedaż chałupy z ogrodem",
        "opis_sprawy": "Dokończenie sprzedaży ostatniej chałupki Kazimierza Stachowicza i Ewy z Grymuzińskich (na ogrodzie Grymuzińskim) Jakubowi Markowiczowi i Czarnej z Pinkwasów za 15 złp (z prawem mieszkania do Wielkiej Nocy). Poniżej akt z wtorku przed św. Maciejem Apostołem 1741 r.: Andrzej Boguta przedmieszczanin z żoną Zofią sprzedają chałupę z ogrodem i kawałkami ku Podlesiu (między ogrodami Ćwiklińskiego a Kamińskiego) Grzegorzowi Prystańskiemu [?] i Petronelli z Frankiewiczów za 215 złp.",
        "kwoty_i_podatki": "15 złp (chałupka Stachowicza); 215 złp (chałupa z ogrodem Boguty)",
        "transkrypcja": """Chałupka stoi na Ogrodzie Grymuzińskim którego tegoż Ogroda połowę pomienieni
Stachowiczowie Małżonkowie przedali Starozakonnemu Jakubowi
Markowiczowi y Czarney de gente Pinkwasównie Małżonce iego y ich
Sukcessorom Czasy Wiecznemi iako ich Zapis Opiewa Sub Actu Feria
Secunda ante Festum Sancti Laurentii Martyris pxa Anno Dni 1740
także ciż pomienieni Przedawcy tymże Kupcom Małżonkom przedaią ten-
że Kawałek Gruntu oraz y z Chałupką Czasy Wiecznemi za Summę Zło-
tych piętnaście daią daruią y rezygnuią nic Sobie iuż Prawa ani
Własności ani Sukcessorom Swoim do pomienioney Chałupki y tego Kawał-
ka Placu nie zostawuią ale na pomienionych Kupców y ich Sukcessorów
wlewaią. Tymże pomienionym Przedawcom pomienieni Kupcowie w tey-
że Chałupce dozwalaią Mieszkać do Wielkiey Nocy w tymże Roku,
a po Wielkiey Nocy maią się bez żadnych Hałasów ani Prawnych
Terminów wyrugować Co iest do Akt Ninieyszych Zapisano
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi
Feria Tertia ante Festum Sancti Mathiae Apostoli Proxima
Anno Domini 1741
Przed tymże Urzędem Oboygym przysięgłym krasnickim y Aktami Niniey-
szemi przysięgłemi krasnickiemi Oblicznie stanąwszy Ucciwy Andrzej
Boguta Przedmieszczanin Krasnicki z Zofią z Staniuchów [? / Sławianków] Małżonką swą
Zdrowi na Ciele y Umyśle nieprzymuszeni ani żadnym błędem uwiedzeni
iaśnie jawnie dobrowolnie zeznali y Wyraźliwemi słowy Wyznali Iż Oni Swoią
Własną Chałupę y z Ogrodem z Przadami nikomu niezawiedzioną ani żadnym
długiem Onerowaną na Przedmieściu ku Podlesiowi między miedzami z iedney
Ćwiklińskiego z drugiey Strony Kamińskiego Ogrodów ze Wszystkim Pra-
wem y Własnością przedali Panu Grzegorzowi Prystańskiemu [? / Pryszemskiemu] y Petro-
nelli de gente Frankiewiczównie Małżonce iego y ich Sukcessorom za
Summę Złotych Polskich Dwieście piętnaście monety y liczby w Koro-
nie idącey w każdy Złoty rachując po groszy 30 gotowych odliczonych
y przez się Odebranych pieniędzy Z których Odebrania y rzetelnego od-
liczenia pomienionych Kupców Swoich y ich Sukcessorów Swoiem y Mał-
żonki Swoiey y Wszystkich dzieci tak z Nieboszką Żoną Swoią y z tera-
źnieyszą spłodzonych Kwituią y Wolnemi Czynią Wiecznemi Czasy nic
Sobie Prawa ani Sukcessorom Swoim niezostawuiąc ale na pomienionych""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 261,
        "obraz": "35_40_0_1_29_261_2068946.jpg",
        "pagina_folio": "fol. 126v",
        "data_rok": "1741 / 1735",
        "osoby_i_podmioty": "Andrzej Boguta; Grzegorz Prystański [?]; Petronella z Frankiewiczów; Benedykt Strzałkowski (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski); Ewa z Giżyńskich Szulcińska (żona Antoniego); Antoni Szulciński (mąż); Wawrzyniec Pilaszkiewicz (wójt); Szymon Marszałek (burmistrz); Barbara Szulcińska (najmłodsza córka)",
        "kategoria": "Intromisja / Oblata testamentu",
        "opis_sprawy": "Dokończenie sprzedaży chałupy Andrzeja Boguty dla Grzegorza Prystańskiego [?] i Petronelli z Frankiewiczów (burmistrzowie Benedykt Strzałkowski, Adam Soponiak; ławnicy Jan Morel, Józef Laszkowicz, Mikołaj Grzymek; pisarz Andrzej Sadowski; sługa Andrzej Surowiak). Poniżej oblata testamentu Ewy z Giżyńskich Antoniowej Szulcińskiej (w obecności wójta Wawrzyńca Pilaszkiewicza, burmistrza Szymona Marszałka i pisarza Andrzeja Sadowskiego): mężowi powtórnego małżeństwa i córce z nim Barbarze zapisuje całą niwkę Mazurkowską.",
        "kwoty_i_podatki": "Brak kwot (testamentowy zapis niwki Mazurkowskiej)",
        "transkrypcja": """Kupców Swoich y ich Sukcessorów Wlewaiąc podaiąc im Chałupę ze Wszystkie-
mi pobudynkami które są przy Chałupie z Ogrodem z Krzakami przez Urząd
w realną Intromissyą y spokoyną possessyą Którey Chałupy y Ogroda pomienieni
Kupcy Małżonkowie y ich Sukcessorowie mocni będą jako Swoiey Własney
zażywać przedać dać darować y na swoy pożytek iaki będą chcieli nay-
lepszy y swoich Sukcessorów obracać bez żadney przeszkody różnych Osób
Submittuią się też pomienieni przedawcy Kupców Swoich od Wszelakiey
Impetycyey różnych Osób tak poblizszych iako y Odległych Według Pra-
wa ile tego będzie potrzeba bronić oswobodzać y zastępować. Na którey
Intromissyey byli Sławetni Mężowie Benedykt Strzałkowski Adam
Soponiak Burmistrze Krasniccy, Jan Morel, Józef Laszkowicz, Mi-
kołay Grzymek Ławnicy Andrzej Sadowski Pisarz którzy We-
dług Prawa Maydeburskiego po trzy kroć Obwoławszy przez Opa-
trznego Andrzeia Surowiaka Sługę Mieyskiego pod Zieloną rozgą
Oddali Quae quidem Resignatio maioris firmitatis gratia est Actis
praesentibus inserta memorialique firmata
Oblata Testamentu Sławetney Antoniowey Szulcińskiey
de gente Giżyńconki
Na Affectacyą Sławetney Antoniowey Szulcińskiey Ewy Giżyńconki
Kondescendował Oboygi Urząd to iest Zacnie Sławetny Wawrzyniec
Pilaszkiewicz Wóyt Krasnicki, Szymon Marszałek Burmistrz An-
drzey Sadowski Pisarz taż pomieniona Antoniowa Szulcińska
będąc w Ciężkiey Słabości Zdrowia Swego niewiedząc dnia ani go-
dziny ześcia Swego przy dobrey rekollekcyey takową uczyniła Do-
bra Swego y Gruntów dyspozycyą. Naprzód dziękuiąc Panu Bogu
za Wszystkie Łaski Jego Nayświętsze na nią Choynie Wylane y do-
bra powierzone, którym dobrem tak rozporządziła. Mężowi Swemu
powtórnego Małżeństwa y z Córką Barbarą naymłodszą z nim spło-
dzoną Uważając że długów zostało tak za Nieboszczyka Męża pier-
wszego Małżeństwa jako y po nieboszczyku zaciągnionych, y które dłu-
gi na pilne potrzeby były zaciągnione, a nie na żadne pijaństwa.
Więc Mężowi Swemu zapisuie Niwkę Całą Mazurkowską z taką""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 262,
        "obraz": "35_40_0_1_29_262_2068923.jpg",
        "pagina_folio": "fol. 127r",
        "data_rok": "1735 / 1741",
        "osoby_i_podmioty": "Ewa z Giżyńskich Szulcińska; Antoni Szulciński; Antoni (syn); Agnieszka (córka); Katarzyna (córka); Justyna (młodsza córka); Ewa (młodsza córka); Wawrzyniec Pilaszkiewicz (wójt); Szymon Marszałek (burmistrz); Benedykt Strzałkowski; Andrzej Sadowski (pisarz)",
        "kategoria": "Testament i podział ruchomości",
        "opis_sprawy": "Dokończenie testamentu Ewy Szulcińskiej (dat. 20 marca 1735 r. w Kraśniku): mąż ma spłacić z niwki 19 zł 2 gr długu; synowi Antoniemu zapisuje łąkę w Żłobku [?] i gruszę; starszym córkom Agnieszce i Katarzynie chałupę z sadkiem i ogródkiem siedzianym; młodszym córkom Justynie i Ewie chałupę po dziadku i babce z ogrodem. Ponadto szczegółowy podział inwentarza (2 woły na pogrzeb, krowa) i odzieży (kontusz z 9 srebrnymi guzikami dla Antoniego, jupka niebieska Agnieszce, spódnica zielona Katarzynie, pierzynka i poduszki). Podpisy: Wawrzyniec Pilaszkiewicz, Szymon Marszałek, Benedykt Strzałkowski, Ewa Szulcińska, Andrzej Sadowski.",
        "kwoty_i_podatki": "19 zł 2 gr (dług do spłacenia przez męża)",
        "transkrypcja": """kondycyą aby długi regestrem specyfikowane wypłacał to iest Złotych Dzie-
więćdziesiąt [? / Dziewiętnaście] y groszy dwa, ażeby w tym długu żadney ciężkości dzieciom
pierwszego Małżeństwa nieczynił aby do tego długu nienależały wypła-
cać. Dzieci zaś Obliguię aby się po śmierci moiey do tey Niwki nieintereso-
wały. Synowi Antoniemu zapisuię Łąkę w Żłobku [?] nikomu niezawiedzioną
y Gruszę do Konfektu [?] Tarnowskiego należącą aby mu oyczym dochował do
wzrostu iego, y aby Oyczyma Swym kosztem tey zrodził. Córkom dwiema
Agnieszce y Katarzynie Chałupę z Sadkiem y Ogródkiem siedzianą
Drugim zaś dwiema Córkom Justynie y Ewie zapisuię Chałupę Niebo-
szczyków Dziadka y Babki ich z Ogrodem y Drzewiną. Co zaś ma Pan
Bóg w opiece parę Wołów dwie, Młodszych Cielców parę bron Boże
Śmierci na pogrzeb przedać, Starsze do Woli Bożey na dzieci robić y
krowę się obchodził. Ruchomemi zaś rzeczami tak dysponuię ia-
ko to Kontusz z Srebrnemi guzikami dziewięcią który iest w Zasta-
wie aby był wykupiony y dochowany do wzrostu Syna Antoniego
Jupka Niebieska Agnieszce, Spódnica Zielona Kromrasowa Córce
drugiey Katarzynie, Jupka zaś druga y Spódnica Stara które by
z Starszych Zdarło aby o Młodszych niezapominać y co innego za to
sprawić, Agnieszce pierzyna w Bizin y przeszoratto, Oycu mniey-
szą pierzynkę y poduszek dwie mnieyszych. Na te trzy Córki młod-
sze sześć powłaczek aby po dwoie poduszki dochowane były.
Krowa zaś co iest wyżey wyrażona tę aby sprzedać y Jałówkę
kupić aby ią Córce Ewie dochować. Sprzęty zaś domowe jakie
mogą bydź temi według proporcyey podzielić. Męża zaś Mego obo-
wiązuię aby bron Boże Śmierci za duszę moię Według możności
Swoiey dobrze uczynił tudzież y dzieci aby się tym rozporządze-
niem po Śmierci moiey kontentowały Które rozporządzenie dla
lepszey Wagi iako pisać nieumiejąca Swą ręką Własną Znak Krzyża Świę-
tego kładę Działo się w Krasniku d. 20 Marca 1735 Roku
Którzy byli praesentes przy tey dyspozycyey   Ewa Szulcińska
Swemi rękami podpisali się
Wawrzyniec Pilaszkiewicz Woyt kra.   Andrzej Sadowski
Szymon Marszałek Bur. kra.           Pisarz przysięgły
Benedykt Strzałkowski                krasnicki""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 263,
        "obraz": "35_40_0_1_29_263_2069086.jpg",
        "pagina_folio": "fol. 127v",
        "data_rok": "1742",
        "osoby_i_podmioty": "Maryanna Strzałkowska; Benedykt Strzałkowski (mąż, chory); Józef Godowski (sąsiad); Grzegorz Kopa (sąsiad); Maciej Laszkowicz; Anna Laszkowiczowa (żona Macieja)",
        "kategoria": "Sprzedaż niwki",
        "opis_sprawy": "Nowy Rok 1742 (wtorek po pierwszej niedzieli roku): Maryanna Strzałkowska z ciężko chorym, lecz zdrowym na umyśle mężem Benedyktem Strzałkowskim sprzedają niwkę Barankiewiczowską (między miedzami Józefa Godowskiego i Grzegorza Kopy, od rowów do półłanków Suchyńskich) Maciejowi Laszkowiczowi i żonie jego Annie za 80 złp.",
        "kwoty_i_podatki": "80 złp (cena niwki Barankiewiczowskiej)",
        "transkrypcja": """NOVUS ANNUS 1742
Actum Crasnicii Coram Officio Com-
posito Jurato Crasnicensi Feria Tertia
post Dominicam primam huius Anni
1742
Przed tymże Urzędem y Aktami Ninieyszemi przysięgłemi Krasni-
ckiemi personaliter Stanąwszy Sławetna Maryanna Strzałko-
wska prosiła pomienionego Urzędu ażeby raczyli zeyść w dom
Sławetnego Benedykta Strzałkowskiego Męża iey który będąc
Ciężką Chorobą złożony jednak na Umyśle zdrowy nieprzy-
muszony ani żadnym błędem uwiedziony, z pomienioną Mary-
anną Małżonką Swoią Oboie iednostaynemi słowy przy Sławe-
tnych Mężach niżey Wyrażonych zeznali y wyznali. Iż oni
Swą Własną Niwkę kupnym sposobem nabytą nazwaną Barankie-
wiczowską między miedzami z iedney Józefa Godowskiego z dru-
giey Strony Grzegorza Kopy poczynaiącą się od Rowów a kończy
się do Półłanków Suchyńskich ze wszystkiem Prawem y Dziedzi-
ctwem przedali Ucciwemu Maciejowi Laszkowiczowi y Annie
Małżonce iego y ich Sukcessorom Wiecznemi Czasy za Summę
Złotych Polskich Ośmdziesiąt monety y liczby w Koronie
idącey w każdy Złoty rachując po groszy 30 gotowych y
rzetelnie odliczonych pieniędzy z których Odebrania y rze-
telnego odliczenia pomienionych Kupców Swoich y ich Sukcesso-
rów Kwituią y Wolnemi czynią Wiecznemi Czasy, nic Sobie
Prawa ani Dziedzictwa ani Sukcessorom Swoim do pomienioney
Niwki nie zostawuiąc ale na pomienionych Kupców Swoich Mał-
żonków y ich Sukcessorów wlewaią. Podaiąc im w pomienioną
Niwkę realną Urzędową Intromissyą y Spokoyną Possessyą któ-
rey Niwki pomienieni Kupcy Małżonkowie y ich Sukcessorowie
mocni będą jako Swoiey Własney zażywać przedać dać daro-
wać y na swoy pożytek iaki będą chcieli naylepszy y Swoich
Sukcessorów obracać bez żadney przeszkody rożnych Osób""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 264,
        "obraz": "35_40_0_1_29_264_2068983.jpg",
        "pagina_folio": "fol. 128r",
        "data_rok": "1742",
        "osoby_i_podmioty": "Adam Soponiak (burmistrz); Józef Laszkowicz (ławnik); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Szymon Marszałek (deputat); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski); Wojciech Troyczak (brat); Józef Troyczak (brat); Jakub Zysk (nieboszczyk); Agnieszka Zyskowa (nieboszczka); Bractwo Różańca Świętego",
        "kategoria": "Intromisja / Dział spadkowy (kompromis)",
        "opis_sprawy": "Dokończenie intromisji niwki Barankiewiczowskiej dla Macieja Laszkowicza (burmistrz Adam Soponiak, ławnicy Józef Laszkowicz, Jan Morel, Mikołaj Grzymek, deputat Szymon Marszałek, pisarz Andrzej Sadowski, sługa Andrzej Surowiak). Poniżej akt z środy przed Nawróceniem św. Pawła 1742 r.: kompromis i dział spadkowy między braćmi Wojciechem i Józefem Troyczakami (wychowanymi przez nieboszczyka Jakuba Zyska i Agnieszkę): Józef bierze ćwierć siedzianą ze stodołą i spłaca 15 zł, Wojciech bierze ćwierć pustą, 15 zł od brata (razem 30 zł zapisane Bractwu Różańcowego), drzewo zaciosane, chlew przy stodole oraz podział bydła (krowa, 2 cieląt, cielec roczny).",
        "kwoty_i_podatki": "15 zł + 15 zł = 30 zł (legat dla Bractwa Różańcowego)",
        "transkrypcja": """Submittuią się też pomienieni Przedawcy Kupców Swoich od Wsze-
lakiey Impetycyey różnych Osób tak poblizszych iako y Odległych
według Prawa ile tego potrzeba będzie zastępować y Oswobodzać
Na którey Intromissyey byli Sławetni Mężowie Adam Soponiak
Burmistrz Krasnicki Józef Laszkowicz, Jan Morel, Miko-
łay Grzymek Ławnicy, Szymon Marszałek Deputat Naywyż-
szych Sądów Trybunatu Zamoyskiego Andrzej Sadowski Pisarz
Którzy wedtug Prawa Maydeburskiego po trzy kroć Obwoławszy
przez Opatrznego Andrzeia Surowiaka Sługę Mieyskiego pod
Zieloną rozgą Oddali Co iest do Akt Ninieyszych zapisano
Actum Crasnicii Coram Officio Aduocatiali et Sca-
binali Jurato Crasnicensi Feria Quarta ante
Festum Conversionis Sancti Pauli Apostoli Proxi-
ma Anno Domini 1742
Między Ucciwemi Woyciechem y Józefem Troyczakami Bra-
cią rodzonemi będąc zaproszonemi na Kompromiss niżey Wy-
rażeni Mężowie We Wszystkich rzeczach pozostałych po śmierci
Nieboszczyka Jakuba Zyska y Agnieszki Małżonki iego Ciotki
pomienionych Troyczaków, z Małoletnich Lat przy Sobie wy-
chowali y Testamentem na nich zapisali takowe rozporządze-
nie uczynili w ten niżey Opisany sposób. Naprzód Józefowi
Bratu Młodszemu Ćwierć siedziana z Stodołą z teyże ćwier-
ci siedzianey ma dać Józef do Ćwierci pustey Złotych piętna-
ście. Druga Ćwierć pusta Woyciechowi Bratu Starszemu także
ze tey Ćwierci ma dać drugie Złotych piętnaście które to
Złotych Trzydzieści są legowane Testamentem do Bractwa
Różańca Świętego Krasnickiego. Temuż Woyciechowi drzewo
które iest zaciosane y zwiezione, y Chlew nowy przy Stodole. By-
dła zostało się rogatego troie to iest Krowa y Cieląt dwa
ieden siwy większy a drugi Czerwony mnieyszy trzeci Ciele-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 265,
        "obraz": "35_40_0_1_29_265_2069001.jpg",
        "pagina_folio": "fol. 128v",
        "data_rok": "1742",
        "osoby_i_podmioty": "Wojciech Troyczak; Józef Troyczak; Bartoszkowa (właścicielka pola); Szymon Marszałek; Andrzej Sadowski; Mikołaj Biegaj; Bartłomiej Rzadkowski; Paweł Wiatrek; Andrzej Jankowicz; Stanisław Janczyk; Agnieszka Janczykowa (siostra stryjeczna); Maryanna Jankowiczówna (wdowa, synowica); Franciszek Jankowicz (brat Maryanny)",
        "kategoria": "Dział spadkowy / Sprzedaż ogrodu",
        "opis_sprawy": "Dokończenie działu majątkowego braci Wojciecha i Józefa Troyczaków (20 I 1742 r., świadkowie kompromisu: Szymon Marszałek, Andrzej Sadowski, Mikołaj Biegaj, Bartłomiej Rzadkowski, Paweł Wiatrek): podział narzędzi (pług, radło, brony, wóz — koła przednie i poślednie), beczek i kadłubków, pszenicy, grochu, żyta z pola Bartoszkowej oraz poduszek i pierzyny. Poniżej akt z wtorku przed niedzielą Laetare 1742 r.: Andrzej Jankowicz, Stanisław Janczyk z Agnieszką oraz wdowa Maryanna (w imieniu swoim i brata Franciszka Jankowicza młodziana) przystępują do sprzedaży ogrodu.",
        "kwoty_i_podatki": "Brak kwot (podział ruchomości i inwentarza)",
        "transkrypcja": """czek któremu Rok minął tymże bydłem takowe rozporządze-
nie [uczyniono] Józefowi Krowa y Cielek Czerwony, Woyciechowi Cielec Więk-
szy y drugi mały ten co mu rok. Koni para zostało to się niemi
Sami podzielili dobrowolnie. Rolne Statki iako to pług, radło
y Bron dwie y Wóz z tych Statków ma wziąć Józef radło y bronę
iednę Krową lepszą y pół Woza to iest Koła poślednie, Zaś
Woyciechowi pług y brona podleysza y pół Woza to iest Koła
przednie z Dyslem. Naczynia zaś drewniane iako to beczki
y Kadłubki Z tych się im dostało po Osm Sztuk. Jęczmienia
aby Oddał y innego Zboża Woyciech Józefowi, Jęczmienia dwa
dwie Grochu Pszenicę idącą Żyta Jarego kop który co siał na
polu Bartoszkowey Józef, to Żyto aby mu Woyciech oddał. Po-
ścieli zostało Sztuk dwie z tych się ma dostać Woyciechowi pie-
rzyna a Józefowi poduszka. Zimowisko dla bydła iak z po-
czątku w kupie paść tak y do Wiosny aby strawę dawać także
y nawozem aby się spolnie dzielili temu Wóz y drugiemu ma
ma się dostać Datt. d. 20 Januarii 1742 Anno Na tey kom-
planacyey byli Szymon Marszałek Andrzej Sadowski
Mikołay Biegay, Bartłomiey Rzadkowski, Paweł Wiatrek
Actum Crasnicii Coram Officio Composito Jurato Cra-
snicensi Feria Tertia ante Dominicam Laetare
Proxima Anno Domini 1742
Przed tymże Urzędem Oboygym przysięgłym krasnickim y Akta-
mi Ninieyszemi Oblicznie Stanąwszy Sławetny Andrzey Janko-
wicz, U. Stanisław Janczyk y Agnieszka Małżonka iego Sio-
stra Stryjeczna pomienionego Andrzeia Jankowicza, y Wdowa
Maryanna tegoż pomienionego Andrzeia Jankowicza
Synowica. Ciż pomienieni Zdrowi będąc na Ciele y Umyśle
nieprzymuszeni ani żadnym błędem uwiedzeni iaśnie ja-
wnie dobrowolnie, Imieniem Swym y Franciszka Jankowi-
cza Młodziana, brata rodzonego pomienioney Maryanny Ho-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 266,
        "obraz": "35_40_0_1_29_266_2069041.jpg",
        "pagina_folio": "fol. 129r",
        "data_rok": "1742",
        "osoby_i_podmioty": "Andrzej Jankowicz; Stanisław Janczyk; Agnieszka Janczykowa; Maryanna Jankowiczówna; Franciszek Jankowicz; Wojciech Frankiewicz (sąsiad); Kazimierz Barankowicz (sąsiad); Kazimierz Rachoń; Agnieszka Rachoniowa (żona Kazimierza); Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Mikołaj Okun (ławnik); Jan Morel (ławnik); Franciszek Potokowicz [? / Petokowicz] (ławnik); Szymon Marszałek (deputat); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski)",
        "kategoria": "Sprzedaż ogrodu z sadkiem",
        "opis_sprawy": "Dokończenie sprzedaży ogrodu z sadkiem zwanego Kwasowiczowski na przedmieściu Podlesie (między niegdyś Wojciechem Frankiewiczem a Kazimierzem Barankowiczem) przez rodzinę Jankowiczów i Janczyków dla Kazimierza Rachonia i Agnieszki małżonków za 40 zł (intromisja: burmistrzowie Franciszek Kosidło, Adam Soponiak; ławnicy Mikołaj Okun, Jan Morel, Franciszek Potokowicz [?]; deputat Szymon Marszałek; pisarz Andrzej Sadowski; sługa Jędrzej Surowiak).",
        "kwoty_i_podatki": "40 zł (cena ogrodu Kwasowiczowskiego)",
        "transkrypcja": """ney Ryńkowiczówny [?] y na to przedanie zezwalaiącey Zeznali y Wyznali
Iż oni Swoy Ogródek z Sadkiem nazwany Kwasowiczowski na
Przedmieściu Podlesiu leżący między miedzami z iedney Nie-
gdy Woyciecha Frankiewicza z drugiey Strony Kazimierza
Barankowicza, nikomu niezawiedziony ani żadnym długiem
onerowany ze Wszystkiem Państwem y Dziedzictwem tak oni Sa-
mi trzymali, przedali y Wiecznie Rezygnowali Ucciwemu Ka-
zimierzowi Rachoniowi y Agnieszce Małżonce iego y ich Sukcesso-
rom za Summę Złotych Czterdzieści monety y liczby w Koronie
idącey w każdy Złoty rachując po groszy 30 gotowych y odli-
czonych pieniędzy Z których Odebrania pomienieni Przedawcy
przerzeczonych Kupców Swoich y ich Sukcessorów zgodnie
iednostaynemi głosy Kwituią y Wolnemi czynią Wiecznemi Cza-
sy nic Sobie Prawa ani Własności nie zostawuiąc ale na pomie-
nionych Kupców y ich Sukcessorów wlewaiąc, podaiąc im ten Ogró-
dek z Sadkiem przez Urząd w realną Intromissyą y spokoyną
Possessyą Którego Ogródka z Sadkami pomienieni Kupcy Małżon-
kowie y ich Sukcessorowie mocni będą jako Swego Własnego Za-
żywać przedać dać darować y na Swoy pożytek iaki będą chcie-
li naylepszy y Swoich Sukcessorów Obracać bez żadney prze-
szkody różnych Osób Submittuią się też pomienieni Przedawcy
Kupców Swoich od Wszelakiey Impetycyey różnych Osób tak po-
blizszych iako y Odległych według Prawa ile tego potrzeba bę-
dzie bronić y Oswobodzać. Na którey Intromissyey byli Sławe-
tni Mężowie Franciszek Kosidło, Adam Soponiak, Mi-
kołay Okun, Jan Morel, Franciszek Potokowicz [? / Petokowicz] Ławnicy Szymon
Marszałek Deputat, Andrzej Sadowski Pisarz, którzy Według
Prawa Maydeburskiego po trzy kroć Obwoławszy przez Opa-
trznego Jędrzeia Surowiaka Sługę Mieyskiego pod Zieloną
rozgą Oddali Co iest do Akt Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 267,
        "obraz": "35_40_0_1_29_267_2068973.jpg",
        "pagina_folio": "fol. 129v",
        "data_rok": "1742 / 1733 / 1734",
        "osoby_i_podmioty": "Szymon Marszałek; Małgorzata Marszałkowa (żona Szymona); Ożyja Moskowicz (starozakonny); Rochla Ryzykówna [?] (żona Ożyi); Samuel Wierzbowski (ekonom generalny)",
        "kategoria": "Oblata skryptu dłużnego (1733–1734)",
        "opis_sprawy": "Akt z czwartku przed niedzielą Exaudi 1742 r.: oblata karty długu z 1733 r. (po Nawróceniu św. Pawła), na której Szymon Marszałek z żoną Małgorzatą przyznali Ożyi Moskowiczowi i Rochli dług 48 zł plus 22 zł (łącznie 70 zł) z zastawem połowy niwki Buczyńskiej. Poniżej kopia skryptu ekonoma Samuela Wierzbowskiego z 19 V 1734 r., dozwalającego Ożyi poszukać nabywcy na zastawioną niwkę z powodu niespłacania prowizji przez Marszałka.",
        "kwoty_i_podatki": "48 zł + 22 zł = 70 zł (dług Szymona Marszałka)",
        "transkrypcja": """Actum Crasnicii Coram Officio Aduocatiali
et Scabinali Jurato Crasnicensi Feria Quinta
ante Dominicam Exaudi Proxima Anno Do-
mini 1742
Kopia Karty przy Urzędzie teyżym daney sub Actu Feria
Tertia post Festum Conversionis Sancti Pauli Apostoli Proxima
1733 Anno
Przed tymże Urzędem Oboygym przysięgłym krasnickim przyznał
Sławetny Szymon Marszałek Niewiernemu Ożyi Moskowiczowi y
Rochli Ryzykowney [?] Małżonkom długu co winien Złotych Czter-
dzieści Osm tymże pomienionym Małżonkom, w którym długu
puszcza przybrawszy od tych pomienionych Ożyi Moskowicza y
Rochli Ryzykowney Małżonków Złotych Dwadzieścia y Dwa
co czyni Złotych Siedmdziesiąt. W tymże długu Niwki połowę
maią trzymać lub komu innemu puścić nazwaney Buczyń-
ska do tąd póki Summa zwysz specyfikowana Oddana będzie
To zaś Sobie Obwarowali Sławetny Szymon Marszałek z Małgorza-
tą Małżonką swoią gdyby Ożyia Moskowicz miał tey Niwki
połowę puszczać komu innemu tylko z prowizyey od tych pieniędzy
Więc oni deklaruią co Rocznie przed Czasem prowizyą płacić od
Wyżey Wyrażoney Summy a niwkę ręko Swoie trzymać Chybaby się
takowy trafił żeby Summę odliczył Wyżey Wyrażoną to na ten Czas
supersedować musiemy. Na co Urzędną Kartę daiemy y dla lepszej
Wagi tey Karcie dawno Urząd Zwykłą Mieyską Pieczęcią twier-
dzą przy podpisie Swemi rękami Własnemi Szymon Marszałek
Ja zaś jako pisać nieumiejąca kładę Znak Krzyża Świętego
Małgorzata Marszałkowa +
Kopia Skryptu Sub Eodem Actu
Ponieważ Sławetny Szymon Marszałek zaciągnąwszy długu u
Ożyi Wyżey wyrażonego, do tąd nie oddaje ani prowizyey płaci""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 268,
        "obraz": "35_40_0_1_29_268_2068962.jpg",
        "pagina_folio": "fol. 130r",
        "data_rok": "1734 / 1741 / 1742",
        "osoby_i_podmioty": "Samuel Wierzbowski; Ożyja Moskowicz; Szymon Marszałek; Wojciechowa Rawczyna (wdowa); Sara Ickowa Ożyjowiczowa; Tomaszowa Kępina",
        "kategoria": "Oblata kwitów i cesji długu",
        "opis_sprawy": "Dokończenie skryptu Samuela Wierzbowskiego (19 V 1734) oraz oblata kwitu na 40 zł (30 zł kapitału + 10 zł prowizji) zapłaconych za Szymona Marszałka przez wdowę Wojciechową Rawczynę dnia 16 V 1741 r. Sarze Ickowej Ożyjowiczowej. Na obu kartach dług wyniósł łącznie 110 zł, z czego Ożyja Moskowicz i Sara Ickowa Ożyjowiczowa kwitują Wojciechową Rawczynę oraz obecną żonę Tomaszową Kępiną i cedują jej prawo do niwki Buczyńskiej (podpis na oryginale po hebrajsku).",
        "kwoty_i_podatki": "30 zł + 10 zł = 40 zł; łącznie na obu kartach 110 zł",
        "transkrypcja": """a Ożyia też sposobności nie ma gruntów tych zasiewać. Więc po-
zwalam Ożyi aby Sobie takiego Człeka z Mieszczan lub z Przed-
mieszczan wynalazł żeby mu Summę na tey Karcie Wyrażoną od-
dał a grunt w swoy odebrał dzierżawę y poty trzymał spokojnie
póko mu dziedzic teyże Summy nie odda. Ożyia zaś od kogo
odbierać będzie pieniądze Cessyą Prawa tego w Księgach Miey-
skich za Osobą płacącą Summę uczynić powinien Datt. d. 19
Maii 1734to Samuel Wierzbowski
Sub Eodem Actu
Item Kopia Kwitu na Złotych Czterdzieści
Niżey na podpisie Wyrażona znaię tym Skryptem moim iż ia ma-
iąc dług pieniędzmi danemi gotowemi u Sławetnego Symona Mar-
szałka Złotych Trzydzieści od którey Summy urosło prowizyey
Złotych Dziesięć które pieniądze oraz y z prowizyą za pomienio-
nego Symona Marszałka oddała Ucciwa na ten czas Wdową
będąc Woyciechowa Rawczyna do rąk moich Złotych Czterdzie-
ści z których Odebrania kwituię y nie mam iuż żadney pre-
tensyey w tym długu wyżey wyrażonym iako do Symona Marszał-
ka tudzież y do pomienioney Woyciechowey Rawczyney na co się
podpisuię Działo się iak ten kwit datatu lubo w Dawniey-
szych Rokach uspokojona iestem Roku 1741 Dnia 16 Maia
Sara Ickowa Ożyjowiczowa. Na tych Dwoch Kartach Wy-
żey Wyrażonych pokazało się długu Wszystkiego Wypłaconego
za pomienionego Symona Marszałka Złotych Sto dziesięć
z którey Summy Odebrania y rzetelnego odliczenia pomienio-
ni Ożyia Moskowicz y Sara Ickowa Ożyjowiczowa kwi-
towali pomienioną przeszłą Woyciechową Rawczyną a Terazniey-
szego Małżeństwa Tomaszową Kępiną. Na co dla lepszej Wia-
ry Swemi rękami na Oryginałach po Hebraysku podpisali się
y teyże pomienioney Tomaszowey Kępiney pomieniony Ożyia Mosko-
wicz Oddał Cessyą Prawa Swego do rąk Iey na Niwkę Buczyńską
Co iest do Akt Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 269,
        "obraz": "35_40_0_1_29_269_2069040.jpg",
        "pagina_folio": "fol. 130v",
        "data_rok": "1742",
        "osoby_i_podmioty": "Leyzor Dawidowicz; Dawid Leyzorowicz (syn); Zelman Leyzorowicz (syn); Nausel Leyzorowicz (sąsiad); Wojciech Cząstkowicz (sąsiad); Jan Zdyb (sąsiad); Walenty Rogulski (sąsiad); Pinkwas Szmulowicz; Dobra z Boruchów (żona Pinkwasa)",
        "kategoria": "Sprzedaż domu, łąki i miejsca w bóżnicy",
        "opis_sprawy": "Akt z piątku przed niedzielą Jubilate 1742 r.: Leyzor Dawidowicz z synami Dawidem i Zelmanem Leyzorowiczami sprzedają zaczęty budować dom z placem, dwoma zawalonymi sklepami, kramniczką od podcienia, izdebką i komórecką (między Nauselem Leyzorowiczem a drogą z Rynku w zatyłki), nadto łąkę Rymarzowską pod Starymi Mogiłkami Żydowskimi z ogródkiem (pod sadkiem Wojciecha Cząstkowicza, między łąką Jana Zdyba a ogródkiem Walentego Rogulskiego) oraz czwarte miejsce w bóżnicy męskiej po prawej stronie od ołtarza — Pinkwasowi Szmulowiczowi i Dobrej z Boruchów małżonkom za 1600 złp.",
        "kwoty_i_podatki": "1600 złp (cena domu, łąki Rymarzowskiej i miejsca w bóżnicy)",
        "transkrypcja": """Actum Crasnicii Coram Officio Compo-
sito Jurato Crasnicensi Feria Sexta
ante Dominicam Jubilate Proxima
Anno Domini 1742do
Przed tymże Urzędem Oboygym przysięgłym krasnickim per-
sonaliter Stanąwszy Starozakonni Leyzor Dawidowicz z
Dawidem y Zelmanem Leyzorowiczami Synami Swemi y ze
Wszystkiemi Sukcessorami Swemi na tę przedaż zezwalaiącemi
Obywatele krasniccy Zdrowi będąc na Ciele nieprzymuszeni
ani żadnym błędem zawiedzeni iaśnie jawnie dobrowolnie sło-
wy Wyraźliwemi zeznali y Wyznali. Iż Oni Swóy Własny Dom
zaczęty budować z Placem na którym iest dwa Sklepy z
nich ieden większy sklepienie y szyja zawalona, a drugi
w tymże Sklepie zawalonym mnieyszy, z Kramniczką od pod-
cienia z Izdebką z komórecką y ze wszystkiemi pobudynkami
tenże Plac poczynaiący się y kończący tak z przodu iako
y z tyłu zarowno z innemi Placami. Z iedney Domu Nie-
wiernego Nausela Leyzorowicza, z drugiey zaś Strony dro-
gi pospolitey z Rynku w zatyłki idącey. Przy tymże Domo-
stwie Łąkę nazwaną quondam Rymarzowską pod Staremi Mo-
giłkami Żydowskiemi z Kawałkiem Ogródka nad tęż Łąkę
który idzie klinem pod Sadkiem Woyciecha Cząstkowicza
taż Łąka poczyna się od Łąki Jana Zdyba a kończy się
po Ogródek Walentego Rogulskiego. Także y mieysce
w Boznicy Męskiey czwarte od Ołtarza po prawey Stronie
wszedłszy do Boznice. Ze Wszystkiem Prawem y Dziedzi-
ctwem tak jako Oni trzymali Starozakonnemu Pinkwasowi
Szmulowiczowi y Dobrey de gente Boruchównie Małżonce iego
y ich Sukcessorom, przedali, dali darowali y Wiecznemi Czasy
rezygnowali za Summę Złotych Polskich Tysiąc Sześć Set""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 270,
        "obraz": "35_40_0_1_29_270_2069019.jpg",
        "pagina_folio": "fol. 131r",
        "data_rok": "1742",
        "osoby_i_podmioty": "Pinkwas Szmulowicz; Dobra z Boruchów; Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Jędrzej Surowiak (sługa miejski); Tomasz Tyrawski (przedmieszczanin)",
        "kategoria": "Intromisja / Rezygnacja ćwierci roli",
        "opis_sprawy": "Dokończenie intromisji domu, łąki i miejsca w bóżnicy za 1600 złp dla Pinkwasa Szmulowicza i Dobrej z Boruchów (burmistrzowie Franciszek Kosidło, Adam Soponiak; ławnicy Jan Morel, Józef Laszkowicz; pisarz Andrzej Sadowski; sługa Jędrzej Surowiak). Poniżej akt z środy po św. Marcinie Biskupie 1742 r.: przedmieszczanin kraśnicki Tomasz Tyrawski zeznaje sprzedaż swojej ojczystej ćwierci roli.",
        "kwoty_i_podatki": "Brak kwot na tej karcie (intromisja za 1600 złp z fol. 130v)",
        "transkrypcja": """monety y liczby w Koronie idącey w każdy Złoty rachując po groszy 30
gotowych odliczonych y przez się Odebranych pieniędzy z których
Odebrania y rzetelnego odliczenia pomienieni Przedawcy przerzeczo-
nych Kupców Swoich y ich Sukcessorów zgodnie iednostaynemi
słowy Kwituią y Wolnemi Czynią Wiecznemi Czasy. Nic Sobie
Prawa ani Własności ani Sukcessorom Swoim do Placu, Domostwa,
Łąki z Ogródkiem y Mieysca w Męskiey Boznicy nie zostawuiąc
ale na pomienionych Kupców Swoich y ich Sukcessorów wlewaiąc
Podaiąc w realną przez Urząd Intromissyą y Spokoyną Possessyą
którego Placu, Domostwa, Łąki z Ogródkiem y Mieysca w Bo-
znicy pomienieni Kupcy y ich Sukcessorowie mocni będą jako Swego
Własnego Zażywać, przedać dać darować, y na swoy pożytek iaki
będą chcieli naylepszy y Swoich Sukcessorów Obracać bez żadney
przeszkody różnych Osób. Submittuią się też pomienieni Przeda-
wcy Kupców Swoich od Wszelakiey Impetycyey różnych Osób tak
poblizszych iako y Odległych Według Prawa ile tego potrzeba
będzie bronić y Oswobodzać. Na którey Intromissyey byli Sławe-
tni Mężowie Franciszek Kosidło, Adam Soponiak, Burmistrze
Krasniccy Jan Morel, Józef Laszkowicz Ławnicy, Andrzej Sa-
dowski Pisarz którzy według Prawa Maydeburskiego po trzy
kroć obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę
Mieyskiego pod Zieloną rozgą oddali. Co iest do Akt Niniey-
szych Zapisano
Actum Crasnicii Coram Officio Composito Jurato Cra-
snicensi Feria Quarta post Festum Sancti Marti-
ni Episcopi Proxima Anno Domini 1742do
Przed tymże Urzędem etc Oblicznie Stanąwszy Sławetny Tomasz
Tyrawski Przedmieszczanin Krasnicki Zdrowy na Ciele y Umy-
śle nieprzymuszony ani żadnym błędem uwiedziony iaśnie ja-
wnie dobrowolnie zeznał. Iż Ćwierć Roli Swoiey Własney Ojczy-
stey nikomu niezawiedzioney ani żadnym długiem onerowaney""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 271,
        "obraz": "35_40_0_1_29_271_2068994.jpg",
        "pagina_folio": "fol. 131v",
        "data_rok": "1742",
        "osoby_i_podmioty": "Tomasz Tyrawski; Frotkowski [? / Frokotowski] (sąsiad); Maciej Laszkowicz (przedmieszczanin); Katarzyna Laszkowiczowa (żona Macieja); Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Franciszek Potokowicz [?] (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski)",
        "kategoria": "Sprzedaż ćwierci roli",
        "opis_sprawy": "Dokończenie sprzedaży ćwierci roli na Zarzeczu (między ćwiercią Tyrawskiego a ćwiercią zwaną Frotkowską [?], od Błonia do granic Popkowskich) przez Tomasza Tyrawskiego dla Macieja Laszkowicza i Katarzyny małżonków za 32 złp (intromisja: burmistrzowie Franciszek Kosidło, Adam Soponiak; ławnicy Jan Morel, Józef Laszkowicz, Franciszek Potokowicz [?]; pisarz Andrzej Sadowski; sługa Andrzej Surowiak). Poniżej nagłówek aktu z poniedziałku po I niedzieli Adwentu 1742 r.",
        "kwoty_i_podatki": "32 złp (cena ćwierci roli na Zarzeczu)",
        "transkrypcja": """na Przedmieściu Krasnickim nazwanym Zarzeczu między Mie-
dzami z iedney Strony Ćwierci Tyrawskiego z drugiey Ćwierci na-
zwaney Frotkowskiey [? / Frokotowskiey] leżącą poczynaiąc się od Błonia a
kończąc się do Granic Popkowskich ze Wszystkiem Prawem Pań-
stwem y Dziedzictwem przedał dał darował y Wiecznemi Cza-
sy rezygnował Ucciwemu Maciejowi Laszkowiczowi Przedmie-
szczaninowi Krasnickiemu y Katarzynie Małżonce iego y ich Suk-
cessorom za Summę Złotych Polskich Trzydzieści Dwa Mone-
ty y liczby w Koronie idącey w każdy Złoty rachując po groszy
N° 30 gotowych y Skutecznie odliczonych y odebranych pieniędzy
Z których Odebrania pomienionego Kupca y iego Sukcessorów
Kwituie y Wolnym czyni nic Sobie Prawa ani Dziedzictwa
nie zostawuiąc ale na pomienionego Kupca y iego Sukcessorów wle-
wa. Dopuszczając mu ex nunc w pomienioną Ćwierć Roli re-
alney Urzędowey Intromissyey y spokoyney possessyey którey
Ćwierci Roli iako Swoiey własney mocen będzie tenże Kupiec
Zażywać przedać dać darować y na Swoy pożytek iaki bę-
dzie chciał obracać bez żadney przeszkody różnych osób.
Submittuie się też pomieniony Przedawca pomienionego Kupca
Swoiego od Wszelakiey Impetycyey różnych Osób ile tego potrzeba
będzie Według Prawa Zastępować y Oswobodzać. Na którey In-
tromissyey byli Sławetni Mężowie Franciszek Kosidło Adam
Soponiak Burmistrzowie Krasniccy Jan Morel, Józef Laszko-
wicz, Franciszek Potokowicz [?] Ławnicy Andrzej Sadowski
Pisarz którzy według Prawa Maydeburskiego po trzy kroć
obwoławszy przez Opatrznego Andrzeia Surowiaka Sługę
Mieyskiego pod Zieloną rozgą oddali Co iest do Akt Niniey-
szych Zapisano
Actum Crasnicii Coram Officio Aduoca-
tiali et Scabinali Jurato Crasnicensi Fe-
ria Secunda post Dominicam Primam
Adventus Proxima Anno Dni 1742""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 272,
        "obraz": "35_40_0_1_29_272_2068966.jpg",
        "pagina_folio": "fol. 132r",
        "data_rok": "1742–1743",
        "osoby_i_podmioty": "Józef Troyczak; Jakub Zysk (nieboszczyk, swak); Bractwo Różańca Świętego; Mikołaj Grzymek (podskarbi bracki); Maciej Truga (wicepodskarbi); Mikołaj Biegaj (opiekun); Zofia Deykowa (wdowa); Bartłomiej Deyk (nieboszczyk); Marcin Rymarczyk (zięć); Antoni Jajczyk (kompromisarz); Stanisław Kilianek (kompromisarz); Kazimierz Łyssak (kompromisarz); Paweł Wiatrek",
        "kategoria": "Kwitacja bracka / Kompromis spadkowy",
        "opis_sprawy": "Akt z XII 1742 r.: Józef Troyczak, realizując testament swaka swego Jakuba Zyska, wypłaca 30 zł Bractwu Różańca Świętego (kwitują: podskarbi Mikołaj Grzymek, wicepodskarbi Maciej Truga + oraz opiekun Mikołaj Biegaj +). Poniżej akt z wigilii Nawiedzenia NMP 1743 r.: wdowa Zofia Deykowa (po Bartłomieju Deyku), w obecności zięcia Marcina Rymarczyka, zeznaje zawarcie kompromisu przed Antonim Jajczykiem, Mikołajem Biegajem, Stanisławem Kiliankiem i Kazimierzem Łyssakiem z Pawłem Wiatrkiem.",
        "kwoty_i_podatki": "30 zł (spłata legatu Jakuba Zyska dla Bractwa Różańcowego)",
        "transkrypcja": """Przed tymże Urzędem Wóytowskim y Ławniczym przysięgłym kra-
snickim Osobiście stanąwszy Ucciwy Józef Troyczak Według
Dyspozycyey Testamentu niegdy Zmarłego Jakuba Zyska dosta-
ła się Kwatera pola także y na Córkę którą tenże Jakub Zy-
sko Testamentem nakazał ażeby była przedana y te pieniądze
które będą Odebrane ażeby były Oddane do Bractwa Ró-
żańca Świętego krasnickiego w którym Testamencie Obligo-
wał ażeby z rąk tychże Troyczaków niewychodziło.
Więc Tenże pomieniony Józef Troyczak Zostawszy iuż
Possessorem teyże Ćwierci, czyniąc zadosyć Obligacyey po-
mienionego Jakuba Zyska Swaka Swoiego, Oddaie Urzę-
dnie Sławetnym niżey Wyrażonym do rąk ich Złotych
Trzydzieści z których Odebrania ciż niżey wyraże-
ni Kwituią y rękami podpisuią się przy którey Kwita-
cyey będąc praesens iako opiekun Sławetny Mikołay Bie-
gay iako pisać nieumiejący Znak Krzyża Świętego
położył   Mikołay Grzymek Podskarbi Bractwa R. S. K.
          Maciey Truga Vice Podskarbi krzyż kładę +
          Mikołay Biegay +
Actum Crasnicii Coram Officio Aduocatiali et Scabinali
Jurato Crasnicensi Vigilia Visitationis Gloriosissimae
Virginis Mariae Proxima Anno Dni 1743
Przed tymże Urzędem Osobiście Stanąwszy Ucciwa Zofia De-
ykowa niegdy zmarłego Bartłomieia Deyka Małżonka Zdro-
wa będąc na Ciele y Umyśle nieprzymuszona ani żadnym
błędem uwiedziona, iaśnie jawnie dobrowolnie zeznała y
wyznała z przytomnością Ucciwego Marcina Rymarczyka Zię-
cia swego. Iż się iey Stało zadosyć według kompromisu
na który Kompromiss zasiadali Ucciwi Antoni Jayczyk, Mi-
kołay Biegay, Stanisław Kilianek, y Kazimierz Łyssak
którym Kompromissem nakazali Ucciwemu Pawłowi Wiatrkowi""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 273,
        "obraz": "35_40_0_1_29_273_2069023.jpg",
        "pagina_folio": "fol. 132v",
        "data_rok": "1743–1744",
        "osoby_i_podmioty": "Zofia Deykowa; Bartłomiej Deyk (nieboszczyk); Bartosz Deyk; Paweł Wiatrek; Katarzyna Wiatrkowa (żona Pawła, potem wdowa); Paweł Tokarz (sąsiad)",
        "kategoria": "Kwitacja i rezygnacja kwatery (Zarzecze)",
        "opis_sprawy": "Dokończenie rozliczenia Zofii Deykowej (1743): spłata 4 zł dla Deykowej i dzieci, 5 zł dla Bartosza Deyka (łącznie 23 zł z 25 zł); z pozostałych pieniędzy Deykowa rezygnuje kwaterę pola zwaną Biernatowska na przedmieściu Zarzeczu (między kwaterą Biernatowską a Pawłem Tokarzem) na rzecz wdowy Katarzyny Wiatrkowej (podpis krzyżykiem Zofii Deykowej). Poniżej nagłówek aktu z soboty po Oczyszczeniu NMP 1744 r.",
        "kwoty_i_podatki": "4 zł + 5 zł; razem 23 zł z 25 zł (rozliczenie kwatery Biernatowskiej)",
        "transkrypcja": """y Katarzynie Małżonce iego aby dali na Mszę Świętą za Duszę Zmar-
łego Deykowey y Charaszmaków [?] Złotych Cztery, Dzieciom zaś De-
ykowym Złotych Dwanaście, Matce zaś tychże dzieci Złotych
pięć, od tegoż pomienionego Pawła Wiatrka. Jukowczyk Bartosz
Deyk wziął Złotych pięć których to wszystkich
pieniędzy Złotych Dwadzieścia trzy, krom tych pięciu Złotych
które był wziął Nieboszczyk Bartłomiey Deyk Złotych Dwadzieścia
Złoty y trzech pomieniona Zofia Deykowa dała na Mszę S. za
tych dwu y na Kościół Złoty ieden. Te zaś wyżey wyrażone pie-
niądze są wzięte za kwaterę pola nazwaną Biernatowską na Przed-
mieściu Zarzeczu między Miedzami z iedney Biernatowskiey kwatery
z drugiey Pawła Tokarza leżącą. Z których pieniędzy Odebrania
pomieniona Zofia Deykowa z swemi Sukcessorami, pomienioną
Katarzynę Wiatrkową Wdowę y ich Sukcessorów Czasy Wieczne-
mi Kwituie y Kwaterę pola pomienioną Biernatowską pomienioney
Katarzynie Wiatrkowey Wdowie y iey Sukcessorom przedaie daie
daruje y Wiecznemi Czasy rezygnuje, nic Sobie Prawa ani
Własności do pomienioney Kwatery ani Sukcessorom Swoim nie-
zostawuiąc, ale na pomienioną Katarzynę Wiatrkową y iey Suk-
cessorów wlewaiąc, Którey Kwatery mocna będzie zażywać prze-
dać dać darować y na swoy pożytek y Swoich Sukcessorów
naylepszy Obracać bez żadney przeszkody rożnych Osób tak
poblizszych iako y Odległych. Przy którey Kwitacyey y rezygna-
cyey iako pisać nieumiejąca swą ręką Własną Znak Krzyża Świę-
tego położyła Zofia Deykowa +
Actum Crasnicii Coram Officio Composito
Jurato Crasnicensi Die Sabbathi post Festum
Purificationis Beatissimae Mariae Virginis
Proxima Anno Domini 1744""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 274,
        "obraz": "35_40_0_1_29_274_2068949.jpg",
        "pagina_folio": "fol. 133r",
        "data_rok": "1744 / 1743",
        "osoby_i_podmioty": "Tomasz Zamoyski (ordynat zamoyski, starosta płoskirowski); Herszko Ożyjowicz (obywatel kraśnicki); ks. Józef Pałkowski (kanonik lateraneński, kaznodzieja); ks. Tomasz Banaszowski (kanonik lateraneński, proboszcz konwentu kraśnickiego)",
        "kategoria": "Dekret komisarski (śledztwo o profanację)",
        "opis_sprawy": "Kopia dekretu komisarskiego z 3 lutego 1744 r.: komisarze delegowani przez ordynata Tomasza Zamoyskiego zjechali do Kraśnika dla zbadania sprawy oderwania Figury Krucyfiksa ze ściany Szpitalnej przy kościółku Świętego Ducha (pod Bramą Kraśnicką przy wjeździe od Zamościa) przez Żyda Herszka Ożyjowicza w IV niedzielę Adwentu 22 XII 1743 r. w samo południe. Oskarżycielem był ks. Józef Pałkowski z ramienia proboszcza ks. Tomasza Banaszowskiego; przytoczono wizję urzędową z poniedziałku po IV niedzieli Adwentu 1743 r. oraz zeznania świadków katolików i Żydów.",
        "kwoty_i_podatki": "Brak kwot (śledztwo w sprawie oderwania Krucyfiksa)",
        "transkrypcja": """Kopia Dekretu
Niżey Wyrażeni z Woli Jasnie Wielmożnego IMCi Pana
Tomasza na Zamościu Ordynata Zamoyskiego Staro-
sty Płoskirowskiego Woysk J. K. Mci y Rzeczy Pospo-
litey Pułkownika dla uznania niżey opisaney Akcyey
przez Niewiernego Herszka Ożyjowicza Obywatela Kra-
snickiego w Dzień Niedzieli Czwartey Adwentowey
w Roku przeszłym 1743 to iest Dnia 22 Grudnia
uczynioney Deputowani Kommissarze ziechawszy do
Miasta Dnia Trzeciego Lutego w Roku teraznieyszym
pilną chcąc uczynić indagacyą o oderwanie Figury Cru-
cifixa z Sciany Szpitalney przy Kościółku Świętego
Ducha w Samo południe pod Bramą Krasnicką z przy-
iazdu od Zamościa leżącey; nayprzód informowani
byliśmy od IMCi Xięża Józefa Pałkowskiego Kanoni-
ka Lateraneńskiego Kaznodzieie ex brachio IMCi
Xięża Tomasza Banaszowskiego Kanonika La-
teraneńskiego Proboszcza Konwentu Krasnickiego do
tego odprawienia Aktu do nas Zesłanego iż w tey
okkurrencyey tak wizya przez Urząd Mieyski w Ponie-
działek po Czwartey Niedzieli Adwentowey w Ro-
ku przeszłym 1743 iako też y Inkwizycye pod
tymże Aktem na Instancyą IMCi Xięża Pałko-
wskiego wyżey wyrażonego z ludzi tak Katolików
iako też y Żydów iest wywiedziona, z którey Inkwizy-
cyey iawnie y oczywiscie pokazało się iż ten Żyd Her-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 275,
        "obraz": "35_40_0_1_29_275_2069062.jpg",
        "pagina_folio": "fol. 133v",
        "data_rok": "1744",
        "osoby_i_podmioty": "Herszko Ożyjowicz; Jan Bernard Engiel (lekarz z Wiednia); ks. Tomasz Banaszowski (proboszcz kraśnicki); Ożyja Moskowicz (ojciec Herszka)",
        "kategoria": "Dekret komisarski (ekspertyza lekarska)",
        "opis_sprawy": "Dokończenie dekretu komisarskiego z 3 II 1744 r.: sześciu świadków katolickich zeznało, że Herszko Ożyjowicz od blisko roku jest niespełna rozumu i czasami szalony (podczas czynu wszedł do pustej piwnicy i siedział tam do nocy). Wezwano przybyłego z Wiednia lekarza Jana Bernarda Engiela (leczącego w Kraśniku proboszcza ks. Tomasza Banaszowskiego), którego ojciec Herszka Ożyja prosił o kurację syna; Engiel przy radnych orzekł nudności w żołądku, zepsucie zsiadłej krwi i złe humory idące do głowy mieszające mu zmysły, grożące stałym szaleństwem — sąd uznaje brak złego zamiaru (dokończenie w Partii 12).",
        "kwoty_i_podatki": "Brak kwot (ekspertyza medyczna Jana Bernarda Engiela z Wiednia)",
        "transkrypcja": """szko Ożyjowicz iuż blisko Roku, iako nie iest dosko-
nałego rozumu głupieie y czasami iest szalonym, na
co Sześciu Świadków Katolików zgodzili się et con-
formiter na ten punkt zeznali. Po tym dowiedziaw-
szy się iż neiaki Pan Jan Bernard Engiel z Wiednia
na Medycynie znający się po różnych Mieyscach peregry-
nujący tu w Mieście Krasniku maiący in Cura słabe Zdro-
wie IMCi Xięża Proboszcza Krasnickiego znayduie
się którego też Niewierny Ożyia Ociec Niewiernego Her-
szka Ożyiowicza Obligował aby go wziął w kuracyą
Zaprosiwszy go do siebie dostatecznie od niego informo-
wani iesteśmy przy ludziach Radnych Krasnickich
iż ten Żyd miewa nudności w Żołądku Wielkie z Ze-
psowania zsiadłey krwi y złey racy [?] humory do gło-
wy idące mieszaią mu zmysły czasami, ale ieżeli się
nie będzie kurował do ustawicznego przyidzie Szaleń-
stwa. Zaczem my uważając ten iego defekt przy tym
uczynki Szalonym ludziom przyzwoite iako to iż
On wszedł był do pustey piwnicy y tam od południa
do nocy siedział że go ledwo znaleźli jako w In-
kwizycyach iest Opisano tudzież podczas uczynio-
ney tey Akcyey Szalenstwo iego stosuiąc się do Oboy-
ga prawa tak Duchownego iako też y Świeckiego
iż On w Szaleństwie nie ze złości, nie z Kontemptu
nie z Swoiey Wolney Woli ale bardziey maiąc na
tén Czas pomieszane zmysły y nie wiedząc co się""",
        "link_swa": SWA_LINK
    },
]

records.extend(part11_records)
assert len(records) == 275, f"Błąd: łączna liczba rekordów wynosi {len(records)}, oczekiwano 275"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part11.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordow do main_data_j29_part11.json")
