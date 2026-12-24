#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part3.json (skany #1-#75 Jednostki 28)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part2.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

assert len(part2) == 50

part3_records = [
    {
        "nr_skanu": 51,
        "pagina": "fol. 25r (24/25)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Matyasz Jeś] / [JM Pan Głazewski] / [Jakub Zycha] / [Matyasz Branka? / Bianka?] / [Jakub Świątek] / [Kazimierz Bartoszek] / [Andrzej Grzymek? / Szymek?] / [Jan Porożak? / Roszolak?]",
        "kategoria": "Rachunki przedelekcyjne / Przedmieścia",
        "opis_sprawy": "Kontynuacja tabeli zbiorczej z 1717 r. dla przedmieść Piasek oraz Góry i Podlesie za lata 1712–1716 według kombinacji JM Pana Głazewskiego: dziesiętnicy Matyasz Jeś, Jakub Zycha, Matyasz Branka?, Jakub Świątek, Kazimierz Bartoszek (Piasek), oraz Andrzej Szymek i Jan Porożak? (Góry i Podlesie). Łączne sumy (Latera wszystkich Summ): 102 pozycje, 26 093 zł 3 gr uchwał / 16 098 zł 28 gr 12 den. percepty.",
        "kwoty_i_podatki": "Transportatum: 4307 zł 12 gr / 5514 zł 19 gr 12 den.; Jeś (1712–1713): 1016 zł / 957 zł 3 gr; dziesiętnicy Piasku (1714–1716): 18005 zł 3 gr 3 den. / 5294 zł 27 gr; Góry i Podlesie: Szymek 2784 zł 14 gr / 2336 zł 18 gr, Porożak? 2488 zł 21 gr / 1505 zł 21 gr; Latera Summ: 26093 zł 3 gr / 16098 zł 28 gr 12 den.",
        "transkrypcja": """Continuatur Ultra Calculatio.
PERCEPTY Z EXPENSAMI.
PRZEDMIEŚCIA PIASKU NAZWANEGO.
PRZEZ
Dziesiętnika Matyasza Jesia Jmć P[an] Głazewski
Pisarz Prowentowy Generalny Ordynacyey Zamoy-
skiey a d. 15. 8bris Ao 1712di ad d. 22 Xbris Ao 1713tio Skom-
binował podanych.

[Kolumny: Uchwały | Percepta | Retenta | Potrącone | Expensa | Remanent | Superata]
Transportatum Latus pro meliori connumeratione:
N. 33. 4307. 12.  5514. 19. 12.  1083. 10.  114. 20.  5047. 29. 12.  43. 26. 12.  592. 20. 6.
N.  6. 1016.      957.  3.      152. 27.             969.  4.                 112.  1.

Po Combinacyey Jm Pana Głazewskiego produxerunt Dziesię-
tnicy z tegoż Przedmieścia iako to Matyasz Jeś, Jakub Zycha,
Matyasz Branka [lub Bianka?], Jakub Świątek, Kazimierz Bartoszek a d.
po Ś. Tróycy Ao 1714. ad diem d. 6 8bris Ao 1716. Reiestr albo Uchw[ał]
tów y Regestrów na Kontrybucyą Saską y dymowe może S[umma]
N. 24. 18005. 3. 3.  5294. 27.  807. 10.  255. 20.  4854. 22.  13. 5.  42. 13.

PRZEDMIEŚCIE GÓRY Y PODLESIE.
Dziesiętnika Grzymka [lub Szymka?] ex Combinatione Jm Pana
Głazewskiego a d. 15. 9bris et 20 eiusdem Ani 1712di ad d.
15tam Februarij Ani 1714ti y z tym co bez daty Calculo[wane]
y Peronialla [?].
N. 24. 2784. 14.  2336. 18.  949. 26.             2336. 18.           502.

Po Combinacyey Jm Pana Głazewskiego produxit Dziesiętnik
z tegoż Przedmieścia Jan Porożak [lub Roszolak?] a d. po Ś. Tróycy A. 1714
ad d. 15. 9bris Ani 1716ti Na różne Expensa y Sasom y Kościołem
N. 16. 2488. 21.  1505. 21.  688. 23.  154. 20.  1505. 21.           12.

Latera wszystkich Summ:
N. 102. 26093. 3.  16098. 28. 12.  3743. 6.  525.  14804. 4. 12.  57. 1. 12.  1261. 12. 6.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 52,
        "pagina": "fol. 25v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Jan Rodzonek] / [Szymon Kwiatek] / [Stanisław Desiatek?] / [Stanisław Kieliszek] / [Józef Gardyń? / Sardyń?] / [Marcin Myga?]",
        "kategoria": "Rachunki przedelekcyjne / Summa Generalis",
        "opis_sprawy": "Rozliczenie Przedmieścia Zarzecza za lata 1712–1716 (dziesiętnicy: Jan Rodzonek, Szymon Kwiatek, Stanisław Desiatek?, Stanisław Kieliszek, Józef Gardyń?, Marcin Myga?; 34 składki: 7071 zł 17 gr uchwał) oraz zestawienie Summae Generales całego Miasta Kraśnika i trzech przedmieść za 4 lata (136 składek: 35 967 zł 17 gr 3 den. uchwał, 21 585 zł 21 gr 12 den. percepty, 20 159 zł 20 gr 12 den. expensy).",
        "kwoty_i_podatki": "Zarzecze (34 składki): 7071 zł 17 gr uchwał, 5486 zł 23 gr percepty, 1520 zł 10 gr retent, 5355 zł 16 gr expensy; Summae Generales (136 składek): 35967 zł 17 gr 3 den. uchwał, 21585 zł 21 gr 12 den. percepty, 5263 zł 16 gr retent, 602 zł potrąconych, 20159 zł 20 gr 12 den. expensy, 185 zł 17 gr 12 den. remanentów, 1285 zł 24 gr 6 den. superat",
        "transkrypcja": """Continuatur Ultra Calculatio.
PERCEPT Y EXPENS.
PRZEDMIEŚCIA ZARZECZA NAZWANEGO.
PRZEZ
Dziesiętników Jana Rodzonka, Szymona Kwiatka,
Stanisława Desiatka [?], Stanisława Kieliszka, Józefa
Gardyńka [lub Sardyńka?], Marcina Mygy [?] a d. 15. 8bris Ao 1712do ad
d. 25. 9bris Ao 1716 przez lat N. 4. a Dziesiętników N. 6.

Transportatum Latus pro meliori connumeratione:
N. 102. 26093. 3.  16098. 28. 12.  3743. 6.  525.  14804. 4. 12.  57. 1. 12.  1261. 12. 6.
N.  34.  7071. 17.  5486. 23.      1520. 10.  77.   5355. 16.      128. 16.      24. 12.

Summes Generales
Enucleat[e] primo dawnych Remanentów, secundo Prowentów
Mieyskich praecipue Ratusznych, denuo Składek et Uterius
podług Zaliniowanych per distinctionem Uchwał, Wybranych,
Retentów u Ludzi pozostałych, Potrąceń albo długów potrąco-
nych, Expens wydanych, Remanentów u Szafarzów y Dzie-
siętników pozostałych y Superat wywiedzionych; Które
tak nad Uchwały iako y Wybrane Znalazły się Wszystkie
adamussim teraz generaliter & wiele tak Miasto Kraśnik
iako y Przedmieścia iego: Osobliwie Miasto Kraśnik y
Podwale, Przedmieście Piasek nazwane, Drugie Góry y
Podlesie, Trzecie Zarzyce totaliter za lat in N. 4. Con[se]-
quenter produxerunt, Każdy Osobliwie ut Supra eductum
{ Exprimuntur }
N. 136. 35967. 17. 3.  21585. 21. 12.  5263. 16.  602.  20159. 20. 12.  185. 17. 12.  1285. 24. 6.

Ta tedy Summa wywiedziona iest samych Chrześcian oprócz
Żydów którzy podług Uniwersału Jaśnie Wielmożnego
Imci Dobrodzieia powinni Aequalem Summam pokazać do tey Summy.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 53,
        "pagina": "fol. 26r (25/26)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Stanisław Roszecki / Kostecki?] / [Hieronim Tarło] / [Lachman Żyd] / [Jan Barankowicz]",
        "kategoria": "Rachunki przedelekcyjne / Żydzi",
        "opis_sprawy": "Doliczenie kwitu Stanisława Roszeckiego? subkolektora woj. lubelskiego na 113 zł (za Hieronima Tarła wojewody lubelskiego) oraz 4 regestrów długu targowego wybieranych przez Lachmana Żyda (196 zł 14 gr netto), co daje Summa Generalna Expensy Katolickiey 20 469 zł 4 gr 12 den. Otwarcie rozdziału { ŻYDZI } przedkładających regestra szafarza Jana Barankowicza.",
        "kwoty_i_podatki": "20159 zł 20 gr 12 den. + 113 zł + 196 zł 14 gr (z 292 zł 10 gr po potrąceniu) = Summa Generalna Expensy Katolickiey 20469 zł 4 gr 12 den.",
        "transkrypcja": """Continuatur Ultra Calculatio.
Summy Chrześciańskiey Expensy: ponieważ Wola
Pańska aby na pół z Chrześciany Expensa wydawali.
Więc Chrześciańskich Expens produciitur iako iest wy-
żey expressum ............................... zł 20159 . 20 . 12

Do tychże Expens z osobna Kwit z Pieczęcią y podpisem rę-
ki Jm Pana Stanisława Roszeckiego [lub Kosteckiego?] Subcollectora do In[strukcji?]
Wielmożnego Jm Pana Podstolego W. Xięstwa Litewskiego
Komisarza Woiewództwa Lubelskiego do wybierania Pogłó-
wnego na zł 303. iuxta Tarypham Ao 1676ti według Uchwały
tegoż Wdztwa na Baration J. W. Jm Pana Hieronima
Tarła Woiewody Lubelskiego którego Kwitu 2 cento
u wyż wywiedzioney expensa zł 190 a teraz zaś należy oso-
bliwey reszty tegoż Kwitu potrącić do Expens tychże y dla ex-
pensyi wypłaty y Układu .................... zł 113 .

Item po zapisaniu tych Summ podał in Regestrów cztery
na Miasto y Przedmieścia uchwaloney Składki na za-
płacenie długów torgowych które Lachman Żyd wybie-
rał y Syśko [?] Wóyt z Świętokiem [?] których to Składek znala-
zło się Uchwały zł 292. 10. Wytrąciwszy Pokwity u Skrzyni
pozostałe Samey Expensy znayduie się iako śwa[d]czy kon-
notacya na tychże regestrach ................ zł 196 . 14

Summa tedy Generalna Expensy Katolickiey wynosi
Wprowadzona ad d. 9. Marty iako te ostatnie Regest[ra]
Żydzi testantur ............................. zł 20469 .  4 . 12

{ ŻYDZI }
Produkuią Regestrami Szafarza Chrześcianskiego iż
wydali na połowę Chrześcianską a d. 15 9bris Ao 1712do ad
diem 9. Aprilis ut patet Regestra Szafarza Mieyskie[go]
przysięgłego na Imię Jana Barankowicza przych[ylnie]
to lubo zaraz Rachunki pisane podane y Verifiko-
wane wywiedzione dla snadnieyszey elucydacyi do""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 54,
        "pagina": "fol. 26v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[JM Pan Głazewski] / [Lachman Szkolnik] / [JM P. Kwieciński? / Kowieński?] / [Hetman Zamoyski] / [JM P. Czarniecki] / [Jan Barankowicz] / [Kacper Frankowicz] / [Majer Szkolnik] / [JM P. Podstarości] / [JM P. Blacha] / [JM P. Podkomorzy Kijowski] / [JM P. Roszecki?]",
        "kategoria": "Rachunki przedelekcyjne / Żydzi",
        "opis_sprawy": "Szczegółowy wykaz ekspensy żydowskiej poniesionej do spółki z katolikami w latach 1712–1717 (m.in. przez szkolników Lachmana i Majera, z regestrów J. Barankowicza, K. Frankowicza i JM P. Głazewskiego, na chorągwie Podlasia, załogi Zamoyskiego i Czarnieckiego, rotmistrza Blachę oraz JM P. Podstarościego). Summa Generalis Expensy Żydowskiej do spółki z Katolikami: 12 628 zł 26 gr 6 den.",
        "kwoty_i_podatki": "680 zł 21 gr; 169 zł 15 gr 6 den.; 2478 zł 4 gr; 2328 zł 7 gr 9 den.; 114 zł 20 gr 9 den.; 626 zł 18 gr; 4700 zł; 135 zł; 390 zł; 96 zł; 24 zł; 60 zł; 800 zł; 18 zł; Summa Generalis Expensy Żydowskiej: 12628 zł 26 gr 6 den.",
        "transkrypcja": """Continuantur Calculationes.
dów z Katolikami ................................. zł 680 . 21
Item z tychże Regestrów Szafarskich poledza [?]
też Żydowskich Expens po Combinacyey Jm
Pana Głazewskiego Pisarza Generalnego Prowen-
towego Ordynacyey Zamoyskiey [z 75.15 / 63.26] .. zł 169 . 15 . 6
Item Żydzi produkowali a d. 26. 9bris
Ao 1714ti aż do dnia 8.ma Februarij Ao 1716to
Expens na same Chorągwie y Stacye odpra-
wuiące przez Lachmana tutecznego Szkolnika ...... zł 2478 .  4
Przez tegoż Szkolnika a d. 8. Feb. Ao 1715. aż
do dnia d. 3. Października na Chorągwie
y Podlasie produkowali Expens ................... zł 2328 .  7 . 9
Ciż Żydzi na Jm P[ana] Kwiecińskiego [lub Kowieńskiego?] wydali zł 114 . 20 . 9
Na Załogi różnych IchMościów jako to Jmci
Koronnego, Jm Pana Zamoyskiego Hetman[a]
W[ielkiego], drugi raz na Jm P. Zamoyskiego, y
Jm P. Czarnieckiego z Zamościa, przez
lat N. 2 dico dwie regestrem produkowa-
li te Expensa Żydzi ............................. zł 626 . 18
Item Żydzi produkowali z Regestrów Swoich czy-
taiąc pisy presencyey Miasta Urzędu tutecz-
nego osobliwie Starszych Rayców Jana Ba-
rankowicza y Kacpra Frankowicza Pi-
sarza Mieyskiego Expens na Żołnierzów
a d. 22. Xbris Ao 1715ti ad d. 19. Marty Ao
1717mi przez Majera Szkolnika .................... zł 4700 .
Item przez tegoż w tymże czasie na podróż in
Sandomir[ię] na które Jm P. Podstarości zdatka [?]
w oł. zł 60 to tylko Expens .................... zł 135 .
ato na Tatarskiego Pułkownika Jmci Podkoma-
nego Koronnego.
Item na Pałace Różne Expens pokazali ............. zł 390 .
Item na Jm P. Blachę Rotmistrza Jm P. Podko-
morzego Kijowskiego Tal[arów] bit[ych] N. 12 ..... zł 96 .
Temuż Korzenia za ............................... zł 24 .
Temuż Płótna Śląskiego za ....................... zł 60 .
Osobliwey Expensy Kontrybucyialney Saskiey ...... zł 800 .
Item Dymowe od wagi do Lublina z Jm P. Roszeckim [?]
na ten czas za Trzy Głowy Cukru .................. zł 18 .

Summa Generalis Expensy Żydowskiey do w pół z Katolikami
oprócz samych Żydowskich ........................ zł 12628 . 26 . 6""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 55,
        "pagina": "fol. 27r (26/27)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[JM Pan Głazewski] / [Jan Barankowicz] / [Młynarz Jan] / [Matyasz Nowacki] / [Jerzy Macała] / [Kazimierz Solecki] / [Mikołaj Żak] / [Jakub Zycha] / [Jędrzej Tkaczyk]",
        "kategoria": "Rachunki przedelekcyjne / Potrąty",
        "opis_sprawy": "Zbilansowanie ekspensy żydowskiej (12 628 zł 26 gr 6 den.) z katolicką (20 469 zł 4 gr 12 den. minus 9181 zł 14 gr wydatków własnych katolików = 11 287 zł 20 gr 12 den.): nadwyżka Żydów wynosi 1341 zł 5 gr 12 den. Rozpoczęcie rozdziału { EXPLICATIO POTRĄTÓW } z miasta (regestr Jana Barankowicza 94 zł 20 gr, Kazimierza Soleckiego i Mikołaja Żaka 20 zł) oraz Piasku (regestr Jakuba Zychy: 3 zł dla Jędrzeja Tkaczyka za siano).",
        "kwoty_i_podatki": "Żydzi: 12628 zł 26 gr 6 den. vs Katolicy do spółki: 11287 zł 20 gr 12 den. (nadwyżka Żydów: 1341 zł 5 gr 12 den.); Potrąty z Miasta: 20 zł + 26 zł 20 gr + 6 zł + 12 zł + 30 zł = 94 zł 20 gr; 20 zł; Piasek: 3 zł",
        "transkrypcja": """Continuantur Calculationes.
Transportata Żydowska Expensa ............... zł 12628 . 26 . 6

A lubo Katolickiey Expensy pokazało się ex Calculo
iako wyżey zł 20469. 4. 12: Jednak ex revisio-
ne producti[onis] z tey Summy na Samych Katolików
wytrąca się wydanych zł 9181. 14. Ergo do reput[acyi] z Ży-
dami należy rachować tylko ................. zł 11287 . 20 . 12

Więc tedy Żydzi do reput[acyi] z Katolikami wydali insuper
iako patet ex Calculo nad Expensę Katolicką wywie-
dzioney Summy .............................. zł  1341 .  5 . 12

{ EXPLICATIO POTRĄTÓW }
Ex ratione żeby się drugi raz nieupominał nikt komu raz
wytrącono iakiego długu winnego albo interesu do po-
żytku tu się osobliwie dokłada.

POTRĄTY Z MIASTA:
Ex Combinatione Jm Pana Głazewskiego z Regestru Jana Ba-
rankowicza Szafarza Generalnego Janowi Młynarzowi
z Kommissyi Ao 1708mi na dług naznaczony zł 50. wytrącono z
Składek a d. 15. 9bris Ao 1712do ad d. 24. Aprilis Ao 1713 verificatum:
                                             zł 20 .   }
Na zł 34. Barankowiczowi staremu ........... zł 26 . 20 }
Na zł 12. 15. Matyaszowi Nowackiemu ........ zł  6 .    } 94 . 20
Jerzemu Macałowi ........................... zł 12 .    }
Pisarzowi na Suchodni potrącili w Składce .. zł 30 .    }

Z Regestru Kazimierza Barankowicza [Soleckiego] z Mikołaiem Żakiem
a d. 10. Xbris Ao 1713tio ad d. 24tem Aprilis Ao 1714to nie napisał ko-
mu ale wytrącił dług ....................... zł 20 .

{ PRZEDMIEŚCIE PIASEK }
Z Regestru Jakuba Zycha z Składki zł 3400. Ao 1714. potrą-
cono Jędrzeiowi Tkaczykowi za siano wozów 3. które ... gr ... zł 3.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 56,
        "pagina": "fol. 27v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Matyasz Marcz? / Mazur?] / [Matyasz Kaczor?] / [Matyasz Tokarz] / [Marcin Jaszkiewicz] / [Wojciech Tokarz] / [Antoni] / [Matyasz Jeś] / [Jakub Zycha] / [Budzik] / [Mendalina] / [Wawrzyniec Tokarz] / [Świątek] / [Jaś Jeś] / [Łapka] / [Wiatr] / [Jan Jeś] / [Tomasz Tokarz] / [Rymarczyk] / [Dębicki] / [Bartoszek] / [Mordziałek?] / [Czerw?] / [Gorayski]",
        "kategoria": "Rachunki przedelekcyjne / Potrąty",
        "opis_sprawy": "Dalsze szczegółowe potrącenia długów i świadczeń w naturze na Przedmieściu Piasek (m.in. ze składek Matyasza Jesia na 128 zł, 30 zł i 318 zł w latach 1715–1716, dla Tokarzów, Budzików, Mendaliny, Świątka, Łapki, Bartoszka, Rymarczyka, Dębickiego, Gorayskiego) oraz początek Przedmieścia Góry i Podlesie (9 zł 10 gr).",
        "kwoty_i_podatki": "Piasek: 57 zł 20 gr (12+16+19+6+11,20); ze składki 128 zł: 13 zł 9 gr; ze składki 30 zł: 5 zł; ze składki 318 zł: 90 zł; ze składki 318 zł (20 XI 1716): 87 zł 21 gr; Góry i Podlesie: 9 zł 10 gr",
        "transkrypcja": """Continuantur Calculationes.
Item za nic .................................. zł 12
Matyaszowi Marczowi [Mazur?] za wieprza Sasom zł 16
Matyaszowi Tokarzowi z Żydem na Sasy ......... zł 19   } zł 57 . 20
Marcinowi Jaszkiewiczowi za podwodę ......... zł  6   }
Woyciechowi Tokarzowi y Antoniemu ........... zł 11 . 20 }

