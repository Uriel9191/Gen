import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 426,
        "pagina": "fol. 209v",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Szymon Iwańczyk (poddany ze wsi Stróży, obdukowany i aktor); "
            "Andrzej Rzatkowski (exaktor MK, pozwany o pobicie); "
            "Marianna Iwańczykowa [Marianna żona Szymona Iwańczyka] (poddana ze wsi Stróży, obdukowana i aktorka); "
            "Andrzejowa Rzatkowska [żona Andrzeja Rzatkowskiego] (obwiniona o pobicie); "
            "Stanisław Gola (poddany ze wsi Stróży, aktor); "
            "Stefan Biegajczyk (poddany ze wsi Stróży, aktor)"
        ),
        "kategoria": "Obdukcje i sprawa o pobicie",
        "opis_sprawy": (
            "Dokończenie obdukcji Szymona Iwańczyka ze wsi Stróży (4 zadrapania na szyi, wina na Andrzeja Rzatkowskiego M.K.). "
            "'Sub eodem actu': obdukcja pracowitej Marianny, żony Szymona Iwańczyka ze Stróży (rana nad lewym okiem, "
            "wyrwane włosy; wina na Andrzeja Rzatkowskiego i jego żonę). 'Sub eodem actu': sprawa Stróżan Stanisława Goli, "
            "Stefana Biegajczyka, Szymona Iwańczyka i Marianny przeciwko Andrzejowi Rzatkowskiemu o pobicie — dylacja "
            "do piątku (cd. na skanie #427)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...na szyi zdrapań 4 krwawych, na piersi głowie y boki stygnięcie, winę daie sław: Andrzeyowi Rzatkowskiemu MK:\n"
            "Sub eodem actu.\n"
            "Obdukcya Pracowitey Marianny Matki [żony] Pracowitego Szymona Iwańczyka ze wsi Strózy, ktora przyszedłszy "
            "do urzędu naszego prezentowała rany swoie sinie zapuchłe, nad lewym okiem raz zbity y sini w dłuż y wszerz "
            "na półtora cala zapuchły, na głowie stygnięcie od targania włosów, winę daie sław: Andrzeyowi Rzatkowskiemu "
            "MK: winę daie żonie Andrzeia Rzatkowskiego.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Pracowitych Stanisława Goli, Stefana Biegaczyka, Szymona Iwańczyka, y żony jego Marianny "
            "ze wsi Strózy poddanych aktorowie sprawy osobiscie, a pozwanego sław: Andrzeia Rzatkowskiego Exaktora MK: "
            "osobiscie z drugiey, a to racyone pobicia aktorów, jako obdukcye świadczą, sąd nasz obopulny daie Dylacyą "
            "do piąntku następuiącego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 427,
        "pagina": "fol. 210r (przekr. 209)",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Stanisław Gola (aktor); "
            "Stefan Biegajczyk (aktor); "
            "Szymon Iwańczyk (aktor); "
            "Andrzej Rzatkowski (pozwany); "
            "Grzegorz Łyczek (PK, prowadzący wizję); "
            "Antoni Suliczyński (ławnik kraśnicki, przy wizji); "
            "Szymon Knieszowski (ławnik kraśnicki, przy wizji); "
            "Matyasz Rymarz (przedmieszczanin kraśnicki, obwiniony o szkodę); "
            "Wojciech Tokarz (PK, aktor); "
            "Stanisław Wolak (pozwany)"
        ),
        "kategoria": "Dylacja, wizja i sprawa gruntowa",
        "opis_sprawy": (
            "Dokończenie dylacji w sprawie Stróżan przeciw Andrzejowi Rzatkowskiemu. 'Sub eodem actu': wizja wieprzka i "
            "samicy Grzegorza Łyczka P.K. przy ławnikach Antonim Suliczyńskim i Szymonie Knieszowskim (wieprzek okaleczony "
            "za 3 złt, samica zbita za 7 złt; wina na Matyasza Rymarza P.K.). 'Sub eodem actu': początek sprawy Wojciecha "
            "Tokarza P.K. przeciw Stanisławowi Wolakowi i Antoniemu Tkaczykowi (cd. na skanie #428)."
        ),
        "kwoty_i_podatki": "3 złt (wieprzek); 7 złt (samica)",
        "transkrypcja": (
            "...ażeby obie strony stawali z lepszemi dokumentami bez pozwu na dowód jako na odwód, y dopiero po "
            "wysłuchaney inkwizycyi surowa nastąpi Egzekucya, pozwany zaś z tey racyi przed mieszczaninem lub "
            "mieszczanką stawić powinien, pod którą dylacyą wziąwszy Pana Boga na pomoc między sobą lub między "
            "sobą uczynią zgodę, a in quantum by się nie zgodzili sąd nasz według Prawa Maydeburskiego osądzi.\n"
            "Sub eodem actu.\n"
            "Wizya wieprzka y samicy uczciwego Grzegorza Łyczka PK: ktory uprosiwszy sobie z urzędu tuteyszego sław: "
            "mężów Antoniego Suliczyńskiego y Szymona Knieszowskiego ŁK: ktorzy to mężowie uważyli że tak wieprzek "
            "y samica bardzo pokaleczone: wieprzek złotych 3. samica złotych 7. znacznie pobite że chodzić nie mogą "
            "y żyć nie chcą, winę daie uczciwemu Matyaszowi Rymarzowi przed: krasni:\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Woyciecha Tokarza PK: aktora sprawy osobiscie iedney, a pozwanych uczciwych "
            "Stanisława..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 428,
        "pagina": "fol. 210v",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Stanisław Wolak (pozwany); "
            "Antoni Tkaczyk (młodzian PK, pozwany); "
            "Wojciech Tokarz (aktor); "
            "Szymon Knieszowski (ławnik kraśnicki, aktor); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, pozwany)"
        ),
        "kategoria": "Dekret i sprawa o zniesławienie",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Wojciecha Tokarza przeciwko Stanisławowi Wolakowi i Antoniemu Tkaczykowi: "
            "pozwani za wypasienie potrawu mają zapłacić aktorowi 3 grzywny, sądowi per medium i zwrócić kopicę siana "
            "pod wadium 14 grzywien i 2 dni wieży za kładką. 'Sub eodem actu': sprawa ławnika Szymona Knieszowskiego "
            "przeciwko Walentemu Jargielowi M.K. o zniesławienie i pomówienie o kradzież bydła z Żydem (cd. na skanie #429)."
        ),
        "kwoty_i_podatki": "3 grzywny (kara); 14 grzywien (wadium)",
        "transkrypcja": (
            "...Stanisława Wolaka, Antoniego Tkaczyka młodziana PK: a to racyone wypasienia potrawu, jako wizya "
            "opisana świadczy, y do tego aktor skarży się przed sądem naszym że jego gruntu nie ganiali, sąd nasz "
            "uważywszy między stronami kontrowersyą ażeby pozwani za wiolencyą gruntu maią dać aktorowi grzywien "
            "trzy sądowi per medium y kopicę siana aktorowi oddać powinni instantanee, y na potym sąd nasz nakazuie "
            "ażeby więcey przez grunt nie gonili sub vadio grzywien 14 y wieży dni dwa za kładką, salwę zaś zostawia "
            "się pozwanym do tych ktorzy paśli, po przeczytanym Dekrecie pozwani maią puść na więzienie y puty "
            "siedzieć będą puki aktora y sądu nie uspokoią, obie strony tym Dekretem kontentowały się.\n"
            "Sub eodem actu.\n"
            "W sprawie przez sław: Szymona Knieszowskiego ŁK: aktora sprawy osobiscie iedney, a pozwanego uczciwego "
            "Walentego Jargiela MK: osobiscie z drugiey, a to racyone zadania jakiegoś występku jako się aktor skarżył "
            "przed sądem naszym, a pozwany exkurował się że pierwey aktor darował mi strony potrawu..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 429,
        "pagina": "fol. 211r (przekr. 210)",
        "data_rok": "1760 (8 X i 10 X)",
        "osoby_i_podmioty": (
            "Walenty Jorgiel [Walenty Jargiel] (pozwany); "
            "Szymon Knieszowski (aktor); "
            "Andrzej Rzatkowski (exaktor kraśnicki, manifestant)"
        ),
        "kategoria": "Dekret (z juramentem) i manifestacja",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Szymona Knieszowskiego i Walentego Jargiela: sąd nakazuje pozwanemu poprawić "
            "sumieniem rotę przysięgi w piątek, a po przysiędze aktor ma zapłacić 2 grzywny sądowi per medium, przeprosić "
            "pozwanego i zapłacić za furę według zgody. Nowa sesja: Feria 6ta ante Festum SS. Hedvigis et Teresiae "
            "(10 X 1760 r.) — początek manifestacji exaktora Andrzeja Rzatkowskiego (cd. na skanie #430)."
        ),
        "kwoty_i_podatki": "2 grzywny (kara aktora po juramencie)",
        "transkrypcja": (
            "...potrawu, y tak powiedział że na to sumieniem przysięgę y do tego powiedział że aktor mówił mi że z "
            "Żydem się porywać będę, a od kogo gorszego weźmiesz grzywnę, a po staremu odemnie wziął grzywnę za "
            "potraw. Sąd nasz obopulny schiliwszy się do sprawiedliwości nakazuie ażeby pozwany sumieniem poprawił w tę "
            "formę rotę przysięgamy P. Bogu etc: żeśmy mieli tę zgodę z aktorem w gospodzie pewney, y dlatego rękę mi "
            "dał, y we wszystkim, którą przysięgę naznacza sąd do piąntku, po uczynionym juramencie, aktor ma dać "
            "grzywien 2 sądowi per medium y solenną pozwanemu uczynić powinien Deprekacyą pozwany zaś za furę zapłacić "
            "powinien według zgody.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: Ferya 6ta ante Festum SS. Hedvigis et Teresiae 1760 anno.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Andrzey Rzatkowski Exaktor krasni: solennie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 430,
        "pagina": "fol. 211v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Andrzej Rzatkowski (exaktor, manifestant); "
            "Franciszek zięć Marcina Zdybła [Franciszek] (pozwany o pobicie); "
            "Andrzej pasieczny [Andrzej] (pracowity pasieczny, pozwany o pobicie); "
            "Kazimierz Młynarski (cechmistrz kunsztu szewskiego, manifestant); "
            "Jan Przesławski (cechmistrz kunsztu szewskiego, manifestant); "
            "Szymon Nowacki (magister kunsztu szewskiego, pozwany)"
        ),
        "kategoria": "Manifestacje (pobicie i spór cechowy)",
        "opis_sprawy": (
            "Dokończenie manifestacji Andrzeja Rzatkowskiego przeciwko Franciszkowi, zięciowi Marcina Zdybła, i pracowitemu "
            "Andrzejowi pasiecznemu o pobicie przy rewizji chłopów stróżowskich. 'Sub eodem actu': manifestacja cechmistrzów "
            "szewskich Kazimierza Młynarskiego i Jana Przesławskiego przeciwko magistrowi Szymonowi Nowackiemu o nieposłuszeństwo "
            "prawu i konstytucji cechowej (cd. na skanie #431)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "y iak naysolenniey manifestował się y protestował przeciwko, uczciwego Franciszka zięcia Marcina Zdybła, "
            "y Pracowitego Andrzeia pasiecznego ktorzy zapomniawszy Boiaźni Pana Boga y miłości Bliźniego nie wiedzieć "
            "z iakiey racyi manifestanta pobili a osobliwie chłopów struskich bez dania mey, lubo zabiiał tych ktory "
            "obdukcyą czynili, w ktorey materyi manifestant qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Kazimierz Młynarski, y Jan Przesławski "
            "Cechmistrze kunsztu szewskiego MK: solennie y iak naysolenniey manifestowali się y protestowali przeciwko "
            "uczciwego Szymona Nowackiego tegoż kunsztu Magistra, ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego, "
            "tudzież o Prawie ktory jest wielkiemi zaostrzony karaniami, także o Cechowym według dawney konstytucyi y "
            "ustawy Cechu, że każdy rzemieślnik za daniem cichomy braterskom stawać powinien..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 431,
        "pagina": "fol. 212r (przekr. 211)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Kazimierz Młynarski (cechmistrz, manifestant); "
            "Jan Przesławski (cechmistrz, manifestant); "
            "Szymon Nowacki (magister szewski, pozwany); "
            "Ordynat Zamoyski [Jaśnie Wielmożny JMć Pan Dziedzic Ordynat Zamoyski] (konfirmujący prawo cechowe); "
            "Łukasz Knieszowski (burmistrz kraśnicki, manifestant); "
            "Stanisław Pilaszkiewicz (magister cechu szewskiego, pozwany)"
        ),
        "kategoria": "Manifestacje cechowe",
        "opis_sprawy": (
            "Dokończenie manifestacji cechmistrzów Kazimierza Młynarskiego i Jana Przesławskiego przeciwko Szymonowi Nowackiemu, "
            "który na schadzce cechowej konfundował cechmistrzów zamiast czynić pokorę zgodnie z prawem konfirmowanym przez "
            "Ordynata Zamoyskiego. 'Sub eodem actu': początek manifestacji burmistrza Łukasza Knieszowskiego przeciwko "
            "Stanisławowi Pilaszkiewiczowi (cd. na skanie #432)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...powinien z pokorą nie restować, stawić się powinien, starszych Cechowych obserwować y Prawy słuchać, "
            "a jeżeliby nie słusznie był za cecho pozwany apellacyą ma do wyższych Sądów, Lecz ten przyszedłszy do "
            "cechu Szymon Nowacki nie czekał konkluzyi, ale przódy Panów Cechmistrzów konfundował, y tym się nie "
            "kontentuiąc, ja taka zuchwała mowił restować y gwałtem sobie obrali Cechmistrzów ktorzy niemi nie "
            "powinni być, Lecz ci Manifestanci y cały Cech czyniąc obwarunek Prawa swego, konfirmowanego od Jaś: "
            "Wiel: Jgomości Pana y Dziedzica Ord: Zamoys: zabiegać temu z temi jako naysolenniey qtem atq[ue] qtem "
            "manifestant[ur] et protestan[tur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Łukasz Knieszowski Bur: krasni: solennie "
            "y iak naysolenniey manifestował się y protestował przeciwko uczciwego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 432,
        "pagina": "fol. 212v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz kraśnicki, manifestant i pozwany); "
            "Stanisław Pilaszkiewicz (magister cechu szewskiego, pozwany); "
            "Walenty (cechmistrz / mistrz szewski, manifestant); "
            "Kazimierz Młynarski (cechmistrz szewski, manifestant); "
            "Jan Przesławski (cechmistrz szewski, manifestant)"
        ),
        "kategoria": "Manifestacje cechowe",
        "opis_sprawy": (
            "Dokończenie manifestacji burmistrza Łukasza Knieszowskiego przeciwko Stanisławowi Pilaszkiewiczowi, magistrowi "
            "cechu szewskiego, który w sądzie wójtowskim twierdził, że inny cech nie powinien mieszać się do cechu szewskiego. "
            "'Sub eodem actu': manifestacja mistrzów i cechmistrzów szewskich Walentego, Kazimierza Młynarskiego i Jana "
            "Przesławskiego przeciwko burmistrzowi Łukaszowi Knieszowskiemu o bezprawne wtrącanie się w sprawy cechu i obronę "
            "Szymona Nowackiego (cd. na skanie #433)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "uczciwego Stanisława Pilaszkiewicza Cecha szewskiego magistra, ktory zapomniawszy Boiaźni Pana Boga y "
            "miłości Bliźniego, naprzód w sądzie Woytowskim rzekł, że nie wtrąca Cech jnszy do Cechu naszego, bo u "
            "nas bracia są tacy ktorzy mogą sądzić, y u gęsów podzieć, to samo było Manifestantowi mówiono, w ktorey "
            "racyi manifestant jako naysolenniey qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter: Walenty, Kazim: Młynarski, y Jan Przesławski "
            "kunsztu szewskiego magistrowie Piersi Cechmistrzowie jmieniem wszystkich Braci solennie y iak naysolenniey "
            "manifestowali się y protestowali przeciwko sław: Łukasza Knieszowskiego Burm: krasnickiego ktory zapomniawszy "
            "Boiaźni Pana Boga y Miłości Bliźniego, że według Praw naszych żaden z Burmistrzów jnteresować się nie "
            "powinien, według Prawa Cechu naszego y artykułów, śmiał za Bratem naszym..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 433,
        "pagina": "fol. 213r (przekr. 212)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Walenty (cechmistrz, manifestant); "
            "Kazimierz Młynarski (cechmistrz, manifestant i pozwany); "
            "Jan Przesławski (cechmistrz, manifestant i pozwany); "
            "Szymon Nowacki (wzmiankowany); "
            "Łukasz Knieszowski (burmistrz kraśnicki, remanifestant)"
        ),
        "kategoria": "Manifestacja i remanifestacja cechowa",
        "opis_sprawy": (
            "Dokończenie manifestacji cechmistrzów przeciw burmistrzowi Łukaszowi Knieszowskiemu o bezprawne wtrącanie się "
            "do praw cechowych w sprawie Szymona Nowackiego. 'Sub eodem actu': remanifestacja burmistrza Łukasza "
            "Knieszowskiego przeciwko Kazimierzowi Młynarskiemu i Janowi Przesławskiemu (cd. na skanie #434)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...naszym obstawać y za nim się oponować, ponieważ według Prawa naszego powinniśmy obserwować, y każdego "
            "z Braci karać, lubo my wszyscy według Schitku Braterskiego posłali po uczciwego Szymona Nowackiego "
            "kunsztu naszego szewskiego ażeby stawał za cichomą, ale ten przyszedłszy wszystkich nas posponował y w "
            "terminie według Prawa stawać nie chciał za cicho obesłaną Braterską, dlatego racyi manifestantowie "
            "oświadczaią się że każdy Cech swemu Prawem kontentować się powinien y obserwować a do inszego Cechu y "
            "Praw Cechowych jnteressować się nie powinien, dla ktory racyi manifestantowie maiąc tak wielką krzywdę "
            "qtem atq[ue] qtem manifestat[ur] et protestan[tur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Łukasz Knieszowski Bur: krasnicki solennie "
            "y iak naysolenniey manifestował się y protestował przeciwko..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 434,
        "pagina": "fol. 213v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz kraśnicki, remanifestant); "
            "Kazimierz Młynarski (cechmistrz, pozwany); "
            "Jan Przesławski (cechmistrz, pozwany); "
            "Stanisław Wolak (aktor); "
            "Antoni Tkaczyk (młodzian PK, aktor); "
            "Antoni Pyzik [Antoni Pyżyk] (pozwany); "
            "Szymon Antonik (pozwany); "
            "Wojciech Tokarz (wzmiankowany, właściciel potrawu)"
        ),
        "kategoria": "Remanifestacja i sprawa o szkodę",
        "opis_sprawy": (
            "Dokończenie remanifestacji Łukasza Knieszowskiego przeciwko Kazimierzowi Młynarskiemu i Janowi Przesławskiemu "
            "(nie łamał prawa cechowego, lecz w sprawie Nowackiego upominał jako burmistrz). Nowa sesja: Feria 6ta ante "
            "Festum SS. Hedvigis et Teresiae (10 X 1760 r.) — sprawa Stanisława Wolaka i Antoniego Tkaczyka przeciwko "
            "Antoniemu Pyzikowi i Szymonowi Antonikowi o szkodę w potrawie Wojciecha Tokarza (cd. na skanie #435)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...sław: Kazim: Młynarskiego y Jana Przesławskiego y wszystkich Braci cechu szewskiego, ktorzy niewinnie "
            "manifestantowi zapisali jakoby prawo miał łamać, y brata Cechowego miał za nim upominać się, y za nim "
            "obstawać Lecz manifestant nie czuie się do tego tylko za Szymonem Nowackim racyi chcał, w ktorey materyi "
            "manifestant jako naysolenniey qtem atq[ue] qtem manifestat[ur] et reprotest[atur] albo w cechu tymże nie "
            "był ani postał.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Cr: Ferya 6ta ante Festum SS. Hedvigis et Teresiae 1760 anno.\n"
            "W sprawie przez uczciwych Stanisława Wolaka y Antoniego Tkaczyka młodziana PK: aktorów sprawy osobiscie "
            "iedney, a pozwanych uczciwych Antoniego Pyżyka, Szymona Antonika osobiscie z drugiey, a to racyone szkody "
            "w potrawie uczciwego Woyc: Tokarza w ktorey materyi była sprawa za wyżey wyrażonemi aktorami, ale Antoni Pyżyk..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 435,
        "pagina": "fol. 214r (przekr. 213)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Antoni Pyzik [Antoni Pyżyk] (pozwany); "
            "Bartłomiejowa Łapczyna [wdowa Łapczyna] (świadek); "
            "Szymon Antonik (świadek i pozwany); "
            "Stanisław Wolak (aktor); "
            "Antoni Tkaczyk (aktor); "
            "Grzegorz Łyczek (PK, aktor); "
            "Jadwiga Łyczkowa [Jadwiga żona Grzegorza Łyczka] (aktorka); "
            "Matyasz Rymarz (PK, pozwany)"
        ),
        "kategoria": "Dylacja i sprawa o pobicie",
        "opis_sprawy": (
            "Dokończenie dylacji w sprawie Stanisława Wolaka i Antoniego Tkaczyka przeciw Antoniemu Pyzikowi i Szymonowi "
            "Antonikowi (świadkowie wdowa Łapczyna i Szymon Antonik; dylacja do poniedziałku lub ugoda przez przyjaciół). "
            "'Sub eodem actu': sprawa Grzegorza Łyczka P.K. i jego żony Jadwigi przeciwko Matyaszowi Rymarzowi P.K. o "
            "pobicie żony oraz uderzenie wieprzka i samicy (cd. na skanie #436)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...odwołał się na świadków tudzież y wdowę Łapczyną y Szymona Antonika, sąd nasz obopulny dla tey "
            "racyi daie Dylacyą do poniedziałku ażeby obie strony stawali bez pozwu tak na dowód jako na odwód, a "
            "dopiero po wykonanych inkwizycyach surowa sądu naszego nastąpi Egzekucya pod którą dylacyą sąd nasz "
            "zdaie na przyiaciół ażeby obie strony wziąwszy sobie po jednym przyiacielu, czyli sami przyiaciele "
            "między temi uczynili wieczną zgodę, a in quantum by ich przyiaciele nie zgodzili dopiero sądu naszego "
            "surowa nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Grzegorza Łyczka y żony jego na imię Jadwigi aktora sprawy osobiscie iedney, "
            "a pozwanego uczciwego Matyasza Rymarza PK: osobiscie z drugiey, a to racyone pobicia aktora żony jako "
            "obdukcya wyprowadzona świadczy, także o uderzenie wieprzka y samicy, ale o samicę pozwanego żona "
            "przysięgała się że ta samica chora była, co y aktorowa żona przyznała. Sąd nasz obopulny schiliwszy się "
            "do sprawiedliwości nakazuie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 436,
        "pagina": "fol. 214v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Matyasz Rymarz (pozwany); "
            "Grzegorz Łyczek (aktor); "
            "Jadwiga Łyczkowa (żona Grzegorza, aktorka); "
            "Rymarzowa [żona Matyasza Rymarza] (wspomniana); "
            "Adam Radło (ławnik kraśnicki, aktor); "
            "Marianna Radłowa [Marianna żona Adama Radła] (aktorka); "
            "Grzegorz Jardzik (PK, pozwany); "
            "Bartłomiej Kilianek (PK, pozwany); "
            "Marcin Madeyczyk [nieboszczyk Marcin Madeyczyk] (spadkodawca)"
        ),
        "kategoria": "Dekret i sprawa spadkowa",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Grzegorza Łyczka i Jadwigi z Matyaszem Rymarzem: pozwany za pobicie żony ma "
            "dać 3 grzywny sądowi per medium, za wieprzka według taksy 3 złt i iść do dobrowolnego więzienia; aktor "
            "ma przeprosić żonę pozwanego za słowa niegodziwe. 'Sub eodem actu': sprawa ławnika Adama Radła i jego żony "
            "Marianny przeciwko Grzegorzowi Jardzikowi i Bartłomiejowi Kiliankowi P.K. o ruchomości pozostałe po ś.p. "
            "Marcinie Madeyczyku (cd. na skanie #437)."
        ),
        "kwoty_i_podatki": "3 grzywny (kara); 3 złt (taksa za wieprzka)",
        "transkrypcja": (
            "...ażeby pozwany za pobicie żony ma dać grzywien 3. sądowi per medium za wieprzka zaś według taksy zapłacić "
            "powinien złot 3 instantanee, a wieprzka pozwany powinien wziąć do siebie ponieważ żona pozwanego przyznała "
            "się że był bity, strony zaś samicy sąd nasz zdaie na przyiaciół ponieważ sąd nasz dobrey nima informacyi, "
            "unikaiąc obrazy P. Boga po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie y puty siedzieć "
            "będzie pukiey stronę y sąd nie uspokoy także aktor żonie pozwanego powinien uczynić deprekacyą za słowa "
            "niegodziwe, tym Dekretem także y pozwany.\n"
            "Sub eodem actu.\n"
            "W sprawie sław: Adama Radła ŁK: z żoną swoią Marianną aktora sprawy osobiscie iedney, a pozwanych uczciwych "
            "Grzegorza Jardzika, Bartłomieia Kilianka PK: a to racyone sukcesyi pozostałey po śmierci nieboszczyka "
            "Marcina Madeyczyka y jinnych ruchomych rzeczy ktory zostały u uczciwego Bartłomieia..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 437,
        "pagina": "fol. 215r (przekr. 214)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Bartłomiej Kilianek (PK, pozwany); "
            "Marcin Madeyczyk [nieboszczyk Marcin Madeyczyk] (wspomniany); "
            "Marianna Radłowa [Marianna] (aktorka); "
            "Piotr Rodzonek (nabywca krowy za 24 złt); "
            "Grzegorz Jardzik (pozwany, dłużnik 24 złt); "
            "Adam Radło (aktor); "
            "Stanisław Gola (poddany ze wsi Stróży, aktor); "
            "Stefan Biegajczyk [Stefan Biegaj] (poddany ze wsi Stróży, aktor)"
        ),
        "kategoria": "Dekret spadkowy i sprawa o pobicie",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Adama Radła i Marianny przeciwko Grzegorzowi Jardzikowi i Bartłomiejowi Kiliankowi: "
            "Marcin Madeyczyk za życia sprzedał krowę Piotrowi Rodzonkowi za 24 złt, które zostały u Jardzika; Jardzik ma "
            "oddać aktorowi 24 złt (po rozliczeniu trumny i ekspens), a Kilianek wszystkie statki gospodarskie (z marginalną "
            "adnotacją o zgodzie). 'Sub eodem actu': początek sprawy Stróżan Stanisława Goli, Stefana Biegaja i Szymona "
            "Iwańczyka przeciwko Andrzejowi Rzatkowskiemu (cd. na skanie #438)."
        ),
        "kwoty_i_podatki": "24 złt (za krowę od Piotra Rodzonka)",
        "transkrypcja": (
            "...Kilianka jako regestr świadczy strony Testamentu ktory jest opisany jako wyżey wyrażony nieboszczyk "
            "Madeyczyk żonie swojej Mariannie Testamentem oddał krowę y jinne statki ponieważ sam nieboszczyk Marcin "
            "Madeyczyk za życia swego uczciwemu Piotrowi Rodzonkowi sprzedał za złot 24. ale pieniądze zostały przy "
            "Grzegorzu Jardziku jako y Dekret anni 1753 świadczy. Sąd nasz ninieyszy obopulny schiliwszy się do "
            "sprawiedliwości nakazuie ażeby primo Grzegorz Jardzik dał aktorowi złot 24 ponieważ z wyższych y po "
            "rachunku wynikłych rozbiorów Grzegorz Jardzik płacił za trunek y na jinne expensa jako się sam przyznał "
            "przed sądem naszym, uczciwy zaś Bartłomiey Kilianek wszystkie statki gospodarskie aktorowi oddać powinien "
            "ponieważ sam się przyznał przed sądem że u mnie zostaią, a na potym obie strony nie powinni się kłócić "
            "y wieczną między sobą powinni mieć zgodę.\n"
            "Sub eodem actu.\n"
            "W sprawie przez pracowitych Stanisława Goli, Stefana Biegaia..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 438,
        "pagina": "fol. 215v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Szymon Iwańczyk (poddany ze wsi Stróży, aktor); "
            "Stanisław Gola (aktor); "
            "Stefan Biegajczyk [Stefan Biegaj] (aktor); "
            "Andrzej Rzatkowski (exaktor miejski, pozwany); "
            "Franciszek Olszewski [Franciszek Oleski] (wskazany do regresu); "
            "Walenty Rachoń [Walenty Rachuń] (wskazany do regresu); "
            "Antoni Panek (aktor); "
            "Marcinowa Kozina (matka Panka, aktorka)"
        ),
        "kategoria": "Dekret i sprawa o pobicie matki",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie poddanych ze Stróży przeciwko exaktorowi Andrzejowi Rzatkowskiemu: pozwany za "
            "pobicie i koszty ma zapłacić 14 grzywien sądowi per medium, przeprosić aktorów i iść do dobrowolnego więzienia "
            "do zaspokojenia (z zachowaniem regresu do dworu oraz do Franciszka Oleskiego i Walentego Rachunia). 'Sub eodem actu': "
            "sprawa Antoniego Panka i jego matki Marcinowej Koziny przeciwko Józefowi Kozie (cd. na skanie #439)."
        ),
        "kwoty_i_podatki": "14 grzywien (kara pozwanego sądowi per medium)",
        "transkrypcja": (
            "...Szymona Iwańczyka z propinacyi struskiey poddanych aktorów sprawy osobiscie iedney, a pozwanego sław: "
            "Andrzeia Rzatkowskiego Exaktora Mieys: osobiscie z drugiey, a to racyone pobicia aktorów jako obdukcye "
            "świadczą opisane, jako się aktorowie skarżyli przed sądem naszym, y jako z jnkwizycyi pokazało się, "
            "wszelką zwadkę y pobicie poszło z pozwanego za używać kija, sąd nasz ninieyszy obopulny schiliwszy się "
            "do sprawiedliwości nakazuie ażeby pozwany za pobicie aktorów y za prawne koszta ma dać grzywien 14. "
            "sądowi per medium y solenną aktorom uczynić powinien deprekacyą, salwę zaś zostawia się pozwanemu do "
            "Dworu, Pracowit: Stefana Biegaia y Szymona Iwańczyka także y do tych ktorzy w tumulcie byli, jako to do "
            "Franciszka Oleskiego y Walentego Rachunia, po przeczytanym Dekrecie pozwany ma puść na dobrowolne "
            "więzienie puty siedzieć będzie pukiey aktorów y sąd nie uspokoi.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Antoniego Panka y matki jego Marcinowy Koziny..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 439,
        "pagina": "fol. 216r (przekr. 215)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Antoni Panek (aktor); "
            "Marcinowa Kozina (matka i macocha, aktorka); "
            "Józef Koza (pozwany)"
        ),
        "kategoria": "Dekret kryminalny (zamiana kary śmierci)",
        "opis_sprawy": (
            "Dokończenie relacji w sprawie Antoniego Panka i jego matki (macochy pozwanego) Marcinowej Koziny przeciwko "
            "Józefowi Kozie o czwarty już przypadek pobicia matki — według artykułów prawa magdeburskiego zasługuje on "
            "na karę gardła, jednak sąd z miłosierdzia zamienia karę śmierci na karę cielesną (cd. na skanie #440)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...aktora sprawy iedney, a pozwanego uczciwego Jozefa Kozy osobiscie z drugiey, a to racyone pobicia "
            "aktora Matki a swoiey Macochy jako obdukcya nie jedna świadczy, jako się aktor skarżył przed sądem "
            "naszym, y do tego nie raz pozwany to czynił ponieważ już czwarty raz pobił co przeciwko przykazaniu "
            "Boskiemu uczynił, y do tego kilka razy był cytowany, lecz do prawa nie stawał, y lekce sobie prawo "
            "ważył, y sąd cały posponował, y kondemnaty na sobie miał, a nigdy ich nie znosił y sam się podpirał "
            "w komplanacyi jeżeli kiedy się porwie, lubo by według artykułów prawa maydeburskiego za taką akcyą "
            "powinienby być karany gardłem, ale sąd sprawiedliwy y miłosierny opuszcza tę karę tak straszną, y boday "
            "by nigdy nie trafiała się w mieście naszym krasniku, y tegoż samego Jozefa Kozę upomina sąd nasz żeby "
            "tych akcyi nie czynił pod wielką karą śmierci, sąd nasz obopulny ninieyszy schiliwszy się do sprawiedliwości "
            "nakazuie ażeby pozwany Jozef Koza ma odebrać..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 440,
        "pagina": "fol. 216v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Józef Koza (skazany na chłostę i grzywny); "
            "Marcin Koza (ojciec Józefa, napomniany); "
            "Marcinowa Kozina (macocha, napomniana); "
            "Antoni Panek (aktor)"
        ),
        "kategoria": "Dekret (egzekucja cielesna)",
        "opis_sprawy": (
            "Dokończenie dekretu przeciwko Józefowi Kozie: 50 grzywien cielesnych (rózg) natychmiast ('instantanee'), "
            "10 grzywien za koszta prawne i 4 złt przy torgu (razem 14 grzywien); ojciec Marcin Koza i macocha Marcinowa "
            "napomnieni, aby powstrzymywali syna i unikali zajść pod wielką karą cielesną."
        ),
        "kwoty_i_podatki": "50 grzywien cielesnych (plag/rózg); 10 grzywien + 4 złt = 14 grzywien",
        "transkrypcja": (
            "...odebrać grzywien Cielesnych 50. instantanee, za koszta zaś prawne y omieszkanie czasu gospodarskiego "
            "pozwany Jozef Koza ma dać grzywien 10. ociec zaś przytorgić się powinien dodać złotych 4. co uczyni "
            "grzywien 14. Starego zaś Kozę Marcina sąd nasz żeby syna upominał jako ociec, ponieważ naywiększa z niego "
            "okazya, lubo by powinien być karany cielesnemi grzywnami, ale sąd nasz miłosierdzie pokazuie, a jeżeli "
            "kiedykolwiek by się trafiła sprawa taka będzie za to karany grzywnami cielesnemi to jest rózgami, "
            "Marcinową zaś Kozinę upomina sąd nasz żeby więcey nie nachodziła pod wielką karą cielesną, Marcin zaś "
            "Koza ociec powinien obserwować żonę, y w miłości Pana Boga żyć na potym, cielesne grzywny dziś instantanee "
            "odprawić powinien, za prawne zaś koszta oddać powinien także instantanee, mocą zwierzchności naszey przykazuiemy."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 441,
        "pagina": "fol. 217r (przekr. 216)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Szymon Nowacki (MK, manifestant); "
            "Antoni Suliczyński [Antoni Sulik] (ławnik kraśnicki, pozwany)"
        ),
        "kategoria": "Manifestacja cechowa",
        "opis_sprawy": (
            "Manifestacja Szymona Nowackiego M.K. przeciwko ławnikowi Antoniemu Suliczyńskiemu [Sulikowi], który podczas "
            "schadzki braterskiej w obecności pięciu cechmistrzów pomówił go o niegodziwość, nie wpuścił do izby "
            "cechowej i kazał go wsadzić do więzienia (cd. na skanie #442)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Szymon Nowacki MK: solennie y iak "
            "naysolenniey manifestował się y protestował przeciwko sław: Anto: Suliczyńskiego ŁK: ktory zapomniawszy "
            "Boiaźni Pana Boga y miłości Bliźniego, nayprzódy starał się wyżey wyrażony Sulik o manifestanta "
            "podściwość, z pięcio cechmistrzami, na schitku Braterskim będącemi ktorzy się podpisali jako jest "
            "manifestant podściwy a teraź Antoni Suliczyński ponowił że manifestanta niepodściwym uczynił, lubo "
            "cecha braterska u manifestanta nie postała, ale sam manifestant dowiedziawszy się sam do cechu przyszedł "
            "y mowił P. Cechmistrzowie przepraszam was dziś żem pijany, dla twego czasu odprawię, a Anto: Suliczyński "
            "zawołał zamkni drzwi nie puść go, a Bracia Cechowi tego czynić nie chcieli, potym Cechmistrzowie przywołali "
            "braci cechowych ażeby manifestant poszedł Lecz y prosił mowiąc żem nie zbiegły..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 442,
        "pagina": "fol. 217v",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Szymon Nowacki (manifestant i pozwany); "
            "Antoni Suliczyński [Antoni Sulik] (ławnik, pozwany i remanifestant); "
            "Jakub Prowski (urodzony żołnierz i arendarz miasta Kraśnika, zeznający)"
        ),
        "kategoria": "Manifestacja, remanifestacja i zeznanie",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Nowackiego (Antoni Suliczyński kazał go osadzić w więzieniu na 2 dni bez "
            "wypuszczania na porękę). 'Sub eodem actu': remanifestacja Antoniego Suliczyńskiego przeciwko Szymonowi "
            "Nowackiemu o wyzwiska ('Suliku', 'pies Sulikowski'). 'Sub eodem actu': początek zeznania urodzonego "
            "Jakuba Prowskiego, żołnierza i arendarza miasta Kraśnika (cd. na skanie #443)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...Antoni Suliczyński przyszedłszy na gospodę manifestanta przeglądać, y w tym razie Antoni Suliczyński "
            "kazał manifestanta do więzienia wsadzić, ktoren manifestant siedział dni dwa nie winnie w ktorey "
            "materyi za porękami puścić nie chcieli, o co qtem atq[ue] qtem manifest[atur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Anto: Suliczyński ŁK: solen: y iak "
            "naysolenniey manifestował się y reprotestował przeciw uczciwego Szymona Nowackiego kunsztu szewskiego "
            "Magistra ktory zapomniawszy Boiaźni Pana Boga y miłości Bliźniego manifestanta niegodziwemi słowy łajał "
            "mowiąc Suliku bodaj cię wielkie kołki y cechmistrzem z takim, jako gwałt y licho, y mówił niegodziwe "
            "słowa ten pies Sulikowski, w ktorey materyi inkwizycyami manifestant dowodzić będzie, o co qtem atq[ue] "
            "qtem manifest[atur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter urodzony Jakub Prowski żołnierz na ten czas "
            "będący w mieście krasniku arendarz..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 443,
        "pagina": "fol. 218r (przekr. 217)",
        "data_rok": "1760 (10 X)",
        "osoby_i_podmioty": (
            "Jakub Prowski (arendarz kraśnicki, zeznający, znak krzyża); "
            "Szymon Nowacki (MK, manifestant); "
            "Antoni Suliczyński (ławnik, wspomniany); "
            "Adam Radło (ławnik kraśnicki, świadek zeznania); "
            "Kazimierz Młynarski (cechmistrz, pozwany); "
            "Antoni Sulik (ławnik, pozwany); "
            "Michał Posuniak (pozwany); "
            "Posuniakowa [żona Michała Posuniaka] (pozwana)"
        ),
        "kategoria": "Zeznanie i manifestacja",
        "opis_sprawy": (
            "Dokończenie zeznania Jakuba Prowskiego (+) przy ławniku Adamie Radle: cechmistrzowie szewscy prosili, by "
            "Szymona Nowackiego nie wsadzać, a Antoni Suliczyński nie namawiał go, lecz sami mistrzowie. 'Sub eodem actu': "
            "manifestacja Szymona Nowackiego M.K. przeciwko Kazimierzowi Młynarskiemu, Antoniemu Sulikowi oraz Michałowi "
            "Posuniakowi i jego żonie o znieważenie macochy i odmowę wydania pierścionków (cd. na skanie #444)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...arendarz miasta krasnika zeznał jako od Cechmistrzów kunsztu szewskiego był proszony, żeby uczciwego "
            "Szymona Nowackiego ich rozkazu był wzięty, a lecz sław: Antoni Suliczyński na to żołnierza nie namawiał "
            "tylko samych Cechmistrzów, dla tey racyi dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża "
            "świętego utwierdza. Jakub Prowski (+).\n"
            "Działo się przy sław: Adamie Radle Ław: krasnickim.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Szymon Nowacki MK: solennie y iak "
            "naysolenn: manifestował się y protestował przeciwko sław: Kazim: Młynarskiego, Antoniego Sulika ŁK: "
            "tudzież uczciwego Michała Posuniaka y żony, lubo zadano manifestantowi zadaną jakoby miał honor kapłański "
            "posponować ale nie manifestant, tylko żona Michała Posuniaka posponowała mówiąc że teraz nie daią stołek "
            "y pierścionków a teraz zaco ci nie daią, y manifestant przyszedłszy do cechu mowił że to na złość "
            "moiey żony macocha wczorayszego dnia dla czego ci z rąk nie daią pierścionków..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 444,
        "pagina": "fol. 218v",
        "data_rok": "1760 (10 X i 13 X)",
        "osoby_i_podmioty": (
            "Szymon Nowacki (manifestant); "
            "Maciej Starzyński [Maciej Starzejowski] (szlachetnie urodzony, aktor); "
            "Helena Stratkowicz [Helena] (pozwana z d. Pietrzykowa / Stratkowicz); "
            "Marianna Łysakowa [Marianna] (żona Matyasza Łysaka, pozwana); "
            "Matyasz Łysak (mąż Marianny); "
            "Pani Starzyńska [ś.p. Pani Starzejowska] (nieboszczka, wierzycielka z 1748 r.)"
        ),
        "kategoria": "Manifestacja i sprawa o dług",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Nowackiego. Nowa sesja: Feria 2da ante Festum SS. Hedvigis et Teresiae "
            "(13 X 1760 r.) — sprawa szlachetnie urodzonego Macieja Starzejowskiego [Starzyńskiego] przeciwko Helenie i "
            "Mariannie (żonie Matyasza Łysaka) o resztę długu 34 złt z dekretu z 1748 r., na który ś.p. Pani Starzyńska "
            "odebrała 14 złt; sąd wyznacza jurament (cd. na skanie #445)."
        ),
        "kwoty_i_podatki": "34 złt (dług z 1748 r.); 14 złt (odebrane wcześniej)",
        "transkrypcja": (
            "...pierścionków y stołek, gdyż może córkę wygnać to samo, ponieważ wyżey wyrażone dwie rzeczy tak idą, "
            "w ktorey materyi manifestant jnkwizycyami dowodzić będzie, o co qtem atq[ue] qtem manifest[atur] et protest[atur].\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: Ferya Secunda ante Festum SS. Hedvigis et "
            "Teresiae proxima 1760 anno.\n"
            "W sprawie przez Slachetnie urodzonego Jgomości Pana Macieia Starzejowskiego aktora sprawy iedney, a "
            "pozwanych Matyaszowey Pietrzychowy na jmię Heleny y Marianny ktora jest za Matyaszem Łysakiem PK: "
            "a to racyone reszty długu złot 34. a summy w dekrecie anni 1748. opisaney taterów bitych 6, na ktore "
            "to summe nieboszczka ś.p. Pani Starzejowska odebrała złot 14. jako dawny opiewa Dekret że się sami "
            "przyznali, więc nie kasuiąc Dawnego Dekretu, sąd nasz konfirmuie y aprobuie, ażeby Slachetnie urodzony "
            "Pan Starzejowski juramentem kontrobował..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 445,
        "pagina": "fol. 219r (przekr. 218)",
        "data_rok": "1760 (13 X)",
        "osoby_i_podmioty": (
            "Maciej Starzyński [Maciej Starzejowski] (aktor); "
            "Kazimierz Młynarski (cechmistrz szewski, aktor); "
            "Jan Przesławski (cechmistrz szewski, aktor); "
            "Łukasz Knieszowski (PK, contumax); "
            "Ignacy Wizner [X. Ignacy Wizner] (kustosz farny kraśnicki, kanonik lateraneński, aktor)"
        ),
        "kategoria": "Dekret, dekret zaoczny i sprawa duchowna",
        "opis_sprawy": (
            "Dokończenie dekretu Macieja Starzyńskiego (jurament wyznaczony na środę, po czym pozwane mają oddać 34 złt "
            "instantanee). 'Sub eodem actu': dekret zaoczny ('Contumax') przeciwko Łukaszowi Knieszowskiemu z powództwa "
            "cechmistrzów Kazimierza Młynarskiego i Jana Przesławskiego (4 grzywny sądowi per medium i więzienie do "
            "zaspokojenia kondemnaty). 'Sub eodem actu': początek sprawy wielebnego X. Ignacego Wiznera, kustosza farnego "
            "kraśnickiego i kanonika regularnego lateraneńskiego (cd. na skanie #446)."
        ),
        "kwoty_i_podatki": "34 złt (dług); 4 grzywny (kara zaoczna)",
        "transkrypcja": (
            "...ktoren to jurament sąd nasz naznacza na środę następuiącą, a po uczynionym juramencie słachetnie "
            "urodzonego pozwane instantanee oddać powinny złotych 34. mocą zwierzchności naszey przykazuiemy.\n"
            "Sub eodem actu.\n"
            "Ponieważ sław: Kazim: Młynarski y Jan Przesławski Cechmistrze kunsztu szewskiego za cytacyą sławet: "
            "Łukasza Knieszowskiego PK: nie stanęli y nieposłuszni byli prawu więc pro inobedyencia według Prawa "
            "Mayd: Contumaces zostaią, zaczem sąd nasz obopulny naznacza Party aktorow grzywien 4. sądowi per medium "
            "y w więży siedzieć będą puty pukiey w siebie kondemnaty nie zniosą, a dopiero sądu naszego surowa "
            "nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Wielebnego Jgomości X. Ignacego Wiznera Custosza Farnego Wielebnych Jchmościów XX "
            "Kanoników Lateraneńskich aktora sprawy iedney..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 446,
        "pagina": "fol. 219v",
        "data_rok": "1760 (13 X)",
        "osoby_i_podmioty": (
            "Ignacy Wizner [X. Ignacy Wizner] (aktor); "
            "Piotr Tokarczyk (PK, pozwany); "
            "Jan Tokarz (zmarły zapisodawca na Mszę św.); "
            "Jan Wolak (młodzian, posesor kwatery Wolakowskiej); "
            "Maciej Starzyński [Maciej Starzejowski] (aktor); "
            "Helena Stratkowicz [Helena de gente Stratkowiczowich] (pozwana); "
            "Marianna Łysakowa [Marianna de gente Stratkowiczowich] (pozwana)"
        ),
        "kategoria": "Dylacja i sprawa o dług",
        "opis_sprawy": (
            "Dokończenie sprawy X. Ignacego Wiznera przeciwko Piotrowi Tokarczykowi P.K. o 28 złt na Mszę św. zapisanych "
            "na kwaterze Wolakowskiej przez zmarłego Jana Tokarza, którą trzyma Jan Wolak młodzian — dylacja do piątku. "
            "'Sub eodem actu': sprawa Macieja Starzyńskiego przeciwko Helenie i Mariannie z domu Stratkowiczów o dług "
            "34 złt bez juramentu (cd. na skanie #447)."
        ),
        "kwoty_i_podatki": "28 złt (zapis na Mszę św.); 34 złt (dług)",
        "transkrypcja": (
            "...a pozwanego uczciwego Piotra Tokarczyka PK: osobiscie z drugiey, a to racyone odkazanych złot 28. na "
            "Mszę Świętą na kwaterze Wolakowskiey od zmarłego Jana Tokarza ktory umieraiąc odkazał Kościołowi "
            "Tuteyszemu, a tę kwaterę po dziś dzień trzyma Jan Wolak młodzian w possessyi, sąd nasz obopulny daie "
            "Dylacyą do piąntku następuiącego z tey racyi, ażeby Jana Wolaka Wieleb: Jgomość X. aktor pozwał jakim "
            "prawem trzyma, także też pozwany Piotr Tokarczyk cytować powinien jako po bracie swoim zmarłym Janie "
            "prawdziwy sukcessor, a dopiero sądu naszego surowa nastąpi Egzekucya, y obie strony na terminie "
            "następuiącym bez pozwu stawać powinni.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Slachetnie urodzonego Jgomości Pana Macieia Starzejowskiego aktora sprawy osobiscie iedney, "
            "a pozwanych uczciwych Heleny y Marianny de gente Stratkowiczowich menzatek osobiscie z drugiey, a to "
            "racyone długu złot 34. o ktorą się aktor slachetny upomina pozwanego, lubo slachetnie urodzony według "
            "Dekretu juramentem kontrobować nie chciał ani też pozwane, sąd nasz obopulny schiliwszy się do sprawiedliwości..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 447,
        "pagina": "fol. 220r (przekr. 219)",
        "data_rok": "1760 (13 X)",
        "osoby_i_podmioty": (
            "Maciej Starzyński [Maciej Starzejowski] (aktor); "
            "Helena Stratkowicz (pozwana); "
            "Marianna Łysakowa (pozwana); "
            "Michał Posuniak (MK, aktor); "
            "Szymon Nowacki (MK, pozwany)"
        ),
        "kategoria": "Dekret i dylacja",
        "opis_sprawy": (
            "Dokończenie dekretu Macieja Starzyńskiego: pozwane mają oddać 17 złt natychmiast ('instantanee') oraz 5 złt "
            "na Mszę św. za duszę matki i antecesorów aktora, po czym kwitacja. 'Sub eodem actu': sprawa Michała Posuniaka "
            "M.K. przeciwko Szymonowi Nowackiemu M.K. o nocną kradzież — dylacja do piątku na przedstawienie świadków."
        ),
        "kwoty_i_podatki": "17 złt (do rąk aktora) + 5 złt (na Mszę św.)",
        "transkrypcja": (
            "...sprawiedliwości nakazuie, ażeby unikaiąc obrazy Pana Boga, ażeby pozwane slachetnie urodzonemu aktorowi "
            "oddały z tey summy oddać powinny złot 17 per medium instantanee, a z tey summy slachetnie urodzony "
            "za duszę matki swoiey y jinnych antecessorów na Mszę Świętą złot 5. po odebraney summie aktor slachet: "
            "urodzony ma zaraz kwitować pozwane y odtąd slachetnie urodzony aktor do pozwanych pretensyi mieć nie będzie, "
            "obie strony tym Dekretem kontentowały się.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Michała Posuniaka MK: aktora sprawy osobiscie iedney, a pozwanego uczciwego "
            "Szymona Nowackiego MK: osobiscie z drugiey, a to racyone konfury nocney y zadania złodzieystwa, jako "
            "się aktor skarżył się przed sądem naszym, lecz pozwany odwiódł się na świadectwo, dla tey racyi sąd nasz "
            "daie dylacyą do piąntku następuiącego ażeby stawił świadków a dopiero sądu naszego surowa nastąpi "
            "Egzekucya, pod ktorą dylacyą obie strony bez pozwu stawać powinni.\n"
            "Sub eodem actu."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 448,
        "pagina": "fol. 220v",
        "data_rok": "1760 (13 X)",
        "osoby_i_podmioty": (
            "Mochel Rzeźnik [Moszek Rzeźnik] (starozakonny obywatel kraśnicki, aktor); "
            "Stanisław Tokarski (stolarz, pozwany); "
            "Grzegorz Zdybł (nabywca ogródka); "
            "Grzegorz Jardzik (PK, sprzedający ogródek); "
            "Matyasz Sulowiak (sąsiad miedzy); "
            "Pan Olechy (sąsiad miedzy); "
            "Antoni Sulik (ławnik kraśnicki, przy intromisji); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, przy intromisji); "
            "Franciszek Barankiewicz (ławnik kraśnicki, przy intromisji); "
            "Helena Stratkowicz (kwitowana); "
            "Marianna Łysakowa (kwitowana); "
            "Maciej Starzyński [Maciej Starzejowski] (kwitujący)"
        ),
        "kategoria": "Dylacja, intromisja i kwitacja",
        "opis_sprawy": (
            "Sprawa starozakonnego Mochla Rzeźnika przeciwko Stanisławowi Tokarskiemu stolarzowi o pobicie syna — dylacja "
            "do piątku na świadków. 'Sub eodem actu': intromisja Grzegorza Zdybła do kupionego ogródka pod zamczyskiem "
            "od Grzegorza Jardzika P.K. za 36 złt pol. (między miedzami Matyasza Sulowiaka i Pana Olechy), przy ławnikach "
            "Antonim Suliku, Antonim Pilaszkiewiczu i Franciszku Barankiewiczu. 'Sub eodem actu': początek kwitacji Heleny "
            "i Marianny przez Macieja Starzyńskiego (cd. na skanie #449)."
        ),
        "kwoty_i_podatki": "36 złt pol. (cena ogródka z kosztami)",
        "transkrypcja": (
            "W sprawie przez Starozakonnego Mochla Rzeźnika, syna obywat: krasni: aktora sprawy osobiscie iedney, a "
            "pozwanego uczciwego Stanisława Tokarskiego stolarza osobiscie z drugiey, a to racyone pobicia aktora "
            "syna jako się przed sądem naszym skarżyli, pozwany zaś odwiódł się na świadectwo dla tey racyi sąd nasz "
            "daie Dylacyą do piąntku następuiącego ażeby bez pozwu na termin następuiący stawali.\n"
            "Sub eodem actu.\n"
            "Intromissya wyprowadzona przez uczciwego Grzegorza Zdybła ktory kupił ogródek pod zamczyskiem u uczciwego "
            "Grzegorza Jardzika PK: za sumę złotych Pol: 36. z kosztami ktoren to ogródek leży między miedzami z jednej "
            "strony Matyasza Sulowiaka z drugiey strony Pana Olechy na tey jntromissyi byli sław: mężowie Anto: Sulik, "
            "Antoni Pilaszkiewicz, Fran: Barankiewicz ŁK:\n"
            "Sub eodem actu.\n"
            "Według Dekretu naznaczonego od sądu naszego uczciwe Helena y Marianna Stratkowskie uspokoiły slachetnie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 449,
        "pagina": "fol. 221r (przekr. 220)",
        "data_rok": "1760 (13 X i ok. 25 X)",
        "osoby_i_podmioty": (
            "Maciej Starzyński [Maciej Starzejowski] (szlachetnie urodzony, kwitujący, znak krzyża); "
            "Helena Stratkowicz (kwitowana); "
            "Marianna Łysakowa (kwitowana); "
            "Andrzej Janiczek (brat rodzony, manifestant); "
            "Wawrzyniec Janiczek (brat rodzony, manifestant); "
            "Antoni Panek (współmanifestant?); "
            "Wojciech Koza (PK, pozwany); "
            "Wiatrowa [nieboszczka Wiatrowa] (zmarła posiadaczka kwatery)"
        ),
        "kategoria": "Kwitacja i manifestacja",
        "opis_sprawy": (
            "Dokończenie kwitacji Macieja Starzyńskiego (+) dla Heleny i Marianny (z dopiskiem o anulowaniu ewentualnie "
            "znalezionej karty długu). Nowa sesja: ante Festum SS. Symonis et Judae (przed 28 X 1760 r.) — manifestacja "
            "braci Andrzeja i Wawrzyńca Janiczków (z Antonim Pankiem) przeciwko Wojciechowi Kozie P.K., który trzyma "
            "kwaterę pola po nieboszczce Wiatrowej (cd. na skanie #450)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...slachetnie urodzonego Jgomości Pana Macieia Starzejowskiego wyżey wyrażone Helenę y Mariannę ich "
            "sukcessorów wiecznemi czasy kwituie jako do tychże więcey nie ma pretensyi na co dla lepszey wiary jako "
            "nie umieiący pisać znakiem krzyża świętego utwierdza slachetnie urodzony.\n"
            "Maciey Starzejowski (+).\n"
            "Maciey Starzowski, jeżeliby kiedy znalazła kartę anihilat.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: ante Festum Sancti Symonis et Judae proxima 1760 anno.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwi Andrzey y Wawrzyniec Janiczkowie tudzież "
            "do jmięnia tegoż należący uczciwy Antoni Panek, bracia prawie rodzeni po jednej wątrobie leżący y maiąc "
            "krzywdę solennie y iak naysolenniey manifestuią się y protestuią przeciwko uczciwego Woyciecha Kozy PK: "
            "ktory kwaterę pola trzyma po żonie swoiey nieboszczce Wiatrownej ktoren..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 450,
        "pagina": "fol. 221v",
        "data_rok": "1760 (ok. 25 X)",
        "osoby_i_podmioty": (
            "Andrzej Janiczek (manifestant, sukcesor); "
            "Wawrzyniec Janiczek (manifestant, sukcesor); "
            "Wojciech Koza (PK, pozwany); "
            "Wiatrowa [nieboszczka żona Wojciecha Kozy] (zmarła)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Dokończenie manifestacji braci Andrzeja i Wawrzyńca Janiczków przeciwko Wojciechowi Kozie P.K., który bez "
            "intromisji i donacji od sukcesorów trzyma od kilku lat kwaterę pola po nieboszczce żonie swojej (Wiatrowej), "
            "do której jedynymi sukcesorami są Janiczkowie."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...ktoren był wstępien do tey kwatery y w dożywotnem stanie ożeniwszy się z nią wyżey wyrażoną Wiatrowną, "
            "a ta kwatera zowie się Janiczkowska, manifestantów Dziadka, y do tey kwatery Woyciech Koza żadney nie ma "
            "pretensyi, ponieważ nieboszczka żona jego nieraz mówiła Woyciechu na tey kwaterze postaw przynaymniey "
            "jaki chliwek gdyż swego czasu nie będziesz sukcessorem po moiey śmierci, ponieważ Janiczkowie są tey "
            "kwatery sukcessorami, o ktorą pretensyą swoiey strony tey kwatery manifestantowie maią krzywdę tak wielką, "
            "ponieważ bez tytułu lat trzymał wyżey wyrażony Woyciech Koza y z tey kwatery pożytek brał, a sukcessorowie "
            "żadnego pożytku nie mieli, do tego jntromissyi nie wyprowadził ani od sukcessorów tey kwatery nie odebrał "
            "donacyi, a teraź manifestanci lubo nie pamiętaiąc lat swoich, przyszedłszy do rozumu swego jako prawdziwi "
            "sukcessorowie po Dziadku swoim maiąc sukcessyą jako naysolenniey przeciwko tego manifestuią się y protestuią."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part18.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
