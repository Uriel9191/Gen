# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part8.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 200, f"Oczekiwano 200 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (201, "fol. 99r (91 / 99)", "1678",
     "Protestacja Z. Płazowej [Płaszkowej?] o pożar i spalenie rzeczy; A. Panek vs T. Jaszek (odroczenie przysięgi); contumacia W. Kogaya i J. Bachowskiego",
     "Paweł Różyński, T. Jaszek [Tchórzowski?], Zofia Płazowa [Płaszkowa?], Andrzej Panek, Tomasz Jaszek, Wojciech Kogay [Kogaj?], Jan Bachowski [Bąkowski?], Wawrzyniec Rzątkowski [Łątkowski?]",
     "-",
     "Wpis na początku karty o proteście Pawła Różyńskiego; protestacja pracowitej Zofii Płazowej [Płaszkowej?] o pożar, w którym spaliły się rzeczy, oraz skarga przeciwko wójtowi/sąsiadom; dekret po św. Marcinie 1678 r. w sprawie Andrzeja Panka przeciwko Tomaszowi Jaszkowi (dylacja do przyszłego sądu z przyrzeczeniem przysięgi na imaginie krzyża św., że zboża ani parobek, ani gospodarz nie brał); dwie kontumacje: Wojciecha Kogaya z instancji Szymona [?] oraz Jana Bachowskiego z instancji Wawrzyńca Rzątkowskiego.",
     """[fol. 99r]
Inter Paulum Rożyński Actorem et [Tomasz Jaszek / Tchórzowski?] Citat[um].
Sub eodem Actu.
Do Urzędu y Akt n[iniejszych] przyszedszy Uczciwa Zofia Płazowa [Płaszkowa?] protestowała się przeciwko Kopii [Kopie?] którzy pod ten ogień w nocy rozespanej rzeczy brali, łupili, a osobliwie do rodzonej siostry swojej, także wiele rzeczy tudzież pieniądze przywłaszczyła, o co się niektórzy dobrze poznali, dla czego protestuje się o szkodę swoją y krzywdę [...].

Actum Crasnicii coram Off[ici]o Advocati[ali] et Scabin[ali] Iurator[um] Feria Secunda post Festum S. Martini Episcopi prox[ima] Anno Dni 1678.
Inter Andream Panek Actorem et Jaszek [Tomasz] Citat[um].
Ponieważ innych Dokumentów na obronienie swoje nie pokazuje, tylko niektórych podobieństw do pokazania słów swoich potrzebuje, przeto Persona według Prawa opisanego od przysięgi pozwanej nie odważa się. Przysięgę nakazuje in eam Iuramenti Rotham ad Imaginem Crucifixi, że do tego żyta Pankowego y słomy z którego nie brał y nie wie, także parobek jego w tejże sprawie za koniem tegoż zboża nie brał ani Gospodarz jego y ani nie wie. Która to przysięga ma być wykonana przy bytności Aktora y Pozwanego. Terminus pro iuramento sub Termino prox[imo] peremptorie.

Albertus Kogay Contumax Ex Instantia Simonis [...].
I[dem] quod Terminum suum habens non comparens neq[ue] per se neq[ue] per Plenipotentem est in ratione causa condemnatus uti prima Vice. D[ecretum] est Cont[umax].

Hon[estus] Ioannes Bachowski [Bąkowski?] Contumax Ex Instantia Vicini Wawrzeńca Łątkowskiego [Rzątkowskiego?] według relacyi sługi. Gdyż przyszedłszy nie stanął y owszem rekurs podniósł sądu, co sprawę jego odaje wolno go jego w środku rynku wziąć do sądu."""),

    (202, "fol. 99v (91v / 99v)", "1678",
     "Skarga Żyda J. Łazowicza przeciwko J. Szewcowi i Glinom o kradzież kramu/szafy wina; wpisy sesji przed św. Katarzyną, św. Andrzejem i Niepokalanym Poczęciem NMP 1678 r.",
     "Jakub Łazowic [Łazowicki?] (Żyd), Jan Szewc [?], Glinowie [?]",
     "-",
     "Sesja w środę przed św. Katarzyną 1678 r.: skarga Żyda Jakuba Łazowica (z synem?) o kradzież towaru/wina przeciwko pozwanym, którzy do tego się nie przyznają — sąd nakazuje oczyszczenie przysięgą; poniżej nagłówki kolejnych sesji sądowych z końca 1678 r.: poniedziałek przed św. Andrzejem Apostołem 1678 r. oraz środa przed Niepokalanym Poczęciem NMP 1678 r. (bez dalszych wpisów, karta w dolnej części wyblakła/pusta).",
     """[fol. 99v]
Actum Crasnicii coram Off[ici]o Advocat[iali] et Scabin[ali] Iurat[orum] Feria Quarta ante Festum S. Catharinae Virg[inis] et Mart[yris] prox[ima] Anno Dni 1678.

Przedłożył skargę Wierny Jakub Łazowic [Łazowicki?] (Żyd) z synem swoim [?] na N. Szewca [?] o kradzenie szafy dającej wina, i glinom [Glinom?], a iż sami do tego się nie przyznawają, lubo żadnego dokumentu nie masz, jednakże dla niektórych koneksyi mają przysiąc samo trzeci z obydwu stron, iż tej rzeczy ani wzięli, ani brali, ani o niej wiedzą, ani jej skradli, ani jej dali z rąk także kompanią. A po wywiedzeniu któryby się okazał, albo zataił, powinien będzie oddać.

Actum Feria Secunda ante Festum S. Andreae Apostoli prox[ima] Anno 1678.
[Wpis pod nagłówkiem nieczytelny / wyblakły.]

Actum Feria Quarta ante Festum Conceptionis Mariae Virginis prox[ima] Anno 1678.
[Karta w dolnej połowie pusta / pismo wyblakłe.]"""),

    (203, "fol. 100v (92v / 100v)", "1679",
     "Początek Nowego Roku 1679 (Incipit Novus Annus 1679): pierwsza sesja po Trzech Królach; J. Janowski vs W. Wąsowicz; contumacia W. Kogaya; sesja w św. Fabiana i Sebastiana",
     "Szymon Dąbkowski [?], Moskowic [Esko Moskowic?] (Żyd), Wojciech Kogay [Kogaj?], Jakub Janowski, Walenty Wąsowicz [Wąsiewicz?], Grocho Kozłowicz [Grochowicz?]",
     "-",
     "Otwarcie akt roku 1679 formułą 'Incipit Novus Annus Millesimus Sexcentesimus Septuagesimus Nonus' (uwaga kodykologiczna: w mikrofilmie brak klatki fol. 100r, po 99v następuje bezpośrednio 100v); pierwsza sesja w poniedziałek po Trzech Królach 1679 r.: skarga Jakuba Janowskiego na Walentego Wąsowicza o niestawiennictwo w sprawie i wyznaczenie kar; kontumacja Wojciecha Kogaya z instancji Żyda Grocha [Eska] Kozłowicza; u dołu nagłówek sesji w piątek w dzień św. Fabiana i Sebastiana 1679 r.",
     """[fol. 100v]
Incipit Novus Annus Millesimus Sexcentesimus Septuagesimus Nonus.

Actum Crasnicii et coram Off[ici]o Advoc[atiali] et Scabinor[um] Iurat[orum] Crasn[icensium] Feria Secunda post Festum Trium Regum prima Sessio.
Inter Simonem Dąbkowski [?] et Kogay [Albertum] Citat[um].
Inter Esko Moskowic Iudaeum Actorem et Albertum Kogay Citat[um].

Opatrzny Jakub Janowski relacyą uczynił, iż Walenty Symon Wąsowicz [Wąsiewicz?] pozwany kilka razy do sądu nie stawał ani stawać nie chce, przeto sąd acclamavit, żeby trzeci raz nie stanął, tedy na terminie dzisiejszym jest upadek sprawy, a dosyć czyniąc kontraktowi swojemu nie chciał, tedy we trzy dni ma zapłacić pod intromissyą y nieustępowaniem aż mu wszelką satysfakcyą uczyni.

Contumax Albertus Kogay Ex Instantia Grocho Kozłowic [Grochowicza?].
Providus Iacobus Janowski relacyą uczynił, iż pozywał po trzeci raz Wojciecha Kogaya, a iż nie stanął jest upadek w sprawie podług Prawa i protestat.

Actum Crasnicii coram Off[ici]o Advocati[ali] et Scabin[ali] Iurat[orum] Crasn[icensium] Feria Sexta in Festo SS. Fabiani et Sebastiani prox[imo] Anno Dni 1679."""),

    (204, "fol. 101r (93 / 101)", "1679",
     "Zeznania 4 świadków (J. Niedźwionek, M. Skrzypek, J. Paluchowa, Sz. Jagiełło) z instancji Żyda Mośka o rabunek kożucha i kramnicy podczas pożaru u Żyda Moszka",
     "Moszek [Mosiek] (Żyd), Jan Niedźwionek, Maciej Skrzypek, Jadwiga Paluchowa (wdowa), Szymon Jagiełło [Jagiełłowicz?]",
     "-",
     "Cztery zeznania złożone pod przysięgą z instancji Żyda Mośka w sprawie o rzeczy zrabowane podczas pożaru miasta / komory żydowskiej (kramnicy): 1) pracowity Jan Niedźwionek zeznał, że gdy gorzało w komorze u Mośka, ratowano kramnicę, a gdy tam kożuchy były, trudno było przystąpić; 2) sąsiad Maciej Skrzypek zeznał o wynoszeniu kramnicy, popalonej odzieży i napaści z kożuchami przez rozbójnika z pijanymi; 3) wdowa Jadwiga Paluchowa zeznała o znalezieniu kawałków kożucha na klepisku i wywleczeniu rzeczy z komory; 4) pracowity Szymon Jagiełło zeznał o tym, co widział po pogorzelisku miasta na klepisku przed Mośkiem.",
     """[fol. 101r]
Testimonium ex Instantia perfidi Iudaei Moszek.
Pracowity Jan Niedźwionek to pod przysięgą zeznał na ten czas gdy gorzało u Moszka Żyda y ratowaliśmy go z niektórych komór, osobliwie z komory co była wierzby y kramnicy, bo do tej komory która była nad kramnicą trudno było przystąpić, nic nie ratowaliśmy więcej to zeznał że u Moszka została kamna, a nie ratowaliśmy było zakryto w komorze na kramnicy gdyż tam kożuchy były, co inni odpowiadali trudno też przystąpić. Więcej rzeczy nie wiadomy.

Secundus Testis Vicinus Mathias Skrzypek to pod przysięgą zeznał na ten czas gdy gorzało wpadłem do Moszka y ratowałem jego rzeczy na podwórzu, gdym ja ratował było jakieś zboże popalone, zaś tego zatarłem sobie które go nie daj Boże, w którym z kolei kawałki podrapane kożucha napadłem y oddałem go gospodarzowi, tedy tylko z pieniędzy rozbierał się. Więcej nie wiadomy.

Tertius Testis Vidua Wdowa Jadwiga Paluchowa [Paluchowiczowa?] to pod przysięgą zeznała na one czasy po pogorzelisku widziałam na klepisku kilka kawałków kożucha, y znać że to kożucha gdyż krwią dobrze rozeznać było, y pełno kułaków na komorze w płocie z kożuchów powyrywanych kilka było na tej komorze gdzie zboże było. Więcej nie wiadoma.

4tus Testis Szymon Jagiełło [Jagiełłowicz?] zeznał z tejże strony to pod przysięgą zeznał co dnia onego po pogorzelisku miasta kazał mi Żyd Moszek wybierać z pogorzeliska gdzie komory były, tedy na klepisku widziałem że się kawałki walały od kożucha, y mówiłem do Moszka Panie ponieważ kożuchy jakieś pogorzały od... powiedział że to by kożuchy pogorzały pociążne. Więcej nie wiadomy."""),

    (205, "fol. 101v (93v / 101v)", "1679",
     "Zeznanie 5. świadka (W. Łatka garncarz); G. Anton vs A. Kazimierzówna (pobicie); Sz. Siopel vs T. Pąskiewicz (50 złp za skóry baranie); G. Kozłowski",
     "Wojciech Łatka (garncarz), Grzegorz Anton, Anna Kazimierzówna, Szymon Siopel [Sopel?], Tomasz Pąskiewicz [Pąskowic?], Kazimierz Kozłowski [Kosowski?]",
     "50 złp",
     "Piąty świadek Wojciech Łatka garncarz zeznał pod przysięgą o pogorzelisku miasta i budowie browaru u Moszka; następnie dwie sprawy sądowe: 1) Grzegorz Anton przeciwko Annie Kazimierzównie o pobicie (dylacja do poniedziałku); 2) Szymon Siopel przeciwko Tomaszowi Pąskiewiczowi o 50 złp za kopę skór baranich (sąd nakazuje zapłatę 50 złp do poniedziałku lub od drugiej strony z procentem); na dole rozpoczęty tytuł sprawy Kazimierza Kozłowskiego.",
     """[fol. 101v]
5tus Testis Vicinus Wojciech Łatka Garncarz [Mularz?] miejski to pod przysięgą zeznał na ten czas po pogorzelisku miasta gdy budowali browar ten nowy widziałem przed Moszkiem walające się jakieś kawałki futra, lecz tego nie wiem czy z tych kożuchów było nie. Więcej nie wiadomy.

Inter Gregorium Anton Actorem et Annam Kazimierzówna Citat[am].
Ponieważ jest pogłówka między nimi a to w sprawie o pobicie, tedy sąd niniejszy czyni dylacyą do poniedziałku aby strony obiedwie stanęły z świadectwem na poniedziałek. Aktorowi asystencya.

Inter providum Simonem Siopel [Sopel?] Civem Sandom[iriensem] Actorem et Hon[estum] Thomam Pąskiewicz [Pąskowic?] Citat[um].
W sprawie o złotych sto [pięćdziesiąt?] za skór kopę baranich przed Aktami pozwany miarkowany według submissyi z karty swojej, tedy sąd niniejszy stosując się do submissyi pozwanego nakazuje aby złotych pięćdziesiąt oddał na poniedziałek, a także aby z drugiej strony swojej tam leżącej od drugiej złotych 50 oddał. D[ecretum] est.

Inter Casimirum Kozłowski [Kosowski?]."""),

    (206, "fol. 102r (94 / 102)", "1679",
     "J. Żytkowic vs B. Woźnica (porwana czapka i pobicie); sesja w Nawrócenie św. Pawła 1679 r.: S. Homiczy vs W. Żytkowic; P. Norkowski vs W. Żytkowic",
     "Jan Żytkowic [Łytkowic?], Bartłomiej Woźnica [Boznica?], Sobestian Homiczy [Homicz?], Wawrzyniec Żytkowic [Łytkowic?], Paweł Norkowski",
     "-",
     "Dekret w sprawie Jana Żytkowica przeciwko Bartłomiejowi Woźnicy o porwaną czapkę w domu i poszarpanie (Woźnica ma oddać czapkę albo zapłacić i przeprosić za poszarpanie z zachowaniem wolnego regresu); sesja w dzień Nawrócenia św. Pawła Apostoła 1679 r.: skarga Sobestiana Homiczego na Wawrzyńca Żytkowica o zadanie złodziejstwa (dylacja do jutra dla dowiedzenia świadectwem); dekret w sprawie Pawła Norkowskiego przeciwko Wawrzyńcowi Żytkowicowi na mocy submisji pisemnej.",
     """[fol. 102r]
Inter Hon[estum] Ioannem Żytkowic Actorem et Sobestianum [Bartłomieja] Woźnica Citat[um].
W sprawie o wzięcie czapki w domu porwanego albo wydarcie Aktorowi. Sąd niniejszy wysłuchawszy kontrowersyi stron obydwu y one dobrze zrozumiawszy ponieważ się to pokazuje że wydarli tę czapkę Aktorowi, nakazuje aby z karty tej oddał a za poszarpanie Aktora ma pozwany przeprosić, a jeżeliby co było za szkodą Aktora y Aktorowi ma przeprosić [co się tknie że Aktor winien książkę którą rzekomo wziął] pozwanemu tedy salvam actionem sąd zachowuje. D[ecretum] est Cont[entum?].

Actum Crasnicii coram Off[ici]o Domini Advocati et Scabin[orum] Iurat[orum] Crasn[icensium] ipsa die S. Pauli Apostoli Conversionis prox[ima] Anno Dni 1679.

Inter Hon[estum] Sobestianum Homiczy [Homicz?] Actorem et Laurentium Żytkowic Citat[um].
Skarżył Aktor przerzeczony Sobestian Homiczy że mu pozwany zadał złodziejstwo, pozwany odpowiada że nie jestem gorów [godzien?] tego dowieść. Przypadkiem sąd niniejszy wysłuchawszy kontrowersyi stron obydwu, daje dylacyą do jutra do południa a przestrzegając aby Aktorowi postawił świadectwo. D[ecretum] est Confrat[...].

Inter Dnum Paulum Norkowski Actorem et Laurentium Żytkowic Citat[um].
Ponieważ się pozwany według submissyi wyznał jako ma Aktorowi uspokoić, tedy sąd niniejszy podług submissyi nakazuje aby Aktorowi uspokoił. C[um] reg[estro?] zapisać."""),

    (207, "fol. 102v (94v / 102v)", "1679",
     "Sesja po Nawróceniu św. Pawła 1679 r.: T. Pąskiewicz vs Żyd Perek Kopel (50 złp); M. Haia vs W. Kłodkowski; instygator vs A. Biega; protestacja Sz. Klekowica przed Oczyszczeniem NMP o ciężkie pobicie przez W. Kudrelika przed cmentarzem kościoła farnego",
     "Tomasz Pąskiewicz, Perek Kopel (Żyd), Marek Haia [Chaja?], Wojciech Kłodkowski, Szymon Klekowic [Klekocki?], Wojciech Kudrelik, Stanisław Orzechowski [?]",
     "50 złp",
     "Sesja w piątek po Nawróceniu św. Pawła 1679 r.: dekret dla Tomasza Pąskiewicza przeciwko niewiernemu Żydowi Perkowi Koplowi o oddanie 50 złp długu pod rygorem sekwestracji; dylacja w sprawie Marka Hai przeciwko Wojciechowi Kłodkowskiemu; contumacia w sprawie instygatora urzędowego przeciwko Annie Biegowej; sesja w środę przed Oczyszczeniem NMP 1679 r.: dramatyczna protestacja młodego Szymona Klekowica w asyście Stanisława Orzechowskiego [?] przeciwko Wojciechowi Kudrelikowi o napaść i ciężkie poranienie szablą przed cmentarzem kościoła farnego (ciąg dalszy obdukcji ran na fol. 103r).",
     """[fol. 102v]
Actum Feria Sexta post Festum Conversionis S. Pauli prox[ima] Anno Dni 1679.

Inter Hon[estum] Thomam Pąskiewicz et perfidum Iudaeum Perek Kopel.
W sprawie o złotych sto [50] według submissyi karty swojej, sąd niniejszy stosując się do dekretu zapadłego sub Off[ici]o Feria Quarta post Festum Trium Regum, aby pozwany oddał złotych 50 do poniedziałku pod rygorem aresztowania y zakazu z rąk jego, prawo na wrócić lub co kosztuje po którym dekrecie z strony pozwanego dosyć nie uczynił, a jeżeliby nie oddał na czasie po stronie tedy bez odwłoki do więzienia prawa pisać y mocy oddać. D[ecretum] est Confrat[...].

Inter providum Marcum Haia [Chaja?] Actorem et Albertum Kłodkowski.
Datur dillatio ad Feriam Secundam post Festum prox[imum] na świadectwo pozwany aby odwiódł tam z strony sąsiedzkiej. D[ecretum] est Confrat[...].

Inter Instigatorem Off[ici]i et eius delato[res].
Na terminie dzisiejszym będąc przywołana przed sąd nie stanęła [Anna Biega?], tedy sąd do przyszłej sprawy te rzeczy odłożył, aby ona przez się ani przez plenipotenta...

Actum Feria Quarta ante Festum Purificationis B.M.V. [1679].
Protestatur Simon Klekowic Adolescens Coram Alberto Kudrelik.
Do Urzędu y Akt niniejszych w Kraśniku przyszedłszy osobiście Simon Klekowic cum assistentia Stanislai Orzechowski [?], solenniter protestował się przeciwko Wojciechowi Kudrelikowi, iż gdy przeszłego wieczora o nieszporze Wojciech z kompaniją zapomniawszy bojaźni Bożej y nie uszanowawszy świętobliwego miejsca kościelnego we wsi [w dzień wtorkowy] wyszedłszy przed cmentarz kościoła prawie w samej furcie porwał jego z tyłu bez żadnej przyczyny, zadał mu rany wielkie y bił tak srodze aż ledwo żywy uciekł..."""),

    (208, "fol. 103r (95 / 103)", "1679",
     "Obdukcja ciężkich ran szablą Szymona Klekowica (zadanych przez W. Kudrelika) oraz obdukcja ciężko pobitej Doroty Pąskowskiej leżącej w szpitalu kościoła farnego przez męża Pawła",
     "Szymon Klekowic [Klekocki?], Wojciech Kudrelik, Dorota Pąskowska, Paweł Pąskowski, Sobestian Polusiewicz [Palusiewicz?] (ławnik), Stanisław Grymuszka (ławnik)",
     "-",
     "Dokończenie protestacji i szczegółowa obdukcja ran Szymona Klekowica, który złożył na stole zakrwawioną suknię i okazał urzędowi cięte rany głowy (aż do kości), prawej ręki, palców i boku, zadane przez Wojciecha Kudrelika; poniżej obdukcja ran małżonki Pawła Pąskowskiego — Doroty Pąskowskiej, leżącej ciężko pobitej w szpitalu kościoła farnego w Kraśniku, dokonana przez delegowanych ławników Sobestiana Polusiewicza i Stanisława Grymuszkę (rany na głowie, pod łopatką, podbite oko, ślady kopania kolanami i podkówkami).",
     """[fol. 103r]
[...] uciekającego do domu swego szabli gonił. Co najlepszy dowód tej protestacyi jest ułomny, prezentował przed Urzędem rany takowe: Naprzód na samym ciemieniu rana przecięta krwawa długością o trzy człanki głęboka aż do kości. Item na lewej ręce nad łokciem rana cięta krwawa o dwa człanki. Item na tejże ręce na przegubiu rana stłuczona sino-czarna, palce dwa tejże ręki ku pięści rana sino-stłuczona o trzy człanki. Item w krzyżu na kilku palcach człanki zbite krwawe. Item bok lewy stłuczony tak srodze że ramię lewe ręki y średniego palca członek zbity krwawy. Item brew prawa spuchła. Item prezentował suknią zwaną żupan krwią skrwawioną tudzież z przodu suknię na ręce lewej y boku z ranieniem poprzecinaną w kilkoro w których razach nie wątpi o sprawiedliwości świętej, gdyż to uczynił Wojciech Kudrelik z jego pomocnikami o których on lepiej wie ofiarując się o to prawnie dochodzić.

Sub eodem Actu.
Obductio Vulnerum Consortis Pauli Pąskowski.
Na instancyą Uczciwej Doroty Pąskowskiej na ten czas słabującej w szpitalu będącym kościoła farnego kraśnickiego byli deputowani Sławetni Sobestian Polusiewicz [Palusiewicz?] y Stanisław Grymuszka ławnicy przysięgli kraśniccy którzy pod przysięgą za Urząd swój wysłuchawszy do szpitala widzieli Córkę [małżonkę] przerzeczoną Dorotę Pąskowską a małżonkę Pawła Pąskowskiego na łóżku leżącą bardzo chorą, na zdrowiu słabą, skarżącą się na męża swego który przywiedszy ją do domu swego przez przyczynę albo jakieś podejrzenie zastawszy ją rzucił się na nią y niemiłosiernie jako tyran bił i katował okrutnie, tak iż na głowie rany wielkie aż do kości, z tyłu na wierzchu głowy rana przecięta krwawa długości o dwa człanki głęboka aż do kości, item nad czołem rana przecięta krwawa o dwa człanki, item nos krwawy zbity, item twarz lewa spuchła, item plecy pod łopatką prawą stłuczone srodze, całkiem ręka odłamana, item oko prawe podbite, item z przodu bardzo na piersiach rękami, kolanami, łokciami kopał y bił także na rękach krwawych ran pięć z kopania nogą z podkówkami poprzecinał. Co wszystko [...]."""),

    (209, "fol. 103v (95v / 103v)", "1679",
     "Zakończenie obdukcji D. Pąskowskiej w szpitalu; sesja w piątek przed niedzielą Invocavit 1679 r.: Marek Haia vs J. Łuka; J. Szewczyk vs P. Szadzik; W. Rynek vs W. Kiełbaska",
     "Dorota Pąskowska, Marek Haia [Chaja?], Jan Łuka, Jakub Szewczyk [Szewc?], Paweł Szadzik [Kładzik?], Wojciech Rynek [Dynek?], Wawrzyniec Kiełbaska [Kucharek?]",
     "16 złp",
     "Dokończenie skargi Doroty Pąskowskiej ze szpitala, że bez opieki i ratunku pozostać musi w wielkim bólu; sesja sądu wójtowsko-ławniczego w piątek przed niedzielą Invocavit 1679 r.: 1) dylacja dla Marka Hai przeciwko Janowi Łuce na postawienie świadków do środy; 2) w sprawie Jakuba Szewczyka przeciwko Pawłowi Szadzikowi o złotych szesnaście (dylacja do środy); 3) w sprawie Wojciecha Rynka przeciwko Wawrzyńcowi Kiełbasce o pobicie i wzięcie siekiery — odłożono do sądu wójtowskiego we środę.",
     """[fol. 103v]
[...] przed tymiż Urzędnikami deputowanymi z płaczem wielkim narzekała iż jeżeliby nie było starania u łaskawych ludzi o ratunku tedy w tak wielkim bólu zostając muszę umrzeć z tego świata gdyż już mało ducha, uboga, nie ma mię kto ratować. D[ecretum] est Cont[entum?].

Actum Crasnicii coram Off[ici]o Dni Advocati et Scabinor[um] Iurat[orum] prox[ima] Feria Sexta ante Dnicam Invocavit prox[ima] Anno 1679.

Inter providum Marcum Haia Actorem et Ioannem Łuka Citat[um].
Datur dillatio citati na postawienie świadectwa z obu stron ad Feriam Quartam prox[imo] Venturam. D[ecretum] est Confrat[...].

Inter Iacobum Szewczyk Actorem et Paulum Szadzik [Kładzik?] Citat[um].
W sprawie o złotych szesnaście i ich nieoddanie. Sąd niniejszy z przyczyn pozwanej bierze sobie na dylacyą y postawienie świadectwa do środy. D[ecretum] est Confrat[...].

Inter Albertum Rynek [Dynek?] Actorem et Laurentium Kiełbaska [Kucharek?] Citat[um].
W sprawie o pobicie y gwałtowne wzięcie siekiery przez Aktora nieobecności pozwanej, odpowiada że mu za ten dług [komorne] obiecał mu ją oddać a nie ubył dla tego mu wziął siekierę. Sąd tedy odłożył do przyszłego sądu do środy aby obiedwie strony stanęły z świadectwem na potem. D[ecretum] est Confrat[...]."""),

    (210, "fol. 104v (96v / 104v)", "1679",
     "Karta luźna/wklejona (verso przed recto!): Suplika syna do Sądu ('Sławetny Panie Sędzio y Zacni Collegi') o rozliczenie pracy dla ojca i pożyczek z bratem Marcinem Starym i p. Kamockim",
     "Marcin Stary (brat), Pan Kamocki, Zofia Lublowska [?], Wojciech Mięboski [?], Matiasz [Maciej]",
     "100 złp, 15 złp, 60 złp",
     "Uwaga kodykologiczna: Karta 104 została zmikrofilmowana odwrotnie — najpierw strona verso (skan #210), potem recto (skan #211). Jest to szczegółowa suplika/rachunek syna skierowana do sędziego i ławników ('Sławetny Panie Sędzio y Zacni Collegi W.M.') w sprawie spornego działu ojcowizny z młodszym bratem: syn wylicza wieloletnią pracę u ojca, ratowanie go w potrzebach, a także pożyczki zaciągane na jarmarkach i u p. Kamockiego (m.in. dla brata Marcina Starego, 100 złp u Zofii Lublowskiej, konia za 15 złp, wołu i inne wydatki).",
     """[fol. 104v]
Sławetny Panie Sędzio y Zacni Collegi W.M.
Jako z uczciwości W.M.M. Panów mianowicie łaskawych przed któremi staję, Racyą między nami rozdział uczynili lubo z wielką krzywdą moją, lubo też rozdziały jakieś prawie na pół nie mogłem wszystkich swoich krzywd wyliczyć dla wielkiego frasunku mojego, lecz teraz pokornie się upraszam aby w samej słuszności y sprawiedliwości przychylić się zechcieli y na baczność wzięli, żem ja ojca swego służył y w wszystkich partykularnych pracach pomagałem, a mój młodszy brat ledwie o sobie pomyślał. Albowiem ja jako z ojca swego gospodarstwa zostając w służbie ratowałem za wierzch usługę moją y cośkolwiek z tego wyszło na poratowanie Ojcu dawałem do rąk dobrodziejstwa jego y sąsiadom, a nie tylko sam on ratował lecz byłem także bardzo krwawo pracował y podatki nieznośne wypłacałem [...]
Item gdy był w Wąwolnicy lub w Lublinie na poratowanie Ojcu swemu pożyczyłem na jarmarku przez Marcina Starego brata w dobrej monecie złotych czterdzieści którą wziął ode mnie brat.
Item do tychże lat u swoich przywiozłem sobie w dobrej monecie z Podlasia dałem się w dług na to, w którym u p. Kamockiego płaciłem y Zofii Lublowskiej [?], Mięboskiemu [?], Matiaszowi [...] za cztery razy dałem Ojcu 15 złp, także kupiłem konia za 60 złp y wóz w Woli [...]
Item w drugim roku także dałem złotych trzydzieści Ojcu [...] krowę na jarmarku w Łącznej za złp 15 [...]."""),

    (211, "fol. 104r (96 / 104)", "1679",
     "Ciąg dalszy rozliczenia działu ojcowizny (fol. 104r): wykaz zakupów dla ojca (beczka, wóz w Turobinie, zboże na siew) oraz inwentarz pozostały po śmierci ojcowskiej",
     "Pan Kamocki, Ojciec (zmarły), Brat młodszy, Wdowa / Matka",
     "30 złp, 16 złp, 5 złp, 10 złp, 15 złp",
     "Druga strona supliki/rachunku rodzinnego (ciąg dalszy z fol. 104v): wyliczenie dalszych nakładów poniesionych za życia ojca (30 złp u p. Kamockiego, beczka piwa za 16 złp, pług z żelazami za 5 złp, wóz okowany w Turobinie za 30 złp, nasiona grochu i jęczmienia po 4 kopy), a następnie dokładny wykaz 'Po śmierci ojcowskiej co zostało' (woły, krowy, klacz, kożuch, sukmana, szaty, siermięgi i narzędzia) oraz skarga na zagarnięcie najlepszej części przez młodszego brata.",
     """[fol. 104r]
Także w tymże roku od P. Kamockiego wziąwszy za [...] trzydzieści dałem je Ojcu [...] złotych trzydzieści [...] to wszystko do rąk Ojca doszło.
Znowu brat mój młodszy kiedy szedł z młodzieńcem wymienił na Woli rolną krowę, którą przyprowadził y wziął z Wozem a nie wiedzieć gdzie się podziała.
Także kupiłem beczkę piwa dałem na Ojca y beczkę pod wodę, która była przy dworze.
Item pożyczyłem Ojcu znowu złotych 16 y od 5 złp którego nie oddał.
Także kupiłem pług z żelazami, jarzmami y kołkami z żelaza za złotych 5 który przy Ojcu został także.
Item kupiłem wóz okowany w Turobinie za złotych trzydzieści także się u Ojca został.
Item na zasiew miałem osobno na swoją stronę żyta korcy 4, grochu kop 4, jęczmienia kop 4 y oddałem do Ojca na potrzebę jego, tedy to wszystko razem z przybytkiem się rozeszło żeby żywych ludzi [...]

Po śmierci Ojcowskiej co zostało:
Naprzód wołów para, krów dwoje, jałowica, kobyła, żyta jarego kop trzydzieści, jęczmienia kop dwadzieścia, grochu korcy dwie, tatarki korzec, sukmana biała, kożuch biały, siermięga, buty, czapka, wóz okowany y pług [...], co wszystko brat młodszy przy sobie zatrzymał y podzielił się z matką naszą bez mojej wiadomości, a mnie nic nie dał tylko stary wóz i szkodę [...]. Także klacz którą panowie uznali na dział i ma być na drugą część [...], a w tych pieniądzach złotych 15, o które proszę aby mi to przyznano [...]."""),

    (212, "fol. 105r (97 / 105)", "1679",
     "Ugoda przyjazna (Complanatio amicabilis) między Stanisławem Szymonem Szygowskim i żoną Dorotą a Wojciechem Bzurkowskim i żoną Ewą o budowę domu na gruncie po pogorzelisku",
     "Stanisław Szymon Szygowski, Dorota Szygowska, Wojciech Bzurkowski [Bzurowski?], Ewa Bzurkowska, Jan Bzurkowski, ks. Jan Bzurkowski [?]",
     "200 złp",
     "Zapis przyjaznej ugody ('Complanatio amicabilis') zawartej przed urzędem między uczciwymi Stanisławem Szymonem Szygowskim z żoną Dorotą a Wojciechem Bzurkowskim (bratem) i jego żoną Ewą. Po nieszczęśliwym pogorzelisku miasta i spaleniu domu rodzicielskiego, Bzurkowscy zezwalają Szygowskim wybudować dom na wspólnym placu i gruncie przy drodze ku Bychawie/miasteczku (za 200 złp sumy lub rozliczeniem wkładu) z prawem dożywotniego mieszkania i zrzeczeniem się pretensji przez spadkobierców.",
     """[fol. 105r]
Complanatio amicabilis inter Hon[estum] Stanislaum Symonem Szygowski et Dorotheam Consortem eius ac F[ratrem] Albertum Bzurkowski [Bzurowski?] Germanum eius eiusq[ue] Consortem Evam coram Off[ici]o facta.

Do Urzędu y Akt niniejszych Wójt[owskich] Ławniczych Kraśn[ickich] obliczne przyszedłszy Stan[isław] Szymon Szygowski z Dorotą małżonką swoją jawnie i wyraźnie dobrowolnie y zdrowym rozsądkiem przed urzędem zeznali iż mając z sobą takowe prawo zapisane y pożyteczne oboje zezwalają y zeznali, że za nieszczęśliwym przypadkiem Ognia y domu spaleniem rodziców, wybudowanego przedtem Miasto zgorzało, a mając plac swój który rodzicom po zgorzeniu został, gdyż nikt na nim nie budował, z tej przyczyny tedy Sławetni Wojciech Bzurkowski z żoną swoją Ewą wyznają, że za pozwoleniem ich wypuszczają dzierżawę placu tego y domu swego wspólnego z wielką zgodą y przyjaźnią na stronę swoją, od którego placu ciągłego od ulicy ku Miastu y do rzeki płynącej, czynsze i podatki wszystkie przy sobie zachowują, a któremu to Wojciechowi płacą bądź pieniądze Bzurkowscy bądź z ręki swojej to jest 200 złotych polskich. Po śmierci zaś Szygowskich aby żadnej pretensyi bracia ani krewni nie mieli więcej, tylko ten dom wybudowany zostaje im obojgu małżonkom dożywotnio aż do śmierci, po śmierci zaś ich całe prawo na dzieci spada. Na to wszystko obliczne strony Szygowski y Bzurkowski z małżonkami swoimi zezwolili i przyznali pod obowiązkiem Prawa i Assekuracyi."""),

    (213, "fol. 105v (97v / 105v)", "1679",
     "Sesja w środę przed św. Maciejem Apostołem 1679 r.: zeznanie G. Sędzickiego w sprawie Żyda Szai Turek; dekret S. Homiczy vs J. Grzymała (5 grzywien na szpital i ratusz); W. Kiełbaska vs W. Rynek",
     "Szaja Turek (Żyd), Grzegorz Sędzicki [Sędziński?], Sobestian Homiczy [Homicz?], Jan Grzymała [Grzymski?], Wawrzyniec Kiełbaska [Kucharek?], Wojciech Rynek [Dynek?]",
     "5 grzywien",
     "Sesja sądu wójtowsko-ławniczego w środę przed św. Maciejem Apostołem 1679 r.: 1) zeznanie Grzegorza Sędzickiego z instancji Żyda Szai Turka (o kłótni i rzuceniu się na robotę przed komorą, zranieniu nogi); 2) dekret w sprawie Sobestiana Homiczego przeciwko Janowi Grzymale o obelgi i znieważenie (Grzymała ma odwołać słowa przed sądem, zapłacić 5 grzywien na szpital i nakłady prawne oraz przeprosić aktora); 3) w sprawie Wawrzyńca Kiełbaski przeciwko Wojciechowi Rynkowi — przysięga pozwanego i uwolnienie od pozwu.",
     """[fol. 105v]
Actum Feria Quarta ante Festum S. Mathiae Apostoli prox[ima] Anno Dni 1679.

Testimonium ex parte perfidi Iudaei Szaja Turek.
Uczciwy Grzegorz Sędzicki [Sędziński?] zeznał na ten czas gdy rzekł do Żyda Szai daj mi gorzałki, ona mu odpowiedziała idź precz do roboty swojej, y nogę bydlęciem uderzył, on jej za pas w kłótce przebił nad ucho y uderzył za co jego uderzyła.

Secundus Testis [w sprawie] Uczciwy Sobestian Homiczy będąc przypozwany przeciwko Janowi Grzymale [Grzymskiemu?] utrum praeiudicatum recte nobilis D. Iudex Decrevit.
W sprawie o obelgę Aktora ponieważ się to pokazało, że u pozwanego uchybił czci Aktorowi, kiedy go panią swoją złą mianował. Przetoż z zrozumienia kontrowersyi stron obydwu w niniejszym pozwanego dekrecie sąd nakazuje aby pozwany niezwłocznie przed sądem odwołał, winy pięć grzywien na Szpital dał nieodpustnych y nakład, także prawnej, aby od sądu przeprosił przed ludźmi Aktora y przeprosił.

Inter Laurentium Kiełbaska Actorem et Albertum Rynek Citat[um].
Ponieważ obiedwie strony nie pokazują świadectwa sąd niniejszy ponownym powodem pozwanego ma przysiądz in eam Iuramenti Rotham jako tej siekiery nie brał, y na swoję potrzebę nie obracał, przetoż ma być wolny od Aktora. D[ecretum] est Confrat[...]."""),

    (214, "fol. 106r (98 / 106)", "1679",
     "S. Janek [Jasiek?] vs W. Rynek (odstąpienie parobka); J. Szewczyk vs G. Szadzik (16 złp — zapis przez W. Rynka); sesja w poniedziałek po Białej Niedzieli 1679 r.: Sz. Klekowic vs W. Kudrelik",
     "Stanisław Janek [Jasiek?], Wojciech Rynek [Dynek?], Jakub Szewczyk, Grzegorz Szadzik [Kładzik?], Wawrzyniec Kiełbaska [Kucharek?], Szymon Klekowic, Wojciech Kudrelik",
     "16 złp, 6 złp",
     "Dokończenie sesji przed św. Maciejem 1679 r.: 1) sprawa Stanisława Janka przeciwko Wojciechowi Rynkowi o odstąpienie od służby (pozwany ma wystawić parobka na swoje miejsce do Niedzieli Przewodniej i zapłacić koszta); 2) sprawa Jakuba Szewczyka przeciwko Grzegorzowi Szadzikowi o 16 złp długu (pozwany przyznał dług i powołał się na zapis u Wawrzyńca Kiełbaski, sąd nakazuje zapłatę); poniżej sesja w poniedziałek po Białej Niedzieli (Invocavit?) 1679 r.: skarga Szymona Klekowica przeciwko Wojciechowi Kudrelikowi o zranienie i pobicie w lewej ręce i krzyżu (dylacja do środy na postawienie świadków).",
     """[fol. 106r]
Inter Stanislaum Janek [Jasiek?] Actorem et Albertum Rynek Citat[um].
Ponieważ się to pokazało z odpowiedzi pozwanego że się obiecawszy Aktorowi na służbę a słowie się nie stawił, tedy sąd niniejszy skazuje pozwanego na więzienie dwa niedziele y parobka na swoje miejsce ma postawić Aktorowi y nakłady prawne. D[ecretum] est Cont[entum?].

Inter Iacobum Szewczyk ac Consortem eius et Gregorium Szadzik Citat[um].
W sprawie o złotych szesnaście przez Aktora pozwanemu intentowanej, pozwany stanąwszy obliczne przyznał się do tego długu nie mając skąd tych oddać, jednakże mając pewny dług u Wawrzyńca Kiełbaski tedy stanąwszy jako pomieniony także Aktor jako pozwany Wawrzyniec Kiełbaska przyznają się że to sprawa między nimi, tedy sąd niniejszy odsyła się do submissyi Wawrzyńca Kiełbaski, którą złotych 6 w Bernacie ma oddać dla P. Boga na kwietną niedzielę w roku niniejszym, a iż pan Wawrzyniec Kiełbaska na czas naznaczony według submissyi nie oddał tedy powinien takowy drugi tysiąc [sumę] pod prawem oddać. D[ecretum] est.

Actum Crasnicii coram Off[ici]o Advocati et Scabin[orum] Iurat[orum] Feria Secunda post Dnicam Bialą [Invocavit] prox[ima] Anno 1679.
Inter Simonem Klekowic Actorem et Albertum Kudrelik Citat[um].
Skarżył Aktor na pozwanego że bez niewinności Aktora prawej ręki y lewej skrzyżnej pobił i poranił. Pozwany odpowiada że dla tego za pośrednictwem czyimś chciał bić słusznie y z potrzebą bycia, jednakże mało przybrany żadnych świadectw nie pokazuje, przeto sąd niniejszy z takowej spornej sprawy daje dylacyą do środy na postawienie świadków. Pozwany staje jako Aktor oskarżając że chciał skrzywdzić jego, a Aktor bez niewinności jest pobity. D[ecretum] est fact[um]."""),

    (215, "fol. 106v (98v / 106v)", "1679",
     "Zeznania świadków (J. Różyński, ławnik S. Babiński) we wtorek przed św. Kazimierzem 1679 r. o bójce przy cmentarzu farnym i porąbaniu szablą Sz. Klekowica przez W. Kudrelika",
     "Szymon Klekowic, Jakub Różyński, Sobestian Babiński [Babusiński?] (ławnik przysięgły), Wojciech Kudrelik, Sławicki [Stawicki?] (ślusarz)",
     "-",
     "Sesja we wtorek przed św. Kazimierzem 1679 r.: dwa szczegółowe zeznania w sprawie z instancji Szymona Klekowica o napaść przy cmentarzu: 1) młodzieniec Jakub Różyński zeznał pod przysięgą, że w ostatni wtorek wieczorem szedł z kompaniją do domu ślusarza, gdzie Kudrelik bez dania przyczyny dobył szabli i uderzył ślusarza w głowę, a następnie goniąc ich po cmentarzu dogonił Klekowica i ciął go szablą w głowę tak, że na ziemię padł, wołając aby go nie dobić; 2) ławnik przysięgły Sobestian Babiński zeznał o wielkim hałasie i gwałcie blisko cmentarza przed kościołem farnym oraz okrzykach o ratunek.",
     """[fol. 106v]
Actum Feria Tertia ante Festum Sancti Casimiri Confessoris prox[ima] Anno Dni 1679.
Testimonium ex Instantia Simonis Klekowic.

Primus Testis Adolescens Iacobus Różyński to pod przysięgą zeznał: W ostatni wtorek w nocy kilka godzin wyszedłem z domu P. Sławickiego [Stawickiego?] do domu ślusarza, gdzie tam na podsieniu była chłopców kompania kilkanaście chorych chłopców, i bez dania przyczyny uderzył w głowę ślusarza, tylko ale mu czapka spadła. A zatem wszyscy chłopcy powstańmy z domu naszego ślusarza i poczęli się bić, aż się wnet uspokoiło, rozwadziłem ich i poszliśmy do domu ku ślusarzowi z naszej strony. Kupa niemała zebrała się goniąc nas, między któremi Kudrelik gołą szablę wyjmowszy y wołając bijcie chłopcy, chcieliśmy do domu wejść i na nich zamknęli drzwi, lecz nie chcieliśmy, tedy na cmentarzu gdyśmy się stanęli, zaskoczyli tam z drugiej strony cmentarzowej i uciął szablą Klekowica w głowę aż na ziemię padł, a potem go na ziemi leżącego rąbał, wołał na drugich swojej kompanii aby bili, był wielki gwałt y rozruch po mieście. A gdy usłyszeli tego iż zabili, y tak odeszli na ziemię uciekając. D[ecretum] est Cont[entum?].

Secundus Testis Famatus Sobestianus Babiński [Babusiński?] Scabin[us] Iurat[us] Crasn[icensis] sub Iuramento Corporali recognovit: Skąd się hałas stał tego nie wiem, tylko to com widział y słyszał zeznaję: W ostatni wtorek dnia wspomniałem około godziny 9 w nocy nieśpiąc, blisko cmentarza słyszałem srogi hałas około kościoła farnego, zapytałem więc aby biegali do sieni zobaczyć o co chodzi, kapelusze zrzucali i wołali bij, zabij, bito tam kogoś lecz nie wiem kogo, com się obawiał dalej iść, przy ogniu słyszałem gdy kołatano..."""),

    (216, "fol. 107r (99 / 107)", "1679",
     "Dokończenie zeznań o bójce u ślusarza; surowy dekret sądu wójtowskiego w sprawie Sz. Klekowica vs W. Kudrelika o zbezczeszczenie cmentarza kościoła farnego i ciężkie poranienie szablą",
     "Sobestian Babiński (ławnik), Szymon Klekowic, Wojciech Kudrelik",
     "-",
     "Dokończenie zeznania ławnika Sobestiana Babińskiego (o ucieczce kupą od ślusarza), a następnie obszerny dekret sądu wójtowsko-ławniczego w sprawie Szymona Klekowica przeciwko Wojciechowi Kudrelikowi: sąd uznaje winę Kudrelika, który z gołą szablą bez żadnej przyczyny napadł i ciężko zranił bezbronnego aktora na cmentarzu kościelnym (naruszenie immunitatu / *violatio coemeterii*), za co zasługiwałby na surową karę cielesną, jednak skłaniając się ku łaskawości wymierza karę więzienia i grzywien (ciąg dalszy kary na fol. 107v).",
     """[fol. 107r]
[...] do ślusarza, że Kudrelik nie zabił więc wypadł od ślusarza y dni nocy, a kupa rozbiegła się, więcej nie wiadomy.

Inter Simonem Klekowic Actorem et Albertum Kudrelik Citat[um] Decretum.

Sąd niniejszy przesłuchawszy pilnie kontrowersyi stron obydwu y one dobrze zrozumiawszy, skargę y odpowiedzi y także inkwizycyi świadków Aktora pilnie wysłuchawszy, ponieważ się to świadectwem wiary godnych jaśnie pokazało, jakoż to że pozwany Kudrelik nie mając żadnej okazji ani przyczyny Aktorowi niewinnemu bez żadnej dania przyczyny wziąwszy z tumulciarzami gołą szablę, ucha uciąwszy Aktorowi, y w głowę grożący bić, zabić y w samej bramie cmentarzowej Aktora niewinnego y bezbronnego bez żadnego respektu w głowę szablą ciął y nabił, od czego rana ciężka y podłego na ziemi tenże szablą rąbał, y innych bić kazał na zabicie, razów wiele zadał jako obdukcia urzędowa świadczy. A zatem ponieważ Securitas publica violata za takowy excess tak zasłużyłby surową według Prawa karania, jednak sąd skłaniając się do łaskawego wyroku, biegając jednak dalszej takowej swawoli y tumultom..."""),

    (217, "fol. 107v (99v / 107v)", "1679",
     "Sentencja dekretu przeciw W. Kudrelikowi (więzienie, wosk na kościół, grzywny dla sądu i aktora, zapłata za balwierza); sesja w piątek przed św. Kazimierzem 1679 r.: protestacja W. Żytkowica vs W. Polecki; M. Trzebaśkiewicz vs S. Kawrocki",
     "Wojciech Kudrelik, Szymon Klekowic, Wawrzyniec Żytkowic, Wojciech Polecki, Maciej Trzebaśkiewicz [Trzebański?], Stanisław Kawrocki (pupile)",
     "6 grzywien, 10 grzywien, 20 złp",
     "Sentencja dekretu przeciwko Wojciechowi Kudrelikowi: ma odsiedzieć dwie niedziele w więzieniu w wieży pańskiej, dać 6 grzywien wosku do kościoła farnego za naruszenie cmentarza, 10 grzywien stronie powodowej za rany i suknię, opłacić balwierza oraz grzywny sądowi; poniżej sesja w piątek przed św. Kazimierzem 1679 r.: 1) protestacja Wawrzyńca Żytkowica przeciwko Wojciechowi Poleckiemu o niestawiennictwo przed sądem; 2) sprawa Macieja Trzebaśkiewicza (opiekuna dóbr) przeciwko pupilom Stanisława Kawrockiego o dług 20 złp (nakaz zapłaty w dwie niedzieli).",
     """[fol. 107v]
[...] skazuje aby pozwany siedział w zamknięciu w wieży pańskiej dwie niedziele, a że do kościoła farnego przez to prawo na świętym cmentarzu violentią popełnił, ma dać do zakrystyi wosku grzywien 6, stronie aktorowej za rany tak wielkie w obdukcyi zapisane y suknię porąbaną za bezprawne oszpecenie y na poprawę prawa po sześć niedziel ma dać grzywien dziesięć, przy tym balwierza zapłacić y innych kosztów, a Aktorowi należyte przeprosiny przed sądem złożyć, a w domu przeprosić, sądowi także ma dać grzywien 6. Z której to dyspozycyi będzie otrzymana stronie [wina]. D[ecretum] Decretum ab utraque parte susceptum.

Actum Feria Sexta ante Festum S. Casimiri Anno Dni 1679.
Protestatur Hon[estus] Laurentius Żytkowic Contra Hon[estum] Albertum Polecki.
I[dem] p[ro]c[essu] iż w sprawie swojej nie chce wiedzieć dobrze otwartych terminach prawnych jedwakroć dając się y owszem rozsądzać się, tym tak Aktorowi jako y Sądowi hardzie odpowiedział że ma nie stawać według relacyi sługi przysięgłego. D[ecretum] est Cont[umax].

Inter Hon[estum] Mathiam Trzebaśkiewicz Tutorem bonor[um] et Pupillos Stanislai Kawrocki.
W sprawie długu pewnej sumy dwudziestu złotych dziewięć [?] przy mianych pomienionych sąd niniejszy nakazuje dekretem aby na niedziel dwie po sobie oddał bez wszelkich dylacyi. D[ecretum] est Cont[entum?]."""),

    (218, "fol. 108r (100 / 108)", "1679",
     "Zeznanie świadka B. Krawca [?] z instancji Żydówki Gonerowej i Berka Krawca o napadzie i szarpaninie z Sardsikiem przed domem Dawida Żyda",
     "Gonerowa (Żydówka), Berek Krawiec (Żyd), Sardsik [Sardzik / Sędzicki?], Miedzionek [Miedziorek?], Cyralik [?], Dawid (Żyd)",
     "-",
     "Szczegółowe zeznanie złożone pod przysięgą z instancji Żydówki Gonerowej i syna jej Berka Krawca: w niedzielę przed południem, gdy wyszedł od Dawida Żyda, zobaczył Sardsika z kijem oraz Berka Krawca z drugim Żydem; wybuchła kłótnia i szarpanina z Sardsikiem od domu aż do domu Cyralika, gdzie Sardsik wyrywał laskę i bił po rękach, a na krzyk przybiegli sąsiedzi i Miedzionek, rozdzielając strony.",
     """[fol. 108r]
Na instancyą niewiernej Żydówki Gonerowej dany syn Regałka [Berek?].
Przed Urzędem zeznając to pod przysięgą zeznał: W niedzielę przeszłą po południu wyszedłem od Dawida Żyda z domu, obaczyłem Sardsika stojącego a on wybiegł od Berka Żyda z kijem, a Żyd Berek z jego krawcem w kamienicę wpadli zanim obrócili go, rzucili się na Sardsika, z wielkim krzykiem porwali go za ręce y bili po rękach laską, uderzył Adam [Sardsik?] Berka podskoczywszy uchwycił zaraz Sardsika za laskę, y rękę jego skręcił, i tak go szarpiąc się z Sardsikiem od swego domu aż do domu Cyralika wypadli, y Żydówek kupa z kijem hałas uczynili obskoczywszy wejśccie tegoż Sardsika. Sardsik ich nie bił tylko kij trzymał żeby go Żydzi mieli bić. Sardsika nie widziałem ani znaku bić tylko szamotanie widziałem y krzyk wielki słyszałem. A wtem niepochybnie z tego domu wybiegł Miedzionek y gromada, który tam także przybiegł dobry, skoro gdzie Żydzi obskoczyli Sardsika, pobiegł kręcić oczyma, lecz nad Żydami też żadnego nie uderzył tylko słyszał dając pokój Sardsikowi puściwszy laskę, ale Żydzi nie puścili ale na całe zrazy Sardsika i Berka krawca wyrywali y wydali z rąk Sardsika. Gdy mu Żydzi laskę wydarli porwał kij mniejszy przed Dawidem Żydem grożąc Żydom, lecz żadnego nie uderzył y zaś w prośbie do Żydów y dali sobie z obydwu stron pokój, tak ci potem ja odszedłem do domu sobie y co się potem działo tego nie wiem. D[ecretum] est Cont[entum?]."""),

    (219, "fol. 108v (100v / 108v)", "1679",
     "Zeznanie 2. świadka (wdowy Małgorzaty po Macieju Krawcu) o awanturze u Berka Krawca Żyda i groźbach Sardsika wobec Miedzionka i Żydów",
     "Małgorzata Krawcowa (wdowa po Macieju Krawcu), Berek Krawiec (Żyd), Sardsik [Sędzicki?], Miedzionek [Miedziorek?]",
     "100 złp",
     "Drugi świadek: wdowa Małgorzata po Macieju Krawcu zeznała pod przysięgą, że w niedzielę po obiedzie przyszła do domu Berka Krawca Żyda i zastała tam kłótnię i hałas między Sardsikiem a Miedzionkiem oraz żoną krawca; słyszała jak Żydówka krzyczała o rąbaniu chleba i gonieniu, a potem Sardsik wołał na Miedzionka, grożąc, że 'złożysz mi tu 100 złotych', po czym weszli do domu, a na zewnątrz słyszała wielki hałas i bicie.",
     """[fol. 108v]
Secundus Testis Vidua Małgorzata Mathiasa Krawca to pod przysięgą zeznała:
Ja w niedzielny dzień blisko obiadów popołudniu weszłam tam po obiedzie swojej do Berka Krawca Żyda gdzie tam zastałam hałas wielki między Sardsikiem y Miedzionkiem, hałasowali się z krzykiem y z przykrkiem, jakiej rzeczy nie byłam przytomna tylko to słyszałam kiedy Żydówka krawcowa klucz trzymając w ręku mówiła do mnie y do nich mówiła na Miedzionka żeś mi zjadł chleba, a na Sardsika dałam im swego chleba mało podszukania na mnie, wzięli go y tam za nią gonili. A oni się wrócili do domu kazali mi się wprosić mówiąc żeś mi go nie brali, a tam co Miedzionka zrabowali. Miedzionek zaś z Sardsikiem poszli sobie byli, mówili Żydowa że to nieprawda y hałasowali się, przybiegając tam w tył rzekła do Miedzionka miej się bronić co rzekł potem dajcie pokój. A oni nie ruszają i biegają a hałasowanie się między Sardsikiem y Żydami odbywało. Oni obiegli z dwora hałasując się a Miedzionek za nimi wypadł, złapał kawałek lasy chcąc za nimi biec do Żydów, a ona rzekła nie broń dajcie pokój, gdyż ucha nie uciął, tylko kawałek lasy. A wtym Sardsik który się hałasował y wadził z Żydami zawołał na Miedzionka aby go zabić mówiąc dajcie nie bij się daję ja 100 złotych to tobie weź tam Miedzionku, a ci wtym poszli do domu i zamknęli, słyszałam jako się za domem zaprowadzili, słyszałam hałas wielki y bicie [...]."""),

    (220, "fol. 109r (101 / 109)", "1679",
     "Dokończenie zeznań M. Krawcowej; sesja w środę po św. Kazimierzu 1679 r.: contumacia W. Opackiego vs W. Żytkowica; rezygnacja i sprzedaż gruntu na Podlesiu przez wójta/sędziego W. Janaszkowica i Różę na rzecz G. Guckiego",
     "Małgorzata Krawcowa, Wojciech Opacki, Wawrzyniec Żytkowic, Jakub Sługocki [?], Wojciech Janaszkowic (wójt / sędzia kraśnicki), Róża Janaszkowicowa, Paweł Janaszkowic (słodownik), Grzegorz Gucki [Łucki?]",
     "-",
     "Dokończenie zeznania wdowy Małgorzaty o hałasie przed domem Gąsiorka [?] i groźbach zabicia; poniżej sesja w środę po św. Kazimierzu 1679 r.: kontumacja Wojciecha Opackiego z powództwa Wawrzyńca Żytkowica (z relacji sługi Jakuba, protestacja o koszt na przyszłej kadencji); poniżej akt rezygnacji i sprzedaży przed urzędem radziecko-ławniczym przedmieścia: szlachetny Wojciech Janaszkowic (wójt i sędzia kraśnicki) z małżonką swoją Różą sprzedają grunt na Podlesiu (nabyty od śp. Pawła Janaszkowica słodownika) uczciwemu Grzegorzowi Guckiemu [Łuckiemu?] i jego żonie (ciąg dalszy aktu na fol. 109v).",
     """[fol. 109r]
[...] jednak kto kogo bił nie mogłam tego rozeznać bom nie widziała tylko potem jako do domu swego Gąsiorek [?] pobiegł żona płakała, a żona jego mówiła: bić się nie chciała, gromiąc bydło y mnie się dostało. Więcej nie wiem.

Actum Feria 4ta post Festum S. Casimiri [1679].
Contumax Albertus Opacki ex parte Laurentii Żytkowic, a to za uporem nie do sądu nie chce stawać y słuchać jako z relacyi Opatrznego Jakuba sługi się jawnie odpowiada mówiąc: że ma na jeden pozew nie stanąć a to już drugi pozew, przeto upadek sprawy a tak po raz powtórnie protestuje się o szkodę na przyszłej kadencyi o konie.

Resignatio inter Haeredes et Consortes olim Thomae Janaszkowic [Pauli Janaszkowic] ante Oppidum Crasn[icense] et Hon[estum] Gregorium Gucki [Łucki?] Civem Crasn[icensem].
Przed Sławetnym P. Wojciechem Janaszkowicem Wójtem y Sędzią Kraśnickim przy bytności jego samego y Ławników przysięgłych urzędowo zeznających: Stanął przed nami z wiedzą nieodmienną kupno w ten niżej opisany sposób: Iż Uczciwy Wojciech Janaszkowic z Różą małżonką swoją zeznawszy przed urzędem z dobrej woli po zmarłym Pawle Janaszkowicu słodowniku do tego aktu sobie zrewidowanego stanąwszy obliczne przed urzędem niniejszym całkowicie jawnie dobrowolnie sami przez się..."""),

    (221, "fol. 109v (101v / 109v)", "1679",
     "Dokończenie sprzedaży gruntu na Podlesiu dla G. Guckiego (600 złp); sesja w środę przed św. Józefem 1679 r.: sprzedaż domku przez wdowę Ewę Starzyńską na rzecz J. Franka (90 złp)",
     "Wojciech Janaszkowic, Róża Janaszkowicowa, Grzegorz Gucki [Łucki?], Ewa Starzyńska (wdowa po Stanisławie Starzyńskim), Jan Frank [Franek?], Sobestian Polusiewicz, Stanisław Walczyński [?]",
     "600 złp",
     "Dokończenie aktu sprzedaży gruntu na Podlesiu (między miedzami ku drodze pospolitej od miasta, obok gruntów na Podlesiu) przez małżonków Janaszkowiców na rzecz uczciwego Grzegorza Guckiego [Łuckiego?] i jego małżonki za sumę 600 złp w dobrej monecie, całkowicie zapłaconą i pokwitowaną; poniżej sesja w środę przed św. Józefem 1679 r.: sprzedaż domku w mieście Kraśniku z ogródkiem przez Ewę, wdowę po Stanisławie Starzyńskim (w asyście opiekunów Sobestiana Polusiewicza i Stanisława Walczyńskiego), na rzecz uczciwego Jana Franka [Franka?] mieszczanina kraśnickiego i żony jego Jadwigi (ciąg dalszy na fol. 110r).",
     """[fol. 109v]
[...] z pełnomocnego opiekuna słowy wyraźnymi zeznał, że zbywa ten grunt swój własny na Podlesiu leżący nikomu niezawiedziony, leżący na Podlesiu między miedzami z jednej strony gruntu tegoż wyżej opisanego kupna, z drugiej strony drogi pospolitej od miasta idącej ku Podlesiu przyległego, będąc pilnymi potrzebami osobliwie długów swoich na wypłacenie, sprzedał Uczciwemu Grzegorzowi Guckiemu [Łuckiemu?] y małżonce jego za sumę złotych polskich sześćset (600 złp) z rąk gotowych y odliczonych pieniędzy, które iż przed lat kilka lubo niżej pomienieni kupcy u niego wzięli y oni już dobrowolnie i spokojnie używają, odebrali y odliczyli, przeto to kupno potwierdza y zeznaje, iż z tej odebranej sumy pomienionych kupców y sukcesorów jego kwituje, od wszelkich trudności wolnymi czyni na wieczne czasy, podług prawa i zwyczaju miejskiego zrzekając się wszelkich praw i pretensyi, ani sukcesorom swoim nie zostawiając, ale całe na pomienionego Grzegorza Guckiego przenosząc. Które to kupno jest biskupem potwierdzone.

Actum Feria Quarta ante Festum S. Josephi Anno Dni 1679.
Resignatio inter Evam Starzyńska et Ioannem Franek [Frank?] Cives Crasn[icenses].
Przed Sławetnym P. Stanisławem Walczyńskim [?] y Sobestianem Polusiewiczem ławnikami przysięgłymi kraśnickimi stanąwszy przed tym urzędem na tymże miejscu Uczciwa Ewa wdowa po śp. Stanisławie Starzyńskim niegdyś mieszczaninie kraśnickim pozostała małżonka, przyszedłszy przed urząd niniejszy w obecności opiekuna swego Sławetnego Sobestiana Polusiewicza ławnika kraśnickiego do tego aktu sobie przydanego, sama przez się y przez pomienionego opiekuna jawnie i dobrowolnie zeznała, iż domek swój własny bardzo zrujnowany..."""),

    (222, "fol. 110r (102 / 110)", "1679",
     "Dokończenie sprzedaży domku E. Starzyńskiej dla J. Franka (90 złp, warunek dożywocia); zapis 10 złp dla E. Starzyńskiej; sesja przed Niedzielą Palmową 1679 r.: Żyd Grocho Moskowic vs W. Kogay",
     "Ewa Starzyńska [Strasyńska?], Jan Frank [Franek?], Jadwiga Frankowa, Marcin Starzyński, Grocho Moskowic (Żyd), Wojciech Kogay [Kogaj?]",
     "90 złp, 10 złp",
     "Dokończenie aktu sprzedaży zrujnowanego domku z ogródkiem na furcie klasztornej w mieście Kraśniku (między domem Szynkowskiego a Chmarowicza) przez Ewę Starzyńską na rzecz Jana Franka i żony jego Jadwigi za 90 złp (z zastrzeżeniem dożywocia izby dla sprzedającej); poniżej osobne zeznanie Jana Franka i Jadwigi, że w razie śmierci lub spłaty zabezpieczają Ewie Starzyńskiej 10 złp na tymże domku; na dole sesja w czwartek przed Niedzielą Palmową (*Dominica Passionis*) 1679 r.: sprawa Żyda Grocha Moskowica przeciwko Wojciechowi Kogayowi o nieoddanie złotych i zwłokę.",
     """[fol. 110r]
[...] całą samę izbę w położeniu na Furcie Klasztornej w mieście Kraśniku z ogródkiem za okręgiem, z błotnikiem y z dojściem jako dawno z jednej strony P. Szynkowskiego a z drugiej Chmarowicza, w którym niegdyś mieszkali, a iż dla wielkiego ubóstwa y starości swojej nie mogąc go naprawić ani podatków miejskich wypłacać, sprzedała tenże domek Uczciwemu Janowi Frankowi mieszczaninowi kraśnickiemu i żonie jego Jadwidze za sumę złotych polskich dziewięćdziesiąt (90 złp) w dobrej monecie, rachując po groszy 30 w złoty, z których zaraz na miejscu odebrała i kwituje, jednak z tym warunkiem iż dożywocie swoje w tej izbie ma mieć aż do śmierci, na co się kupiec pozwolił y dobrowolnie przystał, a po śmierci jej na wieczne czasy prawo na kupujących przechodzi, zrzekając się wszelkich praw do tego domku.

Henricus [Honestus] Ioannes Franek Civis Crasn[icensis] cum Consorte sua recognoscit Debitum Flor[enorum] 10 Evae Starzyńska Consorti olim Martini Starzyński [Stanislai].
Przed Urzędem i Aktami niniejszymi stanąwszy obliczne Uczciwy Jan Franek z małżonką swoją jawnie i wyraźnie dobrowolnie zeznali iż Uczciwej Ewie Starzyńskiej winni są złotych polskich dziesięć (10 złp), asekurując się oddać na każde wezwanie bez żadnej zwłoki, na co jej także na domku tymże od części swojej prawo zapisali.

Actum Feria Quinta ante Dnicam Passionis Anno Dni 1679.
Inter perfidum Grocho Moskowic Actorem et Albertum Kogay Citat[um].
W sprawie o nieoddanie złotych [kilkunastu?] i zwłokę, ponieważ pozwany na tak wiele pozwów nie stanął, tedy sąd skazuje aby mu bez wszelkiej zwłoki oddał, inaczej pod egzekucyą y więzieniem do zapłacenia. D[ecretum] est."""),

    (223, "fol. 110v (102v / 110v)", "1679",
     "Protestacja Żyda Grocha Kozłowicza przeciw W. Żytkowicowi (o wyzwanie od złodziei); W. Żytkowic vs W. Polecki; sesja w poniedziałek po Niedzieli Palmowej 1679 r.: P. Szynkowski vs J. Kawrocka (4 złp za słoninę)",
     "Grocho Kozłowic [Moskowic?] (Żyd), Wawrzyniec Żytkowic [Łytkowic?], Wojciech Polecki, Paweł Szynkowski, Jadwiga Kawrocka [?]",
     "4 złp",
     "Protestacja Żyda Grocha Kozłowicza przeciwko Wawrzyńcowi Żytkowicowi, który mając sprawę przed sądem wójtowskim z Wojciechem Poleckim na ustępie publicznie nazwał go 'złodziejem pogańskim', o co Żyd protestuje i żąda dowodu; poniżej sprawa Wawrzyńca Żytkowica przeciwko Wojciechowi Poleckiemu o niestawiennictwo (nakaz grzywien i przeprosin); na dole sesja w poniedziałek po Niedzieli Palmowej 1679 r.: sprawa Pawła Szynkowskiego przeciwko Kawrockiej o 4 złp za połeć słoniny (nakaz zapłaty do dnia dzisiejszego lub przysięga aktora).",
     """[fol. 110v]
Protestatur perfidus Grocho Kozłowic [Moskowic?] contra Laurentium Żytkowic.
Do Urzędu niniejszego przyszedłszy osobiście Żyd Grocho, iż mając sprawę pewną przed Sądem Wójtowskim z Wojciechem Poleckim, gdy na ustępie po sprawie wyszedł, tedy bez wszelkiej okazji dawnej powiadał publicznie na niego Wawrzyniec Żytkowic słowy niepoczciwemi mówiąc iż złodzieju z poganina, o co protestuje się Żyd Grocho przed sądem, żądając aby mu tego dowiódł albo przeprosił, oświadczając się tej protestacyi gdzie tego potrzeba będzie dochodzić.

Inter Laurentium Żytkowic Actorem et Albertum Polecki Citat[um].
Ponieważ na tak wiele pozwów y terminów prawnych pozwany nie stawał y owszem tak się to jawnie zeznaniem sługi okazało że tak hardzie odpowiedział iż ja na te pozwy stawać nie będę do tej sprawy, przeto sąd z takowego upornego niestawienia skazuje go jako powód nieposłuszny aby na przyszłej sesyi stanął, inaczej na więzienie skazanym zostanie i za wzgardę sądu grzywny zapłaci, a Aktorowi przeprosi i nakłady prawne odda. D[ecretum] est Cont[entum?].

Actum Feria Secunda post Dnicam Passionis Anno Dni 1679.
Inter Hon[estum] Paulum Szynkowski Actorem ac K. Kawrocka [?] Citat[am].
Skarżył Aktor na pozwaną o złotych 4 za słoninę, która wzięła na targu, jednak jej dotychczas nie oddała, gdyż mieszkając u niego pożyczyła mu korca. A iż do tego się Aktor nie zna y tego nie przyznawa, sąd niniejszy wysłuchawszy samej pozwanej przysięgę na to że winna złotych 4 nakazuje aby do dnia dzisiejszego oddała, chyba żeby miała świadka że mu nie winna, albo Aktor sumieniem swoim potwierdzi jako nie brał w domu słoniny y korca. D[ecretum] est Cont[entum?]."""),

    (224, "fol. 111r (103 / 111)", "1679",
     "Protestacja Marka Żyda z Lublina przeciwko furmanowi M. Niewierowskiemu o kradzież śledzi w drodze na jarmark do Turobina; zeznanie świadka A. Pączka ze wsi Olbięcin",
     "Marek Chaimowic [?] (Żyd z Lublina), M. Niewierowski (furman z Lublina), Stanisław Szebesowski [?], Paweł Norkowski, Andrzej Pączek (ze wsi Olbięcin)",
     "7 złp",
     "Protestacja Marka Żyda z Lublina przeciwko furmanowi z Lublina Niewierowskiemu: Żyd złożył u niego w domu dwie beczki śledzi, wioząc je na jarmark do Turobina na sprzedaż, a gdy pojechał, odkryto w jednej beczce brak śledzi i podejrzano furmana o kradzież (na wartość 7 złp); natychmiast delegowani z urzędu Stanisław Szebesowski i Paweł Norkowski zrobili wizję beczki u Żyda Marka w obecności świadka; poniżej zeznanie pracowitego Andrzeja Pączka ze wsi Olbięcina o tym, jak wiózł z Żydem śledzie do Turobina na jarmark i widział naruszoną beczkę.",
     """[fol. 111r]
Protestatur Iudaeus Marek Chaim[owicz?] contra Niewierowski [?] Vectorem de Lublin.
Do Urzędu niniejszego przyszedłszy osobiście Marek Żyd z Lublina protestuje się przeciwko furmanowi z Lublina, iż pomieniony protestujący odbierając te beczki w domu swoim zostawił, a skoro rano przed świtem wyjechał z Lublina wioząc też śledzie do Turobina na jarmark, tamże śledzie przedawać bez śledzi których tylko sprzedał za złotych 7, a ostatek było to iż okradziony na drodze z tych śledzi, gdyż było z wierzchu nowe bicie y korzenie bardzo ubyło, tedy oświadczywszy przed tymże furmanem który mówił zaraz in instanti pojechać do Turobina. A dla lepszej wiary protestujący za instancyą tegoż Żyda prosił o wizyą, na którą byli deputowani Sławetni Stanisław Szebesowski [?] y Paweł Norkowski na rewizyą beczki, którzy widząc w domu Niewiernego Żyda Berek [Marka] beczkę śledzi w jednej stronie puste były a na drugiej stronie były śledzie włożone, a w drugiej beczce było całe. Co za najlepszy dowód tej protestacyi zaraz in instanti stawił świadka swego furmana.

Testimonium ex parte perfidi M. [Marka].
Pracowity Andrzej Pączek ze wsi Olbięcina zeznając pod przysięgą na instancyą Żyda Marka takową relacyą przed Urzędem deputowanym na wizyą pod sumieniem uczynił, iż wóz miał na najęciu dnia czwartkowego aby do Turobina z nim pojechał na jarmark z beczką śledzi, jakom tak uczynił, y gdyśmy przyjechali do Turobina począł śledzie przedawać y rzuciłem się do beczki która była dobrze opatrzona, ale widząc iż w niej jedno dno puste się okazało, a z drugiej strony śledzie dobrze ułożone były, powiedziałem że się tu musiało coś stać na drodze, a Żyd zaraz narzekając bardzo na furmana że mu ukradł y kazał winy zapisywać, y natychmiast jechaliśmy do Kraśnika przed Urząd, gdzie relacyą jego do Akt niniejszych zapisano. D[ecretum] est Cont[entum?]."""),

    (225, "fol. 111v (103v / 111v)", "1679",
     "Sesja w piątek przed Zwiastowaniem NMP 1679 r.: J. Sadzioszek vs A. Pączek (dług za śledzie); G. Sędzicki vs W. Kogay (16 złp za grunty); powtórna kontumacja W. Kogaya vs Grocha Moskowicza",
     "Jan Sadzioszek [Sadzioski?], Andrzej Pączek, Grzegorz Sędzicki [Sędziński?], Wojciech Kogay [Kogaj?], Grocho Moskowic (Żyd)",
     "16 złp, 40 złp",
     "Sesja w piątek przed Zwiastowaniem NMP 1679 r.: 1) sprawa Jana Sadzioszka przeciwko Andrzejowi Pączkowi o zapłatę za śledzie (pozwany nie przeczy długu, obie strony mają wywieść świadectwo gdzie należy); 2) sprawa Grzegorza Sędzickiego przeciwko Wojciechowi Kogayowi o wielokrotne zadatki na grunta (16 złp — sprawa odłożona dla wyjazdu pozwanego do Zamościa, termin po przewodniej); 3) powtórna kontumacja Wojciecha Kogaya z powództwa Żyda Grocha Moskowicza o złotych czterdzieści — sąd nakazuje egzekucję na dobrach pozwanego pod rygorem sekwestracji.",
     """[fol. 111v]
Actum Feria Sexta ante Festum Annuntiationis Mariae Virginis 1679.

Inter Ioannem Sadzioszek Actorem et Andream Pączek Citat[um].
W sprawie o złotych cztery albo o beczkę śledzi Aktorowi, pozwanemu intentowanej, ponieważ Aktor żadnego dokumentu nie pokazuje aby to było przez pozwanego wzięte, jako też pozwany tego nie przeczy że z antenatów swoich kiedyś odbierał, to jednak pozwanego od niniejszej sprawy sąd wolnym czyni, dając im dylacyą do dni dwunastu aby się strony obiedwie wywiedły jako gdzie należy. D[ecretum] est.

Inter Hon[estum] Gregorium Sędzicki [Sędziński?] Actorem et Albertum Kogay Citat[um].
Na terminie dzisiejszym stanąwszy obliczne Uczciwy Grzegorz Sędzicki opowiedział iż dawał na kilka razy P. Wojciechowi Kogayowi złotych po 4, złotych 16, jako na grunt kupowany na tak wiele razy, a nie mając z czego zapłacić, dla czego protestuje się przed sądem, gdyż wtedy ten grunt w Zamościu był, a w którym upadek miał być przed sądem, przeto sąd zezwolił na jego potrzebę aby sobie w terminie wywiedł, gdyż jest w sprawie przed sądem. D[ecretum] est Cont[entum?].

Contumax Idem ex parte perfidi Grocho Moskowic.
Na terminie dzisiejszym powtórnej kontumacyi przeciwko Wojciechowi Kogayowi od Aktora stanął osobiście Grocho Moskowic o zapłatę o złotych czterdzieści, albo zastaw albo ciążę dopraszając się o egzekucyą, przeto sąd niniejszy zezwala na egzekucyą, skazując dekret aby mu we trzy dni oddał z nakładami prawnymi co się okaże pod rygorem zapłaty dalszej z takowej sumy. D[ecretum] est Cont[entum?].""")
]

