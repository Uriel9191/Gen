# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part15.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 375, f"Oczekiwano 375 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (376, "fol. 189r (189)", "1682",
     "Sesja 9 listopada 1682 r.: zeznanie Jana Łacińskiego w sprawie St. Rzackowskiego vs Łukasz Soloy; sesja 10 listopada 1682 r.: Xender vs Macal; sesja 20 listopada 1682 r.: Żyd Heliasz Korzennik vs Stanisław Solecki i Wojciech Borowski (70 złp [?])",
     "Jan Łaciński (młodzieniec), Stanisław Rzackowski, Łukasz Soloy, Xender (Żyd), Andrzej Macal, Heliasz Korzennik (Żyd), Stanisław Solecki, Wojciech Borowski [Bozowski?], Wojciech Borowicz",
     "70 złp [?], 5 złp",
     "Wpisy na fol. 189r: 1) sesja w poniedziałek przed św. Marcinem 1682 r. (9 listopada): zeznanie młodzieńca Jana Łacińskiego o pobiciu Stanisława Rzackowskiego przez Łukasza Soloja i jego synów w dzień Wszystkich Świętych; 2) limitacja do piątku po św. Marcinie; 3) nagłówek sesji połączonej 10 listopada (Xender vs Macal); 4) sesja w piątek przed Ofiarowaniem NMP 1682 r. (20 listopada): sprawa Żyda Heliasza Korzennika przeciw Stanisławowi Soleckiemu i Wojciechowi Borowskiemu o dług za towar.",
     """[fol. 189r]
Actum Feria Secunda ante Festum S. Martini Episcopi prox[ima] Anno 1682.
Testimonium ex parte Stanislai Rzackowski Contra Lucam Solej [Soloy].
Uczciwy Ioannes Łaciński Adolescens to pod sumieniem zeznał, iż w dzień Wszystkich Świętych o godzinie przed wieczorem, gdy szedł przez miasto Stanisław Rzackowski, przyszli Łukasz Soloy z dwoma synami i bili go kijem na wygonie.
Limitantur Causae ad Feriam Sextam post Festum S. Martini Episcopi.

Actum Feria Tertia ante Festum S. Martini Episcopi Coram Off[icio] Composito tam Advocatiali quam Consulari prox[ima] Anni Dni 1682.
Inter Perfidum Xender Actorem et Andream Macal Inculpatum. [nagłówek sprawy]

Actum Feria Sexta ante Festum Presentationis Mariae Virginis prox[ima] Anni 1682.
Inter Perfidum Iudaeum Heliam Korzennik Actorem et Stanislaum Solecki et Albertum Borowski [Bozowski?] Citatos.
Przedłożył Aktor niewierny Żyd Heliasz Korzennik zapis na Stanisława Soleckiego i Wojciecha Borowskiego za towar na złotych siedemdziesiąt [?] i zł 5, o których pozwani nie mogli odpowiedzieć bez Wojciecha Borowicza; Sąd daje termin stronom aby się porachowali."""),

    (377, "fol. 189v (189v)", "1682",
     "Kazimierz Waszkowski vs ławnik Tomasz Pazikiewic (oraz reprotestacja Pazikiewica na żonę Waszkowskiego); sesja 23 listopada 1682 r.: manifestacja wójta Walentego Janaszkowica przeciw Łukaszowi Korbanowskiemu [?] i Ignacemu",
     "Kazimierz Waszkowski [Wasiekowski?], Tomasz Pazikiewic (ławnik), Walenty Janaszkowic (wójt), Łukasz Korbanowski [?], Ignacy",
     "-",
     "Trzy wpisy na fol. 189v: 1) skarga Kazimierza Waszkowskiego [Wasiekowskiego?] w imieniu swoim i żony przeciw ławnikowi Tomaszowi Pazikiewicowi o niesprawiedliwość (dylacja na inkwizycję); 2) reprotestacja Tomasza Pazikiewica przeciw żonie Waszkowskiego o zniewagę urzędu; 3) sesja w poniedziałek przed św. Katarzyną 1682 r. (23 listopada): początek manifestacji wójta Walentego Janaszkowica przeciw Łukaszowi Korbanowskiemu [?] i Ignacemu.",
     """[fol. 189v]
Inter Hnstum Casimirum Waszkowski [Wasiekowski?] Actorem et Fam[atum] Thomam Pazikiewic Citatum.
Przedłożył Aktor skargę imieniem swym i małżonki na pozwanego Tomasza Pazikiewica, iż w dzień niedzielny uczynił mu zniewagę i niesprawiedliwość; pozwany zaprzecza, sąd daje dylacyą stronom na inkwizycyą pod terminem zawitym.

In eadem Dilatione Reprotestatur Thomas Pazikiewic.
Reprotestował się Tomasz Pazikiewic przeciwko samej małżonce Kazimierza Waszkowskiego, która mówiła że niegodzien być ani sędzią ani urzędnikiem.

Actum Feria Secunda ante Festum S. Catharinae Virginis et Mart[yris] Anno Dni 1682.
Manifestatio Fam[ati] Dni Valentini Janaszkowic Advocati et Iudicis Ordinarii Crasn[icensis] Contra Lucam Korbanowski [?] et Ignat[ium] Vagub[undos] Personas.
Sławetny P. Walenty Janaszkowic Wójt Miasta Kraśnika oblicznie stanąwszy przed sądem przeciwko tymże osobom..."""),

    (378, "fol. 190r (190)", "1682",
     "Manifestacja Stanisława Soleckiego i Wojciecha Borowskiego przeciw Tomaszowi Korbanowskiemu, Wojciechowi Kogayowi i Marcinowi Bermiatłowi [?] o zapis na kilkanaście złotych",
     "Stanisław Solecki, Wojciech Borowski, Tomasz Korbanowski, Wojciech Kogay, Marcin Bermiateł [?]",
     "kilkanaście złp",
     "Karta fol. 190r w większości niezapisana (niedokończona manifestacja wójta z fol. 189v), jedynie u dołu krótki wpis manifestacji Stanisława Soleckiego i Wojciecha Borowskiego przeciw Tomaszowi Korbanowskiemu, Wojciechowi Kogayowi i Marcinowi Bermiatłowi [?] o zapis na kilkanaście złotych.",
     """[fol. 190r]
Manifestantur Hnsti Stanislaus Solecki [et] Albertus Borowski Contra Thomam Korbanowski, Albertum Kogay et Mart[inum] Bermiateł [?] o zapis na kilkanaście złotych... [karta w górnej części niezapisana]"""),

    (379, "fol. 190v (190v)", "1682",
     "Sesja 27 listopada 1682 r.: wyrok Żyda Heliasza Korzennika vs St. Solecki i W. Borowski (70 złp 18 gr [?]); Mikołaj Skulator [Mularz] vs Stefan Strycharz; sesja 2 grudnia 1682 r.: zeznania Zofii Sitarskiej, Jana Chrzelewskiego w sprawie Waszkowski vs Pazikiewic",
     "Heliasz Korzennik (Żyd), Stanisław Solecki, Wojciech Borowski, Mikołaj Mularz [Skulator], Stefan Strycharz [Orzecharz?], Kazimierz Waszkowski, Tomasz Pazikiewic, Zofia Sitarska, Mosiek (Żyd), Jan Chrzelewski, Jan Szymowski",
     "70 złp 18 gr [?]",
     "Wpisy na fol. 190v: 1) sesja w piątek po św. Katarzynie 1682 r. (27 listopada): nakaz zapłaty 70 złp 18 gr [?] Żydowi Heliaszowi Korzennikowi przez Stanisława Soleckiego i Wojciecha Borowskiego; 2) sprawa Mikołaja Skulatora [Mularza] vs Stefana Strycharza [Orzecharza?] o pobicie; 3) sesja w środę po św. Andrzeju 1682 r. (2 grudnia): zeznania Zofii żony Sitarskiego oraz sławetnego Jana Chrzelewskiego o zajściu u Żyda Mośka między żoną Waszkowskiego a Tomaszem Pazikiewicem.",
     """[fol. 190v]
Actum Coram Off[icio] Advocati et Scabinorum Iurat[orum] Crasn[icensium] Feria Sexta post Festum S. Catharinae Anno 1682.
Inter Perfidum Iudaeum Heliam Korzennik Actorem et Stanislaum Solecki et Albertum Borowski Citatos.
Ponieważ się to pokazało z wyznania pozwanych, iż są winni Aktorowi złotych polskich siedemdziesiąt y groszy 18 [?], sąd nakazuje aby do świętego Andrzeja oddali pod winami.

Inter Hnstum Nicolaum Skulator [Mulator] Actorem et Stephanum Strycharz [Orzecharz?] Citatum.
Ta sprawa o pobicie i zniewagę zadaną dana jest na dylacyą na postawienie inkwizycyi z obydwu stron.

Actum Feria Quarta post Festum S. Andreae prox[ima] Anno Dni 1682.
Testimonium ex parte Hnsti Casimiri Waszkowski.
Zofia Sitarska [żona Sitarskiego] to zeznała: w niedzielę przeszłą byłam z małżonkiem swoim w domu Mośka Żyda, gdzie przyszedł Kazimierz Waszkowski z małżonką swoją i P. Pazikiewicem, a Kaźmierzowa lżyła Pazikiewica.

2da Relatio ex parte Thomae Pazikiewic.
Sławetny Jan Chrzelewski to zeznał: byłem u Mośka Żyda pospołu z Janem Szymowskim i Pazikiewicem, gdzie przyszła żona Sitarskiego z Waszkowską i słyszałem jak Kaźmierzowa lżyła Pazikiewica."""),

    (380, "fol. 191r (191)", "1682",
     "Relacja Stanisława Szymowskiego na rzecz T. Pazikiewica; zeznania świadków na rzecz Mikołaja Mularza przeciw Stefanowi Strycharzowi (Sobestian Siadkowski, Wojciech Łapczyński alias Kowalczyk, Stanisław Sosnowski)",
     "Stanisław Szymowski [Grymowski?], Tomasz Pazikiewic, Mikołaj Mularz, Stefan Strycharz, Sobestian Siadkowski [Siedlecki?], Mosiek (Żyd), Wojciech Łapczyński [Łapczycki?] alias Kowalczyk, Stanisław Sosnowski [Srokowski?]",
     "-",
     "Dwa główne bloki na fol. 191r: 1) relacja sławetnego Stanisława Szymowskiego [Grymowskiego?] w sprawie zeznań u Żyda Mośka na rzecz Tomasza Pazikiewica; 2) trzy zeznania świadków na rzecz Mikołaja Mularza (1. Sobestian Siadkowski, 2. Wojciech Łapczyński alias Kowalczyk, 3. Stanisław Sosnowski) o bójce wywołanej przez Stefana Strycharza na weselu w domu Żyda Mośka.",
     """[fol. 191r]
Relatio Fmti Stanislai Szymowski [Grymowski?].
Sławetny Stanisław Szymowski zeznał, iż w niedzielę w domu Mośka Żyda słyszał jak Kaźmierzowa Waszkowska lżyła i znieważała Tomasza Pazikiewica bez żadnej przyczyny.

Testimonium ex parte Nicolai [Mulatora / Mularza].
1mus Testis: Uczciwy Sobestian Siadkowski [Siedlecki?] to pod sumieniem zeznał: na weselu w niedzielę w domu Moszkowym stała się zwada między Strycharzem a Mikołajem Mularzem, gdzie Strycharz wyzywał Mularza od pogańskich synów.
2dus Testis: Uczciwy Wojciech Łapczyński [Łapczycki?] alias Kowalczyk to zeznał o weselu Żyda Mośka, iż Strycharz porwał się ze szklanicą na Mularza i chciał go bić.
3tius Testis: Uczciwy Stanisław Sosnowski [Srokowski?] to zeznał zgodnie z Wojciechem Łapczyńskim, że Strycharz rwał się na Mularza."""),

    (381, "fol. 191v (191v)", "1682",
     "Zeznanie Stanisława Goczyńskiego na rzecz Strycharza; wyrok Mikołaj Mularz vs Stefan Strycharz (vadium i więzienie); kontumacja Sobestiana Maślarczyka (inst. Żyda Wigdora, 4 złp); Żyd Gąsiorek vs Marcin Rowernat",
     "Stanisław Goczyński [Górczyński?], Stefan Strycharz, Mikołaj Mularz, Sobestian Maślarczyk [Maślarz?], Wigdor (Żyd), Gąsiorek (Żyd), Marcin Rowernat [Bernat?]",
     "4 złp",
     "Cztery wpisy na fol. 191v: 1) zeznanie Stanisława Goczyńskiego [Górczyńskiego?] na rzecz Stefana Strycharza; 2) wyrok skazujący Stefana Strycharza w sprawie z Mikołajem Mularzem na vadium pokoju, siedzenie przez niedzielę w więzieniu i koszty; 3) kontumacja Sobestiana Maślarczyka z instancji Żyda Wigdora o 4 złp; 4) sprawa Żyda Gąsiorka przeciw Marcinowi Rowernatowi [Bernatowi?] o dług.",
     """[fol. 191v]
Testimonium ex parte Strycharz.
Uczciwy Stanisław Goczyński [Górczyński?] to zeznał, iż na weselu z garncem piwa siedzieli i przyszło do zwady między Mularzem a Strycharzem.

Decretum Inter Nicolaum Mularz Actorem et Stephanum Strycharz Citatum.
Ponieważ się pokazało z inkwizycyi, że pozwany bez żadnej przyczyny porwał się ze szklanicą na Aktora, Sąd skazuje go aby odsiedział przez niedzielę w więzieniu, poniósł nakłady prawne i zakłada vadium pokoju między stronami.

Contumax Hnstus Sobestianus Maślarczyk [Maślarz?] Ex Instantia Iudaei Wigdor ratione Długu Floren[orum] 4.
Zapisano niestawiennictwo Sobestiana Maślarczyka w sprawie o dług 4 złp.

Inter Perfidum Iudaeum Gąsiorek Actorem et Hnstum Martinum Rowernat [Bernat?] Citatum.
W sprawie o dług pożyczony sąd nakazuje pozwanemu oddać należność w terminie prawnym według dekretu."""),

    (382, "fol. 192r (192)", "1682",
     "Sesja 26 listopada 1682 r. przed połączonym sądem radziecko-wójtowskim: dekret po torturach Andrzeja Macala (wytrzymał kwestie, uwolnienie z więzienia)",
     "Xender (Żyd), Andrzej Macal, Mikołaj Macal",
     "-",
     "Przełomowy wyrok na fol. 192r (26 listopada 1682 r.): po przeprowadzeniu tortur (extraordinarias quaestiones) na Andrzeju Macalu, Żyd Xender żądał dalszych gwarancji i poręki od brata Mikołaja, natomiast Macal skarżył się na głodzenie w więzieniu i żądał uwolnienia. Połączony sąd radziecki i wójtowski stwierdza, że Macal wytrzymał tortury i do niczego się nie przyznał, przeto uwalnia go z więzienia (dok. na fol. 192v).",
     """[fol. 192r]
Actum Coram Off[icio] Composito tam Consulari quam Advocatiali Feria Quinta ante Festum S. Andreae Apostoli prox[ima] Anno Dni 1682.
Inter Actorem Perfidum Xender Iudaeum et Andream Macal Inculpatum Decretum.
Na terminie dzisiejszym po odbyciu inkwizycyi i tortur na Andrzeju Macalu wykonanych, podał Aktor na piśmie propozycyą potwierdzając skargę swoją, żądając aby się obwiniony Macal zapisał i zaręczył ludźmi osiadłymi, w tym bratem swoim Mikołajem. Obwiniony Andrzej Macal podał replikę na piśmie prosząc o uwolnienie z więzienia i skarżąc się że go Żyd głodem morzył w więzieniu. Sąd niniejszy zobopólny tak Radziecki jako i Wójtowski zważywszy pilnie sprawę, a zwłaszcza że obwiniony Andrzej Macal w tych kwestyach onę wycierpiał y do niczego się nie przyznał, uwalnia obwinionego z więzienia..."""),

    (383, "fol. 192v (192v)", "1682",
     "Dokończenie dekretu uwalniającego Andrzeja Macala (apelacja Żyda Xendra do Pani Zamoyskiej); poręczenie (Fideiussio) czterech mieszczan za Macala (Jan Grzymała, Wojciech Kominkowic, Jakub Lisek, Sobestian Siadkowski)",
     "Xender (Żyd), Andrzej Macal, Józef Macal, Dorota Zamoyska (Pani), Jan Grzymała [Grymuszka?] (ławnik), Wojciech Kominkowic, Jakub Lisek, Sobestian Siadkowski [Siedlecki?]",
     "10 złp",
     "Dwa wpisy na fol. 192v: 1) dokończenie dekretu połączonego sądu uwalniającego Andrzeja Macala i nakazującego Żydowi Xendrowi zwrot 10 złp kosztów egzekutora; Żyd Xender składa apelację do Jaśnie Wielmożnej Pani [Doroty Zamoyskiej]; 2) Fideiussio za uwolnionego Andrzeja Macala i jego syna Józefa — ręczą na dobrach swoich ławnik Jan Grzymała, Wojciech Kominkowic, Jakub Lisek i Sobestian Siadkowski.",
     """[fol. 192v]
[...] aby mu nikt krzywdy nie czynił ani dzieciom jego; a Żyd Xender ma oddać złotych dziesięć wziętych na egzekutora. Od tego dekretu Żyd apeluje sobie w jednym punkcie do samej Jaśnie Wielmożnej Pani [Doroty Zamoyskiej], którą apelacyą Sąd dopuszcza.

Fideiussio ex parte Inculpati Andreae Macal.
Przed sądem niniejszym Wójtowsko-Ławniczym Kraśnickim stanąwszy obwiniony Andrzej Macal wraz z synem swym Józefem stawia czterech rękojemców: naprzód Jana Grzymałę [Grymuszkę?] ławnika kraśnickiego, Wojciecha Kominkowica mieszczanina kraśnickiego, Jakuba Liska mieszczanina kraśnickiego i Sobestiana Siadkowskiego mieszczanina kraśnickiego, którzy ręczą za Andrzeja Macala na dobrach swoich."""),

    (384, "fol. 193r (193)", "1682",
     "Sesja 4 grudnia 1682 r.: areszt Żyda Wigdora na Wojciechu Kogayu (6 złp); wdowa Pastuszkowa vs Maciej Peonik (6 złp); rezygnacja połowy niwy Grzymałowskiej przez Elżbietę Kuczewiczową dla Szymona Kosińskiego za 50 złp",
     "Wigdor (Żyd), Wojciech Kogay, Pastuszkowa (wdowa), Maciej Peonik, Elżbieta Kuczewiczowa, Wojciech Kuczewicz, Jan Grzymała (opiekun), Szymon Kosiński, Tomasz Kowalik alias Staś, Józef Sandomierski alias Kusz",
     "6 złp, 6 złp, 50 złp",
     "Sesja w święto św. Barbary 1682 r. (4 grudnia): 1) potrójny areszt Żyda Wigdora na uwięzionym Wojciechu Kogayu o 6 złp; 2) submisja Macieja Peonika na oddanie 6 złp wdowie Pastuszkowej; 3) sprzedaż połowy niwy zwanej Grzymałowskiej przez Elżbietę wdowę po Wojciechu Kuczewiczu (w asystencji opiekuna Jana Grzymały) sławetnemu Szymonowi Kosińskiemu za 50 złp (między rolami Tomasza Kowalika alias Stasia i Józefa Sandomierskiego alias Kusza; dok. na fol. 193v).",
     """[fol. 193r]
Actum Feria Sexta in Festo Sanctae Barbarae Virginis et Martyris Anno Dni 1682.
Perfidus Iudaeus Wigdor trinum Arestum ponit Hnsti Alberti Kogay Carcerat[i] pro certo debito Floren[orum] 6 Polonical[ium].

Inter Hnstam Viduam Pastuszkowa Actorem et Mathiam Peonik Citatum.
Ponieważ pozwany Peonik submituje się oddać złotych sześć (zł 6) według targu za rolę w dwie niedziele, Sąd dekretuje aby bez odwłoki oddał.

Hnstae Elisabeth Consorti P. Alberti Kuczewicz Fundi Voti Resignat[io] Fmti Simoni Kosiński.
Przed urzędem i aktami niniejszymi stanęła uczciwa Elżbieta Kuczewiczowa małżonka niegdy Wojciecha Kuczewica, w przytomności opiekuna Jana Grzymały, i przedała sławetnemu Szymonowi Kosińskiemu połowę niwy nazwanej Grzymałowskiej za sumę złotych pięćdziesiąt (50 złp) monety polskiej, leżącą między rolami Tomasza Kowalika alias Stasia z jednej a Józefa Sandomierskiego alias Kusza z drugiej strony..."""),

    (385, "fol. 193v (193v)", "1682",
     "Dokończenie rezygnacji E. Kuczewiczowej; Marcin Dębik vs Jakub Cwieczek; sesja 7 grudnia 1682 r.: submisja Wojciecha Kogaya na 12 złp dla proboszcza konwentu; Żyd Wigdor Erskowic vs Sobestian Maślarczyk",
     "Elżbieta Kuczewiczowa, Szymon Kosiński, Józef Sandomierski alias Kusz, Marcin Dębik, Jakub Cwieczek, Wojciech Kogay, Tomasz Korbanowski (woźny), Sobestian Siadkowski, Jadwiga Kowalska [Kowalikowa], Wigdor Erskowic (Żyd), Sobestian Maślarczyk",
     "12 złp, 40 złp 12 gr [?]",
     "Wpisy na fol. 193v: 1) dokończenie rezygnacji połowy niwy Grzymałowskiej dla Szymona Kosińskiego; 2) Marcin Dębik vs Jakub Cwieczek i żona o słowa zelżywe (dylacja na świadków); 3) sesja 7 grudnia 1682 r.: submisja Wojciecha Kogaya z żoną oraz poręczycieli (woźny Tomasz Korbanowski, Sobestian Siadkowski, Jadwiga Kowalska) na 12 złp dla proboszcza konwentu kraśnickiego; 4) Żyd Wigdor Erskowic vs Sobestian Maślarczyk.",
     """[fol. 193v]
[...] od tego kupca Józefa Sandomierskiego alias Kusza kupioną, ze wszystkimi granicami i prawem wiecznym.

Inter Martinum Dębik Actorem et Iacobum Cwieczek et Consortem eius Citat[os].
W sprawie o słowa zelżywe żonie Aktora zadane, Sąd daje dylacyą na postawienie świadectwa do poniedziałku.

Actum Feria 2da ante Festum Conceptionis B.M.V. [1682].
Submissio Hnsti Alberti Kogay.
Przed Urzędem stanął uczciwy Wojciech Kogay wraz z Tomaszem Korbanowskim woźnym, Sobestianem Siadkowskim i Jadwigą Kowalską [Kowalikową], ręcząc za dług złotych dwanaście (12 złp) należny Wielebnemu Ks. Proboszczowi Konwentu Kraśnickiego.

Inter Perfidum Wigdor Erskowic Actorem et Sobestianum Maślarczyk Citatum.
W sprawie o dług i towar między stronami, sąd udziela dylacyi do przyszłego piątku."""),

    (386, "fol. 194r (194)", "1682",
     "Rezygnacja ogrodu Węgłowskiego na Przedmieściu Podleśnym przez Stanisława Reszkę dla rajcy Stanisława Grymuszki za 100 złp; sprzedaż części roli chałupniczej na niwie Łęczyńskiej przez Stanisława Kawrockiego Maciejowi Peonikowi za 36 złp",
     "Stanisław Reszka, Stanisław Grymuszka (rajca), Stanisław Kawrocki, Maciej Pielaszkiewicz, Wojciech Kogay, Walenty Janaszkowic (wójt), Maciej Peonik, Kuropatwa [?], Stanisław Posławski [?], Wojciech Kowalik alias Pielaszkiewicz",
     "100 złp, 36 złp",
     "Dwie rezygnacje gruntowe na fol. 194r: 1) Stanisław Reszka sprzedaje swój ogród zwany Węgłowskim na Przedmieściu Podleśnym (między drogą Podleśną, folwarkiem P. Dudka/Pielaszkiewicza i ogrodem Wojciecha Kogaya) rajcy kraśnickiemu Stanisławowi Grymuszce za 100 złp; 2) w domu wójta Walentego Janaszkowica Stanisław Kawrocki sprzedaje część roli chałupniczej na niwie zwanej Łęczyńska na Podlesiu Maciejowi Peonikowi za 36 złp.",
     """[fol. 194r]
Resignatio Hnsti Stanislai Reszka Fmti Stanislao Grymuszka Consuli Crasn[icensi].
Przed Urzędem i Aktami niniejszymi stanąwszy Stanisław Reszka zeznał, iż ogród swój własny nabyty od Stanisława Kawrockiego nazwany Węgłowskim, leżący między miedzami i ogrodami na Przedmieściu Podleśnym od drogi pospolitej Podleśnej do folwarku Macieja Pielaszkiewicza a ogrodem Wojciecha Kogaya, przedał sławetnemu Stanisławowi Grymuszce Rajcy Kraśnickiemu na czasy wieczyste za sumę złotych polskich sto (100 złp).

Sub eodem Actu. Resignatio Inter Hon[estum] Stanislaum Kawrocki de Crasn[ik] et Hnstum Mathiam Peonik Suburb[anum] Podlesec[ensem].
W domu sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego Stanisław Kawrocki przedał część roli chałupniczej na Przedmieściu Podlesiu na niwie zwanej Łęczyńska (nabytej od Kuropatwy [?]) między miedzami Stanisława Posławskiego [?] a Wojciecha Kowalika alias Pielaszkiewicza Maciejowi Peonikowi za sumę złotych polskich trzydzieści sześć (36 złp)."""),

    (387, "fol. 194v (194v)", "1682",
     "Wzajemne protestacje z egzekucji sądowej: Stanisław Solecki i Wojciech Borowski vs Wojciech Kogay (o pobicie przez Kogaya i czeladnika Błażeja); reprotestacja i obdukcja ran Wojciecha Kogaya (ławnik Sobestian Balcerowski)",
     "Stanisław Solecki, Wojciech Borowski, Wojciech Kogay, Błażej (czeladnik Kogaya), Heliasz (Żyd), Sobestian Balcerowski (ławnik)",
     "-",
     "Dwie wzajemne protestacje na fol. 194v: 1) Stanisław Solecki i Wojciech Borowski skarżą Wojciecha Kogaya i jego czeladnika Błażeja o pobicie i wypchnięcie z domu podczas egzekucji długu za skóry dla Żyda Heliasza; 2) reprotestacja Wojciecha Kogaya przeciwko Soleckiemu i Borowskiemu o bezprawne najście i pobicie wraz z obdukcją ran Kogaya przez ławnika Sobestiana Balcerowskiego.",
     """[fol. 194v]
Sub eodem Actu. Protestantur Hnsti Stanislaus Solecki [et] Albertus Borowski Contra Hnstum Albertum Kogay.
Stanisław Solecki i Wojciech Borowski protestowali się przeciwko Wojciechowi Kogayowi i Błażejowi czeladnikowi jego, iż gdy na egzekucyą weszli do domu Kogaya o oddanie kilkunastu złotych za skóry Żydowi Heliaszowi, tenże Kogay z czeladnikiem pobili ich i z domu wypchnęli.

Sub eodem Actu. Reprotestatur Hnstus Albertus Kogay Civis Crasn[icensis] Contra Hnstos Stanislaum Solecki et Albertum Borowski.
Wojciech Kogay reprotestował się przeciwko Stanisławowi Soleckiemu i Wojciechowi Borowskiemu o najście na dom jego i pobicie; obdukcya ran przez ławnika Sobestiana Balcerowskiego: na prawym boku i policzku drapanie krwawe i znaki zbite."""),

    (388, "fol. 195r (195)", "1682",
     "Testament Marianny Szafrankowej wdowy po Adamie Szafranku (zapis na kościół farny, podział ćwierci roli między synów Tomasza, Bartosza i Stanisława, dług 15 złp braciom Kempie); sesja 11 grudnia 1682 r.: Borowski vs Kogay; Żyd Korzennik vs Kogay (8 złp)",
     "Marianna Szafrankowa (wdowa), Adam Szafranek (zmarły), Walenty Janaszkowic (wójt), Paweł Norkowski (ławnik), Tomasz Szafranek, Bartosz Szafranek, Stanisław Szafranek, Tomasz Kempa, Bartosz Kempa, Jadwiga Pielaszkowa, Pan Zieliński [?] (opiekun), Wojciech Borowski, Wojciech Kogay, Korzennik (Żyd)",
     "15 złp, 8 złp",
     "Wpisy na fol. 195r: 1) Testamentum seu Ultima Voluntas Marianny Szafrankowej wdowy po Adamie Szafranku spisany przed ławnikiem Pawłem Norkowskim: pochówek przy kościele farnym, zapis ćwierci roli trzem synom (Tomaszowi, Bartoszowi i Stanisławowi) z obowiązkiem spłaty 15 złp braciom Tomaszowi i Bartoszowi Kempie, opiekunem najmłodszego Stanisława mianowany P. Zieliński [?]; 2) sesja 11 grudnia 1682 r.: Borowski vs Kogay (dylacja na inkwizycję) oraz nakaz zapłaty 8 złp Żydowi Korzennikowi przez Kogaya.",
     """[fol. 195r]
Testamentum seu Ultima Voluntas Hnstae Mariannae Szafrankowa Viduae et Olim Hnsti Adami Szafranek Civis Voti.
Z rozkazania P. Walentego Janaszkowica Wójta Kraśnickiego przybył Paweł Norkowski Ławnik Kraśnicki z pisarzem na żądanie uczciwej Marianny Szafrankowej wdowy po niegd. Adamie Szafranku, która chora na ciele ale na umyśle zdrowa czyni testament: duszę oddaje Bogu, ciało prosi pochować przy kościele farnym kraśnickim; ćwierć roli na trzech synów leguje: Tomasza, Bartosza i Stanisława, aby spłacili dwie braci Tomaszowi i Bartoszowi Kempie dług złotych piętnaście (zł 15) po Jadwidze Pielaszkowej, a opiekunem najmłodszego Stanisława wyznacza P. Zielińskiego [?].

Actum Feria Sexta ante Festum S. Luciae Virg[inis] et Mart[yris] prox[ima] Anno Dni 1682.
Inter Hnstum Albertum Borowski Actorem et Hnstum Kogay Citatum.
W sprawie o pobicie i najście w domu, Sąd po wysłuchaniu skargi odkłada sprawę do poniedziałku na inkwizycyą.

Inter Perfidum Iudaeum Korzennik Actorem et Hnstum Albertum Kogay Citatum.
Ma pozwany oddać Aktorowi złotych ośm (zł 8) w poniedziałek pod winami i więzieniem."""),

    (389, "fol. 195v (195v)", "1682",
     "Żyd Wigdor vs Sobestian Maślarczyk o 36 złp (wyjazd furmanem do Żmigrodu i Wrocławia); kontumacja Grzegorza Polaka (26 złp); sesja 14 grudnia 1682 r.: Borowski vs Kogay; Żyd Dorek vs Sobestian Studnicki; wyrok Wigdor vs Maślarczyk (spłata w 3 ratach po 6 złp)",
     "Wigdor (Żyd), Sobestian Maślarczyk (furman), Grzegorz Polak, Heliasz Srebrnicki [Korzennik?] (Żyd), Wojciech Borowski, Wojciech Kogay, Dorek [Dorotka?] (Żyd), Sobestian Studnicki",
     "36 złp, 26 złp, 14 złp [?], 3 raty po 6 złp",
     "Pięć wpisów na fol. 195v: 1) dylacja w sprawie Żyda Wigdora przeciw furmanowi Sobestianowi Maślarczykowi o 36 złp (podróż do Żmigrodu i Wrocławia na Śląsku); 2) kontumacja Grzegorza Polaka o 26 złp; 3) sesja w poniedziałek po św. Łucji 1682 r. (14 grudnia): Borowski vs Kogay (przysięga); 4) protestacja Żyda Dorka przeciw Sobestianowi Studnickiemu o pobicie w sieni; 5) dekret nakazujący Maślarczykowi spłatę reszty długu Żydowi Wigdorowi w trzech ratach po 6 złp.",
     """[fol. 195v]
Inter Perfidum Iudaeum Wigdor Actorem et Sobestianum Maślarczyk Citatum.
Dana dylacya stronom obydwóm do poniedziałku, gdyż pozwany pojechał do Żmigrodu i był furmanem na Śląsku we Wrocławiu, a sprawa jest o złotych 36.

Contumax Hnstus Gregorius Polak Ex Instantia Perfidi Iudaei Heliae Srebrnicki [Korzennik?] ratione certi debiti Floren[orum] 26.

Actum Feria Secunda post Festum S. Luciae Virginis et Martyris prox[ima] Anno Dni 1682.
Inter Hnstum Albertum Borowski Actorem et Hnstum Albertum Kogay Citatum.
Ta sprawa o pobicie odesłana do przysięgi i inkwizycyi.

Protestatur Perfidus Iudaeus Dorek [Dorotka?] Contra Sobestianum Studnicki.
Żyd Dorek mieszczanin kraśnicki protestował się przeciwko uczciwemu Sobestianowi Studnickiemu o uderzenie w sieni.

Inter Perfidum Wigdor Actorem et Hnstum Sobestianum Maślarczyk Citatum Decretum.
Ponieważ się pokazało z inkwizycyi, iż pozwany jako furman do Wrocławia oddał złotych 14 [?], resztę długu ma spłacić w trzech ratach po złotych sześć (zł 6) co kwartał."""),

    (390, "fol. 196r (196)", "1682",
     "Rezygnacja placu na ulicy Lubelskiej przez Andrzeja Macala na rzecz Żyda Berka Koplowicza za 60 złp; protestacja i obdukcja ran Żyda Wigdora przeciw Sobestianowi Studnickiemu (obrona Żyda Chaima)",
     "Andrzej Macal, Berek [Peretz] Koplowicz (Żyd), Ćmul (malarz), Sobestian Studnicki, Wigdor (Żyd), Chaim (Żyd)",
     "60 złp",
     "Dwa wpisy na fol. 196r (14 grudnia 1682 r.): 1) Andrzej Macal (uwolniony niedawno po torturach) sprzedaje swój plac na ulicy Lubelskiej między domem Malarza Ćmula a kupcem Berkiem niewiernemu Żydowi Berkowi [Peretzowi] Koplowiczowi za 60 złp; 2) protestacja i obdukcja ran Żyda Wigdora przeciwko Sobestianowi Studnickiemu, który napastował Żyda Chaima i pobił Wigdora.",
     """[fol. 196r]
Sub eodem Actu. Resignatio Hnsti Andreae Macal Perfido Iudaeo Berek [Peretz] Koplowicz.
Przed urzędem i aktami niniejszymi stanąwszy oblicznie Andrzej Macal zeznał, iż swój własny plac na ulicy Lubelskiej leżący między domami z jednej strony Malarza Ćmula a z drugiej strony kupca Berka, przedał niewiernemu Żydowi Berkowi [Peretzowi] Koplowiczowi za sumę złotych polskich sześćdziesiąt (60 złp) na czasy wieczyste.

Protestatur Perfidus Iudaeus Wigdor Contra Hnstum Sobestianum Studnicki.
Żałobliwie protestował się niewierny Żyd Wigdor przeciwko Sobestianowi Studnickiemu, iż ten chciał bić Żyda Chaima i wybić okno w domu jego, a gdy Wigdor chciał bronić Chaima, Studnicki pobił go ciężko; obdukcya ran na czole, rękach i nadgarstku."""),

    (391, "fol. 196v (196v)", "1682",
     "Sesja 23 grudnia 1682 r.: Wojciech Kogay vs Wojciech Borowski (odesłanie po świętach); Limitatio Causarum z okazji Świąt Bożego Narodzenia 1682 r. z mandatu wójta Walentego Janaszkowica do piątku po Trzech Królach 1683 r.",
     "Wojciech Kogay, Wojciech Borowski, Walenty Janaszkowic (wójt)",
     "-",
     "Dwa wpisy na fol. 196v (23 grudnia 1682 r.): 1) odesłanie sprawy pobicia między Wojciechem Kogayem a Wojciechem Borowskim na okres po świętach Bożego Narodzenia; 2) Limitatio Causarum z rozkazania wójta Walentego Janaszkowica z powodu zbliżających się świąt Bożego Narodzenia aż do piątku po święcie Trzech Króli w roku 1683.",
     """[fol. 196v]
Actum Feria Quarta ante Vigiliam Nativitatis Iesu Christi prox[ima] Anno Dni 1682.
Inter Albertum Kogay Actorem et Albertum Borowski Citatum.
Ta sprawa o pobicie i najście między stronami zostaje odesłana po świętach Bożego Narodzenia Pańskiego na najbliższą sesyą.

Limitatio Causarum ob Imminentia Festa Sollennia Nativitatis Iesu Christi ex Mandato Fam[ati] Dni Valentini Janaszkowic Iudicis et Advocati Ordinarii, post Festum Trium Regum ad Feriam Sextam prox[ime] ventur[am] Anni Millesimi Sexcentesimi Octuagesimi Tertii."""),

    (392, "fol. 197r (197)", "1683",
     "Otwarcie roku sądowego 1683 (8 stycznia): Wielki Sąd Gajony po limitacji pod przewodnictwem wójta Walentego Janaszkowica i przysięgłych ławników kraśnickich",
     "Walenty Janaszkowic (wójt)",
     "-",
     "Ozdobna strona tytułowa otwierająca akta roku 1683 (fol. 197r): Incipit Annus Domini 1683 — pierwsza sesja Wielkiego Sądu Gajonego po limitacji świątecznej (piątek po Trzech Królach, 8 stycznia 1683 r.) przed wójtem i sędzią ordynaryjnym kraśnickim Walentym Janaszkowicem oraz ławnikami przysięgłymi.",
     """[fol. 197r]
Incipit Annus Domini Millesimus Sexcentesimus Octogesimus Tertius [1683].
Post Limitationem Causarum Prima Sessio.
Actum Coram Off[icio] Necessario Magno Bannito Legitime Celebrato per Fam[atum] Dominum Valentinum Janaszkowic Advocatum et Iudicem Ordinarium Crasnicensem et Scabinos Iuratos Crasn[icenses] Latere eius assidentes. Iuvante Feliciter."""),

    (393, "fol. 197v (197v)", "1683",
     "Zeznania świadków na rzecz Wojciecha Kogaya w sprawie najścia podczas egzekucji przez W. Borowskiego i St. Soleckiego (Stanisław Kaczorowski, Adam Potocki, Tomasz Banaszek, Maciej Kempka, Wojciech Świerszczek)",
     "Wojciech Kogay, Stanisław Kaczorowski [Kaczkowski?], Adam Potocki, Wojciech Borowski, Stanisław Solecki, Tomasz Banaszek, Maciej Kempka, Wojciech Świerszczek [Świerszczowicz?]",
     "-",
     "Pięć relacji świadków na fol. 197v z instancji Wojciecha Kogaya o najściu i bójce podczas egzekucji w jego domu: 1) Stanisław Kaczorowski [Kaczkowski?]; 2) Adam Potocki; 3) Tomasz Banaszek (o braniu kożucha przez Borowskiego); 4) pracowity Maciej Kempka; 5) Wojciech Świerszczek [Świerszczowicz?].",
     """[fol. 197v]
Relatio ex parte Alberti Kogay.
1mus Testis: Uczciwy Stanisław Kaczorowski [Kaczkowski?] mieszczanin kraśnicki zeznał, iż nic więcej nie widział oprócz tego co słyszał o pobiciu.
2da Relatio: Uczciwy Adam Potocki zeznał, iż będąc z urzędu na egzekucyi w domu Kogaya widział jak przyszli Borowski i Solecki po kożuch i doszło do zwady.
3tia Relatio: Uczciwy Tomasz Banaszek zeznał, iż przyszedł z rana do Kogaya garbarza i widział jak Borowski brał kożuch i bił Kogaya.
4tus Testis: Pracowity Mathiasz Kempka zeznał o krzykach z domu Kogaya i wyjściu Borowskiego.
5tus Testis: Uczciwy Wojciech Świerszczek [Świerszczowicz?] zeznał o przyjściu Soleckiego i Borowskiego na egzekucyą i szarpaninie o kożuch."""),

    (394, "fol. 198r (198)", "1683",
     "Zeznania na rzecz Wojciecha Borowskiego vs Wojciecha Kogaya (Sobestian Słowiecki, Stanisław Solecki) o pobicie przy egzekucji z rozkazu cechmistrza za dług Żydowi Heliaszowi; odesłanie sprawy do ksiąg",
     "Wojciech Borowski, Wojciech Kogay, Sobestian Słowiecki [Słoniecki?], Stanisław Solecki, Błażej (czeladnik Kogaya), Heliasz (Żyd)",
     "-",
     "Trzy wpisy na fol. 198r: 1) relacja Sobestiana Słowieckiego [Słonieckiego?] wysłanego przez cechmistrza na egzekucję do Wojciecha Kogaya (o rzuceniu się Kogaya i czeladnika Błażeja na Borowskiego); 2) relacja Stanisława Soleckiego potwierdzająca zeznanie Słowieckiego; 3) odesłanie sprawy Borowskiego vs Kogaya do ksiąg przed wydaniem wyroku.",
     """[fol. 198r]
Relatio ex parte Hnsti Alberti Borowski.
1mus Testis: Uczciwy Sobestian Słowiecki [Słoniecki?] to pod przysięgą zeznał: z rozkazania P. Cechmistrza naszego posłany na egzekucyą z dekretu sądu wójtowskiego z Borowskim i Soleckim do Wojciecha Kogaya o niezapłacenie skór Żydowi Heliaszowi; tam Kogay z czeladnikiem swoim Błażejem rzucili się na Borowskiego i wyrzucili go z domu.
2da Relatio: Uczciwy Stanisław Solecki zeznał słowo w słowo jako i Sobestian Słowiecki, iż Kogay nazwał Borowskiego złodziejem i rozbójnikiem.

Inter Hnstum Albertum Borowski Actorem et Hnstum Albertum Kogay Citatum.
W sprawie o pobicie między stronami Sąd wysłuchał relacyi i nakazał odesłać sprawę do ksiąg przed osądzeniem."""),

    (395, "fol. 198v (198v)", "1683",
     "Protestacja Żyda Abisa Gąsiorka vs Szymon Solecki; sesja 8 stycznia 1683 r. (w oktawie Trzech Króli): pięć zeznań w sprawie pobicia Wojciecha Kanaszkowica przez Żydów Feliksa i Gąsiorka w Bramie Murowanej",
     "Abis [Abus?] Gąsiorek (Żyd), Szymon Solecki, Wojciech Kanaszkowic [Janaszkowic?], Stanisław Solecki, Feliks (Żyd), Sobestian Słowiecki [Słoniecki?], Ewa Borowikowa, Wojciech Borowik [Borowski], Stanisław Solecki [Jan Czerwoniak?]",
     "-",
     "Wpisy na fol. 198v: 1) protestacja Żyda Abisa Gąsiorka przeciw Szymonowi Soleckiemu o uderzenie w piersi i zabranie chustki; 2) sesja 8 stycznia 1683 r.: pięć zeznań świadków (Stanisław Solecki, Sobestian Słowiecki, Ewa Borowikowa, Szymon Solecki, Stanisław Solecki Czerwoniak) o zwadzie na jarmarku w Trzech Króli w Bramie Murowanej, gdzie Żyd Feliks z Gąsiorkiem bili Wojciecha Kanaszkowica (dok. na fol. 199r).",
     """[fol. 198v]
Protestatur Perfidus Iudaeus Abus [Abis?] Gąsiorek Contra Simonem Solecki.
Żałobliwie protestował się przeciwko Szymonowi Soleckiemu o uderzenie w piersi i zabranie chustki z kieszeni.

Actum Crasnicii Coram Off[icio] Advocati Feria Sexta infra Octavam SS. Trium Regum [1683].
Inquisitio ex parte Fmti Alberti Kanaszkowic [Janaszkowic?].
1mus Testis: Uczciwy Stanisław Solecki zeznał o jarmarku w Trzech Króli, o wielkiej zwadzie w Bramie Murowanej, gdzie bili Kanaszkowica Żyd Feliks z Gąsiorkiem.
2dus Testis: Uczciwy Sobestian Słowiecki [Słoniecki?] zeznał, iż w bramie Żyd Feliks bił Kanaszkowica.
3tius Testis: Uczciwa Ewa Borowikowa małżonka Wojciecha Borowika [Borowskiego] zeznała o biciu Kanaszkowica w bramie przez Żyda Feliksa.
4tus Testis: Uczciwy Szymon Solecki potwierdził zeznania o biciu w bramie przez Żyda Feliksa.
5tus Testis: Uczciwy Stanisław Solecki Czerwoniak [?] zeznał o krzyku gwałtu w bramie..."""),

    (396, "fol. 199r (199)", "1683",
     "Dokończenie zeznania o pobiciu Kanaszkowica; sesja 15 stycznia 1683 r.: zeznanie Grzegorza Sęka dla Żyda Mośka vs Macieja Pielaszkiewica; kontumacja Szymona Soleckiego; proces Macieja Dankiewica z Opola vs Macieja Pielaszkiewica o 110 złp [?] po Wojciechu Furmanie z Tarnogrodu",
     "Feliks (Żyd), Wojciech Kanaszkowic, Grzegorz Sęk [Sękowski?], Mosiek (Żyd), Maciej Pielaszkiewicz, Szymon Solecki, Abraham (Żyd), Maciej Dankiewic (z Opola), Wojciech Furman (z Tarnogrodu), Marcin Pielaszkiewicz, Jan Grudniewic",
     "110 złp [55 złp?]",
     "Wpisy na fol. 199r: 1) dokończenie zeznania o pobiciu Kanaszkowica przez Żyda Feliksa; 2) sesja 15 stycznia 1683 r.: zeznanie Grzegorza Sęka [Sękowskiego?] o rzucaniu kamieniami u Moszkowej przez chłopców Pielaszkiewica; 3) kontumacja Szymona Soleckiego (inst. Żyda Abrahama); 4) początek obszernego procesu Macieja Dankiewica z Opola przeciw Maciejowi Pielaszkiewiczowi o dług po Wojciechu Furmanie z Tarnogrodu (wzmianka o Marcinie Pielaszkiewicu i Janie Grudniewicu; dok. na fol. 199v).",
     """[fol. 199r]
[...] gdzie kilku Żydów w tejże bramie bili kijami Kanaszkowica, a osobliwie Żyd Feliks wyrwał kij Jędrzejowi [?] i wołał: Na Kanaszka złodzieja!

Actum Feria Sexta 15ta Ianuarii Anno Dni 1683.
Testimonium ex parte Perfidi Moszek Contra Mathiam Pielaszkiewic.
Uczciwy Grzegorz Sęk [Sękowski?] zeznał, iż przed trzema niedzielami u Moszkowej dwóch chłopców od Pielaszkiewica przyszło i ciskali kamieniami.

Inter Moszkowa Actorem et Mathiam Pielaszkiewic Citatum.
Dana dylacya pozwanemu na bliższą kadencyą na postawienie świadectwa.

Contumax Simon Solecki Ex Instantia Iudaei Abraham.

Inter Mathiam Dankiewic Civ[em] de Opole Actorem et Mathiam Pielaszkiewic Civem Crasn[icensem] Citatum.
W sprawie między Maciejem Dankiewicem mieszczaninem z Opola Aktorem a Maciejem Pielaszkiewiczem pozwanym o dług po Wojciechu Furmanie z Tarnogrodu (z wzmianką o Marcinie Pielaszkiewicu i Janie Grudniewicu)..."""),

    (397, "fol. 199v (199v)", "1683",
     "Dokończenie procesu Macieja Dankiewica z Opola vs Macieja Pielaszkiewica: nakaz zapłaty długu 110 złp i uwolnienie osadzonego w więzieniu Jana Grudniewica za poręką",
     "Maciej Dankiewic (z Opola), Maciej Pielaszkiewicz, Wojciech Furman (z Tarnogrodu), Marcin Pielaszkiewicz, Jan Grudniewic",
     "110 złp",
     "Dalszy ciąg i sentencja wyroku na fol. 199v w sprawie Macieja Dankiewica z Opola przeciwko Maciejowi Pielaszkiewiczowi o dług po Wojciechu Furmanie z Tarnogrodu: sąd nakazuje Pielaszkiewiczowi zapłatę należności i uwalnia Jana Grudniewica z więzienia za poręczeniem mieszczan.",
     """[fol. 199v]
[...] z dochodzeniem długu po Wojciechu Furmanie z Tarnogrodu, gdzie też mowa o Marcinie Pielaszkiewicu i Janie Grudniewicu oraz sumie złotych sto dziesięć (110 złp). Sąd niniejszy po wysłuchaniu stron nakazuje pozwanemu Maciejowi Pielaszkiewiczowi zadośćuczynić Aktorowi Dankiewicowi, a osadzonego w więzieniu Jana Grudniewica uwalnia za poręką mieszczan kraśnickich."""),

    (398, "fol. 200r (200)", "1683",
     "Poręczenie (Fideiussio ex Carcere) sześciu mieszczan kraśnickich za uwolnionego z więzienia Jana Grudniewica (Paweł Kominkowski, Stanisław Kawrocki, Wojciech Kominkowic, Wojciech Borowski, Jakub Młynarczyk, Wojciech Chudzik) w sprawie 110 złp Macieja Pielaszkiewicza",
     "Jan Grudniewic, Paweł Kominkowski [Klonowski?], Stanisław Kawrocki, Wojciech Kominkowic, Wojciech Borowski, Jakub Młynarczyk, Wojciech Chudzik, Maciej Pielaszkiewicz, Bartłomiej Grudniewic, Zofia Grudniewicowa",
     "110 złp",
     "Wpis poręczenia (Fideiussio ex Carcere Ioannes Grudniewic) na fol. 200r (15 stycznia 1683 r.): sześciu obywateli kraśnickich ręczy za uwolnionego z więzienia Jana Grudniewica w sprawie submisji na 110 złp z instancji Macieja Pielaszkiewicza; u dołu własnoręczny podpis Jana Grudniewica w imieniu własnym, ojca Bartłomieja i żony Zofii (uwaga kodykologiczna: brak klatki fol. 200v między #398 a #399).",
     """[fol. 200r]
Fideiussio ex Carcere Ioannes Grudniewic.
Przed Urzędem i Aktami niniejszymi Wójtowskimi stanąwszy osobiście sławetni mężowie: Paweł Kominkowski [Klonowski?], Stanisław Kawrocki, Wojciech Kominkowic, Wojciech Borowski, Jakub Młynarczyk i Wojciech Chudzik obywatele kraśniccy, ręczą za sobą za Jana Grudniewica, który był w więzieniu osadzony od sławetnego Macieja Pielaszkiewica o nieoddanie pewnej submisyi na złotych sto dziesięć (110 złp) według dekretu z piątku 15 stycznia 1683 r.

Ja Jan Grudniewic y swoim y Rodzica mego Bartłomieja y małżonki mey Zophiey imieniem na wyżej opisane punkta podpisuję się: Jan Grudniewic, Bartłomiej Grudniewic, Zofia Grudniewicowa."""),

    (399, "fol. 201r (201) [brak klatki fol. 200v]", "1683",
     "Dokończenie klauzuli poręczenia za J. Grudniewica; sesja 18 stycznia 1683 r.: protestacja Macieja Ziółkowskiego alias Kowala vs Sobestian Stadnicki; prowizorowie szpitala vs Grzegorz Polak (100 złp) oraz vs Sobestian Bąb o czynsz z roli kupionej od Jana Grymuzy",
     "Jan Grudniewic, Maciej Pielaszkiewicz, Maciej Ziółkowski [Dziubkowski?] alias Kowal, Sobestian Stadnicki, prowizorowie szpitala, Grzegorz Polak, Sobestian Bąb [Bub?], Jan Grymuza",
     "100 złp",
     "Wpisy na fol. 201r (brak klatki fol. 200v): 1) dokończenie klauzuli o kwicie dla Jana Grudniewica; 2) sesja w poniedziałek przed św. Fabianem i Sebastianem 1683 r. (18 stycznia): protestacja Macieja Ziółkowskiego alias Kowala przeciw Sobestianowi Stadnickiemu o zniewagę słowną; 3) sprawa prowizorów szpitala przeciw Grzegorzowi Polakowi o 3-letnią prowizję od 100 złp; 4) sprawa prowizorów szpitala przeciw Sobestianowi Bąbowi [Bubowi?] o czynsz z roli kupionej od Jana Grymuzy.",
     """[fol. 201r]
[...] y ze wszelkiemi kosztami i szkodami, gdyby Jan Grudniewic nie zadośćuczynił Maciejowi Pielaszkiewiczowi; a po zapłaceniu długu ma być kwit prezentowany.

Actum Feria Secunda ante Festum SS. Fabiani et Sebastiani Martyr[um] Anno Dni 1683.
Protestatur Hnstus Mathiasz Ziółkowski [Dziubkowski?] alias Kowal Contra Sobestianum Stadnicki.
Do urzędu i akt niniejszych stanąwszy Maciej Ziółkowski alias Kowal protestował się przeciwko Sobestianowi Stadnickiemu o zelżywe słowa (nazwanie go kurwym synem i czarownikiem).

Inter Provisores Hospitalis Actores et Hnstum Gregorium Polak Citatum.
W sprawie o nieoddanie prowizyi przez lat trzy od sumy złotych 100 na rzecz szpitala, Sąd udziela pozwanemu ostatniej dylacyi do przyszłej kadencyi.

Inter Provisores Hospitalis Crasn[icensis] Actores et Hnstum Sobestianum Bąb [Bub?] Citatum.
W sprawie o niepłacenie czynszu z roli przez lat kilkanaście, pozwany odpowiada iż tę rolę kupił od Jana Grymuzy i prosi dylacyi do dwóch niedziel na stawienie ewiktorów."""),

    (400, "fol. 201v (201v)", "1683",
     "Sesja 22 stycznia 1683 r. przed połączonym sądem radziecko-wójtowskim: dekret skazujący Wojciecha Kogaya w sprawie z Wojciechem Borowskim (przeprosiny w cechu i grzywny); relacje Stanisława Kawrockiego i Krzysztofa Przyłuby o Janie Pacanowskim",
     "Wojciech Borowski, Wojciech Kogay, Heliasz (Żyd), Stanisław Kawrocki, Balcer [?] (zmarły), Jan Pacanowski, Zofia (dziewka), Krzysztof Przyłuba, Ignacy, Dankowic",
     "-",
     "Wpisy na fol. 201v (22 stycznia 1683 r.): 1) wyrok połączonego sądu radzieckiego i wójtowskiego w sprawie Wojciecha Borowskiego przeciwko Wojciechowi Kogayowi o pobicie i zniewagę podczas egzekucji długu za skóry Żyda Heliasza — skazanie Kogaya na grzywny sądowe, publiczne przeprosiny w cechu i koszty; 2) relacje Stanisława Kawrockiego oraz Krzysztofa Przyłuby dotyczące kwestii z udziałem Jana Pacanowskiego, dziewki Zofii, Ignacego i Dankowica.",
     """[fol. 201v]
Actum Coram Off[icio] Composito tam Consulari quam Advocatiali Feria Sexta post Festum SS. Fabiani et Sebastiani Martyr[um] Anno Dni 1683.
Inter Hnstum Albertum Borowski Actorem et Hnstum Albertum Kogay Citatum Decretum.
W sprawie o pobicie na egzekucyi za skóry Żydowi Heliaszowi między Wojciechem Borowskim a Wojciechem Kogayem, Sąd niniejszy zobopólny uznaje winę pozwanego Kogaya za zniewagę i nazwanie Borowskiego złodziejem, skazując go na grzywny sądowi i publiczne przeprosiny w cechu oraz zapłatę kosztów.

Relatio Hnsti Stanislai Kawrocki.
Uczciwy Stanisław Kawrocki zeznał o kwestyach nieboszczyka Balcera [?] i Jana Pacanowskiego, folwarku oraz dziewce Zofii.

Relatio Christophori Przyłuba.
Uczciwy Krzysztof Przyłuba zeznał o tym, jak P. Jan Pacanowski przybrał sobie Ignacego i Dankowica i chciał się bić.""")
]

