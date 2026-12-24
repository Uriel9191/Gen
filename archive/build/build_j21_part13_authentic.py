# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part12.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 300, f"Oczekiwano 300 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (301, "fol. 150v (142v / 150v)", "1679",
     "Poręczenie (Fideiussores) za Szymona Soleckiego (6 poręczycieli); sesja przed św. Jadwigą 1679 r.: Piotr Tokarz vs Stanisław Cieszkowic; cech kuśnierski vs St. Cieszkowic",
     "Szymon Solecki, Maciej Mikołajowic, Tomasz Górka [Górkowski?], Ignacy Borkowski, Stanisław Partyka, Bartosz Sadzeń, Wawrzyniec Dudek, Piotr Tokarz, Stanisław Cieszkowic, Tomasz Pąskowicz",
     "-",
     "Trzy wpisy na fol. 150v: 1) relaksacja więzienia i poręczenie sześciu mieszczan (Maciej Mikołajowic, Tomasz Górka, Ignacy Borkowski, Stanisław Partyka, Bartosz Sadzeń, Wawrzyniec Dudek) za Szymona Soleckiego pod rygorem wykonania dekretu; 2) sesja w piątek przed św. Jadwigą 1679 r.: sprawa Piotra Tokarza przeciw Stanisławowi Cieszkowicowi o pożyczone złote (dylacja na świadków); 3) początek skargi cechmistrza kuśnierskiego Tomasza Pąskowicza i braci cechowych przeciwko Stanisławowi Cieszkowicowi o gwałtowne pobicie i znieważenie (ciąg dalszy na fol. 151r).",
     """[fol. 150v]
Relaxatio Carceris. Fideiussores pro Simone Solecki.
Za pozwoleniem Sądu niniejszego pozwoliwszy wypuścić z więzienia Szymona Soleckiego ex parte Excessus Dekretowego, a na rękojmią tychże tu 6 osób t.j. Macieja Mikołajowica, Tomasza Górkowskiego [Górki?], Ignacego Borkowskiego, Stanisława Partyki, Bartosza Sadzenia y Wawrzyńca Dudka, którzy wszyscy ręczą że na każde zawołanie stanie przed sądem pod rygorem dekretowym.

Actum Feria 6ta ante Festum S. Hedvigis Elect[ae] 1679.
Inter Petrum Tokarz Actorem et Stanislaum Cieszkowic [?].
W sprawie o dług pożyczonych złotych przez pozwanego zatrzymany, sąd niniejszy daje dylacyą na świadki do poniedziałku przyszłego.

Inter Famatum Thomam Pąskowicz Scabinum Crasn[icensem] et Fratres Contubernii Pellionum Actores et Stanislaum Cieszkowic Citat[um].
W sprawie między stronami o gwałtowne pobicie i zniewagę cechmistrza podczas pełnienia urzędu, targanie za włosy i zbicie..."""),

    (302, "fol. 151r (143 / 151)", "1679",
     "Wyrok przeciwko Stanisławowi Cieszkowicowi w sprawie cechu kuśnierskiego (12 niedziel więzienia, 20 grzywien dla sądu, 10 grzywien szpitalowi, 30 plag lub wosk)",
     "Stanisław Cieszkowic [Cieślik?], Tomasz Pąskowicz (cechmistrz)",
     "20 grzywien, 10 grzywien, 30 plag",
     "Obszerny wyrok sądu wójtowsko-ławniczego w sprawie cechu kuśnierskiego przeciw Stanisławowi Cieszkowicowi: na podstawie inkwizycji obu stron sąd uznaje Cieszkowica winnym buntu, zelżenia cechmistrza Tomasza Pąskowicza i wyrwania się z aresztu, skazując go na 12 niedziel więzienia, 20 grzywien sądowi, 10 grzywien szpitalowi, 30 plag lub wosk do kościoła oraz publiczne przeprosiny braci cechowych (ciąg dalszy na fol. 151v).",
     """[fol. 151r]
[...] pobicie i sponiewieranie osoby sławetnego stanu z zelżeniem y ciężkim znieważeniem. Sąd niniejszy z inkwizycyi stron obydwu dobrze zrozumiawszy, że pozwany Stanisław Cieszkowic nie mając żadnej przyczyny targnął się na cechmistrza y urząd jego, nie tylko na osobę starszego ale y na całe pospólstwo i cech, skazuje pozwanego aby odsiedział w wieży przez niedziel dwanaście (12), zapłacił grzywien 20 sądowi, szpitalowi grzywien 10, a za zniewagę cechmistrza poniósł plag 30 albo wosku na kościół oddał, oraz publicznie przeprosił P. Starszego i cały cech kuśnierski, a odtąd spokojnie się sprawował..."""),

    (303, "fol. 151v (143v / 151v)", "1679",
     "Dokończenie wyroku na St. Cieszkowica; Zofia (wdowa) vs Józef Grot [?]; sesja przed Wszystkimi Świętymi 1679 r.: Wojciech Wawrzyka vs Jakub Lis o grunt",
     "Stanisław Cieszkowic, Zofia (wdowa), Józef Grot [?], Wojciech Wawrzyka [Wawrzyko?], Jakub Lis",
     "6 złp",
     "Dokończenie sentencji wyroku na Stanisława Cieszkowica (zakaz mieszkania w domu bez zgody i nakaz zachowania pokoju pod groźbą wygnania); poniżej sprawa wdowy Zofii przeciwko Józefowi Grotowi o spadek/dług; na dole sesja w poniedziałek przed Wszystkimi Świętymi 1679 r.: sprawa Wojciecha Wawrzyki przeciwko Jakubowi Lisowi o kupno kawałka gruntu (dylacja na świadków).",
     """[fol. 151v]
[...] donaty i zachowania spokoju pod surową karą y wygnaniem z miasta.

Inter Zophiam Viduam Actricem et Iosephum Grot [?] Citat[um].
Ponieważ pozwany nie ma nic przeciwko długowi, ma oddać 6 złp albo rozliczyć się w terminie, w przeciwnym razie egzekucya. D[ecretum] est.

Actum Feria 2da ante Festum SS. Omnium prox[ima] 1679.
Inter Albertum Wawrzyka [Wawrzyko?] Actorem et Iacobum Lis Citat[um].
W sprawie o kawałek gruntu z pola Aktora bezprawnie zaoranego, pozwany twierdzi że od nieboszczyka kupił z wiadomością Aktora, sąd nakazuje aby Aktor stawił świadków na przyszły termin."""),

    (304, "fol. 152r (144 / 152)", "1679",
     "Żyd Feliks vs Jakub Lis (o dług po Julianku/Liskowej — odesłanie do niedzieli); Żyd Marek Szaja vs K. Barcheński o gorzałkę; sesja po Wszystkich Świętych 1679 r.: W. Wawrzyka vs J. Lis",
     "Feliks (Żyd), Jakub Lis, Marek Szaja (Żyd), Kazimierz Barcheński, Wojciech Wawrzyka",
     "-",
     "Trzy wpisy na fol. 152r: 1) sprawa Żyda Feliksa przeciw Jakubowi Lisowi i żonie o dług zaciągnięty przez nieboszczyka Julianka (odesłanie na przyszłą niedzielę na przygotowanie dokumentów); 2) sprawa Żyda Marka Szai przeciw Kazimierzowi Barcheńskiemu o zapłatę za gorzałkę; 3) sesja w piątek po Wszystkich Świętych 1679 r.: wyrok w sprawie Wojciecha Wawrzyki przeciw Jakubowi Lisowi o grunt (nakaz przysięgi oczyszczającej Lisa — ciąg dalszy na fol. 152v).",
     """[fol. 152r]
Inter Felicem Iudaeum Actorem et Iacobum Lis ac Consortem eius Citat[os].
W sprawie o niezapłacenie sumy od Aktora przez nieboszczyka Julianka małżonka pierwszego teraźniejszej Liskowej, sąd daje dylacyą na dokumenta i inne dowody stronom do przyszłego sądu w niedzielę.

Inter Perfidum Marcum Szaja Actorem et Casimirum Barcheński Citat[um].
Sąd niniejszy nakazuje aby za gorzałkę którą winien pozwany Aktorowi oddał do dnia trzeciego pod rygorem fantowania.

Actum Feria 6ta post Festum SS. Omnium A.D. 1679.
Inter Albertum Wawrzyka Actorem et Iacobum Lis Citat[um].
Ponieważ z inkwizycyi przeciwko pozwanemu Lisowi pokazało się że za wolą Aktora orał grunt po nieboszczyku, sąd nakazuje aby pozwany Lis przysiągł na to że bez krzywdy Aktora orał..."""),

    (305, "fol. 152v (144v / 152v)", "1679",
     "Zakończenie sprawy W. Wawrzyki vs J. Lisa; Tomasz Jajczyk vs Jan Rzepa; sesja przed św. Marcinem 1679 r.: T. Jajczyk vs W. Bartosz; W. Zyzik vs M. Bieszczadek",
     "Wojciech Wawrzyka, Jakub Lis, Tomasz Jajczyk, Jan Rzepa, Wojciech Bartosz, Wojciech Zyzik [Żyzik?], Maciej Bieszczadek [Bieszczad?]",
     "-",
     "Dokończenie sprawy W. Wawrzyki vs J. Lisa (nakaz ugody lub przysięgi); poniżej sprawa Tomasza Jajczyka przeciw Janowi Rzepie (dylacja); następnie sesja w piątek przed św. Marcinem 1679 r.: 1) Tomasz Jajczyk przeciw Wojciechowi Bartoszowi (dylacja na świadków); 2) Wojciech Zyzik przeciw Maciejowi Bieszczadkowi o dług i obrachunek przed sądem (termin zawity).",
     """[fol. 152v]
[...] po przysiędze wolny ma zostać pozwany Lis, i dać za zgodą Aktorowi 12 groszy, a nakłady z obydwu stron znieść. D[ecretum] est.

Inter Thomam Jajczyk Actorem et Ioannem Rzepa Citat[um].
Dana jest pozwanemu dylacya do poniedziałku bliskiego na świadectwo w sprawie o szkodę.

Actum Feria 6ta ante Festum S. Martini Episcopi et Confessoris prox[ima] 1679.
Inter Thomam Jajczyk Actorem et Albertum Bartosz Citat[um].
Iż się pozwany nie zna aby miał być winnym pożyczenia pieniędzy Aktorowi, ma Aktor świadki stawić na poniedziałek.

Inter Albertum Zyzik [Żyzik?] Actorem et Mathiam Bieszczadek [Bieszczad?] Citat[um].
Dekretem sądu niniejszego nakazano aby z rachunkami swoimi i z księgami stawili się na poniedziałek do sądu na termin zawity."""),

    (306, "fol. 153r (145 / 153)", "1679",
     "Marianna Sadowska [?] vs Stanisław Posta; sesja po św. Marcinie 1679 r.: rezygnacja Doroty z synem Janem Wilkiem (młynarze) dla pracowitego Andrzeja Mostrąga z Wąwolnicy",
     "Marianna Sadowska [Sulejowska?], Stanisław Posta [Pestka?], Dorota Wilkowa (wdowa po Tomaszu Wilku młynarzu), Jan Wilk (młynarz), Andrzej Mostrąg (z Wąwolnicy), Wojciech Kilian",
     "-",
     "Dwa wpisy na fol. 153r: 1) sprawa Marianny Sadowskiej przeciw Stanisławowi Poście o zniewagę słowną (dylacja na świadectwo do poniedziałku); 2) sesja w poniedziałek po św. Marcinie 1679 r.: w domu wójta Wojciecha Janaszkowica — rezygnacja przez Dorotę wdowę po Tomaszu Wilku młynarzu i jej syna na rzecz pracowitego Andrzeja Mostrąga z Wąwolnicy z prawami do młyna/gruntu przy Wojciechu Kilianie.",
     """[fol. 153r]
Inter Mariannam Sadowska [Sulejowska?] Actricem et Stanislaum Posta [Pestka?] Citat[um].
W sprawie o zniewagę słowną intentowanej sąd niniejszy daje na świadectwo do poniedziałku bliskiego przyszłego na termin zawity.

Actum Feria 2da post Festum S. Martini Episcopi et Confessoris prox[ima] A.D. 1679.
Resignatio inter Dorotheam olim Thomae Wilk Molitoris cum Filio eius ex una, vero Laboriosi Andreae Mostrąg de Wąwolnica [et] Fabiani ex altera parte.
W domu Sławetnego P. Wojciecha Janaszkowica Wójta Kraśnickiego zeznali sprzedaż gruntu przy młynie przy Wojciechu Kilianie..."""),

    (307, "fol. 153v (145v / 153v)", "1679",
     "Protestacja ławnika Walentego Dubiela przeciwko Janowi Kozłowskiemu o bezpodstawne obwinienie Żyda o kradzież konia i znieważenie urzędu",
     "Walenty Dubiel (ławnik), Jan Kozłowski",
     "-",
     "Górna część karty pusta; u dołu fol. 153v protestacja sławetnego Walentego Dubiela ławnika i mieszczanina kraśnickiego przeciwko szlachetnemu Janowi Kozłowskiemu o obrazę słowną, pomówienie o kradzież konia i groźby przed Żydem (z żądaniem satysfakcji prawnej).",
     """[fol. 153v]
Famosus Valentinus Dubiel protestatur contra Nobilem Ioannem Kozłowski ratione Contumeliae verbis illatae.
Do Urzędu y Akt niniejszych obliczne stanąwszy Sławetny Walenty Dubiel ławnik i mieszczanin kraśnicki solenniter i według prawa przeciwko szlachetnemu Janowi Kozłowskiemu protestuje się iż zapomniawszy bojaźni Bożej i prawa, posądzając go o konia Żyda, znieważył go słowami nieuczciwemi w obecności ludzi, oświadczając się prawnie tego dochodzić."""),

    (308, "fol. 154r (146 / 154)", "1679",
     "Sesja w piątek po św. Marcinie 1679 r.: proces Walentego Dubiela vs bratowej Anny Dubielowej (wdowy po Michale Dubielu) w asyście ławnika Jana Grymuszki o stodołę i ogród (30 złp)",
     "Walenty Dubiel, Anna Dubielowa (wdowa po Michale Dubielu), Michał Dubiel (zmarły), Jan Grymuszka (ławnik i opiekun)",
     "30 złp, 20 złp, 10 złp",
     "Sesja w piątek po św. Marcinie 1679 r.: obszerny proces między sławetnym Walentym Dubielem a bratową Anną Dubielową (wdową po śp. Michale Dubielu) w asyście jej opiekuna ławnika Jana Grymuszki o sukcesję, stodołę spaloną i 3-letnie użytkowanie ogrodu: sąd potwierdza wyrok o wypłacie 30 złp za spaloną stodołę/ogród (20 złp na utrzymanie, 10 złp — ciąg dalszy na fol. 154v).",
     """[fol. 154r]
Actum Feria 6ta post Festum S. Martini Episcopi et Confessoris prox[ima] A.D. 1679.
Inter Famatum Valentinum Dubiel Actorem et Annam Dubielowa Viduam Citat[am] et Tutorem eius Famatum Ioannem Grymuszka Scabin[um] Crasn[icensem].
W sprawie między stronami wyżej opisanymi: Powód skarży się na pozwaną o sukcesyą po nieboszczyku Michale Dubielu bracie, o trzymanie przez lat kilka przez pozwaną stodoły y ogrodu, z czego pożytki wielkie brała, a stodoła zgorzała. Sąd niniejszy przesłuchawszy pilnie kontrowersyi stron obydwu nakazuje aby według poprzedniego dekretu pozwana zapłaciła Aktorowi za trzyletnie trzymanie ogrodu i stodoły złotych trzydzieści (30 złp), to jest złotych dwadzieścia (20 złp) na utrzymanie..."""),

    (309, "fol. 154v (146v / 154v)", "1679",
     "Dokończenie dekretu Dubielów (10 złp i zwolnienie od spalonej stodoły); rezygnacja Walentego Dubiela z bratem Janem i ławnikiem Janem Paluchem na rzecz Pawła Chmarowica za 120 złp (1680?)",
     "Walenty Dubiel, Anna Dubielowa, Jan Paluch (ławnik), Paweł Chmarowic (rajca), Michał Dubiel (zmarły), Tomasz Pąskowicz (sąsiad)",
     "10 złp, 120 złp, 80 złp",
     "Dokończenie dekretu W. Dubiela vs A. Dubielowej (10 złp reszty i zwolnienie wdowy od odpowiedzialności za spalenie stodoły w wielkim pożarze miasta); poniżej rezygnacja przed wójtem Wojciechem Janaszkowicem: Walenty Dubiel (po zmarłym bracie Michale Dubielu rajcy) sprzedaje plac/bramę/grunt na ulicy w rynku sławetnemu Pawłowi Chmarowicowi rajcy kraśnickiemu za 120 złp (80 złp wypłacono, reszta do spłaty w 1680 r.).",
     """[fol. 154v]
[...] a złotych dziesięć (10 złp) aby Aktorowi pozwana zapłaciła, którą to sumę odebrała i kwituje, a od spalenia stodoły w wielkim pożarze miasta pozwaną uwalnia.

Resignatio inter Fam[atum] Valentinum Dubielovic et Ioannem Paluch Scab[inum] Crasn[icensem] ex altera parte ac Fam[atum] Paulum Chmarowic.
W domu Sławetnego P. Wojciecha Janaszkowica Wójta Kraśnickiego stanąwszy Walenty Dubielowic zeznał, iż po zmarłym bracie swoim Michale Dubielowicu rajcy kraśnickim odziedziczone dobra sprzedał Sławetnemu Panu Pawłowi Chmarowicowi rajcy kraśnickiemu i Annie małżonce jego za sumę złotych polskich sto dwadzieścia (120 złp), z których zaraz odebrał 80 złotych, a resztę ma zapłacić w roku przyszłym 1680."""),

    (310, "fol. 155r (147 / 155)", "1679",
     "Kwitacja Bractwa Różańcowego (ks. Augustyn Pomoracki, Paweł Chmarowic, Sobestian Balcerowski) dla Walentego Dubielowica z sumy 50 złp",
     "Walenty Dubielowic [Dubiel], ks. Augustyn Pomoracki (promotor różańca), Paweł Chmarowic (rajca), Sobestian Balcerowski (ławnik)",
     "50 złp",
     "Uroczysta kwitacja ('Quietatio') wystawiona przez Wielebnego ks. Augustyna Pomorackiego promotora i prezydującego Bractwa Różańca Świętego wraz ze starszymi bractwa (Pawłem Chmarowicem i Sobestianem Balcerowskim) dla sławetnego Walentego Dubielowica ze spłaty sumy 50 złp.",
     """[fol. 155r]
Famatus Valentinus Dubielowic a Confraternitate SS. Rosarii ex Summa Florenorum Quinquaginta Quietatur.
Comparuit personaliter Adm[odum] Rndus Dnus Pater Augustinus Pomoracki Sacri Rosarii Praepositus ac Praeses una cum Famatis Paulo Chmarowic et Sobestiano Balcerowski Confraternitatis Senioribus, qui Famatum Valentinum Dubielowic de summa florenorum quinquaginta (50 fl.) quietant et liberum pronuntiant."""),

    (311, "fol. 155v (147v / 155v)", "1679",
     "Zapis czynszu 3 złp 15 gr od sumy 50 złp dla Bractwa Różańcowego na niwie wrocławskiej przez Tomasza Pąskowicza ławnika i żonę Annę (testament śp. Stanisława Kuflowicza)",
     "Tomasz Pąskowicz (ławnik), Anna Pąskowiczowa, Stanisław Kuflowicz [Kuflowic?] (zmarły)",
     "50 złp, 3 złp 15 gr",
     "Zapis wieczysty czynszu wyderkafowego ('Census reemptionalis') po 3 złp 15 gr rocznie od kapitału 50 złp na rzecz Bractwa Różańcowego, dokonany przez sławetnego Tomasza Pąskowicza ławnika i jego żonę Annę na wszystkich dobrach, a osobliwie na niwie zwanej 'Wrocławska' [Wroclawska] (nabytej z testamentu śp. Stanisława Kuflowicza), z płatnością corocznie na św. Marcina.",
     """[fol. 155v]
Famatus Thomas Pąskowicz Scabinus Crasn[icensis] et Anna Consors eius Censum reemptionalem per Florenos Tres et grossos Quindecim pro Summa Capitali Flor[enorum] 50 Confraternitati SS. Rosarii inscribunt et obligant in bonis suis omnibus, specialiter vero in Agri alias Niwka Wrocławska a Successoribus olim Stanislai Kuflowicz [?] modo emptionis acquisita. Quae Summa per testamentum olim Stanislai legata est, tempus solutionis praefati Census in Festo S. Martini Episcopi et Confessoris quolibet anno."""),

    (312, "fol. 156r (148 / 156)", "1679",
     "Areszt Pawła Chmarowica na dobrach M. Dubielowica; submisja Jana Szulowskiego dla Bractwa Różańcowego; Tomasz Jajczyk vs Wojciech Bartosz; T. Jajczyk vs Pagacz",
     "Paweł Chmarowic (rajca), Michał Dubielowic (zmarły), Jan Szulowski [Brulowski?] (bednarz), Tomasz Jajczyk, Wojciech Bartosz, Pagacz [?]",
     "-",
     "Cztery wpisy na fol. 156r: 1) areszt położony przez rajcę Pawła Chmarowica na sumach po śp. Michale Dubielowicu z tytułu opieki nad pupilami; 2) submisja bednarza Jana Szulowskiego na opłacenie zaległego czynszu Bractwu Różańcowemu pod rygorem utraty wolności; 3) wyrok w sprawie Tomasza Jajczyka przeciw Wojciechowi Bartoszowi (nakaz przysięgi oczyszczającej); 4) sprawa Tomasza Jajczyka przeciwko Pagaczowi o spasienie manny/prosa (termin na świadków).",
     """[fol. 156r]
Arestum. Famatus Paulus Chmarowic Consul Crasn[icensis] imposuit verum iuridicum Arestum super Summis et aliis bonis olim Michaëlis Dubielowic Consulis Crasn[icensis] ratione pretii et certi debiti respectu Administrationis Tutelae Successorum.

Submissio. Famatus Ioannes Szulowski [Brulowski?] Bednarz Crasn[icensis] submittit et obligat se pro censu debito tam Ecclesiae quam Confraternitati SS. Rosarii...

Inter Thomam Jajczyk Actorem et Albertum Bartosz Citat[um].
Ponieważ pozwany Bartosz nie zna się do długu, sąd nakazuje przysięgę oczyszczającą w piątek.

Inter Thomam Jajczyk Actorem et Pagacz Citat[um].
Aktor stawił dwóch świadków w sprawie o spasienie manny, sąd wyznacza termin zawity na piątek."""),

    (313, "fol. 156v (148v / 156v)", "1679",
     "Żyd Feliks vs Jakub Lis (o dług po Julianku — termin); zeznania Marcina Dudy i Wawrzyńca Dudka z instancji Żyda Feliksa o poręczeniu Liskowej",
     "Feliks (Żyd), Jakub Lis, Marcin Duda (mieszczanin), Julianek (zmarły), Wawrzyniec Dudek",
     "-",
     "Odłożenie sprawy Żyda Feliksa przeciwko Jakubowi Lisowi do tygodnia; poniżej zeznania dwóch świadków z instancji Żyda Feliksa o tym, jak śp. Julianek z żoną Liskową (teraz żoną Jakuba Lisa) brali gorzałkę i pieniądze na zastaw i jak Julianek rozliczał się z Feliksem (1. Marcin Duda mieszczanin kraśnicki, 2. Wawrzyniec Dudek — ciąg dalszy na fol. 157r).",
     """[fol. 156v]
Inter Iudaeum Felicem Actorem et Iacobum Lis ac Consortem eius Citat[os].
W sprawie zawitej o niezapłacenie sumy przez nieboszczyka Julianka w żydowskiej sprawie, termin odłożony do dwóch niedziel.

Testimonium pro Felice Iudaeo:
1. Marcin Duda mieszczanin kraśnicki przysięgą zeznał: Jeszcze za żywota nieboszczyka Julianka który miał za żonę Balanową [teraz Liskową], pamiętam dobrze że za kradzież przez nieboszczyka Julianka przysądzono było na niego dług u Żyda Feliksa, który upominał się o zapłatę u Liskowej wdowy po Julianku, a teraz żony Jakuba Lisa..."""),

    (314, "fol. 157r (149 / 157)", "1679",
     "Dokończenie zeznania M. Dudy i zeznanie 2. świadka (Wawrzyńca Dudka) w sprawie Żyda Feliksa vs J. Lisa o dług po Julianku",
     "Marcin Duda, Wawrzyniec Dudek, Feliks (Żyd), Jakub Lis, Julianek (zmarły)",
     "-",
     "Dokończenie zeznania Marcina Dudy oraz pełne zeznanie drugiego świadka — pracowitego Wawrzyńca Dudka — potwierdzającego, że Żyd Feliks upominał się u Julianka o zapłatę długu i po jego śmierci u Jakuba Lisa, który ożenił się z wdową po Julianku.",
     """[fol. 157r]
[...] zapłacić za ten dług, Lis odpowiedział że to dług nie jego ale Julianka, a Żyd odpowiadał że żona przejęła majątek. Więcej nie wiem.

2dus Testis Laboriosus Wawrzyniec Dudek pod przysięgą tak zeznał: Pamiętam dobrze kiedy jeszcze Julianek nieboszczyk był za żywota, posłał mnie Żyd Feliks do niego aby ten dług który mu winien oddał, ale Julianek nie chciał zapłacić, a teraz gdy Lis pojął wdowę po Julianku, posłał mnie Feliks do Lisa aby zapłacił, lecz Lis odpowiedział: co mi z tego długu kiedy nie ja brałem, nie płacę Żydowi. Więcej nie wiem."""),

    (315, "fol. 158r (150 / 158)", "1679",
     "Pełnomocnictwo W. Dubielowica dla J. Palucha; sesja przed św. Tomaszem Ap. 1679 r.: zeznania 3 świadków (Sobestian Komica, Szymon Wiatrowic, Anna Dubielowa) o opiece Pawła Chmarowica nad dobrami po M. Dubielowicu",
     "Walenty Dubielowic [Dubiel], Jan Paluch (ławnik), Paweł Chmarowic (rajca), Sobestian Komica [Kmieć?], Szymon Wiatrowic [Wiatrek?], Anna Dubielowa (wdowa), Michał Dubielowic (zmarły)",
     "12 złp",
     "Uwaga kodykologiczna: przeskok numeracji fol. 157r (#314) na 158r (#315) — brak klatki 157v. Na 158r: pełnomocnictwo Walentego Dubielowica dla ławnika Jana Palucha do sprawy przeciwko Pawłowi Chmarowicowi o opiekę nad dobrami po śp. Michale Dubielu; poniżej sesja w piątek przed św. Tomaszem Apostołem 1679 r.: trzy zeznania świadków (Sobestian Komica, Szymon Wiatrowic, wdowa Anna Dubielowa) o tym, kto i co odbierał z dóbr po zmarłym Michale Dubielowicu (m.in. dwie kłody żyta po 12 złp, rzeczy z komory).",
     """[fol. 158r — brak fol. 157v]
Famatus Valentinus Dubielowic Scab[inus] Crasn[icensis] Plenipotentem constituit Famatum Ioannem Paluch Scab[inum] Crasn[icensem] in Causa cum Famato Paulo Chmarowic ratione administrationis bonorum olim Michaëlis Dubielowic.

Actum Feria 6ta ante Festum S. Thomae Apostoli A.D. 1679.
Testimonium ex parte Valentini Dubielowic:
1. Sobestian Komica [Kmieć?] Civis Crasn[icensis] sub iuramento deposuit: Wiadomo mi dobrze że P. Chmarowic brał opiekę nad dobrami po nieboszczyku P. Dubielowicu, odbierał rzeczy, zboża i inne rzeczy.
2dus Testis Szymon Wiatrowic [Wiatrek?] pod przysięgą zeznał że P. Chmarowic jako opiekun odbierał dobra komorniane, a także dwie kłody żyta za 12 złp.
3tius Testis Anna niegdy Michała Dubielowica małżonka wdowa pod przysięgą zeznała że dobra komorniane P. Chmarowic odebrał i miał w swojej opiece po śmierci męża mego."""),

    (316, "fol. 158v (150v / 158v)", "1679",
     "Zeznanie 4. świadka (Tomasza Korzanowskiego) o dobrach po M. Dubielowicu; sprawa W. Dubielowica vs rajcy Pawła Chmarowica o zarząd opiekuńczy (84 złp)",
     "Tomasz Korzanowski [Kaczorowski?], Walenty Dubielowic, Paweł Chmarowic (rajca), Michał Dubielowic (zmarły)",
     "12 złp, 84 złp, 20 złp",
     "Czwarty świadek Tomasz Korzanowski zeznał pod przysięgą o dwóch korcach żyta za 12 złp z dóbr po śp. Michale Dubielowicu; poniżej sprawa sądowa między Walentym Dubielowicem a rajcą Pawłem Chmarowicem o zniesienie aresztu i rozliczenie z opieki (Chmarowic przedstawia wydatek 84 złp na rzecz zmarłego brata i pogrzeb, a Dubielowic powołuje się na świadków).",
     """[fol. 158v]
4tus Testis Tomasz Korzanowski [Kaczorowski?] to pod przysięgą zeznał: Mieszkając przy P. Dubielowicu wiedziałem dobrze że opiekun P. Chmarowic odbierał za dwa korce żyta po 12 złp y inne rzeczy.

Inter Famatum Valentinum Dubielowic Actorem et Famatum Paulum Chmarowic Citat[um].
W sprawie o zniesienie aresztu przez pozwanego P. Chmarowica na dobra nieboszczyka Michała Dubielowica położonego, pozwany okazał rachunek że na pogrzeb i długi brata wydał złotych 84, a odebrał tylko 20 złp, na co Aktor powołał się na świadków."""),

    (317, "fol. 159r (151 / 159)", "1679",
     "Dekret W. Zyzik vs M. Bieszczad (27 złp 15 gr za 2 pałaszki?); sesja po św. Andrzeju 1679 r.: ugoda przyjazna (Complanatio amicabilis) między W. Dubielowicem a rajcą P. Chmarowicem",
     "Wojciech Zyzik, Maciej Bieszczadek [Bieszczad], Walenty Dubielowic, Paweł Chmarowic (rajca), Tomasz Pąskowicz (ławnik)",
     "27 złp 15 gr, 25 złp",
     "Dwa ważne wpisy na fol. 159r: 1) dekret w sprawie Wojciecha Zyzika przeciw Maciejowi Bieszczadkowi nakazujący zapłatę 27 złp 15 gr oraz przeprosiny; 2) sesja w piątek po św. Andrzeju 1679 r.: zawarcie przyjaznej ugody ('Complanatio amicabilis') między sławetnym Walentym Dubielowicem a rajcą Pawłem Chmarowicem w sprawie rozliczenia opieki po śp. Michale Dubielu — Dubielowic wypłaca Chmarowicowi 25 złp i odbiera 20 złp od Tomasza Pąskowicza (ciąg dalszy na fol. 159v).",
     """[fol. 159r]
Inter Albertum Zyzik Actorem et Mathiam Bieszczad Citat[um].
Ponieważ z obrachunku przyjacielskiego pokazało się że pozwany winien Aktorowi złotych dwadzieścia siedm i pół (27 złp 15 gr), sąd nakazuje zapłatę do dnia trzeciego pod rygorem więzienia.

Actum Feria 6ta post Festum S. Andreae Ap[ostoli] A.D. 1679.
Inter Famatum Valentinum Dubielowic Scab[inum] Crasn[icensem] et Famatum Paulum Chmarowic Consulem Crasn[icensem] Complanatio amicabilis.
Za ugodą przyjazną między sławetnym Walentym Dubielowicem a rajcą Pawłem Chmarowicem względem administracyi opieki po śp. Michale Dubielu bracie swoim: Walenty Dubielowic dobrowolnie pozwolił złotych dwadzieścia pięć (25 złp) Chmarowicowi wypłacić, a 20 złp od Tomasza Pąskowicza odebrać..."""),

    (318, "fol. 159v (151v / 159v)", "1679",
     "Dokończenie ugody Dubielowic–Chmarowic; sesja po 2. niedzieli Adwentu 1679 r.: Andrzej Wójcik vs Józef Babaczek [Babak?] o pobicie; Katarzyna Plewnikowa vs mąż Jakub Plewnik o tyranizowanie",
     "Walenty Dubielowic, Paweł Chmarowic, Tomasz Pąskowicz, Andrzej Wójcik, Józef Babaczek [Babak?], Katarzyna Plewnikowa, Jakub Plewnik",
     "-",
     "Dokończenie ugody między W. Dubielowicem a P. Chmarowicem; poniżej sesja w poniedziałek po 2. niedzieli Adwentu 1679 r.: 1) sprawa Andrzeja Wójcika przeciw pracowitemu Józefowi Babaczkowi o pobicie na drodze (dylacja na świadków); 2) dramatyczna skarga Katarzyny Plewnikowej przeciwko swojemu mężowi Jakubowi Plewnikowi o okrutne bicie, tyranizowanie i wygnanie z domu wraz z dziećmi (ciąg dalszy wyroku na fol. 160r).",
     """[fol. 159v]
[...] z którego zapisu obie strony są zadowolone i wszelkie pretensye względem opieki wzajemnie sobie darują.

Actum Feria 2da post Dnicam 2dam Adventus prox[ima] 1679.
Inter Andream Wójcik Actorem et Iosephum Babaczek [Babak?] Citat[um].
Skarżył się Andrzej Wójcik na pracowitego Józefa Babaczka iż go niewinnie na drodze zbił i ranił według obdukcyi, pozwany prosi o dylacyą na świadków, na co sąd zezwala.

Inter Catharinam Plewnikowa Actricem et Iacobum Plewnik Maritum eius Citat[um].
W sprawie między Katarzyną Plewnikową jako Aktorką a Jakubem Plewnikiem małżonkiem jej o złe mieszkanie, bicie, tyranizowanie i wygnanie z domu z dziećmi z pierwszego małżeństwa..."""),

    (319, "fol. 160r (152 / 160)", "1679",
     "Wyrok z 19 grudnia 1679 r. w sprawie Katarzyny Plewnikowej vs męża Jakuba Plewnika (pokorne przeprosiny, 3 grzywny na szpital i zakaz bicia pod rygorem 20 grzywien); początek zeznań S. Koreckiego dla J. Babaczka",
     "Jakub Plewnik, Katarzyna Plewnikowa, Stanisław Korecki [Kozłowski?] (młodzieniec), Józef Babaczek, Andrzej Wójcik",
     "3 grzywny, 20 grzywien",
     "Zakończenie sprawy Katarzyny Plewnikowej przeciwko mężowi Jakubowi Plewnikowi (19 grudnia 1679 r.): Jakub Plewnik upokorzony przed sądem wyznał swój błąd i przyrzekł poprawę, na co sąd za wstawiennictwem sąsiadów zobowiązał go do spokojnego pożycia z żoną i dziećmi, przeprosin w obliczu urzędu, zapłaty 3 grzywien na szpital oraz ustanowił zakład 20 grzywien i więzienie w razie dalszego bicia; u dołu początek zeznań dla J. Babaczka (1. Stanisław Korecki).",
     """[fol. 160r]
[...] a o złe mieszkanie między pomienionymi małżonkami, iż pomieniony małżonek jej i żonę swoją i dzieci jej z pierwszego małżeństwa srodze bił, tyranizował i z domu wyganiał. Sąd niniejszy widząc iż pozwany Jakub Plewnik upokorzył się przed sądem i uznał swój błąd, obiecując w zgodzie i miłości małżeńskiej mieszkać, skazuje go tylko na zapłacenie 3 grzywien na szpital do dnia trzeciego, publiczne przeprosiny małżonki i krewnych przed urzędem, a na przyszłość pod rygorem dwudziestu grzywien (20 grzywien) i więzienia zakazuje wszelkiego bicia.
Actum coram Off[ici]o Advocatiali die 19 Decembris 1679.

Testimonium pro parte Babaczek:
1. Testis Ingenuus Adolescens Stanislaus Korecki [Kozłowski?] sub iuramento recognovit..."""),

    (320, "fol. 160v (152v / 160v)", "1679",
     "Dokończenie zeznania S. Koreckiego i zeznanie Grzegorza Pezika dla J. Babaczka (starcie na saniach pod borem podczas jarmarku w Urzędowie); sesja 21 grudnia 1679 r.: A. Wójcik vs J. Babaczek",
     "Stanisław Korecki, Józef Babaczek, Andrzej Wójcik, Grzegorz Pezik",
     "-",
     "Dokończenie zeznania Stanisława Koreckiego oraz zeznanie 2. świadka Grzegorza Pezika z instancji Józefa Babaczka: opis bójki na saniach w drodze z jarmarku w Urzędowie pod borem, kiedy Wójcik nie chciał ustąpić drogi i uderzył Babaczka biczyskiem, po czym Babaczek zrzucił go z sań; poniżej dekret z 21 grudnia 1679 r. nakazujący Wójcikowi przysięgę, lecz Wójcik darował przysięgę i strony się pogodziły.",
     """[fol. 160v]
[...] w Urzędowie na saniach tegoż Babaczka, y gdyśmy tedy przyjechali do boru nadgonił nas ten Wójcik pijany, y nie chciał nam z drogi ustąpić, a potem uderzył Babaczka biczyskiem w piersi, na co Babaczek zepchnął go z sań aby nie bił.
2dus Testis Honestus Gregorius Pezik recognovit his sequentibus...

Sententia definitiva: Sąd nakazuje aby Aktor Wójcik przysiągł na rany od Babaczka zadane, a Babaczek przeprosił i koszta zwrócił.

Actum coram Off[ici]o Advocat[iali] die 21 Decemb[ris] 1679.
Inter Andream Wójcik Actorem et Iosephum Babaczek Citat[um]: Na terminie dzisiejszym wykonania przysięgi stanęły strony obiedwie, a Aktor darował przysięgę pozwanemu i tak się pogodzili."""),

    (321, "fol. 161v (153v / 161v)", "1679",
     "Dekrety z końca 1679 r. (fol. 161v — brak 161r): wyrok na Szymona Soleckiego, Jakuba Różyńskiego i Pawła Dymowskiego (20 i 10 grzywien); kontumacja",
     "Szymon Solecki, Jakub Różyński, Paweł Dymowski",
     "20 grzywien, 10 grzywien, 6 grzywien, 30 grzywien",
     "Uwaga kodykologiczna: brak klatki fol. 161r (po 160v następuje 161v). Na fol. 161v sentencja dekretu karnego przeciwko Szymonowi Soleckiemu (jako pryncypałowi) oraz Jakubowi Różyńskiemu i Pawłowi Dymowskiemu: kary więzienia, 20 grzywien (10 dla sądu, 6 dla szpitala) i nawiązka dla poszkodowanego pod zakładem 30 grzywien.",
     """[fol. 161v — brak fol. 161r]
Decreta Publica.
Aby karani byli za zbrodnię w mieście popełnioną: pryncypał Szymon Solecki siedział w wieży na ratuszu, Jakub Różyński y Paweł Dymowski także w wieży pańskiej przez niedziel 20 [10?], zapłacili grzywien 10 sądowi, grzywien 6 szpitalowi oraz nawiązkę Aktorowi pod zakładem grzywien 30.
Na dole: [...] kontumacya i nakaz wykonania dekretu."""),

    (322, "fol. 162r (154 / 162)", "1682",
     "Rok 1682: zeznanie wdowy Anny Dzięciołowej w sprawie A. Panka vs Z. Pankowej; W. Grymus vs J. Lisek; oblata dekretu lubelskiego z 1682 r. kasztelana połanieckiego S. D. Borkowskiego w sporze Żydów (Abraham z Opola vs Wigdor Markowic i Kopel Moskowic)",
     "Anna Dzięciołowa (wdowa), Andrzej Panek, Zuzanna Pankowa, Wojciech Grymus [Grymuszka?], Jakub Lisek, Stanisław Dunin Borkowski (kasztelan połaniecki), Dorota z Leszczyńskich Zamoyska (kasztelanowa kijowska), Abraham (Żyd z Opola), Wigdor Markowic (Żyd), Ersko [Herszko] Koplowicz (Żyd), Kopel Moskowic (Żyd)",
     "2000 złp",
     "Uwaga chronologiczna: na fol. 162r pojawia się wyraźny nagłówek roku '1682.' (przeskok z końca 1679 r. do 1682 r.). Karta zawiera: 1) zeznanie wdowy Anny Dzięciołowej o kłótni Zuzanny Pankowej z żoną Andrzeja Panka; 2) sprawę Wojciecha Grymusa przeciw Jakubowi Liskowi o granice; 3) początek oblaty uroczystego dekretu z Lublina z 1682 r. ('Actum Lublini Feria Quinta in Crastino Festi S. Ioannis Baptistae Anno 1682') wydanego przez kasztelana połanieckiego Stanisława Dunina Borkowskiego ze specjalnej delegacji kasztelanowej kijowskiej Doroty z Leszczyńskich Zamoyskiej (pani dożywotniej Kraśnika) w sporze Żyda Abrahama z Opola przeciwko Żydom kraśnickim Wigdorowi Markowicowi, Erskowi i Koplowi Moskowicowi o 2000 złp (ciąg dalszy na fol. 162v–163r).",
     """[fol. 162r — początek akt z roku 1682]
1682.
Testimonium ex parte Andreae Panek Contra Hon[estam] Zuzannam Pankowa.
Vidua Anna Dzięciołowa [?] to pod przysięgą zeznała: Działo się przed niedzielą, szłam za Pankową i żoną Andrzeja Panka, swarzyły się między sobą, Pankowa Andrzejowej niegodne słowa zadała...

Inter Hon[estum] Albertum Grymus [Grymuszka?] Actorem et Hon[estum] Iacobum Lisek Citat[um].
Skarżył się Aktor na pozwanego że mu gruntów kawałek niesłusznie zaorał, dylacya do tygodnia.

Decretum per Oblatam Susceptum ad Acta Iudicii Advocatialis Crasnicensis.
Actum Lublini Feria Quinta in Crastino Festi S. Ioannis Baptistae Anno 1682.
Inter Perfidum Iudaeum Abraham de Oppido Opole Actorem et Wigdor Markowic, Ersko Koplowicz et Kopel Moskowic Iudaeos Crasnicenses.
Przed sądem Jaśnie Wielmożnego J.M.P. Stanisława Dunina Borkowskiego Kasztelana Połanieckiego ex speciali delegatione od Jaśnie Wielmożnej J.P. Doroty z Leszczyńskich Zamoyskiej Kasztelanowej Kijowskiej Pani Dożywotniej Miasta Kraśnika: w sprawie między Żydem Abrahamem z Opola a Żydami kraśnickimi Wigdor Markowicem, Erskiem i Koplem o dwa tysiące złotych polskich (2000 złp)..."""),

    (323, "fol. 162v (154v / 162v)", "1682",
     "Ciąg dalszy oblaty dekretu lubelskiego z 1682 r. w sprawie Żyda Abrahama z Opola vs Żydów kraśnickich (2000 złp i 800 złp, nakaz przysięgi w bóżnicy)",
     "Abraham (Żyd z Opola), Wigdor Markowic, Kopel Moskowic, Stanisław Dunin Borkowski (kasztelan połaniecki)",
     "2000 złp, 800 złp",
     "Ciąg dalszy oblaty dekretu lubelskiego z 1682 r. (fol. 162v): szczegółowe rozpatrzenie pretensji Żyda Abrahama z Opola o 2000 złp oraz drugich 800 złp przeciwko Żydom kraśnickim (Wigdorowi i Koplowi), powołanie świadków starszych synagogi lubelskiej oraz nakaz wykonania przysięgi w bóżnicy kraśnickiej według roty podstarościego kraśnickiego (ciąg dalszy na fol. 163r).",
     """[fol. 162v]
[...] opiewa w której sprawie sąd zamkowy kraśnicki kopią pozwanego odrzucił, a teraz przed sądem kasztelana połanieckiego Żyd Abraham okazuje dokumenta na 2000 złp oraz drugie 800 złp na Żydach kraśnickich, żądając egzekucyi. Sąd delegowany nakazuje aby Żydzi kraśniccy Wigdor i Kopel wykonali przysięgę w bóżnicy według roty przez podstarościego kraśnickiego opisanej, po której wykonaniu będą wolni od pretensyi 2000 złp, a w sprawie 800 złp mają stawić dwóch świadków z synagogi lubelskiej..."""),

    (324, "fol. 163r (155 / 163)", "1682",
     "Zakończenie dekretu lubelskiego z 1682 r. (podpis kasztelana S. D. Borkowskiego); sesja po św. Małgorzacie 1682 r.: relacja Wawrzyńca Bachowskiego w sprawie Stanisława Kawrockiego",
     "Stanisław Dunin Borkowski (kasztelan połaniecki), Abraham (Żyd z Opola), Kopel Moskowic, Wawrzyniec Bachowski, Stanisław Kawrocki, Michał Dubielowic",
     "800 złp",
     "Zakończenie oblatowanego dekretu lubelskiego z 1682 r. (nakaz zapłaty 800 złp przez Kopla w razie niestawienia świadków pod rygorem więzienia, podpis i pieczęć kasztelana połanieckiego Stanisława Dunina Borkowskiego); poniżej sesja w środę po św. Małgorzacie 1682 r.: obszerna relacja uczciwego Wawrzyńca Bachowskiego w sprawie śp. Stanisława Kawrockiego i rozliczeń wojennych/podatkowych (z wzmianką o M. Dubielowicu i koniu).",
     """[fol. 163r]
[...] nie stawiając a on ratione tego długu w kajdanach zostaje, tedy po wykonaniu przysięgi Kopel ma złotych 800 za niedziel dwie od daty dzisiejszej oddać pod rygorem więzienia zamkowego.
[Locus Sigilli] Stanisław Dunin Borkowski Kasztelan Połaniecki mp.

Actum Feria Quarta post Festum S. Margaritae Virginis et Martyris A.D. 1682.
Relatio ex parte olim Stanislai Kawrocki.
Honestus Laurentius Bachowski to zeznał iż temu lat niemało gdy ordynacya wracała, były na ten czas wielkie szkody i kradzieże, a Stanisław Kawrocki zapłacił podatek do Lublina i miał konie i klacz, które na rozkaz pana oddał, a resztę u p. Dubielowica zostawił..."""),

    (325, "fol. 163v (155v / 163v)", "1682",
     "Zeznanie T. Nowaka dla Zuzanny Pankowej; Krzysztof Przyłuba vs Maciej Skrzypek; Żyd Heliasz Korzennik vs Wojciech Sosnowski (szubka lisia); Maciej Kępka vs Łukasz Cielak; zeznania W. Gąsiora i J. Pabianka dla J. Liska",
     "Tomasz Nowak, Zuzanna Pankowa, Krzysztof Przyłuba, Maciej Skrzypek, Heliasz Korzennik (Żyd), Wojciech Sosnowski, Maciej Kępka, Łukasz Cielak, Wojciech Gąsior, Jakub Pabianek [?], Jakub Lisek, Wojciech Grymus [Grymuszka?]",
     "-",
     "Pięć wpisów z 1682 r. na fol. 163v: 1) zeznanie sąsiada Tomasza Nowaka z instancji Zuzanny Pankowej o kłótni z żoną Andrzeja Panka; 2) contumacia Macieja Skrzypka z powództwa Krzysztofa Przyłuby; 3) wyrok w sprawie Żyda Heliasza Korzennika przeciwko Wojciechowi Sosnowskiemu o białogłowską lisią szubkę w zastawie (dylacja); 4) sprawa Macieja Kępki przeciw Łukaszowi Cielakowi o ogrodzenie; 5) zeznania Wojciecha Gąsiora i Jakuba Pabianka [?] z instancji Jakuba Liska przeciw Wojciechowi Grymusowi o granice roli.",
     """[fol. 163v]
Testimonium ex parte Zuzanny Pankowej.
Vicinus Tomasz Nowak to pod sumieniem zeznał: Działo się w dzień czwartkowy, widziałem że Panki dwie kłóciły się i wołały gwałtu przed domem...

Inter Hon[estum] Christophorum Przyłuba Actorem et Hon[estum] Mathiam Skrzypek Citat[um].
Pozwany nie stanął przed sądem, skazany na kontumacyą.

Inter Iudaeum Heliam Korzennik Actorem et Albertum Sosnowski Consortem Citat[os].
W sprawie między stronami o białogłowską lisią szubkę w zastawie trzymaną, sąd daje dylacyą na dokumenta i przysięgę.

Inter Laboriosum Mathiam Kępka Actorem et Lucam Cielak Citat[um].
W sprawie o pobicie dzieci i ogrodzenie ogrodu, sąd daje termin do piątku na świadectwo.

Testimonium ex parte Iacobi Lisek Contra Albertum Grymus [Grymuszka?].
1. Vicinus Wojciech Gąsior mieszczanin kraśnicki zeznał pod sumieniem że wiedział iż ten kawałek roli należał do Jakuba Liska.
2. Jakub Pabianek [?] toż potwierdził pod sumieniem.""")
]

