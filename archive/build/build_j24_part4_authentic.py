import json

with open("main_data_j24_part3.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 76,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 35v",
        "data_rok": "1757",
        "data_szczegolowa": "31 X 1757",
        "kategoria": "Dokończenie manifestacji wójta Michała Krzywickiego przeciw burmistrzowi Szymonowi Kańkiewiczowi",
        "osoby_i_podmioty": "Michał Krzywicki (wójt kraśnicki); Szymon Kańkiewicz (burmistrz); P. Chrzanowski; Berek Starszy Kahalny; Starsi Kahalni",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dokończenie manifestacji wójta kraśnickiego Michała Krzywickiego z 31 X 1757 r. przeciw burmistrzowi Szymonowi Kańkiewiczowi i P. Chrzanowskiemu o obrazę sądu i próbę pobicia wójta w obecności Starszych Kahalnych i Berka Starszego Kahalnego, którzy powstrzymali Chrzanowskiego.",
        "transkrypcja": (
            "[Dokończenie z fol. 35r:] ...szukający okazij y z P. Chrzanowskim pod czas gwałtowney na tymże Woyta Kraśnickiego kłótni, "
            "gdzie tenże P. Chrzanowski porwał się do bicia Woyta w obecności Starszych Kahalnych y Berka Starszego Kahalnego, "
            "którzy tegoż P. Chrzanowskiego zatrzymali y do bicia nie dopuścili. O co wszystko Sław. Woyt Kraśnicki iterum atque iterum "
            "solennie się manifestował et protestatus est, prosząc o przyjęcie niniejszey manifestacyi do akt."
        ),
        "uwagi": "Ciąg dalszy wpisu ze skanu #75 (fol. 35r); świadkami zajścia byli żydowscy Starsi Kahalni.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 77,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 36r (pag. 36)",
        "data_rok": "1757",
        "data_szczegolowa": "7–8 VI 1757",
        "kategoria": "Manifestacja Jakuba Kubickiego o uwięzienie; manifestacja wójta przeciw burmistrzowi Łukaszowi Kruszowskiemu",
        "osoby_i_podmioty": "Jakub Kubicki; Grzegorz Gozdzyk [Gozdzykowski?]; Michał Krzywicki (wójt); Łukasz Kruszowski (burmistrz)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Manifestacja Jakuba Kubickiego przeciw Grzegorzowi Gozdzykowi [Gozdzykowskiemu?] o bezprawne pozwanie do jurysdykcji dworskiej, związanie postronkami i osadzenie w więzieniu. 2) Manifestacja wójta Michała Krzywickiego przeciw burmistrzowi Łukaszowi Kruszowskiemu. 3) Nagłówek roków sądowych z 8 VI 1757 r. (Feria 4ta ante Festum SS. Corporis Christi).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 3tia ante Festum SS. Corporis Christi anno Domini 1757 [7 VI 1757].\n"
            "Przed Urzędem y aktami niniejszemi P. K. stanąwszy personaliter Uczciwy Jakub Kubicki solennie manifestował się y protestował przeciwko "
            "Grzegorzowi Gozdzykowi [Gozdzykowskiemu?], który pomimo prawa mieyskiego pozwał go do jurysdykcyi dworskiey, postronkami związać kazał "
            "y do więzienia wsadził, o coiterum atque iterum manifestatur.\n"
            "Sub Eodem Actu. Sławetny Michał Krzywicki Woyt Kraśnicki solennie manifestował się przeciwko Sławetnemu Łukaszowi Kruszowskiemu "
            "Burmistrzowi Kraśnickiemu o naruszenie porządku sądowego.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 4ta ante Festum SS. Corporis Christi anno Domini 1757 [8 VI 1757]."
        ),
        "uwagi": "Na karcie trzy wpisy z 7 i 8 VI 1757 r.; paginacja 36.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 78,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 36v",
        "data_rok": "1757",
        "data_szczegolowa": "17 VIII 1757",
        "kategoria": "Zeznanie Honoraty Pilaszkiewiczowej w sprawie tarnogrodzkiej oraz zapis opieki Andrzeja Kempy nad bratem Mikołajem",
        "osoby_i_podmioty": "Honorata Pilaszkiewiczowa; Baltazar Nowak (rymarz z Tarnogrodu); Andrzej Kempa; Mikołaj Kempa (brat); Antoni Kawecki; Tomasz Młynarczyk; Michał Ignacy Krzywicki (wójt i pisarz przysięgły)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Zeznanie Honoraty Pilaszkiewiczowej w sprawie Baltazara Nowaka rymarza z Tarnogrodu dotyczącej worków. 2) Zapis z 17 VIII 1757 r. o objęciu opieki przez młodego Andrzeja Kempę nad małoletnim bratem Mikołajem Kempą w obecności Antoniego Kaweckiego, Tomasza Młynarczyka i wójta Michała Ignacego Krzywickiego.",
        "transkrypcja": (
            "Die 17 Augusti anno 1757.\n"
            "Stanąwszy personaliter Sławetna Honorata Pilaszkiewiczowa zeznała w sprawie Baltazara Nowaka rymarza z Tarnogrodu względem worków, "
            "iż takowe u niey złożone były y rzetelnie o nich zeznanie czyni.\n"
            "Sub Eodem Actu. Młody Andrzej Kempa przyjął na siebie opiekę nad bratem swoim Mikołajem Kempą y dobrem jego, przy obecności "
            "Antoniego Kaweckiego y Tomasza Młynarczyka, co podpisami znakami krzyża świętego stwierdzają:\n"
            "Andrzey Kempa (+), Antoni Kawecki (+), Tomasz Młynarczyk (+).\n"
            "Michael Ignat[ius] Krzywicki Advocatus et Not[arius] Jurat[us] Cras[nensis] mpp."
        ),
        "uwagi": "Własnoręczny podpis łaciński wójta Michała Ignacego Krzywickiego oraz trzy znaki krzyża świadków i opiekuna.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 79,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 37r (pag. 37)",
        "data_rok": "1757",
        "data_szczegolowa": "30 IX 1757",
        "kategoria": "Sprawa szlach. Antoniego Wierzbickiego przeciw Adamowi Szydłowi o fuzję (strzelbę)",
        "osoby_i_podmioty": "Antoni Wierzbicki (szlachetny, powód); Adam Szydło (pozwany)",
        "kwoty_podatki": "24 złp (wartość fuzji)",
        "opis_pozycji": "Pozew i rozprawa z 30 IX 1757 r. (Feria 6ta post S. Wacławi) z powództwa szlachetnego Antoniego Wierzbickiego przeciw Adamowi Szydłowi o zatrzymaną fuzję (strzelbę) wartości 24 złp oddaną do naprawy (renowacji). Sąd nakazuje zwrot fuzji lub zapłatę 24 złp.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta post Festum S. Wenceslai proxima anno Domini 1757 [30 IX 1757].\n"
            "W sprawie między Szlachetnym Antonim Wierzbickim aktorem a Uczciwym Adamem Szydłem pozwanym o fuzją wartości złotych dwudziestu czterech "
            "do renowacyi daną y nie oddaną. Sąd Woytowski Kraśnicki wysłuchawszy stron obydwu nakazuje, aby pozwany Adam Szydło pomienioną fuzją "
            "aktorowi oddał albo za nią złotych dwadzieścia cztery zapłacił [ciąg dalszy na fol. 37v]."
        ),
        "uwagi": "Paginacja 37; dekret kończy się na odwrociu (skan #80).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 80,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 37v",
        "data_rok": "1757",
        "data_szczegolowa": "30 IX 1757",
        "kategoria": "Dokończenie dekretu Wierzbickiego vs Szydło; sprawy Józefa Pyszki [Gyszki?] przeciw Wilczyńskiemu i Włodkowi",
        "osoby_i_podmioty": "Antoni Wierzbicki; Adam Szydło; Józef Gyszka [Pyszka?]; Antoni Wilczyński; Maciej Włodek",
        "kwoty_podatki": "24 złp (fuzja); 4 grzywny kary; 2 grzywny sądowi",
        "opis_pozycji": "1) Dokończenie dekretu Wierzbickiego vs Szydło (zasądzenie 24 złp, 4 grzywien dla powoda i 2 grzywien dla sądu). 2) Dylacja w sprawie Józefa Gyszki [Pyszki?] przeciw Antoniemu Wilczyńskiemu o roje pszczół. 3) Sprawa Józefa Gyszki przeciw Maciejowi Włodkowi o bezpodstawne posądzenie o kradzież choiny.",
        "transkrypcja": (
            "[Dokończenie z fol. 37r:] ...y za nieposłuszeństwo grzywien cztery aktorowi a grzywien dwie sądowi zapłacić powinien wraz z sumą złotych 24.\n"
            "W sprawie między Uczciwym Jozefem Gyszką [Pyszką?] aktorem a Uczciwym Antonim Wilczyńskim pozwanym o pszczoły, sąd dylacyą do przyszłych "
            "roków pozwala.\n"
            "W sprawie tegoż Jozefa Gyszki [Pyszki?] aktora przeciwko Maciejowi Włodkowi pozwanemu o niesłuszne posądzenie o kradzież choiny, "
            "sąd strony wysłuchawszy przystąpił do dekretu [ciąg dalszy na fol. 38r]."
        ),
        "uwagi": "Kontynuacja sprawy choinowej na skanie #81.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 81,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 38r (pag. 38)",
        "data_rok": "1757",
        "data_szczegolowa": "30 IX 1757",
        "kategoria": "Apelacja Macieja Włodka; sprawa o pług; odesłanie sprawy o kopce; początek sprawy Jorgiela vs Pilaszkiewicz",
        "osoby_i_podmioty": "Józef Gyszka [Pyszka?]; Maciej Włodek; Marcin Rochek [Pochek?]; Walenty Kochań [Kochan?]; Jan Piestawski [Pielawski?]; Antoni Karwocki [Karwecki?]; Walenty Jorgiel; Krzysztof Pilaszkiewicz",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie sprawy Gyszki vs Włodek z apelacją do Trybunału Zamojskiego. 2) Sprawa Marcina Rochka [Pochka?] przeciw Walentemu Kochaniowi [Kochanowi?] o pług. 3) Odesłanie sprawy Jana Piestawskiego [Pielawskiego?] z Antonim Karwockim [Karweckim?] o kopce graniczne. 4) Początek sprawy Walentego Jorgiela przeciw Krzysztofowi Pilaszkiewiczowi.",
        "transkrypcja": (
            "[Dokończenie z fol. 37v:] ...od którego dekretu pozwany Maciej Włodek do Trybunału Zamoyskiego apelował y sąd apelacyą dopuścił.\n"
            "W sprawie Uczciwego Marcina Rochka [lub Pochka?] przeciwko Walentemu Kochaniowi [lub Kochanowi?] o pług zatrzymany, sąd nakazuje pług oddać.\n"
            "Sprawę Sławetnego Jana Piestawskiego [Pielawskiego?] z Urodzonym Antonim Karwockim [Karweckim?] o kopce graniczne sąd odsyła ad competens forum.\n"
            "W sprawie Uczciwego Walentego Jorgiela aktora przeciwko Krzysztofowi Pilaszkiewiczowi pozwanemu [ciąg dalszy na fol. 38v]."
        ),
        "uwagi": "Paginacja 38; w 1. wpisie wyraźna wzmianka o apelacji do Trybunału Zamojskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 82,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 38v",
        "data_rok": "1757",
        "data_szczegolowa": "X 1757 (przed św. Jadwigą i przed św. Szymonem i Judą)",
        "kategoria": "Dylacja Jorgiela; manifestacja Kachara przeciw szwagrowi Morelowi; początek wizji ćwierci Wardężyńskiej",
        "osoby_i_podmioty": "Walenty Jorgiel; Krzysztof Pilaszkiewicz; Walenty Kachar [Kaczar?]; Marcin Morel (szwagier); Andrzej Szałkowski [Szatkowski?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie sprawy Jorgiela vs Pilaszkiewicz (dylacja). 2) Manifestacja Walentego Kachara [Kaczara?] z Feria 3tia ante S. Hedvigis 1757 r. przeciw szwagrowi Marcinowi Morelowi o wyzwiska. 3) Początek wizji z Feria 4ta ante SS. Simonis et Judae 1757 r. na ćwierci pola Wardężyńskiej dla Andrzeja Szałkowskiego [Szatkowskiego?].",
        "transkrypcja": (
            "[Dokończenie z fol. 38r:] ...sąd w sprawie Walentego Jorgiela z Krzysztofem Pilaszkiewiczem dylacyą do przyszłych roków udziela.\n"
            "Actum Feria 3tia ante Festum S. Hedvigis anno Domini 1757.\n"
            "Przed Urzędem stanąwszy personaliter Uczciwy Walenty Kachar [lub Kaczar?] manifestował się przeciw szwagrowi swemu Marcinowi Morelowi o obelżywe wyzwiska.\n"
            "Actum Feria 4ta ante Festum SS. Simonis et Judae anno Domini 1757.\n"
            "Na affektacyą Uczciwego Andrzeja Szałkowskiego [lub Szatkowskiego?] Przedmieszczanina Kraśnickiego delegowani z urzędu zeszli na wizyą ćwierci pola Wardężyńska zwaney [ciąg dalszy na fol. 39r]."
        ),
        "uwagi": "Ćwierć roli zwana 'Wardężyńska' na przedmieściu kraśnickim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 83,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 39r (pag. 39)",
        "data_rok": "1757",
        "data_szczegolowa": "X 1757",
        "kategoria": "Dokończenie wizji na ćwierci Wardężyńskiej; sprawy Kruszowskiego przeciw Dudkowi i Grymuzie oraz Rządka przeciw Staremu Bratowi",
        "osoby_i_podmioty": "Andrzej Szałkowski [Szatkowski?]; Wawrzyniec Szakowik [Szakowicz? / Szakownik?]; Szymon Kruszowski (ławnik); Antoni Dudek [Dudko?]; Michał Grymuza; Jędrzej Rządek [Rządko?]; Wawrzyniec Stary Brat",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie wizji na ćwierci Wardężyńskiej (wykopanie 'świstek alias drzewiny rodzącej' z gruntu Szałkowskiego przez Wawrzyńca Szakowika [Szakowicza? / Szakownika?]). 2) Sprawa ławnika Szymona Kruszowskiego przeciw Antoniemu Dudkowi i Michałowi Grymuzie. 3) Sprawa Jędrzeja Rządka przeciw Wawrzyńcowi Staremu Bratowi.",
        "transkrypcja": (
            "[Dokończenie z fol. 38v:] ...na którey ćwierci Wardężyńskiey zastali wykopane świstki alias drzewinę rodzącą z gruntu Andrzeja Szałkowskiego "
            "przez Wawrzyńca Szakowika [lub Szakowicza / Szakownika?] Przedmieszczanina Kraśnickiego.\n"
            "W sprawie Sławetnego Szymona Kruszowskiego Ławnika Kraśnickiego aktora przeciwko Antoniemu Dudkowi [lub Dudek?] y Michałowi Grymuzie pozwanym.\n"
            "W sprawie Uczciwego Jędrzeja Rządka [lub Rządki?] aktora przeciwko Wawrzyńcowi Staremu Bratowi pozwanemu, sąd strony wysłuchał."
        ),
        "uwagi": "Paginacja 39; cenny termin gwarowy/sadowniczy 'świstki alias drzewina rodząca'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 84,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 39v",
        "data_rok": "1757",
        "data_szczegolowa": "X 1757",
        "kategoria": "Sprawy Wawrzyńca Starego Brata ze szwagrem Tokarzem i ojczymem Nowakiem; sprawa Marianny Józefowej Gozdzykowej",
        "osoby_i_podmioty": "Wawrzyniec Stary Brat; Wawrzyniec Tokarz (szwagier); Marianna Józefowa Gozdzykowa; Mikołaj Nowak (ojczym)",
        "kwoty_podatki": "30 złp długu (28 złp odebranych)",
        "opis_pozycji": "1) Sprawa Wawrzyńca Starego Brata przeciw szwagrowi Wawrzyńcowi Tokarzowi o dług 30 złp (z czego 28 złp już odebrane). 2) Sprawa Marianny zwanej Józefową Gozdzykową. 3) Sprawa Wawrzyńca Starego Brata przeciw ojczymowi Mikołajowi Nowakowi o sukcesję po matce i żonie.",
        "transkrypcja": (
            "W sprawie Uczciwego Wawrzyńca Starego Brata aktora przeciwko szwagrowi swemu Wawrzyńcowi Tokarzowi o dług złotych trzydzieści, "
            "z których dwadzieścia ośm złotych odebrał, sąd resztę złotych dwa oddać nakazuje.\n"
            "W sprawie Uczciwey Marianny zwaney Jozefowey Gozdzykowey przeciwko stronie pozwaney.\n"
            "W sprawie tegoż Wawrzyńca Starego Brata aktora przeciwko ojczymowi swemu Mikołajowi Nowakowi pozwanemu o sukcesyą po matce y żonie, "
            "sąd do dalszego wywodu odesłał."
        ),
        "uwagi": "Trzy powiązane sprawy rodzinno-majątkowe z października 1757 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 85,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 40r (pag. 40)",
        "data_rok": "1757",
        "data_szczegolowa": "31 X – 10 XI 1757",
        "kategoria": "Manifestacja o roje pszczół oraz obdukcja Matusza i Rozalii Chomentowskich",
        "osoby_i_podmioty": "Antoni Wilczyński; Józef Pyszka [Gyszka?]; Matusz Chomentowski (przechodzący przez Kraśnik); Rozalia Chomentowska (żona); Antoni Dutkowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Manifestacja z 31 X 1757 r. (In Vigilia Festi SS. Omnium) Antoniego Wilczyńskiego przeciw Józefowi Pyszce [Gyszce?] o roje pszczół. 2) Obdukcja z 10 XI 1757 r. (Feria 5ta ante Festum SS. Martini) Matusza Chomentowskiego przechodzącego przez Kraśnik i jego żony Rozalii de nomine Chomentowskiej z pobicia.",
        "transkrypcja": (
            "Actum In Vigilia Festi SS. Omnium anno Domini 1757 [31 X 1757].\n"
            "Przed Urzędem stanąwszy personaliter Uczciwy Antoni Wilczyński manifestował się przeciwko Jozefowi Pyszce [Gyszce?] o roje pszczół.\n"
            "Actum Coram Officio Advocatiali Crasn. Feria 5ta ante Festum SS. Martini anno Domini 1757 [10 XI 1757].\n"
            "Stanąwszy personaliter Uczciwy Matusz Chomentowski przechodzący przez Kraśnik z żoną swoją Rozalią de nomine Chomentowską, "
            "okazali rany y siniości pobitej żony Rozalii [ciąg dalszy na fol. 40v]."
        ),
        "uwagi": "Paginacja 40; dokończenie obdukcji Rozalii Chomentowskiej na skanie #86.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 86,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 40v",
        "data_rok": "1757",
        "data_szczegolowa": "10 XI 1757",
        "kategoria": "Dokończenie obdukcji Rozalii Chomentowskiej (oskarżenie Antoniego Dutkowskiego)",
        "osoby_i_podmioty": "Rozalia Chomentowska; Matusz Chomentowski; Antoni Dutkowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dokończenie obdukcji ran Rozalii Chomentowskiej (zdrapania krwią zaszłe na lewej ręce, bardzo zbita na trzy członki, deptana nogami, spódnica w błocie zwalana i poniewierana). Oskarżenie o pobicie skierowane przeciw uczciwemu Antoniemu Dutkowskiemu.",
        "transkrypcja": (
            "[Dokończenie z fol. 40r:] ...na ręce lewey zdrapane krwią zaszłe y zbite bardzo na członków trzy, sit. deptał nogami jako się podobało, "
            "spodnica w błocie prawie cała zwalana y poniewierana. Daie wine uciwemu Antoniemu Dutkowskiemu."
        ),
        "uwagi": "Krótki zapis dokończenia obdukcji na górze karty; reszta karty czysta.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 87,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 41r (pag. 41)",
        "data_rok": "1757",
        "data_szczegolowa": "15 XI 1757",
        "kategoria": "Inkwizycja w sprawie Józefa Gyszki przeciw Kottonowi i Zdybłowi; areszt rzeczy Herszka Dawidowicza",
        "osoby_i_podmioty": "Józef Gyszka [Pyszka?]; Antoni Kottong [Kotton?]; Antoni Zdybł [Zdybeł?]; Antoni Kot (poddany Opata Koprzywnickiego); Opat Koprzywnicki; Herszek Dawidowicz; Starozakonny Leyzor",
        "kwoty_podatki": "1 zł 20 gr",
        "opis_pozycji": "1) Inkwizycja z 15 XI 1757 r. z powództwa Józefa Gyszki [Pyszki?] przeciw Antoniemu Kottongowi i Antoniemu Zdybłowi; zeznaje Antoni Kot poddany Opata Koprzywnickiego o bójce chłopów w mieście Rzeczycy i zapłacie 1 zł 20 gr. 2) Areszt z 15 XI 1757 r. założony przez Herszka Dawidowicza na rzeczy swoje i żony oraz u Starozakonnego Leyzora do decyzji urzędu.",
        "transkrypcja": (
            "Die 15 9bris anno 1757. Inqwisitiones ex Parte Honesti Josephi Gyszka [Pyszka?] p[ro]t[unc] suburbijani cras: Contra Honestos Antonium Kottong "
            "et Antonium Zdybł incolas cras:\n"
            "Testis Laboriosus Antonius Kot Illustrissimi R[eve]rend: Domini Abbatis Kopr[zy]w: subditi. Recognovit sub juramento ante Imaginem Crucifixi: "
            "Iż ja będąc w mieście Rzeczy u urodzonego Jozefa Gyszki ktory mi za pierwszizną rzetelnie zapłacił to jest złot. 1 gro. 20. szli p[rzy]szedłszy chłopi "
            "ktorassy bili, a uzywysz rzekli Antoni Kottong y Antoni Zdybł y mowili do Gyszki że z Łupicy okazij bili chłopi, a Jozef Gyszka odpowiedział tymże "
            "że nieprawde powiadacie tych chłopow nie znam ponieważ ja nie uważałem. Żeby Antoni Kottong y Antoni Zdybł miał co mowic sypko sobie roznie mowili y łajali.\n"
            "Die 15 9bris anno 1757. Stanął arest od Herszka Dawidowicza w po[lskę?], jako on aresztował piimo rzeczy wszystkie Żonine y Jego y żeby sama nie wyjechała "
            "z Kraśnika poki pokoy się nie rozejdzie [?]. Zabie[ra] u Starozakonnego Leyzora na 4ty łokieć [?] rzeczy drugie zostaią y pod tym samym aresztem "
            "w czym y kartki co strij ktoren arest jest przyjęty do Urzędu Naszego do dalszey Decyzyi."
        ),
        "uwagi": "Paginacja 41; wzmianka o poddanym Opata Koprzywnickiego oraz o areszcie w społeczności żydowskiej (Herszek Dawidowicz, Leyzor).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 88,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 41v",
        "data_rok": "1757",
        "data_szczegolowa": "7 XI i 16 XI 1757",
        "kategoria": "Manifestacja Franciszka Pilaszkiewicza przeciw Adamowi Zadce; prolongacja sprawy Łukasza Fathasa",
        "osoby_i_podmioty": "Franciszek Pilaszkiewicz; Adam Zadka [Mar...?]; Łukasz Fathas [Falhas?]; Wojciech Ćwiek",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Manifestacja z 7 XI 1757 r. (Feria 2da post Festum SS. Omnium) Franciszka Pilaszkiewicza przeciw pijanemu Adamowi Zadce [Mar...?] o pobicie w twarz i spuchnięcie warg. 2) Prolongacja z 16 XI 1757 r. w sprawie Łukasza Fathasa [Falhasa?] z Wojciechem Ćwiekiem do Nawrócenia św. Pawła.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 2da post Festum SS. Omnium Proxima anno Domini 1757 [7 XI 1757].\n"
            "Przed Urzędem y aktami niniejszemi P[ersonaliter] stanowszy Personaliter uciwy Franciszek Pilaszkiewicz ... jak naysolemni manifestował się przeciw "
            "P. Adamowi Mar[...] [Zadce?], tenże Adam Zadka ktory nie maiąc żadney racyi do manifestanta Opiony Jego uderzył w gębe iże swargi krwią zaszły "
            "y popuchły, y potym noga uderzył, manifestanta żonę aż na ławę upadła, na co inkwizycyą manifestant in qvi[sitione] postawi, w czym manifestant "
            "maiąc wielką krzywdę iterum atque iterum manifestat et protestat.\n"
            "Die 16 9bris 1757. Uciwy Łukasz Fathas [lub Falhas?] P[ersonaliter] maiąc za uymę Wojciechem ćwieko prolongacyą odniósł do przyszłej kadencyi "
            "to jest do nawrucenia S. Pawła to jest dla świadectwa [?] listu ktorygo niegdyś dostać [?]."
        ),
        "uwagi": "Górna część wpisu częściowo z przebitkami z odwrocia; w 1. wpisie obok nazwiska 'Adam Zadka' widoczny wcześniejszy zapis 'P. Adamowi Mar[...]'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 89,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 42r (pag. 42)",
        "data_rok": "1757",
        "data_szczegolowa": "2 XI i 10 XI 1757",
        "kategoria": "Inkwizycje w sprawach Grzegorza Jardaka vs Matyasza Deika oraz malarza Franciszka Sowińskiego",
        "osoby_i_podmioty": "Grzegorz Jardak; Matyasz Deik; Sebastian Korak (świadek); Franciszek Sowiński (towarzysz malarski); Józef Dereżowski (mistrz malarski); Dominik Frankiewicz (urodzony, świadek); Paweł Kaźmierz Młynarski; Szymon Kostrzewski (uczeń malarski); Nowacki",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Inkwizycja z 2 XI 1757 r. (zeznaje Sebastian Korak) w sprawie Grzegorza Jardaka przeciw Matyaszowi Deikowi o wyzwiska i uderzenie o kramnicę. 2) Inkwizycja z 10 XI 1757 r. w sprawie urodzonego Franciszka Sowińskiego towarzysza mistrza malarskiego Józefa Dereżowskiego (zeznaje urodzony Dominik Frankiewicz o zajściu przed cmentarzem z Pawłem Kaźmierzem Młynarskim). 3) Zeznanie ucznia malarskiego Szymona Kostrzewskiego o pobiciu Nowackiego i znieważeniu Sowińskiego.",
        "transkrypcja": (
            "Die 2da 9bris 1757. Inqwizitiones ex parte Honesti Gregoryi Jardak Contra Honestum Matiam Deik Incolas Cras:\n"
            "Testis Honestus Sebestianus Korak ex Parte Gregoryi Jardak recognovit sub consciencyja jako mu widział iż Matyasz Deik następował na "
            "Grzegorza Jardaka y lżył słowami niegodziwemi y takie wziąwszy za barki Grzegorza uderzył o kramnicę y mowił te słowa ty psie, "
            "a Grzegorz Jardak unikał wszystkiego y ustępował Jemuż więcej nie widział ani słyszał.\n"
            "Die 10 9bris anno 1757. ex Parte Generosi Francisci Sowinski artis Litteralis Pictoris Famuli Generosi Josephi Dereżowski Pictoris magistri.\n"
            "Testis Generosus Dominicus Frankiewicz recognovit sub consciencyja ante Imaginem Crucifixi jako przyszedłszy przed cmentarz [?] "
            "Paweł Kaźmierz Młynarski rzekł ty durniu Błaźnie ptarzu [?] naucze cię żebyś miał mego Brata bić... potem Sowińskiego wziął za ramię, ja godziłem na stronę.\n"
            "Eodem die. Uczynien Szymon Kostrzewski ktory uczy się u magistra malarza będąc przy tej sprawie. Testis... Sowiński [?] Brudy uderzył Nowackiego na cmentarzu, "
            "a po tym Nowacki wziął Sowińskiego za czuprynę. Nowacki mowił co mi ty robisz kanalijo szelmo malarze nakradłeś farby y buty sobie sprawiasz więcej nie słyszałem ani widziałem [ciąg dalszy na fol. 42v]."
        ),
        "uwagi": "Paginacja 42; wyjątkowo ciekawa sprawa środowiska malarzy kraśnickich (mistrz Józef Dereżowski, towarzysz Franciszek Sowiński, uczeń Szymon Kostrzewski).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 90,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 42v",
        "data_rok": "1757",
        "data_szczegolowa": "10 XI i 15 XI 1757",
        "kategoria": "Dokończenie zeznania Kostrzewskiego; inkwizycje w sprawie Wawrzyńca Krutkiewicza",
        "osoby_i_podmioty": "Szymon Kostrzewski; Wawrzyniec Krutkiewicz; Jan Piestawski [Pielawski?]; Franciszek Barankiewicz; Wojciech Potokowicz; Szymon Leszowski [Lesowski?]; Jan Aydarski [?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania Szymona Kostrzewskiego (wypowiedź w kościele przeciw malarzom i mularzom). 2) Inkwizycja z 15 XI 1757 r. z powództwa Wawrzyńca Krutkiewicza: zeznają Jan Piestawski [Pielawski?] (o pchnięciu przez Franciszka Barankiewicza ku bramie miejskiej), Wojciech Potokowicz (o sprawie sita) oraz Szymon Leszowski [Lesowski?] (o zajściu na targu z udziałem Jana Aydarskiego).",
        "transkrypcja": (
            "[Dokończenie z fol. 42r:] ...y potym w kościele te słowa mowił wy malarze y mularze bierzecie pieniądze y darmo bierzecie y nic nie robicie.\n"
            "Die 15 9bris ex Parte Honesti Laurentij Krutkiewicz Incolae Frichoviensis [lub Krichoviensis?].\n"
            "Testis Famatus Joannes Piestawski [lub Pielawski?] recognovit ante Imaginem Crucifixi iż do garbarni swoiey do roboty był... tam jako Franc: Barankiewicz "
            "widząwszy za ramię y popchnął tegoż Wawrzyńca ku Bramie mieyskiey.\n"
            "Sub Eodem Actu. W sprawie między... Ex Eadem Parte Inqwizitiones. Testis Famatus Adalbertus Potokowicz sub consciencyja recognovit ante Imaginem Crucifixi "
            "zeznał iż u Wawrzyńca Krutkiewicza przyszedłszy na gospodę uprosił żeby mu spuścił sito przełatę [?] ale uciwy Wawrzyniec nie chciał przedać... "
            "lecz zkorumpowany przez Sławet. Potokowicza spuścił sito y tak więcej nie słyszałem ani widziałem.\n"
            "Sub Eodem Actu. Testis Famatus Simon Leszowski [lub Lesowski?] sub juramento... recognovit jako prosił go Litar... Wawrzyńca Krutkiewicza... "
            "dogoniwszy naprzód Janem Aydarskim [?] na targu a ten się... nie zaprzedał [ciąg dalszy na fol. 43r]."
        ),
        "uwagi": "Kontynuacja zeznań w sprawie Krutkiewicza i Barankiewicza na skanie #91.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 91,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 43r (pag. 43)",
        "data_rok": "1757",
        "data_szczegolowa": "15 XI i 17 XI 1757",
        "kategoria": "Dokończenie sprawy o Litara; inkwizycja z powództwa Adama Posuniaka (zeznanie Marianny Czubakowej)",
        "osoby_i_podmioty": "Szymon Leszowski [Lesowski?]; Szymon Kruszowski; Franciszek Barankiewicz; Tomasz Bednarz; Pan Chrzanowski; Litar; Adam Posuniak; Marianna Czubakowa (ze wsi Żółkiewka [?]); Łopata (poddany Skarbnika Suchodolskiego z Rzeczycy); Skarbnik Suchodolski; Matusz Porombata",
        "kwoty_podatki": "podatek za Litara",
        "opis_pozycji": "1) Dokończenie zeznania o pobiciu Litara przez Franciszka Barankiewicza przed P. Chrzanowskim i zaciągnięciu go do miasta przez Barankiewicza i Tomasza Bednarza. 2) Inkwizycja z 17 XI 1757 r. z powództwa Adama Posuniaka: pracowita Marianna Czubakowa ze wsi Żółkiewka [Zolbenia?] zeznaje o najściu Łopaty (poddanego Skarbnika Suchodolskiego z Rzeczycy) na dom Adama Posuniaka i groźbach wobec Matusza Porombaty.",
        "transkrypcja": (
            "[Dokończenie z fol. 42v:] ...będąc koniowi należało to ja go w ręce do Miasta tylko parą od Pana Szymona Kruszowskiego oddam... przybiegł Franciszek "
            "Barankiewicz z Tomaszem Bednarzem... porwał Barankiewicz tegoż Litara przed P. Chrzanowskim którego zbił y sponiewierał... przyprowadził do [urzędu]... "
            "a Litara widząc krzywdę świadek deklarował oddać podatek za niego... Barankiewicz z Tomaszem Bednarzem nie słuchali ale tegoż Litara do miasta pociągnęli...\n"
            "Die 17 9bris anno 1757. Inqwizitiones ex Parte Honesti Adami Posuniak. Testis Laboriosa Marianna Czubakowa de villa Zolbenia [Żółkiewka?] recognovit "
            "ante Imaginem Crucifixi sub consciencyja: jako przyszła od Łopaty poddanego W. J. M. Pana Skarbnika Suchodolskiego z Rzeczycy. Przyszedłszy ja "
            "z żoną Matusza Porombaty do Adama Posuniaka do wsi y Łopata przyszedł za nami y mowił te słowa do Matusza Porombaty żebyście nie odwozili "
            "albo wezwionze albo okucie jeżeli nie przyjdziesz do Pana, a Matusz Porombata powiedział jego kto przyjdzie z tobą tylko poczekay y Bądź Adama prosił "
            "y żony Adama żeby poszli żądając prosić żeby mnie nie pichował, a na ten czas w domu nie było Adama Posuniaka ani żony jego [ciąg dalszy na fol. 43v]."
        ),
        "uwagi": "Paginacja 43; ciąg dalszy zeznania Marianny Czubakowej na skanie #92.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 92,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 43v",
        "data_rok": "1757",
        "data_szczegolowa": "17 XI i [26 XII?] 1757",
        "kategoria": "Dokończenie zeznania Marianny Czubakowej; obdukcja ran Augustynowej przeciw Stanisławowi Wajuchowi",
        "osoby_i_podmioty": "Marianna Czubakowa; Adam Posuniak; Łopata; Matusz Porombata; Augustynowa; Stanisław Wajuch [Wajucki?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania Marianny Czubakowej uniewinniającego Adama Posuniaka i oskarżającego Łopatę. 2) Obdukcja z Feria 2da ante Festum S. Joannis Apostoli 1757 r. ran Augustynowej (rana na głowie, twarz lewa krwią zaszła, siniaki na łopatce, ramieniu, żebrach i ręce lewej), której sprawcą jest Stanisław Wajuch [Wajucki?].",
        "transkrypcja": (
            "[Dokończenie z fol. 43r:] ...y potym poszłam z domu Adama Posuniaka do miasta ponieważ Łopata został... Matusza Porombaty nie puścił... "
            "Łopata dogonił mnie na mieście y pytał się mnie gdzieś Brata podziała, a jam odpowiedziała wszak żeście go mieli w ręku y pilnowaliście go "
            "na coście go puścili... więcej nie widziałam ani słyszałam. Adam Posuniak nic nie winien day go Bog skarał Łopatę.\n"
            "Actum Coram Officio Composito Jurato Cras: Feria Secunda ante Festum Sancti Joannis Apostoli anno 1757 [poprawione z 1756].\n"
            "Przed urzędem y aktami niniejszemi stanowszy Personaliter Augustynowa pokazała swoie rany naprzód na głowie rana na członek, na twarzy lewey "
            "krwią zaszła, na łopatce lewey siniak na cali dwa, niżej łopatki na ramieniu y żebrach krwią siniak, na lewey ręce na pół łokcia cała krwią "
            "y do krwi zbite, ktory okazyi jest Stanisław Wajuch [lub Wajucki?]."
        ),
        "uwagi": "W dacie obdukcji rok 1757 napisany wyraźnie na wcześniejszym 1756.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 93,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 44r (pag. 44)",
        "data_rok": "1757",
        "data_szczegolowa": "7 II, 11 II i 16 II 1757",
        "kategoria": "Wizja i inkwizycja w sprawie pobicia Bartłomieja Kilianka przez Jasiona i Ćwieka; początek sprawy Pilaszkiewicza vs Młynarski",
        "osoby_i_podmioty": "Bartłomiej Kilianek; Antoni Pilaszkiewicz (ławnik); Stanisław Bryszkiewicz (pisarz miejski); Jędrzej Jasion [Jesion?]; Wojciech Ćwiek; Matusz Rymarczyk; Matyasz Łapka [Łapko?]; Grzegorz Jardak; Jan Dodatek [Dodałek?]; Kazimierz Pilaszkiewicz; Kazimierz Młynarski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Wizja z 7 II 1757 r. na żądanie Bartłomieja Kilianka przez deputowanych z rady Antoniego Pilaszkiewicza i pisarza Stanisława Bryszkiewicza — oskarżenie Jędrzeja Jasiona [Jesiona?] i Wojciecha Ćwieka o pobicie. 2) Inkwizycja z 11 II 1757 r. z zeznaniami Matusza Rymarczyka, Matyasza Łapki [Łapka?], Grzegorza Jardaka i Jana Dodatka [Dodałka?]. 3) Nagłówek inkwizycji z 16 II 1757 r. Kazimierza Pilaszkiewicza przeciw Młynarskiemu.",
        "transkrypcja": (
            "Actum Feria 2da post Festum Purificationis B. V. Mariae proxima 1757 Anno [7 II 1757].\n"
            "Na Affektacyą Uczciwego Bartłomieja Kilianka Deputowani z Rady Sławetnych Antoniego Pilaszkiewicza Ław. i Stanisława Bryszkiewicza Pisarza Mieyskiego "
            "ktorzy zszedłszy do Domu pomienionego Kilianka lubo żadnej śmierci nie było ponieważ Woźna w tydzień rewidowała... na boku prawym znak nabrzmiały... "
            "Bartłomiej Kilianek daje winę Uczciwym Jędrzejowi Jasionowi [Jesionowi?] y Wojciechowi Ćwiekowi z tego bicia...\n"
            "Feria 6ta ante Festum Sancti Valentini proxima 1757 Anno [11 II 1757]. Inqwisitio ex parte Honestorum Andreae Jesion et Adalberti Ćwiek.\n"
            "Testis Honestus Matusz Rymarczyk sub juramento recognovit ani widział żeby Bartłomieja kto bił tylko słyszał krzyk.\n"
            "2dus Testis Honestus Matyasz Łapka [lub Łapko?] sub juramento recognovit jako słyszał na plebanii krzyk przy czeladzi... więcej nie widział ani słyszał.\n"
            "3us Gregorius Jardak zeznał jako słyszał kiedy się bił Wojciech Ćwiek z Bartłomiejem Kiliankiem.\n"
            "4tus Testis Joannes Dodatek [lub Dodałek?] zeznał jako widział Bartłomieja Kilianka na drodze.\n"
            "Die 16 Febr. 1757. Inqwisitio ex Parte Honesti Casimiri Pilaszkiewicz Contra Famatum Młynarski [ciąg dalszy na fol. 44v]."
        ),
        "uwagi": "Paginacja 44; od tej karty wpisane akty z lutego 1757 r. (odwrócona chronologia poszytu).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 94,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 44v",
        "data_rok": "1757",
        "data_szczegolowa": "16 II i 11 II 1757",
        "kategoria": "Inkwizycje Pilaszkiewicz vs Młynarski oraz Jan Lubartowski vs Marcin Morel (o mięso)",
        "osoby_i_podmioty": "Wojciech Młynarski [Piniarski? / Domaszewski?]; Kazimierz Młynarski; Kazimierz Pilaszkiewicz; Kazimierzowa Pilaszkiewiczowa; Wojciech Potokowicz; Jan Lubartowski; Marcin Morel; Józef Kiszka [Kuszka?]; Chrzanowska (komornica); Łukasz (rewidujący mięso)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie inkwizycji Kazimierza Pilaszkiewicza przeciw Młynarskiemu (zeznają Wojciech Młynarski [Piniarski?] i Wojciech Potokowicz o sprzeczce Młynarskiego z Kazimierzową Pilaszkiewiczową o grunta Jacentego). 2) Inkwizycja z 11 II 1757 r. (Feria 6ta ante Sexagesimam) Jana Lubartowskiego przeciw Marcinowi Morelowi (zeznaje Józef Kiszka [Kuszka?] o mięsie brzydkim w komorze Lubartowskiego i komornicy Chrzanowskiej).",
        "transkrypcja": (
            "[Dokończenie z fol. 44r:] Testis Wojciech Młynarski [lub Piniarski? / Domaszewski?] sub juramento recognovit jako będący w gospodzie... "
            "Kazimierz Młynarski przyszedł tego wieczora... rozmawiał z Kazimierzową Pilaszkiewiczową o Jacentego grunta... Kazimierzowa Pilaszkiewiczowa "
            "obróciwszy się do Młynarskiego... Młynarski... więcej świadek nie widział ani słyszał.\n"
            "2dus Testis Famatus Adalbertus Potokowicz sub consciencyja recognovit jako nie widział żeby Młynarski bił Kazimierzową Pilaszkiewiczową...\n"
            "Inqwisitio ex parte Famati Joannis Lubartowski Contra Famatum Martinum Morel Feria 6ta ante Sexagesimam proxima 1757 [11 II 1757].\n"
            "Testis Honestus Josephus Kiszka [lub Kuszka?] sub consciencyja recognovit przyszedłszy w sobotę... u pana Jana Lubartowskiego gdzie była z Chrzanowską "
            "komornicą Pana Lubartowskiego ta mięso brzydkie czarne y czerwone, po tym pytali się Lubartowskiego co to za mięso... a Jan Lubartowski odpowiedział "
            "że go wyrzuci... Łukasz rewidował ławki... bardzo czarne y brzydkie."
        ),
        "uwagi": "Sprawa sanitarna / rzeźnicza Jana Lubartowskiego z Marcinem Morelem o zepsute mięso w komorze.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 95,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 45r (pag. 45)",
        "data_rok": "1757",
        "data_szczegolowa": "23 VI 1757 [1752?]",
        "kategoria": "Inkwizycja z powództwa Macieja Lubowickiego przeciw Mateuszowi o kradzież rzepy i marchwi",
        "osoby_i_podmioty": "Maciej Lubowicki; Mateusz [?]; Zofia Lubartowska (panna); służąca Macieja Lubowickiego",
        "kwoty_podatki": "22 grosze (wartość rzepy i marchwi)",
        "opis_pozycji": "Inkwizycja w sprawie Macieja Lubowickiego przeciw Mateuszowi z 23 VI 1757 [1752?] r. Zeznania panny Zofii Lubartowskiej oraz dziewczyny służącej Macieja Lubowickiego o rwaniu i sprzedaży rzepy i marchwi za 22 grosze.",
        "transkrypcja": (
            "Feria 6ta ex parte Matiae Lubowicki Contra Matheaum [?] in Crassno ante Diem S. Joannis 1757 [1752?].\n"
            "Testis Zofia Lubartowska Virgo recognovit jako powiedziała jey dziewczyna Macieja Lubowickiego gdy jey się pytała skąd to ma... "
            "odpowiedziała że z rzepy y marchwi urwałam... za 22 groszy...\n"
            "2da Matrona Dziewczyna służąca Macieja Lubowickiego przyznała się iż w rzepie y marchwi... rwała y przedała za to groszy 22... na gospodarstwie..."
        ),
        "uwagi": "Paginacja 45; w dacie rok zapisany niejednoznacznie jako 1757 lub 1752 (kontekst księgi wskazuje na 1757).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 96,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 45v",
        "data_rok": "1756",
        "data_szczegolowa": "31 V 1756",
        "kategoria": "Ugoda Antoniego Ogonkowicza z ławnikiem Szymonem Krzeszowskim o 30 złp",
        "osoby_i_podmioty": "Antoni Ogonkowicz (pracowity, poddany Skarbnika Wybranowskiego); Wybranowski (Skarbnik Lubelski); Szymon Krzeszowski (ławnik kraśnicki); P. Jan Pawski [?]",
        "kwoty_podatki": "30 złp (w 2 ratach)",
        "opis_pozycji": "Ugoda z 31 V 1756 r. (Feria 2da post Dominicam Exaudi) zawarta na ustępie przy P. Janie Pawskim pomiędzy pracowitym Antonim Ogonkowiczem (poddanym Skarbnika Lubelskiego Wybranowskiego) a ławnikiem kraśnickim Szymonem Krzeszowskim. Krzeszowski zobowiązuje się oddać 30 złp w dwóch ratach (po jarmarku i po św. Antonim). Na dole znaki krzyża obu stron.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria Secunda post Dominicam Exaudi anno Domini 1756 [31 V 1756].\n"
            "W sprawie wniesioney przez Pracowitego Antoniego Ogonkowicza Poddanego Wiel. Jmci Pana Wybranowskiego Skarbnika Lubel: a pozwanego "
            "Sławet: Szymona Krzeszowskiego Ławnika Kras: a to o...\n"
            "Sub Eodem Actu. Stanęła zgoda na ustępie przy P. Janie Pawskim [?] pomiędzy Pracowitym Antonim Ogonkowiczem poddanym Jas. Wiel. Jmci Pana "
            "Wybranowskiego Skarbnika Lubelskiego a Sławet. Szymonem Krzeszowskim Ław. Kr. w ten niżej opisany sposób, że obie strony zgodziły się na jednę: "
            "Sławet. Krzeszowski powinien oddać złot. 30 y wszelkie inne zaś pretensye umorzyli między sobą wiecznemi czasy, ta suma oddana powinna być "
            "druga połowa po jarmarku po drugim po S. Antonim. Po uczynioney zgodzie obie strony dla lepszey wiary rękoma własnemi znak krzyża kładąc podpisują się:\n"
            "Antoni Ogonkowicz (+), Szymon Krzeszowski (+)."
        ),
        "uwagi": "Na dole dwa znaki krzyża w kółku (Ogonkowicza i Krzeszowskiego); dukt z 1756 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 97,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 46r (pag. 46)",
        "data_rok": "1757",
        "data_szczegolowa": "5 IX 1757",
        "kategoria": "Zapis Marianny Zdunikowej ze świadkami ugody; manifestacja Grzegorza Jardaka przeciw Matyaszowi Deikowi",
        "osoby_i_podmioty": "Marianna Zdunikowa; Szymon Roszkiewicz [Nowicki?]; Grzegorz Pilaszkiewicz; Stanisław Bryszkiewicz (B. K.); Jan Lubartowski; Antoni Pilaszkiewicz; Adam Zadet [Zadka?]; Jan Barankiewicz (ławnik); Michał Ignacy Krzywicki (wójt i pisarz); Grzegorz Jardak; Matyasz Deik",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Zapis Marianny Zdunikowej z 1757 r. (podpis krzyżykiem przy imieniu syna) wraz z listą 7 świadków i podpisem wójta Michała Ignacego Krzywickiego. 2) Manifestacja z 5 IX 1757 r. (Feria 2da post Festum S. Rosaliae) Grzegorza Jardaka przeciw Matyaszowi Deikowi o napaść w dzień spowiedzi.",
        "transkrypcja": (
            "Dla lepszey wiary jako nie umiejąca pisać z imieniem syna swego podpisuje się znakiem: Marianna Zdunikowa (+) 1757.\n"
            "Byli tym ugodzeniu y zapisie: Sławet: Szymon Roszkiewicz [lub Nowicki?], Grzegorz Pilaszkiewicz, Stanisław Bryszkiewicz B[urmistrz?] K[raśnicki?], "
            "Jan Lubartowski, Antoni Pilaszkiewicz, Adam Zadet [Zadka?], Jan Barankiewicz Ław. Kras:\n"
            "Michael Ignat: Krzywicki advocatus et not: jurat cras: mpp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria Secunda post Festum S. Rosaliae Virginis proximum anno Domini 1757 [5 IX 1757].\n"
            "Przed Urzędem y aktami niniejszemi P. K. stanowszy Personaliter Uciwy Grzegorz Jardak Przed: Kras: solennie y jak najsolenniej manifestował się "
            "y protestował przeciwko uciwego Matyasza Deika Przed: Kras: ktory zapomniawszy boiazni Pana Boga y miłości bliźniego nie mając racyi żadney "
            "do manifestanta, a osobliwie manifestant w ten dzień spowiadał się [ciąg dalszy na fol. 46v]."
        ),
        "uwagi": "Paginacja 46; bogata lista urzędników i świadków z 1757 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 98,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 46v",
        "data_rok": "1757",
        "data_szczegolowa": "5 IX i 9 IX 1757",
        "kategoria": "Dokończenie manifestacji Jardaka; manifestacja towarzysza malarskiego Franciszka Sowińskiego przeciw szewcowi Nowackiemu",
        "osoby_i_podmioty": "Grzegorz Jardak; Matyasz Deik; Franciszek Sowiński (urodzony, towarzysz malarski); Nowacki (mistrz szewski); Dereżowski (mistrz malarski)",
        "kwoty_podatki": "100 talarów (groźba zapłaty za zabicie)",
        "opis_pozycji": "1) Dokończenie manifestacji Grzegorza Jardaka z 5 IX 1757 r. przeciw Matyaszowi Deikowi (lżenie o konie, uderzenie o kramnicę, groźba zabicia w gospodzie i zapłaty stu talarów). 2) Manifestacja z 9 IX 1757 r. (Feria 6ta post Festum S. Rosaliae) urodzonego Franciszka Sowińskiego towarzysza kunsztu malarskiego przeciw mistrzowi szewskiemu Nowackiemu o znieważenie jego i mistrza Dereżowskiego.",
        "transkrypcja": (
            "[Dokończenie z fol. 46r:] ...spowiadał się y komunikował naprzód manifestanta napastował... lżył słowami nieuciwemi: ty psie kłamiesz żeby moie konie "
            "były na szkodzie [?] y pochwyciwszy manifestanta za barki uderzył do kramice, a tak gdziekolwiek obrócił się manifestant za nim chodził y lżył "
            "manifestanta y napastował, y przyszedłszy na gospodę Matyasz Deik nie uwierzywszy manifestantowi... mowił będę cię zabijał jako psa, zapłace za ciebie "
            "sto talerów, a manifestant uchodził przed nim aż nareszcie poszedł na rezydencyą w czym manifestant inqwizycyami dowiedzie jako żadney okazyi "
            "nie dał Deikowi o co iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 6ta post Festum S. Rosaliae Virg: Proxima anno Dni 1757 [9 IX 1757].\n"
            "Przed Urzędem y aktami niniejszemi P. K. stanowszy Personaliter Urodzony Franciszek Sowinski kunsztu malarskiego towarzysz solennie y jak najsolenniej "
            "manifestował się y protestował przeciwko Uciwego Nowackiego kunsztu szewskiego magistra: ktory nie mając racyi do manifestanta żadney łacno [?] "
            "gadał manifestantowi jako by... magistrowi urodzonemu Dereżowskiemu..."
        ),
        "uwagi": "Potwierdzenie konfliktu Jardak vs Deik oraz Sowiński vs Nowacki (por. inkwizycje na skanie #89).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 99,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 47r (pag. 47)",
        "data_rok": "1757",
        "data_szczegolowa": "20 IX i 4 XI 1757",
        "kategoria": "Areszt jurysdykcji wójtowskiej i zawieszenie rady (carebunt activitate); dopiski z 4 XI 1757 r.",
        "osoby_i_podmioty": "Wójt Kraśnicki; Ordynacya Zamoyska; Dziedzic i Protektor; Łukasz Maniesporzek [Niewiesporzek?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Oświadczenie wójta kraśnickiego z 20 IX 1757 r. (Feria 3tia ante Festum S. Mathei) w sprawie dyspersji sądów wójtowskich przez oderwanych ludzi: odwołanie do Dziedzica, Protektora i całej Ordynacji Zamoyskiej oraz zawieszenie aktywności burmistrza i rady (carebunt activitate) do oczyszczenia z kalumnii. 2) Dwa wyblakłe dopiski u dołu z 4 XI 1757 r. (skarga o pobicie i stawiennictwo Łukasza Maniesporzka [Niewiesporzka?]).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 3tia ante Festum S. Mathei Apostoli proxima anno 1757 [20 IX 1757].\n"
            "Ponieważ Rządów Woytowskich były dane paru oderwanych Ludzi, więc ja jako mają dispergować sądów woytowskich tak żeby dalszą dyspozycyą "
            "swoiey jurysdykcyi mieć że... y gdy mieć do dalszey dyspozycyi Jas: Wiel: Imci Pana Dziedzica y Protektora y całey ordynacyi Zamoyskiey opieki "
            "więc ja jurysdykcyą moją woytowską y syndyktem mego areszt czynię do przyjazdu mego y wszystkich moich Ławników którzy wydają sentencyą "
            "żeby się przed sądem moim y całey Rady alias stawał. Bur: oczyszcili się, więc do tego czasu carebunt activitate poki się nie oczyszczą z swoiey kalumniy.\n"
            "[Dopisek lewy u dołu:] Die 4ta 9bris wniesiono... poszedłszy do izby... w głowę bił... siedząc w izbie.\n"
            "[Dopisek prawy u dołu:] Stanął Łukasz Maniesporzek [lub Niewiesporzek?]..."
        ),
        "uwagi": "Paginacja 47; dramatyczny dokument sporu ustrojowego między wójtem a burmistrzem/radą z odwołaniem do Ordynacji Zamoyskiej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 100,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 47v (góra oznaczona 48)",
        "data_rok": "1758",
        "data_szczegolowa": "11 XII 1758 (i bez daty 1757/1758)",
        "kategoria": "Manifestacja Matyasza Tokarczyka przeciw Grzegorzowi Jardakowi; odbiór pieniędzy za skóry; nagłówek z 1758 r.",
        "osoby_i_podmioty": "Matyasz Tokarczyk (młodzian); matka Matyasza Tokarczyka; Grzegorz Jardak (młodzian); P. Siedlecki Siradowski [Sieradowski?]; Antoni Pilinski (ławnik kraśnicki)",
        "kwoty_podatki": "76 groszy; 4 grosze; 122 złp (dukatów)",
        "opis_pozycji": "1) Manifestacja młodziana Matyasza Tokarczyka przeciw młodzianowi Grzegorzowi Jardakowi o pobicie w gospodzie, zranienie wargi pod ławką i uderzenie matki manifestanta o ziemię. 2) Zapiska o odbiorze w Urzędzie Wójtowskim przez P. Siedleckiego Siradowskiego [Sieradowskiego?] należności za skóry (122 złp) przy obecności ławnika Antoniego Pilinskiego. 3) Wyblakły nagłówek roków z 11 XII 1758 r. (Feria 2da post Festum B. V. M. Conceptionis).",
        "transkrypcja": (
            "Przed Urzędem y aktami niniejszemi P. K. stanowszy Personaliter Matyasz Tokarczyk młodziano solennie y jak naysolemniey manifestował się "
            "y protestował przeciw Grzegorza Jardaka młodziana ktory zapomniawszy boiazni P. Boga y miłości bliźniego śmiał manifestanta na gospodzie uderzyć "
            "w gębe y w piersi y tłukł wywróciwszy na ziemię co się podobało bił nogami y pod ławką wargę zranił, ktora rana na członek, w dłoni y piersi "
            "także pięściami był w głowę iż na uszy nie słyszy, o którą krzywdę swoią manifestant jako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. Także y matkę manifestanta tenże Grzegorz Jardak uderzył o ziemię dwa razy iż naprawę ręki potrzebuje ponieważ w nię nie może robić.\n"
            "Sub eodem actu. Odebrał w Urzędzie Woytowskim Imci P. Siedlecki Siradowski [Sieradowski?] Gutt [?] Ornaków Lachowski za skury przyrzekł 76 gro... "
            "reszta zostaje u Antoniego... y co do siedmy nie dostaje złot. 4 gro. 4 a to jest suma wynosi złot. 122. Dukatów. Przystawał: Antoni Pilinski Ław. Kr.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria Secunda post Festum B. V. M. Conceptionis 1758 anno [11 XII 1758]."
        ),
        "uwagi": "Na górze karty zapis '48'; na dole bardzo wyblakły nagłówek z grudnia 1758 r.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25
data.extend(new_scans)
assert len(data) == 100

with open("main_data_j24_part4.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part4.json, liczba rekordów:", len(data))
