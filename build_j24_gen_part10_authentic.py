import csv
import json

with open("gen_data_j24_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        merged_vars = list(dict.fromkeys(existing_vars + new_vars))
        p["wariant_nazwiska"] = ", ".join(merged_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w_item in wystapienia_nowe:
            if not any(ew["skan"] == w_item["skan"] and ew["rola"] == w_item["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w_item)
            existing_skans.add(w_item["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w_item["rok"]) for w_item in p["wystapienia"] if str(w_item["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        min_rok = years[0] if years else 1759
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant,
            "skany_list": skany_list,
            "skany_roboczo": skany_roboczo,
            "min_rok": min_rok,
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
        }
        gen_data.append(rec)
        by_key[key] = rec


def w(skan, rok, nazwa, rola, kontekst):
    return {"skan": skan, "rok": rok, "nazwa": nazwa, "rola": rola, "kontekst": kontekst}


entries = [
    ("Walenty", "Szafrański", "Szafranski?, Sołowiński?", "Kraśnik", "Mieszczanin prezentujący obdukcję ran po pobiciu przez Kazimierza Młynarskiego (1759)", [
        w(226, 1759, "uczciwy Walenty Szafranski [Szafrański? / Sołowiński?]", "Poszkodowany", "Obdukcja z 12 VI 1759")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Cechmistrz kunsztu szewskiego oskarżony o pobicie Walentego Szafrańskiego w gospodzie (1759)", [
        w(226, 1759, "uczciwy Kazimierz Młynarski Cechmistrz kunsztu szewskiego", "Oskarżony", "Obdukcja Szafrańskiego")
    ]),
    ("Jakub", "Jasiński", "", "Kraśnik", "Mieszczanin manifestujący przeciw Grzegorzowi Kowalczykowi o niestawienie się i areszt gruntów Stasiowskich (1759)", [
        w(227, 1759, "uczciwy Jakub Jasiński", "Manifestujący", "Manifestacja z 15 VI 1759"),
        w(230, 1759, "Jakub Jasiński", "Protestowany", "Remonifestacja Kowalczyka")
    ]),
    ("Grzegorz", "Kowalczyk", "Kowalski?, Stasiów?", "Kraśnik / Urzędów", "Sukcesor gruntów Stasiowskich w sporze z Jakubem Jasińskim oraz pozwany przez Staszewskiego i Cichonia (1759)", [
        w(227, 1759, "Grzegorz Kowalczyk", "Protestowany", "Manifestacja Jasińskiego"),
        w(230, 1759, "uczciwy Grzegorz Kowalczyk Possessor teraznieyszy", "Remonifestujący", "Remonifestacja z 22 VI 1759"),
        w(243, 1759, "uczciwy Grzegorz Kowalczyk kowaln. obywat. krasn.", "Pozwany", "Sprawa o krowę i piłę")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Deputat kraśnicki zakładający areszt na domostwo Rachunia oraz powód przeciw Walentemu Rachuniowi (1759)", [
        w(228, 1759, "Sławet. Marcin Morel Deputat Krasn. / zięć", "Aresztujący / Pozwany", "Areszt domostwa Rachunia"),
        w(236, 1759, "Sławet. Marcin Morel Deputat Krasnic.", "Powód", "Dekret z wadium 14 grzywien"),
        w(239, 1759, "Sławet. Marcin Morel", "Wierzyciel wyroku", "Poręczenie Krzeszowskiego")
    ]),
    ("Kazimierz", "Rachoń", "Rachuń?", "Kraśnik", "Właściciel domostwa objętego aresztem przez deputata Marcina Morela (1759)", [
        w(228, 1759, "Kazimierz Rachuń [Rachoń?]", "Posiadacz domostwa", "Areszt z 16 VI 1759")
    ]),
    ("Walenty", "Rachoń", "Rachuń?", "Kraśnik", "Mieszczanin w sporze rodzinnym z Marcinem Morelem oraz skazany za dyfamację Morela i instygatora Zratkowskiego (1759)", [
        w(228, 1759, "uczciwy Walenty Rachuń [Rachoń?]", "Powód", "Sprawa o areszt domostwa"),
        w(236, 1759, "uczciwy Walenty Rachuń [Rachoń?] M.K.", "Pozwany", "Dekret 14 grzywien wadium"),
        w(237, 1759, "uczciwy Walenty Rachuń [Rachoń?] M.K.", "Pozwany", "Dekret w sprawie Zratkowskiego"),
        w(239, 1759, "uczciwy Walenty Rachuń [Rachoń?]", "Objęty rękojmią", "Poręczenie Szymona Krzeszowskiego")
    ]),
    ("Chana", "[Córka Irzaka]", "Hana?", "Kraśnik (kahał)", "Starozakonna starsza córka zmarłego Irzaka sprzedająca połowę browaru za 90 zł (1759)", [
        w(229, 1759, "Starozakonna Chana [Hana?] Irzaka nieboszczyka starsza curka", "Sprzedająca", "Sprzedaż browaru z 21 VI 1759")
    ]),
    ("Irzak", "[Zmarły]", "", "Kraśnik (kahał)", "Nieboszczyk ojciec Chany sprzedającej browar (zm. przed 1759)", [
        w(229, 1759, "Irzak nieboszczyk", "Zmarły ojciec", "Sprzedaż browaru Chany")
    ]),
    ("[N.N.]", "Chłopkowski", "Stochowski?", "Kraśnik", "Sąsiad graniczny browaru sprzedanego przez Chanę Irzakównę (1759)", [
        w(229, 1759, "uczciwy Chłopkowski [Stochowski?]", "Sąsiad graniczny", "Sprzedaż browaru")
    ]),
    ("Herszek", "Leybusiewicz", "", "Kraśnik (kahał)", "Starozakonny nabywca połowy browaru od Chany Irzakówny za 90 zł (1759)", [
        w(229, 1759, "starozakonny Herszek Leybusiewicz", "Nabywca", "Kupno browaru za 90 zł")
    ]),
    ("Szmul", "Leybusiewicz", "", "Kraśnik (kahał)", "Starozakonny współnabywca połowy browaru od Chany Irzakówny za 90 zł (1759)", [
        w(229, 1759, "starozakonny Szmul Leybusiewicz", "Nabywca", "Kupno browaru za 90 zł")
    ]),
    ("Mikołaj", "Biegaj", "Biegay", "Kraśnik", "Sławetny mieszczanin w sporach z wielmożnym Gadomskim o orkę oraz o pożyczony czerwony złoty (1759)", [
        w(229, 1759, "Famatus Nicolaus Biegay", "Strona", "Interrogatoria przeciw Gadomskiemu"),
        w(245, 1759, "Sławet. Mikołaj Biegay M.K.", "Pozwany", "Dekret o czerwony złoty = 17 zł")
    ]),
    ("[N.N.]", "Gadomski", "", "Kraśnik (okolica)", "Wielmożny pan i gubernator dóbr chorążyny Łubieńskiej Wybranowskiej pozywający Mikołaja Biegaya (1759)", [
        w(229, 1759, "Magnificus Dominus Gadomski", "Strona", "Interrogatoria Biegaya"),
        w(230, 1759, "Pan Gadomski", "Strona", "Zeznanie Jardzika"),
        w(244, 1759, "Szlachetnie Urodzony JMość [Gadomski]", "Powód", "Początek sprawy z 1 XII 1759"),
        w(245, 1759, "JMość Pan Gadomski Gubernator Dóbr", "Powód", "Dekret o czerwony złoty")
    ]),
    ("Grzegorz", "Jardzik", "", "Kraśnik", "Świadek zeznający w sprawie Mikołaja Biegaya przeciw panu Gadomskiemu (1759)", [
        w(229, 1759, "Testis Honestus Gregorius Jardzik antoppid. Cras.", "Świadek", "Interrogatoria z 22 VI 1759"),
        w(230, 1759, "Grzegorz Jardzik", "Świadek", "Dokończenie zeznania")
    ]),
    ("Antoni", "Pałka", "", "Kraśnik", "Ojczym Marianny skarżący Łukasza Rymarczyka o jej pobicie oraz protestowany przez Andrzeja Zratkowskiego (1759)", [
        w(230, 1759, "uczciwy Antoni Pałka M.K.", "Ojczym", "Obdukcja pasierbicy Marianny"),
        w(232, 1759, "uczciwy Antoni Pałka M.K.", "Powód", "Dekret 7 grzywien na Rymarczyka"),
        w(233, 1759, "uczciwy Antoni Pałka M.K.", "Protestowany", "Manifestacja Zratkowskiego")
    ]),
    ("Marianna", "[Pasierbica Pałki]", "", "Kraśnik", "Dziewczyna przyprowadzona przez matkę na obdukcję ran po pobiciu przez Łukasza Rymarczyka (1759)", [
        w(230, 1759, "Pasierbica na Imię Marianna", "Poszkodowana", "Obdukcja z 23 VI 1759"),
        w(231, 1759, "Marianna", "Poszkodowana", "Dokończenie obdukcji")
    ]),
    ("Łukasz", "Rymarczyk", "", "Kraśnik", "Mieszczanin skazany na 7 grzywien za pobicie pasierbicy Antoniego Pałki (1759)", [
        w(231, 1759, "uczciwy Łukasz Rymarczyk M.K.", "Oskarżony", "Obdukcja Marianny"),
        w(232, 1759, "uczciwy Łukasz Rymarczyk M.K.", "Pozwany", "Dekret 7 grzywien"),
        w(233, 1759, "uczciwy Łukasz Rymarczyk", "Objęty rękojmią", "Poręczenie Zratkowskiego i Rymarczyka")
    ]),
    ("Matyasz", "Piotrowczyk", "", "Kraśnik", "Ojciec Marcina manifestujący przeciw Matyaszowi Kiliankowi o pobicie syna (1759)", [
        w(231, 1759, "uczciwy Matyasz Piotrowczyk M.K.", "Manifestujący", "Manifestacja z 25 VI 1759")
    ]),
    ("Marcin", "Piotrowczyk", "", "Kraśnik", "Syn Matyasza Piotrowczyka pobity przez Matyasza Kilianka (1759)", [
        w(231, 1759, "syn na Imię Marcin", "Poszkodowany", "Manifestacja ojca Matyasza")
    ]),
    ("Matyasz", "Kilianek", "", "Kraśnik", "Oskarżony w manifestacji Matyasza Piotrowczyka o pobicie jego syna Marcina (1759)", [
        w(231, 1759, "uczciwy Matyasz Kilianek M.K.", "Protestowany", "Manifestacja z 25 VI 1759")
    ]),
    ("Zofia", "Piotrowczykowa", "", "Kraśnik", "Wdowa nakładająca areszt na zbiór na swoim gruncie własnym (1759)", [
        w(231, 1759, "uczciwa Zofia Piotrowczykowa wdowa", "Aresztująca", "Areszt z 25 VI 1759"),
        w(232, 1759, "Zofia Piotrowczykowa", "Aresztująca", "Dokończenie wpisu")
    ]),
    ("Andrzej", "Zratkowski", "Zdratkowski?", "Kraśnik", "Sławetny instygator miejski ręczący za Łukaszem Rymarczykiem oraz pozywający Antoniego Pałkę i Walentego Rachunia (1759)", [
        w(233, 1759, "Sławet. Andrzej Zratkowski [Zdratkowski?] (+)", "Ręczyciel / Manifestujący", "Rękojmia i manifestacja"),
        w(237, 1759, "Sławet. Andrzej Zratkowski [Zdratkowski?] Instygator mieyski", "Powód", "Dekret przeciw Rachuniowi"),
        w(239, 1759, "Sławet. Andrzej Zratkowski", "Wierzyciel wyroku", "Poręczenie Krzeszowskiego")
    ]),
    ("Andrzej", "Rymarczyk", "", "Kraśnik", "Mieszczanin ręczący krzyżykiem za Łukaszem Rymarczykiem (1759)", [
        w(233, 1759, "Andrzej Rymarczyk (+)", "Ręczyciel", "Rękojmia z 25 VI 1759")
    ]),
    ("Łukasz", "Pałka", "", "Kraśnik", "Mieszczanin prezentujący obdukcję ran przeciw młynarzowi grobelnemu Jakubowi Bieteckiemu (1759)", [
        w(233, 1759, "uczciwy Łukasz Pałka Mieszcz. Krasnic.", "Poszkodowany", "Obdukcja z 26 VI 1759"),
        w(234, 1759, "Łukasz Pałka", "Poszkodowany", "Dokończenie obdukcji")
    ]),
    ("Jakub", "Bietecki", "", "Kraśnik", "Młynarz grobelny oskarżony z żoną o pobicie Łukasza Pałki i znieważenie jego matki (1759)", [
        w(234, 1759, "uczciwy Jakub Bietecki młynarz grobelny", "Oskarżony", "Obdukcja Łukasza Pałki")
    ]),
    ("Szloma", "[Starozakonny]", "Zelman?, Majer?, Leyzor?", "Kraśnik (kahał)", "Starozakonny składający zeznanie o rozporządzeniu domostwem i sklepem górnym (1759)", [
        w(234, 1759, "starozakonny [Szloma? / Majer?]", "Zeznający", "Zapis o sklepie górnym"),
        w(235, 1759, "[Szloma? / Majer?]", "Podpisujący po hebrajsku", "Dokończenie zapisu")
    ]),
    ("Helia", "Herszkówna", "", "Kraśnik (kahał)", "Starozakonna wymieniona w zapisie rozporządzenia domostwem i sklepem górnym (1759)", [
        w(234, 1759, "Helia Herszkówna", "Wspomniana", "Zapis o sklepie górnym")
    ]),
    ("Feyga", "Słapianka", "", "Kraśnik (kahał)", "Starozakonna w sporze z dawnym rajcą Antonim Petrykowskim o browar i naczynia browarne (1759)", [
        w(235, 1759, "starozakonna Feyga de gente Słapianka", "Powódka", "Sprawa o naczynia browarne"),
        w(236, 1759, "starozakonna Feyga de gente Słapianka", "Kwitująca", "Kwitacja z podpisem hebrajskim")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Dawny rajca w sporze ze starozakonną Feygą Słapianką o naczynia browarne (1759)", [
        w(235, 1759, "Sławet. Antoni Petrykowski Dawny Rayca", "Pozwany", "Sprawa o naczynia browarne"),
        w(236, 1759, "Sławet. Antoni Petrykowski", "Posiadacz browaru", "Kwitacja Feygi Słapianki")
    ]),
    ("Krzysztofowa", "Grzybowa", "Grzybkowa?", "Kraśnik", "Wdowa dochodząca od Matyasza Kawki sprawy o ugór, tatarczysko i ćwierć pola (1759)", [
        w(235, 1759, "uczciwa Krzysztofowa Grzybowa [Grzybkowa?] wdowa", "Powódka", "Zeznanie Stróżnika"),
        w(237, 1759, "uczciwa Krzysztofowa Grzybowa [Grzybkowa?] wdowa", "Powódka", "Dylacja w sprawie o ćwierć pola"),
        w(238, 1759, "Grzybowa [Grzybkowa?]", "Powódka", "Dokończenie dylacji")
    ]),
    ("Matyasz", "Stróżnik", "", "Kraśnik", "Mieszczanin zeznający na instancję Krzysztofowej Grzybowej w sprawie Matyasza Kawki (1759)", [
        w(235, 1759, "uczciwy Matyasz Stróżnik M.K.", "Świadek", "Zeznanie z 27 VI 1759"),
        w(236, 1759, "Matyasz Stróżnik", "Świadek", "Dokończenie zeznania")
    ]),
    ("Matyasz", "Kawka", "", "Kraśnik", "Mieszczanin pozwany przez wdowę Krzysztofową Grzybową o ćwierć pola i tatarczysko (1759)", [
        w(235, 1759, "uczciwy Matyasz Kawka", "Pozwany", "Zeznanie Stróżnika"),
        w(237, 1759, "uczciwy Matyasz Kawka M.K.", "Pozwany", "Dylacja z 27 VI 1759"),
        w(238, 1759, "Matyasz Kawka", "Pozwany", "Dokończenie dylacji")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt kraśnicki manifestujący wraz z ławą przeciw burmistrzowi Stanisławowi Krzeszowskiemu i Antoniemu Okoniowi (1759)", [
        w(238, 1759, "Zacnie Urodzony Woyt Michał Krzywicki", "Manifestujący", "Manifestacja z 27 VI 1759")
    ]),
    ("Stanisław", "Krzeszowski", "Kreszowski?", "Kraśnik", "Burmistrz kraśnicki protestowany przez wójta Michała Krzywickiego za sprowadzanie stron do domu (1759)", [
        w(238, 1759, "Sławet. Stanisław Kres: [Krzeszowski?] Burmistrz", "Protestowany", "Manifestacja wójta Krzywickiego")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Sławetny protestowany wraz ze Stanisławem Krzeszowskim przez wójta Michała Krzywickiego (1759)", [
        w(238, 1759, "Sławet. Antoni Okoń", "Protestowany", "Manifestacja wójta Krzywickiego")
    ]),
    ("Szymon", "Krzeszowski", "Kreszowski?", "Kraśnik", "Sławetny ławnik ręczący krzyżykiem za Walentym Rachuniem (1759)", [
        w(239, 1759, "Sławetny Szymon Kreszowski [Krzeszowski] L.K. (+)", "Ręczyciel", "Poręczenie z 27 VI 1759")
    ]),
    ("Jankiel", "Krerzuk", "Krerzuk?", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki manifestujący przeciw krupcerzom o pobicie i zniszczenie domu (1759)", [
        w(239, 1759, "starozakonny Jankiel Krerzuk [?] obywatel kraśnicki", "Manifestujący", "Protest przeciw krupcerzom")
    ]),
    ("Abrachowicz", "Wolf", "", "Blinów", "Niewierny arendarz blinowski odbierający kotły miedziane po rewizji urzędowej (1759)", [
        w(240, 1759, "niewierny Abrachowicz Wolf arendarz Blinowski", "Odbierający kotły", "Rewizja propinacji blinowskiej")
    ]),
    ("[N.N.]", "Broch", "", "Blinów / Chełmskie", "JW Pan Skarbnik Chełmski, dzierżawca propinacji blinowskiej (1759)", [
        w(240, 1759, "JWMość Pan Broch Skarbnik Chełmski", "Dzierżawca", "Rewizja kotłów blinowskich")
    ]),
    ("[N.N.]", "Jasielski", "", "Blinów", "Szlachetnie urodzony administrator obecny przy rewizji kotłów blinowskich (1759)", [
        w(240, 1759, "Pan Szlachetnie Urodzony Jasielski administrator", "Administrator", "Rewizja kotłów z 27 XI 1759")
    ]),
    ("Anna", "Myśliwcowa", "Tokarzówna", "Kraśnik (Piaski)", "Córka Matyasza Tokarza i Barbary Bogdanowiczówny sprzedająca pół ćwierci pola na Piaskach siostrzeńcowi (1759)", [
        w(241, 1759, "Anna de Giente Tokarzówna / Anna Myśliwcówna (+)", "Sprzedająca", "Sprzedaż gruntu na Piaskach")
    ]),
    ("Stanisław", "Myśliwiec", "", "Kraśnik (Piaski)", "Mąż Anny z Tokarzów sprzedającej grunt na przedmieściu Piaski (1759)", [
        w(241, 1759, "Stanisław Myśliwiec", "Mąż sprzedającej", "Sprzedaż gruntu na Piaskach")
    ]),
    ("Matyasz", "Tokarz", "", "Kraśnik (Piaski)", "Ojciec Anny Myśliwcowej, po którym pochodziła sprzedawana sukcesja na Piaskach (1759)", [
        w(241, 1759, "uczciwy Matyasz Tokarz przedmieść. kraśnicki", "Ojciec", "Sukcesja na Piaskach")
    ]),
    ("Barbara", "Tokarzowa", "Bogdanowiczówna", "Kraśnik (Piaski)", "Matka Anny Myśliwcowej z domu Bogdanowiczówna (1759)", [
        w(241, 1759, "Barbara de Giente Bogdanowiczówna", "Matka", "Sukcesja na Piaskach")
    ]),
    ("Matusz", "Rymarczyk", "Mateusz", "Kraśnik (Piaski)", "Siostrzeniec Anny Myśliwcowej kupujący pół ćwierci pola na Piaskach za 21 zł (1759)", [
        w(241, 1759, "uczciwy Mateusz Rymarczyk siestrzeniec", "Nabywca", "Kupno gruntu za 21 zł")
    ]),
    ("Franciszek", "Jurandkiewicz", "", "Kraśnik", "Ławnik kraśnicki pozywający Benedykta Kawkę o utraconego konia i piłę (1759)", [
        w(241, 1759, "Famatus Franciscus Jurandkiewicz Scab. Cras.", "Powód", "Interrogatoria z 28 XI 1759"),
        w(242, 1759, "Jurandkiewicz", "Powód", "Zeznanie Jana Bogaty"),
        w(244, 1759, "Sławet. Franciszek Jurandkiewicz Ław. Kras.", "Powód", "Dylacja z 28 XI 1759")
    ]),
    ("Benedykt", "Kawka", "", "Kraśnik", "Mieszczanin pozwany przez ławnika Franciszka Jurandkiewicza o piłę i konia (1759)", [
        w(241, 1759, "Honestus Bened. Kawka", "Pozwany", "Interrogatoria z 28 XI 1759"),
        w(242, 1759, "Kawka Civ. Cras.", "Pozwany", "Zeznanie Jana Bogaty"),
        w(244, 1759, "uczciwy Benedykt Kawka M.K.", "Pozwany", "Dylacja do piątku")
    ]),
    ("Jan", "Bogata", "Boguta?", "Kraśnik", "Świadek zeznający w sprawie Jurandkiewicza przeciw Kawce o koniu, pile i postronku (1759)", [
        w(242, 1759, "Testis Jan Bogata [Boguta?] Civis Cras.", "Świadek", "Zeznanie z 28 XI 1759")
    ]),
    ("Piotr", "Gołębiowski", "", "Kraśnik", "Mieszczanin wymieniony w zeznaniu Jana Bogaty podczas poszukiwań konia (1759)", [
        w(242, 1759, "uczciwy Piotr Gołębiowski", "Wspomniany", "Zeznanie Jana Bogaty")
    ]),
    ("[N.N.]", "Banach", "", "Kraśnik", "Gospodarz wymieniony w zeznaniu Jana Bogaty w sprawie postronka i pęt (1759)", [
        w(242, 1759, "Banach", "Wspomniany", "Zeznanie Jana Bogaty")
    ]),
    ("Jędrzej", "Słomkowski", "", "Kraśnik", "Syn Słomkowskiego wymieniony w zeznaniu Jana Bogaty (1759)", [
        w(242, 1759, "syn [Słomkowskiego] na Imię Jędrzey", "Wspomniany", "Zeznanie Jana Bogaty")
    ]),
    ("Sebastian", "Staszewski", "", "Urzędów", "Mieszczanin urzędowski pozywający Grzegorza Kowalczyka o krowę i piłę (1759)", [
        w(243, 1759, "uczciwy Sebastyan Staszewski mieszcz. urzędowski", "Powód", "Dekret z 28 XI 1759")
    ]),
    ("Jacenty", "Cichoń", "", "Urzędów", "Mieszczanin urzędowski współpowód z Sebastianem Staszewskim przeciw Grzegorzowi Kowalczykowi (1759)", [
        w(243, 1759, "uczciwy Jacenty Cichoń mieszcz. urzędowski", "Powód", "Dekret z 28 XI 1759")
    ]),
    ("Złota", "[Starozakonny]", "", "Kraśnik (kahał)", "Starozakonny piekarz, u którego przeprowadzono rewizję przeciwpożarową pieca (1759)", [
        w(244, 1759, "niewierny Złota piekarz", "Kontrolowany", "Rewizja przeciwpożarowa z 28 XI 1759")
    ]),
    ("Majer", "Struski", "", "Kraśnik (kahał)", "Starozakonny mieszkaniec, u którego w izdebce stwierdzono niebezpieczny nieopierzony komin (1759)", [
        w(244, 1759, "niewierny Majer Struski", "Kontrolowany", "Rewizja przeciwpożarowa")
    ]),
    ("Antoni", "Suliczyński", "", "Kraśnik", "Ławnik kraśnicki przeprowadzający rewizję kominów oraz obecny przy wpłacie grzywien Bilskiego (1759)", [
        w(244, 1759, "Sławet. Antoni Suliczyński", "Deputowany ławnik", "Rewizja przeciwpożarowa"),
        w(248, 1759, "Sławet. Antoni Suliczyński Ł.K.", "Ławnik", "Wpłata grzywien Bilskiego")
    ]),
    ("Adam", "Zadet", "Zadka?", "Kraśnik", "Ławnik kraśnicki przeprowadzający rewizję przeciwpożarową u Złoty i Majera Struskiego (1759)", [
        w(244, 1759, "Sławet. Adam Zadet", "Deputowany ławnik", "Rewizja przeciwpożarowa z 28 XI 1759")
    ]),
    ("[N.N.]", "Łubieńska", "Lubieńska?, Wybranowska?", "Kraśnik (okolica)", "JW Pani Chorążyna wdowa, której dóbr gubernatorem był Gadomski (1759)", [
        w(245, 1759, "JWiel. JMość Pani Chorążyna Łubieńska [Lubieńska?] Wybranowska wdowa", "Właścicielka dóbr", "Sprawa Gadomskiego z Biegayem")
    ]),
    ("Dominik", "Frankiewicz", "", "Kraśnik", "Urodzony świadek zeznający pod przysięgą o kwitach Tomasza Michałka na 720 zł z 1756 r. (1759)", [
        w(245, 1759, "urodzony Dominik Frankiewicz", "Świadek", "Przysięga z 3 XII 1759"),
        w(246, 1759, "Dominik Frankiewicz", "Świadek / Podpisujący", "Wypis kwitów na 720 zł")
    ]),
    ("Tomasz", "Michałek", "", "Batorz", "Mieszkaniec Batorza spłacający 720 zł długu Szlomie Herszkowiczowi w 1756 r. (1756, 1759)", [
        w(245, 1759, "Tomasz Michałek", "Wystawca kwitów", "Zeznanie Frankiewicza"),
        w(246, 1759, "Tomasz Michałek z Batorzki [Batorza] (+)", "Dłużnik / Kwitujący", "Spłata 720 zł z 1756 r.")
    ]),
    ("Szloma", "Herszkowicz", "", "Kraśnik (kahał)", "Obywatel kraśnicki odbierający 720 zł na trzy karty dłużne od Tomasza Michałka z Batorza (1756, 1759)", [
        w(246, 1759, "Szloma Herszkowicz obywat. krasn.", "Wierzyciel", "Spłata trzech kart dłużnych")
    ]),
    ("Michał", "Mieszkowski", "Mieszowski?", "Bychawa / Kraśnik", "Świadek obecny przy wystawieniu kwitu generalnego między Michałkiem a Herszkowiczem (1756, 1759)", [
        w(246, 1759, "Michał Mieszowski [Mieszkowski?]", "Świadek", "Kwit generalny z 29 XI 1756")
    ]),
    ("Antoni", "Bilski", "", "Zakrzówek", "Poddany opata koprzywnickiego ze wsi Zakrzówka w obopólnym zatargu z Janklem i jego żoną (1759)", [
        w(246, 1759, "pracowity Antoni Bilski ze wsi Zakrzówka", "Skarżący", "Skarga na Jankla"),
        w(247, 1759, "pracowity Antoni Bilski poddany Opata Koprzywnickiego", "Pozwany", "Dekret 3 grzywien"),
        w(248, 1759, "Antoni Bilski (+)", "Wpłacający karę", "Oddanie 2 zł 16 gr sądowi")
    ]),
    ("Jankiel", "[Starozakonny]", "Jakiel?", "Kraśnik (kahał)", "Obywatel kraśnicki w zatargu i bójce z Antonim Bilskim z Zakrzówka (1759)", [
        w(246, 1759, "niewierny Jankiel obywatel krasn.", "Oskarżony", "Skarga Bilskiego"),
        w(247, 1759, "niewierny Jakiel [Jankiel] obywatel krasn.", "Powód", "Dekret przeciw Bilskiemu")
    ]),
    ("Janklowa", "[Żona Jankla]", "", "Kraśnik (kahał)", "Żona starozakonnego Jankla prezentująca rany po uderzeniu konewką przez Antoniego Bilskiego (1759)", [
        w(247, 1759, "niewierna Janklowa żona Jankla", "Poszkodowana", "Obdukcja z 3 XII 1759")
    ]),
    ("Jan", "Szubartowski", "Szubertowski?", "Kraśnik", "Ławnik delegowany do wizji ogródka Michała Posuniaka i wyceny zabitej samicy Krzeszowskiego (1759)", [
        w(248, 1759, "Sławet. Jan Szubertowski Ław. Kras.", "Deputowany ławnik", "Wizja ogródka z 10 VII 1759")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik delegowany z Janem Szubartowskim do wizji ogródka Michała Posuniaka (1759)", [
        w(248, 1759, "Sławet. Antoni Pilaszkiewicz Ław. Kras.", "Deputowany ławnik", "Wizja ogródka z 10 VII 1759")
    ]),
    ("Michał", "Posuniak", "", "Kraśnik", "Właściciel ogródka ze zniszczonym makiem obciążony taksą 1 zł 20 gr za zabitą samicę Krzeszowskiego (1759)", [
        w(248, 1759, "uczciwy Michał Posuniak M.K.", "Właściciel ogrodu", "Wizja z 10 VII 1759"),
        w(249, 1759, "uczciwy Michał Posuniak M.K.", "Winny szkody", "Taksa 1 zł 20 gr")
    ]),
    ("Wojciech", "Krzeszowski", "Kreszowski?", "Kraśnik", "Poszkodowany wskutek zabicia małej samicy wycenionej na 1 zł 20 gr (1759)", [
        w(248, 1759, "uczciwy Woyciech Kreszowski [Krzeszowski?]", "Poszkodowany", "Wizja ogródka Posuniaka"),
        w(249, 1759, "Woyciech Kreszowski [Krzeszowski?]", "Poszkodowany", "Taksa 1 zł 20 gr")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Starszy syn Grzegorza Pilaszkiewicza zeznający w sprawie brata Wawrzyńca o obecność Ziomkowej w domu ojca (1759)", [
        w(249, 1759, "uczciwy Tomasz Pilaszkiewicz", "Świadek", "Zeznanie z 11 VII 1759"),
        w(250, 1759, "Tomasz Pilaszkiewicz", "Świadek", "Dokończenie zeznania")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza pozywający brata Tomasza o świadectwo w sprawie Ziomkowej (1759)", [
        w(249, 1759, "brat Wawrzyniec Pilaszkiewicz", "Powód", "Zeznanie Tomasza")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Burmistrz kraśnicki przesłuchiwany pośrednio w zeznaniach synów o obecność białogłowy Ziomkowej (1759)", [
        w(249, 1759, "Sławet. Grzegorz Pilaszkiewicz", "Ojciec", "Zeznanie Tomasza"),
        w(250, 1759, "ojciec [Grzegorz Pilaszkiewicz]", "Ojciec", "Zeznania Tomasza i Stanisława")
    ]),
    ("Stanisław", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza zeznający o zastaniu białogłowy Ziomkowej w domu ojca po procesji (1759)", [
        w(249, 1759, "Stanisław Pilaszkiewicz", "Wspomniany", "Zeznanie Tomasza"),
        w(250, 1759, "Stanisław Pilaszkiewicz", "Świadek", "Zeznanie o Ziomkowej")
    ]),
    ("[N.N.]", "Ziomkowa", "", "Kraśnik", "Białogłowa widziana przez braci Pilaszkiewiczów w chacie ojca Grzegorza i uciekająca z miarką mąki (1759)", [
        w(249, 1759, "białogłowa Ziomkowa", "Wspomniana", "Zeznanie Tomasza"),
        w(250, 1759, "białogłowa na Imię Ziomkowa", "Wspomniana", "Zeznania Tomasza i Stanisława")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part10.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j24_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Wariant nazwiska", "Imię", "Miejsce zamieszkania",
        "Funkcja / Zawód", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for r in gen_data:
        writer.writerow([
            r["lp"], r["nazwisko"], r.get("wariant_nazwiska", ""), r["imie"],
            r["miejsce"], r["funkcja"], r["skany_roboczo"], r["zakres_lat"],
            r["liczba_wystapien"]
        ])

print(f"Zapisano gen_data_j24_part10.json ({len(gen_data)} profili) i CSV.")