Z Składki N. 0 na zł 128. Matyasza Jesia Dziesiętnika w
Roku Ao 1715. potrącono Jakubowi Zysze ....... zł  2   }
Łapka ....................................... zł  4 . 5 }
Budzikowi za czynsz ......................... gr 15   }
Mendaliney za mięso ......................... zł  1   } zł 13 . 9
Wawrzyńcowi Tokarzowi za mięso .............. zł  2 . 20 }
Tokarzowi także ............................. zł  1 . 10 }
Świątkowi za chleb .......................... zł  1 . 18 }

Z Składki zł 30. tysiąca [?] z Roku 1715 Dziesiętnika M.
Jasi Jeś potrącił Antoniemu ................. zł  2 }
Budzikowi za czynsz ......................... zł  1 } zł  5 .
Łapce za chleb .............................. zł  2 }

Z Składki d. 13. na zł 318. Ao 1716to d. 16. January:
Potrącono Tokarzowi Woyciechowi ............. zł 11. za słoninę Sasom }
Wiatrowi za słoninę tymże Sasom ............. zł  8 . 15 }
Janowi Jesiowi za słoninę Sasom ............. zł 10      }
Tomaszowi Tokarzowi za słoninę Sasom ........ zł 15 . 8  }
Za siana wozów N. 3. Rymarczykowi ........... zł 12      }
Za chleb y krupy Łapce ...................... zł  7      } zł 90 .
Dębickiemu za wóz siana ..................... zł  4      }
Bartoszkowi za siana wozek .................. zł  8      }
Mordziałkowi [?] za krupy ................... zł  2      }
Matyaszowi Jesiowi za siana wóz ............. zł  6      }
Czerwiowi [?] za owies ...................... zł  9      }
Gorayskiemu do ćwierci mięsa ................ zł  2 . 9  }

