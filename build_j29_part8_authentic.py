#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 8 Jednostki 29 (skany 176-200 z 318, fol. 86r-97v, lata 1729-1733 oraz oblata sumariusza 1468-1641).
Łączy rekordy Partii 1-7 (#1-#175) z Partią 8 (#176-#200) i zapisuje 200 rekordów do main_data_j29_part8.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part7.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 175, f"Oczekiwano 175 rekordow z Partii 1-7, jest {len(prev_records)}"

part8_records = [
    {
        "nr_skanu": "176",
        "pagina": "fol. 86r",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Icek Pinkwasowicz (niewierny, z fol. 85v); "
            "Leybus Boruchowicz (starozakonny, z fol. 85v); "
            "Tomasz Zamoyski (T. Zamoyski, Ordynat / dziedzic)"
        ),
        "kategoria": "Dokończenie zamiany ławek / Rozkaz T. Zamoyskiego o dziesięcinę (15 zł)",
        "opis_sprawy": "Dokończenie zamiany ławek w Bóżnicy Kraśnickiej z fol. 85v (podpis hebrajski); poniżej kopia listu Tomasza Zamoyskiego (dat. w Stróży 16 października 1732 r.) do Starszych Synagogi Kraśnickiej nakazującego, aby na dyspartyment dziesięciny pieniężnej do Scholasterii Sandomierskiej z łanów miejskich (na których stoją domy, place, browary, ogródki i okopisko żydowskie) dołożyli 15 zł do Urzędu Miejskiego.",
        "kwoty_i_podatki": "15 zł polskich (udział Synagogi w dziesięcinie pieniężnej)",
        "transkrypcja": (
            "stronie swej ma od Icka Pinkwasowicza jako iest su-\n"
            "perius wyrażono w tejże księdze to miejsce alias ła-\n"
            "wka w męskiej szkole wzdłuż jej półczwartej ćwierci\n"
            "którą miejsce ma być jego własne Leybusia Borucho-\n"
            "wicza y jego sukcessorów teraz y na potem będących cza-\n"
            "sy wiecznemi na co dla wagi y zapisu jako na potem ża-\n"
            "dnego mieć między sobą nie będą mieli tak hałasu ani\n"
            "żadnych prawnych terminów ale już czasy wieczne-\n"
            "mi zgodę uczynili na to się swemi rękami własnemi pod-\n"
            "pisują. Quod Actis praesentibus Connotatum et Extraditum.\n"
            "[podpisy hebrajskie]\n"
            "Kopia Karty do Synagogi Kraśnickiej pisanej.\n"
            "Starsi Synagogi Kraśnickiej!\n"
            "Supplikowało do mnie Pospólstwo Chrześcijańskie Miasta Kraśni-\n"
            "ka iż na teraźniejszy Dyspartyment na Decymę Pienię-\n"
            "żną do Scholasteryi Sandomierskiej z łanów miejskich\n"
            "należącą nie chcecie się do Chrześcijaństwa nic przyłożyć.\n"
            "Zważywszy zaś że ta Decyma pieniężna z łanów miej-\n"
            "skich od kilkuset lat postanowiona, na których ła-\n"
            "nach tak domy y place browary y niektóre ogródki ja-\n"
            "ko też y okopisko Wasze znajdują się. Zaczem\n"
            "przychylając się ku słuszności, nakazuję abyście do\n"
            "dalszej dyspozycyi naszej dyspartyment wydany zło-\n"
            "tych piętnaście przyłożyli nie odwłócząc do Urzę-\n"
            "du Miejskiego oddali. Datt. w Stróży d. 16 8bris 1732do Anno.\n"
            "T. Zamoyski"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "177",
        "pagina": "fol. 86v",
        "data_rok": "1732",
        "osoby_i_podmioty": (
            "Leyba Zeldowicz (niewierny, dawny obywatel kraśnicki, teraz ulanowski); "
            "Abram Jozefowicz (niewierny, złotnik z Kraśnika, szwagier Leyby); "
            "Oszyja Moszkowic (niewierny, sąsiad w bóżnicy); "
            "Dawid Leyba (nieboszczyk, ojciec Leyzorowy, sąsiad); "
            "Doktorka alias Rabinowa (sąsiadka w bóżnicy białogłowskiej); "
            "Leybus Boruchowicz (starozakonny, nabywca); "
            "Saba Dawidowiczówna [? / Taba] (żona Leybusia Boruchowicza)"
        ),
        "kategoria": "Kwitacja z ławek w Bóżnicy Kraśnickiej (100 bitych talarów vadium)",
        "opis_sprawy": "Feria Secunda ante Festum Sancti Martini Episcopi Proxima 1732 — niewierny Leyba Zeldowicz (niegdyś kraśnicki, teraz ulanowski) ze szwagrem Abramem Jozefowiczem złotnikiem kraśnickim i siostrą swoją (żoną Abrama) zrzekają się wszelkich pretensji do ławek w męskiej i białogłowskiej szkole na rzecz Leybusia Boruchowicza i Saby Dawidowiczówny [? Taby] pod zakładem 100 bitych talarów na skarb (podpisy hebrajskie i polskie).",
        "kwoty_i_podatki": "100 bitych talarów na skarb (vadium)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Feria Secunda ante\n"
            "Festum Sancti Martini Episcopi Proxima 1732.\n"
            "Przed tenże Urząd Obojny przysięgły Kraśnicki personaliter\n"
            "stanąwszy Niewierny Leyba Zeldowicz obywatel quondam\n"
            "Kraśnicki a teraz Ulanowski z szwagrem swoim Abra-\n"
            "mem Jozefowiczem y siostrą tegoż Zeldowicza a mał-\n"
            "żonką Abrama Jozefowicza który to pomieniony Ley-\n"
            "ba Zeldowicz mając pretensyą do ławek jako w męskiej\n"
            "jako y białogłowskiej szkole, naprzód miejsce leżące\n"
            "gdzie przykazanie Boże iest, z drugiej strony Oszyi\n"
            "Moszkowica a quondam miejsce Dawida Leyby ojca\n"
            "Leyzorowego, item w białogłowskiej szkole miejsce leżące\n"
            "wedle miejsca Doktorki alias Rabinowej z drugiej stro-\n"
            "ny. Z których miejsc pomieniony Leyba Zel-\n"
            "dowicz z szwagrem swoim tak z swemi małżonka-\n"
            "mi jako y sukcessorami swemi teraz y na potem będą-\n"
            "cymi czasy wiecznemi pomienionego Leybusia Boru-\n"
            "chowicza y Sabę Dawidowiczównę y ich sukcessorów\n"
            "kwitują, nic sobie prawa ani własności ani swoim\n"
            "sukcessorom nie zostawując do tych ławek ale na\n"
            "pomienionego Leybusia Boruchowicza y Sabę Dawido-\n"
            "wiczównę małżonków y sukcessorów ich wlewają y do tej\n"
            "się submissowali jako już więcej żadnej pretensyi\n"
            "mieć nie będą pod zakładem sta bitych talarów które\n"
            "się obrócić mają na skarb.\n"
            "[podpisy hebrajskie]\n"
            "Y na to się podpisali swemi rękami Leyba Zeldowicz\n"
            "Abram Jozefowicz Złotnik z Kraśnika szwagier jego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "178",
        "pagina": "fol. 87r",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Maryachowa Tokarzowa [? / Maryasowa] (uczciwa, siostra Stanisława Biernatowicza); "
            "Wojciech Tokarz (sławetny, ławnik kraśnicki); "
            "Stanisław Biernatowicz (nieboszczyk, brat Maryachowej); "
            "Katarzyna Smoczanowczanka (nieboszczka, żona Wojciecha Tokarza); "
            "Szymon Tokarczyk (syn, nabywca ćwierci Bakalarzykowskiej); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, pisarz)"
        ),
        "kategoria": "Cesja ćwierci Bakalarzykowskiej synowi Szymonowi Tokarczykowi",
        "opis_sprawy": "Feria Quarta ante Dominicam in Albis Proxima 1733 — uczciwa Maryachowa [? Maryasowa] Tokarzowa (po bracie swym nieboszczyku Stanisławie Biernatowiczu) i sławetny Wojciech Tokarz ławnik (po zmarłej żonie Katarzynie Smoczanowczance) przekazują ćwierć roli nazwaną Bakalarzykowska synowi Szymonowi Tokarczykowi (obecni: Szymon Marszałek burmistrz, Wojciech Tokarz ławnik, Andrzej Sadowski pisarz; dokończenie na fol. 87v).",
        "kwoty_i_podatki": "Brak (cesja rodzinna z zastrzeżeniem ewentualnej spłaty współsukcesorów)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Cra-\n"
            "snicensi Feria Quarta ante Dominicam in Albis\n"
            "Proxima Millesimo Septingentesimo Trigesimo Tertio Anno.\n"
            "Przed tymże Urzędem Obojnym przysięgłym Kraśnickim\n"
            "personaliter stanąwszy Ucciwa Maryasowa Tokarzowa y\n"
            "Sławetny Wojciech Tokarz Ławnik którzy będąc bliski-\n"
            "emi sukcessorami ćwierci Bakalarzykowskiej tunc tem-\n"
            "poris nazwanej. A quondam była nieboszczyka Stanisława\n"
            "Biernatowicza y Maryanny Smoczanowczanki małżonków. Ciż\n"
            "wyżej wyrażeni jako Ucciwa Maryasowa Tokarzowa\n"
            "tak y Wojciech Tokarz. Naprzód będąc matką Symo-\n"
            "nowi synowi swemu y siostrą nieboszczyka rodzoną Stanisława Biernato-\n"
            "wicza już niebędąc sukcessorów bliższych do tej ćwierci\n"
            "jako Maryasowa Tokarzowa po bracie swym Stanisławie\n"
            "Biernatowiczu y drugi Wojciech Tokarz po swej żonie\n"
            "nieboszczce Katarzynie Smoczanowczance. Ciż pomienio-\n"
            "ni Maryasowa Tokarzowa jako synowi Szymonowi także\n"
            "y Wojciech Tokarz tę ćwierć puszczają czasy wiecznemi\n"
            "nic sobie prawa ani własności na inne dzieci nie zosta-\n"
            "wując ani swych sukcessorów na potem będących ale\n"
            "na pomienionego Szymona Tokarczyka wlewają\n"
            "y na jego sukcessorów. Dopuszczając onemu ex nunc\n"
            "Urzędownej Intromissyi y spokojnej possessyi na której Intromissyi byli\n"
            "Sławetni Panowie Szymon Marszałek B.K. Woj-\n"
            "ciech Tokarz Ł.K. Andrzej Sadowski Pisarz P.K."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "179",
        "pagina": "fol. 87v",
        "data_rok": "1732-1733",
        "osoby_i_podmioty": (
            "Wojciech Boyko (opatrzny, woźny miejski); "
            "Szymon Tokarczyk (nabywca z fol. 87r); "
            "Jan Barankowicz (sławetny, sprzedający stodołkę); "
            "Anna Łysaczonka [? / Łysakówna] (żona Jana Barankowicza); "
            "Szymon Frankiewicz (sławetny, nabywca)"
        ),
        "kategoria": "Dokończenie intromisji / Kopia zapisu stodołki i ogrodu",
        "opis_sprawy": "Dokończenie intromisji z fol. 87r (przez Wojciecha Bojka woźnego miejskiego pod zieloną rózgą, z zastrzeżeniem spłaty ewentualnych współsukcesorów przez Szymona Tokarczyka); poniżej kopia zapisu z Feria Secunda ante Festum Sancti Martini Proxima 1732 — sławetni Jan Barankowicz i Anna Łysaczonka [? Łysakówna] sprzedają swą bardzo zdefolkowaną stodołkę i 13 łokci ogrodu za stodołką sławetnemu Szymonowi Frankiewiczowi i Maryannie (dokończenie na fol. 88r).",
        "kwoty_i_podatki": "Brak (cena 24 zł na fol. 88r)",
        "transkrypcja": (
            "którzy będąc deputowani Urzędnie na ten grunt według Pra-\n"
            "wa Maydeburskiego po trzykroć obwoławszy przez Opatrznego\n"
            "Boyka Woźnego Miejskiego pod Zieloną rózgą oddali\n"
            "Salva jednak inquantum by z sukcessorów odezwał się do\n"
            "tej ćwierci jako to syna jednego y córki drugiej powinien\n"
            "będzie Szymon Tokarczyk według uwagi Urzędnej lub\n"
            "sąsiedzkiej z tej ćwierci wypłacić. Z takową jednak uwa-\n"
            "gą na potem mają lub Urząd lub sąsiedzi uważać że\n"
            "ta ćwierć była zarosła a podatki płacono z niej jako\n"
            "z całej ćwierci. Co iest do Akt Niniejszych zapisano\n"
            "y wydano.\n"
            "Kopia Zapisu na Stodołkę y na Kawałek Ogroda danego\n"
            "Sub Actu Feria Secunda ante Festum Sancti Martini\n"
            "Proxima 1732 Anno.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan\n"
            "Barankowicz y Anna Łysaczonka małżonkowie zdrowi\n"
            "będąc na ciele y umyśle nieprzymuszeni ani żadnym\n"
            "błędem uwiedzeni ale jaśnie jawnie y dobrowolnie zezna-\n"
            "li y wyraźliwemi słowy wyznali iż oni swą własną stodołkę\n"
            "y na trzynaście łokci ogroda za stodołką wzdłuż a wszerz do\n"
            "drogi która idzie do stoków na której stodołce poszycie\n"
            "bardzo zdefolkowane y podziurawione przedali z tym ka-\n"
            "wałkiem Sławetnemu Szymonowi Frankiewiczowi y Ma-\n"
            "ryannie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "180",
        "pagina": "fol. 88r",
        "data_rok": "1732-1733",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (sławetny, burmistrz, nabywca); "
            "Marianna Pasierżonka [? / Pasiówna] (żona Szymona Frankiewicza); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Michał Zdzisław Zamoyski (Ordynat Zamoyski, Wojewoda Smoleński)"
        ),
        "kategoria": "Dokończenie sprzedaży stodołki (24 zł) / Konsens na ogród Gabrysiowski",
        "opis_sprawy": "Dokończenie sprzedaży stodołki i kawałka ogrodu z fol. 87v na rzecz Szymona Frankiewicza i Maryanny Pasierżonki [? Pasiównej] za 24 zł polskie (obecni: Benedykt Strzałkowski burmistrz i Andrzej Sadowski pisarz); poniżej kopia konsensu Ordynata Michała Zdzisława Zamoyskiego Wojewody Smoleńskiego dla Szymona Frankiewicza (mieszczanina i burmistrza kraśnickiego, jedynego niemal katolika posiadającego dom w Rynku) na ogród Gabrysiowski za Bramą Sandomierską (dokończenie na fol. 88v).",
        "kwoty_i_podatki": "24 zł polskich (cena stodołki i 13 łokci ogrodu)",
        "transkrypcja": (
            "Pasierżonce [?] małżonkom y ich sukcessorom za summę zło-\n"
            "tych Polskich dwadzieścia y cztery dali przedali y wiecznemi\n"
            "czasy rezygnowali nic sobie prawa ani własności nie zo-\n"
            "stawując ani swym sukcessorom do tej stodołki y kawałka\n"
            "ogroda ale na pomienionych kupców swoich y ich sukcesso-\n"
            "rów wlewają którym wolno będzie dać przedać darować lub\n"
            "na jakikolwiek jako najlepszy pożytek obrócić przy któ-\n"
            "rym odmierzeniu tego kawałka byli praesentes Sławetni\n"
            "Panowie Benedykt Strzałkowski Burmistrz Kraś. na ten\n"
            "czas Andrzej Sadowski Pisarz y dla lepszej wagi temu\n"
            "zapisaniu dania rękami swemi podpisali się przedawcy.\n"
            "Quod Actis praesentibus Connotatum.\n"
            "Kopia Consensu danego na Ogród Gabrysiowski Sławe-\n"
            "tnemu Szymonowi Frankiewiczowi Bur: Kraś:\n"
            "Michał Zdzisław na Zamościu\n"
            "Ordynat Zamoyski Wojewoda Smoleński\n"
            "Ponieważ w Mieście moim Kraśniku mało co znajduje\n"
            "się w Rynku Katolików których chcąc mieć jako najwię-\n"
            "kszą osiadłość, Gdyż supplikował Sławetny Szymon Fran-\n"
            "kiewicz Mieszczanin y Burmistrz Kraśnicki sam tylko\n"
            "w Rynku swój dom mający o konferowanie sobie ogro-\n"
            "du Gabrysiowskiego za Bramą Sandomierską zaraz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "181",
        "pagina": "fol. 88v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Michał Zdzisław Zamoyski (Ordynat Zamoyski, Wojewoda Smoleński, z fol. 88r); "
            "Kazimierz Chmarowicz (niegdyś sąsiad); "
            "Płotonicki (rewizor Skarbu Koronnego); "
            "Szymon Frankiewicz (sławetny, burmistrz kraśnicki, obdarowany)"
        ),
        "kategoria": "Dokończenie konsensu na ogród Gabrysiowski (9 III 1733)",
        "opis_sprawy": "Dokończenie konsensu Michała Zdzisława Zamoyskiego z 9 marca 1733 r. w Zamku Zamojskim (z pieczęcią i podpisem „Michał Zamoyski W. Smo:”): ogród Gabrysiowski za Bramą Sandomierską bez dziedzica zostający (między gruntem Foxowskim a niegdyś Kazimierzem Chmarowiczem, używany dawniej przez rewizora Skarbu Koronnego Płotonickiego) konferuje Szymonowi Frankiewiczowi na wybudowanie folwarku z zachowaniem powinności inwentarzowych.",
        "kwoty_i_podatki": "Powinności miejskie i inwentarzowe",
        "transkrypcja": (
            "za miastem leżącego bez żadnego dziedzica y sukcesso-\n"
            "ra zostającego, między miedzami z jednej gruntu Foxowskiego\n"
            "z drugiej strony niegdy Kazimierza Chmarowicza leżącego\n"
            "w dożywotnim za pozwoleniem moim używaniu od niegdy\n"
            "Pana Płotonickiego [?] Skarbu Koronnego Rewizora\n"
            "będącego; Więc stosując się tak do supplici pomienionego\n"
            "Sławetnego Frankiewicza do mnie zaniesionej, jako tym\n"
            "sposobem do pomieszkania w Mieście Katolików zachę-\n"
            "cając umyśliłem ten ogród Gabrysiowski przerzeczone-\n"
            "mu Szymonowi Frankiewiczowi na wybudowanie z bliższem\n"
            "nim folwarku konferować jakoż niniejszym kon-\n"
            "sensem onemu y jego sukcessorom wiecznemi czasy\n"
            "konferuję, dając onemu moc y jego potomkom tegoż\n"
            "ogrodu Gabrysiowskiego ze wszystkiemi przyległościami\n"
            "jako z dawna in sua zostaje circumferentia podług\n"
            "upodobania swojego używania. Salvis tamen oneribus\n"
            "civilibus y do Inwentarza mojego exolvendis. Na co się\n"
            "własną przy zwykłej pieczęci podpisuję ręką. Dattum\n"
            "w Zamku Zamoyskim d. 9na Martii A° Dni 1733tio.\n"
            "[Locus Sigilli]\n"
            "Michał Zamoyski W. Smo:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "182",
        "pagina": "fol. 89r",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Andrzej Boguta (uczciwy, sprzedający); "
            "Jadwiga Byrakówna (żona Andrzeja Boguty); "
            "Jan Boguta (uczciwy, sąsiad na Podlesiu); "
            "Zagórski (nieboszczyk, sąsiad na Podlesiu); "
            "Wojciech Żakowski [? / Latkowski] (uczciwy, nabywca); "
            "Anna Bieńkówna (żona Wojciecha Żakowskiego); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Benedykt Strzałkowski (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Jan Morel (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja chałupy ze stodołą i ogródkiem na Podlesiu (106 zł)",
        "opis_sprawy": "Kopia zapisu z Feria Quinta ante Festum Sanctorum Omnium 1733 — uczciwi Andrzej Boguta i Jadwiga Byrakówna małżonkowie sprzedają swą własną chałupę ze stodołą i ogródkiem na Przedmieściu Podlesiu wedle drogi (między miedzami Jana Boguty i nieboszczyka Zagórskiego) uczciwemu Wojciechowi Żakowskiemu [? Latkowskiemu] i Annie Bieńkównie małżonkom za 106 zł polskich z kosztami (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Benedykt Strzałkowski, Szymon Marszałek, ławnik Jan Morel, pisarz Andrzej Sadowski, przez Jana Ślosarczyka).",
        "kwoty_i_podatki": "106 zł polskich z kosztami (cena chałupy ze stodołą na Podlesiu)",
        "transkrypcja": (
            "Kopia Zapisu robowanego Sub Actu Feria Quinta ante\n"
            "Festum Sanctorum Omnium 1733 Anno.\n"
            "Przed Urzędem Obojnym przysięgłym Kraśnickim persona-\n"
            "liter stanąwszy Ucciwy Andrzej Boguta y Jadwiga Byrakó-\n"
            "wna małżonkowie zdrowi będąc na ciele y umyśle nie-\n"
            "przymuszeni ani żadnym błędem uwiedzeni ale jawnie\n"
            "jaśnie dobrowolnie zeznali y wyraźliwemi słowy wyznali\n"
            "iż oni swoją własną chałupę z stodołą y ogródkiem prze-\n"
            "dali, leżącą na Podlesiu przedmieściu wedle drogi mię-\n"
            "dzy miedzami z jednej Ucciwego Jana Boguty chałupy y\n"
            "ogródka z drugiej strony nieboszczyka Zagórskiego ogro-\n"
            "dka tęż chałupę przedali pomienieni małżonkowie\n"
            "dali darowali y wiecznemi czasy rezygnowali Ucciwemu\n"
            "Wojciechowi Żakowskiemu [?] y Annie Bieńkównie mał-\n"
            "żonkom y ich sukcessorom za summę złotych Polskich y z ko-\n"
            "sztami N° 106 rzetelnie odbieranych pieniędzy z których\n"
            "pomienieni przedawcy kupców swoich kwitują y ich sukcesso-\n"
            "rów y wolnych czynią nic sobie prawa ani własności ani\n"
            "swoim sukcessorom nie zostawują ale na pomienionych kupców\n"
            "swoich wlewają y ich sukcessorów dopuszczając im ex nunc\n"
            "Urzędownej Intromissyi y spokojnej possessyi na której byli\n"
            "Sław: Panowie Wawrzyniec Pilaszkiewicz Wójt Szymon Fran-\n"
            "kiewicz Benedykt Strzałkowski Szymon Marszałek Bur: Jan\n"
            "Morel Ła: Andrzej Sadowski Pisarz którzy według Prawa May-\n"
            "deburskiego przez Jana Ślosarczyka po trzy kroć obwoławszy\n"
            "pod Zieloną ruzgą oddali Quod Actis praesentibus Connotatum."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "183",
        "pagina": "fol. 89v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt kraśnicki); "
            "Nosyn Słomowicz [? / Nofsyn Słomowicz] (starozakonny, nabywca ławki); "
            "Kender Eliaszowicz (nieboszczyk, ojciec braci); "
            "Dawid Kenderowicz (niewierny, syn Kendera); "
            "Chaim Kenderowicz (niewierny, syn Kendera); "
            "Chaim młodszy Kenderowicz (niewierny, syn Kendera); "
            "Rosia Kendrowa (niewierna, czwarta siostra); "
            "Berek Moskowicz (niewierny, sąsiad w bóżnicy)"
        ),
        "kategoria": "Kwitacja na trzy ćwierci ławki w szkole męskiej",
        "opis_sprawy": "Działo się w domu wójta Wawrzyńca Pilaszkiewicza 16 czerwca 1733 r. — synowie nieboszczyka Kendera Eliaszowicza (Dawid, Chaim i drugi Chaim) wraz z czwartą siostrą Rosią Kendrową potwierdzają kwitację na trzy ćwierci ławki w szkole męskiej (wedle ławki Berka Moskowicza) na rzecz starozakonnego Nosyna Słomowicza po otrzymaniu dodatkowej dopłaty.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Działo się w Domu Sławetnego Wawrzyńca Pila-\n"
            "szkiewicza Wójta Kraśnickiego Dnia 16 Junii 1733 A°.\n"
            "Przy bytności będąc zaproszonym y wezwania starozakonnego No-\n"
            "syna Słomowicza zeznała się kwitacya\n"
            "na trzy ćwierci ławki w szkole męskiej Nosynowi\n"
            "Słomowiczowi który ławkę zapłacił sukcessorom nieboszczy-\n"
            "ka Kendera Eliaszowicza jako to braci rodzonych tegoż\n"
            "nieboszczyka synów Dawida Chaima Chaima. Y lubo ta\n"
            "ławka była już zapłacona nieboszczykowi Kenderowi\n"
            "jednak synowie nie kontentując się tym przedaniem\n"
            "ojca swego musiał dopłacać onym Nosyn Słomo-\n"
            "wicz którego Nosyna Słomowicza niżej na podpisie\n"
            "wyrażeni sukcessorowie czasy wiecznemi kwitują\n"
            "y jego sukcessorów teraz y na potem będących nic\n"
            "sobie prawa ani własności nie zostawując ani swoim suk-\n"
            "cessorom ale na pomienionego Nosyna Słomowicza\n"
            "y jego sukcessorów wlewają której to ławki\n"
            "trzy ćwierci leżą wedle ławki Berka Moskowicza\n"
            "y którzy już kwitowali y te trzy ćwierci ławki rezy-\n"
            "gnowali czasy wiecznemi na co swemi własnemi ręka-\n"
            "mi na ekstrakcie tego zapisu podpisali się jako są\n"
            "superius wyrażeni y do tego czwarta siostra ich\n"
            "Rosia Kendrowa. Co iest do Akt Niniejszych\n"
            "zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "184",
        "pagina": "fol. 90r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Chaim Moszkowicz [? / Chaja Eliasowiczowa] (niewierny, właściciel domu); "
            "Michał Zdzisław Zamoyski (Ordynat Zamoyski); "
            "Konwent Kraśnicki Kanoników Regularnych (strona sporu); "
            "Józef Kurdwanowski (szlachetny, świadek); "
            "Józef Trzciński (szlachetny, świadek); "
            "Karol Gostawski (szlachetny, świadek); "
            "Kazimierz Bychawski (szlachetny, świadek); "
            "Łukasz Jaskółowicz [?] (szlachetny, świadek); "
            "Antoni Nieciecki (szlachetny, świadek); "
            "Jan Hankowski (woźny generalny)"
        ),
        "kategoria": "Kondescencja sądów grodzkich w sporze Ordynacji z Konwentem (1729)",
        "opis_sprawy": "Akt łaciński z 14 września 1729 r. (Feria Quarta ipso die Festi Exaltationis S. Crucis) w domu Chaima Moszkowica na mocy dekretu Trybunału Koronnego Lubelskiego w sprawie między Ordynatem Zamoyskim a Konwentem Kraśnickim Kanoników Regularnych Lateraneńskich: zjazd komisarski sądów grodzkich krasnostawskiego i lubelskiego w celu zbadania praw, ciężarów mieszczan, przedmieszczan i Żydów oraz funduszów klasztornych (ciąg dalszy na fol. 90v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum in Fundo Bonorum Oppidi Kraśnik Domo Infidelis Chai-\n"
            "ma Moszkowica ad Ordinationem Zamoscensem spectante Feria Quar-\n"
            "ta ipso die Festi Exaltationis S. Crucis Anno Dni 1729.\n"
            "Idque vigore Decreti Lublini in Judiciis Ordinariis Generalibus\n"
            "Tribunalis Regni Feria Quarta post Festum S. Petri in Vinculis proxima\n"
            "Anno eodem 1729 inter Illustrem et Magnificum Zamoyski Ordinatum...\n"
            "et Conventum Crasnicensem Perillustris et Admodum Reverendi Domini\n"
            "Canonicorum Regularium Lateranensium citatos et actores lati.\n"
            "Praesentibus Generosis et Nobilibus Josepho Kurdwanowski, Josepho Trzciński,\n"
            "Carolo Gostawski, Casimiro Bychawski, Luca Jaskółowicz, Antonio Nieciecki...\n"
            "nec non Joanne Hankowski Authenticato et Jurato Actis praesentis apparitore..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "185",
        "pagina": "fol. 90v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Konwent Kraśnicki Kanoników Regularnych (z fol. 90r); "
            "Ordynacja Zamoyska (z fol. 90r)"
        ),
        "kategoria": "Dokończenie kondescencji sądów grodzkich w sporze Ordynacji z Konwentem",
        "opis_sprawy": "Dokończenie aktu łacińskiego z fol. 90r: procedura inkwizycji ze świadków w sprawie granic gruntów konwentu, dziesięcin, propinacji, czynszów Synagogi i Żydów kraśnickich oraz ugruntowania jurysdykcji sądów grodzkich krasnostawskiego i lubelskiego (ciąg dalszy na fol. 91r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "injungent, de exemptis fundis, areis et campis...\n"
            "Inquisitiones respectu omnium ex testibus fide dignis...\n"
            "Nova aedificia in fundis civitatensibus exstructa...\n"
            "per Synagogam et Judaeos Crasnicenses contractatis aut censibus...\n"
            "Ita Officia Castrensia Crasnostaviense et Lublinense ad fundum\n"
            "bonorum memoratorum Actu suprascripto condescenderunt...\n"
            "suam jurisdictionem fundaverunt partesque per suprascriptum ministeriale...\n"
            "Quo in termino..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "186",
        "pagina": "fol. 91r",
        "data_rok": "1729 (1468–1611)",
        "osoby_i_podmioty": (
            "Michał Zdzisław Zamoyski (Ordynat, z fol. 90v); "
            "Kazimierz Borkowski [? / Żółkowski] (plenipotent Ordynata); "
            "Szymon Zawacki (Perillustris et Admodum Reverendus, prepozyt kraśnicki)"
        ),
        "kategoria": "Reprodukcja przywilejów Konwentu Kraśnickiego (1468, 1589, 1611)",
        "opis_sprawy": "Dokończenie kondescencji z 14 września 1729 r.: przed plenipotentem Ordynata Kazimierzem Borkowskim [? Żółkowskim] i prepozytem konwentu ks. Szymonem Zawackim konwent reprodukuje najstarsze przywileje od erekcji z 1468 r. (dom plebański, Piaseczna Wola, Suchynia, dziesięciny pieniężne po 6 gr z 60 łanów na Piasku i 3 łanów w Suchyni, dziesięciny snopowe w Wyżnicy i Stróży), fundacji Ordynacji Zamoyskiej z 1588/1589 r. oraz kontynuacji praw od 1611 r. (ciąg dalszy na fol. 91v).",
        "kwoty_i_podatki": "6 gr z łanu (dziesięcina z 60 łanów Piasku i 3 łanów Suchyni wg przywileju 1468)",
        "transkrypcja": (
            "ex parte Illustri et Magnifico Michaele Zdzisław in Zamoście Ordinato Zamoyski...\n"
            "Feria quarta in crastino Festi S. Thomae Apostoli Anno Dni 1728 institutae.\n"
            "Plenipotente Magnifico Casimiro Borkowski [?]... ex altera Perillustri et Admodum\n"
            "Reverendo Simone Zawacki Praeposito Conventus Crasnicensis...\n"
            "Anno 1468 Feria quarta post Festum S. Sophiae Erectio Fundationis\n"
            "Canonicorum Regularium... in Piaseczna Wola, et agrum alias Niwa...\n"
            "Decimam pecuniariam in Oppido Crasnik... de Sexaginta Laneis in Piasek,\n"
            "de Quatuor Laneis... de Suchynia... per Sex grossos... Item in Wyżnica...\n"
            "Anno 1588 Die Mercurii 12 Aprilis... Anno 1589 Ordinatio Zamoisciana fundata.\n"
            "Continuatio Jurium Ulteriorum Anno 1611..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "187",
        "pagina": "fol. 91v",
        "data_rok": "1611–1614",
        "osoby_i_podmioty": (
            "Maciej Łagana (z Modliborzyc); "
            "Jan Karwat [? / Garek]; "
            "Adam Świątek; "
            "Ewa Jedynakowa (wdowa po Stanisławie Jedynaku); "
            "Stanisław Jedynak (nieboszczyk); "
            "Albert Ożimek; "
            "Stanisław Płaszkiewicz; "
            "Agnieszka Świątkowa; "
            "Piotr Kowal (Ferrifaber); "
            "N. Więckowa; "
            "Stanisław Stalmach (krawiec); "
            "Katarzyna Kuźniowa (wdowa po Janie Kuźni); "
            "Katarzyna Krzyżkowa; "
            "Zofia Krycingówna"
        ),
        "kategoria": "Sumariusz zapisów Konwentu Kraśnickiego (1611–1614)",
        "opis_sprawy": "Oblata sumariusza dokumentów majątkowych Konwentu Kraśnickiego z lat 1611–1614: rezygnacja Macieja Łagany z Modliborzyc (1611), donacje Jana Karwata [?], Adama Świątka i wdowy Ewy po Stanisławie Jedynaku (1612), zapisy czynszowe Alberta Ożimka (70 fl.), Stanisława Płaszkiewicza i Agnieszki Świątkowej (70 fl., 4 fl. czynszu, 1614), sprzedaże placów przez Piotra Kowala (12 fl.), Więckową (12 fl.), krawca Stanisława Stalmacha (24 fl.), Katarzynę po Janie Kuźni (12 fl.), Katarzynę Krzyżkową (12 fl.) i Zofię Krycingównę (12 fl.).",
        "kwoty_i_podatki": "70 fl. (Ożimek, Płaszkiewicz, 4 fl. czynszu); 12 fl. / 24 fl. (place przy ul. Sandomierskiej)",
        "transkrypcja": (
            "Honestus Matias Łagana de villa Modliborzyce...\n"
            "Anno 1612... Joannis Karwat et Adami Świątek...\n"
            "Ewa olim Stanislai Jedynak...\n"
            "Anno 1614... Famatus Albertus Ożimek oppidanus Crasnicensis Summam Septuaginta florenorum...\n"
            "Stanislaus Płaszkiewicz una cum Agnete Świątkowa... per quatuor florenos...\n"
            "Honestus Petrus Ferrifaber... duodecim florenorum...\n"
            "Honesta Więckowa... duodecim florenorum...\n"
            "Honestus Stanislaus Stalmach Sartor... viginti quatuor florenorum...\n"
            "Honesta Catharina olim Joannis Kuźnia Ferrifabri...\n"
            "Honesta Catharina Krzyżkowa...\n"
            "Honesta Sophia Krycingówna..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "188",
        "pagina": "fol. 92r",
        "data_rok": "1614–1624",
        "osoby_i_podmioty": (
            "Zofia Żmindzina; "
            "Jan Barber (konsul kraśnicki); "
            "Katarzyna Kantorkowiczówna; "
            "Adam Kantorkiewicz; "
            "Albert Łapata [? / Zapata]; "
            "Zofia Nagórszczanka; "
            "Albert Młynek; "
            "Marcin Mały (Parvus); "
            "Mikołaj Brona; "
            "Agnieszka Bronowa; "
            "Jan Baptysta Malonowski (ks. przeor)"
        ),
        "kategoria": "Sumariusz zapisów Konwentu i Bractwa Różańcowego (1614–1624)",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1614–1624: zapisy Zofii Żmindziny (12 fl.), konsula Jana Barbera z Katarzyną Kantorkowiczówną (100 fl., 6 fl. czynszu, 1615), Adama Kantorkiewicza (8 grzywien), Alberta Łapaty i Zofii Nagórszczanki dla Bractwa Różańcowego (50 fl., 3 fl. czynszu, 1617), Alberta Młynka (1620), Marcina Małego (50 fl., 3 fl. czynszu, 1620), Mikołaja Brony z Agnieszką (1621) oraz ks. przeora Jana Baptysty Malonowskiego (1624).",
        "kwoty_i_podatki": "12 fl. (Żmindzina); 100 fl. / 6 fl. czynszu (Barber); 8 grzywien (Kantorkiewicz); 50 fl. / 3 fl. czynszu (Łapata, Mały)",
        "transkrypcja": (
            "Sophia Żmindzina Oppidana Crasnicensis... duodecim florenorum...\n"
            "Anno 1615... Famatus Joannes Barber Consul Crasnicensis et Catharina Kantorkowiczówna\n"
            "Census florenos Sex pro Summa Centum florenorum...\n"
            "Adamus Kantorkiewicz... octo Marcarum...\n"
            "Anno 1617... Famatus Albertus Łapata et Sophia Nagórszczanka... Quinquaginta florenorum...\n"
            "Anno 1620... Famatus Albertus Młynek...\n"
            "Famatus Martinus Parvus... florenos tres census a Summa Quinquaginta florenorum...\n"
            "Anno 1621... Honestus Nicolaus Brona et Agnes Coniuges...\n"
            "Anno 1624... Reverendus Joannes Baptista Malonowski Prior..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "189",
        "pagina": "fol. 92v",
        "data_rok": "1620–1624",
        "osoby_i_podmioty": (
            "Andrzej Szymkowski (konsul i wójt kraśnicki); "
            "Bartłomiej Kraniec; "
            "Marianna Krancowa; "
            "Jan Baptysta Malonowski (ks. przeor); "
            "Marcin Tkacz; "
            "Stanisław Płaszkiewicz; "
            "Jan Batkowicz (wójt); "
            "Jakub Biarkowicz; "
            "Jan Fox; "
            "Andrzej Gryzakowski; "
            "Szymon Kwiechowicz; "
            "Albert Świątkowicz"
        ),
        "kategoria": "Sumariusz zapisów Konwentu i Bractwa Różańcowego (1620–1624)",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1620–1624: zapisy Andrzeja Szymkowskiego (50 fl. i 4 fl. czynszu), Bartłomieja Kranca z Marianną (50 fl., 4 fl. czynszu), ks. przeora Jana Baptysty Malonowskiego (legat Marcina Tkacza 250 fl.), Stanisława Płaszkiewicza (250 fl., 20 fl. czynszu), oraz sprzedaż ról przez konwent (wójt Jan Batkowicz, Jakub Biarkowicz, Jan Fox, Andrzej Gryzakowski, Szymon Kwiechowicz 200 fl., Albert Świątkowicz 8 fl. czynszu).",
        "kwoty_i_podatki": "50 fl. / 4 fl. czynszu (Szymkowski, Kraniec); 250 fl. / 20 fl. czynszu (Tkacz, Płaszkiewicz); 200 fl. (Kwiechowicz)",
        "transkrypcja": (
            "Famato Andreae Szymkowski... super Summa Quinquaginta florenorum...\n"
            "Anno 1620... Albertus Łapata... Honestus Bartholomaeus Kraniec cum uxore Marianna\n"
            "debent Quinquaginta florenos Confraternitati S. Rosarii... per quatuor florenos...\n"
            "Andreas Szymkowski Consul... per florenos quatuor census...\n"
            "Reverendus Pater Joannes Baptista Malonowski Prior...\n"
            "per olim Martinum Tkacz... ducentorum quinquaginta...\n"
            "Stanislaus Płaszkiewicz... per florenos viginti...\n"
            "sub Advocato Joanne Batkowicz, Jacobo Biarkowicz, Joanne Fox, Andrea Gryzakowski...\n"
            "Simoni Kwiechowicz pro Summa ducentorum florenorum vendidit...\n"
            "Famatus Albertus Świątkowicz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "190",
        "pagina": "fol. 93r",
        "data_rok": "1624–1626",
        "osoby_i_podmioty": (
            "Jan Baptysta Malonowski (ks. przeor); "
            "Jakub Żakowicz; "
            "Jakub Pilaszkiewicz; "
            "Paweł Dura; "
            "Albert Kowalczyk; "
            "Wawrzyniec Czepek; "
            "Albert Tarnowski (ks. prepozyt); "
            "Stanisław Danielak; "
            "Krzysztof Sukiennik; "
            "N. Czastkowska; "
            "Dorota Moskwina (wdowa po Albercie Moskwie); "
            "Mikołaj Kowal (Ferrifaber)"
        ),
        "kategoria": "Sumariusz zapisów Konwentu i Bractwa Różańcowego (1624–1626)",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1624–1626: zapisy Bractwa Różańcowego u Jakuba Żakowicza (70 grzywien), Jakuba Pilaszkiewicza (50 fl.), Pawła Dury na Podlesiu (50 fl., 4 fl. czynszu), łąka Alberta Kowalczyka na Piasku, zapis Wawrzyńca Czepka (60 fl., 30 fl. do spłaty), sprzedaż domu po Janie Danielaku przez ks. Alberta Tarnowskiego i ks. Jana Malonowskiego dla Gryzakowskiego (300 fl., 1625), zapisy Krzysztofa Sukiennika, Czastkowskiej, Doroty po Albercie Moskwie (100 fl., 1626) oraz Mikołaja Kowala (120 fl., 1626).",
        "kwoty_i_podatki": "70 grzywien (Żakowicz); 50 fl. (Pilaszkiewicz, Dura); 300 fl. (dom Danielaka); 100 fl. (Moskwina); 120 fl. (Kowal)",
        "transkrypcja": (
            "Reverendus Malonowski cum officialibus S. Rosarii... septuaginta marcas famato Jacobo Żakowicz...\n"
            "Jacobus Pilaszkiewicz Confraternitati... Quinquaginta florenorum...\n"
            "Paulus Dura... in Suburbio Podlesie... per quatuor florenos census...\n"
            "Albertus Kowalczyk donat Confraternitati pratum in Suburbio Piaski...\n"
            "Laurentio Czepek pro Summa Sexaginta florenorum...\n"
            "Anno 1625... Reverendus Albertus Tarnowski Praepositus et Joannes Malonowski Prior\n"
            "domum per olim Joannem Danielak... Famato Gryzakowski pro Summa Trecentorum florenorum...\n"
            "Stanislaus Danielak... Christophoro Sukiennik...\n"
            "Anno 1626... honestam Czastkowska... Dorotheam Alberti Moskwa consortem de Summa Centum florenorum...\n"
            "Nicolao Ferrifabro pro Summa Centum viginti florenorum vendunt..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "191",
        "pagina": "fol. 93v",
        "data_rok": "1626–1631",
        "osoby_i_podmioty": (
            "Łukasz Tarnowski; "
            "Małgorzata Piwowarkowa (wdowa po Albercie Piwowarku); "
            "Paweł Duracz; "
            "Katarzyna Krypkowa; "
            "Vitus (ks. przeor); "
            "Adam Stogniew; "
            "Marcin Tokarz; "
            "Albert Giżyk; "
            "Dorota Giżykowa; "
            "Dorota Skroczkowa; "
            "Jan Sienkiewicz (piekarz)"
        ),
        "kategoria": "Sumariusz zapisów Konwentu, Bractwa i Szpitala (1626–1631)",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1626–1631: zapisy Łukasza Tarnowskiego (80 fl.), Małgorzaty po Albercie Piwowarku (50 fl., 1627), Pawła Duracza (50 fl., 1627), Katarzyny Krypkowej (50 fl.), ks. przeora Vitusa i Pawła Duracza (1630), Adama Stogniewa (50 fl., 4 fl. czynszu w Rynku, 1630), legat Marcina Tokarza (300 fl., 1631), Alberta Giżyka z Dorotą (100 fl., 8 fl. czynszu), Doroty Skroczkowej (100 fl. dla szpitala ubogich) oraz piekarza Jana Sienkiewicza.",
        "kwoty_i_podatki": "80 fl. (Tarnowski); 50 fl. (Piwowarkowa, Duracz, Krypkowa, Stogniew); 300 fl. (Tokarz); 100 fl. (Giżyk, Skroczkowa)",
        "transkrypcja": (
            "Luca Tarnowski domum... pro Summa Octuaginta florenorum...\n"
            "1627... Dominus Joannes Baptista Prior... honestam Margaritam olim Alberti Piwowarek de Summa quinquaginta florenorum...\n"
            "Famatus Paulus Duracz... Quinquaginta florenorum...\n"
            "Catharinae Krypkowa... florenos Quinquaginta...\n"
            "Anno Dni 1630... Reverendus Pater Vitus... et Paulus Duracz... Quinquaginta florenorum quietant...\n"
            "Famatus Stogniew... quatuor florenorum in vim census a Quinquaginta florenis...\n"
            "Anno 1631... Reverendus Pater Vitus Prior... de Summa Trecentorum florenorum ex legatione Martyni Tokarz...\n"
            "Famatus Albertus Giżyk cum Dorothea Consorte... florenos Octo pro Summa Centum florenorum...\n"
            "Dorothea Skroczkowa de debito in Horto Joannis Sienkowski...\n"
            "Joannes Sienkiewicz Civis et Panisfex Crasnicensis..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "192",
        "pagina": "fol. 94r",
        "data_rok": "1631–1632",
        "osoby_i_podmioty": (
            "Dorota Skroczkowa (z fol. 93v); "
            "Albert Giżyk; "
            "Anna Rylska (szlachetna, fundatorka legatu); "
            "Adam Stogniew; "
            "Andrzej Szymkowski; "
            "Marcin Kwaskowicz; "
            "Vitus Wnuczkowski (ks. prefekt różańcowy); "
            "Dorota Kuczowiczowa; "
            "Albert Goraszkiewicz; "
            "Jan Butta"
        ),
        "kategoria": "Sumariusz zapisów Bractwa Różańcowego i legatów A. Rylskiej (1631–1632)",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1631–1632: sprzedaż Doroty Skroczkowej dla szpitala ubogich (140 fl., 40 fl. prowizorom), zapisy z legatu szlachetnej Anny Rylskiej na dobrach Alberta Giżyka (100 fl., 8 fl. czynszu, 1631), Adama Stogniewa (100 fl., 8 fl. czynszu), Andrzeja Szymkowskiego (50 fl., 4 fl. czynszu), Marcina Kwaskowicza (5 fl. czynszu w Rynku), ks. prefekta Vitusa Wnuczkowskiego (50 fl. z legatu Doroty Kuczowiczowej, 1632), Alberta Goraszkiewicza (100 fl.) i Jana Butty (50 fl., 4 fl. czynszu).",
        "kwoty_i_podatki": "140 fl. (Skroczkowa); 100 fl. / 8 fl. czynszu (Giżyk, Stogniew, Goraszkiewicz); 50 fl. / 4 fl. czynszu (Szymkowski, Kuczowiczowa, Butta)",
        "transkrypcja": (
            "Dorothea Skroczkowa... Centum quadraginta florenorum...\n"
            "Anno 1631... Famatus Albertus Giżyk... florenos octo pro Summa florenorum Centum per Nobilem Annam Rylską legata...\n"
            "Famatus Adamus Stogniew Conventui Crasnicensi florenos octo pro Summa Centum florenorum...\n"
            "Famatus Andreas Szymkowski... quatuor a florenis Quinquaginta a Nobili Anna Rylska legata...\n"
            "Martinus Kwaskowicz Confraternitati S. Rosarii florenos quinque...\n"
            "Anno Dni 1632... Reverendus Pater Vitus Wnuczkowski Praefectus Rosarii... de Summa Quinquaginta florenorum\n"
            "per Dorotheam Kuczowiczowa sororem Mathiae Dziedzic...\n"
            "Famatus Albertus Goraszkiewicz... Centum florenorum...\n"
            "Honestus Joannes Butta cum uxore sua... florenos quatuor a florenis quinquaginta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "193",
        "pagina": "fol. 94v",
        "data_rok": "1632–1633",
        "osoby_i_podmioty": (
            "Marcin Kwaskowicz (konsul); "
            "Jakub Gisarkowicz (konsul); "
            "Wincenty Rybatkowicz (nieboszczyk); "
            "Marek Rybatkowicz (ks. rektor szkoły kraśnickiej); "
            "Heliasz Rybatkowicz; "
            "Andrzej Szymkowski (wójt kraśnicki); "
            "Andrzej Orłowicz (ks.); "
            "Grzegorz Ciechowicz (ks.); "
            "Stanisław Budka; "
            "Tomasz Kamiński; "
            "Herkulan Wybranowski (ks.); "
            "Jan Jardzyk; "
            "Adam Stogniew; "
            "Zofia Barczówna"
        ),
        "kategoria": "Sumariusz zapisów (1632–1633): Rybatkowicze, Budka, Jardzyk",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1632–1633: rozliczenie testamentu Wincentego Rybatkowicza z rektorem szkoły kraśnickiej ks. Markiem Rybatkowiczem (50 fl. i 157 fl. z rąk Jakuba Gisarkowicza i Heliasza Rybatkowicza), zapis wójta Andrzeja Szymkowskiego (100 fl., 8 fl. czynszu), legat na szpital (50 fl.), zapisy z legatów Doroty Moskwinowej (Stanisław Budka 50 fl., Tomasz Kamiński 50 fl.), Jana Jardzyka z legatu Anny Janasówny (1633) oraz Adama Stogniewa i Zofii Barczówny (100 fl., 1633).",
        "kwoty_i_podatki": "50 fl. i 157 fl. (Rybatkowicze); 100 fl. / 8 fl. czynszu (Szymkowski, Stogniew); 50 fl. (Budka, Kamiński)",
        "transkrypcja": (
            "Famatus Martinus Kwaskowicz et Jacobus Gisarkowicz Consules... Summam Quinquaginta florenorum\n"
            "iuxta Testamentum ingenui Vincentii Rybatkowicz de manibus venerabilis Marci Rybatkowicz...\n"
            "de Summa Centum quinquaginta septem florenorum a Jacobo Gisarkowicz...\n"
            "Famatus Andreas Szymkowski Advocatus Crasnicensis... florenos octo a Summa Centum florenorum...\n"
            "Reverendi Patres Andreas Orłowicz et Gregorius Ciechowicz... Quinquaginta florenorum...\n"
            "Stanislaus Budka et Anna Coniuges... florenos quatuor a florenis Quinquaginta... Dorothea Moskwina...\n"
            "Honestum Thomam Kamiński de Summa Quinquaginta florenorum...\n"
            "Anno Dni 1633... Herculanus Wybranowski... Honesto Joanni Jardzyk... per Annam Janasówna...\n"
            "Famatus Adamus Stogniew et Sophia Barczówna Coniuges Summam Centum florenorum..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "194",
        "pagina": "fol. 95r",
        "data_rok": "1633–1634",
        "osoby_i_podmioty": (
            "Adam Stogniew dictus Kamiński; "
            "Zofia Barczówna (żona Adama Stogniewa); "
            "Michał Zdyb; "
            "Bartłomiej Janczek; "
            "Albert Janaszkiewicz (konserwator bractwa); "
            "Andrzej Jurkiewicz (konserwator bractwa); "
            "Marianna Stachanka (żona Kaspra Broniewskiego); "
            "Kasper Broniewski (tkacz)"
        ),
        "kategoria": "Sumariusz zapisów (1633–1634): Stogniew, Zdyb, Stachanka",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1633–1634: zapisy Adama Stogniewa zwanego Kamiński i Zofii Barczówny (100 fl., 8 fl. czynszu oraz 200 fl. z legatów Mogilnickiej i Anny Rylskiej, 50 fl., 4 fl. czynszu), Michała Zdyba i Bartłomieja Janczka (50 fl. dla ubogich szpitala, 1634) oraz Marianny Stachanki żony tkacza Kaspra Broniewskiego (200 fl. z legatów Mogilnickiej i Rylskiej, 8 fl. czynszu na domu w Rynku).",
        "kwoty_i_podatki": "100 fl. / 8 fl. czynszu i 200 fl. (Stogniew); 50 fl. (Zdyb i Janczek); 200 fl. / 8 fl. czynszu (Stachanka)",
        "transkrypcja": (
            "annuis florenorum octo...\n"
            "Anno 1634 Feria 6ta post Reminiscere Michael Zdyb Bartholomaeus Janczek florenos Quinquaginta\n"
            "Pauperibus Hospitalis Crasnicensis pro medio Laneo agri...\n"
            "Reverendi Patres Vitus Wnuczkowski et Augustinus... Adamum Stogniew dictum Kamiński et Sophiam Barczówna\n"
            "de Summa Ducentorum florenorum per Nobiles Mogilnicka et Rylska...\n"
            "Famatos Albertum Janaszkiewicz et Andream Jurkiewicz... Conservatores S. Rosarii...\n"
            "Honesta Marianna Stachanka Honesti Gaspari Broniewski Textoris Consors florenos Centum a Nobili\n"
            "Mogilnicka... et alios Centum a Nobili Rylska... octo florenos census..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "195",
        "pagina": "fol. 95v",
        "data_rok": "1635",
        "osoby_i_podmioty": (
            "Adam Stogniew; "
            "Marcin Mitek (prowizor szpitala); "
            "Szymon Ostrogacz (prowizor szpitala); "
            "Szymon Kwiechowicz; "
            "Jan Baptysta Malonowski (ks. przeor); "
            "Jakub Pistoris (ks.); "
            "Jan Daniłek (nieboszczyk); "
            "Andrzej Szymkowski; "
            "Andrzej Kuczowicz; "
            "Zofia Kwabówna"
        ),
        "kategoria": "Sumariusz zapisów z 1635 r.: sprzedaż roli Danielowskiej (1200 fl.)",
        "opis_sprawy": "Dalszy ciąg sumariusza z roku 1635: zapisy Adama Stogniewa i Zofii Barczówny (100 fl., odnowienie zapisu szpitalnego na prośbę prowizorów Marcina Mitka i Szymona Ostrogacza), zapis Szymona Kwiechowicza (200 fl., 7 fl. czynszu wieczystego) oraz sprzedaż roli Danielowskiej (po Janie Daniłku) przez ks. Jana Baptystę Malonowskiego i ks. Jakuba Pistorisa Szymonowi Kwiechowiczowi za 1200 fl.; nadto zapisy Andrzeja Szymkowskiego (200 fl., 14 fl. czynszu) i Andrzeja Kuczowicza z Zofią Kwabówną (50 fl.).",
        "kwoty_i_podatki": "1200 fl. (cena roli Danielowskiej); 200 fl. / 7 fl. i 14 fl. czynszu; 50 fl. (Kuczowicz)",
        "transkrypcja": (
            "Adamus Stogniew et Sophia Barczówna Summam Centum florenorum...\n"
            "ad affectationem Martini Mitek et Simonis Ostrogacz Provisorum Xenodochii...\n"
            "Anno 1635... Famatus Simon Kwiechowicz Summam Ducentorum florenorum...\n"
            "pro Argula Danielowska... florenos septem quot annis pendendos...\n"
            "Reverendus Joannes Baptista Malonowski et Jacobus Pistoris... Argulam Agri alias Niwkę Danielowską\n"
            "per olim Joannem Daniłek Conventui legatam... Famato Simoni Kwiechowicz\n"
            "pro Summa Mille Ducentorum florenorum donant...\n"
            "Andreas Szymkowski Summam Ducentorum florenorum... quatuordecim florenos census...\n"
            "Honestus Andreas Kuczowicz et Sophia Kwabówna Summam Quinquaginta florenorum..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "196",
        "pagina": "fol. 96r",
        "data_rok": "1636–1638",
        "osoby_i_podmioty": (
            "Herkulan Wybranowski (ks.); "
            "Bartłomiej Płaksa; "
            "Katarzyna Kochanówna (żona Bartłomieja Płaksy); "
            "Jakub Pistoris (ks. przeor); "
            "Daniel Struga; "
            "Jan Malonowski (ks. prepozyt); "
            "Albert Giżyk (organista kraśnicki); "
            "Jan Fox; "
            "Andrzej Szymkowski"
        ),
        "kategoria": "Sumariusz zapisów (1636–1638): organista Giżyk, J. Fox, D. Struga",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1636–1638: rozliczenie Bartłomieja Płaksy z testamentu Katarzyny Kochanówny (100 fl., 1636), zapis Daniela Strugi (100 fl., 8 fl. czynszu przy ul. Lubelskiej), sprzedaż roli Wieczorkowskiej na Podlesiu przez ks. Jana Malonowskiego i ks. Jakuba Pistorisa organiście kraśnickiemu Albertowi Giżykowi (50 fl., 1636), sprzedaż dwóch niwek Włochowskiej i Płaksińskiej Janowi Foxowi (160 fl., 7 fl. czynszu, 1636) oraz zapis Andrzeja Szymkowskiego (100 fl., 7 fl. czynszu, 1638).",
        "kwoty_i_podatki": "100 fl. (Płaksa, Struga, Szymkowski); 50 fl. (Giżyk); 160 fl. / 7 fl. czynszu (Fox)",
        "transkrypcja": (
            "florenos tres et grossos quindecim solvet...\n"
            "Anno Dni 1636... Herculanus Wybranowski Honestum Bartholomaeum Płaksa...\n"
            "per Honestam Catharinam Kochanówna...\n"
            "Reverendus Pater Jacobus Pistoris S. Rosarii Prior...\n"
            "Ingenuus Daniel Struga olim Mathiae Strugi filius... Summam Centum florenorum...\n"
            "Anno 1636... Reverendus Joannes Malonowski Praepositus et Jacobus Pistoris Prior\n"
            "legatum vulgo Wieczorkowskie... Famato Alberto Giżyk Organario Crasnicensi\n"
            "pro Summa Quinquaginta florenorum vendunt...\n"
            "duas argulas alias niwki Włochowską et Płaksińską... Famato Joanni Fox vendunt\n"
            "pro Summa Centum Sexaginta florenorum...\n"
            "Anno 1638... Andreas Szymkowski et Sophia Coniuges... florenorum Centum... per florenos septem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "197",
        "pagina": "fol. 96v",
        "data_rok": "1638–1639",
        "osoby_i_podmioty": (
            "N. Janaszkiewicz; "
            "Jadwiga Janaszkiewiczowa; "
            "Marcin Baśkowski; "
            "Kasper Bronowski (malarz / Pictor); "
            "Jadwiga Krygowa (wdowa po Albercie Krygu); "
            "Albert Giżyk; "
            "Andrzej Tarnowski (ks.); "
            "Bartłomiej Kwiechowicz; "
            "Jan Rymarczyk; "
            "Augustyn Sudołowski [? / Ludoracki] (ks.); "
            "Stanisław Betzycki; "
            "Mikołaj Młynarczyk; "
            "Szymon Laskowski"
        ),
        "kategoria": "Sumariusz zapisów (1638–1639): malarz Bronowski, Betzycki, Laskowski",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1638–1639: zapisy Jana Janaszkiewicza z Jadwigą (7 fl. czynszu na roli Kozicowskiej), Marcina Baśkowskiego (100 fl., 7 fl. czynszu), malarza Kaspra Bronowskiego (130 fl., 9 fl. czynszu na Podlesiu oraz darowizna placu w Rynku za 170 fl.), Jadwigi po Albercie Krygu (50 fl., 4 fl. czynszu), Alberta Giżyka (200 fl., 1638), ks. Andrzeja Tarnowskiego (Jan Rymarczyk), sprzedaż gruntu Komorowskiego Stanisławowi Betzyckiemu (350 fl.), Mikołaja Młynarczyka (50 fl., 4 fl. czynszu) i Szymona Laskowskiego (50 fl., 3 fl. 13 gr czynszu, 1639).",
        "kwoty_i_podatki": "130 fl. i 170 fl. (Bronowski); 200 fl. (Giżyk); 350 fl. (Betzycki); 50 fl. / 3 fl. 13 gr czynszu (Laskowski)",
        "transkrypcja": (
            "Fundo Kozicowski... per florenos septem census...\n"
            "Famatus Martinus Baśkowski... Centum florenorum...\n"
            "Honestus Gaspar Bronowski Pictor et Marianna Coniuges... Centum triginta florenorum...\n"
            "Honesta Hedvigis Famati olim Alberti Kryg vidua... Quinquaginta florenorum...\n"
            "Gaspar Bronowski cum Consorte Aream in Circulo Crasnicensi... Centum Septuaginta florenorum...\n"
            "Anno 1638... Albertus Giżyk et Dorothea Uxor Summam Ducentorum florenorum...\n"
            "Reverendus Pater Andreas Tarnowski et Bartholomaeus Kwiechowicz... Joanni Rymarczyk...\n"
            "Reverendus Augustinus Sudołowski [?] et Jacobus Pistoris... Stanislao Betzycki\n"
            "pro Summa Trecentorum Quinquaginta florenorum vendunt...\n"
            "Famatus Młynarczyk... Quinquaginta florenorum...\n"
            "Anno 1639... Famatus Simon Laskowski... Quinquaginta florenorum... per florenos tres et grossos 13"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "198",
        "pagina": "fol. 97r",
        "data_rok": "1639–1640",
        "osoby_i_podmioty": (
            "Szymon Laskowski (z fol. 96v); "
            "Jan Betzycki; "
            "Zachariasz Rzewuski (szlachetny, nieboszczyk); "
            "Stanisław Betzycki; "
            "Andrzej Jurkiewicz; "
            "Jan Młoczek; "
            "Marcin Starzyński (cyrulik / Chirurgus); "
            "Wawrzyniec Nogay; "
            "Marcin Konedorowicz"
        ),
        "kategoria": "Sumariusz zapisów (1639–1640): cyrulik Starzyński, Nogay, Młoczek",
        "opis_sprawy": "Dokończenie zapisu Szymona Laskowskiego (1639) oraz zapisy z lat 1639–1640: Jana Betzyckiego (100 fl. dla szpitala z testamentu szlachetnego Zachariasza Rzewuskiego, 7 fl. czynszu), sprzedaż gruntu Korwowskiego Stanisławowi Betzyckiemu (150 fl.), Andrzeja Jurkiewicza z Ewą (50 fl., 3 fl. 13 gr czynszu przy ul. Kościelnej), Jana Młoczka z Agnieszką (100 fl., 7 fl. czynszu w Rynku, 1640), cyrulika Marcina Starzyńskiego (100 fl., 7 fl. czynszu), Wawrzyńca zwanego Nogay (150 fl., 10 fl. 15 gr czynszu przy ul. Lubelskiej) oraz Marcina Konedorowicza (50 fl.).",
        "kwoty_i_podatki": "100 fl. / 7 fl. czynszu (Betzycki, Młoczek, Starzyński); 150 fl. / 10 fl. 15 gr czynszu (Nogay); 50 fl. (Jurkiewicz, Konedorowicz)",
        "transkrypcja": (
            "et grossos 13 in Fundo et structura in Platea Lublinensi...\n"
            "Honestus Joannes Betzycki Pauperibus Hospitalis Crasnicensis Centum florenorum ex Testamento\n"
            "olim Nobilis Zachariae Rzewuski...\n"
            "Honesto Stanislao Betzycki per Jacobum Pisarski vendito...\n"
            "Famatus Andreas Jurkiewicz et Eva Coniuges... Quinquaginta florenorum...\n"
            "Anno 1640... Famatus Joannes Młoczek et Agnes Coniuges... Centum florenorum\n"
            "quas olim Honesta Dorothea Skroczkowa Testamento... legavit...\n"
            "Martinus Starzyński Chirurgus florenos Centum... per septem florenos...\n"
            "Honestus Laurentius dictus Nogay... Centum Quinquaginta florenorum... per florenos Decem et grossos 15...\n"
            "Martinus Konedorowicz Summam Quinquaginta florenorum..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "199",
        "pagina": "fol. 97v",
        "data_rok": "1640–1641",
        "osoby_i_podmioty": (
            "Marcin Konedorowicz (z fol. 97r); "
            "Szymon Kulepa; "
            "Maciej Kirczak; "
            "Jakub Antoni Pistoris (ks.); "
            "Herkulan Wybranowski (ks.); "
            "Paweł Niedbałka; "
            "Marcin Kurasowicz; "
            "Albert Janaszkiewicz (przeor bractwa); "
            "Jakub Łazik (krawiec); "
            "Jakub Paczek"
        ),
        "kategoria": "Sumariusz zapisów (1640–1641): Niedbałka, Kulepa, krawiec Łazik",
        "opis_sprawy": "Dokończenie zapisu Marcina Konedorowicza (50 fl., 3 fl. 15 gr czynszu) oraz zapisy z lat 1640–1641: Szymona Kulepy z Anną (50 fl., 3 fl. 15 gr czynszu), Macieja Kirczaka z Anną (32 fl., 2 fl. czynszu przy ul. Kościelnej), sprzedaż placu Pawłowi Niedbałce z Dorotą przez ks. Jakuba Antoniego Pistorisa i ks. Herkulana Wybranowskiego (100 fl., 7 fl. czynszu, 1640), Marcina Kurasowicza (80 fl.), sprzedaż placu w Rynku po Marcinie Łatkowiczu krawcowi Jakubowi Łazikowi przez przeora Alberta Janaszkiewicza (60 fl., 1641) i zapis Jakuba Paczka (60 fl.).",
        "kwoty_i_podatki": "50 fl. / 3 fl. 15 gr czynszu (Konedorowicz, Kulepa); 32 fl. / 2 fl. czynszu (Kirczak); 100 fl. (Niedbałka); 80 fl. (Kurasowicz); 60 fl. (Łazik, Paczek)",
        "transkrypcja": (
            "et Testamento Dorotheae Skroczkowa...\n"
            "conpendendo census per florenos tres et grossos 15 in Domo sua propria...\n"
            "Honestus Simon Kulepa et Anna Coniuges Summam Quinquaginta florenorum...\n"
            "Honestus Mathias Kirczak et Anna Coniuges Summam Triginta Duorum florenorum...\n"
            "Reverendus Jacobus Antonius Pistoris et Herculanus Wybranowski...\n"
            "Honestis Paulo Niedbałka et Dorotheae Coniugibus pro florenis Centum vendunt...\n"
            "Famatum Martinum Kurasowicz de Summa Octuaginta florenorum...\n"
            "Anno 1641 Feria 2da in Crastino Festi S. Michaelis Famatus Albertus Janaszkiewicz Prior Confraternitatis\n"
            "Aream Famati Martini Łatkowicz... Honestis Jacobo Łazik Sartori et uxori ejus pro Summa Sexaginta florenorum vendunt.\n"
            "Honestus Jacobus Paczek Confraternitati S. Rosarii eosdem Sexaginta florenos..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "200",
        "pagina": "fol. 97v (dublet mikrofilmu)",
        "data_rok": "1640–1641",
        "osoby_i_podmioty": (
            "Marcin Konedorowicz (zob. skan #199); "
            "Paweł Niedbałka (zob. skan #199); "
            "Jakub Łazik (zob. skan #199)"
        ),
        "kategoria": "Dublet mikrofilmu (powtórzenie fol. 97v)",
        "opis_sprawy": "Powtórna klatka mikrofilmowa karty fol. 97v (identyczna treść jak na skanie #199: zapisy Marcina Konedorowicza, Szymona Kulepy, Macieja Kirczaka, Pawła Niedbałki, Marcina Kurasowicza, Jakuba Łazika i Jakuba Paczka z lat 1640–1641).",
        "kwoty_i_podatki": "Tożsame ze skanem #199",
        "transkrypcja": (
            "[Dublet mikrofilmu — powtórzone zdjęcie karty fol. 97v, pełna transkrypcja zob. skan #199]"
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part8_records
assert len(all_records) == 200, f"Oczekiwano 200 rekordow lacznie, jest {len(all_records)}"

with open("main_data_j29_part8.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordow do main_data_j29_part8.json")
