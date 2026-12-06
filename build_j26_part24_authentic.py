#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 24 (skany #576-#600) — Generator głównej bazy J26:
tworzy main_data_j26_part24.json na bazie main_data_j26_part23.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part23.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 575, f"Oczekiwano 575 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 576,
        "plik": "35_40_0_1_26_576_2064059.jpg",
        "pagina": "fol. 282v (282v)",
        "rok": 1731,
        "kategoria": "Protestacja / Reprotestacja",
        "osoby_i_podmioty": "Michał Grymuza [Grymuza]; Mikołaj Okuń [Okuń]; Rochla Ayzykowiczowa [Rochla Ayzykowiczowa]; Sara Wigdorowiczowa [Sara Wigdorowiczowa]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Lewko Biały [Lewko Biały]; Herszyn Bryniowicz [Herszyn Bryniowicz?]",
        "opis_pozycji": "Dokończenie protestacji cechmistrza kowalskiego Michała Grymuzy przeciw Mikołajowi Okuniowi; protestacja (wtorek przed św. Mikołajem 1731) Niewiernej Rochli przeciw Sarze Wigdorowiczowej o 2 ławki w szkole męskiej i białogłowskiej (brat rodzony Leybuś Ayzykowicz oddał 2 ławki za 180 zł Lewkowi Białemu bez wiedzy siostry); reprotestacja Herszyna Bryniowicza [?] zięcia Sary Wigdorowiczowej przeciw Rochli i Leybusiowi Ayzykowiczom (z własnoręcznym podpisem pod ugodą).",
        "kwoty_podatki": "180 zł",
        "transkrypcja": (
            "282v\n"
            "...wszy boiaźni Bożey y miłości bliźniego protestanta po Gospodach obnosi y słowy rozmaitemi publikuie mówiąc naprotestanta ten... w tymże Mieście Officio... że z rzemiosła robić nie będzie na co protestant ma świadectwo iterum atque iterum protestatur.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 3tia ante Festum Sancti Nicolai 1731.\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierna Rochla solennie się protestowała przeciw Sarze Wigdorowiczowey którey pozwy wydała ratione dwoich ławek w Szkole Męskiey y Białogłowskiey które były Leybuś Ayzykowicz Brat rodzony protestantki niedawszy znać protestantce iako swey siostrze uczynił ugodę z pomienioną Sarą y wziął złotych Sto przyszedłszy nazajutrz do protestantki a siostry swoiey poczęła narzekać na swego Brata coś uczynił coś ważył czynić ugodę gdyż ia bliższa za syna oddała Lewkowi Białemu zł: Nro 180 teraz Leybuś Ayzykowicz postrzegłszy się że źle uczynił chciał przy Urzędzie wrócić Zięciowi Sary Wigdorowiczownie których niechciał wziąć mówiąc że Matka wzięła zapis od ciebie pieniędzy.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Herszyn Bryniowicz Zięć Sary Wigdorowiczowny Arendarz Baranowski [lub Borzechowski?] solennie się reprotestował przeciw Rochli Ayzykowiczownie y Leybusiowi Ayzykowiczowi którzy dobrowolnie zgodziwszy się z Sarą Wigdorowiczowną za Summę... według ugody satis facti uczynił y samo ręką swoją podpisał się na te wszystkie punkta iako w Zapisie są opisane..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 577,
        "plik": "35_40_0_1_26_577_2063771.jpg",
        "pagina": "fol. 283r (283)",
        "rok": 1731,
        "kategoria": "Reprotestacja / Taksa / Dekret",
        "osoby_i_podmioty": "Herszyn Bryniowicz [Herszyn Bryniowicz?]; Sara Wigdorowiczowa [Sara Wigdorowiczowa]; Tomasz Tyrawski [Tyrawski]; Rochla Ayzykowiczowa [Rochla Ayzykowiczowa]; Lachman Słomowicz [Lachman Słomowicz]; Stanisław Graś [Graś?]",
        "opis_pozycji": "Dokończenie reprotestacji Herszyna Bryniowicza o ławki przedamowe od ojca; taksa koni Tomasza Tyrawskiego (środa przed św. Mikołajem 1731, z woli Pana Ekonoma Ordynacji Zamojskiej dla żony Tyrawskiego, płaciła Rochla): koń siwy 32 zł, klacz płowa 24 zł; początek dekretu (wigilia Niepokalanego Poczęcia NMP 1731) Lachmana Słomowicza przeciw Stanisławowi Grasiowi [?] o 3 zł.",
        "kwoty_podatki": "32 zł; 24 zł; 3 zł",
        "transkrypcja": (
            "283\n"
            "...są zastawne tylko przedamowe od Oyca Jego z tym się Oświadczając przy Urzędzie reprotestant aby Jego zaniechał dla kosztów y wszelkich omieszkania czasu gdyż w tym zapisie dotoczył iako powinien od wszelkich kosztów co dalszego zastępować y bronić aby pomieniona Sara ze swemi sukcessorami mogła spokoynie y wiecznie zażywać tych Ławek.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum Sancti Nicolai 1731.\n"
            "Taxa Konia siwego którego otaxowano złotych Nro 32. Item Klaczy płowey szacowano Nro 24. Ten koń był siwy... prawda że już... z lewa na przodzie zdzira... że już regestru niema stara. Te zaś konie były Tomasza Tyrawskiego które konie wzięła Rochla według sumy co Jey winien iest. A te konie są otaxowane z Woli y rozkazu W. Jmci Pana Ekonoma Ord: Zam: Trzy że rady wzięła Małżonka Tomasza Tyrawskiego zł: ... z taxy zapłaciła Rochla.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi In Vigilia Conceptionis Beatissimae Virginis Mariae 1731.\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem Aktorem a Pozwanym U. Stanisławem Grasiem ato ratione trzech złotych co sobie Aktor u Pozwanego pretenduje. Pozwany się wymawia tych co przy Żydzie... gdyż Aktorowi tylko trzy półsłodki wyrobił. Sąd Ninieyszy Sprawy między stronami wyrozumiawszy ponieważ pozwany bierze się na Jurament iako tych 3 zł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 578,
        "plik": "35_40_0_1_26_578_2063800.jpg",
        "pagina": "fol. 283v (283v)",
        "rok": 1731,
        "kategoria": "Dekret / Poręczenie",
        "osoby_i_podmioty": "Stanisław Graś [Graś?]; Lachman Słomowicz [Lachman Słomowicz]; Tomasz Tyrawski [Tyrawski]; Wojciech Piotrowczyk [Piotrowczyk]; Szymon Młynarczyk [Młynarczyk]; Bartosz Rzadkowski [Rzadkowski]; Józef Dawidowicz [Dawidowicz?]; Wawrzyniec Koza [Koza]",
        "opis_pozycji": "Dokończenie dekretu Stanisława Grasia z Lachmanem Słomowiczem (przysięga w piątek); dekret (poniedziałek przed św. Łucją 1731) przeciw Tomaszowi Tyrawskiemu za bicie żony i znieważenie obrazu Bożego (ma oddać do Matki Boskiej Różańcowej pół kamienia łoju przed Wielkim Ołtarzem, przez pięć niedziel leżeć w kapie przed ołtarzem, zapłacić 6 zł grzywny sądowi i odbyć 3 dni więzienia); poręczenie z własnoręcznymi krzyżykami Wojciecha Piotrowczyka, Szymona Młynarczyka, Bartosza Rzadkowskiego oraz Józefa Dawidowicza [?] za Wawrzyńca Kozę o 20 tynfów.",
        "kwoty_podatki": "6 zł; 20 tynfów",
        "transkrypcja": (
            "283v\n"
            "...nemu Sądowi Naszym nakazuiemy aby pozwany w piątek da Bóg przyszły przysiągł iako tych trzech zł: niewziął y niewinien. Aktorowi po wykonaniu przysięgi pozwanego aby Aktor deprekacyą dwiema ludźmi uczynił y koszta iego aby wrócił.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum Sanctae Luciae Virginis et Mar: 1731.\n"
            "W sprawie y Akcyi popełnioney Tomasza Tyrawskiego maiąc swoią Żonę a z oney Obraz Boży uczynił skromny... za takową Akcyą niecnotliwą y przestępstwo przykazania Bożego Sąd Oboyny na ten czas będąc sądzi takowym Dekretem nakazuie aby Tyrawski dał do Nayświętszey Matki Różańcowey łoju pół kamienia przed Wielkim Ołtarzem aby przez Niedziel pięć leżał w kapie do summy... Sądowi Grzywny aby dał zł 6 eo instanti y więzienia dobrowolnego po kargach aby siedział pod posłuszeństwem Mieyskim trzy dni y przeprosił przed Świętymi Urzędowi aby uczynił.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi Woyciech Piotrowczyk, Szymon Młynarczyk, Bartosz Rzadkowski y Józef Dawidowicz od Wawrzyńca Kozy aby zań zaręczyli którzy to pomienieni wyręczyli z więzienia y iako powinni będą stawić Wawrzyńca Kozę iak przyiedzie Martha a ten Wawrzyniec Koza ma się opieniądze 20 tynf. starać aby gotowe miał iak przyiedzie Martha. Na co ciż pomienieni iako pisać nieumiejący swemi rękami znaki Krzyża św. położyli:\n"
            "Woyciech Piotrowczyk +, Szymon Młynarczyk +, Bartosz Rzadkowski +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 579,
        "plik": "35_40_0_1_26_579_2064084.jpg",
        "pagina": "fol. 284r (284)",
        "rok": 1731,
        "kategoria": "Manifestacja / Protestacja",
        "osoby_i_podmioty": "Stanisław Graś [Graś?]; Lachman Słomowicz [Lachman Słomowicz]; Mikołaj Okuń [Okuń]; Piotr Potokowicz [Potokowicz]; Michał Grymuza [Grymuza]; Adam Posoniacki [Posoniacki?]; Marcinowa Cwiekowa [Cwieka]",
        "opis_pozycji": "Manifestacja (piątek po św. Łucji 1731) Stanisława Grasia przeciw Lachmanowi Słomowiczowi (stawił się do przysięgi, a aktor pojechał w drogę); protestacja (poniedziałek przed św. Tomaszem 1731) Mikołaja Okunia i Piotra Potokowicza przeciw Michałowi Grymuzie cechmistrzowi kunsztu szewskiego i Adamowi Posoniackiemu (rzucenie szklanką w Piotra Potokowicza w izbie — szklanka rozbiła się o ścianę); protestacja Piotra Potokowicza i małżonki przeciw Marcinowej Cwiekowej o publiczne wyzwiska na rynku i rzucanie trzewikiem.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sanctae Luciae Virginis et Martiris 1731 Ano. 284\n"
            "Przed tymże Urzędem osobiście stanąwszy Ucc: Stanisław Graś solennie się Manifestował przeciw Lachmanowi Słomowiczowi który manifestant według Dekretu naznaczonego do Juramentu stanął a Aktor w drogę poiechał ani nie zostawił plenipotenta na swoym mieyscu.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum San: Thomae Apostoli 1731.\n"
            "Przed tymże Urzędem personaliter stanąwszy solennie się protestowali Sław. Mikołaj Okuń y Piotr Potokowicz solennie protestowali przeciw Sław. Michałowi Grymuzie Cechmistrzowi Kunsztu Szewskiego który protestantom Sprawiedliwości nieuczynił z Adama Posoniackiego który Posoniacki nie uważając na Miłość Bożą y uszanowanie bliźniego a do tego w lochu starszego w rycerskiey szklankę ze stołu wziął szklankę na Piotra Potokowicza... lecz chwała Bogu że Jego ominął a w ścianę uderzył że się szklanka rozbiła.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem Ucc: Piotr Potokowicz y z Małżonką swoią przeciw Ucciwey Marcinowey Cwiekowey która zapomniawszy Boiaźni Bożey y miłości bliźniego bez dania okazyi protestantową Małżonkę niewinnie słowy nieucciwemi lżyła że... trzy garce gorzałki wypijać z ty sobako y inne słowa publiczne wołała którey protestanta niemogąc wycierpieć... a ona zdjąwszy trzewik z nogi goniła a do tego dostała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 580,
        "plik": "35_40_0_1_26_580_2063816.jpg",
        "pagina": "fol. 284v (284v)",
        "rok": 1731,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Piotr Potokowicz [Potokowicz]; Adam Posoniacki [Posoniacki?]; Maryanka [Maryanka]; Błażej Kamieński [Kamieński]; Jakub Węgorkiewicz [Węgorkiewicz?]",
        "opis_pozycji": "Dekret (wtorek przed św. Tomaszem 1731) w sprawie Piotra Potokowicza przeciw Adamowi Posoniackiemu o rzucenie szklanką w izbie rycerskiej u Maryanki (skazany na 3 zł grzywny, 2 dni więzienia, przeprosiny przed urzędem i wadium 10 grzywien oraz tydzień więzienia); początek sprawy pracowitego Błażeja Kamieńskiego ze wsi Strusiewicz [lub Stróży] przeciw Jakubowi Węgorkiewiczowi [?] o krowę daną Żydom satorskim [?].",
        "kwoty_podatki": "3 zł; 10 grzywien",
        "transkrypcja": (
            "284v\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 3tia ante Festum Sancti Thomae Apostoli 1731 Ano.\n"
            "W sprawie y Akcyi między Ucciwym Piotrem Potokowiczem Aktorem a Pozwanym Ucciwym Adamem Posoniackim który bez dania okazyi wziął szklankę na Piotra Potokowicza którego ciśnienia są widome znaki na ścianie u Maryanki iako te drogiemi kamieniami obsadzone w łonie mieyskim, który to Piotr Potokowicz żadnego niedawszy okazyi Sąd Ninieyszy nakazuie aby za uczynioną Akcyą bez żadnych okazyi dania a... ważył się ciskać szklankami w stronę... w ołtarz trafiwszy albo w oko y kaliką uczyniłby pomienionego Aktora. Za co Sąd Ninieyszy nakazał Grzywnę oddać... Sądowi zaś Grzywien dwie y więzienia dni dwa... po którym więzieniu wyjściu ma w Urzędzie publiczną deprekacyą uczynić. Vadia na potem która by strona stronie miała dać okazyą ta strona ma dać Grzywien Nro 10 y więzienia za takową... siedzieć tydzień.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Pracowitym Błażeiem Kamieńskim ze Wsi Strusiewicz Aktorem a Pozwanym Ucci: Jakubem Węgorkiewiczem ato ratione Krowy którą Aktor dał... Żydom Satorskim niewidząc iakiey... czyli spłodz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 581,
        "plik": "35_40_0_1_26_581_2064066.jpg",
        "pagina": "fol. 285r (285)",
        "rok": 1731,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Błażej Kamieński [Kamieński]; Jakub Węgorkiewicz [Węgorkiewicz?]; Jakub Kamieński [Kamieński]; Maryasz Turoń [Turoń?]; Franciszek Potokowicz [Potokowicz]; Stanisław Peretacz [Peretacz?]",
        "opis_pozycji": "Dokończenie dekretu Błażeja Kamieńskiego ze wsi Strusiewicz przeciw Jakubowi Węgorkiewiczowi (świadectwo od Księdza Prałata Kanonika Zamoyskiego o winie z synem Jakubem Kamieńskim i Maryaszem Turoniem — rozliczenie krowy i gotowych pieniędzy); protestacja Franciszka Potokowicza przeciw Stanisławowi Peretaczowi [?] o napaść na drodze publicznej z kłonicą.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "285\n"
            "...larowany... czyli co... to Sąd Strony obiedwie zważywszy chcąc między stronami mediacyą uczynić należytą, zatym nakazuie aby Pracowity Błażej Kamieński przywiózł od Przewielebnego Imci Księdza Prałata Kanonika Zamoyskiego świadectwo o tey krowie... pamięta pomieniony Aktor Im Ksiądz Scholastyk czyli słyszał czyli nie oto imię dało słyszeć że iakoby Im Jegomość Ksiądz Scholastyk miał wziąć za Wino które powyważali Jakub Kamieński z Maryaszem Turoniem co Kamieński niechcąc szkodować za Syna swego co wino wypili Przewielebnemu Imci Księdzu Prałatowi. Więc y powtórnie nakazuiemy Ninieyszym Dekretem Naszym iż Syn Aktorów wina niewyprawił y bronić na to powinien mieć świadectwo literackie od WJmci Księdza Prałata. Co się powinien starać będzie Aktor o swego Syna podciwość iako niewinny iest, pozwany zaś ma się starać za przywiedzionym skryptem od WJmci Księdza Prałata czyli będzie powinien płacić czyli nie iednakowoż aby pozwany za tę krowę miał pieniądze gotowe które wy... za tę krowę.\n"
            "Sub Eodem Actu.\n"
            "Przed tenże Urząd personaliter stanąwszy Sław. Franciszek Potokowicz solennie się protestował przeciw Sław. Stanisławowi Peretaczowi który protestantowi na drodze publiczney zastąpił y w gospodzie bić, zabić... z kłonicami y zabić usiłował co się... słowy wyrwał że Jego zabije na co protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 582,
        "plik": "35_40_0_1_26_582_2064120.jpg",
        "pagina": "fol. 285v (285v)",
        "rok": 1731,
        "kategoria": "Obdukcja / Protestacja / Wizja",
        "osoby_i_podmioty": "Stanisław Kidacz [Kidacz]; Szymon Dudek [Dudek]; Herszko [Herszko]; Łochowa [Łochowa]; Balcerowa Kaźmierska [Kaźmierski]",
        "opis_pozycji": "Obdukcja i protestacja (wtorek przed św. Tomaszem 1731) Stanisława Kidacza przeciw Szymonowi Dudkowi (pobicie kłonicą po plecach i w wargę, wyrwanie za czuprynę — ledwo go Żyd Herszko obronił, obraźliwe słowa przy katolikach i Żydach); wizja i skarga wdowy Niewiernej Łochowej przeciw Balcerowej Kaźmierskiej o zalanie wodą nowo wymurowanej piwnicy i zaniedbanie chałupy («w komorze y sieni wody pełno»).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 3tia ante Festum San: Thomae Apostoli 1731 Ano. 285v\n"
            "Obductio Ucciwego Stanisława Kidackiego oraz y protestacya który Obducent z wielkim żalem solennie się protestował y swą obdukcyą uczynił przeciw U. Szymonowi Dudkowi który zapomniawszy Boiaźni Bożey y miłości bliźniego niemiałszy do protestanta żadney okazyi ani złego słowa nie winie protestanta kłonicą po plecach zbił na które utłuczenie obducent tudzież w wargę kłonicą uderzył na stronie lewey co wewnątrz wargę z podołu przecięło y z tego okazyi słowami gorzkimi... za czuprynę y bito co Żyd Herszko ledwo obronił. A to naywiększa że Obducentowi zadawał cygaństwo przy ludziach tak wiele iak katolicy to słyszeli iak y Żydzi, y kark tenże Obducent zdrapany y opuchły pokazał, oto wszystko z okazyi pomienionego Szymona Dudka.\n"
            "Sub Eodem Actu.\n"
            "Przed tenże Urząd personaliter stanąwszy Niewierna Łochowa wdowa solenną uczyniła wizyą Urzędu Oboynego Krasnickiego która maiąc takową szkodę w piwnicy nowo wymurowaney od Ucciwey Balcerowey Kaźmierskiey który dom iest iey już w trzecim Małżeństwie, ta niedbałą o swą Chałupę y szkodę sąsiadom czyni wielką krzywdę że z tey chałupy nie... przez co maią sąsiedzi iey wielką krzywdę że chałupy niechce poprawić tylko siedzi właśnie iak pod kapeluszem że iey na głowę niecieknie ale w komorze y sieni wody pełno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 583,
        "plik": "35_40_0_1_26_583_2063726.jpg",
        "pagina": "fol. 286r (286) [1732 i koniec 1731 r.]",
        "rok": 1732,
        "kategoria": "Protestacja / Dekret",
        "osoby_i_podmioty": "Lewko Faiwlowicz [Lewko Faiwlowicz]; Pinkwas Dawidowicz [Pinkwas Dawidowicz]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Majer [Majer]; Bartosz Trojczak [Trojczak]; Mikołaj Grymek [Grymek]; Wawrzyniec Koza [Koza]",
        "opis_pozycji": "Pierwszy wpis z 1732 r. (poniedziałek po Trzech Królach 1732): protestacja Lewka Faiwlowicza urodzonego w Kraśniku przeciw Pinkwasowi Dawidowiczowi o dług dawniejszy na domu Rubinkowskim (przeciw Leybusiowi Ayzykowiczowi i Majerowi syndykowi kraśnickiemu); poniżej wpis z końca 1731 r. (poniedziałek przed Obrzezaniem Pańskim 1731): protestacja Bartosza Trojczaka przeciw Mikołajowi Grymkowi o pobicie i wyrwanie za czuprynę; oraz egzekucja z woli Pana Ekonoma i dekretu przeciw Wawrzyńcowi Kozie za syna o 126 zł 20 gr Żydom janowskim za kotły pokradzione w Janowie (16 zł gotówką, reszta w 4 krowach i 2 ciołkach).",
        "kwoty_podatki": "126 zł 20 gr; 16 zł",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da post Festum SSS Trium Regum 1732 Ano. 286\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Lewko Faiwlowicz urodzony w Kraśniku solennie się protestował przeciw Pinkwasowi Dawidowiczowi który ma dług dawnieyszy na Domu Rubinkowskim a oycowskim żony protestanta który protestant urzędnie oświadcza się y w protestacyą zapisuie aby się Pinkwas nie ważył Leybusia z żoną do domu Rubinkowskiego wprowadzać aż nie będzie uspokojony, a to Jego są zapisy dawnieysze protestantowe na to domostwo iako obsyłał Pinkwasa przez Majera syndyka kraśnickiego.\n"
            "Sub Actu Feria 2da ante Festum Circumcisionis Jesu Christi 1731.\n"
            "Przed tenże Urząd osobiście stanąwszy Ucc: Bartosz Troyczak solennie się protestował przeciw Ucciwemu Mikołajowi Grymkowi który zapomniawszy Boiaźni Bożey y miłości bliźniego protestanta zbił, czuprynę wyrwał y zakrwawił na co protestant ma świadectwo iako nie był winnym.\n"
            "Sub Actu Eodem.\n"
            "Z Woli Wielmożnego Imci Pana Ekonoma y Dekretu Jego ferowanego na Kozów ratione kotłów pokradzionych w Janowie w którym Dekrecie iest naznaczono aby Wawrzyniec Koza za Syna swego zapłacił Żydom Janowskim złotych Nro 126 gr 20 co pomieniony Koza dał pieniędzmi gotowemi zł: Nro 16 a za resztę Summy iest zabrany w bydle sześciorgu krów cztery y cioł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 584,
        "plik": "35_40_0_1_26_584_2063971.jpg",
        "pagina": "fol. 286v (286v)",
        "rok": 1732,
        "kategoria": "Taksa / Dylacja",
        "osoby_i_podmioty": "Wawrzyniec Koza [Koza]; Wojciech Tokarz [Tokarz]; Jan Gozka [Gozka?]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Maryasz Struga [Struga]; Grzegorz Janda [Janda?]; Wojciech Koza [Koza]; Kazimierz Słomkowski [Słomkowski]; Jan Zdyb [Zdyb]; Anna Zdybówna [Zdyb]",
        "opis_pozycji": "Dokończenie taksacji bydła Wawrzyńca Kozy (4 krowy po 20 zł = 80 zł, 2 ciołki po 15 zł = 30 zł, razem 110 zł + 16 zł gotówki = 126 zł; obecni ławnik Wojciech Tokarz i Jan Gozka [?]); dylacja (środa po Trzech Królach 1732) Leybusia Ayzykowicza przeciw Maryaszowi Strudze o ćwierć pszenicy; dylacja Kazimierza Słomkowskiego młodziana przeciw Janowi Zdybowi i żonie o niedotrzymanie słowa małżeńskiego z córką Anną i przyprowadzenie do ochydy.",
        "kwoty_podatki": "80 zł; 30 zł; 110 zł; 16 zł; 126 zł",
        "transkrypcja": (
            "286v\n"
            "...ków młodych dwóch którym po trzy lata krowa biała stara, druga... śniada młoda trzecia czarna, czwarta jałowica czarna które bydło otaxowane iest krów cztery po złotych Nro 20 złotych Nro 80, ciołków dwa po złotych Nro 15 złotych Nro 30 facit Summy zł: 110 za bydło krom gotowych pieniędzy które zł: Nro 16 dał na którey taxie byli Sław. Woyciech Tokarz y Ucc: Jan Gozka y przy innych iak wielu ludzi także obecnych przy tey taxie całym Urzędzie.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum Sanctorum Trium Regum 1732.\n"
            "W sprawie y Akcyi między Maryaszem Strugą Leybusiem Ayzykowiczem Aktorem a między Maryaszem Strugą ato ratione ćwierci pszenice którey obwinia Maryasza Strugę z powieści Grzegorza Jandy, w którey sprawie daie się dylacyi do Piątku blisko przyszłego aby strony stawiły Woyciecha Kozę y wszyscy aby stanęli bez pozwów pod temi terminami.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między U. Kazimierzem Słomkowskim Młodzianem Aktorem a Pozwanym U. Janem Zdybem y Małżonką Jego ato ratione deklarowania wydać za Aktora Córkę swą któremu Aktorowi słowo dawszy y podług stawienia... starania Matka dać których by to dwie po których... odpowiedzieli y onego do łastu przyięli... z tak ludźmi iako y Aktorowi uczyniwszy y do ochydy przyprowadziwszy tudzież do siostrów nieponiechay. Więc w tey sprawie daie się obiema Stronom dylacyi do Piątku blisko przyszłego aby dnia iutrzeyszego wzięli..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 585,
        "plik": "35_40_0_1_26_585_2063925.jpg",
        "pagina": "fol. 287r (287)",
        "rok": 1732,
        "kategoria": "Dylacja / Protestacja",
        "osoby_i_podmioty": "Kazimierz Słomkowski [Słomkowski]; Jan Zdyb [Zdyb]; Wigdor Leybusiowicz [Wigdor Leybusiowicz]; Majer [Majer]; Anna Tokarówna [Tokarz]",
        "opis_pozycji": "Dokończenie dylacji Kazimierza Słomkowskiego z Janem Zdybem (mediacja po dwóch ludzi); protestacja (czwartek po Trzech Królach 1732) starszego rabina Wigdora Leybusiowicza przeciw starszemu syndykowi synagogi kraśnickiej Majerowi o napaść na Rynku i przed Rezydencją, rozerwanie kontusza, urwanie dwóch guzów srebrnych i utratę 8 talarów bitych; początek protestacji (piątek po Trzech Królach 1732) Kazimierza Słomkowskiego młodziana przeciw Annie Tokarównie.",
        "kwoty_podatki": "8 talarów bitych",
        "transkrypcja": (
            "287\n"
            "...sobie po dwóch ludzi y wszelką mediacyą między sobą... w grzywnach które sam... w sprawie tak ludźmi iako y młodzianiaszkowi Aktorowi a pod temi terminami czyli się pogodzą czyli nie stawali bez pozwów wszyscy Rodzice y Panowie Konkurenci.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 5ta post Festum SSS Trium Regum 1732 Ano.\n"
            "Przed tenże Urząd personaliter stanąwszy Starszy Rabbin Wigdor Leybusiowicz solennie się protestował przeciw Starszemu Majerowi Syndykowi Synagogi Kraśnickiey którego protestanta pomieniony Majer napadłszy na Rynku raz, drugi raz y na... Prezydencyi kontusz na nim podarto na rękawie na lewey... kontusza kawałów dwa urwano godwabnych... y u kontusza pętlice poobrywali który protestant z tym się oświadczał że miał na Pańskie sprawować różnych rzeczy za pazuchą talarów bitych ośm które mu podczas tego szarpania z zapazuchy wypadły o co się protestant iterum atque iterum protestował że lubo był cokolwiek winien to mnie Pan Majer mógł inaczej zażyć a na drodze publiczney nie szarpać.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum SSS Trium Regum Proxima 1732 Ano.\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwy Kazimierz Słomkowski Młodzian który... Annie Tokarównie którey miał wielką łaskę iako od Rodziców tak od samej pomienioney Tokarówny a teraz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 586,
        "plik": "35_40_0_1_26_586_2063829.jpg",
        "pagina": "fol. 287v (287v)",
        "rok": 1732,
        "kategoria": "Komplanacja",
        "osoby_i_podmioty": "Kazimierz Słomkowski [Słomkowski]; Leybuś Boruchowicz [Leybuś Boruchowicz]; Jan Zdyb [Zdyb]; Wojciech Wilczyński [Wilczyński]; Anna Zdybówna [Zdyb]",
        "opis_pozycji": "Komplanacja i pokwitowanie (1732 r.) z własnoręcznym podpisem i krzyżykiem Kazimierza Słomkowskiego w sprawie zerwanego słowa małżeńskiego przeciw Janowi Zdybowi i jego zięciowi Wojciechowi Wilczyńskiemu: wycenione koszta 46 zł, ugoda na 24 zł (4 zł przepili i 20 zł odebrane, za 10 zł na wódkę i piwo u Leybusia Boruchowicza), zrzeczenie się dalszych pretensji i błogosławieństwo przed stanem małżeńskim.",
        "kwoty_podatki": "46 zł; 24 zł; 4 zł; 20 zł; 10 zł",
        "transkrypcja": (
            "287v\n"
            "...do skutku nie przyszło że lubo był pierwszym konkurentem y słowo pierwsze dane było pomienionemu Słomkowskiemu dobremu Słomkowskiemu słowo odmienne stało się. Tenże pomieniony Słomkowski miał kosztów na złotych Nro 46 na które koszta Urząd na Komplanacyą dał która Komplanacya zważywszy Słomkowskiego koszta uwazyli zł: Nro 24. Co Słomkowski przyjął y ustąpił zł: Nro 4 a na zł: Nro 20 przystał y przy Urzędzie odebrał złotych Nro 10 a drugie zł: Nro 10 za Wódkę y piwo przeżyli u Leybusia Boruchowicza. Ucciwy Jan Zdyb y z zięciem swym Woyciechem Wilczyńskim którego to Jana Zdyba y Jego Małżonkę o słowo niedotrzymane y za Jego koszta... kontentował y Ich Urzędnie... Salve sobie zostawia która założona była ratione Grzywien na Kościół na Dwór y na Urząd aby to co iest założono nie było odpuszczono y należycie oddano było. Do stanu Ślubnego ustępuiąc mnie pierwey na... niech Bóg błogosławi y na to się podpisuię że nie mam żadney okazyi y przeszkadzać nie powinienem na co się Urzędnie podpisuię a zamiast podpisania iako pisać nieumiejący swą ręką własną kładę znak krzyża św.:\n"
            "Kazimierz Słomkowski +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 587,
        "plik": "35_40_0_1_26_587_2064009.jpg",
        "pagina": "fol. 288r (288)",
        "rok": 1732,
        "kategoria": "Taksa / Dekret",
        "osoby_i_podmioty": "Mosiek Rubinek [Mosiek Rubinek]; Wawrzyniec Nowaczek [Nowaczek?]; Krzysztof Nowaczek [Nowaczek?]; Marcin Pasionek [Pasionek]",
        "opis_pozycji": "Taksa kontusza niebieskiego przechodzonego i podziurawionego bez podszewki na 9 zł dla Mośka Rubinka (środa po Niedzieli II po Trzech Królach 1732); dekret (wtorek po św. Agnieszce 1732) między Towarzystwem Skarbowym J.K.M. a Wawrzyńcem, Krzysztofem Nowaczkami [lub Kowaczkami?] oraz Marcinem Pasionkiem za bójkę i wyrzucenie towarzysza z gospody (nakaz więzienia i przeproszenia Pana Rotmistrza).",
        "kwoty_podatki": "9 zł",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Dominicam Secundam SSS Trium Regum 1732 Ano. 288\n"
            "Taxa Kontusza sukna Niebieskiego... przechodzonego y podziurawionego bez podszewki tylko sznurek niebieski w tymże kawałek który Kontusz otaxowany złotych Nro 9 ten kontusz dał taxować Niewierny Mosiek Rubinek.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 3tia post Festum Sanctae Agnetis et Martiris Proxima 1732 Ano.\n"
            "W sprawie y Akcyi między Ich Mościami Towarzystwem Skarbu Solnego J.K.M. Aktorami a Pozwanemi Ucciwemi Wawrzyńcem y Krzysztofem Nowaczkami y Marcinem Pasionkiem Gospodarzami w których u którego stał się chałas między Ich Mościami Towarzystwem z których Ich Mciów Towarzysz iednego kontuzyą zatarnowano y z gospody Jego własney wypchnięto y na nim... od... pętlice go odrywali. Sąd Ninieyszy Sprawy między stronami wysłuchawszy nakazuie aby Wawrzyniec y Krzysztof Nowaczek poszli na więzienie z którego nie wyidą aż ludźmi godnemi nie przeproszą naprzód Imci Pana Rotmistrza tudzież y tych Ich Mciów których dużo zagniewali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 588,
        "plik": "35_40_0_1_26_588_2064022.jpg",
        "pagina": "fol. 288v (288v)",
        "rok": 1732,
        "kategoria": "Dekret / Intromisja / Obdukcja",
        "osoby_i_podmioty": "Wawrzyniec Nowaczek [Nowaczek?]; Krzysztof Nowaczek [Nowaczek?]; Mosiek Chomiowicz [Mosiek Chomiowicz]; Chaja Nachymowiczówna [Nachymowicz]; Mosiek Eliaszowicz [Mosiek Eliaszowicz]; Siana Nachymowiczówna [Nachymowicz]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Szymon Frankiewicz [Frankiewicz]; Szymon Wiatrek [Wiatrek]; Benedykt Świątkowski [Świątkowski]; Andrzej Sadowski [Sadowski]; Jan Ślusarczyk [Ślusarczyk]; Łukasz Wójcik [Wójcik]; Paweł Czapliński [Czapliński]",
        "opis_pozycji": "Dokończenie dekretu z Towarzystwem Skarbowym (2 niedziele więzienia, 2 grzywny do kaplicy NMP Różańcowej i 2 grzywny sądowi, wadium 20 grzywien); intromisja domu przedanego przez Mośka Chomiowicza i Chaję Nachymowiczównę na rzecz Mośka Eliaszowicza Koplowicza i Siany Nachymowiczówny za 450 zł (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Szymon Wiatrek, Benedykt Świątkowski, pisarz Andrzej Sadowski, woźny Jan Ślusarczyk); początek obdukcji ran Łukasza Wójcika i Pawła Czaplińskiego.",
        "kwoty_podatki": "4 grzywny; 20 grzywien; 450 zł",
        "transkrypcja": (
            "288v\n"
            "...mnie byli ukontentowani to więzienie maią zasieść y po Grzywnie maią dać dwie per medium Kościołowi to iest do Kaplicy Nayświętszey Panny Różańcowey dwie drugie y dwie Sądowi a na potem gdyby miał który kolwiek z gospodarzy bez dania okazyi zaczynać z Towarzystwem ma dać takowy Grzywien nieodpuszczonych Nro 20 y więzienia Niedziel Nro 10 siedzieć gdyż to nie w woli Urzędu... ale z Pańskiey co Ich Mość Panowie Żołnierze stoią.\n"
            "Sub Eodem Actu.\n"
            "Intromissya Domu przedanego który przedał Mosiek Chomiowicz y Chaia Nachymowiczówna Mośkowi Eliaszowiczowi Koplowiczowi y Sianie Nachymowiczównie Małżonkom za Summę zł: Nro 450 na którey Intromissyi byli z Urzędu Oboynego zacni Sław. Mężowie Pan Wawrzyniec Pilaszkiewicz Wóyt, Szymon Frankiewicz, Szymon Wiatrek, Benedykt Świątkowski Bur: Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Jana Ślusarczyka opatrznika pod Zieloną rózgą oddali.\n"
            "In Cras[no]\n"
            "Obductio Uczciwych Łukasza Wuycika y Pawła Czaplińskiego którzy takowe pokazali rany: naprzód u Wuycika podrapania... na szyi podrapany... rana na... prawa łapa sina y oko prawe podbite y krwią... z tego u Wuycika Gardło drapane co obducenta a przy którey pokazał... obducentowi zadana..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 589,
        "plik": "35_40_0_1_26_589_2063854.jpg",
        "pagina": "fol. 289r (289)",
        "rok": 1732,
        "kategoria": "Obdukcja / Dekret",
        "osoby_i_podmioty": "Paweł Czapliński [Czapliński]; Marcin Latosiewicz [Latosiewicz]; Bartosz Trojczak [Trojczak]; Paweł Biegaj [Biegaj]; Jan Małborski [Małborski]; Janowa Chudzikowa [Chudzik]",
        "opis_pozycji": "Dokończenie obdukcji Pawła Czaplińskiego (pobicie po nosie, uchu i łokciu) przeciw Marcinowi Latosiewiczowi młodzianowi wroniarzowi [?]; dekret Bartosza Trojczaka przeciw Pawłowi Biegajowi o owies i żyto oraz 14 zł; początek dekretu Jana Małborskiego z małżonką przeciw wdowie Janowej Chudzikowej [?] o wzajemne pobicie w Święta Bożego Narodzenia.",
        "kwoty_podatki": "14 zł",
        "transkrypcja": (
            "289\n"
            "Paweł Czapliński takowe pokazał rany nad lewym uchem przy nosie wzdłuż na członek y w samym łokciu prawym na czaszce uderzony zapuchły któremu pobiciu daią winę Obducenci Marcinowi Latosiewiczowi Młodzianowi Wroniarzowi na co Obducenci świadectwo maią.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uczciwemi Bartoszem Troyczakiem Aktorem a Pozwanym Uczciwym Pawłem Biegaiem ato ratione Zboża co sobie pretenduie Aktor u Pozwanego Owsa korcy... Żyta korzec na który korzec żyta pożyczył pozwany Aktorowi... Więc Sąd między Stronami zważywszy nakazuie aby Aktor oddał w Niedzielę blisko przyszłą Owsa korzec tudzież pozwany ma oddać Żyto... grzywny na wino... co powinien będzie oddać bez żadney turbacyi ratione zaś pieniędzy zł: 14 za niedopłacenie Aktor aby się starał pozwany w prędkim czasie aby uspokoił Aktora bez żadnych prawnych terminów.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uczciwym Janem Małborskim y Małżonką Jego Aktorami a Pozwaną Uczciwą Janową Chudzikową ato ratione między sobą powadzenia się... w Święta Bożego Narodzenia strony drew y... co pozwana placąc biła Małżonkę Aktora co prawda że iakoby miała Aktorka bić pozwaną o co pozwana sprawy nierekwizowała w Urzędzie terazni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 590,
        "plik": "35_40_0_1_26_590_2063883.jpg",
        "pagina": "fol. 289r (289) — dublet mikrofilmowy skanu #589",
        "rok": 1732,
        "kategoria": "Obdukcja / Dekret (Dublet)",
        "osoby_i_podmioty": "Paweł Czapliński [Czapliński]; Marcin Latosiewicz [Latosiewicz]; Bartosz Trojczak [Trojczak]; Paweł Biegaj [Biegaj]; Jan Małborski [Małborski]; Janowa Chudzikowa [Chudzik]",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 289r (powtórne sfotografowanie strony z #589 na mikrofilmie 110405): obdukcja Pawła Czaplińskiego przeciw Marcinowi Latosiewiczowi, dekret Bartosza Trojczaka z Pawłem Biegajem oraz początek sprawy Jana Małborskiego z Janową Chudzikową.",
        "kwoty_podatki": "14 zł",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 289r — identyczna treść jak na skanie #589]\n"
            "289\n"
            "Paweł Czapliński takowe pokazał rany... Marcinowi Latosiewiczowi Młodzianowi Wroniarzowi... Sub Eodem Actu. W sprawie y Akcyi między Uczciwemi Bartoszem Troyczakiem Aktorem a Pozwanym Uczciwym Pawłem Biegaiem... Sub Eodem Actu. W sprawie y Akcyi między Uczciwym Janem Małborskim y Małżonką Jego Aktorami a Pozwaną Uczciwą Janową Chudzikową..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 591,
        "plik": "35_40_0_1_26_591_2063959.jpg",
        "pagina": "fol. 289v (289v)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Jan Małborski [Małborski]; Janowa Chudzikowa [Chudzik]; Zofia [Zofia]",
        "opis_pozycji": "Dokończenie dekretu w sprawie Jana Małborskiego przeciw wdowie Janowej Chudzikowej: za bezprawne pozywanie w Lublinie i publiczną konfuzję urzędu kraśnickiego (wspólnie z siostrą Zofią: «chłopi skurwysyny będą sędziami») Chudzikowa skazana na więzienie i 100 plag rózgami po wyjściu oraz zakaz zasiadania w żadnej gospodzie; Jan Małborski skazany na więzienie i wyprowadzenie się z żoną w ciągu 2 niedziel (wadium 10 grzywien i 2 niedziele więzienia).",
        "kwoty_podatki": "10 grzywien",
        "transkrypcja": (
            "289v\n"
            "...mieyskim ale bez żadney rekwizycyi ani czynienia Sprawiedliwości między Stronami Obiema maiąc pozwana w Lublinie swą Siostrę... czyli z opowieścią Zamkową czyli swoią niewinnie do szkody wielkiey pozwana przyprowadziła do szkody y do publiczney wagi tak Aktora iako y Urząd tuteyszy skonfundowała publicznie wołała Siostra iey Zofia albo mnie... to Chłopi skurwysyny będą Sędziami a tu sobie Sprawiedliwość uczynię y uczyniła za takowe uczynienia takowych poswarków y niesłusznych kalumnii Sąd nakazuie aby Janowa Chudzikowa poszła na więzienie w którym siedzieć będzie dni trzy, po wyjściu dwu trzeciego aby rózg wzięła publicznie plag Nro 100 za publiczną Konfuzyą Urzędu Kraśnickiego, który z nią na żadney Gospodzie niezasiadał. Za to zaś co się ważyła Małżonka Aktora lubo była pozwana motorką... za to ma Aktor iść na więzienie y do dwóch Niedziel ma fryszu do mieszkania inny po wyjściu dwóch Niedziel aby się za wczasu starał o inne mieszkanie. Vadia na potem te strony temu Dekretowi zadość uczynią po którey satisfakcyi Vadia między Stronami na potem któraby strona stronie okazyą dać miała ta strona ma dać Grzywien nieodpuszczonych Nro 10 per medium Parti et Judicio y więzienia tygodniów dwa siedzieć zadanych."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 592,
        "plik": "35_40_0_1_26_592_2064028.jpg",
        "pagina": "fol. 290r (290)",
        "rok": 1732,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Jan Chordejowski [Chordejowski?]; Matyjasz Struga [Struga]",
        "opis_pozycji": "Skazanie zaoczne Jana Chordejowskiego [?] na instancję Leybusia Ayzykowicza (piątek w święto Nawrócenia św. Pawła 1732: 2 grzywny i dzień więzienia); protestacja (poniedziałek po Oczyszczeniu NMP 1732) Leybusia Ayzykowicza przeciw Matyjaszowi Strudze o wywołanie jego winiarza na weselu i zabranie półkorca żyta, półkorca owsa oraz pszenicy.",
        "kwoty_podatki": "2 grzywny",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta ipso Festo Conversionis Sancti Pauli Apostoli 1732 Ano. 290\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Leybuś Ayzykowicz solennie się protestował przeciw Sław. Janowi Chordejowskiemu który pozwy wydawszy protestant y dylacya między stronami do którey dylacyi pomieniony Chordejowski niestanął na którego Contumationem Sąd założył że niestanął na czas naznaczony za który kontumacyą ma dać Grzywien dwie parti et Judicio y więzienia dzień siedzieć.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da post Festum Purificationis Beatissimae Virginis Mariae 1732.\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Leybuś Ayzykowicz solennie się protestował przeciw Matyjaszowi Strudze który protestant usłyszawszy od swego Winiarza który będąc na Weselu u ten Struga znieważył tegoż Winiarza, znieważywszy tegoż ten się rozgniewał y wywołał na Strugę zaś Leybusiowi ukradł Żyta półkorca y Owsa półkorca y mówi to Zboże dał do przedania com ci pieniądze przedawszy oddał po trosze pszenice kazał przychodzić ale nie chodził który pszenicę komu innemu przedał iako Superius w Akcie napisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 593,
        "plik": "35_40_0_1_26_593_2063873.jpg",
        "pagina": "fol. 290v (290v)",
        "rok": 1732,
        "kategoria": "Protestacja / Dekret",
        "osoby_i_podmioty": "Leszek Abramowicz [Leszek Abramowicz]; Mendel Abramowicz [Mendel Abramowicz]; Mosiek Eliaszowicz [Mosiek Eliaszowicz]; Andrzej Sadowski [Sadowski]; Zelman [Zelman]",
        "opis_pozycji": "Protestacja Leszka Abramowicza przeciw Mendlowi Abramowiczowi z żoną i dziećmi o pobicie na rynku, podrapanie za uchem, wyrwanie połowy pejsa i trzeciej części brody oraz utratę czapki i 2 zł szelągów za paruchę; akt (środa po św. Agacie 1732) z instancji Mośka Eliaszowicza przez pisarza Andrzeja Sadowskiego i z rozkazu Pana Administratora o wstrzymanie pisma starszych synagogi kraśnickiej dla Zelmana Żyda lubelskiego aż do rozprawy w sądach komisarskich.",
        "kwoty_podatki": "2 zł",
        "transkrypcja": (
            "Sub Eodem Actu 290v\n"
            "Przed tymże Urzędem personaliter stanąwszy Niew. Leszek Abramowicz Iweldt... solennie się protestował przeciw Mendlowi Abramowiczowi który protestanta bez żadney okazyi dušno publice na Rynku z swemi dziećmi y żoną zbili y złodzieystwo zadali na co protestant ma świadectwo o pobiciu y o zadaniu złodzieystwa na którego tak w mieście iak w Kraśniku żadnego mandamentu niemasz, który złodzieystwem którego protestanta pod uchem lewym podrapali y pejsa połowę wyrwali y podrapali do krwi... gdy obiedwie opuchłe od pobicia y około razów było podrapanych, także y na brodzie trzecią część brody prawie... wyrwano w którym biciu tegoż protestanta miał za paruchę w Orcach szelągami ze dwa złotych te mu się wysypały w tymże chałasie y czapkę protestantowi wzięto iako iakiemu złoczyńcy.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta post Festum Sanctae Agathae Virginis 1732.\n"
            "Na instancyą Niewiernego Mośka Eliaszowicza będąc Deputowanym z Urzędu Naszego Andrzej Sadowski Pisarz iako z rozkazu Jmci Pana Administratora tudzież według prośby pomienionego Mośka do Starszych Synagogi Kraśnickiey aby Zelmanowi Żydowi Lubelskiemu żadnego Pisma nie dawano Jemu do tych póki się nie rozprawi z tym Mośkiem w Naywyższych Sądach Komisarskich co tak starsi iako y Rabin z tym się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 594,
        "plik": "35_40_0_1_26_594_2064061.jpg",
        "pagina": "fol. 291r (291)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Mosiek Eliaszowicz [Mosiek Eliaszowicz]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Matyjasz Struga [Struga]; Szymon [Szymon]",
        "opis_pozycji": "Dokończenie zapisu o Mośku Eliaszowiczu; dekret Leybusia Ayzykowicza przeciw Matyjaszowi Strudze o sprzedane zboże (6 korcy żyta i 8 korcy owsa, uznane zeznań i dokumentów: zwrot półkorca żyta i półkorca owsa oraz za 2 korce żyta 10 zł i 2 korce owsa 5 zł — płatne w dwóch ratach po 7 zł 15 gr na Śródpoście i Przewodnią Niedzielę; pozwany oraz Szymon skazani na po grzywnie i 2 dni więzienia).",
        "kwoty_podatki": "10 zł; 5 zł; 7 zł 15 gr; 1 grzywna",
        "transkrypcja": (
            "291\n"
            "...obligowali iako żadnego skryptu nie wydamy.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Matyjaszem Strugą ato ratione przedania zboża Aktorowego żyta półkorca y owsa półkorca na co świadectwo iest iako przedane to zboże iest y sam się pozwany przyznał co pieniądze za to zboże odebrał. Aktor zaś pretenduie u pozwanego żyta korcy 6 y owsa kor: 8 do czego się pozwany nie przyznaie aby miał rozliczyć. Sąd Ninieyszy Sprawy między stronami przesłuchawszy unikaiąc obrazy Bożey iednak co sam Aktor mówił co mu mogło zginąć a do tego pozwany się nie przyznaie tylko iako się pokazało z świadectwa iednakowoż iako tey stronie tak y tey aby się strony obiedwie kontentowały ma dać Aktorowi pozwany eo instanti za półkorca żyta y owsa półkorca też same pieniądze co wziął od świadka a na potem aby dał pozwany Aktorowi za pretendujące zboże tylko za żyta korcy dwa zł: 10 za owsa korcy dwa zł: 5 per medium na Śródpoście drugą połowę na Przewodnią Niedzielę po zł: 7 gr 15. Na więzienie maią iść tak pozwany iako Szymon w którym maią siedzieć dwa dni y po iedney Grzywnie dać Sądowi y stronie za to iż pozwany na poko się niezareczył iako odda bez okazyi Aktorowi to co iest naznaczono Szymon zaś za to że Gospodarzowi nie opowiedział..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 595,
        "plik": "35_40_0_1_26_595_2063777.jpg",
        "pagina": "fol. 291v (291v)",
        "rok": 1732,
        "kategoria": "Dekret / Inkwizycja / Obdukcja",
        "osoby_i_podmioty": "Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Matyjasz Struga [Struga]; Lachman Słomowicz [Lachman Słomowicz]; Bartosz Zdyb [Zdyb]; Wojciech Gołant [Gołant]; Andrzej Sadowski [Sadowski]",
        "opis_pozycji": "Dokończenie dekretu Leybusia Ayzykowicza z Matyjaszem Strugą (apelacja stron o przysięgę w bóżnicy na Rodale); inkwizycja (piątek po św. Agacie 1732) z instancji Lachmana Słomowicza — zeznanie Bartosza Zdyba o 3 ćwierciach pszenicy dla żony i synów oraz o ćwierci pszenicy dla Kussinów [?]; obdukcja ran (poniedziałek 1732 r.) Wojciecha Gołanta z raną ciętą do kości na lewej stronie głowy i siną raną zadaną przez pisarza przysięgłego miejskiego Andrzeja Sadowskiego.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "291v\n"
            "...w dobre ale w poswarku... zaś pozwany... ma pociągać Aktora do Juramentu iako słusznie prawdziwie od niego za pokradzione zboże z piwnicy odebrał y aby w Bóżnicy na Rodale według rothy w zakonie opisaney przysiągł. Te strony niekontentowały się ale do apellowały.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum San: Agathae Virginis 1732 Ano.\n"
            "Na instancyą Niewiernego Lachmana Słomowicza wysłuchana iest Inkwizycya ratione pszenice co Ucciwy Bartosz Zdyb takowe powiedział słowa że moia żona słysząc upomnienie... Lachmana już temu lat Pół co ia sam poszedłem do... y z Lachmanem wzięliśmy trzy cw: pszenice... napili się... w rundach co ia sam poszedłem do Kussinów wziąłem... ćwierć pszenice za napitek gdyż Kasia za ten trunek co wypili Kussinowie niechciała przyjąć com musiał iść y wziąć za ten trunek pszenice ćwierć.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 2da post Dominicam 1mam SS Trium Regum 1732 Ano.\n"
            "Obductio Ucciwego Woyciecha Gołanta który takowe ukazał rany: naprzód na głowie na lewey stronie rana przecięta do kości na członek druga rana nie przecięta tylko sina zaszła stłuczona któremu pobiciu daie winę Sławetnemu Andrzejowi Sadowskiemu Pisarzowi Przysięgłemu Mieyskiemu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 596,
        "plik": "35_40_0_1_26_596_2063762.jpg",
        "pagina": "fol. 292r (292)",
        "rok": 1732,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Wojciech Tokarczyk [Tokarczyk]; Głowacka [Głowacka]; Machel Abramowicz [Machel Abramowicz]; Szmul Wigdorowicz [Szmul Wigdorowicz]; Stanisław Mendal [Mendal]",
        "opis_pozycji": "Dekret Wojciecha Tokarczyka przeciw wdowie Głowackiej o talara bitego wydanego przez jej zmarłego męża Machellowi Abramowiczowi (nakaz przysięgi Machella w bóżnicy na Rodale); dekret Szmulka Wigdorowicza przeciw Stanisławowi Mendalowi o dług 29 zł i prowizję za 16 niedziel (nakaz zapłaty 13 zł 15 gr oraz reszty, a za prowizję odprawienie wina do Turobina na św. Józef).",
        "kwoty_podatki": "1 talar bity; 29 zł; 13 zł 15 gr",
        "transkrypcja": (
            "Sub Eodem Actu 292\n"
            "W sprawie y Akcyi między Woyciechem Tokarczykiem Aktorem a Pozwaną Uczciwą Głowacką ato ratione talara bitego co pozwana powiada że Nieboszczyk Jey Mąż oddał Machelli Abramowiczowi. Abramowicz znowu powiada że Nieboszczyk tenże taler bity sprawiedliwie wydał Mięsem wydał Nieboszczykowi y ieszcze mnie przebrał nad ten taler bity. Sąd Ninieyszy Sprawy y kontrowersye między Stronami zważywszy nakazuie aby Machel w piątek da Bóg przyszły w Bóżnicy na Rodale według rothy w Zakonie Opisaney iako tenże Taler bity sprawiedliwie wydał Mięsem Niebo: a Głowacką po wykonanym Juramencie aby oddała bez żadney turbacyi y Prawnych Terminów Aktorowi Taler bity co się serio ninieyszym dekretem przykazuie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Szmulkiem Wigdorowiczem Aktorem a Pozwanym Ucciwnym Stanisławem Mendalem ato ratione długu złotych Nro 29 które został winien pozwany różnym czasem nabranemi od którey Summy Aktor sobie prowizyi pretenduie za Rok cały y niedziel Nro 16. Sąd Ninieyszy Sprawy między Stronami przesłuchawszy nakazuie aby pozwany Aktorowi wypłacił zł: 13 gr 15 a drugie tyleż drugie krom swego długu zł:... ratione zaś prowizyi aby Pozwany wino do Turobina odprawił na św. Józef za to zaś Aktor niema narzekać że się w czasie pozwanego nieustarczał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 597,
        "plik": "35_40_0_1_26_597_2064125.jpg",
        "pagina": "fol. 292v (292v)",
        "rok": 1732,
        "kategoria": "Inkwizycja / Obdukcja",
        "osoby_i_podmioty": "Tomasz Tyrawski [Tyrawski]; Maryasz Struga [Struga]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Rochla [Rochla]; Maryasz Antoniowicz [Antoniowicz?]; Stanisław Kidacki [Kidacki]; Stanisław Graś [Graś?]; Sebestyjan Stachowicz [Stachowicz]",
        "opis_pozycji": "Inkwizycja z instancji Tomasza Tyrawskiego — zeznanie 1. świadka Maryasza Strugi o zakupie winiarni od Ozyjasza Moszkowicza i Rochli w Święta Żydowskie (55 korcy żyta, 3 korce żyta w drugim, 6 korcy słodu piwnego, półtora korca pszenicy); obdukcja ran (środa przed św. Walentym 1732) Maryasza syna Antoniego winiarza przeciw Stanisławowi Kidackiemu i Stanisławowi Grasiowi; początek obdukcji Sebestyjana Stachowicza (rana głowy, ręki lewej i łopatki) przeciw Maryaszowi synowi Antoniego winiarza.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Sub Eodem 292v\n"
            "Na instancyą Ucciwego Tomasza Tyrawskiego wysłuchana iest Inkwizycya.\n"
            "1mus Testis Uczciwy Maryasz Struga sub Juramento to zeznał że ia w Święta Żydowskie za namówieniem mnie Ozyia zakupiłem Winiarnię w którey Winiarni Żyta było korcy 55. Item Żyta w drugim... było korcy 3, słodu piwnego korcy 6 w ten czas kiedym zastępował to o pszenicy nie powiadała Rochla aż potem kiedy Winiarz uszedł z Winiarni co do winiarni przyszedłszy rzekła ach Nie było tu korzec pszenice co na ten czas kiedy rewidowała nie było tylko korzec albo półtora albo półkorca.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum San: Valentini Proxima 1732 Ano.\n"
            "Obductio ran Maryasza Syna Antoniowego Winiarza który takowe pokazał rany naprzód Oko lewe sine y krwią zaszłe, bok prawy obducent utyskuie ręka lewa między łokciem y pięścią stłuczona, noga nad kostką stłuczona sina y napuchła któremu pobiciu daie winę Ucciwemu Stanisławowi Kidackiemu y Stanisławowi Grasiowi.\n"
            "Sub Eodem Actu.\n"
            "Obductio Uczciwego Sebestyjana Stachowicza który takowe pokazał rany naprzód na głowie dużo utyskuie po pobiciu kijem lubo nie poraniona nad okiem lewym zbito y zdrapano y na czole na twarzy kilka razów podrapanych na ręce lewey nad łokciem z tyłu na samym miękiszmu ręka sina odłoni y krwią zaszła na łopatce razów dwa sinich dużych y krwią zaszłych tenże obducent na bok lewy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 598,
        "plik": "35_40_0_1_26_598_2064101.jpg",
        "pagina": "fol. 293r (293)",
        "rok": 1732,
        "kategoria": "Obdukcja / Inkwizycja / Dekret",
        "osoby_i_podmioty": "Sebestyjan Stachowicz [Stachowicz]; Maryasz Antoniowicz [Antoniowicz?]; Andrzej Sadowski [Sadowski]; Stanisław Dębek [Dębek?]; Wojciech Gołant [Gołant]; Wojciech Jasiewicz [Jasiewicz?]",
        "opis_pozycji": "Dokończenie obdukcji Sebestyjana Stachowicza (palce obu rąk pobite) przeciw Maryaszowi synowi Antoniego winiarza; inkwizycja z instancji pisarza Andrzeja Sadowskiego — zeznanie 1. świadka Stanisława Dębka [?] o bójce u Wojciecha Jasiewicza [?] między pisarzem Sadowskim a Wojciechem Gołantem (Gołant nazwał Sadowskiego złodziejem, rzucił go o podłogę, a Sadowski uderzył go laską w głowę); początek dekretu Wojciecha Gołanta przeciw pisarzowi Andrzejowi Sadowskiemu.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "293\n"
            "...dużo utyskuie y członek u obydwu rąk na dwóch palcach pozbijane któremu pobiciu daie winę Maryaszowi Antoniowemu Winiarzowi.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Sław. Andrzeja Sadowskiego wysłuchana iest Inkwizycya.\n"
            "1mus Testis Uczciwy Stanisław Dębek Sub Juramento zeznał: naprzód Ucciwy Woyciech Galant napastował Woyciecha Jasiewicza o rękawicę potem siedząc sobie... zastał tam... w sieni... Sadowski z przedmieszczanami dwiema głowę wetknął do sieni y rzekł temi słowy Panowie aby mi... były na to Sadowski odpowiedział żeś z nami nie pił aniś siedział twoich rękawic niewidzieliśmy... potem czapkę wziął mówiąc... w ręce y u czupryny... przy tym wielu ludzi y ia w tym się rąk chwyciwszy Sadowski ia pogański synu chwała Bogu nie odbierasz nic odemnie w tym tegoż Galanta uderzył w głowę laseczką cienką w głowę y uraził go gdyż przez gołą głowę potem znowu wołał ty psie złodzieju tam sobie... rzemieślnik skarbny... co się y powtóre Galantowi laseczką dostało potem uchodził Sadowski dalszego chałasu już u drzwi z tyłu Jego za czuprynę pochwyciwszy y o ziemię na wznak o podłogę uderzywszy głową tłukł o ziemię y kolanem w piersi uderzył co już Sadowski zdechł coś my skoczyli ledwośmy Sadowskiego z rąk wydarli y w tym Sadowski poszedł.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między stronami niżey opisanemi Ucciwy Woyciech Galant Aktorem a Pozwanym Sławetnym Andrzejem Sadowskim Pisarzem Przysięgłym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 599,
        "plik": "35_40_0_1_26_599_2063733.jpg",
        "pagina": "fol. 293v (293v)",
        "rok": 1732,
        "kategoria": "Dekret / Protestacja",
        "osoby_i_podmioty": "Wojciech Gołant [Gołant]; Andrzej Sadowski [Sadowski]; Juda Berkowicz [Juda Berkowicz]; Berek [Berek]",
        "opis_pozycji": "Dokończenie dekretu Wojciecha Gołanta przeciw pisarzowi Andrzejowi Sadowskiemu (Sadowski ma opatrzyć i przeprosić Gołanta, a o zadanie złodziejstwa Gołanta sprawa odesłana do sądu); protestacja (środa przed św. Maciejem Apostołem 1732) żyda Judy Berkowicza przeciw ojcu, matce i szwagrowi o donację dwóch ławek w szkole męskiej i białogłowskiej synagogi kraśnickiej (deklaracja wypłaty szwagrowi po śmierci rodziców i zastrzeżenie przeciw grabieży za długi ojcowskie).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "293v\n"
            "...Kraśnickim ato ratione pobicia że zadał Aktor Pozwanemu złodzieystwo z strony własney. Pozwany zaś nie... tego w rękę... y są świadomi... tym uderzył go nie... żalu... Ninieyszy między stronami wyrozumiawszy y one... na... że Dekretem swoim... Sławetny Andrzej Sadowski za tego pobicie y rozkrwawienie aby one ma... powrócił y deprekacyą uczynił. Ze zaś na Aktora iest początek zadawania złodzieystwa na Pozwanego to się zostawia salwa prawa za torem.\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 4ta ante Festum Sancti Mathiae Apostoli Proxima 1732 Ano.\n"
            "Przed tenże Urząd personaliter stanąwszy Niewierny Juda Berkowicz solennie się protestował przeciw Oycu swemu Matce y Szwagrowi swemu ato ratione ławek dwóch w Szkole Synagogi Kraśnickiey tak w Męskiey iako y Białogłowskiey na które ławki donacyą czyni... winnemu zięciowi swemu a Szwagrowi protestanta który protestant bliższym czyniąc się do tych ławek iako Syn y deklaruie według Sądu pieniądze oddać Szwagrowi swemu po śmierci Oyca y Matki Jego co sobie protestant obwarował aby za żadnych długach Oycowskich nie był nigdy grabiony o co iterum atque iterum protestował się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 600,
        "plik": "35_40_0_1_26_600_2063650.jpg",
        "pagina": "fol. 294r (294)",
        "rok": 1732,
        "kategoria": "Inkwizycja / Dekret",
        "osoby_i_podmioty": "Balcerowa Kaźmierska [Kaźmierski]; Kazimierzowa Solicka [Solicki]; Kazimierzowa Pilaszkiewiczowa [Pilaszkiewicz]; Antoni Nowaczek [Nowaczek]; Maryasz Struga [Struga]",
        "opis_pozycji": "Inkwizycja (piątek przed św. Maciejem Apostołem 1732) z instancji Balcerowej Kaźmierskiej i Kazimierzowej Solickiej przeciw upitej Kazimierzowej Pilaszkiewiczowej: zeznania Antoniego Nowaczka i Maryasza Strugi o rzucaniu garncem i ćwiercią w głowę i gębę oraz publicznym wyzywaniu od podwik; dekret skazujący Kazimierzową Pilaszkiewiczową na po jednej grzywnie obu aktorkom, trzecią sądowi, 3 dni więzienia w poście i publiczną deprekację w domach (wadium 10 grzywien i tydzień więzienia).",
        "kwoty_podatki": "3 grzywny; 10 grzywien",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi Feria 6ta ante Festum Sancti Mathiae Apostoli 1732 Ano. 294\n"
            "Na Affektacyą Ucciwey Balcerowey Kaźmierskiey y Kazimierzowey Solickiey wysłuchana iest Inkwizycya którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Sub Juramento pectorali hæc Formalia recognovit Ucciwy Antoni Nowaczek który będąc z początku aż do końca przy publicznych niecnych łajaniach na Balcerową y na Solicką na tęż Solicką wziąwszy garnek... dwie razy na nią cisnęła po tym na Balcerową wziąwszy sadła ćwierć dwa razy raz ią trafiła w gębę a drugi raz w głowę ktora pokazała posiniechłą no podwikę na które osoby wołała co iey mogła słów na do gęby przynieść, Ucciwa Kazimierzowa Pilaszkiewiczowa będąc na ten czas dużo pijana.\n"
            "2dus Testis Ucciwy Maryasz Struga Similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Ucciwemi Balcerową Kaźmierską y Kazimierzową Solicką Aktorkami a Pozwaną Ucciwą Kazimierzową Pilaszkiewiczową ato ratione powadzenia się z sobą y pobicia Aktorek które Aktorki nie były winne iako się z Inkwizycyi pokazało ale pozwana upiwszy się niewinnie zbiła Balcerową y poszarpatała za... podwikę tudzież słowa nie ucciwe wołała swój dom prawie kalając tudzież y na Solicką ich publiczne słowa wołała y mszę... y ćwiercią w głowę dwa razy ciskała. Sąd Ninieyszy Sprawy między stronami wyrozumiawszy tudzież Inkwizycya przesłuchawszy nakazuie aby pozwana dała naprzód dwiema Aktorkom po Grzywnie iedney y Sądowi trzecią y więzienia trzy dni siedzieć w post da Bóg wstąpiwszy y tymże Aktorkom aby w Domach Ich solenną deprekacyą uczyniła godnemi białogłowami przy bytności y Mężczyzn. Vadia na potem któraby strona stronie miała by dać okazyą ma dać Grzywien Nro 10 per medium parti et Judicio y więzienia za to tygodniów siedzieć."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert len(main_data) == 600, f"Oczekiwano 600 skanów, jest {len(main_data)}"

with open("main_data_j26_part24.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j26_part24.json: łącznie 600 skanów (dodano 25 nowych).")
