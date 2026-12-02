import json

with open("main_data_j24_part10.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 251,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 121v",
        "data_rok": "1759",
        "data_szczegolowa": "11 VII 1759",
        "kategoria": "Dokończenie zeznania Stanisława Pilaszkiewicza o Ziomkowej; dylacja w sporze Pilaszkiewiczów; początek obdukcji Antoniego Okonia",
        "osoby_i_podmioty": "Stanisław Pilaszkiewicz; Tomasz Pilaszkiewicz; Ziomkowa; Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz (burmistrz); Antoni Okoń",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Stanisława Pilaszkiewicza o wyjściu białogłowy Ziomkowej z chaty ojca i rozmowie z bratem Tomaszem. 2) Dylacja do poniedziałku w sprawie Wawrzyńca Pilaszkiewicza przeciw ojcu Grzegorzowi i bratu Stanisławowi (Grzegorz odmawia sądzenia się do czasu odbioru dekretu od sędziego). 3) Początek obdukcji ran Sławetnego Antoniego Okonia.",
        "transkrypcja": (
            "płocie zasiedziała, a dopiero ta Ziomkowa wyszła z chatupy y poszła sobie ku miastu, y tey musi że mnie brat Tomasz posądzał "
            "o mąkę y słoninę dla tegoż to, a ja gdybyś tę Ziomkową czekali póki nie wyjdzie y ten Stanisław nie widział żeby co niosła "
            "y po tym tyle mówił żeby więcey nie bywała w domostwie oyca y mówił z ludziami co tam ma za sprawę.\n"
            "Sub eodem actu. W sprawie przez uczciwego Wawrzyńca Pilaszkiewicza M.K. aktora sprawy z iedney, a pozwanych Sławet. Grzegorza "
            "Pilaszkiewicza Bur. Krasn. a aktora oyca także Stanisława Pilaszkiewicza M.K. z racji różnych circumstancyi zadania oycu od "
            "aktora... Lecz aktor porwawszy braci swoich rodzonych którzy w oczy wymawiali że ja nic z siebie to mamy tyle złotych, y na to "
            "oba bracia zeznali przed sądem naszym co widzieli; pozwany Sławet. Grzegorz Pilaszkiewicz... Dekretem sądu był pojęty, "
            "dlatego sąd nasz daie dylacyą do poniedziałku, a dopiero sądu naszego nastąpi surowa exekucya... a w sprawie drugiey Sławetny "
            "Grzegorz nie chciał się sądzić póki jakiegoś nie odbierze Dekretu od Jaśnie Wiel. JMości P. Sędziego gdyż przed sądem naszym "
            "powiedział że i ja muszę pojechać.\n"
            "Sub eodem actu. Obdukcia Sławetnego Antoniego Okonia M.K., który przyszedłszy do urzędu naszego prezentował [ciąg dalszy na fol. 122r]."
        ),
        "uwagi": "Początek Partii 11 (skany 251–275); kontynuacja procesu Pilaszkiewiczów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 252,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 122r (pag. 122)",
        "data_rok": "1759",
        "data_szczegolowa": "11 VII 1759 (Feria 4ta ante Festum S. Margarithae)",
        "kategoria": "Dokończenie obdukcji Antoniego Okonia przeciw Szymonowi Nowackiemu; sprzedaż browaru przez Majera Szlasowicza",
        "osoby_i_podmioty": "Antoni Okoń; Szymon Nowacki (majster kunsztu szewskiego); Majer Szlasowicz [Szlomowicz?] (obywatel kraśnicki); Herszek Łaziebnik; Jakub Wróbel",
        "kwoty_podatki": "browar własny",
        "opis_pozycji": "1) Dokończenie obdukcji ran Sławetnego Antoniego Okonia (guz na czole, nos krwawy, wywichnięty wielki palec u lewej ręki), który o pobicie oskarża majstra szewskiego Szymona Nowackiego. 2) Sesja z 11 VII 1759 r.: początek wpisu starozakonnego Majera Szlasowicza [Szlomowicza?] o sprzedaży własnego browaru położonego między browarem Herszka Łaziebnika a gruntem Jakuba Wróbla.",
        "transkrypcja": (
            "prezentował rany swoie krwawe sinie y zbite y zapuchłe: naprzód na samym czole całym wielki guz zbity y krwią zaszły wdłuż na "
            "członków dwa, wszerz na jednym członku... pod tym samym guzem razów krwawych dwa... nos cały do krwi zbity, zapuchły cały, "
            "na prawey na jagodzie razów krwawych małych dwie... na lewey stronie jagoda cała zbita y zasiniała... u lewey ręki palec "
            "wielki wywichnięty, zapuchły po sam staw... na piersi fustyguie od uderzenia oziemkę y do tego niegodziwemi słowy łajał mówiąc: "
            "ty k... drabie jak jednego sporysuję tak y drugiego, bo mi się tak chce; winę daie uczciwemu Szymonowi Nowackiemu M.K. kunsztu "
            "szewskiego majstrowi.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta ante Festum S. Margarithae Virg. et Mart. proxima 1759 anno [11 VII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter starozakonny Majer Szlasowicz [Szlomowicz?] obyw. krasn. zdrowy "
            "na ciele y umyśle... jako swój browar własny leżący między miedzami z iedney starozakonnego Herszka Łaziebnego [ciąg dalszy na fol. 122v]."
        ),
        "uwagi": "Paginacja 122; obdukcja przeciw majstrowi szewskiemu Szymonowi Nowackiemu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 253,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 122v",
        "data_rok": "1759",
        "data_szczegolowa": "11–14 VII 1759 (Sabbatho post Festum S. Margarithae)",
        "kategoria": "Dokończenie sprzedaży browaru przez Majera Szlasowicza Herszkowi Haymowiczowi; komplanacja majątkowa czterech sióstr Bartoszek",
        "osoby_i_podmioty": "Majer Szlasowicz [Szlomowicz?]; Jakub Wróbel; Herszek Haymowicz (arendarz popkowski); Adam Zadet (ławnik); Antoni Tokarz (dawny rajca); Antoni Pilaszkiewicz (ławnik); Kazimierz Bartosz [Bartoszek] (zmarły); Marianna Tokarzówna (zmarła); Wojciech Tokarz; Zofia, Katarzyna, Barbara i Łucja Bartoszówny",
        "kwoty_podatki": "browar",
        "opis_pozycji": "1) Dokończenie sprzedaży browaru przez Majera Szlasowicza [Szlomowicza?] na rzecz starozakonnego Herszka Haymowicza arendarza popkowskiego (w obecności ławnika Adama Zadeta, z podpisem hebrajskim). 2) Sesja z 14 VII 1759 r. (sobota po św. Małgorzacie): zeznanie dawnego rajcy Antoniego Tokarza i ławnika Antoniego Pilaszkiewicza o komplanacji przyjacielskiej między czterema siostrami z domu Bartoszek (Zofią, Katarzyną, zmarłą Barbarą i Łucją), córkami zmarłego Kazimierza Bartosza i Marianny z Tokarzów.",
        "transkrypcja": (
            "Łaziebnika M.K., z drugiey strony uczciwego Jakuba Wróbla M.K. w długu przedał y wiecznemi czasy zrezygnował y wieczną darowiznę "
            "uczynił starozakonnemu Herszkowi Haymowiczowi arendarzowi Popkowskiemu, żonie y sukcessorom jego, do którego browarku pozwala "
            "Majer Szlasowicz wolnej intromissyi, na co dla lepszej wiary y wagi ręką własną podpisuie się [podpis hebrajski]. Przy tey "
            "donacyi opisanej był Sławet. Adam Zadet Ław. Kras.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnic. Sabbatho post Festum S. Margarithae V. et M. Anno Domini 1759 [14 VII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławetni Mężowie Antoni Tokarz Rayca dawny y Antoni Pilaszkiewicz "
            "Ław. Kras. którzy zeznali jako komplanacya przyjacielska z urzędu naznaczona... między siostrami nazwanemi Bartoszówne [Bartośki?] "
            "S.P. uczciwego Kazimierza Bartosza [Bartoszka?] M.K. curki, które to curki urodzone są z Tokarzówny Marianny uczciwego Wojciecha "
            "Tokarza curki, która to possessya została po rodzicach tychże, których to curek zostało po tych rodzicach cztery: pierwsza Zofia "
            "najstarsza, druga Katarzyna, trzecia Barbara, czwarta Łucja [ciąg dalszy na fol. 123r]."
        ),
        "uwagi": "DUBLET MIKROFILMOWY (identyczna karta fol. 122v jak na skanie #254).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 254,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 122v",
        "data_rok": "1759",
        "data_szczegolowa": "11–14 VII 1759",
        "kategoria": "Dublet mikrofilmowy karty fol. 122v (donacja browaru Majera Szlasowicza i komplanacja sióstr Bartoszek)",
        "osoby_i_podmioty": "Majer Szlasowicz [Szlomowicz?]; Herszek Haymowicz; Adam Zadet; Antoni Tokarz; Antoni Pilaszkiewicz; Kazimierz Bartosz [Bartoszek]; Marianna Tokarzówna; Zofia, Katarzyna, Barbara i Łucja Bartoszówny",
        "kwoty_podatki": "—",
        "opis_pozycji": "Powtórna klatka mikrofilmowa karty fol. 122v ze skanu #253: donacja browaru Majera Szlasowicza na rzecz Herszka Haymowicza arendarza popkowskiego oraz początek komplanacji sióstr Bartoszek.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 122v — treść tożsama ze skanem #253]: "
            "...starozakonnemu Herszkowi Haymowiczowi arendarzowi Popkowskiemu... Sławet. Adam Zadet Ław. Kras... "
            "Sławetni Mężowie Antoni Tokarz Rayca dawny y Antoni Pilaszkiewicz Ław. Kras... między siostrami nazwanemi Bartoszówne..."
        ),
        "uwagi": "DUBLET MIKROFILMOWY (powtórne ujęcie karty fol. 122v ze skanu #253).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 255,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 123r (pag. 123)",
        "data_rok": "1759",
        "data_szczegolowa": "14–16 VII 1759 (Feria Secunda ante Festum S. Mariae Magdalenae)",
        "kategoria": "Dokończenie działu spadkowego sióstr Bartoszek; areszt Stanisława Wójcika przeciw Jakubowi Ryżykowi",
        "osoby_i_podmioty": "Zofia Bartoszówna; Katarzyna Bartoszówna Wójcikowa; Barbara Bartoszówna (zmarła); Łucja Bartoszówna; Jakub Ryżyk [Rychlik?] (mąż Zofii); Stanisław Wójcik [Wuycik?]",
        "kwoty_podatki": "ćwierć roli i domostwo",
        "opis_pozycji": "1) Dokończenie działu spadkowego trzech pozostałych przy życiu sióstr Bartoszek (Zofii, Katarzyny i Łucji po śmierci Barbary): rozdział ćwierci i domostwa oraz wzmianka o mężu najstarszej Zofii, Jakubie Ryżyku [Rychliku?], który zaniedbał i spalił chałupę. 2) Areszt Stanisława Wójcika [Wuycika?] na żyto i łąki przeciw Jakubowi Ryżykowi. 3) Nagłówek sesji z 16 VII 1759 r.",
        "transkrypcja": (
            "druga Katarzyna, trzecia Barbara, czwarta Łucya, a ponieważ Barbara średnia umarła która w Lublinie [Kraśniku?] w kościele "
            "i w grobie jest pochowana, teraz trzy siostry pozostałe zaprosiwszy sobie Magistratu całego tudzież przyjaciół ażeby między "
            "temiż siostrami porządek y zgodę uczynili... a do tego po rodzicach zmarłych mało ruchomości zostało: naprzód czynsz... "
            "ćwierci w równej dyspozycyi ażeby się tymże po części dostało siostrom. Chałupa zaś w opiece była starszej siostry Zofii y "
            "mężem jej Jakubem Ryżykiem [Rychlikiem?], który to chałupę wniwecz obrócił, spalił y do tych czas zręb stoi nie nakryty, "
            "do części Katarzyny według dawnego rozporządzenia niechay siostry Katarzyny przypadnie.\n"
            "Sub eodem actu. Areszt zapisany y przyjęty do urzędu na żyto w polu y łąki uczciwego Stanisława Wójcika [Wuycika?] przeciw "
            "posesyi żony swoiey którą to posesyą trzyma uczciwy Jakub Ryżyk [Rychlik?] M.K. y póty sprzątać nie powinien puki się nie rozsądzi...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum S. Mar. Magdalenae proxima 1759 anno [16 VII 1759]."
        ),
        "uwagi": "Paginacja 123; rodzinny podział schedy Bartoszek i zarzut spalenia chałupy przez Jakuba Ryżyka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 256,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 123v",
        "data_rok": "1759",
        "data_szczegolowa": "16 VII 1759",
        "kategoria": "Obdukcja Anny Kranowej przeciw Stanisławowi Bryszkiewiczowi (pobicie na moście w niedzielę)",
        "osoby_i_podmioty": "Anna Kranowa [Kranowska?] (wdowa); Stanisław Bryszkiewicz [Breskowicz?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Szczegółowa obdukcja ran wdowy Anny Kranowej [Kranowskiej?] zadanych jej na moście na publicznym gościńcu podczas świętej niedzieli i nabożeństwa przez Sławetnego Stanisława Bryszkiewicza [Breskowicza?].",
        "transkrypcja": (
            "Obdukcia uczciwey Anny Kranowey [Kranowskiej?] wdowy M.K., która przyszedłszy do urzędu naszego prezentowała rany swoie "
            "krwawe sinie zbite y zapuchłe: naprzód na głowie na lewey stronie nad skronią guz wielki wdłuż na członku jednym dużym, "
            "któren to guz jak kurczę jaje, na łopatce lewey raz krwią zaszły napuchły... koło tegoż samego razu raz krwią zaszły y "
            "siny y napuchły... na ramieniu tymże raz krwią zaszły y zapuchły... na lewey ręce raz pod łokciem krwawy zbity do krwi y "
            "zapuchły... na teyże ręce po piersiach... ręka cała po łokieć spuchła, na głowie cała fustyguie... to pobicie było na moście "
            "na publicznym gościńcu podczas świętey niedzieli y nabożeństwa pod szósty [?], tego pobicia daie winę Sławet. Stanisławowi "
            "Bresskowiczowi [Bryszkiewiczowi?] P.K."
        ),
        "uwagi": "Pobicie wdowy na moście podczas nabożeństwa niedzielnego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 257,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 124r (pag. 124)",
        "data_rok": "1759",
        "data_szczegolowa": "16 VII 1759 (Feria Secunda ante Festum S. Mariae Magdalenae)",
        "kategoria": "Zeznanie Mikołaja Biegaya i Antoniego Petrykowskiego o komplanacji Bartoszek; sprawa Stanisława Wójcika przeciw Jakubowi Ryżykowi",
        "osoby_i_podmioty": "Mikołaj Biegaj [Biegay] (dawny rajca); Antoni Petrykowski (burmistrz); Kazimierz Bartosz [Bartoszek]; Marianna Tokarzówna; Zofia, Katarzyna, Barbara i Łucja Bartoszówny; Stanisław Wójcik [Wuycik?]; Jakub Ryżyk [Rychlik?]",
        "kwoty_podatki": "ćwierć pola i domostwo",
        "opis_pozycji": "1) Sesja z 16 VII 1759 r.: zeznanie dawnego rajcy Mikołaja Biegaya i burmistrza Antoniego Petrykowskiego potwierdzające warunki komplanacji czterech sióstr z domu Bartoszek. 2) Początek wyroku w sprawie Stanisława Wójcika (z żoną Katarzyną i siostrą Łucją) przeciw Jakubowi Ryżykowi [Rychlikowi?] z żoną Zofią o ćwierć pola i domostwo po Kazimierzu Bartoszku.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasn. Feria Secunda ante Festum S. Mariae Magdalenae Anno Domini 1759 [16 VII 1759].\n"
            "Przed urzędem y aktami niniejszymi stanąwszy personaliter Sławet. Mikołaj Biegay Dawny Rayca y Antoni Petrykowski Burmis. "
            "Krasnic. zeznali jako na komplanacyi byli między stroną curek pozostałych po zeszłym Kazimierzu Bartoszku y żonie jego "
            "Mariannie Tokarzównie, jako curek było cztery: pierwsza Zofia, druga Katarzyna, trzecia Barbara, czwarta Łucya, y tak ciż "
            "komplanatorowie uważaiąc rozporządzili lubo umarła iedna Barbara na tych trzy, ażeby tej czteroni każda miała po części "
            "równej y domowych lubo ruchomych lubo nieruchomych ażeby za równe odebrali także y w tey pozostałej do tey części pozostałej.\n"
            "Sub eodem actu. W sprawie przez uczciwego Stanisława Wójcika [Wuycika?] P.K. aktora sprawy z iedney z żoną Katarzyną y Łucyą "
            "siostrą swoją, a pozwanego uczciwego Jakuba Ryżyka [Rychlika?] y żony jego Zofii sukcessorów naturalnych racyone po uczciwym "
            "Kazimierzu Bartoszku dobrach: a to racyone ćwierci pola także y łąki tudzież domostwa z tej rezygnacyi tegoż aktora skargi "
            "przed naszym sądem naszym [ciąg dalszy na fol. 124v]."
        ),
        "uwagi": "Paginacja 124; potwierdzenie komplanacji sióstr Bartoszek przez burmistrza i rajcę.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 258,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 124v",
        "data_rok": "1759",
        "data_szczegolowa": "16 VII 1759",
        "kategoria": "Dokończenie dekretu Wójcika z Ryżykiem; sprawa burmistrza Łukasza Krzeszowskiego przeciw Agnieszce Posuniakównie o wsypanie trucizny",
        "osoby_i_podmioty": "Stanisław Wójcik [Wuycik?]; Jakub Ryżyk [Rychlik?]; Łukasz Krzeszowski (burmistrz); żona Łukasza Krzeszowskiego; Adam Posuniak; Agnieszka Posuniakówna (córka Adama)",
        "kwoty_podatki": "podział zbioru (2 części / 1 część); podatki do św. Jana",
        "opis_pozycji": "1) Dokończenie dekretu między Stanisławem Wójcikiem a Jakubem Ryżykiem [Rychlikiem?] (podział zbioru, ugory i podatki do św. Jana). 2) Sensacyjna sprawa z powództwa burmistrza Łukasza Krzeszowskiego przeciw córce Adama Posuniaka imieniem Agnieszce o wsypanie trucizny do potrawy jego żony, po której ta zaczęła wymiotować — dylacja do środy na dowód.",
        "transkrypcja": (
            "naże obopólny schyliwszy się do sprawiedliwości nakazuie ażeby pozwany z tej ćwierci pola co zasiał powinien zebrać y dwie "
            "części tylko ażeby zbierał, a aktorowi trzecia część na udział do zbioru; po zbiorze zaś wszystkiem aktor powinien się brać "
            "do ugorów y gorza siać, a zaś trzecia część do młodszey zaś... wolno zostauie y komu chce dać... Skarbowi interes y podatki "
            "nie ustawały. Dla którey racyi sąd nasz stosuiący się do komplanacyi dawnej Dekretem potwierdza ażeby się strony tym "
            "kontentowały, podatki zaś pozwany powinien oddawać do świętego Jana przyszłego... Tym Dekretem obie strony kontentowały się.\n"
            "Sub eodem actu. W sprawie przez Sławet. Łukasza Krzeszowskiego Burmis. Krasnic. aktora sprawy z iedney, a pozwanego uczciwego "
            "Adama curki na Imię Agnieszki [Posuniakówny], a to racyi aktora żony wsypania jakiejś trucizny którą miała wsypać w potrawę, "
            "że jak zjadła tey potrawy zaraz aktora żona womitowała. Sąd nasz obopólny daie dylacyą do środy ażeby obie strony z lepszymi "
            "stawały dokumentami ponieważ tu akcya jest kryminalna y uwagi godna, y do tego pozwany curka że na aktora niewiastę... "
            "żeby się przez ludzi wywiodła jako tego [ciąg dalszy na fol. 125r]."
        ),
        "uwagi": "Oskarżenie o próbę otrucia żony burmistrza Łukasza Krzeszowskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 259,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 125r (pag. 125)",
        "data_rok": "1759",
        "data_szczegolowa": "16 VII 1759",
        "kategoria": "Dokończenie dylacji w sprawie otrucia; dwie manifestacje Grzegorza Pilaszkiewicza (przeciw synowi Wawrzyńcowi i przeciw wdowie Kramarzowej)",
        "osoby_i_podmioty": "Łukasz Krzeszowski; Agnieszka Posuniakówna (córka Adama); Grzegorz Pilaszkiewicz (burmistrz); Wawrzyniec Pilaszkiewicz (syn); Mateuszowa Kramarka (wdowa po Mateuszu Kramarzu)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie dylacji w sprawie o otrucie (Agnieszka ma zostać osadzona w klatce/więzieniu do czasu rozstrzygnięcia). 2) Manifestacja burmistrza Grzegorza Pilaszkiewicza przeciw synowi Wawrzyńcowi o niegodziwe słowa wobec niego i jego żony. 3) Druga manifestacja Grzegorza Pilaszkiewicza przeciw wdowie po Mateuszu Kramarzu o publiczne szkalowanie po gospodach.",
        "transkrypcja": (
            "niegodziwego uczynku była przyczyny tylko jakoby miała karać aktora niewiastę. Z takowej racyi sąd nasz obom stronom "
            "nakazuie ażeby bez pozwu stawali tak na dowód jako na odwód, a pozwana Adama curka ma pójść na więzienie za klatkę y póty "
            "siedzieć będzie puki po ten czas komplanacya nie będzie.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławet. Grzegorz Pilaszkiewicz Bur. Krasnic. "
            "solennie y jako naysolenniey manifestował się y protestował przeciw uczciwego Wawrzyńca Pilaszkiewicza syna swego..., który "
            "w sądzie publicznym żonie manifes. słowami niegodziwemi szkalował po dwa razy powtórzył, dlatego manifestant maiąc tak "
            "wielką krzywdę żony swoiey manifestat et protestat.\n"
            "Sub eodem actu. Przed tymże urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławet. Grzegorz Pilaszkiewicz Bur. "
            "Krasnicki solennie y jako naysolenniey manifestował się y protestował przeciw Mateuszowi Kramarzowi wdowie [Mateuszowej Kramarce] "
            "o to że ta manifestanta wszędzie po gospodach szkalowała y do tych czas szkaluje słowy temi: tenże skurwysyn y do tego "
            "wielkim przecherstwem łajała... w sądzie publicznym... w którey materyi manifestat et protestat."
        ),
        "uwagi": "Paginacja 125; ostre spory rodzinne burmistrza Grzegorza Pilaszkiewicza.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 260,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 125v",
        "data_rok": "1759",
        "data_szczegolowa": "16 VII 1759",
        "kategoria": "Poręczenie Kazimierza Młynarskiego za córką Adama Posuniaka; manifestacja Wawrzyńca Pilaszkiewicza przeciw ojcu",
        "osoby_i_podmioty": "Kazimierz Młynarski (cechmistrz pierwszy kunsztu szewskiego); Adam Posuniak; Agnieszka Posuniakówna; Wawrzyniec Pilaszkiewicz; Grzegorz Pilaszkiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Poręczenie pierwszego cechmistrza szewskiego Kazimierza Młynarskiego za córką Adama Posuniaka (oskarżoną o otrucie i skazaną na więzienie), że stawi ją do sądu (podpis krzyżykiem). 2) Manifestacja Wawrzyńca Pilaszkiewicza przeciw ojcu Grzegorzowi Pilaszkiewiczowi o wyzywanie od łupieżców i rzucenie na jego żonę i matkę.",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami niniejszymi stanąwszy personaliter Sławetny Kazimierz Młynarski M.K. kunsztu szewskiego Cechmistrz "
            "pierwszy. Lubo z Dekretu dzisiejszego Adama Posuniaka curka była destynowana na więzienie strony materyi jakiegoś otrucia, "
            "więc wyż wyrażony Kazimierz Młynarski ręczy za curką Adama Posuniaka jako do sądu stawić ma tęże a jeżeliby się Posuniaków "
            "nie stawiła podpadnie Dekretu winę, na co dla lepszej wiary jako nie umieiący pisać znakiem krzyża świętego kładzie: "
            "Kazimierz Młynarski (+).\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Wawrzyniec Pilaszkiewicz solennie y "
            "jako naysolenniey manifestował się y protestował przeciw Sławet. Grzegorzowi Pilaszkiewiczowi oycu swemu rodzonemu o to jako "
            "manifestanta w sądowej izbie za łupieżcę wyzywał y tym się nie kontentuiąc manifestanta żony matkę roztrząsał także i drzwi "
            "upadała y kilka razy powtarzając toż samo czynił... żony matkę do klatki... [ciąg dalszy na fol. 126r]."
        ),
        "uwagi": "Rękojmia cechmistrza Kazimierza Młynarskiego w sprawie karnej o otrucie.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 261,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 126r (pag. 126)",
        "data_rok": "1759",
        "data_szczegolowa": "16–18 VII 1759 (Feria 4ta ante Festum S. Mariae Magdalenae)",
        "kategoria": "Dokończenie manifestacji Pilaszkiewicza; manifestacja Wojciecha Pałki przeciw Mikołajowi Nowakowi; protest Józefa Nowaczyka przeciw Ćwiekom",
        "osoby_i_podmioty": "Wawrzyniec Pilaszkiewicz; Wojciech Pałka; Mikołaj Nowak; Józef Nowaczyk [Nowaczek? / Nowak?]; Jan Ćwiek; Wojciech Ćwiek",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie manifestacji Wawrzyńca Pilaszkiewicza przeciw ojcu. 2) Sesja z 18 VII 1759 r.: manifestacja Wojciecha Pałki przeciw Mikołajowi Nowakowi o pobicie śpiącego widłami i zranienie palca. 3) Początek manifestacji Józefa Nowaczyka [Nowaczka?] przeciw Janowi Ćwiekowi i jego synowi Wojciechowi.",
        "transkrypcja": (
            "tą krzywdą jako naysolenniey manifestat et protestat... co y żonie manifestanta uczynił że ją targał y poniewierał.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum S. Mariae Magdalenae proxima 1759 anno [18 VII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Woyciech Pałka P.K. solennie y jako naysolenniey "
            "manifestował się y protestował przeciw uczciwego Mikołaja Nowaka P.K. o to jako ten bez dania racji manifestanta na łące "
            "śpiącego widłami pchnął także palec średni do krwi zranił y dwa razy tegoż manifestanta widłami na ucho uderzył y raz ręką "
            "w gębę manifestanta uderzył, o co manifestant w tey materyi inkwizycyami dowodzić będzie...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Józef Nowaczyk [Nowaczek?] solennie "
            "y jako naysolenniey manifestował się y protestował przeciw uczciwych Jana Ćwieka y syna jego Woyciecha o to jako ciż wyż "
            "wyrażeni w urzędzie [ciąg dalszy na fol. 126v]."
        ),
        "uwagi": "Paginacja 126; początek gwałtownego sporu między Wojciechem Pałką a Mikołajem Nowakiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 262,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 126v",
        "data_rok": "1759",
        "data_szczegolowa": "18–19 VII 1759 (Feria 5ta ante Festum S. Mariae Magdalenae)",
        "kategoria": "Dokończenie manifestacji Józefa Nowaczyka; obdukcja Mikołaja Nowaka przeciw Wojciechowi Pałce",
        "osoby_i_podmioty": "Józef Nowaczyk [Nowaczek?]; Jan Ćwiek; Wojciech Ćwiek; Mikołaj Nowak; Wojciech Pałka",
        "kwoty_podatki": "14 zł; kwatera pola Ćwiekowska",
        "opis_pozycji": "1) Dokończenie manifestacji Józefa Nowaczyka przeciw Janowi i Wojciechowi Ćwiekom o donację za 14 zł i niedopuszczenie do kwatery pola Ćwiekowskiej. 2) Sesja z 19 VII 1759 r.: obdukcja ran Mikołaja Nowaka (lewa ręka za łokciem, wielki palec, piersi, głowa od kosiska), oskarżającego Wojciecha Pałkę.",
        "transkrypcja": (
            "urzędzie naszym uczynili wiecznę Donacyą manifestantowi, przez co zgoda uczyniona za złot. 14, drugi raz zeznał jako do wolney "
            "sesyi manifestantowi pozwolili do kwatery nazwanej Ćwiekowskiey intromissyi y spokojnej possessyi, a teraz wziąwszy pieniądze "
            "bydz to Ćwieka syna Jana Ćwieka nie dopuszcza do possessyi y do zbiorów prawnych manifestanta przyprowadza y puszczę by raz "
            "kwaterę pola manifestantowi... Woyciech Ćwiek pozwolił siać, w którey racyi manifestant tę kwaterę pola aresztował...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 5ta ante Festum S. Mariae Magdalenae proxima 1759 Anno [19 VII 1759].\n"
            "Obdukcia uczciwego Mikołaja Nowaka P.K., który przyszedłszy do urzędu naszego prezentował rany swoie sinie krwawe y zapuchłe: "
            "naprzód na lewey ręce za łokciem zdrap krwawy, drugi poniżej krwawy wdłuż na cala od tokia... samego ręka zsiniała zapuchła "
            "y sinia do samej dłoni, odbita kosiskiem z pęcherzami, piersi całe napuchłe od bicia pięścią y z kosiskiem, na głowie cało "
            "od uderzenia fustyguie, winę daie uczciwemu Woyciechowi Pałce P.K."
        ),
        "uwagi": "Sesja z 19 VII 1759 r.; obdukcja ran zadanych kosiskiem.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 263,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 127r (pag. 127)",
        "data_rok": "1759",
        "data_szczegolowa": "20 VII 1759 (Feria 6ta ante Festum S. Mariae Magdalenae)",
        "kategoria": "Intromisja Józefa Nowaczka na ćwierć Ćwiekowską; interrogatoria Mikołaja Nowaka przeciw Wojciechowi Pałce (zeznanie Antoniego Tokarza)",
        "osoby_i_podmioty": "Józef Nowaczyk [Nowaczek?]; Jan Ćwiek; Wojciech Ćwiek; Grzegorz Pilaszkiewicz; Antoni Pilaszkiewicz; Franciszek Baraniewicz [Jurandkiewicz?]; Adam Zadet; Szymon Krzeszowski; Mikołaj Nowak; Wojciech Pałka; Antoni Tokarz (świadek)",
        "kwoty_podatki": "ćwierć pola Ćwiekowska",
        "opis_pozycji": "1) Intromisja z 20 VII 1759 r. wyprowadzona przez Józefa Nowaczka [Nowaczyka?] na ćwierć pola Ćwiekowską kupioną od Jana i Wojciecha Ćwieków, przy obecności ławników Grzegorza Pilaszkiewicza, Antoniego Pilaszkiewicza, Franciszka Baraniewicza [Jurandkiewicza?], Adama Zadeta i Szymona Krzeszowskiego. 2) Interrogatoria Mikołaja Nowaka przeciw Wojciechowi Pałce: początek zeznania Antoniego Tokarza o bójce na łące przy sianie.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasn. Feria 6ta ante Festum S. Mariae Magdalenae proxima 1759 anno [20 VII 1759].\n"
            "Intromissya wyprowadzona przez uczciwego Józefa Nowaczka [Nowaczyka?] P.K., który kupił ćwierć pola nazwaną Ćwiekowską "
            "u uczciwych Jana Ćwieka y Woyciecha Ćwieka syna na którey ćwierci zeznali donacyą wieczystą y na to się podpisali jako "
            "intromissyi ciż sami do tey ćwierci pozwolili y wolney possessyi. Na tey intromissyi byli Sławet. Myrowie Grzegorz Pilaszkiewicz, "
            "Antoni Pilaszkiewicz, Fran. Baraniewicz [Jurandkiewicz?], Adam Zadet, Szymon Krzeszowski Ław. Krasnic.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Nicolai Nowaczek [Nowak] Contra Honestum Adalbertum Pałka antoppid. Cras.\n"
            "Testis Honestus Antonius Tokarz antoppid. Cras. juramento zeznał jako będąc na łące świadek widział że Mikołaj Nowak szedł "
            "sobie do siana swego y po tym przyszedłszy rzekł: zastał śpiącego czyli leżącego Woyciecha Pałkę, ale tenże Mikołaj Nowak "
            "przyszedł z widłami y począł odrzucać siano, a Woyciech Pałka zerwawszy się... [ciąg dalszy na fol. 127v]."
        ),
        "uwagi": "Paginacja 127; pięcioosobowy skład ławniczy przy intromisji.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 264,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 127v",
        "data_rok": "1759",
        "data_szczegolowa": "20 VII 1759",
        "kategoria": "Dokończenie zeznań świadków w sprawie Mikołaja Nowaka i Wojciecha Pałki (Antoni Tokarz, Wojciech Wiatrek, Matyasz Kępa)",
        "osoby_i_podmioty": "Antoni Tokarz (świadek); Mikołaj Nowak; Wojciech Pałka; Wojciech Wiatrek [Wiatr?] (świadek); Matyasz Kępa (świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Antoniego Tokarza o bójce na kosy i widły między Nowakiem a Pałką (i zeznanie 2. świadka Wojciecha Wiatrka). 2) Zeznanie Matyasza Kępy ze strony Wojciecha Pałki. 3) Początek dekretu w sprawie Mikołaja Nowaka przeciw Wojciechowi Pałce.",
        "transkrypcja": (
            "przygarnął, w tym razie skoczywszy i boso uderzył Nowaka w piersi pięścią, a Nowak odrzuciwszy kosę uderzył widłami Woyciecha "
            "Pałkę za ucho, a w tym sam Woyciech Pałka odwróciwszy się uderzył Nowaka w rękę od kosy pięścią ale nie ostrzem, po tym "
            "Nowak porzuciwszy widły... y Woyciech Pałka porwał się do siebie... w tej materyi zakazano... a Woyciech Pałka mówił te słowa: "
            "zabiję cię jako psa...\n"
            "Testis Secundus Woyciech Wiatrek [Wiatr?] P.K. zeznał Hoc ipsum recognovit.\n"
            "Sub eodem actu. Interrogatorya ex Parte Honesti Woyciecha Pałki: Testis Matyasz Kępa P.K. zeznał jako porwawszy Mikołaj Nowak "
            "kosę także y Woyciech Pałka kosę porwał, Mikołaj Nowaka zayście y Mikołaj Nowak począł uciekać... y Nowaka po tym uderzył "
            "Woyciech w gębę... Więcey ten świadek nie słyszał.\n"
            "Sub eodem actu. W sprawie przez uczciwego Mikołaja Nowaka P.K. aktora sprawy z iedney, a pozwanego uczciwego Woyciecha Pałki "
            "P.K. z drugiey racyone pobicia jako się aktor skarżył sądem naszym y obdukcya świadczy, a pozwany skarży się że jest pobity "
            "y okaleczony [ciąg dalszy na fol. 128r]."
        ),
        "uwagi": "Wzajemne zeznania świadków bójki na łące.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 265,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 128r (pag. 128)",
        "data_rok": "1759",
        "data_szczegolowa": "20–24 VII 1759 (Feria 3tia ante Festum S. Jacobi Apostoli)",
        "kategoria": "Dylacja w sprawie Nowaka z Pałką; areszt Matyasza Kawki przeciw Szymonowi Pcionkowi alias Moszkalikowi; intromisja Szamela Haymowicza",
        "osoby_i_podmioty": "Mikołaj Nowak; Wojciech Pałka; Matyasz Kawka; Szymon Pcionek alias Moszkalik; Szamel [Szamuel?] Haymowicz (obywatel zakrzewski); Majer Szlasowicz [Szlomowicz?]",
        "kwoty_podatki": "trawa na sznurze; browar",
        "opis_pozycji": "1) Dylacja w sprawie Nowaka z Pałką do poniedziałku na wyprowadzenie wizji szkody w sianie. 2) Areszt nałożony przez Matyasza Kawkę na skoszoną trawę przeciw Szymonowi Pcionkowi alias Moszkalikowi. 3) Sesja z 24 VII 1759 r.: początek intromisji starozakonnego Szamela [Szamuela?] Haymowicza na browar kupiony od Majera Szlasowicza.",
        "transkrypcja": (
            "w rękę. Lecz sąd uważaiący że ten pasunek y ta niegodziwa akcya pobicia y pokosów siana zabranych, a do tego że obie strony "
            "do skody wizyi nie wyprowadzili jako powinni według prawa sąd nasz obopólny daie dylacyą do poniedziałku następuiącego ażeby "
            "obie strony wziąwszy sobie ludzi lub urząd wizyą szkody wyprowadzili y obie strony bez pozwu stawali...\n"
            "Sub eodem actu. Przed aktami niniejszymi W.P. stanąwszy personaliter Matyasz Kawka aresztował uczciwemu Szymonowi Pcionkowi "
            "alias Moszkalikowi, który wysiekł na sznurze trawę bez wiedzy wyż wyrażonego Matyasza Kawki więc że tenże Mateusz [Kawka] "
            "nie powinien zbierać tey trawy puki satysfakcyi nie uczyni, y tak przy ludziach ten areszt jest przyjęty.\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasn. Feria 3tia ante Festum S. Jacobi Apostoli proxima 1759 anno [24 VII 1759].\n"
            "Intromissya wyprowadzona przez starozakonnego Szamela [Szamuela?] Haymowicza obywatela zakrzewskiego który wyprowadził intromissyą "
            "na browar tak samo nazwany Majera Szlasowicza obyw. krasn. który to wyż wyrażony kupił browar [ciąg dalszy na fol. 128v]."
        ),
        "uwagi": "Paginacja 128; sesja z 24 VII 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 266,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 128v",
        "data_rok": "1759",
        "data_szczegolowa": "24–26 VII 1759 (Feria 5ta post Festum S. Annae)",
        "kategoria": "Dokończenie intromisji Szamela Haymowicza za 600 złp; pozew Sądu Komisarskiego Zamku Zamojskiego dla kahałów w Kraśniku i Turobinie",
        "osoby_i_podmioty": "Szamel Haymowicz; Herszek Haymowicz (arendarz popkowski); Majer Szlasowicz [Szlomowicz?]; Andrzej Surowiak (woźny); Jan Jakub Zamoyski (starosta lubelski i rostocki); Aleksander Trembiński (dziekan infułat zamojski); Franciszek Grzymała Dzierżanowski (burgrabia i sędzia zamojski)",
        "kwoty_podatki": "600 złp",
        "opis_pozycji": "1) Dokończenie intromisji Szamela Haymowicza na browar po Herszku Haymowiczu i Majerze Szlasowiczu za 600 złp. 2) Sesja z 26 VII 1759 r. (czwartek po św. Annie): relacja woźnego Andrzeja Surowiaka o doręczeniu pozwu przed Najwyższy Sąd Komisarski Zamku Zamojskiego (Jan Jakub Zamoyski, dziekan Aleksander Trembiński, sędzia Franciszek Grzymała Dzierżanowski) bractwom żydowskim kraśnickiemu i turobińskiemu.",
        "transkrypcja": (
            "u starozakonnego Herszka Haymowicza arendarza Popkowskiego wiecznemi czasy za sumę złot. Pol. 600 z kosztami któren to Herszek "
            "Haymowicz donacyą uczynił wieczną jako do tey winiarni ni ma pretensyi; więc kupiec Szamel Haymowicz odebrał wieczną donacyą "
            "do którego browaru y placu ani Majer Szlasowicz ani Herszek Haymowicz arendarz Popkowski niema, ale na pomienionego wyżey "
            "wyrażonego Szamela Haymowicza obywatela zakrzewskiego wlewaią y wolney intromissyi pozwolili.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 5ta post Festum SS. Annae 1759 anno [26 VII 1759].\n"
            "Ad Officium et Acta Praesentia Advocatialia et Scabinalia Jurata Crasn. Personaliter veniens Providus Andreas Surowiak Ministerialis "
            "sanus mente et corpore recognovit quia ipse ex munere officii sui posuit citationem Infidelibus Confraternitati Judaeorum Crasnic. "
            "ad Supremam Judicii Comissaryalis Arcis Zamosc., cujus tenor sequitur talis:\n"
            "Joannes Jacobus de Zamość Zamoyski Lublin., Rostoc. Capitaneus..., Alexander Trembiński Canonicus Leopoliensis Decanus Infulatus "
            "Zamoscensis, Franciscus Grzymała Dzierżanowski Venator Livonensis Burgrabius et Judex Supremi Tribunalis Zamoscensis — Wam Bractwu "
            "Kraśnickiemu Żydowskiemu, Bractwu Kraśnickiemu [Turobińskiemu] [ciąg dalszy na fol. 129r]."
        ),
        "uwagi": "Wpis łacińsko-polski z kancelarii Zamku Zamojskiego (Ordynacja Zamojska) w sprawie kahałów w Kraśniku i Turobinie.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 267,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 129r (pag. 129)",
        "data_rok": "1759",
        "data_szczegolowa": "26–30 VII 1759 (Feria Secunda post Festum S. Annae)",
        "kategoria": "Dokończenie pozwu z Zamościa; wizja szkody Mikołaja Nowaka przeciw Wojciechowi Pałce; manifestacja Marcina Morela",
        "osoby_i_podmioty": "Mikołaj Nowak; Antoni Pilaszkiewicz (ławnik); Matyasz Łapka (świadek); Antoni Tokarz (świadek); Marcin Ptak (świadek); Wojciech Pałka; Marcin Morel (deputat kraśnicki)",
        "kwoty_podatki": "10 zł (szkoda w sianie)",
        "opis_pozycji": "1) Dokończenie pozwu Zamku Zamojskiego na dzień 30 lipca w poniedziałek (dla bractwa żydowskiego kraśnickiego i turobińskiego). 2) Wizja szkody Mikołaja Nowaka w sianie z udziałem ławnika Antoniego Pilaszkiewicza oraz świadków Matyasza Łapki, Antoniego Tokarza i Marcina Ptaka (szkoda na 10 zł przypisana Wojciechowi Pałce). 3) Sesja z 30 VII 1759 r.: początek manifestacji deputata Marcina Morela.",
        "transkrypcja": (
            "kraśnickiemu y turobińskiemu... oznajmuiąc termin na Sąd Zamku Zamojskiego na instancyą Bractwa Żydowskiego Turobińskiego... "
            "więc stawaycie do odpowiedzi na dzień 30 miesiąca lipca na poniedziałek serio nakazuiemy. Dat. in Cancel. Arcis Zamosc. Anno 1759.\n"
            "Sub eodem actu. Wizya wyprowadzona przez uczciwego Mikołaja Nowaka P.K., który sobie uprosiwszy z urzędu do tego Sławetnego "
            "Antoniego Pilaszkiewicza Ł.K., którzy to uproszoni uważyli niżej opisane: jako od rzeki odpadło... w tym przecieraniu pobito na "
            "tey wizyi byli uczciwi Matyasz Łapka, Antoni Tokarz y Marcin Ptak... winę daie uczciwemu Woyciechowi Pałce M.K. — ta szkoda "
            "szacuje się na złotych 10.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda post Festum S. Annae proxima 1759 anno [30 VII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Sławet. Marcin Morel Deput. Krasnicki solennie y jako naysolenniey "
            "manifestował się [ciąg dalszy na fol. 129v]."
        ),
        "uwagi": "Paginacja 129; sesja z 30 VII 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 268,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 129v",
        "data_rok": "1759",
        "data_szczegolowa": "30 VII – 1 VIII 1759 (Feria 4ta ante Festum Transfigurationis Domini)",
        "kategoria": "Dokończenie manifestacji Marcina Morela przeciw Antoniemu Tokarzowi; zeznanie organisty Dominika Frankiewicza",
        "osoby_i_podmioty": "Marcin Morel (deputat kraśnicki); Antoni Tokarz (dawny rajca); Szymon Marszałkowski (zmarły wójt); Dominik Frankiewicz (organista kraśnicki, świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie manifestacji Marcina Morela z 30 VII 1759 r. przeciw dawnemu rajcy Antoniemu Tokarzowi o znieważenie na sesji bractwa i zarzut kradzieży bydła po zmarłym wójcie Szymonie Marszałkowskim. 2) Sesja z 1 VIII 1759 r.: interrogatoria Marcina Morela przeciw Antoniemu Tokarzowi — początek zeznania organisty kraśnickiego Dominika Frankiewicza.",
        "transkrypcja": (
            "manifestował się y protestował przeciw Sławet. Antoniego Tokarza Dawnego Raycy, który zapomniawszy boiaźni Pana Boga y miłości "
            "bliźniego śmiał manifestanta w kongregacji godnym zaproszony manifestant na Sessyą Bractwa siedząc sobie konferyą... od "
            "Antoniego Tokarza, gdyż prawdy mówić te słowa: tyś p. matkę zgubił a manifestant oświadczywszy się ludźmi ażeby manifestantowi "
            "dowodził inkwizycyami... ażeby Antoni Tokarz dowodził manifestantowi jako z jego okazyi Sławetny Marszałkowski umarł, o co "
            "manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasn. Feria 4ta ante Festum Transfigurationis Domini 1759 anno [1 VIII 1759].\n"
            "Interrogatorya ex Parte Famati Martini Morel Contra Famatum Antonium Tokarz Civ. Cras.\n"
            "Testis Dominus Dominicus Frankiewicz Organarius Crasn. zeznał jako tylko te słowa słyszał żeś jednego zgubił y drugiego "
            "zgubisz z ust Antoniego Tokarza, ale ten świadek nie słyszał kogo miał zgubić, ale ten świadek nie zeznał żeby Antoni Tokarz "
            "miał wymówić kogo y w tym się [ciąg dalszy na fol. 130r]."
        ),
        "uwagi": "Potwierdzenie zawodu Dominika Frankiewicza jako organisty kraśnickiego (Organarius Crasn.).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 269,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 130r (pag. 130)",
        "data_rok": "1759",
        "data_szczegolowa": "1 VIII 1759",
        "kategoria": "Dylacja Morela z Tokarzem; manifestacja Mikołaja Nowaka przeciw Pałkom oraz przeciw burmistrzowi Łukaszowi Krzeszowskiemu",
        "osoby_i_podmioty": "Dominik Frankiewicz; Marcin Morel; Antoni Tokarz; Szymon Marszałkowski; Mikołaj Nowak; Antoni Pałka; Łukasz Pałka; Wojciech Pałka; Łukasz Krzeszowski (burmistrz)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania Dominika Frankiewicza. 2) Sprawa Marcina Morela przeciw Antoniemu Tokarzowi o pomówienie dotyczące zguby bydła Szymona Marszałkowskiego — dylacja do piątku. 3) Manifestacja Mikołaja Nowaka przeciw Antoniemu, Łukaszowi i Wojciechowi Pałkom o niestawienie się. 4) Początek manifestacji Mikołaja Nowaka przeciw burmistrzowi Łukaszowi Krzeszowskiemu.",
        "transkrypcja": (
            "oświadczył Marcin Morel ludźmi, więcey ten świadek nie słyszał.\n"
            "Sub eodem actu. W sprawie przez Sławet. Marcina Morela Deput. Krasn. aktora sprawy z iedney, a pozwanego Sławet. Antoniego "
            "Tokarza dawnego Raycy z drugiey, a to racyone zadania aktorowi jako by miał zgubić Sławet. Szymona Marszałkowskiego bydło "
            "które ma zgubę... Sąd nasz obopólny daie dylacyą na piątek następuiący ażeby obie strony z lepszymi stawali dokumentami tak "
            "na dowód jako na odwód...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Mikołaj Nowak P.K. solennie y jako "
            "naysolenniey manifestował się y protestował przeciw uczciwych Antoniego Pałki, Łukasza Pałki, Woyciecha Pałki, którzy będąc "
            "pozwani do sądu na termin następuiący nie stanęli y manifestanta do nieczynnych prawnych terminów przyprowadzili...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Mikołaj Nowak P.K. stary gospodarz "
            "solennie y jako naysolenniey manifestował się [ciąg dalszy na fol. 130v]."
        ),
        "uwagi": "Paginacja 130; seria protestów Mikołaja Nowaka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 270,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 130v",
        "data_rok": "1759",
        "data_szczegolowa": "1–2 VIII 1759 (Feria 5ta ante Festum Transfigurationis Domini)",
        "kategoria": "Dokończenie manifestacji Nowaka przeciw burmistrzowi Krzeszowskiemu; manifestacja Piotra Tokarczyka przeciw Jakubowi Bieteckiemu",
        "osoby_i_podmioty": "Mikołaj Nowak; Łukasz Krzeszowski (burmistrz); Piotr Tokarczyk; Jakub Bietecki (młynarz grobelny) i żona jego",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie manifestacji Mikołaja Nowaka przeciw burmistrzowi Łukaszowi Krzeszowskiemu o znieważenie słowami 'ty sobacz, ty pijaku' i szarpanie. 2) Sesja z 2 VIII 1759 r.: manifestacja Piotra Tokarczyka przeciw młynarzowi grobelnemu Jakubowi Bieteckiemu i jego żonie o pobicie na grobli bez przyczyny i opis odniesionych ran.",
        "transkrypcja": (
            "manifestował się y protestował przeciw Sławet. Łukasza Krzeszowskiego Bur. Krasn. o to jako manifestant żądając sprawiedliwości "
            "od sądu, a Sławet. Łukasz Krzeszowski manifestantowi mówił te słowa: ty sobacz, ty bydło zerżnął, pijaku, a manifestant dawszy "
            "grosza dla urzędu zmienił Sławet. Łukasz Krzeszowski y dał szelągami, o którą krzywdę swoią manifestant manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 5ta ante Festum Transfigurationis Domini Anno Domini 1759 [2 VIII 1759].\n"
            "Przed urzędem y aktami niniejszymi stanąwszy personaliter uczciwy Piotr Tokarczyk P.K. solennie y jako naysolenniey manifestował "
            "się y protestował przeciw uczciwego Jakuba Bieteckiego młynarza grobelnego y żony jego, którzy zapomniawszy boiaźni Pana Boga "
            "y miłości bliźniego manifestanta szukającego koni na grobli bili bez racyi dania: naprzód Jakub Bietecki raz uderzył w kark, "
            "a żona Bieteckiego manifestanta kijem uderzyła na prawą rękę... na członku jednym ten raz zasiniał y nabrzmiał... o którą "
            "krzywdę swoią manifestat et protestat."
        ),
        "uwagi": "Sesja z 2 VIII 1759 r.; kolejna skarga przeciw młynarzowi grobelnemu Jakubowi Bieteckiemu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 271,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 131r (pag. 131)",
        "data_rok": "1759",
        "data_szczegolowa": "2–6 VIII 1759 (Feria Secunda ante Festum S. Laurentii)",
        "kategoria": "Dwie manifestacje Józefa Skórzyńskiego (przeciw Mikołajowi Kępie/Hawryle oraz przeciw matce żony Jadwidze)",
        "osoby_i_podmioty": "Józef Skórzyński [Skurzyński?] (służący); Mikołaj [Kępa? / Hawryło?]; Jadwiga [?] (matka żony Skórzyńskiego)",
        "kwoty_podatki": "sukcesja po żonie",
        "opis_pozycji": "1) Manifestacja z 2 VIII 1759 r. służącego Józefa Skórzyńskiego [Skurzyńskiego?] przeciw mieszczaninowi kraśnickiemu Mikołajowi [Kępie?] o bezpodstawne osadzenie w więzieniu. 2) Sesja z 6 VIII 1759 r. (poniedziałek przed św. Wawrzyńcem): manifestacja tegoż Józefa Skórzyńskiego przeciw teściowej (matce zmarłej żony), która odmówiła mu dyspozycji i wydania sukcesji po żonie.",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Józef Skórzyński [Skurzyński?] służący solennie y jako "
            "naysolenniey manifestował się y protestował przeciw uczciwego Mikołaja [Kępy?] mieszcz. krasn. która ma manifestanta nie "
            "będąc z jakiejś racyi każąc wsadzić do więzienia, w którey racyi manifestant manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Sancti Laurentyi proxima 1759 anno [6 VIII 1759].\n"
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter Józef Skórzyński [Skurzyński?] służący solennie y jako "
            "naysolenniey manifestował się y protestował przeciw uczciwey Jadwidze [?] żony manifestanta matki, któren to manifestant "
            "upominaiąc się po żonie swoiey o sukcessyą y prosił manifestant ażeby jaką po oycu i żonie uczyniła dyspozycyą, a matka "
            "manifestanta żony powiedziała: day mi pokój ja do ciebie, ani ty do mnie nie masz, y to mówiła że tyś mi zięciem nie jest "
            "ani ja tobie matką, o którą krzywdę swoią manifestat et protestat."
        ),
        "uwagi": "Paginacja 131; sesja z 6 VIII 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 272,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 131v",
        "data_rok": "1759",
        "data_szczegolowa": "6 VIII 1759",
        "kategoria": "Manifestacja Wojciecha Tokarza przeciw Antoniemu Pyrykowi; manifestacja Andrzeja Łypki przeciw Wojciechowi Curce",
        "osoby_i_podmioty": "Wojciech Tokarz; Antoni Pyryk [Pyrek? / Pyrych?]; Andrzej Łypka [Lypka?]; Wojciech Curka [Córka?]; Józef Zdybkowski [Zdybłowski?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Manifestacja Wojciecha Tokarza przeciw Antoniemu Pyrykowi [Pyrkowi?] o wypasanie bydłem granicy i wywalenie drzwi do chlewa. 2) Manifestacja Andrzeja Łypki [Lypki?] przeciw Wojciechowi Curce [Córce?] i Józefowi Zdybkowskiemu [Zdybłowskiemu?] o pobicie w gospodzie na przedmieściu.",
        "transkrypcja": (
            "Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Woyciech Tokarz P.K. solennie y jako naysolenniey "
            "manifestował się y protestował przeciw uczciwego Antoniego Pyryka [Pyrka?] P.K. o to jako ten na gruncie manifestanta bydłem "
            "swoim wypasa y co rok toż samo robi, gdy tedy manifestant zaiął bydło pędząc do siebie do szkody, a Antoni Pyryk przyszedłszy "
            "nie zastawszy gospodarza mówił do służebney: wypuść mi to bydło, a służebna odpowiedziała ja o tym nie wiem, y po tym tenże "
            "Antoni Pyryk powtórnie naszedłszy domostwo manifestanta nie radząc się nikogo ani też gospodarzów... chciał bić na drodze "
            "mówiąc: wypuść mi bydło, a służebna powiedziała mnie nie do tego, a Antoni Pyryk mówił jak mi nie wypuścisz to drzwi wyrobię, "
            "lecz tylko otworzywszy drzwi do chlewa sam sobie bydło wypuścił... o którą krzywdę swoią manifestant inkwizycyami dowodzić będzie.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Andrzej Łypka [Lypka?] P.K. solennie "
            "y jako naysolenniey manifestował się y protestował przeciw uczciwych Woyciecha Curki [Córki?] y Józefa [?] Zdybkowskiego "
            "[Zdybłowskiego?] P.K., jako ci manifestanta z żoną pobili y poturbowali w gospodzie będąc na przedmieściu... [ciąg dalszy na fol. 132r]."
        ),
        "uwagi": "Dwa typowe zatargi przedmiejskie z 6 VIII 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 273,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 132r (pag. 132)",
        "data_rok": "1759",
        "data_szczegolowa": "6 VIII 1759",
        "kategoria": "Dokończenie manifestacji Łypki; manifestacja Wojciecha Curki przeciw żonie Łypki; sześciotygodniowa libertacja Sebastiana Piurkowskiego",
        "osoby_i_podmioty": "Andrzej Łypka [Lypka?]; żona Andrzeja Łypki; Wojciech Curka [Córka?]; Sebastian Piurkowski [Piórkowski?]; Szymon Krzeszowski (ławnik); Łukasz Krzeszowski (burmistrz); Michał Ignacy Krzywicki (wójt i pisarz)",
        "kwoty_podatki": "libertacja na 6 niedziel",
        "opis_pozycji": "1) Dokończenie manifestacji Andrzeja Łypki. 2) Manifestacja Wojciecha Curki [Córki?] przeciw żonie Andrzeja Łypki o znieważenie jego żony w sądowej izdebce słowami 'ty bestyo złodzieju sukien'. 3) Sześciotygodniowa libertacja od narzutów i szarwarku udzielona Sebastianowi Piurkowskiemu [Piórkowskiemu?] w obecności ławnika Szymona Krzeszowskiego, burmistrza Łukasza Krzeszowskiego oraz wójta i pisarza Michała Ignacego Krzywickiego.",
        "transkrypcja": (
            "manifestant inkwizycyami dowodzić będzie...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. stanąwszy personaliter uczciwy Woyciech Curka [Córka?] P.K. solennie "
            "y jako naysolenniey manifestował się y protestował przeciw uczciwego Andrzeja Łypki [Lypki?] żony, jako żonę manifestanta "
            "w sądowej izdebce żona uczciwego Andrzeja Łypki niegodziwemi słowy znieważyła mówiąc te słowa: ty bestyo złodzieju sukien, "
            "co po kilka razy powtarzała, w którey materyi manifestant manifestat et protestat.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszymi W.P. Radzieckimi stanąwszy personaliter uczciwy Sebastian Piurkowski "
            "[Piórkowski?] P.K. uprosił sobie Libertacyą na sześć niedziel y tak extrakcyą przyjęta y affirmowana od wyż wyrażonego "
            "obojga urzędu, który to Sebastian Piurkowski jest wolny od wszelkich miejskich narzutów dworskich y szarwarku y innych "
            "powinności nałożonych jako jest ten czas przychodni y de novo się buduiący. Przy tey Libertacyi byli Sławet. Szymon "
            "Krzeszowski L.K., Łukasz Krzeszowski Burm., Zacnie Sławet. Michał Ignacy Krzywicki Woyt y Pisarz na ten czas aktualni miasta Kraśnika."
        ),
        "uwagi": "Paginacja 132; sześciotygodniowa ulga dla nowego osadnika budującego dom w Kraśniku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 274,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 132v",
        "data_rok": "1759",
        "data_szczegolowa": "6 VIII 1759",
        "kategoria": "Wzajemne obdukcje Szymona Nowackiego i cechmistrza Kazimierza Młynarskiego",
        "osoby_i_podmioty": "Szymon Nowacki (majster szewski); Kazimierz Młynarski (pierwszy cechmistrz kunsztu szewskiego)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Obdukcja ran Szymona Nowackiego (na nosie, pod okiem prawym, za uchem, na głowie), który winę za pobicie daje cechmistrzowi kunsztu szewskiego Kazimierzowi Młynarskiemu. 2) Wzajemna obdukcja pierwszego cechmistrza Kazimierza Młynarskiego (rany na lewej stronie czoła, skroni, pod gardłem i rozbite wargi).",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Obdukcia uczciwego Szymona Nowackiego M.K., który przyszedłszy do urzędu naszego prezentował rany swoie: naprzód na prawey "
            "stronie na nosie zdrap jeden krwawy, na tey stronie pod okiem prawym raz krwawy, na tey stronie na całej twarzy zdrapów "
            "krwawych pięć... za uchem zdrap krwawy na członku jednym... na głowie na członku jednym ta twarz sama cała krwią zbroczona, "
            "winę daie uczciwemu Kazimierzowi Młynarskiemu Cechmistrzowi kunsztu szewskiego.\n"
            "Sub eodem actu. Obdukcia uczciwego Kazimierza Młynarskiego Pierwszego Cech., który przyszedłszy do urzędu naszego prezentował "
            "rany swoie sinie y krwawe: naprzód na lewey stronie u góry czoła raz krwawy jeden siny zapuchły mały na pół członka małego, "
            "na teyże stronie na skroni y wyżej krwawy raz siny zarity długości na członku jednym, nad skronią raz zbity y zasiniały y "
            "zapuchły, pod gardłem na prawey stronie nie krwawy długości na członku jednym... w wargach krew... na spodniej wardze na "
            "lewey stronie raz krwawy y zapuchły, y spodnia warga krwią zawarta, na czoło [ciąg dalszy na fol. 133r]."
        ),
        "uwagi": "Wzajemne obdukcje obu szewców kraśnickich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 275,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 133r (pag. 133)",
        "data_rok": "1759",
        "data_szczegolowa": "6–27 VIII 1759 (Feria Secunda ante Festum S. Augustini)",
        "kategoria": "Dokończenie obdukcji Młynarskiego; interrogatoria Matyasza Ptaszczyka ze Stróży przeciw Pawłowi Strudze (zeznanie Matyasza Pirika)",
        "osoby_i_podmioty": "Kazimierz Młynarski; Szymon Nowacki; Jan Okoń; Matyasz Ptaszczyk (ze wsi Stróża); Paweł Struga (mieszczanin kraśnicki); Matyasz Pirik [Pyrik?] (poddany ze Stróży, świadek); Jędrzej Ptaszczyk",
        "kwoty_podatki": "czwarta piwa",
        "opis_pozycji": "1) Dokończenie obdukcji Kazimierza Młynarskiego z przytoczeniem słów Szymona Nowackiego o kozach i o Janie Okoniu. 2) Sesja z 27 VIII 1759 r. (poniedziałek przed św. Augustynem): interrogatoria pracowitego Matyasza Ptaszczyka ze wsi Stróża przeciw mieszczaninowi kraśnickiemu Pawłowi Strudze — zeznanie poddanego ze Stróży Matyasza Pirika [Pyrika?] o bójce kobiet i pobiciu Ptaszczyków w gospodzie.",
        "transkrypcja": (
            "zemi że nie becz boś ty nie koza, a dopiero Kazimierz Młynarski bez dania racji mówił te słowa manifestantowi: a czego ty sobie "
            "kozy wypominasz, a manifestant odpowiedział że ja tobie nie zadaję tyś to jest czego beczał, po tym Kazimierz Młynarski począł "
            "szukać ludźmi mówiąc albo ja za kozy, a manifestant mówił ja tobie nie zadaję tylko ten ołtarz Jan Okoń czego beczał ponieważ "
            "byłeś za sądowego... w którey materyi manifestant nie dawszy żadney okazyi zadania strony kóz manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria Secunda ante Festum Sancti Augustini Pontificis proxima 1759 anno [27 VIII 1759].\n"
            "Interrogatorya ex Parte Laboriosi Mathiae Ptaszczyk ex Villa Stróża Contra Honestum Paulum Struga Civ. Cras.\n"
            "Testis Laboriosus Mathaeus Pirik [Pyrik?] ex eadem villa Stróża subditus zeznał jako będąc w gospodzie widział że Pawła Strugi "
            "żona porwała się do Ptaszczyka żony y obie białogłowy za łeb targały się y baby, o co ten świadek nie widział jakiej okazyi, "
            "ale tylko widział że w kupie się bili, ale ten świadek nie wie z jakiej okazyi, który którego prędzej uderzył... ale do tego "
            "powiedział że Ptaszczykom wielka krzywda była y do tego ich Jędrzej z żoną swoją bili Ptaszczyków po pobiciu poszli z kwartą piwa."
        ),
        "uwagi": "Paginacja 133; ostatni skan Partii 11 (skany 251–275 z 339).",
        "link_swa": SWA,
    },
]

data.extend(new_scans)
assert len(data) == 275, f"Expected 275, got {len(data)}"

with open("main_data_j24_part11.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part11.json, liczba rekordów:", len(data))
