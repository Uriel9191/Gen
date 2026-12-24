import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part12.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 276,
        "pagina": "fol. 135v",
        "data_rok": "1760 (3 VI)",
        "osoby_i_podmioty": "Matyasz Łysak (Manifestant); Teresa Łysakowa (Wdowa, pozwana); Franciszek Barankiewicz (Sławetny ławnik, wnioskodawca wizji); Wojciech Wiatrek (Uczciwy sprawca szkody); Wojciech Trujczak [Wojciech Truyczak] (Uczciwy manifestant); Wojciech Pałka (Uczciwy pozwany); Jakub Bielecki (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Manifestacja / Wizja szkody / Manifestacja",
        "opis_sprawy": "Dokończenie manifestacji Matyasza Łysaka przeciw Teresie Łysakowej wdowie o bezpodstawny areszt własnego ogródka. Poniżej wizja na sznurze na Rokicinie ławnika Franciszka Barankiewicza (łąka za nowym płotem od drogi wyżnickiej wypasiona przez Wojciecha Wiatrka). Poniżej początek manifestacji Wojciecha Trujczaka przeciw Wojciechowi Pałce i Jakubowi Bieleckiemu (ciąg dalszy na fol. 136r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 135v]\n"
            "...wdowy macochy swoiey ktora nie winnie Manifestanta do kosztow prawnych przyprowadziła gdyż przudy areszt na ogrodek położyła, y potyż porwała, a ten ogrodek Manifestanta iest własny, jako y zapisy same świadczą w ktorey materyi Manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Wizyia wyprowadzona przez Sławet[nego] Franciszka Barankiewicza Ł[awnika] K[raśnickiego] do sznuru swego własnego na Rokicinie leżącego do szkody swoiey, ktorą uczynił niży opisany, ktorey szkody wizyia z Urzędu uznała, jako za płotem nowym wypasiona łąka na scieży od drogi wyżnickiey, ktorey szkody winowatym uczciwy Woyciech Wiatrek M[ieszczanin] K[raśnicki].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Woyciech Truyczak solenie y iak naysole[mniey] manifestował się y protestował przeciw uczciwych Woyciecha Pałki y Jakuba Bieleckiego Przed[mieszczan] Kraśn[ickich] którzy zapomniawszy Miłości Pana Boga y miłości..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 277,
        "pagina": "fol. 136r",
        "data_rok": "1760 (6 VI)",
        "osoby_i_podmioty": "Wojciech Trujczak [Wojciech Truyczak] (Manifestant); Jan Lonart (Uczciwy przedmieszczanin kraśnicki, aresztujący/aktor); Tomasz Pawka (Uczciwy pozwany)",
        "kategoria": "Manifestacja / Areszt / Sprawa o kopanie",
        "opis_sprawy": "Dokończenie manifestacji Wojciecha Trujczaka przeciw Pałce i Bieleckiemu o niestawiennictwo w sprawie pobicia żony. Poniżej areszt Jana Lonarta przeciw Tomaszowi Pawce za oranie kopaniny na Liśniku bez zgody magistratu. Poniżej wpis z piątku w oktawie Bożego Ciała (6 VI 1760 r.): początek sprawy Jana Lonarta przeciw Tomaszowi Pawce o wykopanie pniaków (ciąg dalszy na fol. 136v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 136r]\n"
            "...tości Bliźniego tudziesz na Prawo ktore wielkiemi iest zaostrzone karami nie stanęli za pozwem danym od Manifestanta do Prawa y lekce sobie ważyli, y prawem wzgardzili y nie posłuszni byli Prawu w ktorey materyi Manifestant maiąc koszt prawny y krzywdę żony swoiey pobitey iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Areszt uczyniony od uczciwego Jana Lonarta P[rzedmieszczanina] K[raśnickiego], ktory przyszedłszy do Urzędu naszego uprosił sobie ażeby kopanina na Liśniku ktorą orał bez dozwolenia Magistratu całego, a że ten grunt nie iest w possessyi tegoż tylko sobie wyży wyrażony Jan wykopał przyięty do akt naszych do dalszego rozsądku Prawa.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta Infra Octavam Corporis Xsty 1760 Anno.\n"
            "W sprawie przez uczciwego Jana Lonarta P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Tomasza Pawki z drugiey, a to racyione kopaniny o ktorą aktor upomina się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 278,
        "pagina": "fol. 136v",
        "data_rok": "1760 (6 VI)",
        "osoby_i_podmioty": "Jan Lonart (Aktor); Tomasz Pawka (Pozwany); Franciszek Barankiewicz (Sławetny ławnik kraśnicki, aktor); Wojciech Wilk (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Dylacja / Sprawa o wypasienie łąki",
        "opis_sprawy": "Dokończenie dylacji w sprawie Jana Lonarta z Tomaszem Pawką (pozwany zaprzecza, twierdząc że to on wycinał drzewa na swoim; wyznaczona wizja sądowa na poniedziałek). Poniżej początek sprawy ławnika Franciszka Barankiewicza przeciw mieszczaninowi Wojciechowi Wilkowi o wypasienie łąki Morelowskiej (ciąg dalszy na fol. 137r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 136v]\n"
            "...upomina się y skarżył się żem ja wykopał kilkanaście pniakow, a pozwany exkurował się żem ja przudy powycinał drzewa y podlaszyłem, y do tego kopał temu. Więc Sąd nasz uważywszy między stronami kontrowersyie nakazuie Dylacyią do poniedziałku następuiącego, a to z tey racyi ażeby pozwany wizyię urzędną wyprowadził na ktorym mieyscu powycinał drzewa y zaczął kopaninę, także y aktor przy tym powinien być, y do tego świadectwo pozwany wyprowadzić powinien, a dopiero po tym sądowa nastąpi exekucyia, takżeż obie strony bez pozwu stawać powinni.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sławet[nego] Franciszka Barankiewicza Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Woyciecha Wilka M[ieszczanina] K[raśnickiego] z drugiey, a to racyione wypasienia Łąki nazwaney..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 279,
        "pagina": "fol. 137r",
        "data_rok": "1760 (6 VI)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Ławnik, aktor); Wojciech Wilk (Pozwany); Tomasz Pawka (Uczciwy przedmieszczanin kraśnicki, wnioskodawca kondescensji); Jan Lonart (Przedmieszczanin kraśnicki, strona)",
        "kategoria": "Dekret za wypasienie łąki / Kondescensja",
        "opis_sprawy": "Dekret w sprawie ławnika Franciszka Barankiewicza przeciw Wojciechowi Wilkowi o wypasienie łąki Morelowskiej (pozwany ma zapłacić 3 grzywny sądowi per medium i iść na więzienie dobrowolne; parobek z synem nocowali z końmi). Poniżej początek kondescensji wyprowadzonej przez Tomasza Pawkę w sprawie kopaniny Jana Lonarta (ciąg dalszy na fol. 137v).",
        "kwoty_i_podatki": "3 grzywny (Sądowi per medium)",
        "transkrypcja": (
            "[fol. 137r]\n"
            "...Morelowskiey, jako y wizya Urzędna świadczy jako iest wypasiona y szkoda duża. Sąd nasz skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za wypasienie trawy y szkody długiey ma dać aktorowi za prawne koszta, tudziesz za wypasienie łąki grzywien 3 Sądowi per medium, lubo by aktorowi należało by dać więcey grzywien tylko parobek aktora jakże na tey łące nocował z końmi, salve zaś zostawiwszy się pozwanemu do tych którzy z synem jego nocowali, po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie, y puty siedzieć będzie pokiey strony y Sądu nie uspokoi, obie strony kontentowały się Dekretem.\n"
            "Sub eodem actu\n"
            "Kondescensyia wyprowadzona przez uczciwego Tomasza Pawki Przed[mieszczanina] Kraśn[ickiego], ktory był pozwany od uczciwego Jana Lonarta Przed[mieszczanina] Kraśn[ickiego] racyione Juryskopaniny, w ktorym Dekret stanął Dylacyonis ażeby na tę kondescensyią z Urzędu Woytowskiego byli naznaczeni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 280,
        "pagina": "fol. 137v",
        "data_rok": "1760 (9 VI)",
        "osoby_i_podmioty": "Antoni Pilaszkiewicz (Sławetny ławnik); Szymon Pniewowski (Sławetny ławnik); Franciszek Barankiewicz (Sławetny ławnik); Adam Radła (Sławetny ławnik); Jan Lonart (Kopiący pniaki); Piotr Gołębiowski [Piotr Gołembiewski] (Sławetny wtóry cechmistrz krawiecki, poszkodowany)",
        "kategoria": "Kondescensja / Obdukcja pobicia",
        "opis_sprawy": "Dokończenie kondescensji z udziałem ławników Antoniego Pilaszkiewicza, Szymona Pniewowskiego, Franciszka Barankiewicza i Adama Radły (ustalono, że Jan Lonart wykopał pniaki z obu końców wzdłuż na 16 łokci, do czego sam się przyznał — 13 kopek jarasu). Poniżej wpis z poniedziałku w oktawie Bożego Ciała (9 VI 1760 r.): początek obdukcji sławetnego Piotra Gołębiowskiego wtórego cechmistrza krawieckiego (ciąg dalszy na fol. 138r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 137v]\n"
            "...censyą naznaczeni Sław[etni] Mężowie Antoni Pilaszkiewicz, Szymon Pniewowski, Franciszek Barankiewicz, Adam Radła Ławn[icy] uznali jako Jan Lonart przed jego porębą y za jego porębą wykopał, jak z tego końca, tak z tego końca wzdłuż łokci 16, a wszerz ćwiercią za tąże miedzą Jan Lonart zaczął kopać y my przyznajemy, ponieważ y inni ludzie rąbali, y sam Jan Lonart przyznał kupek 13 jarasu.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda Infra Octavam Corporis Christi 1760 Anno.\n"
            "Obdukcyia sławet[nego] Piotra Gołembiewskiego kunsztu krawieckiego wtorego Cechmistrza M[ieszczanina] K[raśnickiego], ktory przyszedłszy do Urzędu naszego z wielkim żalem prezentował rany swoie krwawe sinie y zapuchłe, naprzod nad nosem między brwiami zdrap krwawy wzdłuż na dwa członki, na prawey stronie na jagodzie zdrap krwawy mały napuchły, na uchu lewym zdrap krwa-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 281,
        "pagina": "fol. 138r",
        "data_rok": "1760 (9 VI)",
        "osoby_i_podmioty": "Piotr Gołębiowski [Piotr Gołembiewski] (Cechmistrz krawiecki, poszkodowany); Andrzej Rzatkowski (Uczciwy szafarz miejski, obwiniony); Maciej Łysak [Maciey Łysak] (Uczciwy przedmieszczanin kraśnicki, zbywca, podpis krzyżykiem); Marianna Łysakowa [Marianna de giente Strachosianka] (Małżonka Macieja, podpis krzyżykiem); Jan Kobiałka (Uczciwy nabywca); Regina Kobiałkowa (Małżonka Jana, nabywczyni); Teresa Łysakowa (Wdowa)",
        "kategoria": "Obdukcja pobicia / Sprzedaż ogródka",
        "opis_sprawy": "Dokończenie obdukcji Piotra Gołębiowskiego (opuchnięte lewe ucho, wytargane włosy z głowy, wyzwiska i pogróżki ze strony szafarza miejskiego Andrzeja Rzatkowskiego). Poniżej sprzedaż wieczysta ogródka pod Zamczyskiem nad skami przez Macieja Łysaka (+) i jego żonę Mariannę ze Strachosiów (+) dla Jana Kobiałki i jego żony Reginy (z wyłączeniem pretensji Teresy Łysakowej wdowy).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 138r]\n"
            "...wy wszerz y wzdłuż na puł cala, ucho całe spuchłe, za głowę y włosy targany, jako y same włosy świadczą, y tym się nie kontentuiąc niży podpisany wołał ty włuku chawogio kanalią, nie powinieneś przy mnie stać, y do tego odpowiadał że albo worek, albo plachtę na kości swoie nagotuy, gdyż ja ci nie mogę dać rady moji krewni ciebie utrzymają. Winę daie uczciwemu Andrzejowi Rzatkowskiemu Szafarzowi Mieyskiemu.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Maciey Łysak y z małżonką swoją Marianną de giente Strachosianką Przed[mieszczanie] Kraśni[ccy] zeznali jako ogrodek swoy własny pod Zamczyskiem leżący nad skami przedali wiecznemi czasy uczciwemu Janowi Kobiałce y małżonce jego na imię Reginie y sukcessorom jego, jako na potym z domu Łysakow tak Macieia Łysaka jako y Teresy Łysakowey dzieci interessować się nie powinni, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdzaią:\n"
            "Maciey Łysak (+)\n"
            "Marianna Łysakowa (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 282,
        "pagina": "fol. 138v",
        "data_rok": "1760 (9 VI)",
        "osoby_i_podmioty": "Jan Kobiałka (Uczciwy nabywca); Grzegorz Jardzik (Uczciwy sąsiad miedzy); Grzegorz Zdybł (Uczciwy sąsiad miedzy); Maciej Łysak (Zbywca); Łukasz Knieszowski [Łukasz Trzeszkowski?] (Sławetny rajca); Jan Szubertowski (Ławnik); Franciszek Barankiewicz (Ławnik); Adam Radła (Ławnik); Michał Krzywicki [Michał Ignacy Krzywicki] (Szlachetnie urodzony wójt kraśnicki, nabywca); Antoni Tokarz (Sławetny z Piasków, zbywca)",
        "kategoria": "Intromisja ogródka / Nadanie gruntu pod chałupę",
        "opis_sprawy": "Intromisja Jana Kobiałki do ogródka pod Zamczyskiem kupionego od Macieja Łysaka i jego żony za 32 zł (między Grzegorzem Jardzikiem, Grzegorzem Zdybłem a drogą dla bydła), wraz z nadaniem kawałka gruntu pod chałupę (30 × 12/3 łokci) przy rajcy Łukaszu Knieszowskim oraz ławnikach Janie Szubertowskim, Franciszku Barankiewiczu i Adamie Radle. Poniżej intromisja wójta Michała Ignacego Krzywickiego do ogródka kupionego od Antoniego Tokarza za 36 zł (ciąg dalszy na fol. 139r).",
        "kwoty_i_podatki": "32 złt (ogródek Kobiałki); 36 złt (ogródek wójta)",
        "transkrypcja": (
            "[fol. 138v]\n"
            "Sub eodem actu.\n"
            "Intromissya wyprowadzona przez uczciwego Jana Kobiałki ktory wyprowadził Intromissyą na ogrodek leżący pod Zamczyskiem między miedzami z iedney strony uczciwego Grzegorza Jardzika, z drugiey strony Grzegorza Zdybła y drogą między temi miedzami dla bydła, kupił u uczciwego Macieia Łysaka y żony jego za sumę złot Pol[skich] 32 z kosztami, na tey Intromissyi byli Sław[etni] Łukasz Knieszowski Rayca, Jan Szubertowski, Franciszek Barankiewicz, Adam Radła Ł[awnicy] K[raśniccy].\n"
            "Sub eodem actu\n"
            "Przy tey Intromissyi nadany kawałek od Urzędu obopulnego przy tymże ogródku wyży wyrażonemu Janowi Kobiałce na chałupę ktorego kawałka wzdłuż łokci 30, wszerz na iednym końcu od głowy łokci 12, na drugim końcu łokci 3.\n"
            "Sub eodem actu\n"
            "Intromissyia wyprowadzona przez Szlachetnie Urodzonego Michała Ignacego Krzywickiego Woyta Miasta Kraś[nika], ktory kupił ogródek pod Zamczyskiem od Sław[etnego] Antoniego Tokarza z Piaskow za złot 36 z kosztami, między miedzami z iedney strony uczciwey Ada-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 283,
        "pagina": "fol. 139r",
        "data_rok": "1760 (9 VI)",
        "osoby_i_podmioty": "Adamowa Tokarowa (Uczciwa wdowa, sąsiadka miedzy); Franciszek Oćka [Franciszek Ożga?] (Uczciwy sąsiad miedzy); Lejbuś [Leybek] (Starozakonny obywatel kraśnicki, aktor); Mikołaj (Parobek Jana Szubertowskiego, pozwany); Jan Szubertowski (Sławetny ławnik)",
        "kategoria": "Intromisja ogródka / Sprawa o skaleczenie konia",
        "opis_sprawy": "Dokończenie intromisji wójta Michała Ignacego Krzywickiego (między Adamową Tokarową wdową a Franciszkiem Oćką). Poniżej sprawa starozakonnego Lejbusia przeciw Mikołajowi, parobkowi ławnika Jana Szubertowskiego, o skaleczenie konia kijem (odroczona do środy na przeprowadzenie dowodu ze świadków przez obie strony).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 139r]\n"
            "...Adamowey Tokarowey wdowy, z drugiey strony uczciwego Franciszka Oćki, na tey Intromissyi byli czyż co wyży byli.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Starozakonnego Leybeka obywatela Kraśn[ickiego] z iedney strony, a pozwanego Mikołaia Parobka Sławet[nego] Jana Szubertowskiego Ł[awnika] K[raśnickiego] a to racyione skaleczenia konia, jako się aktor skarżył przed Sądem naszym, y pozwany przyznał się że kiiem uderzył konia aktorowego. Więc wziąwszy sobie na uwagę Sąd nasz nie narażaiąc się do sprawiedliwości daie Dylacyą do środy następuiącey ażeby tak aktor, jako pozwany wyży wyrażony stawili świadkow, to iest na to jako primarią Parobek okaleczył y do tych czas kuleie, a aktor zaś powinien stawić świadkow, a osobliwie powinien się wywieść przez trzech świadkow jako temu koniowi nic nie uczynił y na to sumieniem poprawić. Więc Sąd nasz nakazuie ażeby obie strony stawali bez pozwu a dopiero surowa nastąpi exekucyia Sądowa."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 284,
        "pagina": "fol. 139v",
        "data_rok": "1760 (11 VI)",
        "osoby_i_podmioty": "Wojciech Wiatrek (Uczciwy mieszczanin kraśnicki, aktor); Sebastian Piaskowski [Sobestyan Piaskowski] (Parobek Słomkowskiej wdowy, pozwany); Słomkowska wdowa [Teresa Słomkowska] (Uczciwa); Antoni Lonart (Pozwany); Franciszek Barankiewicz (Sławetny, pan parobka); Parobek Franciszka Barankiewicza (Pozwany)",
        "kategoria": "Dekret o wypasienie łąki Morelowskiej",
        "opis_sprawy": "Wpis ze środy przed św. Antonim Wyznawcą (11 VI 1760 r.): sprawa mieszczanina Wojciecha Wiatrka przeciw parobkowi wdowy Słomkowskiej, Sebastianowi Piaskowskiemu, Antoniemu Lonartowi oraz parobkowi ławnika Franciszka Barankiewicza o wypasienie łąki Morelowskiej kupionej od Barankiewicza (sąd skazuje parobka Słomkowskiej na 2 grzywny sądowi per medium za szkodę i krnąbrność; ciąg dalszy na fol. 140r).",
        "kwoty_i_podatki": "2 grzywny (Sądowi per medium)",
        "transkrypcja": (
            "[fol. 139v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta ante Festum Sancti Antony Confessoris proxima Anno Domini 1760.\n"
            "W sprawie przez uczciwego Woyciecha Wiatrka M[ieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanych uczciwey Słomkowskiey wdowy Parobka, Sobestyana Piaskowskiego, Antoniego Lonarta, Sławet[nego] Franciszka Barankiewicza Parobka z drugiey, a to racyione wypasienia Łąki nazwaney Morelowskiey ktorą kupił Sław[etny] Franciszek Barankiewicz, aktor skarżył się przed Sądem naszym że Parobek Słomkowski pasł z witaniem na łące wyży wyrażoney y wyganiał konie jako świadectwo świadczy wyprowadzone, y do tego aktor powiedział że pozwany Słomkowski Parobek był motorem do pasienia. Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby pozwany Słomkowski Parobek ma dać aktorowi grzywien dwie Sądowi per medium za rozpo-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 285,
        "pagina": "fol. 140r",
        "data_rok": "1760 (14 VI)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Sławetny); Antoni Lonart (Uwolniony); Sebastian Piaskowski (Uwolniony); Matyasz Przyryński [Matyasz Pruszyński?] (Uczciwy mieszczanin kraśnicki, manifestant); Antoni Okoń (Sławetny mistrz szewski, zięć Przyryńskiego, pozwany)",
        "kategoria": "Dekret / Manifestacja zięcia przeciw teściowi",
        "opis_sprawy": "Dokończenie dekretu w sprawie Wojciecha Wiatrka (parobek Słomkowskiej ma dać jeszcze 1 grzywnę sądowi i dzień więzienia; parobek Barankiewicza, Antoni Lonart i Sebastian Piaskowski uwolnieni z braku dowodów). Poniżej wpis z soboty po św. Antonim (14 VI 1760 r.): manifestacja mieszczanina Matyasza Przyryńskiego przeciw swojemu zięciowi, mistrzowi szewskiemu Antoniemu Okoniowi, o pobicie i znieważenie teścia oraz teściowej (ciąg dalszy na fol. 140v).",
        "kwoty_i_podatki": "1 grzywna (Sądowi) + 1 dzień więzienia",
        "transkrypcja": (
            "[fol. 140r]\n"
            "...rządki y za nie posłuszeństwo Prawa ma dać grzywnę Sądowi y więży siedzieć będzie dzień cały, zaś pozwani Sław[etnego] Franciszka Barankiewicza Parobek y Antoni Lonart exypuią się ponieważ aktor y inni szcupowali na uczciwego Sobestyana Piaskowskiego lubo był pozwany Sąd nasz wolny czyni ponieważ na niego żadnego nie było świadectwa, obie strony tym Dekretem kontentowali się.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Die Sabatho post Festum Sancti Antony 1760 Anno.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Matyasz Przyryński [Pruszyński?] M[ieszczanin] K[raśnicki] solenie y jak naysole[mniey] manifestował się y protestował przeciwko Sław[etnego] Antoniego Okonia kunsztu szewskiego Magistra, zięcia Manifestanta, ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego nie respektuiąc na przykazanie Pana Boga Manifestanta Oyca żony swoiey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 286,
        "pagina": "fol. 140v",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Matyasz Przyryński [Matyasz Pruszyński?] (Manifestant); Antoni Okoń (Mistrz szewski, zięć, pozwany); Babka Pawłowa [Pawłowa Babka] (Mieszkanka pod bramą krakowską, poszkodowana)",
        "kategoria": "Manifestacja / Obdukcja pobicia",
        "opis_sprawy": "Dokończenie manifestacji Matyasza Przyryńskiego przeciw Antoniemu Okoniowi (szarpał teściową za barki, uderzył teścia w twarz przy ludziach i lżył go w gospodzie słowami „ty złodzieju...”). Poniżej wpis z poniedziałku przed św. Janem Chrzcicielem (23 VI 1760 r.): początek obdukcji Babki Pawłowej mieszkającej pod bramą krakowską (siniaki i opuchlizna pod lewym okiem; ciąg dalszy na fol. 141r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 140v]\n"
            "...po kilka razy porwawszy za barki trząsał y teściową mówił coś mi dał za wiano, y potym Manifestantowi przy ludziach godnych dał w gębę, y w kilku czasow na gospodzie pewney niegodziwemi lżył słowami mówiąc te słowa: ty złodzieiu chuncie torbiarzu kanalijo hapniku, co po kilka razy te niegodziwe słowa powtarzał, na ktore forstowanie godziwe Manifestant inkwizycyami dowodzić będzie, w ktorey materyi Manifestant maiąc tak wielką krzywdę iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria Secunda ante Festum Sacti Joanis Babtist[ae] proxima 1760 Anno.\n"
            "Obdukcyia Babki Pawłowi ktoro mieszka pod bramą Krakowską ktora przyszedłszy do Urzędu naszego prezentowała rany swoie krwawe zapuchłe y sinie, naprzod na lewey stronie pod okiem raz sini krwią zaszły y zapuchły wszerz na pułtora cala, wzdłuż na..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 287,
        "pagina": "fol. 141r",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Babka Pawłowa [Pawłowa Babka] (Poszkodowana); Antoni Pawłowski (Uczciwy obwiniony); Żona Antoniego Pawłowskiego (Obwiniona); Andrzej Rymarczyk (Uczciwy przedmieszczanin kraśnicki, wnioskodawca wizji); Antoni Suliczyński (Sławetny ławnik kraśnicki); Franciszek Barankiewicz (Sławetny ławnik)",
        "kategoria": "Obdukcja pobicia / Wizja szkody",
        "opis_sprawy": "Dokończenie obdukcji Babki Pawłowej (rany nad okiem, wyrwane włosy z głowy, stłuczone nogi od kolan do kostek i lewy bok od bicia kolanami; wina na Antoniego Pawłowskiego i jego żonę). Poniżej początek wizji wyprowadzonej przez Andrzeja Rymarczyka z ławnikiem Antonim Suliczyńskim o wypasienie łąki od płotu Franciszka Barankiewicza aż do błota (ciąg dalszy na fol. 141v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 141r]\n"
            "...członku jednym, na teyże stronie blisko skroni y nad okiem raz zbity zapuchły sini y krwią zaszły y zachodzi do samey skroni, długość na pułtora członka, szerz na pułtora cala, nad tymże okiem raz krwią zaszły mały na członku małym, nad tymże okiem raz zbity krwią zaszły mały, włosy z głowy powyrwane, nad okiem lewym zdrap krwawy długością na członku małym, pod tymże okiem zdrap krwawy mały, noga lewa od kolana do kostki napuchła y zasiniała, na drugiey stronie noga także spuchła y zasiniała, na lewym boku pod łopatką raz zbity y zapuchły od bicia kolanami y nogami y podkawkami, winę daie uczciwemu Antoniemu Pawłowskiemu y żonie jego.\n"
            "Sub eodem actu\n"
            "Wizyia wyprowadzona przez uczciwego Andrzeia Rymarczyka P[rzedmieszczanina] K[raśnickiego], ktory przyszedłszy do Urzędu naszego uprosił sobie Sławet[nego] Antoniego Suliczyńskiego Ław[nika] K[raśnickiego], ktory uważył szkody jako wypasioney łąki od płotu Sław[etnego] Fran[ciszka] Barankiewicza Ł[awnika] K[raśnickiego] do samego błota, tey szkody uważył na..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 288,
        "pagina": "fol. 141v",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Adamowa Tokarowa (Uczciwa obwiniona o szkodę); Antoni Tokarz (Sławetny dawny, aktor); Joachim Karabasz (Uczciwy przedmieszczanin kraśnicki, contumax); Antoni Suliczyński (Sławetny ławnik kraśnicki); Rozalia Drąsiowa [Rosalia coniugata Adalberti Drys] (Uczciwa żona Wojciecha Drąsia, świadek)",
        "kategoria": "Wizja / Dekret zaoczny / Inkwizycja",
        "opis_sprawy": "Dokończenie wizji Andrzeja Rymarczyka (szkoda oszacowana na cały korzec żyta, wina na Adamową Tokarową). Poniżej dekret zaoczny przeciw Joachimowi Karabaszowi na pozew Antoniego Tokarza (4 grzywny sądowi per medium i więzienie przy ławniku Antonim Suliczyńskim). Poniżej początek inkwizycji ze strony Antoniego Tokarza przeciw Joachimowi Karabaszowi: zeznanie Rozalii żony Wojciecha Drąsia (ciąg dalszy na fol. 142r).",
        "kwoty_i_podatki": "1 korzec żyta (szkoda); 4 grzywny (Sądowi per medium)",
        "transkrypcja": (
            "[fol. 141v]\n"
            "...szeko cały mierny, winę daie tey szkody uczciwey Adamowey Tokarowey.\n"
            "Sub eodem actu\n"
            "Poniewasz Sław[etny] Antoni Tokarz Dawny pozwał uczciwego Joachima Karabasza P[rzedmieszczanina] K[raśnickiego]. Więc za pozwem nie stanął urzędnym y lekce sobie ważył Prawo y przez woźnego odpowiedział że nie stanę. Więc pro inobedientia według Prawa Magdeb[urskiego] Contumax zostaie, y za to Sąd nasz naznacza aktorowi grzywien 4 Sądowi per medium y wieży siedzieć będzie putey pokiey Grzywni nie uspokoi y z siebie kondemnaty z siebie nie zniesie, przy tey kondemna[cie] był Sławet[ny] Antoni Suliczyński Ł[awnik] K[raśnicki].\n"
            "Sub eodem actu\n"
            "Interogatoryia ex Parte Famati Antoni Tokarz Civ[is] Crasn[icensis] Contra Honestum Joachim Karabac anteopida[num] Crasn[icensem].\n"
            "Testis Honesta Rosalia Coniugata Honesti Adalberti Drys anteopid[ani] Cras[nicensis] zeznała sub juramento ante Imaginem Crucifixi jako słyszała te słowa mowiąc od Karabaczowey że nie bywało rewizyi kominow, ale jak ta Bazarowia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 289,
        "pagina": "fol. 142r",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Rozalia Drąsiowa (Świadek); Łukaszowa Petczyna [Łukaszowa Pielczyna?] (Uczciwa); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik kraśnicki, aktor/pozwany); Walenty Jorgiel [Walenty Jordel / Gargiel] (Uczciwy przedmieszczanin kraśnicki, pozwany/manifestant)",
        "kategoria": "Inkwizycja / Sprawa o wypasienie ogrodu / Manifestacja",
        "opis_sprawy": "Dokończenie zeznań Rozalii Drąsiowej (rozmowa miała miejsce przy uczciwej Łukaszowej Petczynie). Poniżej sprawa ławnika Szymona Knieszowskiego [Pniewowskiego] przeciw Walentemu Jorgielowi o wypasienie ogrodu i trawy (odroczona do środy na dowód i odwód). Poniżej początek manifestacji Walentego Jorgiela przeciw Szymonowi Knieszowskiemu o wznawianie sprawy zakończonej już ugodą (ciąg dalszy na fol. 142v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 142r]\n"
            "...nastała jak to mówiła, więcey ten świadek nie zeznał, a to się działo przy uczciwey Łukaszowey Petczyny [Pielczyny?] jako te słowa mówiła wyży wyrażona.\n"
            "Sub eodem actu\n"
            "W sprawie przez Sław[etnego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Walen[tego] Gargiela z drugiey, a to racyione wypasienia ogroda y trawy. Sąd nasz uważywszy między stronami kontrowersyą daie dylacyą do środy następuiącey a to z tey racyi jako aktor powinien świadectwem produkować, a że pozwany nie przyznał się że nie pasł tego potrawu. Więc obie strony z lepszemi stawać powinni dokumentami tak na dowod jako na odwod y obie strony bez pozwu stawać powinni, a dopiero Sądu naszego surowa nastąpi exekucyia.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Walenty Gargiel P[rzedmieszczanin] K[raśnicki] solenie y jak naysole[mniey] manifestował się y protestował przeciwko Sław[etnego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] oto jako Manifestant skarżył się że ta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 290,
        "pagina": "fol. 142v",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Walenty Jorgiel [Walenty Gargiel] (Manifestant); Szymon Knieszowski [Szymon Pniewowski] (Ławnik, pozwany); Błażej Kempniak [Błażej Kępniak] (Uczciwy przedmieszczanin kraśnicki, uzyskujący libertację); Marcin Zdybł [Marcin Zdyb] (Uczciwy dziesiętnik); Józef Jardzik (Dziesiętnik); Marcin Rymarczyk (Dziesiętnik); Tomasz Młynarczyk (Dziesiętnik); Jan Andrzej Siemiatkowski (Szlachetnie urodzony pan); Antoni Latosiewicz (Uczciwy); Jakub Latosiewicz (Uczciwy)",
        "kategoria": "Manifestacja / Libertacja / Nadanie placu",
        "opis_sprawy": "Dokończenie manifestacji Walentego Jorgiela przeciw Szymonowi Knieszowskiemu. Poniżej udzielenie libertacji na rok i 6 niedziel od ciężarów i szarwarków (prócz podatków dworskich i królewskich) dla przedmieszczanina Błażeja Kempniaka na odbudowę zderowanego domostwa, przy dziesiętnikach Marcinie Zdybie, Józefie Jardziku, Marcinie Rymarczyku i Tomaszu Młynarczyku. Poniżej początek nadania placu urodzonemu Janowi Andrzejowi Siemiatkowskiemu (ciąg dalszy na fol. 143r).",
        "kwoty_i_podatki": "libertacja na 1 rok i 6 niedziel",
        "transkrypcja": (
            "[fol. 142v]\n"
            "...ta sprawa iest zakończona, y między sobą uczynili zgodę, a do tego synowie Sław[etnego] Szymona Knieszowskiego słupki mieli z korzyścią w ktorey materyi manifestat iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Błażey Kempniak P[rzedmieszczanin] K[raśnicki] maiąc zderowane domostwo y zacząwszy się budować y pobijać budynek y reperować, więc uprosił sobie Libertacyą do roku y niedziel 6 od aktu dzisieyszego y Urząd nasz uwalnia go od składek szarwarkow narzutow dworskich y innych powinności, tylko od podatkow królewskich czynszow dworskich Urząd nasz nie uwalnia, przy tey Libertacyi byli uczciwi Marcin Zdyb, Jozef Jardzik Dziesiętnik, Marcin Rymarczyk Dziesiętnik, Tomasz Młynarczyk Dziesiętnik.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Szlachetnie Urodzony Pan Andrzey Siemiatkowski mieszkaiący w Kraśniku w komornym widząc dla siebie krzywdę y komorą chodząc u uczciwego Antoniego y..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 291,
        "pagina": "fol. 143r",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Antoni Latosiewicz (Uczciwy); Jakub Latosiewicz (Uczciwy); Jan Andrzej Siemiatkowski [Andrzey Siemiatkowski] (Szlachetnie urodzony pan, obdarowany, podpis); Łucja Siemiatkowska (Żona Jana Andrzeja, podpis); Marcin Chmiel (Sąsiad); Łukasz Knieszowski [Łukasz Trzeszkowski?] (Sławetny); Grzegorz Pilaszkiewicz (Burmistrz kraśnicki); Antoni Pilaszkiewicz (Ławnik); Szymon Frankiewicz (Burmistrz kraśnicki); Michał Krzywicki [Michał Ignacy Krzywicki] (Szlachetnie urodzony wójt i pisarz); Pniewowski (Sąsiad); Opatowski (Sąsiad)",
        "kategoria": "Nadanie placu miejskiego",
        "opis_sprawy": "Nadanie przez magistrat placu na własność wieczystą (z obowiązkiem opłacania pogłównego, składek i podwód dworskich) urodzonemu Janowi Andrzejowi Siemiatkowskiemu (dotąd mieszkającemu komorą u Antoniego i Jakuba Latosiewiczów), położonego przy placu Pniewowskiego i Opatowskiego aż do Marcina Chmiela, w obecności Łukasza Knieszowskiego, burmistrza Grzegorza Pilaszkiewicza, ławnika Antoniego Pilaszkiewicza, burmistrza Szymona Frankiewicza oraz wójta i pisarza Michała Ignacego Krzywickiego (podpisy własne J. A. Siemiatkowskiego i żony Łucji).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 143r]\n"
            "...y Jakuba Latosiewiczow P[rzedmieszczan] K[raśnickich] więc Urząd nasz obopulny nadał plac przy Pniewowskiego między z iedney strony tegoż, z drugiey strony uczciwego Opatowskiego y ten plac wiecznemi czasy nadaie się ponieważ wyży wyrażony wolen będzie przedać dać darować y na swoy pożytek obrócić, ktoren grunt ciągnie się do Marcina Chmiela. Wyży wyrażony Jegomość Pan Andrzey Siemiatkowski obliguie się do tego że pogłowne składki płacić powinien oprócz inney mieyskiey przeszkody y narzutow dworskich, a jeżeli Szlachetnie Urodzony Pan Andrzey Siemiatkowski jak się pocznie budować powinien się skłonić Urzędowi w rożnych interesach y w tym się nie sprzeczać, ponieważ za to odprawi swego czasu, na co dla lepszey wiary y uwagi ręką własną podpisuie się.\n"
            "Przy tym nadaniu byli Sław[etni] Mężowie Łukasz Knieszowski, Grzegorz Pilaszkiewicz Burm[istrz] Kraśni[cki], Antoni Pilaszkiewicz Ławnik, Szymon Frankiewicz Burmist[rz] Kraśni[cki], także Szlachetnie Urodzony Michał Ignacy Krzywicki Woyt y Pisarz aktualny na ten czas:\n"
            "J. A. Siemiatkowski\n"
            "Łucya Siemiatkowska żona"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 292,
        "pagina": "fol. 143v",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Jan Andrzej Siemiatkowski [Andrzey Siemiatkowski] (Szlachetnie urodzony pan, obdarowany); Łucja Siemiatkowska (Małżonka); Łukasz Knieszowski (Sławetny); Grzegorz Pilaszkiewicz (Burmistrz); Michał Krzywicki [Michał Ignacy Krzywicki] (Szlachetnie urodzony wójt i pisarz); Maciej Marek [Maciey March] (Uczciwy przedmieszczanin kraśnicki, poszkodowany)",
        "kategoria": "Wymiar placu / Obdukcja pobicia",
        "opis_sprawy": "Urzędowe wymierzenie placu pod domostwo i ogródek dla Jana Andrzeja Siemiatkowskiego i jego żony (szerokość 26 łokci, długość 34 łokcie) przy Łukaszu Knieszowskim, burmistrzu Grzegorzu Pilaszkiewiczu i wójcie Michale Ignacym Krzywickim. Poniżej początek obdukcji przedmieszczanina Macieja Marka (prawa ręka stłuczona od koła albo oblaka od ramienia do łokcia, lewe ramię spuchnięte; ciąg dalszy na fol. 144r).",
        "kwoty_i_podatki": "plac: 26 łokci szerokości × 34 łokcie długości",
        "transkrypcja": (
            "[fol. 143v]\n"
            "Sub eodem actu\n"
            "Wymierzony na domostwo y ogrodek primo wszerz łokci 26, wzdłuż 34 ktoren to plac ciż sami urzędnicy wymierzyli y przyznali wyży wyrażeni urzędnicy Szlachetnie Urodzonemu Jegomości Panu Andrzejowi Siemiatkowskiemu y małżonce jego y sukcessorom. Przy tym rozporządzeniu y rozmierzeniu byli Sław[etni] Mężowie Łukasz Knieszowski, Grzegorz Pilaszkiewicz Burm[istrz], Urodzony Szlachetnie Michał Ignacy Krzywicki Woyt y Pisarz Miasta Kraśnika.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi Woytowskiemi Ławnic[zemi] stanąwszy personaliter uczciwy Maciey March [Marek] P[rzedmieszczanin] K[raśnicki] prezentował rany swoie sinie zapuchłe, naprzod ręka prawa stłuczona y zapuchła od ramienia uderzenie od koła czyli oblaka napuchła od ramienia do samego łokcia, na drugiey ręce lewey ramię stłuczone y zapuchłe poniżej ramienia daley jusz sama ręka od łok-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 293,
        "pagina": "fol. 144r",
        "data_rok": "1760 (23 VI)",
        "osoby_i_podmioty": "Maciej Marek [Maciey Marek] (Przedmieszczanin kraśnicki, poszkodowany); Andrzej Rymarczyk (Uczciwy obwiniony); Marcin Rymarczyk (Uczciwy przedmieszczanin kraśnicki, obwiniony)",
        "kategoria": "Obdukcja pobicia (koniec)",
        "opis_sprawy": "Dokończenie obdukcji Macieja Marka (spuchnięte wszystkie palce od łokcia; relacja o pobiciu na sznurze roli przez Andrzeja Rymarczyka, gdy aktor prosił by go nie bito; sąd wyznacza inkwizycję przeciw Andrzejowi i Marcinowi Rymarczykom).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 144r]\n"
            "...łokcia spuchła od łokcia do samych palcow, palce wszystkie spuchnięte y zasiniałe, prawie cała ręka spuchnięta y zasiniała bo uczciwy Andrzey Rymarczyk zastał na swoiey roli czyli poiachawszy na sznur tegoż prosił się ażeby nie bił ale Andrzey Rymarczyk nie respektuiąc bił jak chciał y na Prawo respektował czyli tak. Więc wyży wyrażony Maciey Marek Przedmieszczanin Kraśnicki obdukcyią swoią y pobicie prezentował y prodakował jako nie winnie był bity od uczciwego Andrzeia Rymarczyka, ktory według Prawa Magdeburskiego powinien być karany, y Sądu naszego obopulnego osądzony przez inkwizycyie wyprowadzone osądzony będzie winę daie uczciwemu a pierwszego Marcinowi Rymarczykowi P[rzedmieszczaninowi] K[raśnickiemu]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 294,
        "pagina": "fol. 144v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Marianna Grudnicka [Marianna primi voti Paciorka, secundi voti Grudnicka] (Uczciwa donatorka); Matyasz Łapa (Sąsiad miedzy); Szymon Antonik (Syn Marianny?, sąsiad miedzy); Wojciech Grudnicki (Drugi mąż Marianny, obdarowany)",
        "kategoria": "Donacja dożywotnia pola",
        "opis_sprawy": "Wpis z środy po... (w tekście omyłkowo „post Festum Sacti Pauli Conversionis 1760”, w kontekście sesji czerwcowych ok. 25 VI 1760 r.): dożywotnia i wieczysta donacja Marianny (primo voto Paciorkowej, secundo voto Grudnickiej) kwatery pola między Matyaszem Łapą a Szymonem Antonikiem na rzecz drugiego męża Wojciecha Grudnickiego (ciąg dalszy na fol. 145r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 144v]\n"
            "Actu[m] Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta post Festum Sacti Pauli Conversionis [omyłka pisarza?] an[no] 1760.\n"
            "Przed Urzędem y aktami ninieyszemi Woyt[owsko] Ław[niczemi] stanąwszy personaliter Marianna primi voti Paciorka secundi voti Grudnicka zdrowa na ciele y umyśle nie przymuszona jako kwaterę pola własną swoią z iedney strony Matyasza Łapy z drugiey strony syna Maryany uczciwego Szymona Antonika z ktorey kwatery pola ma żyć Grudnicka z płatu Rymanowey Pawłowey y do tego do tey kwatery czyż sami uczynią donacyą uczynili y podpisali, na co dla lepszey wiary jako małżonka wyży wyrażona uczyniłam donacyą wiecznemi czasy ażeby mąż krewny żadney a syn nie odzywał się tylko do tey kwatery mąż..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 295,
        "pagina": "fol. 145r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Marianna Grudnicka (Podpis krzyżykiem); Wojciech Grudnicki (Mąż, podpis krzyżykiem); Maciej Paciorek [Maciey Paciorek?] (Syn z 1. małżeństwa?, podpis krzyżykiem); Michał Krzywicki [Michał Ignacy Krzywicki] (Urodzony wójt i pisarz); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik); Paweł Bieniek (Uczciwy przedmieszczanin kraśnicki, świadek); Marcin Rymarczyk (Przedmieszczanin kraśnicki, świadek); Bartłomiej Kilianek (Przedmieszczanin kraśnicki, świadek)",
        "kategoria": "Donacja dożywotnia pola (koniec)",
        "opis_sprawy": "Zakończenie donacji Marianny Grudnickiej (+) na rzecz męża Wojciecha Grudnickiego (+) (dożywotnie posiadanie kwatery i prawo sprzedaży po śmierci żony na jej pogrzeb), potwierdzone przez syna Macieja (+) przy wójcie Michale Ignacym Krzywickim, ławniku Szymonie Knieszowskim oraz przedmieszczanach Pawle Bieńku, Marcinie Rymarczyku i Bartłomieju Kilianku.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 145r]\n"
            "...mąż Woyciech należy y dożywotnim zostać tey kwatery Possesorem, a po śmierci moiey ażeby z tey kwatery mąż moy pochował, na co dla lepszey wiary obie strony jako nie umieiący pisać znakiem krzyża świętego utwierdzaią:\n"
            "Maryana Grudnicka (+)\n"
            "Woyciech Grudnicki (+)\n"
            "Także też ażeby uczciwy Woyciech Grudnicki pochował żonę swoią więc te kwaterę wolno jemu każdego czasu przedać y komu się podoba y na swoy pożytek obrócić.\n"
            "Maciey Paciorek [?] (+)\n"
            "Przy tey Donacyi byli Urodzony Michał Ignacy Krzywicki Woyt y Pisarz na ten czas, Sławetny Szymon Knieszowski Ławnik przy boku jego będący, uczciwi Paweł Bieniek, Marcin Rymarczyk, Bartłomiey Kilianek Przed[mieszczanie] Kraśniccy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 296,
        "pagina": "fol. 145r [dublet mikrofilmowy]",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Brak nowych podmiotów (dublet mikrofilmowy skanu #295)",
        "kategoria": "Dublet mikrofilmowy (fol. 145r)",
        "opis_sprawy": "Klatka mikrofilmowa będąca powtórnym zdjęciem karty fol. 145r (identyczna treść jak na skanie #295).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 145r — dublet mikrofilmowy skanu #295]\n"
            "...mąż Woyciech należy y dożywotnim zostać tey kwatery Possesorem, a po śmierci moiey ażeby z tey kwatery mąż moy pochował, na co dla lepszey wiary obie strony jako nie umieiący pisać znakiem krzyża świętego utwierdzaią:\n"
            "Maryana Grudnicka (+)\n"
            "Woyciech Grudnicki (+)\n"
            "Także też ażeby uczciwy Woyciech Grudnicki pochował żonę swoią więc te kwaterę wolno jemu każdego czasu przedać y komu się podoba y na swoy pożytek obrócić.\n"
            "Maciey Paciorek [?] (+)\n"
            "Przy tey Donacyi byli Urodzony Michał Ignacy Krzywicki Woyt y Pisarz na ten czas, Sławetny Szymon Knieszowski Ławnik przy boku jego będący, uczciwi Paweł Bieniek, Marcin Rymarczyk, Bartłomiey Kilianek Przed[mieszczanie] Kraśniccy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 297,
        "pagina": "fol. 145v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik, wnioskodawca wizji/aktor); Andrzej Rzatkowski (Uczciwy exaktor miejski, biegły); Walenty Jorgiel [Walenty Gargiel] (Uczciwy pozwany)",
        "kategoria": "Wizja szkody / Sprawa o potraw",
        "opis_sprawy": "Wizja wyprowadzona przez ławnika Szymona Knieszowskiego z udziałem exaktora miejskiego Andrzeja Rzatkowskiego (szkoda w potrawie na wóz jesiennego siana przypisana Walentemu Jorgielowi). Poniżej początek sprawy Szymona Knieszowskiego przeciw Walentemu Jorgielowi o wypasienie potrawy w ogrodzie (odroczona do poniedziałku; ciąg dalszy na fol. 146r).",
        "kwoty_i_podatki": "1 wóz siana jesiennego (szkoda)",
        "transkrypcja": (
            "[fol. 145v]\n"
            "Sub eodem actu.\n"
            "Wizyia wyprowadzona przez Sławet[nego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] ktory przyszedłszy do Urzędu naszego sprowadził do tegoż Urzędu uczciwego Andrzeia Rzatkowskiego Exaktora Mieyskiego ktory zeznał jako w sadzie wyży wyrażonego Szymona Knieszowskiego szkoda była w potrawie na wozek mały, lub wielki powtornie na wielki woz jesiennego siana y tego potrawu Szymon Knieszowski nie zbierał też sam powtornie zeznał winę daie uczciwemu Walen[temu] Gargielowi.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sław[etnego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Walentego Gargiela, a to racyione wypasienia ogroda potrawu przez żadnego roku spasionego, jako się aktor skarżył przed Sądem naszym, a pozwany exkurował się że w tey materyi prosił aktora ażeby potraw przedał, ale aktor odpowiedział że nie przedam. Więc Sąd nasz uważywszy między stronami kontrowersyą, a że aktor koniecznie skarżył że miał szkodę powinien Sądowi naszemu stawić tego obestan-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 298,
        "pagina": "fol. 146r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Szymon Knieszowski [Szymon Pniewowski] (Ławnik, aktor); Walenty Jorgiel [Walenty Gargiel] (Pozwany); Jakub Jasiewicz (Uczciwy młodzian, posesor); Michał Krzywicki [Michał Ignacy Krzywicki] (Szlachetnie urodzony wójt i pisarz); Łukasz Knieszowski (Sławetny rajca); Antoni Suliczyński (Ławnik); Antoni Pilaszkiewicz (Ławnik)",
        "kategoria": "Dylacja / Intromisja posesji Jasiewiczowskiej",
        "opis_sprawy": "Dokończenie dylacji w sprawie Szymona Knieszowskiego z Walentym Jorgielem (do poniedziałku bez pozwu). Poniżej intromisja młodziana Jakuba Jasiewicza do własnej posesji Jasiewiczowskiej po uiszczeniu ekspensy 3 talarów, przy wójcie Michale Ignacym Krzywickim, rajcy Łukaszu Knieszowskim oraz ławnikach Antonim Suliczyńskim, Antonim Pilaszkiewiczu i Szymonie Knieszowskim (ciąg dalszy na fol. 146v).",
        "kwoty_i_podatki": "3 talary (ekspens prawna)",
        "transkrypcja": (
            "[fol. 146r]\n"
            "...ca y więcey dokumentow y tego ktory na wizyi był Sądowi naszemu stawić powinien, daie Dylacyą do poniedziałku następuiącego ażeby obie strony bez pozwu stawali a osobliwie aktor powinien stawić dobre dokumenta, a dopiero Sądu naszego surowa nastąpi exekucyia.\n"
            "Sub eodem actu\n"
            "Intromissyia wyprowadzona do własney Possessyi nazwaney Jasiewiczowskiey przez uczciwego Jakuba Jasiewicza Młodziana ktory odebrał przez Urząd nasz w possessyą swoią y naturalnym przyznani iest sukcessorem na wieczne czasy odebrał y jego sukcessorom y innym według Prawa odbiraiąc tę Possessyą tenże wyży wyrażony Jakub Jasiewicz wydał na expensa no 3 Talerow 3, na ktorey Intromissyi byli naprzod Szlachetnie Urodzony Michał Ignacy Krzywicki Woyt y Pisarz na ten czas aktualny, Sław[etni] Mężowie Łukasz Knieszowski Rayca, Antoni Suliczyński, Antoni Pilaszkiewicz, Szymon Knieszowski Ł[awnicy] K[raśniccy]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 299,
        "pagina": "fol. 146v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Mikołajowa Grymkowa (Uczciwa wdowa, sąsiadka miedzy); Jakub Jasiewicz (Młodzian, dziedzic); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik, manifestant); Walenty Jorgiel [Walenty Gargiel] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Intromisja (koniec) / Manifestacja",
        "opis_sprawy": "Dokończenie intromisji Jakuba Jasiewicza (kwatera między Mikołajową Grymkową wdową a dziedzicem). Poniżej początek manifestacji ławnika Szymona Knieszowskiego przeciw przedmieszczaninowi Walentemu Jorgielowi o wypasienie sadu i potrawu przez dobytek oraz wyjazd w drogę mimo obowiązku stawienia świadków (ciąg dalszy na fol. 147r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 146v]\n"
            "...to iest do kwatery pola nazwaney Jasiewiczowskiey, ktora kwatera pola leży między miedzami z iedney strony uczciwey Mikołaiowey Grymkowy wdowy z drugiey strony tegoż samego dziedzica, y Intromissya iest rzetelna wyprowadzona przez Urząd obopulny.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Sław[etny] Szymon Knieszowski Ł[awnik] K[raśnicki] solenie y iak naysolemniey manifestował się y protestował przeciwko uczciwego Walentego Gargiela P[rzedmieszczanina] K[raśnickiego] oto jako Manifestant maiąc znaczną szkodę w sadzie swoim w potrawie, y do tego do niewinnych kosztow Manifestanta przyprowadził y dotychczas przyprowadza przez jego dobytek wyży wyrażonego Walentego Gargiela, y potym zadał w sądzie że nie rzetelnie wyprowadził wizyą Manifestant, ponieważ powtornie musiał wyprowadzić świadkow jako na rzeczy szkodzie byli y gotowi zeznać, a Manifestant tym się exkurował żem nie mogł pozywać ponieważ tego dnia w drogę odiechał Walenty Gargiel..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 300,
        "pagina": "fol. 147r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Szymon Knieszowski [Szymon Pniewowski] (Ławnik); Walenty Jorgiel [Walenty Gargiel] (Pozwany); Andrzej Rzatkowski (Sławetny exaktor kraśnicki, manifestant); Marianna Grudnicka (Uczciwa matka, poszkodowana); Antoni Grudnicki? [Antoni] (Syn Marianny, sprawca pobicia)",
        "kategoria": "Manifestacje / Obdukcja pobicia matki",
        "opis_sprawy": "Dokończenie manifestacji Szymona Knieszowskiego (Jorgiel bawił w drodze blisko pół roku). Poniżej manifestacja exaktora Andrzeja Rzatkowskiego przeciw Walentemu Jorgielowi, który w obecności sądu lżył wizję słowami „cygan cyganem świadczy”. Poniżej początek obdukcji Marianny Grudnickiej w asystencji jej syna Antoniego, która poskarżyła się na pobicie przez syna (ciąg dalszy na fol. 147v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 147r]\n"
            "...a do tego tenże blisko puł roku bawił się w drodze w ktorey materyi Manifestant powtornie iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Sław[etny] Andrzey Rzatkowski Exaktor Kraśni[cki] solenie y jak naysole[mniey] manifestował się y protestował przeciwko uczciwego Walentego Gargiela P[rzedmieszczanina] K[raśnickiego] oto jako maiąc Prawo z Sław[etnym] Szymonem Knieszowskim Ł[awnikiem] K[raśnickim] tenże Szymon Knieszowski sprowadził świadkow jako prawdziwa wizyia była w sadzie y potrawie, więc bez racyi dania Manifestant podczas konkursu ludzi uczynił cyganę mówiąc te słowa: cygan cyganem świadczy, w ktorey materyi Manifestant oskarży wszytko przed Urzędem naszym iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Obdukcyia uczciwey Marianny Grudnicki mążatki syna na imię Antoniego, ktora przyszedłszy do Urzędu naszego uskarżała się jako pobita była syn jego, y prezentowane rany krwawe sinie y zapuchłe, naprzod na prawey stronie od samey łopatki..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 12 do {OUTPUT_PATH}")
