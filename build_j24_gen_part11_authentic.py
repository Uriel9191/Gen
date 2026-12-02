import csv
import json

with open("gen_data_j24_part10.json", "r", encoding="utf-8") as f:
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
    ("Stanisław", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza zeznający w sprawie Ziomkowej i współpozwany przez brata Wawrzyńca (1759)", [
        w(251, 1759, "Stanisław Pilaszkiewicz M.K.", "Świadek / Pozwany", "Zeznanie o Ziomkowej i dylacja")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Najstarszy syn Grzegorza Pilaszkiewicza wspomniany w zeznaniu brata Stanisława (1759)", [
        w(251, 1759, "brat Tomasz [Pilaszkiewicz]", "Wspomniany", "Zeznanie Stanisława")
    ]),
    ("[N.N.]", "Ziomkowa", "", "Kraśnik", "Białogłowa widziana w domu burmistrza Grzegorza Pilaszkiewicza (1759)", [
        w(251, 1759, "Ziomkowa", "Wspomniana", "Dokończenie zeznania Stanisława")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza w sporze z ojcem i bratem Stanisławem (1759)", [
        w(251, 1759, "uczciwy Wawrzyniec Pilaszkiewicz M.K.", "Powód", "Dylacja z 11 VII 1759"),
        w(259, 1759, "uczciwy Wawrzyniec Pilaszkiewicz", "Protestowany", "Manifestacja ojca Grzegorza"),
        w(260, 1759, "uczciwy Wawrzyniec Pilaszkiewicz", "Manifestujący", "Protest przeciw ojcu"),
        w(261, 1759, "Wawrzyniec Pilaszkiewicz", "Manifestujący", "Dokończenie protestu")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Burmistrz kraśnicki w sporze z synem Wawrzyńcem i wdową Kramarzową oraz ławnik przy intromisji Nowaczka (1759)", [
        w(251, 1759, "Sławet. Grzegorz Pilaszkiewicz Bur. Krasn.", "Pozwany", "Dylacja z 11 VII 1759"),
        w(259, 1759, "Sławet. Grzegorz Pilaszkiewicz Bur. Krasnic.", "Manifestujący", "Dwie manifestacje z 16 VII 1759"),
        w(260, 1759, "Sławet. Grzegorz Pilaszkiewicz", "Protestowany", "Manifestacja syna Wawrzyńca"),
        w(263, 1759, "Sławet. Grzegorz Pilaszkiewicz Ław. Krasnic.", "Ławnik", "Intromisja Józefa Nowaczka")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Sławetny prezentujący obdukcję ran przeciw majstrowi szewskiemu Szymonowi Nowackiemu (1759)", [
        w(251, 1759, "Sławetny Antoni Okoń M.K.", "Poszkodowany", "Początek obdukcji"),
        w(252, 1759, "Sławetny Antoni Okoń M.K.", "Poszkodowany", "Dokończenie obdukcji")
    ]),
    ("Szymon", "Nowacki", "", "Kraśnik", "Majster kunsztu szewskiego oskarżony o pobicie Antoniego Okonia i w wzajemnym sporze z Kazimierzem Młynarskim (1759)", [
        w(252, 1759, "uczciwy Szymon Nowacki M.K. kunsztu szewskiego majster", "Oskarżony", "Obdukcja Antoniego Okonia"),
        w(274, 1759, "uczciwy Szymon Nowacki M.K.", "Poszkodowany", "Obdukcja z 6 VIII 1759"),
        w(275, 1759, "Szymon Nowacki", "Strona sporu", "Obdukcja Młynarskiego")
    ]),
    ("Majer", "Szlasowicz", "Szlomowicz?", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki sprzedający swój browar Herszkowi i Szamelowi Haymowiczom (1759)", [
        w(252, 1759, "starozakonny Majer Szlasowicz [Szlomowicz?] obyw. krasn.", "Sprzedający", "Sprzedaż browaru"),
        w(253, 1759, "Majer Szlasowicz", "Sprzedający", "Donacja z podpisem hebrajskim"),
        w(254, 1759, "Majer Szlasowicz", "Sprzedający", "Dublet karty fol. 122v"),
        w(265, 1759, "Majer Szlasowicz obyw. krasn.", "Poprzedni właściciel", "Intromisja Szamela Haymowicza"),
        w(266, 1759, "Majer Szlasowicz", "Poprzedni właściciel", "Donacja na 600 złp")
    ]),
    ("Herszek", "Łaziebnik", "", "Kraśnik (kahał)", "Starozakonny sąsiad graniczny browaru Majera Szlasowicza (1759)", [
        w(252, 1759, "starozakonny Herszek Łaziebnik M.K.", "Sąsiad graniczny", "Sprzedaż browaru Szlasowicza")
    ]),
    ("Jakub", "Wróbel", "", "Kraśnik", "Sąsiad graniczny browaru Majera Szlasowicza (1759)", [
        w(252, 1759, "uczciwy Jakub Wróbel M.K.", "Sąsiad graniczny", "Sprzedaż browaru"),
        w(253, 1759, "uczciwy Jakub Wróbel M.K.", "Sąsiad graniczny", "Donacja browaru")
    ]),
    ("Herszek", "Haymowicz", "", "Popkowice / Kraśnik", "Starozakonny arendarz popkowski kupujący browar od Majera Szlasowicza i przekazujący go Szamelowi Haymowiczowi za 600 złp (1759)", [
        w(253, 1759, "starozakonny Herszek Haymowicz arendarz Popkowski", "Nabywca", "Donacja browaru"),
        w(254, 1759, "Herszek Haymowicz", "Nabywca", "Dublet karty fol. 122v"),
        w(266, 1759, "starozakonny Herszek Haymowicz arendarz Popkowski", "Darczyńca", "Sprzedaż za 600 złp")
    ]),
    ("Adam", "Zadet", "Zadka?", "Kraśnik", "Ławnik kraśnicki obecny przy donacji browaru i intromisji Józefa Nowaczka (1759)", [
        w(253, 1759, "Sławet. Adam Zadet Ław. Kras.", "Świadek / Ławnik", "Donacja Szlasowicza"),
        w(254, 1759, "Adam Zadet", "Świadek", "Dublet karty fol. 122v"),
        w(263, 1759, "Adam Zadet Ław. Krasnic.", "Ławnik", "Intromisja Józefa Nowaczka")
    ]),
    ("Antoni", "Tokarz", "", "Kraśnik", "Dawny rajca kraśnicki przy komplanacji sióstr Bartoszek, świadek bójki Nowaka z Pałką i pozwany przez Marcina Morela (1759)", [
        w(253, 1759, "Sławet. Antoni Tokarz Rayca dawny", "Komplanator", "Komplanacja Bartoszek"),
        w(254, 1759, "Antoni Tokarz", "Komplanator", "Dublet karty fol. 122v"),
        w(263, 1759, "Testis Honestus Antonius Tokarz antoppid. Cras.", "Świadek", "Zeznanie o bójce na łące"),
        w(264, 1759, "Antoni Tokarz", "Świadek", "Dokończenie zeznania"),
        w(267, 1759, "uczciwy Antoni Tokarz", "Świadek", "Wizja szkody Nowaka"),
        w(268, 1759, "Sławet. Antoni Tokarz Dawny Rayca", "Protestowany", "Manifestacja Marcina Morela"),
        w(269, 1759, "Sławet. Antoni Tokarz dawny Rayca", "Pozwany", "Dylacja w sprawie Morela")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik kraśnicki przy komplanacji Bartoszek, intromisji Nowaczka i wizji szkody Nowaka (1759)", [
        w(253, 1759, "Antoni Pilaszkiewicz Ław. Kras.", "Komplanator", "Komplanacja Bartoszek"),
        w(254, 1759, "Antoni Pilaszkiewicz", "Komplanator", "Dublet karty fol. 122v"),
        w(263, 1759, "Antoni Pilaszkiewicz Ław. Krasnic.", "Ławnik", "Intromisja Józefa Nowaczka"),
        w(267, 1759, "Sławetny Antoni Pilaszkiewicz Ł.K.", "Deputowany ławnik", "Wizja szkody Mikołaja Nowaka")
    ]),
    ("Kazimierz", "Bartosz", "Bartoszek?", "Kraśnik", "Zmarły mieszczanin kraśnicki, ojciec czterech córek z domu Bartoszek (zm. przed 1759)", [
        w(253, 1759, "S.P. uczciwy Kazimierz Bartosz [Bartoszek?] M.K.", "Zmarły ojciec", "Komplanacja córek"),
        w(254, 1759, "Kazimierz Bartosz [Bartoszek?]", "Zmarły ojciec", "Dublet karty fol. 122v"),
        w(257, 1759, "zeszły Kazimierz Bartoszek", "Zmarły ojciec", "Sprawa Wójcika z Ryżykiem")
    ]),
    ("Marianna", "Tokarzówna", "", "Kraśnik", "Córka Wojciecha Tokarza i żona Kazimierza Bartosza, matka czterech sióstr Bartoszek (zm. przed 1759)", [
        w(253, 1759, "Tokarzówna Marianna", "Matka", "Komplanacja Bartoszek"),
        w(254, 1759, "Marianna Tokarzówna", "Matka", "Dublet karty fol. 122v"),
        w(257, 1759, "Marianna Tokarzówna", "Zmarła matka", "Potwierdzenie komplanacji")
    ]),
    ("Wojciech", "Tokarz", "", "Kraśnik", "Ojciec Marianny Tokarzówny oraz mieszczanin manifestujący przeciw Antoniemu Pyrykowi o wypasanie bydłem (1759)", [
        w(253, 1759, "uczciwy Wojciech Tokarz", "Dziadek sióstr Bartoszek", "Komplanacja Bartoszek"),
        w(272, 1759, "uczciwy Woyciech Tokarz P.K.", "Manifestujący", "Protest przeciw Pyrykowi")
    ]),
    ("Zofia", "Bartoszówna", "Ryżykowa?, Rychlikowa?", "Kraśnik", "Najstarsza z sióstr Bartoszek, żona Jakuba Ryżyka, współpozwana przez Stanisława Wójcika (1759)", [
        w(253, 1759, "Zofia najstarsza [Bartoszówna]", "Spadkobierczyni", "Komplanacja Bartoszek"),
        w(255, 1759, "starsza siostra Zofia", "Spadkobierczyni", "Dział spadkowy"),
        w(257, 1759, "Zofia [Bartoszówna]", "Pozwana", "Sprawa Wójcika z Ryżykiem")
    ]),
    ("Katarzyna", "Wójcikowa", "Bartoszówna, Wuycikowa?", "Kraśnik", "Druga z sióstr Bartoszek, żona Stanisława Wójcika, współpowódka o schedę ojcowską (1759)", [
        w(253, 1759, "Katarzyna [Bartoszówna]", "Spadkobierczyni", "Komplanacja Bartoszek"),
        w(255, 1759, "siostra Katarzyna", "Spadkobierczyni", "Dział spadkowy"),
        w(257, 1759, "żona Katarzyna [Wójcikowa]", "Powódka", "Sprawa przeciw Ryżykowi")
    ]),
    ("Barbara", "Bartoszówna", "", "Kraśnik", "Trzecia, zmarła siostra z domu Bartoszek (zm. przed 1759)", [
        w(253, 1759, "Barbara [Bartoszówna]", "Zmarła siostra", "Komplanacja Bartoszek"),
        w(255, 1759, "Barbara średnia zmarła", "Zmarła siostra", "Dział spadkowy"),
        w(257, 1759, "Barbara [Bartoszówna]", "Zmarła siostra", "Potwierdzenie komplanacji")
    ]),
    ("Łucja", "Bartoszówna", "", "Kraśnik", "Czwarta, najmłodsza z sióstr Bartoszek, współpowódka ze szwagrem Stanisławem Wójcikiem (1759)", [
        w(253, 1759, "Łucja [Bartoszówna]", "Spadkobierczyni", "Komplanacja Bartoszek"),
        w(255, 1759, "Łucya", "Spadkobierczyni", "Dział spadkowy"),
        w(257, 1759, "siostra Łucya", "Powódka", "Sprawa przeciw Ryżykowi")
    ]),
    ("Jakub", "Ryżyk", "Rychlik?", "Kraśnik", "Mąż Zofii Bartoszówny pozwany przez Stanisława Wójcika o ćwierć pola i spaloną chałupę (1759)", [
        w(255, 1759, "uczciwy Jakub Ryżyk [Rychlik?] M.K.", "Pozwany / Szwagier", "Dział i areszt"),
        w(257, 1759, "uczciwy Jakub Ryżyk [Rychlik?]", "Pozwany", "Sprawa Wójcika"),
        w(258, 1759, "Jakub Ryżyk [Rychlik?]", "Pozwany", "Dekret podziału zbioru")
    ]),
    ("Stanisław", "Wójcik", "Wuycik?", "Kraśnik", "Mąż Katarzyny Bartoszówny pozywający Jakuba Ryżyka o schedę po Kazimierzu Bartoszku (1759)", [
        w(255, 1759, "uczciwy Stanisław Wójcik [Wuycik?]", "Aresztujący", "Areszt na żyto i łąki"),
        w(257, 1759, "uczciwy Stanisław Wójcik [Wuycik?] P.K.", "Powód", "Sprawa o ćwierć pola"),
        w(258, 1759, "Stanisław Wójcik [Wuycik?]", "Powód", "Dekret z 16 VII 1759")
    ]),
    ("Anna", "Kranowa", "Kranowska?", "Kraśnik", "Wdowa prezentująca obdukcję po pobiciu na moście podczas niedzielnego nabożeństwa (1759)", [
        w(256, 1759, "uczciwa Anna Kranowa [Kranowska?] wdowa M.K.", "Poszkodowana", "Obdukcja z 16 VII 1759")
    ]),
    ("Stanisław", "Bryszkiewicz", "Breskowicz?", "Kraśnik", "Sławetny oskarżony o pobicie wdowy Anny Kranowej na moście (1759)", [
        w(256, 1759, "Sławet. Stanisław Bresskowicz [Bryszkiewicz?] P.K.", "Oskarżony", "Obdukcja Anny Kranowej")
    ]),
    ("Mikołaj", "Biegaj", "Biegay", "Kraśnik", "Dawny rajca kraśnicki potwierdzający komplanację sióstr Bartoszek (1759)", [
        w(257, 1759, "Sławet. Mikołaj Biegay Dawny Rayca", "Komplanator", "Zeznanie z 16 VII 1759")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Burmistrz kraśnicki potwierdzający komplanację sióstr Bartoszek (1759)", [
        w(257, 1759, "Antoni Petrykowski Burmis. Krasnic.", "Komplanator", "Zeznanie z 16 VII 1759")
    ]),
    ("Łukasz", "Krzeszowski", "Kreszowski?, Kresiowski?", "Kraśnik", "Burmistrz kraśnicki pozywający Agnieszkę Posuniakównę o otrucie żony, protestowany przez Nowaka i obecny przy libertacji (1759)", [
        w(258, 1759, "Sławet. Łukasz Krzeszowski Burmis. Krasnic.", "Powód", "Sprawa o próbę otrucia"),
        w(259, 1759, "Łukasz Krzeszowski", "Powód", "Dylacja z 16 VII 1759"),
        w(269, 1759, "Łukasz Krzeszowski Bur. Krasn.", "Protestowany", "Manifestacja Mikołaja Nowaka"),
        w(270, 1759, "Sławet. Łukasz Krzeszowski Bur. Krasn.", "Protestowany", "Dokończenie manifestacji Nowaka"),
        w(273, 1759, "Łukasz Krzeszowski Burm.", "Burmistrz", "Libertacja Piurkowskiego")
    ]),
    ("Adam", "Posuniak", "", "Kraśnik", "Ojciec Agnieszki Posuniakówny oskarżonej o wsypanie trucizny żonie burmistrza (1759)", [
        w(258, 1759, "uczciwy Adam [Posuniak]", "Ojciec oskarżonej", "Sprawa o otrucie"),
        w(259, 1759, "Adam [Posuniak]", "Ojciec oskarżonej", "Dylacja z 16 VII 1759"),
        w(260, 1759, "Adam Posuniak", "Ojciec oskarżonej", "Rękojmia Młynarskiego")
    ]),
    ("Agnieszka", "Posuniakówna", "", "Kraśnik", "Córka Adama Posuniaka oskarżona o wsypanie trucizny do potrawy żony burmistrza Krzeszowskiego (1759)", [
        w(258, 1759, "Adama curka na Imię Agnieszka [Posuniakówna]", "Oskarżona", "Sprawa o otrucie z 16 VII 1759"),
        w(259, 1759, "Adama curka", "Skazana na areszt", "Dylacja z 16 VII 1759"),
        w(260, 1759, "Adama Posuniaka curka", "Objęta rękojmią", "Poręczenie Kazimierza Młynarskiego")
    ]),
    ("Mateuszowa", "Kramarka", "Kramarzowa?", "Kraśnik", "Wdowa po Mateuszu Kramarzu protestowana przez burmistrza Grzegorza Pilaszkiewicza o szkalowanie po gospodach (1759)", [
        w(259, 1759, "Mateuszowi Kramarzowi wdowa [Mateuszowa Kramarka]", "Protestowana", "Manifestacja z 16 VII 1759")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Pierwszy cechmistrz szewski ręczący za córką Adama Posuniaka oraz w wzajemnej obdukcji z Szymonem Nowackim (1759)", [
        w(260, 1759, "Sławetny Kazimierz Młynarski Cechmistrz pierwszy (+)", "Ręczyciel", "Rękojmia za Agnieszką Posuniakówną"),
        w(274, 1759, "uczciwy Kazimierz Młynarski Pierwszy Cech.", "Oskarżony / Poszkodowany", "Wzajemne obdukcje z Nowackim"),
        w(275, 1759, "Kazimierz Młynarski", "Poszkodowany", "Dokończenie obdukcji")
    ]),
    ("Wojciech", "Pałka", "Petka?, Pełka?", "Kraśnik", "Przedmieszczanin w gwałtownym sporze i bójce na łące z Mikołajem Nowakiem (1759)", [
        w(261, 1759, "uczciwy Woyciech Pałka P.K.", "Manifestujący", "Protest z 18 VII 1759"),
        w(262, 1759, "uczciwy Woyciech Pałka P.K.", "Oskarżony", "Obdukcja Mikołaja Nowaka"),
        w(263, 1759, "Honestus Adalbertus Pałka antoppid. Cras.", "Pozwany", "Interrogatoria z 20 VII 1759"),
        w(264, 1759, "uczciwy Woyciech Pałka P.K.", "Pozwany", "Zeznania świadków bójki"),
        w(265, 1759, "Woyciech Pałka", "Pozwany", "Dylacja na wizję"),
        w(267, 1759, "uczciwy Woyciech Pałka M.K.", "Winny szkody", "Wizja szkody na 10 zł"),
        w(269, 1759, "Woyciech Pałka", "Protestowany", "Manifestacja Mikołaja Nowaka")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik", "Stary gospodarz przedmiejski w sporze o pobicie i szkodę w sianie z Pałkami oraz w zatargu z burmistrzem Krzeszowskim (1759)", [
        w(261, 1759, "uczciwy Mikołaj Nowak P.K.", "Protestowany", "Manifestacja Wojciecha Pałki"),
        w(262, 1759, "uczciwy Mikołaj Nowak P.K.", "Poszkodowany", "Obdukcja z 19 VII 1759"),
        w(263, 1759, "Honestus Nicolaus Nowaczek [Nowak]", "Powód", "Interrogatoria z 20 VII 1759"),
        w(264, 1759, "uczciwy Mikołaj Nowak P.K.", "Powód", "Zeznania świadków"),
        w(265, 1759, "Mikołaj Nowak", "Powód", "Dylacja na wizję"),
        w(267, 1759, "uczciwy Mikołaj Nowak P.K.", "Powód", "Wizja szkody w sianie"),
        w(269, 1759, "uczciwy Mikołaj Nowak P.K. stary gospodarz", "Manifestujący", "Manifestacje z 1 VIII 1759"),
        w(270, 1759, "Mikołaj Nowak", "Manifestujący", "Protest przeciw Krzeszowskiemu")
    ]),
    ("Józef", "Nowaczyk", "Nowaczek?", "Kraśnik", "Przedmieszczanin nabywający ćwierć pola Ćwiekowską od Jana i Wojciecha Ćwieków (1759)", [
        w(261, 1759, "uczciwy Józef Nowaczyk [Nowaczek?]", "Manifestujący", "Protest przeciw Ćwiekom"),
        w(262, 1759, "Józef Nowaczyk [Nowaczek?]", "Manifestujący / Aresztujący", "Spór o kwaterę Ćwiekowską"),
        w(263, 1759, "uczciwy Józef Nowaczek [Nowaczyk?] P.K.", "Nabywca", "Intromisja z 20 VII 1759")
    ]),
    ("Jan", "Ćwiek", "", "Kraśnik", "Ojciec Wojciecha Ćwieka sprzedający ćwierć pola Ćwiekowską Józefowi Nowaczykowi (1759)", [
        w(261, 1759, "uczciwy Jan Ćwiek", "Protestowany", "Manifestacja Nowaczyka"),
        w(262, 1759, "Jan Ćwiek", "Protestowany", "Dokończenie manifestacji"),
        w(263, 1759, "uczciwy Jan Ćwiek", "Sprzedający", "Intromisja na ćwierć Ćwiekowską")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Syn Jana Ćwieka współsprzedający ćwierć pola Ćwiekowską Józefowi Nowaczykowi (1759)", [
        w(261, 1759, "Woyciech [Ćwiek]", "Protestowany", "Manifestacja Nowaczyka"),
        w(262, 1759, "Woyciech Ćwiek", "Protestowany", "Dokończenie manifestacji"),
        w(263, 1759, "Woyciech Ćwiek syn", "Sprzedający", "Intromisja na ćwierć Ćwiekowską")
    ]),
    ("Franciszek", "Baraniewicz", "Jurandkiewicz?", "Kraśnik", "Ławnik kraśnicki obecny przy intromisji Józefa Nowaczka na ćwierć Ćwiekowską (1759)", [
        w(263, 1759, "Fran. Baraniewicz [Jurandkiewicz?] Ław. Krasnic.", "Ławnik", "Intromisja z 20 VII 1759")
    ]),
    ("Szymon", "Krzeszowski", "Kreszowski?", "Kraśnik", "Ławnik kraśnicki obecny przy intromisji Nowaczka oraz libertacji Sebastiana Piurkowskiego (1759)", [
        w(263, 1759, "Szymon Krzeszowski Ław. Krasnic.", "Ławnik", "Intromisja Nowaczka"),
        w(273, 1759, "Sławet. Szymon Krzeszowski L.K.", "Ławnik", "Libertacja Piurkowskiego")
    ]),
    ("Wojciech", "Wiatrek", "Wiatr?", "Kraśnik", "Drugi świadek potwierdzający zeznanie Antoniego Tokarza w sprawie Nowaka i Pałki (1759)", [
        w(264, 1759, "Testis Secundus Woyciech Wiatrek [Wiatr?] P.K.", "Świadek", "Zeznanie z 20 VII 1759")
    ]),
    ("Matyasz", "Kępa", "", "Kraśnik", "Świadek ze strony Wojciecha Pałki zeznający o bójce na kosy z Mikołajem Nowakiem (1759)", [
        w(264, 1759, "Testis Matyasz Kępa P.K.", "Świadek", "Zeznanie z 20 VII 1759")
    ]),
    ("Matyasz", "Kawka", "", "Kraśnik", "Mieszczanin nakładający areszt na skoszoną trawę przeciw Szymonowi Pcionkowi alias Moszkalikowi (1759)", [
        w(265, 1759, "Matyasz Kawka", "Aresztujący", "Areszt z 20 VII 1759")
    ]),
    ("Szymon", "Pcionek", "Moszkalik?", "Kraśnik", "Mieszczanin (alias Moszkalik) oskarżony o wykoszenie trawy na sznurze bez wiedzy Matyasza Kawki (1759)", [
        w(265, 1759, "uczciwy Szymon Pcionek alias Moszkalik", "Aresztowany", "Areszt z 20 VII 1759")
    ]),
    ("Szamel", "Haymowicz", "Szamuel?", "Zakrzówek / Kraśnik", "Starozakonny obywatel zakrzewski wprowadzony w posiadanie browaru po Majerze Szlasowiczu i Herszku Haymowiczu za 600 złp (1759)", [
        w(265, 1759, "starozakonny Szamel [Szamuel?] Haymowicz obywatel zakrzewski", "Nabywca", "Intromisja z 24 VII 1759"),
        w(266, 1759, "kupiec Szamel Haymowicz", "Nabywca", "Donacja za 600 złp")
    ]),
    ("Andrzej", "Surowiak", "", "Kraśnik", "Woźny sądowy (ministerialis) składający relację o doręczeniu pozwu Zamku Zamojskiego kahałom (1759)", [
        w(266, 1759, "Providus Andreas Surowiak Ministerialis", "Woźny sądowy", "Relacja z 26 VII 1759")
    ]),
    ("Jan Jakub", "Zamoyski", "", "Zamość / Lublin", "Starosta lubelski i rostocki wymieniony w intytulacji pozwu Sądu Komisarskiego Zamku Zamojskiego (1759)", [
        w(266, 1759, "Joannes Jacobus de Zamość Zamoyski Lublin., Rostoc. Capitaneus", "Starosta / Wystawca pozwu", "Pozew dla kahałów z 26 VII 1759")
    ]),
    ("Aleksander", "Trembiński", "", "Zamość", "Kanonik lwowski i dziekan infułat zamojski w intytulacji pozwu Zamku Zamojskiego (1759)", [
        w(266, 1759, "Alexander Trembiński Canonicus Leopoliensis Decanus Infulatus Zamoscensis", "Infułat / Sędzia", "Pozew Zamku Zamojskiego")
    ]),
    ("Franciszek Grzymała", "Dzierżanowski", "", "Zamość", "Łowczy inflancki, burgrabia i sędzia Najwyższego Trybunału Zamojskiego w pozwie dla kahałów (1759)", [
        w(266, 1759, "Franciscus Grzymała Dzierżanowski Venator Livonensis Burgrabius et Judex", "Burgrabia i sędzia", "Pozew Zamku Zamojskiego")
    ]),
    ("Matyasz", "Łapka", "Łapko?", "Kraśnik", "Świadek obecny przy wizji szkody Mikołaja Nowaka w sianie (1759)", [
        w(267, 1759, "uczciwy Matyasz Łapka", "Świadek", "Wizja szkody Nowaka")
    ]),
    ("Marcin", "Ptak", "", "Kraśnik", "Świadek obecny przy wizji szkody Mikołaja Nowaka w sianie (1759)", [
        w(267, 1759, "uczciwy Marcin Ptak", "Świadek", "Wizja szkody Nowaka")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Deputat kraśnicki manifestujący i procesujący się z Antonim Tokarzem o znieważenie na sesji bractwa (1759)", [
        w(267, 1759, "Sławet. Marcin Morel Deput. Krasnicki", "Manifestujący", "Manifestacja z 30 VII 1759"),
        w(268, 1759, "Famatus Martinus Morel", "Powód", "Interrogatoria z 1 VIII 1759"),
        w(269, 1759, "Sławet. Marcin Morel Deput. Krasn.", "Powód", "Dylacja z 1 VIII 1759")
    ]),
    ("Dominik", "Frankiewicz", "", "Kraśnik", "Organista kraśnicki (Organarius Crasn.) zeznający w sprawie Marcina Morela przeciw Antoniemu Tokarzowi (1759)", [
        w(268, 1759, "Dominus Dominicus Frankiewicz Organarius Crasn.", "Świadek / Organista", "Zeznanie z 1 VIII 1759"),
        w(269, 1759, "Dominik Frankiewicz", "Świadek", "Dokończenie zeznania")
    ]),
    ("Szymon", "Marszałkowski", "", "Kraśnik", "Zmarły wójt wspomniany w sporze Marcina Morela z Antonim Tokarzem (1759)", [
        w(268, 1759, "Sławetny [Szymon] Marszałkowski", "Wspomniany zmarły", "Manifestacja Morela"),
        w(269, 1759, "Sławet. Szymon Marszałkowski", "Wspomniany zmarły", "Sprawa Morela z Tokarzem")
    ]),
    ("Antoni", "Pałka", "", "Kraśnik", "Mieszczanin protestowany przez Mikołaja Nowaka o niestawienie się do sądu (1759)", [
        w(269, 1759, "uczciwy Antoni Pałka", "Protestowany", "Manifestacja Mikołaja Nowaka")
    ]),
    ("Łukasz", "Pałka", "", "Kraśnik", "Mieszczanin protestowany wraz z Antonim i Wojciechem Pałkami przez Mikołaja Nowaka (1759)", [
        w(269, 1759, "uczciwy Łukasz Pałka", "Protestowany", "Manifestacja Mikołaja Nowaka")
    ]),
    ("Piotr", "Tokarczyk", "", "Kraśnik", "Przedmieszczanin manifestujący przeciw młynarzowi Jakubowi Bieteckiemu i jego żonie o pobicie na grobli (1759)", [
        w(270, 1759, "uczciwy Piotr Tokarczyk P.K.", "Manifestujący", "Manifestacja z 2 VIII 1759")
    ]),
    ("Jakub", "Bietecki", "", "Kraśnik", "Młynarz grobelny oskarżony z żoną przez Piotra Tokarczyka o pobicie na grobli (1759)", [
        w(270, 1759, "uczciwy Jakub Bietecki młynarz grobelny", "Protestowany", "Manifestacja Piotra Tokarczyka")
    ]),
    ("Józef", "Skórzyński", "Skurzyński?", "Kraśnik", "Służący manifestujący przeciw Mikołajowi [Kępie?] o osadzenie w więzieniu oraz przeciw teściowej o sukcesję po żonie (1759)", [
        w(271, 1759, "Józef Skórzyński [Skurzyński?] służący", "Manifestujący", "Dwie manifestacje z 2 i 6 VIII 1759")
    ]),
    ("Mikołaj", "[Kępa]", "Kępa?, Hawryło?", "Kraśnik", "Mieszczanin protestowany przez służącego Józefa Skórzyńskiego za osadzenie w więzieniu (1759)", [
        w(271, 1759, "uczciwy Mikołaj [Kępa?] mieszcz. krasn.", "Protestowany", "Manifestacja z 2 VIII 1759")
    ]),
    ("Jadwiga", "[Teściowa Skórzyńskiego]", "Jadwiga?", "Kraśnik", "Matka żony Józefa Skórzyńskiego odmawiająca mu wydania sukcesji po córce (1759)", [
        w(271, 1759, "uczciwa Jadwiga [?] żony manifestanta matka", "Protestowana", "Manifestacja z 6 VIII 1759")
    ]),
    ("Antoni", "Pyryk", "Pyrek?, Pyrych?", "Kraśnik", "Przedmieszczanin protestowany przez Wojciecha Tokarza o wypasanie bydłem i wypuszczenie go z chlewa (1759)", [
        w(272, 1759, "uczciwy Antoni Pyryk [Pyrek?] P.K.", "Protestowany", "Manifestacja z 6 VIII 1759")
    ]),
    ("Andrzej", "Łypka", "Lypka?", "Kraśnik", "Przedmieszczanin manifestujący przeciw Wojciechowi Curce i Józefowi Zdybkowskiemu o pobicie w gospodzie (1759)", [
        w(272, 1759, "uczciwy Andrzej Łypka [Lypka?] P.K.", "Manifestujący", "Manifestacja z 6 VIII 1759"),
        w(273, 1759, "Andrzej Łypka [Lypka?]", "Manifestujący / Mąż", "Dokończenie protestu")
    ]),
    ("Wojciech", "Curka", "Córka?", "Kraśnik", "Przedmieszczanin protestowany przez Andrzeja Łypkę oraz manifestujący przeciw żonie Łypki o obelgę w sądzie (1759)", [
        w(272, 1759, "uczciwy Woyciech Curka [Córka?] P.K.", "Protestowany", "Manifestacja Andrzeja Łypki"),
        w(273, 1759, "uczciwy Woyciech Curka [Córka?] P.K.", "Manifestujący", "Manifestacja z 6 VIII 1759")
    ]),
    ("Józef", "Zdybkowski", "Zdybłowski?", "Kraśnik", "Przedmieszczanin protestowany wraz z Wojciechem Curką przez Andrzeja Łypkę o pobicie w gospodzie (1759)", [
        w(272, 1759, "Józef [?] Zdybkowski [Zdybłowski?] P.K.", "Protestowany", "Manifestacja Andrzeja Łypki")
    ]),
    ("Sebastian", "Piurkowski", "Piórkowski?", "Kraśnik", "Nowy osadnik budujący się w Kraśniku otrzymujący 6-niedzielną libertację od narzutów i szarwarku (1759)", [
        w(273, 1759, "uczciwy Sebastian Piurkowski [Piórkowski?] P.K.", "Libertowany", "Libertacja na 6 niedziel")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt i pisarz kraśnicki obecny przy libertacji Sebastiana Piurkowskiego (1759)", [
        w(273, 1759, "Zacnie Sławet. Michał Ignacy Krzywicki Woyt y Pisarz", "Wójt i pisarz", "Libertacja Piurkowskiego")
    ]),
    ("Jan", "Okoń", "", "Kraśnik", "Sądowy wspomniany w kłótni Szymona Nowackiego z Kazimierzem Młynarskim (1759)", [
        w(275, 1759, "Jan Okoń", "Wspomniany", "Obdukcja Kazimierza Młynarskiego")
    ]),
    ("Matyasz", "Ptaszczyk", "", "Stróża", "Poddany ze wsi Stróża pozywający mieszczanina kraśnickiego Pawła Strugę o pobicie w gospodzie (1759)", [
        w(275, 1759, "Laboriosus Mathias Ptaszczyk ex Villa Stróża", "Powód", "Interrogatoria z 27 VIII 1759")
    ]),
    ("Paweł", "Struga", "", "Kraśnik", "Mieszczanin kraśnicki pozwany przez Matyasza Ptaszczyka ze Stróży o pobicie w gospodzie (1759)", [
        w(275, 1759, "Honestus Paulus Struga Civ. Cras.", "Pozwany", "Interrogatoria z 27 VIII 1759")
    ]),
    ("Matyasz", "Pirik", "Pyrik?", "Stróża", "Poddany ze wsi Stróża zeznający jako świadek o bójce między żoną Pawła Strugi a Ptaszczykami (1759)", [
        w(275, 1759, "Testis Laboriosus Mathaeus Pirik [Pyrik?] ex villa Stróża", "Świadek", "Zeznanie z 27 VIII 1759")
    ]),
    ("Jędrzej", "Ptaszczyk", "", "Stróża", "Krewny Matyasza Ptaszczyka wspomniany w zeznaniu o bójce w gospodzie (1759)", [
        w(275, 1759, "Jędrzey [Ptaszczyk]", "Uczestnik zajścia", "Zeznanie Matyasza Pirika")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part11.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part11.json ({len(gen_data)} profili) i CSV.")
