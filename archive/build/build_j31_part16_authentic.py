#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 16 Jednostki 31 (skany 376-400 z 497, pag. 183v-195v, rok 1744, wzm. 1745).
Łączy rekordy Partii 1-15 (#1-#375) z nowymi rekordami (#376-#400) do main_data_j31_part16.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part15.json", "r", encoding="utf-8") as f:
    part15 = json.load(f)

records_part16 = [
    {
        "nr_skanu": "376",
        "pagina": "pag. 183v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (Uczciwy, strona komplanacji); Maryanna Bartoszkówna [Piasecka] (małżonka Augustyna); "
            "Jan Garczyński (Uczciwy, strona komplanacji); Gertruda Garczyńska (małżonka Jana); "
            "Sebastian Bartoszek (nieboszczyk, pierwszy mąż Gertrudy); "
            "Mikołaj Biegaj (komplanator); Kazimierz Zdyb [Łysak?] (komplanator); Jan Czelej (komplanator); Bartłomiej Rzadkowski (komplanator)"
        ),
        "kategoria": "Dokończenie komplanacji o ćwierć Bartoszkowską na Rzeczycy",
        "opis_sprawy": (
            "Dokończenie komplanacji między Augustynem i Maryanną Piaseckimi a Janem i Gertrudą Garczyńskimi o ćwierć pola Bartoszkowską (wzm. czasy cesarskiej ruiny i ciężkich podatków). Komplanatorowie (Mikołaj Biegaj +, Kazimierz Zdyb [Łysak?] +, Jan Czelej +, Bartłomiej Rzadkowski +) orzekli, że Garczyńscy mają dać Piaseckim 40 zł po Przewodniej Niedzieli i oddać ćwierć do wysiewania."
        ),
        "kwoty_i_podatki": "40 zł (dla Piaseckich)",
        "transkrypcja": (
            "183v\n"
            "chleba kawałka dorabiali się y na teyże ćwierci biedowali się a na ten czas cesarskiey ruiny będące podatki ciężkie y prowianty z sobą musieli wypłacać... Teraz tedy o tenże grunt pomienionego Augustyna Piaseckiego małżonka upomina się iako sukcesorka po swych rodzicach y o sukcesyą po bracie swoim rodzonym... Ciż tedy komplanatorowie niżey wyrażeni... uważaiąc przeszłe opłakane na gruntach czasy... orzekli aby iim dali Garczyńscy małżonkowie złotych czterdzieści po Przewodniey Niedzieli nazaiutrz po którym odebraniu teyże summy na kwitacyi... nie maią się iuż więcey interessować ani do gruntu ani do budynków. Na którey komplanacyi pomienieni komplanatorowie iako pisać nieumieiętni swemi rękami znaki krzyża świętego położyli: Mikołay Biegay +, Kazimierz Zdyb +, Jan Czeley +, Bartłomiey Rzadkowski +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "377",
        "pagina": "pag. 184",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wawrzyniec Pefsoniak (Uczciwy, protestant / pozwany); Adam Pefsoniak (Sławetny, pozwany / reprotestant); "
            "Małżonka Adama Pefsoniaka (bijąca z mężem); Michał Pefsoniak (wzm. o chałupie); "
            "Augustyn Piasecki (instancja); Jan Garczyński (instancja)"
        ),
        "kategoria": "Protestacja i reprotestacja braci Pefsoniaków / Początek taksy chałupy Bartoszkowskiej",
        "opis_sprawy": (
            "1) Feria Quarta ante Dominicam Paschae [1 IV] 1744: Protestacja Uczciwego Wawrzyńca Pefsoniaka przeciw Sławetnemu Adamowi Pefsoniakowi o pobicie w domu przy oddawaniu długu 16 gr (wraz z żoną Adama bili go po palcach laską). "
            "2) Reprotestacja Sławetnego Adama Pefsoniaka przeciw Wawrzyńcowi Pefsoniakowi o zelżenie żony i pobicie przed chałupą Michała Pefsoniaka. "
            "3) Feria Quarta ante Festum Sancti Adalberti [22 IV] 1744: Początek taksy chałupy i stodoły na instancję Augustyna Piaseckiego i Jana Garczyńskiego."
        ),
        "kwoty_i_podatki": "16 gr (dług); żołnierz z egzekucyi",
        "transkrypcja": (
            "184\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Dominicam Paschae proxima Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Wawrzyniec Pefsoniak z wielkim żalem protestował się przeciw Sławetnemu Adamowi Pefsoniakowi który przyszedłszy do domu protestanta zadłużnego któren mu winien był gr 16 o który dłużek exekucyą mu stawiał żołnierza, tedy ten dług oddaiący protestanta oboie z żoną swoią za czuprynę wodzili y bili y na palce dwa protestanta zbili... w które palce laską pomieniony Adam Pefsoniak uderzył y słowami srogie z żoną zbesztali...\n"
            "Sub eodem Actu\n"
            "Reprotestatio Sławetnego Adama Pefsoniaka przeciw Uczciwemu Wawrzyńcowi Pefsoniakowi który przyniosłszy groszy 16 które winien był potym oddawszy począł małżonkę reprotestantową słowami besztać y chłopaństwo... wyszedłszy reprotestant na dwór za nim za dworze reprotestanta za czuprynę uchwycił y przewrócił aż przed Michała Pefsoniaka chałupę...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Adalberti Episcopi pta Anno Dni 1744.\n"
            "Na instancyą Augustyna Piaseckiego y Jana Garczyńskiego obydwóch zaproszeni Uczciwi niżey na podpisach wyrażeni na taxę chałupy y stodoły..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "378",
        "pagina": "pag. 184v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (strona); Jan Garczyński (strona); "
            "Mikołaj Biegaj (taksator); Wojciech Wilczyński (taksator); "
            "Augustyn Piotrowczyk (taksator); Stanisław Kilianek (taksator); Jan Czelej (taksator); Marcin Zdyb (taksator); "
            "Józef Saulowicz (Niewierny, manifestant); Żona Józefa Saulowicza (manifestantka); Córka Józefa Saulowicza (manifestantka); "
            "Berkowa córka Szymonowa (Niewierna, pozwana)"
        ),
        "kategoria": "Taksa chałupy i stodoły Bartoszkowskiej / Manifestacja Józefa Saulowicza o zdarte korale",
        "opis_sprawy": (
            "1) Dokończenie taksy chałupy (50 zł ze stołem, ławami i szafą) i stodoły (35 zł) na ćwierci Bartoszkowskiej przez taksatorów: Mikołaja Biegaja +, Wojciecha Wilczyńskiego +, Augustyna Piotrowczyka +, Stanisława Kilianka +, Jana Czeleja +, Marcina Zdyba +; zgoda stron (Augustyn Piasecki +, Jan Garczyński +). "
            "2) Die Sabbathi ipso Festo Sancti Marci Evangelistae [25 IV] 1744: Początek manifestacji Niewiernego Józefa Saulowicza z żoną i córką przeciw Niewiernej Berkowej córce Szymonowej o wydarcie z szyi córki sznura korali z dukatem i 3 nici pereł."
        ),
        "kwoty_i_podatki": "50 zł (chałupa) + 35 zł (stodoła)",
        "transkrypcja": (
            "184v\n"
            "na ćwierci Bartoszkowskiey stoiącey którą chałupę y stodołę ciż ludzie otaxowali to iest samę chałupę z stołem ławami y szafą co iest tylko świdrem przybitego złotych pięćdziesiąt, stodołę o iednym zapolu y komorą złotych trzydzieści pięć, na którey taksie... kładli znaki krzyża świętego z strony Augustyna Piaseckiego: Mikołay Biegay +, Woyciech Wilczyński +; z strony Jana Garczyńskiego byli Augustyn Piotrowczyk +, Stanisław Kilianek +, ciż pomienieni przybrali do siebie do tey taxy Jana Czeleia + y Marcina Zdyba +. Ciż pomienieni Augustyn Piasecki y małżonka swoią y Jan Garczyński tąże taxą kontentowali się y na to znaki krzyża świętego położyli: Augustyn Piasecki +, Jan Garczyński +.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi ipso Festo Sancti Marci Evangelistae proxima Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Józef Saulowicz y z żoną małżonką swoią y z córką swoią solennie się z wielkim żalem manifestowali przeciw Niewierney Berkowey córce Szymonowey iż ona zapomniawszy boiaźni Bożey y miłości bliźniego córce manifestantowey wydarła z ręki własney koralów nic iednę z wielkiemi koralami y z dukatem w którym trzy czerwone złote y drugą pomnieyszą nic koralów y trzy nici pereł drobnych z paciorkami przewłoczonemi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "379",
        "pagina": "pag. 185",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Józef Saulowicz (Niewierny, manifestant); Żona Józefa Saulowicza; Córka Józefa Saulowicza; "
            "Szymon Eliaszowicz (Niewierny, gospodarz domu / manifestant); Berkowa córka Szymonowa (pozwana); "
            "Jaś Baykowicz [Chaykowicz?] (Starozakonny, pozwany); Córka Szymona Eliaszowicza (poszkodowana)"
        ),
        "kategoria": "Dokończenie manifestacji Saulowicza / Manifestacja Szymona Eliaszowicza",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Józefa Saulowicza: w domu Szymona Eliaszowicza zabrano mu czapkę sobolczykową i pas czarny, a żonie i córce zdarto z szyi korale i perły za 12 czerwonych zł, zausznice za 3 czerwone zł i zawoje z rubinami i perłami, oraz potłuczono obie kobiety. "
            "2) Feria Secunda ante Dominicam Cantate [26 IV] 1744: Początek manifestacji Starozakonnego Szymona Eliaszowicza przeciw Starozakonnemu Jasiowi Baykowiczowi [Chaykowiczowi?] o najście domu w nocy i porwanie się do córki."
        ),
        "kwoty_i_podatki": "12 czerwonych zł (korale i perły), 3 czerwone zł (zausznice)",
        "transkrypcja": (
            "185\n"
            "w tym manifestant y z żoną swoią poszli do domu Szymona Eliaszowicza w dobry sposób upominaiący się o te korale y perły, zamiast oddania manifestantom większy hałas zrobili gdyż manifestantowi wzięli czapkę sobolczykową y pas nowy czarny... manifestantce z szyi korale zdarli y zausznice oddzieraiąc ucho lewe przedarli, za które korale manifestant krom koralnych korali y pereł dał czerwonych złotych dwanaście y za zausznice trzy czerwone złote, także córce zawóy z głowy zdarli z rubinami y z perłami y zausznice obiedwie... manifestantowi włosy z głowy nadarli które prezentował y pięściami bili... Tak manifestantka prezentowała bok prawy napuchły także y córka manifestantki na boki y płaczem żaliła się...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Dominicam Cantate proxima Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Szymon Eliaszowicz solennie manifestował się przeciw Starozakonnemu Jasiowi Baykowiczowi który przyszedłszy w dom manifestanta w dzień piątkowy w nocy y zaraz skoczywszy do córki manifestanta uchwycił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "380",
        "pagina": "pag. 185v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Szymon Eliaszowicz (manifestant); Córka Szymona Eliaszowicza; Jaś Baykowicz [Chaykowicz?] (pozwany); "
            "Szymon Szankiewicz (Sławetny, Wójt Kraśnicki); Szymon Marszałek (Sławetny, Deputat); Mikołaj Grzymek (Sławetny, Ławnik); "
            "Augustyn Piasecki (Uczciwy, aktor); Małżonka Augustyna Piaseckiego (aktorka); "
            "Jan Garczyński (Uczciwy, pozwany); Małżonka Jana Garczyńskiego (pozwana)"
        ),
        "kategoria": "Dokończenie manifestacji Eliaszowicza / Dekret Piaseckiego vs Garczyński",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Szymona Eliaszowicza: zerwanie 80 nici pereł i 2 dukatów z szyi córki; na gwałt przybiegli wójt Szymon Szankiewicz, deputat Szymon Marszałek i ławnik Mikołaj Grzymek. "
            "2) Dekret Uczciwego Augustyna Piaseckiego z małżonką przeciw Uczciwemu Janowi Garczyńskiemu z małżonką o ćwierć pola Bartoszkowską: sąd kasuje poprzednią komplanację i nakazuje aktorom zapłacić pozwanym za chałupę i stodołę (50 zł i 35 zł) oraz zostawia tymczasowe użytkowanie."
        ),
        "kwoty_i_podatki": "2 dukaty, 80 nici pereł; 50 zł (chałupa) + 35 zł (stodoła)",
        "transkrypcja": (
            "185v\n"
            "za perły z dukatem u szyi y oborwał obrywaiąc że mało iey nie zadusił... Córka zaś do niego mówiąc odday mi perły z dukatem... wydarty dukat z ręki a perły nie wiedzą gdzie się podziały, ieno z ośmiu nici ośmdziesiąt na ziemi pozbierali, przy bytności Sławetnych mężów Szymona Szankiewicza Wóyta Kraśnickiego, Szymona Marszałka Deputata y Mikołaia Grzymka Ławnika którzy na gwałt przybiegli rozumieiąc że gore y ciż sami mężowie rozgromili ten hałas...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piaseckim y małżonką iego aktorami a pozwanym Uczciwym Janem Garczyńskim y małżonką iego oto ratione ćwierci pola Bartoszkowskiey o którą się aktorowie upominaią... Sąd Oboyny tak wóytowski ławniczy iako y radziecki ninieyszym dekretem kassuie... y nakazuie ażeby aktorowie pozwanym dali za chałupę y co iest przybudowanego przy chałupie złotych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "381",
        "pagina": "pag. 186",
        "data_rok": "1744 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (aktor); Jan Garczyński (pozwany); "
            "Oszyia Moskowicz (Starozakonny, aktor); Balcer Racimirski (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie dekretu Piaseckiego vs Garczyński / Dekret Oszyi Moskowicza vs Balcer Racimirski",
        "opis_sprawy": (
            "1) Dokończenie dekretu Piaseckiego vs Garczyński: zapłata 50 zł za chałupę w 4 niedziele, rozbiórka stodoły przez pozwanych, połowa zasiewów w ogrodzie i na rzepnisku dla pozwanych, 15 zł aktorom (zgoda strony aktorowej). "
            "2) Dekret Starozakonnego Oszyi Moskowicza przeciw Uczciwemu Balcerowi Racimirskiemu o 56 zł za konie ze skryptu, 10 zł za korzec wymiaru i 8 zł gotówką = 74 zł (pozwany wykazał wożenie wody do warów piwa przez 5 lat oraz drogi do Chełma i Zamościa za 5 zł 16 gr): nakaz spłaty 45 zł na św. Franciszek i 20 zł na Trzech Króli 1745 r."
        ),
        "kwoty_i_podatki": "15 zł (dla Piaseckich); 74 zł (dług Racimirskiego: 56 zł + 10 zł + 8 zł), zasądzone 65 zł (45 zł + 20 zł)",
        "transkrypcja": (
            "186\n"
            "pięćdziesiąt które maią oddać za niedziel cztery, stodołę zaś Sąd nakazuie ażeby pozwani w tych niedzielach rozebrali y na swóy grunt przewieźli y chałupę ażeby na swym gruncie postawili. Po oddaniu pieniędzy maią pozwani z chałupy ustąpić. Aktorom zaś Sąd nakazuie ażeby pozwanym dali... na jęczmieniu zasianym w roku przeszłym na wiosnę y na warzywie... po połowie tak w ogrodzie iako y w polu na rzepnisku y na kapustniku... Złotych zaś 15 o które się aktorowie upominaią y przyrzuca ich pozwana te Sąd przysądza teyże pozwanej za dożywocie... Tym dekretem strona aktorowa kontentowała się.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Oszyią Moskowiczem Aktorem Sprawy a Pozwanym Uczciwym Balcerem Racimirskim oto ratione złotych 56 za konie iako karta opisana aktorowi od pozwanego dana tudzież przyznanych aktorowi od pozwanego za korzec wymiaru złotych 10 y gotowemi pieniędzmi wziętych złotych ośm co czyni wszystkiego długu zł 74. Na który dług pozwany pokazał swoie pretensye do aktora że woził wodę przez lat pięć do warów piwa co tydzień... Item dwie drogi iedną do Chełma a drugą do Zamościa... za zł 5 y gr 16... Sąd... nakazuie ażeby pozwany dwiema ratami oddał złotych czterdzieści pięć pierwsza rata na Święty Franciszek w roku ninieyszym zł 45..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "382",
        "pagina": "pag. 186v",
        "data_rok": "1744 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Oszyia Moskowicz (aktor); Balcer Racimirski (pozwany); "
            "Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego, manifestant); Franciszek Kościdło [Dościdło?] (Sławetny, pozwany); "
            "Stanisław Wójcik (Uczciwy, obdukcja); Michał Zdybsak [Łyssak?] (parobek Pawła Biegaja, obwiniony); Sebastian Chmielik (parobek Pawła Biegaja, obwiniony); Paweł Biegaj (gospodarz parobków); "
            "Marcin Ćwiek (Uczciwy, protestant); Jan Ćwiek (Uczciwy, protestant); Kazimierz Ćwiek (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret Moskowicza / Manifestacja deputata Szankiewicza / Obdukcja i protestacja o pobicie",
        "opis_sprawy": (
            "1) Dokończenie dekretu Oszyi Moskowicza vs Balcer Racimirski (druga rata 20 zł na Święto Trzech Króli 1745 r., strącenie 34 zł za pretensje pozwanego). "
            "2) Manifestacja Sławetnego Szymona Szankiewicza Deputata Najwyższych Sądów Trybunału Zamoyskiego przeciw Sławetnemu Franciszkowi Kościdle [Dościdle?] o pomówienie, że wyłupał kamienie w kamienicy. "
            "3) Feria Secunda post Dominicam Rogationum [11 V] 1744: Obdukcja Uczciwego Stanisława Wójcika pobitego przez Michała Zdybsaka [Łyssaka?] i Sebastiana Chmielika parobków Pawła Biegaja. "
            "4) Początek protestacji Uczciwych Marcina i Jana Ćwieków przeciw Uczciwemu Kazimierzowi Ćwiece o pobicie."
        ),
        "kwoty_i_podatki": "20 zł (druga rata w 1745 r.), 34 zł (strącenie)",
        "transkrypcja": (
            "186v\n"
            "drugie zaś zł 20 na Święto Trzech Królów w roku 1745, złotych zaś 34 Sąd strąca aktorowi za wszystkie pozwanego pretensye iako to drogi konia zimowanie wozu niezdanie y zboża wożenie do winiarni... ażeby punktualnie według rat naznaczonych pozwany aktorowi wypłacił...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Szymon Szankiewicz Deputat Naywyższych Sądów Trybunału Zam. z wielkim żalem manifestował się przeciw Sławetnemu Franciszkowi Kościdłowi iż go udał przed ludźmi że wyłupał manifestant... w kamienicy na co ma świadectwo...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Rogationum pta Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Stanisław Wóycik któren takowe razy pokazał: oko lewe podbite sinie y krwią zaszłe, twarz wszystka krwią zbroczona z drapania, na wierzchu głowy wyrwanego... na ramieniu raz stłuczony o dłoni szeroki, a drugi na chromy piędzie, y ku ziemi kolanami stłukli któremu pobiciu daie winę Michałowi Zdybsakowi y Sebastyanowi Chmielikowi parobkom Pawła Biegaja.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi Marcin y Jan Ćwiekowie protestowali się przeciw Uczciwemu Kazimierzowi Ćwiece który zapomniawszy boiaźni Bożey y miłości bliźniego protestantów pobił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "383",
        "pagina": "pag. 187",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Marcin Ćwiek (protestant); Jan Ćwiek (protestant); Kazimierz Ćwiek (pozwany); Żona Jana Ćwieka; "
            "Wojciech Wilczyński (Sławetny, aktor); Małżonka Wojciecha Wilczyńskiego (aktorka); Jan Kępa (Uczciwy, pozwany); "
            "Jan Jayczyk (Uczciwy, aktor); Jan Ragan [Kagan?] (Uczciwy, pozwany); Jędrzejowa Bogucina (nieboszczka, ciotka Ragana)"
        ),
        "kategoria": "Dylacja o sukcesję Wilczyńskich vs Kępa / Spór o ogród Rybakowski",
        "opis_sprawy": (
            "1) Dokończenie protestacji Marcina i Jana Ćwieków przeciw Kazimierzowi Ćwiece (targał za czuprynę i skopał żonę Jana Ćwieka). "
            "2) Feria Quarta ante Festum Sancti Stanislai [6 V] 1744: Dylacja w sprawie Sławetnego Wojciecha Wilczyńskiego z małżonką przeciw Uczciwemu Janowi Kępie o sukcesję gruntów, chałupy, stodoły i chlewów po rodzicach aktorów. "
            "3) Sprawa Uczciwego Jana Jayczyka przeciw Uczciwemu Janowi Raganowi [Kaganowi?] o ogród Rybakowski i łąkę za rzeką (pozwany utrzymuje, że ma go po matce i dał 10 zł ciotce swojej Jędrzejowej Bogucinej)."
        ),
        "kwoty_i_podatki": "10 zł (dla Jędrzejowej Bogucinej)",
        "transkrypcja": (
            "187\n"
            "godach razy powrozem zadał do tego Janowi Ćwiece z czupryny włosów natargał y żonie dał w głowę y nogą kopnął o co y powtóre protestowali się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Stanislai Episcopi pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Wilczyńskim y małżonką iego aktorami a pozwanym Uczciwym Janem Kępą oto ratione pozostałey sukcesyi po nieboszczykach rodzicach aktorów iako to gruntów chałupy stodoł chlewów y statków... Sąd między stronami daie dyllacyą do poniedziałku przyszłego ażeby pozwany swoie pretensye pokazał sprawiedliwe y replikę na te statki które popalił a w tym czasie maią wolne pozwolenie aktorowie urzędne do rozebrania kaplicy...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Jayczykiem Aktorem a Pozwanym Uczciwym Janem Raganem oto ratione ogroda Rybakowskiego y łąki za rzeką o któren ogród y łąkę aktor upomina się mówiąc że ia trzymam ćwierć pola naprzeciw tegoż ogroda do którey ćwierci nie mam ani ogroda ani łąki... A pozwany w niczem się do mnie nie przykładał... Pozwany zaś te słowa powiedział kiedy był pytany iakim sposobem ten ogród wezmie, że ia mam po matce moiey a drugie żem dał zł 10 ciotce moiey nieboszczce Jędrzeiowey Boguciney..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "384",
        "pagina": "pag. 187v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Jayczyk (aktor); Jan Ragan [Kagan?] (pozwany); Józef Kościński (nieboszczyk); Jędrzejowa Bogucina (nieboszczka); "
            "Marcin Ćwiek (Uczciwy, aktor); Jan Ćwiek (Uczciwy, aktor); Kazimierz Ćwiek (Uczciwy, pozwany); "
            "Marcin Ćwiek (nieboszczyk, testator)"
        ),
        "kategoria": "Dekret o ogród Rybakowski / Dylacja w sprawie braci Ćwieków",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jana Jayczyka przeciw Janowi Raganowi [Kaganowi?]: sąd nakazuje aktorowi oddać pozwanemu 20 zł (gdyż 10 zł dał nieboszczykowi Józefowi Kościńskiemu, a 10 zł nieboszczce Jędrzejowej Bogucinej), po czym pozwany nie ma się już interesować ogrodem ani łąką. "
            "2) Dylacja do poniedziałku w sprawie Uczciwych Marcina i Jana Ćwieków braci rodzonych przeciw Uczciwemu Kazimierzowi Ćwiece o pobicie i sukcesję ćwierci pola i pług z testamentu nieboszczyka Marcina Ćwieki (stawienie świadków testamentu)."
        ),
        "kwoty_i_podatki": "20 zł (zwrot Raganowi: 10 zł + 10 zł)",
        "transkrypcja": (
            "187v\n"
            "Sąd między stronami sprawy zważywszy y widząc krzywdę aktorowę że nie miawszy ogroda ani łąki do ćwierci a do tego że się pozwany przez tak wiele lat w niczym nie przykładał... iednak uważaiąc na upadek pozwanego nakazuie aktorowi ażeby oddał pozwanemu złotych 20 od aktu dzisieyszego za niedziel dwie po odebranych zł 20 nie ma się pozwany interessować do ogroda ani do łąki, ponieważ z inkwizycyi pokazało że na ten ogród dał był nieboszczykowi Józefowi Kościńskiemu zł 10 drugie zaś złotych 10 dał pozwany nieboszczce Jędrzeiowey Boguciney więc te złotych dwadzieścia wziętych powinny być oddane pozwanemu gdyż to nie wiecznemi czasy był przedany.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Marcinem y Janem Ćwiekami bracią rodzonemi aktorami a pozwanym Kazimierzem Ćwieką oto ratione pobicia aktorów których pozwany pobił y pokrwawił tudzież y o sukcesyą o ćwierć pola... o pług którą sukcesyą testamentem legował nieboszczyk Marcin Ćwieka przy ludziach, a nie iest zapisano. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby aktorowie stawili świadectwo o pobicie, pozwany zaś ma świadectwo stawić ażeby tych którzy byli przy tym testamencie... na przyszły poniedziałek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "385",
        "pagina": "pag. 188",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Antoni Zamoyski (Ordynat Zamoyski, Starosta Płoskirowski, wystawca pozwu); "
            "Szymon Eliaszowicz (Niewierny, obywatel kraśnicki, pozwany); Żona Szymona Eliaszowicza (pozwana); Córka Szymona Eliaszowicza (pozwana); Zięć Szymona Eliaszowicza (pozwany); "
            "Józefowa Saulowiczowa (Niewierna, obywatelka kraśnicka, aktorka); Córka Józefowej Saulowiczowej (poszkodowana)"
        ),
        "kategoria": "Oblata pozwów Ordynata Zamoyskiego do Sądów Komisarskich (Saulowiczowa vs Eliaszowicz)",
        "opis_sprawy": (
            "1) Pozew Tomasza Antoniego na Zamościu Ordynata Zamoyskiego z dnia 30 kwietnia 1744 r. (prezentowany przed Sądem Komisarskim *Sabbathi post Festum SS. Philippi et Jacobi [2 V] 1744*) przeciw Niewiernemu Szymonowi Eliaszowiczowi z żoną, córką i zięciem na instancję Niewiernej Józefowej Saulowiczowej o napaść pod nieobecność męża, wydarcie z rąk córki korali z dukatem, zausznic, pereł z rubinami oraz pobicie (termin na 6 maja w Zamku Zamoyskim). "
            "2) Początek drugiego pozwu Ordynata Zamoyskiego na instancję Szymona Eliaszowicza przeciw Niewiernemu Józefowi Saulowiczowi."
        ),
        "kwoty_i_podatki": "dukaty, korale, perły, rubiny (przedmiot sporu)",
        "transkrypcja": (
            "188\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Starosta Płoskirowski Woysk JKM y Łatcy Rzptey Pułkownik Tobie Niewiernemu Szymonowi Eliaszowiczowi Obywatelowi Kraśnickiemu y córkom twoim, wdowie y zameżney y tym wszystkim którzy tobie do pomocy byli iako to żona Abciowa z córką swoią Prusią z osoby y dóbr generaliter wszystkich iurisdykcyi moiey podległych powagą moią pańską przykazuję abyście przed Sąd móy Kommissarski Zamku Zamoyskiego na dzień szósty miesiąca maia w roku ninieyszym... bez wszelkich wymówek y dyllacyi osobiście y zawicie stawali. A to na instancyą Niewierney Józefowey Saulowiczowey żony obywatelki kraśnickiey aktorki sprawy o to że w niebytności męża swego córce aktorki korale z dukatem wzięli, mężowi aktorki... z szyi y od uszów zausznice obiedwie poobdzieraliście, także córce aktorki zawóy z głowy zdarłszy z perłami y rubinami wzięliście... Działo się w Kancellaryi Zamku Zamoyskiego die ultima mensis Aprilis Anno Dni 1744.\n"
            "Relacya tego pozwu iako y niżey opisanego są podane do Sądów Kommissarskich Zamku Zamoyskiego sub Actu Die Sabbathi post Festum Sanctorum Philippi et Jacobi Anno praesenti 1744.\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Starosta Płoskirowski Woysk JKM y Łatcy Rzeczypospolitey Pułkownik Niewiernemu Józefowi Saulowiczowi Obywatelowi Kraśnickiemu z osoby y dóbr generaliter wszystkich iurisdykcyi moiey pod-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "386",
        "pagina": "pag. 188v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Antoni Zamoyski (Ordynat); Józef Saulowicz (pozwany); Szymon Eliaszowicz (aktor); Córka Szymona Eliaszowicza (wdowa); "
            "Marcin Ćwiek (Uczciwy, aktor); Jan Ćwiek (Uczciwy, aktor); Kazimierz Ćwiek (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie pozwu Ordynata / Dekret Marcina i Jana Ćwieków vs Kazimierz Ćwiek",
        "opis_sprawy": (
            "1) Dokończenie pozwu Ordynata Zamoyskiego na instancję Szymona Eliaszowicza przeciw Józefowi Saulowiczowi o najście nocne i zerwanie z szyi wdowy córki aktorowej pereł z dukatem. "
            "2) Feria Secunda ante Festum Ascensionis [11 V] 1744: Dekret Uczciwych Marcina i Jana Ćwieków przeciw Uczciwemu Kazimierzowi Ćwiece o pobicie publiczne: 2 grzywny aktorom na koszta prawne, 1 grzywna sądowi, 2 dni więzienia i solenna deprekacja (sprawa o opłatę odłożona aż do stawienia świadectwa)."
        ),
        "kwoty_i_podatki": "2 grzywny (aktorom) + 1 grzywna (sądowi)",
        "transkrypcja": (
            "188v\n"
            "ległych powagą moią pańską przykazuję abyś przed Sąd móy Kommissarski Zamku Zamoyskiego na dzień siódmy miesiąca maia w roku ninieyszym... bez żadney wymówki ani dyllacyi osobiście y zawicie stanął. A to na instancyą Niewiernego Szymona Eliaszowicza Obywatela Kraśnickiego aktora sprawy który cię pozywa oto żeś dom iego naszedł nocnym sposobem y córce aktorowey perły z dukatem z szyi... Dat w Kancellaryi Zamku Zamoyskiego die ultima mensis Aprilis Anno Dni 1744.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Ascensionis in Caelum Christi Domini pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwemi Marcinem y Janem Ćwiekami aktorami a pozwanym Uczciwym Kazimierzem Ćwieką oto ratione pobicia aktorów iako ich obdukcya świadczy. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby dał aktorom za ich publikę y pobicie y za koszta prawne grzywien dwie, sądowi grzywnę iednę y więzienia dwa dni aby siedział a po wyściu z więzienia ażeby deprekacyą uczynił solenną przy Urzędzie, o opłatę zaś... Sąd odkłada sprawę do dalszego czasu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "387",
        "pagina": "pag. 189",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Maciej Latoszowicz (Sławetny, aktor); Paweł Biegaj (Uczciwy, pozwany); "
            "Stanisław Wolak (Uczciwy, poręczyciel); Piotr Rodzonek (Uczciwy, osadzony dłużnik); "
            "Andrzej Boguta (Uczciwy, wierzyciel); Kazimierz Ćwiek (skazany, poręczony)"
        ),
        "kategoria": "Dekret o przeoranie miedzy / Poręczenia Stanisława Wolaka",
        "opis_sprawy": (
            "1) Dekret Sławetnego Macieja Latoszowicza przeciw Uczciwemu Pawłowi Biegajowi o przeoranie miedzy na ćwierci Tyrawskiego (za lekkomyślność i bezprawie: 1 grzywna kosztów aktorowi, 2 grzywny sądowi, 2 dni więzienia i przeprosiny). "
            "2) Poręczenie Uczciwego Stanisława Wolaka za Uczciwego Piotra Rodzonka osadzonego w więzieniu za 8 zł długu wobec Andrzeja Boguty na niwce Wolakowskiej (obietnica oddania we czwartek po jarmarku, podpis krzyżem: Stanisław Wolak +). "
            "3) Poręczenie tegoż Stanisława Wolaka za Kazimierza Ćwiekę (zobowiązanie do zapłaty grzywien i deprekacji dnia jutrzejszego, podpis krzyżem)."
        ),
        "kwoty_i_podatki": "1 grzywna (aktorowi) + 2 grzywny (sądowi); 8 zł (dług Rodzonka)",
        "transkrypcja": (
            "189\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Macieiem Latoszowiczem Aktorem a Pozwanym Uczciwym Pawłem Biegaiem oto ratione pozeorania miedzy na ćwierci quondam nazwaney Tyrawskiego o które pozeoranie żalił się na pozwanego iż nieradziwszy się sądu ani urzędu lekkomyślnie postąpiwszy miedzę powyorywał. Sąd między stronami sprawy wyrozumiawszy nakazuie za lekkomyślność... ażeby dał pozwany za koszta grzywnę iednę y sądowi grzywien dwie y więzienia dwa dni ażeby siedział y aktora przeprosił.\n"
            "Sub eodem Actu\n"
            "Będąc z dekretu Urzędu Oboynego osadzonym w więzieniu Uczciwy Piotr Rodzonek za dług złotych ośm które się należy Uczciwemu Andrzeiowi Bogucie które był pożyczył na staie niwki Wolakowskiey więc za tegoż pomienionego Piotra ręczył Uczciwy Stanisław Wolak iako powinien będzie oddać we czwartek po iarmarku a in quantum by nie oddał to deklarował tenże pomieniony Stanisław Wolak za niego oddać te złotych ośm pomienionemu Andrzeiowi Bogucie na co krzyż położył: Stanisław Wolak +.\n"
            "Tenże pomieniony Stanisław Wolak ręczył za Kazimierza Ćwiekę iż według dekretu wyżey wyrażonego odda grzywny dnia iutrzeyszego tak stronie tak y sądowi y deprekacyą według sądu uczyni... krzyż położył +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "388",
        "pagina": "pag. 189v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Wilczyński (Sławetny, aktor); Małżonka Wojciecha Wilczyńskiego (aktorka); Ewa (siostra żony Wilczyńskiego, aktorka); "
            "Jan Kępa (Uczciwy, ojczym, pozwany); Tomasz Tokarz (nieboszczyk, ojciec); Agnieszka Tokarzowa (nieboszczka, matka); "
            "Kazimierz Tokarczyk (syn na żołnierce zaginiony)"
        ),
        "kategoria": "Dylacja i taksa majątku po Tomaszu Tokarzu i Agnieszce",
        "opis_sprawy": (
            "1) Feria Secunda ante Pentecostes [18 V] 1744: Dylacja do piątku w sprawie Sławetnego Wojciecha Wilczyńskiego z małżonką i Ewą siostrą jej przeciw Uczciwemu Janowi Kępie ojczymowi o budynki i grunty po nieboszczykach Tomaszu Tokarzu i Agnieszce (troje dzieci zostało przy nim, czwarte na żołnierce zaginęło; nakaz taksy przez po dwóch-trzech ludzi). "
            "2) Taksa gruntów i budynków po Tomaszu Tokarzu i Agnieszce: ćwierć Siedziana (60 zł), Tokarowska (20 zł), Smokowska (50 zł), chałupa z komorami i sienią (60 zł), stodoła (30 zł), dwa chlewy i komora (30 zł) — razem 250 zł."
        ),
        "kwoty_i_podatki": "60 zł + 20 zł + 50 zł (grunty); 60 zł + 30 zł + 30 zł (budynki) = 250 zł",
        "transkrypcja": (
            "189v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Pentecostes proxima Anno Dni 1744.\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Wilczyńskim y małżonką iego y Ewą siostrą małżonki iego aktorami a pozwanym Uczciwym Janem Kępą oto ratione pobudynków y gruntów pozostałych po nieboszczyku Tomaszu Tokarzu y nieboszczce małżonki iego po których zostało dzieci troie przy teraźnieyszym dwóie a trzeci na żołnierce o którym nie słychać czy życie czy nie... daie dyllacyą stronom obiema do piątku blisko przyszłego ażeby w tych dniach strony obiedwie wzięły sobie po dwóch trzech ludzi na otaxowanie pobudynków y gruntów...\n"
            "Sub eodem Actu\n"
            "Taxa gruntów pozostałych po nieboszczyku Tomaszu Tokarzu y Agnieszce małżonce iego tudzież y pobudynków: naprzód ćwierć Siedziana złotych 60, kwaterę nazwaną Tokarowską zł 20, Smokowską ćwierć zł 50, chałupa sama przez się z komorami z sienią zł 60, stodoła zł 30, chlewów dwa y z komorą przy chlewie zł 30.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Pentecostes pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "389",
        "pagina": "pag. 190",
        "data_rok": "1744 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (Uczciwy, nabywca); Maryanna Piasecka (małżonka Augustyna); "
            "Jan Garczyński (Uczciwy, zbywca); Gertruda Garczyńska (małżonka Jana)"
        ),
        "kategoria": "Kontrakt wieczysty o ćwierć Bartoszkowską na Piasku",
        "opis_sprawy": (
            "Kontrakt między Uczciwym Augustynem Piaseckim z Maryanną małżonką a Uczciwym Janem Garczyńskim z Gertrudą małżonką: Garczyńscy oddają Piaseckim ćwierć pola na Piasku zwaną Bartoszkowską za 40 zł (w tym 20 zł płatne w roku przyszłym 1745, a tymczasem Garczyńscy mogą użytkować łąkę przez 1 rok i trzymać wieprzaka na chowanie). Podpisy krzyżami: Augustyn Piasecki +, Maryanna Piasecka +, Jan Garczyński +, Gertruda Garczyńska +."
        ),
        "kwoty_i_podatki": "40 zł (w tym 20 zł w 1745 r.)",
        "transkrypcja": (
            "190\n"
            "Między Uczciwym Augustynem Piaseckim y Maryanną małżonką iego z iedney a między Uczciwym Janem Garczyńskim y Gertrudą małżonką iego z drugiey strony stał się pewny y w niczym nieodmienny kontrakt w niżey opisany sposób iż pomieniony Jan Garczyński oddaie Uczciwemu Augustynowi Piaseckiemu y Maryannie małżonce iego za złotych 40 za ćwierć pola na Piasku nazwaną Bartoszkowską, złotych zaś dwadzieścia deklarowali poczekać pomienieni Piaseccy małżonkowie pomienionym Garczyńskim małżonkom w roku przyszłym 1745 które to zł 20 punktualnie deklaruią oddać na czas naznaczony. Tymże Piaseckim małżonkom ciż Garczyńscy małżonkowie deklarowali przy Urzędzie łąkę dać sprzątać połowę przez rok ieden y wieprzaka na chowanie... na co iako pisać nieumieiętni swemi rękami własnemi znaki krzyża św. położyli... Augustyn Piasecki +, Maryanna Piasecka +, Jan Garczyński +, Gertruda Garczyńska +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "390",
        "pagina": "pag. 190v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Ragan [Kagan?] (kwitujący); Jan Jayczyk (Uczciwy, płatnik); "
            "Wojciech Wilczyński (Sławetny); Anna Wilczyńska (małżonka Wojciecha); Ewa (siostra Anny, niezamężna); "
            "Tomasz Tokarz (nieboszczyk); Agnieszka Tokarzowa (nieboszczka); Jan Kępa (Uczciwy, ojczym); "
            "Kazimierz Tokarczyk (syn na żołnierce); Wnuczka (córka Wojciecha Czeleja); Wojciech Czelej; Stanisław Wolak (wierzyciel); "
            "Stanisław Kilianek (taksator); Augustyn Piotrowczyk (taksator); Kazimierz Tokarczyk (taksator); Jan Czelej (taksator); Antoni Jayczyk (taksator); Jakub Bielecki (taksator)"
        ),
        "kategoria": "Kwitacja z ogrodu Rybakowskiego / Dział taksacyjny majątku po Tomaszu Tokarzu",
        "opis_sprawy": (
            "1) Kwitacja Jana Ragana z odebrania 20 zł od Uczciwego Jana Jayczyka z ogrodu Rybakowskiego (podpis krzyżem: Jan Ragan +). "
            "2) Feria Quarta post Pentecostes [27 V] 1744: Dział taksacyjny majątku po Tomaszu Tokarzu i Agnieszce (budynki i półtory ćwierci otaksowane na 200 zł): Ewie niezamężnej 50 zł, Annie Wilczyńskiej 35 zł (wzięła już 15 zł na stodołę), Kazimierzowi na żołnierce 35 zł, wnuczce (córce Wojciecha Czeleja) 20 zł, dług Stanisławowi Wolakowi 15 zł 20 gr, za dożywocie Janowi Kępie ojczymowi 44 zł 10 gr. Podpisy krzyżami 6 taksatorów."
        ),
        "kwoty_i_podatki": "20 zł (kwitacja Ragana); 200 zł (majątek Tokarza: 50 zł + 35 zł + 35 zł + 20 zł + 15 zł 20 gr + 44 zł 10 gr)",
        "transkrypcja": (
            "190v\n"
            "Ja niżey na podpisie wyrażony zeznaię skryptem moim żem odebrał od Uczciwego Jana Jayczyka z dekretu naznaczonego spłatkiem z ogroda Rybakowskiego zł 20 na co iako pisać nieumieiętny kładę znak krzyża świętego: Jan Ragan +.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Pentecostes pta Anno Dni 1744.\n"
            "Na affektacyą Sławetnego Woyciecha Wilczyńskiego y Anny małżonki iego y Ewy siostry iey y innych sukcesorów po nieboszczykach Tomaszu Tokarzu y Agnieszce małżonce... tudzież y Uczciwego Jana Kępy oyczyma pomienioney Anny y Ewy Tokarzówien byli zaproszeni Uczciwi niżey na podpisach wyrażeni na otaxowanie pobudynków chałupy z stodołą y chlewami y pola półtory ćwierci którą pobudynki y półtory ćwierci ciż mężowie otaxowali złotych dwieście którą summę ciż mężowie tychże sukcesorów podzielili: Ewie córce ieszcze niezameżney zł 50, Annie Wilczyńskiey zł 35 gdyż wzięła złotych 15 za stodołę które nie wchodzą w te zł 200, Kazimierzowi któren na żołnierkę poszedł y dotychczas go nie masz zł 35, wnuczce córce Woyciecha Czeleia zł 20, długu Stanisławowi Wolakowi zł 15 y gr 20, za dożywocie Janowi Kępie oyczynowi zł 44 y gr 10. Na którym podziale będący... znaki krzyża świętego położyli: Stanisław Kilianek +, Augustyn Piotrowczyk +, Kazimierz Tokarczyk +, Jan Czeley +, Antoni Jayczyk +, Jakub Bielecki +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "391",
        "pagina": "pag. 191",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Wilczyński (Sławetny, aktor); Małżonka Wojciecha Wilczyńskiego (aktorka); Jan Kępa (Uczciwy, pozwany); "
            "Grzegorz Pilaszkiewicz (Sławetny, Burmistrz, protestant); Franciszek Potokowicz (Sławetny, pozwany); "
            "Michał Pefsoniak (Sławetny, Szafarz, protestant); Antoni Kępa (Uczciwy, pozwany)"
        ),
        "kategoria": "Dylacja o statki domowe / Protestacja Burmistrza Pilaszkiewicza / Protestacja o podcięcie wierzb",
        "opis_sprawy": (
            "1) Feria Quarta post Pentecostes [27 V] 1744: Dylacja do piątku w sprawie Sławetnego Wojciecha Wilczyńskiego z małżonką przeciw Uczciwemu Janowi Kępie o statki polne i domowe (sąd przyznaje pozwanemu wóz i pług). "
            "2) Protestacja Sławetnego Grzegorza Pilaszkiewicza Burmistrza przeciw Sławetnemu Franciszkowi Potokowiczowi o zniewagi na gospodzie („żeś błazen starze moie portki”). "
            "3) Protestacja Sławetnego Michała Pefsoniaka Szafarza przeciw Uczciwemu Antoniemu Kępie o podcięcie kilkunastu wierzb w Taraszkach na potrzebę pańską z rozkazu urzędowego."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "191\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Pentecostes pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Wilczyńskim y małżonką iego y innemi sukcesorami aktorami a pozwanym Uczciwym Janem Kępą oto ratione pozostałych statków tak polnych iako y domowych. Sąd daie dyllacyą do piątku blisko przyszłego ażeby strony wyżey wyrażone wzięły sobie po dwóch ludzi... Sąd pozwanemu przyznaie ażeby się przy nim został wóz y pług...\n"
            "Sub eodem Actu\n"
            "Przed Urzędem Wóytowskim y Ławnikami przysięgłemi kraśnickiemi osobiście stanąwszy Sławetny Grzegorz Pilaszkiewicz Burmistrz solennie z wielkim żalem protestował się przeciw Sławetnemu Franciszkowi Potokowiczowi który bez dania okazyi protestanta na gospodzie publice przy ludziach tak wielu... słowy nieuczciwemi znieważył żeś błazen starze moie portki...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Michał Pefsoniak Szafarz solennie się z wielkim żalem protestował przeciw Uczciwemu Antoniemu Kępie który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta na podcięciu w Taraszkach zaiczek bez żadney dania okazyi ważył się kilkanaście razy rąbać y... mówiąc... z rozkazu Urzędnego na potrzebę pańską..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "392",
        "pagina": "pag. 191v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny, Rezydent, reprotestant); Grzegorz Pilaszkiewicz (Sławetny, Burmistrz, pozwany); "
            "Stanisław Kilianek (Uczciwy, instancja); Jazdzykowa (Uczciwa, wdowa, instancja); Zofia Piotrowska (1mus Testis); "
            "Tomasz Rachoń (wzm. o groźbie podpalenia); "
            "Łoma (Niewierna, Żydówka, aktorka); Wojciech Troyczak (Uczciwy, pozwany); Jan Kępa (wzm.); Maciej Frug (wzm.)"
        ),
        "kategoria": "Reprotestacja Rezydenta Potokowicza / Inkwizycja o groźbę podpalenia / Dekret o dług trunkowy",
        "opis_sprawy": (
            "1) Feria Sexta ante Festum Sanctissimae Trinitatis [29 V] 1744: Reprotestacja Sławetnego Franciszka Potokowicza Rezydenta przeciw Burmistrzowi Grzegorzowi Pilaszkiewiczowi o zadanie, że wziął od szafarza cztery bite szóstaki. "
            "2) Inkwizycja na instancję Stanisława Kilianka i Jazdzykowej wdowy: 1mus Testis Zofia Piotrowska zeznała, że u Tomasza Rachonia słyszała ostrzeżenie skierowane do Jazdzykowej wdowy, by się wyprowadziła przed św. Janem, bo „te chałupy trzy będą gorzały”. "
            "3) Dekret Niewiernej Łomy Żydówki przeciw Uczciwemu Wojciechowi Troyczakowi o 30 zł za trunek na wesele i zapusty (nakaz osadzenia w więzieniu do środy)."
        ),
        "kwoty_i_podatki": "4 bite szóstaki (pomówienie); 30 zł (dług trunkowy, 5 zł wzięte)",
        "transkrypcja": (
            "191v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sanctissimae Trinitatis pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Franciszek Potokowicz na ten czas Rezydent solennie się reprotestował przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi Burmistrzowi iż zadał reprotestantowi że wziął na swoię potrzebę od szafarza cztery szóstaki bitych do czego reprotestant nie czuie się...\n"
            "Sub eodem Actu\n"
            "Na instancyą Uczciwego Stanisława Kilianka y Uczciwey Jazdzykowey wdowy wysłuchana iest inkwizycya:\n"
            "Zofia Piotrowska zeznała żem przyszła w dzień niedzielny do Tomasza Rachonia karczmarza... y tenże Rachoń powiedział mi ażebyś... Jazdzykowey wdowy wyprowadziła się mówiąc do mnie że żal mi cię wyprowadź się gdyż te chałupy trzy będą gorzały przed Świętym Janem...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Łomą Żydówką Aktorką a Pozwanym Uczciwym Woyciechem Troyczakiem oto ratione złotych trzydziestu za trunek brany na wesele y zapusty... nakazuie ażeby pozwany poszedł na więzienie za nieposłuszeństwo... aż do środy przyszłey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "393",
        "pagina": "pag. 192",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Szapsa (Żydówka, wierzycielka); Bartłomiej Rzadkowski (dłużnik); "
            "Wojciech Wilczyński (Sławetny, aktor); Anna Wilczyńska (małżonka Wojciecha); Ewa (siostra Anny); "
            "Kazimierz Tokarczyk (brat); Córka Wojciecha Czeleja (wnuczka); Jan Kępa (Uczciwy, ojczym, pozwany); "
            "Tomasz Tokarz (nieboszczyk); Agnieszka Tokarzowa (nieboszczka)"
        ),
        "kategoria": "Ugoda Szapsy Żydówki z Rzadkowskim / Dekret podziałowy po Tomaszu Tokarzu",
        "opis_sprawy": (
            "1) Ugoda przy Urzędzie między Szapsą Żydówką a Bartłomiejem Rzadkowskim o 8 zł długu (do odwiezienia furami na jarmarki albo zapłaty pieniędzmi; podpis krzyżem). "
            "2) Dekret w sprawie Sławetnego Wojciecha Wilczyńskiego z Anną małżonką i sukcesorami po Tomaszu Tokarzu i Agnieszce przeciw Uczciwemu Janowi Kępie ojczymowi: potwierdzenie działu na 200 zł i nakaz spłaty 44 zł 10 gr ojczymowi za dożywocie (z potrąceniem 20 zł kosztów aktorów: Ewie 5 zł 20 gr, Wilczyńskim 5 zł 20 gr, Kazimierzowi 5 zł 20 gr, córce Wojciecha Czeleja 3 zł)."
        ),
        "kwoty_i_podatki": "8 zł (dług Rzadkowskiego); 200 zł (dział), 44 zł 10 gr (dożywocie Kępy), 20 zł (koszta)",
        "transkrypcja": (
            "192\n"
            "Przy Urzędzie stała się ugoda między Szapsą Żydówką y Bartłomieiem Rzadkowskim o dług któren iuż obrachowany iest y należy się dać Bartłomiejowi Rzadkowskiemu Szapsiey zł 8 które deklarował furą odwieść na iarmarki albo pieniędzmi oddać na co krzyż położył +.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Wilczyńskim y Anną małżonką iego y wszystkiemi sukcesorami po nieboszczyku Tomaszu Tokarzu y Agnieszce małżonce iego aktorami a pozwanym Uczciwym Janem Kępą oyczyzem tychże sukcesorów oto ratione sukcesyi to iest półtory ćwierci pola y pobudynków... Sąd tedy przychyliwszy się do teyże ugody y podziału którymi się strony kontentowały... nakazuie ażeby oyczynowi za iego dożywocie według uwagi tychże mężów oddali... zł 44 gr 10 które odebrałszy powinien będzie ich kwitować oraz y ustąpić... Sąd odcina Ewie złotych pięć y gr 20, Wilczyńskim małżonkom zł 5 gr 20, Kazimierzowi zł 5 gr 20, córce Woyciecha Czeleia zł 3."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "394",
        "pagina": "pag. 192v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Maciej Wilczyński (Uczciwy, zbywca); Maryanna Wilczyńska (małżonka Macieja, zbywczyni); "
            "Paweł Bieniek (Uczciwy, nabywca); Jadwiga Bieńkowa (małżonka Pawła, nabywczyni); "
            "Maciej Taraszkiewicz (sąsiad); Szymonowa Tokarczykowa (wdowa, sąsiadka); "
            "Marcin Zdyb (Uczciwy, strona); Jan Jayczyk (Uczciwy, strona); Sebastian Sowa (nieboszczyk); Maciej Czelej (Uczciwy, szwagier Jayczyka)"
        ),
        "kategoria": "Intromisja ćwierci Wójtowskiej na Piasku / Dylacja o chałupę po Sebastianie Sowie",
        "opis_sprawy": (
            "1) Feria Secunda post Dominicam Trinitatis [1 VI] 1744: Intromisja do ćwierci pola Wójtowskiej na Przedmieściu Piasku (między miedzami Macieja Taraszkiewicza a Szymonowej Tokarczykowej wdowy), sprzedanej przez Uczciwych Macieja i Maryannę Wilczyńskich Uczciwym Pawłowi i Jadwidze Bieńkom za 50 zł wieczyście. "
            "2) Dylacja do dwóch niedziel w sprawie Uczciwych Marcina Zdyba i Jana Jayczyka o kawałek gruntu z chałupą po nieboszczyku Sebastianie Sowie (którą Maciej Czelej odstępuje szwagrowi Janowi Jayczykowi za kwaterę lub taksę sąsiedzką). "
            "3) Nagłówek: Feria Quarta ante Festum Corporis Christi [3 VI] 1744."
        ),
        "kwoty_i_podatki": "50 zł (ćwierć Wójtowska na Piasku)",
        "transkrypcja": (
            "192v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Trinitatis proxima Anno Dni 1744.\n"
            "Intromissya do ćwierci pola nazwaney Wóytowska na Przedmieściu Piasku leżącey między miedzami z iedney Macieia Taraszkiewicza, z drugiey strony Szymonowey Tokarczykowey wdowy którą ćwierć pomieniony Uczciwy Maciey Wilczyński y Maryanna małżonka iego Uczciwemu Pawłowi Bieńkowi y Jadwidze małżonce iego y ich sukcesorom za summę złotych 50 przedali, dali, darowali y wiecznemi czasy rezygnowali.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Marcinem Zdybem y Janem Jayczykiem ratione kawałka gruntu na którym chałupa stoi w którey nieboszczyk Sebastian Sowa mieszkał a teraz się dostała w podziale Uczciwemu Macieiowi Czeleiowi po żonie a córce naymłodszey, a że zaś temuż Czeleiowi ta chałupa nie iest potrzebna więc onę iako swemu szwagrowi Janowi Jayczykowi bliższemu... chciał przedać... Sąd daie w dyllacyą do dwóch niedziel ażeby się strony mogły pogodzić...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Corporis Christi pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "395",
        "pagina": "pag. 193",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Latoszowicz (Uczciwy, skazany); Syn Antoniego Latoszowicza (pobity); Żołnierz nowozaciągniony (poszkodowany); Kapitan (WJMć Pan, przeprosiny); "
            "Stanisław Kilianek (Uczciwy, aktor); Jazdzykowa (wdowa, aktorka); Koziukowa [Kościukowa?] (wdowa, aktorka); "
            "Tomasz Rachoń (Uczciwy, pozwany); Żona Tomasza Rachonia"
        ),
        "kategoria": "Dekret za uderzenie żołnierza / Dekret o groźby podpalenia (nakaz przysięgi)",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Antoniego Latoszowicza, który po pijanemu uderzył w gębę nowozaciągnionego żołnierza (a ten pobił jego syna): 2 grzywny żołnierzowi, 2 grzywny do cechu rzemiosła swego, 2 grzywny sądowi, więzienie od piątku do niedzieli i przeproszenie WJM Pana Kapitana. "
            "2) Dekret Uczciwych Stanisława Kilianka, Jazdzykowej wdowy i Koziukowej [Kościukowej?] wdowy przeciw Uczciwemu Tomaszowi Rachoniowi o groźby podpalenia trzech chałup (Jazdzykowa prezentowała skorupę z węglami i szczepkami): nakaz przysięgi dla pozwanego z żoną w piątek po oktawie Bożego Ciała."
        ),
        "kwoty_i_podatki": "2 grzywny (żołnierzowi) + 2 grzywny (cechowi) + 2 grzywny (sądowi)",
        "transkrypcja": (
            "193\n"
            "W sprawie y Akcyi między Uczciwym Antonim Latoszowiczem któren będąc podpiłym ważył się żołnierza nowozaciągnionego uderzyć w gębę lubo tenże żołnierz syna tegoż Antoniego Latoszowicza pobił... Sąd nakazuie ażeby Antoni Latoszowicz dał żołnierzowi grzywien dwie za iego uderzenie w policzek, do cechu rzemiosła swoiego grzywien dwie, sądowi grzywien dwie y więzienia za kłodą ażeby zasiadł w piątek rano w którym ma siedzieć aż do niedzieli a po wyściu z więzienia ażeby przez godnych ludzi WJMci Pana Kapitana przeprosił.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Stanisławem Kiliankiem y Jazdzykową wdową y Koziukową wdową aktorami a pozwanym Uczciwym Tomaszem Rachoniem oto ratione że wnieśli skargę pomienieni aktorowie na pozwanego że im odgrażał... że się miały trzy chałupy spalić... także y tey skorupy którą prezentowała Jazdzykowa wdowa z węglami y z szczepką... Sąd... pozwanemu nakazuie ażeby z żoną swoią przysiągł w dzień piątkowy po oktawie Bożego Ciała in hanc iuramenti rotam iako ani ognia nie podkładał ani odgrażał ogniem palić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "396",
        "pagina": "pag. 193v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Rachoń (pozwany); Stanisław Kilianek (aktor); Jazdzykowa (wdowa); "
            "Marcin Koza (Uczciwy, aktor); Małżonka Marcina Kozy (aktorka); Wojciech Koza (Uczciwy, pozwany); "
            "Łapsza (Niewierna, Żydówka, aktorka); Wojciech Troyczak (Uczciwy, pozwany); Ojciec żony Wojciecha Troyczaka"
        ),
        "kategoria": "Dokończenie dekretu Rachonia / Dekrety długowe (Koza vs Koza, Łapsza vs Troyczak)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Tomasza Rachonia (po wykonanym juramencie aktorowie mają zaniechać dalszych oskarżeń). "
            "2) Dekret Uczciwego Marcina Kozy z małżonką przeciw Uczciwemu Wojciechowi Kozie o 6 zł długu (pozostało 4 zł 12 gr po oddaniu 1 zł 18 gr; nakaz osadzenia w więzieniu za nieposłuszeństwo oraz zwrot pożyczonej czółki i skrzyni). "
            "3) Dekret Niewiernej Łapszy Żydówki przeciw Uczciwemu Wojciechowi Troyczakowi o 27 zł długu za trunek na wesele i płótno: nakaz zapłaty 22 zł w dwóch ratach po 11 zł (pierwsza od razu, druga na św. Franciszek) oraz osadzenie w więzieniu aż do zapłaty pierwszej raty."
        ),
        "kwoty_i_podatki": "6 zł (zasądzone 4 zł 12 gr); 27 zł (zasądzone 22 zł w 2 ratach po 11 zł)",
        "transkrypcja": (
            "193v\n"
            "...po wykonanym iuramencie aktorowie maią ich zaniechać ani więcey... mawiać.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Kozą y małżonką iego aktorami a pozwanym Uczciwym Woyciechem Kozą oto ratione złotych sześciu które winien iest pozwany aktorom, na które zł 6 dał pozwany aktorowi złoty 1 y gr 18, zostało tedy zł 4 y gr 12. Sąd tedy nakazuie pozwanemu ażeby za nieposłuszeństwo będąc pozwami pozywany a stanąć nie chciał więc ma iść na więzienie z którego nie wynidzie poki nie odda zł 4 y gr 12 aktorom, czółka zaś która iest pożyczona... ma oddać a skrzynię odebrać.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Łapszą Żydówką Aktorką a Pozwanym Uczciwym Woyciechem Troyczakiem oto ratione długu różnego trunkiem y płótnem nabranego którego długu czyni złotych 27... Sąd tedy... nakazuie tedy pozwanemu ażeby bez obrazy Pana Boga dał aktorce zł 22 które pieniądze dwiema ratami wypłacić po zł 11: ratę pierwszą ma zaraz po przeczytanym dekrecie oddać zł 11, drugą ratę na Święty Franciszek w roku ninieyszym zł 11, tenże pozwany ma wolne prawo z oycem żony swoiey o trunek na wesele brany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "397",
        "pagina": "pag. 194",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Sławetny, Ławnik i Cechmistrz Starszy szewski, protestant); Antoni Okoń (Uczciwy, pozwany); Ojciec Wojciecha Potokowicza; "
            "Jan Zdyb (Uczciwy, odbiorca ogródka); Sługa Miejski [tatcowy] (poprzedni użytkownik); "
            "Jan Kępa (Uczciwy, odbiorca ogródka i stodoły); Grzegorz Kępa (zbiegły brat Jana); Dziewka ze Stróży"
        ),
        "kategoria": "Protestacja o wydarcie laski cechowej / Nadania pustych ogródków (Jan Zdyb, Jan Kępa)",
        "opis_sprawy": (
            "1) Protestacja Sławetnego Wojciecha Potokowicza Ławnika i Cechmistrza Starszego szewskiego przeciw Uczciwemu Antoniemu Okoniowi o wydarcie laski z ręki w izbie dworskiej i wybicie nią ojca protestanta. "
            "2) Feria Tertia infra Octavam Corporis Christi [9 VI] 1744: Nadanie przez Urząd Obojny Uczciwemu Janowi Zdybowi ogródka przy rzece (którego wcześniej używał Sługa Miejski, a obecny Sługa jest tatcowy). "
            "3) Nadanie Uczciwemu Janowi Kępie ogródka ze stodołą po zbiegłym w świat z dziewką ze Stróży bracie Grzegorzu Kępie do czasu decyzji skarbowej."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "194\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Woyciech Potokowicz Ławnik y Cechmistrz Starszy kunsztu szewskiego z wielkim żalem protestował się przeciw Uczciwemu Antoniemu Okoniowi który zapomniawszy boiaźni Bożey y miłości bliźniego w izbie dworskiey iako cechmistrza swego wydarszy laskę, oyca protestanta z ręki... samą laską po plecach stłukł y zarąbał co się mu podobało na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia infra Octavam Corporis Christi pta Anno Dni 1744.\n"
            "Przed tymże Urzędem stanąwszy Uczciwy Jan Zdyb słusznie żądał od pomienionego Urzędu o nadanie ogródka przy rzece którego Sługa Mieyski używał a iuż ten ogródek kilkanaście lat pusto leży y woda rwie, więc Urząd Oboyny przysięgły kraśnicki na żądanie tegoż pomienionego Jana Zdyba tenże ogródek puszcza do pewnego czasu gdyż teraz Sługa iest tatcowy który niesposobny ażeby go zasiewał.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem stanąwszy Uczciwy Jan Kępa prosił pomienionego Urzędu ażeby mógł ogródka z stodołą używać od którego ogródka y stodołki niedokończoney Grzegorz Kępa brat tegoż Jana Kępy namówiwszy się z dziewką ze Stróży oboie w świat poszli..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "398",
        "pagina": "pag. 194v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny, Rezydent kraśnicki, protestant); Antoni Okoń (Uczciwy, pozwany); "
            "Wojciech Potokowicz (Sławetny, Ławnik i Cechmistrz szewski, aktor, syn Franciszka); "
            "Kazimierz Radziwit (Uczciwy, cieśla, magister klasztorny, zastawca); Berek Markowicz (Niewierny, zastawnik)"
        ),
        "kategoria": "Reprotestacja Rezydenta / Dylacja o pobicie cechmistrza / Taksa kontusza cieśli klasztornego",
        "opis_sprawy": (
            "1) Protestacja Sławetnego Franciszka Potokowicza Rezydenta kraśnickiego przeciw Uczciwemu Antoniemu Okoniowi o wydarcie laski zza pazuchy i pobicie nią syna Wojciecha Potokowicza oraz oberwanie guzików u żupana ojca. "
            "2) Feria Sexta post Festum Corporis Christi [5 VI] 1744: Dylacja do środy w sprawie Wojciecha Potokowicza przeciw Antoniemu Okoniowi (nakaz stawienia świadków spoza cechu). "
            "3) Taksa kontusza granatowego sukna szyciecowego z sznurkiem włóczkowym niebieskim za 22 zł, zastawionego u Berka Markowicza przez Uczciwego Kazimierza Radziwita cieślę magistra klasztornego."
        ),
        "kwoty_i_podatki": "22 zł (taksa kontusza)",
        "transkrypcja": (
            "194v\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Franciszek Potokowicz Rezydent Kraśnicki na ten czas solennie się protestował przeciw Uczciwemu Antoniemu Okoniowi który nie uważaiąc na powagę burmistrzowską y rezydenta laskę protestantowi z pod pazuchy wydarł y tą laską Woyciecha Potokowicza przez plecy bił y w tym hałasie broniąc ociec pomieniony rezydent Woyciecha syna swego u żupana guziki poobrywał szarpiąc się z nim.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Corporis Christi pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Potokowiczem Ławnikiem y Cechmistrzem kunsztu szewskiego Aktorem a Pozwanym Uczciwym Antonim Okoniem oto ratione pobicia aktora na ulicy... daie Sąd dyllacyą do środy blisko przyszłey ażeby... stawiły świadków którzy byli przy tym pobiciu ażeby świadkowie byli nie cechowi bracia tylko obcy...\n"
            "Sub eodem Actu\n"
            "Taxa kontusza granatowego sukna szyciecowego z sznurkiem włóczkowym niebieskim mało zażywanego któren otaxowany zł 22 ten kontusz iest zastawny u Berka Markowicza przez Uczciwego Kazimierza Radziwita Cieślę Magistra Klasztornego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "399",
        "pagina": "pag. 195",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy, protestant); Mikołaj Okoń (Sławetny, pozwany); Adam Pefsoniak (Sławetny, pozwany); "
            "Wojciech Potokowicz (Sławetny, Cechmistrz); "
            "Zofia Bartoszkówna [Bartoszkowa] (aktorka); Siostra Zofii Bartoszkowej (aktorka); Bartłomiej Rzadkowski (Uczciwy, pozwany); "
            "Wawrzyniec Jos (taksator); Wojciech Czelej (taksator); Mikołaj Nowaczek (taksator); Maciej Łapka (taksator)"
        ),
        "kategoria": "Protestacja o konfuzję po procesji Bożego Ciała / Dekret o zasługi / Taksa kwatery pola",
        "opis_sprawy": (
            "1) Protestacja Uczciwego Stanisława Kilianka przeciw Sławetnym Mikołajowi Okoniowi i Adamowi Pefsoniakowi o zniewagę po procesji w dzień średni przed Bożym Ciałem w domu cechmistrza Wojciecha Potokowicza przy kongregacji braci cechu szewskiego. "
            "2) Feria Quarta post Dominicam 3tiam post Pentecostes [17 VI] 1744: Dekret Zofii Bartoszkowej i jej siostry przeciw Uczciwemu Bartłomiejowi Rzadkowskiemu o płótno i pończochy za zasługi (nakaz oddania; wolne prawo pozwanemu o wstążkę i spinki). "
            "3) Taksa kwatery pola na 20 zł (według dekretu z poniedziałku po św. Trójcy) przez czterech mężów: Wawrzyńca Josa, Wojciecha Czeleja, Mikołaja Nowaczka i Macieja Łapkę."
        ),
        "kwoty_i_podatki": "płótno i pończochy (zasługi); 20 zł (taksa kwatery pola)",
        "transkrypcja": (
            "195\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Stanisław Kilianek solennie się z wielkim żalem protestował przeciw Sławetnym Mikołaiowi Okoniowi y Adamowi Pefsoniakowi iż protestanta ciż pomienieni po processyi w dzień średni przed świętem Bożego Ciała poszli do domu Sławetnego Woyciecha Potokowicza y tamże u niego protestanta od tegoż Pana Cechmistrza poddana konfuzya... przy kongregacyi braci cechu szewskiego...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam 3tiam post Pentecostes pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Zofią Bartoszkową y siostrą iey aktorkami a pozwanym Uczciwym Bartłomieiem Rzadkowskim oto ratione zasługi to iest płótna y pończochów którego płótna y pończochów pozwany nie oddał... Sąd tedy... nakazuie ażeby płótno y pończochy według umowy oddał aktorce, na potym zaś pozwany ma wolne prawo ieżeli aktorki świadectwem przekona że tę wstążkę wzięły y spinki...\n"
            "Sub eodem Actu\n"
            "Taxa kwatery pola z dekretu naznaczonego sub Actu Feria Secunda post Dominicam Trinitatis pta Anno Dni 1744 którą kwaterę pola otaxowali czterech mężów niżey wyrażeni zł 20: Wawrzyniec Jos, Woyciech Czeley, Mikołay Nowaczek, Maciey Łapka."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "400",
        "pagina": "pag. 195v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Jayczyk (Uczciwy, aktor); Marcin Zdyb (Uczciwy, pozwany); Maciej Czelej (szwagier Jana Jayczyka); "
            "Stanisław Kilianek (Uczciwy, uczestnik rozliczenia); Żona Stanisława Kilianka"
        ),
        "kategoria": "Dekret o kwaterę pola Kościńskiego i chałupę po Sebastianie Sowie",
        "opis_sprawy": (
            "Dekret Uczciwego Jana Jayczyka przeciw Uczciwemu Marcinowi Zdybowi o kwaterę pola Kościńskiego z chałupą kupioną przez aktora od szwagra Macieja Czeleja (którą w podziale przyznano Marcinowi Zdybowi). Aby nie rozwalać chałupy i uniknąć ciągłych kłótni, sąd przysądza kwaterę Janowi Jayczykowi za 22 zł oraz dokonuje wyrównania ze Stanisławem Kiliankiem i jego żoną (30 zł za połowę kwatery od Marcina Zdyba, w tym 8 zł z komplanacji i 22 zł dopłaty; Stanisław Kilianek z żoną ustępuje z połowy kwatery za 15 zł)."
        ),
        "kwoty_i_podatki": "22 zł (kwatera dla Jayczyka) + 8 zł (z komplanacji) = 30 zł; 15 zł (dla Kilianka)",
        "transkrypcja": (
            "195v\n"
            "W sprawie y Akcyi między Uczciwym Janem Jayczykiem Aktorem a Pozwanym Uczciwym Marcinem Zdybem oto ratione kwatery pola Kościńskiego która się w podziale dostała Marcinowi Zdybowi y onę pożywał iako iuż własną, na którey kwaterze chałupa stoi którą chałupę kupił aktor u Macieia Czeleia szwagra swego... Sąd ma na uwagę iż w tey chałupie była by wielka szkoda gdyby ią miał rozwalać y przenosić na inny grunt... Sąd tę sprawę zrozumiawszy między stronami nakazuie lubo tę kwaterę otaxowali zł 20... Więc ma Marcin Zdyb za tę kwaterę od Jana Jayczyka wziąć złotych 22 do uczynienia tamtych zł ośmiu które mu miał dać z komplanacyi nakazanych, z tych zł 30 ażeby wziął Stanisław Kilianek z żoną swoią zł 15 za które powinien ustąpić połowy kwatery Marcinowi Zdybowi..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part15 + records_part16
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part16.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
