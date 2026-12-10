#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 9 Jednostki 31 (skany 201-225 z 497, pag. 98v-110v, lata 1741-1742).
Łączy rekordy Partii 1-8 (#1-#200) z nowymi rekordami (#201-#225) do main_data_j31_part9.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part8.json", "r", encoding="utf-8") as f:
    part8 = json.load(f)

records_part9 = [
    {
        "nr_skanu": "201",
        "pagina": "pag. 98v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Jakub Duliński (Uczciwy, mieszczanin zaklikowski, protestant); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany); "
            "Franciszek Potokowicz (Sławetny, odbiorca skryptu); Jadwiga Potokowiczowa (małżonka Franciszka); "
            "Kochowski (Wielmożny JMć Pan, komisarz); Szymon Szankiewicz (Sławetny, wójt kraśnicki); "
            "Jan Chrzanowski (niegdy zmarły); Regina Sołecka [Regina Chrzanowska?] (niegdy zmarła, małżonka Jana); "
            "Wojciech Chrzanowski (syn zmarłych, wyjechał z żołnierzami); Antoni Potokowicz (syn Franciszka); Łukasz Potokowicz (syn Franciszka)"
        ),
        "kategoria": "Protestacja o pobicie / Nadanie chałupy skryptem",
        "opis_sprawy": (
            "Dwa wpisy z maja 1741 r.: 1) protestacja z wtorku przed Zielonymi Świątkami 1741 r. Uczciwego Jakuba Dulińskiego mieszczanina zaklikowskiego przeciw Sławetnemu Adamowi Pefsoniakowi [Pepsoniakowi?] o spoliczkowanie syna protestanta, zamierzanie się na niego, wyzwanie i wypchnięcie z domu; "
            "2) wpis z środy po Zielonych Świątkach 1741 r. skryptu Wielmożnego JMci Pana Kochowskiego komisarza do wójta Szymona Szankiewicza, na mocy którego Sławetni Franciszek i Jadwiga Potokowiczowie z synami Antonim i Łukaszem otrzymują na mieszkanie chałupę z ogrodem po zmarłych Janie Chrzanowskim i Reginie Sołeckiej (których jedyny syn Wojciech pojechał z żołnierzami) — dokończenie na pag. 99."
        ),
        "kwoty_i_podatki": "Brak (zapis kwoty 45 zł w dokończeniu na pag. 99)",
        "transkrypcja": (
            "98v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Pentecostes proxima Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jakub Duliński Mieszczanin Miasta Zaklikowa solennie się z Wielkim Żalem protestował przeciw Sławetnemu Adamowi Pefsoniakowi [Pepsoniakowi?] który zapomniawszy bojaźni Bożey y miłości bliźniego protestanta zamiast sprawiedliwości albo dobrego rozsądku sam z siebie w sprawie z synem protestanta y między niemi samymi o zagrabienie kontusza uczynienia, tenże Adam Pefsoniak publice lubo w Domu swoim ale przy braci wszystkich dał policzek synowi protestantowemu y na samego protestanta zamierzał się y kpat [kpa?] nazwał y potym wypchnął z Izby o co iterum atque iterum protestant protestuje się że nie tylko do kosztow większych tego przyprowadza ale y sławę odbiera czego powiada w życiu moim nie słyszałem od nikogo tego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Pentecostes pxa Anno Dni 1741\n"
            "Do tegoż Urzędu Wójtowskiego przysięgłego krasnickiego przyszedłszy Sławetny Franciszek Potokowicz y Jadwiga Małżonka iego przynieśli Skrypt Wielmożnego JMci Pana Kochowskiego na ten czas kommisarzem będącego do Sławetnego Pana Szymona Szankiewicza Wójta Krasnickiego, którym to pomienionym Małżonkom Potokowiczom na mieszkanie swego własnego, którym Małżonkom Potokowiczom Wielmożny JMć Pan Kochowski puszcza żadnym Skryptem Chałupę po niegdy zmarłych Janie Chrzanowskim y Reginie do genio [z d.?] Sołeckiey Małżonkach, po których zmarłych Chrzanowskich został się syn ieden Wojciech który z żołnierzami poiechał. Więc my Urząd stosując się do konsensu JW JMci Pana Kochowskiego puszczamy na mieszkanie tę chałupę y z Ogrodkiem takowym sposobem pomienionym Małżonkom Potokowiczom y ich synom Antoniemu y Łukaszowi którą Chałupę ciż pomienieni Małżonkowie Potokowicowie mają trzymać iako swoią własną y onę oprawiać aby nie pustoszała do przyiazdu suk-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "202",
        "pagina": "pag. 99",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny); Jadwiga Potokowiczowa; Antoni Potokowicz; Łukasz Potokowicz; "
            "Wojciech Chrzanowski (sukcesor); Piotr Koruch (Sławetny, burmistrz miasta Urzędowa / rajca, opiekun); "
            "Ewa Koruchowa z d. Dymowiczówna [Ewa de gente Dymowiczowna] (małżonka Piotra, opiekunka); "
            "W. Woinowski [Woynowski?] (kwitujący); Jakub Bielicki (Uczciwy); Łucja Bielicka [Lucyja] (małżonka Jakuba); "
            "Wojciech Żakowski (Uczciwy, protestant); Jan Jazdzyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Nadanie chałupy / Kwitacja / Protestacja o pobicie",
        "opis_sprawy": (
            "Trzy wpisy z maja/czerwca 1741 r.: 1) dokończenie nadania chałupy po Chrzanowskich dla Franciszka i Jadwigi Potokowiczów (taksa 45 zł, w razie braku powrotu sukcesora przekazanie 45 zł do Bractwa Różańca Św. za dusze rodziców; w obecności opiekunów sukcesora Piotra Korucha burmistrza urzędowskiego i jego żony Ewy z d. Dymowiczówny); "
            "2) kwitacja z piątku po Zielonych Świątkach 1741 r. podpisana przez W. Woinowskiego dla Jakuba i Łucji Bielickich za donację z wsi Borowia [lub Borszniowskiej?] na Piasku leżącej; "
            "3) początek protestacji z poniedziałku po Trójcy Św. 1741 r. Wojciecha Żakowskiego przeciw Janowi Jazdzykowi o wyzwiska i pobicie (dokończenie na pag. 99v)."
        ),
        "kwoty_i_podatki": "45 zł (taksa chałupy i ogrodu po Chrzanowskich)",
        "transkrypcja": (
            "99.\n"
            "...cessora na którego woli będzie czy Chałupę odebrać z Ogrodkem iako swoią własną lub według taksy urzędney złotych czterdzieści pięć, które powinni będą pomienieni Potokowicowie Małżonkowie oddać urzędownie bez żadney kłotni y odwłoki tylko broń Boże ognia przypadkowego albo pioronowego byle bez ich okazyi lub kogo z domowych ta Chałupa nie spaliła się, także broń Boże śmierci na pomienionych Potokowiczów Małżonków to pomienieni synowie Antoni y Łukasz żądni powinni te złotych czterdzieści pięć oddać sukcesorowi pomienionemu, a inquantum by zaś sukcesor nie powrócił się albo żeby był pewny dokument że nie żyie to tę sumę wyżey wyrażoną mają dać do Bractwa Różańca Świętego Krasnickiego za duszę Rodzicow swoich przy którym zdawaniu tey Chałupy y Ogrodka był praesens Facimo Sławetny Piotr Koruch Burmistrz Miasta Urzędowa y Ewa de gente Dymowiczowna Małżonka iego Opiekunowie pomienionego sukcesora.\n"
            "Na co się obiedwie strony podpisały swemi rękami którzy zaś pisać nie umieją znaki Krzyża śgo swego położyli:\n"
            "Piotr Koruch Rayca [podpis] Przytem będący [podpis]\n"
            "Franciszek Potokowicz +\n"
            "Jadwiga Potokowiczowa +\n"
            "Antoni Potokowicz +\n"
            "Łukasz Potokowicz +\n"
            "Datt: Feria 6ta post Pentecostes Anno Dni 1741\n"
            "Niżey na podpisie wyrażony zeznaię tym Skryptem moim że mi się stało zadosyć za Donacyą od Uczciwych Jakuba Bielickiego y Lucyj Małżonki iego z Wsi Borowia [Borszniowskiey?] na Piasku leżący na co się podpisuię: W. Woinowski [Woynowski?].\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sanctissimae Trinitatis pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Woyciech Żakowski solennie się z wielkim żalem protestował przeciw Uczciwemu Janowi Jazdzykowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego protestanta słowy nieuczciwemi besztął 'iy psie wyprawiłeś do Kazimierza o chlebie ościstym' co tego było besztania po kilka razy a za każdym razem przybiegłszy policzek dał y za ucho [włosy?] pięścią uderzył na co protestant ma świadectwo iako niewinnie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "203",
        "pagina": "pag. 99v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (Uczciwy, protestant / aktor); Jan Jazdzyk (Uczciwy, pozwany); Mikołaj Grzymek (Sławetny); "
            "Kazimierz Rachoń (Uczciwy, aktor); Piotr Rodzenek (Uczciwy, pozwany); "
            "Jakub Latoszowicz (Uczciwy, aktor); Latoszowicz (Uczciwy, syn zmarłego Latoszowicza, pozwany); "
            "Syn Jakuba Latoszowicza (do Ordyi poszedł)"
        ),
        "kategoria": "Protestacja / Dekret o dług i intromisję / Dylacje",
        "opis_sprawy": (
            "Cztery wpisy z maja/czerwca 1741 r.: 1) dokończenie protestacji Wojciecha Żakowskiego przeciw Janowi Jazdzykowi i Mikołajowi Grzymkowi (który wołał 'ty haydamaku', a żona protestanta go obroniła); "
            "2) dekret z środy przed Bożym Ciałem 1741 r. w sprawie Kazimierza Rachonia przeciw Piotrowi Rodzenkowi o 25 zł na intromisję na zastęp i murek (sąd nakazuje pozwanemu oddać 8 zł co instanti, albo 50 zł przy zwłoce); "
            "3) dylacja w sprawie Wojciecha Żakowskiego przeciw Janowi Jazdzykowi o pobicie i szkalowanie; "
            "4) dylacja w sprawie Jakuba Latoszowicza przeciw zmarłego Latoszowicza [brak imienia] o jęczmień wyniesiony przez syna aktora, który poszedł do Ordyi."
        ),
        "kwoty_i_podatki": "25 zł (intromisja), 8 zł (zasądzone dla Rachonia), 50 zł (rygor)",
        "transkrypcja": (
            "99v\n"
            "...był szkalowany y bity bez dania żadney okazyi do którego bicia wmięszał się Sławetny Mikołaj Grzymek który na protestanta wołał 'ty haydamaku' y gdyby żony nie było protestantowey która prosiła y mitygowała to by był zbity y stłuczony.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Corporis Christi pxa Anno Dni 1741\n"
            "W sprawie y Akcyi między Uczciwym Kazimierzem Rachoniem Aktorem a Pozwanym Uczciwym Piotrem Rodzenkiem ato ratione złotych dwudziestu i gr 25 które Aktor wydał na Intromisyą na zastęp y murek do których kosztow strony Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby Aktorowi oddał co instanti złotych ośm, Aktor zaś ma skasować na złotych czterech [25] przy innych z tey racyi że według ugody nie oddał zaraz złotych pięćdziesiąt pozwanemu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Żakowskim Aktorem a Pozwanym Uczciwym Janem Jazdzykiem ato ratione pobicia Aktora y szkalowania iego w tey sprawie daie się dylacya do Piątku blisko przyszłego aby obiedwie strony świadectwo stawiły y powinni pod terminami aby bez pozwu pod temi terminami stawać.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Latoszowiczem Aktorem a Pozwanym Uczciwym mar. [zmarłego] Latoszowicza ato ratione jęczmienia który wyniósł syn Aktora do pozwanego o czym dowiedziawszy się Aktor, syn iego z tey Okazyi poszedł y do tych czas wywiedzieć się o nim nie może. Więc w tey sprawie daie Sąd dylacyą do przyprowadzenia syna Aktorowego ażeby wypowiedział siłę y iak wiele razy zanosił jęczmienia y iakiego a inquantum by zaś Aktor syna nie wynalazł to ma świadków stawić iako tak wiele razy y siłę mogło być co wyniósł y za przysłuszeniem po pozwanego lub za pozwem powinien będzie sprawę ponieść, Sąd nie naznacza terminu gdyż nie wie Sąd czy w krótkim czasie wynaydzie Aktor syna albo nie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "204",
        "pagina": "pag. 100",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Paweł Nosek [Paweł Nosko] (Sławetny, ławnik miasta Modliborzyc, zeznający); Michał Pefsoniak [Pepsoniak?]; "
            "Maciej Bryczek [Maciej Bryczków] (mieszczanin); Bryczkowa (żona Macieja); "
            "Maciej Pilachowicz (Sławetny, ławnik? zeznający); "
            "Tomasz Szymański (Uczciwy, młynarz podmiejski, protestant); "
            "Marcinowa Ćwiekowa (Uczciwa, pozwana); Abca Arendarz (Starozakonny); "
            "Maciej Latoszowicz (Uczciwy, świadek); Jakub Bielecki (Uczciwy, młynarz grzebienny, protestant)"
        ),
        "kategoria": "Zeznanie ławnika modliborskiego / Protestacje młynarzy",
        "opis_sprawy": (
            "Cztery wpisy z czerwca 1741 r.: 1) zeznanie z piątku po Bożym Ciele 1741 r. Sławetnego Pawła Noska ławnika miasta Modliborzyc (potwierdzone przez Macieja Pilachowicza) w sprawie pomówień wobec Pefsoniaków i słów Bryczkowej ('że i z Żydami nieczystym człekiem rozmawia'); "
            "2) protestacja z wtorku w św. Antoniego 1741 r. Tomasza Szymańskiego młynarza podmiejskiego przeciw Marcinowej Ćwiekowej o pomówienie w domu Starozakonnego Abci Arendarza o kradzież pszenicy z fasy; "
            "3) protestacja Jakuba Bieleckiego młynarza grzebiennego przeciw tejże Marcinowej Ćwiekowej o podobne pomówienie (świadek w obu: Maciej Latoszowicz); "
            "4) nagłówek sesji z środy po św. Antonim 1741 r."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "100.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Corporis Christi pxa 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Paweł Nosek Ławnik Miasta Modliborzyc sub conscientia iako Jurata Osoba zeznał że ia idąc z kolegami swemi do Urzędowa na Jarmark maiąc dobrą konfidencyą do Pefsoniakow a osobliwie do Michała y tam wyszedł do swoich kolegów y do Macieia Bryczkow że ia tu nikogo nie znam okrom Pefsoniakow którym podcałowałem że są poczciwi ludzie gdyż iak prędko mnie obaczą to mnie ugaszczą nieustąpią, na które słowa Bryczkowa rzekła że 'y z Żydami nieczystym człekiem rozmawia', ale nie mówiła Bryczkowa nic więcey ani nikomu niepoczciwości nie zadawała ani tey Męża.\n"
            "Toż samo słowa zeznał Sławetny Maciey Pilachowicz co y Paweł Nosek.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ipso Festo Sancti Antonij pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Tomasz Szymański Młynarz Podmieyski solennie się z Wielkim Żalem protestował przeciw Uczciwey Marcinowey Ćwiekowey iż ona zadała protestantowi zadała w Domu Starozakonnego Abci Arendarza że pytlowałam we młynie a tyś rzekomo szpałem [szpatam?] a tyś otworzywszy fasę żytnią [pszeniczną] y brałeś z niey pszenicę z wymiarką na co świadectwo ma Uczciwego Macieia Latoszowicza.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Jakub Bielecki Młynarz Grzebienny solennie się z Wielkim Żalem protestował przeciw wyżey pomienioney Marcinowey Ćwiekowey iż ona zadała protestantowi żeś brał wymiar z fasy com widziała na swe oczy na ten czas mielący we młynie na co tegoż samego ma za świadka Uczciwego Macieia Latoszowicza.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Sancti Antonij pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "205",
        "pagina": "pag. 100v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Abca Arendarz (Starozakonny, kraśnicki, instygator); Marcinowa Ćwiekowa (Uczciwa, zeznająca w inkwizycji); "
            "Młynarz Grzebienny [Jakub Bielecki]; Młynarka Grzebienna; "
            "Wojciech Żakowski (Uczciwy, protestant); Jan Jazdzyk (Uczciwy, pozwany); Bartosz Rzadkowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Inkwizycja w sprawie młyńskiej / Protestacja o pobicie",
        "opis_sprawy": (
            "Dwa wpisy z czerwca 1741 r.: 1) inkwizycja na instancję Starozakonnego Abci Arendarza kraśnickiego: Uczciwa Marcinowa Ćwiekowa zeznaje szczegółowo, jak podczas nocnego mielenia po Wielkiej Nocy we Młynie Grzebiennym widziała młynarza otwierającego kłódkę przy fasie wymiarowej arendarskiej i zabierającego pszenicę ćwiercią i miarką, a także opisuje najście podpitej młynarki; "
            "2) protestacja z poniedziałku przed św. Janem Chrzcicielem 1741 r. Wojciecha Żakowskiego przeciw Janowi Jazdzykowi i Bartoszowi Rzadkowskiemu o wybicie w policzek, podbicie lewego oka, przewrócenie na ziemię i skopanie ('ty psie na co ty szwagra mego bijesz')."
        ),
        "kwoty_i_podatki": "Ćwierć i półćwierci pszenicy (wymiar młyński)",
        "transkrypcja": (
            "100v\n"
            "Na Instancyą Starozakonnego Abci Arendarza Krasnickiego Wysłuchana iest Inkwizycya którey Inkwizycyey iest tenor takowy:\n"
            "Uczciwa Marcinowa Ćwiekowa zeznała żem ia mełła po Wielkiey Nocy we Młynie Grzebiennym mieląc w nocy położyłam się alem nie spała, po tym przyszedł Młynarz rozumieiąc że ia śpię, wziął ćwierć y miarkę y poszedł do Fasy Arendarskiey wymiarowey y odemknął kłótkę y nabrał miarkę z fasy we ćwierć pszenice, wziąwszy tę pszenicę z ćwiercią poszedł do swey własney fasy y wysypał z ćwierci w swą fasę którey było półćwierci. Potym nie masz temu czterech niedziel także mełłam we młynie y Młynarka przyszła podpiła z Chałupy do młyna poczęła się żalić przede mną że dobrze u mnie mąż nie zabił y miernikowi dziękowała dziękuie coś mnie obronił synku śpiy teraz a ia będę pilnować miarek, potym Miernik usnął a ludzie kawałki mełli a ona miarki odbierała od tych ludzi co po odbierawszy przed południem z mełła tych miarek z półćwierci na mąkę y zaniosła do chałupy tylko we dwoch miarkach zostawiła po trosze wymiaru y powiedziała miernikowi że tyle masz wymiaru co ludzie mełli przez noc. Na te słowa zeznanie wyżey wyrażone pomieniona Marcinowa Ćwiekowa powiedziała że gdy tego będzie potrzeba gotowa będę Juramentem poprawić y tych się słów nie zaprę.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Joannis Baptistae pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Woyciech Żakowski solennie się z wielkim żalem protestował przeciw Uczciwym Janowi Jazdzykowi y Bartoszowi Rzadkowskiemu iż oni zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi dał Jazdzyk kłykciem w brodę potym w policzek wyciał oko lewe podbił y na ziemię wywróciwszy obadwa na ziemi bili y nogami kopali mówiąc 'ty psie na co ty szwagra mego bijesz' na co protestant ma świadectwo.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "206",
        "pagina": "pag. 101",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (Uczciwy, instygator / aktor); Szymon Łebek [Szymon Łębek?] (Uczciwy ze wsi Stróży, świadek); "
            "Jan Jazdzyk (Uczciwy, pozwany); Bartłomiej Rzadkowski [Bartosz Rzadkowski] (Uczciwy, pozwany); "
            "Maciej Laskowicz (Uczciwy, manifestant); Sebastian Stachowicz (Uczciwy, kupnik Bractwa Różańca Św., pozwany)"
        ),
        "kategoria": "Inkwizycja / Dekret o pobicie / Manifestacja",
        "opis_sprawy": (
            "Trzy wpisy z czerwca/lipca 1741 r.: 1) inkwizycja na instancję Wojciecha Żakowskiego: 1. świadek Szymon Łebek ze wsi Stróży zeznaje, że Jan Jazdzyk pił gorzałkę do Żakowskiego sześć razy, a gdy ten nie chciał odebrać szklanki, Jazdzyk z Rzadkowskim wybili go, za czuprynę wywrócili na ziemię, bili pięściami i kopali nogami; "
            "2) dekret z wigilii św. Jana Chrzciciela 1741 r. w sprawie Żakowskiego przeciw Jazdzykowi i Rzadkowskiemu (dylacja do środy na dalszych świadków); "
            "3) początek manifestacji z poniedziałku przed św. Małgorzatą 1741 r. Macieja Laskowicza przeciw Sebastianowi Stachowiczowi kupnikowi Bractwa Różańca Św. o zadanie złodziejstwa w Turbinie na jarmarku i w domu wójta (dokończenie na pag. 101v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "101.\n"
            "Na Instancyą Uczciwego Woyciecha Żakowskiego wysłuchana iest Inkwizycya którey Inkwizycyey iest tenor takowy:\n"
            "1mus Testis Uczciwy Szymon Łebek [Łębek?] ze wsi Stróży tacto pectore zeznał że Jan Jazdzyk pił gorzałkę do Woyciecha Żakowskiego raz drugi aż do szóstego razu a on nie chciał odebrać od niego szklanki z gorzałką mówiąc 'że byś mnie nie tak poniewierał iako iy przedtym coś mnie zbił' potym przemawiając z sobą Jan Jazdzyk z Rzadkowskim wybili Żakowskiemu a Żakowski załował mu na zad, potym obadwa skoczyli y obadwa za czuprynę pochwyciwszy na ziemię wywrócili y na ziemi bili pięściami y nogami kopali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta in Vigilia Sancti Joannis Baptistae pxa Anno Dni 1741\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Żakowskim Aktorem a Pozwanemi Uczciwemi Janem Jazdzykiem y Bartłomiejem Rzadkowskim ato ratione pobicia Aktora po chawaryi na Gospodzie na pierwsze pobicie dawno była dylacya aby świadectwo stawił Aktor o swe pobicie a świadectwa nie stawił. Na powtórne pobicie lubo Aktor ma świadectwo y iusz iest Inkwizycya wysłuchana z Pozwanych zaś strony żadnego świadectwa nie było który się na świadectwo odwołali więc Sąd widząc strony obiedwie zawzięte na siebie że ich nie można sądem zgodzić bez świadków ieżeliby strony Sąd daie dylacyą do środy blisko przyszłey aby się o świadków starali y onych stawili pozwani zaś maią stanąć na termin wyżey wyrażony bez pozwu.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Margarithae Virginis et Martiris pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Laskowicz solennie się manifestował przeciw Uczciwemu Sebastyanowi Stachowiczowi Kupnikowi Bractwa Różańca Świętego który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi zadał złodzieystwo naprzód w Turbinie na Jarmarku mówiąc te słowa 'że to co masz nie iest twoia praca ale wiesz czyią masz' y powtóre też same słowa powtarzał w Domu Sławetnego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "207",
        "pagina": "pag. 101v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Maciej Laskowicz (Uczciwy); Sebastian Stachowicz (Uczciwy); "
            "Wojciechowa Wardężyna [Agnieszka Wardęgowa] (Uczciwa, obdukująca); Wojciech Wardęga (Uczciwy, mąż Agnieszki); "
            "Maciej Wilczyński (Uczciwy, obwiniony o pobicie / wnioskodawca wizji); "
            "Maciej Kidacz (Uczciwy, wizytator); Marcin Ćwieka (Uczciwy, wizytator); Jan Ćwieka (Uczciwy, wizytator); "
            "Bartłomiej Zdyb (Uczciwy, wizytator); Wawrzyniec Jazdzyk (Uczciwy, wizytator); "
            "Skoraicz (nieboszczyk); Jędrzej (nieboszczyk); Andrzej Sadowski (Sławetny, pisarz)"
        ),
        "kategoria": "Manifestacja / Obdukcja pobicia / Wizja na grunt",
        "opis_sprawy": (
            "Cztery wpisy z lipca 1741 r.: 1) dokończenie manifestacji Macieja Laskowicza przeciw Sebastianowi Stachowiczowi (obmawianie w domu wójta przy przybyszach z Urzędowa i Zaklikowa); "
            "2) obdukcja z poniedziałku przed św. Marią Magdaleną 1741 r. Uczciwej Wojciechowey Wardężyney pobitej kijem przez Macieja Wilczyńskiego w jej domu (sińce na rękach, piersi, plecach, stłuczony palec); "
            "3) wizja z czwartku przed św. Marią Magdaleną 1741 r. na grunt Macieja Wilczyńskiego i Wojciecha Wardęgi oraz żony jego Agnieszki (wykonana przez Macieja Kidacza, Marcina Ćwiekę, Jana Ćwiekę, Bartłomieja Zdyba i Wawrzyńca Jazdzyka przy pisarzu Andrzeju Sadowskim) stwierdzająca, że Wilczyński nie wgrodził się w kwaterę ani w gruszkę Wardęgów; "
            "4) nagłówek dekretu z piątku przed św. Marią Magdaleną 1741 r. (dokończenie na pag. 102)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "101v\n"
            "...Pana Wójta przy tak wielu ludzi iak tuteyszych iako y z innych Miast iako to z Urzędowa y z Zaklikowa na co protestant nie niemówił ani się wadził mimo wspomnionym Sebastyanowi Stachowiczowi ale cierpliwie zniósł.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1741\n"
            "Obdukcyia Uczciwey Wojciechowey Wardężyney która takowe pokazała razy na obiedwu rękach siniakow dwa między pięścią y łokciem kijem uderzonych napuchłych y krwią zaszłych, na piersi prawey siniak ieden, na plecach siniakow sześć trzy siniaki na chromą pięść a drugie trzy pomnieysze sine y krwią zaszłe na karku y palec główny u lewey ręki stłuczony któremu pobiciu daie winę Uczciwemu Macieiowi Wilczyńskiemu który obłustraną bił y te razy zadał w Domu iey własnym.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1741\n"
            "Na Instancyą Uczciwego Macieia Wilczyńskiego wychodzili Uczciwi Maciey Kidacz, Marcin Ćwieka, Jan Ćwieka, Bartłomiey Zdyb, Wawrzyniec Jazdzyk na Grunt pomienionego Macieia Wilczyńskiego y Uczciwego Woyciecha Wardęgi y Małżonki iego Agnieszki rzekomo skarżącey że się w iey kwaterę wgrodził pomieniony Wilczyński y w gruszkę się wpiera że w iey gruncie stoi. Ciż pomienieni wyżey według P. Boga prawdy zeznali że się w nic nie wgrodził ani w orat y ta gruszka zeznali że z dawna stała w miedzy tak y teraz stoi y około tey gruszki z oboiey strony przeszli Gospodarze nieboszczykowie Skoraicz y Jędrzej tędy wozem nie przejeżdżali, także go chałupy zeznali Wilczyńskiego że nie podworca nie zaiął gdyż kłopotował, z temiż wyżey wyrażonymi był deputowany Sław: Andrzej Sadowski Pisarz.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "208",
        "pagina": "pag. 102",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Wardęga (Uczciwy, aktor); Wardęgowa [Agnieszka] (aktorka); Maciej Wilczyński (Uczciwy, pozwany); "
            "Jan Czołej (Uczciwy, aktor z małżonką); Pawłowa Rymarzowa (Uczciwa, aktorka); "
            "Antonikowa (Uczciwa, wdowa, pozwana); Grzegorz Wójcik [Grzegorz Woycik] (nieboszczyk)"
        ),
        "kategoria": "Dekret o pobicie / Dekret o miedzę i spadek",
        "opis_sprawy": (
            "Dwa dekrety z lipca 1741 r.: 1) dokończenie dekretu z piątku przed św. Marią Magdaleną 1741 r. w sprawie Wojciecha Wardęgi i żony przeciw Maciejowi Wilczyńskiemu o pobicie aktorki — sąd uznając prowokację słowną aktorki zasądza od Wilczyńskiego 6 grzywien, 1 grzywnę sądowi i 2 dni więzienia, z vadium 10 grzywien lub 100 zł oraz tygodniem za kłodą, a co do kwatery odsyła po zbiorze; "
            "2) dekret z wigilii św. Jakuba Apostoła 1741 r. w sprawie Jana Czołeja z żoną i Pawłowej Rymarzowej przeciw Antonikowej wdowie o dwie kwatery pola zapisane testamentem przez nieboszczyka Grzegorza Wójcika (dług 14 zł + 8 zł za chleb = 22 zł) — nakaz taksy sąsiedzkiej."
        ),
        "kwoty_i_podatki": "6 grzywien, 1 grzywna sądowi, vadium 10 grzywien lub 100 zł; 14 zł + 8 zł = 22 zł",
        "transkrypcja": (
            "102.\n"
            "W sprawie y Akcyi między Uczciwemi Woyciechem Wardęgą y Małżonką iego Aktorkami a Pozwanym Uczciwym Macieiem Wilczyńskim ato ratione pobicia Aktorki iako są razy w Obdukcyey opisane. Sąd między stronami sprawy wyrozumiawszy że lubo Aktorka przez swą nieutrzymaną gębę ze słowy dokuczała y dokuczyła Pozwanemu którego przyprowadziła do niecierpliwości któremu Sąd nakazuie ażeby za pobicie Aktorki dał iey grzywien dwie za niecierpliwość koszta prawne y sądowi grzywnę iedną, więzienia dwa dni aż skoro go nie wynidzie póki nie uspokoi tak strony także y sądu. Po wydaniu maią się strony przeprosić, Vadium na potym między stronami która by strona stronie okazya dać miała albo słowy dokuczała ta strona ma dać grzywien 10 per medium Parti et Judicio y więzienia tydzień za kłodą siedzieć. A ponieważ Aktorka powiada że u Pozwanego szersza iest kwatera niżli iey ieżeli mu świadkami dowiedzie tego da Bóg doczekawszy po zbiorze z pola to wolne prawo ma z nim.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria in Vigilia Sancti Jacobi Apostoli pxa Anno Dni 1741\n"
            "W sprawie y Akcyi między Uczciwemi Janem Czołejem z Małżonką swoią y Pawłową Rymarzową Aktorami a Pozwaną Uczciwą Antonikową wdową ato miedzy kwatery pola którą testamentem zapisał nieboszczyk Grzegorz Woycik pomienioney Małżonce Czołejowey iednę kwaterę, a drugą Pawłowey Rymarzowey na którą kwaterę wzięła Pawłowa Rymarzowa za chleb co temi wziętych pieniędzy zł 14, a ośm złotych wzięła zaś Antonikowa co czyni złotych 22. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby Jan Czołej y Antonikowa wdowa wzięli sobie po dwóch ludzi sąsiadów na otaksowanie tey że kwatery czyli może warta być y mogła być na ten czas kiedy ią ociec nieboszczyk zapisał z któremi ludźmi maią przyjść do Urzędu na zeznanie y sami bez pozwu na blisko przyszły piątek aby stawali. Tymczasem zaś aby się więcey nie mizerowało sąd naznacza aby Jan Czołej sprzątnął do dalszego rozporządzenia etc."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "209",
        "pagina": "pag. 102v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wawrzyniec Jeż [Wawrzyniec Jos?] (Uczciwy, taksator); Sebastian Sawa (Uczciwy, taksator); "
            "Bartłomiej Rzadkowski (Uczciwy, taksator); Maciej Łapka [Maciej Łapko?] (Uczciwy, taksator); "
            "Pawłowa Rymarzowa (Uczciwa, wdowa); Antonikowa (Uczciwa, wdowa); Jan Czołej (Uczciwy); "
            "Benedykt Serszatkowski [Benedykt Sierszatkowski?] (Sławetny, burmistrz); Jan Morel [Jan Moril] (Sławetny, ławnik); "
            "Andrzej Sadowski (Sławetny, pisarz); Grzegorz Wójcik (nieboszczyk); "
            "Mikołaj Grzymek (Sławetny, ławnik); Żydówka Zelichowska [Zelichowa] (Niewierna, wdowa); Bartłomiej Antonik (nieboszczyk)"
        ),
        "kategoria": "Taksa pola / Dekret o użytkowanie kwatery / Zeznanie",
        "opis_sprawy": (
            "Trzy wpisy z piątku po św. Annie 1741 r.: 1) zeznanie taksatorów (Wawrzyniec Jeż, Sebastian Sawa, Bartłomiej Rzadkowski, Maciej Łapka) szacujących kwaterę pola Wójcikowską na Przedmieściu Piasku na 30 zł; "
            "2) zeznanie Jeża i Sawy przy burmistrzu Benedykcie Serszatkowskim, ławniku Janie Morelu i pisarzu Andrzeju Sadowskim w sprawie 13 lat użytkowania kwatery przez Antonikową — przyznanie Janowi Czołejowi 10 zł za 10 lat (po odliczeniu 3 lat); "
            "3) początek relacji z przesłuchania Niewiernej Żydówki Zelichowskiej wdowy przez ławnika Mikołaja Grzymka i pisarza Sadowskiego o kwoty dane za chleb nieboszczykowi Bartłomiejowi Antonikowi (dokończenie na pag. 103)."
        ),
        "kwoty_i_podatki": "30 zł (taksa kwatery Wójcikowskiej), 10 zł (za 10 lat użytkowania kwatery)",
        "transkrypcja": (
            "102v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sanctae Annae pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi którzy byli zaproszeni z Dekretu Dilationis sub Actu in Vigilia Sancti Jacobi Apostoli pxa Anno Dni 1741 na otaksowanie Kwatery Pola na Przedmieściu Piasku leżącey Woycikowska nazwaney, od Uczciwey Pawłowey Rymarzowey wdowy Uczciwi Wawrzyniec Jeż [Jos?] y Sebastyan Sawa, z strony zaś teyże Antonikowey wdowy byli zaproszeni Bartłomiey Rzadkowski y Maciey Łapka, którzy to cztery wyżey pomienieni kwaterę tę na złotych trzydzieści otaksowali.\n"
            "Sub Eodem Actu\n"
            "Będący zaproszeni od Uczciwego Jana Czołeia Uczciwi Wawrzyniec Jeż y Sebastyan Sawa przy Urzędnych Mężach przy Sławetnym Benedykcie Serszatkowskim Burmistrzu teraz, Janie Morelu Ławniku y Andrzeiu Sadowskim Pisarzu którzy kondescendowali na Grunt Woycikowski na uznanie siłę by się mogło należeć za lat 13 użytku kwaterowey którey zażywała Antonikowa wdowa, ci wyżey pomienieni Jeż y Sawa uznali aby dała Antonikowa Janowi Czołejowi wypuściwszy lat trzy tylko za lat 10 złotych dziesięć ato z tey racyi że ta Antonikowa nie tylko żyta ale y pola kwatery używała przez te lata a kwatera pola Janowi Czołejowi należy się na co testamentem iest legowana od nieboszczyka Grzegorza Woycika oyca małżonki Jana Czołeia.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwey Pawłowey Rymarzowey wdowy byli deputowani z Urzędu Wójtowskiego przysięgłego krasnickiego Sławetny Mikołay Grzymek Ławnik y Andrzej Sadowski Pisarz do Niewierney Żydówki Zelichowskiey [Zelichowey?] wdowy na wypytanie się iey siła dali z mężem swym za chleb nieboszczykowi Bartłomiejowi Antonikowi y iego małżonce, zaś pomieniona Żydówka zeznała gdy napominano ażeby prawdziwie przyznała, która zeznała że mu dała kilka ra-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "210",
        "pagina": "pag. 103",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Żydówka Zelichowska (Niewierna); Bartłomiej Antonik (nieboszczyk); "
            "Stanisław Kidacz (Sławetny, protestant); Amos Petrykowski (Uczciwy, protestant); "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany); Syn Jana Jazdzyka; Mikołaj Okoń (Sławetny, broniący); "
            "Jakub Troyczak (Uczciwy, obdukujący / obwiniony o szkodę); Tomasz Młynarczyk (Uczciwy, obwiniony o pobicie / poszkodowany)"
        ),
        "kategoria": "Zeznanie / Protestacja poborców pogłównego / Obdukcja / Wizja szkody",
        "opis_sprawy": (
            "Pięć wpisów z września 1741 r.: 1) dokończenie zeznania Żydówki Zelichowskiej (dała Antonikowi 10 zł i 5 zł); "
            "2) protestacja z wtorku przed Narodzeniem NMP 1741 r. Sławetnego Stanisława Kidacza i Uczciwego Amosa Petrykowskiego (zbierających pogłówne) przeciw Adamowi Pefsoniakowi o oblanie oczu gorzałką, pobicie kijem, rozbicie wargi Kidaczowi i pchnięcie broniącego Mikołaja Okonia; "
            "3) obdukcja Jakuba Troyczaka (rany na lewej stronie, twarzy, napuchnięta ręka i piersi) przeciw Tomaszowi Młynarczykowi; "
            "4) wizja szkody w owsie Tomasza Młynarczyka (2 kopy owsa) przypisana Jakubowi Troyczakowi; "
            "5) nagłówek sesji z środy przed Narodzeniem NMP 1741 r."
        ),
        "kwoty_i_podatki": "10 zł + 5 zł (zeznanie Zelichowskiej); 2 kopy owsa (szkoda)",
        "transkrypcja": (
            "103.\n"
            "...zami złotych pierwszy raz złotych 10 a drugi raz pięć, jeszcze miał wozić swym powozem a nie woził, a za co się zjednała tom oddała.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Nativitatis Gloriosissimae Virginis Mariae pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Stanisław Kidacz y Uczciwy Amos Petrykowski solennie się z wielkim żalem protestowali przeciw Sławetnemu Adamowi Pefsoniakowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego protestantów namówiwszy syna Jana Jazdzyka ażeby od oyca prosił aby do niego przyszli protestanci którzy po pogłowne chodzili, rozumiejąc protestanci że im Jazdzyk pogłowne odda, poszli na gospodę, iak prędko przyszli protestanci y pił gorzałkę Adam Pefsoniak do Petrykowskiego zamiast oddania gorzałki zalał mu oczy y potym dał mu policzek y kijem chciał bić pomieniony Adam, a Kidacz nie dał go bić y zamiast Petrykowskiego uderzył Stanisława Kidacza w wargę wierzchnią od którego uderzenia warga opuchła, także w tey okazyi broniąc Sławetny Mikołaj Okoń w bok lewy uderzył go Adam Pefsoniak y pchnął aż opięć uderzył y mówił do niego 'Adamie Pefsoniaku że ci pysk obiję' co mu twarzy nadstawał mówiąc że 'bij' y słowami nieuczciwemi besztął 'ty psie starcze' y innemi słowami przy którym chałasie było tak wiele ludzi którzy na świadectwo będą.\n"
            "Sub Eodem Actu\n"
            "Obdukcyia Uczciwego Jakuba Troyczaka który takowe pokazał razy za uchem rana na lewey stronie do krwi przecięta napaznogietna, twarzy na lewey stronie rana do krwi przecięta na członek, lewa ręka od ramienia do łokcia napuchła sinią y krwią zaszła y piersi potłuczone któremu pobiciu daie winę Uczciwemu Tomaszowi Młynarczykowi.\n"
            "Sub Eodem Actu\n"
            "Wizya szkody w owsie Uczciwego Tomasza Młynarczyka którey szkody uznali deputowani z Urzędu Wójtowskiego doprzysięgi na tę kop trzy owsa maią być dwie kopy owsa oddać albo rzeczą samą gdyby miał zboże lub sierpem wybrać, którey szkodzie daie winę Uczciwemu Jakubowi Troyczakowi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Nativitatis Gloriosissimae Mariae Virginis pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "211",
        "pagina": "pag. 103v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Koza (Uczciwy, aktor); Paweł Biegaj (Uczciwy, pozwany); "
            "Antoni Petrykowski (Uczciwy, protestant); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany); "
            "Wojciech Jazdzyk (Uczciwy z Przedmieścia Piasku, obwiniony o szkodę); Tomasz Rachoń (Uczciwy z Przedmieścia Piasku, obwiniony o szkodę); "
            "Szymon Kotłonek (Uczciwy, protestant); Bartłomiej Rzadkowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o szkodę i zabicie świni / Protestacja / Wizja szkody",
        "opis_sprawy": (
            "Cztery wpisy z września 1741 r.: 1) dekret z środy przed Narodzeniem NMP 1741 r. w sprawie Wojciecha Kozy przeciw Pawłowi Biegajowi o zabicie świni (samicy) i prosięcia w owsie — nakaz zapłaty 8 zł co instanti i 4 zł z potrąceniem za szkodę w owsie (taksa samicy 12 zł); "
            "2) protestacja Antoniego Petrykowskiego przeciw Adamowi Pefsoniakowi o niestawienie się na pozew i groźby pobicia; "
            "3) wizja z czwartku przed św. Michałem 1741 r. szkody w owsie na dwóch ćwierciach (półtorej kopy na ćwierci kitarowskiej/piekarowskiej, 12 snopów i 10 snopów na sadzikowskiej) przypisana przedmieszczanom z Piasku: Wojciechowi Jazdzykowi i Tomaszowi Rachoniowi; "
            "4) początek protestacji Szymona Kotłonka przeciw Bartłomiejowi Rzadkowskiemu (dokończenie na pag. 104)."
        ),
        "kwoty_i_podatki": "12 zł (taksa samicy: 8 zł + 4 zł); 1,5 kopy i 22 snopy owsa (szkoda)",
        "transkrypcja": (
            "103v\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Kozą Aktorem sprawy a Pozwanym Uczciwym Pawłem Biegaiem ato ratione samicy zabicia y prosięcia iednego iako zeznało pozwany że ia tylko iedno prosię na szkodzie zabił a drugie okaliczył a Aktor powiada że okrom tych dwóch prosiąt trzeciego nie masz y nie wiedzieć gdzie się podziało która to samica y prosię jedno są zabite w szkodzie w owsie do którey szkody była wizya urzędowa w którym owsie iest znaczna szkoda ale uważaiąc na obie strony że tak Aktor co swoy dobytek puszczał w szkodę także y pozwany co słusznie przy spasi nie zagrodził, Sąd między stronami sprawy wyrozumiawszy nakazuie aby Aktorowi pozwany dał złotych ośm co instanti a złotych cztery według teraźniejszego targu zboża wytrąca się za owies szkodę który uznano w szkodzie w który to samica była potrącona która była otaksowana złotych 12, prosięta dwoie które z nich było iedno zabito a drugie okaliczone ale nie iest mówić za które nie ma płacić pozwany Aktorowi, koszta zaś między stronami Sąd umarza.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Antoni Petrykowski solennie się z wielkim żalem protestował przeciw Sławetnemu Adamowi Pefsoniakowi iż protestant dawszy pozew pomienionemu Adamowi Pefsoniakowi za którym pozwem nie stanął y ieszcze odgrażał protestantowi że 'ia za pozwami nie stanę aż mu pierwey pięścią pysk obiję albo zęby wybiję'.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum Michaelis pxa Anno Dni 1741\n"
            "Wizya szkody poczynioney na dwoch ćwierciach w owsie naprzód na ćwierci kitarowskiey [piekarowskiey?] owsa półtory kopy, na sadzikowskiey ćwierci snopów 12 na teyże ćwierci około gruszki owsa snopów 10 którey szkodzie daią winę przedmieszczanom z Przedmieścia Piasku dwie ma osobom Woyciechowi Jazdzykowi y Tomaszowi Rachoniowi.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Symon Kotłonek solennie się z wielkim żalem protestował przeciw Uczciwemu Bartłomiejowi Rzadkowskiemu którego rozkazem synowie iego y służebny wegnawszy konie y woły w bór y rzepę gdy się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "212",
        "pagina": "pag. 104",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Szymon Kotłonek [Symon] (Uczciwy, protestant / aktor); Bartłomiej Rzadkowski (Uczciwy, pozwany); "
            "Jakub Troyczak (Uczciwy, aktor); Tomasz Młynarczyk (Uczciwy, pozwany); "
            "Kazimierzowa Bartoszkowa (Uczciwa, wdowa); Córka Kazimierzowej Bartoszkowej (obdukująca); "
            "Jan Garczyński (Uczciwy, gospodarz chłopca); Chłopak służebny Jana Garczyńskiego"
        ),
        "kategoria": "Protestacja / Dylacje / Obdukcja rany",
        "opis_sprawy": (
            "Cztery wpisy z września/października 1741 r.: 1) dokończenie protestacji Szymona Kotłonka przeciw Bartłomiejowi Rzadkowskiemu (pobicie laską przez starszego syna i poszczucie psem, który pogryzł lewą nogę); "
            "2) dylacja w sprawie Jakuba Troyczaka przeciw Tomaszowi Młynarczykowi o pobicie i szkodę w owsie oraz w prosie; "
            "3) dylacja z poniedziałku przed św. Franciszkiem 1741 r. w sprawie Szymona Kotłonka przeciw Bartłomiejowi Rzadkowskiemu (stawienie chłopczaków i świadków); "
            "4) obdukcja z czwartku po św. Franciszku 1741 r. córki Uczciwej Kazimierzowej Bartoszkowej wdowy (rana na palcu średnim prawej ręki zadana pałką przez chłopaka służebnego Jana Garczyńskiego)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "104.\n"
            "...protestant odezwał porwał laskę służebny, skoczywszy starszy syn do protestanta uderzył uszami [kijem?] w głowę od którego uderzenia iagoda napuchła y psem szczuli, że pies protestanta ukąsił w lewą nogę w mięso dwie dziury przekąsił z tego ukąszenia noga nabrzmiała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Troyczakiem Aktorem a Pozwanym Uczciwym Tomaszem Młynarczykiem ato ratione pobicia Aktora y poczynienia szkody w owsie y teraz do nowego w prosie iako się żali pozwany na Aktora że nieumyślnie kazał wygrodzić y szkodę w prosie uczynił, więc w tey sprawie daie się dylacya stronom obiemma do Poniedziałku blisko przyszłego aby obiedwie strony świadectwo stawiły, Aktorowa ma stawić świadectwo iako koni nie zaiął w szkodzie na wygonie Tomasza Młynarczyka tylko na inszym polu, Młynarczyk zaś ma stawić świadectwo iako umyślnie wygrodzili y szkodę mu w prosie uczynili, Pozwany też ma stanąć pod temi terminami bez pozwu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sancti Francisci Confessoris pxa Anno Dni 1741\n"
            "W sprawie y Akcyi między Uczciwym Symonem Kotłonkiem Aktorem a Pozwanym Uczciwym Bartłomiejem Rzadkowskim ato ratione pokąsania w nogę od psa pozwanego w tey sprawie daie się dylacya do Piątku blisko przyszłego aby pozwany stawił chłopczaków y świadków iako chłopak psem nie szczuł y powinni pod temi terminami aby bez pozwu stawać.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sancti Francisci pxa Anno Dni 1741\n"
            "Obdukcyia Córki Uczciwey Kazimierzowey Bartoszkowey Wdowy która takowe razy pokazała u prawey ręki na palcu średnim przy paznogietku rana aż do członka między tymże palcem rana na członek które rany pałką zadał Chłopak służebny Uczciwego Jana Garczyńskiego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "213",
        "pagina": "pag. 104v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Marek Abramowicz (Niewierny, wnoszący do taksy); Jan Malicki (Pan); "
            "Szymon Kotłonek [Symon] (Uczciwy); Bartłomiej Rzadkowski (Uczciwy); "
            "Kazimierzowa Bartoszkowa (Uczciwa, wdowa, aktorka); Córka Bartoszkowej (aktorka); Jan Garczyński (Uczciwy, pozwany); "
            "Paweł Żychowski (Uczciwy, obdukujący / protestant); Tomasz Szymański (Uczciwy, młynarz podmiejski, pozwany); "
            "Jakub Bielecki (Uczciwy, młynarz grzebienny, pozwany); Maciej Latoszowicz (Uczciwy)"
        ),
        "kategoria": "Taksa zastawu / Ugoda / Dekret / Obdukcja i protestacja",
        "opis_sprawy": (
            "Cztery wpisy z października 1741 r.: 1) taksa żupki sukiennej czarnej przenicowanej z 10 guzikami (5 zł), którą przyniósł Niewierny Marek Abramowicz jako zastawioną za 6 zł przez Pana Jana Malickiego; "
            "2) ugoda między Szymonem Kotłonkiem a Bartłomiejem Rzadkowskim o pokąsanie nogi przez psa (vadium 10 grzywien i więzienie 1 dzień); "
            "3) dekret w sprawie Kazimierzowej Bartoszkowej i córki przeciw Janowi Garczyńskiemu o skaleczenie palca przez chłopaka pozwanego (nakaz zapłaty 4 zł); "
            "4) obdukcja i protestacja Pawła Żychowskiego z podbitym okiem przeciw młynarzom Tomaszowi Szymańskiemu i Jakubowi Bieleckiemu (popchnięcie przed chałupą Macieja Latoszowicza i obelga 'rokita diable idźże do diabła')."
        ),
        "kwoty_i_podatki": "5 zł (taksa żupki), 6 zł (zastaw), 7 zł (deklarowany dług); vadium 10 grzywien; 4 zł (odszkodowanie)",
        "transkrypcja": (
            "104v\n"
            "Sub Eodem Actu\n"
            "Taxa żupki sukienney czarney przenicowaney dłużej do kolan [służby?] y przechodzoney z starey przerobioney na piersiach wydartey, guzików wałków 10 sznukowanych, którą otaksowano złotych pięć, tę zaś żupkę przyniósł do taksy Niewierny Marek Abramowicz na którey powiedział że mam więcey iako złotych siedm ale wzięta w zastawie za złotych sześć krórey żupki Panem Jan Malicki.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Symonem Kotłonkiem z iedney a między Bartłomiejem Rzadkowskim z drugiey strony stała się ugoda ratione pokąsania od psa w nogę Symona Kotłonka o które pokąsanie upominać się nie ma gdyż sami dobrowolnie zgodzili przy ludziach wiarygodnych, vadium na potym inquantum by który z nich miał wszczynać iaki chałas w tey sprawie ma dać grzywien 10 połowę stronie, drugą połowę sądowi y więzienia tydzień siedzieć.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Kazimierzową Bartoszkową Wdową y Córką iey Aktorkami a Pozwanym Uczciwym Janem Garczyńskim ato ratione skaleczenia w palec średni ręki córki Aktorki w którym palcu dwie dziurę między palcami y paznogciem drugą Chłopczak Pozwanego uczynił za które okaleczenie ma dać za cierpliwość y koszta prawne złotych 4 teraz zaraz gospodarz tego chłopczaka.\n"
            "Sub Eodem Actu\n"
            "Obdukcyia Uczciwego Pawła Żychowskiego który pokazał oko lewe sine y krwią zaszłe któremu podbiciu oka daie winę Uczciwemu Tomaszowi Szymańskiemu Młynarzowi Podmieyskiemu y Jakubowi Bieleckiemu Młynarzowi Grzebiennemu któremu się okazya do bitwy wszczęła. Powtórnie tenże obdukant protestował się przeciw Szymańskiemu iż nie tylko w przeszłą niedzielę oko podbił ale y w dzień piątkowy idący z miasta stoącego obdukanta przed chałupą U. Macieia Latoszowicza namawiając się z nim przyszedłszy do protestanta pchnął y rzekł 'rokita diable idźże do diabła' na co protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "214",
        "pagina": "pag. 105",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Franciszek Sałabuga (Pracowity, ze wsi Pasieki, poddany Konwentu Kraśnickiego, aktor); "
            "Jakub Latoszowicz (Uczciwy, przedmieszczanin kraśnicki, pozwany); Mieszczanin bychawski; "
            "Człowiek z Bobów; Żyd z Józefowa; Mieszczanin józefowski; Ksiądz Proboszcz kraśnicki; "
            "Świderski (poddany Konwentu Kraśnickiego)"
        ),
        "kategoria": "Dekret w sprawie kradzionej klaczy",
        "opis_sprawy": (
            "Dekret z środy przed śś. Szymonem i Judą 1741 r. w sprawie Pracowitego Franciszka Sałabugi ze wsi Pasieki (poddanego konwentu kraśnickiego) przeciw Uczciwemu Jakubowi Latoszowiczowi o sporną klacz sprzedaną za 25 zł, a następnie wymienioną po trzech latach z człowiekiem z Bobów za jałówkę i źróbka oraz odprzedaną Żydowi w Józefowie za 26 zł, gdzie ją rozpoznał mieszczanin bychawski — sąd nakazuje Latoszowiczowi oddać Sałabudze 25 zł za dwie niedziele."
        ),
        "kwoty_i_podatki": "25 zł (cena klaczy do zwrotu), 26 zł (cena u Żyda w Józefowie)",
        "transkrypcja": (
            "105.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sanctorum Simonis et Judae Apostolorum pxa 1741 Anno\n"
            "W sprawie y Akcyi między Pracowitym Franciszkiem Sałabugą ze wsi Pasieki Ich Mciów Księży Konwentu Krasnickiego poddanym Aktorem sprawy a Pozwanym Uczciwym Jakubem Latoszowiczem Przedmieszczaninem Krasnickim ato ratione klaczy skaradzioney którą kupił Aktor od pozwanego złotych dał na koniec przydał pozwany w mieście Bychawie na święty Mateusz Bychawskiemu Mieszczaninowi, ta klacza była przez półtora roku u pozwanego potym tę przedał Aktorowi za złotych 25 y była u Aktora rok cały, co już minęło lat trzy na święty Mateusz w roku niniejszym 1741 tak tę klacz wymienił pozwany z własną nie miał Aktor z załobą z Bobow za jałówkę y źróbka, ten zaś człowiek z Bobow przedał ią Żydowi do Józefowa za złotych 26 y tam ią poznał Mieszczanin Józefowski u Żyda y odebrał Żydowi, ten zaś Żyd słusznie zażył tego człowieka z Bobow że odebrał od niego złotych 26, potym człowiek maiąc pewnego Świderskiego Ich Mciów Księży Krasnickich poddanego na którego skarżył się tenże człowiek z Bobow przed IMcią Xiędzem Proboszczem Krasnickim y kazał IMć Xiądz Proboszcz ażeby pomieniony Franciszek Sałabuga oddał jałówkę y źróbka którego chował w dobytku nie tracił był chowaiąc przez cały rok a musiał oddać za rozkazem iego a temu Franciszkowi Sałabudze kazał rekirować złotych dwudziestu pięciu u Jakuba Latoszowicza których do tych czas nie oddał. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby od Aktu dzisiejszego oddał Aktorowi za niedziel dwie złotych dwadzieścia pięć a w tych dwóch niedzielach ma sobie dochodzić tego z którym wymienił był, koszta zaś którekolwiek Aktor miał do Aktu dzisiejszego to wszystko sąd umarza.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "215",
        "pagina": "pag. 105v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (Uczciwy, aktor); Jakub Latoszowicz (Uczciwy, pozwany); "
            "Chaimowa Wdowa (Niewierna, aktorka); Stanisław Kilijański (pozwany); "
            "Jan Jazdzyk (Uczciwy, aktor); Bartosz Rzadkowski (Uczciwy, aktor); "
            "Pawłowa Gorczycowa (szwagierka/strona); Córka Pawłowej Gorczycowej; Maciej Bryczek (Uczciwy, pozwany, apelujący z Cechu Szewskiego)"
        ),
        "kategoria": "Dylacja / Dekret o zastaw / Zatwierdzenie dekretu cechowego",
        "opis_sprawy": (
            "Trzy dekrety z października 1741 r.: 1) dylacja w sprawie Wojciecha Żakowskiego przeciw Jakubowi Latoszowiczowi o dwukrotne pobicie na gospodzie; "
            "2) dekret w sprawie Niewiernej Chaimowej wdowy przeciw Stanisławowi Kilijańskiemu o zastawioną żupkę z futrem za 7 zł i prowizję za 5 ćwierci roku (5 zł 10 gr) — nakaz oddania 11 zł po św. Marcinie; "
            "3) dekret w sprawie Jana Jazdzyka i Bartosza Rzadkowskiego (w imieniu Pawłowej Gorczycowej i jej córki) przeciw Maciejowi Bryczkowi o pobicie — sąd zatwierdza dekret Cechu Kunsztu Szewskiego (funt wosku do ołtarza św. Anny, przeprosiny, zwrot kosztów) oraz za niepotrzebną apelację nakłada 2 grzywny i dzień więzienia."
        ),
        "kwoty_i_podatki": "7 zł (zastaw), 5 zł 10 gr (prowizja), 11 zł (zasądzone Chaimowej); 1 funt wosku, 2 grzywny (dla Bryczka)",
        "transkrypcja": (
            "105v\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Żakowskim Aktorem a Pozwanym Uczciwym Jakubem Latoszowiczem ato ratione pobicia Aktora po dwa razy na gospodzie w tey sprawie daie Sąd dylacyą do Piątku blisko przyszłego aby świadectwo stawiły strony, pozwany bez pozwu aby pod temi terminami stawał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Chaimową Wdową Aktorką a Pozwanym Stanisławem Kilijańskim ato ratione zastawioney żupki z futrem którą zastawił pozwany w złotych siedmiu ale że już pięć ćwierci roku od tych pieniędzy należało by się samey prowizyi okrom kosztów zło 5 gr 10. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu aby oddał Aktorce złotych 11 od dziś po świętym Marcinie nazajutrz.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Janem Jazdzykiem y Bartoszem Rzadkowskim w sprawie szwagrowskich Pawłowey Gorczycy y córki iey ratione pobicia ich któremu pobiciu daią winę Uczciwemu Macieiowi Bryczkowi o które pobicie był sąd w Cechu Kunsztu Szewskiego z Inkwizycyj przesłuchanych. A ponieważ się nie pokazało na Aktorki aby miały zadać złodzieystwo w sierpie pozwanemu tylko co się pytały on gdzie by go położył iak beczkę brata, a pozwany Aktorkę pobił publice na rynku a żona iego corkę sami sobie sprawiedliwość czynili a niewinnie, których widząc tak niewinnie nakazał Sąd Cechowy aby dał pozwany funt wosku do Ołtarza św. Anny y koszta prawne aby wrócił y deprekacyą aby uczynił Aktorkom którym dekretem pozwany nie kontentował się ale appellował do Sądu Urzędowego. Więc Sąd ten dekret cechowy nakazuie ażeby funt wosku dał do Ołtarza św. Anny y w teyże karze za pobicie aby dał grzywien dwie y deprekacyą aby uczynił że niepotrzebnie appellował także Aktorkom za pobicie więzienia dzień y z niego nie wynidzie póki nie uspokoi sąd iako w dekrecie wydanym w tych rzeczach."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "216",
        "pagina": "pag. 106",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Paweł Biegaj (Uczciwy, manifestant / instygator); Michel [Miernik ze Młyna Podmiejskiego] (Niewierny Żyd, pozwany); "
            "Antoni Tokarczyk (Uczciwy, świadek); Woźnica JM Pana Porucznika"
        ),
        "kategoria": "Manifestacja i inkwizycja o bójkę we młynie",
        "opis_sprawy": (
            "Trzy wpisy z listopada 1741 r.: 1) manifestacja z wtorku przed św. Marcinem 1741 r. Uczciwego Pawła Biegaja przeciw Niewiernemu Żydowi Miernikowi ze Młyna Podmiejskiego o nieprawidłowe wsypywanie tatarki, wyzwiska ('ty złodzieju') i podrapanie piersi paznokciami oraz skopanie kolanami; "
            "2) inkwizycja na instancję Biegaja: 1. świadek Antoni Tokarczyk potwierdza wyzwiska miernika i bójkę na ziemi, którą przerwał woźnica JM Pana Porucznika; "
            "3) nagłówek z środy przed św. Marcinem 1741 r. (reprotestacja na pag. 106v)."
        ),
        "kwoty_i_podatki": "Półtorej ćwierci i 2 ćwierci tatarki",
        "transkrypcja": (
            "106.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Sancti Martini Episcopi pxa Anno Dni 1741\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Paweł Biegay solennie się z wielkim żalem manifestował przeciw Niewiernemu Żydowi Miernikowi ze Młyna Podmieyskiego iż manifestant maiąc półtory ćwierci tatarki do omielania y nagotował do wysypania we ćwierć po trochach tatarcze y przyszedszy miernik y wysypał 2 ćwierci w worek mówiąc do manifestanta 'bodayżeś się zjadł trzy sta złotych z waszym omielaniem' co tego razy kilka na nasie powtarzał 'nie mogę wytrzymać' manifestant rzekł 'zjedz że ty iednego dobrego wsak że byś był nie siłę zmitrężył', potym przystąpiwszy do manifestanta 'idźże ze młyna ty złodzieju czego ci dokażę żeś złodziey' co to mówił nieraz ale po kilka razy które słowa zadane oświadczył przy Antonim Tokarczyku, tenże manifestant pokazał piersi paznokciami podrapane y czerwone od bicia że go uchwyciwszy miernik ku ziemi bił y kolanami kopał.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Pawła Biegaja wysłuchana iest Inkwizycya którey Inkwizycyey iest tenor takowy:\n"
            "1mus Testis Uczciwy Antoni Tokarczyk tacto pectore recognovit że ia mełłem na ten czas we młynie tom słyszał że po kilkanaście razy mówił na Pawła Biegaja 'bodayżeś zjadł trzy diabłów' y kazał do nich mu iść ze młyna do nich 'ty złodzieju y dokażę ci tego żeś złodziey', w tym obadwa do siebie przyskoczywszy y pochwycili się za barki miernik zaraz uderzył o ziemię Pawłem Biegaiem y przytłukł go y w piersi bił ażem wołał na woźnicę JM Pana Porucznika żeby go zrzucił z niego.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Martini Episcopi pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "217",
        "pagina": "pag. 106v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Michel [Jozefowicz / Jakubowicz?] (Niewierny, miernik ze Młyna Podmiejskiego, protestant); Paweł Biegaj (Uczciwy, pozwany); "
            "Maciej Krupa (Uczciwy, manifestant); Tomasz Kępa (Uczciwy, pozwany); Michał Pefsoniak [Michał Pepsoniak?] (Uczciwy, świadek); "
            "Jan Morel (Sławetny, manifestant); Józef Latoszowicz (Sławetny, cechmistrz kunsztu płóciennickiego, pozwany); Syn Jana Morela"
        ),
        "kategoria": "Reprotestacja / Manifestacja o pobicie / Spór kompetencyjny z cechem",
        "opis_sprawy": (
            "Cztery wpisy z listopada 1741 r.: 1) reprotestacja Niewiernego Michela miernika ze Młyna Podmiejskiego przeciw Pawłowi Biegajowi o podarcie rękawa kożucha i koszuli oraz bójkę przy mieleniu słodu piwnego; "
            "2) manifestacja z poniedziałku przed św. Katarzyną 1741 r. Macieja Krupy przeciw Tomaszowi Kępie o dwukrotne uderzenie w policzek bez okazji (świadek Michał Pefsoniak); "
            "3) manifestacja z wtorku przed św. Katarzyną 1741 r. Sławetnego Jana Morela przeciw Sławetnemu Józefowi Latoszowiczowi cechmistrzowi kunsztu płóciennickiego o bezprawne wtrącenie syna Morela do więzienia bez wyroku i mimo że pobicie na gospodzie należy do Sądu Wójtowskiego, a nie do cechu; "
            "4) nagłówek sesji z środy przed św. Katarzyną 1741 r. (dokończenie na pag. 107)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "106v\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Michel [...wicz?] Miernik ze Młyna Podmieyskiego protestował się przeciw Uczciwemu Pawłowi Biegajowi który protestancie we młynie u kożucha rękaw podarł y koszulę ato z tey racyi że protestant miał słód piwny maiąc mleć y nie chciał przepuścić Pawła Biegaja aby tatarkę omiótł o co począł bić protestanta y do bitwy porwał się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Catharinae Virginis et Martiris pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Krupa solennie się z wielkim żalem manifestował przeciw Uczciwemu Tomaszowi Kępie który zapomniawszy boiaźni Bożey y miłości bliźniego manifestantowi bez dania okazyi dwa razy w policzek uderzył na co manifestant ma świadectwo Uczciwego Michała Pefsoniaka.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sanctae Catharinae pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Morel solennie się z wielkim żalem manifestował przeciw Sławetnemu Józefowi Latoszowiczowi Cechmistrzowi Kunsztu Płóciennickiego iż on bez sądu żadnego syna manifestantowego za kłótnię kazał do więzienia wsadzić nic nie mówiąc z manifestantem o tym iako z oycem y bez iego bytności w cechu kazał do więzienia zaprowadzić którą sprawę mógłby był manifestant za syna umitygować bez żadney konfuzyi swoiey u swoiey a do tego że ta sprawa do Sądu Wójtowskiego należy ratione pobicia się na gospodzie y palca okrwawienia a nie do cechu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sanctae Catharinae pxa Anno Dni 1741"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "218",
        "pagina": "pag. 107",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Adamowa Gładacha [Gładachowa] (Sławetna, aktorka); Wawrzyniec Jeż [Wawrzyniec Jos?] (Uczciwy, pozwany); "
            "Paweł Bieniek (Uczciwy, pozwany); Jan Łagana (Uczciwy, pozwany); "
            "Pierwsza żona Wawrzyńca Jeża (nieboszczka, siostra aktorki)"
        ),
        "kategoria": "Dekret majątkowy i rodzinny",
        "opis_sprawy": (
            "Dokończenie dekretu z środy przed św. Katarzyną 1741 r. w sprawie Sławetnej Adamowej Gładachy przeciw Uczciwym Wawrzyńcowi Jeżowi, Pawłowi Bieńkowi i Janowi Łaganie o rozliczenia spadkowe po zmarłej siostrze aktorki (pierwszej żonie Wawrzyńca Jeża) oraz o bydło, sprzęty (fasa, stalica, lina, kożuch, pierzynka) i użytkowanie kwatery pola oraz ogrodu — sąd zasądza od Jeża 6 zł za kożuch i fasę, 2 zł za pierzynkę lub zwrot dziecka do ciotki, a Pawłowi Bieńkowi nakazuje płacić czynsz od pomieszkania oraz zasiewać pole (dokończenie na pag. 107v)."
        ),
        "kwoty_i_podatki": "6 zł (za kożuch i fasę), 2 zł (za pierzynkę), 0,5 korca (czynsz z pomieszkania)",
        "transkrypcja": (
            "107.\n"
            "W sprawie y Akcyi między Sławetną Adamową Gładachą Aktorką a Pozwanymi Uczciwymi Wawrzyńcem Jeżem y innemi pozwanemi niżej wyrażonemi ato ratione pewnego bydła rogatego y samicy z gęśmi [prosiętami?] na które bydło y świnie wniósł nie dodała, na co pierwsze go małżeństwa pozwanego a siostry aktorki, na co pozwany dał taką replikę że nie wzięła nieboszczka żona tylko krowę iednę y jałówkę y wieprzaków dwóch co się wszystko pozwanego zaście iedno z podnosza, także tenże pozwany od aktorki wziął do się do sypania z wozem y fasę przy czym do sypania kłódkę y stalicę, ośkę y linę konopną, na te zaś naczynia wzięcie taką odpowiedź dał że za fasę dałem iey aktorce podczas drogich czasów masła tego spieniężenia, za to pasła dzieci moie krów dwie od tego mi zapłaciła nic nie dała, na kożuch powiedział że bardzo już był, a stalica y lina iest ieszcze u pozwanego. Item ratione mieszkania y chowania się w stodole Pawłem Bieńkiem na co tenże Bieniek taką odpowiedź dał że ia aktorki nie wyganiam ani żadney przykrości nie czynię y to do zimy iako mogę tak biorę wam bo byście już były pozawałały. Item trzeciemu pozwanemu Janowi Łaganie ratione kwatery pola która iest dziedziczna aktorki a ta aktorka iest ciotką tego Jana Łagany tenże Łagana takową odpowiedź daie że ia iey mało zasiewam bo nie mam czym także y ogrodu y nie bronię iey aby zasiewała iako y przeszłych lat zasiewała. Sąd między stronami sprawy wyrozumiawszy z jednej strony zważywszy nakazuie Wawrzyńcowi Jeżowi aby za ten kożuch, fasę y kosy dał aktorce złotych sześć, a stalicę y linę aby oddał aktorce, za pierzynkę aby dał złotych dwa gdyż by mu się należała była po nieboszczce a nie wziął iey albo oddał z dzieciątkiem do ciotki tego dziecięcia. Pawłowi Bieńkowi Sąd nakazuie aby za ten rok od pomieszkania żyta wierę y warzywa iako rzepy y marchwi pół korca na dalszy zaś czas aby iey przysiewał tak w polu tak y w ogrodzie a ona się powinna starać o nasienie. Janowi zaś Łaganie Sąd nakazuie aby w lecie na tey kwaterze przyzasiewał y iey nie przeszkadzał aktorce też Sąd nakazuie aby się starała o ziarno..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "219",
        "pagina": "pag. 107v",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Adamowa Gładacha (Sławetna); Wawrzyniec Jeż (Uczciwy); "
            "Saul Wigdorowicz (Starozakonny, obywatel kraśnicki); Wulw Herszkowicz [Wulwowa Herszkowiczowa?] (Starozakonny/a, arendarz); "
            "Mosiek Leybusiowicz (syn); Jakub Tysmienicki (Starozakonny, właściciel browaru); Wielmożny JMć Pan Komisarz; "
            "Maciej Fruga (Uczciwy, instygator); Michał Pefsoniak [Michał Pepsoniak?] (Uczciwy, świadek); "
            "Jakub Troyczak (Uczciwy); Grzegorz Kępa (Uczciwy); Tomasz Kępa (Uczciwy)"
        ),
        "kategoria": "Dekret / Wizja półplaczków żydowskich / Inkwizycja o bójkę",
        "opis_sprawy": (
            "Trzy wpisy z listopada 1741 r.: 1) dokończenie dekretu dla Adamowej Gładachy i Wawrzyńca Jeża (obowiązki dworskie i miejskie, przyznanie Jeżowi krowy i jałówki); "
            "2) wizja półplaczków żydowskich na instancję Starozakonnych Saula Wigdorowicza i Wulwowej Herszkowiczowej arendarza — porównanie szerokości półplaczków przy browarze Jakuba Tysmienickiego (różnica trzech łokci); odesłanie do decyzji Wielmożnego JMci Pana Komisarza; "
            "3) inkwizycja z czwartku przed św. Katarzyną 1741 r. na instancję Macieja Frugi: 1. świadek Michał Pefsoniak zeznaje o sprzeczce w winiarni z udziałem Macieja Frugi, Jakuba Troyczaka, Grzegorza Kępy oraz o uderzeniu Frugi w kark i w policzek przez Tomasza Kępę."
        ),
        "kwoty_i_podatki": "3 łokcie (różnica szerokości półplacka)",
        "transkrypcja": (
            "107v\n"
            "...na tey kwaterze aby nie pustowała ażeby żonę dworską powinność odrabiać y mieyskie podatki nie ginęły. Tę zaś krowę y jałówkę Sąd przyznaje Wawrzyńcowi Jeżowi gdyż się była zostałą iak zeznał y onę wychował etc.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Starozakonnych Saula Wigdorowicza Obywatela Krasnickiego y Wulwowa Herszkowicza Arendarza W. M. ... y syna iey Mośka Leybusiowicza pierwszego małżeństwa kondescendował Urząd oboigu przysięgłych miasta na uznanie półplaczków dwóch tych Żydów pomienionych którzy uważywszy iż Saula Wigdorowicza półplacek jest węższy o kawałek co tyle pod oknami tego węższy półplacek nad półplacek Wulwa Herszkowicza na samym końcu od ulicy ciągnący tegoż Saula Wigdorowicza półplacek y z browarem Jakuba Tysmienickiego iest szerszy trzema łokciami nad półplacek Wulwa Herszkowicza. A ponieważ Urząd widzi między niemi sprzeczkę więc tę sprawę odsyła do zwierzchności Wielmożnego JMci Pana Komisarza y uznania tych półplaczków.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sanctae Catharinae Virginis et Martiris pxa Anno Dni 1741\n"
            "Na Instancyą Uczciwego Macieia Frugi wysłuchana iest Inkwizycya którey Inkwizycyey iest tenor takowy:\n"
            "1mus Testis Uczciwy Michał Pefsoniak tacto pectore recognovit iż będąc na dole w winiarni z Macieiem Frugą y z Jakubem Troyczakiem, przyszedł Grzegorz Kępa y począł mówić 'iadłż ty...' a on mu odpowiedział 'jestem człowiek' po kilka razy 'nie iadłż ty' potym Fruga rzekł 'nie na pośle ze skóry na tobie porżnę' za temi słowy skoczywszy Tomasz Kępa dał mu raz w kark a drugi w policzek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "220",
        "pagina": "pag. 108",
        "data_rok": "1741",
        "osoby_i_podmioty": (
            "Stanisław Kilijanek [Stanisław Kilijański?] (Uczciwy, protestant); Mikołaj Nowaczek [Mikołaj Nowaczko] (Uczciwy, pozwany); "
            "Augustyn Nowaczek [Augustyn Nowaczkiewicz?] (Uczciwy, zięć/syn Mikołaja); "
            "Bartosz Laskowski (Uczciwy, protestant); Andrzej Rymarcik [Andrzej Rymarczyk] (Uczciwy, wójt z Facieji?, pozwany); "
            "Maciej Fruga (Uczciwy, manifestant); Grzegorz Kępa (Uczciwy, pozwany); Tomasz Kępa (Uczciwy, pozwany)"
        ),
        "kategoria": "Protestacje o zniewagę i pobicie / Manifestacja",
        "opis_sprawy": (
            "Trzy wpisy z listopada/grudnia 1741 r.: 1) protestacja z poniedziałku przed św. Andrzejem 1741 r. Stanisława Kilijanka przeciw Mikołajowi Nowaczkowi o publiczne wyzwanie od złodzieja na gospodzie oraz przeciw Augustynowi Nowaczkowi o podrapanie twarzy i wyrywanie włosów; "
            "2) protestacja z poniedziałku przed św. Tomaszem Apostołem 1741 r. Bartosza Laskowskiego przeciw Andrzejowi Rymarcikowi wójtowi z Facieji [?] o zdjęcie koła od woza na drodze i uderzenie w pysk; "
            "3) początek manifestacji z wtorku przed św. Tomaszem Apostołem 1741 r. Macieja Frugi przeciw Grzegorzowi i Tomaszowi Kępom (dokończenie na pag. 108v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "108.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Andreae Apostoli pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Kilianek solennie się protestował przeciw Uczciwemu Mikołajowi Nowaczkowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi publice zadał na gospodzie 'żeś złodziey' y wołał na głos wielki kilkadziesiąt razy 'żeś złodziey złodziey' do którey sprawy wmięszał się Uczciwy Augustyn Nowaczek za oycem żony swoiey Mikołajem Nowaczkiem tenże Mikołay Nowaczek twarz podrapał głowę z włosa wyszarpał o co świadectwo maią.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Thomae Apostoli pxa Anno Dni 1741\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Bartosz Laskowski solennie się protestował przeciw Uczciwemu Jędrzejowi Rymarcikowi wójtowi z Faciey [?] iż rozkazawszy protestantowi w drodze jako to do miasta jadącego odjął mu koło od woza a zamiast koła dał w pysk protestantowi bez żadney okazyi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Sancti Thomae Apostoli pxa Anno Dni 1741\n"
            "Przed Urzędem y Ławnikami przysięgłemi krasnickiemi stanąwszy personaliter Uczciwy Maciey Fruga solennie się manifestował przeciw Uczciwym Grzegorzowi y Tomaszowi Kępom że manifestant dawszy pozew na oświadczenie sądu y prawa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "221",
        "pagina": "pag. 108v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Maciej Fruga (Uczciwy, aktor); Grzegorz Kępa (Uczciwy, pozwany); Tomasz Kępa (Uczciwy, pozwany); "
            "Bartosz Laskowski (Uczciwy, aktor); Andrzej Rymarcik (Uczciwy, pozwany); "
            "Bejla córka Zachmana (Niewierna, wierzycielka); Dłużniczka (niepodpisana, zapis na pszczołach)"
        ),
        "kategoria": "Dekrety o pobicie / Skrypt dłużny (1742)",
        "opis_sprawy": (
            "Cztery wpisy z przełomu 1741/1742 r.: 1) dokończenie manifestacji Macieja Frugi przeciw Kępom; "
            "2) dekret w sprawie Bartosza Laskowskiego przeciw Andrzejowi Rymarcikowi o uderzenie w pysk (kara po 1 grzywnie dla aktora i sądu, przeprosiny oraz dzień więzienia dla Laskowskiego); "
            "3) dekret w sprawie Macieja Frugi przeciw braciom Tomaszowi i Grzegorzowi Kępom o bójkę w winiarni (Tomasz ma dać 2 grzywny, Grzegorz 1 grzywnę aktorowi, po 1 grzywnie sądowi, dzień więzienia i przeprosiny); "
            "4) skrypt dłużny z 5 stycznia 1742 r. na rzecz Niewiernej Bejli córki Zachmana na sumę 25 zł zabezpieczoną na pszczołach (bez podpisu dłużniczki)."
        ),
        "kwoty_i_podatki": "1 grzywna + 1 grzywna (Rymarcik); 2 grzywny + 1 grzywna + po 1 grzywnie (Kępowie); 25 zł (dług wobec Bejli Zachmanówny)",
        "transkrypcja": (
            "108v\n"
            "...ale przeciw prawa nie chciał się stawić o co powtórnie manifestant się manifestował.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Bartoszem Laskowskim Aktorem a Pozwanym Uczciwym Andrzejem Rymarcikiem o pobicie Bartosza Laskowskiego co dał Andrzej Rymarcik bez dania racyi Sąd sprawy wyrozumiawszy nakazuie aby dał Andrzej Rymarcik Bartoszowi Laskowskiemu grzywnę iednę, sądowi iednę y deprekacyą aby uczynił, Bartoszowi Laskowskiemu y więzienia dzień siedzieć za uczynienie kłótni którego nie wynidzie póki nie uspokoi.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Macieiem Frugą Aktorem a Pozwanymi braćmi Tomaszem y Grzegorzem Kępami ato ratione potłuczenia między niemi iakie się w winiarni działo, Sąd sprawy wyrozumiawszy nakazuie aby Tomasz Kępa dał grzywien dwie, Grzegorz Kępa grzywnę iednę Aktorowi, sądowi za nieposłuszeństwo że za pozwem zaraz nie stanęli obadwa Tomasz y Grzegorz po grzywnie iedney y więzienia dzień ieden y deprekacyą aby uczynili w sądzie uczynili Aktorowi.\n"
            "Niżey na podpisie wyrażona zeznaię tym Skryptem moim iż prawdziwie żem się porachowała z Niewierną Beylą córką Zachmana którey zostałam winna złotych dwadzieścia pięć przyznanych ode mnie, którey Beyli pomienioney deklaruię oddać bez żadney kłótni y prawnych terminów, a inquantum bym nie przyszła do tego abym iey nie mogła uspokoić zapisuię się na mey chudobie którą mam y mieć będę na potym to iest na Pszczołach. Działo się d. 5 Janua 1742 Roku."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "222",
        "pagina": "pag. 109",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Maciej Latoszowicz (Uczciwy, nabywca); Benedykt Serszatkowski [Sierszatkowski?] (Sławetny, sprzedający); "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, ławnik); Jan Latoszowicz (Sławetny, ławnik); "
            "Mikołaj Grzymek (Sławetny, ławnik); Jan Morel (Sławetny, ławnik); Szymon Marszałek (Sławetny, ławnik); "
            "Michał Biegaj (Sławetny, p. ławnik na miejscu pisarskim); Andrzej Turczał (sługa miejski); "
            "Błażej Furman (Uczciwy); Marcin Laskowicz [Marcin Łapka?] (Uczciwy); Berek Chaik [Berek Chaimko?] (Żyd); "
            "Jurkowa Wilkowa (Uczciwa); Michał Latoszowicz (Uczciwy); "
            "Jan Turczał (obdukujący); Wojtek Turczał [Wojciech Turczał] (brat Jana, obwiniony o pobicie)"
        ),
        "kategoria": "Intromisja / Taksy zastawionych kożuchów / Obdukcja",
        "opis_sprawy": (
            "Cztery wpisy ze stycznia–lutego 1742 r.: 1) intromisja z wtorku po Trzech Królach 1742 r. Macieja Latoszowicza na chałupę Raniątkę kupioną od Sławetnego Benedykta Serszatkowskiego za 100 zł (świadkowie ławnicy: Adam Pefsoniak, Jan Latoszowicz, Mikołaj Grzymek, Jan Morel, Szymon Marszałek, Michał Biegaj i sługa miejski Andrzej Turczał); "
            "2) taksa z piątku po niedzieli Invocavit 1742 r. kożucha Błażeja Furmana (6 zł) i Marcina Laskowicza [Łapki?] (8 zł) zastawionych u Żyda Berka Chaika; "
            "3) taksa kożucha Jurkowej Wilkowej zastawionego u Michała Latoszowicza (4 zł); "
            "4) obdukcja Jana Turczała pobitego przez brata Wojtka Turczała."
        ),
        "kwoty_i_podatki": "100 zł (kupno chałupy Raniątki); 6 zł, 8 zł, 4 zł (taksy kożuchów)",
        "transkrypcja": (
            "109.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasnicij Feria Tertia post Festum SS Trium Regum pxa 1742 Anno\n"
            "Intromissya Macieia Latoszowicza na Chałupę Raniątkę nazwaną od Sławetnego Benedykta Serszatkowskiego kupioney za sumę złotych sto przy którey intromisyey byli Sławetni świadkowie: Adam Pefsoniak, Jan Latoszowicz, Mikołay Grzymek, Jan Morel Ławnicy, Szymon Marszałek, Michał Biegay p. Ławnik na mieyscu pisarskim która chałupa w obecności Andrzeja Turczała sługi mieyskiego przez rózgę została oddana.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Feria 6 post Dominicam Invocavit 1742\n"
            "Taxa kożucha Błażeia Furmana który kożuch otaksowany zło 6 tenże drugi kożuch Marcina Laskowicza [Łapki?] otaksowany zło 8 że kozuszy u Żyda Berka Chaika że ze zastawu tego nie odebrali.\n"
            "Sub Eodem Actu\n"
            "Taxa kożucha Jurkowey Wilkowey która zastawiła u Michała Latoszowicza ten kożuch otaksowany zło 4.\n"
            "Sub Eodem Actu\n"
            "Obdukcyia Jana Turczała który pokazał takowe rany na piersi po obudwu stronach szyi i ucha opuchła ręka lewa sina y napuchła któremu pobiciu daie winę bratu swemu Woytkowi Turczałowi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "223",
        "pagina": "pag. 109v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Mikołaj Biegaj (Uczciwy, aktor / opiekun); Jakub Troyczak (Uczciwy, aktor); "
            "Marcinowa Kozina (Uczciwa, pozwana); Wojciechowa Grzynczyna (Uczciwa, pozwana); "
            "Anna Troyczakowa (nieboszczka); Bartłomiej Troyczak (nieboszczyk); Katarzyna (wierzycielka); Walenty (mąż Katarzyny); "
            "Tyrawski; Szymon Marszałek (Sławetny, opiekun); Wojciech Troyczak (Uczciwy, pozwany); Józef Troyczak (Uczciwy, brat Wojciecha); "
            "Jakub Zysko (nieboszczyk); Agnieszka z d. Troyczakówna (nieboszczka, żona Jakuba Zyśka)"
        ),
        "kategoria": "Dekret opiekuńczy i spadkowy / Manifestacja opiekunów",
        "opis_sprawy": (
            "Dwa wpisy z środy przed Nawróceniem św. Pawła 1742 r.: 1) dekret w sprawie Mikołaja Biegaja i Jakuba Troyczaka przeciw Marcinowej Kozinie i Wojciechowowej Grzynczynie o krowę po zmarłej Annie Troyczakowej (długi Bartłomieja i Anny Troyczaków wobec Katarzyny i Walentego — 20 zł na pustki u Tyrawskiego i 5 ćwierci żyta) — sąd uznaje prawa ciotki dzieci i nakazuje Jakubowi Troyczakowi nie ruszać krowy oraz opiekować się starszą dziewczyną; "
            "2) początek manifestacji opiekunów Szymona Marszałka i Mikołaja Biegaja oraz Józefa Troyczaka przeciw Wojciechowi Troyczakowi w sprawie sukcesji po zmarłym Jakubie Zyśku i Agnieszce z Troyczaków (dokończenie na pag. 110)."
        ),
        "kwoty_i_podatki": "20 zł (dług na pustki u Tyrawskiego), 5 ćwierci żyta",
        "transkrypcja": (
            "109v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Conversionis Sancti Pauli proxima 1742 Anno\n"
            "W sprawie między Uczciwemi Mikołaiem Biegaiem y Jakubem Troyczakiem Aktorami a Pozwanemi Uczciwemi Marcinową Koziną y Woyciechowową Grzynczyną ato ratione krowy która się została była po nieboszczce Annie Troyczakowey po którey się zostało dzieci dwoie y tę krowę pomienione Kozina y Grzynczyna przedały na pogrzeb matki swoiey maiąc dług y inne pretensye do nieboszczyka Bartłomieia Troyczaka y Anny siostry swey który to dług takowy iest Wilczyńskiemu nieboszczykowi oddała Katarzyna z mężem swym Walentym zł 20 temu samemu pożyczyła na kupienie pustek u Tyrawskiego złotych 20, temuż Bartoszowi Troyczakowi nieboszczykowi dała na nasienie pięć ćwierci żyta okrom inszego zboża co pożyczała a nie odbierała. Sąd między stronami sprawy wyrozumiawszy ponieważ pozwane a osobliwie Woyciechowa Grzynczyna pokazała pretensye więcey iak krowa warta była więc te pretensye przyznaje z tey racyi że iest ciotka tym dzieciom, Jakubowi Troyczakowi Sąd nakazuie aby krowy nie ruszał a dziewczynę starszą y to przy sobie ma na zasiewiec na nią aby ią dochował u siebie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetni Szymon Marszałek, Mikołay Biegay y Uczciwy Józef Troyczak solennie się manifestowali przeciw Uczciwemu Woyciechowi Troyczakowi iż gdy upraszoni w domu nieboszczyka Jakuba Zyśka y Agnieszki de gente Troyczakowny małżonki iego będąc przy śmierci obrali za Opiekunów iako iest testamentem zapisano, po śmierci zaś tych nieboszczyków iako według testamentu siedząc na sukcesyi pomieniony..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "224",
        "pagina": "pag. 110",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Szymon Marszałek (Sławetny, opiekun); Mikołaj Biegaj (Sławetny, opiekun); "
            "Wojciech Troyczak (Uczciwy, starszy brat); Józef Troyczak (Uczciwy, młodszy brat); "
            "Jakub Zysko (nieboszczyk); Agnieszka z d. Troyczakówna (nieboszczka); Pan Wójt"
        ),
        "kategoria": "Manifestacja opiekunów / Dekret kompromisowy (bracia Troyczakowie)",
        "opis_sprawy": (
            "Dwa wpisy ze stycznia 1742 r.: 1) dokończenie manifestacji opiekunów (Szymon Marszałek, Mikołaj Biegaj) i Józefa Troyczaka przeciw Wojciechowi Troyczakowi, który zagarnął gospodarstwo po Zyśkach, zbił brata Józefa cepami i odrzucił korzystny kompromis 5 mężów (w którym Józef ustąpił mu krowę za 37 zł, klacz za 31 zł, woły za 45 zł, parę wieprzów za 36 zł oraz odzież i zboże), a na koniec groził śmiercią opiekunom i arbitrom; "
            "2) początek dekretu w sprawie opiekunów i braci Troyczaków (dokończenie na pag. 110v)."
        ),
        "kwoty_i_podatki": "37 zł (krowa), 31 zł (klacz), 45 zł (woły), 36 zł (wieprze), 1 korzec prosa, 8 kop pszenicy ozimej",
        "transkrypcja": (
            "110.\n"
            "...Woyciech Troyczak z Józefem bratem swym dobrowolnie nie chciał się pogodzić y pomierkować sukcesyi pozostałey po nieboszczykach Zyskach małżonkach, ale Woyciech Troyczak iako brat starszy wszystko gospodarstwo pod swoię opiekę wziąwszy nic a nic nie chciał dać dobrowolnie Józefowi bratu swemu młodszemu y owszem go zbił cepami, więc uciekł się do sądu Józef Troyczak y żalił się na brata swego że mnie wniwecz obraca y od sukcesyi odgania, któremu Sław: Pan Wójt nakazał ażeby sobie ludzi wiadomych wzięli y tę sukcesyą aby ich podzieliło na tym kompromisie było mężów pięciu, widząc ci mężowie chcąc ukontentować obiedwie strony a naybardziey Woyciecha Troyczaka w uporze iego, pomieniony Józef Troyczak przy tychże mężach supersedował mu dla lepszey zgody y miłości braterskiey to iest krowę którą przedał za zło 37, potym klacz za złotych 31, woły za zło 45, wieprzów parę za zło 36, tę wszystką pretensyą darował, do tego także y sukcesyą która się została po nieboszcze ciotce ich także chust chodzonych nie wnosił iako to kożucha, sukni y burki, prosa korzec 1, pszenice ozimey kop na niwie ośm zostało, do tych wszystkich pretensyi wracam się aby kalkulacyą gdzie co podział w sądzie gdzie się będzie należało pokazał, ieszcze mnie obiecuie życie odebrać iako w urzędzie z temi słowy odezwał się y powtóre się manifestowali pomienieni mężowie że im zadał przy urzędzie żeście przekorumpowani y samych się na to obrali co to nie tylko manifestantom zadał ale y tym którzy na tym kompromisie byli.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnemi Szymonem Marszałkiem y Mikołaiem Biegaiem Opiekunami Uczciwych Woyciecha y Józefa Troyczaków braci rodzonych, iako są uproszeni od nieboszczyka Jakuba Zyśka y Agnieszki de gente Troyczakowny małżonki iego za Opiekunów y w testamencie zapisani którzy opiekunowie widząc zamiast braterskiey miłości rzewną złość..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "225",
        "pagina": "pag. 110v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy, apelujący); Józef Troyczak (Uczciwy); Szymon Marszałek (Sławetny, opiekun); "
            "Mikołaj Biegaj (Sławetny, opiekun); "
            "Lejbuś Boruchowicz [Leybuś] (Starozakonny, manifestant); Żona Lejbusia Boruchowicza (manifestantka); "
            "Grzegorz Kępka [Grzegorz Kępa?] (Uczciwy, winiarz, pozwany); "
            "Tomasz Rachoń (Uczciwy, świadek); Pani Kunicka (świadek); Maciej Fruga (Uczciwy, świadek)"
        ),
        "kategoria": "Dekret z apelacją do Trybunału Zamoyskiego / Manifestacja o pobicie w winiarni",
        "opis_sprawy": (
            "Dwa wpisy z początku 1742 r.: 1) dokończenie dekretu w sprawie sukcesji braci Troyczaków — sąd zatwierdza podział ruchomości i nieruchomości dokonany przez kompromis 3 mężów i odsyła sprawę z apelacji Wojciecha Troyczaka do Najwyższych Sądów Miast Państwa Trybunału Zamoyskiego; "
            "2) manifestacja z wigilii Oczyszczenia NMP 1742 r. Starozakonnego Lejbusia Boruchowicza z żoną przeciw Uczciwemu Grzegorzowi Kępce winiarzowi o uderzenie jej łopatą w głowę (aż się łopata na dwoje rozłupała i podbiła lewe oko) podczas mierzenia słodu piwnego w winiarni oraz o wcześniejsze pozostawienie samej dziewczyny w winiarni z gorzałką, co groziło pożarem (świadkowie: Tomasz Rachoń, Pani Kunicka, Maciej Fruga)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "110v\n"
            "...którą Woyciech Troyczak nad swym bratem czyni więc przybrawszy do siebie mężów trzech z któremi zasiadłszy na kompromis tychże pomienionych Troyczaków pozostałą sukcesyą tak w ruchomiźnie iako y nieruchomości podział uczynili, który to podział Józef brat młodszy kontentował się a Woyciech brat starszy w żadnym punkcie nie kontentuie się ieszcze odgraża tak pomienionym Opiekunom y tym którzy na tym kompromisie byli tudzież y bratu iako Manifest świadczy. Więc stosując się do tego kompromisu y tych którzy na nim zasiadali nie mogę go inaczey reformować gdyż należycie uczyniony iest podział między niemi, za czym odsyła ich z tymże kompromisem do Naywyższych Sądów Miast Państwa Trybunału Zamoyskiego.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi in Vigilia Purificationis Beatae Mariae Virginis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Leybuś Boruchowicz z małżonką swoią solennie się manifestował przeciw Uczciwemu Grzegorzowi Kępce [Kępie?] Winiarzowi iż przyszła manifestantka do swey winiarni słodu mierzyć piwnego na miarce y niedosypywał iey, co mówiła pomieniony winiarz y rzekła do niego 'Grzesiu czemu nie odbierasz gorą a słodu nie oddaiesz', za tę gorę y zaraz za tym słowem uderzył ią łopatą w głowę aż się na dwoie rozłupała łopata od którego uderzenia oko lewe w koło napuchło y zsiniało aż z tyłu razem uciekła gdyby była tam nie uciekła to by mnie był więcey bił, po chwili przyjechał sam manifestant do winiarni y rzekł do winiarza 'za coś ty moią żonę pobił' a on odpowiedział mu że 'idź mi bo ty więcey weźmiesz' na co świadectwo ma Tomasza Rachonia, powtóre tenże manifestant manifestował się że w przeszłym dniu ledwo w winiarni nie zapalił nabiwszy gorzałkę a sam poszedł na wesele a tylko dziewczynę zostawił w winiarni tenże manifestant powiedział że się gorzałka była zajęła na co ma także świadectwo Panią Kunicką y Macieia Frugę."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part8 + records_part9
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part9.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
