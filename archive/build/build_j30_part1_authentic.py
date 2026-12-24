#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 30 (skany 1-25 z 176, metryki, okładka, pag. 1-10, lata 1733-1734).
Zapisuje 25 rekordow (#1-#25) do main_data_j30_part1.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

records = [
    {
        "nr_skanu": "1",
        "pagina": "Metryka początkowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryka mikrofilmu WAP Lublin]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta tytułowa mikrofilmu nr 110363 Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 14), sporządzona w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dnia 12 IX 1959 r.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 14\n"
            "NR MIKROFILMU 110363\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 12 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryka mikrofilmu",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryczka mikrofilmowa]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Metryczka archiwalna przygotowania akt do mikrofilmowania z 2 IV 1959 r. (Księga m. Kraśnika Dekreta, Manifesta, Wizje, sygnatura archiwalna 14, ilość zdjęć 168, nr książki kontrolnej 110363).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "METRYKA AKT\n"
            "1. Nazwa Archiwum: [...]\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Dekreta, Manifesta, Wizje\n"
            "3. Sygnatura archiwalna: 14\n"
            "4. Data przygotowania akt do mikrofilmowania: 2.IV.1959 r.\n"
            "5. Ilość zdjęć: 168\n"
            "6. Ilość klatek: [...]\n"
            "7. Uwagi: [...]\n"
            "8. Podpis sporządzającego: [...]\n"
            "9. Nr książki kontrolnej mikrofilmów: 110363"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — karta informacyjna mikrofilmu]",
        "kategoria": "Kodykologia",
        "opis_sprawy": "Karta informacyjna dla księgi m. Kraśnika nr 14 (168 zdjęć, wymiary 33 × 21 cm) z wykazem stron pustych niefilmowanych (39v, 40v, 43v, 44v, 45v, 51v, 53v, 88v).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "KARTA INFORMACYJNA\n"
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "Zespół: Kraśnik\n"
            "Sygnatura: 14\n"
            "Łączna ilość zdjęć: 168\n"
            "Wykaz stron pustych niefilmowanych: 39v, 40v, 43v, 44v, 45v, 51v, 53v, 88v\n"
            "Wymiary: 33 x 21 cm"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Okładka przednia",
        "data_rok": "1733–1750",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — oprawa księgi]",
        "kategoria": "Kodykologia",
        "opis_sprawy": "Przednia okładka księgi nr 14 z nalepką tytułową w języku polskim i dopiskiem rosyjskim: Dekreta, Manifesta, Wizje, Regestra tudzież Symplowe na Miasto i Przedmieścia od roku 1733 do 1750.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Miasto Krasnik.\n"
            "Dekreta, Manifesta, Wizye\n"
            "Regestra, tudzież Symplowe na Miasto\n"
            "i Przedmieścia Od Roku 1733. do 1750.\n"
            "Nr 14.\n"
            "по описи N. 460."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "Wyklejka przednia",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — karta korzystania NDAP-0-16]",
        "kategoria": "Kodykologia",
        "opis_sprawy": "Karta korzystania z jednostki archiwalnej NDAP-0-16 wklejona na wyklejkę przednią (m. Kraśnika Nr 14, lata 1733–1750).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "KARTA KORZYSTANIA Z JEDNOSTKI ARCHIWALNEJ\n"
            "NDAP-0-16\n"
            "Nazwa zespołu: m. Kraśnika\n"
            "Sygnatura: Nr 14 (1733–1750)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "Karta ochronna",
        "data_rok": "1733–1750",
        "osoby_i_podmioty": "Grzegorz Jarzlica [Jarzlica?]",
        "kategoria": "Kodykologia / Rachunek",
        "opis_sprawy": "Karta przedtytułowa z luźnymi notatkami ołówkiem/atramentem („Hon... Pisarz Sąd...”) oraz krótkim rachunkiem pieniężnym u dołu karty dotyczącym Grzegorza Jarzlicy.",
        "kwoty_i_podatki": "49 zł 25 gr (wybrano); 43 zł 26 gr (ekspensowano); 6 zł (pozostało u Grzegorza Jarzlicy)",
        "transkrypcja": (
            "Hon[...] Pisarz Sąd[...]\n"
            "[...]\n"
            "Wybrał złotych 49 / 25\n"
            "Expersował zł 43. 26\n"
            "u Grzegorza Jarzlica [?] zostało zł 6"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "pag. 1",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz [Laurentius Pilaszkiewicz] (wójt); "
            "Szymon Frankiewicz (konsul); Adam Wilczyński (konsul); "
            "Szymon Marszałek (konsul); Andrzej Zdybiowicz (konsul, cechmistrz kuśnierski); "
            "Albert Tokarz (ławnik); Jakub Zysko (ławnik); Mikołaj Okun [Mikołaj Okun] (ławnik); "
            "Franciszek Wietrzycki (ławnik); Franciszek Kosidło (ławnik, cechmistrz kowalski); "
            "Józef Laszkowicz [Józef Łaszkowicz] (ławnik); Mikołaj [Nicolaus] (cechmistrz szewski); "
            "Jan Morel [Joannes Morel] (cechmistrz tkacki); Sebastian Bartoszek [Sebestyan Bartoszek] (wójt z Piasku); "
            "Paweł Wiatrek (wójt z Zarzecza); Tomasz Młynarczyk (wójt na Górach i Podlesiu); "
            "J. Dolinowski [J. Dolinowski?] (pisarz/urzędnik XIX w.)"
        ),
        "kategoria": "Elekcja władz miejskich",
        "opis_sprawy": "Uroczysta elekcja władz miejskich Kraśnika (wójta, konsulów, ławników, cechmistrzów oraz wójtów przedmiejskich z Piasku, Zarzecza, Gór i Podlesia) w czwartek po święcie Narodzenia NMP 1733 r., z XIX-wieczną adnotacją atestacyjną u dołu.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "1.\n"
            "ELECTIO SOLENNIS et LAUDABILIS\n"
            "Coram Actis et Officio Composito Jurato Crasnicensi\n"
            "Feria 5ta post Festum Nativitatis Mariae Virginis 1733 Anno\n"
            "Advocatus: Laurentius Pilaszkiewicz.\n"
            "Consules: Szymon Frankiewicz, Adam Wilczyński, Szymon Marszałek, Andrzej Zdybiowicz.\n"
            "Scabini: Albert Tokarz, Jakub Zysko, Mikołaj Okun, Franciszek Wietrzycki, Franciszek Kosidło, Józef Laszkowicz.\n"
            "Archimagistri seu Cech Magistri:\n"
            "Pellionum: Andrzej Zdybiowicz.\n"
            "Sutorum: Nicolaus [...].\n"
            "Sartorum: [...].\n"
            "Fabrorum: Franciszek Kosidło.\n"
            "Textorum: Joannes Morel.\n"
            "Woytowie Przedmieyscy:\n"
            "Z Piasku: Sebestyan Bartoszek.\n"
            "Z Zarzecza: Paweł Wiatrek.\n"
            "Na Górach y Podlesiu: Tomasz Młynarczyk.\n"
            "[Dopis XIX w. u dołu:] J. Dolinowski [?] S. P. P. Kras."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "pag. 1v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Panowie Sczucki [IchMć Panowie Sczucki] (aktorowie); "
            "Paweł Kępa (pozwany); Córka Pawła Kępy; "
            "Sebastian Łaciński [Sebestyan Łaciński] (aktor); "
            "Franciszek Jazdyk [Franciszek Jazdykiewicz?] (pozwany); "
            "Marcin Russowski (pozwany); "
            "Antoni Winiarz (aktor); Młynarka podmiejska (pozwana)"
        ),
        "kategoria": "Dekret / Przechowanie rzeczy / Dylacja",
        "opis_sprawy": "Trzy sprawy z piątku po Narodzeniu NMP 1733 r.: 1) proces IchMć Panów Sczuckich przeciw Pawłowi Kępie o przechowanie rzeczy szlacheckich wyniesionych przez służebną do jego chałupy (nakaz przysięgi dla pozwanego i 50 plag dla córki); 2) Sebastian Łaciński przeciw Franciszkowi Jazdykowi i Marcinowi Russowskiemu o odegnanie trzody; 3) Antoni Winiarz przeciw młynarce podmiejskiej o świadków.",
        "kwoty_i_podatki": "50 plag (kara dla córki Pawła Kępy); grzywny sądowe",
        "transkrypcja": (
            "1v\n"
            "In Nomine Domini Amen\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi\n"
            "Feria 6ta post Festum Nativitatis Mariae Virginis 1733 Anno\n"
            "W Sprawie y Akcyey między Imcią Panem Sczuckim y Imością Jego Aktorami a Pozwanym Uczciwym Pawłem Kępą ato ratio[ne] przechowania roznych rzeczy które wyniosła Służebna do pozwanego Chałupy, do ktorych rzeczy wyniesionych przyznała się Corka pozwanego y wydała te rzeczy IchMciom Panom Sczuckim. Będąc zas pytanym pozwany czy wiedział o tych rzeczach czy nie, powiedział że nie wiedział o tych rzeczach. Sąd Ninieyszy Sprawy między Stronami przesłuchawszy nakazuie pozwanemu aby we srodę blisko przyszłą przysiągł in hanc Juramenti rotham, iż o tych rzeczach nie wiedział aby w depozycie były w Jego Chałupie y żony tych rzeczy nie partycypował ani wie o takowym ktoby kolwiek miał ukraść IchMciom, po wykonanym Juramencie aby pozwany plag dał Nro 50 Swey Corce za to że się ważyła rzeczy służebney szlacheckiey przechowywać. Ażema ma pozwany iść do Więzienia ktorego nie wynidzie aż się zaręczy jako ma dać Grzywnę Sądowi y na termin naznaczony do Juramentu z Corką stawać.\n"
            "Sub Eodem Actu\n"
            "W Sprawie między Sebestyanem Łacińskim Aktorem a między Franciszkiem Jazdykiem y Marcinem Russowskim ato ratio[ne] odegnania trzody od trzody ktorzy wiedli. Więc na to mają się świadectwo stawić na Piątek blisko przyszły a choć y przystępny aby stawili a sami bez pozwu pod temi terminami stawali.\n"
            "Sub Eodem Actu\n"
            "Między Antonim Winiarzem y Młynarką podmieyską daie się dylacyą do Piątku blisko przyszłego aby świadectwo stawili y bez pozwu pod temi terminami stawali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "pag. 2",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Jędrzej Smelecki [Jędrzej Smęlecki?]; Małżonka Jędrzeja Smeleckiego; "
            "Michał z Wyżnicy [Michoł z Wyżnicy]; "
            "Pan Administrator Wyżnicki; "
            "Jmć Ksiądz Proboszcz Kraśnicki [Jmć Xiądz Proboszcz]"
        ),
        "kategoria": "Dekret kryminalno-obyczajowy",
        "opis_sprawy": "Dekret na małżonkę uczciwego Jędrzeja Smeleckiego złapaną na cudzołóstwie i zbiegłą z więzienia wraz z Michołem z Wyżnicy (który został już ukarany przez Administratora Wyżnickiego). Nakaz oddania dwóch grzywien (jednej do Bractwa Różańcowego na ręce Proboszcza, drugiej Sądowi) pod rygorem pręgierza i wygnania z miasta w razie recydywy.",
        "kwoty_i_podatki": "2 grzywny (1 do Bractwa Różańcowego, 1 Sądowi)",
        "transkrypcja": (
            "2.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta ante Festum Sancti Francisci Confessoris 1733.\n"
            "Będąc wiadomo nie tylko Urzędowi ale y innym o złych Akcyach Małżonki Uczciwego Jędrzeja Smeleckiego calea się sprawowała za co powinna byc karana, że innym daie do występku złego początek. Na ktorą to Małżonkę pomienionego Jędrzeja pokazało już dwa razy że się miała łączyć z Inszemi maiąc Męża, ale że zaś pierwszego dokumentu nie było lubo była złapana na tym Uczynku że się zwabiwszy z Innym człowiekiem żonę maiącego y Osadzona była w Więzieniu z Michołem z Wyżnicy ktorzy Więzienie popsowawszy nocnym sposobem uciekli. Za ktorą parę jedno według złych Akcyi z schadzania się z sobą, a druga będąc w kupie Osadzonemi uciekli, za ktorą parę otrzymał ten Michoł swoy karę na Wyżnicy od Pana Administratora Wyżnickiego. Na Małżonkę zaś Jędrzeja tutejszy Urząd nakłada aby bez żadney wymowy realiter oddał Grzywnę dwie Jmci Xięndzu Proboszczowi do rąk Jego do Bractwa Matki Nayswiętszey Rożańcowej, drugą Sądowi za Ich Omieszkania y Więzienia zepsowanie także dwie a inquantum by zaś miała na potym miastow [...] występki czynić publice pod pręgą będzie karana y z Miasta wypędzona.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 6ta post Festum Sancti Francisci Confessoris Proxo 1733 A[nn]o"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "pag. 2v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Antoni Wilgocki (aktor); Małżonka Antoniego Wilgockiego (aktorka); "
            "Kazimierz Chmarowicz [Kazimierz Chmaro] (pozwany); "
            "Kazimierzowa Tokarczykowa (pozwana); Jędrzejowa Synkowiczowa (pozwana); "
            "Franciszek Kosidło (poszkodowany); Małżonka Franciszka Kosidły; "
            "Zipcio [Lipcio?] (ojciec aktorki); Antoni Szulciński [Antoni Szuleciński]"
        ),
        "kategoria": "Dekret / Zatarg sąsiedzki",
        "opis_sprawy": "Sprawa Antoniego Wilgockiego i jego małżonki przeciw Kazimierzowej Chmarowiczowej, Kazimierzowej Tokarczykowej i Jędrzejowej Synkowiczowej o wzajemne obmowy oraz wyłamanie drzwi chlewa i wypuszczenie świń w warzywo Franciszka Kosidły. Sąd skazuje białogłowy na dzień i noc więzienia oraz publiczne przeprosiny, z zastrzeżeniem vadium 10 grzywien i 2 niedziel więzienia.",
        "kwoty_i_podatki": "vadium 10 grzywien (po połowie stronie i Sądowi)",
        "transkrypcja": (
            "2v\n"
            "W Sprawie y Akcyey między Panem Antonim Wilgockim y Małżonką Jego Aktorami a Pozwanemi Kazimierzową Chmarowiczową, Kazimierzową Tokarczykową, y Jędrzejową Synkowiczową z ktorych wyszło to jako by się Aktorka będąc Panną źle sprawowała y przed ludźmi opowiedziały jako to przed Sław: Franciszkową Kosidłową. A że zaś szkoda stanęła się w Warzywie Franciszkowi Kosidłowi y Małżonce Jego teyże szkody zaszli świnie Aktorow. Aktorka w tym źle uczyniła że świnie siekierą z chlewa wyrąbawszy drzwi wypuściła gdyż się powinna była Gospodarzowi albo Gospodyni oto prosić aby tey świnie wypuszczone były. Z czego się między niemi hałas stanął y publika. Jakoż się pokazało że ta publika z pomienionych białychgłów wyszła a teraz się popierały y żadnego dokumentu nie masz aby Aktorkę miano rąbać na jakiem złym uczynku. Sąd tedy między Stronami zważywszy nakazuie aby te pomienione białegłowy po wyściu z więzienia publiczną deprekacyą uczyniły primarię Oycu Zipciowi y Corce w ktorym więzieniu maią dzień y noc siedzieć. Pozwani zaś maią przeprosić tak Oyca jako y Aktorow publice przy Urzędzie y koszta prawne aby Aktorom wrócili, salua zaś zostawuie się o szkodę aby pozwani dali Ucz: Antoniemu Szulcińskiemu na przyszły Piątek pozew, a pozwani y Aktorowie aby bez pozwow pod temi terminami stawali. Vadia na potym ktoraby Strona Stronie miała jakie publiki zadawać ta Strona ma dać Grzywno Nro 10 per medium parti et Judicio y więzienia Niedziel dwie siedzieć za kłótnię."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "pag. 3",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Stanisław Sidaczyk [Stanisław Sidak] (aktor); "
            "Marcin Łaszkowicz Młodszy (pozwany); "
            "Szymon Frankiewicz (burmistrz ustępujący); "
            "Adam Wilczyński (burmistrz obejmujący)"
        ),
        "kategoria": "Dylacja / Elekcja prezydencji / Zarządzenie ordynackie",
        "opis_sprawy": "Trzy wpisy ze stycznia 1734 r.: 1) dylacja w sprawie pobicia między Stanisławem Sidaczykiem a Marcinem Łaszkowiczem Młodszym; 2) przekazanie prezydencji burmistrzowskiej przez Szymona Frankiewicza Adamowi Wilczyńskiemu na 4 niedziele (26 I 1734); 3) dyspartyment Ordynacji Zamoyskiej na dostawę sadła i masła do magazynu z kompensacją z podatków grobelnego i parkannego (na miasto poza Żydami 5 kamieni sadła, na Żydów 2 faski masła).",
        "kwoty_i_podatki": "podatek grobelny i parkanny; na Miasto (excepto Żydów) 5 [?] sadło jedno, na Żydów fajek masła dwie",
        "transkrypcja": (
            "3.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 2da ante Festum San: Agnetis Virginis et Martiris 1734 A[nn]o\n"
            "W Sprawie y Akcyey między Sław: Stanisławem Sidaczykiem a Pozwanym Marcinem Łaszkowiczem Młodszym ato ratione pobicia się między sobą daie się dylacyą do Piątku blisko przyszłego aby bez pozwow pod temi terminami stawali.\n"
            "Sub Actu et Die 26 Januarij 1734to Anno\n"
            "Oddał Prezydencyą Sław: Szymon Frankiewicz Sławetnemu Adamowi Wilczyńskiemu na niedziel Cztery.\n"
            "Ponieważ Podatki Grobelne y Parkanne zdawna do Skarbu mego należące w Roku teraznieyszym 1734tym na Miasto y Wsi teyże takie do importowania przypadły, Ale maiąc wzgląd na nieszczęśliwe w Oyczyźnie zamieszanie w tym poddanym moim nie czynię ciężkości y w dalszą podatku importancyą puszczam, tylko że dla ludzi moich potrzebne są do magazynu poćcie Słoniny Sadła y Masła. Tedy Wszystkim Magistratom po Miastach Gromadom po Wsiach Ordynacyi moiey Zamoyskiey zalecam y surowo przykazuię, aby według ułożonego Dyspartymentu niżey specyfikowanego poćcie Sadła Masła zaraz po obwieszczeniu tego dyspartymentu przez ludzi przysięgłych Odsyłali y Odwozili pod surową exekucyą, ktore to poćcie Sadła y Masła z podatkowych pieniędzy Grobelnego y Parkanowego co będą kosztować kompensować y przyiąć do Skarbu mojego deklaruię. poćcie Słoniny na Miasto excepto Żydow pięć, Sadło jedno, na Żydow fajek masła dwie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "pag. 3v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Matyjasz Fruga [Matyasz Fruga] (wnioskodawca); "
            "Mikołaj Biega (świadek); Rochla [Rochla?] (strona ugody); "
            "Benedykt Strzałkowski (świadek); Józef Łaszkowicz (świadek); "
            "Franciszek Kowal (świadek); Mikołaj Smyk (świadek); "
            "Adam Wilczyński (burmistrz ustępujący); Szymon Marszałek (burmistrz obejmujący); "
            "Sebastian Wietrzycki [Sobestian Wietrzicki]; Jmć Pan Rotmistrz"
        ),
        "kategoria": "Inkwizycja / Elekcja prezydencji / Asekuracja",
        "opis_sprawy": "Trzy wpisy z lutego 1734 r.: 1) zeznanie świadka Mikołaja Biegi na rzecz Matyasza Frugi w sprawie ugody z Rochlą za 8 zł (w obecności Benedykta Strzałkowskiego, Józefa Łaszkowicza, Franciszka Kowala i Mikołaja Smyka); 2) przekazanie prezydencji przez Adama Wilczyńskiego Szymonowi Marszałkowi (22 II 1734); 3) przysiężona asekuracja Sebastiana Wietrzyckiego na wierną służbę u Jmć Pana Rotmistrza (24 II 1734).",
        "kwoty_i_podatki": "8 zł (za koszule w ugodzie Matyasza Frugi z Rochlą)",
        "transkrypcja": (
            "3v\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta post Festum Sancti Valentini Martiris 1734to Anno\n"
            "Na affektacyą Uczciwego Matyasza Frugi wysłuchana iest Inkwizycya ktorey Inkwizycyi iest tenor takowy\n"
            "Primus Uczciwy Mikołay Biega tacto pectore zeznał że ja będąc proszonym Testis od Matyasza Frugi na ugodę do Rochli było także siła ludzi jako to byli Benedykt Strzałkowski, Jozef Łaszkowicz, Franciszek Kowal, Mikołay Smyk przy ktorych Osobach zagodził Matyasz Fruga Rochlę za złotych 8 za Jey koszule ktore miała co wódkę z studni wylewali y taż Rochla mowiła że ja się z tobą zgodzę ani prawować nie będę ani skarżyć byle wódka udawała się.\n"
            "Dnia 22 Lutego Oddał Sławetny Adam Wilczyński Prezydencyą Sławetnemu Szymonowi Marszałkowi na Niedziel Cztery.\n"
            "Dnia 24 Lutego 1734. Niżey na podpisie Wyrażony daię na siebie takową Assekuracyą na Swe życie jako już więcej uciekać nie będę y owszem wiernie y podciwie Swego czasu dosługiwać będę JMCi Panu Rotmistrzowi na co Jurament wykonany w tym niżey Opisany sposob: Ja Sobestyan przysięgam Panu Bogu Wszechmogącemu w Trójcy Św. Jedynemu iż uciekać nie będę a gdyby[m] uciekł a złapano mnie bez żadnego Dekretu wolno będzie ze mną co chcieć czynić na co się podpisuię Sobestian Wietrzicki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "pag. 4",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Stanisław Sidaczyk [Stanisław Sidacki] (aktor); "
            "Szymon Synkowicz (pozwany); Małżonka Szymona Synkowicza (pozwana); "
            "Grzegorz Pilaszkiewicz (protestujący); "
            "Małżonka Antoniego Wilgockiego (córka Grzegorza Pilaszkiewicza); "
            "Franciszek Wietrzycki (pozwany)"
        ),
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Dwa wpisy na pag. 4: 1) dekret w sprawie pobicia oraz sporu o opłatę za spodnie między Stanisławem Sidaczykiem a Szymonem Synkowiczem i jego żoną (grzywny Sądowi, do Bractwa Różańcowego i Braci w Cechu oraz publiczne przeprosiny); 2) początek protestacji Grzegorza Pilaszkiewicza i jego córki (żony Antoniego Wilgockiego) przeciwko Franciszkowi Wietrzyckiemu (sobota po św. Franciszku 1733 r.).",
        "kwoty_i_podatki": "1 grzywna Sądowi od aktora; 2 grzywny od pozwanego (1 do Bractwa Różańcowego, 1 Braci w Cechu); vadium 20 grzywien i 2 niedziele więzienia",
        "transkrypcja": (
            "4.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Uczciwym Stanisławem Sidackim Aktorem a Pozwanym Uczciwym Szymonem Synkowiczem y Pozwaną Małżonką Jego ato ratione pobicia się między sobą y zadania Aktorowi bękartowa a ponieważ się pokazało z Inkwizycyi że obiedwie Strony winne są tak Aktorowa jako y Pozwana lubo Aktor miał do pozwanego Małżonki pretensyą o płótno ktore dał uszyć spodni o ktore Aktor kilka razy upominał się a pozwana Oddać nie chciała ani zapłacić. Sąd między Stronami Sprawy zważywszy nakazuie winny czyniąc Aktora za to że pozwanego Małżonkę rozbił o ziemię y rozczopił a nie rozsądził się lub w Cechu lub w Urzędzie o to płótno za to ma dać grzywnę Sądowi. Pozwana ma zaś dać Grzywien dwie jedną do Bractwa Matki Nayswiętszey Rożańcowej a drugą Braci w Cechu y publice w Cechu przy braci wszystkich Cechowych deprekacyą uczynili pozwani Aktorom lubo by zaś większey grzywny zasłużył pozwany dać jako są Vadia dawne zapisane pod Grzywnami Nro 20 y Więzienia Niedziel dwie za kłótnię siedzieć, ale uważa Sąd że tego nie wymawiał sam pozwany tylko pozwana a do tego sprawa po pijanemu była, ktore Grzywny y więzienie nie minie gdyby na potym kto miał zadać.\n"
            "Actum Crasnicij Coram Officio Consulari die: Sabbathi post Festum Sancti Francisci 1733\n"
            "Przed tenże Urząd personaliter stanąwszy Pan Grzegorz Pilaszkiewicz z Corką Swoią Pana Antoniego Wilgockiego Małżonką solennie się protestował przeciw Sław: Franciszkowi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "pag. 4v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Franciszek Wietrzycki; Grzegorz Pilaszkiewicz; Córka Grzegorza Pilaszkiewicza; "
            "Herszko Leybusiowicz (manifestant); Mosko Hoplikowicz [Mosko Hoplikowicz] (obywatel kraśnicki); "
            "Leybus Boruchowicz (starozakonny); Stanisław Graś Winiarz; Tomasz Tyrawski"
        ),
        "kategoria": "Protestacja / Manifest / Taksa",
        "opis_sprawy": "Trzy wpisy z października 1733 r.: 1) dokończenie protestacji Grzegorza Pilaszkiewicza i córki przeciw Franciszkowi Wietrzyckiemu o zniesławienie; 2) manifestacja Herszka Leybusiowicza przeciw Moskowi Hoplikowiczowi o asekurację przed wyjazdem do Warszawy i przywóz towaru; 3) taksa urzędowa granatowego kontusza z sukna ślisowskiego Stanisława Grasia Winiarza (pierwotnie Tomasza Tyrawskiego), zaprezentowanego przez Leybusa Boruchowicza (11 zł obniżone z powodu dziur do 5 zł).",
        "kwoty_i_podatki": "11 zł (pierwotna taksa kontusza) / 5 zł (taksa końcowa po uwzględnieniu dziur)",
        "transkrypcja": (
            "4v\n"
            "Wietrzyckiemu ktory protestancie zadał po dekrecie słowa niesłuszne żeś z tobą razy Nro 30 spał y gdzieś tego bękarta podział com ci go zrobił. Na co protestant z Corką swoią maią świadectwo.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta ante Festum Hedvigis et Teressae Proxima 1733\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Herszko Leybusiowicz omanifestował się przeciw Niewiernemu Moskowi Hoplikowiczowi Obywatelowi Kraśnickiemu ktory to manifestant wyjeżdżając w drogę do Warszawy dał na siebie pomienionemu Hoplikowiczowi Assekuracyą takową że jak prędko z Warszawy powróci to się z tobą w ktorymkolwiek Prawie rozprawię. A że zaś protestantowi konie zabrano w Warszawie lubo iednak zamałą kwotę musiał posłać nie tak za pieniądze jako z przymusu y nie prędko się z Warszawy powrócił tegoż pomienionego Hoplika powróciwszy w Kraśniku nie zastał. A ponieważ niew[ierny] manifestant powrócił się z Warszawy to się powinien był upomnieć Manifestantowey Małżonce o Summę czyli wszelką by była Oddała czyli nie, ale nieupomniawszy w drogę pojechał a nie wie Manifestant dokąd pojechał Hoplik, co Manifestant nazad swoy towar prawie wszytek przywiozł do Kraśnika mało co przedał w Warszawie.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 4ta Ipso Festo Sanctae Ursulae 1733 A[nn]o\n"
            "Przed tymże Urzędem prezentował Starozakonny Leybus Boruchowicz y do taxy przyniósł Kontusz Granatowy z Szmurem złotem sukna ślisowskiego Stanisława Grasia Winiarza otaxowany Zło: Nro 11, kotuch dużo przechodzony y naprawiany w każdym na swoim mieyscu otaxowany zło: 5 ten kotuch był Tomasza Tyrawskiego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "pag. 5",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Szyjowa Moskowiczowa [Niewierna Szyjowa Moskowiczowa]; "
            "Szymon Frankiewicz (burmistrz); Andrzej Sadowski (pisarz); "
            "Szymonowa Synkowiczowa; Frudzyna [Frudzyna?] (dziewczyna); Maciek; "
            "Matyasz Fruga (świadek); "
            "Pan Chodajowski [Pan Chodejowski?] (protestujący); "
            "Antoni Nowacki (pozwany); Małżonka Pana Chodajowskiego"
        ),
        "kategoria": "Wizja urzędowa / Protestacja",
        "opis_sprawy": "Dwa wpisy z przełomu października i listopada 1733 r.: 1) wizja studni przy winiarni na żądanie Szyjowej Moskowiczowej w sprawie wlanego dziegciu (zeznania Szymonowej Synkowiczowej o kwaterku dziegciu dla Maćka na smarowanie trzewików oraz Matyasza Frugi); 2) protestacja Pana Chodajowskiego przeciw Antoniemu Nowackiemu o najście domu, pobicie żony i zabranie pierzyny zastawionej na 24 zł (za rzekomy dług 12 zł).",
        "kwoty_i_podatki": "12 zł (dług); 24 zł (zastaw pierzyny)",
        "transkrypcja": (
            "5.\n"
            "Actum Crasnicij Coram Officio Consulari die Sabbathi ante Festum Omnium Sanctorum Proximo 1733 Anno\n"
            "Personaliter przed tymże Urzędem stanąwszy Niewierna Szyjowa Moskowiczowa żądała od Urzędu o Wizyą do Studni przy Winiarni w ktorą Studnią dziegdziu wlano. Na ktorey Wizyi byli Sławetny Szymon Frankiewicz B: K: i Andrzej Sadowski Pisarz ktorzy widzieli pod przysięgą na Urząd swoy że dziegiedz na wodzie w Studni był y wyciągać kazali to woda dziegdziem śmierdziała. Winiarz się dowiaduje kto by taki uczynił. Szymonowa Synkowiczowa zeznała że ma iż dała Frudzynej dziewczynie z pół kwaterka dziegdziu co dziewczyna prosiła od Maćka na smarowanie trzewikow będąc pytana taż Frudzyna gdzie ten dziegiedz podziała co dziewczyna wzięła powiedziała że stoi na oknie w szklance, kiedy widzi że do Winiarni idą pomienieni mężowie powiada że się wylał z okna na lod piwny co dobrze okno ścianę y na ziemi upatrowali ale nie było wylanego y po izbie nie było nic czuć dziegdziu choć w gorącości jako y sam Matyasz Fruga zaglądał do Studni y przyznał że o tym nie wiem y nie widziałem dziegdziu w Winiarni na com gotow sumieniem się poprawić gdyż się inaczej odwieść nie mogę jakom tego nie jest uczynił anim rozkazywał lać dziegdziu w studnią.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta Commemorationis Omnium Fidelium Defunctorum 1733 A[nn]o\n"
            "Przed tymże Urzędem z wielkim żalem stawiwszy się Pan Chodajowski solennie się protestował przeciw Uczciwemu Antoniemu Nowackiemu iż on przyszedłszy do domu protestanta bez bytności Jego żonę grabiąc ktora się wymawiała że jak moy mąż przyjedzie awprędce to odda. Ktory to protestant winien był Nowackiemu kochanego zł 12 a zagrabiwszy pierzynę zastawił w zł 24."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "pag. 5v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Pan Chodajowski; Małżonka Pana Chodajowskiego; Antoni Nowacki; "
            "Franciszek Wietrzycki; Antoni Wilgocki; "
            "Jmć Pan Administrator Klucza Kraśnickiego; "
            "Wojciech Rejek [Wojciech Rojek]; Grzegorz Pilaszkiewicz; "
            "Córka Grzegorza Pilaszkiewicza"
        ),
        "kategoria": "Dekret / Zniesławienie",
        "opis_sprawy": "Dokończenie protestacji Pana Chodajowskiego (popychanie żony i rozerwanie pierzyny) oraz obszerny wywód dekretowy w procesie Grzegorza Pilaszkiewicza i jego córki (żony Antoniego Wilgockiego) przeciwko Franciszkowi Wietrzyckiemu i Wojciechowi Rejkowi o obelgi słowne rzucane nawet przed obliczem Administratora Klucza Kraśnickiego i przy stole urzędowym.",
        "kwoty_i_podatki": "kary plag (odnoszone w dekrecie)",
        "transkrypcja": (
            "5v\n"
            "[...] swoy pierzyny tak [...], dwa razy żonę popychał iż się do piera z [...] jednego nie puściła.\n"
            "Sub Eodem Actu\n"
            "A ponieważ już prawie po finalnym dekrecie Urzędowym śmiał na pomówić Sław: Franciszek Wietrzycki że On po nieuczciwem [...] do prawa zaczął publikować a ponieważ to się z Inkwizycyi nie pokazało ani żadnego dokumentu z boiazni Bożey nie maią y Indycyali ten Franciszek Wietrzycki do czego się nie zna ani też Antoniowej Wilgockiey żadnego honoru nie brał lecz przy zasiadającym Osoblnego Urzędu Ludności Jmć Pana Administratora Klucza Kraśnickiego na ten czas w Kraśniku będącego. Chociaż by z [...] jakiego lub też podpiłey sprawy miał co przeciwko Antoniowej Wilgockiey wymówić w uszczerbieniu honoru. Teraz Sąd Ninieyszy sprawy z Ich Okoliczności wyrozumiawszy tudzież z ludzi wyrozumiawszy a ponieważ Opatrzny Woyciech Rejek którego ust wszelka wszczęta się okazyą y do Prawa ta akcya wynoryta się, ktory to jest Franciszek Wietrzycki y Rejek na ten czas mogli być pijanemi ktorych Sąd uwalnia od Obrazu Bożey gdyż strony obiedwie z Inkwizycyi jak strona aktorowa tak y pozwana słowami nieuczciwemi lżyły się publice nie tylko na ustroniu ale y przy urzędzie stante na stole Ukonorowanego Chrystusa Pana. Więc Rejkowi za niedowód Inkwizycyi to jest obmówienie naznacza się plag Nro 30. Panu Pilaszkiewiczowi za uczynienie Solenney protestacyi a niedowiedzenie y podczas kończenia tego sądu felkowanie pomienionego Franciszka Wietrzyckiego na ustępie będącego y przy sądzie corką Jego ktora trzewik zdjąwszy chciała mowiąc że o pysk biję. Tak tedy dyffamacye ażetamuje na ten Sąd..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "pag. 6",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz; Córka Grzegorza Pilaszkiewicza; Antoni Wilgocki; "
            "Franciszek Wietrzycki; Jan Borzęcki (administrator); "
            "Maciej Kapalski [Matyasz Kapalski] (mieszczanin urzędowski, aktor); "
            "Adam Sołoniak [Adam Sotsoniak?]; Antoni Szulciński [Antoni Szuleciński]; "
            "Szymon Dudek; Michał Sołoniak [Michał Sotsoniak?]"
        ),
        "kategoria": "Dekret / Protestacja cechowa",
        "opis_sprawy": "Dokończenie dekretu w sprawie Pilaszkiewiczów i Wilgockiego przeciw Franciszkowi Wietrzyckiemu (grzywny Sądowi i Dworowi, tydzień więzienia, publiczna deprekacja przy urzędzie oraz vadium po 4 grzywny i 4 niedziele więzienia, podpis administratora Jana Borzęckiego). Następnie protestacja Macieja Kapalskiego (szewca z Urzędowa) przeciw czeladnikom/młodszym kunsztu szewskiego kraśnickiego (Adamowi Sołoniakowi, Antoniemu Szulcińskiemu, Szymonowi Dudkowi i Michałowi Sołoniakowi) o zrzucenie obuwia w błoto na jarmarku, zabranie pary trzewików i pobicie.",
        "kwoty_i_podatki": "2 grzywny od Pilaszkiewicza i córki + tydzień więzienia; 2 grzywny od Wietrzyckiego; vadium: 4 grzywny Dworowi, 4 stronie, 4 Sądowi i 4 niedziele więzienia; 6 gr (cena za obuwie)",
        "transkrypcja": (
            "6.\n"
            "[...] aby Pan Grzegorz z Corką swoją dał grzywien dwie Sądowi co in[...] na samok skazani grzywien dwie y więzienia tydzień siedzieć ktorego więzienia nie wynidą poki satysfakcyi w grzywnach nie uczyni tak Dworowi jako Sądowi. Totidem Franciszek Wietrzycki ma dać tak grzywien tak y więzienia siedzieć a po wyjściu z więzienia lub co instanter aby publiczną przy Urzędzie deprekacyą uczynił Panu Pilaszkiewiczowi primo Oycu y stryiom tudzież y mężowi wespól z Małżonką Antoniego Wilgockiego. Vadia zaś na potym któraby strona stronie okazyą dać miała ta strona ma dać grzywien nieodpuszczonych per tertiam partem Dworowi 4 Parti 4 Sądowi 4 y więzienia za szkodę Niedziel 4 siedzieć.\n"
            "Ten dekret ręką swoią dla wiary podpisuię ja Jan Borzęcki Adm.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta post Festum Sancti Martini Episcopi 1733 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Uczciwy Maciej Kapalski solennie się protestował przeciw młodszym kunsztu szewskiego ktory to pomieniony Maciej Kapalski od swego towaru dał gr 6. Ciż młodsi pretendując więcey od tego wozu pomienionemu Kapalskiemu towar Jego w błoto zrzucili z głowy włosy obdarli przy ktorym hałasie zginęło par trzewikow dwie Jemu, czapkę z głowy zdarli celowano towar y głowę zbili a Michał Sołoniak butami w głowę bił y o robotę swoię własną pomieniony Kapalski w Cechu dla znania roboty złożył ktory to protestant iterum atque iterum protestował się że ciż pomienieni młodsi to jest Adam Sołoniak, Antoni Szulciński i Szymon Dudek y Michał Sołoniak w Jarmarku pozbawili y do szkody omieszkania konfuzyi ciężkiey jako złoczyńcę jakiego przyprowadzili na co protestant świadectwo ma."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "pag. 6v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Matyjasz Kapalski [Kazimierz Kapalski / Maciej Kapalski]; "
            "Jan Jaśkowski [Jan Szałkowski?] (świadek); "
            "Kazimierz Ambrozek (świadek); "
            "Łukaszowa Więcorkowa (świadek); "
            "Adam Sołoniak; Michał Sołoniak; "
            "Jmć Pan Administrator; Urzędowianie; Bracia Kunsztu Szewskiego Kraśnickiego"
        ),
        "kategoria": "Inkwizycja / Dylacja",
        "opis_sprawy": "Trzy zaprzysiężone zeznania świadków na żądanie Matyasza Kapalskiego (mieszczanina urzędowskiego): 1) Jan Jaśkowski zeznał o szarpaniu za głowę, urwaniu pary trzewików i biciu przez Adama Sołoniaka; 2) Kazimierz Ambrozek potwierdził zrzucenie roboty w błoto i skargę przed Administratorem o czapkę; 3) Łukaszowa Więcorkowa zeznała o targaniu za czuprynę przez obu Sołoniaków i zniknięciu pary trzewików. Na końcu dylacja w sporze między mieszczanami urzędowskimi a cechem kraśnickim.",
        "kwoty_i_podatki": "6 gr (zapłacone przez Kapalskiego)",
        "transkrypcja": (
            "6v\n"
            "Sub Eodem Actu Mio: Urz:\n"
            "Na Instancyą Uczciwego Matyasza Kapalskiego wysłuchana jest Inkwizycya. 1mus Uczciwy Jan Jaśkowski sub Juramento pectorali recognovit: mając robotę alias szewską oddałem przeszchowe do Cechu y inszą powinność także y brat moy oddał, przyszedłszy do Matyaszka Kapalskiego także y On oddał gr 6 a Oni się upominali o drugie gr 6 co tenże Kapalski exkurował się że nie mam niczego przy sobie tylko moia robota, wtym nieczekając na Jego wymowę urwali mu parę trzewikow co On oddawszy gr 6 poszedł za trzewiki wtym Oni szarpając się zrzucili Kapalskiemu robotę z drążkiem y czapkę z głowy zrucili Jemuż y po jarmarku bez czapki chodził y tom widział że Adam Sołoniak czeladnik po ramię bił.\n"
            "2dus Testis Uczciwy Kazimierz Ambrozek sub Juramento pectorali recognovit haec formalia co y Uczciwy Jan Jaśkowski jako zrzucono robotę z drążka w błoto skalano y bez czapki chodził jako jaki złoczyńca. Uczciwy Kazimierz Kapalski y przed Jmć Panem Administratorem uskarżali się o zgubę czapki y o towar wziąwszy Sołoniakowi czapkę y oddał Kapalskiemu mowiąc aby poty nosił poki wieczora jego nie będzie wyszedłszy od Pana Administratora wydarł czapkę Sołoniak a Jego czapkę wynalazszy oddali.\n"
            "3tia Uczciwa Łukaszowa Więcorkowa recognovit że widziała Sołoniaków obydwóch co za czuprynę targali y Michał butami bił y w tym hałasie trzewików zginęła mi para trzewikow.\n"
            "Sub Eodem Actu\n"
            "Ratione pobicia szkody Panów Mieszczanów Urzędowskich z Bracią Kunsztu Szewskiego Kraśnickiego daie się dylacyą do Piątku blisko przyszłego aby strony obiedwie bez żadnych dylacyi Sądu z gotowością stawali ktora strona ma dowody [...] y aby pod temi terminami bez pozwow obiedwie strony stawały."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "pag. 7",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Kazimierz Ambrozek (protestujący); "
            "Szymon Dudkowski [Szymon Dudek] (pozwany); "
            "Matyjasz Kapalski (aktor); "
            "Adam Sołoniak; Michał Sołoniak; Antoni Szuleciński"
        ),
        "kategoria": "Protestacja / Dekret cechowy",
        "opis_sprawy": "Dwa wpisy z listopada 1733 r.: 1) protestacja Kazimierza Ambrozka przeciw Szymonowi Dudkowskiemu za publiczne zarzucenie przy urzędzie oszustwa przy sprzedaży cebuli, co obrażało cały Cech Szewski; 2) dekret w sprawie Matyasza Kapalskiego przeciw braciom kunsztu szewskiego kraśnickiego (Adamowi i Michałowi Sołoniakom, Antoniemu Szulecińskiemu i Szymonowi Dudkowi) — grzywny dla aktora, Sądu i Dworu, 3 dni więzienia, zwrot pary trzewików oraz deprekacja.",
        "kwoty_i_podatki": "Adam Sołoniak: po 2 grzywny akt. i Sądowi; Michał Sołoniak: po 2 grzywny akt., Sądowi i Dworowi; Antoni Szuleciński: 1 grzywna akt. i Sądowi; Szymon Dudek: 1 grzywna",
        "transkrypcja": (
            "7.\n"
            "Sub Eodem Actu\n"
            "Iterum uczynił Uczciwy Kazimierz Ambrozek solenną protestacyą przeciw Uczciwemu Szymonowi Dudkowskiemu który to protestanto[wi] zadał przy Urzędzie Kraśnickim jako w marnym wianku cebuli sadził y publice wybierał zwijacz oberwany [...] robotę cybularzow y jakoby miał przepraszać Cech Urzędowski Kunsztu Szewskiego tudzież Urząd [...] do dziecka Urzędowskiego y solenniter przepraszać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria 6ta post Festum Sancti Martini Episcopi 1733 Anno\n"
            "W Sprawie y Akcyey między między Mieszczaninem Urzędowskim to jest Uczciwym Matyaszem Kapalskim Aktorem a Pozwanemi Uczciwemi Bracią Kunsztu Szewskiego to jest Bracią Osobami Sołoniakami y Antonim Szulecińskim a ponieważ się pokazało z Inkwizycyi y Juramentu przy Braci Kunsztu Szewskiego Kraśnickiego Sąd tedy między stronami zważywszy ich tak pobicie Aktora szkodę jak też omieszkania y nie przedanie towaru swego przez pozwanych to nakazuie aby pozwani Aktorowi dali każdy z swey strony Adam Sołoniak aby dał Stronie Aktorowey Grzywien Nro 2 Sądowi Grzywien Nro 2 Michał Sołoniak aby dał Aktorowi Grzywien Nro 2 Dworowi też Grzywien Nro 2 Sądowi też Grzywien Nro 2, Antoni Szuleciński ma dać Grzywnę jedną Aktorowi Sądowi 1, a Sołoniacy zaś mają zaś trzewiki Aktorowi oddać parę iedną. Więzienia maią siedzieć po trzy dni aby jarmarku nie rozpraszali y owszem aby zagodzili z którego więzienia nie wynidą poty nie oddadzą tak Aktorowi jak y Sądowi. Szymon Dudek ma także dać Grzywnę jedną per medium Parti et Judicio wyszedłszy z więzienia aby deprekacyą Aktorowi przy Urzędzie solenną uczynili."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "pag. 7v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Franciszek Kosidło (rękojemca); Andrzej Synkowicz (rękojemca); "
            "Szymon Dudek [Szymon Dudkowicz] (pozwany); "
            "Tomasz Marszałek (radca stary, mieszczanin urzędowski); "
            "Kazimierz Ambrozek (cechmistrz urzędowski); "
            "Franciszek Ilinkowicz [Franciszek Ilnikiewicz / Jelinkiewicz] (brat szewski urzędowski); "
            "Kazimierz Wysocki; Andrzej Niedoszewa (mieszczanin urzędowski)"
        ),
        "kategoria": "Rękojemstwo / Deprekacja i ugoda",
        "opis_sprawy": "Dwa wpisy z poniedziałku po św. Stanisławie Kostce 1733 r.: 1) rękojemstwo Franciszka Kosidły i Andrzeja Synkowicza za Szymona Dudka z więzienia w sprawie o wianek cebuli; 2) uroczysta deprekacja Szymona Dudkowicza wobec Kazimierza Ambrozka (w obecności deputowanych z Urzędowa: Tomasza Marszałka i Franciszka Ilinkowicza), w której przyznał się do pomyłki, wskazując na Kazimierza Wysockiego jako winnego, i zobowiązał się zapłacić 3 zł 15 gr kosztów.",
        "kwoty_i_podatki": "3 zł 15 gr (półczwarta złotego za koszta i fatygę)",
        "transkrypcja": (
            "7v\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da post Festum Sancti Stanislai Kostka 1733 Anno\n"
            "Przy tymże Urzędzie dwóch Mężow Stanowszy Sławetni Franciszek Kosidło Ławnik Andrzej Synkowicz ktorzy wyręczyli Uczciwego Szymona Dudka z więzienia y jako Onegoż maią stawić pomienionego Szymona Dudka do sprawy o zadanie złodziejstwa wianka cebuli Mieszczaninowi Urzędowskiemu którego to inquantum gdyby nie stawili to się sami więzienie osiadać maią pomienieni ktorzy ręczyli.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Feria 2da post Festum Sancti Stanislai Kostka 1733 A[nn]o\n"
            "Przed tymże Urzędem Przysięgłym Kraśnickim przy prezencyi Sławetnych Panów primario Tomasza Marszałka Radcy Starego y Mieszczanina Miasta Urzędowa tudzież przy Sławetnych Kazimierzu Ambrozku, Franciszku Ilinkowiczu Braci Kunsztu Szewskiego solenną deprekacyą uczynił Uczciwy Szymon Dudkowicz Sław: Kazimierzowi Ambrozkowi quondam Cechmistrzowi o zadanie wianka cebuli wybierania z rzeczą przez parobków cybularskich, a że zaś pomieniony Szymon Dudkowicz omylił się że zadał pomienionemu Sław: Ambrozkowi którego to cebuli ukradzenie wianka na Niego się nie pokazało (gdyż się omylił) ale na U: Kazimierza Wysockiego ten wianek cebuli [...] że jego z koni widział także And[rzej] Niedoszewa Mieszczanin Urzędowski jako wytężano wianek cebuli. Z czego przy pomienionym Urzędzie U: Szymon Dudek publiczną deprekacyą uczynił jako już wszyscy wyrażono. Co pomienieni dwaj odebrali per medium za koszta y fatygę pierwszą a drugą deklarował oddać nazajutrz po świcie SSS Trzech Królów zło 3/15 excepto innych kosztów ktore miał przy komplanacyi darować."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "pag. 8",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Franciszek Kosidło (ławnik, komplanator); Józef Łaszkowicz (ławnik, komplanator); "
            "Jan Morel (ławnik, komplanator); Mikołaj Grzymek (szafarz, komplanator); "
            "Tomasz Marszałek (deputat z Urzędowa); Franciszek Ilinkowicz (deputat z Urzędowa); "
            "Kazimierz Ambrozek (deputat z Urzędowa); Szymon Dudek; "
            "Andrzej Zdybiowicz (burmistrz obejmujący); Szymon Marszałek (burmistrz ustępujący); "
            "Andrzej Sadowski (pisarz); Józef Jasek [Józef Jasiek?]; Stanisław Bielanek [Stanisław Bielan?]"
        ),
        "kategoria": "Komplanacja / Elekcja prezydencji / Protestacja",
        "opis_sprawy": "Dokończenie komplanacji w sprawie urzędowskiej z własnoręcznymi podpisami komplanatorów (F. Kosidło, J. Łaszkowicz, J. Morel, M. Grzymek) oraz znakami krzyża deputowanych z Urzędowa (T. Marszałek, F. Ilinkowicz, K. Ambrozek). Następnie dopisek o przekazaniu prezydencji Andrzejowi Zdybiowiczowi przez Szymona Marszałka (29 XI 1733) oraz wyblakła protestacja Andrzeja Sadowskiego i Józefa Jaska przeciw Stanisławowi Bielankowi (przed św. Mikołajem 1733).",
        "kwoty_i_podatki": "2 grzywny Sądowi i 3 dni więzienia; 3 zł 15 gr (zapisane w kwitacji)",
        "transkrypcja": (
            "8.\n"
            "[...] na którą komplanacyą zasiadało czterech Mężow Sław. Franciszek Kosidło, Jozef Łaszkowicz Ławnicy, Jan Morel Ławnik y Mikołay Grzymek Szafarz, grzywnę dwie Sądowi y więzienia trzy dni siedzieć.\n"
            "Na co jako tę sprawę między pomienionym Ambrozkiem [...] zagodzili będąc komplanatorami na to się podpisuiemy:\n"
            "Franciszek Kosidło Ław:\n"
            "Jozef Łaszkowicz Ław:\n"
            "Jan Morel\n"
            "Mikołay Grzymek\n"
            "My zaś będąc deputowani z Miasta Urzędowa podpisuiemy swemi rękami znaki krzyża świętego jako nam się stało zadość w deprekacyi y zaręczeniu Sław: jako zaś odda Szymon Dudek zło: Nro 3/15 po SSS Trzech Królach a osobliwie Kazimierz Ambrozek kwitować ze wszystkich pretensyi powinien Jego.\n"
            "Tomasz Marszałek (+)\n"
            "Franciszek Ilinkowicz (+)\n"
            "Kazimierz Ambrozek (+)\n"
            "Dnia 29 9bris Odebrał Sławetny Andrzej Zdybiowicz Prezydencyą od Sławetnego Szymona Marszałka.\n"
            "Eodem Die et Anno Sub Actu Feria 4ta ante Festum Sancti Nicolai Episcopi 1733 Anno\n"
            "Przed tenże Urząd personaliter stanąwszy Sławetny [...] Andrzej Sadowski [...] Józef Jasek [...] solennie się protestowali przeciw Uczciwemu Stanisławowi Bielankowi [...]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "pag. 8v",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Pan Wietrzycki; Ławnicy; "
            "Augustyn Piotrowczyk (aktor); "
            "Stanisław Kilianek [Stanisław Jelianek / Lelianek] (pozwany); "
            "Małżonka Stanisława Kilianka; Pan Wójt"
        ),
        "kategoria": "Dekret / Zatarg i pobicie",
        "opis_sprawy": "Dokończenie wyblakłego wpisu z pag. 8 oraz dekret z 4 XII 1733 r. (św. Barbary) w sprawie między Augustynem Piotrowczykiem a Stanisławem Kiliankiem o zabicie świni (brak dowodu na pobicie świni — potwierdzone wizją wójtowską) oraz o pobicie pijanego Piotrowczyka w sadzie przez Kilianka. Sąd nakazuje Piotrowczykowi 3 zł i 2 grzywny za tłuczenie świni na podwórzu, a Kiliankowi 3 zł dla Piotrowczyka za pobicie i grzywny do Zakrystii oraz Bractwa.",
        "kwoty_i_podatki": "3 zł (Piotrowczyk Kiliankowi) + 2 grzywny; 3 zł (Kilianek Piotrowczykowi) + 1 grzywna do Zakrystii i Bractwa + 2 grzywny Sądowi",
        "transkrypcja": (
            "8v\n"
            "[Wpis wyblakły u góry:] [...] y przy [...] swojej jako [...] nie [...] podstępem [...] Pan Wietrzycki y Ławnicy [...] słusznie osądzą y nie [...] oglądał się [...] na co świadectwo maią.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta Ipso Festo Sanctae Barbarae V: et Mar: 1733\n"
            "W Sprawie y Akcyey między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym Stanisławem Kiliankiem z stron obydwoch będąc pozwanym z iedney strony od U: Augustyna Piotrowczyka z drugiey strony od Urzędu Woytowskiego o zatłuczenie świni albo zafasowanie co się z Inkwizycyi nie pokazało aby miał Piotrowczyka bić tylko posowat [...] ktorych to świni było kilkoro w kupie. Z czego Sąd nie maiąc dokumentu należytego z czego ta świnia miała ochronę gdyż iż Wizya Urzędna z Woytowskiego Urzędu oglądali w ktorey świni żadnego razu potykanego nie widzieli. Sąd unikając obrazy Bożey Kilianka y Małżonki Jego aby nie przysięgali nakazuie że aby dał Augustyn Piotrowczyk zło: 3 Kiliankowi. Kilianek zaś ma dać za to że się ważył zautować świnię na podwórzu Augustyna Piotrowczyka ma dać co instanter grzywien dwie.\n"
            "Za pobicie zaś Aktora pijanego napadłszy w sadzie [...] zamiast wyjścia do chałupy jako sąsiada plecy zbili jako iest w obdukcyi zapisano jako się sami dobrowolnie przyznali żeśmy Augustyna Piotrowczyka mogli uderzyć zechowa albo trzy razy. Za ktore pobicie y koszta cierpliwości maią dać U: Augustynowi grzywien 3 to iest Kilianek..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "pag. 9",
        "data_rok": "1733",
        "osoby_i_podmioty": (
            "Stanisław Kilianek; Małżonka Stanisława Kilianka; Augustyn Piotrowczyk; Pan Wójt; "
            "Samuel Wierzbowski (ekonom generalny Ordynacji Zamoyskiej); "
            "Mikołaj Przepada [Pracowity Mikołaj Przepada] (mieszkaniec wsi Budzynia, aktor); "
            "Małżonka Mikołaja Przepady; Adam Sołoniak (aktor); Małżonka Adama Sołoniaka; "
            "Grzegorz Kępa (pozwany)"
        ),
        "kategoria": "Dekret / Apelacja / Sprawa o kradzież",
        "opis_sprawy": "Dokończenie dekretu w sprawie Piotrowczyka z Kiliankiem (nakaz grzywny do Zakrystii i Bractwa oraz Sądowi, przeprosiny za słowa przeciw Panu Wójtowi i apelacja Kilianka do Samuela Wierzbowskiego, ekonoma generalnego Ordynacji Zamoyskiej). Następnie sprawa Mikołaja Przepady ze wsi Budzynia i Adama Sołoniaka z małżonkami przeciw Grzegorzowi Kępie o chusty pokradzione, które odnalazły się u pozwanego.",
        "kwoty_i_podatki": "1 grzywna do Zakrystii i Bractwa; 2 grzywny nieodpuszczone; tydzień więzienia w ratuszu",
        "transkrypcja": (
            "9.\n"
            "[...] i grzywnę do Zakrystyi y Bractwa grzywnę jedną Sądowi ma dać na koniec grzywien dwie nieodpuszczonych. Za to zaś że się wymówił z ktorey że rałożyć go miał [...] Sąd Woytowski z [...] na niego posyłał Pan Woyt y wymowił się słowy takowemi że mnie nie słusznie sądziliście y inne słowa jakoż y Inkwizycya pokazała nakazujemy Ninieyszym dekretem aby dał Kilianek grzywnę jedną y deprekacyą Woytowskiemu Sądowi y ławie uczynić ma w Ratuszu a inquantum by zaś miał być upartym temu dekretowi zadość nie chciał uczynić ma siedzieć Więzienia tydzień za kłótnię dotąd poki się nie zaręczy jako zadość Dekretowi uczyni. Salua zaś złodziejstwa ktore zadała Jego Małżonka Kiliankowa Augustynowi maią mu słowem przy ludziach godnych w domu Aktorow pozwani wrócić. Tym Dekretem strona pozwana nie kontentowała się ale sobie appellowała do Wielmożnego Jmci Pana Samuela Wierzbowskiego Ekonoma Generalnego Ordynacyi Zamoyskiey. Aktor zaś kontentował się aby in loco loci ta sprawa zagodziła się była.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 6ta ante Festum Sanctae Luciae Proxima 1733 Anno\n"
            "W Sprawie y Akcyey między Pracowitym Mikołajem Przepadow ze Wsi Budzynia y Małżonką Jego wespoł z Adamem Sołoniakiem y Małżonką Jego. Według Inkwizycyi opisanych ratio[ne] chust pokradzionych Adamowi Sołoniakowi ktore chusty za Inkwizycyami jakoby się miały znajdować u Grzegorza Kępy. Więc Sąd niechcąc do Juramentu przywodzić Stron obydwoch nakazuiemy Ninieyszym dekretem aby Grzegorz Kępa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "pag. 9v",
        "data_rok": "1733–1734",
        "osoby_i_podmioty": (
            "Grzegorz Kępa; Jadwiga [Pracowita Jadwiga]; "
            "Mikołaj Przepada; Adam Sołoniak; "
            "Szymon Frankiewicz (burmistrz obejmujący); Andrzej Zdybiowicz (burmistrz ustępujący); "
            "Kazimierz Ambrozek (mieszczanin urzędowski, protestujący); "
            "Synowie Kazimierza Ambrozka; Szymon Dudkowski [Szymon Dudek] (pozwany)"
        ),
        "kategoria": "Dekret / Kwitacja / Elekcja prezydencji / Protestacja",
        "opis_sprawy": "Cztery wpisy z grudnia 1733 r. i stycznia 1734 r.: 1) dokończenie dekretu nakazującego Grzegorzowi Kępie oddać 7 chust oraz zapłacić 2 grzywny Sądowi, z zachowaniem pretensji do pracowitej Jadwigi; 2) kwitacja odbioru 7 chust podpisana krzyżykami przez Mikołaja Przepada i Adama Sołoniaka; 3) objęcie prezydencji przez Szymona Frankiewicza od Andrzeja Zdybiowicza (31 XII 1733); 4) protestacja Kazimierza Ambrozka (z Urzędowa) przeciw Szymonowi Dudkowskiemu o złożenie 3 zł 15 gr z komplanacji do sekwestru zamiast oddania bezpośrednio.",
        "kwoty_i_podatki": "2 grzywny Sądowi od Grzegorza Kępy; 7 chust; 3 zł 15 gr (półczwarta złotego w sekwestrze)",
        "transkrypcja": (
            "9v\n"
            "[...] według pomienionego spisu chust y do więzienia tego dnia [...] aby oddał za chusty y koszule ktorych siedm oddał mówi Sołoniakowi niechcąc obrazy Bożey czynić między obiema stronami aby będąc młodemi ludźmi y krewnemi swemi podeyrzanemi nie byli, ktoremu to Grzegorzowi salua się zostawia Jadwigą Pracowitą ktorego to Grzegorza czyli winna czyli nie obwiniła. Sądowi zaś tenże Grzegorz ma dać Grzywien dwie co instanter y Aktorow aby instanter oddał co jest w dekrecie naznaczone y przeprosić powinien Aktorow a inquantum by zaś zadość nie uczynił zadość kończenia ma siedzieć poty poko nie odda tak Sądowi tudzież y Aktorom.\n"
            "Sub Eodem Actu\n"
            "Stało się zadość z życiem moim według dekretu naznaczonego com odebrał ktorych siedm na co się podpisuiemy jako pisać nieumiejący kładę znak krzyża świętego:\n"
            "Mikołay Przepad (+)\n"
            "Adam Sołoniak (+)\n"
            "Dnia Ostatniego Grudnia Odebrał Sław Pan Szymon Frankiewicz Prezydencyą Odebrał od Sław: Andrzeja Zdybiowicza na Niedziel 4.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 3tia post Epiphanias Proxima 1734 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Kazimierz Ambrozek Mieszczanin Urzędowski Kunsztu Szewskiego z Bracią tegoż Kunsztu y synami swemi solennie się protestował przeciw Uczciwemu Szymonowi Dudkowskiemu Mieszczaninowi Kraśnickiemu kunsztu także szewskiego iż On według Complanacyi zadość w Kraśniku uczynioney zadość nie uczynił w Oddaniu półczwarta złotych ale je do sekwestru Urzędowego oddał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "pag. 10",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Kazimierz Wysocki; Kazimierz Ambrozek; "
            "Jmć Pan Administrator Klucza Kraśnickiego (manifestant); "
            "Kazimierz Barankowicz (pozwany); "
            "Mikołaj Okun [Mikołaj Okun] (aktor); Michał Grymuta (pozwany); "
            "Stanisław Sidaczyk [Stanisław Sidacki] (świadek)"
        ),
        "kategoria": "Protestacja / Kontumacja / Dylacja / Inkwizycja",
        "opis_sprawy": "Cztery wpisy ze stycznia 1734 r.: 1) dokończenie protestacji w sprawie sekwestru i oczyszczenia się w cechu Kazimierza Wysockiego z wianka cebuli; 2) manifestacja Administratora Klucza Kraśnickiego przeciw Kazimierzowi Barankowiczowi za niestawiennictwo i zniewagę strzelców leśnych (kara 2 grzywien i 2 dni więzienia); 3) dylacja w procesie Mikołaja Okunia przeciw Michałowi Grymucie o zadanie złodziejstwa i zwołanie wszystkich braci kunsztu szewskiego; 4) początek zeznania na instancję Michała Grymuty o słowach Mikołaja Okunia wypowiedzianych przed pustą kamienicą w obecności Stanisława Sidaczyka.",
        "kwoty_i_podatki": "2 grzywny (paenas duas marcarum per medium Parti et Judicio) i 2 dni więzienia",
        "transkrypcja": (
            "10.\n"
            "[...] ktore półczwarta złotych do rąk będą poki się w Cechu nie oczyści z ukradzenia wianka cebuli Uczciwy Kazimierz Wysocki w Cechu Kunsztu Szewskiego y jaki dekret potka tegoż Wysockiego Cechowy. Oto się iterum atque iterum protestował o swe niewinne koszta y omieszkania przez Uczciwego pomienionego Kazimierza Wysockiego.\n"
            "Actum Crasnicij Coram Officio Consulari Feria 2da post Dominicam 2dam Epiphaniarum 1734\n"
            "Przed tymże Urzędem Jmć Pan Administrator Klucza Kraśnickiego Manifestował się przeciw Uczciwemu Kazimierzowi Barankowiczowi iż on za dwoma pozwami nie stanął do sądu o zniewagę leśnych strzelców do niego na exekucyą zesłanych ktorym zamiast oddania tego nie tylko w domu ale y na publicznych mieyscach słowy nieuczciwemi beształ na co świadectwo jest. In cujus contumaciam decernitur paenas duas marcarum per medium Parti et Judicio y więzienia dwa dni siedzieć.\n"
            "Sub Eodem Actu\n"
            "W Sprawie y Akcyey między Sławetnym Mikołajem Okuniem a między Sław: Michałem Grymutą ato ratione różnych pretensyi y zadania złodziejstwa w stęwach Grymucie zadanych Sąd daie dyllacyą do dnia jutrzejszego aby wszyscy Bracia Kunsztu Szewskiego stawali z rana po mszu przy ktorych braci aby był porachunek co ktorzy został winien tak Sław Mikołay Okun jako Michał Grymuta pod temi terminami aby bez pozwow stawali z dokumentami przy braci prezentowanemi ktorym braci aby posłał Pan Cechmistrz cechę aby się zeszli do Ratusza Starego.\n"
            "Sub Eodem Actu\n"
            "Na instancyą Sławetnego Michała Grymuty wysłuchana iest Inkwizycya że idąc do kościoła przed kamienicą pustą powiedział Sław Mikołay Okun przed Sław Stanisławem Sidaczykiem..."
        ),
        "link_swa": LINK_SWA,
    },
]

with open("/home/ubuntu/workspace/Gen/main_data_j30_part1.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do main_data_j30_part1.json")
