import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part7.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 151,
        "pagina": "fol. 74r",
        "data_rok": "1759",
        "osoby_i_podmioty": "Antoni Pyzik (Uczciwy przedmieszczanin kraśnicki, manifestant); Szymon Antonik (Sławetny pozwany); Żona Szymona Antonika (Pozwana)",
        "kategoria": "Manifestacja / Obraza chorego",
        "opis_sprawy": "Manifestacja Antoniego Pyzika przedmieszczanina kraśnickiego przeciwko Szymonowi Antonikowi i jego żonie o niewykonanie dekretu sądowego oraz o złośliwe nachodzenie ciężko chorego manifestanta po przyjęciu przezeń Sakramentów Świętych (ciąg dalszy na fol. 74v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 74r]\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Antoni Pyzik Przedmieszczanin Kraśnicki solenie y iak naysolemniey manifestował się y protestował przeciwko Sł[awetnemu] Szymonowi Antonikowi y zonie Jego, poniewasz po dekrecie przez Sąd nasz nastąpionym, tenze Antoni Pyzik tak o dekret iako y o krzywdy sobie poczynione zadney od tegoż Szymona Antonika nie maiąc satysfakcyi y zadosyć uczynienia, ale owszem po tym dekrecie y po rozgodzeniu tak wielkiey wady, gdy tenże Manifestant ciężko zachorował, żona tegoż Szymona Antonika przyiowszy do domu Manifestanta, y przybywszy w te słowa muwila, niechciałeś się zemną pogodzić, otoz cię Pan Bog skarał, żeś ciężko zachorował, y po przyjęciu Sakramentow Swiętych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 152,
        "pagina": "fol. 74v",
        "data_rok": "1759",
        "osoby_i_podmioty": "Antoni Pyzik (Strona ugody); Szymon Antonik (Strona ugody); Wojciech Ćwich (Uczciwy przyjaciel rozjemca); Marcin Zdybł [Zdyb] (Uczciwy przyjaciel rozjemca)",
        "kategoria": "Manifestacja / Komplanacja",
        "opis_sprawy": "Dokończenie manifestacji Antoniego Pyzika przeciw żonie Szymona Antonika. Następnie ugoda między Antonim Pyzikiem a Szymonem Antonikiem zawarta za pośrednictwem przyjaciół Wojciecha Ćwicha i Marcina Zdybła pod karą 4 funtów wosku na światło kościelne albo 300 plag cielesnych i 6 tygodni wieży (ciąg dalszy na fol. 75r).",
        "kwoty_i_podatki": "4 funty wosku na światło / 300 plag / 6 niedziel wieży",
        "transkrypcja": (
            "[fol. 74v]\n"
            "...w domu moim mnie znaydziesz, co niechcącz cierpieć Manifestant tey swey krzywdy, o ktorą solenie protestatur et manifestatur.\n"
            "Sub eodem actu\n"
            "Stanąwszy przed Urzędem naszym Uczciwi Antoni Pyzik z iedney, a Szymon Antonik zdrugiey strony, ktorzy obadwa na fundamencie przyiacioł sobie przydanych to iest Uczciwych Woyciecha Ćwicha y Marcina Zdybła do takowey przystąpili zgody y konplanacyi: iż cokolwiek między niemi dotąd zaszło, to wszystko w niepamięć puszczaią, y ieżeliby ktory z nich ieden drugiego odtąd słowy iakiemi nieuczciwemi wazył się lżyć, tedy za takowe lżenie powinien będzie dać do kościoła na światło wosku funtow 4 albo kary cielesney razow 300 nieodmiennych y wieży niedziel 6, a co się tycze kosztów prawnych, tedy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 153,
        "pagina": "fol. 75r",
        "data_rok": "1759",
        "osoby_i_podmioty": "Antoni Pyzik (Strona ugody, podpis krzyżykiem); Szymon Antonik (Strona ugody, podpis krzyżykiem); Frydor Kowalczyk [Fiedor Kowalczyk] (Uczciwy posiadacz na Piaskach, zastawiający); Kazimierz Tokarski (Uczciwy wierzyciel z dekretu)",
        "kategoria": "Ugoda / Zastaw ogrodu",
        "opis_sprawy": "Zakończenie ugody Antoniego Pyzika z Szymonem Antonikiem opatrzone ich znakami krzyża. Następnie wpis zastawny Fiedora Kowalczyka z Przedmieścia Piasków, który na poczet spłaty 25 zł zasądzonych Kazimierzowi Tokarskiemu zastawia swój ogród na Piaskach (ciąg dalszy na fol. 75v).",
        "kwoty_i_podatki": "25 złt (dług z dekretu)",
        "transkrypcja": (
            "[fol. 75r]\n"
            "...każdy przy swoich kosztach zostać ma, na co dla lepszey wiary rękami swemi przez znak krzyża Swiętego podpisuią się:\n"
            "Antoni Pyzik (+)\n"
            "Szymon Antonik (+)\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Fiedor Kowalczyk na Przedmieściu Piaskach posiadacz, ktory maiąc dekret za sobą ferowany przeciwko Uczciwemu Kazimierzowi Tokarskiemu o złt 25, a nie mogąc tychże złt 25 zapłacić, przeto za radą y pozwoleniem Urzędu naszego zastawia swoy ogrod leżący na Przedmieściu Piaskach między miedzami z iedney strony..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 154,
        "pagina": "fol. 75v",
        "data_rok": "1759 (5 XI)",
        "osoby_i_podmioty": "Frydor Kowalczyk [Fiedor Kowalczyk] (Uczciwy zastawiający, podpis krzyżykiem); Stanisław Wolak (Uczciwy zastawnik, podpis krzyżykiem); Michał Krzywicki [Michał Ignacy Krzywicki] (Sławetny wójt kraśnicki); Szymon Frankiewicz (Sławetny burmistrz kraśnicki)",
        "kategoria": "Zastaw ogrodu / Sesja sądowa",
        "opis_sprawy": "Dokończenie zapisu zastawnego ogrodu Fiedora Kowalczyka dla Stanisława Wolaka w kwocie 25 zł (z odsetkiem do 32 zł) na 6 lat, w obecności wójta Michała Ignacego Krzywickiego i burmistrza Szymona Frankiewicza. Poniżej nagłówek sesji sądu wójtowsko-ławniczego z poniedziałku po Wszystkich Świętych (5 XI 1759 r.) i początek manifestacji (ciąg dalszy na fol. 76r).",
        "kwoty_i_podatki": "25 złt / 32 złt (z procentem, na lat 6)",
        "transkrypcja": (
            "[fol. 75v]\n"
            "...y z drugiey strony drogą, Uczciwemu Stanisławowi Wolakowi w summie złt 25, z procentem przyrastaiącym do złt 32, do wytrzymania na lat 6 od daty ninieyszey, po ktorych wyściu wolno będzie temuż Fiedorowi Kowalczykowi wykupić, a tymczasem żadnych podatkow od tego ogrodu dawać nie powinien, tylko Stanisław Wolak, co się stało przy bytności Sł[awetnego] Michała Ignacego Krzywickiego Woyta y Szymona Frankiewicza Burmistrza Kraśnickich:\n"
            "Frydor Kowalczyk (+)\n"
            "Stanisław Wolak (+)\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria Secunda post Festum SS. Omnium 1759 Anno.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 155,
        "pagina": "fol. 76r",
        "data_rok": "1759 (5 XI)",
        "osoby_i_podmioty": "Andrzej Rzatkowski (Exaktor kraśnicki, poszkodowany); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, manifestant); Jakub Bielecki (Uczciwy przedmieszczanin kraśnicki, manifestant); Matyasz Łypa (Młodzian, syn Wojciecha, pozwany); Wojciech Łypa (Ojciec Matyasza)",
        "kategoria": "Manifestacja / Obdukcja pobicia",
        "opis_sprawy": "Manifestacja oraz obdukcja sądowa exaktora Andrzeja Rzatkowskiego, Łukasza Pałki i Jakuba Bieleckiego przeciwko młodzianowi Matyaszowi Łypie (synowi Wojciecha), który nie stawił się do zapłacenia podatków, a przy egzekucji pobił exaktora, rozciął mu wargę i ugryzł go zębami w prawą rękę (ciąg dalszy na fol. 76v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 76r]\n"
            "...Uczciwi Andrzej Rzatkowski Exaktor, Łukasz Pałka y Jakub Bielecki przedmieszczanie Kraśniccy solenie y iak naysolemniey manifestowali się y protestowali przeciwko Matyaszowi Łypie młodzianowi, synowi Woyciecha Łypy, iż będąc tenże Matyasz Łypa pozwany do Urzędu naszego dla złożenia rachunków y zapłacenia podatkow, nie stanął, a potym gdy Exaktor z temiż pomocnikami przyszedł do domu jego, porwał się tenże Matyasz Łypa do bicia y tegoż Andrzeja Rzatkowskiego Exaktora w twarz uderzył, wargę mu przeciął, na twarzy krwawe znaki poczynił, y za prawą rękę zębami ukąsił, co wszystko Urząd nasz wizyą oglądał, jako się na tymże..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 156,
        "pagina": "fol. 76v",
        "data_rok": "1759 (5 XI)",
        "osoby_i_podmioty": "Andrzej Rzatkowski (Exaktor, manifestant); Łukasz Pałka (Poszkodowany, manifestant); Jakub Bielecki (Znieważony, manifestant); Matyasz Łypa (Sprawca); Wojciech Szubertowski (Uczciwy świadek); Grzegorz Jardzik (Uczciwy świadek); Kazimierz Tokarski (Uczciwy kwitujący, podpis krzyżykiem); Frydor Kowalczyk [Fiedor Kowalczyk] (Uczciwy płacący); Antoni Tokarz (Uczciwy świadek kwitacji); Józef Jardzik (Uczciwy świadek kwitacji)",
        "kategoria": "Manifestacja / Kwitacja",
        "opis_sprawy": "Dokończenie manifestacji przeciw Matyaszowi Łypie (uderzenie Łukasza Pałki, znieważenie Jakuba Bieleckiego słowem „głównik” przy świadkach Wojciechu Szubertowskim i Grzegorzu Jardziku). Poniżej kwitacja Kazimierza Tokarskiego z odbioru 25 zł od Fiedora Kowalczyka przy Antonim Tokarzu i Józefie Jardziku.",
        "kwoty_i_podatki": "25 złt (kwitacja)",
        "transkrypcja": (
            "[fol. 76v]\n"
            "...Exaktorze krwawe znaki okazały; tudziesz Łukasz Pałka skarżył się iż go tenże Matyasz Łypa za ucho uderzył, a Jakubowi Bieleckiemu zadał sromotne słowa nazywaiąc go głównikiem, przy ktorych to rzeczach byli świadkowie Uczciwi Woyciech Szubertowski y Grzegorz Jardzik, o ktory gwałt y krzywdy swoie Manifestanci solenie protestati sunt.\n"
            "Sub eodem actu\n"
            "Stanąwszy personaliter Uczciwy Kazimierz Tokarski przedmieszczanin Kraśnicki zeznał dobrowolnie przed Urzędem naszym, iż odebrał od Uczciwego Fiedora Kowalczyka zupełną summę złt 25 z dekretu sobie przysądzoną, y z teyże summy tegoż Fiedora Kowalczyka wiecznemi czasy kwituie przy bytności Uczciwych Antoniego Tokarza y Jozefa Jardzika:\n"
            "Kazimierz Tokarski (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 157,
        "pagina": "fol. 77r",
        "data_rok": "1759 (6 XI)",
        "osoby_i_podmioty": "Maciej Lonart [Maciey Lonart] (Uczciwy młodzian, poszkodowany); Andrzej Rzatkowski (Exaktor, obwiniony); Łukasz Pałka (Obwiniony); Jakub Bielecki (Obwiniony); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, manifestant); Marcin Koza (Uczciwy pozwany); Józef Koza (Syn Marcina, pozwany)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Wpis z wtorku po Wszystkich Świętych (6 XI 1759 r.): obdukcja młodziana Macieja Lonarta z Przedmieścia Kraśnickiego pobitego przez exaktora Andrzeja Rzatkowskiego, Łukasza Pałkę i Jakuba Bieleckiego (krwawe ślady na policzku, zdrap na nosie, wyrwane włosy). Następnie początek manifestacji Antoniego Panka przeciw Marcinowi Kozie i jego synowi Józefowi (ciąg dalszy na fol. 77v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 77r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 3tia post Festum Sanctorum Omnium proxima Anno Domini 1759.\n"
            "Stanąwszy personaliter Uczciwy Maciey Lonart młodzian z Przedmieścia Kraśnickiego, ktory obdukcyą przed Urzędem naszym uczynił, iako go Uczciwi Andrzej Rzatkowski Exaktor, Łukasz Pałka y Jakub Bielecki bez żadney przyczyny pobili, iako na nim znaki krwawe na lewey stronie na iagodzie, na nosie zdrap krwawy y włosów z głowy wytarganych niemało Urząd nasz widział, o co tenże Maciey Lonart protestatur.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Antoni Panek Przedmieszczanin Kraśnicki solenie manifestował się przeciwko Uczciwemu Marcinowi Kozie y synowi jego Jozefowi Kozie, iż oni nie będąc posłusznemi rozkazowi Urzędu naszego nie stanęli do prawa, ale..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 158,
        "pagina": "fol. 77v",
        "data_rok": "1759 (9 XI)",
        "osoby_i_podmioty": "Antoni Panek (Manifestant); Marcin Koza (Pozwany); Józef Koza (Pozwany); Ordynat Zamoyski [JW Sędzia Ordynacji Zamoyskiej] (Urząd wydający uniwersał); Izaak Boruchowicz (Niewierny obywatel kraśnicki); Stanisław Jarzycki [Pan Stanisław z Popkowic] (Zastawiający z Popkowic)",
        "kategoria": "Manifestacja / Taksa zastawu",
        "opis_sprawy": "Dokończenie manifestacji Antoniego Panka przeciw Marcinowi i Józefowi Kozom o pozywanie go do dworu stróskiego wbrew uniwersałowi JW Sędziego Ordynacji Zamoyskiej. Poniżej wpis z piątku przed św. Marcinem (9 XI 1759 r.): taksa zastawu przyniesionego przez Żyda Izaaka Boruchowicza, a zastawionego przez pana Stanisława z Popkowic (ciąg dalszy taksy na fol. 78r).",
        "kwoty_i_podatki": "4 złt (żupan); 1 złt (czapka); 2 złt 15 gr (pas)",
        "transkrypcja": (
            "[fol. 77v]\n"
            "...pociągaiąc Manifestanta do dworu Stróskiego przeciwko wyraźnemu Uniwersałowi J[aśnie] W[ielmożnego] Sędziego Ordynacyi Zamoyskiey, przez co wielkie szkody y koszta ponosi, o ktorą krzywdę swoię Manifestant solenie protestatur.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta ante Festum Sancti Martini Pontificis proxima 1759 Anno.\n"
            "Taxa zastawu przyniesionego od niewiernego Izaaka Boruchowicza obywatela Kraśnickiego, ktory to zastaw był zastawiony przez Pana Stanisława Jarzyckiego z Popkowic:\n"
            "Naprzod żupan granatowy lisowski podarty złt 4\n"
            "Czapka czerwona z garuskiem złt 1\n"
            "Pas harasowy czerwony złt 2 gr 15"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 159,
        "pagina": "fol. 78r",
        "data_rok": "1759 (9 XI)",
        "osoby_i_podmioty": "Maciej Lonart [Matyasz Lonart] (Młodzian, manifestant); Andrzej Rzatkowski (Sławetny exaktor, pozwany); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, pozwany); Józef Laska (Uczciwy przedmieszczanin kraśnicki, wnioskodawca wizji); Szymon Pniewowski (Sławetny ławnik); Franciszek Barankiewicz (Sławetny ławnik); Wojciech Pora (Uczciwy przedmieszczanin kraśnicki, świadek graniczny); Marcin Rymarczyk (Uczciwy przedmieszczanin kraśnicki, sąsiad); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, sąsiad)",
        "kategoria": "Taksa zastawu / Manifestacja / Wizja gruntu",
        "opis_sprawy": "Dokończenie taksy sukmany siwej (6 zł) i pasa (2 zł 15 gr) z Popkowic. Następnie druga manifestacja młodziana Matyasza Lonarta przeciw exaktorowi Andrzejowi Rzatkowskiemu i Łukaszowi Pałce o niestawiennictwo w sądzie i powtórne pobicie. Poniżej początek wizji gruntu Józefa Laski przez ławników Szymona Pniewowskiego i Franciszka Barankiewicza oraz sąsiadów Wojciecha Porę, Marcina Rymarczyka i Antoniego Panka (ciąg dalszy na fol. 78v).",
        "kwoty_i_podatki": "6 złt (sukmana); 2 złt 15 gr (pas)",
        "transkrypcja": (
            "[fol. 78r]\n"
            "Sub eodem actu\n"
            "Taxa sukmany siwey złot 6, pas taxa złot 2 gro 15. Ta sukmana siwa y pas z Popkowic chototy zastawione.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi przysięgłemi stanąwszy personaliter Matyasz Lonart młodzian solenie y iak naysolemniey manifestował się y protestował przeciw Sł[awetnemu] Andrzejowi Rzatkowskiemu Exaktorowi y Uczciwemu Łukaszowi Pałce Przed[mieszczaninowi] Kraśn[ickiemu], oto iż będąc pozwani nie stanęli do Sądu, na ktorych ma pretensyą y powtórnie bili Manifestanta y poniewierali y muwili te słowa: biey y wywlecz iako psa, o ktorą krzywdę swoię Manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Wizya gruntu Uczciwego Jozefa Laski P[rzedmieszczanina] K[raśnickiego], ktory uprosiwszy sobie z Urzędu Woytowskiego Sł[awetnych] Mężow Szymona Pniewowskiego, Franciszka Barankiewicza Ławnikow y innych sąsiadow Uczciwych Woyciecha Porę, Marcina Rymarczyka, Antoniego Panka Przed[mieszczan] Kraś[nickich], a osobliwie Woyciech Pora pamięta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 160,
        "pagina": "fol. 78v",
        "data_rok": "1759 (13 XI)",
        "osoby_i_podmioty": "Józef Laska (Właściciel gruntu); Wojciech Pora (Świadek od 40 lat); Michał Stachowicz (Pracowity poddany Kanoników Regularnych, sprawca); Kanonicy Regularni Lateraneńscy w Kraśniku [Wielebni Ojcowie Kanonicy Regularni] (Zwierzchność); Matyasz Latosiewicz (Uczciwy młodzian, manifestant); Grzegorz Pilaszkiewicz (Sławetny pozwany)",
        "kategoria": "Wizja gruntu / Manifestacja",
        "opis_sprawy": "Dokończenie wizji gruntu Józefa Laski: Wojciech Pora zaświadczył o 40-letniej dawności miedzy zaoranej wraz z drogą przez Michała Stachowicza, poddanego Kanoników Regularnych, który znieważył urząd na wizji, porwał się do cepów i zagrodził drogę publiczną. Poniżej wpis z wtorku po św. Marcinie (13 XI 1759 r.): początek manifestacji młodziana Matyasza Latosiewicza przeciw Grzegorzowi Pilaszkiewiczowi (ciąg dalszy na fol. 79r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 78v]\n"
            "...iako od lat 40 lub więcey miedza dawna była y nigdy nietykana, ktorą tą miedzę w rękę wzięli, iako miedza poorana y droga wyży wyrażonego Jozefa Laski zorana na pół od Pracowitego Michała Stachowicza poddanego Wielebnych Oycow Kanonikow Regularnych, y tym się nie kontentuiąc Urząd cały będący na wizyi posponował, także y pospólstwo mowiąc te słowa: całuycie mnie w smutny otwarz, y na ostatek do cepow porwał się w nie dayże przy oraniu miedzy y gruntu Prześwietnemu Michałowi Stachowiczowi także drogę publiczną zagrodził.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 3tia post Festum Sancti Martini proxima Anno Domini 1759 Anno.\n"
            "Przed Urzędem y Aktami ninieyszemi U[czciwy] stanąwszy personaliter U[czciwy] Matyasz Latosiewicz młodzian solenie y iak naysolemniey manifestował się y protestował przeciwko Sł[awetnemu] Grzegorzowi Pilaszkiewiczowi oto iako niegodziwie Manifestanta poniewierał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 161,
        "pagina": "fol. 79r",
        "data_rok": "1759 (21 XI)",
        "osoby_i_podmioty": "Matyasz Latosiewicz (Manifestant, syn Pilaszkiewicza); Grzegorz Pilaszkiewicz (Ojciec, pozwany); Antoni Sulikowski (Posłaniec z obysłaniem); Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, aktor); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Manifestacja / Sprawa o kłódkę i szkodę",
        "opis_sprawy": "Dokończenie manifestacji Matyasza Latosiewicza przeciw Grzegorzowi Pilaszkiewiczowi oraz relacja wysłanego z obysłaniem Antoniego Sulikowskiego (Pilaszkiewicz oświadczył, że jako ojciec miał prawo go ukarać). Poniżej wpis ze środy przed św. Katarzyną (21 XI 1759 r.): początek sprawy Mikołaja Nowaka przeciw Antoniemu Pance o zepsucie kłódki i wypuszczenie bydła oraz gęsi z cudzego gruntu (ciąg dalszy na fol. 79v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 79r]\n"
            "...wirał y bił iako się komu podobało na gospodzie nie maiąc żadney pretensyi więc użalaiąc się przed Urzędem naszym a do tego maiąc krzywdę iterum manifestat et protestat. Do obysłania stanął Antoni Sulikowski, z ktorym obysłano, w ktorey materyi tenże sam Grzegorz Pilaszkiewicz temuż sąsiadowi mowit że elim pobił to iemu po prawie jeżeli krzywdę ma poniewasz synem moim iest.\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasn[icense] Feria 4ta ante Festum SS. Catharinae Virginis et Marti[ris] proxima Anno 1759.\n"
            "W sprawie przez Uczciwego Mikołaja Nowaka Przed[mieszczanina] Kraśn[ickiego] aktora sprawy z iedney, a pozwanego Uczciwego Antoniego Panki P[rzedmieszczanina] K[raśnickiego] z drugiey, a to racyą kłudki zepsowaney y w obcencyi gruntu cudzego y wypuszczenia bydła y gęsi, iako iusz pozwany przed Sądem naszym przyznał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 162,
        "pagina": "fol. 79v",
        "data_rok": "1759 (21 XI)",
        "osoby_i_podmioty": "Mikołaj Nowak (Uczciwy aktor); Antoni Panek (Pozwany); Ordynat Zamoyski [JW Pan Sędzia] (Instancja apelacyjna); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret / Sprawa o pobicie",
        "opis_sprawy": "Dekret w sprawie Mikołaja Nowaka przeciw Antoniemu Pance: pozwany ma zwrócić koszty naprawy kłódki i procesu, zapłacić 2 grzywny sądowi, przeprosić aktora i iść na więzienie do czasu uiszczenia; sąd odmówił mu apelacji do JW Sędziego. Następnie początek sprawy Mikołaja Nowaka przeciw Wojciechowi Pałce o pobicie mimo wcześniejszego dekretu i ugody przyjacielskiej (ciąg dalszy na fol. 80r).",
        "kwoty_i_podatki": "2 grzywny Sądowi + koszta prawne",
        "transkrypcja": (
            "[fol. 79v]\n"
            "...iako to zrobił y kłudkę odiął od chliwa, aktor skarżył się przed Sądem naszym iż pozwany zepsuł y też samą kłudkę aktor reperował y kilkanaście razy pozwanego pozywał do Sądu, y na rożne expensa prawne aktor spendował osobliwie unikaiąc obrazy Pana Boga. Sąd nasz nakazuie ażeby pozwany za zepsucie kłudki kwotę re[paracyi] y prawne koszta ma dać, grzywien dwie Sądowi pewnie, y aktorowi względem ostrego słowa ma uczynić deprekacyą, po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie y puty siedzieć będzie pokiey strony y Sądu nie uspokoi mocą zwierzchności naszey przykazuiemy. Aktor kontentował się Dekretem, pozwany zaś lubo appellował do przykładu Jaśnie Wiel[możnego] Pana Sędziego, ale Sąd nasz nie pozwolił.\n"
            "Sub eodem actu\n"
            "W sprawie przez Uczciwego Mikołaja Nowaka P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego Uczciwego Woyciecha Pałki P[rzedmieszczanina] K[raśnickiego] z drugiey, a to racyą pobicia aktora przez pozwanego, w ktory materyi był dekret y takis stanął ażeby ich przyiaciele pogodzili, pozwany stawaiąc..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 163,
        "pagina": "fol. 80r",
        "data_rok": "1759 (21 XI)",
        "osoby_i_podmioty": "Mikołaj Nowak (Aktor); Wojciech Pałka (Pozwany); Ordynat Zamoyski [JW Jegomość Pan Sędzia] (Instancja apelacyjna); Szlama (Starozakonny obywatel kraśnicki, aktor); Jan Zdybł [Jan Zdybeł] (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret / Sprawa handlowa o skóry",
        "opis_sprawy": "Dokończenie dekretu w sprawie Mikołaja Nowaka przeciw Wojciechowi Pałce: pozwany ma zapłacić 3 grzywny aktorowi i 2 grzywny sądowi, przeprosić aktora i udać się do więzienia (apelacja odrzucona). Poniżej początek sprawy Żyda Szlamy przeciw mieszczaninowi Janowi Zdybłowi o zerwanie targu na skóry baranie pod pretekstem upicia (ciąg dalszy na fol. 80v).",
        "kwoty_i_podatki": "3 grzywny aktorowi + 2 grzywny Sądowi",
        "transkrypcja": (
            "[fol. 80r]\n"
            "...lecz aktor skarżył się przed Sądem naszym iż dotego czasu nieuspokoiony według komplanacyi, iako y pozwany przyznał się przed Sądem naszym. Sąd nasz skłoniwszy do sprawiedliwości nakazuie ażeby pozwany lubo by powinien więcey zapłacić, aktorowi ma dać grzywien trzy Sądowi grzywien dwie i potym aktorowi przez ludzi uczynić deprekacyą, poniewasz Sąd nasz komplanacyi przyiacielskiey nie kasuiąc po przeczytanym dekrecie pozwany ma puść na dobrowolne więzienie y puty siedzieć będzie pokiey strony y Sądu nie uspokoi mocą zwierzchności naszey przykazuiemy. Aktor kontentował się Dekretem, pozwany lubo appellował do Jaśnie Wiel[możnego] J[ego]mości Pana Sędziego, lecz Sąd nasz nie pozwolił.\n"
            "Sub eodem actu\n"
            "W sprawie przez Starozakonnego Szlamę Obywatela Kraś[nickiego] aktora sprawy z iedney, a pozwanego Uczciwego Jana Zdybła Mie[szczanina] Kraśnickiego z drugiey, a to racyą kupionych skur baranich, iako pozwany sam się przyznał przed Sądem naszym że kupił, targ uczynił z aktorem, aktor skarżył się przed Sądem naszym że mnie stargował a potym pozbawił. Lecz pozwany exkurował się iakoby stargował lecz w ten czas był podpity y dlatego tych skur nie kupił. Sąd nasz skłoniw-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 164,
        "pagina": "fol. 80v",
        "data_rok": "1759 (23 XI)",
        "osoby_i_podmioty": "Szlama (Starozakonny aktor); Jan Zdybł [Jan Zdybeł] (Pozwany); Wawrzyniec Paluchowski (Uczciwy mistrz murarski, mieszczanin sieniawski, szwagier Kaczorowskiego); Józef Kaczorowski (Uczciwy młodzian, mieszczanin sieniawski, manifestant); Kazimierz Michalski (Uczciwy mistrz murarski, mieszczanin sieniawski, pozwany); Lejbuś [Laybuś] (Niewierny obywatel kraśnicki)",
        "kategoria": "Dekret / Manifestacja o zniesławienie",
        "opis_sprawy": "Dokończenie dekretu w sprawie Szlamy przeciw Janowi Zdybłowi (zwrot kosztów, 1 grzywna dla sądu i przeprosiny). Poniżej wpis z piątku przed św. Katarzyną (23 XI 1759 r.): manifestacja sieniawskiego mistrza murarskiego Wawrzyńca Paluchowskiego i jego szwagra Józefa Kaczorowskiego przeciw mistrzowi murarskiemu Kazimierzowi Michalskiemu o publiczne pomówienie Kaczorowskiego o kradzież czapki w domu kraśnickiego Żyda Lejbusia (ciąg dalszy na fol. 81r).",
        "kwoty_i_podatki": "1 grzywna Sądowi + koszta prawne",
        "transkrypcja": (
            "[fol. 80v]\n"
            "...szy się do sprawiedliwości nakazuie ażeby pozwany za zawód aktora koszta prawne y iego zawód ma dać grzywnę iednę Sądowi y aktora powinien przeprosić.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 6ta ante Festum Sact[ae] Catharinae Virginis et Martiris proxima Anno Domini 1759.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwi Wawrzyniec Paluchowski kunsztu Mularskiego Magister Mies[zczanin] Sieniawski tudzież Uczciwy Jozef Kaczorowski młodzian z tegosz miasta obywatel, solenie y iak naysolemniey manifestowali y protestowali przeciw Uczciwego Kazimierza Michalskiego tegosz kunsztu Mularskiego Magistra Mieszcza[nina] Sieniawskiego, ktory zapomniawszy boiaźni Pana Boga y miłości bliźniego, nie wiedzieć z iakiey racyi zadał Jozefowi Kaczorowskiemu swogrowi Wawrzyńca Paluchowskiego złodzieystwo iakoby miał u niewiernego Laybusia obyw[atela] Kraśn[ickiego] ukraść czapkę, y publicznie w domu tegosz żyda wołał na głos po żydowsku gancw, a po..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 165,
        "pagina": "fol. 81r",
        "data_rok": "1759 (23 XI)",
        "osoby_i_podmioty": "Wawrzyniec Paluchowski (Mistrz murarski, mieszczanin sieniawski); Józef Kaczorowski (Młodzian, manifestant); Kazimierz Michalski (Mistrz murarski, mieszczanin sieniawski, kontrmanifestant); Bartłomiej Michalski (Uczciwy mistrz murarski)",
        "kategoria": "Manifestacja / Kontrmanifestacja",
        "opis_sprawy": "Dokończenie manifestacji Wawrzyńca Paluchowskiego i Józefa Kaczorowskiego przeciw Kazimierzowi Michalskiemu. Poniżej kontrmanifestacja Kazimierza Michalskiego przeciw Wawrzyńcowi Paluchowskiemu, w której broni się przed zarzutem zniesławienia i wysuwa roszczenia o rękojmię Paluchowskiego za Bartłomieja Michalskiego (ciąg dalszy na fol. 81v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 81r]\n"
            "...tym mowit po polsku złodziei w ktory materyi Manifestanci maiąc tak wielką krzywdę y honoru swego lezyi iterum atque iterum manifestat et protestat y do tego Wawrzyniec Paluchowski mowi te słowa: Kazimierz Michalski Jozefowi Kaczorowskiemu rękoymię dawał z potwarzą tak y w Kraśniku wstydzić nie będzie się szydził.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Kazimierz Michalski Mieszczanin Sieniawski solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwego Wawrzyńca Paluchowskiego kunsztu Mullarskiego Magistra, poniewasz lubo był Manifestant pozwany do Urzędu Burmistrzowskiego, exkurował się żem ia nie zadał złodzieystwa tylko mowił że mogł Jozef Kaczorowski czapkę schować, y do tego maiąc krzywdę swoie Manifestant przed Magistratem naszym skarżył się że Uczciwy Wawrzyniec Paluchowski ręczył za Uczciwym Bartło..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 166,
        "pagina": "fol. 81v",
        "data_rok": "1759 (23 XI)",
        "osoby_i_podmioty": "Kazimierz Michalski (Manifestant); Bartłomiej Michalski (Mistrz murarski); Wawrzyniec Paluchowski (Ręczyciel); Sora (Żydówka, wierzycielka); Pan Architekt (Wierzyciel); Krzysztof Wąsik [Wąsyk] (Uczciwy przedmieszczanin kraśnicki, manifestant); Maria Wiatrówna [Marya Wiatrowna] (Uczciwa panna, pozwana)",
        "kategoria": "Kontrmanifestacja / Manifestacja",
        "opis_sprawy": "Dokończenie manifestacji Kazimierza Michalskiego z wyszczególnieniem roszczeń o 11 tynfów (5 z roboty w Liśniku, 3 u Sory żydówki, 3 u Pana Architekta) poręczonych przez Wawrzyńca Paluchowskiego za Bartłomieja Michalskiego. Poniżej manifestacja Krzysztofa Wąsika przedmieszczanina kraśnickiego przeciw pannie Marii Wiatrównie o bezpodstawne pomówienia.",
        "kwoty_i_podatki": "5 tynfów (Liśnik); 3 tynfy (Sora); 3 tynfy (Architekt)",
        "transkrypcja": (
            "[fol. 81v]\n"
            "...mieiem Michalskim kunsztu Mularskiego Magistrem, do ktorego Manifestant ma pretensyą naprzod tynfow 5 z roboty w Liśniku, także tynfow 3 u Sory żydówki, u Pana Architekta także tynfow 3 za Bartłomieia Michalskiego ręczył Uczciwy Wawrzyniec Paluchowski, o ktorą krzywdę swoię iako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Krzysztof Wąsik P[rzedmieszczanin] K[raśnicki] solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwey Maryi Wiatrowney Panny, ktora nie wiedzieć z iakiey racyi manifestowała nazwała w takie zmyślne gady, w ktorey materyi manifestant dowodziec będzie, o co iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 167,
        "pagina": "fol. 82r",
        "data_rok": "1759 (4 XII)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Uczciwy przedmieszczanin kraśnicki, taksator); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, taksator); Bartłomiej Obyła (Uczciwy przedmieszczanin kraśnicki, taksator); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, sprzedający); Marcin Drozdek (Uczciwy sąsiad miedzy); Łukasz Rymarz (Sąsiad miedzy)",
        "kategoria": "Taksa źrebka / Sprzedaż pola",
        "opis_sprawy": "Taksa rocznego źrebka kasztanowatego oszacowanego na 13 zł (opłata od taksy 1 zł 6 gr) przez Tomasza Młynarczyka, Łukasza Pałkę i Bartłomieja Obyłę. Poniżej wpis z wtorku po św. Andrzeju (4 XII 1759 r.): początek zapisu sprzedaży kwatery pola na Przedmieściu Zarzeczu między miedzami Marcina Drozdka i Łukasza Rymarza przez Wojciecha Pałkę (ciąg dalszy na fol. 82v).",
        "kwoty_i_podatki": "13 złt (taksa źrebka); 1 złt 6 gr (od taksy)",
        "transkrypcja": (
            "[fol. 82r]\n"
            "Taxa źrebka kasztanowatego, ktory ma dopiero na wiosnę rok ieden, walor złot 13, a od taxi złot 1 gros 6 od szlachetnie urodzonych.\n"
            "Przy tey taxie byli Uczciwi Tomasz Młynarczyk, Łukasz Pałka, Bartłomiey Obyła Przed[mieszczanie] Kraś[niccy], ktorzy na sumieniu P[anow] Ławnikow otaxowali, ktory nie chce chodzić.\n"
            "Actum Coram Officio Advocatiali et Scab[inali] Jurato Crasn[icense] Feria Tercia post Festum Sacti Andr[eae] Ap[ostoli] et Martyris proxima Anno 1759.\n"
            "Przed Urzędem y Aktami ninieyszemi U[czciwy] stanąwszy personaliter Uczciwy Woyciech Pałka P[rzedmieszczanin] K[raśnicki], ktory maiąc do przedania kwaterę pola nazwaną na Przedmieściu Zarzeczu między miedzami z iedney strony Uczciwego Marcina Drozdka, z drugiey strony Łukasza Rymarza, ktorą to kwaterę przedał wyży wyra..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 168,
        "pagina": "fol. 82v",
        "data_rok": "1759 (5 XII)",
        "osoby_i_podmioty": "Wojciech Pałka (Sprzedający, podpis krzyżykiem); Bartłomiej Obyła (Nabywca); Szymon Pniewowski (Sławetny ławnik kraśnicki); Łukasz Pałka (Uczciwy świadek donacji, podpis krzyżykiem); Sobestyan Knołoski [Knokosy] (Sławetny z Krakowa, woźny miejski)",
        "kategoria": "Donacja pola / Przyjęcie woźnego",
        "opis_sprawy": "Dokończenie sprzedaży kwatery pola na Zarzeczu przez Wojciecha Pałkę (+) Bartłomiejowi Obyłowi za 40 zł przy ławniku Szymonie Pniewowskim i Łukaszu Pałce (+). Poniżej wpis ze środy nazajutrz po św. Barbarze (5 XII 1759 r.): przyjęcie do służby woźnego miejskiego Sobestyana Knołoskiego rodem z Krakowa (ciąg dalszy na fol. 83r).",
        "kwoty_i_podatki": "40 złt (cena kwatery pola)",
        "transkrypcja": (
            "[fol. 82v]\n"
            "...żony Woyciech Pałka przedał za sumę złot 40, prucz kosztow, y wieczną donacyą uczynił Bartłomieyowi Obyłowi P[rzedmieszczaninowi] K[raśnickiemu], na co dla lepszey wiary ręką swoią znakiem krzyża Ś[więtego] utwierdza:\n"
            "Woyciech Pałka (+)\n"
            "Przy tey donacyi byli Sław[etni] Szymon Pniewowski Ł[awnik] K[raśnicki], Uczciwy Łukasz Pałka P[rzedmieszczanin] K[raśnicki] y na to się podpisuie się y ręką własną przy znaku krzyża Świętego utwierdza:\n"
            "Łukasz Pałka (+)\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato et Consulari Jurato. Feria 4ta post Festum Sact[ae] Barbar[ae] in crastino Anno Domini 1759.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Sławetny Sobestyan Knołoski z miasta Krakowa rodem, ktory przybywszy do miasta naszego Kraśnika podiał się urzędu swego to iest woźnym ażeby..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 169,
        "pagina": "fol. 83r",
        "data_rok": "1759 (7 XII)",
        "osoby_i_podmioty": "Sobestyan Knołoski [Knokosy] (Woźny miejski, podpis); Wójt kraśnicki (Urząd); Józef Zagórski [Zagurski] (Uczciwy mistrz stolarski, manifestant); Kazimierz Młynarski (Sławetny pierwszy cechmistrz szewski, pozwany); Andrzej Marczewicz (Uczciwy mistrz bednarski, pozwany)",
        "kategoria": "Przysięga woźnego / Manifestacja o pobicie",
        "opis_sprawy": "Zakończenie przysięgi woźnego miejskiego Sobestyana Knołoskiego (z podpisem „Sobestyan Knokosy”). Poniżej wpis z piątku po św. Mikołaju (7 XII 1759 r.): manifestacja mistrza stolarskiego Józefa Zagórskiego przeciw pierwszemu cechmistrzowi szewskiemu Kazimierzowi Młynarskiemu i mistrzowi bednarskiemu Andrzejowi Marczewiczowi (ciąg dalszy na fol. 83v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 83r]\n"
            "...ażeby na każdy rozkaz tak zacnie urod[zonego] Pana Woyta tudziesz Sławet[nych] Panow Raycow powinien bydź posłuszny na każdy rozkaz y spełnienie tudziesz miastu potrzebne powinien zachować, na co dla lepszey wiary y uwagi iako nie umiejący pisać lub literę kładę:\n"
            "Sobestyan Knokosy\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 6ta post Festum Sacti Nicolai Pontificis Anno Domini 1759.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Jozef Zagurski kunsztu stolarskiego Magister solenie y iak naysolemniey manifestował się y protestował przeciw Sławet[nemu] Kazimierzowi Młynarskiemu kunsztu szewskiego pierwszego Cechmistrza y przeciw Uczci[wemu] Andrzejowi Marczewiczowi kunsztu bednarskiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 170,
        "pagina": "fol. 83v",
        "data_rok": "1759 (7 XII)",
        "osoby_i_podmioty": "Józef Zagórski [Zagurski] (Mistrz stolarski, poszkodowany); Kazimierz Młynarski (Cechmistrz szewski, sprawca); Andrzej Marczewicz (Mistrz bednarski, sprawca); Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, aktor); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja pobicia / Sprawa o kwaterę pola",
        "opis_sprawy": "Dokończenie obdukcji Józefa Zagórskiego pobitego przez Kazimierza Młynarskiego i Andrzeja Marczewicza w gospodzie (rany na głowie, nad prawym uchem, na prawej ręce, trzykrotne uderzenie w twarz, ucieczka do sieni). Poniżej początek nowej sprawy Mikołaja Nowaka przeciw Wojciechowi Pałce o kwaterę pola (ciąg dalszy na fol. 84r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 83v]\n"
            "...narskiego Magistra, ktorzy zapomniawszy boiaźni Pana Boga y miłości bliźniego bez dania racyi Manifestanta nieślusnie targali za czuprynę, targali y pokrwawili, poniewasz znakow dwa na głowie drugi niżey nad uchem prawym, raz ieden długością na członku dużym także y drugi nad uchem na członku dużym, na prawey ręce zdrap krwawy mały, także trzy razy w gębę Manifestanta uderzyli, y w niwecz by Manifestanta zbili y poniewirali gdyby z tey gospody do sieni nie schronił się, o ktorą krzywdę swoię Manifestant inkwizycyami dowodzić będzie, o co iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "W sprawie przez Uczciwego Mikołaja Nowaka P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego Uczciwego Woyciecha Pałki P[rzedmieszczanina] K[raśnickiego] z drugiey, a to racyą kwatery pola o ktorą teraz pozywa y odzywa się aktor od pozwanego, w ktorey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 171,
        "pagina": "fol. 84r",
        "data_rok": "1759 (10 XII)",
        "osoby_i_podmioty": "Mikołaj Nowak (Aktor); Wojciech Pałka (Pozwany); Żona Wojciecha Pałki (Posiadaczka kwatery)",
        "kategoria": "Dekret dylacyjny / Sesja sądowa",
        "opis_sprawy": "Dekret dylacyjny w sprawie Mikołaja Nowaka przeciw Wojciechowi Pałce o kwaterę pola (pozwany twierdzi, że należy do posesji jego żony; sąd odracza sprawę do poniedziałku celem złożenia dokumentów i dowodów bez nowego pozwu). Poniżej nagłówek sesji z poniedziałku po Niepokalanym Poczęciu NMP (10 XII 1759 r.).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 84r]\n"
            "...ktorey materyi aktor skarżył się przed Sądem naszym, a pozwany exkurował się że ta kwatera należy do posesyi żony moiey. Sąd nasz oboiętny uważywszy wszelkie cyrkumstancye między stronami kontrowersyą, a że według tey kwatery była komplanacya, ale Sądowi naszemu nie iest produkowana, y do tego dokumentow żadnych Sądowi naszemu aktor nie produkował ani żadnych nie pokazał, tylko dawne dokumenta aktor ninieysze mi nie pokazał, nakazuie dylacyą na poniedziałek następuiący, ażeby tak aktor iako y pozwany z lepszemi stawali dokumentami bez pozwu tak na dowod iako na odwod, a dopiero po Dekrecie ferowanym sądowa nastąpi dyspozycya.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria Secunda post Festum Conceptionis B[eatae] V[irginis] Mariae Anno 1759."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 172,
        "pagina": "fol. 84v",
        "data_rok": "1759 (10 XII)",
        "osoby_i_podmioty": "Mikołaj Nowak [Nicolaus Nowak] (Uczciwy aktor); Wojciech Pałka [Adalbertus Pałka] (Uczciwy przedmieszczanin, pozwany); Maciej Taraszkiewicz [Mathias Taraszkiewicz] (Uczciwy świadek 1); Marcin Zdybł [Martinus Zdyb] (Uczciwy świadek 2)",
        "kategoria": "Inkwizycja świadków",
        "opis_sprawy": "Przesłuchanie świadków ze strony Mikołaja Nowaka przeciw Wojciechowi Pałce z 10 XII 1759 r.: 1) Maciej Taraszkiewicz zeznał o poselstwie w imieniu Pałki do Nowaka; 2) Marcin Zdyb zeznał o próbach zawarcia ugody w domu wójtowskim i u Nowaka, na które nie zgodzili się przyjaciele Pałki, przenosząc rozmowy do domu Pałki (ciąg dalszy na fol. 85r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 84v]\n"
            "Interogatoryia ex Parte Honesti Nicolai Nowak actoris Cras[nicensis] Contra Honestum Adalbertum Pałka anteoppid[anum] Cras[nicensem].\n"
            "Testis Honestus Mathias Taraszkiewicz ante Imaginem Crucifixi sub Conscientia zeznał. Jako świadek w posesstwie będąc proszony od Uczciwego Woyciecha Pałki do Uczciwego Mikołaja Nowaka, tenże świadek zeznał, że Mikołay Nowak odpowiedział poniewasz się zaczęło trzeba dokończyć, ale ten świadek więcey nie zeznał.\n"
            "Testis 2dus Honestus Martinus Zdyb ante Imaginem Crucifixi recognovit. Jako świadek zeznał że Mikołay Nowak chciał zgodę uczynić w domu woytowskim, lecz przyiaciele Woyciecha Pałki nie pozwolili mowiąc nie chca zgoda będzie w domu Mikołaja Nowaka, a gdy tamo przyiaciele zeszli się wyży wyrażeni Woyciecha Pałki nie pozwolili mowiąc niech ta zgoda nie będzie bo za Mikołaiem Nowakiem będą trzymać, tylko niech będzie u Woyciecha Pałki w domu y tak się stało. Coż przyiaciele uznali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 173,
        "pagina": "fol. 85r",
        "data_rok": "1759 (10 XII)",
        "osoby_i_podmioty": "Marcin Zdybł [Martinus Zdyb] (Świadek 2); Wojciech Pałka (Pozwany); Mikołaj Nowak (Aktor); Marcinowa Zdybłowa (Przedmieszczanka kraśnicka, kucharka na weselu, świadek 3); Mateusz Szkoracz (Uczciwy aktor); Jakub Rzatkowski (Uczciwy przedmieszczanin kraśnicki, pozwany); Żona Mateusza Szkoracza (Poszkodowana)",
        "kategoria": "Inkwizycja świadków / Sprawa o pobicie i zniewagę",
        "opis_sprawy": "Dokończenie zeznań Marcina Zdybła (przyjaciele zasądzili Nowakowi 20 lub 12 zł, lecz Nowak nie przyjął ugody) oraz zeznanie 3. świadka — Marcinowej Zdybłowej, kucharki na weselu Wojciecha Pałki (Nowak dał na wesele ćwierć mięsa za 5 zł, 2 beczki piwa i 3 garnce wódki). Poniżej sprawa Mateusza Szkoracza przeciw Jakubowi Rzatkowskiemu o pobicie żony i zadanie bękarstwa (odroczona do środy).",
        "kwoty_i_podatki": "20 / 12 złt (proponowana ugoda); 5 złt (ćwierć mięsa)",
        "transkrypcja": (
            "[fol. 85r]\n"
            "...y osądzili ażeby Woyciech Pałka dał Mikołaiowi Nowakowi złot 20 lub na mnieyszey 12 lubo sobie obie strony dali ręce przy tychże Przyiaciołach, ale Mikołay Nowak tą się komplanacyą nie kontentował, więcey ten świadek nie zeznał.\n"
            "Testis 3tia Marcinowa Zdybłowa Przed[mieszczanka] Kraś[nicka] zeznała. Jako będąc na weselu świadek za kucharkę powiedziała że Mikołay Nowak na wesele Woyciecha Pałki dał ćwierć mięsa za ktore dał złot 5, piwa beczek 2 wódki garcy 3, więcey ten świadek nie zeznał.\n"
            "Sub eodem actu\n"
            "W sprawie przez Uczciwego Mateusza Szkoracza aktora sprawy z iedney, a pozwanego Uczciwego Jakuba Rzatkowskiego Przed[mieszczanina] Kraśni[ckiego] z drugiey, a to racyą pobicia aktora żony tudzież zadania bękarstwa, o ktorą krzywdę aktor skarżył się przed Sądem na pozwanego. Sąd nasz oboiętny daiąc dylacyą na środę następuiącą ażeby obie strony z lepszemi stawali dokumentami bez pozwu tak na dowod iako na odwod, a dopiero surowa Sądu naszego nastąpi exekucya."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 174,
        "pagina": "fol. 85v",
        "data_rok": "1759 (10 XII)",
        "osoby_i_podmioty": "Mateusz Szkoracz [Mathaeus Skoracz] (Uczciwy aktor); Jakub Rzatkowski [Jacobus Rzatkowski] (Uczciwy przedmieszczanin, pozwany); Zofia Grymkowa (Uczciwa wdowa, świadek); Żona Jakuba Rzatkowskiego (Strona bójki); Żona Mateusza Szkoracza (Strona bójki); Wojciech Pałka (Uczciwy niestawiający się)",
        "kategoria": "Inkwizycja świadków / Dekret zaoczny",
        "opis_sprawy": "Inkwizycja ze strony Mateusza Szkoracza przeciw Jakubowi Rzatkowskiemu: wdowa Zofia Grymkowa zeznała o bójce między żonami Rzatkowskiego i Szkoracza (wyrywanie włosów, zerwanie nakrycia głowy, policzkowanie, wyzwiska „kurwo nayduchu”, rzucanie kamieniem i dwukrotne uderzenie żony Rzatkowskiego pięściami w plecy przez Szkoracza). Poniżej początek dekretu zaocznego przeciw Wojciechowi Pałce (ciąg dalszy na fol. 86r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 85v]\n"
            "Sub eodem actu\n"
            "Interogatoryia ex Parte Honesti Mathaei Skoracz Contra Honestum Jacobum Rzatkowski anteop[pidanum] Crasn[icensem].\n"
            "Testis Honesta Zofyia Grymkowa vidua recognovit. Jako świadek słyszał że żona Jakuba Rzatkowskiego przody żonę Mateusza Szkoracza biła y porwała za włosy y białogłowskie odzienie z głowy zerwała y rozczepiła, a żona Mateusza Szkoracza uderzyła w gębę, a potym Rzatkowskiego żona także policzek oddała, y do tego wołała na żonę Szkoracza ty kurwo nayduchu, po tey tranzakcyi żona Rzatkowskiego porwała kamień y chciała uderzyć żonę Szkoracza w zęby, a Jakub Rzatkowski wyrwawszy kamień od żony od swoiey chciał uderzyć, y do tego Szkoracz żonę Rzatkowskiego uderzył za plecy pięściami razy dwa, więcey ten świadek nie zeznał.\n"
            "Sub eodem actu\n"
            "Poniewasz Uczciwy Woyciech Pałka nie stanął do Sądu naszego za sądową dylacyą y nie był posłuszny Prawu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 175,
        "pagina": "fol. 86r",
        "data_rok": "1759 (10 XII)",
        "osoby_i_podmioty": "Wojciech Pałka (Contumax); Antoni Pawłowski (Uczciwy mieszczanin kraśnicki, wnioskodawca kondescensji); Szymon Pniewowski (Sławetny ławnik kraśnicki); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki); Matyaszowa Brychowa (Uczciwa zmarła posiadaczka); Bartłomiejowa Łazarzowa (Pracowita posiadaczka secundi voti)",
        "kategoria": "Dekret zaoczny / Kondescensja domostwa",
        "opis_sprawy": "Dokończenie dekretu zaocznego przeciw Wojciechowi Pałce (uznany za upartego contumax wg prawa magdeburskiego, skazany na 2 grzywny po połowie dla strony i sądu oraz osadzenie w wieży do czasu zadośćuczynienia). Poniżej początek kondescensji wyprowadzonej przez mieszczanina Antoniego Pawłowskiego z udziałem ławników Szymona Pniewowskiego i Antoniego Pilaszkiewicza do domostwa w posesji zmarłej Matyaszowej Brychowej, a potem powtórnego ślubu Bartłomiejowej Łazarzowej (ciąg dalszy na fol. 86v).",
        "kwoty_i_podatki": "2 grzywny (stronie i Sądowi per medium)",
        "transkrypcja": (
            "[fol. 86r]\n"
            "...odpowiedziawszy przez Woźnego że nie stanę, niech się pozywa y sądzi kiedy chce, więc według Prawa Maydeburskiego Contumax y nakazuie Sąd nasz grzywien dwie stronie Sądowi per medium y wieży siedzieć będzie pokiey satysfakcyi nie uczyni.\n"
            "Sub eodem actu\n"
            "Kondescensyia wyprowadzona przez Uczciwego Antoniego Pawłowskiego mies[zczanina] Kraś[nickiego], ktory przyszedłszy do Urzędu naszego okrutnego uprosił sobie Sław[etnych] Mężow Szymona Pniewowskiego y Antoniego Pilaszkiewicza Ław[nikow] Kraśnic[kich], ktorzy to Mężowie destynowani do Domostwa wyży wyrażonego na ten czas trzymaiącego przez arendę, a te Domostwo w posesyi zostaie Uczciwey kondam Matyaszowey Brychowey, a teraz niegdyś secundi voti pracowitey Bartłomieyowey Łazarzowey, ktorzy to Mężowie uznali iako kuchienka..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 7 do {OUTPUT_PATH}")
