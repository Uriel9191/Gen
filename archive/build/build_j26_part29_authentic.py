#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 29 (skany #701-#725) — Pełna transkrypcja dyplomatyczna Jednostki 26
(fol. 343v-355r, lata 1733-1734, w tym dublet mikrofilmowy #723/#724).
Tworzy main_data_j26_part29.json na bazie main_data_j26_part28.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part28.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 700, f"Oczekiwano 700 skanów, jest {len(main_data)}"

part29_scans = [
    {
        "nr_skanu": 701,
        "pagina": "fol. 343v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Józef Godowski / Jozef Godowski], [Maryanka wdowa / Maryanka], [Paweł Wiatrek / Paweł Wiatrek], [Stanisław Deryda / Stanisław Deryda?], [Jan Rodzenek / Jan Rodzenek], [Franciszek Jazdzyk / Franciszek Jazdzyk], [Józef Zdyb / Jozef Zdyb]",
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie protestacji Józefa Godowskiego przeciw Maryance wdowie; zeznanie Stanisława Derydy z instancji Pawła Wiatrka o poszarpanie dziewczyny przez Jana Rodzenka; wyrok w sprawie Franciszka Jazdzyka przeciw Józefowi Zdybowi o skaleczenie źrebca rogiem sztychu, który zdechł (18 zł odszkodowania, 2 grzywny sądowi, 2 dni więzienia).",
        "kwoty": "18 zł, 2 grzywny",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ci zeby się z Maryanką rozprawił y rozsądził. Co się protestant powroci\n"
            "wszy na dekret w Dekrecie opisany iest nie przyznaie, krowę co wzięła Maryan\n"
            "ka protestantom nocnym sposobem przedała\n\n"
            "Actum Crasnicij Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 5ta post Festum\n"
            "Sancti Joanni Baptistae 1733 Anno\n"
            "Na Affektacyą Pawła Wiatrka wysłuchana iest Inkwizycyia\n"
            "U: Stanisław Deryda [Deryba?] że mię Swiadczył się Paweł Wiatrek łata\n"
            "mi się przyznał Jan Rodzenek, iako się miała by przyznać\n"
            "Jana Rodzenka Corka (ktory karał) Oco niewiedziałem\n"
            "na co się swiadczył alem go spytał oco Paweł Wiatrek powie\n"
            "dział ze iako posciła moia Dziewczyna alem od Jana Ro\n"
            "dzenka niesłyszałem tylko od Pawła Wiatrka Zona tegoż\n"
            "Derydy toż samo zeznała\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasni\n"
            "censi Feria 6ta post Festum Sancti Joannis Baptistae\n"
            "1733\n"
            "W sprawie y Akcyi między U: Franciszkiem Jazdzykiem Aktorem\n"
            "a Pozwanym U: Jozefem Zdybiem ato ratione Zrebka ktorego pozwa\n"
            "ny w rogu sztykiem skaleczył od ktorego Skaleczenia ten Zrebiec\n"
            "zdechł a nie z żadney szkody skaleczył alhoc by uczynił y s[zko]\n"
            "dę ten Zrebiec to by się powinien był uskarżyc anie kaliczyc\n"
            "Ktorego to Zrebca iako miał Wygoric poznawszy y do mug tego Zreb\n"
            "ca Aktor zawiozł, pozwany kłonicą bił mowiąc ze przyprawicie\n"
            "ze cię będę płacic niechay się ciebie na biie aż według powiesci\n"
            "Aktora Ociec pozwanego prawie na baty ku bedąc Chory on wy\n"
            "y zgromił Jego Sąd Ninieyszy Sprawy Między Stronami zwazy\n"
            "wszy y Widząc dobrze iaki Zrebiec był nakazuie aby dał\n"
            "pozwany Aktorowi zło: Nro 18 Sądowi Grzywien dwie y Więzienia\n"
            "pod podeciwoscią dwa dni siedziec ktorego niewynidzie aż się za\n"
            "ręczy na ktory Czas ma Oddac Aktorowi a Sądowi aby in instanti\n"
            "oddał"
        ),
    },
    {
        "nr_skanu": 702,
        "pagina": "fol. 344r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Kazimierz Tokarczyk / Kazimirza Tokarczyka], [Szymon Marszałek / Szymon Marszałek], [Jakub Zysko / Jakub Zysko], [Andrzej Sadowski / A. Sadowski], [Sebastyan Bartoszek / Sobestyan Bartoszek], [Wawrzyniec Tokarz / Wawrzyniec Tokarz], [Wojciech Tokarz / Woyciech Tokarz], [Marcinowa Wardężyna / Marcinowa Wardężyna], [Jan Rodzenek / Jan Rodzenek], [Paweł Wiatrek / Paweł Wiatrek]",
        "kategoria": "Wizja / Spór sądowy",
        "opis_pozycji": "Wizja kopaniny dwóch kawałków na ćwierci Wawrzyńca Tokarza i ogrodu przy rzece z instancji Kazimierza Tokarczyka (deputowani: Szymon Marszałek, Jakub Zysko, Andrzej Sadowski, Sebastyan Bartoszek — oszacowano 2 zł dla Wojciecha Tokarza i 3 lata siewu bez podatku, zakaz grodzenia ścieżki po wodę); poniżej adnotacja, że Marcinowa Wardężyna stawiła się dwukrotnie do przysięgi, lecz Jan Rodzenek i Paweł Wiatrek odeszli i słuchać jej nie chcieli.",
        "kwoty": "2 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Composito Jura\n"
            "to Crasnicensi Feria 3tia post Festum Sancti Petri\n"
            "et Pauli Apostolorum 1733 Ano\n"
            "Na Affektacyą Ucciwego Kazimirza Tokarczyka będąc z U\n"
            "rzędu deputowani Sławetni Mężowie Szymon Marszałek\n"
            "B: K: Jakub Zysko Ław: A: Sadowski Pisarz, U: So\n"
            "bestyan Bartoszek na Visią Kopaniny dwoch kawałkow na\n"
            "Cwierci Nieb: Wawrzynca Tokarza ktorą Cwierc zasiewa\n"
            "Sław: Woyciech Tokarz na tey Cwierci Kazimirz Tokarczyk\n"
            "wyciął dwa kawałki za ktorą Kopaninę wyżey wyrażeni\n"
            "Mężowie uznali aby dał Woyciechowi Tokarzowi zło: Nro 2\n"
            "a tę kopaninę iako wykopał aby przez lat trzy zasiewał\n"
            "bez wszelkiego podatku iako Dworskiego Kościelnego\n"
            "y Mieyskiego. Na Ogrodzie zas cis wyżey pomienio\n"
            "ni Mężowie uznali ze iest Ogrod szerszy co Woyciech\n"
            "Tokarz sieie od drogi na łokci Nro 4 w srodku łokci\n"
            "Nro 3 1/2 od rzeki na łokci Nro 3 ktory Ogrod przygrodził\n"
            "do płota Kazimirza Tokarczyka ktoredy droga bywa\n"
            "ła do Rzeki a teraz Woyciech Tokarz zagrodziwszy\n"
            "po wodę scieszki niema\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 4ta ante Festum Visitationis\n"
            "Beatissimae Virginis Mariae 1733\n"
            "Według Dekretu naznaczonego Ucciwa Marcinowa Wardęży\n"
            "na po dwa razy klękaiąc do przysięgi chcąc aby słuchali\n"
            "Jey przysięgi Jan Rodzenek y Paweł Wiatrek po dwa razy\n"
            "uchodzili y niechcieli słuchac przysięgi"
        ),
    },
    {
        "nr_skanu": 703,
        "pagina": "fol. 344v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Paweł Wiatrek / Paweł Wiatrek], [Jan Rodzenek / Jan Rodzenek], [Marcinowa Wardężyna / Marcinowa Wardężyna], [Wojciech Michoń / Woyciech Michołko?], [Paweł Kępa / Paweł Kępa], [Adam Wilczyński / Adam Wilczynski], [Jakub Zysko / Jakub Zysko], [Andrzej Sadowski / A. Sadowski], [Andrzej Gawlik / Jędrzey Gawlik], [Kazimierz Tokarczyk / Kazimirz Tokarczyk], [Wojciech Tokarz / Woyciech Tokarz]",
        "kategoria": "Protestacja / Intromisja / Dekret",
        "opis_pozycji": "Protestacja Pawła Wiatrka przeciw Janowi Rodzenkowi z żoną za pomówienie córki o febrę z jego przyczyny; intromisja kwatery pola zwanej Kępińską między Jędrzejem Pionką a Grzymkowską, sprzedanej przez Pawła Kępę Wojciechowi Michońkowi/Michołce za 35 zł (obecni Adam Wilczyński, Jakub Zysko, Andrzej Sadowski, Jędrzej Gawlik); początek wyroku między Kazimierzem Tokarczykiem a Wojciechem Tokarzem o kopaninę i zagrodzoną drogę do rzeki.",
        "kwoty": "35 zł (kwatera pola)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter Stanąwszy U: Paweł Wia\n"
            "trek Solennie się protestował przeciw U: Janowi Rodzenkowi\n"
            "y Małżonce Jego ktorzy zadawszy Marcinowey Wardężyney ze\n"
            "iako by miało dziecię protestantowe na Febrę chorowac z Jey\n"
            "Okazyi, ktory to protestant wypuszcza Wardężynę iako do niey\n"
            "niema nic tylko do Rodzenka y Małżonki Jego aby tego\n"
            "dokazywali z kogo to maią ze Ich dziewczyca Chora\n\n"
            "Actum Crasnicij Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 6ta post Festum Visi\n"
            "tationis Beatissimae Virginis Mariae 1733 Ano\n"
            "Intromissya U: Woyciecha Michołka [Michonia?] kwatery pola nazwa\n"
            "ney Kępińskiey leżącey między miedzami z iedney Strony\n"
            "Jędrzeia Pionka z drugiey Strony Grzymkowskiey ... ...\n"
            "ktorą kwaterę kupił u Ucciwego Pawła Kępy za Summę\n"
            "Złotych Nro 35 Czasy Wiecznemi na ktorey Intromisyi\n"
            "byli Sław Mężowie Adam Wilczynski B: Jakub\n"
            "Zysko Ł: A: Sadowski Pisarz ktorzy po trzy kroc Obwo\n"
            "ławszy przez Opatrznego Jędrzeia Gawlika Woznego\n"
            "Mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U: Kazimirzem Tokarczykiem\n"
            "Aktorem a Pozwanym Sław Woyciechem Tokarzem\n"
            "ato ratione kopaniny ktorą Aktor wykopał wyciął na\n"
            "ktorey kopaninie Visia była y do Rzeki zagrodzenie Aktoro\n"
            "wi iako bywała antiquitus droga ze Aktor tamtą drogą\n"
            "po wodę chodził y bydło ganiał do rzeki a teraz po\n"
            "zwany powazył się bez Urzędu zagrodzic drogę a nie..."
        ),
    },
    {
        "nr_skanu": 704,
        "pagina": "fol. 345r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Kazimierz Tokarczyk / Kazimirz Tokarczyk], [Wojciech Tokarz / Woyciech Tokarz], [Jakubowa Młynarka Grzebienna / Jakubowa Młynarka Grzebienna], [Jakub Zysko / Jakub Zysko], [Jan Lenart / Jan Lenart], [Stanisław Benda / Stanisław Benda?]",
        "kategoria": "Dekret / Wizja / Taksa",
        "opis_pozycji": "Dokończenie dekretu dla Kazimierza Tokarczyka przeciw Wojciechowi Tokarzowi (2 zł i 3 lata bez podatku na kopaninie, 1 grzywna per medium i 1 dzień więzienia za zaoranie miedzy i zagrodzenie drogi, wspólne grodzenie ogrodu na jesień); wizja zabitej przez psa Żydówki Zaruchowej pod Bramą Lubelską świni Jakubowej Młynarki Grzebiennej, oszacowanej na 10 zł przez Wojciecha Tokarza, Jakuba Zyskiego, Jana Lenarta i Stanisława Bendę.",
        "kwoty": "2 zł, 1 grzywna (per medium); 10 zł (taksa świni)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "sanie iako się pokazało y wymierzono ten Ogrod tudziesz z In\n"
            "kwizycyi pokazało się ze się nie słusznie do kopaniny pozwany\n"
            "wdziera za ktorą kopaninę według Uwagi na Visiy będą\n"
            "cych aby dał Aktor pozwanemu Sąd nakazuie Złotych dwa co in\n"
            "stanti a Aktor aby przez lat trzy tę kopaninę zasiewał bez\n"
            "wszelkiego iako podatku tak inney daniny. Zato zas ze\n"
            "ważył miedzę przeorywać y drogę zagradzać nieswym pł[o]\n"
            "tem tylko co drogę zagrodził y przywłaszczył kawałek\n"
            "płota pozwany do Aktorowego zato ma pozwany ma dac Grzy\n"
            "wnę iedną per medium do kapli: N M R et Judicio y Więzienia dzien siedziec na ktory kłot\n"
            "w u Bramie Co się zas tycze Ogroda aby po połowie pło\n"
            "ta zagrodzili da Bog doczekawszy w Jesienie\n\n"
            "Actum Die Sabbathi Coram Officio Composito\n"
            "Jurato Crasnicensi 1733 Anno\n"
            "Na Affektacyą Ucciwey Jakubowey Młynarki Grzebien\n"
            "ney Condescendowali Sławetni Mężowie Woyciech To\n"
            "karz Jakub Zysko Ł: Jan Lenart Stanisław\n"
            "Benda [Beydo?] ratione Swini zabicia ktorą Swinię od prosiąt\n"
            "Malenkich zabita tę Swinię otaxowali zło: Nro 10\n"
            "ktora to Swinia z tey racyi zabita ze maiąc na płuchach\n"
            "przenie płukaną Swinia pomienioney Młynarki tę\n"
            "przenie poczęła ieśc Zydowka Zaruchowa pod Bra\n"
            "mą Lubelską mieszkaiąca tę Swinię kijem zabiła\n"
            "co tę Swinię Młynarka kazała zatepać"
        ),
    },
    {
        "nr_skanu": 705,
        "pagina": "fol. 345v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Błażej Ziarno / Błazey Ziarno Winiarz], [Wojciech Chrusciel / Woyciech Chrusciel ze Struży], [Bartosz Rzadkowski / Bartosz Rzadkowski], [Antoni Jazdzyk / Antoni Woyciecha Jazdzyka syn]",
        "kategoria": "Obdukcja",
        "opis_pozycji": "Obdukcja ciężko pobitego kijem i okradzionego z krowy i dwóch połci słoniny Błażeja Ziarna winiarza wigilowskiego (oko lewe przecięte i opuchnięte, utrata wzroku, obie ręce i noga stłuczone — oskarża Wojciecha Chruściela ze Stróży); obdukcja pobitego chłopca służebnego od Bartosza Rzadkowskiego (dwie rany nad brwią, jedna na paznogciu, głęboka rana na członku, utrata wzroku — oskarża młodego Antoniego, syna Wojciecha Jazdzyka).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 2da ante Festum\n"
            "Sanctae Mariae Magdalenae 1733 Ano\n"
            "Przed tymże Urzędem personaliter Stanąwszy Błazey Ziarno\n"
            "Winiarz Wigilowski takowe pokazał razy Oko lewe we dwoch\n"
            "Mieyscach kijem przecięte brew y powiekę twarz y Oko [s]\n"
            "inie y zapuchłe nawed taż lewa twarz sina Opuchła\n"
            "y od pobicia wyderywiła się y na Oko Obducent nic nie\n"
            "widzi Ręce Obiedwie potłuczone sinie y krwią zaszłe\n"
            "Noga lewa pod kolanem zbita tenze Obducent na\n"
            "plecy Utyskuie od pobicia kijem któremu pobiciu daie\n"
            "Winę Woyciechowi Chruscielowi ze Struży ktory po tym pobiciu\n"
            "odbił krowę nocnym sposobem wziął alias wykradł\n"
            "y dwa połcia słoniny wziął\n\n"
            "Actum Crasnicij Coram Officio Composito\n"
            "Jurato Crasnicensi Feria 5ta post Festum\n"
            "Sanctae Mariae Magdalenae 1733 Anno\n"
            "Obductio Chłopczaka Służebnego u Ucciwego Bartosza\n"
            "Rzadkowskiego ktory takowe razy nad Okiem lewym na\n"
            "brwi rana jedna na paznogiecz y pod Okiem ran dwie\n"
            "iedna mnieysza druga na członek średni y głęboka rana\n"
            "od ktorego bicia Oko sine zapuchłe y twarz y na Oko nic\n"
            "anie nie widział ktoremu pobiciu daie Winę Synowi młod\n"
            "szemu Antoniemu Woyciecha Jazdzyka na łąkach za\n"
            "to iest skaliczony co od siana bydło odganiał tenże Chło\n"
            "pczak"
        ),
    },
    {
        "nr_skanu": 706,
        "pagina": "fol. 346r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Bartosz Rzadkowski / Bartosz Rzadkowski]",
        "kategoria": "Dylacja",
        "opis_pozycji": "Krótka dylacja z wigilii św. Jakuba 1733 r. w sprawie pobitego chłopca służebnego Bartosza Rzadkowskiego (odroczenie o tydzień do środy, aby sprawdzić, czy chłopiec przeżyje: 'bo bron Boże jeżeli widzieć będzie ten Chłopczak gdyż woda w oku płynie').",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Akt przed Urzędem Oboywym przysięgłym Krasnickim\n"
            "w Dzień Piątkowy w Wilią Sw: Jakuba 1733 Roku\n\n"
            "Sub Eodem Actu daie się dyllacyi od dzis dnia w tey\n"
            "Sprawie do Tygodnia to iest do dnia Piątkowego bo bron\n"
            "Boże ieżeli widzieć będzie ten Chłopczak gdysz w Oko\n"
            "Woda płynie ieżeli temu niewypłynie Bartosz Rzadko\n"
            "wski aby wiedział o nim iako o Swym Służebniku do\n"
            "dalszego Czasu według dyllacyi"
        ),
    },
    {
        "nr_skanu": 707,
        "pagina": "fol. 346v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Michał Zdzisław Zamoyski / Michał Zdzisław Zamoyski], [Karol Szariusz Gomoliński / Karol Szariusz Gomolinski], [Antoni Szulciński / Antoni Szulcinski], [Kazimierz Czerniak / Kazimirz Czeladnik Czerniak?]",
        "kategoria": "Uniwersał Ordynata / Obdukcja",
        "opis_pozycji": "Kopia uniwersału Michała Zdzisława Zamoyskiego, Ordynata Zamoyskiego i wojewody smoleńskiego (danego w Zamku Zamojskim 24 VI 1733 r., podpisanego przez Karola Szariusza Gomolińskiego miecznika inowłodzkiego i pisarza grodzkiego województwa łęczyckiego) zakazującego mieszczanom i arendarzom wożenia miedzi do obcych hamerni pod rygorem konfiskaty kotłów na rzecz arendarza hamerni ordynackiej; poniżej obdukcja Antoniego Szulcińskiego zranionego w ucho i wyrwaną czuprynę przez czeladnika Kazimierza podczas kongregacji cechu.",
        "kwoty": "konfiskata kotłów i miedzi",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Jako wyszedł Uniwersał od J. W. JMci Pana Micha[ła]\n"
            "Zdzisława na Zamosciu Ordynata Zamoyskiego Woie\n"
            "wody Smolenskiego aby Obywatele Miast Ordynacyi Zamoyski[ey]\n"
            "y Arendarze po Wsiach nie Ważyli się z Miedzią do Cu\n"
            "dzey iezdzić Hamerni Ale do Sopotu Hamerni Ordy\n"
            "nackiey Tak z Woli tegoż JW. Innego Imci Dobrodzieja\n"
            "Przestrzegam Wszystkich Obywatelow Miast Panstwa Ordy\n"
            "nacyi Zamoyskiey Jako też Arendarzow po Wsiach Aron\n"
            "dy Trzymających: aby nie Indziey tylko do Sopotu Ha\n"
            "merni Ordynackiey z Kotłami y Wszelką miedzią lub\n"
            "do Zamieniania lubo do nowey skupowania iezdzili\n"
            "Oczym Urzędy Mieyskie po Miastach a PP Admini\n"
            "stratorowie po Wsiach Arendarzom ogłosić y przyka\n"
            "zać mają: Na takowych zaś Ktorzy by Woli Panskiej\n"
            "Sprzeczni mieć byli: Rigor zabrania Kotłow Miedzi: –\n"
            "Arendarzowi Hamerni Ordynackiey mocą Panską pozwa[la]\n"
            "się Datt w Zamku Zamoyskim d. 24 Junij Ao 1733tio\n"
            "Karol Szariusz Gomolinski Miecznik Inowłodz[ki]\n"
            "Pisarz Grodzki Woiewodztwa Łęczyckiego mp.\n"
            "Co ten Skrypt iest Copia\n\n"
            "Sub Eodem Actu\n"
            "Obductio U: Antoniego Szulcinskiego ktory takowe po\n"
            "kazał rany pod Okiem naprzeciw Ucha wzdłuż na pułto\n"
            "ra Członka ranę zadaną od Kazimirza Czeladnika Star\n"
            "szowego y tego Obductanta za Czuprynę Włoczył przy kon\n"
            "gressie Wszystkich iako Panow Cechmistrzow tak wszystkich\n"
            "Braci Cechowych"
        ),
    },
    {
        "nr_skanu": 708,
        "pagina": "fol. 347r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Tomasz Zdyb / Thomasz Zdyb], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Andrzej Sadowski / Andrzey Sadowski], [Bartosz Zdyb / Bartosz], [Marcin Zdyb / Marcin], [Józef Zdyb / Jozef], [Jakub Zdyb / Jakub], [Franciszek Kosiołta / Franciszek Kosiolto], [Stanisław Kilianek / Stanisław Kilianek], [Wojciech Żakowski / Woyciech Zakowski], [Maryasz Kidacz / Maryasz Kidacz]",
        "kategoria": "Testament / Ugoda spadkowa",
        "opis_pozycji": "Przeskok do kwietnia 1734 r.: ugoda spadkowa (komplanacja) po zmarłym Tomaszu Zdybie (testament spisany przed wójtem Wawrzyńcem Pilaszkiewiczem i pisarzem Andrzejem Sadowskim) między braćmi Bartoszem, Marcinem i Józefem (przy zrzeczeniu się Jakuba) w obecności czterech komplanatorów: Franciszka Kosiołty ławnika, Stanisława Kilianka, Wojciecha Żakowskiego i Maryasza Kidacza — oszacowano półłanek, olejarnię i stodołę na 80 zł, z których najmłodszy Józef ma spłacić braciom po 11 zł w dwóch ratach po 5 zł 15 gr.",
        "kwoty": "80 zł (oszacowanie półłanka, olejarni i stodoły), po 11 zł (raty po 5 zł 15 gr)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Advocatiali et Scabina\n"
            "li Jurato Crasnicensi Feria Quarta post Festa Solennia\n"
            "Resurrectionis Christi Proxima 1734 Anno\n"
            "Według Testamentu Nieboszczyka Tomasza Zdybia uczynio\n"
            "nego y zeznanego przy Sławetnym Wawrzyncu Pilaszkiewiczu\n"
            "Woycie Krasnickim y Andrzeju Sadowskim Pisarzu tudziesz\n"
            "Synach Trzech Bartoszu, Marcinie y Jozefie ktorzy cisz\n"
            "Bracia Oyca swego Nieboszczyka dyspozycyą dobrze słyszeli\n"
            "y aby się tym kontentowali iako ich rozporządził oto usilnie\n"
            "przed Zgonem Życia Swego prosił. Niemogąc się wyżey po\n"
            "mienieni bracia sami się między sobą zgodzic Uprosili sobie\n"
            "na Ugodę ludzi Czterech Sław Franciszka Kosiolto Ław\n"
            "nika Ucciwych Stanisława Kilianka Woyciecha Zakowskiego\n"
            "Maryasza Kidacza ktorzy zwazywszy między niemi ten podział\n"
            "a do tego ze Nieboszczyk Ociec Ich to zeznał przy Wyżey Wyrażo\n"
            "nych to iest Woycie Krasnickim y Pisarzu ze mu dał y daro\n"
            "wał swą Częsc kwaterę pola będąc u niego Jakub brat pomienio\n"
            "nych z Urzędową prosząc Oyca swego o błogosławienstwo od kto\n"
            "rey kwatery pola ktora się na niego należała reces uczynił ze\n"
            "Oycze moy Wolno Ci ią komu chciec dac albo darowac na Smierc swą\n"
            "przedac. Cisz Wyżey Wyrażeni trzey Synowie według możnosci\n"
            "swoy Oyca swego pochowali. Y cisz Komplanatorowie zgodzili\n"
            "Otaxowawszy ten pułłanek Złotych Osmdziesiąt y budynek\n"
            "Oleiami y Stodoły za pole. Więc ma Oddac Jozef naymłodszy brat\n"
            "braciom Swoym po Złotych Jedenascie powinien dac dwiema\n"
            "ratkami po złotych pięc y gr 15 pierwsza ratka na Swięty"
        ),
    },
    {
        "nr_skanu": 709,
        "pagina": "fol. 347v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Franciszek Kosiołta / Franciszek Kosiolto], [Stanisław Kilianek / Stanisław Kilianek], [Wojciech Żakowski / Woyciech Zakowski], [Maryasz Kidacz / Maryasz Kidacz], [Adamowa Głowacka / Adamowa Głowacka], [Jan Jazdzyk / Jazdzyk], [Wojciech Wilczyński / Woyciech Wilczynski]",
        "kategoria": "Ugoda spadkowa / Dylacja",
        "opis_pozycji": "Dokończenie ugody spadkowej po Tomaszu Zdybie (druga rata na Wniebowzięcie NMP, znaki krzyża czterech komplanatorów: Franciszek Kosiołto, Stanisław Kilianek, Wojciech Żakowski, Maryasz Kidacz); poniżej wyrok w sprawie Adamowej Głowackiej i jej syna przeciw sukcesorom do niwki Kępińskiej (nakaz powołania po dwóch rzeczników do oszacowania niwki i zasiewów między Jazdzykiem a Wojciechem Wilczyńskim) oraz dylacja w tej sprawie.",
        "kwoty": "5 zł 15 gr (druga rata)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Jan drugą ratkę na Wniebowzięcie Matki Nayswiętszey. Te\n"
            "dług aby Odebrali cisz bracia co się obligował Jozef brat ty[ch]\n"
            "że pomienionych iako wypłaci Bez Wszelkiey turbacyi y pr[a]\n"
            "wnych terminow Na co cisz Komplanatorowie iako pisac nie\n"
            "umiejętni Swemi rękami Własnemi Znaki Krzyża Swiętego\n"
            "położyli\n"
            "Franciszek Kosiolto (+)\n"
            "Stanisław Kilianek (+)\n"
            "Woyciech Zakowski (+)\n"
            "Maryasz Kidacz (O)\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Sca\n"
            "binali Jurato Crasnicensi Feria 6ta post Festa\n"
            "Solennia Resurrectionis Christi 1734to Anno\n"
            "W sprawie y Akcyi między Ucciwą Adamową Głowacką et\n"
            "konsor[tes] a Pozwanemi Sukcessorami czyli też innemi pran[o]\n"
            "torami do Niwki Kępinskiey Sąd nakazuie tak Aktor\n"
            "ce iako pozwanemu aby sobie wzięli ludzi po dwoch\n"
            "na Otaxowanie tey niwki y zmiarkowanie siania mię\n"
            "dzy Jazdzykiem y Woyciechem Wilczynskim iako tego\n"
            "Uprawy tak y tego i sobie maią ludzi wziąc w tę Swoię\n"
            "y z ludzmi temi przysc do Zapisu tey Komplanacyi\n"
            "In Crastino\n\n"
            "Według dyllacyi zaprosili sobie z Obudwu Stron ludzi Czter[ech]\n"
            "z Strony Adamowey Głowackiey zaproszeni byli Ucciwi"
        ),
    },
    {
        "nr_skanu": 710,
        "pagina": "fol. 348r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Paweł Wiatrek / Paweł Wiatrek], [Stanisław Deryda / Stanisław Deryda], [Franciszek Kosiołta / Franciszek Kosiolto], [Józef Jazdzyk / Jozef Jazdzyk], [Maryasz Kępa / Maryasz Kępa], [Macalowa / Macalowa], [Adamowa Głowacka / Głowacka], [Jan Jazdzyk / Jan Jazdzyk], [Tomasz Kępa / Tomasz Kępa], [Szymonowa Jamatkowa / Szymonowa Jamatkowa], [Marcin Rymarz / Marcina Rymarza]",
        "kategoria": "Ugoda / Protestacja",
        "opis_pozycji": "Komplanacja i ugoda zawarta przez komplanatorów (Paweł Wiatrek, Stanisław Deryda, Franciszek Kosiołto, Józef Jazdzyk) między Maryaszem Kępą, Adamową Głowacką, Janem Jazdzykiem i Macalową o niwkę Kępińską i ogród z sadem Macalowskim (rozliczenie długu 12 zł, 10 zł, 5 zł po jarmarku św. Kiliana, 25 zł od stajka oraz 20 zł i 3 zł od Macalowej dla Głowackiej, 1 zł 15 gr dla Jazdzyka); poniżej początek zapisu Szymonowej Jamatkowej wdowy po Marcinie Rymarzu.",
        "kwoty": "12 zł, 10 zł, 5 zł, 25 zł, 20 zł, 3 zł, 1 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Paweł Wiatrek y Stanisław Deryda z Strony Maryasza\n"
            "Sław Franciszek Kosiolto y Jozef Jazdzyk Ławnicy\n"
            "Wyrażeni takową uczynili Ugodę między Kępką y między Gło[wa]\n"
            "cką tudziesz y Macalową. Ato naprzod lubo Kępa ma Zapis ...\n"
            "ka na Złotych Nro 12 a nieprzyznaie Maryasz Kępa tylko zło 10\n"
            "zate Złotych Nro 10 trzymaiąc przez lat pięc y blisko Szosty Cisz\n"
            "Komplanatorowie zwazyli aby dał Kępa Złotych pięc Gło[wa]\n"
            "ckiey po Jarmarku Swiętego Kiliana a Głowacka aby się nie\n"
            "interessowała od zagrod do trzeciego staje aż po trzecie. Zgode[m]\n"
            "zas y Staiko niwki ciągnące się po konczyki aż do Stodoły Jana\n"
            "Jazdzyka na ktorcy łące y Stayku ma Głowacka Złotych\n"
            "Nro 25 na ktorą ma kartę y tey karty komplanatorowie iako\n"
            "Oycowskiey tegoż Maryasza Kępy Oyca Nieboszczyka Tomasza\n"
            "Kępy niekassowali. Co zas Głowacka ma kartę na Ogrodzie\n"
            "y Sadku Macalowskim taż Macalowa według dekretu\n"
            "naznaczonego aby Oddała Głowackiey w ktorym dekrecie\n"
            "iest nakazano aby Oddała Głowackiey zło: Nro 20\n"
            "Głowacka zas co wzięła od Jana Jazdzyka zło: 3 aby Oddała\n"
            "Jazdzykowi zło 1 gr 15 że On siewał anie zbił iako na\n"
            "ten Czas prawie Sukcessorze maiący karty pod Wolną Intromi[syą]\n"
            "Janowi zas Jazdzykowi Ninieysza Koplanacya przydaie\n"
            "iako się niema Interessować do tego Gruntu poko niezpła\n"
            "ci Głowackiey y niezniesie zastawu do siebie z tey niwki\n"
            "karty po Odbierawszy\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "5ta ante Festum Sancti Adalberti Episcopi\n"
            "Przed tymże Urzędem Osobiście Stanąwszy Ucciwa Szymo\n"
            "nowa Jamatkowa quondam Nieboszczyka Marcina Rymar[za]"
        ),
    },
    {
        "nr_skanu": 711,
        "pagina": "fol. 348v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Katarzyna Kępionka / Katarzyna Kepionka], [Jędrzej Rymarczyk / Jędrzey Rymarczyk], [Tomasz Dubay / Thomasz Dubay], [Bartosz Troyczak / Bartosz Troyczak], [Józefowa Zdybiowa / Jozefowa Zdybiowa], [Ewa Kulawa / Ewa siostra iey Kulawa], [Bartosz Mendala / Bartosz Mendala], [Katarzyna Ratajówna / Katarzyna Ratajowna z Blinowa], [Wojciech Tokarz / Woyciech Tokarz], [Jakub Zysko / Jakub Zysko], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski]",
        "kategoria": "Kwitacja / Zapis testamentowy",
        "opis_pozycji": "Kwitacja Katarzyny Kępionki (wdowy po Marcinie Rymarzu) dla pasierba/syna Jędrzeja Rymarczyka oraz sióstr Józefowej Zdybiowej i Ewy Kulawej z odbioru 12 zł za ćwierć roli Wiatrakowską na Zarzeczu (znak krzyża); poniżej początek zapisu testamentowego sędziwych małżonków Bartosza Mendali i Katarzyny Ratajówny z Blinowa przed deputowanymi ławnikami (Wojciech Tokarz, Jakub Zysko, Franciszek Kosiołto, Andrzej Sadowski pisarz).",
        "kwoty": "12 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "cyta primi Voti Małżonka Rymarczyka Synom Lub\n"
            "ka ktorych to Synow a Osobliwie Ucciwego Jędrzeia\n"
            "Rymarczyka Według Komplanacyi Sub Actu Feria\n"
            "Sexta ante Dominicam Passionis Anno praesenti\n"
            "1734to z Cwierci pola na Zarzeczu leżącej miedzy\n"
            "iedney Strony Tomasza Dubaia z drugiey Strony Barto\n"
            "sza Troyczaka nazwanej Wiatrakowska z ktory\n"
            "Cwierci roli Ucciwa Katarzyna Kepionka a babka\n"
            "Ich według Komplanacyi z Odebrania Złotych Nro 12\n"
            "kwituie y iako już niepowinna się będzie interessowac\n"
            "do teyze Cwierci roli ani Sukcessorowie Jey iako to Joze\n"
            "fowa Zdybiowa y Ewa Siostra Jey Kulawa na co iako pi\n"
            "sac nieumiejąca Swą ręką własną krzyz położyła\n"
            "Katarzyna Kepionka quondam\n"
            "Nieboszczyka Marcina Rymarza\n"
            "Małżonka (+)\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et\n"
            "Scabinali Jurato Crasnicensi Feria Secunda ante\n"
            "Festum Sancti Seruatij 1734to Ano\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwi Bartosz\n"
            "Mendala y Katarzyna de gente Ratajowna z Blinowa kroko\n"
            "dała aby Urząd pomieniony Wuytowski deputował Sławetnych\n"
            "Mężow co Urząd deputował Ławnikow trzech y Pisarza to[iest]\n"
            "Woyciecha Tokarza, Jakuba Zysko, Franciszka Kosiolto\n"
            "Andrzeia Sadowskiego ktorzy pod przysięgą na Urząd swoy\n"
            "słyszeli zeznanie tatoprimario U: Bartosza Mendali y po\n"
            "mienioney Katarzyny Ratajowny Małżonkow będąc w starosci"
        ),
    },
    {
        "nr_skanu": 712,
        "pagina": "fol. 349r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Bartosz Mendala / Bartosz Mendala], [Katarzyna Ratajówna / Katarzyna Ratajowna], [Stanisław Mendala / Stanisław Syn], [Maryanna Mendalanka / Maryanna], [Ubald Budzisławski / Ubald Budzisławski], [Agnieszka Hurońka / Agnieszka Hurońka?], [Katarzyna Baza / Katarzyna Bazajowna?]",
        "kategoria": "Testament / Dyspozycja majątkowa",
        "opis_pozycji": "Ciąg dalszy testamentu i dyspozycji majątkowej Bartosza Mendali i Katarzyny Ratajówny (wzmianka o wnuczce Katarzynie Ubaldzionce po nieboszczyku Ubaldzie Budzisławskim i Agnieszce Hurońce, oraz wniesieniu 200 zł przez Katarzynę Bazajównę? i przeznaczeniu 30 zł synowi Stanisławowi, 20 zł córce Maryannie/Zofii oraz rozdysponowaniu budynków, pól i zasiewów z roku 1734).",
        "kwoty": "200 zł (posag), 30 zł, 20 zł (razem 50 zł)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "takową dyspozycyą uczynili dzieciom Swym Stanisławowi Synowi\n"
            "y Corce Maryannie a trzeciey Wnuczce Katarzynie Ubaldzionce\n"
            "po ktorym Oycu Nieboszczyku Ubaldym Budzisławskim y Ma\n"
            "tce Jey Agnieszce Hurońce po tych że pomienionych Rodzicach\n"
            "tey Wnuczce wzięła pomieniona Katarzyna Ratajowna a Bab\n"
            "ka iey w dom Ucciwego Bartosza Mendali Małżonkow iako\n"
            "wy wnioszek wniosła będąc Wdową kiedy poszła taż Katarzyna\n"
            "Bazajowna za Bartosza Mendalę Złotych plus vel minus\n"
            "na Złotych Nro 200 gotowych pieniędzy Okrom ruchomizny\n"
            "ktorey Wnuczce aby Syn Stanisław Swego Czasu iako za Mąż\n"
            "poydzie dał Złotych Nro 30 a Zięc Złotych Nro 20 ktore Zło\n"
            "tych Nro 50 na Gruntach zapisujemy y Obrębie. Sami zas\n"
            "sobie na ten Rok Ninieyszy 1734ty rezerwujemy zasiewek\n"
            "cosmy zasiali na Zimę y to cosmy zasiali na Wiosnę y dosiac\n"
            "będziemy mogli (czego wiedziec niemożemy czyli doczekamy Zbie\n"
            "rac) ten Zbior według taksy sprzedawszy a gdyby zas czego nie\n"
            "dostało lub w Chorobie naszey lub na Smierc powinni się\n"
            "będą Syn z Corką według możnosci złozyc y nas pochowac y\n"
            "Supplementowac nim pomrzemy. Ktorym to dzieciom dwojgu legujemy\n"
            "naprzod Stanisławowi Cwierc z Budynkami Siedzianą, Corce Cwierc\n"
            "roli pustą y na tych Cwierciach aby nam postaiu pola dawali iako\n"
            "Syn ma dac Stayko na Zyto a drugie na Jęczmień co tylko Zięc\n"
            "ma dac pola iako y Syn co my Obligujemy swym nasieniem zasie\n"
            "wac ale ich Oranie y uprawa powinna będzie byc y swym kosztem\n"
            "zbierac z pola będziemy y to sobie waruiemy aby nam tam dali gdzie\n"
            "się nam będzie podobało, w Ogrodzie zas Cisz Obadwa maią\n"
            "nam dawac po Cztery Zagony na Warzywo, po Smierci zas\n"
            "naszey maią sobie wziąc ludzi na Otaxowanie budynkow\n"
            "a według taxy aby sobie krzywdy nieczyniąc ktory z nich\n"
            "na ten Czas możnieyszy będzie per medium powinien będzie\n"
            "Spłacic ieden drugiemu iednak Syna bliższym budynkow czynie"
        ),
    },
    {
        "nr_skanu": 713,
        "pagina": "fol. 349v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Bartosz Mendala / Bartosz Mendala], [Bartoszowa Mendalina / Bartoszowa Mendalina], [Wojciech Tokarz / Woyciech Tokarz], [Jakub Zysko / Jakub Zysko], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski]",
        "kategoria": "Testament / Dyspozycja majątkowa",
        "opis_pozycji": "Zakończenie testamentu Bartosza Mendali i Bartoszowej Mendaliny (zastrzeżenie dożywocia, zwolnienie zięcia i syna z części spłat w razie opieki do śmierci, klauzula o podatkach 1734 r., znaki krzyża małżonków i podpisy ławników: Wojciech Tokarz, Jakub Zysko, Franciszek Kosiołto, Andrzej Sadowski).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "my że iako nam był dopomocny we wszelkiey robocie y lubo się był uniosł swą\n"
            "wolą z nas odstąpił był iednak my już Jego Wolnym czynimy\n"
            "od Spłacunku Zięciowi Naszemu a Szwagrowi Swemu z tey kondycyi\n"
            "abysmy mogli przy nim siedziec do Smierci naszey y już nic anie\n"
            "Spłacunku niepowinien dawac Ktorych Obligujemy Oycowskim\n"
            "y Macierzynskim Obowiązkiem pod niebłogosławienstwem naszym\n"
            "aby spokoynie żyli y żeby zas dla wadzenia się między sobą żeby\n"
            "w kupie mieli mieszkac z nami co Syna obligujemy aby się Syn do\n"
            "Obrębow naszych przyprowadził a Zięc aby się niedługo nie\n"
            "tułaiąc budował się na Cwierci pustey y dla Zwawki aby się wy\n"
            "prowadził. Długi zas iakie inquantum by się po Smierci naszey\n"
            "pokazały ktore długi za Zywota naszego według możnosci na\n"
            "szey iako będziemy mogli wypłacac Obligujemy bron Panie Boże\n"
            "ruin ciężkich albo Choroby albo licyt ciężkich podatkow co\n"
            "my za Rok Teraznieyszy 1734ty według zasiewu naszego pła\n"
            "cic będziemy podatki. A co zas się zostało pola pustego tak\n"
            "Syn na Cwierci siedzianey od nas zdanej Czasy wiecznemi tak y Zięc aby\n"
            "dał Pan Bog doczekawszy na Ugor aby sobie uprawiali Na co\n"
            "my iako Ociec y Matka pisac nieumiejętni dla lepszey\n"
            "wagi tego rozporządzenia rękami swemi podpisujemy y Zna\n"
            "ki Krzyża Swiętego kładziemy\n"
            "Bartosz Mendala (+)\n"
            "Bartoszowa Mendalina (+)\n"
            "Woyciech Tokarz +\n"
            "Jakub Zysko +\n"
            "Franciszek Kosiolto +\n"
            "Andrzey Sadowski"
        ),
    },
    {
        "nr_skanu": 714,
        "pagina": "fol. 350r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Józef Latoszowicz / Jozef Latoszowicz], [Krzysztof Czelepa / Krzysztof Czelepa], [Samuel Wierzbowski / Samuel Wierzbowski Ekonom], [Szymon Marszałek / Szymon Marszałek], [ks. Józef Pałkowski / Xiądz Jozef Pałkowski], [Kacper Frankiewicz / Kasper Frankiewicz]",
        "kategoria": "Dekret / Legat",
        "opis_pozycji": "Wyrok w sprawie Józefa Latoszowicza przeciw Krzysztofowi Czelepie o grunt na Stawisku nadany konsensem ekonoma generalnego Ordynacji Zamoyskiej Samuela Wierzbowskiego (nakaz zwrócenia ćwierci żyta i zwrotu nawozu, zakaz naruszania konsensu pańskiego); poniżej ugoda Szymona Marszałka z ks. Józefem Pałkowskim, przeorem konwentu kraśnickiego kanoników regularnych, w sprawie pierścionka zapisanego przez zmarłego Kacpra Frankiewicza dla Matki Bożej Różańcowej w Kraśniku (Marszałek zobowiązuje się płacić corocznie 7 zł 15 gr od 18 zł?).",
        "kwoty": "18 zł? / 18 gr? (odsetek 7 zł 15 gr? lub 20 gr)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jura\n"
            "to Crasnicensi Feria Quarta ante Festum Sancti Serua\n"
            "cij 1734to Anno\n"
            "W sprawie y Akcyi między Sławetnym Jozefem Latoszowiczem Akt[o]\n"
            "rem a Pozwanym Ucciwym Krzysztofem Czelejem ato ratione\n"
            "kominu na Stawisku na ktory Szwager ma konsens. Aktor od Wielmo\n"
            "znego JMci Pana Samuela Wierzbowskiego Ekonoma Generalne\n"
            "go Ordynacyi Zamoyskiey a wiedząc dobrze Pozwany\n"
            "o Konsensie Panskim Sądowi nie można ręki Panskiej\n"
            "kassowac a do tego ze aresztu Mieyskiego słuchac niechciał\n"
            "kiedy go zaszedł ale zaraz zorawszy pod czas mokradła\n"
            "zasiał Sąd zwazywszy między niemi Sprawę nakazuie aby\n"
            "Aktor dał pozwanemu Zyta Cwierc a brony gnoiu aby so\n"
            "bie wzięli dwoch ludzi aby Ich pomiarkowali y uwazyli\n"
            "iak wiele mogło wynisc nawozu iednak według Konsensu\n"
            "Panskiego bliższym czyni tego kominu y od Orania odpada\n"
            "pozwany co wolno będzie Aktorowi albo to żyto zbierac albo\n"
            "kazac z Orac ktorym nigdy Sąd niezakazuie Skarżyć\n"
            "się\n\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Woytowskiemi y przysięgłemi Kra\n"
            "snickiemi personaliter Stanąwszy Sławetny Szymon Marszałek\n"
            "będąc przypozwanym od JMci Xiędza Jozefa Pałkowskiego\n"
            "Pzeora na ten Czas Konwentu Krasnickiego Canon: Reg: Lateren:\n"
            "ato ratione pierscionka ktory to pierscionek legował ustnie Nie\n"
            "boszczyk Kasper Frankiewicz do Matki Nayswiętszey Rozancowey\n"
            "wey w Krasniku Za ktory pierscionek od dzis dnia Superio[ri]\n"
            "wyrażonego pozwolił płacic co Rocznie od Złotych Osimnastu"
        ),
    },
    {
        "nr_skanu": 715,
        "pagina": "fol. 350v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Szymon Marszałek / Szymon Marszałek], [Jan Chodziejowski / Jan Chodziejowski], [Maryasz Fruga / Maryasz Fruga]",
        "kategoria": "Legat / Protestacja",
        "opis_pozycji": "Dokończenie zapisu Szymona Marszałka dla konwentu kraśnickiego (po 20 groszy od 18 zł na wyderkaf z Trybunału Koronnego — uwaga: na górze zapisano 'Nro 22/15'); poniżej początek protestacji sławetnego Jana Chodziejowskiego z żoną przeciw Maryaszowi Frudze o napaść po pijanemu na jarmarku św. Serwacego i obelgi.",
        "kwoty": "20 groszy (rocznie) / 22 zł 15 gr?",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "po groszy Dwadziescia ktore to groszy nie maią wchodzic w złotych\n"
            "Nro 22/15 ktore wybiera Konwent na Widerkaff z Trybunału Koron\n"
            "nego naznaczony Tenze pomieniony Sławetny Szymon Marszałek\n"
            "obiecał bez żadney odwłoki co Rocznie y Od dzis dnia do\n"
            "tyd poko ta Summa wyżey Wyrażona albo zniesiona niebędzie\n"
            "Quod Actis praesentibus Connotatum\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabi\n"
            "nali Jurato Crasnicensi Feria Sexta ante Penteco\n"
            "stes Proxima 1734to Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Jan Chodziejo\n"
            "wski z Małżonką swoią Solennie się protestowali przeciw Ucciw\n"
            "emu Maryaszowi Frudze Iż On zapomniawszy boiazni Bozey y miło\n"
            "sci blizniego według powiesci y protestowania się protestantow iako\n"
            "według dekretu przed Elekcyą zadosyc nieuczynił protestantom"
        ),
    },
    {
        "nr_skanu": 716,
        "pagina": "fol. 351r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Maryasz Fruga / Maryasz Fruga], [Jan Chodziejowski / Jan Chodziejowski], [Tomasz Troyczak / Thomasz Troyczak], [Mikołaj Biegaj / Mikołay Biegay]",
        "kategoria": "Protestacja / Obdukcja",
        "opis_pozycji": "Dokończenie protestacji Jana Chodziejowskiego przeciw Maryaszowi Frudze (najście w jarmark św. Serwacego, wepchnięcie żony w błoto przed bramą w mieście, zabranie chłopca i pobicie syna w winiarni oraz wyzwiska 'Magister Szurotowski'?); poniżej obdukcja Tomasza Troyczaka uderzonego kijem w głowę przez parobka Mikołaja Biegaja, gdy mu konie owies popasły.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "teraz zas powtornie w niebytnosci protestanta takową uczynił kalumnią\n"
            "protestanta Małżonce pod czas Jarmarku na Sw: Serwacy naszedł\n"
            "Dom protestantow po pijanu y wywoływał w domu przy ludziach\n"
            "zes mi kury pokradła y poiadła Nazajutrz poszła protestantka\n"
            "do Miasta na po Jarmarcze nakupiwszy naczynia idąc już do Cha\n"
            "łupy potkał ią Maryasz Fruga przed bramą w Miescie y rzekł do\n"
            "niey za cos ty mnie wczorayszego dnia znieważyła w tym Słowo\n"
            "od Słowa wepchnął w błoto protestantkę ktora się Oswiadczyła będzie\n"
            "skalaną w Urzędzie Woytowskim tenże Maryasz Fruga z Antoszem\n"
            "pobiegłszy do Chałupy protestantow Chłopca wziąwszy z sobą do Winiarni\n"
            "tam Chłopca a Syna ich zbili y zkrwawili y potym zbiwszy zaprowa\n"
            "dził do Pana Wuyta od Pana Wuyta puscił dobrowolnie O ktorey\n"
            "Akcyi chce się rozmowic protestant z Maryaszem Frugą bez Chała\n"
            "su żadnego a On protestanta z niewagą nakarmił y tys Pan Magi\n"
            "ster Szurolapski [Szurołapski?] na co Swiadectwo protestanci Swiadkow maią iako na\n"
            "wepchnięcie w błoto tako y bicie Chłopca tudziesz zadanie zes y ty\n"
            "Magister Szurolapski\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali\n"
            "et Scabinali Jurato Crasnicensi Feria 4ta post\n"
            "Pentecostes Proxima 1734to Anno\n"
            "Obductio Ucciwego Thomasza Troyczaka ktory pokazał raz na\n"
            "głowie na lewey Stronie kijem przecięty na paznogiec od ktorego\n"
            "uderzenia guz duży a rana niemożna zmiarkowac iak głę\n"
            "boka przed Opuchlizną y guza wyskoczeniu z ktorey rany był\n"
            "zkrwawiony na twarzy Koszula y parcianka zkrwawiona\n"
            "ktoremu pobiciu daie Winę parobczakowi U: Mikołaia Bie\n"
            "gaia co mu Koniami Owies popasł y na Jego pol na ktore pobi\n"
            "cie swiadectwo ma Obductant"
        ),
    },
    {
        "nr_skanu": 717,
        "pagina": "fol. 351v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Józef Latoszowicz / Jozef Latoszowicz], [Maryasz Latoszowicz / Maryasz Latoszowicz], [Antoni Latoszowicz / Antoni Latoszowicz], [Jan Morel / Jan Morel], [Mikołaj Nowacki / Mikołay Nowacki], [Walenty Tokarczyk / Walenty Tokarczyk]",
        "kategoria": "Protestacja / Dekret / Inkwizycja",
        "opis_pozycji": "Protestacja braci Józefa, Maryasza i Antoniego Latoszowiczów przeciw Janowi Morelowi cechmistrzowi kunsztu tkackiego, który z żoną i synem wyzywał ich od złodziei kościelnych i maziarzy; wyrok w sprawie Mikołaja Nowackiego przeciw Walentemu Tokarczykowi o wywijanie kłonicą nad aktorem i pobicie chłopaków z końmi przy przewozie żołnierzy (2 grzywny sądowi, 1 grzywna stronie, 1 dzień i noc więzienia, przeprosiny); początek inkwizycji z instancji Latoszowiczów (zeznanie Walentego Tokarczyka).",
        "kwoty": "2 grzywny (sądowi), 1 grzywna (stronie)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jura\n"
            "to Crasnicensi Feria Tertia ante Festum Corporis Christi\n"
            "Proxima 1734 Anno\n"
            "Przed tymże Urzędem personaliter Stanąwszy Sławetny Jozef Latoszowicz y Ucc[i]\n"
            "wi Maryasz y Antoni Latoszowiczowic z wielkim Zalem protesto\n"
            "wali się przeciw Sław: Janowi Morelowi Cechmistrzowi Konsztu Tka\n"
            "ckiego ktory przy robieniu swic protestantom Samo trzec z swą Żoną\n"
            "y z Synem pobesztowali y za włosy targali y Słowa nie Ucciwe\n"
            "wy psy Maziarze Złodzieie Kościelni Wołał sciekłe Wy psy\n"
            "będziecie po podławiu na co Swiadectwo maią\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasni\n"
            "censi in Vigilia Sancti Joannis Baptistae 1734to\n"
            "W sprawie y Akcyi między Ucciwym Mikołaiem Nowackim Akto\n"
            "rem a pozwanym U: Walentym Tokarczykiem ato ratione wywija\n"
            "nia kłonicą nad Aktorem y obiecywania zabic ato z tey że na\n"
            "pilną potrzebę z Zołnierzami wzięto pozwanemu Woz a do tego choc\n"
            "Aktor na iego Wozie iezdził z Zołnierzami a On także na iego\n"
            "Wozie iezdził na Aktorowym maiąc ankor Strony Woza na Akto\n"
            "ra niebędąc mu winien nic Czeleiow Chłopczak y tego Szkapę\n"
            "a Drugiego Chłopczaka y Szkapę zbił aż się Orog połamał\n"
            "Sąd zwazywszy między Stronami kontrowersyje nakazuie aby\n"
            "pozwany dał Sądowi grzywien dwie Stronom grzywnę iedną\n"
            "za ich mitręgę y koszta prawne y więzienia za kłotką dzień\n"
            "y noc siedziec ktorego niewynidzie az uspokoi tak Sąd iako\n"
            "Strony, po wysciu z więzienia aby deprekacyą uczynił Aktorom\n"
            "w domu ich\n\n"
            "Sub Eodem Actu\n"
            "Na instancyą Sław: Jozefa Latoszowicza y Maryasza y Antoniego La\n"
            "toszowiczow wysłuchana Inkwizycyia Ucciwy Walenty Tokarczyk ta\n"
            ""
        ),
    },
    {
        "nr_skanu": 718,
        "pagina": "fol. 352r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Walenty Tokarczyk / Walenty Tokarczyk], [Jan Morel / Jan Morel], [Maryasz Latoszowicz / Maryasz Latoszowicz], [Antoni Latoszowicz / Antoni Latoszowicz], [Benedykt Strzałkowski / Benedykt Strzałkowski], [Andrzej Sadowski / Andrzey Sadowski], [Szymon Marszałek / Szymon Marszałek]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie zeznania Walentego Tokarczyka o awanturze Jana Morela i jego żony z braćmi Latoszowiczami przy robieniu świec i okrzykach 'wy psy złodzieie kościelni'; poniżej wyrok w sprawie Benedykta Strzałkowskiego przeciw Andrzejowi Sadowskiemu o zamianę ogrodu (40 zł) za bardzo zrujnowaną chałupę (50 zł) przy udziale Szymona Marszałka: Strzałkowski ma prawo wyprowadzić wyrestaurowaną chałupę, a nawieziony ogród trzymać przez 3 lata.",
        "kwoty": "40 zł (ogród), 50 zł (chałupa)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "cto pectore recognovit że Latoszowiczowie mowili Janowi Morelowi aby\n"
            "Chłopcu przykazał robic z każdym za panie bracie poczynał a On s[ię]\n"
            "o to słowo sprzeciwił y rzekł wy psy Maziarze kiedys my Maziarze\n"
            "toś cie wy nankowie Skoczyła Zona od pieca do Maryasza Latoszo\n"
            "wicza dała razy Cztery wgębę a za każdym razem co dała raz to\n"
            "się umknęła do komina Antoni Latoszowicz począł mowic ze\n"
            "z razu było pięknie a ku koncowi nasz taka konfuzya potyka y\n"
            "wszystkich pobesztaliście a Ona skoczywszy do niego dała mu\n"
            "wgębę potym już odchodząc tom słyszał ze Wołał Wy Złodzieie\n"
            "Koscielni\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Panem Benedyktem Strza\n"
            "łkowskim Aktorem, a pozwanym Sławetnym Panem Sadowskim\n"
            "ato ratione Ogroda Pana Sadowskiego. Ktory Ogrod stargował\n"
            "Benedict Strzałkowski za Złotych polskich Nro 40 dico\n"
            "Czterdziesci, ato ratione Chałupy ktorą Chałupę stargował\n"
            "Andrzey Sadowski u Benedicta Strzałkowskiego za Zło\n"
            "tych polskich Nro 50 dico piecdziesiąt ktory to Ogrod\n"
            "y Chałupa miała byc to Kondycyą stargowana przy Sławetnym\n"
            "Panu Szymonie Marszałku, lubo ta Chałupa była bardzo zruino\n"
            "wana Benedict Strzałkowski Restaurował ią Chałupę taż re\n"
            "stauratia niepodoba się Andrzejowi Sadowskiemu gdysz w ku\n"
            "pie bierze, Sąd Ninieyszy Strony wyrozumiawszy y dobrze\n"
            "ie wyrozumiawszy nakazuie ze mu się niepodoba Chałupa\n"
            "wolno mu się będzie wyprowadzic wziąwszy sobie ludzi do\n"
            "wyprowadzenia, Ogrod zas ktory Wyprawiał y nawoził\n"
            "y Ogrodził, za ktory Wyprawę y nawoz ma Wytrzymać Bene\n"
            "dict Strzałkowski Lat Nro trzy Po tych Latach trzech wy\n"
            "trzymanych, wolno będzie Andrzejowi Sadowskiemu\n"
            "iako Swoie własne odebrac, iże sobie zadney rze\n"
            "czy nie obwarowali ani Wksięgi zadne roborowali"
        ),
    },
    {
        "nr_skanu": 719,
        "pagina": "fol. 352v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Józef Latoszowicz / Jozef Latoszowicz], [Maryasz Latoszowicz / Maryasz Latoszowicz], [Antoni Latoszowicz / Antoni Latoszowicz], [Jan Morel / Jan Morel], [Michał Grymuza / Michał Grymuza], [Antoni Szulciński / Antoni Szulcinski], [Wojciech Poskowicz / Woyciech Poskowicz], [Franciszek Poskowicz / Franciszek Poskowicz]",
        "kategoria": "Dekret",
        "opis_pozycji": "Wyrok w sprawie Józefa, Maryasza i Antoniego Latoszowiczów przeciw cechmistrzowi Janowi Morelowi (2 grzywny do kaplicy Różańcowej, 1 grzywna stronie, 4 grzywny sądowi, tydzień więzienia na skarbnicy, przeprosiny i upomnienie braci cechowych, aby obrali innego cechmistrza); poniżej początek dekretu w sprawie cechmistrza Michała Grymuzy i Antoniego Szulcińskiego przeciw Wojciechowi Poskowiczowi o pobicie w cechu.",
        "kwoty": "2 grzywny (kaplicy), 1 grzywna (stronie), 4 grzywny (sądowi), 4 grzywny koszta",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi\n"
            "Die Sabbathi in Crastino post Festum Sancti Joannis Baptistae\n"
            "Proxima 1734to Anno\n"
            "W sprawie y Akcyi między Sławetnym y Ucciwemi Jozefem Maryaszem\n"
            "y Antonim Latoszowiczami Aktorami a Pozwanym Janem Morelem\n"
            "ato ratione pobicia Aktorow y Zadania Złodzieystwa ktorego Złodziey\n"
            "stwa Aktor wywiodł się Sąd między Stronami kontrowersyje wyrozumia\n"
            "wszy y Inkwizycye wysłuchawszy iako się pozwany do tego przyznał\n"
            "żem mowił Złodzieie za ktore pobicie y zadanie Złodzieystwa ma\n"
            "dac pozwany do Fabryki grzywien dwie, do Kaplice Nay\n"
            "swiętszey Matki Rozancowey grzywna iedna Sądowi Grzywien Cztery\n"
            "Stronom za koszta y Omieszkania nie odpuszczonych Grzywien Cztery Więzienia na\n"
            "Skarbnicy po Oktawie Bożego Ciała aby siedział tydzien we dnie y w nocy z ktorego\n"
            "niema wynisc aż uspokoi w Grzywnach tak Koscioł Sąd y Strony\n"
            "po wysciu z więzienia aby publice w Urzędzie Oboym deprekacyą\n"
            "Stronom uczynił Zonie zas swey y Synowi z ktorych się Okazy a\n"
            "naywiększa do tey zwadki wsczęła aby przykazał Zonie aby się nie\n"
            "wadziła a Syn aby miał uszanowanie Cechowych Braci Tu\n"
            "dzesz pozwany aby zadnych kłotni nieważył się między bracią\n"
            "czynic gdyż teraz gdyby Sąd niespektował to by był rewokacyą\n"
            "musiał uczynic y sławę wrucic Aktorom Ozadanie zas nankostwa\n"
            "ieżeli chce niechay się wywodzi przy dwoch Urzędnych tureyszey dni\n"
            "w Urzędowie. Cechmistrzom aby sobie Bracia tego innego Obrali\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sław: Michałem Grymuzą y Antonim Szul\n"
            "cinskim Aktorami a Pozwanym Woyciechem Poskowiczem ato\n"
            "ratione pobicia się między sobą Sąd zwazywszy ex parte Woyciech[a]\n"
            "Poskowicza że był namowiony aby się wdał do Cechu od Anto\n"
            "niego Szulcinskiego y pierwey był bity tak od Michała Gry\n"
            "muzy iak y Od Szulcinskiego lubo zas stanął schytek bra\n"
            "ci Cechowych w Cechu aby wziął plagi Od ktorych plag Sąd"
        ),
    },
    {
        "nr_skanu": 720,
        "pagina": "fol. 353r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Wojciech Poskowicz / Woyciech Poskowicz], [Michał Grymuza / Michał Grymuza], [Antoni Szulciński / Antoni Szulcinski], [Franciszek Poskowicz / Franciszek Poskowicz], [Tomasz Tyrawski / Tomasz Tyrawski], [Andrzej Sadowski / Andrzey Sadowski], [Helena Tyrawczanka / Helena Tyrawczanka], [Stanisław Wilczyński / Stanisław Wilczynski Młynarz], [Maryanna Jaroszewiczówna / Maryanna Jaroszewiczowna], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Szymon Szankiewicz / Szymon Szankiewicz], [Adam Wilczyński / Adam Wilczynski], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Jakub Zysko / Jakub Zysko], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Gawlik / Jędrzey Gawlik]",
        "kategoria": "Dekret / Apelacja / Intromisja",
        "opis_pozycji": "Dokończenie dekretu przeciw Wojciechowi Poskowiczowi (1 grzywna sądowi, dylacja na świadków dla Antoniego Szulcińskiego i Franciszka Poskowicza, apelacja aktorów do dworu); intromisja ćwierci pola Tyrawskiej (między Tomaszem Tyrawskim a pustakiem Borzechowskiego) sprzedanej przez Andrzeja Sadowskiego i Helenę Tyrawczankę Stanisławowi Wilczyńskiemu młynarzowi podmiejskiemu i Maryannie Jaroszewiczównie za 80 zł (w zamian za chałupę); początek intromisji chałupy i ogródka zwanych Pankowskie.",
        "kwoty": "1 grzywna (sądowi); 80 zł (ćwierć pola)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "uwolnił Woyciecha Poskowicza ale temuż nakazuie aby dał Sądowi grzy\n"
            "wnę iedną y Aktorom publiczną deprekacyą uczynił koszta zas\n"
            "prawne y inne umarza Sąd co kolwiek Aktorowie stracili z wyde\n"
            "ronie rożnym Antoniemu Szulcinskiemu z Franciszkiem\n"
            "Poskowiczem o sciganie ku Kosciołowi daie się dyllacyi od dzis\n"
            "dnia za tydzien ktorzy aby z Swiadkami Stawali z kąd się Zwa\n"
            "dka między niemi wszczęła Aktorowa Strona tym Dekretem\n"
            "niekontentowała się appellowała sobie do Dworu\n\n"
            "Actum Crasnicij Coram Officio Composito die Sabbathi post Octauam\n"
            "Corporis Christi 1734to Anno\n"
            "Intromissya Cwierci pola nazwaney Tyrawska leżąca między miedza\n"
            "mi z iedney Strony Ucciwego Tomasza Tyrawskiego Cwierci Jego z\n"
            "drugiey Strony Pustaka Borzechowskiego poczynaiąca się od błonia\n"
            "od drogi ciągnąca się do Granic Popkowskich ktorey Cwierci nieby\n"
            "ło tylko Stay pięcioro Czystych reszta Stay zarośłych aż do Granic\n"
            "ktorą Cwierc pola przedali Sław Andrzey Sadowski y Helena Tyrawczon\n"
            "ka Małżonkowie Ucciwemu Stanisławowi Wilczynskiemu Młynarzowi\n"
            "Podmieyskiemu y Maryannie Jaroszewiczownie Małżonkom y Ich\n"
            "Sukcessorom Czasy wiecznemi w Summie złotych 80 ktorym dopusci\n"
            "li ex nunc realney Urzędowney Intromissyi y Spokoyney Possessyi na\n"
            "ktorey Intromissyi byli Sław: Mężowie Wawrzyniec Pilaszkiewicz\n"
            "Wuyt Szymon Szankiewicz Adam Wilczynski Szymon Marszałek\n"
            "Andrzey Zdybiowicz Burmistrze Jakub Zysko Franciszek Wietrzycki\n"
            "Jozef Latoszowicz Ławnicy Andrzey Sadowski Pisarz ktorzy według\n"
            "Prawa Maydeburskiego po trzy kroc Obwoławszy przez Opatrznego Jędrzeia\n"
            "Gawlika Woznego pod Zieloną ruzgą Oddali\n\n"
            "Sub Eodem Actu\n"
            "Intromissya Chałupy y Ogrodka pod Gorą nazwaney Pankowskiey leżącej wedle Winiarni y drogi\n"
            "publiczney ku Lubelikowu idącey przy rzeczce ciągnącey się od rzeki"
        ),
    },
    {
        "nr_skanu": 721,
        "pagina": "fol. 353v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Stanisław Wilczyński / Stanisław Wilczynski], [Maryanna Jaroszewiczówna / Maryanna Jaroszewiczowna], [Andrzej Sadowski / Andrzey Sadowski], [Helena Tyrawczanka / Helena], [Lachman Słomowicz / Lachman Słomowicz], [Resia Senderówna / Resia Sendrowna], [Jędrzej Jankowicz / Jędrzey Jankowicz]",
        "kategoria": "Intromisja / Dekret / Apelacja",
        "opis_pozycji": "Dokończenie intromisji zamiany chałupy Pankowskiej (za 80 zł na rzecz Andrzeja Sadowskiego i Heleny Tyrawczanki od Stanisława Wilczyńskiego i Maryanny Jaroszewiczówny); wyrok w sprawie Żydów Lachmana Słomowicza i Resi Senderówny przeciw Jędrzejowi Jankowiczowi o rzeczy rzekomo zaginione ze skrzyni w komorze podczas szynkowania trunków u aktorów (3 poduszki, futro barankowe za 16 zł, obrus drelichowy, książka żydowska za 2 zł, koszule, trzewiki, gorset — sąd nakazuje przysięgę pozwanym, lecz aktor apeluje do ekonoma).",
        "kwoty": "80 zł (zamiana); 16 zł (futro), 2 zł (książka żydowska)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ktorą Chałupę puscili w Zamiany za Cwierc pola nazwaną Tyrawską\n"
            "elle między pustakiem Borzechowskiego Ucciwy Stanisław Wilczynski y\n"
            "Maryanna Jaroszewiczowna Małżonkowie Sław Andrzejowi Sadowskiemu\n"
            "y Helenie Tyrawczance Małżonkom y Ich Sukcessorom Czasy wiecznemi w Summie\n"
            "Złotych Osmdziesiąt Okrom zasiewu na ktorey Intromissyi byli\n"
            "Sław Mężowie cis iako Wyżey gdyz Obiedwie Intromissye iedne\n"
            "go Dnia\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi Feria Quarta post Festum Sanctae\n"
            "Margarithae Virg: et Mar: 1734to Anno\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem y Resią\n"
            "Sendrowną Aktorami a Pozwanym Ucciwym Jędrzeiem Jankowi\n"
            "czem ato ratione ukradzinia poduszek 3 Barankowe futro za kto\n"
            "re pretenduią Aktorowie zło Nro 16. Obrus drelichowy ieden książka\n"
            "Zydowska za nią zło: 2 Obrus wpółprzedarty Koszul dwie bru\n"
            "dnych Sznurówka y trzewiki Gorset pozwany ktora szynkowała\n"
            "w domu Aktorow y te rzeczy Sąd zwazywszy między Stronami\n"
            "Kontrowersyje ze lubo pozwani podięli się szynkowac u Aktorow\n"
            "y na ... Odebrali z tego trunku a Osobliwie gorzałki nie\n"
            "uskarżono y innych rzeczy tylko ze Skrzyni ktory Aktorowie\n"
            "nie Otwierali y prezentowali pozwanym ze ci takie o\n"
            "takie rzeczy Oddaiemy a Oddawszy w Opiekę y klucz dac\n"
            "potrzeba było dla Suspicyi Więc ze Aktorowie tych rzeczy\n"
            "nie Oddali pozwanym a są ukradzione w tych rzeczach Sąd\n"
            "nie Obwinia pozwanych y szkodowac niemogą na tym gdyż\n"
            "ich nie Odbierali iednak Sąd pozwanym nakazuie ze za\n"
            "klucz ieno od Komory była ta Skrzynia z ktorey pogineły te rzeczy\n"
            "cisz pozwani maią Jurament wykonac w piątek da Bog\n"
            "przyszły w tę rotę iako tych Sami niebrali ani kogo przena"
        ),
    },
    {
        "nr_skanu": 722,
        "pagina": "fol. 354r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Jędrzej Jankowicz / Jędrzey Jankowicz], [Lachman Słomowicz / Lachman Słomowicz], [Maryanka Żydówka / Niewierna Maryanka], [Józef Latoszowicz / Jozef Latoszowicz], [Jan Fissier / Jan Fissier kotlarz], [Kazimierzowa Pilaszkiewiczowa / Kazimirzowa Pilaszkiewiczowa], [Marcinowa Stachowiczowa / Marcinowa Stachowiczowa]",
        "kategoria": "Apelacja / Dylacja / Obdukcja / Intromisja",
        "opis_pozycji": "Dokończenie wyroku z #721 (apelacja aktorów do ekonoma); dylacja między Żydówką Maryanką a Józefem Latoszowiczem o zadanie złodziejstwa; podwójna obdukcja z bójki przed św. Marią Magdaleną 1734 r.: Jana Fissiera kotlarza (podrapany nos, policzki, szyja, pogryziony palec, rana na twarzy — oskarża Kazimierzową Pilaszkiewiczową) oraz Kazimierzowej Pilaszkiewiczowej (podbite oko, spuchnięty nos, zakrwawiona podwiką i koszula — oskarża Jana Fissiera kotlarza); poniżej początek intromisji chałupy i ogrodu z testamentu Marcinowej Stachowiczowej.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ięli aby ukradł ani wiedzą o takowym ktoby ich miał ukrast y na tym\n"
            "przysięgac będą iako pod dziewią wzięła postac tym Dekretem Aktor[o]\n"
            "wa Strona niekontentowała się ale sobie appellowała do Wielmożnego JMci\n"
            "Pana Ekonoma\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Maryanką Aktorką a Pozwanym\n"
            "Sław: Jozefem Latoszowiczem ato ratione Zadania Złodzieystwa\n"
            "Aktorce iako Aktorka powiada ze Jey zadał Pozwany na co\n"
            "ma Aktorka Swiadkow Stawic dwoch Katolikow na Srodę da\n"
            "Bog przyszłą y aby bez pozwow Obiedwie Strony pod temi termina\n"
            "mi Stawali\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali\n"
            "et Scabinali Jurato Crasnicensi Feria Secunda\n"
            "ante Festum Sanctae Mariae Magdalenae 1734to Anno\n"
            "Obductio Ucciwego Jana Fissiera Kotlarza ktory pokazał takowe\n"
            "rany na nosie dwie ranki na Obu policzkach dwa razy zdrapane na\n"
            "szyi we trzech mieyscach zdrapane palec u lewey ręki zębami na\n"
            "członek nabrusiek zdarta Skura y Około paznogcia zębami Skura\n"
            "przekąsona na twarzy tayna krwią na Koszuli y za koszulę pokazał kto\n"
            "remu podrapaniu pokąsaniu y skalaniu taynami krwawemi daie\n"
            "Winę Kazimirzowey Pilaszkiewiczowey\n\n"
            "Sub Eodem Actu\n"
            "Obductio Ucciwey Kazimirzowey Pilaszkiewiczowey ktora pokazała takowe\n"
            "rany Oko lewe y iagoda lewa sinie y krwią zaszłe nosa koniec zapuchły\n"
            "w policzek lewy uderzona od ktorego uderzenia z nosa y z gęby krew szła\n"
            "podwikę fartuch y koszulę krwią zbroczone pokazała ktoremu pobi\n"
            "ciu daie Winę Ucciwemu Janowi Fissierowi Kotlarzowi\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi\n"
            "Feria 6ta ante Festum Sancti Jacobi Apostoli 1734 Ano\n"
            "Intromissya Chałupy Ogroda legowaney testamentem Ucciwey Marcinowey\n"
            "Stachowiczowey y Jey Sukcessorom do Chałupy kiedy interessował się Ucciwy"
        ),
    },
    {
        "nr_skanu": 723,
        "pagina": "fol. 354v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Kazimierz Stachowicz / Kazimirz Stachowicz], [Błażej Stachowicz / Błazeia], [Marcin Stachowicz / Marcina], [Antoni Szulciński / Antoniego Szulcinskiego], [Szymon Marszałek / Szymon Marszałek], [Wojciech Tokarz / Woyciech Tokarz], [Jakub Zysko / Jakub Zysko], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Jędrzeia Gawlika], [Adamowa Głowacka / Adamowa Głowacka], [Kazimierz Tokarczyk / Kazimirzowi Tokarczykowi Stasiu], [Antoni Latoszowicz / Antoniego Latoszowicza], [Stanisław Wilk / Stanisław Wilk Młynarz], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Józef Latoszowicz / Jozef Latoszowicz]",
        "kategoria": "Intromisja / Protestacja / Wizja",
        "opis_pozycji": "Dokończenie intromisji chałupy i ogrodu po Marcinowej Stachowiczowej (rezygnacja Kazimierza Stachowicza, syna Błażeja, na rzecz Antoniego Szulcińskiego przy burmistrzu Szymonie Marszałku, ławnikach Wojciechu Tokarzu, Jakubie Zysku, Franciszku Kosiołcie, pisarzu Andrzeju Sadowskim i słudze Jędrzeju Gawliku); protestacja i obdukcja wdowy Adamowej Głowackiej ciężko pobitej przez Kazimierza Tokarczyka (Stasia) i żonę o gruszkę na polu; wizja słabego dziecięcia Antoniego Latoszowicza uderzonego kłębkami konopnymi przez pijanego młynarza podmiejskiego Stanisława Wilka (oglądali Franciszek Wietrzycki, Franciszek Kosiołto, Józef Latoszowicz).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Kazimirz Stachowicz iako Syn Nieboszczyka Błażeia a Brat rodzony takze\n"
            "Nieboszczyka Marcina do ktorey to Chałupy reces czyni y donacyą czyni\n"
            "dopuszczaiąc do wolney Intromissyi Primi Voti swą bratową Nieboszczyka Marci\n"
            "na brata swego rodzonego Małżonkę Secundi Voti Antoniego Szulcin\n"
            "skiego Małżonkę y Ich Sukcessorow Czasy Wiecznemi na ktorey Intromissyi\n"
            "byli Sławetni Mężowie Szymon Marszałek Bur: Woyciech Tokarz Jakub\n"
            "Zysko Franciszek Kosiolto Ławnicy Andrzey Sadowski Pisarz ktorzy\n"
            "Według prawa Maydeburskiego po trzy kroc Obwoławszy przez Jędrzeia Gawli\n"
            "ka Sługę mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi in Vigilia Assumptionis Beatissimae\n"
            "Virginis Mariae 1734to Anno\n"
            "Przed tenże Urząd Osobiście Stanąwszy Ucciwa Adamowa Głowacka Wdowa z\n"
            "Wielkim Zalem protestowała się y swe razy widome pokazała na niewidome\n"
            "zas uskarżała iako naprzod głowę pięsciami y kark zbity Ręce lewe sinie y\n"
            "krwią zaszłe palec zębami z tarczycy przekąszony krzyż widłami stłuczony\n"
            "y udo sinie odtłuczone y krwią zaszłe od ktorego bicia w głowę y w tarcz\n"
            "gęby y nosem krew szła ktoremu pobiciu daie Winę Ucciwemu Kazimirzowi\n"
            "Tokarczykowi Stasiu y Małżonce ato pobicie z tey racyi ze Nieboszczyk przed\n"
            "testamentem Mąz wsadził Gruszkę na Staiowym polu Kazimirza Tokar\n"
            "czyka y z Samą zaszli na te gruszki trzyie iako naszli protestantka\n"
            "przyszła y poczęła zbierac iako swe gruszki Oni ią zamiast gruszek\n"
            "zbili\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi Feria Tertia ante Festum Sancti Idzi\n"
            "Abbatis 1734to Anno\n"
            "Visia dziecięcia słabego ktore dziecię będąc zdrowe w Dzień Niedziel\n"
            "ny przyszedłszy w Dom Ucciwego Antoniego Latoszowicza a Oyca tegosz\n"
            "dziecięcia, Ucciwy Stanisław Wilk Młynarz podmieyski podpity żądaiąc\n"
            "nań miał pięc Kłębkow Konopnych na burtę Swey Zonie a ze nie mo\n"
            "gąc w prętce wyrobic tenze Młynarz począł konfundowac y kazał sobie\n"
            "kłębki Oddac Antoni Latoszowicz kłębki zdjąwszy z kołka y na\n"
            "stole położył Młynarz w te kłębki chciał spalic a On niedopuszczał"
        ),
    },
    {
        "nr_skanu": 724,
        "pagina": "fol. 354v (dublet mikrofilmowy skanu #723)",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Kazimierz Stachowicz / Kazimirz Stachowicz], [Antoni Szulciński / Antoniego Szulcinskiego], [Szymon Marszałek / Szymon Marszałek], [Wojciech Tokarz / Woyciech Tokarz], [Jakub Zysko / Jakub Zysko], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Jędrzeia Gawlika], [Adamowa Głowacka / Adamowa Głowacka], [Kazimierz Tokarczyk / Kazimirzowi Tokarczykowi], [Antoni Latoszowicz / Antoniego Latoszowicza], [Stanisław Wilk / Stanisław Wilk Młynarz], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Józef Latoszowicz / Jozef Latoszowicz]",
        "kategoria": "Dublet mikrofilmowy / Intromisja / Protestacja / Wizja",
        "opis_pozycji": "Klatka podwójna (dublet mikrofilmowy karty fol. 354v ze skanu #723): zawiera identyczny zapis intromisji chałupy i ogrodu po Marcinowej Stachowiczowej na rzecz Antoniego Szulcińskiego, protestacji i obdukcji Adamowej Głowackiej pobitej o gruszki przez Kazimierza Tokarczyka oraz wizji słabego dziecięcia Antoniego Latoszowicza uderzonego kłębkami przez młynarza Stanisława Wilka.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "[Klatka podwójna — dublet mikrofilmowy karty fol. 354v ze skanu #723]\n"
            "Kazimirz Stachowicz iako Syn Nieboszczyka Błażeia a Brat rodzony takze\n"
            "Nieboszczyka Marcina do ktorey to Chałupy reces czyni y donacyą czyni\n"
            "dopuszczaiąc do wolney Intromissyi Primi Voti swą bratową Nieboszczyka Marci\n"
            "na brata swego rodzonego Małżonkę Secundi Voti Antoniego Szulcin\n"
            "skiego Małżonkę y Ich Sukcessorow Czasy Wiecznemi na ktorey Intromissyi\n"
            "byli Sławetni Mężowie Szymon Marszałek Bur: Woyciech Tokarz Jakub\n"
            "Zysko Franciszek Kosiolto Ławnicy Andrzey Sadowski Pisarz ktorzy\n"
            "Według prawa Maydeburskiego po trzy kroc Obwoławszy przez Jędrzeia Gawli\n"
            "ka Sługę mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi in Vigilia Assumptionis Beatissimae\n"
            "Virginis Mariae 1734to Anno\n"
            "Przed tenże Urząd Osobiście Stanąwszy Ucciwa Adamowa Głowacka Wdowa z\n"
            "Wielkim Zalem protestowała się y swe razy widome pokazała na niewidome\n"
            "zas uskarżała iako naprzod głowę pięsciami y kark zbity Ręce lewe sinie y\n"
            "krwią zaszłe palec zębami z tarczycy przekąszony krzyż widłami stłuczony\n"
            "y udo sinie odtłuczone y krwią zaszłe od ktorego bicia w głowę y w tarcz\n"
            "gęby y nosem krew szła ktoremu pobiciu daie Winę Ucciwemu Kazimirzowi\n"
            "Tokarczykowi Stasiu y Małżonce ato pobicie z tey racyi ze Nieboszczyk przed\n"
            "testamentem Mąz wsadził Gruszkę na Staiowym polu Kazimirza Tokar\n"
            "czyka y z Samą zaszli na te gruszki trzyie iako naszli protestantka\n"
            "przyszła y poczęła zbierac iako swe gruszki Oni ią zamiast gruszek\n"
            "zbili\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi Feria Tertia ante Festum Sancti Idzi\n"
            "Abbatis 1734to Anno\n"
            "Visia dziecięcia słabego ktore dziecię będąc zdrowe w Dzień Niedziel\n"
            "ny przyszedłszy w Dom Ucciwego Antoniego Latoszowicza a Oyca tegosz\n"
            "dziecięcia, Ucciwy Stanisław Wilk Młynarz podmieyski podpity żądaiąc\n"
            "nań miał pięc Kłębkow Konopnych na burtę Swey Zonie a ze nie mo\n"
            "gąc w prętce wyrobic tenze Młynarz począł konfundowac y kazał sobie\n"
            "kłębki Oddac Antoni Latoszowicz kłębki zdjąwszy z kołka y na\n"
            "stole położył Młynarz w te kłębki chciał spalic a On niedopuszczał"
        ),
    },
    {
        "nr_skanu": 725,
        "pagina": "fol. 355r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Antoni Latoszowicz / Antoni Latoszowicz], [Stanisław Wilk / Stanisław Wilk Młynarz], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Franciszek Kosiołta / Franciszek Kosiolto], [Józef Latoszowicz / Jozef Latoszowicz], [Stanisław Kidacki / Stanisław Kidacki], [Maryasz Fruga / Maryasz Fruga], [Jan Chodziejowski / z Chodziejowskim]",
        "kategoria": "Wizja / Dekret kontumacyjny / Protestacja",
        "opis_pozycji": "Dokończenie wizji dziecka Antoniego Latoszowicza (ławnicy Franciszek Wietrzycki, Franciszek Kosiołto, Józef Latoszowicz stwierdzili spuchnięte i zapadłe piersi dziecka po rzuceniu kłębkami w kołyskę przez Stanisława Wilka); wyrok kontumacyjny przeciw Stanisławowi Wilkowi (2 grzywny per medium parti et judicio za niestawiennictwo); protestacja Stanisława Kidackiego przeciw Maryaszowi Frudze o zarzucenie kradzieży 7 skór i 6 kaczek z Janem Chodziejowskim; początek kolejnej sesji w sprawie Antoniego Latoszowicza.",
        "kwoty": "2 grzywny (per medium parti et judicio)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "mowiąc ze ich sobie w domu swym spalisz anie w moim potym się rozgniewawszy rzu[cił]\n"
            "ręką kłębki w kołyskę na dziecię piersi od ktorego uderzenia w piersi dzie\n"
            "cięcia wieczor dziecię się rozpaliło y kołki przed poczęły ktore dziecię widzie[li]\n"
            "z Urzędu Woytowskiego Sław Mężowie Franciszek Wietrzycki Franciszek\n"
            "Kosiolto Jozef Latoszowicz Ławnicy ktorzy pod przysięgą na Urząd Swoy\n"
            "widzieli ze dziecię duzo słabe piersi wyparte a dołek zapadły y duzo stękało\n"
            "ktoremu Młynarzowi daią Winę Antoni Latoszowic y z Małżonką Swoią ze z tey\n"
            "Okazyi Słabe zostało gdysz Zdrowe było\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali Jurato Crasnicensi\n"
            "die Sabbathi post Festum Sancti Idzi Abbatis 1734\n"
            "Będąc przypozwanym Ucciwy Stanisław Wilk Młynarz podmieyski\n"
            "na instancyą Ucciwego Antoniego Latoszowicza dwiema pozwami y trze\n"
            "ci raz był Obesłanym aby stawał do sprawy o uderzenie naprzod o nascie\n"
            "Chałupy Aktora będąc pijanym y z swą Żoną y O uderzenie kłębkami\n"
            "dziecięcia Aktorowego od ktorego uderzenia dziecię duzo słabe a do\n"
            "tego gdy był pozwami pozywany odgrażał Aktorowi ze ieżeli się mało dosta\n"
            "ło to się mu dostanie więcey. Więc za iego nieposłuszeństwo Sądu iest Contu\n"
            "max in Cujus Contumationem decernitur poena duo Marcarum per\n"
            "medium Parti et Judicio\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasni\n"
            "censi in Vigilia Nativitatis Beatissimae Virginis Mariae 1734to\n"
            "Przed tenże Urząd personaliter Stanąwszy Sław: Stanisław Kidacki z wielkim\n"
            "Zalem protestował się przeciw Ucciwemu Maryaszowi Frudze iż On zapomnia\n"
            "wszy boiazni Bozey y miłosci blisniego protestantowi bez dania Okazyi na\n"
            "gospodzie trzeźwym będącego przy ludziach tako wielu wiary godnych zadał\n"
            "Złodzieystwo zes ziadł u siebie w domu z Chodziejowskim moich skur siedm\n"
            "y kaczek szesc y o botow kazał się protestantowi zrzec co protestant nie\n"
            "winną swą konfuzyą znosił oswiadczywszy ludziom ktorzy za Swiadkow\n"
            "będą\n\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali\n"
            "Jurato Crasnicensi Feria 6ta post Festum Nativitatis\n"
            "Beatissimae Virginis Mariae 1734 Anno\n"
            "W sprawie y Akcyi między Ucciwym Antonim Latoszowiczem y Małżonką"
        ),
    },
]

main_data.extend(part29_scans)
with open("main_data_j26_part29.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part29.json: łącznie {len(main_data)} skanów (dodano {len(part29_scans)} nowych).")
