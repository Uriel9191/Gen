#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 4 (skany #76–#100 z 482)
Autentyczne transkrypcje dyplomatyczne całych stron i metadane.
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 76,
        "pagina": "fol. 37r",
        "data_rok": "1757 (21 X)",
        "osoby_i_podmioty": "Szymon Krzeszowski (Sławetny ławnik); Kazimierz Młynarski (Sławetny cechmistrz pierwszy kunsztu szewskiego, pozwany); Kazimierz Pilaszkiewicz (Wspomniany); Antoni Suliczyński (Sławetny ławnik kraśnicki)",
        "kategoria": "Dekret sądowy / Jurament",
        "opis_sprawy": "Dokończenie dekretu z 21 X 1757 r. między ławnikiem Szymonem Krzeszowskim a cechmistrzem Kazimierzem Młynarskim (kara 7 grzywien aktorowi, 3,5 grzywny sądowi; nakaz przysięgi dla ławnika Antoniego Suliczyńskiego, że nie wydał żadnej sentencji bez obecności pozwanego).",
        "kwoty_i_podatki": "7 grzywien aktorowi + 3,5 grzywny sądowi",
        "transkrypcja": (
            "36 [przekreślone]  37\n"
            "Kazimierzem Młynarskim Cechm: Pierwszym Konsztu Szew-\n"
            "skiego z drugy Strony Sąd Ninieyszy obopulny Zważywszy\n"
            "obydwum Stron Kontrowersye y Inkwizycye prze-\n"
            "sławszy z ktorych się pokazało że aby aktor miał bydz\n"
            "Naygorszym następcą w Sądzie podczas Dekretu ferowane-\n"
            "go Między Pozwanym y Kazimierzem Pilaszkiewi-\n"
            "czem Jako Zadał Pozwany Aktorowi mając Za Następ-\n"
            "cę Swego Jako miał przysięgac czego mu niedowiodł Zadnym Swiadectwem\n"
            "tylko miał mieć Informacyią od Sławet: Antoniego Suliczyń-\n"
            "skiego Ław: Krasn: Jakoby Swiadczą Inkwizycye Zaco Po-\n"
            "zwany powinien dac aktorowi Grzywien Siedm Sądo-\n"
            "wi Grzywien puł Czwarty ponieważ się niechciał\n"
            "Wypuscic Juramentem w tym Jako Rzekł mu Antoni\n"
            "Suliczyński niedał Zadney Informacyi y nie wydał pro-\n"
            "nym Jakiey Sentencyi byli wszakże przez niego y\n"
            "Sław: Antoni Suliczyński Ław: Kras: dla Aresztowania\n"
            "Stallum Swoie w Sądzie ze miał wydac Sentencyą\n"
            "ydąc Informacyi Pozwanemu Jak by Sobie postąpic\n"
            "mogł w sprawie tey że z Wyrażonym Kazimierzem\n"
            "Pilaszkiewiczem Naco Sław: Antoni Suliczyński\n"
            "ma Wypełnic Jurament na piątek blisko Następujący\n"
            "w tey Rocie Jako Zadney Sentencyi Nie Wydał przed\n"
            "Pozwanym w sprawie Jego z Kazimierzem Pilaszkiewi-\n"
            "czem po wykonanym Juramencie Sław: Antoni\n"
            "Suliczyński dopiero będzie miał Wolne Mieysce\n"
            "Swoie Zasiadac w Sądzie a Gdy by Zaś Sł:\n"
            "Antoni Suliczyński Juramentu Niewypełnił\n"
            "W tey Za Wydanie Sentencyi odpowiadac będzie\n"
            "powinien Sądowi z ktorym Sąd Antonim Suli-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 77,
        "pagina": "fol. 37v",
        "data_rok": "1757 (21 X)",
        "osoby_i_podmioty": "Antoni Suliczyński (Sławetny ławnik); Kazimierz Młynarski (Sławetny); Andrzej Janczorkiewicz [Jędrzej Janczorek] (Uczciwy aktor); Marcin Koza (Uczciwy pozwany); Jan Lubartowski (Sławetny ławnik i mieszczanin kraśnicki, manifestant)",
        "kategoria": "Dekret / Manifestacja",
        "opis_sprawy": "Zakończenie dekretu Krzeszowski vs Młynarski, dekret w sprawie Andrzeja Janczorkiewicza przeciw Marcinowi Kozie o oranie, grabienie i żyto (nakaz zapłaty 3 zł 5 gr i osadzenie wieży) oraz początek manifestacji z 21 X 1757 r. ławnika Jana Lubartowskiego przeciwko wydawaniu sentencji bez delatora.",
        "kwoty_i_podatki": "3 zł 5 gr",
        "transkrypcja": (
            "37v\n"
            "czynskim Zostawuie Salva Prawa Pozwanemu kto-\n"
            "ry po przeczytanym Dekrecie ma Zasieśc na Wieżę\n"
            "y wynisc Niepowinien poki Zadosyc nie Uczyni\n"
            "Według Dekretu Mocą Zwierzchnosci Naszey przyka-\n"
            "zuiemy\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Jędrzeiem Janczorkiem Aktorem Sprawy\n"
            "z Jedney a Pozwanym Uczci: Marcinem Kozą z drugy Stro-\n"
            "ny Sąd Ninieyszy Zważywszy obydwu Stron preten-\n"
            "sye Koszta z Strony Dobrowolnie obydwie przy-\n"
            "znały to Jest ratione orania y Zżęcia tudzież\n"
            "Koszenia grabienia Ktore pretensye po-\n"
            "dał aktor do Pozwanego Pozwany zaś podał\n"
            "pretensye Zyta puł korca za ktore Z y tey\n"
            "casy Złt 4 reszty Zostaie Złt 3 gr 5\n"
            "ktore Pozwany Instantanee oddac Aktoro-\n"
            "wi powinien ratione zaś podupki Zostawu-\n"
            "ie Salva Aktorowi Pozwany ma Zasieśc\n"
            "Wieżę poki Zadosyc Nie Uczyni Według De-\n"
            "kretu Mocą Zwierzchnosci Naszey przyka-\n"
            "zuiemy Aktor kontentował się Dekretem\n\n"
            "Actum In Officio Composito Jurato\n"
            "Crasn: Fra 6ta post Festum Sancti\n"
            "Lucae Evangelistae proxima 1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter Staną-\n"
            "wszy Sł: Jan Lubartowski Ław: y Miesz: Kras: Solen-\n"
            "nie się Manifestował przeciw oto Jż Jest donie-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 78,
        "pagina": "fol. 38r",
        "data_rok": "1757 (21–24 X)",
        "osoby_i_podmioty": "Jan Lubartowski (Sławetny ławnik); Marcin Morel (Sławetny aktor); Walenty Rachoń [Walenty Rachun] (Pozwany); Stanisław Bryszkiewicz (Sławetny burmistrz i pisarz kraśnicki, manifestant); Chrzanowski (Jegomość Pan gubernator)",
        "kategoria": "Manifestacja / Dylacja",
        "opis_sprawy": "Dokończenie manifestacji Jana Lubartowskiego o wydanie sentencji bez delatora, dylacja w sprawie Marcina Morela vs Walenty Rachoń do środy oraz początek manifestacji z 24 X 1757 r. (poniedziałek przed śś. Szymonem i Judą) burmistrza Stanisława Bryszkiewicza przeciw JP Chrzanowskiemu gubernatorowi o obelgi i groźby.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "37 [przekreślone]  38\n"
            "siona w Urzędzie Jakoby miał Sentencyą Wydowac do\n"
            "Czego nieznaiący się Manifestant Solennie się Mani-\n"
            "festuie aby Sław: Magistrat Wydał Delatora Ktory\n"
            "aby dowiodł Sław: Manifestantowi Jakoby miał dzi-\n"
            "wnie Wydac Sentencyą Coby to było przeciw\n"
            "Prawu Maydeburskiemu Lecz że się nie zna\n"
            "się Manifestant aby Wydał Sądy Lub Wy-\n"
            "wiodł Zapewne Sentencyą Aby mu był Wyda-\n"
            "ny Delator oto się Jako Naysolenniey Iterum\n"
            "atque Iterum Manifestuie\n\n"
            "Sub Eodem Actu\n"
            "W sprawie Między Sław: Marcinem Morelem Akto-\n"
            "rem Sprawy a Pozwanym Walentym Rachuniem\n"
            "ato ratione publiki Sąd daie Dilacyą do Srody Na-\n"
            "stępuiącey ponieważ się Aktor odwodzi na Swiade-\n"
            "ctwo pod ktorą dilacyą Obydwie Strony maią Sta-\n"
            "wac do Sądu y Aktor Swiadkow Stawic na ter-\n"
            "min Wyży Wyrażony bez Zadnych Pozwow.\n\n"
            "Actum In Officio Composito Jurato\n"
            "Crasnicensi Fra 2da Ante Festum\n"
            "Simonis et Judae Apostolorum proxima\n"
            "1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personali-\n"
            "ter Stanąwszy Sławetny Stanisław Brysz-\n"
            "kiewicz Burm: y Pisarz Krasn: Solennie się\n"
            "Manifestował przeciw Jmci Pana Chrzanow-\n"
            "skiego Gubernatora Stroszowskiego ktory Nimia-\n"
            "wszy Zadney racyi Do Sław: Manifestanta\n"
            "Ktorego bez Wszelkiey dyskrecyi połayko-\n"
            "wał z tym Dokładem że Ja tyle Mogę"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 79,
        "pagina": "fol. 38v",
        "data_rok": "1757 (24 X)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz (Sławetny burmistrz i pisarz); Chrzanowski (Jegomość Pan gubernator)",
        "kategoria": "Manifestacja / Konflikt z gubernatorem",
        "opis_sprawy": "Dokończenie manifestacji burmistrza Stanisława Bryszkiewicza przeciwko JP Chrzanowskiemu, który najechawszy na miasto z kijem pobił i sponiewierał wójta i burmistrza, groził żonie manifestanta i chciał zabierać ryby; Bryszkiewicz ucieka się pod protekcję Pana Starosty.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "38v\n"
            "co y sam Pan Starosta więc Mani-\n"
            "festant Nieznaiąc się gdyż Podtenczas Aktor-\n"
            "duiąc Jmć P. Chrzanowski ktory Zawsze\n"
            "bydz Mieszczaninom y Urzędnikom przychylny\n"
            "do Jego powinnosci to Czynic y oddac Ale\n"
            "Maiąc krzywdę Wielką od Jmć Pana Chrza-\n"
            "nowskiego Gubernatora Ktory Za Czasu Słu-\n"
            "żby u Jmć P. Gliszczyńskiego Upiwszy się w mie-\n"
            "scie poszedł komu Ledwie Zony Mani-\n"
            "festanta niezabił po tym tegoż Manife-\n"
            "stanta Ktory przyjechał z Olszanki [?]\n"
            "kijem zbił y sponiewierał naco ma\n"
            "Manifestant Wielu Swiadectwa Niespomi-\n"
            "naiąc tego że Jmć P. Chrzanowski po\n"
            "kilka razy Manifestanta chciał bic Na\n"
            "konia y Sław: P. Woyta chciał szab-\n"
            "rybami [?] y nachaiwac Ktorey krzywdy\n"
            "Niemogąc znosic Manifestant y Sła-\n"
            "wetny Woyt Krasn: Czyniąc rekurs do\n"
            "Respektu JW Pana y Dobrodzieia Secutardo [?]\n"
            "Chyba w Respekcie JW Pana ponie-\n"
            "waż będąc w tak Niebespiecznej Jurysdykcyi Sławetny\n"
            "Manifestant y Zacnie Sławetny P. Woyt Ma-\n"
            "niski Ledwie Wyniesc się nie mogą z Kra-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 80,
        "pagina": "fol. 39r",
        "data_rok": "1757 (24–25 X)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz (Burmistrz); Chrzanowski (Jegomość Pan gubernator); Michał Grymusa [Grymuza?] (Sławetny magister kunsztu szewskiego); Antoni Okoń (Sławetny pozwany); Marcin Morel (Sławetny deputat przeszły); Walenty Rachoń [Rachun] (Uczciwy szwagier M. Morela)",
        "kategoria": "Manifestacja / Komplanacja",
        "opis_sprawy": "Zakończenie manifestacji Stanisława Bryszkiewicza przeciw JP Chrzanowskiemu, manifestacja z 25 X 1757 r. (wtorek przed śś. Szymonem i Judą) szewca Michała Grymusy przeciw Antoniemu Okoniowi o publiczne obelgi i potłuczenie oraz początek ugody między Marcinem Morelem a jego szwagrem Walentym Rachoniem.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "38 [przekreślone]  39\n"
            "snika gdzie tylko JW Pana y Dobrodzieia Jak\n"
            "Utrzymac może Protekcyą o ktorą Supplikuią\n"
            "Manifestuiąc się Przeciw Jmć Pana Chrzanow-\n"
            "skiego quam Solennissime Iterum atque Iterum\n\n"
            "Actum In Officio Composito Ju-\n"
            "rato Crasn: Fra 3tia Ante Festum\n"
            "Sancti Simonis et Judae Apostolorum\n"
            "proxima 1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Sł: Michał Grymusa Magister\n"
            "Konsztu Szewskiego Solennie się Manifesto-\n"
            "wał przeciw Sław: Antoniego Okonia oto\n"
            "ktory Nimiawszy Zadney pretensyi do Mani-\n"
            "festanta Ktorego Niegodziwymi Słowy publi-\n"
            "kował potrącał y policzkował o ktorą pub-\n"
            "likę konfuzyą y policzkowanie przeciw Wspomnio-\n"
            "nego Sław: Antoniego Okonia Wyrażony Mani-\n"
            "festant Jako Naysolenniey Iterum atque Iterum ma-\n"
            "nifestuie się\n\n"
            "Sub Eodem Actu\n"
            "Stała się Zgoda Między Sław: Marcinem Mo-\n"
            "relem Deput: przeszłym y Uczci: Walentym\n"
            "Rachuniem Szwagrem Jego ato ratione po-\n"
            "wtorny Czyli publiki Jako Swiadczy Obydwa Stron\n"
            "Manifesta w ktorych pretensyach Uczciwy Wa-\n"
            "lenty Rachun przez godnych Ludzi Uczynił De-\n"
            "prekacyą Solenną Sław: Marcinowi w Domu\n"
            "Jego tudzież y na rezydencyi Ktory Wraża"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 81,
        "pagina": "fol. 39v",
        "data_rok": "1757 (25 X)",
        "osoby_i_podmioty": "Marcin Morel (Sławetny); Walenty Rachoń [Rachun] (Uczciwy); Łukasz Krzeszowski (Sławetny rezydent kraśnicki, mediator); Jan Lubartowski (Sławetny ławnik kraśnicki, mediator); Michał Krzywicki (Sławetny wójt i sędzia kraśnicki, manifestant); Stanisław Bryszkiewicz (Sławetny burmistrz)",
        "kategoria": "Komplanacja / Manifestacja wójta",
        "opis_sprawy": "Dokończenie ugody Marcina Morela z Walentym Rachoniem (pośrednicy: rezydent Łukasz Krzeszowski i ławnik Jan Lubartowski; podpisy krzyżykami) oraz początek manifestacji wójta Michała Krzywickiego przeciw rezydentowi Łukaszowi Krzeszowskiemu, burmistrzowi Stanisławowi Bryszkiewiczowi i ławnikowi Janowi Lubartowskiemu o publiczne znieważenie.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "39v\n"
            "Activitatem Sław: Marcinowi Morelowi y co mogł\n"
            "Miec pretensyi Uczciwy Walenty Rachun do\n"
            "Sław: Marcina Morela to Wszystko dla Miłosci\n"
            "P. Boga odpuscił y Activitatem Sław: Marcino-\n"
            "wi Morelowi przywrocił Jako Niegodziwemi\n"
            "Słowem dosyć y dał okazyą do Prawa w czym\n"
            "Obydwie Strony ze Wszelkich pretensyi kwi-\n"
            "tuią się ponieważ Uczci: Walenty Rachun\n"
            "Uczynił Satysfakcyą Sław: Marcinowi Mo-\n"
            "relowi Ktora Zgoda Stała się przez Sławet-\n"
            "nych Łukasza Krzeszowskiego Rezydenta\n"
            "na ten czas Jana Lubartowskiego Ław:\n"
            "Krasn: w domu Sław: Marcina Morela na\n"
            "co Obydwie Strony Dla Lepszey Wiary y Wa-\n"
            "gi Znakiem Krzyża Sgo podpisali się\n"
            "Sław: Marcin Morel (+)\n"
            "Uczciwy Walenty Rachun (+)\n\n"
            "Sub Eodem Actu\n"
            "Przed tym że Urzędem y Aktami personaliter\n"
            "Stanąwszy Zacnie Sław: Michał Krzywicki\n"
            "Woyt y Sędzia Krasn: Solennie się manifesto-\n"
            "wał przeciw Sław: Mężow Łukasza Krze-\n"
            "szowskiego Rezydenta na ten czas Stanisła-\n"
            "wa Bryszkiewicza Burm: Jana Lubartowskie-\n"
            "go Ław: oto ktory naszli na Rezydencyi\n"
            "Zacnie Sław: Manifestanta Osobliwie Sławet:"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 82,
        "pagina": "fol. 40r",
        "data_rok": "1757 (25 X – 14 XI)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt kraśnicki); Łukasz Krzeszowski (Sławetny); Stanisław Bryszkiewicz (Sławetny burmistrz i pisarz); Jan Lubartowski (Sławetny ławnik); Szymon Krzeszowski (Sławetny ławnik kraśnicki); Grzegorz Pilaszkiewicz (Sławetny burmistrz)",
        "kategoria": "Manifestacja / Zapis długu na ogrodzie",
        "opis_sprawy": "Dokończenie manifestacji wójta Michała Krzywickiego przeciw rajcom i ławnikom oraz wpis z 14 XI 1757 r. (poniedziałek po św. Marcinie): zapis długu 20 złt zaciągniętego przez wójta Michała Krzywickiego u ławników Jana Lubartowskiego i Szymona Krzeszowskiego na własną potrzebę, zabezpieczonego na własnym ogrodzie za domostwem.",
        "kwoty_i_podatki": "20 złt",
        "transkrypcja": (
            "39 [przekreślone]  40\n"
            "Łukasz Krzeszowski publikował Zacnie Sław: Ma-\n"
            "nifestanta y z laską porwał się do Niego Mowiąc\n"
            "że Nimaiey Za Woyta a Sław: Stanisław Brysz-\n"
            "kiewicz Mu do rzeczy gadał a Zaś Sław: Jan\n"
            "Lubartowski niema Zacnie Sł: Manifestan-\n"
            "ta Za Woyta ale Za hultaja o ktorą pu-\n"
            "blikę y nieznośną konfuzyą Zacnie Sław: Ma-\n"
            "nifestant przeciw Sław: Mężow Wyrażonych\n"
            "Mężow Jako Naysolenniey Iterum atque Iterum\n"
            "Manifestuie się\n\n"
            "Actum In Officio Consulari Jurato\n"
            "Crasnicensi Fra 2da post Festum\n"
            "Sancti Martini Pontificis 1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Zacnie Sław: Michał Krzywicki Zeznał\n"
            "Jako na pilną potrzebę Swoię Zaciągnął Złt Tych\n"
            "Dwadziescia u Sł: Mężow Jana Lubartowskie-\n"
            "go y Szymona Krzeszowskiego Ław: Krasn: w kto-\n"
            "rey Kwocie Zacnie Sł: Woyt Krasn: Zapisuie\n"
            "się na Ogrodzie Swoim Własnym do Domostwa\n"
            "Należącym Ktory Ogrod Ostępuiąc do rąk Swo-\n"
            "ich bez Wszelkiey przeszkody Kredytorowie Wol-\n"
            "ni do Używania Jego y pożytku Odebrac będą\n"
            "powinni gdyby przed Czasem Tegoż Nie oddał\n"
            "Wyrażoney Kwoty Zacnie Sł: P. Michał Krzywi-\n"
            "cki Woyt Krasn: ktory gdyby przyszłego Czasu\n"
            "kontrował y puscił Kredytorom Swoim Ogrod\n"
            "Wyrażonego Nie chciał Wtym defendowac będzie\n"
            "bydz powinni Sł: Mężowie Grzegorz Pilaszkiewicz\n"
            "Rezyd: na ten czas Stanisław Bryszkiewicz"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 83,
        "pagina": "fol. 40v",
        "data_rok": "1757 (14–29 XI)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt); Stanisław Bryszkiewicz (Pisarz i burmistrz); Grzegorz Pilaszkiewicz (Sławetny rezydent); Jakub Grzybka [Jakob Grzybka] (Uczciwy poszkodowany); Wawrzyniec Jardzik [Gardzik?] (Sprawca pobicia)",
        "kategoria": "Zapis długu / Zgoda o pobicie",
        "opis_sprawy": "Dokończenie zapisu długu wójta Michała Krzywickiego z podpisami własnoręcznymi (`Michael Krzywicki W. K.`, `Stanisław Bryszkiewicz Pisarz`) oraz początek zgody z 29 XI 1757 r. (wigilia św. Andrzeja) między Jakubem Grzybką a Wawrzyńcem Jardzikiem o pobicie i deprekację.",
        "kwoty_i_podatki": "20 złt",
        "transkrypcja": (
            "40v\n"
            "Burmistrz Krasn: powinni y Niedopuszczac Zacnie\n"
            "Sł: P. Woyta Krasn: do Używania Tego Ogrodu\n"
            "Naco Dla Lepszey Wiary wraz z Sł: Woytem\n"
            "Zacnie Sł: Zapisuią się ktory kwotę Wprzód Przed\n"
            "oddac Kredytorom Sł: P. Woyt powinien a In quantum by Nie\n"
            "oddał na Termin Wyrażony tylko oddawał w Czasie Wios-\n"
            "ny to Kredytorom Należy oddac powinien\n"
            "Michael Krzywicki W. K:\n"
            "Stanisław Bryszkiewicz Pisarz m: k:\n"
            "Inquantum by zas Niemał Sposobnosci Wyrażoney Kwo-\n"
            "ty Zacnie Sł: P. Woyt Kras: oddac Kredytorom tedy my\n"
            "Defensorowie oddac powinniśmy, a ogrod w tej Kredycie\n"
            "trzymac nacosmy podpisuiemy\n"
            "Stanisław Bryszkiewicz B. K.\n"
            "Grzegorz Pilaszkiewicz R. K.\n\n"
            "Actum In Officio Composito Ju-\n"
            "rato Crasnicensi In Vigilia Fe-\n"
            "sti Sancti Andreae Apostoli\n"
            "1757 Anno\n\n"
            "Stała się Zgoda Między Stronami z Jedney\n"
            "Uczciwym Jakobem Grzybką z Drugiey Wa-\n"
            "wrzyncem Jardzykiem ato ratione pobicia\n"
            "Jakoba Grzybki przez Wawrzynca Jardzyka\n"
            "w czym Satysfakcyą Wawrzyniec Jardzyk Uczy-\n"
            "nił Jakobowi Grzybce Deprekacyą Uczynił\n"
            "tudzież deprekacyą y Koszta Wrócił czego Wy-\n"
            "rażony Jakub Grzybka Kwituie Wawrzyn-\n"
            "ca Jardzyka Jako Zadney pretensyi osobi-\n"
            "cie Sobie Miec Niepowinien do Wawrzynca"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 84,
        "pagina": "fol. 41r",
        "data_rok": "1757 (29 XI)",
        "osoby_i_podmioty": "Jakub Grzybka (Uczciwy); Katarzyna Grzybczyna (Uczciwa żona Jakuba); Wawrzyniec Jardzik [Gardzik?] (Uczciwy); Antoni Pilaszkiewicz (Sławetny ławnik, świadek); Szymon Koszowski [Kroszowski?] (Sławetny ławnik, świadek); Andrzej Kosecki (Jegomość Pan); Walenty Jorgiel [Gorgiel?] (Uczciwy); Marcin Morel (Sławetny); Maciej Fruga (Uczciwy ojciec); Paweł Fruga (Syn Macieja); Mikołaj Nowak (Uczciwy); Józef Nowak (Syn Mikołaja); Michał Krzywicki (Sławetny wójt)",
        "kategoria": "Zgoda / Kwitacje / Obraza wójta",
        "opis_sprawy": "Dokończenie zgody Jakuba Grzybki i Katarzyny Grzybczyny z Wawrzyńcem Jardzikiem (podpisy krzyżykami), kwitacja JP Andrzeja Koseckiego dla Walentego Jorgiela i Marcina Morela z kondemnaty, kwitacja Macieja i Pawła Frugów dla Mikołaja i Józefa Nowaków z 14 grzywien dekretu trybunalskiego oraz początek sprawy obrazy wójta Michała Krzywickiego przez Pawła Frugę.",
        "kwoty_i_podatki": "14 grzywien (dekret trybunalski)",
        "transkrypcja": (
            "40 [przekreślone]  41\n"
            "Jardzyka tak Sam przez się Jako Braci Swoich\n"
            "Lub przez Inne Subordynowane Osoby Naco\n"
            "Obydwie Strony Dla Lepszey Wiary Rękami Włas-\n"
            "nymi podpisuią się Ktora by Zaś Strona na-\n"
            "potym te pretensye renowowac Miała Zakła-\n"
            "da się Grzywien Czternascie y Wieży Tydzien Na tey\n"
            "Zgodzie byli Sł: Mężowie Antoni Pilaszkiewicz\n"
            "y Szymon Koszowski Ław: Krasn:\n"
            "Jakob Grzybka (+)\n"
            "Katarzyna Grzybczyna (+)\n"
            "Wawrzyniec Jardzyk (+)\n\n"
            "Sub Eodem Actu\n"
            "Jmć Pan Jędrzey Kosecki Imieniem Swego y\n"
            "Samuela Brata Swego Kwituie Sław: Mar-\n"
            "cina Morela y Uczciwego Walentego Jorgiela\n"
            "z Kondemnaty naco się ręką Własną przy ob-\n"
            "ecności Sł: Szymona Koszowskiego Ław: Krasn:\n"
            "podpisuie: Andrzey Kosecki\n\n"
            "Sub Eodem Actu\n"
            "Uczciwy Maciey Fruga z Pawłem Synem Swoim\n"
            "Kwituią Uczciwego Mikołaia Nowaka y Jozefa\n"
            "Syna Jego Jako Odebrali Satysfakcyą Według\n"
            "Dekretu Trybunalskiego Grzywien Czternascie\n"
            "naco się podpisuią ręką Własną:\n"
            "Maciey Fruga Ociec (+)\n"
            "Paweł Fruga Syn Jego (+)\n\n"
            "Actum In Officio Composito Crasn: In Vigi-\n"
            "lia Festi S. Andreae Apostoli 1757 Anno\n\n"
            "Maiąc Urazę czyli offensę dla Siebie Zacnie Sł: P. Michał\n"
            "Krzywicki Woyt Krasn: przez Pawła Frugę ktory bez\n"
            "Zadney Okazyi uprzykrzoney Niegodziwymi Słowy"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 85,
        "pagina": "fol. 41v",
        "data_rok": "1757 (29 XI – 5 XII)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt kraśnicki); Paweł Fruga; Maciej Fruga (Ojciec Pawła); Grzegorz Pilaszkiewicz (Sławetny rezydent); Łukasz Krzeszowski (Sławetny burmistrz kraśnicki); Jan Lubartowski (Sławetny ławnik kraśnicki); Samuel Kosecki (Urodzony); Andrzej Kosecki (Brat Samuela); Walenty Jorgiel [Gorgiel?] (Uczciwy)",
        "kategoria": "Deprekacja wójtowi / Kwitacja trybunalska",
        "opis_sprawy": "Dokończenie sprawy o obrazę wójta Michała Krzywickiego przez Pawła Frugę (przebaczenie za wstawiennictwem rezydenta Grzegorza Pilaszkiewicza, burmistrza Łukasza Krzeszowskiego i ławnika Jana Lubartowskiego pod wadium 14 grzywien i 4 niedziel wieży; podpis ojca Macieja Frugi) oraz początek kwitacji z 5 XII 1757 r. urodzonego Samuela Koseckiego dla Walentego Jorgiela.",
        "kwoty_i_podatki": "Wadium 14 grzywien",
        "transkrypcja": (
            "41v\n"
            "Krzywickiego Woyta Krasn: Oczym dowiedziawszy się\n"
            "Ociec Tego Pawła Frugi Uprosiwszy Sobie Za Przy-\n"
            "iacioł Sławetnych Mężow Grzegorza Pilaszkie-\n"
            "wicza Rezydenta na ten czas Jana Lubartow-\n"
            "skiego Ław: Krasn: Łukasza Krzeszowskiego\n"
            "Burm: Krasn: ktorzy Imieniem Pawła Fru-\n"
            "gi y Macieia Oyca Jego Uczynili Solenną De-\n"
            "prekacyą Zacnie Sł: P. Michałowi Krzywic-\n"
            "kiemu Woytowi w Domu Jego Ktory Urazę Swoię\n"
            "Zacnie Sł: P. Woyt Krasnicki dla Miłosci Pana\n"
            "Boga y przez Wyrażonych Przyiacioł odpuscił\n"
            "y Darował Pawłowi Frudze Inquantum by zaś\n"
            "Kiedykolwiek Jakowa postpozycya\n"
            "renowowana y ponowiona Lub przez Pawła Fru-\n"
            "gę lub Macieia Oyca Jego w czym Przyiaciele\n"
            "Wyży Wyrażeni Zakładaią Winy Grzywien Dwa-\n"
            "nascie Czternascie y Wieży Niedziel Cztery Naco\n"
            "Wyży Wyrażony Ociec z Synem pozwolał Naco\n"
            "Dla Lepszey rękami Własnemi Znakiem Krzy-\n"
            "ża Sgo podpisali się\n"
            "Maciey Fruga Imieniem Swym y Syna\n"
            "Swego Pawła podpisuie się (+) (+)\n\n"
            "Actum In Officio Composito Jurato Crasn: In\n"
            "Vigilia Festi S. Nicolai Episcopi 1757.\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Slachetny Urodzony Jmć P. Samuel Kosec-\n"
            "ki przy dobrey reflekcyi będący Zeznał Jako\n"
            "Stała mu się Zadosyc od Uczci: Walentego Jorgie-\n"
            "la Mieszcz: Kras: z ktorym Miał Prawo Jmć Pan\n"
            "Samuel Kosecki w Przes: Tryb: Zamoyskim"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 86,
        "pagina": "fol. 42r",
        "data_rok": "1757 (5–8 XII)",
        "osoby_i_podmioty": "Samuel Kosecki (Urodzony); Andrzej Kosecki (Brat Samuela, plenipotent); Walenty Jorgiel [Gorgiel?] (Uczciwy); Wojciech Ćwich [Woyciech Cwicha] (Uczciwy); Łukasz Pałka (Uczciwy)",
        "kategoria": "Kwitacja / Zgoda potrybunalska",
        "opis_sprawy": "Zakończenie i własnoręczny podpis Samuela Koseckiego na kwitacji dla Walentego Jorgiela oraz ugoda z 8 XII 1757 r. (Niepokalane Poczęcie NMP) między Wojciechem Ćwichem a Łukaszem Pałką po dekrecie Trybunału Zamoyskiego (wadium 14 grzywien i 2 niedziele wieży; podpisy krzyżykami).",
        "kwoty_i_podatki": "Wadium 14 grzywien",
        "transkrypcja": (
            "41 [przekreślone]  42\n"
            "gdzie Otrzymał Kondemnatę na Uczci: Jorgiela wobec\n"
            "tego przez plenipotenta Brata Swego Jmć Pana Jędrze-\n"
            "ia Koseckiego w czym Kwituie Wyrażonego Uczci:\n"
            "Walentego Jorgiela tak z Kondemnaty Jako y Wszel-\n"
            "kiey pretensyi Jako Swiadczy Zgoda Przyiaciel-\n"
            "ska Komplanacya naco Dla Lepszey Wiary ręką\n"
            "Własną Jmć P. Samuel Kosecki ręką Własną podpisu-\n"
            "ie się: Samuel Kosecki\n\n"
            "Actum In Officio Composito\n"
            "Jurato Crasn: In Festo Immaculatae Con-\n"
            "ceptionis B. V. Mariae 1757 Anno\n\n"
            "Maiąc Prawo Uczciwy Woyciech Cwicha z Uczci-\n"
            "wym Łukaszem Pałką Między ktorymi Stanął\n"
            "Dekret w Przes: Tryb: Zamoys: w rożnych pre-\n"
            "tensyach Według ktorego Dekretu U-\n"
            "czynił Satysfakcyą Uczciwy Łukasz Pałka\n"
            "Satysfakcyą Uczci: Woyciechowi Cwiche we\n"
            "Wszelkich pretensyach ktore doniesione były\n"
            "y podane do Przes: Tryb: Zamoys: w czym Obydwie\n"
            "Strony Kwituią się z tych pretensyi a Ktora\n"
            "by Strona Kiedykolwiek te pretensye pono-\n"
            "wic y renowowac miała Zakłada się Vadium\n"
            "Grzywien Dwanascie Czternascie y Wieży Niedziel\n"
            "Dwie Naco Obydwie Strony dla Lepszey Wiary\n"
            "rękami Własnemi Znakiem Krzyża Sgo\n"
            "podpisali się\n"
            "Woyciech Cwicha (+)\n"
            "Łukasz Pałka (+)"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 87,
        "pagina": "fol. 42v",
        "data_rok": "1757 (12 XII)",
        "osoby_i_podmioty": "Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, manifestant); Józef Nowak (Syn Mikołaja); Maciej Fruga (Pozwany); Wawrzyniec Starobrat (Wspomniany); Antoni Poniatowski [Pontowski?] (Wspomniany); Herszko z Chrzanowa? [Herszek] (Żyd wspomniany)",
        "kategoria": "Manifestacja",
        "opis_sprawy": "Manifestacja z 12 XII 1757 r. (dzień przed św. Łucją) Mikołaja Nowaka przeciw Maciejowi Frudze, który mimo zaspokojenia dekretu trybunalskiego przez syna manifestanta Józefa Nowaka publicznie oskarża ich o kradzież żydowskiego towaru i spory z Antonim Poniatowskim oraz żydem Herszkiem.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "42v\n"
            "Actum In Officio Composito Jurato Crasni-\n"
            "censi pridie Festi Sanctae Luciae 1757 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter Staną-\n"
            "wszy Uczciwy Mikołay Nowak Przedm: Krasn: Solen-\n"
            "nie się Manifestował przeciw Macieia Frugi Oto ktory\n"
            "Miał z Manifestanta Synem Sprawę w Trybunale\n"
            "Skargi Zony Swoiey w ktorey Sprawie lubo Stanął\n"
            "Dekret w Przeswiętnym Trybunale gdzie Syn Manife-\n"
            "stanta był Obwiniony Według ktorego Dekretu\n"
            "Manifestant Uczynił Zadosyc grzywny oddał ale teraz\n"
            "Lub nie tylko dowiedziawszy się z Strony Macieia Fru-\n"
            "gi ktorzy byli Swiadkami że Sami bili Syna Mani-\n"
            "festanta Jozefa Nowaka po tym że Zadał Maciey\n"
            "Fruga że Jakoby miał bydz Wawrzyniec Starobrat\n"
            "kupionego y na tym Zabranego Zydowskiego Czego nie\n"
            "dowiodł Maciey Fruga ani dowiesc nie może Ma-\n"
            "nifestantowi po tym Maciey Fruga z Ważywszy się po-\n"
            "dał niesłuszną Skargę do Kata że Ociec bro-\n"
            "niąc Syna Swego Zadrapał Antoniego Pontowskie-\n"
            "go y Zyda Herszka z Chrzanowa Według ktorych\n"
            "ktorzy Maciey Fruga nie miał Zadney preten-\n"
            "syi bo to była rzecz za Dekretem pro Varia Gdzie\n"
            "Zadrapał Antoniego Pontowskiego y Zyda Herszka\n"
            "Chrzanowskiego to to Sprawę zagonił y zlikwidował\n"
            "że Jako Antoni Pontowski y Zyd Herszek Chrzanowski"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 88,
        "pagina": "fol. 43r",
        "data_rok": "1757 (12–15 XII)",
        "osoby_i_podmioty": "Mikołaj Nowak (Manifestant); Józef Nowak (Syn); Maciej Fruga; Paweł Fruga; Jan Wiatrek [Jan Wiatr] (Zeznający); Adam Tokarczyk (Żołnierz królewski Augusta III, były zastawca); Antoni Janicki (Wierzyciel pierwszy); Adamowa Tokarzowa (Żona Adama, spłacająca zastaw)",
        "kategoria": "Manifestacja / Wykup zastawu ogrodu",
        "opis_sprawy": "Dokończenie manifestacji Mikołaja Nowaka przeciw Maciejowi i Pawłowi Frugom oraz zeznanie z 15 XII 1757 r. (czwartek przed św. Tomaszem) Jana Wiatrka o ogrodzie na Zarzeczu zastawionym za 12 złt przez wziętego do wojska króla Augusta III Adama Tokarczyka (pierwotnie u Antoniego Janickiego) i wykupionym przez jego żonę Adamową Tokarzową.",
        "kwoty_i_podatki": "12 złt (wykup zastawu ogrodu)",
        "transkrypcja": (
            "42 [przekreślone]  43\n"
            "Rownież kontentował się że Maciey Fruga bił\n"
            "tego że Manifestant katowany y Syn Jego\n"
            "był bity z Strony Frugi w czym Uczyniwszy Za-\n"
            "dosyc Dekretowi Przes: Tryb: Zamoys: de Noviter\n"
            "repertis documentis przeciw Macieia y Pawła\n"
            "Frugow Jako Naysolenniey Iterum atque Iterum Ma-\n"
            "nifestuie się\n\n"
            "Actum In Officio Composito Jurato Cra-\n"
            "snicensi Feria Quinta Ante Festum\n"
            "S. Thomae Apostoli proxima 1757 Anno\n\n"
            "Ja Niżey na podpisie Wyrażony Zeznaię tym Skryptem\n"
            "iż trzymaiąc Ogrod Zastawnym Sposobem po Jmci\n"
            "Panu Antoni Janickim Nieboszczykowi Pawłowi Wiatrowi\n"
            "a tym czasem ten zaś był Ogrod Zastawny przez\n"
            "Adama Tokarczyka ktory Wzięty był Za Zołnierza\n"
            "y dany Krolowi Jmci Nayiasnieyszemu Augustowi\n"
            "Ktory Ogrod ten że Adam Zastawił był Jmć Panu\n"
            "Antoniemu Janickiemu Dawszy ręczną Kartę aby\n"
            "Ktokolwiek z Sukcessorow oddał by Złt Dwanascie\n"
            "ten Ogrod odebrac powinien w posessyą Swoię\n"
            "Zaczym Naybliższa y Naturalna Sukcessorka Ada-\n"
            "mowa Tokarzowa Zona Wyży Wspomnionego Ada-\n"
            "ma Tokarczyka oddała mi Złt Dwanascie w Urzę-\n"
            "dzie Ktory Wyrażony Ogrod Leżący na Przedmiesciu\n"
            "Zarzyca przeciw Cwierci Moiey puszczam w Posessyą\n"
            "Wyrażoney Adamowey Tokarzowey Ktorą Kwituię\n"
            "z Odebrania Złotych Dwanastu y Jey Sukcesso-\n"
            "row Naco Dla Lepszey Wiary y Wagi Nieumieią-\n"
            "cy pisma Znakiem Krzyża podpisuię się\n"
            "Jan Wiatrek (+)"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 89,
        "pagina": "fol. 43v",
        "data_rok": "1758 (11 I)",
        "osoby_i_podmioty": "Michał Posuniak (Uczciwy aktor); Adam Posuniak (Brat chory); Kazimierz Młynarski (Sławetny cechmistrz pierwszy kunsztu szewskiego, pozwany); Antoni Okoń (Majster kunsztu szewskiego, pozwany); Franciszek Czukrowski [Cukrowski? / Krakowski?] (Świadek); Sebastian Piotrkowski (Uczciwy przedmieszczanin kraśnicki, aktor)",
        "kategoria": "Dylacja sądowa / Sprawa o pobicie",
        "opis_sprawy": "Wpis z 11 I 1758 r. (środa po Trzech Królach): dylacja w sprawie Michała i chorego Adama Posuniaków przeciw cechmistrzowi Kazimierzowi Młynarskiemu i Antoniemu Okoniowi (ze względu na słabość Adama Posuniaka nakazano wyprowadzić wizję i stawić Franciszka Czukrowskiego) oraz początek sprawy Sebastiana Piotrkowskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "43v\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Feria 4ta Post\n"
            "Festum SS: Trium Regum Proxima 1758\n\n"
            "w sprawie wniesioney Przez uciwych mi-\n"
            "chała Posuniaka y Brata Jego adama\n"
            "chorego ziedne strone a pozwanych\n"
            "sławet: mężow kazimierza mlynarskiego\n"
            "cechmistrza konsztu szewskiego y anto-\n"
            "niego okonia konsztu szewskiego magis-\n"
            "tra z drugo strone. sąd nasz ninieyszy u-\n"
            "ważywszy między stronami kontrowersyie\n"
            "a że adam Posuniak chory bydz nie\n"
            "stanął do sądu naszego ani stawic nie\n"
            "może dla swoiey słabosci Daie Dyla-\n"
            "cyią od dzisieyszego aktu za tydzien ażeby\n"
            "Dał Pan Bog zdrowie adamowi Posu-\n"
            "niakowi stanął sam do sądu naszego\n"
            "y do tego aktorowie ażeby wizyą urzędową\n"
            "wyprowadzili jako Jest przytomni y\n"
            "do tego Franc: czukrowskiego [krakowskiego?] sądowi na-\n"
            "szemu stawili dopiero sąd nasz przy-\n"
            "chyliwszy się do sprawiedliwosci według\n"
            "prawa Inkwizycyi odsądzi y do tego obie\n"
            "strony ażeby bez pozwu stawali na ter-\n"
            "min następuiący.\n\n"
            "Sub eodem actu.\n"
            "w sprawie Przez uciwego sobestyana\n"
            "Piotrkowskiego Przed: kras: z Jedne uci-\n"
            "wego"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 90,
        "pagina": "fol. 44r",
        "data_rok": "1758 (11 I)",
        "osoby_i_podmioty": "Sebastian Piotrkowski (Uczciwy przedmieszczanin); Wawrzyniec Biegaj? [Siergaj? / Piegaj?] (Uczciwy przedmieszczanin kraśnicki, pozwany); Wojciech Ćwich [Woyciech Cwicha] (Uczciwy przedmieszczanin, manifestant / pozwany); Łukasz Pałka (Uczciwy przedmieszczanin, pozwany / aktor)",
        "kategoria": "Dylacja / Manifestacja",
        "opis_sprawy": "Dokończenie dylacji Sebastiana Piotrkowskiego przeciwko Wawrzyńcowi Biegajowi? [Siergajowi?], manifestacja Wojciecha Ćwicha przeciw Łukaszowi Pałce o znieważenie po zgodzie przyjacielskiej („rzeczy moie prute zabrał jak byś ukradł”) oraz początek sprawy Łukasza Pałki przeciw Wojciechowi Ćwichowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "43 [przekreślone]  44\n"
            "wego wawrzynca Piegaja [Biegaja? / Siergaja?] Przed: kras: z druge\n"
            "sąd nasz ninieyszy między stronami uważyw-\n"
            "szy kontrowersyie Daie Dylacyią do piontku\n"
            "następuiącego ażeby obie strony sądowi naszemu\n"
            "dokumenta y Inkwizycyie wyprowadzili y\n"
            "tak na dowod Jako na wywod y na termin nas-\n"
            "tępuiący bez pozwu stawali.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy woyciech\n"
            "cwicha Przed: kras: solennie y jak nay\n"
            "solenni manifestował się przeciw uciwego\n"
            "Łukasza Pałki Przed: kras: oto iż ten że\n"
            "nie maiąc żadney racyi do manifestan-\n"
            "ta czyniąc według Dylacyi naznaczo-\n"
            "ney ażeby obie strony wziowszy sobie\n"
            "podwuch przyjacioł zgoda nieodmienna sta-\n"
            "nęła między niemi y miasto zgody ma-\n"
            "nifestantowi zadał złodzieystwo mowięc\n"
            "te słowa: rzeczy moie prute zabrał jak\n"
            "byś ukradł y do tego manifestanta\n"
            "niegodziwemi słowy łajał y szarpat\n"
            "oco manifestant Iterum atque Iterum ma-\n"
            "nifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "w sprawie wniesioney Przez uciwego Łu-\n"
            "kasza Pałki Przed: kras: ziedne a pozwa-\n"
            "nego uciwego woyciecha cwichi\n"
            "Przed: kras: z druge sąd nasz ninieyszy\n"
            "uważywszy"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 91,
        "pagina": "fol. 44v",
        "data_rok": "1758 (11 I)",
        "osoby_i_podmioty": "Łukasz Pałka (Aktor); Wojciech Ćwich (Pozwany); Glusia [Husia?] (Niewierna żydówka wdowa, aktorka); Antoni Trojczak [Antoni Troyczak] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret / Sprawa o rachunki",
        "opis_sprawy": "Dokończenie dekretu Łukasz Pałka vs Wojciech Ćwich (pozwany skazany na 2 grzywny aktorowi, 3,5 grzywny sądowi, deprekację i wieżę; obie strony zgodziły się z dekretem) oraz początek sprawy niewiernej żydówki wdowy Glusi [Husi?] przeciwko Antoniemu Trojczakowi o rachunki.",
        "kwoty_i_podatki": "2 grzywny aktorowi + 3,5 grzywny sądowi",
        "transkrypcja": (
            "44v\n"
            "uważywszy między stronami kontrower-\n"
            "syie y Inkwizycyie Przeczytawszy a że\n"
            "pozwany sam się przyznał przed sądem\n"
            "naszym że Jeżeli aktor niedowiedzie w\n"
            "materyi Lezyonem Honoru jakoby miał\n"
            "sięgać pod ławę tylko tak sobie mowił\n"
            "pozwany. Tak Decyduie ażeby pozwa-\n"
            "ny dał aktorowi za rozne kłutnie y\n"
            "poswarki Grzywien dwie sądowi puł czwarty\n"
            "y solenną w urzędzie uczynił Deprekacyą\n"
            "aktorowi co kolwiek wymawiał Przeciwko\n"
            "Dekretu Trybunalskiego czego z Inkwizycyi\n"
            "niepokazało ani Inkwizycyami aktor nie\n"
            "dowiodł salve zaś zostawuiąc Pozwanemu\n"
            "strony zadania złodzieystwa y Innych ka-\n"
            "lumniyi Po przeczytanym Dekrecie pozwa-\n"
            "ny ma pusc na wieżenie y poty sie-\n"
            "dziec będzie pokicy strone y sąd nie\n"
            "uspokoi mocą zwierzchnosci naszey przy-\n"
            "kazuiemy obie strony kontentowały się\n"
            "Dekretem.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "P. K: stanąwszy Personaliter niewierna\n"
            "Glusia [Husia?] żydowka wdowa która czekając\n"
            "sprawiedliwosci sądowey z uciwego antoniego\n"
            "Troyczaka Przed: kras: maiąc dylacyą\n"
            "po rachunku"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 92,
        "pagina": "fol. 45r",
        "data_rok": "1758 (11 I)",
        "osoby_i_podmioty": "Glusia [Husia?] (Niewierna wdowa); Antoni Trojczak [Antoni Troyczak] (Uczciwy); Łukasz Pałka (Uczciwy); Wojciech Ćwich [Woyciech Cwicha] (Uczciwy); Adam Posuniak (Chory)",
        "kategoria": "Dekret / Komplanacja / Wizja lekarska",
        "opis_sprawy": "Dokończenie dekretu Glusia vs Antoni Trojczak (oddalenie bezzasadnej skargi — pro indebita vexa Trojczak ma zapłacić 3 grzywny sądowi i koszty aktorce?), ugoda nieodmienna Łukasza Pałki z Wojciechem Ćwichem pod wadium 14 grzywien i 4 niedziel wieży (podpisy krzyżykami) oraz początek wizji chorego Adama Posuniaka.",
        "kwoty_i_podatki": "3 grzywny sądowi; wadium 14 grzywien",
        "transkrypcja": (
            "44 [przekreślone]  45\n"
            "po rachunku więc pro Indebita vexa uci-\n"
            "wy antoni Troyczak kłać powinien w stronie\n"
            "grzywien 3 sądowi pultory y wszystkie praw-\n"
            "ne koszta oddac powinien aktorce.\n\n"
            "Sub eodem actu.\n"
            "Stanęła zgoda nie odmienna Po Dekrecie\n"
            "ferowanym między uciwym Łukaszem\n"
            "Pałką Przed: kras: y uciwym woycie-\n"
            "chem cwicha w ten niży opisany sposob\n"
            "iż ci maiąc między sobą prawo y rozne\n"
            "kłutnie Jako między sobą uczynili zgodę\n"
            "y wieczną miłosc Obydwie ze wszystkiego\n"
            "nigdy żadney nie maią do siebie preten-\n"
            "syi y w tey materyi Obydwie strony kwi-\n"
            "tują się Tak wadium grzywien 14 zakłada się\n"
            "na strone Jeżeliby która stro-\n"
            "na ponowiła jakie kalumniy\n"
            "y do tego wieży niedziel cztery naco dla\n"
            "lepszey wiary rękoma własnemi pod-\n"
            "pisuią się y znaki krzyża s: Jako nie u-\n"
            "mieiący pisac kładą\n"
            "Łukasz Pałka (+)\n"
            "Woyciech Cwicha (+)\n\n"
            "Sub eodem actu.\n"
            "Wizyia urzędowa uciwego Posuniaka\n"
            "który leżąc w słabosci swoiey według\n"
            "dylacyi naznaczoney urząd alias Ławni-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 93,
        "pagina": "fol. 45v",
        "data_rok": "1758 (11–13 I)",
        "osoby_i_podmioty": "Adam Posuniak (Chory); Herszko Herszkowicz (Niewierny cyrulik żydowski); Katarzyna Popowiczowa Bogucinka (Uczciwa wdowa, aresztująca); Adam Radła (Sławetny ławnik kraśnicki, dłużnik); Kownacki [Krzanowski? / Kucanowski?] (Szlachetnie urodzony pan gubernator klucza kraśnickiego)",
        "kategoria": "Wizja lekarska / Areszt długu",
        "opis_sprawy": "Dokończenie wizji chorego Adama Posuniaka (ławnicy wraz z cyrulikiem żydowskim Herszkiem Herszkowiczem stwierdzili ciężkie potłuczenia i rany) oraz areszt z 13 I 1758 r. (piątek po Trzech Królach) Katarzyny Popowiczowej Bogucinki wdowy na dług 37 zł 25 gr u ławnika Adama Radły (z ceny sprzedaży domostwa za 60 zł szlachetnemu gubernatorowi klucza kraśnickiego).",
        "kwoty_i_podatki": "37 zł 25 gr; cena domu 60 zł (reszta 24 zł?)",
        "transkrypcja": (
            "45v\n"
            "ca będąc w domu wyży wyrażonego\n"
            "adama zeznała przy ceruliku nie-\n"
            "wiernym Herszku Herszkowiczu który\n"
            "nato patrzył y pokazywał Jako cała\n"
            "posiniak zła znak po rany krypa\n"
            "kupra zagiety na cali putora przy-\n"
            "sami Ław: według Jego ukazania\n"
            "pacienta niewiernego Herszka\n"
            "Herszkowicza powtornie zeznali Jako\n"
            "Jest prawda.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria 6ta\n"
            "Post Festum SS: Trium Regum 1758\n\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy Personaliter uciwa katarzy-\n"
            "na Popowiczowa Bogucinka wdowa\n"
            "maiąc rzetelny dług u sławet: adama\n"
            "radła Ław: kras: To Jest summe złot:\n"
            "37 dico trzydziesci siedm gro: 25 sol: 1\n"
            "pożyczanych pieniędzy roznemi czasy wy-\n"
            "ży wyrażonemu adamowi radłowi Przed-\n"
            "dawszy domostwo slachetnie urodzo-\n"
            "nemu Jgomosci Panu krzanowskiemu [kownackiemu?] Gub-\n"
            "ernatorowi klucza kras: zatę domostwo\n"
            "wziowszy ad Interim od wyży wyrażo-\n"
            "nego Jgomosci złot nro 60 dico szesdzies-\n"
            "iont reszty summy zostaie złot 24 [?]\n"
            "ktorey to summy"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 94,
        "pagina": "fol. 46r",
        "data_rok": "1758 (13–27 I)",
        "osoby_i_podmioty": "Katarzyna Popowiczowa Bogucinka (Wdowa); Kownacki [Krzanowski?] (Jegomość Pan); Matyasz Piotroszczyk [Mateusz Piotroszczyk] (Uczciwy przedmieszczanin kraśnicki, donator); Helena Piotroszczykowa (Małżonka Matyasza, donatorka); Berko Moszkowicz Pichara [Picharra] (Niewierny obywatel kraśnicki, dłużnik); Kanonicy Regularni Lateraneńscy w Kraśniku",
        "kategoria": "Areszt / Donacja na kaplicę kościelną",
        "opis_sprawy": "Dokończenie aresztu Katarzyny Bogucinki u JP Krzanowskiego [Kownackiego?] oraz donacja z 27 I 1758 r. (piątek po Nawróceniu św. Pawła) uczciwych małżonków Matyasza i Heleny Piotroszczyków na rzecz kaplicy Ukrzyżowanego Pana Jezusa w kościele farnym kraśnickim XX Kanoników Regularnych Lateraneńskich — przekazanie 27 złt długu od niewiernego Berka Moszkowicza za pszenicę (1,5 korca i 1 korzec).",
        "kwoty_i_podatki": "27 złt (donacja kościelna za 2,5 korca pszenicy)",
        "transkrypcja": (
            "45 [przekreślone]  46\n"
            "arestuie w urzędzie naszym Jak Jgomosc Pan\n"
            "krzanowski oddawac będzie ktoren to arest\n"
            "Jest przyięty.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras:\n"
            "Feria 6ta post Festum Conver-\n"
            "sionis Sancti Pauli Apostoli Proxi-\n"
            "ma anno Domini 1758.\n\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "P. K: stanąwszy Personaliter uciwy\n"
            "matysz Piotroszczyk z małżonką\n"
            "swoią Heleną Przed: kras: In tenczy\n"
            "wyrażony maiąc dług u niewierne-\n"
            "go Berka moszkowicza Picharra obywa-\n"
            "tela kras: za pszenicy pultora korca ko-\n"
            "rzec Jeden po złot nro 8. co uczyni sumy\n"
            "złot: 27 dico dwadziescia y siedm który\n"
            "to pieniądze odkazat do kaplicy Ukrzy-\n"
            "żowanego Pana Jezusa do koscioła\n"
            "Farnego krasnickiego W. W. O. O: Jchmos-\n"
            "ciow Xięży Kanonikow Lateranenskich\n"
            "z których to pieniędzy donacyią Przed wyży\n"
            "wyrażonym urzędem uczynił y z małżo-\n"
            "nką swoią do których to pieniędzy więcey\n"
            "Jnteressowac się nie będzie naco dla lep-\n"
            "szey wiary Jako nie umieiący pisac zna-\n"
            "ki krzyża swiętego kładą\n"
            "Matyasz Piotroszczyk (+)\n"
            "Helena Piotroszczykowa (+)"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 95,
        "pagina": "fol. 46v",
        "data_rok": "1758 (13 II – 20 IV)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz (Sławetny burmistrz kraśnicki); Grzegorz Pilaszkiewicz (Sławetny rezydent); Józef Laska (Uczciwy aktor); Marcin Kołton (Uczciwy pozwany)",
        "kategoria": "Zmiana rezydencji / Taksa zboża (Targ środopostny) / Dylacja",
        "opis_sprawy": "Wpis z 13 II 1758 r. (wigilia św. Walentego) o przejęciu rezydencji przez burmistrza Stanisława Bryszkiewicza od Grzegorza Pilaszkiewicza, oficjalny cennik zbóż z Targu Śródpostnego 1758 r. (pszenica przednia 18 [16?] zł, poślednia 15 zł, żyto 13 zł, tatarka 9 zł, jęczmień 9 zł, owies 6 zł) oraz początek dylacji z 20 IV 1758 r. (czwartek przed Cantate) Józefa Laski vs Marcin Kołton.",
        "kwoty_i_podatki": "Pszenica przednia 18 [16?] zł, poślednia 15 zł, żyto ozimie 13 zł, tatarka 9 zł, jęczmień 9 zł, owies 6 zł",
        "transkrypcja": (
            "46v\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: In wigilia Sanc:\n"
            "Walentini martiris Anno 1758\n\n"
            "Odebrał sławetny stanisław Brisz-\n"
            "kiewicz Burm: kras: Rezydencyią\n"
            "od sławet: Grzegorza Pilaszkiewi-\n"
            "cza In wigilia Sanct: Walen-\n"
            "tini martiris.\n\n"
            "Tark Srodopostny zapisany anno 1758.\n"
            "1mo Pszenica Przednia ozimia korzec Jeden\n"
            "po złot: 18 [16?].\n"
            "Pszenica posłednia korzec po złot: 15.\n"
            "Żyto ozimie korzec Jeden po złot: 13.\n"
            "Żyta jarego nie było\n"
            "Grochu także nie było\n"
            "Tatarki korzec Jeden po złot: 9.\n"
            "Jęczmienia korzec po złot: 9.\n"
            "Owsa korzec Jeden po złot: 6.\n\n"
            "Actum In Officio Consulari Jurato Cra-\n"
            "snicensi Fra 5ta Ante Dcam Cantate 1758\n\n"
            "Między Uczciwym Jozefem Laską Aktorem Spra-\n"
            "wy a Pozwanym Marcinem Kołtonem ratio-\n"
            "ne Cwierci Pola Sąd Daie dilacyą do Srody przy-\n"
            "szłey to Jest za tydzień od Actu dzisieysze-\n"
            "go pod którą dilacyą Obydwie Strony maią Sta-\n"
            "wac"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 96,
        "pagina": "fol. 47r",
        "data_rok": "1758 (20–27 IV)",
        "osoby_i_podmioty": "Józef Laska (Aktor); Marcin Kołton (Pozwany); Maciej Łysak (Uczciwy aktor); Józef Koza (Uczciwy aktor); Sebastian Piotrkowski (Pozwany); Bartłomiej Rzatkowski [Rzadkowski] (Uczciwy świadek); Stanisław Bryszkiewicz (Sławetny burmistrz kraśnicki, manifestant); Adam Radła (Sławetny ławnik kraśnicki, manifestant)",
        "kategoria": "Dylacje / Zeznanie / Manifestacja przeciw wójtowi",
        "opis_sprawy": "Dokończenie dylacji Józef Laska vs Marcin Kołton, dylacja dla Macieja Łysaka po apelacji z sądu wójtowskiego, dylacja Józefa Kozy vs Sebastian Piotrkowski, zeznanie Bartłomieja Rzatkowskiego o Marcinie Kołtonie i Szymonie Piotrowskim oraz początek manifestacji z 27 IV 1758 r. (czwartek przed Rogationum) burmistrza Stanisława Bryszkiewicza i ławnika Adama Radły.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "46 [przekreślone]  47\n"
            "do Sądu na termin Wyży Wyrażony bez Pozwow\n"
            "Osobliwie Marcin Kołton aby stawał Osobiście\n"
            "z dokumentami.\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Macieiem Łysakiem Akto-\n"
            "rem Sprawy przez Appellacyą od Sądu Woytow-\n"
            "skiego do Sądow Radzieckich Sąd daie dilacyą\n"
            "do Srody Następuiącey poki dla Rezydencyi nie\n"
            "będą Akta oddane Magistratowi pod ktorą di-\n"
            "lacyą Obydwie Strony Maią Stawac do Sądu\n"
            "na termin Wyrażony bez Pozwu.\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Jozefem Kozą Aktorem Sprawy\n"
            "a Pozwanym Sobestyanem Piotrkowskim Sąd daie\n"
            "dilacyą do Soboty Następuiącey aby Obydwie Strony sta-\n"
            "wali do Sądu bez Pozwu z Dokumentami na termin\n"
            "Wyży Wyrażony.\n\n"
            "Sub Eodem Actu\n"
            "Zeznanie Uczciwego Bartłomieia Rzadkowskiego\n"
            "z Strony Marcina Kołtona ktory Zeznał Jako\n"
            "Marcin Kołton Jest z swoią Żoną w sprawie z którą\n"
            "była za Niewiernym Szymonem czyli Piotrow-\n"
            "skim\n\n"
            "Actum In Officio Consular: Fra 5ta\n"
            "Ante Dcam Rogationum proxima 1758\n\n"
            "Przed tym że Urzędem y Aktami personaliter Stanąwszy\n"
            "Sławetni Stanisław Bryszkiewicz Burm: Kras: y A-\n"
            "dam Zandel [Radła] Ławnik Kras: Solennie się Manifestowali"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 97,
        "pagina": "fol. 47v",
        "data_rok": "1758 (27–28 IV)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz (Burmistrz); Adam Radła [Zandel?] (Ławnik); Michał Krzywicki (Sławetny wójt kraśnicki); Żona Adama Radły; Kazimierz Młynarski (Sławetny cechmistrz pierwszy); Jan Przestawski (Sławetny cechmistrz wtóry); Adam Posuniak (Brat cechowy)",
        "kategoria": "Manifestacje przeciw wójtowi",
        "opis_sprawy": "Dokończenie manifestacji burmistrza Stanisława Bryszkiewicza i ławnika Adama Radły przeciw wójtowi Michałowi Krzywickiemu (wtargnięcie do domu Radły, znieważenie jego żony, atak z nożem i strzelbą) oraz początek manifestacji z 28 IV 1758 r. starszych cechu szewskiego Kazimierza Młynarskiego i Jana Przestawskiego wraz z całym cechem przeciw wójtowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "47v\n"
            "przeciw Zacnie Sław: Michała Krzywickiego Woyta\n"
            "Kras: oto ktory Waszył się Naść Domostwo Manife-\n"
            "stanta Adama Radła y zbił Żonę Jegoż Karpac bez Zadney preten-\n"
            "syi po tym Manifestantowi ten że Wyrażony Krzywi-\n"
            "cki Smiał Zadac Atro probrum Jakoby Mieli Man-\n"
            "festanci popełnic Czego aby Sław: Krzywicki dowo-\n"
            "dził Manifestantom ten że Wyrażony Sław: Woyt\n"
            "o Manifest proszącego Manifestanta Adama Ra-\n"
            "dła chciał Nożem pchnąć do Stanisława Brysz-\n"
            "kiewicza chciał Strzelac daiąc Protekcyą podey-\n"
            "rzanym Ktorzy na Ludzkie Zycie godzą y Rozruchy\n"
            "w Miescie Krasniku Czynią Czego Wyży Wyrażo-\n"
            "ni Manifestanci Swiadectwem dowodzą Sławetne-\n"
            "mu Woytowi przeciw ktorego o Niegodziwy postę-\n"
            "pek Jako Naysolenniey Manifestuią się\n\n"
            "Actum In Officio Cons: Cras 6ta Ante\n"
            "Dcam Rogationum proxima 1758 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Sławetni Kazimierz Młynarski Cechmistrz\n"
            "pierwszy y Sław: Jan Przestawski Cech Wtóry ktory\n"
            "Imieniem Swym y Całego Cechu tak Star-\n"
            "szych Jako y Młodszych Braci cum Assistentia\n"
            "Tych Wszystkich Solennie się Manifestowali\n"
            "przeciw Sław: Michała Krzywickiego Woyta\n"
            "Kras: Oto Jż ten na rekwizycyą Sław: Cechu\n"
            "Wyrażonego Manifestanta pozwolił wziąć\n"
            "y Zabić Wyprowadzić Adama Posoniaka Brata"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 98,
        "pagina": "fol. 48r",
        "data_rok": "1758 (28–29 IV)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Cechmistrz szewski); Jan Przestawski (Cechmistrz wtóry); Michał Krzywicki (Sławetny wójt); Adam Posuniak [Adam Posoniak] (Nieposłuszny brat cechowy); Antoni Dudkowski (Pobity / raniony brat cechowy); Tomaszowa Piotrkowska (Wdowa); Marianna Młynarczykówna (Córka); Małgorzata Kozina (Córka); Sebastian Piotrkowski (Pozwany)",
        "kategoria": "Manifestacja cechowa / Dekret rodzinny",
        "opis_sprawy": "Dokończenie manifestacji cechu szewskiego przeciw wójtowi Michałowi Krzywickiemu (Adam Posuniak ranił Antoniego Dudkowskiego, biegał nago przez Rynek, apelował od wyroku cechowego, a wójt rzucił grosze apelacyjne na ziemię i wygnał starszych cechowych) oraz początek dekretu z 29 IV 1758 r. Tomaszowej Piotrkowskiej z córkami przeciw Sebastianowi Piotrkowskiemu.",
        "kwoty_i_podatki": "5 gr (opłata apelacyjna)",
        "transkrypcja": (
            "47 [przekreślone]  48\n"
            "Nieposłusznego Prawu Cechowemu ktory to Posoniak\n"
            "Zamiast posłuszeństwa Prawa brata Cechowego\n"
            "Antoniego Dudkowskiego ranił po tym Nagi przez\n"
            "rynek biegał o ktory Występek y Nieuczciwosc\n"
            "Prawo Cech tegoż osądził ktory Nie kontentuiąc\n"
            "się Dekretem appellował do Sądu Woytowskiego\n"
            "Zekąd Cały Cech przy nie Ukontowaniu Dekre-\n"
            "tu o Appellacyą do Radziec y Według Zwycza-\n"
            "iu położył gr 5 na appellacyą Czego Sław: P.\n"
            "Woyt przyiąc Niechciał y rzucił na Ziemię po\n"
            "tym przez Woznego posłał y te gr 5 y na Ludzi\n"
            "publice położył Koniecznie Wyrugaiąc z ich\n"
            "Czego niebywało po tym Manifestanci pro-\n"
            "sili Sław: Rezydenta y Pisarza o Użycie In-\n"
            "kwizycyi ktorych Sław: Woyt pozwolić niechciał\n"
            "y schował się o ktory niegodziwy progres\n"
            "Sław: P. Woyta y te Zdzierstwa Jako Nie-\n"
            "godziwie Wymyslone blankiety bez Wyż-\n"
            "szey Juryzdykcyi przeciw Sław: Woyta Wyrażo-\n"
            "ni Manifestanci Jako Naysolenniey Iterum\n"
            "atque Iterum Manifestuią się\n\n"
            "Actum In Officio Consulari Jurato Crasnicensi Sabbatho an-\n"
            "te Dcam Rogationum proxima 1758 Anno\n\n"
            "Między Uczciwą Tomaszową Piotrkowską z Corkami Jey Maryan-\n"
            "ną Młynarczykową y Małgorzatą Koziną z Jedney a Sobestyanem\n"
            "Piotrkowskim z drugy Strony Sąd Ninieyszy Radziecki Zwa-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 99,
        "pagina": "fol. 48v",
        "data_rok": "1758 (29 IV)",
        "osoby_i_podmioty": "Tomaszowa Piotrkowska; Józef Koza (Zięć Tomaszowej); Sebastian Piotrkowski; Adam Posuniak (Majster kunsztu szewskiego, apelujący); Kazimierz Młynarski (Sławetny cechmistrz pierwszy kunsztu szewskiego)",
        "kategoria": "Dekret majątkowy / Dekret cechowy",
        "opis_sprawy": "Dokończenie dekretu Tomaszowej Piotrkowskiej z córkami i zięciem Józefem Kozą przeciw Sebastianowi Piotrkowskiemu (rozliczenie z działu i zasiewów oziminy) oraz początek dekretu w sprawie apelacyjnej majstra szewskiego Adama Posuniaka przeciw cechmistrzowi Kazimierzowi Młynarskiemu i całemu cechowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "48v\n"
            "żywszy obu Stron pretensye Nakazuie aby Tomaszowa\n"
            "Piotrkowska z Zięciem Jozefem Kozą Według Dekre-\n"
            "tu Fra 4ta Ante Festum S. Joannis Baptista 1757\n"
            "Anno ferowanego uczynili Satysfakcyą Sobestyanowi\n"
            "Piotrkowskiemu Jako Swiadczy Zgoda Przyiacielska\n"
            "Między Stronami Ktore Strony tak dla Rozporzą-\n"
            "dzenia Przyiacielskiego Jako y Dekretu Konten-\n"
            "towały się Co się zaś tycze Nowizny przeszłoroczney\n"
            "oty pretensyi Strony maią wziąc Sobie Przyiacioł\n"
            "Ktorzy co Uznaią za Krzywdę Nową W tym Wyspo-\n"
            "ic powinna Tomaszowa Piotrkowska z Zięciem\n"
            "Jozefem Kozą Oziminy Zaś Cokolwiek Mieć\n"
            "Może na Cwierci tę przez Zadney przeszkody\n"
            "Zebrac Sobie powinien y Ustąpic z Chałupy\n"
            "Do Siana zaś Tomaszowa Piotrkowska z Zięciem\n"
            "Swym Jozefem Kozą Interesowac się niepowin-\n"
            "ni ponieważ Zboża Niezakupne Ale Czynszo-\n"
            "we y do Skarbu Należące Co Obydwie Strony\n"
            "Maią dotrzymac Mocą Zwierzchnosci Naszey przy-\n"
            "kazuiemy.\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Adamem Posoniakiem Majstrem Konsztu Szewskiego\n"
            "Sprawy przez appellacyą toczącej się do Sądu Ra-\n"
            "dzieckiego z Jedny a Pozwanym Sławet: Kazimierzem\n"
            "Młynarskim Cechmistrzem pierwszym Konsztu Szew-\n"
            "skiego y Całym Cechem z drugy Strony Sąd Ninieyszy\n"
            "Radziecki Przysięgły Krasnicki Zważywszy obydwu Stron\n"
            "Kontrowersye y poprzysiężone Inkwizycye przezy-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 100,
        "pagina": "fol. 49r",
        "data_rok": "1758 (29 IV)",
        "osoby_i_podmioty": "Adam Posuniak [Adam Posoniak] (Majster szewski, aktor apelujący); Kazimierz Młynarski (Sławetny cechmistrz szewski); Stanisław Pilaszkiewicz (Brat cechowy / strona); Antoni Dudkowski (Mąż raniony); Żona Adama Posuniaka",
        "kategoria": "Dekret cechowo-obyczajowy",
        "opis_sprawy": "Dokończenie dekretu w sprawie Adama Posuniaka przeciw cechowi szewskiemu: za trzykrotne niestawiennictwo, odprzysięganie się od cechu, rozebranie się do naga i bieganie przez Rynek ku zgorszeniu katolików i żydów, sąd skazuje Posuniaka na 2 funty wosku do ołtarza św. Anny, 2 grzywny sądowi, deprekację cechowi, zwrot kosztów Stanisławowi Pilaszkiewiczowi oraz 2 grzywny za wybicie drzwi, zachowując sprawę o zranienie żony i Antoniego Dudkowskiego.",
        "kwoty_i_podatki": "2 funty wosku do ołtarza św. Anny; 2 grzywny sądowi + 2 grzywny cechowi",
        "transkrypcja": (
            "48 [przekreślone]  49\n"
            "tawszy z ktorych pokazało się Jako Aktor\n"
            "będąc Magistrem w Cechu y wiedząc doskonale o Pra-\n"
            "wach Cechowych y Artykułach w tym że Prawie Zawiera-\n"
            "iących się tudzież bywszy Urzędnikiem powinien\n"
            "był Zawsze posłusznym Prawa Ale zaś przez upor y\n"
            "hardosc Swoię za obestaniem Braterskim do Cechu\n"
            "po trzy razy Niestanął do Cechu Braterskiego y\n"
            "proszony będąc po trzy razy nie chciał stanąc Cech\n"
            "posponuiąc y z tym się Oświadczywszy że Nigdy do Cechu\n"
            "Stawac nie będzie y tego się odprzysiągał Po tym Zaś\n"
            "Nie będąc posłusznym Cechowi Ważył się z siebie Su-\n"
            "knią y Koszulę zrzuciwszy przez Miasto biec Na-\n"
            "gi Coby to zgorszeniem było wszystkim tak ka-\n"
            "tolikom Jako y Zydom za ktory Występek\n"
            "y Nieposłuszeństwo Prawa Już Panow Dziedzicow\n"
            "y Cechowi tudzież w zgorszenie y obnażenie Sa-\n"
            "mego Siebie ma dac Wosku Funtow dwa do Ołta-\n"
            "rza Swiętey Anny Sądowi Grzywien dwie y deprekacyą\n"
            "Uczynic Cechowi za Kaduk Satysfakcyą Uczynic o którey\n"
            "Złamanie przez Syna Aktora wszytko się Prawo mię-\n"
            "dzy Stronami y Koszta Prawne Stanisławowi Pilasz-\n"
            "kiewiczowi Wrócic Strona zaś Cechowi za Wybicie\n"
            "drzwi w Domu Aktora dobrego Jako Aktor był\n"
            "Okazyą Maią dac Grzywien dwie temuż Aktorowi\n"
            "Co się zaś tycze ranienia Zony Aktora y Uczci-\n"
            "wego Antoniego Dudkowskiego Sąd Ninieyszy\n"
            "Zostawuie Salva Prawa Stronom do rozprawienia\n"
            "się Po przeczytanym Dekrecie Aktor ma Za-"
        ),
        "link_swa": SWA_LINK,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part4.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do {out_path}")
