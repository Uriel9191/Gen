#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 29 (skany 26-50 z 318, fol. 11r-23r, lata 1712-1717).
Łączy rekordy Partii 1 (#1-#25) z Partią 2 (#26-#50) i zapisuje 50 rekordów do main_data_j29_part2.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part1.json", "r", encoding="utf-8") as f:
    part1_records = json.load(f)

assert len(part1_records) == 25, f"Oczekiwano 25 rekordow z Partii 1, jest {len(part1_records)}"

part2_records = [
    {
        "nr_skanu": "26",
        "pagina": "fol. 11r",
        "data_rok": "1715 / 1712",
        "osoby_i_podmioty": (
            "Jan Kempa (uczciwy, mąż Anny Sędzikówny?); "
            "Anna Sędzikówna (małżonka Jana Kempy); "
            "Józef Macała (uczciwy, sprzedający); "
            "Elżbieta Balcerówna (małżonka Józefa Macały); "
            "Szyszka (sąsiad); "
            "Pinkus Dawidowic (niewierny, starszy bractwa żydowskiego); "
            "Lejzor Markowic (niewierny, starszy bractwa żydowskiego); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Franciszek Brodowicz (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Agnieszka (uczciwa, wdowa); "
            "Stanisław Grymuza (uczciwy, opiekun)"
        ),
        "kategoria": "Sprzedaż gruntów i chałup",
        "opis_sprawy": "Dokończenie sprzedaży roli Piaskowej z fol. 10v (zapis dla Jana Kempy i Anny); następnie akt z 1712 r. (po św. Walentym): Józef Macała i Elżbieta Balcerówna sprzedają ogród Gawrzyłowska na Przedmieściu Podlesiu (między ogrodem Szyszki a mogiłką żydowską) starszym Bractwa Żydowskiego Pinkusowi Dawidowicowi i Lejzorowi Markowicowi; na dole akt z 1715 r.: Agnieszka wdowa przy obecności Stanisława Grymuzy sprzedaje chałupę w Targowisku nad skałą (dokończenie na fol. 11v).",
        "kwoty_i_podatki": "44 zł (cena chałupy na Targowisku, podana na fol. 11v)",
        "transkrypcja": (
            "Tudzież i potrzebę Uczciwemu Janowi Kempie y Annie Sędzikównie\n"
            "Małżonkom y ich Sukcessorom za Summę Złto: Polskich [...] Dwadzieścia\n"
            "nic sobie prawa ani własności nie zostawując ale pomienionym Kupcom swo-\n"
            "ich Sukcessorom wlewa dopuszczając im ex nunc realnej w tej danej Intromissyi y spo-\n"
            "kojnej possessyi wymienionej. Co się zapisało.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria\n"
            "4ta post Festum S. Valentini Episcopi et Mar-\n"
            "tyris proxima 1712 Anno.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Uczciwy Józef Macała y Elżbieta Balcerówna małżonkowie zdrowi będąc\n"
            "na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale\n"
            "iawnie iasnie dobrowolnie jednostajnemi głosy wyznali iż oni będąc\n"
            "ubogiemi y długami przyciśnieni Ogródek swój własny nikomu nie zawiedzio-\n"
            "ny leżący na wole przy mogiłkach żydowskich antiquitus nazwany Gawrzyłowska\n"
            "od rzeki drogi publicznej z jednej strony Ogrodu y miedzy Szyszkowskiej\n"
            "ciągnącej się od chałupy y mogiłek żydowskich a kończącej się do ulic idącej\n"
            "na Przedmieście Podlesie jako zdawna iest w sobie wymierzony Oni przedali da-\n"
            "li darowali y wiecznemi czasy resignowali za Summę złotych [...] Polskich\n"
            "dziećmi starszej braci Bractwa Żydowskiego Pinkusowi Dawidowicowi\n"
            "Lejzorowi Markowicowi nic sobie prawa ani własności nie zostawując ale na\n"
            "pomienionych Starszych Bractwa Żydowskiego zlewają dopuszczając im ex nunc\n"
            "realnej Intromissyi na którą Intromissyą deputowani byli z Urzędu Wójtowskiego\n"
            "Sławetni P. Jan Barankowicz Podwójci Kraśnicki Franciszek Brodowicz\n"
            "Ławnik Kraśnicki Kacper Frankiewicz Pisarz którzy spełniwszy napomieniony\n"
            "Grunt według prawa maydeburskiego przez sługę miejskiego pokłon oddać\n"
            "kazali i do Akt zapisano.\n"
            "Actum Feria 4ta post Dnicam Invocavit proxima Anno 1715to.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Uczci-\n"
            "wa Agnieszka Wdowa zdrowa będąc na ciele y umyśle nie przymuszona\n"
            "ani żadnym błędem uwiedziona z przytomnością Uczciwego Stanisława Gry-\n"
            "muzy Sąsiada swoiego iawnie iasnie dobrowolnie zeznali jednostayne-\n"
            "mi głosy wyznali iż oni chałupkę swoię własną pomienionej wdowie [...]\n"
            "nie z ksiąg kościoła budować leżąca nad Skałą ku Targowisku wedle miedze\n"
            "Łąki Dniawskiego Żyda Lejby z drugiej strony drogi poprzecznej do klasztoru\n"
            "idącej przy tej chałupie iest padek do niej należący oni przedali dali da-\n"
            "rowali Uczciwemu Stanisławowi Kędzierskiemu Przedmieszczaninowi Kraśnickiemu\n"
            "y Zofiej Kędzierskiej"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "27",
        "pagina": "fol. 11v",
        "data_rok": "1715 / 1716",
        "osoby_i_podmioty": (
            "Stanisław Kędzierski (uczciwy, nabywca); "
            "Zofia Kędzierska (żona Stanisława); "
            "Kazimierz Barankowicz (sławetny, podwójci); "
            "Franciszek Brodowicz (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Katarzyna Bogutowa (uczciwa, wdowa po Grzegorzu Bogucie); "
            "Grzegorz Boguta (nieboszczyk); "
            "Jan Boguta (syn Grzegorza i Katarzyny); "
            "Jędrzej Boguta (uczciwy, nabywca); "
            "Jadwiga Bogutowa (żona Jędrzeja); "
            "Tomasz Kempa (sąsiad); "
            "Gawrzyłowski (sąsiad)"
        ),
        "kategoria": "Sprzedaż chałupy i gruntu / Cenniki targowe zbóż",
        "opis_sprawy": "Dokończenie sprzedaży chałupy na Targowisku (nabywcy Stanisław i Zofia Kędzierscy, 44 zł, obecni Kazimierz Barankowicz, Franciszek Brodowicz, Kacper Frankiewicz); akt z 1715 r. (czwartek po Oculi): Katarzyna wdowa po Grzegorzu Bogucie z synem Janem Bogutą sprzedaje chałupę z ogrodem na Podlesiu (między ogrodem Tomasza Kempy a ogrodem Gawrzyłowskiego) Jędrzejowi i Jadwidze Bogutom za 20 zł; na dole dwa taksowe cenniki zbóż na targu w niedzielę Laetare Śródpostną z 1715 r. i 1716 r.",
        "kwoty_i_podatki": "44 zł (chałupa Kędzierskich); 20 zł (chałupa Bogutów); ceny zbóż 1715: pszenica 20 zł, żyto 18 zł, jęczmień 14 zł, tatarka 12 zł, groch 20 zł 15 gr, owies 7 zł, jare 16 zł 15 gr; ceny zbóż 1716: pszenica 13 zł, żyto 10 zł, jęczmień 7 zł, tatarka 6 zł, owies 4 zł",
        "transkrypcja": (
            "Małżonkom y ich Sukcessorom za Summę złto: Polskich 44 w każdy\n"
            "Złoty rachując po gr 30 monety y liczby w Koronie idącej nic sobie pra-\n"
            "wa ani własności do pomienionej chałupki nie zostawując ale na po-\n"
            "mienionych Stanisława Kędzierskiego y Zofiej Małżonków y ich Sukcessorów wle-\n"
            "wają dopuszczając im ex nunc realnej w tej danej Intromissyi upomienio-\n"
            "nej chałupki na którą Intromissyą Condescendowali z Urzędu Wójt. Sławetni\n"
            "Kazimierz Barankowicz Franciszek Brodowicz Ł. S. Kacper Frankiewicz\n"
            "Pisarz Wójt. sługi do pomienionej chałupki według Prawa May-\n"
            "deburskiego przez sługę miejskiego pomienionym Kupcom Małżonkom\n"
            "y ich Sukcessorom oddali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Feria Quinta post Dominicam Oculi Quadrage-\n"
            "simalem proxima Anno 1715.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Ucz-\n"
            "ciwa Katarzyna Wdowa niegdy Uczciwego Grzegorza Boguty pozostała Małżon-\n"
            "ka z przytomnością Jana Boguty Syna swego pełnoletniego y innych\n"
            "spłodzonych z Grzegorzem Bogutą iawnie iasnie dobrowolnie zdrowi będąc na\n"
            "ciele nie przymuszeni ani żadnym błędem uwiedzeni zeznali y jednostajnemi\n"
            "głosy wyznali iż oni chałupę z Ogrodem swoię własną nikomu nie zawiedzioną\n"
            "będąc ubóstwem i nędzą przyciśnieni nie mogąc się tym żywić przedali za Summę\n"
            "Złotych Polskich 20. w każdy Złoty rachując po gr 30 Uczciwemu Jędrzejowi Bogu-\n"
            "cie y Jadwidze de gente Kędzierskiej Małżonkom y ich Sukcessorom nic sobie pra-\n"
            "wa ani własności nie zostawując ale napomienionych Jędrzeja y Jadwigę Bogu-\n"
            "tów Małżonków wlewają dopuszczając im ex nunc realnej w tej danej In-\n"
            "tromissyi pomienionej chałupy z Ogrodem ta chałupka leży na przedmieściu Podle-\n"
            "siu między miedzami z jednej Ogroda Gawrzyłowskiego z drugiej strony Ogroda\n"
            "Tomasza Kempy nazwanej Cichliński y Skarżyńskiego rozciągając się od ulicy o-\n"
            "grodu Sandomierskiego skłaniając do drugiej ulicy idącej na Podlesie między\n"
            "Ogrodami Zarzeczej co iest do Akt niniejszych zapisano.\n"
            "Actum in Dnicam Laetare Quadragesimalem proxima 1715.\n"
            "Targ zboża różnego rodzaju w Niedzielę Śródpostną Pszenicy Ozimiej pięknej\n"
            "Korzec miary Lubelskiej po złto: 20. Rzadziej zawozi po złto: 18 Żyto Ozimie złto: 18.\n"
            "Żyto Jare złto: [...] Jęczmień złto: 14. Tatarka złto: 12. Groch piękny po\n"
            "złto: 20. gr 15. Owies piękny po złto: 7. Owies gorszy złto: 6. Zboża Ja-\n"
            "re po złto: 16. gr 15.\n"
            "Actum in Dnicam Laetare Quadragesimalem proxima Anno 1716. ratione Targu zboża\n"
            "różnego rodzaju w Niedzielę Śródpostną Pszenica Ozima piękna Korzec miary Lu-\n"
            "belskiej po złto: 13. Pszenica Jara po złto: 11. Żyto Ozimie po złto: 10. Jare także po zł. 10\n"
            "Jęczmień po złto: 7. Tatarka po złto: 6. Grochu nie było na targu, Owies po złto: 4."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "28",
        "pagina": "fol. 12r",
        "data_rok": "1715",
        "osoby_i_podmioty": (
            "Jakub Zysko (uczciwy, sprzedający); "
            "Zofia Twarogówna (żona Jakuba Zyski); "
            "Marianna Rzędzikowska (chora, z domu Piotrowczyków); "
            "Stanisław Rzędzikowski (nieboszczyk); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Jakub Szyszka (wójt); "
            "Kazimierz Bartoszek (nieboszczyk, sąsiad); "
            "Jakub Zysko (nabywca); "
            "Agnieszka Zyskowa (żona Jakuba Zyski); "
            "Stanisław Wiatrak (poszkodowany w żniwach)"
        ),
        "kategoria": "Sprzedaż roli / Rewizja szkód rolnych",
        "opis_sprawy": "Akt z piątku po św. Stanisławie 1715 r.: Jakub Zysko i Zofia z Twarogów oraz chora Marianna z Piotrowczyków Rzędzikowska (wdowa po Stanisławie Rzędzikowskim), w obecności podwójciego Jana Barankowicza i wójta Jakuba Szyszki, sprzedają pół kwatery roli Gębczanowskiej/Szczepanowskiej na Przedmieściu Piaski (wedle miedzy nieboszczyka Kazimierza Bartoszka) Jakubowi i Agnieszce Zyskom małżonkom za 50 zł polskich. Na dole rewizja szkód w życie u Stanisława Wiatraka.",
        "kwoty_i_podatki": "50 zł polskich po 30 gr (cena pół kwatery roli na Piaskach)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta post Festum S.\n"
            "Stanislai Episcopi proxima Anno 1715.\n"
            "Do Sądu y Akt niniejszych U.S.A. oblicznie stanąwszy Uczciwy Jakub\n"
            "Zysko będący natenczas z Przedmieścia Kraśnickiego nazwanego Piasku y Zofia\n"
            "de gente Twarogówna Małżonkowie prosili o pozwolenie Urzędu aby Urząd\n"
            "descendował do Uczciwej Marianny de gente Piotrowczykówny chorej pozostałej\n"
            "córki Nieboszczyka Stanisława Rzędzikowskiego aby przy Urzędzie przyznała dług\n"
            "który powinna z dziedzictwa y innych rzeczy małżonkom. Cuius affectationi oblicznie Urząd\n"
            "Sądu Urzędu niniejszego Kraśnickiego zesłał do pomienionej Marianny Rzędzikowskiej\n"
            "w Domu Sławetnego Pana Jana Barankowicza Podwójciego Kraśnickiego także Pan\n"
            "Jakub Szyszka Wójt przyszedłszy do pomienionej Marianny Rzędzikowskiej i zastawszy\n"
            "ją na ciele chorą y słabą ale na umyśle zdrową będąc nie przymuszona ani żadnym\n"
            "błędem uwiedziona ale iawnie iasnie dobrowolnie sama przez się y z przytomnością\n"
            "córki swoiej Stanisławowej Rzędzikowskiej y synów swoich [...] zeznała y wyrzekliwemi\n"
            "słowy wyznała iż ona pół kwatery roli antiquitus nazwanej\n"
            "Gębczanowska leżąca na przedmieściu nazwanym Piasku ciągnąca się pod\n"
            "Granicę Sulikowską a kończąca się do Granicy Soptowskiej y tak z dawna\n"
            "jako iest w sobie wymierzona leżąca wedle miedzy Nieboszczyka Kazimierza Bar-\n"
            "toszka między z jednej strony a z drugiej pomienionego Kupca onej naturalnym sposobem\n"
            "jako y pomienionemu Jakubowi Zyskowi obojgu w poł zaleczyca po Rodzi-\n"
            "cach ich Ona swoją część przedała dała darowała pomienionemu Jakubo-\n"
            "wi y Agnieszce Zyskom Małżonkom y ich Sukcessorom za Summę Złotych\n"
            "Polskich Pięćdziesiąt w każdy Złoty rachując po gr 30. monety y liczby w ko-\n"
            "ronie idącej gotowych y rzetelnie odliczonych pieniędzy z których po-\n"
            "mienionych pieniędzy Kupców swoich y ich Sukcessorów wiecznemi czasy kwituje\n"
            "nic sobie prawa ani własności y Sukcessorom swoim nie zostawując ale\n"
            "napomienionych Kupców swoich y ich Sukcessorów wlewa dopuszczając\n"
            "im ex nunc realnej w tej danej Intromissyi y spokojnej possessyi\n"
            "wolno będzie pomienionym Kupcom pomienioną pół kwatery roli komu bę-\n"
            "dą rozumieli przedać dać darować y na swój pożytek iaki będą rozumie-\n"
            "li najlepszy obrócić co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante Festum A-\n"
            "scensionis Dni prox. 1715.\n"
            "Na affektacyą Uczciwego Stanisława Wiatraka byli deputowani z Urzędu ni-\n"
            "niejszego na rewizyą szkody przez bydło iego w życie uczynionej w łące i żyta\n"
            "przy mnie y z ławnikami którzy pojechawszy na rolę zeznali iż żyto szkody na\n"
            "poprawnej uczyniono i [...] nie widzieli u Karczmarza Roli najpóźniej.\n"
            "Sub Eodem Actu\n"
            "Również na gruncie leżącej u pieci Dąbrowskiego w Szczęsnej Roli od\n"
            "Stanisława Wiatraka [...] w życie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "29",
        "pagina": "fol. 12v",
        "data_rok": "1715",
        "osoby_i_podmioty": (
            "Szymon Rojkowic (niewierny, Żyd); "
            "Marianna Rojkowicowa (żona Szymona); "
            "Jan Szyszka (burmistrz / deputowany); "
            "Jan Barankowicz (podwójci); "
            "Józef Zieliński (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Stanisław Zwierzchowski (sąsiad); "
            "Tomasz Jaworek (sąsiad); "
            "Solecki (nieboszczyk, burmistrz kraśnicki); "
            "Kazimierz Solecki (syn burmistrza); "
            "Pinkus Dawidowic (niewierny, arendarz kraśnicki); "
            "Jakub Kłopotek (nieboszczyk); "
            "Jędrzej Młynarczyk (pracowity, ze wsi Wyżnica); "
            "Abram Zelowicz (niewierny, Żyd); "
            "Stanisław Rejzner (administrator kraśnicki)"
        ),
        "kategoria": "Taksa nieruchomości / Zastaw / Przysięga żydowska",
        "opis_sprawy": "Trzy akty z 1715 r.: (1) przed niedzielą Oculi na instancję Szymona i Marianny Rojkowiców Żydów taksa podupadłej chałupy po nieboszczyku Soleckim burmistrzu kraśnickim na Górach (szacunek 280 zł vs 60 zł za plac, obecny Kazimierz Solecki); (2) przed św. Małgorzatą na instancję arendarza Pinkusa Dawidowica oddanie chałupy i gruntu po nieboszczyku Jakubie Kłopotku za dług 520 zł; (3) przed św. Szymonem i Judą na instancję pracowitego Jędrzeja Młynarczyka z Wyżnicy niewierny Abram Zelowicz z żoną składają w Bóżnicy Żydowskiej przysięgę według roty saskiej i dekretu administratora Stanisława Rejznera (dokończenie roty na fol. 13r).",
        "kwoty_i_podatki": "280 zł i 60 zł (taksa domu i placu po Soleckim); 520 zł (dług na chałupie J. Kłopotka)",
        "transkrypcja": (
            "Actum Feria 6ta ante Dnicam Oculi Quadragesimalem 1715to.\n"
            "Na Instancyą Niewiernych Szymona y Marianny Rojkowiców\n"
            "Małżonków Żydów Kraśnickich Urząd niniejszy Miejski y Wójtowski\n"
            "deputował Sławetnych Jana Szyszkę Burmistrza, Jana Barankowicza\n"
            "Podwójciego, Józefa Zielińskiego, Kaspra Frankiewicza Pisarza, Uczciwych zaś\n"
            "Józefa Łąkę ławnika na Przedmieściu Górach, Stanisława Zwierzchowskiego, Tomasza Jaworka\n"
            "na Przedmieściu na Górach na oszacowanie chałupki drewnianej z ogrodem\n"
            "Soleckiej pozostałej w Długu po Nieboszczyku pomienionym Soleckim Burmistrzu\n"
            "Kraśnickim w długu złto: 280. Którzy zjechawszy do pomienionej chałupki y ujrze-\n"
            "li ją bardzo zrujnowaną niemal do spodu przyśniedziałą, dymu w niej nie było tylko\n"
            "nadwór spalić, wianki też zgniły, podwaliny popodpierane łupieże dy-\n"
            "wo spróchniałe piece poobalane ściany z komorami powały niemal zgniłe y ścia-\n"
            "na przegniła tej chałupy z placem oszacowali że tej chałupy murów za złto:\n"
            "lice złto: po sześćdziesiąt [...] wszystkim sumie zł. 60. gruntu zaś do tej chałupy\n"
            "nem bratem Kazimierzem Soleckim będącym tutaj na Górach z której byli\n"
            "na tej wsi wójtowi Kazimierzowi Soleckiemu pomienionym Małżonkom\n"
            "do oddania sumy złto: 60. co iest do Akt niniejszych zapisano.\n"
            "Actum Feria 6ta ante Festum S. Margarithae Virginis et Martyris Anno 1715.\n"
            "Na Instancyą Niewiernego Pinkusa Dawidowica Arendarza Kraśnickiego Urząd\n"
            "niniejszy wójtowski deputował na oddanie Intromissyi w chałupkę y grunt pozostały po\n"
            "Nieboszczyku Jakubie Kłopotku w mieniu tegoż Pinkusa w długu złto: 520. do odda-\n"
            "nia Summy specyfikowanej złto: 520 pomienionemu Pinkusowi co iest zapisano.\n"
            "Actum Feria 6ta ante Festum SS. Apostolorum Simonis et\n"
            "Judae proxima Anno 1715.\n"
            "Na Instancyą Pracowitego Jędrzeja Młynarczyka ze wsi Wyżnice\n"
            "Niewierny Abram Zelowicz z Żoną Swoją Według Dekretu Im Pana\n"
            "Stanisława Rejznera Administratora Kraśnickiego przysiągł w Bóż-\n"
            "nicy Żydowskiej Kraśnickiej na rodale według Roty w Saxonie opisanej.\n"
            "Ja Abram Zelowicz Przysięgam Panu Bogu że my nic więcej nie kupi-\n"
            "li u Bronki tylko jednego wołu y nigdziej go nie namawiali na żadne kra-\n"
            "dzież y żaden z braci tego o tym nie wiedział y żadnej przewodni nie\n"
            "miałem iak z Bronką tak y z Sztrychem tak nam pomóż Panie Boże\n"
            "Któryś Niebo Ziemię Zioła y dusze rzeczy wszystkie stworzył y któryś Za-\n"
            "kon nasz Żydowski ustawił. Jeżelibyśmy niesprawiedliwie przy-\n"
            "sięgali"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "30",
        "pagina": "fol. 13r",
        "data_rok": "1715",
        "osoby_i_podmioty": (
            "Abram Zelowicz (niewierny, przysięgający); "
            "Adam Potokowicz (sławetny, opiekun); "
            "Kazimierz Grzymałowski (syn Wojciecha); "
            "Andrzej Grzymałowski (syn Wojciecha); "
            "Wojciech Grzymałowski (nieboszczyk); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Ejzyk Łepkowicz (niewierny, pozwany); "
            "Waldowski (wzmiankowany o dom); "
            "Albert Grzymałowski (protestujący); "
            "Ejzyk (niewierny, pozwany o pobicie)"
        ),
        "kategoria": "Przysięga żydowska / Sprawa opiekuńcza / Protestacja",
        "opis_sprawy": "Dokończenie roty przysięgi żydowskiej Abrama Zelowica z przekleństwami biblijnymi (Sodoma i Gomora, Morze Czerwone, góra Synaj, żona Lota). Następnie akt z piątku po św. Marcinie 1715 r.: na instancję Adama Potokowicza opiekuna Kazimierza i Andrzeja Grzymałowskich, synów Wojciecha Grzymałowskiego, zjazd w obecności Jana Barankowicza podwójciego i Kacpra Frankiewicza pisarza w sprawie domu Waldowskiego przeciwko Ejzykowi Łepkowiczowi (odłożone do kadencji po św. Marcinie). Poniżej protestacja Alberta Grzymałowskiego przeciwko Żydowi Ejzykowi o pobicie i krzywdy.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Aby nas P. Bóg stłumił y zatracił, który pięć Miast Sodomę\n"
            "y Gomorę y inne ogniem piekielnym spalił y aby nas P. Bóg stłu-\n"
            "mił który z Mojżeszem ze krza gorącego mówił y który Mojżeszowi Za-\n"
            "kon podany swym własnym palcem na tablicach kamiennych spisał,\n"
            "a jeżeli niesłusznie przysięgamy aby nas Bóg zatracił który Fa-\n"
            "raona w Czerwonym Morzu starł a Żydów wolno do Ziemie opływają-\n"
            "cej miodem y mlekiem przewiódł, a jeśli niesprawiedliwie przysię-\n"
            "gamy aby nas Bóg stłumił który Żydów czterdzieści lat na puszczy\n"
            "karmił y aby nas zatracił y do piekła z duszą y z ciałem strącił,\n"
            "a jeśli niesprawiedliwie przysięgamy aby nas Ziemia pożarła któ-\n"
            "ra Datana y Abirona pożarła y bogday na nas przypadł Trąd który\n"
            "na Amona opuściwszy na Jesiego przyszedł, jeśli niesprawiedli-\n"
            "wie przysięgamy abyśmy byli ze stanu wygładzeni który Pan\n"
            "Bóg Mojżeszowi na Górze Synaj bez Dziesięcioro Przykazania\n"
            "podał, y aby na nas przyszło karanie które iest na krzywoprzysię-\n"
            "żców w pięciorgich księgach Mojżeszowych opisane y abyśmy\n"
            "się w kamienny słup obrócili jako się Żona Lotowa w solny słup\n"
            "obróciła, y aby nas krwawa choroba nigdy nie opuściła jeśli\n"
            "fałszywie przysięgamy abyśmy nigdy nie przyszli na łono Abramo-\n"
            "we y aby nas Bóg wiecznie pochłonił y potępił, co iest zapisano.\n"
            "Actum Feria 6ta post Festum S. Martini Episcopi Anno 1715.\n"
            "Na Instancyą St. Pana Adama Potokowicza Opiekuna Kazimie-\n"
            "rza y Andrzeja Grzymałowskich Synów Wojciecha Grzymałowskiego\n"
            "Condescendował z Urzędu U.S.A. St. Jan Barankowicz Podwójci\n"
            "Kraśnicki St. Kacper Frankiewicz Pisarz, do Niewiernego Ejzyka\n"
            "Łepkowicza aby w sprawie o Dom Waldowskiego między niemi przypadająca\n"
            "na teraźniejszej Kadencyi na S. Marcin Biskup [...]\n"
            "szczerze gdyż iest pan bardzo trudny przy teraźniejszych ciężkich trudnościach\n"
            "od [...] przychodzących więc Niewierny Ejzyk na ten czas prosił odło-\n"
            "żyć sprawy ad Kadencyą przyszłą Kadencyi post Festum S. Pauli\n"
            "w Roku przyszłym 1716. co iest zapisano.\n"
            "Sub Eodem Offo.\n"
            "Videnda protestationis H. Alberti Grzymałowski contra Infidelem Ejzyk\n"
            "[...] ratione wymorzenia [...] pobicia Grzymałowskiego [...]\n"
            "za kark, gdzie był i Szynkarz albo iakie dzierżawca w domu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "31",
        "pagina": "fol. 13v",
        "data_rok": "1715",
        "osoby_i_podmioty": (
            "Wawrzyniec Brzostowski (sławetny, aktor); "
            "Katarzyna Rotermantowa (szlachetna, wdowa po Barbarze? / pozwana); "
            "Wojciech Grzymałowski (pozwany); "
            "Antoni Mrozowski (urodzony, dziedzic po Karolu i Barbarze Mrozowskich); "
            "Karol Mrozowski (nieboszczyk); "
            "Barbara Mrozowska (nieboszczka); "
            "Marcin Golczewski (szlachetny, pełnomocnik Rotermantowej)"
        ),
        "kategoria": "Sprawa sądowa / Najście na dom i zabór rzeczy",
        "opis_sprawy": "Dwa akty z piątku przed Zielonymi Świątkami 1715 r.: (1) sprawa sławetnego Wawrzyńca Brzostowskiego aktora przeciwko szlachetnej Katarzynie Rotermantowej i Wojciechowi Grzymałowskiemu o bezprawne wyrugowanie z domu i zabranie bydła oraz ruchomości; (2) sprawa edykcji między Wawrzyńcem Brzostowskim a Katarzyną Rotermantową, Wojciechem Grzymałowskim i urodzonym Antonim Mrozowskim (dziedzicem po Karolu i Barbarze Mrozowskich), przy udziale szlachetnego Marcina Golczewskiego, o zabranie rzeczy z domu (dokończenie na fol. 14r).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante\n"
            "Festum Solennia Pentecostes proxima Anno 1715.\n"
            "W sprawie będącej między Sławetnym Wawrzyńcem Brzostowskim Aktorem\n"
            "a pozwanymi Panią Katarzyną Rotermantową y Panem Wojciechem Grzy-\n"
            "małowskim Pozwanymi, wniósł Aktor skargę przeciw pozwanym że mnie\n"
            "niesłusznie z domu moiego przez tak wiele lat trzymanego po nieboszczyce Barbarze\n"
            "Mrozowskiej pierwszego małżeństwa a teraźniejszej żonie małżonce przemie-\n"
            "szkałey teraz mnie wyrugowali przywłaszczywszy mi każdym prawem rzeczy moie y\n"
            "bydło pozabierali, Pozwani swoje oblicznie przed Sądem odpowiadali.\n"
            "Osobliwie Pani Rotermantowa zaś Szlachetna Pani nie mogę odpowiadać\n"
            "Aktorowi bez opiekuna gdyż iestem wdową, sierotą, zaś Pan Grzymałowski\n"
            "odpowiedział ani koniem iego nie wziąłem ani go z domu wygnałem y rzeczy iego\n"
            "nie zabierałem biorę się na Testimonium, Sąd niniejszy w tej sprawie da-\n"
            "ie się dylacyi stronom obiema do piątku blisko przyszłego przed księgami\n"
            "aby Aktor miał wszystkie rzeczy spisane y pokazanie Regestrem do sprawy,\n"
            "zaś Pani Rotermantowa aby się starała o opiekuna y z nim stanęła na termin\n"
            "naznaczony, Pan Wojciech Grzymałowski aby się bronił świadectwem jako do-\n"
            "mu y rzeczy w nim żadnych nie zabierał na terminie naznaczonym ma uczynić.\n"
            "Actum Feria Sexta ante Festum Solennia Pentecostes Anno ut sup.\n"
            "W sprawie edykcyi toczącej się między Sławetnym Wawrzyńcem Brzostowskim\n"
            "Aktorem, a pozwanymi Szlachetną Panią Rotermantową, y Panem Wojcie-\n"
            "chem Grzymałowskim, tudzież Urodzonym Antonim Mrozowskim Dziedzi-\n"
            "cem y Sukcessorem Dóbr pozostałych po Nieboszczykach Rodzicach Karolu y\n"
            "Barbarze Mrozowskich Małżonków primi voti, naturalnym prawem Onemu\n"
            "należących, skarżył się Aktor przeciw pozwanym, iż mnie z domu wygna-\n"
            "li Krowy mi pozabierali także rzeczy moie własne zabrali, Replika z po-\n"
            "zwanej strony Szlachetnej Pani Rotermantowej stanąwszy personaliter\n"
            "Pan Marcin Golczewski odpowiedział, iż tobie Pani Rotermantowa krow\n"
            "żadnych nie brała, ani cię z domu wygnała tylko rzeczy żadnych w nim\n"
            "twoich nie brała żadny pokaz tych rzeczy dokument Regestrem według\n"
            "Dekretu Ferowanego Feria 4ta ante Festum Pentecostes zaś Pan Grzy-\n"
            "małowski z Urodzonym Antonim Mrozowskim prawdą to iest żeśmy\n"
            "Krowy z Antonim Mrozowskim zabrali ale z konsensem Jm Pana Admini-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "32",
        "pagina": "fol. 14r",
        "data_rok": "1715 / 1716",
        "osoby_i_podmioty": (
            "Wawrzyniec Brzostowski (aktor); "
            "Katarzyna Rotermantowa (testatorka, nieboszczka); "
            "Wojciech Grzymałowski (pozwany); "
            "Antoni Mrozowski (pozwany); "
            "Wojciech Szwacki (nieboszczyk, pierwszy mąż Rotermantowej); "
            "Pan Pikorski (wierzyciel/dłużnik); "
            "Jakub Klimek (wierzyciel/dłużnik); "
            "Jan Nowacki (wierzyciel); "
            "Jan Kozłowski (wierzyciel); "
            "Mateusz Kukiel (dłużnik z Olbięcina); "
            "Pan Michał Opatowski (wzmiankowany); "
            "Jan Dębowski (opiekun)"
        ),
        "kategoria": "Wyrok sądowy / Testament",
        "opis_sprawy": "Dokończenie dekretu w sprawie Brzostowskiego z Rotermantową, Grzymałowskim i Mrozowskim (apelacja do Trybunału Pana Zamoyskiego). Poniżej pierwszy testament nieboszczki Jm Pani Katarzyny Rotermantowej z dnia 14 stycznia 1716 r.: rozporządzenie dobrami pozostałymi po mężu Wojciechu Szwackim (dom, folwark na Górach, browar, role i łąki), wyliczenie długów u Pana Pikorskiego, Jakuba Klimka, Jana Nowackiego, Jana Kozłowskiego i Mateusza Kukla (ciąg dalszy na fol. 14v).",
        "kwoty_i_podatki": "30 zł (dług Pikorski); 30 zł (dług Klimek); 20 zł (dług Nowacki); 70 zł (dług Kozłowski); 80 zł (dług w Olbięcinie); 12 korcy tatarki (u Kukla); 150 zł (zapis)",
        "transkrypcja": (
            "stratora Kraśnickiego rzeczy zaś żadnych twoich nie zabieraliśmy, ale tylko te\n"
            "rzeczy przy P. Przyjacielach na suprawinicye upisanych dobrowolnie\n"
            "oddać z domu swojego nie wzbraniali, ale sam dobrowolnie wziąć\n"
            "bronił [...] Antoniemu Mrozowskiemu\n"
            "oddał Sąd niniejszy spisawszy między stronami przesłuchawszy [...]\n"
            "nakazuje aby [...] Brzostowski po-\n"
            "nieważ nie słusznie [...] do Pani Rotermantowej miał gdzie ieden\n"
            "Sąd patry et Judicio grzywien sześć [...] ma\n"
            "przeprosić Panią Rotermantową przez ludzi godnych y [...] Grzy-\n"
            "małowskiego y Urodzonego Antoniego Mrozowskiego ponieważ się dołożyli\n"
            "prawem [...] Brzostowskiemu bez konsensu Urzędowego a-\n"
            "le za rozkazem Jm Pana Administratora mają za swe ścieśnienie na\n"
            "Niedziel trzy, [...] w sprawie Innym Dekretem\n"
            "strony pozwane kontentowały się, zaś Aktor apeluje sobie do Naj-\n"
            "wyższego Sądu Trybunału Państwa Zamoyskiego.\n"
            "Testament Nieboszczki Jm Paniey Rotermantowej Roku 1716\n"
            "dnia 14 Stycznia.\n"
            "Naprzód P. Bogu podziękowawszy pokornie za wszystkie Łaski y\n"
            "Dobrodziejstwa Jego Boskie duszę moię grzeszną w ręce tegoż Stwór-\n"
            "cy mego oddaję ciało zaś moie jako z Ziemie poszło ziemi\n"
            "oddaję. Dobra zaś które kolwiek są pozostałe po Nieboszczyku Pa-\n"
            "nu Wojciechu Szwackim przeszłym małżonku moim Naprzód Dom\n"
            "leżący w Rynku z Ogrodem, Sulanku roli, łąka, cwierć roli Wójtowska łąki, dwie miary\n"
            "tamdzie Browar zawieść na Damedykę w Rynku, Wiśniówka Ogród Grabantowski,\n"
            "Ogród przy domu to wszystko poprzedza Długi płacić takowe, Naprzód Ojcom Domini-\n"
            "kanom do Janowa [...] po Ś. [...] na wyderkafie, Jm Panu Pikorskiemu do\n"
            "Topolnice złto: Trzydzieści, Jm Pani Dębowskiej złto: Dwadzieścia, Janowi Klimec-\n"
            "kiemu złto: Trzydzieści, do Ratusza [...] Dzierżkowic złto: siedmdziesiąt, Janowi Nowackiemu\n"
            "złto: sto, Krakowskiemu złto: siedmdziesiąt, Janowej Musiałkowi złto: czter-\n"
            "naście policzone, Tomaszkowi złto: siedmdziesiąt, Grześkowi olbięckiemu złto: Cztery-\n"
            "dzieści na to dałam bez szkody służbę iego złto: Osm, Długi zaś któremi winni lu-\n"
            "dzie u Pana Michała Opatowskiego od browaru y kłody z browaru złto: Osmdziesiąt,\n"
            "na które iest dekret przez PP. Komisarzów w Olbięcinie u Pana Mateusza Kukla\n"
            "y Jagnieszki małżonki iego za Dwanaście Korcy Tatarki Korzec po złto: Trzynaście,\n"
            "Summa złto: sto pięćdziesiąt ale na prośbę Nieboszczyka ustąpiłam tylko mi dali [...] 10.\n"
            "Dług na dworze Dzierżaw złto: Siedmdziesiąt – Siedmdziesiąt aby były oddane opiekunom którzy\n"
            "pójdą na długi. Mam zapisane u Pana Jana Kozaka roli płacę w Sulanku zapisane na\n"
            "likwidacyą."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "33",
        "pagina": "fol. 14v",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Katarzyna Rotermantowa (testatorka); "
            "Kacper Żelechowicz (opiekun testamentowy); "
            "Andrzej Sikora (opiekun testamentowy); "
            "Jan Klimecki (wierzyciel); "
            "Pani Morawska (wierzycielka); "
            "Pani Pstrągowska (wierzycielka); "
            "Konwent Kraśnicki (zapis na wyderkaf)"
        ),
        "kategoria": "Testament (część 2)",
        "opis_sprawy": "Dokończenie pierwszego testamentu Katarzyny Rotermantowej (wyznaczenie opiekunów Kaspra Żelechowicza i Andrzeja Sikory), a następnie drugi testament tejże pani Rotermantowej (folwark na Przedmieściu w Górach, dwa łany zwane Horakowska w posagu na Konwent Kraśnicki, zapisy dla kościoła farnego, kościoła św. Ducha, kościoła w Urzędowie, spłata długów dla P. Morawskiej 250 zł, Jana Klimeckiego 200 zł, P. Pstrągowskiej 14 zł i 88 zł na pogrzeb).",
        "kwoty_i_podatki": "1500 zł (wartość folwarku); 250 zł (P. Morawska); 200 zł (Jan Klimecki); 14 zł (P. Pstrągowska); 88 zł (na pogrzeb); 200 zł (kościół św. Ducha)",
        "transkrypcja": (
            "Jako Karta świadczy słowna w tym że Józef Zych miałby listę brata swego\n"
            "oddali pomienionej te karty jako mię się deklarował w tym że Józef nie czyni długu\n"
            "zaś do Dzierżawskiego Jerzego deklaruję na Sulanku roli siedmiorga wyż [...]\n"
            "z Drugiej należy wyderkaf [...] na Ogród [...]\n"
            "Drabanowskim [...] należące ziemię jako z tym wszystkim dobrze\n"
            "świadomych opiekunów obieram sobie y pokornie upraszam Sławetnego Pana\n"
            "Stanisława Dąbrowskiego męża Jm Pana Kaspra Żelechowicza y Imięonego Pana\n"
            "Andrzeja Sikorę aby temi dobrami jako będą najlepiej rozumieli dysponowali y\n"
            "duszy mojej nieopuszczali. Ten mój Testament dla lepszej wiary y wagi ręką\n"
            "moją podpisuję, działo się w Kraśniku przy przytomności Urzędu y Ksiąg\n"
            "niniejszych które własnemi rękami podpisują y pieczęć miasta Kra-\n"
            "śnika przycisnąć rozkazali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Item Testament tejże Nieboszczki Paniey Rotermantowej\n"
            "Dobra moje które mi zostawili Rodzice moi abym długi po nich pozo-\n"
            "stałe wypłaciła których com mogła wypłaciłam, teraz się nie wypłacone\n"
            "dla ciężkich ruin teraźniejszych. Naprzód Folwark leżący na Przedmie-\n"
            "ściu w Górach pod którym iest Sulanków dwie ćwierci Horakowska w rospie na\n"
            "wypłacenie długów, Dwa zaś łanka nazwany Horakowska który mi Rodzice\n"
            "moi w posagu dali to Konwentowi Kraśnickiemu leguję y daję na obligi za du-\n"
            "szę rodziców moich y mnie samej y krewnych moich. Zaś obliguję Panów\n"
            "Szafarzów przy Kościele Farnym Kraśnickim będących aby pamięta-\n"
            "li na duszę naszą. Ta zaś iest w walorze Złto: Polskich półtora tysiąca który\n"
            "będzie wolno Panom przedać lub Bóg da doczekać czasów lepszych, a ta\n"
            "ziemia póki się kupiec na nią nie trafi będą Panowie ludziom najmować na czynsz\n"
            "y za te pieniądze o prędkie zadusze nasze odprawować [...]\n"
            "Długi które są jeszcze nie wypłacone po Rodzicach moich z rachunku: Naprzód\n"
            "Jm Panu Adrianowi Złto: Trzysta na które iest u mnie bransoletka którego\n"
            "iest zapis przy Paniach zakonnych w Kościele y Morawskiej Złto: Trzy-\n"
            "sta, a dwieście zostawiłam na część dla P. Pstrągowskiej z P. Dębowską\n"
            "do kościoła Farnego Kraśnickiego na [...] Złto: Dwieście, do kościoła Ś. Ducha na Rynku Złto: sto,\n"
            "do kościoła Farnego Urzędowskiego Złto: Dwieście, do P. Morawskiej od tegoż inwentarza\n"
            "Złto: sto [...] Jm Pani Morawskiej Pluga z Białopola po Rodzicach mego Złto: 250\n"
            "ale deklarowała z łaski Dobrodziejstwa swego darować opuścić cały dług, Janowi\n"
            "Klimeckiemu Złto: 200. od których oddałam część z Rodzicami moimi, Pani\n"
            "Pstrągowskiej czternaście złotych wypłaciwszy ten dług na swój każdy iak\n"
            "Nieboszczka Panna Krzyżanowska rozkaże, y na pogrzeb mój P. Kłopotkowi tylko\n"
            "się zostało dawno Złto: 88. Na pogrzebienie ciała moiego Złto: dwa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "34",
        "pagina": "fol. 15r",
        "data_rok": "1716 / 1715",
        "osoby_i_podmioty": (
            "Katarzyna Rotermantowa (testatorka); "
            "Pan Poniatowski (zastawnik klejnotów); "
            "Pan Bronowski (egzekutor/opiekun); "
            "Marianna Moszkowiczowa (niewierna, wierzycielka); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Jan Szyszka (sławetny, wójt); "
            "Lejba Joskowicz (niewierny, szacujący zastaw)"
        ),
        "kategoria": "Testament (część 3) / Taksa zastawu",
        "opis_sprawy": "Dokończenie testamentu Katarzyny Rotermantowej: szczegółowy spis klejnotów, pereł, sreber (m.in. łyżki srebrne, manele, pierścionki diamentowe, kontusz kramrasowy, zastawy u Żyda i Pana Poniatowskiego), koszty pogrzebu i obiadu żałobnego, prośba do Ordynata i Pana Bronowskiego, własnoręczny podpis Katarzyny Rotermantowej. Poniżej akt z piątku po św. Marcinie 1715 r.: na instancję niewiernej Marianny Moszkowiczowej taksa zastawu po zmarłej Katarzynie Rotermantowej (szuba kramrasowa i lisy na 20 zł i 15 zł, obecni Jan Barankowicz, Jan Szyszka, Lejba Joskowicz).",
        "kwoty_i_podatki": "20 zł (lisy); 15 zł (szuba kramrasowa); 12 zł (taksa zastawu)",
        "transkrypcja": (
            "Czerwce y to przedać na pogrzeb na obiad dla ubogich [...] y co się\n"
            "przeda na Expenta tego dnia wszystko na obiad y pogrzeb mój która\n"
            "iest potrawa dobra z [...] na obiad [...]\n"
            "chlebów na obiad po cztery grosze [...] wszystko rozdać na dusze ubogich, Gminiania w kościele\n"
            "wianki przy kościele Farnym [...] a co będzie pozostałe na kościół\n"
            "Nagrobne opisane [...] na krzyż z mosiądzu [...] w srebro\n"
            "wyupięciem srebrnym z [...] w srebrze poprzedzić pożytkowali od\n"
            "Żydów Kraśnickich których zastaw dam Panu Kasprowi [...] na parę koni\n"
            "szkapy do Kościoła Farnego Kraśnickiego, Spódnica Tabinowa z doklejki z dnem\n"
            "rymskiej roboty to na Ornat y antepedium do Ś. O. Różańcowej przy Ko-\n"
            "ściele Kraśnickim dać y kilim do tego przedać na potrzebę y korale\n"
            "przedać na wykupno tej spódnicy. Spódnica która iest u Żydka kramko-\n"
            "wa to przedać na Mszę świętą, u Jm Pana Poniatowskiego iest zastaw\n"
            "srebrnych łyżek więc tedy upraszam Jmci aby mi ten dług wydzielić\n"
            "luboli śmierci nie brał żałować [...] tylko zmiedzy [...] przytym iż u mnie\n"
            "iest takowy Zastaw, Naprzód blacha złota [...] łańcuszek w gracku\n"
            "we dwa złote [...] korona z złotych, pierścień z złotych, z [...] dwa dwa-\n"
            "ścia czerwonych złotych, kuncipik srebrny, srebrny duży, Pierścionek Dyamen-\n"
            "towy w sercu, drugi także Dyamentowy, Pereł Sznurek Siedm, Łyżek srebr-\n"
            "nych Francuskich pięć połamanych, Łyżek białych srebrnych du-\n"
            "żych Jedenaście, Łyżek gładkich srebrnych parę, Zegarek z obu obcą\n"
            "ram. Sobie upraszam Jm Pana Ordynata Pana y Dobrodzieja moi-\n"
            "ego aby łaskaw był dobrodziejem tak po śmierci żeby mię nie\n"
            "dał skrzywdzić duszę moją a bity dobytki moie nie poszły w rozsypkę\n"
            "Także y do Pana Bronowskiego pokornie upraszam tudzież Jm Pana\n"
            "Opatowskiego y Jm Pana Kleczkowskiego pokornie upraszam aby byli łaskawi\n"
            "na Duszę moją y temi dobrami jako najlepiej rozumieli y wola ich będzie\n"
            "rządzili na co się ręką moją podpisuję Katarzyna Rotermantowa.\n"
            "Actum Coram Offo: Advocatiali Crasn. Feria 6ta prox. 1715\n"
            "post Festum S. Martini.\n"
            "Na Instancyą Niewiernej Marianki Moszkowiczowej Urząd niniejszy\n"
            "Kraśnicki oszacował Zastaw Nieboszczki P. Katarzyny Roterman-\n"
            "towej Szubę lisią darowaną złto: 20. Zupa kramrasowa ble-\n"
            "kitna taksowana złto: 15. na tę zastawę pretenduje Marianka Mosz-\n"
            "kowicowa zł. 12. przy tej Taksie byli P. Jan Barankowicz, Jan Szyszka\n"
            "y niewierny Lejba Joskowicz Kupiec z Tarła Sprawnie Żydzi którzy zastaw\n"
            "do swej mocy za tydzień przed Bożym Narodzeniem w Roku niniejszym."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "35",
        "pagina": "fol. 15v",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Ignacy Śmigielski (sławetny, testator); "
            "Katarzyna Śmigielska (małoletnia córka); "
            "Michał (wierzyciel/dłużnik); "
            "Anna Opatowska (wierzycielka); "
            "Tomasz Tokarz (opiekun/świadek); "
            "Jacek (przedmieszczanin z Piasku); "
            "Szymon Zielianek (opiekun z Zarzecza); "
            "Pinkus (arendarz, wierzyciel); "
            "Adam Potokowicz (sławetny, wójt)"
        ),
        "kategoria": "Testament i inwentarz ruchomości",
        "opis_sprawy": "Testament sławetnego Ignacego Śmigielskiego z dnia 25 kwietnia 1716 r. (w Rynku pod Ratuszem): przekazanie domu, stodoły, ogrodu Twardowskiego i ogrodu Kuźmińskiego dla małoletniej córki Katarzyny; szczegółowe wyliczenie długów i wierzytelności (m.in. Bractwo św. Różańca, Anna Opatowska, Tomasz Tokarz, Pinkus arendarz 12 zł 18 gr); wyznaczenie opiekunów z Piasku (Tomasz Tokarz, Jacek) i Zarzecza (Szymon Zielianek) przy wójcie Adamie Potokowiczu oraz inwentarz ruchomości (pług, krowy, woły, obrazy, skrzynia).",
        "kwoty_i_podatki": "12 zł 18 gr (dług u Pinkusa arendarza); 20 zł (zapis); 40 zł (dług); 10 zł (dług Anny Opatowskiej)",
        "transkrypcja": (
            "Anno Dni 1716to Jesu Maria Josephe die 25 Aprilis.\n"
            "Testamentum seu ultima Voluntas Famati Ignatii Śmigielski\n"
            "In Nomine Domini.\n"
            "Naprzód Panu Bogu podziękowawszy pokornie za wszystkie dobrodziejstwa\n"
            "Jego Przenajświętsze Duszę moją grzeszną w ręce tegoż Stwórce mego oddaję\n"
            "Ciało zaś moie ziemi której aby było w Kościele Farnym Kraśnickim pochowane\n"
            "o to pokornie pokornie upraszam, Dobra zaś które są folwark łakowy czynię\n"
            "dyspozycyą onych, Dom leżący w Rynku pod Ratuszem z podwórzem mi-\n"
            "eszkalnym synowi mojemu na ten Dzień iest długu złto: [...] Grunt na gó-\n"
            "ry iest stodoła, Ogród Twardowski, Ogród Kuźmiński w którym iest długu do\n"
            "Bractwa Ś. Różańcowej złto: 20. Item Michałowi od Harny y żonie [...] złto: 12\n"
            "Panu Katarzynie Córce mojej małoletniej [...] Córce z żony mojej Katarzyny\n"
            "małej dwie krowy parę wołów dwie [...] złto: 10 Anna Opatowska na słupie\n"
            "[...] długu złto: 40. Item Tomaszowi Tokarzowi złto: 10. Item Szafarze\n"
            "Bractwa Różańcowego złto: 10. Item Janowi Piotrowi Kazimierzowi opiekunom\n"
            "za mierną spłatę ziemi [...] złto: 20 za wstęp Kranickiemu, Annie Opatowskiej\n"
            "Długu Piaseckiego na Nowej iest długu złto: 40. y innych [...] długu niżej opi-\n"
            "sane: Krowa krowa Cielawica, Jędrzejowi Zaleskiemu za przystawę talarów bitych\n"
            "pięć J. Manowi Złotowskiemu złto: 5. Annie Kłopotkowej złto: 12. Prowizyja złto: 5\n"
            "Mariannie Januszewskiej złto: 17 gr 21. Pinkusowi Arendarzowi za [...]\n"
            "złto: 12 groszy 18 na to wziął cielę złto: 4. fura złto: 2. Rochowi Żydkowiczowi\n"
            "z Sandomierza złto: 5. Żydowi złto: 2. Koszowicowi złto: 3. Mariannie złto: 8.\n"
            "na to ośm złotych z [...] złto: 6. Chustka z Morawskiej lub na winie\n"
            "gotów złto: 2. Zofii złto: 1 gr 20 Stanisławowi Koziakowi gr 15. Zadurskiemu\n"
            "z Łąki [...] na pogrzeb wydałem matki iego złto: 8. Za o-\n"
            "piekunów obieram sobie Uczciwych Tomasza Tokarza y Jacka Jakuba z Przedmieścia\n"
            "Piasku, Szymona Zielianka z Zarzecza których pokornie upraszam aby w ciężkości nie\n"
            "opuszczali duszy mojej także wójtowi daję im moc ciężką [...] przywłaszczają\n"
            "po synu moim tudzież y powinnym daję na opatrunek [...] przy St.\n"
            "P. Adamie Potokowiczu Wójcie [...] Janek Sobieski Ławnik [...] przy-\n"
            "sądził przytomni byli Dąbrowski, Kotarbie Kraśnickiemu pisarzowi zapisano.\n"
            "Inwentarz rzeczy pozostałych: pług z żelazami do niego należącymi Rądło\n"
            "z żelazami jedna krowa jedna nowa wozów dwa berków dwoje [...] Mały\n"
            "[...] jedna [...] skrzynia prosta nowa zepsuta jedna\n"
            "czernik jeden, stołek trzy średnich Obrazów wielkich dwa jeden mały\n"
            "kufel gliniany naczynia cebr jeden żelazników dwa konewek jedna konwik\n"
            "stołek dwie przedpiecem nieco dróg jedno do cięcia drew\n"
            "gęś do pchania kapusty."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "36",
        "pagina": "fol. 16r",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Kazimierz Boguta (uczciwy, sprzedający); "
            "Paweł Wilczyński (uczciwy, nabywca); "
            "Marianna Będkowska (żona Pawła Wilczyńskiego); "
            "Jędrzej Boguta (brat Kazimierza); "
            "Mendla Moszkowiczowa (niewierna, wdowa po Lejzorze Boruchowicu); "
            "Lejzor Boruchowic (nieboszczyk); "
            "Szmul Dubrowicz (sąsiad); "
            "Szyszko Łebkowic (sąsiad); "
            "Berek Joskowic (niewierny, nabywca); "
            "Hana Koszkowiczówna (żona Berka Joskowica)"
        ),
        "kategoria": "Sprzedaż roli i nieruchomości miejskich",
        "opis_sprawy": "Dwa akty z 1716 r.: (1) w poniedziałek przed św. Janem Chrzcicielem 1716 r. Kazimierz Boguta sprzedaje ćwierć roli na Przedmieściu Podlesiu (wedle miedzy Twardowskiej do granic Szynickich) Pawłowi Wilczyńskiemu i Mariannie Będkowskiej małżonkom za 20 zł polskich (oraz 30 zł dla brata Jędrzeja Boguty); (2) we wtorek po Nawiedzeniu NMP 1716 r. niewierna Mendla Moszkowiczowa, wdowa po Lejzorze Boruchowicu, sprzedaje izbę z sienią, komorą i placem w mieście Kraśniku (między domem Szyszki Łebkowica a domem Szmula Dubrowicza) Berekowi Joskowicowi i Hanie Koszkowiczównie małżonkom za 230 zł polskich.",
        "kwoty_i_podatki": "20 zł polskich i 30 zł dla brata (rola Boguty); 230 zł polskich po 30 gr (izba i plac M. Moszkowiczowej)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali Crasnicensi Feria 2da ante Festum S.\n"
            "Joannis Baptistae proxima Anno 1716.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Uczciwy Kazimierz Boguta zdrowy będąc na ciele y umyśle nie przymuszony\n"
            "ani żadnym błędem uwiedziony ale iawnie iasnie dobrowolnie zeznał y u-\n"
            "stnie wyznał iż on ćwierć roli swoiej własnej leżącej na Przedmieściu\n"
            "Podlesiu wedle miedze z jednej strony Twardowskiej z jednej strony z drugiej strony\n"
            "Szynickiej ciągnącej się od [...] do Granic Szynickich tak jako zdawna\n"
            "w sobie iest w pośrodku wymierzona on przedał dał darował Pawło-\n"
            "wi Wilczyńskiemu y Mariannie Będkowskiej Małżonkom y ich Sukces-\n"
            "sorom za Summę Złto: Polskich Dwadzieścia pełną monety y liczby w koro-\n"
            "nie idącej w każdy złoty rachując po gr 30. których odebranych y rzetel-\n"
            "nie odliczonych pieniędzy Kupca swego kwituje y z otrzymaniem do\n"
            "prawnego pomienionemu Kupcowi y ich Sukcessorom realnej Intromissyi\n"
            "y wolnej possessyi tych pieniędzy złto: 20 zostawił Dzieciom Grze-\n"
            "gorza Boguty Brata swego rodzonego synowi iego Jędrzejowi złto:\n"
            "Trzydzieści które będzie powinien oddać Jędrzej Boguta Bratku sa-\n"
            "mu strzelcowi kiedy w tymże będzie własny powróci się przyjdzie.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 2da post Festum\n"
            "Visitationis Beatissimae Virginis Mariae proxima Anno 1716.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Nie-\n"
            "wierna Mendla Moszkowiczowa Małżonka Nieboszczyka Lejzora Borucho-\n"
            "wica wdowa zdrowa będąc na ciele y umyśle nie przymuszona ani żad-\n"
            "nym błędem uwiedziona ale iawnie iasnie dobrowolnie sama przez się\n"
            "zeznała y wyrzekliwemi słowy wyznała iż ona Izbę z sienią y komor-\n"
            "ką także z placem gotym wedle tejże Izdebki z sieni y komorki\n"
            "leżąca w Rynku mieście Kraśniku od pierwia od Domu Niewiernego Szyszki\n"
            "Łebkowica, a teraz Niewiernego Szmula Dubrowicza na stronie południo-\n"
            "wej leżące, z wyrażoną Izdebką z sieni z komorką y z placem\n"
            "y ze wszystkiemi okolicznościami do niej należącymi jako zdawna w so-\n"
            "bie iest wymierzona, one kupiła z mężem swoim nieboszczykiem Lejzorem\n"
            "Boruchowicem która iest nikomu nie zawiedziona ani żadnymi długami o-\n"
            "barczona, teraz ią przedała dała darowała, Niewiernemu Berekowi\n"
            "Joskowicowi y Hanie Koszkowiczównie Małżonkom y ich Sukcessorom za\n"
            "Summę Złto: Polskich 230. monety y liczby w Koronie idącej w każdy\n"
            "złoty rachując po gr 30. nic sobie prawa ani własności do pomienionej\n"
            "Izdebki"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "37",
        "pagina": "fol. 16v",
        "data_rok": "1716 / 1715",
        "osoby_i_podmioty": (
            "Berek Joskowic (nabywca); "
            "Hana Koszkowiczówna (nabywczyni); "
            "Pani Orłowska (dzierżawczyni klucza kraśnickiego); "
            "Adam Potokowicz (sławetny, wójt); "
            "Andrzej Scionek (uczciwy, brat); "
            "Jakub Twojczak (uczciwy, brat); "
            "Wojciech Scionek (nieboszczyk, ojciec); "
            "Mateusz Scionek (nieboszczyk); "
            "Bractwo Różańcowe (wierzyciel); "
            "Icko Moszkowic (niewierny, aktor); "
            "Wojciech Koziak (uczciwy, winiarz, pozwany)"
        ),
        "kategoria": "Sprzedaż / Komplanacja rodzinna / Sprawa o dług",
        "opis_sprawy": "Dokończenie sprzedaży izby Mendli Moszkowiczowej (230 zł dla P. Orłowskiej dzierżawczyni klucza kraśnickiego). Następnie akt z 1715 r. (przed św. Wawrzyńcem) w domu wójta Adama Potokowicza: komplanacja między braćmi Andrzejem Scionkiem a Jakubem Twojczakiem o dwie ćwierci roli na Górach po Wojciechu Scionku i dług 50 zł dla Bractwa Różańcowego (czynsz po 2 zł 15 gr). Na dole sprawa z 1716 r. między Ickiem Moszkowicem aktorem a Wojciechem Koziakiem winiarzem o 15 zł, tarcice i zboże (dokończenie na fol. 17r).",
        "kwoty_i_podatki": "230 zł (izba dla Orłowskiej); 50 zł długu i 2 zł 15 gr czynszu (Bractwo Różańcowe); vadium 20 grzywien; 15 zł, 38 zł 15 gr, 50 zł, 40 zł (sprawa Koziaka)",
        "transkrypcja": (
            "Izdebki nie zostawuje, ale na pomienionych Berka Małżonków y ich Suk-\n"
            "cessorów wlewa, której to Izdebki wolno im będzie przedać dać darować y\n"
            "na swój pożytek iaki będą rozumieli najlepiej obrócić, które to pieniądze\n"
            "wyżej wyrażone złto: 230. pomieniony Berek Joskowic dał na dług\n"
            "Wielmożnej Im Paniey Orłowskiej Dzierżawczyniej klucza Kraśnickiego\n"
            "którego to długu z tych pieniędzy Nieboszczyka Boruchowicza Małżonki po zo-\n"
            "staniu na tym długu nie należy y nie będzie żadnej trudności dla Pani Dzier-\n"
            "żawczyniej Kraśnickiej tego długu wyżej [...] co iest do Akt zapisano.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante Festum S. Laurentii 1715.\n"
            "W Domu Sławetnego Pana Adama Potokowicza Wójta y Sędziego Kraśnickiego\n"
            "przy Sławetnych Ławnikach przytomności Sądzących stała się dobrowolna\n"
            "pewna y wiecznością nieodmienna Komplanacya między Uczciwemi Andrzejem\n"
            "Scionkiem bratem rodzonem a Jakubem Twojczakiem bratem Twojczakiem\n"
            "bratem z nieboszczyka pomienionego Andrzeja Scionka z jednej, Przedmieszczanami\n"
            "Kraśnickimi z Przedmieścia Górach antiquitus nazwanych niżej opisa-\n"
            "ny sposób iż oni maiąc po Rodzicach swoich dwie ćwierci roli w [...] o-\n"
            "ska, item druga ćwierć roli dostała się onym po Wojciechu Scionku stryju\n"
            "ich rodzonem gdyż niemasz inszych krewnych bliższych nad wyżej wyrażonych\n"
            "Andrzeja y Jakuba złożyli się tym między sobą przy wójcie braciom w przytom-\n"
            "ności Andrzej Scionek bierze sobie dwie ćwierci roli po Rodzicu swoim\n"
            "Nieboszczyku Mateuszu Scionku zaś druga ćwierć roli która się dostała\n"
            "po Nieboszczyku Wojciechu Scionku stryju ich to bierze sobie Jakub Twojczak\n"
            "na której to ćwierci roli iest długu do Bractwa Różańcowej przy Kościele\n"
            "Farnym Kraśnickim złto: 50. to dług mają obadwa płacić po złto: 2. gr 15.\n"
            "zaraz mają płacić wyderkafu od tych pieniędzy co rok po stypulowaniu póki\n"
            "ci wyż wyrażeni złto: 50. nie oddadzą do Bractwa Różańcowego na grunt\n"
            "pewny nikomu nie zawiedziony co obadwa strony zgodnie przyjęły obiecawszy y\n"
            "deklarowały pod grzywien 20. nieodstąpieniu co iest do Akt przyjęto y zapisano.\n"
            "Actum Coram Offo. Composito Crasnicensi Feria 6ta ante Festum S. Matthaei Appli et\n"
            "Evangelistae proxima Anno 1716.\n"
            "W sprawie między Niewiernym Ickiem Moszkowicem Aktorem a pozwanym Uc-\n"
            "zciwym Wojciechem Koziakiem Winiarzem ratione nie wypłacenia Ickowi zł. 15. y\n"
            "przepisu gotowizny zł. 4 gr 15. iako karty świadczą za które zł. 15 przydał\n"
            "dwie tarcice dwie miary lubelskiej po zł. 17. Item zboża korcy 8 którego po-\n"
            "zwany nie pamiętając za to żonie rachuje sobie Aktor złto: 38 gr 15. Pozwany zaś\n"
            "odpowiedział iżem dał na to żyto korcy złto: 50. Szymon zaś sobie wziął z winiarzem\n"
            "[...] zaś z ławnikiem korcy 5 które sobie rachuję zł. 40. Aktor od-\n"
            "powiedział..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "38",
        "pagina": "fol. 17r",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Icko Moszkowic (aktor); "
            "Wojciech Koziak (winiarz, pozwany); "
            "Andrzej Ornowski (wzmiankowany); "
            "Maciej Kolęski (sławetny, protestujący); "
            "Józef Wilk (sławetny, pozwany); "
            "Marianna (niewierna, aktorka); "
            "Bartłomiej Zdebik (uczciwy, pozwany); "
            "Marianna Piasecka (córka Wojciecha Piaseckiego, aktorka); "
            "Wojciech Piasecki (nieboszczyk, ojciec); "
            "Jadwiga Kłopotkowa (wdowa po Mateuszu Piaseckim, pozwana); "
            "Mateusz Piasecki (nieboszczyk, brat)"
        ),
        "kategoria": "Sprawa o dług / Protestacja / Sprawa spadkowa",
        "opis_sprawy": "Dokończenie sprawy Icka Moszkowica z Wojciechem Koziakiem (wzmianka o Andrzeju Ornowskim, 14 zł i 15 gr w 1714 r.); protestacja sławetnego Macieja Kolęskiego przeciwko sławetnemu Józefowi Wilkowi o zniesławienie wobec ludzi miejskich; sprawa niewiernej Marianki przeciwko Bartłomiejowi Zdebikowi o 29 zł długu (nakaz zapłaty w dwóch ratach: 15 zł po św. Szymonie i 14 zł na św. Marcina); początek sprawy Marianny Piaseckiej (córki Wojciecha) przeciwko Jadwidze Kłopotkowej (wdowie po bracie Mateuszu Piaseckim) o sukcesję po Wojciechu Piaseckim (dokończenie na fol. 17v).",
        "kwoty_i_podatki": "14 zł i 15 zł (sprawa Koziaka); 29 zł długu Zdebika (15 zł + 14 zł)",
        "transkrypcja": (
            "Lublin wziął złto: 30 tam zaraz z nas [...] drugiej pamięci pisanej\n"
            "pieniędzy Item 6. matki [...] zł. 17. Sąd niniejszy\n"
            "który ze złto: 6 [...] winiarzowi to iest złto: 14 [...]\n"
            "ta strona [...] pod rachunkiem niechaj się rachowali [...] Sąd niniejszy obu\n"
            "stron rozkazuje aby się przesłuchawszy Dekretu do Pana Andrzeja Ornowskiego\n"
            "Wojciecha Koziaka przez [...] drugi dzień przydał P. Ornowskiego [...]\n"
            "na przyszły między stronami do [...] przyprowadzić aby Wojciech z [...] stron\n"
            "wypłacił [...] na terminie z długu z [...] między niemi za\n"
            "niepłacenia miał [...] oddać pozwani [...] ma płacić na termin po złto:\n"
            "14. [...] na czas złto: 15 w Roku 1714 zapłaty zł. 4 gr 15. i o przeszłych dekretach\n"
            "Jm P. Ornowskiego [...] w [...] y Majstra samego [...] przed\n"
            "potym z rachunkiem Aktorowi [...] do zapłaty oddać [...] że\n"
            "pozwany na schedę [...] wolno prawo ma ad Forum [...] Synagogi\n"
            "Kraśnickiej.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante Fe-\n"
            "stum SS. Apostolorum Simonis et Judae 1716.\n"
            "Videnda protestationis Famati Mathiae Kolęski contra Famatum\n"
            "Josephum Wilk ratione publikowania protestanta słowami nieuczciwemi\n"
            "między ludźmi zadając protestantowi żeś niegodzien być na Urzędzie\n"
            "że iesteś zdrajcą iakiego jeszcze nie opisano.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewierną Marianką Aktorką a pozwanym Uczci-\n"
            "wym Bartłomiejem Zdebikiem ratione długu złto: 29. który dług szko-\n"
            "dy sobie przyznał, Sąd niniejszy sprawę między stronami wysłuchawszy\n"
            "nakazuje aby pozwany dług wypłacił na dwie raty pierwszą\n"
            "złto: 15. po S. Szymonie na zajutrz drugą złto: 14. na zajutrz po\n"
            "S. Marcinie.\n"
            "Actum Coram Officio Composito Crasnicensi\n"
            "Feria 6ta post Festum SS. Omnium 1716.\n"
            "W sprawie będącej między Uczciwą Marianną Piasecką Córką nie-\n"
            "boszczyka Wojciecha Piaseckiego Aktorką a pozwaną Uczciwą Jadwi-\n"
            "gą Kłopotkową małżonką Nieboszczyka Matyasza Piaseckiego Bra-\n"
            "ta rodzonego Aktorki ratione Sukcessyi pozostałej po Nieboszczy-\n"
            "ku Wojciechu Piaseckim Rodzicu Aktorki, tego że się pokazało że\n"
            "Nieboszczyk Matyasz Piasecki Brat rodzony Aktorki wszystkie pozostałe"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "39",
        "pagina": "fol. 17v",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Marianna Piasecka (aktorka, córka Wojciecha); "
            "Jadwiga Kłopotkowa (pozwana); "
            "Antoni Piasecki (małoletni syn); "
            "Jan Żmiendza (wójt / wierzyciel); "
            "Jan Kempa (nabywca, 120 zł); "
            "Wojciech Piasecki (nieboszczyk); "
            "Stanisław Piasecki (nieboszczyk, brat); "
            "Wawrzyniec Brzostowski (sławetny, aktor); "
            "Stanisław Górski (uczciwy, pozwany)"
        ),
        "kategoria": "Sprawa spadkowa / Sprawa o drzewo / Kwitacja",
        "opis_sprawy": "Dokończenie sprawy Marianny Piaseckiej z Jadwigą Kłopotkową (zapis na małoletniego Antoniego Piaseckiego, zastaw u Jana Żmiendzy wójta na 90 zł, sprzedaż części Janowi Kempie za 120 zł); następnie sprawa Wawrzyńca Brzostowskiego przeciwko Stanisławowi Górskiemu o zabranie drzewa ze stodoły; na dole akt z poniedziałku przed św. Marcinem 1716 r.: Marianna Piasecka kwituje Jana Kempę z odbioru 15 zł z działu po zmarłym bracie Stanisławie Piaseckim.",
        "kwoty_i_podatki": "90 zł (zastaw u Jana Żmiendzy); 120 zł (część Jana Kempy); 15 zł (kwitacja Marianny Piaseckiej)",
        "transkrypcja": (
            "opiekę szafował własności przy sobie [...] tylko się pozostała\n"
            "chałupa z ogrodem a pozwana Jadwiga Kłopotkowa nic z tego niepartycypo-\n"
            "wała i przyznała [...] ma dwie części z działów Nieboszczyka Maty-\n"
            "asza Piaseckiego, Sąd niniejszy obojej strony wysłuchawszy [...] wy-\n"
            "rozumiawszy onych skontentowawszy decyduje ażeby chałupę z gruntem\n"
            "przedawszy [...] połowicę na dwie części jedną na Mariannę Piasecką którą po-\n"
            "winien wyliczyć do [...] wójta, druga część na małoletniego syna Antoniego Piaseckiego\n"
            "razem [...] dziecięciem Nieboszczyka Mateusza Piaseckiego,\n"
            "ratione zaś długu dwóch jedna część iest zastawiona u Niebosz-\n"
            "czyka Jana Żmiendzy złto: 90. druga część u przedmieścia u Jana\n"
            "Kempy od Nieboszczyka Matyasza Piaseckiego za złto: 120. które te\n"
            "długi ponieważ się Jan Kempa włożył kupiwszy pomienionej działki u Nie-\n"
            "boszczyka Matyasza Piaseckiego bez opowiedzi Urzędu tudzież opiekunów\n"
            "obranych Sukcessorom Nieboszczyka Wojciecha Piaseckiego bliższych aby do\n"
            "oddania pieniędzy Janowi Kempie Sukcessorom Nieboszczyka Wojciecha Pia-\n"
            "seckiego.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Sławetnym Wawrzyńcem Brzostowskim Aktorem a pozwanym\n"
            "Uczciwym Stanisławem Górskim ratione porąbania drzewa ze stodoły y\n"
            "wóz aktorowi gdzie na tym pozwany przyznał że brał Sąd niniejszy\n"
            "sprawę między stronami przesłuchawszy nakazuje aby pozwany\n"
            "drzewo przywiózł tudzież y [...] aby zapłacił Aktorowi co sobie będzie pre-\n"
            "tendował albo na zapłatę [...] z którego się nie wymawiał co\n"
            "na [...] zapisano.\n"
            "Actum Coram Offo. Advocatiali Crasnicensi Feria Secun-\n"
            "da ante Festum S. Martini Episcopi prox. Anno 1716.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Uczciwa\n"
            "Marianna Piasecka Córka Nieboszczyka Wojciecha Piaseckiego zdrowa\n"
            "na ciele y umyśle nie przymuszona ani żadnym błędem uwiedziona dobrowol-\n"
            "nie wyrzekliwemi słowy wyznała iż jej zadosyć stało o dopłaceniu\n"
            "działki od Uczciwego Jana Kempy którą był kupił u Nieboszczyka Matyasza Pia-\n"
            "seckiego Brata jej rodzonego za którego oddała złto: Polskich piętnaście\n"
            "po których odebraniu zapisała Janowi Kempie y iego Sukcessorom realnej\n"
            "Intromissyi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "40",
        "pagina": "fol. 18r",
        "data_rok": "1716",
        "osoby_i_podmioty": (
            "Jan Kempa (nabywca); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Wawrzyniec Brzostowski (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Marianna Piasecka (uczciwa, sprzedająca); "
            "Wojciech Piasecki (nieboszczyk); "
            "Stanisław Trzciński (nieboszczyk, sąsiad); "
            "Andrzej Krupa (sąsiad); "
            "Tomasz Tokarz (uczciwy, nabywca); "
            "Józef Piasecki (brat Marianny)"
        ),
        "kategoria": "Kwitacja / Sprzedaż chałupy i gruntu",
        "opis_sprawy": "Dokończenie kwitacji Marianny Piaseckiej dla Jana Kempy (obecni Jan Barankowicz podwójci, Wawrzyniec Brzostowski ławnik, Kacper Frankiewicz pisarz). Poniżej akt z wtorku przed św. Marcinem 1716 r.: Marianna Piasecka (córka Wojciecha Piaseckiego) sprzedaje chałupę z gruntem na Przedmieściu Piaski (między miedzami nieboszczyka Stanisława Trzcińskiego a Andrzeja Krupy) za 100 zł polskich Tomaszowi Tokarzowi (z wyliczeniem udziałów dla brata Józefa Piaseckiego 10 zł i innych spadkobierców 30 zł; obecni Jan Barankowicz, Wawrzyniec Brzostowski, Kacper Frankiewicz).",
        "kwoty_i_podatki": "100 zł polskich po 30 gr (cena chałupy z gruntem); 10 zł i 30 zł (spłata dla brata Józefa Piaseckiego)",
        "transkrypcja": (
            "Intromissyi upomienionej działki nic sobie prawa nie zostawując ani Suk-\n"
            "cessorom swoim na którą to Intromissyą Condescendowali z Urzędu P. Jan\n"
            "Barankowicz Podwójci Kraśnicki, Wawrzyniec Brzostowski Ławnik, Kac-\n"
            "per Frankiewicz Pisarz i pomienioną działkę według prawa oddali i za-\n"
            "pisali Janowi Kempie według prawa maydeburskiego co iest zapisano.\n"
            "Actum Coram Offo. Advocatiali Crasnicensi Feria 3tia ante Festum\n"
            "S. Martini Episcopi proxima Anno 1716.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy Uczciwa\n"
            "Marianna Piasecka Córka Nieboszczyka Wojciecha Piaseckiego zdrowa na\n"
            "ciele y umyśle nie przymuszona ani żadnym błędem uwiedziona ale iawnie ias-\n"
            "nie dobrowolnie zeznała y wyrzekliwemi słowy wyznała iż ona chałupę swoię\n"
            "własną nikomu nie zawiedzioną onej naturalnym sposobem po Rodzicach y Niebosz-\n"
            "czyku Wojciechu Piaseckim należącą z gruntem z Łąką z Polami z zagonami\n"
            "przynależącymi z Nieboszczyka Stanisława Piaseckiego w drugim domu leżącą na Piasku\n"
            "działki onej pomienionej chałupy y gruntem do niej należącym jako z dawna w so-\n"
            "bie iest wymierzonej leżącej między gruntami z jednej strony miedzą nieboszczy-\n"
            "ka Stanisława Trzcińskiego z drugiej miedzą Uczciwego Andrzeja Krupy onej prze-\n"
            "dała y z gruntem za Summę złto: Polskich Sto, monety y liczby w Koronie idą-\n"
            "cej po gr 30. nic sobie prawa ani własności nie zostawując ani Sukcessorom\n"
            "swoim ale napomienionemu Kupcowi swoiemu y iego Sukcessorom wlewa do której to\n"
            "Summy wyżej wyrażonej według dekretu ferowanego sub Actu Feria 6ta post\n"
            "Festum SS. Omnium aby czwarta część Jana Piaseckiego\n"
            "y przytomności wójta do [...] przyszła na tylko mąż po niej przy-\n"
            "szedłszy to ma otrzymać dla siebie depozyt Jana Piaseckiego Brata swego\n"
            "rodzonego zaś czwartą część należącą Józefowi Piaseckiemu lubo Maty-\n"
            "jasza Piaseckiego stryja zostałą przy Uczciwym Tomaszu Tokarzu na przed-\n"
            "mieściu Piasku złto: 10. dla tego złto: trzydzieści trzy groszy trzydzieści któ-\n"
            "re powinien pomieniony Tomasz Tokarz te pieniądze dobytki ma do\n"
            "Zarządu Józefa Piaseckiego albo jego potomstwa o nich rozrządzi na rok\n"
            "po złto: trzy groszy dziesięć. Której to chałupy z gruntem pomienio-\n"
            "ny przedany Kupcowi swemu dopuszcza ex nunc realnej w tej\n"
            "danej Intromissyi y spokojnej possessyi na którą to Intromissyą Con-\n"
            "descendowali z Urzędu Wójtowskiego St. Jan Barankowicz Podwójci\n"
            "Kraśnicki, Wawrzyniec Brzostowski Ławnik, Kacper Frankiewicz Pisarz i\n"
            "tę chałupę z gruntem do pomienionego Kupca według prawa mayde-\n"
            "burskiego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "41",
        "pagina": "fol. 18v",
        "data_rok": "1716 / 1717",
        "osoby_i_podmioty": (
            "Tomasz Józef Zamoyski (ordynat na Zamościu, starosta płoskirowski i grodecki); "
            "Jan Soponiak (uczciwy, aktor); "
            "Jan Piecha (uczciwy, pozwany); "
            "Michał Kempa (uczciwy, świadek 1); "
            "Józef Kowalski (świadek 2)"
        ),
        "kategoria": "Uniwersał ordynata / Cennik zbóż / Śledztwo o pożar",
        "opis_sprawy": "Dokończenie sprzedaży chałupy Marianny Piaseckiej (1716 r.); następnie wpisany uniwersał ordynata Tomasza Józefa Zamoyskiego z 16 lutego 1716 r. dotyczący równego rozkładu kontrybucji na miasta i gromady oraz zakazu ucieczki poddanych pod karą utraty praw; poniżej cennik zbóż z niedzieli Laetare 1717 r. (pszenica 12 zł, żyto 8 zł, jare 11 zł, jęczmień 6–15 zł, owies 4 zł 20 gr, tatarka 6 zł); na dole początek śledztwa (Inquisitio) Jana Soponiaka przeciwko Janowi Piechowi o spalenie stodoły (1. świadek Michał Kempa, 2. świadek Józef Kowalski).",
        "kwoty_i_podatki": "ceny zbóż 1717: żyto 8 zł, pszenica 12 zł, jare 11 zł, jęczmień 6–15 zł, owies 4 zł 20 gr, tatarka 6 zł",
        "transkrypcja": (
            "przed Urzędem oddawszy przez sługę miejskiego podług wagi od-\n"
            "dali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Tomasz Józef na Zamościu Ordynat Zamoyski Płoskirowski Gro-\n"
            "decki Knyszyński etc. Starosta Pułkownik J.K.M. y Rzeczypospolitej.\n"
            "Ponieważ przy tak wielkiej ruinie płacenia kontrybucyi tak cięż-\n"
            "kiej uniknąć niepodobna, przeto Stanowiskom Wójtom y Magistratom\n"
            "Miast Państwa mego Ordynacyi Zamoyskiej Sędziom y Starszym,\n"
            "Wójtom y Gromad Dóbr moich Generaliter wszystkim przykazuję,\n"
            "aby nikogo z między siebie nie ochraniali, ale proporcjonalnie\n"
            "według Fortun jako kto ma pomierkowawszy wszystkim płacić naka-\n"
            "zali y do skarbu uchodząc redukcyi przez krzywdę ustrzegać\n"
            "miec mogli. Gdy zaś takowy znajdzie się za konwensami memi sia-\n"
            "dających Gruntu z Gromad wszystkich y inne Partykularze żeby prze-\n"
            "dawać przykazuję aby w którym kolwiek Miejscu lub wsi taki Domator\n"
            "albo lub doprawnik znajdował się, aby zarówno z Gromady tak sa-\n"
            "me podatki płacił pod utratą Prawa, co przykazuję dat w Zamościu\n"
            "Die 16. February 1716to Anno.\n"
            "Tomasz Zamoyski [Locus Sigilli]\n"
            "Ten uniwersał ma być do wiadomości podany\n"
            "tak w mieście jako y we wsiach dla chowania\n"
            "y oddania z miast do dworu odsyłamy.\n"
            "Actum Coram Offo. Advocatiali Crasnicensi in Dnica Laetare prox. 1717.\n"
            "Targ zboża różnego rodzaju Kraśniku w Niedzielę Śródpostną\n"
            "Żyta Korzec miary Lubelskiej po zł. 8. Pszenica Korzec po\n"
            "złto: 12. pięknej ozimiej, Jarej po złto: 11. Jęczmień po złto: 6–15.\n"
            "Owies po złto: 4. gr 20. Tatarka po złto: 6. Grochu nie było.\n"
            "Actum Coram Offo. Composito Crasnicensi Feria 6ta ante Festum Purificationis\n"
            "B.V. Mariae proxima Anno 1717.\n"
            "Inquisitio H. Joannis Soponiak contra H. Joannem Piecha ratione spalenia stodoły.\n"
            "1mus Testis: Uczciwy Michał Kempa Sub Juramento recognovit iż na ten czas przedtem\n"
            "od świecenia czasu o trzeciej skończonej godzinie spalonej nocy do Jerzego\n"
            "Szynkarza z Pomiejskiego byłem natenczas na przeciw chałupy\n"
            "Piaseckiej stał y widziałem u pomienionej stodoły rogiem człowieka\n"
            "z ognia nie rozumiałem czy mężczyzna czyli białogłowa więcej nie widzia-\n"
            "łem ani wiadomo czego.\n"
            "2dus Testis: Józef Kowalski z przedmieścia Sub Juramento recognovit z roskazania Jm P.\n"
            "Podstarościego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "42",
        "pagina": "fol. 19r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Józef Kowalski (świadek 2); "
            "Jan Grabowski (świadek 3); "
            "Franciszek Sędzik (uczciwy, świadek 4); "
            "Stanisławowa Smokowa (uczciwa, świadek 5); "
            "Jan Piecha (uczciwy, pozwany i aktor); "
            "Jan Soponiak (uczciwy, aktor i pozwany); "
            "Agnieszka Kłopotkowa (uczciwa, świadek 1)"
        ),
        "kategoria": "Śledztwo o pożar stodoły / Zeznania świadków",
        "opis_sprawy": "Dokończenie zeznań świadków w sprawie pożaru stodoły Jana Soponiaka przeciwko Janowi Piechowi: 2. świadek Józef Kowalski (o przyjściu do Soponiaka i domu Zielińskiego), 3. świadek Jan Grabowski, 4. świadek Franciszek Sędzik (zeznał o żonie Jana Piechy i podarku za 10 zł), 5. świadek Stanisławowa Smokowa (widziała płonącą stodołę z rana). Poniżej kontrinquisitio Jana Piechy przeciwko Janowi Soponiakowi: 1. świadek Agnieszka Kłopotkowa o nocy pożaru i drabinie.",
        "kwoty_i_podatki": "10 zł (wzmianka w zeznaniu Fr. Sędzika)",
        "transkrypcja": (
            "przyszedłem na godzinę do Soponiaka z bratem aby pieniędzy [...]\n"
            "Dzierżawa wybierać [...] u innych ludzi dla [...]\n"
            "spytaliśmy się Soponiaka gdzieś miał pieniądze wybierać y pokazał do Zielińs-\n"
            "kiego domu miększej często szukając dnia trzeciego tam była na tej\n"
            "w rozmowie u nich onej ułożywszy na komin y poszedł do Soponiaka [...]\n"
            "z tej nocy tam na dworze leżał [...] do domu bo Soponiaka syn\n"
            "[...] tam spalony w stodole y zdało się pożar stodoła gorec [...] na\n"
            "noc poszedł [...]\n"
            "a potym przyszedł z rana do [...] w tym szedł do Soponiaka i z nim\n"
            "brał iak przyszedł w nocy pożar y gadał z Soponiakiem [...] w tym z nim\n"
            "mówił że rozumiał żeby z ognia spalił [...] z rana\n"
            "przyszedł też Franciszek Sędzik y [...] do niego rzekł iak z domu tego\n"
            "nie wiem nic nie mały, y rzekł Soponiak [...] z rana przyniosę go y\n"
            "przyszedł przed dom [...] z pomienionego [...] do niego [...] na\n"
            "spalił onakom nie [...] więcej nie pamięta tylko poszedł w drogę y\n"
            "poszedł więcej nie wiadomo.\n"
            "3tius Testis: Jan Grabowski Sub Juramento Similia recognovit.\n"
            "4tus Testis: Uczciwy Franciszek Sędzik Sub Juramento recognovit szedłem z by-\n"
            "dłem do wozu do starego Piechy przez sień bocznią Żona Jana\n"
            "Piechy przyszła do mnie [...] onego czasu sięgnąć zabawki dla Konia\n"
            "na noc a żona iego siedziała przy nim tam do niej rzekł Żono podobno\n"
            "wam wzięła Egzekucya Sukmanę ona odpowiedziała wzięli, a na to ma-\n"
            "łego podarku odpowiedziała złto: 10. Jan Piecha rzekł dam ią mu te złto:\n"
            "10. temu szukali więcej nie wiadomo.\n"
            "5tus Testis: Uczciwa Stanisławowa Smokowa Sub Juramento recognovit Natenczas\n"
            "kiedy Soponiakowa stodoła zgorzała przyszłam z pola z rana gdy bo-\n"
            "wiem słyszałam w Domu u Soponiaka y żadne nie wychodziło z chałupy aż\n"
            "w godzinę po tym jakem przyszła stodoła gorzała, więcej nie wiadomo.\n"
            "Inquisitio H. Joannis Piecha contra H. Joannem Soponiak.\n"
            "1mus Testis: Uczciwa Agnieszka Kłopotkowa Sub Juramento recognovit żeśmy\n"
            "w domu Zielińskiego byli y mojej [...] przyszli o żniwa do Domu,\n"
            "po wieczerzy byłam na strychu jako komornica powyższy nadymie postawi-\n"
            "łam [...] o tym [...] z rana już było na górze drabinę wzięli do\n"
            "komin było ciemno y rzekłam do nich po co chodzicie do siebie spać y\n"
            "sprawili drabinę y spaliwszy tego nie wiem czy spalił ten kłopot\n"
            "kiedy było z rana tylko kiedy poczęto gorzeć natenczas ujrzałem dym\n"
            "wyszło do sieni po tym zawołał Janie wstawaj bo gore on wyszedł po dra-\n"
            "binie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "43",
        "pagina": "fol. 19v",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Agnieszka Kłopotkowa (świadek); "
            "Stanisław Lejb (niewierny, poszkodowany); "
            "Andrzej Młynarczyk (pracowity, ze Stróży, świadek 1); "
            "Szymon Puzan (pracowity, z Budzynia, świadek 2); "
            "Jan Dąb (chłop ze wsi Wyżnica?); "
            "Michał Gontarczyk (chłop); "
            "Wojciech Sojka (pracowity, ze wsi Świeciechów); "
            "Jan Soponiak (uczciwy, aktor); "
            "Jan Śmigła (niewierny, pozwany); "
            "Marianna (niewierna, aktorka); "
            "Jan Grymuza (uczciwy, pozwany); "
            "Stanisław Mazur (wzmiankowany)"
        ),
        "kategoria": "Zeznania o pobiciu przy kupnie wołów / Sprawy o długi",
        "opis_sprawy": "Dokończenie zeznań Agnieszki Kłopotkowej. Następnie w poniedziałek przed Reminiscere 1717 r. protestacja i świadectwa na rzecz Stanisława Lejba w sprawie pobicia przy kupnie wołów na targu za 97 zł 20 gr (1. świadek Andrzej Młynarczyk ze Stróży, 2. świadek Szymon Puzan z Budzynia wymieniający Wojciecha Sojkę ze Świeciechowa i Michała Gontarczyka). Poniżej z czwartku przed św. Kazimierzem 1717 r. dwie sprawy: Jana Soponiaka przeciwko Janowi Śmigle oraz niewiernej Marianny przeciwko Janowi Grymuzie o dług 9 zł (zapłata 1 zł przed Kwietną Niedzielą i 8 zł na św. Jana Chrzciciela).",
        "kwoty_i_podatki": "97 zł 20 gr (tymfami/talarami za woły, z czego 20 zł twardych); 9 zł długu J. Grymuzy (1 zł + 8 zł)",
        "transkrypcja": (
            "ten spadek y upadł sam sama widziała kiedy spadł ujrzałam że chodził\n"
            "tenże upadło trzeciego kroku od ziemi za niego tąż i daj mi podniósł\n"
            "drzwi domy y ogień młody do ognia a ten dziecię uciekł kiedy palił\n"
            "głowy y położył tego nie wiem czy ktoś przywiózł do ognia...\n"
            "Actum Coram Offo Advocatiali Feria 2da ante Dnicam Reminiscere 1717.\n"
            "Inquisitio ex parte Stanislai Lejba o pobiciu przy kupnie\n"
            "wołów za zł. 97. gr 20. oskarżający o te pieniądze...\n"
            "1mus Testis: Pracowity Andrzej Młynarczyk Sub Juramento recognovit na ten\n"
            "czas kiedyśmy iedli na przenocowanie do wsi za Kraśnik w Dro-\n"
            "dze kiedy chłopi Nieznajomi pobili w ten czas Jan Dąb z chłopa\n"
            "tamtego przewrócił podwoił na ziemię y wziął od niego chustkę\n"
            "y rzekłem do niego Panie Bracie weź obacz ten czas kiedy chustkę\n"
            "włożył w zanadrze on rzekł nie mam się czym dzielić jam go nie prosił\n"
            "bo on to sobie lepiej ważył alem się przecie domyślał że musiało być w chustce.\n"
            "2dus Testis: Pracowity Szymon Puzan z Budzynia Sub Juramento recognovit w dzień\n"
            "Ś. P. o dworze jakem kupił woły na siestrzeńca swego Michała\n"
            "Gontarczyka u Pracowitego Wojciecha Sojki ze wsi Świeciechowa\n"
            "za złto: 97. gr 20. monetą dobrą talarami bitymi z tymi słowy że\n"
            "pieniądze tylko były złe z tych złto: 20. które za woły stargował był\n"
            "na czas a brali i młodsi za te pieniądze.\n"
            "Actum Coram Offo. Composito Crasnicensi Feria 4ta ante Festum S.\n"
            "Casimiri Confessoris proxima Anno 1717.\n"
            "W sprawie między Uczciwym Janem Soponiakiem Aktorem a pozwanym\n"
            "Niewiernym Janem Śmigłą daie się w tej sprawie dylacyi do Piątku blisko przy-\n"
            "szłego po S. Kazimierzu aby pozwany stawił się do Sądu Ojca swego Ławnika y\n"
            "matki skazania iedzenie z sobą ponieważ nie stanął gotowo się.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewierną Marianką Aktorką a pozwanym Uczciwym Ja-\n"
            "nem Grymuzą ratione długu złto: 9. iego własnego który pozwany przyznał\n"
            "Item długu złto: 8 które Stanisław Mazur winien za skórę [...] przy-\n"
            "jęto, Sąd niniejszy sprawę między stronami przesłuchawszy nakazuje aby\n"
            "pozwany dług swój własny złto: 9. swój własny oddał po Kwietnej Niedzie-\n"
            "li we wtorek zaś złto: 8. ma oddać na S. Jan Chrzciciel w roku niniejszym."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "44",
        "pagina": "fol. 20r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Ks. Maciej Zabłocki (wielebny, rektor szpitala kraśnickiego); "
            "Szymon Kotarski (dziad szpitalny); "
            "Szymon (Żyd, sąsiad); "
            "Szmuł Eliaszowic (niewierny, sąsiad); "
            "Michał Piotrowczyk (uczciwy, sprzedający); "
            "Katarzyna Piotrowczykówna (córka Michała); "
            "Wojciech Gardzik (uczciwy, nabywca); "
            "Zofia Bonkowska (żona Wojciecha Gardzika); "
            "Sadzikowska (właścicielka miedzy); "
            "Jan Kozak (sąsiad)"
        ),
        "kategoria": "Grunt szpitalny / Sprzedaż roli i chałupy",
        "opis_sprawy": "Dwa akty z 1717 r.: (1) przed św. Wojciechem 1717 r. na instancję wielebnego ks. Macieja Zabłockiego rektora szpitala kraśnickiego i Szymona Kotarskiego dziada szpitalnego sąd oddał grunt szpitalny przy kościele św. Ducha (obok niewiernego Szmuła Eliaszowica i ulicy publicznej) za 15 zł (?); (2) przed św. Filipem i Jakubem 1717 r. Michał Piotrowczyk z córką Katarzyną sprzedają ćwierć roli z chałupą na Przedmieściu Zarzeczu (między miedzami Sadzikowską a Jana Kozaka) Wojciechowi i Zofii z Bonkowskich Gardzikom małżonkom za 30 zł polskich (25 zł zapłacone, 5 zł reszty).",
        "kwoty_i_podatki": "30 zł polskich po 30 gr (cena ćwierci roli i chałupy: 25 zł zapłacone, 5 zł do zapłaty)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali Crasnicensi Feria 6ta ante Festum S.\n"
            "Adalberti Episcopi et Martyris proxima Anno 1717.\n"
            "Na Instancyą Imci Wielebnego Jmci X. Macieja Zabłockiego Rektora\n"
            "Szpitala Kraśnickiego tudzież y Szymona Kotarskiego Dziada szpitalnego\n"
            "Sąd niniejszy Wójtowski Kraśnicki Condescendował\n"
            "na oddanie placu po nieboszczyku [...] przy [...] Szpitalnej za dyspozycyą [...] na wyderkaf\n"
            "kegowanej szpitalnej Ducha Świętego, która to rola leży wedle Ducha Świętego\n"
            "y Ogrodu [...] Niewiernego Szmuła Eliaszowica a kończy się\n"
            "według [...] Niewiernego Ejzyka z drugiej strony...\n"
            "od ulicy publicznej a kończąc do Ducha Świętego co iest\n"
            "do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante\n"
            "Festum SS. Apostolorum Philippi et Jacobi proxima Anno 1717.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. Osobiście stanąwszy\n"
            "Uczciwy Michał Piotrowczyk z przytomnością Katarzyny Córki\n"
            "swoiej własnej zdrowi będąc na ciele y umyśle nie przymuszeni ani\n"
            "żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie zeznali\n"
            "y wyrzekliwemi słowy wyznali iż oni ćwierć roli z chałupą swoją własną\n"
            "nikomu nie zawiedzioną leżącą na Przedmieściu nazwanym Zarzeczu mie-\n"
            "dzy miedzami z jednej miedzą nazwanej Sadzikowska z drugiej Jana Ko-\n"
            "zaka podgraniczającą się od błonia a kończącą się do Granic Soptowskich\n"
            "jako zdawna iest wymierzona oni przedali dali darowali wiecznymi\n"
            "czasy resignowali Uczciwemu Wojciechowi Gardzikowi y Zofiej Bon-\n"
            "kowskiej Małżonkom y ich Sukcessorom za Summę złto: Polskich\n"
            "Trzydzieści w każdy złoty rachując po gr 30. nic sobie prawa\n"
            "ani własności do pomienionej ćwierci roli nie zostawując ale napo-\n"
            "mienionych Kupców swoich y ich Sukcessorów wlewają dopuszczając im ex nunc\n"
            "realnej w tej danej Intromissyi y spokojnej possessyi, wolno będzie po-\n"
            "mienionym Kupcom swoim pomienioną ćwierć roli przedać dać daro-\n"
            "wać y na swój pożytek iaki będą rozumieli obrócić, pieniądze zaś\n"
            "złto: 25. na tymże oddał za rok złto: 30. Reszty gr 5. kiedy będą chcie-\n"
            "li przedać powinien będzie Kupiec oddać teraz Katarzyna Córka"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "45",
        "pagina": "fol. 20v",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Michał Piotrowczyk (sprzedający); "
            "Wojciech Gardzik (nabywca); "
            "Tomasz Józef Zamoyski (ordynat na Zamościu); "
            "Jakub Szyszka (wójt z Przedmieścia Piasku); "
            "Stanisław Zielianek (przedmieszczanin z Zarzecza); "
            "Stanisław Zdebik (poręczony)"
        ),
        "kategoria": "Uniwersał ordynata o powrocie poddanych / Poręczenie",
        "opis_sprawy": "Dokończenie sprzedaży roli Michała Piotrowczyka Wojciechowi Gardzikowi. Następnie wpisany uniwersał ordynata Tomasza Józefa Zamoyskiego z dnia 22 maja 1717 r. wzywający mieszczan i poddanych, którzy uciekli z powodu długich wojen i ciężarów, aby do 8 niedziel wrócili na swoje opuszczone grunty pod groźbą ich konfiskaty i rozdania innym osadnikom. Na dole akt z 12 lipca 1717 r. przed sądem komisarskim: wójt Jakub Szyszka z Piasku i Stanisław Zielianek z Zarzecza ręczą za powrót Stanisława Zdebika.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Michała Piotrowczyka ma żądać u Wojciecha Gardzika po jednej\n"
            "pieniędzy nie odda y zagonów w ogrodzie mniej dać powinien przy\n"
            "składce do oddania pieniędzy małych Katarzyna Potokowiczówna\n"
            "tymże wieś do Akt niniejszych przyjęto y zapisano.\n"
            "Tomasz Józef na Zamościu Zamoyski Płoskirowski Gro-\n"
            "decki etc. Starosta Pułkownik Wojsk J.K.M. i Rzplitej.\n"
            "Kiedy ponieważ przy tak długich czasach wojennych swoich\n"
            "krwawych ruinach y dezolacyach podobny zatajony nam pokój\n"
            "przez który nieszczęśliwy czas dla wielu ludzi [...] zdziała\n"
            "nieposłuszeństwa także miasta y mieszczan jako y rzeczy Or-\n"
            "dynacyi mojej Zamoyskiej, Poddanych, własne opuszczenia\n"
            "tych gruntów y Domostw, winne pochodziło podrożne Dobra,\n"
            "Za czym wydaję ten mój Uniwersał do wszystkich z Dóbr moich zesz-\n"
            "łych obecnych Poddanych, aby za wiadomością onego in spa-\n"
            "tio Ośmiu Niedziel do swoich gruntów y pozostałych powracali Do-\n"
            "mostw żadnej nie obawiając się kary ani nagany. Jeżeliby zaś\n"
            "w tym czasie powrócić nie chciał tedy wolny pomienionych Do-\n"
            "mostw y gruntów naznaczam konfiskacyą innym do osiadło-\n"
            "ści dopuszczając, y onym wiecznymi czasy posiadanie confirmuję\n"
            "Granta Narodzia dla lepszej wiary y wagi ręką własną przy\n"
            "zwykłej Pieczęci podpisuję. Działo się w Zamościu 22. Maij\n"
            "Anno 1717. I.P. Podstarościom zalecam aby ten Uniwersał\n"
            "wójci Magistratom po Miastach Gromadom po wsiach prze-\n"
            "pisywawszy publikować kazali.\n"
            "Thomasz Zamoyski [Locus Sigilli]\n"
            "Działo się w Kraśniku przed Sądem Komisarskim Anno 1717 die 12 Julij.\n"
            "Przed tymże Sądem personaliter stanąwszy Uczciwi Jakub Szyszka Wójt\n"
            "z Przedmieścia Piasku, Stanisław Zielianek Przedmieszczanin z Za-\n"
            "rzecza ręczyli za Uczciwym Stanisławem Zdebikiem który nie ma wró-\n"
            "cić nazad do Miasta Kraśnika lub na przedmieście gdzie sobie upa-\n"
            "trzy na mieszkanie ma się wyprowadzić z Browaru Jmci Mieroszewskich\n"
            "do Kraśnika na księgi miejskie w roku niniejszym co iest do Akt zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "46",
        "pagina": "fol. 21r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Sąd Komisarski (w Kraśniku); "
            "Sławetny Magistrat Kraśnicki (strona); "
            "Pospólstwo Chrześcijańskie (strona); "
            "Pospólstwo Żydowskie (strona pozwana)"
        ),
        "kategoria": "Dekret komisarski / Sprawy chrześcijańsko-żydowskie",
        "opis_sprawy": "Dekret Sądu Komisarskiego z poniedziałku przed św. Małgorzatą (11 lipca) 1717 r. w sporze Magistratu i Pospólstwa Chrześcijańskiego z Pospólstwem Żydowskim: Żydzi mają płacić podatki grodowe i miejskie z chrześcijanami, wysyłać szarwarki (poza arendarzem i szkolnikami), niezwłocznie naprawić Bramę Krakowską oraz zasypać dół przed nią, a także na mocy przywileju w grodzie lubelskim nie wolno im trzymać młodych służących chrześcijańskich poniżej 40 roku życia (dokończenie na fol. 21v).",
        "kwoty_i_podatki": "podatki grodowe i miejskie; szarwarki przy Bramie Krakowskiej",
        "transkrypcja": (
            "Działo się w Kraśniku w Sądzie Komisarskim w Poniedziałek\n"
            "przed Świętą Księżną Małgorzatą Panną y Męczenniczką miesiąca\n"
            "Lipca Roku 1717.\n"
            "W sprawie między Sławetnym Magistratem y Pospólstwem Chrześciań-\n"
            "skim Aktorami, a pozwanym Starszym y Pospólstwem Żydowskim\n"
            "ratione punktów podanych przeciwko pozwanym.\n"
            "Sąd niniejszy Komisarski punkta przeczytawszy in faciem tychże\n"
            "stron jako i Żydowstwa z ich pretensyą małą część odnoszących do\n"
            "słuszności należy z woli Dworu Dobrodzieja postanawia naprzód\n"
            "iż punkt chrześcijaństwa że Żydzi w mieście mieszkający do wszystkich\n"
            "podatków tylko trzecim groszem się przykładają, więc do Uniwer-\n"
            "sału Imci Pana Sulikowskiego Stolnika Buskiego stosując się\n"
            "ex mentis Jaśnie Dobrodzieja wydanego, a teraz na dnie-\n"
            "szym y przykładnie aby do dalszej dyspozycyi Jaśnie Dobrodzie-\n"
            "ja na poł Żydowstwo z Chrześciaństwem wszelkie podatki\n"
            "etiam Grodowe płacili. O szarwarkach nakazuje aby\n"
            "każdy Żyd Gospodarz excepto Arendarza y Szkolników\n"
            "rezydenta gdy każą wysyłali na szarwarki którzyby nie mieli\n"
            "dworscy niechaj najmują a niech pożytków też samo iak\n"
            "katolikom zalecam aby excepto Sławetnych Wójta y Rajców\n"
            "żaden się nie uchraniając wszyscy wysyłali takowąż przy-\n"
            "kładnią aby in instanti ta Brama Krakowska wywrotna y Go-\n"
            "ściniec naprawiono y dół zasypano dawszy tamże kamienia\n"
            "tym woda nie psowała albo czego dobrej. A ponieważ o dla\n"
            "te w grodzie Lubelskim Przywilej produkują iż w mieście\n"
            "Księży Proboszcz Kraśnicki gdzie specjalissimus dolor jest\n"
            "tutej formalia Vetitum erat Hebraeis ne audeant uti ad\n"
            "obsequia sua Famulabus seu tutius antequam expleverint\n"
            "Annum Quadragesimum etc. Więc y w tym się decydować Imci\n"
            "Dobrodziejowi Sławetnemu Magistratowi zalecam y przykazuję"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "47",
        "pagina": "fol. 21v",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Tomasz Zamoyski (kanclerz koronny, fundator i dziedzic); "
            "Samuel Wierzbowski (komisarz); "
            "Sławetny Magistrat Kraśnicki (aktor); "
            "Ejzyk Herszkowic (niewierny, pozwany o prowent ratuszny)"
        ),
        "kategoria": "Dekret komisarski / Spór o arendę Ratusza",
        "opis_sprawy": "Dokończenie dekretu komisarskiego z 1717 r. (zakaz trzymania przez Żydów służących chrześcijańskich poniżej 40 lat, zakaz szynkowania w niedziele i święta przed południem pod karą wieży zamkowej, podpis komisarza Samuela Wierzbowskiego); następnie sprawa Magistratu Kraśnickiego przeciwko niewiernemu Ejzykowi Herszkowicowi o bezprawne pobieranie prowentu ratusznego zamiast miasta (odwołanie do komisji z 1712 r. P. Piotrowskiego, dekretu P. Mycielskiego i aprobaty ordynata z 1706 r.; kontynuacja na fol. 22r).",
        "kwoty_i_podatki": "prowent z Ratusza; kara wieży zamkowej za szynk w święta",
        "transkrypcja": (
            "aby zupełnie odmian dni niedzielnych rewizyą między sługami Ży-\n"
            "dów, aby żadnej nie było młodej na mniej mającej nad lat 40.\n"
            "y tym sługom przykładaj się mieć animadwersyą żeby i te choć\n"
            "lat 40. mające w święta uroczyste y niedziele na nabożeń-\n"
            "stwo kazania y nieszpory bywały alias na którym by się\n"
            "pokazało żeby tego świątobliwego rygoru nie obserwowano\n"
            "aby Magistrat surowe publiczne karanie kazał dokłada-\n"
            "jąc y to o tym że Szynki od Imci Panów Fundatorów\n"
            "y Dziedziców osobliwie Ś.P. Jaśnie Pana Tomasza Zamoy-\n"
            "skiego Kanclerza Koronnego aby tak u Żydów jako y Chrze-\n"
            "ścian których szynkują podczas kazania y nabożeństwa solen-\n"
            "nego aby nie szynkowano ale po skończonym Nabożeństwie\n"
            "przed południem, czego Magistrat ma mieć animadwersyą\n"
            "y do rewizyi zwierzchności dworskiej citą upraszać. Osobno\n"
            "zaś w Niedziele y święta solenne na kotłach robić nie powinni pod surową karą Zamkową.\n"
            "Samuel Wierzbowski mppa.\n"
            "Sub eodem Actu\n"
            "W sprawie Sławetnego Magistratu Kraśnickiego przeciwko\n"
            "Niewiernemu Ejzykowi Herszkowicowi który to Magistrat\n"
            "wnosi, iż Ejzyk od komissyi Im Pana Mycielskiego\n"
            "Nieboszczyka, niesłusznie Prowenta z Ratusza zabiera gdyż\n"
            "mu tylko na Rok w Prowizyi puszczono y powtorną kommis-\n"
            "syą Im Pana Mycielskiego nakazano aby prowent Ratusz-\n"
            "ny nie w prowizyi ale w kapitale wstrzymywał. Ej-\n"
            "zyk zaś pośledniejszą kommissyą Anni 1712mi Nieboszczy-\n"
            "ka Im Pana Piotrowskiego zasłania się y dowodzi że trzymać\n"
            "ma w Prowizyi y innymi skryptami Im P. Piotrowskiego\n"
            "dowodzi. Sąd niniejszy stron obudwu kontrowersyi\n"
            "wysłuchawszy nakazuje Ponieważ kommissya Anni\n"
            "1712mi Im P. Piotrowskiego która łamie Dekret Im Pana\n"
            "Mycielskiego referuje się do kommissyi Im Pana Mo-\n"
            "relowskiego 1706to y Approbaty J.W. Imci Dobrodzieja\n"
            "y teraz in suo esse et robore przy approbacyi Pańskiej\n"
            "nieodmiennie się"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "48",
        "pagina": "fol. 22r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Ejzyk Herszkowic (niewierny, pozwany); "
            "Berek (niewierny, arendarz Ratusza); "
            "Pan Szanski (wierzyciel z asygnacją na 300 zł); "
            "Grzymałowski (wzmiankowany o dom); "
            "Samuel Wierzbowski (komisarz)"
        ),
        "kategoria": "Dekret komisarski / Rozliczenie długu Ejzyka",
        "opis_sprawy": "Dokończenie dekretu komisarza Samuela Wierzbowskiego z 1717 r. w sprawie Magistratu przeciwko Ejzykowi Herszkowicowi o prowent z Ratusza (odwołanie do skryptu ordynata z 10 VII 1713 r., rozliczenie kapitału 993 zł 8 gr po potrąceniu 333 zł 8 gr i owsa 121 zł -> zostaje 774 zł 8 gr; asygnacja dla Pana Szanskiego na 300 zł za dom Grzymałowskiego; po potrąceniu zostaje 374 zł 8 gr do wypłaty przez miasto w ciągu dwóch niedziel; sprawa długu Berka).",
        "kwoty_i_podatki": "993 zł 8 gr (kapitał); 333 zł 8 gr (potrącenie 4 lat); 121 zł (60,5 korca owsa po 2 zł); 774 zł 8 gr; 300 zł (asygnacja dla Szanskiego); 374 zł 8 gr (reszta do wypłaty)",
        "transkrypcja": (
            "nieodmiennie się bo na Pańskie Skrypta niemaż derygować\n"
            "ale się renowuje y ad tempus Commissionis Im Pana\n"
            "Piotrowskiego Anni 1712mi Prowizya Ejzykowi currere\n"
            "a 10ma Julii 1713tio Skrypt J.W. Imci Dobrodzieja że-\n"
            "by nie Ejzyk trzymał Ratusz ale Berko in suo esse\n"
            "być powinien. Że złamano y nie stało się zadosyć\n"
            "2do His temporibus stante calamitate Prowizya per\n"
            "medium etiam Trybunalskim Dekretami zakazana\n"
            "3tio Przez Lat sześć Ejzyk od Berka insuper brał po\n"
            "złotych 14. Te Ratie uważywszy a naybardziej że Dys-\n"
            "pozyty J.W. Imci Dobrodzieja 10 Julii 1713tio pisanej\n"
            "nie stało się zadosyć od tego czasu co brał jak sam przy-\n"
            "znał Ejzyk po złotych sto, to iest przez Lat cztery: to się\n"
            "in vim Capitatu obracało y z Summy zł. 993 gr 8 wy-\n"
            "trącając zostaje tylko zł. 553 y groszy 8. Na zapłacenie\n"
            "także owsa korcy 60 ćw. 2 po zł. 2 jak w kommissyi\n"
            "iest zł. 121. przyłączywszy wyniknie Summy złotych\n"
            "sześćset siedmdziesiąt y cztery groszy ośm: na któ-\n"
            "ry Owies a raczej Summę zł. 121 Ejzyk ma przysiąc\n"
            "jako od mieszczan y przedmieszczan nic nie brał. Teraz\n"
            "eodem Anno 1713tio 6ta Julii Skrypt Im Pana Piotrowskiego\n"
            "aby Miasto z Długu Ejzykowego zapłaciło Assygna-\n"
            "cyą J.W. Im Dobrodzieja Im Panu Szanskiemu zł. 300 sta\n"
            "a to takie że Grzymałowski zaciągnął w Skarbie na re-\n"
            "paracyą tego Domu, a Ejzyk w nim siedząc prawie\n"
            "modo Hereditario mając go: powinien oswobodzić\n"
            "te złotych trzysta: gdy Miasto Im Panu Szanskiemu\n"
            "za Assygnacyą Pańską płacić będzie Wytrąciwszy\n"
            "Summy złotych 674 gr 8. Zostanie pro tunc Ejzykowi\n"
            "zwyż przyznanej do wypłacenia złotych Trzysta\n"
            "Siedmdziesiąt y cztery y gr 8. fl 374 gr 8. Które to su-\n"
            "mę Miasto in Spatio Niedziel dwóch aby wypłaciło\n"
            "a Prowenta na swój należyty pożytek w obiec na-\n"
            "ssyi Im Pana Piotrowskiego wyrażony obróciło y\n"
            "na dług Berka według Skryptu J.W. Imci Do-\n"
            "brodzieja pisanego 10 Julii 1713tio.\n"
            "Samuel Wierzbowski mp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "49",
        "pagina": "fol. 22v",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Icko Dawidowic (niewierny, protestujący); "
            "Lewek Boruchowic (niewierny, protestujący); "
            "Lejzor Zelkowic (niewierny, protestujący); "
            "Jakub Molak (pozwany); "
            "Jakub Giżyński (pan, murarz); "
            "Antoni Żółtowski (pan, pozwany); "
            "Lachman Szlomowic (niewierny); "
            "Józef Eliaszowic (nieboszczyk); "
            "Adam Potokowicz (wójt kraśnicki); "
            "Jan Barankowicz (podwójci); "
            "Wawrzyniec Brzostowski (ławnik); "
            "Stanisław Szyszka (murarz urzędowski); "
            "Stanisław Pełka (cieśla modliborski)"
        ),
        "kategoria": "Protestacja / Komplanacja / Taksa spalonego domu",
        "opis_sprawy": "Trzy akty z lipca 1717 r.: (1) po św. Małgorzacie protestacja Żydów Icka Dawidowica, Lewka Boruchowica i Lejzora Zelkowica przeciwko Jakubowi Molakowi i chłopom o pobicie na drodze; (2) komplanacja między Jakubem Giżyńskim a Antonim Żółtowskim o grunty według dekretu z piątku po św. Janie Chrzcicielu 1717 r. (vadium 14 grzywien); (3) w piątek przed św. Jakubem Apostołem 1717 r. na instancję Lachmana Szlomowica taksa spalonego i zrujnowanego domu po Józefie Eliaszowicu dokonana przez wójta Adama Potokowicza, podwójciego Jana Barankowicza, ławnika Wawrzyńca Brzostowskiego oraz biegłych: murarza kraśnickiego Jakuba Giżyńskiego, murarza urzędowskiego Stanisława Szyszkę i cieślę modliborskiego Stanisława Pełkę (łącznie 360 zł: mur 200 zł, plac i spalenizna 160 zł).",
        "kwoty_i_podatki": "14 grzywien (vadium Giżyński/Żółtowski); 360 zł polskich (taksa domu po Eliaszowicu: 200 zł mur + 160 zł plac)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali Crasn. Feria 6ta post Festum\n"
            "S. Margarithae Virginis et Martyris prox. 1717.\n"
            "Videnda protestationis Infideli Ickus Dawidowic, Lewek [...] y\n"
            "razem Eliasz Boruchowic, Lejzor Zelkowic, contra infidelis [...]\n"
            "Jakub Molak [...] ratione zastąpienia na do-\n"
            "wolnej drodze z chłopami protestantom w ramię pobili w czym\n"
            "verificationem pokazali siny potłuczone rany [...] na ra-\n"
            "mieniu lewem, drugi ramię [...] także pokazali siny [...]\n"
            "siniy na barku, trzeci [...] pokazał raz na nosie [...]\n"
            "w piersiach, na karku sinizny temu iak skargi [...] słuszności.\n"
            "Sub Eodem Actu\n"
            "Między Panem Jakubem Giżyńskim a Panem Antonim Żółtowskim\n"
            "stała się pewna Komplanacya według Dekretu Ferowanego sub\n"
            "Actu Offo. Composito Crasnicensi Feria 6ta post Festum S. Joannis\n"
            "Baptistae Anno 1717. ratione gruntu iż między stronami teraz\n"
            "że aby z obu stron oddali [...] Dekretu y koszta\n"
            "prawne Vadium między stronami do dalszych kłótni nie wszczyna-\n"
            "nie mieć grzywien 14 do kościoła per medium do Bractwa [...]\n"
            "Actum Coram Offo. Advocatiali Feria 6ta ante Festum S. Jacobi Apostoli 1717.\n"
            "Na Instancyą Niewiernego Lachmana Szlomowica Urząd niniejszy Condescen-\n"
            "dował na oszacowanie Domu pustego leżącego w Rynku Niewiernego Józefa\n"
            "Eliaszowica który szacowali z Urzędu Wójtowskiego St. Adam Potokowicz Wójt Kra-\n"
            "śnicki, St. Jan Barankowicz Podwójci, St. Wawrzyniec Brzostowski Ławnik,\n"
            "Uczciwy Jakub Giżyński Murarz Kraśnicki, Stanisław Szyszka Murarz Urzędow-\n"
            "ski, Stanisław Pełka Cieśla Modliborski; Którzy przyszedłszy do pomienionego Domu\n"
            "widząc go bardzo zdesolowany potrzebujący wielkiej reparacyi każdy z o-\n"
            "sobna swoiej według samej słuszności y należytości w tym że Domu jak muro-\n"
            "wania tudzież y drzewa oszacowali za Summę Złto: Polskich 360. To\n"
            "koło ściana murowana oszacowana za złto: 200. Izdebka od podcienia y\n"
            "z komorami pustemi y z placem za złto: 160. Sklep dolny zawalony."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "50",
        "pagina": "fol. 23r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Katarzyna Kempinowa (uczciwa, wdowa po Tomaszu Kempie); "
            "Tomasz Kempa (nieboszczyk); "
            "Adam Brodowicz (sławetny, opiekun); "
            "Antoni Brodowicz (sąsiad); "
            "Wojciech Tokarz (uczciwy, nabywca); "
            "Marianna Potokowiczówna (żona Wojciecha Tokarza); "
            "Franciszek Potokowicz (sławetny, deputowany); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Józef Wilk (uczciwy, młynarz podmiejski); "
            "Jakub Zysko (uczciwy, świadek 1); "
            "Szymon Kwiatek (uczciwy, wójt Zarzecza, świadek 2); "
            "Stanisław Piotrowczyk (świadek 3); "
            "Jadwiga Dębkówna (uczciwa, wdowa, aktorka); "
            "Jan Rodzonek (uczciwy, pozwany)"
        ),
        "kategoria": "Sprzedaż roli / Śledztwo podatkowe / Sprawa o dług",
        "opis_sprawy": "Trzy akty z 1717 r.: (1) w poniedziałek po Wniebowzięciu NMP 1717 r. Katarzyna Kempinowa, wdowa po Tomaszu Kempie, z opiekunem Adamem Brodowiczem sprzedaje niwkę roli na Podlesiu (wedle miedzy Antoniego Brodowicza) Wojciechowi Tokarzowi i Mariannie Potokowiczównie małżonkom za 100 zł polskich (deputowani Franciszek Potokowicz i Kacper Frankiewicz pisarz); (2) w piątek po św. Małgorzacie 1717 r. śledztwo (Inquisitio) Józefa Wilka młynarza przeciwko kontrybucji za rok 1716 (świadkowie Jakub Zysko, Szymon Kwiatek wójt Zarzecza, Stanisław Piotrowczyk); (3) sprawa Jadwigi Dębkówny wdowy przeciwko Janowi Rodzonkowi o zabranie 2 talarów.",
        "kwoty_i_podatki": "100 zł polskich po 30 gr (cena niwki na Podlesiu); 200 zł (wzmianka w zeznaniu Zyski); 2 talary (sprawa Dębkówny z Rodzonkiem)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali Feria 2da post Festum Assumptionis B.\n"
            "V. Mariae proxima Anno 1717.\n"
            "Do Urzędu y Akt niniejszych U.S.A. personaliter stanąwszy Uczciwa\n"
            "Katarzyna Kempinowa Wdowa Nieboszczyka Tomasza Kempy małżonka\n"
            "z przytomnością Sław. Adama Brodowicza S.K. opiekuna a szwagrem swo-\n"
            "im zdrowa będąc na ciele y umyśle nie przymuszona ani żadnym błędem u-\n"
            "wiedziona ale iawnie iasnie dobrowolnie oboje zeznali słowy wyrzekliwe-\n"
            "mi, Pomieniona Katarzyna Kempinowa Wdowa niwkę swoję własną nikomu nie\n"
            "zawiedzioną onej naturalnym sposobem po Rodzicach jej należącą leżącą na\n"
            "Podlesiu między miedzami z jednej Uczciwego Antoniego Brodowicza z drugiej miedzą\n"
            "Soleckich na własną swoją potrzebę przedała dała darowała Uczciwemu Wojciecho-\n"
            "wi Tokarzowi y Mariannie Potokowiczównie Małżonkom y ich Sukcessorom za Sum-\n"
            "mę Złto: Polskich 100. w każdy złoty rachując po gr 30. nic sobie prawa ani włas-\n"
            "ności y Sukcessorom swoim nie zostawując ale napomienionych Kupców swo-\n"
            "ich wlewa y ich Sukcessorów dopuszczając im ex nunc realnej w tej danej\n"
            "Intromissyi y spokojnej possessyi na którą to Intromissyą byli deputowani Sławet-\n"
            "ni Franciszek Potokowicz Ł.K. St. Kacper Frankiewicz Pisarz K. przyszli\n"
            "do pomienionej działki według prawa maydeburskiego potrzebie przed słu-\n"
            "gę miejskiego obwoławszy podzieloną rzecz oddali co iest zapisano.\n"
            "Actum Coram Offo. Advocatiali Crasn. Feria 6 post Festum S. Margarithae\n"
            "Virginis et Martyris proxima Anno 1717.\n"
            "Inquisitio Uczciwego Józefa Wilka Młynarza podmiejskiego ratione nie-\n"
            "płacenia w ciężkich kontrybucyach za rok 1716.\n"
            "1mus Testis: Uczciwy Jakub Zysko Sub Juramento recognovit iż J.P. Podstarości przy-\n"
            "jechał do miasta ze Stróży staliśmy na ten czas przed kamienicą y\n"
            "przystał do nas abyśmy do niego przyszli y rzekł P. Podstarości co byście\n"
            "dali P.P. Wójtowie com sam był stał y dobrem zadkiem wyjazd iednego\n"
            "złto: 200. myśmy iemu podziękowali za to y obieceliśmy dać nagrodę.\n"
            "2dus Testis: Uczciwy Szymon Kwiatek Wójt Zarzecza Sub Juramento Similia\n"
            "recognovit.\n"
            "3tius Testis: Uczciwy Stanisław Piotrowczyk Sub Juramento Similia recognovit.\n"
            "W sprawie między Uczciwą Jadwigą Dębkówną Wdową Aktorką a pozwanym\n"
            "Uczciwym Janem Rodzonkiem ratione zabrania ciężkiej w podatku na-\n"
            "woska która iest w składkę dostała złto: 2. iest w tych pultalara\n"
            "Sąd niniejszy sprawę między stronami przesłuchawszy nakazuje aby"
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = part1_records + part2_records
assert len(all_records) == 50, f"Oczekiwano 50 rekordow, jest {len(all_records)}"

with open("main_data_j29_part2.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j29_part2.json (50 rekordow, skany #1-#50).")
