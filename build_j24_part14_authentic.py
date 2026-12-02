import json

with open("main_data_j24_part13.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 326,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 158v (pag. 158v)",
        "data_rok": "1749",
        "data_szczegolowa": "18–20 VI 1749 (Feria 4ta et 6ta post Dominicam 3tiam post Pentecostes)",
        "kategoria": "Sprawa Jakuba Jozefowicza Łaziennika z Adamem Poświatkiem o kurę i poduszkę; dekret Dubowej Remijowiczowej z Walentym Goracem o dług i cynowy talerz; sprawa ks. Kozłowskiego przez Antoniego Jazdzyka z Wojciechem Łakowskim o 245 zł po śp. ks. Putehłopskim",
        "osoby_i_podmioty": "Jakub Jozefowicz Łaziennik [Łazienniczy?]; Adam Poświatek [Pośniatek?]; Dubowa [Dukowa?] Remijowiczowa [Kenijowiczowa?]; Walenty Gorac; ks. Kozłowski (CRZ, kustosz kościoła kraśnickiego); Antoni Jazdzyk; ks. Stanisław Putehłopski [Putekłopski?] (kustosz, zm.); Wojciech Łakowski; Jakub Bielecki (młynarz górny)",
        "kwoty_podatki": "3 zł; 22 gr (kwatera okna); 1 zł (wykup talerza cynowego); 245 zł (dług kościelny)",
        "opis_pozycji": "1) Sesja z 18 VI 1749 r.: spór Żyda Jakuba Jozefowicza Łaziennika z Adamem Poświatkiem o zatrzymaną kurę i oddanie poduszki (dylacja do piątku ze świadkami). 2) Sesja z 20 VI 1749 r.: wyrok w sprawie Dubowej Remijowiczowej przeciw Walentemu Goracowi o 3 zł długu, kwaterę okna i zastawiony talerz cynowy (nakaz zapłaty 22 gr za okno i wykupu talerza za 1 zł). 3) Sprawa ks. kustosza Kozłowskiego (zastępowanego przez Antoniego Jazdzyka) przeciw Wojciechowi Łakowskiemu o 245 zł długu przekazanego przez umierającego ks. kustosza Stanisława Putehłopskiego — dylacja do środy dla zasięgnięcia informacji od młynarza górnego Jakuba Bieleckiego.",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Tertiam post Pentecostes Proxima Anno Domini 1749 [18 VI 1749].\n"
            "W sprawie y akcyi między Niewiernym Jakubem Jozefowiczem Łaziennikiem [Łazienniczym?] aktorem a pozwanym uczciwym Adamem Poświatkiem [Pośniatkiem?] a to racyone zatrzymania poduszki aktorowi czego był pozwany nie powinien czynić lubo swoją kurę u aktora zamkniętą w komorze zdybał którey to kury przez trzy dni w domu nie było powinien był pozwany swoię kurę odebrać y oświadczyć się ludźmi, a że zaś na aktora iest innych wiele ludzi że swoie kury odbierali y kaczki zaczyn Sąd daie dylacyą do piątku przyszłego ażeby pozwany z temi ludźmi którzy mają szkodę w kurach stawał do Sądu poduszkę zaś aby aktorowi oddał.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Dominicam Tertiam post Pentecostes Proxima Anno Domini 1749 [20 VI 1749].\n"
            "W sprawie y akcyi między Niewierną Dubową [Dukową?] Remijowiczową [Kenijowiczową?] aktorką a pozwanym uczciwym Walentym Goracem a to racyone że sobie pretenduie aktorka u pozwanego złotych trzy a pozwany nie przyznaie tylko tynfa iednego, żaliła się aktorka na pozwanego że mu dała kwaterę okna naprawić od którey chciał pozwany tynfa a aktorka chciała w swoym długu przyjąć w złotym, którey kwatery nie chciał wydać aż mu aktorka dała w zastaw cynowy talerz któren talerz po dziś dzień u siebie trzyma. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby unikając obrazy Pana Boga o marną kwaterę ażeby dał do kwatery okna groszy 22 y talerz ażeby wydał aktorowi ma jeszcze dodać na złotym iednym.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y akcyi między IMcią Xiędzem Kozłowskim CRZ Custoszem Kościoła Kraśnickiego aktorem w którey sprawie obstawaiącym od pomienionego IMci Xiędza Custosza uczciwym Antonim Jazdzykiem za plenipotentem o złotych dwieście czterdzieści y pięć które przekazał IMci Xiędzu Custoszowi Stanisław Putehłopski [Putekłopski?] te 245 złotych do pretenduiąc sobie u uczciwego Wojciecha Łakowskiego za sumę którey mu nie dał. Będący u niego tenże Wojciech Łakowski powiada żem mu nic nie winien. W tey sprawie daie Sąd dylacyą do środy przyszłey chcąc się Sąd naylepiej wywiedzieć od Jakuba Bieleckiego Młynarza Górnego gdyż ten Putehłopski u niego chorował y testament czynił i najlepiej o tym długu uczyni informacyą."
        ),
        "uwagi": "Początek ostatniej Partii 14 (skany 326–339); paginacja 158v.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 327,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 159r (pag. 159)",
        "data_rok": "1749",
        "data_szczegolowa": "20 VI 1749 (Sub Eodem Actu)",
        "kategoria": "Dekret Wulfa Ickowicza przeciw Michałowi Goniakowi o 22 zł i 6 gęsi (przysięga w bożnicy na rotale); obdukcja ran pobitego krawca Nissina i jego żony przez kaprala Dobrowolskiego",
        "osoby_i_podmioty": "Wulf Ickowicz; Michał Goniak [Joniak?]; Nissin [Missin?] (krawiec); żona Nissina Krawca; Szymon Marszałek (wójt kraśnicki); Antoni Łakowski (rezydent); Antoni Szewczyk (ławnik); Antoni Szulciński (ławnik); Andrzej Sadowski (pisarz); Dobrowolski (kapral od komendy w Kraśniku)",
        "kwoty_podatki": "22 zł; 4 zł; 12 zł 28 gr; 5 zł (prowizja); 23 zł (z przysięgą); 2 czerwone złote po 17 zł 6 gr",
        "opis_pozycji": "1) Wyrok w sprawie Wulfa Ickowicza przeciw Michałowi Goniakowi [Joniakowi?] o 22 zł z karty, 6 gęsi i 4-letnią prowizję: sąd nakazuje pozwanemu oddać po św. Janie 12 zł 28 gr i 5 zł prowizji, zaś aktor ma przysiąc w bożnicy na rotale w kwestii 6 gęsi (po przysiędze pozwany zapłaci 23 zł). 2) Zejście urzędu (wójt Szymon Marszałek, rezydent Antoni Łakowski, ławnicy Antoni Szewczyk i Antoni Szulciński, pisarz Andrzej Sadowski) do domu ciężko pobitego krawca Nissina [Missina?]: opis ran (rana na lewej brwi na 2 knoty, guz z tyłu głowy, spękana błona pod pachą nogi, krew w urynie, siniaki żony) oraz zaginięcie 2 czerwonych złotych (po 17 zł 6 gr); obwinienie kaprala Dobrowolskiego i żołnierzy jego komendy.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y akcyi między Niewiernym Wulfem Ickowiczem aktorem a pozwanym Michałem Goniakiem [Joniakiem?] a to racyone złotych dwudziestu dwóch które winien pozwany iako iego karta opiewa y z podpisem ręki iego, na któren dług dał pozwany aktorowi naprzód gęsi sześcioro których nie przyznaie aktor, item dał złotych cztery te aktor przyznaie, od których pieniędzy za lat cztery pretenduie prowizyi. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby oddał po świętym Janie nazajutrz złotych dwanaście y groszy dwadzieścia ośm y prowizyi Sąd więcej nie przysądza tylko złotych pięć gdyż powinien się w pierwszym roku upominać a nie czekać przez cztery lata. Aktorowi zaś Sąd nakazuie ażeby przysiągł w bożnicy na rotale o sześcioro gęsi za które sobie pozwany pretenduie złotych pięć y groszy 20. Jeżeli aktor przysięże iako nie weszły te gęsi w tę kartę to pozwany będzie dać powinien aktorowi złotych dwadzieścia trzy.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Niewiernego Nissina [Missina?] Krawca poranionego y pobitego kondescendowali w dom iego gdyż bardzo chorym będący Sławetni Panowie Szymon Marszałek Wójt Kras[nicki], Antoni Łakowski na ten czas Rezydent, Antoni Szewczyk, Antoni Szulciński Ławnicy, Andrzej Sadowski Pisarz, którzy takowe razy widzieli: na brwi lewey ranę z ukosa przeciętą aż pułtora członka w głąb dwa knoty wlazło duże, w tyle głowy guz uderzony duży iako jabłko, na samo krzyże obduktantowi wybite, pod lewą pachą nogi błona się spękała y wnętrze wylazło, urynę cenilik ze krwią prezentował. Żona pomienionego Nissina Krawca pokazała dwa siniaki na głowie trzeci siniak na lewym łokciu tegoż obduktanta na ziemi nogami kopali y w tym tumulcie zginęło mu dwa czerwonych złotych które cenił na arędarkę za wymiar po zł 17 y po gro 6. Tego zaś pobicia daie winę Panu Dobrowolskiemu Kapralowi y innym którzy z nim byli od komendy w Kraśniku stoiącey.\n"
            "Sub Eodem Actu [początek wizji na fol. 159v]."
        ),
        "uwagi": "Paginacja 159; w aktach sądowych widoczne są odsyłacze w sprawie przeliczenia taryfy (12 zł 28 gr + 4 zł + 5 zł).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 328,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 159v",
        "data_rok": "1749",
        "data_szczegolowa": "20–26 VI 1749 (Feria 5ta post Festum S. Joannis Baptistae)",
        "kategoria": "Wizja szkody w jęczmieniu Pana Dobrowolskiego (winny Wawrzyniec Kukiel); sprawa JM Pana Krzyńskiego z Mikołajem Biegajem o pobicie na polu Stasieta; złożenie w urzędzie skradzionego sukna Szymona Frankiewicza",
        "osoby_i_podmioty": "Dobrowolski (Pan); Antoni Petrykowski (sławetny mąż); Grzegorz Pilaszkiewicz (sławetny mąż); Antoni Pilaszkiewicz (BK, ławnik); Wawrzyniec Kukiel [Kekiel?]; JM Pan Krzyński; Mikołaj Biegaj [Biegay]; Frandla Ofyrowa [Otyrowa?] (wdowa); Szymon Frankiewicz (sławetny); Franciszek Wetławski [Vetławski?] (parobek z Wilkołaza [Wildowa?])",
        "kwoty_podatki": "1 kopa szkody; 5 łokci sukna granatowego; 3,5 łokcia szafirowego; 4,25 łokcia niebieskiego; kilka łokci zielonego",
        "opis_pozycji": "1) Wizja szkody w jęczmieniu Pana Dobrowolskiego na Grodziskach [Groćciskach?] Ubałdowskich [Cbałdowskich?] przez sławetnych Antoniego Petrykowskiego, Grzegorza Pilaszkiewicza i Antoniego Pilaszkiewicza ławnika (szkoda: 1 kopa, wina: Wawrzyniec Kukiel [Kekiel?]). 2) Sesja z 26 VI 1749 r.: proces JM Pana Krzyńskiego przeciw Mikołajowi Biegajowi o pobicie niewiasty na polu Stasieta przy spornej drodze (sąd wyznacza wizję Urzędu Obojego na piątek). 3) Złożenie do urzędu przez wdowę Frandlę Ofyrową skradzionego sukna sławetnego Szymona Frankiewicza, które na jarmark wiózł jego parobek Franciszek Wetławski (opis sztuk sukna granatowego, szafirowego, niebieskiego i zielonego).",
        "transkrypcja": (
            "Wizya Szkody w Jęczmieniu poczynioney Pana Dobrowolskiego na Grodziskach [Groćciskach?] Ubałdowskich [Cbałdowskich?] które za konsensem WIMCi Komissarza na tychże na budowanie otrzymał do którey szkody wychodzili czterech mężów sławetni Antoni Petrykowski, Grzegorz Pilaszkiewicz, BK Antoni Pilaszkiewicz Ławnik Kras[nicki]. Szkodę uznali kopę iednę, tey zaś szkodzie dali winę uczciwemu Wawrzyńcowi Kuklowi [Keklowi?].\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria 5ta post Festum Sancti Joannis Baptistae Proxima Anno Dni 1749 [26 VI 1749].\n"
            "W sprawie y akcyi między JM Panem Krzyńskim aktorem sprawy a pozwanym uczciwym Mikołajem Biegajem racyone pobicia sławetnego [pracowitej?] aktorowey niewiasty, między niemi tak między aktorem iako y pozwanym stała się sprzeczka że aktor powiada że stara [pastewna?] droga była [starebna paść?] woły nie na pozwanego polu ale na swoim, zaczyn Sąd ponieważ iest wielka sprzeczka między stronami iako oto gdzie pasła ta niewiasta nadmienia o drogę że aktor tym z drogi wypasa a ta droga iest spólna, zaczyn Sąd daie dylacyą do piątku przyszłego aby się wzięty sobie Urząd Oboiny na uznanie tey drogi y miejsca na którym ta niewiasta starobna iest pobita.\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierna Frandla Ofyrowa [Otyrowa?] Wdowa przyniosła do Urzędu kradzionego sukna na jarmark [które] sukno posłał na pomieniony Pan Frankiewicz [Sławetnego Szymona Frankiewicza] na jarmark przez parobka swego imieniem nazwanego Franciszka Wetławskiego [Vetławskiego?] rodem z Wilkołaza [Wildowa?], którego sukna granatowego falendyszowego [?] szafirowego łokci pięć, drugiego falendyszowego także szafirowego łokci pułtrzecia, niebieskiego czesakowego [czterdziestkowego?] łokci cztery y ćwierć, szafirowego [?] według powieści pomienioney kradzieży [?] zielonego łokci kilkanaście [szaraczkowego?]."
        ),
        "uwagi": "Kradzież sukna kupieckiego Szymona Frankiewicza przez parobka podczas drogi na jarmark; słabe czytelne dole karty z nazwami gatunków sukna.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 329,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 160r (pag. 160)",
        "data_rok": "1749",
        "data_szczegolowa": "26 VI – 3 VII 1749",
        "kategoria": "Kwitacja Nissyna Jakubowicza i Itki dla IMci Pana Dobrowolskiego za pobicie (6 talarów bitych); manifestacja Antoniego Pilaszkiewicza przeciw Janowi Szubartowskiemu; początek remanifestacji Jana Szubartowskiego",
        "osoby_i_podmioty": "Nissyn Jakubowicz; Itka (małżonka Nissyna); Dobrowolski (Pan); Antoni Pilaszkiewicz (sławetny); Jan Szubartowski (sławetny)",
        "kwoty_podatki": "6 talarów bitych (zadośćuczynienie)",
        "opis_pozycji": "1) Ugoda i kwitacja małżonków Nissyna Jakubowicza i Itki (obywateli kraśnickich) zwalniająca IMci Pana Dobrowolskiego z wszelkich pretensji za pobicie i skaleczenie po odebraniu 6 talarów bitych. 2) Sesja z 30 VI 1749 r.: manifestacja sławetnego Antoniego Pilaszkiewicza przeciw Janowi Szubartowskiemu o wyzywanie, porwanie kija z zapieca, pobicie i uderzenie o ziemię za czuprynę. 3) Sesja z 3 VII 1749 r.: początek remanifestacji sławetnego Jana Szubartowskiego przeciw Antoniemu Pilaszkiewiczowi o prowokację w stanie nietrzeźwym.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "My niżey na podpisie wyrażeni daiemy ten Skrypt rękami naszemi w Urzędzie Oboynym Kraśnickim podpisanym, leżą znaki żon tey moiey będące od IM Pana Dobrowolskiego pobicia iako nasza obdukcya świadczy Sub Actu Feria Sexta post Dominicam Tertiam post Pentecostes zapisana świadczy. Teraz my będąc za to pobicie y skaleczenie zgodzeni więc my kwituiemy pomienionego IMci Pana Dobrowolskiego za które to skaleczenie wzięliśmy talerów bitych sześć, IM zaś Pan Dobrowolski deklaruie że się nigdy mścić nie będzie na tychże niżey wyrażonych y na to swemi rękami podpisali się: Nissyn Jakubowicz y Itka Małżonkowie Obywatele Kraśniccy.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sanctorum Petri et Pauli Proxima Anno Dni 1749 [30 VI 1749].\n"
            "Przed Urzędem y Aktami Ninieyszemi My L[?] przysięgłemi kraśnickiemi personaliter stanąwszy Sławetny Antoni Pilaszkiewicz solennie z wielkim żalem manifestował przeciw Sławetnemu Janowi Szubartowskiemu który nie dawszy okazyi wyzwał manifestanta porwawszy kija z zapieca y tymże kijem manifestanta pobił y pochwyciwszy za czuprynę o ziemię uderzył na co ma manifestant świadectwo godnego wiary człowieka.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Visitationis Beatae Mariae Virginis Proxima Anno Dni 1749 [3 VII 1749].\n"
            "Przed Urzędem y Aktami Ninieyszemi My L[?] Przysięgłemi Kraśnickiemi personaliter stanąwszy Sławetny Jan Szubartowski który remanifestował się przeciw Sławetnemu Antoniemu Pilaszkiewiczowi o to iż będąc trzeźwym pomieniony Antoni Pilaszkiewicz będąc podpiłym mówił te słowa do remanifestanta żeby się iuż teraz mógł samemu złemu w gardle oprzeć na to mu remanifestant odpowiedział że mógłbyś takowego człowieka napisać [ciąg dalszy na fol. 160v]."
        ),
        "uwagi": "Paginacja 160; imię krawca z obdukcji na skanie 327 wyjaśnione w podpisie kwitacji jako Nissyn Jakubowicz (żona Itka).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 330,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 160v",
        "data_rok": "1749",
        "data_szczegolowa": "3 VII 1749 (Sub Eodem Actu)",
        "kategoria": "Dokończenie remanifestacji Jana Szubartowskiego przeciw Antoniemu Pilaszkiewiczowi (bójka z łopatą chlebową i obelgi); wizja szkody w jęczmieniu i prosie Kazimierza Młynarczykowskiego przez wieprzka Stanisławowej Młynarczykowskiej",
        "osoby_i_podmioty": "Jan Szubartowski (sławetny); Antoni Pilaszkiewicz (sławetny); Antoni Szulciński (ławnik); Kazimierz Młynarczykowski [Młynarcikowski?]; Stanisławowa Młynarczykowska (uczciwa)",
        "kwoty_podatki": "pół snopka prosa; snopek jęczmienia",
        "opis_pozycji": "1) Ciąg dalszy barwnej remanifestacji Jana Szubartowskiego przeciw Antoniemu Pilaszkiewiczowi: opis bójki w izbie, w której Pilaszkiewicz porwał łopatę („wiosto alias łopatę”), rozciął sobie twarz o drzwi i zydel, a po wyjściu rzucił pod kościołem obelgami („tyś młynarz, świniarz, robaki z ciebie będą łopaty...”). 2) Wizja szkody w jęczmieniu i prosie uczciwego Kazimierza Młynarczykowskiego na ogrodzie Barankowiczowskim przez ławników Antoniego Szulcińskiego i Antoniego Pilaszkiewicza: zdybanie wieprzka Stanisławowej Młynarczykowskiej, którego Kazimierz z czeladnikiem zbili kijmi (początek wyceny na 5 zł na fol. 161r).",
        "transkrypcja": (
            "coś diabła zaraził. Remanifestant żeby co mógł wytrzymać na te słowa powiedział pomieniony manifestant remanifestantowi chyba żeby... y rzekł manifestant że na co chcesz to mnie spróbuy. Remanifestant odpowiedział żeby dwóch takich spróbował. Potym wziąwszy manifestant wiosto alias łopatę y kazał remanifestantowi złamać, czego nie chciał uczynić remanifestant mówiąc nie będę łamał łopaty a masz kij za piecem szukay sobie drugiego. Co prawda że remanifestant wziął kij z zapieca ale nim nie uderzył ani się bić nie myślił. W tym manifestant porwawszy stołek tymże stołkiem uderzył na manifestanta y tymże stołkiem uczynił rankę do drzwi nad okiem y nad kością tak lewego oka iako y ręki po drugi raz w tę samą rękę dostał się raz z skóry obdarty. Tenże stołek ująwszy remanifestanta uchwycił za czuprynę y pchał na piec, remanifestant też nie mogąc zcierpieć pochwyciwszy na ziemię pchnął. Słowa zaś nieuczciwe wołał na remanifestanta: tyś młynarz świnarz to iedno wszyscy do szubienicy pójdziecie iesteś durny jak pies jak bestya sam nikomu sukinsyn nie winien y tego się doczekam co z ciebie robaki będą łopaty iakom słyszał się po Wilku, y to nie dosyć że na gospodzie publikował ale do kościoła idąc remanifestant tego publikował z temi słowami na co ma remanifestant świadectwo.\n"
            "Sub Eodem Actu.\n"
            "Visia Szkody w Jęczmieniu y Prosie Uczciwego Kazimierza Młynarczykowskiego [Młynarcikowskiego?] na Ogrodzie Barankowiczowskim którey szkody uznali Sławetni Mężowie Antoni Szulciński y Antoni Pilaszkiewicz Ławnicy: w jęczmieniu puł snopka prosa snopek w którym jęczmieniu y prosie zdybawszy wieprzka uczciwey Stanisławowey Młynarczykowskiey pomieniony Kazimierz Młynarczykowski z swoim czeladnikiem kijmi stłukli na co może y chodzić od stłuczenia gdyż w zadzie spuchł pod szyją. Ciż pomienieni Sławetni Mężowie zeznali że w tym jęczmieniu y prosie chodzi cielę y szkodę robi [ciąg dalszy na fol. 161r]."
        ),
        "uwagi": "Niezwykle żywy zapis języka potocznego i obyczajowości mieszczańskiej z 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 331,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 161r (pag. 161)",
        "data_rok": "1749",
        "data_szczegolowa": "9–11 VII 1749 [lub 16–18 VII 1749]",
        "kategoria": "Wycena szkody Młynarczykowskiego (5 zł); sprawa Antoniego Pilaszkiewicza z Janem Szubartowskim (dylacja); zeznania Zuzanny Dąbrowskiej i Tomasza Szubartowskiego o bójce w izbie",
        "osoby_i_podmioty": "Kazimierz Młynarczykowski; Antoni Pilaszkiewicz (sławetny); Jan Szubartowski (sławetny); Zuzanna Dąbrowska (sławetna pani); Tomasz Szubartowski (uczciwy, brat Jana); Marcin Kordel [Kordecki?] (świadek)",
        "kwoty_podatki": "5 zł (taksa wieprzka)",
        "opis_pozycji": "1) Zakończenie wizji szkody u Kazimierza Młynarczykowskiego: oszacowanie wieprzka na 5 zł. 2) Sesja przed św. Małgorzatą (11 VII 1749 r.): sprawa Antoniego Pilaszkiewicza przeciw Janowi Szubartowskiemu o pobicie i kopanie nogami (dylacja do środy ze świadkami). 3) Sesja z 9 VII 1749 r.: inkwizycja z instancji Jana Szubartowskiego — zeznanie sławetnej pani Zuzanny Dąbrowskiej o wyzwiskach rzucanych przez Pilaszkiewicza na podsieniu pana wójta w drodze do kościoła oraz zeznanie uczciwego Tomasza Szubartowskiego (brata Jana) o bójce z zydlem i łopatą oraz rozdzielaniu walczących wraz z Marcinem Kordelem.",
        "transkrypcja": (
            "Kazimierza Młynarczykowskiego co uważając szkodę oraz y otaksowali tego wieprzka złotych pięć.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sanctae Margarithae Virginis et Martiris Proxima Anno Dni 1749 [11 VII 1749].\n"
            "W sprawie y akcyi między sławetnym Antonim Pilaszkiewiczem aktorem a pozwanym sławetnym Janem Szubartowskim a to racyone pobicia aktora y nogami kopania na ziemi. W tey sprawie daie Sąd dylacyą do środy przyszłey ażeby aktor świadectwo stawił tak też y pozwany z temi świadkami ażeby stawali na terminie wyżey wyrażony bez pozwu.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctae Margarithae Virginis et Martiris Proxima Anno Dni 1749 [9 VII 1749].\n"
            "Na Instancyą Sławetnego Jana Szubartowskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1ma Testis Pani Zuzanna Dąbrowska zeznała żem słyszała od Antoniego Pilaszkiewicza co mówił Janowi Szubartowskiemu że robaki będą z ciebie kapały y bodaj piorun na twoię chałupę trzasł. Tyś młynarz wraz z świniarzem powinienes drabinę nosić a świniarz złodzieiowi nogi na szczeble stawiać co to powtarzania kilka razy na podsieniu Pana Wójta a iam w ten czas szła do kościoła.\n"
            "Sub Eodem Actu.\n"
            "2dus Testis Uczciwy Tomasz Szubartowski zeznał żem nie był na początku zwadki y nie wiem z czego się zwadzili tylko iako wszedłem do izby aż nosi po izbie wiosto alias łopatę po tym postawił tę łopatę. Pilaszkiewicz rzekł że nie masz kija, brat mój poszedłszy za piec y wziął kij poszedł z nim do drzwi. Pilaszkiewicz porwawszy zydelka do niego skoczył y uderzył go tym zydlem nie raz ale kilka razy tym zydlem na niego bił a on się kijem zastawiał potym oba na sobie w rękę z tego buntu z ręki wypadł y zydel Pilaszkiewiczowi [ciąg dalszy na fol. 161v]."
        ),
        "uwagi": "Paginacja 161; w nagłówku trzeciego aktu wyraz 'post' przekreślony i poprawiony nadpisem na 'ante'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 332,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 161v",
        "data_rok": "1749",
        "data_szczegolowa": "14 VII 1749 [lub 21 VII 1749] (Feria Secunda post Festum S. Margarithae)",
        "kategoria": "Dokończenie inkwizycji Tomasza Szubartowskiego; obdukcja pobitego Wojciecha Stefanka z Wilkołaza przez ks. Zaskiego administratora konwentu kraśnickiego; ugoda i kwitacja przy ks. kustoszu Janie Kozłowskim i wójcie wilkołaskim Janie Chomiku",
        "osoby_i_podmioty": "Tomasz Szubartowski; Marcin Kordel [Kordecki?]; Jan Szubartowski; Antoni Pilaszkiewicz; Wojciech Stefanek (ze wsi Wilkołaza); ks. Zaski [Zaskry?] (administrator konwentu kraśnickiego); ks. Jan Kozłowski (kustosz konwentu kraśnickiego CRZ); Jan Chomik (wójt wilkołaski)",
        "kwoty_podatki": "10 zł (zadośćuczynienie za pobicie)",
        "opis_pozycji": "1) Zakończenie zeznania Tomasza Szubartowskiego (rozdzielanie walczących razem z Marcinem Kordelem). 2) Sesja z 14 VII 1749 r.: obdukcja pracowitego Wojciecha Stefanka ze wsi Wilkołaza pobitego przez IMci Xiędza Zaskiego administratora konwentu kraśnickiego (liczne rany i krwawe pręgi na oku, plecach, boku, twarzy i dłoni). 3) Ugoda zawarta przy IMci Xiędzu Janie Kozłowskim kustoszu konwentu kraśnickiego i pracowitym Janie Chomiku wójcie wilkołaskim: po odebraniu 10 zł Wojciech Stefanek (nieumiejący pisać, podpis krzyżykiem) kwituje ks. Zaskiego z wszelkich pretensji.",
        "transkrypcja": (
            "skoczył do brata y uchwycił go za czuprynę pierwey a skoro tak ugo pochwycił za czuprynę zaraz go uderzył o ziemię y potym się na ziemi leżąc obadwa trzymali a ia z Marcinem Kordelem rozdzieliliśmy ich ale nogami ani pięściami tego nie widziałem aby brat bił Pilaszkiewicza.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sanctae Margarithae Virginis et Martiris Proxima Anno Dni 1749 [14 VII 1749].\n"
            "Przed tymże Urzędem personaliter stanąwszy pracowity Wojciech Stefanek ze wsi Wilkołaza pokazał razy naprzód nad okiem lewym raz na... [pół?] ręki sini y krwią zaszły. Na plecach razów y na ramieniu aż do samego pasa sinie zbito y krwią zaszło któro to razy są... W szlufie [?] na prawym boku dwanaście krwią zaszłych y sinich na stronie od karku aż do samego pasa 2... krwią zaszło którego mu pobicia daie winę Zaskiemu Administratorowi IMci Xięży Konwentu Kraśnickiego. Tenże pomieniony obduktant pokazał raz na smutney twarzy o dłoni i z krwią zaszły.\n"
            "Sub Eodem Actu.\n"
            "W sprawie wyżey pomienioney o pobicie swoie Wojciech Stefanek iest zagodzony od IM Pana Zaskiego przy przytomności IMci Xiędza Jana Kozłowskiego Custosza Konwentu Kraśnickiego CRZ y pracowitego Jana Chomika Wójta Wilkołaskiego, któren pomieniony odebrał za to pobicie złotych dziesięć y iuż kwituie pomienionego IMci X. Zaskiego ze wszystkich pretensyi teraz y na potem... ręką swoią kładąc znak krzyża św. nieumieiąc pisać: Wojciech Stefanek (+), Jan Chomik (+)."
        ),
        "uwagi": "Ostatnia karta chronologicznego ciągu akt z 1749 r. (fol. 161v); na kolejnych kartach (skany 333–336) znajduje się przemieszana składka z lat 1734–1735.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 333,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 162r (pag. 162)",
        "data_rok": "1734–1735",
        "data_szczegolowa": "1735 oraz 21 IV 1734 (Feria Quarta post Dominicam Palmarum 1734)",
        "kategoria": "Przemieszana składka z lat 1734–1735: inkwizycja z instancji Jana Pastuchy (Michał Grymuza i Wojciech Szczepanik z Rzeczycy Księżej o pobicie Wojciecha Łakowskiego szklanką); obdukcja Lewka Szmulowicza pobitego przez syna gospodarza dworskiego Marcina",
        "osoby_i_podmioty": "Jan Pastucha; Michał Grymuza (świadek); Maryanka (szynkarka); Wojciech Łakowski; Wojciech Szczepanik (ze wsi Rzeczycy Księżej, świadek); Lewek Szmulowicz (niewierny); Marcin (syn gospodarza dworskiego); Słowicki [Słowikowski?] (W. IMć Pan, zm.); Stanisław Domoradzki (W. IMć Pan, wicegerent lubelski)",
        "kwoty_podatki": "półkwaterka gorzałki; 10 gr (od pasania jałówki)",
        "opis_pozycji": "Karta otwierająca wszytą na końcu księgi starszą składkę z lat 1734–1735 (nagłówek ręczny: 'A[nn]o 1735'). 1) Inkwizycja z instancji Jana Pastuchy: Michał Grymuza zeznaje, że u Maryanki przy piwie z Wojciechem Łakowskim Pastucha rzucił szklanką w twarz Łakowskiemu; Wojciech Szczepanik ze wsi Rzeczycy Księżej zeznaje o sporze o 10 gr za pasanie jałówki i uderzeniu szklanką w twarz. 2) Sesja z 21 IV 1734 r.: początek obdukcji ran Niewiernego Lewka Szmulowicza pobitego przez pracowitego Marcina syna gospodarza dworskiego z części śp. W. IMci Pana Słowickiego, a teraz W. IMci Pana Stanisława Domoradzkiego wicegerenta lubelskiego.",
        "transkrypcja": (
            "Sub Eodem Actu. Anno 1735.\n"
            "Na Instancyą tegoż Jana Pastuchy wysłuchana iest Inkwizycya:\n"
            "1mus Testis Michał Grymuza zeznał, że siedząc u Maryanki piwo pijąc z Wojciechem Łakowskim przyszedł Jan Pastucha y kazał sobie dać półkwaterka gorzałki y pił do Wojciecha Łakowskiego co Łakowski mówił do niego dla czegoś od nas odszedł że u nas pasać nie będziesz, a on odpowiedział że iakiey żabie to mi winien po półzłotego y u was samych mam Panie Wojciechu od jałówki gr 10 ani myślić oddać ani słowa uraźliwego nie mówiąwszy Jan Pastucha pochwyciwszy szklankę cisnął na twarz.\n"
            "Sub Eodem Actu.\n"
            "2dus Testis Wojciech Szczepanik ze wsi Rzeczycy Księżej który zeznał żem słyszał co się mu upominał Wojciech Łakowski o gr no 10 od pasania jałówki com widział y słyszał że mu Pastucha słowa przykrego nie mówił tylko się upominał o gr 10, a on za to upominanie gr 10 uderzył szklanką w twarz oblawszy się krwią y poszedł na Dwór.\n"
            "Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Palmarum 1734 Anno [21 IV 1734].\n"
            "Obductio Niewiernego Lewka Szmulowicza który pokazał na sobie naprzód ranę na wierzchu głowy nad prawym uchem [krew] aż do kości rana wzdłuż kijem przecięta łopatkowa... skronie krwią zaszłe na lewey łopatce na kształt iabłka [ciąg dalszy na fol. 162v]."
        ),
        "uwagi": "Paginacja 162; zmiana chronologii (powrót z 1749 r. do lat 1734–1735 na skutek wszycia wcześniejszego seksternu przy oprawie księgi).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 334,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 162v",
        "data_rok": "1734",
        "data_szczegolowa": "21 IV 1734 (Feria Quarta post Dominicam Palmarum 1734)",
        "kategoria": "Dokończenie obdukcji Lewka Szmulowicza oraz obdukcja Abusia Jachymowicza pobitych przez Marcina syna gospodarza dworskiego (poddanych wicegerenta Stanisława Domoradzkiego)",
        "osoby_i_podmioty": "Lewek Szmulowicz (niewierny); Marcin (syn gospodarza dworskiego, poddany); Słowicki [Słowikowski?] (W. IMć Pan, zm.); Stanisław Domoradzki (W. IMć Pan, wicegerent lubelski); Abuś Jachymowicz (niewierny)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie obdukcji ciężkich ran Niewiernego Lewka Szmulowicza (siniaki i rany na ramieniu, łokciu, ręce, goleni prawej nogi i pośladku), za które winę daje pracowitemu Marcinowi synowi gospodarza dworskiego (poddany śp. W. IMci Pana Słowickiego, a obecnie W. IMci Pana Stanisława Domoradzkiego wicegerenta lubelskiego). 2) Obdukcja drugiego poszkodowanego, Niewiernego Abusia Jachymowicza (rany oka lewego, nosa z przebitą chrząstką, ręki, łokcia i łopatki), który był tak ciężko pobity, że urząd musiał zejść do niego na oględziny, gdyż o swej mocy nie mógł przyjść; wina przypisana temuż synowi gospodarza.",
        "transkrypcja": (
            "łokciu y spuchła była że się obwiesiła nad plecą za rękę lewey ramienia aż do pięści ręka sina y krwią zaszła aznay bardziej w samym łokciu na prawey ręce między łokciem y między palcami uderzony krwią zaszły na dwa członki, goleń prawey nogi zbita... y kostka we środku zbita na trzy członki co obductant uskarża się na wszystko ciało zbite y poszarpane okrutnych razów które są widome któremu pobiciu daie winę pracowitemu Marcinowi Synowi Gospodarza Dworskiego któremu tegoż poddanego było Michał z części Nieboszczyka W. IMci Pana Słowickiego [Słowikowskiego?] a teraz W. IMci Pana Stanisława Domoradzkiego Vicegerenta Lubelskiego.\n"
            "Sub Eodem Actu.\n"
            "Niewierny Abuś Jachymowicz takowe pokazał rany: oko lewe duże opuchłe sinie krwią zaszłe do połowy twarzy pod tymże okiem aż na dole w nosie samey chrząstki... żelaza sztychem ranę pokazał co po boku przebity którę ranę znać na... Czas wlazł wzdłuż blisko członka, ręka lewa poczynając od pięści opuchła za łokciem sina y krwią zaszła aż do ramienia także łopatka iako iest szeroka tak wszystka zbita spuchła sina y krwią zaszła y na inne pobicia od których pobiciów razów znakomitych lubo nie było ale tak był obductant ciężko zbity że aż Urząd descendował na oglądanie iego gdyż o swey mocy nie mógł zayść tenże obductant daie winę tegoż gospodarza synowi o rany y pierwszemu obductantowi podawał."
        ),
        "uwagi": "Współczesne obdukcje dwóch Żydów pobitych przez syna gospodarza dworskiego w kwietniu 1734 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 335,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 163r (pag. 163 / 161)",
        "data_rok": "1735",
        "data_szczegolowa": "24–28 XI 1735 (Feria 5ta ante S. Catharinae et Feria 2da ante S. Andreae 1735)",
        "kategoria": "Sprawa i komplanacja Starozakonnej Szymonowej Pinkwasowej z Sebastianem Surdką i Tomaszem Gizińskim (bójka o sól w piwie); protestacja Wojciecha Łakowskiego przeciw Mikołajowi Grymkowi; początek inkwizycji z instancji Łakowskiego (Jakub Balowski)",
        "osoby_i_podmioty": "Szymonowa Pinkwasowa (starozakonna, córka Pinkwasowa); Sebastian Surdka [Surdyka?] (uczciwy); Antoni Szulciński (uczciwy); Tomasz Giziński; Wojciech Jazdzyk (komplanator); Augustyn Piotrowczyk (komplanator); Wojciech Łakowski (uczciwy); Mikołaj Grymek (sławetny); Krzysztof Grymek; syn Drozda; Jakub Balowski [Bąkowski?] (uczciwy, świadek)",
        "kwoty_podatki": "4 zł (Sebastian Surdka); 1 zł 15 gr (Tomasz Giziński)",
        "opis_pozycji": "1) Odroczenie sprawy Starozakonnej Szymonowej Pinkwasowej przeciw Sebastianowi Surdce i Antoniemu Szulcińskiemu o pobicie na jarmarku w dzień św. Marcina do sprawy Tomasza Gizińskiego. 2) Sesja z 24 XI 1735 r. przed Urzędem Radzieckim: komplanacja między Szymonową córką Pinkwasową a Sebastianem Surdką i Tomaszem Gizińskim o pobicie pałkami z okazji soli wrzuconej dla żartu do garnka piwa; komplanatorowie Wojciech Jazdzyk i Augustyn Piotrowczyk przyznali powódce 4 zł od Surdki i 1 zł 15 gr od Gizińskiego. 3) Protestacja Wojciecha Łakowskiego przeciw sławetnemu Mikołajowi Grymkowi o pobicie w gospodzie i na ulicy przez swywolną kupę (Krzysztof Grymek, syn Drozda i inni). 4) Sesja z 28 XI 1735 r.: początek inkwizycji na instancję Wojciecha Łakowskiego (zeznanie Jakuba Balowskiego).",
        "transkrypcja": (
            "W sprawie y akcyi między Starozakonną Szymonową Pinkwasową aktorką a pozwanemi uczciwemi Sebastyanem Surdką [Surdyką?] y Antonim Szulcińskim a to racyone pobicia aktorki w jarmark święty żeli chłopskiey [?] w tey sprawie daie się dylacyą do dnia jutrzeyszego aby pozwani stawili do sprawy Tomasza Gizińskiego y sami aby bez pozwów pod temi terminami stawali.\n"
            "Actum Crasnicii Coram Officio Consulari Feria 5ta ante Festum Sanctae Catharinae Virginis et Martiris 1735 Anno [24 XI 1735].\n"
            "Przed tymże Urzędem Radzieckim przysięgłym kraśnickim stała się komplanacya między stronami niżey wyrażonemi w niżey opisaney sposób racyone pobicia Niewierney Szymonowey Córki Pinkwasowey którą chłopi pałkami pobili w jarmark w dzień świętego Marcina z okazyi soli z schowania chłopskiey pod... którą zasypał był w garcu piwa a Sebastyan Surdka z Tomaszem Gizińskim też sól na żart schowali y będąc pytani ieżeli by nie widzieli teyże soli się wymawiali żeśmy nie widzieli. Za które pobicie Szymonowey y wylanie garca półtoragarcowego komplanatorowie zgodzili aby Sebastyan Surdka dał Szymonowey złotych cztery a Tomasz Giziński zł ieden y gr 15 na którey komplanacyi byli Wojciech Jazdzyk y Augustyn Piotrowczyk.\n"
            "Sub Eodem Actu.\n"
            "Przed tenże Urząd Radziecki przysięgły kraśnicki personaliter stanąwszy uczciwy Wojciech Łakowski solennie się z wielkim żalem protestował przeciw Sławetnemu Mikołajowi Grymkowi który na gospodzie powadziwszy się z protestantem y spolnie się pobili potym na ulicy zastąpiwszy protestantowi z swywolną kupą protestanta zbili różnemi razami ku ziemi że aż protestant gwałtu wołał co protestant iterum et iterum protestował żem był bity od tey swywolney kupy y w podeyrzeniu na... protestant ma świadectwo iako był bity y z iakiey okazyi którzy bili Krzysztof Grymek, Drozda syn y inni.\n"
            "Actum Crasnicii Coram Officio Consulari Feria 2da ante Festum Sancti Andreae Apostoli Proxima 1735 Anno [28 XI 1735].\n"
            "Na Instancyą Uczciwego Wojciecha Łakowskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Jakub Balowski [Bąkowski?] tacto pectore haec formalia recognouit: [Jak] Łakowski siedział tyłem do stołu przyszedł do niego Mikołaj [ciąg dalszy na fol. 163v]."
        ),
        "uwagi": "Paginacja 163 (na dole dopisano także '161'); akta przed Urzędem Radzieckim z listopada 1735 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 336,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 163v",
        "data_rok": "1735",
        "data_szczegolowa": "28 XI 1735 (Feria 2da ante Festum S. Andreae 1735)",
        "kategoria": "Dokończenie inkwizycji z instancji Wojciecha Łakowskiego (Jakub Balowski, Bartłomiej Baron); inkwizycja Marcina Daniela z Wilkołaza przeciw Pawłowi Wiatrkowi (Grzegorz Rycerz); inkwizycja Mikołaja Grymka (Stanisław Konarowski)",
        "osoby_i_podmioty": "Jakub Balowski; Mikołaj Grymek; Bartłomiej Baron (świadek); Marcin Daniel (ze wsi Wilkołaza); Grzegorz Rycerz (sławetny, świadek); Paweł Wiatrek (uczciwy); Matyasz Jerzyk; Stanisław Konarowski (uczciwy, świadek); Kowal (Kowal?)",
        "kwoty_podatki": "pieniądze z kaletki skradzione w jarmark św. Franciszka",
        "opis_pozycji": "1) Dokończenie zeznań Jakuba Balowskiego i 2-go świadka Bartłomieja Barona o bójce Mikołaja Grymka z Kowalem i zabraniu czapki. 2) Inkwizycja z instancji pracowitego Marcina Daniela ze wsi Wilkołaza: sławetny Grzegorz Rycerz zeznaje o Pawle Wiatrku i kradzieży pieniędzy z kaletki u Matyasza Jerzyka na jarmarku na św. Franciszka. 3) Inkwizycja z instancji sławetnego Mikołaja Grymka: uczciwy Stanisław Konarowski zeznaje, że widział jak Grymek trzymał za ramię Kowala, a Żyd skoczywszy wypchnął Kowala za drzwi. 4) Początek (ucięty u dołu karty) sprawy między Marcinem Danielem z Wilkołaza a Pawłem Wiatrkiem o kradzież na gospodzie.",
        "transkrypcja": (
            "Grymek y wydarł laskę o ziemię uderzył potym wziąwszy kowala... y uderzył go w gębę potym kowal oświadczył ludziom co ia temu człowiekowi winien a oświadczywszy uderzył go kowal o ławę y w gębę mu dał nawrót potym na dwór wyszli Mikołaj pobiegł po podcieniu a my szli kowal z nami ku domowi potym dogonił Mikołaj kowala w śniegu wojna [?] a on także mówił do Mikołaja a ia tobie com winien cicho co 2 Młodzi przybiegli zaraz kowala za czuprynę wzięli y wołali kijów y bili z temi iak mu czapka spadła iam czapkę wziął y trzymałem umknąwszy na stronę staliśmy z mym kolegą.\n"
            "2dus Testis Bartłomiej Baron sacro pectore similia recognouit.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Pracowitego Marcina Daniela ze wsi Wilkołaza wysłuchana iest Inkwizycya:\n"
            "1mus Testis Sławetny Grzegorz Rycerz sub Juramento pectorali recognouit: z rana przyszedł w mój dom Paweł Wiatrek y zgadał się strony Jarmarku na pospólstwo dużo pokrzywdził a ia kiedym był wójtem żadney krzywdy nie czynił tego a ia mam ludzkie pieniądze y wyjął z gałganikiem z łachy wyjąwszy z nich złotówki bił z nich ale nie iego tylko moi bo go na mieysce włożył co to słyszał u Matyasza Jerzyka to się działo nazajutrz po Jarmarku na Święty Franciszek.\n"
            "Sub Eodem Actu.\n"
            "Na Instancyą Sławetnego Mikołaja Grymka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Stanisław Konarowski tacto pectore recognouit że nie wiem skąd się okazyą wszczęła tylkom widział że Grymek trzymał za ramię kowala a kowal com ci winien potym uderzył w gębę Grymek kowala, kowal powstawszy uchwycił Grymka y uderzył nim o ławę przy piecu tym rozwadziliśmy ich co Żyd skoczywszy wypchnął kowala za drzwi więcey nie wiem co się działo na dworze gdyžem za niemi nie wychodził.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y akcyi między Pracowitym Marcinem Danielem ze wsi Wilkołaza aktorem a pozwanym uczciwym Pawłem Wiatrkiem a to racyone zginienia pieniędzy w jarmark na Święty Franciszek na gospodzie ab... wyięto według powieści aktorowey. Sąd między stronami sprawy..."
        ),
        "uwagi": "Ostatnia karta właściwego tekstu księgi (fol. 163v).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 337,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "wyklejka tylna (rewers formularza z 1820 r.)",
        "data_rok": "1820",
        "data_szczegolowa": "12 IV 1820 (wtórna makulatura introligatorska)",
        "kategoria": "Wtórna wyklejka tylna z XIX w.: niewypełniona część drukowanego formularza przesłuchania świadka Sądu Pokoju Powiatu Kraśnickiego (1820)",
        "osoby_i_podmioty": "Sąd Pokoju Powiatu Kraśnickiego (wtórna wyklejka drukowana z 1820 r.)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Wtórnie użyty jako wyklejka / okładka ochronna na końcu księgi niewypełniony druk urzędowy Sądu Pokoju Powiatu Kraśnickiego z 1820 r. (strona wewnętrzna z pytaniami ogólnymi do drugiego świadka: 'W SZCZEGÓLNOŚCI... W OGÓLNOŚCI ad 1 Nazywam się... lat mam... religii iestem Katolickiey...').",
        "transkrypcja": (
            "[Druk urzędowy z XIX w. użyty wtórnie jako wyklejka tylna woluminu — strona wewnętrzna]:\n"
            "W SZCZEGOLNOSCI ad 2.\n"
            "Znam dobrze... i całą Jego Familią —\n"
            "Po odstąpieniu którego, stawił się drugi świadek\n"
            ": po upomnieniu o wyznanie prawdy zeznał\n"
            "W OGOLNOSCI ad 1\n"
            "Nazywam się... lat mam... religii iestem Katolickiey\n"
            "rodem..., mieszkam..., utrzymuię się...\n"
            "Pod Sądem nie byłem nigdy. —"
        ),
        "uwagi": "Wtórna makulatura introligatorska z XIX wieku (druga strona formularza ze skanu 338).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 338,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "okładka tylna (formularz Sądu Pokoju z 1820 r.)",
        "data_rok": "1820",
        "data_szczegolowa": "12 IV 1820",
        "kategoria": "Wtórna okładka / wyklejka z XIX w.: formularz Sądu Pokoju Powiatu Kraśnickiego z 12 IV 1820 r. (Nr 465) w sprawie zaświadczenia dla jedynaka",
        "osoby_i_podmioty": "Sąd Pokoju Powiatu Kraśnickiego; Komisja Rządowa Spraw Wewnętrznych i Policji; Komisja Wojny; Komisja Województwa Lubelskiego (podmioty urzędowe z 1820 r.)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Strona tytułowa drukowanego formularza Sądu Pokoju Powiatu Kraśnickiego z dnia 12 kwietnia 1820 r. (Nr 465), wydanego na podstawie instrukcji Komisji Rządowych Spraw Wewnętrznych i Policji oraz Wojny z 24 lutego r.b. Nr 141 i wezwania Komisji Województwa Lubelskiego z 9 marca r.b. Nr 6703 w sprawie sądowego dowodu, iż podający jest jedynakiem. Użyty wtórnie przy XIX-wiecznym zabezpieczeniu/oprawie księgi.",
        "transkrypcja": (
            "Działo się w [Kraśniku] na posiedzeniu Sądu Pokoiu Powiatu Kraśnickiego dnia 12. Miesiąca Kwietnia Roku 1820.\n"
            "Nr onucen [?] Nr 465.\n"
            "SĄD POKOIU POWIATU KRASNICKIEGO\n"
            "Przychylaiąc się do Proźby... wydania Mu Sądowego [dowo]du, iż iest Jedynakiem, domagaiącego się; na zasadzie Instrukcyi Kom[missyy] Rządowych Spraw Wewnętrznych i Policyi, tudzież Woyny na [dniu] 24. Lutego r. b. Nr 141 wydaney tudzież wezwania Kommissyi Wo[jewódz]twa Lubelskiego z dnia 9. Marca r. b. N. 6703 wyszłego, celem [przekona]nia się o rzetelności twierdzenia Podaiącego, dozwolił mu wprowadzić [świadków?] przez Niego Swiadków mianowicie...\n"
            "który po upomnieniu o wyznanie prawdy pod [zaprzysiężeniem?] zeznał...\n"
            "W OGOLNOSCI ad 1\n"
            "Nazywam się... lat mam... religii iestem Katolickiey, rodem..., Żonaty. —\n"
            "Mieszkam..., utrzymuię się...\n"
            "Pod Sądem nie byłem nigdy."
        ),
        "uwagi": "Drukowany formularz Sądu Pokoju z Królestwa Polskiego (1820 r.), wtórnie wszyty jako tylna okładka księgi.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 339,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "metryczka końcowa mikrofilmu",
        "data_rok": "1959",
        "data_szczegolowa": "30 X 1959",
        "kategoria": "Metryczka końcowa mikrofilmu AP Lublin (nr mikrofilmu 110403, dawny tom 11)",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie; Laboratorium Mikrofilmowe Archiwum Dokumentacji Mechanicznej",
        "kwoty_podatki": "—",
        "opis_pozycji": "Końcowa klatka techniczna mikrofilmu nr 110403 z dnia 30 października 1959 r., zamykająca zespół 339 skanów Jednostki 24 (dawny nr tomu 11).",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 11\n"
            "NR MIKROFILMU 110403\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "KONIEC\n"
            "DN. 30 M-C 10 ROK 1959 r."
        ),
        "uwagi": "Ostatni skan (339 z 339) Jednostki 24. Całość księgi opracowana w 100%.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 14, f"Oczekiwano 14 skanów, jest {len(new_scans)}"
assert [s["nr_skanu"] for s in new_scans] == list(range(326, 340))

data.extend(new_scans)
assert len(data) == 339, f"Oczekiwano 339 skanów, jest {len(data)}"

with open("main_data_j24_part14.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part14.json:", len(data), "skanów.")
