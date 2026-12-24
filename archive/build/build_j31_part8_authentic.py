#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 8 Jednostki 31 (skany 176-200 z 497, pag. 86-98, lata 1740-1741, wzm. 1744).
Łączy rekordy Partii 1-7 (#1-#175) z nowymi rekordami (#176-#200) do main_data_j31_part8.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part7.json", "r", encoding="utf-8") as f:
    part7 = json.load(f)

records_part8 = [
    {
        "nr_skanu": "176",
        "pagina": "pag. 86",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Krzysztof Czołej [Krzysztof Czoley] (Uczciwy, aktor / pozwany); Stanisław Woycik (Uczciwy, pozwany); "
            "Łukaszowa Woycikowa (Uczciwa, wdowa, aktorka)"
        ),
        "kategoria": "Dekret o szkodę / Dekret pojednawczy",
        "opis_sprawy": "Dwa wpisy z listopada 1740 r.: 1) dokończenie dekretu w sprawie Krzysztofa Czołeja przeciw Stanisławowi Woycikowi o okaliczenie świni — pozwany ma dać aktorowi 3 zł za okaliczenie i koszta (4 zł, jeśli świnia zdechnie), sądowi 1 grzywnę oraz 2 dni więzienia; 2) dekret z 4 listopada 1740 r. (piątek po Wszystkich Świętych) w sprawie wdowy Łukaszowej Woycikowej przeciw Krzysztofowi Czołejowi o wzajemne publikowanie się — sąd nakazuje stronom żyć spokojnie i wyznacza sąsiadów do pogodzenia pod karą 2 niedziel więzienia i 6 grzywien.",
        "kwoty_i_podatki": "3 zł (lub 4 zł w razie padnięcia świni), 1 grzywna sądowi; vadium 6 grzywien",
        "transkrypcja": (
            "86.\n"
            "...ria Aktorowey że ieść ta świnia nie chce Sąd między stronami sprawy wyrozumiawszy nakazuie ponieważ się pokazało że lubo w szkodzie ta świnia skaliczona iest ale tey szkodzie syn ich pozwany z sił racyi że ledwo nie zabił aby się szkoda nie działa a do tego że już wszystek dobytek sąsiedzi wszyscy rozpuścili więc za okaliczenie pozwany ma dać Aktorowi y koszta prawne tudzież y za to co matka zabita złotych trzy y w więzieniu aby dzień siedział sądowi grzywnę 1 z więzienia zaś nie wynidzie póki tak strony także y sądu pozwany nie uspokoi tę zaś świnię aby Aktor iako swoią aby trzymał a inquantum by zdechła to za nią powinien będzie dać pozwany Aktorowi zło: 4 iako iest otaksowana.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum OO Sanctorum pxa Anno Dni 1740\n"
            "W sprawie między Uczciwą Łukaszową Woycikową wdową aktorką a Pozwanym Uczciwym Krzysztofem Czołejem ato ratione publikowania się między sobą co sobie strony obiedwie w oczy wymawiają na co strony żadnego świadectwa nie stawiły Sąd między stronami sprawy zważywszy nakazuie aby strony obiedwie spokojnie żyli a do tego w bliskim sąsiedztwie co się tycze tey drogi mają sobie strony sąsiadów wziąć wiadomych którzy sąsiedzi aby ich w tey drodze pogodzili na potym zaś ieżeliby miała być iaka zwadka albo się publikować która strona będzie motorem do zwadki ta strona ma siedzieć więzienia niedziel dwie siedzieć y grzywien sześć po połowie iako stronie tak y sądowi obrócić mają."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "177",
        "pagina": "pag. 86v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Marek Abramowicz (Niewierny, obywatel kraśnicki, kwitujący); Motko Abramowicz [Motuś Abramowicz] (Niewierny, kwitowany); "
            "Szymon Marszałek (Sławetny, protestant); Błażej Furman (Uczciwy, pozwany)"
        ),
        "kategoria": "Kwitacja i przeprosiny / Protestacja o kradzież zboża",
        "opis_sprawy": "Dwa wpisy z października i grudnia 1740 r.: 1) dobrowolne zeznanie i kwitacja z 26 października 1740 r. (środa przed śś. Szymonem i Judą) Niewiernego Marka Abramowicza obywatela kraśnickiego na rzecz Motka Abramowicza — Marek przyznaje, że będąc podpiłym sam sprowokował kłótnię i zrzeka się wszelkich pretensji z manifestacji i obdukcji pobicia; 2) początek protestacji z 1 grudnia 1740 r. (czwartek po św. Andrzeju) Sławetnego Szymona Marszałka przeciw Uczciwemu Błażejowi Furmanowi o nocne zabieranie zboża w kopach z pola podczas żniw (dokończenie na pag. 87).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "86v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sanctorum Simonis et Judae Apostolorum pxa Anno Dni 1740\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Marek Abramowicz Obywatel Krasnicki dobrowolnie y jawnie zeznał y wyrażliwemi słowy wyznał. Iż ia będąc pobitym od Mortka Abramowicza przeciwko któremu o to pobicie manifestowałem się w Urzędzie Krasnickim y obdukcyą uczyniłem a że zaś słuszną y rzetelną powziąwszy godnych relacyą żem był okazyą do tego mego pobicia i żem przeciw temuż Mortkowi będąc podpiłym słowa nieuczciwe mówił których nie powinienem był mówić. Więc oto przeprosiwszy się y onemu to darowawszy terazniey urzędnie kwituię nie tylko z tego pobicia ale y ze wszystkich pretensyi które kiedykolwiek do moiey osoby należą, y chcę mieć ażeby ta kwitacya miała w każdym sądzie walor a żeby skassowana była nie była ale y owszem approbowana ten zaś manifest y obdukcyą do moiey osoby należącą w każdym sądzie nie ma mieć waloru żadnego gdyżem już pomienionego Marka Abramowicza ze wszystkich moich pretensyi kwitował y nie powinienem się onemu upominać ani turbować co zdziać y dotrzymać deklaruję.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Festum Sancti Andreae Apostoli 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław: Szymon Marszałek solennie się protestował przeciw Uczciwemu Błażejowi Furmanowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego urożył się protestantowi zboża na polu stojące podczas żniw w kopach stojące brać nocnym spo-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "178",
        "pagina": "pag. 87",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Szymon Marszałek (Sławetny, protestant / instygator); Błażej Furman (Uczciwy, pozwany); "
            "Wojciech Wilczyński (Sławetny, świadek); Anna (dziewczyna, była służebna u Furmana, świadek)"
        ),
        "kategoria": "Protestacja / Inkwizycja o kradzież zboża",
        "opis_sprawy": "Dwa wpisy z 1 grudnia 1740 r.: 1) dokończenie protestacji Szymona Marszałka przeciw Błażejowi Furmanowi (kradzież pszenicy, tatarki i owsa — półtorej kopy na połykach); 2) inkwizycja na instancję Sławetnego Szymona Marszałka: 1. świadek Sławetny Wojciech Wilczyński oraz 2. świadek dziewczyna Anna (służąca dawniej u Furmana) zeznają o znoszeniu przez nią i dzieci 20 snopów pszenicy Marszałkowej do kop Furmanowych.",
        "kwoty_i_podatki": "Półtorej kopy zboża; 20 snopów pszenicy",
        "transkrypcja": (
            "87.\n"
            "...sobem z dziećmi swemi y służebną swoią jako to pszenicę tatarkę owies iako ta sama służebna zeznała. A nie tylko w tym roku ale y w przeszłych latach ponosił szkody protestant a nie od kogo innego tylko od tegoż samego iako y w roku przeszłym owsa samego protestantowi zginęło na połykach więcey iako półtory kopy o co iterum atque iterum protestant protestuje się.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sław: Szymona Marszałka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetny Woyciech Wilczyński zeznał iż przedemną dziewczyna imieniem Anna przedtym służąca u Uczciwego Błażeja Furmana która to dziewczyna to powiedziała że mnie y dzieciom swym kazała iść do Marszałkowey pszenice Furmanowa y kazała nam pszenicę znosić Marszałkowey z kop Marszałkowych do swych kop coś my znieśli z kop Marszałkowych pszenice snopow 20 więcey mi nie powiedziała tylko o pszenicy.\n"
            "2dus Testis Anna dziewczyna zeznała iż grabiliśmy tatarkę Furmanową od tey tatarki poszliśmy z dziewczynami iego gdyż mnie dziewczyny kazały z sobą iść y znieśliśmy pszenicę Marszałkowey snopow 20, proso o tym wiem że 2 żynęły alem ia z niemi nie bywała, tatarkę widziałam że brał na połyka było ale nie wiem siłę razy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "179",
        "pagina": "pag. 87v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Piotr Ratajczyk [Piotr Włak?] (Uczciwy); Józef Koza (Uczciwy); Maryna Włakowa (nieboszczka); Piotr Włak (niegdy zmarły mąż Maryny); "
            "Motusiowa Abraamowiczowa (Niewierna, wierzycielka); "
            "Mikołaj Grzymek (Sławetny, taksator); Maciej Kidacz (Uczciwy, taksator); Błażej Furman (Uczciwy, taksator); "
            "Paweł Świetliński (Uczciwy, taksator); Marcin Ćwieka (Uczciwy, taksator); "
            "Jakubowa Młynarka Grzebienna (Uczciwa, protestantka); Kazimierz Rachoń (Uczciwy, pozwany)"
        ),
        "kategoria": "Rachunek pogrzebowy / Taksa chałupy / Protestacja",
        "opis_sprawy": "Cztery wpisy z grudnia 1740 r.: 1) rachunek z 13 grudnia 1740 r. (w dzień św. Łucji) Piotra Ratajczyka i Józefa Kozy z 13 zł wydanych na pogrzeb nieboszczki Maryny Włakowej (żony zmarłego Piotra Właka); 2) zgłoszenie pretensji 15 zł długu u nieboszczki Włakowej przez Niewierną Motusiową Abraamowiczową; 3) taksa opustoszałej chałupy po Piotrowej Włakowej dokonana przez Mikołaja Grzymka, Macieja Kidacza, Błażeja Furmana, Pawła Świetlińskiego i Marcina Ćwiekę (oszacowana na 10 zł z powodu zgnitych ścian, braku okien i drzwi); 4) początek protestacji z 16 grudnia 1740 r. (piątek po św. Łucji) Jakubowej Młynarki Grzebiennej przeciw Kazimierzowi Rachoniowi (dokończenie na pag. 88).",
        "kwoty_i_podatki": "13 zł wydatków pogrzebowych; 15 zł długu; 10 zł (taksa chałupy Włakowej)",
        "transkrypcja": (
            "87v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ipso Festo Sanctae Luciae Virginis pxa Anno Dni 1740\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwi Piotr Ratajczyk y Jozef Koza którzy uczynili rachunek swych pieniędzy wyekspensowanych na pogrzeb nieboszczki Maryny Włakowey niegdy zmarłego Piotra Właka małżonki co tych pieniędzy na wszystek obrządek koło ciała wyszło zło: 13.\n"
            "Sub Eodem Actu\n"
            "U teyże Nieboszczki Włakowey pretenduie sobie Niewierna Motusiowa Abraamowiczowa długu złotych 15 na który dług deklaruie świadectwo postawić iako winna została.\n"
            "Sub Eodem Actu\n"
            "Będąc zaproszeni Sławetny Mikołay Grzymek y Uczciwi Maciey Kidacz, Błażey Furman, Paweł Świetliński, Marcin Ćwieka na oglądanie chałupy dużo opustoszałey po nieboszczce Piotrowey Włakowey którą chałupę uważyli że więcey nie warta tylko złotych 10 gdyż ściany pognity wierzch opadł krokwy połamane komin y piec powalony bez okien y drzwi u izby.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sanctae Luciae pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Jakubowa Młynarka Grzebienna solennie się pro-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "180",
        "pagina": "pag. 88",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Jakubowa Młynarka Grzebienna (Uczciwa, protestantka / aktorka); Kazimierz Rachoń (Uczciwy, pozwany); "
            "Maciej Taraszkiewicz (Uczciwy, świadek)"
        ),
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_sprawy": "Trzy wpisy z 16 grudnia 1740 r.: 1) dokończenie protestacji Jakubowej Młynarki Grzebiennej przeciw Kazimierzowi Rachoniowi (o zadanie złodziejstwa i kurestwa we młynie); 2) inkwizycja na instancję Młynarki Grzebiennej — 1. świadek Uczciwy Maciej Taraszkiewicz zeznaje o kłótni w młynie między młynarką a Rachoniem o śrut i otręby od łuba oraz o wzajemnych wyzwiskach; 3) początek wyroku w sprawie Jakubowej Młynarki Grzebiennej przeciw Kazimierzowi Rachoniowi (dokończenie na pag. 88v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "88.\n"
            "...testowała przeciw Uczciwemu Kazimierzowi Rachoniowi iż on protestantce zadał we młynie złodzieystwo y kurestwo na co protestantka ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwey Młynarki Grzebienney wysłuchana iest Inkwizycyą którey Inkwizycyi:\n"
            "1mus Testis Uczciwy Maciey Taraszkiewicz zeznał iż przyszedłem do młyna potym przyszła młynarka za mną y rzekła młynarka do Rachonia na co mnie szkalujesz kiedy wzywam oczy wyrwać widząc od łuba y na mnie łatać mego śrutu w zapastkę a ona mu odpowiedziała to też tam swoią osypkę brała, a on tak powiedział że ile razy przywiozę do młyna to z łubią otręby bieżący biorą iako ia zawiążę, tym słysząc że na się wołali tyś złodzieiu, tyś samo obrusy świnia y tyś biegała do gościniecowa biegałam to za kocem potym sobie kurestwo zadali oboie on iey na tykach a ona iemu tyś samo kurewnik z żoną y córką twoią a na sam przód iako się poczęli wadzić to mu młynarka plunęła w oczy y trzewik zdjęła z nogi y chciała uderzyć w gębę a on iey nadstawił gęby y mówił wszak mnie masz to bij w tym odchodziłem od nich.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwą Jakubową Młynarką Grzebienną Aktorką a Pozwanym Uczciwym Kazimierzem Rachoniem ato ratione powadzenia się między sobą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "181",
        "pagina": "pag. 88v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Jakubowa Młynarka Grzebienna (aktorka); Kazimierz Rachoń (pozwany); "
            "Kissiel Lewkowicz (aktor); Szymon Winiarz (pozwany)"
        ),
        "kategoria": "Dekret o zniewagę / Dekret gorzelniczy",
        "opis_sprawy": "Dwa wpisy z 16 grudnia 1740 r.: 1) dokończenie wyroku Jakubowa Młynarka Grzebienna vs Kazimierz Rachoń — Rachoń skazany na 2 dni więzienia i 2 grzywny sądowi za wzniecenie zwady, a aktorka ma dać sądowi 1 grzywnę za zdejmowanie otrąb od łuba; strony mają się przeprosić przy sądzie pod vadium 10 grzywien i tygodnia więzienia; 2) wyrok w sprawie Kissiela Lewkowicza przeciw Szymonowi Winiarzowi o spust gorzałki prostej zepsutej z złych drożdży — pozwany ma zapłacić za półgarca dobrej gorzałki, a na drugim półgarcu ma szkodować Kissiel.",
        "kwoty_i_podatki": "2 grzywny i 1 grzywna sądowi; vadium 10 grzywien; półgarca dobrej gorzałki",
        "transkrypcja": (
            "88v\n"
            "...iako się z Inkwizycyi pokazało że obiedwie strony niecnotliwe rzeczy zadawały czego strona stronie dokazać nie może, który poswar między niemi stanął z strony obmiatania koło łuba. Strona Aktorowa wymawia się że tego śrutu nie wzięła, a pozwana strona powiada że odmierzała iego śrut a na to dokumentu nie masz ani dowodu żadnego, także y na publikę. Sąd między stronami sprawy wyrozumiawszy nakazuie ponieważ się pokazało na pozwanego że o śrut posądził Aktorkę że iego śrutu naomiotła a tego śrutu nie wzięła na potymie a do tego że pierwey począł szkalować Aktorkę za który niedowód tak w śrucie wzięciu tak y w szkalowaniu ma pozwany więzienia dwa dni w więzieniu siedzieć y grzywien dwie sądowi dać Aktorka zaś ma dać grzywnę sądowi że się ważyła łowców odymować od łuba. Po wyjściu z więzienia mają się strony przeprosić przy sądzie na potym między stronami zakładają się grzywny które by strona miała co wymawiać albo niecnotliwe słowa wywoływać ta strona ma dać te 10 grzywien połowę stronie połowę sądowi y więzienia za karę tydzień siedzieć.\n"
            "Sub Eodem Actu\n"
            "Będąc przypozwanym Szymon Winiarz o spust gorzałki prostey od Kissiela Lewkowicza że cztery spusty wydał dobre a piąty niedobry, więc Sąd między stronami zważywszy y wyrozumiawszy z mowy pozwanego że dał złych drożdży do tego piątego spustu za czyn o takę szkodę unikając obrazy Pana Boga między stronami nakazuie pozwanemu aby za półgarca dobrej gorzałki Kissielowi zapłacił a na drugim półgarcu gorzałki aby Kissiel szkodował ponieważ złych drożdży dał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "182",
        "pagina": "pag. 89",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (Niewierny Żyd, taksator zastawu); Bartłomiej Łapka (Uczciwy, zastawca); "
            "Berek Markowicz (Starozakonny, aktor); Marcin Latoszewicz (Uczciwy, pozwany); "
            "Saul Wigdorowicz (Starozakonny, aktor); Wojciech Michot (Uczciwy, pozwany); "
            "Jędrzej Boguta (Uczciwy, uwięziony); Jan Boguta (Uczciwy, uwięziony)"
        ),
        "kategoria": "Novus Annus 1741 / Taksa / Dekrety / Poręczenie",
        "opis_sprawy": "Cztery wpisy otwierające rok 1741 (NOVUS ANNUS 1741): 1) taksa białej przechodzonej sukmany zastawionej przez Bartłomieja Łapkę u Niewiernego Leybusia Ayzykowicza (oszacowana na 8 zł); 2) wyrok z 9 stycznia 1741 r. (poniedziałek po 1. niedzieli po Trzech Królach) Starozakonnego Berka Markowicza przeciw Marcinowi Latoszewiczowi o 3 spusty gorzałki i 4 zł — pozwany ma oddać natychmiast 5 zł oraz za półtora spustu 9 zł w dwóch ratach po 4 zł 15 gr (na Świątki i na św. Fabiana); 3) wyrok Starozakonnego Saula Wigdorowicza przeciw Wojciechowi Michotowi o 13 zł 15 gr 2 szelągi — pozwany ma oddać natychmiast przyznane 5 zł 15 gr, a na sporne 8 zł 2 szelągi aktor przysięgnie w piątek; 4) poręczenie za siedzących w więzieniu Jędrzeja i Jana Bogutów w sprawie wołu z Olbięcina — wypuszczeni z powodu wielkiego mrozu w lichych odzieniach (podpisy poręczycieli na pag. 89v).",
        "kwoty_i_podatki": "8 zł (taksa sukmany); 5 zł + 9 zł (2 raty po 4 zł 15 gr); 13 zł 15 gr 2 szel.",
        "transkrypcja": (
            "89.\n"
            "NOVUS ANNUS 1741\n"
            "Taxa Sukmany białey przechodzoney którą przyniosł do taxy Niewierny Leybuś Ayzykowicz złotych ośm otaksowana iest, a zastawna u pomienionego Leybusia od Uczciwego Bartłomieja Łapki.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam 1mam post Epiphaniam proxima 1741\n"
            "W sprawie y Akcyj między Starozakonnym Berkiem Markowiczem Aktorem sprawy a Pozwanym Uczciwym Marcinem Latoszewiczem ato ratione trzech spustow gorzałki y pieniędzy zło: 4 pozwany nie przyznaie tylko pół spusta gorzałki y pieniędzy zło: 4 Sąd między stronami sprawy wyrozumiawszy unikając obrazy Pana Boga z obu stron nakazuie aby pozwany oddał eo instanti Aktorowi zło: 5 y za półtora spusta gorzałki za który według ceny zboża dawnego że tanie było przychodzi zło: 9 które ma pozwany dwiema ratami oddać po zło: 4 y po gr 15 pierwszą ratę na Świątki drugą ratę na Św. Fabian które raty aby punktualnie oddawał bez dalszych prawnych terminow y dekretu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Starozakonnym Saulem Wigdorowiczem Aktorem a Pozwanym Uczciwym Woyciechem Michotem ato ratione złotych 13 gr 15 szel: 2 które sobie Aktor pretenduie u pozwanego, a pozwany nie przyznaie tylko zło: 5 y gr 15 sprzeczka o zło: 8 szel: 2 Sąd między stronami sprawy wyrozumiawszy nakazuie nie mogąc dojść dokumentu słusznego między niemi ażeby Aktor na sprzeczkę których ośm szel: 2 jurament wykonał w Piątek przyszły a pozwany po wykonaniu juramentu oddał zło: 8 szel: 2 te zaś zło: 5 y gr 15 aby Aktorowi pozwany eo instanti oddał.\n"
            "Sub Eodem Actu\n"
            "Będąc osadzonemi w więzieniu ratione wołu z Olbięcina do Kraśnika przyprowadzonego Uczciwi Jędrzej y Jan Bogutowie których widząc niżey wyrażeni mężowie bardzo w lichych odzieniach podczas zimna bardzo wielkiego z tego więzienia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "183",
        "pagina": "pag. 89v",
        "data_rok": "1741 (wzm. 1740)",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (poręczyciel); Michał Sołoniak (poręczyciel); Antoni Szulciński (poręczyciel); "
            "Grzegorz Pilaszkiewicz (Sławetny, aktor)"
        ),
        "kategoria": "Poręczenie / Wpis procesowy niedokończony",
        "opis_sprawy": "Dwa wpisy ze stycznia 1741 r.: 1) dokończenie poręczenia za Jędrzeja i Jana Bogutów podpisane znakami krzyża przez Stanisława Kidacza, Michała Sołoniaka i Antoniego Szulcińskiego; 2) urwany wpis z 19 stycznia 1741 r. (czwartek przed św. Agnieszką) dotyczący sprawy Sławetnego Grzegorza Pilaszkiewicza przeciw Sławetnemu Stanisławowi Kidaczowi na podstawie obdukcji z sierpnia 1740 r.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "89v\n"
            "...wyręczyli deklarując się kiedy tego będzie potrzeba iako ich do sprawy powinni będą stawić na co swemi rękami znaki krzyża świętego położyli:\n"
            "Stanisław Kidacz +\n"
            "Michał Sołoniak +\n"
            "Antoni Szulciński +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum Sanctae Agnetis Virginis pxa Anno Dni 1741\n"
            "Między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem powodowcy sprawy ratione pobicia swego y pokrwawienia według obdukcyi pomienionego uczynioney w Urzędzie Krasnickim Feria 3tia post Festum Assumptionis in Coelum Gloriossimae Mariae Virginis pxa Anno Dni 1740 tudzież pod tymże aktem uczynioney obdukcyi Sławetnego Stanisława Kidacza do..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "184",
        "pagina": "pag. 90",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Jakub Bielecki (Uczciwy, młynarz grzebienny, zeznający); Izrael piekarz (wspomniany); "
            "Szymon Marszałek (Sławetny, deputat Trybunału Zamoyskiego, aresztujący); Lachman Słomowicz (Niewierny Żyd, dłużnik)"
        ),
        "kategoria": "Zeznanie / Areszt długu i inwentarz zastawu",
        "opis_sprawy": "Dwa wpisy ze stycznia 1741 r.: 1) zeznanie z 23 stycznia 1741 r. (poniedziałek przed Nawróceniem św. Pawła) Uczciwego Jakuba Bieleckiego młynarza grzebiennego o rozmowie z piekarzem Izraelem na temat zakupu pszenicy od żołnierzy i sukna na żupan; 2) aresztowanie z 31 stycznia 1741 r. (wtorek przed Oczyszczeniem NMP) przez Sławetnego Szymona Marszałka deputata Trybunału Zamoyskiego pieniędzy na długach Niewiernego Lachmana Słomowicza u przedmieszczan kraśnickich, wraz z opisem rzeczy w zastawionej wielkiej skrzyni modrzewiowej (4 wielkie poduszki puchowe, zielona zasłona harasowa, obrus lniany drelichowy i dwie skrzynie w 14 zł, dokończenie na pag. 90v).",
        "kwoty_i_podatki": "14 zł (zastaw skrzyń)",
        "transkrypcja": (
            "90.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Conversionis Sancti Pauli Apostoli pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jakub Bielecki Młynarz Grzebienny Sub Bona Conscientia zeznał żem przyszedł tydzień będzie w Srodę do Izraela piekarza który mię prosił abym mu pszenicę przedał korzec albo więcey iam mu powiedział że wolę pszenicę mieć niżli pieniądze bo mi się pieniądze rozejdą on mi tak potym powiedział że niech pieniądze będą u mnie albo sobie weźmiesz sukna na żupan to pieniądze dam a wy znowu dacie za, y potym tenże Izrael rzekł że mnie się trafiła pszenica kupić y miedź go u żołnierzów alem iey nie kupił y zpytałem się go iak może być dawno a on odpowiedział że temu iest niedziel dwie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Purificationis Beatissimae Mariae Virginis pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Szymon Marszałek Deputat Naywyższych Sądow Trybunału Zamoyskiego żądał od pomienionego Urzędu ażeby były pieniądze przyaresztowane które ma na długach Niewiernego Lachmana Słomowicza u Przedmieszczan Krasnickich z tey racyi tenże pomieniony aresztuie te pieniądze iż dał w zastaw skrzynię modrzewiową wielką z zamkiem kołowem y żelaznemi pasami y nowoznicami opasaną y z rzeczami w którey było poduszek 4 wielkich puchowych na sypku muchambapowe czerwone z wierzchu poszewki rąbkowe w koło koronkami szerokiemi, zasłona harasowa zielona w którey było łokci 10, obrus lniany drelichowy, rzeczy z skrzynią były zastawne w zło: 14..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "185",
        "pagina": "pag. 90v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Szymon Marszałek (deputat N.S.T.Z.); Lachman Słomowicz (dłużnik); "
            "Ezra Libermanowicz (Niewierny, sprzedający); Sara Moskowiczowa (żona Ezry, sprzedająca); "
            "Nawtol Leyzorowicz (Niewierny, nabywca); Esterka Marewiczówna (żona Nawtola, nabywczyni); "
            "Leyzor Dawidowicz (sąsiad); Izrael Eliaszowicz (sąsiad); "
            "Benedykt Strzałkowski (burmistrz); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowias [?] (sługa miejski); "
            "Leybuś Ayzykowicz (Niewierny, manifestant); Jakub Troyczak (Uczciwy, pozwany)"
        ),
        "kategoria": "Inwentarz / Intromisja domu w Rynku / Manifestacja",
        "opis_sprawy": "Trzy wpisy ze stycznia/lutego 1741 r.: 1) dokończenie inwentarza rzeczy w skrzyni Lachmana Słomowicza (łączna wartość 60 zł); 2) intromisja z 31 stycznia 1741 r. do domu w Rynku Kraśnickim na półplacu między domami Leyzora Dawidowicza i Izraela Eliaszowicza, sprzedanego przez Niewiernych Ezrę Libermanowicza i Sarę Moskowiczową małżonków na rzecz Nawtola Leyzorowicza i Esterki Marewiczówny za 50 czerwonych złotych (wwiązanie przez burmistrza Benedykta Strzałkowskiego, ławników Jana Morela i Mikołaja Grzymka, deputata Szymona Marszałka, pisarza Andrzeja Sadowskiego i sługę miejskiego Andrzeja Surowiasa); 3) manifestacja z 1 lutego 1741 r. Leybusia Ayzykowicza przeciw Jakubowi Troyczakowi o zadanie złodziejstwa półkorca jęczmienia.",
        "kwoty_i_podatki": "60 zł (wartość rzeczy w skrzyni); 50 czerwonych złotych za dom w Rynku",
        "transkrypcja": (
            "90v\n"
            "...trunkiem nabranych, ale rzeczy wazy były z skrzynią zło: 60.\n"
            "Sub Eodem Actu\n"
            "Intromissya do Domu w Rynku Krasnickim stojącego na półplacu między Domami na ten czas pierwszemi z iedney Niewiernego Leyzora Dawidowicza z drugiey strony Niewiernego Izraela Eliaszowicza które domostwo przedali Niewierni Ezra Libermanowicz y Sara Moskowiczowa Małżonkowie przedali dali darowali y wiecznemi czasy rezygnowali Niewiernemu Nawtołowi Leyzorowiczowi y Esterce Marewiczownie Małżonkom y ich sukcesorom za summę złotych czerwonych pięćdziesiąt krom kosztów. Na którey Intromissyi byli Sławetni Mężowie Benedykt Strzałkowski B. Kras:, Jan Morel, Mikołay Grzymek Ławnicy, Szymon Marszałek Deputat Naywyższych Sądow Tryb: Zamoy:, Andrzey Sadowski Pisarz którzy według prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Surowiasa sługę miej: pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Purificationis Beatissimae Mariae Virginis pxa 1741 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Leybuś Ayzykowicz solennie się manifestował przeciw Uczciwemu Jakubowi Troyczakowi iż on manifestantowi zadał złodzieystwo publice przy Sądzie że mu półkorca jęczmienia kradzionym sposobem z wozu wziął na co manifestant ma świadectwo iako tego półkorca jęczmienia nie brał sam ale go kazał publice z wozu wziąć komu innemu mając pretensyą do Jakuba Troyczaka."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "186",
        "pagina": "pag. 91",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (Niewierny, aktor); Jakub Troyczak (Uczciwy, pozwany); "
            "Wojciech Koza (Uczciwy, pozwany)"
        ),
        "kategoria": "Dylacja i kara za pijaństwo w sądzie / Dekrety o dług i zniewagę",
        "opis_sprawy": "Cztery wpisy z lutego 1741 r.: 1) sprawa Leybusia Ayzykowicza przeciw Jakubowi Troyczakowi o kartę na 10 zł — dylacja do piątku, a ponieważ pozwany przyszedł pijany do sądu i nie mógł dać żadnej informacji, sąd nakazał osadzić go w więzieniu; 2) wyrok Leybuś Ayzykowicz vs Wojciech Koza o przyznane 15 zł — spłata w 3 ratach (na Niedzielę 7 zł, na Świątki 4 zł, na św. Gerwazy 4 zł); 3) wyrok z 3 lutego 1741 r. (piątek po Oczyszczeniu NMP) Leybuś Ayzykowicz vs Jakub Troyczak o 10 zł z karty i półkorzec żyta — nakaz oddania 6 zł natychmiast i 6 zł po kwietniowym jarmarku (łącznie 12 zł); 4) początek wyroku o zadanie złodziejstwa półkorca jęczmienia (dokończenie na pag. 91v).",
        "kwoty_i_podatki": "15 zł w 3 ratach (7 zł + 4 zł + 4 zł); 12 zł (6 zł natychmiast + 6 zł po jarmarku kwietniowym)",
        "transkrypcja": (
            "91.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Jakubem Troyczakiem ato ratione karty daney Aktorowi na złotych 10 na którą kartę pozwany powiada że dał żyta półkorca y pieniędzy zło: 2 czego Aktor neguie żem na tę kartę nic nie brał. Więc w tey sprawie daie się dylacya do Piątku blisko przyszłego aby bez pozwu strona pozwana stawała pod temi terminami, pozwany zaś za tę winę który wykroczył że po pijanu do Sądu stanął przez które pijaństwo Sądowi żadney informacyi nie mógł dać w tey sprawie do którey był przypozwany, więc ma iść na więzienie.\n"
            "Sub Eodem Actu\n"
            "W sprawie tegoż pomienionego Leybusia Aktora ratione przyznanego długu zło: 15 u Woyciecha Kozy Sąd nakazuie Woyciechowi Kozie aby Aktorowi oddał na niedzielę blisko przyszłą zło: 7, na Świątki zło: 4, na Święty Gerwazy zło: 4 które raty ma oddawać pod wolnym zagrabieniem inquantum by nie oddał według czasu naznaczonego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Purificationis Beatissimae Mariae Virginis pxa Anno Domini 1741\n"
            "W sprawie y Akcyj między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Jakubem Troyczakiem ato ratione złotych 10 na które karta świadczy Aktorowi daney, na tę zaś zło: 10 złotych dwa daty pozwanego y kuty że karczemował sobie Aktor po Chobrzysku, item pozwany powiada żem dał półkorca żyta za które sobie pretenduie zło 5 czego Aktor neguie powiadając żem nie brał Sąd między stronami sprawy wyrozumiawszy unikając obrazy Pana Boga z obu stron ponieważ Aktor przez tak długi czas nie upominał pozwanemu aby była prowizya nie rosła y bliższey pamięci do przyznania ieden drugiemu więc Sąd nakazuie pozwanemu aby dał Aktorowi eo instanti złotych sześć drugie zaś złotych sześć ma oddać nazajutrz po kwietnim jarmarku w tymże roku [nadpisane: zł 12].\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między wyżey pomienionym Aktorem y Pozwanym ato ratione zadania złodzieystwa o półkorca jęczmienia z prędkości a nie porachował się pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "187",
        "pagina": "pag. 91v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (aktor); Jakub Troyczak (pozwany); "
            "Antoni Latosiewicz (Uczciwy, protestant / aktor); Stanisław Kidacz (Sławetny, pozwany); "
            "Adamowa Wilczyńska (Sławetna, wdowa, instygatorka); Maryna (córka Andrzeja Boguty, zeznająca); Andrzej Boguta (ojciec Maryny)"
        ),
        "kategoria": "Dekret / Protestacja / Śledztwo o zarżnięcie krowy",
        "opis_sprawy": "Cztery wpisy z lutego 1741 r.: 1) dokończenie dekretu Leybuś Ayzykowicz vs Jakub Troyczak — pozwany ma przeprosić aktora przy urzędzie i zwrócić koszta prawne; 2) protestacja z 3 lutego 1741 r. Antoniego Latosiewicza przeciw Stanisławowi Kidaczowi o niewydanie siana i wyki z góry za 6 zł; 3) zeznanie na instancję wdowy Adamowej Wilczyńskiej — Maryna córka Andrzeja Boguty (postraszona rózgami) przyznała, że krowę Wilczyńskiej zarżnęli w komorze u ojca, skórę wynieśli do miasta, a mięso roznosili po chałupach; 4) dekret z 4 lutego 1741 r. (sobota po Oczyszczeniu NMP) Antoni Latosiewicz vs Stanisław Kidacz o siano i wykę — aktor ma pojechać saniami na górę po siano i wykę, a pozwany nie ma mu bronić.",
        "kwoty_i_podatki": "6 zł za siano i wykę",
        "transkrypcja": (
            "91v\n"
            "...oto z Aktorem że mu został winien za trunek od wesela córki swey, więc za to zadanie przy Urzędzie nakazuie aby przy Sądzie przeprosił pozwany Aktora y koszta prawne aby mu wrócił które ma Aktor około tego zadania.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Antoni Latosiewicz solennie się protestował przeciw Sław: Stanisławowi Kidaczowi iż on wziąwszy od protestanta y z nim się zgodziwszy przy sław: mężach wiary godnych za siano y wykę którą ma na gorze swey za złotych sześć którą miał trawę y siano wydać teraz ani trawy ani pieniędzy oddać nie chce przez co ma protestant szkodę wielką gdyby się był u kogo innego kupił o co iterum atque iterum protestant protestuie się.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetney Adamowey Wilczyńskiey Wdowy wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor takowy:\n"
            "Maryna córka Andrzeja Boguty nie chcąc dobrowolnie powiedzieć kto by zarżnął krowę pomienioney Wilczyńskiey wdowy która będąc postraszona rózgami przyznała po dwa razy że tę krowę w komorze u oyca zarżnęli y skórę do miasta wynieśli iako y mięso po innych chałupach roznosili.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi post Festum Purificationis Beatissimae Mariae Virginis pxa 1741 Anno\n"
            "W sprawie y Akcyj między Uczciwym Antonim Latosiewiczem Aktorem a Pozwanym Sław: Stanisławem Kidaczem ato ratione zło 6 które Aktor na pilną potrzebę dał pozwanemu na siano y wykę które miał siano y wykę dać Aktorowi wszystko co ma na górze według umowy aż zaś pozwanemu mało się widzi zło: 6 za to siano y wykę lubo by Sąd tego nie przychodził był więc Sąd nakazuie aby Aktor po to siano y wykę zaiechał saniami a pozwany aby mu nie bronił nałożyć które nałożywszy mają sobie ludzi wziąć aby uważyli co będzie warto, ratione zaś długu jarzemskiego ma wolne prawo pozwany z Aktorem da Bóg doczekać po skończonym jubileuszu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "188",
        "pagina": "pag. 92",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Michał Sołoniak (Uczciwy, poręczyciel); Adam Skutka [Adam Boguta?] (Uczciwy, poręczyciel); Andrzej Boguta (wyręczony); "
            "Żydzi Krawcy Kraśniccy (instygatorzy); Kazimierz Zachowicz (Uczciwy, świadek); "
            "Kazimierz Brozdek [Kazimierz Brzozdek?] (pracowity, świadek); "
            "Marek Abramowicz (krawiec, pobity); Motuś Abramowicz (pozwany); syn Szapsy (pozwany); Wulw Berkowicz (pozwany)"
        ),
        "kategoria": "Poręczenie / Inkwizycja żydowskiego cechu krawieckiego",
        "opis_sprawy": "Dwa wpisy z lutego 1741 r.: 1) poręczenie z niedzieli 5 lutego 1741 r. przez Uczciwych Michała Sołoniaka i Adama Skutkę za Andrzeja Bogutę siedzącego przez trzy dni w więzieniu w lichym odzieniu (znaki krzyża); 2) inkwizycja z 10 lutego 1741 r. (piątek po św. Agacie) na instancję Żydów Krawców obywateli kraśnickich: 1. świadek Uczciwy Kazimierz Zachowicz zeznaje o zamieszaniu przed szkołą żydowską i prowadzeniu pobitego Marka Krawca; 2. świadek pracowity Kazimierz Brozdek zeznaje, jak idąc z Rzeczycy do przyścianku szkolnego widział bijących się trzech Żydów z Markiem Krawcem, Motusiem, synem Szapsy i Wulwem Berkowiczem (dokończenie na pag. 92bis).",
        "kwoty_i_podatki": "100 czerwonych złotych (groźba / deklaracja w zeznaniach)",
        "transkrypcja": (
            "92.\n"
            "W Dzień Niedzielny Dnia 5go Lutego wyręczyli Uczciwi Michał Sołoniak y Adam Skutka w więzieniu siedzącego przez trzy dni w lichym odzieniu Andrzeja Bogutę którego deklarowali stawić do sprawy kiedy tego będzie potrzeba na co swemi rękami iako pisać nieumiejętni swemi rękami znaki krzyża świętego położyli:\n"
            "Michał Sołoniak +\n"
            "Adam Skutka +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Sanctae Agathae Virginis pxa Anno Dni 1741\n"
            "Na Instancyą Żydow Krawcow Obywatelow Krasnickich wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Kazimierz Zachowicz Sub Juramento pectorali zeznał że ia wypiwszy kwartę piwa już było z godzinę w noc y szedłem do chałupy swey, y przyszedłszy już ku domowi Maiores sendyku proszę w tym się hałas stał przy szkole iam się wrócił y stanąłem przed chałupą Baranową zastałem już wielką kupę Żydow przed szkołą ale nie widział kto Marka krawca przy mnie bito tylko tom widział że go Żydzi zaprowadzili do tey chałupy y Żydówki krzyczały swoią mową y po polsku gwałt wołając że go zabili, przy którym hałasie był żołnierz y to słowo mówił żeby was Żydzi potrzeba za to dobrze karać na które słowo Żyd rzekł ale nie wiem który że iako biada złożą się za to po kilku czerwonych to za to zapłacą, iusz idąc do chałupy za mną niewiastka idąc mówiła że mu dali chleba tego nie wiem czy będzie żył, na te słowa do niey rzekłem że się oni między sobą pogodzą.\n"
            "2dus Testis pracowity Kazimierz Brozdek zeznał Sub Juramento pectorali iż ia idąc z Rzeczycy Księżey y poszedłem na dziadowisko żydowskie y uszedłszy do przyścianku szkolnego tom widział że bili trzech Żydow Marka krawca Motuś Szapsów syn y Wulw Berkowicz y tom słyszał że żołnierzów trzech było przy tym hałasie y pomiędzy niemi odezwał się że się nie godzi tak bić albo..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "189",
        "pagina": "pag. 92bis",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Maciej Hażek (strażnik miejski, świadek); Motuś Abramowicz (pozwany / instygator); "
            "Maciej Kidacz (Uczciwy, cieśla, świadek); Wawrzyniec Jazdzyk (świadek); Pinkwas (starszy); Ayzyk (starszy); "
            "Maciej Fruga (Uczciwy, świadek); Wulw Krawiec (wspomniany); Wigdor Czapnik (wspomniany); Jadwiga (wspomniana)"
        ),
        "kategoria": "Inkwizycje (szkoła krawców żydowskich)",
        "opis_sprawy": "Trzy wpisy z lutego 1741 r. (pag. 92 powtórzone w księdze jako 92bis): 1) dokończenie inkwizycji Żydów krawców — 3. świadek Maciej Hażek strażnik miejski zeznaje o Motusiu, wyrwaniu siekiery i rozwaleniu szkoły; 2) kolejna inkwizycja na instancję krawców: 1. świadek Maciej Kidacz zeznaje, że umówił się z Żydami krawcami za 2 zł 5 gr na wybudowanie szkoły przy ścianie bożnicy razem z Wawrzyńcem Jazdzykiem, a potem starsi Pinkwas, Ayzyk i inni nakazali budować równo ze ścianą dawną; 2. świadek Wawrzyniec Jazdzyk potwierdził; 3) początek inkwizycji z 13 lutego 1741 r. (poniedziałek po Zapustach) na instancję Starozakonnego Motka Abraamowicza — 1. świadek Maciej Fruga zeznaje o namawianiu go przez Wulwa Krawca i Wigdora Czapnika (dokończenie na pag. 93).",
        "kwoty_i_podatki": "100 czerwonych złotych (z zeznań); 2 zł 5 gr za budowę szkoły krawieckiej",
        "transkrypcja": (
            "92 [bis].\n"
            "...płaciemy.\n"
            "3tius Testis Maciey Hażek Strażnik Mieyski Sub Juramento zeznał żem ia nie był przy tym kiedy się bili alem widział tylko to że do mnie Motuś zawołał kazał y przyszedłszy do niego kazał mi siekierę wziąć y puścić rozwalać szkołę żydowską iam tylko raz czyli dwa zaciął w słupie wkoło zaraz się ścianka wywaliła potym Żydkowie skoczyli y ściankę porozwalali.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą tychże Krawcow wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Maciey Kidacz zeznał żem się zgodził za zło: 2 gr 5 z Żydami krawcami aby im wybudować szkołę w przyścianku bożnicy y sami te krawcy odmierzyli mieysce iak długa y szeroka ma być ta szkoła, potym ia y z Wawrzyńcem Jazdzykiem przybiliśmy do roboty tey odwiązaliśmy drzwi okienka y drzwi jedne y małą co było potrzeba, potym krawcy przyszli y mówili aby dłuższa była ta szkoła tak przedtym co odmierzyli my chcieli poprawki od nich, potym starsi przyszli Pinkwas, Ayzyk y inni y nie dali aby była dłuższa przypuszczona tylko tak kazali budować iak nam odmierzyli krawcy aby była rowno na długości z ścianą dawną y tak według tey miary y ściany dawney wybudowaliśmy a oni nam zapłacili.\n"
            "2dus Testis Wawrzyniec Jazdzyk haec formalia recognovit.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Dominicam Quinquagesimae pxa Anno Dni 1741\n"
            "Na Instancyą Starozakonnego Motka Abraamowicza wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor talis:\n"
            "1mus Testis Uczciwy Maciey Fruga Sub Juramento pectorali zeznał naprzód żem nie iest przenajęty ani z strony Motka ani z strony krawcow ale prawdziwie zeznam że przyszedł do mnie Wulw Krawiec z Wigdorowem Czapnikiem y prosili mnie obiecując nagrodę abym poszedł do kobiety imieniem nazwaney Jadwigi którey abym się wypytał z czyjey namowy ona skarżyła przed starszemi iako by ią chciał Lewko krawiec zgwałcić którey winien był tenże Lewko od chust prawie groszy 18..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "190",
        "pagina": "pag. 93",
        "data_rok": "1741 (wzm. 1740)",
        "osoby_i_podmioty": (
            "Maciej Fruga (świadek); Motko Abraamowicz (instygator); Wulw Krawiec; Wigdor Czapnik; "
            "Józef Banaszek (pracowity, parobek, świadek); Tomasz Maciej Kidacz (Uczciwy, świadek); "
            "żona Kazimierza Drozdka (z Bełżyc, zeznająca); Kazimierz Drozdek (pracowity, z Bełżyc)"
        ),
        "kategoria": "Inkwizycja / Zeznanie o przybyciu z Bełżyc",
        "opis_sprawy": "Trzy wpisy z lutego 1741 r.: 1) dokończenie inkwizycji Motka Abraamowicza — zakończenie zeznań Macieja Frugi (o obietnicy czapki za fałszywe świadectwo), zeznanie 2. świadka Józefa Banaszka parobka (odmówił mimo obietnicy tynfa i choćby 300 tynfów) oraz 3. świadka Tomasza Macieja Kidacza (o budowie szkoły krawców na miejscu dawnych wschodów na izdebkę górną); 2) zeznanie żony pracowitego Kazimierza Drozdka na instancję Motka Abraamowicza, że przyszli z mężem z Bełżyc do Kraśnika na św. Marcina w 1740 r. w sam jarmark; 3) nagłówek sesji z 17 lutego 1741 r. (piątek przed 1. niedzielą Postu, ciąg dalszy na pag. 93v).",
        "kwoty_i_podatki": "1 tynf / 300 tynfów (obietnica w zeznaniach)",
        "transkrypcja": (
            "93.\n"
            "...kiedy damo dał 18 groszy a niech powie jeżeli to nie znamowy Motkowey tam się tey oto nie pytać gdyż się mi nie należało, na żarł też za mną przyszli y pytali się mnie ieżelim z żoną o tym mówił, iam przed niemi niechcąc mówić powiedział daycie mi pokój sami się ich pytaycie. Tenże Wulw z Wigdorowem po trzeci raz przyszli do moiey chałupy mnie nie zdybawszy y prosili mego karczmarza ażeby im świadczył iako ich Motko bił w szkole obiecując mu czapkę za to, lecz on im tak powiedział że ieżeli mi gospodarz pozwoli to poydę. Po czwarty raz przyszedłszy do mnie y prosili mnie abym nie tylko świadczył ale przysiągł za to że ią bił, iam się tego spytał że w szkole był w szkole y widziałeś kiedy bili krawców to możesz iść a on odpowiedział żem nie był, gdyż iam w Urzędzie zeznał pod przysięgą każde słowo a ty byś chciał dla czapki duszę zabić, iako mu to rozmówiwszy on mi odpowiedział dayże pokój nie poydę.\n"
            "2dus Testis pracowity Jozef Banaszek Parobek Sub Juramento pectorali zeznał że mnie namawiali Wulw Krawiec y Wigdor Czapnik abym poszedł świadczyć iako ich w szkole bito obiecywali mi dać tynfa iam im odpowiedział choć byście mi dali y 300 tynfów to nie poydę bo nic widziałem nic więcey nie wiadomy.\n"
            "3tius Testis Uczciwy Tomasz Maciey Kidacz zeznał że nie tylko mnie wiadomo ale prawie całemu pospulstwu że na tym mieyscu kędy teraz mają Żydzi krawcy swoię szkołę to nic nie było tylko goła sień z którey sieni były wschody na izdebkę górną, na którym teraz mieyscu zbudowano szkołę krawiecką y okna małe wyrąbano w starey ścianie.\n"
            "Na Instancyą tegoż Motka Abraamowicza będąc przywołana żona pracowitego Kazimierza Drozdka która będąc przywołana pytano ią iak dawno przyszli z mężem swym do Bełżyc do Kraśnika taż zeznała żeśmy przyszli na Świętego Marcina w roku przeszłym 1740 w sam jarmark, ani odemnie z Bełżyc nigdy mój mąż nie odchodził.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Quadragesimae pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "191",
        "pagina": "pag. 93v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Andrzej Boguta (Uczciwy, sprzedający z dziećmi); Zofia Bogucina (2. żona Andrzeja, sprzedająca); "
            "Grzegorz Pryciński (JMć Pan, nabywca); Petronella Prycińska [Petronella Szandrówna] (żona Grzegorza, nabywczyni); "
            "Ćwikliński (sąsiad); Kamieński (sąsiad); "
            "Icek Abraamowicz (Starozakonny, obywatel kraśnicki, manifestant); Krawcy Żydowscy (pozwani); "
            "Benedykt Strzałkowski (burmistrz); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); "
            "Dawid Leyzorowicz (Niewierny, obywatel kraśnicki, protestant); Herszek Saulowicz (Niewierny, obywatel kraśnicki, protestant)"
        ),
        "kategoria": "Intromisja nieruchomości / Manifestacja i Protestacja (przysięga w bożnicy)",
        "opis_sprawy": "Trzy wpisy z lutego 1741 r.: 1) intromisja z 21 lutego 1741 r. (wtorek przed św. Maciejem) domu, sadu i ogrodu (między miedzami Ćwiklińskiego i Kamieńskiego) z oborą, chlewami i komorami, sprzedanych przez Andrzeja Bogutę z 2. żoną Zofią na rzecz JMci Pana Grzegorza Prycińskiego i Petronelli z domu Szandrówna za 215 zł; 2) manifestacja z 27 lutego 1741 r. (poniedziałek po niedzieli Reminiscere) Starozakonnego Icka Abraamowicza przeciw Krawcom Żydowskim o niedopuszczenie do przysięgi mimo deputacji burmistrza Benedykta Strzałkowskiego, ławnika Mikołaja Grzymka i pisarza Andrzeja Sadowskiego do szkoły żydowskiej; 3) początek protestacji Niewiernych Dawida Leyzorowicza i Herszka Saulowicza przeciw Żydom kraśnickim (dokończenie na pag. 94).",
        "kwoty_i_podatki": "215 zł za dom, sad i ogród",
        "transkrypcja": (
            "93v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sancti Mathiae Apostoli pxa Anno Dni 1741\n"
            "Intromissya do Domu Sadu y Ogroda między miedzami z iedney Ćwiklińskiego z drugiey strony Kamieńskiego ogrodu leżący, który to domek z sadem y za sadem ogrodem ze wszystkiemi należytościami do tego należącemi ogroda sadu y domku należącemi także y pobudynkami chlewami y komorami przy tey chałupie Uczciwy Andrzey Boguta y Zofia secundi voti Małżonka iego y imieniem dzieci swoich z nieboszczką małżonką swoją spłodzonych przedał JMć Panu Grzegorzowi Prycińskiemu y Petronelli de gente Szandrowna Małżonce iego y ich sukcesorom za summę złotych dwieście piętnaście dali darowali y wiecznemi czasy rezygnowali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Reminiscere pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Icek Abraamowicz Obywatel Krasnicki solennie się manifestował przeciw Krawcom Żydowskim Obywatelom Krasnickim iż manifestant stawił świadków do Urzędu żydowskich do słuchania których byli deputowani do szkoły juramentu onychże słuchać Sławetni Mężowie Benedykt Strzałkowski Bur: Kras:, Mikołay Grzymek Ławnik y Andrzey Sadowski Pisarz przy których mężach ciż krawcy powiedzieli że my tych świadków wyżey pomienionych nie przypuszczamy do juramentu w ten sposób iak w sprawach z żydami zwykliśmy przysięgać y w zamęcie z tegoż samego hałasu nie dali słuchać których świadków manifestant deklaruie stawić do Sądow Kommissarskich Zamku Zamoyskiego do słuchania juramentu y inkwizycyi.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierni Dawid Leyzorowicz y Herszek Saulowicz Obywatele Krasniccy solennie z wielkim żalem protestowali przeciw Niewiernym Krasnickim Żydom iż oni protestantów do juramentu przypuścić nie chcieli nie wiedząc tey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "192",
        "pagina": "pag. 94",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Dawid Leyzorowicz (protestant); Herszek Saulowicz (protestant); "
            "Józef Latosiewicz (Sławetny, protestant); Marcin Latosiewicz (Uczciwy, pozwany); "
            "Wulw Jaskowicz (Niewierny, krawiec, manifestant); Marek Abraamowicz (krawiec, manifestant); "
            "Wigdor Leybowicz (krawiec, manifestant); Leybuś Szymonowicz (krawiec, manifestant); "
            "Motuś Abraamowicz (pozwany / remanifestant); Wulw Berkowicz (pozwany / remanifestant); Ayzyk Szapsowicz (pozwany / remanifestant); "
            "Szloma Eliaszowicz; Eliasz Cyrulik; Leyba Herszkowicz; Auszer Abraamowicz; Szmul Eliaszowicz; "
            "Gierszon Bakalarz; Icek Berkowicz; Leyba Wulwowicz; Juda Szmuklerz; Herszek Złotnik; Judka Berkowicz"
        ),
        "kategoria": "Protestacje / Manifestacja i Remanifestacja (lista 11 świadków żydowskich)",
        "opis_sprawy": "Cztery wpisy z przełomu lutego i marca 1741 r.: 1) dokończenie protestacji Dawida Leyzorowicza i Herszka Saulowicza; 2) protestacja Sławetnego Józefa Latosiewicza przeciw Marcinowi Latosiewiczowi o najście domu i groźby śmierci ('albo twoia śmierć albo moia będzie'); 3) manifestacja z 2 marca 1741 r. (czwartek przed św. Kazimierzem) Żydów krawców (Wulwa Jaskowicza, Marka Abraamowicza, Wigdora Leybowicza i Leybusia Szymonowicza) przeciw Motusiowi Abraamowiczowi, Wulwowi Berkowiczowi i Ayzykowi Szapsowiczowi o niedopuszczenie do przysięgi w bożnicy 11 wezwanych świadków (wymienieni z imienia, nazwiska i zawodu: m.in. Eliasz Cyrulik, Gierszon Bakalarz, Juda Szmuklerz, Herszek Złotnik); 4) początek remanifestacji Motusia Abraamowicza i towarzyszy (dokończenie na pag. 94v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "94.\n"
            "...żydom obywatelom krasnickim że lubo w niewielkiey fortunie zostaię ale z łaski Pana Boga takie takie swoie kondycye szanuję y podciwie się sprawuię.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd osobiście stanąwszy Sław: Jozef Latosiewicz solennie się protestował przeciw Uczciwemu Marcinowi Latosiewiczowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego nadszedł dom protestantów y w domu iego przepublikował mówiąc żeś się na ludzie zbuntował y siedzisz nie w swoim ale w moim albo twoia śmierć albo moia będzie.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sancti Casimiri pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierni Żydzi Krawcy Wulw Jaskowicz, Marek Abraamowicz, Wigdor Leybowicz, Leybuś Szymonowicz solennie się manifestowali przeciw Niewiernym Motusiowi Abraamowiczowi, Wulwowi Berkowiczowi, Ayzykowi Szapsowiczowi iż manifestanci zebrawszy swoich świadków którym pozew wydali do juramentu w bożnicy krasnickiey to iest Szlomie Eliaszowiczowi, Eliaszowi Cyrulikowi, Leybie Herszkowiczowi, Auszerowi Abraamowiczowi, Szmulowi Eliaszowiczowi, Gierszonowi Bakalarzowi, Ickowi Berkowiczowi, Leybie Wulwowiczowi, Judzie Szmuklerzowi, Herszkowi Złotnikowi, Judce Berkowiczowi, tych wszystkich wyżey wyrażonych wyżey wyrażonego dnia przypuścić do juramentu nie chcieli pomienieni Motuś Abraamowicz z swoiemi do tey sprawy należącemi dając takową odpowiedź ci pomienieni że krawcy kiedy my się przez dwa dni z swemi świadkami zawodzili a słuchać ich juramentu nie chcieli zaczym y na swe świadectwo y ich świadectwo niechay do Sądow Kommissarskich idą.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierni Motuś Abraamowicz, Wulw Berkowicz y Ayzyk Szapsowicz solennie się remanifestowali przeciw Niewiernym Żydom Krawcom którzy stawili swoich świadków także y manifestanci swych y już zgodziwszy się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "193",
        "pagina": "pag. 94v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Motuś Abraamowicz (remanifestant); Wulw Berkowicz (remanifestant); Ayzyk Szapsowicz (remanifestant); Sendyk (w bożnicy); "
            "Nawtol Leyzorowicz (Niewierny, obywatel kraśnicki, kontraktujący); Oszyja Moskowicz (wspomniany); "
            "Jakub Latosiewicz (Uczciwy, nabywca); Stanisław Myślisz (Uczciwy, poprzedni właściciel); "
            "Franciszek Dzierżanowski (W. JMć Pan, komisarz Ordynacji Zamoyskiego); Maciej Kamiński (JMć Pan, administrator klucza kraśnickiego)"
        ),
        "kategoria": "Remanifestacja (bożnica) / Kontrakt nieruchomości",
        "opis_sprawy": "Dwa wpisy z marca 1741 r.: 1) dokończenie remanifestacji Motusia Abraamowicza i towarzyszy przeciw Żydom krawcom (szczegółowy opis próby przysięgi w bożnicy przed Sendykiem z rotą po polsku i po żydowsku); 2) kontrakt z 6 marca 1741 r. (poniedziałek po niedzieli Oculi) między Niewiernym Nawtolem Leyzorowiczem a Uczciwym Jakubem Latosiewiczem w sprawie chałupy z ogrodem po Stanisławie Myśliszu (dług 190 zł, na który urząd za komisarza Franciszka Dzierżanowskiego i administratora Macieja Kamińskiego oddał chałupę Nawtolowi i Oszyi Moskowiczowi) — Latosiewicz przejmuje nieruchomość za 135 zł, oddając 66 zł 15 gr teraz i drugie 66 zł 15 gr po Wielkanocy (dokończenie na pag. 95).",
        "kwoty_i_podatki": "190 zł długu S. Myślisza; 135 zł ceny kontraktu (2 raty po 66 zł 15 gr)",
        "transkrypcja": (
            "94v\n"
            "...z sobą w domu wóytowskim iako mieli obiedwie strony w ninieyszym stawać y do juramentu przypuścić świadków przy których byli deputowani 2 mężów urzędnych, przyszedłszy do bożnicy świadkowie y strony obiedwie sendykowi oddały strony obiedwie swe od IchM Panow Patronow interrogatoria które na głos świadkom przeczytał, przeczytawszy sendyk poszedł do ołtarza y wziął dziesięcioro przykazań na ręce y mówił polskim językiem przysięgać będę w egoż przysięgam Panu Bogu żywemu który świat stworzył y wszystkie rzeczy w którego wierzę y to przykazanie iako za sprawiedliwie com tylko albo widział y słyszał w ten czas kiedy się hałas stanął z krawcami zeznamy przed urzędem y nic nie umieyąc ani przydać ani zataić to wymówiwszy poszli świadkowie y sendyk z niemi na ganek w bożnicy stojący tam rozwinął to przykazanie, manifestanci tego pretendowali ażeby świadkowie z obydwu stron przysięgali polskim językiem a krawcy nie chcieli tylko po żydowsku przysięgali w tym krawcy z bożnicy wyszli y świadków z niemi. O co się iterum atque iterum manifestanci manifestują że trzy razy z świadkami do bożnicy stawali a zawsze przez krawcow przypuszczeni nie byli.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Dominicam Oculi pxa Anno Dni 1741\n"
            "Między Niewiernym Nawtolem Leyzorowiczem Obywatelem Krasnickim z iedney a między Uczciwym Jakubem Latoszewiczem z drugiey strony stał się pewny y w niczym nieodmienny czasy wiecznemi kontrakt w niżey opisany sposób. Iż pomieniony Nawtol z Oszyją Moskowiczem mają dług u Uczciwego Stanisława Myślisza złotych sto dziewięćdziesiąt. W którym długu podano było chałupę z ogrodem tymże wiernym z Urzędu Oboynego Krasnickiego z rozkazu W. JMci Pana Franciszka Dzierżanowskiego na ten czas Kommissarza Ordynacyi Zamoyskiey na tę sprawę zjeżdżającego JMci Pana Macieja Kamińskiego Administratora klucza krasnickiego przy którym też chałupę y z ogrodem przez intromissyą urzędną odebrali w swą dyspozycyą y w tey chałupie ciż pomienieni mieli komornikow. Teraz zaś pomieniony Jakub Latoszewicz trafił się że zkontraktował z pomienionemi Nawtolem y Oszyją za złotych sto trzydzieści y pięć y zaraz oddał tenże Latoszewicz złotych sześćdziesiąt sześć y groszy piętnaście więc tegoż Latoszewicza przypuszczają do mieszkania w tey chałupie y zażywania ogroda drugą zaś połowę złotych sześćdziesiąt sześć groszy piętnaście tenże Jakub Latoszewicz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "194",
        "pagina": "pag. 95",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Jakub Latosiewicz (nabywca); Nawtol Leyzorowicz (sprzedający); Oszyja Moskowicz (współwłaściciel); "
            "Barankowicz (sąsiad); Stanisław Myślisz (poprzedni właściciel); "
            "Grzegorz Kępa (Uczciwy, sprzedający); Małgorzata Kępina [Małgorzata Zdybiówna] (żona Grzegorza, sprzedająca); "
            "Wojciech Potokowicz (Uczciwy, nabywca); Franciszka Potokowiczowa [Franciszka Jasiewiczówna] (żona Wojciecha, nabywczyni); "
            "Grzegorz Pilaszkiewicz (sąsiad); Benedykt Strzałkowski (burmistrz); Adam Sołoniak (burmistrz); "
            "Józef Latosiewicz (ławnik); Franciszek Potokowicz (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowias [?] (sługa miejski)"
        ),
        "kategoria": "Kontrakt / Wizja chałupy / Intromisja ogrodu i chałupy",
        "opis_sprawy": "Trzy wpisy z marca 1741 r.: 1) dokończenie kontraktu Nawtola Leyzorowicza z Jakubem Latosiewiczem (druga rata 66 zł 15 gr na św. Franciszka 1741 r., z pokwitowaniem odbioru pierwszej raty); 2) wizja chałupy Myśliszowskiej (rozebrany płot od Barankowicza, wykopany sad, obalona gruszka, brak szyb i statków); 3) intromisja z 16 marca 1741 r. (czwartek przed Niedzielą Palmową) na ogród Kępiński i chałupę (między miedzami Grzegorza Pilaszkiewicza a drogą pospolitą na Podlesie), sprzedane przez Grzegorza Kępę i Małgorzatę z domu Zdybiównę na rzecz Wojciecha Potokowicza i Franciszki z domu Jasiewiczówny za 55 zł (wwiązanie przez burmistrzów Benedykta Strzałkowskiego i Adama Sołoniaka, ławników Józefa Latosiewicza, Franciszka Potokowicza, Mikołaja Grzymka, pisarza Andrzeja Sadowskiego i sługę miejskiego Andrzeja Surowiasa).",
        "kwoty_i_podatki": "66 zł 15 gr (druga rata za chałupę Myśliszowską); 55 zł za ogród Kępiński z chałupą",
        "transkrypcja": (
            "95.\n"
            "...wicz według umowy pomienionemu Nawtolowi y Oszyi ma y powinien będzie oddać na Święto S. Franciszka Wyznawcy w roku teraznieyszym 1741 a po oddaniu do rąk pomienionych przy urzędzie zło: 66 gr 15 deklarowali przypuścić do intromissyi urzędney z tey kondycyi że inquantum by się wrócił powinien będzie oddać zło: 190 temuż Jakubowi Latoszewiczowi jednak ciż pomienieni Nawtol y Oszyja warują sobie że inquantum by pomieniony Jakub Latoszewicz nie oddał według czasu naznaczonego zło: 66 gr 15 to mieszkanie wytrącić sobie mają z pierwszey raty zło: 66 gr 15 na co iako odebrał pomieniony Nawtol Leyzorowicz złotych sześćdziesiąt sześć groszy 15 swą ręką podpisał się.\n"
            "Sub Eodem Actu\n"
            "Wizya Chałupy nazwaney Myśliszowskiey y płotow y ogroda na którą wizyą kondescendował Urząd Oboyny którzy widzieli płot od Barankowiczowego ogrodu pozbierany z wierzchu żerdzi, od rzeki oblaków po kilkanaście sztuk było by dwa przęsła, ogrod wyplakany na skibę było siewany, było grzydek od rzeki y co kapusta była naruszona chałupie po szycie od drogi na samym rogu od spodu aż do wierzchu obdarte y przedlinik do połowy drążek opałony wrót z przyjazdu nie masz w izbie piec polepiony gdyż dużo zdezolowany w oknach szyb 3 nie masz, ani żadnych rzeczy statku żadnego nie było.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Dominicam Passionis pxa Anno Dni 1741\n"
            "Intromissya na Ogrod Rępiński [Kępiński?] y Chałupę między miedzami z iedney Sławetnego Grzegorza Pilaszkiewicza z drugiey strony drogi pospolitey ciągnącey się od miasta na Podlesie ogrod poczynający się od teyże chałupy a kończy się po chałupę Moszego który to ogrod y chałupę przedał Uczciwy Grzegorz Kępa y Małgorzata de gente Zdybiowna, Uczciwemu Woyciechowi Potokowiczowi y Franciszce de gente Jasiewiczownie przedali za summę złotych polskich 55 dali darowali y wiecznemi czasy rezygnowali na którey intromissyi byli Sław: Mężowie Benedykt Strzałkowski, Adam Sołoniak Burm:, Jozef Latosiewicz, Franciszek Potokowicz, Mikołay Grzymek Ławnicy, Andrzey Sadowski Pisarz którzy po trzy kroć obwoławszy przez Opatrznego Andrzeja Surowiasa sługę mieyskiego pod zieloną rózgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "195",
        "pagina": "pag. 95v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Piotr Rodzonek (Uczciwy, sprzedający); Zofia Rodzonkowa [Zofia Kozianka] (żona Piotra, sprzedająca); "
            "Kazimierz Rachoń (Uczciwy, nabywca); Agnieszka Rachoniowa [Agnieszka Cybulszanka] (żona Kazimierza, nabywczyni); "
            "Stanisław Kilianek (sąsiad); Janczyk (sąsiad); Szymon Kotton (sąsiad); Sebastian Kozaczek (sąsiad); "
            "Benedykt Strzałkowski (burmistrz); Adam Sołoniak (burmistrz); Jan Morel (ławnik); Franciszek Potokowicz (ławnik); "
            "Mikołaj Grzymek (ławnik); Szymon Marszałek (deputat); Andrzej Sadowski (pisarz); Andrzej Surowias (sługa miejski); "
            "Stanisław Janczyk (Uczciwy, aktor); Michał Szyszka (Uczciwy, pozwany); Tomasz Szymański (Uczciwy, pozwany)"
        ),
        "kategoria": "Intromisja na Zarzeczu / Dekret o bójkę",
        "opis_sprawy": "Dwa wpisy z marca/kwietnia 1741 r.: 1) intromisja z 29 marca 1741 r. (środa przed Wielkanocą) do chałupy ze stodołą i pobudynkami na Zarzeczu Przedmieściu (na ćwierci roli między Stanisławem Kiliankiem i Janczykiem oraz sznurem między Szymonem Kottonem i Sebastianem Kozaczkiem), sprzedanych przez Piotra Rodzonka i Zofię z domu Koziankę na rzecz Kazimierza Rachonia i Agnieszki z domu Cybulszanki za 150 zł (wwiązanie pod zieloną rózgą przez burmistrzów, ławników, deputata i pisarza); 2) początek wyroku z 17 kwietnia 1741 r. (poniedziałek przed św. Wojciechem) w sprawie Stanisława Janczyka przeciw Michałowi Szyszce i Tomaszowi Szymańskiemu o popchnięcie w błoto i gonienie aż do chałupy (dokończenie na pag. 96).",
        "kwoty_i_podatki": "150 zł za chałupę ze stodołą na Zarzeczu",
        "transkrypcja": (
            "95v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Pascha proxima Anno Dni 1741\n"
            "Intromissya do Chałupy y ze wszystkiemi pobudynkami przy chałupie y stodołą z ogrodem która chałupa stoi na ćwierci roli na Zarzeczu Przedmieściu tudzież z sznurem za rzeką naprzeciw teyże ćwierci roli, ćwierć roli między miedzami z iedney Uczciwego Stanisława Kilianka z drugiey strony Janczyka czwórki ćwierci, sznur zaś między miedzami z iedney Uczciwego Szymona Kottona z drugiey strony Uczciwego Sebastyjana Kozaczka sznurow ten wyżey pomieniony grunt z chałupą z stodołą przedał Uczciwy Piotr Rodzonek z Zofią de gente Kozianką małżonką swoią przedali dali darowali y wiecznemi czasy rezygnowali za summę złotych sto pięćdziesiąt Uczciwemu Kazimierzowi Rachoniowi y Agnieszce de gente Cybulszonce małżonce iego y ich sukcesorom na którey intromissyi byli Sław: Mężowie Benedykt Strzałkowski, Adam Sołoniak Bur: Kra:, Jan Morel, Franciszek Potokowicz, Mikołay Grzymek Ławnicy, Szymon Marszałek Deputat, Andrzey Sadowski Pisarz którzy według prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Surowiasa sługę mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sancti Adalberti pxa 1741 Anno\n"
            "W sprawie y Akcyj między Uczciwym Stanisławem Janczykiem Aktorem sprawy a Pozwanemi Uczciwemi Michałem Szyszką y Tomaszem Szymańskim ato ratione popchnięcia pozwanego Michała Szyszki w błoto od Aktora za które niewinne pchnięcie w błoto, tenże pozwany Aktora znowu za nim poszedłszy w miasto pchnął w błoto ale się z sobą ani wadzili ani bili tylko raz zaraz ieden drugiemu oddał. Do którey sprawy wmięszał się Tomasz Szymański na którego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "196",
        "pagina": "pag. 96",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Stanisław Janczyk (aktor); Tomasz Szymański (pozwany); Michał Szyszka (pozwany); "
            "Józef Latosiewicz (Sławetny, aktor / manifestant); Marcin Latosiewicz (Uczciwy, pozwany); "
            "Pan Okuń (Sławetnie Urodzony, młodzian, obdukowany); Wojciech Ćwika (młodzian, pozwany)"
        ),
        "kategoria": "Dekret / Dylacja / Obdukcja cięcia pałaszem / Manifestacja",
        "opis_sprawy": "Cztery wpisy z kwietnia 1741 r.: 1) dokończenie dekretu S. Janczyk vs M. Szyszka i T. Szymański — Szymański i Janczyk skazani na więzienie (po wyjściu mają się przeprosić); 2) dylacja do piątku przyszłego w sprawie Józefa Latosiewicza przeciw Marcinowi Latosiewiczowi o sukcesję (okazanie dokumentów i testamentu); 3) obdukcja Sławetnie Urodzonego Pana Okunia młodziana (rana cięta do kości na lewej ręce zadana pałaszem żołnierskim i pocięty żupan) — oskarża Wojciecha Ćwikę młodziana; 4) manifestacja z 21 kwietnia 1741 r. (piątek przed św. Wojciechem) Józefa Latosiewicza przeciw Marcinowi Latosiewiczowi o niestawienie się w wyznaczonym terminie.",
        "kwoty_i_podatki": "Brak (pocięty żupan i rana od pałasza)",
        "transkrypcja": (
            "96.\n"
            "...Aktor powiada że go goniąc bił aż do samey chałupy na co Aktor żadnego świadectwa nie pokazał. Sąd między stronami sprawy wyrozumiawszy nakazuie Tomaszowi Szymańskiemu że nie będąc wołowany ani proszony aby się za kogo ujmował y ważył się bić a nie wiedząc czy winnie czy niewinnie za to ma iść na więzienie, Aktor tudzież ma iść na więzienie że się z nikogo okazyą wszczęła że niewinnego Michała Szyszkę pchnął w błoto za czego tenże Aktor wymawia iego że mi nic nie winien ani żadney urazy nie miałem do niego a po wyjściu z więzienia mają się przeprosić.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Sławetnym Jozefem Latosiewiczem Aktorem a Pozwanym Uczciwym Marcinem Latosiewiczem ato ratione sukcesyi w tey sprawie daie się dylacya stronom obiema do Piątku blisko przyszłego Aktorowa strona pokazała na którym dokumencie strona pozwana nie przestaie y nim się nie kontentuie więc dla lepszey informacyi sądu kwerendować w aktach potrzeba które strony na termin wyżey wyrażony mają stawać bez pozwu.\n"
            "Sub Eodem Actu\n"
            "Obductio Sławetnie Urodzonego Pana Okunia Młodziana który pokazał raz na ręce lewey między łokciem y ramieniem przecięty do kości pałaszem żołnierskim ten raz przecięty był na półtora członka żupan podspodem y koszula przecięta któremu poranieniu daie winę Woyciechowi Ćwice Młodzianowi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Festum Sancti Adalberti pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jozef Latosiewicz solennie się manifestował przeciw Uczciwemu Marcinowi Latosiewiczowi iż według dekretu dylatorius Sub Actu Feria Secunda ante Festum Sancti Adalberti Anno 1741 na termin wyżey wyrażony do sprawy nie stanął o co iterum atque iterum manifestant manifestuje się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "197",
        "pagina": "pag. 96v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Józef Koza (Uczciwy, protestant z żoną); Maciejowa Kidaczowa (Uczciwa, protestantka); "
            "Marcin Ćwieka (Uczciwy, pozwany z żoną); "
            "Maciej Bryczek (Uczciwy, obdukowany); Jan Boguta (Uczciwy, pozwany); "
            "Mikołaj Gos (pracowity, wójt wyżnicki, zbywca / szwagier); Stanisław Kilianek (Uczciwy, szwagier?)"
        ),
        "kategoria": "Protestacja / Obdukcja / Cesja gruntu (Wyżnica)",
        "opis_sprawy": "Trzy wpisy z kwietnia 1741 r.: 1) protestacja z 24 kwietnia 1741 r. (poniedziałek po św. Wojciechu) Józefa Kozy z małżonką i Maciejowej Kidaczowej przeciw Marcinowi Ćwiece i jego małżonce o wyzwiska, spoliczkowanie Kidaczowej, podarcie kożucha Józefowej Koziny oraz wpuszczenie świń na górę; 2) obdukcja Uczciwego Macieja Bryczka (rana na ciemieniu głowy przecięta kijem do kości, 3 siniaki na prawej ręce, 2 na lewej), oskarżającego Jana Bogutę; 3) początek zapisu z 26 kwietnia 1741 r. (środa po św. Wojciechu) pracowitego Mikołaja Gosa wójta wyżnickiego (szwagra Stanisława Kilianka), który nie mając czym obsiać ćwierci Maćkowskiej ani podatków płacić, odstępuje ją szwagrowi (dokończenie na pag. 97).",
        "kwoty_i_podatki": "Brak (cesja ćwierci Maćkowskiej)",
        "transkrypcja": (
            "96v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sancti Adalberti pxa 1741 Anno\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jozef Koza z swoją małżonką y Uczciwą Maciejową Kidaczową solennie się protestowali przeciw Uczciwemu Marcinowi Ćwiece y iego małżonce iż pomienione protestantki nie dawszy okazyi Marcinowey Ćwiekowey a Maciejowey Kidaczowey zadała naprzód złodzieystwo okrutne a potym dała policzek teyże Kidaczowey aż się krwią zlała, y z tey okazyi tęż Kidaczową pochwyciwszy w pół na drzewo cisnęła która głową dopadła do drzewa aż się powiada ledwo w godzinie obaczyła, taż Marcinowa Ćwiekowa o niczym nie wiedząc idąc po podcieniu pochwyciwszy z tyłu za kożuch onegoż uderzyła o ziemię y kożuch na niey od samych ramion aż do pasa podarła, y w gęsto pięściami biła, a mówiła do niey że swoie ia prosięta ziadłam y kurwy, y potym kiy wyrwawszy z gnoju biła po plecach. Item powtornie tenże protestant protestował się przeciw temu Ćwiece że samice y kur z iego domu ziedli, iako lico protestant znaleziono na górze szczeciny z teyże świni.\n"
            "Sub Eodem Actu\n"
            "Obductio Uczciwego Macieja Bryczka który pokazał takowy raz na głowie na samym ciemieniu kijem przecięty wzdłuż na dwa członki do kości któremu poranieniu daie winę Uczciwemu Janowi Bogucie, y na rękach także pokazał trzy siniaki na prawey ręce ieden przy łokciu, a na lewey ręce dwa siniaki między łokciem y pięścią.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Sancti Adalberti pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy pracowity Mikołay Gos Wóyt Wyżnicki który będąc szwagrem Uczciwemu Stanisławowi Kiliankowi nie mając czym zasiewać ćwierci Maćkowskiey ani podatków wypłacać więc tę ćwierć Maćkowską puszcza pomienionemu Mikołajowi Gosiowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "198",
        "pagina": "pag. 97",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Mikołaj Gos (wójt wyżnicki, zbywca); "
            "Józef Koza (Uczciwy, aktor / komplanujący z żoną); Maciejowa Kidaczowa (Uczciwa, aktorka); "
            "Marcin Ćwieka (Uczciwy, pozwany z żoną); Wojciech Zakowski (Uczciwy, komplanujący)"
        ),
        "kategoria": "Cesja gruntu / Dekret / Komplanacja",
        "opis_sprawy": "Trzy wpisy z kwietnia 1741 r.: 1) dokończenie zapisu Mikołaja Gosa wójta wyżnickiego (podpis znakiem krzyża); 2) wyrok w sprawie Józefa Kozy z żoną i Maciejowej Kidaczowej przeciw Marcinowi Ćwiece z małżonką o pobicie i podarcie kożucha — pozwani mają dać aktorce 1 grzywnę, naprawić kożuch, dać sądowi 1 grzywnę, dzień więzienia i przeprosić publicznie przy urzędzie, a w sprawie świń i kur dylacja do piątku na przypozwanie Wojciecha Zakowskiego; 3) początek komplanacji z 28 kwietnia 1741 r. (piątek po św. Wojciechu) między Wojciechem Zakowskim i Józefem Kozą z jednej a Marcinem Ćwieką z drugiej strony (dokończenie na pag. 97v).",
        "kwoty_i_podatki": "1 grzywna dla aktorki + naprawa kożucha + 1 grzywna sądowi",
        "transkrypcja": (
            "97.\n"
            "...szwagrowi swemu z którey ćwierci płacić powinien będzie iako y padeymować się wszelkie iako dworskie należytości tudzież y mieyskie podatki na co swą ręką podpisał się iako pisać nieumiejący znak krzyża świętego położył:\n"
            "Mikołay Gos +\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Jozefem Kozą z małżonką iego y Uczciwą Maciejową Kidaczową Aktorami a Pozwanemi Uczciwemi Marcinem Ćwieką z małżonką iego ato ratione pobicia małżonki Aktora y Maciejowey Kidaczowey iako sobie na wymowie wymawiały przed Sądem że naypierwey Maciejowey Kidaczowey dała pozwana w gębę aż się krwią oblała y dwa razy biła y na niey kożuch podarła, iako się z ich skargi y wymowy pokazało że się ta okazyą z Ćwiekowey stanęła. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwana strona dała Aktorowey po grzywnie iedney y kożuch dała naprawić strona pozwana Sądowi grzywnę iednę y więzienia pozwany ma zasiąść z którego nie wynidzie póki stronie zadosyć nie uczyni y sądowi w grzywnach, strona pozwana aby Aktorow przeprosiła publice przy Urzędzie. Ratione zaś świni y kur w tey sprawie daie się dylacya do Piątku blisko przyszłego aby dla lepszey dokumentu Aktor przypozwał Uczciwego Woyciecha Zakowskiego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Adalberti pxa Anno Dni 1741\n"
            "Między Uczciwym Woyciechem Zakowskim y Jozefem Kozą z iedney a między Uczciwym Marcinem Ćwieką z drugiey strony stała się komplanacya y w niczym nieodmienna y do dotrzymania deklarowana w niżey opisany iż mające różne swoie pretensye pomienieni Zakowski y Koza do siebie y małżonki iego y synow ich ratione świni y kur y innych rzeczy w których pretensyach są zgodzeni pomienieni Woyciech Zakowski y Jozef Koza. Więc ciż pomienieni deklarowali że..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "199",
        "pagina": "pag. 97v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Zakowski; Józef Koza; Marcin Ćwieka (z żoną); "
            "Szymon Marszałek (deputat N.S.T.Z., świadek); Franciszek Potokowicz (świadek); "
            "Marcin Marczewicz (Sławetny, aktor z żoną); Józef Godowski (Sławetny, pozwany z żoną); Antoni Potrykowski [?] (wspomniany); "
            "Sebastian Kozaczek (Uczciwy, obdukowany / aktor); Augustyn Piotrowczyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Komplanacja / Dekret o dług / Obdukcja i Dylacja",
        "opis_sprawy": "Cztery wpisy z przełomu kwietnia i maja 1741 r.: 1) dokończenie komplanacji W. Zakowskiego i J. Kozy z M. Ćwieką (vadium 10 grzywien i tydzień więzienia, świadkowie Szymon Marszałek i Franciszek Potokowicz); 2) dekret w sprawie Sławetnego Marcina Marczewicza z małżonką przeciw Sławetnemu Józefowi Godowskiemu z małżonką o 19 zł pozostałych z niwki — pozwani mają dać aktorom 4 zł, a 15 zł zostaje przy nich z powodu aresztu syna Antoniego Potrykowskiego; 3) obdukcja z 2 maja 1741 r. (wtorek po śś. Filipie i Jakubie) Uczciwego Sebastiana Kozaczka (rana nosa i prawej ręki, biała sukmana zbroczona krwią), oskarżającego Augustyna Piotrowczyka o pobicie na drodze publicznej; 4) początek sprawy z 5 maja 1741 r. S. Kozaczek vs A. Piotrowczyk — dylacja do środy przyszłej na świadków (dokończenie na pag. 98).",
        "kwoty_i_podatki": "Vadium 10 grzywien; 19 zł z niwki (4 zł do wypłaty, 15 zł zatrzymane)",
        "transkrypcja": (
            "97v\n"
            "...już więcey nie będą ponawiać ani wymawiać ani upominać się ani ich dziatki pod zakładem grzywien 10 y więzienia tydzień założyła się siedzieć inquantum by ponowił albo wspominał albo wymawiał lub pozywał które grzywny mają się obrócić połowę stronie połowę sądowi tyloż grzywien zakłada się na Marcina Ćwiekę y małżonkę iego inquantum by miał albo miała komu wie lub na gospodzie lub gdzie kolwiek pod doświadczeniem publikować się którzy byli komplanacyi Sławetni Mężowie Szymon Marszałek D.N.S.T.Z. y Franciszek Potokowicz.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Sławetnym Marcinem Marczewiczem y małżonką iego Aktorami a Pozwanym Sław: Jozefem Godowskim y małżonką iego ato ratio złotych 19 które się według przyznania stron od niwki zostały przy pozwanych. Sąd zważywszy między stronami sprawy nakazuie ażeby dał pozwany Aktorom zło: 4 a złotych 15 ażeby się przy nim zostało ponieważ y syn Antoni Potrykowski aresztuie broń Boże dla różnego przypadku albo na śmierć.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Sanctorum Philippi et Jacobi pxa Anno Dni 1741\n"
            "Obductio Uczciwego Sebastyjana Kozaczka który pokazał razy na sobie razów ieden na chrzęstce drugi na boku nosa z skóry zbity y raz na ręce prawey napuchły które razy Uczciwy Augustyn Piotrowczyk zadał tenże obduktant pokazał ręce krwią zbroczone y sukmanę białą na piersiach krwią zbroczoną, te zaś razy obduktantowi zadał na drodze publiczney dogoniwszy iego na drodze.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Inventionis Sanctae Crucis pxa Anno Dni 1741\n"
            "W sprawie y Akcyj między Uczciwym Sebastyjanem Kozaczkiem Aktorem a Pozwanym Uczciwym Augustynem Piotrowczykiem ato ratione poranienia w nos Aktora y słów na siebie różnych wołania w tey sprawie daie się stronom dylacya do Środy przyszłey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "200",
        "pagina": "pag. 98",
        "data_rok": "1741 (wzm. 1744)",
        "osoby_i_podmioty": (
            "Sebastian Kozaczek (Uczciwy, poszkodowany); Augustyn Piotrowczyk (Uczciwy, sprawca); "
            "Antoni Konopka (piszący notę z 1744 r.); Pocztyk (Żyd niewierny, wzm. 1744); "
            "Dominik Frankiewicz (Sławetny, manifestant z żoną); Wojciech Zakowski (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Dylacja / Ugoda / Nota czynszowa (1744) / Manifestacja",
        "opis_sprawy": "Cztery wpisy z maja 1741 r. (oraz nota z 1744 r.): 1) dokończenie dylacji S. Kozaczek vs A. Piotrowczyk; 2) ugoda między Sebastianem Kozaczkiem a Augustynem Piotrowczykiem o poranienie w nos (Kozaczek darował urazę przy świadkach, vadium 10 grzywien i tydzień więzienia); 3) dopisek inną ręką z 6 kwietnia 1744 r. o rozliczeniu czynszu Żyda Pocztyka podpisany przez Antoniego Konopkę; 4) początek manifestacji z maja 1741 r. (po św. Stanisławie) Sławetnego Dominika Frankiewicza przeciw Uczciwemu Wojciechowi Zakowskiemu o bezpodstawne spoliczkowanie, wyzwiska ('bestya', 'kurwo tatarska') i pogryzienie żony oraz samego Dominika w dwa palce (dokończenie na pag. 98v).",
        "kwoty_i_podatki": "Vadium 10 grzywien; rozliczenie czynszu z 1744 r.",
        "transkrypcja": (
            "98.\n"
            "...ponieważ strony teraz świadectwa nie mają więc tym świadkom mają dać pozwy, y strony pozwane według terminu bez pozwu ażeby stawały.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Sebastyjanem Kozaczkiem z iedney a między Uczciwym Augustynem Piotrowczykiem z drugiey strony stała się zgoda strony poranienia w nos y słów wołania na siebie o które poranienie darował pomieniony Sebastyjan Kozaczek przy ludziach na tey zgodzie będących tudzież przy Urzędzie, między temiż wyżey pomienionemi zakładają się grzywny 10 inquantum by na potym miał w tey okazyi bić więcey dawać okazyi które grzywny mają się obrócić per medium parti et Iudicio y więzienia tydzień siedzieć, co zaś tycze pomienieni mają z swoimi małżonkami przykazać ażeby okazyi nie dawały do zwadki.\n"
            "Anno 1744 Die 6 mca Kwietnia dokonan czynsz Żyda niewiernego po imieniu Pocztyka ponieważ w Cukierkion [?] rachowałem według konotacyi na co podpisuje się Antoni Konopka.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Post Festum S. Stanislai Mai [1741]\n"
            "Stanąwszy Sławetny Dominik Frankiewicz solennie się manifestuie przeciwko Uczciwemu Woyciechowi Zakowskiemu iż zapomniawszy bojaźni Bożey bez dania okazyi dał mi policzek y potym nieuczciwemi słowami sława bestya nie podciwey matki syn przy tey okazyi Pani Małżonki na to wezwał ręce y dłonie ranić mało kurwo tatarska, tenże S. Dominik żaląc się o swoiey małżonki dał w głowę aż się zalała wszystka z głowy na bło... na ratunek nie dałbym lesy ale człowiek żałosny z matką przez ulicę gonił iak taką kurwę potym małżonka pieszcząc zatarł ręce Dominika y iego żonę w prawey ręce dwa palce ukąszone na co protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part7 + records_part8

with open("/home/ubuntu/workspace/Gen/main_data_j31_part8.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j31_part8.json: {len(combined)} rekordów (skany 1-{len(combined)}).")