Z Składki na zł 318. drugiey d. 20. Listopada Ani 1716ti nie
wypisuię dla wielości pisma ludzi siła iednak wytrącono ia-
ko się porachowało ......................... zł 87 . 21

PRZEDMIEŚCIE GÓRY Y PODLESIE.
Z Składki p[o] Ś. Tróycy Ani 1714. ad Ao 1716. z Rachunków
na Peronialla na zł 117. wytrącono na odwrót .. zł 9 . 10""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 57,
        "pagina": "fol. 28r (27/28)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Stanisław Wiatr] / [Matyasz Roszak] / [Matyasz Jeś] / [Bartoszek] / [Jan Rodzonek] / [Szymon Wiatrek]",
        "kategoria": "Rachunki przedelekcyjne / Długi szafarzy",
        "opis_sprawy": "Dokończenie potrąceń z Gór i Podlesia oraz Zarzecza (w tym 24 zł dla Stanisława Wiatra) oraz rozdział { EXPLICATIO DŁUGÓW KTÓRE MIASTU winni Szafarze od Remanentów u nich samych pozostałych }: Matyasz Roszak (1 zł 7 gr), Matyasz Jeś (3 zł + 2 zł 23 gr), Bartoszek (29 gr), Jan Rodzonek (69 zł 20 gr + 20 zł + 1 zł + 10 gr + 1 zł) i Szymon Wiatrek (35 zł 7 gr) — odniesienie do remanentu 1396 zł 22 gr 12 den.",
        "kwoty_i_podatki": "Góry i Podlesie: 8 zł; 30 zł 15 gr; 9 zł 25 gr; 27 zł; 16 zł; 34 zł; Zarzecze: 20 zł; 18 zł; 25 zł; 24 zł; Długi szafarzy: 1 zł 7 gr; 3 zł; 2 zł 23 gr; 29 gr; 69 zł 20 gr; 35 zł 7 gr; 20 zł; 1 zł; 10 gr; 1 zł; odniesienie do 1396 zł 22 gr 12 den.",
        "transkrypcja": """Continuantur Calculationes.
Z Składki na zł 107. 15 za owies y słoninę .... zł  8
Z Składki na zł 96 potrącono różnym za chleb .. zł 30 . 15
Z Składki na zł 186 potrącono ludziom różnym za sól zł 9 . 25
Z Składki na zł 119 różnym ludziom za siano etc. zł 27
Z Składki na zł 144 różnym potrącono za chleb y siano zł 16
Z Składki na zł 141 różnym za różne rzeczy iako
za słoninę Sasom chleb siano na Prowiant Składki
y inne drobiazgi potrącono .................. zł 34

PRZEDMIEŚCIE ZARZECZE.
d. 18. February Ao 1714ti z Składki zł 632. 10. wytrącono zł 20 oto
różnym za siano podwody y koła etc.
Ao 1716to z Składki na zł 388. nie wiedzieć komu potrą[cono] zł 18
d. 15. 7bris Ao 1716ti na zł 601. potrąconych ... zł 25
d. 2. et 6. 8bris Ao 1716. ze dwóch Składek potrącono Stanisła-
wowi Wiatrowi za wysłanie gotowizną pożyczane .. zł 24

Niewynosi ta Summa bo iuż tam iest in lineis wywiedzio-
na tylko dlatego ut Supra documentu opisane są.

{ EXPLICATIO DŁUGÓW KTÓRE MIASTU }
winni Szafarze od Remanentów u nich samych
pozostałych które Solvere tenent[ur] sine Juramento.

Z Składki d. 17. January Ao 1714. u Matyasza Roszaka .... zł  1 .  7
Z Składki d. 26. Augusti Ao 1715. Zostaje u Matyasza Jesia zł  3 .
Z Składki d. 16. January Ao 1716. U Matyasza Jesia ...... zł  2 . 23 .
Z Składki d. 30. Junij Ao eod[em] Zostaie u Bartoszka ... gr 29
Z Składki d. 15. 9bris Ao 1712do U Jana Rodzonka ........ zł 69 . 20 .
Z Składki N. 8. Ao 1714. U Szymona Wiatrka .............. zł 35 .  7 .
Z Składki d. 18. Feb: Ao eod[em] U Jana Rodzonka ........ zł 20 .
Z Składki po Ś. Tróycy eiusdem Ani: u tegoż ............. zł  1 .
Z Składki d. 8. 8bris Ao 1714 u tegoż .................... gr 10
Z Składki d. 20. 7bris Ao 1715. u tegoż ................. zł  1 .

A ponieważ a principio Rachunku y tey Calculacyey R[e]nu[n]tia
ma z ostatnią Elekcyą przyłożył się Remanent in Calculatione
wybranych y w linią weszły iednak zostaią winni Miastu a na po-
czątku wyrażeni do pozostałey Summy z czego maią dać rationes
tu się dokłada ................................. zł 1396 . 22 . 12""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 58,
        "pagina": "fol. 28v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Jan Barankowicz] / [Czyżyk / Zycha?] / [Stanisław Antoni Morelowski] / [Grzymałowski] / [Berko Batut? / Baruch?]",
        "kategoria": "Rejestr długów miasta",
        "opis_sprawy": "Otwarcie rejestru { DŁUGI KTÓRE Miasto ludziom różnym winno zostaie }: dług z regestru Jana Barankowicza (227 zł 15 gr) i dziesiętników (239 zł 29 gr), dawny dług Czyżyka? [Zycha?] z 1706 r. (993 zł 8 gr z dyspozycją S. A. Morelowskiego, prowizja 1254 zł, suma Grzymałowskiego 500 zł oraz 44 zł za ranę) oraz dług Berka Batuta? z 4 V 1713 r. (487 zł).",
        "kwoty_i_podatki": "Barankowicz: 227 zł 15 gr; dziesiętnicy: 239 zł 29 gr; dług Czyżyka?: 993 zł 8 gr (prowizja 114 zł/rok -> 1254 zł za 11 lat; suma Grzymałowskiego 500 zł; za ranę 44 zł); dług Berka: 487 zł",
        "transkrypcja": """Continuantur Calculationes.
DŁUGI KTÓRE
Miasto ludziom różnym winno zostaie.

Regestr Jana Barankowicza Generalnego a przysięgłego
Szafarza Mieyskiego ręką własną pisany na wiktuały
w Expensach został że wydał ale niepłacił za
piwo wiktualia y trunki na żołnierzów brane po-
dał do wpisania na .............................. zł 227 . 15

Na innym Regestrze Podat[kowym] y to co u Dziesiętników z
Przedmieściów pobrał różnemi rzeczami iako to
owsem sianem pieniądzmi gotowemi na Expensa
które iuż weszły w Rachunek ale w Perceptę
niewłożył przez co Superata znayduie się a
Expensa iednakowa tak Miasta iako y Przed-
mieścia tylko to zaci osobno a ci także wydaią
winne Expensa na zł ............................ zł 239 . 29

Dług Czyżyka [lub Zycha?] który mu Miasto iuż tak dawno
winno zostaie zł 993. gr 8. a d. 8. May Ao 1706.
Który dla Explikacyey tak się wypisuie dla
informacyey w dalszym czasie. Naprzód tak iako
wyżey ma Kommissyą z podpisem ręki Jm P. An-
toniego Morelowskiego na ten czas Ekono-
ma y potwierdzoną ręką Jaśnie Wielmożnego
Jm Dobrodzieia gdzie dołożono aby na każdy przy-
naymniey Rok prowizyą onemu Miasto dało a on
do tego czasu bierze y przyime Solne Łaźniowe
Jatkowe we zł 114. Już tedy wybrał tey pro-
wizyey zł 1254 przez lat iedenaście to iuż
przewyższyła Kapitał prowizya. Znowu o su-
mę zł 500. Grzymałowskiego którą on zastąpić
miał Skarbowi a niezastąpił te miasto obli-
gowało się Skarbowi za niego dać iak Exeku-
cya przyidzie a Jm P. Krańskiego któremu to
alient Jm Dobrodziey. Więc by tu mało przyszło
do tego czasu Czyżykowi gdy będzie Pańska na
to Kommissya.

Temuż Czyżykowi Miasto winno oprócz tego
długu za ranę braną w domu swey .............. zł 44

