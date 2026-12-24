import json

with open("/home/ubuntu/workspace/Gen/main_data_j27_part1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

assert len(data) == 25, f"Oczekiwano 25 skanów, jest {len(data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

new_records = [
    {
        "nr_skanu": "26",
        "pagina": "fol. 12r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Józef Macak / Macaka], [Izrael / Niewiernym Ickiem Zydem Obywatelem Lubelskim], [Stanisław Berkiewicz / Stanisławem Berkiewiczem?], [Maciej Parzyka / Macieiem Parzyką], [Icek Moszkowicz / Niewiernym Ickiem Moszkowiczem], [Stanisław Pękacz / Stanisławem Pękaczem]",
        "kategoria": "Dekret / Długi",
        "opis_sprawy": "Dokończenie zeznania Józefa Macaka; sprawa Żyda Izraela/Icka z Kozłowskim; sprawa Icka z Lublina przeciw Stanisławowi Berkiewiczowi o 160 zł z komplanacji; sprawa Izraela Żyda przeciw Maciejowi Parzyce o 70 zł i 130 zł długu; początek sprawy Icka Moszkowicza przeciw Stanisławowi Pękaczowi.",
        "kwoty_i_podatki": "160 zł + 26 zł (Berkiewicz); 70 zł + 130 zł (Parzyka)",
        "transkrypcja": (
            "... w śledztwie ... z ... Krzysztofa Roszkiewicza ...\n"
            "... na ... komplanacyi ...\n"
            "... quam plenissima et perfectissima.\n"
            "Inter eundem ... et Kozłowski.\n"
            "W sprawie między Niewiernym Izraelem Żydem Obywatelem Lubelskim\n"
            "... a ... Kozłowskim ...\n"
            "... oddał ... dwadziescia y jeden groszy\n"
            "... za nieposłuszeństwo ...\n"
            "... abym ... odłożyć ...\n"
            "Między Niewiernym Ickiem Zydem Obywatelem Lubelskim\n"
            "A Ucciwym Stanisławem [Berkiewiczem?] o niedanie zło\n"
            "tych 160 ... z komplanacyi 26 ... w tym\n"
            "ma należytość ... w tym ... z długu\n"
            "należącego ... od ... na przysięgę\n"
            "... w jego żonie ... krot\n"
            "skim pomieszkaniu dochodzi ma. Terminus confertur.\n"
            "Sprawa między Niewiernym Izraelem Zydem A Macieiem\n"
            "Parzyką o niedanie zł 70 ad implementum zł 130\n"
            "... do przysięgi ... o nieoddanie\n"
            "... brata ... do zapłacenia długu\n"
            "... z terminem ... na przysięgę ...\n"
            "Między Niewiernym Ickiem Moszkowiczem A Stanisławem Pękaczem\n"
            "... pozwany aby przysiągł ... mam ten\n"
            "... w komorze ... winiarze ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "27",
        "pagina": "fol. 12v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Barankowicz / Sławetnym Panem Janem Barankowiczem Ławnikiem], [Stanisław Lutardy / Stanisławem Lutardym?], [Wojciech Dalmaczyk / Ucciwemu Dalmaczykowi], [Zelik / Zyda Zelika], [Matyasz Abel / Ucciwy Matyasz Abel], [Matyasz Nowak / Matyasz Nowacy], [Paweł Nowak / Paweł Nowacy], [Maryna Baranuszka / Marynie Ucciwiej Baranuszce?], [Wojciech Grzymałowski / PP. Woyciech Grzymałowski], [Teresa Grzymałowska / Teressy małżonkami], [Katarzyna Nowacka / Katarzynie Nowackiey]",
        "kategoria": "Protestacja / Dylacja",
        "opis_sprawy": "Dokończenie sprawy Icka ze Stanisławem Pękaczem; sprawa ławnika Jana Barankowicza przeciw Stanisławowi Lutardemu o znieważenie; protestacja Jana Barankowicza przeciw Wojciechowi Dalmaczykowi o gwałt w domu sądowym; kontumacja Matyasza Abla na instancję Żyda Zelika; protestacja Matyasza i Pawła Nowaków przeciw Marynie; protestacja Wojciecha i Teresy Grzymałowskich przeciw Katarzynie Nowackiej.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... aby przyznał ... y oddał nie\n"
            "... terminum confertur.\n"
            "W sprawie między Sławetnym Panem Janem Barankowi\n"
            "czem Ławnikiem Aktorem A Stanisławem [Lutardym?]\n"
            "... o zniewagi Aktora ... Inquisicionis ...\n"
            "Protestował się Sławetny Pan Jan Barankowicz przeciwko\n"
            "Ucciwemu Dalmaczykowi względem nie postanowienia\n"
            "sądu podwanym ... przyszedł tumult czynił in facie\n"
            "Judicii ... iż żonę y corkę swą do sprawy nie gotow był z kosztem\n"
            "...\n"
            "Na Instancyą Żyda Zelika ... Ucciwy Matyasz\n"
            "Abel ... pozwany nie stawił się ...\n"
            "Ucciwi Matyasz y Paweł Nowacy ... protestowali się\n"
            "przeciwko Marynie Ucciwiej [Baranuszce?] ... w\n"
            "domu ... mieszkania ... od moru\n"
            "niedali ale ... do komor pomieszkania\n"
            "szukali ... protestowali się o niesłuszne ich turbowanie.\n"
            "Sub eodem Actu.\n"
            "Za niesłusznie PP. Woyciech Grzymałowski\n"
            "y Teressy małżonkowie ... solennie protesto\n"
            "wali się przeciwko Katarzynie Nowackiey ratione\n"
            "stuporow ... że będzie przypozwana o niesłu\n"
            "szne ... satysfakcyi ... na szkodę protestantow."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "28",
        "pagina": "fol. 13r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Damraz / Ucciwy Jan Damraz Obywatel Krasnicki], [Stanisław Krawiec / Pracowitym Stanczykiem? z Wilkołaza], [Szmul / Starozakonnego Szmula Zyda Krawca Krasnickiego], [Izrael / Starozakonnym Izraelem Zydem], [Matyasz Olczyk / Matyaszem Olczykiem]",
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_sprawy": "Protestacja z 28 II 1701 r. Jana Damraza przeciw Stanczykowi z Wilkołaza i pomocnikom o gwałt i pobicie w domu żydowskiego krawca Szmula; świadectwo na instancję Żyda Izraela; sprawa Żyda Izraela przeciw Matyaszowi Olczykowi o 3 zł i 23 gr długu oraz wosk.",
        "kwoty_i_podatki": "3 zł 23 gr + wosk do Panny Maryi (Olczyk)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi\n"
            "Feria Secunda post Festum Sancti Mathiae Apostoli\n"
            "proxima die 28 Februarii A.D. 1701.\n"
            "Do Sądu y Akt ninieyszych w osobie swoiey przyszedłszy\n"
            "Ucciwy Jan Damraz Obywatel Krasnicki solennie\n"
            "z wielkim żalem protestował się przeciwko Pracowitym\n"
            "[Stanczykowi?] ... Obywatelom\n"
            "Wilkołaskim y innym pomocnikom niżej opisanym\n"
            "...\n"
            "osobiście pomieniony ... w domu Staroza\n"
            "konnego Szmula Żyda Krawca Krasnickiego za\n"
            "cząwszy hałas z sąsiady ... w tym ...\n"
            "...\n"
            "In cuius protestationis pokazat ... syna ...\n"
            "...\n"
            "Ex Instantia Judaeis Israelis Judaei Recognovit\n"
            "...\n"
            "... z Matyaszem ...\n"
            "...\n"
            "W sprawie y Akcyi między Starozakonnym Izraelem\n"
            "Żydem A Matyaszem Olczykiem o nieoddanie pewney\n"
            "summie zł 3 gr 23 za ... do ... Panny\n"
            "Maryi ... sub poena Officii\n"
            "arbitrii."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "29",
        "pagina": "fol. 13v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Paweł Nowak / Pawłem Nowakiem], [Maciej Nowak / Maciejem Nowakami], [Maryna Nowacka / Maryny Nowackiey], [Stanisław Lubelski / Stanisławem Lubelskim], [Józef Macak / Sławetnym Jozefem Macakiem], [Pinchas Dawidowicz / Starozakonnym Pinchasem Dawidowiczem Obywatelem Arendarzem Krasnickim]",
        "kategoria": "Dekret / Spór obyczajowy",
        "opis_sprawy": "Sprawa Pawła i Macieja Nowaków przeciw Marynie Nowackiej i Stanisławowi Lubelskiemu o rzekome życie bez małżeństwa; egzekucja dekretu w sprawie Józefa Macaka przeciw arendarzowi Pinchasowi Dawidowiczowi (zobowiązanie do spisania regestru długów we trzech dniach pod przysięgą).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "W sprawie y Akcyi między Ucciwemi Pawłem y Macie\n"
            "iem Nowakami ... o nie\n"
            "oddanie ... Maryny Nowackiey ktora z in\n"
            "nym Stanisławem Lubelskim ... w małżeństwie\n"
            "mieszkac nie chce ... obadwa się ... tego\n"
            "mieli ... pozwani ... Ponieważ\n"
            "...\n"
            "Decreti praesentis vigore.\n"
            "W sprawie y Akcyi między Sławetnym Jozefem Macakiem\n"
            "Aktorem z iedney A Starozakonnym Pinchasem Dawi\n"
            "dowiczem Obywatelem Arendarzem Krasnickim pozwa\n"
            "nym do Exekucyi dekretu Sub Actu Feria Sexta post\n"
            "Festum Exaltationis Sanctae Crucis proxima Anno\n"
            "Domini Millesimo Septingentesimo ferowanego\n"
            "...\n"
            "aby niewierny Starozakonny Pinchas Dawidowicz Regestr\n"
            "długow ... we trzech dniach spisał\n"
            "... Jurament ...\n"
            "...\n"
            "terminus confertur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "30",
        "pagina": "fol. 14r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Dalmaczyk / Ucciwym Woyciechem Dalmaczykiem], [Jan Barankowicz / Sławetnym Janem Barankowiczem], [Szmul / Niewiernym Szmulem Zydem Lubelskim], [Szymon Krotki / Szymonem Krotkim], [Jan Tułaszek / Janem Tułaszkiem?], [Stanisław Słota / Stanisławem Słotą? Tkaczem], [Wojciech Grzymałowski / Alberti Grzymałowski], [Teresa Grzymałowska / Theresiae Conjugum], [Katarzyna Nowacka / Catarina Nowacka], [Stanisław Rządkowski / Stanisławem Rządkowskim], [Wojciech Dubaj / Woyciechem Dubaiem]",
        "kategoria": "Dylacja / Kontumacja / Dekret",
        "opis_sprawy": "Sprawa Wojciecha Dalmaczyka z Janem Barankowiczem o inkwizycję; sprawa Żyda lubelskiego Szmula przeciw Szymonowi Krotkiemu o oddanie na więzienie; sprawa Jana Tułaszka ze Stanisławem Słotą tkaczem o warsztat tkacki; kontumacja na 14 grzywien przeciw Katarzynie Nowackiej w sprawie Wojciecha i Teresy Grzymałowskich; początek sprawy Stanisława Rządkowskiego przeciw Wojciechowi Dubajowi.",
        "kwoty_i_podatki": "14 grzywien (kontumacja Katarzyny Nowackiej)",
        "transkrypcja": (
            "Sprawa między Ucciwym Woyciechem Dalmaczykiem Aktorem\n"
            "A Sławetnym Janem Barankowiczem o stawienie\n"
            "corki swey ... względem proporcyi ...\n"
            "... aby strony z gotowościami na in\n"
            "ną Inquisicyą do sprawy stanęły pod winami\n"
            "...\n"
            "W sprawie między Niewiernym Szmulem Żydem Lubelskim\n"
            "y Szymonem Krotkim ... o dług ... ponieważ\n"
            "... zgody uczynioney y satysfakcyi nie czyni Aktorowi\n"
            "aby ... na więzienie aż\n"
            "zaspokoi Aktora. Terminus confertur.\n"
            "W sprawie y Akcyi między Ucciwym Janem [Tułaszkiem?]\n"
            "Aktorem a Stanisławem [Słotą?] Tkaczem aby\n"
            "oddał ... pozwanego Interea\n"
            "aby oddał należytość pozwany a warsztat tkacki aby\n"
            "mu oddał sub poenis arbitrariis.\n"
            "Ex Instantia Nobilis ac Honorati Alberti Grzymałowski et\n"
            "Theresiae Conjugum contra et Honoratam Catarinam No\n"
            "wacka Contumax ... Actoris\n"
            "... Duplus Quatuordecim Marcarum cum satisfactione ...\n"
            "Sub Eodem Actu.\n"
            "Między Ucciwymi Stanisławem Rządkowskim Akto\n"
            "rem A Woyciechem Dubaiem ... o pewne\n"
            "..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "31",
        "pagina": "fol. 14v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Lejbuś Markowicz / Niewierny Zyd Leybus Markowicz obywatel Krasnicki], [Wojciech Skibka / Ucciwy Woyciech Skibka?], [Paweł Kłopot / Paweł Kłopot], [Katarzyna Golińska / Katarzyna żona Stanisława Golińskiego?], [Stanisław Goliński / Stanisława Golińskiego?], [Paweł Nowak / Pawłem Nowakiem], [Matyasz Nowak / Matyasz], [Stanisław Lutardy / Stanisław Lutardy?]",
        "kategoria": "Dekret / Kwitacja",
        "opis_sprawy": "Dokończenie dekretu Stanisława Rządkowskiego z Wojciechem Dubajem; kwitacja Lejbusia Markowicza dla Wojciecha Skibki i Pawła Kłopota z oddania 24 zł i 15 zł długu oraz 3 zł 15 gr na trunek; początek wpisu Katarzyny żony Stanisława Golińskiego przeciw Pawłowi i Matyaszowi Nowakom.",
        "kwoty_i_podatki": "24 zł + 15 zł + 3 zł 15 gr (kwitacja Lejbusia Markowicza)",
        "transkrypcja": (
            "... w tym ... dwoyga ... do matki ... y trzy ma\n"
            "... grzywny ... między sobą więcej nie ... ani nie\n"
            "wspominać.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi y Ławni\n"
            "czemi Krasnickiemi w osobie swoiey stanąwszy Niewierny Żyd Leybuś Markowicz obywatel\n"
            "Krasnicki zdrowy na ciele y umysle będąc Jasnie Jawnie\n"
            "dobrowolnie zeznał ... na ten czas w długu\n"
            "... sobie należącego ... od ... za\n"
            "kto długu ... Ucciwy Woyciech [Skibka?] y Paweł Kłopot\n"
            "... do oddania długu Woyciech\n"
            "Skibka oddał złotych Dwadziescia y cztery Oprócz\n"
            "... prawnych y omieszkania w gospodarstwie\n"
            "Paweł zaś Kłopot zł Piętnascie dał Oprócz\n"
            "... pomienionym ... dał złotych trzy groszy Piętnascie przychodzi\n"
            "...\n"
            "... in forma Quietetionis ac Juris\n"
            "...\n"
            "Katarzyna żona Ucciwego Stanisława [Golińskiego?]\n"
            "...\n"
            "Matyasz ... Stanisław [Lutardy?] ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "32",
        "pagina": "fol. 15r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Katarzyna Nowacka / Panią Katarzyną Nowacką], [Jan Barankowicz / Janem Barankowiczem], [Adam Połokowicz / Adamem Połokowiczem], [Wojciech Dalmaczyk / Woyciechem Dalmaczykiem], [Pinchas Dawidowicz / Pinchas Dawidowicz], [Józef Macak / Jozefowi Macakowi], [Tomasz Kaczmarek / Tomasz Kaczmarek?], [Herszek / Zydem Herszkiem], [Paweł Kłopot / Pawłem Kłopotem], [Andrzej Świgoń / Andrzeiem Swigoniem?]",
        "kategoria": "Dekret / Manifestacja / Dylacja",
        "opis_sprawy": "Sprawa Katarzyny Nowackiej z Janem Barankowiczem i Adamem Połokowiczem o 70 zł długu; dylacja w sprawie Wojciecha Dalmaczyka z Janem Barankowiczem; manifestacja Pinchasa Dawidowicza przeciw Józefowi Macakowi o niewykonanie dekretu; sprawa Tomasza Kaczmarka z Żydem Herszkiem oraz Pawła Kłopota z Andrzejem Świgoniem.",
        "kwoty_i_podatki": "70 zł (sprawa Nowackiej)",
        "transkrypcja": (
            "... między Panią Katarzyną Nowacką A Sławetnemi Janem Baran\n"
            "kowiczem Ławnikiem y Adamem Połokowiczem\n"
            "... o nieoddanie długu zł 70 polskich ...\n"
            "... Jan Barankowicz ... sąd ninieyszy wysłuchawszy\n"
            "... do zgody ... przystąpić. Terminus partibus ...\n"
            "...\n"
            "W sprawie między Ucciwym Woyciechem Dalmaczykiem\n"
            "Aktorem A S. Janem Barankowiczem przy\n"
            "Inquisiciach super ferenda sententia deliberat\n"
            "ad Octavas. Terminus conferuatur peremptorius.\n"
            "Sub Eodem Actu Feria Quarta ante f. S. Casimiri\n"
            "Pinchas Dawidowicz protestował się przeciwko\n"
            "Ucciwemu Jozefowi Macakowi iż On zadosyć dekretowi\n"
            "nie czyni ... na szkodę Aktora przypro\n"
            "wadza ... iakoby go ... od Juramentu ...\n"
            "... prout latius in copia.\n"
            "Ucciwy Tomasz [Kaczmarek?] ... z Zydem Herszkiem ...\n"
            "... sub poena Executionis ...\n"
            "W sprawie między Pawłem Kłopotem A Andrzeiem [Swigoniem?]\n"
            "... Inquisicionis prima Juris termi\n"
            "nus confertur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "33",
        "pagina": "fol. 15v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz Pająk / Thomas Payąk], [Jan Boszkiewicz / Jana Boszkiewicza?], [Paweł Słomkowski / Pawłem Słomkowskim?], [Paweł Kłopot / Pauli Kłopot], [Jan Krypka / Joannes Krypka], [Andrzej Gzymek / Andrzeia Gzymka]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_sprawy": "Sprawa Tomasza Pająka z Janem Boszkiewiczem; dekret Żyda przeciw Pawłowi Słomkowskiemu z r. 1700 (sekwestr 2 ławników); inkwizycja z 7 III 1701 r. na instancję Pawła Kłopota i Jana Krypki przeciw Andrzejowi Gzymkowi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "It. Thomas Payąk ex Instantia Jana [Boszkiewicza?] ...\n"
            "...\n"
            "W sprawie y Akcyi między Niewiernym ... Żydem\n"
            "A Sławetnym Pawłem [Słomkowskim?] do Egzekucyi\n"
            "dekretu ... Feria 2da ante Festum SS. Simonis et Judae\n"
            "proxima A.D. 1700. Ponieważ ... do zado\n"
            "syć uczynienia ... nie oddał po sekwestrze\n"
            "... do którego sąd delegował z grona dwóch\n"
            "Ławników ...\n"
            "Actum Coram Officio Advocatiali et Scabinali Cra\n"
            "snicensi Feria Secunda post Dominicam Laetare Qua\n"
            "dragesimalem proxima Anno Domini Millesimo\n"
            "Septingentesimo Primo.\n"
            "Ex Instantia Pauli Kłopot et Joannes Krypka\n"
            "... iż po ostatnim ... podzielili\n"
            "... w domu ...\n"
            "...\n"
            "tacto pectore Recognovit.\n"
            "Ex Instantia Pauli Kłopot ... z Andrzeia Gzymka\n"
            "Recognovit ...\n"
            "..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "34",
        "pagina": "fol. 16r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Paweł Kłopot / Pawłem Kłopotem], [Andrzej Gzymek / Andrzeia Gzymka], [Tomasz Matyasz / Thomas Matyasz?], [Marcin Rymarczyk / Marcin Rymarczyk], [Stanisław Szafranek / Stanisław Safranek], [Wojciech Grzymałowski / Burmistrza Woyciecha Grzymałowskiego], [Adam Połokowicz / Adama Połokowicza?], [Maryanka / Maryanki], [Paweł Słomkowski / Pana Pawła Słomkowskiego]",
        "kategoria": "Dekret / Taksa / Relacja",
        "opis_sprawy": "Dokończenie dekretu Pawła Kłopota przeciw Andrzejowi Gzymkowi; submisja Tomasza Matyasza dla Żyda na 15 zł; zeznanie Marcina Rymarczyka i Stanisława Szafranka z 7 III 1701 r. o taksie towaru na 30 zł w domu Maryanki w sekwestrze Pawła Słomkowskiego z polecenia burmistrza W. Grzymałowskiego.",
        "kwoty_i_podatki": "15 zł (submisja Tomasza Matyasza); 30 zł (taksa w domu Maryanki)",
        "transkrypcja": (
            "W sprawie zaszłey między Ucciwemi Pawłem Kłopotem y Andrze\n"
            "iem ... decisio stanęła Aby Ucci\n"
            "wy Andrzey Gzymek ... pozwany z Aktorem\n"
            "... in forma Officii ... Interea ... in\n"
            "terminum partibus conseruatum peremptorium Decreti praesentis vigore.\n"
            "Submittuie się Ucciwy Thomas [Matyasz?] o grzywny ... submittował\n"
            "się Żydowi ... zł 15 ...\n"
            "Actum Coram Officio Advocatiali et Scabinali\n"
            "Crasnicensi Feria Secunda post Dominicam\n"
            "Laetare Quadragesimalem proxima Anno Domini\n"
            "Millesimo Septingentesimo Primo.\n"
            "Do Sądu y Akt ninieyszych w osobie swoiey przyszedłszy\n"
            "Ucciwi Marcin Rymarczyk y Stanisław Safranek\n"
            "...\n"
            "od Burmistrza Woyciecha Grzymałowskiego\n"
            "y Adama [Połokowicza?] ...\n"
            "zeznali iż w domu ... Maryanki ... na\n"
            "Pana Pawła Słomkowskiego ... o czynsz we\n"
            "złotych trzydziesci ... z taksy ...\n"
            "praesentis relatio."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "35",
        "pagina": "fol. 16v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Majowski / Joanne Maiowski Advocato], [Adam Połokowicz / Adamo Połokowicz Proconsule], [Jan Barankowicz / Joanne Barankowicz], [Bartłomiej Kłak / Bartłomiey Kłak Młynarz Grzebienny], [Dorota Kłakowa / Dorota małżonkowie], [Tomasz Kłak / Tomasza], [Andrzej Kłak / Andrzeia Kłakow synow swoich], [Wojciech Warda / Woyciecha Wardy], [Anna Zamoyska / JeyMci Pani Anny z Gnińskich Zamoyskiey Podskarbiney Wielkiey Koronney]",
        "kategoria": "Fundacja klasztorna / Sprzedaż gruntu",
        "opis_sprawy": "Wpis z 8 III 1701 r. przed urzędem złożonym (wójt Jan Majowski, prokonsul Adam Połokowicz, Jan Barankowicz): młynarz grzebienny Bartłomiej Kłak z żoną Dorotą oraz synami Tomaszem i Andrzejem sprzedają połowę półłanka roli zwanej Jachowski z budynkiem (obok roli Wojciecha Wardy) podskarbinie Annie z Gnińskich Zamoyskiej na nową fundację konwentu przy kościele kraśnickim.",
        "kwoty_i_podatki": "cena zapisana na fol. 17r (240 zł)",
        "transkrypcja": (
            "Actum Coram Officio Composito Crasnicensi prae\n"
            "sentibus Spectabilibus et Honoratis Joanne Ma\n"
            "iowski Advocato, Adamo Połokowicz Proconsule, Jo\n"
            "anne Barankowicz, Scabinis et aliis Eiusdem Offi\n"
            "cii Assidentibus, Feria Tertia post Domini\n"
            "cam Laetare Quadragesimalem proxima Anno Domini Mille\n"
            "simo Septingentesimo Primo.\n"
            "Przed Sądem y Aktami ninieyszemi Oboynemi Krasnickie\n"
            "mi w osobach swoich stanąwszy Ucciwy Bartłomiey Kłak\n"
            "Młynarz Grzebienny Przedmieszczanin Krasnicki y Doro\n"
            "ta małżonkowie w przytomności Ucciwych Tomasza\n"
            "y Andrzeia Kłakow synow swoich zdrowi na Ciele\n"
            "y na Umysłach będący Jasnie Jawnie do\n"
            "browolnie zeznali praesentibusque zeznaią Iż Oni dobra\n"
            "swoie własne dziedziczne, połowę pułłanka roli z dawna\n"
            "nazwaney Jachowski z Budynkiem przy tym leżącym na\n"
            "pułłanku z jego wszystkiemi należytościami między miedzą\n"
            "z iedney kwaterą roli Woyciecha Wardy a z drugiey Strony\n"
            "...\n"
            "na Przedmiesciu Miasta tegoż Krasnika\n"
            "...\n"
            "aż do granicy Popkowskiey ciągnące się wolne nie\n"
            "zawiedzione ani żadnym długiem nie obciązone...\n"
            "Jasnie Wielmozney JeyMci Pani Anny z Gniń\n"
            "skich Zamoyskiey Podskarbiney Wielkiey\n"
            "Koronney ... na nową fundacyą przy Miescie Krasniku Kon\n"
            "wentu ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "36",
        "pagina": "fol. 17r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Bartłomiej Kłak / Bartłomiey], [Tomasz Łosiek / Tomasz Łosiek?], [Maryna Łopasiowa / Maryna de gente Łopasiowa? małżonkowie], [Jan Prowokal / Jana Króla?], [Piotr Kowalski / Piotra Kowalskiego], [Anna Zamoyska / Jasnie Wielmozney JeyMci Pani Anny z Gnińskich]",
        "kategoria": "Fundacja klasztorna / Sprzedaż gruntu",
        "opis_sprawy": "Dokończenie sprzedaży roli Jachowski przez Bartłomieja Kłaka za 240 zł polskich; sprzedaż roli i ogrodu za rzeką na Zarzyce (po Kłaku, między rolą Jana Króla a Piotra Kowalskiego aż do granicy wilkołaskiej) przez Tomasza Łosieka i Marynę de gente Łopasiową podskarbinie Annie z Gnińskich Zamoyskiej na nową fundację konwentu.",
        "kwoty_i_podatki": "240 zł polskich (cena roli Kłaka)",
        "transkrypcja": (
            "... za summę złotych polskich\n"
            "Dwieście Czterdziesci ... przedali dali daro\n"
            "wali ... Bartłomiey ... ku sobie prawa wolności\n"
            "... temuż Konwentowi\n"
            "... quam plenissima et perfectissima.\n"
            "Sub eodem Actu.\n"
            "Przed Sądem y Aktami ninieyszemi Oboynemi Krasnickiemi\n"
            "w osobach swoich stanąwszy Ucciwy Tomasz [Łosiek?] Przedmieszczanin\n"
            "Krasnicki y Maryna de gente [Łopasiowa?] małżonkowie zdro\n"
            "wi na Umysłach y Cielech swoich będąc Jasnie Jawnie do\n"
            "browolnie zeznali ... Iż Oni dobra swoie własne wiesć za\n"
            "rzeką swoią własną ... od niegdyś\n"
            "Ucciwego Kłaka nazwaną ... nabytą\n"
            "... z budynkiem ... ktory w tejże\n"
            "... między rolami z iedney Ucciwego\n"
            "Jana Króla ... z drugiey strony kwaterą roli\n"
            "Piotra Kowalskiego leżącą od drogi ... Zarzyce\n"
            "nazwanego aż do granicy Wilkołaskiey ciągnące się...\n"
            "Jasnie Wielmozney JeyMci Pani Anny z Gnińskich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "37",
        "pagina": "fol. 17v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Anna Zamoyska / Zamoyskiey Podskarbiney Wielkiey Koronney], [Ludwika Salomea Zamoyska / Przewielebney w Bogu JeyMci Panny Ludowiki Salomei Zamoyskiey Ksieni]",
        "kategoria": "Fundacja klasztorna / Sprzedaż gruntu",
        "opis_sprawy": "Dokończenie aktu fundacyjnego: przekazanie gruntu na rzecz Przewielebnej w Bogu Panny Ludwiki Salomei Zamoyskiej, ksieni przyszłego Konwentu Zakonu Panien Zakonnych Reguły Obserwantek św. Klary przy Mieście Kraśniku, za sumę 220 zł polskich w monecie lubelskiej.",
        "kwoty_i_podatki": "220 zł polskich (w monecie lubelskiej)",
        "transkrypcja": (
            "Zamoyskiey Podskarbiney Wielkiey Koronney, Boli\n"
            "mowskiey, Gnienskiey, Płockiey, Żydaczewskiey Starościney\n"
            "Pani y Dobrodzieyki Państwa Zamoyskiego na osobę tey\n"
            "Przewielebney w Bogu JeyMci Panny Ludowiki Salomei\n"
            "Zamoyskiey Ksieni y całego Konwentu przyszłe\n"
            "go Zakonu Panien Zakonnych Reguły Obserwantek\n"
            "Św. Klary na Nową Fundacyą tu przy Mieście Kraśniku\n"
            "w Woiewództwie y Powiecie Lubelskim za summę złotych\n"
            "polskich dwieście dwadziescia monety w Koronie idą\n"
            "cey w każdy złoty po groszy trzydziesci rachuiąc wolne nie\n"
            "zawiedzione ani żadnym długiem nie obciązone...\n"
            "przedali dali darowali...\n"
            "na osobę wyżey pomienioney Przewielebney w Bogu JeyMci Pan\n"
            "ny Ludowiki Salomei Zamoyskiey y całego Konwentu\n"
            "przyszłego Reguły prawdziwych Obserwantek nowej fun\n"
            "dacyi przy Mieście pomienionym Kraśniku wlewaią...\n"
            "in forma Juris Venditores ac pro Evictione ...\n"
            "quam plenissima et perfectissima."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "38",
        "pagina": "fol. 18r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Szmul / Niewiernym Szmulem Zydem Lubelskim], [Stanisław Lasek / Stanisławem Laskiem?], [Piotr Korpak / Piotrem Korpakiem?], [Wojciech Parzyka / Woyciechem Parzyką], [Tomasz Kępka / Tomaszem Kępką], [Jakub Kłopot / Jakubem Kłopotem], [Jan Grymuza / Janem Grymuzą]",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Sesja z 11 III 1701 r.: sprawa Szmula Żyda lubelskiego ze Stanisławem Laskiem; sprawa o czynsz przeciw Piotrowi Korpakowi i Wojciechowi Parzyce; sprawa przeciw Tomaszowi Kępce o dylację; sprawa Jakuba Kłopota przeciw Janowi Grymuzie o składki i dług.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasni\n"
            "censi Feria Sexta post Dominicam Laetare Quadrag.\n"
            "proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie między Niewiernym Szmulem Żydem Lubelskim\n"
            "Aktorem A Stanisławem [Laskiem?] ... o dług ...\n"
            "... aby ... satysfakcyą uczynił\n"
            "... sub poena Officii arbitraria.\n"
            "W sprawie y Akcyi między Starozakonnym ... Obywa\n"
            "telem Krasnickim z iedney A Ucciwym Piotrem [Korpakiem?]\n"
            "y Woyciechem Parzyką ... o nieoddanie ... długu\n"
            "...\n"
            "Decreti praesentis vigore.\n"
            "W sprawie y Akcyi między Ucciwym ... a Ucciwym\n"
            "Tomaszem Kępką o nieoddanie ... terminum confertur.\n"
            "W sprawie między Ucciwym Jakubem Kłopotem Aktorem\n"
            "A Janem Grymuzą pozwanym o nieoddanie aby\n"
            "oddał nie schodząc z miejsca Aktorowi ... składki publicz\n"
            "ney..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "39",
        "pagina": "fol. 18v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Barankowicz / Joanne Barankowicz Viceadvocato], [Wojciech Grzymałowski / Alberto Grzymałowski], [Stanisław Szczutkowicz / Stanislao Szczutkowicz], [Wojciech Boszkiewicz / Alberto Boszkiewicz], [Wojciech Dalmaczyk / Woyciechem Dalmaczykiem], [Tomasz Wodzik / Thomas Wodzik?], [Jakub Kłopot / Jacobi Kłopot], [Jan Grymuza / Joannes Grymuza], [Jan Żminda / Joannes Zminda], [Matyasz Bielak / Mathiam Bielak?], [Adam Połokowicz / Adamo Połokowicz], [Szypko Dawidowicz / Szypko Dawidowicz incola Crasnic.], [Kazimierz Koszykowicz / Kazimirz Koszykowicz?], [Katarzyna Nowacka / Catharinam Nowacka]",
        "kategoria": "Dylacja / Protestacja",
        "opis_sprawy": "Sesja z 14 III 1701 r. (podwójci Jan Barankowicz, Wojciech Grzymałowski, Stanisław Szczutkowicz, Wojciech Boszkiewicz): odłożenia w sprawach Wojciecha Dalmaczyka z Janem Barankowiczem, Tomasza Wodzika, Jakuba Kłopota z Janem Grymuzą, Jana Żmindy przeciw Matyaszowi Bielakowi, Wojciecha Grzymałowskiego z Adamem Połokowiczem, Szypka Dawidowicza z Kazimierzem Koszykowiczem o 28 zł oraz kontumacja Katarzyny Nowackiej.",
        "kwoty_i_podatki": "28 zł (Szypko Dawidowicz vs Koszykowicz)",
        "transkrypcja": (
            "Actum Coram Officio Composito Crasnicensi Feria\n"
            "Secunda post Dominicam Laetare Quadragesimalem proxima\n"
            "Anno Domini Millesimo Septingentesimo Primo.\n"
            "Praesentibus Joanne Barankowicz Viceadvocato, Al\n"
            "berto Grzymałowski, Stanislao Szczutkowicz, Alberto\n"
            "Boszkiewicz eidem Officio assidentibus.\n"
            "Sprawa między Ucciwym Woyciechem Dalmaczykiem\n"
            "Aktorem A Sławetnym Panem Janem Barankowiczem\n"
            "ob absentiam ... ad feriam sextam proximam confertur.\n"
            "It. Thomas [Wodzik?] contra et ... contumax.\n"
            "Ex Instantia Jacobi Kłopot et Joannes Grymuza longior\n"
            "contumax.\n"
            "Ex Instantia H. Jardzyk et ... contumax.\n"
            "It. Joannes Zminda contra et Honoratum Mathiam [Bielak?]\n"
            "ratione temerarii ausus manifestatur et protesta\n"
            "tur na invasionem domus.\n"
            "Sprawa między Sławetnym Panem Woyciechem Grzymałowskim\n"
            "Aktorem A Adamem Połokowiczem y Janem Barankowi\n"
            "czem ... ad feriam sextam proximam.\n"
            "Ex Instantia Judaei Szypko Dawidowicz incola Crasnic.\n"
            "et [Kazimirz Koszykowicz?] ratione florenorum Viginti Octo ...\n"
            "decernit Executio in bona citati.\n"
            "Ex Instantia Famati Joannis Barankowicz Actoris contra Catha\n"
            "rinam Nowacka contumax 3tio."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "40",
        "pagina": "fol. 19r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Cyryl / Niewierny Cyryl Żyd Obywatel Krasnicki], [Sobek Młynarz Budzyński / Sobkowi Młynarzowi Budzyńskiemu]",
        "kategoria": "Protestacja / Obdukcja",
        "opis_sprawy": "Protestacja i obdukcja ran z 10 III 1701 r. Żyda kraśnickiego Cyrla przeciw Sobkowi młynarzowi budzyńskiemu o pobicie na grobli/młynie o miarkę zboża (stłuczone biodro, głowa i boki, strata na 10 zł).",
        "kwoty_i_podatki": "10 zł (oszacowana strata)",
        "transkrypcja": (
            "Actum Feria Quinta post Dominicam Laetare Quadrag. 1701\n"
            "Do Sądu y Akt ninieyszych w osobie swoiey przyszedłszy\n"
            "Niewierny Cyryl Żyd Obywatel Krasnicki Solennie z wielkim żalem pro\n"
            "testował się przeciwko Pracowitemu Sobkowi Młynarzowi\n"
            "Budzyńskiemu oto że On bez Bojaźni Bożey y miłości\n"
            "bliźniego zapomniawszy ... na szkodę swą\n"
            "...\n"
            "w młynie ... o miarkę zboża ...\n"
            "... na tę miarkę zboża ...\n"
            "... stary dobry ...\n"
            "In cuius protestationis verificationem pokazał lewą\n"
            "nogę w biodrze stłuczoną y na głowie ... na boku ...\n"
            "... po wszystkiem szkod na złotych dziesięć oprócz\n"
            "omieszkania y przykrości ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "41",
        "pagina": "fol. 19v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Matyasz Zaleski / Pomiernym Panem Matyaszem Zaleskim?], [Piotr Żminda / Piotrem Zmindą], [Jan Stawiński / Ucciwym Janem Stawińskim], [Elżbieta Władyszkowa / Ucciwą Elzbietą Władyszkową?], [Jakub / Niewiernym Jakubem Zydem], [Wojciech Dubaj / Woyciechem Dubaiem], [Wojciech Dalmaczyk / Woyciechem Dalmaczykiem], [Jan Barankowicz / Panem Janem Barankowiczem], [Tomasz Kępa / H. Thomae Kępa], [Jan Sabat / Joannes Sabat], [Czayka / u Czayki]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_sprawy": "Sprawa Matyasza Zaleskiego przeciw Piotrowi Żmindzie o 4 zł; sprawa Jana Stawińskiego przeciw wdowie Elżbiecie Władyszkowej o 12 zł długu na chatce pod intromisją; sprawa Jakuba Żyda z Wojciechem Dubajem; zawieszenie sprawy Dalmaczyka z Barankowiczem; zeznanie na instancję Tomasza Kępy i Jana Sabata o bójce Macieja i Tomasza w domu Czayki.",
        "kwoty_i_podatki": "4 zł (Zaleski vs Żminda); 12 zł (Stawiński vs Władyszkowa)",
        "transkrypcja": (
            "W sprawie y Akcyi między Pomiernym Panem Matyaszem [Zaleskim?]\n"
            "... Aktorem a Ucciwym Piotrem Zmindą pozwanym...\n"
            "... że Zyd Szymon ... oddał złotych 4 ...\n"
            "... Decreti praesentis vigore.\n"
            "W sprawie y Akcyi między Ucciwym Janem Stawińskim\n"
            "Aktorem z iedney a Ucciwą Elzbietą [Władyszkową?]\n"
            "wdową ... o chatkę na Podwalu ...\n"
            "... złotych dwanaście ... pod intromissyą ...\n"
            "... Decreti praesentis vigore.\n"
            "W sprawie między Niewiernym Jakubem Żydem ...\n"
            "a Woyciechem Dubaiem o dług z regestru ...\n"
            "... we trzech dniach Decreti praesentis vigore.\n"
            "Sprawa między Ucciwym Woyciechem Dalmaczykiem\n"
            "a Sławetnym Panem Janem Barankowiczem sus\n"
            "penditur ob absentiam Consulis.\n"
            "Ex Instantia H. Thomae Kępa et Joannes Sabat\n"
            "Recognovit w Niedzielę niedawno przeszłą byłem\n"
            "u Czayka w domu widziałem ... między\n"
            "Tomaszem y Macieiem ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "42",
        "pagina": "fol. 20r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Stawiński / Joannes Stawiński], [Jan Barankowicz / Famati Joannis Barankowicz], [Katarzyna Nowacka / Catharina Nowacka], [Paweł Abel / Paweł Abel], [Anna Ablowa / Anna małżonkowie], [Kazimierz Połokowicz / Ucciwemu Kazimirzowi Połokowiczowi], [Katarzyna Łypikowa / Katarzynie Łypikowey?]",
        "kategoria": "Inkwizycja / Sprzedaż nieruchomości",
        "opis_sprawy": "Dokończenie inkwizycji ze świadkiem Janem Stawińskim; kontumacja Katarzyny Nowackiej na instancję Jana Barankowicza; sprzedaż gruntu z chałupą przez Pawła Abla i Annę małżonków przedmieszczaninowi Kazimierzowi Połokowiczowi i Katarzynie Łypikowej za 110 zł polskich.",
        "kwoty_i_podatki": "110 zł polskich (cena chałupy z gruntem)",
        "transkrypcja": (
            "... 2dus Testis H. Joannes Stawiński Recognovit ...\n"
            "że widział iak się wywrócił pijany ...\n"
            "Ex Instantia Famati Joannis Barankowicz contumax\n"
            "Catharina Nowacka.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi\n"
            "y Ławniczemi Krasnickiemi w osobach swoich stanąwszy\n"
            "Ucciwy Paweł Abel Mieszczanin Krasnicki y Anna\n"
            "małżonkowie zdrowi na Umysłach y Cielech będąc\n"
            "Jasnie Jawnie dobrowolnie zeznali praesentibusque zeznaią\n"
            "Iż Oni dobra swoie własne dziedziczne ... wolne\n"
            "nie zawiedzione ani obciązone ... na Osobach swoich\n"
            "y sukcessorow ... Ucciwemu Kazimirzowi Połokowiczowi\n"
            "Przedmieszczaninowi y Katarzynie [Łypikowey?] z domu\n"
            "... Za summę sto y dziesięc złotych polskich monety\n"
            "w Koronie idącey ... w każdy złoty po groszy 30 rachuiąc\n"
            "dobra swoie własne to iest grunt z chałupą y ze wszystkiemi\n"
            "należytościami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "43",
        "pagina": "fol. 20v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisławowa Parzyczyna / Pani Stanisławowey Parzyczyny], [Stanisław Połokowicz / Pana Stanisława Połokowicza], [Szymon Połokowicz / Szymona Połokowiczów], [Jan Barankowicz / Fam. Jan Barankowicz Podwójci], [Wojciech Grzymałowski / Woyciech Grzymałowski Burmistrz], [Stefan Czutkowicz / Stefan Czutkowicz Ławnik]",
        "kategoria": "Sprzedaż nieruchomości / Relacja",
        "opis_sprawy": "Dokończenie sprzedaży gruntu Pawła Abla na Podlesiu (między miedzami Stanisławowej Parzyczyny oraz Stanisława i Szymona Połokowiczów); poniżej wpis relacji podwójciego Jana Barankowicza, burmistrza Wojciecha Grzymałowskiego i ławnika Stefana Czutkowicza o długu.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... przedali dali darowali między miedzami z iedney\n"
            "Pani Stanisławowey Parzyczyny a z drugiey Strony\n"
            "Pana Stanisława y Szymona Połokowiczów\n"
            "na Przedmieściu Podlesiu ...\n"
            "in forma Juris Venditores ... quam plenissima\n"
            "et perfectissima.\n"
            "Sub eodem Actu.\n"
            "Do Sądu y Akt ninieyszych Woytowskich y Ławniczych\n"
            "Krasnickich w osobach swoich stanąwszy ...\n"
            "Fam. Jan Barankowicz Podwójci Krasnicki\n"
            "Woyciech Grzymałowski Burmistrz Stefan Czutko\n"
            "wicz Ławnik ... relacyą uczynili ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "44",
        "pagina": "fol. 21r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Matyasz Wadzian / H. Mathiae Wadzian], [Maciej Nowak / Mathias Nowak], [Marcin Kępka / Martinus Kępka], [Ewa Sosnkowiczowa / Ewa Sosnkowiczowa?], [Matyasz Olszyński / Sławetnym Matyaszem Olszyńskim?], [Tomasz Kopiec / Tomaszem Kopciem]",
        "kategoria": "Relacja / Inkwizycja / Spór sądowy",
        "opis_sprawy": "Dokończenie relacji z fol. 20v (zapis 100 zł długu); zeznania Matyasza Wadziana, Marcina Kępki i Ewy Sosnkowiczowej z 14 III 1701 r. w sprawie Macieja Nowaka; początek dekretu z 14 III 1701 r. między Matyaszem Olszyńskim a Tomaszem Kopciem.",
        "kwoty_i_podatki": "100 zł (zapis)",
        "transkrypcja": (
            "... w summe złotych polskich sto ...\n"
            "... de gente ... małżonków ...\n"
            "Ex Instantia H. Mathiae Wadzian Recognovit it. Mathias\n"
            "Nowak ...\n"
            "2dus Testis Martinus Kępka ...\n"
            "3tia Ewa [Sosnkowiczowa?] ...\n"
            "Actum Coram Officio Composito Crasnicensi Feria\n"
            "Secunda post Dominicam Passionis Quadrag.\n"
            "proxima Anno Domini Millesimo Septingen\n"
            "tesimo Primo.\n"
            "W sprawie y Akcyi między Sławetnym Matyaszem [Olszyńskim?]\n"
            "Aktorem a Tomaszem Kopciem pozwanym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "45",
        "pagina": "fol. 21v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Matyasz Olszyński / Olszyńskim], [Tomasz Kopiec / Kopciem], [Wojciech Dalmaczyk / Ucciwym Woyciechem Dalmaczykiem], [Beata Dalmaczykowa / Beatą małżonką Jego], [Jan Barankowicz / Sławetnym Panem Janem Barankowiczem], [Agnieszka Barankowiczówna / Agnieszka], [Icek / w domu Icka]",
        "kategoria": "Dekret / Proces o zniesławienie",
        "opis_sprawy": "Dokończenie dekretu Matyasza Olszyńskiego z Tomaszem Kopciem; proces Wojciecha Dalmaczyka i żony Beaty przeciw ławnikowi Janowi Barankowiczowi, jego żonie i córce Agnieszce o znieważenie Beaty w domu Icka.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... między ... deprekacyą ... Decreti praesentis vigore.\n"
            "W sprawie y Akcyi między Ucciwym Woyciechem Dalma\n"
            "czykiem y Beatą małżonką Jego Aktorami z iedney\n"
            "A Sławetnym Panem Janem Barankowiczem Ławnikiem\n"
            "y Jego Małżonką y z Panną Córką ich Agnieszką\n"
            "Barankowiczówną pozwanemi Oto że ... w domu Icka\n"
            "...\n"
            "Pozwany zaś tak się deklarował ... Córka\n"
            "że do rozsądku sprawy ... submittuie\n"
            "się y Panie odpowiedzieć ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "46",
        "pagina": "fol. 22r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Dalmaczyk / Woyciecha Dalmaczyka], [Agnieszka Barankowiczówna / Agnieszki Barankowiczowey], [Zofia Zdebiowska / Zofia Zdebiowska], [Adam Zdebiowicz / Adama Zdebiowicza], [Matyasz Kiciński / Matyasza Kicińskiego?], [Matyasz Szostayka / H. Mathiae Szostayka?], [Jan Gzymek / Joannes Gzymek], [Adam Połokowicz / Sławetny Pan Adam Połokowicz Rezydent], [Wojciech Grzymałowski / Sławetnemu Panu Woyciechowi Grzymałowskiemu]",
        "kategoria": "Dekret / Kontumacja / Protestacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Dalmaczyka i Barankowiczówny (wyznaczona rota przysięgi przed Krucyfiksem we wtorek, wzmianka o Zofii i Adamie Zdebiowiczach oraz Matyaszu Kicińskim); kontumacja Jana Gzymka na instancję Matyasza Szostayki; protestacja rezydenta Adama Połokowicza przeciw burmistrzowi Wojciechowi Grzymałowskiemu o zniewagę na urzędzie.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... przed Sąd ... rota Juramentu ...\n"
            "My N.N. przysięgamy Panu Bogu Wszechmogące\n"
            "mu w Trójcy Świętej Jedynemu że Panna Agnieszka\n"
            "Barankowiczowna nie winna jest z strony Beaty\n"
            "Dalmaczykowey ... w przyszły wtorek\n"
            "... Odwiedzenie Zofii Zdebiowskiej y Adama Zdebiowicza\n"
            "y Matyasza [Kicińskiego?] ...\n"
            "Ex Instantia H. Mathiae [Szostayka?] contra Joannes Gzymek\n"
            "Contumax ...\n"
            "Sub Eodem Actu.\n"
            "Sławetny Pan Adam Połokowicz Rezydent solennie protestował\n"
            "się przeciwko Sławetnemu Panu Woyciechowi Grzyma\n"
            "łowskiemu względem zniewagi swey tudziesz miasta"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "47",
        "pagina": "fol. 22v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Adam Połokowicz / Adam Połokowicz], [Wojciech Grzymałowski / Pana Grzymałowskiego], [Kazimierz Jasieński / Kazimirz Jasienski Młynarz Krasnicki], [Anna Olkowska / Anna Olkowska małżonkowie], [Wojciech Dalmaczyk / Woyciecha Dalmaczyka], [Adam Zdebiowicz / Adama Zdebiowicza], [Stanisław Luterek / Ucciwym Stanisławowi Luterkowi Przedmieszczaninowi Krasnickiemu], [Anna Luterek / Annie małżonkom]",
        "kategoria": "Protestacja / Sprzedaż nieruchomości",
        "opis_sprawy": "Dokończenie protestacji Adama Połokowicza przeciw Wojciechowi Grzymałowskiemu; akt z 15 III 1701 r.: młynarz kraśnicki Kazimierz Jasieński i żona Anna Olkowska sprzedają drewniany dom z placem w Kraśniku (między placem Wojciecha Dalmaczyka a Adama Zdebiowicza) przedmieszczaninowi Stanisławowi Luterkowi i Annie za 130 zł polskich.",
        "kwoty_i_podatki": "130 zł polskich (cena domu drewnianego z placem)",
        "transkrypcja": (
            "... przeciwko Panu Grzymałowskiemu ... do przyszłego ...\n"
            "Actum Coram Officio Composito Crasnicensi\n"
            "Feria Tertia post Dominicam Passionis\n"
            "proxima Anno Domini Millesimo Septingen\n"
            "tesimo Primo.\n"
            "Przed Urzędem y Aktami ninieyszemi Oboynemi Krasnickie\n"
            "mi w osobach swoich stanąwszy Ucciwy Kazimirz Jasien\n"
            "ski Młynarz Obywatel Krasnicki y Anna Olkowska\n"
            "małżonkowie zdrowi na Umysłach y Cielech swo\n"
            "ich będąc ... dobrowolnie zeznali praesentibusque zeznaią\n"
            "Iż Oni dobra swoie własne to iest Dom\n"
            "drewniany z placem na którym ten budynek iest zbudo\n"
            "wany swoie własne między miedzami z iedney\n"
            "Woyciecha Dalmaczyka z drugiey Adama Zdebiowicza\n"
            "... Ucciwym Stanisławowi Luterkowi Przedmieszczaninowi Krasnickiemu\n"
            "y Annie małżonkom do spólney ręki y Ich sukce\n"
            "ssorom własnym przedali dali darowali ... za summę złotych\n"
            "polskich sto trzydziesci monety w Koronie idącey\n"
            "w każdy złoty po groszy trzydziesci rachuiąc..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "48",
        "pagina": "fol. 23r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Kazimierz Jasieński / Kazimirz Jasienski], [Stanisław Luterek / Stanisławowi Luterkowi], [Grzegorz Piotrkowski / Ucciwy Grzegorz Piotrkowski?], [Ewa Bogdańska / Ewą Bogdańską?], [Wojciech Kępka / Woyciecha Kępki], [Boguta / Boguty], [Ludwika Salomea Zamoyska / Panny Ludowiki Salomei Zamoyskiey Ksieni]",
        "kategoria": "Sprzedaż nieruchomości / Fundacja klasztorna",
        "opis_sprawy": "Dokończenie sprzedaży domu Luterkom; sprzedaż ćwierci roli (między miedzami Wojciecha Kępki a Boguty) przez Grzegorza Piotrkowskiego i Ewę Bogdańską Przewielebnej Pannie Ludwice Salomei Zamoyskiej ksieni nowej fundacji Obserwantek św. Klary w Kraśniku za 160 zł polskich.",
        "kwoty_i_podatki": "160 zł polskich (cena ćwierci roli)",
        "transkrypcja": (
            "... intromissyi ... quam plenissima et perfectissima.\n"
            "Sub eodem Actu.\n"
            "Przed Sądem y Aktami ninieyszemi Oboynemi Krasnickie\n"
            "mi w osobach swoich stanąwszy Ucciwy Grzegorz [Piotrkowski?]\n"
            "... y z małżonką swoią Ewą [Bogdańską?]\n"
            "... zeznali Iż Oni ćwierc roli sobie równym działem\n"
            "należącą między miedzami z iedney Ucciwego Woyciecha\n"
            "Kępki Przedmieszczanina z drugiey strony Ucciwego Boguty\n"
            "... na rzecz Przewielebney w Bogu JeyMci Panny Ludowiki Salomei Zamoyskiey nowej\n"
            "fundacyi prawdziwych Obserwantek przy Mieście\n"
            "Krasniku y całemu Konwentowi za summę zło\n"
            "tych polskich sto szescdziesiąt monety w Koronie idącey\n"
            "... przedali dali darowali ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "49",
        "pagina": "fol. 23v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Barankowicz / Jan Barankowicz Podwójci], [Wojciech Boszkiewicz / Woyciech Boszkiewicz Ławnik], [Adam Michał Pawełczyk / Adam Michał Pawełczyk? Pisarz], [Stanisław Luterek / Stanisława Luterka], [Anna Luterek / Anny małżonków], [Kazimierz Jasieński / Kazimirza Jasienskiego], [Ludwika Salomea Zamoyska / JeyMci Panny Ludowiki Salomei Zamoyskiey], [Anna Zamoyska / JeyMci Pani Podskarbiney W.K.]",
        "kategoria": "Intromisja / Fundacja klasztorna",
        "opis_sprawy": "Sesja z 16 III 1701 r. (podwójci Jan Barankowicz, ławnik Wojciech Boszkiewicz, pisarz Adam Michał Pawełczyk): urzędowa intromisja Stanisława Luterka z żoną Anną w dom kupiony od Kazimierza Jasieńskiego oraz początek intromisji ksieni Ludwiki Salomei Zamoyskiej (z woli podskarbinej Anny Zamoyskiej) w ćwierć roli dla nowej fundacji Obserwantek.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... in forma Juris ... quam plenissima et perfectissima.\n"
            "Actum Coram Officio Composito Crasnicensi Feria\n"
            "Quarta post Dominicam Passionis Quadrag. pro\n"
            "xima Anno Domini Millesimo Septingentesimo\n"
            "Primo.\n"
            "Do Urzędu y Akt ninieyszych ... stanąwszy ...\n"
            "Jan Barankowicz Podwoyci y Woyciech Boszkiewicz\n"
            "Ławnik Adam Michał [Pawełczyk?] Pisarz Przysięgły\n"
            "... na Afektacyą Ucciwego Stanisława Luterka Mieszczanina\n"
            "y Anny małżonków w dom z placem kupiony w Mie\n"
            "ście Kraśniku będący od Kazimirza Jasienskiego\n"
            "ze wszystkiem oddali ... intromissyą y spokojną po\n"
            "sessyą dali Authore Deo Optimo Maximo Nemi\n"
            "ne Impugnante.\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt ninieyszych ... przyszedszy ...\n"
            "Jan Barankowicz Podwoyci Woyciech Boszkiewicz Ławnik\n"
            "Adam Michał [Pawełczyk?] Pisarz...\n"
            "na Afektacyą Przewielebney w Bogu JeyMci Panny Ludowiki Salomei Zamoyskiey\n"
            "fundacyi nowey prawdziwych Obserwantek św. Klary tu\n"
            "przy Mieście Kraśniku ... z woli Wielmożney\n"
            "Pani Podskarbiney W.K. ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "50",
        "pagina": "fol. 24r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Grzegorz Piotrkowski / Grzegorza], [Ewa Bogdańska / Ewy małżonkow], [Marcin Rymarczyk / Marcin Rymarczyk Woyt z Przedmiescia Piaski], [Jakub Lis / Jakub Lis z Przedmiescia Gory], [Paweł Kępka / Pawła Kępki], [Jędrzej Gzymek / Jędrzeia Gzymka Przedmieszczanina Krasnickiego], [Jakub Młynarczyk / Jakub Młynarczyk Przedmieszczanin], [Jan Barankowicz / w domu Sławetnego Pana Jana Barankowicza]",
        "kategoria": "Intromisja / Komplanacja",
        "opis_sprawy": "Dokończenie intromisji ksieni Ludwiki Salomei Zamoyskiej w grunt po Grzegorzu i Ewie; komplanacja przed urzędem między przyjaciółmi (Marcin Rymarczyk wójt z Piasków, Jakub Lis z Gór, Paweł Kępka, Jakub Młynarczyk i Jędrzej Gzymek) zawarta w domu Jana Barankowicza w sprawie zbiorów z gruntu Widorowska na Górach pod zakładem 14 grzywien.",
        "kwoty_i_podatki": "zakład 14 grzywien",
        "transkrypcja": (
            "... w ćwierc roli po Grzegorzu y Ewie małżonkow\n"
            "... w spokojną possessyą dali nemine impugnante.\n"
            "Sub eodem Actu.\n"
            "Do Urzędu y Akt ninieyszych ... w osobach przy\n"
            "szedłszy Ucciwy Marcin Rymarczyk Woyt z Przedmie\n"
            "scia Piasek, Jakub Lis z Przedmiescia Gory,\n"
            "Paweł Kępka, Jakub Młynarczyk Przedmieszczanin y ze\n"
            "strony Ucciwego Jędrzeia Gzymka Przedmieszczanina\n"
            "Krasnickiego szwagra ... w domu Sławetnego Pana\n"
            "Jana Barankowicza ... miedzy stronami ...\n"
            "pod Vadium grzywien Czternascie ... aby zgodnie do zbioru\n"
            "wspolnego ... z gruntu z dawna Widorowska na Gorach\n"
            "leżącego według dawnego zapisu ..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(new_records) == 25, f"Oczekiwano 25 nowych skanów, jest {len(new_records)}"
data.extend(new_records)
assert len(data) == 50, f"Oczekiwano 50 skanów, jest {len(data)}"

with open("/home/ubuntu/workspace/Gen/main_data_j27_part2.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j27_part2.json: łącznie {len(data)} skanów (dodano {len(new_records)} nowych).")
