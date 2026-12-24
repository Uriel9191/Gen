#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 21 (skany #501-#525) — Generator głównej bazy J26:
tworzy main_data_j26_part21.json na bazie main_data_j26_part20.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part20.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 500, f"Oczekiwano 500 skanów, jest {len(main_data)}"

nowe_skany = [
    {
        "nr_skanu": 501,
        "plik": "35_40_0_1_26_501_2063590.jpg",
        "pagina": "fol. 246r (246)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Protestacja",
        "osoby_i_podmioty": "Lewko Szymonowicz [Lewko Szymonowicz]; Wierzbicki [Wierzbicki]; Andrzej Sadowski [Sadowski]; Tomasz Tyrawski [Tyrawski]; Stanisław Tyrawski [Tyrawski]; Grzegorz Fox [Fox]; Wawrzyniec Kozieł [Kozieł]; Jan Kowalik [Kowalik]; Mosyn [Mosyn?]",
        "opis_pozycji": "Zakończenie spisu zaginionej odzieży w sprawie Lewka Szymonowicza (2 żupany, kontusz za 65 zł 22 gr, pas za 16 zł od Pana Wierzbickiego); inkwizycja Andrzeja Sadowskiego i Tomasza Tyrawskiego (sukcesorów Stanisława Tyrawskiego i Grzegorza Foxa) o plac ze sklepami po Grzegorzu Foxie (zeznania Wawrzyńca Kozła i Jana Kowalika); protestacja Lewka Szymonowicza przeciw Mosynowi o zatrzymanie kaczki od pana Sobieszczańskiego.",
        "kwoty_podatki": "29 zł 22 gr; 36 zł; 65 zł 22 gr; 16 zł",
        "transkrypcja": (
            "246\n"
            "stary żupan był atłasowy niebieski... żupan szamuszowy... naprzód żupany obadwa zabrane wzięto złotych No 29 gr 22, za kontusz wzięto złotych 36, co uczyni zł 65 gr 22; pas wzięty od Pana Wierzbickiego zł 16.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Sławetnych Andrzeja Sadowskiego y Tomasza Tyrawskiego Sukcessorów Nieboszczyka Stanisława Tyrawskiego i Grzegorza Foxa wysłuchana iest Inkwizycya ratione placu z sklepami pozostałych po Nieboszczyku Grzegorzu Foxie:\n"
            "1mus Testis Wawrzyniec Kozieł recognovit... w Wielkim sklepie wszystkie cztery ściany całe były... 2dus Testis Jan Kowalik similia recognovit.\n"
            "Actum Feria 5ta post Festum S. Joannis Baptistae 1727: Lewko Szymonowicz protestował przeciw Mosynowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 502,
        "plik": "35_40_0_1_26_502_2063538.jpg",
        "pagina": "fol. 246v (246v)",
        "rok": 1727,
        "kategoria": "Kwitacja / Protestacja",
        "osoby_i_podmioty": "Jan Barankowicz [Barankowicz]; Matyjasz Koszykowicz [Koszykowicz]; Kazimierz Solicki [Solicki]; Mendel Abramowicz [Mendel Abramowicz]",
        "opis_pozycji": "Kwitacja z własnoręcznym podpisem Matyjasza Koszykowicza dla Jana Barankowicza i jego żony z chałupy, gruntu i wszelkich pretensji (po św. Piotrze i Pawle 1727); solenna protestacja szlachetnego Kazimierza Solickiego (po św. Małgorzacie 1727) przeciw żydowi Mendlowi Abramowiczowi rzeźnikowi kraśnickiemu o wyciągnięcie pistoletów w komorze, napaść na rynku i pobicie.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "246v\n"
            "Actum Coram Officio Composito Crasnicensi Feria 2da post Festum Sanctorum Petri et Pauli Apostolorum 1727.\n"
            "Przed tymże Urzędem Sławetny Jan Barankowicz y z Małżonką swoją według dekretu od Uczciwego Matyjasza Koszykowicza... kwitował z chałupy, gruntu y z wszystkich pretensyi: Matyjasz Koszykowicz [autograf].\n"
            "Actum Coram Officio Advocatiali Feria 3tia post Festum Sanctae Margarithae 1727.\n"
            "Personaliter stanąwszy Szlachetny Pan Kazimierz Solicki solennie z wielkim żalem protestował się naprzeciw Niewiernemu Mendlowi Abramowiczowi Rzeźnikowi Kraśnickiemu... pistolety w komorze... na rynku... pobicie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 503,
        "plik": "35_40_0_1_26_503_2064311.jpg",
        "pagina": "fol. 247r (247)",
        "rok": 1727,
        "kategoria": "Wizja / Inkwizycja / Dekret / Protestacja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Szymon Stankiewicz [Szymon Stankiewicz]; Marcinowa Kępina [Kępina]; Wawrzyniec Jardzyk [Jardzyk]; Wojciech Jardzyk [Jardzyk]; Augustyn Piotrowczyk [Piotrowczyk]; Adam Wilczyński [Wilczyński]; Adam Potokowicz [Adam Potokowicz]; Andrzej Sadowski [Sadowski]; Andrzej Pełka [Pełka]; Jakub Staszek [Staszek?]; Jan Celej [Celej?]; Andrzej Błażejowski [Błażejowski]",
        "opis_pozycji": "Wizja szkód poczynionych świniami przed św. Wawrzyńcem 1727 u Stanisława Biegaja, Szymona Stankiewicza, Marcinowej Kępiny, Wawrzyńca i Wojciecha Jardzyków oraz Augustyna Piotrowczyka (deputaci Adam Wilczyński, Szymon Stankiewicz, Adam Potokowicz, Andrzej Sadowski); inkwizycja i wyrok Andrzeja Pełki przeciw Janowi Celejowi o pobicie parobka i zniewagi (świadek Jakub Staszek, 6 grzywien, tydzień więzienia); protestacja pana Andrzeja Błażejowskiego przeciw Janowi Potokowiczowi.",
        "kwoty_podatki": "6 grzywien",
        "transkrypcja": (
            "247\n"
            "Actum Coram Officio Composito Feria 6ta ante Festum Sancti Laurentii 1727.\n"
            "Wizya szkody poczynionej na krescencyi świniami: u Stanisława Biegaja pszenicy snopów 6, u Szymona Stankiewicza snopów 40, u Marcinowej Kępiny snopów 30, u Wawrzyńca i Wojciecha Jardzyków snopów 30, u Augustyna Piotrowczyka snopów 15. Wizyą uczynili Adam Wilczyński, Szymon Stankiewicz, Adam Potokowicz, Andrzej Sadowski.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Andrzeja Pełki: Testis Jakub [Staszek?] recognovit... W sprawie między Andrzejem Pełką a Janem Celejem [?]... grzywien 6 i więzienia tydzień.\n"
            "Sub Eodem Actu.\n"
            "Urodzony Pan Andrzej Błażejowski protestował przeciw Janowi Potokowiczowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 504,
        "plik": "35_40_0_1_26_504_2063699.jpg",
        "pagina": "fol. 247v (247v)",
        "rok": 1727,
        "kategoria": "Prawo miejskie / Protestacja",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Józef Latosiewicz [Latosiewicz?]; Michał Żminda [Żminda]; Wojciech Kochoń [Kochoń?]; Józef Baradziej [Baradziej?]; Antoni Latosiewicz [Latosiewicz?]; Kazimierz Bzdzik [Bzdzik]; Maciej Celej [Celej?]; Stanisław Myśliński [Myśliński]; Adam Potokowicz [Adam Potokowicz]; Jan Bzdzik [Bzdzik?]; Błażej Młynarz [Młynarz?]",
        "opis_pozycji": "Cztery wpisy przyjęcia prawa miejskiego (magdeburskiego) za prezydencji Szymona Stankiewicza w 1727 r.: Józef Latosiewicz i Michał Żminda (22 I 1727), Wojciech Kochoń i Józef Baradziej (9 II 1727), Antoni Latosiewicz i Kazimierz Bzdzik (5 III 1727) oraz Maciej Celej i Stanisław Myśliński (5 III 1727); protestacja przed Narodzeniem NMP 1727 r. przeciw młynarzowi podleskiemu Błażejowi o próbę pozabijania świń siekierą i napaść z miotłą przy świadkach Szymonie Stankiewiczu i Adamie Potokowiczu.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "247v\n"
            "Die 22 Januarii 1727 Sub Praesidentia Famati Simonis Stankiewicz Honesti Josephus Latosiewicz et Michael Żminda Jus Civile susceperunt...\n"
            "Die 9na Februarii Eodem Anno: Albertus [Kochoń?] et Josephus [Baradziej?] Jus Civile susceperunt...\n"
            "Die 5ta Martii 1727 Anno: Antonius Latosiewicz et Casimirus [Bzdzik?] Jus Civile susceperunt...\n"
            "Eadem Die et Anno: Mathias Celej [?] et Stanislaus Myśliński Jus Civile susceperunt...\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Nativitatis B.M.V. 1727 Anno.\n"
            "Stanąwszy protestował przeciw Uczciwemu Błażejowi [?] Młynarzowi Podleskiemu o próbę pozabijania świń siekierą... w obecności deputowanych Szymona Stankiewicza i Adama Potokowicza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 505,
        "plik": "35_40_0_1_26_505_2064201.jpg",
        "pagina": "fol. 248r (248)",
        "rok": 1727,
        "kategoria": "Wizja / Obdukcja / Komplanacja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Szymon Stankiewicz [Szymon Stankiewicz]; Adam Wilczyński [Wilczyński]; Szymon Świątek [Świątek?]; Maryasz Struga [Struga?]; Marcinowa Cwiekowa [Cwiekowa?]; Matyjasz Zagoyski [Zagoyski]; Wawrzyniec Jardzyk [Jardzyk]; Augustyn Piasecki [Piasecki]",
        "opis_pozycji": "Wizja na żądanie Stanisława Biegaja w obecności Szymona Stankiewicza, Adama Wilczyńskiego i Szymona Świątka; obdukcja ran oka i skroni Maryasza Strugi przeciw Marcinowej Cwiekowej; sprawa i ugoda (komplanacja) przed Narodzeniem NMP 1727 r. między Matyjaszem Zagoyskim i Maryaszem Strugą a Wawrzyńcem Jardzykiem, Augustynem Piaseckim i Marcinową Cwiekową (wadium 6 grzywien i tydzień więzienia).",
        "kwoty_podatki": "6 grzywien (wadium)",
        "transkrypcja": (
            "248\n"
            "Sub Eodem Actu 248.\n"
            "Na instancyą Uczciwego Stanisława Biegaja była deputowana... Szymona Stankiewicza y Adama Wilczyńskiego, Szymona Świątka...\n"
            "Sub Eodem Actu.\n"
            "Obducya Uczciwego Maryasza Strugi [?] który pokazał pod okiem brwi i na skroni... daje winę Marcinowej Cwiekowej...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Nativitatis B.M.V. 1727 Anno.\n"
            "W sprawie między Matyjaszem Zagoyskim i Maryaszem Strugą Aktorami a Pozwanymi Wawrzyńcem Jardzykiem, Augustynem Piaseckim i Marcinową Cwiekową... daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Między Matyjaszem Zagoyskim y Maryaszem Strugą z jednej a Wawrzyńcem Jardzykiem, Augustynem Piaseckim i Marcinową Cwiekową stanęła komplanacya... wadium grzywien 6..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 506,
        "plik": "35_40_0_1_26_506_2064205.jpg",
        "pagina": "fol. 248v (248v)",
        "rok": 1727,
        "kategoria": "Obdukcja / Protestacja / Dylacja",
        "osoby_i_podmioty": "Marcinowa Wardężyna [Wardężyna]; Paweł Wiatrek [Wiatr]; Rochla Szyszowa [Szyszowa?]; Grzegorz Rycierz [Rycierz]; Marcinowa Kępina [Kępina]; Antoni Jagiełka [Jagiełka?]; Kazimierz Tokarczyk [Tokarczyk]",
        "opis_pozycji": "Obdukcja Marcinowej Wardężyny po Narodzeniu NMP 1727 po pobiciu kijem (kilkanaście razów w krzyż) przeciw Pawłowi Wiatrkowi; protestacja po Podwyższeniu Krzyża Św. 1727 żydówki Rochli Szyszowej przeciw Grzegorzowi Rycierzowi o pobicie służącej dziewki, wybicie drzwi i stłuczenie szklanki przez Rycierzową; dylacje po św. Mateuszu 1727 w sprawach Marcinowej Kępiny z Marcinową Wardężyną oraz Antoniego Jagiełki z Kazimierzem Tokarczykiem.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "248v\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Nativitatis B.M.V. 1727 Anno.\n"
            "Obducya Uczciwej Marcinowej Wardężyny która pokazała rany... kijem uderzona... daje winę Uczciwemu Pawłowi Wiatrkowi.\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sanctae Crucis 1727 Anno.\n"
            "Protestatio Niewiernej Rochli [Szyszowej?] przeciw Uczciwemu Grzegorzowi Rycierzowi który tejże protestantki dziewkę służebną zbił... i Małżonka Rycierzowa szklankę stłukła...\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sancti Matthaei Anno 1727.\n"
            "W sprawie między Marcinową Kępiną a Marcinową Wardężyną o pobicie chłopca daje się dylacya...\n"
            "W sprawie między Antonim [Jagiełką?] a Kazimierzem Tokarczykiem o zadanie złodziejstwa daje się dylacya..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 507,
        "plik": "35_40_0_1_26_507_2063629.jpg",
        "pagina": "fol. 249r (249)",
        "rok": 1727,
        "kategoria": "Komplanacja / Inkwizycja",
        "osoby_i_podmioty": "Jakub Dubay [Dubay]; Bartosz Radkowski [Radkowski?]; Andrzej Radkowski [Radkowski?]; Tomasz Zdyb [Zdyb]; Stanisław Biegaj [Biegaj]; Józef Jardzyk [Jardzyk]; Eliasz Koplik [Eliasz Koplik]; Franciszek Gorzałkowski [Gorzałkowski]",
        "opis_pozycji": "Komplanacja z krzyżykami niepiśmiennych Jakuba Dubaya i komplanatorów Tomasza Zdyba, Stanisława Biegaja oraz Józefa Jardzyka z Bartoszem Radkowskim (wypłata 10 zł na obrazy do fary i 5 zł w 2 ratach, z kwitem od Andrzeja Radkowskiego); początek inkwizycji żyda Eliasza Koplika (zeznanie szlachetnego posesora dóbr Franciszka Gorzałkowskiego o zajściu w niedzielny targ przy piciu oliwy i tabaki u Koplika).",
        "kwoty_podatki": "10 zł (na obrazy); 5 zł (2 raty); 2 zł",
        "transkrypcja": (
            "249\n"
            "Sub Eodem Actu 249.\n"
            "Między Uczciwym Jakubem Dubajem... a Bartoszem Radkowskim stanęła komplanacya... złotych 10 leguje do Fary Kraśnickiej na obrazy... po 5 zł w ratach dwóch (Wszystkich Świętych 1727, NMP Oczyszczenia)... "
            "Kładą znaki krzyża: Jakub Dubay +, Tomasz Zdyb +, Stanisław Biegaj +, Józef Jardzyk +.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Eliasza Koplika wysłuchana iest Inkwizycya:\n"
            "1mus Testis Szlachetnie Urodzony Posesor dóbr Imć Pan Franciszek Gorzałkowski przyszedłszy w dzień niedzielny podczas targu do tegoż Koplika kazał sobie dać oliwy za grosz... y tabaki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 508,
        "plik": "35_40_0_1_26_508_2063661.jpg",
        "pagina": "fol. 249v (249v)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Intromisja / Protestacja",
        "osoby_i_podmioty": "Franciszek Gorzałkowski [Gorzałkowski]; Jan Grymuza [Grymuza]; Szymon Eliaszowicz [Szymon Eliaszowicz]; Rochla Pinkwasowa [Pinkwasowa]; Szymon Stankiewicz [Szymon Stankiewicz]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]; Jan Mrożek [Mrożek?]; Eliasz Koplik [Eliasz Koplik]; Jakub Skrzypek [Skrzypek]; Stanisław Bryczek [Bryczek]",
        "opis_pozycji": "Zakończenie zeznania i własnoręczny podpis Franciszka Gorzałkowskiego; intromisja ogrodu za Bramą Lubelską przy winiarni sprzedanego przez Jana Grymuzę żydom Szymonowi Eliaszowiczowi i Rochli Pinkwasowej za 50 zł (przy burmistrzu Szymonie Stankiewiczu, ławniku Jakubie Zysku, pisarzu Andrzeju Sadowskim); protestacja po św. Mateuszu 1727 (lub św. Krzyżu) żyda Eliasza Koplika przeciw chłopom ze wsi Rzeczyca Księża (Jakubowi Skrzypkowi i Stanisławowi Bryczkowi) o pobicie o tabakę w dzień targowy.",
        "kwoty_podatki": "50 zł (ogród za Bramą Lubelską)",
        "transkrypcja": (
            "249v\n"
            "własną ręką podpisuję się: Franciszek Gorzałkowski [autograf].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 3tia post Festum Sancti Mathaei Evangelistae 1727 Anno.\n"
            "Intromissya kupionego ogroda od Sławetnego Jana Grymuzy którą sprzedał Niewiernym Szymonowi Eliaszowiczowi y Rochli Pinkwasowej za Bramą Lubelską przy drodze... za summę złotych No 50. Praesentes: Szymon Stankiewicz Burmistrz, Jakub Zysk Ławnik, Andrzej Sadowski Pisarz, Jan [Mrożek?].\n"
            "Sub Eodem Actu.\n"
            "Niewierny Eliasz Koplik protestował przeciw chłopom ze wsi Rzeczycy Księżej Jakubowi Skrzypkowi y Stanisławowi Bryczkowi o napaść o tabakę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 509,
        "plik": "35_40_0_1_26_509_2064228.jpg",
        "pagina": "fol. 250r (250)",
        "rok": 1727,
        "kategoria": "Protestacja / Obdukcja",
        "osoby_i_podmioty": "Stanisław Bryczek [Bryczek]; Eliasz Koplik [Eliasz Koplik]; Leyzor Dawidowicz [Leyzor Dawidowicz]; Józef Zdyb [Zdyb]",
        "opis_pozycji": "Zakończenie protestacji Eliasza Koplika przeciw Stanisławowi Bryczkowi (pobicie córki i namówienie parobka do fałszywego świadectwa); obdukcja po św. Michale Archaniele 1727 żyda Leyzora Dawidowicza przeciw Józefowi Zdybowi o pobicie na lewym boku i dłoni.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "250\n"
            "tenże Bryczek... ją uderzył pięścią w gębę... poszedł do kościoła i udał córkę moją jakoby go Żydzi podeptali... co do akt zapisano y wydano.\n"
            "Actum Coram Officio Advocatiali Feria 3tia post Festum S. Michaelis Archangeli proxima Anno 1727.\n"
            "Obducio vulnerum Niewiernego Leyzora Dawidowicza który pokazał takie rany na lewej stronie na boku... daje winę Sławetnemu Józefowi Zdybowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 510,
        "plik": "35_40_0_1_26_510_2064155.jpg",
        "pagina": "fol. 250v (250v)",
        "rok": 1727,
        "kategoria": "Inkwizycja",
        "osoby_i_podmioty": "Antoni Jardzyk [Jardzyk]; Kazimierz Bartoszek [Bartoszek]; Kazimierz Tokarczyk [Tokarczyk]; Andrzej Tokarz [Tokarz]",
        "opis_pozycji": "Inkwizycja po św. Mateuszu 1727 r. na instancję Antoniego Jardzyka przeciw Kazimierzowi Tokarczykowi i jego żonie: zeznania Kazimierza Bartoszka (o wyzwiskach od złodziei i szkodzie w polu) oraz Andrzeja Tokarza (o kaleczeniu bydlęcia przez wilka i zwadzie Kazimierzowej Tokarczykowej z Jardzykową).",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "250v\n"
            "Actum Coram Officio Composito Feria 4ta post Festum Sancti Mathaei Apostoli Anno 1727.\n"
            "Na instancyą Uczciwego Antoniego Jardzyka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Kazimierz Bartoszek recognovit: będąc uproszony od Jardzyka w poselstwie do Kazimierza Tokarczyka... co mi żonę złodziejką nazywa...\n"
            "2dus Testis Andrzej Tokarz recognovit: żem widział co przyszła Kazimierzowa Tokarczykowa do Jardzykowej y wołała na Jardzykową złodziejki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 511,
        "plik": "35_40_0_1_26_511_2063675.jpg",
        "pagina": "fol. 251r (251)",
        "rok": 1727,
        "kategoria": "Inkwizycja / Dekret / Dylacja / Wizja",
        "osoby_i_podmioty": "Pantowa Rymarczykowa [Rymarczykowa]; Antoni Jardzyk [Jardzyk]; Kazimierz Tokarczyk [Tokarczyk]; Mikołaj Biegaj [Biegaj]; Tomasz Trojczak [Trojczak]; Matyjasz Skanga [Skanga?]; Stanisław Brześ [Brześ?]; Stanisław Biegaj [Biegaj]; Szymon Wiatrek [Wiatr]; Wojciech Koza [Koza]",
        "opis_pozycji": "Trzecie zeznanie w sprawie Jardzyka (Pantowa Rymarczykowa); wyrok w sprawie Antoniego Jardzyka przeciw Kazimierzowi Tokarczykowi o wzajemne wyzwiska od złodziei i szkodę w kapuście, tatarcze, marchwi i pasternaku (2 grzywny, więzienie i przeprosiny); dylacja Mikołaja Biegaja i Tomasza Trojczaka przeciw Matyjaszowi Skandze o ćwierć pola Pilachowskiego; wizja szkody w owsie młynarza podmiejskiego Stanisława Brzesia przez Stanisława Biegaja i Szymona Wiatrka przeciw Wojciechowi Kozie (2 kopy).",
        "kwoty_podatki": "2 grzywny; 14 grzywien (wadium)",
        "transkrypcja": (
            "251\n"
            "3tius Testis Uczciwa Pantowa Rymarczykowa similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Antonim Jardzykiem i Małżonką jego a Kazimierzem Tokarczykiem i Małżonką jego o zadanie złodziejstwa i szkodę w kapuście, tatarce, marchwi... Sąd nakazuje aby obiedwie strony poszły na więzienie i przeprosiły się...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Mikołajem Biegajem i Tomaszem Trojczakiem a Matyjaszem [Skangą?] o ćwierć pola Pilachowskiej daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Na affektacyą Stanisława [Brzesia?] Młynarza Podmiejskiego wizya w owsie: Stanisław Biegaj i Szymon Wiatrek uznali szkody kóp dwie, winę dają Wojciechowi Kozie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 512,
        "plik": "35_40_0_1_26_512_2063647.jpg",
        "pagina": "fol. 251r (dublet mikrofilmowy)",
        "rok": 1727,
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Antoni Jardzyk [Jardzyk]; Kazimierz Tokarczyk [Tokarczyk]; Mikołaj Biegaj [Biegaj]; Tomasz Trojczak [Trojczak]; Wojciech Koza [Koza]",
        "opis_pozycji": "Dublet mikrofilmowy klatki poprzedniej (fol. 251r): te same zapisy wyroku Jardzyka z Tokarczykiem, dylacji Biegaja i Trojczaka oraz wizji szkody w owsie przeciw Wojciechowi Kozie.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "Dublet mikrofilmowy klatki poprzedniej (fol. 251r).\n"
            "Powtórne zdjęcie karty 251r z wyrokiem Antoniego Jardzyka z Kazimierzem Tokarczykiem, dylacją Mikołaja Biegaja i Tomasza Trojczaka oraz wizją szkody w owsie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 513,
        "plik": "35_40_0_1_26_513_2064248.jpg",
        "pagina": "fol. 251v (251v)",
        "rok": 1727,
        "kategoria": "Wizja / Obdukcja / Inkwizycja",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Szymon Grymek [Grymek?]; Stanisław Relianek [Relianek]; Adam Składka [Składka?]; Kazimierz Słomkowski [Słomkowski]; Piotr Wolak [Wolak]; Mikołaj Biegaj [Biegaj]; Szymon Wiatrek [Wiatr]; Szymon Tokarczyk [Tokarczyk]; Matyjasz Tokarczyk [Tokarczyk]; Maryanna Tokarczykówna [Tokarczykówna]; Katarzyna Tokarczykówna [Tokarczykówna]; Matyjasz Skanga [Skanga?]",
        "opis_pozycji": "Skarga Stanisława Biegaja o nabranie tatarki i spór o pola z Szymonem Grymkiem (wizja Stanisława Relianka); obdukcje przed św. Michałem 1727 r. Adama Składki i Kazimierza Słomkowskiego po pobiciu kijami przez Piotra Wolaka; inkwizycja Mikołaja Biegaja (zeznania Szymona Wiatrka i Stanisława Relianka o ugodzie Szymona Tokarczyka z synem Matyjaszem i córkami Katarzyną i Maryanną o ćwierć roli Pilachowskiej i ogród Nowakowski oraz spłacie 20 zł przez Matyjasza Skangę).",
        "kwoty_podatki": "20 zł",
        "transkrypcja": (
            "251v\n"
            "Stanisław Biegaj na Gorzkich polach na ćwierci Dziadkowskiej... zaprosił Stanisława Relianka który szkody uznał w tatarce...\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sancti Michaelis 1727 Anno.\n"
            "Obducio vulnerum Adama Składki i Kazimierza Słomkowskiego... pobitych przez Piotra Wolaka...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Mikołaja Biegaja wysłuchana Inkwizycya:\n"
            "1mus Testis Szymon Wiatrek recognovit: żem był na zgodzie u Szymona Tokarczyka... legował synowi Matyjaszowi ćwierć roli Pilachowskiej a córkom Katarzynie y Maryannie w posagu... Matyjasz Skanga dał 20 zł na ogród Nowakowski.\n"
            "2dus Testis Stanisław Relianek similia recognovit."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 514,
        "plik": "35_40_0_1_26_514_2063587.jpg",
        "pagina": "fol. 252r (252)",
        "rok": 1727,
        "kategoria": "Dekret / Dylacja",
        "osoby_i_podmioty": "Mikołaj Biegaj [Biegaj]; Tomasz Trojczak [Trojczak]; Matyjasz Tokarczyk [Tokarczyk]; Maryasz Skanga [Skanga?]; Kazimierz Tokarczyk [Tokarczyk]; Jan Nowaczyk [Nowaczyk]; Stanisław Biegaj [Biegaj]; Paweł Biegaj [Biegaj]; Mikołaj Grzybek [Grzybek?]",
        "opis_pozycji": "Wyrok w sprawie Mikołaja Biegaja i Tomasza Trojczaka przeciw Matyjaszowi Tokarczykowi o ćwierć roli Świętosławskiej (lub Pilachowskiej) z udziałem Maryasza Skangi (nakaz przysięgi); dylacja Kazimierza Tokarczyka z Janem Nowaczykiem o zasiew żyta; wyrok w sprawie Stanisława Biegaja i syna Pawła przeciw braciom Mikołajowi Grzybkowi i jego młodszemu bratu o zabranie czterech snopów tatarki dla wołów (2 grzywny i przeprosiny, młodszy brat na więzienie).",
        "kwoty_podatki": "20 zł; 2 grzywny",
        "transkrypcja": (
            "252\n"
            "Sub Eodem Actu 252.\n"
            "W sprawie między Uczciwymi Mikołajem Biegajem i Tomaszem Trojczakiem Aktorami a Pozwanym Matyjaszem Tokarczykiem o ćwierć roli... gdzie Maryasz brat ich... o złotych 20... ma przysiąc...\n"
            "Sub Eodem Actu.\n"
            "W sprawie Kazimierza Tokarczyka przeciw Janowi Nowaczykowi i małżonce daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Stanisławem Biegajem i synem Pawłem Aktorami a Pozwanymi Mikołajem [Grzybkiem?] i bratem jego o tatarki cztery snopy dla wołów wzięte... grzywien dwie i przeprosić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 515,
        "plik": "35_40_0_1_26_515_2064257.jpg",
        "pagina": "fol. 252v (252v)",
        "rok": 1727,
        "kategoria": "Dekret / Kontumacja / Taksacja",
        "osoby_i_podmioty": "Stanisław Brześ [Brześ?]; Wojciech Koza [Koza]; Adam Składka [Składka?]; Kazimierz Słomkowski [Słomkowski]; Piotr Wolak [Wolak]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Paweł Rymarczyk [Rymarczyk]; Stanisław Kielianek [Relianek]",
        "opis_pozycji": "Zakończenie dekretu o tatarkę (6 grzywien i tydzień więzienia); kara za niestawiennictwo (contumacia) Wojciecha Kozy w sprawie młynarza Stanisława Brzesia; wyrok w przeddzień św. Michała 1727 r. w sprawie Adama Składki i Kazimierza Słomkowskiego przeciw Piotrowi Wolakowi o pobicie (4 grzywny Składce, 2 Słomkowskiemu, 2 sądowi, tydzień więzienia i opłacenie cyrulika); taksacja orzecha/ćwierci Pilachowskiej przez ławników Wojciecha Tokarza i Jakuba Zyska oraz Pawła Rymarczyka i Stanisława Relianka na 40 zł (w 2 ratach po 20 zł).",
        "kwoty_podatki": "6 grzywien; 2 grzywny; 4 + 2 + 2 grzywny; 40 zł (2 raty po 20 zł)",
        "transkrypcja": (
            "252v\n"
            "grzywien sześć y więzienia tydzień siedzieć...\n"
            "Sub Eodem Actu.\n"
            "Pozwany na instancyą Stanisława [Brzesia?] Młynarza Wojciech Koza contumax: 2 grzywny.\n"
            "Actum Coram Officio Composito Die Sabbathi ante Festum Sancti Michaelis 1727 Anno.\n"
            "W sprawie między Adamem Składką y Kazimierzem Słomkowskim a Piotrem Wolakiem o pobicie... grzywien 4 Składce, Słomkowskiemu 2, sądowi 2, tydzień więzienia i cyrulikowi zapłacić.\n"
            "Actum in Crastino post Festum Sancti Michaelis 1727 Anno.\n"
            "Według dekretu... oszacowali ławnicy Wojciech Tokarz, Jakub Zysk, Paweł Rymarczyk, Stanisław Kielianek na zł 40 w dwóch ratach po zł 20 (pierwsza na św. Mikołaj 1727, druga na św. Michała 1728)."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 516,
        "plik": "35_40_0_1_26_516_2064340.jpg",
        "pagina": "fol. 253r (253)",
        "rok": 1727,
        "kategoria": "Kwitacja / Obdukcja / Dylacja",
        "osoby_i_podmioty": "Maryasz Tokarczyk [Tokarczyk]; Mikołaj Biegaj [Biegaj]; Wojciech Potyrny [Potyrny]; Kazimierz Tokarczyk [Tokarczyk]; Jan Potyrny [Potyrny]; Wojciech Jardzyk [Jardzyk]; Jan Jardzyk [Jardzyk]; Kazimierz Jardzyk [Jardzyk]; Wawrzyniec Lisowski [Lisowski]; Grzegorz Pilaszkiewicz [Pilaszkiewicz]; Kazimierz Chmielik [Chmielik]",
        "opis_pozycji": "Ugoda i kwitacja z własnoręcznym podpisem i krzyżykiem Maryasza Tokarczyka dla Mikołaja Biegaja z 20 zł za ćwierć roli; obdukcja po św. Michale 1727 r. Wojciecha Potyrnego, jego zięcia Kazimierza Tokarczyka i syna Jana Potyrnego przeciw braciom Wojciechowi, Janowi i Kazimierzowi Jardzykom o ciężkie pobicie i podrapanie; obdukcja Wawrzyńca Lisowskiego (dwie rany w głowie); dylacje Grzegorza Pilaszkiewicza z Kazimierzem Chmielikiem oraz w sprawach rodzinnych.",
        "kwoty_podatki": "20 zł",
        "transkrypcja": (
            "253\n"
            "Uczciwy Maryasz Skanga [Tokarczyk] Uczciwemu Mikołajowi Biegajowi złotych 20... Maryasz Tokarczyk + [autograf].\n"
            "Sub Eodem Actu.\n"
            "Obducio razów Uczciwego Wojciecha Potyrnego, Kazimierza Tokarczyka zięcia jego y Jana syna jego... przeciw Uczciwym Wojciechowi Jardzykowi y braciom jego Janowi y Kazimierzowi...\n"
            "Sub Eodem Actu.\n"
            "Obducio Uczciwego Wawrzyńca Lisowskiego który dwie ran w głowie pokazał.\n"
            "Actum Feria 4ta post Festum S. Michaelis Archangeli 1727.\n"
            "W sprawie między Grzegorzem Pilaszkiewiczem a Kazimierzem Chmielikiem o zadanie złodziejstwa daje się dylacya..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 517,
        "plik": "35_40_0_1_26_517_2063545.jpg",
        "pagina": "fol. 253v (253v)",
        "rok": 1727,
        "kategoria": "Dylacja / Obdukcja / Dekret",
        "osoby_i_podmioty": "Wojciech Potyrny [Potyrny]; Jan Potyrny [Potyrny]; Jan Jardzyk [Jardzyk]; Kazimierz Kępa [Kępa]; Wawrzyniec Lisowski [Lisowski]; Jakub Kucharz [Kucharz]; Jan Kowalik [Kowalik]; Stanisław Brześ [Brześ?]; Wojciech Koza [Koza]",
        "opis_pozycji": "Dylacja Wojciecha Potyrnego i syna Jana przeciw Janowi Jardzykowi i Kazimierzowi Kępie; obdukcja Wawrzyńca Lisowskiego; obdukcja Jakuba Kucharza po św. Michale 1727 przeciw Janowi Kowalikowi o uderzenie siekierą w głowę; wyrok przed św. Franciszkiem Wyznawcą 1727 r. w sprawie młynarza Stanisława Brzesia przeciw Wojciechowi Kozie o szkodę w owsie i pobicie chłopca przez żonę pozwanego (zwrot 2 kóp owsa, 15 gr za groch i marchew, więzienie dla żony i 6 grzywien wadium).",
        "kwoty_podatki": "15 gr; 6 grzywien (wadium)",
        "transkrypcja": (
            "253v\n"
            "Między Wojciechem Potyrnym z synem Janem a pozwanymi Janem Jardzykiem y Kazimierzem Kępą daje się dylacya...\n"
            "Obducio vulnerum Wawrzyńca Lisowskiego...\n"
            "Actum Feria 5ta post Festum S. Michaelis proxima 1727.\n"
            "Obducio vulnerum Jakuba Kucharza który pokazał ranę na prawej stronie głowy na rogu nadkiem przeciętą... daje winę Janowi Kowalikowi.\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sancti Francisci Confessoris 1727.\n"
            "W sprawie między Stanisławem [Brzesiem?] Aktorem a Wojciechem Kozą o szkodę w owsie... aby pozwany oddał owsa kóp dwie, Aktor zaś pozwanemu gr 15 za groch i marchew, a żona pozwanego za pobicie chłopca ma na więzieniu siedzieć..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 518,
        "plik": "35_40_0_1_26_518_2063517.jpg",
        "pagina": "fol. 254r (254)",
        "rok": 1727,
        "kategoria": "Dekret / Dylacja / Inkwizycja / Elekcja",
        "osoby_i_podmioty": "Wojciech Jagiełkowicz [Jagiełkowicz?]; Kazimierz Bartoszek [Bartoszek]; Wawrzyniec Lisowski [Lisowski]; Antoni Mrozowski [Mrozowski]; Wojciech Frankiewicz [Frankiewicz]; Kasper Frankiewicz [Frankiewicz]; Andrzej Jankowicz [Jankowicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Adam Wilczyński [Wilczyński]",
        "opis_pozycji": "Wyrok w sprawie Wojciecha Jagiełkowicza i jego żony przeciw Kazimierzowi Bartoszkowi o 15 zł / 11 zł od matki (rozliczenie półkorca żyta, 3 zł od wołów i przysięga za tydzień); dylacja Wawrzyńca Lisowskiego przeciw Antoniemu Mrozowskiemu i Wojciechowi Frankiewiczowi o pobicie; inkwizycja z dnia św. Franciszka 1727 r. (zeznanie Andrzeja Jankowicza o bójce Lisowskiego z Mrozowskim i Wojciechem synem wójta Kaspra Frankiewicza); przekazanie rezydencji przez Adama Wilczyńskiego Wawrzyńcowi Pilaszkowiczowi (w niedzielę).",
        "kwoty_podatki": "15 zł; 11 zł; 3 zł",
        "transkrypcja": (
            "254\n"
            "Sub Eodem Actu 254.\n"
            "W sprawie między Wojciechem [Jagiełkowiczem?] i Małżonką jego a Kazimierzem Bartoszkiem o zł 15 / 11 wziętych od matki... nakazuje przysięgę za tydzień...\n"
            "Sub Eodem Actu.\n"
            "W sprawie Wawrzyńca Lisowskiego z Antonim Mrozowskim i synem Wojciechem o pobicie daje się dylacya...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Ipso Festo Sancti Francisci Confessoris 1727 Anno.\n"
            "1mus Testis na instancyą Antoniego Mrozowskiego i Wojciecha syna Kaspra Frankiewicza Wójta: Andrzej Jankowicz recognovit...\n"
            "Odebrał Sławetny Wawrzyniec Pilaszkowicz Rezydencyą od Sławetnego Adama Wilczyńskiego w Niedzielę."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 519,
        "plik": "35_40_0_1_26_519_2064324.jpg",
        "pagina": "fol. 254v (254v)",
        "rok": 1727,
        "kategoria": "Dekret / Dylacja / Kontumacja / Inkwizycja",
        "osoby_i_podmioty": "Wawrzyniec Lisowski [Lisowski]; Antoni Mrozowski [Mrozowski]; Wojciech Frankiewicz [Frankiewicz]; Marcin Wardęga [Wardęga]; Maryanna Kępina [Kępina]; Jan Jardzyk [Jardzyk]; Kazimierz Zysk [Zysk]; Wojciechowa Wardężyna [Wardężyna]; Marcin Zdyb [Zdyb]",
        "opis_pozycji": "Wyrok w sprawie Wawrzyńca Lisowskiego przeciw Antoniemu Mrozowskiemu i Wojciechowi Frankiewiczowi o pobicie (3 zł za cierpliwość, ugodzenie cyrulika i 4 dni więzienia dla Mrozowskiego); dylacja Marcina Wardęgi przeciw Maryannie Kępinie o pobicie chłopca; kary kontumacji dla Jana Jardzyka i Kazimierza Zyska (3 grzywny); inkwizycja Marcina Wardęgi po św. Franciszku 1727 (zeznanie Wojciechowej Wardężyny o słowach chłopca Marcina Zdyba).",
        "kwoty_podatki": "3 zł (na cierpliwość); 3 grzywny",
        "transkrypcja": (
            "254v\n"
            "Sub Eodem Actu 254v.\n"
            "W sprawie między Wawrzyńcem Lisowskim a Antonim Mrozowskim i Wojciechem Frankiewiczem... mają dać pozwani półtrzecia zł za cierpliwość, cyrulika godzić, a Mrozowski na więzienie na 4 dni...\n"
            "Actum Coram Officio Composito Feria 5ta post Festum S. Francisci Confessoris proxima Anno 1727.\n"
            "Między Marcinem Wardęgą a Maryanną Kępiną o pobicie chłopca daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "Jan Jardzyk i Kazimierz Zysk nie stanęli: contumaces, poena trium marcarum...\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Marcina Wardęgi: Wojciechowa Wardężyna recognovit o chłopcu Marcinowym Zdybie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 520,
        "plik": "35_40_0_1_26_520_2064234.jpg",
        "pagina": "fol. 255r (255)",
        "rok": 1727,
        "kategoria": "Dekret / Inkwizycja / Obdukcja",
        "osoby_i_podmioty": "Kazimierz Tokarczyk [Tokarczyk]; Matyjasz Zagoyski [Zagoyski]; Katarzyna Wiatrkówka [Wiatrkówka]; Marcin Wardęga [Wardęga]; Izaak Eliaszowicz [Izaak Eliaszowicz]; Kasper Frankiewicz [Frankiewicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Jakub Zysk [Zysk]; Andrzej Pełka [Pełka]; Józef Wilczyński [Wilczyński]; Jędrzej Miły [Miły]",
        "opis_pozycji": "Wyrok w sprawie przed św. Franciszkiem 1727 r. (Kazimierz Tokarczyk i Matyjasz Zagoyski z przywilejem wolnym do roboty); zeznanie Katarzyny Wiatrkówki o zajściu z chłopcem przez Marcina Wardęgę; świadectwo żyda Izaaka Eliaszowicza; urzędowe poświadczenie ran (w obecności wójta Kaspra Frankiewicza, Wawrzyńca Pilaszkowicza prezydenta, ławnika Jakuba Zyska oraz młynarzy Andrzeja Pełki i Józefa Wilczyńskiego) oraz obdukcja Jędrzeja Miłego po ciężkim pobiciu.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "255\n"
            "Actum Coram Officio Composito post Festum S. Francisci 1727 Anno.\n"
            "Kazimierz [Tokarczyk?] jako niewinien nic Matyjaszowi Zagoyskiemu...\n"
            "Sub Eodem Actu.\n"
            "Katarzyna Wiatrkówka... Marcin Wardęga wywrócił chłopca...\n"
            "Sub Eodem Actu.\n"
            "Niewierny Izaak Eliaszowicz zeznał o Wardędze...\n"
            "Actum die 22 8bris przy prezencyi Kaspra Frankiewicza Wójta, Wawrzyńca Pilaszkowicza Prezydenta, Jakuba Zyska Ławnika... Andrzeja Pełki młynarza i Józefa Wilczyńskiego młynarza...\n"
            "Obducio vulnerum Jędrzeja Miłego który pokazał rany na głowie, nad uchem, na ręce, na nodze..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 521,
        "plik": "35_40_0_1_26_521_2063653.jpg",
        "pagina": "fol. 255v (255v)",
        "rok": 1727,
        "kategoria": "Obdukcja / Kontumacja / Świadectwo / Dekret",
        "osoby_i_podmioty": "Jędrzej Miły [Miły]; Godowski [Godowski]; Marcinowa Kępina [Kępina]; Marcin Wardęga [Wardęga]; Stanisław Relianek [Relianek]; Stanisław Biegaj [Biegaj]; Łukasz Wójcik [Wójcik]; Wojciech Koza [Koza]",
        "opis_pozycji": "Zakończenie obdukcji Jędrzeja Miłego (oskarżenie dzierżawcy gorayskiego pana Godowskiego o pobicie w sprawie miary skarbowej od arendy); kara kontumacji dla Marcinowej Kępiny (więzienie i koszty na rzecz Marcina Wardęgi); poświadczenie po św. Jadwidze 1727 r. przez Stanisława Relianka, Stanisława Biegaja, Łukasza Wójcika i Wojciecha Kozę o wyzwiskach rzuconych przez Marcinową Kępinę na Marcina Wardęgę; początek dekretu między Marcinem Wardęgą a Marcinową Kępiną.",
        "kwoty_podatki": "—",
        "transkrypcja": (
            "255v\n"
            "Suknia Jędrzeja Miłego zbroczona... Pan Godowski Dzierżawca Gorayski wziąwszy miarę skarbową od arendy rozgniewawszy się zbił.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi 1727 Anno.\n"
            "Marcinowa Kępina contumax: na więzienie i koszta Marcinowi Wardędze oddać.\n"
            "Actum Feria 5ta post Sanctae Hedwigis 1727:\n"
            "My widząc i słysząc zeznajemy co mówiła Marcinowi Wardędze Marcinowa Kępina: Stanisław Relianek, Stanisław Biegaj, Łukasz Wójcik, Wojciech Koza.\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Marcinem Wardęgą a Marcinową Kępiną o zadanie słów nieuczciwych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 522,
        "plik": "35_40_0_1_26_522_2063667.jpg",
        "pagina": "fol. 256r (256)",
        "rok": 1727,
        "kategoria": "Dekret / Relacja / Komplanacja",
        "osoby_i_podmioty": "Marcinowa Kępina [Kępina]; Marcin Wardęga [Wardęga]; Marcin Cwieka [Cwoka]; Łukasz Gorzyca [Gorzyca]; Wawrzyniec Pilaszkiewicz [Pilaszkiewicz]; Adam Składka [Składka?]; Kazimierz Słomkowski [Słomkowski]; Piotr Wolak [Wolak]",
        "opis_pozycji": "Zakończenie wyroku Kępiny z Wardęgą (przeprosiny i wadium 10 grzywien); relacja po św. Jadwidze 1727 r. z pobicia Marcina Cwieki, Łukasza Gorzycy i pisarza miejskiego Wawrzyńca Pilaszkiewicza przez kucharzy wracających z Józefowa przy dostarczaniu podwody do Stróży (zeznanie z 22 X 1727?); początek komplanacji nazajutrz po św. Janie Kantym 1727 między Adamem Składką i Kazimierzem Słomkowskim a Piotrem Wolakiem.",
        "kwoty_podatki": "10 grzywien (wadium)",
        "transkrypcja": (
            "256\n"
            "aby publicznie przeprosiła przy Urzędzie... grzywien No 10 y więzienia tydzień siedzieć.\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sanctae Hedwigis 1727 Anno.\n"
            "Będąc pilna potrzeba podwody z kucharzami... przyjachał Marcin Cwieka ze swą podwodą... pobito Marcina Cwiekę, Łukasza Gorzycę i Wawrzyńca Pilaszkiewicza Pisarza Miejskiego...\n"
            "Actum Coram Officio Composito in Crastino Festi Beati Joannis Cantii 1727 Anno.\n"
            "Komplanacya między Adamem Składką i Kazimierzem Słomkowskim z jednej a Piotrem Wolakiem z drugiej strony..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 523,
        "plik": "35_40_0_1_26_523_2064169.jpg",
        "pagina": "fol. 256v (256v)",
        "rok": 1727,
        "kategoria": "Komplanacja / Protestacja / Dylacja / Dekret",
        "osoby_i_podmioty": "Adam Składka [Składka?]; Kazimierz Słomkowski [Słomkowski]; Piotr Wolak [Wolak]; Andrzej Pełka [Pełka]; Bartosz Kładkowski [Kładkowski]; Wojciech Jardzyk [Jardzyk]; Jurek Rudzonek [Rudzonek]; Marcinowa Piątkowa [Piątkowa]; Maryasz Struga [Struga?]; Jan Czołgosz [Czołgosz?]; Sebastyjan Bartosik [Bartosik?]; Kazimierz Czołgosz [Czołgosz?]",
        "opis_pozycji": "Zakończenie komplanacji Składki i Słomkowskiego z Wolakiem przy wójcie Andrzeju Pełce i Bartoszu Kładkowskim (10 grzywien wadium); protestacja po św. Łukaszu 1727 r. Wojciecha Jardzyka przeciw żydowi Jurkowi Rudzonkowi o obelgi i kradzież kaczek, szubki i koszuli żony; dylacja w dzień św. Jana Kantego 1727 r. między Marcinową Piątkową a Maryaszem Strugą; początek wyroku Jana Czołgosza przeciw Sebastyjanowi Bartosikowi o zoranie pola po bracie Kazimierzu.",
        "kwoty_podatki": "10 grzywien (wadium)",
        "transkrypcja": (
            "256v\n"
            "grzywien No 10... przy Urzędowych Panach Andrzeju Pełce Wójcie, Bartoszu Kładkowskim.\n"
            "Actum Feria 2da post Festum S. Lucae 1727.\n"
            "Wojciech Jardzyk protestował naprzeciw Niewiernemu Jurkowi Rudzonkowi... o obelgi i kradzież...\n"
            "Actum Feria 6ta ipso Festo Beati Joannis Cantii 1727 Anno.\n"
            "W sprawie Marcinowej Piątkowej przeciw Maryaszowi Strudze daje się dylacya...\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Janem [Czołgoszem?] Aktorem a Pozwanym Sebastyjanem [Bartosikiem?] o pole które wyzwolił od brata rodzonego Kazimierza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 524,
        "plik": "35_40_0_1_26_524_2063563.jpg",
        "pagina": "fol. 257r (257)",
        "rok": 1727,
        "kategoria": "Dekret / Dylacja / Inkwizycja",
        "osoby_i_podmioty": "Jan Czołgosz [Czołgosz?]; Sebastyjan Bartosik [Bartosik?]; Wojciech Jardzyk [Jardzyk]; Jan Rodzerek [Rodzerek?]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Bartosz Zdyb [Zdyb]; Janicki [Janicki]; Lednicki [Lednicki?]; Rotmistrz [Rotmistrz]",
        "opis_pozycji": "Zakończenie dekretu Czołgosza z Bartosikiem (2 zł i grzywna); dylacja Wojciecha Jardzyka z Janem Rodzerkiem o poświadczenie protestacji; inkwizycja przed Szymonem i Judą 1727 r. na instancję prezydenta Wawrzyńca Pilaszkowicza w sprawie napaści wojskowych i pobicia na cmentarzu i na drodze (zeznanie Bartosza Zdyba o panu Janickim, księdzu Lednickim, rotmistrzu, podwodzie i zrzuceniu z wozu burmistrza Pilaszkowicza i pisarza).",
        "kwoty_podatki": "2 zł; 1 grzywna",
        "transkrypcja": (
            "257\n"
            "aby oddał Aktorowi zł 2 i sądowi grzywnę...\n"
            "Sub Eodem Actu.\n"
            "W sprawie Wojciecha Jardzyka z Janem [Rodzerkiem?] daje się dylacya...\n"
            "Actum Coram Officio Composito Feria 2da ante Festum SS. Apostolorum Simonis et Judae 1727 Anno.\n"
            "Na instancyą Pana Wawrzyńca Pilaszkowicza na ten czas Prezydenta zeznana iest Inkwizycya:\n"
            "1mus Testis Bartosz Zdyb Przedmieszczanin recognovit: przyszedłszy przed Pana Rotmistrza... Pan Pilaszkowicz i Pan Pisarz brali konie... chłopiec pod wóz upadł i na ziemi pobit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 525,
        "plik": "35_40_0_1_26_525_2064328.jpg",
        "pagina": "fol. 257v (257v)",
        "rok": 1727,
        "kategoria": "Dekret",
        "osoby_i_podmioty": "Maryanka Szymonowa [Szymonowa?]; Wojciech Grządka [Grządka]; Ozyjasz Moszkowicz [Ozyjasz Moszkowicz]; Tomasz Tyrawski [Tyrawski]",
        "opis_pozycji": "Dokończenie zeznań o pobiciu przy wozie; wyrok w sprawie z Wielkiego Czwartku 1727 r. żydówki Maryanki Szymonowej wdowy przeciw Wojciechowi Grządce o rozdarcie sukmany i wybicie okien w noc procesji (nakaz przysięgi powódki, zwrot sukmany i przeprosiny); wyrok w wigilię Wszystkich Świętych 1727 r. w sprawie Ozyjasza Moszkowicza z żoną przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza w nocy w święta wielkanocne i straty w 3 korcach słodu, 6 korcach gorzałczanego żyta, 2 korcach jęczmienia i 1 korcu owsa (taksa zbóż 166 zł, nakaz zapłaty i przysięgi).",
        "kwoty_podatki": "166 zł (taksa zbóż i gorzałki)",
        "transkrypcja": (
            "257v\n"
            "zbił i uciekł, jako świadek na to przysiągł.\n"
            "Działo się w Dzień Czwartkowy przed Świętem Wszystkich Świętych 1727 Roku.\n"
            "W sprawie między Niewierną Maryanką Szymonową wdową a Wojciechem Grządką o rozdarcie sukmany i wybicie okien w Dzień Wielkoczwartkowy... ma przysiąc i sukmanę oddać.\n"
            "Actum Coram Officio Composito Feria 6ta in Vigilia Omnium Sanctorum Proxima 1727 Anno.\n"
            "W sprawie między Ozyjaszem Moszkowiczem y Małżonką jego Aktorami a Tomaszem Tyrawskim o wywiezienie żyda winiarza w nocy w święta wielkanocne... "
            "pszenicy korcy 3, słodu korcy 6, jęczmienia korcy 2, owsa korzec 1 — według targu czyni złotych No 166 i za spust gorzałki. Sąd nakazuje zapłacić..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(nowe_skany) == 25, f"Oczekiwano 25 nowych skanów, jest {len(nowe_skany)}"
main_data.extend(nowe_skany)
assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 526)), "Błąd ciągłości numeracji skanów 1..525"

with open("main_data_j26_part21.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j26_part21.json: łącznie {len(main_data)} skanów (dodano {len(nowe_skany)} nowych).")