Dług Berka Batuta [lub Barucha?] któremu Mia-
sto zostaie winno na co ma dokument Samego
Pańskiego Jm Dobrodzieia pod datą d. 4 May Ao 1713 zł 487""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 59,
        "pagina": "fol. 29r (28/29)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Berko Batut? / Baruch?] / [Pinkwas] / [Abram Rzeźnik] / [Wegner] / [Hasz Moszkowicz] / [P. Wasilewski? / Brosiliński?] / [Szymon Rojski? / Bójski?]",
        "kategoria": "Rejestr długów miasta",
        "opis_sprawy": "Dalszy ciąg rejestru długów miasta z 1717 r.: dokończenie długu Berka (prowizja 173 zł, razem 607 zł), wielki dług arendarza Pinkwasa z 1706 r. (2313 zł 11 gr + prowizja za 11 lat 2541 zł + gotówką 1500 zł + 300 korcy pszenicy za 1800 zł = 3054 zł), Abrama Rzeźnika (40 zł), Wegnera z Lublina i Kraśnika (450 zł), Hasza Moszkowicza (106 zł), P. Wasilewskiego? (2623 zł) i Szymona Rojskiego? (214 zł).",
        "kwoty_i_podatki": "Berko: 173 zł -> 607 zł; Pinkwas: 2313 zł 11 gr + 2541 zł + 1500 zł + 1800 zł (pszenica) -> 3054 zł; Abram Rzeźnik: 40 zł; Wegner: 450 zł; Hasz Moszkowicz: 106 zł; P. Wasilewski?: 2623 zł; Szymon Rojski?: 214 zł",
        "transkrypcja": """Continuantur Calculationes.
Prowizyi temuż Berkowi od lat czterech
należy mu się ponieważ płacił z Ratusza
arendę według Umowy Żydowska zł 173 albo
więcey czyni Wszystek dług zł 607.

Dług Pinkwasowi Arendarzowi Kraśnickie-
mu także z prowizyą na co ma dokument z
podpisem ręki Jaśnie Wielmożnego Jm Dobro-
dzieia iż mu miasto z pospólstwem winni
ab Ao 1706 ................................. zł 2313 . 11 .
Prowizyi od tego czasu dotąd należałoby się, a tey
Summy a zł 10. od Sta rachuiąc czyni za lat
N. 11. po zł 231. Uczyni zł 2541. Nad to
miasto dali Pospólstwu iako Sam zeznawa
łż zł 1500. gotowizną, a znowu korcy N. 300.
Pszenice zł 600. czyni zł 1800. Na co trze-
ba Pańskiey Komendacyey ieżeli też niektóre
tedy winni będą wszystkiego z prowizyą do tego
czasu ..................... zł 3054.

Dług Abrama Rzeźnika na zł 80. oddali mu te-
dy zł 40. a ieszcze mu winni wed[ług] dawney prowi-
zyi reszty ................................. zł 40 .

Wegnerowi Sławnemu Ziemskiemu Lubelskie-
mu y Kraśnickiemu Obywatelowi podług da-
wnych Dekretów y dokumentów ................ zł 450 .

Haszowi Moszkowiczowi Staremu Obywatelo-
wi Kraśnickiemu podług dawnych dokumen-
tów przyznanych y teraźnieyszych świadectw a-
gnionych winno Miasto y z Przedmieściami .. zł 106 .

P. Wasilewskiemu [lub Brosilińskiemu?] za dokumentami y Regestrem
produkowanym lubo contradictuią niektórzy O-
ficyalistowie iednak iuż produkował doku-
ment y świadków że na drugie y przysięga
niewdali więc na Wszytek ten dług chce u-
czynić comprobacyą Juramentu a upomina się zł 2623 .

Jm Panu Szymonowi Rojskiemu [lub Bójskiemu?] realnego dłu-
gu Miasto z Przedmieściami na co ma dokumen-
ta słuszne y kartę podpisaną Oficyalistów tu-
tecznych winni całe ........................ zł 214 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 60,
        "pagina": "fol. 29v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Lachman Żyd] / [Moszek Dudinek? / Rudinek?] / [Łazarz Żyd] / [Adam Połokowicz]",
        "kategoria": "Rejestr długów / Prowianty / Puste grunty",
        "opis_sprawy": "Dokończenie rejestru długów (Lachman Żyd 311 zł 15 gr, Moszek Dudinek? 30 zł, Łazarz Żyd? 152 zł), następnie rozdział { O PROWIANTY COMMEMORATIO } (sprawa prowiantów saskich złożonych u Adama Połokowicza i zagarniętych przez wojska przechodzące) oraz { O PUSTYCH GRUNTACH } (obowiązek podatkowy z pustych gruntów i kamienic upadających).",
        "kwoty_i_podatki": "Lachman Żyd: 311 zł 15 gr; Moszek Dudinek?: 30 zł; Łazarz Żyd?: 152 zł",
        "transkrypcja": """Continuantur Calculationes.
Lachmanowi Żydowi Obywatelowi tutecznemu Kraś-
nickiemu na co ma przyznaną kartę podpisaną Ofi-
cyalistów Miasta y Przedmieściów .............. zł 311 . 15

Dług Moszka Dudinka [lub Rudinka?] przy podanych dokumentach
y przyznanych raz zł 36 drugi raz zł 4 a teraz zł 10 czyni .. zł 30 .

Łazarzowi [?] Żydowi tutecznemu podał z Regestrów czego iuż
bez żadnego podpisu tylko pretensye sobie ktora .... zł 152 .

O PROWIANTY COMMEMORATIO.
O które dług przyszło czynić querimonią z Miastem całym
ponieważ Pospólstwo expostulabat o to dokładaiąc to
że miały przy P[anu] Adamie Połokowiczu zostać które ich
darowano, uczynił relacyą y przyznał to że by[ły] Prusk[ie]
tenże Prowiant tak mąki jako y owsy wyliczone na
Woysko Saskie który to Prowiant miał się wydawać
między tych którzy go składali a iż [w] tymże cza[sie]
weszły w dom Sasów insze Woyska przeszły przechodnie także
grassować wszystko to wybrali y ziadli: Na co tene-
tur comprobatio ad Immaginem Crucifixi co ma być
uczyniono zaraz po Elekcyey septem iako na takich
nieodwłocz[nych] potrzeb.

O PUSTYCH GRUNTACH.
Potem wszystkim rozpytało się gdzie kto siedział y ieżeli y
ieżeli pusty Grunt kto sieie albo go zażywa y w iakim
stanie, relacya że wszystkie leżą pusto y budynki stoją pu-
sto, a ieżeli kto posiał iaki kawałek przy swym do Dwo-
ru oddać musiał a do podatku albo nic albo mało przy-
łożył się z którego oskarżamy Exekucyą to y ten ma
Biedni Górni tak o szybich przechodach y Stacyach Żołnier-
skich przechodzących y stoiących. Co się tknie w Mieście
pustych kamienic Upadaiących to się serio przykazuie
Imieniem Jas: Wiel: Jm Dobrodzieia aby się im nieda[li]
skazić etiam z Składek z Miasta Uchwaloney, do którey
całe miasto y z Żydami aby się przyłożyło a niedaię rui-
nować.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 61,
        "pagina": "fol. 30r (29/30)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Sobkowski / Broszkowski?] / [Przyjmakowska?] / [Stanisław Kieliszek] / [Maryanka]",
        "kategoria": "Ordynacja pokalkulacyjna",
        "opis_sprawy": "Dalsze punkty pokalkulacyjne z 1717 r.: { FANTY ZAGRABIONE } (nakaz zwrotu zagrabionych fantów m.in. Sobkowskiemu?, Przyjmakowskiej?, Kieliszkowi i Maryance), { O JATKACH RZEŹNICKICH } (odbudowa jatek rzeźniczych dla dochodów miejskich) oraz { OFFICYALISTÓW ŻE PODATKU NIE PŁACĄ DO SKŁADEK } (skarga pospólstwa na urzędników uchylających się od podatków).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (nakaz zwrotu fantów i budowy jatek)",
        "transkrypcja": """Continuantur Calculationes.
wać tak pognitym y Kontrawersom Budynkom y o inne w
tym materyi w reszcie należy kogołkolwiek niech
[się] stara aby z tey reparacyey a niedaie się w rui-
nę z mocą Pańską nabarwić.

FANTY ZAGRABIONE.
O których także serio przykazuie Magistratowi teraź[niey]-
szemu y będącemu aby ludziom pooddawana była, ied[nym]
nie schowała Edela co zabrano ale oddano y P. Bro-
szkowskiemu [lub Sobkowskiemu?], Przyjmakowskiey [?], Kieliszkowi y innym
ten dług choć co y winien kiedy mu tak wiele cięży
pobrancy powinni to przynaymniey P. Janie Żulinie [?] lekka
rest & Maryanki oddać a do wszystkiego długu przypi-
sać a bliższemu oddać nietrzymać in lungo.

O JATKACH RZEŹNICKICH.
Względem Jatek Rzeźniczych iest niemała Commissyia
naznaczona Magistratowi aby ich koniecznie postawił
więc teraz da Bóg po Świątkach zabieraiąc się na alia
aliej w ostatku opatrzyć pustki iakie będą na
przedmieściu obciąć temu dosyć czynić in futurum
Miasta za to do Prowentów aukcya, sporz[ądzić] przyka-
zuie.

OFFICYALISTÓW ŻE PODATKU NIE PŁACĄ
DO SKŁADEK.
A te ponieważ daią relacyą że na Wszystkim podupadli y są
wielkie Ubóstwo, niemaiąc za to żadnych Consolacyi oprócz
żadnego Ratusza grzywny, do tego że za przyiazdem
Żołnierskich przechodów na wielkiey przykrości Consuryą [?]
niepodobna tego wypisać do tego że ich tylko w Mieście
Jeden Burmistrz a drugi Wóyt Drugi raz Burmistrz
niemoże pilnować Miasta dla klastwa swego, ale po iar-
markach wrzela popada kawałka chleba, teraz insi sza-
farze y Dziesiętnicy to nie ciepło, iść zaraz za Góry y Miasta
y z przedmieściów ludzi co przyciśnie, żeby tedy utrzymać ludzi""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 62,
        "pagina": "fol. 30v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — zestawienie kwitów saskich i polskich oraz miar ratusznych]",
        "kategoria": "Kwity wojenne / Miary i wagi",
        "opis_sprawy": "Zestawienie { CONNOTACYA KWITÓW SASKICH y Polskich które we Dworze Kraśkim remanent z Woli Pańskiey }: 7 kwitów saskich z pieczęcią (22 577 zł 9 gr 16 den.) oraz kwity polskie bez pieczęci (8346 zł 3 gr) — łącznie 30 923 zł 19 gr ciężarów wojennych. Ponadto { COMMEMORATIO CHORĄŻE GARCE } oraz { WAGI W RATUSZU } (nakaz naprawy łokcia, wagi i garców).",
        "kwoty_i_podatki": "Kwity saskie cum sigillo (7 szt.): 17819 zł 9 gr 24 den. (po przeliczeniu 22577 zł 9 gr 16 den.); kwity polskie sine sigillo: 8346 zł 3 gr; Summa kwitów: 30923 zł 19 gr; waga łokciowa (kara 20 grzywien)",
        "transkrypcja": """Continuantur Calculationes.
