# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part6.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

scan_meta = {s["nr_skanu"]: s for s in main_data}

def find_profile(nazwisko, imie, miejsce=None):
    for p in gen_data:
        if p["nazwisko"] == nazwisko and p["imie"] == imie:
            if miejsce is None or p["miejsce"] == miejsce:
                return p
    return None

def add_mention(nazwisko, imie, miejsce, funkcja, skan, rola, szczegoly, wariant=None):
    p = find_profile(nazwisko, imie, miejsce)
    if p is None:
        matches = [x for x in gen_data if x["nazwisko"] == nazwisko and x["imie"] == imie]
        if len(matches) == 1:
            p = matches[0]
    rok_str = str(scan_meta[skan]["data_rok"])
    if p is None:
        p = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant or "",
            "skany_list": [],
            "skany_roboczo": "",
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1673,
            "zakres_lat": rok_str,
            "liczba_wystapien": 0,
            "wystapienia": [],
            "notatka_biograficzna": ""
        }
        gen_data.append(p)
    else:
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja
        if wariant:
            existing_vars = [v.strip() for v in (p.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in wariant.split(",") if x.strip()]:
                if v not in existing_vars:
                    existing_vars.append(v)
            p["wariant_nazwiska"] = ", ".join(existing_vars)

    if skan not in p["skany_list"]:
        p["skany_list"].append(skan)
        p["skany_list"].sort()

    zapis_oryg = f"{imie} {nazwisko}" if imie and not imie.startswith("[") else nazwisko
    if not any(w["skan"] == skan and w["rola"] == rola and w.get("kwota_ctx") == szczegoly for w in p["wystapienia"]):
        p["wystapienia"].append({
            "skan": skan,
            "rok": rok_str,
            "zapis_oryginalny": zapis_oryg,
            "rola": rola,
            "kwota_ctx": szczegoly
        })

mentions = [
    # #126
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz", 126, "Aktor / Pokrzywdzony", "Trzecia skarga przeciw J. Grudzieńkowi o kradzież skóry i 4 złp."),
    ("Grudzieńek", "Jan", "Kraśnik", "Obwiniony", 126, "Obwiniony", "Odpowiedź na skargę T. Paichowica i Błażejowej wdowy."),
    ("Balaj", "Jan", "Kraśnik", "Wspólnik", 126, "Wzmiankowany", "Włóczył się nocami z J. Grudzieńkiem."),

    # #127
    ("Izrael", "Izrael", "Kraśnik", "Żyd kraśnicki", 127, "Aktor / Powód", "Uzyskał kontumację przeciw A. Pieniążkowi."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 127, "Kontumax", "Skazany zaocznie w sprawie z Żydem Izraelem."),
    ("Musza", "Dawid", "Kraśnik", "Żyd kraśnicki", 127, "Aktor / Wierzyciel", "Spór z A. Miecznikową o 12 złp."),
    ("Miecznikowa", "Agnieszka", "Kraśnik", "Małżonka G. Miecznika", 127, "Pozwana", "Dylacja na zapłatę 12 złp Żydowi D. Muszy."),
    ("Miecznik", "Grzegorz", "Kraśnik", "Mieszkaniec Kraśnika", 127, "Małżonek", "Mąż Agnieszki Miecznikowej."),
    ("Pyszczyk", "Jerzy", "Budzyń", "Mieszkaniec Budzynia", 127, "Sprzedający", "Sprzedał z żoną Anną dom i rolę w Budzyniu S. Mazurowi.", "Pyszczik [?]"),
    ("Pyszczykowa", "Anna", "Budzyń", "Małżonka J. Pyszczyka", 127, "Sprzedająca", "Sprzedała z mężem dom i rolę S. Mazurowi.", "Ławryszowna [?]"),
    ("Mazur", "Stanisław", "Budzyń", "Mieszkaniec Budzynia", 127, "Kupujący", "Kupił dom z rolą w Budzyniu od Pyszczyków."),

    # #128
    ("Pyszczyk", "Jerzy", "Budzyń", "Mieszkaniec Budzynia", 128, "Sprzedający", "Sprzedaż domu z ćwiercią roli za 15 złp.", "Pyszczik [?]"),
    ("Pyszczykowa", "Anna", "Budzyń", "Małżonka J. Pyszczyka", 128, "Sprzedająca", "Sprzedaż domu z ćwiercią roli za 15 złp."),
    ("Mazur", "Stanisław", "Budzyń", "Mieszkaniec Budzynia", 128, "Kupujący", "Zapłacił 15 złp za dom i ćwierć roli w Budzyniu."),

    # #129
    ("Adam", "Filip", "Stróża", "Kmieć i ławnik ze Stróży", 129, "Świadek", "Zeznał o śmierci dziecka na ospę rok po odprawieniu mamki."),
    ("Kępka", "Wojciech", "Stróża", "Ławnik ze Stróży", 129, "Świadek", "Potwierdził śmierć dziecka na ospę i bolączkę."),
    ("Kostka", "Wojciech", "Stróża", "Świadek", 129, "Świadek", "Zeznał o dobrym wychowaniu dziecka u babki."),
    ("Wolak", "Tomasz", "Stróża", "Mieszkaniec Stróży / Świadek", 129, "Świadek", "Potwierdził śmierć dziecka w ospicach."),
    ("Jajczyk", "Andrzej", "Stróża", "Krewny / Świadek", 129, "Świadek", "Brat stryjeczny Szymona; zeznał o śmierci dziecka."),
    ("Jajczyk", "Szymon", "Stróża", "Krewny", 129, "Wzmiankowany", "Brat stryjeczny Andrzeja Jajczyka."),
    ("Rybielowa", "Zofia", "Stróża", "Żona Jana Rybiela / Świadek", 129, "Świadek", "Opiekowała się dzieckiem do śmierci na krosty.", "Rybel [?]"),
    ("Rybiel", "Jan", "Stróża", "Mąż Zofii", 129, "Małżonek", "Mąż Zofii Rybielowej.", "Rybel [?]"),

    # #130
    ("Jajczykowa", "Agnieszka", "Stróża", "Żona Andrzeja / Świadek", 130, "Świadek", "Potwierdziła śmierć dziecka na srogie krosty."),
    ("Jurek", "Stanisław", "Kraśnik", "Aktor / Powód", 130, "Aktor / Powód", "Spór z A. Łaymą."),
    ("Łayma", "Adam", "Kraśnik", "Pozwany", 130, "Pozwany", "Spór z S. Jurkiem.", "Layma [?]"),
    ("Pyzik", "Walenty", "Kraśnik", "Aktor / Powód", 130, "Strona", "Spór z braćmi żony o podział ról.", "Ryzik [?]"),
    ("Szyszka", "Maciej", "Kraśnik", "Świadek", 130, "Świadek", "Zeznał o kupnie 2 sań przez Sz. Łyżczkę.", "Szypska [?]"),
    ("Łyżczka", "Szymon", "Kraśnik", "Strona", 130, "Strona", "Kupił dwoje sań z grabiny i brzozy.", "Łyżwa [?]"),
    ("Olechka", "Elżbieta", "Kraśnik", "Żona Ambrożego", 130, "Aktorka / Powódka", "Wyrok przeciw M. Klimaskowi o 14 złp."),
    ("Olechka", "Ambroży", "Kraśnik", "Mąż Elżbiety", 130, "Małżonek", "Wzmiankowany jako mąż Elżbiety."),
    ("Klimasek", "Marcin", "Kraśnik", "Pozwany", 130, "Pozwany", "Nakaz zapłaty 12 florenów E. Olechce."),

    # #131
    ("Oleżak", "Jan", "Kraśnik", "Świadek", 131, "Świadek", "Zeznał dla J. Budki o zabiciu porady.", "Olejnik [?]"),
    ("Budka", "Jan", "Kraśnik", "Strona", 131, "Strona", "Na jego rzecz zeznawali J. Oleżak i W. Łyżek."),
    ("Łyżek", "Wojciech", "Kraśnik", "Świadek", 131, "Świadek", "Zeznał o zapłaceniu 25 grzywien za głowę przez P. Jordysza."),
    ("Jordysz", "Jordysz", "Kraśnik", "Pan / Płacący główszczyznę", 131, "Wzmiankowany", "Zapłacił 25 grzywien za głowę zabitego.", "Jordyński [?]"),
    ("Pyzik", "Walenty", "Kraśnik", "Aktor / Powód", 131, "Aktor / Powód", "Wyrok przeciw M. Klimaskowi (wieża Baba, 5 złp).", "Zdebik"),
    ("Klimasek", "Maciej", "Kraśnik", "Pozwany / Skazany", 131, "Pozwany / Skazany", "Skazany na 1 tydzień wieży Baba i 5 złp za zniesławienie.", "Główka [?]"),

    # #132
    ("Onysz", "Stanisław", "Kraśnik", "Aktor / Powód", 132, "Aktor / Powód", "Dylacja przeciw M. Sandomirskiemu.", "Onysa [?]"),
    ("Sandomirski", "Maciej", "Kraśnik", "Pozwany", 132, "Pozwany", "Spór z S. Onyszem."),
    ("Jajczyk", "Sebastian", "Kraśnik", "Strona", 132, "Strona", "Termin sądowy."),
    ("Maciuszkiewicz", "Wojciech", "Kraśnik", "Sędziwy kuśnierz (Senis et pellio)", 132, "Świadek", "Zeznał o śmierci żony Jajczykowej."),
    ("Grzymkowski", "Andrzej", "Kraśnik", "Zlecający świadectwo", 132, "Strona", "Na jego instancję zeznawali W. Maciuszkiewicz i J. Rusak."),
    ("Rusak", "Jan", "Kraśnik", "Świadek", 132, "Świadek", "Zeznał o chorobie połogowej żony Jajczykowej."),

    # #133 (dublet #132)
    ("Onysz", "Stanisław", "Kraśnik", "Aktor / Powód", 133, "Aktor / Powód", "Dublet mikrofilmu skanu #132.", "Onysa [?]"),
    ("Sandomirski", "Maciej", "Kraśnik", "Pozwany", 133, "Pozwany", "Dublet mikrofilmu skanu #132."),
    ("Maciuszkiewicz", "Wojciech", "Kraśnik", "Sędziwy kuśnierz", 133, "Świadek", "Dublet mikrofilmu skanu #132."),

    # #134
    ("Pyzik", "Walenty", "Kraśnik", "Aktor / Szwagier", 134, "Aktor / Powód", "Dekret działowy gruntu po żonie Kępionce (3 złp 15 gr czynszu)."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany / Szwagier", 134, "Pozwany", "Dekret działowy gruntu z W. Pyzikiem (3 złp 15 gr czynszu)."),

    # #135
    ("Pyzik", "Walenty", "Kraśnik", "Aktor", 135, "Aktor", "Vadium 20 grzywien i gąsior w dekrecie z M. Kępką."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 135, "Pozwany", "Vadium 20 grzywien i gąsior w dekrecie z W. Pyzikiem."),
    ("Maziaczyk", "Sebastian", "Kraśnik", "Aktor / Powód", 135, "Aktor / Powód", "Pozwał M. Skrzypka o zapalenie domu.", "Mazianowski [?]"),
    ("Skrzypek", "Maciej", "Kraśnik", "Pozwany", 135, "Pozwany", "Dylacja na inkwizycję o pożar domu."),
    ("Bartoszek", "Wojciech", "Kraśnik", "Aktor / Powód", 135, "Aktor / Powód", "Spór z J. Bigosem o korzec żyta."),
    ("Bigos", "Jakub", "Kraśnik", "Pozwany", 135, "Pozwany", "Dylacja w sporze z W. Bartoszkiem."),

    # #136
    ("Karbek", "Walenty", "Kraśnik", "Aktor / Powód", 136, "Aktor / Powód", "Skarga przeciw P. Sukiennikowi o zniszczenie stodoły i płotów."),
    ("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Przedmieszczanin / Świadek", 136, "Świadek", "Zeznał o noszeniu drzewa przez Mazurka.", "Dudeł [?]"),
    ("Sukiennik", "Paweł", "Kraśnik", "Pozwany", 136, "Pozwany", "Pozwany przez W. Karbka o stodołę i płoty."),

    # #137
    ("Skrzypek", "Maciej", "Kraśnik", "Pozwany / Pogorzelec", 137, "Pozwany", "Zeznania świadków na jego rzecz w sprawie pożaru chałupy."),
    ("Tomaszewski", "Jakub", "Kraśnik", "Czeladnik kołodziejski / Świadek", 137, "Świadek", "Zeznał, że w wieczór pożaru nie pieczono chleba.", "Zomarowski [?]"),
    ("Grabarz", "Grzegorz", "Kraśnik", "Komornik / Świadek", 137, "Świadek", "Zeznał o pożarze nad drzwiami siennymi ze dworu."),
    ("Pałubowa", "Jadwiga", "Kraśnik", "Wdowa / Komornica / Świadek", 137, "Świadek", "Potwierdziła pożar nad drzwiami z zewnątrz.", "Pałudowa [?]"),

    # #138
    ("Pomoracki", "Augustyn", "Kraśnik", "Kanonik regularny", 138, "Aktor / Powód", "Wyrok przeciw T. Jajczykowi o dług.", "Somoracki [?]"),
    ("Jajczyk", "Tomasz", "Kraśnik", "Pozwany", 138, "Pozwany", "Nakaz spłaty długu ks. A. Pomorackiemu pod winą więzienia."),
    ("Starybracik", "Tomasz", "Kraśnik", "Aktor / Powód", 138, "Aktor / Powód", "Spór z S. Magierowskim o krowę zaginioną podczas trwogi tatarskiej."),
    ("Magierowski", "Stanisław", "Kraśnik", "Pozwany", 138, "Pozwany", "Pozwany przez T. Starybracika o krowę."),
    ("Starybracik", "Marcin", "Kraśnik (Przedmieście)", "Przedmieszczanin / Świadek", 138, "Świadek", "Zeznał dla brata Tomasza o trwodze od Tatarów."),
    ("Wilczek", "Bartłomiej", "Kraśnik", "Kontumax", 138, "Kontumax", "Kontumacja z pozwu żony Sz. Szczygła."),
    ("Łazarzowic", "Lejzor", "Lublin / Kraśnik", "Żyd / Mieszczanin lubelski", 138, "Protestujący", "Protestacja przeciw furmanom z Goraja."),
    ("Danielko", "Iwan", "Goraj", "Furman / Mieszczanin gorajski", 138, "Pozwany w protestacji", "Pozwany w protestacji przez Żyda L. Łazarzowica."),
    ("Janko", "Tomasz", "Goraj", "Furman / Mieszczanin gorajski", 138, "Pozwany w protestacji", "Pozwany w protestacji przez Żyda L. Łazarzowica."),

    # #139
    ("Kępka", "Maciej", "Kraśnik", "Aktor / Powód", 139, "Aktor / Powód", "Wyrok o dług 20 złp przeciw Sz. Wiązkowicowi."),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 139, "Pozwany / Wyjaśniający", "Złożył wyjaśnienie przeciw Sz. Wiązkowicowi."),
    ("Wiązkowic", "Szymon", "Kraśnik", "Pozwany", 139, "Pozwany", "Nakaz zapłaty 20 złp M. Kępce."),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 139, "Aktor / Powód", "Dylacja z W. Zającem."),
    ("Zając", "Wawrzyniec", "Kraśnik", "Pozwany", 139, "Pozwany", "Spór z Żydem Moszkiem."),
    ("Starybracik", "Tomasz", "Kraśnik", "Aktor / Powód", 139, "Aktor / Powód", "Spór o krowę zaginioną podczas trwogi."),
    ("Magierowski", "Stanisław", "Kraśnik", "Pozwany", 139, "Pozwany", "Nakaz przysięgi oczyszczającej w sporze o krowę."),

    # #140
    ("Magierowski", "Stanisław", "Kraśnik", "Pozwany", 140, "Pozwany", "Uwolniony od pozwu T. Starybracika."),
    ("Pyzik", "Adam", "Kraśnik (Przedmieście)", "Przedmieszczanin", 140, "Aktor / Powód", "Wyrok z remisy komisarzy o grunt po żonie Kępionce (7 złp czynszu)."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 140, "Pozwany", "Spór o grunt z A. Pyzikiem."),

    # #141
    ("Maziaczyk", "Sebastian", "Kraśnik", "Aktor / Powód", 141, "Aktor / Powód", "Proces o spalenie domu z M. Skrzypkiem.", "Mazianowski [?]"),
    ("Skrzypek", "Maciej", "Kraśnik", "Pozwany", 141, "Pozwany", "Obrona w sprawie pożaru domu; deliberacja sądu."),
    ("Karbek", "Walenty", "Kraśnik", "Zlecający wizję", 141, "Zgłaszający wizję", "Wizja zrujnowanej stodoły folwarku W. Szafankowica."),
    ("Janaszkowic", "Jan", "Kraśnik", "Wójt kraśnicki", 141, "Wójt zlecający wizję", "Zlecił wizję stodoły Szafankowskiej."),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 141, "Ławnik / Wizjator", "Wizja stodoły Szafankowskiej."),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 141, "Ławnik / Wizjator", "Wizja stodoły Szafankowskiej."),
    ("Szafankowic", "Wojciech", "Kraśnik", "Właściciel folwarku", 141, "Wzmiankowany", "Jego folwark arendował W. Karbek."),

    # #142
    ("Karbek", "Walenty", "Kraśnik", "Aktor / Powód", 142, "Aktor / Powód", "Dylacja z P. Sukiennikiem o komornika Mazurka."),
    ("Sukiennik", "Paweł", "Kraśnik", "Pozwany", 142, "Pozwany", "Spór z W. Karbkiem o stodołę."),
    ("Maziaczyk", "Sebastian", "Kraśnik", "Aktor / Powód", 142, "Aktor / Powód", "Dylacja w sprawie pożaru z M. Skrzypkiem."),
    ("Skrzypek", "Maciej", "Kraśnik", "Pozwany", 142, "Pozwany", "Dylacja do poniedziałku."),

    # #143
    ("Biernacki", "Maciej", "Kraśnik", "Aktor / Świadek", 143, "Aktor / Świadek", "Wyrok na 17 złp za żyto vs M. Ryszkowski; zeznanie dla Sz. Kosińskiego."),
    ("Ryszkowski", "Marcin", "Kraśnik", "Pozwany", 143, "Pozwany", "Nakaz zapłaty 17 złp M. Biernackiemu.", "Rybiński [?]"),
    ("Kosiński", "Szymon", "Kraśnik", "Aktor / Powód", 143, "Aktor / Powód", "Spór z Ryczywołkiem o słomę, snopy żyta i tarcice."),
    ("Ryczywołek", "Ryczywołek", "Kraśnik", "Komornik / Obwiniony", 143, "Obwiniony", "Oskarżony o kradzież słomy i 3 snopów żyta."),
    ("Smorczewski", "Smorczewski", "Kraśnik", "Świadek rewizji", 143, "Wzmiankowany", "Uczestniczył w rewizji z Sz. Kosińskim.", "Smorzewski [?]"),

    # #144
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 144, "Aktor / Powód", "Odłożenie sprawy o dług z W. Zającem."),
    ("Zając", "Wawrzyniec", "Kraśnik", "Pozwany", 144, "Pozwany", "Spór z Żydem Moszkiem Koplikiem."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Kontumax / Dłużnik", 144, "Kontumax", "Wyrok zaoczny na 30 złp dla Bractwa Różańcowego."),

    # #145
    ("Wdowiarek", "Szymon", "Kraśnik", "Aktor / Powód", 145, "Aktor / Powód", "Spór z B. Sadzikiem o 20 złp za konia i skórę."),
    ("Sadzik", "Bartłomiej", "Kraśnik", "Pozwany", 145, "Pozwany", "Pozwany o 20 złp przez Sz. Wdowiarka."),
    ("Lisek", "Jakub", "Kraśnik", "Pozwany", 145, "Pozwany", "Przyznał się do zabrania włoka klasztornego z synem Balajowym."),
    ("Balaj", "Jan", "Kraśnik", "Współsprawca", 145, "Wzmiankowany", "Z synem Balajowym łowił ryby włokiem klasztornym."),

    # #146
    ("Lisek", "Jakub", "Kraśnik", "Pozwany", 146, "Pozwany", "Nakaz zwrotu całego włoka konwentowi kraśnickiemu."),
    ("Częstkowicowa", "Częstkowicowa", "Kraśnik", "Aktorka / Powódka", 146, "Aktorka / Powódka", "Spór z J. Szymurą; dylacja o opiekuna."),
    ("Szymura", "Jan", "Kraśnik", "Pozwany", 146, "Pozwany", "Spór z Częstkowicową.", "Szynusza [?]"),
    ("Starybracik", "Tomasz", "Kraśnik", "Aktor / Powód", 146, "Aktor / Powód", "Pozew przeciw młynarzowi B. Wdowiarkowi o pobicie żony."),
    ("Wdowiarek", "Bartłomiej", "Kraśnik", "Młynarz", 146, "Pozwany", "Pozwany przez T. Starybracika.", "Włosek [?]"),
    ("Wdowiarek", "Szymon", "Kraśnik", "Aktor / Powód", 146, "Aktor / Powód", "Dylacja z W. Szczygłem."),
    ("Szczygieł", "Wawrzyniec", "Kraśnik", "Pozwany", 146, "Pozwany", "Spór z Sz. Wdowiarkiem."),

    # #147
    ("Skrzypek", "Maciej", "Kraśnik", "Strona", 147, "Strona", "Zeznanie S. Mazianowicza i dylacja z Ryczywołkiem."),
    ("Mazianowicz", "Sebastian", "Kraśnik", "Świadek", 147, "Świadek", "Zeznał o krzykach w domu żydowskim Zariczki.", "Maziarzczyk [?]"),
    ("Zariczka", "Zariczka", "Kraśnik", "Żydówka", 147, "Wzmiankowana", "W jej domu doszło do gwałtu i krzyków."),
    ("Skolnik", "Skolnik", "Kraśnik", "Żyd kraśnicki", 147, "Wzmiankowany", "Wszedł do domu Zariczki z Żydami."),
    ("Ryczywołek", "Ryczywołek", "Kraśnik", "Aktor / Powód", 147, "Aktor / Powód", "Dylacja z M. Skrzypkiem."),
    ("Paichowic", "Tomasz", "Kraśnik", "Aktor / Powód", 147, "Aktor / Powód", "Dylacja z M. Szwedem."),
    ("Szwed", "Marcin", "Kraśnik", "Pozwany", 147, "Pozwany", "Spór z T. Paichowicem."),

    # #148
    ("Częstkowiczówna", "Marianna", "Kraśnik", "Panna / Aktorka", 148, "Aktorka / Powódka", "Pozwała J. Szymurę o dom po ojcu Mateuszu Częstkowicu."),
    ("Częstkowic", "Mateusz", "Kraśnik", "Zmarły ojciec Marianny", 148, "Zmarły właściciel", "Po nim pozostał sporny dom."),
    ("Szymura", "Jan", "Kraśnik", "Pozwany", 148, "Pozwany", "Kupił dom po M. Częstkowicu od starszego brata.", "Grzymuła [?]"),
    ("Paichowic", "Tomasz", "Kraśnik", "Aktor / Powód", 148, "Aktor / Powód", "Ugoda z A. Szymańskim pod vadium 15 grzywien."),
    ("Szymański", "Aleksander", "Kraśnik", "Pozwany", 148, "Pozwany", "Ugoda z T. Paichowicem o pobicie i zniewagi."),

    # #149
    ("Kłopotowa", "Zofia", "Kraśnik", "Żona Jakuba Kłopota / Świadek", 149, "Świadek", "Zeznała o bójce Z. Wolakowej w domu W. Dudka."),
    ("Kłopot", "Jakub", "Kraśnik", "Mąż Zofii", 149, "Małżonek", "Mąż Zofii Kłopotowej."),
    ("Dudek", "Wawrzyniec", "Kraśnik", "Pozwany", 149, "Pozwany", "Uwolniony z pozwu Z. Wolakowej o pobicie."),
    ("Wolakowa", "Zofia", "Kraśnik", "Aktorka / Powódka", 149, "Aktorka / Powódka", "Naszła z furią dom Dudka; jej pozew oddalono."),

    # #150
    ("Kosiński", "Szymon", "Kraśnik", "Aktor / Powód", 150, "Aktor / Powód", "Rozliczenie z M. Biernackim."),
    ("Biernacki", "Maciej", "Kraśnik", "Pozwany", 150, "Pozwany", "Dekret o wyjściu z więzienia po rozliczeniu."),
    ("Wiązkowic", "Szymon", "Kraśnik", "Kontumax", 150, "Kontumax", "Skazany zaocznie z instancji M. Kępki."),
    ("Kępka", "Maciej", "Kraśnik", "Aktor / Powód", 150, "Aktor / Powód", "Uzyskał kontumację przeciw Sz. Wiązkowicowi."),
    ("Pietrak", "Sebastian", "Kraśnik (Przedmieście)", "Przedmieszczanin / Obdukowany", 150, "Obdukowany / Poszkodowany", "Pobity obuchem (aż obuch pękł) przez B. Szafankowica.", "Piotrak [?]"),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 150, "Ławnik / Obducent", "Obdukcja ran S. Pietraka."),
    ("Szymura", "Jan", "Kraśnik", "Ławnik przysięgły", 150, "Ławnik / Obducent", "Obdukcja ran S. Pietraka."),
    ("Janaszkowic", "Ubald", "Kraśnik", "Wójt kraśnicki", 150, "Wójt zlecający obdukcję", "Zlecił obdukcję ran S. Pietraka."),
    ("Szafankowic", "Baltazar", "Kraśnik", "Sprawca pobicia", 150, "Obwiniony", "Pobił obuchem S. Pietraka podczas pasienia koni."),
    ("Madey", "Paweł", "Budzyń / Piaski", "Wójt gromadzki z Budzynia i Piasków", 150, "Świadek", "Obecny przy proteście i obdukcji S. Pietraka.")
]

