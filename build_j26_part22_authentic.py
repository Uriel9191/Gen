#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 22 (skany #526-#550) — Generator głównej bazy J26:
tworzy main_data_j26_part22.json na bazie main_data_j26_part21.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part21.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 525, f"Oczekiwano 525 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 526,
        "plik": "35_40_0_1_26_526_2064270.jpg",
        "pagina": "fol. 258r (258)",
        "rok": 1727,
        "kategoria": "Taksa / Manifestacja / Intromisja",
        "osoby_i_podmioty": "Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Tomasz Tyrawski [Tyrawski]; Abram Szmulowicz [Abram Szmulowicz]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]; Szymon Dudkowicz [Dudkowicz]; Zofia Laszkowska [Laszkowska]; Wawrzyniec Lisowski [Lisowski]; Teresa Lisowska [Lisowska]; Adam Wilczyński [Wilczyński]; Michał Żminda [Żminda]; Jan Grymuza [Grymuza]; Andrzej Sadowski [Sadowski]",
        "opis_pozycji": "Waga kotłów i naczyń piwnych na Ratuszu (1727 r., po św. Marcinie): bania stara 32½ funta, bania nowa 98 funtów, kocioł piwny stary 139 funtów, kocioł odgorzony bez obręczy 96 funtów, obręcz 24½ funta, kocioł nowy 64½ funta; manifestacja Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o wywiezienie winiarza i sumę 166 zł z dekretu; widzenie manifestacji Abrama Szmulowicza przeciw Grzegorzowi Pilaszkiewiczowi; intromisja chałupy przy Babie kupionej przez Szymona Dudkowicza i Zofię Laszkowską od Wawrzyńca i Teresy Lisowskich za 95 zł (obecni z urzędu: Adam Wilczyński, Michał Żminda, Jan Grymuza, Andrzej Sadowski).",
        "kwoty_podatki": "166 zł; 95 zł",
        "transkrypcja": (
            "258\n"
            "Actum Coram Officio Composito Feria 3tia post Festum Sancti Martini 1727 A[nn]o.\n"
            "Waga Bani y piwnego Kotła to iest: Bania stara ważyła z czapką fun[tów] Nro 32½. Bania nowa ważyła funtów z czapką 98. Kocioł piwny stary odważony w Ratuszu z obręczami żelaznemi y z brudem ważył funt[ów] Nro 139. Tenże Kocioł odgorzony będąc u Kotlarza bez obręczów y brudu ważył funtów Nro 96. Obręcz z drutem ważyła funt[ów] 24½. Kocioł nowy zamieniony za stary kocioł ważył funtów Nro 64½ krom żelaza.\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sancti Martini Episcopi 1727 A[nn]o.\n"
            "Manifestatio Niewiernego Ozyi Moskowicza Obywatela Zamoyskiego y z Małżonką Jego strony stanąwszy według Dekretu naznaczonego z Uczciwym Tomaszem Tyrawskim o wywiezienie Winiarza który im był winien iako iest superius w Dekrecie opisano, więc obydwie strony przysięgą do który stanąwszy przysiądz chcieli, tylko takim sposobem przysięgać chcieli aby Uczciwy Tomasz Tyrawski według dekretu położył Sumę zł: 166.\n"
            "Sub Eodem Actu.\n"
            "Videnda Manifestationis Infidelis Abram Szmulis Contra Honestum Gregorium Pilaszkiewicz Suburbianum Crasnicensem.\n"
            "Sub Eodem Actu.\n"
            "Intromissya. Chałupy którą kupił Uczciwy Szymon Dudkowicz y Zofia Laszkowska Małżonkowie u Uczciwych Wawrzyńca Lisowskiego y Teresy Małżonków za Sumę złotych Nro 95 y z kosztem do której Intromissyi dopuszczaią wyżej pomienieni Lisowscy Małżonkowie Urzędnie Pomienionym Dudkowiczom Małżonkom y ich Sukcessorom na którą Intromissyą byli deputowani z Urzędu Sław[etni] Mężowie Adam Wilczyński Dep[utowany] Burm[istrz], Michał Żminda, Jan Grymuza Ławnik, Andrzej Sadowski Pisarz, którzy tę Chałupę przy Babie nazwaney leżącą pod zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 527,
        "plik": "35_40_0_1_26_527_2063577.jpg",
        "pagina": "fol. 258v (258v)",
        "rok": 1727,
        "kategoria": "Intromisja / Dekret / Przysięga",
        "osoby_i_podmioty": "Benedykt Swiatkowski [Świątkowski]; Maryanna Swiatkowska [Świątkowska]; Jan Grymuza [Grymuza]; Jan Barankowicz [Barankowicz]; Agnieszka Barankowiczowa [Barankowicz]; Szymon Frankiewicz [Frankiewicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Jan Potokowicz [Potokowicz]; Jan Ślusarczyk [Ślusarczyk]; Maryanka wdowa [Maryanka]; Franciszek Poniatowski [Poniatowski]; Maryasz Struga [Struga]; Wojciech Sokół [Sokół]; Andrzej Edybik [Edybik?]; Andrzej Sadowski [Sadowski]",
        "opis_pozycji": "Intromisja niwki Kraskiej (między miedzami grymuzińską i szafrankowską) kupionej przez Benedykta i Maryannę Świątkowskich od Jana i Agnieszki Barankowiczów za 90 zł (obecni: prezydent Szymon Frankiewicz, Wawrzyniec Pilaszkiewicz, Jan Grymuza, Jan Potokowicz, woźny Jan Ślusarczyk); akt stawienia się wdowy Maryanki do przysięgi przed sądem wójtowsko-ławniczym (poniedziałek przed św. Katarzyną 1727) w sprawie z Maryaszem Strugą o 8 zł z dekretu administratora krakowskiego Franciszka Poniatowskiego — Struga nie chciał słuchać przysięgi przy ławnikach Wojciechu Sokole, Andrzeju Edybiku i pisarzu Andrzeju Sadowskim.",
        "kwoty_podatki": "90 zł; 8 zł",
        "transkrypcja": (
            "Sub Eodem Actu 258v\n"
            "Intromissya Uczciwego Benedykta Swiatkowskiego y Maryanny Małżonków na Niwkę nazwaną Kraskę leżącą między miedzami z iedney strony Grymuzińskiey z drugiey strony Szafrankowskiey którą Niwkę kupili pomienieni Swiatkowscy Małżonkowie u Sławetnych Jana Barankowicza y Agnieszki Małżonków za Summę złotych Nro 90 na którą Intromissyą Urząd wyszedł Sław[etni] Mężowie Szymon Frankiewicz Prezydent, Wawrzyniec Pilaszkiewicz Bur[mistrz] Kras[nicki], Jan Grymuza Ławnik y przy innych Sąsiadach iako iest Jan Potokowicz która się Intromissya stanęła przy wyżey wyrażonych Osobach y pod Zieloną rózgą oddali po trzy kroć obwoławszy przez Jana Ślusarczyka Sługę Mieyskiego.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Catharinae Virginis et Martiris 1727 A[nn]o.\n"
            "Przed tymże Urzędem personaliter Niewierniczna Maryanka Wdowa stanąwszy do przysięgi według Dekretu Jmci Pana Administratora Franciszka Poniatowskiego Administratora Krakowskiego który to pomieniony Jegomość z Woli J. Jmci Pana Skarbnego rozsądził Dekret między Uczciwym Maryaszem Strugą aby przysięgła Maryanka na złotych ośm które miała oddać bez przysięgi od siebie samej przyznanych. Jako by to na tym Dekrecie rzekła... Więc według pomienionego Jmci Pana Administratora Dekretu uczyniła zadość ze Jurament wypełniła w Izbie przy Sławetnych Mężach Woyciechu Sokole, Andrzeju Edybiku Ławnikach, Andrzeju Sadowskim Pisarzu, in Juramenti Rotham iako mi winien Maryasz Struga złotych ośm, przy którey przysiędze niechciał być, wyszedłszy z Rezydencyi zamowił rota, żey nie będę słuchał przysięgi gdyż ia bliższy iestem przysiądz któremu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 528,
        "plik": "35_40_0_1_26_528_2063599.jpg",
        "pagina": "fol. 259r (259)",
        "rok": 1727,
        "kategoria": "Protestacja / Obdukcja",
        "osoby_i_podmioty": "Wawrzyniec Lisowski [Lisowski]; Jan Bogura [Bogura]; Piotr Potokowicz [Potokowicz]; Stanisław Kidacz [Kidacz]; Michał Posoniak [Posoniak]; Mikołaj Okuń [Okuń]; Jan Potokowicz [Potokowicz]",
        "opis_pozycji": "Zakończenie relacji z poprzedniej sprawy (poniedziałek przed św. Katarzyną 1727); solenna protestacja (piątek po św. Andrzeju 1727) Wawrzyńca Lisowskiego, Jana Bogury, Piotra Potokowicza, Stanisława Kidacza i Michała Posoniaka przeciw Mikołajowi Okuniowi cechmistrzowi i Janowi Potokowiczowi podcechmistrzowi o napaść i pobicie suchymi razami; szczegółowe obdukcje ran Wawrzyńca Lisowskiego, Piotra Potokowicza (guzy, podarty kożuch), Stanisława Kidacza (lewe oko sine, krwawiąca warga i nos, podarty żupan) oraz Michała Posoniaka (wytargany za włosy i zdarty na ziemię przez Jana Potokowicza).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "259\n"
            "...przysiądz niedopuszczono aby się Dekretowi Jmci Pana Administratora zadość stało, y to przed dniem wyszedłszy mówił że sobie nidę przyidzie do moiey Chałupy mnie grabić, co za winią dekretu... co się działo przy Osobach wyżey wyrażonych y przy Innych ludziach którzy na ten czas podług byli.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Andreae Ap[osto]li 1727 A[nn]o.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi Wawrzyniec Lisowski, Jan Bogura, Piotr Potokowicz, Stanisław Kidacz, Michał Posoniak solennie się protestowali przeciw Sław[etnym] Mikołajowi Okuniowi Cechmistrzowi y Janowi Potokowiczowi Podcechmistrzowi iż oni zapomniawszy Boiaźni Bożey y miłości Bliźniego bez dania okazyi protestantom pokaliczyli, potarmawili y suchemi razami pobili iako Obdukcye świadczą.\n"
            "Sub Eodem Actu.\n"
            "Obductio Uczciwego Wawrzyńca Lisowskiego który takowe rany pokazał: plecy w kilku mieyscach poprzecinane y suknią twarz sina y zapuchła.\n"
            "Obductio U. Piotra Potokowicza: na głowie miał guzów trzy potężnych na plecach razów dwa sinich y krwią zaszłych na plecy cało utłuczone od pobicia y Kożuch miał podarty.\n"
            "Item Obductio U. Stanisława Kidacza: lewe Oko sine y krwią zaszłe, Nos, usta, ręce skrwawione, Szyia sina y krwią zaszła, Warga przecięta wierzchnia co ku zębom od bicia przecięta, nad okiem prawym raz siny y krwią zaszły, który raz obducent Krew... od starego obyczaju zopony sinym, żupan na ramieniu lewym podarty.\n"
            "Uczciwy Michał Posoniak żalił się na Głowę, twarz y kark... iż go Jan Potokowicz za włosy targał y na ziemię rzucił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 529,
        "plik": "35_40_0_1_26_529_2064298.jpg",
        "pagina": "fol. 259v (259v)",
        "rok": 1727,
        "kategoria": "Protestacja / Dekret / Komplanacja",
        "osoby_i_podmioty": "Grzegorz Rycz [Rycz?]; Szymon Życ [Życ]; Stanisław Mosan [Mosan?]; Stanisław Kidacz [Kidacz]; Piotr Potokowicz [Potokowicz]; Wawrzyniec Lisowski [Lisowski]; Michał Posoniak [Posoniak]; Mikołaj Okuń [Okuń]; Jan Potokowicz [Potokowicz]; Jan Rycz [Rycz]",
        "opis_pozycji": "Protestacja Grzegorza Rycza przeciw Szymonowi Życowi i Stanisławowi Mosanowi (wyciągnęli go za włosy u karczmarza i zabrali czapkę); dekret po św. Andrzeju 1727 r. w sprawie Stanisława Kidacza, Piotra Potokowicza, Wawrzyńca Lisowskiego i Michała Posoniaka (aktorów) przeciw Mikołajowi Okuniowi ławnikowi i cechmistrzowi oraz Janowi Potokowiczowi podcechmistrzowi — dylacja na postawienie świadków; dobrowolna komplanacja (piątek przed św. Mikołajem 1727) między braćmi cechu szewskiego a starszym i młodszym cechmistrzami po pobiciu w cechu, z warunkiem na wadium i karą dla cechmistrzów.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 259v\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Grzegorz Rycz... solennie się protestował... przeciw Szymonowi Życowi, Stanisławowi Mosanowi którzy to protestanta... za włosy z izby targali, suknię u karczmarza oderwali y czapkę zaraz skowali protestantowi... w nocy do swey Chałupy iść.\n"
            "Actum Coram Officio Composito Feria 2da post Festum Sancti Andreae Apostoli 1727 A[nn]o.\n"
            "W sprawie y Akcyi między Uczciwemi Stan: Kidaczem, Piotrem Potokowiczem, Wawrzyńcem Lisowskim, Michałem Posoniakiem Aktorami a Pozwanemi Sławetnym Mikołajem Okuniem Ławnikiem y Cechmistrzem z kolegą swym Podcechmistrzem Janem Potokowiczem. W tey sprawie iako ich Obdukcye y Protestacya wyżey opisane świadczą y skargi przy Urzędzie stron były przesłuchane. Więc się daie dylacya do Piątku blisko przyszłego aby tak Aktorowie obydwie świadectwo postawili jako też dokumenta od pozwanych zadane, też same maią uczynić y Pozwani to maią Obydwie strony bez pozwów pod temi terminami stawać.\n"
            "Actum Coram Officio Composito Feria 6ta ante Festum Nicolai Episcopi 1727 A[nn]o.\n"
            "Między Uczciwemi Stanisławem Kidaczem, Piotrem Potokowiczem, Michałem Posoniakiem Bracią Cechu Szewskiego z iedney strony... a między Sław[etnym] Mikołajem Okuniem y Uczciwym Janem Potokowiczem Cechmistrzami Starszym y Młodszym tegoż Cechu stała się między niemi dobrowolna Komplanacya w niżej opisany sposób ratione w Cechu powadzenia się y pobicia, którzy się w Cechu pobiwszy y tam się przeprosili, wtórą deprekacyą uczynili przy Urzędzie. Vadia na potomne między pomienionemi osobami, inquantum by Panowie Cechmistrze mieli iakowe chałasy czynić w Cechu krom powinnych y należytych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 530,
        "plik": "35_40_0_1_26_530_2064317.jpg",
        "pagina": "fol. 260r (260)",
        "rok": 1727,
        "kategoria": "Komplanacja / Protestacja / Intromisja",
        "osoby_i_podmioty": "Stanisław Kidacz [Kidacz]; Mikołaj Okuń [Okuń]; Jan Potokowicz [Potokowicz]; Marek Wargat [Wargat]; Mendel Abramowicz [Mendel Abramowicz]; Pinkwas [Pinkwas]; Kazimierz Kowalski [Kowalski]; Bartosz Mendal [Mendal]; Jędrzej Tokarz [Tokarz]; Andrzej Pełka [Pełka]; Łucja Pełkowa [Pełka]; Jakub Witkowski [Witkowski]; Katarzyna Witkowska [Witkowski]; Szymon Frankiewicz [Frankiewicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Wojciech Tokarz [Tokarz]; Jakub Łysko [Łysko]; Andrzej Sadowski [Sadowski]; Jan Słusarczyk [Ślusarczyk]",
        "opis_pozycji": "Dokończenie komplanacji w cechu szewskim (cechmistrze mają tydzień siedzieć w więzieniu i oddać 6 zł na świecę i oliwę, wadium 20 grzywien i tydzień więzienia za obrazę Stanisława Kidacza); protestacja Marka Wargata (poniedziałek przed św. Tomaszem 1727) przeciw żydowi Mendlowi Abramowiczowi o pobicie kijem, rozdarcie koszuli i wybicie okna oraz pobicie przez żonę Mendla przed Pinkwasem (świadek syn Kazimierza Kowalskiego); intromisja ogrodu Berauskiego (między miedzami Bartosza Mendala i Jędrzeja Tokarza) kupionego przez Andrzeja i Łucję Pełków od Jakuba i Katarzyny Witkowskich za 40 zł (obecni: Szymon Frankiewicz, Wawrzyniec Pilaszkiewicz, Wojciech Tokarz, Jakub Łysko, Andrzej Sadowski, woźny Jan Ślusarczyk).",
        "kwoty_podatki": "6 zł; 20 grzywien; 40 zł",
        "transkrypcja": (
            "260\n"
            "...do Cechu maią za to karę w więzieniu tydzień siedzieć, iednak Kościołowi y Podcechmistrz oddać zł: 6 na Świecę y Oliwy... zadanie Uczciwemu Stanisławowi Kidaczowi co mu Panowie Cechmistrze zadali to on im przy Komplanacyi darował. Także waruie się inquantum by oni czyli w Cechu czyli od innego człowieka zadane było na takowego zakład się Grzywien 20 y więzienia tydzień siedzieć to się y Panowie Cechmistrze powinni będą z urzędu zdjąć czy będą Cechmistrzami czyli nie.\n"
            "Actum Coram Officio Composito Feria 2da ante Festum Sancti Thomae Apostoli 1727.\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Marek Wargat solennie się protestował przeciw Niewiernemu Mendlowi Abramowiczowi który protestanta zbił dwa razy kijem w bok prawy, uderzył w policzek prawy, nogą, koszulę podarł, w Domostwie Jego okno wybił y bić więcej protestanta aż przez Rynek z wielkim krzykiem uciekał przed Pinkwasem rzeźnikiem. Jego Małżonka protestanta uderzyła y tamże przed zięciami Pinkwasowemi biła, co się świadczy Kazimierza Kowalskiego synem.\n"
            "Sub Eodem Actu\n"
            "Intromissya Ogrodu nazwanego Berauskiego leżącego między miedzami według strony Uczciwego Bartosza Mendala z drugiey strony Uczciwego Jędrzeja Tokarza który to Ogród kupił Uczciwy Andrzej Pełka y Łucya Małżonkowie u Uczciwych Jakuba Witkowskiego y Katarzyny Małżonków za Summę złotych Nro 40 na którey Intromissyi byli Sław[etni] Mężowie Szymon Frankiewicz, Wawrzyniec Pilaszkiewicz Burmistrze, Woyciech Tokarz, Jakub Łysko Ławnicy, Andrzej Sadowski Pisarz, którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Jana Słusarczyka Woźnego Mieyskiego pod Zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 531,
        "plik": "35_40_0_1_26_531_2063537.jpg",
        "pagina": "fol. 260v (260v)",
        "rok": 1727,
        "kategoria": "Dekret / Manifestacja / Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Maryasz Tokarczyk [Tokarczyk]; Andrzej Pełka [Pełka]; Jan Zdyb [Zdyb]; Leyba Herszkowicz [Leyba Herszkowicz]; Wawrzyniec Rymarczyk [Rymarczyk]; Paweł Rymarczyk [Rymarczyk]",
        "opis_pozycji": "Dylacja (środa przed św. Tomaszem 1727) w sprawie Maryasza Tokarczyka i małżonki przeciw Andrzejowi Pełce młynarzowi podleskiemu i małżonce o wieprza i marchew; manifestacja Jana Zdyba (piątek przed św. Tomaszem 1727) przeciw żydowi Leybie Herszkowiczowi o nieprzybycie do przysięgi mimo dwukrotnego stawienia się (straty na jarmarkach czapek); obdukcja ran Wawrzyńca Rymarczyka (poniedziałek po Bożym Narodzeniu 1727) z dwoma ranami głowy aż do kości; początek zeznań 1. świadka Pawła Rymarczyka z Kraśnika o bójce u Szuberta [?].",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 260v\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 4ta ante Festum Sancti Thomae 1727 A[nn]o.\n"
            "W sprawie y Akcyi między Uczciwym Maryaszem Tokarczykiem y Małżonką Jego Aktorami a Pozwanym U. Andrzeiem Pełką Młynarzem pod Mieyskim y Małżonką Jego w tey sprawie daie się dylacya do Piątku blisko przyszłego aby pozwani świadectwo stawili że dawali wieprzowi jeść osypkę y marchew przez niedziel trzy to aby pod temi terminami na piątek blisko przyszły bez pozwów stawali.\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sancti Thomae Apostoli 1727.\n"
            "Manifestatio Honesti Joannis Zdyb Contra Infidelem Leyba Herszkowicz który to Manifestant stanąwszy do Juramentu po dwa razy, po którego coby Obwiniony odszedł, posyłał aby go Juramentu z Dekretu naznaczonego słuchał, wymawiał się swemi robotami czapek na Jarmarki robiąc że czasu nie miał przez co Manifestant wielką szkodę miał.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 2da post Festum Nativitatis Christi D[omi]ni Proxima 1727.\n"
            "Obductio Vulnerum Uczciwego Wawrzyńca Rymarczyka który takowe pokazał rany naprzód w głowie raz na prawey stronie nad uchem wzdłuż o trzy członki przecięty aż do kości.\n"
            "Sub Eodem Actu\n"
            "1mus Testis U. Paweł Rymarczyk z Kraśnika sub Juramento hæc Formalia recognovit że ia idąc z Bratem w Rynku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 532,
        "plik": "35_40_0_1_26_532_2063609.jpg",
        "pagina": "fol. 261r (261)",
        "rok": 1727,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Paweł Rymarczyk [Rymarczyk]; Wawrzyniec Rymarczyk [Rymarczyk]; Grześko [Grześko]; Marcin Zdyb [Zdyb]; Maryasz Rymarczyk [Rymarczyk]; Lachowski [Lachowski]; Piotr Witkowski [Witkowski]",
        "opis_pozycji": "Dalszy ciąg zeznań świadków w sprawie pobicia Wawrzyńca Rymarczyka: dokończenie zeznania Pawła Rymarczyka (spór o siano, wywołanie przez Grześka pocztowego Jmci Pana Rotmistrza, który rzucił się z szablą na brata i ojca, pobił żerdzią i chciał ciąć szablą, krzycząc że szlachciców nie szanuje); zeznanie 2. świadka Marcina Zdyba (szedł z Maryaszem i widział jak Grześko pocztowy wyłamał żerdź, rozmawiał z panem Lachowskim [lub Witkowskim?] przy płocie, uderzył go żerdzią aż padł, a potem dobył szabli i ciął w głowę).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "261\n"
            "pana z Obducentem tom widział... Jego y mówił mu tak, że kiedyś ia woził siano... mówiłes mi że ia ci wóz potrąbię aż że ia siebie... od Jmci Pana Rotmistrza że się potrąbię, potem syn idzie... Chałup czyią, ato oto że goni wół z siana z gołą szablą, albo... nie może ogrodzić siana coby mu bydło nie wlazło, tak y ia gdy podczas stodoły niezamknę a świnia albo bydło wlezie a szkody mi nacyni to przepadnie... idź ty sobie chłopie pilno thunswocie ia do ciebie nie gadam, na nim odpowiedział że albo idź albo nie idź, potem wziął kołek w rękę y siedł za nim. Grześko przybiegłszy do Obducenta bił żerdzią a zgi pocztowy przyszedłszy... do Ojca do niego który stał nad Oycam z gołą szablą y wełnął był pocztowy tak przytkoczył dobywszy szabli zaciął go w głowę, tych zaś słów nie słyszałem żeby miał mówić Obducent przeciw Wiarę Szlachecką że iako Tatarom służycie y wyście sami Poganie.\n"
            "Sub Eodem Actu\n"
            "2dus Testis U. Marcin Zdyb Sub Juramento recognovit Iż z kościoła idąc z Maryaszem idąc tom widział alem nie słyszał z czego się Okazya wszczęła, tylkom to widział co Grześko pocztowy Jmci Pana Rotmistrza ułamał kawałek żerdzi a rozmawiał się z Szlachetnym Witkowskim mając kołek w ręku z płota żerdzianego y wyzywał go w podwórze lepiej spróbujemy się z sobą, ponieważ z ciebie pana krowia a ia piechotą idę że ty chłopie thunswocie szelmo ia do ciebie sprawy nie mam, w tym razie Grześko Jego uderzył żerdzią aż padł o ziemię a ten drugi sługa dziadowy dobywszy szabli y ciął w głowę na ziemi, innych słów nie słyszałem tylko że to rzekł tu zeznał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 533,
        "plik": "35_40_0_1_26_533_2064280.jpg",
        "pagina": "fol. 261v (261v)",
        "rok": 1728,
        "kategoria": "Protestacja / Reprotestacja",
        "osoby_i_podmioty": "Szymon Frankiewicz [Frankiewicz]; Stanisław Relianek [Relianek]; Jakub Łysko [Łysko]; Piotr Relianek [Relianek]",
        "opis_pozycji": "Pierwsze wpisy z 1728 r. (piątek po Trzech Królach 1728): solenna protestacja prezydenta Szymona Frankiewicza przeciw Stanisławowi Reliankowi o bójkę i zniewagę w karczmie u Żyda Jakuba Łyski (Relianek rzucił się na prezydenta, wydarł rękaw, wybił dwa członki palca); reprotestacja Stanisława Relianka przeciw Szymonowi Frankiewiczowi o pobicie w karczmie i zelżenie jego żony; druga reprotestacja Stanisława Relianka przeciw Szymonowi Frankiewiczowi o pomówienie ojca o kradzież po młynach i w stodole ze świecami wraz z bratem.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Coram Officio Crasnicensi Composito Feria 6ta post Festum SS. Trium Regum 1728 A[nn]o. 261v\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław[etny] Szymon Frankiewicz na ten czas Prezydent Kras[nicki] który się solennie protestował przeciw Uczciwemu Stanisławowi Reliankowi iż on przeciw Panowi dawszy okazyą U. Niewierney Kielmanowey Żydowey, dopiero co przyszedłszy y siadłszy sobie u Jakuba Żydowskiego tam go Protestant... miodem swym, także y On kazał sobie dać miodu co mu Żydówka dała to On skosztowawszy aby ludzie nie pili miodu... wody y... nie pił tey wody ale za ludzką pracą piię, za co protestant dał w gębę U. Stanisławowi Reliankowi a Relianek protestanta za czuprynę wziąwszy targał na co protestant ma świadectwo y włosy swe potargał, skórę mu wyrwał, rękę mu wybił y... nadkręcił, członki dwa zbił...\n"
            "Sub Eodem Actu.\n"
            "Reprotestował się solennie U. Stan. Relianek przeciw Sław. Frankiewiczowi który przyjechał się ze mną mówił co miary do glądu i trunek za wodę przedaię, znać ci nie niesłusznie chyba za ludzką pracą piię, w tym skoczywszy do mnie dał mi w gębę aż mnie krew oblała... bił mnie za czuprynę wziąwszy aż mi członki wybił y oko podbił od którego pobicia żona przybiegłszy zapasiła mię... z rąk mnie ocierała to przy żonie mey małżonce... w oczy mi plwał z mówił zuchwale chciał mi gębę y bić w gębę.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Relianek reprotestował się przeciw Sław. Szymonowi Frankiewiczowi na ten czas Prezydentowi Crasnicenskiemu który zadał reprotestantowi że Jego Rodzic był zaskarżony po młynach y w stodole swey świecami z Bratem swym, kradnąc worki zakopił od spodu, na towarach..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 534,
        "plik": "35_40_0_1_26_534_2063616.jpg",
        "pagina": "fol. 262r (262)",
        "rok": 1728,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Lachman Słomka [Lachman Słomka]; Szymon Frankiewicz [Frankiewicz]; Franciszek Frankiewicz [Frankiewicz]; Jan Iwaśnicki [Iwaśnicki]; Jakub Trojczak [Trojczak]",
        "opis_pozycji": "Dekret przed św. Fabianem i Sebastianem 1728 r. w sprawie Żyda Lachmana Słomki przeciw wdowie Szymonowej Frankiewiczowej [lub Szymonowi Frankiewiczowi i synowi?] o dług 34 zł 15 gr (12 zł przy chorobie żony, 22 zł na trunek i inne rzeczy, w tym 16 zł i 6 zł gotówki oddanej — nakaz zapłaty 6 zł i spłaty reszty według zapisu); dekret (poniedziałek przed św. Agnieszką 1728 r.) z powództwa szlachetnego Pana Iwaśnickiego podstarościego kraśnickiego przeciw Jakubowi Trojczakowi o wywiezienie pasieki z lasu grabowego (nakaz niebywania w lesie i dwa dni więzienia).",
        "kwoty_podatki": "34 zł 15 gr; 12 zł; 22 zł; 16 zł; 6 zł",
        "transkrypcja": (
            "Actum Coram Officio Composito... ante Festum SS. Fabiani et Sebastiani 1728 A[nn]o. 262\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomką Aktorem a Pozwanemi U. Szymonową Frankiewiczową [lub Szymonem Frankiewiczem] Wdową ato ratione długu zł: Nro 34 gr 15 który to pozwany zaciągnął od Aktorki w chorobie żony swoiey zł: 12. Item zaciągnął tenże pozwany który się miał żenić w Aktorki złotych Nro 22... różnemi czasy nabrał zł: 16 gdzie... go pozwana negowała żem ia o tym niewiedziała gotowych zaś złotych 6 przy których była pozwana y przyznała że ich przy mnie brał radząc w drogę. Sąd Ninieyszy Sprawy między stronami przesłuchawszy nakazuie stronie Aktorowey aby się tym Zapisem który ma od Pozwanego na dług... tym czasem kontentowała dokąd nie będzie uspokojona, gotowych zaś złotych 6 ma oddać pozwana Aktorce da Bóg doczekać w Post wstąpiwszy po oddaniu tych złotych 6ciu Aktorka ma pozwaną wolne prawo inquantum Jego Małżonka niebędzie Szymona Frankiewicza.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 2da ante Festum Sanctae Agnetis 1728 A[nn]o.\n"
            "W sprawie y Akcyi między Panem Iwaśnickim Podstarościm Kraśnickim Aktorem a Pozwanym U. Jakubem Trojczakiem ato ratione że wywiózł z lasu Pasieki naciąwszy grabowych co chłopa... Macka syn dał znać Aktorowi. Sąd Ninieyszy sprawę wyrozumiawszy nakazuie Pozwanemu aby nigdy tam w lesie niebywał pod rygorem y drugim aby opowiadał aby niebywali z siekierą... dwa dni więzienia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 535,
        "plik": "35_40_0_1_26_535_2064212.jpg",
        "pagina": "fol. 262v (262v)",
        "rok": 1728,
        "kategoria": "Protestacja / Taksa / Replika",
        "osoby_i_podmioty": "Kazimierz Frankiewicz [Frankiewicz]; Wojciech Frankiewicz [Frankiewicz]; Marcinowa Cwiekowa [Cwieka]; Andrzej Jankowicz [Jankowicz]; Jędrzej Zmigra [Zmigra]; Jacek Sekulakowski [Sekulakowski?]; Szymon Frankiewicz [Frankiewicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Wilczyński [Wilczyński]; Stanisław Relianek [Relianek]; Jakub Łysko [Łysko]",
        "opis_pozycji": "Protestacja Kazimierza i Wojciecha Frankiewiczów (wtorek przed św. Agnieszką 1728) przeciw Marcinowej Cwiekowej o pomówienie o pobicie dziecka i brata; taksa sukni niebieskiej po śp. Andrzeju Jankowiczu zastawionej przez jego żonę i matkę u Jacka Sekulakowskiego [?] na 20 zł i koszuli (obecni burmistrzowie: Szymon Frankiewicz, Wawrzyniec Pilaszkiewicz, Adam Wilczyński); obszerna replika prezydenta Szymona Frankiewicza (piątek po św. Agnieszce 1728) na protestację Stanisława Relianka (wyjaśnienie zdarzeń u Jakuba Łyski i zaprzeczenie zarzutom wobec dziada i stryja Relianka oraz o paleniu w stodole i młynie i podbieraniu worków).",
        "kwoty_podatki": "20 zł",
        "transkrypcja": (
            "Sub Eodem Officio Praesidentiali Feria 3tia ante Festum Sanctae Agnetis 1728 262v\n"
            "Przed tymże Urzędem personaliter stanąwszy U. Kazimierz Frankiewicz y Woyciech Frankiewicz Młodziani solennie się protestowali przeciw Uczciwey Marcinowey Cwiekowey która protestantom zadała iż pobili dziecko niewinne oraz Brata mego... na to świadectwo maią.\n"
            "Sub Eodem Actu.\n"
            "Taxa Sukni Niebieskiey Uczciwego Andrzeja Jankowicza którą zastawiła Małżonka Jego z Matką swoią Andrzejową Żmigrą u Jacka Sekulakowskiego którą Suknię otaksowali za złotych Nro 20 y koszulę na którey taxie byli Sław[etni] Mężowie Szymon Frankiewicz, Wawrzyniec Pilaszkiewicz, Adam Wilczyński Burmistrze Krasniccy.\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sanctae Agnetis Virginis et Mar: 1728.\n"
            "Przed tymże Urzędem będąc citowany Sław. Szymon Frankiewicz do Protestacyi sub Actu Feria 6ta post Festum Trium Regum eodem Anno na którą Protestacyą Pomieniony Pan Frankiewicz takową replikę uczynił: primo że przyszedłszy do niegowinny Jakub Łysko... tam się przenocował przed dniem... siedząc na ławie to mówił... co iest w Protestacyi opisano... takową replikę uczynił Sław. Szymon Frankiewicz że tak mówił coby mi gorzey było... Jego Dziadowi y Stryjowi aniżeli mnie... co palił w stodole y we młynie z ogniem... a w stodole palił ale to we młynie świecił worki... z korcom za co worki podbierał... Relianek za... odpowiedź na to takową replikę że..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 536,
        "plik": "35_40_0_1_26_536_2064190.jpg",
        "pagina": "fol. 263r (263)",
        "rok": 1728,
        "kategoria": "Dekret / Obdukcja / Elekcja",
        "osoby_i_podmioty": "Jakub Łysko [Łysko]; Maryanka Podolska [Podolska]; Michał Żminda [Żminda]; Stanisław Relianek [Relianek]; Szymon Frankiewicz [Frankiewicz]; Adam Wilczyński [Wilczyński]",
        "opis_pozycji": "Dokończenie repliki ze skanu poprzedniego (o Jakubie Łysce i 40/45 zł na Bandziaskach); dekret w sprawie Maryanki Podolskiej przeciw Michałowi Żmindzie o dług 6 zł na jęczmień i 1 zł 6 gr długu przyznanego (nakaz zwrotu 3 zł i 1 zł 6 gr); obdukcja ran Stanisława Relianka (głowa, lewe oko, ucho, żebro) zadanych przez Szymona Frankiewicza; obdukcja Szymona Frankiewicza (ręka i noga nad kolanem); ważna zapiska urzędowa: «Dnia 24 Stycznia 1728 Odebrał Prezydencyą Sław. Adam Wilczyński od Sław. Szymona Frankiewicza».",
        "kwoty_podatki": "40 zł; 45 zł; 6 zł; 1 zł 6 gr; 3 zł; 13 szelągów",
        "transkrypcja": (
            "263\n"
            "...albo... musi podkopane dać były albo zł 40 albo 45... Jakub Łysko na Bandziaskach.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Maryanką Podolską Aktorką a Pozwanym Sław. Michałem Żmindą ato ratione długu zł: Nro 6 które wziął pozwany od Aktorki na jęczmień, Item za... przyznanego długu zł: 1 gr 6 na co dał pozwany jęczmienia ko[rcy] 3, którego zaś pozwany oddawał ż[ydowi?]... Sąd Ninieyszy Sprawy między stronami wyrozumiawszy nakazuie aby to co nadbrał nad jęczmień y przyznanego długu 1 zł 6 gr dług aby oddał od Aktu dzisieyszego za tydzień to iest długu zł: 3 gr 13 szeląg 1 y Koszta Prawne.\n"
            "Sub Eodem Actu.\n"
            "Obductio ran Uczciwego Stanisława Relianka naprzód na głowie na rogu głowy na prawey stronie raz siny y krwią zaszły, oko lewe podbite sine y krwią zaszłe, z lewey strony na rogu głowy ocierzek długi siny y krwią zaszły, jagoda sina zdarta y krwią zaszła, za uchem lewym raz zdrapany, o... szyia którym razom daie winę Sław. Szymonowi Frankiewiczowi.\n"
            "Sub Eodem Actu.\n"
            "Obductio Sławetnego Szymona Frankiewicza który takowe pokazał rany: na prawey ręce członków trzy zbitych y na prawey nodze nad kolanem nogawica właśnie iak nożem przecięta y ciało sine y krwią zaszłe.\n"
            "Dnia 24 Stycznia 1728 Odebrał Prezydencyą Sław. Adam Wilczyński od Sław. Szymona Frankiewicza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 537,
        "plik": "35_40_0_1_26_537_2063715.jpg",
        "pagina": "fol. 263v (263v)",
        "rok": 1728,
        "kategoria": "Inkwizycja / Ugoda / Dylacja / Manifestacja",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Jadwiga Kozłowska [Kozłowska]; Maryanka [Maryanka]; Małgorzata [Małgorzata]; Jan Rodzonek [Rodzonek]; Wojciech Jardzyk [Jardzyk]; Maryanka Szymonowa [Szymonowa]; Łukasz Wójcik [Wójcik]; Stanisław Relianek [Relianek]; Jakub Łysko [Łysko]",
        "opis_pozycji": "Inkwizycja po Nawróceniu św. Pawła 1728 z instancji Wawrzyńca Pilaszkiewicza (zeznanie Jadwigi Kozłowskiej o zrywaniu trawy w ogrodzie u Maryanki); dobrowolna ugoda Jana Rodzonka z Maryanką o dług 14 zł płatny w dwóch ratach (9 zł we środę po Niedzieli Kwietnej i 5 zł później) oraz ćwierć tatarki; dylacja Jana Rodzonka z Wojciechem Jardzykiem o porwanie i wadium; dylacja Maryanki Szymonowej z Łukaszem Wójcikiem o 4 zł 15 gr za jęczmień; manifestacja Stanisława Relianka przeciw Jakubowi Łysce.",
        "kwoty_podatki": "14 zł; 9 zł; 5 zł; 4 zł 15 gr",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali post Festum S. Pauli 1728 A[nn]o. 263v\n"
            "Na Instancyą Sław. Wawrzyńca Pilaszkiewicza B[urmistrza] D[ep.] wysłuchana iest Inkwizycya.\n"
            "Jadwiga Kozłowska tacto pectore hæc Formalia recognovit: Iż ia będąc w sługach u Maryanki to mi rozkazywała abym żęła trawę na Ogrodzie Jego co mnie raz zastawszy P. Pilaszkiewicz otrochę miał... nie pobił, to żem żęła tam po to trawa była y Małgorzaty Maryu... także tam rżnęła, prawda żem słyszała od Maryanki co mi mówiła że czego się boisz... ia sama dawałam... y masz za to...\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy U. Jan Rodzonek y z Niewierną Maryanką dobrowolnie się y publicznie porachowali się który to Maryance został winien długu złotych Nro 14 które obligował oddać dwiema ratami pierwszy raz zł: Nro 9 w post wstąpiwszy po Niedzieli... drugi raz na Kwietny tydzień w tymże Roku y od poczekania ćwierć tatarki odda Maryance w przeszłym czasie.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U. Janem Rodzonkiem Aktorem a Pozwanym U. Woyciechem Jardzykiem ato ratione potrącenia węgła y wywoływania na siebie dawnych rzeczy które są sub Vadio opisane więc na to aby z obu stron świadectwo stawili pod temi terminami aby bez pozwów stawali na środę blisko przyszłą.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Maryanką Szymonową Aktorką a Pozwanym U. Łukaszem Wuycikiem daie się dylacya do środy blisko przyszłey aby aktorka stawiła świadectwo tego Walca iako jęczmień był po zł 4 gr 15 pod temi terminami aby stawały obydwie strony bez pozwów.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Relianek manifestował się przeciw Sław. Jakubowi Łyskowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 538,
        "plik": "35_40_0_1_26_538_2063687.jpg",
        "pagina": "fol. 264r (264)",
        "rok": 1728,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Juda Lejmanowicz [Juda Lejmanowicz]; Kazimierz Tokarczyk [Tokarczyk]; Stanisław Relianek [Relianek]; Jakub Łysko [Łysko]",
        "opis_pozycji": "Dokończenie manifestacji z poprzedniego skanu oraz sentencja łacińska; dekret w sprawie żyda Judy Lejmanowicza przeciw Kazimierzowi Tokarczykowi o dług 2 zł 15 gr (dylacja do piątku); szczegółowy dekret (piątek po Nawróceniu św. Pawła 1728) w sprawie Stanisława Relianka przeciw Jakubowi Łysce o pomówienie ojca o kradzież worków ze świecami we młynie i stodole (Relianek oczyszczony przysięgą; Jakub Łysko skazany na przeprosiny, 12 grzywien dla sądu i 4 zł na Bractwo Różańcowe oraz tydzień więzienia).",
        "kwoty_podatki": "2 zł 15 gr; 12 grzywien; 4 zł",
        "transkrypcja": (
            "264\n"
            "...się tego obligował y świadectwo...\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Conversionis S. Pauli 1728 A[nn]o.\n"
            "W sprawie y Akcyi między Niewiernym Judą Lejmanowiczem Aktorem a Pozwanym U. Kazimierzem Tokarczykiem ato ratione długu zł: dwóch gr 15 w tey sprawie daie się dylacyi do Piątku blisko przyszłego aby Aktor stawił brata swego syna a Pozwany aby stawił swą Małżonkę pod temi terminami aby bez pozwów stawali.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między U. Stanisławem Reliankiem Aktorem a Pozwanym Sław. Jakubem Łyskiem ato ratione zadania swoiego dziadostwa iako to... w Brodziey opisano y z ust pozwanego słyszano y zapisano iako by miał Aktor kradzież zakopać w worku z świecami bractwami we młynie y w stodole swoy świrek na co miał dylacyą pozwany aby świadectwo stawił na poniedziałek blisko przeszły ani sam nie stanął ani świadectwa nie stawił. Item miał na środę pozew o stawienie świadectwa y tego niestawił. Sąd Ninieyszy Sprawy między stronami przesłuchawszy nakazuie aby Aktor... w Piątek da Bóg przyszły przysiągł in hanc Juramenti rotham iako kradzieży braterskiey workiem nie zakopał ani księgami dwury nie zakładał, ani tych pieniędzy które były na wierzchu skarbony nie brał ale do skarbony szedł... quantum by zaś wziął tych pieniędzy do rąk swoich... przysiądz iako ich na swą własną potrzebę nie obrócił. Bractwa po wykonaniu Juramentu Aktor wolnym... który imponit pozwanemu zaś lubo zaskarżył że zadane a niedokazał ani świadectwa niestawił a do tego z... do nosił ani Ich Mciów Braci ani urzędowi się na Gospodzie nie porozumieli, ani się potem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 539,
        "plik": "35_40_0_1_26_539_2064156.jpg",
        "pagina": "fol. 264v (264v)",
        "rok": 1728,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Jakub Łysko [Łysko]; Wojciech Jardzyk [Jardzyk]; Jakub Rodzonek [Rodzonek]; Maryanka [Maryanka]; Szymon Dudkowski [Dudkowski]; Jan Grymuza [Grymuza]",
        "opis_pozycji": "Dokończenie dekretu w sprawie Relianka z Łyską (12 grzywien dla urzędu, 4 zł dla Bractwa Różańcowego i tydzień siedzenia z publicznym przeproszeniem); dekret w sprawie Wojciecha Jardzyka i małżonki przeciw Jakubowi Rodzonkowi (ponowienie wadium 20 grzywien i tydzień więzienia); dekret (piątek po Nawróceniu św. Pawła 1728) Maryanki przeciw Szymonowi Dudkowskiemu o dług za drzewka i trunki (łącznie 25 zł, spłacone 17 zł 29 gr, reszta 7 zł 1 gr — dylacja do 13 lutego); początek dekretu Maryanki przeciw Janowi Grymuzie o 11 zł 28 gr (spłacone 4 zł, reszta 7 zł 28 gr — dół karty częściowo ukruszony).",
        "kwoty_podatki": "12 grzywien; 4 zł; 20 grzywien; 19 zł; 12 zł; 6 zł; 7 zł 21 gr; 25 zł; 17 zł 29 gr; 7 zł 1 gr; 11 zł 28 gr; 4 zł; 7 zł 28 gr; 3 zł 29 gr",
        "transkrypcja": (
            "264v\n"
            "...winy nieodpuszczonych grzywien 12... oddać maią na Bractwo Różanca SS... 4... i do więzienia tydzień siedzieć y... ma pozwany... uczynić przed sądem... przeprosić... publiczną... u ludzi uczynić.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U. Woyciechem Jardzykiem y Małżonką Jego Aktorami a Pozwanym U. Jakubem Rodzonkiem ato ratione powadzenia się między sobą czego sobie dokumentem ani świadkami nie dowiedli. Sąd Ninieyszy Sprawy między stronami zważywszy powtórnie Vadia na nich wymierzone zapisuie że która strona okazyą da strona ma dać Grzywien Nro 20 y Niedziel dwie siedzieć.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Conversionis S. Pauli Proxima 1728 A[nn]o.\n"
            "W sprawie y Akcyi między Niewierną Maryanką Aktorką a Pozwanym U. Szymonem Dudkowskim ato ratione długu za drzewka za który należało zł: 19 na co pozwany dał zł: 12. Item za trunek trunkiem nabrał należy się do tego długu złotych 6. Item nabrał trunkiem na złotych Nro 7 y na gr 21 to uczyni wszystkiej Summy Aktorowey zł: 25 gr 21 na co dał pozwany zł: 17 gr 29 restat zł: 7 gr 22. W tey sprawie daie się dylacyi do Piątkowego dnia w Post do dnia 13 Lutego aby pozwany Cechmistrzom wyznaczony bez pozwu według dylacyi na czas naznaczony stanął.\n"
            "Sub Eodem Actu\n"
            "W Akcyi między tąż Maryanką Aktorką a Pozwanym Janem Grymuzą ato ratione długu zł: 11 gr 28... dał pozwany zł: 4 restat zł: 7 gr 28... po zł: 3 gr 29..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 540,
        "plik": "35_40_0_1_26_540_2063943.jpg",
        "pagina": "fol. 265r (265)",
        "rok": 1728,
        "kategoria": "Protestacja / Manifestacja / Obdukcja",
        "osoby_i_podmioty": "Marcinowa Kępina [Kępa]; Jakub Łysko [Łysko]; Adam Wilczyński [Wilczyński]; Stanisław Relianek [Relianek]; Janowa Barankowiczowa [Barankowicz]",
        "opis_pozycji": "Dokończenie poprzedniego wpisu (po jarmarku w Kraśniku); widzenie protestacji Marcinowej Kępiny o dogonienie złodzieja z czapką pod Starym Browarem i przyprowadzenie do Pastewnego; protestacja Jakuba Łyski przeciw Adamowi Wilczyńskiemu o zbicie z żerdzią przy sprawie Relianka i kondemnatę; manifestacja Stanisława Relianka o gotowość do przysięgi przeciw Jakubowi Łysce; obdukcja ran Janowej Barankowiczowej (poniedziałek po św. Apolonii 1728): w głowę, rękę prawą i lewą oraz krew pod łopatką.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "265\n"
            "...na zaiutrz po kraśnickim Jarmarku... do placu niedopłacił ma wolne prawo... należy uskarżać.\n"
            "Sub Eodem Actu.\n"
            "Videnda Protestationis U. Mar. Kępiny który niewinno aż do Starego Browaru tam dogoniwszy na drodze... go szarpali y przyprowadzili iako Złodzieia do Pastewnego którey się ta czapka nalazła y o tym oddaniu było.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Jakub Łysko solennie się protestował przeciw Sław. Adamowi Wilczyńskiemu iż protestant będąc przypozwany na Poniedziałek Przeszły a Pan Wilczyński zbił protestanta z żerdzią przeszkadzał mu stawać do sprawy mówiąc żeby... Małżonki protestanta aby do 20go sprawę wszyscy trzymali gdyż z niemi chodzi Relianek y miodem ich traktuje za co protestant kondemnatę popadł.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stan. Relianek manifestował się przeciwko... będąc gotowym do Juramentu a Sław. Jakub Łysko słuchać tego Juramentu niechciał ale się referował do dalszego czasu iako iest wyżey w protestacyi opisano.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum S. Apoloniae Virginis et Martiris 1728.\n"
            "Obductio ran Sław. Janowey Barankowiczowey która takowe pokazała rany naprzód w Biegę Niedzielną była uderzona w głowę kilka razy, potem żądana na ręce prawey pokazała razów trzy sinich y krwią zaszłych, na ręce lewey nad łokciem raz siny krwią zaszły, obok piersi o trzy członki wzdłuż na plecach..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 541,
        "plik": "35_40_0_1_26_541_2063912.jpg",
        "pagina": "fol. 265v (265v)",
        "rok": 1728,
        "kategoria": "Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Janowa Barankowiczowa [Barankowicz]; Mikołaj Okuń [Okuń]; Jan Jaconiak [Jaconiak]; Kazimierz Rokita [Rokita]; Mikołaj Grymek [Grymek]; Szymon Dudek [Dudek]; Piotr Potokowicz [Potokowicz]; Kazimierz Stachowicz [Stachowicz]; Mikołajowa Okuniowa [Okuń]",
        "opis_pozycji": "Dokończenie obdukcji Janowej Barankowiczowej (pobicie przy bramie przez pana Myślickiego? w sporze o 20 zł); inkwizycja (środa przed Niedzielą... 1728) z instancji Mikołaja Okunia cechmistrza szewskiego: zeznanie 1. świadka Jana Jaconiaka ze wsi Suchyni o bójce (Kazimierz Rokita uderzył Mikołaja Grymka, Szymon Dudek i Piotr Potokowicz w bójce, Kazimierz Stachowicz pobił Grymka w głowę, nadeszła Mikołajowa Okuniowa z obroną i sama została pobita pod słupem, a Grymek zrzucił czapkę).",
        "kwoty_podatki": "20 zł; 100 zł",
        "transkrypcja": (
            "265v\n"
            "...wielmożnego Jmci Pana... Pana y Dobrodzieia Naszego... przybywszy do Domu swego obducentka... w domu swym nienocowała tenże Pan Myślicki uderzył obducentkę dwa razy za ucho y mówił... kazał... dawaj mi pieniądze co miała obducentka gotowe zł: Nro 20 y odbierała mu ie.\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Dominicam Proxima 1728 A[nn]o.\n"
            "Na instancyą Sław. Mikołaja Okunia Cechmistrza Szewskiego y B[raci]... wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy.\n"
            "1mus Testis Pracowity Jan Jaconiak ze wsi Suchyni gdzie wójt sub Juramento hæc Formalia recognovit: Iż ia to widziałem co Kazimierz Rokita uderzył Mikołaja Grymka com najlepiej widział bo trzeźwy byłem... ieden z synów zaraz uciekł do sieni, Drugiego U. Szymona Dudka za czuprynę wzięli wytargali y cybuch mu w gębę wbili, Trzeciego U. Piotra Potokowicza chwycili go y mówiące mu Potokowiczu że ty bracie masz z... mnie wygodę tak w naprawkach tak y w nowiznie... co winien to ci dam y sto złotych a iednak... Czwartego U. Kazimierza Stachowicza... wziąwszy mu czapkę... y dał mu ią w rękę potem za czuprynę podciąwszy targał tom widział że ze dwa razy uderzył w głowę, w tym chałasie zginęła Czapka Grymkowi na to nadchodzi Chałas Mikołajowa Okuniowa, Mikołaj Grymek chciał ią podwoić... mówiąc do niey że m..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 542,
        "plik": "35_40_0_1_26_542_2063860.jpg",
        "pagina": "fol. 266r (266)",
        "rok": 1728,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Mikołaj Grymek [Grymek]; Mikołaj Okuń [Okuń]; Jan Gołos [Gołos]; Maryanka [Maryanka]; Andrzej Rzepka [Rzepka]; Wojciech Michocki [Michocki]; Piotr Potokowicz [Potokowicz]; Kazimierz Stachowicz [Stachowicz]; Kazimierz Rokita [Rokita]; Wawrzyniec Bartnik [Bartnik]",
        "opis_pozycji": "Dokończenie zeznania o bójce u Okuniów i braku obelg przeciw Administratorowi, Magistratowi i szewcom; inkwizycja z instancji Mikołaja Grymka (tegoż dnia): zeznanie 1. świadka Jana Gołosa (spotkanie u Maryanki na stypie po pogrzebie, Andrzej Rzepka wzywał do ugody); zeznanie 2. świadka Andrzeja Rzepki (bójka z udziałem Wojciecha Michockiego, Piotra Potokowicza, Kazimierza Stachowicza i Kazimierza Rokity; po zajściu poszli do cechmistrza tkackiego); początek zeznania 3. świadka Wawrzyńca Bartnika.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "266\n"
            "...moiego syna czapka zginęła co od siebie odepchnęła... w szyię do niey dał... dwa razy w głowę aż upadła pod ścianą tamtey dawszy pokój do Mikołaja Okunia przybiegłszy czapkę z głowy zdjął y za czuprynę targał, tey zaś niesłyszałem żeby co mówił przeciw Jmci Panu Administratorowi y Magistratowi tudzież y przeciw Szewcom.\n"
            "Actum Coram Officio Advocatiali eadem Die ut supra.\n"
            "Na instancyą Uczciwego Mikołaja Grymka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy.\n"
            "1mus Testis Pracowity Jan Gołos Sub Juramento hæc Formalia recognovit: Iż ia przyszedłszy do Maryanki od Księży gadając pogrzeb kazaliśmy sobie dać pół garca piwa, w tym tam się chałas wszczął, An[drzej] Rzepka wstał na nogi y rzekł do mnie biją Grymka a ia na to rzekł nie ufibay się między nich gdyż masz przy sobie pieniądze byś ich nie stracił tom słyszał że tam między niemi płaszcz... bym nie słyszał żeby kto mówił przeciw Jmci Panu Adm[inistratorowi] albo Urzędowi tudzież y Szewcom.\n"
            "2dus Testis Andrzej Rzepka Sub Juramento hæc Formalia recognovit: Iż ia to widziałem na ten czas kiedym był z Janem Gołosem co Szewcy bili Grymka iak przyszedł Woy[ciech] Michocki to natenczas trzymali go Piotr Potokowicz w pół, Kazimierz Stachowicz trzymał go za czuprynę... Kazimierz Rokita pomagał im, Michocki to obaczywszy uderzył w pięść Rokitę y mówił mu że ci daię to za wczoraysze... zaraz poszli do Cechmistrza Tkackiego na których zeznania...\n"
            "3tius Testis Wawrzyniec Bartnik Sub Juramento hæc Formalia recognovit że ia będąc na ten czas podpiłym ale to pamiętam com widział..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 543,
        "plik": "35_40_0_1_26_543_2064027.jpg",
        "pagina": "fol. 266v (266v)",
        "rok": 1728,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Wawrzyniec Bartnik [Bartnik]; Wojciech Michocki [Michocki]; Jan Chrusielik [Chrusielik]; Mikołaj Grymek [Grymek]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Wawrzyniec Pasiok [Pasiok]; Andrzej Pasionek [Pasionek]; Maryanna [Maryanna]; Szymon Dudkowski [Dudkowski]; Mikołaj Okuń [Okuń]; Mikołaj Skanga [Skanga]",
        "opis_pozycji": "Dokończenie zeznania Wawrzyńca Bartnika i zeznanie 4. świadka Jana Chrusielika w sprawie bójki u Maryanki (Grymek zadarł się po dwa razy, Bartnik nie widział kto kogo uderzył); inkwizycja z instancji Leybusia Ayzykowicza (zeznanie Wawrzyńca Pasioka o Andrzeju Pasionku z sianem i worem); dekret (piątek przed Niedzielą Reminiscere 1728) Maryanny przeciw Szymonowi Dudkowskiemu o dług 6 zł i 2 zł za garce miodu (nakaz zapłaty na Śródpoście); dylacja Mikołaja Okunia i Mikołaja Grymka z Mikołajem Skangą.",
        "kwoty_podatki": "6 zł; 2 zł; 1 zł 10 gr",
        "transkrypcja": (
            "266v\n"
            "...to Szewców... tegom nie słyszał żeby miał mówić przeciw Jmci Panu Admi: albo Magistratowi tylko to widziałem co Michocki uderzył iednego Szewca ale niewiem którego bo go nieznam.\n"
            "4tus Testis Jan Chrusielik hæc Formalia recognovit: Iż ia będąc trzeźwym prawda niebyłem na początku ale na ten czas co się działo to to opowiadam że Grymek po dwa razy zasiadał, zastał Bartnik ale mu Szewcy daiąc okazyą wyszedł do nich tegom nie widział doskonale kto kogo uderzył tylkom widział co się między sobą zetkali y to będzie aż do samego końca alem nie słyszał żeby takie słowo rzekł przeciw Jmci Panu Admi: tudzież Magistratowi.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Leybusia Ayzykowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "Testis U. Wawrzyniec Pasiok hæc Formalia recognovit: Iż tom widział co U. Andrzej Pasionek zawiázane siano zniósł z góry y włożył w worek alem tego nie widział co tam mogło być zawiązano w sianie, iam poszedł do Izby po poczesną a On y potężny... kazał poiechać do domu.\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Dominicam Reminiscere Proxima 1728 A[nn]o.\n"
            "W sprawie y Akcyi między Niewierną Maryanką Aktorką a Pozwanym U. Szymonem Dudkowskim ato ratione długu przynależnego złotych sześciu gr: 2. Sąd Ninieyszy Sprawy między stronami wyrozumiawszy nakazuie aby pozwany te złotych sześć oddał na Śródpoście Aktorce tudzież y za garce dwa dziesięcin 1/10 za trunek drugi raz co wypili zł: 2 aby się pozwany pomiarkował z Bracią a Aktorkę ma... swym długiem oddać y Koszta Prawne.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Mikołajem Okuniem, Grymkiem a Pozwanym Mikołajem Skangą Cechmistrzem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 544,
        "plik": "35_40_0_1_26_544_2063783.jpg",
        "pagina": "fol. 267r (267)",
        "rok": 1728,
        "kategoria": "Dylacja / Manifestacja / Dekret",
        "osoby_i_podmioty": "Mikołaj Okuń [Okuń]; Mikołaj Grymek [Grymek]; Mikołaj Skanga [Skanga]; Andrzej Pasionek [Pasionek]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Michał Żminda [Żminda]; Kazimierz Stachowicz [Stachowicz]; Kazimierz Barankowicz [Barankowicz]",
        "opis_pozycji": "Dokończenie dylacji Okunia i Grymka z Mikołajem Skangą o słowa rzucone na p. Administratora i Magistrat; manifestacja Andrzeja Pasionka przeciw Leybusiowi Ayzykowiczowi o trwonienie czasu na dwukrotnym stawaniu bez aktora; dekret (piątek po św. Macieju 1728 r.) w sprawie Mikołaja Grymka przeciw Michałowi Żmindzie cechmistrzowi szewskiemu ze starszymi braćmi Kazimierzem Stachowiczem i Kazimierzem Barankowiczem (Grymek ma się odprzysiąc z bliższego aktu za tydzień za nieprzystojne słowa przeciw urzędowi i Administratorowi; wadium 14 grzywien — połowa sądowi, połowa miastu — oraz tydzień więzienia).",
        "kwoty_podatki": "14 grzywien",
        "transkrypcja": (
            "267\n"
            "...innemi Bracią ato ratione powadzenia się między sobą pobicia na które pobicie iest świadectwo tylko na te słowa które miał mówić Grymek na P. Administratora tudzież y Magistrat w tey sprawie daie się dylacyi do Poniedziałku blisko przyszłego aby świadectwo stawili Cechmistrze y Bracia y stanęli pod temi terminami bez pozwów.\n"
            "Sub Eodem Actu\n"
            "Manifestatio Honesti Andreae Pasionek Contra Infidelem Leybus Ayzykowicz który manifestant po dwa razy stawał do sprawy będąc pozwanym a Aktor nie stawa przez co ma manifestant po kilka razy od Aktora turbacyą y omieszkania roboty swoiey.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Mathiae 1728 A[nn]o.\n"
            "W sprawie y Akcyi między Uczciwym Mikołajem Grymkiem Aktorem a Pozwanemi Sław. Michałem Żmindą Cechmistrzem Szewskim y Starszemi Braćmi swemi tegoż Rzemiosła iako to Kazimierzem Stachowiczem y Kazimierzem Barankowiczem ato ratione powadzenia się między sobą na Gospodzie przy którym powadzeniu iakoby miał Aktor przeciw Urzędowi y przeciw Jmci Panu Administratorowi mówić nieuczciwe słowa których Aktor neguie, ani świadectwa na to niestawili Pozwani, tylko ono samym oświadczyli. Sąd Ninieyszy między Stronami przesłuchawszy y one skrutyniowawszy na kazanie ponieważ się nie pokazało na Aktora y świadki pod przysięgą tego nie zeznali aby miał takie słowa przeciw Urzędowi y przeciw Jmci Panu Administratorowi, bliższym Aktora odczynić odprzysiądz się od Aktu dzisieyszego za tydzień a Pozwani maią tego przysięgi słuchać, po wykonaney przysiędze maią pozwani Magistratowi y Jmci P. Administratorowi tudzież Aktorowi deprekacyą uczynić. Koszta spolne umarzaią się, Vadia na potem która by Strona stronie okazyą dać miała Grzywien ma dać Czternaście, połowę Sądowi drugą połowę... y więzienia tydzień siedzieć."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 545,
        "plik": "35_40_0_1_26_545_2064046.jpg",
        "pagina": "fol. 267v (267v)",
        "rok": 1728,
        "kategoria": "Taksa / Protestacja / Dekret / Inkwizycja",
        "osoby_i_podmioty": "Mendel [Mendel]; Zysk Jarosławski [Zysk Jarosławski?]; Gabryelowa [Gabryel]; Jan Kotlarz [Kotlarz]; Stanisław Rzatkowski [Rzatkowski]; Paweł Drogacz [Drogacz]; Moszek Gorayski [Moszek Gorayski]; Augustyn Piotrowczyk [Piotrowczyk]; Stanisław Relianek [Relianek]; Adam Wilczyński [Wilczyński]",
        "opis_pozycji": "Taksa sukna niebieskiego łokci pięciu (po 1 zł 15 gr za łokieć) na Żyda Mendlowicza [lub Mendla] Zyska Jarosławskiego — kapitału 9 zł 10 gr, odnieść za 2 niedziele 25 gr; widzenie protestacji wdowy Gabryelowej (poniedziałek po Niedzieli Laetare 1728) przeciw Janowi Kotlarzowi mieszkającemu w jej domu (pobicie i szczegółowa obdukcja ran na palcach, ramieniu, plecach i nodze); dekret (środa po Niedzieli Laetare 1728) Stanisława Rzatkowskiego przeciw Pawłowi Drogaczowi o 3 zł na mięso u Moszka Gorayskiego na wesele; inkwizycja z instancji Augustyna Piotrowczyka (zeznanie Stanisława Relianka o zdarzeniu u Chrapca przy burmistrzu Adamie Wilczyńskim).",
        "kwoty_podatki": "1 zł 15 gr; 9 zł 10 gr; 25 gr; 3 zł",
        "transkrypcja": (
            "Sub Eodem Actu 267v\n"
            "Taxa Sukna Niebieskiego łokci pięciu którego Sukna taksowano łokieć po zł: 1 gr 15 na tym Suknie na Niew. Żyda Mendlowicza Zyska Jarosławskiego Capitalis złotych Nro 9 gr 10 odnieść się należy Żydkowi za Niedziel Nro 2 złotych 9 gr 9 to Sukno ma trzymać w sobie u siebie do Niedziel dwóch po wyjściu dwóch Niedziel wolno będzie przedać Żydkowi wyżey pomienionemu.\n"
            "Actum Coram Officio Composito Feria 2da post Dominicam Laetare proxima Anno 1728.\n"
            "Videnda Protestationis Sławetney Gabryelowej Wdowy przeciwko Jana Kotlarza który mieszkał w domu iey, ten zapomniawszy Boiaźni Bożey y wszelkiej poczciwości w Niedzielę przeszłą... ią niecnotliwemi słowy lżył y kazał wyiść y razy wielkie pozadawał: naprzód na ręce prawey raz nad łokciem w... puste siny zaszły na palec wielki wskaz na dwa palce, na lewey ręce z drugiey strony na ramieniu raz siny na dwa członki, na piersiach razy podarte na którey piersi y plece od potłuczenia klikawą y ciężko narzeka z bola, na prawey łydce raz siny nadłoni zadany pod kolanem.\n"
            "Sub Eodem Actu.\n"
            "Actum Coram Officio Advocatiali Crasn: Feria quarta post D[omi]nicam Laetare proxima Anno 1728.\n"
            "W sprawie między Uczciwym Stanisławem Rzatkowskim Aktorem a pozwanym Pawłem Drogaczem ato ratione długu zł: 3 przed... za mięso Moszkowi Gorayskiemu które brali na wesele pozwanemu. Sąd ninieyszy w sprawie między stronami przesłuchawszy one wyrozumiał, nakazuie aby pozwany dał złotych trzy Aktorowi aby się zadość uczyniło... które złotych trzy pozwany oddać w Niedzielę przeszłą.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Uczciwego Augustyna Piotrowczyka... wysłuchana Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Stanisław Relianek tacto pectore fidem... formalia recognovit: na ten czas byliśmy u Chrapca na... przy... Wilczyńskim Burmistrzu Kraśnickim... ale o... nie mówił... ona na... siedziała podle... obaczywszy chciała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 546,
        "plik": "35_40_0_1_26_546_2064151.jpg",
        "pagina": "fol. 268r (268)",
        "rok": 1728,
        "kategoria": "Dekret / Taksa / Donacja",
        "osoby_i_podmioty": "Bartłomiej Zdyb [Zdyb]; Adam Wilczyński [Wilczyński]; Augustyn Piotrowczyk [Piotrowczyk]; Mikołajowa Okoniowa [Okuń]; Kępa [Kępa]; Józef Pilaszkiewicz [Pilaszkiewicz]; Maryanna Pilaszkiewiczowa [Pilaszkiewicz]",
        "opis_pozycji": "Zeznanie 2. świadka Bartłomieja (w sprawie Adama Wilczyńskiego przeciw Augustynowi Piotrowczykowi o zelżenie w gospodzie) i wyrok skazujący Piotrowczyka na 6 grzywien dla urzędu, 3 dni więzienia i przeproszenie burmistrza; oficjalny cennik «Śródpostny Targ Zboża Różnego» (1728 r.): żyto ozime 6 zł, pszenica ozima 9 zł, jara pszenica 8 zł, groch 9 zł, tatarka 4 zł, jęczmień 4 zł 20 gr, owies 3 zł; zapis dożywotni (czwartek przed Niedzielą Palmową 1728) ogrodu Cwiklińskiego na Podlesiu (między miedzami Kępy i ulicą ku miastu) uczyniony przez Mikołajową Okoniową córce Maryannie i zięciowi Józefowi Pilaszkiewiczowi.",
        "kwoty_podatki": "6 grzywien; 6 zł; 9 zł; 8 zł; 4 zł; 4 zł 20 gr; 3 zł",
        "transkrypcja": (
            "268\n"
            "...mego... podle mnie.\n"
            "2dus Testis Bartłomiej Zdyb similia recognovit.\n"
            "W sprawie między Sławetnym Panem Adamem Wilczyńskim Burmistrzem a pozwanym Augustynem Piotrowczykiem o pobicie... ato ratione... Aktora na Gospodzie, a to bez żadnego dania okazyi iako się z Inkwizycyi pokazało, Sąd Ninieyszy Sprawy między stronami wysłuchawszy y z Inkwizycyi wyrozumiawszy nakazuie aby Pozwany dał Grzywien Nro 6 Aktorowi iednak Sądowi drugą y więzienia trzy dni siedzieć z którego nie wyidzie póki Grzywien nie uspokoi, powyjściu z więzienia powinien przeprosić... Aktora y Urząd.\n"
            "W niey Śródpostny Targ Zboża Różnego.\n"
            "Żyto ozime po złotych sześć.\n"
            "Pszenica ozima po złotych dziewięć.\n"
            "Jara Pszenica po złotych ośm.\n"
            "Groch po złotych dziewięć.\n"
            "Tatarka po złotych cztery.\n"
            "Jęczmień po złotych cztery y po groszy dwadzieścia.\n"
            "Owies po złotych trzy.\n"
            "Actum Coram Officio Composito Feria quinta ante Dominicam Passionis Judica proxima A[nn]o D[omi]ni 1728.\n"
            "Przed tymże Urzędem oboim tak wójtowskim iak radzieckim osobiście stanąwszy Sławetna Mikołajowa Okoniowa zdrowa będąc na ciele y umyśle nie przymuszona ani żadnym błędem uwiedziona... wyraźnemi słowy powiedziała iż ogród nazwany Cwikliński oney naturalnym sposobem po Rodzicach iey należący leżący na Podlesiu między miedzami z iedney od drugiego Pana Kępy, z drugiey Ulicą ku miastu ciągnący się ten Ogród poczyna się od wygonu a kończy się do ogrodu Pilaszkowskiego, ten ogród pomieniona Mikołajowa Okoniowa puszcza darowała swoiey Córce swoiey Maryannie y Zięciowi Józefowi Pilaszkiewiczowi Mężowi Córce swoiey y Zięciowi swemu... na tym ogrodzie pobudowania aby się budowali y... nie zażywali tylko sobie Mikołajowa Okoniowa za życia... zostawuie grządek cztery dożywotnie a po śmierci iey im się dostać ma."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 547,
        "plik": "35_40_0_1_26_547_2063751.jpg",
        "pagina": "fol. 268v (268v)",
        "rok": 1728,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Augustyn Piotrowczyk [Piotrowczyk]; Jan Jardzyk [Jardzyk]; Rochla [Rochla]; Leyba Zerekowicz [Leyba Zerekowicz]; Marcin Kępa [Kępa]",
        "opis_pozycji": "Inkwizycja (piątek przed Niedzielą Palmową? 1728) z instancji Augustyna Piotrowczyka przeciw Janowi Jardzykowi o kłótnię i pobicie u Rochli przy kwarcie miodu i wódce; dekret skazujący Jardzyka za zniewagę aktora na 3 zł grzywny i tydzień więzienia; inkwizycja (środa po Wielkanocy 1728) z instancji żyda Leyby Zerekowicza czapnika — zeznanie Marcina Kępy o napaści szlachetnego Pana Gębalskiego na żyda (szarpanie za brodę i rwanie z pejsów z krzykiem tłumu).",
        "kwoty_podatki": "3 zł",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta... 1728 268v\n"
            "Na Instancyą Uczciwego Augustyna Piotrowczyka iest wysłuchana Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Siemieńko... hæc formalia recognovit: Przyszliśmy do Rochli zastaliśmy ludzi wódki pijących którzy nas częstowali ale... kupił kazała sobie dać kwartę miodu y... gdy przyszedł do nas czemu mnie nie częstujecie, odpowiedzieliśmy kto wódkę piie to niech piie, albo miód to miód a... y... gdyśmy szli do drugiey kwarty miodu... mówiąc... gdy pili... Jan Jardzyk przyszedł do Rochli... kwartę miodu niechciała mu dać... począł mówić z Augustynem zaraz mu dała... y poczęli... niby... lepsza kurewna wasza mać na Augustyna... tak... tylko Jardzyk po kilka razy wracał się do Augustyna... na stołku dał mu w łeb.\n"
            "Actum... W sprawie między Augustynem Piotrowczykiem Aktorem a Pozwanym Janem Jardzykiem ato ratione zniewagi Aktora bez żadney do tego okazyi... spokojnie siedząc sobie na gospodzie. Sąd Ninieyszy Sprawy obuch stron wysłuchawszy y z Inkwizycyi wyrozumiawszy... nakazuie aby pozwany dał... grzywny na publicę a Aktorowi zł: 3... y w więzieniu tydzień siedzieć.\n"
            "Actum Coram Officio Composito Jurato Crasn: Feria 4ta post Pascha proxima Ao 1728.\n"
            "Na Instancyą Niewiernego Leyby Zerekowicza Czapnika iest stała się Inkwizycya. Sławetny Marcin Kępa przyszedłszy daie świadectwo:\n"
            "1mus Świadek pierwszy iako widział iż P. Gębalski... obiema rękami za okienicę y oderwał z wszystkich z żelazem okienicę... mówił mu co to waść robisz to w... na Flasie będę... tenże Gębalski pytał się ludzi innych co to za... potem się wszyscy... tumult uczynili..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 548,
        "plik": "35_40_0_1_26_548_2063725.jpg",
        "pagina": "fol. 269r (269)",
        "rok": 1728,
        "kategoria": "Intromisja / Protestacja / Dylacja",
        "osoby_i_podmioty": "Matyjasz Koszykowicz [Koszykowicz]; Maryanna Wołokówna [Wołok]; Andrzej Sadowski [Sadowski]; Helena Tyrawska [Tyrawski]; Andrzej Zdyb [Zdyb]; Jan Chrzanowski [Chrzanowski]; Wawrzyniec Stachowicz [Stachowicz]; Jan Potokowicz [Potokowicz]; Jadwiga Gizynczanka [Giza?]; Adam Wilczyński [Wilczyński]; Matyjasz Kozyński [Kozyński]; Matyjasz Magnowski [Magnowski]; Józef Latosiewicz [Latosiewicz]; Paweł Latosiewicz [Latosiewicz]; Katarzyna Pilaszkiewiczowa [Pilaszkiewicz]",
        "opis_pozycji": "Intromisja kawałka gruntu (między miedzami Chmielarczykowskiego i ogrodem Wilkowskiego) sprzedanego przez Matyjasza Koszykowicza i Maryannę Wołokównę na rzecz Andrzeja Sadowskiego i Heleny z Tyrawskich za 14 zł (obecni: Andrzej Zdyb, pisarz Jan Chrzanowski); solenna protestacja Andrzeja Sadowskiego i żony przeciw Wawrzyńcowi Stachowiczowi i żonie o zniewagę słowną na publicznej drodze; intromisja (piątek po Przewodniej Niedzieli 1728) gruntu Koszykowskiego nad stokami dla Jana Potokowicza i Jadwigi Gizynczanki za 32 zł (obecni: burmistrzowie Adam Wilczyński, Matyjasz Kozyński, pisarz Jan Chrzanowski); dylacje (piątek przed Niedzielą Misericordiae 1728) Matyjasza Magnowskiego z Józefem Latosiewiczem oraz Chmowicza z Katarzyną Pilaszkiewiczową.",
        "kwoty_podatki": "14 zł; 32 zł",
        "transkrypcja": (
            "Sub Eodem Actu 269\n"
            "Intromissya kawałka małego leżącego między miedzami z iedney strony Chmielarczykowskiego z drugiey strony ogroda... Wilkowskiego. Przedali Uczciwi Matyjasz Koszykowicz y Maryanna Wołokówna Małżonkowie Sławet[nemu] Andrzejowi Sadowskiemu y Helenie de gente Tyrawskiey Małżonkom y ich Sukcessorom za Sumę Nro zł: Czternaście, dali darowali wiecznemi czasy... na którey Intromissyi z Urzędu deputowani Sławetni Mężowie Andrzej Zdyb Ł[awnik] y Jan Chrzanowski Pisarz R. K.\n"
            "Sub Eodem Actu\n"
            "Videnda Protestationis Sławetnego Andrzeja Sadowskiego y Małżonki Jego przeciw Uczciwemu Wawrzyńcowi Stachowiczowi y Małżonce Jego którzy na publiczney drodze zastąpiwszy Protestantom słowy nieuczciwemi znieważyli mówiąc... protestantowi... z... y... grozili y inne nieuczciwe słowa oboie protestantom mówili na co protestant oświadczył na ten czas godnymi ludźmi... którzy szli z Intromissyi.\n"
            "Actum Coram Officio Advocatiali Crasn: Feria 6ta post D[omi]nicam Resurrectionis proxima Ao 1728.\n"
            "Intromissya Gruntu Koszykowskiego nad stokami między miedzami z iedney strony miedze grymuzińskiey niwki z drugiey miedze Partyczyńskiey leżącego poczyna się od Rzeki a ciągnie się do Pańskiey Roley ich. Przedał Uczciwy Matyjasz Koszykowicz, Maryanna Wołokówna Małżonkowie Sławetnemu Janowi Potokowiczowi y Jadwidze Gizynczance Małżonkom za Summę złotych Polskich 32 na którą Intromissyą deputowani Sławetni Mężowie z Urzędu... Adam Wilczyński, Matyjasz Kozyński Burmistrze, Jan Chrzanowski Pisarz Crasn: Przysięgły.\n"
            "Actum Coram Officio Advocatiali Crasn: Feria 6ta ante Dominicam Misericordiae proxima 1728.\n"
            "W sprawie y akcyi między Uczciwym Matyjaszem Magnowskim y Józefem Latosiewiczem a pozwanym Małgorzatą [lub Matyjaszem?] Latosiewiczową ato ratione pobicia... daie się dylacyi do dnia iutrzeyszego aby stawili świadectwo z obydwu stron.\n"
            "Sub Eodem Actu\n"
            "W sprawie y akcyi między U. Chmowiczem... a wdową Katarzyną Pilaszkiewiczową daie się dylacyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 549,
        "plik": "35_40_0_1_26_549_2064119.jpg",
        "pagina": "fol. 269v (269v)",
        "rok": 1728,
        "kategoria": "Dekret / Inkwizycja",
        "osoby_i_podmioty": "Marian Rzeczycki [Rzeczycki]; Stanisław Relianek [Relianek]; Stanisław Pyzek [Pyzek]; Adam Korz [Korz]",
        "opis_pozycji": "Pierwsza część relacji i dekretu (fol. 269v) w sprawie szlachetnego Pana Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi o zaginionego podczas jarmarku w Kraśniku konia z kulbaką i musztukiem: nieznajomy chłop w białej sukni i czerwonej czapce zapukał w nocy do chałupy Relianka z prośbą o pomoc dla konia, następnie z Pyzkiem ruszyli w pogoń do karczmy i ku Budzyniowi, odnajdując konia u Adama Korza.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem Actu 269v\n"
            "W sprawie y Akcyi między Szlachetnym J. Panem Maryanem Rzeczyckim Aktorem a pozwanemi U. Stanisławem Reliankiem y U. Stanisławem Pyzkiem ato ratione konia z kulbaką y z musztukiem który koń z kulbaką zginął pod czas Jarmarku w Kraśniku w nocy w poniedziałek po Kwietney Niedzieli tego konia Stanisław Relianek nadszedł na gościeńcu przed domem, z którey okazyi iż Chłop przyszedł nieznaiomy do drzwi izbowych Stanisława Relianka z płaczem kołatał we drzwi, ten chłop był na spodzie w sukni białey a na wierzchu w białey czapce czerwona, y prosił zmiłuycie się nademną ratuycie mnie y Stanisław Relianek pyta go coć się to stało który odpowiedział kupiłem konia za półpięta talera bitego y zniósł mnie, ratuycie mnie dam wam... na tym czas był tam y Stanisław Pyzek u Stanisława Relianka y spytali go gdzie cię ten koń zniósł ato na gościeńcu, Stanisław Relianek wprzód poszedł a Pyzek za nim... nadeszli konia na gościeńcu... chciał go złożyć... uciekł... Stanisław Relianek poszedł za nim a Pyzek się wrócił do domu po klacz swoię do swoiey chałupy ten koń przyszedłszy do rzeki pił, a Relianek z Pyzkiem oba wraz zastali go w rzece, chciał mu Pyzek zastąpić na swey klaczy w rzece że koń niedał się złapać uciekł do miasta y nagnali go do sieni do Zyzka bo sień otwarta była y tam go złapali y poiechali na nim oba da Relianka ten chłop za pański klacz Pyzkowę poiechał na niey... gdy oni przyiechawszy do domu żona Reliankowa... a chłop poiechał na niey ku Urzędowu. Relianek poszedł do Kumory po kulbakę ale mu żona niechciała dopuścić żeby nigdzie nie iechał a on niesłuchaiąc żony włożył swoię kulbakę na tego konia a Pyzkowi dał swoiey klaczy poiechali w pogoń za tym chłopem ku Urzędowu zaiechawszy na Budzyn wrócili się ku Rzeczycy. Jadąc nazad wstąpili do Adama..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 550,
        "plik": "35_40_0_1_26_550_2064095.jpg",
        "pagina": "fol. 270r (270)",
        "rok": 1728,
        "kategoria": "Dekret / Przysięga",
        "osoby_i_podmioty": "Marian Rzeczycki [Rzeczycki]; Stanisław Relianek [Relianek]; Stanisław Pyzek [Pyzek]; Adam Korz [Korz]",
        "opis_pozycji": "Zakończenie sprawy szlachetnego Pana Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi: powrót do miasta na nocleg do gospody Zyżków i powiadomienie burmistrzów; odebranie konia przez p. Rzeczyckiego i spór o brakującą kulbakę (pozostali przy swojem: Relianek i jego żona oraz Pyzek mają przysiąc, że nie zabrali kulbaki ani musztuku ani żadnych innych rzeczy z konia, i tylko konia z rąk nieznajomego chłopa odratowali).",
        "kwoty_podatki": "4,5 talara bitego",
        "transkrypcja": (
            "270\n"
            "Korza y gwałtem go wzięli żeby iechał z niemi do miasta, wsiadł na tego konia za Relianka y przyiechali do miasta na Żyżkowe do gospody kazali sobie miodu dwa garce gdzie był przy tym y strażnik mieyski y mówili mu żeby opowiedział w mieście o tym koniu kto by się pytał, a potem nazaiutrz sami do miasta przyszedłszy do urzędu opowiedzieli PP. Burmistrzom że iest koń u nas kto by się pytał o niego. Gdzie... zaręczli posłali zaraz na przedmieście do Stanisława widzieć tego konia iednym się spierał do niego a drugi mu niedał że nie twoy to koń. Gdzie P. Rzeczycki dowiedziawszy o tym koniu odebrał tego konia przy urzędzie na tym koniu kulbaki niebyło ani mu... teraz dowiedziawszy iakoby się miała u nich kulbaka znaydować on ten rekwiruie gdzie Pozwani przynieśli kulbakę przed sąd do którey kulbaki Pan Rzeczycki nie przyznał się mówiąc że nie moia. Sąd ninieyszy oboiey strony wysłuchawszy z Inkwizycyi wyrozumiawszy ponieważ P. Rzeczycki nie przyznaie aby iego kulbaka była, więc nakazuie po zważeniu osobliwie aby Relianek z Małżonką swoią y P. Pyzek przysięgli in hanc Juramenti rotham: iako chłop nieznaiomy przyszedłszy do nich do chałupy z płaczem y kołatał we drzwi prosząc żeby go poratowali mówiąc że... żem konia kupił za półpięta talara bitego y ten mnie koń zniósł zapłacę wam... y na tym koniu niebyło ani kulbaki ani musztuku ani żadney rzeczy tylko sam koń, które gośmy schwycili z Pyzkiem sami dwa w domu Heyrychowskim [lub Zyżkowskim] y przyiechaliśmy do domu Reliankowego a chłop ten który prosił o poratowanie klacz wziąwszy Pyzkowę poiechał my na tego konia włożywszy kulbakę własną Stanisława Relianka a my pana Rzeczyckiego bośmy my nie wiedzieli... tego chłopa goniąc y przywiodłszy do karczmy..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert len(main_data) == 550, f"Oczekiwano 550 skanów, jest {len(main_data)}"

with open("main_data_j26_part22.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j26_part22.json: łącznie 550 skanów (dodano 25 nowych).")