cat_map = {
    301: "Poręczenie / Protokół Sądowy",
    302: "Dekret Sądowy (Cech)",
    303: "Protokół Wójt.-Ławn.",
    304: "Protokół Wójt.-Ławn.",
    305: "Protokół Wójt.-Ławn.",
    306: "Rezygnacja / Sprzedaż",
    307: "Protestacja / Sądowe",
    308: "Dekret / Spadek",
    309: "Rezygnacja / Sprzedaż",
    310: "Kwitacja (Bractwo)",
    311: "Zapis Wyderkafu (Bractwo)",
    312: "Areszt / Submisja",
    313: "Zeznania Świadków",
    314: "Zeznania Świadków",
    315: "Pełnomocnictwo / Zeznania",
    316: "Zeznania / Rozliczenie",
    317: "Ugoda (Complanatio) / Dekret",
    318: "Protokół Wójt.-Ławn.",
    319: "Dekret (Przemoc Domowa)",
    320: "Zeznania / Dekret",
    321: "Dekret Sądowy",
    322: "Oblata Dekretu (1682 r.)",
    323: "Oblata Dekretu (1682 r.)",
    324: "Oblata / Relacja (1682 r.)",
    325: "Protokół / Zeznania (1682 r.)"
}

for nr, pag, rok, opis, osoby, kwoty, uwagi, trans in raw_scans:
    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": cat_map.get(nr, "Protokół Wójt.-Ławn."),
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "uwagi": uwagi,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

with open("main_data_j21_part13.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part13.json: {len(main_data)} skanow.")