for m in mentions:
    add_mention(*m)

reconciled = []
seen_keys = {}

for p in gen_data:
    key = (p["nazwisko"].strip(), p["imie"].strip(), p["miejsce"].strip())
    if key in seen_keys:
        target = seen_keys[key]
        for s in p["skany_list"]:
            if s not in target["skany_list"]:
                target["skany_list"].append(s)
        for w in p["wystapienia"]:
            if not any(tw["skan"] == w["skan"] and tw["rola"] == w["rola"] and tw.get("kwota_ctx") == w.get("kwota_ctx") for tw in target["wystapienia"]):
                target["wystapienia"].append(w)
        continue
    seen_keys[key] = p
    reconciled.append(p)

for idx, p in enumerate(reconciled, 1):
    p["lp"] = idx
    p["skany_list"] = sorted(list(set(p["skany_list"])))
    p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
    years = sorted(list(set(int(str(w["rok"])[:4]) for w in p["wystapienia"] if str(w.get("rok", ""))[:4].isdigit())))
    if years:
        p["min_rok"] = years[0]
        p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
    p["liczba_wystapien"] = len(p["wystapienia"])
    for w in p["wystapienia"]:
        if not w.get("rola") or not w["rola"].strip():
            w["rola"] = "Wzmiankowany"
    if not p.get("funkcja") or not p["funkcja"].strip():
        p["funkcja"] = "Mieszkaniec / Strona"
    roles_summary = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part6.json", "w", encoding="utf-8") as f:
    json.dump(reconciled, f, ensure_ascii=False, indent=2)

with open("krasnik_j21_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'])
    for p in reconciled:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p.get("wariant_nazwiska", "")
        ])

print(f"Zapisano gen_data_j21_part6.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