tych co ieszcze są y drugich odeszłych przywabić to tego:
iście trudno powetować Wszystkim to condonatur
ale na przyszły czas spokoynieyszy da Bóg omni[no]
potem przykładać się powinni Officiales każdego roku
teraz przysiąg nikt się y płacić osobliwie Starsz[i] Mia-
sta ten oddawać podatki y do nich pro posse suo przy-
kładać się póty póki mogli y dalej może: Czego a[n]te-
nequit y owszem confirmo.

CONNOTACYA KWITÓW SASKICH
y innych Polskich które we Dworze Kraśkim
remanent z Woli Pańskiey.

Na Kontrybucye Sasom, na Prowianty tymże, Na Kon-
trybucye Polakom, Na Dymowe obojgu
Presentowanych Kwitów Saskich cum sigillo in Numero
N. 7. w których znayduie się Tynfów N. 17819. gr 24. biiąc
rachuiąc a zł 1-8. d[e] iyni currenti ........... zł 22577 .  9 . 16
Presentowanych Kwitów Polskich
sine sigillo czynią ............................. zł  8346 .  3 .
Summa Kwitów ................................... zł 30923 . 19 .

COMMEMORATIO CHORĄŻE GARCE.
O które pospólstwo expostulowało że są bar-
dzo małe y drogie fałszywo warzone.

WAGI W RATUSZU.
O tem tak Garce y korce te iako w inszych
przeszłych Commissyiach Magistratowi tuteczne-
mu przykazano aby Garce exeguował niesprawie-
dliwe y porównać kazał a insze sprawiedliwe po-
stanowić koniecznie przykazuię y pod Sunaym [?] ka-
raniem y Grzywnami w tym iest naywiększy porzą-
dek który Magistrat tuteczny trzymać ma także
Korce to iest Miara Zwyczayna pod Ratuszem
stać powinna, a ieżeli zepsowana iest restaurować
obligatur iak nayprędzey y officyalistów tego doy-
rzeć maią, aby fałszywych Garcy po Gospodach nie""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 63,
        "pagina": "fol. 31r (30/31)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — uchwała o nowej sympli i nota o 60 zł Żydom]",
        "kategoria": "Ordynacja pokalkulacyjna / Sympla",
        "opis_sprawy": "Uchwała nowej { SYMPLA } z udziałem pospólstwa i cechów na miejsce zagubionej dawnej taryfy (z obowiązkiem ponoszenia połowy expensy przez Nację Żydowską) oraz { NOTANDUM } w sprawie skargi pospólstwa na chorągwie przechodzące i zwrotu 60 zł wydanych Żydom.",
        "kwoty_i_podatki": "20 grzywien (kara za nieprawidłowe miary); 60 zł (refundacja dla miasta od Żydów)",
        "transkrypcja": """Continuantur Calculationem.
mieli Gospodarze ale tu wymierzone dokładnie
sub poena dwudziestu Grzywien, Wagi także w
Ratuszu ważyć każdy rzecz powinni a nie po
Gospodach dlatego Ratusz y Waga postanow-
iona pod tąż Winą żeby się z tego ważyły na
kogoż się pokazało Pańskiey Powagi napomi-
nam y przykazuię.

SYMPLA.
Że poniewa[ż] zgubili postanowioną na Komissyey Elek-
cyey przeszłey za co będzie osobliwa paena in fu-
turum a teraz de Novo w skończonych Rachunkach
y Elekcyey Symplę zasiadłszy z pospólstwa po dwóch
ludzi z Cechów po iednemu y opisać należycie per
consequens po czemu ma każdy Gospodarz dać na
Symplę iednę to iest na złotych Sto y tak Składki
wybierać równo nieodmieniaiąc co raz inaczey, bo
przez te odmiany wielkie summenia Magistrat za-
wodzi y ludzie y swoie kiedy tak iak w Omencie
wybierają skarby z niemałym skrupułem zostawa-
ią, a Superaty dlatego przewyższaią, że niere-
gulariter administrato Symplę o to naybarziey wyka-
zuię y naznaczam na którą Symplę Żydowska
Nacya do połowy Expensami przykładać się ma we-
dług zwyczaju postanowionego y Woli Pańskiey.

NOTANDUM.
Żali się Pospólstwo y o to że Chorągwie przechodzą-
ce nie maiąc do Miasta prosto iść a potem w Mieście
Stacyą widzą się dopiero należeć. Więc skromali o tym
iakoby coś u Si[ebie] miały dawać czyli Magistratowi czy
li do Dworu tego dojść nie można sed in inquisitione
o której teraz na prędce trudno iednak to in [?]
Smi zlica się a in quantum się pokaże że Żydom da-
no iakosi w Rachunku Żydowskim ut Supra znaydu-
ie się zł 60. oddano Żydom refundere tenebit[ur] do Mia[sta]
Żydzi.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 64,
        "pagina": "fol. 31v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Jan Barankowicz] / [Kazimierz Barankowicz] / [Kazimierz Solecki] / [Mikołaj Żak] / [Jan Grymuza] / [Matyasz Żuryński] / [Matyasz Jeś] / [Jakub Zycha] / [Matyasz Branka? / Bianka?] / [Jakub Świątek] / [Kazimierz Bartoszek] / [Andrzej Szymek] / [Jan Porożak? / Roszolak?] / [Jan Rodzonek] / [Stanisław Wiatr] / [Stanisław Kieliszek] / [Józef Gardyń? / Sardyń?] / [Marcin Myga?] / [Szymon Wiatrek] / [Lachman Szkolnik] / [Majer Szkolnik]",
        "kategoria": "Przysięga urzędników / Lista imienna",
        "opis_sprawy": "Rozdział { JURAMENTUM }: rota przysięgi szafarzy, dziesiętników i szkolników żydowskich z 1717 r. potwierdzającej rzetelność rachunków za lata 1712–1716, wraz z 3-kolumnową listą 19 przysięgających Chrześcijan (szafarze i dziesiętnicy) oraz 2 Żydów (Lachman Szkolnik i Majer Szkolnik). Poniżej początek artykułu { O PODATKU MIEYSKIM }.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (lista 21 osób składających przysięgę)",
        "transkrypcja": """Continuantur Calculationes.
Dziesiętniki mieyskiey wystawiali ponieważ za Jestem [?]
Miasta czasem Uchodzą Żołnierzów y Kontrybucye
ludzie y poić muszą prosimy iednak za fundamentem
na te przywilegi iż do Miasta iakim sposobem ...
Skarbu Jm Pana Administratorowi tutecznemu do
Wielmożnego Jm Pana Dzierżawcy o to Suplikuią po-
spólstwo aby kazał w to weyrzeć żeby Pospólstwo
Miejskie tey krzywdy niecierpiało a czyimkolwiek
wyłożyło się y wieś kiedy za miastem ochronic się
zastanawiam.

JURAMENTUM.
A ponieważ wszystkie kondycye zważywszy Circum-
stancye różne y dały ablutationem w pomienionych Ra-
chunkach. Więc należy Wszystkim tym którzykolwiek
administrowali Skarbem Miasta tutecznego tak sza-
farzom ad immaginem Crucifixi iako y Szkolnikom Ży-
dowskim ieżeli niepokwitowali Chrześcian y ieżeli spra-
wiedliwie Rachunki swoie expedowali na Rodał
w Szkołach tutecznych swoimi przysiądz podług Roty na
znaczoney o takie expedycye y w Saxonie opisaney
iż na swoią potrzebę zaciągać nieobracali in facie
Urzędu tutecznego: Na co są Connotowani którzy na-
leżą do tey przysięgi niżej.

[KOLUMNA 1: Chrześcianie]
1. Szafarz Jan Barankowicz.
2. Drugi Kazimierz Barankowicz.
3. Kazimierz Solecki.
4. Mikołay Żak.
5. Jan Grymuza.
6. Żuryński Burmistrz.

[KOLUMNA 2: Chrześcianie]
7. Matyasz Jeś.
8. Jakub Zycha.
9. Matyasz Branka [lub Bianka?].
10. Jakub Świątek.
11. Kazimierz Bartoszek.
12. Andrzej Grzymek [Szymek].
13. Jan Porożak [lub Roszolak?].

[KOLUMNA 3: Chrześcianie i Żydzi]
14. Jan Rodzonek.
15. Stan. Wiatrek [Wiatr].
16. Stan. Kieliszek.
17. Józef Gardyń [lub Sardyń?].
18. Marcin Myga [?].
19. Szymon Wiatrek [Kwiatek?].
{ Żydzi }
Lachman Szkolnik.
Majer Szkolnik.

O PODATKU MIEYSKIM.
Do Podatku w Mieście y na Przedmieściach mieszkaiący wszyscy
którzykolwiek iak przedtym ab antiquo do Miasta nale-
żeli choćby y ktokolwiek inszy grunta trzymał kiedy nie
ma Consensu albo libertacyey Jaśnie Wielmożnego Jm Do-
brodzieia iako Pana y Dziedzica mieysca tego Wszyscy
należy.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 65,
        "pagina": "fol. 32r (31/32)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — ordynacja o podatku miejskim i domach chrześcijańskich zajętych przez Żydów]",
        "kategoria": "Ordynacja pokalkulacyjna / Nieruchomości",
        "opis_sprawy": "Dokończenie punktu o podatku miejskim (osoba szlachecka nie zwalnia gruntu z podatku bez konsensu pańskiego), { ULTIMA CONIUNCTIO } (weryfikacja regestrów przez urzędników) oraz { DOMY, GRUNTA CHRZESCIANSKIE w których Żydzi siedzą y zakupili bez Consensu Pańskiego } (nakaz spisania tych nieruchomości przez pisarza i złożenia ad Archivum).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Continuantur Calculationes.
