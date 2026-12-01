# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part5.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 125, f"Oczekiwano 125 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (126, "fol. 61v (53v / 61v)", "1673",
     "Trzecia skarga T. Paichowica przeciw J. Grudzieńkowi (kradzież skóry kozłowej, 4 złp i włóczęga nocna z Balajem)",
     "Pańkowa (wdowa), Tomasz Paichowic (kuśnierz), Jan Grudzieńek, Balaj, Błażejowa Kołodziejczykowa",
     "4 złp",
     "Dokończenie skargi wdowy Pańkowej oraz trzecia skarga kuśnierza Tomasza Paichowica przeciw Janowi Grudzieńkowi o kradzież z komory nowej skóry kozłowej, 4 złp ze skrzynki, prześcieradła i chust, a także o nocne włóczęgi z Balajem w dzień św. Moniki; odpowiedź obwinionego na skargi.",
     """[fol. 61v]
[...] gdyż nikomu innemu nie daie winy teraz tylko temuż Janowi Grudzieńkowi żądając z niego sprawiedliwości.
Trzecia skarga przełożona T. Paichowica przeciwko temuż Janowi Grudzieńkowi, daiąc mu winę o pobudzenie w komorze tegoż: skóry kozłowej nowej, pieniążków w skrzynce zł 4, prześcieradła, chust, nożyc, co na rzemieślnicze sposoby miał, i w niedzielę turbował się w komorze, gdzie Jan Grudzieńek często tam przychodził z Balajem, nieprzystojnie po nocach włócząc się z Balajem [...]
Obwiniony Jan Grudzieńek przyzwany z więzienia odpowiedział na zarzuty i na skargę Błażejowej wdowy."""),

    (127, "fol. 62r (54 / 62)", "1673",
     "Kontumacja A. Pieniążka z pozwu Żyda Izraela; Żyd D. Musza vs A. Miecznikowa (12 złp); kontrakt sprzedaży domu i roli w Budzyniu przez J. i A. Pyszczyków S. Mazurowi",
     "Izrael (Żyd), Andrzej Pieniążek, Dawid Musza (Żyd), Agnieszka Miecznikowa, Grzegorz Miecznik, Jerzy Pyszczyk [Pyszczik?], Anna Pyszczykowa [Ławryszowna?], Stanisław Mazur (z Budzynia)",
     "12 złp",
     "Kontumacja Andrzeja Pieniążka z pozwu Żyda Izraela; dylacja na dwie niedziele w sporze Żyda Dawida Muszy przeciw Agnieszce żonie Grzegorza Miecznika o 12 złp długu (zastaw sukni); początek kontraktu sprzedaży domu z rolą we wsi Budzyń przez Jerzego Pyszczyka [Pyszczika?] i żonę Annę Stanisławowi Mazurowi.",
     """[fol. 62r]
Inter Izral [Izrael] Iudaeum actorem et Andream Pieniążek Citatum in Contumaciam.
Izrael Żyd przeciw Andrzejowi Pieniążkowi o porękę/dług; pozwany nie stanął na terminie i został skazany zaocznie.

Inter Musza Dawid Iudaeum actorem et Agnetem Gregori Miecznik Consortem...
Pozwana Agnieszka Miecznikowa zasłania się ubóstwem i niedostatkiem w zapłaceniu długu zł 12; sąd pozwala dylacji na dwie niedziele na zapłatę (zastaw sukni).

Laboriosus Georgius Pyszczyk [Pyszczik?] et Anna Lawrowiczowna [Ławryszowna?] coniuges vendunt Domum cum Agro in Villa Budzyń Laborioso Stanislao Mazur incolae ibidem in Budzyń.
Przed Urzędem Wójtowskim i Ławniczym Kraśnickim Jerzy Pyszczyk z małżonką Anną ze wsi Budzyń zeznali sprzedaż domu z rolą."""),

    (128, "fol. 62v (54v / 62v)", "1673",
     "Dokończenie kontraktu sprzedaży domu i ćwierci roli w Budzyniu (15 złp) przez J. i A. Pyszczyków S. Mazurowi",
     "Jerzy Pyszczyk [Pyszczik?], Anna Pyszczykowa, Stanisław Mazur (z Budzynia)",
     "15 złp",
     "Dokończenie kontraktu sprzedaży domu z ćwiercią roli we wsi Budzyń za 15 złotych polskich na rzecz Stanisława Mazura, z zastrzeżeniem opłacania podatków i pełnienia powinności pańskich oraz wieczystym wpisem do akt.",
     """[fol. 62v]
[...] na drodze Kościuszyńskiej [Krosczyńskiej?] we wsi Budzyniu ćwierci roli z chałupą sprzedają pracowitemu Stanisławowi Mazurowi i sukcesorom jego za sumę złotych polskich piętnaście (15 złp), z których pieniędzy kwitują, zastrzegając wszelkie powinności i podatki pańskie. Co iest do akt zapisano.
Actum F[e]ria 2da [...]"""),

    (129, "fol. 63r (55 / 63)", "1670–1673",
     "Śledztwo w Stróży w sprawie śmierci dziecka po odprawieniu mamki (ospa i bolączka): zeznania F. Adama, W. Kępki, W. Kostki, T. Wolaka, A. Jajczyka i Z. Rybielowej",
     "Filip Adam (ławnik ze Stróży), Pawełkowa (mamka), Wojciech Kępka (ławnik ze Stróży), Wojciech Kostka, Tomasz Wolak (ze Stróży), Andrzej Jajczyk, Szymon Jajczyk, Zofia Rybielowa [Rybel?], Jan Rybiel",
     "-",
     "Wpięta karta z zeznaniami sześciu świadków ze Stróży (ławnicy Filip Adam i Wojciech Kępka, Wojciech Kostka, Tomasz Wolak, Andrzej Jajczyk i Zofia żona Jana Rybiela) potwierdzających, że dziecko po odprawieniu mamki Pawełkowej żyło cały rok w dobrym wychowaniu u babki, a zmarło z powodu srogiej ospy i bolączki (krost).",
     """[fol. 63r]
Hon[estus] Philippus Adam de Stroża colonus et scabinus... zeznał o Pawełkowej Mamce która dziecko trzymała, a po odprawieniu mamki dziecko było żywe rok, aż potem nastąpiły ospica i bolączka sroga, od których umarło to dziecko.
Hon[estus] Albertus Kępka scabinus Strozen[sis]... potwierdza, że dziecko po odprawieniu mamki było żywe rok zupełny i miało piękne wychowanie, aż choroba przyszła ospica i bolączka.
Hon[estus] Albertus Kostka... zeznał, że dziecko było w wielkim kochaniu u babki po śmierci matki jego, a po odprawieniu mamki żyło, aż przyszła ospica i bolączka.
Thomas Wolak de Stroża: potwierdził, że rok żywe było, aż w ospicach umarło.
Andr[eas] Jajczyk fr[ater] patruelis eiusq[ue] Simonis: potwierdził śmierć w ospicach.
Hon[esta] Zophia [uxor?] Ioan[nis] Rybiel [Rybel?]: zeznała, że dobrze doglądała dziecięcia we dnie i w nocy, aż w krostach umarło."""),

    (130, "fol. 63v (55v / 63v)", "1670–1673",
     "Zeznanie A. Jajczykowej o śmierci dziecka; sesje po św. Dorocie: S. Jurek vs A. Łayma; W. Pyzik o podział łanów; M. Szyszka dla Sz. Łyżczki; E. Olechka vs M. Klimasek (14 złp)",
     "Agnieszka Jajczykowa, Andrzej Jajczyk, Stanisław Jurek, Adam Łayma [Layma?], Walenty Pyzik [Ryzik?], Maciej Szyszka [Szypska?], Szymon Łyżczka [Łyżwa?], Elżbieta Olechka, Ambroży Olechka, Marcin Klimasek",
     "14 złp, 12 złp, 2 złp",
     "Zeznanie Agnieszki Jajczykowej o chorobie dziecka (krosty); sesja w nazajutrz po św. Dorocie: sprawy Stanisława Jurka z Adamem Łaymą oraz Walentego Pyzika z braćmi o podział ról; sesja w czwartek po św. Dorocie: zeznanie Macieja Szyszki o kupnie dwóch sań przez Szymona Łyżczkę oraz wyrok dla Elżbiety żony Ambrożego Olechki przeciw Marcinowi Klimaskowi o 14 florenów (12 fl. do zapłaty w 3 dni).",
     """[fol. 63v]
Hon[esta] Agnes Andr[eae] Jajczyk consors... potwierdza zeznania o chorobie (srogie krosty).
Actum Crasnicii feria quarta in Crastino festi S. Dorotheae.
Off[iciu]m p[rae]sens Advocatiale decernit w sprawie Stanisława Jurka z Adamem Łaymą [Layma?] po wyzdrowieniu.
Off[iciu]m p[rae]sens eam et actionem inter Valentinum Pyzik [Ryzik?] et fratres uxores o podział ról.

Actum Crasnicii feria Quinta post festum S. Dorotheae.
Laboriosus Mathias Szyszka [Szypska?] ad instantiam Hon[esti] Simonis Łyżczka [Łyżwa?] zeznał, że Szymon Łyżczka kupił dwoje sań z grabiny i brzozy.
Inter Elizabetem Olechka Ambrozii consortem actricem et Martinum Klimasek cittatum: wyrok o florenów 14 (12 fl. do zapłaty w 3 dni, o 2 fl. rachunek)."""),

    (131, "fol. 64r (56 / 64)", "1670–1673",
     "Zeznania J. Oleżaka i W. Łyżka dla J. Budki (25 grzywien za głowę); sesja po św. Dorocie: Piotrowski vs Kosela; wyrok W. Pyzik vs M. Klimasek (wieża Baba i 5 złp)",
     "Jan Oleżak [Olejnik?], Jan Budka, Jurzyk, Wojciech Łyżek, Jordysz [Jordyński?], Piotrowski, Kosela, Walenty Pyzik, Maciej Klimasek [Główka?]",
     "25 grzywien, 5 złp",
     "Zeznania Jana Oleżaka i Wojciecha Łyżka na rzecz Jana Budki (o zapłaceniu 25 grzywien za głowę zabitego przez Pana Jordysza); sesja z piątku po św. Dorocie: uwolnienie w sprawie Piotrowskiego vs Kosela oraz wyrok w procesie Walentego Pyzika przeciw Maciejowi Klimaskowi o zniesławienie (1 tydzień wieży Baba, 5 złp kary i przeprosiny przed dwoma rajcami).",
     """[fol. 64r]
Feria Quarta post Agnetis.
Hon[estus] Ioan[nes] Oleżak [Olejnik?] ad instam Ioannis Budka zeznał o Jurzyku i zabiciu porady.
Albertus Łyżek ad instam eiusd[em] Budka zeznał, że Pan Jordysz [Jordyński?] płacił głowę nieboszczyka porady i odebrał od niego grzywien 25.

Actum feria sexta post Dorotheae.
Int[er] Piotrowski et Kosela: uwolnienie z zastrzeżeniem kosztów i przeprosin.
Inter Valentinum Pyzik [Zdebik?] Actorem et Mathiam Klimasek [Główka?]... ratione diffamationis: pozwany przyznał się przed ośmioma mężami do rachunku; sąd skazał go na 1 tydzień wieży Baba, 5 złp kary i przeprosiny przed dwoma rajcami (Appellatio dopuszczona)."""),

    (132, "fol. 64v (56v / 64v)", "1670–1673",
     "Dylacja S. Onysza vs M. Sandomirski; S. Jajczyk; sesja przed Palmową Niedzielą: zeznania W. Maciuszkiewicza i J. Rusaka o śmierci żony Jajczykowej",
     "Stanisław Onysz [Onysa?], Maciej Sandomirski, Sebastian Jajczyk, Wojciech Maciuszkiewicz (kuśnierz), Andrzej Grzymkowski, Jan Rusak, Jajczykowa",
     "-",
     "Dokończenie dekretu z poprzedniej karty; dylacja Stanisława Onysza przeciw Maciejowi Sandomirskiemu na świadków; sprawa Sebastiana Jajczyka; sesja z soboty przed Palmową Niedzielą: zeznania sędziwego kuśnierza Wojciecha Maciuszkiewicza oraz Jana Rusaka (na instancję Andrzeja Grzymkowskiego) o chorobie położnej i śmierci żony Jajczykowej.",
     """[fol. 64v]
[...] tamen ne praesumant ad Cistam aperire...
Datur dillatio Hon[esto] Stan[islao] Onysz [Onysa?] con[tra] Mathiam Sandomirski ad producendos testes.
In termino hodierno ex dillatione Hon[estus] Sebastianus Jagdz [Jajczyk?]...

Actum Sabbato ante Palmarum [Calendum?].
Hon[estus] Albertus Maciuszkiewicz senis et pellio Crasnicen[sis] ad instam F. Andr[eae] Grzymkowski zeznał o chorobie żony Jajczykowej, której mąż nie przyszedł aż po śmierci.
Hon[estus] Ioan[nes] Rusak similiter attestatus est, że gdy zachorowała żona Jajczykowa na połóg, mąż nie przyszedł aż do śmierci."""),

    (133, "fol. 64v bis (dublet mikrofilmu skanu #132)", "1670–1673",
     "Dublet mikrofilmu karty fol. 64v (identyczna treść jak skan #132)",
     "Stanisław Onysz [Onysa?], Maciej Sandomirski, Sebastian Jajczyk, Wojciech Maciuszkiewicz, Andrzej Grzymkowski, Jan Rusak",
     "-",
     "Powtórna klatka mikrofilmu (dublet) strony fol. 64v — treść identyczna ze skanem #132.",
     """[fol. 64v bis — Dublet mikrofilmu skanu #132]
Klatka powtórnie sfotografowana przez operatora mikrofilmu (identyczna karta jak skan #132: S. Onysz vs M. Sandomirski, W. Maciuszkiewicz i J. Rusak o śmierci żony Jajczykowej)."""),

    (134, "fol. 65r (57 / 65)", "1670–1673",
     "Wielki dekret działowy i o zniesławienie między szwagrami W. Pyzikiem a M. Kępką (podział gruntu po żonie Kępionce, 3 złp 15 gr czynszu)",
     "Walenty Pyzik, Maciej Kępka, Kępionka (żona W. Pyzika)",
     "3 złp 15 gr",
     "Dokończenie obszernego wyroku z remisy w sporze między Walentym Pyzikiem a jego szwagrem Maciejem Kępką o podział gruntu spadkowego po Kępionce (żonie Pyzika) i jej braciach, z obowiązkiem opłacania po połowie czynszu kościelnego (po 3 fl 15 gr) i podatków, oraz nakazem wzajemnego przeproszenia za obelgi.",
     """[fol. 65r]
[...] aby Aktor Pyzik tej części, która na żonę jego Kępionkę z rodzaju jej spada... czyli połowicę gruntu tego na którym się własnym kosztem zbudował, spokojnie zażywał, z której połowicy powinien płacić interesu kościelnego to jest złotych 3 gr 15, i wszelkie podatki. Drugiej zaś połowicy ma pozwany Maciej Kępka zażywać z równym obowiązkiem płacenia 3 fl 15 gr. Sąd nakazuje stronom wieczną zgodę i zaprzestanie obelg."""),

    (135, "fol. 65v (57v / 65v)", "1670–1673",
     "Vadium 20 grzywien i gąsior w dekrecie W. Pyzik vs M. Kępka; S. Maziaczyk vs M. Skrzypek (podpalenie domu); W. Bartoszek vs J. Bigos (korzec żyta)",
     "Walenty Pyzik, Maciej Kępka, Sebastian Maziaczyk [Mazianowski?], Maciej Skrzypek, Wojciech Bartoszek, Jakub Bigos",
     "20 grzywien",
     "Dokończenie dekretu między Walentym Pyzikiem a Maciejem Kępką (vadium 20 grzywien na szpital i miasto oraz kara gąsiora i łańcucha w niedzielę za złamanie zgody); sesja po Laetare: dylacja w procesie Sebastiana Maziaczyka przeciw Maciejowi Skrzypkowi o zapalenie domu; sesja ze środy po Laetare: dylacja Wojciecha Bartoszka przeciw Jakubowi Bigosowi o korzec żyta.",
     """[fol. 65v]
[...] vadium takowe: jeżeliby Kępka ważył się więcej Pyzikowi zadawać lub w gruncie infestować, ma siedzieć w więzieniu dworskim w gąsiorze i w łańcuchu w niedzielę, i grzywien 20 oddać na szpital i miasto po połowie.
Actum Feria 2da post Dnicam Letare prox[ima].
Inter Actorem Sebastianum Maziaczyk [Mazianowski?] et Mathiam Skrzypek Citatum: dylacja względem zapalenia domu na inkwizycję.
Actum F[e]ria 4ta post Dnicam Laetare prox[ima].
Inter Albertum Bartoszek actorem et Iacobum Bigos Citt[atum]: o korzec żyta, dylacja."""),

    (136, "fol. 66r (58 / 66)", "1670–1673",
     "Zeznanie W. Dudka dla W. Karbka o zabieraniu drzewa ze stodoły Szafankowskiej; spór W. Karbka z P. Sukiennikiem o zniszczenie stodoły i płotów",
     "Walenty Karbek, Wawrzyniec Dudek [Dudeł?], Paweł Sukiennik, Mazurek (komornik), Szafankowic",
     "-",
     "Zeznanie przedmieszczanina kraśnickiego Wawrzyńca Dudka na rzecz Walentego Karbka, że widział jak komornik Mazurek nosił drzewo ze stodoły Szafankowskiej i płoty do domu Pawła Sukiennika (choć Sukiennik zakazywał); skarga W. Karbka przeciw Pawłowi Sukiennikowi o spustoszenie stodoły i spalenie płotów (dylacja na świadków).",
     """[fol. 66r]
Testimonium ex p[ar]te Valentini Karbek.
Hon[estus] Laurentius Dudek [Dudeł?] anteoppid[anus] Crasn[icensis] zeznał, że bywając nad Stróżą widział jak do domu Pawła Sukiennika brano drzewo ze stodoły Szafankowskiej i płoty, a nosił to drzewo Mazurek, choć Paweł Sukiennik zakazał brać płoty.
Inter Valentinum Karbek act[orem] et Paulum Sukiennik Citt[atum]. Skarga o spustoszenie stodoły i spalenie drzewa i płotów; pozwany zaprzeczył i oskarżył o kalumnię; dylacja na świadków."""),

    (137, "fol. 66v (58v / 66v)", "1670–1673",
     "Zeznania J. Tomaszewskiego, G. Grabarza i J. Pałubowej dla M. Skrzypka o pożarze jego chałupy (ogień nad drzwiami siennymi z zewnątrz)",
     "Maciej Skrzypek, Jakub Tomaszewski [Zomarowski?] (czeladnik kołodziejski), Grzegorz Grabarz (komornik), Jadwiga Pałubowa [Pałudowa?] (wdowa)",
     "-",
     "Trzy zaprzysiężone zeznania świadków na rzecz Macieja Skrzypka (czeladnika kołodziejskiego Jakuba Tomaszewskiego oraz komorników Grzegorza Grabarza i wdowy Jadwigi Pałubowej), potwierdzające, że w wieczór pożaru chałupy nie pieczono chleba ani nie palono w nocy, a ogień ukazał się nad drzwiami siennymi od strony dworu.",
     """[fol. 66v]
Testimonium ex p[ar]te Mathiae Skrzypek.
1mus Jakub Tomaszewski [Zomarowski?] czeladnik rzemiosła kołodziejskiego zeznał, że wieczorem gdy zgorzała chałupa Skrzypka, nie widział nigdzie ognia ani chleba nie piekli.
2dus Testis Grzegorz Grabarz komornik Matyasza Skrzypka zeznał, że chleba nie piekli ani palili na nocy, a ogień nad drzwiami siennymi ze dworu zapalił się.
3tius Testis Jadwiga Pałubowa [Pałudowa?] wdowa komornica Skrzypka potwierdziła, że ogień ukazał się nad drzwiami siennymi z zewnątrz."""),

    (138, "fol. 67r (59 / 67)", "1670–1673",
     "Ks. A. Pomoracki vs T. Jajczyk; T. Starybracik vs S. Magierowski o krowę zaginioną podczas trwogi tatarskiej; protestacja Żyda Lejzora Łazarzowica przeciw furmanom z Goraja",
     "Augustyn Pomoracki [Somoracki?] (kanonik regularny), Tomasz Jajczyk, Tomasz Starybracik, Stanisław Magierowski, Marcin Starybracik, Bartłomiej Wilczek, Szymon Szczygieł, Lejzor Łazarzowic (Żyd lubelski), Iwan Danielko (z Goraja), Tomasz Janko (z Goraja)",
     "10 złp",
     "Wyrok dla ks. Augustyna Pomorackiego kanonika regularnego przeciw Tomaszowi Jajczykowi; sesja po niedzieli Oculi: zeznanie Marcina Starybracika na rzecz brata Tomasza Starybracika o krowie zaginionej podczas trwogi od Tatarów u Stanisława Magierowskiego; kontumacja Bartłomieja Wilczka; protestacja Żyda lubelskiego Lejzora Łazarzowica przeciw furmanom z Goraja (Iwanowi Danielko i Tomaszowi Janko).",
     """[fol. 67r]
Inter Reverendum Fratrem Augustinum Pomoracki [Somoracki?] Canonic[um] Regularem Actorem et Thomam Jajczyk Cittatum: nakaz zapłaty długu pod winą więzienia.
Inter Thomam Starybracik Actorem et Stanislaum Magierowski Citatum: dylacja na świadków.
Actum F[e]ria 4ta post D[omi]nicam Oculi Proxima.
Testimonium ex p[ar]te Hon[esti] Starybracik: Marcin Starybracik zeznał dla brata swego Tomasza, że podczas trwogi od Tatarów blisko przeszłej wygnali bydło i zginęła krowa u Magierowskiego.
Bartholomaeus Wilczek Contumax ex p[ar]te Consortis Simonis Szczygieł.
Protestatio Perfidi Leyzer Iudaei Łazarzowic contra Iwan Danielko et Thomam Janko Vectores suos Cives Goraicenses."""),

    (139, "fol. 68r (60 / 68)", "1670–1673",
     "Sesja przed Laetare: M. Kępka vs M. Dubielowic i Sz. Wiązkowic (20 złp); Żyd Moszko vs W. Zając; T. Starybracik vs S. Magierowski o krowę podczas trwogi",
     "Maciej Kępka, Michał Dubielowic (ławnik), Szymon Wiązkowic, Moszko (Żyd), Wawrzyniec Zając, Tomasz Starybracik, Stanisław Magierowski",
     "20 złp",
     "Sesja z piątku przed niedzielą Laetare: wyrok w sprawie długu 20 złp Macieja Kępki (po wyjaśnieniu Michała Dubielowica nakazano spłatę Szymonowi Wiązkowicowi); dylacja Żyda Moszka z Wawrzyńcem Zającem; wyrok nakazujący przysięgę oczyszczającą Stanisławowi Magierowskiemu i jego żonie w procesie Tomasza Starybracika o krowę zaginioną podczas trwogi.",
     """[fol. 68r]
Actum F[e]ria 6ta ante D[omi]nicam Laetare prox[im]a.
Inter Mathiam Kępka actor[em] et Fam[atum] Michael[em] Dubielowic tum et Simonem Wiązkowic Citat[os]: spór o dług złotych dwadzieścia (20 złp); sąd nakazał Szymonowi Wiązkowicowi zapłacić 20 złp aktorowi za dwie niedziele.
Inter Moszko Iudaeum actor[em] et Laurentium Zając Citatum: dylacja na pokazanie dekretu.
Inter Thomam Starybracik actorem et Stanislaum Magierowski Citatum: w sprawie o krowę pod czas trwogi zbłąkaną a przez żonę pozwanego do chlewa wagnaną, sąd nakazał pozwanemu i jego żonie przysięgę oczyszczającą."""),

    (140, "fol. 68v (60v / 68v)", "1670–1673",
     "Uwolnienie S. Magierowskiego; wyrok z remisy komisarzy w sprawie A. Pyzik vs M. Kępka o grunt po żonie Kępionce (podatki i 7 złp czynszu)",
     "Stanisław Magierowski, Tomasz Starybracik, Adam Pyzik, Maciej Kępka, Kępionka (żona A. Pyzika), Bukowski",
     "7 złp",
     "Dokończenie dekretu uwalniającego Stanisława Magierowskiego w sporze z Tomaszem Starybracikiem; początek obszernego wyroku z remisy komisarzy (wzmiankowany P. Bukowski) w długoletnim sporze przedmieszczanina Adama Pyzika z Maciejem Kępką o grunt po żonie Kępionce, na którym Pyzik się zbudował i opłacał podatki pańskie, miejskie i 7 złp czynszu kościelnego.",
     """[fol. 68v]
[...] liber pronunciatur ab impetitione Actoris.
Inter Adamum Pyzik actor[em] et Mathiam Kępka Citatum.
W sprawie z remisy Ichmościów PP. Commissarzow między Adamem Pyzikiem przedmieszczaninem kraśnickim a Maciejem Kępką (z rozkazania P. Bukowskiego) o grunt po żonie Aktora Kępionce i jej dwóch braciach: Sąd potwierdza, że Adam Pyzik własnym kosztem się zbudował i z całego gruntu płacił podatki pańskie, miejskie i kościelne po zł 7 rocznie."""),

    (141, "fol. 69r (61 / 69)", "1670–1673",
     "S. Maziaczyk vs M. Skrzypek (spalenie domu); urzędowa wizja zniszczonej stodoły W. Szafankowica i płotów na wniosek W. Karbka",
     "Sebastian Maziaczyk [Mazianowski?], Maciej Skrzypek, Walenty Karbek, Jan Janaszkowic (wójt), Michał Dubielowic (ławnik), Sebastian Balusik (ławnik), Wojciech Szafankowic",
     "-",
     "Rozprawa Sebastiana Maziaczyka przeciw Maciejowi Skrzypkowi o spalenie domu (obrona pozwanego, że ogień powstał nad drzwiami siennymi z zewnątrz, deliberacja sądu); urzędowa wizja lokalna ławników Michała Dubielowica i Sebastiana Balusika z ramienia wójta Jana Janaszkowica w arendowanym przez Walentego Karbka folwarku Wojciecha Szafankowica, stwierdzająca zrujnowaną stodołę i rozebrane płoty.",
     """[fol. 69r]
Inter Sebastianum Maziaczyk [Mazianowski?] actorem et Mathiam Skrzypek Citatum.
Skarżył się aktor na pozwanego, iż w jego domu ogień się zapalił, z którego i dom jego ze wszystkim zgorzał; pozwany bronił się świadkami, że ogień ukazał się z zewnątrz nad drzwiami siennymi. Sąd deliberat ad triduum.

Visio Officiosa Stodoły Szafankowskiey y spustoszenia oney y płotow.
Na instancję Walentego Karbka z ramienia wójta Jana Janaszkowica ławnicy Michał Dubielowic i Sebastian Balusik zjechali na folwark Wojciecha Szafankowica (który Karbek arendą trzymał) i widzieli stodołę zrujnowaną, ściany i dyle rozebrane, żerdzie i płoty zabrane."""),

    (142, "fol. 69v (61v / 69v)", "1670–1673",
     "Dokończenie wizji folwarku Szafankowskiego (P. Sukiennik); sesja przed Niedzielą Palmową: dylacje S. Maziaczyk vs M. Skrzypek oraz W. Karbek vs P. Sukiennik",
     "Walenty Karbek, Paweł Sukiennik, Sebastian Maziaczyk, Maciej Skrzypek, Mazurek",
     "-",
     "Dokończenie wizji folwarku Szafankowskiego z oskarżeniem Pawła Sukiennika o spalenie drzewa i płotów; sesja z piątku przed Niedzielą Palmową (Passioni): dylacja w sprawie pożaru między Sebastianem Maziaczykiem a Maciejem Skrzypkiem oraz dylacja Walentego Karbka przeciw Pawłowi Sukiennikowi (o komornika Mazurka).",
     """[fol. 69v]
[...] Paweł Sukiennik oświadczył się sąsiadami, że to drzewo i płoty zabierał komornik Mazurek, a Karbek ofiarował się z nim prawnie czynić.
Actum F[e]ria 6ta ante D[omi]nicam Passionis prox[im]a.
Inter Sebastianum Maziaczyk actorem et Mathiam Skrzypek citatum: w sprawie o zapał ognia dylacja do poniedziałku na obronę.
Inter Valentinum Karbek actor[em] et Paulum Sukiennik Citatum: w sprawie o spalenie stodoły i o Mazurka komornika dylacja do poniedziałku."""),

    (143, "fol. 70r (62 / 70)", "1670–1673",
     "M. Biernacki vs M. Ryszkowski (17 złp za żyto); Sz. Kosiński vs Ryczywołek o słomę i żyto oraz zeznanie M. Biernackiego",
     "Walenty Karbek, Paweł Sukiennik, Mazurek, Maciej Biernacki, Marcin Ryszkowski [Rybiński?], Szymon Kosiński, Ryczywołek, Smorczewski [Smorzewski?]",
     "17 złp",
     "Dokończenie dylacji W. Karbka; wyrok dla Macieja Biernackiego przeciw Marcinowi Ryszkowskiemu o 17 złp za żyto i dług za płótno; sprawa Szymona Kosińskiego przeciw Ryczywołkowi o kradzież słomy, żyta w snopach, tarcic i płotów (z zaprzysiężonym zeznaniem Macieja Biernackiego o rewizji z P. Smorczewskim).",
     """[fol. 70r]
[...] na ten termin ma aktor tego Mazurka stawić.
Inter Mathiam Biernacki actor[em] et Martinum Ryszkowski [Rybiński?] Citatum: wyrok nakazujący oddać aktorowi złotych 17 za żyto i dług za płótno w trzecim dniu.
Inter Simonem Kosiński actor[em] et Ryczywołek inculpatum: spór o zabrane słomy, żyto w snopach, tarcice i płoty; dylacja na dowód świadkami.
Testimonium ex p[ar]te Simonis Kosiński: Hon[estus] Mathias Biernacki zeznał, że Szymon Kosiński przyszedł do niego z P. Smorczewskim [Smorzewskim?], pytając o słomę i 3 snopy żyta u komornika Ryczywołka."""),

    (144, "fol. 70v (62v / 70v)", "1670–1673",
     "Wigilia Zwiastowania NMP: Żyd Moszko Koplik vs W. Zając; wyrok zaoczny Bractwa Różańcowego vs T. Jajczyk (30 złp); limitacja sądów na Wielkanoc",
     "Moszko Koplik (Żyd), Wawrzyniec Zając, Tomasz Jajczyk, Prowizorowie Bractwa Różańcowego",
     "30 złp",
     "Sesja w wigilię Zwiastowania NMP: odroczenie procesu Żyda Moszka Koplika przeciw Wawrzyńcowi Zającowi na czas po niedzieli Przewodniej; wyrok zaoczny skazujący Tomasza Jajczyka na spłatę 30 złp długu Bractwu Różańcowemu z egzekucją na dobrach ruchomych i nieruchomych; limitacja wszystkich sądów z powodu Świąt Wielkanocnych do poniedziałku po niedzieli in Albis.",
     """[fol. 70v]
Actum F[e]ria 6ta in Vigilia Festi Annunciationis Beatissimae Virginis Mariae.
Inter Perfidum Moszko Koplik actor[em] et Laurentium Zając Citatum: odłożenie sprawy o dług na po niedzieli Przewodniej.
Contumax Thomas Jajczyk ex p[ar]te Procuratorum Smi Rosarii: po tylu dylacjach dekretu na zapłacenie długu zł 30 Bractwu Różańca Świętego skazany zaocznie na realną zapłatę 30 złp z kosztami i egzekucją z dóbr ruchomych i nieruchomych.
Limitantur causae omnes ob imminentia Solennia Festa Paschatis usq[ue] ad Feriam 2dam post Dnicam in Albis prox[im]am."""),

    (145, "fol. 71r (63 / 71)", "1670–1673",
     "Sesja po Wszystkich Świętych: Sz. Wdowiarek vs B. Sadzik (20 złp); Konwent Kraśnicki vs J. Lisek o kradzież włoka rybackiego z synem Balajowym i Tokarczykiem",
     "Szymon Wdowiarek, Bartłomiej Sadzik, Jakub Lisek, Balaj, Tokarczyk, Proboszcz konwentu kraśnickiego",
     "20 złp",
     "Sesja z poniedziałku po Wszystkich Świętych: sprawa Szymona Wdowiarka przeciw Bartłomiejowi Sadzikowi o 20 złp za konia i skórę; proces konwentu kraśnickiego przeciw Jakubowi Liskowi o zabranie włoka klasztornego (sieci rybackiej), w którym pozwany przyznał, że z synem Balajowym łowił nim ryby na stawiskach, a następnie używał go z Tokarczykiem w Budzyniu.",
     """[fol. 71r]
Actum F[e]ria 2da post Festum SS. Omnium prox[im]a.
Inter Simonem Wdowiarek actor[em] et Bartholomaeum Sadzik Citatum: spór o dług złotych dwadzieścia (20 złp) za konia i skórę.
Inter Conventum Crasnicen[sem] actorem et Iacobum Lisek Citatum: skarżył się plenipotent konwentu kraśnickiego o zaginiony włók klasztorny z komory. Pozwany przyznał, że z synem Balajowym wzięli włók duży, łowili ryby na stawiskach, a potem z Tokarczykiem w Budzyniu, i część oddał, lecz JM X. Proboszcz upomina się o całość."""),

    (146, "fol. 71v (63v / 71v)", "1670–1673",
     "Nakaz zwrotu włoka konwentowi przez J. Liska; Częstkowicowa vs J. Szymura; T. Starybracik vs młynarz B. Wdowiarek; Sz. Wdowiarek vs W. Szczygieł",
     "Jakub Lisek, Częstkowicowa, Jan Szymura [Szynusza?], Tomasz Starybracik, Bartłomiej Wdowiarek (młynarz), Szymon Wdowiarek, Wawrzyniec Szczygieł",
     "-",
     "Wyrok nakazujący Jakubowi Liskowi zwrot całego włoka konwentowi lub przeproszenie proboszcza; dylacja Częstkowicowej z Janem Szymurą o wyznaczenie opiekuna; sesja ze środy po Wszystkich Świętych: dylacje w sprawach Tomasza Starybracika przeciw młynarzowi Bartłomiejowi Wdowiarkowi (o pobicie żony), Szymona Wdowiarka przeciw Wawrzyńcowi Szczygłowi oraz Częstkowicowej przeciw Janowi Szymurze.",
     """[fol. 71v]
[...] Sąd niniejszy nakazał, aby pozwany ten włók wcale oddał albo przeprosił JM X. Proboszcza.
Inter Częstkowicową actricem et Ioannem Szymura [Szynusza?] Citatum: dylacja o wyznaczenie opiekuna.
Actum F[e]ria 4ta post Festum SS. Omnium prox[im]a.
Inter Thomam Starybracik Actorem et Bartholomaeum Wdowiarek Molitorem Citatum: dylacja na świadków o pobicie żony.
Inter Simonem Wdowiarek actorem et Laurentium Szczygieł: dylacja na świadków.
Item Częstkowicowa actrix et Ioannes Szymura Citatus: odłożono do piątku."""),

    (147, "fol. 72r (64 / 72)", "1670–1673",
     "Zeznanie S. Mazianowicza o gwałcie w domu Zariczki żydowskiej (Skolnik i Szkolik); dylacje Ryczywołka, Paichowica i kontumacja młynarza mojżeskiego",
     "Maciej Skrzypek, Sebastian Mazianowicz [Maziarzczyk?], Zariczka (Żydówka), Skolnik (Żyd), Ryczywołek, Paichowic, Marcin Szwed, Wilczkowa",
     "-",
     "Zeznanie Sebastiana Mazianowicza o awanturze w domu żydowskim Zariczki (krzyki, zamknięte drzwi sieni, przybycie Żydów ze Skolnikiem i Szkolikiem); odroczenie spraw Ryczywołka z Maciejem Skrzypkiem oraz Paichowica z Marcinem Szwedem; kontumacja młynarza mojżeskiego z instancji Wilczkowej.",
     """[fol. 72r]
Testimonium ex p[ar]te Mathiae Skrzypek.
Hon[estus] Sebastianus Mazianowicz [Maziarzczyk?] zeznał pod przysięgą, że w środę około południa idąc po wodę usłyszał gwałt i krzyki w domu Zariczki żydowskiej, gdzie drzwi były zamknięte, a przybiegli Żydzi z Skolnikiem i Szkolikiem.
Inter Ryczywołek actorem et Mathiam Skrzypek Citatum: odłożono do piątku.
Inter Paichowic actorem et Martinum Szwed Citatum: odłożono do piątku.
Młynarz Moyżeski ter adcitatus ex instantia Wilczkowej actoris Contumax."""),

    (148, "fol. 72v (64v / 72v)", "1670–1673",
     "Sesja przed Wszystkich Świętych: panna M. Częstkowiczówna vs J. Szymura o dom ojcowski po M. Częstkowicu; T. Paichowic vs A. Szymański (ugoda pod vadium 15 grzywien)",
     "Marianna Częstkowiczówna, Jan Szymura [Grzymuła?], Mateusz Częstkowic (zm.), Tomasz Paichowic, Aleksander Szymański [?]",
     "15 grzywien",
     "Sesja z piątku przed Wszystkich Świętych: spór majątkowy panny Marianny Częstkowiczówny przeciw Janowi Szymurze o dom po zmarłym ojcu Mateuszu Częstkowicu (wyznaczenie opiekuna dla panny); ugoda sądowa między Tomaszem Paichowicem a Aleksandrem Szymańskim w sprawie o pobicie i zniewagi pod vadium 15 grzywien na szpital i sąd.",
     """[fol. 72v]
Actum F[e]ria 6ta ante Festum SS. Omnium prox[im]a.
Inter Mariannam Częstkowiczównę Virginem Actricem et Ioannem Szymura [Grzymuła?] Citatum.
Panna Marianna Częstkowiczówna pozywa Jana Szymurę o dom kupiony po ojcu Mateuszu Częstkowicu; pozwany okazał kupno od starszego brata, sąd nakazał opiekuna dla panny.
Inter Thomam Paichowic actorem et Alexandrum Szymański [?] Citatum.
W sprawie o pobicie i zniewagi między stronami ugoda z obustronnymi przeprosinami pod vadium grzywien 15 na szpital i sąd."""),

    (149, "fol. 73r (65 / 73)", "1673",
     "Sesja po św. Trójcy 1673 r.: zeznanie Z. Kłopotowej dla W. Dudka oraz wyrok uwalniający W. Dudka z pozwu Z. Wolakowej (najście domu z furią)",
     "Zofia Kłopotowa, Jakub Kłopot, Wawrzyniec Dudek, Zofia Wolakowa",
     "-",
     "Sesja z poniedziałku po św. Trójcy 1673 r.: zeznanie Zofii żony Jakuba Kłopota na rzecz Wawrzyńca Dudka o kłótni w domu Dudka, gdzie Zofia Wolakowa wodziła się za głowę z Dudkową, a stary ojciec Dudek ją wyprosił; wyrok uwalniający Wawrzyńca Dudka od pozwu Zofii Wolakowej, która sama naszła jego dom z furią i wyzywała go od złodziejstwa.",
     """[fol. 73r]
Actum F[e]ria 2da post Festum SS. Trinitatis prox[im]a 1673.
Testimonium ex p[ar]te Laurentii Dudek.
Hon[esta] Zophia Iacobi Kłopot consors zeznała o bójce w domu Dudka, gdzie Wolakowa wodziła się za głowę z Dudkową, a stary ojciec Dudkowy wyszedł i odepchnął Wolakową.
Inter Zophiam Wolakową actricem et Laurentium Dudek Citatum.
Sąd uznał, że Wolakowa sama naszła dom Dudka z furią i wyzywała ich od złodziejstwa, przez co dała okazję do pobicia; uwolniono Dudka."""),

    (150, "fol. 73v (65v / 73v)", "1673",
     "Sesja w oktawę Bożego Ciała 1673 r.: Sz. Kosiński vs M. Biernacki; kontumacja Sz. Wiązkowica; obdukcja ran S. Pietraka pobitego obuchem przez B. Szafankowica",
     "Szymon Kosiński, Maciej Biernacki, Szymon Wiązkowic, Maciej Kępka, Sebastian Pietrak [Piotrak?], Michał Dubielowic (ławnik), Jan Szymura (ławnik), Ubald Janaszkowic (wójt), Baltazar Szafankowic, Paweł Madey (wójt z Budzynia i Piasków)",
     "-",
     "Sesja z poniedziałku po oktawie Bożego Ciała 1673 r.: dekret uwalniający Macieja Biernackiego po rozliczeniu z Szymonem Kosińskim i starostą; kontumacja Szymona Wiązkowica z instancji Macieja Kępki; obdukcja ran przedmieszczanina Sebastiana Pietraka (na prawej ręce, lewej łopatce i boku) dokonana przez ławników Michała Dubielowica i Jana Szymurę z ramienia wójta Ubalda Janaszkowica — pobitego obuchem (aż obuch pękł) przez Baltazara Szafankowica w obecności wójta gromadzkiego z Budzynia i Piasków Pawła Madeya.",
     """[fol. 73v]
Actum F[e]ria 2da post Dnicam infra Octavam Corporis Christi Dni 1673.
Inter Simonem Kosiński actorem et Mathiam Biernacki Citatum: dekret nakazujący wyjście z więzienia po rozliczeniu ze starostą i aktorem.
Simon Wiązkowic Contumax ex instantia Mathiae Kępka.

Obductio Hon[esti] Sebastiani Pietrak [Piotrak?].
Famati Dni Michael Dubielowic et Ioannes Szymura Scabini Iurati z ramienia wójta Ubalda Janaszkowica dokonali obdukcji ran przedmieszczanina Sebastiana Pietraka (rana na prawej ręce, pod lewą łopatką i na boku), zadanymi mu obuchem aż obuch pękł przez Baltazara Szafankowica podczas pasienia koni, w obecności Pawła Madeya wójta gromadzkiego z Budzynia i Piasków.""")
]

for nr, pag, rok, opis, osoby, kwoty, regest, trans in raw_scans:
    if any(x in opis.lower() for x in ["dekret", "wyrok", "proces", "bójk", "pobic", "podpal", "egzekuc", "obdukc", "kradzież", "skarga", "kontumac", "śledztwo", "gwałc"]):
        kat = "Sądownictwo i Sprawy Karne"
    elif any(x in opis.lower() for x in ["kontrakt", "sprzedaż", "dług", "złp", "podat", "czynsz"]):
        kat = "Gospodarka, Obrót i Podatki"
    else:
        kat = "Akta Miejskie i Rodzinne"

    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": kat,
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "regest": regest,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

assert len(main_data) == 150, f"Blad: oczekiwano 150 skanow, jest {len(main_data)}"

with open("main_data_j21_part6.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part6.json: {len(main_data)} skanow.")
