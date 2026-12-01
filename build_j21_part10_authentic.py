# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part9.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 225, f"Oczekiwano 225 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (226, "fol. 112r (104 / 112)", "1679",
     "Karta wklejona: Relatio Compromissi w sprawie Żyda Marka z Piotrem Kołodziejem o garce gorzałczane (32 złp) i poręczenie w domu Barbary",
     "Marek Chaja [?] (Żyd), Piotr Kołodziej [Kołodziejski?], Barbara (gospodyni), Serzy Saraciński [?]",
     "32 złp, 90 złp",
     "Karta mniejszego formatu wklejona w księgę: Relacja kompromisu ('Relatio Compromissi') złożona pod przysięgą przez arbitrów w sprawie między Żydem Markiem a Piotrem Kołodziejem (z udziałem gospodyni Barbary), dotycząca zwrotu garca gorzałczanego (oszacowanego na 32 złp) oraz rozliczenia 90 złp długu.",
     """[fol. 112r]
Relatio Compromissi.
Sławetni panowie arbitrzy examinowali każdą rzecz y wszyscy zgodnie zeznają słowa pod przysięgą na stronę wywiedzoną przymali. Gdyśmy byli na kompromissie przywiedli wezwani od Marka Żyda y Piotra Kołodzieja w domu Barbary zastaliśmy gdzie się ze stron obydwu do zgody przywieść y widząc sprawę gorzałczaną którą Marek Żyd przyniósł przed nas, reputowaną y spaloną, co wielki błąd Markowi aby starszej rzeczy zachować naprawić. Kołodziej zaś dał złotych 32 [35?], które dla Piotra długu został winien co mu był na służbę swoją dał, aby mu na sprawie Winiarstwa potrącił, na co Marek przystał, ale Kołodziej mając sobie za krzywdę zważywszy serce Serzy Saracińskiego był za każdy krok 90 złotych z domu złożyć, daną zająć spuścił, kosztował się na sąd, ale sobie znowu do sądu brać. My też jako arbitrzy rozsądziliśmy [...] nie pisali. A Marek Żyd zostawiwszy tale dany w domu Barbary odszedł."""),

    (227, "fol. 112v (104v / 112v)", "1679",
     "Dokończenie kompromisu Marka Żyda z Piotrem Kołodziejem: wycena garca gorzałczanego (22 złp) i obowiązek odkupienia u kotlarza",
     "Marek Chaja [?] (Żyd), Piotr Kołodziej [Kołodziejski?]",
     "22 złp",
     "Odwrotna strona wklejonej karty (fol. 112v): ciąg dalszy sentencji kompromisu — ponieważ pozwany Żyd Marek Chaja odebrał od Piotra Kołodzieja 22 złp, w których był garzec gorzałczany, sąd nakazuje, aby Marek Żyd garzec spalonego naczynia u kotlarza odkupił i zwrócił.",
     """[fol. 112v]
[...] stron y innych okoliczności jaśnie pokazało, że pozwany Marek Chaja [?] odebrawszy od Aktora Piotra Kołodzieja złotych dwadzieścia dwa (22 złp) w których był garzec gorzałczany, u niego się sprawił tegoż garca zaraz pozwany nie oddał y owszem po odebraniu pieniędzy dwie lecie tego garca daremno używał co się działo z wielką krzywdą Aktora, ten garzec który aby kompromisarzami prezentowany był spalony. Tedy aby pozwany Żyd Marek garzec jako Aktorowi był zachowany kazał odkupić y dosyć mu uczynić, a co tyle złotych przybyło zysku y prace swoje sobie pozwany a Aktorowi zostawił. D[ecretum] est Cont[entum?]."""),

    (228, "fol. 113r (105 / 113)", "1679",
     "Sesja po Niedzieli Przewodniej 1679 r.: wzajemne protestacje G. Sokołowskiego i P. Stankowskiego; contumacia W. Duzika (inst. ks. A. Pomorackiego); ks. A. Pomoracki vs P. Szubka (15 złp); Żydówka vs Chomątowska",
     "Grzegorz Sokołowski [Sokołowic?], Paweł Stankowski, Wawrzyniec Duzik [Duzia?], ks. Augustyn Pomoracki (dyrektor bractwa różańcowego), Jakub Janowski (relator), Paweł Szubka [Szubek?], Chomątowska [Chmielowska?]",
     "1 złp 15 gr, 15 złp",
     "Początek kadencji po Wielkanocy ('Post Limitationem Iudiciorum post Festa Paschalia'), sesja w piątek po Niedzieli Przewodniej 1679 r.: 1) protestacja Grzegorza Sokołowskiego przeciwko Pawłowi Stankowskiemu o najście na dom żony i pobicie; 2) kontraprotestacja Pawła Stankowskiego przeciwko żonie G. Sokołowskiego o zelżenie słowami; 3) kontumacja Wawrzyńca Duzika z instancji ks. Augustyna Pomorackiego (dyrektora różańca św.) z relacji Jakuba Janowskiego (1 złp 15 gr kosztów); 4) sprawa ks. A. Pomorackiego przeciwko Pawłowi Szubce o półpiętnasta (14,5 / 15?) złotych; 5) sprawa Żydówki przeciwko Chomątowskiej o dług.",
     """[fol. 113r]
Post Limitationem Iudiciorum post Festa Paschalia.
Actum Crasnicii coram Off[ici]o Advoc[atiali] et Scabinor[um] Iurator[um] Crasn[icensium] Feria Sexta post Dnicam Conductus Paschae prox[ima] Sessio Anno Dni 1679.

Protestatur Hon[estus] Gregorius Sokołowski [Sokołowic?] Contra Dnum Paulum Stankowski.
Do Urzędu y Akt niniejszych Wójt[owskich] Ławn[iczych] Crasn[icensium] przyszedłszy Grzegorz Sokołowski dobrowolnie się protestuje iż przyszedłszy do domu Małżonki Aktora nieprzytomnego na ten czas w domowej sprawie, pochwyciwszy ją za ręce, pobił ją srodze i zelżył. D[ecretum] est Cont[entum?].

Protestatur Dnus Paulus Stankowski Contra Consortem Gregorii Sokołowski.
I[dem] p[ro]c[essu] iż małżonka Grzegorza zaskarżywszy na niego z wielkimi słowami szkalowała go, dla czego się protestuje. D[ecretum] est Cont[entum?].

Contumax Hon[estus] Laurentius Duzik [Duzia?] Ex Instantia Adm[odum] Reverendi Patris Augustini Pomoracki Directoris S. Rosarii.
Opatrzny Jakub Janowski stanąwszy obliczne przed sądem zeznał relacyą że był u terminu z księdzem Dyrektorem, pozwany nie stawał, zapłacić ma 1 złp 15 groszy. D[ecretum] est Cont[entum?].

Inter Adm[odum] Rndum Patrem Augustinum Pomoracki Directorem S. Rosarii Actorem et Paulum Szubka [Szubek?] Citat[um].
W sprawie o półpiętnasta złotych siedm [14,5 złp?] z pewnej liczby od którego pozwanemu nie oddano, dylacya do poniedziałku.

Inter Iudaeam N. Actorem et Chomątowska [Chmielowska?] Citat[am].
W sprawie o złotych dwadzieścia które jej pożyczyła, ma oddać we dwie niedzieli pod rygorem egzekucyi. D[ecretum] est Cont[entum?]."""),

    (229, "fol. 113v (105v / 113v)", "1679",
     "P. Stankowski vs Kobyłecki; dwie oblaty kontraktów Piotra Bzurka alias Kołodzieja z żoną Anną na rzecz Żyda Marka Chaja (sprzedaż chałupy przy gościńcu lubelskim naprzeciw szpitala za 150 złp)",
     "Paweł Stankowski, Kobyłecki [Kobyłkowski?], Piotr Bzurek alias Kołodziej, Anna Bzurkowa, Marek Chaja (Żyd), Bartosz Słabek [?], Mikołaj Kowal [?]",
     "150 złp, 15 złp",
     "Sesja po przewodniej 1679 r.: dekret w sprawie Pawła Stankowskiego przeciw Kobyłeckiemu o przysięgę na korcu żyta; następnie dwie oblaty kontraktów sprzedaży domu: uczciwy Piotr Bzurek alias Kołodziej z żoną Anną sprzedają Żydowi Markowi Chai chałupę z placem położoną za Bramą Lubelską nad gościńcem lubelskim naprzeciwko szpitala kościoła św. Ducha (między Mikołajem Kowalem a innymi sąsiadami) za sumę 150 złp (z zastrzeżeniem 15 złp czynszu/prowizji do kościoła św. Ducha).",
     """[fol. 113v]
Inter Dnum Paulum Stankowski Actorem et Kobyłecki [Kobyłkowski?] Citat[um].
Ponieważ według Dekretu Aktor sub Actu Feria Secunda post Dominicam Passionis Iuramentum odprawił, że korca żyta nie brał, przetoż Sąd nakazuje aby pozwany oddał złotych osiem. D[ecretum] est Cont[entum?].

Oblata Contractus Certi Inter Hon[estum] Petrum Bzurek et Consortem Annam ac perfidum Marek Chaja.
Do Urzędu i Akt niniejszych stanąwszy Piotr Bzurek z żoną swoją Anną zeznał, iż sprzedał chałupę swoją w Kraśniku za Bramą Lubelską za sumę złotych półtorasta (150 złp), z czego część już odebrał, a ostatek sumy przy rezygnacyi ma być.

Oblata Contractus Certi Inter Hon[estum] Petrum Bzurek alias Kołodziej et Annam Consortem eius ac perfidum Marek Chaja Iudaeum.
Stało się pewne kupno albo kontrakt między uczciwym Piotrem Bzurkiem alias Kołodziejem z Anną małżonką jego a Markiem Żydem kraśnickim w ten niżej opisany sposób: iż pomieniony Piotr Bzurek wspólnie z małżonką swoją sprzedali pomienionemu Markowi Żydowi chałupę swoją własną w Kraśniku za Bramą Lubelską nad gościńcem lubelskim przeciwko szpitalowi kościoła św. Ducha leżącą (z jednej strony od miasta Mikołaja Kowala a z drugiej strony drogi), za złotych polskich półtorasta (150 złp), z których na zadatek odebrali złotych siedmdziesiąt, a ostatek sumy przy zapisie. Jednak pomieniona chałupa ma płacić do kościoła Ducha Świętego złotych 15 czynszu rocznego [...]."""),

    (230, "fol. 114r (106 / 114)", "1679",
     "Sesja w poniedziałek po Jubilate 1679 r.: Anna Dubielowa (wdowa po Michale Dubielu) vs S. Pokora; G. Sokołowski vs P. Stankowski (inkwizycja o pobicie żony); K. Bączykowa vs B. Kowal (40 złp)",
     "Anna Dubielowa (wdowa po Michale Dubielu), Michał Dubiel (zmarły), S. Pokora [?], Grzegorz Sokołowski, Paweł Stankowski, Katarzyna Bączykowa [Bączkiewiczowa?] (wdowa), Benedykt Kowal",
     "30 złp, 40 złp",
     "Sesja sądu wójtowsko-ławniczego w poniedziałek po niedzieli Jubilate 1679 r.: 1) skarga Anny Dubielowej wdowy po śp. Michale Dubielu przeciwko Pokorze o zaoranie roli i dług 30 złp (nakaz zapłaty); 2) sprawa Grzegorza Sokołowskiego przeciwko Pawłowi Stankowskiemu o pobicie żony (dylacja do tygodnia na inkwizycję świadków); 3) skarga Katarzyny Bączykowej wdowy przeciwko Benedyktowi Kowalowi o 40 złp długu i nakłady (pozwany przyznał dług, sąd wyznacza termin zapłaty pod rygorem spłaty z niwy).",
     """[fol. 114r]
Actum Crasnicii Feria Secunda post Dnicam Jubilate prox[ima] Anno Dni 1679.

Inter Annam Dubielowa Viduam olim Michaelis Dubiel et N. Pokora [?] Citat[um].
Skarżyła się Aktorka na pozwanego iż jej roli nie dał orać, której według taksy ma pozwany oddać. Pozwany odpowiada że jest wielki dług u Aktorki, Aktorka odpowiada że się na to zgadza na pół roku. Sąd niniejszy dekretem nakazuje aby pozwany oddał te pieniądze złotych trzydzieści (30 złp) a jeżeli nie odda tedy ma być na gruncie Aktorki areszt. D[ecretum] est Cont[entum?].

Inter Hon[estum] Gregorium Sokołowski Actorem et Dnum Paulum Stankowski Citat[um].
W sprawie o pobicie małżonki Aktora mordowanej przywiedzionej do tego nieprawdziwie, y owszem się na Inkwizycyą zabiera, tedy sąd niniejszy daje dylacyą do tygodnia aby strony obiedwie z świadkami stanęły na inkwizycyą. D[ecretum] est Cont[entum?].

Inter Catharinam Bączykowa [Bączkiewiczowa?] Viduam et Benedictum Kowal Citat[um].
Skarżyła Aktorka na pozwanego o złotych czterdzieści (40 złp) y nakładów złotych kilka. Pozwany stanąwszy obliczne przyznał się do tego długu tylko prosił o dylacyą aby oddał, a do tego to przywiódł że mu jest połowę tej niwki w tej sumie. Sąd niniejszy zrozumiawszy kontrowersyi stron obydwu dekretuje takową ferując sentencyą: ponieważ pozwany nie ma skąd oddać tedy ma w ciągu tygodnia oddać albo z tej niwy ma Aktorka używać bez wszelkiej przeszkody, a po oddaniu sumy niwa ma wrócić do pozwanego. D[ecretum] est Cont[entum?]."""),

    (231, "fol. 114v (106v / 114v)", "1679",
     "Cesja długu 40 złp na B. Kowalu przez Agnieszkę Paluchównę dla szwagra Sz. Tokarskiego; J. Sadzioszek vs A. Panek (spór o grunt); manifestacja A. Malickiego przeciwko ławnikom",
     "Agnieszka Paluchówna [Paluszkówna?], Maciej Kępka (pracowity), Szymon Tokarski, Agnieszka Tokarska, Benedykt Kowal, Jan Sadzioszek, Andrzej Panek, Andrzej Malicki, Sobestian Polusiewicz (ławnik)",
     "40 złp, 27 złp",
     "Trzy akty na fol. 114v: 1) pracowita Agnieszka Paluchówna ze wsi Wyżnicy w asyście pracowitego Macieja Kępki ustępuje zięciowi/szwagrowi swojemu Szymonowi Tokarskiemu i jego żonie Agnieszce dług 40 złp na Benedykcie Kowalu na Przedmieściu Kraśnickim (z prawem użytkowania połowy niwy na Piaskach w zastawie); 2) sprawa Jana Sadzioszka z żoną przeciwko Andrzejowi Pankowi o kawałek gruntu (nakaz zwrotu i nagrodzenia); 3) manifestacja P. Andrzeja Malickiego przeciwko ławnikom Sobestianowi Polusiewiczowi i towarzyszowi o odrzucenie świadectwa w sprawie przeciwko Żydowi o 27 złp.",
     """[fol. 114v]
Laboriosa Agnes Paluchówna [Paluszkówna?] de Villa Wyżnica cum Assistentia Mathiae Kępka cedit Debitum Flor[enorum] 40 Simonis Tokarski generi [et] Agneti Consorti eius.

Przed Urzędem y Aktami niniejszymi stanąwszy obliczne pracowita Agnieszka Paluchówna ze wsi Wyżnicy cum assistentia pracowitego Macieja Kępki zdrowym będąc umysłem i ciałem dobrowolnie wyznała, iż dług swój własny złotych czterdzieści (40 złp) zięciowi swemu Szymonowi Tokarskiemu y Agnieszce małżonce jego, które ma u Benedykta Kowala na Przedmieściu Kraśnickim, ustępuje i daje, a jeżeliby nie oddał tedy połowicę onej niwy na Piaskach na której to niwce jest suma zastawna, wolno będzie temuż Szymonowi Tokarskiemu w tejże sumie zastawnej trzymać aż do wykupienia. D[ecretum] est Cont[entum?].

Inter Ioannem Sadzioszek Actorem et Consortem eius et Andream Panek Citat[um].
W sprawie o złotych sześć przez Aktorkę która szwagrowi pozwanego pożyczyła, sąd niniejszy dekretem nakazuje aby pozwany oddał Aktora [Aktorkę] za spasiony grunt albo zapłacił do tygodnia. D[ecretum] est Cont[entum?].

Manifestatio Gen[erosi] Andreae Malicki Contra Scabinos.
Przed Urzędem y Aktami Wójtowskimi stanąwszy Szlachetny P. Andrzej Malicki oświadczył się przeciwko ławnikom kraśnickim o złe przyjęcie świadectwa w sprawie Żyda niewiernego o złotych 27 [...]."""),

    (232, "fol. 115r (107 / 115)", "1679",
     "Dokończenie manifestacji A. Malickiego (27 złp); protestacja starszych Żydów kraśnickich przeciw A. Malickiemu o tumult w szkole żydowskiej podczas odbierania przysięgi przez ławników",
     "Andrzej Malicki, Moszko (Żyd kraśnicki), Sobestian Polusiewicz (ławnik), Stanisław Grymuszka (ławnik), Krystyn Szkolnik (Żyd?)",
     "27 złp",
     "Dokończenie manifestacji Andrzeja Malickiego o 27 złp; poniżej obszerna protestacja Żydów kraśnickich przeciwko Andrzejowi Malickiemu: gdy na mocy dekretu sąd delegował dwóch ławników (Sobestiana Polusiewicza i Stanisława Grymuszkę) do szkoły żydowskiej w celu odebrania przysięgi od Żyda, Malicki wpadł z wielkim tumultem i hałasem z bronią, wzbraniając wykonania przysięgi i grożąc Żydom.",
     """[fol. 115r]
[...] złotych dwadzieścia y siedm (27 złp) jako według relacyi panów ławników zeznał.

Protestatio perfidi Iudaei Synagogae Crasn[icensis] Contra Andream Malicki.
Do Urzędu y Akt niniejszych Wójt[owskich] Ławn[iczych] Kraśn[ickich] żałośnie się protestują Żydzi kraśniccy iż gdy na komplanacyi onej z sądu wyszedszy zgodnie do przysięgi słuchać niechcieli [...]. Do urzędu przyszedłszy Andrzej Malicki przysiądz Żydowi żądał aby zechciał być w zgodzie o tej przysiędze, sam według dekretu sądu poszedłszy do bóżnicy z panami ławnikami do odebrania roty y wykonania tej przysięgi. Który Aktor jako słuszny sąd deputował P. Sobestiana Polusiewicza y Stanisława Grymuszkę ławników przysięgłych do szkoły żydowskiej, którzy deputowani poszli do szkoły y według dekretu pod przysięgą na to przysięgli że widzieli w szkole gdy dowiedzieli się Żydzi kraśniccy o przyjściu Aktora y zapłacił z tego do przysięgi gotowego do przysięgi, wtym wpadł P. Malicki z wielkim gwałtem y krzykiem, z wielką zgrają Żydów, którzy widząc srogi tumult, rozbiegli się wszyscy, a P. Malicki oświadczył się, iż nie pozwoli przysięgać Żydowi, y z wielkim tumultem z szkoły wyszedł, o co przeciwko niemu protestują się o ten gwałt i wzgardę dekretu sądowego. D[ecretum] est Cont[entum?]."""),

    (233, "fol. 115v (107v / 115v)", "1679",
     "Kontraprotestacja Żyda Moszka w asyście Szkolnika kraśnickiego przeciw A. Malickiemu o odrzucenie ugody i tumult przy bóżnicy; nagłówek sesji po św. Wojciechu 1679 r.",
     "Moszko (Żyd kraśnicki), Szkolnik kraśnicki (Żyd), Andrzej Malicki, Jakub Frank [?]",
     "-",
     "Kontraprotestacja Żyda Moszka z asystencją Szkolnika kraśnickiego w odpowiedzi na manifestację A. Malickiego: po dekrecie i ugodzie Żyd stawił się z panami ławnikami w bóżnicy gotowy wykonać przysięgę na Rodale/Torę, jednak A. Malicki nie pozwolił na ugodę i wywołał tumult, naruszając dekret sądowy; poniżej nagłówek sesji w poniedziałek po św. Wojciechu 1679 r.",
     """[fol. 115v]
Protestatur Iudaeus Moszko cum Assistentia Szkolnika Crasn[icensis] Contra Andream Malicki.
Po uczynionej manifestacyi P. Andrzeja Malickiego przeciwko Żydowi Moszkowi, niewierny Żyd Moszko wspólnie z Szkolnikiem kraśnickim oświadczają się przed P. Andrzejem Malickim że gotowi są wykonać przysięgę według dekretu, ale że nie chciał na zgodę zezwolić, nie dopuszczając przysięgi między stronami stanąć w sądzie na koszt y bezpieczeństwo z tym przyszedłszy do bóżnicy, a do tego iż świnia na której przysięgać mieli przyniesiona była, aby im to prawnie nie szkodziło. Oświadczają się dekretu sądowego trzymać a przeciwko gwałtowi P. Malickiego protestują się iż on według prawa opisanego chciał bronić przysięgi y na tę zgodę która się już broni nie pozwalał. Co jest do Akt niniejszych przyjęto y zapisano.

Actum Feria Secunda post Festum S. Adalberti prox[ima] Anno Dni 1679."""),

    (234, "fol. 115v bis (dublet)", "1679",
     "[DUBLET MIKROFILMU skanu #233 — fol. 115v]: Kontraprotestacja Żyda Moszka przeciwko A. Malickiemu",
     "Moszko (Żyd kraśnicki), Szkolnik kraśnicki (Żyd), Andrzej Malicki",
     "-",
     "Uwaga kodykologiczna: Klatka #234 jest dokładnym dubletem mikrofilmu strony fol. 115v (skan #233). Tekst identyczny jak na skanie #233.",
     """[fol. 115v bis — DUBLET MIKROFILMU skanu #233]
Protestatur Iudaeus Moszko cum Assistentia Szkolnika Crasn[icensis] Contra Andream Malicki.
Po uczynionej manifestacyi P. Andrzeja Malickiego [...] [tekst identyczny jak na skanie #233].
Actum Feria Secunda post Festum S. Adalberti prox[ima] Anno Dni 1679."""),

    (235, "fol. 116r (108 / 116)", "1679",
     "Kwitacja starszych synagogi kraśnickiej dla A. Malickiego (z pretensji 27 złp); sesja przed św. Filipem i Jakubem 1679 r.: relacja ławnika J. Grymuszki o wypłacie 50 złp przez T. Świechowicza konwentowi",
     "Andrzej Malicki, Jakub Frank [?] (Żyd), Moszko (Żyd), Jan Grymuszka (ławnik przysięgły), Tomasz Świechowicz, Błażej [?]",
     "27 złp, 50 złp",
     "Kwitacja ('Quietatio Seniorum Synagogae Crasn.') dla Szlachetnego P. Andrzeja Malickiego ze wszystkich pretensji na podstawie dekretu sądu radzieckiego (zakończenie głośnego sporu o 27 złp); poniżej sesja w czwartek przed św. Filipem i Jakubem 1679 r.: relacja ławnika przysięgłego Jana Grymuszki w sprawie między Tomaszem Świechowiczem a Błażejem o oddanie gotowych 50 złp dla konwentu.",
     """[fol. 116r]
Quietatio Seniorum Synagogae Crasn[icensis] pro Gen[eroso] Andrea Malicki.
Do Urzędu y Akt niniejszych Wójt[owskich] Ławn[iczych] Kraśn[ickich] przyszedłszy niewierny Żyd imieniem Moszko cum Assistentia Starszych Szkolnych Zboru Kraśnickiego: w różnych pretensyach pewnych jest zaspokojony według dekretu sądu radzieckiego zeszłego, który jest we wszystkiem od P. Malickiego ukontentowany, y dalej sobie sam Żyd nic na tegoż nie rości. D[ecretum] est.

Actum Feria Quinta ante Festum SS. Apostolorum Philippi et Iacobi 1679.
Relatio Dni Ioannis Grymuszka Scabini Iurati Crasn[icensis].
Sławetny Jan Grymuszka będąc przydany z Instancyi Wójtowskiej jarmarkowej takową relacyą uczynił: iż w sprawie którą miał Tomasz Świechowicz przeciwko Błażejowi o pięćdziesiąt złotych (50 złp), tenże Tomasz miał oddać gotowe pieniążki złotych 50 Błażejowi, a iż nie chciał zaraz włożonych pieniędzy przyjąć y brać, tedy Tomasz oddał w depozyt do rąk urzędowych aby konwentowi oddano. D[ecretum] est Cont[entum?]."""),

    (236, "fol. 116v (108v / 116v)", "1679",
     "Ks. A. Pomoracki (dyrektor różańca) vs komisarze (dylacja o 50 złp); spór braci rodzonych Jakuba i Wojciecha Wardęgów o dział ojcowizny, klacz i stary ostatek",
     "ks. Augustyn Pomoracki (dyrektor bractwa różańcowego), Jakub Wardęga, Wojciech Wardęga (brat młodszy)",
     "50 złp",
     "Dylacja na tydzień dla ks. Augustyna Pomorackiego dyrektora bractwa różańcowego w sprawie poszukiwania sumy 50 złp w księgach; poniżej obszerny dekret w sporze braci rodzonych Jakuba i Wojciecha Wardęgów o naruszenie działu majątkowego i odebranie klaczy: sąd potwierdza dawny dział dobrowolny i nakazuje młodszemu bratu Wojciechowi oddać klacz lub zapłacić według szacunku oraz rozliczyć sprzęt rolniczy (ciąg dalszy na fol. 117r).",
     """[fol. 116v]
Inter Admodum Rndum Patrem Augustinum Pomoracki Directorem S. Rosarii Actorem et Commissarios [?].
Datur dillatio pozwanemu na tydzień ad instantiam Aktora aby w księgach poszukano tej sumy złotych 50. D[ecretum] est Cont[entum?].

Inter Fratres Germanos Iacobum et Albertum Wardęga.
W sprawie między Jakubem Wardęgą Aktorem a Wojciechem także Wardęgą młodszym bratem o to że naruszenia działu przez nich uczynionego, że pozwany klacz z bratem starszym Aktorem na zamianę pobrał y odebrał. Sąd niniejszy wysłuchawszy kontrowersyi stron obydwu y one dobrze zrozumiawszy, z działu pomienionego przesłuchawszy: ponieważ strony obiedwie dobrowolnie ten dział między sobą uczyniły y na nim się kontentowały, tedy tenże dział sąd w mocy zostawia, a klacz ma być oddana Aktora według szacunku lub zapłacona, a pług z żelazami y broną oraz zbożem ma być między bracią równo rozdzielony [...]."""),

    (237, "fol. 117r (109 / 117)", "1679",
     "Dokończenie dekretu braci Wardęgów; zeznanie S. Kachorowskiego [Kaczorowskiego?] z instancji P. Stankowskiego o 8 złp długu; J. Dzierzbowa [Wdowa] vs P. Stankowski (spór o 3-letnią dzierżawę ogródka i 50 złp)",
     "Jakub Wardęga, Wojciech Wardęga, Stanisław Kachorowski [Kaczorowski?], Paweł Stankowski, Zofia Dzierzbowa [Dzierżkowa?] (wdowa), Piotr [?] Pąsek [?]",
     "8 złp, 50 złp",
     "Dokończenie sentencji dekretu między braćmi Jakubem i Wojciechem Wardęgami; poniżej zeznanie pracowitego Stanisława Kachorowskiego z instancji Pawła Stankowskiego o długu 8 złp; następnie proces wdowy Zofii Dzierzbowej przeciwko Pawłowi Stankowskiemu o bezprawne zabranie i użytkowanie ogródka przez 3 lata (szacunek szkody na 50 złp) z powołaniem świadka z Olbięcina (ciąg dalszy dekretu na fol. 117v).",
     """[fol. 117r]
[...] pługowych to jest które się Aktorowi dostały, a młodszy brat ma pozostać przy swojej części y nie ma więcej żadnej alterkacyi wszczynać między stronami. D[ecretum] est Cont[entum?].

Testimonium ex parte Dni Pauli Stankowski.
Uczciwy Stanisław Kachorowski [Kaczorowski?] będąc przypozwany to pod przysięgą zeznał, że prosił mię Błażej Kowal abym mu pożyczył złotych 8 na grunty, którą miał zapłacić P. Stankowski, a gdy się zapytałem P. Stankowskiego czy zapłaci za córkę moją, odpowiedział że nie ma za co płacić, tedyśmy się zgodzili y uspokoili.

Inter Africam [Honestam] Sophiam Dzierzbowa [Dzierżkowa?] Viduam Actorem et Dnum Paulum Stankowski Citat[um].
Skarżyła się Aktorka na pozwanego o zatrzymanie przez trzy lata ogródka, z którego pożytek wielki przez te lata wybierał, szacując sobie szkodę na złotych pięćdziesiąt (50 złp). Pozwany odpowiada że ten ogródek miał w zastawie za długi niejakiego Piotra z Olbięcina, na co stawia świadka z Olbięcina [...]"""),

    (238, "fol. 117v (109v / 117v)", "1679",
     "Dekret w sprawie Z. Dzierzbowej vs P. Stankowskiego (zwrot ogródka); sesja przed Wniebowstąpieniem 1679 r.: protestacja W. Kogaya vs J. Frankowicz; J. Sadzioszek vs wdowa Frankowiczowa (o obrazę i 25 złp za kożuch)",
     "Zofia Dzierzbowa, Paweł Stankowski, Wojciech Kogay [Kogaj?], Jan Frankowicz [Franek?], Jan Sadzioszek [?], Frankowiczowa (wdowa)",
     "25 złp, 12 złp",
     "Dekret w sprawie Zofii Dzierzbowej przeciwko Pawłowi Stankowskiemu (nakaz zwrotu ogródka i rozliczenia pożytków z dwóch lat); poniżej sesja w sobotę przed Wniebowstąpieniem Pańskim 1679 r.: 1) protestacja Wojciecha Kogaya przeciwko Janowi Frankowiczowi o zadanie złodziejstwa; 2) dwie sprawy Jana Sadzioszka przeciwko wdowie Frankowiczowej — o zniewagę (dylacja na inkwizycję w domu) oraz o 25 złp za kożuch i 12 złp za suknię.",
     """[fol. 117v]
[...] Sąd tedy niniejszy wysłuchawszy kontrowersyi stron obydwu nakazuje aby pozwany oddał ogródek Aktorki po dwie lecie trzymany według skargi powodowej y z niego się rozliczył na termin zawity za tydzień. D[ecretum] est Cont[entum?].

Actum Crasnicii coram Off[ici]o Advoc[atiali] et Scabin[orum] Sabbato ante Festum Ascensionis Dni prox[imo] Anno Dni 1679.
Protestatio Alberti Kogay ex parte Laurentii [?].
Protestatur Grudzień [Kogay] contra Dnum Ioannem Frankowicz że przed ludźmi zadał mu złodziejstwo y innych słów zelżywych używał. D[ecretum] est.

Inter Ioannem Actorem et Viduam Frankowiczowa Citat[am].
W sprawie o zniewagę przez Aktora pozwanej intentowanej, sąd niniejszy daje dylacyą na poznanie z świadkami w domu aby na termin przyszły stanęli. D[ecretum] est.

Inter Eundem Actorem et Viduam Frankowiczowa Citat[am].
W sprawie o pięćset [pięćdziesiąt?] złotych i suknię, oraz 25 złp i 12 złp za kożuch, który jej Aktor dawał, a ona teraz neguje [...]."""),

    (239, "fol. 118r (110 / 118)", "1679",
     "Karta wklejona (fol. 118r): Replika sądowa w sprawie o pustkę po Grzebieniewskim i Olechowej ('Sławetny Panie Sędzio y Dobrodzieju moy')",
     "Olechowa (wdowa), Grzebieniewski, Paweł Kawrocki [?], Jakub Kucharczyk [?]",
     "28 złp, 3 złp",
     "Wklejona mniejsza kartka — pismo procesowe strony ('Sławetny Panie Sędzio y Dobrodzieju moy') wyjaśniające sprawę z wdową Olechową o ogród i pustkę po Grzebieniewskim (gdzie z 8 osób zostało troje), z wyliczeniem płaconego czynszu królewskiego i pańskiego (28 złp poboru, 3 złp czynszu) oraz powołaniem na pamięć zmarłego Kawrockiego.",
     """[fol. 118r]
Sławetny Panie Sędzio y Dobrodzieju moy.
Dałem tu przyczynek przed Sąd na Olechową która bez wiadomości Sukcesorów pozwoliła się zapisać puszczę Jonowi [Janowi?] Rząsnie po śmierci zaś pewnej sukcesyi. A gdyby tam sukcesor był miałby o to prawo, ale że tak dawno nic nie słychać o nim, przetoż przychodzę do sądu w tej sprawie. Sławetny Panie Sędzio, jako wiadomo że pustka po Grzebieniewskim w której tylko nas troje zostało, a według postanowienia sukcesorów oddawać czynsz należy, jako też z płacenia czynszu pańskiego, także z opłaty czynszów królewskich, gdzieśmy sami płacili, na co mam kwity [...] a za ten czas gdy 28 złotych poboru płaciłem, Kawrockiemu też płaciłem, a teraz Olechowa chce to odebrać bez prawa, o co proszę W.M. o sprawiedliwość y łaskawe rozsądzenie."""),

    (240, "fol. 118v (110v / 118v)", "1679",
     "Karta wklejona (fol. 118v): Wykaz długów i wydatków ('Arenda' — za kurę 8 gr, za owoce, za bakałarza) oraz zapis 'Obductio Vulneris' i rachunek 15 złp",
     "Matka (wdowa), Barbara, Kucharz [?], Bakałarz, Panek [?]",
     "80 złp, 66 złp, 15 złp",
     "Odwrotna strona wklejonej karty (fol. 118v): wykaz długów po zmarłym i wydatków na rachunku bocznym (m.in. za kurę, za owoce, od bakałarza 80 złp, od krowy 30 złp), wzmianka o sprzedaży chałupy za 66 złp oraz dopisek 'Obductio Vulneris ratione Iovis' i rozliczenie 15 złp.",
     """[fol. 118v]
Arenda [Rachunek].
[...] przed Urzędem i Aktami stanąwszy w tej sprawie wyznał, że z tego wszystkiego długu na chałupie zostało złotych 80, a na krowie 30, a za bakałarza 80 złp, co razem z matką swoją spłacił y chałupę za złotych 66 sprzedał, aby do ostatniej biedy nie przyjść [...].

Na marginesie prawym:
To za kurę kowaną [...]; Od P. [...] złotych 80; To za owoce [...]; Od Bakałarza złotych 80.
Spłacunek: Jeden syn ma oddać złotych 15.
Obductio Vulneris ratione Iovis [sprawa pobicia]."""),

    (241, "fol. 119r (111 / 119)", "1679",
     "Obdukcja ran Katarzyny Chudzikowej (pobitej kijem przez szwagra Wojciecha Chudzika); skarga Jana Chudzika z żoną Zofią przeciwko bratu Wojciechowi Chudzikowi o pobicie",
     "Katarzyna Chudzikowa, Wojciech Chudzik, Jan Chudzik, Zofia Chudzikowa",
     "-",
     "Dokończenie dylacji z poprzedniej karty; poniżej 'Obductio Vulnerum Catharinae Chudzikowa': obdukcja krwawych ran na lewej ręce pod łokciem, na ramieniu i na lewym biodrze zadanych kijem przez Wojciecha Chudzika; następnie skarga Jana Chudzika z małżonką Zofią przeciwko rodzonemu bratu Wojciechowi Chudzikowi o pobicie bratowej i wygnanie z domu — sąd skazuje Wojciecha na grzywny i nakłady prawne.",
     """[fol. 119r]
[...] powadzonej sprawie. Sąd niniejszy daje dylacyą do dwóch niedziel apraesenti Actu. D[ecretum] est.

Obductio Vulnerum Catharinae Chudzikowa.
Naprzód na lewej ręce pod łokciem raz tłuczony krwawy, raz wielki siną krwią zaszły, na łokciu raz tłuczony siny, na prawej ręce pod ramieniem raz tłuczony wielki siną krwią zaszły, na biodrze lewym od boku sina pręga, z których ran daje winę Wojciechowi Chudzikowi szwagrowi swemu a bratu małżonka swego, który z wielką złością i kijem na nią się rzucił y tak ją zbił. D[ecretum] est.

Inter Ioannem Chudzik et Consortem eius Actorem et Albertum Chudzik fratrem eius Citat[um].
Przedłożył skargę Jan Chudzik z małżonką swoją na brata swego rodzonego Wojciecha, iż Zofią bratową swoją pobił kijem według obdukcyi wyżej opisanej. Sąd niniejszy zrozumiawszy kontrowersyi stron obydwu, ponieważ się to pokazało z obdukcyi iż pozwany nieoszczędzając bratowej swojej bił kijem bez żadnej przyczyny, przeto skazuje pozwanego aby za takie zbicie grzywny zapłacił i nakłady prawne oddał Aktorowi, oraz przeprosił przed sądem. D[ecretum] est."""),

    (242, "fol. 119v (111v / 119v)", "1679",
     "Zeznania świadka Jana Kuśnierza z instancji wdowy Borzkowskiej [Borkowskiej?] o losach rodziny Jana Furmana, żony Róży Rybakowej i Stanisława Kowala w Izbicy i Kraśniku",
     "Borzkowska [Borkowska?] (wdowa), Jan Kuśnierz (stary / świadek), Jan Furman (zmarły), Róża Rybakowa (żona J. Furmana), Stanisław Kowal (zmarły), Dorota Kowalowa, Maryna Cieszkowiczowa [?]",
     "-",
     "Obszerne genealogiczne zeznanie starego mieszczanina Jana Kuśnierza złożone pod przysięgą z instancji wdowy Borzkowskiej: świadek szczegółowo odtwarza koligacje rodzinne z Izbicy i Kraśnika — jak Jan Furman mieszkał w Izbicy z żoną Różą (wdową po Rybaku), jak Róża sprzedała dom w Izbicy i przeniosła się do Kraśnika do syna swego Stanisława Kowala (i Maryny Cieszkowiczowej), oraz jak oboje zmarli w drodze/chorobie, zostawiając kwestię spadku po nich (ciąg dalszy na fol. 120r).",
     """[fol. 119v]
Testimonium ex Instantia Viduae Borzkowska [Borkowska?].
Honestus Ioannes Kuśnierz [Krawiec?] senior sub Iuramento recognovit:
Uczciwy Jan Kuśnierz lat mając kilkadziesiąt będąc przypozwany do sądu zeznał pod przysięgą na instancyą wdowy Maryny Borzkowskiej: Takowe świadectwo pod przysięgą czyni: iż znałem dobrze dwóch przyjaciół, to jest starego Jana Furmana w Izbicy mieszkającego y brata jego rodzonego Stanisława Kowala z Kraśnika. Wiem też iż Jan Furman miał żonę Różę wdowę po Rybaku w Izbicy, która miała tam swój dom własny w Izbicy, y przystąpił do niej tenże Jan Furman, z którą mieszkali lat kilka w Izbicy. Potem pomieniony Jan Furman zachorował niebezpiecznie y prosił tej żony swojej Róży aby się przeniosła do Kraśnika do syna swego Stanisława Kowala, co też uczyniła, sprzedawszy dom w Izbicy i przeniosła się do Kraśnika. Gdy zaś tam przyszli, Jan Furman umarł po niej, a wkrótce też i żona jego Róża po długiej chorobie w drodze zachorowawszy umarła, po której śmierci została tylko córka Maryna Cieszkowiczowa..."""),

    (243, "fol. 120r (112 / 120)", "1679",
     "Ciąg dalszy zeznań o spadku po Janie Furmanie i Róży (50 złp długu); zeznanie 2. świadka: Doroty, wdowy po Stanisławie Kowalu (o 50 złp na domu w Izbicy)",
     "Stanisław Kowal (zmarły), Jan Furman, Róża Furmanowa, Maryna Cieszkowiczowa, Dorota Kowalowa (wdowa po Stanisławie Kowalu)",
     "50 złp",
     "Dokończenie zeznania Jana Kuśnierza o podziale 50 złp i sprzedaży domu w Izbicy; poniżej zeznanie drugiego świadka: uczciwej Doroty, wdowy po śp. Stanisławie Kowalu, mieszczki kraśnickiej, która potwierdza pod przysięgą okoliczności sprzedaży domu w Izbicy, sumy 50 złp i losów córki Maryny Cieszkowiczowej (ciąg dalszy na fol. 120v).",
     """[fol. 120r]
[...] Róża żona moja synowi swemu Stanisławowi Kowalowi nieboszczykowi oddała złotych 50 z domu swego własnego w Izbicy, gdy się przenieśli do Kraśnika na mieszkanie. A córka jej Maryna Cieszkowiczowa przyszła do matki po śmierci Jana Furmana, żądając swojej części z owych złotych pięćdziesiąt (50 złp), a matka jej Róża zostawiła w Izbicy ten dom na mieszkanie, który potem sprzedali z synem Stanisławem Kowalem, a z tych 50 złp Maryna Cieszkowiczowa część swoją odebrała. Co wszystko pod przysięgą zeznałem.

Secundus Testis.
Uczciwa Dorota niegdy Stanisława Kowala mieszczanina kraśnickiego pozostała wdowa, będąca przypozwana do sądu zeznała pod przysięgą te słowa: Pamiętam to wszystko [...]."""),

    (244, "fol. 120v (112v / 120v)", "1679",
     "Dokończenie zeznania wdowy Doroty Kowalowej o losach 50 złp i śmierci rodziny Jana Furmana i Róży w drodze",
     "Dorota Kowalowa (wdowa), Jan Furman, Róża Furmanowa, Maryna Cieszkowiczowa, Stanisław Kowal (zmarły)",
     "50 złp, 60 złp",
     "Dokończenie zeznania Doroty Kowalowej pod przysięgą: poświadcza, że jej zmarły mąż Stanisław Kowal mieszkał w Kraśniku, siostra jego rodzona Maryna Cieszkowiczowa wzięła swoją część 50 złp od brata i matki, a z całej sumy 60 złp po zmarłym Furmanie i żonie jego Róży nie zostało żadnej sukcesji, ponieważ w drodze pomarli i wszystko na pogrzeb poszło.",
     """[fol. 120v]
[...] bardzo dobrze, iż nieboszczyk Jan Furman y Róża małżonka jego mieszkali w Izbicy z synem Stanisławem Kowalem, a potem Maryna Cieszkowiczowa siostra rodzona z bratem swoim Stanisławem rozliczyli się ze sumy 50 złp, którą miała na domu w Izbicy, y odebrała Maryna swoją część 50 złp, a potem poszła za mąż za Stanisława Cieszkowica. Nieboszczyk mąż mój Stanisław Kowal nigdy nie był winien nic siostrze swojej, a z drugich 60 złp po nieboszczyku Janie Furmanie y żonie jego Róży żadnej sukcesyi nie zostało, bo w drodze pomarli y wszystko na pogrzeb poszło. Świadectwo pod przysięgą złożone jest zapisane."""),

    (245, "fol. 121r (113 / 121)", "1679",
     "Sesja w piątek po Wniebowstąpieniu 1679 r.: zeznanie W. Kogaya (inst. Zofii Chomikowej o 50 złp dla Tomasza Cieszkowica); protestacja J. Grudzienia vs wdowa J. Paluchowa; zeznanie dla J. Grudzienia o koniu i skrzynce",
     "Zofia Chomikowa [Chmielowa?], Wojciech Kogay [Kogaj?], Tomasz Cieszkowic [Cieślik?], Jan Grudzień, Jadwiga Paluchowa (wdowa), Błażej [?], Sobestian Polusiewicz (ławnik), Stanisław Grymuszka (ławnik)",
     "50 złp",
     "Sesja w piątek po Wniebowstąpieniu Pańskim 1679 r.: 1) zeznanie Wojciecha Kogaya z instancji Zofii Chomikowej o 50 złp pożyczonych przez Tomasza Cieszkowica; 2) protestacja Jana Grudzienia przeciwko wdowie Jadwidze Paluchowej o bezprawne zabranie rzeczy z komory przez Żyda Mośka; 3) początek zeznania świadka z instancji Jana Grudzienia (w obecności ławników Sobestiana Polusiewicza i Stanisława Grymuszki) o niewinnym posądzeniu go o kradzież konia u Stanisława Cieszkowica.",
     """[fol. 121r]
Actum Feria Sexta post Festum Ascensionis Christi Dni Anno 1679.
Testimonium ex Instantia Sophiae Chomikowa [Chmielowa?].
Hon[estus] Albertus Kogay ante Oppidum Crasn[icense] sub Iuramento recognovit: Zeznał iż gdy w domu byłem u P. Tomasza Cieszkowica, słyszałem jako tenże Tomasz Cieszkowic pożyczał u Zofii Chomikowej złotych pięćdziesiąt (50 złp) na potrzebę swoją, przy czym był Błażej y inni świadkowie, co pod przysięgą zeznaję.

Protestatur Ioannes Grudzień Contra Viduam Hedvigem Paluchowa.
Idem p[ro]c[essu] iż w domu sobie mieszkając na służbie u niej zostając, bez żadnej przyczyny odmawia mu zapłaty, a co więcej z Żydem Moszkiem z komory rzeczy mu wywlekli i zabrali. D[ecretum] est.

Testimonium ex Instantia Ioannis Grudzień.
Przed Urzędem Wójtowskim Kraśnickim przy obecności Sławetnych Sobestiana Polusiewicza y Stanisława Grymuszki ławników przysięgłych zeznał świadek iż Jan Grudzień niewinnie jest oskarżony o kradzież konia przez Stanisława Cieszkowica..."""),

    (246, "fol. 121v (113v / 121v)", "1679",
     "Zeznania 4 świadków (S. Polusiewicz, S. Grymuszka, W. Kurkowski, J. Wronka) dla J. Grudzienia; contumacia Z. Cieszkowiczowej; sesja po Wniebowstąpieniu: W. Dąbicki vs Regina Maśkowska o kradzież koni w Turobinie",
     "Jan Grudzień, Sobestian Polusiewicz (ławnik), Stanisław Grymuszka (ławnik), Walenty Kurkowski, Józef Wronka, Zofia Cieszkowiczowa (wdowa), Walenty Dąbicki [Dubicki?] (ze wsi Wyżnicy), Regina Maśkowska (z Turobina)",
     "-",
     "Dokończenie zeznań czterech świadków (ławników S. Polusiewicza i S. Grymuszki, Walentego Kurkowskiego oraz Józefa Wronki) oczyszczających Jana Grudzienia z zarzutu kradzieży konia i skrzynki; kontumacja wdowy Zofii Cieszkowiczowej z instancji J. Grudzienia; poniżej sesja w sobotę po Wniebowstąpieniu 1679 r.: skarga Walentego Dąbickiego przeciwko Reginie Maśkowskiej z Turobina o skradzione konie rozpoznane na jarmarku w Kraśniku (ciąg dalszy na fol. 122r).",
     """[fol. 121v]
[...] tenże Jan Grudzień konia nie ukradł ani skrzynki Pankowej y wóz w Wielkanoc nie ruszał, więc przyszedłem do domu.
Testis Dnus Sobestianus Polusiewicz hoc testimonium de Verbo ad Verbum recognovit.
3 Testis idem Dnus Stanislaus Grymuszka hoc recognovit.
Quartus Testis Hon[estus] Valentinus Kurkowski ad idem recognovit.
5 Testis sub Iuramento Corporali recognovit:
Hon[estus] Iosephus Wronka to pod przysięgą zeznał iż będąc posłanym na stróżę zatajała się Cieszkowiczowa y z Piorunem [?] mówiła iż konia ten złodziej ukradł, a ja wiem iż Grudzień niewinnie jest oskarżony o te konie. Więcej nic nie słyszał. D[ecretum] est Cont[umax].

Contumax Vidua Zophia Cieszkowiczowa ex Instantia Ioannis Grudzień.
Nie wiedząc dobrze o terminie swojej sprawy nie stanęła, tedy jest kontumax. D[ecretum] est.

Actum Sabbato post Festum Ascensionis Christi 1679.
Do Urzędu y Akt niniejszych przyszedłszy Uczciwy Walenty Dąbicki [Dubicki?] ze wsi Wyżnicy oświadczył się iż temu lat dwie jako mu przez kradzież zginęły konie, których nigdzie nie mógł się dowiedzieć, aż teraz na jarmarku w Kraśniku poznał swoje konie u Reginy Maśkowskiej mieszczki turobińskiej [...]"""),

    (247, "fol. 122r (114 / 122)", "1679",
     "Dekret w sprawie koni między W. Dąbickim a R. Maśkowską (odesłanie do sądu w Turobinie); sesja przed Zesłaniem Ducha Św. 1679 r.: protestacja J. Ptaszka alias Garncarza przeciwko G. Guckiemu o zelżenie matki",
     "Walenty Dąbicki [Dubicki?], Regina Maśkowska, Jan Ptaszek alias Garncarz, Grzegorz Gucki [Łucki?]",
     "-",
     "Dokończenie rozprawy o konie między Walentym Dąbickim a Reginą Maśkowską (Maśkowska tłumaczy, że konie kupił jej mąż na jarmarku, sąd odsyła sprawę do urzędu miasta Turobina, z dokładnym opisem maści konia białego i karego z gwiazdką); poniżej sesja w poniedziałek przed Zesłaniem Ducha Św. ('ante Dnicam Pentecostes') 1679 r.: protestacja Jana Ptaszka alias Garncarza przeciwko Grzegorzowi Guckiemu o pobicie i zelżenie jego matki w jego własnym domu.",
     """[fol. 122r]
[...] Maśkowskiego małżonki konie, które przed laty zostały skradzione, żądał tedy sąd aby pomieniona Maśkowska dowiodła skąd ma te konie. Przyzwana do sądu pomieniona Regina Maśkowska obliczne stanąwszy tak odpowiedziała: iż te konie mąż mój kupił na jarmarku za własne pieniądze y nie wiedział że kradzione. Sąd tedy niniejszy zrozumiawszy tej sprawy ponieważ pozwana Maśkowska na małżonka swego się odwołuje który jest osiadłym mieszczaninem turobińskim, tedy sprawę odsyła do Sądu Miasta Turobina przed którym powinna będzie dowieść skąd te konie ma. Opisanie koni: koń biały z odmianą na boku, drugi koń kary z gwiazdką na czole. D[ecretum] est.

Actum Feria Secunda ante Dnicam Pentecostes [1679].
Protestatur Hon[estus] Ioannes Ptaszek alias Garncarz Contra Gregorium Gucki [Łucki?].
Do Urzędu przyszedłszy Jan Ptaszek alias Garncarz protestuje się przeciwko Grzegorzowi Guckiemu iż przyszedłszy do domu mego bez wszelkiej przyczyny zelżył matkę moją słowy nieuczciwymi, bił i popychał aż na ziemię upadła, o co się protestuje. D[ecretum] est."""),

    (248, "fol. 122v (114v / 122v)", "1679",
     "Zeznania 3 świadków (J. Gąsiorowski, B. Jabłoński, Sz. Dąbrowski kramarz z Osieka) z instancji M. Pielaszkiewica o bójce z B. Kowalem na jarmarku w św. Stanisława",
     "Maciej Pielaszkiewicz, Benedykt Kowal, Jerzy Gąsiorowski [Gąsior?], Błażej Jabłoński, Szymon Dąbrowski (kramarz z Osieka), Pielaszkiewiczowa",
     "-",
     "Trzy zeznania świadków złożone pod przysięgą z instancji Macieja Pielaszkiewica w sprawie awantury i pobicia z Benedyktem Kowalem na jarmarku w dzień św. Stanisława: 1) Jerzy Gąsiorowski zeznał, że gdy jechał z końmi przez kramy, zobaczył jak B. Kowal rzucił się na Pielaszkiewica, szarpał go za kark i chciał bić aż żona Pielaszkiewicowa wypadła z domu; 2) Błażej Jabłoński potwierdził nachodzenie i zelżenie Pielaszkiewica; 3) Szymon Dąbrowski kramarz z Osieka zeznał pod przysięgą, że widział jak B. Kowal szarpał Pielaszkiewica za kark i gonił za nim z laską.",
     """[fol. 122v]
Testimonium ex Instantia Mathiae Pielaszkiewicz.
Primus Testis Georgius Gąsiorowski [Gąsior?] mieszczanin kraśnicki będąc przypozwany to pod przysięgą zeznał: Działo się to w dzień św. Stanisława na jarmarku po południu, jechałem za koniem, widziałem jako Benedykt Kowal wpadł między kramy gdzie stał Maciej Pielaszkiewicz, rzucił się na niego y chwycił go za kark, bił y szarpał go tak srodze że aż żona Pielaszkiewicowa wypadła z domu i broniła męża swego, wołając na ludzi aby go ratowali. D[ecretum] est Cont[entum?].

2 Testis Błażej Jabłoński toż pod przysięgą zeznał iż widział jak Benedykt Kowal przyszedł do Pielaszkiewica y wyzywał go słowy zelżywemi, szarpał go i bił.

3 Testis Szymon Dąbrowski kramarz z Osieka toż pod przysięgą zeznał: iż w dzień św. Stanisława przed budą moją widziałem jak Benedykt Kowal przyszedłszy do Pielaszkiewica porwał go za kark, bił i gonił za nim z laską aż do domu jego. D[ecretum] est."""),

    (249, "fol. 123r (115 / 123)", "1679",
     "Protestacja M. Pielaszkiewica vs B. Kowal (o najście z kordem); J. Ptaszek vs Dzierzbowa; kontraprotestacja B. Kowala vs M. Pielaszkiewic; dylacja M. Pielaszkiewic vs B. Kowal",
     "Maciej Pielaszkiewicz, Benedykt Kowal, Jan Ptaszek, Dzierzbowa [?], Grzegorz Gucki [Łucki?]",
     "-",
     "Cztery wpisy na fol. 123r: 1) protestacja Macieja Pielaszkiewica przeciwko Benedyktowi Kowalowi o pobicie, zelżenie małżonki i najście domu; 2) sprawa Jana Ptaszka przeciwko Strączkowej [Dzierzbowej?] na podstawie relacji Grzegorza Guckiego o samowolne wzięcie koła od wozu (nakaz zwrotu i kosztów); 3) kontraprotestacja Benedykta Kowala przeciwko Maciejowi Pielaszkiewiczowi o zadanie kradzieży; 4) dylacja na obdukcję w sprawie M. Pielaszkiewica przeciwko B. Kowalowi.",
     """[fol. 123r]
Protestatur Hon[estus] Mathias Pielaszkiewicz Contra Benedictum Kowal.
Do Urzędu i Akt niniejszych przyszedłszy z wielkim żalem protestuje się przeciwko Benedyktowi Kowalowi który mu to bicie uczynił, żonę jego zelżył y z kordem na dom jego nachodził, co jest wiadomo ludziom według prawa. D[ecretum] est.

Inter Ioannem Ptaszek Actorem et Strączkowa [Dzierzbowa?] Citat[am].
Ponieważ się to pokazało według relacyi Grzegorza Guckiego mieszczanina kraśnickiego iż samowolnie wzięła koło od wozu Aktora, przetoż sąd nakazuje aby to koło zaraz oddała y szkody nagrodziła wraz z kosztami prawnymi. D[ecretum] est.

Protestatur Benedictus Kowal Contra Mathiam Pielaszkiewicz.
I[dem] p[ro]c[essu] iż protestantowi zadał kradzież i złodziejstwo publicznie w rynku, o co się protestuje do Akt niniejszych.

Inter Mathiam Pielaszkiewicz Actorem et Benedictum Kowal Citat[um].
Ponieważ według skargi Aktora pozwany się nie przyznawa, sąd daje dylacyą do tygodnia na okazanie świadectwa (ciąg dalszy na fol. 123v)."""),

    (250, "fol. 123v (115v / 123v)", "1679",
     "Dokończenie dylacji M. Pielaszkiewica; protestacje M. Stryjowskiego i G. Sokołowskiego przeciw P. Stankowskiemu o pobicie i zadanie złodziejstwa; sesja przed Zesłaniem Ducha Św. 1679 r. (W. Kaziński vs W. Dzierzba)",
     "Maciej Pielaszkiewicz, Benedykt Kowal, Maciej Stryjowski [Strzyżowski?], Paweł Stankowski, Grzegorz Sokołowski, Wojciech Kaziński [?], Wojciech Dzierzba [?]",
     "-",
     "Dokończenie dylacji w sprawie M. Pielaszkiewica; poniżej ostra protestacja Macieja Stryjowskiego przeciwko Pawłowi Stankowskiemu o najście i zadanie kradzieży ('złodziejem cię zowią, wziąłeś suknię'); obok krótka protestacja Grzegorza Sokołowskiego przeciwko Pawłowi Stankowskiemu o takież zelżenie; na dole sesja w piątek przed Zesłaniem Ducha Św. 1679 r. i kontumacja w sprawie Dzierzby.",
     """[fol. 123v]
[...] tedy Sąd niniejszy daje dylacyą na pokazanie pozwanego na przyszły termin do przyszłego sądu w poniedziałek. D[ecretum] est.

Sub eodem Actu.
Protestatur Hon[estus] Mathias Stryjowski [Strzyżowski?] Contra Paulum Stankowski.
Do Urzędu i Akt niniejszych przyszedłszy Maciej Stryjowski żałośnie się protestuje przeciwko Pawłowi Stankowskiemu iż nie mając żadnej przyczyny przyszedłszy do domu jego zadał mu złodziejstwo, mówiąc: złodzieju, wziąłeś suknię i inne rzeczy, co jest wielką krzywdą y szkodą dobrej sławy jego, o co się przed sądem protestuje. D[ecretum] est.

Protestatur Hon[estus] Gregorius Sokołowski Contra Paulum Stankowski.
I[dem] p[ro]c[essu] iż mu zadał złodziejstwo, krzycząc aby mu oddał to co ukradł, o co przed sądem protestuje się.

Actum Feria Sexta ante Dnicam Pentecostes Anno Dni 1679.
W terminie dzisiejszym ponieważ strona pozwana nie stanęła, tedy sąd niniejszy skazuje kontumacyą przeciwko stronie pozwanej Dzierzbie, na przyszłej sesyi ma odpowiedzieć Aktorowi. D[ecretum] est Cont[umax].""")
]

cat_map = {
    226: "Kompromis / Sądowe",
    227: "Kompromis / Sądowe",
    228: "Protokół Wójt.-Ławn.",
    229: "Oblata / Sprzedaż Domu",
    230: "Protokół Wójt.-Ławn.",
    231: "Cesja / Manifestacja",
    232: "Protestacja / Tumult",
    233: "Protestacja / Tumult",
    234: "Dublet Mikrofilmu",
    235: "Kwitacja / Relacja",
    236: "Dekret / Dział Majątkowy",
    237: "Protokół Wójt.-Ławn.",
    238: "Protokół Wójt.-Ławn.",
    239: "Replika / Pismo Procesowe",
    240: "Rachunek / Obdukcja",
    241: "Obdukcja / Kryminalne",
    242: "Zeznania / Genealogia",
    243: "Zeznania / Genealogia",
    244: "Zeznania / Genealogia",
    245: "Zeznania / Protestacja",
    246: "Zeznania / Kradzież Koni",
    247: "Dekret / Protestacja",
    248: "Zeznania Świadków",
    249: "Protestacje / Sądowe",
    250: "Protestacje / Sądowe"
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

with open("main_data_j21_part10.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part10.json: {len(main_data)} skanow.")
