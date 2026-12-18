#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 1 (skany #1–#25 z 482)
Autentyczne transkrypcje dyplomatyczne całych stron i metadane.
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 1,
        "pagina": "Karta mikrofilmu (początek)",
        "data_rok": "1959 (24 XI)",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kategoria": "Metryka archiwalna / Mikrofilm",
        "opis_sprawy": "Karta tytułowa początku mikrofilmu nr 110370 (Akta miasta Kraśnika, nr tomu 21), wykonanego 24 XI 1959 r.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "WOJEWÓDZKIE\n"
            "ARCHIWUM PAŃSTWOWE\n"
            "LUBLIN\n\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 21\n"
            "NR MIKROFILMU 110370\n\n"
            "POCZĄTEK\n"
            "DN. 24 M-C 11 ROK 1959 r."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 2,
        "pagina": "Metryka akt",
        "data_rok": "1959 (31 IV)",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kategoria": "Metryka archiwalna / Mikrofilm",
        "opis_sprawy": "Metryka akt przeznaczonych do zmikrofilmowania dla tomu nr 21 (Księga m. Kraśnika Dekreta Manifesta, Wizje), data 31 IV 1959 r., planowana ilość zdjęć: 472, nr książki kontrolnej 110.370.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "METRYKA AKT\n"
            "PRZEZNACZONYCH DO ZMIKROFILMOWANIA\n\n"
            "1. Nazwa zespołu i działu: Akta m. Kraśnika\n"
            "2. Nazwa i treść księgi względnie pliku: Księga m. Kraśnika Dekreta Manifesta, Wizje\n"
            "3. Sygnatura archiwalna: 21\n"
            "4. Ilość zdjęć: 472\n"
            "5. Data wykonania: 31 IV 1959 r.\n"
            "6. Nr książki kontrolnej: 110.370\n"
            "7. Podpis sporządzającego metrykę: [podpis nieczytelny]\n\n"
            "Skala w centymetrach: 0 1 2 3 4 5"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 3,
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kategoria": "Metryka archiwalna / Kodykologia",
        "opis_sprawy": "Karta informacyjna dla jednostki Kraśnik 21 podająca łączną liczbę zdjęć (472), wykaz stron pustych niefilmowanych (1v, 237v) oraz wymiary dokumentu (31,5 × 19,5 cm).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "Nazwa zespołu: Kraśnik\n"
            "Sygn. akt: 21\n"
            "Łączna ilość zdjęć: 472\n"
            "Wykaz stron pustych niefilmowanych: 1v, 237v.\n"
            "Wymiary dokumentu: 31,5 x 19,5"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 4,
        "pagina": "Okładka przednia",
        "data_rok": "1757–1760",
        "osoby_i_podmioty": "Brak podmiotów osobowych",
        "kategoria": "Oprawa / Okładka",
        "opis_sprawy": "Okładka przednia tomu nr 21 z nalepką tytułową informującą o zawartości (Dekreta, Manifesta, Wizje, Rezygnacje, Aresta z lat 1757–1760) oraz dawniejszą sygnaturą.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "Miasto Kraśnik\n"
            "Dekreta Manifesta\n"
            "Wizye Rezygnacye\n"
            "Aresta etc. etc.\n"
            "Od Roku 1757 do 1760\n"
            "Nro 21.\n\n"
            "[Poniżej dawny dopisek:]\n"
            "No omnie A 466 [406?]"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 5,
        "pagina": "fol. 1r (k. 1)",
        "data_rok": "1757",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz (Pisarz i rajca kraśnicki); F. Doliński [Dolinski?] (Rewizor / notariusz); Konopacki (Pisarz sądowy kraśnicki)",
        "kategoria": "Karta tytułowa",
        "opis_sprawy": "Łacińska karta tytułowa księgi radzieckiej (Acta Consularia) założonej w 1757 r. przez Stanisława Bryszkiewicza, pisarza i rajcę kraśnickiego, z późniejszymi podpisami wizytacyjnymi F. Dolińskiego i pisarza sądowego Konopackiego (fol. 1v pusta niefilmowana).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "J. N. D.  1\n"
            "In Nomine Domini\n"
            "Incipiuntur Acta Consularia\n"
            "In quibus\n"
            "Continentur Manifestationes, Pro-\n"
            "testationes, Aresta, Decreta,\n"
            "Ac\n"
            "Varia Transactiones\n"
            "Anno a Nato Christo\n"
            "1757mo\n"
            "[Z prawej strony dopisek:] F. Dolinski [Doliński?] N. P. R. [S. P. K.?]\n"
            "Per me Stanislaum Bryszkiewicz\n"
            "pro tunc Notarium et Consulem\n"
            "Crasnicensem\n"
            "peracta\n"
            "Outinam fauste feliciterque Finiantur\n"
            "[Parafa]\n"
            "Nro 21.\n"
            "[Na dole inną ręką:] Konopacki Pisar. Sąd. Krasn:"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 6,
        "pagina": "fol. 2r (pag. 2)",
        "data_rok": "1757 (8 VI)",
        "osoby_i_podmioty": "Antoni Kołton (Uczciwy manifestant); Mikołaj Kawka [Kawko] (Uczciwy pozwany); Stanisław Bryszkiewicz [Briskiewicz] (Sławetny burmistrz kraśnicki, aktor sprawy)",
        "kategoria": "Manifestacja / Pozew urzędowy",
        "opis_sprawy": "Zapisy z 8 VI 1757 r. (środa przed Bożym Ciałem): manifestacja uczciwego Antoniego Kołtona przeciw Mikołajowi Kawce o wyprzężenie konia z brony przy włóczeniu hreczki za rzekomą szkodę w jęczmieniu oraz początek sprawy sławetnego burmistrza Stanisława Bryszkiewicza.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "Pagina 1 [przekreślone]  2\n"
            "Actum In Officio Composito Jurato Crasnicen-\n"
            "si Feria Quarta Ante Festum Sanctissimi\n"
            "Corporis Christi proxima 1757 Anno\n\n"
            "Przed tymze Urzędem y Aktami personaliter sta-\n"
            "nąwszy Uczciwy Antoni Kołton Solennie się\n"
            "Manifestował przeciw Uczciwego Mikołaia Kaw-\n"
            "ki Oto Ktory Miawszy pretensyą do Manifestan-\n"
            "ta o szkodę Uczynioną w Jęczmieniu przez Konie\n"
            "Manifestanta Ktore miał Naięte do Włocze-\n"
            "nia Hreczki gdzie przyszedłszy pomieniony\n"
            "Mikołay Kawko Wyprzągł Konia z brony Ma-\n"
            "nifestantowi przez co go do Wielkiey Szkody\n"
            "przyprowadził gdyż Wielka w tym Krzywda Ma-\n"
            "nifestantowi ponieważ Hreczka Niezawleczo-\n"
            "na Została do ktorey roboty y Włoczki sta-\n"
            "raiąc się Usilnie o to dostac Niemogł Na-\n"
            "iemnika a Jeżeli zaś Wyrażony Mikołay Kaw-\n"
            "ko miał pretensyą do Manifestanta o Szho-\n"
            "dę to go mogł pozwac do Sądu y Wizyą Wy-\n"
            "prowadzic Ktory Mikołay Kawka Miawszy\n"
            "Swiadectwo Niewozał [Niewołał?] na to, odpowiadaiąc\n"
            "że się Nie Urzędu nie boię gdyż Manifestant\n"
            "Uczynił by był Satysfakcyą za Szkodę Ktory\n"
            "Manifestant o Swoię Krzywdę przeciw Wyra-\n"
            "żonego Mikołaia Kawki Jako Naysolen-\n"
            "niey Iterum Atque Iterum Manifestuie się.\n\n"
            "Sub eodem actu.\n"
            "W sprawie wniesioney Przez Sławet-\n"
            "nego Stanisława Briskiewicza Burmistrza\n"
            "Krasnic:"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 7,
        "pagina": "fol. 2v",
        "data_rok": "1757 (8 VI)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz [Briskiewicz] (Burmistrz kraśnicki, aktor); Jan Szubertowski (Sławetny ławnik kraśnicki, pozwany); Antoni Kołton (Uczciwy aktor); Mikołaj Kawka (Uczciwy pozwany); Łukasz Trzeszkowski (Sławetny rajca kraśnicki, aktor); Grzegorz Jardzik [Gardzik?] (Pozwany); Wojciech Laska (Pozwany); Kazimierz Laska (Świadek / strona)",
        "kategoria": "Dylacja / Postanowienie sądowe",
        "opis_sprawy": "Dokończenie sprawy burmistrza Stanisława Bryszkiewicza przeciw ławnikowi Janowi Szubertowskiemu (dylacja tygodniowa na dowód i wywód w sporze o kalumnie), dylacja w sprawie Antoniego Kołtona vs Mikołaj Kawka oraz dylacja w sprawie rajcy Łukasza Trzeszkowskiego vs Grzegorz Jardzik [Gardzik?] i Wojciech Laska o 16 złt.",
        "kwoty_i_podatki": "16 złt",
        "transkrypcja": (
            "2v\n"
            "Krasnickiego aktora sprawy, a pozwa-\n"
            "nego Sławet: Jana Szubertowskiego Ław-\n"
            "nika Kras: ato racyione poniesienia tu-\n"
            "dzież ruzney kalumniyi Aktorowey y ró-\n"
            "żnego także porwanego zony [rony?] od aktora\n"
            "zony [rony?]. i ynnych pretensyi zobuch stron\n"
            "sąd ninieyszy uważywszy kontrower-\n"
            "sią między stronami. nakazuie. Dyla-\n"
            "cyią od aktu dzisieyszego. od piontku\n"
            "następuiącego. za tydzień ażeby obie\n"
            "strony bez pozwu stawali. aktor na\n"
            "dowód pozwany na wywod. co mocą\n"
            "zwierzchnosci naszey przykazuiemy.\n\n"
            "Inter Honestos Antonium Kołton Actorem\n"
            "ac Citatum Nicolaum Kawka datur Dilatio\n"
            "W sprawie między Uczciwym Antonim Kołtonem\n"
            "y Mikołaiem Kawką Dilacyą Sąd Daie aby O-\n"
            "bydwie Strony Stawiły Swiadectwo ratione Szho-\n"
            "dy od Actu dzisieyszego za tydzień pod którą\n"
            "Dilacyą Obydwie Strony maią stawac do Sądu\n"
            "bez Pozwu na termin Wyży Wyrażony.\n\n"
            "Inter Famatum Lucam Trzeszkowski Cons:\n"
            "Crasn: ac Cittos Gregorium Jardzik [Gardzik?] et Adalber-\n"
            "tum Laska datur dilatio Aby Kazimier[z] Laska\n"
            "stanął do Zeznania Jako dał Aktorowi\n"
            "Złt 16 na Termin od Daty dzisieyszey za ty-\n"
            "dzien na ktory Termin aby Obydwie\n"
            "Strony Stawały do Sądu bez Pozwu.\n"
            "Inter Hstos"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 8,
        "pagina": "fol. 3r",
        "data_rok": "1757 (8 VI)",
        "osoby_i_podmioty": "Łukasz Pałka (Uczciwy aktor); Antoni Panek (Uczciwy pozwany); Wojciech Drąś [Drąg?] (Uczciwy aktor / pozwany); Wojciech Pałka (Uczciwy pozwany / manifestant)",
        "kategoria": "Dekret / Dylacja / Manifestacja",
        "opis_sprawy": "Dekret między Łukaszem Pałką a Antonim Pankiem w sporze o suknię (nakaz deprekacji i zwrotu kosztów pod wadium 15 grzywien i tygodnia wieży), dylacja między Wojciechem Drąsiem [Drągiem?] a Wojciechem Pałką oraz początek manifestacji Wojciecha Pałki przeciw Wojciechowi Drąsiowi.",
        "kwoty_i_podatki": "Wadium 15 grzywien",
        "transkrypcja": (
            "3\n"
            "Inter Honestos Lucam Pałka Actorem et Citatum An-\n"
            "tonium Panek Decretum.\n"
            "Między Uczciwym Łukaszem Pałką Aktorem a Pozwanym\n"
            "Antonim Pankiem ato ratione Seductiey [Sedukcyi?] ktory wyżey Po-\n"
            "zwany od Żyda Zamiast Swoiey co miał Pozwanemu\n"
            "Aktor Zadać że Jey miał z Korzysci nato Pozwa-\n"
            "ny Niestawił Swiadectwa żeby mu Aktor co Zadał\n"
            "y publikował go Podobnie y Aktor Niepokazał Swia-\n"
            "dectwa aby mu Pozwany Suknią z Korzysci Co Sąd Zwa-\n"
            "żywszy Niesłuszną Zawziętosc Między Stronami tak\n"
            "Decyduie aby Pozwany Uczynił Deprekacyą Akto-\n"
            "rowi y Koszta Prawne krociał Za to że Inną Suknią\n"
            "prezentował Aktorowi Inquantum by tedy\n"
            "Aktor miał ponowic tę pretensyą do Pozwane-\n"
            "go y publikować go o to Zakładamy Vadium\n"
            "Grzywien Piętnascie y Więzy Tydzień Sub tyste [tymże?]\n"
            "żeby Swoy Pozwany ponowił do Aktora pre-\n"
            "tensyą Co Według Dekretu Pozwany powinien\n"
            "Uczynic Satysfakcyą Mocą Zwierzchnosci Naszey\n"
            "przykazuiemy.\n\n"
            "Inter Honestum Adalbertum Drąs [Drąg?] Actorem et\n"
            "Citatum Adalbertum Pałka datur dilacya\n"
            "Aby Obydwie Strony Stawiły Swiadectwo na publikę\n"
            "tak Aktor na Dowod Jako y Pozwany na Wywod Kto-\n"
            "ra dilacya daie się do Srody blisko Następuiącey\n"
            "pod którą Maią Stawac Obydwie Strony do Sądu\n"
            "bez Pozwu na termin Wyży Wyrażony z Goto-\n"
            "wemi Dokumentami na Obesłanie Zdania y\n"
            "Publikę\n\n"
            "Honesti Adalberti Pałka contra Adal-\n"
            "bertum Drąs [Drąg?] Manifestatio\n"
            "Przed tym ze Urzędem y Aktami persona-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 9,
        "pagina": "fol. 3v",
        "data_rok": "1757 (8 VI)",
        "osoby_i_podmioty": "Wojciech Pałka (Uczciwy manifestant / pozwany); Wojciech Drąś [Drąg?] (Uczciwy pozwany / manifestant)",
        "kategoria": "Manifestacja / Zniewaga w sądzie",
        "opis_sprawy": "Dokończenie manifestacji Wojciecha Pałki przeciw Wojciechowi Drąsiowi [Drągowi?] o uderzenie pod brodę w sieni domu sądowego oraz kontrmanifestacja Wojciecha Drąsia o zniesławienie jego żony i zmarłej teściowej przez Wojciecha Pałkę.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "3v\n"
            "liter Stanąwszy Uczciwy Woyciech\n"
            "Pałka Solennie się Manifestował przeciw\n"
            "Uczciwego Woyciecha Drąsia [Drąga?] Oto Ktory\n"
            "Niemiawszy pretensyi do Manifestanta Nie\n"
            "Uważając na Sądowny Dom Smiał Wyssed-\n"
            "szy z Izby Sądowey Uderzyc pod brodę Mani-\n"
            "festanta Zaraz w Sieni o ktorą publikę y\n"
            "konfuzyą Swoię Wyrażony Manifestant prze-\n"
            "ciw Wspomnionego Woyciecha Drąsia [Drąga?]\n"
            "Jako Naysolenniey Iterum Atque Iterum Ma-\n"
            "nifestuie się.\n\n"
            "Honestus Adalbertus Drąs [Drąg?] contra Adal-\n"
            "bertum Pałka Manifestat.\n"
            "Przed tymze Urzędem y Aktami personalit:\n"
            "Stanąwszy Uczciwy Woyciech Drąs [Drąg?] Solen-\n"
            "nie się Manifestował przeciw Uczciwego\n"
            "Woyciecha Pałki oto ktory nie konte[n]-\n"
            "tuiąc się tym Jako nadom Manifestanta\n"
            "Nachodził publikuie Żonę Jego tudzież\n"
            "po Jnnych Mieyscach Ale y w Urzędzie Za-\n"
            "dał to Manifestantowey Żonie że Jey Mat-\n"
            "ka już Zmarła miała Nauczac do Jako-\n"
            "weyś kradzieży Żonę Wyrażonego Woycie-\n"
            "cha Pałki o ktorą publikę Żony Swoiey\n"
            "Wyrażony Manifestant przeciw Wspomnio-\n"
            "nego Woyciecha Pałki Jako Naysolen-\n"
            "niey Iterum Atque Iterum Manifestuie się."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 10,
        "pagina": "fol. 4r",
        "data_rok": "1757 (16 VI)",
        "osoby_i_podmioty": "Wawrzyniec Jardzik [Gardzik?] (Uczciwy przedmieszczanin); Grzegorz Jardzik [Gardzik?] (Uczciwy przedmieszczanin kraśnicki); Jan Łypa (Uczciwy mieszczanin kraśnicki, świadek wizji); Mateusz Łapka [Matyasz Łapka] (Uczciwy mieszczanin kraśnicki, świadek wizji); Antoni Mazurkiewicz (Sławetny aktor); Antoni Wilk (Uczciwy przedmieszczanin z Podlesia); Józef Gyska (Uczciwy przedmieszczanin z Podlesia); Wojciech Bzuś [Buś? / Bzduch?] (Uczciwy przedmieszczanin z Podlesia)",
        "kategoria": "Wizja sąsiedzka / Spór gruntowy",
        "opis_sprawy": "Wpis z 16 VI 1757 r. (czwartek po Bożym Ciele): wizja sąsiedzka szkody w owsie na niwie Wawrzyńca Jardzika [Gardzika?] przeprowadzona przez Jana Łypę i Matyasza Łapkę przeciw Grzegorzowi Jardzikowi oraz początek sprawy sławetnego Antoniego Mazurkiewicza przeciw mieszkańcom Podlesia (Antoniemu Wilkowi, Józefowi Gysce i Wojciechowi Bzusiowi).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "3 [przekreślone]  4\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Crasn: Feria\n"
            "5ta post Festum SS: Corporis Christi\n"
            "Proxima anno Domini 1757\n\n"
            "Honestus Laurentius Jardzik [Gardzik?] fecit\n"
            "visionem Contra Gregorium Jardzik [Gardzik?]\n"
            "Wizya Sosiącka supy wyrażonego Jardzika [Gardzika?]\n"
            "który przyszedłszy do urzędu naszego prezen-\n"
            "tował szkody na niwie swoiey. Primo mię-\n"
            "dzy jarym żytem wyrzęto owsa zagonkow\n"
            "dwa na zerent [na zżęcie?], tylko w bruździe zostawił.\n"
            "owsa tegoż samego zastaną [zastano] u żony Gre-\n"
            "gorza Jardzika [Gardzika?] garstka iedna, y tak sama\n"
            "garstka przy sąsiadach iest wzięta y do\n"
            "urzędu przyniesiona, y prezentowana tak-\n"
            "że garstka druga swiża z tegoż pola. na\n"
            "ktorey wizyi byli uciwi mężowie upro-\n"
            "szeni Jan Łypa, Matyasz Łapka miesz-\n"
            "czanie kraśniccy. winę daie uciwemu\n"
            "Gregorowi Jardzikowi [Gardzikowi?] przedmieszczanino-\n"
            "wi kraśnickiemu.\n\n"
            "Inter Famatum Antonium Mazurkiewicz A-\n"
            "ctorem ac Citatos Suburbanos de Podlesie Incolas An-\n"
            "tonium Wilk Josephum Gyska Adalbertum Bzuś [Bzduch?]\n"
            "Między Sław: Antonimem Mazurkiewiczem Aktorem\n"
            "Sprawy z Jedny a Pozwanymi Antonim Wilkiem\n"
            "Jozefem Gyską Woyciechem Busiem [Bzusiem?] z drugy Strony\n"
            "Sąd Ninieyszy Radziecki Obydwu Stron"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 11,
        "pagina": "fol. 4v",
        "data_rok": "1757 (16 VI)",
        "osoby_i_podmioty": "Antoni Mazurkiewicz (Sławetny aktor / pozwany); Józef Gyska (Uczciwy przedmieszczanin z Podlesia); Antoni Wilk (Uczciwy przedmieszczanin z Podlesia); Wojciech Bzuś [Buś?] (Uczciwy przedmieszczanin z Podlesia)",
        "kategoria": "Dekret / Manifestacja / Spór o wygon",
        "opis_sprawy": "Dekret w sprawie Antoniego Mazurkiewicza przeciw przedmieszczanom z Podlesia (Józefowi Gysce, Antoniemu Wilkowi, Wojciechowi Bzusiowi) o przeoranie i zasiew prosa na ćwierci Chmarowiczowskiej oraz wyrwanie płotu (kara 4 grzywny aktorowi, 2 sądowi, apelacja do Trybunału Zamoyskiego) i początek ich manifestacji przeciw Mazurkiewiczowi.",
        "kwoty_i_podatki": "4 grzywny aktorowi + 2 grzywny sądowi",
        "transkrypcja": (
            "4v\n"
            "Zważywszy Kontrowersye y pretensye Osobliwie [?] Skargę\n"
            "Aktora Ktory się Skarżył przed Sądem Naszym że\n"
            "Za Pozwoleniem Urzędu Zasiał Kawałek Prosa na\n"
            "Cwierci Nazwaney Chmarowiczowska gdzie Pozwani\n"
            "Violenti Modo bydło gnac Kazali tę Cwiercią y płot\n"
            "Wyrwali Maiąc Mieysce do przegnania bydła Jako\n"
            "Wizya Swiadczy na ten grunt przez Aktora Wypro-\n"
            "wadzona ktora Cwierc Jest Zakupna do ktory Sąd\n"
            "wspomni odzywa się Dlatego na Wygon nie\n"
            "może gdyż Obywatelom Podleskim pozwolono Ale\n"
            "Pozwani Ważyli się Violencyą Czynic za co Maią\n"
            "Dac Aktorowi Grzywien Cztery Sądowi Dwie y\n"
            "płot Zagrodzic Ktory Wyrwali a Jeżeliby pokazało\n"
            "że kto Jnny Wyrwał płot nie Pozwani Wtęn\n"
            "sprawę Salva Kto był Autorem tey Violencyi Według\n"
            "ktorego Dekretu Pozwani Maią Satysfakcyą\n"
            "Uczynic poprzedzonym Dekretem powinien Zasiew\n"
            "Wzięc poki nieuspokoi Strony y Sądow Mocą Zwierz-\n"
            "chnosci Naszey przykazuiemy Aktor Kontentował\n"
            "się Dekretem Pozwani Appellowali do Sądow Nay-\n"
            "wyższych Przeswiętnego Tryb: Zamoyskiego.\n\n"
            "Honesti Josephus Gyska Antonius Wilk Adalbertus\n"
            "Bzuś Manifestantur Contra Famatum Antoni-\n"
            "um Mazurkiewicz\n"
            "Przed tym ze Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Uczciwi Jozef Gyska, Antoni Wilk, Woy-\n"
            "ciech Bzuś Solennie się Manifestowali się prze-\n"
            "ciw Antoniego Mazurkiewicza o to Jako Pomi[e]-\n"
            "niony Antoni Mazurkiewicz Niesłusznie sobie\n"
            "Usurpuie Cwierc Nazwaną Chmarowiczowska kto-\n"
            "rą wziął w Posesyą Swoią y Zasiał na tey Cwierci"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 12,
        "pagina": "fol. 5r",
        "data_rok": "1757 (14 VI)",
        "osoby_i_podmioty": "Józef Gyska (Przedmieszczanin z Podlesia); Antoni Wilk (Przedmieszczanin z Podlesia); Wojciech Bzuś [Buś?] (Przedmieszczanin z Podlesia); Antoni Mazurkiewicz (Sławetny); Franciszek Barankiewicz (Sławetny ławnik kraśnicki); Kazimierz Młynarski (Sławetny cechmistrz kunsztu szewskiego, szwagier Barankiewicza); Krzysztof Rupak (Uczciwy dłużnik)",
        "kategoria": "Manifestacja / Asekuracja długu",
        "opis_sprawy": "Dokończenie manifestacji przedmieszczan z Podlesia przeciw Antoniemu Mazurkiewiczowi oraz wpisy z 14 VI 1757 r. (wtorek po Bożym Ciele): manifestacja ławnika Franciszka Barankiewicza przeciw szwagrowi Kazimierzowi Młynarskiemu, cechmistrzowi szewskiemu, o uzurpację sukcesji i napaść na gospodzie, a także początek asekuracji na 40 złt za dług Krzysztofa Rupaka.",
        "kwoty_i_podatki": "40 złt",
        "transkrypcja": (
            "4 [przekreślone]  5\n"
            "kawałek Prosa przez co Wielka Krzywda Manife-\n"
            "stantom y Całemu Przedmieściu Nazwanemu Podle-\n"
            "sie ponieważ na tey Cwierci Pola Żadnego Konsen-\n"
            "su Antoni Mazurkiewicz nieprezentował prze-\n"
            "ciw Którego Wyrażeni Manifestanci Jako Nayso-\n"
            "lenniey Iterum Atque Iterum Manifestuią się.\n\n"
            "Actum In Officio Composito\n"
            "Jurato Crasn: Feria 3tia post Festum\n"
            "SSmi Corporis Christi proxima 1757 Ao\n"
            "Famatus Franciscus Barankiewicz Manifestat\n"
            "contra Famatum Casimirum Młynarski\n"
            "Przed tym ze Urzędem y Aktami persona-\n"
            "liter Stanąwszy Sław: Franciszek Baran-\n"
            "kiewicz Ławnik Kras: Solennie się Manifestował\n"
            "przeciw Sł: Kazimierza Młynarskiego Szwagra\n"
            "Swoiego a Cechmistrza Konsztu Szewc-\n"
            "kiego o to ktory Usurpuie Sobie Anteces-\n"
            "sorow Manifestanta Sukcessyą o którą Kon-\n"
            "trakty Czyni bez Jego Wiadomości potym\n"
            "bez Dania Okazyi Napadł Manifestanta\n"
            "na gospodzie gdzie go rożnymi postępo-\n"
            "wał Słowy ktore pospolityą Sławę Ma-\n"
            "nifestanta Oświadczając o to się przeciw Wyży\n"
            "Wspomnionego Sł: Kazimierza Młynarskie-\n"
            "go Wyrażony Manifestant Jako Naysolen-\n"
            "niey Iterum Atque Iterum Manifestuie się.\n\n"
            "Sub Eodem Actu\n"
            "Niżey Wyrażony daię tę Assekuracyą na siebie Jako\n"
            "Uczciwy Krzysztof Rupak Złt 40 Za Dług z Stawi-\n"
            "ki Sł: Franciszkowi Barankiewiczowi y Kazimirzo-\n"
            "wi Młynarskiemu oddac powinien nazaiutrz po\n"
            "Swięciu Swiętego Franciszka w Roku Ni-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 13,
        "pagina": "fol. 5v",
        "data_rok": "1757 (10–14 VI)",
        "osoby_i_podmioty": "Krzysztof Rupak (Dłużnik); Szymon Koszowski [Kroszowski?] (Ławnik kraśnicki, poręczyciel); Franciszek Grabowski (Uczciwy manifestant); Jakub Latoszkowicz (Uczciwy pozwany); Stanisław Wójcik [Woycik] (Uczciwy manifestant); Józef Koza (Pozwany)",
        "kategoria": "Poręczenie / Manifestacja",
        "opis_sprawy": "Dokończenie poręczenia ławnika Szymona Koszowskiego [Kroszowskiego?] za dług 40 złt Krzysztofa Rupaka, manifestacja Franciszka Grabowskiego przeciw Jakubowi Latoszkowiczowi o złamanie ugody przy kupnie chałupki oraz początek wpisu z 10 VI 1757 r. (piątek po Bożym Ciele) w sprawie Stanisława Wójcika przeciw Józefowi Kozie.",
        "kwoty_i_podatki": "40 złt",
        "transkrypcja": (
            "5v\n"
            "nieyszym a Inquantum by Krzysztof Rupak nieod-\n"
            "dał Wyrażoney Kwoty to iest Złt 40 na termin tedy\n"
            "Ja Sam oddac Deklaruię Na co dla Lepszey Wiary\n"
            "ręką Własną podpisuię się Znakami Krzyża\n"
            "Szymon Koszowski [Kroszowski?] Ław: [Znak Krzyża w kółku]\n\n"
            "Sub Eodem Actu\n"
            "Franciscus Grabowski contra Jacobum\n"
            "Latoszkowicz Manifestat.\n"
            "Przed tym ze Urzędem y Aktami persona-\n"
            "liter Stanąwszy Uczciwy Franciszek Grabow-\n"
            "ski Solennie się Manifestował przeciw\n"
            "Uczci: Jakoba Latoszkowicza oto Jż on\n"
            "Zadał fałsz Ludziom godnym Wiary kto-\n"
            "rzy byli przy zgodzie Mędzy Manifestan-\n"
            "tem y Jakobem Latoszkowiczem ratio-\n"
            "ne Kupna Chałupki którą Kupił Ma-\n"
            "nifestant u Jakoba Latoszkowicza którą\n"
            "Chałupkę miał z Koncepcie Osobliwie Ko-\n"
            "min a teraz Neguie Swoiey deklaracyi\n"
            "fałsz Zadaiąc tym którzy byli przy zgo-\n"
            "dzie O cosię Wyrażony Manifestant prze-\n"
            "ciw Wspomnionego Jakoba Latoszkowi-\n"
            "cza Jako Naysolenniey Iterum Atque Iterum\n"
            "Manifestuie się.\n\n"
            "Actum In Officio Composito\n"
            "Jurato Crasn: Fria 6ta post\n"
            "Festum SSmi Corporis Christi\n"
            "proxima 1757 Anno\n"
            "Honestus Stanislaus Woycik Contra Jose-\n"
            "phum Koza Manifestatur"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 14,
        "pagina": "fol. 6r",
        "data_rok": "1757 (10–23 VI)",
        "osoby_i_podmioty": "Stanisław Wójcik [Woycik] (Uczciwy manifestant / aktor); Józef Koza (Pozwany)",
        "kategoria": "Manifestacja / Dekret sądowy",
        "opis_sprawy": "Manifestacja Stanisława Wójcika przeciw Józefowi Kozie o pobicie na gospodzie (ponad trzydzieści policzków, opuchlizna twarzy i niedosłuch na ucho) oraz początek wyroku sądowego w tej sprawie z 23 VI 1757 r. (czwartek przed św. Janem Chrzcicielem).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "6  5 [przekreślone]\n"
            "Przed tym ze Urzędem y Aktami personaliter Sta-\n"
            "nąwszy Uczciwy Stanisław Woycik Solennie się\n"
            "Manifestował przeciw Jozefa Kozy oto Jż ten Wy-\n"
            "rażony Jozef Koza Niemiawszy żadney pretensyi\n"
            "do Manifestanta Ktorego na gospodzie pobił y\n"
            "sponiewierał Ktoremu Według powiesci tegoż\n"
            "Manifestanta dał policzkow trzydziesci Lub\n"
            "Więcey Jakoż y Znaki są Tego Spoliczkowania\n"
            "ponieważ aż Twarz zobu stron Napuchła Ma-\n"
            "nifestantowi od tych policzkow od ktorych U-\n"
            "derzeń na Ucho Manifestant prezentował że\n"
            "Skarżył się że na Ucho Niedosłyszy dla Wiel-\n"
            "kich odebranych policzkow Czego Swiadectwem\n"
            "Manifestant dowodzic Będzie Oto się przeciw\n"
            "Wspomnionego Jozefa Kozy Jako Naysolenniey\n"
            "Iterum Atque Iterum Manifestuie się.\n\n"
            "Actum In Officio Composito Jurato\n"
            "Crasn: Fria 5ta Ante Festum Sancti\n"
            "Joannis Baptista proxima 1757\n"
            "Anno\n"
            "Między Uczciwym Stanisławem Woycikiem Akto-\n"
            "rem Sprawy z Jedny a Pozwanym Jozefem\n"
            "Kozą z drugy Strony Sąd Ninieyszy oboyga\n"
            "po Wysłuchanych Jnkwizycyach Zważywszy\n"
            "Obydwu Stron pretensye Osobliwie Aktora\n"
            "ktory się Zamiast Skargi do Sądu swego Po-\n"
            "zwanego Niesłusznie bez Dania Okazyi Zbił\n"
            "y sponiewierał Jako Swiadczy Manifest\n"
            "przez Aktora Uczyniony Sub Actu Fra\n"
            "6ta post Festum SSmi Corporis Christi pro-\n"
            "xima y Jnkwizycya na to Wyprowadzona."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 15,
        "pagina": "fol. 6v",
        "data_rok": "1757 (23 VI)",
        "osoby_i_podmioty": "Stanisław Wójcik [Woycik] (Uczciwy aktor); Józef Koza (Pozwany); Maciej Łapka [Mathias Łapka] (Uczciwy aktor); Mikołaj Nowak (Uczciwy pozwany)",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Stanisława Wójcika vs Józef Koza (kara 6 grzywien dla aktora, 3 dla sądu, deprekacja i więzienie; apelacja pozwanego do Trybunału Zamoyskiego) oraz dylacja tygodniowa w sprawie Macieja Łapki przeciw Mikołajowi Nowakowi.",
        "kwoty_i_podatki": "6 grzywien aktorowi + 3 grzywny sądowi",
        "transkrypcja": (
            "6v\n"
            "Pozwany zaś Stawiąc w obronie tak się exku-\n"
            "zował że mu Aktor miał Zadać Jakoweś\n"
            "Złodzieystwo czego żadnym Niedowiodł\n"
            "Swiadectwem Aktorowi Ktory Lubo Mowił\n"
            "Jako ma Kartę na niego ale mu żadnego\n"
            "Niezadał Złodzieystwa tylko Wymawiał Kar-\n"
            "tę Pozwanemu Ktora mało co należy do\n"
            "Niego Oto powinien się był Pozwany Oświad-\n"
            "czyć y Manifestowac przeciw Aktora a nie\n"
            "Sam Sobie Sam Sprawiedliwosc czynił Po-\n"
            "zwany y Ważył się bic tegoż Aktora Któremu\n"
            "Za pobicie powinien Dac Grzywien Sześć\n"
            "Sądowi Grzywien trzy y deprekacyą Uczynić\n"
            "temuż Aktorowi Ratione zaś publiki czyli\n"
            "Jakowego Zadania Złodzieystwa Salva się\n"
            "Zostawuie Pozwanemu Ktory ma Zasieśc\n"
            "więzy Z Sądu Nie Wynidzie poki Zadosyc\n"
            "Nieuczyni tak Stronie Jako Sądowi\n"
            "Mocą Zwierzchnosci Naszey przykazuiemy Aktor\n"
            "Kontentował się Dekretem Pozwany Appellował\n"
            "Do Sąd: Trybunału Zamoyskiego.\n\n"
            "Inter Honestos Mathiam Łapka Actorem et\n"
            "Citatum Nicolaum Nowak dat[ur] dilatio\n"
            "Między Uczci: Macieiem Łapką Aktorem a Pozwanym\n"
            "Mikołaiem Nowakiem daie się dilacya od tego\n"
            "Piątku za Tydzien aby Strony Stawiły Swiadkow\n"
            "tak na dowod Jako y Wywod pod ktorą dilacyą\n"
            "Maią Stawac Obydwie Strony do Sądu bez Po-\n"
            "zwu na termin Wyży Wyrażony."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 16,
        "pagina": "fol. 7r",
        "data_rok": "1757 (23 VI)",
        "osoby_i_podmioty": "Rojza (Starozakonna strona sprawy); Grzegorz Grymusa [Grymus?] (Złodziej / oskarżony); Adam Wyszyski [Wyszyński?] (Więzień w detencji); Józef Kośka [Koska?] (Namawiający do kradzieży); Majer Ickowicz (Starozakonny wierzyciel / poszkodowany); Żona Majera Ickowicza; Kachna wdowa (Poszkodowana kradzieżą krowy); Michał Stachowicz (Świadek / ostrzegający); Sebastian Piotrkowski (Uczciwy aktor); Tomaszowa Piotrkowska? (Pozwana matka); Marianna Młynarczykówna [Maryanna Młynarczikówna] (Pozwana córka); Małgorzata Sekułówna [Sekyłówna?] (Pozwana córka)",
        "kategoria": "Sprawa kryminalna (kradzież) / Spór rodzinno-majątkowy",
        "opis_sprawy": "Dylacja w sprawie starozakonnej Rojzy dotyczącej kradzieży krowy przez Grzegorza Grymusę [Grymusa?] (który za namową Józefa Kośki miał ukraść krowę Majerowi Ickowiczowi za dług 12 złt, lecz przez pomyłkę ukradł krowę wdowy Kachny, o czym wiedział Michał Stachowicz i przebywający w detencji Adam Wyszyski) oraz początek sprawy Sebastiana Piotrkowskiego przeciw żonie i córkom Tomasza (Mariannie Młynarczykównie i Małgorzacie Sekułównie).",
        "kwoty_i_podatki": "12 złt",
        "transkrypcja": (
            "7  6 [przekreślone]\n"
            "Sub Eodem Actu\n"
            "W sprawie między Starozakonną Royzą daie się dila-\n"
            "cya aby Swiadek Stanął y Zeznał ze Kiedy\n"
            "Doświadczonych [Dystyngwowanych?] Ludzi posłał Ludzi po Grzego-\n"
            "rza Grymusa [Grymuskę?], aby Stanął na odpowiedź y\n"
            "woczy Wymawiał Sobie z Adamem Wyszys-\n"
            "kim Ktory był w detencyi Ktorego Swiad-\n"
            "ka Interogatoria Dobrowolne że Zeznał\n"
            "Jako Słyszał od Grzegorza Grymusy że Zna-\n"
            "mowy Jozefa Kośki miał Ukraśc Krowę\n"
            "Majerowi Ickowiczowi z tey przyczyny że-\n"
            "tenże Jozef Kośka dał Sposobnosc [?] Złt 12\n"
            "Zonie Majera Ickowicza czego srodze\n"
            "się poruszył na tę że pożyczkę dlatego\n"
            "Namowił Grymusę aby Ukradł Krowę te-\n"
            "muż Majerowi Ickowiczowi. W tymże ten\n"
            "że Grzegorz Grymusa przez Nieświadomosc\n"
            "Zamiast Krowy Majerowey Ukradł\n"
            "Krowę Kachny wdowy przestraszony będąc\n"
            "Wyrażony Grymusa przez Michała Sta-\n"
            "chowicza Ktorym miał przemowienia\n"
            "y dobre Zachowanie dla Czego Uniknął\n"
            "więc Swiadka Royza Stawić powinna\n"
            "Jako Michał Stachowicz przestrzegł Grze-\n"
            "gorza Grymusę.\n\n"
            "Sub Eodem actu\n"
            "Między Uczciwym Sobestyanem Piotrkowskim Akto-\n"
            "rem Sprawy z Jedny a Pozwaną Tomaszową [Piotrkowską?] Żoną\n"
            "z Córkami Jey Maryanną Młynarczikow-\n"
            "ną y Małgorzatą Sekułówną [Sekyłówną?] z drugą Stroną\n"
            "Sąd Ninieyszy oboyga Zważywszy Między"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 17,
        "pagina": "fol. 7v",
        "data_rok": "1757 (23 VI)",
        "osoby_i_podmioty": "Sebastian Piotrkowski (Uczciwy aktor); Tomaszowa Piotrkowska? (Pozwana matka); Mikołaj Nowak (Uczciwy aktor); Wojciech Pałka (Uczciwy pozwany); Wawrzyniec Starobrat (Uczciwy pozwany)",
        "kategoria": "Dekret / Kompromis / Dylacja",
        "opis_sprawy": "Zatwierdzenie podziału majątkowego między Sebastianem Piotrkowskim a matką i młodszą córką (pod wadium 4 grzywien i tygodnia więzienia), odesłanie sprawy Mikołaja Nowaka przeciw Wojciechowi Pałce na kompromis przyjacielski sąsiadów oraz początek powtórnej dylacji między Mikołajem Nowakiem a Wawrzyńcem Starobratem.",
        "kwoty_i_podatki": "Wadium 4 grzywny",
        "transkrypcja": (
            "7v\n"
            "Stronami Kontrowersye y Zważywszy podział Mię-\n"
            "dzy Stronami Ktory się Kontentowali że\n"
            "ten że podział Sąd Approbuie y Zaakcep-\n"
            "tuie Według Ktorego Spłacać Matka powi-\n"
            "nna Z Córką Młodszą Sobestyanowi Piotrkow-\n"
            "skiemu Ktory ma Spokoynie Siedziec do\n"
            "Wiosny przyszłey do św. Woyciecha y Swoy\n"
            "Zasiew Zebrac Sąd zaś Obydwom Stronom\n"
            "przykazuje aby zgodnie z sobą Siedzieli y\n"
            "Mieszkali do Czasu Naznaczonego Sobesty-\n"
            "anowi Piotrkowskiemu a gdyby się z którey stro-\n"
            "ny Kłotnia pokazała Zakładamy Vadium Grzy-\n"
            "wien 4 y Więzienia Tydzień na Łące zaś\n"
            "Sobestyan Piotrkowski niepowinien Nic\n"
            "Zasiwac na tym gruncie Mocą Zwierzch-\n"
            "nosci Naszey przykazuiemy.\n\n"
            "Inter Honestos Nicolaum Nowak Actorem et\n"
            "Citatum Adalbertum Pałka datur dilatio\n"
            "Między Uczci: Mikołaiem Nowakiem a Pozwa-\n"
            "nym Uczci: Woyciechem Pałką Sąd Zdaie tę\n"
            "Sprawę na Kompromiss Przyiacielski aby\n"
            "Strony Wziąwszy Sobie Sąsiadow Znaionych\n"
            "y Wiadomych Ktorzy by Między Stronami Zgodę\n"
            "Uczynili Inquantum Nieuczynią Maią Appell\n"
            "Obie Strony do Sądu\n\n"
            "Powtorna dilacya daie się między Uczci: Miko-\n"
            "łaiem Nowakiem y Wawrzyńcem Starobra-\n"
            "tem Daie się dilacya aby Wawrzyniec Staro-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 18,
        "pagina": "fol. 8r",
        "data_rok": "1757 (23 VI)",
        "osoby_i_podmioty": "Wawrzyniec Starobrat (Uczciwy pozwany / aresztujący); Mikołaj Nowak (Uczciwy aktor / aresztowany); Wojciech Pałka (Uczciwy aresztujący / pozwany); Wulf Witkoławski (Niewierny obywatel kraśnicki, kontumaks); Walenty Szafrański (Uczciwy majster kunsztu szewskiego, wierzyciel); Jakub Pałka [Jakób Pałka] (Uczciwy aresztujący)",
        "kategoria": "Dylacja / Areszty / Kontumacja",
        "opis_sprawy": "Dokończenie dylacji Mikołaja Nowaka vs Wawrzyniec Starobrat (o 12 złt), dwa areszty na oranie i sprzedaż kwater pola Mikołaja Nowaka (wniesione przez Wawrzyńca Starobrata i Wojciecha Pałkę), dekret kontumacyjny przeciw niewiernemu Wulfowi Witkoławskiemu na rzecz majstra szewskiego Walentego Szafrańskiego (4 grzywny stronie, 3 sądowi) oraz początek aresztu Jakuba Pałki przeciw Wojciechowi Pałce.",
        "kwoty_i_podatki": "12 złt; 4 grzywny stronie + 3 grzywny sądowi",
        "transkrypcja": (
            "8  7 [przekreślone]\n"
            "brat Stawił swego Kredytora Syna Mikołaia Nowa-\n"
            "ka Jako mu Oddał Złotych 12 aby Strony Stawiły do\n"
            "Sądu bez Pozwu na termin to Jest za tydzień od\n"
            "Piątku Następuiącego.\n\n"
            "Sub Eodem Actu\n"
            "Do tego Urzędu personaliter Stanąwszy Wawrzyniec Wa-\n"
            "wryniec [sic!] Starobrat Upraszał o Arest aby Uczci-\n"
            "wy Mikołay Nowak Nieważił się Kwatery Orać\n"
            "Ani przedawać poki się nie rozsądzi z Wyra-\n"
            "żonym Wawrzyńcem Starobratem na któ-\n"
            "rego Affektacyą przyięty Jest Areszt.\n\n"
            "Sub Eodem Actu\n"
            "Do tego Urzędu przyszedłszy personaliter Stanąwszy\n"
            "Uczciwy Woyciech Pałka Upraszał o Arest aby Miko-\n"
            "łay Nowak nieważył się orac kwatery Drąsiow-\n"
            "skiey poki się Nierozsądzi z Woyciechem Pałką.\n\n"
            "Sub eodem actu.\n"
            "Niewierny Wulf Witkoławski obywa-\n"
            "tel kraśnicki ktory porywał odług swoy\n"
            "uciwego walentego szafrańskiego kon-\n"
            "sztu szewskiego magistra: ktory maiąc\n"
            "kilka razy pozwy zatemisz niestanoł.\n"
            "więc za nieposłuszeństwo prawa Contu-\n"
            "max. y zato powinien dac według pra-\n"
            "wa stronie grzywien cztery, sądowi\n"
            "trzy.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow personaliter przy-\n"
            "szedłszy uciwy Jakób Pałka, upraszał\n"
            "o arest, aby uciwy woyciech Pałka, nie\n"
            "ważył"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 19,
        "pagina": "fol. 8v",
        "data_rok": "1757 (27 VI)",
        "osoby_i_podmioty": "Jakub Pałka (Uczciwy aresztujący); Wojciech Pałka (Uczciwy pozwany); Antoni Suliczyński (Sławetny ławnik kraśnicki, manifestant); Wojciech Latoszkowicz (Sławetny rajca dawny kraśnicki, pozwany)",
        "kategoria": "Areszt / Manifestacja o zniewagę",
        "opis_sprawy": "Dokończenie aresztu Jakuba Pałki na kwaterę pola Wojciecha Pałki oraz wpis z 27 VI 1757 r. (poniedziałek przed śś. Piotrem i Pawłem): manifestacja ławnika Antoniego Suliczyńskiego przeciw dawnemu rajcy Wojciechowi Latoszkowiczowi o publiczne złorzeczenie miastu i urzędnikowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "8v\n"
            "ważył się kwatery pola orać aż do rozsądku\n"
            "ani kopać, poki się nie rozsądzi, y pomiarko-\n"
            "wania nie będzie urzędowego.\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Crasnicensi Feria Se-\n"
            "cunda ante Festum SS. Petri et\n"
            "Pauli Apostolorum Proxima anno\n"
            "1757\n\n"
            "Przed Urzędem y Aktami ninieyszemi Przy-\n"
            "sięgłymi Krasnickiemi Stanąwszy\n"
            "Personaliter Sławetny Antoni Suli-\n"
            "czyński Ławnik y Offi[cera?] Kras-\n"
            "nicki, Solennie iak naysolemniey\n"
            "Manifestował się y Protestował\n"
            "Przeciwko Sławetnego Woyciecha\n"
            "Latoszkowicza Raycy dawnego y offia-\n"
            "czanina [?] Krasnickiego, ktory Za-\n"
            "pomniawszy boiazni Pana Boga\n"
            "y miłości bliźniego, Tudzież Rygoru\n"
            "Prawa które Wielkiemi iest\n"
            "Zaostrzone karami według\n"
            "Prawa Maydeburskiego, Ktory\n"
            "wyżey Sławetny Woyciech Latoszkowicz\n"
            "niemiawszy żadney racyi do Manife[s]-\n"
            "tanta mowił hac formalia. bo-\n"
            "day ciebie Tyfte Serce Porwało, y\n"
            "do"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 20,
        "pagina": "fol. 9r",
        "data_rok": "1757 (27 VI)",
        "osoby_i_podmioty": "Antoni Suliczyński (Sławetny ławnik); Wojciech Latoszkowicz (Sławetny rajca dawny); Wojciech Marszałkowski (Urodzony manifestant); Szymon Marszałkowski (Sławetny deputat Trybunału Zamoyskiego, mieszczanin kraśnicki, ojciec Wojciecha); Antoni Okoń (Uczciwy majster kunsztu szewskiego, pozwany)",
        "kategoria": "Manifestacja / Pobicie",
        "opis_sprawy": "Dokończenie manifestacji Antoniego Suliczyńskiego przeciw Wojciechowi Latoszkowiczowi oraz początek manifestacji urodzonego Wojciecha Marszałkowskiego (syna sławetnego Szymona Marszałkowskiego, deputata Trybunału Zamoyskiego) przeciw majstrowi szewskiemu Antoniemu Okoniowi o brutalne pobicie kijem i guzami po ramionach.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "9  8 [przekreślone]\n"
            "dlatego mowił te Słowa żebyście\n"
            "tak takie Miasto wielkie Cho-\n"
            "roby. co y Wtórnie też same mo-\n"
            "wił, ale Wtórnie Manifestant\n"
            "miawszy Cerkulium [?], y dlatego\n"
            "Żeby Sąsiad z Sąsiada niezgo-\n"
            "rsył się tego nieprzeczy, ite-\n"
            "rum et iterum Manifesta-\n"
            "tur et Protestatur.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi S:\n"
            "kras: stanąwszy Personaliter. urodzony\n"
            "woyciech marszałkowski, syn. sławet:\n"
            "szymona marszałkowskiego. Deputata.\n"
            "Przeswietnego Trybunału. Zamoyskiego\n"
            "mieszczanina kras: ktory się Solennie\n"
            "y iak nay soleniey Protestował. y manif\n"
            "festował. przeciwko uciwego. antoniego\n"
            "okonia konsztu szewskiego magistra.\n"
            "ktory zapomniawszy Boiazni Pana Boga\n"
            "y Miłosci Bliźniego. Tudzież rygoru\n"
            "Prawa, który wielkiemi Jest zaostrzony\n"
            "karami. Ważył się bez żadney ra-\n"
            "cyi dania. Bic manifestanta kijem.\n"
            "przez ramię naypierwiey, alias guzem trzy\n"
            "razy. Lewey y prawey. nad łokciem\n"
            "siniakow. na caley trzy wdłuż. i Rękaw\n"
            "wczupaniu [w szarpaniu?]"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 21,
        "pagina": "fol. 9v",
        "data_rok": "1757 (27 VI)",
        "osoby_i_podmioty": "Wojciech Marszałkowski (Urodzony manifestant); Antoni Okoń (Uczciwy majster szewski); Dawid Ulanowski (Starozakonny majster kunsztu krawieckiego, obywatel kraśnicki); Andrzej Kosecki (Jegomość Pan, dłużnik); Srul Rzeźnik (Niewierny rzeźnik, obywatel kraśnicki); Wójt kraśnicki (Urząd wójtowski)",
        "kategoria": "Manifestacja / Areszty długów",
        "opis_sprawy": "Dokończenie manifestacji Wojciecha Marszałkowskiego przeciw Antoniemu Okoniowi (gonienie z pałką po gospodach) oraz dwa areszty na pieniądze u pana Andrzeja Koseckiego (złożone u wójta kraśnickiego): starozakonnego krawca Dawida Ulanowskiego oraz niewiernego Srula Rzeźnika.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "9v\n"
            "wczupaniu [w szarpaniu?] na Jercat [serdak?] podarty. do tego\n"
            "na plecy na rąkach y czapka na błot\n"
            "pałkami potłuczony. w czym ma-\n"
            "nifestant maiąc tak wielką krzyw-\n"
            "dę tudzież ból cierpiąc, Iterum\n"
            "atque Iterum manifestat et manifes-\n"
            "tatio po trzy razy manifestanta iž\n"
            "pałką wielką po gospodach gonił.\n"
            "y napastował. na co manifestant\n"
            "swiadectwa pokaże y zawarto dukt.\n\n"
            "Sub eodm actu.\n"
            "Do urzędu y aktow ninieyszych P. K.\n"
            "przyszedłszy Personaliter Starozakonny\n"
            "Dawid ulanowski konsztu krawieckiego\n"
            "magister obywatel krasnicki ktory przy\n"
            "szedłszy do urzędu naszego prosił o\n"
            "arest y Jest przyięty. strony długu\n"
            "do rabli na tęzey [?], ktory przedał Jgo\n"
            "mosci P. andrzeiowi koseckiemu,\n"
            "te [żeb?] pieniądze aresztuie, u P. woyta\n"
            "krasnickiego.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P.\n"
            "K. przyszedłszy Personaliter nieuier-\n"
            "ny Srul rzeznik, obywatel krasnicki\n"
            "ktory przyszedłszy do urzędu naszego pro\n"
            "sił o areszt. y Jest przyięty strony\n"
            "długu"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 22,
        "pagina": "fol. 10r",
        "data_rok": "1757 (27 VI)",
        "osoby_i_podmioty": "Srul Rzeźnik (Niewierny aresztujący); Andrzej Kosecki (Pan, dłużnik); Dominik Frankiewicz (Urodzony organista konwentu kraśnickiego, manifestant); Antoni Okoń (Uczciwy majster kunsztu szewskiego, pozwany)",
        "kategoria": "Areszt / Manifestacja o napaść",
        "opis_sprawy": "Dokończenie aresztu Srula Rzeźnika na 5 zł u pana Koseckiego oraz manifestacja urodzonego Dominika Frankiewicza, organisty konwentu kraśnickiego, przeciw majstrowi szewskiemu Antoniemu Okoniowi o napaść przed chałupą z pałką i pchnięcie na ziemię.",
        "kwoty_i_podatki": "5 zł",
        "transkrypcja": (
            "10  9 [przekreślone]\n"
            "długu złotych nro 5. ato z racyone dawnego\n"
            "interesu ato u Pana koseckiego ktory to zło-\n"
            "tych pięc aresztuie. według należącego\n"
            "u P. Woyta krasnickiego.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P.\n"
            "K: przyszedłszy Personaliter urodzony\n"
            "Dominik Frankiewicz Organista\n"
            "konwentu krasnickiego, ktory solen-\n"
            "nie y jak nay solenni manifestował\n"
            "się przeciwko uciwego antoniego oko-\n"
            "nia konsztu szewskiego magistra, któ-\n"
            "ry zapomniawszy Boiazni Pana Boga\n"
            "y Miłosci Bliźniego, Tudzież rygoru\n"
            "Prawa, które wielkiemi Jest\n"
            "zaostrzone karami, rzucił się na ma-\n"
            "nifestanta napadłszy go przed chału-\n"
            "pi w tym że zamierzył się na niego\n"
            "pałką y chciał manifestanta\n"
            "uderzyć tylko manifestant salwo-\n"
            "wał się mowięc te słowa com ci wi-\n"
            "nien miły człowiecze y po tym\n"
            "manifestanta popchnoł aż upadł\n"
            "na ziemie w czym manifestant\n"
            "maiąc krzywdę Iterum atque Iterum\n"
            "manifestat et Protestat:"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 23,
        "pagina": "fol. 10v",
        "data_rok": "1757 (28 VI – 1 VII)",
        "osoby_i_podmioty": "Marcin Koza (Uczciwy pozwany); Wawrzyniec Janczorkiewicz (W nagłówku łacińskim); Andrzej Janczorkiewicz [Jędrzej Janczorkiewicz] (Uczciwy aktor w tekście polskim); Stanisław Bryszkiewicz [Briszkiewicz] (Sławetny burmistrz i rajca kraśnicki, manifestant); Jan Szubertowski (Sławetny ławnik kraśnicki, pozwany)",
        "kategoria": "Dylacja / Manifestacja",
        "opis_sprawy": "Dylacja z 28 VI 1757 r. (wigilia śś. Piotra i Pawła) w sprawie Marcina Kozy i Wawrzyńca / Jędrzeja Janczorkiewicza o sukcesję ćwierci pola i chałupy oraz początek manifestacji z 1 VII 1757 r. (wigilia Nawiedzenia NMP) burmistrza Stanisława Bryszkiewicza przeciw ławnikowi Janowi Szubertowskiemu o przekupienie świadka.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "10v\n"
            "Actum In Officio Composito Jurato Crasn: In Vigilia\n"
            "Sancti Petri et Pauli Apostolorum proxima\n"
            "1757 Anno\n\n"
            "Inter Honestos Martinum Koza Actorem et\n"
            "Laurentium Janczorkiewicz datur dilatio\n"
            "W sprawie między Uczciwym Jędrzeiem Janczorkiewi-\n"
            "czem a Pozwanym Marcinem Kozą ato ratione suk-\n"
            "cessyi Cwierci Pola y Chałupy z którey Mieszka\n"
            "Marcin Koza Sąd daie dilacyą do Piątku aby\n"
            "Wszyscy Sukcessorowie Stanęli do Sądu z Swo-\n"
            "iemi pretensyami Ciktorzy niebyli Pozwani\n"
            "Aby Za Pozwem Stawali Ci ktorzy na dzisiey-\n"
            "szy termin byli Pozwani Maią Stawac bez\n"
            "Pozwu na termin Wyży Wyrażony.\n\n"
            "Actum Coram Officio Composito Ju-\n"
            "rato Cras: Feria 6ta In vigilia\n"
            "B. V. Mariae Visitationis anno Do-\n"
            "mini 1757.\n\n"
            "Famatus Stanislaus Briszkiewicz\n"
            "Cons: Cras: manifestat. Contra Fa-\n"
            "matum Joannem Szubertowski Scabin: Cras:\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "P. K: stanąwszy Personaliter. sławet:\n"
            "stanisław Briszkiewicz Bur: Kras: so-\n"
            "lennie y jak nay solenni manifestował\n"
            "się przeciwko sławet: Jana Szuberto-\n"
            "wskiego oto ktory przekupował swia-\n"
            "dectwo stronii manifestanta Jako miał\n"
            "z korumpowac"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 24,
        "pagina": "fol. 11r",
        "data_rok": "1757 (1 VII)",
        "osoby_i_podmioty": "Stanisław Bryszkiewicz [Briszkiewicz] (Burmistrz kraśnicki); Jan Szubertowski (Sławetny ławnik); Zofia Witkowska (Starozakonna aktorka); Walenty Szafrański (Pozwany)",
        "kategoria": "Manifestacja / Dekret o długi ojcowskie",
        "opis_sprawy": "Dokończenie manifestacji Stanisława Bryszkiewicza przeciw Janowi Szubertowskiemu o korumpowanie świadka oraz dekret oddalający roszczenia starozakonnej Zofii Witkowskiej wobec Walentego Szafrańskiego i jego żony o długi zaciągnięte przez ojca żony pozwanego (brak sukcesji i poręki).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "10 [przekreślone]  11\n"
            "z korumpowac Swiadka przekupowanego\n"
            "co y powtoré sławet: szubertowski Jaśnie\n"
            "na Iudicyi mowił Hac formalia czego\n"
            "ażeby Swiadectwem dowodził manifes-\n"
            "tantowi o co się Iterum atque Iterum manifes-\n"
            "tat et protestat\n\n"
            "Sub Eodem Actu\n"
            "Między Starozakonną Zofiią Witkowską Aktorką Sprawy a Po-\n"
            "zwanym Walentym Szafrańskim z Żoną Jego Ato na\n"
            "drobne pretensyi czyli długu do Pozwanych aktor\n"
            "który Zaciągnął Ociec Żony Pozwanego na co Ni-\n"
            "ma Sąd dokumentow na Jaki Sposob Zaciągnął\n"
            "ten Dług Ociec Pozwaney Żony do tego Pozwa-\n"
            "ny żadney Nieskonwinkowany Skryptem Ani\n"
            "Żona Jego ktorzy żadney Sukcessyi niewzięli\n"
            "Sukcessyi po Oycu Wtym się Pozwany z Żoną\n"
            "Swoią oświadczył przed Sądem że ani ręczył\n"
            "za Oyca ani wie kto by ten dług Zaciągnie-\n"
            "ny bo Może Ociec Pozwanych na swoy Interes\n"
            "Zaciągnął tego Długu Lub Został za robote\n"
            "Czyli Inne pretensye Więc Aktorka tey Preten-\n"
            "syi y długu Nima rekwirowac od Pozwanego y\n"
            "Jego Żony A Lubo Sąd przed Dekretem Dilatio\n"
            "kiedyś Naznaczył Pozwanym aby Stawili Oyca do\n"
            "Sądu tutejszego to rzecz Niepodobna aby Dzie-\n"
            "ci miały Swoiego Gwałtem na Oyca sprowadzac\n"
            "o ktory dług Wolno ma Aktorka do Oyca Po-\n"
            "zwanych rekwirowac o co pretensyi Miec nie\n"
            "powinna do Osób Pozwanych gdyż żadney Suk-\n"
            "cessyi po Oycu Nietrzymali ani żadney Spółki"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 25,
        "pagina": "fol. 11v",
        "data_rok": "1757 (1 VII)",
        "osoby_i_podmioty": "Lejba Pantolowicz [Lepon Pantełowicz?] (Starozakonny aktor); Franciszek Barankiewicz (Sławetny pozwany); Szymon Kroszowski [Koszowski?] (Sławetny ławnik kraśnicki, aktor); Józef Koza (Uczciwy pozwany); Wawrzyniec Janczarek [Janczorkiewicz?] (Uczciwy aresztujący); Marcin Koza (Uczciwy pozwany)",
        "kategoria": "Dylacja / Areszt gruntowy",
        "opis_sprawy": "Dylacja z 1 VII 1757 r. w sprawie starozakonnego Lejby Pantolowicza [Lepona?] przeciw Franciszkowi Barankiewiczowi o rozliczenie 10 złt (zapłacono 3 złt, przyznano 6 złt), dylacja między ławnikiem Szymonem Kroszowskim [Koszowskim?] a Józefem Kozą o wzięcie jarzma i szkody w zbożu oraz początek aresztu Wawrzyńca Janczarka [Janczorkiewicza?] na chałupę i kwaterę pola zajmowaną przez Marcina Kozę.",
        "kwoty_i_podatki": "10 złt (spłacono 3 złt, przyznano 6 złt)",
        "transkrypcja": (
            "11v\n"
            "Sub Eodem\n"
            "W sprawie między Starozakonnym Leybą [Leponem?] Pantolowiczem [Pantełowiczem?] Ak-\n"
            "torem z Jedney a Sł: Panem Franciszkiem Barankiewiczem Sąd Daie\n"
            "Dilacyą do Tygodnia bycia Aktora y Zeznania Swiad-\n"
            "kow Jako Za Złt Dziesięc zgodzili się po ktore dał\n"
            "Pozwany Złt 3 przyznacie Złt 6 a Aktor pretenduie\n"
            "Złt 10 Ktora Sprawa Zakończyc się niemoże bez\n"
            "bycia Aktora y Swiadka ktory był przy tey zgodzie.\n\n"
            "Sub eodem actu.\n"
            "W sprawie między Sławet: Szymonem Kro-\n"
            "szowskim Ławn: Kras: Aktorem Sprawy\n"
            "a pozwanym uciwym Jozefem kozą, racyio-\n"
            "ne wziętego jarzma na gruncie aktorowym\n"
            "własnym Jako pozwanego zona z dzieci zbyd-\n"
            "łem y dołoma zamieszka a pozwanego, szkody\n"
            "w zbożu. Sąd ninieyszy uważywszy między\n"
            "stronami kontrowersią nakazuie dylacyią\n"
            "do przyszłey srody po Niedzieli następuią-\n"
            "cey ażeby dokumenta sądowi naszemu pro-\n"
            "dukowali y bez pozwu na termin następuią-\n"
            "cy Stawali.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K.\n"
            "stanąwszy personaliter. uciwy wawrzy-\n"
            "niec janczarek [Janczorkiewicz?] upraszał o arest. tey\n"
            "sprawy. wące [więc?] strony chałupi y gruntu\n"
            "kwatery Pola, na ktorym siedzi uciwy\n"
            "marcin koza, więz ten arest przyimu-\n"
            "ie urząd nasz y naznacza termin\n"
            "do przyszłey srody następuiącey ponieważ\n"
            "grunt niepowinien wakowac, y kto in-\n"
            "ni nie powinien go zasiwac pod kto-\n"
            "rym [arestem?]"
        ),
        "link_swa": SWA_LINK,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part1.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do {out_path}")
