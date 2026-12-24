# -*- coding: utf-8 -*-
import json

with open("main_data_j22_part2.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946"

new_records = [
    {
        "nr_skanu": 51,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 25r",
        "data_rok": "1667",
        "data_szczegolowa": "15 VII 1667",
        "kategoria": "Spór o zboże / Wyrok",
        "osoby_i_podmioty": "Sebastian Dubaj (przedmieszczanin), Tomasz Starybrat (przedmieszczanin), Instygator sądowy, Michał Dubiko",
        "kwoty_podatki": "5 grzywien (kara)",
        "opis_pozycji": "Pozew Sebastiana Dubaja przeciw Tomaszowi Starybratowi o zabranie żyta z kóp na polu powoda (skazanie Starybrata na areszt na ratuszu, 5 grzywien kary i zwrot zboża); początek kolejnej sprawy instygatora przeciw Michałowi Dubikowi.",
        "transkrypcja": """fol. 25r [15 VII 1667]

Inter Dubaj et Thoma Starybrat.
Skarżył przed Urzędem ninieyszym Radzieckim Krasnickim Uczciwy Sebastian Dubaj Przedmieszczanin Krasnicki, na Thomasa Starybrata także przedmieszczanina Krasnickiego, Pozwanego o to, że mu pozwany wziął z Pola modo illicito Żyta z Kóp plus vel minus, a zaś że mu się skrzywdził...
Citatus Personaliter Comparens, Intulit Prawda żem tego Żyta trochę wziął z tego Pola, że Curecie, ale ten Pol moy własny iest, tylkom pobudził na ten Czas uniadomowania Aktorowi...
Officium praesens Consulare Crasnicense, auditis partium controversiis, Eo maxime Considerato, że Sebastian przy krzywdzie tego Żyta nabrał, modo illicito... skazuie go do Więzienia, z którego nie wyidzie aż areszt złoży... na karanie zaś takowy występek lubo wielkie zasłużył, Jednak Urząd z łaskawości swoiey ono umiarkował na kaźnie, ażeby grzywnę pięć [5 grzywien] odłożył, y żyto Aktorowi oddał... Quod est a partibus pro Jure susceptum.

Inter Instigatorem et Dubiko.
Proponował [ciąg dalszy na #52]""",
        "uwagi": "Ochrona własności rolnej na przedmieściach przed samowolnym zaborem zboża.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 52,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 25v",
        "data_rok": "1667",
        "data_szczegolowa": "15 VII 1667",
        "kategoria": "Egzekucja składek / Spór o ogród",
        "osoby_i_podmioty": "Instygator sądowy, Michał Dubiko, Kasper Świątek, Bartłomiej Kowaliczek [Kowalik?]",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Nakaz natychmiastowego zebrania zaległych składek od Żydów i mieszczan wydany Michałowi Dubikowi; wpis z 15 VII 1667 r.: pozew Kaspra Świątka przeciw Bartłomiejowi Kowaliczkowi [Kowalikowi?] o bezprawne zaoranie i zasianie ogrodu.",
        "transkrypcja": """fol. 25v [15 VII 1667]

Proponował Instygator Urzędu ninieyszego przeciwko Uczciwemu Michałowi Dubikowi Mieszczaninowi Krasnickiemu Oto iż on niedbaiąc na Dekret przeciwko sobie ferowany, niedbale około wybierania Składek postępuie, mianowicie z Żydow, ktore teraz mogą oddać...
Officium praesens Consulare Crasnicense Eo considerato... Mandavit ut quamprimum retenta earundem Contributionum exigat, et emoneat...

Actum Feria Sexta post Festum S. Margarethae V. et M. [15 VII] 1667.

Inter Gasparem Świątek Actorem, et Bartłomaeum Kowaliczek [Kowalik?] Citatum.
Skarżył Aktor na pozwanego, Oto że on zasiał Ogród ktory Aktor zawsze siewał, Jako Uczynił... [ciąg dalszy na #53]""",
        "uwagi": "Data 15 VII 1667 r. (piątek po św. Małgorzacie).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 53,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 26r",
        "data_rok": "1667",
        "data_szczegolowa": "15 VII 1667",
        "kategoria": "Spór o ogród / Sprawa opiekuńcza",
        "osoby_i_podmioty": "Kasper Świątek, Bartłomiej Kowaliczek [Kowalik?], Sebastian Balusik [Batusik], Jan Grymuza [Grymuszka], Sebastian Wzgorkowic [Wzgorek?], Krzysztof Troycak",
        "kwoty_podatki": "2 grzywny (suplement podymnego)",
        "opis_pozycji": "Wyrok w sprawie Kaspra Świątka przeciw Bartłomiejowi Kowaliczkowi (nakaz zwrotu plonów oraz 2 grzywny na suplement podymnego); początek sprawy opiekunów sierot (Sebastiana Balusika, Jana Grymuzy i Sebastiana Wzgorkowica) przeciw Krzysztofowi Troycakowi.",
        "transkrypcja": """fol. 26r [15 VII 1667]

Citatus intulit, Niedowolnie ia tego Ogrodu siał, ale mi ogólnie kazał Pan Woyt...
Officium praesens Consulare Crasnicense Eo considerato że Aktor nie pozwolił... a Pozwany privata authoritate ten ogród zasiał... nakazuie aby Pozwany... y Aktorowi nakłady prawne... oraz grzywny dwie [2 grzywny] na Supplement Podymnego odłożył...

Inter Sebastianum Batusik [Balusik], Joannem Grymuszka, Sebastianum Wzgorkowic [Wzgorek?] uti Tutores Pupillorum olim... et Christophorum Troyczak.
In termino hodierno ex remissa a Judicio Advocatiali et Scabinali Crasnicensi ad Officium praesens Consulare Crasnicense [ciąg dalszy na #54]""",
        "uwagi": "Spór kompetencyjny między sądem wójtowskim a radzieckim w sprawie opiekuńczej.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 54,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 26v",
        "data_rok": "1667",
        "data_szczegolowa": "16 VII 1667",
        "kategoria": "Wyrok opiekuńczy / Kontumacje",
        "osoby_i_podmioty": "Sebastian Balusik, Jan Grymuza, Sebastian Wzgorkowic [Wzgorek?], Krzysztof Troycak, Instygator sądowy, Marcin Sitarski, Maciej Komięga",
        "kwoty_podatki": "5 grzywien (kara)",
        "opis_pozycji": "Wyrok w sprawie opiekunów sierot przeciw Krzysztofowi Troyczakowi (utrzymanie Troyczaka na gruncie oraz kara więzienia i 5 grzywien dla opiekunów za pozywanie przed niewłaściwy sąd); nakaz zapłaty składek dla Marcina Sitarskiego (16 VII 1667); początek kontumacji Macieja Komięgi.",
        "transkrypcja": """fol. 26v [16 VII 1667]

legitime incidenti...
Officium praesens Consulare... Decrevit quatenus Ioannes Grymuszka negligenter curam adhibuit eiusdem fundi Pupillorum... Proinde Citatum Troyczak circa possessionem dicti fundi Conservat... Et quoniam dicti Tutores ad Extraordinarium forum Competens occasione bonorum Pupillorum ad Judicium Advocatiale et Scabinalem citaverant... Ideo eosdem puniendos... in carceres submittat, ibidemque quilibet quinas Marcas [5 grzywien] reponant...

Actum Sabbato post Festum Sanctae Margarethae Virg. et Mart. prox. [16 VII] 1667.

Inter Instigatorem et Dubiko, et M. Sitarski. Decretum.
Proposuit Instigator Officii contra Fam. Martinum Sitarski... ad solvendum retenta Contributionum sine mora... Decrevit ut Citatus Solvat ad solis occasum...

Idem contra Komięga.
Famatus Matthias Komięga Civis Crasnicensis citatus per [ciąg dalszy na #55]""",
        "uwagi": "Data 16 VII 1667 r. (sobota po św. Małgorzacie).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 55,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 27r",
        "data_rok": "1667",
        "data_szczegolowa": "16 VII 1667",
        "kategoria": "Kontumacje podatkowe",
        "osoby_i_podmioty": "Jakub Dużyło [Ruczyło?] (sługa urzędu), Michał Dubiko (egzaktor), Instygator sądowy, Jan Bałaj [Bataj?], Maciej Komięga",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Zaoczne wyroki kontumacyjne po relacji woźnego Jakuba Dużyły przeciwko Michałowi Dubikowi, Janowi Bałajowi (nakaz uwięzienia do złożenia kaucji) oraz Maciejowi Komiędze w sprawie zaległych kontrybucji (16 VII 1667).",
        "transkrypcja": """fol. 27r [16 VII 1667]

per Jacobum Dużyło famulum officii praesentis... Contumax item... Michaelis Dubiko Exactoris...
Et in Contumaciam ipsius... uti in Causa fisci decernit...

Idem contra Hon. Joannem Bałaj [Bataj?].
Honestus Joannes Bałaj anteoppidanus Crasnicensis citatus liberaliter... per Providum Jacobum Dużyło famulum officii praesentis, non paruit... in Contumaciam eius Decernit Captivatio Citati et incarceratio usque ad plenariam et sufficientem Cautionem satisfaciendi...

Idem contra Fam. Matthiam Komięga.
Famatus Matthias Komięga Civis Crasnicensis adductus et per dictum supra... Contumaciter non [ciąg dalszy na #56]""",
        "uwagi": "Masowe egzekucje kontumacyjne w lipcu 1667 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 56,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 27v",
        "data_rok": "1667",
        "data_szczegolowa": "30 VII 1667",
        "kategoria": "Kontumacja / Spór o ogród",
        "osoby_i_podmioty": "Maciej Komięga, Michał Dubiko, Instygator sądowy, Maryna Kederkina [Kederkowa?] (wdowa), Matyjasz Pieliński [Pielinski?], Matyjasz Zytomil",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Koniec dekretu przeciw Maciejowi Komiędze; wpis z 30 VII 1667 r.: pozew wdowy Maryny Kederkiny [Kederkowej?] przeciwko Matyjaszowi Pielińskiemu [Pielinskiemu?] o zajęcie jej ogrodu i zasianie zboża (z powołaniem się na kupno od Matyjasza Zytomila).",
        "transkrypcja": """fol. 27v [30 VII 1667]

paruit Honesto Michaeli Dubiko Exactori cum Instigatore agenti... in Contumaciam eius Decernit... Captivationem per famulum...

Actum Sabbato post Festum Sancti Jacobi Apostoli prox. [30 VII] A. D. 1667.

Inter Marinam Kederkina [Kederkowa?] Viduam, et Hon. Matthiam Pieliński [Pielinski?] Citatum.
Proposuit Actrix cum Tutore suo Oto że on Ogród iey własny niewiedząc iakim Prawem sieie y sam używa...
Citatus Personaliter Comparens intulit Dlatego ten Ogród sieię, bom go kupił u Matyasza Zytomila y mam na Kartę od niego.
Officium praesens Consulare Crasnicense... w tymże ogrodzie... ad Arrestandum Segetes in eo Horto... [ciąg dalszy na #57]""",
        "uwagi": "Data 30 VII 1667 r. (sobota po św. Jakubie).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 57,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 28r",
        "data_rok": "1667",
        "data_szczegolowa": "30 VII, 5 IX i 20 IX 1667",
        "kategoria": "Areszt zboża / Szkody polne / Spór w magistracie",
        "osoby_i_podmioty": "Jakub Dużyło (woźny), Matyjasz Pieliński, Maryna Kederkina, Marcin Sitarski, Grzegorz Fox (rajca), Stanisław Nawrocki (prokonsul)",
        "kwoty_podatki": "14 grzywien (vadium)",
        "opis_pozycji": "Relacja woźnego Jakuba Dużyły z aresztu zboża w ogrodzie Matyjasza Pielińskiego pod vadium 14 grzywien; proces Marcina Sitarskiego przeciw rajcy Grzegorzowi Foxowi o szkody wyrządzone przez bydło (5 IX 1667); początek procesu rajcy Grzegorza Foxa przeciw prokonsulowi Stanisławowi Nawrockiemu (20 IX 1667).",
        "transkrypcja": """fol. 28r [30 VII, 5 IX i 20 IX 1667]

[Dokończenie dekretu ze skanu #56]

Arrestum Segetum Pieliński.
Providus Jacobus Dużyło famulus officii praesentis retulit de Arresto... Segetes H. Matthiae Pieliński in Horto Kederkinae... sub Poena Marcarum Quatuordecim [14 grzywien]...

Actum Feria Secunda ante Festum Nativitatis Beatae Virginis Mariae prox. [5 IX] 1667.

Inter Fam. Martinum Sitarski, et Fam. Fox.
Actor Fam. Gregorius Fox Contumax... ad taxandum damnum per pecora Citati, in fundis Actoris factum...

Actum Feria Tertia ante Festum Sancti Matthaei Apost. proxima [20 IX] A. D. 1667.

Inter Fam. Gregorium Fox Consulem Crasnic. Actorem et Fam. Stanislaum Nawrocki protunc Proconsulem Crasnic.
Manifestatio [ciąg dalszy na #58]""",
        "uwagi": "Wpisy z lipca i września 1667 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 58,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 28v",
        "data_rok": "1667",
        "data_szczegolowa": "24 IX 1667",
        "kategoria": "Przekazanie urzędu prokonsula",
        "osoby_i_podmioty": "Stanisław Nawrocki (ustępujący prokonsul), Grzegorz Fox (nowy prokonsul)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Dokończenie manifestacji w sprawie prokonsulatu; uroczyste złożenie urzędu prokonsula przez Stanisława Nawrockiego i przekazanie skrzynki, pieczęci oraz przywilejów miejskich kolejnemu rajcy Grzegorzowi Foxowi (24 IX 1667).",
        "transkrypcja": """fol. 28v [24 IX 1667]

[Dokończenie wpisu ze skanu #57]

Proconsulatus Famati Gregorii Fox Consul. Crasnic.
Actum Sabbato post Festum Sancti Matthaei Apostoli prox. [24 IX] A. D. 1667.

Famatus Stanislaus Nawrocki Burmistrz Residuiący... in ordine sequens iuxta Electionem... hoc suum Officium Proconsulatus resignavit idque in Praesentia... Dominorum Collegarum suorum... Arcam Civitatis cum Privilegiis, Juribus, Munimentis, et Libris aliis... Sigillo Chalybeo Civitatis, tradidit... in personam Famati Gregorii Fox iam Proconsulis honorifice... Quiquidem Fam. Gregorius Fox huius officii Proconsulatus, benevole in se recepit...""",
        "uwagi": "Ostatnia karta składki z 1667 r. (strona 29v była pusta i niefilmowana wg karty informacyjnej #4).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 59,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 29r",
        "data_rok": "1799",
        "data_szczegolowa": "1 V 1799",
        "kategoria": "Kwitacja / Bractwo Różańcowe",
        "osoby_i_podmioty": "Błażej Chruścielewski (wójt), Jakób Gąska (prezydent), Marcin Wilczyński, Walenty Pilaszkiewicz, Stanisław Sadowski, Jakób Świerczyński (pisarz kraśnicki), ks. Antoni Cieszkowski [Cieślikowski?] (KRL), Wojciech Pilaszkiewicz (podskarbi bracki), Bractwo Różańca Świętego",
        "kwoty_podatki": "250 złp, 40 złp",
        "opis_pozycji": "Kwitacja wydana 1 V 1799 r. w Konwencie Kraśnickim przez promotora Bractwa Różańca Świętego ks. Antoniego Cieszkowskiego i podskarbiego brackiego Wojciecha Pilaszkiewicza dla wójta Błażeja Chruścielewskiego i urzędników miejskich ze spłaty 250 złp pożyczonych 10 V 1797 r. na kupno domu z placem dla pisarza miejskiego Jakóba Świerczyńskiego.",
        "transkrypcja": """fol. 29r [1 V 1799]

My niżey podpisani daiemy Zaświadczenie, czyli Kwitacyą Sławetnym Panom Błażejowi Chruscielewskiemu Woytowi, Jakóbowi Gąsce Prezydentowi, Marcinowi Wilczyńskiemu, Walentemu Pilaszkiewiczowi, i Stanisławowi Sadowskiemu Urzędnikom Miasta Kraśnika; iż oddali Bractwu Różańca Ś. Zł. Pol. Dwieście Pięćdziesiąt [250 złp] pożyczone przez nich w tymże Bractwie w R. P. 1797. d. 10 Maia (z 40 złp prowizyi?) na kupienie Domku z Placem dla JP. Jakóba Świerczyńskiego Pisarza Kraśnickiego. Do których iako Bractwo żadney nie ma, i mieć nie będzie o wyrażoną Pożyczkę Pretensyi, tą Kwitacyą zapewnia. Datt Dnia 1 Maja w R. 1799 w Konwencie.

X. Antoni Cieszkowski [Cieślikowski? / Ciespiskowski?] KRL Promotor Bractwa
Woyciech Pilaszkiewicz Podskarbi Bracki +""",
        "uwagi": "Rozpoczęcie warstwy z lat 1795–1807 (okres zaboru austriackiego w Galicji Zachodniej). Widoczny okrągły stempel skarbowy.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 60,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 31r",
        "data_rok": "1799",
        "data_szczegolowa": "8 IV 1799",
        "kategoria": "Kwitacja spadkowa",
        "osoby_i_podmioty": "Walenty Potkiewicz (syn), Jan Potkiewicz, Apolonia z Karwankiewiczów Potkiewiczowa, J. Wilczyński",
        "kwoty_podatki": "100 złp",
        "opis_pozycji": "Kwit Walentego Potkiewicza na 100 złp otrzymanych od rodziców Jana i Apolonii z Karwankiewiczów Potkiewiczów na poczet przyszłej sukcesji (8 IV 1799).",
        "transkrypcja": """fol. 31r [8 IV 1799]

Kwit
Na Sto Złotych Polskich [100 złp], które ia niżey podpisany od JP. Jana i Apolonii z Karwankiewiczów Potkiewiczów Małżonków i Kochanych Rodziców Moich a konto Sukcessyi na Mnie spaść mogącey zupełnie odebrałem, iak się na to podpisuję.
w Kraśniku die 8va Aprilis [1]799.
Walenty Potkiewicz Syn

Coram Me
J. Wilczyński""",
        "uwagi": "Na lewym marginesie adnotacja: 11 Maj.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 61,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 33r",
        "data_rok": "1800",
        "data_szczegolowa": "14 VIII 1800",
        "kategoria": "Sprzedaż placu / Żydzi kraśniccy",
        "osoby_i_podmioty": "Szmulko Lejzorowicz (sprzedawca), Herszko Krawiec (sąsiad), Gecel Abramowicz (szynkarz, sąsiad), Mendel Abramowicz Czapnik (sąsiad), Jakób Dawidowicz (zięć/nabywca)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Akt wieczystej sprzedaży pustego placu za drogą tylną (16 łokci szerokości, 36 łokci długości, między Herszkiem Krawcem, Gecelem Abramowiczem szynkarzem i chałupą Mendla Abramowicza czapnika) przez Szmulka Lejzorowicza swemu zięciowi Jakóbowi Dawidowiczowi (14 VIII 1800).",
        "transkrypcja": """fol. 33r [14 VIII 1800]

Ja Szmulko Lejzorowicz Obywatel Miasta Kraśnika Państwa Ordynacyi Zamoyskiey będąc zdrowym na ciele y umyśle iż nie tymprzedatnym znecanym oraz kwitacyjnym Prawem, iawnie y dobrowolnie w Jurysdykcyi sądowej Dominikalney Kraśnickiey Państwa Ordynacyi Zamoyskiey — Iż Ja maiąc plac pusty za Drogą tylną między Herszkiem Krawcem z iedney, a Gecelem Abramowiczem Szynkarzem z drugiej szerokości na Łokci 16 a długości do wałowi y Chałupie Mendla Abramowicza Czapnika Łokci 36 z drugiey strony sytuowany — tenże Plac tak zdanią y powinnościami do Skarbu Ordynackiego należącemi, iako też ze wszystkiemi użytkami wyniknąć mogącemi, Jakóbowi Dawidowiczowi wieczyście przedaię, daię, danie wolney Intromisyi czyli Obejmowania w każdym czasie dopuszczam. Wolny zatym wyż rzeczony nabywca tym Placem iako chcieć dać, darować, przedać, zamienić, zabudować y ku swemu Użytkowi iak chcieć obrócić, w czym Ja y Sukcessorowie moi żadney przeszkody czynić nie mam y nie powinienem, y owszem od kogożkolwiek bądź pretensye wyniknąć mogące własnym kosztem zastępować obowiązany jestem. Na co przy uproszonych Świadkach, którym ani Ich sukcesorom Zapisy bynajmniej szkodzić nie mogą y nie powinny własną Ręką podpisuję. Datt Kraśnik d. 14 Augusti 1800 Anno.""",
        "uwagi": "Cenny dokument topograficzny dzielnicy żydowskiej Kraśnika w 1800 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 62,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 35r",
        "data_rok": "1801",
        "data_szczegolowa": "2 I 1801",
        "kategoria": "Kwitacja / Zrzeczenie się praw",
        "osoby_i_podmioty": "Wojciech Wilk, Wawrzyniec Wilk (brat)",
        "kwoty_podatki": "20 złp",
        "opis_pozycji": "Kwitacja Wojciecha Wilka na 20 złp odebranych od brata Wawrzyńca Wilka tytułem spłaty i zrzeczenia się wszelkich praw do jego działu gruntu (2 I 1801).",
        "transkrypcja": """fol. 35r [2 I 1801]

Ja poniżej wyrażony za gotowe Dwadzieścia Złotych [20 złp] odebrane od Wawrzyńca Wilka Brata tamtey jego półdzierżawki... zeznałem iż ani Ja ani żona moja... do niego nie mamy prawa... Dla lepszej wagi y pewności w Jurysdykcyi mieyscowey... nieumiejący pisać znakiem Krzyża Ś. podpisuję. Datt w Kraśniku d. 2 Januarii 1801.
Woyciech Wilk +""",
        "uwagi": "Karta małego formatu wszyta w blok księgi.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 63,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 36r",
        "data_rok": "1805",
        "data_szczegolowa": "7 V 1805",
        "kategoria": "Ewikcja / Zabezpieczenie posagu",
        "osoby_i_podmioty": "Maciej Pielach (szewc), Jadwiga z Zdybiów Pielachowa, Szymon Łukasik, Maryanna Pielachówna (małoletnia), Elżbieta Pielachowa (zm. 1. żona), Andrzej Żebro, Tekla z Teperów Żebrowa, Wawrzyniec Zdybiel (świadek), Józef Teper [?] (świadek), Sierpiński",
        "kwoty_podatki": "300 złp",
        "opis_pozycji": "Ewikcja na 300 złp zaciągnięta 7 V 1805 r. przez szewców kraśnickich Macieja i Jadwigę z Zdybiów Pielachów od Szymona Łukasika na rzecz małoletniej córki Maryanny (z pierwszej żony Elżbiety), zabezpieczona na domu i ogrodzie pod Nr 210.",
        "transkrypcja": """fol. 36r [7 V 1805]

[Stempel austriacki: SECHS KREUTZER]
Ewikcya
Niżej podpisani Maciey i Jadwiga z Zdybiów Pielachy Małżonkowie Szewcy i Obywatele Kraśniccy biorący na Ewikcyę od P. Szymona Łukasika [Sumę] Złotych Polskich Trzysta [300 złp] na Małoletnią Córkę moię Maryannę ze Zmarłą pierwszą Żoną Elżbietą Pielachową spłodzoną, zadeklarowane połową niwki pola franciszkowego i krystynów... sprzedaiącą, którą to kwotę Złtp. 300 zabezpieczamy na Domostwie i Ogrodzie sub Nro Con. 210 sytuowanym od Jędrzeia i Tekli z Teperów [?] Żebrów Małżonków poślubionym dzisiejszą przez Transakcyę nabytym, całkiem bez żadnego procentu póki małoletnia Córka moia Maryanna za Mąż pójdzie, tedy tey lub Jey Małżonkowi całkowicie w gotowiźnie wypłacić deklarujemy się pod rygorem Prawa... w razie niewypłacenia całkiem kwoty fl. 300. Na co w przytomności uproszonych do tego Świadków Tabularnych rękami własnemi, ile nieumiejący pisać przez Znaki Krzyża podpisuiemy się y w księgi gruntowe intabulować pozwalamy. Datt Kraśnik d. 7 Maii 1805.
Maciey Pielach +
Jadwiga z Zdybiów Pielachowa +
Przytomni Świadkowie:
Wawrzyniec Zdybiel +
Józef Teper [?] +
Coram Me Sierpiński""",
        "uwagi": "Stempel opłaty skarbowej 'SECHS KREUTZER' (6 krajcarów).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 64,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 37r",
        "data_rok": "1799",
        "data_szczegolowa": "9 I 1799",
        "kategoria": "Taksacja domu",
        "osoby_i_podmioty": "Maciej Bubaczek [Bubałek?] (zm.), Jakób Gąska, Stanisław Sadowski, Paweł Białach, Szymon Brudkowski (majster ciesielski)",
        "kwoty_podatki": "150 złp (wycena domu)",
        "opis_pozycji": "Urzędowa wycena domu pod Nr konskrypcyjnym 20... po zm. Macieju Bubaczku [Bubałku?] na sumę 150 złp dokonana 9 I 1799 r. przez Jakóba Gąskę, Stanisława Sadowskiego, Pawła Białacha oraz majstra ciesielskiego Szymona Brudkowskiego.",
        "transkrypcja": """fol. 37r [9 I 1799]

My niżej na Podpisie wyrażeni niniejszym zeznaiemy iż do Taxowania Domu pod Nrem Konskrypcyjnym 20... po niegdy Macieiu Bubaczku [Bubałku?], wartość tego Domu uznaliśmy iak tylko Sto Pięćdziesiąt Złotych Polskich [150 złp]. Co sumiennie zeznaiąc jako nieumiejący Pisma kładziemy Krzyża Ś.
Kraśnik die 9na Januarii 1799.
+ Jakób Gąska
Stanisław Sadowski mpp.
+ Paweł Białach
+ Szymon Brudkowski Magister Ciesielski""",
        "uwagi": "Wpis wyceny pośmiertnej nieruchomości z udziałem majstra ciesielskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 65,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 39r",
        "data_rok": "1798",
        "data_szczegolowa": "20 X 1798",
        "kategoria": "Zrzeczenie się spadku / Własność sieroca",
        "osoby_i_podmioty": "Łucya 1mo voto Pielaszkiewiczowa (2do voto Grzybkowa), Marcin Pielaszkiewicz (zm. 1. mąż), Józef Grzybek (2. mąż), Walenty Pielaszkiewicz (syn), Jakób Gąska (świadek), Wojciech Pielaszkiewicz (świadek)",
        "kwoty_podatki": "Brak (chałupa z ogrodem Nr 171)",
        "opis_pozycji": "Oświadczenie Łucyi (primo voto Marcinowej Pielaszkiewiczowej, obecnie żony Józefa Grzybka) z 20 X 1798 r., zrzekającej się na rzecz swego syna Walentego praw do połowy chałupy z ogrodem pod Nr konskrypcyjnym 171.",
        "transkrypcja": """fol. 39r [20 X 1798]

Niżey na podpisie wyrażona pozostała Wdowa po Marcinie Pielaszkiewiczu Ninieyszemi zeznaię, iż ia biorąc sobie za Małżonka powtórnego Józefa Grzybka, oświadczam się rzetelnie, iż Chałupa z ogrodem pod Nrem Konskrypcyjnym 171 połową na Majątek... pomiędzy Panny wyniesiony. Dla tego więc do Połowy tey Chałupy y Ogrodu, ani Ja ani Mąż Moy przyszły lub Sukcessorowie Obydwoy żadnego Prawa iak Mieć Niepowinniśmy, Oświadczam także to, że ani Ja ani Mąż Moy przyszły do Połowy Syna mego Walentego z pierwszego Męża spłodzonego żadney Nie Mamy Mocy, na co iako nieumiejący Pisma Znakami Krzyża Ś. w Przytomności niżej podpisanych Świadków z przydanym Mężem Moim Józefem Grzybkiem podpisuiemy się.
w Kraśniku die 20ma Octobris [1]798.
+ Łucya 1mo Voto Marcinowa Pielaszkiewiczowa
+ Józef Grzybek
Jako Przytomni podpisuiemy się:
+ Jakób Gąska
+ Woyciech Pielaszkiewicz""",
        "uwagi": "Zabezpieczenie majątku pasierba przed powtórnym małżeństwem matki.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 66,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 40r",
        "data_rok": "1799",
        "data_szczegolowa": "22 IV 1799",
        "kategoria": "Skrypt dłużny / Depozyt sierocy",
        "osoby_i_podmioty": "Jędrzej Janoszek, Józef Koza (zm. przedmieszczanin), Jakób Gąska (świadek)",
        "kwoty_podatki": "80 złp (procent 5%)",
        "opis_pozycji": "Skrypt dłużny Jędrzeja Janoszka na 80 złp pobranych z depozytu jurysdykcji dominikalnej kraśnickiej jako kapitał dzieci zm. Józefa Kozy, oprocentowany na 5% rocznie i zabezpieczony na domu na Zarzeczu pod Nr 240 (22 IV 1799).",
        "transkrypcja": """fol. 40r [22 IV 1799]

Skrypt
Na Złotych Ośmdziesiąt Polskich [80 złp] Ja niżej podpisany z Depozytu Juryzdykcyi Sądowej Dominikalney Kraśnickiey... iako Kapitału na Dzieci Zmarłego Józefa Kozy Przedmieszczanina Kraśnickiego przypadającego, na Procent obowiązuię się dobrowolnie takowego na cały Rok od dnia niżey wyrażonego po 5 [%] opłacać. Bezpieczeństwo tey Sumki na Domu Moim y Gruncie na Przedmieściu Zarzeczu pod Nrem Konskrypcyjnym 240 położonym, zapisuię. Na co iako nieumiejący Pisma Znakiem Krzyża Ś. w przytomności uproszonych Przyjaciół podpisuię, Dla większej zaś wagi do akt Mieyskich Kraśnickich intabulować pozwalam.
Kraśnik die 22da Aprilis [1]799.
+ Jędrzey Janoszek
Jako uproszony Świadek:
Jakób Gąska""",
        "uwagi": "Przykład oprocentowania depozytu sierocego na 5% rocznie.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 67,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 41r",
        "data_rok": "1799",
        "data_szczegolowa": "10 I 1799",
        "kategoria": "Kupno nieruchomości / Dział spadkowy",
        "osoby_i_podmioty": "Alexander Grądka [Grądek?], Maryanna Grądkowa, Franciszek Grzymek [?] (zm.), Panny Franciszkanki Krakowskie, Jędrzej Rachoń, Maryanna z Chodunków Szubartowska (Kowalska), Maciej Szubartowski (zm.), Antoni Kowalski (2. mąż), Zuzanna (nieobecna córka), Błażej Chruścielewski, Jakób Gąska",
        "kwoty_podatki": "150 złp (75 złp + 75 złp)",
        "opis_pozycji": "Kupno chałupy pod Nr 104 na Zarzeczu (w Miedziance) po zm. Franciszku Grzymku przez Aleksandra i Maryannę Grądków za 150 złp (po 75 złp dla Maryanny z Chodunków 1mo voto Szubartowskiej 2do voto Kowalskiej oraz jej nieobecnej od 8 lat córki Zuzanny), 10 I 1799 r.",
        "transkrypcja": """fol. 41r [10 I 1799]

My Niżey na podpisach wyrażeni Małżonkowie Alexander i Maryanna Grądkowie [Grądkowie?] z Przedmieścia Kraśnickiego Zarzecze zwanego, Ninieyszemi w Kancellaryi Dominikalney Kraśnickiey zeznaiemy: Iż My Umyśliwszy sobie Nabycia Chałupy pod Nrem Konskrypcyjnym 104 w Miedziance, z jednej Franciszka Grzymka [?] pozostałego folwarku Pannom Franciszkankom Krakowskim z jednej, z drugiej zaś strony Jędrzeja Rachonia siedliskiem graniczącey, która Nazwiskiem Oszacowana przez Delegowanych z Urzędu Mieyskiego za Sto Pięćdziesiąt Złotych Polskich Fl. 150 y gr. oTaxowana została. Połowa zatym tey Taxy, to iest 75 flpol. złożywszy na dniu dzisiejszym w Kancellaryi Sądowey dla Maryanny z Chodunków po pierwszym Mężu Macieiu Szubartowskim, po teraznieyszym zaś od Wierzbicy będącym Antonim Kowalskim, na drugie zaś to iest 75 flpol. tak opisujemy się: Kwotę tę Nayprzód za Mieyscy tory [?] z dnia dzisiejszego, na przypadek mogący się powrócić Zuzanny z Szubartowskich własney... córki od Lat Ośmiu gdzie się znajduje nie wiadomo w Kancellaryi Mieyscowey złożyć powinniśmy... Bezpieczeństwo tey Summy to iest 75 flpol. Maryanna i Alexander Grądka na swoim gruncie w Miedziance pod Nrem 104... zapisują...
Datt w Kancellaryi Sądowey Kraśnickiey die 10 Januarii [1]799.
+ Alexander Grądka
+ Maryanna Żona
Jako Przytomni podpisuiemy się:
+ Błażey Chruścielewski
+ Jakób Gąska""",
        "uwagi": "Wzmianka o dobrach Panien Franciszkanek Krakowskich na Zarzeczu w Kraśniku.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 68,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 43r",
        "data_rok": "1799",
        "data_szczegolowa": "15 III 1799",
        "kategoria": "Asekuracja dłużna",
        "osoby_i_podmioty": "Wdowa Sebastianowa Pawlicka (z Podlesia), Januk Aronowicz (Żyd)",
        "kwoty_podatki": "24 złp",
        "opis_pozycji": "Asekuracja dłużna wdowy Sebastianowej Pawlickiej z przedmieścia Podlesia na 24 złp dla starozakonnego Januka Aronowicza, płatne na 1 września (15 III 1799).",
        "transkrypcja": """fol. 43r [15 III 1799]

Asekuracya
Jako Ja Niżey podpisana Starozakonnemu Janukowi Aronowiczowi Dwadzieścia Cztery Złtpol. [24 złp] winna jestem Ninieyszym dobrowolnie zeznaię, y iako tenże Dług primis Septembris [?] wypłacać deklaruię, Własną Ręką się nato podpisuię.
w Kraśniku die 15ta Martii [1]799.
+ Sobestyanowa Pawlicka Wdowa z Przedmieścia Podlesia""",
        "uwagi": "Prosty skrypt asekuracyjny z 1799 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 69,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 45r",
        "data_rok": "1805",
        "data_szczegolowa": "20 VI i 3 IX 1805",
        "kategoria": "Wyrok zaoczny / Długi",
        "osoby_i_podmioty": "Piotr Szydłowski [Szejtowski?], Szymon Barankiewicz, Franciszek Kramota [Krawota?], Sierpiński",
        "kwoty_podatki": "147 złp",
        "opis_pozycji": "Dekret zaoczny Jurysdykcji Dworskiej Sądowej Kraśnickiej z 20 VI 1805 r. w sprawie Piotra Szydłowskiego [Szejtowskiego?] przeciwko Szymonowi Barankiewiczowi o zapłatę 147 złp w ciągu 14 dni; adnotacja o ingrosacji z 3 IX 1805 r. podpisana przez Franciszka Kramotę i Sierpińskiego.",
        "transkrypcja": """fol. 45r [20 VI i 3 IX 1805]

W namienioney Skardze JP. Piotra Szydłowskiego [Szejtowskiego?] Obywatela Kraśnickiego Powoda, przeciw Szymonowi Barankiewiczowi także Obywatelowi Kraśnickiemu Pozwanemu o oddanie fl. 147 [147 złp], gdy tenże na dniu 16 b.m. jako Terminie do Rozprawy dekretowanym niestanął Juryzdykcya Dworska Sądowa Kraśnicka Państwa Ordynacyi in contumaciam radzi: Iż Pozwany Szymon Barankiewicz winną Summę fl. 147 Powodowi w dniach 14 zapłacić powinien.
Decretum in Jurisdictione Judiciali Dnicali Crasnicensi Dominii Ordinationis die 20 Junii 1805 A.
Fran. Kramota [Krawota?]

Praesens Documentum Danti apud Jurisdictionem Ducalem Crasnic. in Librum Transactionum Temporanearum Tom. I. Pag. 6. H. S. de Verbo ad Verbum rite ingrossatum esse hisce officio Attestor. Datt Crasniciae 3. 7bris [3 IX] 1805 A.
Fran. Kramota [Krawota?]

Podp. Sierpiński
No 61.""",
        "uwagi": "Dokument sądowy jurysdykcji dominikalnej Ordynacji Zamoyskiej z 1805 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 70,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 46v",
        "data_rok": "1805",
        "data_szczegolowa": "20 VI 1805",
        "kategoria": "Adnotacja kancelaryjna",
        "osoby_i_podmioty": "Piotr Szydłowski [Szejtowski?], Szymon Barankiewicz",
        "kwoty_podatki": "147 złp, 15 kr. (stempel)",
        "opis_pozycji": "Zewnętrzna adnotacja kancelaryjna dekretu z 20 VI 1805 r. w sprawie Piotra Szydłowskiego przeciw Szymonowi Barankiewiczowi o 147 złp (z informacją o opłacie stemplowej 15 krajcarów).",
        "transkrypcja": """fol. 46v [20 VI 1805]

Z Juryzdykcyi Dworskiey Sądowey Kraśnickiey
W sprawie JP. Piotra Szydłowskiego [Szejtowskiego?] Obywatela Kraśnickiego pko Szymonowi Barankiewiczowi o oddanie fl. 147 d. 20 Junii 1805 wydany Dekret.
za Rewersem Timbris [?] 15 kr.
Stomark fl. 6 [?]
P. Actore Szydłowski [Szejtowski?]...""",
        "uwagi": "Odwrotna strona (okładka złożonego dokumentu) z adnotacją o opłacie stemplowej w krajcarach.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 71,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 47r",
        "data_rok": "1806",
        "data_szczegolowa": "22 IV 1806",
        "kategoria": "Ewikcja / Zabezpieczenie sieroce",
        "osoby_i_podmioty": "Franciszek Szulik [Julik?], Katarzyna Szulikówna [Julikówna?] (małoletnia siostra), Maryanna Szulikówna [Julikówna?] (małoletnia siostra), Szymon Łukasik (poręczyciel), Walenty Potkiewicz (świadek), Jan Pielach (świadek), Antoni Okoń (świadek)",
        "kwoty_podatki": "200 złp (prowizja 10%, tj. 20 złp rocznie)",
        "opis_pozycji": "Ewikcja na 200 złp zaciągnięta 22 IV 1806 r. przez Franciszka Szulika [Julika?] na rzecz małoletnich sióstr Katarzyny i Maryanny z prowizją 10% (20 złp rocznie), zabezpieczona na domu pod Nr 110 i za poręczeniem Szymona Łukasika.",
        "transkrypcja": """fol. 47r [22 IV 1806]

[Stempel austriacki: SECHS KREUTZER]
Ewikcya
Mocą której niżej podpisany biorę na Ewikcyę Złtp. Dwieście 200 [200 złp] dla Małoletnich Katarzyny y Maryanny Szulikównych [Julikównych?] Sióstr moich, od których to Sumki rocznie rachując a 10 pro 100 fl. 20 [20 złp] Prowizyi wypłacać deklaruię całkowicie w Juryzdykcyi Dominikalney. Bezpieczeństwo powyższey Sumki na ufallim moim ruchomym y nieruchomym Majątku teraz y na potym kiedykolwiek bądź znajdować się mogącym, a szczególniej na Domostwie moim N. Con. 110 sytuowanym y Ogrodzie przytymże będącym zapisuię. Sumkę zaś tę całkowicie gdy która z Sióstr za Mąż pójdzie lub też lat dojdzie wypłacić pod wolną Sekwestracyą mego Majątku, Domostwa, Ogrodu za zezwoleniem Juryzdykcyi Dominikalney Kraśnickiey złożyć deklaruię. Na co dla większey Wagi y Waloru w przytomności Świadków, wraz z Zaręczycielem moim, przez Znak Krzyża Śgo podpisuię się.
Datt Krasnik d. 22 Aprilis 1806 A.
Franciszek Szulik [Julik?] +
Szymon Łukasik + Zaręczyciel
Przytomni:
Walenty Potkiewicz
Jan Pielach +
Antoni Okoń +""",
        "uwagi": "Wysokie oprocentowanie kapitału sierocego w 1806 r. (10% rocznie = 20 złp od 200 złp).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 72,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 48r",
        "data_rok": "1797 / 1806",
        "data_szczegolowa": "15 II 1797 (ekstrakt z 22 VII 1806?)",
        "kategoria": "Wizja gruntu / Ekstrakt z ksiąg",
        "osoby_i_podmioty": "Henryk Leyzor (starozakonny), Ajsyk Herckowicz, Berek Leyzerowicz, Herszko Krawiec, Symchowa Żydówka, Mendel Abramowicz Czapnik, Błażej Chruścielewski (wójt), Walenty Pilaszkiewicz (prezydent), Jakób Gąska, Stanisław Sadowski, Marcin Wilczyński (prezydent), Wojciech Pilaszkiewicz, Paweł Pilaszkiewicz, Kasper Kotłan (ławnik), Jakób Świerczyński (pisarz), Franciszek Kramota",
        "kwoty_podatki": "Brak (pomiar gruntów)",
        "opis_pozycji": "Ekstrakt wizji i pomiaru gruntu z 15 II 1797 r. dla starozakonnego Henryka Leyzora za domami Ajsyka Herckowicza i Berka Leyzerowicza (24 na 32 łokcie) oraz pustego placu między Herszkiem Krawcem, Symchową i Mendlem Abramowiczem Czapnikiem (16 na 36,5 łokcia), poświadczony przez urząd wójtowski i prezydencki.",
        "transkrypcja": """fol. 48r [15 II 1797; ekstrakt 22 VII 1806?]

Extractus Prothocolli
Działo się w Urzędzie Woytowskim Prezydenckim Sądowym Mieyskim Kraśnickim Dnia 15 Mca Lutego Tysiąc Siedmset Dziewięćdziesiątego Siódmego Roku [15 II 1797] — Wizya do gruntów na Instancyą Starozakonnego Henryka Leyzora Obywatela Kraśnickiego, na którą wyiechał Urząd niżej podpisany, y odmierzył Grunt za Domami Starozakonnych Ajsyka Herckowicza y Berka Leyzerowicza do Drogi między Domami idącey długości od Okopow do Drogi Łokci 24. Szerokości ponad Drogę Łokci 32. y przeiazd przed Domami — Za Drogą naprzeciwko tegoż wymierzonego Gruntu placu pustego między Herszkiem Krawcem, z drugą Symchowej Żydówki szerokości Łokci 16. a długości od Drogi na Wałowi y Chałupy Mendla Abramowicza Czapnika Łokci 36 y pół, którą tę Wizyą umacniamy y podpisuiemy w Sądowey Prezydencyi. Datt ut Supra.

Błażey Chruścielewski Woyt — Walenty Pilaszkiewicz Prezydent — Jakób Gąska, Stanisław Sadowski, Marcin Wilczyński Prezydenci — Woyciech Pilaszkiewicz, Paweł Pilaszkiewicz, Kasper Kotłan Ławnicy — Jakób Świerczyński Pisarz.

Extractum hunc ex Libro Antiquarum Visionum de Verbo ad Verbum depromptum esse attestor Krasniciae d. 22 Julii [1]806 [800?].
Fran. Kramota Justitiarius""",
        "uwagi": "Pełny skład władz miejskich Kraśnika z lutego 1797 r. (wójt, prezydenci, ławnicy i pisarz).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 73,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 50r",
        "data_rok": "1798",
        "data_szczegolowa": "6 X 1798",
        "kategoria": "Kwitacja spadkowa",
        "osoby_i_podmioty": "Rozalia z Łępów Żurawowa [Zuzawowa?], Michał Żuraw [Zuzaw?] (mąż), Antoni Łępa [?] (zm.), Anna z Żegotów [?] (zm.), Augustyn Łępa [?] (brat), Michał Łępa [?] (brat), Błażej Chruścielewski (wójt), Walenty Łukasik (świadek)",
        "kwoty_podatki": "130 złp",
        "opis_pozycji": "Kwitacja Rozalii z Łępów Żurawowej [Zuzawowej?] (z mężem Michałem) na 130 złp otrzymanych od braci Augustyna i Michała według komplanacji spadkowej (6 X 1798).",
        "transkrypcja": """fol. 50r [6 X 1798]

Kwit
Na Sto trzydzieści Złotych Polskich [130 złp], które ia niżey podpisana Córka Antonia [?] z Anny Żegotów [?]... od Augustyna y Michała Łępów [?] Braci Rodzonych według Komplanacyi na dniu wczorayszym zawartey zupełnie odebrawszy... tak dla tym większey Wiary y Wagi... Braci Moich Augustyna y Michała Łępów... kwituję... Ninieyszy Kwit w Akta Mieyskie Kraśnickie Intabulować pozwalam. Na co iako nieumiejąca Pisma w Przytomności Męża y Świadków Uproszonych Znakiem Krzyża Ś. podpisuję się.
w Kraśniku die 6ta 8bris [6 X] 1798.
+ Rozalia z Łępów Michałowa Żurawowa [Zuzawowa?] z Maslenkowa [?]
Jako przytomny Mąż Michał Żuraw [Zuzaw?] +
Jako Przytomni Świadkowie podpisuiemy się:
+ Błażey Chruścielewski Woyt Miasta Kraśnika
+ Walenty Łukasik""",
        "uwagi": "Odcisk pieczęci stemplowej w lewym górnym rogu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 74,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 52r",
        "data_rok": "1795",
        "data_szczegolowa": "16 IX i 30 X 1795",
        "kategoria": "Suplika / Rozliczenie długów",
        "osoby_i_podmioty": "Michał Petrykowski, Agnieszka Petrykowska, Antoni Petrykowski (zm.), Maciej Kępa, Krajkowski [Czaykowski?]",
        "kwoty_podatki": "28 złp, 15 złp, 300 złp, 43 złp",
        "opis_pozycji": "Suplika Michała i Agnieszki Petrykowskich o zwrot 43 złp pozostałych w urzędzie za trawę (28 złp) i potraw (15 złp od Macieja Kępy) po spłacie 300 złp długów zm. Antoniego Petrykowskiego, wraz z dwiema rezolucjami z 16 IX i 30 X 1795 r.",
        "transkrypcja": """fol. 52r [1795]

Wielmożny Panie Dobrodzieiu.
Po Zeszłym Antonim Petrykowskim z Miasta pozostałe Domostwo z kawałkiem Gruntu y Sztuką Łąki, a nie tylko my Domostwo kupili z Tym Gruntem, było to pod Władzą y Opieką Urzędową... gdzie w tym Roku iak około Żniw trafili Węgrzy przeieżdżaiące gdzie stargli trawy na wyrażoney Łące za Złotych 28 polskich, tego tym Węgrom zakazał potym z teyże Łąki za Potraw Maciey Kępa za Złt. 15 Polt. zakupił... Na wypłacenie długów przez Antoniego Petrykowskiego zaciągnionych Złt. 300 Polt. wypłaciliśmy z tey Summy Każdemu Dłużnikowi... Zostało za wyrażoną trawę y potraw Złt. 43 Polt. w Urzędzie... aby nam wyrażona Sumka za trawę y potraw powrócona była...
Michał Petrykowski
Agnieszka Małżonka Jego

Rezolucya:
... w Kraśniku 16 7bris [16 IX] 1795 R. Krajkowski [Czaykowski?]
... Z zadziwieniem iż ta Rezolucya nie była załatwiona, powtórnie proszę aby sądowy skutek miał. Datt w Kraśniku d. 30 8bris [30 X] 1795 R.""",
        "uwagi": "Wzmianka o wojskach węgierskich (austriackich) w 1795 r. w Kraśniku.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 75,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 52v",
        "data_rok": "1795",
        "data_szczegolowa": "1795",
        "kategoria": "Adnotacja kancelaryjna",
        "osoby_i_podmioty": "Michał Petrykowski",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Odwrotna strona supliki Michała Petrykowskiego z krótką adnotacją kancelaryjną (odwróconą o 180 stopni): 'Od Michała Petrykowskiego z Miasta Kraśnika'.",
        "transkrypcja": """fol. 52v [1795]

[Napis odwrócony o 180 stopni na grzbiecie złożonej supliki:]
Od Michała Petrykowskiego z Miasta Kraśnika""",
        "uwagi": "Karta zewnętrzna supliki z 1795 r.",
        "link_swa": SWA_LINK
    }
]

existing_ids = {s["nr_skanu"] for s in main_data}
for rec in new_records:
    assert rec["nr_skanu"] not in existing_ids, f"Duplikat skanu {rec['nr_skanu']}"
    main_data.append(rec)

main_data.sort(key=lambda x: x["nr_skanu"])
assert len(main_data) == 75, f"Oczekiwano 75 skanow, jest {len(main_data)}"

with open("main_data_j22_part3.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j22_part3.json: {len(main_data)} skanow.")
