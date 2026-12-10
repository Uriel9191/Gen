#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 29 (skany 101-125 z 318, fol. 48v-60v, lata 1722-1728).
Łączy rekordy Partii 1-4 (#1-#100) z Partią 5 (#101-#125) i zapisuje 125 rekordów do main_data_j29_part5.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part4.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 100, f"Oczekiwano 100 rekordow z Partii 1-4, jest {len(prev_records)}"

part5_records = [
    {
        "nr_skanu": "101",
        "pagina": "fol. 48v",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Matyjasz Nagórny (sprzedający, z fol. 48r); "
            "Marianna Gancarówna (żona Matyjasza Nagórnego); "
            "Józef Maziarzek (sąsiad na Podwalu); "
            "Icek Jarosławski (niewierny, sąsiad na Podwalu); "
            "Jan Tarliński (nieboszczyk, sąsiad); "
            "Kazimierz Solecki (sławetny, burmistrz, nabywca); "
            "Marianna Łośkówna (żona Kazimierza Soleckiego, nabywczyni); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Jan Barankowicz (sławetny, drugi burmistrz / stary podwójci); "
            "Adam Potokowicz (sławetny, ławnik); "
            "Szymon Frankiewicz (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Szymon Mogielak (sługa miejski)"
        ),
        "kategoria": "Rezygnacja i intromisja chałupy z ogrodem",
        "opis_sprawy": "Dokończenie sprzedaży z fol. 48r: Matyjasz Nagórny i Marianna Gancarówna sprzedają chałupę z ogrodem na Podwalu (między Józefem Maziarzkiem a Ickiem Jarosławskim, do ogrodu nieboszczyka Jana Tarlińskiego) sławetnemu Kazimierzowi Soleckiemu burmistrzowi i Mariannie Łośkównie małżonkom za 150 zł polskich; intromisja pod zieloną rózgą.",
        "kwoty_i_podatki": "150 zł polskich (cena chałupy z ogrodem na Podwalu)",
        "transkrypcja": (
            "chałupy z ogrodem na Podwalu leżącą między Józefem Maziarz-\n"
            "kiem z jednej a Ickiem Jarosławskim z drugiej ciągnącą się do ogrodu\n"
            "nieboszczyka Jana Tarlińskiego, oni przedali dali darowali y zrezygno-\n"
            "wali sławetnemu Kazimierzowi Soleckiemu Burmistrzowi y Maryannie Łoś-\n"
            "kównie Małżonkom y ich Sukcessorom za summę złotych Polskich sto\n"
            "pięćdziesiąt monety y liczby w Koronie idącej w każdy złoty rachując\n"
            "po gr 30. Których odebraniu pomienieni przedawcy kupców swych y\n"
            "ich Sukcessorów kwitują y wolnych czynią nic sobie prawa ani\n"
            "własności ani Sukcessorom swym nie zostawując ale na pomienionych\n"
            "kupców y ich Sukcessorów wlewają dopuszczając im ex nunc realnej\n"
            "intromissyi y spokojnej possessyi którego ogrodu y chałupy mocni będą\n"
            "zażywać przedać dać darować y na swój pożytek y Sukcessorów swych\n"
            "gdzie będą rozumieli obrócić na którą intromissyą byli deputowani\n"
            "Sławetni Pan Wawrzyniec Pilaszkiewicz Burmistrz Jan Barankowicz drugi\n"
            "Burmistrz Jan Barankowicz stary Podwójci Adam Potokowicz Szymon\n"
            "Frankiewicz Ławnicy Kacper Frankiewicz Pisarz którzy według prawa\n"
            "Maydeburskiego po trzy kroć obwoławszy przez Szymona Mogielaka Sługę\n"
            "Miejskiego pod Zieloną rózgą oddali. Co jest do Akt Niniejszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "102",
        "pagina": "fol. 49r",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Kacper Frankiewicz (sławetny, wójt / Advocatus); "
            "Szymon Frankiewicz (sławetny, prokonsul i cechmistrz krawiecki); "
            "Jakub Giżyński (sławetny, konsul); "
            "Wawrzyniec Pilaszkiewicz (sławetny, konsul i cechmistrz kuśnierski); "
            "Adam Wilczyński (sławetny, konsul); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Wojciech Tokarz (Albertus Tokarz, ławnik); "
            "Jakub Zysko (ławnik i wójt na Piasku); "
            "Mikołaj Okoń (ławnik i cechmistrz szewski); "
            "Andrzej Zdybiowicz (Andrzej Zdyb, ławnik); "
            "Stanisław Staromieyski (cechmistrz kowalski); "
            "Matyjasz Ruczyński (cechmistrz tkacki); "
            "Marcin Kępa (wójt na Zarzeczu); "
            "Paweł Mazurek (wójt na Górach i Podlesiu)"
        ),
        "kategoria": "Elekcja magistratu, cechmistrzów i wójtów przedmiejskich",
        "opis_sprawy": "Annus 1722, Feria 3tia ante Festum S. Catharinae — uroczysta elekcja i wykaz władz miejskich Kraśnika: wójt Kacper Frankiewicz, prokonsul Szymon Frankiewicz, konsulowie (Jakub Giżyński, Wawrzyniec Pilaszkiewicz, Adam Wilczyński), podwójci Jan Barankowicz, ławnicy (Wojciech Tokarz, Jakub Zysko, Mikołaj Okoń, Andrzej Zdybiowicz), starsi cechów (kuśnierskiego, szewskiego, krawieckiego, kowalskiego, tkackiego) oraz wójtowie przedmiejscy i dziesiętnicy (Piasek, Zarzecze, Góry i Podlesie).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Annus 1722.\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 3tia ante\n"
            "Festum Sanctae Catharinae.\n"
            "Praesentibus Famatis Gasparo Frankiewicz Advocato Jurato Crasnicensi,\n"
            "Simone Frankiewicz Proconsule, Jacobo Giżyński, Laurentio Pilaszkiewicz,\n"
            "Adamo Wilczyński Consulibus; Joanne Barankowicz Viceadvocato, Alberto\n"
            "Tokarz, Jacobo Zysko, Nicolao Okoń, Andrea Zdybiowicz Scabinis.\n"
            "Archimagistri seu Cechmagistri:\n"
            "Pellionum Famatus Laurentius Pilaszkiewicz.\n"
            "Sutorum Famatus Nicolaus Okoń.\n"
            "Sartorum Famatus Simon Frankiewicz.\n"
            "Fabrorum Famatus Stanislaus Staromieyski.\n"
            "Textorum Famatus Mathias Ruczyński.\n"
            "Wójtowie Przedmiejscy y Dziesiętnicy:\n"
            "Na Piasku Jakub Zysko.\n"
            "Na Zarzeczu Marcin Kępa.\n"
            "Na Górach y na Podlesiu Paweł Mazurek."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "103",
        "pagina": "fol. 49v",
        "data_rok": "1723",
        "osoby_i_podmioty": (
            "Sebastian Duraczyński (uczciwy, kotlarz kraśnicki, powód); "
            "Antoni Mrozowski (pozwany, arendujący dom); "
            "Samuel Wierzbowski (komisarz, podpis); "
            "Jakub A. Makowski (komisarz, podpis)"
        ),
        "kategoria": "Dekret komisarski w sprawie kontraktu arendy domu",
        "opis_sprawy": "Dekret z 27 lutego 1723 r. w sporze Sebastiana Duraczyńskiego kotlarza kraśnickiego przeciwko Antoniemu Mrozowskiemu o niedotrzymanie kontraktu arendy domu z 2 czerwca 1722 r. i kwitu z 22 lutego 1723 r. na 100 zł 12 gr. Nakaz zwrotu 10 zł w ciągu dwóch niedziel przez Mrozowskiego oraz zapłaty podatków miejskich od św. Katarzyny.",
        "kwoty_i_podatki": "100 zł 12 gr (kwit z 22 II 1723); 10 zł (zwrot w 2 niedziele); podatki miejskie od św. Katarzyny",
        "transkrypcja": (
            "Actum die 27 Februarii 1723.\n"
            "W sprawie między uczciwym Sebastianem Duraczyńskim Kotlarzem Kraśni-\n"
            "ckim powodem z jednej a Antonim Mrozowskim pozwanym z drugiej strony\n"
            "o niedotrzymanie kontraktu arendy domu pod datą die 2 Junii Anno\n"
            "1722 uczynionego y kwitu die 22 Februarii 1723 na złotych sto y groszy\n"
            "dwanaście danego. Sąd zważywszy kontrowersye stron oboich nakazuje\n"
            "aby Antoni Mrozowski w niedziel dwie wrócił y oddał Sebastianowi\n"
            "Duraczyńskiemu złotych dziesięć, a przy tym podatki wszystkie miejskie\n"
            "od święta świętej Katarzyny przypadające aby tenże Mrozowski zapłacił\n"
            "y ze wszystkiego pomienionego Duraczyńskiego ewinkował sub executione.\n"
            "Samuel Wierzbowski mp.\n"
            "Jakub A. Makowski [?] mp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "104",
        "pagina": "fol. 50r",
        "data_rok": "1723",
        "osoby_i_podmioty": (
            "Andrzej Rta... (uczestnik intromisji w Rynku); "
            "Kacper Frankiewicz (sławetny, wójt); "
            "Szymon Frankiewicz (sławetny, prezydent); "
            "Jakub Giżyński (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Antoni Mrozowski (sprzedający ogródek); "
            "Marianna Wolakówna (żona Antoniego Mrozowskiego); "
            "Karol Mrozowski (nieboszczyk, ojciec Antoniego); "
            "Kanaszkowski (sąsiad za Bramą Lubelską); "
            "Kazimierz Solecki (sławetny, sąsiad); "
            "Andrzej Sękowicz (nabywca ogródka); "
            "Marianna Pakulanka (żona Andrzeja Sękowicza)"
        ),
        "kategoria": "Intromisja do domu w Rynku / Rezygnacja ogródka",
        "opis_sprawy": "Dwa akty z 1723 r.: (1) Feria 6ta Februarii — intromisja z woli ordynata i ekonoma do domu w Rynku zwanego Zamczewskiego [?] przy deputowanych urzędnikach (Kacper Frankiewicz wójt, Szymon Frankiewicz prezydent, Jakub Giżyński burmistrz, Andrzej Sadowski pisarz); (2) Feria 3tia post Dominicam Palmarum — Antoni Mrozowski i Marianna Wolakówna małżonkowie sprzedają ogródek ojczysty po nieboszczyku Karolu Mrozowskim za Bramą Lubelską zwany Gołębiowski (między ogródkiem Kanaszkowskiego a Kazimierza Soleckiego) Andrzejowi Sękowiczowi i Mariannie Pakulance za 15 zł (dokończenie na fol. 50v).",
        "kwoty_i_podatki": "15 zł polskich (cena ogródka Gołębiowskiego)",
        "transkrypcja": (
            "Actum Feria 6ta Februarii Anno 1723.\n"
            "Z woli Jaśnie Wielmożnego Ordynata y Pana Ekonoma stała się intromissya\n"
            "do domu w Rynku stojącego zwanego Zamczewskiego [?] przy bytności\n"
            "Andrzeja Rta... [?] y deputowanych z Urzędu Sławetnych Kacpra Frankiewicza\n"
            "Wójta, Szymona Frankiewicza Prezydenta, Jakuba Giżyńskiego Burmistrza,\n"
            "Andrzeja Sadowskiego Pisarza.\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 3tia\n"
            "post Dominicam Palmarum Anno 1723.\n"
            "Przed Urzędem y Aktami Niniejszymi Wójtowskiemi Ławniczemi Przysięgłemi\n"
            "Kraśnickiemi osobiście stanąwszy Uczciwi Antoni Mrozowski y Maryanna\n"
            "Wolakówna Małżonkowie zdrowi będąc na ciele y umyśle nie przymuszeni\n"
            "ani żadnym błędem uwiedzeni ale jawnie jaśnie dobrowolnie Małżonek sam\n"
            "przez się Małżonka zaś z przytomnością Małżonka swego jako Opiekuna\n"
            "dożywotniego zeznali y wyraźliwemi słowy wyznali iż oni ogródek swój\n"
            "ojczysty po nieboszczyku Karolu Mrozowskim za Bramą Lubelską leżący\n"
            "zwany Gołębiowski między ogródkiem Kanaszkowskiego z jednej a Kazimierza\n"
            "Soleckiego z drugiej strony leżący, przedali dali darowali y zrezygnowali\n"
            "Uczciwym Andrzejowi Sękowiczowi y Maryannie Pakulance Małżonkom y ich\n"
            "Sukcessorom za summę złotych piętnaście..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "105",
        "pagina": "fol. 50v",
        "data_rok": "1723",
        "osoby_i_podmioty": (
            "Antoni Mrozowski (sprzedający); "
            "Marianna Wolakówna (żona Antoniego Mrozowskiego); "
            "Andrzej Sękowicz (nabywca z fol. 50r); "
            "Marianna Pakulanka (żona Andrzeja Sękowicza); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Szymon Mogielak (sługa miejski); "
            "Karol Mrozowski (nieboszczyk, ojciec Antoniego); "
            "Icek Dawidowic (niewierny, właściciel winiarni za Bramą Lubelską)"
        ),
        "kategoria": "Dokończenie rezygnacji ogródka / Rezygnacja ogrodu Rubiszowskiego",
        "opis_sprawy": "Dokończenie sprzedaży ogródka Gołębiowskiego Andrzejowi Sękowiczowi i Mariannie Pakulance za 15 zł (obecni: Jan Grymuza ławnik, Andrzej Sadowski pisarz, Szymon Mogielak sługa miejski); następnie Feria 4ta post Festa Solennia Resurrectionis Christi 1723 — Antoni Mrozowski i Marianna Wolakówna sprzedają ogród po Karolu Mrozowskim za Bramą Lubelską zwany Rubiszowski przy winiarni Icka Dawidowica (dokończenie na fol. 51r).",
        "kwoty_i_podatki": "15 zł (zakończenie poprzedniej transakcji)",
        "transkrypcja": (
            "monety y liczby w Koronie idącej w każdy złoty rachując po gr 30.\n"
            "Których odebraniu pomienieni przedawcy kupców swych y ich Sukcesso-\n"
            "rów kwitują y wolnych czynią nic sobie prawa ani własności nie zosta-\n"
            "wując ale na kupców wlewają. Na którą intromissyą byli deputowani\n"
            "Sławetny Pan Jan Grymuza Ławnik, Andrzej Sadowski Pisarz, którzy przez\n"
            "Szymona Mogielaka Sługę Miejskiego pod zieloną rózgą oddali.\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 4ta post Festa\n"
            "Solennia Resurrectionis Christi Anno 1723.\n"
            "Przed Urzędem y Aktami Niniejszymi Wójtowskiemi Ławniczemi Przysięgłemi\n"
            "Kraśnickiemi osobiście stanąwszy Uczciwi Antoni Mrozowski y Maryanna\n"
            "Wolakówna Małżonkowie zdrowi będąc na ciele y umyśle nie przymuszeni\n"
            "ani żadnym błędem uwiedzeni ale jawnie jaśnie dobrowolnie zeznali iż\n"
            "oni ogród swój po nieboszczyku Karolu Mrozowskim za Bramą Lubelską\n"
            "zwany Rubiszowski między winiarnią Icka Dawidowica..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "106",
        "pagina": "fol. 51r",
        "data_rok": "1723",
        "osoby_i_podmioty": (
            "Antoni Mrozowski (sprzedający, z fol. 50v); "
            "Marianna Wolakówna (żona Antoniego Mrozowskiego); "
            "Sebastian Duraczyński (uczciwy, nabywca); "
            "Teresa Iwanówna (żona Sebastiana Duraczyńskiego); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Szymon Mogielak (sługa miejski); "
            "Stanisław Koczón (uczciwy, sprzedający); "
            "Katarzyna Koczónka (żona Stanisława Koczóna)"
        ),
        "kategoria": "Dokończenie rezygnacji ogrodu Rubiszowskiego / Rezygnacja ogrodu na Podlesiu",
        "opis_sprawy": "Dokończenie sprzedaży ogrodu Rubiszowskiego (od drogi lubelskiej pod lasem szpitalnym aż do drogi ponad Kroceń) przez Antoniego Mrozowskiego i Mariannę Wolakównę uczciwemu Sebastianowi Duraczyńskiemu i Teresie Iwanównie małżonkom za 26 zł polskich; następnie Feria 6ta post Festa Solennia Resurrectionis Christi Proxima Anno 1723 — Stanisław Koczón i Katarzyna małżonkowie sprzedają swój ogród własny po rodzicach (dokończenie na fol. 51v).",
        "kwoty_i_podatki": "26 zł polskich (cena ogrodu Rubiszowskiego)",
        "transkrypcja": (
            "ogrodu szpitalnego poczynający się od drogi lubelskiej pod la-\n"
            "sem szpitalnym kończący się także do drogi co idzie ponad\n"
            "Kroceń. One przedali dali darowali y zrezygnowali Ucci-\n"
            "wemu Sebestyanowi Duraczyńskiemu y Teresie Iwanównie Mał-\n"
            "żonkom y ich Sukcessorom za Summę Złotych Polskich\n"
            "Dwadzieścia Sześć monety y liczby w Koronie idącej w każdy\n"
            "złoty rachując po gr N° 30 gotowych y rzetelnie odliczonych pie-\n"
            "niędzy których Odebraniu pomienieni przedawcy Kupców swo-\n"
            "ich y ich Sukcessorów kwitują y wolnych czynią nic sobie\n"
            "prawa ani własności ani Sukcessorom swoim nie zostawują\n"
            "ale na pomienionych Kupców y ich Sukcessorów wlewają do-\n"
            "puszczając im ex nunc realney Intromissyi y spokojney Possessyi\n"
            "którego ogrodu mocni będą zażywać przedać dać darować y na\n"
            "swój pożytek y Sukcessorów ich gdzie będą wolno obrócić na którą In-\n"
            "tromissyą byli deputowani Sław. P. Jan Grymuza Ławnik y And:\n"
            "Sadowski Pisarz którzy według Prawa Maydeburskiego po\n"
            "trzy kroć obwoławszy przez Szymona Mogielaka Sługę Miey-\n"
            "skiego pod Zieloną ruzgą oddali. Co iest do Akt Niniey-\n"
            "szych zapisano.\n"
            "Actum Coram Officio Advocatiali et Scabinali\n"
            "Feria 6ta post Festa Solennia Resurrectionis Chri-\n"
            "sti Proxima Anno 1723.\n"
            "Przed Urzędem y Aktami Ninieyszemi Woytowskiemi Ła-\n"
            "wniczemi Przysięgłemi Kraśnickiemi osobiście stanąwszy\n"
            "Ucciwy Stanisław Koczón y Katarzyna Małżon-\n"
            "kowie zdrowi będąc na Ciele y Umyśle, nieprzymuszeni ani\n"
            "żadnym błędem uwiedzeni ale iawnie jaśnie dobrowolnie Mał-\n"
            "żonek sam przez się Małżonka zaś z przytomnością Małżonka\n"
            "swego jako Opiekuna Dożywotniego zeznali y wyraźliwe-\n"
            "mi słowy wyznali iż Oni Ogród swój własny po Rodzicach\n"
            "onym należący ani żadnym długiem onerowany nazywający"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "107",
        "pagina": "fol. 51v",
        "data_rok": "1723",
        "osoby_i_podmioty": (
            "Stanisław Koczón (sprzedający, z fol. 51r); "
            "Katarzyna Koczónka (żona Stanisława Koczóna); "
            "Jerzy Łucki (sąsiad na Podlesiu); "
            "Marcin (sąsiad na Podlesiu); "
            "Ćwikłowie (sąsiedzi na Podlesiu); "
            "Andrzej Boguta (uczciwy, nabywca); "
            "Jadwiga Byrakówna (żona Andrzeja Boguty); "
            "Mikołaj Okoń (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Szymon Mogielak (sługa miejski); "
            "Michał Żminda (uczciwy, sprzedający); "
            "Helena Buraczonka (żona Michała Żmindy)"
        ),
        "kategoria": "Dokończenie rezygnacji ogrodu Kuczyńskiego / Rezygnacja ogrodu Wołoszyńskiego",
        "opis_sprawy": "Dokończenie sprzedaży ogrodu Kuczyńskiego na Przedmieściu Podlesiu (między miedzami Jerzego Łuckiego i sąsiada Marcina, do ogrodu Ćwikłów) przez Stanisława i Katarzynę Koczónów uczciwym Andrzejowi Bogucie i Jadwidze Byrakównie małżonkom za 20 zł; następnie Feria Secunda post Dominicam Tertiam in Albis proxima 1723 — Michał Żminda i Helena Buraczonka małżonkowie sprzedają swój ogród własny po rodzicach zwany Wołoszyński (między miedzami Kamieńszczyńską i Ćwiklińską) tymże Andrzejowi Bogucie i Jadwidze Byrakównie za 70 zł (dokończenie na fol. 52r).",
        "kwoty_i_podatki": "20 zł polskich (cena ogrodu Kuczyńskiego); 70 zł polskich (cena ogrodu Wołoszyńskiego)",
        "transkrypcja": (
            "się Kuczyński leżący na Przedmieściu Podlesiu między miedzami Je-\n"
            "rzego Łuckiego y Sąsiada Jego Marcina poczynający się od drogi a koń-\n"
            "czy się po ogród Ćwikłów. Oni przedali dali darowali y zrezygnowa-\n"
            "li Uczciw. Andrzejowi Bogucie Jadwidze Byrakównie Małżonkom\n"
            "y ich Sukcessorom za Summę Złotych Dwadzieścia monety y liczby\n"
            "w Koronie idącej w każdy złoty rachując po gr 30 gotowych y rzetelnie\n"
            "odliczonych pieniędzy których Odebraniu pomienieni przedawcy\n"
            "Kupców Swoich y ich Sukcessorów kwitują y wolnych czynią nic\n"
            "sobie prawa ani własności ani Sukcessorom swoim niezostawują\n"
            "ale na pomienionych Kupców swoich y ich Sukcessorów wlewają dopu-\n"
            "szczając im ex nunc realney Urzędowney Intromissyi y spokojney Posse-\n"
            "ssyi którego Ogródka mocni będą zażywać przedać dać darować y\n"
            "na swój pożytek y Sukcessorów ich gdzie będą wolno obrócić na któ-\n"
            "rą Intromissyą deputowani byli Sław. Mikołaj Okoń Sław. Jan\n"
            "Grymuza Ławnicy Andrzej Sadowski Pisarz którzy według\n"
            "Prawa Maydeburskiego po trzy kroć obwoławszy przez Szymona Mo-\n"
            "gielaka Sługę Miejskiego pod Zieloną ruzgą oddali Co iest do\n"
            "Akt Ninieyszych zapisano.\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasni-\n"
            "censi Feria Secunda post Dominicam Tertiam in Albis proxima\n"
            "1723 Anno.\n"
            "Przed Urzędem y Aktami Ninieyszemi W.Ł.P.K. personaliter sta-\n"
            "nąwszy Sław. Michał Żminda y Helena Buraczonka Małżonko-\n"
            "wie zdrowi będąc na Ciele y Umyśle nieprzymuszeni ani żadnym błę-\n"
            "dem uwiedzeni ale iawnie iaśnie dobrowolnie Małżonek sam przez\n"
            "się Małżonka zaś z przytomnością Małżonka swego jako Opiekuna do-\n"
            "żywotniego zeznali y wyraźliwemi słowy wyznali iż Oni Ogród swój\n"
            "własny po Rodzicach onym należący ani żadnym długiem onero-\n"
            "wany nazywający się Wołoszyński między miedzami Kamieńszczyńską\n"
            "y Ćwiklińską Oni przedali dali darowali y zrezygnowali Uczciw. An-\n"
            "drzejowi Bogucie Jadwidze Byrakównie Małżonkom y ich Sukcesso-\n"
            "rom za Summę Złotych Siedmdziesiąt monety y liczby w Koronie idą-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "108",
        "pagina": "fol. 52r",
        "data_rok": "1723-1724",
        "osoby_i_podmioty": (
            "Michał Żminda (sprzedający, z fol. 51v); "
            "Helena Buraczonka (żona Michała Żmindy); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Mikołaj Okoń (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Wojciech Boyko (strażnik miejski); "
            "Sebastian Duraczyński (uczciwy, kotlarz z Kraśnika); "
            "Eliasz Abramowicz (niewierny, faktor skarbowy); "
            "Zymbel Kapłowicz (niewierny, arendarz wilkołaski); "
            "Anna Młynarczykówna (uczciwa, sprzedająca)"
        ),
        "kategoria": "Dokończenie rezygnacji / Waga kotłów wilkołaskich / Rezygnacja ćwierci roli",
        "opis_sprawy": "Dokończenie sprzedaży ogrodu Wołoszyńskiego z fol. 51v (obecni: Jan Barankowicz podwójci, Mikołaj Okoń i Jan Grymuza ławnicy, Andrzej Sadowski pisarz, Wojciech Boyko strażnik miejski); następnie wpis z 28 sierpnia 1723 r.: waga kotłów gorzałczanych i piwnego ze wsi Wilkołaza odważonych przez kotlarza Sebastiana Duraczyńskiego przy faktorze skarbowym Eliaszu Abramowiczu i arendarzu wilkołaskim Zymblu Kapłowiczu (łącznie 238 1/2 funtów miedzi); na dole akt z 1724 r. (Feria Quinta post Festum S. Stanislai): uczciwa Anna Młynarczykówna staje do rezygnacji ćwierci roli (dokończenie na fol. 52v).",
        "kwoty_i_podatki": "Waga kotłów: N° 14, N° 36, suma 238 1/2 funtów miedzi",
        "transkrypcja": (
            "cej w każdy złoty rachując po gr 30 gotowych y rzetelnie odliczonych\n"
            "pieniędzy których Odebraniu pomienieni przedawcy Kupców Swoich\n"
            "y ich Sukcessorów kwitują y wolnych czynią nic sobie prawa\n"
            "ani własności ani Sukcessorom swoim niezostawują ale na pomienio-\n"
            "nych Kupców Swoich y ich Sukcessorów wlewają dopuszczając im ex\n"
            "nunc realney Urzędowney Intromissyi y spokojney Possessyi którego\n"
            "ogrodu mocni będą zażywać przedać dać darować y na swój poży-\n"
            "tek y Sukcessorów ich gdzie będą wolno obrócić na którą Intromissyą\n"
            "deputowani byli Sławetny Jan Barankowicz Podwójci Sławetni Mi-\n"
            "kołaj Okoń Jan Grymuza Ławnicy Andrzej Sadowski Pisarz\n"
            "którzy według Prawa Maydeburskiego po trzy kroć obwoławszy\n"
            "przez Wojciecha Boyka Strażnika Miejskiego pod Zieloną ruz-\n"
            "gą oddali Co iest do Akt Ninieyszych zapisano.\n"
            "Roku 1723 Dnia 28 Sierpnia Waga Kotłów Gorzałcza-\n"
            "nych y Piwnego ze Wsi Wilkołaza przy Urzędzie Oboymga\n"
            "Izmienistym y Ucciwym Sebestyanie Duraczyńskim Ko-\n"
            "tlarzu z Kraśnika odważonych y ztazowanych tęż na\n"
            "brut oddało to iest funtów N° 14 y za Obręcz żelazną któ-\n"
            "ra ważyła funtów N° 36 przy tymże Urzędzie oddać\n"
            "Niewiernemu Eliaszowi Abramowiczowi Faktorowi Skarbowemu\n"
            "Niewiernemu Zymblowi Kapłowiczowi Arendarzowi Wilkołaskiemu\n"
            "do browaru wilkołaskiego kotłów też gorzałczanych je-\n"
            "den nowy a dwa starych z czapkami y rurami y kocioł piwny\n"
            "jeden te kotły wytargawszy brudy y żelazo alias rachując\n"
            "miedź y cynę oddać temuż zwyż pomienionemu Aren-\n"
            "darzowi funtów N° 238 1/2.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cras-\n"
            "nicensi Feria Quinta post Festum Sancti Stanislai\n"
            "Episcopi et Martiris Proxima 1724 Anno.\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi W.Ł.P.K. per-\n"
            "sonaliter stanąwszy Ucciwa Anna Młynarczykówna"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "109",
        "pagina": "fol. 52v",
        "data_rok": "1724",
        "osoby_i_podmioty": (
            "Anna Młynarczykówna (sprzedająca, z fol. 52r); "
            "Świerczyńska [? / Sierakowska] (sąsiadka roli); "
            "Młynarczykowscy (sąsiedzi roli); "
            "Wojciech Kawka (uczciwy, nabywca); "
            "Katarzyna Grzymkówna (żona Wojciecha Kawki); "
            "Jakub Giżyński (sławetny, burmistrz); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Mikołaj Okoń (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz i sprzedający); "
            "Jan Ślosarczyk (woźny miejski); "
            "Helena Iwaniczonka (żona Andrzeja Sadowskiego)"
        ),
        "kategoria": "Dokończenie rezygnacji ćwierci roli / Rezygnacja ogródka Foxowskiego",
        "opis_sprawy": "Dokończenie sprzedaży z fol. 52r: Anna Młynarczykówna sprzedaje własną ćwierć roli nazwaną Młynarczykowska po rodzicach (między miedzami z jednej strony Świerczyńskiej [?] i z drugiej Młynarczykowskiej) uczciwemu Wojciechowi Kawce i Katarzynie Grzymkównie małżonkom za 60 zł polskich; następnie Feria 6ta post Festum S. Stanislai 1724 — sławetny Andrzej Sadowski i Helena Iwaniczonka małżonkowie zeznają sprzedaż ogródka (dokończenie na fol. 53r).",
        "kwoty_i_podatki": "60 zł polskich (cena ćwierci roli Młynarczykowskiej)",
        "transkrypcja": (
            "zdrowa będąc na Ciele y Umyśle nieprzymuszona ani żadnym błę-\n"
            "dem uwiedziona ale jawnie jaśnie dobrowolnie zeznała y wyra-\n"
            "źliwemi słowy wyznała iż Ona Swoją własną ćwierć roli na-\n"
            "zwaną Młynarczykowską po swoich własnych Rodzicach jej\n"
            "w sukcessyi należącą między miedzami z jednej strony ćwierci\n"
            "Świerczyńskiej [?] z drugiej Młynarczykowskiej leżącą ani żadnym\n"
            "długiem onerowaną przedała dała darowała y zrezygnowała Uc-\n"
            "ciwym Wojciechowi Kawce y Katarzynie Grzymkównie Małżon-\n"
            "kom y ich Sukcessorom za Summę złotych Sześćdziesiąt\n"
            "monety y liczby w Koronie idącej w każdy złoty rachując po gr\n"
            "N° 30 gotowych y rzetelnie odliczonych pieniędzy których\n"
            "Odebraniu pomieniona przedawczyni kupców swych y ich\n"
            "Sukcessorów kwituje y wolnych czyni nic sobie własności ani\n"
            "prawa ani Sukcessorom swym nie zostawuje ale na pomie-\n"
            "nionych kupców swych y ich Sukcessorów wlewa dopuszczając\n"
            "im ex nunc realney Urzędowney Intromissyi y spokojney Posse-\n"
            "ssyi której ćwierci mocni będą zażywać dać darować y na\n"
            "swój pożytek y ich Sukcessorów gdzie będą wolno obrócić. Na którą\n"
            "Intromissyą byli deputowani Sławetni Jakub Giżyński\n"
            "Szymon Frankiewicz Burmistrzowie Sław. Jan Barankowicz\n"
            "Podwójci Sław. Mikołaj Okoń Ławnik Andrzej Sado-\n"
            "wski Pisarz którzy według Prawa Maydeburskiego po trzy\n"
            "kroć obwoławszy przez Jana Ślosarczyka Woźnego\n"
            "Miejskiego pod Zieloną ruzgą oddali. Co iest do Akt\n"
            "Ninieyszych zapisano.\n"
            "Actum Coram Officio Composito Feria 6ta post\n"
            "Festum Sancti Stanislai Episcopi et Mart. Proxima 1724.\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi personaliter\n"
            "stanąwszy Sławetni Andrzej Sadowski y\n"
            "Helena Iwaniczonka Małżonkowie zdrowi będąc\n"
            "na ciele y umyśle nieprzymuszeni ani żadnym błę-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "110",
        "pagina": "fol. 53r",
        "data_rok": "1724",
        "osoby_i_podmioty": (
            "Andrzej Sadowski (pisarz, sprzedający z fol. 52v); "
            "Helena Iwaniczonka (żona Andrzeja Sadowskiego); "
            "Kazimierz Chrzanowicz (sąsiad); "
            "Wawrzyniec Pilaszkiewicz (sławetny, sąsiad); "
            "Benedykt Strzałkowski (uczciwy, nabywca); "
            "Marianna Bodnicka (żona Benedykta Strzałkowskiego); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jakub Zysko (sławetny, ławnik); "
            "Jan Ślosarczyk (woźny miejski)"
        ),
        "kategoria": "Dokończenie rezygnacji ogródka Foxowskiego",
        "opis_sprawy": "Dokończenie sprzedaży z fol. 52v: Andrzej Sadowski i Helena Iwaniczonka sprzedają ogródek własny nazwany Foxowski po swoich rodzicach (między miedzami Kazimierza Chrzanowicza i Wawrzyńca Pilaszkiewicza) uczciwemu Benedyktowi Strzałkowskiemu i Mariannie Bodnickiej małżonkom za 36 zł w monecie bieżącej po 30 gr (obecni: Szymon Frankiewicz burmistrz, Wojciech Tokarz i Jakub Zysko ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk woźny miejski).",
        "kwoty_i_podatki": "36 zł w monecie bieżącej po 30 gr (cena ogródka Foxowskiego)",
        "transkrypcja": (
            "uwiedzeni ale jawnie jaśnie dobrowolnie zeznali\n"
            "y wyraźliwemi słowy wyznali iż Oni Swój o-\n"
            "gródek własny nazwany Foxowski po swoich\n"
            "własnych rodzicach onym należący ten ogró-\n"
            "dek leżący między miedzami z jednej strony Ucci-\n"
            "wego Kazimierza Chrzanowicza z drugiej strony\n"
            "Sław. Wawrzyńca Pilaszkiewicza żadnym\n"
            "długiem ani wyderkafem niebędąc onerowa-\n"
            "ny przedali dali darowali Uczciwemu Be-\n"
            "nedyktowi Strzałkowskiemu y Maryannie Bo-\n"
            "dnickiej Małżonkom y ich Sukcessorom\n"
            "za Summę Złotych N° 36 in currenti mo-\n"
            "neta w każdy złoty rachując po gr N° 30\n"
            "gotowych y rzetelnie odliczonych pieniędzy z któ-\n"
            "rych pomienieni przedawcy kupców swych y ich\n"
            "Sukcessorów kwitują y wolnych czynią nic zgoła\n"
            "sobie ani prawa ani Sukcessorom swym nie\n"
            "zostawują ale na pomienionych Kupców swych\n"
            "y ich Sukcessorów wlewają dopuszczając im\n"
            "ex nunc realney Intromissyi y spokojney Posse-\n"
            "ssyi którego Ogroda mocni będą zażywać dać da-\n"
            "rować y na swój pożytek y ich Sukcessorów gdzie\n"
            "im będzie obrócić na którą Intromissyą byli\n"
            "Sław. Szymon Frankiewicz Burmistrz Wojciech Tokarz\n"
            "Jakub Zysko Ławnicy Andrzej Sadowski Pisarz\n"
            "na ten czas którzy według Prawa Maydeburskiego\n"
            "po trzy kroć obwoławszy przez Jana Ślosarczyka Wo-\n"
            "źnego Miejskiego pod Zieloną ruzgą oddali. Co iest\n"
            "do Akt Ninieyszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "111",
        "pagina": "fol. 53v",
        "data_rok": "1725",
        "osoby_i_podmioty": (
            "Szymon Wiatrek (uczciwy, sprzedający); "
            "Anna Troyczakówna (żona Szymona Wiatrka); "
            "Opiekowska (kwatera sąsiednia na Zarzeczu); "
            "Jan Troyczak (sąsiad na Zarzeczu); "
            "Grzegorz Ryć (uczciwy, nabywca); "
            "Jadwiga Bronkówna (żona Grzegorza Rycia)"
        ),
        "kategoria": "Rezygnacja kwatery półanka na Zarzeczu",
        "opis_sprawy": "Feria 2da post Festum Annuntiationis B.M.V. Prox. 1725 — uczciwy Szymon Wiatrek i Anna Troyczakówna małżonkowie sprzedają swój własny grunt to jest kwaterę półanka na Zarzeczu (między miedzami kwatery Opiekowskiej i Jana Troyczaka) z chałupą, stodołą i działkami około stodoły stojącymi uczciwemu Grzegorzowi Ryciowi i Jadwidze Bronkównej małżonkom za 120 zł polskich (dokończenie na fol. 54r).",
        "kwoty_i_podatki": "120 zł polskich (cena kwatery półanka z chałupą i stodołą)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali\n"
            "Crasnicensi Feria 2da post Festum Annun-\n"
            "tiationis B.M.V. Prox. 1725 Anno.\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi Woyto-\n"
            "wskiemi Ławniczemi Przysięgłemi Kraśnickiemi\n"
            "Osobiście stanąwszy Ucciwy Szymon Wiatrek y Anna\n"
            "Troyczakówna Małżonkowie zdrowi będąc na cie-\n"
            "le y umyśle nieprzymuszeni ani żadnym błędem\n"
            "uwiedzeni ale iawnie jaśnie dobrowolnie Małżo-\n"
            "nek sam przez się Małżonka zaś z przytomnością\n"
            "Małżonka swego jako Opiekuna dożywotniego ze-\n"
            "znali y wyznali słowy wyraźliwemi iż Oni swój\n"
            "własny grunt to iest kwaterę półanka na Zarzeczu\n"
            "leżącą między miedzami z jednej strony Opiekowskiej\n"
            "kwatery z drugiej strony Jana Troyczaka przedali Ucci-\n"
            "wemu Grzegorzowi Ryciowi y Jadwidze Bronko-\n"
            "wnej Małżonkom y ich Sukcessorom za złotych\n"
            "summy w Koronie idącej sto dwadzieścia złotych rachując\n"
            "monety w Koronie idącej po gr N° 30 gotowych y\n"
            "rzetelnie odliczonych z których odebraniu pomie-\n"
            "nieni przedawcy Kupców Swoich y ich Sukcesso-\n"
            "rów kwitują y wolnych czynią nic sobie Pra-\n"
            "wa ani Własności ani Sukcessorom Swoim nie\n"
            "zostawują ale na pomienionych Kupców Swoich\n"
            "y ich Sukcessorów wlewają dopuszczając im ex\n"
            "nunc realney Urzędowney Intromissyi y spokojnej\n"
            "Possessyi którego gruntu z chałupą z stodołą y\n"
            "działkami około stodoły stojącemi mocni będą za-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "112",
        "pagina": "fol. 54r",
        "data_rok": "1725",
        "osoby_i_podmioty": (
            "Szymon Wiatrek (sprzedający, z fol. 53v); "
            "Anna Troyczakówna (żona Szymona Wiatrka); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (woźny i strażnik miejski); "
            "Wojciech Wolaczek (uczciwy, mąż Teresy); "
            "Teresa Nowakówna (Wolakówna, żona Wojciecha Wolaczka); "
            "Mikołaj Nowaczek (brat Teresy); "
            "Tomasz Nowaczek (brat Teresy)"
        ),
        "kategoria": "Dokończenie rezygnacji / Kwit z działu rodzinnego Nowaczków",
        "opis_sprawy": "Dokończenie intromisji kwatery półanka na Zarzeczu z fol. 53v (obecni: Szymon Frankiewicz burmistrz, Wojciech Tokarz, Jan Grymuza i Andrzej Zdyb ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk woźny); następnie Feria 2da ante Pentecosten Proxima 1725 — bracia Mikołaj i Tomasz Nowaczkowie spłacają swą siostrę Teresę i szwagra Wojciecha Wolaczka kwotą 40 zł za ich sukcesję (ponieważ mieszkając razem pogodzić się nie mogli); kwit podpisany znakami krzyża przez Wojciecha Wolaczka i Teresę Wolakównę.",
        "kwoty_i_podatki": "40 zł polskich (spłata sukcesyjna Nowaczków dla siostry i szwagra)",
        "transkrypcja": (
            "żywać przedać dać darować y na swój pożytek obro-\n"
            "cić y ich Sukcessorów na którą Intromissyą de-\n"
            "putowani byli Sław. Szymon Frankiewicz Bur-\n"
            "mistrz Sław. Wojciech Tokarz Jan Grymuza\n"
            "Andrzej Zdyb Ławnicy Andrzej Sadowski\n"
            "Pisarz którzy według Prawa Maydeburskiego\n"
            "po trzy kroć obwoławszy przez Jana Ślosar-\n"
            "czyka Woźnego y Strażnika Miejskiego pod\n"
            "Zieloną ruzgą oddali. Co iest do Akt Niniey-\n"
            "szych zapisano.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cra-\n"
            "snicensi Feria 2da ante Pentecosten Proxima 1725.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi Wojciech\n"
            "Wolaczek y Teresa Nowakówna Małżonkowie y Mikołaj To-\n"
            "masz Nowaczkowie którzy mieszkając wedle pogodzie się nie\n"
            "mogli z Siostrą swą y Szwagrem swym. Iż pomienieni No-\n"
            "waczkowie ustępując miejsca y połowów spłacają sukcessyi\n"
            "Siostrze swojej wyżej wyrażonej za którą sukcessyą oddają\n"
            "Złotych Czterdzieści P. Wolakowi y Teresie Małżonkom z któ-\n"
            "rych odebrania kwitują y onych wyżej wyrażonych Nowa-\n"
            "czków od wszelkich pretensyj wolnymi czynią y ich Sukcesso-\n"
            "rów na co jako pisać nie umiejący kładą znak krzyża\n"
            "świętego.\n"
            "Wojciech Wolaczek +\n"
            "Teresa Wolakówna +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "113",
        "pagina": "fol. 54v",
        "data_rok": "1725",
        "osoby_i_podmioty": (
            "Troyczakowie (uczciwi, sukcesorowie ćwierci Troyczakowskiej); "
            "Chałupowska [? / Kałupowska] (ćwierć sąsiednia na Zarzeczu); "
            "Tomasz Troyczak (uczciwy, sąsiad na Zarzeczu); "
            "Stanisław Brog (uczciwy, zięć / nabywca); "
            "Marianna Troyczakówna (żona Stanisława Broga, córka)"
        ),
        "kategoria": "Rezygnacja ćwierci roli Troyczakowskiej na Zarzeczu",
        "opis_sprawy": "Feria 2da ante Festa Solennia Pentecostes Proxima 1725 — uczciwi Troyczakowie i inni sukcesorowie ćwierci roli nazwanej Troyczakowska na Zarzeczu (między miedzami ćwierci Chałupowskiej i Tomasza Troyczaka) sprzedają ją z dworu i z całym gruntem krewnym najbliższym (córce i zięciowi) uczciwym Stanisławowi Brogowi i Mariannie małżonkom za 100 zł polskich (dokończenie na fol. 55r).",
        "kwoty_i_podatki": "100 zł polskich (cena ćwierci Troyczakowskiej na Zarzeczu)",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 2da ante\n"
            "Festa Solennia Pentecostes Proxima 1725 Anno.\n"
            "Przed tymże Urzędem Oboymga Przysięgłym Kraśnickim\n"
            "Osobiście stanąwszy Uczciwi Troyczakowie y inni\n"
            "Sukcessyi ćwierci nazwanej Troyczakowska Sukcesso-\n"
            "rowie zdrowi będąc na ciele y umyśle nieprzymu-\n"
            "szeni ale jawnie jaśnie dobrowolnie zeznali y wy-\n"
            "raźliwemi słowy wyznali iż Oni Swoją własną\n"
            "ćwierć leżącą między miedzami z jednej strony ćwierci Cha-\n"
            "łupowskiej z drugiej strony Ucciwego Tomasza Troy-\n"
            "czaka na Zarzeczu leżącą przedali z dworu tę ćwierć\n"
            "za dożywotnią oprawą — tak Skarbowi tudzież y\n"
            "miastu żadnych powinności Miastu y Sukcessorom\n"
            "onymże bliskim dosyć także ćwierci należącemu\n"
            "Ucciweniu Stanisławowi Brogowi y Maryannie Mał-\n"
            "żonkom y ich Sukcessorom jako krewnym najbliż-\n"
            "szym to córce ich wyżej wyrażonej przedali za\n"
            "summę złotych Polskich in currenti moneta\n"
            "rachując w każdy złoty po gr N° 30 za sto złp.\n"
            "Aż pomienieni przedawcy Kupców swych y ich\n"
            "Sukcessorów kwitują y wolnych czynią nic so-\n"
            "bie prawa ani własności ani Sukcessorom\n"
            "swoim nie zostawują ale na pomienionych Kupców\n"
            "swoich y ich Sukcessorów wlewają dopuszczając im\n"
            "ex nunc realnej Intromissyi Urzędowney y spol-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "114",
        "pagina": "fol. 55r",
        "data_rok": "1725",
        "osoby_i_podmioty": (
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Mikołaj Okoń (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Łukasz Wójcik (uczciwy, sąsiad); "
            "Józef Jarczyk (uczciwy, sąsiad); "
            "Jan Ślosarczyk (woźny miejski); "
            "Adam Słownik (uczciwy, sprzedający); "
            "Jadwiga Czyżówna (żona Adama Słownika); "
            "Bartosz Piecyk (sąsiad na Zarzeczu); "
            "Sebastian Kilian (sąsiad na Zarzeczu); "
            "Wojciech Wolak (uczciwy, nabywca); "
            "Teresa Nowakówna (żona Wojciecha Wolaka)"
        ),
        "kategoria": "Dokończenie rezygnacji / Rezygnacja trzeciej części półanka na Zarzeczu",
        "opis_sprawy": "Dokończenie intromisji ćwierci Troyczakowskiej z fol. 54v (obecni: Szymon Frankiewicz, Mikołaj Okoń, Jan Grymuza, Andrzej Sadowski pisarz oraz zaproszeni sąsiedzi Łukasz Wójcik i Józef Jarczyk, woźny Jan Ślosarczyk); następnie Feria Sexta ante Festum SSS. Trinitatis Proxa 1725 — uczciwy Adam Słownik i Jadwiga Czyżówna małżonkowie sprzedają swą trzecią część półanka na Zarzeczu nazwaną Słownikowska (między Bartoszem Piecykiem a Sebastianem Kilianem) wraz z chałupą i stodołą uczciwemu Wojciechowi Wolakowi i Teresie Nowakównie za 50 zł (dokończenie na fol. 55v).",
        "kwoty_i_podatki": "50 zł w monecie bieżącej (cena części półanka Słownikowskiej z chałupą i stodołą)",
        "transkrypcja": (
            "nej Possessyi którego Gruntu aż do rzeki na-\n"
            "leżącej mocni będą zażywać dać darować y\n"
            "na swój pożytek obrócić y ich Sukcessorów\n"
            "na którą Intromissyą deputowani byli z Urzędu Oboy-\n"
            "nego Sław. Szymon Frankiewicz Sławetni\n"
            "Mikołaj Okoń Jan Grymuza Ławnicy Andrzej\n"
            "Sadowski Pisarz zaproszonych sąsiadów Ucci-\n"
            "wi Łukasz Wójcik Józef Jarczyk przed\n"
            "miejscem którzy według Prawa Maydeburskiego\n"
            "po trzy kroć obwoławszy przez Jana Ślosarczy-\n"
            "ka pod Zieloną ruzgą oddali. Quod Actis\n"
            "Praesentibus Connotatum et Extraditum.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cra-\n"
            "snicensi Feria Sexta ante Festum SSS. Trinitatis Proxa\n"
            "1725 Anno.\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi Woytowskiemi\n"
            "y Ławniczemi Przysięgłemi Kraśnickiemi Osobiście stanąwszy\n"
            "Ucciwy Adam Słownik y Jadwiga Czyżówna Małżonkowie zdrowi bę-\n"
            "dąc na Ciele y Umyśle nieprzymuszeni ani żadnym błę-\n"
            "dem uwiedzeni ale jawnie jaśnie y dobrowolnie zeznali iż\n"
            "Oni Swą własną trzecią część Półanka leżącą na Zarzeczu\n"
            "nazwaną Słownikowską między miedzami z jednej Bartosza\n"
            "Piecyka z drugiej strony Sebastiana Kiliana przedali dali da-\n"
            "rowali wiecznemi czasy nic sobie Prawa niezostawując ale\n"
            "na niżej pomienionych kupców swych wlewają Ucciwe-\n"
            "mu Wojciechowi Wolakowi y Teresie Nowakównie Małżonkom y\n"
            "ich Sukcessorom do którego z Chałupą z Stodołą\n"
            "przedali za Summę Złotych Pięćdziesiąt w Monecie w"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "115",
        "pagina": "fol. 55v",
        "data_rok": "1726",
        "osoby_i_podmioty": (
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jakub Zysko (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (strażnik miejski); "
            "Kacper Frankiewicz (Kasper Frankiewicz, sławetny wójt kraśnicki, sprzedający); "
            "Ewa Nowacka (żona Kacpra Frankiewicza); "
            "Andrzej Zdyb (sławetny, nabywca); "
            "Regina Burzynczonka (żona Andrzeja Zdyba); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Mikołaj Okoń (sławetny, ławnik)"
        ),
        "kategoria": "Dokończenie rezygnacji / Rezygnacja ogrodu Piotrowczykowskiego",
        "opis_sprawy": "Dokończenie intromisji części półanka na Zarzeczu z fol. 55r (obecni: Wojciech Tokarz, Jakub Zysko, Jan Grymuza ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk strażnik miejski); następnie Die Quinta post Festa Solennia Resurrectionis Christi Proxa 1726 — sławetny Pan Kacper Frankiewicz wójt kraśnicki i Ewa Nowacka małżonkowie sprzedają swój własny ogród leżący wedle łąki klasztornej na błoniu nazwany Piotrowczykowski sławetnemu Andrzejowi Zdybiowi i Reginie Burzynczonce małżonkom za 80 zł polskich (obecni: Szymon Frankiewicz, Adam Wilczyński, Wawrzyniec Pilaszkiewicz burmistrzowie, Wojciech Tokarz, Jakub Zysko, Mikołaj Okoń ławnicy, Andrzej Sadowski pisarz).",
        "kwoty_i_podatki": "80 zł w monecie bieżącej (cena ogrodu Piotrowczykowskiego)",
        "transkrypcja": (
            "Koronie idącej w każdy złoty rachując po gr N° 30. Na którą In-\n"
            "tromissyą deputowani byli z Urzędu Sławetni Wojciech Tokarz\n"
            "Jakub Zysko Jan Grymuza Ławnicy Andrzej Sa-\n"
            "dowski Pisarz którzy według Prawa Maydeburskiego po trzy\n"
            "kroć obwoławszy przez Jana Ślosarczyka Strażnika Miey-\n"
            "skiego pod Zieloną ruzgą oddali Quod Actis Praesentibus\n"
            "Connotatum.\n"
            "Actum Coram Officio Composito Die Quinta post\n"
            "Festa Solennia Resurrectionis Christi Proxa 1726 Anno.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Pan\n"
            "Kasper Frankiewicz Wójt na ten czas Kraśnicki y Ewa Nowacka\n"
            "Małżonkowie zdrowi będąc na Ciele y Umyśle ani żadnym błędem\n"
            "uwiedzeni ale jawnie jaśnie y dobrowolnie zeznali y wyraźliwemi\n"
            "słowy wyznali iż Oni swój własny Ogród przedali Sławetnemu\n"
            "Andrzejowi Zdybiowi y Reginie Burzynczonce Małżonkom y ich Suk-\n"
            "cessorom leżący wedle łąki klasztornej na błoniu nazwany Piotrowczy-\n"
            "kowski za Summę Złotych Omdziesiąt monety w Koronie idącej\n"
            "w złoty każdy rachując po gr trzydzieści dali darowali y wiecznemi\n"
            "czasy przedali nic sobie własności ani prawa niezostawując ale\n"
            "na pomienionych kupców swych wlewają y na ich Sukcessorów\n"
            "na którą Intromissyą byli Sławetni Panowie Szymon Frankiewicz\n"
            "Adam Wilczyński Wawrzyniec Pilaszkiewicz Burmistrzowie\n"
            "Sław. Wojciech Tokarz Jakub Zysko Mikołaj Okoń Ła-\n"
            "wnicy Andrzej Sadowski Pisarz którzy według Prawa May-\n"
            "deburskiego po trzy kroć obwoławszy przez Jana Ślosar-\n"
            "czyka Strażnika Miejskiego pod Zieloną ruzgą oddali.\n"
            "Co iest do Akt Ninieyszych Zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "116",
        "pagina": "fol. 56r",
        "data_rok": "1726",
        "osoby_i_podmioty": (
            "Mateusz Kielacz (uczciwy, sprzedający z sukcesorami); "
            "Błażej Mielcarz (uczciwy, nabywca); "
            "Katarzyna Łaździkówna (żona Błażeja Mielcarza); "
            "Stanisław Kubiśn (sąsiad na Górach); "
            "Matyjasz Wolak (sąsiad na Górach); "
            "Jan Mrozowicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jakub Zysko (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja niwki z chałupą i stodołą na Górach",
        "opis_sprawy": "Feria Secunda post Festum Visitationis Beatissimae B.M.V. Prox. 1726 — uczciwy Mateusz Kielacz ze swymi sukcesorami sprzedaje swój grunt (niwkę z chałupą i stodołą na Przedmieściu Górach między miedzami Stanisława Kubiśna a Matyjasza Wolaka) uczciwym Błażejowi Mielcarzowi i Katarzynie Łaździkównie małżonkom za 120 zł polskich (obecni: Jan Mrozowicz i Adam Wilczyński burmistrzowie, Wojciech Tokarz i Jakub Zysko ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk sługa miejski).",
        "kwoty_i_podatki": "120 zł polskich (cena niwki z chałupą i stodołą na Górach)",
        "transkrypcja": (
            "Actum Coram Officio Composito Crasnicensi\n"
            "Feria Secunda post Festum Visitationis Beatissimae\n"
            "B.M.V. Prox. 1726 Anno.\n"
            "Przed tymże Urzędem Oboymga Przysięgłym Kraśnickim osobiście sta-\n"
            "nąwszy Ucciwy Matyasz Kielacz z swemi Sukcessorami\n"
            "zdrowi będąc na ciele y umyśle nieprzymuszeni ani\n"
            "żadnym błędem uwiedzeni ale jawnie jaśnie y\n"
            "dobrowolnie zeznali iż Oni swój Grunt to iest Ni-\n"
            "wkę z Chałupą y z Stodołą długo ciągnącą się przedali\n"
            "Ucciwemu Błażejowi Mielcarzowi y Katarzynie Łaździk-\n"
            "ównie Małżonkom który to Grunt onym z natural-\n"
            "nym sposobem należący leżący na Przedmieściu Górach\n"
            "między miedzami z jednej strony Stanisława Kubiśna\n"
            "z drugiej strony Matyjasza Wolaka. Za Summę\n"
            "Złotych N° 120 należycie y rzetelnie odliczonych\n"
            "Złotych sto dwadzieścia złotych wyżej pomienieni\n"
            "przedawcy Kupców swych z Odebrania kwitują y ich\n"
            "Sukcessorów nic sobie Prawa ani Własności nie\n"
            "zostawując ani swym Sukcessorom ale na pomie-\n"
            "nionych Kupców swych swych wlewają dopuszczając\n"
            "im ex nunc Realney Urzędowney Intromissyi której\n"
            "będą na tej Intromissyi to iest Sławetni Mrozowic A-\n"
            "dam Wilczyński Burmistrz Wojciech Tokarz Jakub Zy-\n"
            "sko Ławnicy Andrzej Sadowski Pisarz swo-\n"
            "imiński. Ci według Prawa Maydeburskiego po trzy\n"
            "kroć obwoławszy przez Jana Ślosarczyka słu-\n"
            "żącego Miejskiego pod Zieloną ruzgą oddali Co iest\n"
            "do Akt Ninieyszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "117",
        "pagina": "fol. 56v",
        "data_rok": "1727",
        "osoby_i_podmioty": (
            "Jakub Wirkowski (uczciwy, sprzedający); "
            "Katarzyna Wirkowska (żona Jakuba Wirkowskiego); "
            "Mateusz Borusia (małżonek z Ruchynina, sprzedający); "
            "Katarzyna Mazurówna (żona Mateusza Borusi); "
            "Sebastian Studziszek (nieboszczyk, zastawca niwki); "
            "Marcin Stachowicz (uczciwy, nabywca); "
            "Ewa Kiliańska (żona Marcina Stachowicza); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, sługa i woźny miejski)"
        ),
        "kategoria": "Odkupna rezygnacja niwki po Sebastianie Studziszku",
        "opis_sprawy": "Feria 4ta post Festum Sancti Francisci Confessoris 1727 — uczciwy Jakub Wirkowski z żoną Katarzyną oraz Mateusz Borusia z Katarzyną Mazurówną sprzedają odkupnym sposobem niwkę (którą trzymali w zastawie alias w kupnie od nieboszczyka Sebastiana Studziszka) uczciwemu Marcinowi Stachowiczowi i Ewie Kiliańskiej [? Filiańskiej] małżonkom za 70 zł polskich (obecni: Szymon Frankiewicz i Wawrzyniec Pilaszkiewicz burmistrzowie, Andrzej Zdyb i Jan Grymuza ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk woźny miejski).",
        "kwoty_i_podatki": "70 zł polskich (cena odkupna niwki)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabi-\n"
            "nali Jurato Crasnicensi Feria 4ta post Fe-\n"
            "stum Sancti Francisci Confessoris 1727\n"
            "Ano.\n"
            "Przed tymże Urzędem Wójtowskim y Ł.P.K. personaliter stanąwszy\n"
            "Ucciwy Jakub Wirkowski y Katarzyna Małżonkowie a pierwszy\n"
            "Mateusz Borusia Małżonka dogonca z Ruchy-\n"
            "nina Mazurówna Ciż pomienieni Małżonkowie zdrowi będący\n"
            "na Ciele y Umyśle nieprzymuszeni ani żadnym błędem uwie-\n"
            "dzeni ale jawnie jaśnie y dobrowolnie zeznali y wyraźliwemi\n"
            "słowy wyznali iż Oni Swą Niwkę którą trzymali w zastawie\n"
            "alias w kupnie od Nieboszczyka Sebestyana Studziszka tęż Niwkę\n"
            "przedali Odkupnym sposobem Ucciwemu Marcinowi Stachowi-\n"
            "czowi y Ewie Kiliańskiej Małżonkom y ich Sukcessorom za\n"
            "Summę Polskich w Koronie idącej złotych Siedmdziesiąt\n"
            "rachując każdy złoty po gr 30 gotowych y rzetelnie odliczo-\n"
            "nych pieniędzy z których Odebrania Wyżej pomienieni prze-\n"
            "dawce Kupców swych y ich Sukcessorów wiecznemi czasy kwi-\n"
            "tują y Wolnych czynią nic sobie Prawa ani Własności y\n"
            "Sukcessorom swoim niezostawują ale na Kupców swoich\n"
            "y ich Sukcessorów wlewają dopuszczając Im pomienionym\n"
            "Kupcom y ich Sukcessorom Realney Urzędowney In-\n"
            "tromissyi y spokojney Possessyi na której Intromissyi byli\n"
            "Sławetni Panowie z Urzędu deputowani Szymon Fran-\n"
            "kiewicz Wawrzyniec Pilaszkiewicz B. Kra. Andrzej\n"
            "Zdyb Jan Grymuza Ławnicy Andrzej Sadowski\n"
            "P.P.K. którzy według Prawa Maydeburskiego po trzy\n"
            "kroć obwoławszy przez Opatrznego Jana Ślosarczyka\n"
            "Sługę y Woźnego Miejskiego pod Zieloną ruzgą oddali. Co\n"
            "iest do Akt Ninieyszych zapisano y wydano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "118",
        "pagina": "fol. 57r",
        "data_rok": "1727",
        "osoby_i_podmioty": (
            "Wawrzyniec Burzyński (uczciwy, sprzedający); "
            "Teresa Burzyńska (żona Wawrzyńca Burzyńskiego); "
            "Szymon Dudek (uczciwy, nabywca); "
            "Zofia Laskoszówna (żona Szymona Dudka); "
            "Adam Potokowicz (sławetny, deputat Trybunału Zamojskiego); "
            "Michał Żminda (sławetny, ławnik); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (opatrzny, woźny miejski)"
        ),
        "kategoria": "Rezygnacja chałupy przy baszcie Babie",
        "opis_sprawy": "Feria Sexta post Festum Sancti Martini Episcopi 1727 — uczciwy Wawrzyniec Burzyński i Teresa małżonkowie sprzedają swą własną chałupę leżącą przy baszcie nazwanej Babie uczciwemu Szymonowi Dudkowi i Zofii Laskoszównie małżonkom za 78 zł polskich (obecni: Adam Potokowicz deputat Trybunału Zamojskiego, Michał Żminda, Andrzej Zdyb i Jan Grymuza ławnicy, Andrzej Sadowski pisarz, Jan Ślosarczyk woźny miejski).",
        "kwoty_i_podatki": "78 zł polskich (cena chałupy przy baszcie Babie)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali\n"
            "Jurato Crasnicensi Feria Sexta post Festum\n"
            "Sancti Martini Episcopi 1727 Ano.\n"
            "Przed tymże Urzędem y Ławnikami Przysięgłemi Kraśnickiemi\n"
            "personaliter stanąwszy Ucciwy Wawrzyniec Burzyński y Teresa\n"
            "Małżonkowie zdrowi będąc na Ciele y Umyśle nieprzymuszeni\n"
            "ani żadnym błędem uwiedzeni ale jawnie jaśnie y dobrowolnie\n"
            "zeznali y wyraźliwemi słowy wyznali iż Oni swą własną\n"
            "Chałupę leżącą przy Baszcie nazwanej Babie przedali\n"
            "Ucciwemu Szymonowi Dudkowi y Zofii Laskoszównie\n"
            "Małżonkom y ich Sukcessorom za Summę złotych Siedm-\n"
            "dziesiąt y Ośm monety y liczby w Koronie idącej w każdy\n"
            "złoty rachując po gr N° 30 gotowych y rzetelnie odliczo-\n"
            "nych pieniędzy z których Odebrania pieniędzy pomienio-\n"
            "ni przedawcy Wawrzyniec y Teresa Małżonkowie pomie-\n"
            "nionych Szymona y Zofię Małżonków Kupców Swych y\n"
            "ich Sukcessorów wiecznemi czasy kwitują y Wolnych\n"
            "czynią nic sobie Prawa ani Własności y Sukcessorom swo-\n"
            "im nie zostawują ale na Kupców swoich y ich Sukcessorów\n"
            "wlewają dopuszczając onym realney Urzędowney Intromissyi\n"
            "y spokojnej Possessyi na której Intromissyi byli z Urzędu de-\n"
            "putowani Sławetni Panowie Adam Potokowicz Deputat\n"
            "Trybunału Zamojskiego Michał Żminda Andrzej Zdyb\n"
            "Jan Grymuza Ławnicy Andrzej Sadowski Pisarz PK\n"
            "którzy według Prawa Maydeburskiego po trzy kroć ob-\n"
            "woławszy przez Opatrznego Jana Ślosarczyka Woźnego Miey-\n"
            "skiego pod Zieloną ruzgą oddali Co iest do Akt Niniey-\n"
            "szych zapisano y wydano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "119",
        "pagina": "fol. 57v",
        "data_rok": "1727",
        "osoby_i_podmioty": (
            "Jan Barankowicz (sławetny, brat rodzony, sprzedający); "
            "Kazimierz Barankowicz (sławetny, brat rodzony, sprzedający); "
            "Anna Łysa (żona Jana Barankowicza); "
            "Agnieszka Ożarówna (żona Kazimierza Barankowicza); "
            "Grymuziowska (niwka sąsiednia); "
            "Frankowska (niwka sąsiednia); "
            "Benedykt Strzałkowski (uczciwy, nabywca); "
            "Marianna Janczarkówna alias Bodnicka (żona Benedykta Strzałkowskiego); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Jan Grymuza (sławetny, ławnik); "
            "Jan Potokowicz (sławetny, cechmistrz cechu szewskiego); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja niwki Stawki przy gościńcu sandomierskim",
        "opis_sprawy": "Feria 6ta post Festum Sancti Martini Episcopi proxima Anno 1727 — bracia rodzeni Jan i Kazimierz Barankowiczowie z żonami Anną Łysą i Agnieszką Ożarówną sprzedają niwkę roli po rodzicach nazwaną Stawka (między niwką Grymuziowską a Frankowską, od rowu i gościńca sandomierskiego do Polanka i granicy suchyńskiej) uczciwemu Benedyktowi Strzałkowskiemu i Maryannie z domu Janczarkównie alias Bodnickiej małżonkom za 70 zł polskich (obecni: Wawrzyniec Pilaszkiewicz i Szymon Frankiewicz burmistrzowie, Jan Grymuza ławnik, Jan Potokowicz cechmistrz cechu szewskiego, Andrzej Sadowski pisarz).",
        "kwoty_i_podatki": "70 zł polskich (cena niwki Stawki)",
        "transkrypcja": (
            "Actum Coram Officio Composito Crasnicensi Feria 6ta post\n"
            "Festum Sancti Martini Episcopi proxima Anno 1727.\n"
            "Przed tymże Urzędem Przysięgłym obojga Kraśnickim y Aktami niniej-\n"
            "szymi Kraśnickimi personaliter stanąwszy Sławetni Jan y Kazimierz\n"
            "Barankowicowie bracia rodzeni y z Małżonkami swemi Anną Łysą y\n"
            "Agnieszką Ożarówną będący wszyscy zdrowi na ciele y umyśle nieprzy-\n"
            "muszeni ani żadnym błędem uwiedzeni ale jawnie jaśnie dobrowolnie\n"
            "Małżonkowie sami przez się Małżonki zaś z przytomnością Małżonków swoich\n"
            "obojga zeznali y wyraźliwemi słowy wyznali iż Oni niwkę roli antykwarno\n"
            "nazwaną Stawka nikomu niezawiedzioną ani żadnym długiem o-\n"
            "nerowaną onym po rodzicach ich należącą ta niwka leżąca między mie-\n"
            "dzami z jednej między niwką Grymuziowską z drugiej między niwką\n"
            "Frankowską poczynającą się od rowu y gościńca Sandomierskiego a koń-\n"
            "czącą się do Polanka y Granicy Suchyńskiej tę niwkę przedali dali daro-\n"
            "wali Ucciwym Benedyktowi Strzałkowskiemu y Maryannie z domu Jan-\n"
            "czarkównie alias Budnickiej Małżonkom y ich Sukcessorom za Summę Zło\n"
            "Polskich Siedmdziesiąt gotowych y rzetelnie odliczonych pieniędzy w ka-\n"
            "żdy złoty rachując po gr 30 z których odebrania pieniędzy pomienieni\n"
            "przedawcy Kupców Swoich y ich Sukcessorów wiecznemi czasy kwitu-\n"
            "ją y wolnych czynią nic sobie Prawa ani Sukcessorom Swoim niezostawu-\n"
            "jąc na Benedykta y Maryannę Strzałkowskich y ich Sukcessorów wlewa-\n"
            "ją dopuszczając onym realnej Urzędownej Intromissyi y spokojnej Posse-\n"
            "ssyi na którą to Intromissyą kondescendowali Sławetni Panowie Wawrzy-\n"
            "niec Pilaszkiewicz Szymon Frankiewicz Burmistrzowie Kraśniccy Jan\n"
            "Grymuza Ławnik Jan Potokowicz Cechmistrz Cechu Szewskiego An-\n"
            "drzej Sadowski Pisarz P.K. którzy zeszłszy do tejże pomienionej\n"
            "niwki po trzy kroć według Prawa Maydeburskiego przez Jana\n"
            "Ślosarczyka Sługę Miejskiego obwoławszy pod Zieloną ruzgą odda-\n"
            "li co iest do Akt niniejszych przyjęto y zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "120",
        "pagina": "fol. 58r",
        "data_rok": "1727",
        "osoby_i_podmioty": (
            "Jakub Wrótkowski (uczciwy, sprzedający); "
            "Katarzyna Boroniowa (żona Jakuba Wrótkowskiego, 1. voto Boroniowa); "
            "Bartłomiej Mendal (uczciwy, sąsiad na Piasku); "
            "Andrzej Tokarz (uczciwy, sąsiad na Piasku); "
            "Andrzej Petka (uczciwy, młynarz grobelny, nabywca); "
            "Łucja Tokarzówna (żona Andrzeja Petki); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Jakub Zysko (sławetny, ławnik); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja ćwierci roli Boroniowskiej na Piasku",
        "opis_sprawy": "Feria 2da ante Festum Sancti Thomae Apostoli Proxima 1727 — uczciwi Jakub Wrótkowski i Katarzyna 1. voto Boroniowa małżonkowie sprzedają własną ćwierć roli nazwaną Boroniowska na Piasku (między Bartłomiejem Mendalem a Andrzejem Tokarzem, z łąką od granicy suchyńskiej do popkowskiej) uczciwym Andrzejowi Petce młynarzowi grobelnemu i Łucji Tokarzównie małżonkom za 70 zł polskich (obecni: Szymon Frankiewicz i Wawrzyniec Pilaszkiewicz burmistrzowie, Wojciech Tokarz i Jakub Zysko ławnicy, Andrzej Sadowski pisarz).",
        "kwoty_i_podatki": "70 zł polskich (cena ćwierci Boroniowskiej na Piasku)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Ju-\n"
            "rato Crasnicensi Feria 2da ante Festum Sancti Tho-\n"
            "mae Apostoli Proxima 1727 Ano.\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi W.Ł.P.K. persona-\n"
            "liter stanąwszy Ucciwy Jakub Wrótkowski y Katarzyna pierwszego\n"
            "Małżeństwa Boroniowa Małżonkowie zdrowi będąc na ciele y Umy-\n"
            "śle nieprzymuszeni ani żadnym błędem uwiedzeni ale jawnie\n"
            "jaśnie y dobrowolnie Małżonek sam przez się Małżonka zaś\n"
            "z przytomnością Małżonka Swego jako Opiekuna dożywotniego Oboie\n"
            "zeznali y wyraźliwemi słowy wyznali iż Oni Swą Własną Ćwierć\n"
            "Roli nazwaną Boroniowską na Piasku leżącą między miedzami\n"
            "z jednej strony Ucciwego Bartłomieja Mendala z drugiej Ucciwego\n"
            "Andrzeja Tokarza ciągnącą się z łąką od Granicy Suchyńskiej\n"
            "do granicy Popkowskiej przedali dali Ucciwemu Andrzejowi Petce\n"
            "Młynarzowi Grobelnemu y Łucji Tokarzównie Małżonkom\n"
            "y ich Sukcessorom za Summę złotych Polskich Siedmdziesiąt\n"
            "monety y liczby w Koronie idącej w każdy złoty rachując po gr 30\n"
            "gotowych y rzetelnie odliczonych pieniędzy z których Odebranych\n"
            "pieniędzy pomienieni przedawcy Jakub y Katarzyna Małżonkowie\n"
            "pomienionych Kupców Andrzeja y Łucyą Małżonków y ich\n"
            "Sukcessorów wiecznemi czasy kwitują y wolnych czynią nic\n"
            "sobie Prawa ani Własności y Sukcessorom swoim niezostawują\n"
            "ale na Kupców swoich y ich Sukcessorów wlewają dopuszczając\n"
            "Onym realney Urzędowney Intromissyi y spokojney Possessyi na któ-\n"
            "rą Intromissyą byli deputowani z Urzędu Sławetni Panowie\n"
            "Szymon Frankiewicz Wawrzyniec Pilaszkiewicz Burmistrzowie Kra-\n"
            "śniccy Wojciech Tokarz Jakub Zysko Ławnicy Andrzej Sadowski Pisarz\n"
            "PK którzy zeszłszy do pomienioney Cw. Roli przez Jana Ślosarczy-\n"
            "ka Sługę Miejskiego po trzy kroć obwoławszy Według Prawa\n"
            "Maydeburskiego pod Zieloną ruzgą oddali Co iest do Akt Ni-\n"
            "nieyszych Zapisano y Wydano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "121",
        "pagina": "fol. 58v",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Tomasz Iżewski (uczciwy, sprzedający); "
            "Agnieszka Dudkówna (żona Tomasza Iżewskiego); "
            "Marcin Ryka [? / Rych] (uczciwy, sąsiad na Podlesiu); "
            "Andrzej Sadowski (nieboszczyk, sąsiad); "
            "Jan Potokowicz (uczciwy, nabywca); "
            "Jadwiga Giżyńczonka (żona Jana Potokowicza); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Wojciech Tokarz (sławetny, ławnik); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Jan Chrzanowski (sławetny, pisarz); "
            "Jan Ślosarczyk (woźny miejski)"
        ),
        "kategoria": "Rezygnacja połowy niwki Foxowskiej na Podlesiu",
        "opis_sprawy": "Feria 2da post Dominicam Judica proxa 1728 — uczciwy Tomasz Iżewski i Agnieszka Dudkówna małżonkowie sprzedają połowę niwki (dawniej Kowalska, teraz Foxowska) na Podlesiu między miedzami Marcina Ryki [?] i nieboszczyka Andrzeja Sadowskiego (druga połowa Tomasza Iżewskiego) uczciwym Janowi Potokowiczowi i Jadwidze Giżyńczonce małżonkom za 100 zł polskich (obecni: Wawrzyniec Pilaszkiewicz burmistrz, Wojciech Tokarz i Andrzej Zdyb ławnicy, Jan Chrzanowski pisarz, Jan Ślosarczyk woźny).",
        "kwoty_i_podatki": "100 zł polskich (cena połowy niwki Foxowskiej)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Cras.\n"
            "Feria 2da post Dominicam Judica proxa 1728 Ano.\n"
            "Przed tymże Urzędem y Aktami niniejszymi W.Ł.P.K. personali-\n"
            "ter stanąwszy Ucciwy Tomasz Iżewski y Agnieszka Dudkówna małżon-\n"
            "kowie zdrowi będąc na ciele y umyśle nieprzymuszeni ani żadnym błędem u-\n"
            "wiedzeni ale jawnie jaśnie dobrowolnie małżonek sam przez się mał-\n"
            "żonka zaś z przytomnością małżonka swego jako opiekuna dożywotniego\n"
            "oboje zeznali y wyraźliwemi słowy wyznali iż oni połowę niwki alias oka\n"
            "kowie własny onym naturalnym sposobem po rodzicach ich należącej ta\n"
            "niwka antiquitas iest nazwana Kowalska a teraz Foxowska leżąca\n"
            "na Podlesiu między miedzami z jednej uczciwego Marcina Ryki z drugiej\n"
            "nieboszczyka Andrzeja Sadowskiego a druga Tomasza Iżewskiego tę\n"
            "niwkę pomieniony Tomasz Iżewski y z małżonką swoją przedali dali\n"
            "darowali Ucciwym Janowi Potokowiczowi y Jadwidze Giżyńczonce mał-\n"
            "żonkom y ich Sukcessorom za Summę złotych Polskich sto monety y li-\n"
            "czby w Koronie idącej w każdy złoty rachując po gr 30 nic sobie prawa ani\n"
            "własności do pomienionej niwki niezostawują ale na pomienionych kupców\n"
            "swoich y ich Sukcessorów pomienieni przedawcy wlewają której to niwki wol-\n"
            "no będzie pomienionym kupcom przedać dać darować y na swój pożytek\n"
            "jaki będą najlepiej rozumieli obrócić pomieniony Tomasz Iżewski\n"
            "przedawca dopuszcza kupcom swoim ex nunc realnej Urzędownej\n"
            "Intromissyi y spokojnej possessyi na którą to Intromissyą deputowani\n"
            "byli Sławetni Panowie Wawrzyniec Pilaszkiewicz Burmistrz\n"
            "Wojciech Tokarz Andrzej Zdyb Ławnicy przysięgli Kraśniccy y\n"
            "Jan Chrzanowski Pisarz P.K. którzy zeszłszy do pomienionej niw-\n"
            "ki według prawa Maydeburskiego po trzy kroć przez Jana Ślosarczyka\n"
            "obwoławszy pod zieloną ruzgą oddali co iest do Akt niniejszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "122",
        "pagina": "fol. 59r",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Kacper Antoni Frankiewicz (Gaspar Antonius Frankiewicz, sławetny, wójt); "
            "Wawrzyniec Pilaszkiewicz (Laurentius Pilaszkowic, konsul i cechmistrz kuśnierski); "
            "Adam Potokowicz (sławetny, konsul); "
            "Adam Wilczyński (sławetny, konsul); "
            "Matyjasz Rozyński (Mathias Rozyński, sławetny, konsul); "
            "Wojciech Tokarz (Albertus Tokarz, ławnik); "
            "Jakub Zysko (ławnik); "
            "Jan Grymuza (ławnik); "
            "Mikołaj Okoń (ławnik); "
            "Andrzej Zdybiowicz (Andrzej Zdyb, ławnik); "
            "Jan Potokowicz (Joannes Potokowic, obywatel, cechmistrz szewski); "
            "Szymon Frankiewicz (cechmistrz krawiecki); "
            "Marcin Marczewicz (cechmistrz kowalski); "
            "Jan Nowel (cechmistrz tkacki); "
            "Jan Czelej (wójt na Przedmieściu Piasku); "
            "Stanisław Decyk (wójt na Zarzeczu); "
            "Szymon Trzaskawka (wójt na Górach i Podlesiu)"
        ),
        "kategoria": "Elekcja uroczysta magistratu, cechmistrzów i wójtów",
        "opis_sprawy": "Electio Solennis et Laudabilis, Feria Tertia post Dominicam Judica proxima A° 1728 — wykaz wybranego magistratu kraśnickiego: wójt Kacper Antoni Frankiewicz, konsulowie (Wawrzyniec Pilaszkiewicz, Adam Potokowicz, Adam Wilczyński, Matyjasz Rozyński), ławnicy (Wojciech Tokarz, Jakub Zysko, Jan Grymuza, Mikołaj Okoń, Andrzej Zdybiowicz), cechmistrzowie (kuśnierzy Wawrzyniec Pilaszkiewicz, szewców Jan Potokowicz, krawców Szymon Frankiewicz, kowali Marcin Marczewicz, tkaczy Jan Nowel) oraz wójtowie przedmiejscy (Piasek: Jan Czelej potwierdzony, Zarzecze: Stanisław Decyk, Góry i Podlesie: Szymon Trzaskawka).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Electio Solennis et Laudabilis\n"
            "Coram Actis et Officio Composito Jurato\n"
            "Crasnicensi Feria Tertia post Dominicam Ju-\n"
            "dica proxima A° 1728.\n"
            "Praesentibus Famatis Gasparo Antonio Frankiewicz\n"
            "Advocato Jurato Crasnicensi, Laurentio Pilaskowic,\n"
            "Adamo Potokowicz, Adamo Wilczyński, Ma-\n"
            "thia Rozyński Consulibus Crasnicensibus, Alberto\n"
            "Tokarz, Jakobo Zysko, Joanne Grymuza, Nico-\n"
            "lao Okoń, Andrea Zdybiowicz Scabinis.\n"
            "Archimagistri seu Cechmagistri:\n"
            "Pellionum Famatus Laurentius Pilaskowic Consul.\n"
            "Sutorum Famatus Joannes Potokowic Civis.\n"
            "Sartorum Famatus Simon Frankowicz.\n"
            "Fabrorum Famatus Martinus Marczewicz.\n"
            "Textorum Famatus Joannes Nowel.\n"
            "Wójtowie Przedmiejscy:\n"
            "Na Przedmieściu Piasku Jan Czelej potwierdzony.\n"
            "Na Zarzeczu Stanisław Decyk.\n"
            "Na Górach y na Podlesiu Szymon Trzaskawka."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "123",
        "pagina": "fol. 59v",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Andrzej Sadowski (sławetny, sprzedający); "
            "Helena Frankiewiczówna (żona Andrzeja Sadowskiego); "
            "Stanisław Frankiewicz (nieboszczyk, ojciec Heleny); "
            "Anna Frankiewiczowa (nieboszczka, matka Heleny); "
            "Tomasz Iżewski (uczciwy, brat rodzony / sąsiad); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz i sąsiad); "
            "Jan Potokowicz (sławetny, nabywca); "
            "Jadwiga Giżyńka (żona Jana Potokowicza); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Jan Chrzanowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski)"
        ),
        "kategoria": "Rezygnacja ósmej części niwki Foxowskiej na Podlesiu",
        "opis_sprawy": "Feria 6ta ante Dominicam Palmarum proxima Anno 1728 — sławetny Andrzej Sadowski i Helena z domu Frankiewiczówna małżonkowie sprzedają ósmą część niwki własnej po rodzicach Stanisławie i Annie Frankiewiczach (zwanej antiquitas Kowalska, teraz Foxowska na Przedmieściu Podlesiu, między Tomaszem Iżewskim a Wawrzyńcem Pilaszkiewiczem, od gościńca sandomierskiego do ścieżki) sławetnemu Janowi Potokowiczowi i Jadwidze Giżyńce małżonkom za 20 zł polskich (obecni: Wawrzyniec Pilaszkiewicz i Adam Wilczyński burmistrzowie, Andrzej Zdyb ławnik, Jan Chrzanowski pisarz, Jan Ślosarczyk sługa miejski).",
        "kwoty_i_podatki": "20 zł polskich (cena ósmej części niwki Foxowskiej)",
        "transkrypcja": (
            "Actum Coram Officio Composito Crasnicensi Feria 6ta ante Dominicam\n"
            "Palmarum proxima Anno 1728uo.\n"
            "Przed tymże Urzędem y Aktami niniejszymi Kraśnickimi personaliter\n"
            "stanąwszy Sławetny Andrzej Sadowski y Helena z domu Frankiewiczówna\n"
            "małżonkowie zdrowi będąc na ciele y umyśle nieprzymuszeni ani żadnym\n"
            "błędem uwiedzeni ale jawnie jaśnie małżonek sam przez się małżonka zaś\n"
            "z przytomnością małżonka swego jako opiekuna dożywotniego oboje jednocze-\n"
            "snymi głosy zeznali y wyraźliwemi słowy wyznali iż ósmą część\n"
            "niwki swojej własnej nikomu niezawiedzionej ani żadnym długiem onerowanej\n"
            "onym naturalnym sposobem po rodzicach ich nieboszczykach Stanisławie\n"
            "y Annie Frankiewiczach małżonkach należącą ta niwka nazwana antiquitas Ko-\n"
            "walska a teraz Foxowska leżąca na Przedmieściu Podlesiu między miedzami\n"
            "z jednej podług niwki uczciwego Tomasza Iżewskiego brata rodzonego z drugiej\n"
            "z między Sławetnego Wawrzyńca Pilaszkiewicza Burmistrza na ten czas Kraśnickiego\n"
            "poczynającej się od gościńca Sandomierskiego a kończącej się do ścieżki leżącej\n"
            "między niwkami idąc na Podlesie. Tę niwkę Sławetny Andrzej Sadowski y z Małżonką\n"
            "swoją Sławetnemu Janowi Potokowiczowi y Jadwidze Giżyńce y ich Sukcessorom\n"
            "przedali dali darowali za Summę złotych Polskich dwadzieścia monety y liczby\n"
            "w Koronie idącej w każdy złoty rachując po gr 30 nic sobie prawa ani własności\n"
            "y Sukcessorom swoim niezostawują ale na pomienionych P. Jana y Jadwigę\n"
            "Potokowiczów y ich Sukcessorów kupców swoich pomienieni Andrzej y Helena\n"
            "Sadowscy małżonkowie wlewają dopuszczając onym ex nunc realnej Urzędownej\n"
            "Intromissyi y spokojnej Possessyi której to niwki pomienionym Potokowiczom\n"
            "y ich Sukcessorom wolno przedać dać darować y na swój pożytek jaki będą\n"
            "rozumieli obrócić na Intromissyą byli deputowani z Urzędu obojnego Sławetni\n"
            "Panowie Wawrzyniec Pilaszkiewicz Adam Wilczyński Burmistrzowie Andrzej Zdyb\n"
            "Ławnik Przysięgły y Jan Chrzanowski Pisarz P.K. którzy zeszłszy do wyżej\n"
            "pomienionej niwki według prawa maydeburskiego po trzy kroć przez Jana\n"
            "Ślosarczyka sługę miejskiego obwoławszy pod zieloną ruzgą oddali co iest\n"
            "do Akt niniejszych przyjęto y zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "124",
        "pagina": "fol. 60r",
        "data_rok": "1728",
        "osoby_i_podmioty": (
            "Maciej Łysyk (uczciwy, sprzedający); "
            "Marianna Wolakówna (żona Macieja Łysyka); "
            "Kazimierz Łysyk (nieboszczyk); "
            "Jan Grymuza (sąsiad na Górach); "
            "Józef Świętoszyński (sąsiad na Górach); "
            "Solecki (nieboszczyk, sąsiad); "
            "Jan Potokowicz (sławetny, nabywca); "
            "Jadwiga Giżyńczonka (żona Jana Potokowicza); "
            "Wawrzyniec Pilaszkiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Matyjasz Rozyński (sławetny, burmistrz); "
            "Andrzej Zdyb (sławetny, ławnik); "
            "Jan Chrzanowski (sławetny, pisarz); "
            "Jan Ślosarczyk (sługa miejski); "
            "Moszek Eliaszowic (niewierny, syn arendarza izbickiego, wierzyciel); "
            "Nofthyn Chemicicz (niewierny, dłużnik); "
            "Chaja Lachmanówna (niewierna, żona Nofthyna); "
            "Estera Lachmanowa Cyruliczka (niewierna, matka)"
        ),
        "kategoria": "Rezygnacja kawałka roli na Górach / Oblata karty żydowskiej na 500 zł",
        "opis_sprawy": "Dwa akty z 1728 r.: (1) Feria 6ta post Dnica Resurrectionis prx. — uczciwy Maciej Łysyk i Maryanna Wolakówna małżonkowie sprzedają kawałek roli po nieboszczyku Kazimierzu Łysyku na Przedmieściu Górach nad ścieżką (między Janem Grymuzą a Józefem Świętoszyńskim, do niwy nieboszczyka Soleckiego) sławetnemu Janowi Potokowiczowi i Jadwidze Giżyńczonce za 42 zł polskich; (2) Oblata karty na 500 zł: Nofthyn Chemicicz z żoną Chają Lachmanówną i matką Esterą Lachmanową Cyruliczką pożyczają 500 zł od Moszka Eliaszowica syna arendarza izbickiego na prowizję 20 zł od sta rocznie (100 zł rocznie) pod zastaw domostwa i placu w Kraśniku (dokończenie na fol. 60v).",
        "kwoty_i_podatki": "42 zł polskich (cena kawałka roli Łysyków); 500 zł polskich (pożyczka, prowizja 100 zł/rok po 20 zł od 100)",
        "transkrypcja": (
            "Actum Coram Officio Cras. Feria 6ta post Dnica Resurrectionis prx. 1728.\n"
            "Przed Urzędem y Aktami niniejszymi W.Ł.P.K. osobiście stanąwszy uczciwy Maciej Łysyk\n"
            "y Maryanna Wolakówna małżonkowie zdrowi będąc na ciele y umyśle nieprzymuszeni\n"
            "ani żadnym błędem uwiedzeni ale jawnie jaśnie dobrowolnie małżonek sam przez\n"
            "się małżonka zaś z przytomnością małżonka swego jako opiekuna dożywotniego\n"
            "oboje zeznali y wyraźliwemi słowy wyznali iż oni swój kawałek roli własnej onym\n"
            "naturalnym sposobem należącej po nieboszczyku Kazimierzu Łysyku leżącej na Przed-\n"
            "mieściu Górach nad ścieżką między miedzami Jana Grymuzy z jednej a Józefa\n"
            "Świętoszyńskiego z drugiej strony ciągnącej się od ścieżki idącej pod niwką\n"
            "Klasztorną pod miedzą kończącej się do niwy nieboszczyka Soleckiego ten kawałek\n"
            "roli Maciej Łysyk y Maryanna Wolakówna małżonkowie swoj przedali dali darowali\n"
            "y zrezygnowali Sławetnemu Janowi Potokowiczowi y Jadwidze Giżyńczonce małżonkom y ich\n"
            "Sukcessorom za summę złotych Polskich czterdzieści dwa nic sobie prawa ani własności\n"
            "swojej y Sukcessorom swoim niezostawują przedawcy ale na kupców swoich y ich\n"
            "Sukcessorów wlewają wolno onym będzie przedać dać darować y na swój pożytek\n"
            "jaki będą rozumieli najlepiej obrócić dopuszczając onym ex nunc Urzędownej\n"
            "Intromissyi na którą to Intromissyą byli deputowani Sławetni Panowie Wawrzy-\n"
            "niec Pilaszkiewicz Adam Wilczyński Matyjasz Rozyński Burmistrzowie K.\n"
            "Andrzej Zdyb Ł.P.K. Jan Chrzanowski Pisarz którzy po trzykroć według prawa\n"
            "Maydeburskiego przez Jana Ślosarczyka obwoławszy oddali co iest zapisano.\n"
            "Działo się w Kraśniku w Urzędzie oboim Xiąg R. 1728.\n"
            "W roku 1728 Oblata Karty na złto 500 Niewiernego Moszka Eliaszowica Syna\n"
            "Arendarza Izbickiego Której to karty iest tenor takowy:\n"
            "My Niewierni Żydzi Nofthyn Chemicicz y Chaia Lachmanówna Małżonkowie\n"
            "y z Matką Naszą Esterą Lachmanową Cyruliczką bierzemy od Niewiernego\n"
            "Moszka Eliaszowica Syna Arendarza Izbickiego pieniędzy pożyczanym\n"
            "sposobem na prowizyą złto 500 gotowych y rzetelnie odliczonych w każdy zło-\n"
            "ty rachując po gr 30 a to na Rok jeden od tych pieniędzy powinni będziemy\n"
            "dać Prowizyi złto 100 po złto 20 na Rok Inquantum żebyśmy nie oddali\n"
            "za rok tej Summy pryncypalnej wyżej pomienionej to powinni będziemy oddać\n"
            "Prowizyi złto 100. Jeżelibyśmy zaś mieli przedać Domostwo swoje tu w Kraśniku\n"
            "leżące w Rynku na które zapisaliśmy się to bliższy będzie do kupienia Moszek Elia-\n"
            "szowic według targu umówionego się między nami. Prowizyi zaś tylko będziemy"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "125",
        "pagina": "fol. 60v",
        "data_rok": "1727-1728",
        "osoby_i_podmioty": (
            "Nofthyn Chemicicz (niewierny, z fol. 60r); "
            "Moszek Eliaszowic (niewierny, z fol. 60r); "
            "Maryanna Tuderkówna (uczciwa, córka Stanisława Tuderka); "
            "Stanisław Tuderek (nieboszczyk, ojciec Maryanny); "
            "Anna Pastuszkowska (matka Maryanny Tuderkówny); "
            "Wojciech Koza (przedmieszczanin kraśnicki, nabywca); "
            "Zofia Jardzikówna (żona Wojciecha Kozy); "
            "Stanisław Biegaj (przedmieszczanin, świadek); "
            "Stanisław Kieliszek (przedmieszczanin, świadek); "
            "Wojciech Piotrowczyk (przedmieszczanin, świadek); "
            "Józef Jardzik (przedmieszczanin, świadek); "
            "Szymon Zawacki (Wielebny ImX., proboszcz kraśnicki); "
            "Augustyn Piotrowczyk (uczciwy, przedmieszczanin kraśnicki); "
            "Michał Piotrowczyk (nieboszczyk, właściciel ogrodu w zastawie)"
        ),
        "kategoria": "Dokończenie oblaty żydowskiej / Kwit Tuderkówny / Kwit proboszcza Zawackiego",
        "opis_sprawy": "Trzy wpisy na karcie: (1) dokończenie oblaty karty żydowskiej z fol. 60r z datą 7 czerwca 1728 (prowizja 18 zł od sta w razie niespłacenia, zastaw na całym domostwie i placu); (2) Oblata karty od uczciwej Maryanny Tuderkówny (córki Stanisława Tuderka i Anny z Pastuszkowskich) z 19 grudnia 1727 r. kwitującej Wojciecha Kozę i Zofię Jardzikównę z odbioru 22 zł za kwaterę roli Jardzikowskiej (świadkowie: Stanisław Biegaj, Stanisław Kieliszek, Wojciech Piotrowczyk, Józef Jardzik); (3) Kwit wielebnego ks. Szymona Zawackiego proboszcza kraśnickiego dla uczciwego Augustyna Piotrowczyka na 90 zł z ogrodu nieboszczyka Michała Piotrowczyka w zastawie będącego (dokończenie na fol. 61r).",
        "kwoty_i_podatki": "18 zł od sta (prowizja warunkowa); 22 zł polskich (kwit Tuderkówny); 90 zł polskich (kwit ks. Zawackiego)",
        "transkrypcja": (
            "dawali od sta złto po złto 18 za pieniądze bierzemy na oddanie długów\n"
            "naszych Miastu Kraśniku a zaczynają się brania tych pieniędzy\n"
            "Dnia 7 Miesiąca Czerwca w Roku niniejszym 1728. Ten zaś zapis będzie\n"
            "służył na całym domostwie y placu jako iest długi y szeroki krom Boże Ognia.\n"
            "Oblata Karty na kwaterę Role Od Ucciwej Maryanny Tuderkówny\n"
            "Której to Karty iest tenor takowy:\n"
            "Ja niżej na podpisie wyrażona Maryanna Tuderkówna Córka niebo-\n"
            "szczyka Stanisława Tuderka y z Anny Matki mojej Pastuszkowskiej ze-\n"
            "znaję tym niniejszym Skryptem moim, iż odebrałam z kwatery Roli\n"
            "nazwanej Jardzikowskiej to wszystko co mi się należało to iest od Ucciwe-\n"
            "go Wojciecha Kozy Przedmieszczanina Kraśnickiego y Zofii Jardzików-\n"
            "nej małżonki tegoż Wojciecha Kozy złto Polskich Dwadzieścia Dwa któ-\n"
            "rych odebranych y rzetelnie odliczonych pieniędzy Wojciecha y Zofią\n"
            "Małżonków y ich Sukcessorów kwituję y wolnych czynię nic sobie Prawa\n"
            "ani własności y Sukcessorom swoim nie zostawuję na co się własną ręką mo-\n"
            "ją podpisuję jako nieumiejąca pisać kładę znak krzyża świętego Działo\n"
            "się w Kraśniku Dnia 19 Grudnia Roku 1727 przy bytności Ucciwych\n"
            "Mężów Przedmieszczanach Kraśnickich którzy się także podpisują\n"
            "rękami swoimi Stanisław Biegaj + Stanisław Kieliszek +\n"
            "Wojciech Piotrowczyk + Józef Jardzik + Maryanna Tuderkówna +\n"
            "Wielebny ImX. Szymon Zawacki Proboszcz na ten czas Kraśnicki\n"
            "Ucciwego Augustyna Piotrowczyka s. k. z pieniędzy Ogroda Nieboszczyka\n"
            "Michała Piotrowczyka odebranych kwitują Którego kwitu iest tenor takowy:\n"
            "Ja niżej specyfikowany zeznaję żem odebrał od Ucciwego Augustyna\n"
            "Piotrowczyka Przedmieszczanina Kraśnickiego Złotych Dziewięćdziesiąt\n"
            "monety Polskiej rachując w złoty po groszy trzydzieści a to z ogrodu Micha-\n"
            "ła Piotrowczyka który był dotąd u Kościoła Kraśnickiego Can. Reg. Lat.\n"
            "w zastawie w tychże samych wyżej mianowanych Złotych Dziewięćdziesiąt..."
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part5_records
assert len(all_records) == 125, f"Oczekiwano 125 rekordow lacznie, jest {len(all_records)}"

with open("main_data_j29_part5.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordow do main_data_j29_part5.json")
