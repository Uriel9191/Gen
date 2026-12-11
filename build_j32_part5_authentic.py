import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part4.json", "r", encoding="utf-8") as f:
    part4_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part5_records = [
    {
        "nr_skanu": "101",
        "pagina": "48v",
        "data_rok": "1746 (29 VII)",
        "osoby_i_podmioty": "Maciej Fruga (Uczciwy, aktor); Antoni Tokarczyk (Sławetny, pozwany); Jan Jajczyk (wzm.); Jakub Troyczak (nieboszczyk, wzm.); Niewierna Abelowa (aktorka); Pinkwas Dawidowicz (nieboszczyk, wzm.); Marcin Koza (Uczciwy, aktor); Wojciech Koza (Uczciwy, pozwany)",
        "kategoria": "Testament / Zastaw niwki / Spór o siekierę",
        "opis_sprawy": "Wyrok w sprawie M. Frugi przeciw A. Tokarczykowi o 20 zł z testamentu J. Troyczaka (12 zł oddane J. Jajczykowi + 8 zł); sprawa Niewiernej Abelowej przeciw M. Frudze o niwkę przy drodze Jędrzejowskiej od Pinkwasa Dawidowicza (30 zł i przysięga na 20 zł); początek sprawy M. Kozy przeciw W. Kozie o siekierę wypadłą z woza.",
        "transkrypcja": """48v.
linie żonie swoiey powtórnego Małżeństwa którą teraz poiął za Żonę Aktor Sąd tedy między Stronami sprawę wyrozumiawszy że lubo Pozwany bez pozwolenia Urzędnego oddał Janowi Jayczykowi Złotych Dwanaście które ma odebrać y do tego przyłożyć Złotych ośm skompensowawszy tedy złotych Dwadzieścia Sąd nakazuie Pozwanemu aby oddał Aktorowi od Aktu dzisieyszego za Niedziel Cztery których za odebraniem ma Aktor kwitować Urzędnie Pozwanego, Pozwany zaś ma Wolne Prawo z Antonim Troyczakiem ieżeli będzie iaką do niego pretensyją.
Sub Eodem Actu.
W sprawie y Akcyi między Niewierną Abelową Aktorką sprawy A Pozwanym Uczciwym Pozwanym Macieiem Frugą oto ratione przy drodze Jędrzejowskiey Niwki którego Zargiem wziął Pozwany u Starozakonnego Nieboszczyka Pinkwasa Dawidowicza za Zło: Sześćdziesiąt na którą Niwkę Pozwany za tę pomienioną Summę Pozwany miał odrabiać będąc Winiarzem do żyd póko nie odrobi powoli które to Summy niemogąc odrobić uczynił był od teyże Niwki recess aby ią był pomieniony Pinkwas Dawidowicz komu innemu chciał przedać Tenże Pozwany powtórnie wrócił się do swego pierwszego Targu teyże Niwki, iako powiada Pozwany żem iuz na tę Niwkę wydał Złotych Trzydzieści na który to Zło: 30 Aktorka tylko przyznaie Zło: 20 na które iest skrypt iako oddał a Złotych Dwadzieścia neguie Sąd między Stronami sprawę wyrozumiawszy a ponieważ Pozwany uczynił był raz iuz recess od swego kontraktu aby ią był Pinkwas komu chciał przedał A potym nareszcie znowu się wrócił Pozwany do swego pierwszego Kontraktu y na tenże Kontrakt dał Zło: 30 według iego powieści więc Sąd temuż Pozwanemu nakazuie aby od Aktu dzisieyszego oddał Aktorce Zło: 30 za Niedziel 2 a na Złotych Dwadzieścia aby Jurament wykonał iako ich oddał przy oddaniu tych Złotych Trzydziestu.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Marcinem Kozą Aktorem sprawy A Pozwanym Ucciwym Woyciechem Kozą oto ratione siekiery która Aktorowi wypadła z Woza a Pozwany ią podniósł y oney nikomu nie opowiedział nawet y Matce swey własney którą go obsyłał Aktor, aż przed Sądem dopiero się przyznał że iey z tey racyi nie oddałem że się ze mną gniewa y do tego ze mną różne do niego swoie preten-""",
        "kwoty_podatki": "20 zł (12 zł + 8 zł); 60 zł; 30 zł; 20 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "102",
        "pagina": "49",
        "data_rok": "1746 (29 VII – 26 VIII)",
        "osoby_i_podmioty": "Marcin Koza (Uczciwy, aktor); Wojciech Koza (Uczciwy, pozwany); Niewierna Sema Żydówka (aktorka); Szymonowa Szustawska (Uczciwa, pozwana); Antoni Petrykowski (Sławetny, taksator); Franciszek Potokowicz (Sławetny, taksator); Jan Dąbrowski (wzm.); Jan Szubartowski (obwiniony); Augustyn Piotrowczyk (Uczciwy, instancyonujący); Kazimierz Łysak (Uczciwy, świadek); Stanisław Łysak (nieboszczyk); Mikołaj Grzymek (wzm.); Imć Ksiądz Promotor (wzm.); Reiniak [?] (wzm.); Jan Wiatrek (Uczciwy, aktor); Tomasz Rachoń (Uczciwy, pozwany)",
        "kategoria": "Szkoda w jęczmieniu / Rozliczenie pogrzebu / Obraza",
        "opis_sprawy": "Zakończenie sprawy M. i W. Kozów (1 grzywna sądowi); dylacyja w sprawie Niewiernej Semy Żydówki przeciw Szymonowej Szustawskiej o dług za zboże; wizja półkopy szkody w jęczmieniu J. Dąbrowskiego wyjedzonym przez gęsi J. Szubartowskiego; zeznanie K. Łysaka o kosztach choroby i pogrzebu S. Łysaka wyłożonych przez A. Piotrowczyka (1 tynf, 5 zł na pogrzeb); dylacyja w sprawie J. Wiatrka przeciw T. Rachoniowi o zadanie złodziejstwa.",
        "transkrypcja": """49.
syje. Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Pozwany za tę pań [winę] dał Sądowi Grzywnę iednę y więzienia aby dzień siedział temuż Pozwanemu Sąd nakazuie aby się z swym Bratem przeprosił y siekierę aby mu do Domu iego odesłał O pretensyje zaś które maią do siebie maią sobie ludzi po dwóch wziąć aby ich w ich pretensyjach pogodzili a inquantum by czas kilkudniowy byli kontenci ugodą maią do Sądu z gotowemi punktami opisanemi stanąć do Sądu.
Sub Eodem Actu.
W sprawie między Niewierną Semą Żydówką Aktorką a Pozwaną Ucciwą Szymonową Szustawską ratione długu za Zboże y innego długu Sąd daie dylacyją nakazuie Obiema Stronom osobliwie stronie pozwaney aby się dobrowolnie porachowali przy Życiu y ieżeli się nie pogodzą dobrowolnie aby z gotowością do Sądu stawali.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Assumptionis Beatissimae Mariae Virginis Proxima Anno Dni 1746.
Wizya Szkody w Jęczmieniu na Winiarach którey szkody uznali Sławetni mężowie Antoni Petrykowski y Franciszek Potokowicz półkopy tey zaś szkodzie daie Winę Jan Dąbrowski Janowi Szubartowskiemu iż iego gęsi wyiadły y wytratowały.
Sub Eodem Actu.
Na Instancyją Ucciwego Augustyna Piotrowczyka zeznał Ucciwy Kazimierz Łysak że dał Augustyn Piotrowczyk Nieboszczykowi Stanisławowi Łysakowi w Chorobie leżącemu tynfa iednego z tego tynfa zostało przy nim po śmierci groszy ośmnaście które wziął Nieboszczyk Mikołay Grzymek na miód Xiędzu Promotorowi co bapropił [?] nadto tenże Łysak wziął od Augustyna Piotrowczyka na pogrzeb Łysakow Złotych pięć z tych dał za trumnę Zło: 1 groszy 20 Kościelnemu y dzwonnego Zło: 2 Reiniakowi od brania grobu Złoty 1 y pół kwarty gorzałki.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Assumptionis Gloriosissimae Mariae Virginis Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Janem Wiatrkiem Aktorem A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione Zadania sobie przy Sądzie Złodzieystwa Sąd między Stronami sprawę wyrozumiawszy daie dylacyją do Piątku przyszłego ażeby Obiedwie Strony o zadanie sobie Złodzieystwa stawiły świadectwa Pozwana też strona na Termin wyżey wyrażony aby bez Pozwu stawała.""",
        "kwoty_podatki": "1 grzywna; półkopy jęczmienia; 1 tynf (18 gr); 5 zł (1 zł 20 gr + 2 zł + 1 zł)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "103",
        "pagina": "49v",
        "data_rok": "1746 (31 VIII – 2 IX)",
        "osoby_i_podmioty": "Reina Jazdzykowa Wdowa (Uczciwa, obdukantka); Grzegorz Jazdzyk (Uczciwy, obwiniony); Paweł Bieniek z małżonką (Uczciwy, protestant / aktor); Bartłomiejowa Łapina (Uczciwa, pozwana); Manella Abramowicz z córką (Niewierny, aktor); Szymon Jerszowski [Jerzowski?] z żoną i teściową (Uczciwy, pozwany)",
        "kategoria": "Obdukcja / Spór sąsiedzki / Kradzież podczas pożaru",
        "opis_sprawy": "Obdukcja Reiny Jazdzykowej Wdowy pobitej przez G. Jazdzyka; protestacja i wyrok w sprawie Pawła Bieńka z małżonką przeciw Bartłomiejowej Łapinie o wtargnięcie w ogród, urwanie 4 bań i pobicie (tydzień więzienia, wadium 10 grzywien); proces Manelli Abramowicza z córką przeciw Szymonowi Jerszowskiemu o 4 lichtarze mosiężne, kubek, nici i 11 par haftek srebrnych zaginionych podczas pogorzeliska.",
        "transkrypcja": """49v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Egidii Abbatis Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwa Reina Jazdzykowa Wdowa takowe pokazała razy na boku na skroni to iest krwią zaszła z słony zbita z głowy włosy prezentowała wyrwane na łopatkach obidwóch y na rękach razów sinich dużych napuchłych y krwią zaszłych któremu pobiciu daie winę Ucciwemu Grzegorzowi Jazdzykowi.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Paweł Bieniek Solennie z Wielkim żalem protestował się przeciw Ucciwey Bartłomieiowey Łapinie która zapomniawszy boiaźni Bożey y miłości bliźniego naprzód wlazła w Ogród protestanta y urwała cztery banie o które się Małżonka protestanta iey uczona była upominać mówiąc do niey po coż tam wlazła y rwała taż Łapina porwawszy iednę banią cisnęła ią na protestantkę którą banią trafiła w głowę aż upadła protestantka o ziemię y słowy nieucciwemi beształa oco iterum atque iterum protestant protestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Egidii Abbatis Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Pawłem Bieńkiem y Małżonką Aktorem A Pozwaną Ucciwą Bartłomieiową Łapiną oto ratione uderzenia banią Aktorki y wyrwania z Ogrodu Aktorowego bań dwóch za które uderzenie banią Aktorki Sąd nakazuie aby Pozwana poszła na więzienie z którego nie wynidzie póko nie uspokoi przeprosi przez sąsiadów tak Aktora iako iego Małżonkę na dalsze zaś czasy Sąd między Stronami Wadium zakłada że inquantum się będą besztać z którey strony będzie powód do Zwadki ta strona ma dać grzywien 10 połowę stronie drugą połowę Sądowi y więzienia za kłótnię tydzień siedzieć.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Manellą Abramowiczem y Córką iego Aktorami A Pozwanym Ucciwym Szymonem Jerszowskim oto ratione zaginienia lichtarzów mosiężnych y zginienia szkatułki w którey było cztery lichtarze kowalików a po cztery bite szóstaki kubek za groszy 12 Nici za zł 1 Haftek srebrnych par 11 z czego się Pozwany wymawia że lichtarze że nie było matki co by była ich przyniosła że się stała o nich niewidziałem o szkatułkę wymawia się żem iey nie brał.""",
        "kwoty_podatki": "10 grzywien (wadium); 16 szóstaków bitych; 12 gr; 1 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "104",
        "pagina": "50",
        "data_rok": "1746 (2–10 IX)",
        "osoby_i_podmioty": "Manella Abramowicz z córką (Niewierny); Szymon Jerszowski z żoną i teściową (Uczciwy); Marcin Jajczyk (Uczciwy, protestant); Jakub Bielecki (Uczciwy, obwiniony); Jan Cielej (Uczciwy, taksator); Antoni Tokarczyk (Uczciwy, taksator); Janowa Jazdzykowa Wdowa (Uczciwa, protestantka); Łukasz Pełka (Uczciwy, obwiniony); Rachoniowa Wdowa [Kazimierzowa Rachoniowa] (Uczciwa, obwiniona)",
        "kategoria": "Przysięga / Szkoda w inwentarzu / Protestacja",
        "opis_sprawy": "Nakaz odprzysiężenia się samo trzeci dla Sz. Jerszowskiego z żoną i teściową oraz kara 4 grzywien za zapieranie lichtarzy w sprawie M. Abramowicza (plus stawiennictwo do przysięgi 7 IX 1746); protestacja M. Jajczyka przeciw J. Bieleckiemu o pogryzienie wieprzka przez psy (taksa 5 zł); podwójna protestacja Janowej Jazdzykowej Wdowy: przeciw Ł. Pełce o woły i 40 gr oraz przeciw Rachoniowej Wdowie o pobicie.",
        "transkrypcja": """50.
ani iey w moim domu wzięto. Sąd nakazuie między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu aby się samo trzeci odprzysiągł z Żoną y z Matką Żony swoiey iako tey szkatułki nie brali ani ią widzieli ani tylko o szkatułkę maią przysięgać ale iako żadney a żadnych rzeczy nikomu nie wzięli podczas tey że zgorzeliska któren Jurament maią wykonać w przyszłą środę po wykonanym Juramencie nie ma bydź od nikogo nagabany o iakiekolwiek wziętek chyba czego broń Boże aby się po Juramencie iaki dokument iawny y prawny pokazał za to zaś że o lichtarzach zapierał się o wzięciu u schowania ma Sądowi Pozwany grzywien dać Cztery y więzienie zasiąść póko nie uspokoi.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta in Vigilia Nativitatis Mariae Virginis Proxima Anno Dni 1746.
Według Dekretu wyżey wyrażonego do Juramentu stanął Ucciwy Szymon Jerszowski z Żoną y z Matką Żony swoiey którego Juramentu nie byli chcieli bydź Aktorowie pomieniony Manella Abramowicz y z Córką swoią.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Marcin Jayczyk Solennie z wielkim żalem protestował się przeciw Ucciwemu Jakubowi Bieleckiemu który protestantowego wieprzka kazał psami iadło zgryść y sam go pod tym zagonem protestantowym kijem nogi potłukł któren na nogach stać nie może od skąsania psów y obicia kijem którego Wieprzka otaxowali Sąsiedzi Ucciwi Jan Cielej Antoni Tokarczyk Złotych pięć.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwa Janowa Jazdzykowa Wdowa Solennie z wielkim żalem protestowała się przeciw Ucciwemu Łukaszowi Pełce któremu Woły z protestanta zaięte z chlewa swego y zagnane do swego Chlewa tenże Łukasz Pełka przyszedłszy tajemnym sposobem y Woły swoie z Chlewa wziął w tymże Chlewie na progu zapomniała protestantka czterdziestu groszy y na niego ma porozumienie że nic kto inny wziął tylko Łukasz Pełka gdyż nikogo nie było tylko On iak Woły wypuszczał. Taż Wdowa powtórnie protestuie się z Synem swoim przeciw Ucciwey Rachoniowey Wdowie y pokazała razy sinie na Łopatce prawey y na nodze Syn także dwa.""",
        "kwoty_podatki": "4 grzywny; 5 zł; 40 gr",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "105",
        "pagina": "50v",
        "data_rok": "1746 (10–12 IX)",
        "osoby_i_podmioty": "Janowa Jazdzykowa Wdowa (Uczciwa); Grzegorz Jazdzyk (syn Janowej); Rachoniowa Wdowa [Kazimierzowa Rachoniowa] (Uczciwa, aktorka / pozwana); Walenty Rachoń (syn Rachoniowej); Franciszek Potokowicz (taksator); Maciej Latoszowicz (taksator); Wawrzyniec Jaszczyk [Jazdzyk?] (obwiniony); Antoni Kępa (obwiniony); Marcin Zdyb (Pracowity, Tkacz ze wsi Rzeczycy Ziemiańskiej, obdukant); Jan Szubartowski (Sławetny, Młynarz, obwiniony); Kupcy z Węgier (świadkowie); Reina Jazdzykowa Wdowa (Uczciwa, aktorka)",
        "kategoria": "Kontrprotestacja / Szkoda w tatarce / Obdukcja tkacza z Rzeczycy",
        "opis_sprawy": "Dokończenie protestacji Janowej Jazdzykowej i kontrprotestacja Rachoniowej Wdowy z synem Walentym; wizja 35 snopów szkody w tatarce na niwie Soleckiego (W. Jaszczyk i A. Kępa); obdukcja tkacza Marcina Zdybia z Rzeczycy Ziemiańskiej pobitego przez młynarza Jana Szubartowskiego (zeznanie kupców z Węgier jadących do Lublina); dylacyja w sprawie Reiny Jazdzykowej przeciw Kazimierzowej Rachoniowej.",
        "transkrypcja": """50v.
sinie y krwią zaszłe ieden na nodze nad kolanem y na Łopatce y palec średni napuchły od uderzenia kijem taż protestantka z synem utyskuie na głowę od włóczenia za włosy y czepiec y chustkę też że protestantce wzięto.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwa Rachoniowa Wdowa z Synem Walentym protestowała się przeciw teyże Janowey Jazdzykowey którey Syn Grzegorz uderzył dwa razy kijem od którego uderzenia dwa razy sinie ieden na Łopatce lewey a drugi raz od boku do boku w poprzek sini y krwią zaszły.
Sub Eodem Actu.
Wizya Szkody w Tatarce na Niwie Soleckiego którey szkody uznali Sławetni Franciszek Potokowicz y Maciey Latoszowicz Snopów trzydzieści pięć którey szkodzie daie Winę Ucciwemu Wawrzyńcowi Jaszczykowi [Jazdzykowi?] y Antoniemu Kępie.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1746.
Obdukcyja Ucciwego Marcina Zdybia Tkacza ze wsi Rzeczyce Ziemiańskiey któren takowe pokazał razy na głowie nad Uchem lewym rana na Członek na boku prawym raz sini krwią zaszły niewielki na dwa Członki długi, na ręce lewey siniak przy kości na paznogciu któremu pobiciu daie Winę Sławetnemu Janowi Szubartowskiemu.
Sub Eodem Actu.
Zeznanie Kupców z Węgier do Lublina iadących którzy zjeżdżając z Góry do Kraśnika widzieli Chłopa we wozie którego z żoną Jachu który Chłop wadził się z Młynarzem a Żona iegoż Chłopa wołała na niego Jachu co robisz nie wadź się śmietnik iest w wozie nasza które słowa słyszeli y zeznali.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Reiną Jazdzykową Wdową Aktorką A Pozwaną Ucciwą Kazimierzową Rachoniową oto ratione pobicia Aktorki a ponieważ świadectwo na to iest którey za biwak była Sąd tedy daie dylacyją do Piątku blisko przyszłego aby świadków stawili strony y pod tę dylacyją na Termin wyżey wyrażony Pozwana aby bez Pozwu stanęła.
Sub Eodem Actu.""",
        "kwoty_podatki": "35 snopów tatarki",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "106",
        "pagina": "51",
        "data_rok": "1746 (13–16 IX); wzm. 1743",
        "osoby_i_podmioty": "Antoni Pilaszkiewicz (Uczciwy); Jakub Gorayski (Niewierny, aktor); Pawłowa Wiatrkowa (Uczciwa, pozwana); Bartłomiejowa Decykowa (Uczciwa, pozwana); Jan Charazoniak (wzm. 1743); Antoni Petrykowski (Sławetny, aktor); Wawrzyniec Jazdzyk [Jaszczyk] (Uczciwy, pozwany); Antoni Kępa (Uczciwy, pozwany); Stanisławowa Decykowa (Uczciwa, pozwana); Stanisław Decyk (nieboszczyk); Paweł Rymarczyk (wzm.)",
        "kategoria": "Wyrok gruntowy / Dług żydowski / Szkoda w tatarce",
        "opis_sprawy": "Wizja 6 snopów szkody we bnie A. Pilaszkiewicza; wyrok w sprawie J. Gorayskiego przeciw Pawłowej Wiatrkowej i Bartłomiejowej Decykowej o 85 zł długu J. Charazoniaka (nakaz zapłaty po 12 zł wobec spłacenia kwatery za 32 zł w 1743 r.); wyrok dla A. Petrykowskiego przeciw W. Jazdzykowi i A. Kępie (35 snopów tatarki i po 2 grzywny); początek sporu Pawłowej Wiatrkowej ze Stanisławową Decykową o sukcesyję po Charazoniakach.",
        "transkrypcja": """51.
Wizya Szkody we Bnie Ucciwego Antoniego Pilaszkiewicza którey szkody uznali wiyza Urzędna y Sąsiedzka Snopów sześć.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Exaltationis Sanctae Crucis Proxima Anno Domini 1746.
W sprawie y Akcyi między Niewiernym Jakubem Gorayskim A Pozwanemi Ucciwemi Pawłową Wiatrkową y Bartłomiejową Decykową oto ratione długu Jana Charazoniaka któren był za niego y Oyca Aktorowego iako którego Aktor pretenduie Złotych Ośmdziesiąt pięć na któren dług Aktor miał kartę od Charazoniakowego gruntu ażeby tego długu którego winni to tylko ćwierć iedna do teyże ćwierci należał Jan Charazoniak y Dziad Sławny Decykowey Sąd między Stronami sprawę wyrozumiawszy a ponieważ teraz Skarga stawała się nie do tego że ten Jan Charazoniak dał kartę na Całą ćwierć a nie należał tylko do iedney kwatery z którey kwatery zapłacono Złotych 32 iako zapis świadczy Pawłowey Wiatrkowey sub Actu in Vigilia Gloriosissimae Mariae Virginis Anno Domini 1743 Sąd tedy uważając iż ten dług niepodobna aby z tey Sukcessyi Charazoniakowey był zapłacony więc maią dać tylko po Złotych dwanaście Pawłowa Wiatrkowa z Bartłomiejową Decykową te zaś pieniądze maią oddać od Aktu dzisieyszego za tydzień po odebraniu zaś tych pieniędzy Jakub Gorayski ma kwitować te pomienione dwie Wdowy y dzieci ich wiecznemi czasy iako iuz niema nic do nich a resztę długu ma rewidować na osobie Charazoniaka.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1746.
W sprawie y Akcyi między Sławetnym Antonim Petrykowskim Aktorem sprawy A Pozwanemi Ucciwemi Wawrzyńcem Jazdzykiem y Antonim Kępą oto ratione spasienia Tatarki w którey uczyniono szkody według wizyi uznania snopów 35 Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Pozwani trzydzieści snopów tatarki y pięć oddali Aktorowi y za to po grzywien po przeczytanym Dekrecie maią Pozwani iść na więzienie z którego nie maią schodzić póko się nie zaręczą na który czas oddadzą według Dekretu nakazanego. Ci zaś Pozwani maią Wolne Prawo z temi których pasły się tam świnie y szkodę robiły.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Pawłową Wiatrkową Aktorką Sprawy A Pozwaną Ucciwą Stanisławową Decykową oto ratione Sukcessyi Charazoniakowskiey w którey to sprawie Stanisławowa Decykowa na teyże Sukcessyi pokazał się dług Żydowski taż Decykowa życzyła sobie ze śrzody z Stanisławem Decyk przyiął tę kwaterę w tym długu od Pawła Rymarczyka y na to byli komplanatorowie z których komplanatorów ieszcze ieden żyie Sąd między Stronami sprawę wyrozumiawszy daie dylacyją do Piątku przyszłego aby...""",
        "kwoty_podatki": "6 snopów; 85 zł; 32 zł (1743); 24 zł (2 × 12 zł); 35 snopów tatarki; 2 grzywny",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "107",
        "pagina": "51v",
        "data_rok": "1746 (16–30 IX)",
        "osoby_i_podmioty": "Pawłowa Wiatrkowa (Uczciwa); Stanisławowa Decykowa (Uczciwa); Paweł Rymarczyk (wzm.); Jan Gawlik (Uczciwy, Mularz, obdukant); Mularz Zamoyski (obwiniony); Wojciech Cielej (Uczciwy, aktor); Maciej Jaraszkiewicz (Uczciwy, pozwany); Maciej Łapka (taksator); Wojciech Kurczyk [Tkaczyk?] (taksator); Mikołaj Nowaczek (taksator); Antoni Tokarczyk (taksator); Kazimierz Ćwik (Uczciwy, manifestant); Łukasz Pełka (Uczciwy, obwiniony)",
        "kategoria": "Obdukcja / Taksa gruntu / Manifestacja o obrazę",
        "opis_sprawy": "Dokończenie dylacyi Pawłowej Wiatrkowej ze Stanisławową Decykową; obdukcya mularza Jana Gawlika pobitego przez Mularza Zamoyskiego; dylacyja w sprawie W. Cieleja przeciw M. Jaraszkiewiczowi o kwaterę pola Kaczorowską (30 zł 5 gr); taksa kwatery Kaczorowskiej na Piasku na 20 zł; początek manifestacji K. Ćwika przeciw Ł. Pełce o pomówienie o kradzież żelaza płużnego i siekiery.",
        "transkrypcja": """51v.
świadków stawili tak Aktorka na dowód iako na tey kwaterze nie było żadney długu iako zaś y Stanisławowa Decykowa ma świadectwo stawić iako tę kwaterę odebrali od Pawła Rymarczyka w długu w zasłudze swoiey to iest w zł 24. Pozwana zaś Decykowa ma stanąć bez Pozwu na Termin wyżey wyrażony.
Sub Eodem Actu.
Obdukcyja Ucciwego Jana Gawlika Mularza który takowe pokazał razy Około kijem soidwowym podbite sinie y krwią zaszłe, ręka lewa w pięści opuchła tymże kijem stłuczona któremu pobiciu daie Winę Mularzowi Zamoyskiemu na co Obdukant ma świadectwo iako bez dania okazyi był bity któren świadek żeby był nie obronił tedy y więcey razów dostał by był.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Michaeli Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwymi Woyciechem Cieleiem Aktorami sprawy A Pozwanym Ucciwym Macieiem Jaraszkiewiczem oto ratione kwatery Pola nazwany Kaczorowskiey do którey maią pretensye tak Aktorowie iako y Pozwany któren swoie pretensye pokazał który o to pretensyi obrachował Sąd lekko złotych 30 gr 5 Woyciech Cielej zaś swych pretensyi nie pokazał na piśmie zaczyn Sąd daie dylacyją do Piątku przyszłego aby Strony wzięły sobie po dwóch sąsiadach na otaxowanie kwatery Aktorowie mają stanąć do Sądu na zeznanie. Takoż w tych dniach aby sobie kazał swoie pretensye opisać y z niemi na Termin wyżey wyrażony stanął A że zaś na teyże kwaterze Pozwany zorał dwie kwatery zaczyn Sąd nakazuie aby Aktorowie odorał Pozwanemu na iego polu.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Michaeli Proxima Anno Dni 1746.
Taxa kwatery Pola Kaczorowskiey na Przedmieściu Piasku leżącey którą otaxowali Ucciwi Maciey Łapka Woyciech Kurczyk [Tkaczyk?] Mikołaj Nowaczek Antoni Tokarczyk Złotych Dwadzieścia.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Kazimierz Ćwik Solennie z wielkim żalem Manifestował się przeciw Ucciwemu Łukaszowi Pełce który zapomniawszy boiaźni Bożey y miłości bliźniego nie maiąc lica żadnego ani wiedział aby mu miał Manifestant siekierę wziąć.""",
        "kwoty_podatki": "24 zł; 30 zł 5 gr; 20 zł (taksa kwatery Kaczorowskiej)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "108",
        "pagina": "52",
        "data_rok": "1746 (30 IX – 6 X)",
        "osoby_i_podmioty": "Kazimierz Ćwik (manifestant); Łukasz Pełka (obwiniony); Wawrzyniec Łaftowicz [Łastowicz?] (Uczciwy, Kuśnierz ze wsi Świeciechowa, aktor); Jadwiga Łaftowiczówna (córka Wawrzyńca, aktorka); Jan Cieśla (Uczciwy, pozwany); Szymon Marzec (Uczciwy, zięć, delator); Wojciechowa Jazdzykowa (teściowa, obwiniona); Krzysztof Cieśla (cudzołożnik)",
        "kategoria": "Spór o krowę / Cudzołóstwo w stodole",
        "opis_sprawy": "Dokończenie manifestacji K. Ćwika przeciw Ł. Pełce; sprawa Wawrzyńca Łaftowicza kuśnierza ze Świeciechowa i córki Jadwigi przeciw Janowi Cieśli o 16 tynfów za krowę zaaresztowaną w Kraśniku (nakaz przysięgi pozwanego i zwrotu 13 tynfów); początek sprawy obyczajowej wniesionej przez Szymona Marca przeciw teściowej Wojciechowej Jazdzykowej o nierząd córki jej (żony Marca), złapanej na cudzołóstwie z Krzysztofem Cieślą w stodole.",
        "transkrypcja": """52.
żelaza płużne które powynaydował tak siekierę tak y żelaza a na Manifestanta ma porozumienie y w oczy mówi że to twoia sprawa że to ty mnie bierzesz do czego manifestant nie czuie się O które Zadanie Złodzieystwa manifestant Manifestuie się powtórnie.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sancti Francisci Confessoris Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Wawrzyńcem Łaftowiczem [Łastowiczem?] Kuśnierzem ze wsi Świeciechowa y Jadwigą Córką iego Aktorami sprawy A Pozwanym Ucciwym Janem Cieślą oto ratione krowy którą przyaresztował Pozwany w Kraśniku którą dał za tynfów Szesnaście które dał pomienioney Jadwidze która zeznała przed Sądem naszym że iey takowym sposobem Pozwany dał będący gospodarzem tamże w Świeciechowie że iakoby miał też pomienioną Jadwigę namawiać aby z nim poszła w świat do czego się Pozwany nie przyznaie. Ta zaś Jadwiga przed Sądem w Oczy wymawiała Pozwanemu żem te szesnaście tynfów wydała y odemnie wybrałeś co tylko przyznał tynfów dwa za gorzałkę y batenkik [?] a trzeciego tynfa co kazał oycu od naprawy kożucha dać. Sąd między Stronami sprawę wyrozumiawszy a ponieważ pomieniona Jadwiga słuszney racyi nie dała iako te szesnaście tynfów wydała y nie przyznał tylko tynfów trzy Pozwany co są wydane y za to się nie mogąc tedy Sąd słusznego dokumentu z stron poiąć ponieważ między niemi sprzeczka więc nakazuie Pozwanemu ażeby na dwa punkta przysiągł pierwszy punkt iako nie namawiał pomienioney Jadwigi aby z nim w świat poszła na drugi punkt iako nie więcey nie wybrał tylko trzy tynfy z tynfów szesnastu po wykonanym Juramencie ma oddać pomieniony Pozwany Jadwidze Córce swoiey tynfów trzynaście a krowę swoię aby odebrała.
Sub Eodem Actu.
W sprawie wniesioney do Sądu przez Ucciwego Szymona Marca Zięcia Ucciwey Woyciechowey Jazdzykowey któren żalił się na tęż Jazdzykową a Matkę Żony swoiey Iż dawszy mu córkę za Żonę wiedząc o tym że córka iey z Mężem źle mieszka a żadney karności iako córce nie czyni y owszem pochlebia y Zięcia biie y donosi iako się iawny występek pokazał że Cieślę przy córce a Żonie swey złapał w Stodole co się dzieie przeciw.""",
        "kwoty_podatki": "16 tynfów (3 tynfy + 13 tynfów)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "109",
        "pagina": "52v",
        "data_rok": "1746 (6–7 X)",
        "osoby_i_podmioty": "Szymon Marzec (Uczciwy); Krzysztof Cieśla (cudzołożnik); Żona Szymona Marca (cudzołożnica); Wojciechowa Jazdzykowa (teściowa, obwiniona); Franciszek Panczyk (Sławetny, Vice-Cechmistrz Kunsztu Szewskiego, manifestant); Kazimierz Młynarski (Uczciwy, obwiniony); Mikołaj Okoń (Sławetny, 1mus testis); Rusin dziegciarz (wzm.)",
        "kategoria": "Wyrok za cudzołóstwo / Manifestacja i inkwizycja cechowa",
        "opis_sprawy": "Wyrok w sprawie cudzołóstwa: Krzysztof Cieśla skazany na 30 plag, żona Szymona Marca na 50 plag rózgami we dworze, a matka Wojciechowa Jazdzykowa na 4 grzywny sądowi za chodzenie z córką na tańce po gospodach; manifestacja i inkwizycja Vice-Cechmistrza szewskiego Franciszka Panczyka (świadek Mikołaj Okoń) przeciw Kazimierzowi Młynarskiemu o pobicie w twarz, ciągnięcie za czuprynę i rozsypanie 3 tynfów jego żonie.",
        "transkrypcja": """52v.
Bogu że takowy występek cudzołóstwa powinien bydź śmiercią karany. Za któren występek Sąd nakazuie aby tenże Krzysztof Cieśla wziął plag Trzydzieści ta zaś Marcowa Żona aby wzięła rózgami plag pięćdziesiąt we dworze tymże występcom przykazania Bożego Sąd nakazuie aby się więcey nie schodzili na żadne konwersacyje ani pijatyki. A że zaś Matka wiedząca o tym że córka występna a za te występki nie karała y owszem w miast kary pobłażała za co ma dać Sądowi Grzywien Cztery także że i zio [z nią] na którego się pokazało że z Żoną na gospody chodzi tańcować pozwoli z czego się wszelka swowola wsczyna za co ma dać Sądowi grzywien cztery.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Franciszek Panczyk Vice Cechmistrz Kunsztu Szewskiego Solennie z wielkim żalem protestował się przeciw Ucciwemu Kazimierzowi Młynarskiemu który protestantowi bez dania okazyi za czuprynę włóczył y żonę rozczepił y w zęby zbił y dwa razy pięścią uderzył siedm po twarzy uczynił od którego włóczenia za czuprynę na kark protestanta utyskuie y w tey brawie Małżonce z zapazuchy pieniądze wypadły rozsypały się z których tynfów trzy zginęło na co ma protestant świadectwo.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Francisci Confessoris Proxima Anno Dni 1746.
Na Instancyją Sławetnego Franciszka Panczyka Vice Cechmistrza Kunsztu Szewskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Sławetny Mikołay Okoń zeznał któren lubo przy tey bitwie nie był ale przed nim Rusin dziegciarz zeznał iako się stało że naprzód dał Kazimierz Młynarski Panczykowi mówiąc do niego że ia grzywny dał a tyś nie dał Franciszek Panczyk rzekł co ci do tego, skoczywszy Młynarski do Panczyka pchnął aż wznak upadł z którego popychania było do trzeciego razu potym tenże Młynarski namówił ćwików ażeby bili Panczyka sam Młynarski za czuprynę włóczył nie tylko iego ale y żonę rozczepił y pchnął aż o ziemię padła y pieniądze iey na ziemię wypadły które się po ziemi rozsypały niektórzy z sumienia dobrego co zebrali.""",
        "kwoty_podatki": "30 plag; 50 plag; 4 grzywny (×2); 3 tynfy",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "110",
        "pagina": "53",
        "data_rok": "1746 (7–11 X)",
        "osoby_i_podmioty": "Mikołaj Okoń (świadek); Antoni Okoń (wzm.); Pawłowa Wiatrkowa (Uczciwa, aktorka); Bartoszowa Decykowa (Uczciwa, aktorka); Stanisławowa Decykowa (Uczciwa, pozwana); Stanisław Decyk (nieboszczyk); Paweł Rymarz (wzm.); Franciszek Panczyk (Sławetny, aktor); Kazimierz Młynarski (Uczciwy, pozwany); Antoni Latoszowicz (Uczciwy, aktor); Niewierna Eliaszowa (aktorka); Józefowa Latoszowiczowa Wdowa (Sławetna, pozwana); Maciej Latoszowicz (Sławetny, wzm.)",
        "kategoria": "Spadek i długi / Pobicie / Kontrakt najmu",
        "opis_sprawy": "Dokończenie zeznań M. Okonia (Antoni Okoń dostał kilka policzków za obronę); wyrok w sprawie Pawłowej Wiatrkowej i Bartoszowej Decykowej przeciw Stanisławowej Decykowej (nakaz zapłaty 4 zł dla Wiatrkowej z sumy za kwaterę); dylacyje w sprawach F. Panczyka oraz A. Latoszowicza przeciw K. Młynarskiemu; początek sprawy Niewiernej Eliaszowej przeciw Sławetnej Józefowej Latoszowiczowej Wdowie o kontrakt najmu mieszkania na zimę za 24 zł.",
        "transkrypcja": """53.
to y oddali a nie którzy to zebrawszy poszedł gdyż się y Żydzi zbierali co w tey okazyi Antoniemu Okoniowi dostało się że wziął kilka policzków za to że bronić chciał.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwemi Pawłową Wiatrkową y Bartoszową Decykową Aktorkami A Pozwaną Ucciwą Stanisławową Decykową oto ratione Sukcessyi po Charazoniaku na dług Żydowski ieszcze któren dług iest Dekretem osądzony ażeby płaciły Aktorce po Złotych dwanaście do których 24 Złotych płacenia Aktorki pretenduią aby była Pozwana przykładem trzecim groszem z tey kwatery którą się iey Mężowi dostała w podziale, na co Pozwana świadectwo stawiła iako był dług na tey kwaterze y Mąż iey Nieboszczyk Stanisław Decyk do wytrzymania dał był staię siedmioro Nieboszczykowi Pawłowi Rymarzowi. Sąd między Stronami sprawę wyrozumiawszy a ponieważ Aktorki nie maią świadectwa iako długu nie było na tey kwaterze Stanisławowey Decykowey y potrzeba by Aktorkom Sumieniem poprawić iako był dług zaczyn unikając obrazy Panu Bogu nakazuie Stanisławowey Decykowey ażeby na koszta dała Pawłowey Wiatrkowey Złotych Cztery ponieważ Ona wszystkie koszta musiała zastępować a to z tey racyi że otrzymali tę kwaterę z chałupką w którey mieszkali lat kilkanaście.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Panczykiem Aktorem A Pozwanym Ucciwym Kazimierzem Młynarskim oto ratione pobicia Aktora a ponieważ z strony Pozwanego świadectwo nie było zaczyn Sąd daie dylacyją Stronom do środy przyszłey aby Pozwany swoich świadków stawił y sam też Pozwany aby pod temi Terminami bez Pozwu stanął.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Antonim Latoszowiczem Aktorem A Pozwanym Ucciwym Kazimierzem Młynarskim oto ratione zapłaty za Oranie co Syn Aktorów orał nie wespół na polu Pozwanego a ponieważ syn niestanął do zeznania iakim sposobem orał z Pozwanym zaczyn Sąd daie dylacyją do środy przyszłey aby syna stawili y Pozwany aby bez pozwu stawił.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Hedvigis Virginis et Martyris Proxima Anno Dni 1746.
W sprawie y Akcyi między Niewierną Eliaszową Aktorką A Pozwaną Sławetną Józefową Latoszowiczową Wdową ratione pomieszkania w Chałupie Pozwaney o które się Aktorka zgodziła z Pozwaną przez Zimę siedzieć do Świętego Woyciecha y ukontraktowali z sobą przy Sławetnym Macieiu Latoszowiczu za Złotych 24 do czego pomieszkania przy kontrakcie pięć...""",
        "kwoty_podatki": "24 zł (2 × 12 zł); 4 zł; 24 zł (najem mieszkania)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "111",
        "pagina": "53v",
        "data_rok": "1746 (11–12 X)",
        "osoby_i_podmioty": "Niewierna Eliaszowa (aktorka); Józefowa Latoszowiczowa Wdowa (Sławetna, pozwana); Maciej Jaraszkiewicz (Uczciwy, aktor); Maciej Cielej (Uczciwy, pozwany); Wojciech Cielej (wzm.); Katarzyna Kaczorówna (żona M. Jaraszkiewicza, zbiegła)",
        "kategoria": "Kontrakt najmu / Spór majątkowy po ucieczce żony",
        "opis_sprawy": "Wyrok w sprawie Niewiernej Eliaszowej przeciw Józefowej Latoszowiczowej Wdowie (zwrot 10 zł i prawo zatrzymania komory do zapłaty); wyrok w sprawie M. Jaraszkiewicza przeciw M. i W. Cielejom o 32 zł i szkodę po ucieczce żony aktora Katarzyny Kaczorówny z dwoma żołnierzami (przyznanie intromisyi do połowy kwatery pola za 15 zł).",
        "transkrypcja": """53v.
ziół [?] Pozwana Aktorce komorę na schowanie od którey to wzięła u aktorki na tę zgodę dała Aktorka Pozwaney Złotych 12 temu tedy Pozwana z kontraktu niedotrzymania gdyż innego Żyda przyjęła Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwaney ponieważ Pozwana kontraktu nie dotrzymała za co powinna była bydź Grzywnami y Więzieniem karana gdyż y wszystkie pieniądze co miała nie powinna była zawodzić y swaru między ludźmi czynić Za który zawód y niedotrzymanie słów swoich ma oddać Aktorce Złotych dziesięć w których Aktorka ma trzymać komorę za swym kluczem dotąd póko Pozwana nie odda Złotych dziesięciu po odebraniu Złotych dziesięciu ma Aktorka oddać komorę y ustąpić z niey.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Hedvigis Proxima Anno Dni 1746.
W sprawie toczącey się z dylacyi między Ucciwym Macieiem Jaraszkiewiczem Aktorem A Pozwanymi Ucciwym Macieiem Cieleiem oto ratione pretensyi który to Sąd uznał Aktorowych Zło: 31 na dekrecie zaś Woyciecha Cieleia dał Sąd dylacyją aby był pokazał pod regestrem swoie pretensye których według dylacyi nie pokazał Sąd tedy między Stronami sprawę wyrozumiawszy Sąd czyni winnym Woyciecha Cieleia że swych pretensyi nie pokazał Ale uznawszy słuszne pretensye Aktorowe że Jego Żona Katarzyna Kaczorówna z Aktorem ożeniwszy się według przysięgi swoiey z Mężem po Bożemu nie mieszkała Taż Kaczorówna namówiwszy się iako niecnota ze dwiema Żołnierzami poszła w świat Mężowi zawiązawszy świat y Jego fortunę którą miał po Żonie Nieboszczce pozabierawszy z temiż Żołnierzami w świat poszła Za które słuszne od Sądu przyznane Aktorowi Jego pretensye nakazuie aby z tey kwatery pola dał Maciey Cielej Aktorowi bez Obrazy Pana Boga Zło: piętnaście do którey kwatery w swych preten-""",
        "kwoty_podatki": "12 zł; 10 zł; 31 zł; 15 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "112",
        "pagina": "54",
        "data_rok": "1746 (12 X)",
        "osoby_i_podmioty": "Maciej Jaraszkiewicz (Uczciwy, aktor); Maciej Cielej (Uczciwy, pozwany); Wawrzyniec [Niewierny?] Iysioł [Iysieł?] Lewkowicz (aktor); Jędrzej Potokowicz (Uczciwy, pozwany); Kazimierz Młynarski (Uczciwy, instancyonujący); Antoni Okoń (Uczciwy, 1mus testis); Franciszek Panczyk (Sławetny, obwiniony); Barankowicz (wzm.); Antoni Szulciński (wzm.); Marcin Sadowski (Uczciwy, 2dus testis); Panczykowa (wzm.)",
        "kategoria": "Intromisja / Dług / Inkwizycja cechowa",
        "opis_sprawy": "Zakończenie wyroku M. Jaraszkiewicza przeciw M. Cielejowi (15 zł i intromisja do połowy kwatery); wyrok dla Iysioła Lewkowicza przeciw J. Potokowiczowi o 8 zł; inkwizycya na instancyję K. Młynarskiego przeciw F. Panczykowi (świadkowie Antoni Okoń i Marcin Sadowski) o bójkę i kłótnię w gospodzie; dylacyja do piątku na zeznanie A. Szulcińskiego.",
        "transkrypcja": """54.
syjach wolno mu będzie wziąć Intromissyją do połowy tey Sąd przy puszcza Intromissyi które Zło: 15 aby in instanti przy Sądzie wyliczył Aktorowi.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Iysiełem Lewkowiczem Aktorem A Pozwanym Ucciwym Jędrzeiem Potokowiczem oto ratione winnych Złotych ośmiu Aktorowi Sąd nakazuie ażeby Pozwany od Aktu dzisieyszego za tydzień oddał Zło: ośm po wyszłym Terminie inquantum Pozwany by nie oddał za tę pań [winę] będzie wsadzony do więzienia y siedzieć będzie dotąd póko nie będą oddane Zło: ośm Aktorowi.
Sub Eodem Actu.
Na Instancyją Ucciwego Kazimierza Młynarskiego Wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Ucciwy Antoni Okoń to zeznał żem słyszał od Franciszka Panczyka te słowa na Kazimierza Młynarskiego że mówił mu mówił ten Huncwot przez całą Zimę otrzymował od niego u szlachty siedząc y zaimał w domowym u Barankowicza, a Onemu się nie przepuściły partycyine pieniądze które Partyje urznął z mieszkiem Partyje a iam rzekł do Franciszka Panczyka day pokój nie dokazuiesz tego y sprzeczając się oto przy Antonim Szulcińskim założyliśmy się y ten Zakład przeciął Antoni Szulciński przy tymże Zakładzie wymówił te słowa Franciszek Panczyk że ia iemu dokażę co więcey Co strony bitwy tego zeznawać nie mogę bom był podpitym y wyszedłem do sieni.
Sub Eodem Actu.
2dus Testis Ucciwy Marcin Sadowski zeznał żem słyszał od Franciszka Panczyka te słowa które mówił Kazimierzowi Młynarskiemu że on iest nizimszkiem z tego słowa pochwycili się z sobą za czupryny y wepchnął Młynarski Panczyka w okno którego bił a gwałtu wołał a co zaś w sieni stało się tegom nie widział na oczy moie alem słyszał co pieniądze rozsypała Panczykowa y słyszałem krzyk od niey mówiący moie pieniądze.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Panczykiem y Ucciwym...""",
        "kwoty_podatki": "15 zł; 8 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "113",
        "pagina": "54v",
        "data_rok": "1746 (12–14 X)",
        "osoby_i_podmioty": "Franciszek Panczyk (Sławetny, aktor); Kazimierz Młynarski (Uczciwy, pozwany / instancyonujący); Antoni Szulciński (Uczciwy, świadek); Antoni Okoń (wzm.); Panczykowa (żona Franciszka)",
        "kategoria": "Inkwizycja / Wyrok za pobicie i obrazę",
        "opis_sprawy": "Dylacyja w sprawie F. Panczyka z K. Młynarskim, zeznanie A. Szulcińskiego (o sprzeczce i zakładzie o kradzież słomy, owsa, siana i o partykę w cechu) oraz wyrok: F. Panczyk skazany na 2 grzywny pozwanemu, 2 sądowi i 1 dzień więzienia za zakładanie się w gospodzie; K. Młynarski na 4 grzywny aktorom, 2 sądowi i 1 dzień więzienia za pobicie i rozsypanie pieniędzy.",
        "transkrypcja": """54v.
Kazimierzem Młynarskim daie Sąd dylacyją do Piątku blisko przyszłego aby temi Terminami Strony stawiły Ucciwego Antoniego Szulcińskiego któren był przy Zakładzie do Zeznania Pozwany zaś aby stanął bez Pozwu.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sanctae Hedvigis Virginis et Martyris Proxima Anno Dni 1746.
Na Instancyją Ucciwego Kazimierza Młynarskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
Ucciwy Antoni Szulciński zeznał że siedząc na gospodzie w tym posiedzeniu byli Franciszek Panczyk y Antoni Okoń y zgadali się między sobą o Kazimierzu Młynarskim że mówił Panczyk na Młynarskiego że On nie powinien by robić rzemiosła a Antoni Okoń pytał się dlaczego y powiedział Franciszek Panczyk że iakoby mnie kradł słomę z Chałupy zmyszoney y niekozoney owies y siano A Okoń powiedział że mu tego nie dokażesz y przy mnie oto się założyli mówiąc Panczyk że mam takowego co mu dokażę y sam ten zakład przeciął także Panczyk y temi słowami wymówił się że ukradł y pieniądze Partyce którą w Cechu oddawał alem przy hałasie nie był kiedy się między sobą pobili.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Panczykiem Aktorem Sprawy A Pozwanym Ucciwym Kazimierzem Młynarskim oto ratione pobicia Aktora na gospodzie y małżonki iego y pieniędzy rozsypania iako się z Inkwizycyi pokazało gdyż widząc dobrze Pozwanego za nim gadał y zakładał się że mu dokaże Złodzieystwa czego był nie powinien na Gospodzie gadać ani się zakładać a ieżeli co miał Aktor do Pozwanego iaki Aktor albo krzywdę iaką powinien był Sądownie na niego żalić się a na gospodzie nie publikować się ani się zakładać A lubo Aktor o Pozwanym gadał y zakładał się którą publikę będąc blisko słyszał iednak nie powinien był o to na gospodzie upominać się ale rozsądzić się lub w Cechu lub w Urzędzie czego obiedwie Strony nie uważały ale hałas y bitwę między sobą uczyniły a broń Boże było na tenczas Skaleczenia iakiego Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyją przesłuchawszy Obiedwie Strony winnemi czyni y za tę pań [winę] nakazuie Aktorowi aby dał Pozwanemu za iego publikę Grzywien dwie y Sądowi Grzywien dwie y Więzienia aby dzień siedział, Pozwany zaś za pobicie Aktora y iego Małżonki tudzież pieniędzy rozsypanie ma dać Aktorom Grzywien cztery Sądowi Grzywien dwie y więzienia dzień aby sie-""",
        "kwoty_podatki": "2 grzywny (×3); 4 grzywny",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "114",
        "pagina": "55",
        "data_rok": "1746 (8 X)",
        "osoby_i_podmioty": "Szymon Marszałkowski [Marszałek] (Sławetny Wójt i Sędzia przysięgły); Szymon Szankiewicz (Sławetny Rezydent); Antoni Petrykowski (Sławetny Burmistrz); Antoni Potokowicz (Sławetny Ławnik); Jan Szubartowski (Sławetny Ławnik); Andrzej Sadłowski (Sławetny Pisarz przysięgły); Sebastyan Bandos (Pracowity, Gospodarz Dworski Rzeczycki, 1mus testis); Imć Ksiądz Proboszcz Kraśnicki (wzm.); Anna Łyżwina (córka Maćka Łyżwy, obwiniona); Maryna (młodsza siostra Anny); Maciek Łyżwa (ojciec Anny, wzm.)",
        "kategoria": "Świętokradztwo (Rzeczyca Księża) / Inkwizycja",
        "opis_sprawy": "Początek inkwizycji w sprawie ukradzenia i połamania krucyfiksu z kościoła w Rzeczycy Księżej (spisana 8 X 1746 w domu Wójta Szymona Marszałka w obecności Sz. Szankiewicza, A. Petrykowskiego, A. Potokowicza, J. Szubartowskiego i A. Sadłowskiego): zeznanie 1. świadka Sebastyana Bandosa, gospodarza dworskiego rzeczyckiego, o złapaniu Anny Łyżwiny i znalezieniu w komorze u jej siostry Maryny 18 snopów pszenicy, flaszeczki gorzałki oraz prawej nogi od krucyfiksu zasuniętej deseczkami.",
        "transkrypcja": """55.
Inkwizycyja o Ukradzenie Crucifixu z Kościoła w Rzeczycy Xiężey y połamanie Jego.
Działo się w Kraśniku w Domu Sławetnego Szymona Marszałkowskiego Wóyta y Sędziego przysięgłego Kraśnickiego przy bytności Jego także Sławetnego Pana Szymona Szankiewicza Rezydenta natenczas Antoniego Petrykowskiego Burmistrza, także przy bytności Sławetnych Antoniego Potokowicza, Jana Szubartowskiego Ławnikach y Andrzeia Sadłowskiego Pisarza przysięgłego Mieyskiego Kraśnickiego Dnia Ósmego Października Roku Pańskiego 1746.
1mus Testis Pracowity Sebastyan Bandos Gospodarz Dworski Rzeczycki pod przysięgą poklęknąwszy y położywszy dwa palce na Crucifixie wypełniwszy Jurament te słowa zeznał Będąc wsadzona do więzienia z Rozkazu IMci Xiędza Proboszcza Kraśnickiego o pewną akcyją imieniem nazwana Anna Łyżwina z którego uszła Ja boiąc się Pana swego szukałem teyże Anny, nie mogąc się o niey wprótce dowiedzieć, wzięto do więzienia iey Siostrę Młodszą Marynę, taż Anna przyszła do trzeciey Siostry Krystyny po chusty swoie, a ia idąc z ławy postrzegłem y miałem ią na Oku gdzie się obróci, a taż Krystyna dała znać do Dwora przez dziewczynę do Oyca swego y iey oyca, aby mi ociec powiedział o niey, a ia też szedłem iuz po nią z Ludźmi, w tym przybiega Chłopiec przeciw mnie daiący znać od Czwartey Siostry mówiąc te słowa do mnie podźcie czym prędzey bo iey Mardza nie da rady, przybiegłszy ia z Ludźmi y złapałem ią y wsadziłem do Więzienia. A w tym widzę iż Mąż iey Zboże po innych Sąsiadach żyto roznosi boiąc się hałasu od Pana kazałem Dworskiemu Parobkowi zaiechać y sam wsiadłem na Wóz y brałem to Zboże co było, które Zboże na ieden Wóz zabrałem y pszenice było snopów Ośmnaście w Komorze y to włożyłem na wóz, potym wróciwszy się nazad do Komory szukałem ieżeli czego więcey nie masz szukając w komorze napadłem w kącie zasunięte deseczkami na ziemi Nogę Prawą od Crucifixa w tym zmartwiałem y z parobkiem do którego rzekłem potrzeba to wziąć, wziąwszy położyłem na wozie. Więcey szukając ieszcze nalazłem flaszeczkę w Izbie na szafie z trochę gorzałki którey mogło bydź z półkwaterki. Jeszcze Mąż tę gorzałkę y z flaszeczką.""",
        "kwoty_podatki": "18 snopów pszenicy",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "115",
        "pagina": "55v",
        "data_rok": "1746 (8 X)",
        "osoby_i_podmioty": "Sebastyan Bandos (1mus testis); Garowy (wzm.); Maciey Skrzypek (Pracowity, Parobek Dworski, 2dus testis); Maciek Łyżwa (wzm.); Franciszek Mazurek (Pracowity, 3tius testis)",
        "kategoria": "Świętokradztwo (Rzeczyca Księża) / Inkwizycja",
        "opis_sprawy": "Dokończenie zeznań S. Bandosa o niezwykłym zatrzymaniu się koni pod górką przy wywożeniu zboża wraz z nogą od krucyfiksu (" + "dopóki nie zdjęto nogi od krucyfiksu z wozu, konie nie mogły ruszyć" + "); zeznanie 2. świadka Macieja Skrzypka (parobka dworskiego) oraz początek zeznania 3. świadka Franciszka Mazurka.",
        "transkrypcja": """55v.
chciał mi wziąć, iam mu też dał mówiąc do niego że twoia praca może bydź to wypiy y wziął odemnie y napił się, iam ostatek wziął, y kazałem Parobkowi iechać do Dwora y sam poszedłem przyiechawszy pod Dwór w pół góry nie mogły konie daley puiść kazałem po tym trzeciego Konia zaprząc także nie mogły konie ruszyć, y Czwartego Konia zaprzężono nie mogły ruszyć po tym kazałem tego Zboża ułożyć na Ziemię półkopy, y tę Nogę od Crucifixa zdjęliśmy, y poszły konie trochę daley w górę, powtórnie pokładliśmy to półkopy Zboża na wóz y Nogę od Crucifixa y wyiechałem w górę, przeiechawszy przez podwórze y przez progi, ku stodołom na takąż górkę będąc, stanęły konie pod tą górką y ruszyć nie chciały, po tym ia rzekłem Nayświętsza Matko czy nam iusz Pan Bóg nie da tego Zboża do dworu gadając z sobą z Garowym te słowa rzekłem do niego czy syno to drzewo ciąży a Garowy odpowiedział albo mówcie że to może bydź że to drzewo ciąży Parobek wlazszy na Wóz nie zaciąży mi y zdjął tę Noszkę z Wozu y karubek próżny. Ja trzymaiąc tę Noszkę pod pachą źle mi było konie pognać, położyłem ią na laszczastym płocie, tylko co zawołałem na konie zaraz konie poszły aż do samey Stodoły, wróciwszy się z Stodoły tę Noszkę y tę gorzałkę schowałem do Szpichlerza.
2dus Testis Pracowity Maciey Skrzypek Parobek Dworski Młodzian Sub Juramento zeznał Iż ia Zaiechawszy z Wozem po Zboże z gospodarzem Maćka Łyżwy do iego Chałupy za Żonę co uciekła z Więzienia tom widział że gospodarz iusz pokładłszy Zboże na wóz po tym poszedł szukać ieżeli czego więcey nie masz, ia idąc z dworu ku niemu do Izby aż On wynosi z Komory noszkę od Crucifixa mówiąc gospodarz te słowa a owa y to się zda wziąć to potrzeba. Po tym iadący ze Zbożem w pół góry Konie stanęły y nie chciały ruszyć ażesmy Zboża ułożyli na ziemię y tę nóżkę zdjęli dopiero poszły konie daley, po tym znowu pokładliśmy Zboże y tę noszkę ułożyliśmy, y konie poszły y przeiechaliśmy przez podwórze, przyiechawszy w górkę ku Stodołom znowu stanęły wlazłem na Wóz z rozkazu gospodarskiego y zdjąłem noszkę z woza podałem garowemu a Garowy podał Gospodarzowi, gospodarz tę noszkę położył na płocie w tym konie poszły aż na samo Gumno.
3tius Testis Pracowity Franciszek Mazurek Sub Juramento zeznał Iż idąc ze wsi zawołał mnie gospodarz mówiąc do mnie te słowa podź no y ty nam pomóc wyiechać, y przyszedłszy do nich rzekli do mnie gospoda...""",
        "kwoty_podatki": "półkopy zboża",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "116",
        "pagina": "56",
        "data_rok": "1746 (8–11 X)",
        "osoby_i_podmioty": "Franciszek Mazurek (3tius testis); Jan Surma (Pracowity z Rzeczycy Księżej); Stanisław Bryczek (Pracowity z Rzeczycy Księżej); Franciszek Skrzypek (Pracowity z Rzeczycy Księżej); Kasper Zigda (Pracowity z Rzeczycy Księżej); Jan Liska (Pracowity z Rzeczycy Księżej); Jakub Krupka (Pracowity z Rzeczycy Księżej); Grzegorz Krupka (Pracowity z Rzeczycy Księżej); Michał Welak (Pracowity, świadek); Mateusz Towarzysz (wzm.); Anna Łyżwina (obwiniona); Jan Skrzypek (obwiniony); Katarzyna Dudkowa (stara niewiasta, obwiniona); Chana (wzm.)",
        "kategoria": "Świętokradztwo (Rzeczyca Księża) / Konfesaty dobrowolne",
        "opis_sprawy": "Dokończenie zeznania F. Mazurka; zeznanie gromady wsi Rzeczyca Księża (J. Surma, S. Bryczek, F. Skrzypek, K. Zigda, J. Liska, J. Krupka, G. Krupka), że krucyfiks stał na ołtarzu przez kilkanaście lat; zeznanie M. Welaka o odnalezieniu połamanego krucyfiksu w babińcu 24 IX; pierwsze konfesaty dobrowolne Jana Skrzypka (nieprzyznanie się) i Katarzyny Dudkowej (przyznanie do zdjęcia nogi w babińcu dla Anny).",
        "transkrypcja": """56.
y z parobkiem iusz my się tu nie blizu w tę górę biiemy a nie możemy wyiechać y w pół góry ułożyliśmy Zboża na ziemię, y Noszkę od Crucifixa z Snopkiem takżeśmy ułożyli, y złożywszy z tego Mieysca daley poiechaliśmy, potymeśmy to Zboże nazad pokładli y tę Noszkę z Snopkiem y poiechaliśmy aż przez podwórze, blisko Stodoł w górkę małą Konie z nowo w wozie zaprzężonych stanęły. potym gospodarz rzekł do mnie czy nie to drzewo ciąży, iam odpowiedział albo mówcie może y to bydź w tym razie wlazł parobek na Wóz y podał tę Noszkę Gospodarzowi mówiąc a to gospodarzowi, a Gospodarz położył na płocie na Konie zawoławszy konie zaraz poszły aż do stodoły, potym się gospodarz wrócił z Stodoły wziął tę Noszkę y zaniósł do Szpichlerza.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Hedvigis Virginis et Martyris Proxima Anno Domini 1746.
Przed tymże Urzędem Osobiscie stanąwszy pracowici Jan Surma Stanisław Bryczek Franciszek Skrzypek Kasper Zigda Jan Liska Jakub Krupka Grzegorz Krupka zeznali y z innemi Sąsiadami swemi że ten Crucifix który iest połamany stał w kościele na Ołtarzu przez Lat kilkanaście y nie wiemy kto go wyniósł do Babińca.
Pracowity Michał Welak Sub Juramento zeznał Iż szedłem do lasa w dzień Sobotni to iest dnia 24 Września w tym Mateusz Towarzysz gonił Annę Łyżwinę która uszła z Więzienia y na mnie wołał abym mu pomógł gonić y łapać On ze w inną stronę poszedł a ia wstąpiłem do Kościółka patrząc ieżeli się nie schowała w Kościółku y wlazłem na Babiniec upatrując wszędy y nie było iey. Wlazszy z babińca zdało mi się pozrzeć w kąt w babińcu aż ten Crucifix w kącie stał bez nóg tylko noga iedna ustrącona na boku leżała a drugiey nie było.
Jan Skrzypek będąc pytany na Konfessatach dobrowolnych ieżeli czego iest wiadomy strony Crucifixu połamania y Czarostwa do niczego nie przyznał się mówiąc że o niczym anim wiedział anim słyszał aż dopiero teraz.
Katarzyna Dudkowa Stara Niewiasta na Konfessatach dobrowolnych zeznała żem Crucifix zdjęła w babińcu y była iusz iedna Noga odłamana, Anna mnie prosiła aby iey przyniosła y ia iey też dała ale nie wiedziałam na co.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "117",
        "pagina": "56v",
        "data_rok": "1746 (11–17 X)",
        "osoby_i_podmioty": "Anna Łyżwina (obwiniona); Maryna (siostra Anny, obwiniona); Jan Skrzypek (obwiniony); Katarzyna Dudkowa (obwiniona)",
        "kategoria": "Świętokradztwo / Konfesaty dobrowolne",
        "opis_sprawy": "Drugie i trzecie konfesaty dobrowolne (17 X 1746): Anna Łyżwina zeznaje, że babka Katarzyna Dudkowa dała jej nóżkę z krucyfiksu i padalca ususzonego w piecu, każąc skrobać i wsypywać w gorzałkę przeciw mężowi (lecz mu nie dawała pić); Maryna zeznaje o kolanku od krucyfiksu przyniesionym przez babkę; Jan Skrzypek oskarża babkę Dudkową o czary; Katarzyna Dudkowa broni się, mówiąc o nędzy i ubóstwie.",
        "transkrypcja": """56v.
Anna Łyżwina będąc pytana dobrowolnie zeznała że mi babka dała tę nóżkę y padalca, iam z tey nogi naskrobałam y wsypałam w gorzałkę alem Mężowi nie dawała pić, także y padalca tom ia w piecu suszyć ułożyłam ale nie miała ta w gorzałkę.
Maryna zeznała żem ia babki nie prosiła aby mi przynosiła ieno mi sama przyniosła kolanko od Crucifixu y tak mi przyniosła tak że to ty tam zażegnasz a nim skrobała z niego tylko tak iusz było poskrobane.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Lucae Evangelistae Proxima Anno Domini 1746.
Na Trzecich Konfessatach Jan Skrzypek będąc pytany ieżeli wie o czym do żadney okazyi nie przyznał się ani namowy, tylko strofuie Córki swoie y bada się to wszystko składaiąc na Babkę Czarownicę że ona nas do tego przywiodła, W więzieniu siedząc tom słyszał co sobie w Oczy wymawiały Babka z Anną na coś ty mnie przyniosła mówiła Anna do Babki a Ona odpowiedziała na coś mi kazała przynieść y kazałaś mi skrobać y w gorzałkę sypać y nie dawać Mężowi twemu Głuchomu alias nie mówić aż w piątek na czczo.
Katarzyna Dudkowa zeznała że ia będąc w Ubóstwie Anna obiecywała mi siły dać y kazała mi przynieść z Figury nóżkę tam iusz w babińcu zdybałam iusz połamany Crucifix y wzięłam y dałam iey alem nic nie kazała czynić.
Anna Łyżwina zeznała że iak tę Mąż móy pobił y nękał poczęłam pisać gdybym iey mogła czym zgubić, w drugi czwartek przyniosła nóżkę od Crucifixa y kazała uskrobać w tenże dzień przed wieczorem kazała iam zaś uskrobała y wsypałam w gorzałkę, alem tego pić Mężowi nie dawała y nic więcey nie mieszałam, Strony zaś padalca zeznała że z Miasta idąc na drodze znalazła kawałek padalca y przyniosłam w piątek do Chałupy, y tego padalca kazała mi babka ususzyć y mieć dać w gorzałkę z tym com ia uskrobała z niego rano.
Maryna zeznała że mi babka dała kolanko od Crucifixa którey prosiłam o to y ia sama nie wiedziałam na co mi dała, y to kolanko w izbie włożyłam za stragarz a nie skrobałam go tylko mi takie poskrobane oddała. A iak mi dawała to mi powiedziała że ia sama będę wiedziała co z tym czynić.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "118",
        "pagina": "57",
        "data_rok": "1746 (19 X)",
        "osoby_i_podmioty": "Katarzyna Dudkowa (obwiniona); Anna Łyżwina (obwiniona); Maryna (siostra Anny, obwiniona); Jan Skrzypek (obwiniony)",
        "kategoria": "Świętokradztwo / Konfesaty dobrowolne (IV)",
        "opis_sprawy": "Czwarte konfesaty dobrowolne (19 X 1746): Katarzyna Dudkowa przed sądem przyznaje, że zdjęła krucyfiks z ołtarzyka w kościele na mszy świętej, gdy spadł z ołtarzyka, ułamała nogę i schowała na tydzień; Anna Łyżwina i Maryna obciążają babkę; Jan Skrzypek podtrzymuje niewinność.",
        "transkrypcja": """57.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Lucae Evangelistae Proxima Anno Dni 1746.
Na Czwartych Konfessatach dobrowolnych Katarzyna Dudkowa którey Sąd przedstawiał męki jakie będzie cierpieć, to zeznała iż mnie prosiła Anna Łyżwina abym iey przyniosła, a tego proszenia było przez Lato obiecuiąc mi na grzędę iak mi kądziołkę da, iam też w Święty Jan poszłam na Mszą Świętą y ten Crucifix spadł z Ołtarzyka y iak spadł nadrąciło się ucho do reszty ułamałam, y wzięłam z apazuchy, y chowałam to przez tydzień po tym dałam Annie we Czwartek mówiąc do mnie te słowa idź aże teraz przynieść cię bo poszedł móy Mąż głuchy po gorzałkę, a tom trzymała w skrzyni przyniósłszy z kościółka.
Anna Łyżwina powiedziała żem prosiła Dudkowey o kawałek Crucifixa aby mi przyniosła ale ni Ona sama na to mi radziła widząc że się z mężem często wadzi o com iey dwa razy prosiła, y przyniosła mi iam też wzięła od niey tę nóżkę skrobałam przy tym skrobaniu była y ona, na ten czas móy Mąż przyniósł sobie gorzałki y połowę wypił, a drugą połowę zostawił, iam też z tey nóżki com uskrobała wsypałam w resztę tey gorzałki ale iey nie pił, Idący z Miasta znalazłam Padalca w Niedzielę na drodze nieżywego y iam mu ogon ucięła, przyniosłam do chałupy y włożyłam w piec żeby usechł y miałam go włożyć w gorzałkę bo mi ta Babka tak naraiła, Alem Marynie Siostrze swoiey ani Oycu nie powiadała bo by mnie był skarcił.
Maryna zeznała żem ia Babki nie prosiła o to kolanko tylko mi ona sama przyniosła mówiąc te słowa schoway że to a ia tobie sama poradzę y nie wiedziałam co to za węgieł który leżał od Czwartku a w drugim Czwartku ia sama oddała iak po mnie gromada przyszła alem nie skrobała z niego nic.
Jan Skrzypek zeznał żem o niczym nie wiedział gdyż ia z niemi nie w kupie siedział, ieszcze napominał aby z sobą w zgodzie żyli.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "119",
        "pagina": "57v",
        "data_rok": "1746 (19 X)",
        "osoby_i_podmioty": "Katarzyna Dudkowa (obwiniona); Anna Łyżwina (obwiniona); Maryna (siostra Anny); Jan Skrzypek (ojciec, wzm.)",
        "kategoria": "Świętokradztwo / Konfesaty poniewolne (tortury)",
        "opis_sprawy": "Wobec rozbieżnych zeznań sąd oddaje Katarzynę Dudkową i Annę Łyżwinę na konfesaty poniewolne (tortury — po trzykroć pociągnione): Katarzyna Dudkowa przyznaje wzięcie nogi w kościółku dla Anny, zaprzecza czarostwu i truciu mężów; Anna Łyżwina przyznaje skrobanie nóżki przeciw mężowi z namowy babki, lecz zaprzecza podaniu napoju i oczyszcza rodziców oraz siostrę.",
        "transkrypcja": """57v.
Sub Eodem Actu.
A ponieważ od Sądu będąc pytane na dobrowolnych Konfessatach do Czwartego razu a coraz to inaczey zeznawały Katarzyna Dudkowa y Anna Łyżwina, między temiż Sąd uznaie naywinnieyszą Katarzynę Dudkową którą Sąd podaje naypierwey na Konfessaty poniewolne, a po niey Annę Łyżwiną.
Na tychże Konfessatach poniewolnych Katarzyna Dudkowa zeznała żem ia wzięła w Kościółku Noszkę y dałam ią Annie całą, y Ony tą Noszką podzieliły się o co mnie prosiła Anna przez Cały Rok abym przyniosła. Po drugi raz będąc pociągniona y pytana będąc ieżeli kogo nie czarowała na co odpowiedziała żem tego z Młodości nie robiła ani Czarostwa nie umiałam y nie umiem. Po trzeci raz będąc pociągniona y pytana z iakiey przyczyny kazała truć Mężów odpowiedziała żem nie kazała y nie uczyła, y Marynę wymawiam że mi o to nic nie mówiła także wymawiam Oyca iey y Matkę że o tym nie wiedzieli.
Anna zeznała że mi babka przyniosła nóżkę bez kolanka mówiąc mi te słowa że ia bym z tym psem nigdy nie mieszkała tak długo y kazała mi go otruć naskrobawszy z tey Noszki w gorzałkę, y mówiła żebym mu tego nie dawała we Czwartek wypić ieno w Piątek rano, taż Anna będąc wyżey pociągniona mówiła że babka mnie namówiła y nie mówiłam iey tylko dwa razy o to aby mi przyniosła, alem mu tego nie zadawała pić, y nie wiem o żadnych przy mowach ani czarować umiem. Taż Anna po trzeci raz będąc wyżey pociągniona wymawiała Oyca y Matkę iako o tym nie wiedzą, y tego nie wiem iakie kolanko było czy skrobane czy nie co go babka dała Marynie ani o tym nie wiem ieżeli Siostra nie powiedziała Oycu y Matce, alem ia im nie powiadałam, Strony padalca będąc pytana zeznała żem go na drodze znalazła y na pół kijem rozerwałam y wzięłam do domu y ususzyłam w piecu alem z tym padalcem nic nie robiła.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "120",
        "pagina": "58",
        "data_rok": "1746 (20 X)",
        "osoby_i_podmioty": "Jan Surma (Pracowity z Rzeczycy Księżej); Stanisław Bryczek (Pracowity); Franciszek Skrzypek (Pracowity); Kasper Zigda (Pracowity); Jan Liska (Pracowity); Jakub Krupka (Pracowity); Grzegorz Krupka (Pracowity); Katarzyna Dudkowa (obwiniona); Anna Łyżwina (obwiniona); Maryna Towarzyszowa (siostra Anny, obwiniona)",
        "kategoria": "Świętokradztwo / Wyrok kryminalny",
        "opis_sprawy": "Początek wyroku kryminalnego (20 X 1746) z powództwa gromady wsi Rzeczyca Księża przeciw Katarzynie Dudkowej, Annie Łyżwinie i Marynie Towarzyszowej za połamanie i skrobanie krucyfiksu w kościele oraz przygotowywanie napoju na otrucie mężów.",
        "transkrypcja": """58.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Festum Sanctae Ursulae Virginis et Martyris Proxima Anno Domini Millesimo Septingentesimo Quadragesimo Sexto.
W sprawie przed Urząd Oboyny przysięgły Kraśnicki wniesioney przez pracowitych Jana Surmę, Stanisława Bryczka, Franciszka Skrzypka, Kaspra Zigdę, Jana Liskę, Jakuba Krupkę, Grzegorza Krupkę y z innemi Sąsiadami swemi ze Wsi Rzeczyce Xiężey przeciw niebacznym Katarzynie Dudkowey y Annie Łyżwiney. Iż Ony zamiast podziękowania za rany Chrystusowi Panu które podiął na Krzyżu za nich, też Niewiasty pomienione Crucifix połamały y skrobały. Jako to Katarzyna Dudkowa będąc w Kościele na Święty Krzyż upatrzywszy czas odłamała Nogi od Crucifixa iednę Nogę wzięła y zaniosła Annie Łyżwiney y tę Nogę kazała skrobać. A że zaś Anna Łyżwina prosiła teyże Katarzyny Dudkowey aby iey przyniosła tę Nogę y skrobała y wsypała w gorzałkę y padalca przyniosła y suszyła w piecu, po tym ususzonego miała utrzeć y w gorzałkę wsypać. Taż pomieniona Katarzyna Dudkowa odłupawszy kolanko od teyże Nogi zaniosła Marynie Towarzyszowey mówiąc do niey te słowa schoway że to ia tobie sama naprawię, które to zabobony miały bydź na otrucie Mężów. Ta zaś pomieniona Maryna Towarzyszowa będąc na Konfessatach to zezna...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "121",
        "pagina": "58v",
        "data_rok": "1746 (20 X)",
        "osoby_i_podmioty": "Maryna Towarzyszowa (skazana na rózgi); Katarzyna Dudkowa (skazana na spalenie); Anna Łyżwina (skazana na miecz); Jan Skrzypek (uwolniony)",
        "kategoria": "Świętokradztwo / Wyrok kryminalny (P. Majdeburskie)",
        "opis_sprawy": "Sentencja wyroku Sądu Miejskiego Kraśnickiego na mocy art. 17 Prawa Majdeburskiego: Katarzyna Dudkowa skazana na ucięcie prawej ręki po kikut i spalenie żywcem; Anna Łyżwina na ucięcie prawej ręki po kikut i ścięcie mieczem; Maryna na 100 rózg w mieście, 100 rózg w Rzeczycy i leżenie krzyżem przez 3 niedziele w kościele; Jan Skrzypek uniewinniony.",
        "transkrypcja": """58v.
ta żem ia babki nie prosiła o to kolanko tylko mi go sama przyniosła mówiąc do mnie schoway to że ia tobie sama poradzę. Sąd skargę wniesioną zważywszy y Inkwizycyi poprzysiężonych tudzież Konfessaty dobrowolne y torturowe przesłuchawszy a widząc tak Wielką krzywdę y Obrazę Pana Boga iż przestąpiły przykazanie Bozkie ważyły się łamać y skrobać figurę Męki Pańskiey Więc stosuiąc się do Prawa Maydeburskiego według Artykułu siedmnastego że za takowe Okrucieństwo takowy Sąd popadaią że powinny bydź srodze karane. Więc Sądem naszym takowe Karanie naznaczamy. naprzód Katarzyna Dudkowa ma mieć rękę prawą po kikut uciętą y żywcem ma bydź spalona. Anna Łyżwina ma mieć rękę prawą po kikut uciętą y Mieczem karana. Maryna zaś że się na nią nie pokazało tylko co Kolanko odebrała o którym nikomu nie powiadała ani nie pokazała iednak takową Winę popada zabiegaiąc takowym Okazyom aby się lepiej kaiać ma wziąć rózg sto od Sługi Mieyskiego na Mieyscu publicznym, a drugie sto rózg w Rzeczycy na środku Wsi, y Krzyżem w Kościele przed wielkim Ołtarzem przez Niedziel trzy pod czas Summy aby leżała. Jan zaś Skrzypek lubo był do Sądu oddany ale że się na niego w konfessatach nic nie pokazało. Więc go Sąd Wolnym czyni.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "122",
        "pagina": "59",
        "data_rok": "1746 (21 X)",
        "osoby_i_podmioty": "Tomasz Antoni Ordynat Zamoyski (Wojewoda Lubelski, Dziedzic Miasta); Franciszek Grzymała Dzierżanowski (Łowczy Ziemi Liwskiej, Sędzia Trybunału Zamoyskiego, Komisarz Generalny); Katarzyna Dudkowa (złagodzony wyrok); Anna Łyżwina (złagodzony wyrok); Maryna (siostra Anny, złagodzony wyrok)",
        "kategoria": "Relaksacja dekretu kryminalnego (Wilkołaz)",
        "opis_sprawy": "Relaksacja (złagodzenie) dekretu kryminalnego z klemencyi Ordynata Tomasza Antoniego Zamoyskiego wydana w Wilkołazie 21 X 1746 r. przez Komisarza Generalnego Franciszka Grzymałę Dzierżanowskiego: Katarzyna Dudkowa zamiast spalenia żywcem ma być ścięta mieczem (z wolnymi rękami) i po ścięciu spalona; Anna Łyżwina ścięta mieczem bez palenia; Maryna ma otrzymać tylko raz 100 rózg w mieście i leżeć godzinę krzyżem w kościele.",
        "transkrypcja": """59.
Z Klemencyi y Commissu J. W. IMci Pana Thomasza Antoniego na Zamościu Ordynata Zamoyskiego Woiewody Lubelskiego Pana y Dobrodzieia a oraz Dziedzica Miasta tutejszego relaxuię Dekret.
Ponieważ Katarzyna Dudkowa nie dotykała się w Kościele Sanctissimum, tylko benedykowanego Krucyfixa, co barziey z prostoty guseł aniżeli z kontemptu uczyniła, przeto żeby poena delicti miała swoię dyfferencyją, y secundum mensuram była naznaczona, mieczem tylko z wolnemi rękami ma bydź karana, a po ścięciu spalona. Anna zaś Łyżwina szyię pod Miecz similiter z wolnemi rękami dać powinna ale nie palona. Maryna Siostra iey, iako mało co winna, tylko to, że do schowania kawałek Krucyfixa wzięła, a wiadomości nikomu nie uczyniła, dla przykładu y wstrzemięźliwości inszym aby się kaiały, raz tylko sto rózeh w Mieście otrzymać, y tegoż dnia na środku Kościoła godzinę krzyżem leżeć powinna; mocą y powagą Pańską feruię y podpisuię, w Wilkołazie Dnia Dwudziestego pierwszego Października Roku 1746.
Franciszek Grzymała Dzierżanowski Łowczy Ziemi Liwskiej Sędzia Trybunału Zamoyskiego Commissarz Generalny mpp.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "123",
        "pagina": "60",
        "data_rok": "1746 (20 X)",
        "osoby_i_podmioty": "Saul Wigdorowicz (Niewierny, obywatel kraśnicki, manifestant); Gerszon Aronowicz (Niewierny, obywatel kraśnicki, obwiniony); Imć Pan Komisarz (wzm.); Rabin i Duchowni Kraśniccy (wzm.)",
        "kategoria": "Manifestacja żydowska (spór o kramnicę)",
        "opis_sprawy": "Manifestacja łacińsko-polska Niewiernego Saula Wigdorowicza przeciw Gerszonowi Aronowiczowi oraz Rabinowi i Duchownym Kraśnickim o przymuszenie do wystawienia zapisu na kramnicę bez dopuszczenia apelacji do sądu miejskiego i dekretu Komisarza.",
        "transkrypcja": """60.
Actum in Officio Illorum Actis Advocatialibus Scabinalibus Juratis Crasnicensibus Feria 5ta ante Festum Sanctae Ursulae Virginis et Martyris Proxima Anno Domini 1746to.
Infidelis Saul Wigdorowicz Manifestatur contra Infidelem Gierszon Aronowicz Incolam Crasnicensem.
Ad Officium et Acta Praesentia Advocatialia Scabinalia Jurata Crasnicensia Veniens Personaliter Infidelis Saul Wigdorowicz Incola Crasnicensis cum Magno dolore et maxima Animi condolentia Niekazał się oraz y Manifestował się przeciw niewiernemu Gierszonowi Aronowiczowi obywatelowi Kraśnickiemu który niepamiętając na Rygor Prawa ani na Surowość sądu Bożego y nie uważając na miłość bliźniego, ważył się Manifestanta niesłusznie pociągać do dekretu z którego ia niekontent był iako tey racyi że kramnica należy do mnie właśnie podług Zapisu Cyrowskiego oraz y podług dekretu nastąpionego y z łaski approbaty W. IMci Pana Kommissarza y Dobrodzieia naszego Niewierny Gierszon Aronowicz zmyślony donacją y niesłuszną od Modzy Mnie testantem ponieważ Manifestant będący bliższym sukcessorem tey kramnice albowiem całą sukcessyję należącą swoią bratu y kramnicę spłacił na co komprobavit Juramento, lecz za to nieuważając Gierszon Aronowicz pociągnął niesłusznie do dekretu Manifestanta to iest do Rabina y duchownych Kraśnickich, gdzie duchowni nie rozsądziwszy rzeczy y nie przejrzawszy tey sprawy oraz zapisów decydowali ażeby Manifestant dał Zapis na tęż kramnicę nie dopuszczając Manifestantowi ad forum appellationem.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "124",
        "pagina": "60v",
        "data_rok": "1746 (20 X)",
        "osoby_i_podmioty": "Saul Wigdorowicz (manifestant); Gerszon Aronowicz (obwiniony); Rabin i Duchowni Kraśniccy (obwinieni)",
        "kategoria": "Manifestacja żydowska (spór o kramnicę)",
        "opis_sprawy": "Dokończenie manifestacji Saula Wigdorowicza przeciw Gerszonowi Aronowiczowi oraz Rabinowi i Duchownym Kraśnickim o przymuszenie w opresjach do wydania zapisu na kramnicę.",
        "transkrypcja": """60v.
poniewyższego przycisnęli Manifestanta tak Rabin iako y duchowni podług oraz y przymusili aby Zapis uczynił niewiernemu Gierszonowi Aronowiczowi podług zmyśloney donacyi na tey Manifestanta będącego w tak ciężkich opressyach oraz y przymuszeniu uczynił Zapis na tęż kramnicę będący w niebezpieczeństwie a Niewierny Gierszon Aronowicz podług dekretu należytego powinien był zapłacić Manifestantowi lecz żadney za to nie uczynił satysfakcyi gdzie Manifestant nie miał dla siebie tak wielką krzywdę tak z strony Aktora iako też y Sądu Rabina y duchownych Kraśnickich czyni Manifest in actis Advocatialibus Scabinalibusque Crasnicensibus contra Actorem et Judicium Rabina y Duchownych oraz y Zapisu swojego takiego na kramnicę przymuszonego y gotowość w Sądach deklaruie gdzie się rozejdzie sprawa będzie należało propterea iterum atque iterum Manifestatur Manifestaturque est Actis susceptum et adnotatum.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "125",
        "pagina": "61",
        "data_rok": "1746 (17–26 X)",
        "osoby_i_podmioty": "Maciej Jaraszkiewicz (Uczciwy, kwitujący); Maciej Cielej (Uczciwy); Katarzyna Kaczorówna (żona M. Jaraszkiewicza, zbiegła); Efferka Nawrotowa (Niewierna, obywatelka kraśnicka, manifestantka); Pinkwas Szmulowicz (Niewierny, obwiniony)",
        "kategoria": "Wyrok / Kwitacja / Spór budowlany (mur po pożarze)",
        "opis_sprawy": "Dokończenie wyroku o zadanie złodziejstwa; kwitacja Macieja Jaraszkiewicza (znak krzyża +) z odebrania 15 zł od Macieja Cieleja z racji kwatery Kaczorowskiej oszacowanej na 20 zł (po ucieczce żony Katarzyny z dwoma żołnierzami); manifestacja Niewiernej Efferki Nawrotowej przeciw Pinkwasowi Szmulowiczowi o zabudowanie jej placu po zgorzelisku miasta.",
        "transkrypcja": """61.
O zadanie zaś Złodzieystwa ma się rozsądzić Pozwany z Aktorem y wolne Prawo gdzie się będzie chciał sądzić, o to zaś pobicie maią się opolnie przeprosić.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Lucae Evangelistae Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Maciey Jaraszkiewicz zeznał y wyznał że mi się stało zadość według Dekretu sub Actu Feria Secunda ante Festum Sancti Michaeli et nunc praesenti którym Dekretem nakazano aby mi oddał Ucciwy Maciey Cielej za moie własne rzeczy które mi porabiała Katarzyna powtórnego Małżeństwa Małżonka moia y z temi nicami namówiwszy się ze dwiema Żołnierzami w świat poszła które to fanty obrachowano wszędzie Złotych trzydzieści ieden a na to ponieważ z kwatery pola summa nie wystarcza gdyż tylo otaxowano iest ta kwatera Kaczorowska Złotych Dwadzieścia a pomieniony Maciey Jaraszkiewicz tylko to co mu Dekretem przysądzono Zło: Piętnaście od których po odebraniu pomieniony Jaraszkiewicz przerzeczonego Macieia Cieleja kwituie na co się swoią ręką iako pisać nieumiejący Znak Krzyża świętego położył Maciey Jaraszkiewicz +
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctorum Simonis et Judae Apostolorum Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Niewierna Efferka Nawrotowa Obywatelka Kraśnicka w niebytności Męża swego Solennie Manifestowała się przeciw Niewiernemu Pinkwasowi Szmulowiczowi że on małą umową z Mężem moim kiedy się zaczął murować y zaszalował ścianę którą postawił na placu moim mówiąc że tak się do murowanego nie roszczę kiedy się będziesz murował to taż ściana będzie spólna tuto mówiła teraz po zgorzeniu Miasta wszystkie mur zakrył Wiązaniem swoim a ia żebym chciała budować to bym musiała swego placu ustępować na Wiązanie y miała bym ustępku w placu y miedzy iak na dwa łokcie. Na który Manifest mam świadectwo iako swoie przyciesi y słupy powyżynał a dla tego Muru a teraz nikaże wedle swego muru ptanoy dawać y przyciesi oco iterum atque iterum Manifestuie się.
Sub Eodem Actu.""",
        "kwoty_podatki": "31 zł; 20 zł (kwatera Kaczorowska); 15 zł",
        "link_swa": SWA_LINK
    }
]

all_records = part4_records + part5_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part5.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j32_part5.json: {len(all_records)} rekordów (skany 1-{len(all_records)}).")
