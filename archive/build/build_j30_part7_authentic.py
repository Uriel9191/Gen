#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 (końcowa) Jednostki 30 (skany 151-176 z 176, pag. 76-88 + metryka końcowa, lata 1738-1752 / 1827 / 1959).
Łączy rekordy Partii 1-6 (#1-#150) z nowymi rekordami (#151-#176) do main_data_j30_part7.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part6.json", "r", encoding="utf-8") as f:
    part6 = json.load(f)

records_part7 = [
    {
        "nr_skanu": "151",
        "pagina": "pag. 76",
        "data_rok": "1738, 1746",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (zeznający); Wojciech Michotek (instygator / aktor); Andrzej Pionek (instygator / aktor); "
            "Jakub Troyczak (wspomniany); Wojciechowa Kaweyna [Wojciechowa Kaweyska] (wdowa, pozwana)"
        ),
        "kategoria": "Dekret / Zeznania / Spór o grunt",
        "opis_sprawy": "Trzy wpisy z 1746 i czerwca 1738 r.: 1) dokończenie dekretu z początku 1746 r. (spłata długu w 3 ratach po 4 zł 15 gr na św. Julian, Wniebowzięcie NMP i św. Franciszka, oraz nakaz sprzedaży stodoły przedmieszczaninowi, a nie Żydowi); 2) zeznanie Tomasza Młynarczyka na instancję Wojciecha Michotka i Andrzeja Pionka o wycinaniu płota pod ich gruntami (namawiał go Jakub Troyczak); 3) sprawa Wojciecha Michotka i Andrzeja Pionka przeciw wdowie Wojciechowej Kaweynej o podcięty płot przy łące bez czynszu dworskiego (ciąg dalszy na pag. 76v).",
        "kwoty_i_podatki": "3 raty po 4 zł 15 gr (13 zł 15 gr)",
        "transkrypcja": (
            "76.\n"
            "...w Dekrecie inszym Sąd między Stronami sprawę wyrozumiawszy nakazuie pozwany aby pomieniony dług wypłacił trzema ratami po Złotych 4 y gr 15 pierwsza rata na Swięty Julian, druga na Wniebowzięcie Nayswiętszey Panny Maryi, trzecia na Swięty Franciszek a broń Boże jakiego przypadku na pozwaną by nie mogła pomienionego długu Aktorowi oddać więc tegoż długu ma Aktorka na stodole rekwirować którą aby według rady y uwagi Sądu siedliskiey przedała ją Przedmieszczaninowi który się trafi tegoż zaś Dekretu ninieyszego zastrzega żeby ta stodoła nie była przedana Żydowi aby się przedmieścia nie rujnowały do ostatka.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Tomasz Młynarczyk będąc przypozwanym na Instancyą Uczciwych Woyciecha Michotka y Andrzeja Pionka ato ratione płota wycinanego po dwa razy pod gruntami pomienionych Michotka y Pionka. Tenże pomieniony Tomasz Młynarczyk zeznał tacto pectore żem ja tego płota nie wycinał ani miałem wycinać y owszem mnie pierwszy raz Jakub Troyczak namawiał żebym z pary kołkow witek od witek oćwiczał y to już w tey pary kołkow co już były ujęte niemi płot y to zeznał że tego nie wiem kto pierwszy raz płot ten podcinał a nim z siekierą u niego nie postał.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi in Vigilia Sancti Joannis Baptistae pxa 1738\n"
            "W sprawie y Akcyi między Uczciwemi Woyciechem Michotkiem y Andrzejem Pionkiem Aktorami a Pozwaną Uczciwą Woyciechowską Kaweyną Wdową ato ratione podciętego płota na łące Aktorow która łąka z dawna do ich gruntow należała bez czynszu dworskiego do którego podcinania pozwana przyznała się żem kazała swemu parobkowi ale z tey racyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "152",
        "pagina": "pag. 76v",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Wojciech Michotek (aktor); Andrzej Pionek (aktor); Wojciechowa Kaweyna [Wojciechowa Kaweyska] (wdowa, pozwana); "
            "Jan Chodejowski (aktor); Maciej Fruga (pozwany)"
        ),
        "kategoria": "Dekrety (szkoda i komorne)",
        "opis_sprawy": "Dwa dekrety z czerwca 1738 r.: 1) dokończenie sprawy Wojciecha Michotka i Andrzeja Pionka przeciw Wojciechowej Kaweynej o podcięcie płota i wypasienie łąki (nakaz 2 grzywien aktorom, 2 grzywien Sądowi, 2 dni więzienia oraz vadium 20 grzywien i siedzenia za kłodką za dalsze podcinanie płotów); 2) sprawa Jana Chodejowskiego przeciw Maciejowi Frudze o niedopłacenie 2 zł komornego (sąd przyznaje 1 zł komornego, ganiąc pozwanego za samowolne grabienie bez pozwolenia sądu — dokończenie na pag. 77).",
        "kwoty_i_podatki": "2 grzywny aktorom, 2 grzywny Sądowi, vadium 20 grzywien; 1 zł komornego",
        "transkrypcja": (
            "76v\n"
            "...iż żem miała wielką krzywdę od Andrzeja Pionka że mnie pobił y całą potłukł która do tych czas chora iest co pozwana w tym powinna się była przed Sądem żalić a ze złości płota nie kazać wycinać y sama chcąc szkody robić tak w płocie tak w łące na którą koni nagnano y pasiono do którey łąki Aktorowie wyprowadzali Urząd na kondescencyą którą tego Urzędu nauga czas obojny przyznał Aktorom czasy wiecznemi jako się do ich gruntow należy jako zapis świadczy Woyciecha Michotka że się ta łąka należy do jego gruntu. Sąd między Stronami sprawę wyrozumiawszy y one scrutyniowawszy nakazuie pozwanej aby Aktorom dała za zrudnowanie płota koszta prawne y omieszkania tudzież y łąki wypasienie grzywien dwie, Sądowi grzywien dwie y więzienia dwa dni z którego nie ma zchodzić póki nie uspokoi tak Aktorow jako y Sąd. Aktorom się też nakazuie ninieyszym Dekretem aby krzywdy nie czynili pozwanej. A do tey łąki aby się nikt nie ważył interessować albo więcey płotow podcinać sub vadio grzywien 20 per medium parti et Judicio y więzienia niedziel dwie za kłodką siedzieć.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Quarta post Festum Sancti Joannis Baptistae pxa 1738no Anno\n"
            "W sprawie y Akcyi między Sławetnym Janem Chodejowskim Aktorem sprawy a Pozwanym Uczciwym Maciejem Frugą ato ratione nie dosiedzenia Aktora o niedopłacenie komornego którego na ten czas u Aktora w domu nie było. Sąd między Stronami sprawę wyrozumiawszy y między niemi pracowicie zważywszy nakazuie Aktorowi aby pozwanemu dał komornego złoty jeden gr 0 lubo się należało złotych dwa od Aktora pozwanemu ale Sąd odcina że Aktor wygody nie miał y nie domieszkał a do tego że się pozwany ważył bez pozwolenia Sądu grabić Aktora ten zaś..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "153",
        "pagina": "pag. 77",
        "data_rok": "1738, 1747",
        "osoby_i_podmioty": (
            "Jan Chodejowski (protestant); Maciej Fruga (pozwany); "
            "Antoni Petrykowski (rezydent); Grzegorz Pitaszkiewicz (ustępujący rezydent); "
            "Szymon Szankiewicz [Szymon Frankiewicz?] (rezydent); Wojciech Potokowicz (ustępujący rezydent)"
        ),
        "kategoria": "Protestacja / Rezydencje / Taksy zbóż",
        "opis_sprawy": "Pięć wpisów z 1738 i 1747 r.: 1) dokończenie sprawy J. Chodejowskiego vs M. Fruga; 2) odebranie rezydencji przez Antoniego Petrykowskiego od Grzegorza Pitaszkiewicza na kwartał (9 stycznia 1747); 3) Targ Śródpostny 1747 (pszenica ozima 14 zł, jara 12 zł, żyto 9 zł, jęczmień 7 zł, tatarka 7 zł, owies 5 zł); 4) Targ Świętojański 1747 (pszenica ozima 14 zł, jara 12 zł, żyto 9 zł, jęczmień 6 zł 10 gr, tatarka 7 zł, owies 5 zł); 5) odebranie rezydencji przez Szymona Szankiewicza [Frankiewicza] od Wojciecha Potokowicza na 3 miesiące (11 lipca 1747).",
        "kwoty_i_podatki": "Targi 1747: pszenica ozima 14 zł, jara 12 zł, żyto 9 zł, jęczmień 6 zł 10 gr–7 zł, tatarka 7 zł, owies 5 zł",
        "transkrypcja": (
            "77.\n"
            "...kazał się nie kłaniać y on tym na tey gospodzie nie postał jakoby był nie proszony o co iterum atque iterum protestant protestował się.\n"
            "Nowy Rok 1747\n"
            "W tymże Roku Dnia 9 Stycznia Odebrał Rezydencyą Sławetny Antoni Petrykowski od Sławetnego Grzegorza Pitaszkiewicza na Kwartał.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Laetare Proxima Anno Dni 1747\n"
            "Targ Srodopostny w takiey cenie były Zboża Miary Lubelskiey:\n"
            "Pszenica Ozimia po Złotych Czternascie\n"
            "Jara Pszenica po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Dziewięć\n"
            "Jęczmień po Złotych Siedm\n"
            "Tatarka po Złotych Siedm\n"
            "Owies po Złotych Pięć\n"
            "Grochu nie było na tym targu\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sanctorum Petri et Pauli Apostolorum Proxima Anno Dni 1747\n"
            "Targ Swięto Jański:\n"
            "Pszenica Ozimia po Zło: Czternascie\n"
            "Jara Pszenica po Zło Dwanascie\n"
            "Żyto Ozimie po Zło. Dziewięć\n"
            "Jęczmień po Złotych Szesc po groszy dziesięć\n"
            "Tatarka po Złotych Siedm\n"
            "Owies po Zło: Pięć\n"
            "Grochu nie było na tymże targu nie było\n"
            "W Roku Wyżey Wyrażonym Dnia 11 Lipca Odebrał Sławetny Szymon Szankiewicz Rezydencyą od Sławetnego Woyciecha Potokowicza na Trzy Miesiące."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "154",
        "pagina": "pag. 77v",
        "data_rok": "1747–1748",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz [Grzegorz Pitaszkiewicz] (rezydent); Szymon Szankiewicz [Szymon Frankiewicz?] (ustępujący rezydent); "
            "Antoni Petrykowski (rezydent); Wojciech Potokowicz (rezydent); "
            "Wawrzyniec Starobrat (libertowany budujący się)"
        ),
        "kategoria": "Rezydencje / Taksa zboża / Libertacja",
        "opis_sprawy": "Pięć wpisów z lat 1747–1748: 1) odebranie rezydencji przez Grzegorza Pilaszkiewicza od Szymona Szankiewicza (12 października 1747); 2) odebranie rezydencji przez Antoniego Petrykowskiego od Grzegorza Pilaszkiewicza (12 stycznia 1748); 3) Targ Śródpostny 1748 (pszenica ozima 10 zł, jara 8 zł, żyto 5 zł 15 gr, jęczmień 4 zł 15 gr, tatarka 4 zł, owies 4 zł); 4) odebranie rezydencji przez Wojciecha Potokowicza od Antoniego Petrykowskiego (11 kwietnia 1748); 5) libertacja od podatków miejskich i szarwarków (z wyjątkiem podatków Rzeczypospolitej) na 6 niedziel do roku (od św. Jana 1748 do św. Jana 1749) dla nowo budującego się Wawrzyńca Starobrata.",
        "kwoty_i_podatki": "Targ Śródpostny 1748: pszenica ozima 10 zł, żyto 5 zł 15 gr; libertacja 1 rok i 6 niedziel",
        "transkrypcja": (
            "77v\n"
            "W Roku Wyżey Wyrażonym Dnia 12 Października Odebrał Rezydencyą Sławetny Grzegorz Pilaszkiewicz od Sławetnego Szymona Szankiewicza na Trzy Miesiące.\n"
            "W Roku 1748 Dnia 12 Stycznia Odebrał Rezydencyą Sławetny Antoni Petrykowski od Sławetnego Grzegorza Pilaszkiewicza na Trzy Miesiące.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Laetare Proxima Anno Domini 1748\n"
            "Targ Srodopostny in genere Zboża Korzec Miary Lubelskiey:\n"
            "Pszenica Ozimia po Złotych Dziesięć\n"
            "Pszenica Jara po Złotych Osm\n"
            "Żyto Ozimie po Złotych Pięć y groszy piętnascie\n"
            "Jęczmień po Złotych Cztery y po groszy piętnascie\n"
            "Tatarka po Złotych Cztery\n"
            "Owies po Złotych Cztery\n"
            "Grochu na Targu nie było\n"
            "W tymże Roku wyżey wyrażonym Dnia 11 Kwietnia Odebrał Sławetny Woyciech Potokowicz Rezydencyą od Sławetnego Antoniego Petrykowskiego na Trzy Miesiące.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Festum Solennis Adventus Spiritus Sancti Proxima Anno Domini 1748\n"
            "Według dawnego zwyczaju że nowo budującym się dawano libertacyą do Roku Sześciu Niedziel stosując się do tegoż zwyczaju dajemy Urzędnicy Oboynego Urzędu Uczciwemu Wawrzyńcowi Starobratowi libertacyą od Swiętego Jana Chrzciciela aż do przyszłego Swiętego Jana w Roku 1749 ażeby był wolny od podatkow y szarwarkow excepto podatkow Rzeczy Pospolitey."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "155",
        "pagina": "pag. 78",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Jan Garczynski (sprzedawca z żoną Giertrudą); Giertruda Garczynska (sprzedawczyni); "
            "Tomasz Nowaczek (sąsiad miedzy); Wawrzyniec Joś (sąsiad miedzy); "
            "Jędrzey Joś [Jędrzej Joś] (nabywca z żoną Ewą); Ewa Josiowa (nabywczyni)"
        ),
        "kategoria": "Taksa zboża / Rezygnacja gruntu (Piasek)",
        "opis_sprawy": "Dwa wpisy z czerwca–lipca 1748 r.: 1) Targ Świętojański 1748 (pszenica ozima 11 zł, jara 8 zł, żyto bez kostrzewy 5 zł 15 gr, jęczmień 5 zł, tatarka 4 zł, owies 4 zł); 2) sprzedaż ćwierci roli na Przedmieściu Piasku między miedzami Tomasza Nowaczka a Wawrzyńca Josia przez Jana Garczynskiego i Giertrudę małżonkę jego Jędrzeiowi Josiowi i Ewie małżonce jego za 50 złp (intromisja na pag. 78v).",
        "kwoty_i_podatki": "Targ Świętojański 1748: pszenica ozima 11 zł, żyto 5 zł 15 gr; sprzedaż ćwierci roli na Piasku za 50 złp",
        "transkrypcja": (
            "78.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Secunda post Festum Sancti Joannis Baptistae Proxima Anno Dni 1748\n"
            "Targ Swięto Jański w takiej Cenie in genere Zboża w Krasniku Korzec Miary Lubelskiey:\n"
            "Pszenica Ozimia po Złotych Jedenascie\n"
            "Jara Pszenica po Złotych Osm\n"
            "Żyto Ozimie po Złotych pięć y groszy piętnascie bez kostrzewy\n"
            "Jęczmień po Złotych pięć\n"
            "Tatarka po Złotych Cztery\n"
            "Owies po Złotych Cztery\n"
            "Grochu na Targu nie było\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Domini 1748\n"
            "Przed Urzędem y Aktami Ninieyszemi Woytowskiemi y Ławniczemi y Radzieckiemi Przysięgłemi Kraśnickiemi Oblicznie stanąwszy Uczciwy Jan Garczynski y Giertruda Małżonka jego Zdrowi na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni jasnie jawnie dobrowolnie zeznali y wyrazliwemi słowy oboje wyznali iż ćwierć roli swoią własną nikomu nie zawiedzioną ani żadnym długiem onerowaną leżącą na Przedmieściu Piasku tu w Kraśniku między miedzami z jednej Uczciwego Tomasza Nowaczka z drugiej Uczciwego Wawrzyńca Josia ze wszystkim prawem y dziedzictwem tak jako oni trzymali y zażywali y jako ta ćwierć ograniczona iest przedali dali darowali y wiecznemi czasy rezygnowali Uczciwemu Jędrzeiowi Josiowi y Ewie Małżonce jego y ich Sukcessorom za summę Złotych Polskich Pięćdziesiąt monety y liczby w Koronie idącey w każdy złoty rachując po groszy trzydzieści gotowych y rzetelnie odliczonych pieniędzy y przez się odebranych z których odebrania y skutecznego odliczenia pomienionego kupca swego y jego sukcessorow przerzeczeni przedawcy kwitują y wolnym czynią wiecznemi czasy nic sobie prawa y dziedzictwa ani sukcessorom swoim do pomienioney ćwierci roli nie zostawując ale na pomienionych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "156",
        "pagina": "pag. 78v",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (burmistrz); Antoni Petrykowski (burmistrz); Wojciech Potokowicz (burmistrz); "
            "Maciej Latosiewicz (ławnik); Andrzej Sadowski [Andrzej Janowski?] (pisarz); Jędrzey Surowiak (sługa miejski); "
            "Augustyn Piasecki (sprzedawca z żoną Maryanną); Maryanna Piasecka (sprzedawczyni); Sebastyan Bartoszek (nieboszczyk, brat Maryanny); "
            "Jakub Pyzik (sąsiad miedzy); Jan Garczynski (nabywca z żoną Giertrudą); Giertruda Garczynska (nabywczyni)"
        ),
        "kategoria": "Intromisja / Rezygnacja gruntu (Piasek)",
        "opis_sprawy": "Dwa wpisy z lipca 1748 r.: 1) dokończenie rezygnacji i intromisja do ćwierci roli na Piasku dla Jędrzeja i Ewy Josiów przez sługę miejskiego Jędrzeja Surowiaka w obecności burmistrzów Grzegorza Pilaszkiewicza, Antoniego Petrykowskiego i Wojciecha Potokowicza, ławnika Macieja Latosiewicza i pisarza Andrzeja Sadowskiego; 2) sprzedaż ćwierci roli nazwanej Bartoszkowską po zmarłym Sebastyanie Bartoszku (między Jakubem Pyzikiem a pustą ćwiercią Smokowską) z chałupą i stodołą przez Augustyna i Maryannę Piaseckich Janowi i Giertrudzie Garczynskim za 70 złp (ciąg dalszy na pag. 79).",
        "kwoty_i_podatki": "70 złp za ćwierć roli Bartoszkowską z chałupą i stodołą",
        "transkrypcja": (
            "78v\n"
            "...pomienionych Kupcow Małżonkow swoich y ich Sukcessorow wlewając. Dopuszczając w pomienioną ćwierć roli przez się przedaną tymże Kupcom Małżonkom ex nunc przez Urząd realney Intromissyi y spokoyney possessyi którey ćwierci roli ciż Kupcy Małżonkowie mocni będą zażywać przedać dać darować y na swój pożytek y swoich Sukcessorow jaki będą chcieli naylepszy obracać bez żadney przeszkody różnych osob. Submittują się też wzwyż napisani Przedawcy Kupcow swoich od wszelakich impetycyi różnych osob tak pobliższych jako y odległych zastępować y oswobodzać ile tego potrzeba będzie według Prawa Maydeburskiego. Na teyże Intromissyi byli Sławetni Mężowie Grzegorz Pilaszkiewicz, Antoni Petrykowski, Woyciech Potokowicz Burmistrzowie Kraśniccy, Maciey Latosiewicz Ławnik, Andrzey Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę Mieyskiego pod zieloną ruzgą oddali co iest do Akt Ninieyszych zapisano.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami Woytowskiemi y Ławniczemi y Radzieckiemi Przysięgłemi Kraśnickiemi Oblicznie stanąwszy Uczciwy Augustyn Piasecki y Maryanna Małżonka jego Przedmieszczanie Kraśniccy Zdrowi na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni jasnie jawnie dobrowolnie Małżonek sam przez się Małżonka zaś z przytomnością jego samego jako Opiekuna dożywotniego zeznali y wyrazliwemi słowy wyznali iż ćwierć roli nazwaną Bartoszkowską po niegdy zmarłym Sebastyanie Bartoszku a Bracie rodzonym teyże Maryanny w Sukcessyi spadłą oraz y z chałupą y stodołą na teyże ćwierci nikomu nie zawiedzioną ani żadnym długiem onerowaną leżącą na Przedmieściu Piasku tu w Kraśniku z jednej Uczciwego Jakuba Pyzika z drugiej strony Smokowskiey pustey ćwierci ze wszystkim prawem państwem y dziedzictwem tak jako oni trzymali y zażywali y jako ta ćwierć ograniczona iest przedali dali darowali y wiecznemi czasy rezygnowali Uczciwemu Janowi Garczynskiemu y Giertrudzie Małżonce jego y ich Sukcessorom za summę Złotych Polskich Siedmdziesiąt monety y liczby w Koronie idącey w każdy złoty rachując po groszy trzydzieści gotowych y rzetelnie odliczonych pieniędzy y przez się odebranych z których odebrania y skutecznego odliczenia pomienionego kupca swego y jego sukcessorow przerzeczeni przedawcy kwitują y wolnym czynią wiecznemi czasy nic sobie prawa y dziedzictwa ani..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "157",
        "pagina": "pag. 79",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Szymon Szankiewicz [Szymon Frankiewicz?] (rezydent); Wojciech Potokowicz (ustępujący rezydent); "
            "Walenty Chłopczak (osadzony w więzieniu); Łukasz Młynarczyk [Łukasz Młynarczykowski] (ręczyciel); Andrzey Korpolak (ręczyciel); "
            "Ewa Jęsiowa [Ewa Josiowa?] (wdowa, protestantka); Michał Krzywiński (pozwany); Zbysławowa (niegdy pani); Krzywińska (pani)"
        ),
        "kategoria": "Intromisja / Rezydencja / Rękojmia / Protestacja",
        "opis_sprawy": "Cztery wpisy z lipca 1748 r.: 1) dokończenie intromisji ćwierci roli Bartoszkowskiej dla Jana i Giertrudy Garczynskich; 2) odebranie rezydencji przez Szymona Szankiewicza [Frankiewicza] od Wojciecha Potokowicza (11 lipca 1748); 3) rękojmia Łukasza Młynarczykowskiego i Andrzeja Korpolaka za Walentym Chłopczakiem osadzonym w więzieniu za znaleziony kawałek sukna szafirowego; 4) protestacja wdowy Ewy Jęsiowej przeciw Michałowi Krzywińskiemu o 20 zł złożone u matki pani Krzywińskiej i 40 zł zasłużonych u pani Zbysławowej (powtórnego małżeństwa pani Krzywińskiej).",
        "kwoty_i_podatki": "20 zł depozytu i 40 zł zasługi",
        "transkrypcja": (
            "79.\n"
            "...sukcessorom swoim do pomienioney ćwierci roli do chałupy y stodoły nie zostawując ale na pomienionych Kupcow Małżonkow swoich y ich Sukcessorow wlewając. Dopuszczając w pomienioną ćwierć roli przez się przedaną tymże Kupcom Małżonkom ex nunc przez Urząd realney Intromissyi y spokoyney possessyi którey ćwierci roli chałupy y stodoły ciż Kupcy Małżonkowie mocni będą zażywać przedać dać darować y na swój pożytek y swoich Sukcessorow jaki będą chcieli naylepszy obracać bez żadney przeszkody różnych osob. Submittują się też wzwyż napisani Przedawcy Kupcow swoich od wszelakich impetycyi różnych osob tak pobliższych jako y odległych zastępować y oswobodzać. Na tey Intromissyi byli ciż Urzędnicy jako wyżey co iest do Akt Ninieyszych zapisano.\n"
            "Działo się Dnia 11 Lipca w Roku 1748 że odebrał Rezydencyą Sławetny Szymon Szankiewicz od Sławetnego Woyciecha Potokowicza na trzy miesiące.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Sanctae Margarithae Virginis Proxima Anno Dni 1748\n"
            "Niżey na podpisie wyrażeni znamy skryptem naszym że służący u mnie moy Walenty Chłopczak y powiada że znalazł kawałek sukna szafirowego za czym będąc osadzonym w więzieniu którego wyręczamy z więzienia że in quantum by jaka była rekwizycyia od Sądu to powinni będziemy tego Chłopczaka do Sądu stawić każdego czasu na co jako pisać nieumiejętni swemi rękami kładziemy znaki krzyża świętego:\n"
            "Łukasz Młynarczykowski + , Andrzey Korpolak +\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Ewa Jęsiowa Wdowa Przedmieszczanka Kraśnicka Solennie z wielkim żalem protestowała się przeciw Panu Michałowi Krzywińskiemu oto że protestantka służąc przez lat kilka u JMPaniey pierwszego małżeństwa Paniey Zbysławowej a powtórnego małżeństwa Paniey Krzywińskiej za które lata smość Pani Krzywińska żadnych zasług nie dała jeszcze do tego miała w schowaniu u Matki JMPaniey Krzywińskiej Złotych Dwadzieścia co sobie protestantka tak schowanych pieniędzy jako y zasłużonych Złotych Czterdziestu pretenduie o co iterum atque iterum protestantka protestuie się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "158",
        "pagina": "pag. 79v",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Maciej Pożyński (JMć Pan, manifestant); Jakub Krzywiński (pozwany); Krzywińska (JMć Pani); "
            "Żychliński (JMć Pan z małżonką); Politanski (JMć Pan, towarzysz frejkompanii J.K.M.); "
            "Tomaszowa Leppina [Tomaszowa Łeppina?] (wdowa); Tomasz Młynarczyk (ręczyciel); Antoni Tokarczyk (ręczyciel); Maciej Iwanik [Maciej Iwańko?] (uwięziony); "
            "Grzegorz Pilaszkiewicz (rezydent); Szymon Szankiewicz [Szymon Frankiewicz?] (ustępujący rezydent); Stanisław Kroll (młynarz)"
        ),
        "kategoria": "Manifestacja szlachecka / Rękojmia / Rezydencja / Kontrakt",
        "opis_sprawy": "Cztery wpisy z sierpnia–października 1748 r.: 1) manifestacja JMci Pana Macieja Pożyńskiego przeciw Jakubowi Krzywińskiemu o najazd na folwark wyżnicki 8 lipca z groźbą zabicia, przy świadkach JMci Pani Krzywińskiej, JMci Państwie Żychlińskich i towarzyszu frejkompanii J.K.M. JMci Panu Politanskim; 2) poręczenie Tomasza Młynarczyka i Antoniego Tokarczyka (krzyżami) na prośbę wdowy Tomaszowej Leppiny za jej synem Maciejem Iwanikiem pod zakładem 50 grzywien; 3) odebranie rezydencji przez Grzegorza Pilaszkiewicza od Szymona Szankiewicza (14 października 1748); 4) kontrakt młynarza Stanisława Krolla z Urzędem Kraśnickim na robotę za 4 bite talary i 2 naczynia trunku (dokończenie na pag. 80).",
        "kwoty_i_podatki": "Zakład 50 grzywien; kontrakt 4 bite talary i 2 naczynia trunku",
        "transkrypcja": (
            "79v\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Transfigurationis Domini Proxima Anno Dni 1748\n"
            "Przed tymże Urzędem personaliter stanąwszy JMPan Maciey Pożyński Manifestował się przeciw Jakubowi Krzywińskiemu o najechanie folwarku wyżnickiego y dyffamował Manifestanta który mając rozeznanie że Folwark Pański ucierpiał co na raz uczynił Dnia 8 Lipca. Powtórnie po zachodzie słońca przyjechał tenże JMPan Krzywiński chałasy robił wołając na Manifestanta że zabiję tego kanalią co Manifestant y powtórnie ucierpiał y uszedł co się działo przy bytności Jmości Paniey Krzywińskiej y przy bytności JMPana Żychlińskiego y Jmości Jego. JMPan Politanski na ten czas będący Towarzysz frey kompanii J.K.M. mając wzgląd na wiolencyą folwarku JMPana Dobrodzieja naszego uspokoił rzecz wypchnąwszy za wrota JMPana Krzywińskiego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta ante Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Domini 1748\n"
            "Przed tymże Urzędem personaliter stanąwszy będąc proszeni od Wdowy Tomaszowej Leppiny Uczciwi Tomasz Młynarczyk y Antoni Tokarczyk aby wyręczyli z więzienia Macieja Iwanika syna jey przy miłości którego na Instancyą wyręczają z więzienia y mają go stawić do Sądu za naypierwszą rekwizycyą Sądu kiedy tego będzie potrzeba pod zakładem grzywien pięćdziesiąt na co jako pisać nieumiejętni swemi rękami znaki krzyża świętego położyli:\n"
            "Tomasz Młynarczyk + , Antoni Tokarczyk +\n"
            "W Roku 1748 Dnia 14 Października Odebrał Rezydencyą Sławetny Grzegorz Pilaszkiewicz od Sławetnego Szymona Szankiewicza na trzy miesiące.\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażony zeznaję tym skryptem moim żem się zgodził z Urzędem Kraśnickim za cztery bite talary y naczynia dwie trunku przy robocie za którą summę powinien będę wystawić to wszystko co się zgodzie należało tak upust jako y śluzę y izbice pozasypać y groblę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "159",
        "pagina": "pag. 80",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Stanisław Kroll (młynarz); Joks Ofcykowicz [Josek Ofcykowicz?] (Żyd, instygator); "
            "Szymon Pietrzyk [Szymon Kostka] (zeznający z ustowiny); Bartek Kostka (brat Szymona); "
            "Marcin Kędziora (ze Stróży, zeznający); Sebastyan Chmiel [Sobek Chmiel] (parobek Stanisława Kozy, zeznający); "
            "Stanisław Koza (gospodarz ze Stróży); Izrael Czapnik (Żyd, paser); Szymon Cieśla (wspólnik kradzieży)"
        ),
        "kategoria": "Kontrakt / Inkwizycja w sprawie kradzieży",
        "opis_sprawy": "Dwa wpisy z końca 1748 r.: 1) dokończenie kontraktu młynarza Stanisława Krolla (podpis krzyżem); 2) inkwizycja na instancję Niewiernego Joksa Ofcykowicza o kradzież złodziejskim sposobem 8 korcy owsa, 2 obrusów, ręcznika i talerza cynowego: zeznania Szymona Pietrzyka (Kostki) i Sebastyana Chmiela (parobka Stanisława Kozy) opisujące nocne wybicie dylowania i sprzedaż owsa Żydowi Izraelowi Czapnikowi za 1 zł 15 gr (ciąg dalszy na pag. 80v).",
        "kwoty_i_podatki": "8 korcy owsa, 2 obrusy, ręcznik, talerz cynowy (sprzedaż za 1 zł 15 gr)",
        "transkrypcja": (
            "80.\n"
            "...wygrać około plonu rzeczy wszystkie która była gruntownie ufundowana na co jako pisać nieumiejętny swą ręką własną kładę znak krzyża świętego:\n"
            "Stanisław Kroll Młynarz +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sancti Nicolai Episcopi Proxima A. Dni 1748\n"
            "Na Instancyą Niewiernego Joksa Ofcykowicza wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy ratione szkody którą złodzieyskim sposobem poczyniono do raju z tego uczynienia było ich trzech: pierwszy Szymon Pietrzyk z ustowiny, Marcin Kędziora z Stróży, trzeci Sebastyan Chmiel parobek Stanisława Kozy. Tenże pomieniony Josek Ofcykowicz pretenduie owsa ukradzionego korcy ośm, talerz cynowy, obrusow dwa y ręcznik.\n"
            "Naprzod Szymon Pietrzyk zeznał że przyniosł worek Szymon Kostka wziąwszy od brata swego Bartka Kostki y w ten worek nabrał Szymon Kostka z Sobkiem Chmielem owsa na górze u Joksa Ofcykowicza z półtorey ćwierci któren owies zaniosł Sobek Chmiel do Izraela Czapnika y tam go przedał to się działo przed Swiętym Marcinem w dniu biały. Na talerz zaś dał takową odpowiedź że przyszedł do mnie Marcin Kędziora y rzekł do mnie podź jeno Szymonie za mną y pokazał mi talerz dawno między sciankami potym go wziął do siebie y uwinął go w sukmanę skoro wieczor przyszedł y oddał mi go jako wziąłem ten talerz y chowałem aż do dnia wczorayszego.\n"
            "Drugie pytanie Sobka Chmiela który powiedział że kładź dziurę którą odbili byli rynnę zaciągając Szymon Cieśla y nasypał owsa w worek z półtorey ćwierci y wydał nam dziurę Szymonowi Kostce, Marcinowi Kędziorze y mnie któren ja wziąłem y zaniosłem do Żyda Izraela Czapnika za który owies wziąłem złoty jeden y groszy piętnascie, o talerz zaś nie wiem zkąd się wziął w sukmanie Marcina Kędziory którą podniosłem y wypadł z niej talerz."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "160",
        "pagina": "pag. 80v",
        "data_rok": "1748",
        "osoby_i_podmioty": (
            "Marcin Kędziora (ze Stróży, zeznający / pozwany); Szymon Cieśla (pozwany); Szymon Kostka [Szymon Pietrzyk] (pozwany); "
            "Sebastyan Chmiel [Sobek Chmiel] (pozwany); Joks Ofcykowicz [Josek Ofcykowicz] (Żyd, aktor z żoną Sarą); Sara Ofcykowiczowa (aktorka)"
        ),
        "kategoria": "Inkwizycja / Dekret w sprawie kradzieży",
        "opis_sprawy": "Dwa wpisy z grudnia 1748 r.: 1) dokończenie zeznań Marcina Kędziory ze Stróży o podłożeniu talerza i udziale Szymona Cieśli, Szymona Kostki i Sobka Chmiela; 2) początek dekretu w sprawie Joseka Ofcykowicza z żoną Sarą przeciw Szymonowi Cieśli, Szymonowi Kostce, Marcinowi Kędziorze i Sebastyanowi Chmielowi o 8 korcy owsa, 2 obrusy, ręcznik i talerz cynowy (zasądzenie po korcu owsa i grzywien Sądowi oraz Dworowi Stróżkiemu — ciąg dalszy na pag. 81).",
        "kwoty_i_podatki": "Szymon Cieśla: 1 korzec owsa, 2 grzywny aktorom, 2 grzywny Dworowi Stróżkiemu, 1 grzywna Sądowi",
        "transkrypcja": (
            "80v\n"
            "Trzeci Marcin Kędziora będąc pytany tak odpowiedział żem im na dole był kiedy owies brali jednak oni sobie trzech radę dawali Szymon Cieśla, Szymon Kostka y Sobek Chmiel w tym owsie. O talerz zaś takową dał odpowiedź żem poszedł opodal na rurę czynić y obaczyłem między sciankami talerz który opowiedziałem Magistrowi mówiąc do niego że podejrzałe to iest samo między sciankami coś, potym jam go wyjął y miałem go w sukmanie przez dzień, potym przyszedłszy wieczor mówiłem do Magistra że ja to cisnę a Magister powiedział że ja go wezmę do siebie nie zginie on u mnie, o czym więcey nic nie wiem.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sancti Nicolai Episcopi Proxima Anno Domini 1748\n"
            "W sprawie y Akcyi złodzieystwem popełnioney którą wniósł Niewierny Josek Ofcykowicz z Sarą Małżonką swoją przeciw obwinionym w tymże złodzieystwie Szymonowi Cieśli, Szymonowi Kostce, Marcinowi Kędziorze, Sebastyanowi Chmielowi przeciwko tymże pomienionym z tey Akcyi uczynkom pretendują szkody Aktorowie korcy owsa ośm, obrusow dwa, ręcznik jeden y talerz jeden. Ci tedy wyżey wyrażeni będąc w Sądzie nie raz pytani gdzie ten owies podzieli obrusy y ręcznik żadnym sposobem przyznać się nie chcieli tylko się przyznali do półtorey ćwierci owsa y do talerza y to jeszcze Marcin Kędziora przyznaie się że go zdybał między sciankami. A lubo Sąd nie może z nich wyciągnąć aby się przyznali do tego owsa co pretendują Aktorowie do obrusow y ręcznika jednego jednak zabiegając aby więcey złodzieystwa nie czynili tedyż nakazuie aby Szymon Cieśla dał Aktorom owsa korzec y grzywien dwie, Dworowi Stróżkiemu grzywien dwie, Sądowi grzywnę jednę. Szymon Kostka ex quo był naywiększym motorem do tego kradzenia owsa bo wziął..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "161",
        "pagina": "pag. 81",
        "data_rok": "1748–1749",
        "osoby_i_podmioty": (
            "Szymon Kostka (pozwany); Marcin Kędziora (pozwany); Sebastyan Chmiel [Sobek Chmiel] (pozwany); "
            "Izrael Czapnik (Żyd, paser); Antoni Petrykowski (rezydent); Grzegorz Pilaszkiewicz (pierwszy burmistrz / rezydent)"
        ),
        "kategoria": "Dekret karny / Elekcja 1749 / Rezydencje / Taksa",
        "opis_sprawy": "Cztery wpisy z przełomu 1748/1749 r.: 1) dokończenie wyroku w sprawie kradzieży owsa u Ofcykowicza (Szymon Kostka, Marcin Kędziora i Sobek Chmiel skazani na zwrot owsa, grzywny Dworowi i Sądowi oraz po 50 plag publicznie po mszy niedzielnej i wieżę; paser Izrael Czapnik skazany na 6 grzywien Dworowi i 2 Sądowi); 2) odebranie rezydencji przez Antoniego Petrykowskiego od Grzegorza Pilaszkiewicza (9 stycznia 1749); 3) objęcie rezydencji przez Grzegorza Pilaszkiewicza jako pierwszego burmistrza po elekcji z 11 lutego 1749 r. (13 lutego 1749); 4) początek Targu Śródpostnego 1749 (pszenica ozima 16 zł, jara 12 zł, żyto 10 zł — ciąg dalszy na pag. 81v).",
        "kwoty_i_podatki": "Po 50 plag i grzywny; Izrael Czapnik: 6 grzywien Dworowi i 2 Sądowi; Targ Śródpostny 1749: pszenica ozima 16 zł",
        "transkrypcja": (
            "81.\n"
            "...worek u swego brata y siał tegoż worka na kradzenie owsa za to ma dać Aktorom owsa korzec, grzywien dwie, Dworowi grzywien cztery, Sądowi grzywnę jednę. Marcin Kędziora u którego się talerz znalazł ale że partycypował z teyże kradzieży owsa bo gorzałkę pił y spólnikiem był więc ma dać także owsa korzec owsa y grzywien dwie Aktorom, Dworowi grzywien dwie, Sądowi grzywnę jednę. Sobek zaś Chmiel lubo by powinien naywięcey dać z tey racyi że po ten owies dziurą łaził y w worek nabrawszy wydał y onże ten owies przedawał ale uważając że nie może z kąd to z niego wziąć jednak ma dać owsa korzec y grzywien dwie Aktorom, Dworowi dwie, Sądowi jednę. Dla pokazania zaś innym aby y sami aby tego więcey nie czynili mają wziąć każdy z osoby swojej plag pięćdziesiąt na mieyscu publicznym po odbytey mszy mają iść na wieżę nie póko nie będzie owies y grzywny oddane. A że zaś Szymon Kostka uszedł od Dekretu jednak takowyż podobny powinien będzie odebrać karę y wszystko według Dekretu oddać. Izrael zaś Czapnik że się ważył owies złodzieyski bez miary y nocnym sposobem kupować ma dać Dworowi grzywien sześć y Sądowi grzywien dwie.\n"
            "W Roku 1749 Dnia 9 Stycznia Odebrał Rezydencyą Sławetny Antoni Petrykowski od Sławetnego Grzegorza Pilaszkiewicza na trzy miesiące.\n"
            "Roku 1749 Dnia 13 Miesiąca Lutego Po Elekcyi Objął Rezydencyą Sławetny Grzegorz Pilaszkiewicz jako pierwszy Burmistrz podczas Elekcyi Dnia 11 Lutego w Roku jako wyżey wyrażonym expedyowaney na trzy miesiące.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Laetare Proxima Anno Dni 1749\n"
            "Pszenica Ozimia po Złotych Szesnascie\n"
            "Jara Pszenica po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Dziesięć"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "162",
        "pagina": "pag. 81v",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Antoni Petrykowski (rezydent); Grzegorz Pilaszkiewicz (ustępujący rezydent); "
            "Jan Kostowski (ksiądz C.R.L., kustosz kościoła kraśnickiego, aktor); "
            "Wojciech Żakowski (pozwany); Stanisław Wędrowicz [Stanisław Patoktopek?] (parobek wędrowicz)"
        ),
        "kategoria": "Taksa zboża / Rezydencja / Dekret (duchowieństwo)",
        "opis_sprawy": "Cztery wpisy z 1749 r.: 1) dokończenie Targu Śródpostnego 1749 (jęczmień i tatarka 7 zł, owies 6 zł); 2) odebranie rezydencji przez Antoniego Petrykowskiego od Grzegorza Pilaszkiewicza (19 maja 1749); 3) Targ przed św. Janem Chrzcicielem 1749 (pszenica ozima 16 zł, żyto 10 zł, jęczmień 8 zł, tatarka 7 zł, owies 8 zł); 4) początek sprawy JMci Xiędza Jana Kostowskiego kustosza kościoła kraśnickiego (C.R.L.) przeciw Wojciechowi Żakowskiemu o 10 zł przekazanych przez Stanisława Wędrowicza zastawionych za sukmanę (ciąg dalszy na pag. 82).",
        "kwoty_i_podatki": "Targ przed św. Janem 1749: pszenica ozima 16 zł, żyto 10 zł, owies 8 zł; 10 zł za sukmanę",
        "transkrypcja": (
            "81v\n"
            "Jęczmień y Tatarka po Złotych Siedm\n"
            "Owies po Złotych Szesc\n"
            "Grochu na tym targu nie było\n"
            "W Roku 1749no Dnia 19 Maia Odebrał Rezydencyą Sławetny Antoni Petrykowski od Grzegorza Pilaszkiewicza na trzy miesiące.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1749\n"
            "Targ Zboża różnego w jakiej cenie było w Niedzielę przed Swiętym Janem Chrzcicielem:\n"
            "Pszenica Ozimia po Złotych Szesnascie\n"
            "Żyto Ozimie po Złotych Dziesięć\n"
            "Jęczmień po Złotych Osm\n"
            "Tatarka po Złotych Siedm\n"
            "Owies po Złotych Osm\n"
            "Grochu na tym targu nie było\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda ante Festum Sanctae Margarithae Virginis et Martiris Proxima Anno Dni 1749\n"
            "W sprawie zachodzącey między JMcią Xiędzem Janem Kostowskim Kustoszem Kościoła Kraśnickiego C.R.L. Aktorem sprawy a Pozwanym Uczciwym Woyciechem Żakowskim ratione przekazanych pomienionemu JMci X. Kostowskiemu Złotych Dziesięciu od Stanisława Wędrowicza które to Zło: 10 miał zastawionych u Pozwanego za sukmanę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "163",
        "pagina": "pag. 82",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Jan Kostowski (ksiądz, aktor); Wojciech Żakowski (pozwany); Stanisław Wędrowicz (parobek); Maciej Fruga (gospodarz chorego); "
            "Jan Cynerz [Jan Cyners?] (majster tkacki, aktor); Rochort Szyfka [Norbert Szyfka?] (młodzian, pozwany)"
        ),
        "kategoria": "Dekrety (długi i rzemiosło)",
        "opis_sprawy": "Dwa dekrety z lipca 1749 r.: 1) dokończenie sprawy ks. Jana Kostowskiego przeciw Wojciechowi Żakowskiemu o dług chorego parobka Stanisława Wędrowicza leżącego u Macieja Frugi (nakaz oddania 7 zł za sukmanę i płótno oraz więzienia aż zapłaci); 2) sprawa majstra tkackiego Jana Cynerza przeciw młodzianowi Rochortowi Szyfce o dług 2 zł 10 gr dla majstra oraz 1 zł 16 gr 2 szel. Żydowi za gorzałkę i 9 gr za ryby (razem 4 zł 5 gr 2 szel.), a także porzucenie pracy (nakaz zwrotu 4 zł 5 gr 2 szel., 1 grzywny majstrowi, 1 grzywny Sądowi i więzienia — dokończenie na pag. 82v).",
        "kwoty_i_podatki": "7 zł za sukmanę i płótno; 4 zł 5 gr 2 szel. długu oraz 2 grzywny kary",
        "transkrypcja": (
            "82.\n"
            "...tego u Pozwanego wiadomo było że miał gdyże będącym chorym w chorobie leżący u Uczciwego Macieja Frugi prawie już na śmiertelnym łożu to zeznawał że mi winny iest pomieniony Żakowski za sukmanę y za płótno zgrzebne które się na parobka należy za rok. Czego wszystkiego Pozwany neguje żem mu nic nie winien. Sąd unikając obrazy Pana Boga ponieważ y tego Stanisława Wędrowicza do okazowania nie masz aby sobie w oczy wymówili jednak Sąd mając informacyą z świadectwa że będący w słabości zdrowia tenże Stanisław Wędrowicz ani miał żadnej opatrzności od Pozwanego y na ten dług nie chciał mu nic dać. Więc Sąd nakazuie aby oddał Złotych Siedm teraz zaraz a po przeczytanym Dekrecie ma iść na więzienie z którego nie będzie wypuszczony póko nie będą oddane Złotych Siedm według Dekretu nakazanego.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta ante Festum Sanctae Margarithae Virginis et Martiris Proxima Ano Dni 1749\n"
            "W sprawie y Akcyi między Uczciwym Janem Cynerzem Tkaczem Aktorem a Pozwanym Uczciwym Rochortem Szyfką Młodzianem ato ratione długu co został winien Pozwany robiący tkackę w Lipie upomienionym Magistrem naprzod Magistrowi został winien Złotych dwa y groszy dziesięć item Żydowi został winien Złoty jeden y za gorzałki kwaterkę pić gr 16 szel 2, za ryby groszy dziewięć co uczyni Zło cztery y gr 5 szel 2. Któren to dług Aktor Pozwanemu w oczy wymówił przy Sądzie. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu ażeby pomieniony dług Zło 4 gr 5 szel 2 oddał Aktorowi za to zaś że nie powiedziawszy się Magistrowi z roboty poszedł jeszcze w sobie odmówił dwoje czeladzi więc ma dać Magistrowi grzywnę jedną y Sądowi grzywnę jedną y na więzienie ma iść z którego nie będzie wypuszczony póko nie odda jak długu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "164",
        "pagina": "pag. 82v",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Jan Cynerz (majster tkacki); Rochort Szyfka (młodzian); "
            "Łukasz Młynarczykowski (poszkodowany z Budzynia); Wojciech Grządka (poszkodowany z Budzynia); "
            "Antoni Petrykowski (burmistrz / rezydent); Mikołaj Biegay (burmistrz); "
            "Józef Jacniak [Józef Jaczniak?] (taksator z Budzynia); Marcin Jacniak [Marcin Jaczniak?] (taksator z Budzynia); "
            "Franciszek Potokowicz (rezydent); Marcin Morel (instygator); Antoni Matuszowski (świadek, młodzian); Jan Zdyb (pozwany)"
        ),
        "kategoria": "Wizja szkód (Budzyń) / Rezydencja / Inkwizycja",
        "opis_sprawy": "Cztery wpisy z lipca–września 1749 r.: 1) dokończenie sprawy J. Cynerza vs R. Szyfka (rozliczenie z Żydem karczmarzem); 2) kondescencja burmistrzów Antoniego Petrykowskiego i Mikołaja Biegaja wraz z pracowitymi Józefem i Marcinem Jacniakami na zagrodach do Wyżnicy należących ze wsi Budzynia w sprawie szkód w życie poczynionych przez konie żołnierzy komendy kraśnickiej (2 kopy u Łukasza Młynarczykowskiego i 50 snopów u Wojciecha Grządki); 3) oddanie rezydencji przez Antoniego Petrykowskiego Franciszkowi Potokowiczowi (19 sierpnia 1749); 4) inkwizycja na instancję Marcina Morela — świadek Antoni Matuszowski zeznaje o pobiciu wieprza kijem przez syna Jana Zdyba (ciąg dalszy na pag. 83).",
        "kwoty_i_podatki": "Szkody żołnierskie w Budzyniu: 2 kopy i 50 snopów żyta",
        "transkrypcja": (
            "82v\n"
            "...tako y grzywien a po oddaniu Magistrowi długu y grzywien za jego przeprosił, a że zaś Pozwany tego długu niedostał więc biorąc czasu może iść y rozrządzić się z Żydem karczmarzem.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Secunda post Festum Sanctae Margarithae Virginis et Martiris Proxima Anno Domini 1749\n"
            "Na Instancyą pracowitych Łukasza Młynarczykowskiego y Woyciecha Grządki ze wsi Budzynia kondescendowali na Zagrody do Wyżnicy należące do szkody poczynioney w życie Sławetni Mężowie Antoni Petrykowski, Mikołay Biegay Burmistrzowie Kraśniccy ciż Mężowie dla lepszey uwagi przybrali do siebie pracowitych Józefa Jacniaka y Marcina Jacniaka którzy uważyli szkody na jednym staju Łukasza Młynarczykowskiego kop dwie, na drugim staju Woyciecha Grządki snopow pięćdziesiąt którey szkodzie dają winę Panom Żołnierzom od kommendy w Kraśniku stojących że oni spasli końmi które na łąkach mieyskich pasą.\n"
            "W Roku 1749 Dnia 19 Miesiąca Sierpnia Oddał Sławetny Antoni Petrykowski rezydencyą Sławetnemu Franciszkowi Potokowiczowi na trzy miesiące.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Sexta post Festum Sancti Eugidii Proxima Anno Dni 1749\n"
            "Na Instancyą Sławetnego Marcina Morela wysłuchana iest Inkwizycyia którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Antoni Matuszowski młodzian zeznał szedłem do młyna a Jan Zdyb z synem swoim gonili po jęczmieniu wieprza Morelowej y widziałem że uderzył syn wieprza laską bieżącego czyli dwa czyli trzy razy a ociec na niego wołał że nie bij lepiey się im upomnieć o szkodę aby nie bili potym przez szuwary przebiegły insze pobiegły ku domowi a ten wieprzek tylko się już błąkał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "165",
        "pagina": "pag. 83",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Marcin Morel (aktor); Jan Zdyb (pozwany); "
            "Michał Matuszkiewicz (czeladnik szewski, protestant); Szymon Szaiowski (czeladnik szewski, protestant); "
            "Antoni Okoń (pozwany); Wojciech Danioł (gospodarz); Piotr Potokowicz (świadek)"
        ),
        "kategoria": "Dekret (szkoda) / Protestacja cechowa",
        "opis_sprawy": "Dwa wpisy z września–października 1749 r.: 1) dekret w sprawie Marcina Morela przeciw Janowi Zdybowi o zabicie wieprza oszacowanego na 6 zł (nakaz zapłacenia 5 zł za wieprza, kosztów prawnych, 1 grzywny Sądowi i dnia więzienia); 2) protestacja czeladzi kunsztu szewskiego Michała Matuszkiewicza i Szymona Szaiowskiego przeciw Antoniemu Okoniowi o lżenie ich i rzucanie się do bicia w gospodzie u Wojciecha Danioła w obecności Piotra Potokowicza (dokończenie na pag. 83v).",
        "kwoty_i_podatki": "6 zł taksy wieprza (nakaz 5 zł, koszty prawne, 1 grzywna Sądowi)",
        "transkrypcja": (
            "83.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Marcinem Morelem Aktorem sprawy a Pozwanym Uczciwym Janem Zdybem ato ratione zabicia wieprza którego otaksowali ludzie Zło: Szesc, lubo się wymawia Pozwany że moy syn tego wieprzka nie bił kijem wielkim tylko laseczką małą tylko wyciał wołając na niego chyżo, to już nie powinien był z razu rzucić. Jednak według uwagi sąsiedzkiey powinien by zapłacić Złotych Szesc. Co Sąd mając na to uwagę że mogły te świnie szkodę uczynić w jęczmieniu Pozwanemu za czym nakazuie ażeby dał Pozwany Aktorowi za koszta prawne y za wieprza Złotych pięć dnia dzisiejszego, za nieposłuszeństwo zaś że nie stawa do Sądu według czasu ma dać Sądowi grzywnę jednę y więzienia aby dzień siedział.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Sexta post Festum Sanctae Ursulae Virginis Proxima Anno Domini 1749\n"
            "Przed tymże Urzędem y Aktami Radzieckiemi Przysięgłemi Kraśnickiemi personaliter stanąwszy Uczciwi Michał Matuszkiewicz y Szymon Szaiowski Solennie się z wielkim żalem protestowali przeciw Uczciwemu Antoniemu Okoniowi który mówił przeciw Protestantom żeście zabili jednego y drugiego zabić chcecie, te zaś słowa mówiąc Michał Matuszkiewicz do Protestanta do Woyciecha Danioła że przyszedłszy na gospodę w sukmanie czarney y w focie po sukmanie opasaney czego Protestant nie mówił z złego affektu do niego tylko aby wstydu nie czynił Czeladzi wszystkim Kunsztu Szewskiego jako y Protestanci są także Czeladź tegoż Kunsztu którego ani szarpali ani bili tylko słowami strofowali a Antoni Okoń nie tylko raz ale po kilka razy mówił żeście jednego zabili y drugiego chcecie zabić które słowa słysząc tak z tey strony Protestantow jako y z drugiej strony Sławetny Piotr Potokowicz którego Protestanci za świadka mają że się do bicia na Protestantow rzucał ale go Piotr Potokowicz utrzymywał mówiąc..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "166",
        "pagina": "pag. 83v",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Michał Matuszkiewicz (instygator); Szymon Szaiowski (instygator); Piotr Potokowicz (świadek); Antoni Okoń (pozwany); "
            "Balcer Racimirski (aktor); Paweł Biegay (pozwany)"
        ),
        "kategoria": "Inkwizycja / Sprawa o konia",
        "opis_sprawy": "Dwa wpisy z października 1749 r.: 1) inkwizycja na instancję Michała Matuszkiewicza i Szymona Szaiowskiego — świadek Piotr Potokowicz zeznaje o zajściu w gospodzie przy gorzałce i okrzykach Antoniego Okonia ('Wy zbóycy, zabiliście jednego y drugiego chcecie zabić'); 2) początek sprawy Balcera Racimirskiego przeciw Pawłowi Biegajowi o konia wziętego do roboty od poniedziałku do środy, który w sobotę zdechł (dokończenie na pag. 84).",
        "kwoty_i_podatki": "Spór o padłego konia",
        "transkrypcja": (
            "83v\n"
            "...więc day pokoy bo ci nic nie winien o co iterum atque iterum Protestanci protestowali się.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Michała Matuszkiewicza y Szymona Szaiowskiego słuchana iest Inkwizycyia którey Inkwizycyi iest takowy tenor:\n"
            "1mus Testis Sławetny Piotr Potokowicz zeznał że przyszedł do domu mego Antoni Okoń y wyciągnął mię do miasta żeby do miasta w tym się dawno się namówić żem z nim poszedł na gospodę y zdybaliśmy pomienionych Matuszkiewicza y Szaiowskiego już byli podpitemi y w tym kazał dać Okonik pół kwarty gorzałki y częstował tą gorzałką ich y potym kazał dać y drugie pół kwarty tenże Okonik, pijąc tę gorzałkę począł hałas że łpał Michała Matuszkiewicza a Matuszkiewicz mu odmawiał tyś sam taki y porywali się ku sobie do bicia alem ich nie dopuścił potym się wymówił Antoni Okonik że Wy Zbóycy zabiliście jednego y drugiego chcecie zabić ale się nie bili tylko się oświadczył y innemi ludźmi którzy byli na gospodzie że się zbóycami nazwał y oświadczywszy się poszli zaraz y my poszli za niemi.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Balcerem Racimirskim Aktorem a Pozwanym Uczciwym Pawłem Biegajem ato ratione konia którego dał był Aktor Pozwanemu y z teyże któremi końmi robił Pozwany od Poniedziałku do Srody, a we Srodę Aktor odebrał jako swoje konie do siebie, od Srody będąc te konie u Aktora do Soboty y w Sobotę koń zdechł. Co Aktor powiada że Pozwany tego konia w robocie przerwał y głodem zmorzył na co postawił świadectwo Pozwany że tym koniom żadney ciężkości nie czynił y jeść dawał. Sąd tedy między Stronami sprawę wyrozumiawszy lubo by przypadło Aktorowi aby przysiągł jako dał konia do roboty Pozwanemu bez żadnego szwanku że..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "167",
        "pagina": "pag. 84",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Balcer Racimirski (aktor); Paweł Biegay (pozwany); "
            "Szauł Wigdorowicz (Żyd, aktor); Jan Cwieka (pozwany z żoną); "
            "Sema Lapszycha [Sema Lupszycha?] (Żydówka, aktorka); Petronella Rycińska [Petronella Prycińska?] (pozwana)"
        ),
        "kategoria": "Dekrety (szkoda i długi)",
        "opis_sprawy": "Trzy wpisy z października–listopada 1749 r.: 1) dokończenie dekretu Balcera Racimirskiego przeciw Pawłowi Biegajowi (szkoda 16 zł za konia podzielona na pół: 8 zł do zapłaty i koszta prawne); 2) sprawa Szauła Wigdorowicza przeciw Janowi Cwiece i żonie jego o 60 zł długu z karty pod wolną egzekucją (nakaz spłaty w 4 niedziele); 3) początek sprawy Niewiernej Semy Lapszychy przeciw Pani Petronelli Rycińskiej o 31 zł 12 gr długu (7 zł gotówką, sukno serbskie 3 zł 12 gr, 42 łokcie płótna po półzłotego = 21 zł; spłacone żytem i pszenicą za 12 zł — dokończenie na pag. 84v).",
        "kwoty_i_podatki": "16 zł za konia (8 zł do zapłaty); 60 zł długu; 31 zł 12 gr długu (12 zł spłacone w zbożu)",
        "transkrypcja": (
            "84.\n"
            "...zdrowy y na to jako z okazyi Pozwanego zdechł ale Sąd uważając obrazy Pana Boga więc nakazuie uważając na to czyić w tym nieszczęście stało się aby per medium szkodowali a że zaś będąc wiadomo co dał Aktor za tego konia Złotych Szesnascie więc ma Aktor na Złotych Ośmiu szkodować a drugie Złotych Ośm ma mu Pozwany oddać y koszta prawne które to Złotych Ośm ma oddać co instanti które odebrawszy nie ma już się o więcey nigdy upominać Aktor Pozwanemu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Szaułem Wigdorowiczem Aktorem a Pozwanym Uczciwym Janem Cwieką ato ratione długu winnego y przyznanego Złotych Szesćdziesiąt na któren dług ma Aktor kartę pod wolną exekucyą do tąd póko Pozwany Jan Cwieka z Małżonką swoją Aktorowi nie oddadzą za niedziel osm. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu ażeby od dnia dzisiejszego między czteroma niedzielami Złotych Szesćdziesiąt były oddane Aktorowi.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Sexta post Festum Commemorationis Omnium Fidelium Defunctorum Proxima Anno Dni 1749\n"
            "W sprawie y Akcyi między Niewierną Semą Lapszychą Aktorką sprawy a Pozwaną Panią Petronellą Rycińską ato ratione długu którego sobie Aktorka pretenduie u Pozwaney naprzód Złotych Siedm których Pozwana neguie item za płótno serbskie Zło trzy gro: dwanascie item za płótna łokci No 42 po półzłotego czyni Złotych dwadziescia jeden uczyni wszystkiego długu Zło: trzydzieści jeden y groszy dwanascie na to dała Pozwana Aktorce żyta korzec na ten czas było żyto po Zło dziewięć y ćwierć pszenicy jarey a pszenica była po Zło dwanascie uczyni zbożem wydanych Zło dwanascie należy się teraz oddać Aktorce Złotych dziewiętnascie y..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "168",
        "pagina": "pag. 84v",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Sema Lapszycha (Żydówka, aktorka); Petronella Rycińska (pozwana); "
            "Grzegorz Pilaszkiewicz (protestant); Antoni Pilaszkiewicz (pozwany); "
            "Wulw Leybusiowicz (Żyd, aktor / zastawnik); Grzegorz Grząka (pozwany)"
        ),
        "kategoria": "Dekrety / Protestacja / Taksa zastawu",
        "opis_sprawy": "Cztery wpisy z listopada 1749 r.: 1) dokończenie sprawy Semy Lapszychy vs Petronella Rycińska (nakaz przysięgi na 7 zł i oddania 12 zł 12 gr); 2) protestacja Grzegorza Pilaszkiewicza przeciw Antoniemu Pilaszkiewiczowi o wyzwiska ('tyś nie iest Brat ale pies y gorszy od Baranka co besterunki bierzesz'); 3) sprawa Niewiernego Wulwa Leybusiowicza przeciw Grzegorzowi Grząką o dług 16 zł 15 gr i 2 zł 25 gr prowizji za 16 niedziel (nakaz spłaty kapitału i 2 zł prowizji w 2 niedziele); 4) taksa sukmany czarnej zastawionej u Wulwa Leybusiowicza (3 zł 15 gr).",
        "kwoty_i_podatki": "12 zł 12 gr (+ 7 zł); 16 zł 15 gr kapitału + 2 zł prowizji; taksa sukmany 3 zł 15 gr",
        "transkrypcja": (
            "84v\n"
            "...groszy dwanascie z tych Złotych dziewiętnastu y groszy 12 wytrąciwszy Złotych siedm sprzecznych zostanie Złotych Dwanascie y gr 12. Sąd między Stronami sprawę wyrozumiawszy nakazuie Aktorce ażeby w przyszły Piątek na Złotych siedm jako prawdziwie winna ich Pozwana a po wykonanym Juramencie która ma wykonać w Bożnicy na Rodale według roty w Sakonie opisanej to powinna będzie Pozwana oddać dwanascie Złotych przyznanych y groszy dwanascie y te Złotych siedm na które przysięże Aktorka.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami Radzieckiemi personaliter stanąwszy Sławetny Grzegorz Pilaszkiewicz Solennie się z wielkim żalem protestował przeciw Sławetnemu Antoniemu Pilaszkiewiczowi który Protestanta bez dania okazyi słowy nieuczciwemi zbeształ mówiąc żeś mi koniem twoim niwkę wypasł za ciebie kilkanascie lat wyderkauf wypłacam tyś nie iest Brat ale pies y gorszy od Baranka co besterunki bierzesz co nie tylko raz ale y powtórnie mówił żeś gorszy od psa plując na ziemię o co iterum atque iterum Protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Sexta post Festum Sancti Martini Episcopi Proxima Anno Dni 1749\n"
            "W sprawie y Akcyi między Niewiernym Wulwem Leybusiowiczem Aktorem a Pozwanym Uczciwym Grzegorzem Grząką ato ratione pożyczanych pieniędzy Złotych Szesnastu y groszy piętnastu od których pieniędzy należało by się prowizyi Zło 2 y gr 25 za Niedziel szesnascie. Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Pozwany Aktorowi oddał kapitału Zło 16 y groszy 15 a prowizyi Zło 2 od Aktu dzisiejszego za Niedziel dwie co y powtórnie nakazuiemy ażeby był uspokojony Aktor.\n"
            "Sub Eodem Actu\n"
            "Taxa Sukmany Czarney dużo przechodzoney zastawney u Wulwa Leybusiowicza z kołnierzem podszytym y łapki suknem podszyte. Która sukmana otaksowana Zło 3 gr 15."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "169",
        "pagina": "pag. 85",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Szymon Marszałek (wójt kraśnicki, protestant); Wojciech Frankiewicz (pozwany); "
            "Wojciech Zięba (libertowany budujący się); "
            "Franciszek Potokowicz (ustępujący rezydent); Mikołaj Biegay (rezydent)"
        ),
        "kategoria": "Protestacja / Libertacja / Rezydencja / Taksa",
        "opis_sprawy": "Cztery wpisy z listopada–grudnia 1749 r.: 1) protestacja wójta Szymona Marszałka przeciw Wojciechowi Frankiewiczowi o najście domu, pchnięcie małżonki na ziemię i targanie za włosy; 2) libertacja nowo budującego się Wojciecha Zięby na 1 rok i 6 niedziel od składek miejskich od jednej ćwierci (z wyjątkiem powinności dworskich i podatków Rzeczypospolitej); 3) oddanie rezydencji przez Franciszka Potokowicza Mikołajowi Biegajowi na 3 miesiące; 4) początek Targu w Pierwszą Niedzielę Adwentową 1749 (pszenica ozima 13 zł — ciąg dalszy na pag. 85v).",
        "kwoty_i_podatki": "Libertacja 1 rok i 6 niedziel od jednej ćwierci; Targ I Adwentu 1749: pszenica ozima 13 zł",
        "transkrypcja": (
            "85.\n"
            "Actum Crasnicij Coram Officio Consulari Die Sabbathi post Festum Sancti Martini Episcopi Proxima Anno Dni 1749\n"
            "Przed Urzędem y Aktami Radzieckiemi personaliter stanąwszy Zacnie Sławetny Szymon Marszałek Woyt Kraśnicki Solennie protestował się przeciw Sławetnemu Woyciechowi Frankiewiczowi który zapomniawszy bojaźni Bożey y miłości wrodzoney przyszedłszy w dom Protestanta pomieniony Woyciech Frankiewicz bez dania okazyi upiwszy się małżonkę Protestanta pchnął aż upadła na ziemię od którego na ziemię uderzenia ramię ma aż do połowy ręki ku łokciowi sinią y krwią zaszłą y rozczepiwszy za włosy rwał o co iterum atque iterum Protestant protestuie się.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami Radzieckiemi personaliter stanąwszy Uczciwy Woyciech Zięba żądał od pomienionego Urzędu Libertacyi za czym Urząd Radziecki y Woytowski przychyliwszy się do dawnego zwyczaju iż nowo budującym się dawano libertacyą do Roku Sześciu Niedziel ażeby nie dawali żadnych potocznych składek y od powinności mieyskich więc pomienionego Woyciecha Ziębę Urząd Oboyny libertuie od składek mieyskich y powinności około Miasta co zaś od powinności Dworskich to nie uwalnia y od podatku Rzeczy Pospolitey ta zaś libertacya ma być tylko od jednej ćwierci.\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quinta post Festum Sancti Stanislai Kostkae Proxima Anno Dni 1749\n"
            "Oddał Sławetny Franciszek Potokowicz Rezydencyą Sławetnemu Mikołajowi Biegajowi na trzy miesiące.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Secunda post Festum Sancti Andreae Apostoli Proxima Anno Dni 1749\n"
            "Targ w Pierwszą Niedzielę Adwentową w którą było Swięto Sw. Jędrzeia Apostoła w takiej cenie były Zboża Miary Lubelskiey Korzec:\n"
            "Pszenica Ozimia po Złotych Trzynascie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "170",
        "pagina": "pag. 85v",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (aktor); Antoni Pilaszkiewicz (pozwany)"
        ),
        "kategoria": "Taksy zbóż / Dekret (dylacja)",
        "opis_sprawy": "Cztery wpisy z grudnia 1749 r.: 1) dokończenie Targu w I Niedzielę Adwentową 1749 (żyto 7 zł 15 gr, jęczmień 7 zł, tatarka 6 zł 15 gr, owies 5 zł); 2) sprawa Grzegorza Pilaszkiewicza przeciw Antoniemu Pilaszkiewiczowi o zbesztanie słowy nieuczciwymi — dylacja do przyszłej środy na przedłożenie pisemnych dokumentów dotyczących wyderkaufu i szkód końmi w zbożu; 3) Targ w II Niedzielę Adwentową 1749 (pszenica ozima 13 zł, żyto 7 zł 15 gr, jęczmień 7 zł, tatarka 6 zł 15 gr, owies 5 zł); 4) nagłówek aktu z 10–13 grudnia 1749 r. (dokończenie na pag. 86).",
        "kwoty_i_podatki": "Targi I–II Adwentu 1749: pszenica 13 zł, żyto 7 zł 15 gr, jęczmień 7 zł, tatarka 6 zł 15 gr, owies 5 zł",
        "transkrypcja": (
            "85v\n"
            "Żyto Ozimie po Złotych Siedm y po groszy piętnascie\n"
            "Jęczmień po Złotych Siedm\n"
            "Tatarka po Złotych Szesc y po groszy piętnascie\n"
            "Owies po Złotych pięć\n"
            "Grochu nie było na targu nie było\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria Quarta ante Festum Sancti Nicolai Episcopi Proxima Ano Dni 1749\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem sprawy a Pozwanym Sławetnym Antonim Pilaszkiewiczem ato ratione zbesztania słowy nieuczciwemi Aktora o którą publikę nastąpił by był Dekret ale że zaś inne pretensye na siebie Pozwany na co żadnego dokumentu na pismie przed Sądem nie pokazał aby się miał z czego informować za czym Sąd dla lepszego dokumentu daie dylacyą do przyszłey środy ażeby Pozwany na pismie punkta swoje podał do Sądu tak wiele wydał wyderkauffu za Aktora y siłę może mieć szkody w zbożu końmi Aktorowemi wypasionego z któremi punktami aby Pozwany bez pozwu pod temi terminami stawał.\n"
            "Targ w Niedzielę drugą Adwentową:\n"
            "Pszenica Ozimia po Złotych Trzynascie\n"
            "Żyto Ozimie po Złotych Siedm y po groszy piętnascie\n"
            "Jęczmień po Złotych Siedm\n"
            "Tatarka po Złotych Szesc y po groszy piętnascie\n"
            "Owies po Złotych pięć\n"
            "Grochu nie było\n"
            "Actum Crasnicij Coram Officio Consulari Feria Quarta post Festum Immaculatae Conceptionis Gloriosissimae Mariae Virginis Proxima Anno Dni 1749"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "171",
        "pagina": "pag. 86",
        "data_rok": "1749",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (burmistrz, aktor); Antoni Pilaszkiewicz (pozwany)"
        ),
        "kategoria": "Dekret (zniewaga) / Taksy zbóż",
        "opis_sprawy": "Trzy wpisy z grudnia 1749 r.: 1) dokończenie dekretu w sprawie burmistrza Grzegorza Pilaszkiewicza przeciw Antoniemu Pilaszkiewiczowi o zniewagę w domu wójtowskim ('żeś gorszy od psa'; ponieważ pozwany nie okazał dokumentów na swoje pretensje, skazany na 2 grzywny aktorowi, 1 grzywnę Sądowi, dzień więzienia i przeprosiny przy godnych ludziach); 2) Targ Zboża w III Niedzielę Adwentu 1749 (pszenica ozima 12 zł, żyto 7 zł, jęczmień z tatarką po 6 zł, owies 5 zł); 3) początek Targu w IV Niedzielę Adwentu 1749 (pszenica ozima 12 zł — dokończenie na pag. 86v).",
        "kwoty_i_podatki": "2 grzywny aktorowi, 1 grzywna Sądowi; Targ III–IV Adwentu 1749: pszenica ozima 12 zł, żyto 7 zł, jęczmień/tatarka 6 zł, owies 5 zł",
        "transkrypcja": (
            "86.\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem a Pozwanym Sławetnym Antonim Pilaszkiewiczem ato ratione znieważenia w domu woytowskim y to przy ludziach jako się Aktor o tę publikę protestował tak że y Pozwany przed Sądem żalił się na Aktora że jego synowie szkodę mu czynili w zbożu na niwce końmi y inne pretensye rościł sobie Pozwany do Aktora na które pretensye miał dokumenta na pismie pokazać na dzień dzisiejszy których nie pokazał. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu lubo li miał jaką krzywdę od Aktorowych dzieci lub inne pretensye o które powinien był Pozwany z Aktorem sądzić się a nie szkalować przy godnych ludziach na sobie honor Burmistrzowski na sobie noszącym jako jego protestacya świadczy że mówił Pozwany Aktorowi żeś gorszy od psa za którą konfuzyą ma dać Pozwany Aktorowi grzywien dwie, Sądowi grzywnę jednę y więzieniu aby dzień siedział a po wyjściu z więzienia aby godnemi ludzmi przeprosił.\n"
            "Targ Zboża w Niedzielę Trzecią Adwentu w Roku 1749:\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień po Złotych Szesc z Tatarką w iedney cenie\n"
            "Owies po Złotych pięć\n"
            "Grochu nie było na targu\n"
            "Targ Zboża w Czwartą Niedzielę Adwentu:\n"
            "Pszenica Ozimia po Złotych Dwanascie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "172",
        "pagina": "pag. 86v",
        "data_rok": "1749–1750",
        "osoby_i_podmioty": "Brak podmiotów (wykazy taks zbóż z przełomu 1749/1750 r.)",
        "kategoria": "Taksa zboża",
        "opis_sprawy": "Pięć kolejnych wykazów cen zbóż z grudnia 1749 i stycznia 1750 r.: 1) dokończenie IV Niedzieli Adwentu 1749; 2) Targ w I Niedzielę po Bożym Narodzeniu 1749; 3) Targ w I Niedzielę po Nowym Roku 1750; 4) Targ w I Niedzielę po Trzech Królach 1750; 5) Targ w II Niedzielę po Trzech Królach 1750 — we wszystkich pięciu notowaniach ceny stabilne: pszenica ozima 12 zł, żyto 7 zł, jęczmień i tatarka po 6 zł, owies 5 zł.",
        "kwoty_i_podatki": "1749–1750: pszenica ozima 12 zł, żyto 7 zł, jęczmień/tatarka 6 zł, owies 5 zł",
        "transkrypcja": (
            "86v\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Szesc\n"
            "Owies po Złotych pięć\n"
            "Targ Zboża w Niedzielę pierwszą po Bożym Narodzeniu w Roku 1749:\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Szesc\n"
            "Owies po Złotych pięć\n"
            "Targ Zboża w Niedzielę pierwszą po Nowym Roku 1750:\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Szesc\n"
            "Owies po Złotych pięć\n"
            "Grochu na targu nie było\n"
            "Targ w Niedzielę pierwszą po Trzech Krolach w Roku 1750:\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Szesc\n"
            "Owies po Złotych pięć\n"
            "Targ Zboża w Niedzielę drugą po Trzech Krolach:\n"
            "Pszenica Ozimia po Złotych Dwanascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka w iedney cenie po Złotych Szesc\n"
            "Owies po Złotych pięć"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "173",
        "pagina": "pag. 87",
        "data_rok": "1745, 1750–1751",
        "osoby_i_podmioty": (
            "S. Szankiewicz [Szymon Frankiewicz?] (burmistrz kraśnicki); Szymkowski [X. Szymkowski] (ksiądz, promotor); "
            "Mikołaj Biegay (ustępujący rezydent); Grzegorz Pilaszkiewicz (rezydent); Antoni Petrykowski (rezydent)"
        ),
        "kategoria": "Kwit kościelny / Rezydencje / Taksy zbóż",
        "opis_sprawy": "Pięć wpisów z lat 1745, 1750 i 1751: 1) kwit X. Szymkowskiego promotora z 10 listopada 1745 r. na 25 złp odebranych od burmistrza S. Szankiewicza; 2) Targ Zboża w III Niedzielę po Trzech Królach 1750 (pszenica ozima 12 zł 15 gr, żyto 7 zł, jęczmień/tatarka 6 zł, owies 5 zł); 3) oddanie rezydencji przez Mikołaja Biegaja Grzegorzowi Pilaszkiewiczowi na 3 miesiące (22 lutego 1750); 4) oddanie rezydencji przez Grzegorza Pilaszkiewicza Antoniemu Petrykowskiemu na 3 miesiące (21 maja 1750); 5) Targ Świętojański 1751 (gwałtowny spadek cen: pszenica ozima 10 zł, jara 7 zł, żyto 3 zł 15 gr, jęczmień 3 zł, hreczka 3 zł, owies 2 zł, groch 6 zł).",
        "kwoty_i_podatki": "25 złp kwitu z 1745 r.; Targ Świętojański 1751: pszenica ozima 10 zł, żyto 3 zł 15 gr, owies 2 zł, groch 6 zł",
        "transkrypcja": (
            "87.\n"
            "Roku 1745 Dnia 10 Novembra. Od Sławetnego Pana S. Szankiewicza Burmistrza Kraśnickiego odebrałem na... do obymowania Korona św. legowaną Złotych Polskich dwadziescia pięć No 25 z których zdałem rachunek.\n"
            "X. Szymkowski Promotor\n"
            "Targ Zboża w Niedzielę Trzecią po Trzech Krolach:\n"
            "Pszenica Ozimia po Złotych Dwanascie y groszy piętnascie\n"
            "Żyto Ozimie po Złotych Siedm\n"
            "Jęczmień y Tatarka po Złotych Szesc\n"
            "Owies po Złotych pięć\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi Feria prima ante Festum Mathiae Apostoli proxima 1750 Anno\n"
            "Oddał Rezydencyą Sławetny Mikołay Biegay dnia 22 Sławetnemu Grzegorzowi Pilaszkiewiczowi na miesięcy trzy.\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasniciensi die 21 Maii Anno 1750\n"
            "Oddał Sławetny Rezydent Grzegorz Pilaszkiewicz Sławetnemu Antoniemu Petrykowskiemu Rezydencyą na miesięcy trzy.\n"
            "Targ Swięto Jański Różnego Zboża Miary Lubelskiey w Roku 1751:\n"
            "Pszenica Ozimia bardzo piękna po Zł 10\n"
            "Pszenica Jara była po Zł 7\n"
            "Żyto Ozimie y Jare po Zło 3 gr 15\n"
            "Jęczmień był po Zło 3\n"
            "Hreczka była po Zło 3\n"
            "Owies był po Zło 2\n"
            "Groch był po Zło 6"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "174",
        "pagina": "pag. 87v",
        "data_rok": "1752",
        "osoby_i_podmioty": "Brak podmiotów (wykaz taksy zbóż z 1752 r.)",
        "kategoria": "Taksa zboża",
        "opis_sprawy": "Ostatni chronologicznie wpis taksy zbóż w księdze — Targ w Roku 1752 (pszenica ozima 10 zł, jara 6 zł, żyto ozime i jare 4 zł 15 gr, jęczmień 3 zł 15 gr, hreczka 4 zł, owies 1 zł 21 gr, grochu na targu nie było). Poniżej na czystej karcie próba pióra ('Xenophontes Biraz').",
        "kwoty_i_podatki": "Targ 1752: pszenica ozima 10 zł, jara 6 zł, żyto 4 zł 15 gr, jęczmień 3 zł 15 gr, hreczka 4 zł, owies 1 zł 21 gr",
        "transkrypcja": (
            "87v\n"
            "Targ w Roku 1752:\n"
            "Pszenica Ozima była po Zł 10\n"
            "Pszenica Jara była po Zł 6\n"
            "Żyto Ozime y Jare po Zło 4 gr 15\n"
            "Jęczmień po Zło 3 gr 15\n"
            "Hreczka po Zło 4\n"
            "Owies był po Zło 1 gr 21\n"
            "Grochu na targu nie było\n"
            "[Poniżej próba pióra:] Xenophontes Biraz"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "175",
        "pagina": "pag. 88",
        "data_rok": "1827 (wzm. 1733–1750)",
        "osoby_i_podmioty": "J. Dolinowski (sędzia pokoju powiatu kraśnickiego XIX w.)",
        "kategoria": "Atestacja urzędowa XIX w.",
        "opis_sprawy": "Końcowa atestacja księgi nr 14 miasta Kraśnika (obejmującej Dekreta, Manifesta, Wizye, Regestra tudzież Symplowe na Miasto i Przedmieścia od r. 1733 do 1750, od karty 1 do 88 włącznie, z adnotacją o nadbutwieniu, rozdarciu kart nr 48, 49, 52 do połowy oraz uszkodzeniu narożników kilku końcowych kart przez mole, nowo w półskórek oprawnej), sporządzona 14 lipca 1827 r. (nr 3076) z polecenia Trybunału Cywilnego Województwa Lubelskiego i podpisana przez J. Dolinowskiego z pieczęcią Sądu Pokoju Powiatu Kraśnickiego.",
        "kwoty_i_podatki": "Nr 14, karty 1–88, nr 3076",
        "transkrypcja": (
            "88.\n"
            "Ninieysza Księga Nro 14 Miasta Kraśnika Dekreta Manifesta Wizye Regestra tudzież Symplowe na Miasto i Przedmieścia od Roku 1733. do 1750. Obeymująca — od Karty 1. do 88. liczbą włącznie oznaczona, z nadmienieniem że jest nieco nadbutwiała y Karty Nro 48. 49. 52. do połowy powydzierane, y w końcu zaś po Rogach Kart kilka przez mole uszkodzone. — Nowo w pół Skurek oprawna Co w skutek polecenia Wysokiego Trybunału Cywilnego Woiewództwa Lubelskiego z dnia 14. Lipca 1827. roku Nro 3076. przy podpisaniu y przyciśnieniu pieczęci Sądu Pokoiu Powiatu Kraśnickiego Uskuteczniono.\n"
            "J. Dolinowski SPP Kras\n"
            "[Odcisk kwadratowej pieczęci Sądu Pokoju Powiatu Kraśnickiego]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "176",
        "pagina": "Okładka / Metryka końcowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów (metryka końcowa mikrofilmu AP Lublin)",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Końcowa metryka mikrofilmowa Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 14, nr mikrofilmu 110363, Lab. Mikrofilm. Arch. Dokum. Mechaniczne — KONIEC, dn. 12 IX 1959 r.).",
        "kwoty_i_podatki": "Nr tomu 14, mikrofilm 110363 (12 IX 1959)",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 14\n"
            "NR MIKROFILMU 110363\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNE\n"
            "KONIEC\n"
            "DN. 12 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part6 + records_part7
with open("/home/ubuntu/workspace/Gen/main_data_j30_part7.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#176) do main_data_j30_part7.json")
