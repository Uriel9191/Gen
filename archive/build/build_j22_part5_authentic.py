import json

with open('main_data_j22_part4.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946"

part5_records = [
    {
        "nr_skanu": 101,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 68v (k. 132)",
        "data_rok": "1792",
        "data_szczegolowa": "1792",
        "kategoria": "Akta sądowe / Proces spadkowy",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Barbara z Busiów [z Musiów?]",
            "Maryanna z Bańków Szubartowska",
            "Jan Frankiewicz",
            "Franciszek Dymek",
            "Tomasz Dziadziak [Dziadek?]"
        ],
        "kwoty_podatki": "Posag Barbary 739 złp; majątek po Sebastianie 1675 złp 15 gr (długi 411 złp, u Żydów 1100 złp, z domostwem 4000 złp / 7025 złp 15 gr); zasługi Franciszka Dymka 17 złp 15 gr + 9 złp = 26 złp 15 gr",
        "opis_pozycji": "Dalszy ciąg aktu z 1792 r.: opis posagu Barbary, zgon Sebastiana Szubartowskiego (16 VI 1792), powtórne małżeństwo Barbary z Janem Frankiewiczem oraz wykaz zasług parobka Franciszka Dymka i Tomasza Dziadziaka.",
        "transkrypcja": (
            "132. fol. 68v.\n"
            "...natychmiast Sebestyan Barbarę Szubartowską w nabożeństwie do tych dóbr... z początku do tego przymusił... Janowa Szubartowska Matka z krwawemi łzami poczęła Sebestyana Syna, Barbarę Synową na Złotych 739 jako posagu... przyszli do Winiarni, kotłów, naczynia browarnego, dalej do spichlerza... żyli z sobą około lat 16... W Roku 1792 na Dniu 16 Miesiąca Czerwca wyrokiem Boskim gdy był chorobą złożony, przez sukcesorów z koni, wołów, dobytku, testamentem w połowicy... na Złotych 1675 gr 15 położonych, na Długach... Dłużników na złp 411... a na Długach u Żydów... złp 1100... reszta jest u Manie... Złotych 4000... nieruchomej... złp 7025 gr 15... Po zgonie Sebestyana w Roku 1793 [1792?] w pół roku... Jan Frankiewicz Młodzian wstępując w Małżeństwo z śp. Barbarą Szubartowską został Wdową y we wszystkie Dobra Szubartowskie... w Domostwo, Winiarnię, Spichlerz, oraz Pieniądze, Suknie, Naczynia Cynowe, Miedziane... Używał tey fortuny zacząwszy od Roku 1788 aż do Roku 1791 to jest przez Lat 3, zamiast więcej przy takiej fortunie przymnażać, to na... stracił...\n\n"
            "Dopisek na dole:\n"
            "Franciszkowi Dymkowi przeszłemu Parobkowi za zasługi: Czapek 1, sukni 2 po złp 10 — złp 17 gr 15; za parę Wołów — złp 9 (razem 26 złp 15 gr). Płótna na koszul dwie, spodni 3.\n"
            "Tomaszowi Dziadziakowi [Dziadkowi?] przed Bartłomiejem zasługi: koszul 2, sukni 2, bura kosz. 2, spodni 2, sukmana zatrzymana Roku 1791."
        ),
        "uwagi": "Kontynuacja skanu #100 (fol. 68r).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 102,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 69r",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Wykaz długów i wierzytelności",
        "osoby_i_podmioty": [
            "Wojciech Latosiewicz",
            "Dworka Symchowa",
            "Moszek Naftulewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Wojciechowa Ossyna [?]",
            "Berko Judkowicz",
            "Wojciech Nowak",
            "Błażej Chruścielewski",
            "Rubin Lewkowicz",
            "Abram Herszkowicz",
            "Izrael Łyskowicz",
            "Icek Łyskowicz",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Abram Aronowicz",
            "Rywka Dziewka",
            "Klasztor Kraśnicki",
            "Berek Leyzerowicz",
            "Jakób Gąska",
            "Szmul Łyskowicz",
            "Leybusiowa Żydówka",
            "Ela Pielaszkiewicz",
            "Icek Lewkowicz",
            "Moszek Abramowicz",
            "Judka Czapnik",
            "Leyba Gorzeladowski",
            "Hercykowa Leyzorowiczowa",
            "Oszyja Koniuszowicz [?]",
            "Ela Baran",
            "Icek Rabinowicz",
            "Wojciech Zaręba z Potoka",
            "Abrych Ziemski",
            "Tomasz Grądka z Suchyni",
            "Janowa Szubartowska",
            "Józef Florczuk [Florek?]",
            "Ela Żydkowicz [Zydkowicz?]"
        ],
        "kwoty_podatki": "Wypłaty wierzycielom z 9 VI 1793 r. (m.in. Nowak 746 złp, Chruścielewski 662 złp, Abram Herszkowicz 479 złp 2 gr, Klasztor 210 złp, Herszko Pawłowicz 122 złp 15 gr, Szmul Łyskowicz 113 złp 26 gr)",
        "opis_pozycji": "Transport Lateris z 9 czerwca 1793 r.: szczegółowy wykaz wypłat wierzycielom chrześcijańskim i żydowskim z masy Szubartowskiego i Frankiewicza.",
        "transkrypcja": (
            "fol. 69r. Transport Lateris. d. 9 Junii 1793.\n"
            "Wojciechowi Latosiewiczowi — 20 złp; Dworce Symchowey gotowych 12 złp; Moszkowi Naftulewiczowi — 12 złp; Herszkowi Pawłowiczowi różnemi sposobami — 122 złp 15 gr; Rywce Szmuklerce gotowemi y za trunek — 29 złp 12 gr; Wojciechowey Ossyney [?] Wdowie gotowemi y za drób — 20 złp; Berkowi Judkowiczowi gotowemi y za trunek — 32 złp 10 gr; Wojciechowi Nowakowi w tym kupna niwki — 746 złp; Błażejowi Chruścielewskiemu w tym kupna niwki — 662 złp; Rubinowi Lewkowiczowi winnemu od zboża — 5 złp; Abramowi Herszkowiczowi gotowemi y koniami sprzedanemi — 479 złp 2 gr; Izraelowi Łyskowiczowi od roboty kożucha y czapki — 4 złp 15 gr; Ickowi Łyskowiczowi co dał na czapki — 1 złp 22,5 gr; Berkowi Krawcowi na zastaw odzienia — 3 złp 16 gr; Dawidowi Beniusiewiczowi gotowemi y za trunek — 66 złp 5 gr; Herszkowi Krawcowi pożyczonych na zastawy — 72 złp 10 gr; Abramowi Kosymowiczowi gotowemi y za trunek — 70 złp; Moszkowi Naftulewiczowi za trunek — 12 złp 13 gr; Abramowi Aronowiczowi y Rywce Dziewce jego — 34 złp; Klasztorowi za talerzów bitych 20 po złp 10 gr 15 — 210 złp; Berkowi Leyzerowiczowi za trunek — 19 złp 3 gr; Jakóbowi Gąsce za owies y za czapki — 25 złp 22,5 gr; Szmulowi Łyskowiczowi gotowemi y za trunek — 113 złp 26 gr; Leybusiowey Żydówce za łój, śledzie, sól — 4 złp; Eli Pielaszkiewiczowi za trunek — 1 złp 15 gr; Ickowi Lewkowiczowi gotowemi y za trunek — 56 złp 15 gr; Moszkowi Abramowiczowi za tytoniu funt — 1 złp 2 gr; Judce Czapnikowi za trunek — 2 złp 15 gr; Ickowi Lewkowiczowi gotowemi y za trunek — 13 złp 12 gr; Leybie Gorzeladowskiemu za trunek — 15 złp; Hercykowey Leyzorowiczowey za trunek — 10 gr; Oszyi Koniuszowiczowi [?] za trunek — 9 złp 12 gr; Eli Baranowi za mięso — 3 złp; Ickowi Rabinowiczowi za trunek — 14 złp; Wojciechowi Zarębie z Potoka gotowych — 51 złp; Abrychowi Ziemskiemu za trunek — 2 złp 12 gr; Tomaszowi Grądce z Suchyni gotowemi — 72 złp; Janowey Szubartowskiey Matce za kasy y wieprzaka — 35 złp; Józefowi Florczukowi [Florkowi?] gotowemi y za trunek — 20 złp; Eli Żydkowiczowi [Zydkowiczowi?] pożyczonych — 4 złp 5 gr.\n"
            "d. 9 Junii 1793."
        ),
        "uwagi": "Pełna lista 40 wierzycieli z datą 9 VI 1793 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 103,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 69v (k. 134)",
        "data_rok": "1792",
        "data_szczegolowa": "1792",
        "kategoria": "Akta sądowe / Dekret licytacyjny",
        "osoby_i_podmioty": [
            "Jan Frankiewicz",
            "Barbara Frankiewiczowa",
            "Kacper [?]",
            "Janowa Szubartowska",
            "Błażej Chruścielewski",
            "Wojciech Kowalik"
        ],
        "kwoty_podatki": "Długi Frankiewiczów 3134 złp 19 gr",
        "opis_pozycji": "Dekret sądowy z 1792 r. w sprawie sprzedaży w drodze licytacji zastawionych fantów, niwek, ogrodu suliczyńskiego ze stodołą, domostwa w rynku i winiarni na spłatę długów Jana i Barbary Frankiewiczów (3134 złp 19 gr).",
        "transkrypcja": (
            "134. fol. 69v.\n"
            "A ponieważ będą jakowymkolwiek sposobem jako wyżej opisane długi przez Sławetnych Jana, Barbarę Frankiewiczów Małżonków zaciągnione na złp 3134 gr 19... a innego sposobu nieznalazłby z kąd by wyrażone długi kredytorom wypłacone były, tylko zastawne fanty, miedź, cyna przez Kacpra [?] do Żydówki... na licytacyą... podobnym sposobem y pozostałe nieobsiane gronta jako to Niwka Madejska, Wolakowska, Bańkowska, Słomkowska, Biegajowska, Ogród Suliczyński na którym stodoła stoi, na ostatek Domostwo w Rynku sytuowane y Winiarnia... podpadać mają pod licytacyą tak z fantów jako y z grontów, domostwa y winiarni, dopiero kredytorom dwiema ratami jedna o ś. Prokopie, druga na święty Jan w Roku teraźnieyszym 1792 przypadające... wypłacone bydź ma. Katolikom y Żydom którymkolwiek przez Sławetną Janową Frankiewiczową przyznane będą... bez juramentu wypłacone, zaś katolikom a nayosobliwiey Żydom... bez juramentów... Żydom podług taksy w żydowskiej bożnicy... gdyby kto tak z katolików jako y Żydów więcej... Stawał Błażej Chruścielewski z szwagrem Wojciechem Kowalikiem, ponieważ z odpisem... śp. Jana y Barbary Frankiewiczów małżonków mają liczne karty na kupno niwek... po sprzedaniu fantów, domostwa, winiarni, grontów, nayprzód weźmie się na deliberacyą względem śp. Janowey Frankiewiczowey przez zięcia [męża?] z miasta opuszczoney..."
        ),
        "uwagi": "Wskazuje szwagrostwo Błażeja Chruścielewskiego i Wojciecha Kowalika.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 104,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 70r (k. 135)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Taksa i licytacja fantów",
        "osoby_i_podmioty": [
            "Szymonka Żydówka",
            "Szmuklerka Żydówka",
            "Dawidowa Beniusiewiczowa",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Rywka Dziewka",
            "Szmul Żydowicz [Łyskowicz?]",
            "Icek Lewkowicz",
            "Żydówka Opatowska"
        ],
        "kwoty_podatki": "Suma taksy fantów 392 złp 5 gr (Szymonka 25, Szmuklerka 32/36, Dawidowa 49, Herszko Krawiec 69 + 9 złp 15 gr, Abram Kosymowicz 112, Rywka Dziewka 36, Szmul 70 złp 15 gr, Icek Lewkowicz 8 złp 15 gr, Opatowska 1 złp)",
        "opis_pozycji": "Taxa fantów niżej specyfikowanych z 9 czerwca 1793 r. — wycena zastawionych u wierzycieli żydowskich koralików, kontuszy, kapot, futer i naczyń miedzianych/cynowych (łącznie 392 złp 5 gr).",
        "transkrypcja": (
            "135. fol. 70r. Taxa Fantów niżej Specyfikowanych. d. 9 Junii 1793.\n"
            "U Szymonki Żydówki koralików drobnych sznurek 2, sztuk 37 — 25 złp.\n"
            "U Szmuklerki Żydówki kapota białogłowska sukna francuskiego, czarna, podszewką niebieską podszyta — 32 [36] złp.\n"
            "U Dawidowej Beniusiewiczowej czapka białogłowska... złota, spódnica kitajkowa zielona, misa cynowa, talerzy cynowych 3, półmisek 1, kociołek miedziany, lichtarz mosiężny — razem 49 złp.\n"
            "U Herszka Krawca kontusz zielony sukna morowego, spódnica partyzowa, koralików sznurek 1 sztuk 40, krzyżyk srebrny — razem 69 złp.\n"
            "U Abrama Kosymowicza żupan liskami podszyty sukna zielonego francuskiego (108), szabla w oprawie (2), byto [bity?] żelazne (2) — razem 112 złp.\n"
            "U Rywki Dziewki Abramowicza kontusz sukna zielonego... — 36 złp.\n"
            "U Szmula Żydowicza kapota białogłowska sukna seledynowego francuskiego (30), dzbanek miedziany (13,15), dzbanek mniejszy (11,5), kociołek (6), lej miedziany (4,15), garczek (3), kociołek miedziany (2,15) — razem 70 złp 15 gr.\n"
            "U Icka Lewkowicza kociołek miedziany (3,15), półmisków cynowych 2 (5) — razem 8 złp 15 gr.\n"
            "U Herszka Krawca gorset (4), czapka (4), sukna niebieskiego sztuczek (1,15) — razem 9 złp 15 gr.\n"
            "U Żydówki Opatowskiej czapka stara aksamitna — 1 złp.\n"
            "Summa — 392 złp 5 gr. d. 9 Junii 1793."
        ),
        "uwagi": "Szczegółowa taksa zastawów żydowskich.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 105,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 70v (k. 136)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Taksa nieruchomości",
        "osoby_i_podmioty": [
            "Jan Frankiewicz"
        ],
        "kwoty_podatki": "Taxa grontów 2400 złp (licytacja 2826 złp); Taxa domostwa 2530 złp (z reparacjami 3956 złp); Winiarnia 400 złp (405 złp); Suma 6756 / 6887 złp",
        "opis_pozycji": "Taksa i licytacja gruntów, domostwa (z wykazem kosztów reparacji) oraz winiarni ze spichlerzykiem i studnią (1793 r.).",
        "transkrypcja": (
            "136. fol. 70v. Taxa Grontów.\n"
            "Niwki Słomkowskiej — 400 (zalicytowana 488); Niwki Bańkowskiej — 200 (203); Niwki Wolakowskiej — 500 (530); Niwki Madejskiej — 250 (nielicytowana); Niwki Marszałkowskiej — 700 (724); Ogrod Suliczyński z Płotami — 200 (36); Stodoła o dwóch zapolach z komorą — 150. Summa — 2400 (zalicytowane 2826 złp).\n"
            "Taxa Domostwa: izba murowana ze trzema oknami, z komorą drewnianą, z sienią, dwiema piwnicami, komin murowany, izdebka z alkierzem — 2530 złp (z reparacjami murarskimi, ciesielskimi i stolarskimi: 3336 + 620 = 3956 złp).\n"
            "Taxa Winiarni: winiarnia z spichlerzykiem, z studnią y placem, na którym te budynki stoją — 400 złp (zalicytowana 405 złp), gdy Jan Frankiewicz...\n"
            "Podsumowanie u dołu: Rola 2826, Domostwo 3956, Winiarnia 405 — razem 6887 [6756] złp."
        ),
        "uwagi": "Brudnopis taksy nieruchomości; czystopis na fol. 72r (#107).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 106,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 71r",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Inwentarz ruchomości i czynszów",
        "osoby_i_podmioty": [
            "Jan Frankiewicz",
            "Barbara Frankiewiczowa"
        ],
        "kwoty_podatki": "Fanty 215 złp (120 złp); Pola sprzedane Frankiewiczowi (czynsz 121 złp); Zboże i ruchomości",
        "opis_pozycji": "Dwukolumnowy brudnopis rejestru rzeczy po Frankiewiczach (koraliki, odzież, cyna, miedź), wykaz czynszów z pól sprzedanych Frankiewiczowi (121 złp) oraz spis zboża (9 VI 1793 r.).",
        "transkrypcja": (
            "fol. 71r. Regestr Rzeczy. d. 9 Junii 1793.\n"
            "[Kolumna lewa]: Koralików nitek dwie z krzyżykiem srebrnym — 35; Kapota sukna kaperowego — 36; Misa cynowa, talerzy cynowych 2, garczek miedziany — 25; Spódnica — 20; Kontusz zielony — 45; Kapota seledynowa — 30; Ley miedziany — 5; Gorset persinowy — 4 złp 15 gr (razem 215 / 120). Suknia... wzięła Frankiewiczowa.\n"
            "Pola sprzedane Frankiewiczowi (czynsz złp): z Niwki Słomkowskiej 21 złp 9 gr; z Niwki Madejskiej 10; z Niwki Marszałkowskiej 27; z Niwki Bańkowskiej 9 złp 15 gr; zadatku na winiarnię 54 — razem 121 złp.\n"
            "Zboże: pszenicy kop 2, owsa parzystych 5, żyta w ziarnie... korcy 5, jęczmienia korcy 2, owsa kopa 1, siana 6.\n"
            "[Kolumna prawa]: Czapka, spódnica, lichtarz mosiężny, kontusz zielony zblakowany, jupka lisami podszyta, dzbanek miedziany, dzbanek mniejszy, panew miedziana, garczek miedziany, krypa, zamek poszedł na taksę, kapotka popielata, żupan zielony przechodzony. Adnotacja: ten orobek Frankiewiczowej."
        ),
        "uwagi": "Czystopis tego rejestru znajduje się na fol. 74r (#111).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 107,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 72r (k. 139)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Taksa i licytacja majątku (czystopis)",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Paweł Ostryński [Ostrzyński?]",
            "Andrzej Potębski [Potrębski?]",
            "Jakób Bożek",
            "Jakób Wiśniewski [?]",
            "Andrzej Baraniewicz",
            "Michał Tokarski",
            "Szymon Brudkowski",
            "Antoni Gąska",
            "Jakób Gąska",
            "Rabin [Kraśnicki]",
            "Paszkiewicz [Józef]",
            "Pielaszkiewicz [Walenty]",
            "Szydłowski [Piotr]",
            "Nowak [Wojciech]",
            "Jakób Baraniewicz",
            "Błażej Chruścielewski",
            "Ela Bliźniowa [?] Żydówka",
            "Paweł Pielach",
            "Józef Chruścielewski"
        ],
        "kwoty_podatki": "Domostwo taksowane 3956 złp (Jakób Gąska daje 4000, Rabin daje 4050); Winiarnia 400 złp (405 złp); Grunta: 500, 243, 540, 370, 733, 415; Fanty 25–45 złp 15 gr",
        "opis_pozycji": "Czystopis rejestru domostwa, winiarni, gruntów i fantów po zmarłym Sebastianie Szubartowskim z 9 czerwca 1793 r., z listą 8 przysięgłych taksatorów oraz wynikami licytacji.",
        "transkrypcja": (
            "139. fol. 72r.\n"
            "Regestr Domostwa, Winiarni, Grontów, do tego... pozostałych... po Zmarłym Sebestyanie Szubartowskim... przytym y Jana Frankiewicza z Miasta... Spisany d. 9 Miesiąca Czerwca Roku 1793.\n"
            "Nayprzód Taxa Domostwa powtórna przez Poprzysiężonych niżej Wyrażonych Taxatorów: Dawne mury z piwnicami 620, teraźnieysze mury stawiane 1000, drewniana izdebka z alkierzem, komorą, z całym dachem 1900, plac na którym to domostwo stoi 220, drzwi, okien, szafa, szkło, blachy, zamki, zawiasy — razem 3956 złp.\n"
            "Jakób Gąska daie złp 4000. Rabin daie złp 4050.\n"
            "Taksatorowie: Paweł Ostryński [Ostrzyński?], Andrzej Potębski [Potrębski?], Jakób Bożek Malarz, Jakób Wiśniewski [?] Ślusarz, Andrzej Baraniewicz Kowal, Michał Tokarski Stolarz, Szymon Brudkowski, Antoni Gąska Cieśla.\n"
            "Winiarnia z studnią — 400 (zalicytowana złp 405 Szatna [?]).\n"
            "Taxa Grontów: Niwka Słomkowska 400 (500 Paszkiewicz); Niwka Bańkowska 200 (243 Pielaszkiewicz); Niwka Wolakowska 500 (540 Szydłowski); Niwka Madejska 250 (370 Paszkiewicz); Niwka Marszałkowska 700 (733 Nowak); Ogród Suliczyński 200; Stodoła 150 (415 Paszkiewicz); Ogród w posagu od Busiów Frankiewiczowej dany 150 (do decyzyi podany).\n"
            "Taxa Fantów: korali nitek dwie z krzyżykiem 25 (sprzedane Jakóbowi Baraniewiczowi 35); kapota sukna kaperowego 32 (Błażejowi Chruścielewskiemu 36); misa, półmiski, talerze, garnuszek, kociołek 20 złp 15 gr (Błażejowi Chruścielewskiemu 25 złp 18 gr); spódnica partyzowa 24 (Ela Bliźniowa [?] Żydówka 24); kontusz zielony 36 (Paweł Pielach 45 złp 15 gr); kapota seledynowa 30 (Józef Chruścielewski 36).\n"
            "d. 9 Junii 1793."
        ),
        "uwagi": "Cenna lista 8 rzemieślników kraśnickich jako taksatorów miejskich.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 108,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 72v (k. 140)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości",
        "osoby_i_podmioty": [
            "Jakób Gąska",
            "Wojciechowa Nowakowa",
            "Józef Paszkiewicz",
            "Potokiewicz [Potkiewicz?]",
            "Frankiewiczowa",
            "Wojciech Nowak",
            "Wojciech Kępa",
            "P. Ruciński"
        ],
        "kwoty_podatki": "Wyceny ruchomości 1–108 złp (m.in. Jakub Gąska 5 złp, Nowakowa 4 złp 15 gr, Paszkiewicz 120 złp, Potkiewicz 12 złp, Nowak/Frankiewiczowa 26 złp)",
        "opis_pozycji": "Dalsze opisanie wszelkich rzeczy (naczynia miedziane, odzież, obrazy, meble, narzędzia oraz ruchomości u Wojciecha Nowaka i Wojciecha Kępy) z adnotacjami o sprzedaży i nabywcach.",
        "transkrypcja": (
            "140. fol. 72v. Dalsze Opisanie Wszelkich Rzeczy.\n"
            "Kociołek miedziany (4 złp 8 gr — sprzedany Jakóbowi Gąsce 5 złp); gorset persinowy (4 — Wojciechowey Nowakowey 4 złp 15 gr); suknia sukienna Frankiewiczowa wzięła; czapka (24 — jest); kociołek miedziany, żupan, szabla, dzbanki, panew, gorset, żupan zielony (12 — sprzedany Potokiewiczowi [Potkiewiczowi?] 12); stół z łańcuchami, ławy, obrazy (św. Wincenty, N.P. Częstochowska, św. Rozalia, Pan Jezus na krzyżu — sprzedała Frankiewiczowa Żybie [?]).\n"
            "U Wojciecha Nowaka: pierzynka (10 — sprzedana Żydówce 10), misek glinianych 4, prochu... (18 — Kowalowa zapłaciła; adnotacja o potrzebach Frankiewiczowej 26 złp).\n"
            "U Wojciecha Kępy: przodek wozu szybowanego (12), jęczmienia miary kor. 2 (19), żyta jarego kor. 1 (12), owsa kor. 1 (6), pierzynka, poduszka, spódnica sukienna (5), bron żelaznych 2 (3 złp 15 gr).\n"
            "Podpis na marginesie: P. Ruciński, Gąska."
        ),
        "uwagi": "Czystopis na fol. 74v (#112) oraz #121.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 109,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 73r (k. 141)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości",
        "osoby_i_podmioty": [
            "Wojciech Buś [Brat]",
            "Jakób Gąska",
            "Leśniowski",
            "Wincenty Paszkiewicz",
            "Walenty Pielaszkiewicz",
            "Frankiewiczowa"
        ],
        "kwoty_podatki": "Zamek sprzedany Paszkiewiczowi 8 złp; szkaplerz Leśniowskiemu 4 złp; cęgi Pielaszkiewiczowi 6 złp; heble i żelazo sprzedane taksatorom 15 złp + 10 złp + 15 złp",
        "opis_pozycji": "Dalsze opisanie rzeczy u Wojciecha Busia Brata i Jakóba Gąski (pszczoły, szkaplerze, kowadło, statki drobne i narzędzia stolarskie/kowalskie).",
        "transkrypcja": (
            "141. fol. 73r. Dalsze Opisanie Rzeczy.\n"
            "Beczek dębowych kapustnych 2, fasa sosnowa (razem 70 złp 15 gr).\n"
            "U Wojciecha Busia Brata: kapuza białogłowska, obraz ś. Augustyna, poduszka, kaftan futrem podszyty zderelowany.\n"
            "U Jakóba Gąski: pszczół pni 2 (24), przyrobek tych (6), pustych pniów 11 (6); szkaplerzy srebrem przerabianych par 2 (3 — sprzedane Leśniowskiemu za 4 złp); obrączka złota (12); zameczek z wierzchu miedziany (1 — Wincenty Paszkiewicz kupił za 8 złp); koralików sznurek (3); futro zielone podłe (12); sześć kawałków żelaza z kół (6 — przyznał Jakób Gąska); kawał sznuru (6); obcęgi małe do drutu (6 — Walenty Pielaszkiewicz 6); oś poślednia (1); radło, lży, szwasty, drabiny; obrazów 2 (ś. Tekli y ś. Antoniego).\n"
            "Statki Różne Drobne: sworzeń żelazny (10), ryfa (6), piłka ręczna (dała Frankiewiczowa), heble sprzedane taksatorom (15 + 15), żelazo drobne sprzedane taksatorom (15), kłybra żelazna (12), żyto starej miary kor. 2,5 (33)."
        ),
        "uwagi": "Występuje Wojciech Buś Brat (brat Barbary z Busiów!).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 110,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 73v (k. 142)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Zestawienie zbiorcze taksy i licytacji",
        "osoby_i_podmioty": [
            "Frankiewiczowa [Barbara z Busiów]"
        ],
        "kwoty_podatki": "Summa Taksy 7511 złp; Summa Licytacyi 7256 złp; Percepta pieniężna 246 złp 18 gr + czynsz 87 złp + zadatek 54 złp",
        "opis_pozycji": "Specyfikacja sumy taksy (7511 złp) i licytacji (7256 złp) domostwa, winiarni, gruntów i fantów oraz percepty pieniężnej.",
        "transkrypcja": (
            "142. fol. 73v.\n"
            "Specyfikacya Summy nayprzód Domostwa, Winiarni, Grontów y niektórych Rzeczy...:\n"
            "Domostwo otaksowane — 3956 (zalicytowane 4050);\n"
            "Winiarnia taksowana — 400 (zalicytowana 408);\n"
            "Gronta otaksowane — 2550 (zalicytowane 2801);\n"
            "Tylko Ogród w Posagu od Busiów Frankiewiczowey dany nie iest licytowany;\n"
            "Fanty y wszelkie rzeczy taksowane — 605.\n"
            "Summa Taksy — 7511 złp. Summa Licytacyi prócz rzeczy niżej sprzedanych — 7256 złp.\n"
            "Percepta Pieniężna: za niektóre rzeczy sprzedane 246 złp 18 gr; czynszu z pól za rok 92 — 87 złp; zadatku na winiarnię — 54 złp."
        ),
        "uwagi": "Potwierdza pochodzenie Barbary z rodziny Busiów.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 111,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 74r (k. 143)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Inwentarz ruchomości (czystopis)",
        "osoby_i_podmioty": [
            "Frankiewiczowa",
            "P. Ruciński",
            "Jakób Gąska",
            "Leyba Gorzeladowski",
            "Szydłowski",
            "Mikołaj Zięba"
        ],
        "kwoty_podatki": "Suma sprzedanych rzeczy 210 złp 20 gr (m.in. 35, 36, 25, 20, 45 złp 15 gr, 36, 5, 4 złp 15 gr, zamek 120 gr)",
        "opis_pozycji": "Czystopis rejestru wszystkich rzeczy po Frankiewiczach pozostałych z 9 czerwca 1793 r., z podpisami P. Rucińskiego i Jakóba Gąski.",
        "transkrypcja": (
            "143. fol. 74r.\n"
            "Regestr Spisanych Wszelkich Rzeczy po Frankiewiczach pozostałych. d. 9 Junii 1793.\n"
            "Koralików 2 z krzyżykiem srebrnym — sprzedane 35; kapota sukna kaperowego — 36; misa, półmiski, talerze, garnuszek, kociołek — 25; spódnica partyzowa — 20; kontusz zielony — 45 złp 15 gr; kapota seledynowa — 36; lej miedziany — 5; gorset persinowy — 4 złp 15 gr; suknia, czapka, spódnica, kontusz, jupka — wzięła Frankiewiczowa; dzbanki, panew, garczek, kociołek; zamek o dwóch fołach — 120 gr; kapota popielata w Polichnie przez Szydłowskiego; żupan zielony przechodzony; bekiesa u Leyby w Gorzeladowie; kufer, stolik, pasyka, stoły, obrazy u Mikołaja Zięby (sprzedała Frankiewiczowa). Suma: 210 złp 20 gr.\n"
            "Podpisy: P. Ruciński, J. Gąska. d. 9 Junii 1793."
        ),
        "uwagi": "Czystopis strony #106.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 112,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 74v (k. 144)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości (czystopis)",
        "osoby_i_podmioty": [
            "Wojciech Nowak",
            "Frankiewiczowa",
            "Wojciech Kępa",
            "Wojciech Buś [Brat]",
            "Jakób Gąska"
        ],
        "kwoty_podatki": "Wykaz rzeczy u Nowaka (w tym 26 złp Frankiewiczowej), Kępy, Busia i Gąski",
        "opis_pozycji": "Czystopis dalszego opisania rzeczy znajdujących się u Wojciecha Nowaka, Wojciecha Kępy, Wojciecha Busia i Jakóba Gąski.",
        "transkrypcja": (
            "144. fol. 74v. Dalsze Opisanie Rzeczy.\n"
            "U Wojciecha Nowaka: pierzynka, misek glinianych 3, prochu... (na to wszystko za żywota Frankiewiczowa po kilka razy na różne potrzeby i na płótno na koszule wzięła złp 26).\n"
            "U Wojciecha Kępy: przodek wozu, jęczmienia kor. 2, żyta jarego kor. 1, owsa kor. 1, pierzynka, poduszka, spódnica, bron 2, beczek 2, fasa sosnowa.\n"
            "U Wojciecha Busia: kapuza białogłowska, obraz ś. Augustyna, poduszka, kaftan.\n"
            "U Jakóba Gąski: pszczół pni 2, przyrobek, pniów pustych 5, szkaplerze, obrączka złota, zameczek, koraliki, futro, żelazo, obcęgi, oś, radło, lży, obrazy ś. Antoniego y ś. Tekli (jeden zapłacony, drugi darowany Frankiewiczowej za 10 złp).\n"
            "Statki Różne Drobne: sworzeń, ryfa, piłka, heble, dłuta, świdry."
        ),
        "uwagi": "Czystopis odpowiadający #108/#109.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 113,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 75r (k. 145)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Inwentarz i bilans percepty",
        "osoby_i_podmioty": [
            "Frankiewiczowa",
            "Stary Frankiewicz",
            "Pan Boguta",
            "Babka Ołsyna [?]",
            "Jakób Gąska"
        ],
        "kwoty_podatki": "Czynsz z pól za 1792 r. 121 złp; sprzedane fanty 216 złp 20 gr; Suma percepty 337 złp 20 gr; Suma ekspensy 101 złp 22 gr; W kasie 235 złp 28 gr",
        "opis_pozycji": "Dokończenie spisu statków drobnych oraz bilans czynszów z pól za 1792 r., sprzedaży fantów i ekspensów, podpisany krzyżykiem przez Jakóba Gąskę 9 czerwca 1793 r.",
        "transkrypcja": (
            "145. fol. 75r. Dalsze Opisanie Drobnych Statków.\n"
            "Korba żelazna, sanie, wrzeciono, warhoł, drut, ryfki, skrzynka do siewania (u Starego Frankiewicza), kutel do żelaza (u Starego Frankiewicza), pasyjka, rzemienie, kłybra, klamka, poprzeczki u Pana Boguty, żyta starej miary kor. 2,5.\n"
            "Czynszu z Pól za Rok 1792: z Niwki Słomkowskiej 21 złp 9 gr, z Niwki Madejskiej 10, z Niwki Marszałkowskiej 27, z Niwki Bańkowskiej 9 złp 15 gr, zadatku na winiarnię 54 — Summa 121 złp.\n"
            "Za sprzedane fanty czyni summy 216 złp 20 gr. Summa percepty — 337 złp 20 gr.\n"
            "Expens tey Percepty: za chleba 6 na prowiant 24 gr, dymowego wrześniowego ani 92 — 6 złp, Ołsynej [?] babie y córce za żniwo 20 złp, czynszu z grontów za rok 93 — 17 złp 6 gr, Frankiewiczowa wybrała 51 złp 10 gr, za chleba dwoje na prowiant 12 gr, dymowego marcowego 93 anni 6 złp. Summa expensy — 101 złp 22 gr.\n"
            "Należy w kasie złp 235 gr 28.\n"
            "Na ten Regestr ze wszystkiem jako nieumiejętny Pisma znakiem krzyża s. podpisuię Jakób Gąska †. d. 9 Junii 1793."
        ),
        "uwagi": "Jakób Gąska niepiśmienny — podpis znakiem krzyża.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 114,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 76r",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Akta sądowe / Bilans i klauzula delegata",
        "osoby_i_podmioty": [
            "Babka Ołsyna [?]",
            "Barbara z Busiów Szubartowska Frankiewiczowa",
            "Jakób Gąska",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "J. Przyłuski"
        ],
        "kwoty_podatki": "Summa Expensy 101 złp 22 gr; Depozyt w kasie 235 złp 28 gr",
        "opis_pozycji": "Czystopis ekspensy pieniędzy (101 złp 22 gr) i depozytu (235 złp 28 gr) u opiekuna Jakóba Gąski, z klauzulą złożenia sądownie 9 czerwca 1793 r. podpisaną przez delegata J. Przyłuskiego.",
        "transkrypcja": (
            "fol. 76r. Expens Pieniędzy.\n"
            "Za chleba 6 po gr 4 na prowiant do Chełma — 24 gr; dymowego wrześniowego za Frankiewicza w roku 92 z domostwa — 6 złp; babie ubogiej Ołsynej [?] y córce jej naturalnie przynależących gotowych od Frankiewiczów zdawna przyznanych — 20 złp; czynszu do Skarbu Pańskiego z grontów Frankiewiczowych — 17 złp 6 gr; Frankiewiczowa jako Jakób Gąska przyznaje przez tegoż różne czasy wybrała — 51 złp 10 gr; za chleba dwoje do Lublina na prowiant — 12 gr; dymowego marcowego z domostwa za rok 93 — 6 złp. Summa Expensy — 101 złp 22 gr.\n"
            "Ta expens czyniona przez ręce M. Jakóba Gąski jako opiekuna, przy którym pieniędzy prócz powyższej expensy znaydować się powinno złp 235 gr 28.\n\n"
            "Regestr ninieyszy z drugim przyszytym oraz sądowe kart dwie mają w czasie spraw między Sukcessorami niegdy śp. Sebestyana Szubartowskiego Wóyta Kraśnickiego z jednej, a Wierzycielami Jana Frankiewicza i Barbarą z Busiów pierwszego małżeństwa pomienionego Szubartowskiego, powtórnego zaś Jana Frankiewicza żony z drugiej strony, d. 9 Czerwca roku 1793 sądownie składany podpisuie się J. Przyłuski mpp qua Delegatus."
        ),
        "uwagi": "Kluczowy dowód genealogiczny: Barbara z Busiów była żoną 1° voto Sebastiana Szubartowskiego (wójta kraśnickiego), 2° voto Jana Frankiewicza.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 115,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 78r (k. 151)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Akta sądowe / Dekret wierzytelności",
        "osoby_i_podmioty": [
            "Tomasz Bańka",
            "Sebastian Szubartowski",
            "Błażej Chruścielewski",
            "Barbara Frankiewiczowa",
            "Jan Frankiewicz",
            "Tomasz Dziadziak [Dziadek?]",
            "Herszko Pawłowicz [Moszek Pawłowicz?]",
            "Icek Lewkowicz",
            "Abram Herszkowicz",
            "Izrael Łyskowicz",
            "Berek Judkowicz",
            "Berek Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz"
        ],
        "kwoty_podatki": "Chruścielewski 628 złp 18 gr + 35 złp 12 gr = 664 złp; Tomasz Dziadziak 26 złp 15 gr; Abram Herszkowicz 263 złp 15 gr (z 720 złp); Dawid Beniusiewicz 50 złp; Herszko Krawiec 50 złp; Abram Kosymowicz 40 złp",
        "opis_pozycji": "Dekret sądowy rozstrzygający roszczenia wierzycieli i sukcesorów w masie Szubartowskiego i Frankiewicza (strona 1: Bańka, Chruścielewski, Dziadziak, Abram Herszkowicz i wierzyciele żydowscy).",
        "transkrypcja": (
            "151. fol. 78r.\n"
            "...Uczciwego Tomasza Bańki, gdy... według testamentu śp. Sebestyana Szubartowskiego... Sławetnemu Błażejowi Chruścielewskiemu wójtowi teraźnieyszemu kraśnickiemu... za długi 628 złp 18 gr, tudzież za szynk... 35 złp 12 gr na potrzeby Frankiewiczów małżonków, nakazuje aby pomieniony Błażej rzetelność pomienionych kwot zaprzysiągł.\n"
            "Barbara Frankiewiczowa ma zaprzysiąc długi... za kwotę po odjęciu ekspensy...\n"
            "Tomaszowi Dziadziakowi [Dziadkowi?] za zasługi należy złp 26 gr 15 (17 złp 15 gr + 9 złp).\n"
            "Moszkowi [Herszkowi?] Pawłowiczowi... na listę bez zastawu i z zastawem złp 47 gr 9...\n"
            "Abramowi Herszkowiczowi na skrypt przez Frankiewicza po zejściu... na złp 720 dany, gdy się... nie ma wiadomości... postanawia aby tenże Abram z dwoma sąsiadami zaprzysiągł... należących mu złp 263 gr 15 (39 + 14,5 + 210 = 263,15).\n"
            "Izraelowi Łyskowiczowi złp 2; Berkowi Judkowiczowi złp 15 gr 10; Berkowi Krawcowi złp 3 gr 16; Dawidowi Beniusiewiczowi z 66 złp 5 gr na złp 50; Herszkowi Krawcowi z 72 złp 10 gr na złp 50; Abramowi Kosymowiczowi z 70 złp na złp 40."
        ),
        "uwagi": "Kontynuacja dekretu na fol. 78v (#116).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 116,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 78v",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Akta sądowe / Dekret wierzytelności",
        "osoby_i_podmioty": [
            "Szmul Łyskowicz",
            "Icek Lewkowicz",
            "Leyba Gorzeladowski",
            "Moszek Naftulewicz",
            "Oszyja Rymarz",
            "Ela Baran [Rzeźnik]",
            "Icek Rabinowicz",
            "Wojciech Zaręba",
            "Henryk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski",
            "W. Słupski",
            "Jakób Gąska",
            "Wojciech Nowak",
            "Agnieszka Nowakowa",
            "Jan Frankiewicz",
            "Barbara z Busiów Frankiewiczowa",
            "Maryanna z Bańków Szubartowska"
        ],
        "kwoty_podatki": "Szmul Łyskowicz 45 złp; Icek Lewkowicz 20 i 8 złp; Leyba 15 złp; Ela Baran 2 złp 15 gr; Rabinowicz 9 złp; Zaręba 90 złp; Ziemski 1 złp 15 gr; Grądka 72 złp; Ryzikowski 10 złp; Słupski 32 złp; Gąska 25 złp 22 gr; Nowakowie 769 złp (710 + 59); 22 obrazy 17 złp 15 gr",
        "opis_pozycji": "Dalszy ciąg dekretu sądowego z 1793 r.: rozstrzygnięcie pretensji kolejnych wierzycieli (Szmul Łyskowicz, Nowakowie na 769 złp z karty z 1791 r.) oraz spis 22 obrazów do licytacji.",
        "transkrypcja": (
            "fol. 78v.\n"
            "Szmulowi Łyskowiczowi z 113 złp na złp 45 po przysiędze.\n"
            "Ickowi Lewkowiczowi 20 złp i 8 złp; Leybie Gorzeladowskiemu 15 złp za kapotę; Moszkowi Naftulewiczowi 6 złp; Oszyi Rymarzowi odrzucona; Eli Baranowi Rzeźnikowi 2 złp 15 gr; Ickowi Rabinowiczowi 9 złp; Wojciechowi Zarębie 90 złp; Henrykowi Ziemskiemu 1 złp 15 gr; Tomaszowi Grądce z Suchyni 72 złp; Józefowi Ryzikowskiemu 10 złp; W. Słupskiemu 32 złp; Jakóbowi Gąsce 25 złp 22 gr.\n"
            "Uczciwym Wojciechowi y Agnieszce Nowakom małżonkom podług karty w roku 1791 d. 14 Lipca przez Jana Frankiewicza y Barbarę z Busiów małżonków podpisanej na złp 710 oraz pożyczonych 59 złp (razem 769 złp) przy Maryannie z Bańków Janowej Szubartowskiej w Urzędzie Kraśnickim... ma Wojciech Nowak zaprzysiąc, iż mu sumy złp 769 sprawiedliwie należy.\n"
            "22 obrazów po Szubartowskim na płótnie malowanych (ś. Antoni, ś. Wincenty, ś. Jan, Częstochowska, Pan Jezus) za złp 17 gr 15 — te obrazy pójdą na licytacyą."
        ),
        "uwagi": "Podaje imię żony Wojciecha Nowaka (Agnieszka) oraz datę karty dłużnej 14 VII 1791 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 117,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 79r (k. 153)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-09",
        "kategoria": "Taksa i licytacja majątku (czystopis II)",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Paweł Ostryński [Ostrzyński?]",
            "Andrzej Potębski [Potrębski?]",
            "Jakób Bożek",
            "Jakób Wiśniewski [?]",
            "Andrzej Baraniewicz",
            "Michał Tokarski",
            "Szymon Brudkowski",
            "Antoni Gąska",
            "Jakób Gąska",
            "Rabin [Kraśnicki]",
            "Paszkiewicz [Józef]",
            "Walenty Pielaszkiewicz",
            "Szydłowski [Piotr]",
            "Nowak [Wojciech]",
            "Jakób Baran",
            "Błażej Chruścielewski",
            "Ela Bliźniowa [?] Żydówka",
            "Paweł Pielach",
            "Józef Chruścielewski"
        ],
        "kwoty_podatki": "Domostwo 3956 złp (Gąska 4000, Rabin 4050); Niwki: Słomkowska 500, Bańkowska 243, Wolakowska 540, Madejska 370, Marszałkowska 733, Stodoła 415, Winiarnia 405",
        "opis_pozycji": "Drugi czystopis rejestru domostwa, winiarni, gruntów i fantów z 9 czerwca 1793 r., podający pełne imiona nabywców niwek (m.in. Walenty Pielaszkiewicz) i fantów.",
        "transkrypcja": (
            "153. fol. 79r.\n"
            "Regestr Domostwa, Winiarni, Grontów... pozostałych po zmarłym Sebestyanie Szubartowskim... d. 9 Miesiąca Czerwca 1793.\n"
            "Domostwo — 3956 złp (Jakób Gąska daie złp 4000, Rabin daie złp 4050).\n"
            "Taksatorowie: Paweł Ostryński, Andrzej Potębski, Jakób Bożek Malarz, Jakób Wiśniewski Ślusarz, Andrzej Baraniewicz Kowal, Michał Tokarski Stolarz, Szymon Brudkowski, Antoni Gąska Cieśla.\n"
            "Gronta: Niwka Słomkowska 500 Paszkiewicz; Bańkowska 243 Walenty Pielaszkiewicz; Wolakowska 540 Szydłowski; Madejska 370 Paszkiewicz; Marszałkowska 733 Nowak; Ogród Suliczyński 200; Stodoła 415 Paszkiewicz; Winiarnia 405.\n"
            "Taxa Fantów: korale (Jakób Baran 35); kapota (Błażej Chruścielewski 36); cyna (Błażej Chruścielewski 25 złp 18 gr); spódnica (Ela Bliźniowa Żydówka 24); kontusz (Paweł Pielach 45 złp 15 gr); kapota (Józef Chruścielewski 36); lej (Jakób Gąska 5); gorset (Wojciech Nowak 4 złp 15 gr); żupan (100 — w 800 Szubartowskiey)."
        ),
        "uwagi": "Drugi egzemplarz czystopisu z fol. 72r (#107).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 118,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 79v (k. 154)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości (czystopis II)",
        "osoby_i_podmioty": [
            "P. Ruciński",
            "Józef Frankiewicz",
            "Jakób Gąska",
            "Frankiewiczowa",
            "Wojciech Nowak",
            "Wojciech Kępa",
            "Wojciech Buś [Brat]",
            "Szydłowski"
        ],
        "kwoty_podatki": "Kociołek 4 złp 5 gr; Józef Frankiewicz 12 złp; Frankiewiczowa 26 złp; adnotacja o ogrodzie Busiów",
        "opis_pozycji": "Drugi czystopis dalszego opisania ruchomości z adnotacją o ogrodzie w posagu od Busiów oraz wzmianką o Józefie Frankiewiczu i P. Rucińskim.",
        "transkrypcja": (
            "154. fol. 79v. Dalsze Opisanie Wszelkich Rzeczy.\n"
            "Kociołek, dzbanki, panew, czapka, żupan, szabla (P. Ruciński 405, Józef Frankiewicz 12, Jakób Gąska zapłacił); obrazy (sprzedała Frankiewiczowa Żybie).\n"
            "U Wojciecha Nowaka (wzięła na różne potrzeby złp 26), u Wojciecha Kępy (Szydłowski), u Wojciecha Busia Brata, u Jakóba Gąski.\n"
            "Dopisek na dole: A ponieważ wyżej wyrażonego ogrodu w posagu od Busiów... do decyzyi podany."
        ),
        "uwagi": "Drugi czystopis odpowiednika fol. 72v (#108).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 119,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 80r (k. 155)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości (czystopis II)",
        "osoby_i_podmioty": [
            "Jakób Gąska",
            "Walenty Pielaszkiewicz",
            "Frankiewiczowa",
            "Pan Boguta"
        ],
        "kwoty_podatki": "Taksatorowie 45 złp + 40 złp; solitum 15 gr; ogród od Busiów 150 złp",
        "opis_pozycji": "Drugi czystopis spisu ruchomości u Jakóba Gąski i statków drobnych z dopiskiem o ogrodzie od Busiów (150 złp).",
        "transkrypcja": (
            "155. fol. 80r. Dalsze Opisanie.\n"
            "Przyrobek, szkaplerze (sprzedane 4 złp), obrączka (12), zameczek (sprzedany za 6), koraliki, futro, żelazo, obcęgi (6 złp), oś (u Jakóba Gąski), radło, obrazy.\n"
            "Statki Różne Drobne: sworzeń, ryfa, heble (zalicytowane 45 złp, 40 złp), piłka, świdry, żelazo (solitum gr 15), żyto starej miary kor. 2,5 (33).\n"
            "Dopisek na dole: Item Ogród jeden w Posagu od Busiów Frankiewiczowej dany, nie wszedł w opis powyższych gruntów, wartujący złp 150 do decyzyi podany."
        ),
        "uwagi": "Drugi czystopis odpowiednika fol. 73r (#109).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 120,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 81r",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości (czystopis II)",
        "osoby_i_podmioty": [
            "Frankiewiczowa",
            "Szydłowski",
            "Leyba Gorzeladowski",
            "P. Ruciński",
            "Jakób Gąska"
        ],
        "kwoty_podatki": "Pozycje 35, 36, 25, 20, 45 złp 15 gr, 36, 5, 4 złp 15 gr, zamek 120",
        "opis_pozycji": "Drugi czystopis rejestru rzeczy po Frankiewiczach pozostałych, podpisany przez P. Rucińskiego i Jakóba Gąskę.",
        "transkrypcja": (
            "fol. 81r. Regestr Spisanych Wszelkich Rzeczy po Frankiewiczach pozostałych.\n"
            "Koraliki (35), kapota (36), misa i talerze (25), spódnica (20), kontusz (45 złp 15 gr), kapota (36), lej (5), gorset (4 złp 15 gr), rzeczy wzięte przez Frankiewiczową, zamek (120), kapota w Polichnie przez Szydłowskiego, bekiesa u Leyby w Gorzeladowie, stoły i obrazy (sprzedała Frankiewiczowa). Podpisy: P. Ruciński, J. Gąska."
        ),
        "uwagi": "Drugi czystopis odpowiadający fol. 74r (#111).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 121,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 81v (k. 158)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz ruchomości (czystopis II)",
        "osoby_i_podmioty": [
            "Wojciech Nowak",
            "Frankiewiczowa",
            "Wojciech Kępa",
            "Wojciech Buś [Brat]",
            "Jakób Gąska"
        ],
        "kwoty_podatki": "Frankiewiczowa wzięła 26 złp",
        "opis_pozycji": "Drugi czystopis dalszego opisania rzeczy u Wojciecha Nowaka, Wojciecha Kępy, Wojciecha Busia i Jakóba Gąski.",
        "transkrypcja": (
            "158. fol. 81v. Dalsze Opisanie Wszelkich Rzeczy.\n"
            "U Wojciecha Nowaka: pierzynka, misek glinianych 5, prochu... (Frankiewiczowa wzięła złp 26).\n"
            "U Wojciecha Kępy: przodek wozu, jęczmień, żyto, owies, pierzynka, poduszka, spódnica, bron 2, beczek 2, fasa.\n"
            "U Wojciecha Busia: kapuza, obraz ś. Augustyna, poduszka, kaftan.\n"
            "U Jakóba Gąski: pszczół pni 2, przyrobek, pniów 5, szkaplerze, obrączka, zameczek, koraliki, futro, żelazo, obcęgi, oś, radło, obrazy (jeden sprzedała, drugi darowała), statki drobne."
        ),
        "uwagi": "Drugi czystopis odpowiadający fol. 74v (#112).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 122,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 82r (k. 159)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Inwentarz i bilans percepty (czystopis II)",
        "osoby_i_podmioty": [
            "Frankiewiczowa",
            "Stary Frankiewicz",
            "Pan Boguta",
            "Babka Ołsyna [?]"
        ],
        "kwoty_podatki": "Czynsz 121 złp; fanty 216 złp 20 gr; Summa percepty 337 złp 20 gr; Expens 101 złp 22 gr; W kasie 235 złp 28 gr",
        "opis_pozycji": "Drugi czystopis końca statków drobnych oraz bilansu czynszów za 1792 r. i sprzedaży fantów (337 złp 20 gr percepty, 101 złp 22 gr ekspensy, 235 złp 28 gr w kasie).",
        "transkrypcja": (
            "159. fol. 82r.\n"
            "Heble, dłuta, świdry, korba, skrzynka, kutel (u Starego Frankiewicza), pasyjka, rzemienie, kłybra, klamka, poprzeczki u Pana Boguty, żyto kor. 2,5.\n"
            "Czynszu z Pól za Rok 92: Słomkowska 21 złp 9 gr, Madejska 10, Marszałkowska 27, Bańkowska 9 złp 15 gr, winiarnia 54 — Summa 121 złp.\n"
            "Za sprzedane fanty — 216 złp 20 gr. Summa percepty — 337 złp 20 gr.\n"
            "Expens tey Percepty: chleb 24 gr, dymowe 6 złp, Ołsynej babie 20 złp, czynsz 17 złp 6 gr, Frankiewiczowa wybrała 51 złp 10 gr, chleb 12 gr, dymowe 6 złp — Summa expensy 101 złp 22 gr.\n"
            "Należy w kasie złp 235 gr 28."
        ),
        "uwagi": "Drugi czystopis odpowiadający fol. 75r (#113).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 123,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 82v (k. 160)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Rozliczenie licytacji i wypłat",
        "osoby_i_podmioty": [
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Kępa",
            "Wojciech Nowak",
            "Błażej Chruścielewski",
            "Tomasz Dziadziak",
            "Franciszek Dymek",
            "Wojciech Latosiewicz",
            "Dworka Symchowa",
            "Herszkowa Leyzorowiczowa",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz",
            "Buba",
            "Rywka Dziewka",
            "Klasztor Kraśnicki",
            "Berek Leyzerowicz",
            "Szmul Łyskowicz",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Icek Chasklowicz [?]",
            "Leyba Gorzeladowski",
            "Ela Rzeźnik",
            "Icek Rabinowicz",
            "Wojciech Zaręba",
            "Henryk Ziemski",
            "Tomasz Grądka",
            "Józef Ryzikowski",
            "P. Słupski",
            "Maryanna Piekarówna [Siekanówna?]",
            "Izrael Czapnik",
            "Piotr Szydłowski",
            "Tomasz Kędziora",
            "Bańkowie"
        ],
        "kwoty_podatki": "Rozliczenie kompensat za wylicytowane niwki (Szubartowska 88 złp do dopłaty, Kępa 164 złp 8 gr, Nowak 36/62 złp dopłaty, Chruścielewski 291 złp, Paszkiewicz 489 złp 20 gr, Pawłowicz 356 złp 4 gr) oraz wypłaty 1–10",
        "opis_pozycji": "Rozliczenie kompensat należności wierzycieli z cenami wylicytowanych przez nich niwek, winiarni i ogrodu oraz wykaz wypłat pozostałym wierzycielom (poz. 1–10).",
        "transkrypcja": (
            "160. fol. 82v.\n"
            "1mo. Janowey Szubartowskiey za kasę y wieprzaka 35, z domostwa 120 = 155; zalicytowała niwkę Bańkowską za 243 złp — do kasy dopłaca 88 złp.\n"
            "2do. Tomaszowi Bańce z niwki Bańkowskiej wypłacono 171 złp.\n"
            "3tio. Wojciech Kępa zalicytował niwkę Madejską za 370; po potrąceniu 205 złp 22 gr do kasy miejskiej dołożył 164 złp 8 gr.\n"
            "4to. Wojciechowi Nowakowi należy długu 769; zalicytował niwkę Marszałkowską za 733, dopłacono mu z kasy 36 [62] złp.\n"
            "5to. Błażejowi Chruścielewskiemu należy długu 664; zalicytował niwkę Wolakowską 540 y ogród Suliczyński ze stodołą 415 = 955; zostaje w kasie 291 złp.\n"
            "6to. Tomaszowi Dziadziakowi 24 złp, Tomaszowi [Franciszkowi] Dymkowi 25 złp, Wojciechowi Latosiewiczowi 20 złp.\n"
            "7mo. Dworce Symchowey i Herszkowey Leyzorowiczowey za futra 12 złp.\n"
            "8vo. Józef Paszkiewicz niwkę Słomkowską zalicytował za 500 złp; po potrąceniu należytości 12 złp zostaje w kasie 489 złp 20 gr.\n"
            "9no. Herszko Pawłowicz zalicytował winiarnię za 405; po potrąceniu 48 złp 26 gr zostaje w kasie 356 złp 4 gr.\n"
            "10. Rywce Szmuklerce 12, Berkowi Judkowiczowi 25, Abramowi z Biegajki 263 gr 15, Berkowi Krawcowi 3, Dawidowi Beniusiewiczowi 40, Herszkowi Krawcowi 50, Abramowi Kosymowiczowi 40, Moszkowi Naftulewiczowi 6, Bubie y Dziewce jego 32, Klasztorowi 210, Berkowi Leyzerowiczowi 5, Szmulowi Łyskowiczowi 45, Leybusiowej wdowie 4 gr 8, Ickowi Lewkowiczowi 20, Ickowi Chasklowiczowi [?] 8, Leybie Gorzeladowskiemu 15, Eli Rzeźnikowi 2 gr 15, Ickowi Rabinowiczowi 9, Wojciechowi Zarębie 90, Herszkowi Ziemskiemu 1 gr 15, Tomaszowi Grądce 72, Józefowi Ryzikowskiemu 10, P. Słupskiemu 32, Piekarównie [Siekanównie?] 5, Izraelowi Czapnikowi 2, Piotrowi Szydłowskiemu 25, Tomaszowi Kędziorze 8 gr 15, Bańkom 180."
        ),
        "uwagi": "Bardzo przejrzyste rozliczenie kompensat licytacyjnych.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 124,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 83r (k. 161)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-09-26",
        "kategoria": "Rejestr wpłat kasowych",
        "osoby_i_podmioty": [
            "Herszko Pawłowicz",
            "Józef Paszkiewicz",
            "Janowa Szubartowska",
            "Wojciech Kępa",
            "Błażej Chruścielewski",
            "Jakób Gąska",
            "Tomasz Łyskowski [?]"
        ],
        "kwoty_podatki": "Wpłaty do kasy 26 IX 1793: Pawłowicz 405, Paszkiewicz 500, Szubartowska 12 + 88, Kępa 164 złp 8 gr, Chruścielewski 291, Wolakowska 540, Gąska 2000 (winien 2050)",
        "opis_pozycji": "Regestr złożonych pieniędzy od kupujących grunta i domostwo z 26 września 1793 r.",
        "transkrypcja": (
            "161. fol. 83r. d. 26 7bris 1793.\n"
            "Regestr Złożonych Pieniędzy od kupujących grunta:\n"
            "Od Herszka Pawłowicza złożono — złp 405.\n"
            "Od JM. Józefa Paszkiewicza za niwkę Słomkowską — złp 500.\n"
            "Od Janowej Szubartowskiej za futro — złp 12.\n"
            "Od Wojciecha Kępy za niwkę Madejską — złp 164 gr 8.\n"
            "Od Błażeja Chruścielewskiego za stodołę i ogród — złp 291.\n"
            "Za niwkę Wolakowską — złp 540.\n"
            "Od Janowej Szubartowskiej za niwkę Bańkowską — złp 88.\n"
            "Na kupno domostwa Jakób Gąska dał — złp 2000 (zostaje winien złp 2050).\n"
            "[Dopisek po prawej]: Tomasz Łyskowski [?] w kasie złp 205 gr 22... 194... 418."
        ),
        "uwagi": "Data dzienna 26 września 1793 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 125,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 84r (k. 163)",
        "data_rok": "1793",
        "data_szczegolowa": "1793",
        "kategoria": "Podział spadku (schedy sukcesorów)",
        "osoby_i_podmioty": [
            "Franciszek Załaszowski [?]",
            "Maryanna [Szubartowska]",
            "Agnieszka [Szubartowska?]",
            "Sebastian [Szubartowski]",
            "Maciej [Szubartowski]",
            "Józef [Szubartowski]",
            "Apolonia Bańczyna [Bańkowa?]",
            "Petronella [?]"
        ],
        "kwoty_podatki": "Schedy: Franciszek 640 złp 17 gr; Maryanna 640 złp 29 gr; Agnieszka 427 złp 5 gr; Sebastian 427 złp 5 gr; Maciej 427 złp 5 gr; Józef 640 złp 17 gr; Apolonia Bańczyna 640 złp 17 gr; Suma ogólna 3643 złp 2 gr 12",
        "opis_pozycji": "Podział sched sukcesorów (7 działów spadkowych z domostwa, winiarni, niwek i gotówki na łączną sumę 3643 złp) z podpisami krzyżykami.",
        "transkrypcja": (
            "163. fol. 84r. Sukcessorom Sched:\n"
            "Franciszek Załaszowski [?]: z domostwa 378 gr 9, z winiarni 100, z niwki Słomkowskiej 102 gr 20, z gotowych 16 gr 18, z rzeczy 44 gr 20 — 640 złp 17 gr.\n"
            "Maryanna: z domostwa 377 gr 29, z niwki Wolakowskiej 140, z gotowych 15, z rzeczy 108 — 640 złp 29 gr.\n"
            "Agnieszka: z domostwa 397 gr 20, z niwki 17 gr 8, z rzeczy 12 gr 2 — 427 złp 5 gr.\n"
            "Sebestyan: z domostwa 316 gr 26, z niwki Madejskiej 100, z gotowych 10 gr 5 — 427 złp 5 gr.\n"
            "Maciej: z domostwa — 427 złp 5 gr.\n"
            "Józef: z domostwa — 640 złp 17 gr.\n"
            "Apolonia Bańczyna [Bańkowa?]: z domostwa — 640 złp 17 gr.\n"
            "Summa ogólna — 3643 złp 2 gr 12.\n"
            "Podpisy u dołu: Petronella ... †, Mar. ... syn †."
        ),
        "uwagi": "Kluczowy wykaz 7 działów spadkowych (sched).",
        "link_swa": SWA
    }
]

data.extend(part5_records)
with open('main_data_j22_part5.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j22_part5.json: {len(data)} rekordów (skany 1–{data[-1]['nr_skanu']}).")
