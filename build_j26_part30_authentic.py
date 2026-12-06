#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 30 (skany #726-#750) — Pełna transkrypcja dyplomatyczna Jednostki 26
(fol. 355v-367v, lata 1734-1736).
Tworzy main_data_j26_part30.json na bazie main_data_j26_part29.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part29.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 725, f"Oczekiwano 725 skanów, jest {len(main_data)}"

part30_scans = [
    {
        "nr_skanu": 726,
        "pagina": "fol. 355v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Antoni Latoszowicz / Antoni Latoszowicz], [Stanisław Wilk / Stanisław Wilk Młynarz], [Abram Żyd / Abram], [Sebastyanowa Sowina / Sebastyjanowa Sowina], [Marcin Zdyb / Marcina Zdybia], [Józef Latoszowicz / Jozef Latoszowicz], [Stanisław Kidacki / Stanisław Kidacki], [Adam Posoniak / Adam Possoniak]",
        "kategoria": "Dekret / Protestacja",
        "opis_pozycji": "Dokończenie dekretu w sprawie Antoniego Latoszowicza przeciw młynarzowi Stanisławowi Wilkowi (nakaz przedstawienia świadectwa zdrowia dziecka); protestacja Żyda Abrama z żoną przeciw Sebastyanowej Sowinie o kłótnię i pobicie o olej i półkwartę u Marcina Zdyba; protestacja Józefa Latoszowicza przeciw Stanisławowi Kidackiemu i Adamowi Posoniakowi o najście na ratusz podczas sądu i wyzwiska ('ia tobie nos utrę').",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "iego Aktorami, A Pozwanym Ucciwym Stanisławem Wilkiem Młynarzem pod\n"
            "mieyskim y Małżonką iego ato ratione potrącenia kłębkami dziecięcia\n"
            "Aktorowego od ktorego potrącenia dziecię Chore. Sąd między Stronami\n"
            "przesłuchawszy Sprawy y wyrozumiawszy z Ich mow ze Strony Aktorow\n"
            "mowi iako dziecię lubo było Chore przedtym może było cztery niedziel po\n"
            "tych Czterech ale przyszło do Zdrowia. Strona zas pozwana powia\n"
            "da ie Chore było iako y do tych Chore Więc Sąd nakazuie aby Aktor\n"
            "z swą Małżonką Stawili Swiadectwo iako przed tym potrąceniem kłę\n"
            "bkowym to dziecię Zdrowe było Ktore Swiadectwo aby stawili na Srodę bli\n"
            "sko przyszłą pozwany zas aby bez pozwu stanął pod temi termina\n"
            "mi a w tych dniach aby Contumacyą zniosł nim do Sprawy stanie\n"
            "aby uspokoił iako Stronę w Grzywnie tak y Sąd\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabina\n"
            "li Feria 6ta post Festum Sancti Martini 1734\n"
            "Przed tenże Urząd Osobiście Niewierny Abram Borwowicz [lub Torwowicz?] z Swoią Małżon\n"
            "ką Solennie się protestowali przeciw Ucciwey Sebastyjanowey Sowiney\n"
            "iż Małżonka protestantowa biorąc Oleiu kwaterkę upomnioney Zymu\n"
            "Marcina Zdybia między niemi stała się Sprzeczka ze Sowina mowi\n"
            "ła na protestantkę ze pułkwarty wzięłaś a Ona mowiła ze tylko kwater\n"
            "kę protestantka dała iey za kwaterkę w domu swym y Słowo od sło\n"
            "wa besztaiąc Sowina kwaterką protestanta uderzyła w Oko lewe do\n"
            "krwi przecięła we dwoch mieyscach wedle Oka w nos y w spodniej biła\n"
            "ktore pobicie stało się w domu protestantow\n\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem protestował się z Wielkim Zalem Sławetny Jo\n"
            "zef Latoszowicz przeciw Ucciwym Stanisławowi Kidackiemu y Adamo\n"
            "wi Possoniakowi ktorzy protestanta naszli w Sądowym domu to iest w Ra\n"
            "tuszu na Sąd zasiadaiącego bez dania Okazyi co się odezwał Sław\n"
            "Adam Possoniak przeciw protestantowi ze ia tobie nos utrę y na krew\n"
            "na stole porzucił"
        ),
    },
    {
        "nr_skanu": 727,
        "pagina": "fol. 356r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Mikołaj Grzymek / Mikołay Grzymek Szafarz], [Toruchowa wdowa / Toruchowey Wdowy], [Dawid Toruch / Dawid syn Toruchowey]",
        "kategoria": "Protestacja / Taksa targowa",
        "opis_pozycji": "Uroczyste otwarcie roku 1735 ('NOWY ROK TYSIĄCZNY SIEDMSETHNY TRZYDZIESZTY PIĄTY'): protestacja szafarza miejskiego Mikołaja Grzymka, który z trzema burmistrzami szukał koni na podwody z prowiantem do Opola u wdowy Toruchowej i został pobity kijem po głowie i oku przez jej syna Dawida; poniżej taksa cen zboża na targu śródpostnym 1735 r. (żyto 4 zł, pszenica ozima 7 zł 15 gr, jęczmień 3 zł 15 gr, tatarka 3 zł 15 gr, groch 4 zł 15 gr, owies 3 zł).",
        "kwoty": "ceny zboża: 4 zł, 7 zł 15 gr, 3 zł 15 gr, 4 zł 15 gr, 3 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "L: S: C:\n"
            "In Nomine Dni Amen\n"
            "NOWY ROK TISIĄCZNY SIEDMSETHNY TRZYDZIESZTY PIĄTY\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Fe\n"
            "ria Secunda ante Dominicam Passionis Proxima 1735 Anno\n"
            "Przed tymże Urzędem personaliter Stanąwszy Sław: Mikołay Grzymek\n"
            "Szafarz Mieyski przysięgły protestował się ktory przyszedłszy z trzema Burmistrza\n"
            "mi do Chałupy Toruchowey Wdowy Szukaiąc na podwodę Koni staro\n"
            "wono a pilno starali szukac koni y dobrych co Wiedząc Burmistrz\n"
            "ze koni u ludzi niemasz gdyz podwody z prowiantem do Opola po\n"
            "wysyłali a do tego choc by była iaka Szkapa to ledwo nogi włuczy\n"
            "gdysz potrawie chodzą w tey Chałupie koni nieznalezli tylko iednego\n"
            "konia Kulawego Syn Toruchowey imieniem Dawid począł besztac protestan\n"
            "ta ty psie Złodzieiu Slepaku czego mi po komorze Szukasz za ktore besztanie\n"
            "nie chciał go protestant rzepką zapaloną szturknąc ale nieszturknął ia\n"
            "ko wyznał w tym się przemawiaiąc kiyckiem uderzył protestanta dwa razy\n"
            "raz w Skronie na lewey Stronie a drugi raz w Oko lewe od ktorego udere\n"
            "nia pokazał Skronie Opuchłe y Oko sinie y krwią zaszłe nie tylko\n"
            "powieki ale y białek w Oku do połowy krwią zaszły na co ma Swiadectwo\n"
            "iako niewinnie taki Offianek Otrzymał\n\n"
            "Targ Srodopostny Każdego w Rodzaju Zboża Korzec miary Lubelskiey Żyto Ozimie y Jare\n"
            "w Jedney Cenie po Złotych Cztery Ozimia Pszenica Ozimia\n"
            "bardzo piękna po Złotych Siedm gr 15 Pszenica Jara piękna po Zło: ...\n"
            "Jęczmien po Złotych 3 gr 15 Tatarka po Złotych 3 gr 15 Grochu korze[c]\n"
            "po Złotych 4 gr 15 Owies po Zło: 3"
        ),
    },
    {
        "nr_skanu": 728,
        "pagina": "fol. 356v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Zygmunt Szmulowicz / Zyndel Szmulowicz?], [Szmul Zaimowicz / Szmul Zaimowicz], [Leja Tobiaszówna / Leja Tobiaszowna], [Kisiel Lewkowicz / Kissiel Lewkowicz], [Ryfka Dawidowiczówna / Rywka Dawidowiczowna], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Szymon Marszałek / Szymon Marszałek], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika], [Anna Jasiewiczówna / Anna Jasiewiczowna], [Marcinowa Cwiekowa / Marcinowa Cwiekowa], [Kazimierz Słomkowski / Kazimirz Słomkowski]",
        "kategoria": "Intromisja / Protestacja",
        "opis_pozycji": "Intromisja pustego placu i spalonego domu quondam Żmiendzińskiego z dwoma murowanymi piwnicami, sprzedanego przez Żyda Zyndla/Zygmunta Szmulowicza (z plenipotencją od ojca Szmula) i Leję Tobiaszównę małżonkom Kisielowi Lewkowiczowi i Ryfce Dawidowiczównie za 470 zł (obecni Wawrzyniec Pilaszkiewicz wójt, Szymon Marszałek burmistrz, Franciszek Kosiołto ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski); poniżej protestacja Anny Jasiewiczówny przeciw Marcinowej Cwiekowej o pobicie ożogiem/pociaskiem i podrapanie (świadkiem Kazimierz Słomkowski).",
        "kwoty": "470 zł (plac z murowanymi piwnicami)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras\n"
            "nicensi Feria Quarta ante Dominicam Palmarum Proxima\n"
            "1735 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Zyndel Szmulo\n"
            "wicz maiąc Plenipotencyą od Oyca Swego Szmula Zaimowicza tudziesz\n"
            "Brata Swego y Siostr Ich maiąc plac pusty na ktorym placu zgo\n"
            "rzał Dom nazwany quondam Zmindziński. Tenze plac pomieniony\n"
            "Zyndel Szmulowicz y Leja Tobiaszowna Małżonkowie przedali nie\n"
            "wiernemu Kissielowi Lewkowiczowi y Rywce Dawidowiczownie Małżon\n"
            "kom y Ich Sukcessorom za Summę Złotych Czterysta Siedmdziesiąt\n"
            "excepuiąc Koszta Czasy Wiecznemi y do Wolney Intromissyi przypu\n"
            "scili na ktorey Intromissyi byli Sławetni Mężowie Wawrzyniec\n"
            "Pilaszkiewicz Wuyt Krassnicki Szymon Marszałek Burmistrz\n"
            "Franciszek Kosiolto Ławnik, Andrzey Sadowski Pisarz kto\n"
            "rzy z szedszy na pomieniony plac ze Wszystkiemi należytościami y\n"
            "piwnicami dwiema murowanemi Według Prawa Maydeburskiego\n"
            "po trzy kroc Obwoławszy przez Opatrznego Andrzeia Gawlika\n"
            "Sługę Mieyskiego pod Zieloną ruzgą Oddali Quod Actis prae\n"
            "sentibus Connotatum\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali Ju\n"
            "rato Crasnicensi Feria Tertia ante Dominicam\n"
            "Paschae 1735 Anno\n"
            "Przed tenże Urząd Woytowski y Ławniczny przysięgły Kras: personalite[r]\n"
            "Stanąwszy Anna Jasiewiczowna dziewka z Wielkim Zalem y pła\n"
            "czem Zali się na Ucciwą Marcinową Cwiekową ktora nie uważa\n"
            "iąc na Boiazn Bożą y miłosc blizniego bez dania Okazyi będ[ąc]\n"
            "do tego obductantce za zasługę winną, ktorey się nieupominała w[e]\n"
            "dług ciężkosci iey, tylko o iedną Wodę Chałas uczyniwszy podpita\n"
            "będąc teyże wyżey pomienioney Jasiewiczownie takowe zadała razy na\n"
            "przod na głowie raz Uderzony pociaskiem Od ktorego uderzenia guz na\n"
            "głowie drugi raz Uderzony na łopatce lewey Item na ręce lewey razow trzy\n"
            "ieden na palcu Srednim Skura zbita zkrwawiona za piersi miało dwa\n"
            "sinie y krwią zaszłych od ktorego pobicia ręka duzo napuchła y Chust[y]\n"
            "na głowie pokrwawioną pokazała przy ktorym pobiciu byli Bracia\n"
            "Kazimirz Słomkowski"
        ),
    },
    {
        "nr_skanu": 729,
        "pagina": "fol. 357r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Stanisław Mendalka / Stanisław Mendalka], [Franciszek Poskowicz / Franciszkowi Poskowiczowi], [Wojciech Poskowicz / Synowi iego Woyciechowi]",
        "kategoria": "Taksa targowa / Protestacja",
        "opis_pozycji": "Notowanie cen zboża na targu świątecznym 1735 r. (pszenica ozima 8 zł, jara 6–7 zł, żyto 4 zł 20 gr, jęczmień 4 zł, tatarka 4 zł 10 gr, owies 3 zł 10 gr); protestacja Stanisława Mendalki przeciw Franciszkowi Poskowiczowi i synowi jego Wojciechowi o ciężkie pobicie po jarmarku (podbite oczy, zdarty nos, poszarpana czupryna i sukmana); na dole druga taksa cen zboża po św. Janie dnia 10 lipca 1735 r. (żyto 4 zł 20 gr, pszenica ozima 8 zł, jara 6 zł 15 gr, jęczmień 4 zł, tatarka 4 zł, owies 3 zł 10 gr).",
        "kwoty": "ceny zboża (1735 r.): 8 zł, 6–7 zł, 4 zł 20 gr, 4 zł, 4 zł 10 gr, 3 zł 10 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Targ Swiąteczny w Tymże Roku 1735 Pszenica Ozimia po Złotych [8]\n"
            "więc bardzo piękna, Pszenica Jara po Złotych Szesciu y Siedmiu\n"
            "dy piękna Zyto Ozimie y Jare w Jedney Cenie po Złotych Cz[terech]\n"
            "y gr Dwadziescia Jęczmień po Złotych Cztery, Tatarka po Złotych\n"
            "Cztery y gr 10, Grochu na targu niebyło, Owies po Złotych Trzy gr 10\n\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi post Festum\n"
            "Visitationis Beatissimae Virginis Mariae Proxima 1735to\n"
            "Przed tymże Urzędem personaliter Stanąwszy Ucciwy Stanisław\n"
            "Mendalka Z wielkim Zalem Solennie się protestował przeciw Ucci\n"
            "wemu Franciszkowi Poskowiczowi y Synowi iego Woyciechowi Ktorzy\n"
            "Zapomniawszy boiazni Bozey y miłosci blizniego tylko co przy\n"
            "szedłszy protestant po rzeczy ktore na Jarmarku nakupił bez da\n"
            "nia Okazyi protestantowi takowe razy zadali Oczy Obiedwie\n"
            "y pod Oczami popodbijali ktore Sinie napuchłe y Krwią Zaszłe\n"
            "Nos z skury zdrapany u duzo uderzony od ktorego Uderzenia u\n"
            "li bicia krew toczył, iagoda lewa spuchła y krwią zaszła za\n"
            "czuprynę włuczyli y sukmanę włucząc po ziemi skalali na co\n"
            "protestant Swiadectwo ma iako niewinnie zbity\n\n"
            "Targ po Swiętym Janie Dnia 10 Lipca\n"
            "Zyto Ozimie y Jare po Zło: 4 gr 20\n"
            "Pszenica Ozimia piękna po Zło: 8\n"
            "Pszenica Jara piękna po Zło: 6 gr 15\n"
            "Jęczmień po – – – Zło 4\n"
            "Tatarka po – – – Zło 4\n"
            "Owies po – – – Zło 3 gr 10\n"
            "Grochu na targu niebyło"
        ),
    },
    {
        "nr_skanu": 730,
        "pagina": "fol. 357v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Maryasz Wójtowicz / Maryaszowi Wuyłowiczowi?], [Paweł Kowalczyk / Pawła Kowalczyka], [Jan Kowal / Janowi Kowalowi], [Dominik Młynarczyk / Dominik Młynarczyk], [Jan Jazdzyk / Janowi Jazdzykowi], [Mikołaj Okuń / Mikołaiem Okuniem], [Toruchowa wdowa / Toruchowey Wdowy], [Dawid Toruch / Dawida Toruchowicza]",
        "kategoria": "Obdukcja / Protestacja / Rozporządzenie",
        "opis_pozycji": "Obdukcja pobitego Maryasza Wójtowicza (czeladnika? Pawła Kowalczyka — z raną na lewej ręce, zadanej przez Jana Kowala); protestacja Dominika Młynarczyka przeciw Janowi Jazdzykowi o zajęcie i zabicie jednego z dwóch prosiąt oraz pobicie kłonicą w głowę, gdy przyszedł z deputowanym ławnikiem Mikołajem Okuniem i sługą miejskim odebrać prosię; pomiar placu przy drodze publicznej przy Bramie Lubelskiej na instancję wdowy Toruchowej i jej syna Dawida Toruchowicza przez urząd radziecki i deputata Mikołaja Okunia (16 łokci wzdłuż, 12 łokci wszerz).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari Feria Secunda\n"
            "ante Festum Mariae Magdalenae Proxima 1735 Anno\n"
            "Przed tenże Urząd Radziecki przysięgły Krasnicki będąc przysłanych dwuch\n"
            "ludzi pracowitych Maryasza Kozę [lub ...?] do rady dwojga bydła zagradzonych\n"
            "Maryaszowi Wuyłowiczowi [lub Woytowiczowi?] Szragiego Pawła Kowalczyka do Obdukcyi zna\n"
            "kami ktory takowe pokazał razy naprzod na łbie prawym raz po\n"
            "kty gdyz już piąty dzień iak był pobity ręka lewa we trzech miey\n"
            "scach od pięsci wszerz y wzdłusz na dwa Członki w przegubienie rę\n"
            "ki od łokcia do Łokcia na trzy Członki wszerz y w kłębie pod\n"
            "ramieniem na członkow dwa wszerz y wzdłusz te razy były na\n"
            "ręce sinie y krwią zaszłe ktoremu pobiciu daie Winę Jano\n"
            "wi Kowalowi o tenże y na kark utyskował\n\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Dominik\n"
            "Młynarczyk z Wielkim Zalem Solennie się protestował przeciw\n"
            "Janowi Jazdzykowi ktory protestantowi złapawszy zabłąkanych pro\n"
            "siąt dwoie kupnych nikomu się nie opowiedziawszy ani znac da\n"
            "wszy iedno z nich zabił y ziadł iako swoie własne po drugie pro\n"
            "się tenze protestant poszedłszy z Sław: Mikołaiem Okuniem Ła\n"
            "wnikiem z Urzędu Deputowanym tegosz prosięcia wydac niechciał\n"
            "iescze kłonicą z temi słowy zbesztawszy tak protestanta iak\n"
            "Sługę Mieyskiego wgłowę protestanta uderzył o co się protestant\n"
            "y powtornie protestuie ze za swą pracę był uderzony y temi sło\n"
            "wy nakarmiony\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Ter\n"
            "tia ante Festum Sanctae Mariae Magdalenae 1735\n"
            "Na Instancyą Toruchowey Wdowy y Syna iey Dawida Torucho\n"
            "wicza Kondescendował Urząd Radziecki y do siebie przybranego\n"
            "Sław: Mikołaia Okunia Deputata Naywyższych Sądow Trybunału\n"
            "Zamoyskiego na Wymierzenie Placu Wedle drogi publiczney przy\n"
            "Bramie Lubelskiey Ktorego Placu wymierzono łokci Szesna\n"
            "scie po drogę publiczną Ktorey iest łokci wszerz Dwanascie\n"
            "co się to za Naszego Rządu działo ze droga wąska była ale"
        ),
    },
    {
        "nr_skanu": 731,
        "pagina": "fol. 358r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Toruchowa wdowa / Toruchowey Wdowy], [Bartłomiej Kędziora / Bartłomiey Kędziora], [Szymon Czyżykowicz / Szymonowi Winiarzowi Leybusia Czyżykowicza], [Lejbuś Czyżykowicz / Leybus], [Wojciech Rogulski / Woyciechem Rogulskim], [Jan Morel / Janem Morelem], [Józef Jazdzyk / Jozefa Jazdzyka], [Szymon Marszałek / Szymon Marszałek], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Paweł Kudrel / Pawłowi Kudrelowi]",
        "kategoria": "Rozporządzenie / Protestacja / Wizja",
        "opis_pozycji": "Dokończenie pomiaru placów przy Bramie Lubelskiej (od placu Śmigielskiego 21 i 22 łokcie); protestacja Bartłomieja Kędziory z kunsztu ciesielskiego przeciw winiarzowi Szymonowi u Lejbusia Czyżykowicza o zniewagi i zasadzenie się z siekierą w winiarni (w obecności starszego mistrza Wojciecha Rogulskiego i Jana Morela); wizja skradzionej w nocy i porżniętej kapusty Józefa Jazdzyka przez Pawła Kudrela i jego żonę (oglądali Szymon Marszałek, Józef Latoszowicz, Andrzej Sadowski).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "według rozkazu Panskiego drogi się przyczyniono łokci Cztery a\n"
            "mięto teyże pomienioney Toruchowey Wdowy y Smigielskiego po ło\n"
            "kci dwa gdyz na ten Czas puste były. Za ktorym zamysłem d[la]\n"
            "lepszego dokumentu Wymierzano inne place Uliczne i są łokci\n"
            "Wszerz od placu Smigielskiego łokciem iednym gdyz ich tylko p[o]\n"
            "łokci Nro 21 a Smigielskiego placu łokci Nro 22\n\n"
            "Actum Crasnicij Coram Officio Consulari in Crastino post\n"
            "Festum Sancti Laurentii Martiris Proxima 1735 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Bartłomiey Kędzio\n"
            "ra Konsztu Ciesielskiego Solennie się protestował przeciw Szymonowi\n"
            "Winiarzowi Leybusia Czyżykowicza ktory Zapomniawszy boiazni\n"
            "Bozey y miłosci blizniego protestanta po dwa razy ciężką konfu\n"
            "zyą nakarmił co już protestant pierwszą konfuzyą co się u Mary\n"
            "anki stało to był opuscil powtornie protestant będąc proszonym od swego\n"
            "Kollegi na Wudkę do Leybusia tenze Winiarz powtorną Okazyą dał\n"
            "protestantowi ze przyszedłszy do niego godząc mu pięścią do gęby y mowił te\n"
            "mi Słowy ty kpie atos teraz w moich rękach iest co Kollega iego\n"
            "tegosz protestanta dał znac y niedali bic protestanta potym poszedł\n"
            "do Winiarni tenze Winiarz y wziąwszy siekierę y zasadził z siekierą\n"
            "na protestanta co Obaczywszy iego Gospodarz Leybus przestrzegł pro\n"
            "testanta. Co protestant powtore się protestował ze iako pierwszą konfuzyą\n"
            "z Opowiedzią Burmistrzowską zanosł y niechciał się mscic za pierwszą\n"
            "konfuzyą y powtorną ale prawem chce dokonywać. Ktory to protestant z\n"
            "Ucciwym Woyciechem Rogulskim Magistrem tegosz Konsztu Obesłali Szy\n"
            "mona Winiarza Sławetnym Janem Morelem w tym ze On z iakiey Oka\n"
            "zyi po dwa razy konfuzyą karmi y z siekierą się zasadza co On na to\n"
            "taką Odpowiedz dał\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 5ta post Festum\n"
            "Sancti Bartholomaei Apostoli Proxima 1735to Anno\n"
            "Visia Kapusty kradzionym sposobem y nocnym powyżynaney Sławetnego\n"
            "Jozefa Jazdzyka Ktorey kapusty narachowali Sław: Mężowie Szymon\n"
            "Marszałek B: K: Jozef Latoszowicz Ławnik Andrzey Sadowski Pi\n"
            "sarz niepogospodarsku liscie pozostawionych tylko Same głowy 50\n"
            "ktorey Szkodzie daie Winę Pawłowi Kudrelowi Co za iednym zawodem\n"
            "Oglądali pomienioni Mężowie kapustę Pawła Kudrela w polu zast[a]"
        ),
    },
    {
        "nr_skanu": 732,
        "pagina": "fol. 358v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Józef Jazdzyk / Jozefa Jazdzyka], [Paweł Kudrel / Pawłowey Kudrelowey], [Józef Godowski / Jozefa Godowskiego], [Józef Latoszowicz / Jozef Latoszowicz], [Wawrzyniec Jazdzyk / Wawrzynca Jazdzyka], [Maryasz Fruga / Maryasz Fruga], [Błażejowa Furmanowa / Błazeyowey Furmanowey], [Franciszek Kosiołta / Franciszek Kosiolto], [Jan Morel / Jan Morel], [Jan Fijałkowski / Jan Fijałkowicz], [Balcer Racimiński / Balcer Raciminski], [Szymon Marszałek / Szymon Marszałek], [Andrzej Sadowski / A. Sadowski]",
        "kategoria": "Wizja",
        "opis_pozycji": "Dokończenie wizji skradzionej kapusty Józefa Jazdzyka (znalezienie kapusty w komorze Pawłowej Kudrelowej przez wójta przedmiejskiego z Leśnej i sprzedaż Żydom na rynku); wizja prosa Józefa Godowskiego (16 snopków zmłóconych przez dziewczynę Wawrzyńca Jazdzyka); wizja żyta spaśnego świniami Maryasza Frugi (43 snopki, wina Błażejowej Furmanowej, oglądali Franciszek Kosiołto i Jan Morel); wizja prosa Jana Fijałkowicza zgniecionego przez psa Balcera Racimińskiego (30 snopków, oglądali Szymon Marszałek, Franciszek Kosiołto, Andrzej Sadowski).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "datą to w iego kapuscie tylko głowek Szesc y to dawno wyrznione po\n"
            "gospodarsku głąby przy Samey ziemi, ktorą to kapustę znaleziono u Jozefa\n"
            "Jazdzyka w komorze Pawłowey Kudrelowey trafunkiem Szukaiąc cią\n"
            "ży Wuyt przedmieyski z Leśny z Dwora Wyżnickiego na powinność\n"
            "Dworską do wyganiania przysłanym Co na rynku Swemi Oczami pomie\n"
            "niony Jozef Jazdzyki widział ze przedawała Kudrelowa Zydom\n"
            "y poznał ią ale czekał lepszego dokumentu\n\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi\n"
            "post Festum Sancti Aegidii 1735 Anno\n"
            "Visia prosa Sławetnego Jozefa Godowskiego ktore oglądał Sławe\n"
            "tny Jozef Latoszowicz Ławnik y narachował snopkow 16 Omie\n"
            "tych y Omłoconych Ktorey Szkodzie daie Winę dziewczyny\n"
            "Wawrzynca Jazdzyka\n\n"
            "Actum Coram Officio Consulari Feria 2da\n"
            "ante Festum Nativitatis Beatissimae Virginis\n"
            "Mariae 1735to Anno\n"
            "Visia Żyta Swinmi Spasionego snopkow 43 na Niwce ktorą\n"
            "U: Maryasz Fruga zasiewa y to Zyto iego Ktorey Szkodzie daie\n"
            "Winę Ucciwey Błazeyowey Furmanowey Oglądali tę Szkodę\n"
            "w Zycie Sławetni Franciszek Kosiolto y Jan Morel\n\n"
            "Actum Coram Officio Consulari Feria 6ta\n"
            "post Festum Nativitatis Beatissimae\n"
            "Mariae Virginis 1735 Anno\n"
            "Visia prosa omiętego y Kijem wymluconego Snopow 30 kto\n"
            "rey szkodzie daie Winę Jan Fijałkowicz ze niekto inszy omłu\n"
            "cił to proso tylko Balcer Raciminski gdyz iego Sobaka w\n"
            "prosie leżąc zastała Małżonka Jana Fijałkowicza po ma\n"
            "łey chwili iadąc do Lasu Balcer Raciminski zawołał su\n"
            "ki, idąc Jan Fijałkowicz do prossa iako mu Zona dała znac\n"
            "z nim się potkawszy z Balcerem Raciminskim, począł on\n"
            "mu mowic zes mi tez niemogł co innego wyrygnąc azes mi proso\n"
            "wymlocił odpowiedział ze trzeba acz tam twoia sobaka\n"
            "robiła kiedy nie ty a Balcer Raciminski odpowiedział ze\n"
            "pytay ze się sobaki co tam robiła do tego prossa weszli Oglądali\n"
            "Sław: Szymon Marszałek B: Franciszek Kosiolto y A. Sadowski"
        ),
    },
    {
        "nr_skanu": 733,
        "pagina": "fol. 359r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Jan Fijałkowski / Janowi Fijałkowiczowi], [Balcer Racimiński / Balcerem Raciminskim], [Andrzej Boguta / Andrzeia Boguty], [Adamowa Skatczyna / Adamowa Skatczyna], [Józef Furman / Jozef Furman]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_pozycji": "Wyrok w sprawie Jana Fijałkowicza z Balcerem Racimińskim o 30 snopków prosa (przysięga aktora, nakaz zapłaty za proso i koszta, po 2 grzywny do kaplicy Różańcowej i sądowi, zakład 10 grzywien); poniżej początek inkwizycji kryminalnej z instancji Andrzeja Boguty przeciw komornikowi Józefowi Furmanowi (1. świadek Adamowa Skatczyna o przyjściu pijanego Furmana z żoną i awanturze o drwa i grzanie się przy piecu).",
        "kwoty": "2 grzywny (kaplicy), 2 grzywny (sądowi), 10 grzywien (zakład)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi\n"
            "post Festum Beatissimae Mariae Virginis Proxima 1735 An\n"
            "W sprawie y Akcyi między Ucciwym Janem Fijałkowiczem Aktorem\n"
            "a Pozwanym Balcerem Raciminskim ato ratione wymłucenia y omię\n"
            "cia prosa Aktorowego Snopkow 30, co Aktor daie Winę pozwa\n"
            "nemu w tym prossie ze niekto inny to proso wymłucił tylko On\n"
            "gdyż Sobakę pozwanego na tym prossie Małżonka Aktorowa za\n"
            "stała leżącą ktora to Sobaka za nikim nie chodziła choc by ią wa\n"
            "bił tylko za pozwanym gospodarzem nawet w ten czas kiedy ią zdybała Ma[ł]\n"
            "żonka Aktorowa w prossie leżącą to ią wabiła z sobą do domu\n"
            "a niechciała isc za nią Sąd między Stronami zwazywszy\n"
            "Sprawę y One zruynowawszy nakazuie widząc znaczną Szkodę\n"
            "Aktorowę a do tego zwazywszy ze ta sobaka za nikim chodzic nie\n"
            "chciała tylko za pozwanym Zaczym Sąd nakazuie Aktorowi\n"
            "aby się uderzył pięścią w piersi y te Słowa mowił iako ia niemam\n"
            "na nikogo innego porozumienia w tym prossie tylko na pozwanego\n"
            "ponieważ iego Sobaka na tym prossie leżała a nikogo innego nie\n"
            "zdybała Zona moia po Wykonaniu tego Juramentu ma Aktor isc\n"
            "na Więzienie z ktorego nie Wynidzie poko nie Odda pozwanemu\n"
            "za prosso y koszta prawne y omieszkanie Złotych do Kaplice Matki Naysw[ię]\n"
            "tszey Rozancowey Grzywien dwie Sądowi drugie dwie powysziu z wię\n"
            "zienia Aktorowi deprekacyą uczynic Vadia napotym ktoraby\n"
            "Strona Stronę w czym krzywdzic albo się mscic miała ta Strona\n"
            "ma dac Grzywien 10 per medium parti et Judicio y więzienia\n"
            "niedziel dwie za kłotką siedziec\n\n"
            "Actum Crasnicij Coram Officio Consulari In Vigilia\n"
            "Sancti Mathaei Apostoli Proxima 1735 Anno\n"
            "Na Instancyą Ucciwego Andrzeia Boguty Wysłuchana iest Inkwizy\n"
            "cya\n"
            "1mus Testis Ucciwa Adamowa Skatczyna Sub Juramento recognov[it]\n"
            "Ze przyszli Jozef Furman y Zona iego podpili z Miasta Moy Mąz wziął\n"
            "Jozefa za rękę y posadził go na przypiecku a on zawołał ide"
        ),
    },
    {
        "nr_skanu": 734,
        "pagina": "fol. 359v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Józef Furman / Jozef Furman], [Tomek Szewczyk / Tomek Szewczyk], [Augustynowa Zdybiowa / Augustynowa Zdybiowa], [Katarzyna Bogutówna / Katarzyny Corki Gospodarskiey]",
        "kategoria": "Inkwizycja",
        "opis_pozycji": "Dokończenie zeznań świadków w sprawie zabójstwa/śmierci gospodyni po pobiciu przez komornika Józefa Furmana: Adamowa Skatczyna (o bójce Józefa i jego żony z gospodarzem, córką gospodarską, gospodynią i Tomkiem Szewczykiem — gdy Józef rzucił gospodynią o ziemię, ta zawołała 'jużeś mię teraz zjadł, Bog ci zapłać komorniku') oraz 2. świadek Augustynowa Zdybiowa (o napastowaniu Katarzyny córki gospodarskiej i uderzeniu gospodyni o ziemię).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "nie boy się niebędziecie bić dopiero Ona przyszła wnet z komory gorzałki za na\n"
            "mi przygrywać mowiąc ze y moy Mąż przywiozł drwa niech sobie też\n"
            "zagrzeie wię[c] co iey Corka Gospodarska odpowiedziała ze iest ogien\n"
            "to sobie możesz przystawic zaraz zes się sprzeciwiła moia chocies\n"
            "mi się nie znała tosmy sobie drwa wozili Potym zagrzawszy sobie ieść\n"
            "poszła do komory y w komorze siedząc przeklinała Gospodarstwo mo\n"
            "wiąc boday 1000 ziedli co się na mnie namawiają ażebys mnie za\n"
            "bił Co ia wyszłam y rzekłam miła Jozefowa wdaye przecie poczekay\n"
            "aż nie zetniy az podziomy wszakże może z niczyiey namawiamy twe\n"
            "go Męża aby cię bił any wszystkich klinieć Jozefowa rzekła\n"
            "do swego Męża ta kurwa bestya coz to Ona chce umnic co mi\n"
            "ia odpowiedziała ty sama kurwo babo Jozef wyszedłszy chciał mię\n"
            "za łeb wziąc Gospodarz niedał potym się drugi raz porwał\n"
            "do mnie y wgębę mnie drasnął Tomek Szewczyk Obaczywszy nie\n"
            "dał mnie bic a Jozef cisnąwszy drewno Tomka uderzył wgębę\n"
            "y potym się za Czuprynę w tłuczyli w Izbie y na dworze ze dwor[u]\n"
            "przyszedłszy do Izby y zaparły się potym przyszedł do Izby chciał\n"
            "bic Corkę Gospodarską Gospodyni skoczywszy niedała iey bic\n"
            "a Jozef skoczywszy do Gospodyni pochwyciwszy za piersi ude\n"
            "rzył o ziemię potym skoczyłyśmy w 2 zdybiową y wzięłysmy\n"
            "ią z ziemi potym iakesmy zwiodły rzekła jużes mię teraz\n"
            "ziadł Bog ci zapłać komorniku za taką ucztę co w moiey\n"
            "pracy siedzisz a tak mię zponiewirałes a Wrescieśmy go\n"
            "z Izby wyphneli y zasunelismy\n\n"
            "2dus Swiadek Augustynowa Zdybiowa Sub Juramento pectorali\n"
            "recognovit że ia niebyłam z początku zkąd się Chałas stanął\n"
            "tylko przyszłam po kwartę mąki y tom wszedłszy do Izby widzia\n"
            "łam ze Jozef do Katarzyny Corki Gospodarskiey porywał się chcia[ł]\n"
            "ią bic a Matka skoczywszy z drewnem do Jozefa alem niewi\n"
            "działa aby go uderzyła a Jozef pochwyciwszy ią uderzył o zie\n"
            "mię potymesmy z ziemi podniosły z Skatczyną niesłyszałam aby"
        ),
    },
    {
        "nr_skanu": 735,
        "pagina": "fol. 360r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Andrzej Boguta / Andrzeiem Bogutą], [Józef Furman / Jozefem Furmanem]",
        "kategoria": "Dekret",
        "opis_pozycji": "Dokończenie zeznania Augustynowej Zdybiowej; wyrok w sprawie Andrzeja Boguty przeciw Józefowi Furmanowi i jego żonie o pobicie gospodyni, która po siedmiu dniach zmarła oskarżając Furmana: sąd uznał, że choć zmarła nosiła po pobiciu jeszcze pszenicę i żyto do młyna, to jednak winien jest Furman i jego żona za wywołanie burdy w cudzym domu, nakazując im zapłacić 10 zł na pogrzeb nieboszczki, 2 grzywny do kaplicy Różańcowej, 3 grzywny sądowi i 3 dni więzienia.",
        "kwoty": "10 zł (na pogrzeb), 2 grzywny (kaplicy), 3 grzywny (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "narzekała tylko siadła u pieca y czepiwszy się poszła do Chałupy\n"
            "cey nie wiadomam\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Andrzeiem Bogutą Aktorem\n"
            "a Pozwanym Ucciwym Jozefem Furmanem y Małżonką iego ato\n"
            "ratione Casusu przypadkowego ze pozwany z Małżonką swoią przyszl[i]\n"
            "z Miasta podpilemi y z nich się w Domu Aktorowym stanął w tako\n"
            "wym Chałasie według Inkwizycyi poprzysiężonych ze Małżonkę\n"
            "Aktorowę uderzył o ziemię ktory podnosząc z ziemi mowiła Nie\n"
            "boszka zes mnie komorniku ziadł iako y Nieboszka przed\n"
            "tym Aktem dzisieyszym na dni Siedm to iest 15 dnia sko\n"
            "nania narzekała y instygowała na pozwanego ze z iego Okazyi\n"
            "y rozbicia mnie o ziemię z tego Swiata muszę schodzic. W kto\n"
            "rym Chałasie był pozwany także pobity y o tym pobiciu zaraz\n"
            "tegosz dnia uskarzał się w ktorey sprawie będąc niedbałym czyli\n"
            "zuchwałym pozwany, ze do Statku albo do przeproszenia się\n"
            "nie był skłonnym słysząc dobrze o tym ze na iego Uderzeniu\n"
            "z tego Swiata będzie schodzic Achociaz był pozwany napo\n"
            "minanym aby tę sprawę przed Smiercią zagodził a o tym niedbał\n"
            "Sąd zwazywszy między Stronami Sprawę tudzież z Inkwizycyi wy\n"
            "rozumiawszy lubo w Inkwizycyi pokazało się ze Małżonkę pozwa\n"
            "nego uderzył pozwany uderzył iako y Sama na niego Insty\n"
            "gowała ale Sąd uważając ze żadna Smierc bez Okazyi niebywa\n"
            "a do tego ze Nieboszka po tym pobiciu we Młynie pszenicę ży\n"
            "to Sliwy dzwigała tego niewiedząc co za przyczyna Smierci iey była\n"
            "iednak Sąd Winnym Czyni pozwanego a naybarziey Małżon\n"
            "kę iego gdyz z niey ten Chałas stanął się za iey przeklectwo\n"
            "Gospodarstwo a nie w swoim Obrębie siedząc Co maią dac pozwany\n"
            "Aktorowi na pogrzeb Nieboszki Zło: 10 do Kaplice Nayswię\n"
            "tszey Matki Rozancowey Grzywien dwie nie Odpuszczonych y Sądo\n"
            "wi trzy Więzienia za kłotką dni trzy z ktorego nie Wynidzie po[ko]"
        ),
    },
    {
        "nr_skanu": 736,
        "pagina": "fol. 360v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Andrzej Boguta / Andrzey Boguta], [Józef Furman / Jozefa Furmana], [Mateusz Koszykowicz / Mathaeusza Koszykowicza], [Michał Grymuza / Michał Grymuza], [Stanisław Kidacki / Stanisław Kidacki], [Franciszek Poskowicz / Franciszkiem Poskowiczem]",
        "kategoria": "Kwitacja / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu i pisemna kwitacja Andrzeja Boguty (z znakiem krzyża), że otrzymał pełną satysfakcję od Józefa Furmana i zrzeka się dalszych pretensji; poniżej inkwizycja z instancji Mateusza Koszykowicza (świadek Michał Grymuza o napadzie Stanisława Kidackiego, który próbował wylać gorzałkę w oczy Koszykowiczowi, szarpał za kark i rwał dębowe drewno w sieni Franciszka Poskowicza) i początek dekretu między nimi.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "nie Odda tak Aktorowi iak y Grzywien Vadia zas na pozwanego zakła\n"
            "daią się gdzie by Jego kto usłyszał lub Małżonkę iego aby klęli albo\n"
            "mowili ze niewinnie płacili to dadzą tylo troie iak Aktorowi\n"
            "tak y Sądowi gdysz Bogu maią dziękować ze ich Sąd łaskawie\n"
            "pokarał\n\n"
            "Sub Eodem Actu\n"
            "Nizey napodpisie wyrażony czynię tym Skryptem moim iako\n"
            "już niemam żadney pretensyi do Jozefa Furmana y Małżon\n"
            "ki Jego gdysz mi się stało zadosyc według Dekretu wyżey\n"
            "wyrażonego Co się niepowinienem ani upominac mscic albo\n"
            "dzieci moie albo krewni moi ale iakom w zgodzie w miłosci\n"
            "blizniego żył z niemi tak y teraz do Woli Bozey życ Obie\n"
            "cuię Z ktorego to dosyć Uczynienia pomienionego Jozefa\n"
            "Furmana y Małżonkę Jego kwituię Na co iako pisac nie\n"
            "umiejętny Swą ręką własną kładę Znak Krzyża Swiętego\n"
            "Andrzey Boguta +\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta\n"
            "post Festum Sancti Mathaei Apostoli 1735 Anno\n"
            "Na Instancyą Ucciwego Mathaeusza Koszykowicza Wysłuchana\n"
            "iest Inkwizycyia Sław: Michał Grymuza bona Conscientia zez[nał]\n"
            "zem widział y słyszał ze Okazyą był Sław: Stanisław Kidac[ki]\n"
            "do zwadki naprzod mu mowił ze ia kiedy zechcę to tey spra\n"
            "wy żadney niedoydiesz u Magistratu z Grzymkowskim\n"
            "y tom widział ze mu chciał Oczy gorzałką zalac tylko\n"
            "się uchylił co go gorzałka nietrafiła potym wziął go za czupry\n"
            "nę y uderzył go raz za kark potym skoczywszy do sieni za\n"
            "węzem dębowym chciał go bic nim alesmy mu wydarl[i]\n"
            "Franciszkiem Poskowiczem y niedalismy go bic\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Mathaeuszem Koszykowicz[em]"
        ),
    },
    {
        "nr_skanu": 737,
        "pagina": "fol. 361r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Mateusz Koszykowicz / Mathaeuszem Koszykowiczem], [Stanisław Kidacki / Stanisławowi Kidackiemu], [Bartoszowa Mendalina / Bartoszowa Mendalina], [Walenty Tokarczyk / Walenty Tokarczyk], [Stanisław Mendalka / Stanisława Mendalkę], [Wojciechowa Tokarzowa / Woyciechową Tokarzową]",
        "kategoria": "Dekret / Protestacja / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu przeciw Stanisławowi Kidackiemu (1 grzywna Mateuszowi Koszykowiczowi, areszt do czasu zaspokojenia i przeprosiny); protestacja Bartoszowej Mendaliny przeciw zięciowi Walentemu Tokarczykowi o pobicie pięścią w głowę, podbite oko i pogróżki wobec szwagra Stanisława Mendalki (świadek Wojciechowa Tokarzowa, a poniżej początek zeznania Stanisławowej Kryckiej/Tokarzowej).",
        "kwoty": "1 grzywna",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Aktorem A Pozwanym Sław: Stanisławem Kidackim ato ratione uderzenia zo\n"
            "za kark y za Czuprynę targania Aktora tudziesz drewnem dębo\n"
            "wym chcenia bic tylko ludzie niedali bic a gdy byli oni Uprosili\n"
            "by się mogło było Aktorowi dostac. a bez dania Okazyi pozwany\n"
            "mu gdyż Aktor niemiał nic z pozwanym tylko z Grzymat[ow]\n"
            "wskim Sąd zwazywszy Kontrowersyje między Stronami tudziesz\n"
            "z Inkwizycyi wyrozumiawszy nakazuie pozwanemu aby dał za\n"
            "niewinną publikę uderzenie y targanie chcenia zalania oczow gorzałką\n"
            "lubo nietrafił z czego by mogła byc większa do bitwy Okazya\n"
            "gdyby był Oczy zalał lub komu innemu a niewinnie za co ma\n"
            "dac Aktorowi grzywnę iedną y Koszta prawne aby wrucił pora\n"
            "chowawszy sobie Aktor siłę wydał y na Więzienie ma isc y do\n"
            "tąd siedziec poko nie Uspokoi Aktora po wysciu z więzienia maią\n"
            "się Obiedwie Strony przeprosic Co się zaleca Ninieyszym Dekre\n"
            "tem aby się Aktor z ludzmi nie kłucił y do Kosztow nieprzy\n"
            "prowadzał tak siebie iako y ludzi\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da\n"
            "ante Festum Sancti Michaeli 1735 Anno\n"
            "Przed tymże Urzędem personaliter Stanąwszy Ucciwa Bartoszowa Menda\n"
            "lina z Wielkim Zalem y płaczem Solennie się protestowała y razy krwa\n"
            "we pokazała ktore razy zadał Walanty Tokarczyk Zięc Jey ta\n"
            "kowe naprzod Oko prawe sinie y krwią zaszłe, ręka prawa przedrapa\n"
            "na do krwi na lewey ręce w łokciu sinia barwa spuchła do krwi\n"
            "raz uderzony przebity od ktorego uderzenia krwawy fartuch prezento\n"
            "wała y na głowę utyskowała ze ią kilka razy wgłowę pięścią uderzył. Słow[y]\n"
            "nie Ucciwemi beształ. na Szwagra Swego Stanisława Mendalkę mowił\n"
            "ze niechay mi tylko przyjdzie to iako psa zabiję Co Protestantka Sław\n"
            "Woyciechową Tokarzową Oswiadczyła\n\n"
            "Na tey że Obductantki Instancyą Wysłuchana iest Inkwizycyia Sław Woycie\n"
            "chowa Tokarzowa zeznała zem przyszła iako do Sąsiady y słyszałam\n"
            "ze się powadzili Osery co pograbili Walka w tym chciał Walenty uderzy[c]\n"
            "Kozuch Szwagra Matka niechciała dac ia rozbraniaiąc chciała"
        ),
    },
    {
        "nr_skanu": 738,
        "pagina": "fol. 361v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Walenty Tokarczyk / Walenty], [Jan Jaganka / Jana Jaganki], [Marcin Łapka / Marcinowi Łapce], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Jan Jazdzyk / Jan Jazdzyk], [Wojciechowa Tokarzowa / Woyciechowa Tokarzowa], [Grzegorz Pilaszkiewicz / Grzegorzowi Pilaszkiewiczowi], [Elżbieta Chmarowiczowa / Elżbieta Chmarowiczowa], [Antoni Wilgocki / Antonim Wilgockim], [Katarzyna Pilaszkiewiczówna / Katarzyną Pilaszkiewiczowną], [Samuel Wierzbowski / Samuela Wierzbowskiego]",
        "kategoria": "Inkwizycja / Obdukcja / Wizja / Spór o dożywocie",
        "opis_pozycji": "Dokończenie zeznania Wojciechowej Tokarzowej; obdukcja Jana Jaganki ranionego kijem w głowę i lewą rękę na swoim polu przez Marcina Łapkę; wizja szkody 36 główek kapusty (oglądali Szymon Marszałek, Andrzej Zdybiowicz i Jan Jazdzyk — wina Wojciechowej Tokarzowej i konia Grzegorza Pilaszkiewicza); dramatyczna skarga chorej Elżbiety Chmarowiczowej przeciw Antoniemu Wilgockiemu i jej siostrzenicy Katarzynie Pilaszkiewiczównie o niewypłacanie dożywocia mimo dekretu z 1728 r. zatwierdzonego przez Samuela Wierzbowskiego (wzywa na przyjaciela Szymona Marszałka na wsparcie pogrzebowe).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Matkę uderzyć co zamiast Matki mnie w rękę uderzył aż mi wristka z ręki\n"
            "crwawnicie niewiem czemu ale już była Matka poranionona nime[m]\n"
            "przyszła iescze ich rozbraniaiąc sam się Oderwała o Matkę\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta ante Festum\n"
            "Sancti Michaeli Proxima 1735 Anno\n"
            "Obductio Ucciwego Jana Jaganki ktory takowe pokazał razy na rogu\n"
            "głowy raz Kijem przecięty na pułtora Członka do kosci ręka lewa także\n"
            "stłuczona napuchła ktoremu pobiciu y Skaleczeniu daie Winę Marci\n"
            "nowi Łapce ktorego Obductanta na iego Własnym polu okaleczył Szkod[ę]\n"
            "mu robiąc w Zycie Wołmi\n\n"
            "Sub Eodem Actu\n"
            "Visia Szkody w Kapuscie Ktorey głowek narochowali Sław Szymon Mar\n"
            "szałek Andrzey Zdybiowicz y Ucciwy Jan Jazdzyk trzydziesci y\n"
            "szesc ktoremu popasieniu Kapusty daie Winę Sław: Woyciechowa To[karzowa]\n"
            "nowa Sław: Grzegorzowi Pilaszkiewiczowi gdyz iego konie\n"
            "przy Kapuscie uwiązane zastała y zaięła była za ktore zaięcie\n"
            "ciężką konfuzyą Otrzymała y nakarmienie Diabłami\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "6ta post Festum Sancti Michaeli Proxima 1735\n"
            "Będąc w Cieszkiey Słabosci Zdrowia Ucciwa Elżbieta Chmaro\n"
            "wiczowa ktora prawie na smiertelney miawszy Dekret Forowany\n"
            "z Panem Antonim Wilgockim y Małżonką iego Katarzyną Pila\n"
            "szkiewiczowną siestrzenicą Nieboszczyka Męża Chmarowiczowey sub\n"
            "Actu Feria 6ta ante Dominicam Misericordiae Anni 1728 Re\n"
            "ką Wielmoznego JMci Pana Samuela Wierzbowskiego Ekonoma\n"
            "Generalnego Ordynacyi Zamoyskiey approbowanego. Według kto\n"
            "rego Dekretu żadney satysfakcyi nieotrzymała do tych Czas gdyz\n"
            "spokoynego dożywocia w Possessyi niemiała według naznaczonego Dekretu\n"
            "ani iey niechciała Pani Wilgocka zpłacic iako y teraz niemaiąc się Czym\n"
            "sustentowac w swoey Chorobie uprosiła sobie Sławetnego Szymona\n"
            "Marszałka za Przyiaciela ażeby Panią Wilgocką wyperswado"
        ),
    },
    {
        "nr_skanu": 739,
        "pagina": "fol. 362r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Szymon Marszałek / Szymonowi Marszałkowi], [Elżbieta Chmarowiczowa / Pani Chmarowiczowa], [Wilgocka / Pania Wilgocka], [Michał Szkutnik / Michał Szkutnik], [Mikołaj Grzymek / Mikołaiowi Grzymkowi], [Andrzej Skatka / Andrzey Skatka], [Andrzej Pionka / Andrzeiem Pionką], [Lejbuś Czyżykowicz / Leybusia Czyżykowicza], [Stanisław Wilk / Stanisław Młynarz], [Mikołaj Majka / Mikołay Majka], [Krzysztof Grzymek / Krzysztofa Grzymka]",
        "kategoria": "Dekret / Protestacja",
        "opis_pozycji": "Dokończenie sprawy Elżbiety Chmarowiczowej (urząd radziecki zezwala jej zastawić u Żyda lub katolika grunt siestrzenicowy na suplement i pogrzeb wobec oporu pani Wilgockiej); protestacja pracowitego Michała Szkutnika z robót ciesielskich przeciw Mikołajowi Grzymkowi i dwóm parobkom o pobicie; protestacja Andrzeja Skatki ze wsi Pasieki o bójkę w winiarni Lejbusia Czyżykowicza z młynarzem Stanisławem, cieślą, Andrzejem Pionką, Mikołajem Majką i Krzysztofem Grzymkiem.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wał aby iey dała na Supplement Oraz y na pogrzeb aby miała pieniądze de\n"
            "ponowane w Urzędnym Sekwestrze Co Pani Wilgocka takową replikę\n"
            "dała Panu Szymonowi Marszałkowi ze nic niedam ma krowy w U\n"
            "rzędowie Pani Chmarowiczowa niechay karę przyprowadzic y sprzeda to\n"
            "będzie miała napogrzeb ani też Grunt nie był zastawny y nie będzie\n"
            "zastawiony już Ona Sobie Odsiedziała. Co my Urząd Radziecki\n"
            "widząc Panią Wilgocką uporczywą nieczyniącą zadosyc Dekretowi\n"
            "approbowanemu Zezwalamy Gruntu Siestrzenicowego zastawic ażeby z tym\n"
            "Człowiekiem przyszli u ktorego zastawią ażeby przy Urzędzie te pie\n"
            "niądze brane były na ktore pieniądze Urzędna Karta będzie dana\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Feria 4ta post Festum Sancti Francisci Confessoris 1735\n"
            "Przed tenże Urząd personaliter Stanąwszy Pracowity Michał Szkutnik\n"
            "przychodzień na robotę Ciesielską Solennie się z Wielkim Zalem pro\n"
            "testował y swe razy botem pobite pokazał Oko sinie podbite krwią\n"
            "zaszłe ręka lewa we dwoch mieyscach stłuczona napuchła y krwią za\n"
            "szła palec sredni napuchły y członki dwa zbite twarz na lewey stro\n"
            "nie napuchła y krwią zbroczona z Nossa krew toczył y Wargi Obiedwie\n"
            "napuchły na bok lewy utyskował ktory powiadał tenże pomieniony\n"
            "Michał Szkutnik ze botem stłuczony y inne razy lubo nieznaczne\n"
            "utyskował Ktoremu pobiciu daie Winę Sławetnemu Mikołajowi\n"
            "Grzymkowi y 2 Parobkom iego przy ktorym Chałasie było tak\n"
            "Wielu ludzi to bicie widzących\n\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd przyiechawszy z drogi Pracowity Andrzey Skatka\n"
            "ze wsi Pasieki Solenną uczynił protestacyą Iż protestant przy\n"
            "szedłszy z Ucciwym Andrzeiem Pionką za dnia nikogo\n"
            "nie zastawszy u Leybusia Czyżykowicza w Winiarni Potym\n"
            "przyszedł Stanisław Młynarz z Zoną y z Człowiekiem nieznajomym\n"
            "ktory przyniosł kijow dwa z ktorym Młynarzem y z tymze\n"
            "Człowiekiem przyszedł Mikołay Majka z Zoną y poczęli się\n"
            "skarzyc przed protestantem na Krzysztofa Grzymka y Parobka\n"
            "Jego O co zwarywszy niewiem zkąd Okazya y niewiem"
        ),
    },
    {
        "nr_skanu": 740,
        "pagina": "fol. 362v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Andrzej Skatka / Andrzey Skatka], [Jan Jaganka / Janem Jaganką], [Marcin Łapka / Marcina Łapki], [Stanisław Kilianek / Stanisław Kilianek], [Franciszek Poskowicz / Franciszek Poskowicz], [Augustyn Piotrowczyk / Augustyn Piotrowczyk], [Kazimierz Łyszczak / Kazimirz Łyszczak], [Maryasz Łapka / Maryasz Łapka]",
        "kategoria": "Protestacja / Ugoda",
        "opis_pozycji": "Dokończenie protestacji Andrzeja Skatki o pobicie po ciemku w winiarni Lejbusia (gdy gospodarz zagasił ogień na kominie, młynarz wyzywał od złodziei i zarzucał cygaństwo u pana Majowskiego); ugoda (komplanacja) między Janem Jaganką zranionym kijem w głowę przez Marcina Łapkę a Maryaszem Łapką ręczącym za brata (komplanatorowie: Stanisław Kilianek, Franciszek Poskowicz, Augustyn Piotrowczyk, Kazimierz Łyszczak — zasądzono 4 zł 10 gr dla cyrulika i za cierpliwość, 20 snopków żyta, 1 grzywnę sądowi i 2 dni więzienia pod zakładem 10 grzywien).",
        "kwoty": "4 zł 10 gr, 1 grzywna (sądowi), 10 grzywien (wadium)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "na cos te kije przyniosł a tego niewiedząc czyli mieli iaką zaczepkę\n"
            "z Grzymkiem y te kije Odebrałem do siebie potym się Młynarz\n"
            "zwadził z Grzymkiem iak się prętko zwarłszy wydzierać mi\n"
            "chciał kije ktorych mu niepusciłem ze aż mnie wydziera\n"
            "iąc wepchnął za piec a potym iakogom mu niepuscił uło\n"
            "mał wierzchło bit pomacku w ktorym protestantowi razić\n"
            "dostał się Guz na lewey Stronie Głowy sini y przecięty do\n"
            "krwi y suchemi razy zbity ktory to Młynarz Wołał publiczne\n"
            "Słowa na pomienionego protestanta ty Złodzieiu zes się wdał\n"
            "daią Tokarzowskie pieniądze Złodzieiu publiczny y inne Słowa\n"
            "Cyganie cos kobylę wyszarbierował u Pana Majowskiego Co\n"
            "inne Słowa Wołali Młynarz z Szwagrem swym do ktorych\n"
            "Słow publicznych y nieucciwych nieczuię się na co ma Swiadectwo\n"
            "protestant iako w tym kłućbie się nie iest winnym gdysz\n"
            "go na Gospodzie naszli a do tego w ten czas naybarziey był\n"
            "bitym iak na Kuminie zagasił Ogien Gospodarz pomieniony\n"
            "Leybus\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta\n"
            "post Festum Sancti Francisci Confessoris 1735 An\n"
            "Stała się Komplanacya między Ucciwym Janem Jaganką Oka\n"
            "liczonym Kijem wgłowę od Marcina Łapki na ktorą Kompla\n"
            "nacyą zasiadali Ucciwi Mężowie z Strony Okaliczonego Stani\n"
            "sław Kilianek y Franciszek Poskowicz z Strony zas Ma[r]\n"
            "asza Łapki za brata Swego godząc Okaliczonego byli Au\n"
            "gustyn Piotrowczyk y Kazimirz Łyszak [Łyszczak?] ktorzy zgodzili\n"
            "się między sobą Cisz wyżey pomienioni Czterech Mężow aby\n"
            "dał Maryasz Łapka Okaliczonemu Złotych 4 gr 10 za u\n"
            "pliwosc koszta prawne y Cyrulika Zyta Snopow 20 Sądow[i]\n"
            "Grzywnę iedną y Więzienia dwa dni siedziec na poty[m]\n"
            "zakłada się między Stronami Vadium ktoraby Strona Stro\n"
            "..."
        ),
    },
    {
        "nr_skanu": 741,
        "pagina": "fol. 363r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Augustyn Piotrowczyk / Augustyn Piotrowczyk], [Kazimierz Łyszczak / Kazimirz Łyszak], [Maryasz Łapka / Maryasz Łapka], [Andrzej Skatka / Andrzeia Skatki], [Wojciech Michoń / Woyciech Michon], [Krzysztof Grzymek / Krzysztof Grzymek], [Jakub Pasierb / Jakubowi Pasierbowi], [Szymon Winiarz / Szymon Winiarz], [Mikołaj Grzymek / Mikołay Grzymek], [Jakub Latoszowicz / Jakub Latoszowicz]",
        "kategoria": "Ugoda / Inkwizycja",
        "opis_pozycji": "Dokończenie ugody Jana Jaganki z Łapkami (podpisy komplanatorów Augustyna Piotrowczyka i Kazimierza Łyszczaka); zeznania świadków z instancji pracowitego Andrzeja Skatki o bójce w winiarni z młynarzem, cieślą, pasierbem Jakubem, Krzysztofem i Mikołajem Grzymkami oraz Szymonem winiarzem (1. świadek Wojciech Michoń — uderzony kijem w głowę przez Szymona winiarza; 2. świadek Jakub Latoszowicz ze wsi Pasieki).",
        "kwoty": "4 zł 10 gr, 20 snopków żyta",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "nie Okazyą dać miała ta Strona ma dac Grzywien 10 per medium\n"
            "parti et Judicio y więzienia tydzien za kłotką siedziec teraz\n"
            "Złotych Cztery y gr 10 deklaruie Oddac y Zyto w Niedzielę przy\n"
            "szłą Co z Strony Maryasza Łapki Komplanatorowie przyrzeczyli ia\n"
            "ko Odda Okaliczonemu na co iako pisac nieumieiętni Znak Krzyża\n"
            "Swiętego położyli\n"
            "Augustyn Piotrowczyk +\n"
            "Kazimirz Łyszak [Łyszczak?] +\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta post\n"
            "Festum Sancti Francisci Confessoris Proxima 1735 Anno\n"
            "Na Instancyą Pracowitego Andrzeia Skatki Wysłuchana iest Inkwizycyia\n"
            "1mus Testis Ucciwy Woyciech Michon tacto pectore recognovit Zem przyszto\n"
            "nas Czterech y siedzieliśmy przemawiał się Skatka z Wuycikiem Strony\n"
            "potym znowu przyszedł Krzysztof Grzymek z Parobkiem siedli Sobie ka\n"
            "zali dac Wudki Sobie co pijąc Wudkę przyszedł potym Ciesla z Młyna\n"
            "rzem y dwa kije przyniosł z sobą tenże Ciesla podpołką zakryte a Mły\n"
            "narz chodził po Izbie napaść dawał Skatce Skatka skoczywszy\n"
            "wydarł kije Ciesli y Pasierbowi Młynarzowemu Jakubowi wydarłem kopyse y wrzuci[ł]\n"
            "temo za piec, te kije trzymaiąc Skatka a Młynarz wierzchło urwać\n"
            "chciał złomać ale niemogł y uderzył sztorcem Grzymka a Jedrzey\n"
            "Skatka widząc ze uderzył Młynarz Grzymka chciał uderzyć z kija\n"
            "mi Młynarza iam skoczył do niego wydarłem mu kije y usnąłem\n"
            "pod ławę Co z tych kijow wziął ieden Ciesla a drugi Kij Pasierb na\n"
            "powtore wydarłem im Obiema te kije w tym razie mnie wydzierając\n"
            "uderzył mię kijem Szymon Winiarz wgłowę w tym razie na Chałas przy\n"
            "szedł Mikołay Grzymek a iam Wyszedł na Dwor z Skatką co się tar\n"
            "gował o drogę z Zydem com niewidział co się w Izbie działo gdysz\n"
            "się po Omackiem bili y tegom niewidział kto Skatkę uderzył\n\n"
            "2dus Testis Pracowity Jakub Latoszowicz ze Wsi Pasieki zem przyszedłszy\n"
            "do Leybusia y zdybałem Skatkę potym także Młynarz przyszedł z Zo\n"
            "ną y z Cieslą po małey chwili przyszedł Krzysztof Grzymek z Parobkiem"
        ),
    },
    {
        "nr_skanu": 742,
        "pagina": "fol. 363v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Jakub Latoszowicz / Jakub Latoszowicz], [Maryasz Fruga / Maryasz Fruga], [Jędrzej Skatka / Jędrzeiem Skatką], [Stanisław Wilczyński / Stanisławem Wilczynskim], [Mikołaj Grzymek / Mikołay Grzymek], [Krzysztof Grzymek / Krzysztofa Grzymka], [Wojciech Michoń / Woyciech Michon]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie zeznań (2. świadek Jakub Latoszowicz i 3. świadek Maryasz Fruga o bójce po omacku w winiarni i wyzwiskach młynarza pod adresem Pasieczan 'wy psy Pasieczanie złodzieie'); wyrok w sprawie Jędrzeja Skatki przeciw Stanisławowi Wilczyńskiemu (młynarzowi) i jego żonie o pobicie w winiarni: skazano pozwanych na 1 grzywnę za guz na głowie, koszta prawne, przeprosiny oraz dylację na Grzymków i parobka.",
        "kwoty": "1 grzywna",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "w tym rzekła Młynarka zes cie nas naszli y publikowali Krzysztofa Grzy[mka]\n"
            "y Parobka iego mowiąc zes my wprzod z iedney Gospody uszli a na drugiey z[a]\n"
            "sliscie nas z czego Chałas im przyszedł co wołała Młynarka na Grzy[m]\n"
            "ka ze cie Opłacamy z ludzkiey pracy żyjesz ani szarwarku robisz z...\n"
            "skoczyli do siebie y bili się między sobą pomacku iednak słyszałem\n"
            "trzuskało po kozuchu w Izbie a Skatka przy tym niebył gdyz się\n"
            "targował na Dworze z Zydem w drogę y tegom niewidział kto w tym\n"
            "Chałasie uderzył Skatkę przedtym\n\n"
            "3tius Testis Ucciwy Maryasz Fruga zeznał Zesmy siedzieli w domu Macie\n"
            "ia Latoszowicza w tym przyszedł Parobek Grzymkow podzcie bo biją Grzy[m]\n"
            "kow to poszedłem przyszedłszy zastałem przemawiających się na Dworze\n"
            "Skatkę z Majkiem Skatka mowił na Maika pamiętayże Miśku ze...\n"
            "swego Czasu dotarg y ścisnął palec na palec złożywszy ze ci dokażę\n"
            "potym wlazłem do Izby y Woyciech Michon mi powiada ze tu brat\n"
            "Skatka po małey chwili przyszedł Mikołay Grzymek do Ciesli [Młynarza]\n"
            "mowił na cos ty brata mego bił y złapał go za Czuprynę Młynar[z]\n"
            "ka skoczywszy uchwyciła Grzymka y na kupie się bili pomacku\n"
            "y tom słyszał co Michonek rzekł Chłopcy niepsuycie mu kozucha\n"
            "bo się mu zda na Zimę y słyszał co Młynarz Wołał na Grzymka\n"
            "zes sobie Woły kupił za ludzką pracę y niwy żyjesz y na Skatkę\n"
            "wołał wy psy Pasieczanie Złodzieie potym iako Zyd Oswicił przy\n"
            "szedł do mnie Maik y mowił na Skatkę ze go Talary skradzione\n"
            "badaią Com ia mu rzekł coc to potym kumie mowic albos tam przy tym\n"
            "był co mi odpowiedział ze chociazem niebył ale mi powiadano\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Pracowitym Jędrzeiem Skatką Aktorem\n"
            "Sprawy a Pozwanemi Ucciwym Stanisławem Wilczynskim y Małżon\n"
            "ką Jego ato ratione Chałasow poczynionych między sobą tudzie[sz]\n"
            "y pobicia w ktorym Chałasie nie będąc Winnym Aktor Chałasu\n"
            "nierobiąc z Pozwanemi iescze Czyniąc pokoy między niemi ia[ko]"
        ),
    },
    {
        "nr_skanu": 743,
        "pagina": "fol. 364r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Jędrzej Skatka / Skatce], [Stanisław Wilczyński / Stanisław Wilczynski], [Jakub Pasierb / Jakub Pasierb], [Maryasz Fruga / Maryasz Fruga], [Józef Jazdzyk / Jozefowi Jazdzykowi], [Wojciech Załaskowski / Woyciech Załaskowski], [Tomasz Młynarczyk / Tomaszowi Młynarczykowi]",
        "kategoria": "Dekret / Manifestacja / Protestacja",
        "opis_pozycji": "Dokończenie dekretu Jędrzeja Skatki przeciw Stanisławowi Wilczyńskiemu (1 grzywna za guz, koszta prawne, przeprosiny, prawo wywodu przeciw oskarżeniu o talary tokarzowskie oraz dylacja na Grzymków i pasierba Jakuba); manifestacja Maryasza Frugi przeciw Józefowi Jazdzykowi i zięciowi jego o niewydanie 43 snopków żyta mimo wyroku i dwóch pozwów; protestacja pijanego Wojciecha Załaskowskiego przeciw Tomaszowi Młynarczykowi o wyrwanie czupryny i 14 podrapań na szyi.",
        "kwoty": "1 grzywna, 43 snopki żyta",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "się w Inkwizycyi pokazało ze chcąc porozdziewac aby się niesni nie bili z ktoremi kijmi\n"
            "zwaney Strony przyszli Ciesla ze dwiema a Jakub Pasierb pozwanego z k[o]\n"
            "pysią z ktorych to kijow przyniesienia naybarziey Okazya urosła y p[o]\n"
            "bicie Sąd między Stronami Sprawy wyrozumiawszy y z Inkwizycyi pr[ze]\n"
            "słuchanych wyrozumiawszy Strużyrowawszy nakazuie aby Pozwany Akto[ro]\n"
            "wi za niewinny Guz na głowie a z Okazyi Ich gdyz Oni Chałas z[a]\n"
            "częli z Grzymkiem y Parobkiem iego a do tego ze samiż na Chałas\n"
            "kije poprzynosili y na swoię bidę y na ludzką Za ktory Guz maia\n"
            "dac Aktorowi Pozwani Grzywnę za cierpliwosc y Omieszkanie y ko\n"
            "szta prawne aby wrocili po Oddaniu Grzywny y kosztow prawnych aby\n"
            "przy ludziach wiary godnych przeprosili. Ratione zas zadania\n"
            "O talary Tokarzowskie y inne publiki wywoływanie na Aktora ma\n"
            "się Aktor wywodzic czyli słusznie czyli nie z ktorą to gotowoscią\n"
            "Wypisanym Odwiedzeniem się ma Wolne prawo do ktorego się ten\n"
            "należy ktory na niego Wołał. Z Grzymkami zas y Parobkiem\n"
            "ich daie dyllacyi do Jutra aby bez pozwow stawały Obiedwie Stro\n"
            "ny iako Ciesla tak y Grzymkowie z Parobkiem swym\n\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter Stanąwszy Ucciwy Maryasz Fruga\n"
            "Solennie manifestował się przeciw Sławetnemu Jozefowi Jazdzykowi\n"
            "y Zięciowi Jego Iż Zięc iego będąc przypozwany dwiema pozwami\n"
            "ani stawał tudziesz y Sławetny Jozef Jazdzyk przyrzekł Oddac Zyta\n"
            "Snopkow 43 według Vizyi Opisaney a do tych Czas iak Zyta nie\n"
            "Oddaią y za Pozwami niestawaią\n\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter Stanąwszy Ucciwy Woyciech Za\n"
            "łaskowski Solennie się protestował przeciw Ucciwemu Tomaszowi Mły\n"
            "narczykowi ktory protestanta duzo podpitego bez dania Okazyi Czupryn[y]"
        ),
    },
    {
        "nr_skanu": 744,
        "pagina": "fol. 364v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Wojciech Załaskowski / Woyciech Załaskowski], [Franciszek Kosiołta / Franciszkiem Kosioltem], [Wojciech Żakowski / Woyciechem Zakowskim]",
        "kategoria": "Protestacja / Dekret / Obdukcja",
        "opis_pozycji": "Dokończenie protestacji Wojciecha Załaskowskiego; wyrok w sprawie między kowalami Franciszkiem Kosiołtem a Wojciechem Żakowskim o rozbicie i kucie bez węgla za podkowy oraz pracę pod wartą dla żołnierzy (zasądzono 3 zł natychmiast, wyjaśniając, że żołnierzowi nie można było odmawiać, gdy trudno było o kowali); poniżej obopólna obdukcja po bójce tychże kowali: Wojciecha Żakowskiego (rana od młotka przy prawym uchu i na prawym ramieniu) oraz Franciszka Kosiołty (przecięta lewa brew i spuchnięte oko, bity kolanami i nogami, urwany kołton).",
        "kwoty": "3 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wyrwał wirzchu głowy y szyję zdrapał ktorych drapow było więcey\n"
            "y mnieyszych 14 na co protestant ma Swiadectwo\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta\n"
            "ante Festum Sanctae Hedwigis 1735 Anno\n"
            "W sprawie y Akcyi między Sławetnym Franciszkiem Kosioltem Akto\n"
            "rem a Pozwanym Ucciwym Woyciechem Zakowskim ato ratione po\n"
            "działu talera bitego ktory wziął pozwany od Żołnierzow od robienia podkow y u[fo]\n"
            "low tudziesz y kowania Koni ktorego talera bitego pozwany Aktoro\n"
            "wi do tych Czas niedał Co Sąd zwazywszy między Stronami kon\n"
            "trowersyje nakazuie aby pozwany Oddał Aktorowi złotych trzy co\n"
            "instanti y przeprosili się publice przy Urzędzie ktoremi trzema Zło\n"
            "temi Aktor ma się Kontentowac gdyz iego naczyniem y przy iego węglach\n"
            "nierobili lubo powiada Aktor ze sam konie pokował gdyz około\n"
            "kowania praca Wielka y niebezpieczna Co zas Strona Aktorowa powia\n"
            "da ze podwartę kazał go wziąc pozwany y pod Wartą robic musiał\n"
            "z czego Sąd wymawia pozwanego ze Żołnierzowi niepotrzeba rozkazy\n"
            "wać kiedy na ten czas trudno było o Kowalow\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da\n"
            "Sancti Lucae Euangelistae Proxima 1735 Anno\n"
            "Obductio Ucciwego Woyciecha Zakowskiego Kowala ktory takowe ra[ny]\n"
            "na prawey Stronie przy uchu prawym raz Młotem przecięty rany wzdłusz\n"
            "na pułtora Członka na prawym ramieniu raz także młotem uderzony\n"
            "krwią zaszły na pułtora Członka wzdłusz y za włosy był targany kto\n"
            "remu pobiciu daie Winę Sławetnemu Franciszkowi Kosioltowi Kowalowi\n"
            "ktory Obductant pokazał twarz Skrwawioną y Żupan krwią zbroczo[ny]\n\n"
            "Sub Eodem Actu\n"
            "Obductio Sławetnego Franciszka Kosiolta Kowala ktory pokazał rany\n"
            "naprzod brew lewa do krwi pod kłuką przecięta Oko lewe w koło y [po]\n"
            "ki y pod Okiem sinie napuchłe y krwią zaszłe y na boki y piersi Obduc[ent]\n"
            "utyskował ze Kolanami y nogami był bity ku ziemi kołton urwany\n"
            "prezentował Ktoremu pobiciu daie Winę Ucciwemu Woyciechowi Zakow\n"
            "skiemu na co Obductant ma Swiadectwo ze niepit z nim y z czego Okaz[ya]\n"
            "wszczęła się"
        ),
    },
    {
        "nr_skanu": 745,
        "pagina": "fol. 365r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Wojciech Kawka / Woyciech Kawka], [Stanisław Kilianek / Stanisławowi Kiliankowi], [Józef Zdyb / Jozef Zdyb], [Stanisław Rzadkowski / Stanisław Rzadkowski], [Jakubowa Zyskowa / Jakubowey Zyskowey], [Eliaszowa Jaśkowa / Eliaszowey Jaskowey], [Manes / Manes zięć]",
        "kategoria": "Protestacja / Rozliczenie długu",
        "opis_pozycji": "Protestacja Wojciecha Kawki przeciw Stanisławowi Kiliankowi i Józefowi Zdybowi o najście domu w jego nieobecności po rydel (leśny zabrał żydowskie/leśne futro i bił żonę protestanta, co widzieli m.in. Stanisław Rzadkowski); poniżej skomplikowane rozliczenie długów między sławetną Jakubową Zyskową a Żydówką Eliaszową Jaśkową i jej zięciem Manesem (matka pretenduje 5 zł 28 gr, zięć 18 zł za trunki i naczynia — 53 po 8 szelągów = 4 zł 21 gr 1 szeląg + 2 zł = 6 zł 21 gr 1 szel., sporu 11 zł 8 gr 2 szel., wobec 2 korcy żyta po 3 zł 15 gr).",
        "kwoty": "5 zł 28 gr, 18 zł, 3 zł 15 gr, 2 zł 13 gr, 4 zł 21 gr 1 szel., 6 zł 21 gr 1 szel., 11 zł 8 gr 2 szel., 9 zł, 15 gr, 24 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari\n"
            "ipso Festo Sancti Lucae Euangelistae 1735 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Woyciech Kawka Solen\n"
            "nie się protestował przeciw Ucciwemu Stanisławowi Kiliankowi ktory przy\n"
            "szedłszy w dom protestanta niezastawszy samego protestanta tylko Małżonkę\n"
            "iego upominali się o rydel ktory był przyniosł Jozef Zdyb y z Leśnym\n"
            "w dom protestanta, ten rydel schował protestant lubo nie iego gdyz mo\n"
            "wił protestant ze tym Czasem będę trzymał poki się moy niewynaydzie Ciż\n"
            "wyżey Wyrażeni widząc ze protestanta w domu niebyło kazali koniecznie\n"
            "aby rydel Oddała a Ona się Odmawiała ze iak ia mam dac rydel kiedy nie\n"
            "wiem gdzie go moy Mąż schował Oni nieczekając protestanta poko by z pola\n"
            "nieprzyszedł Małżonkę protestanta kazali pociągac Leśnemu co wziąwszy\n"
            "Leśny futro Małżonka niechciała puscie co w tym niezwłoczyli z po zie\n"
            "mi y Leśnemu kazał Kilianek bic ku ziemi od ktorego stłuczenia y pobicia Mał\n"
            "żonka protestantowa Chora leży na ktory Chałas y gwałt pozbiegali się tak\n"
            "Wielu ludzi na to zponiewiranie patrzących iako to Stanisław Rzadkowski\n"
            "y inni\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "4ta post Festum Sancti Lucae Euangelistae 1735\n"
            "W sprawie y Akcyi między Sławetną Jakubową Zyskową Aktorką a Pozwa\n"
            "nemi Niewierną Eliaszową Jaskową y Zięciem Jey ato ratione długow\n"
            "iak Matczynego tako y Zięciowego ktorego długu pozwani pretenduią so\n"
            "bie u Aktorki Naprzod Matka pretenduie sobie Zło: 5 gr 28 Item\n"
            "Zięc pretenduie sobie Złotych 18 Na ktore długi Aktorka przyzna\n"
            "ie naprzod Matce Złotych 3 gr 15 Sprzecznych zostaie się Zło 2 gr 13\n"
            "Manesowi Zięciowi pozwaney przyznaje Swego Własnego długu co od\n"
            "wtorka nabrała trunkiem naczynia 53 po Osm Szelągow iedno naczynie\n"
            "facit Zło 4 gr 21/1 Nieboszczykowskiego przyznanego przyznaie Zło 2\n"
            "facit przyznanego Złotych 6 gr 21/1 Zostaie się długu nieprzyzna\n"
            "nego Złotych 11 / 8 sz: 2 A Aktorka zas upomina się Manesowi za\n"
            "Korcy Żyta 2 po Złotych 3 gr 15 facit Zło: 9 do trzeciego Korca Zyta\n"
            "niedodanych gr 15. Według przyznania Aktorczynego należało by\n"
            "się dodac Manesowi iescze Aktorce do Zyta dwoch korcy y gr 15 wy\n"
            "trąciwszy dług gr 24 Sąd między Stronami Sprawy wyrozumiawszy na"
        ),
    },
    {
        "nr_skanu": 746,
        "pagina": "fol. 365v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Jakubowa Zyskowa / Zyskowa], [Eliaszowa Jaśkowa / Jaskowey], [Manes / Manes], [Wojciech Kawka / Woyciecha Kawki], [Stanisław Rzadkowski / Stanisław Rzadkowski], [Stanisław Kilianek / Stanisławem Kiliankiem], [Augustyn Piotrowczyk / Augustynem Piotrowczykiem], [Józef Zdyb / Jozef Zdyb]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu w sprawie Jakubowej Zyskowej z Eliaszową Jaśkową i Manesem (nakaz zapłaty 3 zł 15 gr matce, przysięga o 2 zł 13 gr, zapłata zięciowi 6 zł 21 gr po potrąceniu 15 gr do żyta, oraz przysięga Manesa w bożnicy na rodale o 11 zł; z adnotacją o ugodzeniu); zeznanie Stanisława Rzadkowskiego w sprawie Wojciecha Kawki przeciw Stanisławowi Kiliankowi i Augustynowi Piotrowczykowi o rydel przyniesiony przez Józefa Zdyba i wyrok nakazujący po 1 grzywnie stronie i sądowi.",
        "kwoty": "3 zł 15 gr, 2 zł 13 gr, 6 zł 21 gr, 11 zł, 1 grzywna stronie, 1 grzywna sądowi",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "kazuie aby Aktorka długu przyznanego Jaskowey Oddała Zło 3/15\n"
            "Sprzecznego długu ktorego iest złotych 2 gr 13 także aby Oddała Zło 1 gr 15\n"
            "unikaiąc Obrazy Bozkiey albo rykto z Obudwu Stron ... ... Zło: 6\n"
            "4 y gr 21 aby co instanti Oddała Aktorce pozwany Manesowi\n"
            "długu przyznanego zostaie z piętnastą gr do Zyta niedodanych Zło: 3/15\n"
            "Ktore aby Aktorka miała gotowe do Oddania w piątek da Bog przy\n"
            "szły Oraz y sprzecznych Zło: 11/8/2 ktore Manes naprzod ma przysiądz\n"
            "wtur z Zoną Swoią w Bożnicy na Rodale według rothy w Sadonie\n"
            "Opisaney iako słusznie y prawdziwie nabrał Nieboszczyk trunkiem ani\n"
            "tudzież Żyta Korcy dwoch y gr 15 nie Oddał także słusznie w swym dłu\n"
            "gu prawdziwym wyść Sub Eodem Actu Według Dekretu uspokoiła Zyskowa Jaskową\n\n"
            "Na instancyą Ucciwego Woyciecha Kawki wysłuchana iest Inkwizycyia\n"
            "Ucciwy Stanisław Rzadkowski zeznał zem na Chałas nierychło przyszedł\n"
            "tom widział ze ią na dworze szarpał alem niewidział aby ią bił to iak\n"
            "Matka przyszła Oną popuscil y pobiegła do sieni y zasunęła po\n"
            "tym puścic niechciała do sieni Lesnego\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Woyciechem Kawką y Małżonką Jego\n"
            "Aktorami a Pozwanemi Ucciwemi Stanisławem Kiliankiem y Augu\n"
            "stynem Piotrowczykiem ato ratione poszarpania Aktorki w domu\n"
            "Jey o rydel ktory przyniosł Ucciwy Jozef Zdyb y Oddał go Aktoro\n"
            "wi w domu iego po ktory rydel przyszedłszy pozwani z Leśnym w nie\n"
            "bytnosci samego Aktora ktorym się Aktorka wymawiała iako o\n"
            "nim niewie gdzie go iey mąż podział y kazała im zaczekac poko\n"
            "mąż nieprzyjdzie ktorego to Aktora nie czekawszy kazał Kilianek\n"
            "pociągać z czego się Chałas wszczął y poszarpanie Aktorki a do\n"
            "tego nie będąc zbiegłą Sąd między Stronami Sprawy wyrozumia\n"
            "wszy nakazuie pozwanym aby dali Aktorom za niewinne po\n"
            "szarpanie y Konfuzyą tudzież Omieszkanie y Koszta prawne\n"
            "Grzywnę iedną y ludzmi do siebie przybranemi w domu ich prze\n"
            "prosili Sądowi Grzywnę iedną maią dac co instanti Co zas wieczor\n"
            "by zasłużyli ktory dzień posiedzieć gdyż sąsiad na sąsiada\n"
            "nie powinien nachodzic y Chałasy czynic gdyż bron Boże y za"
        ),
    },
    {
        "nr_skanu": 747,
        "pagina": "fol. 366r",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Wojciech Kawka / Woyciech Kawka], [Stanisław Kidacki / Stanisław Kidacki], [Maryasz Joskowicz / Maryaszowi Joskowiczowi], [Sebastyanowa Bartoszkowa / Sebastyjanowey Bartoszkowey], [Kazimierz Tokarczyk / Kazimirz Tokarczyk], [Stanisław Decyk / Stanisław Decyk], [Antoni Jajczyk / Antoni Jayczyk]",
        "kategoria": "Dekret / Manifestacja / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu dla Wojciecha Kawki; pojednanie i kwitacja Stanisława Kidackiego z Maryaszem Joskowiczem (?); inkwizycja z instancji wdowy Sebastyanowej Bartoszkowej w sprawie wyznania przedśmiertnego jej męża Sebastyana Bartoszka o długach (1. świadek Kazimierz Tokarczyk — dopytywany o 13 zł długu u żony powiedział, że wziął krowę i spódnicę; 2. świadek Antoni Jajczyk — powiedział, że dług zapisany na rejestrze miejskim i u szafarza; 3. świadek Stanisław Decyk).",
        "kwoty": "13 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "mnieć będzie Chwała ze się y tak Obeszło bez większego Chałasu\n"
            "Rydel zas ieżeli pozna pozwany ma Odebrac iak swey Własny a\n"
            "Aktor prawego dochodzic\n\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter Stanąwszy Sławetny Stanisław Kidac\n"
            "ki Solennie się z Wielkim Zalem protestował przeciw Ucciwemu\n"
            "Maryaszowi Joskowiczowi [lub Jozefowiczowi?] iż On zapomniawszy boiazni Bozey y miło\n"
            "sci blizniego niewinnie protestanta do Prawa pociąga z Jego Omieszkan\n"
            "niem w robocie tudziesz y kosztów ktorego protestant według dekre\n"
            "tu naznaczonego uspokoił y publice przy ludziach wiary godnych\n"
            "przeprosił y ktoremu protestantowi przy tychże ludziach Wszystko co miał\n"
            "do protestanta darował\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta ante Festum\n"
            "Sancti Simonis et Judae Apostolorum 1735 Anno\n"
            "Na Instancyą Ucciwey Sebastyjanowey Bartoszkowey Wysłuchana iest Inkwizy\n"
            "cya tych ludzi ktorzy byli u Męża iey Nieboszczyka Chorującego y pytali ie\n"
            "gosz ieżeli by był winien żonie szapszyney y innym co Nieboszczyk takie sło\n"
            "wa mowił\n"
            "1mus Testis Ucciwy Kazimirz Tokarczyk Sub Juramento pectorali zeznał Iż przy\n"
            "szedłszy do Symy dla Nieboszczyka po piwo co mi Syma rzekła ze słyszę co Barto\n"
            "szek Chory przypomniy cie mu o moim długu spytałem się Nieboszczyka iak ztąd\n"
            "Odszedł Siłes to ty winien Symie gdyż Ona sobie zakłada długu Zło: 13\n"
            "wiedzie na co mi tak odpowiedział słyszał y te Słowa Stanisław Decyk ze ia\n"
            "iey niewinien nic ani nikomu wzięła w długu krowę potym wzięła za konia\n"
            "pieniądze ma także spódnicę samey niech ze sobie za Wszystko trzyma y w dro\n"
            "gę zezdziłem z nią\n"
            "2dus Testis Ucciwy Antoni Jayczyk także zeznał ze ia będąc u Nieboszczyka\n"
            "tegosz dnia wieczorem y pytałem się Nieboszczyka ieżeli by komu czego niewinien\n"
            "a On Odpowiedział zem niewinien a ieżeli bym był winien to na Mieyski potrzeb[ę]\n"
            "be ale o tym wiedzą Burmistrze y Szafarze Co przy nas Zona płacąc pytała się ieżeli czego nie\n"
            "winien y nam się kazała pytac zem niewinien y drugi raz mowił Nieboszczyk\n"
            "3tius Testis Ucciwy Stanisław Decyk Similia recognovit"
        ),
    },
    {
        "nr_skanu": 748,
        "pagina": "fol. 366v",
        "data_rok": "1735",
        "osoby_i_podmioty": "[Abroza Pinkwasowicz / Abroza Pinkwasowicz], [Jakub Troyczak / Jakub Troyczak], [Mosiek Markowicz / Moska Markowicza], [Szymonowa Podlasianka / Szymonowa Podlasianka], [Sebastyanówka / Sebastyjanowce], [Antoni Szulciński / Antoniemu Szulcinskiemu]",
        "kategoria": "Kwitacja / Taksa / Protestacja",
        "opis_pozycji": "Kwitacja Żyda Abrozy Pinkwasowicza z własnoręcznym podpisem hebrajskim na zakończenie rachunków za siano i owies od miasta i pospólstwa (od 8 października 1735 r.) z uwagą o 15 bitych talarach; taksa granatowego żupana ze spódnicy przerabianego zastawionego przez Jakuba Troyczaka u Mośka Markowicza (5 zł); protestacja Szymonowej Podlasianki przeciw Sebastyanówce i Antoniemu Szulcińskiemu o najście w jarmark św. Katarzyny 1735 r. przez trzech chłopów z Olbięcina, którzy wybili kijami szynkarkę i wypili półgarnca gorzałki nie płacąc za trunek.",
        "kwoty": "15 talarów bitych; 5 zł (taksa żupana)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Nizey napodpisie wyrażony ... ...\n"
            "Siana Sani dwoie y Owsa pułtora korca ... ...\n"
            "ktore Siano y Owies stała mi się Satysfakcya ... ...\n"
            "ta się Karta iako napotym wyszłesć winna ... ...\n"
            "ta Karta żadnego Valoru mieć niepowinna ... ...\n"
            "Wszystkim uspokoiony Na co się swą ręką własną podp[isał]\n"
            "iakomi nic nie Winno Miasto y Pospolstwo od Daty Ninieyszey\n"
            "od Dnia Ostatniego 8bris 1735 Roku SS Absobliwie na\n"
            "Krowa była dana na Pietnascie Talerow bitych Zadnego\n"
            "niepowinna mieć Die et Ano ut Supra Abroza Pinkwasowicz\n"
            "[podpis hebrajski: אברהם בן ... / Abroza Pinkwasowicz]\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda\n"
            "ante Festum Sancti Martini Episcopi 1735 Anno\n"
            "Taxa Zupana Granatowego z Spodnicy przerabianego na Zupan ten Zupan zastawił U\n"
            "cciwy Jakub Troyczak u Niewiernego Moska Markowicza ktory iest Otaxo\n"
            "wany Złotych pięc ten Zupan duzo skudłowany y przechodzony\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda\n"
            "ante Festum Sanctae Catharinae Virginis et Martiris\n"
            "1735 Anno\n"
            "Przed tymże Urzędem personaliter Stanąwszy Sławetny Szymonowa Podlasianka\n"
            "Krasnicka Solennie się z Wielkim Zalem protestowała przeciw Sebastyjanow\n"
            "ce y Antoniemu Szulcinskiemu ktorzy będąc w Jarmark w domu protestan\n"
            "tki piwo pili w tym przyszedł Człowiek z Olbięcina y zostawił sile w garcu\n"
            "piwa Co Oni te sile wzięli potym przyszedł Chłopczak na ktorego Oni\n"
            "mowili ze On te sile wziął protestantka na ich Słowa upominaiąc się\n"
            "Chłopczakowi o sile ktory się czuiąc ze niewziął protestantkę zbeształ\n"
            "słowy nieucciwemi w tym razie przyszło Chłopow trzech przy tym Chłopa\n"
            "ku poczęli Obstawać y protestantkę niewinnie pałkami stłukli Co widząc\n"
            "cisz Sami Suwka y Szulcinski bicie protestantki sam ze swych rąk\n"
            "Oddał Siłę Sebastyjan Suwka w tym Chałasie tak uciekła protestantka\n"
            "do kuchni y założyła się w kuchni, Od ktorego pobicia od Jarmarku\n"
            "aż do dzis dnia miała Oko lewe sinie y krwią zaszłe y na głowę utysko\n"
            "wała co ią kilka razy Chłopi pałkami uderzyli także y o to protestowała\n"
            "ze tey tak wielu ludzi za trunek niepopłacili co w tym Chałasie popili ... ...\n"
            "dziesi y dzbanek pułtoragarcowy gorzałki Chłopi wypili wywrocili y wy[la]\n"
            "li"
        ),
    },
    {
        "nr_skanu": 749,
        "pagina": "fol. 367r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Rochla Ozyjowa / Rochli Ozyjowey], [Józef Godowski / Jozef Godowski], [Kazimierz Barankowicz / Kazimirz Barankowicz], [Wojciech Chorąbała / Woyciecha Chorąbały], [Jan Michał Wronowski / Jana Michała Wronowskiego], [Antoni Janicki / Antoni Janicki], [Paweł Dworak / Paweł Dworak], [Stanisław Kilianek / Stanisław Kilianek], [Jan Rzepka / Jan Rzepka]",
        "kategoria": "Inkwizycja / Obdukcja / Ugoda",
        "opis_pozycji": "Inkwizycja z instancji Rochli Ozyjowej w sprawie kilimka i poduszek Cwiekowych (świadkowie Józef Godowski i Kazimierz Barankowicz — na górze karty z 1735 r.); poniżej powrót księgi do września 1736 r. ('in Crastino post Festum Sancti Mathaei 1736'): obdukcja pracowitego Wojciecha Chorąbały ze wsi Rzeczyca Ziemiańska, poddanego Jana Michała Wronowskiego stolnika wyszogrodzkiego, pobitego w Wyżnicy 16 X 1736 r. przez chłopów z Wyżnicy (zbite łopatki, bok lewy, ręka lewa z przeciętą skórą między palcami); poniżej początek ugody/komplanacji z udziałem Antoniego Janickiego, Pawła Dworaka, Stanisława Kilianka i Jana Rzepki.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Na Instancyą Niewierney Rochli Ozyjowey Wysłuchana iest Inkwizy[cya]\n"
            "ktorey iest tenor takowy\n"
            "1mus Testis Ucciwy Jozef Godowski zeznał zem widział w domu ...\n"
            "łóżko przykryte kilimkiem alem nieuważał iakie poduszki były y\n"
            "przed oknami tegom niewspominał aż przed Urzędem iakiego ...\n"
            "bał gdysz sobie tego nieuważałem y w niwczym miał raciom ...\n"
            "mówił zkąd by ten kilim wzięli na te słowa gęby ... ...\n"
            "2dus Testis Ucciwy Kazimirz Barankowicz zeznał ze przyszedł ...\n"
            "Kowala z ktorym y zgadalismy Strony Gruntu y spytał mnie\n"
            "kto kupił u Waszeci Ogrod iam odpowiedział ze Grzegorz ...\n"
            "On mi rzekł przynieś to On ma pieniądze a iam mu Odpowiedział\n"
            "mogł go Ogien poratowac iako słychać co wołał na niego Kazimirz\n"
            "Słomkowski ze poduszki ma Cwiekowskie y wołał na sumę kęp...\n"
            "ną z kąd wzięła tych poduszek Więcey niemowiłem z nim ani ...\n"
            "gdyszem nic niewidział u niego\n\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabba\n"
            "thi in Crastino post Festum Sancti Mathaei Apostoli\n"
            "1736 Anno\n"
            "Obductio pracowitego Woyciecha Chorąbały ze Wsi Rzeczyce Ziemian\n"
            "skiey poddanego Wielmożnego JMci Pana Michała Wronowskiego\n"
            "Stolnika Wyszogrodzkiego ktory Obductant będąc pobitym w Wyżni[cy]\n"
            "niedzielony Dnia 16 9bris w Roku Ninieyszym 1736tym tako\n"
            "we razy pokazał Naprzod Łopatka prawa do połowy zbita sin[a]\n"
            "napuchła, Lewa Łopatka Wszystka Zbita y duzo napuchła\n"
            "y krwią zaszła. Bok lewy sini y napuchły, Ręka lewa sina\n"
            "spuchła y krwią zaszła od Ramienia az do pięsci rana prawa\n"
            "lewa między pięścią a między łokciem w skurę przecięta ktory\n"
            "Obducent daie Winę Chłopom Wyżnickim\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Secunda ante Festum Sancti Michaelis 1736\n"
            "Przed tenże Urząd personaliter Stanąwszy komplanatorowie Ucciwi\n"
            "Antoni Janicki y Ucciwy Paweł Dworak\n"
            "Stanisław Kilianek y Jan Rzepka"
        ),
    },
    {
        "nr_skanu": 750,
        "pagina": "fol. 367v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Antoni Jajczyk / Antoniego Jayczyka], [Jakub Młynarz Grzebienny / Jakuba Młynarza Grzebiennego], [Antoni Janicki / Antoni Janicki], [Paweł Dworak / Paweł Dworak], [Stanisław Kilianek / Stanisław Kilianek], [Jan Rzepka / Jan Rzepka], [Paweł Kudrel / Pawłowi Kudrelowi], [Łukasz Wójcik / Łukasza Wuycika], [Krzysztofowa Barankowiczowa / Krzysztofową Barankowiczową Wdową], [Janowa Garczyńska / Janową Garczynską]",
        "kategoria": "Ugoda / Wizja / Spór sądowy",
        "opis_pozycji": "Dokończenie komplanacji: koń ogierowy Jakuba Młynarza Grzebiennego skaleczył Antoniego Jajczyka — komplanatorowie (Antoni Janicki, Paweł Dworak, Stanisław Kilianek, Jan Rzepka — znaki krzyża) nakazali młynarzowi zapłacić 11 zł cyrulikowi za wyleczenie nogi, aby Jajczyk kulawym nie był; wizja szkody w marchwi (półtora ćwierci) u Pawła Kudrela, którego żona zajęła dwie świnie Łukasza Wójcika i połamała im tylne nogi (stara świnia 5 zł, młoda 2 zł 15 gr); początek sprawy wdowy Krzysztofowej Barankowiczowej przeciw Janowej Garczyńskiej o zabranie chust i pończoch.",
        "kwoty": "11 zł (dla cyrulika), 5 zł (stara świnia), 2 zł 15 gr (młoda świnia)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Cisz Wyżey pomienioni będące na Ugodzie Strony ... ... ...\n"
            "wego Antoniego Jayczyka ktorego Skaleczył Kon Ogier Ucci\n"
            "wego Jakuba Młynarza Grzebiennego za ktore Skaleczenie Ciż\n"
            "Komplanatorowie zgodziwszy się z Obudwu Stron na iedno naka\n"
            "zali aby Jakub Młynarz Grzebienny dał Jakubowemu Cyrulikowi Złotych\n"
            "Nro 11 Za wygoienie ktory to Jakub Cyrulik ma w tym miec sta\n"
            "ranie aby wygoił nogę bron Boże żeby kulawy niebył Skaleczo\n"
            "ny co Pan Bog nawidział Cierpliwoscią to cierpiec powinien\n"
            "y zaie a Onie się nieupominac pomienionemu Jakubowi Młyna\n"
            "rzowi Grzebiennemu Na co dla lepszey wagi y wiary Cisz Kom\n"
            "planatorowie iako pisac nieumiejętni Swemi rękami Zna\n"
            "ki Krzyża Swiętego położyli\n"
            "Antoni Janicki\n"
            "Paweł Dworak +\n"
            "Stanisław Kilianek +\n"
            "Jan Rzepka +\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quinta ante Festum Sancti\n"
            "Michaeli Proxima 1736 Anno\n"
            "Visia Szkody poczynioney w Warzywie Ucciwemu Pawłowi Ku\n"
            "drelowi ktorego Małżonka zaiąwszy swini Czworo Ucciwego Łu\n"
            "kasza Wuycika do swego Chliwa y tam w Chliwie dwoygu swini\n"
            "nogi poszlednie poprzetrącała co Urząd będąc na teyze Visiy uzna\n"
            "li Szkody w Marchwi pułtorey Cwierci ktorą ma Łukasz Wuy\n"
            "cik lub Oddac lub zapłacic te zas dwoie swini Otaxowali Zło\n"
            "tych Osma Stara Swinia Zło: 5 a młodey Swinkey Zło: 2 gr 15\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Tertia ante Festum Sancti Francisci Confessoris\n"
            "1736 Anno\n"
            "W sprawie y Akcyi między Ucciwą Krzysztofową Barankowiczową Wdową\n"
            "Aktorką a Pozwaną Janową Garczynską ato ratione Zabrania\n"
            "Chust Mianowicie Przescieradło lniane, koszulę, ponczochy ..."
        ),
    },
]

main_data.extend(part30_scans)
with open("main_data_j26_part30.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part30.json: łącznie {len(main_data)} skanów (dodano {len(part30_scans)} nowych).")
