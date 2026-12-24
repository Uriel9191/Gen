#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 (Finalna) Jednostki 29 (skany #301-#318 z 318, fol. 146v-154r, wyklejka i metryka końcowa).
Wczytuje main_data_j29_part12.json (300 rekordów) i dopisuje 18 pełnych transkrypcji -> main_data_j29_part13.json (318 rekordów, 100%).
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part12.json', encoding='utf-8') as f:
    records = json.load(f)

assert len(records) == 300, f"Oczekiwano 300 rekordów z Partii 12, jest {len(records)}"

part13_records = [
    {
        "nr_skanu": 301,
        "obraz": "35_40_0_1_29_301_2069032.jpg",
        "pagina_folio": "fol. 146v",
        "data_rok": "1746",
        "osoby_i_podmioty": "Paul Berkowicz; Chana Berkowiczowa; Jakub Moskowicz; Moszek Abramowicz; Jakub Manuszewicz [? / Monuszewicz]; Rechna [? / Rechla] (żona Jakuba); Szmul Eliaszowicz (sąsiad w bóżnicy); Nawsel Leyzorowicz (sąsiad w bóżnicy); Leybuś Wulwowicz (sąsiad w bóżnicy); Wulw Faywlowicz [?] (sąsiad); Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Jan Morel (ławnik); Maciej Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [?] (sługa miejski)",
        "kategoria": "Sprzedaż placów i ławek (700 złp)",
        "opis_sprawy": "Dokończenie sprzedaży półtora placu (Kondrowskiego i Muszyńskiego, od drogi w zatyłki po dom Wulwa Faywlowicza [?]) oraz dwóch ławek w bóżnicy (męskiej między Szmulem Eliaszowiczem a Nawselem Leyzorowiczem oraz białogłowskiej między Leybusiem Wulwowiczem a starszymi) przez Paula Berkowicza z Chaną, Jakuba Moskowicza i Moszka Abramowicza — Jakubowi Manuszewiczowi [?] i Rechnie [?] za 700 złp (intromisja: burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz; ławnicy Jan Morel, Maciej Laszkowicz; pisarz Andrzej Sadowski; sługa Wojciech Pitar [?]).",
        "kwoty_i_podatki": "700 złp (cena półtora placu i 2 ławek w bóżnicy)",
        "transkrypcja": """tako iako zdawna Ocerklowane są przedali dali darowali y Wiecznie rezygnowa-
li Starozakonnemu Jakubowi Manuszewiczowi [? / Monuszewiczowi] y Rechnie Małżonce Jego tak ich
Sukcessorom. Do tegoż Placu Kondrowskiego pomieniony Paul Berkowicz y z Cha-
ną Małżonką Swoią temuż pomienionemu Jakubowi Manuszewiczowi [?] y ich
Sukcessorom przedali dwie Ławki w Boznicy tak w Męskiey iako y Białogłowskiey
Szkole za Summę tak Placów półtora iako y Ławek dwoch Złotych Polskich Siedm-
set monety y liczby w Koronie idącey w każdy Złoty rachując po groszy Trzy-
dzieści gotowych Skutecznie y rzetelnie odliczonych pieniędzy z których
Odebranych y rzetelnie odliczonych pieniędzy kwituią pomienionych Kupców
Małżonków y ich Sukcessorów Swoiemi y Sukcessorów Swoich Wszystkich Imio-
nami y Wolnemi Czynią Wiecznemi Czasy. Nic Sobie Prawa ani Dziedzictwa
do tego Gruntu albo rzeczy do Półtora placów ani Sukcessorom Swoim tudzież
y do Ławek niezostawuiąc ale na pomienionych Kupców Swoich Mał-
żonków y ich Sukcessorów wlewaiąc Zaraz im ex nunc realney Intromissyey
y Spokoyney Possessyey pozwalaiąc Których Półtora Placu y Ławek dwoch
mocni będą przerzeczeni Kupcy Małżonkowie y ich Sukcessorowie za-
żywać przedać dać darować y na swoy pożytek iaki będą chcieli obra-
cać bez żadney przeszkody rożnych Osób. Submittuią się też pomienie-
ni Wszyscy Przedawcy Kupca Swego Od Wszelakich Impetycyey Według Pra-
wa Maydeburskiego ile tego będzie potrzeba Oswobodzać bronić y zastę-
pować Te zaś Ławki w takowym położeniu są w Męskiey Szkole na półtna
Między Ławkami z iedney Niewiernego Szmula Eliaszowicza z drugiey Stro-
ny Nawsela Leyzorowicza. W Białogłowskiey zaś Szkole wchodząc do
Szkoły na prawey Stronie między Ławkami z iedney Leybusiowey Wulwo-
wiczowey z drugiey Strony do starszych należącey. Placów zaś Półtora po-
czynają się od drogi Pospolitey z Rynku w Zatyłki ciągnącey się wszerz
do Domostwa Niewiernego Wulwa Faywlowicza [?] Do których Półtora
Placów Kondescendowali Sławetni Mężowie na Intromissyą Franci-
szek Potokowicz Antoni Jerzykowski Grzegorz Pilaszkiewicz Bur-
mistrze krasniccy Jan Morel Maciey Laszkowicz Ławnicy Andrzej
Sadowski Pisarz którzy Według Prawa Maydeburskiego po Trzy kroć
Obwoławszy przez Opatrznego Woyciecha Pitara [?] Sługę Mieyskiego
pod Zieloną rozgą Oddali Quod Actis praesentibus Connotatum""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 302,
        "obraz": "35_40_0_1_29_302_2069009.jpg",
        "pagina_folio": "fol. 147r",
        "data_rok": "1722–1725",
        "osoby_i_podmioty": "Szymon Frankiewicz (prezydent); Andrzej Ignikowicz [? / Ignatowicz] (szafarz); Adam Głowacki (szafarz); Jakub Giżyński (prezydent); Antoni Mrozowski (szafarz)",
        "kategoria": "Regestr składek i pogłównego (1722–1725)",
        "opis_sprawy": "Rejestr składek uchwalonych do elekcji oraz pogłównego miasta Kraśnika z lat 1722–1725 (prezydenci Szymon Frankiewicz i Jakub Giżyński; szafarze Andrzej Ignikowicz [?], Adam Głowacki i Antoni Mrozowski): m.in. składki po 1003 zł 10 gr (XI 1722, XII 1723, XI 1724), po 602 zł (IV 1723, V 1724), 501 zł 20 gr (1725) oraz pogłówne marcowe i wrześniowe z lat 1723–1725 (448 zł 9 gr, 459 zł 29 gr, 470 zł 14 gr, 421 zł 25 gr, 429 zł 25 gr).",
        "kwoty_i_podatki": "1003 zł 10 gr; 602 zł; 501 zł 20 gr (składki); 421 zł 25 gr – 470 zł 14 gr (pogłówne)",
        "transkrypcja": """Regestr Składek Uchwalonych do Elekcyey w Roku 1722
y Pogłównego
Pierwsza Składka Uchwalona na                                        1003 | 10
  Za Prezydencyey P. Symona Frankiewicza w tymże Ro-
  ku ut Supra d. 24 Novembra Tę Składkę wybie-
  rali Szafarze Andrzey Ignikowicz [? / Ignatowicz] Adam Głowacki
Item Pogłównego w Marcu w Roku 1723 ciż Szafarze                 448 | 9
  wybierali Ignikowicz y Głowacki
Item Składka na Ultima Aprilis w Roku 1723                        602 | -
  Za Prezydencyey Sław. Jakuba Giżyńskiego tę Składkę
  ciż Szafarze wybierali Ignikowicz z Głowackim
Item Pogłówne Wrześniowe w tymże Roku 1723 wybierali             459 | 29
  ciż Szafarze Ignikowicz z Głowackim
Item Składka Uchwalona w Roku 1723 d. 6 Miesiąca Grudnia           1003 | 10
  Za P. S. Symona Frankiewicza Ciż wybierali Szafarze
Item Uchwalona Składka d. 6 Maia w Roku 1724 za Pre-
  zydencyey Sław. Jakuba Giżyńskiego Tę Składkę wy-
  bierali Antoni Mrozowski z Andrzeiem Ignikowiczem
Item w tymże Roku 1724 Pogłównego Marcowego                      470 | 14
Item także w tymże Roku 1724 Pogłównego Wrześniowego              421 | 25
  Te Oboie Pogłównego wybierali Andrzey Ignikowicz z Mrozowskim
Item Składka w tymże Roku 1724 d. 10 Listopada na zł               1003 | 10
  Za Prezydencyey P. Symona Frankiewicza
Roku 1725 Pogłównego Marcowego                                     429 | 25
Item Składka na zł 501 gr 20                                       501 | 20
  Za P. Jakuba Giżyńskiego""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 303,
        "obraz": "35_40_0_1_29_303_2068995.jpg",
        "pagina_folio": "fol. 147v",
        "data_rok": "1725 / 1747",
        "osoby_i_podmioty": "Adam Wilczyński (prezydent); Antoni Zanieski [? / Zalewski]; Elc Abramowicz [?] (sąsiad); Costek Abramowicz [?] (sąsiad); Mosiek Irskowicz [? / Ickowicz]; Szymon Frankiewicz (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Andrzej Sadowski (pisarz); Jędrzej Surowiak (sługa miejski)",
        "kategoria": "Regestr 1725 / Sprzedaż placu 1747",
        "opis_sprawy": "Dokończenie regestru podatkowego z 1725 r. (pogłówne wrześniowe 482 zł 2 gr oraz składka 1 XI 1725 r. za prezydencji Adama Wilczyńskiego 602 zł). Poniżej akt z piątku po św. Józefie 1747 r.: Antoni Zanieski [?] z żoną sprzedają plac pusty przy dworze smolarzowskim [?] (między Elcem Abramowiczem a Costkiem Abramowiczem) Mośkowi Irskowiczowi [?] za 35 złp (intromisja: burmistrzowie Szymon Frankiewicz, Grzegorz Pilaszkiewicz, pisarz Andrzej Sadowski, sługa Jędrzej Surowiak).",
        "kwoty_i_podatki": "482 zł 2 gr; 602 zł (regestr 1725); 35 złp (plac w 1747 r.)",
        "transkrypcja": """Item Pogłówne Uchwalone w Wrześniu Roku 1725                      482 | 2
Item Składka Uchwalona za Prezydencyey P. Adama Wil-
  czyńskiego d. 1 Listopada 1725 Roku na zł N°                     602 | -
Actum Crasnicii Coram Officio Advocatiali et
Scabinali Crasnicensi Feria Sexta post Festum
Sancti Josephi proxima 1747
Przed Urzędem y Aktami Ninieyszemi Wóytowskiemi y Ła-
wniczemi przysięgłemi krasnickiemi Oblicznie Stanąwszy
Ucciwy Antoni Zanieski [? / Zalewski] z Małżonką swoią Zdrowi
będąc na Ciele y Umyśle nieprzymuszeni ani żadnym błędem
uwiedzeni iaśnie jawnie dobrowolnie zeznali y Wyraźli-
wemi słowy wyznali iż maiąc swoy plac kupnym sposobem
nabyty przedali dali darowali y wiecznemi czasy rezygno-
wali Niewiernemu Mośkowi Irskowiczowi [? / Ickowiczowi] y Małżonce
iego dwaze smolarzowskie [?] przedali dali darowa-
li y wiecznemi czasy rezygnowali nic Sobie prawa nie
zostawuiąc ani Sukcessorom Swoim między miedzami
z iedney Strony domu niewiernego Elca Abramowicza [?] z dru-
giey strony Costka Abramowicza [?] leżący ze wszystkiem pra-
wem Pańskim y Dziedzictwem za Sumę Złotych Polskich 35
dali darowali y wiecznemi czasy rezygnowali z którego
odebrania y rzetelnego odliczenia pieniędzy pomienionych
kupców Swoich y Sukcessorów kwituią czasy wiecznemi
dopuszczaiąc im realney Urzędowey Intromissyey y spo-
koyney possessyey na którey Intromissyey byli Sławetni Mę-
żowie Symon Frankiewicz Grzegorz Pilaszkiewicz Burmistrze
Ławnicy Andrzej Sadowski Pisarz którzy Według Prawa po trzy kroć
obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę mieyskiego pod
zieloną rozgą oddali Co iest do Akt Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 304,
        "obraz": "35_40_0_1_29_304_2069071.jpg",
        "pagina_folio": "fol. 148r",
        "data_rok": "1731–1732",
        "osoby_i_podmioty": "Konwent Kraśnicki Kanoników Regularnych Lateraneńskich; ks. Stanisław Ziemowski (CRL); ks. Roman Lednicki (CRL)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1731–1732)",
        "opis_sprawy": "Początek wieloletniego rejestru oryginalnych kwitacji wyderkafowych Konwentu Kraśnickiego Kanoników Regularnych Lateraneńskich od sumy 1025 złp zasądzonej dekretem Trybunału Koronnego (71 zł 22 gr 2 szel. rocznie na Trzech Króli): wpis za rok 1731 (13 I 1731, podpis ks. Stanisław Ziemowski CRL) oraz za rok 1732 (2 I 1732, podpis ks. Roman Lednicki CRL).",
        "kwoty_i_podatki": "1025 złp (kapitał); 71 zł 22 gr 2 szel. (roczny wyderkaf)",
        "transkrypcja": """Kwity Konwentu Krasnickiego Kanoników Regularnych
Lateraneńskich od Summy Tysiąca Dwudziestu Pięciu
Złotych Polskich Dekretem Trybunalskim Koronnym przy-
sądzoney, na Ninieyszych Kartach z Kwitacyami co Ro-
cznemi Wyrażone y Wypisane porządkiem niżey położony
w ten Sposób
Roku Tysiącznego Siedmsetnego Trzydziestego Pierwszego
dnia Trzynastego Stycznia Zeznaię tym skryptem mo-
im że mi się od Summy Tysiąca Dwudziestu Pięciu Zło-
tych Polskich przez Urząd Krasnickiego Miasta Zadosyć
Stało z czego pomieniony Urząd kwituię
X. Stanisław Ziemowski
C. R. L. P. K. R.
Naiprzód Ręką moią żem Odebrał Wyderkaff należą-
cy za Rok Tysiączny Siedmsetny Trzydziesty Drugi
od Ich Mci Panów Burmistrzów Miasta Krasnika należą-
cy na Dzień Trzech Królów od roczney Summy Tysiąca
Dwudziestu Pięciu Złotych Polskich Siedmdziesiąt y
Jeden groszy Dwadzieścia Dwa Szelągów Dwa z którego
Odebrania za tenże Rok Ich Mciów Panów Burmi-
strzów kwituię co stwierdzamy rękoma Własnemi Roku
Pańskiego Tysiącznego Siedmsetnego Trzydziestego Dru-
giego Dnia drugiego Stycznia
X. Roman Lednicki
C. R. L.""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 305,
        "obraz": "35_40_0_1_29_305_2068911.jpg",
        "pagina_folio": "fol. 148v",
        "data_rok": "1733–1736",
        "osoby_i_podmioty": "ks. Wojciech Forzuński [? / Porzyński] (CRL); ks. Marcin Kraszyński (CRL); ks. Józef Pałkowski (CRL); ks. Melani Kordacki (CRL, proboszcz)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1733–1736)",
        "opis_sprawy": "Kontynuacja oryginalnych kwitacji wyderkafowych Konwentu Kraśnickiego (71 zł 22 gr 2 szel. od 1025 złp na Trzech Króli): za rok 1733 (podpis ks. Wojciech Forzuński [?] CRL), za rok 1734 (podpis ks. Marcin Kraszyński CRL), za rok 1735 (podpis ks. Józef Pałkowski CRL) oraz początek kwitacji za rok 1736 (od mieszczan i Żydów kraśnickich).",
        "kwoty_i_podatki": "71 zł 22 gr 2 szel. rocznie (za lata 1733, 1734, 1735, 1736) od 1025 złp",
        "transkrypcja": """Roku Tysiącznego Siedmsetnego Trzydziestego Trzeciego pro
Festo Trium Regum Odebraliśmy Złotych Siedmdziesiąt
y ieden y groszy 22 Szelągów 2 od Summy Tysiąca Dwu-
dziestu Złotych pięciu od Miasta Krasnika pro Anno ut
Supra na co się podpisuiemy
X. Woyciech Forzuński [? / Porzyński]
C. R. L.
Roku Tysiącznego Siedmsetnego Trzydziestego Czwartego
pro Festo Trium Regum Odebraliśmy Złotych Siedmdzie-
siąt y Jeden groszy 22 Szelągów 2 od Summy Tysiąca Dwu-
dziestu Złotych pięci od Miasta Krasnika pro A° ut Su-
pra na co się podpisuiemy
X. Marcin Kraszyński C. R. L.
Za Rok Tysiączny Siedmsetny Trzydziesty Piąty Odebra-
liśmy Wyderkaf z Miasta Krasnika od Katolików należący
za Swięto Trzech Królów Złotych Polskich Siedmdziesiąt
Jeden y gr 22 Szelągów 2 od Summy 1025 Złotych na
co się podpisuię X. Józef Pałkowski C. R. L.
Za Rok Tysiączny Siedmsetny Szósty, Odebrałem z Cyrkum-
ferencyi Miasta Krasnickiego, to iest iak od Sławetnych
Ich Mciów Panów Burmistrzów, tak też y od Niewiernych
Żydów niektórych należących do tegoż Wyderkauffu
w tymże Mieście Obywatelów, od Summy to iest 1025 Zło-
tych Polskich Wyderkaufu za Rok wzwyż pomieniony""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 306,
        "obraz": "35_40_0_1_29_306_2068957.jpg",
        "pagina_folio": "fol. 149r",
        "data_rok": "1736–1739",
        "osoby_i_podmioty": "ks. Melani Kordacki (CRL, proboszcz kraśnicki); ks. Patrycyusz Procewicz (prałat generalny, doktor teologii)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1736–1739)",
        "opis_sprawy": "Dokończenie kwitacji wyderkafowej za rok 1736 (ks. Melani Kordacki CRL proboszcz kraśnicki) z adnotacją z dekretu wizytacyjnego z 30 VI 1736 r. prałata generalnego ks. Patrycyusza Procewicza, nakazującego odbieranie wyderkafu wyłącznie przez proboszcza z coroczną kwitacją. Poniżej trzy kolejne własnoręczne kwitacje ks. Melaniego Kordackiego za lata 1737, 1738 i 1739.",
        "kwoty_i_podatki": "71 zł 22 gr 2 szel. (za lata 1736–1739)",
        "transkrypcja": """to iest 1736 Złotych Siedmdziesiąt Jeden y groszy 22 Szelągów
2. Z czego zupełnią własną kwituię ręką.
X. Melani Kordacki CRL Proboszcz kras.
Przy którey kwitacyi dla lepszej napotym wiadomości za-
cytuię y wyrażam Dekret Wielmożnego IMCi Xię-
dza Patrycyusza Procewicza Świętej Theologii Doktora
Prałata Generalnego do konwentów całey
tey Polski, także też y wielkiego Xięstwa Litewskiego
z Wszelką zwierzchnością należącego. Iż napotym y od tego
Roku, to iest 1736, Nie ma bydź nigdy wzwyż pomie-
niony Wyderkaff przez Rezydujących Xięży odbiera-
ny, ale od samego X. Proboszcza, iak teraz, tak y na-
potym będącego, z zupełną co rocznie kwitacyą uspo-
kaiany na co iest karta tey Reformy w Konwencie Kra-
snickim w ręku Wielmożnego Prałata IMCi wyraźnemi
słowy Jego zostawiona Sub Anno 1736 Die 30 Mens. Junii
Puncto 7 eiusdem Reformationis
Ja niżej podpisany znam tym skryptem moim że mi
się za Rok 1737 w Wyderkaffie z Miasta Krasnika
należącym zadosyć stało na co własney ręki podpis
X. Melani Kordacki CRL Proboszcz
Konwentu krasnickiego mpp
Ja niżej podpisany znam tym skryptem moim że mi się
stało zadosyć za Rok 1738 w Wyderkaffie z Miasta
Krasnika należącym zadosyć stało się na co Własney
czynię podpis ręką własną
X. Melani Kordacki CRL Prob.
Konwentu krasnickiego
Za rok 1739 oddało miasto wyderkaff Konwentowi
Krasnickiemu z czego kwituię
X. M. Kordacki CRL mpp""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 307,
        "obraz": "35_40_0_1_29_307_2069061.jpg",
        "pagina_folio": "fol. 149v",
        "data_rok": "1740–1746",
        "osoby_i_podmioty": "ks. Melani Kordacki (proboszcz); ks. Tomasz Banaszowski [Banaszewski] (CRL, proboszcz kraśnicki)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1740–1746)",
        "opis_sprawy": "Dalszy ciąg kwitacji wyderkafowych Konwentu Kraśnickiego: za rok 1740 (podpis ks. Melani Kordacki) oraz seria kwitacji po 71 zł 25 gr 2 szel. za lata 1741 (5 I 1742), 1742 (2 I 1743), 1744 (10 II 1745) i 1745 (7 II 1746) z własnoręcznymi podpisami proboszcza ks. Tomasza Banaszowskiego [Banasiewskiego / Banaszewskiego] CRL.",
        "kwoty_i_podatki": "71 zł 25 gr 2 szel. rocznie (za lata 1741, 1742, 1744, 1745)",
        "transkrypcja": """Daię swiadectwo niniejszym podpisem ręki moiey iż Urząd Kra-
snicki miasta uspokoił Konwent za rok Tysiąc siedmsetny
Czterdziesty z którego uspokoienia kwituię 1741
X. M. Kordacki Proboszcz Krasnicki mpp
1742. Dnia 5ta Januarii Odebrałem od Urzędu Miasta Krasnika Wyderkaff
należący do Konwentu za rok przeszły 1741. Złotych
Polskich 71 gr 25 Szelągów No 2. Z którey Satysfakcyi Zupeł-
ney kwituiąc podpisuię się X. w Konwencie Dnia y Roku iako wyżey
X. Tomasz Banasiewski [Banaszowski] Can. Reg.
Lat. Proboszcz Krasnicki
1743. D. 2. Jan. Odebrałem od Urzędu Miasta Krasnika
Wyderkaff za Rok 1742. fl. No 71 gr 25 szelągów
2. na co podpisuię się X. T. Banasiewski
C. R. L.
1745 d. 10 Februarii Odebrałem od Miasta Krasnickiego Wy-
derkaff należący się do Konwentu Canonic. Reg. Latt.
a to za Rok ieden skończony Ultima Xbris Ano pre-
terito 1744. In Summa fl. 71 gr 25 sz. 2 z którego Ode-
brania kwituiąc podpisuię się w Konwencie
X. Tomasz Banaszewski C. R. L.
Proboszcz Krasnicki
Ao Dni 1746. d. 7 Februarii niżej
podpisany za ten skrypt oświadczam iż odebrałem od Miasta
Krasnika Wyderkaff zapisany do Konwentu Krasnickiego Can. Reg.
Latt. za Rok przeszły 1745. Ratkę SS. Trzech Królów
i włożoną In Anno 6. z którey satysfakcyi kwituiąc
podpisuię się d. ut supra X. T. Banaszewski C. R. L.
Proboszcz Krasnicki""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 308,
        "obraz": "35_40_0_1_29_308_2069056.jpg",
        "pagina_folio": "fol. 150r",
        "data_rok": "1746–1749",
        "osoby_i_podmioty": "ks. Tomasz Banaszowski [Banaszewski] (CRL, proboszcz); ks. Melani Malczewski (CRL, proboszcz kraśnicki); Bractwo Imienia Jezus i Różańcowe",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1746–1749)",
        "opis_sprawy": "Kontynuacja kwitacji wyderkafowych: 2 VIII 1746 r. kwit ks. T. Banaszowskiego za 4 lata wyderkafu dla Bractwa Imienia Jezus (po 14 zł) oraz coroczne kwitacje z 1025 złp po 71 zł 25 gr (w tym 14 zł dla Bractwa Różańcowego) z lat 1747 (2 I), 1748 (6 I) i 1749 (21 I) podpisane przez proboszcza ks. Melaniego Malczewskiego CRL.",
        "kwoty_i_podatki": "14 zł rocznie (Bractwo Imienia Jezus / Różańcowe); 71 zł 25 gr 1 szel. (1747–1749)",
        "transkrypcja": """1746 d. 2 Augusti Wyderkaff należący do Brac-
twa Imienia Jezus w Kościele Krasnickim należący
z Czynszu miasta Krasnika za lat 4 po fl 14 odebrałem
salvo repetendi od kogoby to być należało na co
kwit mam y podpisuię się X. T. Banaszewski C. R. L.
P. Krasnicki mpp
Roku 1747. Dnia 2 Mca Stycznia Odebrałem przez Ręce Panów Bur-
mistrzów Miasta Krasnika Wyderkaf Kościołowi Krasnickiemu
należący od Summy Tysiąca y dwudziestu Pięciu Złt. Polskich
Summy Złt. Pol. Siedemdziesiąt y jeden groszy dwadzieścia y pięć
to iest za Rok przeszły Tysiącny Siedmsetny Czterdziesty
Szósty a Ratkę przypadaiącą na Trzech Królów w tymże Roku ut
Supra 1747. Z których odebranych kwituiąc y z tey Summy za-
raz potrącaiąc y oddaiąc do Bractwa należące Złt. Pol. Czterna-
ście na co ten dokument z Kart podpisuię
X. Melani Malczewski CRLatt. Proboszcz Krasnicki mpp
Roku 1748. Dnia 6 Stycznia Odebrałem przez Ręce Panów Burmistrzów
Miasta Krasnika Wyderkaf Kościołowi y Konwentowi Krasnickiemu
należący od Summy Złt. Pol. Tysiąca Dwudziestu Pięciu Złt. Polskich
Siedemdziesiąt y jeden gr 25 a to za Rok przeszły 1747 Ratkę przy-
padaiącą na Trzy Króle z których odebranych kwituiąc y z tey Summy
należące do Bractwa Różańca Swiętego Złt. Pol. Czternaście potrącaiąc
y P. Podskarbiemu oddaię y Ręką własną podpisuię
X. Melani Malczewski CRLatt. Proboszcz Krasnicki
Roku 1749. Dnia 21 Stycznia Odebrałem przez Ręce Panów Burmistrzów
Miasta Krasnika Wyderkaf Kościołowi y Konwentowi Krasnickiemu na-
leżący od Summy Złt. Pol. Tysiąca Dwudziestu Pięciu Złt. Pol. Siedemdzie-
siąt y jeden gr 25 Szel. 1 a to za Rok przeszły 1748 Ratkę na Trzech
Królów przypadaiącą. Z których odebranych kwituię potrąciwszy z tego Wy-
derkafu do Bractwa Różańca Swiętego Złt. Pol. Czternaście które za-
raz do rąk Panu Podskarbiemu oddałem. Na co dla lepszej wiary Ręką
własną podpisuię X. Melani Malczewski CRLatt. Proboszcz Krasnicki mpp""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 309,
        "obraz": "35_40_0_1_29_309_2068945.jpg",
        "pagina_folio": "fol. 150v",
        "data_rok": "1750–1754",
        "osoby_i_podmioty": "ks. Melani Malczewski (CRL, proboszcz kraśnicki)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1750–1754)",
        "opis_sprawy": "Kontynuacja serii kwitacji proboszcza ks. Melaniego Malczewskiego za lata 1750 (19 I), 1751 (19 I), 1752 (14 I), 1753 (12 I) i 1754 (20 I) od sumy 1025 złp po 71 zł 25 gr 1 szel. rocznie (z potrąceniem 14 zł dla Bractwa Różańcowego).",
        "kwoty_i_podatki": "71 zł 25 gr 1 szel. rocznie (w tym 14 zł dla Bractwa; lata 1750–1754)",
        "transkrypcja": """Roku 1750 Dnia 19go Mca Stycznia Oddali Panowie Burmistrzowie Miasta
Krasnickiego Wyderkaf do Kościoła y Konwentu Krasnickiego należący
od Summy Złt. Polskich 1025 Złt. Pol. 71 gr 25 sz 1 a to za Rok prze-
szły 1749 na Trzy Króle przypadaiącą Z którego odebranego kwi-
tuiąc potrącaiący z tego Wyderkafu do Bractwa Różańca Swiętego Złt. Pol-
skich Czternaście które zaraz do rąk Pana Podskarbiego oddałem
na co się dla lepszej wiary Ręką własną podpisuię
X. Melani Malczewski CRLatt. Proboszcz Krasnicki
Roku 1751 Dnia 19 Mca Stycznia Wypłacili Panowie Burmistrzowie
Miasta Krasnickiego Wyderkaf do Kościoła y Konwentu Krasnickiego nale-
żący od Summy Kapitalney Złt. Pol. N° 1025 Złt. Polskich 71 gr 25 sz 1
a to za Rok przeszły 1750 Ratkę na Trzy Króle przypadaiącą. Z którey
Summy y Ratky Wypłaconey y do rąk Pana Podskarbiego Bractwa Różań-
ca Swiętego oddałem Wyderkaff Złt. Pol. Czternaście z czego Kwituię
y na to się Ręką własną podpisuię X. Melani Malczewski CRL Prob. Kras.
Roku 1752 Dnia 14 Mca Stycznia Wypłacili Panowie
Burmistrzowie Miasta Krasnika Wyderkaff do Kościoła
y Konwentu Krasnickiego należący od Summy Kapitalney
ut supra wyrażoney Złt. Pol. 71 gr 25 sz 1 Ratkę na
Swięto Trzech Królów przypadaiącą Z którey Summy
zaraz zapłaciłem do Bractwa Różańca Swiętego Złt.
Pol. Czternaście y na to się podpisuię
X. Melani Malczewski CRL Prob. Kras.
Roku 1753 Dnia 12 Mca Stycznia Wypłacili Sławetni Panowie
Burmistrze Miasta Krasnika Wyderkaff do Kościoła y Konwentu
Krasnickiego należący od Summy Kapitalney ut supra wyrażoney
Złt. Pol. 71 gr 25 szel. 1 Ratkę na SS. Trzech Królów przy-
padaiącą. Z którego wypłacenia kwituię y na to się podpisuię
X. Melani Malczewski Prob. Kras.
Roku 1754 Dnia 20 Mca Stycznia Wypłacili Sławetni Panowie
Burmistrze Miasta Krasnika Wyderkaff do Kościoła należący od
Summy Kapitalney wyżey wyrażoney Złt. Pol. 71 gr 25 sz 1 Ratkę
na Trzech Królów przypadaiącą potrąciwszy do Bractwa Złt.
Pol. 14 na co się podpisuię X. Melani Malczewski CRL Prob. Kras.""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 310,
        "obraz": "35_40_0_1_29_310_2068933.jpg",
        "pagina_folio": "fol. 151r",
        "data_rok": "1755–1762",
        "osoby_i_podmioty": "ks. Melani Malczewski (proboszcz / przeor nieświeski [?]); ks. Bernard Krzykowski (proboszcz kraśnicki)",
        "kategoria": "Kwitacje wyderkafowe Konwentu (1755–1762)",
        "opis_sprawy": "Ostatnie wpisy w serii kwitacji konwentu kraśnickiego z lat 1755–1762 (dowód ciągłego dopisywania kwitacji na końcu księgi aż do 1762 r.): kwitacje za 1755 (72 zł), 1756 i 1757 (ks. Melani Malczewski, z adnotacją o dwóch latach zaległości z powodu choroby poprzednika) oraz kwitacje za 1760 (9 I), 1761 (29 I) i 1762 (24 I) po 71 zł 25 gr 1 szel., podpisane przez nowego proboszcza ks. Bernarda Krzykowskiego.",
        "kwoty_i_podatki": "72 zł (1755); 71 zł 25 gr 1 szel. (1756–1762)",
        "transkrypcja": """Roku 1755 Dnia 20go Mca Stycznia Wypłacili Sławetni Pano-
wie Burmistrze Miasta Krasnickiego Wyderkaf do Kościoła
y Konwentu Krasnickiego należący Złt. Pol. 72 Ratkę na Swię-
to Trzech Królów przypadaiącą potrąciwszy do Bractwa
Różańca Swiętego Złt. Pol. 14 na co się podpisuię
M. Malczewski Prob. Kras.
Roku 1756 Dnia 8 Miesiąca Stycznia Wypłacili Sławetni
Panowie Burmistrze Miasta Krasnickiego Wyderkaf do Kościoła
y Konwentu Krasnickiego należącego Złotych Polskich N° 71
groszy 25 szel. 1 Ratkę na Swięto Trzech Królów przypadaiącą po-
trąciwszy do Bractwa Różańca Swiętego Złotych Polskich N° 14 czternaście
na co w niebytności J. X. Proboszcza podpisuię się
X. M. Malczewski Prior Nieśw. [?]
Roku 1757 Dnia 4 Mca Stycznia Wypłacili Sławetni Panowie
Burmistrze Miasta Krasnickiego Wyderkaf do Kościoła y Kon-
wentu Krasnickiego należący Złt. Pol. 71 gr 25 sz 1 Z czego
kwituię y ręką własną podpisuię X. Melani Malczewski
NB. za dwa Roki niepłacone dla słabości J. X. Proboszcza
Antecessora mego oddany wyderkaff bez kwitu
Roku 1760 Dnia 9 Miesiąca Stycznia wypłacili
Panowie Burmistrzowie Miasta Krasnickiego Wyder-
kafu do Kościoła y Konwentu Krasnickiego należącego
Złotych Polskich 71 groszy 25 szel. 1 z czego się kwituie
X. Bernard Krzykowski
Proboszcz Krasnicki
Roku 1761 Dnia 29 Miesiąca Stycznia wypłacili
Panowie Burmistrzowie Miasta Krasnika Wyderkafu
do Kościoła y Konwentu Krasnickiego należącego
Złotych Polskich N° 71 groszy 25 szel. 1 na co
dla lepszej wiary y pewności podpisuię się
X. Bernard Krzykowski
Proboszcz Krasnicki
Roku 1762 Dnia 24 Miesiąca Stycznia
Wypłacili Panowie Burmistrze Miasta Krasnika
Wyderkafu do Kościoła y Konwentu Ichmościów XX
Kanoników Regularnych Lateraneńskich należącego
Złotych Polskich N° 71 groszy 25 szel. 1 dico siedemdzie-
siąt jeden groszy dwadzieścia pięć szeląg ieden na co się podpisuię
X. Bernard Krzykowski Proboszcz""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 311,
        "obraz": "35_40_0_1_29_311_2069084.jpg",
        "pagina_folio": "fol. 151v",
        "data_rok": "1749",
        "osoby_i_podmioty": "Katarzyna z Pilaszkiewiczów Radziwiłowa; Szymon Marszałek (wójt); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Biegaj (burmistrz); Andrzej Sadowski (pisarz); ks. Józef Szymkowski (przeor i promotor Różańca); Jan Szubartowski (ławnik); Dominik Frankiewicz (organista kraśnicki); Szymon Brzozowski [? / Brzezowski]; Joanna Kępina (pasierbica)",
        "kategoria": "Testament Katarzyny Radziwiłowej (1749)",
        "opis_sprawy": "Powrót do akt z 1749 r. (piątek przed Niedzielą Przewodnią): testament chorej Katarzyny z Pilaszkiewiczów Radziwiłowej w obecności deputowanych przez wójta Szymona Marszałka: burmistrzów Grzegorza Pilaszkiewicza i Mikołaja Biegaja, pisarza Andrzeja Sadowskiego, przeora ks. Józefa Szymkowskiego, ławnika Jana Szubartowskiego oraz organisty Dominika Frankiewicza. Na pogrzeb w kościele kraśnickim przeznacza niwkę Chmarowiczowską na Podlesiu, sprzedaną Mikołajowi Biegajowi za 100 zł (30 zł dla Szymona Brzozowskiego [?], 70 zł na pogrzeb oraz wykup zielonej spódnicy z zastawu u Żydów za 6 zł dla Bractwa); domek z gruntem i ruchomościami leguje pasierbicy Joannie Kępinej (winnej jej 10 zł).",
        "kwoty_i_podatki": "100 zł (niwka Chmarowiczowska: 30 zł Brzozowskiemu + 70 zł na pogrzeb); 6 zł (wykup spódnicy); 10 zł (dług Joanny Kępinej)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria
Sexta ante Dominicam Conductus Proxima Anno Domini 1749
Na Instancyą Ucciwey Katarzyny de gente Pilaszkiewiczówny Radzi-
wiłowey w Słabości Zdrowia zostaiącey byli deputowani z ramienia
Zacnie Sławetnego Pana Symona Marszałka Wóyta krasnickiego
Grzegorz Pilaszkiewicz, Mikołay Biegay Burmistrze krasniccy
Andrzey Sadowski Pisarz. I powtórnie przy bytności IMCi Xię-
dza Józefa Szymkowskiego Przeora Konwentu Krasnickiego y Pro-
motora Bractwa Różańca Swiętego y przy bytności Sławetnego Ja-
na Szubartowskiego Ławnika Krasnickiego y Dominika Frankiewi-
cza Organisty Krasnickiego, pomieniona Katarzyna Radziwiło-
wa przy wyżey Wyrażonych Ich Mościach takową Dyspozycyą uczy-
niła. Ja Katarzyna Radziwiłowa w Słabości Zdrowia zostaiąca ale
na Umyśle Zdrowa spodziewaiąc się według Wyroku Bożkiego
śmierci ponieważ kto się rodzi umierać musi taką duszy y Ciała mego
grzesznego czynię Dyspozycyą. Naprzód ieżeliby Wola Boga Nay-
wyższego ta była abym się z tym Swiatem rozstała Duszę moię Oddaię
w Ręce Stwórcy moiego Boga w Troycy Jedynym, iż w tym się Oświad-
czam że prawdziwą Katoliczką w Wierze Swiętey Rzymskiey y żyć
y umierać pragnę. I gdy umrę Ciało moie ma bydź pochowane w
Kościele Krasnickim. A pogrzeb grzesznych Kości moich ma spra-
wić Według Obrządku Kościoła Swiętego Katolickiego Sławetny Mi-
kołay Biegay Burmistrz Krasnicki z Niwki Chmarowiczowskiey
na Przedmieściu Podlesiu leżącey którą mu za Złotych Sto przeda-
łam Wiecznemi Czasy z tychże Stu Złotych ma Oddać Złotych
Trzydzieści Symonowi Brzozowskiemu [? / Brzezowskiemu], a Złotych Siedmdziesiąt na
pogrzeb. Item z tych Siedmdziesiąt Złotych ma wykupić spódni-
czkę Kromrasową Zieloną która iest w Zastawie u Żydów w Złotych
Sześciu krom prowizyey y tę spódniczkę na potrzebę Bractwa Obró-
cić. Domek zaś móy który postawiłam moim kosztem ten Domek
y z gruntem na którym stoi leguię y Oddaię Wiecznemi Czasy ko-
chaney moiey Pasierbicy Joannie Kępiney a z tey racyey żem iey
winna Złotych Dziesięć, Ieyże leguię Wszystkie ruchomości Chusty""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 312,
        "obraz": "35_40_0_1_29_312_2069048.jpg",
        "pagina_folio": "fol. 152r",
        "data_rok": "1749",
        "osoby_i_podmioty": "Katarzyna z Pilaszkiewiczów Radziwiłowa; Pani Chmarowiczowa (wujna); Andrzej Sadowski (pisarz, sąsiad); Stachowicz (sąsiad); Jędrzej Kępa; Joanna z Wilgockich (żona Jędrzeja Kępy, pasierbica); Antoni Wilgocki (nieboszczyk ojciec Joanny); Grzegorz Pilaszkiewicz (burmistrz); Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Mikołaj Biegaj (burmistrz); Maciej Laszkowicz (ławnik); Antoni Tokarczyk (ławnik); Michał Grymuza (ławnik); Jędrzej Surowiak (sługa miejski); Szymon Marszałek (wójt)",
        "kategoria": "Testament / Intromisja domu po Radziwiłowej",
        "opis_sprawy": "Dokończenie testamentu Katarzyny Radziwiłowej (pozwolenie wujnie Chmarowiczowej na sadek). Poniżej akt z wtorku po Niedzieli Przewodniej 1749 r.: intromisja do domku i ogródka za Bramą Krakowską (między sadami Andrzeja Sadowskiego i Stachowicza) po zmarłej Katarzynie Radziwiłowej dla Jędrzeja Kępy i Joanny z Wilgockich (z fundacją 30 Mszy św. za duszę zmarłej, jej rodziców oraz ojca Joanny Antoniego Wilgockiego; burmistrzowie Grzegorz Pilaszkiewicz, Franciszek Potokowicz, Antoni Jerzykowski, Mikołaj Biegaj; ławnicy Maciej Laszkowicz, Antoni Tokarczyk, Michał Grymuza; pisarz Andrzej Sadowski; sługa Jędrzej Surowiak). Poniżej początek wpisu sprzedaży niwki Chmarowiczowskiej.",
        "kwoty_i_podatki": "10 zł (przypisane testamentem); stypendium za 30 Mszy św.",
        "transkrypcja": """y pościelkę Obliguiąc ią aby na Duszę moię y Rodziców moich y Oyca Swoiego
pamiętała y dobrze Według możności Swoiey uczyniła. Pani Chma-
rowiczowey Wuince moiey dozwalam że Wolno czynić z Sadkiem czy
przedać czyli na Śmierć Swoią zatrzymać. Na to Wszystko co iest Wyżey
Wyrażono iako pisać nieumiejętna Kładę Znak Krzyża Swiętego +
Katarzyna z Pilaszkiewiczów Radziwiłowa
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia
post Dominicam Conductus Proxima Anno Domini 1749
Intromissya do Domku y Ogródka za Bramą Krakowską między Mie-
dzami z iedney Sławetnego Andrzeia Sadowskiego Sadu z drugiey
Strony Stachowiczowskiego Sadu Od Nieboszki Katarzyny de gen-
te Pilaszkiewiczówny Radziwiłowey Testamentem Ucciwemu
Jędrzeiowi Kępie y Joannie de gente Wilgockiey Małżonce iego
a Pasierbicy pomienioney Katarzyny Radziwiłowey Wiecznemi Cza-
sy zapisanego. Na którym Domku pomieniona Joanna Kępina Te-
stamentem przyznała dwadzieścia [popr. na dziesięć] Złotych Dziesięć, do tego czyniąc za-
dosyć Obligacyey w Testamencie Wyrażoney ażeby za Duszę Ka-
tarzyny Radziwiłowey y Rodziców iey y Oyca Swoiego Antonie-
go Wilgockiego dobrze uczyniła Zaczem przy Intromissyey dali
Ich Mościom Xięży na Trzydzieści Mszy Swiętych które Obli-
gowali Ich Mość Xięża odprawić. Na teyże Intromissyey byli
Sławetni Mężowie Grzegorz Pilaszkiewicz Franciszek Potokowicz
Antoni Jerzykowski Mikołay Biegay Burmistrze krasniccy Ma-
ciey Laszkowicz Antoni Tokarczyk Michał Grymuza Ła-
wnicy Andrzej Sadowski Pisarz którzy Według Prawa May-
deburskiego po trzy kroć Obwoławszy przez Opatrznego Jędrze-
ia Surowiaka Sługę przysięgłego Mieyskiego pod Zieloną rozgą
Oddali. Co iest do Akt Ninieyszych Zapisano
Sub Eodem Actu
Na Instancyą Ucciwey Katarzyny de gente Pilaszkiewiczówny Radziwiłowey
Mieszczanki krasnickiey w Słabości Zdrowia zostaiącey byli deputowa-
ni z Ramienia Zacnie Sławetnego Pana Symona Marszałka Wóy-
ta Krasnickiego Sławetni Mężowie Grzegorz Pilaszkiewicz Miko-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 313,
        "obraz": "35_40_0_1_29_313_2068935.jpg",
        "pagina_folio": "fol. 152v",
        "data_rok": "1749",
        "osoby_i_podmioty": "Katarzyna z Pilaszkiewiczów Radziwiłowa; Mikołaj Biegaj (burmistrz); Maryanna Biegajowa (żona Mikołaja); Jan Szubartowski (ławnik); Grzegorz Pilaszkiewicz (burmistrz, brat stryjeczny); Jakub Zimniak (sąsiad); Szymon Brzozowski [? / Brzezowski]; Antoni Jerzykowski (burmistrz); Maciej Laszkowicz (ławnik); Antoni Tokarz (ławnik); Michał Grymuza (ławnik)",
        "kategoria": "Sprzedaż niwki Chmarowiczowskiej (100 zł)",
        "opis_sprawy": "Dokończenie sprzedaży niwki Chmarowiczowskiej na Podlesiu (między niwką Polakowską [?] a niwką Jakuba Zimniaka, od wygonu podleskiego po Warchołówkę) przez Katarzynę z Pilaszkiewiczów Radziwiłową (w obecności brata stryjecznego Grzegorza Pilaszkiewicza i ławnika Jana Szubartowskiego) Mikołajowi Biegajowi i Maryannie małżonkom za 100 zł (30 zł dla Szymona Brzozowskiego [?], 70 zł na pogrzeb, Msze św. i wykup spódniczki za 6 zł; intromisja: burmistrzowie Grzegorz Pilaszkiewicz, Antoni Jerzykowski; ławnicy Maciej Laszkowicz, Antoni Tokarz, Michał Grymuza; pisarz Andrzej Sadowski).",
        "kwoty_i_podatki": "100 zł (cena niwki Chmarowiczowskiej: 30 zł Brzozowskiemu + 70 zł na pogrzeb)",
        "transkrypcja": """łay Biegay Burmistrze Krasniccy Jan Szubartowski Ławnik która lubo
na Ciele Chora ale na Umyśle Zdrowa y przy dobrey reflexyey iaśnie
jawnie dobrowolnie zeznała y Wyraźliwemi Słowy Wyznała przy
bytności pomienionego Sławetnego Grzegorza Pilaszkiewicza Brata
Swoiego Stryiecznego. Iż Swą Własną Niwkę nazwaną Chmaro-
wiczowską po Nieboszczykach Rodzicach Iey y Oniey należącą nie
więcey tylko Złotych Trzydziestą Onerowaną na Przedmieściu Pod-
lesiu między miedzami z iedney Niwki Polakowskiey [?] z drugiey Stro-
ny Niwki U. Jakuba Zimniaka poczynaiącą się od Wygonu Podleskiego
a ciągnącą się po Warchołówkę ze Wszystkiem Prawem Państwem y Dzie-
dzictwem tak iako Ona Sama trzymała przedała darowała y Wieczne-
mi Czasy rezygnowała Sławetnemu Mikołaiowi Biegaiowi y Maryan-
nie Małżonce iego y Sukcessorom ich Za Summę Złotych Polskich
Sto Krom Kosztów w których ma Złotych dwadzieścia monety y liczby
w Koronie idącey w każdy Złoty rachuiąc po groszy Trzydzieści
Z tychże Stu Złotych pomieniony Mikołay Biegay ma Oddać dłu-
gu zaciągnionego na tęż Niwkę Sławetnemu Symonowi Brzozo-
wskiemu [? / Brzezowskiemu] Złotych Trzydzieści a Złotych Siedmdziesiąt ażeby na
pogrzeb y na Msze Swięte aby były Oddane y na Wykupno spódni-
czki która iest w Zastawie u Żydów w Złotych Sześciu krom prowizyey
Do którey to Niwki nic Sobie Prawa ani Dziedzictwa ani żadne-
mu Swemu Krewnemu niezostawuiąc ale na przerzeczonego Kupca
y iego Sukcessorów wlewaiąc. W którą to Niwkę tak przez się przedaną
taż Przedawczyna dopuszcza ex nunc Kupcowi Swemu realney Urzę-
dnie Intromissyey y Spokoynego używania podaie Którey to Niwki po-
mieniony Kupiec iako Swoiey Własney mocen będzie zażywać prze-
dać dać darować y na swoy pożytek iaki będzie chciał naylepszy Obra-
cać bez Wszelkiey przeszkody rożnych Osób tak poblizszych iako
y odległych Submittuie się też pomieniona Przedawczyna Kupca Swego
Od Wszelkiey Impetycyey ile tego będzie potrzeba Według Prawa Mayde-
burskiego bronić zastępować y Oswobodzać Na którey Intromissyey byli
Sławetni Mężowie Grzegorz Pilaszkiewicz Antoni Jerzykowski Bur. kras.
Maciey Laszkowicz Antoni Tokarz Michał Grymuza Ławnicy Andrzej""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 314,
        "obraz": "35_40_0_1_29_314_2069034.jpg",
        "pagina_folio": "fol. 153r",
        "data_rok": "1749",
        "osoby_i_podmioty": "Andrzej Sadowski (pisarz); Jędrzej Surowiak (sługa miejski); Stanisław Rodzenek (młodzian); Paweł Skalczyk (szwagier Stanisława); Maryanna Rodzenkowa (wdowa, chora matka); Jan Szubartowski (sąsiad); Wojciech Potokowicz (sąsiad); Szymon Brzozowski [? / Brzezowski]; Katarzyna Brzozowska (żona Szymona)",
        "kategoria": "Sprzedaż niwki na Górach (76 złp)",
        "opis_sprawy": "Dokończenie intromisji niwki Chmarowiczowskiej przez sługę Jędrzeja Surowiaka. Poniżej ostatni akt wpisany w księdze (środa po Niedzieli Przewodniej 1749 r.): Stanisław Rodzenek młodzian i szwagier jego Paweł Skalczyk, w imieniu chorej matki wdowy Maryanny Rodzenkowej, sprzedają niwkę na przedmieściu Górach (między ćwiercią Jana Szubartowskiego a niwką Wojciecha Potokowicza) Szymonowi Brzozowskiemu [?] i Katarzynie małżonkom za 76 złp.",
        "kwoty_i_podatki": "76 złp (cena niwki na Górach)",
        "transkrypcja": """Sadowski Pisarz którzy Według Prawa Maydeburskiego po trzy kroć Obwoła-
wszy przez Opatrznego Jędrzeia Surowiaka Sługę przysięgłego Krasnickiego
pod Zieloną rozgą Oddali Co iest do Akt Ninieyszych Zapisano
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria
Quarta post Dominicam Conductus Proxima Anno Domini 1749
Przed Urzędem y Aktami Ninieyszemi W. Ł. y Radzieckiemi przy-
sięgłemi Krasnickiemi personaliter Stanąwszy Ucciwi Stanisław Ro-
dzenek Młodzian y Paweł Skalczyk Szwagier iego Przedmieszczanie
Krasniccy Imieniem Maryanny Rodzenkowey wdowy Matki Swey w Sła-
bości Zdrowia zostaiącey Ciż pomienieni Zdrowi będąc na Ciele y
Umyśle nieprzymuszeni ani żadnym błędem uwiedzeni iaśnie
jawnie dobrowolnie zeznali y Wyznali Iż oni Swą Niwkę natural-
nym sposobem Onym należącą nikomu niezawiedzioną ani żadnym
długiem Onerowaną na Przedmieściu Górach Między Miedzami z iedney
Ćwierci Sławetnego Jana Szubartowskiego z drugiey Strony Niwki Sła-
wetnego Woyciecha Potokowicza ze Wszystkiem Prawem Państwem y
Dziedzictwem tak iako Oni trzymali y zażywali przedali dali daro-
wali y Wiecznemi Czasy rezygnowali Sławetnemu Symonowi Brzo-
zowskiemu [? / Brzezowskiemu] y Katarzynie Małżonce iego y ich Sukcessorom za Summę
Złotych Polskich Siedmdziesiąt Sześć monety y liczby w Koronie idą-
cey w każdy Złoty rachując po groszy Trzydzieści gotowych y rze-
telnie Odliczonych pieniędzy z których Odebrania pomienionego
Symona Brzozowskiego [?] Kupca Swego y iego Sukcessorów kwituią
y Wolnymi Czynią Wiecznemi Czasy nic Sobie Prawa ani Dziedzi-
ctwa ani Sukcessorom Swoim niezostawuiąc ale na przerzeczonego
Kupca y iego Sukcessorów wlewaiąc w którą to Niwkę tak przez się
przedaną Ciż Przedawcy dopuszczaią ex nunc Kupcowi Swemu re-
alney Urzędnie Intromissyey y w spokoyne używanie podaią Któ-
rey to Niwki pomieniony Kupiec iako Swoiey Własney mocen bę-
dzie zażywać przedać dać darować y na swoy pożytek iaki
będzie chciał naylepszy obracać bez Wszelkiey przeszkody ró-
żnych Osób Submittuią się też pomienieni Przedawcy Kupca Swego
od Wszelakiey Impetycyey rożnych Osób ile tego potrzeba będzie Według
Prawa Maydeburskiego bronić y oswobodzać Co iest do Akt Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 315,
        "obraz": "35_40_0_1_29_315_2068977.jpg",
        "pagina_folio": "fol. 153v",
        "data_rok": "1749",
        "osoby_i_podmioty": "Katarzyna z Pilaszkiewiczów Radziwiłowa (zmarła); Mikołaj Biegaj; Eliaszowa (Żydówka); ks. Józef Szymkowski (przeor CRL)",
        "kategoria": "Rachunek pogrzebu Radziwiłowej (70 zł)",
        "opis_sprawy": "Szczegółowy rachunek wydatków pogrzebowych Katarzyny Radziwiłowej z sumy 70 zł wypłaconej przez Mikołaja Biegaja za niwkę Chmarowiczowską: 1 zł chorej do rąk, 10 łokci płótna (4 zł 3 gr), 120 Mszy św. (24 zł), światło (12 zł 20 gr), dzwony (3 zł), kapiarze (1 zł 18 gr), pilnowanie ciała (2 zł), trumna (5 zł), jałmużna (2 zł), podwika i taśma (1 zł 8 gr), wykup spódniczki (6 zł 12 gr), dług Żydówce Eliaszowej (1 zł 5 gr), obiad ubogim (5 zł 24 gr) — łącznie dokładnie 70 zł. Podpis: ks. Józef Szymkowski przeor kanonik regularny lateraneński.",
        "kwoty_i_podatki": "1 zł + 4 zł 3 gr + 24 zł + 12 zł 20 gr + 3 zł + 1 zł 18 gr + 2 zł + 5 zł + 2 zł + 1 zł 8 gr + 6 zł 12 gr + 1 zł 5 gr + 5 zł 24 gr = 70 zł",
        "transkrypcja": """[Rachunek pogrzebu] z niwki nazwaney Chmarowiczowska
Katarzyny Radziwiłowey którą to niwkę kupił
Sławetny Mikołay Biegay
Do rąk w Chorobie leżącey Złoty ieden                    1 | -
Lnianego płótna łokci dziesięć Złt. Cztery gr. trzy     4 | 3
Ich Mciom Xięży za Msze Swięte sto Dwadzieścia [24 zł] 24 | -
Na Swiatło Zło: Dwanaście groszy dwadzieścia           12 | 20
Dzwony Złotych Trzy                                     3 | -
Kapiarzom Złoty ieden groszy Osmnaście                  1 | 18
Pilnującym Ciała Zło: dwa                               2 | -
Zrobienia trumny Złotych pięć                           5 | -
Jałmużny przy pogrzebie Złotych dwa                     2 | -
Podwikę za płótno y za tasmę Złoty ieden gr: ośm        1 | 8
Spódniczkę wykupując Zło: Sześć groszy dwanaście       6 | 12
Żydówce Eliaszowey długu Złoty ieden gr: pięć           1 | 5
Na Obiadu Ubogim Złotych pięć gr: Dwadzieścia cztery    5 | 24
Summa facit Wszystkiego Zło: Siedmdziesiąt             70 | -
Józef Szymkowski Przeor Kanonik Regularny Lateraneński
do Akt Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 316,
        "obraz": "35_40_0_1_29_316_2068980.jpg",
        "pagina_folio": "fol. 154r",
        "data_rok": "1827",
        "osoby_i_podmioty": "Feliks Dolinowski [? / Doliński] (Sąd Pokoju Powiatu Kraśnickiego)",
        "kategoria": "Atestacja urzędowa z 1827 r.",
        "opis_sprawy": "Końcowa atestacja zamknięcia księgi z dnia 14 lipca 1827 r. (nr 3076) sporządzona na polecenie Trybunału Cywilnego Województwa Lubelskiego przez Sąd Pokoju Powiatu Kraśnickiego (podpis Feliks Dolinowski [?] i okrągła pieczęć urzędowa): poświadczenie, że Księga nr 13 Miasta Kraśnika obejmuje donacje, rezygnacje, intromisje, elekcje, uniwersały, rezolucje i testamenty z lat 1713–1749 na 154 liczbowanych kartach, oprawna w skórę, nieco nadbutwiała i podziurawiona przez mole na końcu.",
        "kwoty_i_podatki": "Brak kwot (atestacja 154 kart woluminu)",
        "transkrypcja": """Ninieysza Księga N° 13. Miasta Kraś-
nika Donacye Rezygnacye Intromissye Elekcye
Uniwersały Rezolucye Testamenta od Roku
1713 do 1749. w sobie obeymuiąca Od Karty 1.
do 154. liczbą włącznie oznaczona, z nadmienie-
niem iż iest nieco nadbutwiała y kart kilka w
końcu przez mole podziurawione maiąca — w Skó-
rę oprawna dobra — Co wskutek polecenia Wy-
sokiego Trybunału Cywilnego Woiewództwa Lu-
belskiego z dnia 14. Lipca 1827. N° 3076. przy
podpisaniu y przyłożeniu Pieczęci Sądu Pokoiu
Powiatu Krasnickiego, dopełniono.
Feliks Dolinowski [? / Doliński] S. P. P. K.
[Okrągła pieczęć Sądu Pokoju Powiatu Kraśnickiego]""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 317,
        "obraz": "35_40_0_1_29_317_2069010.jpg",
        "pagina_folio": "wyklejka tylna (karta ochronna)",
        "data_rok": "XVIII/XIX w.",
        "osoby_i_podmioty": "Brak podmiotów (zapiski własnościowe i rachunkowe na wyklejce)",
        "kategoria": "Kodykologia / Wyklejka tylna",
        "opis_sprawy": "Wewnętrzna strona tylnej oprawy / karta ochronna księgi z odręcznymi zapiskami: '4AA' oraz wyliczeniem sumy 'złot. 1250 Tysiąca Dwuch set pięćdziesiąt per septem'.",
        "kwoty_i_podatki": "1250 zł (notatka ołowiana/atramentowa)",
        "transkrypcja": """4AA
złot. 1250 Tysiąca Dwuch set
piendziesiąt per septem""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 318,
        "obraz": "35_40_0_1_29_318_2069021.jpg",
        "pagina_folio": "metryka końcowa mikrofilmu",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów (metryka archiwalna mikrofilmu z 12 IX 1959 r.)",
        "kategoria": "Metryka mikrofilmu",
        "opis_sprawy": "Końcowa klatka informacyjna mikrofilmu nr 110362 z Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 13), wykonana dnia 12 września 1959 r. w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej.",
        "kwoty_i_podatki": "Brak kwot",
        "transkrypcja": """WOJEWÓDZKIE
ARCHIWUM PAŃSTWOWE
LUBLIN
AKTA MIASTA: KRAŚNIKA
NR TOMU 13
NR MIKROFILMU 110362
LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
Koniec
DN. 12 M-C 9 RO 1959 r.""",
        "link_swa": SWA_LINK
    },
]

records.extend(part13_records)
assert len(records) == 318, f"Błąd: łączna liczba rekordów wynosi {len(records)}, oczekiwano 318"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part13.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordow do main_data_j29_part13.json (100% woluminu)")
