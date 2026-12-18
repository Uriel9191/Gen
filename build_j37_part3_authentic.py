#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 3 (skany #51–#75 z 482)
Autentyczne transkrypcje dyplomatyczne całych stron i metadane.
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 51,
        "pagina": "fol. 24v",
        "data_rok": "1757 (1–4 VIII)",
        "osoby_i_podmioty": "Andrzej Mazurkiewicz [Marczewicz? / Marcowicz?] (Uczciwy bednarz); Michał Ignacy Krzywicki (Sławetny wójt kraśnicki); Szymon Frankiewicz (Sławetny pisarz przysięgły kraśnicki); Łukasz Krzeszowski (Sławetny burmistrz); Jan Szubertowski (Sławetny ławnik); Szymon Koszowski [Kroszowski?] (Sławetny ławnik); Antoni Ostrowski (Uczciwy magister kunsztu zegarmistrzowskiego, manifestant); Adam Radła (Sławetny ławnik i mieszczanin kraśnicki, pozwany)",
        "kategoria": "Nadanie gruntu / Manifestacja o pobicie",
        "opis_sprawy": "Dokończenie nadania placu bednarzowi Andrzejowi Mazurkiewiczowi (w obecności magistratu) oraz początek manifestacji z 4 VIII 1757 r. (czwartek przed Przemienieniem Pańskim) zegarmistrza Antoniego Ostrowskiego (sprowadzonego do naprawy zegara konwentu kraśnickiego) przeciw ławnikowi Adamowi Radle o pobicie w jego domu.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "24v\n"
            "należy temuż wyży wyrażonemu uci-\n"
            "wemu andrzeiowi mazurkiewiczowi na\n"
            "który alias nadaniu byli: Sławet:\n"
            "Michał Ignaci krzywicki Woyt kras:\n"
            "P. K: sławet: szymon Frankiewicz R. K:\n"
            "Łuk: krzeszowski, sławet Jan szubertowski,\n"
            "sławet: szymon kroszowski którzy według\n"
            "prawa oddali.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria Quinta\n"
            "ante Festum Transfigurationis Domini\n"
            "nostri Jesu Xti proxima 1757.\n\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy antoni ostro-\n"
            "wski konsztu Zugarmistrzowskiego magis-\n"
            "ter sprowadzony na robotę do reparacyi\n"
            "zegaru od konwentu kras: ktory się ma-\n"
            "nifestuie przeciwko sławet adama rad-\n"
            "ła Ław: y mieszczanina kras: który zapo-\n"
            "mniawszy Rygoru Prawa, a że sprowadziw-\n"
            "szy do domu swego manifestanta bez żad-\n"
            "ney daney racyi manifestantowi dwa razy\n"
            "dał policzek y po tym w klubo stłukł go tak\n"
            "że uderzył w gembę dwa razy o ziemie ma-\n"
            "nifestanta uderzył y o pawę gdy się ma-\n"
            "nifestant przyszedłszy do gospody pytał się\n"
            "kto mi zegar zrzucił y z tey okazyi sławet\n"
            "adama"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 52,
        "pagina": "fol. 25r",
        "data_rok": "1757 (4–5 VIII)",
        "osoby_i_podmioty": "Antoni Ostrowski (Zegarmistrz, manifestant); Adam Radła (Ławnik, pozwany); Beruś Szymonowicz (Starozakonny obywatel kraśnicki); Faweł [Paweł?] (Starozakonny z matką); Paweł Szachnowicz [Szacknowicz?] (Sąsiad); Antoni Pilaszkiewicz (Sławetny); Stanisław Bryszkiewicz (Sławetny burmistrz kraśnicki); Jan Szubertowski (Sławetny ławnik); Szymon Krzeszowski (Sławetny ławnik); Michał Grymar? [Kruman?] (Sławetny burmistrz dawny); Mikołaj Biegaj (Sławetny burmistrz dawny); Matyasz Fruga (Uczciwy)",
        "kategoria": "Manifestacja / Wizja gruntu",
        "opis_sprawy": "Dokończenie manifestacji zegarmistrza Antoniego Ostrowskiego przeciw Adamowi Radle oraz wizja z 5 VIII 1757 r. (wigilia Przemienienia Pańskiego) gruntu starozakonnego Berusia Szymonowicza przy studni i placu Pawła Szachnowicza (22 łokci szerokości, schodzący klinem) w obecności burmistrza Stanisława Bryszkiewicza i starszych mieszczan.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "24 [przekreślone]  25\n"
            "adama radła manifestanta pobił w czym\n"
            "manifestant szukając sprawiedliwosci\n"
            "pobicia swego y Dyzchonoru Iterum atque\n"
            "Iterum manifestat et protestat.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria 6ta\n"
            "In vigilia Transfigurationis Domini\n"
            "nostri Jesu Christi anno 1757.\n\n"
            "Wizyia Gruntu starozakonnego Beru-\n"
            "sia szymonowicza obywat: kras: który\n"
            "maiąc krzywdę przy urzęd: przeszły wed-\n"
            "ług Jntromissyi starozakonnemu Fawłowi [Pawłowi?]\n"
            "oraz z matką swoią grunt wyży wyrażonego\n"
            "Berusia szymonowicza zaięli. od studny Be-\n"
            "rusia szymonowicza przy którey studni wirz-\n"
            "ba dawna która wirzba w między sadzona\n"
            "od pół wirzby takiey wymierzony plac u Be-\n"
            "rusia szymonowicza 22 do okapu Pawła\n"
            "szacknowicza wzdłuż zaś do goscinca\n"
            "publicznego przy goscincu łokci 7.\n"
            "ponieważ ten grunt klinem schodzi\n"
            "na którey wizyi byli sławet: mężowie\n"
            "antoni Pilaszkiewicz Stanis-\n"
            "ław Bryszkiewicz Bur: kras: sławet Jan\n"
            "szubertowski Ław kras: szymon krze-\n"
            "szowski Ław: k: Przedawca jako Jego rodzi\n"
            "przedał to Jest sławet michał Grymar [Kruman?] L. D.\n"
            "sławet mikołay Biegay Burm Daw: który\n"
            "uciwy matyasz Fruga m: k: według"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 53,
        "pagina": "fol. 25v",
        "data_rok": "1757 (5–6 VIII)",
        "osoby_i_podmioty": "Beruś Szymonowicz (Starozakonny); Paweł Szachnowicz [Szacknowicz?] (Sąsiad); Michał Krzywicki (Sławetny wójt kraśnicki, manifestant); Andrzej Kosecki (Jegomość Pan, pozwany)",
        "kategoria": "Wizja gruntu / Manifestacja o wiolencję",
        "opis_sprawy": "Dokończenie wizji placu Berusia Szymonowicza (22 łokci w pół wierzby do okapu Pawła Szachnowicza) oraz początek manifestacji z 6 VIII 1757 r. (sobota przed św. Wawrzyńcem) wójta Michała Krzywickiego przeciw JP Andrzejowi Koseckiemu o odmowę przyjęcia 34 złt złożonych w urzędzie i czynienie gwałtu w jego domu.",
        "kwoty_i_podatki": "34 złt",
        "transkrypcja": (
            "25v\n"
            "według sumnienia zeznali y ten plac wy-\n"
            "mierzyli jako zdawna Jest ograniczony.\n"
            "że dwadziescia y dwa Łokci ciągnie się w\n"
            "put wirzby y zakonczyły się do okabu Paw-\n"
            "ła szacknowicza.\n\n"
            "Actum In Officio Composito\n"
            "Jurato Crasn: Sabbato Ante Fe-\n"
            "stum S. Laurentii proxima 1757 Ao\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Jacnie Sławt Michał Krzywicki Woyt\n"
            "Krasn: Solennie się Manifestował przeciw Jmd\n"
            "Jędrzeia Koseckiego oto Iż będąc Winnym\n"
            "Zacnie Sł: Manifestant złt 34 Jmci Jędrzeio-\n"
            "wi Koseckiemu Według Porachunku Który Kwo-\n"
            "tę oddawał w Urzędzie Sł: Manifestant P. Jędrze-\n"
            "iowi Koseckiemu y pieniądze w tym że Urzędzie\n"
            "położył gdy Jch Imć Jędrzey Kosecki ode-\n"
            "brac niechciał a bez racyi ponieważ Nimaiąc\n"
            "Żadney Sprawy A Już pretensyi Jmć Jędrzey Ko-\n"
            "secki wdziera się w Posessyą Manifestanta\n"
            "y pieniędzy Odebrac Niechce Niesłuszne Zakłada-\n"
            "ie do Manifestanta pretensye y Ustąpienia\n"
            "mu Z Domu Któremu Czyni Manifestant Sa-\n"
            "tysfakcyą Według Jego pretensyi A teraz P. Pan\n"
            "Jędrzey Kosecki przez upor Niechce Ustąpic Z Do-\n"
            "mu Manifestanta y Czyste Violencye Czyni\n"
            "Czego Nimogąc Daley Cierpiec Zacnie Sł: Mani-\n"
            "festant w Domu Swoim Takowych Zbytkow y"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 54,
        "pagina": "fol. 26r",
        "data_rok": "1757 (6–8 VIII)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt kraśnicki); Andrzej Kosecki (Jegomość Pan); Janowa Garczyńska (Uczciwa matka z synem); Syn Janowej Garczyńskiej; Jakubowa Bielecka (Uczciwa młynarka grzebienna)",
        "kategoria": "Manifestacja / Komplanacja o pobicie",
        "opis_sprawy": "Dokończenie manifestacji wójta Michała Krzywickiego przeciw JP Andrzejowi Koseckiemu oraz początek uroczystej ugody z 8 VIII 1757 r. (poniedziałek przed św. Wawrzyńcem) między uczciwą Janową Garczyńską (z synem jej pobitym aż na śmiertelnej łożnicy) a uczciwą Jakubową Bielecką, młynarką grzebienną.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "25 [przekreślone]  26\n"
            "swoiey Letyi Honoru Użyc Umyslił rugowac Z Do-\n"
            "mu Im Pana Jędrzeia Koseckiego przy sługi-\n"
            "niemu Satysfakcyi Do którey pretensyi Obydwie\n"
            "Strony miały użyc Sobie Przyiacioł Do Zgody\n"
            "ale Jmć Jędrzey Kosecki Pozwoliwszy na to y Zgo-\n"
            "dy po tym na to pozwolić niechciał Zaf-\n"
            "duiąc Swoiey Assekuracyą daną dla Zgody przy-\n"
            "stąpic niechciał Oco się Zacnie Sł: Manifestant\n"
            "przed Ninieyszym Urzędem Jako Naysolen-\n"
            "niey Iterum atque Iterum Manifestuie się\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Feria Secunda ante\n"
            "Festum Sancti Laurentii martirii Pro-\n"
            "xima anno 1757.\n\n"
            "Stanęła zgoda nieodmienna między\n"
            "stronami. To Jest uciwą Janową Gar-\n"
            "czyńską z synem Jey za asystencyją\n"
            "matki Lubo zbity dla miłosci Pana Bo-\n"
            "ga wszystkie swoie krzywdy daruie\n"
            "y z matką swoią. Tudziesz uciwą Ja-\n"
            "kubową Bielecką młynarką grzebienną\n"
            "sine assistentia mariti sui której był\n"
            "na smierć syna wyży wyrażoney Garczy-\n"
            "nski Jako wizyia swiadczy wypisana\n"
            "do tego na smiertelney Łożnicy Lecz\n"
            "przyjaciele uproszeni od Jakubowey Bielec-\n"
            "kiey"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 55,
        "pagina": "fol. 26v",
        "data_rok": "1757 (8 VIII)",
        "osoby_i_podmioty": "Jakubowa Bielecka (Młynarka grzebienna); Janowa Garczyńska; Syn Janowej Garczyńskiej; Mikołaj Nowak (Świadek / przyjaciel); Józef Jardzik [Gardzik?] (Świadek / przyjaciel); Kazimierz Tokarczyk (Świadek / przyjaciel)",
        "kategoria": "Komplanacja / Ugoda o pobicie",
        "opis_sprawy": "Dokończenie ugody między Jakubową Bielecką a Janową Garczyńską i jej synem: Bielecka zobowiązuje się zapłacić 15 złt poszkodowanemu (połowę od razu, drugą połowę po jarmarku na św. Marię) oraz 1 grzywnę sądowi teraz i 2 później pod wadium 50 grzywien i wieży; świadkowie podpisani krzyżykami: Mikołaj Nowak, Józef Jardzik i Kazimierz Tokarczyk.",
        "kwoty_i_podatki": "15 złt stronie; 1 + 2 grzywny sądowi; wadium 50 grzywien",
        "transkrypcja": (
            "26v\n"
            "kiey niży opisani Takową między stro-\n"
            "nami uczynili zgodę sine presentia\n"
            "Jakubowey męża obiecała dac\n"
            "synowi Garczynskiey złot: 15 teraz\n"
            "połowę dała a drugą połowę obie-\n"
            "cała dac po Jarmarku na s. P:\n"
            "Maryi w niebowzięcia. na rąku\n"
            "przez sądowi zaś dała grzyw-\n"
            "ne Jedne a dwie powinna oddac\n"
            "po tymże swięcie In quantum by\n"
            "zaś miał by syn Garczynski miał\n"
            "szwankowac na zdrowiu anichilatur\n"
            "ta zgoda. y do tego Jeżeliby się kiedy\n"
            "porwał na którego przedmieszcza-\n"
            "nina Lubo na Jako osobie z Łu Bia-\n"
            "łogłowskiey takteż na Janową Gar-\n"
            "czynską y syna Jey. Wadium się\n"
            "zapisuie pod Grzywnami 50 y\n"
            "wieży potrzeba nieodmienney tu-\n"
            "dziesz ażeby magistratowi był pos-\n"
            "łuszny według prawa Przyiaciele zaś\n"
            "którzy zgodę uczynili Jako Jakub Bie-\n"
            "lecki żoną swoią satysfakcyią uczy-\n"
            "nią rzetelną Jako nie umiejący pi-\n"
            "sac znak krzyża s. kładą\n"
            "Mikołay Nowak (+)\n"
            "Jozef Jardzik (+)\n"
            "Kazimierz Tokarczyk (+)"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 56,
        "pagina": "fol. 27r",
        "data_rok": "1757 (11–16 VIII)",
        "osoby_i_podmioty": "Szymon Frankiewicz (Sławetny rezydent kraśnicki); Łukasz Krzeszowski (Sławetny); Antoni Pilaszkiewicz (Sławetny ławnik i mieszczanin kraśnicki, manifestant); Walenty Szafrański (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Rezygnacja z urzędu / Manifestacja o zniewagę",
        "opis_sprawy": "Wpis z 11 VIII 1757 r. (czwartek po św. Wawrzyńcu): oddanie rezydencji przez sławetnego Szymona Frankiewicza sławetnemu Łukaszowi Krzeszowskiemu w obecności całego magistratu oraz wpis z 16 VIII 1757 r. (wtorek po Wniebowzięciu NMP): manifestacja ławnika Antoniego Pilaszkiewicza przeciw Walentemu Szafrańskiemu o zniewagę słowną.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "26 [przekreślone]  27\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Feria 5ta post\n"
            "Festum Sancti Laurentii Martiris\n"
            "anno 1757.\n\n"
            "Oddał sławet: szymon Frankiewicz\n"
            "Rezydencyją sławet: Łukaszowi krzeszo-\n"
            "wskiemu przy Prezencyi całego Magis-\n"
            "tratu który wyży wyrażony szymon Fran-\n"
            "kiewicz według dawnego zwyczaiu rezy-\n"
            "gnował urząd swoy.\n\n"
            "Actum Coram Officio Advocatiali et\n"
            "Scabinali Jurato Cras: Feria 3tia\n"
            "post Festum B. V. Mariae Assumcionis\n"
            "In Coelum In crastino anno 1757.\n\n"
            "Przed urzędem y aktami ninieyszy P. K:\n"
            "stanąwszy Personaliter sławet: antoni\n"
            "Pilaszkiewicz Ław: y mieszcz: kras: solen-\n"
            "nie y jak nay solenni manifestował się\n"
            "przeciwko uciwemu walentemu szafran-\n"
            "skiemu miesz: kras: który nie miawszy racyi\n"
            "żadney do manifestanta zadał mowięc\n"
            "te słowa: sobie psi bic o co manifestant\n"
            "Inkwizycyami dowodzic chce y swego ho-\n"
            "noru rekirowac Będzie z antenatow pod-\n"
            "ściwych rodzicow o co Iterum atque Iterum\n"
            "manifestat et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 57,
        "pagina": "fol. 27v",
        "data_rok": "1757 (16–17 VIII)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki, manifestant); Antoni Zdybł [Antoni Zdyblicki] (Uczciwy pozwany); Antoni Kołton (Uczciwy majster kunsztu szewskiego, pozwany); Sebastian Zdybł [Sobestyan Zdybicki] (Uczciwy manifestant)",
        "kategoria": "Manifestacja",
        "opis_sprawy": "Manifestacja z 16 VIII 1757 r. Józefa Gąski przeciwko Antoniemu Zdybłowi [Zdyblickiemu] i majstrowi szewskiemu Antoniemu Kołtonowi o publiczne znieważanie go i podburzanie przeciw niemu oraz początek manifestacji z 17 VIII 1757 r. (środa po Wniebowzięciu NMP) Sebastiana Zdybła.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "27v\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "P. K: stanąwszy Personaliter uciwy Jo-\n"
            "zef Gonska Przed: kras: solennie y\n"
            "jak nay solenni manifestował się y\n"
            "protestował się przeciwko uciwego anto-\n"
            "niego zdyblickiego y uciwego antoniego\n"
            "kołtona konsztu szewskiego magistra\n"
            "którzy zapomniawszy Boiazni Pana Boga\n"
            "y miłosci Blizniego Tudziesz o rygorze\n"
            "Prawa zapomniawszy które wielkiemi\n"
            "Jest zaostrzone karami śmieli mo-\n"
            "wic manifestantowi Ty chłopie co jar-\n"
            "mark co niedziela drobisk robisz\n"
            "co manifestantowi odgrażali wyży wy-\n"
            "rażeni zdyblicki y kołton że ty chłopie ro-\n"
            "b odpowisz pudziesz kędyś nie\n"
            "bywał y jak ciebie piszą ty co chcieli\n"
            "gadali y łajali co im się podobało o co\n"
            "manifestant nie znając się w takiey\n"
            "okazyi ażeby komu miał dac\n"
            "okazyią y jakie bunty czynił tylko\n"
            "rędzinkiemu bowatem [?] gadał w so-\n"
            "im Interesie Iterum atque Iterum manifestat\n\n"
            "Actum In Officio Composito Jurato\n"
            "Crasnicensi Fra 4ta post Festum\n"
            "Assumptionis Beatissimae Virginis Mariae\n"
            "In Coelum proxima 1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 58,
        "pagina": "fol. 28r",
        "data_rok": "1757 (17 VIII)",
        "osoby_i_podmioty": "Sebastian Zdybł [Sobestyan Zdybicki] (Uczciwy manifestant); Icek [Izak?] (Starozakonny pozwany); Grzegorz Jardzik [Gardzik?] (Uczciwy przedmieszczanin kraśnicki, manifestant); Jan Wiatr [Wiatek?] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Sebastiana Zdybła przeciw starozakonnemu Ickowi [Izakowi?] o uzurpację gruntu, obrywanie owoców z drzewiny i pobicie dzieci przy obronie zasiewów (z przywołaniem wizji ludzi starych) oraz początek manifestacji Grzegorza Jardzika przeciw Janowi Wiatrowi [Wiatkowi?].",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "27 [przekreślone]  28\n"
            "Stanąwszy Uczciwy Sobestyan Zdybicki Solen-\n"
            "nie się Manifestował przeciw Starozakonnego Jc-\n"
            "ka Oto Że on Niesłusznie Usurpuie Sobie\n"
            "grunt Manifestanta na ktorym Violencye\n"
            "Czyni y Owoce z drzewiny obrywał nachodząc\n"
            "po kilka razy przez co miał Wielką Szko-\n"
            "dę tak w owocach Jako y trawę w sadzie ten-\n"
            "że Iczek Wypasając Swoie dzieci Potratowa-\n"
            "no gdzie Wielkie Violencye Czynił w czym\n"
            "defenduiąc Manifestant pracy Swoiey z grun-\n"
            "tu miał Znaczny Expens ponieważ Wizyą\n"
            "Urzędową y Ludzi Starych pamiętnych Ten\n"
            "grunt Sprowadzał Oco Wyrażony Mani-\n"
            "festant tak o koszta Swoie Jako y Wio-\n"
            "lencyą w gruncie tudzież opuszczenie z o-\n"
            "sobą Dni roboczych przeciw Wspomnio-\n"
            "nego Iczka Jako Naysolenniey Iterum atque\n"
            "Iterum Manifestuie się\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy Grzegorz Jar-\n"
            "dzyk Przed: kras: solennie y jak nay so-\n"
            "lenni manifestował się przeciwko uciwego\n"
            "Jana wiatrka [wiatka?] Przed: kras: który zapom-\n"
            "niawszy Boiazni Pana Boga y miłosci\n"
            "Blizniego Tudziesz o rygorze Prawa zapom-\n"
            "niawszy które wielkiemi Jest zaostrzone\n"
            "karami Bez dania racyi manifestan-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 59,
        "pagina": "fol. 28v",
        "data_rok": "1757 (17–26 VIII)",
        "osoby_i_podmioty": "Grzegorz Jardzik [Gardzik?] (Przedmieszczanin); Jan Wiatr [Wiatek?] (Przedmieszczanin); Antoni Wilczyński (Uczciwy przedmieszczanin kraśnicki); Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Grzegorza Jardzika przeciw Janowi Wiatrowi [Wiatkowi?] o zniesławienie (zarzut kradzieży barana i dwóch gęsi z ojcem), manifestacja Antoniego Wilczyńskiego przeciw Józefowi Gąsce o zniewagi na drodze oraz początek manifestacji z 26 VIII 1757 r. (piątek po św. Bartłomieju).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "28v\n"
            "ta różnemi Łajał y lżył słowami niegodzi-\n"
            "wemi tyś ukradł Barany w komorze cudzy\n"
            "y czapki lisiey Tudziesz manifestanta żonie\n"
            "wyży wyrażony Jan wiatek zadał mowięc\n"
            "te słowa że gąski kradłaś także manifes-\n"
            "tantowi zadał jakoby miał z oycem swo-\n"
            "im pospołu z koryscią barana także\n"
            "manifestantowi brali gęsi dwie za-\n"
            "był w czym manifestant maiąc wielką\n"
            "krzywdę Iterum atque Iterum manifes-\n"
            "tat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy antoni\n"
            "wilczyński Przed: kras: solennie y jak\n"
            "nay solenni manifestował się przeciw-\n"
            "ko uciwego Jozefa Gąski Przed: kras:\n"
            "który manifestantowi mowił te słowa\n"
            "spotkawszy się na drodze swiadczę Pa-\n"
            "nem Bogiem y tobo masz dobrego wo-\n"
            "dza w czym manifestant maiąc\n"
            "sobie za dyzchonor y do tego jakoby\n"
            "miał manifestant miał z synami\n"
            "swoiemi z koryscią poroty o co Iterum\n"
            "atque Iterum manifestat et protestat.\n\n"
            "Actum In Officio Consulari et Scabina-\n"
            "li Jurato Crasn: Fra 6ta post Festum San-\n"
            "cti Bartholomei Apostoli proxima 1757 Ao\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 60,
        "pagina": "fol. 29r",
        "data_rok": "1757 (26 VIII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Sławetny cechmistrz pierwszy kunsztu szewskiego); Walenty Jorgiel [Gorgiel?] (Uczciwy); Maciej Walczyński (Sprzedawca śliwek)",
        "kategoria": "Manifestacje / Spór o podkupienie towaru",
        "opis_sprawy": "Manifestacja z 26 VIII 1757 r. cechmistrza szewskiego Kazimierza Młynarskiego przeciw Walentemu Jorgielowi [Gorgielowi?] o podkupienie śliwek u Macieja Walczyńskiego (podbicie ceny o 2 złt ponad zadatek), kontrmanifestacja Walentego Jorgiela przeciw Młynarskiemu o zniewagę („szczekasz jako pies ty Włocho”) i nieuznawanie aresztu oraz początek dekretu w tej sprawie.",
        "kwoty_i_podatki": "2 złt",
        "transkrypcja": (
            "28 [przekreślone]  29\n"
            "nąwszy Sław: Kazimierz Młynarski Cechmistrz Pierwszy\n"
            "Konsztu Szewskiego Solennie Manifestował przeciw\n"
            "Uczci: Walentego Jorgiela [Gorgiela?] Oto ktory Ważył się Ma-\n"
            "nifestanta podkupować w Sliwkach Ktore Manife-\n"
            "stant pierwszey Stargował y pieniądze dał Macieiowi\n"
            "Walczyńskiemu o czym dowiedziawszy się Uczciwy\n"
            "Walenty Jorgiel poszedł do Wyrażonego Walczyń-\n"
            "skiego podłożył Złotych Dwa nad Targ Manifestan-\n"
            "ta przez co Krzywdy Manifestantowi Uczynił y Jar-\n"
            "marku pozbawił gdyż Zawod przez to Manifesan-\n"
            "towi Uczynił Sąd Wyrażony Sł: Manifestant\n"
            "przeciw Uczci: Walentego Jorgiela Jako Nayso-\n"
            "lenniey Iterum atque Iterum Manifestuie się\n\n"
            "Sub Eodem Actu\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Uczciwy Walenty Jorgiel Solennie\n"
            "się Manifestował przeciw Sł: Kazimierza Mły-\n"
            "narskiego Oto ktory Ważył się publice Mani-\n"
            "festanta posponować y publikowac w Urzędzie\n"
            "Niegodziwymi Słowy Mowiąc że Szczekasz Jako\n"
            "pies ty Włocho do tego że Sł: Kazimierz Mły-\n"
            "narski Niesłuchaiąc Arestu Urzędowego Kazał\n"
            "Sliwki trząść Ktore Sobie Kupił Manifestant\n"
            "u Macieia Walczyńskiego y pieniądze dał o ktorą\n"
            "publikę y kontuzyą Swoią Wyrażony Manifestant\n"
            "przeciw Sł: Kazimierza Młynarskiego Cechmi-\n"
            "strza Konsztu Szewskiego Jako Naysolenniey\n"
            "Iterum atque Iterum Manifestuie się\n\n"
            "Sub Eodem Actu\n"
            "Między Sław: Kazimierzem Młynarskim Aktorem"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 61,
        "pagina": "fol. 29v",
        "data_rok": "1757 (26–27 VIII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Sławetny cechmistrz szewski); Walenty Jorgiel [Gorgiel?] (Uczciwy pozwany); Maciej Walczyński (Sprzedawca śliwek); Marcinowa Morelowa (Sławetna żona Marcina Morela, obdukcja)",
        "kategoria": "Dekret / Obdukcja ran",
        "opis_sprawy": "Dokończenie dekretu Kazimierz Młynarski vs Walenty Jorgiel (Młynarski dobrowolnie odstępuje od śliwek, a Maciej Walczyński za wywołanie kłótni ma dać aktorowi 2 grzywny, sądowi 3 grzywny i dzień wieży) oraz początek obdukcji z 27 VIII 1757 r. (sobota po św. Bartłomieju) sławetnej Marcinowej Morelowej pobitej w nogę i okolice intymne.",
        "kwoty_i_podatki": "2 grzywny aktorowi + 3 grzywny sądowi",
        "transkrypcja": (
            "29v\n"
            "Sprawy z Jedny a Pozwanym Uczci: Walentym Jor-\n"
            "gielem z drugy Strony Ato ratione podkupienia\n"
            "Sliwek u Macieia Walczyńskiego Ktore pierwszey ku-\n"
            "pił Aktor a po tym przedawca bliskim Kupna\n"
            "tych Sliwek Pozwanego Dobrowolnie Uznait\n"
            "przez co Strony do kłotni pobudził o ktorych to\n"
            "Sliwkach Sąd bliskim Uznaił Pozwanego ponie-\n"
            "waż y Aktor dobrowolnie Ustępuie tego Kupna\n"
            "Maciey zaś Walczyński że Strony do Kłotni\n"
            "pobudził ma dac za Koszta Aktorowi Grzy-\n"
            "wien dwie y deprekacyą Uczyni Sądowi Grzy-\n"
            "wien trzy Wieży Dzien Jeden z Sądu niewy-\n"
            "dzie poki Zadosyc Nieuczyni tak Stronie Ja-\n"
            "ko y Sądowi O publike zaś Stronom Salva\n"
            "się Zostawuie ratione publiki poprzedzonym\n"
            "Dekretem y Uciec Maciey Walczyński ma\n"
            "Zasieśc Więzienie Mocą Zwierzchnosci Naszey\n"
            "przykazuiemy.\n\n"
            "Actum In Officio Composito Jurato\n"
            "Crasn: Sabbatho post Festum San-\n"
            "cti Bartholomei proxima 1757 Ao\n\n"
            "Obductio Sławetney Marcinowey Morelowey Ktora\n"
            "przyszedłszy do Urzędu Sądowego\n"
            "prezentowała raz Siny na Łydce prawey Nogi\n"
            "na Cwierc Jednę Szerokoscią y długoscią po Wyży raz\n"
            "drugi Siny na dwa Cwierci Szerokoscią y długoscią Mem-\n"
            "brum pudendum Vulgo Macierzyzna Napuchła kto-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 62,
        "pagina": "fol. 30r",
        "data_rok": "1757 (27 VIII – 16 IX)",
        "osoby_i_podmioty": "Marcinowa Morelowa (Sławetna); Samuel Kosecki (Sprawca pobicia); Wawrzyniec Królikiewicz (Uczciwy posesor krzeszowski, aktor); Franciszek Barankiewicz (Sławetny ławnik kraśnicki, pozwany); Wojciech Potokowicz (Sławetny mieszczanin kraśnicki)",
        "kategoria": "Obdukcja / Dekret sądowy",
        "opis_sprawy": "Dokończenie obdukcji Marcinowej Morelowej skopanej nogą przez Samuela Koseckiego przy sprzedaży śliwek oraz początek dekretu z 16 IX 1757 r. (piątek po Podwyższeniu Krzyża Św.) między Wawrzyńcem Królikiewiczem a ławnikiem Franciszkiem Barankiewiczem o konfiskatę sit (2) i przetaków (4) oraz ubliżenie w obecności Wojciecha Potokowicza.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "29 [przekreślone]  30\n"
            "re rany poniosła od uderzenia przez Samuela\n"
            "Koseckiego Którą Uderzył Nogą skoro będąc prze-\n"
            "gnanym w chesty [?] nałożył który to Samuel Kose-\n"
            "cki przyszedłszy do Sadu który Zakupił u Manife-\n"
            "stantki za złt 1 Jego gdzie bez żadney preten-\n"
            "syi chciał brac Sliwki y potem Wyrażony Samu-\n"
            "el Kosecki gdy nie dała brac Sliwek Manife-\n"
            "stantka za to pokopnął Nogą aż Upadła na zie-\n"
            "mię.\n\n"
            "Actum Coram Officio Composito Jurato\n"
            "Cras: Feria 6ta Post Festum Exalta-\n"
            "tionis S. Crucis Proxima anno 1757.\n\n"
            "Między uciwym wawrzyncem krulihie-\n"
            "wiczem aktorem sprawy z Jedną Pos-\n"
            "sesorem krzeszowskim a Pozwanym\n"
            "sławet: Fran: Barankiewiczem Ł: K: z drugy\n"
            "strony. Sąd ninieyszy Obopulny zważywszy\n"
            "obudwu stron wysłuchawszy kontrowers-\n"
            "sią y pretensyą uważywszy jako się po-\n"
            "kazało z Inkwizycyi że pozwany ważył\n"
            "się będąc urzędnikiem szarpać jadącego\n"
            "z poddury [?] do domu swego aktora nima-\n"
            "iąc Towaru tylko sit 2 y przetakow 4\n"
            "nie na przedaż ani na Jarmark przyszed-\n"
            "szy. za uproszeniem przedał sito iedne\n"
            "także sławet: woyciechowi Potokowiczowi\n"
            "mies: kras: z wielką furyą mowięc że Ja-\n"
            "ko przedam to będę miał aggrawacyią zysku\n"
            "jakoż nie tylko aggrawowany aktor ale kon-\n"
            "fuzyią"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 63,
        "pagina": "fol. 30v",
        "data_rok": "1757 (16 IX)",
        "osoby_i_podmioty": "Wawrzyniec Królikiewicz (Uczciwy aktor); Franciszek Barankiewicz (Sławetny ławnik kraśnicki, pozwany)",
        "kategoria": "Dekret sądowy / Nadużycie władzy",
        "opis_sprawy": "Dokończenie dekretu Wawrzyniec Królikiewicz vs Franciszek Barankiewicz: sąd gani ławnika za bezprawne zatrzymanie aktora i osadzenie go w więzieniu wójtowskim przy użyciu leśnych dworskich, nakazuje zapłatę 5 grzywien aktorowi, 2,5 grzywny sądowi, deprekację i wieżę.",
        "kwoty_i_podatki": "5 grzywien aktorowi + 2,5 grzywny sądowi",
        "transkrypcja": (
            "30v\n"
            "fuzyią wielką z okazyi Pozwanego nakarmio-\n"
            "ny był. Bo nie tylko bez miasto za czuprynę\n"
            "od Lesnych Dworskich był prowadzony ale\n"
            "nawet czyniąc manifest aktor na Pozwa-\n"
            "nego w urzędzie woytowskim z Rezyden-\n"
            "cyi woytowskiey od tychże Lesnych w-\n"
            "zięty y do więzienia wsadzony a to wszy-\n"
            "stko cierpiał aktor z okazyi pozwanego.\n"
            "za co Pozwany że był Motorem konfuzyi\n"
            "aktora ma dac wyrażonemu aktorowi\n"
            "grzywien 5 Sądowi puł trzecia. y aktoro-\n"
            "wi ma uczynic Deprekacyią. aktor\n"
            "zaś w tym ostrożny bydz powinien że\n"
            "mu się zdarzy bydz w którym kolwiek\n"
            "miescie z swoim Towarem y on pre-\n"
            "dawac aby powinnosc do cechu nale-\n"
            "żącą oddał bez żadney sprzeczki. Pozwany\n"
            "zaś sław: Fran: Barankiewicz będąc\n"
            "urzędnikiem powinien przestrzegać\n"
            "swego urzędu y Powagi który wed-\n"
            "ług Dekretu zasiesc powinien wieżę\n"
            "skąd winisc nie powinien poki zados-\n"
            "yc nie uczyni tak stronie Jako y sądo-\n"
            "wi mocą zwierzchnosci naszey przyka-\n"
            "zuiemy. aktor kontentował się Dekretem\n"
            "Pozwany zaś Te potrzyrazy mowięc do\n"
            "aktora że Ja Bracie do ciebie nie mam\n"
            "nic uczyniwszy przody na urząd cały\n"
            "manifest"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 64,
        "pagina": "fol. 31r",
        "data_rok": "1757 (16 IX – 8 X)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Sławetny pozwany); Wawrzyniec Królikiewicz (Aktor); Marcin Morel (Sławetny manifestant); Walenty Rachoń [Rachun] (Uczciwy pozwany)",
        "kategoria": "Apelacja / Manifestacja o zniewagę",
        "opis_sprawy": "Zakończenie apelacji Franciszka Barankiewicza do Trybunału Zamoyskiego oraz początek manifestacji z 8 X 1757 r. (sobota po św. Franciszku Wyznawcy) sławetnego Marcina Morela przeciw uczciwemu Walentemu Rachuniowi [Rachoniowi] o znieważenie go jako rzemieślnika słowami o trzymaniu zdechłego konia za nogi rzeźnikowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "30 [przekreślone]  31\n"
            "manifest appellował z urzędem do nay wyż-\n"
            "szych Sądow Tryb: Zamoys: aktora poniecha-\n"
            "wszy.\n\n"
            "Actum In Officio Advocatiali et Sca-\n"
            "binali Jurato Crasn: Sabbatho post\n"
            "Festum Sancti Francisci Confesso-\n"
            "ris proxima 1757 Anno\n\n"
            "Famatus Martinus Morel Manifestat Con-\n"
            "tra Honestum Valentinum Rachun\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Sł: Marcin Morel Solennie się Ma-\n"
            "nifestował przeciw Walentego Rachunia oto\n"
            "ktory Zapomniawszy Boiazni Bożey y Miłosci\n"
            "Blizniego Ważył się Manifestanta publikować\n"
            "tymi Słowy ty psu bracie trzymałeś Konia za\n"
            "Nogi Rzeźnikowi ktory to Rzeźnik Jest spo-\n"
            "sobny do Zdeymowania Skór z koni zdechłych\n"
            "Czyli tym y Sam Jch dobicia Jakokolwiek go\n"
            "Wezwie do tey roboty Więc że Wyrażony Sła-\n"
            "wetny Manifestant Pociągnie się do tego aby\n"
            "trzymał Konia za Nogi y pomagał Miał\n"
            "Wspomnionemu Rzeźnikowi roboty ponieważ\n"
            "Sław: Manifestant będąc w Cechu Płocien-\n"
            "nickim Maystrem Nigdy by się nieważył tey\n"
            "roboty pomagać Ktora by Szpeciła Stan Je-\n"
            "go co Jest y było by to przestępstwo Prawa\n"
            "Maydeburskiego że Żaden z Rzemieślników nie\n"
            "powinien się podejmowac takiey roboty Jak Za-\n"
            "daie Wspomniony Walenty Rachun Wyrażone-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 65,
        "pagina": "fol. 31v",
        "data_rok": "1757 (8 X)",
        "osoby_i_podmioty": "Marcin Morel (Sławetny majster płóciennicki); Walenty Rachoń [Rachun] (Uczciwy); Jan Przestawski [Prestawski] (Sławetny ławnik kraśnicki); Antoni Kawecki (Uczciwy magister kunsztu płóciennego)",
        "kategoria": "Manifestacja / Komplanacja gruntowa",
        "opis_sprawy": "Dokończenie manifestacji Marcina Morela przeciw Walentemu Rachuniowi [Rachoniowi] oraz początek nieodmiennej zgody między ławnikiem Janem Przestawskim a majstrem płóciennym Antonim Kaweckim dotyczącej gruntu zwanego morelowski przy gościńcu lubelskim.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "31v\n"
            "mu Sław: Manifestantowi że Miał bydz po-\n"
            "mocnikiem Rzeźnikowi Który Nieprzyzwoitą\n"
            "fessyo będącym w Honorze Ludziom Zaba-\n"
            "wia się roboty Czego przestrzeżony Uczciwy\n"
            "Walenty Rachun aby dowodził Sław: Mani-\n"
            "festantowi Ktory się o tę publikę Jako Nay-\n"
            "solenniey Iterum atque Iterum Manifestuie\n\n"
            "Sub eodem actu.\n"
            "Stanęła nie odmienna zgoda między\n"
            "sławet: Janem Prestawskim Ław: kras:\n"
            "y uciwym antonim kaweckim konsztu\n"
            "Płociennego magistra który według\n"
            "Prawa y Przyjacioł naznaczonych y\n"
            "uproszonych od stron stanęła zgoda\n"
            "według Dekretu y Delacyi naznaczo-\n"
            "ney ci niży komplanatorowie upro-\n"
            "szeni od wyży stron uproszeni\n"
            "takową zgodę uczynili Jako opis\n"
            "swiadczy kupna wiecznego To Jest\n"
            "uciwego antoniego kaweckiego że\n"
            "w gruncie swoim własnym wolni\n"
            "Jest do Gościńca Lubelskiego\n"
            "który to grunt nadany y nazwany\n"
            "morelowski opisany. Lubo sław:\n"
            "Jan Prestawski uciwego antonie-\n"
            "go kaweckiego przyprowadził do\n"
            "Expensow prawnych y oraz omiesz-\n"
            "kania roboty zubożył że też y omiesz-\n"
            "kanie"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 66,
        "pagina": "fol. 32r",
        "data_rok": "1757 (8 X)",
        "osoby_i_podmioty": "Jan Przestawski [Prestawski] (Sławetny ławnik kraśnicki); Antoni Kawecki (Uczciwy majster płócienny); Wojciech Potokowicz (Sławetny rajca stary, świadek); Antoni Suliczyński (Sławetny świadek); Jan Szubertowski (Sławetny świadek); Matyasz Łapka [Mateusz Łapka] (Uczciwy mieszczanin kraśnicki, świadek)",
        "kategoria": "Komplanacja / Ugoda gruntowa",
        "opis_sprawy": "Dokończenie ugody Jana Przestawskiego z Antonim Kaweckim: Przestawski ma zapłacić Kaweckiemu 6 złt i nie wkraczać w jego grunt pod wadium 14 grzywien i tygodnia wieży; świadkowie komplanacji: Wojciech Potokowicz, Antoni Suliczyński, Jan Szubertowski i Matyasz Łapka; podpisy krzyżykami stron.",
        "kwoty_i_podatki": "6 złt; wadium 14 grzywien",
        "transkrypcja": (
            "31 [przekreślone]  32\n"
            "Przyjaciele uproszeni alias komplanatorowie tako\n"
            "uczynili Dyspozycyią ażeby sławet: Jan Pres-\n"
            "tawski dał uciwemu antoniemu kawec-\n"
            "kiemu dał złot: nro 6 y na po tym nie\n"
            "powinien sławet: Jan Prestawski Jn-\n"
            "teressowac do gruntu uciwego antoniego\n"
            "kaweckiego tylko za pozwoleniem uciwego\n"
            "anto: kaweckiego Ciż sami komplanatoro-\n"
            "wie tak o y jako obustronnie między\n"
            "sobą wszystkie pretensye umarzają mię-\n"
            "dzy niemi darowane y odpuszczone In-\n"
            "quantum by która strona wznowiła\n"
            "jakie pretensyie Lub kalumnie Lub\n"
            "gruntu zakłada się wadium Parti et\n"
            "Judicyio Grzywien po czternascie\n"
            "y wieży nie odmienney Tydzien\n"
            "Jeden na którey komplanacyi byli\n"
            "sławet: mężowie woyciech Potoko-\n"
            "wicz Rayca stary, antoni suliczyń-\n"
            "ski z strony sławet: Jana Prestawskiego\n"
            "z drugiey strony uciwego antoniego kaweckiego\n"
            "był sławet: Jan szubertowski uciwy\n"
            "matyasz Łapka mieszczanin kras:\n"
            "na co dla lepszey wiary y uwagi Jako\n"
            "nie umieiący pisac strony obydwie\n"
            "znak krzyża s: kładą\n"
            "Jan Prestawski (+)\n"
            "Antoni Kawecki (+)"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 67,
        "pagina": "fol. 32v",
        "data_rok": "1757 (14 X)",
        "osoby_i_podmioty": "Antoni Okoń (Sławetny); Jakub Wróbel [Jakob Wrobel] (Uczciwy); Antoni Suliczyński (Sławetny ławnik kraśnicki, przyjaciel); Antoni Wilczyński (Uczciwy manifestant); Józef Gąska [Gonska] (Uczciwy pozwany)",
        "kategoria": "Komplanacja / Manifestacja",
        "opis_sprawy": "Wpisy z 14 X 1757 r. (piątek przed św. Jadwigą): ugoda między Antonim Okoniem a Jakubem Wróblem o zabicie dwojga prosiąt i pobicie syna (za pośrednictwem ławnika Antoniego Suliczyńskiego) oraz początek manifestacji Antoniego Wilczyńskiego przeciw Józefowi Gąsce o bezprawne wyprowadzenie wizji roju pszczół po dekrecie i apelacji.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "32v\n"
            "Actum In Officio Composito Jurato\n"
            "Crasnicensi Feria Sexta Ante Festum\n"
            "Sancta Hedvigis proxima 1757 Anno\n\n"
            "Stała się Zgoda Między Sławetnym Antoniem Oko-\n"
            "niem y Uczciwym Jakobem Wroblem ato ra-\n"
            "tione Zabicia Dwoyga Proszczakow przez Sław: An-\n"
            "toniego Okonia pobicia Zaś Syna przez U-\n"
            "czciwego Jakoba Wrobla w ktorych preten-\n"
            "syach Ugodził Strony obydwie Przyiaciel\n"
            "Sław: Antoni Suliczyński Ław: Krasn: Jako\n"
            "Obydwie Strony zgodziły się y na to Sobie\n"
            "ręce dawszy że Sław: Antoni Okon Nie\n"
            "powinien miec Zadney pretensyi do Jako-\n"
            "ba Wrobla o pobicie Syna Swego Takteż\n"
            "Jakob Wrobel do Sław: Antoniego Okonia\n"
            "o Zabicie proszczakow Na co dla Lepszey\n"
            "Wiary y Wagi Obydwie Strony dawszy So-\n"
            "bie ręce rękami Własnemi podpisuią\n"
            "Znakiem Krzyża\n"
            "Sław: Antoni Okon (+)\n"
            "Uczciwy Jakob Wrobel (+)\n\n"
            "Sub Eodem Actu\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Uczciwy Antoni Wilczynski Solen-\n"
            "nie się Manifestował przeciw Uczci: Jozefa\n"
            "Gąski oto ktory po Dekrecie Wyprowadzał\n"
            "Wizyą do Zaciągu Czyli Ula z ktorego Ro-\n"
            "y Usiadł Ktore były Własne Jozefa Gą-\n"
            "ski Uszła z Jego Pasieki w ktorey preten-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 68,
        "pagina": "fol. 33r",
        "data_rok": "1757 (14 X)",
        "osoby_i_podmioty": "Antoni Wilczyński (Uczciwy); Józef Gąska [Gonska] (Uczciwy)",
        "kategoria": "Manifestacja / Wizja ula i roju pszczół",
        "opis_sprawy": "Dokończenie manifestacji Antoniego Wilczyńskiego przeciw Józefowi Gąsce oraz szczegółowa wizja zaciągniętego ula na polu Królikowskim, w którym osiadł rój pszczół Józefa Gąski — opis dwóch uli, szczebli z woskiem przypominającym ziarnko grochu i sporów między stronami.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "32 [przekreślone]  33\n"
            "syi Stanął Dekret Między Stronami to Jest\n"
            "Uczciwym Manifestantem y Uczciwym Joze-\n"
            "fem Gąską od ktorego Dekretu Uczciwy\n"
            "Jozef Gąska Appellował do Sądow Tryb:\n"
            "Zamoyskiego dopiero po Dekrecie Uczci-\n"
            "wy Jozef Gąska Wyprowadzał Wizyą Oco U-\n"
            "czciwy Wyrażony Manifestant przeciw Uczci-\n"
            "wego Jozefa Gąski że mu Niedowodził aby\n"
            "Uszły Pszczoły Jego Jako Naysolenniey Iterum\n"
            "Atque Iterum Manifestuie się\n\n"
            "Sub Eodem Actu\n"
            "Wizyia Ula Zaciągnionego przez Uczciwego An-\n"
            "toniego Wilczyńskiego na polu Królikowskim [Krokowskim?]\n"
            "w który Ul weszły Pszczoły Uczciwego Jozefa\n"
            "Gąski ktore weszły Czego dowodził Swiade-\n"
            "ctwem że w tym że Ulu były Pszczoły Dwie\n"
            "Niedziele gdzie deputowani na Wizyą Mężowie\n"
            "Uznali y możność poznali Więcey tylko wosku\n"
            "na Szczeblach Jak Ziarko grochu na bokach\n"
            "zaś w Ulu Zadney nie było poznaki Ktora\n"
            "bydz powinna gdyby w tym Ulu były Pszczo-\n"
            "ły Dwie Niedziele Lub mniey tam że Ul spu-\n"
            "ściwszy z Choycy na Ziemię Uczciwy Jozef Gąska\n"
            "Uznawał że nie ten Ul w ktorym Jego Pszczo-\n"
            "ły Osiadły a Antoni Wilczynski Negował Mo-\n"
            "wiąc że nie Jnny Ul tylko Ten Zaciągniony\n"
            "y poszedł do ktorego Ja Sam niezaciągałem\n"
            "ale Jnnego Człeka prosiłem aby go Zacią-\n"
            "gnął po tym Zas Mężowie Deputowani"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 69,
        "pagina": "fol. 33v",
        "data_rok": "1757 (14 X)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy); Antoni Wilczyński (Uczciwy); Szymon Krzeszowski (Sławetny ławnik kraśnicki, deputowany); Maciej Łapka (Uczciwy mieszczanin kraśnicki, deputowany); Beruś [Berko?] (Starozakonny aktor); Adamowa Tokarzowa (Pozwana); Antoni Patkowicz (Nieobecny dłużnik)",
        "kategoria": "Wizja ula / Dekret o długi",
        "opis_sprawy": "Dokończenie wizji ula (deputowani: ławnik Szymon Krzeszowski i mieszczanin Maciej Łapka) oraz początek sprawy starozakonnego Berusia [Berka?] przeciwko Adamowej Tokarzowej o dług 8 złt po Antonim Patkowiczu (który uszedł za eksces).",
        "kwoty_i_podatki": "8 złt",
        "transkrypcja": (
            "33v\n"
            "na Wizyą Uznali że Szczebel był z Jnnego Ula w tym\n"
            "Co przyznał że z Drugiego Ula na ktorych Szcze-\n"
            "blach to Jest co z Jnnego Ula uprawiony wię-\n"
            "cey było poznaki ponieważ nie była robota na nim\n"
            "w Pierwszym Ulu a na drugim Szczeblu ktory No-\n"
            "wy uprawiony w ten że Ul mało co było Znac aby\n"
            "Pszczoły były w nim a przykrycie zaś Ula była szma-\n"
            "ta Między Jozefem Gąską ktory mowił że nie ta-\n"
            "kie przykrycie było na tam tym Ulu w ktory\n"
            "Pszczoły Moie Osiadły y Jako nie na tę stronę\n"
            "obrócone było Jak teraz a Antoni Wilczyń-\n"
            "ski Negował Mowiąc że ten Sam Ul Ktorym\n"
            "Jnnemu Człeku Kazał Zaciągnąć y sam\n"
            "znim byłem Na tey Wizyi byli Sław: Szy-\n"
            "mon Krzeszowski Ław: Krasn: y Uczciwy Ma-\n"
            "ciey Łapka Mieszcz: Krasn:\n\n"
            "Sub Eodem Actu\n"
            "Między Starozakonnym Bersiem [Berusiem? / Berkiem?] Aktorem\n"
            "Sprawy a Pozwaną Adamową Tokarzową Ato\n"
            "ratione długu złt 8 ktorych rekwiruie A-\n"
            "ktor u Pozwaney na co Dokumentu Zadnego\n"
            "Aktor Nieprezentował Sądowi Jako Sąd\n"
            "wiedziec winien Antoni Patkowicz ktory\n"
            "Uszedł za popełniony excess za ktorym Po-\n"
            "zwana nie ręczyła ani o tym długu wiedzia-\n"
            "ła Ktorego y Aktor tak nie rychło re-\n"
            "kwiruie W czym Stanęła Dilacya aby"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 70,
        "pagina": "fol. 34r",
        "data_rok": "1757 (14 X)",
        "osoby_i_podmioty": "Beruś [Berko?] (Starozakonny aktor); Adamowa Tokarzowa (Pozwana); Antoni Patkowicz (Dłużnik); Szymon Krzeszowski (Sławetny ławnik kraśnicki, aktor); Kazimierz Młynarski (Sławetny pozwany); Mikołaj Koza [Sukoca?] (Uczciwy aktor); Walenty Jorgiel [Gorgiel?] (Uczciwy pozwany)",
        "kategoria": "Dekret / Dylacje",
        "opis_sprawy": "Dokończenie dekretu Beruś vs Adamowa Tokarzowa (oddalenie roszczenia o 8 złt, lecz kara 1 grzywny i wieży dla pozwanej za samowolną naprawę chałupki Patkowicza bez zgody urzędu), dylacja między ławnikiem Szymonem Krzeszowskim a Kazimierzem Młynarskim oraz dylacja między Mikołajem Kozą a Walentym Jorgielem o dokument z Lublina.",
        "kwoty_i_podatki": "1 grzywna sądowi",
        "transkrypcja": (
            "33 [przekreślone]  34\n"
            "Strony Stawiły dłużnika Patkowicza Ponieważ A-\n"
            "ktor niestarał się aby dłużnika Stawił więc\n"
            "pretensyi Swoiey rekwierowac niepowi-\n"
            "nien u Pozwaney ale U Swego Dłużnika\n"
            "ponieważ Wyższą pretensyą ma Pozwana\n"
            "na gruncie y chałupce Patkowicza\n"
            "Którą Chałupkę reparowac Ważyła się bez\n"
            "Pozwolenia Urzędu za to ma dac Sądowi\n"
            "Grzywnę Jednę Wieżę Zasieść poki Zadosyc\n"
            "Nieuczyni Dekretowi Mocą Zwierzchnosci\n"
            "Naszey przykazuiemy\n\n"
            "Sub Eodem Actu\n"
            "Między Sł: Szymonem Krzeszowskim Ław: Krasn:\n"
            "Aktorem a Pozwanym Sł: Kazimierzem Młynar-\n"
            "skim daie się Dilacya do Srody Następuiącey aby\n"
            "Swiadek Stanął na termin Wyrażony bez Po-\n"
            "zwu na ktorym Wszystkie Zawest tey Sprawy\n"
            "fundament Jakoż Strony maią Stawac bez Pozwu\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Mikołaiem Kozą [Sukocą?] Akto-\n"
            "rem Sprawy a Pozwanym Uczciwym Wa-\n"
            "lentym Jorgielem [Gorgielem?] daie się Dilacya do Srody\n"
            "Aktor przywieść dokument z Lublina a\n"
            "Jako z Okazyi Pozwanego tracił Talar\n"
            "bity pod ktorą dilacyą Maią Stawac\n"
            "Obydwie Strony na Termin Wyży Wyra-\n"
            "żony do Sądu bez Zadnych Pozwow."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 71,
        "pagina": "fol. 34v",
        "data_rok": "1757 (14–15 X)",
        "osoby_i_podmioty": "Antoni Trojczak [Antoni Troyczak] (Uczciwy); Kazimierz Młynarski (Poręczyciel); Piotr Gołębiowski (Poręczyciel); Józef Gąska [Gonska] (Uczciwy); Maciej Wilczyński (Uczciwy)",
        "kategoria": "Poręczenie / Komplanacja",
        "opis_sprawy": "Poręczenie Kazimierza Młynarskiego i Piotra Gołębiowskiego za uczciwego Antoniego Trojczaka (3 złt za kondemnatę) oraz początek ugody nieodmiennej z 15 X 1757 r. (dzień śś. Jadwigi i Teresy) między Józefem Gąską a Maciejem Wilczyńskim (po apelacji do Trybunału Zamoyskiego — ugoda przy pomocy przyjaciół).",
        "kwoty_i_podatki": "3 złt (poręczenie); 2 złt (koszta)",
        "transkrypcja": (
            "34v\n"
            "Sub Eodem Actu\n"
            "Bierzemy na porękę Uczciwego Antoniego\n"
            "Troyczaka Jako za Kondemnatę Zapła-\n"
            "ci w Niedzielę albo my Za Niego Złt trzy\n"
            "naco dla lepszey Wiary rękami Własny-\n"
            "mi podpisuiemy się\n"
            "Kazimierz Młynarski (+)\n"
            "Piotr Gołębiowski (+)\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Ipso die\n"
            "Festi SS: Hedvigis et Teressae Virgi:\n"
            "anno 1757 Die 15 8bris\n\n"
            "Stanęła nieodmienna zgoda między strona-\n"
            "mi. To Jest uciwym Jozefem Gąską y\n"
            "uciwym macieiem wilczyńskim który\n"
            "maiąc między sobą Prawo strony sosni\n"
            "stanął Dekret między stronami z ktorego\n"
            "Dekretu maciey nie kontentuiąc się appello-\n"
            "wał do nay wyższych Sądow Trybunału Po tym\n"
            "tenże maciey wilczyński uważywszy że\n"
            "niesłusznie appellował uprosił sobie\n"
            "Przyjacioł ażeby zgodę y przyjaźń wieczną\n"
            "między wyży wyrażonym Jozefem Gąską\n"
            "uczynili y z nim w ten niży opisany\n"
            "sposob uczynili niży wyrażeni Przy-\n"
            "jaciele To Jest za koszta Jozefowi Gąs-\n"
            "ce złot: 2 za koszta sądowi per medium"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 72,
        "pagina": "fol. 35r",
        "data_rok": "1757 (15–17 X)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy); Maciej Wilczyński (Uczciwy); Antoni Tokarczyk (Sławetny świadek); Jan Szubertowski (Sławetny ławnik kraśnicki, świadek); Antoni Wilczyński (Uczciwy); Andrzej Rzatkowski [Rzadkowski] (Mąż z urzędu); Antoni Trojczak [Antoni Troyczak] (Ławnik / mąż z urzędu)",
        "kategoria": "Komplanacja / Powtórna wizja ula",
        "opis_sprawy": "Dokończenie ugody Józefa Gąski z Maciejem Wilczyńskim (deprekacja, wadium 14 grzywien i tydzień wieży, świadkowie Antoni Tokarczyk i Jan Szubertowski, podpisy krzyżykami) oraz początek powtórnej wizji ula z 17 X 1757 r. (poniedziałek przed św. Łukaszem) na żądanie Józefa Gąski, podczas której Antoni Wilczyński przyznał, że wprawił stary szczebel z innego ula.",
        "kwoty_i_podatki": "Wadium 14 grzywien",
        "transkrypcja": (
            "34 [przekreślone]  35\n"
            "y temuż Jozefowi Gąsce solenną uczynił de-\n"
            "prekacyią przez Przyiacioł uproszonych do do-\n"
            "mu tegoż że Na potem zapisuie się wadium mię-\n"
            "dzy stronami Jeżeliby która Strona wznowiła\n"
            "tęż samę sprawę y zadanie niesłuszney rzeczy\n"
            "sub vadio Grzywien czternascie stronie\n"
            "Judicyio per medium wieży tydzień Jeden\n"
            "na którey zgodzie Przyiacielskiey byli sław:\n"
            "mężowie Antoni Tokarczyk Jan Szuber-\n"
            "towski Ław: Kras: naco dla lepszey wiary\n"
            "y uwagi obie strony Jako nie umieiący\n"
            "pisac znak krzyża s: kładą\n"
            "Jozef Gonska (+)\n"
            "Maciey wilczynski (+)\n\n"
            "Actum In Officio Composito Jurato Cras-\n"
            "nicensi Feria Secunda Ante Festum\n"
            "Sancti Lucae Evangelistae proxima\n"
            "1757 Anno\n\n"
            "Powtorna Wizyia Ula na Jnstancyą Uczci-\n"
            "wego Jozefa Gąski na którey obecni byli\n"
            "nasadzeni Mężowie Uczciwi Jędrzey Rzadko-\n"
            "wski Antoni Troyczak Sławet: Łapka Ktorzy Uzna-\n"
            "li y Uważyli Jakoby w tym Ulu Pszczoły nie były po-\n"
            "nieważ pokazat się bardzo mała na dwoch tylko\n"
            "Szczeblach na Jednym od Zatworu na drugim od-\n"
            "tyłu były Pszczoły na Srednich zaś Szczeblach Zadney\n"
            "Niema poznaki ani na bokach y na tych Dwóch\n"
            "mała poznaka y to Zdaie się Jako by dawna nie\n"
            "tegoroczna do tego przyznał Sam Dobrowolnie\n"
            "Antoni Wilczynski że Stary szczebel wprawił z\n"
            "Jnnego Ula w ten ktory Jest Nowy gdzie Pszczoły"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 73,
        "pagina": "fol. 35v",
        "data_rok": "1757 (17 X)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy); Antoni Wilczyński (Uczciwy manifestant)",
        "kategoria": "Wizja ula / Manifestacja",
        "opis_sprawy": "Dokończenie powtórnej wizji ula (spór o pochodzenie roju pszczół w lesie czynszowym) oraz kontrmanifestacja Antoniego Wilczyńskiego przeciwko Józefowi Gąsce o zabieranie ula w dzień świąteczny niedzielny i nachodzenie jego domu przez obcych ludzi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "35v\n"
            "były Niedzel Dwie mniey Lub Więcey y Wsobe\n"
            "były na roboty naco Stawił Jozef Gąska Swia-\n"
            "dectwo dla czego dobra poznaka powinna\n"
            "bydz roboty ktora prawie tych zaś Pszczoł\n"
            "Antoni Wilczynski bronił brac Jozefowi Gąsce\n"
            "jako sam wyznał tylko się nie przyznał do\n"
            "Pszczoł żeby Jch Wypatrzył z Swoiego Zaciągnione-\n"
            "go Ula ma to w les czynszowym które Pszczoły\n"
            "Własne były Jozefa Gąski Co przyznał y pod-\n"
            "czynił.\n\n"
            "Sub Eodem Actu\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Uczciwy Antoni Wilczyn-\n"
            "ski Solennie się Manifestował przeciw\n"
            "Uczciwego Jozefa Gąski Oto ktory maiąc\n"
            "czas dnia powszechnego do Wzięcia Ula\n"
            "ktorego Nie brał w Jnne dni tylko w dzien\n"
            "Swięty Niedzielny do tego y Manifestan-\n"
            "ta w Domu Jego przez Ludzi turbował\n"
            "Nie Uważaiąc na dzien Niedzielny ponie-\n"
            "waż miał czas rekwierowac Swoich\n"
            "pretensyi w Jnne dni nie w swięto konfu-\n"
            "zyą Czynic Manifestantowi ktory się prze-\n"
            "ciw Wspomnionego Jozefa Gąski Jako\n"
            "Naysolenniey Iterum atque Iterum Manifestuie"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 74,
        "pagina": "fol. 36r",
        "data_rok": "1757 (17–21 X)",
        "osoby_i_podmioty": "Antoni Trojczak [Antoni Troyczak] (Uczciwy); Krzysztof Rupak (Uczciwy); Tomaszowa Krzeszowska [Tomaszowa Krajowska?] (Siostra żony Antoniego Trojczaka); Piotr Gołębiowski (Świadek)",
        "kategoria": "Kwitacja / Spłata ćwierci pola",
        "opis_sprawy": "Ugoda i kwitacja z 17 X 1757 r. między Antonim Trojczakiem a Krzysztofem Rupakiem: Trojczak oddaje Rupakowi 15 złt za ćwierć pola tytułem spłaty po siostrze żony swojej Tomaszowej Krzeszowskiej (podpisy krzyżykami Krzysztofa Rupaka i świadka Piotra Gołębiowskiego) oraz nagłówek sesji z 21 X 1757 r. (piątek po św. Łukaszu).",
        "kwoty_i_podatki": "15 złt",
        "transkrypcja": (
            "35 [przekreślone]  36\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Antonim Troyczakiem a Uczci-\n"
            "wym Krzysztofem Rupakiem stała się Zgoda\n"
            "y Satysfakcya Jako Według Dekretu Sub\n"
            "Actu Fra 4ta Ante Dcam Exaudi proxima 1757\n"
            "Anno ferowanego Uczciwy Antoni Troy-\n"
            "czak oddał Uczciwemu Krzysztofowi Ru-\n"
            "pakowi Złt Polskich piętnascie dico 15\n"
            "to Jest z Cwierci Pola z ktorą Kwotę Złt\n"
            "15 tak z Swoiey Strony Jako za Siostrę\n"
            "Zony Swoiey Tomaszową Krzeszowską [Krajowską?]\n"
            "Uczciwy Antoni Troyczak Uczciwemu\n"
            "Krzysztofowi Rupakowi Spłacił kto re-\n"
            "go Antoniego Troyczaka Tomaszowę Krze-\n"
            "szowską y Jch Sukcessorow Krzysztof\n"
            "Rupak wiecznymi Czasy Kwituie Jako się\n"
            "do tey Cwierci Pola Jnteressowac nie po-\n"
            "winien Ani Sukcessorowie Jego Naco Dla\n"
            "Lepszey Wiary ręką Własną Znakiem Krzy-\n"
            "ża podpisuie się.\n"
            "Krzysztof Rupak (+)\n"
            "Przy tey Kwitacyi y oddaniu pieniędzy był ucz-\n"
            "ciwy Piotr Gołębiowski na co się Własnym Zna-\n"
            "kiem Krzyża s: podpisał\n"
            "Piotr Gołębiowski (+)\n\n"
            "Actum In Officio Composito Jurato Crasn:\n"
            "Fra 6ta post Festum Sancti Lucae Evan-\n"
            "gelistae proxima 1757 Anno"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 75,
        "pagina": "fol. 36v",
        "data_rok": "1757 (21 X)",
        "osoby_i_podmioty": "Łucja Bielecka [Lucya Bielecka] (Uczciwa młynarka stara grzebienna); Jan Szubertowski (Sławetny ławnik, deputowany); Szymon Krzeszowski (Sławetny ławnik, manifestant); Kazimierz Młynarski (Sławetny cechmistrz szewski, pozwany); Łukasz Pilaszkiewicz? [Kazimierz Pilaszkiewicz?] (Wspomniany)",
        "kategoria": "Wizja chałupki / Manifestacja / Dekret",
        "opis_sprawy": "Wizja z 21 X 1757 r. chałupki młynarki Łucji Bieleckiej przeprowadzona przez ławników Jana Szubertowskiego i Szymona Krzeszowskiego (ocena stanu technicznego i zalecenie sprzedaży na spłatę długów), manifestacja ławnika Szymona Krzeszowskiego przeciw cechmistrzowi Kazimierzowi Młynarskiemu o obrazę i odmowę deprekacji oraz początek dekretu między nimi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "36v\n"
            "Na Jnstancyą Uczciwey Lucyi Bieleckiey Młynarki Sta-\n"
            "rey Grzebienney deputowani byli z Urzędu Sław: Mężo-\n"
            "wie Jan Szubertowski y Szymon Krzeszowski Ławnicy\n"
            "do Chałupki na Wizyą Którey Chałupki duzo\n"
            "zdezelowaney Dachy Wyrażeni Mężowie obaczywszy Uwa-\n"
            "żyli że Wielkiey reperacyi potrzeba by do tey Chałupki ponie-\n"
            "waż sama Izdebka Mało co warta a reparacya wielkiego by\n"
            "kosztu Niosła Monet Wszystkie trzeba by dawac z Sciany\n"
            "Komory przecierać y Sieni ze Wszystkimi tey że chału-\n"
            "py nie można poszywać lepszemi Snopkami tylko by słomą\n"
            "targaną przykryć ponieważ ściany upaść tudzież Płatwy po-\n"
            "gniły\n\n"
            "Sub Eodem Actu\n"
            "Przed tym że Urzędem y Aktami personaliter Stanąwszy\n"
            "Sław: Szymon Krzeszowski Ław: Krasn: Solennie się Mani-\n"
            "festował przeciw Sł: Kazimierza Młynarskiego Cechmistrza\n"
            "Konsztu Szewskiego oto ktory Zadał manifestantowi wstydu\n"
            "Jako miał deprekacyą Uczynić Manifestantowi za Słowa\n"
            "ktoremi bronił że Jak by miał bydz naygorszym Są-\n"
            "dzie na Manifestanta Gdy miał Sprawę Sł: Kazimierz\n"
            "Młynarski z Uczci: Kazimierzem [Łukaszem?] Pilaszkiewiczem W czym\n"
            "Niezna się Manifestant aby miał deprekacyą od-\n"
            "dawać Kazimierza Młynarskiego ktory niesłusznie oma-\n"
            "wia Manifestanta Jakobym Uczynił deprekacyą\n"
            "co podwo razy z tym się osądził Kazimierz Mły-\n"
            "narski przeciw ktorego Wyrażony Manifestant\n"
            "Jako Naysolenniey Iterum atque Iterum Manifestuie się\n\n"
            "Sub Eodem Actu\n"
            "Między Sł: Szymonem Krzeszowskim Ław: Kras:\n"
            "Aktorem Sprawy z Jedny a Pozwanym Sł: Ka-"
        ),
        "link_swa": SWA_LINK,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part3.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do {out_path}")
