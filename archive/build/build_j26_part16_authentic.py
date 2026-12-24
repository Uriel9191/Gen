#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 16 (skany #376-#400) Jednostki 26 (Akta Miasta Kraśnika, 1698-1737).
Łączy Partię 15 (skany 1-375) z pełnymi, dyplomatycznymi transkrypcjami
i analizami skanów #376-#400 (fol. 185v-197v, rok 1725).
"""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
PART15_JSON = os.path.join(BASE_DIR, "main_data_j26_part15.json")
PART16_JSON = os.path.join(BASE_DIR, "main_data_j26_part16.json")
SYGN = "35/40/0/1/26 (Nr 13)"
SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

NEW_SCANS = [
    {
        "nr_skanu": 376,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 185v",
        "data_rok": "1725",
        "data_szczegolowa": "4 VI 1725",
        "kategoria": "Inkwizycje i dekrety cechowe",
        "osoby_i_podmioty": "Szymon Stankiewicz [Szymon Stankiewicz]; Jan Kwasiewicz [Kwasiewicz]; Gabryel Hendel [Hendel]; Jan Bochner [Bochner]; Tomasz Zdyb [Zdyb]; Kazimierz Tokarczyk [Tokarczyk]; Tomasz Kępa [Tomasz Kępa]; Mikołaj Biegajczyk [Biegajczyk]; Łukasz Wójcik [Wójcik]; Jan Kępa [Jan Kępa]",
        "kwoty_podatki": "zł 25",
        "opis_pozycji": "1) Dokończenie zeznania ślusarza [Jan Bochner] oraz zeznanie kowala [Gabryel Hendel] o sporze cechowym przy piciu gorzałki między [Szymon Stankiewicz] a [Jan Kwasiewicz] o ubieranie ołtarzy przed korcami na Boże Ciało. 2) Wyrok na cechmistrza [Jan Kwasiewicz] za sprzeciw wobec ustawiania ołtarzy — nakaz stania w kunie pod pręgierzem podczas uroczystej procesji w Oktawę Bożego Ciała lub złożenia wykupu. 3) Sprzedaż czwartej części pola Koprowskiego przez sukcesorów [Tomasz Zdyb], [Kazimierz Tokarczyk] i [Tomasz Kępa] małżonkom [Mikołaj Biegajczyk] i Maryannie za zł 25 (przy sąsiadach [Łukasz Wójcik] i [Jan Kępa]).",
        "transkrypcja": (
            "...y że do kościoła Jegomość Xięży Zakrystyan Pan Jan Kwasiewicz [Kwasiewicz] ołtarz miał ubierać przed P. Kwasem kowal powiedział nie godzi się przed Kochlą tam się nie godzi to przed cechmistrzem między mistrzami mieskiem daleko to przed podcechmistrzem co kiedy indziey w rynku albo na środku rynku takiem słyszał co dawno u kowala Ołtarze dla mnie niechay ubierą choć y przy korcach.\n"
            "4tus Testis Uciwy Gabryel Hendel [Hendel] Kowal sub juramento hac formalia recognovit: iż u mnie w dzień środni kiedy świece wili cechowi kowalski rzekł do mnie żem słyszał od P. Stankiewicza [Szymon Stankiewicz] albo nie słyszał żeby ołtarze ubierali przed korcami to usłyszawszy poszedłem do P. Stankiewicza y pytałem się go czy prawda to skoroś to mówiłeś czy nie, Pan Stankiewicz ze mną poszedł do moiey chałupy y przyszedłszy rzekł do kowalskiego czy ia to mówiłem aby ołtarze ubierali przed korcami prawda żem ia to mówił żeby ołtarze przed Kochlą albo przed Leybusiem albo na środku rynku stawiali to się Jan Ślosarz z tym słowem wymówił żem ia poszedł od Was Panie Cechmistrzu żeście mówili aby ołtarz stawili przed korcami co kowal tak rzekł iam mówił to. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Janem Kwasiewiczem [Kwasiewicz] ktory popędliwie się wymówił aby ołtarz ubierać pod korcami niedaleko pręgi Sąd Ninieyszy zważywszy Boski uszczerbek y chlubnością zatruwanemu zaś taką panę aby podczas solenney procesyi w Oktawę Bożego Ciała w kunie pod pręgą stał z korcem blisko korców pod karą sumy pięciudziesiąt y po wykonaniu tey pany aby nie był cechmistrzem. Sub Eodem Actu.\n\n"
            "Działa się sprzedaż pola nazwanego Koprowskie Sukcessorow do tego pola należących Uciwego Tomasza Zdyba [Zdyb] y Kazimierza Tokarczyka [Tokarczyk] po nieboszczyku Tomaszu Kępie [Tomasz Kępa] braci dwom Wyżey wyrażeni Sukcessorowie przedali oszacowaną Uciwemu Mikołaiowi Biegayczykowi [Mikołaj Biegajczyk] y Maryannie Małżonkom za zł Nro 25 na ktory targ byli Uciwi Sław. Woytek Łukasz Woycik [Wójcik] Jan Kępa [Jan Kępa] Przedmieszczanie Krasniccy ktorych zadatku wzięli pomienieni Sukcessorowie kwituią Uciwego Mikołaja Biegayczyka z małżonką y sukcessorami ich."
        ),
        "uwagi": "Wyjątkowy dekret skazujący cechmistrza Jana Kwasiewicza na stanie w kunie pod pręgierzem podczas Oktawy Bożego Ciała oraz pozbawienie godności cechmistrza.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 377,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 186r (pag. 186)",
        "data_rok": "1725",
        "data_szczegolowa": "8 VI – 9 VI 1725",
        "kategoria": "Inkwizycje, kontumacje i spory",
        "osoby_i_podmioty": "Kazimierz Stankiewicz [Kazimierz Stankiewicz]; Mikołaj Okoń [Okoń]; Wojciechowa Kozina [Kozina]; Ewa Strażniczka [Strażniczka]; Jancorkowa [Jancorkowa]; Kępowa Kudrelikowa [Kępowa Kudrelikowa]; Wojciech Koza [Koza]; Łukasz Wójcik [Wójcik]; Stanisław Nowaczyk [Nowaczyk]; Wojciech Tokarz [Tokarz]",
        "kwoty_podatki": "grzywien 2; grzywien 4",
        "opis_pozycji": "Pięć wpisów z 8–9 VI 1725 r.: 1) 8 VI 1725 (Feria 6ta post Octavam Corporis Christi): kontumacja [Kazimierz Stankiewicz] na pozew cechmistrza [Mikołaj Okoń]; 2) inkwizycja z instancji [Wojciechowa Kozina] — zeznają [Ewa Strażniczka] (o kłótni przy Kudrelikowej z [Jancorkowa]) oraz [Kępowa Kudrelikowa] (że [Jancorkowa] nazwała Kozinę wiedźmą i czarownicą); 3) dylacja dla [Wojciech Koza] z małżonką przeciw [Jancorkowa]; 4) protestacja [Łukasz Wójcik] przeciw [Stanisław Nowaczyk] o wyzwiska złodziejskie mimo wcześniejszego vadium; 5) 9 VI 1725 (Die Sabbathi sub Residentia Laurentii Pilaszkowicz): początek inkwizycji ławnika [Wojciech Tokarz].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta post Octavam Corporis Christi Proxima 1725 Ano [8 VI 1725].\n"
            "Będąc przypozwany Uciwy Kazimierz Stankiewicz [Kazimierz Stankiewicz] dwiema pozwami od Sław. Mikołaia Okunia [Okoń] a do sprawy nie stanął Contumax in cuius contumacionem decernitur poena duo Marcarum parti et Judicio. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwey Woyciechowey Koziny [Kozina] wysłuchana iest inkwizycya ktorey iest tenor takowy.\n"
            "1mus Testis Uciwa Ewa Strażniczka [Strażniczka] tacto pectore hac formalia recognovit: iż poszłam do Kudrelikowey po rozsady idąc nazad przyszła Woyciechowa Kozina [Kozina] przyszła z chustami a Jancorkowa [Jancorkowa] wygnała świnie y swarzyły się między sobą y żartą iey rzuciła rzepię mówiąc wiedźmo donicy y świnie nowym czyim uderzyła.\n"
            "2dus Testis Kępowa Kudrelikowa [Kępowa Kudrelikowa] recognovit: iż mówiła Jancorkowa [Jancorkowa] Uciwey Kozinie ty wiedźmo czarownico idź nie bierz z Frugi Maryanny. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Kozą [Koza] y Małżonką iego Aktorami a Pozwaną Uciwą Jancorkową [Jancorkowa] Wdową oto ratione zadania Małżonce Aktorowey słow nieuczciwych iako się w inkwizycyi pokazało daie się dylacyi do poniedziałku blisko przyszłego aby pozwana stawiła córkę swą do sprawy pod temi terminami bez pozwu. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Łukasz Woycik [Wójcik] Lwatkin z żoną solennie się protestował przeciw Uciwemu Stanisławowi Nowaczykowi [Nowaczyk] iż protestantowi zadał złodzieystwo na co protestant ma swiadectwo mówiąc ty złodzieiu a na koscielne rzeczy zastawiał które rzeczy protestant był poniewany y vadia są opisane na takiego ktory by protestantowi zadał. Małżonka zaś protestantowa Małżonka Nowaczyka też słowy za mąż wyświadczona wała.\n\n"
            "Actum Sub Residentia Famati Laurentii Pilaszkowicz Die Sabbathi Proxima 1725 Ano [9 VI 1725].\n"
            "Na instancyą Sław. Woyciecha Tokarza [Tokarz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy..."
        ),
        "uwagi": "Paginacja 186 u góry i u dołu. Oskarżenie o czary ('wiedźmo czarownico') w sporze sąsiedzkim między Koziną a Jancorkową.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 378,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 186v",
        "data_rok": "1725",
        "data_szczegolowa": "9 VI – 11 VI 1725",
        "kategoria": "Inkwizycje, bójki i wyroki",
        "osoby_i_podmioty": "Kazimierz Barankowicz [Barankowicz]; Szymon Jankowicz [Szymon Jankowicz]; Wojciech Tokarz [Tokarz]; Matyjasz Rudkowski [Rudkowski]; Benedykt Strzałkowski [Strzałkowski]; Antoni Sokołowski [Sokołowski]; Jan Chudzik [Chudzik]; Józef Koszyk [Koszyk]; Wojciech Kładkowski [Kładkowski]",
        "kwoty_podatki": "zł 3; zł 2",
        "opis_pozycji": "Cztery wpisy z 9–11 VI 1725 r.: 1) zeznania [Kazimierz Barankowicz] (o bójce winiarza z ławnikiem [Wojciech Tokarz] u [Szymon Jankowicz] w sprawie zaprzęgu i uderzeniu laską w gębę) oraz [Antoni Sokołowski] (o piciu gorzałki u Stasia z [Jan Chudzik] i napaści winiarza na Tokarza); 2) wyrok w sprawie [Matyjasz Rudkowski] przeciw [Benedykt Strzałkowski] o uprawę pola (zł 3 za uprawę, nakaz oddania zł 2 i przeprosin); 3) 11 VI 1725 (Feria 2da ante Festum S. Antonii): początek procesu pracowitego [Józef Koszyk] ze wsi Wilkołaz przeciw [Wojciech Kładkowski].",
        "transkrypcja": (
            "1mus Testis Sław. Kazimierz Barankowicz [Barankowicz] tacto pectore recognovit: iż ia przyszedłszy do Stasi z Szymonem Jankowiczem [Szymon Jankowicz] kazał dać Jankowicz kwartę gorzałki siadłszy sobie na ławie tom widział y słyszał że przyszedł winiarz do Woyciecha [Tokarz] y mówił do niego że ty zaprzęg żony moiey oyca prosisz co po dwa razy przychodził do Woyciecha temu mówił Woyciech się wyswarzywszy z stołka widziałem co go wziął za czuprynę y laską go uderzył w tym razy ogień świecąc kiedy mu w gębę dał y tego nie słyszał żeby mówił o Imci Xędzu Proboszczu.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Matyaszem Rudkowskim [Rudkowski] Aktorem a Pozwanym Uciwym Benedyktem Strzałkowskim [Strzałkowski] oto ratione uprawy pola ktora była uprawa Aktorowa a pozwany żytem zasiał ktorą sobie uprawę Aktor rachował zł Nro złotych trzy y to ieszcze uprawiał Aktor pasierbowi swemu od ktorego był tym inszym ukontentowany. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany Aktorowi oddał złotych dwa y aby się in instanti przeprosił.\n\n"
            "Sub Eodem Actu.\n"
            "2dus Testis Uciwy Antoni Sokołowski [Sokołowski] tacto pectore hac formalia recognovit: siedząc u Stasi z Janem Chudzikiem [Chudzik] po tym przyszli nowey mieli chleb ze stada Jednego winiarza po tym winiarz kazał im dać gorzałki półkwarty świecąc sobie także kazali dać przyszedł po tym Tokarz Woyciech [Tokarz] y siadł sobie przyszedł winiarz do niego po dwa razy mówił mu bądź winiarz podpiły że odday moiey żony oyca pieniądze co piszesz za nie tego było nie ma co mu mówił Woyciech Tokarz rozgniewawszy się dał mu w gębę wziąwszy go za czuprynę laską bił iam skoczył bronić skoro mi dał w gębę aż mi lulka wypadła y drugi mnie w tym razy laską przez plecy uderzył tegom nie słyszał żeby co mówił przeciw Imci Xędzu Przeorowi.\n\n"
            "Actum Coram Officio Composito Feria 2da ante Festum Sancti Antonii Pro. 1725 Ano [11 VI 1725].\n"
            "W sprawie y Akcyi między Pracowitym Jozefem Koszykiem [Koszyk] ze wsi Wilkołaza Aktorem a Pozwanym Uciwym Woyciechem [Kładkowski]..."
        ),
        "uwagi": "Barwna relacja z karczmy o wybiciu fajki ('lulka wypadła') i bójce z winiarzem oraz ławnikiem Wojciechem Tokarzem.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 379,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 187r (pag. 187)",
        "data_rok": "1725",
        "data_szczegolowa": "11 VI – 13 VI 1725",
        "kategoria": "Sprawy cywilne i długi",
        "osoby_i_podmioty": "Józef Koszyk [Koszyk]; Wojciech Kładkowski [Kładkowski]; Wojciech Koza [Koza]; Jancorkowa [Jancorkowa]; Maryanka [Maryanka]; Matyjasz Krug [Krug]",
        "kwoty_podatki": "zł 30; zł 4 gr 20; zł 6 gr 20; zł 13; zł 17",
        "opis_pozycji": "Trzy wpisy z 11–13 VI 1725 r.: 1) wyrok w sprawie pracowitego [Józef Koszyk] z Wilkołaza przeciw [Wojciech Kładkowski] o konopną sukmanę wycenioną na zł 10 (nakaz zapłaty zł 6 gr 10 i pół korca konopi); 2) wyrok pojednawczy między [Wojciech Koza] z małżonką a wdową [Jancorkowa] i jej córką o wyzwisko 'wiedźmo czarownico' (przeprosiny przy sądzie, stawienie córki pod grzywnami oraz vadium 4 grzywny i tydzień więzienia); 3) 13 VI 1725 (Feria 4ta ipso Festo S. Antonii): wyrok dla niewiernej [Maryanka] przeciw [Matyjasz Krug] o dług zł 30 (oddano zł 13, reszta zł 17 do zapłaty pod groźbą więzienia, z pozostawieniem wolnego prawa o dalsze pretensje w skarbie żydowskim albo we dworze).",
        "transkrypcja": (
            "...ktory oto ratione sukmany za ktorą wydali zł Nro 10 iako y Aktor iest kontentować się z tych zaś zł Nro 10 pozwany miał pretensyi do Aktora zł 4 gr 20. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby pozwana strona oddała zł Nro 6 gr 10 Aktorowi co in instanti y kopę konopi. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Kozą [Koza] y Małżonką iego Aktorami a Pozwaną Uciwą Jancorkową [Jancorkowa] Wdową y Córką iey oto ratione powadzenia się między sobą y zadania Aktorkiey wiedźmo czarownice y inszych słow nieuczciwych na Aktorkę ono tego się nie godziło że sobie sprawiedliwość uczyniła. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby obiedwie strony publice przy sądzie przeprosiły się na kosztach prawnych obiedwie strony aby siedziały Aktor zaś aby w środę blisko przyszłą swą dziewczynę stawił do sądu pod grzywnami nieodpuszczonemi. Vadia napotym ktora by strona stronie okazyą dała albo iedna na drugą słowa iakiekolwiek nieuczciwe wywoływać miała zakłada się grzywien nieodpuszczonych 4 stronie y sądowi y więzienia tydzień siedzieć.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ipso Festo Sancti Antonii Pro. 1725 Ano [13 VI 1725].\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Uciwym Maty. Krugiem [Krug] oto ratione długu co winien był Aktorce złotych Nro 30 na ten oddał złotych 13 złotych 17 ieszcze winien według zaś komplanacyi iako ludzie uważali y jeszcze chcieli aby ten dług był odłożony do roku a pozwany tym się wymówił y obiecał oddać na przyszły niedaleko św. Jana. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby pozwany oddał Aktorce złotych 17 a in quantum by nie oddał powinien będzie na więzienie pójść z ktorego nie wynidzie aż uspokoi Aktorkę. Aktorka zaś o swe pretensye ma wolne prawo w skarbie żydowskim albo we dworze."
        ),
        "uwagi": "Paginacja 187 u góry i u dołu. Wzmianka o 'skarbie żydowskim' jako alternatywnym forum rozstrzygania sporów.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 380,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 187v",
        "data_rok": "1725",
        "data_szczegolowa": "13 VI – 15 VI 1725",
        "kategoria": "Sprawy cywilne i cechowe",
        "osoby_i_podmioty": "Lochla [Lochla]; Matyjasz Krug [Krug]; Maryanka [Maryanka]; Matyjasz Zagoyski [Zagoyski]; Mikołaj Okoń [Okoń]; Jan Potokowicz [Potokowicz]",
        "kwoty_podatki": "zł 19 gr 10; zł 12; zł 9 gr 12; zł 3; grzywien 10",
        "opis_pozycji": "Cztery wpisy z 13–15 VI 1725 r.: 1) wyrok dla niewiernej [Lochla] przeciw [Matyjasz Krug] o dług zł 19 gr 10 za sukno (nakaz spłaty w niedzielę po rozliczeniu); 2) wyrok dla niewiernej [Maryanka] przeciw [Matyjasz Zagoyski] z małżonką o dług zł 12 (przyznane zł 9 gr 12, sporne zł 3 oraz poręczenie za [Koczon] zł 3 — zapłata po ś. Janie i przysięga powódki na zł 3); 3) wyrok w sprawie cechmistrza [Mikołaj Okoń] przeciw [Jan Potokowicz] o nieudowodnione pomówienie szwagra o kradzież krowy Pinkwasowi — nakaz publicznej deprekacji przy sądzie i zebranych braciach cechowych pod vadium 10 grzywien i dwóch niedziel więzienia; 4) nagłówek sesji z 15 VI 1725 r. (Feria 6ta post Festum S. Antonii) przerwany przed kolejnym wpisem.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Lochlą [Lochla] Aktorką a Pozwanym Uciwym Matyaszem Krugiem [Krug] ratione długu ktory dług ma u pozwanego złotych 19 gr 10 za sukno. Sąd Ninieyszy sprawy wyrozumiawszy między stronami nakazuie aby pozwany w tę blisko przyszłą niedzielę oddał zł 19 gr 10 iako sam przyznał o dług zaś zatracich między sobą wolne prawo maią porachowawszy między sobą aby oddał wszystko.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między też Maryanką [Maryanka] Aktorką a Pozwanym Matyaszem Zagoyskim [Zagoyski] y Małżonką iego oto ratione długu zł 12 przyznanych zł 9 gr 12 sprzecznych zł 3, zł zaś dwa ktore przyrzekli pozwani za nieboszczyka Koczona także zł 3 ktore przyrzekli pozwani. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby pozwani Aktorce oddali po św. Janie zł Nro 9 gr 12 a o sprzecznych zaś zł 3 aby przysięgła Aktorka iako iey pozwani winni y o złotych 2 także iey nie oddali koczonowi tę przysięgę iak wykona pozwani co in instanti tak przyznane tak y sprzeczne.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sław. Mikołaiem Okuniem [Okoń] Aktorem a Pozwanym Uciwym Janem Potokowiczem [Potokowicz] oto ratione zadania Aktorowi że ze swym szwagrem krowę ziadł Pinkwasowi co się z inkwizycyi na Aktora nie pokazało. Sąd Ninieyszy sprawy między stronami nakazuie aby pozwany Aktorowi publiczną deprekacyą przy sądzie uczynił y na tym dał aby wszyscy bracia cechowi zeszli się przy ktorych tamże onemuż pozwany także deprekacyą po wtóry uczynił. Vadia napotym in quantum by się kolwiek ważył o tym mówić y zachować łaski ma dać grzywien Nro 10 parti et Judicio y więzienia niedziel dwie siedzieć za kłótką.\n\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sancti Antonii Proxima 1725 Ano [15 VI 1725]."
        ),
        "uwagi": "Na dole skanu widoczna nota 'Kopia kartki do Szmulka' i nagłówek sesji z 15 VI 1725 r.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 381,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 188r (pag. 188)",
        "data_rok": "1725",
        "data_szczegolowa": "18 VI 1725",
        "kategoria": "Inkwizycje i obdukcje",
        "osoby_i_podmioty": "Jan Janicki [Janicki]; Andrzej Zdyb [Zdyb]; Bartłomiejowa Antonikowa [Antonikowa]; Stanisław Sępik [Sępik]; Jan Hayduk [Hayduk]; Stach Sępik [Stach Sępik]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Trzy wpisy z 18 VI 1725 r. (Feria 2da ante Festum S. Joannis Baptistae): 1) inkwizycja podstarościego/podleśnego kraśnickiego [Jan Janicki] — [Andrzej Zdyb] zeznaje o oraniu z żoną w polu i spostrzeżeniu [Bartłomiejowa Antonikowa] wychodzącej z domu pana Janickiego z dzbankiem pod chustką; 2) obdukcja ciężkich ran pracowitego [Stanisław Sępik] ze Słodkowa (od stajni w dół sińce, zapuchła prawa łopatka, rana na ramieniu wzdłuż na dwa członki, pobite plecy i głowa); 3) zeznanie świadka [Jan Hayduk] o bójce na targowisku i pobiciu [Stanisław Sępik] przez synowca i sprawcę laską.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Joannis Baptistae Pro. 1725 Ano [18 VI 1725].\n"
            "Na instancyą Pana Jana Janickiego [Janicki] Podlesniczego Krasnickiego wysłuchana iest inkwizycya ktorey takowy iest tenor.\n"
            "Uciwy Andrzey Zdyb [Zdyb] sub juramento hac formalia recognovit: iż będąc w polu z żoną swoią oraliśmy tośmy widzieli że Bartłomieyowa Antonikowa [Antonikowa] oglądając się biegła po zagonach y weszła do domu Pana Janickiego z tamtąd wyszedłszy niosła dzbanek w rękach prezentuiąc go własnie iako dziecię takie do męża swego przyszedłszy y do oyca obaczyli że nie dla siebie odniosła z powrotem nazad do domu Pana Janickiego na cośmy oboie z żoną patrzyli tego nie wiem co w domu robiła czy tam poydowała po wszystkich kątach czy nie bośmy z daleka byli.\n\n"
            "Sub Eodem Actu.\n"
            "Obductio razow Pracowitego Stanisława Sepika [Sępik] ze Słodkowa ktory takowe pokazał razy: naprzod od głowy z wierzchu połowy wszystka sinia y krwią zaszła pod okiem w tymże spodku powieka y jagoda dużo stłuczona y krwią zaszła y spuchła prawa łopatka sina y rana na teyże łopatce raz w poprzek ramienia krwią zaszły wzdłuż na dwa członki na lewey ręce raz przy łokciu między ramieniem z między łokciem raz sini na półtora członka y na boku plecy pobite na niebie y na głowie pobity iż uciekając o ścianę uderzył.\n\n"
            "Sub Eodem Actu.\n"
            "Na wyżey wyrażonego instancyą wysłuchana iest inkwizycya.\n"
            "Jan Hayduk [Hayduk] tacto pectore hac formalia recognovit: stoiąc z daleka tom widział y słyszał że przyszedłszy do Stacha Sępika [Stach Sępik] Ty tak mówił mu pamiętasz coś ty mnie uczynił na targowisku mówił mu ten ia ci nic nie winien anim cię bił lubo moy synowiec cię bił ale nie ia anim mu kazał w tym co raz do niego gadali y tego popychał a po tym wydarłszy jego własną laskę bił go co mu się podobało."
        ),
        "uwagi": "Paginacja 188 u góry i u dołu. Pierwsza wzmianka o Janie Janickim z tytułem 'Podleśniczy Kraśnicki'.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 382,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 188v",
        "data_rok": "1725",
        "data_szczegolowa": "20 VI 1725",
        "kategoria": "Dekrety cechowe i pojednania",
        "osoby_i_podmioty": "Jan Grymuza [Grymuza]; Maryanka [Maryanka]; Mikołaj Okoń [Okoń]; Stanisław Sępik [Sępik]; Kazimierz Łysak [Łysak]",
        "kwoty_podatki": "zł 10; zł 3; grzywien 6",
        "opis_pozycji": "Trzy wpisy z 20 VI 1725 r. (Feria 4ta ante Festum S. Joannis Baptistae): 1) zeznanie ławnika [Jan Grymuza] o piciu braci cechowych u [Maryanka] na uczcie i obietnicy oddania zł 10 przez cechmistrza (oraz wzięciu wełny w zastaw); 2) wyrok w sprawie niewiernej [Maryanka] przeciw cechmistrzowi [Mikołaj Okoń] i braciom cechu szewskiego o dług za dwoje dziewek (ponieważ połowa dziewek uciekła, sąd nakazuje braciom złożyć się po połowie na zapłatę, a powódce zakazuje dalszego handlowania długami bez potrzeby pod karą 2 dni więzienia); 3) komplanacja między pracowitym [Stanisław Sępik] ze Słodkowa a [Kazimierz Łysak] o pobicie — odszkodowanie zł 3 za cierpliwość i koszty oraz vadium 6 grzywien i 3 dni więzienia.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Joannis Baptistae Pro. 1725.\n"
            "S. Jan Grymuza [Grymuza] tacto pectore recognovit.\n"
            "Będąc wszyscy Bracia na ten czas cechowi u Maryanki [Maryanka] y Pan Cechmistrz kazali wódki dać co wypili to zapłacili według pułgię a do Maryanki mówili że nie mamy dudkow postaray się tym odzegnał ona postarawszy się na zł 10 bo y korata przyniesie przyniosłszy co miała wziąć u niego wzięła wełnę. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanemi Sław. Mikołaiem Okuniem [Okoń] Cechmistrzem y innych braci cechowych oto ratione dzieciągów że pozwany się pokazał z inkwizycyi że kazali kupić Aktorce dziecięcia ktory ten pierwszy Aktorka nauta słowo z rąk tego ten dług złożył u Aktorki a pozwani nie chcąc go brać do tych czas. Sąd Ninieyszy nakazuie aby wszyscy bracia cechu szewskiego ponieważ tego dziecięcia połowa wyciekła przez co Aktorka szkodę ma ten dług aby między się rozebrali y oddali na czas naznaczony według ugody swoiey co wezmą dziecięcia konwi pieniądze złożywszy oddać a in quantum by zaś nie wzięli według dekretu naznaczonego to iest nazaiutrz po św. Janie albo choć w piątek ktory by był uparty y nie chciał brać tego dziecięcia zakłada się na takiego więzienia dwa dni siedzieć Aktorka zaś aby więcey kłótni unikając odtąd z niemi nie handlowała komu będzie potrzeba niech się stara y gdzie indziey będzie podobało niechay sobie kupi. Sub Eodem Actu.\n\n"
            "Między Pracowitym Stanisławem Sepikiem [Sępik] ze wsi Słodkowa z iedney strony z drugiey Uciwym Kazimierzem Łysakiem [Łysak] stała się komplanacya w ten niżej opisany sposob że za te pobicie Stan. Sępik od Kazimierza Łysaka iako się w obdukcyi pokazało Ci wyżey wymienione osoby między sobą sami zaprosiwszy taką kompla..."
        ),
        "uwagi": "Ciekawa sprawa sporu cechu szewskiego z Maryanką o dostawę skór/dzieciągów i zakaz dalszego kredytowania braci cechowych. Dokończenie komplanacji na fol. 189r (skan #383).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 383,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 189r (pag. 189)",
        "data_rok": "1725",
        "data_szczegolowa": "20 VI – 25 VI 1725",
        "kategoria": "Taksacje, inkwizycje i ugody",
        "osoby_i_podmioty": "Kazimierz Łysak [Łysak]; Stanisław Sępik [Sępik]; Józef Kowalski [Kowalski]; Szymon Gąsiorek [Gąsiorek]; Jan Janicki [Janicki]; Anna Hapaliowa [Hapaliowa]; Bartłomiejowa Antonikowa [Antonikowa]; Wawrzyniec Kowalik [Kowalik]; Korczyków [Korczyków]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]; Stanisław Biegaj [Biegaj]; Jan Cwoka [Cwoka]",
        "kwoty_podatki": "zł 3; grzywien 6; zł 20",
        "opis_pozycji": "Cztery wpisy z 20–25 VI 1725 r.: 1) dokończenie komplanacji [Kazimierz Łysak] ze [Stanisław Sępik] (zł 3 dla pobitego, vadium 6 grzywien, świadkowie [Józef Kowalski] i [Szymon Gąsiorek]); 2) 22 VI 1725 (Feria 6ta ante Festum S. Joannis Baptistae): inkwizycja szlachetnego [Jan Janicki] — wdowa [Anna Hapaliowa] zeznaje o spotkaniu [Bartłomiejowa Antonikowa] z dzbankiem i kradzieży z domu Janickiego; 3) 25 VI 1725 (Feria 2da post Festum S. Joannis): taksacja ogródka i łąki kowalikowskiej po zmarłym [Wawrzyniec Kowalik] i żonie [Korczyków] między miedzami Lwowskiego i Zajączkowej przez ławnika [Jakub Zysk], pisarza [Andrzej Sadowski] oraz sąsiadów [Stanisław Biegaj] i [Jan Cwoka] na zł 20 (nie przyjęta przez strony).",
        "transkrypcja": (
            "...nacyą uczynili aby U. Kazimierz Łysak [Łysak] dał P. Stan. Sepikowi [Sępik] za iego cierpliwość y koszta zł Nro 3. Vadia napotym in quantum by strona stronie okazyą dała ta strona ma dać grzywien nieodpuszczonych Nro 6. Wiano na Kazimierzu Łysaku zależy ta komplanacya trzy dni siedzenia Pracowitego St. Sępika. Gąsior wziąwszy sobie tę komplanacyą ktora by strona przeciwna była na ktorey komplanacyi byli Jozef Kowalski [Kowalski] z strony U. Kazimierza Łysaka z strony Pracow. Stan. Sepika [Sępik] Praco. Szymon Gąsiorek [Gąsiorek].\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sancti Joannis Baptistae Proxima 1725 Ano [22 VI 1725].\n"
            "Na instancyą Szlach. Urodzonego P. Janickiego [Janicki] wysłuchana iest inkwizycya.\n"
            "Uciwa Anna Hapaliowa [Hapaliowa] Wdowa tacto pectore hac formalia recognovit: niosłam trawę dla cieląt idąc z domu Antonikowa [Antonikowa] potkała mnie y mówiła Antonikowa do mnie zapoczciway aby nie powiedziała Pani Janickiey żem iey co ukradła ia tego nie słuchawszy poszłam z trawą a ona poszła do domu Pana Janickiego y z domu wyniosła dzbanek przyszedłszy do oyca męża swego Antonikowa y pokazała ten dzbanek co iey kazał ociec ten dzbanek odniosła nazad resztę się przedemną rozpisała żem iey nic nie ukradła.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sancti Joannis Proxima 1725 Ano [25 VI 1725].\n"
            "Taxa Ogrodka y Łąki nazwanych Kowalikowskie po nieboszczyku nieboszczykach Wawrzyńcu Kowaliku [Kowalik] y N. Korczykowey [Korczyków] Małżonkow leżących między C. Lowińskiego ktory to ogrodek y łąka na łany pod C. Zajączkową otaxowana iest z Urzędu deputowanych Sław. Jakuba Zyska [Zysk] Ławnika Andrzeia Sadowskiego [Sadowski] y sąsiadow było zaproszonych Uciwych Stanisława Biegaya [Biegaj] Jana Cwoki [Cwoka] Przedmieszczanie ciż wyżey w swey posicji oszacowali za złotych Nro 20 ktora strona dałey tylko obuma z obudwu stron przyjaciołom nie była kontenta..."
        ),
        "uwagi": "Paginacja 189 u góry i u dołu. Dokończenie sprawy spadkowej po Kowaliku na fol. 189v (skan #384).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 384,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 189v",
        "data_rok": "1725",
        "data_szczegolowa": "25 VI – 27 VI 1725",
        "kategoria": "Spadki i inkwizycje",
        "osoby_i_podmioty": "Jędrzejowa Bogacina [Bogacina]; Jakub Kagan [Kagan]; Jan Kagan [Jan Kagan]; Maryanna [Maryanna]; Józef Godowski [Godowski]; Matyjasz Krug [Krug]; Jan Barankowicz [Barankowicz]; Andrzej Boguta [Boguta]",
        "kwoty_podatki": "zł 30; zł 36",
        "opis_pozycji": "Dwa wpisy z 25–27 VI 1725 r.: 1) rozstrzygnięcie sporu spadkowego po matce między [Jędrzejowa Bogacina] a bratem przyrodnim [Jan Kagan] (oraz [Jakub Kagan]), w którym Bogacina oświadczyła, iż nie chce odbierać pieniędzy od brata, lecz woli dołożyć ze swej głowy na spłatę; 2) 27 VI 1725 (Feria 4ta post Festum S. Joannis): inkwizycja na instancję niewiernej [Maryanka] — zeznają [Józef Godowski] (o tym, jak winiarz [Matyjasz Krug] chciał uciec od Maryanki, pomieszał kapustę i oddawał beczki pożyczone u [Jan Barankowicz]) oraz [Andrzej Boguta] (o zaproszeniu przez Krugę na porachunek na zł 30).",
        "transkrypcja": (
            "...kiedy Uciwa Jędrzejowa Bogacina [Bogacina] sprzeciwiła się z Jakubem Kaganem [Kagan] nie chcąc sprzeczać ale chciał oddać według rady y według dekretu naznaczonego per medium lubo iey syn iako bliższy po matce swey rodzoney Jan Kagan [Jan Kagan] za siebli siostrę Jędrzejową Bogacinę także siostrę przyrodnią siostrę oyca inszego D. Bydaka nie chciała pieniędzy odbierać ale to powiedziała z siebie dołożyć swey głowy a położyć.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum Sancti Joannis Proxima 1725 [27 VI 1725].\n"
            "Na instancyą Niewierney Maryanki [Maryanka] wysłuchana iest inkwizycya.\n"
            "1mus Testis Uciwy Jozef Godowski [Godowski] tacto pectore hac formalia recognovit: iż Maryasz Kruga [Krug] będąc winiarzem u Maryanki zbierał się od niey uciec sama przyszła tę kapustę pomieszała szukając główek ktorych nawybierała pełne niecki y iey oyczym także brał ią za kapustę dał iey zruszaną aż do spodu y nieprzykryto wino wywietrzało druga beczka będąc pożyczona u Sław. Jana Barankowicza [Barankowicz] iako swoią beczkę własną wziął ztamtąd kapustę wyniosł nic nie było tylko dwa cebrzyki zostały się na samym spodzie sam wziął ieden cebrzyk drugi Sław. Jan Barankowicz lubom prawda za niey nie chciał wziąć ale Jan Baran te słowa rzekł weź iak się powróci nazad to się mu odda.\n"
            "2dus Testis Uciwy Andrzey Boguta [Boguta] tacto pectore hac formalia recognovit: iż ia będąc zaproszony od Maryasza Krugi [Krug] na porachunek do Maryanki tom słyszał iż cokolwiek rzekła żem ci dała tyle a tyle zboża żyto a było niedostanie za co się ty należy wszystko przyznał się nie przeczył to się porachował z nią na zł 30 co iey został winien."
        ),
        "uwagi": "Barwne zeznanie Józefa Godowskiego o wietrzejącym winie i kapuście u winiarza Maryanki. Dalsze zeznanie Andrzeja Zdyba przechodzi na fol. 190r (skan #385).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 385,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 190r (pag. 190)",
        "data_rok": "1725",
        "data_szczegolowa": "27 VI – 28 VI 1725",
        "kategoria": "Inkwizycje, kwitacje i wizje szkód",
        "osoby_i_podmioty": "Andrzej Zdyb [Zdyb]; Mikołaj Okoń [Okoń]; Maryanka [Maryanka]; Matyjasz Krug [Krug]; Sebastyjan Korzenny [Korzenny]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Anna Hapalicha [Hapalicha]; Wojciech Choyko [Choyko]; Maryna Wujakówna [Wujakówna]; Stanisław Relianek [Relianek]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]",
        "kwoty_podatki": "zł 30; zł 36; zł 35",
        "opis_pozycji": "Trzy wpisy z 27–28 VI 1725 r.: 1) trzeci świadek [Andrzej Zdyb] (zaproszony z [Mikołaj Okoń] na komplanację [Matyjasz Krug] z [Maryanka]) zeznaje o rozłożeniu zł 30 z zł 36 na cztery raty; 2) 28 VI 1725 (in Vigilia SS. Apostolorum Petri et Pauli, sub Residentia Laurentii Pilaszkowicz [Pilaszkowicz]): kwitacja ks. [Sebastyjan Korzenny], przeora konwentu kraśnickiego i promotora Różańca Św., z odbioru zł 35 od uczciwej [Anna Hapalicha] na poczet długu legowanego Bractwu Różańcowemu NMP przez [Wojciech Choyko] i [Maryna Wujakówna] (autograf przeora); 3) początek wizji szkód w pszenicy [Stanisław Relianek] przez ławnika [Jakub Zysk] i pisarza [Andrzej Sadowski].",
        "transkrypcja": (
            "3tius Testis Sław. Andrzey Zdyb [Zdyb] tacto pectore hac formalia recognovit: iż ia będąc zaproszony z Mikołaiem Okuniem [Okoń] do Maryanki [Maryanka] na komplanacyą od Maryasza Krugi [Krug] przy nas porachowawszy z nią na zł 30 a ona sobie może prezentowała według porachunku zł 36 ktore zł 30 rozłożyliśmy na raty Nro 4 pierwsza na Świątki druga na Swięty Woyciech trzecia na ś. Jerzego czwarta na św. Jan.\n\n"
            "Actum Feria 5ta in Vigilia SS. Apostolorum Petri et Pauli Sub Residentia Famati Laurentii Pilaszkowicz [Pilaszkowicz] Anno 1725to [28 VI 1725].\n"
            "Przy tymże Urzędzie Przewielebny Jegomość Xiądz Sebestyan Korzenny [Korzenny] Przeor Konwentu Krasnickiego Promotor na ten czas Bractwa Rożańca N.M. Rożańcowego kwitował Uciwą Annę Hapalichę [Hapalicha] z długu legowanego do Bractwa B.V.M. po niegdy zmarłych Woyciechu Choyku [Choyko] y Marynie Wuyakowney [Wujakówna] Małżonkow ktory to dług legowali nieboszczykowi według karty y zapisu ktorą iest długu zł Nro 35 za ktore zł Nro 35 odebrał Jegomość Xiądz Promotor nomine et cognomine supra posito złotych Nro 30 pięcią złotych Uciwey Annie Hapalichowey darował y kartę oney oddać nie maiąc żadney pretensyi do niey y do iey sukcessorow teraz y napotym ktory to dług był legowany na kwaterę pola Wuyakowskiego y na chałupie. Ponieważ że ten dług zniosła y wypłaciła wolna iest y iey sukcessorowie. Na to się podpisuję.\n"
            "X. Sebastyan Korzenny [Korzenny] Kan. R. L. Przeor Konwentu K. y Promotor.\n\n"
            "Sub Eodem Actu.\n"
            "Visia szkody Uciwego Stanisława Relianka [Relianek] w pszenicy ktorą szkodę uczynili tak wiele przedmieszczanow bydłem swym ktorey szkody uznali z Urzędu deputowani mężowie iako Sław. Jakub Zysko [Zysk] Ławnik Andrzey Sadowski [Sadowski] Pisarz za pierwszym..."
        ),
        "uwagi": "Paginacja 190 u góry i u dołu. Drugi w tym woluminie autograf ks. Sebastyjana Korzennego, tym razem już jako Przeora Konwentu Kraśnickiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 386,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 190v",
        "data_rok": "1725",
        "data_szczegolowa": "28 VI – 9 VII 1725",
        "kategoria": "Wizje szkód, protestacje i inkwizycje",
        "osoby_i_podmioty": "Józef Jardzyk [Jardzyk]; Tomasz Cetla [Cetla]; Wojciech Koza [Koza]; Adam Płownik [Płownik]; Stanisław Relianek [Relianek]; Jakub Zysk [Zysk]; Szymon Rymarz [Rymarz]; Jan Kępa [Jan Kępa]; Maryjanka Ciołek [Ciołek]; Marcin Koza [Marcin Koza]; Zoruch [Zoruch]; Sobestyjan Legnymek [Legnymek]",
        "kwoty_podatki": "zł 6",
        "opis_pozycji": "Trzy wpisy z 28 VI – 9 VII 1725 r.: 1) dokończenie wizji szkody [Stanisław Relianek] przy sąsiadach [Józef Jardzyk], [Tomasz Cetla], [Wojciech Koza] i [Adam Płownik] (oszacowano 1 kopę pszenicy lub zł 6, ze wskazaniem 4 krów u [Jakub Zysk], [Szymon Rymarz], [Jan Kępa] i na Modlinie); 2) 9 VII 1725 (Feria 2da ante Festum S. Margarethae): protestacja pracowitego [Maryjanka Ciołek] ze wsi Wilkołaza przeciw [Marcin Koza] o pobicie do krwi na gospodzie u Żyda [Zoruch]; 3) początek inkwizycji [Maryjanka Ciołek] — [Sobestyjan Legnymek] ze wsi Wilkołaza zeznaje o rozmowie [Marcin Koza] z [Wojciech Koza] o pogodzeniu sporu.",
        "transkrypcja": (
            "...sąsiadow było Uciwi Jozef Jardzyk [Jardzyk] Tomasz Cetla [Cetla] Woyciech Koza [Koza] Adam Płownik [Płownik] ciż według sumienia szkodę zobaczywszy uważyli na kopę szkody pszenice za ktorą pszenicę uznali aby oddali U. Stan. Reliankowi [Relianek] złotych sześć y za koszta iego teraz zł 6 żeby były w niedzielę przyszłą da Bog oddane a in quantum by nie były oddane to tak wiele straty mieć będzie to ci wszyscy ktorzy do tego należą będą in duplo powinni oddać szkody. Te zaś wypasłe krowie ieszcze zostały zebrać sobie na Uciwego Relianka [Relianek]. Ci pasący krowy w szkodzie uczynili ieden u Sław. Jakuba Zyska [Zysk] drugi u U. Rymarza [Szymon Rymarz] Pawła trzeci u Jana Kępy [Jan Kępa] czwarty u Modliney.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Margarethae Pro. 1725 [9 VII 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Pracowity Maryian Ciołek [Ciołek] przytomny ze wsi Wilkołaza solennie się protestował przeciw Uciwemu Mar. Kozie [Marcin Koza] iż on protestanta naszedszy na Gospodzie w Mięsopusty pod czas Targowego dnia protestanta pobił y pokrwawił co się urzędownemi ludźmi oświadczył y widzieli go skrwawionego powtóre zaś naszedszy go na Gospodzie u Zorucha [Zoruch] Żyda w Jarmark tam go bił słowami nieuczciwemi zbeształ y kilka razy pięścią w głowę y w gębę protestanta uderzył na co protestant ma swiadectwo. Sub Eodem Actu.\n\n"
            "Na instancyą Prac. Mary. Ciołka [Ciołek] tacto pectore hac formalia recognovit.\n"
            "1mus Testis Sobestyan Legnymek [Legnymek] ze wsi Wilkołaza iż kilka razy słyszał co mówił Mar. Koza [Marcin Koza] do mnie czy nie widziałeś Ciołka bo mi go bardzo potrzeba ia wiedząc o tey kłótni między niemi rzekłem do brata iego Woyciecha Kozy [Koza] aby ich pogodził a Woyciech Koza [Koza] tak odpowiedział coż mnie do tego ia sum między..."
        ),
        "uwagi": "Ciekawa wzmianka topograficzna 'u Modliney' przy wyliczeniu krów pasących się w szkodzie Relianka oraz jarmarcznej bójki u Zorucha.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 387,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 191r (pag. 191)",
        "data_rok": "1725",
        "data_szczegolowa": "9 VII – 16 VII 1725",
        "kategoria": "Inkwizycje, wyroki i nieruchomości",
        "osoby_i_podmioty": "Stanisław Wypyszek [Wypyszek]; Sobestyjan Augustyn [Augustyn]; Maryjanka Ciołek [Ciołek]; Marcin Koza [Marcin Koza]; Walenty Secyga [Secyga]; Zoruch [Zoruch]; Jakub Bagaż [Bagaż]; Szymonowa Madeyczykowa [Madeyczykowa]; Anna Macałowa [Macałowa]; Jakub Zysk [Zysk]; Antoni Mrozowski [Mrozowski]; Kazimierz Chmurowicz [Chmurowicz]",
        "kwoty_podatki": "grzywien 2",
        "opis_pozycji": "Cztery wpisy z 9–16 VII 1725 r.: 1) zeznania [Stanisław Wypyszek] i [Sobestyjan Augustyn] z Zakrzówka o bójce [Maryjanka Ciołek] (z [Walenty Secyga] z Bychawki) z [Marcin Koza] na gospodzie [Zoruch]; 2) 11 VII 1725 (Feria 4ta ante Festum S. Margarethae): wyrok w sprawie [Jakub Bagaż] przeciw pasierbicy [Szymonowa Madeyczykowa] o wyzwiska (nakaz przeprosin przy sądzie pod vadium 3 dni więzienia i 2 grzywien); 3) 16 VII 1725 (Feria 2da post Festum S. Margarethae): powtórna intromisja wdowy [Anna Macałowa] na ogród Gabrysiowski z woli pana ekonoma, przeprowadzona przez [Jakub Zysk], [Antoni Mrozowski] i [Kazimierz Chmurowicz].",
        "transkrypcja": (
            "2dus Testis Stanisław Wypyszek [Wypyszek] tacto pectore similia recognovit.\n"
            "3tius Testis Sobestyan Augustyn [Augustyn] z Zakrzowka tacto pectore hac formalia recognovit: iż ia obaczywszy się z Maryanem Ciołkiem [Ciołek] przywitaliśmy się po tym obaczył Maryan Ciołek Walka Secygę [Secyga] ze wsi Bychawki ktory mu winien był złoty y upominał się mu po tym Secyga rzekł poźmy na gospodę to ci oddam co będę miał y kupił kwartę gorzałki tylko cośmy wleźli do Zorucha [Zoruch] ten człowiek nie miał tak wiele pieniędzy żeby był ten złoty oddał przyszedł Marcin Koza [Marcin Koza] pamiętasz ty Ciołku coś zemną za krew dla siebie rozlewał Ciołek się wymawiał y prosił się mu mówiąc żem ci nic nie winien a Koza Marcin dał razy kilka pięścią w głowę y w gębę skoro to nas kilka rozbroniliśmy y prawie Ciołka z drzwi otał mu za tarkę porwawszy y na mnie się porwał y mnie chciał bić com ia do niego rzekł słyszę za ci stoig nieciekawy ale iak mnie uderzysz to będzie wielki hałas.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Margarethae Proxima 1725 Ano [11 VII 1725].\n"
            "W sprawie y Akcyi między Uciwym Jakubem Bagazym [Bagaż] Aktorem a Pozwaną Uciwą Szymonową Madeyczykową [Madeyczykowa] pasierbicą Aktora oto ratione nayścia domu y zbesztania Aktora słowami nieuczciwemi. Sąd Ninieyszy sprawy między stronami nakazuie aby pozwana a pasierbica Aktora publice przy sądzie przeprosiła. Vadia napotym gdyby miała pozwana oyczyma gniewać albo takiemi słowy nieuczciwemi naruszyć ma chodzić więzienia trzy dni siedzieć y grzywien dwie stronie y sądowi po połowie.\n\n"
            "Actum Coram Officio Composito Feria 2da post Festum Sanctae Margarethae Proxima 1725 Ano [16 VII 1725].\n"
            "Intromissia Uciwey Anny Macałowey Wdowy [Macałowa] ktora z swego rozkazania pokazawszy swe prawa W. Imci Panu Ekonomowi na Ogrod nazwany Gabrysiowski powtórną intromissyą oną mała według woli W. Imci Pana Ekonoma iednakże z rzędem iey na ktorą intromissyą według prawa pomienioną byli Sław. Jakub Zysko [Zysk] Antoni Mrozowski [Mrozowski] Kaz. Chmurowicz [Chmurowicz] y innych tak wiele."
        ),
        "uwagi": "Paginacja 191 u góry i u dołu. Wzmianki o Zakrzówku i Bychawce w zeznaniach z gospody Zorucha.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 388,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 191v",
        "data_rok": "1725",
        "data_szczegolowa": "17 VII – 20 VII 1725",
        "kategoria": "Obdukcje i kontrakty majątkowe",
        "osoby_i_podmioty": "Matyjasz Maruszczyk [Maruszczyk]; Stanisław Bzdzik [Bzdzik]; Matyjasz Koszykowicz [Koszykowicz]; Jan Barankowicz [Barankowicz]; Adam Wilczyński [Wilczyński]; Andrzej Sadowski [Sadowski]",
        "kwoty_podatki": "zł 17; zł 25; zł 6 gr 15",
        "opis_pozycji": "Cztery wpisy z 17–20 VII 1725 r.: 1) obdukcja pobitego chłopca [Matyjasz Maruszczyk] (rany nad jagodą, na prawej ręce, pod łokciem i na plecach) z obwinieniem młynarza podmiejskiego [Stanisław Bzdzik]; 2) 17 VII 1725 (Feria 3tia ante Festum S. Mariae Magdalenae): wyrok w sprawie [Matyjasz Koszykowicz] przeciw sław. [Jan Barankowicz] z małżonką o kontrakt na chałupę, chlewek i ogród (nakaz przysięgi na wydanie zł 17 za chałupę i zł 25 za ogród oraz zwrot długu zł 6 gr 15); 3) 20 VII 1725 (Feria 6ta ante Festum S. Mariae Magdalenae): dopuszczenie przysięgi na krucyfiks przez [Jan Barankowicz] z małżonką w sprawie [Matyjasz Koszykowicz].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Obductio Chłopca Uciwego Matyasza Maruszczyka [Maruszczyk] ktory z małżonką swą przyszedłszy y z chłopcem pobitym ktory chłopiec takowe razy naprzod na prawym pokazał nad jagodą raz sini browy z wierzch nią sinia y zasiniałą dużo zapuchły na ręce prawey pokazał ten chłopczyk dwa razy sinie ieden raz na łokciu przy pięści dużo sine y krwią zaszły drugi raz za łokciem niedaleko ramienia wszerz y wzdłuż sini y krwawy y na plecach usłuchane że przy mnie iego uderzył go któremu pobiciu daie winę Stanisławowi Bzdzikowi Młynarzowi podmieyskiemu [Bzdzik] na co swiadectwo maią co ludzie widzieli.\n\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum Sanctae Mariae Magdalenae Proxima 1725 Ano [17 VII 1725].\n"
            "W sprawie y Akcyi między Uciwym Matyaszem Koszykowiczem [Koszykowicz] Aktorem a Pozwanym Sław. Janem Barankowiczem [Barankowicz] y Małżonką iego oto ratione kontraktu uczynionego między niemi z chałupą y ogrodem gdzie Aktor astatkiem czasu przy rzemie targu Aktor nie był y nie wiedział o nim. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany z małżonką da Bog w przyszły Piątek in hanc juramenti rotham iako wydali za chałupę Koszykowiczową nieboszczyka zł 17 za ogród pusty bez stodoły y płotow zł Nro 25, chlewek ktory był pod skarpą a nie wchodził w kontrakt ten chlewek otaxowany ma być y według taxy oddać maią pozwani Aktorowi po wykonaney przysiędze pozwanych wolne prawo czyni Aktorowi in quantum by chciał odkupić słodownią wiey pozwanych reparacyą stodoły zaś iako swą własną aby pozwani zabrali z gruntu Aktora dług zaś ktory sami pozwani przyznali złotych Nro 6 gr 15 aby pozwani oddali Aktorowi od dnia dzisieyszego za tydzień. Sub Eodem Actu.\n\n"
            "Actum Coram Officio Composito Feria 6ta ante Festum Sanctae Mariae Magdalenae Proxima 1725 Ano [20 VII 1725].\n"
            "Przed tymże Urzędem według dekretu do przysięgi stanąwszy Sław. Jan Barankowicz [Barankowicz] y z Małżonką swoią ktorym Urząd kazał uklęknąć co oni poklęknąwszy na krucyfix iusz palce..."
        ),
        "uwagi": "Dokończenie aktu przysięgi Jana Barankowicza i apelacji Matyjasza Koszykowicza przechodzi na fol. 192r (skan #389).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 389,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 192r (pag. 192)",
        "data_rok": "1725",
        "data_szczegolowa": "20 VII – 30 VII 1725",
        "kategoria": "Apelacje, wizje szkód i nieruchomości",
        "osoby_i_podmioty": "Matyjasz Koszykowicz [Koszykowicz]; Jan Barankowicz [Barankowicz]; Bartosz Rymarczyk [Rymarczyk]; Benedykt Strzałkowski [Strzałkowski]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Stanisław Relianek [Relianek]; Jan Kagan [Jan Kagan]; Jędrzejowa Bogacina [Bogacina]; Maryanna Nowakowa [Nowakowa]",
        "kwoty_podatki": "zł 10; zł 20",
        "opis_pozycji": "Cztery wpisy z 20–30 VII 1725 r.: 1) apelacja [Matyjasz Koszykowicz] do ekonoma oraz manifestacja [Jan Barankowicz] o gotowości do przysięgi; 2) 27 VII 1725 (Feria 6ta post Festum S. Annae): wizja szkód wyrządzonych krowami żydowskimi w dobrach [Bartosz Rymarczyk] (24 snopy żyta), [Benedykt Strzałkowski] (30 snopów owsa) i pokrzywnickiego (20 snopów owsa) przez ławników [Wojciech Tokarz] i [Jakub Zysk]; 3) 30 VII 1725: dylacja dla [Stanisław Relianek] przeciw przedmieszczanom z Piasków o szkodę w pszenicy (kopa pszenicy); 4) początek sprzedaży ogródka i łąki kowalikowskiej na Piaskach przez sukcesorów (z wypłatą zł 10 dla [Jędrzejowa Bogacina] i przekazaniem [Jan Kagan] oraz [Maryanna Nowakowa] za zł 20).",
        "transkrypcja": (
            "...swe położywszy Uciwy Matyasz Koszykowicz [Koszykowicz] prosił o appellacyą do W. Imci Pana Ekonoma przysięgi onym nie dał mówiąc że mi z przysięgi nic nie przyjdzie. Powstawszy Sław. Jan Barankowicz [Barankowicz] y z Małżonką swą manifestuią się iako chcieli przysiąc na zł Nro 17 skoro my blisko koszykowicze wypuścili.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sanctae Annae Proxima 1725 Ano [27 VII 1725].\n"
            "Visia szkody Uciwych Bartosza Rymarczyka [Rymarczyk] Benedykta Strzałkowskiego [Strzałkowski] Woyciecha Pokornego krowami żydowskiemi poczynioney ktorą szkodę uważali dwach ławnikow z Urzędu deputowanych Woyciech Tokarz [Tokarz] Jakub Zysko [Zysk] naprzod w owsie Bartoszowi Rymarczykowi [Rymarczyk] żyta snopow Nro 24, Strzałkowskiemu [Strzałkowski] owsa snopow Nro 30, Pokornemu snopow Nro 20 owsa.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta Proxima 1725 [30 VII 1725].\n"
            "W sprawie y Akcyi między Uciwym Stan. Reliankiem [Relianek] Aktorem a Pozwanemi Przedmieszczanami z Piasku ratione szkody w pszenicy ktorą szkodę czynią Piasczanie że my iey nie czynili ale tak mówią że ią z krowami tę szkodę z pasterzami uczyniły nasze dzieci w ktorey szkodzie daie się dylacyi do poniedziałku blisko przyszłego aby się o dokumenta z obu stron starały z pastuchami y pszenicy ktorey uznali kopę za ktorą kopę pszenicy złotych 6 pod temi terminami. Sub Eodem Actu.\n\n"
            "Według rady Urzędowey y przyiacioł wezwanych z obudwu stron Ogrodka y Łąki nazwanych Kowalikowskich leżących na Przedmieściu Piasku między miedzami z iedney strony Łuk. Sękowskiego łąki z drugiey strony U. Antoniego Jayczyka ktory to ogrodek y łąkę wyżey wyrażone osoby szacowali złotych Nro 20 po niemalym się naradzeniu przy tym tak na niemalego po niemalym się naradzeniu..."
        ),
        "uwagi": "Paginacja 192 u góry i u dołu. Dokończenie sprzedaży i kwitacji po Kowaliku przechodzi na fol. 192v (skan #390).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 390,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 192v",
        "data_rok": "1725",
        "data_szczegolowa": "30 VII 1725",
        "kategoria": "Spadki i inkwizycje",
        "osoby_i_podmioty": "Jan Kagan [Jan Kagan]; Jędrzejowa Bogacina [Bogacina]; Maryanna Nowakowa [Nowakowa]; Andrzej Peronek [Peronek]; Jan Kędziora [Kędziora]; Wojciech Kawka [Kawka]; Mikołaj Koza [Koza]; Stanisław Relianek [Relianek]",
        "kwoty_podatki": "zł 10",
        "opis_pozycji": "Dwa wpisy z 30 VII 1725 r. (Feria 2da post S. Annae): 1) dokończenie aktu spadkowego [Jan Kagan], [Jędrzejowa Bogacina] i [Maryanna Nowakowa] (kwitacja przed urzędem po oddaniu zł 10); 2) inkwizycja z instancji [Andrzej Peronek] — [Jan Kędziora] i [Mikołaj Koza] zeznają o kłótni [Andrzej Peronek] z [Wojciech Kawka] w sprawie brony zabranej ze stodoły, słomy i żelaza od pługa pana Gładkowskiego; 3) początek zeznania w sprawie zaginionej krowy [Stanisław Relianek].",
        "transkrypcja": (
            "...przy Urzędzie oddaiąc U. Jan Kagan [Jan Kagan] Uciwey Jędrzejowey Bogaciney [Bogacina] zł Nro 10 siostrze matki nieboszczki iego z ktorych U. Jędrzejowa Bogacina [Bogacina] U. Jana Kagana [Jan Kagan] y Maryannę Nowakową [Nowakowa] y ich sukcessorow kwituie teraz y napotym będący ktorą grunty na wieczność używać dać murować y na swoy pożytek obrócić tak oni sami tak ich sukcessorowie.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Sanctae Annae Prox. 1725 Ano [30 VII 1725].\n"
            "Na instancyą Uciwego Andrzeia Peronka [Peronek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Jan Kędziora [Kędziora] tacto pectore hac formalia recognovit: iż ia przyszedłszy radła pożyczać do Woyciecha Kawki [Kawka] a Mikołay Koza [Koza] przyszedł także wraz ze mną pożyczać brony tom słyszał że Woyciech Kawka [Kawka] mówił do Peronka na co ty mnie wczora bronę brał z stodoły bez opowiedzi moiey na co mi stodołę zruinował Peronek tak mówił odday mi żarna ktorego żarna nigdy mnie chciałaś się stać y to Peronek mówił do Kawki coś ty się wiczy w moiey stodole przechowywał y słomę mi nieraz za mego chowania sy u mnie ginęła a tobie nic nie zginęło to w stodole chociaż wziąłem brony Kawka się gniewał strony słomy co mu mówił że w iego stodole rami ginęła rzekł Peronkowi a coś ty ukradł Panu Starowskiemu żelaza na coś się oświadczył.\n"
            "2dus Testis Pracowity Mikołay Koza [Koza] tacto pectore similia recognovit.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą U. Stanisława Relianka [Relianek] U. Szymonowa Majerczykowa tacto pectore recognovit: iż ia szukając krowy swey y z ią goryczka zaprowadził zaiąwszy od Michałka do Słowika y z tamtąd był uwiązał w ten czas zginęła była Ciołka Woytka Jadzyka ale się zaraz znalazła y iam w polu dała bo nie..."
        ),
        "uwagi": "Ostatnie zdanie zeznania o pszenicy i krowie przechodzi na fol. 193r (skan #391).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 391,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 193r (pag. 193)",
        "data_rok": "1725",
        "data_szczegolowa": "30 VII – 1 VIII 1725",
        "kategoria": "Obdukcje, inkwizycje i wyroki",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Janowa Kępina [Kępina]; Maryna Kamykowska [Kamykowska]; Andrzej Peronek [Peronek]; Jakub Trojczak [Trojczak]; Starowski [Starowski]; Stanisław Biegaj [Biegaj]; Wojciech Kawka [Kawka]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 30 VII – 1 VIII 1725 r.: 1) dokończenie zeznania o szukaniu bydła w szkodzie (wzmianka o [Janowa Kępina]); 2) obdukcja ciężkich ran [Maryna Kamykowska] (dwa razy na lewej ręce, prawa noga sina od kolana aż do pasa, podbite oko); 3) trzeci świadek [Jakub Trojczak] w sprawie [Andrzej Peronek] (o oraniu pługiem i kłótni ze szlachcicem [Starowski], przy udziale [Stanisław Biegaj]); 4) 1 VIII 1725 (Feria 4ta ipso Festo S. Petri ad Vincula): wyrok w sprawie [Andrzej Peronek] przeciw [Wojciech Kawka] o zarzut kradzieży pługa panu [Starowski] — nakaz przysięgi oczyszczającej przez powoda w piątek najbliższy.",
        "transkrypcja": (
            "...anim słyszałam żeby pszenica popasiona była tylko się pobłażapała pytała y Janowey Kępiny [Kępina] byłam także y pytała iey pasterki co więcej bydła na ten czas nie zginęło było tylko to dwoie.\n\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem Frontem Falym stanąwszy iako strona żałuje się o pobicie Maryna Kamykowska [Kamykowska] ktora takowe rany pokazała: naprzod w ręce prawey razow dwa sinich krwią zaszłych na łokciu drugi raz od łokcia uderzony aż do samey pięści na drugiey ręce także razow dwa pokazane sinich y krwią zaszłych noga prawa nad kolanem od kolana począwszy aż do pasowi wszystka sinia y krwią zaszła oko lewe podbite.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Uciwego Andrzeia Peronka [Peronek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "3tius Testis Uciwy Jakub Troyczak [Trojczak] sub juramento hac formalia recognovit: iż ia orałem pługiem swym własnym Peronkowi na siewce widząc iż inszym pługi porobił Pan Starowski [Starowski] przyiachawszy do mnie mówił mi day pług za co ia mam dawać kiedy moy własny nie chcąc sobie nieprzyjaciela mieć pługu Pan Starowski rozgniewawszy się uderzył mnie kilka razy kanczukiem y przy tym był Stan. Biegay [Biegaj].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ipso Festo Sancti Petri ad Vincula Pro. 1725 Ano [1 VIII 1725].\n"
            "W sprawie y Akcyi między Uciwym Andrzeiem Peronkiem [Peronek] Aktorem a Pozwanym Uciwym Woyciechem Kawką [Kawka] oto ratione zadania Aktorowi iż ukradł pług Jmci Panu Starowskiemu [Starowski]. Lubo pozwany o tym się podparł sąd uważając aby Aktor nie miał czasu ale aby się odprzysiągł da Bog w piątek przyszły iako się nic podobnego na niego nie pokazało w inkwizycyi."
        ),
        "uwagi": "Paginacja 193 u góry i u dołu. Pierwszy wiersz kolejnego dekretu na odwrocie karty (skan #392).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 392,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 193v",
        "data_rok": "1725",
        "data_szczegolowa": "1 VIII – 20 VIII 1725",
        "kategoria": "Spory cywilne, protestacje i obdukcje",
        "osoby_i_podmioty": "Marcin Kępa [Kępa]; Antoni Nowacki [Nowacki]; Tomasz Cetla [Cetla]; Józef Zdyb [Zdyb]; Wojciech Dubay [Dubay]; Szymon Wiatrek [Wiatr]; Adam Płownik [Płownik]; Laybuś Szmulowicz [Laybuś Szmulowicz]; Marek [Marek]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 1–20 VIII 1725 r.: 1) wyrok w sprawie [Marcin Kępa] z małżonką przeciw [Antoni Nowacki] z małżonką o obłamanie drzewa gruszkowego (nakaz przysięgi w piątek, że z gałęzi spadły, a nie zostały umyślnie połamane); 2) 13 VIII 1725 (Feria 2da ante Festum Assumptionis B.M.V.): protestacja [Tomasz Cetla] przeciw [Józef Zdyb] z małżonką o szkodę dwóch snopów pszenicy i zabicie czterech gęsi (z taksacją przez [Wojciech Dubay], [Szymon Wiatrek] i [Adam Płownik]); 3) 20 VIII 1725 (Feria 2da ante Festum S. Bartholomaei): obdukcja ran niewiernego [Laybuś Szmulowicz] (obywatela kraśnickiego) i zięcia jego [Marek] (rana na tyle głowy od kija, dwa przecięte palce prawej ręki, spuchnięta lewa ręka i łopatka).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Marcinem Kępą [Kępa] y Małżonką iego Aktorami a Pozwanym Uciwym Antonim Nowackim [Nowacki] y Małżonką iego oto ratione drzewa gruszkowego popsowania y gruszek zbierania iako Aktorowie prezentowali przed sądem lubo Aktorowie o gruszki nie mówią ale o zepsowanie gruszek. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby pozwani da Bog w przyszły piątek przysięgli iako nie winni żeby z gałęzi strącali y oni ich sami nie łamali albo kijmi nie tłukli.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Assumptionis B.M.V. Proxima 1725 [13 VIII 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Tomasz Cetla [Cetla] solennie się protestował przeciw Uciwemu Jozefowi Zdybiowi [Zdyb] y Małżonce iego iż oni nie maiąc szkody więcey w pszenicy tylko na dwa snopki w którey szkodzie zabili gęsi protestantowi czworo drugiemu troygu skrzydła y nogi poutrącali ktorą szkodę protestant z ludźmi obwiódł y Uciwymi Woyciechem Dubayem [Dubay] Szymonem Wiatrem [Wiatr] Adamem Płownikiem [Płownik] ktorzy szkodę uznali snopow dwa.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Bartholomaei Ap. Proxima 1725 Ano [20 VIII 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Laybuś Szmulowicz [Laybuś Szmulowicz] Obywatel y Mieszczanin z zięciem swoim Markiem [Marek] żądali od Urzędu aby obejrzeli razy y zapisane były ktorzy pod przysięgą na Urząd swoy takowe widzieli razy na tyle głowy raz w ktory raz flajtruk wlazł na pułczłonka na dwoch palcach u prawey ręki dwa razy przecięte u pułczłonka y ręka po sam staw napuchła na teyże ręce począwszy od łokcia aż po oboiey stronie sinia y krwią zaszła lewa ręka y łopatka lewa sina napuchła y krwią zaszła lewa ręka od stawu do palcow napuchła y krwią zaszła."
        ),
        "uwagi": "Szczegółowa obdukcja chirurgiczna ciężkich ran (z określeniem opatrunku 'flajtruk' / flejtuch w ranie głowy) Laybusia Szmulowicza i Marka.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 393,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 194r (pag. 194)",
        "data_rok": "1725",
        "data_szczegolowa": "20 VIII – 22 VIII 1725",
        "kategoria": "Obdukcje i protestacje",
        "osoby_i_podmioty": "Antoni Nowacki [Nowacki]; Kazimierz Bzdzik [Bzdzik]; Jan Janicki [Janicki]; Michał Grządka [Grządka]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Andrzej Sadowski [Sadowski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 20–22 VIII 1725 r.: 1) obdukcja ran [Antoni Nowacki] (podbite prawe oko, zdarły nos i podrapane gardło) zadanych przez [Kazimierz Bzdzik]; 2) 22 VIII 1725 (Feria 4ta ante Festum S. Bartholomaei): dylacja w sprawie szlachetnego [Jan Janicki] z panią przeciw [Michał Grządka] o pobicie córki powodów w polu podczas żniw tatarki; 3) protestacja [Jan Janicki] przeciw żonie [Michał Grządka] o obelgę rzucaną przed urzędem, jakoby jego córka zabrała konopie z jej konopiska; 4) rekwizycja [Jan Janicki] o delegację urzędową ([Wojciech Tokarz], [Jakub Zysk], [Andrzej Sadowski]) do obdukcji ran córki na obu nogach ('od siedzenia aż do samych przegubów kolanowych') i prawej ręce.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Obductio Uciwego Antoniego Nowackiego [Nowacki] ktory takowe pokazał razy oko podbite prawe y krwią zaszłe przy tymże oku nos zdarty y pokrwawiony gardło w dwoch mieyscach podrapane ktorym pobiciem daie winę Kazimierzowi Bzdzikowi [Bzdzik].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sancti Bartholomaei Pro. 1725 Ano [22 VIII 1725].\n"
            "W sprawie y Akcyi między Szlachetnie Urodzonym Panem Janickim [Janicki] y Panią Jego Aktorami a Pozwanym Uciwym Michałem Grządką [Grządka] oto ratione pobicia po dwa razy corki Aktorow przeszłego roku y teraznieyszego w tym się daie dylacyi stronom obiema do poniedziałku blisko przyszłego aby Aktorowie stawili swiadectwo iako przeszłego roku nie pasła bydła ale w domu była pozwany zaś aby swiadectwo postawił iako miał szkody na pułtory kopy w tatarce przeszłego roku y teraznieyszego roku iako Aktorow corka pożaymowała bydła inszym sąsiadom a pastuchow do domu nazad powracała przez co ma pozwany szkodę w owsie y w tatarce ktorą szkodę aby pozwany obwiódł mężami urzędowemi. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem solennie się protestowali Pan Janicki [Janicki] y z Panią swą przeciw Michałowej Grządkowey [Grządka] Matronie iż ona publice przy Urzędzie zadała Aktorom że za iey córkami chłopi biegaią.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Bartholomaei 1725 Ano [20 VIII 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzony Pan Jan Janicki [Janicki] z Panią swą żądali od Urzędu aby Urząd deputował na oglądanie razow corki ich Urząd deputował z siebie Woyciecha Tokarza [Tokarz] Jakuba Zyska [Zysk] Ławnikow Andrzeia Sadowskiego [Sadowski] Pisarza ktorzy pod przysięgą na Urząd swoy takowe widzieli razy: nogi obiedwie alias tylnych stron od siedzenia aż do samych przegięcia kolanach po obydwu stronach y między łydami sine zapuchłe y krwią zaszłe na ręce prawey razow dwa sinich y krwią zaszłych..."
        ),
        "uwagi": "Paginacja 194 u góry i u dołu. Dokończenie obdukcji córki pana Janickiego na fol. 194v (skan #394).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 394,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 194v",
        "data_rok": "1725",
        "data_szczegolowa": "27 VIII – 31 VIII 1725",
        "kategoria": "Pojednania, protestacje i przysięgi",
        "osoby_i_podmioty": "Michał Grządka [Grządka]; Jan Janicki [Janicki]; Jakub Zysk [Zysk]; Andrzej Pełka [Pełka]; Józef Jeżowski [Jeżowski]; Tomasz Tyrawski [Tyrawski]; Agnieszka Kotlarzowa [Kotlarzowa]",
        "kwoty_podatki": "grzywien 30; zł 9",
        "opis_pozycji": "Cztery wpisy z 27–31 VIII 1725 r.: 1) dokończenie obdukcji córki [Jan Janicki] przeciw [Michał Grządka]; 2) 27 VIII 1725 (Feria 2da post Festum S. Bartholomaei): komplanacja między szlachetnym [Jan Janicki] z małżonką a [Michał Grządka] w obecności sław. [Jakub Zysk] i [Andrzej Pełka] (przeproszenie państwa Janickich i vadium 30 grzywien oraz 3 niedziele więzienia); 3) protestacja szlachetnego [Józef Jeżowski] przeciw [Tomasz Tyrawski] o uderzenie miotłą/kijem w nocy (z okazaniem pokrwawionego żupana białego); 4) 31 VIII 1725 (Feria 6ta post Festum S. Augustini): przysięga [Agnieszka Kotlarzowa] w sprawie zł 9 (że jej nie wzięła ani nie ukradła), oraz manifestacja [Józef Jeżowski] przeciw [Tomasz Tyrawski] o zniknięcie pieniędzy.",
        "transkrypcja": (
            "...na siedzeniu razow dwa także sinich y krwią zaszłych temu pobiciu daie winę Uciwemu Michałowi Grządce [Grządka] ktorego pobicia Urząd dużo zastał słabą y w gorączce aż z boiąźni zastali.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum Sancti Bartholomaei Proxima 1725 Ano [27 VIII 1725].\n"
            "Między Szlachetnie Urodzonym P. Janem Janickim [Janicki] y Panią iego y Uciwym Michałem Grządką [Grządka] stała się komplanacya na ktorey komplanacyi byli od przyjaciół Sław. Jakub Zysko [Zysk] y Uci. Andrzey Pełka [Pełka] przy ktorych mężach przeprosił Uciwy Michał Grządka [Grządka] Państwo Janickie. Vadia napotym założyli na Uciwego Michała Grządkę grzywien Nro 30 y więzienia 3 niedziel gdyby albo słowami albo naruszył Państwa Janickich albo iakiey kolwiek skargi wznawiał. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzony Pan Jozef Jeżowski [Jeżowski] solennie się protestował przeciw Uciwemu Tomaszowi Tyrawskiemu [Tyrawski] iż on protestanta miotłą srogiem uderzył kilka razy y nie mieścika także uderzył kilkanaście razy z ktorego pobicia takowe razy tenże szlachcic pokazał razy: oko lewe podbite y krwią zaszłe na żupanie białym na pół łokcia krwi było kilkanaście kropel.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Augustini 1725 Ano [31 VIII 1725].\n"
            "Według czasu determinowanego na dzień według Aktorstwa swego przysięgła Uciwa Agnieszka Kotlarzowa [Kotlarzowa] o zł 9 z ktorych pieniędzy wolna iest iako ich nie brała ani ukradła czyli też synom swoim którzy ich ukradli.\n"
            "Sub Eodem Actu.\n"
            "Szlachetnie Urodzony Pan Jozef Jeżowski [Jeżowski] manifestował się przeciw Uciwemu Tomaszowi Tyrawskiemu [Tyrawski] iż dla niego te pieniądze zginęły."
        ),
        "uwagi": "Ugoda państwa Janickich z Michałem Grządką oraz protestacja szlachcica Józefa Jeżowskiego z białym zakrwawionym żupanem.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 395,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 195r (pag. 195)",
        "data_rok": "1725",
        "data_szczegolowa": "31 VIII – 5 IX 1725",
        "kategoria": "Wyroki, wizje szkód i protestacje",
        "osoby_i_podmioty": "Adam Tokarczyk [Tokarczyk]; Kazimierz Tokarczyk [Tokarczyk]; Matyjasz Cwoka [Cwoka]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Starowski [Starowski]; Andrzej Peronek [Peronek]; Mikołaj Szymko [Szymko]",
        "kwoty_podatki": "grzywien 6",
        "opis_pozycji": "Trzy wpisy z przełomu sierpnia i września 1725 r.: 1) wyrok w sprawie [Adam Tokarczyk] przeciw [Kazimierz Tokarczyk] z małżonką o poswar rodzinny — powód ma siedzieć 2 dni w więzieniu (gdyż sam wszczął kłótnię w domu gospodarza), a żona pozwanego 1 dzień za słowa nieuczciwe, z przeprosinami i vadium 6 grzywien; 2) 5 IX 1725 (Feria 4ta ante Festum Nativitatis B.M.V.): wizja szkody w tatarce [Matyjasz Cwoka] (3 snopy) przez ławników [Wojciech Tokarz] i [Jakub Zysk], gdzie pan [Starowski] postrzelił Cwoce wołu w prawą nogę aż w kulawiznę; 3) protestacja [Andrzej Peronek] przeciw [Mikołaj Szymko] o pobicie przy miodzie w gębę i targanie za czuprynę (zranione dwa palce na prawej ręce).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Adamem Tokarczykiem [Tokarczyk] Aktorem a Pozwanym U. Kazimierzem Tokarczykiem [Tokarczyk] y Małżonką iego oto ratione poswaru między sobą o teyże. Sąd Ninieyszy sprawy przesłuchawszy między stronami nakazuie aby Aktor z ktorego się poswar stanął że będąc sobie gospodarzem na cudze łóżko zaszedł lubo nie urwał ale uważając mógł by był pobić gdyby go nie obroniono za to ma więzienia dwa dni siedzieć pozwanego zaś małżonka ponieważ widziała Aktora że nie zaszedł z wolnego ale niemal za pasa wlazł na piec to go mogła opowiedzieć albo człowiekiem choć że ani bezczać słowy nieuczciwemi ona ma siedzieć dzień ieden ktory więzieniu ma iey zayść teraz zaraz po wyjściu zaś z więzienia aby się przy godnych ludziach przeprosiła. Vadia napotym ktora by strona stronie okazyą dała ta strona ma dać grzywien 6 y więzienia tydzień siedzieć.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Nativitatis B.M.V. 1725 [5 IX 1725].\n"
            "Visia szkody Uciwego Matyasza Cwoki [Cwoka] ktory wywodził z Urzędu deputowanych dwoch mężow Sław. Woyciecha Tokarza [Tokarz] Jakuba Zyska [Zysk] Ławnikow do tatarki Pana Starowskiego [Starowski] w ktorey temuż Maty. Cwoce postrzelił P. Starowski wołu w nogę żadną prawą w ktorey nodze kula się została ciż wyżey wyrażeni mężowie pod przysięgą na Urząd swoy uznali szkody w tatarce snopow trzy.\n\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Andrzey Peronek [Peronek] solennie się protestował przeciw Mikołaiowi Szymkowi [Szymko] iż on protestanta zaprosiwszy na miod w gębę kilka razy dał protestantowi y za czuprynę targał y za nos swego bił dając protestantowi na co ma protestant świadectwo y rany ma dwa ieden na prawym palcu mały opuchły y krwią zaszły tenże raz siny y krwią zaszły."
        ),
        "uwagi": "Paginacja 195 u góry i u dołu. Postrzelenie wołu w szkodzie w tatarce przez pana Starowskiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 396,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 195v",
        "data_rok": "1725",
        "data_szczegolowa": "5 IX – 17 IX 1725",
        "kategoria": "Taksacje, protestacje i wizje szkód",
        "osoby_i_podmioty": "Adam Wilczyński [Wilczyński]; Szymon Stankiewicz [Szymon Stankiewicz]; Benedykt Strzałkowski [Strzałkowski]; Eliasz Pinkwasiewicz [Eliasz Pinkwasiewicz]; Jakub Trojczak [Trojczak]; Mikołaj Szymko [Szymko]; Mikołaj Przypad [Przypad]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Rotmistrz [Rotmistrz]; Moszek Szmulowicz [Moszek Szmulowicz]; Linowski [Linowski]; Paweł Wiatr [Wiatr]",
        "kwoty_podatki": "zł 15",
        "opis_pozycji": "Cztery wpisy z 5–17 IX 1725 r.: 1) taksacja konia zastawionego za zł 15 u [Eliasz Pinkwasiewicz] przez [Benedykt Strzałkowski] (otaksowany w obecności burmistrzów [Adam Wilczyński] i [Szymon Stankiewicz]); 2) 5 IX 1725: protestacja [Jakub Trojczak] przeciw [Mikołaj Szymko] o nasłanie chłopa z Stróży z kijem do bicia (bity również przez Szymka i dwóch innych, dwa bolesne sińce na lewym boku); 3) 10 IX 1725 (Feria 2da ante Festum S. Crucis): wizja szkód w owsie pracowitego [Mikołaj Przypad] (2 kopy i 2 ćwierci) przez [Wojciech Tokarz] i [Jakub Zysk], z winą koni [Rotmistrz]; 4) 17 IX 1725 (Feria 2da ante Festum S. Matthaei): początek protestacji niewiernego [Moszek Szmulowicz], arendarza z części [Linowski], przeciw [Paweł Wiatr] i jego żonie.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Taxa konia kasztanowatego z chudzonego w przeszłym roku na grzbiecie od tegoż y sprowanego na prawey stronie na łopatce prawey dużo zepsowany na zadniey prawey nodze na pęcinie blacha na zadniey stronie okazywali Sław. Adam Wilczynski [Wilczyński] Szymon Stankiewicz [Szymon Stankiewicz] Burmistrzowie Uciwi Benedykt Strzałkowski [Strzałkowski] ktory zł 15 tego konia dał szacować Niewiernemu Eliaszowi Pinkwasiewiczowi [Eliasz Pinkwasiewicz] łubik.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Nativitatis B.M.V. Proxima 1725 [5 IX 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Jakub Troyczak [Trojczak] solennie się protestował przeciw Mikołaiowi Szymkowi [Szymko] iż on protestanta za mieyskim chłopem ze Stroży kazał bić przyniósłszy kijem naprzod w głowę chłop uderzył aż protestant w błoto upadł upadłszy w błoto przybiegszy Mikołay Szymek [Szymko] wotocie bili od ktorego bicia takowe pokazał razy zapuchłe y krwią zaszłe bok lewy dużo siny y krwią zaszły przez co protestant ma omieszkanie w robocie gdyż nie może nic robić y w mieście dał protestantowi w gębę z razy więcey gdyż protestant nie pamięta ale ztąd ma swiadkow.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Crucis 1725 Ano [10 IX 1725].\n"
            "Visia szkody w owsie Pracowitego Mikołaia Przypada [Przypad] tenże wyżey wyrażony prosił Urzędu aby Urząd deputował na oglądanie szkody iego na ktorą visią Urząd deputował Sław. Woy. Tokarza [Tokarz] Jakuba Zyska [Zysk] Ławnikow którzy pod przysięgą na Urząd swoy uznali szkody w owsie kop dwie z kwarty kopy pomiarkowali ze dwoch kop korcy Nro 9 ktorey szkodzie daie winę Aktor koniom Jmci Pana Rotmistrza [Rotmistrz] na ten czas stojącym na soli Ruskiey.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Matthaei Apostoli 1725 Ano [17 IX 1725].\n"
            "Przed tymże Urzędem personaliter stanąwszy Moszek Szmulowicz [Moszek Szmulowicz] Arendarz z części Jmci Pana Linowskiego [Linowski] z wielkim żalem protestował się przeciw Uciwym Stanisławowi..."
        ),
        "uwagi": "Wzmianka o postojach koni pana Rotmistrza na 'soli Ruskiey' (szlak handlowy soli ruskiej). Protestacja arendarza Moszka Szmulowicza przechodzi na fol. 196r (skan #397).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 397,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 196r (pag. 196)",
        "data_rok": "1725",
        "data_szczegolowa": "17 IX – 15 X 1725",
        "kategoria": "Protestacje, spory i obdukcje",
        "osoby_i_podmioty": "Moszek Szmulowicz [Moszek Szmulowicz]; Paweł Wiatr [Wiatr]; Matyjasz Koszykowicz [Koszykowicz]; Antoniowa Wdowa [Antoniowa Wdowa]; Kazimierz Stachowicz [Stachowicz]; Andrzej Wiśniowski [Wiśniowski]",
        "kwoty_podatki": "4 czerwone złote; 4 talary bite; zł 15",
        "opis_pozycji": "Trzy wpisy z września–października 1725 r.: 1) dokończenie protestacji arendarza [Moszek Szmulowicz] przeciw bratu i [Paweł Wiatr] (napaść na Żydów i Żydówki z zrabowaniem 4 czerwonych złotych, 4 talarów bitych i szelągami zł 15, przy wielu świadkach z przedmieścia); 2) 26 IX 1725 (Feria 4ta post Festum S. Francisci Confessoris): dylacja w sprawie [Matyjasz Koszykowicz] przeciw [Antoniowa Wdowa] i córce jej o przyrzeczone zł 15 lub krowę na ożenek; 3) 15 X 1725 (Feria 2da ante Festum S. Hedvigis): obdukcja ran [Kazimierz Stachowicz] (rozbity nos od chłystka, zdarty żupan na ramieniu i pęcherz na ręce od żelaza) z obwinieniem szlachetnego [Andrzej Wiśniowski].",
        "transkrypcja": (
            "...bratu y Pawłowi Wiatrowi [Wiatr] z żony protestanta y innych z niemi Żydow y Żydowek a do tego żadney okazyi takową violencyą uczynili że zastąpiwszy takowe protestantowi razy zadali naprzod na lewym oku tym zięcia oko podbił bok prawy także od łokcia dużo zapuchły łopatki obiedwie sinie y krwią zaszłe przy ręce lewey protestantowi zginęło pieniędzy czerwonych złotych trzy talerow bitych cztery y szelągami zł trzy na co ma protestant swiadectwo iako tych pieniędzy szukał in instanti ktorych ludzi na ten czas przy tey Akcyi było tak wiele niemal z całego przedmieścia ludzie pozbiegali się na ten hałas nie tylko ci przedmieszczanie ktorzy na ten czas byli ale y ci ktorzy z nami u nas odwozili swiadkami dobremi będą y te pieniądze u mnie widzieli.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum S. Francisci Confessoris Pro. 1725 Ano [26 IX 1725].\n"
            "W sprawie y Akcyi między U. Matyaszem Koszykowiczem [Koszykowicz] Aktorem a Pozwaną Antonową Wdową [Antoniowa Wdowa] y Córką iey oto ratione przyobiecanego słowa na ożenienie zł 15 Aktorowi ktore słowo pozwana strona odmienia a do zesrania Aktora przywiedli w tey sprawie daie się dylacyi do poniedziałku blisko przyszłego aby Aktor swiadectwo stawił przy ktorych słowo miał otrzymane pod temi terminami aby pozwana strona stawała.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Hedvigis 1725 Ano [15 X 1725].\n"
            "Obductio Uciwego Kazimierza Stachowicza [Stachowicz] ktory takowe pokazał razy: naprzod nos zdarty samą chrzęstką na prawey stronie gęba od płynienia z nosa krwi żupan podarty na ramieniu lewym pęcherz na ręce z uderzenia włościanina temu pobiciu daie winę Sław. Andrzejowi Wisniowskiemu [Wiśniowski]."
        ),
        "uwagi": "Paginacja 196 u góry i u dołu. Poważna napaść z rabunkiem pieniędzy (czerwone złote i talary bite) na arendarza Moszka Szmulowicza.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 398,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 196v",
        "data_rok": "1725",
        "data_szczegolowa": "15 X 1725",
        "kategoria": "Inkwizycje i wyroki",
        "osoby_i_podmioty": "Matyjasz Koszykowicz [Koszykowicz]; Marcin Kępa [Kępa]; Antoniowa Wdowa [Antoniowa Wdowa]; Wojciechowa Czosnkowiczowa [Czosnkowiczowa]; Maryanna Koszykowiczowa [Koszykowiczowa]",
        "kwoty_podatki": "zł 14 gr 26; zł 4; gr 26; grzywien 1",
        "opis_pozycji": "Inkwizycja i wyrok w sprawie [Matyjasz Koszykowicz] przeciw [Antoniowa Wdowa] (oraz [Maryanna Koszykowiczowa]) o niedotrzymanie słowa ożenku z córką i koszty z tym związane (zł 14 gr 26): 1) [Marcin Kępa] zeznaje o trzykrotnych odwiedzinach i darowaniu gałki z zapałem; 2) [Wojciechowa Czosnkowiczowa] zeznaje o błogosławieństwie matki z synem i warunku córki aż do twardej jesieni; 3) wyrok sądu zasądzający powodowi zł 4 i gr 26 na koszta oraz 1 grzywnę sądowi i dzień więzienia za odmienne słowo i zlekceważenie przyrzeczenia.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Na instancyą Uciwego Matyasza Koszykowicza [Koszykowicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Mar. Kępa [Kępa] tacto pectore recognovit: iż nie pożyczając po Antonowey [Antoniowa Wdowa] sama przyszła y położyła złoty przedemną słowo z tego żem iey mówił na pierwsze słowo po drugi raz także skoro na posłanie słów rzekła Aktorowiczowi przyszła taż sama dziękowała a on iey gałkę darował.\n"
            "2dus Testis Uciwa Woyciechowa Czosnkowiczowa [Czosnkowiczowa] recognovit: iż ia przyszedłszy do nich tak mnie prosili do izby kazali to matka błogosławiła y synem swoim a corka sobie to wymawiała że ia ieszcze czekać będę aż do twardey jesieni aż by było przydać się wyszło na naszym weselu ktorego wesela nadalibyśmy tak musimy aż do świętego Michała.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi z dylacyi toczącey się y z inkwizycyi przyznanych między Uciwym Maty. Koszykowiczem [Koszykowicz] Aktorem a Maryanną Koszykowiczową [Koszykowiczowa] y Córką iey oto ratione słowa danego Aktorowi że się miała żenić z nią pozwanej córka to słowo dała przy ludziach iako się z inkwizycyi pokazało dla ktorego słowa danego Aktor do kosztow przyszedł ktorych kosztow ma złotych Nro 14 gr 26. Sąd Ninieyszy sprawy między stronami wysłuchawszy y inkwizycye przeczytawszy ponieważ że Aktor dodał ubogiemu człowiekowi a przed ożenieniem założył talerow bitych na ten sąd nie rozmyślając iako Aktorowi ale iednak aby strona Aktorowi oddała na koszta iego zł Nro 4 y prawnych gr 26. Pozwana zaś strona aby oddała grzywnę iednę sądowi za to że podpisane słowo odmienne daie y więzienia dzień aby siedziała z ktorego nie wynidzie aż uspokoi."
        ),
        "uwagi": "Niezwykle interesująca sprawa zerwanych zaręczyn i rozliczenia kosztów weselnych przed sądem miejskim.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 399,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 197r (pag. 197)",
        "data_rok": "1725",
        "data_szczegolowa": "12 X 1725",
        "kategoria": "Protestacje, inkwizycje i kontumacje",
        "osoby_i_podmioty": "Wojciech Potyrny [Potyrny]; Józef Jardzyk [Jardzyk]; Kazimierz Stachowicz [Stachowicz]; Szymon Łabęcki [Szymon Łabęcki]; Andrzej Jankowicz [Jankowicz]; Jędrzej Moskalik [Moskalik]; Eliasz Koplik [Eliasz Koplik]",
        "kwoty_podatki": "grzywien 2",
        "opis_pozycji": "Cztery wpisy z 12 X 1725 r. (Feria 6ta ante Festum S. Hedvigis): 1) protestacja [Wojciech Potyrny] z synem przeciw [Józef Jardzyk] o zastąpienie drogi i pobicie kijem syna jadącego do lasu za furmanem; 2) inkwizycja [Kazimierz Stachowicz] — [Szymon Łabęcki] zeznaje o zwadzie [Kazimierz Stachowicz] z [Andrzej Jankowicz] i jego żoną, gdy stłukł garnek i został uderzony przez nich kijem w plecy; 3) kontumacja [Jędrzej Moskalik] na pozew niewiernego [Eliasz Koplik] (2 grzywny i dzień więzienia); 4) dylacja w sprawie cechowej [Kazimierz Stachowicz] przeciw [Andrzej Jankowicz] o pobicie w cechu przy kongregacji wszystkich braci cechowych.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Hedvigis Pro. 1725 Ano [12 X 1725].\n"
            "Protestatio Uciwego Woyciecha Potyrnego [Potyrny] z Synem iego przeciw Jozefowi Jardzykowi [Jardzyk] ktory protestantowi zastąpiwszy nie puscili w drodze do lasu za temi ludźmi zwożąc drwa na swego wyrawszy chciał bić co protestanta syna od wozu swego uciekł na ktorego protestanta wołał podź mi z wozu zabiię cię iako psa albo cię na funty będę płacił albo cię tak zbiię a boś też tak płacić będę na co protestant ma swiadectwo.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Uciwego Kazimierza Stachowicza [Stachowicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "Uciwy Szymon Synkowicz [Szymon Łabęcki] tacto pectore recognovit: tom widział że kowalka uczyniwszy się z Jankowiczem [Jankowicz] żona iego chciała uderzyć w tym syn Kazimierz Stachowicz [Stachowicz] garnek stoiący na ławie pochwycił y rzucił do stodoły o kąt a mąż iey przypadszy naraz wziął w ręce kij na ziemię uderzył Jędrzeia Jankowicza [Jankowicz] a żona iego uderzyła go kilkanaście razy przez plecy.\n\n"
            "Sub Eodem Actu.\n"
            "Będąc przypozwany U. Jędrzey Moskalik [Moskalik] od Niewiernego Eliasza Koplika [Eliasz Koplik] dwiema pozwami a nie stawał do sprawy Contumax in cuius contumacionem decernitur poena duo Marcarum per medium parti et Judicio y więzienia dzień ieden siedzieć.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Kazimierzem Stachowiczem [Stachowicz] Aktorem a Pozwanym U. Jędrzeiem Jankowiczem [Jankowicz] oto ratione pobicia się w cechu przy kongregacyi wszystkich braci cechowych w tey sprawie daie się dylacyi obiema do soboty blisko przyszłey przed św. Jadwigą aby Aktor dał na cechy braci aby się pod grzywnami nieodpuszczonemi zeszli tak starsi tak młodzi na rezydencyą Panow Burmistrzow."
        ),
        "uwagi": "Paginacja 197 u góry i u dołu. Dokończenie sprawy cechowej Stachowicza z Jankowiczem na fol. 197v (skan #400).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 400,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 197v",
        "data_rok": "1725",
        "data_szczegolowa": "12 X – 15 X 1725",
        "kategoria": "Dekrety cechowe i spory polne",
        "osoby_i_podmioty": "Kazimierz Stachowicz [Stachowicz]; Andrzej Jankowicz [Jankowicz]; Mikołaj Okoń [Okoń]; Wolakowa Wdowa [Wolakowa Wdowa]; Marcin Zdyb [Zdyb]; Jan Sępik [Sępik]",
        "kwoty_podatki": "3 funty wosku; grzywien 3; grzywien 2; 54 snopki tatarki",
        "opis_pozycji": "Trzy wpisy z 12–15 X 1725 r.: 1) 12 X 1725 (sub Residentia Famati Adami Wilczyński [Wilczyński]): wyrok w sprawie cechowej [Kazimierz Stachowicz] przeciw [Andrzej Jankowicz] o bójkę w cechu — ponieważ powód dłubał palcem w nosie i obrażał gospodarza z żoną, skazano go na 3 funty wosku do ołtarza św. Antoniego, 3 grzywny sądowi i 3 dni więzienia, zaś żonę pozwanego na 2 grzywny za wdanie się w bójkę; 2) wezwanie cechmistrza [Mikołaj Okoń] na instancję instygatora na poniedziałek; 3) 15 X 1725 (Feria 2da ipso Festo S. Hedvigis): dylacja w sprawie wdowy [Wolakowa Wdowa] z synem przeciw [Marcin Zdyb] o podkradnięcie 54 snopów tatarki na polu (pozwany powołuje się na [Jan Sępik], który wziął 24 snopy).",
        "transkrypcja": (
            "Actum Sub Residentia Famati Adami Wilczyński [Wilczyński] Feria 6ta ante Festum Sancti Hedvigis 1725 Ano [12 X 1725].\n"
            "W sprawie y Akcyi między Uciwym Kazimierzem Stachowiczem [Stachowicz] Aktorem a Pozwanym U. Andrzeiem Jankowiczem [Jankowicz] oto ratione pobicia się między sobą w cechu w domu pozwanego. Sąd Ninieyszy sprawy między stronami wysłuchawszy y inkwizycyą przeczytawszy tudzież z sentencyi braci cechowych nakazuie aby Aktor lubo był ukrwawiony ale z niego okazya y sam się wdał w ten bój gdyż sobie w nosie palcem dłubał y pozwanego y iego małżonkę w domu ich przy wszystkich braci znieważał y nieuczciwemi słowy beształ y małżonkę swą z chaty uczynił pozwanemu na kontempt iego za tę panę aby dał funtow wosku do Ołtarza Sw. Antoniego Nro 3 grzywien sądowi 3 y więzienia 3 dni siedzieć. Pozwany zaś aby dał grzywien dwie za to że się małżonka iego nie miarkowała do czego do bicia była które grzywny tak się obrócić maią sądowi według braci cechowych za mitręgę drugą y koszta prawne Aktorowi aby oddał.\n\n"
            "Sławetny zaś Mikołay Okon [Okoń] Cechmistrz ma termin do Poniedziałku blisko przyszłego ktory będzie przypozwany ad instantiam Instigatoris Officii y zaco.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ipso Festo Sanctae Hedvigis 1725 Ano [15 X 1725].\n"
            "W sprawie y Akcyi między Uciwą Wdową Wolakową [Wolakowa Wdowa] y Synem iey Aktorami a Pozwanym Marcinem Zdybem [Zdyb] oto ratione tatarki podbranej na polu ktorey tatarki zginęło z kopy snopow 54 pozwany się wymawia że ma to nie u siebie tylko u Jana Sępika [Sępik] że z tey tatarki wziął snopow ktorą to stronom daie się dylacyi do środy do sądu blisko przyszłego aby pozwany sprawił się w tym y oczyscił iako nie więcej wziął tylko Nro 24 y z tego co ieszcze z poduszczenia inszych pod temi terminami aby stawali teraz zaś nim sprawa będzie aby Aktorowi koszta pozwany oddał."
        ),
        "uwagi": "Ostatni skan Partii 16 (400/835). Wyrok cechowy nakładający wosk do ołtarza św. Antoniego oraz ciekawa wzmianka o zwołaniu cechmistrza Okonia z instancji instygatora miejskiego.",
        "link_swa": SWA_LINK,
    },
]


def main():
    with open(PART15_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_scans = {int(item["nr_skanu"]) for item in data}
    added = 0
    for item in NEW_SCANS:
        if int(item["nr_skanu"]) not in existing_scans:
            data.append(item)
            added += 1

    data.sort(key=lambda x: int(x["nr_skanu"]))
    assert len(data) == 400, f"Oczekiwano 400 skanów, otrzymano {len(data)}"

    with open(PART16_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {PART16_JSON}: łącznie {len(data)} skanów (dodano {added} nowych).")


if __name__ == "__main__":
    main()