należą do płacenia y płacić powinni Sola excepto
ne possessio aliter to iest Szlachecka Osoba czyli
iaka insza. Więc nieosoba, ale grunt do płacenia
należeć ma bez żadney wymówki: ponieważ
kto trzyma Grunt albo domostwo chałupę albo sie-
dzenie iakie wolny od płacenia Składki być nie
może ale ciężary Mieyskie ponosić y dawać co na
niego miasto uchwali podług tey Symple postano-
wioney alias niechciałby płacić niech ustąpi renitens
z płacenia, a ten siedzieć ma który podatki podeymo-
wać będzie: Jeżeli zaś Ma Rayca albo Wóyt bez
Consensu tak Jaśnie Wielmożnego Jm Dobrodzieia
iako y całego Zgromadzenia pospólstwa mieli pozwo-
lić mieszkania komu tedy sami płacić za nich odpo-
winni to tedy mocą tey zakończenia Rachunków
anteelekcyalnych Komissyey iniungitur vigorem
Sądu Komisarskiego y stawania in antepost[e]rum
nych renitentów prawem opisanych.

ULTIMA CONIUNCTIO.
Aby Ciż JJ. Officiales uczynili verificacyą tych za-
liczonych Regestrów tak w Mieście iako y na Pre-
dmieściach: bo ieżeli iest dołożona Verificatio a Skar-
bowym pisaniem teraźnieyszym ale się rozumieć ma Ra-
chunków Regestrów nie tych iednak którzy te Składki
dawali u ludzi z person alias. Co się zaś tycze Juramen-
tu specyfikowanego ten bydź powinien względem za-
ciągu ty iż na swoią nieobracali potrzebę ale nie
pro verificatione u Ludzi, więc iest potrzebna verifika-
tio ieżeli Juramentum non constabit pro toto.

DOMY, GRUNTA CHRZESCIANSKIE
w których Żydzi siedzą y zakupili bez Con-
sensu Pańskiego.

To Sławetnemu Magistratowi przykazuię aby ich spisać
Pisarzowi Mieyskiemu wypisywać y podać ad Archivum
do Skarbu Pańskiego.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 66,
        "pagina": "fol. 32v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Paweł Stan. Piotrowski] / [Berko Moszkowicz]",
        "kategoria": "Summaryusz / Konkluzja kalkulacji",
        "opis_sprawy": "Otwarcie { SUMMARYUSZ Rachunków y Calculacyi przedelekcyalnych } (CONCLUDITUR, punkty 1–7) podsumowującego wielką kalkulację z 1717 r. W punkcie 5. odnotowano nieboszczyka Pawła Stanisława Piotrowskiego (którego symplę zagubiono), a w punkcie 6. rozliczenie arendy Berka (200 zł/rok, 850 zł).",
        "kwoty_i_podatki": "Arenda Berka: 200 zł/rok, za 4 lata i kwartał 850 zł",
        "transkrypcja": """Continuatur Conclusio.
SUMMARYUSZ
Rachunków y Calculacyi przedelekcyalnych id est
opusculum Edificationis Categoriarum iako to
Percept y Expens y innych circa Interogatorias
Circumstancyi descriptiones per Investigationem
et Verificationem adinventas tak z Miasta same-
go Kraśnika y podwala iako też y Przedmieściów
wyż opisanych in certis distinctionibus Collectas cu-
mulatione y Prowentów Miasta dla tym przy-
szłey informacyey do przeczytania.

CONCLUDITUR.
1mo. Dzień y Rok actus Calculationis exprimowany.
2do. Arenda przystępuiąc do Rachunków przedElekcy-
     alnych.
3tio. Data cum significatione antecedentium scriptorum
     tak Percept Uchwalonych iako y Expensa iakie
     y na iaką potrzebę wydaie Miasto.
4to. Percepta Remanentów tak p[o] ultima[m] iako
     ex ultima calculatione cum Expressione kto winien.
5to. Sympla postanowiona przez J.W. Nieboszczyka
     Jm Pana Pawła Stan. Piotrowskiego Starostę
     Horodelskiego zgubiona iest znać ex consulto
     Officiales zatracili żeby można było w Omencie
     wykłócić za co osobna paena sequitur.
6to. PERCEPTA prowentu Mieyskiego Ratusza cum ex-
     plicatione kto trzymał y trzyma videlicet na Ber-
     ka Żyda rocznie złotych zł 200. y iako ich dis-
     ponowała Komissya opisana za lat in N. 4 y kwartał
     zł 850. y tak też wydana Ratuszowi y Miastu zł 850.
7mo. PERCEPTA y Expensa samego Miasta cum expres-
     sione wiele Składek, Uchwał, Wybranych pieniędzy,
     Retentów pozostałych, Potrąteń, Expens wydanych,
     Remanentów u Szafarzów y Superat wynikających.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 67,
        "pagina": "fol. 33r (32/33)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[JM Pan Głazewski]",
        "kategoria": "Summaryusz / Konkluzja kalkulacji",
        "opis_sprawy": "Dalszy ciąg Konkluzji (punkty 8–29): wykaz szczegółowy przedmieść (Piasek 24 składki, Góry i Podlesie 40 składek, Zarzecze 34 składki) oraz punkt 19–29 { SUMMAE GENERALES Enucleate exprimuntur } (136 składek, 35 967 zł 17 gr uchwał, 19 595 zł 11 gr 12 den. wybranych, 5243 zł 16 gr retent, 602 zł potrąceń, 20 469 zł 4 gr 12 den. expens, 12 628 zł 26 gr 6 den. rachunku żydowskiego).",
        "kwoty_i_podatki": "136 składek; 35967 zł 17 gr uchwał; 19595 zł 11 gr 12 den. wybranych; 5243 zł 16 gr retent; 602 zł potrąconych; 20469 zł 4 gr 12 den. expens; 184 zł 13 gr remanentów; 447 zł 6 gr 12 den. superat; Żydzi: 12628 zł 26 gr 6 den.; Chrześcianie sami: 9181 zł 14 gr; do spółki z Żydami: 11287 zł 20 gr 12 den.",
        "transkrypcja": """Continuatur Conclusio.
8vo. Szafarzów w Mieście in N. 6. Składek w Mieście
     in N. 23.
9no. Continuatio Rachunków Percept y Expens z
     Przedmieściów w liniach distinctim opisanych.
10mo. Składek na Przedmieściu Piasku ......... N. 24.
11mo. Szafarzów na tymże Przedmieściu przy Combina-
     cyey Jm P. Głazewskiego ................. N.  5.
12mo. Na tymże Przedmieściu Uchwały, Wybrane, Retenta,
     Potrąty, Wydane, Remanenta, u Szafarzów, Su-
     peraty w liniach są opisane.
13tio. Przedmieście Góry y Podlesie ma Składek Uchwa-
     lonych N. 40.
14to. Szafarzów na tymże Przedmieściu .......... N. 3.
15to. Percepta z Expensami z Przedmieścia Zarzycza
     w liniach opisana iest.
16to. Szafarzów na tymże Przedmieściu .......... N. 6.
17mo. Składek na tymże Przedmieściu ............ N. 34.
18vo. Uchwały, Wybrane, Retenta, Potrąty, Remanenta
     u Szafarzów y Superaty tegoż Przedmieścia w
     liniach opisane.
19num. SUMMAE GENERALES Enucleate exprimuntur
     z Przedmieściami:
20mo. Wszystkich Składek iest in ............ N. 136.
21mo. Uchwał na Summę ...................... zł 35967 . 17 .
22do. Wybranych ............................. zł 19595 . 11 . 12
23tio. Retentów u Ludzi ..................... zł  5243 . 16 .
24to. Potrąceń Wszystkich ................... zł   602 .
25to. Expens Wszystkich ..................... zł 20469 .  4 . 12
26to. Remanentów u Szafarzów Wszystkich ..... zł   184 . 13 .
27mo. Superat Wszystkich .................... zł   447 .  6 . 12
28vo. Rachunek Żydowski który tak przez Szafarzów
     Chrześciańskich iako y sami Żydzi wydali taka
     iest Wywiedziona Summa .................. zł 12628 . 26 . 6
29num. Chrześciańskich na Samych Siebie
     wydanych iest zł 9181. 14. a na w pół do
     Żydów .................................. zł 11287 . 20 . 12""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 68,
        "pagina": "fol. 33v",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 30–44 konkluzji kalkulacji]",
        "kategoria": "Summaryusz / Konkluzja kalkulacji",
        "opis_sprawy": "Dalszy ciąg Konkluzji (punkty 30–44): nadwyżka Żydów (1341 zł 5 gr 12 den.), odniesienia do wykazów potrąteń, długów szafarzy, długów miasta, sprawy prowiantów i pustych gruntów, fantów zagrabionych, jatek rzeźniczych, podatków urzędników, kwitów saskich i polskich (30 923 zł 19 gr), miar i wagi w Ratuszu oraz nowej sympli.",
        "kwoty_i_podatki": "Nadwyżka Żydów: 1341 zł 5 gr 12 den.; Kwity saskie i polskie: 30923 zł 19 gr",
        "transkrypcja": """Continuatur Conclusio.
30ma. Ergo Żydzi nad Katolików wydali ...... zł 1341 . 5 . 12
31mo. Explicatio Potrąteń z Miasta opisane.
32dum. Explicatio Potrąteń z Przedmieścia Piasku.
33tium. Explicatio tychże Potrąteń z Przedmieścia Góry y Podlesie.
34tum. Explicatio Potrąteń z Przedmieścia Zarzycza żeby
     nikt nie wymówił aby się drugi raz nie upominał.
35tum. Explicatio Długów albo Remanentów które
     Miastu winni Szafarze.
36tum. Długi różne które Miasto winno ludziom ró-
     żnym Kredytorom na swoim mieyscu są opisane.
37mum. O Prowianty Commemoratio gdzie się podziały
     descriptum.
38um. O Pustych Gruntach descriptio żeby nieginął po-
     datek Miastu.
39num. O Fantach Zagrabionych żeby ich oddano komu na-
     leży bez krzywdy klanicy [?] napisano iest.
40mum. O Jatkach Rzeźniczych dla prowentu Mia-
     sta żeby ich zbudowano iniunctum.
41mum. Officyalistów że Podatku niedawali ex datis
     rationibus condonantur teraz a in futurum
     irremissibiliter płacić obowiązani. Względem
     Dyspozycyey Pańskiey y Dokumentów składayą
     z Pospólstwa że im teraz condonuią.
42dum. Connotacya Kwitów Saskich y Polskich Żołnie-
     rzów na Summę która wynosi z różnemi
     kwitami bez distinkcyey którą nie może bydź
     odłożona, ponieważ po niemiecku w tey się
     opisało Kontrybucye Saskie y Polskie Dy-
     mowe y tymże wyrażone na Summę rachuiąc
     tynf na zł 1. 8 ........................ zł 30923 . 19
43tium. Connotacya o Korce, Garce, y Kwartę aby spra-
     wiedliwe były sporządzone dla prowentu Miej-
     skiego tudzież y Wagi ważone w Ratuszu
     a nie po domach.
44tum. O Sympli Nowey aby ią sporządzono dla le-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 69,
        "pagina": "fol. 34r (33/34)",
        "data_rok": "1717",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 45–50 konkluzji kalkulacji]",
        "kategoria": "Summaryusz / Konkluzja kalkulacji",
        "opis_sprawy": "Zakończenie Konkluzji kalkulacji z 1717 r. (punkty 45–50): udział wsi w stacjach miejskich, przysięga szafarzy i Żydów, podatek miejski od wszystkich gruntów bez libertacji, ostateczna weryfikacja regestrów, spis domów chrześcijańskich zakupionych przez Żydów bez konsensu pańskiego oraz adnotacja o zabraniu regestrów przez Żydów bez oddania ad Archivum. (Kolejna strona 34v pusta, niefilmowana).",
        "kwoty_i_podatki": "Brak kwot bezpośrednich",
        "transkrypcja": """Continuatur Conclusio.
     pszej Exakcyey około Składek mieyskich.
