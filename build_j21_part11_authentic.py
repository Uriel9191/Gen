# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part10.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 250, f"Oczekiwano 250 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (251, "fol. 124r (116 / 124)", "1679",
     "Karta wklejona (fol. 124r): Replika Jana Grudzienia przeciwko protestacji o pobicie w sprawie Studzickiego/Cymbalisty",
     "Jan Grudzień, Stanisław [?] Studzicki [?], Pan Balcerowski [?]",
     "-",
     "Wklejona mniejsza karta (fol. 124r): odpowiedź procesowa Jana Grudzienia do sądu ('Sławetny Panie Sędzio y Dobrodzieju moy') w sprawie rzekomego pobicia i obdukcji przez syna Balcerowskiego/podwójciego, odpierająca kalumnie i domagająca się zwrotu kosztów prawnych.",
     """[fol. 124r]
Studzickiego Michała [?] Krysi [?] że bez niewinności pobitego etc.
Sławetny Panie Sędzio y Dobrodzieju moy.
[...] wespół z Zacnymi Collegami. Ten powtórnie protestował się przeciwko mnie jakobym go nieuczciwie bez żadnej przyczyny pobił ani go na rany ranił [...]. Skarga za to że dobrze się znanej inkwizycyi która jest zapisana tudzież y protestacyi jednak upraszam aby mi według prawa Contumacyi zniósł, która jest obrona że nie wiem w niebytności mojej prawa, aby mi expensu litis oddał które podał P. [...] rodzica swego z relacyi Pana Podwójciego Panem Batusikowicem [?], prosząc ratione obdukcyi uczynionej na syna P. Balcerowskiego [?], aby oto był sądzony wedle uznania umysłu mojego wielce łaskawych Panów tak calumnie które ponoszę od mego przeciwnika y od syna, aby według świętej sprawiedliwości osądzony był ten człowiek swawolny, o co y powtórnie upraszam do sądu mieć wielce łaskawych Panów. Jan Grudzień."""),

    (252, "fol. 124v (116v / 124v)", "1679",
     "Karta wklejona (fol. 124v): Wzajemne protestacje Sobestiana Studzickiego i Andrzeja Maciejewskiego alias Cymbalisty o bójkę i obdukcję ran",
     "Sobestian Studzicki, Andrzej Maciejewski alias Cymbalista [Cimbalista], Sobestian Balcerowski [?] (ławnik), Jan Chrzelewski (ławnik)",
     "-",
     "Odwrotna strona wklejonej karty (fol. 124v): sesja po oktawie Trójcy Św. ('Feria Sexta post Octavas S. Trinitatis' / 'Pentecostes') 1679 r.: protestacja mieszczanina Sobestiana Studzickiego przeciwko Andrzejowi Maciejewskiemu alias Cymbaliście o zelżenie słowami; poniżej kontraprotestacja Andrzeja Maciejewskiego Cymbalisty o najście w gospodzie i pobicie (z obdukcją ran przez ławników Jana Chrzelewskiego i Sobestiana Balcerowskiego).",
     """[fol. 124v]
Actum Feria 6ta post Dnicam tertiam Pentecostes [1679].
Protestatur Hon[estus] Sobestianus Studzicki Civis Crasn[icensis] Contra Andream Maciejewski alias Cimbalista.
Iż na niego poście przed domem czyimś uczynił zniechęć y nieuczciwe słowa zadał, które swego czasu świadectwem pokaże gdzie się z sprawy droga pokaże.

Sub eodem Actu in instanti przychodząc Andrzej Maciejewski Cimbalista reprotestuje się przeciwko Sobestianowi Studzickiemu y jego tej protestacyi mówiąc że nie miał przyczyny żadnej protestować y obdukcyi czynić ale mnie zbił, o co się protestuję: Iż on mnie znienacka na gospodzie naszedł kułakiem mi dał w gębę a potem pięścią w rękę y pchnął wrzucił mnie pod stół, a na dowód tych ran na instanti zaraz byli deputowani Sławetni Panowie Jan Chrzelewski y Sobestian Balcerowski [?] ławnicy którzy na oko takowe razy widzieli: Naprzód raz tłuczony na prawej ręce opuchły, członek wielki opuchły, w łokciu raz tłuczony, zębów dwa wybitych a trzeci rusza się, chustę miał na lewej stronie na skroni strzępioną, oraz krew na gębie płynęła. W zakrystyi rany opatrzono..."""),

    (253, "fol. 125r (117 / 125)", "1679",
     "Sesja przed św. Trójcą 1679 r.: Jan Grudzień z Zofią vs M. Cieszkowiczowa; kontrakt sprzedaży słodowni przez Walentego Kołodzieja z żoną Anną Żydowi Markowi za 150 złp",
     "Jan Grudzień, Zofia Grudzieniowa, Maryna Cieszkowiczowa (wdowa), Walenty Kołodziej [Kołodziejski?], Anna Kołodziejowa, Marek Chaja (Żyd), Wojciech Łysy [?], Maciej Kowalczyk",
     "150 złp, 100 złp, 50 złp",
     "Sesja w piątek przed Trójcą Św. 1679 r.: tytuł sprawy Jana Grudzienia z żoną Zofią przeciw wdowie Marynie Cieszkowiczowej; poniżej akt w sobotę przed Trójcą Św. 1679 r.: uczciwy Walenty Kołodziej z żoną Anną sprzedają swoją słodownię na przedmieściu kraśnickim przy szpitalu św. Ducha (obok Macieja Kowalczyka i Wojciecha Łysego) Żydowi Markowi za 150 złp (100 złp gotówką, 50 złp do spłaty).",
     """[fol. 125r]
Actum Feria 6ta ante Dnicam S. Trinitatis [post Pentecostes] Anno 1679.
Inter Ioannem Grudzień et Zophiam Consortem eius Actores et Marinam Cieszkowiczowa Viduam Citat[am].
W sprawie między Janem Grudzieniem y Zofią małżonkami Aktorami a Maryną Cieszkowiczową.

Actum Sabbato ante Dnicam S. Trinitatis Anno 1679.
Uczciwy Walenty Kołodziej poddany [mieszczanin] wspólnie z Anną Duzikówną [?] małżonką swoją sprzedali słodownię swoją własną z ogrodem i ze wszystkim gruntem na przedmieściu za Bramą Lubelską nad rzeką ku szpitalowi św. Ducha z jednej strony Wojciecha Łysego a z drugiej strony Macieja Kowalczyka leżącą, Żydowi Markowi mieszczaninowi kraśnickiemu za sumę złotych sto pięćdziesiąt (150 złp), z których zaraz odebrał sprzedawca sto złotych (100 złp), a na 50 złp dał mu czas do spłacenia, po oddaniu których 50 złp całkowicie go kwituje."""),

    (254, "fol. 125v (117v / 125v)", "1679",
     "Sesja po św. Trójcy 1679 r.: zeznania W. Stolarza i D. Chmielowej z Budzynia dla A. Gąsiorka (15 złp); A. Gąsiorek vs J. Wardęga; obdukcja ran Wawrzyńca Maśki",
     "Wojciech Stolarz (z Budzynia), Andrzej Gąsiorek [Gąsiorkiewicz?], Jakub Wardęga, Dorota Chmielowa (z Budzynia), Wawrzyniec Maśka [Maśko?], Jan Chrzelewski (ławnik), Sobestian Polusiewicz (ławnik)",
     "15 złp, 6 złp",
     "Sesja w poniedziałek po Trójcy Św. 1679 r.: 1) zeznania świadków Wojciecha Stolarza i Doroty Chmielowej z Budzynia z instancji Andrzeja Gąsiorka o 15 złp długu u Jakuba Wardęgi; 2) dekret w sprawie Andrzeja Gąsiorka przeciwko Jakubowi Wardędze o 15 złp (pozwany przyznał 6 złp, dylacja na postawienie sąsiada); 3) obdukcja ran Wawrzyńca Maśki dokonana przez ławników Jana Chrzelewskiego i Sobestiana Polusiewicza (razy na głowie i członkach z oskarżeniem Jędrzejowej [?]).",
     """[fol. 125v]
Actum Feria 2da post Dnicam Sanctae Trinitatis [1679].
Testimonium ex parte Andreae Gąsiorek [Gąsiorkiewicz?].
Uczciwy Wojciech Stolarz z Budzynia będąc zaciągniony na świadectwo z instancji Andrzeja Gąsiorka to pod sumieniem zeznał, żem był proszony od Andrzeja Gąsiorka do Jakuba Wardęgi o dług, abym mu oddał, niech się jeszcze poczeka, Wardęga odpowiedział oddam kiedy przyjdzie mój czas, a nie mogę wolno pozwać mnie jeśli chce więcej.

2 Testis Dorota Chmielowa [Chaiowa?] także z Budzynia to zeznała: Słyszałam kiedy Wojciech Gąsiorek słał córkę swoją do Wardęgi po złotych piętnaście długu prosząc aby mu oddał albo litości miał, powróciwszy się tak odpowiedziała: Od Wardęgi nie pójdę z domu ale dług oddam czasu swego, winien nic za długo.

Inter Andream Gąsiorek Actorem et Iacobum Wardęga Citat[um].
Skarżył Aktor na pozwanego o złotych piętnaście, pozwany nie zna się tylko do złotych sześciu a resztę zaprzeczył, przeto sąd niniejszy widząc że nie przyznaje sobie daje mu do drugiego dnia podjąć sąsiada swego, gdzie się nie sprawi bez pozwu na sądzie ma stanąć tam decyzja stanie.

Obductio Vulnerum Laurentii Maśka [Maśko?] subditi Crasn[icensis].
Stanęli przed urzędem ławnicy Jan Chrzelewski y Sobestian Polusiewicz którzy widzieli u tegoż pomienionego raz tłuczony na lewym boku, na ręce, dwa członki stłuczone krwawe, w tym razie daje winę Jędrzejowej [...] z poddanych [...] protestował się..."""),

    (255, "fol. 126r (118 / 126)", "1679",
     "Dylacja M. Pielaszkiewicz vs B. Kowal; kontrakt sprzedaży domu przez Wojciecha Kofranowica i żonę Jadwigę Żydowi Heliaszowi Korzennikowi za 250 złp (z czynszem 50 złp Bractwu Różańcowemu)",
     "Maciej Pielaszkiewicz, Benedykt Kowal, Wojciech Kofranowic [Kafrankowic?], Jadwiga Kofranowicowa, Heliasz Korzennik (Żyd), Wojciech Janaszkowic (wójt), Marcin Stawicki [?]",
     "250 złp, 50 złp, 150 złp",
     "Dylacja do środy w sprawie M. Pielaszkiewicza przeciw B. Kowalowi; poniżej akt rezygnacji i sprzedaży przed wójtem Wojciechem Janaszkowicem: uczciwy Wojciech Kofranowic z żoną Jadwigą sprzedają dom swój własny na przedmieściu kraśnickim (między Marcinem Stawickim a Janem Żydem) niewiernemu Żydowi Heliaszowi Korzennikowi za 250 złp (z czego 150 złp gotówką, a 50 złp na wyderkaf Bractwu Różańcowemu kościoła farnego — ciąg dalszy na fol. 126v).",
     """[fol. 126r]
Inter Hon[estum] Mathiam Pielaszkiewicz Actorem et Benedictum Kowal Citat[um].
Ponieważ strony obiedwie odwołały się na inkwizycyą a nie stawiły świadków, tedy sąd niniejszy odsyła tę sprawę do środy sine ullis dillationibus. D[ecretum] est Cont[entum?].

Sub eodem Actu.
Sub Iudicio Advocatiali Crasn[icensi] Resignatio inter Ingenuum Albertum Kofranowic [Kafrankowic?] et Consortem eius ac perfidum Iudaeum Heliam Korzennik facta.
W domu Sławetnego P. Wojciecha Janaszkowica Wójta y Sędziego Kraśnickiego przy obecności jego samego y Ławników tegoż Miasta z wiedzą nieodmienną zapisano: Iż Wojciech Kofranowic z małżonką swoją Jadwigą lata swoje doskonałe mając, z dobrym rozmysłem swoim y poradą przyjaciół swoich sprzedali dom swój własny w Kraśniku między z jednej strony Marcinem Stawickim [?] a z drugiej strony Janem Żydem leżący, niewiernemu Żydowi Heliaszowi Korzennikowi za sumę złotych polskich dwieście pięćdziesiąt (250 złp) dobrej monety, rachując po groszy 30 w złoty, z których sumy odebrali złotych sto pięćdziesiąt (150 złp), a na resztę kupiec winien jest pozostałą sumę złotych pięćdziesiąt (50 złp) Bractwu Różańca Świętego na dobrach swoich asekurovaną od której sumy co rocznie wyderkaf..."""),

    (256, "fol. 126v (118v / 126v)", "1679",
     "Dokończenie sprzedaży domu W. Kofranowica Żydowi Heliaszowi Korzennikowi (zapis 50 złp wyderkafu Bractwu Różańcowemu); sesja w czwartek po św. Albercie/Trójcy 1679 r.",
     "Wojciech Kofranowic, Heliasz Korzennik (Żyd)",
     "50 złp",
     "Dokończenie aktu sprzedaży domu Wojciecha Kofranowica Żydowi Heliaszowi Korzennikowi: szczegółowa klauzula o corocznym czynszu (wyderkafie) od 50 złp dla Bractwa Różańcowego i pełnym przeniesieniu praw własności na kupca Żyda; u dołu nagłówek sesji w czwartek po św. Trójcy 1679 r.",
     """[fol. 126v]
[...] temuż Bractwu po złotych półczwarta (3,5 złp?) rocznie od złotych pięćdziesiąt (50 złp), rozprawić prout supra notatum. Pomieniony kupiec Heliasz Korzennik dobrowolnie na siebie bierze tenże ciężar asekurując pomienione złote pięćdziesiąt na tymże placu y domu y dobrach swoich, oraz submittuje się wyderkaf należyty po złotych półczwarta co rok jako poddani bractwa płacić Bractwu Różańca Świętego, zwalniając sprzedawcę z tego ciężaru, a gdyby nie płacił tedy wolno brać pod intromissyą w te dobra y we wszelkie prawo własności, zrzekając się wszelkich praw do tego placu i domu na wieczne czasy. Które to kupno jest potwierdzone.

Actum Crasnicii coram Off[ici]o Advocatiali et Scabinor[um] Iurat[orum] Crasn[icensium] Feria Quarta post Festum SS. Trinitatis prox[ima] Anno Dni 1679."""),

    (257, "fol. 127r (119 / 127)", "1679",
     "Zeznania 4 świadków (Żyd Berek, Jakub Bobowski sługa radziecki, Jan Niedźwionek, Maryna Dukowa) z instancji Benedykta Kowala o bójce z M. Pielaszkiewiczem",
     "Benedykt Kowal, Berek (Żyd), Maciej Pielaszkiewicz, Jakub Bobowski (sługa radziecki), Jan Niedźwionek, Maryna Dukowa (żona Wawrzyńca Duka)",
     "-",
     "Cztery zeznania złożone pod przysięgą z instancji Benedykta Kowala w sprawie jego bójki z Maciejem Pielaszkiewiczem na jarmarku: 1) Żyd Berek zeznał, że w dzień św. Stanisława po południu Pielaszkiewicz i Kowal kłócili się przy kramach i Pielaszkiewicz uderzył Kowala laską; 2) Jakub Bobowski sługa radziecki zeznał, że widział jak Pielaszkiewicz zadał dwa razy laską Kowalowi; 3) Jan Niedźwionek potwierdził kłótnię i uderzenie laską; 4) Maryna Dukowa zeznała o wyzwiskach o kradzione buty i szarpaniu między nimi.",
     """[fol. 127r]
Testimonium ex parte Benedicti Kowal.
Perfidus Iudaeus Berko ad instantiam Kowal hoc recognovit his verbis: W jarmark w dzień św. Stanisława po południu hałasowali się P. Pielaszkiewicz z Banachem [Benedyktem Kowalem], słyszałem tylko że rzekł Pielaszkiewiczowi Banach: Ty złodzieju, a ten mu odpowiedział, po czym Pielaszkiewicz chwycił go laską y uderzył go po plecach raz i drugi, bili się obadwa y potem poszli. Więcej nie słyszał ani widział.

Secundus Testis Iacobus Bobowski sługa radziecki to pod przysięgą zeznał: Działo się to w sobotę w dzień św. Stanisława na jarmarku, widziałem jak Pielaszkiewicz uderzył Banacha dwa razy laską y gonił go aż do domu.

Tertius Testis Jan Niedźwionek toż samo zeznał z jakiej okazyi hałas się stał między Pielaszkiewiczem a Banachem tego nie wiem, tylko widziałem że Pielaszkiewicz dwa razy uderzył laską Banacha.

4tus Testis Regina [Marina] Dukowa małżonka Wawrzyńca Duka to pod przysięgą zeznała: Białogłowa to już temu rok była w domu moim y z Banachem Kowalem pokłóciła się, y Pielaszkiewicz rzekł do Banacha: Panie Banachu szkoda gadać, boś mi ukradł buty, na co Banach odpowiedział Pielaszkiewiczowi, że nieprawda, y tak się bili aż z płaczem rozeszli."""),

    (258, "fol. 127v (119v / 127v)", "1679",
     "G. Sokołowski vs P. Stankowski (odesłanie do zgody); contumacia W. Wardęgi (inst. bractwa); J. Grudzień vs M. Cieszkowiczowa; Z. Dzierzbowa vs P. Stankowski (spór o łąkę)",
     "Grzegorz Sokołowski, Paweł Stankowski, Wojciech Wardęga, Jan Grudzień, Maryna Cieszkowiczowa (wdowa), Zofia Dzierzbowa (wdowa)",
     "30 złp",
     "Cztery wpisy z sesji po Trójcy Św. 1679 r.: 1) sprawa Grzegorza Sokołowskiego przeciw Pawłowi Stankowskiemu o zadanie złodziejstwa — sąd odsyła do ugody przez sąsiadów; 2) kontumacja Wojciecha Wardęgi z instancji ks. promotora różańca; 3) dylacja w sprawie Jana Grudzienia przeciw wdowie Marynie Cieszkowiczowej na inkwizycję; 4) początek sprawy Zofii Dzierzbowej przeciwko Pawłowi Stankowskiemu o zatrzymanie łąki i długu z niej (ciąg dalszy na fol. 128r).",
     """[fol. 127v]
[...] temuż Bractwu Różańca.

Inter Gregorium Sokołowski Actorem et Paulum Stankowski Citat[um].
W sprawie o zadanie złodziejstwa sobie z obydwu stron, sąd niniejszy wysłuchawszy kontrowersyi stron obydwu odsyła tę sprawę do zgody aby sąsiedzi pogodzili bez wszelakich odwłok. D[ecretum] est Cont[entum?].

Contumax Albertus Wardęga ex Instantia Confrat[ernitatis] Rosarii.
Ratione soluti florenorum 30 quia non per se stetit neq[ue] per plenipotentem, est contumax. D[ecretum] est.

Inter Ioannem Grudzień Actorem et Viduam Cieszkowiczowa Citat[am].
Lubo ta sprawa mniej potrzebna była na dylacyą, jednakże sąd niniejszy daje dylacyą do tygodnia na inkwizycyą. D[ecretum] est.

Inter Sophiam Dzierzbowa Actricem et Dnum Paulum Stankowski Citat[um].
W sprawie między Zofią Dzierzbową a P. Pawłem Stankowskim o zatrzymanie łąki przez lat trzy do tegoż Stankowskiego należącej, z której pożytki wybierał, a według skargi Aktorki ma sobie szkodę na złotych..."""),

    (259, "fol. 128r (120 / 128)", "1679",
     "Dekret w sprawie Z. Dzierzbowej vs P. Stankowski (zwrot łąki i 40 złp przez Zofię lub ustąpienie); manifestacja Zofii Gawlikowej w asyście ławnika S. Grymuszki",
     "Zofia Dzierzbowa, Paweł Stankowski, Paweł Kukielnik [?], Zofia Gawlikowa (wdowa), Stanisław Grymuszka (ławnik)",
     "40 złp, 18 złp",
     "Dokończenie dekretu w sprawie Zofii Dzierzbowej przeciw Pawłowi Stankowskiemu: sąd ustala, że P. Stankowski trzymał łąkę w zastawie za 40 złp długu i nakazuje, aby Zofia Dzierzbowa zapłaciła mu 40 złp w dwie niedzieli i odzyskała łąkę, inaczej łąka ma pozostać w zastawie; u dołu manifestacja Zofii po śp. Gawliku w asyście ławnika Stanisława Grymuszki.",
     """[fol. 128r]
[...] świadectwa wiary godnego. A na ostatek zeznał świadek iż ta łąka była w zastawie u P. Pawła Stankowskiego za złotych czterdzieści (40 złp) przez niemało lat, z której pożytki wybierał. Sąd tedy niniejszy zrozumiawszy kontrowersyi stron obydwu, nakazuje aby sumę złotych czterdziestu (40 złp) Zofia Dzierzbowa pozwanemu za niedziel dwie oddała, za której oddaniem powinien pozwany łąkę Aktorki ustąpić bez żadnych szkód i przeszkód, a jeżeliby Aktorka jako uboga nie mogła do tego przyjść aby mu sumę zapłacić, tedy łąka w zastawie zostaje. D[ecretum] est Cont[entum?].

Honesta Sophia niegdy Gawlikowa cum assistentia Dni Stanislai Grymuszka Scabini Iurati Crasn[icensis] [manifestuje się...]."""),

    (260, "fol. 129v (121v / 129v)", "1679",
     "Zeznanie wdowy Magdaleny Soptowej [Sobkowej?] o 20 złp długu po zmarłym Macieju Krawcu u Żyda Moszka i podziale na córki Annę i Zofię (fol. 129v — brak klatki 128v/129r)",
     "Magdalena Soptowa [Sobkowa?] (wdowa), Maciej Krawiec (zmarły), Anna Krawcówna, Zofia Krawcówna, Moszko (Żyd), Stanisław Grymuszka (ławnik)",
     "20 złp",
     "Uwaga kodykologiczna: po fol. 128r (#259) następuje karta oznaczona u dołu jako 129v (brak klatki 128v/129r). Treść: akt przed urzędem wójtowsko-ławniczym z udziałem ławnika Stanisława Grymuszki — wdowa Magdalena Soptowa [Sobkowa?] (siostra śp. Macieja Krawca) i córki Anna i Zofia z pierwszego i drugiego małżeństwa rozliczają sumę 20 złp odebraną od Żyda Moszka na duszę zmarłego Macieja.",
     """[fol. 129v — brak klatki 128v/129r w mikrofilmie]
[...] na imię Anna Córka [...]
Do Urzędu y Akt niniejszych Wójt[owskich] Ławn[iczych] Kraśn[ickich] przyszedłszy obliczne Uczciwa Magdalena Soptowa [Sobkowa?] białogłowa lat swoich dorosłych niegdy Macieja Krawca siostra rodzona y Anna córka nieboszczyka tegoż Macieja z pierwszego małżeństwa, w asyście ławnika Stanisława Grymuszki jawnie i dobrowolnie wyznali, iż po śmierci nieboszczyka brata swego Macieja Krawca odebrali od niewiernego Żyda Moszka złotych dwadzieścia (20 złp) w dobrej monecie, które 20 złp obrócili na duszę nieboszczyka, a druga część między siostry z pierwszego i drugiego małżeństwa, to jest Zofię żonę nieboszczyka y córkę jej z pierwszego małżeństwa zgodnie rozdzielili, kwitując Żyda Moszka. Co jest do Akt niniejszych zapisano."""),

    (261, "fol. 130r (122 / 130)", "1679",
     "Sesja przed św. Trójcą 1679 r.: Jan Sandomierski vs Wojciech Łatka (partactwo płótna i czapek); Andrzej Gąsiorek vs Jakub Wardęga (15 złp długu)",
     "Jan Sandomierski [Sandomirski?], Wojciech Łatka, Andrzej Gąsiorek [Gąsiorkiewicz?], Jakub Wardęga",
     "15 złp, 6 złp",
     "Sesja w piątek przed Trójcą Św. 1679 r.: 1) sprawa Jana Sandomierskiego przeciwko Wojciechowi Łatce o partactwo płótna i czapek — odesłanie do zgody na środę pod rygorem kary; 2) sprawa Andrzeja Gąsiorka przeciw Jakubowi Wardędze o 15 złp długu (pozwany przyznał 6 złp i powołał się na sąsiada, sąd nakazuje okazanie świadków).",
     """[fol. 130r]
Actum Feria Sexta ante Festum SS. Trinitatis Anno Dni 1679.
Inter Dnum Ioannem Sandomierski Actorem et Albertum Łatka Citat[um].
Dana jest dylacya do pierwszego sądu to jest w środę o partactwo płótna które pozwany pokrzywdził y czapek, ma stanąć na środę bliską przyszłą pod terminem zawitym. D[ecretum] est Cont[umax].

Inter Andream Gąsiorek de Budzyń Actorem et Hon[estum] Iacobum Wardęga Citat[um].
W sprawie o złotych piętnaście przez Aktora pozwanemu intentowanej, pozwany stanąwszy przyznał się że mu winien złotych 6, a resztę zaprzeczył, przeto sąd nakazuje aby Aktor świadków stawił na przyszły termin. D[ecretum] est."""),

    (262, "fol. 130v (122v / 130v)", "1679",
     "Sesja w oktawę Bożego Ciała 1679 r.: sprzedaż słodowni za Bramą Lubelską przez Piotra Ogonka alias Kołodzieja i żonę Annę na rzecz Żyda Marka za 150 złp (z czynszem Bractwa Różańcowego)",
     "Piotr Ogonek alias Kołodziej, Anna Ogonkowa, Marek Chaja (Żyd), Wojciech Janaszkowic (wójt), Maciej Kowalczyk (sąsiad)",
     "150 złp, 3 złp 15 gr",
     "Sesja we wtorek w oktawę Bożego Ciała 1679 r. przed wójtem Wojciechem Janaszkowicem: uczciwy Piotr Ogonek alias Kołodziej z żoną Anną sprzedają słodownię swoją własną z ogrodem na Przedmieściu za Bramą Lubelską (obok Macieja Kowalczyka) Żydowi Markowi za 150 złp, z obowiązkiem opłacania corocznego czynszu wyderkafowego dla Bractwa Różańcowego (3,5 złp) oraz zwolnieniem sprzedawcy od tego ciężaru.",
     """[fol. 130v]
Actum Feria 2da post Dnicam infra Octavas Dni Corporis Christi 1679.
Resignatio inter Petrum Ogonek alias Kołodziej et Perfidum Marcum Chaja Iudaeum.
Przed Sławetnym P. Wojciechem Janaszkowicem Wójtem y Sędzią Kraśnickim przy obecności ławników stanąwszy Piotr Ogonek z żoną Anną zeznał iż sprzedał słodownię swoją własną z stodołą i gruntem na Przedmieściu za Bramą Lubelską (między Maciejem Kowalczykiem a drogą pospolitą) Żydowi Markowi za sumę złotych polskich sto pięćdziesiąt (150 złp) dobrej monety, z których sumy odebrali od kupca, a na dług szpitala kraśnickiego i Bractwa Różańcowego zostawiają wyderkaf co rocznie po złotych 3 groszy 15 płacić, zwalniając sprzedającego od tego ciężaru na wieczne czasy. D[ecretum] est."""),

    (263, "fol. 131r (123 / 131)", "1679",
     "Sesja w środę przed św. Małgorzatą 1679 r.: obdukcja ran Żydówki Baranowej (ławnicy J. Chrzelewski i S. Babiński); sprawa J. C. Siemianowskiego przeciwko czeladzi M. Ćwikły o kradzież sukien w pożarze",
     "Baranowa (Żydówka), Jan Chrzelewski (ławnik), Sobestian Babiński (ławnik), J. C. Siemianowski (szlachetny), Mateusz Ćwikła [Cwikła?]",
     "-",
     "Sesja w środę w oktawę Bożego Ciała / przed św. Małgorzatą 1679 r.: 1) obdukcja ran niewiernej Żydówki Baranowej dokonana przez ławników Jana Chrzelewskiego i Sobestiana Babińskiego (stłuczenia na skroni, głowie, członkach i nodze); 2) sprawa szlachetnego J. C. Siemianowskiego przeciwko czeladzi Mateusza Ćwikły o zrabowanie rzeczy i sukien podczas pożaru (ciąg dalszy na fol. 131v).",
     """[fol. 131r]
Actum Feria Quarta infra Octavas Corporis Christi Anno Dni 1679.
Actum Feria 4ta ante Festum S. Margaritae.
Obductio Vulnerum Infidelis Iudaeae Baranowa.
Na instancyą niewiernej Żydówki Baranowej byli deputowani Sławetni Jan Chrzelewski y Sobestian Babiński którzy takowe razy widzieli: Naprzód tłuczony na lewej skroni, na głowie raz tłuczony, na ręce członek stłuczony, na nodze prawej rana, i zaprezentowała suknię poszarpaną, z czego daje winę [...]

Actum Feria 4ta ante Festum S. Margaritae Virg[inis] [1679].
W sprawie o zgubę między Szlachetnym P. Siemianowskim a czeladzią Mateusza Ćwikły, iż podczas pożaru w mieście zginęły rzeczy różne y suknie, o co nikomu winy nie daje tylko tym którzy tam blisko byli a osobliwie czeladzi Mateusza Ćwikły. Sąd nakazuje aby strony stanęły z świadkami w piątek..."""),

    (264, "fol. 131v (123v / 131v)", "1679",
     "Dokończenie sprawy Siemianowskiego; sprawa W. Wardęgi vs J. Wardęgi o siekierę i konia; 3 zeznania (Dorota Jacikowa, Jadwiga Jędrzejowska, Zofia Mazurkowa) o napaści Jakuba Wardęgi z siekierą na brata",
     "Wojciech Wardęga, Jakub Wardęga, Dorota Jacikowa, Jadwiga Jędrzejowska, Zofia Mazurkowa",
     "-",
     "Dokończenie sprawy Siemianowskiego; poniżej sprawa Wojciecha Wardęgi przeciwko bratu Jakubowi Wardędze o samowolne zabranie siekiery i konia oraz napaść z siekierą (sąd nakazuje przysięgę, a za fałszywe świadectwo więzienie); następnie trzy zeznania kobiet-świadków (Doroty Jacikowej, Jadwigi Jędrzejowskiej i Zofii Mazurkowej) opisujących jak Jakub Wardęga wpadł z siekierą na dom brata Wojciecha i chciał go rąbać.",
     """[fol. 131v]
[...] ani nie widzieli przybycia kto by tak uczynił przy bytnosci gospodarza y sąsiadów.

Inter Albertum Wardęga Actorem et Iacobum Wardęga Citat[um].
Skarżył Aktor na pozwanego że mu siekierę w polu pożyczył y nie oddał, także konia wziął bez opowiedzi y robił nim, a gdy się upomniał rzucił się z siekierą na niego. Sąd nakazuje przysięgę oraz więzienie za porwanie się z siekierą.

Testimonium ex parte Alberti Wardęga:
1 Testis Honesta Dorota Jacikowa to pod przysięgą zeznała: Iż w niedzielę po obiedzie przyszedł Jakub Wardęga do brata swego z siekierą y chciał ciąć ale go żona broniła, ledwo się wyprosił.
2 Testis Honesta Jadwiga Jędrzejowska zeznała: Dobrze tego dnia Jakub Wardęga przyszedł do domu brata z siekierą i chciał rąbać, aż ledwie go odciągnięto.
3 Testis Honesta Zofia Mazurkowa była przy tym gdy Jakub Wardęga napadł z siekierą młodszego brata i żonę, chcąc go rąbać aż go ledwie uratowano."""),

    (265, "fol. 132r (124 / 132)", "1679",
     "Sesja przed Niedzielą po Przeniesieniu relikwii 1679 r.: zeznanie Marcyanny Mikołajowej z instancji Andrzeja Cymbalisty o bójce ze Studzickim w domu Chmielowej",
     "Marcyanna Mikołajowa, Andrzej Maciejewski alias Cymbalista, Sobestian Studzicki",
     "10 złp",
     "Sesja w piątek przed niedzielą po Przeniesieniu relikwii 1679 r.: zeznanie uczciwej Marcyanny Mikołajowej z instancji Andrzeja Cymbalisty o bójce w domu Chmielowej w niedzielę wieczorem, gdzie Sobestian Studzicki pobił Cymbalistę i wybił mu dwa zęby.",
     """[fol. 132r]
Actum Feria 6ta ante Dnicam post Translationem S. Stanislai [?] A.D. 1679.
Testimonium ex parte Andreae Cimbalista.
Honesta Marcyanna Mikołajowa sub iuramento recognovit:
W przeszły poniedziałek w domu Chmielowej weszłam do sieni i zobaczyłam jak Sobestian Studzicki bił Cymbalistę, rzucił go na ziemię, chwycił za gardło y nie puszczał, aż się wyrwał y uciekł do izby, ale Studzicki gonił go aż do izby, powalił na ziemię i wybił mu dwa zęby, żądając potem 10 złp... Więcej nie wiem tylko żem widziała że Cymbalista pobity był."""),

    (266, "fol. 132v (124v / 132v)", "1679",
     "Drugi świadek w sprawie Cymbalisty; contumacia Sobestiana Studzickiego (inst. Andrzeja Cymbalisty); relacja woźnego w sprawie T. Pąskiewicza vs Żyd Perek Kopel",
     "Andrzej Maciejewski alias Cymbalista, Sobestian Studzicki, Tomasz Pąskiewicz, Perek Kopel (Żyd)",
     "-",
     "Zapis drugiego świadka (wyblakły u góry); poniżej kontumacja Sobestiana Studzickiego z instancji Andrzeja Cymbalisty za niestawiennictwo przed sądem; na dole wpis o przysiędze Tomasza Pąskiewicza przeciwko Żydowi Perkowi Koplowi i uwolnieniu od dalszych pretensji.",
     """[fol. 132v]
2dus Testis [zapis wyblakły / nieczytelny w górnej części].

Sobestianus Studzicki Contumax ex Instantia Andreae Cimbalistae Actoris.
Ponieważ Sobestian Studzicki mieszczanin kraśnicki będąc przypozwany po raz trzeci do sądu nie stawał ani przez się ani przez plenipotenta, przeto sąd skazuje go za niestawienie na kontumacyą i nakłady prawne.

Diligentia Hon[esti] Thomae Pąskiewicz iuxta Decretum Contra Perek Kopel Iudaeum, qui iuramentum praestitit iuxta Decretum et ab omni impetitione liber pronuntiatur."""),

    (267, "fol. 133r (125 / 133)", "1679",
     "Sesja po św. Małgorzacie 1679 r.: ks. J. Przyłuba vs K. Trybałowa; A. Wardęga vs W. Sławicki; początek procesu Bractwa Różańcowego przeciwko Walentemu Dubielowi o 100 złp wyderkafu na placu w rynku",
     "ks. Jan Przyłuba, Krystyna Trybałowa, Wojciech Wardęga, Wawrzyniec Sławicki [Kielich?], Walenty Dubiel, Michał Dubiel (zmarły), ks. Augustyn Pomoracki (promotor różańca)",
     "100 złp, 3 złp",
     "Sesja w piątek po św. Małgorzacie 1679 r.: 1) sprawa ks. Jana Przyłuby przeciwko Krystynie Trybałowej o niezapłacony czynsz z roli; 2) sprawa Wojciecha Wardęgi przeciw Wawrzyńcowi Sławickiemu o snopy na polu; 3) obszerny proces Bractwa Różańcowego i promotorów (ks. A. Pomorackiego i starszych) przeciwko Walentemu Dubielowi o 100 złp sumy wyderkafowej zabezpieczonej przez nieboszczyka Michała Dubiela (z czynszem 3 złp rocznie) na placu w rynku (ciąg dalszy na fol. 133v–134r).",
     """[fol. 133r]
Actum Feria 6ta post Festum S. Margaritae Virg[inis] A.D. 1679.
Inter Rdum Ioannem Przyłuba Actorem et H. Christinam Trybałowa [Trybulka?].
W sprawie o czynsz z roli przez trzy lata zatrzymany i niezapłacony, dylacya do poniedziałku.

Inter Albertum Wardęga Actorem et Laurentium Sławicki [Kielich?] de Stary Kraśnik.
W sprawie wyznaczonej dekretem sądu pozwani stanęli obliczne, przysięgę na snopy odprawili, termin zawity na przyszły sąd.

Inter Adm[odum] Rdum Dnum Promotorem Confrat[ernitatis] Rosarii ac Seniores eiusdem Confraternitatis Actores et Valentinum Dubiel Civem Crasn[icensem] Citat[um].
W sprawie między stronami o długi czynszowe Bractwa Różańcowego z wyderkafu: iż nieboszczyk Michał Dubiel asekurował na dobrach swoich sumę sto złotych (100 złp) i wyderkaf co rok po złotych 3 dla Bractwa, od którego czasu przez lat pięć nie płacono..."""),

    (268, "fol. 133v (125v / 133v)", "1679",
     "Ciąg dalszy procesu Bractwa Różańcowego vs Walentego Dubiela o 100 złp wyderkafu (sukcesja po Michale Dubielu i plac w rynku)",
     "Walenty Dubiel, Michał Dubiel (zmarły), Anna Dubielowa, Jakub Łysowski [?]",
     "100 złp, 150 złp",
     "Ciąg dalszy procesu na fol. 133v: Walenty Dubiel jako sukcesor po bracie Michale Dubielu tłumaczy się z obciążenia placu w rynku sumą 100 złp dla Bractwa Różańcowego oraz 150 złp na kościele, prosząc o rozłożenie lub zwolnienie — sąd bada zapisy w księgach (ciąg dalszy dekretu na fol. 134r).",
     """[fol. 133v]
[...] A że sukcesor po śmierci Michała Dubiela pozostał Walenty Dubiel, brat jego rodzony, a także Anna Dubielowa wdowa pozostała, żądał Aktor aby sukcesorowie spłacali wyderkaf. Pozwany Walenty Dubiel stanąwszy obliczne przyznał dług 100 złp na placu w rynku leżącym, który przedtem brat Michał asekurował, jakoby też 150 złp na kościele, jednak prosił aby sąd nie zmuszał go do natychmiastowej spłaty z powodu biedy i spustoszenia placu. Sąd niniejszy przeglądając zapisy nakazuje aby Walenty Dubiel jako sukcesor na dobrach po bracie Michale pozostałych..."""),

    (269, "fol. 134r (126 / 134)", "1679",
     "Dekret Bractwa Różańcowego vs W. Dubiela (spłata 100 złp i czynszów); W. Dubiel vs A. Dubielowa o wydanie zapisów po Michale Dubielu",
     "Walenty Dubiel, Anna Dubielowa, Michał Dubiel (zmarły), ks. Augustyn Pomoracki",
     "100 złp, 3 złp",
     "Zakończenie dekretu w sprawie Bractwa Różańcowego przeciw Walentemu Dubielowi: sąd potwierdza ważność zapisu 100 złp sumy kapitalnej na placu w rynku i nakazuje coroczne płacenie prowizji (3 złp rocznie) pod rygorem egzekucji na placu; poniżej sprawa Walentego Dubiela przeciwko bratowej Annie Dubielowej o zwrot dokumentów i rzeczy po śp. Michale Dubielu.",
     """[fol. 134r]
[...] opłacać wyderkaf według prawa. Sąd tedy nakazuje aby Walenty Dubiel płacił prowizyą należytą od sumy 100 złp Bractwu Różańcowemu co rocznie po złotych 3 bez żadnej zwłoki pod rygorem intromissyi w plac na rynku, który dekret od stron jest przyjęty.

Inter Valentinum Dubiel Actorem et Annam Dubielowa Citat[am].
W sprawie o wzięcie różnych rzeczy i zapisów po nieboszczyku Michale Dubielu, sąd nakazuje aby pozwana wydała dokumenta Aktorowi na niedziel sześć. D[ecretum] est."""),

    (270, "fol. 134v (126v / 134v)", "1679",
     "Żyd Izydor vs Jan Papaj (kradzież przez podkopanie żłobu); dekret W. Wardęgi vs brata Jakuba Wardęgi o najście z siekierą (więzienie i 30 grzywien kary)",
     "Izydor (Żyd), Jan Papaj, Wojciech Wardęga, Jakub Wardęga (brat)",
     "30 grzywien, 10 grzywien",
     "Dwa dekrety na fol. 134v: 1) sprawa Żyda Izydora przeciwko Janowi Papajowi o kradzież korca przez podkopanie żłobu w nocy (pozwany ma przysiąc, że nie kradł ani nie podkopywał, po przysiędze uwolniony); 2) surowy dekret w sprawie Wojciecha Wardęgi przeciw bratu Jakubowi Wardędze o gwałtowne najście na dom z siekierą i chęć zabicia (potwierdzone przez 3 świadków) — sąd skazuje Jakuba na więzienie w wieży, 10 grzywien dla sądu i 30 grzywien dla brata pod zakładem 30 grzywien.",
     """[fol. 134v]
Inter Iudaeum Izydor Actorem et Ioannem Papaj Citat[um].
Decretum Iudicii: Ponieważ pozwany Papaj nie przyznawa się do kradzieży korca przez podkopanie żłobu w nocy, tedy sąd nakazuje aby pozwany przysiągł w piątek iż tego korca nie brał ani nie podkopywał, po wykonaniu czego będzie wolny.

Inter Albertum Wardęga Actorem et Iacobum Wardęga fratrem eius Citat[um].
W sprawie o najście na dom z gwałtem z siekierą y chęć zabicia brata rodzonego, ponieważ się to z świadectw trzech świadków jasno pokazało, że Jakub Wardęga bez żadnej przyczyny naszedł na dom brata swego z siekierą i rąbać chciał, sąd skazuje go na więzienie w wieży, 10 grzywien dla sądu oraz 30 grzywien dla Aktora pod zakładem 30 grzywien za takowy gwałt. D[ecretum] est."""),

    (271, "fol. 135r (127 / 135)", "1679",
     "Sesja po św. Jakubie / Małgorzacie 1679 r.: Łukasz Cielak vs Józef Babak (pobicie dziecka); W. Wardęga vs W. Sławicki; protestacja Wojciecha Karaskiego przeciwko Żydowi Szmulowi o posądzenie o podpalenie",
     "Łukasz Cielak [Cieląg?], Józef Babak, Wojciech Wardęga, Wawrzyniec Sławicki, Wojciech Karaski, Szmul (Żyd)",
     "-",
     "Sesja w poniedziałek po św. Jakubie/Małgorzacie 1679 r.: 1) skarga Łukasza Cielaka przeciw Józefowi Babakowi o pobicie syna (dylacja na świadków); 2) sprawa Wojciecha Wardęgi przeciw Sławickiemu (dylacja); 3) protestacja uczciwego Wojciecha Karaskiego przeciwko Żydowi Szmulowi, który po pożarze miasta zarzucił mu podłożenie ognia i szkalował jego dobrą sławę przed ludźmi.",
     """[fol. 135r]
Actum Feria 2da post Festum S. Iacobi [?] prox[ima] A.D. 1679.
Inter Lucam Cielak [Cieląg?] Actorem et Iosephum Babak Citat[um].
Skarżył Aktor na pozwanego o pobicie dziecięcia swego bez żadnej przyczyny według obdukcyi urzędowej, pozwany nie przyznaje się do bicia, tedy sąd daje dylacyą stronom na postawienie świadków na przyszły piątek.

W sprawie między Wardęgą a Sławickim o kradzież, pozwany gotów świadectwo okazać, dylacja do przyszłej środy.

Honestus Albertus Karaski Protestatur Contra Infidelem Iudaeum Smul [Szmul].
Iż po tym ogniu gdy miasto gorzało, rzekł na niego Żyd Szmul że podłożył ogień, o co solenniter protestuje się przed sądem przeciwko niewiernemu Szmulowi iż nie mając żadnego dokumentu publicznie na niego mówi y dobrą sławę szkaluje, oświadczając się że w ten czas na jarmarku w Opolu był z Wojciechem Kogayem, czego świadków stawi. D[ecretum] est."""),

    (272, "fol. 135v (127v / 135v)", "1679",
     "Sesja przed św. Marią Magdaleną 1679 r.: zeznania 3 świadków (Dorota Szulowa, Małgorzata, Piotr Tokarz) z instancji Łukasza Cielaka o pobiciu dziecka przez Józefa Babaka",
     "Dorota Szulowa, Małgorzata (dziewczyna służąca), Piotr Tokarz, Łukasz Cielak [Cieląg?], Józef Babak",
     "-",
     "Sesja w środę przed św. Marią Magdaleną 1679 r.: trzy zeznania świadków z instancji Łukasza Cielaka w sprawie pobicia dziecka przez Józefa Babaka: 1) Dorota Szulowa zeznała o głośnym płaczu dziecka i kłótni z Babakiem; 2) służąca Małgorzata potwierdziła pobicie dziecięcia przez Babaka bez przyczyny; 3) Piotr Tokarz zeznał pod przysięgą, że widział jak Babak zbił dziecko Cielaka niewinnie.",
     """[fol. 135v]
Actum Feria 4ta ante Festum S. M. Magdalenae A.D. 1679.
Testimonium ex parte Lucae Cielak.
1. Honesta Dorothea Szulowa to pod przysięgą zeznała: Słyszałam płacz wielki dziecięcia na placu, pobiegłam i widziałam jak Babak bił dziecię niewinnie mówiąc aby poszło, a Cielakowa płakała na ten czas.
2. Małgorzata dziewczyna u P. Tokarza zeznała: Żem była w sieni, słyszałam krzyk dziecięcia, a gdy wyszłam widziałam jak Babak bił to dziecię Cielakowe bez żadnej przyczyny.
3. Honestus Petrus Tokarz to pod przysięgą zeznał: Że widziałem jak Józef Babak dziecię małe syna Cielakowego pobił niewinnie na ulicy, o co świadczę pod przysięgą."""),

    (273, "fol. 136r (128 / 136)", "1679",
     "Wyrok Łukasz Cielak vs Józef Babak (więzienie, 3 grzywny i 20 plag?); sesja w św. Marię Magdalenę 1679 r.: Piotr Kołodziej vs Zofia Pąskowa",
     "Łukasz Cielak, Józef Babak, Piotr Kołodziej, Zofia Pąskowa [?]",
     "3 grzywny, 20 grzywien",
     "Dekret w sprawie Łukasza Cielaka przeciwko Józefowi Babakowi o pobicie dziecka: sąd uznaje winę Babaka na podstawie obdukcji i 3 świadków, skazując go na więzienie przez 3 niedziele, 3 grzywny dla sądu i przeprosiny pod zakładem 20 grzywien; poniżej sesja w dzień św. Marii Magdaleny 1679 r.: sprawa Piotra Kołodzieja przeciwko Zofii Pąskowej o zadanie złodziejstwa (dylacja do tygodnia).",
     """[fol. 136r]
Inter Lucam Cielak Actorem et Iosephum Babak Citat[um].
Skarżył Aktor na pozwanego o pobicie dziecięcia swego na ulicy według obdukcyi. Sąd niniejszy zrozumiawszy kontrowersyi stron obydwu, ponieważ Aktor stawił trzech świadków którzy zeznali pobicie dziecięcia, skazuje pozwanego na więzienie przez niedziele trzy, grzywien 3 sądowi oraz na przeproszenie Aktora y pokrycie nakładów prawnych, a gdyby która strona nie zachowała pokoju, pod zakładem dwudziestu grzywien (20 grzywien). D[ecretum] est.

Actum Feria 6ta in Festo S. Mariae Magdalenae prox[imo] [1679].
Inter Petrum Kołodziej Actorem et Zophiam Pąskowa [?] Citat[am].
Skarżył Aktor na pozwaną o zadanie złodziejstwa, pozwana chce odpowiedzieć bez opiekuna, dylacya do tygodnia jest pozwolona."""),

    (274, "fol. 136v (128v / 136v)", "1679",
     "Zeznania 2 świadków (wdowy Maryny Kwiatkowej i ławnika Tomasza Pąskowica) z instancji Wojciecha Karaskiego o rozmowie z Żydówką Ryfką o pożarze miasta i winiarni",
     "Wojciech Karaski, Maryna Kwiatkowa (wdowa), Ryfka Szmulowa (Żydówka), Szmul (Żyd), Tomasz Pąskowicz (ławnik)",
     "-",
     "Dwa pierwsze zeznania świadków z instancji Wojciecha Karaskiego (oczyszczające go z zarzutu podpalenia przez Żyda Szmula i jego żonę Ryfkę): 1) wdowa Maryna Kwiatkowa zeznała o rozmowie z Żydówką Ryfką i Żydem Szmulem po piwo oraz o wzajemnych pretensjach o koszule i poszewki z pożaru; 2) ławnik przysięgły Tomasz Pąskowicz zeznał, że po ogniu wprowadził się do niego Żyd Szmul z żoną Ryfką i dziękowali Bogu za uratowanie rzeczy przez ogień przy pomocy ludzi i klasztoru.",
     """[fol. 136v]
Testimonium ex parte Alberti Karaski deductum.
1. Vidua Maryna Kwiatkowa to pod przysięgą zeznała: Tydzień temu w dzień piątkowy poszłam do domu Ryfki Żydówki po piwo, gdzie zastałam ją mówiącą o ogniu z Żydem Szmulem, y rzekła Żydówka Ryfka że Karaskowa podczas ognia wzięła dwie koszule moje y poszewkę, na co ja rzekłam że nieprawda, bo ona ma dobrą sławę, a Żyd Szmul też na ten czas wyznawał co mówił, a potem wyszli.
2dus Testis Honestus Thomas Pąskowicz Scabinus Iuratus sub fide test[imonium] recognovit: Po ogniu gdy miasto zgorzało wprowadził się do domu mojego Żyd Szmul z żoną swoją Ryfką, gdzie często opowiadali jako im podczas ognia ludzie y księża z klasztoru dużo rzeczy ratowali, y dziękowali P. Bogu za uratowanie z ognia, nigdy nie wspominając aby Karaski miał coś wziąć lub spalić..."""),

    (275, "fol. 137r (129 / 137)", "1679",
     "Zeznania 3 kolejnych świadków (Marianny Dąbrowskiej, Wojciecha Kogaya, i innego świadka) dla Wojciecha Karaskiego o pożarze i jarmarku w Opolu",
     "Wojciech Karaski, Marianna Dąbrowska (żona Stanisława), Ryfka (Żydówka), Wojciech Kogay [Kogaj?], Stanisław Dąbrowski",
     "-",
     "Trzy kolejne zeznania świadków z instancji Wojciecha Karaskiego: 3) Marianna żona Stanisława Dąbrowskiego zeznała o rozmowie z Żydówką Ryfką po ogniu (Ryfka dziękowała Bogu i ludziom za ratunek); 4) świadek zeznał pod przysięgą, że w dzień pożaru był razem z Wojciechem Karaskim i Wojciechem Kogayem na jarmarku w Opolu Lubelskim; 5) Wojciech Kogay potwierdził pod przysięgą, że był w ten dzień z Wojciechem Karaskim na jarmarku w Opolu.",
     """[fol. 137r]
[...] iżby miała zginąć, albo żeby mieli jaką krzywdę od Karaskiego mieć.
3tius Testis Uczciwa Marianna Stanisława Dąbrowskiego małżonka:
Przyszłam do domu Ryfki Żydówki po ogniu i zastałam ją siedzącą, spytałam jej dawno się to działo, odpowiedziała mi Ryfka: po ogniu ludzie z klasztoru ratowali, nie mam żadnej szkody z ludzi tylko z ognia, y dziękowała ludziom.

4tus Testis [imię nieczytelne] to pod przysięgą zeznał: Kiedy miasto Kraśnik zgorzało byłem na jarmarku w Opolu tego dnia z Wojciechem Karaskim y z Kogayem byliśmy razem na jarmarku w Opolu y razem z Opola powróciliśmy do domu.

5tus Testis Wojciech Kogay zeznał że razem z Karaskim na jarmarku w Opolu byli tego dnia kiedy miasto zgorzało, a wracając do domu dowiedzieli się o ogniu y nieszczęściu w mieście, co zeznaję pod sumieniem.""")
]

cat_map = {
    251: "Replika / Pismo Procesowe",
    252: "Protestacje / Obdukcja",
    253: "Kontrakt / Sprzedaż",
    254: "Zeznania / Obdukcja",
    255: "Rezygnacja / Sprzedaż Domu",
    256: "Rezygnacja / Wyderkaf",
    257: "Zeznania Świadków",
    258: "Protokół Wójt.-Ławn.",
    259: "Dekret / Zastaw Łąki",
    260: "Zeznania / Rozliczenie",
    261: "Protokół Wójt.-Ławn.",
    262: "Rezygnacja / Sprzedaż",
    263: "Obdukcja / Kryminalne",
    264: "Zeznania / Kryminalne",
    265: "Zeznania Świadków",
    266: "Protokół Wójt.-Ławn.",
    267: "Protokół Wójt.-Ławn.",
    268: "Dekret / Wyderkaf",
    269: "Dekret / Wyderkaf",
    270: "Dekret / Kryminalne",
    271: "Protestacja / Sądowe",
    272: "Zeznania Świadków",
    273: "Dekret Sądowy",
    274: "Zeznania Świadków",
    275: "Zeznania Świadków"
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

with open("main_data_j21_part11.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part11.json: {len(main_data)} skanow.")
