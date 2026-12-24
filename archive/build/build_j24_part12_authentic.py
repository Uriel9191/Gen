import json

with open("main_data_j24_part11.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 276,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 133v",
        "data_rok": "1759",
        "data_szczegolowa": "27 VIII 1759",
        "kategoria": "Zeznania świadków (Helena Ptaszczykowa, Leybusiewicz Struski, Wawrzyniec Pałukowski) i dekret w sprawie Matyasza Ptaszczyka ze Stróży przeciw Pawłowi Strudze",
        "osoby_i_podmioty": "Helena Ptaszczykowa (ze Stróży); Leybusiewicz Struski (obywatel kraśnicki); Paweł Struga; Matyasz Ptaszczyk (ze Stróży); Wawrzyniec Pałukowski (mularz z Sieniawy); Andrzej Kis [Kos?]",
        "kwoty_podatki": "4 grzywny sądowi per medium",
        "opis_pozycji": "1) Zeznania świadków w sprawie Matyasza Ptaszczyka ze Stróży przeciw Pawłowi Strudze: Heleny Ptaszczykowej, starozakonnego Leybusiewicza Struskiego oraz mularza Wawrzyńca Pałukowskiego rodem z Sieniawy. 2) Wyrok skazujący Pawła Strugę za pobicie Ptaszczyka i jego żony na 4 grzywny sądowi po połowie oraz dobrowolne więzienie (z odesłaniem aktora do dworu na pana Andrzeja Kisa).",
        "transkrypcja": (
            "Testis secundus Helena Ptaszczykowa ex eadem villa Stróża poddana zeznała Hoc ipsum recognovit et confirmavit.\n"
            "Testis Starozakonny Leybusiewicz Struski obyw. krasn. Hoc ipsum recognovit.\n"
            "Sub eodem actu. Interrogatorya ex citata parte Honesti Pauli Struga Contra Laboriosum Matthiam Ptaszczyk ex villa Stróża.\n"
            "Testis Honestus Laurentius Pałukowski mularz z miasta Sieniawy rodem zeznał Hoc ipsum sub conscientia confirmavit.\n"
            "Sub eodem actu. W sprawie przez pracowitego Matyasza Ptaszczyka ze wsi Stróży poddanego oraz żony swoiey aktorów sprawy z iedney, "
            "a pozwanego uczciwego Pawła Strugi M.K. z drugiey, a to racyone aktora pobicia y żony tegoż jako obdukcya świadczy... "
            "Sąd nasz obopólny schyliwszy się do sprawiedliwości nakazuie ażeby pozwany za pobicie aktora y żony ma dać grzywien 4 sądowi per "
            "medium, salve zaś zostawuie się aktorowi do dworu na pana uczciwego Andrzeja Kisa [Kosa?]. Po przeczytanym Dekrecie pozwany "
            "powinien pójść na więzienie dobrowolne y póty siedzieć będzie póki stronie y sądowi nie uspokoi aktor [ciąg dalszy na fol. 134r]."
        ),
        "uwagi": "Początek Partii 12 (skany 276–300); wyrok w sprawie poddanych ze Stróży.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 277,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 134r (pag. 134)",
        "data_rok": "1759",
        "data_szczegolowa": "27–29 VIII 1759 (Feria 4ta post Festum S. Augustini)",
        "kategoria": "Dokończenie dekretu ze Strugą; sprawa Antoniego Suliczyńskiego przeciw Michałowi Posuniakowi o poduszkę; sprawa Tomasza Łykasa przeciw wdowie Mogilakowej",
        "osoby_i_podmioty": "Antoni Suliczyński (ławnik); Michał Posuniak; syn Michała Posuniaka (Stanisław); Tomasz Łykas (winiarz); Anna Mogilakowa [Strzelecka] (wdowa); Andrzej Mogiła alias Strzelecki (zmarły)",
        "kwoty_podatki": "zgubiona poduszka; pozostałe rzeczy po zmarłym",
        "opis_pozycji": "1) Dokończenie dekretu Ptaszczyka ze Strugą. 2) Sprawa ławnika Antoniego Suliczyńskiego przeciw Michałowi Posuniakowi o zgubioną poduszkę (dylacja do środy, syn pozwanego skierowany do więzienia za klatkę). 3) Sesja z 29 VIII 1759 r.: sprawa winiarza Tomasza Łykasa przeciw Annie wdowie Mogilakowej po nieboszczyku Andrzeju Mogile alias Strzeleckim o rzeczy pozostałe po żonie (dylacja do piątku).",
        "transkrypcja": (
            "aktor kontentował się Dekretem, pozwany także.\n"
            "Sub eodem actu. W sprawie przez Sławet. [Antoniego] Suliczyńskiego Ł.K. aktora sprawy z iedney, a pozwanego uczciwego Michała "
            "Posuniaka M.K. z drugiey, a to racyone poduszki zgubioney... Sąd nasz uważywszy circumstancye daie dylacyą do środy następuiącey "
            "ażeby obie strony z lepszymi stawali dokumentami, a osobliwie pozwany tak żonę jako y syna stawit sądowi... syn zaś pozwanego "
            "powinien pójść na więzienie za klatkę póki sąd sprawiedliwości nie stanie.\n"
            "Actum Coram Officio Advocatiali Cons. et Scabinali Jurato Crasn. Feria 4ta post Festum Sancti Augustini Episcopi 1759 anno [29 VIII 1759].\n"
            "W sprawie przez Tomasza Łykasa winiarza aktora sprawy z iedney, a pozwany Anny wdowy mogilakowej po nieboszczyku Andrzeju Mogile "
            "alias Strzeleckim z drugiey, a to racyone rzeczy pozostałych aktora żony... Sąd nasz uważywszy wszelkie circumstancye daie "
            "dylacyą do piątku następującego [ciąg dalszy na fol. 134v]."
        ),
        "uwagi": "Paginacja 134; sesja z 29 VIII 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 278,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 134v",
        "data_rok": "1759",
        "data_szczegolowa": "29 VIII 1759",
        "kategoria": "Dokończenie dylacji Łykasa z Mogilakową; dekret Antoniego Suliczyńskiego przeciw Stanisławowi Posuniakowi o poduszkę",
        "osoby_i_podmioty": "Tomasz Łykas; Anna Mogilakowa; Wawrzyńcowa Posuniakowa; Antoni Suliczyński (ławnik); Michał Posuniak; Stanisław Posuniak (syn Michała)",
        "kwoty_podatki": "3 zł 14 gr (płótno po 20 gr łokieć); 3,5 grzywny sądowi per medium",
        "opis_pozycji": "1) Dokończenie dylacji w sprawie Tomasza Łykasa z Anną Mogilakową (z wzmianką o pretensji długu Wawrzyńcowej Posuniakowej). 2) Dekret w sprawie ławnika Antoniego Suliczyńskiego przeciw Stanisławowi, synowi Michała Posuniaka, o przywłaszczenie poduszki (płótno wartości 3 zł 14 gr): nakaz przysięgi powoda z żoną, 3,5 grzywny sądowi po połowie oraz uroczyste przeproszenie w domu powoda.",
        "transkrypcja": (
            "ażeby obie strony z lepszymi stawały dokumentami tak na dowód jako na odwód, a uczciwa Wawrzyńcowa Posuniakowa ma pretensyą "
            "strony długu przed sądem naszym skarżyła się.\n"
            "Sub eodem actu. W sprawie przez Sławetnego Antoniego Suliczyńskiego Ł.K. aktora sprawy z iedney, a pozwanego Michała Posuniaka "
            "syna Stanisława z drugiey, a to racyone poduszki jako aktorowa żona pytała się przed sądem naszym mówiąc że mnie syn pozwanego "
            "prosił o pożyczenie poduszki, ta poduszka jeszcze nie była obrobiona z płótna łokieć był po gro. 20 co uczyni summa złot. 3 "
            "gro. 14... Sąd niniejszy obopólny schyliwszy się nakazuie ażeby aktor juramentem poprawił z żoną swoią formą jako mnie syn "
            "pozwanego prosił o pożyczenie poduszki... po wykonanym juramencie pozwany za syna pro god... ma dać grzywien pół czwarty "
            "sądowi per medium y więzić się póty strony y sądu nie uspokoi y do tego aktora przez ludzi godnych powinien w domu jego "
            "solennie przeprosić."
        ),
        "uwagi": "Ostatni skan z warstwy 1759 r. przed przejściem do sekcji z roku 1749.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 279,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 135r (pag. 135)",
        "data_rok": "1749",
        "data_szczegolowa": "17–18 VII 1749 (Feria 5ta i 6ta post Festum S. Margarithae)",
        "kategoria": "Manifestacja Mikołaja Nowaczka przeciw Tomaszowi Młynarczykowi o pomówienie i ugryzienie; sprawa Michała Posuniaka z Łukaszem Krzeszowskim o domek z 1745 r.",
        "osoby_i_podmioty": "Mikołaj Nowaczek [Nowak]; Tomasz Młynarczyk; Michał Posuniak [Posoniak]; Łukasz Krzeszowski",
        "kwoty_podatki": "domek z ogródkiem (sprzedaż z 1745 r.)",
        "opis_pozycji": "Początek zachowanej w woluminie starszej warstwy akt z 1749 r.: 1) Manifestacja z 17 VII 1749 r. Mikołaja Nowaczka przeciw Tomaszowi Młynarczykowi o zadanie cudzołóstwa przy ludziach i ugryzienie w palec lewej ręki aż do krwi. 2) Sprawa z 18 VII 1749 r. między Michałem Posuniakiem a Łukaszem Krzeszowskim o domek z ogródkiem sprzedany w 1745 r. (dylacja do środy).",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasni. Feria Quinta post Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Domini 1749 [17 VII 1749].\n"
            "Przed tymże Urzędem personaliter stanąwszy uczciwy Mikołaj Nowaczek przedmieszczanin kraśnicki solennie z wielkim żalem manifestował "
            "się przeciw uczciwemu Tomaszowi Młynarczykowi który wiedzący dobrze że manifestant z swoją żoną w stadle małżeńskim żyją "
            "poczciwie mieszkają jako tego jasny iest dowód że się dziatek dochowali, a tenże pomieniony Tomasz Młynarczyk manifestantowi przy "
            "ludziach zadał że sypiasz z innemi y to zadawszy w gębę dał manifestantowi y członek u lewey ręki zębami manifestantowi do krwi "
            "pokąsał...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae Virginis et Mart. Proxima 1749 [18 VII 1749].\n"
            "W sprawie y akcyi między uczciwym Michałem Posoniakiem [Posuniakiem] aktorem a pozwanym Sławetnym Łukaszem Krzeszowskim a to "
            "racyone przedanego domku y z ogródkiem któren przedał aktor pozwanemu sub actu Feria Secunda post Dominicam Rogationum in Anno "
            "1745... Sąd tedy między stronami sprawy wyrozumiawszy daie dylacyą do środy przyszłej..."
        ),
        "uwagi": "Paginacja 135; zmiana ręki pisarskiej i chronologiczny przeskok do roku 1749.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 280,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 135v",
        "data_rok": "1749",
        "data_szczegolowa": "18 VII 1749",
        "kategoria": "Dekret Katarzyny Tokarzowej przeciw Janowi Wiatrkowi o sznur na Rabińcu; dekret Mikołaja Nowaczka przeciw Wojciechowi Bąkowskiemu o pasiekę",
        "osoby_i_podmioty": "Katarzyna Tokarzowa (wdowa); Jan Wiatrek; Mikołaj Nowaczek [Nowak]; Wojciech Bąkowski [Łakowski?]",
        "kwoty_podatki": "sznur Starobratowski na Rabińcu; 16 zł 15 gr; 6 zł; 5 zł; pniaki pszczół i woszczyna",
        "opis_pozycji": "1) Wyrok w sprawie wdowy Katarzyny Tokarzowej przeciw Janowi Wiatrkowi o sznur roli zwany Starobratowski na Rabińcu (nakaz rozmierzenia przez ludzi i 1 grzywna kary za sianie na nierozdzielonym sznurze). 2) Dekret w sprawie Mikołaja Nowaczka przeciw Wojciechowi Bąkowskiemu [Łakowskiemu?] o rozliczenia za pszczoły, pniaki, jęczmień (4 zł), siekierę (1 zł) i woszczynę (razem 5 zł gotówką i zwrot półroika).",
        "transkrypcja": (
            "W sprawie y akcyi między uczciwą Katarzyną Tokarzową wdową aktorką a pozwanym uczciwym Janem Wiatrkiem a to racyone sznuru na "
            "Rabińcu zwanego Starobratowskiego... Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby sobie wzięli po jednym człowieku "
            "aby ci ludzie uważywszy siłę mogło tego być... to zaś że się ważył na rozdzielonym sznurze siać ma dać stronie y sądowi po "
            "grzywnie jednej...\n"
            "Sub eodem actu. W sprawie y akcyi między uczciwym Mikołajem Nowaczkiem aktorem a pozwanym uczciwym Wojciechem Bąkowskim "
            "[Łakowskim?] a to racyone winnych zł szesnaście y groszy piętnaście naprzód pożyczonych zł 4, item za jęczmień zł 6... na "
            "pszczoły pniaków starych y półroiek... na siekierę zł 1... Sąd nakazuie pozwanemu ażeby dał aktorowi za ten półroiek obiecany "
            "y pniak co mu spadły pszczoły y za woszczynę dał pniak pszczół y pieniędzy gotowemi za wszystkie pretensye złotych pięć."
        ),
        "uwagi": "Barwne rozliczenie pasieczne z 1749 r. (pniaki, półrojek, woszczyna).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 281,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 136r (pag. 136)",
        "data_rok": "1749",
        "data_szczegolowa": "18–23 VII 1749 (Feria 4ta ante Festum S. Jacobi)",
        "kategoria": "Dekret Mikołaja Nowaczka przeciw Jadwidze Tokarzowej; manifestacja Jana Szubartowskiego; zeznania Macieja Strugi i Antoniego Troyczaka",
        "osoby_i_podmioty": "Mikołaj Nowaczek [Nowak]; Jadwiga Tokarzowa (wdowa); Jan Szubartowski; Antoni Pilaszkiewicz; Michał Posuniak [Posoniak]; Maciej Struga (świadek); Antoni Troyczak (świadek); Łukasz Krzeszowski; Łoziński",
        "kwoty_podatki": "14 zł (dwie raty po 7 zł); ćwierć Chudowska",
        "opis_pozycji": "1) Wyrok z 18 VII 1749 r. nakazujący wdowie Jadwidze Tokarzowej spłatę 14 zł Mikołajowi Nowaczkowi w dwóch ratach po 7 zł. 2) Manifestacja Jana Szubartowskiego przeciw Antoniemu Pilaszkiewiczowi o niepopieranie rozpoczętej sprawy. 3) Sesja z 23 VII 1749 r.: zeznania Macieja Strugi i Antoniego Troyczaka na instancję Michała Posuniaka w sprawie ćwierci Chudowskiej [Chądowskiej?] i chałupy przejętej przez Łukasza Krzeszowskiego za rozkazem pana Łozińskiego.",
        "transkrypcja": (
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Mikołajem Nowaczkiem aktorem a pozwaną uczciwą Jadwigą Tokarzową wdową a to "
            "racyone złotych czternaście aktorowi winnych. Sąd nakazuie pozwanej ażeby aktorowi oddała dwiema ratami po złotych siedm: "
            "pierwsza po świętym Bartłomieju nazajutrz, druga rata po świętym Franciszku Wyznawcy także nazajutrz.\n"
            "Sub Eodem Actu. Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Szubartowski solennie manifestował się przeciw "
            "Sławetnemu Antoniemu Pilaszkiewiczowi iż zacząwszy prawo z manifestantem a sprawy nie popiera aby się mogło czym prędzej skończyć.\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Jacobi Apostoli Proxima Anno Dni 1749 [23 VII 1749].\n"
            "Na Instancyą Uczciwego Michała Posoniaka [Posuniaka] wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Maciey Struga sub conscientia zeznał iż ja otrzymawszy konsens od Wielmożnego IMci Pana Kommissarza na "
            "ćwierć Chudowską [Chądowską?]... umówiłem się z Antonim Troyczakiem aby mi wygodził ćwiercią żyta... Dowiedziawszy się Łukasz "
            "Krzeszowski że ja ćwierć puściłem Troyczakowi udał się do IMci Pana Łozińskiego... y kazał oddać wszystko od Troyczaka a ćwierć "
            "żeby on otrzymał...\n"
            "2dus Testis zeznał Antoni Troyczak że mnie to Łukasz Krzeszowski oddał com ja dał Maciejowi Strudze... że w owey chałupie "
            "nie będę mieszkał którą kupiłem od Michała Posoniaka."
        ),
        "uwagi": "Paginacja 136; sesja z 23 VII 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 282,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 136v",
        "data_rok": "1749",
        "data_szczegolowa": "23–28 VII 1749 (Feria Secunda ante Festum S. Petri in Vinculis)",
        "kategoria": "Dalsze zeznania w sprawie Posuniaka z Krzeszowskim (Maryna Bąkowska, Adam Posuniak); obdukcja Marcinowej Madeyczykowej przeciw mężowi",
        "osoby_i_podmioty": "Maryna Bąkowska [Bączkowska?] (świadek); żona Łukasza Krzeszowskiego; Michał Posuniak [Posoniak]; Adam Posuniak (świadek); Łukasz Krzeszowski; Marcinowa Madeyczykowa; Marcin Madeyczyk (mąż)",
        "kwoty_podatki": "chałupa i warzywo",
        "opis_pozycji": "1) Zeznania 3. świadka Maryny Bąkowskiej [Bączkowskiej?] i 4. świadka Adama Posuniaka w sprawie Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu oraz odesłanie stron na komplanację przyjacielską. 2) Sesja z 28 VII 1749 r.: obdukcja ran uczciwej Marcinowej Madeyczykowej (zbite ręce, ramię, wyrywane włosy), która o pobicie oskarża własnego męża.",
        "transkrypcja": (
            "3tius Testis Uczciwa Maryna Bąkowska [Bączkowska?] zeznała żem słyszała suplikowanie Łukaszowey Krzeszowskiey wyganiając zdrowo "
            "ze swoiey y ona sobie... że smutek za smutkiem miała mi pieniądze Michała Posoniakowa oddać ani oddaie.\n"
            "4tus Testis Uczciwy Adam Posoniak [Posuniak] zeznał że będąc w nowej chałupie Łukaszowa Krzeszowska żaliła się przede mną że "
            "nie mam szczęścia w tey chałupie gdyż mi dzieci mrą, gdyby mi pieniądze wrócili to bym im z chałupy ustąpiła...\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Michałem Posoniakiem aktorem a pozwanym Sławetnym Łukaszem Krzeszowskim "
            "a to racyone wrócenia pieniędzy za tę chałupę którą kupił pozwany od aktora y o warzywo które zasiali... Sąd zdaie ich na "
            "przyiaciół aby obie strony po dwóch ludzi na komplanacyą wzięli...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Petri in Vinculis Proxima Anno Dni 1749 [28 VII 1749].\n"
            "Obductia Uczciwey Marcinowey Madeyczykowey na łopatce lewey i prawey razów pięć sinich y krwią zaszłych, na ręce lewey razów "
            "kilka... na prawym ramieniu raz siny... włosy z głowy wyrwane, któremu pobiciu daie winę mężowi swemu."
        ),
        "uwagi": "Sesja z 28 VII 1749 r.; sprawa przemocy domowej wobec Marcinowej Madeyczykowej.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 283,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 137r (pag. 137)",
        "data_rok": "1749",
        "data_szczegolowa": "28 VII 1749",
        "kategoria": "Manifestacja Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu; dekret Wojciecha Tokarczyka przeciw Ewie Tokarczykowej",
        "osoby_i_podmioty": "Michał Posuniak [Posoniak]; Agnieszka (żona Michała Posuniaka); Łukasz Krzeszowski; Wojciech Tokarczyk; Ewa Tokarczykówna [Tokarczykowa]; Wojciech Wilczyński",
        "kwoty_podatki": "44 gr 10 denarów; 20 zł",
        "opis_pozycji": "1) Manifestacja Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu o niedopuszczenie do zbioru warzywa z ogródka przy sprzedanej chałupie i niestawienie przyjaciół do komplanacji. 2) Początek dekretu w sprawie Wojciecha Tokarczyka przeciw Ewie Tokarczykowej [Tokarczykównie] o zboże na ćwierci Tokarzowskiej (opiekun Wojciech Wilczyński, rozliczenie 44 gr 10 i 20 zł).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy uczciwy Michał Posoniak [Posuniak] solennie manifestował się przeciw Sławetnemu "
            "Łukaszowi Krzeszowskiemu... racyone wrócenia pieniędzy za chałupę którą byli przedali Michał Posoniak z Agnieszką małżonką "
            "swoią pomienionemu Łukaszowi Krzeszowskiemu... teraz temu Dekretowi uczynił contraventio pomieniony Łukasz Krzeszowski że "
            "manifestant swoich ludzi dwóch sprowadził a Łukasz Krzeszowski nie chciał sprowadzić.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Wojciechem Tokarczykiem aktorem sprawy a pozwaną uczciwą Ewą Tokarczykową "
            "a to racyone zasianego zboża na ćwierci Tokarzowskiey którey ćwiercią opiekował się uczciwy Wojciech Wilczyński y wszelkie "
            "powinności tak dworskie jak y mieyskie podatki płacił aż do tych czas, a pomieniona Ewa Tokarzówna będący na służbie o niczym "
            "nie wiedziała... Tenże pomieniony Wojciech Wilczyński... zaciągnął długu na tęż ćwierć u Wojciecha Tokarczyka złotych czterdziestu "
            "sześciu... od której to Ewy Tokarzówny panny wziął za swoią kwaterę złotych 44 gr 10 według Dekretu z których pieniędzy dał "
            "złotych dwadzieścia Wojciechowi Tokarczykowi... [ciąg dalszy na fol. 137v]."
        ),
        "uwagi": "Paginacja 137; rozliczenie opiekuńcze Wojciecha Wilczyńskiego nad gruntem Ewy Tokarzówny.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 284,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 137v",
        "data_rok": "1749",
        "data_szczegolowa": "28–30 VII 1749 (Feria Quarta ante Festum S. Petri in Vinculis)",
        "kategoria": "Dokończenie dekretu Tokarczyka z Tokarzówną; wzajemne manifestacje Marcina Morela i żołnierza Jana Politańskiego",
        "osoby_i_podmioty": "Wojciech Tokarczyk; Ewa Tokarczykówna; Wojciech Wilczyński; Marcin Morel; Jan Politański (żołnierz); Łukasz Głowacki",
        "kwoty_podatki": "dwa zagony grochu; trzeci snopek kwatery",
        "opis_pozycji": "1) Dokończenie dekretu Wojciecha Tokarczyka z Ewą Tokarczykówną (podział grochu i żyta). 2) Sesja z 30 VII 1749 r.: manifestacja Marcina Morela przeciw żołnierzowi Janowi Politańskiemu z komendy stacjonującej w Kraśniku o wywleczenie za czuprynę do drzwi i pobicie. 3) Początek remanifestacji Jana Politańskiego przeciw Marcinowi Morelowi o zuchwałe słowa o szlachcie w Ordynacji i podarcie odzieży.",
        "transkrypcja": (
            "aby sam sprzątał a co zaś na drugiej kwaterze Ewy Tokarczykowej... krom grochu... ma jej dać dwa zagony Wojciech Tokarczyk "
            "lub trzeci snopek kwatery...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Dominicam Festum Sancti Petri in Vinculis Proxima Anno Dni 1749 [30 VII 1749].\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi personaliter stanąwszy uczciwy Marcin Morel z wielkim żalem manifestował się przeciw "
            "Panu Janowi Politańskiemu który niemaiący żadney pretensyi do manifestanta tylko manifestant maiący urazę do Łukasza Głowackiego "
            "quondam przedmieszczanina kraśnickiego a teraz żołnierza kommendy tey która w Kraśniku stoi, pod którey kommendy żołnierzów "
            "zostawszy... a Pan Politański w tę sprawę wmięszawszy się dał manifestantowi w gębę, potym uchwyciwszy za czuprynę ciągnął "
            "aż do drzwi y nogą uderzył w piersi y za ucho...\n"
            "Sub Eodem Actu. Przed tymże Urzędem osobiście stanąwszy Pan Jan Politański solennie remanifestował przeciw uczciwemu Marcinowi "
            "Morelowi który to... słowy nieuczciwemi zelżył że tu w Ordynacyi szlachty nie potrzeba y tak się może stać jako Stryjów stać "
            "[ciąg dalszy na fol. 138r]."
        ),
        "uwagi": "Sesja z 30 VII 1749 r.; zatarg mieszczanina Marcina Morela z żołnierzem garnizonowym Janem Politańskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 285,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 138r (pag. 138)",
        "data_rok": "1749",
        "data_szczegolowa": "30 VII – 4 VIII 1749 (Sabbatho post S. Petri in Vinculis; Feria 2da ante Transmutationis)",
        "kategoria": "Dokończenie remanifestacji Politańskiego; dekret Ewy Tokarzówny z Jadwigą Tokarzową; manifestacja Stanisława Zaruskiego przeciw złotnikowi Herszkowi",
        "osoby_i_podmioty": "Jan Politański; Marcin Morel; Ewa Tokarzówna; Jadwiga Tokarzowa (wdowa); Wojciech Wilczyński; Stanisław Zaruski; Herszek Abraamowicz (złotnik kraśnicki)",
        "kwoty_podatki": "trzeci snopek; 4 snopki na kopczyznę",
        "opis_pozycji": "1) Dokończenie remanifestacji Jana Politańskiego (podarcie kołmana od wylotów aż do guzików). 2) Wyrok z 2 VIII 1749 r. w sprawie panny Ewy Tokarzówny przeciw wdowie Jadwidze Tokarzowej o staje żyta (trzeci snopek dla brata, 4 snopki na kopczyznę). 3) Sesja z 4 VIII 1749 r.: początek manifestacji Stanisława Zaruskiego przeciw złotnikowi kraśnickiemu Herszkowi Abraamowiczowi.",
        "transkrypcja": (
            "mi podarł kołman na obu bokach od wylotów aż do zaszycia guzikami y lewego [manifestanta] chciał uchwycić za czuprynę...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sancti Petri in Vinculis Proxima Anno Dni 1749 [2 VIII 1749].\n"
            "W sprawie y akcyi między uczciwą Ewą Tokarzówną panną aktorką a pozwaną uczciwą Jadwigą Tokarzową wdową a to racyone staia żyta "
            "które żyto zasiane na ćwierci aktorki... gdyż jeszcze na ten czas na służbie tylko miała pozwolenie od Wojciecha Wilczyńskiego...\n"
            "Sąd nakazuie ażeby tego żyta trzeci snop do brata, na potym zaś nie ma pociągać aktorka pozwanej do żadney powinności dworskiey "
            "z tego staja tylko pozwana ma zostawić na kopczyznę cztery snopki.\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Transmutationis Christi Domini Proxima Anno Dni 1749 [4 VIII 1749].\n"
            "Przed Urzędem y Aktami Ninieyszemi Wójtowskiemi y Ławniczemi Przysięgłemi Kraśnickiemi personaliter stanąwszy Pan Stanisław "
            "Zaruski solennie się z wielkim żalem manifestował przeciw Niewiernemu Herszkowi Abraamowiczowi Złotnikowi Obywatelowi "
            "Kraśnickiemu który zapomniawszy boiaźni Bożey [ciąg dalszy na fol. 138v]."
        ),
        "uwagi": "Paginacja 138; sesje z 2 i 4 VIII 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 286,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 138v",
        "data_rok": "1749",
        "data_szczegolowa": "4 VIII 1749",
        "kategoria": "Dokończenie manifestacji Stanisława Zaruskiego przeciw złotnikowi Herszkowi; zeznanie Wojciecha Dorobowicza w sprawie Posuniaka z Krzeszowskim",
        "osoby_i_podmioty": "Stanisław Zaruski; Herszek Abraamowicz (złotnik); Michał Posuniak [Posoniak]; Wojciech Dorobowicz [Doroszkowicz?] (świadek); Łukasz Krzeszowski",
        "kwoty_podatki": "sygnet; 70 zł / 50 zł (chałupa i 2 grządki)",
        "opis_pozycji": "1) Dokończenie manifestacji Stanisława Zaruskiego przeciw złotnikowi Herszkowi Abraamowiczowi o niewykonanie zamówionego sygnetu w terminie, uderzenie pięścią w nos i wyrwanie szabli z pochwy od boku. 2) Zeznanie 1. świadka Sławetnego Wojciecha Dorobowicza [Doroszkowicza?] na instancję Michała Posuniaka w sprawie sprzedaży chałupy i 2 grządek Łukaszowi Krzeszowskiemu w 1745 r.",
        "transkrypcja": (
            "go manifestanta uderzył pięścią w nos aż go krew oblała... z tey racyi że miawszy manifestant sygnet u pomienionego złotnika "
            "zamówiony zrobić w przeszłym tygodniu y wyrychtować pod wymówieniem... po który sygnet przyszedłszy manifestant upominał "
            "że miał bydz gotowy, po tym niewygotowawszy na czas naznaczony słowy począł lżyć manifestant złotnika... przy których słowach "
            "uderzył manifestanta w nos, potym wyrwawszy szablę z pochwy od boku y uciekł...\n"
            "Sub Eodem Actu. Na Instancyą Uczciwego Michała Posoniaka wysłuchana iest Inkwizycya:\n"
            "1mus Testis Sławetny Woyciech Dorobowicz [Doroszkowicz?] sub conscientia zeznał iż ja w roku 1745 przedaiący pomieniony Michał "
            "Posoniak temu Łukaszowi Krzeszowskiemu chałupę y z ogródkiem byłem przy targu za którą chałupę z dwiema grządek... za złotych "
            "siedmdziesiąt a Łukasz Krzeszowski nie dawał tylko pięćdziesiąt... iż tu w chałupie y za rok albo za dwa nie będę mieszkał "
            "tym wprzódy do chałupy wprowadził się... y grządki odebrał."
        ),
        "uwagi": "Zatarg szlachcica Stanisława Zaruskiego ze złotnikiem żydowskim o sygnet i wyrwaną szablę.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 287,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 139r (pag. 139)",
        "data_rok": "1749",
        "data_szczegolowa": "8 VIII 1749 (Feria Sexta ante Festum S. Laurentii)",
        "kategoria": "Wizja szkody w życie Wojciecha Busia; skarga Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu o chałupę i warzywo",
        "osoby_i_podmioty": "Wojciech Buś; Antoni Suliczyński [Lewicki?]; Kazimierz Słomkowski; syn Grzegorza Pilaszkiewicza; Grzegorz Pilaszkiewicz (burmistrz); Michał Posuniak [Posoniak]; Łukasz Krzeszowski",
        "kwoty_podatki": "10 snopów żyta; 70 zł / 50 zł",
        "opis_pozycji": "1) Sesja z 8 VIII 1749 r. (piątek przed św. Wawrzyńcem): wizja szkody w życie w kopach wyrządzonej Wojciechowi Busiowi (10 snopów potarganych), dokonana przez Antoniego Suliczyńskiego [Lewickiego?] i Kazimierza Słomkowskiego — winę przypisano synowi burmistrza Grzegorza Pilaszkiewicza. 2) Skarga Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu o niedotrzymanie umowy mieszkania przez dwa lata, zabranie warzywa i pomówienie w Potoku i Urzędowie.",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sancti Laurentii Martyris Proxima 1749 [8 VIII 1749].\n"
            "Wizya szkody poczynioney w życie w kopach uczciwemu Woyciechowi Busiowi, do którey szkody byli deputowani Sławetni Antoni "
            "Suliczyński [Lewicki?] y Kazimierz Słomkowski, teyże szkody uznali snopów dziesięć... potargane żyto... teyże szkody uczynienia "
            "daie winę pomieniony Woyciech Buś Sławetnego Grzegorza Pilaszkiewicza Burmistrza Kraśnickiego synowi.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Michałem Posoniakiem aktorem a pozwanym Sławetnym Łukaszem Krzeszowskim "
            "te pomienione strony wniosły skargę przed sąd... lubo będący na ten czas w biedzie nie mogę kupca lepszego na chałupę dostać "
            "y z ogródkiem... puściłem za złotych pięćdziesiąt gdyż mi deklarował przy ludziach wiary godnych że miał w tey chałupie po "
            "odebraniu złotych pięćdziesiąt mieszkać przez dwa roki... co tych dwóch rzeczy nie dotrzymał mi Łukasz Krzeszowski bo mnie "
            "wprzódy z chałupy wygował y warzywo co moia żona opletła wprowadziwszy się do chałupy odebrał, a po tym żalił się Łukasz "
            "Krzeszowski na aktora y jego małżonkę że mnie udali przed pastuszyną idącą na odpust do świętej Otylii do Urzędowa... "
            "[ciąg dalszy na fol. 139v]."
        ),
        "uwagi": "Paginacja 139; wzmianka o odpuście św. Otylii w Urzędowie.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 288,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 139v",
        "data_rok": "1749",
        "data_szczegolowa": "8 i 16 VIII 1749 (Sabbatho post Assumptionis)",
        "kategoria": "Dekret wójta Szymona Marszałkowskiego w sprawie Posuniaka z Krzeszowskim; zeznanie Józefa Ziutkowskiego w sporze kramarzy",
        "osoby_i_podmioty": "Michał Posuniak [Posoniak]; Łukasz Krzeszowski; żona Łukasza Krzeszowskiego; Szymon Marszałkowski (wójt kraśnicki); Mateusz Szudłt [Szuldt?] (kramarz); Józef Ziutkowski [Ziółkowski?] (kramarz, świadek)",
        "kwoty_podatki": "10 zł za chałupę; 5 zł za warzywo",
        "opis_pozycji": "1) Wyrok z 8 VIII 1749 r. pod przewodnictwem wójta Szymona Marszałkowskiego w sprawie Michała Posuniaka przeciw Łukaszowi Krzeszowskiemu: nakaz zapłaty 10 zł za chałupę i 5 zł za warzywo oraz manifestacja przeciw żonie Krzeszowskiego za obelgę wobec całej rodziny Posuniaków. 2) Sesja z 16 VIII 1749 r. (sobota po Wniebowzięciu NMP): początek zeznania kramarza Józefa Ziutkowskiego na instancję Mateusza Szudłta [Szuldta?].",
        "transkrypcja": (
            "Sąd między stronami wyrozumiawszy... nakazuie pozwanemu aby dał aktorowi z chałupy złotych dziesięć a za warzywo złotych pięć.\n"
            "Sub Eodem Actu. Zasiadszy na sąd Zacnie Sławetny Szymon Marszałek [Marszałkowski] Wóyt Kraśnicki między uczciwym Michałem "
            "Posoniakiem y Sławetnym Łukaszem Krzeszowskim... po przeczytanym Dekrecie zadała Łukasza Krzeszowskiego małżonka że to wszystka "
            "sprawa niegodna, że waszec Posoniaków na mawiasz... o co się iterum atque iterum manifestuie o niewinne zadanie.\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Assumptionis in Coelum Gloriosissimae Mariae Virginis Proxima Anno Dni 1749 [16 VIII 1749].\n"
            "Na Instancyą Uczciwego Mathaeusza Szudłta [Szuldta?] kramarza wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Józef Ziutkowski [Ziółkowski?] zeznał żem przyjechał pierwey do Kraśnika y rozbiłem swą taflę potym przyjechał "
            "[ciąg dalszy na fol. 140r]."
        ),
        "uwagi": "Sesja z 16 VIII 1749 r.; spór kramarzy na jarmarku w Kraśniku.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 289,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 140r (pag. 140)",
        "data_rok": "1749",
        "data_szczegolowa": "16–18 VIII 1749 (Feria Secunda ante Festum S. Bartholomaei)",
        "kategoria": "Dokończenie zeznania Józefa Ziutkowskiego; dekret między kramarzami Mateuszem Szudłtem a Michałem Nowickim (zarzut bękarctwa i okazanie metryki)",
        "osoby_i_podmioty": "Józef Ziutkowski [Ziółkowski?]; Mateusz Szudłt [Szuldt?] (kramarz); Michał Nowicki (kramarz)",
        "kwoty_podatki": "czerwony złoty; 2 grzywny aktorowi; 1 + 1 grzywna sądowi",
        "opis_pozycji": "1) Dokończenie zeznania Józefa Ziutkowskiego o kłótni kramarzy Mateusza Szudłta i Michała Nowickiego na rynku o miejsce pod kram i wyzwisku 'bękart'. 2) Dekret skazujący Michała Nowickiego na 2 grzywny powodowi i 1 grzywnę sądowi, a Szudłta na 1 grzywnę sądowi z nakazem okazania metryki urodzenia w sprawie zarzutu nieślubnego pochodzenia. 3) Nagłówek sesji z 18 VIII 1749 r.",
        "transkrypcja": (
            "kramarz który zajął już kołki dwa w bite Szudłtowe jedno dla siebie drugie dla swego brata... potem rzekł Michał Nowicki "
            "że mi cię tu wolno związać jako barana za dług o czerwony złoty... y słowami się beśtali żeś ty bękart iż nie jesteś "
            "Szudłtowym synem tylko bękart.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Mathaeuszem Szudłtem aktorem a pozwanym uczciwym Michałem Nowickim kramarzami "
            "a to racyone placu którym sobie zatchnął... Sąd nakazuie pozwanemu żeby za odebranie placu aktorowi dał mu grzywien dwie y za "
            "publikę nie maiąc żadnego dokumentu y sądowi grzywnę iedną, a że zaś aktor nie był cierpliwym ma dać sądowi grzywnę iedną. "
            "O bękarctwo zaś zadanie sobie swego czasu ma metrykę pokazać na każdym miejscu gdzie sądzić zechcą...\n"
            "Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Bartholomaei Apostoli Proxima Anno Dni 1749 [18 VIII 1749]."
        ),
        "uwagi": "Paginacja 140; nakaz okazania metryki chrztu dla odparcia zarzutu bękarctwa.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 290,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 140v",
        "data_rok": "1749",
        "data_szczegolowa": "18 VIII 1749",
        "kategoria": "Manifestacja Jana Pszczoły przeciw Marcinowi Morelowi o handel wieprzami dla kuchni Wybranowskiego; dylacja Michała i Adama Posuniaków",
        "osoby_i_podmioty": "Jan Pszczoła [Psczoła?]; Marcin Morel; kuchmistrz WIMci Pana Wybranowskiego; Wybranowski; Michał Posuniak; Adam Posuniak; Bartłomiej Zdybeł; Gąsionka; Szczepański",
        "kwoty_podatki": "4 czerwone złote; 2 tynfy",
        "opis_pozycji": "1) Manifestacja Jana Pszczoły [Psczoły?] przeciw Marcinowi Morelowi o pośrednictwo przy sprzedaży pary wieprzów kuchmistrzowi WIMci Pana Wybranowskiego za 4 czerwone złote i zabranie pieniędzy. 2) Dylacja w sprawie między Michałem i Adamem Posuniakami na stawienie Bartłomieja Zdybła z dekretami cechowymi (sprawa Gąsionki z Szczepańskim).",
        "transkrypcja": (
            "Przed tymże Urzędem personaliter stanąwszy uczciwy Jan Psczoła [Pszczoła] solennie z wielkim żalem protestował się przeciw "
            "uczciwemu Marcinowi Morelowi o to iż stargował był u małżonki protestanta nie bytności jego Kuchmistrz WIMci Pana Wybranowskiego "
            "parę wieprzów za które dał protestanta małżonce cztery czerwone złote, a że te wieprze były żywe prosiła Marcina Morela jako "
            "brata aby ich pokłuł y oprawił za co mu deklarowała tynfa dać... wróciwszy z drogi z uczynił od zabicia taler bity... "
            "kuchmistrz nie chciał uczynić aby miał cztery czerwone złote od małżonki protestanta odbierać ale go Marcin Morel namówił aby "
            "odebrał pieniądze jako y tak uczynił że odebrał y Morelowi ich dał...\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwemi Michałem y Adamem Posoniakami [Posuniakami] daie sąd dylacyą do piątku "
            "blisko przyszłego ażeby strony pomienione stawiły Bartłomieja Zdybła na zeznanie... także y dekreta przeszłe tak cechowe "
            "jako y urzędne Gąsionka z Szczepańskim."
        ),
        "uwagi": "Kontakty gospodarcze mieszczan z dworem Wybranowskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 291,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 141r (pag. 141)",
        "data_rok": "1749",
        "data_szczegolowa": "30 I – 1 II 1749 (Feria 5ta ante Purificationis; Vigilia Purificationis)",
        "kategoria": "Manifestacja Macieja Bryczka przeciw Jadwidze Potokowiczowej; wizja skradzionego owsa u Jana Fisiera na rzecz Szymona Szankiewicza",
        "osoby_i_podmioty": "Maciej Bryczek; Jadwiga Potokowiczowa; Szymon Szankiewicz (burmistrz); Jan Fisier [Fissier?]; Franciszek Kosidło; Antoni Petrykowski (rezydent); Mikołaj Biegaj; Maciej Latosowicz [Łatoszowicz?]; Antoni Tokarczyk (ławnik); Walenty Gordel [Jordel?]",
        "kwoty_podatki": "45 snopków owsa; 15 snopków owsa",
        "opis_pozycji": "1) Sesja z 30 I 1749 r.: manifestacja Macieja Bryczka przeciw Jadwidze Potokowiczowej o uderzenie dwa razy po nosie na weselu i zadanie kradzieży mięsa. 2) Sesja z 1 II 1749 r.: wizja stodoły burmistrza Szymona Szankiewicza, który z Franciszkiem Kosidłem odnalazł skradziony owies (45 snopków) w domu Jana Fisiera [Fissiera?] przy obecności Antoniego Petrykowskiego, Mikołaja Biegaya, Macieja Latosowicza i Antoniego Tokarczyka. 3) Początek procesu Szankiewicza przeciw Janowi Fisierowi i Walentemu Gordelowi [Jordelowi?].",
        "transkrypcja": (
            "Feria Quinta ante Festum Purificationis Gloriosissimae Virginis Proxima Anno Dni 1749 [30 I 1749].\n"
            "Przed Urzędem y Aktami Ninieyszemi W.P.K. personaliter stanąwszy uczciwy Maciey Bryczek solennie się z wielkim żalem "
            "manifestował przeciw uczciwey Jadwidze Potokowiczowey która bez daney okazyi na weselu będącemu protestantowi dwa razy po "
            "nosie pięściami potłoczyła... zadała złodziejstwo że ja nie kradła mięsa jako twoiey żony...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi in Vigilia Purificationis Gloriosissimae Mariae Virginis Proxima Anno Domini 1749 [1 II 1749].\n"
            "Na Instancyą Sławetnego Szymona Szankiewicza Burmistrza Kraśnickiego byli zaproszeni Sławetni Mężowie na wizyą do stodoły "
            "tegoż... widzieli ślad... y tenże owies sam Pan Szankiewicz y z Franciszkiem Kosidłem znalazł w domu Jana Fissiera [Fisiera?]... "
            "na teyże wizyi byli Sławetni Antoni Petrykowski Rezydent, Mikołaj Biegay, item powtórnie chodzili na wizyą Sławetni Maciey "
            "Latosowicz y Antoni Tokarczyk Ławnicy którzy uznali... owsa w snopkach czterdzieści pięć...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Sławetnym Szymonem Szankiewiczem aktorem a pozwanemi Janem Fissierem y Walentym "
            "Gordelem [Jordelem?] a to racyone wziętego owsa w snopach snopów piętnaście [ciąg dalszy na fol. 141v]."
        ),
        "uwagi": "Paginacja 141; przejście do akt ze stycznia–lutego 1749 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 292,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 141v",
        "data_rok": "1749",
        "data_szczegolowa": "1 i 14 II 1749 (Feria 6ta ante Dominicam Quinquagesimam)",
        "kategoria": "Dekret na Jana Fisiera i Walentego Gordela (grzywny do kaplicy Różańcowej); zapis posagu córki Kazimierza Bakałarczyka ze wsi Pasieki",
        "osoby_i_podmioty": "Szymon Szankiewicz; Jan Fisier [Fissier?]; Walenty Gordel [Jordel?]; Kazimierz Bakałarczyk (ze wsi Pasieki); Katarzyna Bakałarczykówna (córka); Maciej (parobek z Pasieki)",
        "kwoty_podatki": "3 ćwierci owsa; 5 grzywien; 2 grzywny do kaplicy Różańcowej; posag: 2 krowy, 2 korce zboża, korzec owsa, korzec tatarki",
        "opis_pozycji": "1) Dokończenie dekretu Szymona Szankiewicza przeciw Janowi Fisierowi i Walentemu Gordelowi [Jordelowi?]: nakaz oddania 3 ćwierci owsa, 5 grzywien stronie, 2 grzywien do kaplicy Różańcowej i 5 grzywien sądowi oraz deprekacja. 2) Sesja z 14 II 1749 r.: deklaracja pracowitego Kazimierza Bakałarczyka ze wsi Pasieki o wydaniu córki Katarzyny za parobka Macieja i obietnicy posagu (2 krowy, zboże, bydło do orania i wesele), potwierdzona krzyżykiem.",
        "transkrypcja": (
            "Sąd nakazuie pozwanym ażeby dali aktorowi trzy ćwierci, temuż grzywien pięć y deprekacyą godnemi ludźmi w domu jego ażeby "
            "uczynili... za które przestępstwo maią dać obadwa do kaplice Różańcowey grzywien dwie, sądowi grzywien pięć y w więzieniu "
            "maią siedzieć po dni 20...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Quinquagesimam Proxima Anno Dni 1749 [14 II 1749].\n"
            "Stanąwszy oblicznie przed Urzędem pomienionym y aktami ninieyszemi... Pracowity Kazimierz Bakałarczyk ze wsi Pasieki z Katarzyną "
            "córką swoją która obciążyła z Macieiem który tamże na Pasiece za parobka służył w roku przeszłym... deklarował za córką posag "
            "dać to iest: krów dwie, korcy zboża dwa, owsa korzec y tatarki drugi korzec y bydła do orania na wiosnę do tego od ślubu "
            "zapłacić y wesele według sił sprawić... Na co dla lepszej wiary jako pisać nieumieiący swą ręką własną znak krzyża świętego "
            "położył: Kaz. Bakałarczyk (+)."
        ),
        "uwagi": "Ciekawy zapis posagu chłopskiego z Pasieki oraz kara grzywien na rzecz Bractwa Różańcowego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 293,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 142r (pag. 142, wszyta kartka)",
        "data_rok": "1761–1763",
        "data_szczegolowa": "1761–1763 (6 II 1761, 3 III 1762, 10 II 1763)",
        "kategoria": "Wszyty rejestr przyjęć do prawa miejskiego i przysiąg obywatelskich z lat 1761–1763",
        "osoby_i_podmioty": "Jakub Pawłowski; Bartłomiej Grządka; Matyasz Kępa; Franciszek Frankiewicz; Jakub Jasiewicz; Szymon Wójcik [Wuycik?]; Franciszek Michałek; Maciej Paruszkowicz; Marcin Kilianek; Michał Twardziński; Michał Chrzanowski; Krzysztof Szubczyński [Szulczyński?]; Grzegorz Szajewski; Stanisław Rzychowski [Szychowski?]; Stanisław Posuniak [Posoniak]; Jan Wolak; Mikołaj Nowak; Jacenty Fisier; Grzegorz Olchowicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "Wszyta węższa karta (fol. 142r) zawierająca chronologiczny wykaz nowych mieszczan składających przysięgę na prawo miejskie w Kraśniku według roty w zakonie (w latach 1761–1763): 3 nazwiska niedatowane u góry, 5 osób z 6 II 1761 r., 9 osób z 3 III 1762 r. oraz 2 osoby z 10 II 1763 r.",
        "transkrypcja": (
            "Jakub Pawłowski, Bartłomiey Grządka (ci sami młodzi), Matyasz Kępa młodzi.\n"
            "Anno 1761 le 6ta Februari:\n"
            "uczciwi Fran. Frankiewicz, Jakub Jasiewicz, Szymon Wuycik, Franc. Michałek, Maciey Paruszkowicz.\n"
            "Anno 1762 Die 3 Marty:\n"
            "Marcin Kilianek, Michał Twardziński, Michał Chrzanowski, Krzysztof Szubczyński [Szulczyński?], Grzegorz Szajewski, "
            "Stanisław Rzychowski [Szychowski?], Stanisław Posoniak, Jan Wolak, Mikołaj Nowak — Ci wszyscy według Rottey w Zakonie na mieyskie przysięgli.\n"
            "1763 Anno ie 10 Febr.:\n"
            "Jacenty Fisier, Grzegorz Olchowicz — na mieyskie według Rotty w Zakonie nie [?] przysięgli."
        ),
        "uwagi": "Paginacja 142; wszyta późniejsza kartka genealogiczna z lat 1761–1763.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 294,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 142v (wszyta kartka)",
        "data_rok": "1764–1766",
        "data_szczegolowa": "1764–1766",
        "kategoria": "Odwrotna strona wszytego rejestru przyjęć do prawa miejskiego z lat 1764–1766",
        "osoby_i_podmioty": "Jan Potokowicz; Maciej Bębenkowicz; Piotr Potokowicz; Jacenty Przymęk; Augustyn Macat; Antoni Jakubowski; Andrzej Kępa; Tomek Żeberek [Zerberek?]; Maciej Rodzonek; Mikołaj Buczak; Michał Maydobur [Maydabor?]; Walenty Łyżik; Franciszek Kłopot; Antoni Krzeszowski; Antoni Boguta; Aleksander Okoń; Wojciech Krzeszowski; Sebastian Kilianek; Łukasz Kilianek; Marcin Łapka",
        "kwoty_podatki": "—",
        "opis_pozycji": "Odwrotna strona wszytej kartki (fol. 142v) zawierająca dalszy ciąg spisu przyjęć do prawa miejskiego: 11 osób z 1764 r., 4 osoby z 1765 r. oraz 5 osób z 1766 r.",
        "transkrypcja": (
            "Anno 1764to Anno:\n"
            "Jan Potokowicz, Maciey Bębenkowicz, Piotr Potokowicz, Jacenty Przymęk, Augustyn Macat, Antoni Jakubowski, Andrzej Kępa, "
            "Tomek Żeberek [Zerberek?], Maciey Rodzonek, Mikołaj Buczak, Michał Maydobur [Maydabor?].\n"
            "1765 Anno:\n"
            "Walenty Łyżik, Franciszek Kłopot, Antoni Krzeszowski, Antoni Boguta.\n"
            "1766 Ano:\n"
            "Alexander Okoń, Woyciech Krzeszowski, Sebestyan Kilianek, Łukasz Kilianek, Marcin Łapka."
        ),
        "uwagi": "Odwrotna strona wszytej kartki z lat 1764–1766 (20 nazwisk mieszczańskich).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 295,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 143r (pag. 143)",
        "data_rok": "1749",
        "data_szczegolowa": "20–27 II 1749 (Feria 5ta i 6ta ante Quadragesimam; Feria 5ta ante Reminiscere)",
        "kategoria": "Ugoda o kobyłę Kazimierza Młynarskiego; manifestacja Antoniego Lewińskiego; sprawa Pilaszkiewicza i Tokarczyka z Pawłem Bielskim; protest Dawida Pekowicza",
        "osoby_i_podmioty": "Jan [?]; Kazimierz Młynarski; Antoni Lewiński (wicecechmistrz szewski); Wojciech Stachowicz; Grzegorz Pilaszkiewicz; Antoni Tokarczyk; Paweł Bielski [Biegaj?]; Bartosz Rejkowski [Readkowski?]; Józef Tokarczyk; Dawid Pekowicz [Pesachowicz?]",
        "kwoty_podatki": "8 zł (za kobyłę); 10 zł i 20 zł",
        "opis_pozycji": "1) Sesja z 20 II 1749 r.: dobrowolna ugoda o złamaną nogę kobyły (8 zł od Kazimierza Młynarskiego dla Jana). 2) Manifestacja wicecechmistrza szewskiego Antoniego Lewińskiego przeciw Wojciechowi Stachowiczowi o zadanie mszy świętej. 3) Sesja z 21 II 1749 r.: sprawa Grzegorza Pilaszkiewicza i Antoniego Tokarczyka przeciw Pawłowi Bielskiemu [Biegajowi?] o pomówienie o wzięcie 10 zł i 20 zł od Żydów. 4) Sesja z 27 II 1749 r.: początek protestu Dawida Pekowicza [Pesachowicza?].",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Quadragesimam Anno Dni 1749 [20 II 1749].\n"
            "W sprawie o pożyczoną do lasa kobyłę uczciwemu Janowi od uczciwego Kazimierza Młynarskiego, jadąc z nią czy przez nieostrożność "
            "sańmi ze drwami złamała nogę... stanęła ugoda że ma dać dobrowolnie Kazimierz Młynarski Janowi kopę za tę kobyłę, zł ośm "
            "w niedzielę wstępną...\n"
            "Sub Eodem Actu. Stanąwszy Sławetny Antoni Lewiński Vice Cechmistrz Kunsztu Szewskiego solennie protestował się przeciw "
            "uczciwemu Wojciechowi Stachowiczowi który zadał protestantowi że tylko jedną mszę świętą... a protestant za swego Vice "
            "Cechmistrzostwa dał na dwie Msze Święte.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Dominicam Quadragesimam Proxima Anno Dni 1749 [21 II 1749].\n"
            "W sprawie między Sławetnemi Grzegorzem Pilaszkiewiczem y Antonim Tokarczykiem aktorami a pozwanym uczciwym Pawłem Bielskim "
            "[Biegajem?] a to racyone zadania że Pan Grzegorz Pilaszkiewicz wziął za szarwarkowe pieniądze od Żydów złotych 10, Antoni zaś "
            "Tokarczyk... wziął od Żydów złotych dwadzieścia... powołany Bartosz Rejkowski [Readkowski?] y Józef Tokarczyk...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Reminiscere Proxima Anno Dni 1749 [27 II 1749].\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Dawid Pekowicz [Pesachowicz?] obywatel kraśnicki solennie z wielkim żalem "
            "protestował się [ciąg dalszy na fol. 143v]."
        ),
        "uwagi": "Paginacja 143; powrót do księgi z lutego 1749 r. po wszytej kartce z lat 1761–1766.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 296,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 143v",
        "data_rok": "1749",
        "data_szczegolowa": "27–28 II 1749 (Feria Sexta ante Dominicam [Reminiscere])",
        "kategoria": "Dokończenie protestu Dawida Pekowicza przeciw Moszkowi Abraamowiczowi; libertacja Macieja Żądała; skarga Antoniego Latosowicza; początek sprawy Wigdora Leybowicza",
        "osoby_i_podmioty": "Dawid Pekowicz [Pesachowicz?]; Moszek Abraamowicz; Jakub Taśmienicki; Maciej [Żądał?]; Antoni Latosowicz [Łatoszowicz?]; Wawrzyniec Posuniak [Posoniak]; Wigdor Leybowicz; Łukasz Krzeszowski",
        "kwoty_podatki": "libertacja na rok i 6 niedziel",
        "opis_pozycji": "1) Dokończenie protestu Dawida Pekowicza przeciw Moszkowi Abraamowiczowi o zepsucie waru miodu w browarze najętym u Jakuba Taśmienickiego (zrzucenie sita z kotła). 2) Roczna i sześciotygodniowa libertacja od powinności miejskich dla budującego się Macieja [Żądała?]. 3) Skarga Antoniego Latosowicza przeciw Wawrzyńcowi Posuniakowi o przekąszenie palca prawej ręki. 4) Sesja z 28 II 1749 r.: początek sprawy Wigdora Leybowicza przeciw Łukaszowi Krzeszowskiemu.",
        "transkrypcja": (
            "przeciw Niewiernemu Moszkowi Abraamowiczowi który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi w miodzie wielką "
            "szkodę uczynił, który to protestant w dzień środy poszedł do browaru Taśmienickiego y najął u niego browar aby był miód wyrobił... "
            "a ten Moszek Abraamowicz przyszedłszy do Jakuba Taśmienickiego nie dał piwowarowi protestantowego miodu robić ale go sitą "
            "zrzucał z kotła...\n"
            "Sub Eodem Actu. Przed tymże Urzędem obojga osobiście stanąwszy uczciwy Maciey [Żądał?] żądał od pomienionego Urzędu ażeby "
            "mógł otrzymać libertacyą na budowanie, tedyż Urząd stosuiąc się do dawnych zwyczajów że budującym się dawano libertacyą na "
            "rok i sześć niedziel od składek y powinności mieyskiey, od powinności zaś skarbowych Rzeczypospolitey podatku Urząd nie uwalnia.\n"
            "Sub Eodem Actu. Przed Urzędem personaliter stanąwszy uczciwy Antoni Latosowicz prezentował palec u prawey ręki zębami przekąszony "
            "z wierzchu y ze spodu, którego palca przekąszeniem czyni winnym Wawrzyńca Posoniaka [Posuniaka].\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam [Reminiscere] Proxima Anno Dni 1749 [28 II 1749].\n"
            "W sprawie y akcyi między Niewiernym Wigdorem Leybowiczem aktorem [a pozwanym Sławetnym Łukaszem Krzeszowskim] [ciąg dalszy na fol. 144r]."
        ),
        "uwagi": "Sesje z 27–28 II 1749 r.; produkcja miodu pitnego w browarze Taśmienickiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 297,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 144r (pag. 144)",
        "data_rok": "1749",
        "data_szczegolowa": "28 II – 5 III 1749 (Feria 4ta ante Dominicam Oculi)",
        "kategoria": "Ugoda Wigdora Leybowicza z Łukaszem Krzeszowskim; dekret Izraela Leybusiowicza z Grzegorzem Jardzykiem; sprawa Wigdora Leybowicza z Antonim Latosowiczem",
        "osoby_i_podmioty": "Wigdor Leybowicz; Łukasz Krzeszowski; Pani Karwoska [?]; Paweł Kamiński; Izrael Leybusiowicz; Grzegorz Jardzik [Jardzyk]; Antoni Latosowicz [Łatoszowicz?]",
        "kwoty_podatki": "2 szóstaki bite; 3 zł 15 gr (zastaw pasa); 4 szóstaki bite (kosa); 6 zł (mięso)",
        "opis_pozycji": "1) Dokończenie sprawy Wigdora Leybowicza przeciw Łukaszowi Krzeszowskiemu o rabunek w Modliborzycach u pani Karwoskiej [?] za bytności pana Kamińskiego — ugoda na dwa szóstaki bite i przysięgę. 2) Dekret w sprawie Izraela Leybusiowicza przeciw Grzegorzowi Jardzikowi o zastawiony pas (3 zł 15 gr) spalony podczas pożaru miasta oraz o kosę (4 szóstaki bite). 3) Sesja z 5 III 1749 r.: początek sprawy Wigdora Leybowicza przeciw Antoniemu Latosowiczowi o dług 6 zł za mięso.",
        "transkrypcja": (
            "a pozwanym Sławetnym Łukaszem Krzeszowskim... kiedy mnie zagrabił w Modliborzycach... we dworze za bytności IMci Pana Kamińskiego... "
            "prosił aktor pozwanego aby mu cokolwiek dał z dobrej woli, któremu dał w nocy w chałupie dwa szóstaków bitych... Sąd nakazuie "
            "pozwanemu ażeby dzisiejszego dnia summieniem poprawił...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Niewiernym Izraelem Leybusiowiczem aktorem a pozwanym uczciwym Grzegorzem Jardzykiem "
            "[Jardzikiem] a to racyone pasa zastawnego na który pas wziął pozwany od aktora złotych trzy y gro. 15... item wziął pozwany "
            "u aktora kosę za którą nie zapłacił, któren to pas pod czas zgorzenia miasta w komorze zgorzał... Sąd nakazuie aktorowi ażeby "
            "przysiągł jako tego pasa nikomu nie przedawał ale jako zgorzał... za kosę zaś ma pozwany aktorowi cztery bite szóstaki oddać.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Oculi Proxima Anno Dni 1749 [5 III 1749].\n"
            "W sprawie y akcyi między Niewiernym Wigdorem Leybowiczem aktorem a pozwanym uczciwym Antonim Latosowiczem a to racyone długu "
            "za mięso złotych sześć już temu lat sześć minęło... czego pozwany neguie mówiąc żem był wziął tylko za dwa szóstaki bite... "
            "[ciąg dalszy na fol. 144v]."
        ),
        "uwagi": "Paginacja 144; wzmianka o wcześniejszym pożarze miasta Kraśnika.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 298,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 144v",
        "data_rok": "1749",
        "data_szczegolowa": "5–7 III 1749 (Feria 6ta ante Dominicam Oculi)",
        "kategoria": "Przysięga w synagodze; kompromis Katarzyny Grzęczyny; sprawa Antoniego Tokarczyka z Jakubem Bieteckim; skrypt Macieja i Marianny Łysaków",
        "osoby_i_podmioty": "Wigdor Leybowicz; Antoni Latosowicz; Katarzyna Grzęczyna [Grzenczyna?]; Grzegorz [Szynek?] (pasierb); Antoni Tokarczyk; Jakub Bietecki [Bielecki?]; Pawłowa Tokarczykowa; Łukasz Pasierb; Maciej Łysak [Łyssak]; Marianna Łysakowa; Adam Tokarz",
        "kwoty_podatki": "15 tynfów / 20 zł; 22 zł; 29 zł do 10 zł za ćwierć pola",
        "opis_pozycji": "1) Nakaz przysięgi Wigdora Leybowicza w synagodze kraśnickiej. 2) Kompromis między Katarzyną Grzęczyną a jej pasierbem Grzegorzem o 15 tynfów (apelacja do sądu najwyższego). 3) Sprawa Antoniego Tokarczyka przeciw Jakubowi Bieleckiemu [Bieteckiemu?] o dług i pasanie bydła (dylacja na świadków). 4) Zobowiązanie Macieja i Marianny Łysaków (podpisane dwoma krzyżykami) do dopłaty 29 zł Adamowi Tokarzowi za ćwierć pola zgodnie z dekretem komisarza Ordynacji Zamojskiej. 5) Nagłówek sesji z 7 III 1749 r.",
        "transkrypcja": (
            "ma dwa szóstaki bite aktorowi oddać, a swój kunyryg y... mieć wolne prawo u starożytney synagogi kraśnickiey... przysięgę.\n"
            "Sub Eodem Actu. Ponieważ stanął kompromis między uczciwą Katarzyną Grzęczyną [Grzenczyną?] a Grzegorzem [Szynkiem?] pasierbem "
            "iey iż żeby dała mu tynfów piętnaście... które to pięć złotych ma dołożyć do złotych 15... appellovat do najwyższego sądu.\n"
            "Sub Eodem Actu. W sprawie y akcyi między uczciwym Antonim Tokarczykiem aktorem a pozwanym uczciwym Jakubem Bieleckim [Bieteckim?] "
            "a to racyone długu... złotych 22... Sąd daie dylacyą stronom do piątku przyszłego ażeby aktor stawił świadków a pozwany zaś "
            "ażeby stawił Pawłową Tokarczykową y Łukasza Pasierba...\n"
            "Sub Eodem Actu. My niżey wyrażeni zeznamy skryptem naszym iż według rozkazu Wielmożnego IMci Pana Kommissarza Ordynacyi Zamoyskiey "
            "y Trybunału Zamoyskiego... ażebyśmy dodali za ćwierć pola uczciwemu Adamowi Tokarzowi do złotych 10 złotych 29... na Świętą Trójcę... "
            "Maciey Łyssak y Marianna małżonkowie (+)(+).\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Oculi Proxima Anno Dni 1749 [7 III 1749]."
        ),
        "uwagi": "Wzmianka o przysiędze żydowskiej w synagodze kraśnickiej oraz nakazie Trybunału Zamojskiego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 299,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 145r (pag. 145)",
        "data_rok": "1749",
        "data_szczegolowa": "7–8 III 1749 (Sabbatho ante Dominicam Oculi)",
        "kategoria": "Dekret Tokarczyka z Bieleckim; wyrok na Pawła Biegaya za pomówienie Pilaszkiewicza i Tokarza; początek zeznania Jana Klimka o pożarze",
        "osoby_i_podmioty": "Antoni Tokarczyk; Jakub Bielecki [Bietecki?]; Grzegorz Pilaszkiewicz; Antoni Tokarz; Paweł Biegaj [Biegay]; Wojciech Tokarczyk; Jan Klimek (parobek); Józef Gąska (gospodarz); Katarzyna Ćwiekówna",
        "kwoty_podatki": "3 zł; 8 grzywien aktorom; 4 grzywny sądowi; tydzień więzienia",
        "opis_pozycji": "1) Wyrok w sprawie Antoniego Tokarczyka przeciw Jakubowi Bieleckiemu [Bieteckiemu?] (nakaz zapłaty 3 zł za pasanie bydła). 2) Wyrok skazujący Pawła Biegaya na 8 grzywien dla Grzegorza Pilaszkiewicza i Antoniego Tokarza, 4 grzywny sądowi, tydzień więzienia i przeproszenie w domach za bezpodstawne pomówienie na elekcji o wzięcie 10 i 20 zł od Żydów. 3) Sesja z 8 III 1749 r.: początek zeznania parobka Jana Klimka u Józefa Gąski w sprawie pożaru.",
        "transkrypcja": (
            "w sprawie y akcyi między uczciwym Antonim Tokarczykiem aktorem a pozwanym uczciwym Jakubem Bieleckim [Bieteckim?]... Sąd nakazuie "
            "ażeby dał pozwany aktorowi złotych trzy od bydła zaś pasania...\n"
            "Sub Eodem Actu. W sprawie y akcyi między Sławetnemi Grzegorzem Pilaszkiewiczem y Antonim Tokarzem aktorami a to racyone zadania "
            "pod czas elekcyi przed IMcią Panem Kommissarzem y przy całym pospólstwie że zadał uczciwy Paweł Biegay aktorom jako wziął od "
            "Wiernego Żydowskiego na szarwark Grzegorz Pilaszkiewicz złotych dziesięć, Antoniemu Tokarczykowi zadał że wziął od tegoż Wiernego "
            "złotych dwadzieścia... Sąd nakazuie Pawłowi Biegajowi ażeby dał aktorom grzywien ośm, sądowi grzywien cztery y więzienia aby "
            "siedział tydzień a po wyjściu z więzienia ma aktorów każdego w domach ich ludźmi godnemi przeprosić...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Dominicam Oculi Proxima Anno Dni 1749 [8 III 1749].\n"
            "Przed tymże Urzędem personaliter stanąwszy Jan Klimek parobek uczciwego Józefa Gąski który publicznie przy Urzędzie w oczy mówił "
            "Katarzynie [Ćwiekównie] [ciąg dalszy na fol. 145v]."
        ),
        "uwagi": "Paginacja 145; surowa kara za publiczne pomówienie władz miasta podczas elekcji.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 300,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 145v",
        "data_rok": "1749",
        "data_szczegolowa": "8–14 III 1749 (Feria 2da i 6ta ante Dominicam Laetare)",
        "kategoria": "Śledztwo w sprawie podpalenia (zeznania Jana Klimka i Jakuba Maziarczyka); dylacja Pawła Biegaya przeciw Pilaszkiewiczowi i Tokarczykowi",
        "osoby_i_podmioty": "Jan Klimek (parobek); Katarzyna Ćwiekówna (córka Jana Ćwieka); Jan Ćwiek; Maziarczykowa; Jakub Maziarczyk (świadek); Ćwiekowa; Antek [Ćwiek?]; Paweł Biegaj [Biegay]; Grzegorz Pilaszkiewicz; Antoni Tokarczyk; Wojciech Tokarczyk",
        "kwoty_podatki": "30 zł (szarwarkowe)",
        "opis_pozycji": "1) Dokończenie zeznań w śledztwie pożarowym (8 i 10 III 1749 r.): parobek Jan Klimek widział Katarzynę, córkę Jana Ćwieka, niosącą ogień pod parciantką do Maziarczykowej tuż przed wybuchem pożaru, a Jakub Maziarczyk zeznał, że Ćwiekowa groziła mu wcześniej słowami 'pamiętaj Jakubie, że ty zgorzesz od Antka'. 2) Sesja z 14 III 1749 r.: dylacja dla Pawła Biegaya w sprawie z Grzegorzem Pilaszkiewiczem i Antonim Tokarczykiem (wzmiankowany Wojciech Tokarczyk).",
        "transkrypcja": (
            "żem cię spotkał na drodze przed wrotami gospodarza mego niosłaś ogień pod parciantką y pytałem się: Kasiu gdzie ty idziesz z tym "
            "ogniem, a mi odpowiedziała że do Maziarczykowej idę... w krótkim czasie krzyk stał się że gore.\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Dominicam Laetare Proxima Anno Dni 1749 [10 III 1749].\n"
            "Przed tymże Urzędem osobiście stanąwszy Jan Klimek parobek uczciwego Józefa Gąski... zeznał żem wyszedł z domu gospodarskiego... "
            "widziałem Katarzynę córkę Jana Ćwieka że niosła ogień pod parciantką... ona poszła ku Maziarczykowej a jam poszedł do Jana Ćwieka... "
            "w tym czasie zaraz ogień się u Jana Ćwieka pokazał y postrzegłszy ogień pobiegliśmy... y ogień przychodził ku kominowi u chałupy.\n"
            "Sub Eodem Actu. Uczciwy Jakub Maziarczyk zeznał że nie raz ani dwa mówiła mi Ćwiekowa że pamiętay Jakubie że ty zgorzesz od Antka...\n"
            "Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Laetare Proxima Anno Dni 1749 [14 III 1749].\n"
            "W sprawie y akcyi między uczciwym Pawłem Biegajem aktorem racyone zadania przed IMcią Panem Kommissarzem Sławetnych Grzegorza "
            "Pilaszkiewicza y Antoniego Tokarczyka że pieniędzy szarwarkowych wzięli do bis złotych 30... tylko uczciwy Wojciech Tokarczyk "
            "który się wymawia... za czym sąd daie dylacyą do piątku przyszłego ażeby wszystkich stawił przed sąd od których słyszał."
        ),
        "uwagi": "Ostatni skan Partii 12 (skany 276–300 z 339); śledztwo w sprawie podpalenia domostwa.",
        "link_swa": SWA,
    },
]

data.extend(new_scans)
assert len(data) == 300, f"Expected 300, got {len(data)}"

with open("main_data_j24_part12.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part12.json, liczba rekordów:", len(data))
