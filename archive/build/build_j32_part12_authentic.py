import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part11.json", "r", encoding="utf-8") as f:
    part11_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part12_records = [
    {
        "nr_skanu": "276",
        "pagina": "138",
        "data_rok": "1748 (16–23 X)",
        "osoby_i_podmioty": "Pan Strzygowski (aktor); Katarzyna Kępina (pozwana); Mikołaj Kępa (syn Katarzyny, wzm.); Jan Szubartowski (Sławetny, manifestant); Szymon Krzeszowski [Szymon Jerszowski] (Sławetny, obwiniony/instygator); Józef Koza (Uczciwy, świadek); Wojciech Potokowicz (wzm.); Antoni Tokarczyk (wzm.); Katarzyna Russakowa Wdowa (Uczciwa, zamieniająca); Jakub Zimniak (brat Katarzyny, zamieniający); Agnieszka Wardęzyna (Uczciwa, zamieniająca); Joachim Karabuł [Joachim Karabacz / Pigrotny] (mąż Agnieszki, zamieniający)",
        "kategoria": "Manifestacja J. Szubartowskiego / Inkwizycja Sz. Jerszowskiego / Zamiana gruntów Russakowej i Wardęzyny",
        "opis_sprawy": "Dokończenie wyroku Pana Strzygowskiego przeciw Katarzynie Kępinie (nakaz przeprosin); manifestacja Jana Szubartowskiego przeciw Szymonowi Krzeszowskiemu [Jerszowskiemu] o niewykonanie przysięgi oraz dylacja dla pozwanego; inkwizycja Jerszowskiego (świadek Józef Koza o szkodzie świni Antoniego Tokarczyka w tatarce Wojciecha Potokowicza); początek dobrowolnej zamiany gruntów między Katarzyną Russakową Wdową (z bratem Jakubem Zimniakiem) a Agnieszką Wardęzyną (z mężem Joachimem Karabułem) wg dekretu komisarskiego z 28 VI 1747 r.",
        "transkrypcja": """138.
ego y Kapturkiem od Kamieńczyka bita y miskę oyłową rozbita. Zaczyn Sąd wolny czyni od Chatałasu iednak Sąd nakazuie Pozwaney aby za syna swego Mikołaia przeprosiła Aktora tuk y Małżonkę iego.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ipso Festo Sancti Lucae Evangelistae Proxima Anno Dni 1748.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Jan Szubartowski Solennie Manifestował się przeciw Sław: Szymonowi Krzeszowskiemu iż Dekretowi zadosyć niechciał uczynić ze niechciał przysiądz według roty która mu miała bydz czytana Oco iterum atque iterum Manifestant manifestuie się.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Szymon Krzeszowski który maiąc z Dekretu naznaczony Jurament na dzień dzisieyszy zaczyn z tego Juramentu niechciał wykonać, ale prosił Sądu o dylacyją póki nie stawi tego Człowieka który mu w lesie rąbał żerdzi. Więc Sąd na prośbę Jego daie dylacyją do stawienia tego Człowieka do dwóch Niedziel od Aktu dzisieyszego a po wyjściu dwóch Niedziel ma wolne mieć Prawo Jan Szubartowski mimo zadanie zabrania żerdzi.
Sub Eodem Actu.
Na Instancyją Sławetnego Szymona Krzeszowskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Józef Koza zeznał iż siekłem Woyciechowi Potokowiczowi tatarkę tom widział świnię białą z troygiem prosiąt którą przygnawszy zeznał Antoniego Tokarczyka do swego Ogroda potym nie wiedziałem widywałem świnię różne świnie ale niewiem czyie były, prawda że była szkoda alem ia nie szacował bo do tego nienależałem.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Ursulae Virginis Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwe Katarzyna Russakowa Wdowa z Jakubem Zimniakiem Bratem swym y Agnieszka Wardęzyna z Joachimem Pigrotnem [Karabułem] swoiem iasnie iawnie y dobrowolnie zeznali y wyznali Iż lubo my według Dekretu Kommissarskiego Dnia 28 Czerwca Roku Pańskiego 1747 pisanego podzieliliśmy się byli tak Niwką iak y półtorą ćwiercią przez Urząd Kraśnicki. Teraz tedy... w innym sposobie dobrowolnie przemieniamy. Zaczyn ma się dostać Katarzynie Russakowey Niwka Cała do tey Niwki ma się iey dostać...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "277",
        "pagina": "138v",
        "data_rok": "1748 (23 X)",
        "osoby_i_podmioty": "Agnieszka Wardęzyna (zamieniająca); Katarzyna Russakowa Wdowa (zamieniająca); Joachim Karabacz [Joachim Karabuł] (zamieniający); Jakub Zimniak (zamieniający); Jan Ćwiek (sąsiad, świadek); Maciej Wilczyński (sąsiad, świadek); Wojciech Tokarczyk (sąsiad, świadek); Wechowa Janklo Wdowa (Niewierna, Arendarka Kraśnicka, manifestantka); Lipka Zysmanowicz (Niewierny z Zamościa, zięć Wechowej, obwiniony); Szachna Bakałarz (Niewierny, wzm.)",
        "kategoria": "Dokończenie zamiany gruntów / Manifestacja Arendarki Wechowej przeciw zięciowi Lipce Zysmanowiczowi (400 zł)",
        "opis_sprawy": "Dokończenie zamiany gruntów Katarzyny Russakowej i Jakuba Zimniaka z Agnieszką Wardęzyną i Joachimem Karabułem (kwatera Kłopotowska i kwatera na Piasku w ćwierci Potokowskiej zastawiona w 16 zł; podpisy krzyżami '+'); manifestacja Arendarki Kraśnickiej Wechowej Janklo Wdowy przeciw zięciowi Lipce Zysmanowiczowi z Zamościa o kradzież skrzyni z pieniędzmi (400 zł), perłami, pierścionkami i srebrem po śmierci jej córki i syna (skrzynkę z klejnotami oddał za pośrednictwem Szachny Bakałarza, lecz 400 zł nie chce zwrócić).",
        "transkrypcja": """138v.
w Cierniu Kłopotowskiey Agnieszce zaś Wardęzyney ma się dostać kwatera pola Kłopotowska y druga kwatera w ćwierci Potokowskiey kwatera za potokiem która leży na Przedmieściu Piasku która iest zastawna w Złotych 16. Więc tę kwaterę Katarzyna Russakowa z Jakubem Zimniakiem pozwalaią przedać y co zbędzie od szesnastu złotych z Agnieszką Wardęzyną w pół podzielić się Na co dla lepszey wagi y wiary rękami swemi własnemi iako się iuż wiecznie tym dobrowolnym podziałem będą kontentować Znaki krzyża Świętego położyli Agnieszka Wardężyna + Katarzyna Russakowa + Joachim Karabacz + Jakub Zimniak +. Ten dobrowolny podział między sobą uczyniły przy bytności sąsiadów Jana Ćwieki, Macieia Wilczyńskiego Woyciecha Tokarczyka.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Niewierna Wechowa Janklo Wdowa Arendarka Kraśnicka z Wielkim żalem Solennie Manifestowała się przeciw Niewiernemu Lipce Zysmanowiczowi Zięciowi swemu który zapomniawszy boiaźni Bożey y miłości Macierzyńskiey która zostaiąc w ciężkiey żałości po córce swey a żonie iego także y po synu którzy obydwoie jedno po drugim w krótkim czasie pomarli nie respektuiąc na tak wielki żal Manifestantki tenże pomieniony Lipko kluczyk z kieszeni kradzionym sposobem wyiąwszy od skrzynki w którey miała pieniądze y w teyże miała Manifestantka drugą skrzyneczkę małą w którey miała perły pierścionki y inne srebrne rzeczy. Którą skrzyneczkę publicznie oddał przy bytności dwóch Katolików y Żydów a Manifestantka lament o tę skrzyneczkę uczyniła a pieniędzy Złotych Czterechset niechce oddać Oco iterum atque iterum Manifestantka manifestuie się. Tę zaś skrzyneczkę małą miał Lipko w przechowaniu u Szachny Bakałarza y tenże Szachna też skrzyneczkę odniósł Manifestantce którą odbieraiąc od niego oświadczyła się dwiema Katolikami.""",
        "kwoty_podatki": "16 zł (zastaw); 400 zł (pieniądze ze skrzyni)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "278",
        "pagina": "139",
        "data_rok": "1748 (24 X)",
        "osoby_i_podmioty": "Jan Cielej (Uczciwy, komplanujący); Anna Cielejówna (córka Marcina Cieleja, komplanująca); Wojciech Ćwiek (zięć Wojciecha Cieleja, komplanujący); Wojciech Cielej (nieboszczyk stryj, wzm.); Marcin Cielej (nieboszczyk, ojciec Anny, wzm.); Szymon Szczygieł (wuj Cielejów, nieboszczyk, wzm.); Maciej Łapka (przyjaciel/komplanator); Jan Kępa (przyjaciel/komplanator); Antoni Tokarczyk (przyjaciel/komplanator); Maciej Jaroszkiewicz (przyjaciel/komplanator); Wojciech Bratkowski (Uczciwy, towarzysz kunsztu szewskiego, protestant)",
        "kategoria": "Komplanacja Cielejów i W. Ćwieka (10 zł) / Początek protestacji towarzysza szewskiego W. Bratkowskiego",
        "opis_sprawy": "Komplanacja sąsiedzka przed czterema przyjaciółmi (Maciejem Łapką, Janem Kępą, Antonim Tokarczykiem, Maciejem Jaroszkiewiczem) między Janem Cielejem, Anną Cielejówną (córką Marcina) a Wojciechem Ćwiekiem (zięciem Wojciecha Cieleja) o grunty po rodzicach i wuju Szymonie Szczygle (kwatery w Szczygłowskiej ćwierci, stodoła, chlew, komora; 10 zł spłaty od W. Ćwieka); początek protestacji towarzysza kunsztu szewskiego Wojciecha Bratkowskiego.",
        "transkrypcja": """139.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sanctae Ursulae Virginis Anno Dni 1748.
Między Ucciwym Janem Cieleiem Anną Cieleiówną y Woyciechem Ćwiekiem od których to wyżey wyrażonych byli zaproszeni niżej wyrażeni Sąsiedzi za przyjaciół którzy między niemi takowe rozporządzenie uczynili naprzód w gruncie którego się zostało iako po ich Rodzicach tako y po wuiu ich półtorey ćwierci. Zaczyn drugi najmłodszy synem Nieboszczyk Woyciech po którym się została córka iedna którą poiął za żonę Woyciech Ćwieka temuż ma się dostać Chałupa która stoi na kwaterze pola oraz y taż kwatera pola druga kwatera w Szczygłowskiey ćwierci ma się dostać Annie Cieleiównie która się została po Nieboszczyku Marcinie, druga kwatera w Szczygłowskiey ćwierci ma się dostać Janowi Cieleiowi. A że zaś na Oyczystey kwaterze postawił stodołę Jan Cielej lubo tenże Jan Cielej powiada że ią swoim groszem zbudował a sąsiedzi zaś powiadają będąc tego pamiętni że mu tey stodoły pomagali stawiać Bracia Nieboszczykowscy y Chliwa przy stodole. Zaczyn tę stodołę z tym chliwem co przy stodole wolno będzie Janowi Cieleiowi iako swoią lub zabrać lub przedać komu się będzie podobało. Komora zaś y chlew który postawił nieboszczyk Marcin średni brat a pomagali temuż Marcinowi około tego chliwa y komory budować więc teyże Annie ma oddać z tego chliwa y komory Złotych dziesięć, Woyciech Ćwieka Janowi Cieleiowi za pomaganie budować z tegoż chliwa y komory Zło: pięć drugie zaś pięć złotych maią się zostawać przy Woyciechu Ćwiece z tey racyi że iego żony ociec pomagał także budować tegoż chliwa y komory inne zaś pretensye które maią do siebie na które świadków nie postawili to wszystkie umarzaią Na co iako tym rozporządzeniem maią kontentować Znaki krzyża Świętego położyli Jan Cielej + Anna Cieleiówna + Woyciech Ćwiek + na tey komplanacyi za przyjaciół Znaki krzyża Świętego kładziemy Maciey Łapka + Jan Kępa + Antoni Tokarczyk + Maciey Jaroszkiewicz + Po przeczytaniu tego rozporządzenia Jan Cielej z córką nie kontentowali się.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Woyciech Bratkowski...""",
        "kwoty_podatki": "10 zł (5 zł + 5 zł z chliwa i komory)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "279",
        "pagina": "139v",
        "data_rok": "1748 (24–26 X)",
        "osoby_i_podmioty": "Wojciech Bratkowski (Uczciwy, towarzysz kunsztu szewskiego, protestant); Wojciech Michorek [Wojciech Michałek] (Uczciwy, obwiniony); Jan Cielej (Uczciwy, instygator/aktor); Jacenty (świadek); Maciej Cielej (syn Jana Cieleja, wzm.); Wojciech Cielej (nieboszczyk, wzm.); Anna Cielejówna (aktorka); Marcin Cielej (nieboszczyk, ojciec Anny, wzm.); Wojciech Ćwiek (pozwany); Szymon Szczygieł (nieboszczyk wuj, wzm.)",
        "kategoria": "Protestacja W. Bratkowskiego / Inkwizycja J. Cieleja / Spór spadkowy Cielejów z W. Ćwiekiem",
        "opis_sprawy": "Dokończenie protestacji towarzysza kunsztu szewskiego Wojciecha Bratkowskiego przeciw Wojciechowi Michorkowi o uderzenie w policzek i zniesławienie ('złodzieju zboyco cyganie z Urzędowa'); inkwizycja Jana Cieleja (świadek Jacenty zeznaje o rozmowie przy umierającym Wojciechu Cieleju na temat 70 dni orania Macieja Cieleja); początek wyroku w sprawie spadkowej Jana Cieleja, Anny Cielejówny i Wojciecha Ćwieka.",
        "transkrypcja": """139v.
Towarzysz kunsztu szewskiego Solennie z Wielkim żalem protestował się przeciw Ucciwemu Woyciechowi Michońkowi [Michorkowi] który zapomniawszy boiaźni Bożey bez dania okazyi protestantowi w policzek uderzył y publicznie mówił wy publikował ty złodzieiu zboyco cyganie z Urzędowa nie masz tu poczciwego tylko złodzieia wyświeceny na które uderzenie y publikowanie protestant ma świadectwo Oco iterum atque iterum protestant protestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi in Vigilia Sanctorum Simonis et Judae Apostolorum Proxima Anno Domini 1748.
W sprawie y Akcyi między Ucciwym Janem Cieleiem
Na Instancyją Ucciwego Jana Cieleia wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Jacenty który będąc proszony aby z Woyciechem Cieleiem bliskim śmierci będącym akta nabożne czytał tegoż Jacentego prosił Maciey Cielej syn Jana Cieleia ażeby przypomniał Woyciechowi Cieleiowi żem mu orał pługami swemi przez dni siedmdziesiąt iemne słowa iako mnie prosił przełożyłem na które słowa odpowiedział mi Nieboszczyk Woyciech Cielej że prawda że mi orał ale też y za to oranie tom iemu dobrze czynił.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Cieleiem Anną Cieleiówną panną córką Nieboszczyka Marcina Cieleia y Woyciechem Ćwiekiem Zięciem Nieboszczyka Woyciecha Cieleia po tychże Cieleiach Rodzicach została się Chałupa bez stodoły y Chlewów y kwatera pola na której ta Chałupa stoi, tymże trzema Braciom dostało się Sukcessyi ćwierć pola po Nieboszczyku Szymonie Szczygle Wuiu ich. Na teyże kwaterze gdzie Chałupa stoi postawił stodołę swym kosztem Jan Cielej Chlew zaś z komorą na teyże kwaterze postawił Nieboszczyk Marcin Cielej także swoim kosztem. W którey to Chałupie Nieboszczyk Woyciech Cielej mieszkał y chliwie y stodołę y te trzecie kwaterę pola przez lat kilkanaście zażywał. Przed W. Rokiem 1743 ożeniwszy się Maciey Cielej syn Jana Cieleia którego namówił Nieboszczyk Woyciech Cielej do siebie aby z nim w kupie mieszkał deklarując mu że...""",
        "kwoty_podatki": "70 dni orania",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "280",
        "pagina": "140",
        "data_rok": "1748 (26 X)",
        "osoby_i_podmioty": "Maciej Cielej (syn Jana Cieleja, oskarżyciel/przysięgający); Wojciech Cielej (nieboszczyk stryj, wzm.); Jan Cielej (aktor); Wojciech Ćwiek (pozwany, apelujący); Anna Cielejówna (aktorka); Zofia Rodzenkowa [Zofia Cielejowa] (matka Anny, wzm.); Imć Pan Komisarz (wzm.)",
        "kategoria": "Wyrok spadkowy Cielejów z W. Ćwiekiem (apelacja do Komisarza)",
        "opis_sprawy": "Dokończenie wyroku w sprawie Cielejów przeciw Wojciechowi Ćwiekowi: nakaz taksy chałupy (Wojciech Ćwiek ma oddać 2 części: jedną Janowi Cielejowi, drugą Annie Cielejównie), podział kwater w ćwierci Szczygłowskiej oraz nakaz przysięgi Macieja Cieleja na 50 dni orania (z 70 odcięto 20); Jan Cielej i Anna z matką Zofią przyjęli dekret, zaś Wojciech Ćwiek apelował do W. Imć Pana Komisarza.",
        "transkrypcja": """140.
będzie Chałupa którą upewniwszy się na Obietnicy stryia swego swoią Chałupę tenże Maciey Cielej przedał która się mu była dostała za żoną swoią y tamże u stryia swego mieszkając przez pięć lat orał stryiowi swemu Maciey Cielej dni siedmdziesiąt krom bron radet y zwożenia z pola do stodoły y Chałupę rozumiejąc że iego będzie nowym poszyciem poszył. Potym blisko przed śmiercią Woyciecha Cieleia ożenił się Woyciech Ćwieka z Jego Córką a za żywota swego żadnego rozporządzenia nie uczynił ani na piśmie ani ustnie przy sąsiadach powiadaiąc te słowa Nieboszczyk Woyciech Cielej że ia iuż Janowi Bratu swemu wszelką dyspozycyją uczyniłem y On wszystko będzie dysponował. Teraz tedy nie mogąc się w iedney Chałupie pogodzić Maciey Cielej z Woyciechem Ćwieką z Zięciem Nieboszczyka Woyciecha Cieleia który był najmłodszym Zaczyn Sąd między Stronami kontrowersyi przesłuchawszy takowe między niemi rozporządzenie czyni. Naprzód dwie części Woyciecha Cieleia którą postąpił Woyciechowi Ćwiekowi ma się dostać ta kwatera pola na którey Chałupa stoi a Chałupa do tey Chałupy iednego Oyca y Matki wszyscy trzey bracia należą, zaczyn ta Chałupa iść ma na taxę y co kolwiek otaxowana będzie powinien będzie Woyciech Ćwieka dwie części oddać iednę część Janowi Cieleiowi a drugą część Annie Marcina Cieleia córce trzecią zaś przy nim się zostawać powinna, Annie Marcina córce ma dostać kwatera pola w ćwierci Szczygłowskiey. Janowi y chlew z komorą który iey ociec zbudował ma iako swóy własny kiedy się podobać będzie ma wziąć, Janowi Cieleiowi ma się dostać druga kwatera w ćwierci Szczygłowskiey y stodoła którą zbudował to ią wolno zabrać kiedy zechce. Strony zaś Orania co Maciey Cielej podał do Sądu że orał dni siedmdziesiąt Nieboszczykowi Woyciechowi Cieleiowi Sąd tedy odcina 20 dni orania z tey racyi że mu mógł Nieboszczyk Woyciech Cielej czym innym nagrodzić Zaczyn ma przysiądz na pięćdziesiąt dni orania który Jurament ma wykonać w przyszłą środę a po wykonanym Juramencie ma mu Woyciech Ćwieka co instanci zapłacić. Inne zaś pretensye które do siebie maią te wszystkie Sąd umarza ponieważ między Bracią a bez dowodu działy się w Chałupie zaś maią zgodnie przez zimę siedzieć Woyciech Ćwieka z Maciejem Cieleiem Tym Urzędnym rozporządzeniem Jan Cielej y Anna Cieleiówna z Zofią Matką swoią kontentowali się Woyciech Ćwieka z Sąsiad z tym rozporządzeniem appellował do WIMCi Pana Kommissarza y Dobrodzieia.""",
        "kwoty_podatki": "50 dni orania (z 70 odcięto 20)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "281",
        "pagina": "140v",
        "data_rok": "1748 (12–14 XI)",
        "osoby_i_podmioty": "Paweł Biegay (Uczciwy, przedmieszczanin kraśnicki, ustępujący); Jadwiga Grzynconka [Jadwiga Grzymkówna] (zmarła żona Pawła, wzm.); Maryna Rzadkowska (siostra Jadwigi, wzm.); Jakub Rzadkowski (nabywca kwatery); Sebastyan Jurgurski [Ingurski?] (właściciel kontusza); Mortek Abramowicz (Niewierny, wierzyciel zastawny); Antoni Zaniecki (Uczciwy, zbywca); Katarzyna Zaniecka (żona Antoniego, zbywczyni); Ukalowski (quondam, wzm.); Mosiek Itorszkowicz [Mosiek Herszkowicz] (Niewierny, nabywca); Dobra Mośkowa (żona Mośka, nabywczyni); Szymon Marszałek (Sławetny, Wójt Kraśnicki, urzędnik); Szymon Szankiewicz (Burmistrz); Grzegorz Pilaszkiewicz (Burmistrz); Maciej Latoszowicz (Ławnik); Andrzej Sadowski (Pisarz)",
        "kategoria": "Ustąpienie dożywocia (P. Biegay, 6 zł na Mszę) / Taksa kontusza (10 zł) / Intromisja placu na Zarytkach (30 zł)",
        "opis_sprawy": "Dobrowolne ustąpienie dożywocia przez Pawła Biegaja (wdowca po Jadwidze Grzynconce, siostrze Maryny Rzadkowskiej) na kwaterze na Górach na rzecz Jakuba Rzadkowskiego (6 zł przeznaczone na Mszę św.); taksa podziurawionego kontusza Sebastyana Jurgurskiego zastawionego u Mortka Abramowicza na 10 zł; początek intromisji Mośka Itorszkowicza i żony jego Dobry na plac pusty na Zarytkach zwany quondam Ukalowski kupiony od Antoniego i Katarzyny Zanieckich za 30 zł (wobec wójta Sz. Marszałka, burmistrzów Sz. Szankiewicza i G. Pilaszkiewicza, ławnika M. Latoszowicza i pisarza A. Sadowskiego).",
        "transkrypcja": """140v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sancti Martini Episcopi Proxima Anno Domini 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Paweł Biegay Przedmieszczanin Kraśnicki który ożeniwszy się z Jadwigą Grzynconką siostrą rodzoną Maryny Rzadkowskiey którym to siostrom dwiema dostała się w Sukcessyi po ich Rodzicach ćwierć pola na Górach leżąca, temuż pomienionemu Pawłowi Biegaiowi pomarłszy Żona y dzieci które miał spłodzone a lubo by mu należała dożywotnie trzymać kwaterę pola ale dobrowolnie ustępuie swego dożywocia na teyże kwaterze y puszcza ią Jakubowi Rzadkowskiemu z tym wyrazem iż się iuż żaden z Sukcessorów do niczego Pawła Biegaia nigdy nie powinien będzie interessować do tey kwatery y z tych Złotych sześciu które byli przyjaciele nakazali na Mszę św: dać kwituie gdyż iak prędko ich odebrał tako zaraz y dat ich na Mszę św: Na co iako pisać nieumiejętny swą ręką własną Znak krzyża Świętego położył Paweł Biegay +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sancti Martini Episcopi Proxima Anno 1748.
Taxa Kontusza Klamorantowego dużo przechodzonego y podziurawionego na plecach y na ramieniu Mysiami ziasionego dziur dwie y na łokciu dziur kilka ten Kontusz otaxowany iest Zło: dziesięć y w kilku mieyscach poplamiony ten Kontusz iest Sebastyana Jurgurskiego a zastawny u Niewiernego Mortka Abramowicza.
Sub Eodem Actu.
Intromissya na Plac pusty w Zarytkach leżący nazwany quondam Ukalowski któren przedał Ucciwy Antoni Zaniecki y Katarzyna Małżonka iego Niewiernemu Mośkowi Itorszkowiczowi y Dobrze Małżonce iego za Summę Złotych trzydzieści na którey Intromissyi byli Sław: Szymon Marszałek Wóyt, Szymon Szankiewicz, Grzegorz Pilaszkiewicz Bur:, Maciey Latoszowicz Ław:, Andrzej Sa...""",
        "kwoty_podatki": "6 zł (na Mszę św.); 10 zł (taksa kontusza); 30 zł (plac na Zarytkach)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "282",
        "pagina": "141",
        "data_rok": "1748 (14–16 XI)",
        "osoby_i_podmioty": "Andrzej Sadowski (Pisarz); Jędrzej Surowiak (Opatrzny, Sługa Miejski); Imć Pan Komisarz (wzm.); Jan Cielej (kompromisujący); Maciej Cielej (syn Jana, kompromisujący); Wojciech Ćwiek (kompromisujący); Zofia Rodzenkowa [Zofia Cielejowa] (wdowa po Marcinie Cieleju, kompromisująca); Marcin Cielej (nieboszczyk, wzm.); Wojciech Cielej (nieboszczyk, wzm.)",
        "kategoria": "Zakończenie intromisji / Zapis kompromisarski i podział Cielejów z W. Ćwiekiem (30 zł chałupa)",
        "opis_sprawy": "Dokończenie intromisji placu na Zarytkach przez sługę miejskiego Jędrzeja Surowiaka; zapis kompromisarski z 16 XI 1748 r. między Janem i Maciejem Cielejami, Wojciechem Ćwiekiem oraz Zofią Rodzenkową (wdową po Marcinie Cieleju) przed 5 przyjaciółmi (podpisy krzyżami '+'); początek orzeczenia kompromisarskiego (taksa chałupy na 30 zł, spłata po 10 zł i 5 zł, stodoła dla Jana Cieleja, chlew z komorą dla Zofii).",
        "transkrypcja": """141.
dowski którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę Mieyskiego pod Zieloną rózgą oddali.
Działo się Dnia 16 Novembris 1748 Roku Iż według Skryptu WIMci Pana Kommissarza Dnia 2 Novembris 1748 Roku do Urzędu pisanego ażeby Jan Cielej z Synem Swoim y Woyciech Ćwieka wzięli sobie po dwóch przyjaciół y piątego na Sąd Kompromisarski którzy to pomienieni Jan Cielej y Woyciech Ćwieka czyniąc zadosyć według tego Skryptu to cokolwiek uznaią y przysądzą niżej wyrażeni Kompromisanci bez żadney appellacyi tym się kontentować będziemy powinni na co dla lepszey wiary iako pisać nie umiejętni swemi rękami kładziemy Znaki Krzyża Świętego Jan Cielej + Woyciech Ćwieka + Maciey Cielej + Zofia Rodzenkowa +.
Na Instancyją pomienionych Jana Cieleia Macieia syna iego Woyciecha Ćwieki y Zofii Rodzenkowey primi voti Marcina Cieleia Małżonki my niżej na podpisach naszych Kompromisanci wyrażeni na grunt kondescendowawszy takowe między niemi czynimy rozporządzenie Naprzód Chałupę otaxowaliśmy Złotych trzydzieści do którey trzech braci należeli do którey czyniemy naybliższym Woyciecha Ćwiekę z którey ma spłacić Janowi Cieleiowi Złotych dziesięć z tey racyi że poszycie dał na teyże Chałupie, Tenże Woyciech Ćwieka lubo by powinien z tey Chałupy dać Zofii która była za Marcinem Cieleiem po którym się została córka druga Złotych dziesięć ale uważając że Nieboszczykowi Woyciechowi Cieleiowi Nieboszczykowi Marcinowi pomagał budować chlewa y komory więc za to budowanie wytrącamy Złotych pięć, a drugie pięć Złotych ma iey oddać Sukcessyi z Chałupy, Janowi Cieleiowi ma się dostać Stodoła którą swoim kosztem postawił więc ią iako swoią własną wziąć wolno, także y chlew z komorą Zofia primi voti Marcina Cieleia Małżonka ma wziąć iako swóy własny ponieważ iey Mąż budował...""",
        "kwoty_podatki": "30 zł (chałupa: 10 zł + 5 zł)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "283",
        "pagina": "141v",
        "data_rok": "1748 (16 XI – 7 XII)",
        "osoby_i_podmioty": "Wojciech Ćwiek (kompromisujący); Zofia Rodzenkowa (kompromisująca); Anna Cielejówna (córka Zofii, wzm.); Jan Cielej (kompromisujący); Maciej Cielej (kompromisujący); Augustyn Piotrowczyk (kompromisarz); Mikołaj Biegay (kompromisarz); Jan Morel (kompromisarz); Mikołaj Nowak (kompromisarz); Bartłomiej Rzadkowski (kompromisarz); Wojciech Koza (kompromisarz); Maciej Łyssak (Uczciwy, aktor); Katarzyna Adamowa Tokarczykowa (Uczciwa, pozwana)",
        "kategoria": "Dokończenie kompromisu Cielejów (25 zł + 5 zł) / Spór M. Łyssaka z K. Tokarczykową o ćwierć Starobratowską",
        "opis_sprawy": "Dokończenie kompromisu z 16 XI 1748 r. (Wojciech Ćwiek ma zapłacić Maciejowi Cielejowi 15 zł za oranie i razem 25 zł na św. Wojciech 1749 r., Annie zaś 5 zł na Trzech Króli; podpisy krzyżami 6 kompromisarzy); sprawa z 7 XII 1748 r. między Maciejem Łyssakiem a Katarzyną Adamową Tokarczykową o ćwierć Starobratowską na Zarzeczu i zarzut nieprawego pochodzenia (nakaz przedstawienia dowodów dziadowizny i wywodu urodzenia).",
        "transkrypcja": """141v.
Temuż pomienionemu Woyciechowi Ćwiece ma się dostać kwatera na którey Chałupa stoi, Zofii z Anną Córką iey ma się dostać kwatera pierwsza Szczygłowska, Janowi Cieleiowi ma się dostać druga kwatera Szczygłowska. Za Oranie zaś dni pięćdziesiąt co miał Urzędnym Dekretem nakazano aby był Maciey Cielej przysiągł ale unikając Obrazy Pana Boga naszym Sądem Kompromisarskim nakazujemy ażeby Woyciech Ćwieka dał Maciejowi Cieleiowi Złotych piętnaście, ich wszystkich pieniędzy należy się Maciejowi Cieleiowi oddać Zło: 25 które maią oddane bydz na Święty Woyciech w przyszłym da Bóg Roku 1749 Annie zaś pięć Złotych maią bydz oddane na Świętych Trzech Królów Inne pretensye które maią do siebie te wszystkie umarzamy, A w Chałupie y Stodole przez zimę zgodnie Woyciech Ćwieka z Maciejem Cieleiem aby siedzieli Na tym Kompromissie będący pisać nieumiejętni swemi rękami kładziemy Znaki Krzyża Świętego Augustyn Piotrowczyk + Mikołay Biegay + Jan Morel + Mikołay Nowak + Bartłomiey Rzadkowski + Woyciech Koza +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi in Vigilia Immaculatae Conceptionis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
W sprawie y Akcyi między Ucciwym Maciejem Łyssakiem Aktorem A Pozwaną Adamową Tokarczykową oto ratione ćwierci Starobratowskiey na Przedmieściu Zarzeczu leżącey o którą się upomina Aktor iako o swą babiczną teyże Pozwaney Aktor zadaie że iest nie prawego łoża alias bękartka Sąd między Stronami sprawy wyrozumiawszy nakazuie tak Aktorowi aby się starał o dobry dowód iako ta ćwierć iest Dziadowizna iako to y Pozwaney aby się starała o wywód iako nie iest bękartka z których dowodów y wywodów maią stanąć w przyszłą środę pod temi Terminami Pozwana ma stanąć bez Pozwu.""",
        "kwoty_podatki": "15 zł + 25 zł (M. Cielej); 5 zł (Anna Cielejówna)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "284",
        "pagina": "142",
        "data_rok": "1748 (11 XII)",
        "osoby_i_podmioty": "Wojciech Kępka [Wojciech Kępa] (Uczciwy, aktor); Grzegorz Rycerz (Uczciwy, pozwany); Katarzyna Tokarczykowa (instygatorka); Wojciech Wardęga (Uczciwy, świadek); Maciej Łyssak (Uczciwy, aktor)",
        "kategoria": "Wyrok o zasługi i sukmanę (14 zł) / Inkwizycja K. Tokarczykowej / Nakaz taksy ćwierci Starobratowskiej",
        "opis_sprawy": "Wyrok w sprawie Wojciecha Kępki przeciw Grzegorzowi Rycerzowi o zasługi, sukmanę (14 zł w dwóch ratach po 7 zł), 3 kopy zboża, buty i płótno konopne; inkwizycja Katarzyny Tokarczykowej (świadek Wojciech Wardęga); nakaz sądu w sprawie Macieja Łyssaka o wcześniejsze otaksowanie ćwierci Starobratowskiej przez sąsiadów.",
        "transkrypcja": """142.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Immaculatae Conceptionis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
W sprawie y Akcyi między Ucciwym Woyciechem Kępką Aktorem A Pozwanym Ucciwym Grzegorzem Rycerzem oto ratione zasługi y obiecanku y płótna iako pretenduie Aktor żem się zgodził na sukmanę a Pozwany nie przyznaie aby się godził na sukmanę tylko że sukmanę abym dał Zło: 10 com już wydał Złotych 10 a Aktor nie przyznaie tylko Zło: ośm o dwa Zło: sprzeczka item Aktor powiada że Aktor żem się zgodził na trzy kopy zboża a Pozwany nie przyznaie żem tylko dwie obiecał którego zboża nic nie brał item Aktor powiada że mi obiecał butów dwoie, a Pozwany powiada żem tylko iedne buty obiecał Sąd między Stronami sprawy wyrozumiawszy nakazuie aby Pozwany Aktorowi za onego dopłacenie do sukmany oddał Zło: 14 to iest teraz co instanci Zło: siedm drugie zaś Zło: siedm ma oddać po Jarmarku Kraśnickim na SSS Trzech Królów w Roku przyszłym 1749 także y płótno według umowy aby oddał to iest na koszul długi czworo krom konopnego.
Sub Eodem Actu.
Na Instancyją Katarzyny Tokarczykowey wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Woyciech Wardęga zeznał że lubo cna Matka Katarzyny Tokarczykowey ożeniła się ale przed ślubem iey Matka obciążona.
Sub Eodem Actu.
W sprawie tey którą wniósł przed Sąd Ucciwy Maciey Łyssak ratione ćwierci Starobratowskiey którą ćwierć Sąd nakazuie aby pierwey była otaxowana przez sąsiadów z tej ćwierci dobrze wiadomych y z tą taxą aby do Sądu ci sąsiedzi do opowiedzenia za iaką Summę będzie otaxowana przychodzili.""",
        "kwoty_podatki": "14 zł (7 zł + 7 zł, Kępka vs Rycerz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "285",
        "pagina": "142v",
        "data_rok": "1748 (11 XII)",
        "osoby_i_podmioty": "Jan Cielej (Uczciwy, taksator/przyjaciel); Tomasz Rachoń (Uczciwy, taksator/przyjaciel); Augustyn Piotrowczyk (Uczciwy, taksator/przyjaciel); Grzegorz Jazdzyk (Uczciwy, taksator/przyjaciel); Katarzyna Tokarczykowa Wdowa (Uczciwa, ugodzona); Maciej Łyssak (Uczciwy, ugodzony)",
        "kategoria": "Taksa ćwierci Starobratowskiej (35 zł) / Ugoda K. Tokarczykowej z M. Łyssakiem (19 zł + 9 zł)",
        "opis_sprawy": "Taksa ćwierci Starobratowskiej na Zarzeczu przez 4 sąsiadów (Jan Cielej, Tomasz Rachoń, Augustyn Piotrowczyk, Grzegorz Jazdzyk): 14 staje niezarosłych i 20 zarosłych oszacowanych na 35 zł; ugoda przyjacielska między Katarzyną Tokarczykową Wdową a Maciejem Łyssakiem (z jednej linii, zrzeczenie się pretensji do ćwierci za 19 zł zaraz i 9 zł na św. Michała Archanioła w 1749 r.; podpisy krzyżami '+').",
        "transkrypcja": """142v.
Taxa ćwierci Starobratowskiey na teyże taxie byli z Strony Katarzyny Ucciwi Jan Cielej y Tomasz Rachoń z Strony zaś Macieia Łyssaka byli Ucciwi Augustyn Piotrowczyk y Grzegorz Jazdzyk którzy ćwierć otaxowali ex quo że korycizny idzie y doty wciąg pokrywaty siedmiorgiem staiek ćwierćnich y zarosła tylko z tych niezarosłych staiek 14 zarosłych 20 kromo wyrywy y cłowo Zło: Trzydzieści pięć a do tego na teyże ćwierci kilkadziesiąt Lat iak nawozu nie postat.
Sub Eodem Actu.
Między Ucciwą Katarzyną Tokarczykową Wdową z iedney y między Ucciwym Maciejem Łyssakiem z drugiey Strony stanęła przyiacielska ugoda w niżej opisany sposób Iż będąc pomienieni tak Katarzyna Tokarczykowa iako y Maciey Łyssak bliscy sobie pokrewni gdyż z iedney linii wyszli Matce któremu przypadła Testamentem ćwierć Starobratowska na Przedmieściu Zarzeczu leżąca którey ćwierci nie chciała Matka Macieia Łyssaka gdyż miała gruntów dosyć teraz tedy Maciey Łyssak niemaiąc gruntu takowego na którem by się mógł budować zaczyn o sukcessyją Matki swoiey na te ćwierć upominał się. Co obiedwie Strony wyżey wyrażone wzięli sobie na ugodę po dwóch przyjaciół niżej wyrażonych których ugodzili y obiedwie Strony tą ugodą kontentowały się. Więc według tey ugody przyiacielskiey ma oddać Maciey Łyssak Katarzynie Tokarczykowey Złotych dziewiętnaście w niedzielę przyszłą Złotych dziesięć a dziewięć Złotych ma iey oddać w przyszłym Roku 1749 w Święto Świętego Michała Archanioła nazaiutrz Na co iako się dobrowolnie ta Ugoda stanęła tak Strony iako y przyjaciele będący na tey ugodzie iako pisać nieumiejętni swemi rękami własnemi Znaki krzyża Świętego położyli Katarzyna Tokarczykowa + Maciey Łyssak + Augustyn Piotrowczyk + Tomasz Rachoń + Jan Cielej + Grzegorz Jazdzyk +.""",
        "kwoty_podatki": "35 zł (taksa ćwierci); 19 zł + 9 zł (ugoda Łyssak – Tokarczykowa)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "286",
        "pagina": "143",
        "data_rok": "1748 (8 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający, zabójca ze Stróży); Jankiel Manuszewicz (Niewierny, Arendarz Stróżski, zabity, wzm.); Chełfasz (Niewierny, Żyd, wzm.); Arendarzowa Stróżska (żona Jankiela, wzm.)",
        "kategoria": "Akta kryminalne procesu P. Oszkapa: Konfessata dobrowolna z 8 II 1748 r.",
        "opis_sprawy": "Początek wpisanej na końcu księgi pełnej dokumentacji procesu kryminalnego Pawła Oszkapka ze Stróży o zabójstwo arendarza Jankiela Manuszewicza (konfessata z 8 II 1748 r. — początek zeznań o długach gorzałczanych, miodzie u Żyda Chełfasza i egzekucji).",
        "transkrypcja": """143.
Działo się w Kraśniku Dnia Czwartkowego po Święcie Świętey Agathy Panny y Męczenniczki Roku Pańskiego 1748.
Konfessata dobrowolna Pawła Oszkapka z Stróży z iakiey przyczyny zabił Jankla Manuszewicza Arendarza Stróżskiego któren takowe słowa wyznał żem przyszedł do Arendy y wziąłem pół garca gorzałki na stół bo na Oyca żoninego niechciał dać, potym Ociec mówił Arendarzowi aby tę gorzałkę przelał na byka a On niechciał, potym kazał Ociec wziąć na mnie gorzałki kwaterek dwie, potym ia wypiłem pięć a napisał Arendarz dziewięć, potym do czterech kwaterek przypisał mi iednę, nierachując ze mną postawił mi exekucyją iam poszedł do niego do rachunku koniecznie chciał aby oddać a iam na ten czas gro: nie miał, y prosiłem się do żniwego zatem mu obiecał kosić dzień, a On sobie napisał dwa dni, y odrobiłem dwa dni kosy do tego koszenia należało mi się czworo naczynia a On mi nie wytryił tylko iedno, potym dałem mu korzec owsa, a o resztę prosiłem się potym miałem garnek miodu, a nabyłem u Chełfasza Żyda pieniędzy y ten miód zaniosłem do tegoż Chełfasza zań wziąłem Zło: ośm, potym Ociec wymierzał tymże garkiem Arendarzowi beczkę miodu, y on z tey racyi wziął gniew żem tego garnka miodu nie zaniósł do niego, a drugie że Ociec tym garkiem wymierzał w beczkę iemu, któren garnek Arendarzowi zdał się bydź drogi, y tak mówił że to wszystko ze mnie że ia Oyca namawiam. Potym była exekucyja po wsi za długi, ani nigdy nie stanęli tylko u mnie, choć byli w niektórych chałupach y po Złotych Dwadzieścia winni, potym poszedłem się prosić aby mi exekucyją na noc zelżył, a On niechciał do mnie y gęby otworzyć tylko się sama odezwała w szatach nie ziedzą y z nogami, tom ia musiał exekucyi dawać trunek y masło kupować na wieczerzą y na śniadanie, to mnie kosztowało trzy Złote od sześciu Złotych exekucyi y kosy, potym poszedłem do Miasta y postarałem się o Złotych dwa reszty y oddałem Arendarzowi, potym sprzeczaliśmy się z Arendarzem strony kosy, y zaraz powiedziałem mu że się iuż więcey u ciebie borgować nie będę, sama Arendarka na ten czas zbeształa mnie y powiedziała mi że ty nie gorzałkę pijesz ale krew moię y kazała mi gdzie chcesz to się borguy. Potym w święto przyszedłem po piwo tak mi zaraz Arendarz wymawiał żeś się odzekał...""",
        "kwoty_podatki": "8 zł (miód); 20 zł (długi); 3 zł / 6 zł / 2 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "287",
        "pagina": "143v",
        "data_rok": "1748 (8 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający, zabójca); Jankiel Manuszewicz (Arendarz Stróżski, zabity, wzm.); Pan Łoziński (Gubernator/Podstarości we dworze, wzm.); Szymek Kowal (kowal ze Stróży, wzm.)",
        "kategoria": "Konfessata P. Oszkapa z 8 II 1748 r. (ciąg dalszy: skarga u P. Łozińskiego i zasadzka)",
        "opis_sprawy": "Ciąg dalszy pierwszej konfessaty Pawła Oszkapa z 8 II 1748 r.: wymienia z nazwiska Pana Łozińskiego we dworze (u którego złożył bity szóstak) oraz Szymka Kowala i opisuje przygotowanie zasadzki z rusznicą przy gościńcu.",
        "transkrypcja": """143v.
u mnie brać y iam się odzekał tobie dać, dopierosz wymawiał mi oto gorzałki żeś brał w mieście a iam nie brał, dopiero mnie straszył mówiąc że iak ia ciebie kiedy zdybię z gorzałką to ia się nie będę kontentował grzywnami, ale tako będziesz zbity aż ci płatki polecą z Starey pani, y iam mu zaraz wymawiał tę exekucyją. Jak mi Żona zachorowała wziąłem gorzałki w mieście za groszy dziesięć, y idący z Miasta a On do Miasta iechał y spotkał mnie zaraz przed Ulicą y zaraz mi wziął tę gorzałkę, iam go prosił o nię aby mi oddał a On niechciał oddać ieno poszedł na łąki znowu trząsł tę białogłowę która niosła dziecię od Chrztu, iam poszedł powtórnie prosiłem go aby mi wrócił gorzałkę mówiąc do niego bo iak mi gorzałki nie oddasz to cię ubiję, y potym klęknąłem y rzekłem te słowa iak Pana Boga boię że cię zabiję, potym przyszedłem do Izby y wyniosłem w pole rusznicę, y wyniosłszy w pole rusznicę wróciłem się, y wziąłem siekierę y kazał mi Ociec iść do Dwora na skargę, iam też poszedł do Pana Łozińskiego aby mi sprawiedliwość uczynił, co mi sprawiedliwości nie uczynił ale mi kazał czekać do iutra, położyłem Szóstak bity, y rzekłem że ia do iutra czekać nie będę ale sobie dziś uczynię, y we Dworze zapaśną miałem siekierę, potym poszedłem ze Dwora do Szymka Kowala nabywać kulę, ale mi iey nie dał, potym poszedłem y wziąłem z stodoły sukmanę y worek a Ociec wyszedł za mną, iam Oyca nie słuchał poszedłem prosto w pole y stanąłem w tarninie wedle gościńca, y stanąwszy wychędożyłem sobie rusznicę y potym nabiłem fleyłuchem, tego nie pamiętam bom był pijany że tam mogło bydź które ziarno w tym fleyłuchu, niedługim czasem jedzie z Miasta Arendarz iam stanął przy gościńcu, dopiero mu mówię odday mi tę gorzałkę a On do mnie nic nie mówił co y powtórnie rzekłem odday...""",
        "kwoty_podatki": "10 gr (gorzałka); 1 szóstak bity (opłata P. Łozińskiemu)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "288",
        "pagina": "144",
        "data_rok": "1748 (8–9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający, lat ok. 30); Maciej Oszkap (ojciec Pawła, wzm.); Wawrzyniec Dyak (teść Pawła, bartnik, wzm.); Jankiel Manuszewicz (Arendarz Stróżski, zabity, wzm.); Żyd służący (wzm.)",
        "kategoria": "Druga konfessata P. Oszkapa (9 II 1748 r.): dane biograficzne i przebieg zbrodni",
        "opis_sprawy": "Zakończenie pierwszej konfessaty z 8 II 1748 r. oraz druga dobrowolna konfessata (Libera Confessata Secunda Vice) z 9 II 1748 r.: Paweł Oszkapek ze Stróży (ok. 30 lat, syn Macieja Oszkapka, żonaty od 3 lat, 1 synek, bartnik przy teściu Wawrzyńcu Dyaku) zeznaje początek zajścia w karczmie i na drodze.",
        "transkrypcja": """144.
mi gorzałkę bo w cię strzelę, potym... y strzeliłem w niego wystrzeliwszy począłem uciekać a On za mną iak gonił uderzył mnie pięścią iamo upadł na ziemię iako na mnie wlazł tak mnie bił kolanami ku ziemi iam go chciał z siebie zwalić a drugi Żyd nie dał począłem się mu prosić a On odpowiedział tyle będzie życia twego pode mną, za tym słowem miałem nożyczek w kieszeni y dobywszy y kolnąłem Miernika w nogę aby cokolwiek zfolgowali, potym iako On ze mnie zleźć niechciał iamo go też po rękach pokłuł iakem po rękach pokłuł y zlazł ze mnie, ia potym z nożyczyną ku niego y począł się prosić y dałem mu pokój iam poszedł w pole a On poszedł gościńcem.
Potym był pytany ieżeli kiedy po tey Akcyi był u żony odpowiedział żem y razu nie był.
Działo się w Urzędzie zobopólnym Wóytowskim Radzieckim y Ławniczym Kraśnickim Die 9 Februarii Anno Domini 1748.
Libera Confessata Laboriosi Pauli Oszkap Homicidii Inculpati Secunda Vice.
Ja Paweł Oszkapek ze Stróży Poddany rodem, mam lat koło 30, mam jeszcze Oyca Macieia Oszkapka ożeniłem się w Stróży iuż trzeci Rok temu Żona żyie y Chłopiec ieden, bawiłem się bartnikowstwem siedząc przy Oycu Żony moiey Wawrzyńcu Dyaku, pobrawszy się z Żoną robiłem... Początek tego zabicia Arendarza takowy, iakem się pobrał z Żoną posłał Ociec Żony moiey iako w Rok po Wódkę do Jankiela Manuszewicza Arendarza Stróżskiego, tedy mi kredytować niechciał, aż na mnie dał mi pięć kwaterek drugi raz 4, a On zaraz przypisał 5 potym mi postawił Exekucyją za ten trunek, ia się go poszedłem prosić, obiecałem mu dwa dni za poatakowe kosić, potym porachowaliśmy się z sobą uczynił do dwunastu gro: y z przypisanemi gr: 6. Na to dałem mu barca korzec za zł: 4 reszty mu należało gr: 12. Miałem znowu Miodu garnek przedałem go Żydowi Kraśnickiemu, On się dowiedział o tym, y zaraz mi Exekucyją powtórnie postawił o tę flaszę, ia go poszedłem prosić przyniósłszy 19 gr chcąc co bo od kosy potrącić Czworo naczynia. Sama Arendarka poczęła mię...""",
        "kwoty_podatki": "4 zł (owies); 19 gr",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "289",
        "pagina": "144v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający); Jankiel Manuszewicz (zabity, wzm.); Eliasz (Żyd w Kraśniku, wzm.); Pan Łoziński (we dworze, wzm.); Szymek Kowal (wzm.)",
        "kategoria": "Druga konfessata P. Oszkapa (ciąg dalszy: chrzciny, skarga u P. Łozińskiego i zasadzka)",
        "opis_sprawy": "Ciąg dalszy drugiej konfessaty Pawła Oszkapa z 9 II 1748 r. (zakup wódki u Eliasza w Kraśniku po chrzcie dziecka, odebranie wódki przez arendarza, skarga u Pana Łozińskiego we dworze, wizyta u kowala po kulę, zasadzka w tarninie).",
        "transkrypcja": """144v.
wazać y powiedziała szukay sobie gdzie chcesz kredytu ia też rzekł to co bydź będzie prosił y przeszło to się skromnie. Na Gody poszedłem do niego po piwo, ale on Ochmir nie wiemy się wyrzekali bywać u siebie, y zaraz mi wspomniał gorzałkę gdziebym ią brać miał na Książku, y powiedział iak cię kiedy złapię z gorzałką, to cię grzywnami podaruię, ale ci płatki z pośladku polecą, ia odpowiedział nie gadaj Arendarzu, bo bym ia cię mógł podarować, y począłem mu wymawiać dawną Exekucyją y krzywdy zaś żonka iłego po Bożym Narodzeniu wziąłem u niego w Stróży gorzałki kwartę y piwa 2 garcy. Na zaiutrz poiachałem ze Stróży do Kraśnika dla Chrztu komów wziąłem w Kraśniku po Chrzcie dała mi kuma z 10 za to wziąłem wódki u Eliasza w Kraśniku y poszliśmy do Dom piechotą przychodzę przed Dom, a Arendarz pędzi za mną przeciwko mnie wozem, y zaraz z siodłany począł mię kurdować, y wyciągnął z Zapazuchy tę wódkę z bałaganami, potym poszedł byłem ia y z Żoną y z kumą ią trząść, a ona tylko Dziecię niosła, ia zabiegł drogę y wziąłem za konie mówiąc pobłaznował, iak mi tey wódki nie oddasz to ia cię dziś zabiję było iuż nad zachodem Słońca, a on poszedł piechotą zaraz puścił konia y poiechali do Kraśnika, ia poszedłszy do Domu rozgniewany wziąłem fuzję mówiąc iuż też mię tu nie zobaczycie wyniosłem ią w pole, Ociec Żony widząc mię pijanego y rozgniewanego Mówił mi niebądź szalony pódź do Dworu na skargę, ia też wróciwszy Siekierę za pas poszedłem do Dworu do Pana Łozińskiego dałem Szóstak bity y prosiłem o sprawiedliwość z Arendarza, ten do Jutra odłożył tę sprawę, a ia odchodząc mówiłem do samey Jegomości kiedy mi Imć nie zrobi sprawiedliwości to ia sobie sam zrobię, ale tego nie słyszał Pan Imć Łoziński, idąc ze Dworu wstąpiłem do Kowala prosiłem o kulę, ale niechciał dać, ia z Domu wziąwszy Sukmanę poszedłem w pole a Ociec Żony nocy wołał abym się wrócił, a ia powiedziałem iż mię tu będziecie widzieć poszedłem po zachodzie słońca w pole udawszy się zeszedłem znowu na Gościniec w tarninę y siedziałem ze dwie godzin w noc, przechędożywszy fuzję nabitą gałganem, a w gałganie niewiem co było czyli kula czyli śrucik, bo iestem był pijany, dwie godzin ze było ciemno, tym czasem nadjeżdża Arendarz z Miernikiem iam rzekł Stój P. Arendarzu odday mi gorzałkę on stanął nic nie mówiący skoczył z wozu do mnie..., a ia z rusznicy do niego strzeliłem y nie maryłem łuca, a on skoczył za mną y zaraz mię w gębę uderzył...""",
        "kwoty_podatki": "1 szóstak bity (P. Łozińskiemu)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "290",
        "pagina": "145",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający); Jankiel Manuszewicz (zabity, wzm.); Żydek służący (wzm.); Wichna Manuszewiczowa (Niewierna, wdowa po Jankielu, delatorka); Szymon Herszkowicz (Syndyk Kraśnicki, asystujący, wzm.); Józef Oszkapek (ojciec Pawła, wzm.)",
        "kategoria": "Trzecia konfessata P. Oszkapa (9 II 1748 r.) / Początek sentencji w sprawie W. Manuszewiczowej",
        "opis_sprawy": "Zakończenie drugiej konfessaty Pawła Oszkapa (walka z arendarzem i jego Żydkiem, ucieczka i ukrywanie się przez rok w Górach aż do pojmania w konopiach); trzecia konfessata po południu (Ad Tertia Libera Confessata: kawałek śruby/świnki cynowej zamiast kuli); początek wyroku między Niewierną Wichną Manuszewiczową wdową po Jankielu Manuszewiczu (w asystencji Szymona Herszkowicza) a Pawłem Oszkapem.",
        "transkrypcja": """145.
uderzył y o ziemię rzuciwszy z wierzchu nasiadł y kolanami stłukł żem się ruszyć z pod niego niemógł, tym czasem on Siekierę namacawszy za pasem wyrwał y rzucił na Bok, ia miałem Nożyczynę y pchnąłem w Nogę Żydka który był z Arendarzem y niedał mi go z siebie zepchnąć, a Arendarz wołał iuż tu mego życia koniec, iak kolnąłem Żydka prawie odskoczył, potym Arendarza w rękę pchnąłem raz y drugi przecie mię popuścił ia mu koło szyi pociągłem ze mną y zlazł z niego on w słupie on się począł prosić y dałem mu pokój, iakem go puścił on pojechał do Stróży, a ia w pole poszedłem y niebyłem przez cały Rok u Żony, aż mię teraz przywieziono złapawszy w konopiach, więcey nieznam się do żadnego występku.
Tandem Horis Pomeridianis.
Tenże Paweł Oszkapek 3tio raz z Karceru wyprowadzony Ad Tertia Libera Confessata examinowany.
Jakem był pytany dnia wczorayszego y powtórnie dnia dzisieyszego, tak wszystko prawdziwie co się stało y iak się działo zeznałem y powiedziałem, y choćby y na Tortury poszedł więcey nie powiem iakem powiedział że mię nikt na to zabić nie namawiał y nie był nikt ze mną z Kraśnika ani na ludzi infestował po drodze idących przechodził jeden piechotą alem mu nic nie mówił, iachał znowu ktoś wozem do Miasta niemam go nie zaczepiał, co prawda żem po nocy nabijał Strzelbę, y nie uważałem co w chustce było, czy kulka, czy zaś kość gwintów miała w sobie wiozłem nasyłkę świniełkę moię własną, którąm był kupił ieszcze w Modrzaniu, y rykiem raz strzelił, a potym iak mię kołakami począł bić nasiadłszy, ia dobywszy nożyczynę kolnąłem go w Rękę ze dwa razy iak mię puścił kolnąłem go znowu podobno w głowę dwa razy więcey nie powiem bom więcey nie uczynił złego y tegoż potym żałował że mię nieszczęście do tego przyprowadziło Zeznał.
Między Niewierną Wichną Manuszewiczową niegdy Niewiernego Jankiela Manuszewicza Arendarza Klucza Kraśnickiego i Stróżskiego pozostałą Wdową w Asystencyi Niewiernego Szymona Herszkowicza Syndyka Kraśnickiego Delatorką Męża swego zabitego z iedney, a Pawłem Oszkapem o Zabicie tegoż Manuszewicza Obwinionym do Sądu Mieysc z Carceribus wyprowadzonym z drugiey Strony. Sąd Ninieyszy...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "291",
        "pagina": "145v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Wichna Manuszewiczowa (delatorka); Paweł Oszkap (obwiniony); Maryanna Oszkapowa (żona Pawła, zeznająca); Anna Oszkapowa (matka Pawła, zeznająca); Wawrzyniec Dyak (bartnik, ojciec Maryanny Oszkapowej, zeznający); Jankiel Manuszewicz (zabity, wzm.)",
        "kategoria": "Dekret przedwstępny (inkwizycja) / Zeznania Maryanny Oszkapowej, Anny Oszkapowej i Wawrzyńca Dyaka",
        "opis_sprawy": "Dekret przedwstępny sądu miejskiego nakazujący wysłuchanie inkwizycji ze świadkami obu stron w sprawie zabójstwa J. Manuszewicza; zeznania (Examen) żony oskarżonego Maryanny Oszkapowej (3 lata małżeństwa, 1 synek, rok nieobecności męża), matki Anny Oszkapowej (wiek syna ok. 20 lat) oraz teścia Wawrzyńca Dyaka bartnika (początek relacji z dnia chrzcin).",
        "transkrypcja": """145v.
Ninieyszy Zobopólny Wóytowski Radziecki Ławniczy Kraśnicki po wysłuchanych po trzy razy dobrowolnych Obwinionego Konfessatach który Rekoritatem Criminis sui nie neguie, ale że strzelił w Arendarza przyznaie, iednak Sąd Ninieyszy nie skwapiąc się do finalney w tey sprawie Sentencyi, ile w takowey gdzie potrzeba bydź uznać Inkwizycyją. Nakazuie, ażeby tak Delatorka in Convictionem Obwinionego iako też y Obwiniony in Emundationem Świadków swoich wiary godnych in instanti przypozwawszy do Sądu Ninieyszego stawili y Punkta spisane podali. Interea Obwiniony do... iest sprowadzony, także do Sekwestru odsyła się MDN.
Examen Maryanny Oszkapowey.
Jest lat trzy iakeśmy się pobrali z Pawłem, dwa roki mieszkaliśmy zgodnie, nie wadził się z nikim, spokoynie robiliśmy u Oyca mego y spłodziliśmy iednego Synka któremu teraz Rok, a przez ten Rok iak poszedł bez cały Rok nie był y niewiedziałam gdzie się obracał, o tym nieszczęśliwym kazusie ia niewiedziałam, bo leżałam w Połogu, tylko to słyszałam że się żalił na Arendarza że mu krzywdę czynił przypisować robić kazał y plagami groził.
Examen Anny Oszkapowey Matki.
Ja niespodziewałam się nigdy na niego bo on iak był przy mnie lat 20 spokoynie się obchodził y nie uważałam go żeby się miał z kim wadzić, iak się pobrali z sobą tak u Teścia Mieszkał y niewiedziałam że miał zabić Arendarza dopiero się dowiedziałam iak mu obeczono żeby go szukać alem niewiedziała o nim gdzie się obracał.
Zeznanie Wawrzyńca Dyaka Bartnika Oyca Żony Oszkapowey.
Pod czas Chrzcin Córki moiey byłem pierwey w Mieście, a potym przyiachawszy siedziałem sobie w Chałupie tego dnia hałas się stał, żona dała mi znać że Pawła Arendarz szarpie za ucho a Paweł za cugle konie trzyma y prosi o gorzałkę, a Arendarz iuż był odiechał z gorzałką, ia rzekł a niepłyniesz Pawle, bo to Pan nie Arendarz y poszedł, a potym klęknął przysiągł...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "292",
        "pagina": "146",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Wawrzyniec Dyak (teść P. Oszkapa, zeznający); Paweł Oszkap (obwiniony); Anna Oszkapowa (świadek ze strony Oszkapa); Kazimierz Krzyżak (pracowity ze wsi Stróży, świadek); Jankiel Manuszewicz (ranny arendarz, wzm.); Żydówka (wzm.)",
        "kategoria": "Inkwizycja obrony P. Oszkapa (W. Dyak, A. Oszkapowa, K. Krzyżak)",
        "opis_sprawy": "Dokończenie zeznań Wawrzyńca Dyaka (wpadnięcie Pawła po rusznicę i siekierę, próba powstrzymania przez matkę, zniknięcie na rok); zeznanie 1 świadka obrony Anny Oszkapowej (o chrzcie w Kraśniku i odebraniu wódki przez arendarza) oraz 2 świadka Kazimierza Krzyżaka ze Stróży (relacja o przyjściu rannego arendarza do młyna z przestrzeloną prawą ręką i przewiezieniu go do domu przez Żydówkę).",
        "transkrypcja": """146.
że zabię Arendarza, ia niespodziewałem żeby to miał uczynić bo Arendarz wieczorem poiechał ku Miastu a on wpadłszy do Izby pijany porwał za Rusznicę y za siekierę Matka mu porwała za siekierę to iak ią pchnął aż się wywróciła, y siekiery odbiegł a rusznicę porwał y poszedł w pole zostawiwszy sam rusznicę, poszedł z siekierą do Dworu co mu tam powiedziano ze Dworu pokazał się idąc y w Noc poszedł w Pole ale nie na drogę bo ia się niespodziewał o tym nieszczęściu słyszeć, w tym w Noc przychodzi Tkacz y powiada mi że tam ktoś siedzi w Tarninie z Fuzją aż mnie strach wziął ia zaraz rzekł wietrząc się że pewno to diaboł za złość karabem wziął parobkowi aż tu iuż krzyk się stał że postrzelił Arendarza, a on niewiedzieć gdzie się był podział y przez Rok niewiedziałem gdzie był y niewinienem nic że Rusznicę wziął bo tego synała.
1mus Testis ex Parte Oszkapek Laboriosa Anna Oszkapowa Żona.
Iż ia Dziecię Niosła do Chrztu do Kraśnika po Chrzcie dała mu Kuma Szóstak półkwarty u Eliaszka wzięła na Miasto y poszliśmy do Stróży w Ulicy tedy Arendarz nadiachał y zaraz z wozu zlazłszy rewidował Pawła wyiął mu z Zapazuchy wódkę y poszedł od niego nie szarpali się z sobą tylko potym prosił o tę wódkę y klęknął Paweł deklarując że albo ty zginiesz albo ia, potym pobiegł do Chałupy y porwał Rusznicę w pole się udał powiadając że ia tego Żyda zabiję Bartnik mówił nie szaley Pawle day pokój, y Matka uchwyciła go a on ią trząsł. Corporali Juramento comprobavit.
2dus Testis Laboriosus Kazimierz Krzyżak de Bonis Stróża Juratus Corporali Juramento examinatus recognovit.
Ja siedząc w Izbie iakem się aż na zaiutrz dowiedział że to Bartników zięć postrzelił Arendarza bo Arendarz powiadał że Starszy Bartnik ale ten Człowiek zawsze się dobrze sprawował nigdy nie miał ani się z kim wadził, tom zaś na oczy moie widział iak Arendarz przyszedłszy do Młyna późno w Noc zawołał ratuy Kazimierzu bo mnie zabito, ia mu posłał w Sieniach na ziemi począł Żyd słabieć ia go wodą począł polewać, a potym kazał rękaw rozderzeć na prawey ręce ia obejrzałem kość drugą łamaną odpisałem bo rana złamana okręciłem chustą potym w łubki ułożyłem przyiechała Żydówka y wzięła go, więcey niewiem nic o tym.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "293",
        "pagina": "146v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Szymon Rycerz (kowal ze Stróży, świadek); Krzysztof Morawski (świadek delatorki); Lewko Abramowicz (Niewierny z Modliborzyc, świadek delatorki); Paweł Oszkap (obwiniony); Jankiel Manuszewicz (zabity, wzm.)",
        "kategoria": "Inkwizycja P. Oszkapa (kowal Sz. Rycerz) oraz świadkowie delatorki (K. Morawski, L. Abramowicz)",
        "opis_sprawy": "Zeznanie 3 świadka obrony Szymona Rycerza kowala ze Stróży (odmówił pijanemu Oszkapowi kuli) oraz świadków oskarżenia (Ex Parte Delatricis): Krzysztofa Morawskiego (spotkanie Pawła w lasach ku Wilkołazu z rusznicą) i Niewiernego Lewka Abramowicza z Modliborzyc (szczegółowa relacja z utarczki przy wozie między Stróżą a Kraśnikiem i pchnięcia nożykiem).",
        "transkrypcja": """146v.
3tius Testis Simon Rycerz Ferrifaber Bonorum Villae Stróża examinatus recognovit.
Rok iuż temu się minął w Styczniu do mnie pod wieczorem Paweł Oszkapek do Kuźni przyszedł a bym mu pożyczył kulki a był pijany ia spytałem go na co odpowiedział powadziłem się z Arendarzem że mi wódkę odebrał więc go idę zabić ia odpowiedział nie gadaj tych słów bo iak się dwór dowie to będziesz w sidle, lepiey pódź do domu prześpi się to o wszystkim zapomnisz y nie dałem mu kulki bom się memiał na ten czas et tantum deposuit et suam Depositionem Juramento comprobavit.
Ex Parte Delatricis.
1mus Christophorus Morawski examinatus recognovit suis Corporali Juramento.
Ja tylko to wiem iakeśmy robili koło drzewa w lasach ku Wilkołazu tak przychodzimy rano do drzewa a zastaiemy Pawła zwalanego w błocie z Rusznicą a słyszeliśmy pierwey że miał postrzelić Żyda pytamy się co ty tu Pawle robisz on powiedział niewiem sam nieszczęśliwy robię rzekł mu kolega masz przestronny świat gdzie chcesz to pódź ale by lepiey z ognia schronić się do klasztoru a on rzekł ia go chyba ogniem podpalę żebym wiedział za co mam zginąć, tym czasem pastuszy bydło nadpędzili on też niewiedzieć gdzie poszedł.
2dus Infidelis Lewko Abramowicz de Bonis Modliborzyce conductus examinatus recognovit.
Ja służyłem Janklowi Arendarzowi dwa roki za Miernika, iachałem z nim przeszłego Roku w Miesiącu ze Stróży do Kraśnika przed wieczorem aż idąc Paweł Oszkapek pijany z Białemi głowami uderzył kiiem w dyszel nasz y poszedł w Ulicę swą Gospodarz skoczył z wozu wyiął mu z zapazuchy gorzałki flaszeczkę y poszedł od niego, a on za konia potym wyszedłszy Ociec żony iego począł hałasować na niego on też puścił dopiero ia poiachał zabawiwszy się w Mieście ze trzy godziny w Noc potym wyiechaliśmy aż wypadł z tar...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "294",
        "pagina": "147",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Lewko Abramowicz (świadek); Sdal Berkowicz (Niewierny, świadek delatorki); Wawrzyniec Starobrant [Wawrzyniec Starobrat] (pracowity z przedmieścia kraśnickiego, świadek delatorki); Żyd mydlarz (wzm.); Jakub Synay (Niewierny, cyrulik, świadek); Jankiel Manuszewicz (ranny arendarz, wzm.); Paweł Oszkap (obwiniony)",
        "kategoria": "Świadkowie delatorki (S. Berkowicz, W. Starobrat) i Examen cyrulika Jakuba Synaja",
        "opis_sprawy": "Dokończenie zeznań Lewka Abramowicza; zeznania Niewiernego Sdala Berkowicza i pracowitego Wawrzyńca Starobranta z przedmieścia kraśnickiego (słyszeli strzał i okrzyk arendarza); zeznanie cyrulika Niewiernego Jakuba Synaja (Examen Chyrurgi), który leczył śmiertelne rany postrzelonego arendarza (prawa ręka pogruchotana i kula pod prawą piersią za kością).",
        "transkrypcja": """147.
niny y zatrzymawszy konie, co teraz z Arendarzem zrobisz będziecie my robili, Gospodarz powiedział na ci twoię gorzałkę odpowiedział napiy się iey sam teraz, gospodarz chciał zleźć z wozu a on strzelił w niego y począł uciekać Gospodarz za nim poszedł y go na ziemię komić zwodem niekiedy, gwałtu wołać Gospodarz począł ia go chciał związać siekierę z zapasa wydawszy a on noża dostawszy kolnął mię w Nogę prawą pod kolano ażem odskoczył dopiero Gospodarza począł kłuć aż się go począł prosić dopiero puścił y poszedł w pole a my piechotą do wsi poszli nie widziałem przed tym żeby się z kim wadzili więcey niewiem.
3tius Infidelis Sdal Berkowicz examinatus recognovit.
Mieliśmy iachać po popiół do Borowa aż zła droga była wróciliśmy się z Furmanem naraz iachaliśmy późno w noc aż przed nami niby dwóch ku tarninie szło aż ieden na koniu wybiegł od tarniny ku mnie zayrzał w oczy ludnost y poiachał ku Stróży a my poiechali ku Kraśniku niewiedzieliśmy więcey nikogo tylko Arendarz Bielik iachał do siebie z Kraśnika więcey niewiem iako zaś w Niedziele iachałem słyszałem że strzelono a potym gwałt aleśmy się nie wracali.
4tus Laboriosus Wawrzyniec Starobrant Suburbii Crasnicensis examinatus recognovit.
Jachałem prawda z Żydem Mydlarzem y potkaliśmy się z Arendarzem na koniu iadącym Ten iachał z iedney strony tarniny a on z drugiey strony na każdym koniu ale nic do Nas nie mówił a drugi Człowiek szedł pieszo po ścieżkach y skrybał sobie w tarninie zaś nikogo nie widział potym minąwszy figurę ku miastu potkaliśmy Arendarza Mydlarz z nim gadał y rozjechaliśmy się ten do Stróży a My do Miasta słyszeliśmy potym głos strzelony y wołało aywey aywey potym musiał wóz poiechać bo poczęła krowa zostać y weszła ślepo się.
Examen Chyrurgi qui Vulnus Mortalis Defuncti Arendatoris Sanabat.
Infidelis Jacobus Synay Chyrurgus examinatus Recognovit approbando Obductionem officiariam. Byłem zaraz teyże Nocy iak był postrzelony Arendarz miał rękę pogruchotaną prawą y pod pierś prawą ranę którą rozerwać złał było innych chyrurgów i medyków wiele aleśmy kuli dostać niemogli bo poszła za błonkę ku kościom...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "295",
        "pagina": "147v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Jakub Synay (cyrulik, zeznający); Wichna Manuszewiczowa (wdowa po Jankielu, delatorka); Jankiel Manuszewicz (zmarły w 14 dni po postrzale, wzm.); Szymon Herszkowicz (Syndyk Synagogi Kraśnickiej, asystujący); Lewko Abramowicz (świadek/asystujący); Paweł Oszkap (obwiniony); Józef Oszkapek [Maciej Oszkapek] (ojciec Pawła, wzm.)",
        "kategoria": "Dokończenie Examen Chyrurgi / Początek Sentencji ostatecznej (wyrok śmierci na P. Oszkapa)",
        "opis_sprawy": "Dokończenie zeznań cyrulika Jakuba Synaja (trzeciego dnia ranny zaczął chrypieć); początek sentencji ostatecznej z 9 II 1748 r. między Wichną Manuszewiczową wdową po Jankielu Manuszewiczu (w asystencji syndyka Szymona Herszkowicza i Lewka Abramowicza) a Pawłem Oszkapem ze Stróży (w obecności ojca Józefa Oszkapka) na podstawie Prawa Magdeburskiego i Praxis Juris Criminalis.",
        "transkrypcja": """147v.
Rana Śmiertelna, y postrzał, bo zaraz w Sobotę trzeciego dnia chrypać począł Cujus depositio Connotata.
Działo się w Urzędzie Zobopólnym Wóytowskim Radzieckim Ławniczym Kraśnickim Die 9 Februarii Anno Domini 1748.
Między Niewierną Wichną Manuszewiczową niegdy Niewiernego Jankiela Manuszewicza Arendarza Kraśnickiego i Stróżskiego, po zabiciu tego, y we Czternaście dni zmarłego Osobistą teraz pozostałą wdową, w Asystencyi Niewiernego Szymona Herszkowicza Syndyka Synagogi Kraśnickiey Delatorką z iedney osobiście, a Pawłem Oszkapkiem ze Wsi Stróży o Zabicie tegoż Manuszewicza Arendarza Kraśnickiego Obwinionym przy prezencyi Józefa Oszkapka Oyca Jego y innych z drugiey Strony stawionym y z Karceru wyprowadzonym oblicznie. Przypowiadający się Niewierny Lewko Abramowicz poraniony też osobiście. Sąd Ninieyszy Zobopólny Wóytowski Radziecki Ławniczy Kontrowersyi Stron obydwu iako wyżey y przypowiadającego się wysłuchawszy, Konfessaty Dobrowolne po trzy razy ponowione dobrze wyrozumiawszy, Inkwizycyi i Świadków poprzysiężonych dobrze porozumiawszy y wszelkie Cyrkumstancyje Prawa Maydeburskiego zważywszy. Ponieważ się rzeczywisty kryminał Zabójstwa przez Obwinionego nad Żydem Arendarzem poznanie, który za sobą kryminalne winy y karanie pociąga, iako sam Obwiniony przyznaie y Prawo iest Doon: Damh: in Praxi rerum Criminalium Cap. 44 No 2 de Notorietate Criminis Judaeis Praevi Storuje się. Prawa Maydeburskiego którego Miasta w Koronie Polskiey używają, Jurysdykcyją Kryminalną w tey sprawie rzetelnie zafundować umyślił, iakoż w Imię P. Boga funduje y Stronom w tey sprawie daley konkludować nakazał. A w konkludowaniu Strony obydwie Delatorka w słuszności Przyjaciela swego Obwiniony przy prezencyi Rodziców o finalną w tey sprawie Sentencyją upraszali. Sąd Ninieyszy Zobopólny Wóytowski Radziecki Ławniczy Gayny Wyłożony Kraśnicki Kontrowersyi Stron obydwu iako wyżey stawaiących y między sobą o Zabiciu kontrowertujących wysłuchawszy do czyta...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "296",
        "pagina": "148",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (skazany); Jankiel Manuszewicz (zabity, wzm.); Szymon Rycerz (kowal stróżski, wzm.); Pan Łoziński (we dworze, wzm.)",
        "kategoria": "Sentencja kryminalna (uzasadnienie faktyczne: wizja miejsca zbrodni)",
        "opis_sprawy": "Uzasadnienie faktyczne wyroku w sprawie Pawła Oszkapa: wizja lokalna miejsca zbrodni przy drodze publicznej między Kraśnikiem a Stróżą oraz szczegółowa rekonstrukcja czynu popełnionego ex proposito et animo deliberato.",
        "transkrypcja": """148.
tania Dobrowolnych Konfessat, Tudzież Inkwizycyi Przysięgłych do oceny twierdzonych przystąpił, które mature przeczytawszy y one fundamentalnie zważywszy Allegacye Prawa Maydeburskiego które się po Miastach Korony Polskiey praktykuie przed oczy wziąwszy y zaniesione stron oboygą do Sądu swego illacye y konkluzye Stron powziąwszy Locum Delicti przy Drodze publiczney między Kraśnikiem y Stróżą w cyrkumferencyi zrewidowawszy. Ponieważ się nietylko z Dobrowolnych po trzy razy ponowionych Obwinionego Konfessat, ale z Inkwizycyi poprzysiężonych y publiczney Sławy oczywiste pokazuie, Notorietas deliberata Criminis patrati. Iż obwiniony Paweł Oszkapek zapomniawszy Boiaźni Bożey w Roku przeszłym Miesiąca Diebus Mensis Januarii, nie maiąc żadney racyi do Niewiernego niegdy Jankiela Manuszewicza Arendarza na ten czas Stróżskiego y Kraśnickiego, szczególną tylko że mu wódkę kwarte korzeniem zaprawney, którą mu Kuma w Kraśniku po Chrzcie Dziecięcia dla Żony Jego w Połogu leżącey kupiła przed chałupą jego w Stróży odebrał y z zapazuchy wyiął y nic niemówiąc do Miasta Kraśnika we Czwartkowy dzień przed zachodem Słońca odiachał, on zaś tym wielkim gniewem, złością y zawziętością uwieczniony poklęknąwszy na drodze zabiciem odkazował, iakoż złością zapalony zapomniawszy Miłości Bliźniego y Przykazania Boskiego zaraz do chałupy przybiegłszy y za łeb się wziąwszy, Rusznicę gwintówkę porwał, y o zabiciu Arendarza Domowym powiedziawszy w pole podpity poszedł y tam Rusznicę zostawiwszy, znowu do Chałupy przybiegł y Siekierę za pas porwawszy, nie słuchając perswazyi Domowych z Siekierą za pas wsadzoną do Dworu tegoż wieczora na Skargę poszedł y gdy tę sprawę do Jutra, że był wieczór odłożoną zaraz się oderwał że sobie sam sprawiedliwość zrobić miał odszedł, potym wstąpił do Szymona Rycerza Kowala Stróżskiego który się żelazem bawi, prosił o pożyczenie kuli oświadczając się przed nim po trzecie...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "297",
        "pagina": "148v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (skazany); Jankiel Manuszewicz (zabity, wzm.); Lewko Abramowicz (miernik, raniony, wzm.)",
        "kategoria": "Sentencja kryminalna (rekonstrukcja zamachu, obdukcja z 20 I 1747 r. i zgon po 14 dniach)",
        "opis_sprawy": "Dalszy ciąg uzasadnienia sentencji: opis zasadzki nocnej w tarninie, śmiertelnego strzału, poranienia miernika nożem i dobicia ofiary, z powołaniem na obdukcję z 20 I 1747 r. oraz zgon arendarza w 14 dni po postrzale.",
        "transkrypcja": """148v.
że miał Arendarza zabić, y tam nic niewskórawszy ani perswazyi kowala apprehensowawszy, z tąż złością do chałupy swoiey po szkodę wpadłszy, Sukmanę y chleba wziąwszy nieuważając nagany Rodziców którzy go od tego odwodzili, lecz większey fantazyi nabrawszy zaraz w pole po zachodzie Słońca udał się a potym przy wódce swoie do skutku złą intencyją zapamiętany potem do drogi gdzie krzaki Tarniny zostaią udał się, y tam zasadziwszy się na zabicie Arendarza, Rusznicę gwintówkę wychędożywszy nabił, y ze dwie godziny w Noc w tych krzakach siedział, aż gdy Arendarz z Kraśnika nadiachał, dopiero z krzaków wypadł, y na drodze publiczney, gdzie wszystkim iest obwarowane Prawami dróg bezpieczeństwo zastąpił, y nie długą myśląc, z nadaiącego Arendarza z wózka postrzelił, y tak postrzelony, chcąc niby życia swego Nieprzyjaciela przytrzymać złapał go y na ziemię powalił wołając na Miernika teraźnieyszego przypowiadaiącego się ażeby go związać mogli, dobywszy tedy Noża tegoż Miernika w Nogę pod kolano na wylot przebił, a potym Arendarza na sobie leżącego, pierwey w rękę lewą dwa razy, w plecy y w głowę kilka razy ranił, y dopiero ukontentowany takowym niegodziwym uczynkiem wpół umarłego na drodze zostawił od którego postrzału y śmiertelnie zadaney rany przez rękę prawą pod pierś prawą, kulą czyli śrutem, który poszedł za rzebra przez błonkę ku kiszkom tego dostać Chyrurgo Medycy na to sprowadzeni niemogli, iako Obdukcyja przy prezentowaniu ciała przez Urząd Kraśnicki w Stróży 20 Januarii A. 1747 zapisana świadczy, y Cyrulik przy niey będący przyznał, z którego postrzału y pobicia Dnia Czternaste...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "298",
        "pagina": "149",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (skazany); Jankiel Manuszewicz (zabity, wzm.)",
        "kategoria": "Sentencja kryminalna (wywód prawny: pijaństwo, zasadzka nocna, Jodoc Damhouder)",
        "opis_sprawy": "Wywód prawny wyroku z powołaniem na dzieło Jodoka Damhoudera 'Praxis rerum criminalium' (Cap. 86 No. 19 i Cap. 62 No. 11) oraz 'Porządek' Bartłomieja Groickiego (Część 1, fol. 51): lekkie pijaństwo nie uwalnia od kary za morderstwo z premedytacją w nocnej zasadzce.",
        "transkrypcja": """149.
go tenże Arendarz umierać musiał. I lubo się teraz pijaństwem Obwiniony ekskuzuie, a stateczne życie swoie przez wszystkie lata dowodzi, iednakże takowe mierne pijaństwo nie ekskuzuią nikogo od kary, iako mówi Prawo Jodoc. Damh. in Praxi rerum Crimin: Cap: 86 No 19 Fol. 339 his formalibus: Haec autem, quae de ebrietate excusante diximus, vera esse intellige de Summa, et enormi ebrietate, quae tam vehemens est, ut homini mentem et rationis usum adimat non de ebrietate levi, et modica, quae non excusat a poena. Kiedy tenże obwiniony pił w Kraśniku pod czas południa a potym ćwierć mile do Stróży przez upał szedł, w tym ku wieczorowi Instrumenta ku zabiciu sposobne pobrawszy do Dworu poszedł, z tamtąd do Kowala, tandem do Domu, tam lepszy rezolucyi nabrawszy pod ćwierć mile do Krzaka udał się y tam dwie godziny bawił, przez który czas dobrze wytrzeźwić się mógł, y co miał czynić reflektować się, z czego nie zbyteczne pijaństwo, ale mierne dla fantazyi tylko pokazuie się, Lubo także okazyją śmierci samego Arendarza bydź wnosi, że mu był iakoby nieprzyiazny Trunki przypisował, Exekucye stawiał plagami odgrażał, iednakże sam Obwiniony nigdy oto skargi do Dworu nie zanosił ani się oto kiedy z Arendarzem wadził, ale wszystko milczeniem swoim zgodnym akceptował przyznawał, y długi wypłacał, dla czego qui tacet consentire videtur, Lubo także pierwszy swóy niegodziwy exceps zabicia alleguie, iednak ten Kryminał duplici scelere Homicidii et Obsidii Nocturni viarum Animo deliberato przez obwinionego popełniony surowo Prawa karać każą o czym Damh. in Praxi Rerum Crimin: Cap: 62 No 11. Do tego lubo w Niektórych Mieyscach Prawo Obwinionego, iako Chrześcijanina broni, o czym w Porządku Części 1 Fol: 51 wspo...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "299",
        "pagina": "149v",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (skazany); Jankiel Manuszewicz (zabity, wzm.)",
        "kategoria": "Sentencja kryminalna (Speculum Saxonum, Jus Municipale i ochrona życia Żyda jako bliźniego)",
        "opis_sprawy": "Dalszy ciąg wywodu prawnego z powołaniem na 'Speculum Saxonum' (Libr. 3 Art. 7) i 'Jus Municipale' (Art. 139, Art. 38 i 22): zasada równości ochrony życia przed bezprawnym zabójstwem na drodze publicznej (Żydzi choć niewolnicy ludu chrześcijańskiego stworzeni są na obraz Boży — 'non occides'), oraz obrona prawa kontraktowego arendarza do konfiskaty przemycanej wódki.",
        "transkrypcja": """149v.
mina: Żyda y odszczepieńca Wiary Chrześcijańskiey każe w każdej sprawie bliższey iest pokonać świadectwem, zabijać iednak nikogo nie pozwala, iako w tym kazusie objaśnia Prawo Maydeburskie Spec: Sax: Libr: 3 Art: 7 et Jure Mun: Art: 139 in Gloss: de Judaeis his verbis; Considerandum etiam, quod si Christianus interficiat Judaeum vel eundem injuria affecerit, judicatur super eo secundum excessum: O zasadzkach zaś na publicznych Drogach, tenże Author Jure Muni: Art: 38 i 22 o Łupieżcach y Gwałtownikach patrz pisze: Iż za takie bracią bydz rozumieni Ci którzy komu na dobrowolney drodze zbroyno w Nocy albo we dnie zastępuią, aby komu na zdrowiu szkodzili, takowy pokonany ma bydz z cięty. Na ostatek lubo Żydzi Niewolnikami ludu Chrześcijańskiego, przecie że są Stworzeni na wyobrażenie y podobieństwo P. Boga, przeto ią P. Bóg wzajemnie miłować przykazał Diliges proximum tuum sicut te ipsum, y Przykazaniem swoim Boskim obwarował, non occides. Wiedział insuper tenże Obwiniony Arendarza Władzę, że miał kontraktem Skarbowym pozwolone wolne zabieranie wódek, gdzie by który z Poddanych Stróżskich gdzie indziey trunki potaiemne brać zamyślał, a przecie na takowe zabicie, y na drodze zasadzkę odważył się przez którą śmiałość wszystkim Gromadom do nieobserwowania Kontraktów Skarbowych y do większych kryminałów potym racyi dat okazyją. Zaczyn Sąd Ninieyszy Zagaieny Kryminalny secludendo viam ulterioribus inconvenientiis a stosuiąc się do Prawa Maydeburskiego wyżey wspomnianego ut poena Unius sit metus super omnes, winien bydz śmierci obwinionego... a luboby zaś...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "300",
        "pagina": "150",
        "data_rok": "1748 (9 II)",
        "osoby_i_podmioty": "Paweł Oszkap (skazany na ścięcie mieczem); S. Sprawiedliwości Exekutor (kat, wzm.); Wawrzyniec Dyak (teść P. Oszkapa, uwolniony)",
        "kategoria": "Sentencja ostateczna: kara śmierci przez ścięcie mieczem dla P. Oszkapa i uwolnienie W. Dyaka",
        "opis_sprawy": "Zakończenie wyroku śmierci z 9 II 1748 r.: skazanie Pawła Oszkapa za dwojaki kryminał (zasadzkę na drodze publicznej i zabójstwo) na ścięcie mieczem sprawiedliwości przez kata (S. Sprawiedliwości Exekutora) oraz całkowite uniewinnienie jego teścia Wawrzyńca Dyaka, który usiłował go odwieść od występku.",
        "transkrypcja": """150.
Dwoiste Kryminały Zabicia y na drodze zasadzki rigoro iuris karany bydz powinien, parcendo iednak Sanguini Christiano, ne Lex Infidelium applaudat, Nakazuie: ażeby tenże Obwiniony eluendo praemissa Crimina, Mieczem sprawiedliwości karanym został, ut Humana a similibus ausibus coerceat malitia. Do którey wypełnienia Dekretowi Exekucyi przydaje się S. Sprawiedliwości Exekutor. Pracowity zaś Wawrzyniec Dyaka Żony Obwinionego Ociec, ponieważ żadnemi nie iest konwinkowany Dokumentami, y owszem emundowany że go od takiego odwodził excepu, przez Sąd Ninieyszy wolnym czyni się y deklaruie MDN.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "301",
        "pagina": "153",
        "data_rok": "1748 (13 XII) – 1749 (3–14 I)",
        "osoby_i_podmioty": "Antoni Tokarczyk (Sławetny, aktor); Jakub Bielecki (Uczciwy, pozwany); Mikołaj Biegay (Sławetny, aktor); Katarzyna Grzynczyna [Katarzyna Grzymkowa] (Uczciwa, aktorka); Marcin Koza (Uczciwy, aktor); Stanisław Piotrowczyk (Uczciwy, aktor); Józefowa Jazdzykowa (Uczciwa, aktorka z synami, pasierbem i parobkiem); Maciej Jazdzyk (pozwany); Józef Jazdzyk (pozwany); Joachim Karabacz [Joachim Karabuł] (pozwany); Jędrzej Joś (świadek, wzm.); Wojciech Pawlikowski (świadek, wzm.); Górny (świadek, wzm.); Wechna Chaimowa (Niewierna, Arendarka Kraśnicka Wdowa, ugodzona); Lipka Zysmanowicz (Niewierny, zięć Wechowej, ugodzony); Łajza Lipkowa (zmarła córka Wechowej, żona Lipki, wzm.)",
        "kategoria": "Wyrok o pożyczonego wołu / Novus Annus 1749: bójka na kolędzie / Ugoda Wechny z zięciem Lipką",
        "opis_sprawy": "Wyrok z 13 XII 1748 r. w sprawie Antoniego Tokarczyka przeciw Jakubowi Bieleckiemu o zdechłego pożyczonego wołu; pierwszy wpis roku 1749 (3 I 1749, 'Novus Annus 1749'): dylacja w sprawie Mikołaja Biegaja, Katarzyny Grzynczyny, Marcina Kozy, Stanisława Piotrowczyka i Józefowej Jazdzykowej przeciw Maciejowi i Józefowi Jazdzykom oraz Joachimowi Karabaczowi o pobicie synów idących z kolędy w św. Szczepan (świadkowie Jędrzej Joś, Wojciech Pawlikowski i Górny); początek wpisu z 14 I 1749 r. o ugodzie między Wechną Arendarką Kraśnicką a zięciem Lipką Zysmanowiczem o suknie i fanty po zmarłej żonie Łajzie.",
        "transkrypcja": """153.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Immaculatae Conceptionis Beatissimae Mariae Virginis Proxima Anno Domini 1748.
W sprawie y Akcyi między Sławetnym Antonim Tokarczykiem Aktorem A Pozwanym Ucciwym Jakubem Bieleckim oto ratione wołu którego wziął Pozwany pożyczanym sposobem od Nieboszczyka Oyca Aktorowego co Pozwany powiada że go porąbał gdyż mówiąc że się piewierał po podstrzeszu robactwo zjadło, a ponieważ niemiał Sąd żadney informacyi coby mógł wart bydz na ten czas kiedy go pożyczał ani go widział. Zaczyn Sąd nakazuie Stronom aby sobie wzięli ludzi wiadomych którzy mogli taki kupować albo y tenże sam wół znać, aby ci ludzie Strony pogodzili.
Novus Annus 1749.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Circumcisionis Christi Domini Anno ut Supra.
W sprawie y Akcyi między Sławetnym Mikołaiem Biegaiem, Ucciwemi Katarzyną Grzynczyną, Marcinem Kozą, Stanisławem Piotrowczykiem, Józefową Jazdzykową y Synami pasierbem y parobkiem tychże Aktorów, A Pozwanemi Maciejem, Józefem Jazdzykiem, Joachimem Karabaczem y innemi którzy w teyże okazyi byli oto ratione pobicia Aktorowych Synów w nocy na drodze idących z kolędy w Święty Szczepan w tey sprawie daie Sąd dylacyją do środy przyszłey ażeby strona Aktorowa stawiła na świadectwo Jędrzeia Jęsia, Macieia, Woyciecha Pawlikowskiego y Górnego ponieważ oni byli przy tym pobiciu. Pozwanym też Sąd nakazuie ażeby bez Pozwu stawali pod temi terminami.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia post Dominicam Primam post Epiphaniam Anni Dni 1749.
Przed tymże Urzędem y Aktami Ninieyszemi W. Z. y Radzieckiemi personaliter stanąwszy Niewierna Wechna Chaimowa Arendarka Kraśnicka Wdowa y Niewierny Lipka Zysmanowicz zięć iey przeszły którzy maiąc do siebie pretensye o suknie y o inne fanty Nieboszczki Córki teyże Wechney... a Żony pomienionego Lipki Zysmanowicza o które suknie y fanty za rozkazem Jaśnie Wielmożnego...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "302",
        "pagina": "153v",
        "data_rok": "1749 (14–24 I)",
        "osoby_i_podmioty": "Wechna Chaimowa (Niewierna, ugodzona); Lipka Zysmanowicz (Niewierny, ugodzony); Pinkwas Szmulowicz (Niewierny, Starszy Synagogi Kraśnickiej, depozytariusz); Sierko Leybusiowicz [Berko Leybusiowicz?] (Niewierny, obywatel kraśnicki, manifestant); Mortek Abramowicz (Niewierny, obwiniony); Saul (Niewierny, obywatel zaklikowski, szwagier Mortka, wzm.); Starsi Synagogi Kraśnickiej (wzm.)",
        "kategoria": "Ugoda Wechny z zięciem Lipką / Manifestacja S. Leybusiowicza przeciw M. Abramowiczowi o areszt w Zaklikowie",
        "opis_sprawy": "Dokończenie ugody Wechny Chaimowej z zięciem Lipką Zysmanowiczem (skrzynia w depozycie u Starszego Synagogi Pinkwasa Szmulowicza, podpisy hebrajskie); manifestacja z 24 I 1749 r. Niewiernego Sierka Leybusiowicza przeciw Mortkowi Abramowiczowi o podstępne napisanie listu do szwagra Saula w Zaklikowie celem zaaresztowania go z towarem na jarmarku zamiast dochodzenia przed Starszymi Synagogi Kraśnickiej.",
        "transkrypcja": """153v.
były z skrzynią deponowane w Areszcie u Niewiernego Pinkwasa Szmulowicza Starszego Synagogi Kraśnickiey, do rozsądku między niemi o co zaś Sądem Kompromissyonalnym są rozsądzeni którym się kontentowali y na to się podpisali iako iuż do siebie żadnych pretensyi nie maią. Więc y powtórnie w Urzędzie Kraśnickim zeznaią iż iuż żadne do żadnego nie maią żadney pretensyi na co dla lepszey wagi y wiary kwituiąc się swemi rękami własnemi podpisuiemy [podpisy hebrajskie].
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Conversionem Sancti Pauli Apostoli Proxima A. 1749.
Przed Urzędem y Aktami Ninieyszemi W. Z. y Radzieckiemi Przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierny Sierko Leybusiowicz Obywatel Kraśnicki Solennie Manifestował się przeciw Niewiernemu Mortkowi Abramowiczowi iż iadąc Manifestant z Towarem swoim na Jarmark do Zaklikowa, tenże Manifestant nie będąc winnym grosza iednego pomienionemu Mortkowi Abramowiczowi ani w Zaklikowie nikomu. Chcący iuż pomieniony Mortek Abramowicz do ostatniey ruiny y mizeryi przyprowadzić Manifestanta napisał zdradzieckim sposobem kartkę tenże Mortek do Saula Szwagra swego Obywatela Zaklikowskiego, ażeby Manifestanta zaaresztował w Zaklikowie z Towarem iego nie przypozwawszy Manifestanta o iakie kolwiek Interesse do Manifestanta maiący do Starszych Synagogi Kraśnickiey ale sam sobie z Szwagrem swoim chciał uczynić sprawiedliwość y trudzić nie maiąc żadney racyi do aresztowania Manifestanta w innym Państwie Protestuje się przez co Manifestant ma wielką szkodę że iedno się zatrudnit z towarem furę nająwszy. A y to osobliwe szczęście miał Manifestant że blisko od Zaklikowa że przeiął ten Skrypt który pisał Mortek do Saula Szwagra swego któren Skrypt w Urzędzie Kraśnickim kazał Manifestant z...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "303",
        "pagina": "154",
        "data_rok": "1749 – 1755 (12 XI)",
        "osoby_i_podmioty": "Szymon Marszałek (zbywca); Małgorzata Marszałkowska (żona Szymona, zbywczyni); Andrzej Piotrowski (nabywca z małżonką); Jan Wolak (sąsiad, wzm.); Safrankowski (wzm.); Jakub Cieślak (pracowity ze wsi Rybite, aktor); Eliasz Izraelowicz [Eliasz Ickowicz?] (Niewierny, obywatel kraśnicki, pozwany)",
        "kategoria": "Rezygnacja sznura na Rokicinie (29 zł, 1749) / Wpis z 1755 r.: sprawa J. Cieślaka z Rybit przeciw Eliaszowi",
        "opis_sprawy": "Dokończenie rezygnacji Szymona i Małgorzaty Marszałków dla Andrzeja Piotrowskiego i jego żony ze sznuru na Rokicinie za 29 zł (między miedzami Jana Wolaka i sznurów Safrankowskich, podpisy własnoręczne); późniejszy wpis z 12 XI 1755 r. (Actum In Officio Composito Jurato Crasnicensi In Crastino Festi Sancti Martini Episcopi 1755 Anno): sprawa pracowitego Jakuba Cieślaka ze wsi Rybite przeciw Niewiernemu Eliaszowi obywatelowi kraśnickiemu o pobicie w gospodzie i posądzenie o kradzież konia.",
        "transkrypcja": """154.
Rezygnacya... dnia drugiego 1749.
...w niżej opisany sposób między P. Szymonem Marszałkiem z Małżonką iego a Panem Andrzeiem Piotrowskim y małżonką iego za Sznur ten na Rokicinie J. Marszałkowi po małżonce swoiey przedał dał darował P. Andrzeiowi Piotrowskiemu y małżonce iego za sumę Zło: 29 co żadnymi czasy nic sobie prawa ani własności dziedzictwa ani sukcessorom swoim nie zostawiaiąc ale na pomienionych Kupców małżonków y sukcessorów ich wlewaiąc popuszczaiąc onen realney Intromissyi y Spokoyney possessyi którego to Sznura taki leży między miedzami Uczciwego Jana Wolaka z iedney strony Sznurów Safrankowskich poczynaiący się od Rowu a kończy się do pustanku od rzeki idących którego to kupna pomienieni kupcy mocni będą zażywać przedać dać darować i na swóy pożytek iaki będą chcieli obracać lub sukcessorowie ich na co się podpisuiemy S. Marszałek Małgorzata Marszałkowska.
Actum In Officio Composito Jurato Crasnicensi In Crastino Festi Sancti Martini Episcopi 1755 Anno.
Między Pracowitym Jakubem Cieślakiem ze Wsi Rybite Aktorem Sprawę dozwoloną a Niewiernym Starozakonnym Eliaszkiem Obywatelem Kraśnickim z drugiey Strony osobiście przed Sąd Ninieyszy Przysięgły Kraśnicki obydwie strony wysłuchawszy skargę y pretensyje w oblicznie Aktor na tegoż Niewiernego Eliaszka przed Sądem skarżył się że tenże pozwany uderzył w gębę aż go krew z nosa oblała tenże pozwany poszedł przed Sądem naszym tak wyznał że...""",
        "kwoty_podatki": "29 zł (sznur na Rokicinie, 1749)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "304",
        "pagina": "154v",
        "data_rok": "1755 (12 XI)",
        "osoby_i_podmioty": "Jakub Cieślak (pracowity ze wsi Rybite, aktor); Eliasz Izraelowicz [Eliasz Ickowicz?] (Niewierny, pozwany); Pan Subierek (kupiec józefowski, wzm.); Walenty (parobek ze wsi Rybite, wzm.); Konopacki (Pisarz Miejski)",
        "kategoria": "Wyrok z 1755 r. (J. Cieślak vs Eliasz o konia i pobicie, podpis Pisarza Konopackiego)",
        "opis_sprawy": "Dokończenie wyroku z 12 XI 1755 r.: wyjaśnienie, że obcy koń został przywiązany przez sługę kupca józefowskiego Pana Subierka, a nie skradziony przez Jakuba Cieślaka z Rybit; ponieważ Eliasz bezpodstawnie oskarżył Cieślaka o kradzież i uderzył go do krwi, sąd nakazuje zapłacić mu 2 grzywny oraz przeprosić aktora i sąd (podpis: Konopacki Pisarz).",
        "transkrypcja": """154v.
że mu zadał iako bym ia konia ukradł, który ten Niewierny Żyd przyszedł w Noc do Domu mego y błąkał się przez noc między wozami y końmi Na co pokazał dokument y stawił świadectwo Pozwany że ten koń szedł błąkaiąc się z zaćmieniem koniom Obmiany którego konia wygnany Parobek służący Pana Subierka Kupca Józefowskiego imieniem Walenty uwiązał tego konia... który służył bez kilka niedziel teyże nocy y długi na Dzień nie pytał nikt o tegoż konia którego wygnawszy Służący Pana Pozwanego chciał iechać tym koniem do wody zaprzęgłszy w chomont do wozu Co obaczywszy Aktor Jakub Cieślak y przybiegłszy wyprzągł tego konia y chciał go wziąć z chomontem mówiąc żeś mi ukradł konia w tym przybiegłszy Pozwany mówi Jakóbie Cieślaku za cóż ty mnie chomont bierzesz ia tobie konia tego nie ukradł ani żem swemu parobkowi rozkazał aby nim po wodę iechał do wody. Uparty Jakub Cieślak aktor sprawy niechciał oddać Chomonta Pozwanemu publikuiąc go żeś mi ukradł konia do czego nie znaie się Pozwany z czego dał świadka z siebie przez świadectwo do którey Zabitki Pozwany Aktora uderzył w gębę y chomont mu swóy odebrał. Co Sąd zważywszy że Aktora Pozwany w obliczności uderzył y zęby wybił, także y za krzywdy iego że go ukradł, a lubo Pozwany nie ukradł tego konia ale nie wiedząc tylko go wyprzągł y uderzył y krwawił Za co powinien dać Aktorowi grzywien dwie... przeprosić... według którego Dekretu Pozwany powinien uczynić satysfakcyją tak Stronie iako y Sądowi Mocą Zwierzchności. Napisy przykazuiemy tym Dekretem Obydwie Strony kontentowały się.
Konopacki Pisarz.""",
        "kwoty_podatki": "2 grzywny (Eliasz Cieślakowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "305",
        "pagina": "155",
        "data_rok": "1827 (14 VII)",
        "osoby_i_podmioty": "J. Doliński (Sędzia Pokoju Powiatu Kraśnickiego, wystawca); Sąd Pokoju Powiatu Kraśnickiego (wzm.); Trybunał Cywilny Województwa Lubelskiego (wzm.)",
        "kategoria": "Nota urzędowa Sądu Pokoju Powiatu Kraśnickiego (14 VII 1827 r.)",
        "opis_sprawy": "Urzędowa nota rewizyjna Sądu Pokoju Powiatu Kraśnickiego z 14 lipca 1827 r. (na polecenie Trybunału Cywilnego Województwa Lubelskiego nr 3076), potwierdzająca stan oprawy i paginacji księgi nr 16 Miasta Kraśnika z lat 1745–1749 (karty 1–151, z uwagami o kartach niezapisanych: 66, 147, 148, 145); podpis sędziego J. Dolińskiego i wycisk pieczęci.",
        "transkrypcja": """155.
Ninieysza Księga N° 16. Miasta Kraśnika Dekreta, Manifesta, Wizye, Intromissye, Cyrkularze Skarbowe Od Roku 1745 do 1749. Obeymuie od Karty 1. do 151. liczbą włącznie oznaczonych, z tym nadmienieniem iż Karta N° 66. z iedney strony niezapisana, także Karty N° 147. do połowy a N° 148 i 145. niezapisane — w sandelach Nowo oprawna nieco nadbutwiała — Co wskutek polecenia Wysokiego Trybunału Cywilnego Woiewództwa Lubelskiego z daty 14. Lipca 1827. roku N° 3076. przy podpisaniu y przyłożeniu Pieczęci Sądu Pokoiu Powiatu Kraśnickiego dopełniono.
J. Doliński S. P. P. Kraś. [pieczęć okrągła Sądu Pokoju Powiatu Kraśnickiego]""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "306",
        "pagina": "metryka końcowa",
        "data_rok": "1959 (26 X)",
        "osoby_i_podmioty": "Brak podmiotów (metryka końcowa mikrofilmu AP Lublin z 1959 r.)",
        "kategoria": "Metryka końcowa mikrofilmu (AP Lublin 1959)",
        "opis_sprawy": "Klatka końcowa mikrofilmu nr 110365 z Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 16, data wykonania: 26 X 1959 r.).",
        "transkrypcja": """WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE
LUBLIN
AKTA MIASTA KRAŚNIKA
NR TOMU 16
NR MIKROFILMU 110365
LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
KONIEC
DN. 26 M-C 10 ROK 1959 r.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    }
]

all_records = part11_records + part12_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part12.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j32_part12.json: {len(all_records)} rekordów (part11={len(part11_records)}, part12={len(part12_records)})")