45tum. O Wsiach żeby się do miasta przykładały
     certum quantum ponieważ nieraz za zastęp-
     ną Miasta wchodzą stacyi.
46tum. Juramentum na Szafarzów y Dziesiętników
     Polskich y na Żydów opisane.
47mum. Punkt o podatki aby Wszyscy oddawali
     z części tych które ab antiquo do Miasta
     należały a niemaią żadney libertacyey.
48um. Ultima Continuatio aby Ciż Officiales uczynili
     verifikacyą tych zaliczonych Regestrów tak
     w Mieście iako y po przedmieściu sub twardą
     karą lub po Elekcyey.
49num. Domy, Grunta Chrześciańskie które Żydzi
     pokupili bez Consensu Pańskiego connotata
     ażeby Pisarz Mieyski wypisywał y podał
     ad Archivum.
50mum. Żydzi Regestra z których się rachowali
     do siebie zabrali nie oddali ich ad Archivum.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 70,
        "pagina": "fol. 35r (34/35)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[P. Langiewicz]",
        "kategoria": "Elekcja / Rachunki przedelekcyjne",
        "opis_sprawy": "Prolog elekcji z 12 I 1719 r. w Kraśniku (z odwołaniem do poprzedniej kalkulacji z 10 XI 1712 – 30 IV 1717 przed komisarzem P. Langiewiczem oraz wyjaśnieniem zwłoki elekcji przez inkursje nieprzyjacielskie). Otwarcie rachunków z podanych uchwał (6641 zł) i pożyczek (397 zł) — Summa Wynosząca: 7038 zł.",
        "kwoty_i_podatki": "Uchwały: 6641 zł; pożyczone u różnych: 397 zł; Summa Wynosząca: 7038 zł",
        "transkrypcja": """In nomine Domini amen.
Działo się w Mieście Kraśniku Dnia Dwuna-
stego Miesiąca Stycznia Roku Pańskiego
1719no.

Po Uczynioney Kalkulacyey Miasta Kraśnika ze
wszelkich Prowentów Mieyskich tudzież Składek
y Expens z nich przed P[anem] Langiewiczem dotych
Rachunków delegowanym ab Ultima Electione
Die Decima Novembris 1712do Anno Expedyo-
waney ad diem Trigesimam Aprilis 1717mi
Anni Ma niżej Podpisani z Comissu Ja-
śnie Wielmożnego Jmci Pana Ordynata Pa-
na y Dobrodzieia Naszego Dziedzica Mieysca
tego destinati Zachowuiąc Prawa y Przywile-
ia Miastu temu dane do Elekcyey Nowego
Magistratu (lubo przez ten czas tak niemały we-
dług Zwyczajów y Praw corocznie powinnoby
się było odprawować Elekcye gdy zaś Inkurzye
różnych Nieprzyjacielskich y innych do tego przyiść
nie można było) według Zwyczaiu przed osad-
niem Nowego Magistratu Rachunków Miey-
skich tak Percept z Składek z Pieniędzy Po-
życzanych iako y z Expens Długów Zale-
głych a teraźnieyszych do Weryfikacyey przy-
stąpiliśmy: Naprzód z Podanych od Magistratu
przeszłego Uchwał y Postanowienia na Poda-
nych Szafarzów y Dziesiętników Regestrach
pokazuie się Summy Uchwaloney zł .......... 6641 .
Przypożyczonych u różnych ..................  397 .
Summa Wynosząca Uczyni .................... zł 7038 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 71,
        "pagina": "fol. 35v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[P. Langiewicz] / [Mrożek?] / [Jan Barankowicz]",
        "kategoria": "Rachunki przedelekcyjne / Expensa",
        "opis_sprawy": "Rozliczenie Expensy i Retent na 7038 zł z 12 I 1719 r.: zapłacenie pogłównego chrześcijańskiego (1809 zł 29 gr), pensje rezydentów (412 zł), prace ordynackie? (250 zł), dług po rachunkach P. Langiewicza (390 zł), dawne komisje i zaległości (1854 zł 15 gr), dług do Skarbu i na Haydukowe? (387 zł 10 gr), egzekucje i potoczne (665 zł 2 gr) — razem wypłaconych 5855 zł 27 gr, plus retenta u Mrożka? (120 zł), Barankiewicza (49 zł) i niedobranych u ludzi (1013 zł 3 gr) = 7038 zł.",
        "kwoty_i_podatki": "1809 zł 29 gr; 412 zł; 250 zł; 390 zł; 1854 zł 15 gr; 387 zł 10 gr; 665 zł 2 gr -> Summa wypłaconych: 5855 zł 27 gr; Retenta: Mrożek? 120 zł, Barankiewicz 49 zł, niedobranych 1013 zł 3 gr -> Summa: 7038 zł",
        "transkrypcja": """Z którey to Percepty takową pokazuią Expensę:
Na Zapłacenie Pogłównego: Nacyey Chrze-
ściańskiey excepto Żydów (którzy per mediam
tak Pogłównego iako y dworskie Podatki pła-
cą) wypłacili Szafarze y Dziesiętnicy inklu-
duiąc Kwitowe y Solaria a datą Superius
expressa to iest na lat 2 ................. zł 1809 . 29 .
Posłanom należytego Solarium inkludu-
iąc Wiktualia ich gdy tu ziadą ............. zł  412 .
Prana dywoncza [?] Paletami będącego ...... zł  250 .
Długu po Rachunkach P. Langiewicza
zaciągnionego ............................. zł  390 .
Zaległych Długów y dawnymi Komissy-
ami będących różnych ....................... zł 1854 . 15 .
Na Dług od Jana Zamoyskiego [?] do Skarbu
należący a z Długu Haydukowego [?] od Mia-
sta przypada Tudniem do Dyspozycyey
Jm Pana Stawskiego [?] .................... zł  387 . 10 .
Na Exekucye różne y inne Expensa
potoczne ................................... zł  665 .  2 .

Summa Wypłaconych .......................... zł 5855 . 27 .

Na Retentach Mrożka [?] ka-
żan z wybranych został na Regestrze ........ zł  120 .
Barankiewicz darowanie po
sobie został z Wybranych ................... zł   49 .
Niedobranych podług Uchwał
y Regestrów ob Egestatem
u różnych tak wdów iako w
Mieście iako y po Przedmieściach
pokazuią Szafarze y Dziesiętnicy
dowodząc ................................... zł 1013 .  3 .

Summa ...................................... zł 7038 .""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 72,
        "pagina": "fol. 36r (35/36)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Adam Wilk] / [Wawrzyniec Pilaszkiewicz] / [Michał Zminda] / [Jan Barankowicz] / [Kazimierz Solecki] / [Adam Połokowicz] / [Kacper Frankowicz] / [Antoni Morowski / Mrożowski?] / [Szymon Jankowicz] / [JPan Dzierżawca]",
        "kategoria": "Elekcja Magistratu / Ordynacja",
        "opis_sprawy": "Elekcja Magistratu Kraśnika z 12 I 1719 r.: wójt Adam Wilk, burmistrzowie Wawrzyniec Pilaszkiewicz, Michał Zminda, Jan Barankowicz i Kazimierz Solecki, lentwójt Jan Barankowicz, deputat na Trybunał Zamoyski Adam Połokowicz, pisarz Kacper Frankowicz, szafarze miejscy Antoni Morowski [Mrożowski?] i Szymon Jankowicz. Przysięga na Rotę z Saxonów oraz początek ordynacji podatkowej z 1719 r.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (wybór 9 urzędników i zasady sympli)",
        "transkrypcja": """Po zakończonych Miasta tuteyszego Rachunkach przy-
stąpiliśmy ad Electionem Magistratu Nowego iako
się wyraża:

Na Urząd Wóytowski Sławetny P[an] Adam Wilk

Burmistrze { 1. Sławetny P. Wawrzyniec Pilaszkiewicz
           { 2. Sławetny P. Michał Zminda
           { 3. P. Jan Barankiewicz
           { 4. P. Kazimierz Solecki

Lentwóyt Sławetny Jan Barankiewicz
Deputat na Trybunał Zamoyski Sławetny Adam Połokowicz
Pisarz Sławetny P. Kacper Frankiewicz [Frankowicz]
Szafarze Mieyscy { Antoni Morowski [lub Mrożowski?]
                 { Szymon Jankowicz

Którzy observata Solennitate Juramentorum ka-
żdy na Urząd swóy obrany iuxta Rotham w Saxonie
in facie totius Communitatis Przysięgę wykonali
Sławetny zaś Pan Deputat noviter obrany w Trybuna-
le Zamoyskim Jurament wykona.

Tak tedy Nowo Magistrat obrany (day Boże) aby
przy Fortunnych tego Miasta Sukcessach z my-
ślą nadługo Pokoju Puncta ad bonum Ordinem zo-
stawione miał na Pamięci przy Rezydencyach w
Kolei Miesięcznych Rezydencyey:

Ponieważ Miasta Państwa Ordynacyey Zamoyskiey
nie są absq[ue] Oneribus Podatków Rzeczypospolitey
Częste uchwały Składek maią, aby w tym tak
Miastu, iako y Przedmieściom niebyła in Contribuen-
do krzywda wszelkie Składki według Symple
przez nas postanowioney y oną konserwowanej wy-
płacać maią. Składki uchwalone według Sympel
maią Dworowi donosić y o Podpisanie lub Jmci Pa-
na Dzierżawce lub Administratora Jego upraszać.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 73,
        "pagina": "fol. 36v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[JPan Dzierżawca]",
        "kategoria": "Ordynacja miejska / Sądy i mury",
        "opis_sprawy": "Dalsze punkty ordynacji z 12 I 1719 r.: zakaz mieszania się burmistrzów w wybieranie pieniędzy (szafarze i dziesiętnicy mają rozliczać się co miesiąc przed wójtem i magistratem), zakaz zaciągania długów bez wiedzy dworu, nakaz trzeźwych i sprawiedliwych sądów wójtowskich i radzieckich oraz naprawa murów miejskich na wzór Zamościa.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (regulacje skarbowe, sądowe i obronne)",
        "transkrypcja": """Sławetni Burmistrze do Składkowych Pieniędzy
