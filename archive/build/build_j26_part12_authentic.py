#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 (skany #276-#300) Jednostki 26 (Akta Miasta Kraśnika, 1698-1737).
Łączy Partię 11 (skany 1-275) z pełnymi, dyplomatycznymi transkrypcjami
i analizami skanów #276-#300 (fol. 136r-147v, z dubletem #288-#289 dla fol. 142r).
"""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
PART11_JSON = os.path.join(BASE_DIR, "main_data_j26_part11.json")
PART12_JSON = os.path.join(BASE_DIR, "main_data_j26_part12.json")
SYGN = "35/40/0/1/26 (Nr 13)"
SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

NEW_SCANS = [
    {
        "nr_skanu": 276,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 136r (pag. 136)",
        "data_rok": "1724",
        "data_szczegolowa": "6 III 1724",
        "kategoria": "Sprawy cywilne i długi",
        "osoby_i_podmioty": "Szymon Dudek [Dudek]; Jan Kowalik [Kowalik]; Maryanka Szymonowiczowa [Maryanka Szymonowiczowa]; Matyjasz Rozyński [Rozyński]; Marcinowa Pankowa [Pankowa]",
        "kwoty_podatki": "fl. 18 gr 26; fl. 9 gr 15; fl. 2 gr 15; fl. 9",
        "opis_pozycji": "1) Dylacja w sprawie Szymona Dudka [Dudek] przeciw Janowi Kowalikowi [Kowalik] o pobicie i podrapanie na świadków. 2) 6 III 1724 (Feria 2da post Dominicam Invocavit): wyrok w sprawie niewiernej Maryanki Szymonowiczowej [Maryanka Szymonowiczowa] przeciw sław. Matyjaszowi Rozyńskiemu [Rozyński] i Marcinowej Pankowej [Pankowa] o dług fl. 9 (z pierwotnych fl. 18 gr 26 po potrąceniu zapłaty fl. 9 gr 15 i fury za fl. 2 gr 15) — nakaz przysięgi na rodał w bóżnicy oraz zwrotu długu i kosztów prawnych.",
        "transkrypcja": (
            "[Szymon Dudek] y [Jan Kowalik] o pobicie y podrapanie daie się dylacya do poniedziałku bliskiego na swiadkow.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Dominicam Invocavit Proxima 1724 [6 III 1724].\n"
            "W sprawie y Akcyi między Niewierną Maryanką Szymonowiczową [Maryanka Szymonowiczowa] Aktorką a Sław. Matyiaszem Rozynskim [Rozyński] y Marcinową Pankową [Pankowa] Pozwanemi oto ratione długu winnego fl. 18 gr 26 na ten dług oddał Rozyński fl. 9 gr 15, Pozwana dała furę za fl. 2 gr 15, restat fl. 9. Sąd ninieyszy sprawy wyrozumiawszy nakazuie aby Aktorka przysięgła na Rodał w Bożnicy iako sprawiedliwy dług fl. 9, a po wykonaney przysiędze Pozwani fl. 9 y koszta prawne oddać powinni."
        ),
        "uwagi": "Czytelna kursywa kancelaryjna z 1724 r. Wyraźna paginacja 136 w prawym górnym rogu.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 277,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 136v",
        "data_rok": "1724",
        "data_szczegolowa": "8 III – 10 III 1724",
        "kategoria": "Sprawy cywilne i wojskowe",
        "osoby_i_podmioty": "Lachmanowa Agrzykowiczowa [Lachmanowa]; Wawrzyniec Kozioł [Kozioł]; Józef Wiśniowski [Wiśniowski]; Felicyjan Piaskowski [Piaskowski]; Juda Berkowicz [Juda Berkowicz]; Wronowski [Wronowski]",
        "kwoty_podatki": "fl. 2",
        "opis_pozycji": "1) 8 III 1724 (Feria 4ta post Dominicam Invocavit): wyrok w sprawie niewiernej Lachmanowej Agrzykowiczowej [Lachmanowa] przeciw Wawrzyńcowi Kozłowi [Kozioł] o siekierę daną dziewce pozwanego do rąbania drew — nakaz zapłaty fl. 2 lub stawienia inkwizycji w przeciągu tygodnia. 2) 10 III 1724 (Feria 6ta): manifestacja Józefa Wiśniowskiego [Wiśniowski], kaprala dragonii lejbregimentu JKMci i pełnomocnika chorążego Felicyjana Piaskowskiego [Piaskowski], przeciw niewiernemu Judzie Berkowiczowi [Juda Berkowicz], kramarzowi rzeczyckiemu z dóbr Wronowskiego [Wronowski], o niestawiennictwo do przysięgi 9 III.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 4ta post Dominicam Invocavit Proxima 1724 Ano [8 III 1724].\n"
            "W sprawie y Akcyi między Niewierną Lachmanową Agrzykowiczową [Lachmanowa] Aktorką a Wawrzynćem Kozłem [Kozioł] Pozwanym oto ratione siekiery daney dziewce Pozwanego do rąbania drew, ktorą siekierę Pozwany zatrzymał. Sąd ninieyszy nakazuie aby Pozwany fl. 2 za siekierę oddał, ieżeli inkwizycyi w przeciągu tygodnia nie stawi.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Dominicam Invocavit Proxima 1724 [10 III 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Pan Jozef Wisniowski [Wiśniowski] Kapral Dragonii Leybregimentu JKMci, Plenipotent Jmci Pana Felicyana Piaskowskiego [Piaskowski] Chorążego tegoż Regimentu, manifestował się przeciw Niewiernemu Judzie Berkowiczowi [Juda Berkowicz] Kramarzowi Rzeczyckiemu z dobr Jmci Pana Wronowskiego [Wronowski], iż się na dzień 9 Martii do przysięgi nie stawił."
        ),
        "uwagi": "Dobry stan zachowania; wzmianka o lejbregimencie dragonii JKMci i dobrach Wronowskiego w Rzeczycy.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 278,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 137r (pag. 137)",
        "data_rok": "1724",
        "data_szczegolowa": "10 III 1724",
        "kategoria": "Inkwizycje obyczajowe",
        "osoby_i_podmioty": "Jakub Giziński [Giziński]; Katarzyna Luczonka [Luczonka]; Gabryelowa Hendlowa [Hendlowa]; Jankowa [Jankowa]; Marcin Uczeń Gabryelów [Marcin]; Maryna Strażnikówka [Strażnikówka]; Wojciechowa Czosnkowiczowa [Czosnkowiczowa]; Zośka Dziadówna [Dziadówna]; Gabryel Hendel [Hendel]; Matyjasz Woźnica [Woźnica]; Herszek Cyrulik [Herszek Cyrulik]; Berek [Berek]",
        "kwoty_podatki": "fl. 4",
        "opis_pozycji": "10 III 1724 (Sub Residentia Jacobi Giziński [Giziński]): inkwizycje obyczajowe dotyczące pięciu służących dziewek u Żydów i żołnierzy: 1) Katarzyna Luczonka [Luczonka] o korale od żołnierza (zeznają Gabryelowa Hendlowa [Hendlowa] kowalka i Marcin Uczeń Gabryelów [Marcin] o napaści żołnierzy w gospodzie Jankowej [Jankowa]); 2) Maryna Strażnikówka [Strażnikówka] skarżona przez Wojciechową Czosnkowiczową [Czosnkowiczowa]; 3) Zośka Dziadówna [Dziadówna] (zeznanie Gabryela Hendla [Hendel] o wódce za fl. 4 z Matyjaszem Woźnicą [Woźnica]); 4–5) kucharzówna starsza i służąca u Herszka Cyrulika [Herszek Cyrulik], widywane w komorze u Jankowej [Jankowa] z chorążym i żołnierzem przez Berka [Berek].",
        "transkrypcja": (
            "Actum Sub Residentia Jacobi Giziński [Giziński] Feria 6ta post Dominicam Invocavit Proxima 1724 Ano [10 III 1724].\n"
            "Inkwizycye przeciwko dziewkom służącym u Żydow y z żołnierzami.\n"
            "Pierwsza dziewka Katarzyna Luczonka [Luczonka] o wzięcie korali od żołnierza: 1mus Testis Uczciwa Gabryelowa Hendlowa [Hendlowa] Kowalka tacto pectore zeznawa iż żołnierze szukali iey w gospodzie u Jankowey [Jankowa] y uderzyli kowala szpadą z pochwą w głowę. 2dus Testis Mar. Uczeń Gabryelow [Marcin] podobnie zeznawa.\n"
            "Druga dziewka Maryna Strażnikowka [Strażnikówka] skarżona przez Woyciechowę Czosnkowiczową [Czosnkowiczowa] o pijaństwo z zaciężnym synem y słowa nieuczciwe.\n"
            "Trzecia dziewka Zoska Dziadowna [Dziadówna], na ktorą Sław. Pan Gabryel Hendel [Hendel] zeznawa iż z Matyaszem Woźnicą [Woźnica] przychodziła do domu iego na wódkę za fl. 4.\n"
            "Czwarta y piąta dziewka: kucharzowna starsza y dziewka służąca u Herszka Cyrulika [Herszek Cyrulik], widywane u Jankowey [Jankowa] w komorze z chorążym y żołnierzem przez Berka [Berek]."
        ),
        "uwagi": "Paginacja 137 wyraźna. Skrót 'Mar.' rozwiązany kontekstowo jako Marcin.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 279,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 137v",
        "data_rok": "1724",
        "data_szczegolowa": "10 III 1724",
        "kategoria": "Dekrety karne i kościelne",
        "osoby_i_podmioty": "Katarzyna Luczonka [Luczonka]; Zośka Dziadówna [Dziadówna]; Herszek Cyrulik [Herszek Cyrulik]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Wyroki na służące dziewki z fol. 137r: Katarzyna Luczonka [Luczonka] skazana na 80 plag pod pręgierzem (i 200 plag z wyświeceniem przy recydywie), Zośka Dziadówna [Dziadówna] na 100 rózg pod pręgierzem, starsza kucharzówna na 30 plag w sieni, a dziewka służąca u Herszka Cyrulika [Herszek Cyrulik] na służbę u katolika pod groźbą 50 plag. Nakaz egzekucji dekretu komisarskiego Biskupa Krakowskiego zakazującego służby chrześcijanek u Żydów do niedzieli.",
        "transkrypcja": (
            "Dekret na też dziewki służące.\n"
            "Katarzyna Luczonka [Luczonka] za występki z żołnierzami skazana na 80 plag pod pręgierzem, a ieżeliby się ieszcze kiedy ważyła, na 200 plag y wyświecenie z miasta, ma iść na służbę do katolika a nie do Żydow.\n"
            "Zoska Dziadowna [Dziadówna] pod pręgierz skazana y wzięła rózg sto.\n"
            "Starsza kucharzowna ma wziąć 30 plag rózgami w sieni, a młodsza dziewka służąca u Herszka Cyrulika [Herszek Cyrulik] ma iść na służbę do katolika pod plagami 50 pod pręgierzem.\n"
            "Nakazuie się przy tym egzekucya Dekretu Komisarskiego J.O. Jmci Xięcia Biskupa Krakowskiego, aby wszystkie dziewki służące u Żydow do niedzieli służbę opuściły pod karą pręgierza, plag y wyświecenia, a gospodarze przechowuiący ie grzywny do Skarbu zapłacą."
        ),
        "uwagi": "Wpis dokumentuje bezpośrednie egzekwowanie dekretu komisarskiego Biskupa Krakowskiego przez sąd wójtowski w Kraśniku.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 280,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 138r (pag. 138)",
        "data_rok": "1724",
        "data_szczegolowa": "13 III – 24 III 1724",
        "kategoria": "Sprawy cywilne i długi",
        "osoby_i_podmioty": "Matyjasz Nagórny [Nagórny]; Jan Morel [Morel]; Maryanka [Maryanka]; Stanisław Balasa [Balasa]; Kazimierz Barankowicz [Barankowicz]; Jakub Zysk [Zysk]; Jan Ćwiek [Ćwiek]",
        "kwoty_podatki": "fl. 2; fl. 3; fl. 12",
        "opis_pozycji": "1) 13 III 1724: protestacja uczciwego Matyjasza Nagórnego [Nagórny] przeciw sław. Janowi Morelowi [Morel] o zniewagę słowami nieuczciwymi w niedzielę. 2) 15 III 1724: dylacja w sprawie niewiernej Maryanki [Maryanka] przeciw Stanisławowi Balasie [Balasa] o kocioł pański, korce i dług (z udziałem Kazimierza Barankowicza [Barankowicz]). 3) Wyrok dla Maryanki [Maryanka] przeciw sław. Jakubowi Zyskowi [Zysk] o fl. 12 zaciągnięte na potrzeby pospólstwa i egzekucje (nakaz zapłaty z pospólstwa). 4) 24 III 1724: początek sprawy Maryanki [Maryanka] przeciw Janowi Ćwiekowi [Ćwiek].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria Secunda post Festum Sancti Gregorii Proxima 1724 Ano [13 III 1724].\n"
            "Videnda protestationis Uczciwego Matyasza Nagornego [Nagórny] przeciwko Sław. Janowi Morelowi [Morel] o zniewagę słowami nieuczciwemi w niedzielę zadanemi.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum Sancti Gregorii Proxima 1724 [15 III 1724].\n"
            "W sprawie między Niewierną Maryanką [Maryanka] Aktorką a Stanisławem Balasą [Balasa] Pozwanym oto ratione kotła pańskiego, korcy y długu fl. 2 oraz fl. 3 od Kazimierza Barankowicza [Barankowicz] daie się dylacya.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Niewierną Maryanką [Maryanka] Aktorką a Sław. Jakubem Zyskiem [Zysk] Pozwanym o dług fl. 12 na potrzeby pospolstwa y na egzekucye zaciągniony. Sąd nakazuie aby z pospolstwa zapłacono.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Josephi Proxima 1724 Ano [24 III 1724].\n"
            "W sprawie między Niewierną Maryanką [Maryanka] Aktorką a Janem Cwiekiem [Ćwiek] Pozwanym"
        ),
        "uwagi": "Ostatni wpis przechodzi na fol. 138v (skan #281).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 281,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 138v",
        "data_rok": "1724",
        "data_szczegolowa": "24 III 1724",
        "kategoria": "Inkwizycje i spory cywilne",
        "osoby_i_podmioty": "Jan Ćwiek [Ćwiek]; Maryanka [Maryanka]; Proboszcz Konwentu Kraśnickiego [Proboszcz]; Stanisław Wojcicki [Wojcicki]; Opat Pokrzywnicki [Opat Pokrzywnicki]; Stanisław Luchowski [Luchowski]; Jakub Trojczak [Trojczak]",
        "kwoty_podatki": "zł 6; zł 3; zł 9 gr 8",
        "opis_pozycji": "1) Dylacja dla Jana Ćwieka [Ćwiek] w sprawie o dług z Maryanką [Maryanka]. 2) Inkwizycja z instancji ks. Proboszcza Konwentu Kraśnickiego [Proboszcz] przeciw Stanisławowi Wojcickiemu [Wojcicki], strzelcowi z zakrówka Opata Pokrzywnickiego [Opat Pokrzywnicki], o gwałtowne odbicie niedźwiedzia przywiezionego przez poddanych z Rzeczycy do klasztoru — zeznaje szlachetny Stanisław Luchowski [Luchowski], podstarości z Rzeczycy. 3) Wyrok w sprawie Maryanki [Maryanka] przeciw Jakubowi Trojczakowi [Trojczak] o dług za żyto i osółki (zł 9 gr 8).",
        "transkrypcja": (
            "[Ćwiek] oto za ktory dług przyznany Aktorka u Pozwanego winnego długu daie się dylacyi do poniedziałku blisko przyszłego aby Aktorka swiadectwo stawiła na czas naznaczony.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą w Bogu Przewielebnego Jmci Xdza Proboszcza Konwentu Krasnickiego [Proboszcz] Kanon. Reg. Later. iest wysłuchana inkwizycya przeciwko Stanisławowi Woycickiemu [Wojcicki] strzelcowi zakrowka W. Jmci Xdza Opata Pokrzywnickiego [Opat Pokrzywnicki] oto ratione niedźwiedzia ktorego przywieźli poddani Jmci Xdza Proboszcza z Rzeczyce do Klasztoru Krasnickiego, ktorego niedźwiedzia pomieniony Stan. Woycicki violenti modo w słońce niemał wziął, dowiedziawszy się Jegomość Xdz Proboszcz ieżli z Klasztoru wywiedziony był, posławszy po Jmci Przeora Jegomość Xdz Przeor kazał się z nim zwracać do Klasztoru powrócić.\n"
            "1mus Testis Urodzony Pan Stanisław Luchowski [Luchowski] Podstarości z Rzeczycy sub juramento hac formalia recognovit: iż wyż pomieniony Stan. Woycicki przyszedłszy do Klasztoru z Rzeczycy do Konwentu gdzie niedźwiedzia złożyli y rzekł do słowa idąc przez podworze za mną nie bacząc idą bawiąc się, tego dnia w nocy wprowaził na drodze.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Uciwym Jakubem Troyczakiem [Trojczak] oto ratione żyta korcy dwa fl. 6 za osółki zł 3 czyni zł 9 gr 8, co uczyni sprzeczny dług pieniędzy zł 9 gr 8. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy nakazuie aby dług przyznany złotych 9 gr 8 oddał Pozwany na Świątki bliskie przyszłe, za żyto y osółki zaś uczyni zł 9 gr 8 ma przysiąc Pozwany w Piątek blisko przyszły in facie juramenti, za to co żyto oddał po karcie daney po Bożym Narodzeniu."
        ),
        "uwagi": "Wyjątkowy wpis dotyczący sporu konwentu kanoników regularnych ze strzelcem opata pokrzywnickiego o przywiezionego z Rzeczycy niedźwiedzia.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 282,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 139r (pag. 139)",
        "data_rok": "1724",
        "data_szczegolowa": "22 III – 24 III 1724",
        "kategoria": "Sprawy cywilne i inkwizycje",
        "osoby_i_podmioty": "Jakub Trojczak [Trojczak]; Lachman Słomowicz [Lachman Słomowicz]; Kazimierz Barankowicz [Barankowicz]; Jan Barankowicz [Barankowicz]; Jakub Giziński [Giziński]; Michał Żminda [Żminda]; Hańka [Hańka]; Rusinówka [Rusinówka]",
        "kwoty_podatki": "zł 4 gr 5; zł 32 gr 20; zł 25 gr 20; zł 4; zł 9 gr 12; zł 19 gr 9",
        "opis_pozycji": "1) Dokończenie dekretu Jakuba Trojczaka [Trojczak]. 2) Sprawa niewiernego Lachmana Słomowicza [Lachman Słomowicz] z małżonką przeciw sław. Kazimierzowi Barankowiczowi [Barankowicz] o dług zł 32 gr 20 (dylacja do bytności brata Jana Barankowicza [Jan Barankowicz]). 3) Inkwizycja z instancji prezydenta Jakuba Gizińskiego [Giziński] — zeznanie Michała Żmindy [Żminda] o nocnej burdzie kucharzówny Hańki [Hańka], Rusinówki [Rusinówka] i kaprala w karczmie daskowskiej. 4) 22 III 1724: wyrok w sprawie Lachmana Słomowicza [Lachman Słomowicz] przeciw Kazimierzowi Barankowiczowi [Barankowicz] o dług z karty (reszta zł 19 gr 9 i sporne zł 4).",
        "transkrypcja": (
            "y o osółki albo zł 4 gr 5 albo co zechce przy Aktorce po wykonaney przysiędze będzie wolny od wszelkiej impetycyi Aktorki.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem [Lachman Słomowicz] y Małżonką iego Aktorem a Pozwanym Sław. Kazimierzem Barankowiczem [Barankowicz] oto ratione długu ktory pretenduią Aktorowie u Pozwanego zł 32 gr 20, na ten dług daie się dylacyi do bytności Brata Pozwanego Sław. Jana Barankowicza [Barankowicz] przy ktorym się stał porachunek y swoią ręką napisał w reiestrze Aktorow długu zł 25 gr 20, po tym zaś z tego porachunku nabrał trunku za zł 4.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Sław. Jakuba Gizińskiego [Giziński] Prezydenta na ten czas będącego wysłuchana iest inkwizycya ktorey iest takowy tenor.\n"
            "1mus Testis Sław. Michał Zminda [Żminda] tacto pectore hac formalia recognovit: iż ia przyszedłszy w drugą niedzielę postu do Daskowskiej karczmy kazałem sobie piwa dać y zastałem Kucharzównę Hankę [Hańka] y Rusinówkę [Rusinówka] y Kaprala dla nich kazał kupować, kazał dać gorzałki, po tym przyszedł brat Rusinowki mówił iey podź do domu wszakże wiesz co nad tobą wisi, a Hanka temi słowy wołała słuchay albo nas to na iakim złym mieyscu zastaią, niedowiernie psi ich co raz y przed tym kazali z dardami prowadzić.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Annuntiationis B.M.V. 1724 Ano [22 III 1724].\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem [Lachman Słomowicz] y Małżonką iego Aktorami a Sław. Kazimierzem Barankowiczem [Barankowicz] Pozwanym oto ratione długu zł 25 gr 20 iako karta ręką Brata iego pisana świadczy na ten dług zł 25 gr 20 oddał Pozwany zł 9 gr 12 restat Pozwany długu przyznanego zł 19 gr 9, item po daney karcie rachuią sobie Aktorowie zł 4 u Pozwanego ktorego długu zł 4 pokazać w karcie Pozwany nie przyznaie. Sąd ninieyszy między stronami sprawy wyrozumiawszy nakazuie aby Pozwany dług..."
        ),
        "uwagi": "Paginacja 139 wyraźna. Ostatni wyrok przechodzi na fol. 139v (skan #283).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 283,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 139v",
        "data_rok": "1724",
        "data_szczegolowa": "22 III – 24 III 1724",
        "kategoria": "Taksacje i sprawy spadkowe",
        "osoby_i_podmioty": "Lachman Słomowicz [Lachman Słomowicz]; Kazimierz Barankowicz [Barankowicz]; Jakub Trojczak [Trojczak]; Andrzej Peronek [Peronek]; Wojciech Pakan [Pakan]; Jakub Zysk [Zysk]; Wojciech Peroń [Peroń]; Własek [Własek]; Maryanka [Maryanka]; Jan Żelib [Żelib]; Marcinowa Kozina [Kozina]",
        "kwoty_podatki": "zł 19 gr 9; zł 9 gr 9; zł 9; zł 4; zł 5; zł 10; zł 8 gr 11; zł 4 gr 9; zł 1 gr 20",
        "opis_pozycji": "1) Dokończenie wyroku dla Lachmana Słomowicza [Lachman Słomowicz] przeciw Kazimierzowi Barankowiczowi [Barankowicz] (raty po Przewodniej Niedzieli i Wielkanocy). 2) Taksacja dwóch stodół po zmarłym Wojciechu Peroniu [Peroń] na prośbę Jakuba Trojczaka [Trojczak] i Andrzeja Peronka [Peronek] przez przysięgłych ławników Wojciecha Pakana [Pakan] i Jakuba Zyska [Zysk] (druga stodoła oszacowana na zł 10 dla córki Właskowej [Własek]). 3) Kontumacja Jana Żeliba [Żelib] i Marcinowej Koziny [Kozina] na instancję Maryanki [Maryanka]. 4) Ugoda Jakuba Trojczaka [Trojczak] o dług zł 8 gr 11 oraz zł 4 gr 9 (po potrąceniu osółków zł 1 gr 20).",
        "transkrypcja": (
            "...przyznany zł 19 gr 9 na dwie raty oddał: pierwsza rata we wtorek po Przewodney Niedzieli zł 9 gr 9, druga rata we dwie niedzieli po Wielkiey Nocy to iest zł 9, y koszta prawne aby Pozwany Aktorom oddał. Zaś na sprzeczne zł 4 ma Aktor z Małżonką przysiąc we środę blisko przyszłą, a Pozwany po wykonaney przysiędze co in instanti ma oddać to zł 4. Sub Eodem Actu.\n\n"
            "Na affektacyą Uciwych Jakuba Troyczaka [Trojczak] y Andrzeia Peronka [Peronek] byli deputowani z Urzędu Sław. Woyciech Pakan [Pakan] y Jakub Zysko [Zysk] Ławnicy Przysięgli Krasniccy na oszacowanie stodoły w ktorey stodole bierze zł 4 krokiew par z niy pożyczka przystawska bierze. Mężowie uznali aby Uciwy Andrzej Peronek [Peronek] drwa nawieźć zł 5 iako będzie gotowe to drzewo aby z dachem zwieźli atty starey stodoły aby nie ruszać z gruntu.\n"
            "Item stodołę drugą biorą mężowie po nieboszczyku Woyciechu Peroniu [Peroń] iusz wielce bardzo opadłą y słupy pogniłe y ściany się porozchodziły y pognić się okazowały, tylko same drwa czyli słupie wile bardzo opadły, to zł 10 maią być oddane corce Właskowey [Własek] po nieboszczyku lubo bestryianie Podwórka iak się iey zatęskni trafi, ktore to pieniądze maią być przy U. Jakubie Troyczaku [Trojczak] do wyrośnięcia iey.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Annuntiationis B.M.V. 1724 [22 III 1724].\n"
            "Na instancyą Niewierney Maryanki [Maryanka] będący przypozwani Uciwy Jan Zelib [Żelib] y Marcinowa Kozina [Kozina] in quorum contumaciam ze trzema pozwami niestali decernitur poena in parforam unam marcam. Sub Eodem Actu.\n"
            "Według dekretu sub actum Feria 6ta ante Festum S. Josephi [24 III 1724] iako miał przysięgać Uciwy Jakub Troyczak [Trojczak] alić się dobrowolnie pogodzili ktorzy pieniądze według rozliczenia mego przyznanych zł 8 gr 11 sprzecznych zaś za żyto y za osółki ktore miał przysięgać zł 4 gr 9. Więc ten dług wyznaczywszy osółki za nie zł 1 gr 20 powinien oddać we..."
        ),
        "uwagi": "Cenny opis stanu technicznego stodół kraśnickich z taksacji ławniczej.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 284,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 140r (pag. 140)",
        "data_rok": "1724",
        "data_szczegolowa": "29 III – 31 III 1724",
        "kategoria": "Nieruchomości i transakcje",
        "osoby_i_podmioty": "Jakub Trojczak [Trojczak]; Maryanka [Maryanka]; Andrzej Boguta [Boguta]; Jan Grymuza [Grymuza]; Ewa Grymuzowa [Grymuza]; Wojciech Łasek [Łasek]; Sebastyjan Korzenny [Korzenny]; Jan Trojczak [Trojczak]; Stanisław Trojczak [Trojczak]",
        "kwoty_podatki": "zł 13 gr 10; zł 3 gr 25; zł 50; zł 4",
        "opis_pozycji": "1) Dokończenie terminu spłaty długu Jakuba Trojczaka [Trojczak] (zł 13 gr 10 na Środopoście). 2) Kontumacja Andrzeja Boguty [Boguta] na instancję Maryanki [Maryanka]. 3) 29 III 1724 (Feria 4ta post Dominicam Laetare): sław. Jan Grymuza [Grymuza] z żoną Ewą [Grymuza], sukcesorowie po Wojciechu Łasku [Łasek], rezygnują plac na wyderkaf zł 3 gr 25 od sumy zł 50 odbieranej przez ks. Sebastyjana Korzennego [Korzenny], kanonika regularnego i promotora Różańca Św. 4) 31 III 1724: wyrok w sprawie Jana Trojczaka [Trojczak] przeciw Stanisławowi Trojczakowi [Trojczak] o spadek po siostrze i dziadku.",
        "transkrypcja": (
            "...dług dekretu na Srodopoście zł 13 gr 10.\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewierney Maryanki [Maryanka] będąc przypozwany U. Andrzej Boguta [Boguta] trzema pozwami niestawił się in cuius contumaciam decernitur poena duo marcarum.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Dominicam Laetare 1724 [29 III 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Jan Grymuza [Grymuza] y Ewa [Grymuza] Małżonkowie Sukcessorowie po zmarłym Woyciechu Łasku [Łasek] maiąc sukcesyą na placu ktory leży wedle placu Laskowskiego a z drugiej strony droga publiczna na ktorym placu iest wyderkafu zł 3 gr 25 od summy zł 50 ktorą to summę odbiera Jegomość Xdz Dobrodziey Proboszcz na ten czas Promoter Rożańca Ś. M. R. y sukcessorow tegoż placu zwyż pomienionego z odebraniem tey summy kwituią.\n"
            "X. Sebastyjan Korzenny [Korzenny] Kan. Reg. Lat. Konwentu Kraśnickiego y Promotor Rożańca Ś. M. R.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Dominicam Laetare Proxima 1724 [31 III 1724].\n"
            "W sprawie y Akcyi między Uciwym Janem Troyczakiem [Trojczak] Aktorem Sukcessorów dzieci po nieboszczyku Troyczakowey a Pozwanym Uciwym Stanisławem [Trojczak] o spadek po zmarłey siostrze zł 4 y po nieboszczyku dziadku po siostrze iego. Sąd ninieyszy między stronami sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany Aktorowi zł 4 co się należą temu oddał po Jarmarku Kurowskim we wtorek nazaiutrz, a drugą razą o drugie zł 4 aby były przypozwane do sądu na bedlarskie upominania się."
        ),
        "uwagi": "Autograf ks. Sebastyjana Korzennego, promotora Bractwa Różańcowego przy konwencie kraśnickim.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 285,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 140v",
        "data_rok": "1724",
        "data_szczegolowa": "10 IV 1724",
        "kategoria": "Protestacje i rozboje",
        "osoby_i_podmioty": "Marek Szymonowicz [Marek Szymonowicz]; Jan Burek [Burek]; Młocki [Młocki]; Lisz [Lisz]; Linowski [Linowski]; Maryna Kasianka [Kasianka]; Sobieszczański [Sobieszczański]",
        "kwoty_podatki": "zł 18",
        "opis_pozycji": "10 IV 1724 (Feria 2da post Dominicam Palmarum): protestacja niewiernego Marka Szymonowicza [Marek Szymonowicz], mieszczanina kraśnickiego i obywatela modliborskiego, przeciw pracowitemu Janowi Burkowi [Burek] ze wsi Leśnicy (poddany Młockiego [Młocki]) o kradzież sukna na jarmarku (również u Lisza [Lisz]), najście nocne pod nieobecność pana Linowskiego [Linowski] i rabunek zł 18; świadkiem jest Maryna Kasianka [Kasianka] ze wsi Rzeczycy, poddana Sobieszczańskiego [Sobieszczański].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da post Dominicam Palmarum 1724 [10 IV 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Marek Szymonowicz [Marek Szymonowicz] z Miasta Krasnika na teraznieyszy obywatel Modliborski solenniter protestował na Pracowitego Jana Burka [Burek] poddanego Jmci Młockiego [Młocki] z Lesni oto ktory violencyą uczynił podczas Jarmarku gradum towaru iego przeciętego y u Lisza [Lisz] za zł 18 razem z parobkami zbiwszy y u wielmożnego Pana Linowskiego [Linowski] Jego Mości suknie posiwo kierował mnie za tegoż Pracowitego Burka, ktory Pracowity Burek w nocy violencyą z panem zięciem moim uczynił, pieniędzy braknął, wziął czapkę, konia y suknię marney z miecza wziął y do tego długu czasu był przyaresztowany, goniąc tego protestanta w tym parobcy nago przybiegli, ktorzy na protestanta rzucili się, było ale tak uznał że temu zginęło ze zł 18, na tez pokazał swiadectwo Pracowitą Marynę Kasiankę [Kasianka] ze wsi Rzeczyce poddaną Jmci Pana Sobieszczańskiego [Sobieszczański], ktory przy nim był kiedy chłopi brali rzeczy z pieniędzy ktorych protestant powiedział że zgubił zł 18."
        ),
        "uwagi": "Wyraźna zmiana duktu pisma (bardziej zwarte i pochyłe) z okresu wielkanocnego 1724 r.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 286,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 141r (pag. 141)",
        "data_rok": "1724",
        "data_szczegolowa": "10 IV – 19 IV 1724",
        "kategoria": "Protestacje i obdukcje ran",
        "osoby_i_podmioty": "Wojciech Młotkowski [Młotkowski]; Marcin Odrzywolski [Odrzywolski]; Jakub Lutowski [Lutowski]; Gabryel Hendel [Hendel]; Gabryelowa Hendlowa [Hendlowa]",
        "kwoty_podatki": "zł 17",
        "opis_pozycji": "1) Protestacja sław. Wojciecha Młotkowskiego [Młotkowski], mieszczanina urzędowskiego, przeciw Żydowi o dług zł 17 i bezprawne zajęcie 10 sztuk bydła od Marcina Odrzywolskiego [Odrzywolski] przy udziale szlachcica Jakuba Lutowskiego [Lutowski]. 2) 19 IV 1724 (Feria 4ta post Festa Resurrectionis Christi): protestacja uczciwego Gabryela Hendla [Hendel] z małżonką [Hendlowa] przeciw żołnierzowi, który we wtorek w rynku przed własnym jej domem skopał ją i potłukł z dzieckiem na ręku (siniaki na prawej ręce, goleni i biodrze).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Personaliter stanąwszy Sław. Woyciech Młotkowski [Młotkowski] mieszczanin Urzędowski ktory swego małżonka ustępney maiącego długu na Żyda w Leskowicach z Sobotą na zł siedemnaście Saponow za nieprzyznanie tego ktory się nie chciał przyznać kradzieży ktorą czynił u złodzieia y w takie do siebie protestanta wprowadził, będąc pierwszym kozłem ktory miał protestant za to zaaresztował reiestr Laskowicza aby się protestant z nim mógł porachować y ugody według karty protestantowi należącej, tenże Żyd nieuczyniwszy shaty zamiast ugody konfuzyą nakarmił y na szlachtę z tym Żydem przyszedłszy temi słowy mówiąc że my za areszt nie przyimuiemy y nie słuchamy wygnali 10 bydła ktore to aresztowano od Marcina Odrzywolskiego [Odrzywolski] tego ktory to szlachcic Jegomość Pan Jakub Lutowski [Lutowski] y z drugiej strony niewiedząc natury skargi naszej zkonfundowali.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festa Solemnia Resurrectionis Christi Proxima 1724 Ano [19 IV 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Gabryel Hendel [Hendel] y z Małżonką swoią [Hendlowa] solenniter protestował przeciw żołnierzowi ktory protestantkę przed iey własnym domem publice na rynku w dzień wtorkowy nogami skopał, dziecię na ręku maiącą w rękę prawą wyszarpnął aż ręka na obydwu stronach zasiniała, na nodze prawey goleń sina y na biodrze protestantkę uciemiężył."
        ),
        "uwagi": "Paginacja 141 u góry i u dołu. Kontynuacja sprawy pobicia Gabryelowej Hendlowej na skanach #287–#288.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 287,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 141v",
        "data_rok": "1724",
        "data_szczegolowa": "21 IV 1724",
        "kategoria": "Inkwizycje i wojsko",
        "osoby_i_podmioty": "Paweł Jedencarz [Jedencarz]; Jakub Boroń [Boroń]; Andrzej Strzelecki [Strzelecki]; Icek Dawidowicz [Icek Dawidowicz]; Gabryel Hendel [Hendel]; Dawid Chaimowicz [Dawid Chaimowicz]; Gabryelowa Hendlowa [Hendlowa]",
        "kwoty_podatki": "talarów bitych 11; fl. 10–11",
        "opis_pozycji": "21 IV 1724 (Feria 6ta post Festa Resurrectionis Christi): 1) inkwizycja z instancji Pawła Jedencarza [Jedencarz] o białą klacz kupioną w Beresteczku od żołnierza za 11 talarów bitych przed trzema i pół laty — zeznają Jakub Boroń [Boroń], Andrzej Strzelecki [Strzelecki] i niewierny Icek Dawidowicz [Icek Dawidowicz]; 2) początek inkwizycji na instancję sław. Gabryela Hendla [Hendel] o pobicie jego żony [Hendlowa] — zeznaje niewierny Dawid Chaimowicz [Dawid Chaimowicz].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta post Festa Solemnia Resurrectionis Christi Proxima 1724 [21 IV 1724].\n"
            "Na instancyą Pawła Jedencarza [Jedencarz] wysłuchana inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Uczciwy Jakub Boron [Boroń] sub juramento hac formalia recognovit: iż klacz biała kupiona iest w Beresteczku od żołnierza za talerow bitych Nro 11, że sobie upiłszy miał był z żołnierzem od ktorego tę klacz na konia ktory nie chciał od koni chodzić, ten żołnierz przyszedł y konia z izby przyprowadził skolawił y konia tego oddawał nazad Pawłowi y przy dekrecie co wszystek był mówiąc do Pawła że jeżeli chcecie to iey zapłaćcie pieniędzmi a konia swego nazad weźcie, temu iusz iest lat połczwarta iako ta klacz kupiona iest, ktory testis przysiągł in hanc juramenti rotham iako ta klacz kupiona w beresteczku.\n"
            "2dus Testis Andrzej Strzelecki [Strzelecki] sub juramento hac formalia recognovit: iż służąc przy dworze roku niemal się omylił, o tę klacz iusz ią zastał u Pawła y nie przy mnie ta klacz kupiona.\n"
            "3tius Testis Niewierny Jcek Dawidowicz [Icek Dawidowicz] hac formalia recognovit: iż ia tę kobyłę sam zapłaciłem w Beresteczku za ktorą dałem nie pamiętam dobrze albo fl. 10 talerow bitych albo fl. 11 bo temu iusz iest lat połczwarta.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Sław. Gabryela Hendela [Hendel] wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Niewierny Dawid Chaimowicz [Dawid Chaimowicz] tacto pectore hac formalia recognovit: iż ia przyszedłem do kowala po robotę y niezastawszy kowala wyszedłszy przed sienią stał się hałas iam wybiegł razem z hatłasem iem widział że uderzył żołnierz Gabryelową [Hendlowa] nogą czy ręką czy w gębę nie mogłem dojrzeć..."
        ),
        "uwagi": "Wzmianka o jarmarku w Beresteczku i obiegu talarów bitych.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 288,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 142r (pag. 142)",
        "data_rok": "1724",
        "data_szczegolowa": "21 IV 1724",
        "kategoria": "Inkwizycje i bójki",
        "osoby_i_podmioty": "Gabryelowa Hendlowa [Hendlowa]; Antoni Słupski [Słupski]; Zoruchowa [Zoruchowa]; Antoniowa Słupska [Słupska]; Hańka [Hańka]; Zieleniarz [Zieleniarz]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Zeznania Antoniego Słupskiego [Słupski] i jego żony Antoniowej Słupskiej [Słupska] o zajściu przed gospodą Zoruchowej [Zoruchowa], gdzie kowalka Gabryelowa Hendlowa [Hendlowa] (szukająca dziecka i służącej Hańki [Hańka]) wdała się w awanturę z żołnierzami, została skopana w sieni i w izbie, a pobita uciekała przez rynek od Zieleniarza [Zieleniarz].",
        "transkrypcja": (
            "...żeby dała Gabryelowa [Hendlowa] żołnierzowi w gębę. Sub Eodem.\n"
            "Secundus Testis Uczciwy Antoni Słupski [Słupski] sub juramento hac formalia recognovit: iż ia to widziałem rozepchnięcie Gabryelowa kowalowa do Zoruchowey [Zoruchowa] y usiadła na ławie po swą dziewkę służebną y po dziecię tego nie słyszał co tam rzekł kowalce aż się aresztował aż nic do zdaleka sobie usiadła, a w tym prętko wyszła z izby, żołnierzow było dwoch we wrotach stojących wychodząc z izby to widział że żołnierz stał we wrotach tedy kowalowa przyszedłszy z domu swoie dziecię z ręku pisnęła to rzekła żołnierzowi poczekay skurwy synu będziesz miał plag ogarowanie dnia iutrzeyszego od Pana Chorążego, to słowo od niey usłyszawszy pociągnął się za nią żołnierz przed iey sień y nogą ią kopnął, a ona go zaś w gębę, po tym zaś żołnierze konfundowała temi słowami powróciwszy się powtore żołnierz do niey uderzył kopał ią nogą w tym poszedłem do domu nie wiem co się tam po tym działo.\n"
            "3tius Testis Uczciwa Antoniowa Słupska [Słupska] sub juramento hac formalia recognovit: iż ia w rynku siedząc u Zoruchowey [Zoruchowa] przyszła kowalka po dziecię swoie y siadła sobie żałuiąc na to piąty swym poczęsto łaiąc y odeszła, po drugi raz przyszedłszy do izby cała kowalka po piąty a tu rzekła służącey Hance [Hańka] w tym pędem chowawszy w izbie wychodzi z izby żołnierz skoczywszy uchwycił ią w progu za rękę powtore ią prosił a ona krzykowała poniewieraiąc zeby nie chcąc pić tey wódki ubat iey aż pić poczęła y wstan na ziemi martwą widziałam że ią nogą kopał a mysz toże kowalki biegł przez rynek od Zieleniarza [Zieleniarz]."
        ),
        "uwagi": "Szczegółowy opis awantury w rynku kraśnickim przed gospodą Zoruchowej; ten sam dokument powtórzono na skanie #289.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 289,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 142r (pag. 142) — dublet",
        "data_rok": "1724",
        "data_szczegolowa": "21 IV 1724",
        "kategoria": "Kodykologia / dublet skanu #288",
        "osoby_i_podmioty": "Gabryelowa Hendlowa [Hendlowa]; Antoni Słupski [Słupski]; Zoruchowa [Zoruchowa]; Antoniowa Słupska [Słupska]; Hańka [Hańka]; Zieleniarz [Zieleniarz]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Techniczny dublet fotograficzny karty fol. 142r (pag. 142), identyczny pod względem treści ze skanem #288 (zeznania Antoniego Słupskiego [Słupski] i Antoniowej Słupskiej [Słupska] w sprawie pobicia Gabryelowej Hendlowej [Hendlowa]).",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 142r ze skanu #288 — powtórne ujęcie zeznań Antoniego Słupskiego [Słupski] i Antoniowej Słupskiej [Słupska] w sprawie Gabryelowej Hendlowej [Hendlowa], gospody Zoruchowej [Zoruchowa], Hańki [Hańka] i Zieleniarza [Zieleniarz].]"
        ),
        "uwagi": "Powtórzone zdjęcie mikrofilmowe tej samej karty (identyczne plamy i cyfry paginacji 142).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 290,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 142v",
        "data_rok": "1724",
        "data_szczegolowa": "21 IV – 4 V 1724",
        "kategoria": "Nieruchomości i urzędy miejskie",
        "osoby_i_podmioty": "Jakub Boroń [Boroń]; Paweł Jedencarz [Jedencarz]; Jan Szafarczyk [Szafarczyk]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Barankowicz [Barankowicz]; Adam Potokowicz [Potokowicz]; Andrzej Sadowski [Sadowski]; Marianna Moskiewiczowa [Marianna Moskiewiczowa]; Mikołaj Okoń [Okoń]; Jan Kowalik [Kowalik]; Zoruchowa [Zoruchowa]; Piotr Potokowski [Potokowski]; Michał Gnat [Gnat]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Przysięga Jakuba Boronia [Boroń] i Jana Szafarczyka [Szafarczyk] na Pawła Jedencarza [Jedencarz] o obelgę słowną wobec sędziów miejskich. 2) Intromisja placu hadaśkiego pod murem przy Bramie Lubelskiej (4 x 10 x 9 łokci) przez deputowanych: Szymona Stankiewicza [Szymon Stankiewicz], Jana Barankowicza [Barankowicz], Adama Potokowicza [Potokowicz] i pisarza Andrzeja Sadowskiego [Sadowski]. 3) 4 V 1724: sekwestr pieniędzy przez Mariannę Moskiewiczową [Marianna Moskiewiczowa] u Mikołaja Okonia [Okoń] za grunt Jana Kowalika [Kowalik] i dług Zoruchowej [Zoruchowa]. 4) Spór burmistrza Szymona Stankiewicza [Szymon Stankiewicz] z Piotrem Potokowskim [Potokowski] o kamienicę z browarem (deputowani Mikołaj Okoń [Okoń] i Michał Gnat [Gnat]).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Uciwy Jakub Boron [Boroń] będąc przysięgły miastu y swey przysiędze zadość czyniąc dobrego będąc obyczaiu na niego publice na rynku wołaiącego Pawła Jedencarza [Jedencarz] furmana takiemi słowy: co mi to za sędziowie na takich lepsey by im pastuchy za świniami chodzić, zaświadczył iako oni.\n"
            "Jan Szafarczyk [Szafarczyk] powtore to zeznał że te słowa słyszał. Sub Eodem Actu.\n\n"
            "Intromissia placu Hadaskiego pod murem leżącego przy Bramie Lubelskiey y wymierzonego: od muru na łokci dobrey miary cztery, wzdłuż na łokci Nro 10, wszerz na łokci Nro 9 na ktorą intromissyą byli deputowani Sław. Szymon Stankiewicz [Szymon Stankiewicz] B.D., Sław. Jan Barankowicz [Barankowicz] P., Sław. Adam Potokowicz [Potokowicz] D., Andrzej Sadowski [Sadowski] Pisarz.\n\n"
            "Actum Coram Officio Composito Feria 5ta post Festum Inventionis S. Crucis Proxima Anno 1724 [4 V 1724].\n"
            "Niewierna Marianna Moskiewiczowa [Marianna Moskiewiczowa] aresztowała pieniądze u Sław. Mikołaia Okonia [Okoń] za grunt Uciwego Jana Kowalika [Kowalik] na ktorym ma mieć dług Niewierna Zoruchowa [Zoruchowa], ktore pieniądze maią być w sekwestrze u Sław. Mikołaia Okonia aż w sprawie między nią a Mikołaiem Okoniem nastąpi koniec prawny, a który wielki szacunek.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie między Sław. Szymonem Stankiewiczem [Szymon Stankiewicz] Burmistrzem a Sław. Piotrem Potokowskim [Potokowski] oto ratione browaru na kamienicy z mielcu będącey ktora iest po śp. bracie zostawiony, ktorą sprawę wypisał sędzia z Lublina z pomienionego testamentu puste leżał ktory bez testamentu iest, kto w to wchodził. Sąd ninieyszy sprawy między stronami wysłuchawszy te differencye bez żadnej krzywdy deputował do tego sporu na dzień jutrzeyszy ławnikow Mikołaia Okonia [Okoń] ławnika y Uciwego Michała Gnata [Gnat]."
        ),
        "uwagi": "Dokładny wymiar placu przy Bramie Lubelskiej (4 x 10 x 9 łokci) oraz pełna obsada komisji urzędniczej z pisarzem Andrzejem Sadowskim.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 291,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 143r (pag. 143)",
        "data_rok": "1724",
        "data_szczegolowa": "4 V 1724",
        "kategoria": "Spory majątkowe i obyczajowe",
        "osoby_i_podmioty": "Kazimierz Zysk [Zysk]; Kazimierz Głowiński [Głowiński]; Piotr Mularz [Mularz]; Piotr Żakowicz [Żakowicz]",
        "kwoty_podatki": "zł 6",
        "opis_pozycji": "1) Wyrok w sprawie browaru z udziałem Kazimierza Zyska [Zysk] (nakaz naprawy browaru i zapłaty zł 6). 2) Inkwizycja z instancji Piotra Mularza [Mularz] (Piotra Żakowicza [Żakowicz]) przeciw cieśli Kazimierzowi Głowińskiemu [Głowiński] o rozgłaszanie po pijanemu, iż żyje bez ślubu kościelnego, oraz o pobyt w Bełżycach i Janowcu, gdzie zrodziła się jego córka.",
        "transkrypcja": (
            "...na Kazimierza Zyska [Zysk] Sław. Sędziego, więc Sąd wyrozumiawszy nakazuie ażeby według sporu kamienice ten browar ratował y naprawił y tym trzymał a potem zaś komu dać Bog doczekać aby Aktor tey ma połowę tego browaru pieca nowego a po prawey drugiey Bog dawney iego nawozu legwantury chciał po prawey trzymać na potym a z pospolitych browarow powinien będzie Aktorowi zapłacić zł 6. Actum ut supra y obie kontentowały się.\n\n"
            "Sub Eodem Actu.\n"
            "Będąc przypozwany przed Sąd ninieyszy Uciwy Kazimierz Głowinski [Głowiński] cieśla na inkwizycyą Uciwego Piotra Mularza [Mularz] ob ratione słow mowiących po piiach przy ludziach ktory to Kazimierz Głowiński słyszał naprzod mówiąc po piiach że bez ślubu żyią, te słowa przyszły do niego żona iego z tegoż to baie one słowa rzekł: bodaj na dziadku niech żyią, a mnie nie miała żona iam z nią ślubu nie brał tylko gdzie się obrócę ona za mną chodzi nie wiem po co byłem w Bełżycach przyszła za mną y gdzie się obrócę to chodzi za mną. I tam tego samego dnia po tym po trzeźwu mówił te słowa kiedy się piiąc umieli zdmychami y rzekł: boprawda nie iest moia żona ten diabeł Kulawy a to żyię za nią a z żoną byłem u niego ciesienia pytać go gdzieś się z sobą ślub brali odpowiedział mi w kaliskiey oficie.\n\n"
            "Sub Eodem.\n"
            "Uciwy Piotr Zakowicz [Żakowicz] Mularz będąc przypozwany z dzieciną ktory był pytany gdzie się żenił odpowiedział że z Kucharówną mieszkaiąc żoną nie mam z kamieńczyka nie miał będę z obrządkami ślub brali z nią a żoną nie mam iey po wielkiey złey powieści ożeniłem się teyże kampanii ona iest z widziecką z Janowca mian się rodził ołtarz y ta dziewczynka ze mną iest spłodzona zrodziła się w Janowcu."
        ),
        "uwagi": "Paginacja 143 u góry i u dołu. Wzmianki o Bełżycach i Janowcu w sprawach rzemieślników kraśnickich.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 292,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 143v",
        "data_rok": "1724",
        "data_szczegolowa": "10 V 1724",
        "kategoria": "Spadki i nieruchomości",
        "osoby_i_podmioty": "Piotr Chrapowicki [Chrapowicki]; Jan Sęp [Sęp]; Zwardziewka [Zwardziewka]; Jakubowa Boruniowa [Boruniowa]; Marcin Sępa [Sępa]; Marcin Cwoka [Cwoka]; Szymon Młynarczyk [Młynarczyk]; Anna Młynarczykowa [Młynarczykowa]; Wojciech Kawka [Kawka]; Katarzyna Grymkówna [Grymkówna]",
        "kwoty_podatki": "zł 47; zł 13; zł 6 gr 20; zł 66 gr 20; zł 16; zł 45; zł 20; zł 25",
        "opis_pozycji": "10 V 1724 (Feria 4ta post Festum S. Stanislai Episcopi): 1) sprawa ks. Piotra Chrapowickiego [Chrapowicki], kaznodziei i pełnomocnika klasztoru kraśnickiego, przeciw Janowi Sępowi [Sęp] (zł 47), Zwardziewce [Zwardziewka] (zł 13) i Jakubowej Boruniowej [Boruniowa] (zł 6 gr 20) o długi po nieboszczyku Marcinie Sępie [Sępa] (łącznie zł 66 gr 20 legowane na Msze św. oraz zł 16 za krówkę u Marcina Cwoki [Cwoka]); 2) sprzedaż części roli Młynarczykowskiej przez Szymona Młynarczyka [Młynarczyk] i Annę Młynarczykową [Młynarczykowa] na rzecz Wojciecha Kawki [Kawka] i Katarzyny Grymkówny [Grymkówna] za zł 45 (zł 20 od razu, zł 25 po św. Janie).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 4ta post Festum Sancti Stanislai Episcopi Proxima 1724 Ano [10 V 1724].\n"
            "W sprawie y Akcyi między Jmcią Xdzem Piotrem Chrapowickim [Chrapowicki] Kaznodzieią Plenipotentem Klasztoru Krasnickiego a Pozwanemi U. Janem Sępem [Sęp] U. Zwardziewką [Zwardziewka] y U. Jakubową Boruniową [Boruniowa] oto ratione długu ktory zaciągnęli Pozwani u Nieboszczyka Mar. Sępy [Sępa] ktorego to długu zaciągnął Brat Nieboszczyka Jan Sęp [Sęp] zł 47, Zwardziewka zł 13, Jakubowa Boruniowa zł 6 gr 20 co uczyni wszystkiego długu zł 66 gr 20, ten zaś dług iest legowany na Msze Św. za wszystkich duszę zmarłych y iegoż. Krówka zaś na pusc na łaskę nisko y nieżyły na pogrzeb wzięta Małżonka Nieboszczyka u Marcina Cwoki [Cwoka] zł 16 do ktorey krówki iest naybliższą Sukcessorką iako po stryiu swym ktora się obligowała według rady Obrad za Nieboszczyka y reszta co to iest oddać, w tey sprawie daie się dylacyi wszystkim Pozwanym do piątku blisko przyszłego aby po trzeźwu stawali.\n\n"
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Szymon Młynarczyk [Młynarczyk] y Anna Młynarczykowa [Młynarczykowa] y Uciwy Woyciech Kawka [Kawka] y Katarzyna Grymkówna [Grymkówna] Małżonkowie, ciż Małżonkowie zgodzili się na część roli nazwaney Młynarczykowska za złotych Nro 45, przy ktorym targu było mężow tak wiele tylko przy kupnie położyli. Oddali na ten targ Sukcessorce złotych Nro 20, drugie zaś złotych Nro 25 obliguią się oddać Woyciech Kawka y Katarzyna Grymkówna Małżonkowie po jarmarku blisko przyszłym Swiętego Jana Chrzciciela w roku ninieyszym 1724 przy czym co sukcessor każdowy dać wolny intromissyi y Katarzynie Grymkowney wolności przypuszczać..."
        ),
        "uwagi": "Rozliczenie spadku po Marcinie Sępie i legatu mszalnego oraz kontrakt sprzedaży roli Młynarczykowskiej.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 293,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 144r (pag. 144)",
        "data_rok": "1724",
        "data_szczegolowa": "12 V 1724",
        "kategoria": "Nieruchomości i długi",
        "osoby_i_podmioty": "Anna Młynarczykowa [Młynarczykowa]; Wojciech Kawka [Kawka]; Katarzyna Grymkówna [Grymkówna]; Jakub Giziński [Giziński]; Szymon Stankiewicz [Szymon Stankiewicz]; Jan Barankowicz [Barankowicz]; Mikołaj Okoń [Okoń]; Andrzej Sadowski [Sadowski]; Paweł Mazurek [Mazurek]; Maryanna [Maryanna]; Konwent Kraśnicki [Konwent Kraśnicki]; Jakubowa Kominiarska [Kominiarska]; Marcin Sępa [Sępa]",
        "kwoty_podatki": "zł 15 (po zł 5); zł 60; zł 6 gr 20; zł 3; zł 3 gr 20",
        "opis_pozycji": "12 V 1724 (Feria 6ta post Festum S. Stanislai): 1) podział grzywien zł 15 (po zł 5 na kościół, dwór i sąd); 2) intromisja roli Młynarczykowskiej sprzedanej przez Annę Młynarczykową [Młynarczykowa] małżonkom Wojciechowi Kawce [Kawka] i Katarzynie Grymkównie [Grymkówna] za zł 60 przy urzędnikach Jakubie Gizińskim [Giziński], Szymonie Stankiewiczu [Szymon Stankiewicz], Janie Barankowiczu [Barankowicz], Mikołaju Okoniu [Okoń] i Andrzeju Sadowskim [Sadowski]; 3) sprawa Pawła Mazurka [Mazurek] przeciw Maryannie [Maryanna] o dług za kobyłę (dylacja do powrotu syna ze Gdańska); 4) wyrok w sprawie Konwentu Kraśnickiego [Konwent Kraśnicki] przeciw Jakubowej Kominiarskiej [Kominiarska] o dług zł 6 gr 20 po zmarłym Marcinie Sępie [Sępa].",
        "transkrypcja": (
            "Składaią się grzywien zł 15 ktore grzywny tak się dzielić maią: na Kościół zł 5, Dworowi zł 5, Sądowi zł 5.\n\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sancti Stanislai Episcopi et Martiris 1724 [12 V 1724].\n"
            "Intromissya części roli nazwaney Młynarczykowska ktorą część roli przedała U. Anna Młynarczykowa [Młynarczykowa] Uciwemu Woyciechowi Kawce [Kawka] y Katarzynie Grymkowney [Grymkówna] Małżonkom y ich Sukcessorom za summę polskich złotych in currenti moneta w złoty po gr 30 rachuiąc za złotych Nro 60, na ktorey intromissyi byli Sławetni Jakub Gizinski [Giziński], Szymon Stankiewicz [Szymon Stankiewicz] Burmistrz, Jan Barankowicz [Barankowicz] Podwoyci, Sław. Mikołay Okon [Okoń] Ławnik, Andrzej Sadowski [Sadowski] Pisarz.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria 6ta post Festum Sancti Stanislai Proxima 1724 Ano [12 V 1724].\n"
            "W sprawie y Akcyi między Uciwym Pawłem Mazurkiem [Mazurek] Aktorem a Pozwanym Uciwym Maryanną Żydówką [Maryanna] o dług ktory dług winni Pozwani J.M. Panu Dzierżawcy za co zaś dług Aktorowi za kobyłę do dworu Aktorowi za to i że to zań że syn Pozwanego był we dworze ale zapozwanym nie przyznał, daie się dylacyi obuma stronom do powrotu syna iego ze Gdańska iak się powróci aby Pozwany oddał żonie syna y corkę. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Ich Mościami Xiężą Konwentu Krasnickiego [Konwent Kraśnicki] Aktorami a Pozwaną Jakubową Kominiarską [Kominiarska] oto ratione długu zł 6 gr 20 ktorych wypożyczyła u nieboszczyka Marcina Sępy [Sępa] z tych zł 6 gr 20 wyznała Pozwana zł 3 za zasiewek pola iego co zasiewał nieboszczyk za te dwie raty złotych 3 gr 20 aby Pozwana oddała od soboty dzisiejszey za tydzień do rąk Jmci Xdza Kaznodziei..."
        ),
        "uwagi": "Paginacja 144 u góry i u dołu. Wzmianka o podróży handlowej do Gdańska i przeliczniku złotego polskiego po 30 groszy.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 294,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 144v",
        "data_rok": "1724",
        "data_szczegolowa": "12 V 1724",
        "kategoria": "Spadki i nieruchomości",
        "osoby_i_podmioty": "Zwardziewka [Zwardziewka]; Marcin Sępa [Sępa]; Marcin Cwoka [Cwoka]; Piasecki [Piasecki]; Wojciech Pakan [Pakan]; Jan Sęp [Sęp]; Kazimierz Chmurowicz [Chmurowicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]",
        "kwoty_podatki": "zł 13; zł 7 (po zł 3 gr 15); zł 16; zł 47 (zł 20 + zł 27)",
        "opis_pozycji": "1) Wyrok obniżający dług Zwardziewki [Zwardziewka] po Marcinie Sępie [Sępa] z zł 13 do zł 7 (ze względu na ubóstwo) w dwóch ratach dla ks. kaznodziei. 2) Sprawa Marcina Cwoki [Cwoka] o jałówkę (zł 16) na Msze św. po żonie — interwencja szlachetnego Piaseckiego [Piasecki] i ławnika Wojciecha Pakana [Pakan]. 3) Wyrok na Jana Sępa [Sęp] o spłatę zł 47 legowanych na Msze św. w dwóch ratach (na św. Jana zł 20 i na Trzech Króli 1725 r. zł 27). 4) Intromisja ogrodu Torowskiego za Bramą Krakowską między miedzami Kazimierza Chmurowicza [Chmurowicz] i Wawrzyńca Pilaszkowicza [Pilaszkowicz].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W teyże sprawie oto ratione długu złotych Nro 13 ktorych zapożyczyła Zwardziewka [Zwardziewka] u Nieboszczyka Mar. Sępy [Sępa] lubo się Pozwana wymawia że nie winna nieboszczykowi ale z swiadectwa pokazało się iż iest winna. Więc uważaiąc na iey ubóstwo dzieie per medium aby oddała złotych siedem oradwie racie: złotych Nro 3 gr 15 od niedzieli przyszłey za tydzień, drugą zaś ratę zł 3 gr 15 na Świątki w tym roku, ktore pieniądze aby Pozwana oddała do rąk Jmci Xdza Kaznodziei.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie według affektacyi nieboszczyka Marcina Sępy [Sępa] aby jałówka pobiła zostać na Msze Święte za duszę zmarłych y iego samego gdyże przy śmierci tak dysponował aby ią sprzedać. Więc że nie naybliższym sukcessorem Marcin Cwoka [Cwoka] po swey żonie Bratuwie Nieboszczykowskiey y iusz dali na pogrzeb sukcessorowie kroć odnieśli teyże jałówki złotych Nro 16. Więc Sąd ninieyszy za którą sprawę z strony szlach. Pan Piasecki [Piasecki] y sław. Woyciech Pakan [Pakan] Ławnik okazyiami prosili, więc aby to...\n\n"
            "W tey sprawie oto ratione długu zł Nro 47 ktorych zapożyczył Uciwy Jan Sęp [Sęp] u Nieboszczyka Mar. Sępy [Sępa] ktory dług legował Nieboszczyk na Msze święte za duszę pierwszych y samego swoią własną ktorych złotych 47 Uciwy Jan Sęp przyznaie że zapożyczył. Sąd ninieyszy uważaiąc sprawę y one zruinowawszy nakazuie aby te złotych 47 przyznane Uciwy Jan Sęp ratami wypłacił dwiema pierwszą ratę na Swięty Jan złotych Nro 20, drugą zaś ratę na Swięto Swiętych Trzech Krolow w roku da Bog przyszłym 1725 złotych Nro 27 do rąk Jmci Xdza Kaznodziei iako exekutora by oddawał.\n\n"
            "Sub Eodem Actu.\n"
            "Intromissya Ogrodka nazwanego Torowski za Bramą Krakowską leżącego między miedzami Kazimierza Chmurowicza [Chmurowicz] z jednej strony, Sław. Waw. Pilaszkowicza [Pilaszkowicz] na ktorym to ogrodeczku..."
        ),
        "uwagi": "Ostatni wpis o ogrodzie Torowskim przechodzi na fol. 145r (skan #295).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 295,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 145r (pag. 145)",
        "data_rok": "1724",
        "data_szczegolowa": "19 V 1724",
        "kategoria": "Nieruchomości i kradzieże",
        "osoby_i_podmioty": "Torowa Babka [Torowa Babka]; Andrzej Sadowski [Sadowski]; Benedykt Strzałkowski [Strzałkowski]; Maryanna Wodnicka [Wodnicka]; Szymon Stankiewicz [Szymon Stankiewicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Jan Barankowicz [Barankowicz]; Walenty Dub [Dub]; Herszek Laybusiowicz [Herszek Laybusiowicz]; Leśniczy [Leśniczy]",
        "kwoty_podatki": "zł 12; zł 36; zł 14 gr 10; zł 15 tynfów",
        "opis_pozycji": "1) Dokończenie intromisji ogrodu Torowskiego (spłata długu zł 12 przez pisarza Andrzeja Sadowskiego [Sadowski] dla Torowej Babki [Torowa Babka] oraz sprzedaż ogrodu Benedyktowi Strzałkowskiemu [Strzałkowski] i Maryannie Wodnickiej [Wodnicka] za zł 36 przy komisarzach Szymonie Stankiewiczu [Szymon Stankiewicz], Wawrzyńcu Pilaszkowiczu [Pilaszkowicz] i Janie Barankowiczu [Barankowicz]). 2) 19 V 1724: inkwizycja z instancji Walentego Dubia [Dub] ze wsi Stróży o kradzież zł 15 tynfów w gospodzie niewiernego Herszka Laybusiowicza [Herszek Laybusiowicz], gdzie nocowało trzech szlachciców, w tym niejaki Jan Leśniczy [Leśniczy].",
        "transkrypcja": (
            "...dług miała Torowa Babka [Torowa Babka] zapisałem złotych Nro 12 więc ten dług wypłacił Andrzej Sadowski [Sadowski] Babce sprzedawszy ten Ogrodek Uciwemu Benedyktowi Strzałkowskiemu [Strzałkowski] y Maryannie Wodnickiey [Wodnicka] Małżonkom y ich Sukcessorom za summę złotych Nro 36 dico Trzydzieści y sześć w monecie w ktory nie idący w żołdy złoty rachuiąc po gr Nro 30 na ktorą intromissyą było Deputowanych Sław. Szymon Stankiewicz [Szymon Stankiewicz], Wawrzyniec Pilaszkowicz [Pilaszkowicz], Jan Barankowicz [Barankowicz] Podwoyci, Andrzej Sadowski [Sadowski] Pisarz.\n\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante Dominicam Quintam ante Pentecosten 1724 [19 V 1724].\n"
            "Na instancyą Pracowitego Walentego Dubia [Dub] ze wsi Stroży wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Niewierny Herszek Laybusiowicz [Herszek Laybusiowicz] Obywatel Krasnicki tacto pectore hac formalia recognovit: iż nocuiąc u mnie szlachty trzech y przy nich nocował także ten człowiek co mu zginęły pieniądze a ten człowiek na izbie przez noc nie spał tylko dwody kazał sobie dać półkwarterek gorzałki y położył się na stole na ręku z temi pieniądzmi, złoty odebrał zł Nro 14 gr 10 od Pana Leśniczego [Leśniczy] a dał mi był do schowania zł Nro 15 tynfow Panu Leśniczemu szlachta poszli do mszy czy do Cyrulika czy tam gdzie in indziey tego niewiem niedługo zostało tylko ten Pan Leśniczy ten człek co mu pieniądze zginęły y dwoch ludzi piiących z rana siedzieli y z temi iachali. Ja iako gospodarz patrzeć na ten czas mówiłem z komory naten czas wychodzilem tom widział że ten Pan Leśniczy szeptał koło tego człeka bo się schylił do niego y rzekomo tego chłopa kanonki zaćmił potym za niego zaś tego człowieka w rękę upuściwszy ten się pomacawszy pieniędzy niemasz..."
        ),
        "uwagi": "Paginacja 145 u góry i u dołu. Dalszy ciąg zeznań Herszka Laybusiowicza na skanie #296.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 296,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 145v",
        "data_rok": "1724",
        "data_szczegolowa": "19 V – 22 V 1724",
        "kategoria": "Obdukcje i obraza sądu",
        "osoby_i_podmioty": "Leśniczy [Leśniczy]; Barbara Decykowa [Decykowa]; Stanisław Pyzik [Pyzik]; Paweł Jedencarz [Jedencarz]; Andrzej Śmigura [Śmigura]; Szymon Kankowicz [Kankowicz]",
        "kwoty_podatki": "4 funty wosku; grzywien 6",
        "opis_pozycji": "1) Dokończenie zeznań o Janie Leśniczym [Leśniczy]. 2) 19 V 1724: obdukcja pobicia uczciwej Barbary Decykowej [Decykowa] z obwinieniem Stanisława Pyzika [Pyzik]. 3) Wyrok na Pawła Jedencarza [Jedencarz] za zniewagę panów radnych („żeby mnie lepiej świniarze osądzili”) — kara 4 funtów wosku (2 do zakrystii, 2 do kaplicy NMP), 6 grzywien nieodpuszczonych i publiczne przeproszenie. 4) 22 V 1724: obdukcja rany głowy uczciwego Andrzeja Śmigury [Śmigura] od Szymona Kankowicza [Kankowicz].",
        "transkrypcja": (
            "...potym chciał tenże Jan Leśniczy [Leśniczy] puść tych szlachty szukać a iam rzekł do niego Mospanie nie chodź Wasze do Waszci nie puszczę bo ten człek co śpi ma pieniądze u siebie a nie było nikogo bliskiego przy nim tylko Wasze, więc pomacay go Wasze czy ma pieniądze czy nie a w tym obudziłem go y spytałem czy masz pieniądze czy nie ten się pomacawszy począł narzekać.\n\n"
            "Actum Coram Officio Composito Feria 6ta ante Dominicam Quintam post Festa Solemnia Resurrectionis Christi Proxima 1724 Ano [19 V 1724].\n"
            "Obductio razow pobitych sędziom Uciwey Barbarowey Decykowey [Decykowa] ktora pokazała takowe razy: na lewey ręce dwa razy uderzonych od ktorych razow ręka od łokcia aż do pięści opuchła y krwią zaszła temu pobiciu daie winę Stanisławowi Pyzikowi [Pyzik].\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sław. Panami Urzędami Aktorami a Pozwanym Pawłem Jedencarzem [Jedencarz] oto ratione słow nieuczciwych ktore Pozwany mowil iako się z swiadectwa na niego pokazało przeciwko Panom Radnym temi słowami: żeby mnie lepiej świniarze osądzili iako oni. Sąd ninieyszy za tę winę nakazuie aby Pozwany dał wosku funtow cztery: do zakrystyi dwa, do kaplicy NMP dwie, drugie dwulew grzywien Nro 6 nieodpuszczonych ktore grzywny aby Pozwany zaraz oddał y solenniter Ich Mościow Panow Radnych przeprosił.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da post Festum s. Dominici Stante ante Pentecosten Proxima 1724 Ano [22 V 1724].\n"
            "Obductio razu uderzonego laską Uciwego Andrzeia Smigury [Śmigura] w głowę ktory raz wzdłuż iest na paznogieć od tego razu uderzonego krwią oblana głowa nad okiem temu zabiciu daie winę Sław. Szymonowi Kankowiczowi [Kankowicz]."
        ),
        "uwagi": "Surowa kara grzywien i wosku kościelnego za obrazę urzędników miejskich.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 297,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 146r (pag. 146)",
        "data_rok": "1724",
        "data_szczegolowa": "22 V 1724",
        "kategoria": "Protestacje i inkwizycje",
        "osoby_i_podmioty": "Szymon Kankowicz [Kankowicz]; Andrzej Śmigura [Śmigura]; Bartosz Decyk [Decyk]; Marcinowa Wardzycha [Wardzycha]; Pyzikowa [Pyzikowa]; Wojciechowa Wardzycha [Wardzycha]; Barbara Decykowa [Decykowa]; Augustynowa [Augustynowa]; Stanisław Pyzik [Pyzik]; Wojciechowa Jardzykowa [Jardzykowa]",
        "kwoty_podatki": "—",
        "opis_pozycji": "22 V 1724: 1) protestacja sław. Szymona Kankowicza [Kankowicz] z małżonką przeciw Andrzejowi Śmigurze [Śmigura] z małżonką o obelgi („moskiewsko kurwo, włączyłaś się z Moskalami”); 2) dylacja dla obu stron na świadków; 3) inkwizycja z instancji Bartosza Decyka [Decyk] w sprawie pobicia Barbary Decykowej [Decykowa] — zeznania Marcinowej Wardzychy [Wardzycha], Wojciechowej Wardzychy [Wardzycha] i Wojciechowej Jardzykowej [Jardzykowa] o bójce z Pyzikową [Pyzikowa], rozwadzaniu przez Augustynową [Augustynowa] i biciu laską przez Stanisława Pyzika [Pyzik].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Szymon Kankowicz [Kankowicz] y z Małżonką swoią solenniter się protestowali przeciw Uciwemu Andrzejowi Smigurze [Śmigura] y Małżonce iego iż oni zapomniawszy boiaźni Bożey y miłości bliźniego słowami nieuczciwemi protestantkę znieważyli: ty moskiewsko kurwo włączyłaś się z Moskalami.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Sław. Szymonem Kankowiczem [Kankowicz] z Małżonką iego Aktorami a Uciwym Andrzeiem Smigurą [Śmigura] y Małżonką iego oto ratione publiki y słow nieuczciwych Małżonce zadanych. Aktora w tey sprawie daie się dylacyi do środy blisko przyszłey aby swiadectwo stawali z obu stron, Aktor ieżeli tego małżonki publikowali a Pozwani zaś na to aby swiadectwo stawali iako Aktorowie nakładali na niego nobilitatem y inne słowa. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwego Bartosza Decyka [Decyk] wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Uciwa Marcinowa Wardzyna [Wardzycha] tacto pectore zeznawa: na ten czas poganiałam a Decykowa gnała bydło Pyzikowa [Pyzikowa] na iey nadeszła y mówiła iey abyś mi tędy bydła nie goniła byś mnie y potwey wianek obroniła y mąż moy w klasztor musiał siedzieć.\n"
            "2dus Testis Uciwa Woyciechowa Wardzyna [Wardzycha] tacto pectore zeznawa: że Bartkowa Decykowa [Decykowa] nadała goniąc Pyzikowa bydło, Bartkowa Decykowa uderzyła pscheruchą laską Pyzikową a Pyzikowa w niey ziemią oczy zasypała, po tym się w łby porwały Augustynowa [Augustynowa] ich rozwadzała, Stanisław Pyzik [Pyzik] z sztynkiem przybiegłszy bił Decykową, Augustynowa broniła a Pyzik ią popchnął aż o ziemię padła y rozczepił ią.\n"
            "3tius Testis Uciwa Woyciechowa Jardzykowa [Jardzykowa] tacto pectore hac formalia recognovit: Bartkowa Decykowa przygnała a stara Pyzikowa biła bydło laską a młoda Pyzikowa ziemią ciskała na bydło y na Decykową czekała y mnie oczy zasypała w siebie odpychuiąc nie widziałam kiedy bił Pyzik Decykową, po tym zaś przybiegł chłopek y zaczył bronić Pyzika."
        ),
        "uwagi": "Paginacja 146 u góry i u dołu. Wzmianka o wojskach rosyjskich ('Moskale') w obeldze sąsiedzkiej.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 298,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 146v",
        "data_rok": "1724",
        "data_szczegolowa": "22 V 1724",
        "kategoria": "Dekrety karne i inkwizycje",
        "osoby_i_podmioty": "Stanisław Michawik [Michawik]; Barbara Decykowa [Decykowa]; Pyzikowa [Pyzikowa]; Marcin [Marcin]; Stanisław Pyzik [Pyzik]; Kazimierz Łysak [Łysak]; Bartosz Decyk [Decyk]; Jan Barankowicz [Barankowicz]; Maryanna Koszyk [Koszyk]; Lubinek [Lubinek]; Michał Żminda [Żminda]; Manelka Abramowicz [Manelka Abramowicz]; Benedykt Strzałkowski [Strzałkowski]; Abramek [Abramek]",
        "kwoty_podatki": "grzywien 2; grzywien 6",
        "opis_pozycji": "1) Zeznania Stanisława Michawika [Michawik] (o podżeganiu przez Marcina [Marcin]) i Kazimierza Łysaka [Łysak] w sprawie bójki Decykowej z Pyzikową. 2) Wyrok na Stanisława Pyzika [Pyzik] dla Bartosza Decyka [Decyk] (2 grzywny, tydzień więzienia i vadium 6 grzywien). 3) Manifestacja Jana Barankowicza [Barankowicz] przeciw Maryannie Koszyk [Koszyk]. 4) Kontumacja Michała Żmindy [Żminda] na instancję Lubinka [Lubinek] (dzień i noc więzienia). 5) Inkwizycja z instancji Manelki Abramowicza [Manelka Abramowicz] z zeznaniem Benedykta Strzałkowskiego [Strzałkowski] o kradzieży sukni przez Abramka [Abramek].",
        "transkrypcja": (
            "4tus Testis Uciwy Stanisław Michawik [Michawik] tacto pectore hac formalia recognovit: iż widziałem że kobiety Decykowa [Decykowa] y Pyzikowa [Pyzikowa] ciskały na siebie ziemią widząc z wyż kury a Marcin [Marcin] siedząc na kłodzie przed swoią chałupą wołał na Pyzika Stachu Stachu weź kija do drogo a biy dobrze a to ci żonę zabijaią, on porwawszy kija przybił góry do Decykowey iak bił tak bił ia widząc że biie bez uwagi z żoną że zbiegłem do nich y zaciąłem Pyzika bronząc Barankowi Stanisława Pyzika.\n"
            "Uciwy Kazimierz Lysak [Łysak] similia recognovit.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Bartoszem Decykiem [Decyk] y Małżonką iego Aktorami a Pozwanym Uciwym Stanisławem Pyzikiem [Pyzik] y Małżonką iego oto ratione pobicia żony Aktorowey. Sąd ninieyszy sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany dał Małżonce Aktorowey grzywien dwie zapłaciwszy y koszta y więzieniem tydzień siedzieć y przeprosić się powinni, vadia założywszy in quantum by strona stronie okazya dała zakłada się grzywien 6 nieodpuszczonych y więzienia tydzień siedzieć. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Jan Barankowicz [Barankowicz] będąc przypozwany od Uciwego Maryanna Koszyka [Koszyk] Pozwany do sprawy stanął podwakroć et Aktoro nie stanął, tego go przed Wielm. Imcią Panem Dzierżawcą udaie że do sprawy nie chciał stawać y odzew iego spalić na co swiadectwo ma. Manifestant.\n"
            "Sub Eodem Actu.\n"
            "Niewierny Lubinek [Lubinek] manifestował się przeciw Sław. Michałowi Zmindzie [Żminda] iż manifestant karty zażywał po dwa razy za niestawaniem w contumaciam in cuius contumaciam decernitur poena aby w więzieniu siedział ieden dzień y noc. Sub Eodem Actu.\n\n"
            "Na instancyą Niewiernego Manelki Abramowicza [Manelka Abramowicz] wysłuchana inkwizycya Uciwy Benedykt Strzałkowski [Strzałkowski] tacto pectore recognovit: iż niedługo przed wieczorem byłem w żydowskiey stodole przyszedł tam Abramek [Abramek] Sługa podług cielęta z Bierzynką więc kazał bić piwa rzekł do Abramka Żydka ukradłeś mi suknię dla czegóżes łupawego rzekłszy uderzył nim ciągnąc w górę..."
        ),
        "uwagi": "Ostatni wpis o Abramku przechodzi na fol. 147r (skan #299).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 299,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 147r (pag. 147)",
        "data_rok": "1724",
        "data_szczegolowa": "22 V – 24 V 1724",
        "kategoria": "Nieruchomości i długi",
        "osoby_i_podmioty": "Abramek [Abramek]; Icek Dawidowicz [Icek Dawidowicz]; Teresa Daraczyńska [Daraczyńska]; Maryanka [Maryanka]; Andrzej Sękowicz [Sękowicz]; Abram [Abram]; Adam Tokarczyk [Tokarczyk]; Stanisław Balasa [Balasa]; Kazimierz Barankowicz [Barankowicz]",
        "kwoty_podatki": "zł 32; fl. 4; zł 2; zł 12; zł 3",
        "opis_pozycji": "1) Dokończenie zeznań o sukni Abramka [Abramek]. 2) Intromisja ogrodu Mrozowskiego za Bramą Lubelską przy winiarni Icka Dawidowicza [Icek Dawidowicz], sprzedanego przez Teresę Daraczyńską [Daraczyńska] Ickowi Dawidowiczowi [Icek Dawidowicz] za zł 32. 3) Zeznanie Andrzeja Sękowicza [Sękowicz] o rozmowie u Maryanki [Maryanka]. 4) 24 V 1724 (Feria 4ta ante Festum Ascensionis Christi): wyrok w sprawie niewiernego Abrama [Abram] przeciw Adamowi Tokarczykowi [Tokarczyk] o pługowe żelazne (zwrot lub zł 2 po jarmarku bychawskim). 5) Początek procesu Maryanki [Maryanka] przeciw Stanisławowi Balasie [Balasa] o wieprza pańskiego (zł 12), słód i ćwierć żyta (z udziałem Kazimierza Barankowicza [Barankowicz]).",
        "transkrypcja": (
            "...białego kanton na niem podart a tego łacnie z łupienia oddał od Żyda y wyprowadził go z izby.\n"
            "Sub Eodem Actu.\n"
            "Intromissia Ogrodka nazwanego Mrozowski leżącego za Bramą Lubelską wedle Winiarni Icka Dawidowicza [Icek Dawidowicz] ktory ogrodek przedała Teresa Daraczyńska [Daraczyńska] Niewiernemu Ickowi Dawidowiczowi [Icek Dawidowicz] za summę złotych Nro 32. Sub Eodem Actu.\n\n"
            "Na instancyą Niewierney Maryanki [Maryanka] wysłuchana iest inkwizycya ktorey iest takowy tenor.\n"
            "1mus Testis Uciwy Andrzej Sękowicz [Sękowicz] tacto pectore hac formalia recognovit: iż za czasem czas będąc u Maryanki tom słyszał aby tamto mieć gumienny sierotki to sobie mówiła Maryanka gumienny żebym iabył przyszedł na sąd chociażby y z owsem bom za taki dawał ale dlaczego tego sądu nie brał że był źle urządzony.\n\n"
            "Actum Coram Officio Composito Crasnicensi Feria 4ta ante Festum Ascensionis Christi Proxima 1724 Ano [24 V 1724].\n"
            "W sprawie y Akcyi między Niewiernym Abramem [Abram] Aktorem a Pozwanym Uciwym Adamem Tokarczykiem [Tokarczyk] oto ratione pługowego żelaznego ktore poszło z koniem swym własnym oddał fl. 4 kto Pozwanemu zaprzeczy, Pozwany się wymawia tym że rzekłszy spytał konia drugich miast miedzy gdauy pługowe podebrało. Sąd ninieyszy sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany oddał toż żelazne albo za to pługowe złotych dwa po jarmarku Bychawskim. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Uciwym Stanisławem Balasą [Balasa] winnym oto ratione przetwory od chleba do Pozwanego takowych wieprza pańskiego ktorego wzięli zlotych Nro 12 za słod co go zapłaciła Aktorka W. Jmci Panu Dzierżawcy za to iż urządzony zł Nro 12 za ćwierć żyta z ktorych miała od Pana Kazimierza Barankowicza [Kazimierz Barankowicz] zł 3 na koszta..."
        ),
        "uwagi": "Paginacja 147 u góry i u dołu; topografia winiarni Icka Dawidowicza za Bramą Lubelską oraz wzmianka o jarmarku bychawskim.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 300,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 147v",
        "data_rok": "1724",
        "data_szczegolowa": "24 V 1724",
        "kategoria": "Sprawy cywilne i rodzinne",
        "osoby_i_podmioty": "Maryanka [Maryanka]; Stanisław Balasa [Balasa]; Józef Pąk [Pąk]; Brama [Brama]; Tomichowa Wdowa [Tomichowa Wdowa]; Jan Kowalik [Kowalik]; Mikołaj Okoń [Okoń]; Wojciechowa Tokarzowa [Tokarzowa]; Paweł Tokarz [Tokarz]",
        "kwoty_podatki": "zł 33 gr 28; zł 18 gr 12; zł 15 gr 16; zł 2; zł 10; zł 7; zł 18",
        "opis_pozycji": "24 V 1724: 1) dokończenie dekretu dla Maryanki [Maryanka] przeciw Stanisławowi Balasie [Balasa] (dług zł 15 gr 16 w dwóch ratach na Świątki i św. Jana oraz kara zł 2 i 2 dni więzienia za nieposłuszeństwo); 2) dylacja w sprawie Maryanki [Maryanka] przeciw Józefowi Pąkowi [Pąk] o jęczmień, żyto i łupki aż do wyzdrowienia winiarza Bramy [Brama]; 3) sprawa Tomichowej Wdowy [Tomichowa Wdowa] przeciw Janowi Kowalikowi [Kowalik] o ogródek przed Mikołajem Okoniem [Mikołaj Okoń]; 4) wyrok dla Wojciechowey Tokarzowej [Tokarzowa] przeciw pasierbowi Pawłowi [Tokarz] o zniewagę macochy (3 dni więzienia w ratuszu za kłótkę).",
        "transkrypcja": (
            "...biorąc z pola y młocków zł 6 gr 28 takze y za zwierzynę y żyto wszystkiey summy czyni wydatku zł 33 gr 28 na ten dług natomiast żyta korcy 4 E. a na ten czas było żyta korca po zł 4 gr 10 za to żyto czyni zł 18 gr 12 restat winnego Aktorce u Pozwanego zł 15 gr 16. Sąd ninieyszy między stronami sprawy wyrozumiawszy nakazuie aby Pozwany resztę to iest zł 15 gr 16 wypłacił dwiema ratami: pierwsza rata na Swiątki zł 8, drugą zaś na Swięty Jan zł 7 gr 16. Stoma z tego żyta płody y zgominy Aktorce za koszta iey. Pozwanemu zaznaczywszy za nieposłuszeństwo iż był kilkanaście razy przypozwany od Aktorki aresztował y swiadectwa nie postawił według dylacyi onemu daney od dnia środy po ś. Grzegorzu do piątku a ktorych czas ta sprawa zaczęta była, za nieposłuszeństwo Pozwanego za dwor ma dać sądowi grzywien zł 2 y więzienia dni 2 siedzieć z ktorego nie wyjdzie aż sądowi zadość uczyni. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Jozefem Pąkiem [Pąk] oto ratione jęczmienia korcy 6 korzec jęczmienia po zł 1 gr 20 uczyni zł 10, żyta korcy 3 po zł 2 gr 10 uczy ni za nie zł 7, łupki spuściw mi za nie zł 18 za karaski korzec 3 ktore Pozwany przyznaie z teyże zbory wyżey wyrażonego do matki Pozwany zeznał w tey sprawie daie się dylacyi stronum Brama [Brama] do dwoch niedziel aż winiarz wyzdrowieie.\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Tomichową Wdową [Tomichowa Wdowa] Aktorką a Pozwanym Uciwym Janem Kowalikiem [Kowalik] oto ratione ogródka przed Sław. Mikołaiem Okoniem [Mikołaj Okoń] leżącego daie się obuma stronom aby swiadectwo stawili na swiadectwo iako ten gruntkowanego ten ogrodek. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sław. Woyciechowey Tokarzowey [Tokarzowa] Aktorką a Pozwanym Pawłem [Tokarz] Pasierbem iey oto ratione między poważne zniewagi Aktorki Macochy swoiey y porwaniu się do kłódki Aktorki y słow nieuczciwych przeciwko niey zadanych. Sąd ninieyszy między stronami sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany w ratuszu więzienia trzy dni za kłódkę..."
        ),
        "uwagi": "Ostatni skan Partii 12 (300/835). Wyraźne ceny zbóż z maja 1724 r.",
        "link_swa": SWA_LINK,
    },
]


def main():
    with open(PART11_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_scans = {int(item["nr_skanu"]) for item in data}
    added = 0
    for item in NEW_SCANS:
        if int(item["nr_skanu"]) not in existing_scans:
            data.append(item)
            added += 1

    data.sort(key=lambda x: int(x["nr_skanu"]))
    assert len(data) == 300, f"Oczekiwano 300 skanów, otrzymano {len(data)}"

    with open(PART12_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {PART12_JSON}: łącznie {len(data)} skanów (dodano {added} nowych).")


if __name__ == "__main__":
    main()
