#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 10 Jednostki 31 (skany 226-250 z 497, pag. 111-122v, rok 1742, wzm. 1735, 1743).
Łączy rekordy Partii 1-9 (#1-#225) z nowymi rekordami (#226-#250) do main_data_j31_part10.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part9.json", "r", encoding="utf-8") as f:
    part9 = json.load(f)

records_part10 = [
    {
        "nr_skanu": "226",
        "pagina": "pag. 111",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wawrzyniec Sołoniak (Uczciwy, obdukujący); Wojciech Potokowicz (Uczciwy, obwiniony o pobicie); "
            "Łukasz Potokowicz (Uczciwy, brat Wojciecha, obwiniony o pobicie); "
            "Jakub Gorayski (Niewierny, rzeźnik, aktor); Piotr Potokowicz (Sławetny, pozwany); "
            "Jan Boguta (Uczciwy, pozwany); Leyba Herszkowicz (Niewierny, aktor); "
            "Wojciechowa Grzynczyna (Uczciwa, pozwana)"
        ),
        "kategoria": "Obdukcja pobicia / Dekrety o długi / Dylacja",
        "opis_sprawy": (
            "Cztery wpisy z lutego–marca 1742 r.: 1) obdukcja z poniedziałku po I niedzieli Wielkiego Postu 1742 r. Uczciwego Wawrzyńca Sołoniaka (zdrapany nos, sine wargi, napuchłe prawe kolano) pobitego przez Wojciecha i Łukasza Potokowiczów; "
            "2) dekret z piątku przed niedzielą Reminiscere 1742 r. w sprawie Niewiernego Jakuba Gorayskiego rzeźnika przeciw Piotrowi Potokowiczowi o dług 26 zł (spłata w dwóch ratach po 13 zł i 13 zł 15 gr z kosztami); "
            "3) dekret w sprawie Jakuba Gorayskiego przeciw Janowi Bogucie o dług 5 zł; "
            "4) dylacja z środy przed niedzielą Oculi 1742 r. w sprawie Niewiernego Leyby Herszkowicza przeciw Wojciechowowej Grzynczynie o pół korca żyta."
        ),
        "kwoty_i_podatki": "26 zł (dług P. Potokowicza: 13 zł + 13 zł 15 gr), 5 zł (dług J. Boguty)",
        "transkrypcja": (
            "111.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Dominicam Quadragesimam pxa 1742\n"
            "Obdukcyia Uczciwego Wawrzyńca Sołoniaka który takowe pokazał razy nos na lewey stronie z skóry zdrapany do krwi, wargi obiedwie sine y krwią zaszłe y napuchłe, kolano napuchłe prawe, tenże obdukant powiada na co świadectwo pokaże że krew szła mu z nosa y z gęby y za czuprynę wziąwszy targali y pięściami kolanami bili któremu pobiciu daie winę Uczciwemu Woyciechowi Potokowiczowi y bratu iego Łukaszowi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Reminiscere pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Gorayskim Rzeźnikiem Aktorem a Pozwanym Sławetnym Piotrem Potokowiczem ato ratione długu przyznanego złotych dwadzieścia sześć które pozwany obligował oddać na świętą Katarzynę w roku przeszłym a do tych czas nie oddał. Pozwany 26 złotych przyznaje a piećdziesiąt groszy neguie. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu aby oddał w poniedziałek przyszły złotych 13, drugie zaś złotych 13 y groszy 15 z kosztami aby oddał po kwietnim jarmarku nazajutrz bez żadney dylacyi na dalszy czas.\n"
            "Sub Eodem Actu\n"
            "W sprawie wyżey pomienionego Aktora z Pozwanym Uczciwym Janem Bogutą ratione długu pięciu złotych. Sąd nakazuie aby pozwany oddał po środopostney niedzieli nazajutrz trzeciego dnia to iest w dzień wtorkowy.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Dominicam Oculi pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Niewiernym Leybą Herszkowiczem Aktorem a Pozwaną Uczciwą Woyciechowową Grzynczyną ato ratione pół korca żyta które obiecał nieboszczyk mąż pozwaney od roboty czapki y zasieków w tey sprawie daie dylacyą do piątku blisko przyszłego aby pozwana stawiała bez pozwu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "227",
        "pagina": "pag. 111v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Mikołajowa Gajowczykowa [Regina Gajowczykowa] (Pracowita ze wsi Budzynia, aktorka); "
            "Zofia Jazdzykowa (Sławetna, siostrzenica Gajowczykowej, aktorka); Wawrzyniec Jeż [Wawrzyniec Jeś] (Uczciwy, pozwany); "
            "Łaganowa [Raganowa / Maryanna Raganowa] (nieboszczka); Żona Wawrzyńca Jeża [Zuzanna]; "
            "Marko Jozefowicz (Niewierny, aktor); Marcin Ćwieka (Uczciwy, pozwany); Zofia Ćwiekowa (małżonka Marcina)"
        ),
        "kategoria": "Dylacja o kwaterę pola / Dekret o dług z przysięgą w bożnicy",
        "opis_sprawy": (
            "Trzy wpisy z marca 1742 r.: 1) dylacja w sprawie Pracowitej Mikołajowej Gajowczykowej ze wsi Budzynia i Sławetnej Zofii Jazdzykowej przeciw Wawrzyńcowi Jeżowi o kwaterę pola zwaną Pilachowską po nieboszczce Łaganowej; "
            "2) dekret w sprawie Niewiernego Marki Jozefowicza przeciw Marcinowi Ćwiece i jego żonie o 14 zł 9 gr długu (z rozliczeniem półkorca żyta, słomy i piwa) — sąd nakazuje oddać 7 zł w przyszłą niedzielę, a na kolejne 7 zł aktor ma przysiąc w bożnicy na rodale; "
            "3) nagłówek z czwartku przed niedzielą Oculi 1742 r."
        ),
        "kwoty_i_podatki": "14 zł 9 gr (dług Ćwieków: 7 zł bez przysięgi + 7 zł po przysiędze na rodale)",
        "transkrypcja": (
            "111v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Pracowitą Mikołaiową Gajowczykową ze wsi Budzynia y Sławetną Zofią Jazdzykową siostrzenicą iey Aktorkami a Pozwanym Uczciwym Wawrzyńcem Jesiem ato ratione kwatery pola nazwaney Pilachowska którą testamentem zapisała nieboszczka Łaganowa [Raganowa?] na wnuczkę swoię a żonę pozwanego Jeża Wawrzyńca w tey sprawie daie Sąd dylacyi do piątku blisko przyszłego aby swoie pretensye cokolwiek spendował w ten że piątek pokazał y sam pod tym że terminem aby bez pozwu stanął.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Marką Jozefowiczem Aktorem a Pozwanym U. Marcinem Ćwieką y Małżonką iego ato ratione złotych iedenaście gr siedmi y zamianek złotych trzy co uczyni zło 14 gr 9 iako karta dana Aktorowi od Pozwanych świadczy, na które zło 14 gr 9 pozwana strona powiada że dała Aktorowi żyta półkorca a żyto było po zło 8, item dał słomy sianki ięczmienney za zło 2, piwa dwa razy wziął za zwiezienie złoty ieden, żyta półkorca, Aktor neguie słomy y piwa zwożenia powiadaiąc że to już w porachunek to wszystko weszło. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanym aby w przyszłą niedzielę oddali Aktorowi złotych siedm, na drugie zaś zło siedm ma Aktor przysiąc w Bożnicy na Rodale in hanc Juramenti rotham iako żyta półkorca za które zło 4, słomy jarzynney kopę za którą zło 2, y piwa dwoie zwiezienia za nie złoty 1, po wykonanym Juramencie pozwani maią oddać zaraz zło 7 który Jurament Aktor ma wykonać we wtorek po jarmarku.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Dominicam Oculi pxa Anno Dni 1742"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "228",
        "pagina": "pag. 112",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Andrzej Surowiak (Opatrzny, woźny i sługa miejski); Tomasz Kochowski (Urodzony Pan, delator); "
            "Ludwik Kochowski (Urodzony Pan, brat Tomasza, delator); Antoni Kochowski (niegdy JMć Pan, łowczy podolski, ojciec delatorów); "
            "Oszyja Moskowicz [Oszaja Moskowicz] (Starozakonny, obywatel i kupiec kraśnicki, pozwany); "
            "Tomasz Antoni Zamoyski (Ordynat na Zamościu, starosta knyszyński); Instygator Zamku Zamoyskiego"
        ),
        "kategoria": "Relacja woźnego i oblata pozwu do Sądów Kommissarskich Zamku Zamoyskiego",
        "opis_sprawy": (
            "Zeznanie z 22 lutego 1742 r. Opatrznego Andrzeja Surowiaka woźnego i sługi miejskiego o wręczeniu pozwu do Sądów Kommissarskich Zamku Zamoyskiego Starozakonnemu Oszai Moskowiczowi kupcowi kraśnickiemu oraz pełna oblata tegoż pozwu wystawionego 19 lutego 1742 r. w imieniu ordynata Tomasza Antoniego Zamoyskiego na instancję braci Tomasza i Ludwika Kochowskich o wykup ruchomości i argenterii zastawionych przez ich zmarłego ojca Antoniego Kochowskiego łowczego podolskiego."
        ),
        "kwoty_i_podatki": "Brak (spór o ruchomości i argenterię)",
        "transkrypcja": (
            "112.\n"
            "Przed tymże Urzędem Wójtowskim Ławniczym personaliter stanąwszy Opatrzny Andrzej Surowiak Woźny y Sługa Mieyski sponte palam publice recognovit Quia ipse ex Officiosa sui requisitione na Instancyą Ich Mciów PP. Tomasza y Ludwika Kochowskich Braci Rodzonych wydał Pozew Autentyczny do Sądów Kommissarskich Zamku Zamoyskiego Starozakonnemu Oszai Moskowiczowi Obywatelowi Krasnickiemu Dnia 22 Miesiąca Lutego w Roku niniejszym którego Pozwu sequitur tenor talis:\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Hrabia na Jarosławiu y Tarnowie [Hołostowski?] et Starosta Knyszyński etc. Tobie Starozakonnemu Oszai Moskowiczowi Obywatelowi y Kupcowi Krasnickiemu z Osoby y Dobr twoich generaliter wszystkich powagą moią przykazuję abyś się na Sądy Kommissarskie w Zamku Zamoyskim na Dzień Dwunasty Miesiąca Marca w Roku Teraznieyszym za trzy tygodnie od dania niniejszego Pozwu przypadające osobiście y zawicie stawił. Ato na Instancyą Instygatora Zamku Zamoyskiego y Jego Delatorów Urodzonych Panów Tomasza y Ludwika Kochowskich Braci Rodzonych niegdy JM Pana Antoniego Kochowskiego Łowczego Podolskiego Synów Aktorów którzy cię pozywają oto abyś ty wszelkie Ruchomości y Argenterie przez pomienionego niegdy JM Pana Antoniego Kochowskiego Oyca Aktorów u ciebie zastawione w całości y rzetelnie na Sądy Kommissarskie komportował y po komportacyi iako y pieniądze takowe na te zastawy dawane Juramentem na tychże Sądach komprobował, zastawy wszelkie Aktorom przy oddaniu tobie pieniędzy przez Sąd Kommissarski uznanych sądowo wydał o co wszystko iesteś pozwany będziesz na termin naznaczony do odpowiadania gotów. Bo jeżeli nie staniesz Sąd co będzie czynił co według Prawa będzie należało. Dan w Kancellaryi Sądów Kommissarskich Zamku Zamoyskiego Dnia 19 Miesiąca Lutego Roku Pańskiego 1742.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Oculi pxa Anno Dni 1742"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "229",
        "pagina": "pag. 112v",
        "data_rok": "1742 (wzm. 1735)",
        "osoby_i_podmioty": (
            "Leyba Herszkowicz (Starozakonny, aktor); Wojciechowa Grzynczyna (Uczciwa, pozwana); Nieboszczyk Grzynek [Wojciech]; "
            "Regina Gajowczykowa [Reina Gajowczykowa] (Pracowita, wdowa ze wsi Budzynia, aktorka); "
            "Zofia Jazdzykowa (Sławetna, siostrzenica Gajowczykowej, aktorka); Wawrzyniec Jeż [Wawrzyniec Jeś] (Uczciwy, pozwany); "
            "Maryanna Raganowa [Łaganowa?] (niegdy zmarła); Zuzanna Jeżowa (niegdy zmarła, 1. żona Wawrzyńca Jeża)"
        ),
        "kategoria": "Dekret o dług z 1735 r. / Dekret spadkowy o kwaterę Pilachowską",
        "opis_sprawy": (
            "Dwa dekrety z marca 1742 r.: 1) w sprawie Starozakonnego Leyby Herszkowicza przeciw Wojciechowowej Grzynczynie o pół korca żyta z 1735 r. (gdy korzec żyta był po 4 zł na targu średopostnym) — sąd nakazuje oddać 2 zł; "
            "2) w sprawie Pracowitej Reginy Gajowczykowej ze wsi Budzynia i Sławetnej Zofii Jazdzykowej przeciw Wawrzyńcowi Jeżowi o kwaterę pola Pilachowską na Przedmieściu Piasku zapisaną testamentem przez zmarłą Maryannę Raganową (matkę Zuzanny, pierwszej żony Jeża, na których stypę pogrzebową Jeż wydał 70 zł) — sąd potwierdza zapis Jeżowi, nakazując mu wypłacić aktorkom 10 zł za dwie niedziele."
        ),
        "kwoty_i_podatki": "2 zł (za pół korca żyta z 1735 r.), 70 zł (koszt stypy pogrzebowej), 10 zł (spłata dla Gajowczykowej i Jazdzykowej)",
        "transkrypcja": (
            "112v\n"
            "W sprawie y Akcyi między Starozakonnym Leybą Herszkowiczem Aktorem a Pozwaną Uczciwą Woyciechowową Grzynczyną ato ratione pół korca żyta które sobie Aktor pretenduie iako y świadectwo na to iest jako pozwany obsyłał o półkorca żyta a na ten czas w Roku 1735 żyta korzec był po złotych cztery iako targ średopostny świadczy, pozwana zaś nie przyznaiąc mówi że przy zgonie życia swego nieboszczyk mąż zeznał ażebym mu oddała groszy 20 a o życie nic nie wspominał aby się mu należało. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwany aby oddała złotych dwa za półkorca żyta po czemu żyto na ten czas było.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Pracowitą Reiną Gajowczykową Wdową ze wsi Budzynia y Sławetną Zofią Jazdzykową siostrzenicą iey Aktorkami a Pozwanym Uczciwym Wawrzyńcem Jesiem ato ratione kwatery pola na Przedmieściu Piasku leżącey nazwaney Pilachowska którą kwaterę pola testamentem zapisała wiecznemi czasy pomienionemu Wawrzyńcowi Jesiowi na córkę iego niegdy zmarła Maryanna Raganowa Matka niegdy zmarłey Zuzanny pierwszego małżeństwa Wawrzyńca Jesia małżonki, za których dusze pomieniony Wawrzyniec Jeś obiad sprawił który obiad krom domowych rzeczy jako to sera masła słoniny etc tylko za chleb pszenicę żyto mięso y trunek wydał złotych siedmdziesiąt. Sąd między stronami sprawy wyrozumiawszy y one statuty zważywszy nie czyniąc ubliżenia duszy pomienioney Maryanny Raganowey w tym aby iey testament y legacya była zachowana dla kwatery pola którą legowała pomienionemu Jesiowi a do tego że koszt ma wyżey wyrażony na obiad, iednak uważaiąc Sąd na to że żadnego potomstwa nie zostało z Zuzanny małżonki iego więc pomienionym aktorkom ma dać za donacyą złotych dziesięć od Aktu dzisiejszego za niedziel dwie, a po oddaniu tych złotych 10 maią go kwitować wiecznemi czasy y tak one iako też y potomkowie ich tym dekretem strony obiedwie kontentowały się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "230",
        "pagina": "pag. 113",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Leybuś Boruchowicz (Niewierny, manifestant); Żona Leybusia Boruchowicza (manifestantka); Syn Leybusia Boruchowicza; "
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, pozwany); Syn Stanisława Kilianka; "
            "Wojciech Frankowicz (sąsiad na Podlesiu); Kazimierz Barankowicz (Sławetny, sąsiad na Podlesiu); "
            "Andrzej Jankowicz (Sławetny, sprzedający); Stanisław Janczyk (sprzedający); Agnieszka Janczykowa z d. Jankowiczówna (siostra stryjeczna Andrzeja); "
            "Maryanna Jankowiczówna (synowica Andrzeja); Franciszek Jankowicz (brat Maryanny)"
        ),
        "kategoria": "Manifestacja o najście i zniszczenie skrzypiec / Intromisja na Podlesiu",
        "opis_sprawy": (
            "Dwa wpisy z wtorku przed niedzielą Laetare 1742 r.: 1) manifestacja Niewiernego Leybusia Boruchowicza z żoną przeciw Stanisławowi Kiliankowi i jego synowi o pobicie żony w oko prawe, uderzenie w głowę manifestanta i syna, oderwanie okiennicy oraz połamanie skrzypiec ze smyczkiem (wycenionych na 6 tynfów); "
            "2) początek intromisji ogródka i sadku Iwasowiczowskiego na Przedmieściu Podlesiu za Bramą Sandomierską (między miedzami Wojciecha Frankowicza i Kazimierza Barankowicza) sprzedanego przez Andrzeja Jankowicza, Stanisława Janczyka z Agnieszką oraz Maryannę Jankowiczównę za 40 zł (dokończenie na pag. 113v)."
        ),
        "kwoty_i_podatki": "6 tynfów (wartość zniszczonych skrzypiec); 40 zł (cena ogródka i sadku na Podlesiu)",
        "transkrypcja": (
            "113.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Dominicam Laetare pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Leybuś Boruchowicz z małżonką swoią solennie się manifestowali przeciw Uczciwemu Stanisławowi Kiliankowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego manifestanci prosili iego ażeby iusz więcey nie postał w domu u nich gdyż jak przyjdzie to częste chałasy robi gdzie indziey podpiwszy sobie, w dzień niedzielny przyszedł napić gorzałki na bor y iednak manifestantka poszedłszy gorzałki mu nalewać ten przybiegłszy aut manifestantce w oko prawe od którego uderzenia oko sine y krwią zaszłe, w tym syn manifestant uchwycił pomienionego Stanisława Kilianka ażeby więcey żony nie bił przybiegłszy syn Kilianków uderzył go w głowę y syna iego. Także manifestant oto się manifestuie że w nocy przyszedłszy okiennicę oderwał y okno wybił aż począł manifestant gwałtu wołać. Tenże manifestant prezentował skrzypce których skrzypców pomieniony Kilianek główkę utrącił y smyczek złamał za które skrzypce dawano mu tynfów sześć.\n"
            "Sub Eodem Actu\n"
            "Intromissya do Ogrodka y Sadku nazwanego Iwasowiczowskiego leżącego na Przedmieściu Podlesiu za Bramą Sandomierską między miedzami z iedney Woyciecha Frankowicza z drugiey strony Sław: Kazimierza Barankowicza, który ogrodek y sadek przedali Sławetny Andrzej Jankowicz, Stanisław Janczyk y Agnieszka małżonka iego siostra stryieczna pomienionego Andrzeja Jankowicza y przybyła Maryanna synowica tegoż pomienionego Andrzeja Jankowicza lubo w niebytności brata iey Franciszka Jankowicza na których dwoie dzieci przypada część trzecia ten zaś ogródek przedany jest za złotych trzydzieści dwie krom kosztów z kosz-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "231",
        "pagina": "pag. 113v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, rezydent); Franciszek Dościdło [Franciszek Potokowicz?] (Sławetny, burmistrz kraśnicki); "
            "Jan Morel (Sławetny, ławnik); Mikołaj Okoń (Sławetny, ławnik); Franciszek Potokowicz (Sławetny, ławnik); "
            "Szymon Marszałek (Sławetny, deputat); Andrzej Sadowski (Sławetny, pisarz); Andrzej Surowiak (Opatrzny, sługa miejski); "
            "Leybuś Boruchowicz (Starozakonny, aktor); Grzegorz Kępka (Uczciwy, pozwany); "
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, zeznający); Sebastian Kozaczek (Uczciwy, użytkownik ćwierci); Nowaczek"
        ),
        "kategoria": "Intromisja / Dylacja w sprawie gorzałki / Puszczenie ćwierci na Zarzeczu",
        "opis_sprawy": (
            "Trzy wpisy z marca 1742 r.: 1) dokończenie intromisji ogródka Iwasowiczowskiego za 40 zł z kosztami (świadkowie urzędowi i sługa miejski Andrzej Surowiak); "
            "2) dylacja z środy przed niedzielą Laetare 1742 r. w sprawie Starozakonnego Leybusia Boruchowicza przeciw Grzegorzowi Kępce o 5,5 korca żyta, 2 korce jęczmienia i 31,5 garnca gorzałki prostej; "
            "3) zeznanie z piątku przed niedzielą Laetare 1742 r. Uczciwego Stanisława Kilianka, iż swoją ćwierć Madejowską na Przedmieściu Zarzeczu puszcza bez zawodu pieniędzy Sebastianowi Kozaczkowi z obowiązkiem opłacania czynszu, osepu i sympli (10 gr z ćwierci zamiast dawnych 12 gr) oraz dochodzenia podatku z Nowaczkiem z kwatery Medalińskiej."
        ),
        "kwoty_i_podatki": "40 zł (ogr. Iwasowiczowski); 5,5 korca żyta, 2 korce jęczmienia, 31,5 garnca gorzałki; 10 gr (sympla z ćwierci, dawniej 12 gr)",
        "transkrypcja": (
            "113v\n"
            "...mi złotych czterdzieści na którey intromisyey byli Sławetni Mężowie Adam Pefsoniak Rezydent, Franciszek Dościdło Bur: Kras:, Jan Morel, Mikołay Okoń, Franciszek Potokowicz Ławnicy, Szymon Marszałek Deputat, Andrzej Sadowski Pisarz którzy wszedłszy na ten grunt po trzy kroć obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Laetare pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Starozakonnym Leybusiem Boruchowiczem Aktorem a Pozwanym Uczciwym Grzegorzem Kępką ato ratione żyta korcy pięciu y ćwierci, jęczmienia korcy dwa z pszenicą wane, gorzałki prostey garcy trzydzieści y półtora, wszystkiego pozwany neguie iako zboża tak y gorzałki. W tey sprawie daie Sąd dylacyi do piątku blisko przyszłego aż się Sąd informować będzie wypytawszy się innych winiarzów, pozwany na termin naznaczony aby bez pozwu stanął.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Dominicam Laetare pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Stanisław Kilianek słowy wyrażliwemi zeznał iż on swoię ćwierć nazwaną Madejowską na Przedmieściu Zarzeczu leżącą puszcza do pewnego czasu dobrowolnie bez żadnego zawiedzenia pieniędzy na tę ćwierć Uczciwemu Sebastyanowi Kozaczkowi z którey ćwierci tenże Sebastyan Kozaczek powinien będzie wszelkie dworskie powinności iako to czynsz y osep oddawać tudzież y mieyskie podatki według postanowienia sympli w którey było położona na stawie niwa po gr 12 z ćwierci na symplę iednę teraz tedy Sąd nakazuie Sebastyanowi Kozaczkowi aby co rąt płacił po gr 10 na symplę poko inna sympla postanowiona nie będzie, Sebastyan zaś Kozaczek ma wolne prawo z Nowaczkiem strony podatku z kwatery pola Medalińskiey."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "232",
        "pagina": "pag. 114",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Leybuś Boruchowicz (Niewierny, aktor); Grzegorz Kępka (Uczciwy, winiarz, pozwany); "
            "Dwaj winiarze (katolik i Żyd, biegli)"
        ),
        "kategoria": "Dekret w sprawie winiarskiej",
        "opis_sprawy": (
            "Dwa wpisy z marca 1742 r.: 1) dekret w sprawie Niewiernego Leybusia Boruchowicza przeciw Uczciwemu Grzegorzowi Kępce winiarzowi o 4,5 korca żyta, 1 korzec jęczmienia i 17 garncy gorzałki na wydawkę oraz 14,5 garnca — sąd po zasięgnięciu opinii dwóch winiarzów (katolika i Żyda) nakazuje Kępce oddać 6 garncy gorzałki (po odliczeniu 11 wydanych) oraz 1,5 ćwierci żyta (korzec żyta i 1,5 ćwierci), umarzając pretensję o 14,5 garnca gorzałki; "
            "2) nagłówek z poniedziałku przed Niedzielą Męki Pańskiej 1742 r."
        ),
        "kwoty_i_podatki": "6 garncy gorzałki, 1 korzec i 1,5 ćwierci żyta (zasądzone przez sąd)",
        "transkrypcja": (
            "114.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Boruchowiczem Aktorem a Pozwanym Uczciwym Grzegorzem Kępką winiarzem ato ratione żyta korcy czterech y ćwierci dwoch, jęczmienia korzec ieden ćwierci pszenicy, gorzałki prostey na wydawkę garcy siedmnastu bez wydawki zaś co sam aktor pilnował garcy czternaście y półgarca, to wszystko iako zboże tak y gorzałkę aktor pretenduie u pozwanego, pozwany zaś tego wszystkiego neguie powiadaiąc strony zboża że aktor brał do słodu gorzałczanego po półćwierci słodu, strony zaś gorzałki neguie garcy siedmnastu iednak przy sądzie pozwany z tym się wymówił słowem że aktor na te siedmnaście garcy chciał gorzałki odebrawszy iedenastu a temu nie przymawiał y teraz nie przymawia, strony zaś czternaście garcy gorzałki y półgarca pozwany że sam aktor słód we młynie mełł lubo nie go uprawiał y sam tę gorzałkę przepalał przy swoim widzu dla tego nie wiem siłę mu mógł wydać pultolik. Sąd między stronami sprawy wyrozumiawszy widząc między niemi sprzeczkę tak o zboże tak y o gorzałkę więc dla lepszey informacyi wezwał dwóch winiarzów jednego katolika a drugiego Żyda z których winiarzów wyrozumiawszy nakazuie pozwanemu ażeby dał na te 17 garcy które na wydawkę robił zeznał za Pana Boga aktorowi garcy sześć gdyż od niego pretendował aktor garcy iedenastu y żyta ćwierci półtory także słodu piwnego ma dać jęczmienia korzec ieden y aktorowi pół trzeciey ćwierci. To zaś gorzałki garcy czternaście y półgarca Sąd umarza ponieważ swego widza przy tey gorzałce miewał y sam słody mełł. A że zaś pozwany teraz winiarzem nie iest więc za gorzałkę aby pieniędzmi zapłacił po czemu cena iest gorzałki garnca prostey, a zboża korzec aby oddał po przewodney niedzieli nazajutrz.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Dominicam Passionis pxa Anno Dni 1742"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "233",
        "pagina": "pag. 114v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Antoni Janicki (Pan, kwitujący); Córka Antoniego Janickiego; "
            "Szymon Eliaszowicz (Niewierny, obywatel kraśnicki, kwitowany); Starsi Synagogi Kraśnickiej; "
            "Wojciech Troyczak (Uczciwy); Józef Troyczak (Uczciwy); "
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, komplanator); Augustyn Piotrowczyk (Uczciwy, komplanator); "
            "Bartłomiej Rzadkowski (Uczciwy, komplanator); Antoni Tokarczyk (Uczciwy, komplanator)"
        ),
        "kategoria": "Kwitacja z zastawu korali / Wybór komplanatorów",
        "opis_sprawy": (
            "Dwa wpisy z marca 1742 r.: 1) dobrowolna kwitacja Pana Antoniego Janickiego z Niewiernym Szymonem Eliaszowiczem obywatelem kraśnickim z zastawu 3 nitek korali (3 zł), płótna i trzewików dla córki Janickiego (3 zł) — po kradzieży korali podczas pożaru miasta Szymon Eliaszowicz z dekretu Starszych Synagogi odkupił i oddał nowe korale; obie strony zrzekły się pretensji (podpis polski i hebrajski); "
            "2) skrypt braci Wojciecha i Józefa Troyczaków obierających za komplanatorów Stanisława Kilianka, Augustyna Piotrowczyka, Bartłomieja Rzadkowskiego i Antoniego Tokarczyka."
        ),
        "kwoty_i_podatki": "3 zł (zastaw korali), 3 zł (płótno i trzewiki)",
        "transkrypcja": (
            "114v\n"
            "Przed tymże Urzędem personaliter stanąwszy Pan Antoni Janicki żalił się który maiąc w zastawie korali nici trzy u Niewiernego Szymona Eliaszowicza obywatela krasnickiego w złotych trzech pieniędzmi branemi, które oddał temuż Szymonowi Eliaszowiczowi oraz y z prowizyą na też same korale pomieniony Pan Janicki u tegoż pomienionego Szymona wziął płótna y trzewiki dla córki swoiey które płótno y trzewiki wziął w złotych trzech y te złotych trzy są oddane temuż Szymonowi Eliaszowiczowi, o te zaś korale upominaiąc się IM Pan Janicki powiada Szymon Eliaszowicz że podczas palenia się miasta te korale ukradzieno, za które korale inne korale tenże kupił z dekretu Starszych Synagogi Krasnickiey y oddał przy Urzędzie IM Panu Janickiemu do których korali tenże Szymon upominał się Panu Janickiemu o złotych trzy, ale przy Urzędzie oni się zgodzili że już obie strony wyżey pomienione żadney pretensyi do siebie nie maią na co dla lepszey wagi urzędnie kwituią się y podpisuią się:\n"
            "Antoni Janicki [podpis]\n"
            "[podpis hebrajski Szymona Eliaszowicza]\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażeni zeznaiemy skryptami naszemi iż my na to wszystko powinni będziemy przystać y tym się kontentować cokolwiek nam przysądzą ci ludzie niżey wyrażeni których my sobie obrali za komplanatorów jako to Uczciwych Stanisława Kilianka +, Augustyna Piotrowczyka +, Bartłomieja Rzadkowskiego +, Antoniego Tokarczyka + na co iż komplanatorowie iako pisać nieumiejący znaki krzyża świętego położyli.\n"
            "Woyciech Troyczak +\n"
            "Józef Troyczak +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "234",
        "pagina": "pag. 115",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, manifestant / komplanator); Augustyn Piotrowczyk (Uczciwy, manifestant / komplanator); "
            "Bartłomiej Rzadkowski (Uczciwy, manifestant / komplanator); Antoni Tokarczyk (Uczciwy, manifestant / komplanator); "
            "Wojciech Troyczak (Uczciwy, pozwany / strona); Józef Troyczak (Uczciwy, młodszy brat, strona); Maciej Fruga (Uczciwy, manifestant); "
            "Jakub Zysko (niegdy zmarły); Agnieszka z d. Troyczakówna (niegdy zmarła)"
        ),
        "kategoria": "Manifestacje przeciw Wojciechowi Troyczakowi / Dekret działowy",
        "opis_sprawy": (
            "Trzy wpisy z marca 1742 r.: 1) manifestacja komplanatorów (Stanisław Kilianek, Augustyn Piotrowczyk, Bartłomiej Rzadkowski, Antoni Tokarczyk) przeciw Wojciechowi Troyczakowi o znieważenie podczas kompromisu (stał na stole przy krucyfiksie, kazał Tokarczykowi ustąpić, pchnął pięścią i zamierzył się na Macieja Frugę); "
            "2) manifestacja Macieja Frugi przeciw Wojciechowi Troyczakowi o dwukrotne pobicie i pchnięcie na ławę; "
            "3) początek dekretu działowego z wtorku przed Niedzielą Męki Pańskiej 1742 r. między Wojciechem i Józefem Troyczakami o sukcesję po zmarłych Jakubie Zyśku i Agnieszce (wyliczenie zbóż — dokończenie na pag. 115v)."
        ),
        "kwoty_i_podatki": "Zboże: 10 kop żyta ozimego, 9 kop pszenicy, 3 kopy pszenicy jarej, 4 kopy żyta jarego (dalsze kwoty na pag. 115v)",
        "transkrypcja": (
            "115.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Uczciwi Stanisław Kilianek, Augustyn Piotrowczyk, Bartłomiey Rzadkowski, Antoni Tokarczyk solennie się z wielkim żalem manifestowali przeciw Uczciwemu Woyciechowi Troyczakowi który zapomniawszy boiaźni Bożey który na stole ukrzyżowany stał, zaprosiwszy tychże wyżey wyrażonych na kompromis którzy chcąc uczynić zgodę y podział onychże konfundował publice tedy zaproszonemu Antoniemu Tokarczykowi kazał Woyciech Troyczak ustąpić y przyrzekł w pół pięścią bić także Macieia Frugę pchnął w piersi y w policzek chciał uderzyć.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Fruga solennie się z wielkim żalem manifestował przeciw Woyciechowi Troyczakowi który zapomniawszy boiaźni Bożey y miłości bliźniego manifestanta po dwa razy naprzód na dworze u kożucha u kożucha zawciągi porozrywał y w piersi przy Panu Bogu na stole stojącym manifestanta uderzył aż manifestant o ławę upadł.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Dominicam Passionis pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwemi Woyciechem y Józefem Troyczakami Bracią Rodzonemi którzy maiąc wielką niezgodę między sobą o sukcesyą tak w ruchomych rzeczach jako y nieruchomych pozostałych po niegdy zmarłych Jakubie Zyśku y Agnieszce Małżonce iego tymże pomienionym Troyczakom testamentem zapisaną. Którzy przed Sądem iako Woytowskim Ławniczym y Radzieckim przed ludźmi zaproszonemi Uczciwymi Stanisławem Kiliankiem, Augustynem Piotrowczykiem, Bartłomiejem Rzadkowskim, Antonim Tokarczykiem takowe podali do siebie pretensye: Józef młodszy brat przeciw starszemu bratu Woyciechowi żyta ozimego kop dziesięć, pszenice kop dziewięć, pszenice jarey kop trzy, żyta jarego kop cztery, ję-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "235",
        "pagina": "pag. 115v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy); Józef Troyczak (Uczciwy); Jakub Zysko (nieboszczyk)"
        ),
        "kategoria": "Dekret działowy braci Troyczaków (ciąg dalszy)",
        "opis_sprawy": (
            "Dokończenie rozliczenia ruchomości i zbóż między Wojciechem i Józefem Troyczakami (jęczmień, owies, groch, tatarka, proso, odzież, sprzęty domowe, sprzedaż wołów za 75 zł, klaczy za 31 zł, krowy za 30 zł, wieprzów za 36 zł — razem 172 zł; rachunek Wojciecha 89 zł 27 gr, różnica 79 zł 18 gr); sąd nakazuje Wojciechowi zapłacić Józefowi 18 zł z wieprzów, wydziela mu 6 zagonów pszenicy i 2 kopy żyta oraz dzieli grunty i zabudowania wraz z pustką obciążoną długiem 30 zł po Jakubie Zyśku (dokończenie na pag. 116)."
        ),
        "kwoty_i_podatki": "172 zł (sprzedaż inwentarza), 89 zł 27 gr (wydatki Wojciecha), 79 zł 18 gr (różnica), 18 zł (dla Józefa), 30 zł (dług na pustce)",
        "transkrypcja": (
            "115v\n"
            "...czmienia kop ośm, owsa kop trzy, grochu patrony kopy, tatarki kop pięć, prosa półkorca, spódnica sukienna iedna stara, kożuch stary, burka iedna czarna, pierzyna iedna, poduszka iedna, prześcieradło konopne, kabat czerwony, skrzynia wielka iedna, skrzyńka mała iedna, beczek kapuśnianych dwie, drobnych statków czternaście na usypanie. Item pretensya Józefa do Woyciecha że wołów przedał parę za złotych siedmdziesiąt pięć, klacz za złotych trzydzieści y ieden, krowę za złotych trzydzieści, wieprzów za złotych trzydzieści sześć, za przedanie facit złotych sto siedmdziesiąt dwa, na te pretensye pokazał Woyciech rachunek przeciw Józefowi bratu swemu żyta kop trzy y łowem wołów rachunek złotych sto siedmdziesiąt dwa, rachunek pokazał Woyciech przyczynionych złotych ośmdziesiąt dziewięć y groszy 27, sprzecznych zło 79 gr 18. Stron przesłuchawszy ich kontrowersyą y dobrze strutynowawszy te pieniądze co są przyznane y sąd ich przyniosł na sprzeczne by zaś powinien był Woyciech sumieniem poprawić jako tę sprawiedliwie wyeksperował, swoym juramentem a dla obrazy Pana Boga Woyciecha Sąd darował, iednak nakazuie Sąd aby dał z wieprzaków Woyciech Józefowi złotych 18 ponieważ są z wspólnego zboża wykarmione. Zbożne zaś pretensye które są wyżey opisane te Sąd umarza, iednak nakazuie Woyciechowi aby dał Józefowi pszenice na zapomóżnicę korci dwie, także da Bóg doczekać tey pszenice co ma Woyciech zasianey stawać dwoie tey pszenice aby dał na pustki zagonów sześć, y żyta kop dwie które są wspólne na polu Bartoszkowskim. W gruntach zaś Sąd między niemi takowe rozporządzenie między niemi czyni: Woyciechowi kwatera pierwsza siedziana od miedzy Bartoszkowskiey y z chałupą we wszystkim także y chlew co przy stodole stoi, Józefowi zaś druga na którey stodoła stoi Józefowi założyć, także druga zaś pustka na którey iest dług legowany testamentem nieboszczyka Jakuba Zyśka zło 30 zaś sama..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "236",
        "pagina": "pag. 116",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy); Józef Troyczak (Uczciwy); Maciej Fruga (Uczciwy); "
            "Kazimierzowa Tokarczykowa (Uczciwa, pozwana); Zofia Rymarzówna (aktorka, porzuciła dziecko); "
            "Mieszczanin urzędowski; Żona mieszczanina urzędowskiego; Antoni Janczyk (świadek); Kazimierz Rachoń (świadek)"
        ),
        "kategoria": "Dekret działowy (zakończenie) / Dekret w sprawie porzuconego dziecka w Urzędowie",
        "opis_sprawy": (
            "Dwa dekrety z marca 1742 r.: 1) dokończenie dekretu działowego braci Troyczaków (Józef ma spłacić dług Bractwu Różańcowemu, podział bydła, sprzedaż odzieży na Mszę Św., kara 6 grzywien do Kaplicy Różańca Św. i 4 grzywny sądowi za zniewagę urzędu przez Wojciecha, vadium 30 grzywien i 4 niedziele za kłodą); "
            "2) dekret z środy przed Niedzielą Męki Pańskiej 1742 r. w sprawie Kazimierzowej Tokarczykowej i Zofii Rymarzówny o dług (9 zł 8 gr vs 10 zł 15 gr) — sąd nakazuje Tokarczykowej oddać 3 zł na rzecz mieszczanina urzędowskiego, którego żona przez 3 niedziele karmiła piersią dziecko podrzucone przez Zofię (świadkowie Antoni Janczyk i Kazimierz Rachoń — dokończenie na pag. 116v)."
        ),
        "kwoty_i_podatki": "6 grzywien (kaplica) + 4 grzywny (sąd), vadium 30 grzywien (Troyczakowie); 10 zł 15 gr / 9 zł 8 gr, 3 zł (dla mieszczanina urzędowskiego)",
        "transkrypcja": (
            "116.\n"
            "...się dostaie Józefowi z którey kwatery ma zanieść dług do Bractwa Matki Nayświętszey Różańcowey w Krasniku, bydłem zaś powinni się kontentować które maią według komplanacyi pierwszey y statkami iako rolnemi iako też y domowemi. Inne zaś fanty jako to spódnica, kożuch, burka, prześcieradło, y kabat te rzeczy maią być sprzedane y oddane pieniądze na Mszę Świętą. Pierzyna zaś y poduszka to maią dostać według komplanacyi. Także bydło póki tylko razem będzie w stodole aby wspólnie z tey stodoły bydłu dawali aż do wiosny iako y nawozem powinni się będą podzielić wpół. Za postpozycyą zaś sądu dnia wczorayszego y ludzi których był zaprosił Woyciech Troyczak tudzież za obrazę Pana Boga który na tym stole stał a on w piękny pięścią uderzył za to ma dać grzywien sześć do Kaplice Różańca Świętego grzywien sześć y sądowi cztery, koszta prawne które spendowali z obu stron to Sąd umarza. Napotym zaś która by strona temu dekretowi kontrawencyą uczyniła ma dać grzywien trzydzieści per medium Parti et Judicio y więzienia za kłodą siedzieć niedziel cztery, o których zaś szkodach u Uczciwego Macieia Frugi maią pomienieni Troyczakowie wolne prawo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Dominicam Passionis pxa Anno Dni 1742\n"
            "W sprawie y Akcyi z Uczciwą Kazimierzową Tokarczykową ratione długu złotych dziesięciu y gr 15 które pretenduie Zofia Rymarzówna, a Kazimierzowa Tokarczykowa przyznaje tylko złotych dziewięć y groszy osm. Sąd nakazuie z tych pieniędzy Kazimierzowa Tokarczykowa dała w przyszłą niedzielę złotych trzy, które to złote trzy będą oddane Mieszczaninowi Urzędowskiemu na koszt który miał żony szukać pomienioney Zofii która była podrzuciła dziecię swoie temusz mieszczaninowi y to dziecię przez niedziel trzy karmiła piersiami żona tegoż mieszczanina. Antoni Janczyk y Kazimierz Rachoń..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "237",
        "pagina": "pag. 116v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Antoni Janczyk (świadek); Kazimierz Rachoń (świadek); Zofia Rymarzówna; Kazimierzowa Tokarczykowa (Uczciwa); "
            "Tomasz Młynarczyk; Mieszczanin urzędowski; "
            "Józef Jazdzyk (Sławetny, kwitujący); Zofia Jazdzykowa (małżonka Józefa, kwitująca); "
            "Regina Gajowczykowa [Reina Gajowczykowa] (wdowa ze wsi Budzynia, kwitująca); Wawrzyniec Jeż [Wawrzyniec Jeś] (Uczciwy, kwitowany); "
            "Jakub Latoszowicz (Uczciwy, aktor); Józef Gajda (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret (zakończenie) / Kwitacja z 10 zł / Dekret o owies",
        "opis_sprawy": (
            "Trzy wpisy z marca 1742 r.: 1) dokończenie sprawy Zofii Rymarzówny i Kazimierzowej Tokarczykowej (grzywna dla Antoniego Janczyka, polecenie dla Tomasza Młynarczyka zachowania Zofii w domu); "
            "2) kwitacja z piątku przed Niedzielą Męki Pańskiej 1742 r. złożona przez Sławetnego Józefa Jazdzyka z żoną Zofią i Reginę Gajowczykową wdowę ze wsi Budzynia dla Uczciwego Wawrzyńca Jeża z odbioru 10 zł za kwaterę pola Pilachowską; "
            "3) początek dekretu w sprawie Jakuba Latoszowicza przeciw Józefowi Gajdzie o zasiew owsa na niwie i czynsz (dokończenie na pag. 117)."
        ),
        "kwoty_i_podatki": "1 grzywna (A. Janczyk); 10 zł (kwitacja dla W. Jeża)",
        "transkrypcja": (
            "116v\n"
            "...Rachoń którzy wiedzieli dobrze o tym że dziecię podrucono było w Urzędowie a na tę Zofią Rymarzównę porozumienie było a ona była u nich y iey rzeczy mieli u siebie a znać nie dali przy którey rekwizycyi z Urzędowa był Antoni Janczyk za to ma dać po grzywnie sądowi y na więzienie dobrowolnie maią iść w którym maią siedzieć póki nie uspokoig w grzywnach. Tomaszowi Młynarczykowi także Sąd nakazuie ażeby tę Zofią Rymarzównę u siebie w domu konserwował do czasu pewnego także y Kazimierzowa Tokarczykowa ażeby się starała oto aby tę Zofią Rymarzównę w krótkim czasie a naydaley po jarmarku kwietnim gdyż iest na teraz potrzebna.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Dominicam Passionis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Józef Jazdzyk z Zofią Małżonką swoią y Reina Gajowczykowa Wdowa ze wsi Budzynia ci pomienieni odebrali od Uczciwego Wawrzyńca Jesia złotych dziesięć z dekretu przysądzonych sub Actu Feria Quarta ante Dominicam Oculi pxa Anno Dni 1742 z kwatery pola nazwaney Pilachowska z których odebrania wiecznemi czasy kwituią iako iusz nie maią y mieć nie będą potomkowie żadney pretensyi na co dla lepszey wagi rękami swemi iako pisać nieumiejący znaki krzyża śgo tego położyli:\n"
            "Reina Gajowczykowa +\n"
            "Zofia Jazdzykowa +\n"
            "Ja zaś będący praesens przy tey kwitacyey krzyż kładę Józef Jazdzyk +\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Latoszowiczem Aktorem a Pozwanym Uczciwym Józefem Gajdą ato ratione owsa którego był pozwany wziął od Aktora targiem a potym mu go oddał. Item strony owsa zasianego na niwce Czan-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "238",
        "pagina": "pag. 117",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jakub Latoszowicz (Uczciwy, aktor); Józef Gajda (Uczciwy, pozwany); "
            "Wawrzyniec Jeż [Wawrzyniec Jeś] (Uczciwy, odbiorca intromisji); Maryanna Raganowa [Łaganowa] (niegdy zmarła); "
            "Regina Gajowczykowa [Reina Gajowczykowa] (Pracowita); Józef Jazdzyk (Sławetny); Zofia Jazdzykowa; "
            "Jan Czołej (Uczciwy, strona); Mikołaj Nowaczek (Uczciwy, strona)"
        ),
        "kategoria": "Dekret o owies / Intromisja kwatery Pilachowskiej / Dylacja",
        "opis_sprawy": (
            "Trzy wpisy z marca 1742 r.: 1) dokończenie dekretu w sprawie Jakuba Latoszowicza przeciw Józefowi Gajdzie o zasiew owsa na niwie i czynsz (z 9 zł potrącono 4 zł czynszu i podatku, 5 zł do zwrotu po jarmarku urzędowskim); "
            "2) intromisja na kwaterę pola zwaną Pilachowska zapisaną testamentem przez Maryannę Raganową Wawrzyńcowi Jeżowi po spłaceniu 10 zł Reginie Gajowczykowej oraz Józefowi i Zofii Jazdzykom; "
            "3) początek dylacji z soboty przed Niedzielą Męki Pańskiej 1742 r. w sprawie Jana Czołeja i Mikołaja Nowaczka o ćwierć Starobratowską na Przedmieściu Zarzeczu (dokończenie na pag. 117v)."
        ),
        "kwoty_i_podatki": "9 zł (4 zł czynszu i podatku + 5 zł do zwrotu); 10 zł (spłata w intromisji)",
        "transkrypcja": (
            "117.\n"
            "...nowiczowskiey któren owies miał być zbierany, na któren owies Aktor orał a ziarno było pozwanego a zawleczenie spolne było, do którego zbierania posłał z pola przesyłał ażeby go zżąć a on odpowiedział że czasu nie miał co widząc pozwany że się szkoda w nim działa tak w stojącym tak y w leżącym, za czym nie czekaiąc na Aktora sam ten owies iako zasiał tak y zbierał swoiem kosztem. Sąd między stronami sprawy wyrozumiawszy nakazuie Aktorowi aby sobie z tych złotych dziewięciu wytrącił za oranie czynsz y podatek złotych cztery które Aktor winien pozwanemu, złotych zaś pięć ma oddać Aktor pozwanemu po Jarmarku Urzędowskim to iest po Przewodniey Niedzieli w pierwszym tygodniu.\n"
            "Sub Eodem Actu\n"
            "Intromissya na kwaterę pola nazwaney Pilachowska którą kwaterę zapisała testamentem niegdy zmarła Maryanna Raganowa Uczciwemu Wawrzyńcowi Jesiowi, z którey kwatery według dekretu sub Actu Feria Sexta ante Dominicam Oculi pxa Anno Dni 1742 tenże pomieniony Jeś oddał złotych dziesięć Pracowitey Reinie Gajowczykowey wdowie y Sławetnemu Józefowi Jazdzykowi y Zofii małżonce iego z których odebrania pracowita pomieniona Reina Gajowczykowa y Józef Jazdzyk z Zofią małżonką swoią siostrzenicą teyże Reiny Gajowczykowey wiecznemi czasy kwitowali, ta zaś kwatera leży między miedzą z iedney a z drugiey strony Latoszowskiemi ćwierciami.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi ante Dominicam Passionis pxa Anno Dni 1742\n"
            "Między Uczciwemi Janem Czołejem y Mikołaiem Nowaczkiem upominaiącymi się o ćwierć nazwaną Starobratkowską na Przedmieściu Zarzeczu leżącą w tey sprawie daie się dylacya do dalsze-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "239",
        "pagina": "pag. 117v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jan Czołej (Uczciwy); Mikołaj Nowaczek (Uczciwy); Anna Nowaczkowa (matka Mikołaja); Łukasz Starobrat (nieboszczyk); "
            "Tomasz Młynarczyk (Uczciwy, aktor); Kazimierz Rachoń (Uczciwy, pozwany); "
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, świadek); Augustyn Piotrowczyk (Uczciwy, świadek)"
        ),
        "kategoria": "Dylacje / Dekret o szkodę w pszenicy / Początek zeznania genealogicznego",
        "opis_sprawy": (
            "Cztery wpisy z marca 1742 r.: 1) dokończenie dylacji Jana Czołeja i Mikołaja Nowaczka o ćwierć Starobratowską; "
            "2) dylacja w sprawie Tomasza Młynarczyka przeciw Kazimierzowi Rachoniowi o pszenicę jarą w snopkach; "
            "3) dekret z poniedziałku przed Niedzielą Palmową 1742 r. w sprawie Tomasza Młynarczyka przeciw Kazimierzowi Rachoniowi o szkodę w snopku pszenicy przez woły i o żyto (grzywna za parobka); "
            "4) początek zeznania na instancję Mikołaja Nowaczka i Anny matki jego (po nieboszczyku Łukaszu Starobracie) złożonego przez Stanisława Kilianka i Augustyna Piotrowczyka z Zarzecza (dokończenie na pag. 118)."
        ),
        "kwoty_i_podatki": "1 grzywna (za parobka K. Rachonia)",
        "transkrypcja": (
            "117v\n"
            "...go czasu ażeby ludzi starych y wiadomych stawili dla informacyi sądu czyia była y który by był z nich bliższym sukcesorem do tey ćwierci.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Młynarczykiem Aktorem sprawy a Pozwanym Uczciwym Kazimierzem Rachoniem ato ratione pszenice jarey w snopku który zastał Aktor przed wrotami pozwanego, co się pozwany wymawia że nie kazałem parobkowi aby skąd, także y Aktor mówi siłę mu mogło zginąć snopków za czym Sąd daie dylacyą aż do poniedziałku blisko przyszłego aby Aktor przelachował pszenice siłę iey miał y siłę by mu mogło nie dostawać y z gotowością maią strony pod tymże terminem stanąć bez pozwu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Dominicam Palmarum pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Młynarczykiem Aktorem a Pozwanym Uczciwym Kazimierzem Rachoniem ato ratione pszenice jarey snopka który zastał Aktor u wrot pozwanego który powiada że mój parobek wziął nocnym sposobem na boisko słomą która potargana była y to powiada żem mu nie kazał brać. Item tenże Aktor powiada że mu zginęło snopków 10 na które żyto Aktor nie ma dokumentu y nie wie kto by mu go wziął. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby za pszenice czyli snopek czyli pół snopka który zastał u wołów lubo się wymawia że parobkowi nie kazał iednak ma dać za parobka swego Aktorowi grzywnę iednę y żeby się przy sądzie przeprosili. O żyto zaś ponieważ Aktor nie ma dokumentu kto by miał wziąć o które żyto jurament by powinna była wykonać albo Aktorowa strona albo pozwana więc to żyto Sąd umarza dla obrazy Pana Boga.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Mikołaia Nowaczka y Anny Matki iego która była za nieboszczykiem Łukaszem Starobratem z którym syn iest ieden, zaproszeni są Uczciwi Stanis-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "240",
        "pagina": "pag. 118",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy z Zarzecza, świadek); Augustyn Piotrowczyk (Uczciwy z Zarzecza, świadek); "
            "Wojciech Kostka [Wojciech Starobrat] (starszy brat, nieboszczyk); Szymon Kostka [Szymon Starobrat] (młodszy brat, nieboszczyk); "
            "Wojtkówna (żona Wojciecha Kostki); Córka Wojciecha Kostki; Szymon Sałamon (poddany ze Skokowa); "
            "Małochowa [Małoszkowa?] (wdowa, żona Szymona Kostki, siostra A. Piotrowczyka); Łukasz Starobrat (syn Szymona, nieboszczyk); "
            "Anna Nowaczkowa (żona Łukasza, potem Mikołaja Nowaczka); Wawrzyniec Starobrat (syn Łukasza i Anny); "
            "Mikołaj Nowaczek (Uczciwy); Jan Czołej (Uczciwy); Żona Jana Czołeja (ciotka rodzona Wojciecha?); "
            "Józef Jazdzyk (Sławetny, świadek); Paweł Wiątek [Paweł Wiązek?] (Uczciwy, świadek); "
            "Jan Boguta (Uczciwy, rzemieślnik kunsztu szewskiego); Pawłowski (kwitujący)"
        ),
        "kategoria": "Zeznanie genealogiczne rodu Kostków-Starobratów / Kwitacja z pobicia",
        "opis_sprawy": (
            "Dwa wpisy z marca 1742 r.: 1) obszerne zeznanie Stanisława Kilianka i Augustyna Piotrowczyka z Zarzecza rekonstruujące genealogię braci Kostków-Starobratów (Wojciech i Szymon Kostkowie przezwani Starobratami; pochodzenie potomków Szymona: Łukasza Starobrata, jego żony Anny i wnuka Wawrzyńca Starobrata oraz roszczenia Jana Czołeja; świadkowie Czołeja: Józef Jazdzyk i Paweł Wiątek); "
            "2) kwitacja z wtorku przed Niedzielą Palmową 1742 r. podpisana przez Pawłowskiego darującego Janowi Bogucie przedmieszczaninowi i szewcowi kraśnickiemu przetrącenie nogi kijem."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "118.\n"
            "...ław Kilianek y Augustyn Piotrowczyk Przedmieszczanie z Przedmieścia Zarzecza na zeznanie którzy takowe słowa zeznali dobrowolnie y chcą juramentem poprawić iako to iest prawdziwie te zeznanie niżey wyrażone. Iż było dwóch braci rodzonych nazwiskiem Kostków [Kostka] którzy przezwali się z Łąki [z Luomu?], starszy brat Wojciech, drugiemu bratu młodszemu było imię Szymon któremu iusz przezwiska do śmierci nie odmieniali y pomarł starym bratem. Woyciech starszy brat ożenił się z Woytuchówną [Woytkówną], spłodził córkę która była za Szymonem Sałamonem z którym Sałamonem były dzieci ale pomarły, który to Sałamon był poddany z Skokowa y córkę swego wzięli byli do Skokowa. Drugi brat młodszy Szymon ożenił się z wdową Małochową [Małoszkową?] siostrą Augustyna Piotrowczyka z którą miał syna Łukasza który się ożenił z Anną a teraźniejszego małżeństwa Mikołaia Nowaczka małżonką z której iest syn Wawrzyniec. Tenże Woyciech starszy brat miał ćwierć na Zarzeczu nazwaną Starobratowską, do którey ćwierci sukcesorowie odzywaią się Jana Czołeia małżonka którey była ciotka rodzona Woyciecha. Ten zaś Wawrzyniec wnuk Szymona Starobrata iako o stryjowiznę stara się, które zeznanie było z obuch stron, z strony Mikołaia Nowaczka wyżey pomienieni, a z strony zaś Jana Czołeia byli Sławetny Józef Jazdzyk y Uczciwy Paweł Wiątek [Wiązek?].\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Dominicam Palmarum pxa Anno Dni 1742\n"
            "Niżey na podpisie wyrażony zeznaię tym skryptem moim że ia maiąc nogę przetrąconą nogę kijem przez Uczciwego Jana Bogutę Przedmieszczanina krasnickiego Rzemieślnika Kunsztu Szewskiego któremu nie tak dla użytku iakiego ale dla miłości Pana Boga to moie okaleczenie daruię y nie powinienem się upominać już więcey ani żadney pretensyi mieć do niego nie tylko ia sam moią osobą ale y nikt inny z moich krewnych na co się podpisuię własną ręką moią:\n"
            "Pawłowski [podpis]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "241",
        "pagina": "pag. 118v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Chaim Moskowicz (Starozakonny, obywatel kraśnicki, kwitujący); Stanisław Kilijanek [Stanisław Kilianek] (Uczciwy, kwitowany); "
            "Anna Banczonka (pasierbica Wawrzyńca Jazdzyka, obwiniona); Wawrzyniec Jazdzyk (Uczciwy, ojczym Anny); Żołnierz"
        ),
        "kategoria": "Kwitacja z długu / Dekret obyczajowy (chłosta i kara pieniężna)",
        "opis_sprawy": (
            "Trzy wpisy z marca/kwietnia 1742 r.: 1) kwitacja z wtorku po Zwiastowaniu NMP 1742 r. Starozakonnego Chaima Moskowicza dla Uczciwego Stanisława Kilianka ze wszystkich długów (z podpisem hebrajskim); "
            "2) dekret obyczajowy z czwartku po Zwiastowaniu NMP 1742 r. w sprawie nierządu Anny Banczonki (pasierbicy Wawrzyńca Jazdzyka) z żołnierzem — sąd nakazuje ojczymowi zapłacić po 3 grzywny do Kaplicy Różańcowej i sądowi oraz 2 dni więzienia, a Annie wymierzyć po 50 plag przez trzy piątki; "
            "3) nagłówek z poniedziałku przed niedzielą Cantate 1742 r."
        ),
        "kwoty_i_podatki": "3 grzywny (Kaplica Różańcowa) + 3 grzywny (sąd)",
        "transkrypcja": (
            "118v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Annuntiationis Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Starozakonny Chaim Moskowicz Obywatel krasnicki wyrażliwemi słowy wyznał że ia maiąc dług u Uczciwego Stanisława Kilianka w którym długu mnie uspokoił y iusz nie mam do niego po dzień przed Switaną w Roku niniejszym 1742 żadney pretensyi, także karta inquantum by się znalazła do tego dnia y roku iako wyżey ta karta żadnego nie powinna mieć waloru y płacić na nic powinien będzie pomieniony Stanisław Kilianek na co swą ręką podpisuię się:\n"
            "[podpis hebrajski Chaima Moskowicza]\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Festum Annuntiationis Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "Będąc obwinioną Anna Banczonka pasierbica Uczciwego Wawrzyńca Jazdzyka którą zbaga pytano z kim by ten występek uczyniła, odpowiedziała że z żołnierzem, za który występek Sąd nakazuie aby oyciec iey [oyczym] dał do Kaplice Różańcowey w Krasniku grzywien trzy y sądowi drugie trzy y więzienia dwa dni siedzieć a to że widząc co się w domu dzieie powinien temu zabiegać aby obrazy Pana Boga nie było, a jeżeli temu rady nie może dać to powinien dać znać do Urzędu. Ta zaś Anna po połogu iak tylko ozdrowieie powinna będzie wziąć plag po pięćdziesiąt przez trzy piątki.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Dominicam Cantate pxa Anno Dni 1742"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "242",
        "pagina": "pag. 119",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jan Morel (Sławetny, manifestant); Żona Jana Morela; "
            "Jan Okoń (Sławetnie Urodzony, syn Mikołaja Okonia, pozwany); Antoni Okoń (Sławetnie Urodzony, syn Mikołaja Okonia, pozwany); "
            "Mikołaj Okoń (Sławetny, ojciec Jana i Antoniego); "
            "Bartłomiej Zdyb (Uczciwy, strona); Marcin Zdyb (Uczciwy, brat Bartłomieja, strona); "
            "Antoni Tokarczyk (Uczciwy, strona); Zofia Tokarczykowa (małżonka Antoniego, wdowa po Józefie Zdybiu); "
            "Józef Zdyb (niegdy zmarły)"
        ),
        "kategoria": "Manifestacja o najście i duszenie / Kompromis wieczysty na Górach",
        "opis_sprawy": (
            "Dwa wpisy z kwietnia/maja 1742 r.: 1) manifestacja Sławetnego Jana Morela przeciw Sławetnie Urodzonym Janowi i Antoniemu Okoniom synom Mikołaja Okonia o dwukrotne najście na dom własny, wyzwiska ('ty wypędzelencze'), oderwanie żony oraz duszenie manifestanta za gardło przez Jana Okonia (z zatrzymaniem czapki i pasa na dowód); "
            "2) początek kompromisu wieczystego z środy przed niedzielą Cantate 1742 r. między braćmi Bartłomiejem i Marcinem Zdybiami a Antonim Tokarczykiem i jego żoną Zofią (wdową po zmarłym Józefie Zdybiu) o ćwierć pola Zdybiowską na Przedmieściu Górach z chałupą, stodołą i olejarnią (dokończenie na pag. 119v)."
        ),
        "kwoty_i_podatki": "Brak (zapisy kwot w dokończeniu na pag. 119v)",
        "transkrypcja": (
            "119.\n"
            "Przed tymże Urzędem oboim osobiście stanąwszy Sław: Jan Morel z Wielkim Żalem Manifestował się przeciw Sławetnie Urodzonym Janowi y Antoniemu Okoniom Synom Mikołaia Okonia którzy manifestanta nie piwszy z niemi ani żadney okazyi dawszy im naszli w domu iego własnym y słowy nieuczciwemi lżyli 'ty wypędzelencze' żonę oderwali manifestantowi y manifestanta za gardło wziąwszy Jan Okoń dusił który pokazał gardło czerwone gdzie palcami trzymał, którym dla świadectwa lepszego kazał w domu swoim onym dać sobie iednemu czapkę a drugiemu pas co sami dobrowolnie dali a powtórne naście w domu swoim naście y zbytkowanie ich aż gwałtu manifestant wołał na co manifestant ma świadectwo iako dwa razy iego domostwo nachodzili którym za pierwszym naściem unikał y nic nie mówił aż za drugim naściem gwałt się na nich skarżył.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Dominicam Cantate pxa Anno Dni 1742\n"
            "Między Uczciwymi Bartłomiejem y Marcinem Zdybiami Bracią Rodzonemi z iedney a między Uczciwym Antonim Tokarczykiem y Małżonką iego a pierwszego małżeństwa niegdy zmarłego Józefa Zdybia pomienionych Zdybiów bratową z drugiey strony stał się wiecznemi czasy y wniweczem nieodmienny kompromis w niżey opisany sposób. Iż maiąc pomieniony Tokarczyk z Zofią małżonką swoią Dekretami Urzędnemi przysądzoną ćwierć pola Zdybiowską na Przedmieściu Górach leżącą po nieboszczyku Józefie Zdybiu tey Zofii pierwszego małżeństwa małżonku y testamentem od niegoż teyże wiecznemi czasy zapisaną oraz y pobudynki na teyże ćwierci iako to chałupę, stodołę y oleyarnią. Ciż pomienieni Bartłomiey y Marcin Zdybiowie o tę ćwierć y o pobudynki oboie pomienionych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "243",
        "pagina": "pag. 119v",
        "data_rok": "1742 (wzm. 1743)",
        "osoby_i_podmioty": (
            "Antoni Tokarczyk (Uczciwy); Zofia Tokarczykowa (małżonka Antoniego); "
            "Bartłomiej Zdyb (Uczciwy); Marcin Zdyb (Uczciwy); "
            "Szymon Marszałek (komplanator); Stanisław Kilijanek [Stanisław Kilianek] (komplanator); "
            "Jakub Troyczak (komplanator); Jan Kępka (komplanator)"
        ),
        "kategoria": "Kompromis wieczysty Zdybiów i Tokarczyków (zakończenie)",
        "opis_sprawy": (
            "Dokończenie kompromisu wieczystego w sprawie ćwierci Zdybiowskiej na Górach (aby nie pociągać sprawy do Najwyższych Sądów Trybunału Zamoyskiego): komplanatorowie nakazują Antoniemu i Zofii Tokarczykom dopłacić Bartłomiejowi i Marcinowi Zdybiom po 12 zł (Bartłomiejowi 11 zł i Marcinowi 12 zł za dwa tygodnie) oraz po 20 zł na Święto Trzech Króli w 1743 r., za co bracia Zdybiowie zrzekają się na zawsze praw do ćwierci i zabudowań. Podpisy i krzyże stron oraz komplanatorów (Szymon Marszałek, Stanisław Kilianek, Jakub Troyczak, Jan Kępka)."
        ),
        "kwoty_i_podatki": "11 zł (Bartłomiej Zdyb) + 12 zł (Marcin Zdyb) + 20 zł (na Trzech Króli 1743 r.)",
        "transkrypcja": (
            "119v\n"
            "...Antoniego Tokarczyka y Zofią Małżonków do Naywyższych Sądów Trybunału Zamoyskiego pociągać więc dla lepszey zgody y omieszkania do zgody obiedwie strony według uwagi komplanatorów niżey na podpisach wyrażonych którzy tak uważali ażeby Antoni Tokarczyk według dawnego dekretu iako by to przysądzono dać dwiema braci pomienionym Bartłomiejowi y Marcinowi Zdybiom po złotych iedenaście według tegoż dekretu uspokoił Bartłomieia w złotych 11 a Marcina ieszcze nie uspokoił za czym te złotych 12 tenże Antoni Tokarczyk z Zofią małżonką swoią maią oddać Marcinowi Zdybiowi od Aktu dzisiejszego za niedziel dwie. In vim zaś donacyi ciż komplanatorowie nakazali dationem tymże pomienionym Bartłomiejowi y Marcinowi Zdybiom złotych dwadzieścia na Święto Świętych Trzech Króli w roku przyszłym 1743 bez żadney kłotni z których odebrania kwitować będą powinni pomienionych Tokarczyków małżonków, którzy od Aktu dzisiejszego pomienieni Zdybiowie do wszelkiej wolności do ćwierci pola y żadney pretensyi budynków przypuszczają wiecznemi czasy nic sobie ani dziedzictwa do pomienioney ćwierci y pobudynków sukcesorom swoim nie zostawuiąc, ale na pomienionych Tokarczyków małżonków wlewają którym wolno będzie dać przedać darować y najlepszy pożytek iaki będą chcieli y swoim sukcesorom obracać bez żadney przeszkody żadnych osób tak pobliższych jako y odległych którą komplanacyą strony obiedwie kontentowały się y na to swemi rękami iako pisać nieumiejący znaki krzyża świętego położyli:\n"
            "Bartłomiey Zdyb +\n"
            "Marcin Zdyb +\n"
            "Antoni Tokarczyk +\n"
            "Zofia Tokarczykowa +\n"
            "Szymon Marszałek [podpis]\n"
            "Stanisław Kilianek +\n"
            "Jakub Troyczak +\n"
            "Jan Kępka +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "244",
        "pagina": "pag. 120",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Abca Arendarz (Starozakonny, arendarz kraśnicki, kwitujący); Pinkwas Dawidowicz (kwitowany); "
            "Eliasz Moskowicz (Starozakonny, kwitujący); Szachna Moskowicz (Starozakonny, kwitujący)"
        ),
        "kategoria": "Kwitacje długów pospólstwa kraśnickiego (6 kwietnia 1742)",
        "opis_sprawy": (
            "Trzy kwitacje długów pospólstwa kraśnickiego z 6 kwietnia 1742 r.: 1) Starozakonny Abca Arendarz kraśnicki kwituje pospólstwo (oraz Pinkwasa Dawidowicza) z odbioru ostatecznych 75 zł za wymiar i kolejnych 40 zł; "
            "2) Eliasz Moskowicz kwituje odbiór 24 zł i 5 zł długu od pospólstwa (podpis hebrajski); "
            "3) Szachna Moskowicz kwituje pospólstwo z odbioru długu i prowizji w swojej karcie (podpis hebrajski)."
        ),
        "kwoty_i_podatki": "75 zł + 40 zł (Abca Arendarz); 24 zł + 5 zł (Eliasz Moskowicz)",
        "transkrypcja": (
            "120.\n"
            "Sub Eodem Actu\n"
            "Odebrał Starozakonny Abca Arendarz Krasnicki od Pospólstwa ostatek długu który było pospólstwo winno za wymiar złotych siedmdziesiąt pięć Pinkwasowi Dawidowiczowi którego długu kwituie iako iusz nie winno pospólstwo na co się podpisał, temuż samemu Abci oddało pospólstwo złotych czterdzieści które się na iego dług należały inquantum by się karta miała wynaleźć iakaś od Abci na złotych naprzód siedmdziesiąt pięć za wymiar a druga karta na złotych czterdzieści te karty żadnego waloru nie powinny mieć: Abca Arendarz krasnicky.\n"
            "Eliasz Moskowicz odebrał od Pospólstwa długu swego przyznanego od pospólstwa złotych dwadzieścia cztery z których odebrania kwituie [podpis hebrajski Eliasza Moskowicza].\n"
            "Szachna odebrał na dług złotych pięć.\n"
            "Szachna Moskowicz odebrał swój dług od Pospólstwa który go pomieniony miał za prowizyą w karcie swey z którego kwituie y iusz żadney pretensyi do Pospólstwa nie ma na co się podpisuię do dnia 6 kwietnia w Roku 1742: [podpis hebrajski Szachny Moskowicza]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "245",
        "pagina": "pag. 120v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Katarzyna Jajczykowa (oskarżona o niecnotę); Jan Jajczyk (mąż Katarzyny); "
            "Marcin Ćwieka (Uczciwy, zastawiający); Zofia Ćwiekowa (małżonka Marcina, zastawiająca); "
            "Bartłomiej Rzadkowski (Uczciwy, biorący zastaw); Maryanna Rzadkowska (małżonka Bartłomieja)"
        ),
        "kategoria": "Dekret obyczajowy / Zastaw niwki Kępińskiej",
        "opis_sprawy": (
            "Dwa wpisy z kwietnia–maja 1742 r.: 1) dekret obyczajowy z piątku przed niedzielą Cantate 1742 r. skazujący Katarzynę Jajczykową za powtórny występek niecnoty na chłostę po 100 rózg publicznie na rynku przez dwa piątki i leżenie krzyżem przez dwie niedziele podczas prymarii w różańcu, a jej męża Jana Jajczyka (za brak należytej pieczy) na po 2 grzywny dla Kaplicy Różańcowej i sądu oraz 3 dni i 3 nocy więzienia za kłodą; "
            "2) zastaw z wtorku przed Dniami Krzyżowymi 1742 r.: Marcin i Zofia Ćwiekowie zaciągają u Bartłomieja i Maryanny Rzadkowskich 40 zł i puszczają im w zastaw niwkę Kępińską staje troje."
        ),
        "kwoty_i_podatki": "2 grzywny (Kaplica) + 2 grzywny (sąd) dla J. Jajczyka; 40 zł (zastaw niwki Kępińskiej)",
        "transkrypcja": (
            "120v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Cantate pxa Anno Dni 1742\n"
            "W sprawie niecnotliwey którą popełniła Katarzyna Jajczykowa o którey nie można opisać już powtórną taką niecnotliwą akcyą czynić maiąc męża z zgorszeniem tak wielu ludzi, za którą niecnotę ma być karaną przez dwa piątki po sto rózg publice na rynku aby wzięła y przez dwie niedziele publice aby krzyżem leżała podczas prymaryi w różańcu. Mąż iey Jan Jajczyk wiedząc dobrze o tey akcyi lubo na ten czas iey mężem nie był, ale teraz z nią ożeniwszy się powinien był ostrzem zliwości trzymać y tego pilnie postrzegać ażeby obrazy Pana Boga nie było y zgorszenia ludzi, za co ma dać do Kaplice Różańcowey tu w Krasniku grzywien dwie y sądowi grzywien dwie, więzienia za kłodą trzy dni y nocy trzy aby siedział.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Dominicam Rogationum pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Marcin Ćwieka y Zofia Małżonkowie słowy wyrażliwemi zeznali iż my zaciągnęliśmy na potrzebę naszą u Uczciwego Bartłomieja Rzadkowskiego y Maryanny małżonki iego złotych czterdzieści w którey summie puszczamy naszą niwkę Kępińską staje troie którey niwki pomienieni Rzadkowscy małżonkowie mocni będą zażywać póki tych 40 zł summa oddana nie będzie z tey zaś niwki według umowy przy Urzędzie płacić będzie czynsz dworski y podatki mieyskie pomienieni Ćwiekowie małżonkowie. Na co taką pomienioną summę wzięli y płacić czynsz y podatki podpisali się iako pisać nieumiejący własnemi rękami znaki krzyża świętego położyli Marcin Ćwieka + [i Zofia]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "246",
        "pagina": "pag. 120v (dublet mikrofilmu)",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Katarzyna Jajczykowa (oskarżona o niecnotę); Jan Jajczyk (mąż Katarzyny); "
            "Marcin Ćwieka (Uczciwy); Zofia Ćwiekowa; Bartłomiej Rzadkowski (Uczciwy); Maryanna Rzadkowska"
        ),
        "kategoria": "Dublet mikrofilmu / Dekret obyczajowy / Zastaw",
        "opis_sprawy": (
            "Powtórna klatka (dublet mikrofilmu) karty pag. 120v: dekret obyczajowy przeciw Katarzynie Jajczykowej i jej mężowi Janowi Jajczykowi oraz zapis zastawny Marcina i Zofii Ćwieków dla Bartłomieja i Maryanny Rzadkowskich na 40 zł."
        ),
        "kwoty_i_podatki": "2 grzywny + 2 grzywny; 40 zł",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 120v — pełna treść jak na skanie #245:]\n"
            "120v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Dominicam Cantate pxa Anno Dni 1742\n"
            "W sprawie niecnotliwey którą popełniła Katarzyna Jajczykowa o którey nie można opisać już powtórną taką niecnotliwą akcyą czynić maiąc męża z zgorszeniem tak wielu ludzi, za którą niecnotę ma być karaną przez dwa piątki po sto rózg publice na rynku aby wzięła y przez dwie niedziele publice aby krzyżem leżała podczas prymaryi w różańcu. Mąż iey Jan Jajczyk wiedząc dobrze o tey akcyi lubo na ten czas iey mężem nie był, ale teraz z nią ożeniwszy się powinien był ostrzem zliwości trzymać y tego pilnie postrzegać ażeby obrazy Pana Boga nie było y zgorszenia ludzi, za co ma dać do Kaplice Różańcowey tu w Krasniku grzywien dwie y sądowi grzywien dwie, więzienia za kłodą trzy dni y nocy trzy aby siedział.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Dominicam Rogationum pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Marcin Ćwieka y Zofia Małżonkowie słowy wyrażliwemi zeznali iż my zaciągnęliśmy na potrzebę naszą u Uczciwego Bartłomieja Rzadkowskiego y Maryanny małżonki iego złotych czterdzieści w którey summie puszczamy naszą niwkę Kępińską staje troie którey niwki pomienieni Rzadkowscy małżonkowie mocni będą zażywać póki tych 40 zł summa oddana nie będzie z tey zaś niwki według umowy przy Urzędzie płacić będzie czynsz dworski y podatki mieyskie pomienieni Ćwiekowie małżonkowie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "247",
        "pagina": "pag. 121",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Ewa Potokowiczowa (Sławetna, wdowa, sprzedająca); Mikołaj Kawka (Uczciwy, nabywca); Maryanna Kawkowa (małżonka Mikołaja, nabywczyni); "
            "Błażej Jędorcarz (sąsiad na Podlesiu); Stanisław Marszałek (sąsiad na Podlesiu); Szymon Marszałek (sąsiad na Podlesiu); "
            "Franciszek Potokowicz (Sławetny, burmistrz); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, burmistrz); "
            "Jan Morel (Sławetny, ławnik); Andrzej Sadowski (Sławetny, pisarz); Andrzej Surowiak (Opatrzny, sługa miejski); "
            "Saul Wigdorowicz (Niewierny, aktor); Żona Saula Wigdorowicza; Tomasz Młynarczyk (Uczciwy, pozwany); "
            "Bartłomiej Rzadkowski (Uczciwy, pozwany); JMć Pan Sawicz (sędzia); Strzałkowski [Serszatkowski?] (nieboszczyk)"
        ),
        "kategoria": "Intromisja na Podlesiu / Dekret z przysięgą w bożnicy na rodale",
        "opis_sprawy": (
            "Dwa wpisy z maja 1742 r.: 1) intromisja z poniedziałku przed niedzielą Exaudi 1742 r. na ćwierć pola zwaną Smorzyńską na Przedmieściu Podlesiu (między gruntami Błażeja Jędorcarza oraz Stanisława i Szymona Marszałków) sprzedaną przez Sławetną Ewę Potokowiczową wdowę Mikołajowi i Maryannie Kawkom za 32 zł z kosztami; "
            "2) dekret z środy przed niedzielą Exaudi 1742 r. w sprawie Niewiernego Saula Wigdorowicza przeciw Tomaszowi Młynarczykowi i Bartłomiejowi Rzadkowskiemu o sprzeczne 20 zł (z dekretu JMci Pana Sawicza) — nakaz przysięgi dla aktora w bożnicy na rodale, po której Tomasz Młynarczyk ma dopłacić 10 zł."
        ),
        "kwoty_i_podatki": "32 zł (cena ćwierci Smorzyńskiej); 20 zł / 30 zł / 10 zł 15 gr (spór Saula Wigdorowicza)",
        "transkrypcja": (
            "121.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Dominicam Exaudi pxa Anno Dni 1742\n"
            "Intromissya do ćwierci pola na Przedmieściu Podlesiu leżącey między miedzami z iedney strony Błażeia Jędorcarza z drugiey strony kwatery Sławetnego Szymona Marszałka y Stanisława, ta ćwierć pola nazwana Smorzyńska którą przedała Sławetna Ewa Potokowiczowa Wdowa Uczciwemu Mikołaiowi Kawce y Maryannie małżonce iego y ich sukcesorom za summę złotych trzydzieści dwa z kosztami na którey intromisyey byli Sław: Mężowie Franciszek Potokowicz y Adam Pefsoniak Burmistrze, Jan Morel Ławnik, Andrzej Sadowski Pisarz którzy po trzy obwoławszy według prawa przez Opatrznego Jędrzeia Surowiaka sługę mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Dominicam Exaudi pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem Aktorem a Pozwanemi Uczciwemi Tomaszem Młynarczykiem y Bartłomiejem Rzadkowskim ato ratione sprzecznych złotych dwudziestu z Tomaszem Młynarczykiem o złotych dziesięć przed dekretem W. JMci Pana Sawicza iako wiadomo było y iest urzędnikom że dawna iest sprzeczka zanim o te złotych dziesięć o które ma Tomasz Młynarczyk przysiąc iako w hanc juramenti rotham iako dał po złotych dwanaście po dwa razy Aktorowi a Aktor mu nie przyznawał tylko że dał złotych trzydzieści. Bartłomiey zaś Rzadkowski powiada że dał przy nieboszczyku Strzałkowskim [Serszatkowskim?] żonie Aktorowey złotych dziesięć a kwitu mu nie dała, ieszcze na dodatek tego powiada że nieboszczyk Strzałkowski wziął był z tych złotych dziesięciu groszy piętnaście a ona ich zgarnęła w fartuch więc ma na te złotych 10 Aktor każe przysiąc w Bożnicy na Rodale iako ich od niego nie brała po wykonanym juramencie Aktorczynym ma oddać Rzadkowski złotych dziesięć, który jurament maią wykonać Tomasz Młynarczyk iako y Aktor w piątek przyszły."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "248",
        "pagina": "pag. 121v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy, obdukujący); Jan Czołej (Uczciwy, obwiniony o pobicie); Brat Wojciecha Troyczaka (świadek); "
            "Andrzej Przybylski (Uczciwy, aktor); Augustyn Piotrowczyk (Uczciwy, pozwany); Kazimierz Kilijanek (niegdy zmarły); "
            "Jan Jasiewicz (niegdy zmarły); Franciszek Wyżowski [Franciszek Byżowski?] (właściciel połowy roli?); "
            "Mikołaj Okoń (Sławetny, sprzedający); Agnieszka z d. Adamówna [Agnieszka Okoniowa] (małżonka Mikołaja)"
        ),
        "kategoria": "Obdukcja pobicia / Dekret o zastaw na roli Jasiewiczowskiej / Zapis sprzedaży",
        "opis_sprawy": (
            "Trzy wpisy z maja/czerwca 1742 r.: 1) obdukcja z środy przed Trójcą Św. 1742 r. Wojciecha Troyczaka pobitego po plecach i prawym boku przez Jana Czołeja; "
            "2) dekret w sprawie Andrzeja Przybylskiego przeciw Augustynowi Piotrowczykowi o staje roli na ćwierci Jasiewiczowskiej (zastawione w 10 zł u zmarłego Kazimierza Kilianka i po zmarłym Janie Jasiewiczu) — aktor chce budować i ma zapłacić po 5 zł w dwóch ratach; "
            "3) początek zapisu sprzedaży z poniedziałku po Trójcy Św. 1742 r. dokonanego przez Sławetnych Mikołaja Okonia i Agnieszkę z d. Adamównę (dokończenie na pag. 122)."
        ),
        "kwoty_i_podatki": "10 zł (zastaw roli Jasiewiczowskiej: 5 zł + 5 zł) oraz 10 zł na drugim staju",
        "transkrypcja": (
            "121v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Dominicam Trinitatis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Woyciech Troyczak żalił się na Uczciwego Jana Czołeia iż na iego gruncie stołkiem w bok prawy wyciął y po plecach bił od którego bicia bok napuchły y na plecach raz napuchły, tenże pomieniony obdukant nosił krwią plucie ustami mówiąc że się ledwo zażyć może przy którey okazyi bicia był brat obdukanta y na to świadectwo ma.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Andrzejem Przybylskim Aktorem a Pozwanym Uczciwym Augustynem Piotrowczykiem ato ratione stajka roli na ćwierci Jasiewiczowskiey zastawnego w złotych dziesięciu u niegdy zmarłego Kazimierza Kilianka, na które złotych 10 pokazał pozwany kwit od zmarłego niegdy Jana Jasiewicza, a ponieważ na teyże ćwierci pomieniony Aktor zbudował się y chce być dziedzicem tey więc te złotych 10 z tego stajka aby spłacił Aktor pozwanemu ma teraz zaraz złotych pięć a drugie złotych 5 nowego po Bożym Ciele w piątek nazajutrz a tego zaś aby pozwany teraz ustąpił y już więcey go nie zasiewał, położenie zaś tego stajka które pozwany położył na zimę Sąd umarza za to że Aktor czynsz osep y dziesięcinę płacił. Na drugim stajku zaś co ma pozwany złotych dziesięć to stayko ma trzymać do dalszego czasu poki w aktach nie wynaydzie się dokument ponieważ się pozwany odwołał y powiada że w aktach są zapisane te złotych 10 które dał zbożem.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Trinitatis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem oboygim przysięgłym krasnickim osobiście stanąwszy Sławetny Mikołay Okoń y Agnieszka de gente Adamówna Małżonka iego zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym długiem onerowani z dobrym uważeniem y wyrażliwemi słowy wyznali iż oni swą własną..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "249",
        "pagina": "pag. 122",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Mikołaj Okoń (Sławetny, sprzedający); Agnieszka Okoniowa z d. Adamówna (sprzedająca); "
            "Stanisław Janczyk (Uczciwy, sąsiad za Bramą Lubelską); Jakub Wojciechowski (Uczciwy, nabywca); Maryanna Wojciechowska (małżonka Jakuba); "
            "Franciszek Dościdło (Sławetny, burmistrz); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, burmistrz); "
            "Jan Morel (Sławetny, ławnik); Andrzej Sadowski (Sławetny, pisarz); Andrzej Surowiak (Opatrzny, sługa miejski)"
        ),
        "kategoria": "Sprzedaż chałupy za Bramą Lubelską i kwitacja",
        "opis_sprawy": (
            "Dokończenie zapisu z poniedziałku po Trójcy Św. 1742 r.: Sławetni Mikołaj Okoń i Agnieszka z d. Adamówna sprzedają chałupę z ogrodem zwaną Żołybiowską [Żołędziowską?] za Bramą Lubelską na podwalu (koło chałupy Stanisława Janczyka) Uczciwemu Jakubowi Wojciechowskiemu i Maryannie małżonce jego za 100 zł (40 zł przy kontrakcie i 40 zł na św. Michała 1742 r. — co poświadczono dopiskiem o pełnej spłacie na dole strony)."
        ),
        "kwoty_i_podatki": "100 zł (cena chałupy: 40 zł + 40 zł na św. Michała 1742)",
        "transkrypcja": (
            "122.\n"
            "...chałupę y z ogrodkiem nazwaną Żołybiowską [Żołędziowską?] z ogrodem leżącą za Bramą Lubelską na podwalu koło chałupki z iedney Uczciwego Stanisława Janczyka z drugiey strony drogi pospolitey Uczciwemu Jakubowi Woyciechowskiemu y Maryannie małżonce iego y ich sukcesorom przedali dali darowali y wiecznemi czasy zrezygnowali za summę złotych sto y z kosztami na którą summę pomienieni kupcy przerzeczonym przedawcom dali złotych czterdzieści drugie zaś złotych czterdzieści według kontraktu y ugody między sobą przerzeczoni przedawcy deklaruią czekać pomienionym kupcom do święta Michała Świętego w Roku niniejszym 1742 których kupców lubo nie odebrali summy według ugody przedawcy przypuścili do wolney intromisyey na którey byli Sławetni Mężowie Franciszek Dościdło, Adam Pefsoniak Burmistrze, Jan Morel Ławnik, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeia Surowiaka Sługę Mieyskiego pod zieloną rózgą oddali. Waruią sobie pomienieni przedawcy ażeby bez żadney turbacyi y prawnych terminów były oddane złotych 40 według czasu naznaczonego których kupców do wiecznego zapisu na tę chałupę y ogródek przypuszczą po odebraniu złotych drugich czterdziestu pomienieni przedawcy. Na co dla lepszey wagi przedawcy iako iusz nie powinni będą słowa swego odmieniać y owszem kontraktu dotrzymać, tako y pomienieni kupcy według czasu naznaczonego złotych 40 oddać iako pisać nieumiejący swemi rękami znaki krzyża św. położyli:\n"
            "Mikołay Okoń +\n"
            "Jakub Woyciechowski +\n"
            "Według kontraktu wyżey opisanego oddał pomieniony Jakub Woyciechowski pomienionemu Mikołaiowi Okoniowi y Agnieszce małżonce iego złotych czterdzieści które miał oddać na świętego Michała z których odebrania y z tamtych złotych czterdziestu które przy kontrakcie odebrali kwituią wiecznemi czasy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "250",
        "pagina": "pag. 122v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Mateusz Proszek (Pracowity ze wsi Blinowa, obdukujący); Jakub Wygon (Pracowity ze wsi Blinowa, obwiniony o pobicie); "
            "Sebastian Czech (Pracowity ze wsi Blinowa, obwiniony o pobicie); Jacenty Haczyński [Jacenty Kaczyński?] (Pracowity ze wsi Blinowa, obwiniony o pobicie); "
            "Sebastian Piwko z przezwiskiem Szumera (Pracowity z Sulowa, obwiniony o pobicie); "
            "Franciszkowa Potokowiczowa (Sławetna, protestantka); Grzegorzowa Pilaszkiewiczowa (Sławetna, pozwana); "
            "Samson Majerowicz (Starozakonny, aktor); Franciszek Barankowicz (Uczciwy, młodzian, pozwany); Rodzice Franciszka Barankowicza (nieboszczyki)"
        ),
        "kategoria": "Obdukcja pobicia pod Blinowem / Protestacja o zniewagę / Sprawa o dług",
        "opis_sprawy": (
            "Trzy wpisy z czerwca 1742 r.: 1) obdukcja z soboty po Bożym Ciele 1742 r. Pracowitego Mateusza Proszka ze wsi Blinowa (rana w tyle głowy, podbite lewe oko, stłuczone plecy, prawa ręka i biodro), który oskarża Jakuba Wygona, Sebastiana Czecha i Jacentego Haczyńskiego z Blinowa oraz Sebastiana Piwkę zw. Szumerą z Sulowa o napaść kijmi na drodze do Blinowa na niwie Pańskiej zwanej Karpiecze; "
            "2) protestacja z piątku po Oktawie Bożego Ciała 1742 r. Sławetnej Franciszkowej Potokowiczowej przeciw Sławetnej Grzegorzowej Pilaszkiewiczowej o publiczne pomówienie o podpalenie miasta; "
            "3) początek dekretu w sprawie Starozakonnego Samsona Majerowicza przeciw Franciszkowi Barankowiczowi młodzianowi o 10 zł reszty długu (z 20 zł zaciągniętych przez jego zmarłych rodziców)."
        ),
        "kwoty_i_podatki": "10 zł (pozostałość z 20 zł długu Barankowiczów)",
        "transkrypcja": (
            "122v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi post Festum Corporis Christi pxa Anno Dni 1742\n"
            "Obductio Pracowitego Mathausza Proszka ze wsi Blinowa który takowe pokazał razy w tyle głowy rana na członek długa, oko lewe sine w koło napuchłe y krwią zaszłe, plecy od pasa y to na prawym ramieniu siniaków cztery krwią zaszłych, łopatki obiedwie y plecy aż do pasa sinie napuchłe y krwią zaszłe, ręka prawa od ramienia po łokieć sinia napuchła na lewey ręce na samym łokciu do krwi stłuczona z skóry zdarta, biodra prawa sinia y krwią zaszła, niżej bioder ciało wszystko dużo napuchłe y krwią zaszłe tenże pomieniony obdukant na wszystko ciało ustęknie a naybardziey na głowę od razów uderzonych, któremu pobiciu daie winę Pracowitym Jakubowi Wygonowi, Sebastyanowi Czechowi, Jacentemu Haczyńskiemu [Kaczyńskiemu?] tych trzech ze wsi Blinowa, także z Sulowa Sebastyan Piwka z przezwiskiem nazwany Szumera tego obdukanta chcieli bić w Krasniku w dzień Bożego Ciała ale im nie dano czynić chałasu aż mu zastąpili na drodze publiczney do Blinowa idącemu na niwie Pańskiey nazwaney Karpiecze y tam go stłukli kijmi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Octavam Corporis Christi pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetna Franciszkowa Potokowiczowa solennie się z wielkim żalem protestowała przeciw Sławetney Grzegorzowey Pilaszkiewiczowey iż ona zapomniawszy boiaźni Bożey y miłości bliźniego na protestantkę publice wołała 'że wy miasto spalicie y ciebie mogę wierować y spalić' na które słowa wywoływane protestantka ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Samsonem Majerowiczem Aktorem sprawy a Pozwanym Uczciwym Franciszkiem Barankowiczem Młodzianem ato ratione złotych dziesięciu winnych które byli zaciągnęli nieboszczykowie rodzice pozwanego u Aktora iako karta ich świadczy Aktorowi dana że byli zaciągnęli złotych dwadzieścia iż nieboszczykowie rodzice pozwanego oddali złotych dziesięć a drugie..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part9 + records_part10
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part10.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
