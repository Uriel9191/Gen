#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 30 (skany 51-75 z 176, pag. 22v-34v, lata 1734-1736).
Łączy rekordy Partii 1-2 (#1-#50) z nowymi rekordami (#51-#75) do main_data_j30_part3.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part2.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

records_part3 = [
    {
        "nr_skanu": "51",
        "pagina": "pag. 22v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Sebastian Bartoszek; Janowa Chodejowska [Barbara Chodejowska]; "
            "Wojciech Tokarz (rękojemca); Matyasz Tokarz (rękojemca); "
            "Antoni Jayczyk (rękojemca); Wojciech Czeley (rękojemca); "
            "Jakub Bielecki (rękojemca); Franciszek Kosidło (rękojemca); "
            "Jakub Zysko (świadek ugody)"
        ),
        "kategoria": "Rękojemstwo / Obdukcja / Kwitacja",
        "opis_sprawy": "Trzy wpisy z sierpnia 1734 r. (poniedziałek przed św. Bartłomiejem): 1) rękojemstwo mieszczan (Wojciech i Matyasz Tokarzowie, Antoni Jayczyk, Wojciech Czeley, Jakub Bielecki, Franciszek Kosidło) za Sebastiana Bartoszka o skaleczenie sierpem Janowej Chodejowskiej; 2) obdukcja rany prawej ręki i palca wielkiego u Janowej Chodejowskiej po przeciągnięciu jej za nogę przez płot; 3) kwitacja ugody przez Barbarę Chodejowską na 6 zł i ćwierć mąki chlebowej.",
        "kwoty_i_podatki": "6 zł i ćwierć mąki chlebowej (ugoda dla Barbary Chodejowskiej)",
        "transkrypcja": (
            "22v\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da ante Festum Sancti Bartholomaei Apostoli Proxima 1734to Anno\n"
            "Przed tymże Urzędem Osobiście stanąwszy Czterech Mężów ktory wzięli na rękoimią Uczciwego Sebestyana Bartoszka ktory Casualiter przez swoię popędliwość powadziwszy się z Janową Chodejowską została Okaliczoną sierpem ciż się Obligowali jako go maią stawić do dekretu na co jako pisać nieumiejący swemi rękami znaki krzyża świętego:\n"
            "Wojciech Tokarz\n"
            "Matyasz Tokarz (+)\n"
            "Antoni Jayczyk (+)\n"
            "Woyciech Czeley (+)\n"
            "Jakub Bielecki (+)\n"
            "Franciszek Kosidło (+)\n"
            "Sub Eodem Actu\n"
            "Obductio Uczciwej Janowej Chodejowskiej Sierpem w prawą rękę Okaliczoney której to rany wzdłuż z ukosa na trzy członki y na palec Wielki u prawey ręki utyskowała mówiąc że wyrównay gdyż ten palec napuchły był które Okaliczenie stało się z okazyi Uczciwego Sebestyana Bartoszka że ią za nogę przez płot ciągnął a w tym razie skaliczoną została.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Osobiście stanąwszy Uczciwa Barbara Chodejowska lubo będąc w rękę skaliczoną iednak zdrowa na umyśle wyznała jako mi się stało zadość za skaliczenie od Uczciwego Sebestyana Bartoszka według ugody y słowa swego tudzież dania ludziom na teyże ugodzie będącym to iest Sławetnym Jakubowi Zyskowi, Wojciechowi Tokarzowi, Franciszkowi Kosidłowi jako się powinnam tym kontentować to iest złotych sześcią y ćwiercią mąki chlebowej z ktorych odebrania kwituję na co jako pisać nieumiejąca znak krzyża kładę tey obligacyą jako się nie powinna będę mścić ani ja ani mąż mój ani dzieci moje gdyż widzę że to okaliczenie z Woli Bożej stało się. Działo się w Kraśniku Dnia y Roku jako wyżey.\n"
            "Barbara Chodejowska (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "52",
        "pagina": "pag. 23",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Janowa Chodejowska [Janowa Hordyjowska]; Sebastian Bartoszek; "
            "Matyasz Iś [Matyasz Iś?] (świadek); Stanisław Pyzik (świadek); "
            "Andrzej Ziental (świadek)"
        ),
        "kategoria": "Indagacja / Inkwizycja",
        "opis_sprawy": "Indagacja z 21 sierpnia 1734 r. w sprawie między Janową Hordyjowską (Chodejowską) a Sebastianem Bartoszkiem i gromadą: zeznania trzech świadków (Matyasza Isia, Stanisława Pyzika i Andrzeja Zientala) o sporze podczas szarwarku drogowego, gdy Hordyjowska rzucała kamieniami w robotników biorących ziemię spod jej gruntu, a Bartoszek z siekierą na ramieniu wyciągnął ją za nogę przez płot.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "23.\n"
            "Indagacya w Akcyi Sławetnej Janowey Hordyjowskiej z Sławetnym Sebestyanem Bartoszkiem y tym Gromadzkim Lidem ex 21 Augusti 1734to A[nn]o\n"
            "1mo Matyasz Iś zeznał iż Hordyjowska że z pod Jey Gruntu kopano ziemię na naprawę drogi umawiała się z szafarzami y wzajemnie się szkalowali. Hordyjowska na szafarzow mowiła matałze szalwierze ludzką pracą żyjecie nie żyli byście gdy byście nie byli szafarzami szafarze jej także w siatkę takoż sami z iedę spychacz z swey grónt... Hordyjowska ciskała bryłami czyli kamieniami na robiących koło drogi aby jey nie psowali gruntu. Potym szafarze odeszli a Bartoszek przyszedł y kazał kopać z ktorym Hordyjowska wadziła się y wzajemnie nieuczciwemi szkalowali się słowy potym Bartoszek rozgniewawszy się wlazł na gorę y zciągnął Hordyjowską dziurą przez płot za nogę na dół. Jak się raniła nie widział. Quod testimonium tacto pectore comprobavit.\n"
            "2do Stanisław Pyzik zeznał że Hordyjowska wadziła się z szafarzami y kamieniami rzucała na robotnikow y publikowała szafarzow że z pod jej gruntu kazali brać ziemię na naprawę drogi. Potym szafarze odeszli a Bartoszek przyszedł do dozoru swoiey gromady ktora robiła ten szarwark. Hordyjowska wadziła się z Bartoszkiem zato że z pod jej grunta kazał brać ziemię na naprawę drogi y jak mu dokuczyła słowy wlazł Bartoszek do Hordyjowskiej na gorę y z między chwastu y wierzbiny zciągnął ją na doł za nogę mowiąc idź dalej taka taka pokaż swój grunt. Jak się raniła nie widział tylko to zeznał świadek że miał Bartoszek siekierę na ramieniu. Quod testimonium tacto pectore comprobavit.\n"
            "3tio Andrzej Ziental zeznał że szafarze wołali na robotnikow ktorzy naprawiali drogę aby y z pod Hordyjowskiej brali ziemię a Hordyjowska wołała nie kopay... Potym odeszli szafarze do miasta a Bartoszek przyszedł y kazał kopać pod gruntem jey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "53",
        "pagina": "pag. 23v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Andrzej Ziental; Sebastian Bartoszek; Janowa Chodejowska [Hordyjowska]; "
            "Jan Rodzonek [Jaś Rodzonek] (świadek); "
            "Lewek Szymonowicz (świadek)"
        ),
        "kategoria": "Indagacja / Inkwizycja",
        "opis_sprawy": "Dokończenie indagacji z 21 sierpnia 1734 r.: zakończenie zeznania Andrzeja Zientala oraz zeznania Jana Rodzonka i Żyda Lewka Szymonowicza potwierdzające rzucanie kamieniami przez Hordyjowską (aż zraniła Bartoszka w rękę) i wyciągnięcie jej przez Bartoszka za nogę na dół.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "23v\n"
            "[...] iżby nie brali ziemi... Potym rozgniewawszy się Bartoszek wlazł do niey z siekierą ktorą miał na ramieniu y zciągnął ją wziąwszy za nogę na dół w rów, taż białogłowa miała sierp w ręku ale jakim sposobem raniła się nie widział. Quod testimonium tacto pectore comprobavit.\n"
            "4to Jaś Rodzonek zeznał że Hordyjowska ciskała kamieniami w [...] na robiących koło drogi aby jej nie podkopali gruntu y wadziła się z szafarzami... Potym Bartoszek przyszedł za ktorym y szafarze w przy[...], ale już do niey nie wadził tylko Bartoszek z Hordyjowską szkalowali się wzajemnie y jak dokuczyła słowami Hordyjowska Bartoszkowi wlazł do niey na gorę y ciągnął ią z gory na drogę mowiąc idź pokaż swoy grunt. Ten Bartoszek miał siekierę w ręce taż białogłowa miała sierp to żeby rękę ale nie widział jakim sposobem raniona. Quod testimonium tacto pectore comprobavit.\n"
            "5to Lewek Szymonowicz zeznał że szafarze kazali Bartoszkowi aby poszedł do ludzi którzy naprawiali drogę jak tedy przyszedł Bartoszek kazał z obu stron brać ziemię a Hordyjowska nie dopuszczając brać z pod swego gruntu ziemię łajała Bartoszkowi żeś tego a tego co mi będziesz podkopował grunt. W tym rozgniewawszy się Bartoszek chwytał na gorę aby wlazł jak tedy lazł Hordyjowska cisnęła kamieniem y raniła Bartoszka w rękę. Bartoszek ją wziąwszy za nogę zciągnął na dół...\n"
            "[Dopis u dołu:] [...] Hordyjowska że jak ią ciągnął z gory na doł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "54",
        "pagina": "pag. 24",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Samuel Wierzbowski (ekonom generalny Ordynacji Zamoyskiej); "
            "Stanisław Zdybiowicz; Marianna Rzadkonfaranka (żona Stanisława Zdybiowicza); "
            "Ksiądz Józef Chmielecki (komisarz); Ksiądz Prałat; "
            "Ksiądz Proboszcz; Ksiądz Przeor; Ksiądz Kaznodzieja"
        ),
        "kategoria": "Intromisja / Kopia punktów komisji",
        "opis_sprawy": "Dwa wpisy z sierpnia 1734 r.: 1) intromisja kawałka sadku przy furcie (do fary) nadanego przez ekonoma Samuela Wierzbowskiego Stanisławowi Zdybiowiczowi i jego żonie Mariannie Rzadkonfarance; 2) początek „Kopii Punktów” po komisji ks. Józefa Chmieleckiego w konwencie kraśnickim Kanoników Regularnych Lateraneńskich dla władz miejskich, mieszczan i Żydów (punkty 1–3: przestrzeganie porządku w mieście, zakaz hałasów ludzi klasztornych oraz zakaz wymuszania podarunków i korzeni od synagogi z wyjątkiem dla proboszcza, przeora i kaznodziei).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "24.\n"
            "Sub Eodem Actu\n"
            "Intromissya kawałka Sadku na przedwalu za murem przy furcie do sadka mieyskiego poczynający się wzdłuż od ręce furtskiey aż kończy się po Mieszką ten sadek jest nadany z woli Wielmożnego Jmci Pana Samuela Wierzbowskiego Ekonoma Generalnego Ordynacyi Zamoyskiey Uczciwemu Stanisławowi Zdybiowiczowi y Mariannie Rzadkonfarance Małżonkom y Ich Sukcessorom do woli Jego Pańskiey.\n"
            "Kopia Punktów\n"
            "Po expedjowaney przez Przewielebnego Jmci Xięndza Jozefa Chmieleckiego Kommissarza od Nayprzewielebnieyszego Jmci Xięndza Prałata w Konwencie WW IchMciów Xięży Canonicorum Lateranensium Kraśnickim Commissyi Punkta te tak Sławetni Panowie Radni jako y Mieszczanie y Przedmieszczanie Katolicy Miasta Kraśnika jako y Żydzi tamże mieszkający Obserwować we wszystkim powinni pod Winami niżey Wyrażonemi.\n"
            "1mo PP Burmistrze y P. Woyt maią przestrzegać hałasow przez kogokolwiek w Mieście czyniącego aby rozterków nie dopuszczali osobliwie między domowemi pod Utratą Urzędow.\n"
            "2do Gdy ludzie klasztorni (jako zwykli byli na Miasto wyszedłszy czynić hałassy) lubo teraz Dekretem Commissyi w Konwencie expedyowaney maią surowy zakaz żeby ani po Mieście chodzili ani hałasowali. Jeżeliby kiedy jakie rozterki hałasy robili po mieście w tym samym punkcie dawali znać do Dworu Kraśnickiego a Dwór już będzie wiedział jak się na to użalić przed kim należeć będzie.\n"
            "3tio Ponieważ wymyślone były podarunki rożnym Osobom że teraz przez Kommissyą zakazane aby żaden z IchMciów Xięży żadnych podarunków exakcyi nie pretendował: a dopieroż z ludzi konwenckich kościelnych aby Synagoga czyli Syndyk nie ważył się tych podarunków, korzenia, miodow dawać oprócz dla Jmci Xięndza Proboszcza y Jmci Xięndza Przeora dla Jmci Xięndza Kaznodziei..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "55",
        "pagina": "pag. 24v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Ksiądz Proboszcz; Jan Chodejowski (aktor); "
            "Małżonka Jana Chodejowskiego (aktorka); Sebastian Bartoszek (pozwany); "
            "Szafarze miejscy (pozwani)"
        ),
        "kategoria": "Kopia punktów komisji / Dekret",
        "opis_sprawy": "Dwa wpisy z sierpnia 1734 r.: 1) dokończenie „Kopii Punktów” (punkty 3–6: kara 120 grzywien i 6 niedziel kordegardy w Zamościu za nieuprawnione podarunki, kwartalne płacenie wyderkafów synagogi w obecności proboszcza, zakaz dawania towarów i trunków na kwitki na poczet wyderkafów, wolny handel za gotówkę); 2) początek dekretu z soboty w święto św. Augustyna 1734 r. w sprawie Jana Chodejowskiego przeciw Sebastianowi Bartoszkowi i szafarzom miejskim o skaleczenie sierpem małżonki.",
        "kwoty_i_podatki": "120 grzywien kary i 6 niedziel więzienia (w punktach komisji)",
        "transkrypcja": (
            "24v\n"
            "[...] y dzwona nienależące na święta oktawy innym osobom aby nie dawać pod winą irremissibiliter Grzywien Sto Dwadzieścia y więzieniem w Kordygardzie Zamku Zamoyskiego Sześcio Niedzielnym.\n"
            "4to Aby Syndyk Synagogi Kraśnickiey Wyderkaffy do Kościoła należące które przed tym do rąk rożnych IchMciów gdy tylko sami IchMć pretendowali wypłacał teraz aby tylko Kwartałami przy bytności Jmci Xięndza Proboszcza komu należeć maią wypłacał pod winą wyżey wyrażoną.\n"
            "5to Co przed tym Syndyk czyli Żyd dawał rożnym IchMciom do Konwentu na ich potrzeby towary trunki dawali za kwitkami do porachunku na wyderkaffy teraz się serio przykazuie żeby na żadne kwitki czy to IchMciów Xięży okrom jednego Jmci Xięndza Proboszcza czy to ludzi kościelnych y klasztornych czy to towaru czy trunku żaden Żyd nie ważył się dawać na Wyderkaffy pod utratą tego wszystkiego co by który Żyd dał y pod winą wyżey wyrażoną.\n"
            "6to Kto by zaś przysłał gotowe pieniądze albo płacił zaraz czy towary czy trunki wolno przedać byle sobie każdy wziął do Konwentu a nie po domach siadano zkąd hałassy bywały y bywają co się y to namienia na Żydów pod winą wyżey wyrażoną.\n"
            "Actum Crasnicij Die Sabbathi ipso Festo Sancti Augustini Proxima 1734to Anno\n"
            "W Sprawie y Akcyey między Uczciwym Janem Chodejowskim Aktorem a Pozwanemi Uczciwym Sebestyanem Bartoszkiem y Szafarzami Mieyskiemi ato ratione skaliczenia sierpem Małżonki Aktora z okazyi pozwanego Sebestyana Bartoszka że za nogę ciągnął przez płot y w tym razie skaliczona została w rękę wzdłuż rany z ukosa na trzy członki y jako się z Inkwizycyi pokazało że Bartoszka że ią za nogę ciągnął do którego skaliczenia prawie byli motorami gdyż się z nią wadzili pierwey. Sąd między Stronami kontrowersye przesłuchawszy y z Inkwizycyi wyrozumiawszy nakazuie aby pozwany lubo był zagodził Małżonkę Aktora y na to tym ludziom..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "56",
        "pagina": "pag. 25",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Sebastian Bartoszek; Szafarze miejscy; Jan Chodejowski; Małżonka Jana Chodejowskiego; "
            "Szymon Frankiewicz (burmistrz ustępujący); Adam Wilczyński (burmistrz obejmujący); "
            "Jakub Łaszkowicz z Pasieki; Stanisław Zdybiowicz; Michał Grymuza; "
            "Mosiek Eliaszowicz [Mosko Eliaszowicz] (rzeźnik); "
            "Andrzej Synkowicz; Magdalena Śmigurówna (żona Andrzeja Synkowicza)"
        ),
        "kategoria": "Dekret / Uchwała sympli / Taksa / Kwitacja długu",
        "opis_sprawy": "Pięć wpisów z przełomu sierpnia i września 1734 r.: 1) dokończenie dekretu dla Sebastiana Bartoszka i szafarzy (14 zł cyrulikowi, 6 zł aktorce, grzywna szafarzom, więzienie i deprekacja); 2) uchwała z 30 VIII 1734 r. o składce na 7 sympli (po 46 zł 21 gr każda); 3) oddanie prezydencji Adamowi Wilczyńskiemu przez Szymona Frankiewicza (6 IX 1734); 4) taksa zastawów (niebieski kontusz z futrem, czerwony pas harasowy i sznurówka Jakuba Łaszkowicza z Pasieki — 14 zł i 2 zł; zielona spódnica kromrasowa z agramentem Stanisława Zdybiowicza — 10 zł; 4 nici korali wagi 8 łutów Michała Grymuzy — 24 zł); 5) początek kopii kwitacji Moska Eliaszowicza dla Andrzeja Synkowicza i Magdaleny Śmigurówny.",
        "kwoty_i_podatki": "14 zł (cyrulikowi) + 6 zł (aktorce); 7 sympli po 46 zł 21 gr; taksy: 14 zł + 2 zł (Łaszkowicz), 10 zł (Zdybiowicz), 24 zł (Grymuza)",
        "transkrypcja": (
            "25.\n"
            "[...] dała słowo y rękę jako miała kontentować za to skaliczenie złotych sześć y mąki ćwierć cyrulikowi gdzie miał się kontentować zło: 10 którey ugody kasuje gdyż w nią nie wchodzili szafarze więc teraz Sebestyan Bartoszek ma dać cyrulikowi za wygoienie ręki tudzież głowy y nogi co utyskuje Aktorowa złotych Nro 14 Aktorce zaś za cierpliwość y omieszkanie maią szafarze do tych sześciu złotych co wzięła po grzywnie iednej dać po przeczytaniu tego dekretu maią iść na więzienie z którego nie wynidą aż poko się nie zaręczą jako maią uspokoić tak Aktorkę jak y cyrulika po wyjściu z więzienia aby deprekacyą uczynili Aktorowi y Aktorce.\n"
            "Dnia 30 Sierpnia 1734 Roku za Prezydencyi Sław. Szymona Frankiewicza Uchwalona Składka na Sympel Siedm każda sympla po złotych Nro 46 gr 21 przy bytności Pospólstwa Ławników y Cechmistrzów.\n"
            "Dnia 6go Września 1734 Roku Prezydencyą Odebrał Sławetny Adam Wilczyński od Sławetnego Szymona Frankiewicza na Niedziel Cztery.\n"
            "Actum Crasnicij Coram Officio Consulari in Vigilia Nativitatis Beatissimae Virginis Mariae Proxima 1734 Anno\n"
            "Taxa kontusza niebieskiego futrem podszytego mało przechodzony paklakowy z sznurkiem włóczkowym y guzikami cynowemi jest otaksowany złotych Nro 14 gdyż futro stare mieyscy wytarte y gołe ten kontusz iest Jakuba Łaszkowicza z Pasieki, Sznurówka czerwona rewersowa z grubieśki nogatem tugie iest otaksowana złotych dwa, pas czerwony harasowy otaksowany złotych dwa jak sznurówka tak y pas tegoż Łaszkowicza, Spódnica kromrasowa zielona z agramentem iest otaksowana złotych Nro 10 ta spódnica iest Stanisława Zdybiowicza, Korali nici cztery ważyły łutów Ośmy otaksowali kupcy złotych Nro 24 gdyż białe y robaczywe te korale były Michała Grymuzy.\n"
            "Kopia Karty daney ręką Moska Eliaszowicza Rzeźnika podanej Uczciwemu Andrzejowi Synkowiczowi y Magdalenie Śmigurównie Małżonkom y Ich Sukcessorom w niżey Opisany sposób.\n"
            "Działo się w Urzędzie Radzieckim Przysięgłym Kraśnickim w Domu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "57",
        "pagina": "pag. 25v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (burmistrz); Mosko Eliaszowicz (rzeźnik); "
            "Andrzej Synkowicz; Magdalena Synkowiczowa [Magdalena Śmigurówna]; "
            "Leybus Boruchowicz; Gawłowski (bednarz z Urzędowa); Borowski (z Urzędowa); "
            "Błażej Kamiński (aktor); Kazimierz Kamiński (syn Błażeja, aktor); "
            "Jakub Węgorek (pozwany); Matyasz Solecki (nieboszczyk)"
        ),
        "kategoria": "Kwitacja długu / Taksa zastawów / Spór o krowę",
        "opis_sprawy": "Trzy wpisy z jesieni 1734 r.: 1) dokończenie kwitacji Moska Eliaszowicza z 7 IX 1734 r. z długu 173 zł 15 gr (karta spłonęła w pożarze miasta); 2) taksa z 23 XI 1734 r. przyniesiona przez Leybusa Boruchowicza: jubka granatowa (11 zł), niebieski żupan kitajowy Gawłowskiego bednarza z Urzędowa (10 zł 15 gr) i pas półjedwabny Borowskiego z Urzędowa (4 zł 15 gr); 3) początek sprawy Błażeja i Kazimierza Kamińskich przeciw Jakubowi Węgorkowi o krowę po nieboszczce matce.",
        "kwoty_i_podatki": "173 zł 15 gr (kwitowany dług); taksy: 11 zł, 10 zł 15 gr, 4 zł 15 gr",
        "transkrypcja": (
            "25v\n"
            "[...] Sławetnego Szymona Frankiewicza Burmi: Kraśni: d. 7 Września 1734tego Roku że mając dług Niewierny Mosiek Eliaszowicz Rzeźnik zło: Nro 173 gr 15 u Uczciwego Andrzeja Synkowicza która Summa była zapisana na Chałupie która pod czas pogorzenia Miasta zgorzała jako miał kartę tenże Mosiek Eliaszowicz na ten dług ręką Andrzeja Synkowicza y Małżonki Jego podpisaną. Więc Urzędownie tenże Mosiek Eliaszowicz Andrzeja Synkowicza y Magdalenę Synkowiczową Małżonków kwituie y Sukcessorow Ichże teraz y na potym będących jako się nie powinien będzie upominać ani tymże Małżonkom ani Sukcessorom ich ta zaś karta co zginęła gdyby ią kto nalazł albo litera y tym pomieniony Mosiek Eliaszowicz nie powinien się upominać o tenże dług wyżey wyrażony gdyż tamta karta przeszła żadnego waloru mieć nie powinna na co pomieniony Mosiek Eliaszowicz swą ręką po Hebraysku na Extrakcie podpisał się Die et Anno ut Supra.\n"
            "Dnia 23 9bris 1734 Roku przyniosł do Taksy Leybus Boruchowicz trzy zastawy Jubkę Granatową futrem białym podszytą Sukno nicowane y futro dużo ztarte y zdechowane y ręka wytarta dużo przechodzona iest otaksowana złotych Nro 11, Żupan Kitajowy niebieski dużo przechodzony y dziury połatane iest otaksowany złotych sześć okrom guzików których było Nro 12 podłego bardzo srebra te zastawy dwie Jubka y Żupan iest Gawłowskiego Bednarza z Urzędowa, Pas półjedwabny w prążki otaksowany złotych cztery y gr 15 ten pas iest Borowskiego z Urzędowa.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sancti Francisci Confessoris Proxima 1734to Anno\n"
            "W Sprawie y Akcyey między Panem Błażejem y Synem Jego Kazimierzem Kamińskimi Aktorami a Pozwanym Uczciwym Jakubem Węgorkiem ato ratione krowy którą z powieści Aktorów że świeżey pamięci Matki Soleckiej nie dał na wieki tylko do śmierci poko Nieboszczka Matka żyć będzie aby jako mogła mieć wikt do życia swego. Pozwany zaś powiada że ją dał był na wieki y żadnej tenże będzie czynić co się podoba który to krowę pozwany po śmierci żony swoiey przedał gdyż miał expensa na pogrzeb Matki Nieboszczki a nieboszczyka Soleckiego. Sąd zważywszy kontrowersye między Stronami na-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "58",
        "pagina": "pag. 26",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Ksiądz Mikołaj Tergulowicz (kanonik regularny, profesor filozofii, promotor bractwa różańcowego); "
            "Błażej Kamiński; Kazimierz Kamiński; Jakub Węgorek; "
            "Matyasz Furman (pozwany); Ksiądz Rużycki; Ksiądz Proboszcz"
        ),
        "kategoria": "Dekret / Zgorszenie w kościele",
        "opis_sprawy": "Dwa wpisy z października 1734 r.: 1) dokończenie dekretu w sprawie krowy Kamińskich i Jakuba Węgorka (nakaz oddania krowy oraz 4 zł i 7 zł w 2 ratach po 3 zł 15 gr ks. Mikołajowi Tergulowiczowi, promotorowi bractwa różańcowego, oraz 11 zł i 3 par trzewików aktorom); 2) dekret w sprawie Matyasza Furmana, który w kościele Św. Ducha podczas Mszy św. celebrowanej przez ks. Rużyckiego przyszedł pijany, śpiewał i całować się chciał — kara 2 funtów wosku na świece, leżenia krzyżem ze świecą przez sumę lub jutrznię, 2 grzywien, więzienia i deprekacji przed proboszczem i ks. Rużyckim.",
        "kwoty_i_podatki": "4 zł + 7 zł (w 2 ratach po 3 zł 15 gr) ks. Tergulowiczowi; 11 zł i 3 pary trzewików Kamińskim; 2 funty wosku i 2 grzywny (Furman)",
        "transkrypcja": (
            "26.\n"
            "[...]kazuie aby pozwany dał za tę krowę dnia dzisieyszego Jmci Xięndzu Mikołajowi Tergulowiczowi Canonicowi Regularnemu Lateraneńskiemu Aktualnemu Filozofii Professorowi oraz Promotorowi Confraternitatis Sacratissimi Rosarii naprzód złotych cztery złotych zaś siedm dwiema ratami po złotych trzy y gr Nro 15 iedna rata na św. Marcin a druga na Świętych Trzech Królów które to wyżey specyfikowane pomienionemu Jmci Xięndzu Promotorowi to iest Mikołajowi Tergulowiczowi PP. Aktorowie zlecili aby się do Jego rąk a nie kogo innego dostały y oddane były to się zaś pozwanemu nakazuie ninieyszym dekretem aby sposób mógł mieć choć by naycięży miało być na niego inquantum by Jmć Xiądz Mikołay Tergulowicz stąd odjechał aby mu oddane były nim wyjedzie to bez żadnych dylacyi ani wymówki albo pruznych terminow oddawał na czasy naznaczone. Aktorom zaś tey racyi tylko złotych jedenaście sąd nakazuie dać pozwanemu za tę krowę że dał Aktorowi par trzewikow trzy y samej ciąg bydła nieczącego to uczyni y z kosztami prawnemi złotych Nro [...]\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Festum Hedvigis 1734to Anno\n"
            "W Sprawie y Akcyey Matyasza Furmana który podczas Mszy Świętey odprawującey się u Świętego Ducha przyszedłszy pijany śpiewał y całować się garne inaczej starał. Za tak wielki dyshonor Boski y dystrakcyą Jmci Xięndzu Rużyckiemu Mszę Świętą Celebrującemu Sąd ninieyszy nakazuie aby dał wosku na świece do Świętego Ducha funtów dwa krzyżem aby leżał przez Maturę albo przez Sumę krzyżem w kapie a świecę w ręce aby trzymał. Grzywien ma dać dwie iedną Sądowi drugą Jmci Xięndzu Rużyckiemu. Na więzienie zaś ma iść z którego nie wynidzie aż się zaręczy jako to wszystko wypełni co iest dekretem nakazano jak zaś czas upatrzy po uspokojeniu aby deprekacyą uczynił IchMciom Xięży a osobliwie dwiema Jmci Xięndzu Proboszczowi y Jmci Xięndzu Rużyckiemu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "59",
        "pagina": "pag. 26v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Matyasz Fruga (wnioskodawca / protestujący); "
            "Janowa Garlikowa [Janowa Gardzikowa?] (świadek); "
            "Janowa Chodejowska; "
            "Sara [Niewierna Sara niewiastka Eliaszowa] (świadek); Śmigielski; "
            "Grzegorz Pilaszkiewicz (świadek); "
            "Jan Chodejowski (pozwany)"
        ),
        "kategoria": "Inkwizycja / Protestacja",
        "opis_sprawy": "Dwa wpisy z listopada 1734 r. (wtorek po św. Marcinie): 1) inkwizycja na instancję Matyasza Frugi przeciw Janowej Chodejowskiej — zeznania Janowej Garlikowej, Żydówki Sary (synowej Eliaszowej) i Grzegorza Pilaszkiewicza o awanturze i przewróceniu się Chodejowskiej w błoto przed Śmigielskim; 2) protestacja Matyasza Frugi przeciw Janowi Chodejowskiemu o zniesławienie (nazwanie złodziejem) i uderzenie pięścią.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "26v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria tertia post Festum Sancti Martini Episcopi proxima 1734to A[nn]o\n"
            "Na Instancyą Uczciwego Matyasza Frugi wysłuchana iest Inkwizycya Uczciwa Janowa Garlikowa to zeznała pod sumieniem żem nie widziała Maryaszka jeno to że biegła Janowa Chodejowska za Mariaskiem Frugą a chłopa porwała y zawróciła się na dołach przez dobrocią sama a się Marias Fruga nie obejrzał na nią choć miał po potrzebie.\n"
            "Drugi Świadek Niewierna Sara niewiastka Eliaszowa to zeznała że ja pod jarmace siedziałam na pod sieniu a Chodejowska szła z Miasta pijana bardzo y niosła naczynie gliniane a Maryas Fruga prowadził syna Chodejowskiey za rękę y podkoliwszy w bramie Lubelskiey ona obaczywszy rzuciła się na niem y chcąc go [...] srogo y sama się wywróciła w błoto przed Śmigielskim drugi raz przed dobrocią alem tego nie widziała żeby ją Fruga popchnął ale się na nią y oglądał.\n"
            "Sub Eodem Actu\n"
            "Sławetny Grzegorz Pilaszkiewicz na Instancyą Matyasza Frugi to zeznał Sub Juramento suo iż mnie Chodejowska ukąsić chciała dwa razy jedną przed Abramem a drugą przed Płotnikiem i musiałem ią odpędzić za rękę.\n"
            "Sub Eodem Actu\n"
            "Stanąwszy personaliter Uczciwy Matias Fruga solennie się protestował przeciw Sławetnemu Janowi Chodejowskiemu że zapomniawszy bojaźni Bożey y przykazania bliźniego publikował w Kraśniku przy sądzie złodziejem okradłeś [...] i szelmą publice bestia pobidła na serce rzekł mowiąc y zaszczuł pięścią bijąc na co protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "60",
        "pagina": "pag. 27",
        "data_rok": "1734–1735",
        "osoby_i_podmioty": (
            "Stanisław Myśliwiec; Jan Chodejowski (sprzedawca); "
            "Barbara Chodejowska (sprzedawczyni); "
            "Mosiek Jakubowicz [Niewierny Mosko Jakubowicz] (nabywca); "
            "Rywka Jankowiczówna (nabywczyni, żona Mośka Jakubowicza); "
            "Wojciechowa Zdybiowa; Eliasz Moskowicz; "
            "Szymon Frankiewicz (burmistrz); Szymon Marszałek (burmistrz); "
            "Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (ławnik); "
            "Andrzej Sadowski (pisarz); Wojciech Bojek (strażnik miejski)"
        ),
        "kategoria": "Libertacja budowlana / Intromisja nieruchomości",
        "opis_sprawy": "Dwa wpisy z 1734 i 1735 r.: 1) libertacja budowlana dla Stanisława Myśliwca na ogrodzie kupnym Foxowskim (przed św. Elżbietą 1734 r.); 2) intromisja z marca 1735 r. (czwartek przed niedzielą Laetare) chałupki i sadku za Bramą Lubelską (niegdyś Mrozowskiego, między Wojciechową Zdybiową a winiarnią Eliasza Moskowicza i płotem szpitala Św. Ducha), sprzedanych przez Jana i Barbarę Chodejowskich Żydom Mośkowi Jakubowiczowi i Rywce Jankowiczównie za 65 zł (w obecności burmistrzów, ławnika, pisarza i strażnika Wojciecha Bojka).",
        "kwoty_i_podatki": "65 zł (cena chałupki i sadku za Bramą Lubelską)",
        "transkrypcja": (
            "27.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Elisabethae Viduae 1734 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Stanisław Myśliwiec żądał od pomienionego Urzędu Libertacyi na budowanie się chałupy na Ogrodzie kupnym nazwanym Foxowski Tenże Urząd stosując się do dawnego zwyczaju jako który się budował miał libertacyą na sześć niedziel od podatku Mieyskiego okrom Rzeczypospolitey podatku y czynszu Dworskiego. Więc y teraz pomienionemu Stanisławowi Myśliwcowi daie Urząd Libertacyą na kwaterę pola y na Ogrod na ktorym się buduje do Roku sześciu niedziel na co dla lepszej wagi rękami własnemi podpisali się na Extrakcie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Laetare Proxima 1735 Anno\n"
            "Intromissya Chałupki y Sadku za Bramą Lubelską leżącego z iedney strony wzdłuż ciągnącego się wedle rowu gdzie wierzby stoją aż naprzeciw Chałupy Wojciechowej Zdybiowey z drugiej strony Starozakonnego Eliasza Moskowicza ciągnącego się wedle płotu Szpitalnego Świętego Ducha. Tęż Chałupkę y Sadek quondam nazwany Mrozowskiego przedali Sławetny Jan Chodejowski y Barbara Małżonkowie Niewiernemu Moskowi Jakubowiczowi y Rywce Jankowiczównie Małżonkom y Ich Sukcessorom czasy wiecznemi za Summę złotych sześćdziesiąt y pięć z których odebrania przedawcy kupców swoich y Ich Sukcessorow kwitują y wolnemi czynią którym wolno będzie dać przedać darować y na swój pożytek jako naylepiej obrócić y Ich Sukcessorom dopuszczając im wolney Intromissyi y spolney possessyi na którą Intromissyą Condescendowali Sławetni Mężowie Szymon Frankiewicz, Szymon Marszałek, Andrzej Zdybiowicz Burmistrze, Franciszek Kosidło Ławnik, Andrzej Sadowski Pisarz którzy według Prawa Magdeburskiego po trzy kroć obwoławszy przez Opatrznego Wojciecha Bojka Strażnika Mieyskiego pod zieloną ruzgą oddali Quod Actis praesentibus Connotatum."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "61",
        "pagina": "pag. 27v",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Józef Gorajski (sprzedawca); Eliasz Gorajski (sprzedawca); Szymon Gorajski (sprzedawca); "
            "Mosko Jakubowicz (nabywca); Rywka Jankowiczówna (nabywczyni); "
            "Andrzej Synkowicz; Żyd Gąsiorek; Łęblowski; "
            "Kisiel Lewkowicz (starozakonny, protestujący); "
            "Dawid Boruchowicz (pozwany); Szmel [Szmel?] (obywatel kraśnicki, pozwany); "
            "Pan Komisarz Pułku Nowotroieckiego; "
            "Michał Grymuta (protestujący); Piotr Potokowicz (pozwany)"
        ),
        "kategoria": "Intromisja placu / Protestacja",
        "opis_sprawy": "Trzy wpisy z marca 1735 r.: 1) intromisja pustego placu Synkowiczowskiego za Bramą Lubelską (obok placów Żyda Gąsiorka i Łęblowskiego), sprzedanego przez braci Józefa, Eliasza i Szymona Gorajskich Żydom Mośkowi Jakubowiczowi i Rywce Jankowiczównie za 20 zł; 2) protestacja Kisiela Lewkowicza przeciw Dawidowi Boruchowiczowi i Szmelowi o napad na drodze i zabranie konia, 10 serów i garcy masła wiezionych dla Komisarza Pułku Nowotroieckiego; 3) protestacja Michała Grymuty przeciw Piotrowi Potokowiczowi o potajemne zabranie koryta garbarskiego.",
        "kwoty_i_podatki": "20 zł (cena placu Synkowiczowskiego); koń, 10 serów i garce masła",
        "transkrypcja": (
            "27v\n"
            "Sub Eodem Actu\n"
            "Intromissya pustego placu nazwanego Synkowiczowskiego z ogrodem do maięcia Rynkowych leżącego wedle drogi ku Bramie Lubelskiey z iedney strony placu Żyda Gąsiorka z drugiej strony także placu pustego Łęblowskiego tenże plac nie cały gdyż Andrzej Synkowicz uprzedał był kawałek Awnerowi Żydowi a od Synkowicza dostał się według Mośkowi Gorajskiemu po śmierci Ojca swego Niewierny Józef y Eliasz z synem bratem swym Szimem Gorajskim przedali Niewiernemu Moskowi Jakubowiczowi y Rywce Jankowiczównie Małżonkom y Ich Sukcessorom czasy wiecznemi za Summę złotych Dwadzieścia na ktorey Intromissyi byli ciż Sławetni Mężowie jako są wyżey wyrażeni Quod Actis praesentibus Connotatum.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta ante Dominicam Passionis 1735 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Kisiel Lewkowicz Obywatel Kraśnicki z wielkim żalem solennie się protestował przeciw Niewiernym Dawidowi Boruchowiczowi y Szmelowi Obywatelom Kraśnickim którzy zdybawszy jadącego protestanta na drodze dobrowolney ku Kraśnikowi pijani będąc protestanta bez dania Okazyi szarpali na drodze y konfuzyą wielką nakarmili słowami nieuczciwemi temuż protestantowi wzięli konia w drodze serow 10 y masła garcek co wiozł dla Pana Komissarza Pułku Nowotroieckiego y do tych czas nie oddają jak wozek tak serow y masła o co iterum atque iterum protestans protestował się.\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi ante Dominicam Passionis Proxima 1735 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Michał Grymuta solennie się protestował przeciw Uczciwemu Piotrowi Potokowiczowi iż On nie opowiedziawszy się protestantowi cichym nocnym sposobem wywiozł koryto z domu protestanta o czym protestant nie wiedział ani słyszał jakim sposobem czyli kupił u Małżonki Jego czyli jakim inszym sposobem o co protestant iterum atque iterum protestuie się y chce się rozsądzić zanim czyli słusznie to uczynił."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "62",
        "pagina": "pag. 28",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Piotr Potokowicz (reprotestujący / pozwany); "
            "Michał Grymuta (aktor); Małżonka Michała Grymuty"
        ),
        "kategoria": "Reprotestacja / Dekret",
        "opis_sprawy": "Dwa wpisy z poniedziałku przed Niedzielą Palmową 1735 r.: 1) reprotestacja Piotra Potokowicza przeciw Michałowi Grymucie, wyjaśniająca, że kupił koryto garbarskie dobrowolnie od jego żony na jej pilną potrzebę; 2) dekret w sporze o koryto garbarskie: sąd pozostawia koryto u Potokowicza (za 14 zł i parę trzewików zapłaconych żonie) z prawem wykupu przez Grymutów, karze pozwanego 1 grzywną za kupno bez wiedzy męża i nakazuje małżonkom zgodę ze względu na dwoje nieletnich dzieci.",
        "kwoty_i_podatki": "1 grzywna Sądowi (Potokowicz); 14 zł i para trzewików (cena zapłacona za koryto)",
        "transkrypcja": (
            "28.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Dominicam Palmarum Proxima 1735 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Piotr Potokowicz reprotestował się przeciwko Sławetnemu Michałowi Grymucie iż On niewinnie nie będąc mu w szelągu winnym turbuic y pozywa do Prawa o co iterum atque iterum reprotestował się że to Koryto nie z żadnego przymusu Małżonki Michała Grymuty kupił ale dobrowolnie zgodziwszy się z nią zapłacił na jej pilną potrzebę gdyż się nie miała czym sustentować.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Sławetnym Michałem Grymutą Aktorem a Pozwanym Uczciwym Piotrem Potokowiczem ato ratione Koryta garbarskiego ktore kupił bez wiadomości Aktora u Małżonki Aktorowey. Sąd między Stronami zważywszy między Stronami kontrowersye y zważywszy że lubo Małżonka Aktorowa przedała jako swoie dziedziczne z Nieboszczykiem Mężem czasy wiecznemi pozwanemu ale uważając na przyszły czas że są dziatek dwoie Nieboszczykowskich ktorym może dać Bóg że mogą dorosnąwszy potrzebna będzie garbarnia jako maią y choć w zastawie ale może być wykupione a do tego że wiadomości nie uczynił Aktorowi więc tego koryta Sąd bliższym czyni pozwanego aby to koryto było przy nim dotąd poko Oni Sami Aktor z żoną swoią za swe własne pieniądze nie wykupią a nie zapożyczane u nikogo na toż koryto a gdy im możno będzie wykupić aby to koryto dochował do wzrostu tych dzieci y w tym Sąd nakazuie aby garbarnia wolna była Aktorowi do wykupienia koryta. Zato zaś że ważył bez wiadomości Aktorowey kupować gdyż między Stadłem pięknie y lepiej że choć się poróżnili między sobą to swojego czasu mogą się pogodzić za które kupno bez opowiedne lubo był więcey zasłużył ale uważając należy teraznieysze aby dał Sądowi grzywnę iedną y aby publicznie się przeprosili przy Sądzie to się przykazuje y Aktorowi aby dalszych kłótni między sobą z żoną nie czynił bo broń Boże aby jakiego nie szczęścia między sobą nie uczynili a do hałasow y turbacyi Pospólstwa nie przyprowadzili na to koryto wzięła Małżonka Aktorowa u pozwanego złotych Nro 14 y parę trzewikow okrom kosztów na sprowadzenie do siebie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "63",
        "pagina": "pag. 28v",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Szymon Synkowicz (sprzedawca); Katarzyna Boroniowna (sprzedawczyni, żona Szymona Synkowicza); "
            "Stanisław Sidacki (nabywca); Maryanna Zdybiówna (nabywczyni, żona Stanisława Sidackiego); "
            "Mikołaj Okun (ławnik); Szymon Frankiewicz (burmistrz); Szymon Marszałek (burmistrz); "
            "Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (ławnik); Andrzej Sadowski (pisarz); "
            "Andrzej Gawlik (woźny / sługa miejski); "
            "Jakubowa Słomowiczowa [Niewierna Jakubowa Słomowiczowa] (wdowa); "
            "Izrael Jakubowicz; Maier Jakubowicz; Zaimwel Lewkowicz (zięć wdowy); "
            "Szyja Moskowicz; Wulf Chemiowicz"
        ),
        "kategoria": "Intromisja / Ugoda majątkowa",
        "opis_sprawy": "Dwa wpisy z lata 1735 r.: 1) intromisja ogrodu i sadku Borosiowskiego (między miedzami Mikołaja Okunia i ogrodem Troyczakowskim aż do Grymuzińskiego), sprzedanych przez Szymona Synkowicza i Katarzynę Boroniównę Stanisławowi Sidackiemu i Maryannie Zdybiównie za 25 zł (środa po Zesłaniu Ducha Świętego 1735 r.); 2) początek ugody między wdową Jakubową Słomowiczową z synami Izraelem i Maierem a zięciem Zaimwelem Lewkowiczem o placyk między domami Szyi Moskowicza i Wulfa Chemiowicza (posag 95 zł, matki 35 zł, dopłata 70 zł w ratach: 20 zł i 50 zł).",
        "kwoty_i_podatki": "25 zł (ogród Borosiowski); 95 zł + 35 zł + 70 zł (20 zł + 50 zł w ugodzie o plac)",
        "transkrypcja": (
            "28v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Pentecostes Proxima 1735 Anno\n"
            "Intromissya Ogrodka y Sadku nazwanego Borosiowski leżący między Miedzami z iedney strony Sławetnego Mikołaia Okunia z drugiey strony między quondam nazwanego Ogrodka Troyczakowskiego ciągnący się Ogrodek od miedzy Troyczakowskiey wzdłuż aż do Chałupy Sław. Mikołaia Okunia Sadek zaś klinem zachodzi pod Górę y styka się z Sadkiem jak Mikołaia Okunia Sadkiem tak y z Grymuzińskim Tenże Ogrodek y Sadek przedali Uczciwy Szymon Synkowicz y Katarzyna de gente Boroniowna Małżonkowie Sławetnemu Stanisławowi Sidackiemu y Maryannie Zdybiównie Małżonkom y Ich Sukcessorom czasy wiecznemi za Summę Złotych 25 dali przedali darowali y wiecznemi czasy rezygnowali na którey Intromissyi byli Sław. Mężowie Szymon Frankiewicz Szymon Marszałek Andrzej Zdybiowicz Burmistrze Mikołay Okun Franciszek Kosidło Ławnicy Andrzej Sadowski Pisarz którzy według Prawa Magdeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali.\n"
            "Między Niewierną Jakubową Słomowiczową Wdową Obywatelką Kraśnicką y Synami dwiema Izraelem y Maierem Jakubowiczami z iedney strony się po[...] y w niczym nieodmienna Ugoda z drugiej strony między Zaimwelem Lewkowiczem zięciem teyże pomienioney Wdowy w niżey Opisaney sposób że tenże Zaimwel pomieniony kupił placek mały między domami z iedney strony Szyi Moskowicza z drugiey strony Wulfa Chemiowicza od teyże pomienioney Wdowy y Synow Jey pomienionych a szwagrow tegoż Zaimwela który to Zaimwel maiąc posag po Żonie a siostrze tychże przedawców na placku pomienionym złotych 95 a Matczynych złotych 35 tenże Zaimwel powinien dodać pomienionym przedawcom według ugody złotych 70 co instanter złotych 20 a złotych 50 powinien dać będzie od Dnia y Roku niżey specyfikowanego za dwie roty bez żadney turdacyi y Prawnych terminow przy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "64",
        "pagina": "pag. 29",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Eliasz Moskowicz; Maier Moskowicz (syndyk synagogi kraśnickiej); Mosiek Jakubowicz; "
            "Jakubowa Słomowiczowa (wdowa); Zaimwel Lewkowicz; Łyśla Jakubowiczówna (żona Zaimwela); "
            "Izrael Jakubowicz; Maier Jakubowicz; Szyja Moskowicz; Wulf Chemiowicz; "
            "Szymon Frankiewicz (burmistrz); Adam Wilczyński (burmistrz); Szymon Marszałek (burmistrz); "
            "Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (ławnik); Andrzej Sadowski (pisarz); "
            "Andrzej Gawlik (sługa miejski); "
            "Andrzej Grzymałowski (mieszczanin janowski, aktor); "
            "Mateusz Koszykowicz (pozwany); Małżonka Mateusza Koszykowicza"
        ),
        "kategoria": "Ugoda (podpis hebrajski) / Intromisja placu w Rynku / Dekret",
        "opis_sprawy": "Trzy wpisy z lipca–września 1735 r.: 1) dokończenie ugody Słomowiczów z 24 VII 1735 r. w obecności Eliasza i Maiera Moskowiczów (syndyka synagogi) oraz Mośka Jakubowicza, z podpisem hebrajskim; 2) intromisja z sierpnia 1735 r. placu w Rynku (6 × 17 łokci) między domami Szyi Moskowicza i Wulfa Chemiowicza dla Zaimwela Lewkowicza i Łyśli Jakubowiczówny (w 200 zł i 35 zł dopłaty dla szwagrów); 3) początek sprawy Andrzeja Grzymałowskiego z Janowa przeciw Mateuszowi Koszykowiczowi i jego żonie o dług 10 zł (8 zł owsa, 1 zł 4 gr na płótno pod żupan).",
        "kwoty_i_podatki": "100 zł + 100 zł + 35 zł (plac w Rynku); 10 zł (dług Koszykowicza: 8 zł + 1 zł 4 gr)",
        "transkrypcja": (
            "29.\n"
            "[...] którey Ugodzie byli praesentes Starozakonni Eliasz Moskowicz Maier Moskowicz Syndyk Synagogi Kraśnickiey Mosiek Jakubowicz brat rodzony tychże pomienionych przedawców na co się w Urzędzie Radzieckim swemi rękami podpisali Datum w Kraśniku Dnia 24 Julij 1735 Anno\n"
            "[Podpis hebrajski]\n"
            "Actum Crasnicij Coram Officio Consulari Feria Tertia post Festum Assumptionis Beatissimae Virginis Mariae Proxima 1735 Anno\n"
            "Intromissya Kawałka Placu w Rynku leżącego między Domami Starozakonnych z iedney strony Szyi Moskowicza z drugiey strony Wulfa Chemiowicza który kawałek placu dała w wiano Niewierna Jakubowa Słomowiczowa Wdowa Obywatelka Kraśnicka Niewiernemu Zaimwelowi Lewkowiczowi y Łyśli Jakubowiczównie Małżonkom w złotych stu, drugie złotych sto tenże pomieniony Zaimwel Lewkowicz dopłacił y z kosztami Matce Żoniney złotych 35 szwagrom dwiema Izraelowi y Maierowi według ich kwitacyi po hebraysku podpisanych których siedziała którey Intromissyi Condescendowali Sławetni Mężowie Szymon Frankiewicz Adam Wilczyński Szymon Marszałek Andrzej Zdybiowicz Burmistrze Franciszek Kosidło Ławnik Andrzej Sadowski Pisarz którzy według Prawa Magdeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną ruzgą oddali tego placu iest łokci sześć wszerz a wzdłuż łokci siedemnaście.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Die Sabbathi post Festum Exaltationis Sanctae Crucis Proxima 1735 Anno\n"
            "W Sprawie y Akcyey między Uczciwym Andrzejem Grzymałowskim Mieszczaninem Janowskim Aktorem Sprawy a Pozwanym Uczciwym Mateuszem Koszykowiczem y Małżonką Jego ato ratione długu złotych 10 co sobie pozwani pretenduią u Aktora które to złotych 10 takowym sposobem pożyczyła Małżonka pozwanego Aktorowi będącemu na ten czas Młodzianem naprzód owies zło: 8 na płótno pod żupan zło: 1 gr 4 będąc chorym Aktor..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "65",
        "pagina": "pag. 29v",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Andrzej Grzymałowski (mieszczanin janowski); Mateusz Koszykowicz; "
            "Andrzej Zdybiowicz (rezydent / burmistrz); "
            "Eliasz Herszkowicz (wnioskodawca); Chaja Jaśkówna (żona Eliasza Herszkowicza); "
            "Balcerowa Raczmirka [Balcerowa Rzeźniczka?] (świadek)"
        ),
        "kategoria": "Dekret / Ugoda / Inkwizycja",
        "opis_sprawy": "Trzy wpisy z września 1735 r.: 1) dokończenie dekretu i ugoda między Andrzejem Grzymałowskim a Mateuszem Koszykowiczem (Grzymałowski deklaruje zapłacić 20 zł na św. Franciszka w obecności burmistrza Andrzeja Zdybiowicza); 2) początek inkwizycji z soboty po św. Mateuszu 1735 r. na instancję Eliasza Herszkowicza i jego żony Chai Jaśkownej — zeznanie Balcerowej Raczmirki w sprawie sprzedaży pustego placu.",
        "kwoty_i_podatki": "10 zł (dekret) / 20 zł (ugoda na św. Franciszka)",
        "transkrypcja": (
            "29v\n"
            "[...] tego długu regni powiadając żem nic nie winien. Co pozwani przypozywali Aktora do Sądu Janowskiego w Janowie o ktory dług stał się przy Magistracie Janowskim sprawa z relacyi stron obydwoch jako y Skrypt świadczący od Magistratu Janowskiego do Nas pisany jako nie uważał Koszykowicz żadnego dekretu jako ze Dworu Janowskiego tak y Sądu Janowskiego bez opowiednie zagrabiwszy Seścia Aktorowego co nie miał żadney pretensyi do Seścia tylko do Aktora. Tudzież [...] zadania Aktorowi wysłuchania z Kraśnika co tego nie było y jest niesłuszne zadanie. Sąd między Stronami kontrowersyi przesłuchawszy y one zważywszy nakazuie naprzód Aktorowi aby złotych 10 pozwanym oddał ponieważ słusznemi dokumentami lubo słowami pokazuie Aktorowi pozwanego Małżonka na jaką potrzebę dała. Ten dekret nie iest dokończony gdyż się strony obiedwie na ustępie zgodziły dobrowolnie.\n"
            "Między temiż wyżey wyrażonemi osobami stała się takowa Ugoda iż pomieniony Andrzej Grzymałowski deklarował oddać złotych dwadzieścia Koszykowiczowi na święto św. Franciszka wyznawcy w Roku Ninieyszym 1735 a żupan aby w sekwestrze leżał u Sławetnego Andrzeja Zdybiowicza Rezydenta na ten czas dotąd według deklaracyi pieniądze oddane nie będą koszta prawne ktore mieli umorzone są.\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi post Festum Sancti Mathaei Apostoli et Evangelistae Proxima 1735 Anno\n"
            "Na Instancyą Starozakonnego Eliasza Herszkowicza y Chai Jaśkowney Małżonków Obywatelów Kraśnickich wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy.\n"
            "Przed tenże Urząd Radziecki przysięgły Kraśnicki personaliter stanąwszy Uczciwa Balcerowa Raczmirka będąc pytana ażeby pod sumieniem zeznała ieżeli pomienionym Małżonkom przedała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "66",
        "pagina": "pag. 30",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Balcerowa Raczmirka; Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); "
            "Mosiek Rubinek (obywatel kraśnicki); Rejza Jakubowiczówna (żona Mośka Rubinka); "
            "Leybuś Zymbłowicz [Leybus Zymbłowicz] (zięć Mośka Rubinka)"
        ),
        "kategoria": "Inkwizycja / Zapis długu (podpisy hebrajskie)",
        "opis_sprawy": "Dwa wpisy z jesieni 1735 r.: 1) dokończenie zeznania Balcerowej Raczmirki (nie zamierzała sprzedawać placu po pogorzelisku; burmistrze Szymon Marszałek i Andrzej Zdybiowicz wymierzyli 7 łokci placu pod jej budynek); 2) zapis długu z października 1735 r. (przed św. Szymonem i Judą) na 340 zł, zaciągniętego przez Mośka Rubinka i Rejzę Jakubowiczównę u ich zięcia Leybusia Zymbłowicza i zabezpieczonego na ich placu i murowanym sklepie dożywotnio, z podpisami hebrajskimi u dołu.",
        "kwoty_i_podatki": "340 zł (zapis długu zabezpieczony na placu i sklepie)",
        "transkrypcja": (
            "30.\n"
            "[...] swoy plac pusty wedle tychże pomienionych Małżonków leżący na co odpowiedziała żem ani przedawać nie myśliła anim żadnych pieniędzy od nich brała (co prawda że po pogorzelisku mówili mi abym im uprzedała łokci trzy placu swego alem im odpowiedziała że ja się starać jako będę mogła dla Boga doczekać na bez Roku abym się mogła pobudować). Na tychże pomienionych Małżonków Instancyą Kondescendowali dwóch Burmistrzów Sławetny Szymon Marszałek y Andrzej Zdybiowicz którzy wymierzyli nie zabudowanego placu łokci siedm a te łokci siedm należą do tegoż placu na ktorym pobudynek był co iest do Akt Ninieyszych zapisano.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Sanctorum Simonis et Judae Apostolorum 1735 Anno\n"
            "Przed tymże Urzędem Radzieckim przysięgłym Kraśnickim personaliter stanąwszy Niewierny Mosiek Rubinek y Reyza Jakubowiczówna Małżonkowie Obywatele Kraśniccy Żydowi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale jaśnie jawnie y dobrowolnie oboie jednostaynemi słowy zeznali y wyznali iż Oni dług zaciągnęli rożnemi czasy u Niewiernego Leybusia Zymbłowicza zięcia swego Złotych trzysta czterdzieści ktorą summę pomienieni Rubinek y Reyza Małżonkowie zapisują swoim placu na którym się teraz budują y resztę placu do tego budynku należącego oraz y sklepem dolnim murowanym w niżey opisany sposób aby pomieniony Leybuś Zymbłowicz o ten dług wyżey wyrażony nie upominał się za żywota tychże Rubinków Małżonków ale dożywotnie maią mieć wolne posiedzenie y zażywanie tak placu jak y sklepu, a inquantum by zaś ciż Małżonkowie przy niedostatku swym chcieli przedać domostwo z placem tedy wolnieyszym czynią Leybusia Zymbłowicza zięcia swego do kupna lub kiedy by kupić nie chciał aby jemu pomieniona Summa najpierwey oddana była. Na co strony obiedwie rękami własnemi podpisali się Mosiek Rubinek jako przyznał wyżey wyrażoną Summę Leybuś zaś podpisał się jako żadney prepedycyi czynić nie będzie wyżey wyrażonym Małżonkom poko żyć będą ani się upominać będzie o wyżey wyrażoną Summę za żywota ich jednak sobie waruie że broń Boże przypadku na niego aby Summa mogła być jemu najpierwey oddana.\n"
            "[Podpisy hebrajskie]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "67",
        "pagina": "pag. 30v",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Szimel Keplowicz [Szimel Keplowicz] (starozakonny, sprzedawca); "
            "Leybuś Szimelowicz (syn Szimela Keplowicza); "
            "Szapsa Lewkowic; Pinkwas Szmulowicz; "
            "Zindel Zaimwelowicz (nabywca / sprzedawca); "
            "Leja Tobiaszówna (żona Zindela Zaimwelowicza); "
            "Kisiel Lewkowicz; Leybuś Zaimwelowicz (brat Zindela); Chaja Moskowiczówna"
        ),
        "kategoria": "Rezygnacja ławek w bóżnicy i placu (podpisy hebrajskie)",
        "opis_sprawy": "Dwa wpisy z października 1735 r. (z podpisami hebrajskimi): 1) Szimel Keplowicz z synem Leybusiem sprzedają Zindelowi Zaimwelowiczowi i Lei Tobiaszównie dwie ławki w bóżnicy kraśnickiej (jedną w męskiej szkole między ławkami Szapsy Lewkowica i Pinkwasa Szmulowicza, drugą w białogłowskiej przy filarze) wraz z połową winiarni; 2) Zindel Zaimwelowicz i Leja Tobiaszówna sprzedają swój pusty plac (8 × 24 łokci) obok Kisiela Lewkowicza rodzonemu bratu Leybusiowi i jego żonie Chai Moskowiczównie.",
        "kwoty_i_podatki": "za pewną sumę",
        "transkrypcja": (
            "30v\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem R. P. K. personaliter stanąwszy Starozakonny Szimel Keplowicz z synem swym Leybusiem którzy będąc zdrowi na ciele y umyśle nieprzymuszeni ani żadnym błędem uwiedzeni ale jawnie jaśnie y dobrowolnie zeznali y wyraźliwemi słowy wyznali iż Oni swe własne dwie ławki w Męskiey y białogłowskiey Szkole antiquitus do nich należące iedną ławkę leżącą w Męskiey Szkole na południe przy murze wzierż na łokieć jeden między ławkami z iedney strony Szapsy Lewkowica a z drugiey strony Pinkwasza Szmulowicza druga zaś ławka leżąca w Białogłowskiey Szkole na południowey stronie przy samym filarze z temisz ławkami oraz y połowę winiarni która przedtym do nich należała (...) wyżey wyrażoną sprzedali za pewną summę Starozakonnemu Zindlowi Zaimwelowiczowi y Lei Tobiaszównie Małżonkom y ich Sukcessorom czasy wiecznemi nic sobie prawa ani własności do tychże ławek y połowy winiarni nie zostawując ani innym Sukcessorom ale na pomienionych kupców swych y Sukcessorow wlewają którym przedali dali darowali y wiecznemi czasy rezygnowali kwitując ich y wolnemi czynią dać przedać darować y na swój jaki będą rozumieli pożytek naylepszy obrócić na co dla lepszej wagi y wiary dania rękami swemi podpisali się.\n"
            "[Podpis hebrajski]\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Radzieckim y Aktami Ninieyszemi przysięgłemi Kraśnickiemi personaliter stanąwszy Starozakonny Zindel Zaimwelowicz y Leja Tobiaszówna Małżonkowie zdrowi będąc na ciele y umyśle nieprzymuszeni ani żadnym błędem uwiedzeni ale jaśnie jawnie y dobrowolnie zeznali y wyraźliwemi słowy wyznali iż Oni swego własnego placu nikomu nie zawiedzionego ani żadnym długiem onerowanego szerz łokci ośm a wzdłuż łokci dwadzieścia y cztery okrom podsienia leżącego wedle miedze Starozakonnego Kissiela Lewkowicza przedali dali darowali y wiecznemi czasy rezygnowali Niewiernemu Leybusiowi Zaimwelowiczowi bratu swemu rodzonemu y Chai Moskowiczównie Małżonkom y ich Sukcessorom za Summę pewną którą odebrania kwitują y wolnemi czynią dać przedać darować y na swój pożytek jaki będą rozumieli jako naylepiej obrócić nic sobie prawa ani własności nie zostawują ani swym Sukcessorom ale na pomienionych kupców swoich y ich Sukcessorow wlewają na co dla lepszej wagi y wiary dania pomieniony przedawca swą ręką własną podpisał się.\n"
            "[Podpis hebrajski]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "68",
        "pagina": "pag. 31",
        "data_rok": "1735",
        "osoby_i_podmioty": (
            "Maier Moskowicz (syndyk synagogi kraśnickiej, manifestant); "
            "Chaja Pinkwasówna (pozwana); "
            "Maryanna Boruchowa (wdowa, sprzedawczyni); Dawid Boruchowicz; Zuzanna; Panna; "
            "Lewek Eliaszowicz (nabywca); Maier Eliaszowicz (nabywca); "
            "Szymon Frankiewicz (burmistrz); Andrzej Zdybiowicz (burmistrz); "
            "Mikołaj Okun (ławnik); Józef Łaszkowicz (ławnik); Franciszek Kosidło (ławnik); "
            "Andrzej Sadowski (pisarz); Sługa Mały (woźny)"
        ),
        "kategoria": "Manifest / Intromisja placu",
        "opis_sprawy": "Dwa wpisy z grudnia 1735 r. (ok. św. Łucji): 1) manifestacja Maiera Moskowicza syndyka synagogi przeciw Chai Pinkwasównie o zerwanie kontraktu sprzedaży placu w szkole i niedopuszczenie do budowy (sztraf 100 zł); 2) intromisja pustego placu przy Bramie Lubelskiej i drodze zatylnej, sprzedanego przez Maryannę Boruchową wdowę (za zezwoleniem Dawida Boruchowicza, dwóch córek Zuzanny i Panny oraz syna) braciom Lewkowi i Maierowi Eliaszowiczom za 800 zł.",
        "kwoty_i_podatki": "100 zł (sztraf w kontrakcie); 800 zł (cena placu przy Bramie Lubelskiej)",
        "transkrypcja": (
            "31.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Ipso Festo Sanctae Luciae Virginis et Martiris Proxima 1735 Anno\n"
            "Przed tymże Urzędem Oboynym Przysięgłym Kraśnickim personaliter stanąwszy Starozakonny Maier Moskowicz Syndyk Synagogi Kraśnickiey solennie się manifestował przeciwko Chai Pinkwasównie iż Ona uczyniwszy kontrakt na plac swój własny z Manifestantem przy ludziach na który plac według ugody odebrała zapłatę co pomieniony Manifestant kazał obwołać w Szkole przy zezwolonym na toż obwołaniu y danym słowie aby się kto inny z dalekich miał odzywać do kupna tegoż placu na takowe słownie założyli między sobą złotych sto sztrafu po małym czasie pomieniona Chaja Pinkwasówna swóy kontrakt złamawszy y zapisy żydowskie nie dopuszcza pomienionego Manifestanta do budowania tym czasem na prętce skromoncy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Luciae Virginis et Martiris Proxima 1735 Anno\n"
            "Intromissio Placu Pustego Wedle Bramy Lubelskiey leżącego wedle tego placu droga idzie zatylna jako antiquitus bywała który to plac przedała Starozakonna Maryanna Boruchowa Wdowa oraz na to przedanie zezwalającemi Dawidem Boruchowiczem y dwiema córkami iedną Zuzanną drugą Panną oraz y za synem piszącemi y obligującemi którego przy tym przedaniu obecnym nie było jak powinni będą ciż przedawcy od wszelkiego Prawa y Impedycyi bronić y zastępować rożnych Osob tak pobliskich jako y odległych a osobliwie od Judy Boruchowica gdyby się miał o część swoią upominać. Za który to plac odebrała już należytą zapłatę według umowy od Starozakonnych Lewka y Maiera Eliaszowiczów braci rodzonych złotych Ośmset z kosztami rożnemi do tey Intromissyi przypisanych na której Intromissyi byli Sławetni Mężowie Szymon Frankiewicz Andrzej Zdybiowicz B. K. Mikołay Okun Jozef Łaszkowicz Franciszek Kosidło Ławnicy Andrzej Sadowski P. K. którzy według Prawa Magdeburskiego po trzy kroć obwoławszy przez sługę Małego pod zieloną ruzgą oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "69",
        "pagina": "pag. 31v",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Samuel Wierzbowski (miecznik żytomierski, ekonom generalny Ordynacji Zamoyskiej); "
            "Maryanka Szymonowa (wdowa); "
            "Szymon Frankiewicz (burmistrz); Adam Wilczyński (burmistrz); "
            "Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); "
            "Andrzej Sadowski (pisarz)"
        ),
        "kategoria": "Pomiar gruntu",
        "opis_sprawy": "Urzędowy pomiar pustego placu Czopkowskiego przy ulicy Lubelskiej (między drogą pospolitą w zatyłki a placem wdowy Maryanki Szymonowej) z polecenia i w obecności Wielmożnego Samuela Wierzbowskiego, miecznika żytomierskiego i ekonoma generalnego Ordynacji Zamoyskiej, w czwartek po św. Annie 1736 r. (16 łokci z przodu, 42 łokcie wzdłuż, 11 łokci z tyłu; zakaz zacieśniania drogi dla zajazdu).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "31v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta post Festum Sanctae Annae Proxima Anno Domini Millesimo Septingentesimo Trigesimo Sexto\n"
            "Zjechawszy do Kraśnika Wielmożny Jmć Pan Samuel Wierzbowski Miecznik Żytomierski Ekonom Generalny Ordynacyi Zamoyskiey y rozkazał nam Urzędnikom abyśmy wymierzyli plac pusty nazwany Czopkowski tu w Kraśniku w Ulicy Lubelskiey między miedzami z iedney drogi pospolitey w zatyłki idącey z drugiey strony Niewierney Maryanki Szymonowey Wdowy leżący przy którym wymierzaniu był praesens y sam Wielmożny Jmć Pan Ekonom. Którego placu wymierzyliśmy z przodu w poprzek placu łokci szesnaście a wzdłuż łokci czterdzieści dwa y z podsieniem, na tyle placu łokci jedenaście. Na tym wymierzaniu byli Sławetni Mężowie Szymon Frankiewicz Adam Wilczyński Szymon Marszałek Andrzej Zdybiowicz Burmistrze Kraśniccy Andrzej Sadowski Pisarz których to Mężow surowo napominał aby na potym y iednego łokcia nie przypuszczali dla zacieśnienia drogi y dla zajazdu."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "70",
        "pagina": "pag. 32",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Balcer Kazimierski; Łukasz Wieczorek; Adamowa Potokowiczowa; Jan Fiszer Kotlarz; "
            "Franciszek Kowal; Franciszek Wietrzycki; Szymon Dudek; Michał Grymuza; "
            "Stanisław Zdyb; Jan Zdyb; Wojciech Czoskowicz [Wojciech Czostkowicz]; Marcin Kępa; "
            "Wdowa Szymańska; Marcin Koza; Jan Chodejowski; Stanisław Sidacz; "
            "Stanisław Jayczyk; Szymon Synkowicz; Stanisław Młynarz; Matyasz Fruga; "
            "Piotr Potokowicz; Antoni Łaszkowicz; Kazimierzowa Rokicka; Jan Morel; "
            "Matyasz Łaszkowicz; Andrzej Zdybiowicz (burmistrz)"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Miasto)",
        "opis_sprawy": "Pierwsza karta rejestru składki uchwalonej na symplę w mieście Kraśniku (jedna sympla 76 zł 27 gr, pobór po elekcji z 1733 r. po 10 dnia... przez Grymka i Pilaszkiewicza): wykaz 26 podatników z Miasta i Podwala (m.in. Balcer Kazimierski, Jan Fiszer Kotlarz, Michał Grymuza, Stanisław Zdyb, Wojciech Czostkowicz, Jan Chodejowski, Matyasz Fruga, Jan Morel, Andrzej Zdybiowicz).",
        "kwoty_i_podatki": "sympla miejska 76 zł 27 gr; wykaz indywidualny od 18 gr do 3 zł (razem na tej stronie 37 zł 24 gr)",
        "transkrypcja": (
            "32.\n"
            "Regestr Składki Uchwaloney na Sympel Gdzie Sympla jedna wynosi złotych siedmdziesiąt y sześć groszy dwadzieścia y siedm po Elekcyi w Roku 1733 d. 10 [...]\n"
            "Miasto | Należące Złote Gro | Odebrane Złote Gro | Późniey Złote Gro | Reszty Złote Gro\n"
            "Balcer Kazimierski: 1 / 18\n"
            "Łukasz Wieczorek: 0 / 18\n"
            "Adamowa Potokowiczowa: 0 / 18\n"
            "Jan Fissier Kotlarz: 0 / 24\n"
            "Franciszek Kowal: 1 / 6\n"
            "Franciszek Wietrzycki: 0 / 24\n"
            "Szymon Dudek: 1 / 6\n"
            "Michał Grymuza z Chałupy y Niwek dwóch: 2 / 12\n"
            "Podwale\n"
            "Stanisław Zdyb z Chałupy y Ogroda: 2 / 0\n"
            "Jan Zdyb: 0 / 24\n"
            "Wojciech Czostkowicz z Chałupy Ogr. y Niwki: 3 / 0\n"
            "Marcin Kępa: 0 / 18\n"
            "Wdowa Szymańska: 0 / 18\n"
            "Marcin Koza z Chałupy: 1 / 6\n"
            "Jan Chodejowski z Chałupy y Ogr.: 1 / 6\n"
            "Stanisław Sidacz z Chałupy y Ogrodka: 1 / 18\n"
            "Stanisław Jayczyk z Chał: y Ogr.: 0 / 24\n"
            "Szymon Synkowicz z Chału: y Ogr. Boran.: 1 / 18\n"
            "Stanisław Młynarz z Chałupy y Ogro: Panikowskiego y z kwatery Skalińskiey: 2 / 12\n"
            "Matyasz Fruga z Ogro: y z ćwierci Gnacin: 2 / 12\n"
            "Piotr Potokowicz z Chałupy y Ogr. Skiej: 2 / 0\n"
            "Antoni Łaszkowicz z Chał. y Ogr.: 2 / 0\n"
            "Kazimierzowa Rokicka: 0 / 24\n"
            "Jan Morel z Chałupy y Ogr.: 0 / 18\n"
            "Matyasz Łaszkowicz z Chał: y Ogr.: 1 / 12\n"
            "Andrzej Zdybiowicz Bur: kon: [brak kwoty]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "71",
        "pagina": "pag. 32v",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Józef Łaszkowicz; Michał Sołoniak; Adam Grymuza; Kazimierzowa Blocka; "
            "Mikołaj Okun (deputat); Matyasz Nagurny; Grzegorz Kępa; Tomasz Kępa; "
            "Antoni Kępa; Jan Kępa; Ciszek [Ciszek?]; Kazimierz Barankowicz; "
            "Jan Barankowicz; Domin; Józef Sadowski; Jakub Węgorek; "
            "Augustyn Zdyb; Benedykt Strzałkowski; Andrzej Boguta (buduje się); "
            "Augustyn Piasecki; Kazimierz Kazimierski; Kazimierz Pilaszkiewicz; "
            "Antoni Szulciński; Wdowa Chmarowiczowa; Michał Kępa; Jan Fijałkowicz; "
            "Kazimierz Tokarczyk; Bartosz Rymarczyk; Jan Jazdyk"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Miasto)",
        "opis_sprawy": "Druga karta rejestru sympli dla Miasta Kraśnika: 29 podatników (m.in. Józef Łaszkowicz, Michał Sołoniak, Adam Grymuza, synowie Kępy — Grzegorz, Tomasz i Antoni, Kazimierz i Jan Barankowiczowie, Benedykt Strzałkowski, Augustyn Piasecki, Antoni Szulciński, Bartosz Rymarczyk, Jan Jazdyk) oraz suma końcowa Należących dla Miasta: 90 zł 18 gr (suma kontrolna pozycji z #70 i #71: 89 zł 24 gr).",
        "kwoty_i_podatki": "Suma Należących dla Miasta: 90 zł 18 gr (suma wyliczonych pozycji: 89 zł 24 gr, różnica 24 gr)",
        "transkrypcja": (
            "32v\n"
            "Jozef Łaszkowicz z Chał: y Ogr.: 1 / 6\n"
            "Michał Sołoniak z Chałupy y Ogrodka: 1 / 6\n"
            "Tenże Adam z Niwki Grymuzy z Ogr. Partyczynego: 1 / 18\n"
            "Kazimierzowa Blocka z Chał: y Ogro: 1 / 6\n"
            "Mikołaj Okun Deputat: [brak kwoty]\n"
            "Matyasz Nagurny z Chałupy y Ogro: 1 / 6\n"
            "Jana Kępy synowie Grzegorz z Chału: y Ogr: 1 / 6\n"
            "Tomasz brat Jego z Niwki: 1 / 6\n"
            "Antoni brat Jego z Ogroda y Niwek dwoch: 3 / 18\n"
            "Cisz z trzech ćwier: wedle wygonu: 2 / 0\n"
            "Kazimierz Barankowicz z Chał: y Ogr. trzech: 2 / 0\n"
            "Jan Barankowicz z Chału: Ogrod: y Niwki: 3 / 6\n"
            "Domin z Chałupki: 0 / 18\n"
            "Jozef Sadowski z Chałupy y Niwek dwóch Gd. pusto: 6 / 0\n"
            "Jakub Węgorek z Chałupy y Niwki leży: 2 / 12\n"
            "Augustyn Zdyb: 1 / 6\n"
            "Benedykt Strzałkowski z Chał: Niwek y Ogro: 6 / 0\n"
            "Andrzej Boguta buduje się: [brak kwoty]\n"
            "Augustyn Piasecki z Ogro: 0 / 24\n"
            "Kazimierz Kazimierski: 1 / 6\n"
            "Kazimierz Pilaszkiewicz: 1 / 6\n"
            "Antoni Szuleciński ze dwoch Chał: Ogrodow y Niwki: 3 / 0\n"
            "Wdowa Chmarowiczowa: 0 / 12\n"
            "Michał Kępa: 2 / 0\n"
            "Jan Fijałkowicz: 2 / 0\n"
            "Kazimierz Tokarczyk z półtoru Ogrod: 1 / 6\n"
            "Bartosz Rymarczyk z ćwierci na Piasku: 4 / 0\n"
            "Jan Jazdyk z Chały: z Niwki Siocy y przykupio: 4 / 0\n"
            "Należących Złotych 90 gr 18"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "72",
        "pagina": "pag. 33",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Paweł Skuczyk; Stanisław Wolak; Bartosz Antonik; Kazimierz Stkarczyk; "
            "Wojciech Grząska z Budzynia; Andrzej Ziętak; Adamowa Głowacka; Wdowa Łapina; "
            "Wawrzyniec Jeś; Matyasz Jeś; Wojciech Jasiowicz; Krzych Nowaczek; "
            "Marcin Jasiowicz; Szymon Tokarczyk (buduje się); Matyasz Taraszek; "
            "Stanisław Flisak; Matyaszowa Tokarzowa; Jan Raganka; Matyasz Tkacz; "
            "Sebastian Jawka; Wojciech Czeley; Guiek [Guiek?]; Mikołaj Nowaczek; "
            "Wojciech Tokarz; Bartosz Mendala; Adamowa Tokarczykowa (liber); Jakub Młynarz"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Przedmieście Piasek)",
        "opis_sprawy": "Pierwsza karta rejestru sympli dla Przedmieścia Piasek (28 pozycji, w tym Szymon Tokarczyk budujący się i Adamowa Tokarczykowa zwolniona jako liber). Suma kolumny Należących na pag. 33 wynosi dokładnie 110 zł 12 gr (zgodna co do grosza z przeliczeniem kontrolnym).",
        "kwoty_i_podatki": "Suma pag. 33 (Przedmieście Piasek): 110 zł 12 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "33.\n"
            "Przedmieście Piasek\n"
            "Paweł Skuczyk z kwatery: 1 / 18\n"
            "Stanisław Wolak z półtoru Ćw: 8 / 0\n"
            "Tenże z ćwierci na Zarzeczu: 6 / 0\n"
            "Bartosz Antonik z półtora Ćw: 4 / 0\n"
            "Kazimierz Stkarczyk: 1 / 6\n"
            "Wojciech Grząska z Budzy[nia]: 4 / 0\n"
            "Andrzej Ziętak: 2 / 12\n"
            "Adamowa Głowacka: 6 / 18\n"
            "Wdowa Łapina: 10 / 0\n"
            "Wawrzyniec Jeś: 6 / 0\n"
            "Matyasz Jeś ze dwóch ćwierci: 2 / 12\n"
            "Wojciech Jasiowicz: 1 / 6\n"
            "Krzych Nowaczek: 4 / 0\n"
            "Jasiowicz Marcin z ćwier: [brak kwoty]\n"
            "Szymon Tokarczyk buduje się: [brak kwoty]\n"
            "Matyasz Taraszek z kwate: 1 / 18\n"
            "Stanisław Flisak z kwate: Rybitwo: 1 / 6\n"
            "Matyaszowa Tokarzowa z ćw: siedzi: 4 / 0\n"
            "Jan Raganka z kwatery siedzi: 2 / 12\n"
            "Matyasz Tkacz z ćw: siedzi y z kwat. pustey: 5 / 6\n"
            "Sebestyan Jawka ze trzech ćwier: 7 / 6\n"
            "Wojciech Czeley z półtoru Ćw: 6 / 0\n"
            "Tamże Guiek z ćwier: 2 / 12\n"
            "Mikołay Nowaczek z ćwier sied: 6 / 6\n"
            "Tenże z kwatery: [brak kwoty]\n"
            "Wojciech Tokarz z półtoru Ćwier: y z Niwki: 7 / 6\n"
            "Bartosz Mendala: 7 / 6\n"
            "Adamowa Tokarczykowa liber: [brak kwoty]\n"
            "Jakub Młynarz z ćwier: 2 / 12\n"
            "[Suma:] 110 / 12"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "73",
        "pagina": "pag. 33v",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Kazimierz Tokarczyk; Paweł Tokarczyk; Jan Kępka; "
            "Pawłowa Rymarzowa; Antoni Jayczyk; Sebastian Bartoszek (wójt); "
            "Kazimierz Bartoszek; Jakub Zysko; Jan Czeley"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Przedmieście Piasek)",
        "opis_sprawy": "Zakończenie rejestru sympli dla Przedmieścia Piasek (9 pozycji, m.in. bracia Tokarczykowie, Jan Kępka, Pawłowa Rymarzowa, Antoni Jayczyk, wójt Sebastian Bartoszek, Jakub Zysko, Jan Czeley) oraz łączna Summa Należących dla Przedmieścia Piasek: 149 zł 12 gr (zgodna co do grosza z przeliczeniem kontrolnym pozycji z pag. 33 i 33v).",
        "kwoty_i_podatki": "Summa Należących (Przedmieście Piasek): 149 zł 12 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "33v\n"
            "Kazimierz y Paweł Tokarczykowie z ćwier: 2 / 12\n"
            "Kazimierz Tokarczyk: 4 / 24\n"
            "Jan Kępka: 4 / 24\n"
            "Pawłowa Rymarzowa: 4 / 24\n"
            "Antoni Jayczyk z półtanka: 7 / 6\n"
            "Sebestyan Bartoszek Wuyt: [brak kwoty]\n"
            "Kazimierz Bartoszek: 3 / 0\n"
            "Jakub Zysko: 4 / 24\n"
            "Jan Czeley z ćwier: y Niwki: 7 / 6\n"
            "Summa\n"
            "Należących ... Zło 149 gr 12"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "74",
        "pagina": "pag. 34",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Stanisław Decyk; Paweł Wiatrek (wójt); Sebastian Madejczyk; Szymon Madejczyk; "
            "Wdowa Wardężyna; Wojciech Wardęga; Wojciech Jazdzyk; Jan Rodzonek; "
            "Stanisław Kilianek; Piotr Rodzonek; Marcin Kępa; Augustyn Piotrowczyk; "
            "Stanisław Pyzik; Wawrzyniec Drąś; Jędrzej Rymarczyk; Wawrzyniec Rymarczyk; "
            "Bartosz Decyk; Szymon Kotronek; Bartosz Rzadkowski; Józef Olechowski (buduje się); "
            "Wojciech Dubaj; Kazimierz Łyssak; Wojciech Grząska; Tomasz Tyrawski; "
            "Grzegorz Rycerz; Mikołaj Biegay; Wojciech Pyzik"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Przedmieście Zarzecze)",
        "opis_sprawy": "Pierwsza karta rejestru sympli dla Przedmieścia Zarzecze (27 podatników, m.in. wójt Paweł Wiatrek, bracia Madejczykowie, Jan i Piotr Rodzonkowie, Augustyn Piotrowczyk, Wawrzyniec Drąś, Józef Olechowski budujący się, Wojciech Dubaj, Mikołaj Biegay). Suma kolumny na pag. 34 zapisana jako 111 zł 24 gr (przy sumowaniu odczytanych pozycji wychodzi 106 zł 24 gr lub 111 zł 24 gr przy lekcjach 9 zł u W. Jazdzyka i 4 zł 6 gr u W. Grząski / 5 zł różnicy).",
        "kwoty_i_podatki": "Suma pag. 34 (Przedmieście Zarzecze): 111 zł 24 gr",
        "transkrypcja": (
            "34.\n"
            "Przedmieście Zarzecze\n"
            "Stanisław Decyk: 3 / 0\n"
            "Paweł Wiatrek Wuyt: 6 / 0\n"
            "Sebestyan Madejczyk: 2 / 12\n"
            "Szymon Madejczyk: 4 / 0\n"
            "Wdowa Wardężyna: 1 / 6\n"
            "Wojciech Wardęga: 4 / 0\n"
            "Wojciech Jazdzyk: 7 [lub 9?] / 0\n"
            "Jan Rodzonek: 4 / 24\n"
            "Stanisław Kilianek: 6 / 0\n"
            "Piotr Rodzonek: 4 / 12\n"
            "Marcin Kępa: 2 / 12\n"
            "Augustyn Piotrowczyk: 7 / 24\n"
            "Stanisław Pyzik: 2 / 12\n"
            "Wawrzyniec Drąś: 6 / 0\n"
            "Jędrzej Rymarczyk: 2 / 12\n"
            "Wawrzyniec Rymarczyk: 2 / 12\n"
            "Bartosz Decyk: 2 / 12\n"
            "Szymon Kotronek: 6 / 0\n"
            "Bartosz Rzadkowski: 6 / 0\n"
            "Jozef Olechowski buduje się: 2 / 12\n"
            "Wojciech Dubaj: 7 / 6\n"
            "Kazimierz Łyssak: 2 / 12\n"
            "Wojciech Grząska: 2 [lub 4?] / 6\n"
            "Tomasz Tyrawski: 1 / 6\n"
            "Grzegorz Rycerz: 2 / 12\n"
            "Mikołay Biegay: 7 / 6\n"
            "Wojciech Pyzik: 1 / 6\n"
            "[Suma:] 111 / 24"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "75",
        "pagina": "pag. 34v",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Tomasz Troyczak; Bartosz Troyczak; Paweł Biegayczyk; Łukasz Wójcik; "
            "Tomasz Czeley; Józef Jazdzyk; Tomasz Kępa (pogorzał); Wojciech Koza; "
            "Walek Zięć Janczorkowey [Walek Janczorkowski]; Paweł Kudrel; "
            "Szymon Młynarczyk; Wojciech Piotrowczyk; Jan Jayczyk"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Przedmieście Zarzecze)",
        "opis_sprawy": "Zakończenie rejestru sympli dla Przedmieścia Zarzecze (13 pozycji, m.in. Tomasz i Bartosz Troyczakowie, Paweł Biegayczyk, Łukasz Wójcik, Tomasz Kępa pogorzały, Walek zięć Janczorkowey, Szymon Młynarczyk, Jan Jayczyk) oraz łączna suma Należących dla Przedmieścia Zarzecze: 163 zł 12 gr.",
        "kwoty_i_podatki": "Należących (Przedmieście Zarzecze): 163 zł 12 gr",
        "transkrypcja": (
            "34v\n"
            "Tomasz Troyczak: 3 / 0\n"
            "Bartosz Troyczak: [brak kwoty]\n"
            "Paweł Biegayczyk: 6 / 0\n"
            "Łukasz Woycik: 8 / 12\n"
            "Tomasz Czeley z Syngow: 4 / 0\n"
            "Jozef Jazdzyk z puttanka: 7 / 6\n"
            "Tomasz Kępa pogorzał: 1 / 6\n"
            "Wojciech Koza: 3 / 18\n"
            "Walek Zięć Janczorkowey: 3 / 18\n"
            "Paweł Kudrel: 4 / 0\n"
            "Szymon Młynarczyk: 4 / 12\n"
            "Wojciech Piotrowczyk: 3 / 18\n"
            "Jan Jayczyk: 2 / 12\n"
            "Należących Zło: 163 gr 12"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part2 + records_part3
with open("/home/ubuntu/workspace/Gen/main_data_j30_part3.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#75) do main_data_j30_part3.json")
