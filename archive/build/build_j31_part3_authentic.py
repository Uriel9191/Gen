#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 31 (skany 51-75 z 497, pag. 23v-35v, lata 1738-1739, wzm. 1733-1734).
Łączy rekordy Partii 1-2 (#1-#50) z nowymi rekordami (#51-#75) do main_data_j31_part3.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part2.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

records_part3 = [
    {
        "nr_skanu": "51",
        "pagina": "pag. 23v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Antoni Wilgocki (szlachcic, protestant z żoną); Maciej Fruga (pozwany / instygator); "
            "Wojciech Michotek (świadek)"
        ),
        "kategoria": "Protestacja szlachecka / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z września 1738 r.: 1) protestacja szlachetnie urodzonego Antoniego Wilgockiego i jego żony przeciw Maciejowi Frudze o wyzwiska ('ukradł trzy lichtarzyki cynowe z kościoła i sprzedał Żydowi za 20 gr') oraz pobicie małżonki protestanta w gospodzie; 2) początek inkwizycji na instancję Macieja Frugi — świadek Wojciech Michotek zeznaje o sporze w gospodzie w sprawie zbioru zboża na niwce (ciąg dalszy na pag. 24).",
        "kwoty_i_podatki": "20 gr za trzy lichtarzyki cynowe (zarzut)",
        "transkrypcja": (
            "23v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Nativitatis Gloriosissimae Mariae Virginis pxa 1738 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Szlachetnie Urodzony Pan Antoni Wilgocki z Małżonką swoją Solennie się z wielkim żalem protestowali przeciw Uczciwemu Maciejowi Frudze iż on zapomniawszy bojaźni Bożey y miłości bliźniego wywoływał na protestanta złodzieystwo takie żeś ukradł trzy lichtarzyki cynowe z kościoła tutejszego y przedałeś ich Żydowi za groszy 20 przy którym wywoływaniu na protestanta mówił że idź że mi z gospody bo ci dam w pysk. Protestantkę zaś publice przy ludziach pochwyciwszy z ławy siedzącą pchnął aż o ziemię wznak padła wyszło się jej nogami przydrygać po tym protestantka ledwo co wstawszy z ławy uderzyła w gębę y pięściami dwa razy w głowę biła y za włosy rozczepiwszy targała co protestantka wszystkiego pobicia rzekła wyśmiała odeyść z rozczepioną głową z wstydem wielkim przez rynek poszła o co iterum atque iterum protestanci protestują się o taką ciężką swoją kalumnią y pobicie na co mają świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Exaltationis Sanctae Crucis pxa 1738\n"
            "Na Instancyą Uczciwego Macieia Frugi wysłuchana iest Inkwizycyia którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Woyciech Michotek tacto pectore recognovit iż będąc na gospodzie tom słyszał y widział że się zgadał Pan Wilgocki strony zboża co siał kaźmy na swey niwce..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "52",
        "pagina": "pag. 24",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Michotek (świadek); Antoni Wilgocki (aktor z żoną); Wilgocka (JMć Pani); "
            "Maciej Fruga (pozwany); Mikołaj Biegay (wspomniany)"
        ),
        "kategoria": "Inkwizycja / Dekret dylacyjny",
        "opis_sprawy": "Dwa wpisy z września 1738 r.: 1) dokończenie zeznań Wojciecha Michotka o burzliwej kłótni Pani Wilgockiej z Maciejem Frugą w gospodzie (rzucanie półgarncówką i talerzem cynowym, oskarżenia o lichtarzyki i wzmianka o Biegaju); 2) początek wyroku dylacyjnego w sprawie Antoniego Wilgockiego z żoną przeciw Maciejowi Frudze (dokończenie na pag. 24v).",
        "kwoty_i_podatki": "300 zł wywartej sumy; 24 gr, 12 zł, 4 zł (z zeznań)",
        "transkrypcja": (
            "24.\n"
            "...strony tego zboża byłem proszony od Wilgockiego do żniwa z nim abym się z nią rozmówił sam czyniąc relacyą od niej że mnie do niego tegoż dnia ktokolwiek stało sprzątać czyli pszenicę czy tatarkę w tym się odezwała Pani Wilgocka że ją czwartym snopkiem z nią zbierała. Na co Fruga jey mówił że lepiej było w spół sprzątać y w spół zbierać, Pani Wilgocka zaraz Frudze na to odpowiedziała co tobie do tego ciebie nie witam nic nie kosztuje boś ją za wywartej kupił a mnie kosztuje złotych 300 twoja rzecz zbierać do masztki wymierzać y twoja rzecz u drzwi stać boś cierpliwie nie zamykał za sobą, za które słowa Fruga podziękował jey mówiąc mówić dziatkom aby Waszeć taką panną była y za nogi ją obłapił a ona go w tym razie pchnęła od siebie, on ją wziąwszy za barki pchnął y wywróciła się, potym się zerwawszy z ziemi porwała półgarncówkę cisnęła półgarncowego, powtórnie cisnęła talerz cynowy, półgarncówką trafiła w ramię a talerz przez nie przeleciał, potym się darła do niego, a on jey zerwał odzienie z głowy, jako prędko spadło taka zaraz wziąwszy y podłożyła pod głowę, Pan Wilgocki powstał na niego a ty psie tego cny sługo podstarostwo, woysko się Fruga odezwał żeś wziął wstęgę od Sokołicy y zastawiłeś w groszy 24, lichtarzyków za ciebie trzy zginęło kiedyś jedno wziął to y drugie musiałeś wziąć za które miałeś dać Zło: 12 a nie wytykając tylko Zło: 4 amy przysięgali z Biegajem.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Panem Antonim Wilgockim y Małżonką jego Aktorami a Pozwanym Uczciwym Maciejem Frugą ato ratione pobicia Aktorki na gospodzie y zerwania z głowy skulnice tudzież zadania Aktorowi złodzieystwa trzech lichtarzyków cynowych z kościoła y kradzi co to złodzieystwo za-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "53",
        "pagina": "pag. 24v",
        "data_rok": "1738 (wzm. 1734)",
        "osoby_i_podmioty": (
            "Antoni Wilgocki (aktor); Maciej Fruga (pozwany); "
            "Michał Grymuza (protestant); Szymon Budek [Szymon Rudek?] (pozwany); "
            "Michał Sołoniak (instygator / pozwany); Adam Sołoniak (instygator); Jan Boguska [Jan Boguszka] (świadek); Mikołaj Okuń (wspomniany); "
            "Piotr Potokowicz (cechmistrz szewski, protestant); Szymon Frankiewicz (wójt kraśnicki 1734)"
        ),
        "kategoria": "Dekret dylacyjny / Protestacje / Inkwizycja",
        "opis_sprawy": "Cztery wpisy z września 1738 r.: 1) dokończenie dylacji w sprawie A. Wilgockiego vs M. Fruga (do piątku); 2) protestacja Michała Grymuzy przeciw Szymonowi Budkowi o pobicie na gospodzie i 3-niedzielną chorobę; 3) zeznanie świadka Jana Boguski na instancję braci Michała i Adama Sołoniaków, że Mikołaj Okuń lżył ich słowy nieuczciwymi; 4) początek protestacji cechmistrza szewskiego Piotra Potokowicza przeciw Michałowi Sołoniakowi o wymawianie kradzieży chleba i skór z czasów spalenia miasta wbrew komplanacji zawartej w domu wójta Szymona Frankiewicza 9 sierpnia 1734 r. (dokończenie na pag. 25).",
        "kwoty_i_podatki": "Vadium komplanacji z 1734 r.",
        "transkrypcja": (
            "24v\n"
            "...dał pozwany Aktorowi Sąd między Stronami sprawę wyrozumiawszy nakazuie aby pozwany stawił tych ludzi na dowód których Aktor zastawił wszystkich na Piątek blisko przyszły co strony aby bez pozwow pod temi terminami stawały.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Michał Grymuza Solennie się protestował przeciw Uczciwemu Szymonowi Budkowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego protestanta nadszedłszy na gospodzie zbił protestanta z którego pobicia protestant chorował niedziel dwie y do tych czas ledwo żyw będąc dużo słaby przez którą słabość wielką ma krzywdę y nędzę.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnych Michała y Adama Sołoniakow braci rodzonych wysłuchana iest Inkwizycyia:\n"
            "1mus Testis Uczciwy Jan Boguska zeznał iż słyszałem od braci cechowych kunsztu naszego iż Sławetny Mikołay Okuń słowy nieuczciwemi lżył Michała y Adama Sołoniakow.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Piotr Potokowicz Cechmistrz Kunsztu Szewskiego Solennie się protestował przeciw Uczciwemu Michałowi Sołoniakowi iż on zapomniawszy bojaźni Bożey ani nie pamiętając na vadium które iest opisane w komplanacyi w domu Zacnie Sławetnego Pana Szymona Frankiewicza na ten czas Woyta Kraśnickiego dnia 9go Sierpnia 1734 Roku pomienionemu Protestantowi wynurza przed ludźmi y publikuje że protestant chleb z workow ukradł y skóry podczas spalenia miasta. Co już w teyże komplanacyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "54",
        "pagina": "pag. 25",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Piotr Potokowicz (cechmistrz szewski, aktor); Michał Sołoniak (pozwany / instygator); Adam Sołoniak (instygator); "
            "Maciej Latosiewicz (świadek); Mikołaj Okuń (wspomniany)"
        ),
        "kategoria": "Dekret cechowy / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z września 1738 r.: 1) dokończenie protestacji Piotra Potokowicza przeciw Michałowi Sołoniakowi; 2) wyrok w sprawie cechmistrza Piotra Potokowicza przeciw Michałowi Sołoniakowi o łamanie komplanacji z 1734 r. (nakaz 2 grzywien — 1 do cechu i 1 Sądowi, 1 dzień więzienia oraz wpisanie komplanacji do ksiąg brackich); 3) początek inkwizycji na instancję braci Michała i Adama Sołoniaków — zeznanie świadka Macieja Latosiewicza o bójce Mikołaja Okunia z Michałem Sołoniakiem (dokończenie na pag. 25v).",
        "kwoty_i_podatki": "2 grzywny kary (1 cechowi, 1 Sądowi)",
        "transkrypcja": (
            "25.\n"
            "...iest obwarowano aby tego nie wspominać czego się na protestanta nie pokazało. O co iterum atque iterum protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Exaltationis Sanctae Crucis pxa 1738vo Anno\n"
            "W sprawie y Akcyi między Sławetnym Piotrem Potokowiczem Cechmistrzem Kunsztu Szewskiego a Pozwanym Uczciwym Michałem Sołoniakiem ato ratione wywoływania słow złodzieyskich na Aktora co ta sprawa już iest obwarowana y opisana w komplanacyi Sub Vadio grzywien per medium parti et Judicio y więzienia niedziel dwie siedzieć na takowego który by się ważył wywoływać na Aktora. A ponieważ nie uchamował się pozwany że się ważył wywoływać lubo li się tym externuie że nie wiedział pozwany o tey komplanacyi jako iż Aktor powinien był w księgi cechowe ingressować o którey komplanacyi aby byli wiedzieli bracia. Jednakże Sąd nakazuie pozwanemu aby dał grzywien dwie jednę do cechu a drugą Sądowi y więzienia dzień aby siedział. Aktorowi też Sąd nakazuie aby tę komplanacyą przy kongregacyi braci w cechu kazał w księgi bractwa wpisać ażeby większych kosztow nie było y omieszkania w tey sprawie która już iest osądzona y obwarowana.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego y Uczciwego Michała y Adama Sołoniakow braci rodzonych wysłuchana iest Inkwizycyia którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Maciey Latosiewicz zeznał iż nie byłem z początku kiedy się między sobą toczyli Sław. Mikołay Okuń z Sołoniakami ale to widziałem że razow kilka przybiegając do Michała Sołoniaka to go bił pięścią a co ude-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "55",
        "pagina": "pag. 25v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Latosiewicz (świadek); Mikołaj Okuń (wspomniany); Michał Sołoniak (strona ugody); Adam Sołoniak (strona ugody); "
            "Antoni Wilgocki (szlachcic, strona ugody z żoną); Maciej Fruga (strona ugody)"
        ),
        "kategoria": "Inkwizycja / Ugody sądowe",
        "opis_sprawy": "Trzy wpisy z września 1738 r.: 1) dokończenie zeznań Macieja Latosiewicza o uderzeniu Michała Sołoniaka o warsztat przez Mikołaja Okunia; 2) ugoda między szlachetnie urodzonym Antonim Wilgockim i małżonką jego a Maciejem Frugą w sprawie wzajemnych obelg (vadium 14 grzywien: 7 do Kaplicy Matki Najświętszej Różańcowej lub 14 dzielone, 7 stronie, 7 Sądowi i 2 dni więzienia; podpisy: Antoni Wilgocki, Maciey Fruga +); 3) początek ugody braci Michała i Adama Sołoniaków z Mikołajem Okuniem (dokończenie na pag. 26).",
        "kwoty_i_podatki": "Vadium 14 grzywien do Kaplicy Różańcowej, 7 stronie, 7 Sądowi",
        "transkrypcja": (
            "25v\n"
            "...rzył raz to upadało to się poprawiał aż siedm razow y mówił słowa wy chłopi z kędeście wy y tom widział że go łapą raz uderzył y owies na Sołoniakow wywoływał mówiąc że w tym smaleniu ale tego nie wiem jaki owies. Także też Stanisław Machała pochwyciwszy w pół y uderzył go o warsztat.\n"
            "Sub Eodem Actu\n"
            "Między Szlachetnie Urodzonym Panem Antonim Wilgockim y Małżonką jego z jednej a między Uczciwym Maciejem Frugą z drugiej strony stała się ugoda ratione słow na siebie wywoływanych na gospodzie tudzież y o pobicie Małżonki pomienionego Pana Antoniego Wilgockiego które słowa jeżeli były w domach żydowskich także Pana Wilgockiego jako też y Macieia Frugi z kąd tam ten zeznało że per comiserationem przyszli do jedności y to sobie założyli żeby in quantum pokazało się z strony tak Macieia Frugi albo też Pana Wilgockiego że mają kłótnie czynić wywołania y kalumnie za która Sąd każe grzywien 14 które się mają obrócić do Kaplice Matki Nayswiętszey Różancowey grzywien 14, siedm parti actoreae, itidem Judicio 7 y więzienia niedziel dwie siedzieć na co się obiedwie strony podpisujemy że in quantum z nas który na którego wywoływał dać będziemy powinni pomienione grzywny:\n"
            "Antoni Wilgocki, Maciey Fruga jako pisać nieumiejętny kładę krzyż +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sancti Mathaei Apostoli et Evangelistae pxa 1738 Anno\n"
            "Między Sławetnym Michałem y Adamem Sołoniakami Bracią rodzoną z jednej a między Sławetnym Mikołajem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "56",
        "pagina": "pag. 26",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Okuń (strona ugody); Michał Sołoniak (strona ugody); Adam Sołoniak (strona ugody); "
            "Stanisław Sidacz (burmistrz, strona ugody); Wojciech Żakowski (strona ugody)"
        ),
        "kategoria": "Ugody sądowe",
        "opis_sprawy": "Dwa wpisy z września 1738 r.: 1) dokończenie ugody między braćmi Michałem i Adamem Sołoniakami a Mikołajem Okuniem (wzajemne przeprosiny przy vadium 28 grzywien: 14 do ołtarza św. Anny, 7 stronie, 7 Sądowi i tydzień za kłodką; podpisy krzyżami: Mikołay Okun krzyż kładę +, Adam Sołoniak +); 2) ugoda między burmistrzem Stanisławem Sidaczem a Wojciechem Żakowskim o konfuzję (z vadium 14 grzywien per medium parti et Judicio oraz 2 niedziele za kłodką; podpisy krzyżami: Stanisław Sidacz +, Woyciech Żakowski +).",
        "kwoty_i_podatki": "Vadium 28 grzywien (14 św. Annie, 7 stronie, 7 Sądowi); vadium 14 grzywien",
        "transkrypcja": (
            "26.\n"
            "...Okuniem z drugiej strony stała się ugoda w niżej opisany sposob iż pomienieni Mężowie powadziwszy się z sobą a poniekąd y pobiwszy za które słowa na siebie wywoływane y pobicie przy Urzędzie publice przeprosili się. Ciż zaś sobie sami nie dowierzając między sobą zakładają grzywien dwie Czternascie in quantum by się na potym ważył też słowa wywoływać albo się bić z której kolwiek strony wyżey wyrażoney y więzienia za kłodką tydzień siedzieć które grzywny mają się obrócić do ołtarza Swiętej Anny grzywien 14 stronie grzywien 7 Sądowi grzywien 7 na co się podpisujemy swemi rękami:\n"
            "Mikołay Okun krzyż kładę + , Adam Sołoniak +\n"
            "Sub Eodem Actu\n"
            "Między Sławetnym Stanisławem Sidaczem Burmistrzem z jednej a między Uczciwym Woyciechem Żakowskim z drugiej strony stała się ugoda w niżej opisany sposob iż pomieniony Woyciech Żakowski zkonfundowawszy słowy pomienionego Stanisława Sidacza za którą konfuzyą ludźmi godnemi zagodził y wszelką satisfactiom uczynił jednak na dalszy czas zakłada się vadium in quantum by strona stronie miała na potym słowy nieuczciwemi lżyć lub w oczy lub przed ludźmi ta strona ma dać grzywien dwie 14 per medium parti et Judicio y więzienia za kłodką niedziel dwie siedzieć na co jako pisać nieumiejętni swemi rękami znaki krzyża świętego położyli:\n"
            "Stanisław Sidacz + , Woyciech Żakowski +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "57",
        "pagina": "pag. 26v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Morel (protestant); Maciej Latosiewicz (pozwany); "
            "Kissiel Lewkowicz (Żyd, obywatel kraśnicki, obdukowany); Stanisław Kiniaka [Stanisław Kaniaka?] (świadek); Baczek z Rzeczycy (pozwany); "
            "Matyasz Fruga (zbywca niwki); Pinkwas Dawidowicz (nieboszczyk); Pinkwasowa Dawidowiczowa (wdowa, nabywczyni)"
        ),
        "kategoria": "Protestacja / Obdukcja / Intromisja",
        "opis_sprawy": "Trzy wpisy z października 1738 r.: 1) protestacja Jana Morela przeciw Maciejowi Latosiewiczowi o wyzywanie od 'Nanka' i 'psa' oraz zelżenie żony i siostry; 2) obdukcja Kissiela Lewkowicza o wyrwanie włosów z brody po lewej stronie — świadek Stanisław Kiniaka potwierdza uderzenie kijem do krwi przez Baczka z Rzeczycy; 3) początek intromisji do niwki Janczarkowskiej na Górach (między Grymuzińską a Solecką) ustąpionej przez Matyasza Frugę Pinkwasowej Dawidowiczowej za 60 zł długu po nieboszczyku Pinkwasie Dawidowiczu (dokończenie na pag. 27).",
        "kwoty_i_podatki": "60 zł długu na niwce Janczarkowskiej na Górach",
        "transkrypcja": (
            "26v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Sancti Francisci Confessoris pxa 1738\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Morel Solennie się z wielkim żalem protestował przeciw Uczciwemu Maciejowi Latosiewiczowi który protestantowi zadał żeś ty nie iest Morelem ale Nanek o które przezwisko był już Sąd teraz powtórnie tenże pomieniony Maciey Latosiewicz powtórzył y na protestanta wywoływał żebyś ty był po podławiu szczekał gdybyśmy byli nie uważali na żonę twoją a siostrę naszą y to protestantowi mówił a żeby po testimonium do Urzędu jechał na koszta jego na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Beati Joannis Cantij pxa 1738vo Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Kissiel Lewkowicz Obywatel Kraśnicki prezentował włosy wydarte z brody na lewej stronie swey y świadectwo postawił Uczciwego Stanisława Kiniakę który widział że człowiek Baczek z Rzeczycy pomienionego Kissiela raz kijem uderzył y to zeznał że temuże Kissielowi krew z gęby szła.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ipso Festo Sanctae Ursulae Virginis Proxima 1738 Anno\n"
            "Intromissya Niwki Janczarkowskiej na Przedmieściu Gorach leżącej między miedzami z jednej Grymuzińskiej niwki z drugiej strony Soleckiej niwki którą niwkę ztargował był kupnym sposobem Uczciwy Matyasz Fruga u Starozakonnego Nieboszczyka Pinkwasa Dawidowicza za Złotych 60 którą summę miał odrabiać. A że zaś tey summy nie mógł odrobić y owszem w większy dług wpadł więc tey niwki dobrowolnie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "58",
        "pagina": "pag. 27",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Matyasz Fruga (zbywca / dłużnik); Pinkwasowa Dawidowiczowa (wdowa, intromitowana); "
            "Andrzej Zdybiowicz (burmistrz); Mikołaj Grzymek (ławnik); Adam Sołoniak (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski); "
            "Stefan Sawicz (podpisujący dekret)"
        ),
        "kategoria": "Intromisja / Kopia dekretu",
        "opis_sprawy": "Trzy wpisy z października 1738 r.: 1) dokończenie intromisji niwki Janczarkowskiej dla Pinkwasowej Dawidowiczowej w obecności burmistrza Andrzeja Zdybiowicza, ławników Mikołaja Grzymka i Adama Sołoniaka, pisarza Andrzeja Sadowskiego i sługi miejskiego Andrzeja Gawlika; 2) kopia dekretu Pinkwasowej Wdowy z Frugą (całkowity dług 80 zł 18 gr za żyto i 13 zł 18 gr za 3 spusty gorzałki; po oddaniu niwki za 60 zł pozostałe 20 zł 18 gr do spłaty w 4 ratach przez pół roku; podpis: Stefan Sawicz, 3 X 1738 r.); 3) nagłówek aktu z wigilii św. Szymona i Judy 1738 r. (ciąg dalszy na pag. 27v).",
        "kwoty_i_podatki": "80 zł 18 gr długu (60 zł niwka + 20 zł 18 gr w 4 ratach; 13 zł 18 gr za gorzałkę)",
        "transkrypcja": (
            "27.\n"
            "...ustępuie pomieniony Matyasz Fruga Starozakonnej Pinkwasowej Dawidowiczowej którey to niwki pomienionej Pinkwasowej Dawidowiczowej wolno będzie jako swojej własnej dać przedać darować y na swój pożytek jaki będzie chciała obracać. Na którey Intromissyi byli Sławetni Mężowie Andrzey Zdybiowicz Burmistrz, Mikołay Grzymek, Adam Sołoniak Ławnicy, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali co iest do Akt Ninieyszych zapisano.\n"
            "Kopia Dekretu Pinkwasowej Wdowy:\n"
            "W sprawie Pinkwasowej Wdowy ukrabi... z Frugą porachowawszy z krótką deliberacyą stron obudwoch do siebie pretensye mając wysłuchawszy pokazało się że Fruga został winien Pinkwasowej Zło: 80 gr 18 tak za żyto resztę jako też za trzy spusty gorzałki Zło: 13 gr 18 na dopłacenie niwki. Więc że pomieniony Fruga nie mając sposobu do wypłacenia pomienionych Zło: 80 gr 18 sądownie dobrowolnie w Złotych Sześcidziesiąt pomienioney niwki Pinkwasowej ustępuie już tedy Zło: 20 gr 18 powinien będzie Pinkwasowej czteroma ratami to iest przez pół roku cztery raty mają się ciągnąć za którym cały Magistrat przyrzeka że wypłaci y ręczy się co Dekretu tego mocą stwierdza się. Datt. d. 3 8bris 1738 Ano.\n"
            "Stefan Sawicz M. P.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi in Vigilia Sanctorum Simonis et Jude Apostolorum Proxima 1738vo Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "59",
        "pagina": "pag. 27v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Morel (instygator / protestant); Maciej Tokarz (quondam cechmistrz, świadek); "
            "Maciej Latosiewicz (pozwany); Franciszek Potokowicz (mediator)"
        ),
        "kategoria": "Inkwizycja / Protestacja cechowa",
        "opis_sprawy": "Dwa wpisy z przełomu października i listopada 1738 r.: 1) inkwizycja na instancję Jana Morela — świadek Maciej Tokarz (dawny cechmistrz) zeznaje o sporze Morela z Maciejem Latosiewiczem o rzucanie czapki przed cechmistrzem; 2) powtórna protestacja Jana Morela przeciw Maciejowi Latosiewiczowi o odrzucenie mediacji Franciszka Potokowicza i publiczne lżenie w gospodzie ('gdybyśmy chcieli, to by w ławicy nie był ani cechmistrzem').",
        "kwoty_i_podatki": "Spór w cechu",
        "transkrypcja": (
            "27v\n"
            "Na Instancyą Sławetnego Jana Morela wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetny Maciey Tokarz quondam Cechmistrz sub bona conscientia zeznał żem to słyszał co mówił Jan Morel do Macieia Latosiewicza żeś nie powinien czapki rzucać przed Cechmistrzem godzien byś za to w gębę wziąć na co mu odpowiedział Latosiewicz że mnie jeszcze boli policzek com pięć razy wziął od Was na co mu Jan Morel odpowiedział albom ci nie uczynił zadosyć między niemi było więcey słow ale nie pamiętam jakie były.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi in Vigilia Omnium Sanctorum Proxima 1738 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Morel Solennie się powtórnie protestował przeciw Uczciwemu Maciejowi Latosiewiczowi iż on posławszy Sławetnego Franciszka Potokowicza do Protestanta ażeby się protestant z pomienionym Maciejem y bratem jego przeprosili y to wczora kiedy w dom protestanta przyszedł na co protestant odpowiedział że ja do ugody do nich nie póydę ale kiedy oni chcą niechay przyjdą do mnie z ludźmi, z któremi słowami Potokowicz przyszedłszy do Latosiewiczow a oni mówili przed Potokowiczem na Protestanta że gdybyśmy chcieli to by w Ławicy nie był ani Cechmistrzem jako iest w Dekrecie dawnym opisane ani starszego miejsca ażeby w cechu nie miał od warsztatu abdankowany ażeby rzemiosła nie robił na gospodzie z Urzędem czystym aby nie siedział które słowa wyżey wyrażone protestantowi opowiedział na gospodzie słowy głośnemi Potokowicz co to wszystko protestant godnemi ludźmi oświadczył y tego protestant żąda ażeby to mógł mieć dokazane od pomienionych Latosiewiczow."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "60",
        "pagina": "pag. 28",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Marcinowa Kępina (obdukowana); Augustyn Piotrowczyk (oskarżony); Wojciech Piotrowczyk (oskarżony); "
            "Jan Morel (instygator / aktor); Marcinowa Marczewiczowa (wdowa, świadek); Maciej Latosiewicz (pozwany)"
        ),
        "kategoria": "Obdukcja / Inkwizycja / Dekret cechowy",
        "opis_sprawy": "Trzy wpisy z listopada 1738 r.: 1) obdukcja Marcinowej Kępiny (podbite lewe oko, rana na paznokieć, opuchła lewa łopatka) dokonana przez delegowanych z urzędu — oskarża Augustyna i Wojciecha Piotrowczyków; 2) zeznanie świadka wdowy Marcinowej Marczewiczowej o rozmowie na winiarni z siostrą Latosiewiczową w sprawie kawałka materii czerwonej; 3) początek dekretu w sprawie Jana Morela przeciw Maciejowi Latosiewiczowi o poswary w cechu (dokończenie na pag. 28v).",
        "kwoty_i_podatki": "Spór w cechu",
        "transkrypcja": (
            "28.\n"
            "Sub Eodem Actu\n"
            "Obductio Uczciwej Marcinowej Kępiny na której affektacyą kondescendowali z Urzędu deputowani gdyż obducentka nie mogła przyjść którzy pod przysięgą na Urząd swój widzieli takowe razy: oko lewe podbite sinie y krwią zaszłe na nosie rana na paznokieć przyschła, do mnie siostra łopatka lewa napuchła y na głowę dużo utyskuje y na wszystko ciało że zbita któremu pobiciu daie winę Uczciwym Augustynowi y Woyciechowi Piotrowczykom.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Jana Morela wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwa Marcinowa Marczewiczowa tacto pectore zeznała iż ja będąc na ten czas wdową a w komorze na ten czas rabiała przyszła do mnie siostra Latosiewiczow y zawołała mnie z sobą do winiarni z którą poszedłszy y pokazała mi kawałek materyi z kwiatami czerwonemi z adamaszku y pytała mnie jeżeli nie będzie sznurowki z tego kawałka tom jej odpowiedziała to się nie zda na sznurowkę bo to grube rzeczy y ruszaj zaraz na komorę tego nie wiem gdzie ten kawałek podziała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Janem Morelem Aktorem Sprawy a Pozwanym Uczciwym Maciejem Latosiewiczem ato ratione poswaru wprzód w cechu który się stawał z okazyi pozwanego że czapkę bił czyli rzucał przed starszym y młodszym cechmistrzem za które rzucanie obraził się jako młodszy cechmistrz mówiąc na gospodzie do pozwanego żebyś za to rzucanie godzien był wziąć w gębę jako się z Inkwizycyi pokazało że to mówił pozwanemu na które słowa pozwany Aktorowi odpowiedział że mnie jeszcze boli policzek com wziął razow pięć od ciebie. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyą przesłuchawszy lubo Aktor o to..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "61",
        "pagina": "pag. 28v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jan Morel (aktor); Maciej Latosiewicz (pozwany); "
            "Jan Jazdryk [Jan Jędrzejek?] (aktor); Andrzej Zdybiowicz (pozwany); Matyjasz Wilczek (wspomniany); "
            "Nawtol Leyzorowicz (Żyd, aktor); Michał Grymuza (pozwany)"
        ),
        "kategoria": "Dekret cechowy / Dekret dylacyjny / Dług",
        "opis_sprawy": "Trzy wpisy z listopada 1738 r.: 1) dokończenie wyroku Jan Morel vs Maciej Latosiewicz (nakaz funta wosku do cechu, grzywny Sądowi, dnia więzienia, obopólnych przeprosin oraz vadium 10 grzywien i 2 niedziel za kłodką z zakazem wyzywania od 'Nanka' lub 'Maćkowskiego'); 2) sprawa Jana Jazdryka przeciw Andrzejowi Zdybiowiczowi o padłą szkapę pod przewodnikiem, którą Matyjasz Wilczek zaprowadził na cmentarz w Wilkołazie (dylacja do środy na stawienie Wilczka); 3) początek sprawy Nawtola Leyzorowicza przeciw Michałowi Grymuzie o 12 zł 15 gr za pszenicę (dokończenie na pag. 29).",
        "kwoty_i_podatki": "Funt wosku, 1 grzywna Sądowi, vadium 10 grzywien; 12 zł 15 gr za pszenicę",
        "transkrypcja": (
            "28v\n"
            "...protestował się że mu pozwany Nanka zadał co się w Inkwizycyi nie pokazało y pozwana strona tych słow neguie mówiąc że tych słow nie mówił. Jednak Sąd w tym winnym czyni pozwanego że się z niego okazyia wszczęła do tego poswaru że nie iest posłusznym Cechmistrzom a druga że dawne rzeczy Aktorowi wspomniał za co już Aktor za to pokutował. Za które wspominanie y nieposłuszeństwo Cechmistrzom Sąd nakazuie aby dał pozwany Aktorowi za koszta prawne y omieszkania także za nieposłuszeństwo y postpozycyą Cechmistrzow wosku funt jeden, Sądowi grzywnę jednę, więzienia ma zasiąść dzień jeden da Bog w przyszły wtorek z którego nie ma schodzić póko nie grzywna według Dekretu naznaczonego nie uspokoi po wyjściu z więzienia mają się obopolnie strony przeprosić przy godnych ludziach. Vadium między stronami zakłada się pod grzywnami dziesięcią y więzienia niedziel dwie siedzieć za kłodką która by strona na stronę miała na potym wywoływać tak Aktorowa na pozwanego złodzieystwo ani przezwisko Maćkowskie, jak y pozwana strona na Aktora Nankostwo lub na syna jego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Jazdrykiem Aktorem a Pozwanym Sławetnym Andrzejem Zdybiowiczem ato ratione szkapy wziętej Aktorowi pod przewodnika która szkapa padła ponieważ Aktor ma taki dokument z świadectwa że Uczciwy Matyjasz Wilczek będąc na ten czas za przewodnika na tey szkapie y jako by miał uciec na cmentarz między sztachety w Wilkołazie a szkapę porzucił przez które ucieczenie ta szkapa przepadła. Sąd nakazuie aby świadectwo stawił dał dylacyi do środy blisko przyszłej nazwany ma stanąć oraz y Matyjasz Wilczek bez pozwow pod temi terminami.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Nawtolem Leyzorowiczem Aktorem sprawy a Pozwanym Sławetnym Michałem Grymuzą ato ratione przyznanych Złotych 12 y gr 15 które został pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "62",
        "pagina": "pag. 29",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Nawtol Leyzorowicz (Żyd, aktor); Michał Grymuza (pozwany); "
            "Wojciech Michotek (pozwany); Jan Morel (aktor); Józef Latosiewicz (pozwany)"
        ),
        "kategoria": "Dekrety (długi i zniewaga)",
        "opis_sprawy": "Trzy wpisy z listopada 1738 r.: 1) dokończenie sprawy Nawtola Leyzorowicza vs Michał Grymuza (spłata 12 zł 15 gr w 3 ratach po 4 zł 5 gr na św. Marcin, Trzech Króli i Nawrócenie św. Pawła 1739 r.); 2) sprawa Nawtola Leyzorowicza przeciw Wojciechowi Michotkowi o 20 zł 15 gr długu i 3-letnią prowizję (pozwany przyznaje 10 zł i spłacone 42 zł — dylacja do środy na obrachunek z rejestru); 3) początek sprawy Jana Morela przeciw Józefowi Latosiewiczowi o ponowienie dawnej publiki (ciąg dalszy na pag. 29v).",
        "kwoty_i_podatki": "12 zł 15 gr (3 x 4 zł 5 gr); 20 zł 15 gr długu (spłacone 42 zł)",
        "transkrypcja": (
            "29.\n"
            "...Aktorowi do pszenice. Sąd między Stronami uznawszy sprawę nakazuie pozwanemu aby na trzy raty pomieniony dług oddał po Złotych Cztery po gr 5 pierwsza nazajutrz po św. Marcinie, 2ga nazajutrz po Swiętych Trzech Krolach, trzecia rata po Nawróceniu Sw. Pawła w Roku da Bog przyszłym 1739 które raty mają być oddawane bez żadney kłótni y prawnych terminow.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Nawtolem Leyzorowiczem Aktorem a Pozwanym Uczciwym Woyciechem Michotkiem ato ratione długu pożyczanego u Aktora iż ponieważ Aktor pretenduie sobie uporwanego Złotych 20 y gr 15 y do tego od tych Zło: 20 y gr 15 za trzy lata prowizyą a pozwany tego neguie y nie przyznaje tylko Zło: 10 wymawiając się żem ja u niego długu nie zaciągał przez jeden rok tylko raz Zło: 24 a drugi raz Zło: 6 a na tom mu wypłacił Zło: 42 y nie przyznaje prowizyi tylko Zło: 10. W tey sprawie dało się dylacyi do środy blisko przyszłej aby strony wzięły sobie ludzi przy których z regestru aby się porachowali y z gotowym rachunkiem przyszli do Sądu gdyż Sąd nie może teraz mieć żadnego dokumentu pewnego ponieważ sobie nie przyznają.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Diem Commemorationis Omnium Fidelium Proxima 1738 Anno\n"
            "W sprawie y Akcyi między Sławetnym Janem Morelem Aktorem sprawy a Pozwanym Sławetnym Józefem Latosiewiczem ato ratione ponowienia dawnej publiki y zadania sobie nieuczciwych rze-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "63",
        "pagina": "pag. 29v",
        "data_rok": "1738 (wzm. 1734)",
        "osoby_i_podmioty": (
            "Jan Morel (aktor); Józef Latosiewicz (pozwany); Maciej Latosiewicz (brat Józefa); "
            "Franciszek Potokowicz (ukaranym mediator)"
        ),
        "kategoria": "Dekret (mediacja i ugoda)",
        "opis_sprawy": "Dwa wpisy z listopada 1738 r.: 1) dokończenie wyroku w sprawie Jana Morela przeciw braciom Józefowi i Maciejowi Latosiewiczom (powołanie dekretu z soboty po św. Janie Chrzcicielu 1734 r.; ukaranie Franciszka Potokowicza 2 grzywnami Sądowi i dniem więzienia za zaognienie sporu podczas mediacji; przeprosiny stron przy vadium 4 grzywien); 2) nagłówek sprawy Szauła Wigdorowicza (ciąg dalszy na pag. 30).",
        "kwoty_i_podatki": "2 grzywny Sądowi (F. Potokowicz), vadium 4 grzywny",
        "transkrypcja": (
            "29v\n"
            "...czy o której publice y zadania między stronami był Dekret Sub Actu in Crastino post Festum Sancti Joannis Baptistae Proxima 1734to Anno które ponowienie stało się nie z strony Aktorowey ani Pozwaney ale z Sławetnego Franciszka Potokowicza który zamiast Medyacyi między Sław. Janem Morelem y Sławetnym Józefem y Uczciwym Maciejem Latosiewiczami bracią rodzonemi do większey kłótni y mieszki tenże pomieniony Potokowicz przyprowadził gdyż przed pomienionym Janem Morelem Aktorem sprawy słow dużo szkodzących Aktorowi popowiadał do których się pozwany nie zna. Z których słow słyszenia od Potokowicza do niecierpliwości przyprowadził że Aktora dawne rzeczy po pasamony ponawia. Sąd między Stronami sprawę wyrozumiawszy y tak wielkie zawzięcia się jeden na drugiego przez nie dotrzymanie dekretu słow niektórych od Pozwanego których pomieniony Potokowicz nie powinien był wymawiać ile będąc ławnikiem a do tego bliskim krewnym stronom obiema tak Aktorowej jak y Pozwanej za które nie dotrzymanie dekretu y poburzeniu stron nakazuie Sąd Potokowiczowi aby dał Sądowi grzywien dwie y więzienia dzień aby siedział. Stronom zaś obiema Sąd powtórnym Dekretem nakazuie ażeby więcey tych kłótni między sobą nie wszczynali ani jeden drugiemu honoru nie ujmował gdyż Sąd obudwom stronom podcciwość przyznaje. A in quantum by zaś na potym która strona ważyła się ponowić ta strona ma być czterema grzywnami karana y więzienia dzień per medium parti et Judicio. Po przeczytanym Dekrecie mają się strony obiedwie przy Urzędzie przeprosić koszta między stronami wszystkie prawne umarzają się. Tym Dekretem strony obiedwie kontentowały się y same strony o to prosiły y że grzywny na dzieci zakładają gdyby mieli na siebie wywoływać albo wspominać publiki rodzicow swych.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Diem Commemorationis Omnium Fidelium Proxima 1738 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "64",
        "pagina": "pag. 30",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szauł Wigdorowicz (Żyd, aktor); Bartłomiej Zdyb (pozwany); Marcin Zdyb (pozwany); "
            "Józefowa Zdybiowa (bratowa, pozwana); Józef Zdyb (nieboszczyk)"
        ),
        "kategoria": "Dekret o dług spadkowy",
        "opis_sprawy": "Sprawa Starozakonnego Szauła Wigdorowicza przeciw Bartłomiejowi i Marcinowi Zdybom oraz bratowej ich Józefowej Zdybiowej o 20 zł na pogrzeb ojca Zdybów i 7 zł 15 gr za trunek (razem 27 zł 15 gr, z potrąceniach po żonie i testamencie nieboszczyka Józefa Zdyba pozostało 13 zł 10 gr + 2 zł 5 gr za trunek + 12 zł prowizji za 3 lata = 32 zł 15 gr; Marcin Zdyb ma spłacić 22 zł z trzeciej części niwki, a Józefowa Zdybiowa 10 zł 15 gr w dwóch ratach po św. Marcinie 1738 r. i po Trzech Królach 1739 r. — ciąg dalszy na pag. 30v).",
        "kwoty_i_podatki": "32 zł 15 gr (Marcin Zdyb 22 zł, Józefowa Zdybiowa 10 zł 15 gr)",
        "transkrypcja": (
            "30.\n"
            "W sprawie y Akcyi między Starozakonnym Szaułem Wigdorowiczem Aktorem sprawy a Pozwanemi Uczciwemi Bartłomiejem y Marcinem Zdybiami y Józefową Zdybiową bratową pomienionych Zdybiow ato ratione długu Złotych Dwudziestu gotowemi pieniędzmi wziętych na pogrzeb ojca nieboszczyka tychże Zdybiow y trunku za Złotych Siedm y gr 15 facit długu wszystkiego 27 zł gr 15 y trumnę na ten dług wziął Aktor od Bartłomieja Zdybia Złotych 10 y gr 27 z 1 które Aktor lubo przyznaje że moja żona odebrała za trunek Zło: 4/15 a resztę w prowizyi. Item wziął Aktor żyta półkorca za który złoty jeden y gr 10 facit odebranego długu Zło: 11 y gr 27 resztat jeszcze długu branego pieniędzmi Złotych 13 y gr 10. Za trunek zaś Złotych siedm y gr 5 jako w testamencie nieb: Józefa Zdybia przyznano. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby ten dług wypłacić aktorowi Marcin Zdyb y Józefowa Zdybiowa to iest Zło: 13 y gr 10 za trunek Zło 2 gr 5 od tych Zło: 13 przysądza Sąd prowizyi za trzy lata Złotych Dwanascie którego czyni y z prowizyą długu wszystkiego Zło: 32 y gr 15 który mają oddawać ratami to iest Marcin Zdyb Złotych 22 a to za trzecią część niwki która się została na nieb: Józefa brata tychże Zdybiow do której części nie mają się interessować tak Bartosz Zdyb jako y Józefowa Zdybiowa ale jey mocen będzie zażywać czasy wiecznemi. Józefowa Zdybiowa Aktorowi ma oddać Złotych 10 gr 15 którey summy mają wypłacić dwiema ratami po połowie pierwsza rata nazajutrz po Swiętym Marcinie w Roku Ninieyszym 1738 a drugą po SSS Trzech Krolach nazajutrz w Roku 1739..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "65",
        "pagina": "pag. 30v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Szauł Wigdorowicz (Żyd, aktor); Józefowa Zdybiowa (pozwana); Józef Zdyb (nieboszczyk); Bartłomiej Zdyb (pozwany); Marcin Zdyb (pozwany); "
            "Paweł Żychowski [Paweł Zychowski?] (instygator / obdukowany); Antoni Szulciński (instygator); "
            "Jakub Latosiewicz (ze wsi Pasieki, świadek); Jan Boguta (gospodarz); Kacper Chabel (oskarżony)"
        ),
        "kategoria": "Dekret / Inkwizycja / Obdukcja",
        "opis_sprawy": "Cztery wpisy z listopada 1738 r.: 1) dokończenie wyroku dla Szauła Wigdorowicza (zabezpieczenie Józefowej Zdybiowej przed pretensjami Bartłomieja i Marcina Zdybów); 2) inkwizycja na instancję Pawła Żychowskiego i Antoniego Szulcińskiego — świadek pracowity Jakub Latosiewicz ze wsi Pasieki zeznaje o napaści Kacpra Chabla w gospodzie u Jana Boguty; 3) obdukcja Pawła Żychowskiego (zbita skóra na dłoni prawej kamieniem — oskarża Kacpra Chabla); 4) nagłówek aktu z poniedziałku po św. Stanisławie Kostce 1738 r. (ciąg dalszy na pag. 31).",
        "kwoty_i_podatki": "Dług pogrzebowy i pobicie",
        "transkrypcja": (
            "30v\n"
            "...których zaś dwunascie które są zaciągnione na pogrzeb nieboszczyka Józefa Zdybia te mają być zapisane na ćwierci pola y pobudynkach do której ćwierci nie mają interessować Bartosz y Marcin Zdybiowie ani sukcessorowie ich ponieważ Józefowa Zdybiowa ma wielkie pretensye do tey ćwierci co wypłacała z swego wnioskowa a do tego że jey mąż nieboszczyk testamentem zapisał czasy wiecznemi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sancti Martini Episcopi pxa 1738\n"
            "Na Instancyą Uczciwego Pawła Żychowskiego y Antoniego Szulcińskiego wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Pracowity Jakub Latosiewicz ze wsi Pasieki zeznał iż przyszedłem na gospodę k Janowi Bogucie zastałem się już hałasujących Kacpra Chabla z Pawłem Żychowskim y Szulcińskim tom widział że Kacper Chabel co fun to uderzył w głowę Szulcińskiego y mówił do niego psie... kto cię prosił o to abyś pożyczył siedmiu szelągow y tom widział że Pawła Żychowskiego pochwyciwszy powalił na łóżko y na łóżku dusił że ledwo skreczała którey się rzuciłem wyrwałem ją z pod niego a w tym się do sieni wyprowadzili y tam się bili alem za niemi nie wychodził tegom nie widział co się działo.\n"
            "Sub Eodem Actu\n"
            "Taż pomieniona Żychowska prezentowała raz na dłoni prawey z skóry zbity kamieniem któremu zbiciu daie winę Kacprowi Chablowi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sancti Stanislai Kostka pxa 1738 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "66",
        "pagina": "pag. 31",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Jakubowa Bielecka (młynarka grzebienna, protestantka / aktorka); Kazimierz Tokarczyk (pozwany / instygator); "
            "Mikołaj Biegay (świadek)"
        ),
        "kategoria": "Protestacja / Dekret dylacyjny / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z listopada 1738 r.: 1) protestacja młynarki grzebiennej Jakubowej Bieleckiej przeciw Kazimierzowi Tokarczykowi o pobicie kijem w głowę i pięścią za ucho w gospodzie aż spadła pod ławę; 2) dylacja w sprawie Jakubowej Bieleckiej przeciw Kazimierzowi Tokarczykowi do piątku na stawienie świadków; 3) początek inkwizycji na instancję Kazimierza Tokarczyka — zeznanie Mikołaja Biegaja (ciąg dalszy na pag. 31v).",
        "kwoty_i_podatki": "Spór o pobicie w gospodzie",
        "transkrypcja": (
            "31.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Jakubowa Bielecka Młynarka Grzebienna z wielkim żalem Solennie się protestowała przeciw Uczciwemu Kazimierzowi Tokarczykowi który zapomniawszy bojaźni Bożey y miłości bliźniego na gospodzie co tylko prawie protestantka wlazła kijem w głowę raz na rogu głowy lewey strony który guz sini y krwią zaszły y pięściami po za ucho bił aż protestantka pod ławę wlazła upadła ledwo co nie zemdlała na co protestantka ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sancti Stanislai Kostka pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwą Jakubową Bielecką Aktorką a Pozwanym Uczciwym Kazimierzem Tokarczykiem ato ratione pobicia Aktorki na gospodzie w tey sprawie daie się dylacyi do Piątku blisko przyszłego aby strony świadectwo stawiły y bez pozwow pod terminami strona pozwana aby stawała.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sancti Stanislai Kostka pxa 1738 Anno\n"
            "Na Instancyą Uczciwego Kazimierza Tokarczyka wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetny Mikołay Biegay sub bona conscientia zeznał iż siedząc na gospodzie z Jędrzejem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "67",
        "pagina": "pag. 31v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Biegay (świadek); Jakubowa Bielecka (młynarka); Kazimierz Tokarczyk (instygator); "
            "Maciej Latosiewicz (protestant); Leybuś Łyżkowicz (Żyd, pozwany); Jan Morel (towarzysz protestanta)"
        ),
        "kategoria": "Inkwizycja / Protestacja",
        "opis_sprawy": "Dwa wpisy z listopada 1738 r.: 1) dokończenie zeznań Mikołaja Biegaja o kłótni młynarki z Kazimierzem Tokarczykiem i wzajemnym pobiciu w gospodzie; 2) początek protestacji Macieja Latosiewicza przeciw Leybusiowi Łyżkowiczowi o podrapanie lewego policzka do krwi podczas sporu o kwaterkę gorzałki (z udziałem Jana Morela — ciąg dalszy na pag. 32).",
        "kwoty_i_podatki": "Spór o kwaterkę gorzałki",
        "transkrypcja": (
            "31v\n"
            "...tom słyszał że mówiła młynarka do Kazimierza Tokarczyka że iest w jednym miejscu 4 w drugim miejscu 3 a w trzecim miejscu 2 czego z początku nie mogłem wyrozumieć o czym sobie mówili y wymawiali to jey Kazimierz mówił że mi tego nie dowiedziesz a ona odpowiadała że ci w sumie y bracia dowiedzą w tym jey rzekł że ci dam świadome a ona rzekła day albo jako ja ci dam to wlazła pod ławę w tym się Kazimierz do niej porwał y fuknął zawiódł się że ją chciał uderzyć ale się rękami zasłaniała a potym sobie upatrzywszy młynarka uderzyła czyli w gębę czyli w szyję jako prędko go uderzyła tak zaraz skoczywszy rapsię mi kij z ręku wyrwał y uderzył w głowę potym darła się do niego chcąc go bić on ją od siebie pchnął aż upadła na izbę potym się porywał do drewna y do kobryten ale jej już nie bił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Catharinae Virginis et Martiris pxa 1738vo Anno\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Latosiewicz Solennie się z wielkim żalem protestował y swe razy krwawe prezentował które otrzymał od Starozakonnego Leybusia Łyżkowicza na lewym policzku drapow dwa do krwi zdrapanych które to drapy z tey okazyi dostały się protestantowi iż protestant dnia wczorayszego przyszedłszy z Sławetnym Janem Morelem y kazał dać kwaterkę gorzałki za którą co instanti nie zapłacił ale żona protestantowa za tę gorzałkę zapłaciła dziś dnia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "68",
        "pagina": "pag. 32",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Maciej Latosiewicz (protestant); Leybuś Łyżkowicz (Żyd, pozwany); "
            "Maciej Kosykowski [Maciej Kołykowski?] (aktor); Piotr Potokowicz (pozwany); "
            "Wojciech Woirowski (ze wsi Granadyor, sprzedawca)"
        ),
        "kategoria": "Protestacja / Dekret o dług / Rezygnacja",
        "opis_sprawy": "Trzy wpisy z przełomu listopada i grudnia 1738 r.: 1) dokończenie protestacji Macieja Latosiewicza przeciw Leybusiowi Łyżkowiczowi (wyzwiska o pieniądze z pogorzeliska); 2) wyrok w sprawie Macieja Kosykowskiego przeciw Piotrowi Potokowiczowi o 8 zł pożyczki (oddano 2 tynfy; sąd nakazuje zwrot 6 zł 22 gr po Niepokalanym Poczęciu NMP); 3) początek donacji ogródka z sadkiem quondam Boroniowski przez Wojciecha Woirowskiego ze wsi Granadyor (dokończenie na pag. 32v).",
        "kwoty_i_podatki": "8 zł pożyczki (nakaz 6 zł 22 gr po 2 tynfach)",
        "transkrypcja": (
            "32.\n"
            "...przyszedłszy protestant kazał sobie dać kwartę piwa aż się Leybuś Łyżkowicz upomina za kwaterkę gorzałki co protestant wiedząc dobrze o tym że zapłaciła małżonka jego. Między niemi o tęż gorzałkę stał się hałas słowo od słowa aż się tym wymówił Leybuś żeś ty złodziej y pogorzeliskowe pieniądze rozkradał.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Festum Sancti Andreae Apostoli pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Kosykowskim Aktorem sprawy a Pozwanym Sławetnym Piotrem Potokowiczem ato ratione pożyczanych pieniędzy Zło: 8 które wziął pożyczanym sposobem pozwany od Aktora na które Zło 8 pozwany dał Aktorowi tynfow dwa. Aktor powiada że mi pozwany dał jednego tynfa w prowizyi a pozwany powiada żem dał in rationem kapitału. Sąd między Stronami sprawę wyrozumiawszy nakazuie pozwanemu aby Aktorowi oddał Złotych szesc y gr 22 po Nayswiętszey Swięcie Niepokalanego Poczęcia Matki Nayswiętszey nazajutrz do tynfa jednego co wziął Aktor a drugiego tynfa Sąd przyznaje za prowizyą.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sancti Nicolai Episcopi pxa 1738 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Pan Woyciech Woirowski z wsi Granadyor J.W. JMci Pana Ordynata Dobrodzieja naszego mając swój będąc sukcessorem naybliższym pomieniony Pan Woyciech Woirowski do ogródka y z sadkiem nazwanego quondam Boroniowski a że zaś teraz ogródek pomieniony przedała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "69",
        "pagina": "pag. 32v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Woirowski (darczyńca); Zofia Woirowska (siostra z Lublina); Stanisław Kidacki (obdarowany); "
            "Jakub Bielecki (młynarz grzebienny, aktor z żoną); Jakubowa Bielecka (aktorka); Kazimierz Tokarczyk (pozwany)"
        ),
        "kategoria": "Donacja / Dekret",
        "opis_sprawy": "Dwa wpisy z grudnia 1738 r.: 1) dokończenie donacji ogródka z sadkiem Boroniowskiego przez Wojciecha Woirowskiego (w imieniu własnym i siostry Zofii w Lublinie) na rzecz Stanisława Kidackiego (podpis: W. Woirowski); 2) wyrok w sprawie młynarza grzebiennego Jakuba Bieleckiego z małżonką przeciw Kazimierzowi Tokarczykowi o pobicie aktorki (ponieważ aktorka pierwsza uderzyła, a pozwany uderzył ją kijem w głowę — nakaz 2 grzywien dla aktorki, 2 dni więzienia, przeprosin i wykopania młodej śliwy).",
        "kwoty_i_podatki": "2 grzywny kary i wykopanie śliwy młodej",
        "transkrypcja": (
            "32v\n"
            "...siostra rodzona tegoż Pana Woirowskiego przy którym przedaniu nie był. Więc teraz odebrawszy swoię część z tegoż ogródka Sławetnemu Stanisławowi Kidackiemu Donacyą czyni y wiecznemi czasy kwituie pomienionego Stanisława Kidackiego y jego sukcessorow imieniem swym y siostry swey Zofii która iest w Lublinie na którey kwitacyi swą ręką własną podpisał się:\n"
            "W. Woirowski\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sancti Nicolai Episcopi pxa 1738 Anno\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Bieleckim Młynarzem Grzebiennym y Małżonką jego Aktorami a Pozwanym Uczciwym Kazimierzem Tokarczykiem ato ratione pobicia Aktorki na gospodzie jako Aktorka ten raz sini y krwią zaszły w Urzędzie pokazała od którego razu y uderzenia Aktorka utyskuje że nie słyszy. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyą przesłuchawszy lubo się w Inkwizycyi pokazało że pierwej uderzyła Aktorka pozwanego ręką czyli w kark czyli w głowę jednakże okazyą był pozwany do tego uderzenia gdyż ją w głowę chciał bić a ona się ręką zasłaniała za to zaś uderzenie kijem w głowę Aktorki nakazuie Sąd pozwanemu aby dał Aktorkce za koszt prawny y cierpliwość grzywien dwie y więzienia dwa dni aby siedział z którego wyniść nie ma póko Aktorkę nie uspokoi po wyjściu z więzienia ma Aktorkę z sąsiadami przeprosić o żerdzi zaś y o wykopanie śliwiny młodej na sobie Aktor wziął Urząd dla uznania y informacyi lepszej ponieważ żadnego dokumentu z świadectwa Sąd pojąć nie mógł."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "70",
        "pagina": "pag. 33",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Rubinowa (wdowa, Żydówka z Bychawy); "
            "Stanisław Janczyk [Stanisław Jańczyk?] (protestant); Jan Boguta (pozwany); "
            "Andrzej Zdybiowicz (świadek); Benedykt Strzatkowski (świadek)"
        ),
        "kategoria": "Kwitacja / Protestacja / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z grudnia 1738 r.: 1) kwitacja Niewiernej Rubinowej wdowy obywatelki bychawskiej z odebrania w Urzędzie Kraśnickim skradzionych jej w Bychawie spódnic i obrusów od złodziei (z podpisem po hebrajsku); 2) protestacja Stanisława Janczyka przeciw Janowi Bogucie o uderzenie w gębę i targanie za czuprynę; 3) zeznania świadków Andrzeja Zdybiowicza i Benedykta Strzatkowskiego potwierdzające pobicie Janczyka przez Jana Bogutę.",
        "kwoty_i_podatki": "Zwrot skradzionych rzeczy do Bychawy",
        "transkrypcja": (
            "33.\n"
            "Sub Eodem Actu\n"
            "Niżej na podpisie wyrażona Niewierna Rubinowa Wdowa Obywatelka Bychawska zeznaję tym skryptem moim iż ja będąc skradzioną to iest ukradziano mi było mętlik spódnic koszulę y obrusów które rzeczy odebrano od złodziejow w mieście Kraśniku do Urzędu Kraśnickiego po które rzeczy za daniem mi znać do Bychawy z brydzem przybywszy do Kraśnika jako swoje własne rzeczy odebrałam z którego odebrania kwituję Urząd Kraśnicki y na to się podpisuję:\n"
            "[Podpis hebrajski]\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Thomae Apostoli 1738\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Janczyk Solennie z wielkim żalem protestował przeciw Uczciwemu Janowi Bogucie który zapomniawszy bojaźni Bożey y miłości bliźniego protestanta niewinnie bez dania okazyi w gębę uderzył kilka razy y za czuprynę targał y słowy nieuczciwemi zbeształ y błotem zapił świnarze na co protestant ma świadectwo.\n"
            "1mus Testis Sławetny Andrzey Zdybiowicz zeznał iż widziałem że Jan Boguta bił w gębę Stanisława Janczyka za czuprynę targał y słowy nieuczciwemi beształ ty włoko skurwysynu zrupiaństwo y co mu mogła ślina do gęby przynieść to wołał na niego która się akcyia wszczęła że Jan Boguta mówił do niego na coś ty na moy baran nastąpił.\n"
            "2dus Testis Sławetny Benedykt Strzatkowski similiter recognovit."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "71",
        "pagina": "pag. 33v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Szloma Herszkowicz (Żyd, obywatel kraśnicki, zeznający); Stanisław Kilianek (ojciec chłopców); "
            "Winiarz z Popkowic (wspomniany); Stolnikowa z Popkowic (W. IMć Pani); Szczupacki (wspomniany); Arendarz kraśnicki (wspomniany)"
        ),
        "kategoria": "Otwarcie roku 1739 / Zeznanie o słód",
        "opis_sprawy": "Otwarcie roku 1739 (Novus Annus 1739, środa po Trzech Królach): zeznanie Niewiernego Szlomy Herszkowicza obywatela kraśnickiego o spotkaniu w młynie w Popkowicach (zwanym Spaceniak?) dwóch synów Stanisława Kilianka mielących w dwóch workach słód gorzałczany, mimo że chłopcy tłumaczyli, iż mielą na chleb, co widział winiarz W. IMci Pani Stolnikowej z Popkowic oraz pan Szczupacki.",
        "kwoty_i_podatki": "Spór o mełcie słodu poza Kraśnikiem",
        "transkrypcja": (
            "33v\n"
            "NOVUS ANNUS 1739\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum SSS Trium Regum 1739 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Szloma Herszkowicz Obywatel Kraśnicki takowe słowa zeznał iż będąc w Popkowicach przyjechawszy do młyna który się nazywa Spaceniate tam zastałem mielących słód gorzałczany dwoch synow Stanisława Kilianka we dwoch workach jeden prosty a drugi drelichowy y pytałem jak co wy mielecie za słód a oni odpowiedzieli że my wieźli do młyna na pytel y to zboże wpadło w rzekę y zamaczało się potym go ociec na piec wsuł y zrosło się, y w tym przyszedł winiarz do młyna W. IMci Paniey Stolnikowey z Popkowic y pytał się młynarz tego winiarza choć wino magister czy się dobrze miele ten słód na co odpowiedział winiarz że się dobrze miele gdyż lepiej kiedy się grubiej miele gdyż do zacieru lepiej, y dla lica wziąwszy tego słodu na próbę z kosza nazajutrz napadłszy tego winiarza wiozącego słód W. IMci Pani Stolnikowej y rzekłem do niego Piotrze powiedz ty mnie co ci chłopcy mełli a on mi odpowiedział że słód gorzałczany. Nawed y Pan Szczupacki widział kiedy ten słód mełli gdyż powiedział żeby wiedział Arendarz o tym słodzie to by dał innego zboża na chleb gdyż oni ciż chłopcy przede mną powiedzieli że ten słód na chleb mielą."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "72",
        "pagina": "pag. 34",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Augustyn Piotrowczyk (zeznający / pozwany); Stanisław Kilianek (zeznający / pozwany); "
            "Icek (Żyd, arendarz kraśnicki, protestant); "
            "Leybuś Chaimowicz (Żyd, aktor); Kazimierzowa Tokarczykowa (pozwana)"
        ),
        "kategoria": "Zeznania / Protestacja arendarza / Dekret dylacyjny",
        "opis_sprawy": "Trzy wpisy ze stycznia 1739 r.: 1) zeznanie Augustyna Piotrowczyka i Stanisława Kilianka, że zmełli w młynie popkowskim trzy ćwierci słodu na własną potrzebę domową (a nie na gorzałkę) i oddali go do Księżej Winiarni, skąd go odebrali; 2) protestacja Starozakonnego Icka arendarza kraśnickiego przeciw Augustynowi Piotrowczykowi i Stanisławowi Kiliankowi o mełcie słodu poza miastem bez wiedzy arendy; 3) początek sprawy Leybusia Chaimowicza przeciw Kazimierzowej Tokarczykowej o 12 zł długu (ciąg dalszy na pag. 34v).",
        "kwoty_i_podatki": "3 ćwierci słodu; 12 zł długu",
        "transkrypcja": (
            "34.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Augustyn Piotrowczyk y Stanisław Kilianek którzy mając wolność w tym się extenuowali że my słodu trzy ćwierci zmełli słodu aleśmy go nie mełli na żaden szynk tylko na naszą potrzebę domową w tymże młynie popkowskim jako wyżey iest opisano, y to przyznali ciż pomienieni że ten słód dali do Księżej Winiarni y już go nazad odebrali do siebie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Icek Arendarz Kraśnicki protestował się przeciw Uczciwym Augustynowi Piotrowczykowi y Stanisławowi Kiliankowi o mełcie słodu w Popkowskim młynie bez arendarskiej wiadomości y o to się protestował że się wymówił Stanisław Kilianek że to my kiedy kolwiek wam zapłacimy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Epiphaniam 1739\n"
            "W sprawie y Akcyi między Starozakonnym Leybusiem Chaimowiczem Aktorem a Pozwaną Uczciwą Kaźmierzową Tokarczykową ato ratione Złotych Dwunastu pożyczanym sposobem które pozwany mąż wziął którego teraz nie masz u Aktora te Złotych 12 pozwany mąż dał Aktorowi pieniędzmi Złoty jeden, półkorca pszenice y półkorca jęczmienia y z nim po kilka razy furę jeździł czego wszystkiego Aktor neguie że nic nie wziął ani z nim pozwany nie jeździł. Sąd między Stronami sprawę wyrozumiawszy nie mając..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "73",
        "pagina": "pag. 34v",
        "data_rok": "1739 (wzm. 1733)",
        "osoby_i_podmioty": (
            "Leybuś Chaimowicz (Żyd, aktor); Kazimierzowa Tokarczykowa (pozwana); "
            "Zysko Jarosławski [Zysko Garbaty] (Żyd, wierzyciel); Jan Kępa (dłużnik); Wilczyński (nieboszczyk)"
        ),
        "kategoria": "Dekret dylacyjny / Rozliczenie długu wojennego z 1733 r.",
        "opis_sprawy": "Dwa wpisy ze stycznia 1739 r.: 1) dokończenie dylacji w sprawie Leybusia Chaimowicza przeciw Kazimierzowej Tokarczykowej (odłożone do powrotu męża, najdalej do św. Jana Chrzciciela, z natychmiastową spłatą 6 zł); 2) rozliczenie Starozakonnego Zyska Jarosławskiego Garbatego z Janem Kępą o dług zaciągnięty w 1733 r. na pospolitą potrzebę dla granadierów (2 czerwone złote = 30 zł, z których 3 korce jęczmienia od nieboszczyka Wilczyńskiego; Urząd nakazuje Kępie spłacić 15 zł w dwóch ratach po 7 zł 15 gr, a pozostałe 15 zł potrącić ze składek miejskich).",
        "kwoty_i_podatki": "6 zł natychmiast (+ 6 zł z prowizją); 30 zł z 1733 r. dla granadierów (15 zł Kępa w 2 ratach po 7 zł 15 gr, 15 zł ze składek)",
        "transkrypcja": (
            "34v\n"
            "...Sąd dokumentu pewnego a do tego że męża nie masz. Więc Sąd do pewnego czasu tę sprawę odkłada do przyjazdu męża pozwanej, jednakże Sąd nakazuie aby tym czasem pozwana oddała Aktorowi po przyszłej blisko Niedzieli Złotych Sześć bez żadnej dylacyi y prawnych terminow drugie zaś Złotych Sześć y prowizyą za lat siedm powinna będzie pozwana oddać in quantum by nie przyjechał mąż naydalej około Swiętego Jana Chrzciciela to Sąd inny nastąpi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Pauli 1mi Eremitae proxima 1739 Anno\n"
            "Przed tenże Urząd będąc przywołanym Niewiernym Zysku Jarosławskiego Garbatego u którego wziął pożyczanym sposobem Uczciwy Jan Kępa na pospolitą potrzebę dla granadierow czerwonych złotych dwoch w Roku 1733 które do tych czas nie oddane są Złotych 30 a w części Złotych wziął tenże Zysko Jarosławskiego trzy korce jęczmienia od nieboszczyka Wilczyńskiego. Więc Urząd mając uwagę na pomienionego Jana Kępę lubo iest dekretem W. JMci Pana Kommissarza osądzonym ażeby ze Złotych 30 temuż Zyskowi Jarosławskiego oddał jako był zaciągnął ale widząc jego podupadłość Urząd nakazuie temuż Janowi Kępie ażeby oddał Złotych 15 na dwie raty po Złotych 7 y gr 15 pierwsza rata po Nawróceniu Sw. Pawła Swiętego nazajutrz druga rata po Urzędowskim Jarmarku na Wstępny Tydzień te zaś Złotych piętnascie które się Żydowi będą w składkach potrącać do tąd póko nie wynidzie na Złotych 15 drugie zaś Złotych 15 Urząd deklaruie z naypierwszey składki oddać temuż Żydowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "74",
        "pagina": "pag. 35",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (oddający depozyt); Wojciech Klenowicz [Wojciech Kleniewski?] (zmarły?); "
            "Jan Majowski (notariusz, brat cioteczny W. Klenowicza); "
            "Bartłomiej Zdyb (protestant z córką); Krzysztof Grzymek (pozwany); Kaweyna (siostra K. Grzymka, pozwana)"
        ),
        "kategoria": "Depozyt szlachecki / Protestacja",
        "opis_sprawy": "Trzy wpisy ze stycznia–lutego 1739 r.: 1) prezentacja i odbiór rzeczy pozostałych po Panu Wojciechu Klenowiczu (kulbaka ze skórzaną poduszką w worze, dwie poduszeczki pierzem natkane, strzemiona, popręgi, podogonne) złożonych u Stanisława Kilianka, które odebrał jego brat cioteczny Jan Majowski (podpis: J. J. Majowski Notarius mpp); 2) protestacja Bartłomieja Zdyba z córką przeciw Krzysztofowi Grzymkowi i siostrze jego Kaweynej o pobicie w gospodzie i zakrwawiony fartuch; 3) nagłówek aktu z poniedziałku przed Popielcem 1739 r. (ciąg dalszy na pag. 35v).",
        "kwoty_i_podatki": "Zwrot depozytu (kulbaka z oporządzeniem)",
        "transkrypcja": (
            "35.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 6ta post Festum Sanctae Agnetis V. et M. pxa 1739 Anno\n"
            "Przed tymże Urzędem Uczciwy Stanisław Kilianek prezentował rzeczy u niego pozostałe Pana Woyciecha Klenowicza to iest kulbakę primario z poduszką skórzaną w worze, dwie poduszeczek do sypiania pierzem natkanych, kulbakę zaś ze wszystkiem co się należy olstry z strzemionami, popręgami, podogoniem y tortugiem do poduszki które to kulbakę ze wszystkiem odebrał Pan Jan Majowski brat cioteczny rodzony pomienionego Pana Woyciecha Klenowicza z którego odebrania kwituie pomienionego Stanisława Kilianka na co swą ręką własną podpisał się:\n"
            "J. J. Majowski Notarius mpp\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum S. Agathae Virginis Proxima 1739no Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Solennie się Uczciwy Bartłomiej Zdyb Solennie się z wielkim żalem protestował z córką swoją którzy bez dania okazyi na gospodzie Uczciwy Krzysztof Grzymek rozczepiwszy za włosy trzymał a siostra jego Kaweyna pięściami w głowę y w twarz biła y zkrwawiła krew protestantka prezentowała z nosa na fartuchu który był gęsto zkrwawiony o które zkrwawienie y bicie protestanci mają świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Cinerum pxa 1739 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "75",
        "pagina": "pag. 35v",
        "data_rok": "1739",
        "osoby_i_podmioty": (
            "Stanisławowa Rządkowska (wdowa, protestantka); Krzysztof Grzymek (pozwany); "
            "Antoni Latosiewicz (protestant / instygator); Marcinowa Ćwiekowa (pozwana); Józefowa Godowska (wspomniana); "
            "Michał Sołoniak (świadek)"
        ),
        "kategoria": "Protestacje / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z lutego 1739 r.: 1) protestacja wdowy Stanisławowej Rządkowskiej przeciw Krzysztofowi Grzymkowi o pobicie pięściami w głowę i rozdrapanie nosa oraz wargi w nocy, gdy broniła swojej córki; 2) protestacja Antoniego Latosiewicza przeciw Marcinowej Ćwiekowej o zadanie złodziejstwa nieboszczce jego żonie w sprawie obrusa, w którym chodziła jeszcze przed spaleniem miasta; 3) początek inkwizycji na instancję Antoniego Latosiewicza — zeznanie świadka Michała Sołoniaka (ciąg dalszy na pag. 36).",
        "kwoty_i_podatki": "Spór o kalumnię (obrus)",
        "transkrypcja": (
            "35v\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Stanisławowa Rządkowska wdowa Solennie się z wielkim żalem protestowała przeciw Uczciwemu Krzysztofowi Grzymkowi który zapomniawszy bojaźni Bożey y miłości bliźniego protestantkę rozczepiwszy pięściami w głowę bił y nos zdrapany na lewej stronie y warga wierzchnia oto lewe podbite y zasiniałe które pobicie protestantki z tey okazyi że będąc podpitym pomieniony Krzysztof Grzymek dziewczynę jey własną bił w nocy ona słysząc krzyk y płacz swey córki którą chciała bronić y protestantkę zbił y podrapał.\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd osobiście stanąwszy Uczciwy Antoni Latosiewicz z wielkim żalem protestował się przeciw Sław. Józefowej Godowskiej [przekreślone] Uczciwej Marcinowej Ćwiekowej o zadanie złodzieystwa matce żony nieboszczki protestantowej ratione obrusa z którego obrusa mówiła naypierwej Godowska pomieniona Marcinowa Ćwiekowa obducta do którego obrusa protestant nie zna się aby był kradzionym ale go kupił na jarmarku a to się działo jeszcze przed pogorzeliskiem miasta y w tym obrusie chodziła żona nieboszczka protestantowa na co ma świadkow jako obliczowała pomieniona Marcinowa Ćwiekowa przy tychże świadkach.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Quadragesimalem pxa 1739\n"
            "Na Instancyą Uczciwego Antoniego Latosiewicza wysłuchana iest Inkwizycyia:\n"
            "1mus Testis Uczciwy Michał Sołoniak tacto pectore zeznał..."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part2 + records_part3
with open("/home/ubuntu/workspace/Gen/main_data_j31_part3.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#75) do main_data_j31_part3.json")