cat_map = {
    376: "Zeznania / Dług Żydowski",
    377: "Skarga / Reprotestacja / Manifestacja",
    378: "Manifestacja Sądowa",
    379: "Dekret / Zeznania Świadków",
    380: "Zeznania Świadków",
    381: "Dekret / Kontumacja / Dług",
    382: "Połączony Sąd / Uwolnienie po Torturach",
    383: "Apelacja / Fideiussio (Poręczenie)",
    384: "Areszt / Rezygnacja (50 złp)",
    385: "Submisja / Dług dla Konwentu",
    386: "Rezygnacje Gruntowe (Podlesie)",
    387: "Protestacja / Reprotestacja / Obdukcja",
    388: "Testament (Ultima Voluntas) / Dekret",
    389: "Dylacja / Kontumacja / Dekret",
    390: "Rezygnacja (60 złp) / Obdukcja Ran",
    391: "Limitatio Causarum (Boże Narodzenie 1682)",
    392: "Otwarcie Roku Sądowego 1683",
    393: "Zeznania Świadków (Egzekucja)",
    394: "Zeznania Świadków (Egzekucja)",
    395: "Inkwizycja (Bójka w Bramie Murowanej)",
    396: "Zeznania / Proces z Opola (110 złp)",
    397: "Dekret (Proces z Opola, 110 złp)",
    398: "Fideiussio ex Carcere (Poręczenie)",
    399: "Protestacja / Prowizorowie Szpitala",
    400: "Połączony Sąd / Dekret Cechowy"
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

with open("main_data_j21_part16.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part16.json: {len(main_data)} skanow.")
