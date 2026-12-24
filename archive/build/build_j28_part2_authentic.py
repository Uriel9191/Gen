#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part2.json (skany #1-#50 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part1.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

assert len(part1) == 25

part2_records = [
    {
        "nr_skanu": 26,
        "pagina": "fol. 12v",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Szafarz Żuryński] / [Felix / Szafarz Felix]",
        "kategoria": "Rachunki przedelekcyjne",
        "opis_sprawy": "Dokończenie prologu elekcji z 24 III 1711 r. oraz pierwsza część rachunku przedelekcyjnego (Percepta) za lata 1709–1710: 12 pozycji składek (w tym składki na prowiant Moskalom 1500 zł i 1000 zł oraz pogłówne lubelskie 561 zł 1 gr). Summa Percepty: 6990 zł 15 gr.",
        "kwoty_i_podatki": "4 zł; 300 zł; 800 zł; 40 zł; 76 zł 14 gr; 600 zł; 1500 zł; 1000 zł; 300 zł; 200 zł; 1000 zł; 600 zł; 561 zł 1 gr (Chrześcianie 421 zł 1 gr + Żydzi 140 zł); Summa Percepty: 6990 zł 15 gr",
        "transkrypcja": """Bogu y Dziedzicnemu Panu a osobliwie Rzeczy:
skuri zawsze iustitiam sanctam exigentibus podo-
bało się, ieżeli zaś przyidzie do Elekcyey zaczynając
od Rachunków które się wprzód expedować maią
tak z Retent przeszłych iako y teraźnieyszych Pro-
wentów y Składek którekolwiek znaydować się mo-
gą tak u Chrześcianskiey iako y Żydowskiey Nacyey Sza-
farzów.

{ Calculacya Rachunku Przedelekcyjna }
{ PERCEPTA }

1mo. Ex Anno q[ua] supra z Retent przeszłey Elekcyey
     Rachunków odebrał Szafarz Żuryński ................. zł 4
2do. d. 5 Junij 1709 Ao: Składka na ...................... zł 300
3tio. d. 23 Julij Eod[em] Ao: Składka na ................. zł 800
4to. Od Szafarzów wiście ................................. zł 40
5to. Pożyczanych u Felixa y Żuryńskiego ................. zł 76 gr 14
6to. d. 15 8bris 1709 Uchwała Składki ................... zł 600
7mo. Na Prowiant Moskalom wespół z
     Nacyą Żydowską Składka na .......................... zł 1500
8uo. Item Uchwalono drugi raz tęż na
     Prowiant Moskwie z Żydami Składka .................. zł 1000
9no. d. Ult[im]a Jan: 1710 Ao: Składka na ................. zł 300
10mo. d. 9 Aprili Eod[em] Ao: Składka na ................. zł 200
     Item Uchwalono Składkę z którą starsi bracia
     Moskwie wydana ..................................... zł 1000
11mo. d. 25 9bris 1710 Składka na ........................ zł 600
12. Uchwała Pogłównego i Wódki Lubel-
    skiey należy tego wespół z Żyda-
    mi { Chrześcianie na zł 421. 1
       { Żydzi ....... zł 140  } na ...................... zł 561 gr 1

Było ieszcze Składek n. 3 iedna na zł 300 druga na zł 400
trzecia na zł 600 tych Rachunek dostaie się w powszech-
nym Regestrze tu zaś żadney nie [ma?]

Summa Percepty czyni ................................... zł 6990 gr 15""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 27,
        "pagina": "fol. 13r",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Stolnik Buski / Marszałek Domu Pańskiego] / [JMP Miączyński? / Sieniawski?] / [Szafarz Żuryński]",
        "kategoria": "Rachunki przedelekcyjne / Expensa",
        "opis_sprawy": "Podział Percepty (6990 zł 15 gr) po połowie między Chrześcijan i Żydów (po 3495 zł 7,5 gr) według listu Stolnika Buskiego z 21 I 1710 r. Dwukolumnowe zestawienie Expensy (Chrześcianie 3490 zł 12 gr 2 den. vs Żydzi 5108 zł 2 gr; łącznie 8598 zł 14 gr 12 den.) oraz Retenta z przeszłej elekcji (187 zł 6 gr, po odjęciu 4 zł Żuryńskiego zostaje 183 zł 6 gr).",
        "kwoty_i_podatki": "6990 zł 15 gr (Chrześcianie 3495 zł 7,5 gr, Żydzi 3495 zł 7,5 gr); Expensa Chrześcian: 2441 zł 12 gr 2 den. + 698 zł 18 gr + 351 zł = 3490 zł 12 gr 2 den.; Expensa Żydów: 5018 zł 2 gr + 90 zł = 5108 zł 2 gr; Summa Expens: 8598 zł 14 gr 12 den.; Nadwyżka Żydów: 1607 zł 14 gr 12 den.; Retenta: 187 zł 6 gr -> 183 zł 6 gr",
        "transkrypcja": """Tey tedy Percepty która powinna była ex Calculo a
połowicznie być równo z Żydami wybrana według
deklaracyey Pańskiey y listu produkowanego exp[e]di[t]i
od Wielmożnego JMci Pana Stolnika Buskiego
iako Marszałka Domu Pańskiego pod datą d. 21 Ja-
nuarij Ao 1710 iako to:
6990. 15. W pół { Chrześcianie – zł 3495. 7 1/2
                { Żydzi ....... zł 3495. 7 1/2

{ EXPENSA }
Z Summy wyżey specyfikowaney którą podali y
produkowali tak Chrześciańscy iako y Żydowscy
Nacyey Szafarze:

[KOLUMNA 1: Chrześcianie]
Verifikacya regestrów zł 2441. 12. 2
Chrześcianom zaś do-
mów d. ad b. 4. ra-
chując na zł 100 od sum-
my zł 698. 18 [zł 3416?]
na futro roczne na
kupno różnych niwa[l?]ków
dla różnych mieszczan w r. 1708.
Na pogłówne expensy zł 351.
Summa Chrześcian zł 3490. 12. 2

[KOLUMNA 2: Żydzi]
Produkowali z Verifiko-
wanemi regestrami – zł 5018.. 2
Ciż Żydzi na Expe[n]-
sa za czas przyiazdu
JMci P[ana] Miączyńskiego [lub Sieniawskiego?]
na Exekucyą o po[g]-
łówne wydali – zł 90.
Summa Żydowska zł 5108. 2

Summa Expens simul iuncta. Na co są Veri-
fikowane Regestra Szafarskie .......... zł 8598 / 14. 12

Znayduie się tedy iż Żydzi wydali nad swoją
połowę iako ex Calculo patuit .......... zł 1607 : 14. 12
[dopisek na dole: w tey sumie kompensacya w sumie 1708 r. która była powinna dać żydom 2 do ... na Chrześcijańskich domach ... sub signo Chrześcianom posita]

{ RETENTA }
Pozostałe z przeszłey Elekcyey pokazatorze było
zł 187. 6. z których Szafarz Żuryński odebrał zł 4
Więc zostaie takowych zł 183. 6.
Teraźnieyszey zaś Calculacyey według regestrów""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 28,
        "pagina": "fol. 13v",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Pinkwas] / [Adam Połokowicz] / [Jan Barankowicz] / [Wawrzyniec Pilaszkiewicz] / [Matyasz Żuryński] / [Matyasz Nowacki] / [Jan Zminda] / [Wawrzyniec Boszkowski / Broszkowski?] / [Adam Wilk] / [Stanisław Opatowski] / [Felix Szmul]",
        "kategoria": "Elekcja Magistratu / Retenta",
        "opis_sprawy": "Dokończenie wykazu retent (1069 zł 9 gr oraz od Pinkwasa 23 zł 24 gr) i protokół Elekcji Magistratu Kraśnika z 24 III 1711 r.: wójt Adam Połokowicz, burmistrzowie Jan Barankowicz, Wawrzyniec Pilaszkiewicz, Matyasz Żuryński i Matyasz Nowacki, lentwójt Jan Zminda, deputat Wawrzyniec Boszkowski [Broszkowski?], pisarz Adam Wilk, szafarze Stanisław Opatowski i Felix Szmul.",
        "kwoty_i_podatki": "1069 zł 9 gr; od Pinkwasa do pogłównego: 23 zł 24 gr",
        "transkrypcja": """ich Skarbowych Verifikowanych y kombinowanych
znayduie się .......................... zł 1069 : 9
U Pinkwasa do pogłównego reszty z po-
rachowania znayduie się ............... zł 23. 24

O pozostałe zboże do Prowiantów y o retenta do zmi-
nianych funtów porachowali się Raycy y Szafa-
rze osobliwie Połokowicz z Pinkwasem z któremi
w tém pogodzili się y iuż pretensyey niemaią do
siebie żadney.

Po zakończonych Rachunkach ante Elekcyalnych
y produkowanych dokumentach przystępuie do
Elekcyey według Praw Całey Ordynacyey y Mia-
stom Służącym y Subsellium tego tu Miasta
Kraśnika Constitue[ndo]

ELEKCYA.
Na Wóytowski Urząd
Sławetnego Adama Połokowicza

Na Burmistrzów albo Rayców:
1. Sławetnego Jana Barankowicza
2. Sławetnego Wawrzyńca Pilaszkiewicza
3. Sławetnego Matyasza Żuryńskiego ten praestet Juramentum coram me Administratore
4. Sławetnego Matyasza Nowackiego

Za Lentwóyta Jana Zmindę
Na Deputacyą Sł[awetnego] Wawrzyńca Boszkowskiego [lub Broszkowskiego?]
Pisarz Adam Wilk
Szafarzem Stanisław Opatowski y Żydem Felixem Szmulem

Ci tedy Wszyscy którzy należeli do Juramentu""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 29,
        "pagina": "fol. 14r",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Młynarz Jan] / [Jan Barankowicz] / [Adam Połokowicz] / [Szafarz Felix] / [Jan Zminda] / [Matyasz Nowacki] / [Żyd Krawiec] / [Maryanka] / [Szafarz Żuryński]",
        "kategoria": "Rejestr długów / Dyspozycja",
        "opis_sprawy": "Przysięga nowo obranego Magistratu na Rotę z Saxonów, dwukolumnowy rejestr długów miejskich do wypłaty z retent (m.in. młynarz Jan 44 zł, Barankowicz 34 zł, Połokowicz 34 zł, Felix 20 zł, Zminda 40 zł; po prawej Nowacki 12 zł 5 gr, Żyd Krawiec 12 zł, Maryanka 2 zł, regestr Żuryńskiego 13 zł 22 gr — suma 211 zł 27 gr) oraz początek Dyspozycji (p. 1–2).",
        "kwoty_i_podatki": "Kolumna 1: 44 zł, 34 zł, 34 zł, 20 zł, 40 zł (Latus: 172 zł); Kolumna 2: 12 zł 5 gr, 12 zł, 2 zł, 13 zł 22 gr (Latus: 39 zł 27 gr); Summa Długów: 211 zł 27 gr",
        "transkrypcja": """et[iam] om[n]es praestiterunt tacto pectore według Przykładu
w Saxonie Roty którą de verbo ad verbum
czytając przysięgać kazałem życząc na tym Urzę-
dzie Wielkiego od Pana Boga Błogosławieństwa
y Świętey Sprawiedliwości uważaiąc Sąd Bo-
ski i conscientiam.
Osobliwie zaś iak może ad bonum publicum
y należytey pospólstwa conservacyey krótką
dokładam moią refleksyą odiazdu na Seymik
Lubelski.

Długi które Miasto winno różnym
ludziom niżej specyfikowanym annotantur

[KOLUMNA 1]
Młynarzowi Janowi do zł ............... zł 44 [lub 14?]
Temuż wójtowi przedmiejskiemu
który wypłacić powinien:
Janowi Barankowiczowi ................ zł 34
Adamowi Połokowiczowi ................ zł 34
Felixowi Szafarzowi Ży-
dowi za konia z komendy wzię-
tego ................................. zł 20
Janowi Zmindzie ...................... zł 40
Latus efficit ........................ zł 172 [lub 142?]

[KOLUMNA 2]
Matyaszowi Nowackie-
mu długu winnego ..................... zł 12 gr 5
Żydowi Krawcowi ...................... zł 12
Maryance za kozę wziętą
na potrzebę mieyską .................. zł 2
Różnym za składki we-
dług regestru produkowanego
Żuryńskiego szafarza ................. zł 13 gr 22
Latus efficit ........................ zł 39 gr 27

Summa Długów które maią wypłacić PP. Radni
z Retent wyżey specyfikowanych ....... zł 211. 27

{ DYSPOSYCYA }
Po skończonych długach cokolwiek się zmieścić może
do rozporządzenia dyspozycyey moiey dysponuię.
1mo Kto ucieka teraz od swego Gruntu a sieiego [swego]
   nie przykladaiąc się do Moskiewskiey kontrybu-
   cyey i tej pressencyey która się na tymże Gruncie znay-
   dować powinna gromada zbiegać ma.
2do Jeżeliby zaś w wybieraniu iakiey Składki albo poda-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 30,
        "pagina": "fol. 14v",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Berko Żyd] / [P. Miecznik Kaliski] / [Paweł Stan. Piotrowski]",
        "kategoria": "Dyspozycja / Podpis komisarza",
        "opis_sprawy": "Dokończenie Dyspozycji z 24 III 1711 r. (p. 2–4): zasady grabieży za składki, dochody Ratusza (waga, sól, jatki, garnki) i kontrakt z arendarzem Berkiem Żydem, przechowywanie kwitów długów w skrzynce radzieckiej, egzekucja do Zamku Zamoyskiego oraz podpis komisarza Pawła Stan. Piotrowskiego.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (odniesienie do arendy ratuszowej i dawnych długów)",
        "transkrypcja": """tku naznaczonego a grabiono renitentes tedy powi-
nien każdy za swoją grabież pójść y ieżeliby ią zasta-
wiać chciano ten tedy czystą drogą powinien na swo-
ich zastawiać osobę y tam to sobie wykupić.
3tio. A ponieważ Magistrat tuteczny Kraśnicki ma o
Ratusz swoią y z niego w prowencie im należą-
cym małe emolumentum w którymże powinni
znaydować waga, sól, iatkowne, smoła, garki
etc. Przeto kiedy się im trafia plus offerens nad tego
Żyda Berka wolno im starego arendarza zbić
a inszego acceptować byle pomieniony Berko nie
miał żadney krzywdy y niesławiania o one nale-
żytość. W reszcie referuię się do mego osobnego dekretu.
4to. Ratione Długów których tak wiele wspomni[ałem]
w tych dyspozycyach przy Elekcyach znayduie się
cokolwiek komu miasto wypłaciło powinno bacz-
no odszukiwać kwity żeby na potym drugi raz
kto nie upominał się teraz kwity w Skrzynce
Swoiey Radzieckiey chować maią na karniś [karniść?].
A co się tycze wypłacenia pomienionych długów
tę Klauzułę odkładam ad Feliciiora tempora
po wyjściu Wojsk auxyliarnych z Korony Pol-
skiey a tym czasem z Retent pozostałych a
wyżey specyfikowanych in quantum by się mo-
gło wyciągnąć (których się serio upominać) po
części zaspokoiać mogą albo z Składek przy-
szłych ieżeli co zbywać będzie, decidunt.

Teraz więcey niemogąc mieć czasu do dyspozycyey
inszych circumstancyi tym kończę y quam rigo-
rosissime nakazuię sub duelli et Grzywnami P[ra]w-
cowymi y Zamkiem irremissibiliter zalecając im
administrandam iustitiam a in renitentia tych
punktów exekucyą do Zamku Zamoyskiego zachowu-
ię y podpisuię się z Władzy Urzędu mego.

Nad to przeszłey Elekcyey dyspozycyą przez Jmci P. Mieczni-
ka Kaliskiego uczynioną y zaleconą serio rekomenduię
aby była in Executione Dat[um] ut Supra.

Paweł Stan. Piotrowski Star[osta] Horodelski [Perchowski?] Podskarbi Ordynacyi
y Kommifarz mpa""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 31,
        "pagina": "fol. 14r (dublet)",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Młynarz Jan] / [Jan Barankowicz] / [Adam Połokowicz] / [Szafarz Felix] / [Jan Zminda] / [Matyasz Nowacki] / [Żyd Krawiec] / [Maryanka] / [Szafarz Żuryński]",
        "kategoria": "Dublet mikrofilmu",
        "opis_sprawy": "Powtórna klatka (dublet mikrofilmowy) strony fol. 14r (skanu #29): przysięga magistratu, rejestr długów miejskich (211 zł 27 gr) i początek Dyspozycji z 24 III 1711 r.",
        "kwoty_i_podatki": "211 zł 27 gr (dublet skanu #29)",
        "transkrypcja": """[DUBLET MIKROFILMU SKANU #29 — fol. 14r]
Pełny tekst identyczny ze skanem #29 (fol. 14r):
Przysięga nowego Magistratu na Rotę z Saxonów, dwukolumnowy rejestr długów miejskich do wypłaty z retent (Kolumna 1: Młynarz Jan 44 zł, Jan Barankowicz 34 zł, Adam Połokowicz 34 zł, Felix Szafarz 20 zł, Jan Zminda 40 zł = Latus 172 zł; Kolumna 2: Matyasz Nowacki 12 zł 5 gr, Żyd Krawiec 12 zł, Maryanka 2 zł, Żuryński 13 zł 22 gr = Latus 39 zł 27 gr; Summa 211 zł 27 gr) oraz punkty 1–2 Dyspozycji komisarza Pawła Stanisława Piotrowskiego.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 32,
        "pagina": "fol. 14v (dublet)",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Berko Żyd] / [P. Miecznik Kaliski] / [Paweł Stan. Piotrowski]",
        "kategoria": "Dublet mikrofilmu",
        "opis_sprawy": "Powtórna klatka (dublet mikrofilmowy) strony fol. 14v (skanu #30): dokończenie Dyspozycji z 24 III 1711 r. (p. 2–4) oraz własnoręczny podpis komisarza Pawła Stanisława Piotrowskiego.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (dublet skanu #30)",
        "transkrypcja": """[DUBLET MIKROFILMU SKANU #30 — fol. 14v]
Pełny tekst identyczny ze skanem #30 (fol. 14v):
Dokończenie Dyspozycji z 24 III 1711 r. (zasady grabieży przy wybieraniu składek, arenda Ratusza i wagi przez Berka Żyda, chowanie kwitów długów w skrzynce radzieckiej, odesłanie do dyspozycji P. Miecznika Kaliskiego) oraz podpis: Paweł Stan. Piotrowski Star. Horodelski [Perchowski?], Podskarbi Ordynacji i Komisarz mpa.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 33,
        "pagina": "fol. 15r",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Adam Połokowicz] / [Paweł Stan. Piotrowski]",
        "kategoria": "Nota archiwalno-skarbowа",
        "opis_sprawy": "Nota komisarza (P.S.P.) potwierdzająca przekazanie wszystkich regestrów i dokumentów z powyższych rachunków (chrześcijańskich i żydowskich szafarzów) do rąk wójta Adama Połokowicza, aby nie rachowano ich ponownie. (Kolejna strona 15v pusta, niefilmowana).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Notandum że wszystkie Regestra y dokumenta
produkowane na pomienione wyżey rachunki tak
Chrześciańskich iako y Żydowskich Szafarzów do
rąk P. Adama Połokowicza jako Wóyta y Sędziego
tutecznego oddały się żeby zaś na przyszły czas
drugi raz iednego nie rachowano y nieostrzegano.

Idem qui supra P[aweł] S[tanisław] P[iotrowski] mpa.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 34,
        "pagina": "fol. 16r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Stanisław Opatowski] / [Matyasz Żuryński]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog elekcji z czwartku 10 XI 1712 r. (pridie Sti Marcina) oraz otwarcie rachunków przedelekcyjnych za lata 1711–1712: regestra szafarza Stanisława Opatowskiego (od 8 IV 1711 r.: 152 zł 12 gr, Żydzi 279 zł 14 gr) i burmistrza Matyasza Żuryńskiego (percepta 151 zł 24 gr 2 den., expensa 174 zł 24 gr 2 den., superata 23 zł; ekspensa Żydów w obu regestrach przeciw Chrześcijanom 406 zł 10 gr 2 den.).",
        "kwoty_i_podatki": "152 zł 12 gr; Żydzi 279 zł 14 gr; Żuryński: Percepta 151 zł 24 gr 2 den., Expensa 174 zł 24 gr 2 den., więcej wydał 23 zł [1 gr?]; Żydzi przeciw Chrześcijanom: 126 zł 25 gr 2 den., łącznie w dwu regestrach 406 zł 10 gr 2 den.",
        "transkrypcja": """In nomine Dni Amen
Działo się w Kraśniku we Czwartek pridie Sti Marcina
Biskupa to iest die decima 9bris Roku Pańskiego
Tysiąc siedmset dwunastego.

Lubo nie w czasie zwyczaynym to iest nie in initio Ro-
ku ale in decursu onego, iednakże kiedy trudności z
czasami pozwoliły, iednak dla konserwacyi Rządu
dobrego w tym tu mieście, ex vi functionis moiey dele-
gackiey et potestate mihi od J. W. Jmci Dobrodzieia
Pana na Zamościu communicata ziadę tu na
Uczynienie Elekcyi nowego Magistratu przed którym
iako zwyczay praemisi Rachunki Składek y Podat-
ków mieyskich examinuiąc ie od przeszłey Elekcyi
y dobre Regestra intimuiąc perceptorum et expen-
sorum przez lat półtora ab actu przeszłey Elekcyey
które in inferius tenore sequenti:

Naprzód Stanisław Opatowski Szafarz Mieyski a die 8va
Aprilis anni elapsi 1711mi podał Regestr percepty y ex-
pensy z uchwaloney przed przeszłą Elekcyą Składki a prze-
niego kontynuiowaney którey percepta y Expensa zga-
dzaią się wydał na różnych ludzi Woyskowych tak
Rzeczypospolitey iako y auxyliarnych w kwatery sto-
iących przechodzących popasaiących Statione y kontenta-
cye korpusów ...................................... 152 : 12
Żydzi na tymże Regestrze wydali zł ................. 279 : 14

Sławetny Matyasz Żuryński Burmistrz
podał Regestrem percepty od Szafarzów
ze dwóch miesięcy które expendował
a Żydzi także z osobną swego p[okazali]
dawał Percepty R[egestr] Żuryńskiego ........... zł 151 : 24 : 2
Expensy ........................................... zł 174 : 24 : 2
Więcey wydał nad to co wziął zł .................. zł  23 :  1 [?]

Żydzi zaś w tym Regestrze przeciwko Mias[ta]
Chrześcianskiego iako powinni altero tanto
dawać pokazali expensy swoiey zł ................. 126 / 25. 2
Maią tedy Żydzi w tych Dwu Regestrach expensy
swoiey przeciwko Chrześcianom zł ................. 406 / 10 / 2""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 35,
        "pagina": "fol. 16v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Stanisław Opatowski] / [Jan Rodzonek]",
        "kategoria": "Rachunki przedelekcyjne",
        "opis_sprawy": "Dalsze szczegółowe rachunki exactora Stanisława Opatowskiego z sześciu kolejnych uchwał podatkowych z lat 1711–1712 (m.in. z 16 V 1711, 19 VI, 20 V 1712 oraz uchwały na 600 zł), wraz z wykazem retent, defektów i udziałem przedmieszczanina Rodzonki z Zarzecza.",
        "kwoty_i_podatki": "199 zł 3 gr (retenta 72 zł 18 gr, expensy 197 zł 14 gr); 108 zł 20 gr + 17 zł = 125 zł 20 gr (exp. 161 zł 6 gr 2 den., superata 35 zł 15 gr 2 den., ret. 33 zł 28 gr); 106 zł 18 gr + 54 zł = 160 zł 18 gr (exp. 170 zł 9 gr 2 den., sup. 9 zł 20 gr 2 den.); 46 zł 4 gr (exp. 64 zł 4 gr, sup. 18 zł); 79 zł + 10 zł 10 gr = 89 zł 10 gr (exp. 49 zł 14 gr, restat 39 zł 26 gr, dług 45 zł 28 gr, ret. 27 zł 21 gr); 65 zł 7 gr (exp. 81 zł 4 gr, sup. 15 zł 27 gr)",
        "transkrypcja": """Tenże Exactor Stanisław Opatowski pokazał regestr Składki po-
stanowioney d. 16 Maij 1711 z którey wybrał .......... zł 199 : 3
Na Retentach ob egestatem ludzi zostało zł 72 : 18
Expensami pokazał zł ................................. 197 : 14
Więc ma superaty R[egestr] zł ........................   1 : 19 [19 gr]

Tenże pokazał Regestr Składki uchwaloney d. 26
z którey części z kwater wybrał zł .................... 108 : 20
Z osobną od Rodzonka [?] ..............................  17
                                             Summa .... 125 : 20
Expensy pokazał w kilku niedzielach ................ zł 161 – 6 / 2
Superaty ma zł ........................................  35 : 15 – 2
Notand[um] in retentis impossibilib[us] zostało zł 33 / 28

Tenże z Składki d. 19 Junij uchwaloney wybrał zł ...... 106 – 18
w tym złotych 95/22 co u Jasia Skępskiego [?] na regestr
Restat ieszcze u ludzi co winni a trzeba wybrać ........  54
Summa percepty zł ..................................... 160 / 18
Expensy pokazał zł .................................... 170 / 9 / 2
Superaty wydatku nad perceptę zł ......................   9 : 20 – 2

Tenże pokazał Miastu Składki na zł 600 uchwaloney
na którey wybrał z Miasta zł ..........................  46 : 4
Expensy produkował zł .................................  64 : 4
ma tedy superaty expens nad perceptę zł ...............  18
ale na to winien długi które powinien pokazać reiestrem

Tenże pokazał ze Składki d. 20 Maij 1712 postanowio-
ney percepty zł .......................................  79
Od Jasia Skępskiego [?] zł ............................  10 : 10
                                             Summa zł .  89 : 10
Expensy pokazał zł ....................................  49 : 14
Restat przy nim Miastu zł .............................  39 : 26
Nad to winien długu za różne rzeczy w mieście zł ......  45 : 28
Na Retentach zaś ma zł 27 gr 21 ale tych nie odzyszcze.

Tenże z Regestru na 600 złotych na całe miasto
uchwalonego wybrał excepto przedmieściów .............  65 – 7
Inkluduiąc perceptę od Rodzonki przedmieszczanina
Zarzecznego
Expensy pokazał zł ....................................  81 : 4
Superat tedy expensa perceptę zł ......................  15 / 27 ale na
to winien długi.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 36,
        "pagina": "fol. 17r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Mikołaj Żak] / [Jakub Zycha / Łycha?] / [Matyasz Jeść] / [Szymon Kwiatek]",
        "kategoria": "Rachunki przedelekcyjne / Przedmieścia",
        "opis_sprawy": "Rachunki exactorów miejskich i przedmiejskich z lat 1711–1712: Mikołaja Żaka (miasto, składka z 6 VIII 1712: 238 zł 28 gr), Jakuba Zychy? wójta gromadzkiego z Przedmieścia Piasku (3 regestra na podymne: 502 zł 18 gr), Matyasza Jeść z Piasku (417 zł 20 gr) oraz Szymona Kwiatka z Zarzecza (151 zł).",
        "kwoty_i_podatki": "Żak: 238 zł 28 gr (exp. 190 zł 14 gr 2 den., rem. 25 zł 17 gr, restat 22 zł 28 gr 1 den.); Zycha: 115 zł + 189 zł 25 gr + 217 zł 23 gr -> 502 zł 18 gr (exp. 301 zł 18 gr + 200 zł = 501 zł 18 gr, restat 1 zł); Jeść: 417 zł 20 gr (exp. 453 zł 24 gr, sup. 36 zł 4 gr); Kwiatek: 151 zł (128 + 18 + 5 = 151 zł)",
        "transkrypcja": """Mikołay Żak na Składkę z miasta d. 6 Aug[usti] anni currentis
uchwaloną percepty ..................................... 238 . 28
Expensy pokazał zł ..................................... 190 . 14 . 2
Remanentów u ludzi do wybrania trudnych ................  25 . 17
                         Summa expensy z remanent[em] .. 216 .  1 . 2
Restat przy Exaktorze zł ...............................  22 . 28 : 1

Jakub Zycha [lub Łycha?] Wóyt Gromadzki z Przedmieścia Piasku podał
trzy Regestra Uchwał na podymne pierwszy in Ao 1711mo na
złotych nr ............................................. 115 .
Exclusis z niego retentis na zł 39.
Drugi anni praesentis 16 Augusti na zł ................. 189 / 25
Exclusis z niego retentis na zł 35 . 15
Trzeci Uchwały d. 12 8bris anni eiusd[em] na zł ........ 217 / 23
z którego także na defekta poszło: 32 . 4
Summa percepty iego (exl[usis] na defekta
złotych 106 . gr 22) facit zł .......................... 502 / 18
Expensami pokazał na podymne, na dług Dwor[ski],
[na Pinkwasów?] y inne wydatki rożne zł ................ 301 : 18
Tenże do podymnego dał zł nr ........................... 200
                               Summa Expensy ........... 501 / 18
Restat przy nim złoty ieden.

Matyasz Jeść tegoż Przedmieścia Piasku na rege-
str uchwały w przeszłym y teraźnieyszym Roku pokazał
percepty exclusis zł 85 które zostały na defektach
do wybrania nie podobne zł ............................. 417 : 20
Expensy pokazał na podymne u Lęskich [?] y
choćcie na długi za zboże Dworskie y inne
mieyskie na miarę y inne domowe wydat-
ki zł .................................................. 453 : 24
Superat tedy Expensa nad perceptę zł ...................  36 :  4

Szymon Kwiatek z Przedmieścia Zarzecza pokazał per-
cepty Składki przeszłego Roku d. 16 Maia na pody-
mne uchwaloney na zł ................................... 151
z tego wypłacił na podymne iako iest kwit zł 128 na
defektach u ludzi pokazał zł 18 summa zł ............... 146
na Exekucyą wydał ostatka zł ...........................   5
Więc wychodzi Expensa simul z perceptą zł .............. 151""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 37,
        "pagina": "fol. 17v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Stanisław Kieliszek / Kiełbasa?] / [Jan Rodzonek] / [Andrzej Szymek]",
        "kategoria": "Rachunki przedelekcyjne / Przedmieścia",
        "opis_sprawy": "Dalsze rachunki exactorów przedmiejskich z 1712 r.: Stanisława Kieliszka? z Zarzecza (229 zł 29 gr 1 den.), Jana Rodzonka z Piasku (693 zł 8 gr) oraz Andrzeja Szymka z Gór i Podlesia (1142 zł 8 gr; przy nim zostaje 52 zł 29 gr z obowiązkiem rozliczenia retent na 49 zł 4 gr). Wzmianka końcowa o łącznej sumie expensy składek chrześcijańskich.",
        "kwoty_i_podatki": "Kieliszek: 229 zł 29 gr 1 den. (exp. 200 + 38 zł 11 gr = 238 zł 11 gr, sup. 8 zł 12 gr 2 den.); Rodzonek: 693 zł 8 gr (exp. 533 zł 10 gr + def. 137 zł 29 gr = 671 zł 5 gr, restat 22 zł 3 gr); Szymek: 1142 zł 8 gr (exp. 920 zł 6 gr + def. 169 zł 3 gr = 1089 zł 9 gr, restat 52 zł 29 gr, retenta 49 zł 4 gr)",
        "transkrypcja": """Tegoż Przedmieścia Stanisław Kieliszek [lub Kiełbasa?] produkował rachun-
ki na dwoie sympel na podymne, która percepty wynosi zł-
tych nr ............................................... 229 . 29 . 1
Exclusis co na Retentach albo defektach pokazał
złotych nr 20. szelągów 2.
Expensy pokazał na podymne do Dworu zł 200
na inne Expensa dla żołnierzów przechodzą-
cych a na Egzekucyą wybieranie podatek zł 38 : 11
Summa Expensy zł ...................................... 238 : 11
Perimit tedy Expensa nad perceptę zł ...................   8 / 12 . 2

Tegoż Przedmieścia Jan Rodzonek na rożne rze-
czone uchwały pokazał summy zł ........................ 693 :  8
Expensy pokazał realney zł ............................ 533 : 10
na defektach niedobranych pieniędzy zł ................ 137 : 29
                     In Summa Expensy y defektów zł ... 671 :  5
Zostaie przy Exaktorze zł .............................  22 –  3
Który zechce allegat że wyżey obrotami wybrane
mi w Składce za gotowe pieniądze w chudzinach
powinien Jurament wykonać.

Andrzej Szymek z Przedmieścia Gór y Podlesia poka-
zał z Rejestrami składek uchwalonych swą Uchwałę
wynoszący summy zł .................................... 1142 : 8
Expensami pokazał .....................................  920 : 6
Na defektach które z różnych ludzi exigi
nie mogły zł ..........................................  169 : 3
                     In Summa Expens y defektów zł .... 1089 : 9
Restat przy nim summa zł nr ...........................   52 : 29
Ale notandum że to Exaktor Ostatnia z nich ma ieszcze
retent które mogą być wybrane zł 49 groszy 4. Więc o
wybranie ich starać się ma a na przyszłey Elekcyi dać ra-
chunek. Jeżeliby wyż mianowanych zł 52 gr 29 abo
się Juramentem expurgować powinien tego względem
retent taka się u niego na ów czas pokaże. Dla którey
reszty złotych 49 gr 4 wybrania oddaię mu nazad
Regestr z podpisem Ręki moiey.

Tak tedy wynosi Expensa Składek Chrześciańskich""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 38,
        "pagina": "fol. 18r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Adam Połokowicz] / [Wawrzyniec Pilaszkiewicz] / [Matyasz Żuryński] / [Jan Zminda] / [Jan Taszyński] / [Jan Barankowicz] / [Kacper Frankowicz]",
        "kategoria": "Elekcja Magistratu / Rachunki",
        "opis_sprawy": "Podsumowanie generalne expensy składek chrześcijańskich (3706 zł 1,5 gr) wraz z kompensacją żydowską (120 zł) oraz Elekcja Magistratu z soboty 12 XI 1712 r.: wójt Adam Połokowicz, burmistrzowie Wawrzyniec Pilaszkiewicz, Matyasz Żuryński, Jan Zminda i Jan Taszyński, lentwójt i deputat na Trybunał Zamoyski Jan Barankowicz, pisarz Kacper Frankowicz (pensja 80 zł rocznie).",
        "kwoty_i_podatki": "Summa generalis expensy Chrześcijan: 3706 zł 1,5 gr; kompensacja żydowska z domów chrześcijańskich: 120 zł; pensja pisarza K. Frankowicza: 80 zł rocznie (+ 2 symple)",
        "transkrypcja": """których Summa generalis wynosi złotych nr 3706 gr 1 1/2
Skalkulowawszy Expensy Synagogi Żydowskiey, ieżeli we-
dług dyspozycyey J.W. Jmci Dobrodzieia Pana na Zamo-
ściu altero tanto wydali iako powinni per mediam z
Chrześcianami grossi a gross[o] contribuere, deducuntur te-
dy etiam agnitione samego Sławetnego Magistratu, któ-
rzy z nimi rachunek mieli że się zrównali w tych expen-
sach a owszem nad to więcey wydali złotych sto
dwadzieścia które się kompensuią tym iż z domów
Chrześciańskich w posesyey swoiey będących nie pocią-
gaią ad contribuendum do Chrześcian.

Tak Expediowawszy Rachunki w Sobotę nazaiutrz po
Święcie Św. Marcina Wyznawcy y Biskupa przystą-
piłem do Elekcyey, et observata praxi podania dwu
osób na Wóyta Radziecki z Ramienia Pańskiego
a dwu Kandydatów od Pospólstwa obrani są:

Wóytem Sławetny Adam Połokowicz

Burmistrzami { Sławetny Wawrzyniec Pielaszkiewicz
             { Sławetny Matyasz Żuryński
             { Sławetny Jan Zminda
             { Sławetny Jan Taszyński

Z których ci co byli przed tym na Urzędzie byli sub
priori Juramento swoie fidelitatem Miastu y Panu
potwierdzili. Noviter zaś ad officium acceden-
tes przysięgę in facie Pospólstwa wykonali.

Lentwóytem Sławetny Jan Barankowicz declara-
tione y Deputatem na Trybunał Zamoyski
obrany, gdzie na pierwszey teraźnieyszey kaden-
cyi Jurament na Urząd y funkcyą swoię wykona.

Pisarzem postanowiony Sławetny Kacper Frankowicz
który aby officium suum nie miał damnosum [damno?]
być pilnym circa Conservationem Akt mieyskich
naznaczone mu Salarium złotych ośmdziesiąt roczne
w którym składki 2 simple z uchwały na siebie przy-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 39,
        "pagina": "fol. 18v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Kacper Frankowicz] / [Jan Barankowicz] / [Kazimierz Solecki? / Kaliński?] / [JPan Pisarzewicz / Dzierżawca]",
        "kategoria": "Elekcja / Ordynacja miejska",
        "opis_sprawy": "Uzupełnienie pensji pisarza Kacpra Frankowicza, wybór szafarzy miejskich (Jan Barankowicz i Kazimierz Solecki? [Kaliński?]) oraz nakaz wyboru szafarza żydowskiego do kwartalnych rozliczeń. Wprowadzenie nowej sympli podatkowej dla ukrócenia nadużyć i defektów przy wybieraniu składek.",
        "kwoty_i_podatki": "Pensja pisarza wypłacana co kwartał; nowa sympla (składka)",
        "transkrypcja": """padaiące potrącać sobie będzie, a zaś mu nie dostanie
do wys[z] mianowaney summy miasto mu parata pecu-
nia co kwartał dodawać tenebitur. Co pilno przy-
kazuię Sławetnemu Magistratowi aby w tym
należyty czynił porządek y skutek.

Na Szafarstwo obrani Jan Barankowicz y Kazi-
mierz Solecki [lub Kaliński?] którzy Jurament super fidelitatem
usługi swoiey miastu exacte wykonali.

Żydowska nacya powinna także obrać sobie sza-
farza swego wiernego y usłużnego który się z
Chrześcianskiemi Szafarzami zawsze y we wszy-
stkim znosić powinien a rachunki konfronto-
wać a obadwa co kwartał przed Sławetnym
Wóytem y Magistratem rachować się maią w
czym pilność nieuchybna y staranie Magistra-
towi przykazuię pod ciężkimi winami aby to
postanowienie do skutku przywodzili w czym
aby ich JmPan Regens administrator klucza
tego stymulował, Zlecam Imci iako namięs-
tnikowi J.W. Imci P. Dzierżawcy tutejszemu.

Uznawszy wielki nieporządek w wybieraniu skła-
dek że się wielkie w nich znaydowały defekta
względem percept których siła u ludzi prożno
to ex ratione niedostatku u funtów rzecz potrze-
bną postanowienie nowey Symple iako in prae-
sentia mei uczyniona iest y presensie podpi-
sana według którey Składki wybierać maią
Szafarze irremissibiliter aby żadnego defektu
nie fortaniak [nie było?], ani się też ludzie wymawiać
maią przeładowaniem albo obciążeniem ale ka-
żdy punktualnie wydawać powinien nie czy-
niąc expens na Egzekucyą z tych pieniędzy sym-
plowych, żeby zaś Oryginał nie stargał się
a nie dart, przepisani kopiiować z niego Exem-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 40,
        "pagina": "fol. 19r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Wójtowie Przedmiejscy]",
        "kategoria": "Ordynacja miejska / Długi",
        "opis_sprawy": "Dalsze punkty ordynacji z 12 XI 1712 r.: przechowywanie oryginału sympli w skrzynce radzieckiej, utrzymanie wójtów przedmiejskich, uchwała 2 sympli wraz z Synagogą na spłatę dawnych długów, zasady umarzania nieściągalnych retent (impossibilis exactio) oraz pilne wybieranie pogłównego.",
        "kwoty_i_podatki": "2 symple z Synagogą na spłatę długów miejskich",
        "transkrypcja": """plarze dla Exaktorów według których każdy ma wybie-
rać uchwaloną summę. A oryginał ma być konzer-
wowany w Skrzynce.

Wóytowie Przedmiejscy którzy dotąd byli na urzędzie
że sobie przychylnie w tey usłudze pospólstwa in hoc
ponieważ iest to pracowita funkcia, ieżeliby było
ono Pospólstwo nie kontento więc ich odmienić
a nowych obrać daię potestatem Sławetnemu
Magistratowi który zaprosiwszy P[ana] Re[gensa]
Jnera [?] Administratora dóbr tuteyszych in prae-
sentia iego tę Elekcyą wóytów odprawić ma.

Długów że tak wiele z dawnych Kommissyi y
z przeszłey immediate nawet z teraźnieyszey
zaciągnionych y niepłaconych znayduie się w mie-
ście nakazuię Sławetnemu Magistratowi in-
terim iż y dekreta niektórym kredytorom po-
pisały, aby Składkę choć na dwoigą sympel we-
spół z Synagogą postanowili zaraz nieodkłada-
iąc na same długi, z którey upłacili długów
co możności, choć in parte kredytorom oddaiąc
a to oddawanie żeby zapisowali w księgach dla
pamięci y dokumentu kto co odbierze serio przy-
kazuię. A lubo się znayduią Retenta abo ra-
czey defekta z przeszłych uchwał między ludź-
mi których dla ubóstwa nie mogli Długiami
wybierać więc choćby się z nich mogło co
okroić na długi, ale że impossibilis exactio, tak
dla ubóstwa iakow naszych iako też dla odmia-
ny w ludziach przez tę rewolucyą, więc te Re-
tenta muszą pójść w Translata, tego się tyl-
ko in futurum pilno wystrzegać aby takowych
decessów nie zostawować między ludźmi.

Pogłównego Exactia że iuż blisko imminet zalecam
Sławetnemu Magistratowi aby go wcześnie wybie-
rać kazali nie czekając Exekucyi od Pana Exaktora.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 41,
        "pagina": "fol. 19v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Jan Zminda] / [Wdowa Marońska / Maronchowa?] / [Kędzieliński? / Szczygliński?] / [Morelowski] / [P. Miecznik Kaliski]",
        "kategoria": "Ordynacja miejska / Nieruchomości",
        "opis_sprawy": "Dalsze dyspozycje z 12 XI 1712 r.: rozliczenie wygonu miejskiego trzymanego w zastawie za dług przez Jana Zmindę, ratowanie przed ruiną domu i kamieniczki po nieboszczyku Maronchu? [Marońskim?] przez Magistrat oraz weryfikacja długu 903 zł 8 gr z dyspozycją nieboszczyka P. Morelowskiego z 16 V 1707 r.",
        "kwoty_i_podatki": "903 zł 8 gr (dług według dyspozycji P. Morelowskiego z 16 V 1707 r.)",
        "transkrypcja": """Długów zaś zapłaconych przez ten Rok zostawuię kon-
notacyą na drugiey karcie pro informatione Sła-
wetnemu Magistratowi która to konnotacya wy-
terminowana z Regestrów Exaktorskich y D[e]t[a]l[i]
różnieyszych.

Odebrałem relacyą że Sławetny Zminda trzyma
wygon mieyski w długu do wytrzymania więc
zlecam Sławetnemu Magistratowi aby z nim
rachunek uczynili wiele wytrzymał, y wiele
mu przyidzie reszty, ieżeli się iuż dług wypła-
cił, to wygon odebrać na miasto (in quantum
się bez niego dla trzody obeyść będą mogli) a
pieniądze dysponować albo na Salarium Sławet-
nemu Pisarzowi, albo na inne potrzeby publiczne.

Zabiegaiąc ruinie domu nieboszczyka Maronchia [lub Marońskiego?]
żeby do ostatka nie upadł ponieważ sama
Maroncha [Maronka?] prawie żebranym chlebem żyiąc nie
ma żadnego sposobu do konserwacyi iego tak-
że y kamieniczki kołodzieyskiey [?] przed kościo-
łem, pozwalam aby Sławetny Magistrat ex
publico restaurował to oboie Domostwa y osa-
dził kogo na mieszkanie w nich choćby y bez czyn-
szu byle przynaymniey budynki bez gospodarza
nie upadły.

Konfrontuiąc dispozytio dawnieyszą strony długu
Kędzielińskiego [lub Szczyglińskiego?] złotych 903 : 8 na którą summę czy-
niła dyspozytya od nieboszczyka Jmci P[ana] Morelow-
skiego na ten czas Oekonoma w Roku 1707mo
dnia 16 Maia approbowana przez J.W. Jmci
Dobrodzieia aby mu w prowizyą z Ratusza pro-
wentów każdorocznie pensya, lubo na potym Jmć
Pan Miecznik Kaliski napisał dekret miasto
prowizyi Extensuatoryą [Extensyą?] abo teyże summy princi-
palney, ale znać nie wiedział y nie wiedział o""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 42,
        "pagina": "fol. 20r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Berko Żyd] / [Stańczyk / Staryk?]",
        "kategoria": "Ordynacja miejska / Arenda Ratusza",
        "opis_sprawy": "Uregulowanie arendy Ratusza kraśnickiego i wszystkich dochodów miejskich (waga, sól, jatki, garnki, łaźnia) puszczonych niewiernemu Berkowi Żydowi za 200 zł rocznie (wypłacanych w 4 ratach po 50 zł od św. Marcina) oraz przeznaczenie wpływów na spłatę długu Stańczyka? [Staryka?].",
        "kwoty_i_podatki": "200 zł rocznie (czynsz arendy Ratusza z Berkiem Żydem, po 50 zł co kwartał) + 100 zł + 220 zł (prowizja/dług dla Stańczyka?)",
        "transkrypcja": """scripsit dandum) zaczem tenże Stańczyk [lub Staryk?] conformetur przy
pierwszey dyspozycyey y approbacyi J.W. Pana.
A zatym postanowiłem aby niewierny Berko moża-
żny [kraśnicki] sam ten Ratusz trzymał, z tąd wszystkie pro-
wenta należące do niego iako to kramowe solne
wagowe iatkowe, iaco wszystkie ofiaruie się pła-
cić co rok złotych dwieście a z nich złotych 100
Rybkowi na prowizyą a złotych 100 za kwitami Magi-
stratu całego na Pisarza deputata y sługę miey-
skiego wydawać będzie ratami czterma każdą
co kwartał po złotych pięćdziesiąt. O co kontraktu
z Berkiem przyidzie Zlecam Magistratowi, którego
kontraktu currentia zaczynać się ma od święta
św. Marcina. Że zaś łatka nie maią
zaczem Sławetny Magistrat postarać się ma o zbu-
dowanie ich iak droga dobra nastanie na miey-
scu dawnym, aby prowent z nich zupełny punkto-
walnie był oddawany, w czym aby ze Dworu
nie było żadnego impedimentu abo ad male
narrata faventibus Żydom z kogokolwiek ta
dispositia non irritetur, ile z dawnych przy-
wileiów ugruntowana prawem et usu conti-
nuo, upraszam Wielmożnego Imci Pana Dzierżawcę
nomine Principatu mego y Dziedzica mieysca.
Żeby iednak y pomienionemu Stańczykowi [Starykowi?] iako
in summa egestate zostaiącemu dogodzić a
miasto prędzey z długu wyiść mogło, a prowen-
ta sobie zupełne in suum commodum miało,
nakazuię Sławetnemu Magistratowi aby w tym
roku pryncypalney summy upięli Stańczykowi
złotych dwieście z składek na długi uchwalonych
które złotych dwieście gdy go efective doydą
on też w prowizyey złotych dwadzieścia defalko-
wać powinien będzie, a potym znowu in futurum
za pomocą Bożą o złotych co rok po dwieście""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 43,
        "pagina": "fol. 20v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Paweł Stan. Piotrowski] / [Kacper Frankowicz]",
        "kategoria": "Ordynacja miejska / Podpis komisarza",
        "opis_sprawy": "Zakończenie ordynacji z 12 XI 1712 r. z rygorem karania opieszałych urzędników oraz własnoręcznym podpisem Pawła Stanisława Piotrowskiego (starosty horodelskiego, podskarbiego ordynacji i komisarza delegowanego). Dopisek poniżej podpisu w sprawie wypłaty pisarzowi Kacprowi Frankowiczowi za parę wołów wziętych na potrzebę miejską.",
        "kwoty_i_podatki": "Wypłata dwiema ratami ze składek dla Kacpra Frankowicza za parę wołów",
        "transkrypcja": """złotych temuż Stańczykowi [Starykowi?] Magistrat pro tempore
zostaiący starać się będzie, aby tego ciężkiego
długu uniknąć y sami do swego prowentu
ex privilegiis et usu należącego zupełnie
pryiść mogli.

Które to wszystkie punkta dispozycyey mieyskiey
zaniedbywaiąc z dawnieyszych przy Elekcyach
przeszłych na ów czas postanowionych aby Sła-
wetny Magistrat miał in Executione serio
zalecam, osobliwie przykazuię aby ie in
plena sessione oboiego urzędu sobie przeczytać
kazali y uważali, a potym wypełniali sub
poenis contra negligentes officiales sanci-
tis. Dat[um] w Kraśniku die et anno ut supra.

Paweł Stan. Piotrowski Starosta Horodelski [Perchowski?]
Podskarbi Ordynacyi, ad actum Electionis
Commissarius delegatus mpa.

Sławetnego Kacpra Frankowicza Pisarza teraź-
nieyszego mieyskiego o parę wołów (które na pot-
rzebę mieyską wzięte w przeszły interes) zale-
cam Sławetnemu Magistratowi aby z skła-
dek dwiema ratami wypłacone mu były pre-
via indagatione ceny ich, et salvo modera-
mine respective na podupadłość wielką mia-
sta tuteyszego. Idem qui supra.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 44,
        "pagina": "fol. 20v/21r (wkładka)",
        "data_rok": "1786",
        "osoby_i_podmioty": "[Brak podmiotów jednoznacznych — wyblakła wkładka z 1786 r.]",
        "kategoria": "Kodykologia / Wkładka luźna",
        "opis_sprawy": "Luźna, wąska karteczka (schedula) wklejona między fol. 20v a 21r, zapisana bardzo wyblakłym atramentem pismem z końca XVIII w. (czytelne daty roczne 1786 oraz wzmianka o pozwie i sądzie w Kraśniku).",
        "kwoty_i_podatki": "Brak kwot czytelnych",
        "transkrypcja": """[WKŁADKA LUŹNA (SCHEDULA) MIĘDZY FOL. 20v A 21r — PISMO MOCNO WYBLAKŁE]
... w Roku teraźnieyszym 1786 ... [nieczytelne] ...
... Pozew ... na ... [nieczytelne] ...
... Kraśniku ... przed ... [nieczytelne] ...
... Działo się w Kraśniku ... Roku 1786 ...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 45,
        "pagina": "fol. 21r",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Matyasz Żuryński] / [Józef Wilk] / [Opatowski] / [Jędrzej] / [Jakub Zycha?] / [Szmul Moszkowicz] / [Szmulka Szafarz] / [Matyasz] / [Abram] / [Tokarczyk] / [Maryanka] / [Wojciech Doktor] / [Abram Klegnik / Szlegnik?] / [Jędrzej Tkaczyk] / [Jan Rodzonek] / [P. Dzierżawca] / [Barańkowa / Brańkowa?] / [Andrzej Szymek] / [Żmindlina]",
        "kategoria": "Rejestr spłaconych długów",
        "opis_sprawy": "Wykaz długów spłaconych różnym wierzycielom (chrześcijańskim i żydowskim) wyciągnięty z rachunków exactorów dnia 12 XI 1712 r.: m.in. Józefowi Wilkowi młynarzowi (8 zł), Szmulowi Moszkowiczowi (36 zł), Tokarczykowi za krowę (23 zł 10 gr), Wojciechowi Doktorowi za jałowicę (8 zł 6 gr + 7 zł + 5 zł), na długi Abramów, Maryanki i Żmindliny.",
        "kwoty_i_podatki": "8 zł; 1 zł; 36 zł; 8 zł; 12 zł 10 gr; 12 zł; 6 zł; 7 zł 15 gr; 10 zł; 23 zł 10 gr; 13 zł; 8 zł 6 gr; 13 zł 24 gr; 3 zł 21 gr; 35 zł; 14 zł; 20 zł 5 gr; 9 zł; 10 zł; 6 zł; 16 zł 15 gr; 10 zł; 6 zł; 3 zł; 7 zł; 15 gr; 11 zł 15 gr; 5 zł; 12 zł; 12 zł 10 gr; 13 zł 15 gr; 12 zł 12 gr; 18 zł",
        "transkrypcja": """Connotacya długów niektórym kreditorom wypłaconych, tak z
przeszłych Elekcyi pozostałych iako też y świeżo zacią-
gnionych ad informationem miasta z rachunków wyięta
d. 12 9bris Anno 1712mo.

Z Regestru Sł[awetnego] Matyasza Żuryńskiego Józefowi Wilkowi mły-
narzowi zapłaconego długu ............................. zł  8
Z Regestru Opatowskiego z Składki 1711mi d. 16 Maij Jędrzejowi [?]
za wóz potrącił ........................................ zł  1
Z Regestru Jakuba Zychy [?] Szmulowi Moszkowiczowi ..... zł 36
Tenże za Szmulka Szafarza co był winien za lubelskie [?] zł  8
Matyasz zaś na dług Abramów wypłacił .................... zł 12 – 10
Za piwo ................................................ zł 12
Żydowi ................................................. zł  6
Item co pożyczyła na podwodę do Lublina ................ zł  7 . 15
Szmulowi ............................................... zł 10
Tokarczykowi za krowę potrącił ......................... zł 23 : 10
Item Maryance na dług .................................. zł 13
Na zapłacenie jałowice Wojciechowi Doktorowi ............ zł  8 :  6
Na dług Abrama Klegnika [lub Szlegnika?] ............... zł 13 : 24
Tkaczykowi Jędrzeiowi z Dąbrowskiego [?] za siano potrącone 3 : 21
Na dług Maryanki ....................................... zł 35
Na dług Abramów ........................................ zł 14
Po trosze za siano słód owies ięczmień w tym Reiestrze
różnym ludziom ......................................... zł 20 –  5
Maryance za obrok na Moskwę ............................ zł  9
Z Regestru Jana Rodzonka za konia P[ana] Dzierżawcy co mu
był winien za szafarkę ................................ zł 10
Item za piwo y wódkę dla żołnierzy ..................... zł  6
Maryance za owies y inne rzeczy ........................ zł 16 : 15
Na dług Abramów ........................................ zł 10
Item na dług iegoż Barańkowey [Brańkowey?] starby potrąconych 6
Item Maryance .......................................... zł  3
Doktorowi na jałowicę .................................. zł  7
Żydowi ................................................. gr 15
Maryance ............................................... zł 11 – 15
Z Regestru Andrzeia Szymka na zapłacenie jałowice Woicie-
chowi Doktorowi ........................................ zł  5
Maryance dwiema ratami raz zł 8 drugi zł 4 in summa .... zł 12
Żmindlinie za piwo na stacyą ........................... zł 12 : 10
Na dług Abramów reszty do rąk .......................... zł 13 – 15
Item z drugiego Regestru na tenże dług ................. zł 12 : 12
Żydowi na dług y na kolędę ............................. zł 18""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 46,
        "pagina": "fol. 21v",
        "data_rok": "1712",
        "osoby_i_podmioty": "[Szymon Kwiatek] / [Szmul Moszkowicz] / [Józef Wilk] / [Abram Ickowicz] / [Pinkwas] / [Mikołaj Żak] / [Leśko] / [Jan Rodzonek] / [Andrzej Wysołek] / [Matyasz Jeść] / [Paweł Stan. Piotrowski]",
        "kategoria": "Rejestr spłaconych długów",
        "opis_sprawy": "Dokończenie wykazu spłaconych długów z 12 XI 1712 r. (Szymon Kwiatek na dług Szmula Moszkowicza, Józef Wilk, Abram Ickowicz 60 zł oraz spłaty dla arendarza Pinkwasa od Mikołaja Żaka 150 zł, Leśka 100 zł, Jana Rodzonka 65 zł, Andrzeja Wysołka 110 zł i Matyasza Jeść 18 zł; na dług dworski 193 zł 15 gr). Podpis komisarza Pawła Stanisława Piotrowskiego. (Kolejne karty 22r–22v puste, niefilmowane).",
        "kwoty_i_podatki": "34 zł; 18 zł; 5 zł; 19 zł 10 gr; 8 zł; 60 zł; Pinkwasowi: 150 zł + 100 zł + 65 zł + 110 zł + 18 zł; na dług dworski: 193 zł 15 gr",
        "transkrypcja": """Tenże z innego Kwitka na dług Szmula Moszkowicza dany kro-
wę którą dał d. 10 Maij ................................. zł 34
Młynarzowi Wilkowi ..................................... zł 18
Szmulowey na dług Abramów za wolę potrącił ............... zł  5
Tenże na dług Szmulka Połokowicza [?] który winien był Jmci
Dzierżawcy za szafarkę .................................. zł 19 – 10
Józefowi Wilkowi młynarzowi za dług potrącił ............ zł  8
Abramowi Ickowiczowi dług z kommissyi należący oddał d. 16
Septembr[is] na co kwit iego okazał ..................... zł 60
Pinkwasowi arendarzowi Mikołay Żak oddał ................ zł 150
Temuż Leśko ............................................. zł 100
Temuż Jan Rodzonek ...................................... zł  65
Temuż Andrzej Wysołek ................................... zł 110
Temuż Matyasz Jeść za ięczmień dla Moskwy ............... zł  18
Na dług dworski im[m]ediate Dzierżawcy wypłacili
różni Szafarze .......................................... zł 193 : 15

Paweł Stan. Piotrowski K[omisarz] mpa.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 47,
        "pagina": "fol. 23r (22/23)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski]",
        "kategoria": "Elekcja / Prolog ordynacki",
        "opis_sprawy": "Karta tytułowa i prolog kalkulacji rachunków przedelekcyjnych Miasta Kraśnika z 3 II 1717 r. z woli ordynata Tomasza Józefa Zamoyskiego, starosty grodeckiego i płoskirowskiego, przed nowo zjeżdżającym komisarzem.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Działo się w Kraśniku dnia
trzeciego Lutego Roku Pańskiego
Tysiącznego Siedmsetnego Siedmnastego.

CALCULACYA.
Rachunków przedelekcyalnych Miasta tuteyszego, według
Praw Przywileiów swych ab antiquo Fundatorskich, na
którą ja ex munere officii mei niżej na podpisie wy-
rażony, per Commissionem Jaśnie Wielmożnego Jmci Pa-
na Thomasa Józefa Ordynata na Zamoy-
ściu Zamoyskiego, Grodeckiego, Płoskirowskie-
go, Starosty, Wielkiego ex Starosty M[iasta]
Kraśnika J. K. Mci Rzptey Polskiey,
z woli Tudzież miłey Zachatem [?]
tu na obranie Nowego Magi-
stratu, iż zaczynam iuxta
Ustawam ovasim [?] & Rachu-
ków Sti Generalis D[o]-
minus ex Commissione
Ordinationis Tum
ktore sequuntur
tenore ta-
li ut in
im[is]
Connotantur ulteriori folio""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 48,
        "pagina": "fol. 23v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Szafarz Żuryński] / [Adam Połokowicz] / [Pinkwas] / [Stanisław Opatowski] / [Mikołaj Żak] / [Jakub Żyd] / [Andrzej Szymek] / [Paweł Stan. Piotrowski] / [Matyasz Żuryński]",
        "kategoria": "Rachunki przedelekcyjne / Retenta",
        "opis_sprawy": "Otwarcie kalkulacji z 3 II 1717 r. (obejmującej rachunki od 10 XI 1712 r.): Percepta z retent z lat 1709–1712 (Żuryński 183 zł 6 gr, Połokowicz 1009 zł 9 gr, Pinkwas 23 zł 24 gr, Opatowski 54 zł i 9 zł 26 gr, Żak 2 zł 18 gr 12 den., Jakub Żyd 1 zł, Andrzej Szymek 52 zł 29 gr — razem 1396 zł 22 gr 12 den.) oraz uwaga o zagubieniu sympli przez Matyasza Żuryńskiego.",
        "kwoty_i_podatki": "183 zł 6 gr; 1009 zł 9 gr; 23 zł 24 gr; 54 zł; 9 zł 26 gr; 2 zł 18 gr 12 den.; 1 zł; 52 zł 29 gr; Remanentów Latus: 1396 zł 22 gr 12 den.",
        "transkrypcja": """W KRAŚNIKU die
connotatur Rachunek Miasta Kraśnika Przedelekcyalny
ex ultima Calculatione potym Prowentów Mieyskich Ratusz
bieranych Percept y Expens verifikowanych tak na potrze-
by Ziemskie, przechodzi Żołnierskie polskie, y inne tym podo-
bne Prochowe, Zamoyskie y Punkwarskie na każdy kwartał
mieyskich, arendowane y erogowane cum productione Sę-
dziego officiorum na ten czas tum Executione zdziałanych
apud praesentis auditoris, totum vero in Archivo tych ra-
chunków ut infra cuiuslibet Essentia modo tali.

PERCEPTA.
Remanentów a p[raesenti] ad ultima calculatione.
{ Ut patuit }
Ex anno 1709. U Szafarza Żuryńskiego ................ zł  183 .  6
Ex anno 1711. Według Regestru Pana Wóyta A-
dama Połokowicza na ten czas będącego ............... zł 1009 .  9
Eiusdem Anni u Pinkwasa od pogłównego ............... zł   23 . 24

Remanenta ab Ultima Calculatione
d. 10. 9bris Ao 1712 expediti.
Ex Ao 1712mo Z Składki d. 14 7bris uchwaloney
Stanisław Opatowski miał wybrać y regestrować ........ zł   54
Tenże z Składki d. 20. Maij eiusd[em] Ao[nni] remanent zł    9 . 26
Mikołay Żak z Składki d. 6. Augusti eiusd[em] Ao[nni] zł    2 . 18 . 12
U Jakuba Żyda ze trzech Regestrów remanent ........... zł    1
Andrzej Szymek z Gór y Podlesia Przedmieścia
Dziesiętnik które miał wybrać za regestrem
podpisanym ręką J. W. Imci P. Pawła Stan. Pio-
trowskiego Podskarbiego Generalnego y Komisarza po-
został reszty ........................................ zł   52 . 29
                        Remanentów Latus ............ zł 1396 . 22 . 12

SYMPLA
Albo Taryfa Uchwalona na wybieranie Składek przez J. W. Jmci P.
Pawła Stanisława Piotrowskiego Starostę Horod[elskiego] Podskarbiego De-
legata y Komisarza Generalnego Ordynacyey Zamoyskiey odpi[sana?]
ka y podana dla tym lepszego porządku w mieście P. Matyaszowi Żuryńskiemu
z kolegami swemi ob suinam negligentiam nie wiedzieć gdzie
zatracili zgubili, za co punibiles są tenent[ur] przez co teraz musi być
ta Calculacya według ich podanych Regestrów y Kwit[ów] iako ich Wo-
la była od swoich zachowania y expedowania, o co etiam instat
Sąd y to dzieie należytym ad instantiam Instigatoris teraz się odkłada dla
różnych teraźnieyszych Żołnierskich impedimentów na czas wolnieyszy.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 49,
        "pagina": "fol. 24r",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Berko Moszkowicz] / [Stanisław Antoni Morelowski] / [Paweł Stan. Piotrowski] / [Józef]",
        "kategoria": "Rachunki przedelekcyjne / Ratusz",
        "opis_sprawy": "Kalkulacja z 3 II – 8 IV 1717 r.: prowenta miejskie ratuszne (sól, łaźnia, jatki, waga, smar, garłowe, osetkowe, żelazo, naczynia drewniane) z kontraktu z Berkiem Moszkowiczem po 200 zł rocznie. Rozliczenie arendy Berka za 4 lata i kwartał (od 10 XI 1712 do marca 1717 r. = 850 zł) z potrąceniami na długi miejskie (100 zł, 114 zł, 365 zł); kombinacja percepty: 2246 zł 22 gr 12 den.",
        "kwoty_i_podatki": "Transportatum Percepty: 1396 zł 22 gr 12 den.; arenda Berka: 200 zł/rok -> za 4 lata i kwartał 850 zł; potrącenia: 100 zł, 114 zł, 365 zł; Latus Percepty combinatum: 2246 zł 22 gr 12 den.; Latus Expensy: 850 zł",
        "transkrypcja": """Dnia 3tia Februarij Anno 1717mo aż do dnia 8vo Aprilis
naprzód Remanenta z przeszłych Kalkulacyi a p[raesenti] ad ultima[m]
nych ex tertio Składek Uchwalonych y Kontrybucyi roż-
ney mieyskiey iako y żołnierskiey do rezidentów Lubelskiego podat-
ków, także domowe Expensa iako to Ratuszowe, Żołnierskie
prawne, oraz Szafarzów y Dziesiętników Mieyskich y Przed-
miejsc[kich], kwitów Exactorów IchMościów y Komisarzów, tu
a d. 10mi Mensis 9bris Ultimae Calculationis Ao 1712 ad
obiendos existens Calculum conservatur cum expressione Numeri

{ PERCEPTA }
Continuatur Ultra.
{ MIASTO KRAŚNIK } { Expensa }

Prowenta Mieyskie Ratuszne.
Z Ratusza Solne, Łaźniowe, Jatkowe, Waga, Smo-
ła, Garkowe, Osetkowe, Żelazo, y z drewnianych Na-
czyń żelazowe i paliwowe etc: his similia, one z
Kommissyi naznaczone aby Berko Moszkowicz co-
rocznie oddawał na co ma mieć Kontrakt d. 8 Ma-
gistratu iako się sam obligował na zł dwieście ... 200.

Transportatum Latus Percepty tu się przenosi dla
1396. 22. dokładniejszey Calculacyey a tergo.

Temu tedy Berkowi wyż pomienionemu zaczyna się czas
od siedzenia iego w Ratuszu ab Ao 1706to d. 16tia Maij
od Wielmożnego Jmci Pana Stanisława Antoniego More-
lowskiego Podczaszego Winnickiego iako Oekonoma na ten
czas Generalnego dysponowany tum ad d. 10. 9bris Ao 1712di
po którym są przeszło J. W. Jmci P. Pawła Stan. Piotrowskiego Sta-
rosty Horodelskiego Podskarbiego Delegata y Komisarza
Generalnego, tegoż Państwa lubo żadney Ręki o rachunku
z Berkiem przez pomienione nie znayduie się Lata, gdzieby
znaczna Summa z prowentu Ratusznego powinna była ra-
chowana: iednakże w sentent[ia] Magistratu o to quid mutabatur
który testatur że pomieniony Berko in toto satisfaciebat
za pomieniony czas. Zaś od Kommissyi przeszłey do Roku
ad praesens wyż napisanego i teraźnieyszey Calculacyey za lat
Nr 4. y kwartał ad Martium Ani p[rae]s[en]tis 1717. na który się
Berko rachuje na Rok zł 200. in Summa erog[avit] 850. Któ-
rego tak małą sumę ichżeto nauca prosita [?] z Calculacyi
iż Berkowi na dług Mieyski zł 100. a Magistratowi tutejszemu
a w tymże czasie dla P[ana] Józefa długu Pańskiego y soli – zł 114
a resztę co dali oryginał tego Kwit[u] dyktowanych i relacyą ...
n. 456 – 12 a mieście zł 365 – 0 – 12 at[que] deductum ex reg[istris]
tyle iako y Percepty in Summa ....................... zł 850
Latus Percepty Utriusque lateris combinatum 2246. 22. 12 | Latus Expensy zł 850""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 50,
        "pagina": "fol. 24v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Jan Barankowicz] / [Kazimierz Solecki] / [JM Pan Głazewski] / [Grymuza] / [Mikołaj Żak] / [Jan Grymuza] / [Matyasz Żuryński] / [Zacharowski? / Zachory?]",
        "kategoria": "Rachunki przedelekcyjne / Tabela zbiorcza",
        "opis_sprawy": "Kontynuacja zbiorczej kalkulacji percept i expens Miasta Kraśnika za lata 1712–1715 przed Pisarzem Generalnym Prowentowym JM Panem Głazewskim: rozliczenia szafarzy Jana Barankowicza i Kazimierza Soleckiego (840 zł 20 gr oraz 2033 zł 10 gr), Jana Barankowicza i Mikołaja Żaka (1865 zł 10 gr), Jana Grymuzy (12 zł), burmistrza Żuryńskiego (58 zł 2 gr) oraz sprawa Zacharowskiego? (71 zł 25 gr).",
        "kwoty_i_podatki": "Barankowicz i Solecki (1712–1713): 840 zł 20 gr (561.15, 184.15, 94.20, 845.24, 121.21; Żydzi 46.20, Siedliska 9.5, Grymuza 29.20); Barankowicz i Solecki (1713–1715): 2033 zł 10 gr (1885.6, 339.19, 1919.8.12, 114.2.12); Barankowicz i Żak: 1865 zł 10 gr (1018.4, 559.5.20, 1271.18, 193.14; pogłówne żydowskie 17.5 / 143 / 33.4); Jan Grymuza: 12 zł (17.29, 5.29); Żuryński: 58 zł 2 gr (27.1, 26.23.6, 2.22.12); Summa zbiorcza: 4307 zł 12 gr / 5514 zł 19 gr 12 den. / 1083 zł 10 gr / 114 zł 20 gr / 5047 zł 29 gr 12 den. / 43 zł 26 gr 12 den. / 592 zł 20 gr 6 den.",
        "transkrypcja": """Continuatur Ultra Calculatio
PERCEPTA
Z MIASTA KRAŚNIKA.
N. 8702 [?]

Szafarzów Jana Barankowicza, y Kazimierza Soleckiego
Jmć Pan Głazewski Pisarz Generalny Prowentowy Już
ex Combinatione adinvenit calculum a d. 15. 9bris Ao 1712
ad d. 8tam 7bris Ani: 1713tio:
[Kolumny tabeli: Percepta | Expensa | Prowenta | Remanent | Retenta | Zostaie | ...]
Transportatum Latus z tamtey strony aby Summa concordaret
                       2246. 22. 12                850
N. 5.  840. 20.   561. 15. ... 184. 15. ... 94. 20.  845. 24. ........ 121. 21
[wyskrobane/szczegóły:] Żydówka 46. 20 | Siedliska 9. 5 | Grymuza 29. 20

Szafarze tenże Jan Barankowicz Generalny z Kazimierzem
Soleckim a d. 20. 8bris Ao 1713tio ad d. 13 Martij Ao 1715 pro-
duxit Uchwał albo Składek każda seorsivo Regestro na
Combinationem Jm Pana Głazewskiego.
N. 17. 2033. 10.  1885. 6. ... 339. 19. ........... 1919. 8. 12. ..... 114. 2. 12

Ciż też Kazimierz Barankowicz [Solecki] z Mikołaiem Żakiem
produxerunt Regestr na Symplę iedną postanowioną na
zł 200. z naktórey d. 10 Xbris Ao 1713tio ad d. 22 Aprilis Ao
1714 wybierali podług dispartimentu a Magistratu danego.
N. 8.  1865. 10.  1018. 4. ... 559. 5. 20 ......... 1271. 18. ........ 193. 14
[poniżej:] Z Pogłównego od Dziurek Żydowskich co pokazał
Regestrem iż wybrali: 17. 5 na superat długu winnego: 143
w nich żydowskich: 33. 4

Szafarz Jan Grymuza dał Regestr szeflowego od kucharzy
N. 1.   12. ........................................  17. 29 .........   5. 29

Żuryński Burmistrz talerze szeflowe od kucharzy żydowskich
N. 1.   58. 2. ... 27. 1. ..........................  26. 23. 6. .....   2. 22. 12

Tenże Zacharowski [Zachory?] z Zarzyce [?] z rat na regestr
N. 1.   71. 25 .....................................  74. 21. 12

[Summa zbiorcza kolumn u dołu strony:]
33. | 4307. 12 | 5514. 19. 12 | 1083. 10 | 114. 20 | 5047. 29. 12 | 43. 26. 12 | 592. 20. 6""",
        "link_swa": LINK_SWA,
    },
]

all_data = part1 + part2_records
assert len(all_data) == 50

with open("/home/ubuntu/workspace/Gen/main_data_j28_part2.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(all_data)} rekordów do main_data_j28_part2.json")