for nr, pag, rok, opis, osoby, kwoty, uwagi, trans in raw_scans:
    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": "Protokół Wójt.-Ławn." if "Wójt" in opis or "Testimonium" in trans or "Obductio" in trans or "Adwocati" in trans or "Scabin" in trans else "Księga Miejska",
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "uwagi": uwagi,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

# Doprecyzowanie kategorii per skan
cat_map = {
    201: "Protokół Wójt.-Ławn.",
    202: "Protokół Wójt.-Ławn.",
    203: "Protokół Wójt.-Ławn.",
    204: "Zeznania Świadków",
    205: "Protokół Wójt.-Ławn.",
    206: "Protokół Wójt.-Ławn.",
    207: "Protokół Wójt.-Ławn.",
    208: "Obdukcja / Kryminalne",
    209: "Protokół Wójt.-Ławn.",
    210: "Suplika / Dział Majątkowy",
    211: "Suplika / Dział Majątkowy",
    212: "Ugoda / Kontrakt",
    213: "Protokół Wójt.-Ławn.",
    214: "Protokół Wójt.-Ławn.",
    215: "Zeznania / Kryminalne",
    216: "Dekret Sądowy / Kryminalne",
    217: "Dekret Sądowy / Kryminalne",
    218: "Zeznania Świadków",
    219: "Zeznania Świadków",
    220: "Rezygnacja / Sprzedaż Gruntu",
    221: "Rezygnacja / Sprzedaż Gruntu",
    222: "Rezygnacja / Sprzedaż Domu",
    223: "Protestacja / Sądowe",
    224: "Protestacja / Zeznania",
    225: "Protokół Wójt.-Ławn."
}
for item in main_data:
    if item["nr_skanu"] in cat_map:
        item["kategoria"] = cat_map[item["nr_skanu"]]

with open("main_data_j21_part9.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part9.json: {len(main_data)} skanow.")
