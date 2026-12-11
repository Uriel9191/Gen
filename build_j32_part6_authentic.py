import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part5.json", "r", encoding="utf-8") as f:
    part5_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part6_records = [
    {
        "nr_skanu": "126",
        "pagina": "61v",
        "data_rok": "1746 (26 X – 3 XI)",
        "osoby_i_podmioty": "Jędrzej Przybylski (Przedmieszczanin Kraśnicki, aktor); Józef Łaska (Uczciwy, zięć, pozwany); Augustyn Piotrowczyk (wzm.); Dawid Toruchowicz (Niewierny, aktor); Marcin Koc [Socha / Sęk?] (Uczciwy, pozwany); Leybuś Chaimowicz (Starozakonny, aktor); Berko (arendarz blinowski, aktor); Szachna Moskowicz (Starozakonny, aktor); Szymon Szankiewicz (Sławetny, pozwany); Grzegorz Rycyk [Rycirz?] Kowal z małżonką (Uczciwy, obdukant)",
        "kategoria": "Spór gruntowy / Dług / Wyderkaf / Obdukcja",
        "opis_sprawy": "Wyrok w sprawie J. Przybylskiego z zięciem J. Łaską o chałupę i stajko wykupione od A. Piotrowczyka (1 zł 15 gr rocznie); nakaz spłaty 12 zł reszty za konia przez M. Koca dla D. Toruchowicza; dylacyja w sprawie wyderkafu od 100 zł (L. Chaimowicz, Berko, Sz. Moskowicz vs Sz. Szankiewicz); początek obdukcji kowala Grzegorza Rycyka i jego żony.",
        "transkrypcja": """61v.
W sprawie y Akcyi między Jędrzeiem Przybylskim Przedmieszczaninem Kraśnickim Aktorem A Pozwanym Ucciwym Józefem Łaską oto ratione ćwierci pola y Chałupy na którey komorze zasiada Aktor Ogrodzisko od rzeki y stajko w polu na którym ma Aktor żyto iako powiada Aktor że ia iako żyję gdzieś iuż dałem Augustynowi Piotrowczykowi Sąd sprawę wyrozumiawszy między stronami a ponieważ Aktor wykupił to stayko od Piotrowczyka y do tego Konsens wywodził sobie na tę Ćwierć na którey pobudował chałupę Zaczyn Sąd nakazuie ażeby Aktor trzymał to stayko y do śmierci w tey Chałupie mieszkał do tego ośm kawałków Ogrodziska z którego Stayka y Ogrodziska ma co rocznie Zięciowi swemu Józefowi Łasce dać złoty ieden y groszy piętnaście a inquantum by zaś chciał więcey siać na teyże ćwierci oto ma z Zięciem umówić się ieżeli mu pozwoli gdyż Sąd uważa że musi wszelkie powinności odbywać.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Dawidem Toruchowiczem Aktorem A Pozwanym Ucciwym Marcinem Kocem [Sochą?] oto ratione o niedopłacenie do konia za którego miał oddać złotych 20 a dał Pozwany Zło: Ośm y do tego miał drwa wozić do tydnia póko wszystkich pieniędzy Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Pozwanemu aby oddał Aktorowi iusz z resztą mi Złotych 10 po świętym Marcinie w pierwszą Niedzielę które to oddanie ma bydź bez dalszych Prawnych Terminów pod wolnym Zagrabieniem inquantum by nie oddał.
Sub Eodem Actu.
W sprawie y Akcyi między Starozakonnemi Leybusiem Chaimowiczem Berkiem Arendarzem Blinowskim Szachną Moskowiczem Aktorami A Pozwanym Sławetnym Szymonem Szankiewiczem oto ratione Wyderkauffu od Złotych Sto na który Aktorowie dokumenta pokazali że go nie powinni płacić y iako iest ten Wyderkauff przeniesiony na dwa Ogrody Sąd między Stronami zważywszy A że zaś na ten Sąd nie masz Kompletu gdyż y iednego Pana Ławnika niemasz Zaczyn Sąd daie dylacyją do Poniedziałku przyszłego a w tych dniach Pozwany ma się starać o swoy dokument.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Omnium Sanctorum Proxima Anno Dni 1746.
Obdukcyja Ucciwego Grzegorza Rycyka Kowala y Małżonki iego którzy takowe razy pokazali naprzód Obduktant pokazał Oko lewe podbite.""",
        "kwoty_podatki": "1 zł 15 gr (rocznie); 20 zł (8 zł + 10 zł?); 100 zł (wyderkaf)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "127",
        "pagina": "62",
        "data_rok": "1746 (3–4 XI)",
        "osoby_i_podmioty": "Grzegorz Rycyk Kowal z małżonką (Uczciwy); Jan Pachołek (przy Synagodze Kraśnickiej, obwiniony); Helena Piotrowczykowa (Uczciwa, pozwana); Maryna Strzałkowska (siostra Heleny, pozwana); Maryanna Strzałkowska (nieboszczka, matka); Michał Sklepcarz [Czerepata] (aktor); Biała Żydówka (wzm.); Szachna Moskowicz (Niewierny); Leybuś Chaimowicz (Niewierny); Berko Moskowicz (Niewierny); OO. Kanonicy Kraśniccy (wzm.)",
        "kategoria": "Obdukcja / Spadek i fanty / Wyderkaf (1631/1638)",
        "opis_sprawy": "Dokończenie obdukcji kowala G. Rycyka i jego żony (obwiniony Jan Pachołek przy Starszych Synagogi); wyrok w sprawie M. Sklepcarza [Czerepaty] przeciw H. Piotrowczykowej i jej siostrze Marynie o zastawione u matki ich M. Strzałkowskiej ubrania (10 zł po św. Marcinie); początek sprawy wyderkafu z 100 zł (zapis z 1631/1638 r.) między Sz. Moskowiczem, L. Chaimowiczem i B. Moskowiczem a Sz. Szankiewiczem.",
        "transkrypcja": """62.
sinie y krwią zaszłe draska krwią zbroczony palec u ręki lewey stłuczony aż krew z za paznokcia wyszła na plecy utyskuie od stłuczenia błotem się sierści y kożuch prezentował na łopatkach odbicia porozpuszczany, Małżonka zaś iego pokazała razy, rękę lewą między łokciem y ramieniem siną spuchłą y krwią zaszłą na łopatce lewey raz sini y krwią zaszły z boku prawego z rana na ramieniu prezentowała przecięty y futro któremu pobiciu daie Winę Janowi Pachołkowi który iest przy Starszych Synagogi kraśnickiey.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Omnium Sanctorum Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwą Heleną Piotrowczykową y Michałem Sklepcarzem ratione zastawionych rzeczy u Nieboszczki Matki teyże Heleny iako to Żupana Niebieskiego pilśnią na połach podszytego z węgierstwa robionego pas kałamaykowy y spodnie granatowe które to rzeczy Nieboszczka Strzałkowska zastawiła u Białey Żydówki w Złotych Siedmnastu y te fanty w tychże Złotych Siedmnastu przepadły Sąd między Stronami sprawę wyrozumiawszy lubo pomieniony Michał Sklepcarz te fanty zostawił y na te fanty nic nie wziął o których fantach wiedziały Obie dwie Córki Nieboszczki Strzałkowskiey którego to Michała Sklepcarza Sąd winnym czyni swoiey szkodzie w fantach ponieważ przez tak długi czas przez lat pięć nie upominał się ani słychać o nim było a do tego że nie kazał nikomu wydawać tych fantów po którey to Nieboszczce Strzałkowskiey nic nie zostało tylko iedna Chałupa y to długiem Kościelnym wielkim obciążona iednakże Sąd nakazuie aby Helena Piotrowczykowa y Maryna Siostry swoiey dały temuż Michałowi Sklepcarzowi Złotych dziesięć po Świętym Marcinie na zaiutrz. Sub Eodem Actu.
W zachodzącey Kwarelli Niewiernego Szachny Moskowicza względem płacenia Wyderkauffu od Sta Złotych Dekretem Delegackim niedawno podczas Elekcyi Magistratu Kraśnickiego IchMciom Xięży Kanonikom Kraśnickim vigore Dekretu Kondescensoryalnego Grodów Krasnostawskiego y Lubelskiego do wypłacenia tymże IchMciom Xięży Kanonikom.""",
        "kwoty_podatki": "17 zł (fanty); 10 zł; 100 zł (wyderkaf)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "128",
        "pagina": "62v",
        "data_rok": "1746 (4 XI); wzm. 1631, 1638",
        "osoby_i_podmioty": "Szachna Moskowicz (Niewierny); Leybuś Chaimowicz (Niewierny); Berko Moskowicz (Niewierny); Wojciech Giżyc z Dorotą małżonką (Sławetny, 1631/1638); Jan Małanowski (wzm. 1631); Konwent Kraśnicki (wzm. 1631); Marek Moskowicz (Niewierny, 1638); Szymon Szankiewicz (Sławetny Burmistrz Kraśnicki); Posessor ogrodu Więczorkowskiego (wzm.)",
        "kategoria": "Wyderkaf (1631/1638) / Dekret",
        "opis_sprawy": "Dekret w sprawie wyderkafu z 1631 r. (legowanego przez Sławetnego Wojciecha Giżyca Janowi Małanowskiemu i Konwentowi Kraśnickiemu na placu sprzedanym w 1638 r. wraz z żoną Dorotą za 1265 zł Markowi Moskowiczowi i przeniesionego na ogrody): uwolnienie Żydów (Szachny Moskowicza, Leybusia Chaimowicza i Berka Moskowicza) i nakaz płacenia po 7 zł rocznie przez Burmistrza Szymona Szankiewicza oraz zwrotu Leybusiowi Chaimowiczowi 69 zł 10 gr za 13 lat.",
        "transkrypcja": """62v.
tak przez pomienionego Szachnę Moskowicza iako y Leybusia Chaimowicza y Berka Moskowicza z Placów przysądzonego, a przez niegdy Sławetnego Woyciecha Giżyca Mieszczanina Kraśnickiego Feria Sexta post Festum Sancti Bartholomaei in Anno Millesimo Sexcentesimo trigesimo primo Panu Janowi Małanowskiemu y całemu Konwentowi Kraśnickiemu legowanego. Ponieważ tak Dekret Kondescensoryalny iako y Obligacya z tegoż Placu na którym teraz Domy stoią Szachny Moskowicza y Leybusia Chaimowicza y Berka Moskowicza płacić Wyderkaff, a nie postrzegłszy że pomieniony Woyciech Giżyc w Lat Siedm to iest Feria Secunda post Dominicam Misericordiae Anno Domini Millesimo Sexcentesimo Trigesimo Octavo wraz z Małżonką swoią Dorotą po pogorzeniu Domostwa sam tylko plac pusty Niewiernemu Markowi Moszkowiczowi za Tysiąc dwieście sześćdziesiąt y pięć Złotych przedali, y ten Wyderkauff na ogrody swoie actualiter transportowali Zostaiący ad praesens in possessyi ieden ogród Sławetnego Pana Szymona Szankiewicza Burmistrza Kraśnickiego Zaczyn stosuiąc się do rezygnacyi Placu Nieboszczyka Woyciecha Giżyca że na nim żadnego długu nie zostawił, teraznieyszych Possessorów Szachnę Moskowicza y Leybusia Chaimowicza y Berka Moskowicza od płacenia Wyderkaffu wiecznemi czasy uwalniamy a Sławetnemu Szankiewiczowi co rocznie wypłacać Kościołowi Kraśnickiemu po Złotych Siedm nakazuiemy mocą tego Dekretu Zachowuiąc mu iednak Salve że iak wynaydzie Possessora Ogrodu Więczorkowskiego alias Więczorka ktoren Possessor powinien będzie per medium Siedmiu Złotych przykładać się do pomienionego Szymona Szankiewicza. A że zaś Leybuś Chaimek y Berko Moskowicz wniósł Skargę przeciw Panu Szymonowi Szankiewiczowi że za niego płacili Wyderkauff przez Lat trzynaście po Złotych Siedm co uczyni Złotych 91 ale Sąd stosuiąc się do Dekretu Delegackiego Die 22 Julii Anno praesenti ferowanego ażeby Pan Szankiewicz z Szachną Moskowiczem dali in spatio dwoch Niedziel Leybusiowi Chaimowiczowi y Berkowi Moskowiczowi Zło. 69 y gro. 10 więc od płacenia połowy tey Summy pomienionego Szachnę Moskowicza uwalniamy, a Panu Szankiewiczowi samemu ninieyszym Dekretem nakazuiemy ażeby wypłacił Leybusiowi Chaimowiczowi y Berkowi Moskowiczowi od Aktu dzisieyszego za tydzień Zło. 69 gl 10. A ponieważ zaś Szachna...""",
        "kwoty_podatki": "1265 zł (1638); 7 zł/rok; 91 zł (13 lat); 69 zł 10 gr",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "129",
        "pagina": "63",
        "data_rok": "1746 (4–7 XI)",
        "osoby_i_podmioty": "Szachna Moskowicz (Niewierny); Leybuś Chaimowicz (Niewierny); Berko Moskowicz (Niewierny); Michał Czerepata [Sklepcarz] (kwitujący); Maryanna Strzałkowska (nieboszczka); Jan Szubartowski (Sławetny, manifestant); Maciej Fruga (Uczciwy, obwiniony); Antoni Tokarczyk (wzm.)",
        "kategoria": "Wyderkaf / Kwitacja / Manifestacja (obelga)",
        "opis_sprawy": "Dokończenie dekretu dla Sz. Moskowicza (odesłanie do Starszych Synagogi); kwitacja Michała Czerepaty [Sklepcarza] (znak krzyża +) z odebrania 10 zł za żupan z węgierstwa, pas kałamajkowy i spodnie granatowe po nieboszczce Maryannie Strzałkowskiej; manifestacja J. Szubartowskiego przeciw M. Frudze o wyzwiska po pogrzebie dziecka i przepicie 8 gr z 2 zł.",
        "transkrypcja": """63.
skowicz niewinnie iest w koszta wprowadzony przez Leybusia Chaimowicza y Berka Moskowicza więc Sprawę o iego pretensyje y koszta Sąd odsyła do Starszych Synagogi Kraśnickiey cokolwiek przy nich powinien będzie oddać temuż pomienionemu Szachnie Moskowiczowi. Sub Eodem Actu.
Niżey na podpisie Wyrażony zeznaię skryptem moim, Iż ia zostawiwszy moie rzeczy to iest Żupan z węgierstwa zrobiony pas kałamaykowy y spodnie sukienne granatowe u Nieboszczki Maryanny Strzałkowskiey które to rzeczy iakom zostawił nie upominałem się o nie aż w pięć Lat gdyż blisko Kraśnika nie byłem anim nikomu tych rzeczy choćby cyiemu wydawać nie kazał. Teraz tedy przyszedłszy nie zastałem iusz pomienioney Maryanny Strzałkowskiey która za żywota swego te rzeczy u Żydówki zastawiła w Zło. 17 y u niey w zastawie przepadły. Więc ia upominaiąc się Sukcessorom o te rzeczy którzy exkuzuią się żeśmy tego nie zastawiali ani Matki naszey nie rządziliśmy. Zaczyn o z niemi musiałem się rozsądzić y przysądzono mi Dekretem Urzędnym Kraśnickim aby mi dały Złotych dziesięć za te wszystkie rzeczy które pieniądze Odebrawszy złotych dziesięć Kwituię y na to krzyż kładę iako pisać nieumiejący Michał Czerepata +
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Martini Episcopi Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Szubartowski Solennie z Wielkim żalem Manifestował się przeciw Ucciwemu Macieiowi Frudze. Iż on zapomniawszy boiaźni Bożey y miłości bliźniego Manifestantowi słowa nieucciwe mówił twoia rzecz za złodzieiem drabinę nieść nie podskarbim bydź y kwartą rzucił na Manifestanta co nieraz powtarzaiąc mówił pomienione słowa y innemi słowy publikował na co manifestant ma świadectwo na te słowa y z tyłu za czuprynę po dwa razy łapał. A to z tey racyi ten Hałas stanął się że za dnia schowali dziecię umarłe od którego chowania wzięli Maciey Fruga y Antoni Tokarczyk z których dwa złotych pieniędzy przepili gro: 8 a oddali Manifestantowi groszy pięćdziesiąt y dwa y ieszcze się upominali o grosz Manifestantowi.""",
        "kwoty_podatki": "17 zł (fanty); 10 zł; 2 zł (8 gr + 52 gr)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "130",
        "pagina": "63v",
        "data_rok": "1746 (7 XI)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, obwiniony); Maciej Fruga (Uczciwy, obdukant); Jan Morel (Sławetny Ławnik); Maciej Latoszowicz (Sławetny Ławnik); Andrzej Sadłowski (Sławetny Pisarz); Maciej Sepera (Pracowity, obdukant / instancyonujący); Kasper Abel (Pracowity z Pasieki, obwiniony); Paweł Biegay (Uczciwy, 1mus testis); Tomasz Rachoń (wzm.); Bartosz Zdyb (wzm.)",
        "kategoria": "Obdukcyje / Inkwizycja (bójka na gospodzie)",
        "opis_sprawy": "Dokończenie manifestacji J. Szubartowskiego; obdukcja M. Frugi (J. Morel, M. Latoszowicz, A. Sadłowski) pobitego i oblanego błotem przez J. Szubartowskiego; obdukcja M. Sepery pobitego przez M. Frugę i Kaspra Abla z Pasieki; początek inkwizycji na instancyję M. Sepery (1. świadek Paweł Biegay).",
        "transkrypcja": """63v.
po tym Manifestant rzekł y toście przepili bez moiey rady za tym słowem zaraz Maciey Fruga rzekł pomienione słowa że twoia rzecz za złodzieiem drabinę nieść nie podskarbim bydź.
Sub Eodem Actu.
Na Instancyją Ucciwego Macieia Frugi Condescendowali Sławetni Mężowie z ramienia Woytowskiego deputowani Jan Morel Maciey Latoszowicz Ławnicy Andrzej Sadłowski Pisarz na oglądanie pobitych razów którzy takowe widzieli razy za Uchem prawym raz krwią zaszły, na prawey skroni blisko oka drapów cztery, pod uchem drap ieden na ramieniu raz sini krwią zaszły na rękach dwa siniaki krwią zaszły na głowę y na piersi obduktant utyskuie od bicia pięściami y kopania nogami któremu pobiciu daie winę Sławetnemu Janowi Szubartowskiemu tenże Obduktant żupan prezentował zkalany błotem będąc włóczonym po ziemi.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Maciey Sepera który takowe pobite razy Oczy Obiedwie dużo popodbijane sinie y krwią zaszłe na głowie y na twarzy razów do krwi zbitych Ośm, Ucho prawe sinie stłuczone któremu pobiciu daie Winę Ucciwemu Macieiowi Frudze Przedmieszczaninowi Kraśnickiemu y Kasprowi Ablowi z Pasieki.
Sub Eodem Actu.
Na Instancyją pracowitego Macieia Sepery Wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Paweł Biegay to zeznał iż ia będąc na gospodzie z Tomaszem Rachoniem w swoim interessie rozmawiałem się w tym Maciey Sepera przyszedł do nas y siadł wedle nas bez czapki tegom nie uważał skąd przyszedł czyli z dwora czyli od innego stołu, potym rzekł do mnie czy niemasz tu Bartosza Zdybia tam pozrał y obaczył go u szynkwasu, rzekłem do niego że iest, On mnie prosił abym go poprosił do niego, iam zawołał głośno Bartku choćno ino, przyszedłszy Bartosz y siadł wedle niego tegoż Macieia Sepery, y kazał dać gorzałki kwaterek dwie, y z sobą się...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "131",
        "pagina": "64",
        "data_rok": "1746 (7 XI)",
        "osoby_i_podmioty": "Paweł Biegay (1mus testis); Maciej Sepera (z Rzeczycy Ziemiańskiej, aktor); Maciej Fruga (Uczciwy, pozwany); Kasper Abel (Pracowity z Pasieki, obwiniony); Józefowa Godowska (Sławetna, 2dus testis); Bartosz Zdyb (Uczciwy, 1mus testis); Dawid Szynkarz (wzm.); Dominik Frankiewicz (Sławetny Organista, 2dus testis)",
        "kategoria": "Inkwizycja (bójka o czapkę)",
        "opis_sprawy": "Dokończenie inkwizycji M. Sepery (P. Biegay i 2. świadek Józefowa Godowska o pobiciu Sepery przez M. Frugę i K. Abla z Pasieki); inkwizycja na instancyję M. Frugi (Bartosz Zdyb i organista Dominik Frankiewicz) o zabranie czapki ze stołu i Dawida Szynkarza; początek dylacyi dla wydania Kaspra Abla przez ks. Przeora.",
        "transkrypcja": """64.
mawiali, wstawszy od stołu tegom nie uważał skąd wziął czapkę, tylko siedząc z nami to bez Czapki był, a potym w czapce, Matyasz Fruga przyszedłszy do Sepery rzekł do niego na co ty moię czapkę masz zerwawszy mu czapkę z głowy y dał mu w gębę alem nie uważał wiele razy, y poszedł od niego potym przyszedł Kasper Abel z Pasieki y bił pięścią po głowie y po gębie, potym zaś czyiś kobiatkę tenże Kasper z tegoż Sepery wziąwszy seroko za powroski y bił kobiatkę razy po głowie iak y po gębie, co widząc rzekłem do tego Kaspra co ty biiesz to właśnie iak ziemię gdyż bardzo pijany był, na to odpowiedział nie wie co robi, a więc czapki szukać.
2dus Testis Sławetna Józefowa Godowska zeznała żem widziała co Maciey Fruga uderzył Seperę dwa razy w gębę y potym kobiatkę kazał zdjąć z niego a Kasper zaś kobiatką bił, temi słowy mówiąc do Kaspra ty Chłopa Pijarskiego syna nie kradnij czapek.
Na Instancyją Macieia Frugi Inkwizycyja
1mus Testis Ucciwy Bartosz Zdyb zeznał żem widział co siedział Fruga z Organistą y czapki położyli przed sobą na stole, alem ia nie widział kiedy czapkę wziął z przed nich ten Sepera czapkę tylko Dawid Szynkarz dał znać Frudze że mu czapkę wziął potym poszedł do niego czapkę wziąwszy uderzył go dwa razy w gębę tegom nie uważał czy za pierwszym razem upadł czyli za drugim ale śmiele go iusz na ziemi nie bił, potym Pasieczanie do niego skoczyli y bili a mówili Frudze do niego nie kradnij czapek.
2dus Sławetny Dominik Frankiewicz Organista zeznał żeśmy siedzieli oba dwa z Macieiem Frugą y położyli czapki na stole Fruga y Habel tegom nie widział kiedy czapkę wziął tenże Sepera, potym Fruga szukał czapki y po pod stołem nie znalazłszy dał mu znać Dawid że On wziął czapkę potym poszedł do niego y wziął mu czapkę z głowy y uderzył go od łba w gębę, potym poszedł Pasieczanie rzucili się do niego z między tych Pasieczanów bił Habel.
Sub Eodem Actu.
W sprawie y Akcyi między pracowitym Macieiem Seperą z Rzeczycy Ziemiańskiey Aktorem A Pozwanym Ucciwym Macieiem Frugą oto ratione pobicia Aktora na gospodzie iako się widome razy na twarzy u Aktora a ponieważ z Inkwizycyi pokazało się że Kasper Abel bił y pięściami y kobiatką zdjąwszy z Aktora w którey było szesnaście czesnych którego Abel nie należy do Urzędney Jurisdykcyi Zaczyn w tey sprawie daie Sąd dylacyją do Dnia...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "132",
        "pagina": "64v",
        "data_rok": "1746 (7–8 XI)",
        "osoby_i_podmioty": "Maciej Sepera (aktor); Maciej Fruga (pozwany / aktor); Kasper Abel (poddany ks. Przeora); Imć Ksiądz Przeor (wzm.); Jan Szubartowski (Sławetny, pozwany / instancyonujący); Marcinowa Łysakowa Wdowa (Uczciwa, aktorka); Józef Radziwił z małżonką (Uczciwy, pozwany); Jan Tomaszowski (Uczciwy, Mularz, 1mus testis); Antoni Tokarczyk (wzm.)",
        "kategoria": "Dylacje / Pobicie widłami / Inkwizycja",
        "opis_sprawy": "Dylacyja w sprawie M. Sepery z M. Frugą (odesłanie po sprawiedliwość do ks. Przeora nad poddanym K. Ablem); dylacyja w sprawie M. Frugi z J. Szubartowskim; dylacyja w sprawie Marcinowej Łysakowej Wdowy przeciw Józefowi Radziwiłowi i żonie o pobicie widłami; inkwizycya na instancyję J. Szubartowskiego (1. świadek Jan Tomaszowski Mularz) o bójkę z M. Frugą.",
        "transkrypcja": """64v.
iutrzeyszego póko nie przyidzie IMć Xiądz Przeor nad którym Ablem ma moc by także z swego poddanego Sprawiedliwość uczynił.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Macieiem Frugą Aktorem Sprawy A Pozwanym Sławetnym Janem Szubartowskim oto ratione powadzenia się y pobicia Aktora w tey sprawie daie Sąd dylacyją do środy przyszłey aby strony obiedwie świadectwa stawiły y Pozwany aby bez Pozwu pod temi Terminami stanął na Termin wyżey wyrażony.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sancti Martini Episcopi Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwą Marcinową Łysakową Wdową Aktorką A Pozwanym Ucciwym Józefem Radziwiłem y Małżonką iego oto ratione pobicia Aktorki widłami y syna iey, a ponieważ są w domu ludzie którzy te poswary słyszeli y to pobicie widzieli. Więc Sąd daie dylacyją Stronom do środy to iest do dnia iutrzeyszego aby świadectwo stawiły także y gospodarza maią stawić na zeznanie Pozwana też strona ma bez pozwu stanąć.
Sub Eodem Actu.
Na Instancyją Sławetnego Jana Szubartowskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Jan Tomaszowski Mularz Sub Juramento zeznał żem nie słyszał dyskursu skąd się hałas wszczął gdy żem u innego stołu siedział z moimi kolegami wieczerzaliśmy, tylko tom słyszał iako wyszedł Jan Szubartowski z za stołu mówiąc te słowa. Mówisz to że Młynarz powinien nosić drabinę za Złodzieiem, za temi słowami dał mu w gębę Jan Szubartowski dawszy mu w gębę pochwycili się za czupryny y mnie uderzył Matyasz Fruga potym rozerwawszy ich, porwał Jan Szubartowski stołek y chciał go stołkiem uderzyć, a On mówił bij y wołał za sie Jasiu, potym porwawszy kwartę blaszaną z miodem y rzucił na Jana Szubartowskiego ale go nie trafił ani nikogo, potym wyskoczywszy Jan Szubartowski uderzył go w gębę za to ciśnienie potym Antoni Tokarczyk oderwał Jana Szubartowskiego od Macieia Frugi, y trzymając się z sobą obadwa na ziemię padli z Antonim Tokarczykiem, potym znowu...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "133",
        "pagina": "65",
        "data_rok": "1746 (8 XI)",
        "osoby_i_podmioty": "Jan Tomaszowski (Mularz, świadek); Jan Szubartowski (Sławetny); Maciej Fruga (Uczciwy); Antoni Tokarczyk (wzm.); Niewierna Majerowa Żydówka (aktorka); Marcin Dębski (Uczciwy, pozwany); Maciej Sepera (Pracowity ze wsi Ziemiańskiej, aktor); Kasper Abel (poddany ks. Przeora, wzm.)",
        "kategoria": "Inkwizycja / Szkoda w gorzałce / Wyrok za pobicie",
        "opis_sprawy": "Dokończenie zeznań J. Tomaszowskiego o bójce w komorze; dylacyja w sprawie Niewiernej Majerowej Żydówki przeciw M. Dębskiemu o rozlanie gorzałki przez spłoszenie konia; wyrok w sprawie M. Sepery przeciw M. Frudze o pobicie o czapkę (3 grzywny aktorowi, 1 grzywna sądowi, 1 dzień więzienia, odesłanie K. Abla do ks. Przeora).",
        "transkrypcja": """65.
Fruga cisnął drewnem pod nogi od ławinas Jan Szubartowski chciał go zabić Antoni Tokarczyk nie puścił go y wydarł się z rąk, iako się obaczył Jan Szubartowski obadwa na ziemię padli, potym zerwawszy się Jan Szubartowski pobiegł do Komory za Frugą y tam w Komorze bił gdyż Antoni Tokarczyk z komory wyszedłszy gwałtu wołał Towarzysz skoczywszy do niego dał mu w gębę Antoniemu Tokarczykowi także y Janowi Szubartowskiemu tenże Towarzysz uderzył go czyli raz czyli dwa.
Sub Eodem Actu.
W sprawie y Akcyi między Niewierną Maierową Żydówką Aktorką A Pozwanym Ucciwym Marcinem Dębskim oto ratione gorzałki wywiezienia z spłoszney koni którey szkodzie Aktorka daie winę Pozwanemu że ta gorzałka z iego okazyi wyciekła Sąd między Stronami sprawę wyrozumiawszy daie dylacyją do dnia iutrzeyszego aby Aktorka do Sądu Winiarza stawiła Pozwany też ma stanąć bez Pozwu z tym Czeladnikiem którego ma mieć na Świadectwo.
Sub Eodem Actu.
W sprawie y Akcyi między pracowitym Matyaszem Seperą ze Wsi Ziemiańskiey Aktorem Sprawy A Pozwanym Ucciwym Macieiem Frugą oto ratione pobicia Aktora iako widome razy na głowie na twarzy u Aktora tudzież y obdukcyja opisana świadczy. A lubo według Inkwizycyi przesłuchaney że był okazyą Aktor do tego pobicia gdyż czapkę wziął przed Macieiem Frugą na stole, y tę czapkę wziąwszy wdział na swoię głowę poszedł na inny gospodę na którey to czapce z głowy Pozwany zbił y iako się z Inkwizycyi pokazało że mu dał w gębę dwa razy ale Sąd uważając na to że Aktor był bardzo pijany y do tego że tę czapkę publice nosił na głowie, z tey tedy racyi że On iusz nie uczynił to z Złodzieystwa, tylko z pijaństwa iż nie wiedział co robił, Czego był Pozwany nie powinien czynić że dał okazyją y powód do pobicia Aktora, a choć y sam dał dwa policzki Aktorowi to nie powinien był nie dać więcey bić y korwować nikomu. Więc za to pobicie y cierpliwość Sąd nasz nakazuie Pozwanemu aby dał Aktorowi Grzywien trzy y Sądowi Grzywnę iednę Więzienia dzień aby siedział y Aktora przeprosić. Z Kasprem zaś Ablem tę sprawę odsyłamy do IMci Xiędza Przeora.""",
        "kwoty_podatki": "3 grzywny; 1 grzywna; 1 dzień więzienia",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "134",
        "pagina": "65v",
        "data_rok": "1746 (14–21 XI); 1743 (XI)",
        "osoby_i_podmioty": "Marcin Morel (Uczciwy, protestant / obwiniony); Antoni Okoń (Uczciwy, protestant / obwiniony); Mikołaj Nowaczek (Uczciwy, obwiniony / protestant); Antoni Dudek (obwiniony); Franciszek Barankowicz (obwiniony); Grzegorz Jazdzyk (Uczciwy, obdukant); Pan Łaski (sługa Imć Księdza Proboszcza Kraśnickiego, obwiniony); Arendarz Wilkołaski (wzm. 1743)",
        "kategoria": "Protestacje / Obdukcja / Konotacja miedzi (1743)",
        "opis_sprawy": "Protestacja M. Morela i A. Okonia przeciw M. Nowaczkowi o fałszywe posądzenie o kradzież pieniędzy (14 XI 1746); kontrprotestacja M. Nowaczka przeciw M. Morelowi, A. Okoniowi, A. Dudkowi i F. Barankowiczowi o pobicie i zabranie pieniędzy z żupana; obdukcja G. Jazdzyka pobitego szablą płazem przez P. Łaskiego, sługę ks. Proboszcza (21 XI 1746); konotacja wymiany starej i nowej miedzi gorzałczanej i piwnej z Wilkołaza z listopada 1743 r.",
        "transkrypcja": """65v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sancti Stanislai Kostka Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Ucciwi Marcin Morel y Antoni Okoń Solennie z Wielkim żalem protestowali się przeciw Ucciwemu Mikołaiowi Nowaczkowi iż On zapomniawszy boiaźni Bożey y miłości bliźniego niewinnie protestantów posądził że mu pieniądze ukradli nie wiedząc o nich aż się protestanci rzyść musieli y rozbierać się do koszuli, ale same pieniądze w iego Żupanie w kieszeni były Oco iterum atque iterum protestanci protestowali się.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Mikołay Nowaczek Solennie z Wielkim żalem protestował się przeciw Ucciwym Marcinowi Morelowi Antoniemu Okoniowi Antoniemu Dudkowi Franciszkowi Barankowiczowi który Protestantowi okotowe podbili aż sinie po głowie po karku pięściami stłukli y Żupana odarli y pieniądze wzięli.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Catharinae V. et M. Proxima Anno Dni 1746.
Obdukcyja Ucciwego Grzegorza Jazdzyka któren takowe pokazał razy Oko lewe sinie y krwią zaszłe Jagoda lewa do krwi z skóry zbita na paznogciach na głowie guz szablą płazą uderzony któremu pobiciu daie Winę Panu Łaskiemu słudze W. IMci Xiędza Proboszcza Kraśnickiego.
Connotacya Miedzi z Wilkołaza przywiezioney Starey y tamże na zad nowey wziętey w Dniach 9bris 1743 Roku.
Przywieziono z Wilkołaza Garniec stary gorzałczany ważył fontów Dwadzieścia Cztery ćwierci dwie.
Tamże wzięto Kocioł gorzałczany półtora czesny ważył funtów Czterdzieści Siedm ćwierci dwie.
Item przywieziono garniec gorzałczany stary ważył funtów 27 ćw. [?]
Tamże wzięto garniec gorzałczany nowy ważył funtów 44 ćw. 2.
Przywiózł Arendarz Kocioł piwny stary ważył funtów 63 ćw. [?]
Tamże wziął Arendarz Kocioł nowy piwny ważył funtów 74 ćw. [?]""",
        "kwoty_podatki": "24,5 funta / 47,5 funta; 27 / 44,5 funta; 63 / 74 funty miedzi",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "135",
        "pagina": "66v",
        "data_rok": "1746 (9 XI)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, manifestant); Maciej Fruga (Uczciwy, obwiniony); Imć Pan Komisarz (wzm. na Stróży); Eliasz Iskielowicz [Szkielowicz?] (Niewierny, aktor); Janowa Ćwiekowa (Uczciwa, pozwana); Majer Eliaszowicz (Niewierny, aktor); Marcin Dębski (Uczciwy, pozwany); Winiarz (wzm.)",
        "kategoria": "Manifestacja / Dług z prowizją / Szkoda w gorzałce",
        "opis_sprawy": "Manifestacja J. Szubartowskiego przeciw M. Frudze o niepopieranie apelacji przed Komisarzem na Stróży; wyrok w sprawie Niewiernego Eliasza Iskielowicza przeciw Janowej Ćwiekowej o 7 zł 6 gr na żupan (nakaz zwrotu 5 zł 17 gr z prowizją, reszta u Starszych Synagogi); sprawa Niewiernego Majera Eliaszowicza przeciw M. Dębskiemu o rozlanie półsiódma garnca gorzałki (wina rozłożona równo na trzy strony).",
        "transkrypcja": """66v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Martini Episcopi Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Szubartowski Solennie Manifestował się przeciw Ucciwemu Macieiowi Frudze Iż Manifestant maiąc Dekretem przysądzono Sub Actu Feria Quarta ante Pentecosten proxima Anno 1746 ażeby pomieniony Maciey Fruga dał Manifestantowi za iego zniewagę Grzywien dwie y Sądowi Grzywien dwie od którego Dekretu pomieniony Maciey Fruga apellował do W. IMci Pana Kommissarza a Wielmożny Pan Kommissarz iechawszy na Stróżę y bawił czas niemały na Stróży a pomieniony Maciey Fruga nie cytował Manifestanta Oco Manifestant iterum atque iterum Manifestuie się że pomieniony Maciey Fruga dla zwłoki tę apellacyją uczynił ponieważ Sprawy nie popiera ani Dekretowi zadosyć nie czyni y z kimkolwiek Prawo zacznie to nigdy żadnego Dekretu nie wypełni.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Eliaszem Iskielowiczem Aktorem A Pozwaną Ucciwą Janową Ćwiekową oto ratione Złotych Siedmiu y gro. sześć które pożyczyła Pozwana u Aktora na którą to summę oddała Złotych 1 gl 14. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwaney aby Złotych Pięć y groszy Siedmnaście oddała nazaiutrz po Świętym Marcinie oraz y z prowizyją A co zaś ma pozwana pretensyi o fury powinna będzie rozsądzić się u Starszych Synagogi Kraśnickiey.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Maierem Eliaszowiczem Aktorem sprawy A Pozwanym Ucciwym Marcinem Dębskim oto ratione obalenia Rynienki przez obalenie konia stała się w gorzałce którey wyciekło koniowi garcy półsiódma. A ponieważ Strony iako Aktorowa tak y Pozwana nie chcieli Sumieniem poprawić gdyż nie wiedzą z iakiey Okazyi ta gorzałka wyciekła, Sąd między Stronami sprawę uważaiąc trzy strony tey szkody czyni winnemi tak Aktora Pozwanego y Winiarza, Aktora za to że mądrego Człowieka przy gorzałce nie osadził Pozwanego że rynienkę obalił któren lubo powiada że ta rynienka nie padła na konia tylko upadła wedle konia, Winiarza że widział y słyszał co rynienka upadła powinien był mieć baczność na konia y zarzec do niey Sąd nakazuie aby wszystkie trzy strony na tey gorzałce szkodowały.""",
        "kwoty_podatki": "2 grzywny (×2); 7 zł 6 gr (1 zł 14 gr + 5 zł 17 gr); półsiódma garnca gorzałki",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "136",
        "pagina": "67",
        "data_rok": "1746 (9 XI)",
        "osoby_i_podmioty": "Majer Eliaszowicz (Niewierny); Marcin Dębski (Uczciwy); Maryna Skatczyna [Skaczkina?] Wdowa (Pracowita, 1mus testis); Maciej Fruga (Uczciwy); Jan Szubartowski (Młynarz); Antoni Tokarczyk (Sławetny, 2dus testis)",
        "kategoria": "Wyrok (gorzałka) / Świadectwa (bójka na gospodzie)",
        "opis_sprawy": "Dokończenie wyroku M. Eliaszowicza vs M. Dębski (4 zł 10 gr aktorowi i tak samo winiarz); zeznania ze strony Macieja Frugi w sporze z Janem Szubartowskim (1. świadek Maryna Skatczyna Wdowa, 2. świadek Antoni Tokarczyk) o bójkę w gospodzie przy stole i za piecem.",
        "transkrypcja": """67.
Pozwany ma dać Aktorowi Złotych Cztery y groszy dziesięć także y Winiarz ma tyle dać Aktorowi co y Pozwany.
Sub Eodem Actu.
Świadectwo z Strony Ucciwego Macieia Frugi
1mus Pracowita Maryna Skatczyna [Skaczkina?] Wdowa Sub Juramento zeznała że nie wiem skąd im to przyszło tylko widziała że Młynarz wstał tak siedział przed Stołem a Fruga siedział za Stołem potym wstawszy na progi y dał Frudze w gębę te słowa mówiąc Winiarzu świniarzu potym znowu rzekł Fruga Młynarzowi że Młynarz powinien robić za Złodzieia drabinę za tym słowem pochwycił Młynarz stołek y cisnął nim na Frugę ale go nie trafił, powtórnie Młynarz pochwycił za stołek krótki y chciał cisnąć nim na Frugę iam się na tymże stołku położyła y rzekłam stoy Waśce nie ciśnay bo go Waśce zabijesz, potym się na Izbie pochwycili za głowy y za piec się obadwa powalili potym Antoni Tokarczyk skoczył do nich y rozwadził ich.
2dus Testis Sławetny Antoni Tokarczyk Sub Juramento zeznał te słowa siedząc z Matyaszem Frugą na gospodzie w tym przyszedł Jan Młynarz y kazał dać miodu sobie y my tenże miód pili w kupie w tym się porozchodzili inni co z nami siedzieli y iam wstał do stołu tegom nie uważał który z nich rzekł że twoia rzecz nieść drabinę za Złodzieiem, obróciwszy się ia do nich aż mówi Jan Młynarz, powinien to Młynarz nieść drabinę za Złodzieiem, a Maciey Fruga rzekł że ty, potym Młynarz wstał y oświadczył się wszystkiemi ludźmi co byli w Izbie. Za tym oświadczeniem dał mu Młynarz w gębę mówiąc te słowa ty Winiarzu świniarzu że powinien Winiarz nieść drabinę za Złodzieiem choć iż Młynarz albo cieśla robi, potym się zerwali do siebie Młynarz nim uderzył na ziemię tegom nie uważał czy go bił na ziemi czyli nie, skoczywszy do nich rozerwałem ich, potym się powtórnie Matyasz Fruga porwał na Młynarza tylko nie uważał czy go uchwycił za czuprynę czyli nie, tylko widział że go Młynarz pchnął od siebie aż upadł o ziemię, y potym ich znowu rozerwał. Jtom widział że Matyasz Fruga cisnął kwartę y drewno na Młynarza ale go nie trafił ani kwartą ani drewnem, także Młynarz chciał cisnąć stołkiem alem mu nie dał, także pochwycił za stołek y rzucił nim ale nikogo nie uderzył. Po trzeci raz darli się do siebie tam Młynarz...""",
        "kwoty_podatki": "4 zł 10 gr (×2)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "137",
        "pagina": "67v",
        "data_rok": "1746 (9–12 XI)",
        "osoby_i_podmioty": "Antoni Tokarczyk (świadek); Jan Szubartowski (Sławetny, pozwany); Maciej Fruga (Uczciwy, aktor); Mateusz Szapawa [Szapowa?] (Pracowity z Budzynia, świadek); Anna de gente Dąbrowczanka (żona Mateusza, z Budzynia, świadek); Stanisław Szotowicz (Pracowity, młodzian z Leżajska); Zofia de gente Dąbrowczanka (panna)",
        "kategoria": "Wyrok (bójka na gospodzie) / Wywód genealogiczny (Budzyń–Leżajsk)",
        "opis_sprawy": "Dokończenie zeznań A. Tokarczyka; wyrok w sprawie M. Frugi przeciw J. Szubartowskiemu (4 grzywny i 6 grzywien do Bractwa Różańca Świętego oraz po 2 grzywny sądowi i po 2 dni więzienia — apelacja M. Frugi do Burmistrzów); zeznanie genealogiczne Mateusza Szapawy i Anny Dąbrowczanki ze wsi Budzynia w sprawie pochodzenia Stanisława Szotowicza z Leżajska i Zofii Dąbrowczanki.",
        "transkrypcja": """67v.
chcąc pobić obaśmy z Młynarzem upadli na ziemię, tego nie wiem czy sam Fruga wlazł do komory czyli go Żydówka wepchnęła, Jan Młynarz zerwawszy z ziemi za nim pobiegł do komory za Frugą tam się w komorze powalili to nie wiem czy go tam bił czy nie bom nie zaraz pobiegł do nich aż mnie Żyd zawołał mówiąc podź Waśce Panie Antoni bo go zabije, przybiegłszy ia do komory zdybałem Młynarza na wierzchu a Frugę na spodzie iamo Młynarza zerwał z niego y wyprowadziłem do Izby a Fruga począł gwałtu wołać potym Żołnierze skoczyli dawszy w don w gębę wypchnęli.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Festum Sancti Martini Episcopi Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Macieiem Frugą Aktorem Sprawy A Pozwanym Sławetnym Janem Szubartowskim oto ratione pobicia Aktora na gospodzie iak się z Inkwizycyi pokazało które to pobicie stało się z tey racyi że Aktor zadał Pozwanemu że ty Młynarz toś powinien drabinę za Złodzieiem nieść, tym się nie kontentuiąc że słowem niepięknym skonfundował Pozwanego, cisnął na Pozwanego kwartę blaszaną y drewnem graniastym czego był nie powinien czynić gdyż lubo nikogo nie trafił, iednak ciękanie ma swoy obyczay że może niewinnego okaleczyć. Pozwany zaś lubo chwałę niegodną otrzymał od Aktora hałasu mówiąc, to powinien był oświadczywszy cierpliwie znieść a policzkować ani bić iako się pokazało z Inkwizycyi że nie tylko w Izbie ale y w komorze. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyje poprzysiężone przesłuchawszy nakazuie Aktorowi z którego się ta Okazyja wszczęła aby dał Pozwanemu Grzywien Cztery do Bractwa Różańca Świętego Sądowi Grzywien dwie Więzienia dwa dni siedzieć, Pozwany Aktorowi za iego pobicie iako się w obdukcyi pokazało ma dać Grzywien Sześć do Bractwa Różańca Świętego Grzywien dwie Sądowi przeprosić, Więzienia dwa dni siedzieć po wyjściu z więzienia maią się spólnie przeprosić Tym Dekretem nie kontentował się Aktor, appellował do Sławetnych Panów Burmistrzów.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sancti Martini Episcopi Proxima Anno 1746.
Przed tymże Urzędem personaliter stanąwszy pracowity Mathausz Szapawa [Szapowa?] y Anna de gente Dąbrowczanka Małżonka iego ze Wsi Budzynia Sub Juramento zeznali in hanc Juramenti notam iako pracowity Stanisław Szotowicz z Leżayska Rodzic Młodzian który upodobawszy sobie...""",
        "kwoty_podatki": "4 grzywny + 2 grzywny; 6 grzywien + 2 grzywny (na Bractwo i sąd)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "138",
        "pagina": "68",
        "data_rok": "1746 (12–14 XI)",
        "osoby_i_podmioty": "Mateusz Szapawa [Szapowa?] z Anną de gente Dąbrowczanką (z Budzynia); Stanisław Szotowicz (z Leżajska); Zofia de gente Dąbrowczanka (panna z Leżajska); Jan Cielej (Uczciwy, świadek); Wojciechowa Jazdzykowa (wzm.); Jan Szubartowski (Sławetny Ławnik); Maciej Fruga (Uczciwy); Mikołaj Nowaczek [Nowak] (Uczciwy, instancyonujący); Marcin Zdyb (Uczciwy, 1mus testis)",
        "kategoria": "Wywód genealogiczny / Ugoda pojednawcza (30 grzywien) / Inkwizycja",
        "opis_sprawy": "Dokończenie wywodu genealogicznego z Budzynia i Leżajska (pokrewieństwo Dąbrowczanek, pradziadowie Szotowicza z Leżajska); zeznanie Jana Cieleja o ćwierci tatarki spasionej u Wojciechowej Jazdzykowej; ugoda pojednawcza Jana Szubartowskiego i Macieja Frugi (zniesienie dekretów i apelacji do Trybunału Zamoyskiego pod wadium 30 grzywien); początek inkwizycji M. Nowaczka (1. świadek Marcin Zdyb).",
        "transkrypcja": """68.
Zofią de gente Dąbrowczankę Pannę których to pomienionych Anny y Zofii Dąbrowczanek Rodzice mieszkali na Przedmieściu Leżayskim ciż pomienieni Mathausz y Anna Małżonkowie zeznali y wyznali iako sobie niży sobie krewni z Pomienionym Stanisławem Szotowiczem Zofia Dąbrowczanka, Ciż pomienieni Mathausz Szapawa y Anna Małżonka iego powtórnie zeznali że nasi Rodzice Dąbrowscy Małżonkowie nie byli rodem z Leżayska ale byli przychodni y nas małemi dziećmi do Leżayska przynieśli, pomienionego zaś Stanisława Szotowicza byli z Swoich Pradziadów z Leżayska.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Jan Cielej Sub Conscientia zeznał świadectwo proszonym od Woyciechowey Jazdzykowey abym szkodę iey Obaczył spasioney bydłem którey Tatarki nie mogłem uważyć gdyż na pokosach była iednak miarkuiąc się że po szkodzie poczyniona była Za szkodę maią dać Ćwierć Tatarki.
Sub Eodem Actu.
Między Sławetnym Janem Szubartowskim Ławnikiem Kraśnickim z iedney A między Ucciwym Macieiem Frugą stała się Ugoda ratione pretensyi do siebie maiących o publiczne zniewagi y pobicia, o które to zniewagi y bicia byli Dekretami tak wóytowskiego y Ławniczego Sądu tak y z Radzieckiego iako ich Manifestów Obdukcyi Japonii w tym Sądzie są zapisane tak y w Radzieckim Protokole które to wszystkie dokumenta per Extractum iusz będący chcieli pomienieni do Sądów Naywyższych Trybunału Miast Państwa Zamoyskiego z temiż swemi papierami iść ale z inspiracyją Ducha Świętego Wszystkie pretensye do siebie maiące darowali sobie z których pretensyi ieden drugiego kwituią się, z tą iednak kondycyją że przy tey Ugodzie sami na siebie założyli Vadium która by Strona Stronie miała wspominać te przeszłe pretensye lub napotym dać okazyją lub na gospodzie lub w oczy lub przed ludźmi to ta Strona nieodpustnych powinna dać grzywien Trzydzieści per medium parti et Judicio dostać się maiących y więzienia Niedziel dwie siedzieć na co iako to Vadium na siebie założyli iako pisać nie umieiący Znaki Krzyża Świętego położyli Jan Szubartowski Maciey Fruga +
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sancti Stanislai Kostka Proxima Anno Dni 1746.
Na Instancyją Ucciwego Mikołaia Nowaka wysłuchana iest Inkwizycyja
1mus Testis Ucciwy Marcin Zdyb zeznał że Mikołay Nowak na gospodzie pijąc na tey na gospodzie miał pieniądze w kieszeni z których pożyczył dwa bite.""",
        "kwoty_podatki": "Ćwierć tatarki; 30 grzywien (wadium)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "139",
        "pagina": "68v",
        "data_rok": "1746 (14 XI)",
        "osoby_i_podmioty": "Marcin Zdyb (świadek); Wawrzyniec Pefsoniak (wzm.); Mikołaj Nowaczek (Uczciwy, instancyonujący); Zuzanna Żydówka [Żydówka] (wzm.); Jan Ćwiek (Uczciwy); Marcin Morel (Uczciwy); Antoni Dudek (Uczciwy); Jan Kępa z córką Maryną (Uczciwy, aktor); Jadwiga Potokowiczowa (Sławetna, pozwana); Szymon Kochanek [Kotronek?] (Uczciwy, 1mus testis); Franciszek Barankowicz (Uczciwy); Antoni Okoń (Uczciwy)",
        "kategoria": "Inkwizycja (kieszeń z pieniędzmi) / Obraza i pobicie",
        "opis_sprawy": "Dokończenie zeznań M. Zdyba (pożyczka 2 bitych dla W. Pefsoniaka, szukanie pieniędzy przez Żydówkę, bójka J. Ćwieka, M. Morela i A. Dudka); wyrok w sprawie J. Kępy i córki Maryny przeciw J. Potokowiczowej o wyzwiska i rozsypanie mąki (po 1 grzywnie i więzienie); zeznanie Sz. Kochanka [Kotronka?] w sprawie M. Morela przeciw Nowaczkowi; początek dylacyi M. Nowaczka.",
        "transkrypcja": """68v.
Wawrzyńcowi Pefsoniakowi po małej chwili będąc podpitym dużo, szukał pieniędzy y nie mógł namacać potym szukał po ziemi y po sieni nie znalazł bo w kieszeni były wzięła go Żydówka potym iak nie mógł naleść lubo im narzekał Nowaczek do brali się y zeszli naypierwey zaczął Jan Ćwiek, iak się wytrzęśli zaraz skoczył Marcin Morel dał mu w gębę, a Dudek go z tyłu począł bić, potym Żydówka na tarta w kieszeni y znalazszy zaraz się rzucili do niego Żupan zdieli z niego y pieniądze wzięli.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Kępą y Maryną Córką iego Aktorami a pozwaną Sławetną Jadwigą Potokowiczową oto ratione pobicia Córki Aktora y mówienia ty kurwo y nazad odpowiedziała to iey rzekła Córka Aktora Pozwaney tyś sama kurwa czego by ta nie powinna mówić starcy gospodyni y do tego nieukazana dawać kurwestwa a że zaś pokazało się że była Pozwana Okazyją do zwadki y iey garczek wydzierała y mąkę iey rozsuta. Sąd między Stronami sprawę wyrozumiawszy nakazuie Córce Aktorowey lubo iey dała okazyją Pozwana to powinna była cierpliwie znieść oświadczywszy za co ma dać Pozwaney grzywnę iednę y Sądowi grzywnę iednę, Pozwana także powinna dać Aktorowi grzywnę y Sądowi grzywnę iednę y na więzienie dobrowolne maią iść Obiedwie a po wyjściu z więzienia maią się przeprosić.
Sub Eodem Actu.
Na Instancyją Ucciwego Marcina Morela y innych którzy natenczas byli przy hałasie Ucciwy Szymon Kochanek [Kotronek?] zeznał żem do sieni wlazł na kuwaniu to widział że naypierwey począł się trząść Jan Ćwiek y potym wszyscy wytrzęśli się potym iak się wytrząsnęli zdjął Żupan Nowaczek z siebie y położył na stole, potym Żydówka pomacała podaczyni y namacała pieniądze y chciała ich wziąć Franciszek Barankowicz nie dał iey brać w tym razie iak pieniądze skaczyli poczęli mówić że ty pieniądze masz u siebie a my o nie trząść się musieli y skoczył Marcin Morel do Nowaczka dał mu w gębę a Antoni Dudek z tyłu za kark widziałem co razy uderzył ale więcey nie bili bośmy go nie dali bić, y nowaczek im nie mówił przy którego nie tylko co pijany był to samo nie wiedział co robił.
Sub Eodem Actu.
W sprawie Akcyi między Ucciwym Mikołaiem Nowakiem Aktorem A Pozwanymi Ucciwemi Marcinem Morelem Antonim Dudkiem Antonim Okoniem y innemi którzy byli przy tey Akcyi a ponieważ wszyscy do sprawy...""",
        "kwoty_podatki": "2 bite; 1 grzywna (×4)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "140",
        "pagina": "69",
        "data_rok": "1746 (14–18 XI)",
        "osoby_i_podmioty": "Mikołaj Nowaczek (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany); Antoni Dudek (Uczciwy, pozwany); Franciszek Barankowicz (Uczciwy, pozwany); Antoni Okoń (Uczciwy, pozwany / protestant); Srusia [Frusia?] Żydówka (służąca u szynkarza, świadek)",
        "kategoria": "Wyrok (bójka i zaginione pieniądze w gospodzie)",
        "opis_sprawy": "Dylacyja w sprawie M. Nowaczka przeciw F. Barankowiczowi i A. Dudkowi; protestacja A. Okonia z braćmi przeciw M. Nowaczkowi; zeznanie Sruśki [Frusi?] Żydówki u szynkarza, że znalazła w kieszeni 3 tynfy i szóstak bity; wyrok z 18 XI 1746 r. w sprawie M. Nowaczka przeciw A. Okoniowi, M. Morelowi, A. Dudkowi i F. Barankowiczowi (kary grzywien i zwrot przepitych pieniędzy).",
        "transkrypcja": """69.
nie stanęli na których fundament naywiększy lubo to Barankowicz o pieniądze y Antoni Dudek co bił więc Sąd daie dylacyją do Piątku przyszłego ażeby Pozwani jak stawili iako to Dudka y Barankowicza y sam bez Pozwu aby stanęli.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Antoni Okoń z innemi Braci swoiemi Protestowali się solennie przeciw Mikołaiowi Nowaczkowi iako protestantom zadał że mi z krewcy pieniądze ukradli na co protestanci maią świadectwo iutro mówił Mikołay Nowaczek do pewney białogłowy która go prosiła aby iey gorzałki kupił którey odpowiedział że nie mam bo ich skradli.
Sub Eodem Actu.
Na Instancyją Mikołaia Nowaczka Srusia [Frusia?] Żydówka zeznała żem ia te pieniądze namacała w kieszeni y o nich opowiedziałam potym skoczył Barankowicz y wziął te pieniądze potym na stół wysypał ale ia nie wiem ile ich było tylko żem od matki słyszała że ich było tynfów trzy y szóstak bity y tegom nie widziała żeby który bił bom stała u szynkwasu patrzyłam swego.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Stanislai Kostka Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Mikołaiem Nowakiem Aktorem sprawy A Pozwanemi Ucciwemi Antonim Okoniem Marcinem Morelem Antonim Dudkiem Franciszkiem Barankowiczem oto ratione trzęsienia y o pieniądze na gospodzie na co z świadectwa nie pokazało się aby się trzęśli a lubo te pieniądze nalazły się u Aktora w kieszeni to powinni byli Pozwani te pieniądze wziąć y oświadczyć się ludźmi którzy tam byli, a nie bić Za które pobicie Sąd nakazuie aby Aktor za swoie nieostrożność y pijaństwo dał Pozwanym za ich konfuzyją grzywnę iednę Sądowi grzywnę iednę także ma pamiętać aby nikogo nie poił na swoie złe do tego nikogo nie posądzał. Pozwani zaś Aktorowi maią dać grzywnę iednę y Sądowi grzywnę iednę a to z tey racyi nie powinni byli się pijanemu przeciwić kiedy im nie kazał się trząść y za nim nie chodzić od gospody do gospody sami sobie hałasu szukając te zaś pieniądze które wzięli maią złożyć y oddać Aktorowi które przepili Antoniemu Dudkowi Sąd nakazuie aby dał Aktorowi grzywnę iednę Sądowi grzywnę iednę za to że on nie bywszy przy tey okazyi ale iak prętko wpadł do Izby tak zaraz Aktora y w więzieniu maią siedzieć póto póko nie uspokoią stronę...""",
        "kwoty_podatki": "3 tynfy i szóstak bity; 1 grzywna (×6)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "141",
        "pagina": "69v",
        "data_rok": "1746 (23 XI – 1 XII)",
        "osoby_i_podmioty": "Grzegorz Jazdzyk (Uczciwy, instancyonujący); Franciszek Panczyk (Niewierny? / Sławetny, 1mus testis); Pan Łaski (sługa Imć Księdza Proboszcza, obwiniony); Jaskowa (gospodyni); Pan Strzygowski (wzm.); Mikołaj Okoń (Sławetny Deputat); Wojciech Potokowicz (Sławetny Cechmistrz); Michał Grymuza (Sławetny Cechmistrz Kunsztu Szewskiego); Jan Okoń (Uczciwy, poręczony)",
        "kategoria": "Inkwizycja (bójka z szablami) / Poręka cechmistrzów",
        "opis_sprawy": "Inkwizycya na instancyję Grzegorza Jazdzyka (1. świadek Franciszek Panczyk) o bójkę w gospodzie u Jaskowej, gdzie sługa ks. Proboszcza Pan Łaski ze Strzygowskim dobyli szabel i poranili Jazdzyka; początek poręki cechmistrzów szewskich (Mikołaj Okoń, Wojciech Potokowicz, Michał Grymuza, Franciszek Panczyk) za Jana Okonia (1 XII 1746).",
        "transkrypcja": """69v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctae Catharinae V. et M. Proxima Anno Domini 1746.
Na Instancyją Ucciwego Grzegorza Jazdzyka wysłuchana iest Inkwizycyja
1 Testis Sławetny Franciszek Pancik [Panczyk] to zeznał po przysięgą iż ia poszedłem na gospodę do Jaskowej a Grzegorz Jazdzyk tańcował w tym przychodzi Pan Łaski sługa IM. Xiędza Proboszcza mówiąc te słowa do Jaskowey kto ci pozwolił grać Jaskowa odpowiedziała wyście grali czemuż ia nie mam kazać grać w tym rzekł P. Łaski do Skrzypka nie gray y uchwycił za skrzypce a Grzegorz Jazdzyk mówił gray w tym obróciwszy się P. Łaski popchnął Jazdzyka w tym się zerwali brat Jazdzyka y on sam y inni ale Strzygowski rozerwał ich potym po zerwaniu między Stronami Jazdzyka P. Łaski pytał się Strzygowskiego skąd waść tego Eteha Strzygowski rzekł z namiastego Chłop tu kanalia on iest z Przedmieścia złośnicy Łaski uderzył Jazdzyka wkoncu w gębę potym się zerwali a Łaski uderzył szablą w głowę Jazdzyka potym my Szablę widząc dali wszyscy pod stoł w tym potym Łaski z Strzygowskim wbiegli do sieni potym w sieni bił gdy iednak o Strzygowskiego rzeźbić zaczął tegom nie widział żeby mu Strzygowski dawał szablę ale Łaski z gołą Szablą wbił do Izby y uderzył Szablą Jazdzyka na powtór skoczyli wydarto P. Łaskiemu Szablę Strzygowskiego w ten czas rozeszli.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1746.
Przed tymże Urzędem y Aktami Ninieyszemi przysięgłemi Kraśnickiemi personaliter stanąwszy Sławetni Mężowie Mikołay Okoń Deputat S.Z. Woyciech Potokowicz, Michał Grymuza Cechmistrz...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "142",
        "pagina": "70",
        "data_rok": "1746 (1–5 XII)",
        "osoby_i_podmioty": "Mikołaj Okoń (Sławetny Deputat); Wojciech Potokowicz (Sławetny); Michał Grymuza (Sławetny Cechmistrz); Franciszek Panczyk (Sławetny Vice-Cechmistrz, 1mus testis); Jan Okoń (Uczciwy, obwiniony); Antoni Szulciński (Uczciwy, instancyonujący / poszkodowany); Pan Strzygowski (wzm.); Bryczkowa (wzm.)",
        "kategoria": "Poręka cechowa / Inkwizycja (pchnięcie gnypem)",
        "opis_sprawy": "Zakończenie rękojmi cechmistrzów szewskich (M. Okoń +, W. Potokowicz +, M. Grymuza +, F. Panczyk +) za Jana Okonia; inkwizycya na instancyję Antoniego Szulcińskiego (1. świadek Franciszek Panczyk Vice-Cechmistrz) o kłótnię na kolacyi cechowej w komorze u Jana Okonia, przerwanie żupana i zranienie gnypem.",
        "transkrypcja": """70.
Kunsztu Szewskiego Franciszek Panczyk Vice Cechmistrz tegoż Kunsztu ciż pomienieni Sławetni Mężowie biorą na rękomią Ucciwego Jana Okonia który to Jan Okoń uczynił złą akcyją którego obliquiują stawić do Sądu kiedy tego będzie potrzeba, inquantum aby go nie mieli stawić Obliguią się y przyrzekaią przed pomienionym Urzędem iako powinni będą za niego we Wszystkim odpowiedzieć y według Dekretu zadosyć w Jego Akcyi uczynić co się będzie komu należało Na co dla lepszej wagi rękami swemi iako pisać nie umiejący Znaki Krzyża świętego położyli Mikołay Okoń + Woyciech Potokowicz + Michał Grymuza + Franciszek Panczyk +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Nicolai Episcopi Proxima Anno Dni 1746.
Na Instancyją Ucciwego Antoniego Szulcińskiego Wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Sławetny Franciszek Panczyk Vice Cechmistrz Kunsztu Szewskiego Sub Juramento recognovit że ia siedziałem w komorze u Jana Okonia gdyż tam na ten czas kolacyja w Jego domu Cechowa była, y mówił do mnie Jan Okoń Panie Cechmistrzu Pan Strzygowski do Izby do siebie prosi ia rozumiejąc że prawda wyszedłem z komory do Izby tegoż Strzygowskiego w Izbie nie było tylko Jan Okoń siedział za stołem z bracią Cechowemi, wyszedłszy Bryczkowa do niego piła mówiąc dobre zdrowie waszeci Panie Strzygowski tenże Jan Okoń rozgniewawszy się wyszedł z za stoła siadł przed stołem potym dawali pieczenią co od kolacyi zbyło Jan Okoń począł brać nie czekając, aż mu rzekł Antoni Szulciński poczekay że dla ciebie to ieszcze koraię potym za tym słowem rozgniewał się że w mey Chałupie poczynacie sobie wszyscy, y pochwyciwszy nóż co na stole cisnął o ziemię aż zgasła zagasiwszy, Zawołaliśmy na młodszych aby go z Izby nie puścili, tenże Jan Okoń nie dał szemu a Żupana połę gorąciem przeciął Sukno y podszewkę y w komorze przetrząszy uciekł na Dwór, potym znowu iak zaświecili przyszedł do Izby y siadł przed stołem, potym zerwawszy się na...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "143",
        "pagina": "70v",
        "data_rok": "1746 (5 XII)",
        "osoby_i_podmioty": "Franciszek Panczyk (1mus testis); Antoni Szulciński (Uczciwy, poszkodowany); Jan Okoń (Uczciwy, obwiniony); Maciej Bryczek (Uczciwy); Wawrzyniec Pefsoniak (Uczciwy, 2dus testis); Bieńkowa (wzm.); Lejbuś (szynkarz, wzm.); Kidaczowa (wzm.)",
        "kategoria": "Inkwizycja (pchnięcie gnypem w cechu szewskim)",
        "opis_sprawy": "Dokończenie zeznań F. Panczyka (M. Bryczek zobaczył krew na plecach A. Szulcińskiego, zaprowadzenie do cyrulika); zeznanie 2. świadka Wawrzyńca Pefsoniaka o piciu gorzałki u Lejbusia z Janem Okoniem i spotkaniu z rannym Szulcińskim koło Kidaczowej.",
        "transkrypcja": """70v.
Dwór wyszedł w niedługim czasie Antoni Szulciński zerwawszy się y poszedł na Dwór nim poszedł zabraniałem mu mówiąc do niego Antoni nie chodź bo widzisz co iednemu zrobił żeby y tobie co złego nie uczynił, na to nic nie dbając y te słowa mówiąc do mnie że się go nie boię bom mu nic nie winien y poszedł na Dwór po małej chwili na Dworze y w sieni gwałtu wołał y do Izby przybiegłszy skarżył się przed nami ze mu połę u Żupana rozdarł a o ranie nic nie mówił aż go Maciey Bryczek obrócił plecami do światła aż krew obaczyli y onże sam Antoni krew obaczywszy zaraz mdleć począł obmorywać y począł nas prosić abyśmy go do Cerulika zaprowadzili y zaprowadziliśmy ale tego nikt nie widział iakim sposobem ta rana dostała mu się.
2dus Testis Ucciwy Wawrzyniec Pefsoniak Sub Juramento recognovit Iż przyszedł do mnie do moiey Chałupy przede dniem Jan Okoń y obudził mnie pootwierałem sam sobie odsunął y wlazł do Izby mówiąc te słowa że wezmę szóstak bity y poydziemy napijemy się gorzałki u Leybusia y czekał na mnie póko po troszę nie ubrałem y poszliśmy razem idący razem z Bieńkową y z Janową Okoniową y Jan Okoń iusz ku Kidaczowey przyszliśmy w tym drzwiami trzasnął Antoni Szulciński wychodząc na Dwór z Chałupy Jana Okonia w tym się Jan Okoń spytał kto to tam wyszedł a Szulciński odpowiedział że ia w tym się wrócił Jan Okoń do niego y te słowa mówił Szulciński ty że day mi pokóy czego ty chcesz pamiętay że tego będziesz żałował y temi słowy mówił czyże słopadu day mi pokóy po małej chwili przybiegł Jan Okoń do nas y mówił wszystko ty leniłem między nami kłótnie robisz a teraz y popamiętasz, w tym my poszli na gorzałkę do Leybusia alem nie wiedział czy on skaleczył był Szulcińskiego.
Sub Eodem Actu.""",
        "kwoty_podatki": "1 szóstak bity",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "144",
        "pagina": "71",
        "data_rok": "1746 (5 XII)",
        "osoby_i_podmioty": "Antoni Dudkowicz (Uczciwy, 3tius testis); Jan Okoń (Uczciwy, obwiniony); Antoni Szulciński (Uczciwy, poszkodowany); Maciej Bryczek (Uczciwy, 4tus testis); Jan Morel (Sławetny Ławnik); Maciej Latoszowicz (Sławetny Ławnik); Antoni Tokarczyk (Sławetny Ławnik); Cerulik (wzm.)",
        "kategoria": "Inkwizycja / Obdukcja (rana gnypem)",
        "opis_sprawy": "Zeznania 3. i 4. świadka (Antoni Dudkowicz i Maciej Bryczek) o kolacyi cechowej w domu Jana Okonia i wyjęciu przez A. Szulcińskiego garści krwi zza pazuchy na dworze; obdukcja A. Szulcińskiego leżącego u cyrulika przez ławników J. Morela, M. Latoszowicza i A. Tokarczyka (rana gnypem pod lewą łopatką).",
        "transkrypcja": """71.
3tius Testis Ucciwy Antoni Dudkowicz Sub Juramento zeznał Iż będąc w Cechu na ten czas prześwietny y zostało było od kolacyi y kazali te ostatki dać na stół w tym też wziął Jan Okoń kawałek pieczeni w tym się odezwał Antoni Szulciński że poczekay bracie iest tu przecie od Ciebie starszy o co się rozgniewał się Jan Okoń y świecę zrzucił ze stołu mówiąc te słowa kiedy mi w mey Chałupie rozganiacie nie dacie potym rzekł Szulciński słuchay ty kiepie albo to twoia Chałupa w szatę oycowa y teraz braterska, y w tym poszedł do komory y zamknąwszy się ani wyidźiey albo nam Chleba day, żadnego do siebie nie puszczał ko albo bratu albo Panu Cechmistrzowi potym Pan Cechmistrz wstał y poszedł do komory y przyniósł Chleba. tenże Jan Okoń wyszedł z Komory poszedł na dwór przyszedłszy do Izby zawołali Panowie Cechmistrze na młodszych aby go nie puścić z Izby, Jazdzyk skoczywszy zamknął drzwi y w tym razie połę mu u Żupana przerżnął widząc że mu przerżnął Żupan obawiając się puścił go na dwór, potym stanął przed stołem Jazdzyk patrzaycie ino Panowie Bracia co mi uczynił Żupan pokazuiąc, potym rzekł Szulciński przecie on tu nie musi kłóć wszystkich a na przód ich potrzeba iść, Panczyk do niego mówiąc nie chodźcie Antoni może on y w sieni stać, potym nie słuchając wyszedł na Dwór po małej chwili aż wołał gwałtu y przyszedł do Izby pokazywał Żupan rozdarty mówiąc do Braci co to takiego że to On będzie każdego zabijał potym poszedł Bryczek y obrócił go tyłem do światła Antoni Szulciński sięgnął ręką za pazuchę y wyjął krwi garść potym my go wzięli y poszliśmy z nim do Cerulika.
4tus Testis Ucciwy Maciey Bryczek Similia recognovit.
Sub Eodem Actu.
Na Instancyją Antoniego Szulcińskiego byli deputowani Sławetni Mężowie Jan Morel Maciey Latoszowicz Antoni Tokarczyk Ławnicy którzy przyszedłszy do tegoż pomienionego Antoniego Szulcińskiego u Cerulika leżącego widzieli ranę gnypem rzeznianym...""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "145",
        "pagina": "71v",
        "data_rok": "1746 (5–7 XII)",
        "osoby_i_podmioty": "Antoni Szulciński (Uczciwy, obdukant); Jan Okoń (Uczciwy, obwiniony); Marko Józefowicz (Niewierny, aktor); Jakub Bielecki (Uczciwy, pozwany); Wawrzyniec Les [Lisiak?] (Uczciwy, aktor); Józefowa Kozina (Uczciwa, pozwana); Antoniowa Szulcińska (Uczciwa, aktorka)",
        "kategoria": "Obdukcja / Długi / Skarga żony okaleczonego",
        "opis_sprawy": "Dokończenie obdukcji A. Szulcińskiego (rana długości 3 członków pod lewą łopatką zadana przez J. Okonia); wyrok w sprawie Marka Józefowicza przeciw Jakubowi Bieleckiemu o 26 zł 22 gr (nakaz spłaty 7 zł 17 gr w tydzień); wyrok dla Wawrzyńca Lesa [Lisiaka?] przeciw Józefowej Kozinie o 9 zł 2 gr reszty za pszenicę; początek skargi Antoniowej Szulcińskiej w imieniu rannego męża.",
        "transkrypcja": """71v.
na długość trzy razy na członków półczwarta na boku lewym pod łopatką którey rany iest przyczyną Ucciwy Jan Okoń.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta in Vigilia Immaculatae Conceptionis Beatissimae Virginis Mariae Proxima Anno Dni 1746.
W sprawie y Akcyi między Niewiernym Markiem Józefowiczem Aktorem A Pozwanym Ucciwym Jakubem Bieleckim oto ratione długu Złotych 26 gro. 22 sobie Aktor pretendował u Pozwanego Pozwany nie przyznał tylko Zło. 18 na które Złotych 18 dał Pozwany Aktorowi dał Żyta półkorca a korzec po Złotych 16 był co czyni Złotych ośm za półkorca item zasowego dał Pozwany żyta korzec za Złotych 10 z czego tedy długu zostaie Zło: ośm y gro. 22 Item po porachunku długu nowego za trunek Zło: 3 gr 6 co uczyni długu z pierwszego y z przyczyny nowego Zło. 11 y gro. 28. Sąd tedy między Stronami sprawę wyrozumiawszy unikając obrazy Pana Boga z Oba dwu stron nakazuie Pozwanemu ażeby na te Zło: ośm y groszy 22 sprzecznych dał Zło. 4 y groszy 11 Wszystkiego tedy długu ma oddać y z przyczyny Złotych trzema y groszy sześciu Złotych Siedm y groszy Siedmnaście te tedy pieniądze ma oddać Pozwany od Dnia dzisieyszego za tydzień bez żadney dylacyi na dalszy czas, Aktor zaś wszystkie pisma w regestrze swoim przeciw Pozwanemu ażeby wygłuzował.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Wawrzyńcem Lesem Aktorem A Pozwaną Józefową Koziną oto ratione Zło: 13 przyznanych za korzec pszenice na które Zło: 13 oddała Aktorowi Zło: 3 y gro: 28 Sąd między Stronami sprawę wyrozumiawszy nakazuie uważając że przez ten niemały czas będąc winna a w oddaniu nie poczuwa się więc ma iść na więzienie z którego nie będzie wypuszczona póko się nie zaręczy na który czas odda Zło: 9 y gro: 2.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Antoniową Szulcińską która wnosi skargę o Męża okaleczonego gnypem od Ucciwego Jana Okonia A ponieważ...""",
        "kwoty_podatki": "26 zł 22 gr (7 zł 17 gr); 13 zł (3 zł 28 gr + 9 zł 2 gr)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "146",
        "pagina": "72",
        "data_rok": "1746 (7–9 XII)",
        "osoby_i_podmioty": "Antoniowa Szulcińska (Uczciwa); Antoni Szulciński (Uczciwy, poszkodowany); Jan Okoń (Uczciwy, pozwany); Maciej Latoszowicz (Sławetny Ławnik, komplanator); Jan Szubartowski (Sławetny Ławnik, komplanator); Michał Grymuza (Sławetny Ławnik, komplanator); Bartłomiej Rzadkowski (Uczciwy Wójt z Przedmieścia Zarzecza, komplanator); Maciej Fruga (Uczciwy, manifestant); Szymon Marszałek (Sławetny Wójt Kraśnicki); Andrzej Sadłowski (Sławetny Pisarz)",
        "kategoria": "Kompromis cechowy (16 grzywien) / Manifestacja",
        "opis_sprawy": "Wyznaczenie opiekuna z urzędu dla A. Szulcińskiego; wyrok kompromisoryjny rozjemców (M. Latoszowicz, J. Szubartowski, M. Grymuza oraz Wójt z Zarzecza Bartłomiej Rzadkowski) w sprawie zranienia gnypem A. Szulcińskiego przez J. Okonia: 16 grzywien cierpliwości, 5 grzywien sądowi, 3 funty wosku do ołtarza św. Anny, tydzień więzienia i przeprosiny (podpisy znakami krzyża +); początek manifestacji M. Frugi przeciw Wójtowi Sz. Marszałkowi i Pisarzowi A. Sadłowskiemu.",
        "transkrypcja": """72.
pomieniona Szulcińska nie może sama wnosić skargi iako by się należało także y sam Antoni Szulciński nie może stanąć przez swoie Okaleczenie Zaczyn Sąd tę sprawę zdaie na przyjaciół aby sobie po dwóch Mężów na Komplanacyją wzięli y z Sądu za Superarbitra będzie przydany a ieżeli ta sprawa do finalney nie przyidzie ugody. Zaczyn potym że niedoszłey ugodzie nastąpi Dekret y będzie przydany z Sądu pomienioney Szulcińskiey za Opiekuna który od niey promować przed Sądem dolegliwości Męża iey będzie.
Sub Eodem Actu.
Na Instancyją Ucciwego Antoniego Szulcińskiego w bok lewy gnypem okaleczonego z którego strony byli za przyjaciół na Kompromis zaproszeni Sławetni Mężowie Maciey Latoszowicz y Jan Szubartowski Ławnicy Z Strony zaś Ucciwego Jana Okonia byli na tenże kompromis zaproszeni Sławetny Michał Grymuza Ławnik y Ucciwy Bartłomiej Rzadkowski Wóyt z Przedmieścia Zarzecza którzy przesłuchawszy Inkwizycyje poprzysiężone z których wyrozumiawszy niewinność Okaleczonego Antoniego Szulcińskiego lubo by mu przynależało aby miał grzywien więcey od Sądu kompromissoryalnego przysądzonych ale na to uważając Sąd lekkomyślność Antoniego Szulcińskiego że mu zabraniano y rozmawiano aby na dwór nie wychodził y bez guza tego mógł by był bydź ażeby był słuchał, iednakże Sąd temuż naznacza y nakazuie ażeby Jan Okoń dał za cierpliwość Grzywien Szesnaście zupełnych Sądowi Grzywien pięć Do Ołtarza Cechowego Anny Świętey Wosku funtów trzy y Więzienia ma zasiąść w Poniedziałek przyszły w którym ma siedzieć do Soboty po Wyjściu z więzienia ma poranionego przeprosić y Wszystkich Braci Cechowych Jako się tym Kompromissem Kontentować będziemy powtórnie daiemy ręce y iako pisać nieumietni kładziemy Znaki Krzyża Świętego Antoni Szulciński + Jan Okoń +
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Immaculatae Conceptionis Virginis Mariae Proxima Anno Dni 1746.
Przed tymże Urzędem y Aktami Wyżey przysięgłemi Kraśnickiemi Osobiscie stanąwszy Ucciwy Maciey Fruga Przedmieszczanin Kraśnicki Solen...""",
        "kwoty_podatki": "16 grzywien + 5 grzywien; 3 funty wosku",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "147",
        "pagina": "72v",
        "data_rok": "1746 (9–14 XII)",
        "osoby_i_podmioty": "Maciej Fruga (Uczciwy, manifestant); Szymon Marszałek (Sławetny Wójt Kraśnicki, obwiniony); Andrzej Sadłowski (Sławetny Pisarz, obwiniony); Berek Markowicz (Starozakonny, obywatel kraśnicki); Antoni Petrykowski (Sławetny Burmistrz); Mortko Abramowicz (Starozakonny); Mosiek Wnuk Boruchowicz (Starozakonny); Szymon Szankiewicz (Sławetny Burmistrz); Mateusz Biegay (Sławetny były Burmistrz); Jan Szubartowski (Sławetny Ławnik); Imć Ksiądz Szykowski [Szymkowski?] (Przeor Konwentu Kraśnickiego); Marcin Koza (Uczciwy, aktor); Franciszek Panczyk (Sławetny, pozwany); Grzegorz Grymuza (wzm.)",
        "kategoria": "Manifestacja (przekupstwo rozjemców) / Jastka szewska",
        "opis_sprawy": "Manifestacja M. Frugi przeciw Wójtowi Sz. Marszałkowi i Pisarzowi A. Sadłowskiemu o pobranie po 15 zł (razem 30 zł) od Berka Markowicza podczas komplanacyi (z udziałem A. Petrykowskiego, M. Abramowicza i M. Wnuka Boruchowicza, ujawnione przez Burmistrza Sz. Szankiewicza przy M. Biegayu, J. Szubartowskim i ks. Przeorze Szykowskim); początek sprawy M. Kozy przeciw F. Panczykowi o 20 zł za jastkę Grymuzińską.",
        "transkrypcja": """72v.
nie z Wielkim żalem Manifestował się przeciw Sławetnym Szymonowi Marszałkowskiemu Wóytowi Kraśnickiemu y Andrzejowi Sadłowskiemu Pisarzowi którzy zapomniawszy boiaźni Bożey y miłości bliźniego będąc proszonemi odemnie Manifestanta y Od Starozakonnego Berka Markowicza Obywatela Kraśnickiego za przyjaciół na Kompromis do tychże pomienionych byli Szymona Marszałkowskiego y Andrzeia Sadłowskiego byli także zaproszeni za przyjaciół Sławetny Antoni Petrykowski Bur. Kraś. y dwóch Starozakonnych Mortko Abramowicz Arendarz Kraśnicki y Mosiek Wnuk Boruchowicz. Ciż pomienieni między mną Manifestantem y między Berkiem Markowiczem spisawszy kompromis za którego wzięli dwóch zapłaty Szymon Marszałkowski y Andrzej Sadłowski od Berka Markowicza po Złotych piętnaście na swoię Osobę, Oczym doniósł mnie Manifestantowi Sławetny Szymon Szankiewicz Bur. Kraś. przy Ludziach Wiary godnych iako to przy Sławetnym Mateuszu Biegaiu Burmistrzu przeszłym przy Janie Szubartowskim Ławniku y przy IMci Xiędzu Szykowskim [Szymkowskim?] Przeorze Konwentu Kraśnickiego, przy których to pomienionych Świadkach Sławetny Szymon Szankiewicz dał mnie Manifestantowi rękę iako się przy tym utrzymam że wzięli Złotych 30 obadwa po Zło: 15 które słowa y postanę mówi lepiej utrzymam. Oco iterum atque iterum Manifestant manifestował się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Luciae Virginis et Martyris Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Marcinem Kozą Aktorem Sprawy A Pozwanym Sławetnym Franciszkiem Panczykiem oto ratione Jatki Grymuzińskiey którą stargował Pozwany za Złotych Dwadzieścia u Grzegorza Grymuzy, któren lubo prawda że by powinien bydź Sukcessorem do tey Jatki ale przez swe złe Akcyje Sukcessyją...""",
        "kwoty_podatki": "30 zł (2 × 15 zł); 20 zł (jastka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "148",
        "pagina": "73",
        "data_rok": "1746 (14–16 XII)",
        "osoby_i_podmioty": "Marcin Koza (Uczciwy, aktor); Franciszek Panczyk (Sławetny, pozwany); Grzegorz Grymuza (wzm.); Andrzej Sadłowski (Sławetny Pisarz); Stanisław Grymuza (nieboszczyk); Jan Grymuza (wzm.); Gorayski (wzm.); Michał Grymuza (Sławetny); Pan Kamiński (wzm.); Marko Józefowicz (Niewierny, aktor)",
        "kategoria": "Wyrok (podział sumy za jastkę szewską) / Dług",
        "opis_sprawy": "Wyrok w sprawie M. Kozy przeciw F. Panczykowi o 20 zł za jastkę Grymuzińską: 5 zł dla A. Sadłowskiego (za 20 snopów żyta skradzionego przez G. Grymuzę), 5 zł dla Michała Grymuzy (z 12 zł 15 gr długu po Stanisławie i Janie Grymuzach) oraz 10 zł w dwóch ratach po 5 zł dla Marcina Kozy; początek sprawy Marka Józefowicza przeciw Adamowi Pefsoniakowi.",
        "transkrypcja": """73.
traci z tey racyi naprzód Sławetnemu Andrzejowi Sadłowskiemu pokradł Żyto na Niwce iako się z Inkwizycyi pokazało że wiózł Żyto w Snopach za to Żyto w snopach pokradzione przyądził Sąd Dekretem Sub Actu Feria Quarta post Festum Sanctae Annae Proxima Anno Dni 1746 ażeby Pozwany dał Andrzejowi Sadłowskiemu Złotych pięć za półkorca Żyta, Item druga pretensyja pomienionego do tey Jatki że zapłacił Nieboszczyk Jan Grymuza za Nieboszczyka Stanisława Grymuzę za dwie skór wziętych u Gorayskiego Złotych 11 gr 15 z Złotych 14 dał był Niebi Stanisław Grymuza Janowi Grymuzie bratu z tych trzech y groszy 15 Nieboszczykowi Grymuzinie dała po śmierci męża swego Janowi Grymuzie Złoty ieden należy się Zło: 9 y gr 15 o któren dług upomina się jako syn oycyn Sławetny Michał Grymuza y iusz upominaiąc się przez tak długi czas a nie mógł odebrać więc ustąpił dobrowolnie Złotych Cztery y groszy 15, a o pięć Złotych upomina się Item trzecia pretensyja do tey Jatki że między pomieniony Marcin Koza za Wóz któren wziął Grzegorz Grymuza od IM Pana Kamińskiego Zło: 15 które pieniądze wziąwszy y uciekł z niemi y te pieniądze przemarnował. Sąd między Stronami co widząc Pozwany że iest dużo pretensyi do tey Jatki więc ią chce porzucić mówiąc a Cechową Jatkę przyjąć y na niey robić. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu iako raz stargował tę Jatkę tak też według targu pieniądze były oddane, iako to iusz Dekretem przysądzonych Sławetnemu Andrzejowi Sadłowskiemu Złotych pięć, Sławetnemu Michałowi Grymuzie Złotych pięć po świętym Franciszku Wyznawcy nazaiutrz w Roku przyszłym 1747 ponieważ Syn deklarował tak długo czekać. A lubo Marcin Koza pretenduie Zło: 15, ale Pozwany nie ma dać tylko Zło: 10 dwiema ratami po Zło: 5 pierwsza rata po Świętych Trzech Królach nazaiutrz, druga rata po Jarmarku Kwietnim Kraśnickim przy odebraniu tych Złotych 20 ma bydź od wszystkich kwitowany, Złotych pięć pomieniony Marcin Koza za Wóz ma rekirować na Grzegorzu Grymuzie.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Luciae Virginis Proxima Anno Dni 1746.
W sprawie y Akcyi między Niewiernym Markiem Józefowiczem Aktorem...""",
        "kwoty_podatki": "20 zł (5 zł + 5 zł + 10 zł); 11 zł 15 gr / 12 zł 15 gr / 9 zł 15 gr; 15 zł (wóz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "149",
        "pagina": "73v",
        "data_rok": "1746 (16–19 XII)",
        "osoby_i_podmioty": "Marko Józefowicz (Niewierny, aktor); Adam Pefsoniak (Uczciwy, pozwany); Łukasz Pełka (Uczciwy, aktor); Kazimierz Ćwiek (Uczciwy, pozwany); Antoni Szulciński (Uczciwy, protestant); Maciej Latoszowicz (Sławetny); Jan Szubartowski (Sławetny); Michał Grymuza (Sławetny); Bartłomiej Rzadkowski (Uczciwy); Jan Okoń (Uczciwy); Cerulik (wzm.)",
        "kategoria": "Dług / Przysięga (kradzież bez lica) / Protestacja",
        "opis_sprawy": "Wyrok w sprawie M. Józefowicza przeciw A. Pefsoniakowi o 6 zł (oddać 3 zł wobec naprawy meretek za 3 zł); wyrok w sprawie Ł. Pełki przeciw K. Ćwiekowi o podejrzenie kradzieży siekiery, lemiesza i snopków bez lica (przysięga pozwanego samo trzeci, a aktor ukarany 3 grzywnami pozwanemu, 2 sądowi i 2 dniami więzienia); protestacja A. Szulcińskiego przeciw komplanatorom o pominięcie 5 tynfów danych przez J. Okonia.",
        "transkrypcja": """73v.
Ucciwym Adamem Pefsoniakiem oto ratione Złotych Sześciu winnych y Dekretem iusz dawno przysądzonych na które dał Pozwany Zło: 3 y meretki naprawiał od których trzech Złotych Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Pozwany oddał Aktorowi Zło: trzy po przeczytanym Dekrecie ażeby Pozwany poszedł na więzienie z którego nie ma schodzić póko nie odda Złotych trzech.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Thomae Apostoli Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Łukaszem Pełką Aktorem A Pozwanym Ucciwym Kazimierzem Ćwiekiem oto ratione siekiery lemiesza y snopków pokradzenia w stodole te zaś dwie rzeczy Aktor znalazł siekierę w gnoiu y lemiesz w gnoiówce na które to rzeczy wyżey wyrażone Aktor nie ma żadnego dokumentu ani lica tylko ma porozumienie na Pozwanego y chce go poprzysiąc iako nie kto inny tego uczynił tylko Pozwany A lubo Aktor zabiera się do Juramentu y chce poprzysiąc Pozwanego ale że nie masz żadnego lica na niego zaczyn go Sąd do Juramentu nie przypuszcza, ale Pozwanemu Sąd nakazuie ażeby po świętych Trzech Królach nazaiutrz przysiągł samo trzeci jako nie iest tego winien że nie chował ani siekiery ani lemiesza ani snopków w stodole brata po wykonanej przysiędze ma go Aktor przeprosić y Grzywien ma dać za zadanie Pozwanemu trzy Sądowi grzywien dwie y więzienia dwa dni aby siedział.
Sub Eodem Actu.
Przed tymże Urzędem y Aktami Ninieyszemi wyżey przysięgłemi personaliter stanąwszy Ucciwy Antoni Szulciński Solennie z Wielkim żalem protestował przeciw Sławetnemu Macieiowi Latoszowiczowi Janowi Szubartowskiemu Michałowi Grymuzie y Ucciwemu Bartłomieiowi Rzadkowskiemu którzy będąc na komplanacyi tak z strony protestanta iako y z strony Ucciwego Jana Okonia wiedząc dobrze o pięciu tynfach które dał był przed tym Jan Okoń z komplanatorami którzy godzili Cerulika które to pięć tyn...""",
        "kwoty_podatki": "6 zł (3 zł + 3 zł); 3 grzywny; 2 grzywny; 5 tynfów",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "150",
        "pagina": "74",
        "data_rok": "1747 (3–9 I); wzm. 1746",
        "osoby_i_podmioty": "Antoni Szulciński (protestant); Jan Okoń (wzm.); Berkowa córka Szymonowa (Niewierna); Wojciech Żakowski (Uczciwy); Sapsza Jakubowicz (arendarz mazanowski, podpis hebrajski); Andrzej Sadłowski (Sławetny Pisarz Miejski); Jan Izdebski (Imć Pan, Leśniczy Klucza Józefowskiego); Samson Markowicz (Starozakonny, obywatel kraśnicki, protestant); Mosiek Eliaszowicz (Starozakonny, obwiniony); Jakub Moskowicz (syn Mośka, obwiniony)",
        "kategoria": "Novus Annus 1747 / Taksa kontusza / Kwitacja (podpis hebr.) / Protestacja",
        "opis_sprawy": "Dokończenie protestacji A. Szulcińskiego; otwarcie roku 1747 (Novus Annus 1747): taksa kontusza niebieskiego W. Żakowskiego zastawionego u Berkowej córki Szymonowej na 18 zł (3 I 1747); kwitacja arendarza mazanowskiego Sapszy Jakubowicza (podpis hebrajski) z odebrania skradzionej krowy od Pisarza A. Sadłowskiego w obecności leśniczego J. Izdebskiego (6 I 1747); początek protestacji Samsona Markowicza przeciw Mośkowi Eliaszowiczowi i synowi jego Jakubowi o niedotrzymanie hebrajskiej komplanacyi.",
        "transkrypcja": """74.
fów nie miały wchodzić w te pieniądze które powtórnym kompromissem rozsądzili dać za Okaleczenie protestantowi Oco y powtórnie o te pięć tynfów protestant protestuie się.
Novus Annus 1747.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctorum Trium Regum Proxima Anno Dni 1747.
Taxa Kontusza Niebieskiego któren przyniosła do taxy Niewierna Berkowa córka Szymonowa ten kontusz iest Zastawny Ucciwego Woyciecha Żakowskiego, w Urzędzie Oboynym otaxowany Złotych Osmnaście.
Działo się w Dzień Świętych Trzech Królów w Roku 1747 Niżey na podpisie Wyrażony zeznaię skryptem moim żem Odebrał swoią krowę własną od Sławetnego Andrzeia Sadłowskiego Pisarza Mieyskiego Kraśnickiego którą mi ukradziono w Dzień Czwartkowy przed świętem Jedenastą Tysięcy Dziewic w Roku przeszłym 1746 z którego odebrania przy bytności IM Jana Izdebskiego Leśniczego Klucza Józefowskiego kwituię na co się po Hebraysku podpisuię Sapsza Jakubowicz Arendarz Mazanowski [podpis hebrajski].
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam primam post Epiphaniam Anno Dni 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Osobiscie stanąwszy Starozakonny Samson Markowicz Obywatel Kraśnicki Solennie z Wielkim żalem protestował się przeciw Starozakonnym Moskowi Eliaszowiczowi y Jakubowi Moskowiczowi Synowi iego którzy zapomniawszy boiaźni Bożey y miłości bliźniego opisawszy się w pretensyjach dawnych do siebie z protestantem maiących z arendy Borzechowskiey iako ich Ugoda po Hebraysku stanęła rękami ich podpisana. Na którey komplanacyi opisali się pomieniony Mosiek Eliaszowicz y Jakub Moskowicz że inquantum by...""",
        "kwoty_podatki": "5 tynfów; 18 zł (kontusz niebieski)",
        "link_swa": SWA_LINK
    }
]

all_records = part5_records + part6_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part6.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j32_part6.json: {len(all_records)} rekordów (skany 1-{len(all_records)}).")
