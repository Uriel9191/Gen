#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 Jednostki 31 (skany 151-175 z 497, pag. 73v-85v, rok 1740, wzm. 1738).
Łączy rekordy Partii 1-6 (#1-#150) z nowymi rekordami (#151-#175) do main_data_j31_part7.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part6.json", "r", encoding="utf-8") as f:
    part6 = json.load(f)

records_part7 = [
    {
        "nr_skanu": "151",
        "pagina": "pag. 73v",
        "data_rok": "1740 (wzm. 1738)",
        "osoby_i_podmioty": (
            "Jan Politański (Szlachetnie Urodzony Pan, manifestant z pasierbem); Franciszek Rosidło (Sławetny, rezydent, pozwany z żoną); "
            "Antoni Tokarczyk (Uczciwy, aktor z żoną); Józef Zdyb (nieboszczyk, 1. mąż aktorki); "
            "Marcin Zdyb (Uczciwy, pozwany); Bartosz Zdyb (starszy brat Marcina, uniewinniony)"
        ),
        "kategoria": "Manifestacja szlachecka / Dekret gruntowy i apelacja",
        "opis_sprawy": "Dwa wpisy z 29 lipca 1740 r.: 1) dokończenie manifestacji szlachcica Jana Politańskiego przeciw rezydentowi Franciszkowi Rosidle o pobicie pasierba kijem po plecach i ciele przed Bramą Sandomierską; 2) dekret w sprawie Antoniego Tokarczyka z małżonką (żoną 1. małżeństwa po zmarłym Józefie Zdybie) przeciw Marcinowi Zdybowi o zaoranie ćwierci roli wbrew dekretowi z listopada 1738 r. (uniewinnienie starszego brata Bartosza Zdyba; Marcin Zdyb skazany na 4 grzywny po połowie stronie i sądowi oraz 3 dni więzienia; pozwany apeluje do Najwyższych Sądów Trybunału Państwa Ordynacji Zamoyskiej).",
        "kwoty_i_podatki": "4 grzywny (po połowie stronie i sądowi); apelacja do Trybunału Ordynacji Zamoyskiej",
        "transkrypcja": (
            "73v\n"
            "...Bożey y miłości bliźniego bez dania okazyi niewinnie manifestantowego pasierba kijem po plecach y po ciele gdzie mógł dostać na koniu siedzącego zbił przed Bramą Sandomierską do którego pobicia obudziła małżonka Sław: Pana Rezydenta.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Antonim Tokarczykiem y Małżonką jego która była pierwszego małżeństwa za Jozefem Zdybem Aktorami a Pozwanym Uczciwym Marcinem Zdybem [nadpisane: Bartosz Zdyb] ato ratione uczynienia kontrawencyi dekretowi który dekret stanął Sub Actu Coram Officio Composito Feria Sexta post Diem Commemorationis Omnium Fidelium Defunctorum in Anno 1738no którey to pozwany mieli dekretem nakazano aby się sami nie interesowali ani sukcesorowie ich do tey ćwierci którą miała dekretem przysądzoną y testamentem od nieboszczyka męża swego czasy wiecznemi darowaną y zapisaną przy mężach urzędnych na tymże testamencie podpisanych. Sąd zważywszy między stronami sprawy wyrozumiawszy ponieważ się nie pokazało na Bartosza Zdybia starszego brata pozwanego więc go Sąd od kontrawencyi przeszłego dekretu wyżey wyrażonego ninieyszym dekretem uwalnia, Marcinowi zaś Zdybiowi że się ważył pole odorać tak w nawozie tak y w polu poorał więc Sąd Marcinowi Zdybiowi od tego zaorania tak y w polu odejścia y za wiolencyą nakazuie aby dał grzywien cztery per medium parti et Iudicio y w więzieniu aby trzy dni siedział a po ninieyszym dekrecie powtornie się ninieyszym dekretem pozwanym nakazuie aby do tego się nie interesowali więcey ani ich sukcesorowie tym dekretem aktorowa strona kontentowała a pozwana strona appellowała do Naywyższych Sądow Trybunału Państwa Ordynacyi Zamoyskiej."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "152",
        "pagina": "pag. 74",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Katarzyna Grzymkowa (Uczciwa, wdowa po Marcinie Grzymku, testatorka); Marcin Grzymek (niegdy zmarły mąż); "
            "Mikołaj Grzymek (syn starszy); Krzysztof Grzymek (syn); Katarzyna Grzymkówna (córka); Jadwiga Grzymkówna (córka)"
        ),
        "kategoria": "Testament / Podział majątku",
        "opis_sprawy": "Rozporządzenie testamentowe przed urzędem obojnym z 29 lipca 1740 r. Uczciwej Katarzyny, wdowy po zmarłym Marcinie Grzymku, dzielącej majątek między czworo dzieci: starszy syn Mikołaj otrzymuje ćwierć pola Lisowską ze stodołą; syn Krzysztof drugą ćwierć Lisowską (szpitalną, kupioną po śmierci męża za 100 zł, z obowiązkiem przeznaczenia 14 zł na msze święte po śmierci matki); córki Katarzyna i Jadwiga trzecią ćwierć pustą Niedźwiadkowską (ponieważ Katarzyna otrzymała już posag, Jadwiga dostaje dwie części tej ćwierci, a Katarzyna trzecią). Synowie zobowiązani są do dożywotniego utrzymania matki (rocznie 1,5 kopy żyta, pół kopy jęczmienia, pół kopy tatarki, 3 kopy jarzyn). Podpisano znakiem krzyża.",
        "kwoty_i_podatki": "100 zł (zakup ćwierci Lisowskiej); 14 zł na msze święte; dożywocie w zbożu i jarzynach",
        "transkrypcja": (
            "74.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Osobiście Stanąwszy Uczciwa Katarzyna niegdy zmarłego Marcina Grzymka Małżonka będąc w starości dużo podeszła nie wiedząc dnia ani godziny śmierci swoiey przecież lubo przy słabości zdrowia iednak z umysłem zdrowym ażeby dzieci moie po śmierci moiey nie wadziły się których dzieci mam czworo Mikołaj, Krzysztof po nim brata y syna poniey Krzysztof y Jadwiga między któremi dziećmi takowe rozporządzenie przy Urzędzie Oboynym czynię: Naprzód Mikołajowi starszemu synowi daię ćwierć pola Lisowską na którey się pobudował z stodołą w którey się chowa. Tę zaś ćwierć Lisowską kupiłam po śmierci męża mego za zło: 100 Krzysztofowi biorę siedlisko z pobudynkami z tey zaś ćwierci y pobudynkow aby Krzysztof lat na moię biedę tegoż nie bronić Panie Boże albo po śmierci moiey na msze święte zło: 14. Trzecią zaś ćwierć pustą Niedźwiadkowską zapisuję córkom Katarzynie y Jadwidze iednak z tą kondycyą że Katarzyna za lepszych czasów y większy posag według możności moiey na ten czas wzięła więc tey ćwierci Niedźwiadkowskiey aby trzecią część partycypowała, a Jadwiga iako już będąc ubogą nie tak iest wyposażona ażeby dwie części tey ćwierci miała. Tych zaś obliguję synow abym miała póki żyć będę od nich po półtory kopy zboża na rok to iest żyta pół kopy, jęczmienia pół kopy, tatarki pół kopy każdey z tych osob abym miała od nich co rocznie kop trzy y warzywa rożnego aby mi na sznurach lub w ogrodzie zagaić cztery. Te zaś dzieci czworo moich obliguję pod błogosławieństwem moim macierzyńskim ażeby mnie według możności swey pochowali y za duszę moię dobrze uczynili. Na którym rozporządzeniu ręką moią własną iako pisać nieumiejąca kładę znak krzyża świętego +\n"
            "Katarzyna Grzymkowa +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "153",
        "pagina": "pag. 74v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Paweł Biegay (Uczciwy, gospodarz); Tomasz Rachoń (Uczciwy, ojciec parobka); syn Tomasza Rachonia (parobek); "
            "Stanisław Kilianek (Uczciwy, świadek); Bartłomiej Rządkowski (Uczciwy, świadek); "
            "Kazimierzowa Rachoniowa (Uczciwa, aktorka); Jan Garczyński (Uczciwy, pozwany)"
        ),
        "kategoria": "Ugoda o służbę / Dekret o gęsi",
        "opis_sprawy": "Trzy wpisy z przełomu lipca i sierpnia 1740 r.: 1) ugoda między Uczciwym Pawłem Biegajem a Tomaszem Rachoniem o służbę syna Rachonia do Bożego Narodzenia (Biegay obiecuje sukmanę, parę trzewików na św. Mikołaj i dwoje butów) w obecności Stanisława Kilianka i Bartłomieja Rządkowskiego; 2) wyrok z soboty (30 lipca 1740 r.) w sprawie Kazimierzowej Rachoniowej przeciw Janowi Garczyńskiemu o pobicie dwóch gęsi — pozwany ma drugą gęś odkupić, zwrócić koszta prawne, dać sądowi grzywnę, siedzieć dzień w więzieniu i przeprosić przy urzędzie; 3) nagłówek sesji z 4 sierpnia 1740 r. (czwartek przed Przemienieniem Pańskim, ciąg dalszy na pag. 75).",
        "kwoty_i_podatki": "Sukmana, para trzewików i 2 pary butów; 1 grzywna sądowi + koszta prawne",
        "transkrypcja": (
            "74v\n"
            "Sub Eodem Actu\n"
            "Stała się Ugoda między U: Pawłem Biegajem y między synem U: Tomasza Rachonia iż pomieniony Paweł Biegay obiecał dać do tego sukmanę kupić temuż synowi Rachoniowemu na Wniebowzięcie Matki Najświętszey parę trzewikow y butow dwoie a co zaś na Świętego Mikołaja to ociec z Bogiem odebrał od Pawła Biegaja. Ten zaś Rachoń obliguje się że syn móy należycie y podciwie dosłuży powinien będzie do God a inquantum by niedosłużył miał ociec się obliguje dosługiwać za syna, ale jeżeli by też powodna racya dla czego by miał syn Rachoniow odeyść od Pawła Biegaja w tym się mają rozsądzić w Urzędzie przy ugodzie byli Uczciwi Stanisław Kilianek y U: Bartłomiey Rządkowski.\n"
            "Actum Crasnicij Officio Aduocatiali et Scabinali Jurato Crasniciensi Die Sabbathi pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwą Kazimierzową Rachoniową Aktorką a Pozwanym Uczciwym Janem Garczyńskim ato ratione pobicia gęsi dwojga które pozwany pobił Sąd między Stronami Sprawy zważywszy ponieważ się pokazało z Inkwizycyi że szkody nie masz więc nakazuie aby pozwany gęś iednę odkupił Aktorce, a Aktorka aby swey drugiej gęsi szkodowała gdyż się nie godzi nie tylko w zbożu ale y na tego gęsi pasać gdyż gęś ma swój obyczay że stłucze, za to zaś że się pozwany ważył sprawiedliwość sobie czynić za to powinien koszta prawne Aktorce wrócić grzywnę iednę dać y w więzieniu dzień siedzieć po wyjściu z więzienia mają się strony obiedwie przy Urzędzie przeprosić.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Feria Quinta ante Festum Transfigurationis Christi Domini pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "154",
        "pagina": "pag. 75",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Maciej Fruga (Uczciwy, reprotestant / protestant); Wojciech Potokowicz (Uczciwy, pozwany); "
            "Marcinowa Ćwiekowa (Uczciwa, pozwana); "
            "Michał Grymuza (Sławetny, aktor); Kazimierz Stachowicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Reprotestacja / Protestacja / Dekret o dług",
        "opis_sprawy": "Trzy wpisy z sierpnia 1740 r.: 1) reprotestacja z 4 sierpnia 1740 r. Uczciwego Macieja Frugi przeciw Wojciechowi Potokowiczowi o oblanie piwem i gorzałką w oczy oraz porwanie za kark; 2) protestacja Macieja Frugi przeciw Marcinowej Ćwiekowej o pomawianie go o nieuczciwe słowa na jej córkę; 3) dekret z 9 sierpnia 1740 r. (wtorek w wigilię św. Wawrzyńca) w sprawie Sławetnego Michała Grymuzy przeciw Kazimierzowi Stachowiczowi o 31 zł 25 gr — pozwany przyznał 10 zł, z których 5 zł ma oddać natychmiast siostrze swojej, a pozostałe 5 zł w 2 ratach po 2 zł 15 gr (na św. Franciszka i św. Marcina), gdyż pieniądze pożyczono na pogrzeb ich ojca.",
        "kwoty_i_podatki": "31 zł 25 gr roszczenia (przyznane 10 zł: 5 zł natychmiast + 2 raty po 2 zł 15 gr)",
        "transkrypcja": (
            "75.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Fruga solennie się reprotestował przeciw Uczciwemu Wojciechowi Potokowiczowi iż reprotestantowi dał podwa razy w łeb raz że mu w piwo nalał gorzałki, aż się reprotestantowi gęby y nosa puściło piwo nazad, po drugi raz pochwycił reprotestanta za kark y trząsł nim pytając się go iakiegoś ty rodu na co reprotestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem stanąwszy Uczciwy Maciey Fruga solennie się protestował przeciw Uczciwey Marcinowey Ćwiekowey iż ona mówiła na protestanta że iakoby miał na iey córkę mówić nie słuszne rzeczy czego się protestant nie czuje być winnym, za które słowa niemówione protestanta przed ludźmi szkalowała słowy nieuczciwemi na które słowa ma protestant świadectwo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 3tia in Vigilia Sancti Laurentij Mar: pxa 1740 Anno\n"
            "W sprawie y Akcyj między Sławetnym Michałem Grymuzą Aktorem a Pozwanym Uczciwym Kazimierzem Stachowiczem ato ratione złotych 31 y gr 25 które Aktor swemi pretensyami pokazał do pozwanego, na które zło: 31 y gr 25 pozwany z swą małżonką nie przyznaie tylko zło: 10. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie ażeby te złotych 10 Aktorowi eo instanti pozwany oddał z których zło: 10 ma Aktor krewney swey oddać eo instanti zło: 5 drugie zaś złotych 5 na pogrzeb oyca ich zaciągnione ma pozwany oddawać na rat dwie po połowie zło: 2 gr 15 pierwszą na Św. Franciszek drugą na Św. Marcin ponieważ te pieniądze na pogrzeb zacią-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "155",
        "pagina": "pag. 75v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Michał Grymuza (aktor); Kazimierz Stachowicz (pozwany); "
            "Majer Eliaszowicz (Niewierny Żyd, aktor); Marcin Latosiewicz (Uczciwy, pozwany); "
            "Szacha Moskowicz (Starozakonny, aktor)"
        ),
        "kategoria": "Dekret / Dylacja / Rozliczenie długu i trzewików",
        "opis_sprawy": "Cztery wpisy z sierpnia 1740 r.: 1) dokończenie dekretu M. Grymuza vs K. Stachowicz ('per medium zapłacone'); 2) sprawa Niewiernego Majera Eliaszowicza przeciw Marcinowi Latosiewiczowi o zepsucie 5 spustów gorzałki — dylacja do piątku bliskiego na świadków; 3) dekret w sprawie Starozakonnego Szachy Moskowicza przeciw Kazimierzowi Stachowiczowi o niedodanie 5 par trzewików wg karty i rozliczenie 10 zł — pozwany ma dać natychmiast 3 zł i parę trzewików męskich na pierwsze żydowskie święta, a prowizję i resztę sąd umarza; 4) nagłówek sesji z 12 sierpnia 1740 r. (piątek po św. Wawrzyńcu, ciąg dalszy na pag. 76).",
        "kwoty_i_podatki": "10 zł długu (6 zł oddane, 4 zł reszty -> wyrok 3 zł + para trzewików)",
        "transkrypcja": (
            "75v\n"
            "...gnione były tedy powinni być per medium zapłacone.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewiernym Maierem Eliaszowiczem Aktorem a Pozwanym Uczciwym Marcinem Latosiewiczem ato ratione zepsowania pięciu spustow gorzałki. Ponieważ Aktor ma świadectwo na to iako pozwany tydzień robotę gnoił w przykaźniu więc w tey sprawie daie się dylacya do Piątku blisko przyszłego ażeby Aktor świadectwo stawił pozwany zaś ażeby bez pozwu stanął pod ten termin wyżey wyrażony.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Starozakonnym Szachą Moskowiczem Aktorem a Pozwanym Uczciwym Kazimierzem Stachowiczem ato ratione nie dodanych pięciu par trzewikow Aktorowi według karty daney pozwany neguie żem tylko nie dodał par dwóch item pozwany zaciągnął u Aktora złotych 10 na które zło: 10 dał pozwany Aktorowi zło: 6 reszty zostało zło: 4, te zaś zło: 6 Aktor sobie rachował za prowizyą. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany Aktorowi dał eo instanti zło: 3 y parę trzewików męskich na pierwsze żydowskie święta aby Aktorowi oddał pretensye wszystkie ratione prowizyi y dodania trzewikow Sąd umarza.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Laurentij pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "156",
        "pagina": "pag. 76",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (Niewierny Żyd, aktor); Szymon Winiarz (Uczciwy, pozwany); "
            "Majer Eliaszowicz (Niewierny Żyd, instygator / aktor); Pawłowa Czaplińska (Uczciwa, świadek); "
            "Marcin Latosiewicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret gorzelniczy / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z 12 sierpnia 1740 r.: 1) wyrok w sprawie Niewiernego Leybusia Ayzykowicza przeciw Szymonowi Winiarzowi o spust gorzałki ('sama woda' wg aktora) — sąd nakazuje dodać anyżu i dobrze wyrobić 3 spusty gorzałki, a za znieważenie aktora winiarz ma iść do więzienia; 2) inkwizycja na instancję Niewiernego Majera Eliaszowicza — świadek Uczciwa Pawłowa Czaplińska zeznaje o zamieszkaniu w komorze w winiarni Berkowej z Marcinem Latosiewiczem i o przymuszaniu do roboty gorzałki; 3) początek wyroku Majer Eliaszowicz vs Marcin Latosiewicz o 3 spusty gorzałki (dokończenie na pag. 76v).",
        "kwoty_i_podatki": "3 spusty gorzałki (obowiązek wyrobienia z anyżem)",
        "transkrypcja": (
            "76.\n"
            "W sprawie y Akcyj między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Szymonem Winiarzem ato ratione spustu gorzałki Aktor powiada że prawie samą wodę pozwany przyniósł, a ten spust był dobry gorzałki. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie ażeby do tego spustu gorzałki dał anyżu co potrzeba a czego nie dostanie to powinien będzie winiarz na tym szkodować za znieważenie zaś Aktora że go pozwany skonfundował na sąd na więzienie temuż winiarzowi Sąd powtornie przykazuie ażeby należycie tych trzech spustow gorzałki dopilnował które ma ieszcze u siebie ażeby Aktor szkody nie miał.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Niewiernego Maiera Eliaszowicza wysłuchana iest Inkwizycya:\n"
            "Uczciwa Pawłowa Czaplińska Sub Bona Conscientia zeznała że ia mieszkając komorą w Winiarni Berkowey z Marcinem Latosiewiczem iego rzeczy żadnych nie doglądałam ani iego roboty ani przykazkow ienom to słyszała że mówił Maier do niego na co mi robotę gnoisz a nie robisz do którey roboty przymuszał go y przemawiali się z sobą o te tylko roboty.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Niewiernym Maierem Eliaszowiczem Aktorem a Pozwanym Uczciwym Marcinem Latosiewiczem ato ratione trzech spustow gorzałki którą powiada Aktor że ią do tych czas ma ale się na nic nie zda w czym się pozwany wymawia że w tey gorzałce nie winien gdyż żyto rość nie chciało anim słodu zgnoił ani roboty ale według czasu tę gorzałkę wyrobiłem do czego się winnym nie czuję do juramentu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "157",
        "pagina": "pag. 76v",
        "data_rok": "1740 (wzm. ok. 1727–1728)",
        "osoby_i_podmioty": (
            "Majer Eliaszowicz (aktor); Marcin Latosiewicz (pozwany); "
            "Piotr Koruch (Sławetny, mieszczanin urzędowski, instygator); Ewa Koruchowa (żona Piotra Korucha, instygatorka); "
            "Pawłowa Czaplińska [Marysia] (Uczciwa, wdowa przed 12–13 laty, świadek); Szaul Wigdorowicz (Starozakonny, obywatel kraśnicki)"
        ),
        "kategoria": "Dekret gorzelniczy / Inkwizycja (Urzędów)",
        "opis_sprawy": "Dwa wpisy z sierpnia 1740 r.: 1) dokończenie dekretu Majer Eliaszowicz vs Marcin Latosiewicz — pozwany ma wyrobić własnym kosztem i oddać aktorowi spust gorzałki po św. Franciszku w tydzień, a na dwóch pozostałych spustach szkoduje aktor (żyto nie chciało rość); 2) inkwizycja z 16 sierpnia 1740 r. (wtorek po Wniebowzięciu NMP) na instancję Sławetnego Piotra Korucha i jego żony Ewy mieszczan miasta Urzędowa — świadek Uczciwa Pawłowa Czaplińska zeznaje, że 12 lub 13 lat temu jako wdowa posługiwała u Starozakonnego Szauła Wigdorowicza i widziała, jak Pani Piotrowa Koruchowa oddała Szaułowi pieniądze na stole ('Marysiu pamiętaj!').",
        "kwoty_i_podatki": "1 spust gorzałki na koszt M. Latosiewicza; pieniądze oddane Sz. Wigdorowiczowi",
        "transkrypcja": (
            "76v\n"
            "...się zabiera mówiąc żem tey gorzałce nie winien że się nie udawała Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany dał Aktorowi spust gorzałki który aby wyrobił swym kosztem wszystkiem wyrobił y oddał po Świętym Franciszku w tydzień unikając obrazy Pana Boga Aktor zaś na tych dwóch spustach gorzałki ma szkodować ponieważ nakupił żyta takowego które rość nie chciało.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 3tia post Festum Assumptionis in Coelum Gloriossimae Mariae Virginis pxa 1740\n"
            "Na Instancyą Sławetnego Piotra Korucha y Ewy Małżonki iego Mieszczan Miasta Urzędowa wysłuchana iest Inkwizycya którey Inkwizycyi sequitur tenor talis:\n"
            "Uczciwa Pawłowa Czaplińska Sub Juramento pectorali zeznała iż ia będąc wdową na ten czas temu iest lat albo 12 albo 13 posługiwałam u Starozakonnego Saula Wigdorowicza Obywatela Krasnickiego y iego chusty wzięłam do prania które mi przychodziły od wody y zastałam Panią Piotrową Koruchową która oddawała Saulowi pieniądze tego nie wiem siłę iey pieniędzy oddała alem te pieniądze zastała na stole na kupie leżące które pieniądze Saulowi oddawszy przyszła Pani Koruchowa do mnie y prosiła mnie mówiąc te słowa Marysiu pamiętay ażebyś swego czasu przyznała mi tego że oddaię pieniądze Saulowi a samego w domu nie masz aby napisał w regestr com oddała.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "158",
        "pagina": "pag. 77",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Jakub Bielecki (Uczciwy, młynarz grzebienny, protestant z żoną); Franciszkowa Potokowiczowa (Sławetna, pozwana); "
            "Piotr Potokowicz (Sławetny, pozwany); Łukasz Potokowicz (syn Franciszka, pozwany); "
            "Grzegorz Pilaszkiewicz (Sławetny, obdukowany); Stanisław Kidacz (Sławetny, pozwany); Adam Sołoniak (Sławetny, pozwany ze szwagrami)"
        ),
        "kategoria": "Protestacja / Obdukcja rany i rabunku",
        "opis_sprawy": "Dwa wpisy z 16 sierpnia 1740 r.: 1) protestacja Uczciwego Jakuba Bieleckiego młynarza grzebiennego z małżonką przeciw Sławetnej Franciszkowej Potokowiczowej, Piotrowi Potokowiczowi i Łukaszowi synowi Franciszka Potokowicza o zadanie złodziejstwa o ser, zrzucenie odzienia z żony i pobicie (wybity palec uszny u prawej ręki); 2) początek obdukcji Sławetnego Grzegorza Pilaszkiewicza (dwie rany na lewej jagodzie, oko sine podbite, dwa siniaki na lewej ręce, zaginione 2 zł 23 gr 1/2 oraz czapka za 3 zł), oskarżającego Sławetnego Stanisława Kidacza, Adama Sołoniaka i jego szwagrów (dokończenie na pag. 77v).",
        "kwoty_i_podatki": "2 zł 23 gr 1/2 oraz czapka warta 3 zł (zaginione przy pobiciu)",
        "transkrypcja": (
            "77.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Jakub Bielecki Młynarz Grzebienny y z Małżonką swoią którzy się protestowali o swą ciężką konfuzyą że małżonce protestantowey zadała złodzieystwo o ser y tegoż protestanta małżonka z siebie wszystkiego odzienia z siebie musiała zrzucić, po tym wytrzęsieniu się protestantkę głowę obito pięściami y policzki bito któremu pobiciu y zadaniu złodzieystwa daie winę Sław: Franciszkowey Potokowiczowey, Sław: Piotrowi Potokowiczowi y synowi Łukaszowi Franciszka Potokowicza w którym biciu protestantce palec uszny u prawey ręki wybito.\n"
            "Sub Eodem Actu\n"
            "Obductio Sław: Grzegorza Pilaszkiewicza który pokazał takowe razy: na jagodzie lewey ran dwie iedna na członek wzdłuż druga na paznogieć na lewey oko sine podbite z powiekami y dużo opuchłe na lewey ręce siniakow dwa ieden na ramieniu przez wszystkie ramię drugi siniak na dłoń szeroki obadwa siniaki krwią zaszłe y napuchłe w tym hałasie obduktantowi zginęło zło: 2 gr 23.5 y czapka za którą dał zło: 3 któremu pobiciu daie winę Sław: Stanisławowi Kidaczowi z którego okazyą wszczęła się Sław: Adamowi Sołoniakowi y szwagrami iego którzy obduktanta na ziemi bili po krzyżu na który obduktant dużo utyskuie, nie dosyć na tym że Sław: Adam..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "159",
        "pagina": "pag. 77v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (obdukowany / instygator); Adam Sołoniak (pozwany); "
            "Stanisław Kidacz (Sławetny, obdukowany); Mikołaj Okuń (pozwany); Jan Okuń (syn Mikołaja, sprawca pobicia); "
            "Herszek Saulowicz (Niewierny, nabywca placu); Judyta Saulowiczowa [Judyta Zorachówna] (żona Herszka); "
            "Antoni Szulciński (Uczciwy, świadek)"
        ),
        "kategoria": "Obdukcye / Nadanie placu / Inkwizycja",
        "opis_sprawy": "Cztery wpisy z sierpnia 1740 r.: 1) dokończenie obdukcji Grzegorza Pilaszkiewicza; 2) obdukcja z 17 sierpnia 1740 r. (środa po Wniebowzięciu NMP) Sławetnego Stanisława Kidacza (siniak na lewej łopatce, guz za uchem), oskarżającego Grzegorza Pilaszkiewicza oraz Mikołaja Okunia za syna jego Jana bijącego kijem/kłonicą; 3) wydzielenie przez urząd obojny pustego placu (12 na 12 łokci, bez sukcesorów) Niewiernym Herszkowi Saulowiczowi i Judycie z domu Zorachówna na wybudowanie chałupki; 4) początek inkwizycji na instancję Grzegorza Pilaszkiewicza — 1. świadek Antoni Szulciński (dokończenie na pag. 78).",
        "kwoty_i_podatki": "Plac pusty 12 x 12 łokci pod zabudowę",
        "transkrypcja": (
            "77v\n"
            "...Sołoniak krwią zalawszy y siniaki ale ieszcze na swych szwagrow wołał aby obduktanta bili.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Assumptionis in Coelum Gloriossimae Mariae Virginis pxa Anno Dni 1740\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Stanisław Kidacz który takowe pokazał razy: na łopatce lewey raz sini y krwią zaszły pod uchem guz napuchły y na kark utyskuie obduktant y na głowę któremu pobiciu daie winę Sławetnemu Grzegorzowi Pilaszkiewiczowi y Mikołajowi Okuniowi za syna swego Jana który obduktanta kijem czyli kłonicą bił y pogobłował.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Osobiście stanąwszy Niewierny Herszek Saulowicz y Judyta de gente Zorachowna Małżonkowie żądali od pomienionego Urzędu Oboynego ażeby mogli mieć kawałek placu pustego pogorzeliskowego na wybudowanie sobie chałupki na których Affektacyą Urząd upatrzywszy kawałek placu do którego żadnego sukcesora nie masz, tymże pomienionym wydzielili tak w szerz iako y wzdłuż po łokci 12 na którym placu pozwolił się Urząd pomienionym małżonkom budować y tenże kawałek placu trzymać wiecznemi czasy z swemi sukcesorami teraz y na potym będącemi.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Grzegorza Pilaszkiewicza wysłuchana iest Inkwizycya którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Antoni Szulciński Sub Bona Conscientia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "160",
        "pagina": "pag. 78",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Antoni Szulciński (świadek); Mikołaj Okuń; Stanisław Kidacz; Grzegorz Pilaszkiewicz; Paweł Żychowski; "
            "Adam Sołoniak; "
            "Maciej Fruga (instygator); Mikołaj Grzymek (Sławetny, świadek); Wojciech Potokowicz (wspomniany)"
        ),
        "kategoria": "Inkwizycje cechowe",
        "opis_sprawy": "Dwa wpisy z 17 sierpnia 1740 r.: 1) dokończenie zeznań Antoniego Szulcińskiego na instancję Grzegorza Pilaszkiewicza — bójka przy piciu miodu na gospodzie w towarzystwie Mikołaja Okunia, Stanisława Kidacza, Grzegorza Pilaszkiewicza i Pawła Żychowskiego o bity szóstak na flaszkę miodu, interwencja żony Pilaszkiewicza i Adama Sołoniaka; 2) początek inkwizycji na instancję Macieja Frugi — Sławetny Mikołaj Grzymek zeznaje o dawnej kłótni w cechu szewskim między Frugą a Wojciechem Potokowiczem o dolanie gorzałki do piwa (dokończenie na pag. 78v).",
        "kwoty_i_podatki": "Bity szóstak na flaszkę miodu",
        "transkrypcja": (
            "78.\n"
            "...zeznał żeśmy się zabawiali na gospodzie miód pijąc przy tey kupie siedzieli 4 osoby Mikołay Okuń Stanisław Kidacz Grzegorz Pilaszkiewicz y Paweł Żychowski a iam od nich zaproszony na szklankę miodu który ia przyszedłszy tom widział że Grzegorz Pilaszkiewicz dobył szóstaka bitego y dał Stanisławowi Kidaczowi aby dał na miodu flaszkę miodu Stanisław Kidacz mówi do Grzegorza Pilaszkiewicza coś mi winien szóstak bity y schował go do swey kieszeni którego szóstaka bitego hałas się między niemi począł y tom widział że Grzegorz Pilaszkiewicz dobywał pieniędzy y na stole kładł alem tego nie widział gdzie się te pieniądze podziały y tom widział że się przemawiali o ten szóstak bity słowy ty kpie tyś sam taki po tym skoczył Kidacz do Pilaszkiewicza uderzył go w gębę za którym uderzeniem Pilaszkiewicz pochwycił za czuprynę Kidacza y sama żona Pilaszkiewiczowa nie wiem skąd się wzięła na ten czas obydwa za czuprynę wodzili, tego zaś nie wiem kto skaleczył Grzegorza Pilaszkiewicza w oko, y tomo widział że z nosa krew ciekła Pilaszkiewiczowi a Adam Sołoniak wyszedł dawał mu chustkę ucierać się a Pilaszkiewicz mu wyzwał.\n"
            "Na Instancyą U: Macieja Frugi wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "Sławetny Mikołay Grzymek zeznał że w dawney okazyi w izbie między Frugą y W: Potokowiczem daliśmy na cechę potraw podskarbim tom słyszał Frugi że mówił na cechu ku tobie Woyciechu Potokowiczu coś mi affront uczynił coś mi gorzałki w piwo nalał przez co miałem niezdrowie a on mu odpowiedział że my się już przeprosili w tey sprawie czego ty chcesz odemnie wziąwszy Frugę za barki trząsł nim y pytał się go iakiegoś ty rodu, iakiego ia rodu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "161",
        "pagina": "pag. 78v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (świadek); Matyasz Fruga [Maciej Fruga] (aktor / pozwany); Wojciech Potokowicz (instygator / pozwany); Kępina (siostra świadka?); "
            "Jakub Bielecki (Uczciwy, młynarz grzebienny, aktor z żoną); Franciszek Potokowicz (Sławetny, pozwany z żoną); "
            "Wawrzyniec Sołoniak (Uczciwy, świadek)"
        ),
        "kategoria": "Inkwizycje / Dekret dylacyjny",
        "opis_sprawy": "Trzy wpisy z 17 sierpnia 1740 r.: 1) dokończenie zeznań Mikołaja Grzymka o zajściu w cechu między Matyaszem Frugą a Wojciechem Potokowiczem (wypuszczenie wiatru spod spodni i uderzenie w twarz przez siostrę Kępinę); 2) dylacja w sprawie Jakuba Bieleckiego młynarza grzebiennego z małżonką przeciw Franciszkowi Potokowiczowi z małżonką o zaginiony ser do piątku bliskiego; 3) inkwizycja na instancję Wojciecha Potokowicza — świadek Wawrzyniec Sołoniak zeznaje o przeprosinach na gospodzie i szóstaku bitym na cech.",
        "kwoty_i_podatki": "Bity szóstak na cech",
        "transkrypcja": (
            "78v\n"
            "...Fruga mówił do niego wołay że na mnie iakiego rodu iestem Woyciech Potokowicz mówił do Frugi dayże pokój niech nie mówię nic, potym wyrwało się krutko ducha śmierdzącego wypuścił z pod spodni, co sobie uchwycił Potokowicz że na mój ród plaga gawisz w czym się Fruga wymawiał y przepraszał że nie na twój ród ale mi się wyrwało przy czym było tak wielu ludzi że go w ten czas za to uderzyła siostra moia Kępina w śmiertną twarz.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Jakubem Bieleckim Młynarzem Grzebiennym y Małżonką iego Aktorami a Pozwanym Sławetnym Franciszkiem Potokowiczem z Małżonką swoją ato ratione sera zginionego o który ser stał się hałas publika y bitwa w którey sprawie daie Sąd dylacyą do Piątku blisko przyszłego ażeby strony stawiły świadectwo y ażeby strona pozwana stawała bez pozwu pod temi terminami.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Woyciecha Potokowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Wawrzyniec Sołoniak zeznał że ia tego nie widziałem ani nie wiem o tym ktoby to miał uczynić co gorzałki w piwo nalał albo piwem częstował Woyciech Potokowicz Maryasza Frugę za co go przeprosił na gospodzie y darował mu to Fruga przy tak wielu ludzi ten zaś szóstak bity co dał był Fruga na cechę ten szóstak bity iest oddany Kocyńskiej [Rocyńskiej?] którey kazał Maryasz Fruga oddać za swóy dług o się zaś w cechu przemawiali ale na siebie żadnego słowa nie wymówili szpetnego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "162",
        "pagina": "pag. 79",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Uczciwy, aktor); Matyasz Fruga (Uczciwy, pozwany); "
            "Grzegorz Pilaszkiewicz (Sławetny, aktor); Adam Sołoniak (Sławetny, pozwany); Stanisław Kidacz (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret cechowy / Dylacja",
        "opis_sprawy": "Dwa wpisy z 17 sierpnia 1740 r.: 1) wyrok w sprawie Uczciwego Wojciecha Potokowicza przeciw Matyaszowi Frudze o zhańbienie cechu przez wypuszczenie smrodliwego ducha w cechu — pozwany ma dać do ołtarza św. Anny 2 funty wosku, przeprosić publicznie w domu cechmistrza przy kongregacji braci cechowych oraz siedzieć dzień w więzieniu (koszta umorzone); 2) dylacja do piątku bliskiego w sprawie Sławetnego Grzegorza Pilaszkiewicza przeciw Adamowi Sołoniakowi i Stanisławowi Kidaczowi o podbicie oka i poranienie.",
        "kwoty_i_podatki": "2 funty wosku do ołtarza św. Anny",
        "transkrypcja": (
            "79.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Woyciechem Potokowiczem Aktorem a Pozwanym Uczciwym Matyaszem Frugą ato ratione pokonfundowania się w cechu za które pokonfundowanie iako się z Inkwizycyi pokazało że już się przeprosił Aktora na gospodzie. Ratione zaś ducha śmierdzącego wypuszczenia w cechu co pozwany wypuścił lubo był laską bity od pewney mężatki iednak Sąd za to znieważenie cechu y postpozycyą cechową nakazuie ażeby pozwany dał do ołtarza Świętey Anny funtów wosku dwa, zaś ten hałas y publika stanęła w cechu w domu cechmistrzowskim tamże na tymże mieyscu przy kongregacyi braci cechowych publice aby się przeprosili po których przeprosinach obydwie strony nie mają mieć do siebie żadney za grzywny zaś Sąd swoie nakazuie pozwanemu ażeby dzień więzienia siedział koszta zaś pomiarkowawszy że są równe między stronami te Sąd umarza ażeby strona stronie ich nie oddawała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem a Pozwanemi Sławetnymi Adamem Sołoniakiem y Stanisławem Kidaczem ato ratione okaliczenia podbicia oka y poranienia Aktora w tey sprawie daie się dylacya do Piątku blisko przyszłego ażeby obie strony stawiły świadectwo kto to pobicie y poranienie zadał Aktorowi y strony pozwane aby stawały bez pozwu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "163",
        "pagina": "pag. 79v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Nawtol Leyzorowicz (Starozakonny, aktor); Piotr Potokowicz (Sławetny, pozwany); "
            "Adam Sołoniak (Sławetny, instygator); Stanisław Kidacz (Sławetny, instygator); "
            "Mikołaj Przepał (pracowity, świadek); Grzegorz Pilaszkiewicz (wspomniany)"
        ),
        "kategoria": "Dekret o dług i obuwie / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z 23 sierpnia 1740 r. (wigilia św. Bartłomieja): 1) wyrok w sprawie Starozakonnego Nawtola Leyzorowicza przeciw Piotrowi Potokowiczowi o przyznane 6 zł 12 gr, prowizję oraz parę butów i 5 par trzewików (pozwany przyznał 3 pary) — sąd nakazuje oddać aktorowi w przyszłą niedzielę parę butów i 3 pary trzewików, a przed św. Michałem 6 zł 12 gr kapitału oraz 2 zł 2 gr prowizji (łącznie wpisane jako 8 zł 12 gr) i koszta prawne; 2) początek inkwizycji na instancję Sławetnych Adama Sołoniaka i Stanisława Kidacza — 1. świadek pracowity Mikołaj Przepał zeznaje o piciu u Kidacza i przyjściu Grzegorza Pilaszkiewicza (dokończenie na pag. 80).",
        "kwoty_i_podatki": "6 zł 12 gr + 2 zł 2 gr prowizji (zapisane: 8 zł 12 gr) + para butów i 3 pary trzewików",
        "transkrypcja": (
            "79v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi in Vigilia Sancti Bartholomaei pxa Anno Dni 1740\n"
            "W sprawie y Akcyj między Starozakonnym Nawtolem Leyzorowiczem Aktorem a Pozwanym Sławetnym Piotrem Potokowiczem ato ratione złotych przyznanych zło: 6 y gr 12 które winien pozwany Aktorowi y prowizyą Aktor powiada że za niedziel 60 prowizyą winien a pozwany neguie żem tylko winien prowizyą od postu także pozwany winien Aktorowi butow parę y trzewikow par pięć z trzewikow pozwany neguie żem tylko winien par 3. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu unikając obrazy Pana Boga między stronami ażeby pozwany oddał w przyszłą niedzielę Aktorowi parę butow y trzewikow par trzy a żeby oddał przed Świętym Michałem złotych zaś gr 12 od których porachowana iest prowizya od postu aż do Świętego Franciszka którey się należy zło: 2 y gr 2, którą prowizyą przyłączywszy do kapitału ma oddać złotych ośm y gr 12 y koszta prawne które ma Aktor y mieć będzie to ażeby pozwany Aktorowi wrócił.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Adama Sołoniaka y Sław: Stanisława Kidacza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis pracowity Mikołay Przepał Sub Juramento zeznał żeśmy siedzieli u iednego rogu stoła a Kidacz z innemi u drugiego rogu stoła w tym przyszedł Grzegorz Pilaszkiewicz y częstował go Kidacz tam z sobą pijąc po małey chwili aż się kupą my się do tego od-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "164",
        "pagina": "pag. 80",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Mikołaj Przepał (świadek); Grzegorz Pilaszkiewicz; Stanisław Kidacz; Adam Sołoniak; "
            "syn Okoniów [Jan Okuń?] (wspomniany); Maciej Hażek [Maciej Kazek?] (świadek)"
        ),
        "kategoria": "Inkwizycja o bójkę",
        "opis_sprawy": "Dokończenie inkwizycji z 23 sierpnia 1740 r. na instancję Adama Sołoniaka i Stanisława Kidacza: zakończenie zeznań Mikołaja Przepała (kłótnia o tynfa / bity szóstak, uderzenie Pilaszkiewicza twarzą o róg stołu, podanie chustki przez Adama Sołoniaka, przyjście żony Pilaszkiewicza oraz syna Okoniów, który bił Kidacza) oraz zeznanie 2. świadka Macieja Hażka o sprzeczce o bity szóstak i przyjściu Żyda.",
        "kwoty_i_podatki": "Tynf / szóstak bity (przedmiot sprzeczki)",
        "transkrypcja": (
            "80.\n"
            "...rażey kupy do tego nie interesowali, potym dobył Pilaszkiewicz z worka czyli z tey tynfa y wyrzucił na stół mówiąc topie albo nie mam za co pić, także y Kidacz dobył swego także wyrzucił na stół y spadł pod stół czyli tynf czyli szóstak bity aż go szukał po podstołu w tym razie dał w gębę Pilaszkiewicz obadwa za czupryny się porwali y trzymając się za czupryny uderzył Kidacz twarzą o stół Pilaszkiewicza aż go krew oblała widząc Adam Sołoniak do niego ieszcze mu dał swojej chustki na ucieranie którey mu nie oddał, potym przybiegła żona Pilaszkiewicza tom widział że darła za czuprynę Kidacza y na niego wołała łosis matkę ścipło ty y innemi słowami beształa, iednakże tom słyszał że się początek tey zwadki stał z szóstaka bitego że mówił Pilaszkiewicz do Kidacza żem ci dał szóstak bity a on mówił żeś nie dał y z tego się zwadzili. A rodziwe żeby był nie przyszedł z kijem syn Okoniow y nie począł bić Kidacza to by ta bitwa mogła być bez pobicia Pilaszkiewicza rozwiedziona y gdyby byli nie oddarli żony Pilaszkiewicza to by byli Kidacza stłukli między sobą.\n"
            "Sub Eodem Actu\n"
            "2dus Testis Maciey Hażek zeznał żem ia przyszedłszy do czarney to się już wadzili Kidacz z Pilaszkiewiczem o szóstak bity że mówił Pilaszkiewicz do Kidacza żem ci dał szóstak bity a Kidacz się wymawiał iemu day mi pokój nie dałeś, masz ci y drugi szóstak bity alem tego nie widział czy go dobył czyli ani w tym przyszedł Żyd po mnie y poszedłem z nim."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "165",
        "pagina": "pag. 80v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Antoni Janicki (Szlachetnie Urodzony Pan, aktor); Szymon Marszałek (Sławetny, pozwany); "
            "Grzegorz Pilaszkiewicz (Sławetny, aktor); Adam Sołoniak (Sławetny, pozwany); Stanisław Kidacz (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret o dług / Dekret o pobicie",
        "opis_sprawy": "Dwa wpisy z 26 sierpnia 1740 r. (piątek po św. Bartłomieju): 1) wyrok w sprawie Szlachetnie Urodzonego Pana Antoniego Janickiego przeciw Sławetnemu Szymonowi Marszałkowi o przyznane 31 zł długu — spłata w 5 ratach (3 raty po 6 zł, 2 raty po 6 zł 15 gr: po św. Franciszku, na Trzech Króli 1741 r., na Świątki, na Wniebowzięcie NMP i na św. Franciszka) z prowizją w miarę możności, roszczenia o konia sąd umarza; 2) początek wyroku w sprawie Sławetnego Grzegorza Pilaszkiewicza przeciw Adamowi Sołoniakowi i Stanisławowi Kidaczowi o podbicie oka i zaginienie 2 tynfów, 23 gr 1/2 oraz czapki (dokończenie na pag. 81).",
        "kwoty_i_podatki": "31 zł długu w 5 ratach (3 x 6 zł + 2 x 6 zł 15 gr); 2 tynfy i 23 gr 1/2 + czapka",
        "transkrypcja": (
            "80v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Sancti Bartholomaei pxa Anno Dni 1740\n"
            "W sprawie y Akcyj między Szlachetnie Urodzonym Panem Antonim Janickim Aktorem a Pozwanym Sławetnym Szymonem Marszałkiem ato ratione długu przyznanego złotych 31 który ma Aktor u pozwanego. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie pozwanemu aby dług wyżey wyrażony oddał na rat 5 trzema ratami po złotych sześć, a dwiema ratami po zło: 6 y gr 15. Pierwsza rata po Święcie Świętego Franciszka w tydzień, 2ga rata na Święto Trzech Królów w roku da Bóg przyszłym 1741, 3tia rata na Świątki, 4ta rata na Wniebowzięcie Matki Najświętszey, 5ta rata na Święty Franciszek. Te raty ażeby punktualnie pozwany według terminow naznaczonych oddawał powtornie ninieyszym dekretem nakazuiemy y od tych pieniędzy ma się znać pozwany aby im też prowizyi co możności iego aby pozwany Aktorowi dawał. Ratione zaś konia którą miał Aktor do pozwanego tę pretensyą Sąd umarza.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem sprawy a Pozwanemi Sławetnemi Adamem Sołoniakiem y Stanisławem Kidaczem ato ratione pobicia Aktora y zginienia tynfow dwóch y gr 23.5 y czapki między temi mężami stał się hałas o co stało bić rzecz iest między Aktorem y Stanisławem Kidaczem że Aktor mówił na Stanisława Kidacza żem ci dał szóstak bity na miód, a on tego negował y z Inkwizycyi nie pokazało żeby go wziął Sąd między Stronami zważywszy kontrowersye y Inkwizycyą przesłuchawszy ponieważ się pokazało na Stanisława Kidacza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "166",
        "pagina": "pag. 81",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (Sławetny, aktor / szafarz, pozwany); Stanisław Kidacz (Sławetny, pozwany); "
            "Adam Sołoniak (Sławetny, rezydent, manifestant); Jan Okuń (szwagier Kidacza, wspomniany)"
        ),
        "kategoria": "Dekret i apelacja / Manifestacja rezydenta",
        "opis_sprawy": "Trzy wpisy z przełomu sierpnia i września 1740 r.: 1) dokończenie dekretu G. Pilaszkiewicz vs A. Sołoniak i S. Kidacz — Kidacz skazany na 2 grzywny dla aktora i 1 grzywnę sądowi; Pilaszkiewicz za wyzwiska ukarany 2 grzywnami sądowi i dniem więzienia (rany na plecach sąd umarza); Adam Sołoniak uwolniony od zarzutu bójki (ma tylko zwrócić czapkę i porozumieć się o chustkę); strona aktorowa apeluje do Trybunału Zamoyskiego na kadencję św. Marcina; 2) manifestacja Sławetnego Adama Sołoniaka na ten czas rezydenta przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi szafarzowi o spoliczkowanie na gospodzie; 3) nagłówek sesji z 5 września 1740 r. (poniedziałek przed Narodzeniem NMP, ciąg dalszy na pag. 81v).",
        "kwoty_i_podatki": "2 grzywny dla G. Pilaszkiewicza, 1 + 2 grzywny sądowi; apelacja do Trybunału Zamoyskiego",
        "transkrypcja": (
            "81.\n"
            "...że z Inkwizycyi że Aktora trzymając za czuprynę y on twarz o róg stoła uderzył za którym uderzeniem podbił oko Aktorowi y poranił, za które podbicie oka y poranienie nakazuie Sąd aby dał Aktorowi grzywien dwie Sądowi grzywnę iednę, zaś Aktor pokazało się że małżonkę iego pozwanego za czuprynę dobrze dorwał y szwagier bratem swym Janem Okoniem a do tego słowa nieuczciwe wołał które już dekretami mieyskiemi osądzone y obwarowane a on ważył się wywoływać więc za te słowa wywoływane ma dać Sądowi grzywien dwie y więzienia ażeby Aktor z pozwanym dzień siedzieli po wyjściu aby się przeprosili że zaś pokazało z obdukcyi że Aktor y pozwany mieli po plecach y po rękach te Sąd umarza ponieważ obiema się dostały. Ponieważ się pokazało z Inkwizycyi na Adama Sołoniaka że okazyą nie był do bitwy ani zwadki więc go Sąd uwalnia od imputacyi a o chustkę mają się zgodzić z Aktorem a czapkę aby oddał tym dekretem strona aktorowa nie kontentowała się od którego appellowała do Naywyższych Sądow Trybunału Zamoyskiego na kadencyą przyszłą Św. Marcina.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Adam Sołoniak na ten czas Rezydent solennie się z wielkim żalem manifestował przeciw Sław: Grzegorzowi Pilaszkiewiczowi Szafarzowi iż on manifestantowi dał policzek na gospodzie o który policzek manifestant pomienionemu Grzegorzowi na gospodzie nie upominał się na co manifestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Nativitatis Gloriossimae Mariae Virginis pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "167",
        "pagina": "pag. 81v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Paweł Wiątek [Paweł Wiatek] (Uczciwy, protestant); Maciejowa Łapczyna (Uczciwa, córka Wiatka, pobita); stara Łapiska (teściowa, pozwana); "
            "Icek Oszyjowicz (Niewierny Żyd, wierzyciel); Walenty Fabrowicz (Uczciwy, zastawca kontusza); "
            "Kazimierz Tokarczyk (Uczciwy, protestant z synem i córką); Kazimierz Rachoń (Uczciwy, pozwany z żoną i córką)"
        ),
        "kategoria": "Protestacje / Taksa kontusza",
        "opis_sprawy": "Cztery wpisy z września 1740 r.: 1) protestacja z 5 września 1740 r. Pawła Wiatka i jego córki Maciejowej Łapczyny przeciw starej Łapiskiej o pobicie synowej (4 razy na prawej ręce i prawym boku); 2) taksa kontusza makowego czyli popielatego z zastawu Uczciwego Walentego Fabrowicza u Niewiernego Icka Oszyjowicza, oszacowanego na 12 zł (krótki i na piersiach przedarty); 3) protestacja Uczciwego Kazimierza Tokarczyka przeciw Kazimierzowi Rachoniowi, jego małżonce i córce o napad na syna protestanta, zdarcie okrawka z kapelusza, stłuczenie głowy na kamieniu i wypuszczenie cielęcia w groch; 4) nagłówek sesji z 12 września 1740 r. (poniedziałek przed Podwyższeniem Krzyża Św., ciąg dalszy na pag. 82).",
        "kwoty_i_podatki": "12 zł (taksa zastawionego kontusza makowego)",
        "transkrypcja": (
            "81v\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Paweł Wiątek y z Uczciwą Maciejową Łapczyną córką swoją solennie się protestowali przeciw starey Łapiskiey która swoją niewiastkę a córkę protestanta pobiła iako razy pobite świadczą których iest 4 na ręce prawey dwa y na boku prawym dwa, przy którym biciu był mąż a nie bronił gdyż matka biła musiał dać pokój.\n"
            "Sub Eodem Actu\n"
            "Taxa kontusza makowego alias popielatego w zastawie leżącego u Niewiernego Icka Oszyjowicza Uczciwego Walentego Fabrowicza któren otaksowany zło: 12 gdyż krótki y na piersiach przedarty.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Osobiście stanąwszy Uczciwy Kazimierz Tokarczyk solennie z wielkim żalem protestował przeciw Uczciwemu Kazimierzowi Rachoniowi małżonce y córce iego którzy zapomniawszy bojaźni Bożey y miłości bliźniego małżonka pomienionego Rachonia syna protestantow z pasa z okrawka od kapelusza obdzierając rąbkiem na nim ten okrawik obdarty aż upadł głową na kamień y skronie stłukł w dzień niedzielny item powtore córka w drugą niedzielę przyszła w dom protestantow cielę zaięte z grochu wypuściła z chlewa y syna protestantowego pobiła o co iterum atque iterum protestant protestuje się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Exaltationis Sanctae Crucis pxa Anno Dni 1740"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "168",
        "pagina": "pag. 82",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Jakub Latoszewicz (Uczciwy, obdukowany); Stanisław Kidacz (Sławetny, pozwany); "
            "Bartłomiej Zdyb (Uczciwy, poszkodowany w owsie); bracia Grzymkowie (Sławetni i Uczciwi, pozwani); "
            "Józef Godowski (Sławetny, burmistrz); Franciszek Potokowicz (Sławetny); Wojciech Michot (Uczciwy); Szymon Kołtoniak (Uczciwy); "
            "Krzysztof Grzymek (Uczciwy, manifestant); Łukasz Pełka (podparobczy Krzysztofa Grzymka, pobity); Szymon Marszałek (Sławetny, pozwany)"
        ),
        "kategoria": "Obdukcja / Wizja szkody / Manifestacja",
        "opis_sprawy": "Trzy wpisy z września 1740 r.: 1) obdukcja z 12 września 1740 r. Uczciwego Jakuba Latosiewicza (oko lewe sine i krwią zaszłe), pobitego koło browaru na drodze do domu oraz w izbie przez Sławetnego Stanisława Kidacza; 2) wizja z 19 września 1740 r. (poniedziałek przed św. Mateuszem) szkody w owsie Bartłomieja Zdyba (17 snopów w owsie stojącym, 3 snopy w dziesiątkach) dokonana przez burmistrza Józefa Godowskiego, Franciszka Potokowicza, Wojciecha Michota i Szymona Kołtoniaka — winę przypisano braciom Grzymkom; 3) początek manifestacji Uczciwego Krzysztofa Grzymka z podparobczym Łukaszem Pełką przeciw Szymonowi Marszałkowi (dokończenie na pag. 82v).",
        "kwoty_i_podatki": "17 snopów i 3 snopy owsa (szkoda polowa)",
        "transkrypcja": (
            "82.\n"
            "Obdukcyja Uczciwego Jakuba Latoszewicza który takowe pokazał razy oko lewe sine y krwią zaszłe tenże obduktant powiada że do pijanego mu z izby wybiegał a policzek za każdym razem dawał tym się nie kontentując że w mieście bił ale y na drodze zastąpił koło browaru idącemu do domu obduktantowi y tam go na drodze policzkował y za włosy targał aż obduktant gwałtu musiał wołać aby się ludzie na ratunek iemu zbiegli temu zaś pobiciu y zastępowaniu daie winę Sławetnemu Stanisławowi Kidaczowi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 2da ante Festum Sancti Mathaei Evangelistae pxa Anno Dni 1740\n"
            "Wizya Szkody Uczciwego Bartłomieja Zdybia w owsie w stojącym y położonym oraz ułożonym w dziesiątki który owies uznali Sławetni y Uczciwi Mężowie na tey wizyi będący niżey wyrażeni, w stojącym owsie uznali snopow 17, w dziesiątkach popasionych snopow 3 którey szkodzie dali winę Sław: y Ucz: Grzymkom braci rodzonym, na tey wizyi byli Sław: Jozef Godowski [nadpisane: bur:], Franciszek Potokowicz, Woyciech Michot, Szymon Kołtoniak.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Krzysztof Grzymek z swoim podparobczym Łukaszem Pełką solennie się manifestował przeciw Sław: Szymonowi Marszałkowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego tegoż Łuka-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "169",
        "pagina": "pag. 82v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Krzysztof Grzymek (manifestant); Łukasz Pełka (podparobczy, pobity); Szymon Marszałek (Sławetny, pozwany); "
            "Jan Tysior (Uczciwy, protestant z żoną); Jan Jazdzyk [Jan Jazdzik] (Uczciwy, pozwany / reprotestant z żoną); "
            "Pawłowa Kudrelowa (Uczciwa, obdukowana z córką)"
        ),
        "kategoria": "Manifestacja / Protestacja i Reprotestacja / Obdukcja",
        "opis_sprawy": "Cztery wpisy z września 1740 r.: 1) dokończenie manifestacji Krzysztofa Grzymka i Łukasza Pełki przeciw Szymonowi Marszałkowi (pobicie kijem tarnowym, aż się kij połamał, po głowie i twarzy); 2) protestacja z 22 września 1740 r. (czwartek po św. Mateuszu) Uczciwego Jana Tysiora przeciw Janowi Jazdzykowi o pobicie 3 razy kijem bukowym (przebicie ręki do krwi) oraz uderzenie jego żony kijem w pierś prawą; 3) reprotestacja Jana Jazdzyka z małżonką przeciw Janowi Tysiorowi o pochwycenie jego żony za głowę na drodze publicznej przed kościołem, zrzucenie chustki i podbicie lewego oka; 4) początek obdukcji z 26 września 1740 r. (poniedziałek przed św. Michałem) Uczciwej Pawłowej Kudrelowej i jej córki (dokończenie na pag. 83).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "82v\n"
            "...sza Pełkę kijem tarnowym zbił aż się kij połamał powtornie przywiódłszy za czuprynę do płota y z płotu ułamawszy kij tegoż Łukasza nim bił po głowie po karku po smutney twarzy y w duwielach według powieści tegoż Łukasza że mnie na zabicie bił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sancti Mathaei Evangelistae pxa 1740 Anno\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jan Tysior personaliter stanąwszy solennie się protestował przeciw Janowi Jazdzykowi o razów trzy pobicia z boku krzyżowego kijem bukowym stłuczone u pięści raz z skory zdarty między pięścią raz do krwi przebity y napuchły trzeci na łokciu tegoż protestanta małżonkę pokazała na sini kijem uderzony od Jana Jazdzyka na piersi prawey.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy reprotestował się przeciw Uczciwy Jan Jazdzyko z swoją małżonką przeciw Uczciwemu Janowi Jazdzykowi Tysiorowi iż on reprotestantową małżonkę przed kościołem na drodze publiczney za głowę pochwyciwszy wlokąc z głowy na kark y chustkę po głowie aż brud nad okiem lewym guz sini y krwią zaszły iako iagoda zadał na twarzy drap na paznogieć do krwi przedrapał.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 2da ante Festum Sancti Michaeli Archangeli pxa\n"
            "Obdukcyja Uczciwey Pawłowey Kudrelowey y córki iey naprzód matka przyszła do Urzędu rozczepiona na ręce prawey siniak uderzony kijem na drugą rękę za ty-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "170",
        "pagina": "pag. 83",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Pawłowa Kudrelowa (obdukowana z córką); Wojciech Koza (Uczciwy, pozwany z żoną); "
            "Maryna Sobita (napomniana); Wojciech Troyczak (Uczciwy, wspomniany); "
            "Icek Oszyjowicz (Starozakonny, manifestant); Leybuś Ayzykowicz (Starozakonny, pozwany)"
        ),
        "kategoria": "Obdukcja / Napomnienie obyczajowe / Manifestacja",
        "opis_sprawy": "Trzy wpisy z przełomu września i października 1740 r.: 1) dokończenie obdukcji Pawłowej Kudrelowej i córki (oko lewe podbite, siniak na ręce pod ramieniem — oskarżają Wojciecha Kozę i jego żonę); 2) napomnienie dla Maryny Sobity, aby nie bawiła się przy mieście ani nie dawała podejrzenia z chaty Wojciecha Troyczaka; 3) początek powtórnej manifestacji z 3 października 1740 r. (poniedziałek po niedzieli Różańca Św.) Starozakonnego Icka Oszyjowicza przeciw Leybusiowi Ayzykowiczowi o niewypłacenie obu rat po 350 zł (na św. Jana i św. Michała 1740 r.) z 700 zł dekretu komisarskiego Zamku Zamoyskiego (dokończenie na pag. 83v).",
        "kwoty_i_podatki": "700 zł (2 raty po 350 zł wg dekretu Zamku Zamoyskiego)",
        "transkrypcja": (
            "83.\n"
            "...sknię opowiadając że mnie przewalił razy ze trzy przez smutną twarz córka pokazała takowe razy oko lewe podbite na ręce pod ramieniem siniak duży y krwią zaszły na udach siniaków dwa wielkich y po smutney twarzy zbito któremu pobiciu daie winę Uczciwemu Wojciechowi Kozie y małżonce iego.\n"
            "Sub Eodem Actu\n"
            "Ponieważ była napomniana imieniem nazwana Maryna Sobita ażeby przy mieście nie bawiła się ani dla podejrzenia iako ludzie szemrają o niey z chaty ze kobiety Uczciwy Woyciech Troyczak.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Cras. Feria 2da post Dominicam Sacratissimi Rosarij Gloriosissimae Mariae Virginis pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Icek Oszyjowicz solennie się manifestował powtornie przeciw Starozakonnemu Leybusiowi Ayzykowiczowi iż on według dekretu naznaczonego kommissarskiego Zamku Zamoyskiego złotych 700 na dwie racie rozłożonych nie oddał pierwszey raty złotych 350 na Święto Św. Jana Chrzciciela, drugą ratę zło 350 na Święto Św. Michała w roku ninieyszym 1740 których rat pomieniony Leybuś Ayzykowicz nie oddał a przy każdey racie był obesłany przez Urzędowego Męża przysięgłego ażeby summę naznaczoną oddawał a za każdym razem pomieniony Leybuś Ayzykowicz odpowiadał ob-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "171",
        "pagina": "pag. 83v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Icek Oszyjowicz (manifestant); Leybuś Ayzykowicz (pozwany); "
            "Jan Morel (Sławetny, protestant z synem); Wojciech Michot (Uczciwy, pozwany); Krzysztof Grzymek (Uczciwy, pozwany); "
            "Franciszek Potokowicz (Sławetny, obdukowany)"
        ),
        "kategoria": "Manifestacja / Protestacja / Obdukcja",
        "opis_sprawy": "Trzy wpisy z października 1740 r.: 1) dokończenie manifestacji Icka Oszyjowicza przeciw Leybusiowi Ayzykowiczowi; 2) protestacja z 5 października 1740 r. (środa po św. Franciszku) Sławetnego Jana Morela wraz z synem przeciw Uczciwym Wojciechowi Michotowi i Krzysztofowi Grzymkowi — Michot zarzucał żonie protestanta, że dzieci z nieboszczykiem mężem spłodzone głodem pomorzyła, a Grzymek rzucił syna Morela o ziemię i pobił, Michot zaś dał mu policzek; 3) początek obdukcji Sławetnego Franciszka Potokowicza (zdarty nos ze skóry, dokończenie na pag. 84).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "83v\n"
            "...esłańcowi od Icka Oszyjowicza że nie mam pieniędzy to słowa mówiąc że wolno według dekretu czynić o co iterum atque iterum manifestant manifestuje się że żadney raty nie odebrał.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnic. Feria 4ta post Festum Sancti Francisci Confessoris pxa Anno Dni 1740\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Morel oraz y z synem swoim solennie się z wielkim żalem protestowali przeciw Uczciwym Wojciechowi Michotowi y Krzysztofowi Grzymkowi iż oni zapomniawszy bojaźni Bożey y miłości bliźniego naprzód że publice słowa mówił Woyciech Michot na małżonkę protestantową że dzieci swe z nieboszczykiem mężem spłodzone głodem pomorzyła y na protestanta mówił że iest nieuczciwy. Synowi zaś protestantowemu Krzysztof Grzymek wziąwszy za czuprynę o ziemię uderzył y kolanem ku ziemi uderzył razy trzy z któremi razami syn protestantow wyszedł na dwór za nim wybiegłszy Woyciech Michot y dał mu na dworze policzek mówiąc do niego żeś mnie y ty w izbie bił z czego się syn protestantow wymawiał że się na mnie nie pokaże abym was aby palcem tknął na które słowa mówienia y pobicie protestant z synem swym mają świadectwo.\n"
            "Sub Eodem Actu\n"
            "Obdukcyja Sławetnego Franciszka Potokowicza który pokazał raz na nosie wszystek chrząstka z skóry..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "172",
        "pagina": "pag. 84",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny, obdukowany / pozwany z żoną i synem); Wojciech Michot (Uczciwy, pozwany / manifestant); "
            "Tomasz Młynarczyk (Uczciwy, wspomniany); Wojciech Potokowicz (Uczciwy, wspomniany); "
            "Pawłowa Kudrelowa (Uczciwa, aktorka); Wojciech Koza (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Obdukcja / Manifestacja / Dekret o gąski",
        "opis_sprawy": "Trzy wpisy z października 1740 r.: 1) dokończenie obdukcji Franciszka Potokowicza (3 drapy na głowie, włosy wyrwane — oskarża Wojciecha Michota); 2) manifestacja z 6 października 1740 r. (czwartek po św. Franciszku) Wojciecha Michota przeciw Franciszkowi Potokowiczowi, jego małżonce i synowi o pobicie pięściami do krwi z nosa i rozdarcie sukmany (zaczęło się od pobicia Tomasza Młynarczyka i podarcia kożucha przez Wojciecha Potokowicza); 3) początek dekretu z 7 października 1740 r. (piątek po św. Franciszku) w sprawie Pawłowej Kudrelowej przeciw Wojciechowi Kozie i jego żonie o gąski (dokończenie na pag. 84v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "84.\n"
            "...obdarty zbitą pięścią na głowie drapow trzy włosy wyrwane któremu pobiciu y pokrwawieniu daie winę Uczciwemu Woyciechowi Michotowi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 5ta post Festum Sancti Francisci Confessoris pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Woyciech Michot solennie się manifestował przeciw Sławetnemu Franciszkowi Potokowiczowi małżonce iego y synowi iego którzy manifestanta bez dania zbili razami pięściami skrwawili za czuprynę zwłóczyli z którego manifestanta krew ciekła z nosa według powieści manifestanta że krwi wyszło iako z jakiego bydlęcia sukmanę porozdzierali w tym się ekskuzuje manifestant żem żadney okazyi nie dał do bitwy y zwadki żem iest niewinnie zbity y zkrwawiony na co manifestant ma świadectwo zkąd się okazyą wszczęła w tey okazyi Uczciwego Tomasza Młynarczyka zkrwawiono y zwłóczono za czuprynę y kożuch na nim podarto którego bicia był pryncypałem Uczciwy Woyciech Potokowicz.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 6ta post Festum Sancti Francisci Confessoris pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwą Pawłową Kudrelową Aktorką sprawy a Pozwanym Uczciwym Wojciechem Kozą y małżonką iego ato ratione gąski które gąska Aktorka swoiey szkody a Woyciechowey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "173",
        "pagina": "pag. 84v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Pawłowa Kudrelowa (aktorka); Wojciech Koza (pozwany z żoną); "
            "Szaul Wigdorowicz (Starozakonny, manifestant); Szapsa Lewkowicz (Starozakonny, pozwany)"
        ),
        "kategoria": "Dekret / Manifestacja o kupno winiarni",
        "opis_sprawy": "Dwa wpisy z października 1740 r.: 1) dokończenie dekretu Pawłowa Kudrelowa vs Wojciech Koza — sąd nakazuje stronie pozwanej dać aktorce 2 grzywny za koszta prawne, 1 grzywnę sądowi i dzień siedzieć w więzieniu; 2) początek manifestacji z 10 października 1740 r. (poniedziałek przed św. Jadwigą) Starozakonnego Szauła Wigdorowicza przeciw Starozakonnemu Szapsy Lewkowiczowi o kupno połowy opustoszałej winiarni za 60 zł (odległej od miasta i studni na trakcie lubelskim), do której Szapsa nie dopuścił intromisji urzędowej (dokończenie na pag. 85).",
        "kwoty_i_podatki": "2 grzywny dla P. Kudrelowej, 1 grzywna sądowi; 60 zł za połowę winiarni",
        "transkrypcja": (
            "84v\n"
            "...Koziną weszły do niey tam się zwadziły y bić się poczęły Woyciech zaś Koza zamiast rozwadzania lepiey poprawił iako obducya świadczy Sąd ninieyszy sprawę wyrozumiawszy y one skrutynizowawszy że świadectwa strona pozwana nie pokazała ani aktorowa ale obducya świadczy nakazuie stronie pozwaney aby dała Aktorce grzywien dwie za koszta prawne y ekspens sądowi grzywnę iednę y więzienia dzień siedzieć którego nie wynidzie póki nie uspokoi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 2da ante Festum Sanctae Hedvigis pxa Anno Dni 1740\n"
            "Przed tymże Urzędem Woytowskim y Ławniczemi przysięgłemi Krasnickiemi personaliter stanąwszy Starozakonny Saul Wigdorowicz solennie się z wielkim żalem manifestował przeciw Starozakonnemu Szapsy Lewkowiczowi iż manifestant miawszy swą winiarnię lubo prawda że ta winiarnia była opustoszała na którą odłożywszy było plus vel minus złotych 60 żeby ią był zreparował ale dla odległości od miasta y studni a do tego że żadnego sąsiada bliskiego nie było na gościńcu traktowym że podczas ruiny ze wszystkimi z niey musiał uciekać. Dla tych tedy racyi dał się manifestant namówić Szapsie Lewkowiczowi ażeby od niego manifestant kupił połowę winiarni na którą połowę zgodziwszy się zapłacił y zaraz manifestant iako zwyczay iest chciał na tę połowę winiarni urzędową intromissyą wyprowadzić czego Szapsa nie dopuścił wyprowadzić mówiąc do manifestanta że ia kupił do mogił w mieście y z placem a intromissyi urzędney..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "174",
        "pagina": "pag. 85",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Szaul Wigdorowicz (manifestant); Szapsa Lewkowicz (pozwany); "
            "Cech Krawiecki Żydowski (manifestanci); Motuś Abramowicz (Niewierny, pozwany); "
            "Szłoma Berkowicz (Niewierny, pozwany); Ayzyk Lewkowicz (Niewierny, pozwany)"
        ),
        "kategoria": "Manifestacja o winiarnię / Manifestacja cechu krawieckiego żydowskiego",
        "opis_sprawy": "Dwa wpisy z października 1740 r.: 1) dokończenie manifestacji Szauła Wigdorowicza przeciw Szapsy Lewkowiczowi (o niedopuszczenie do intromisji, brak naprawy winiarni i studni wbrew punktom kompromisowym oraz szkodę arendarzy); 2) początek manifestacji z 14 października 1740 r. (piątek przed św. Jadwigą) Niewiernych Krawców Całego Cechu Krawieckiego i Kunsztmistrza i Bractwa przeciw Motusiowi Abramowiczowi, Szłomowi Berkowiczowi, Ayzykowi Lewkowiczowi i ich pomocnikom o rozburzenie własnego ołtarza/bractwa zatwierdzonego od kilkudziesięciu lat przez rabinów i starszych synagogi kraśnickiej oraz napaść podczas nabożeństwa (dokończenie na pag. 85v).",
        "kwoty_i_podatki": "Szkoda w winiarni i studni",
        "transkrypcja": (
            "85.\n"
            "...nie wyprowadziałem, czego Urząd Oboyny przysięgły Krasnicki przyznać y na Szapsę oto instyguie że się według punktów kommissarskich w elekcyach opisanych zadosyć uczynić nie chciał. Tenże Szapsa według punktów w donacyi y w kompromissie opisanych nie chce na połowę reparacyi iako winiarni tudzież y statkow naymniejszym groszem przykładać ani manifestantowi nic da ażeby reparować przez co mają arendarze teraz w tym szkodę że swój koszt wyłożył tudzież y manifestant że się nie da statkow reparować przez co się szkoda dzieie ze statku etc. Przy tym się odzywa Szapsa że choć się winiarnia zawali ażeby manifestant swe pieniądze odebrał albo mu przepadły o co iterum atque iterum manifestant manifestuje się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Festum Sanctae Hedvigis pxa Anno Dni 1740\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierni Krawcy cały cech krawiecki y kunsztmistrz y inni do bractwa należący solennie się z wielkim żalem manifestowali przeciw Niewiernym Motusiowi Abramowiczowi, Szłomowi Berkowiczowi, Ayzykowi Lewkowiczowi y innym pomocnikom ich którzy manifestantom ołtarz ich kazali rozburzyć na które bractwo manifestanci prawo mają od kilkudziesięciu lat kilku rabinów y starszych rękami podpisane, iakż starsi synagogi krasniccy toż prawo approbowali. Tychże manifestantow wyżey pomieniony Motuś Abramowicz z swemi pomocnikami w bożnicy na nabożeństwie od-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "175",
        "pagina": "pag. 85v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Cech Krawiecki Żydowski (manifestanci); Motuś Abramowicz (pozwany); Marek Abramowicz (krawiec, pobity); "
            "Jan Raganda [Jan Ragandka?] (Uczciwy, aktor); Marcinowa Jasiewiczowa (Uczciwa, wdowa, pozwana); "
            "Krzysztof Czołej [Krzysztof Czoley] (Uczciwy, aktor); Stanisław Woycik (Uczciwy, pozwany)"
        ),
        "kategoria": "Manifestacja cechu krawieckiego żydowskiego / Dekrety gospodarcze",
        "opis_sprawy": "Trzy wpisy z października 1740 r.: 1) dokończenie manifestacji żydowskiego cechu krawieckiego przeciw Motusiowi Abramowiczowi — napaść na krawca Marka Abramowicza (podarty żupan kałamaykowy, poobijany tak, że choruje i nie może chodzić na nabożeństwo); bractwo deklaruje po 100 czerwonych złotych na Skarb Pański, aby ich bractwa nie niszczono; 2) wyrok z 21 października 1740 r. (w dzień św. Urszuli) w sprawie Jana Ragandy przeciw wdowie Marcinowej Jasiewiczowej o 5 prosiąt i zdechłego wieprza (pozwana ma dać aktorowi 5 zł 10 gr po św. Marcinie, szkoda podzielona na dwie części); 3) początek sprawy z 31 października 1740 r. (poniedziałek przed Wszystkimi Świętymi) Krzysztofa Czołeja przeciw Stanisławowi Woycikowi o uderzenie świni w ryj (ciąg dalszy na pag. 86).",
        "kwoty_i_podatki": "100 czerwonych złotych (deklaracja na Skarb Pański); 5 zł 10 gr za zdechłego wieprza",
        "transkrypcja": (
            "85v\n"
            "...prawiających naprzód Marka Abramowicza krawca za włosy wziąwszy na ziemię wywrócili pięściami y nogami stłukli żupan kałamaykowy na nim w kilku mieyscach porozdzierali y kułakami skatowali od których tenże Marek chory leży y na nabożeństwo nie mógł wstać y na swym ciele siniaki pokazało się przy czym odzywali się że straciemy po sto czerwonych na osobę naszą na Skarb Pański a swego dokażemy ażeby bractwo ich nie było lubo im starsi pozwolili y rękami się podpisali na tym prawie a Motuś to powiedział że łamie pozwalam na co mają świadectwo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ipso Festo Sanctae Ursulae pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwym Janem Ragandą a Pozwaną Uczciwą Marcinową Jasiewiczową Wdową ato ratione świni pokradzionych świni pięciorga a szóstego skapionego który w domu Aktora zdechł Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwana dała Aktorowi złotych pięć groszy 10 na dwóch częściach Aktor powinien szkodować ponieważ za wczasu nie pytał się o swój dobytek y nie zagonił te zaś zło: 5 gr 10 ma oddać po Święcie Św. Marcina.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria 2da ante Festum Omnium Sanctorum pxa Ano Dni 1740\n"
            "W sprawie y Akcyj między Uczciwym Krzysztofem Czołejem Aktorem a Pozwanym Uczciwym Stanisławem Woycikiem ato ratione uderzenia Aktorowey świni w ryj od którego uderzenia na ryj przecięty y napuchły y według skargi wniesie-..."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part6 + records_part7

with open("/home/ubuntu/workspace/Gen/main_data_j31_part7.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j31_part7.json: {len(combined)} rekordów (skany 1-{len(combined)}).")