Interesować się nie maią, ale Szafarze wybrawszy w
Mieście, Dziesiętnicy na Przedmieściach do Rąk Sła-
wetnego P. Wóyta składać maią. Ci zaś Szafarze
Calculum co Miesiąc in Praesentia całego Magistratu
y Superattendencyey Dworskiey uczynić zawsze powinni.
Od Składek potocznych Sławetni Burmistrze w
Rezydencyey, iako też Dziesiętnicy y Szafarze wol-
ni bydź maią, oneribus iednak Rzeczypospolitey
iako to teraz w Pogłównym wszyscy zarówni subesse
powinni.

Ma tego przestrzegać Magistrat, aby się nieważył
Długów zaciągać etiam in Casu necessitatis bez
wiadomości Dworu, albowiem Miasto tuteysze
z dawnych wypłacić się niemoże.

Ponieważ w Regestrach okazuią się niepotrzebne
Expensa y donatywy na karty co nie może bydź
bez uciemiężenia Pospólstwa Ma tego Magi-
strat przypilnować, aby tego na potym niebywało
bez wiadomości Dworu.

Jako wszelkie Rządy na Sprawiedliwości Świętey
Funduią się tak osobliwie Miastu tutecznemu Ca-
ram Justitia Zalecamy Aby Sądy Wóytowskie
y Radzieckie z Boiaźnią Bożą po trzeźwiu pa-
miętaiąc na Przysięgę odprawowały się, apellacye
sine legitima et Juridica Ratione bydź niepo-
winny ponieważ dostatnieyszy cum Miserabili
dla większego Jego uciśnienia częstokroć apellu-
ie, dla czego znacznie ukrzywdzony maiąc teraz w
Prawie Swoiey donieść Jmci Panu Dzierżawcy y
Dekret ferowany cum apellatione pro Meliori
Informatione prezentować.

Są tego Miasta Widoczne Ozdoby iako to znaydu-
iącey się w koło Mury. Więc Zalecamy Magistra-
towi, aby ile może bydź mieli Staranie Repara-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 74,
        "pagina": "fol. 37r (36/37)",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — ordynacja o murach, zbiegłych gospodarzach i jarmarkach]",
        "kategoria": "Ordynacja miejska / Gospodarka",
        "opis_sprawy": "Dalsze artykuły ordynacji z 12 I 1719 r.: odbudowa zawalonych murów miejskich choćby sztachetami na wzór Zamościa i konserwacja wieży/więzienia, zarządzanie domami i folwarkami po zmarłych lub zbiegłych gospodarzach, wezwanie zbiegłych obywateli do powrotu w ciągu 4 niedziel pod groźbą konfiskaty dóbr, naprawa gościńców oraz zakaz zdzierania targowego na jarmarkach.",
        "kwoty_i_podatki": "Brak kwot bezpośrednich (termin 4 niedziel na powrót zbiegłych mieszczan)",
        "transkrypcja": """cyi tego Miasta, maiąc wzór z Stołecznego Miasta
Państwa Ordynacyey Zamoyskiey Zamościa
w którym teraz zawalone dawno Studnie podo-
bywane należycie sporządzone, niechay ten
Magistrat przestrzega, aby poza tak wielkich nie-
szczęśliwościach choć Sztachetami Miasto gdzie
się Mury obaliły, Obstawiło. Także Conser-
wacyey Wieży, iako y Więzienia dla exessan-
tów Magistratowi Zalecamy.

Domy y Folwarki po Zmarłych albo po Ze-
szłych Gospodarzach iako się obracaią ma
donieść Magistrat do wiadomości Skarbo-
wey, a Pożytki z nich iakieby byli in Commo-
dum Publicum obraca.

Iż też iuż Uniwersał J.W. Jmci Dobrodzieia
wyszedł aby Dobra tych którzy ad Propria nie
wracaią się były konfiskowane, tak Stosuiąc
się do Woli Pańskiey Zalecamy temuż Ma-
gistratowi, aby obwołać w Mieście kazał: Iż
który się in Spatio Niedziel Czterech od Publi-
kacyey do Swego Domostwa nie powróci, tego
Konfiskacya Dóbr będzie. Po Przedmieściach
także ma mieć Animadwersyą Magistrat
aby y z Ról z Ogrodów Sadów po zeszłych Go-
spodarzach salvis Censibus do Skarbu Pańskiego
należących pożytek in Commodum publicum
obracał się.

Maią też Miasta osobliwie utargowania od
Przewoźnych y Przechodzących Furmanów, Zaczyn
pilno Zalecamy Magistratowi aby Naprawę
Gościńców około Miasta mieli w Pamięci y oso-
bliwym dozorze tak dla Swego Pożytku iako y
publicznego każdemu przeiazdu.

Przestrzegamy Magistrat aby Podczas Jarmarków
y Targów nieważył się nad dawny Zwyczay targo-""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 75,
        "pagina": "fol. 37v",
        "data_rok": "1719",
        "osoby_i_podmioty": "[Heyzyk Berczowicz? / Lynczowicz?]",
        "kategoria": "Ordynacja miejska / Żydzi / Ratusz",
        "opis_sprawy": "Dalsze punkty ordynacji z 12 I 1719 r.: wydalenie osób podających się za szlachtę bez płacenia podatków (kara infamii i 100 grzywien / 12 niedziel wieży za ich przechowywanie), zakaz trzymania kucharek chrześcijańskich przez Żydów (wspomniany świeży przypadek przestępstwa), zakaz szynkowania trunków podczas nabożeństw do godz. 11 (kara 50 grzywien), zakaz krzyków żydowskich podczas zabaw oraz odebranie prowentu ratusznego Heyzykowi Berczowiczowi? (dług 378 zł z 1717 r., spłacono 94 zł).",
        "kwoty_i_podatki": "100 grzywien i 12 niedziel wieży; 50 grzywien (za szynkowanie w święta); dług Heyzyka z 1717 r.: 378 zł, zapłacono 94 zł",
        "transkrypcja": """wem ludzi handlujących się obciążać y zdzierać gdyż
subsequenter Jarmarki by upadli A zatym Fortuna
Pańska.

Doszło też wiedzieć J. W. Jmci Dobrodzieiowi, iż tak
wiele Osób sub Titulo Nobilitari około tego Miasta
znayduie się bez żadney pomocy w Ciężarach Miey-
skich y owszem Akcyz mni[e]y mytowane popełniaią
którzyby poenis Criminalibus puniri powinny Więc
powagą Naszą nam daną nakazuiemy, aby te Ossoby
z Miasta y Przedmieściów sub poena Infamiae
in Instanti ustąpili. Na takowych zaś, którzy by
onych Przechowywali, Rygor Stutuem Grzywnami
y Wieży 12 Niedziel irremissibiliter extenditur.

Zastanawiamy też Magistratowi Pracaucyą, aby
ponieważ iuż nieraz Dekretami Biskupiemi Żydo-
wom prohibitum, żeby Kucharek Chrześciańskich w
Domach swoich nie trzymali ani do Posługi przyimo-
wali, kiedy y teraz recensissime w tym tu Mieście
Crimen poznania się pewnego Żyda z Chrześcianką post
Patratum Scelus złego tego pokazał się: Przychylaiąc się
do wzwyż Dekretów nakazuiemy Powagą Pańską aby
Sławetny Magistrat Chrześciańskich Kucharek Ży-
dom chować nie dopuszczał. Szynkowania Trunków
podczas Służb Uroczystych do Godziny Jedenastey za-
braniamy, co się ma rozumieć y o kamienicy Pansk[iey] pod
czas Służb Uroczystych pod winą 50 Grzywien na
sprzeciwiających się na Skarb Pański dostać się maią-
cych. Żydzi zaś maią się tego warować, aby się cicho w
Mieście sprawowali y żadnych Żydowskich Okrzyków
Kruków podczas iakiey im Uciechy czynić nie maią pod
przepadkiem ktoby podczas takowych Akcyi hałasu-
jących Żydów pogromił.

Ratusza Prowent ponieważ Heyzyk Berczowicz [lub Lynczowicz?] tak dłu-
go w nim Prowent trzymał: któremu in Anno 1717mo De-
kretowany był Dług z porachowania Złotych Try-
sta Siedmdziesiąt Ośm, gr osm a do tego Czasu iuz
mu Miasto Prowentem Ratusznym y Gotowizną wy-
płaciło Złotych Dziewięćdziesiąt y Cztery Złote [?].
Zaczym od Actu ninieyszego Prowent Ratuszny da-
nym [innym?].""",
        "link_swa": LINK_SWA,
    },
]

all_data = part2 + part3_records
assert len(all_data) == 75

with open("/home/ubuntu/workspace/Gen/main_data_j28_part3.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(all_data)} rekordów do main_data_j28_part3.json")
