import csv
import json

with open("gen_data_j24_part5.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1757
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

def w(skan, rok, zapis, rola, ctx):
    return {"skan": skan, "rok": str(rok), "zapis_oryginalny": zapis, "rola": rola, "kwota_ctx": ctx}

entries = [
    ("Marcin", "Budzyński", "", "Kraśnik (okolice)", "Pracowity powód w inkwizycji przeciw Tomaszowi Kawce (1756)", [
        w(126, 1756, "Laboriosus Martinus Budzyński", "Powód", "Inkwizycja przeciw Tomaszowi Kawce (15 złp / 5 złp)")
    ]),
    ("Tomasz", "Kawka", "", "Kraśnik", "Syn Mikołaja Kawki pozwany przez Marcina Budzyńskiego (1756)", [
        w(126, 1756, "Thomas Kawka filius Nicolai", "Pozwany", "Sprawa z Budzyńskim")
    ]),
    ("Mikołaj", "Kawka", "", "Kraśnik", "Ojciec Tomasza Kawki oraz świadek w sprawie Jana Lubartowskiego o wieprza (1756–1757)", [
        w(126, 1756, "Nicolaus [Kawka]", "Ojciec pozwanego", "Inkwizycja Budzyńskiego"),
        w(132, 1757, "Honestus Mikołay Kawka", "Świadek", "Sprzedaż wieprza dla Chrzanowskiej (9–10 złp)")
    ]),
    ("Marcin", "Koza", "", "Kraśnik", "Uczciwy świadek w sprawie Marcina Budzyńskiego przeciw Tomaszowi Kawce (1756)", [
        w(126, 1756, "1mus Testis Honestus Marcin Koza", "Świadek", "Liczenie 15 złp")
    ]),
    ("Wawrzyniec", "Tokarczyk", "", "Kraśnik", "Świadek w sprawie Marcina Budzyńskiego przeciw Tomaszowi Kawce (1756)", [
        w(126, 1756, "2dus Testis Laurentius Tokarczyk", "Świadek", "Odrachowanie 5 złp")
    ]),
    ("Tomasz", "Forman", "", "Kraśnik", "Świadek zeznający o lamencie Marcina Budzyńskiego (1756)", [
        w(126, 1756, "3tius Testis Tomasz Forman", "Świadek", "Lament przed izbą")
    ]),
    ("Teresa", "Słomkowska", "", "Kraśnik", "Wdowa po Kazimierzu Słomkowskim w sporze testamentowym z Antonim Petrykowskim (1757)", [
        w(127, 1757, "uciwa Teresa Słomkowska", "Manifestująca", "Spór o niwkę (50 złp / 40 złp)"),
        w(128, 1757, "Teresa Słomkowska", "Manifestująca / Pozwana", "Remanifestacja Petrykowskiego"),
        w(129, 1757, "Teresa Słomkowska", "Pozwana", "Dokończenie remanifestacji"),
        w(130, 1757, "Teresa Słomkowska", "Pozwana", "Manifestacja Marowicza o testament")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik i opiekun Teresy Słomkowskiej z testamentu Kazimierza Słomkowskiego (1757)", [
        w(127, 1757, "Sławet. Antoni Pilaszkiewicz Ław. Kras. opiekun", "Ławnik / Opiekun", "Manifestacja Teresy Słomkowskiej"),
        w(128, 1757, "Antoni Pilaszkiewicz Ław. Kras.", "Ławnik / Opiekun", "Remanifestacja Petrykowskiego"),
        w(129, 1757, "Antoni Pilaszkiewicz", "Opiekun / Pozwany", "Dokończenie remanifestacji"),
        w(130, 1757, "Sław. Antoni Pilaszkiewicz Ław. Kras.", "Ławnik / Pozwany", "Manifestacja Jędrzeja Marowicza")
    ]),
    ("Kazimierz", "Słomkowski", "", "Kraśnik", "Zmarły mąż Teresy Słomkowskiej, syn Pawła Słomkowskiego (1757)", [
        w(127, 1757, "Niegdy Zmarły Kazimierz Słomkowski", "Zmarły mąż", "Testament i zapis opieki"),
        w(128, 1757, "niegdy zmarły Kazimierz Słomkowski", "Zmarły mąż", "Spór o spadek")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Zmarły testator, ojciec Kazimierza Słomkowskiego (1757)", [
        w(127, 1757, "niegdy zmarły Paweł Słomkowski", "Zmarły testator", "Spłata 50 złp z niwki"),
        w(128, 1757, "niegdy zmarły Paweł Słomkowski", "Zmarły testator", "Testament"),
        w(130, 1757, "niegdy zmarły Paweł Słomkowski", "Zmarły testator", "Spór o odpis testamentu")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Sławetny w sporze spadkowym z Teresą Słomkowską i Antonim Pilaszkiewiczem (1757)", [
        w(127, 1757, "Sław. Antoni Petrykowski", "Pozwany", "Spór o niwkę (5 złp, 40 złp)"),
        w(128, 1757, "Sław. Antoni Petrykowski", "Remanifestujący", "Testament Pawła Słomkowskiego"),
        w(129, 1757, "Antoni Petrykowski", "Remanifestujący", "Rozliczenie 20 złp 18 gr na pogrzeb matki")
    ]),
    ("Jędrzej", "Petrykowski", "", "Kraśnik", "Zmarły pierwszy mąż siostry Kazimierza Słomkowskiego (1757)", [
        w(127, 1757, "Jędrzey Petrykowski [primo voto]", "Zmarły mąż", "Testament Słomkowskiego")
    ]),
    ("Marcin", "Skowroński", "Makowski?, Markowski?, Skorowicz?", "Kraśnik", "Zmarły drugi mąż siostry Kazimierza Słomkowskiego (1757)", [
        w(127, 1757, "Marcin Skowroński [lub Skorowicz?]", "Zmarły mąż", "Spłata 20 złp")
    ]),
    ("Jędrzej", "Marowicz", "", "Kraśnik", "Brat przyrodni Antoniego Petrykowskiego w sporze o testament Pawła Słomkowskiego (1757)", [
        w(128, 1757, "uciwy Jędrzey Marowicz Brat przyrodni", "Remanifestujący", "Spór o testament Słomkowskiego"),
        w(130, 1757, "uciwy Jędrzey Marowicz", "Manifestujący", "Oskarżenie Pilaszkiewicza o dopiski")
    ]),
    ("Marcin", "Marowicz", "", "Kraśnik", "Krewny pobierający 20 złp w rozliczeniu spadkowym Słomkowskich (1757)", [
        w(129, 1757, "Marcin Marowicz", "Spadkobierca", "Odbiór 20 złp")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Ławnik kraśnicki, opiekun po wójcie Szymonie Marszałkowskim w sporze z Łukaszem Krzeszowskim (1757)", [
        w(129, 1757, "Sławet. Jan Szubartowski Ław. Kras.", "Ławnik / Opiekun", "Areszt niwki i sprawa sznura"),
        w(130, 1757, "Sławet. Jan Szubartowski", "Pozwany", "Spór o sznur u Panka"),
        w(139, 1757, "Famatus Joannes Szubartowski", "Mąż pozwanej", "Inkwizycja Bryszkiewicza")
    ]),
    ("Łukasz", "Krzeszowski", "", "Kraśnik", "Burmistrz kraśnicki manifestujący przeciw Janowi Szubartowskiemu o kupno sznura i świadek intromisji (1757–1759)", [
        w(129, 1757, "Sławet. Łukasz Krzeszowski Bur. Kras.", "Burmistrz / Manifestujący", "Sprawa sznura po Marszałkowskim"),
        w(130, 1757, "Łukasz Krzeszowski", "Manifestujący", "Sprawa sznura u Panka"),
        w(146, 1758, "Sławet. Łukasz Krzeszowski B. Kraś.", "Burmistrz / Świadek", "Donacja Starobrata"),
        w(149, 1759, "Łukasz Krzeszowski", "Świadek", "Intromisja Herszka")
    ]),
    ("Szymon", "Marszałkowski", "", "Kraśnik", "Zmarły wójt kraśnicki (1757) oraz powód przeciw Antoniemu Okoniowi (1757)", [
        w(129, 1757, "śp. Szymon Marszałkowski Woyt Kras. dawny", "Zmarły wójt", "Opieka Jana Szubartowskiego"),
        w(130, 1757, "Sław. Szymon Marszałkowski Woyt Kras.", "Zmarły wójt", "Sprawa sznura"),
        w(138, 1757, "Famatus Simon Marszałkowski", "Powód", "Inkwizycja przeciw Antoniemu Okoniowi")
    ]),
    ("Antoni", "Panek", "Pączek?", "Kraśnik (przedmieście)", "Przedmieszczanin kraśnicki wymieniony w sporze o sznur na pogrzeb i koło młyńskie (1757)", [
        w(129, 1757, "uciwy Antoni Panek [Pączek?] Przed. Kras.", "Wspomniany", "Pierwszy sznur na pogrzeb"),
        w(130, 1757, "uciwy Antoni Panek [Pączek?]", "Wspomniany", "Spór o sznur"),
        w(135, 1757, "Antoni Panek", "Pozwany", "Świadectwo Lubartowskiego o młynie")
    ]),
    ("Antoni", "Tokarczyk", "", "Kraśnik", "Sławetny zaprzeczający kupnu sznura w sprawie Szubartowskiego z Krzeszowskim (1757)", [
        w(130, 1757, "Sław. Antoni Tokarczyk", "Świadek / Uczestnik", "Spór o sznur")
    ]),
    ("Maciej", "Leśniowski", "", "Kraśnik", "Powód w inkwizycji przeciw Tomaszowi Mazurowi o zaginione pieniądze Katarzyny Leśniowskiej (1757)", [
        w(131, 1757, "Mathias Leśniowski", "Powód", "Inkwizycja z 28 I 1757")
    ]),
    ("Tomasz", "Mazur", "", "Kraśnik", "Pracowity oskarżony przez Macieja Leśniowskiego o zabranie 3 złp 15 gr z chustki (1757)", [
        w(131, 1757, "Laboriosus Thomas Mazur", "Pozwany", "Zaginione 3 złp 15 gr"),
        w(132, 1757, "Tomasz Mazur", "Pozwany", "Zeznanie Marianny Frankiewiczówny")
    ]),
    ("Jadwiga", "Bąkówna", "Baciowna?", "Kraśnik", "Świadek w inkwizycji Macieja Leśniowskiego przeciw Tomaszowi Mazurowi (1757)", [
        w(131, 1757, "Jadwiga Bąkówna [lub Baciowna?]", "Świadek", "Zaginione pieniądze z chustki")
    ]),
    ("Katarzyna", "Leśniowska", "Leśniowszczanka", "Kraśnik", "Panna poszkodowana utratą 3 złp 15 gr oraz w sprawie przeciw Samuelowi Kosteckiemu (1757)", [
        w(131, 1757, "Katarzyna Leśniowszczanka", "Poszkodowana", "Zaginione 3 złp 15 gr"),
        w(132, 1757, "Katarzyna Leśniowszczanka", "Poszkodowana", "Zeznanie Frankiewiczówny"),
        w(135, 1757, "panna Katarzyna Leśniowszczanka", "Poszkodowana", "Inkwizycja Frugi vs Samuel Kostecki")
    ]),
    ("Marianna", "Frankiewiczówna", "", "Kraśnik", "Świadek w inkwizycji Macieja Leśniowskiego przeciw Tomaszowi Mazurowi (1757)", [
        w(131, 1757, "Marianna Frankiewiczówna", "Świadek", "Inkwizycja z 28 I 1757"),
        w(132, 1757, "Marianna Frankiewiczówna", "Świadek", "Dokończenie zeznania")
    ]),
    ("Jan", "Lubartowski", "", "Kraśnik", "Sławetny powód w sprawie wieprza za 10 złp i koła młyna miejskiego (1757)", [
        w(132, 1757, "Famatus Joannes Lubartowski", "Powód", "Sprawa wieprza (10 złp)"),
        w(135, 1757, "Sław. Jan Lubartowski", "Składający świadectwo", "Sprawa o koło młyna miejskiego")
    ]),
    ("[NN]", "Chrzanowska", "", "Kraśnik", "Wdowa otrzymująca zapłatę w sprawie wieprza Jana Lubartowskiego (1757)", [
        w(132, 1757, "Sław. Chrzanowska wdowa", "Odbierająca zapłatę", "Zeznanie Mikołaja Kawki")
    ]),
    ("Bartłomiej", "Kilianek", "", "Kraśnik", "Powód w inkwizycji przeciw Jędrzejowi Jasionowi i Wojciechowi Ćwiekowi oraz pozwany o łąki (1757–1758)", [
        w(132, 1757, "Bartholomaeus Kilianek", "Powód", "Inkwizycja z 4 II 1757"),
        w(133, 1757, "Bartłomiey Kilianek", "Powód", "Zeznania świadków pobicia"),
        w(142, 1758, "Bartłomiej Kilianek", "Pozwany", "Sprawa o szkody w łąkach")
    ]),
    ("Jędrzej", "Jasion", "Jesion?", "Kraśnik", "Pozwany wraz z Wojciechem Ćwiekiem o pobicie Bartłomieja Kilianka (1757)", [
        w(132, 1757, "Andreas Jesion", "Pozwany", "Inkwizycja z 4 II 1757"),
        w(133, 1757, "Jędrzey Jasion", "Pozwany", "Zeznanie Piotra Kilianka")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Pozwany o pobicie Kilianka, oskarżony o dokumenty w stodole, powód o owies i pobity przez Pełków (1757–1759)", [
        w(132, 1757, "Adalbertus Ćwiek", "Pozwany", "Inkwizycja z 4 II 1757"),
        w(143, 1758, "Woyciech Ćwiek", "Pozwany / Powód", "Sprawa papierów i szkód w życie"),
        w(144, 1758, "Woyciech Ćwiek", "Powód / Pozwany", "5 snopów owsa; sprawa Pyszki"),
        w(150, 1759, "uciwy Woyciech Ćwiek", "Poszkodowany", "Obdukcja pobicia przez Pełków")
    ]),
    ("Bartłomiej", "Leś", "Lesz?", "Kraśnik", "Świadek w inkwizycji Bartłomieja Kilianka (1757)", [
        w(132, 1757, "Testis Bartłomiey Leś [lub Lesz?]", "Świadek", "Inkwizycja z 4 II 1757"),
        w(133, 1757, "Bartłomiey Leś [Lesz?]", "Świadek", "Dokończenie zeznania")
    ]),
    ("Mateusz", "Leż", "Łeż?", "Kraśnik", "Uczciwy świadek w inkwizycji Bartłomieja Kilianka (1757)", [
        w(133, 1757, "2dus Testis Honestus Mateusz Leż [lub Łeż?]", "Świadek", "Inkwizycja z 4 II 1757")
    ]),
    ("Piotr", "Kilianek", "", "Kraśnik", "Brat Bartłomieja Kilianka zeznający jako świadek o pobiciu brata przez Jasiona (1757)", [
        w(133, 1757, "3tius Testis Piotr Kilianek", "Świadek / Brat", "Inkwizycja z 4 II 1757")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Powód w inkwizycji przeciw Adamowi Posuniakowi (1757)", [
        w(134, 1757, "Famatus [Casimirus?] Młynarski", "Powód", "Inkwizycja z 1757 r.")
    ]),
    ("Adam", "Posuniak", "", "Kraśnik", "Pozwany przez Młynarskiego, który upadł na saniach (1757)", [
        w(134, 1757, "Adam Posuniak / Adaś Posuniak", "Pozwany", "Zeznanie Zofii Boguciny")
    ]),
    ("Zofia", "Bogucina", "", "Kraśnik", "Świadek zeznająca o upadku Adama Posuniaka na saniach (1757)", [
        w(134, 1757, "Testis 3tius Zofiya Bogucina", "Świadek", "Inkwizycja Młynarski vs Posuniak")
    ]),
    ("Józef", "Wilk", "", "Kraśnik", "Wspomniany w świadectwie Jana Lubartowskiego o kole młyna miejskiego (1757)", [
        w(135, 1757, "Józef Wilk", "Wspomniany", "Sprawa młyna miejskiego")
    ]),
    ("Matyjasz", "Fruga", "Frudze?", "Kraśnik", "Powód w inkwizycjach przeciw szlach. Samuelowi Kosteckiemu oraz przeciw Jędrzejowi Rzadkowskiemu (1757)", [
        w(135, 1757, "Honestus Mathias Fruga", "Powód", "Inkwizycja przeciw Samuelowi Kosteckiemu"),
        w(136, 1757, "Maciey Fruga", "Powód", "Sprawy z Kosteckim i Rzadkowskim"),
        w(137, 1757, "Maciey Fruga", "Powód", "Dublet fol. 65v")
    ]),
    ("Samuel", "Kostecki", "", "Kraśnik (okolice)", "Szlachetny pozwany przez Macieja Frugę o gorszące zachowanie wobec Katarzyny Leśniowskiej i awanturę w domu (1757)", [
        w(135, 1757, "Nobilis Samuel Kostecki", "Pozwany", "Inkwizycja z 13 XII 1757"),
        w(136, 1757, "P. Samuel Kostecki", "Pozwany", "Wypędzenie z domu Frugi"),
        w(137, 1757, "Samuel Kostecki", "Pozwany", "Dublet fol. 65v")
    ]),
    ("Grzegorz", "Boczkowski", "", "Kraśnik", "Świadek zeznający pod przysięgą w sprawie Macieja Frugi przeciw Samuelowi Kosteckiemu (1757)", [
        w(135, 1757, "1mus Testis Gregorius Boczkowski", "Świadek", "Inkwizycja z 13 XII 1757"),
        w(136, 1757, "Grzegorz Boczkowski", "Świadek", "Dokończenie zeznania"),
        w(137, 1757, "Grzegorz Boczkowski", "Świadek", "Dublet fol. 65v")
    ]),
    ("Jędrzej", "Rzadkowski", "", "Kraśnik", "Pozwany przez Macieja Frugę w inkwizycji z 28 I 1757 r. (1757)", [
        w(136, 1757, "Andreas Rzadkowski", "Pozwany", "Inkwizycja z 28 I 1757"),
        w(137, 1757, "Andreas Rzadkowski", "Pozwany", "Dublet fol. 65v")
    ]),
    ("Wojciech", "Zdybł", "Łyba?", "Kraśnik", "Pierwszy świadek w sprawie Macieja Frugi przeciw Jędrzejowi Rzadkowskiemu (1757)", [
        w(136, 1757, "1mus Testis Honestus Adalbertus Zdybł [lub Łyba?]", "Świadek", "Inkwizycja z 28 I 1757"),
        w(137, 1757, "Adalbertus Zdybł [Łyba?]", "Świadek", "Dublet fol. 65v")
    ]),
    ("Sebastian", "Piotrowski", "", "Kraśnik", "Drugi świadek w sprawie Macieja Frugi przeciw Jędrzejowi Rzadkowskiemu (1757)", [
        w(136, 1757, "2dus Testis Sebastianus Piotrowski", "Świadek", "Inkwizycja z 28 I 1757"),
        w(137, 1757, "Sebastianus Piotrowski", "Świadek", "Dublet fol. 65v")
    ]),
    ("Jan", "Piestawski", "Pielawski?, Postawski?", "Kraśnik", "Powód w inkwizycji przeciw Żydówce Wechnie Aronowiczowej o rozliczenie 8 złp (1757)", [
        w(138, 1757, "Honoratus Joannes Piestawski", "Powód", "Inkwizycja z 18 III 1757 (8 złp)")
    ]),
    ("Wechna", "Aronowiczowa", "", "Kraśnik (kahał)", "Żydówka pozwana przez Jana Piestawskiego w sprawie rozliczenia 8 złp (1757)", [
        w(138, 1757, "Judaea Wechna Aronowiczowa", "Pozwana", "Rozliczenie 8 złp przy stole")
    ]),
    ("Jadwiga", "Potokowiczowa", "", "Kraśnik", "Uczciwa świadek w sprawie Piestawskiego przeciw Wechnie Aronowiczowej (1757)", [
        w(138, 1757, "1ma Testis Honesta Jadwiga Potokowiczowa", "Świadek", "Inkwizycja z 18 III 1757")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Pozwany przez Szymona Marszałkowskiego o pobicie Wojciecha Marszałkowskiego (1757)", [
        w(138, 1757, "Antonius Okoń", "Pozwany", "Inkwizycja z 1 VII 1757"),
        w(139, 1757, "Antoni Okoń", "Pozwany", "Zeznania Nowackiej i Krzeszowskiego")
    ]),
    ("Walenty", "Łafranowski", "Łafranski?", "Kraśnik", "Świadek broniący Wojciecha Marszałkowskiego przed Antonim Okoniem (1757)", [
        w(138, 1757, "Testis Hon. Walentinus Łafranowski [lub Łafranski?]", "Świadek / Obrońca", "Zajście u Stouskiej"),
        w(139, 1757, "Walenty Łafranowski", "Świadek", "Obrona Marszałkowskiego")
    ]),
    ("[NN]", "Stouska", "Stróska?", "Kraśnik", "Gospodyni, u której doszło do bójki chłopa ze Stróży z młynarzem (1757)", [
        w(138, 1757, "Stouska [lub Stróska?]", "Gospodyni", "Miejsce bójki")
    ]),
    ("Wojciech", "Marszałkowski", "", "Kraśnik", "Brat Szymona Marszałkowskiego pobity przez Antoniego Okonia (1757)", [
        w(138, 1757, "Woyciech Marszałkowski", "Poszkodowany", "Zajście u Stouskiej"),
        w(139, 1757, "Woyciech Marszałkowski", "Poszkodowany", "Zeznania świadków")
    ]),
    ("Teresa", "Nowacka", "", "Kraśnik", "Świadek zeznająca o pobiciu Wojciecha Marszałkowskiego przez Antoniego Okonia (1757)", [
        w(138, 1757, "2dus Testis Honesta Teresa Nowacka", "Świadek", "Inkwizycja z 1 VII 1757"),
        w(139, 1757, "Teresa Nowacka", "Świadek", "Dokończenie zeznania")
    ]),
    ("Agnieszka", "Broniewska", "Broniowska?", "Kraśnik", "Trzecia świadek w sprawie Marszałkowskiego przeciw Okoniowi (1757)", [
        w(139, 1757, "3tius Testis Agnieszka Broniewska [lub Broniowska?]", "Świadek", "Inkwizycja z 1 VII 1757")
    ]),
    ("Szymon", "Krzeszowski", "", "Kraśnik", "Świadek w sprawie Marszałkowskiego oraz ławnik kraśnicki (1757–1759)", [
        w(139, 1757, "4tus Testis Famatus Simon Krzeszowski", "Świadek", "Inkwizycja z 1 VII 1757"),
        w(146, 1758, "Szymon Krzeszowski Ławnik Kraś.", "Ławnik", "Donacja Starobrata"),
        w(149, 1759, "Sławetny Szymon Krzeszowski Ław.", "Ławnik / Powód", "Intromisja Herszka i dług Brusia 35 złp")
    ]),
    ("Stanisław", "Bryszkiewicz", "", "Kraśnik", "Burmistrz i pisarz kraśnicki w sporze z Szubartowską, Wilczyńskimi oraz w proteście magistratu (1757–1759)", [
        w(139, 1757, "Famatus Stanislaus Bryszkiewicz", "Powód / Mąż", "Inkwizycja przeciw żonie Szubartowskiego"),
        w(140, 1757, "Sławet. Stanisław Bryszkiewicz Bur. y Pisarz Mieyski", "Burmistrz / Pisarz / Oskarżony", "Manifestacja braci Wilczyńskich"),
        w(147, 1758, "P. Bryszkiewicz", "Oskarżony", "List do Magistratu o groźbę zabicia"),
        w(149, 1759, "Stanisław Bryszkiewicz Bur. Kras.", "Burmistrz", "Intromisja Herszka")
    ]),
    ("Mendel", "Turowicz", "Murowicz?", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki zeznający jako świadek w sprawie Stanisława Bryszkiewicza (1757)", [
        w(139, 1757, "Testis Infidelis Mendel Turowicz [lub Murowicz?]", "Świadek", "Kłótnia żon Szubartowskiego i Bryszkiewicza")
    ]),
    ("Józef", "Pyszka", "Gyszka?", "Kraśnik (przedmieście)", "Przedmieszczanin kraśnicki w sprawie przeciw Antoniemu i Matyaszowi Wilczyńskim (1757)", [
        w(140, 1757, "uciwy Jozef Pyszka [Gyszka?] Przed. Kras.", "Strona sprawy", "Wpisy z 21 VII i 18 X 1757")
    ]),
    ("Antoni", "Wilczyński", "", "Kraśnik", "Brat rodzony Matyasza Wilczyńskiego manifestujący przeciw pisarzowi Bryszkiewiczowi (1757)", [
        w(140, 1757, "uciwy Antoni Wilczyński", "Manifestujący", "Skarga na odmowę przyjęcia do akt")
    ]),
    ("Matyasz", "Wilczyński", "", "Kraśnik", "Brat rodzony Antoniego Wilczyńskiego manifestujący przeciw pisarzowi Bryszkiewiczowi (1757)", [
        w(140, 1757, "Matyasz Wilczyński brat rodzony", "Manifestujący", "Manifestacja z 18 X 1757")
    ]),
    ("Antoni", "Kottong", "Kotton?", "Kraśnik", "Mieszczanin składający przysięgę o 15 złp wobec Wawrzyńca Pilaszkiewicza (1758)", [
        w(141, 1758, "Antoni Kotton [Kottong?]", "Przysięgający", "Rota przysięgi o 15 złp")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Wspomniany w przysiędze Antoniego Kottona o 15 złp oraz brat Tomasza w areszcie przeciw ojcu (1758–1759)", [
        w(141, 1758, "Wawrzyniec Pilaszkiewicz", "Strona rozliczenia", "Przysięga Kottona (15 złp / 16 złp)"),
        w(150, 1759, "uciwy Wawrzyniec Pilaszkiewicz brat rodzony", "Aresztujący", "Areszt przeciw ojcu Grzegorzowi")
    ]),
    ("Jan", "Cebej", "Cebeja?", "Kraśnik", "Zmarły posiadacz nieruchomości, po którym spadek przekazano Katarzynie (1758)", [
        w(141, 1758, "Jan Cebej [Cebeja?]", "Zmarły posiadacz", "Wykaz posesji i długów")
    ]),
    ("Jan", "Cela", "", "Kraśnik", "Wymieniony w rozliczeniu długów po Janie Cebei (1758)", [
        w(141, 1758, "uciwy Jan Cela", "Strona rozliczenia", "Wykaz po Janie Cebei")
    ]),
    ("Andrzej", "Kozłowski", "", "Kraśnik", "Powód z Marcinem Morelem w sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Sławet. Andrzey Kozłowski", "Powód", "Szkody w łąkach")
    ]),
    ("Piotr", "Rodzonek", "", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Piotr Rodzonek", "Pozwany", "Szkody w łąkach")
    ]),
    ("Stanisław", "Rodzonek", "", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Stanisław Rodzonek", "Pozwany", "Szkody w łąkach")
    ]),
    ("Szymon", "Marzec", "", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Szymon Marzec", "Pozwany", "Szkody w łąkach")
    ]),
    ("Matyasz", "Szczepani", "Szczepan?", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Matyasz Szczepani [Szczepan?]", "Pozwany", "Szkody w łąkach")
    ]),
    ("Kazimierz", "Całka", "Calik?", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Kazimierz Całka [lub Calik?]", "Pozwany", "Szkody w łąkach")
    ]),
    ("Jan", "Wiatr", "", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Jan Wiatr", "Pozwany", "Szkody w łąkach")
    ]),
    ("Bartłomiej", "Cebej", "Cebeja?", "Kraśnik", "Pozwany w zbiorowej sprawie o szkody w łąkach (1758)", [
        w(142, 1758, "Bartłomiej Cebej [Cebeja?]", "Pozwany", "Szkody w łąkach")
    ]),
    ("Szymon", "Beruś", "", "Kraśnik (kahał)", "Starozakonny ziemianin dochodzący 6 złp długu od wdowy Adamowej (1758)", [
        w(142, 1758, "Starozakonny Szymon Beruś ziemianin", "Powód", "Dług 6 złp (po 2 złp rocznie)")
    ]),
    ("[NN]", "Adamowa", "", "Kraśnik", "Wdowa określona jako sierota, której sąd rozłożył spłatę 6 złp po 2 złp rocznie (1758)", [
        w(142, 1758, "uciwa Adamowa wdowa", "Pozwana", "Dług 6 złp wobec Berusia"),
        w(143, 1758, "Adamowa", "Pozwana", "Dokończenie dekretu")
    ]),
    ("Jan", "Pyszka", "Gyszka?", "Kraśnik (przedmieście)", "Powód przeciw Marcinowej Ćwikowej i Wojciechowi Ćwiekowi o worek papierów i 15 złp (1758)", [
        w(143, 1758, "uciwy Jan Pyszka [Gyszka?]", "Powód", "Sprawa worka papierów i 15 złp"),
        w(144, 1758, "uciwy Jan Pyszka [Gyszka?] przed. kras.", "Powód", "Dylacja z 3 VII 1758")
    ]),
    ("Marcinowa", "Ćwikowa", "Ćwiekowa", "Kraśnik (przedmieście)", "Wdowa pozwana z synem Wojciechem Ćwiekiem przez Jana Pyszkę o dokumenty i 15 złp (1758)", [
        w(143, 1758, "wdowa Ćwikowa Marcinowa", "Pozwana", "Worek papierów ze stodoły"),
        w(144, 1758, "uciwa Marcinowa Ćwikowa wdowa", "Pozwana", "Dylacja z 3 VII 1758")
    ]),
    ("Stanisław", "Wolak", "", "Kraśnik (przedmieście)", "Przedmieszczanin pozywający Antoniego Pyszkę o szkody w życie i owsie (1758)", [
        w(143, 1758, "uciwy Stanisław Wolak przed. kras.", "Powód", "Szkody sierpami w życie"),
        w(144, 1758, "Stanisław Wolak", "Powód", "Zasądzone 5 snopów owsa")
    ]),
    ("Antoni", "Pyszka", "Gyszka?", "Kraśnik (przedmieście)", "Przedmieszczanin skazany za szkodę wyrządzoną przez sługę na 10 snopów owsa, 2 grzywny i więzienie (1758)", [
        w(143, 1758, "uciwy Antoni Pyszka [Gyszka?] przed. kras.", "Pozwany", "Szkody w życie"),
        w(144, 1758, "Antoni Pyszka [Gyszka?]", "Skazany", "5+5 snopów owsa, 2 grzywny, 2 noce więzienia")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik (przedmieście)", "Przedmieszczanin pozywający Wojciecha Wiatka o 24 złp i Wojciecha Pałkę o groźbę podpalenia (1758)", [
        w(145, 1758, "uciwy Mikołay Nowak przed. kras.", "Powód", "Sprawy z Wiatkiem (24 złp) i Pałką")
    ]),
    ("Wojciech", "Wiatek", "Wiatko?", "Kraśnik (przedmieście)", "Pozwany przez Mikołaja Nowaka o 24 złp i 2 złp pożyczki (1758)", [
        w(145, 1758, "uciwy Woyciech Wiatek [Wiatko?]", "Pozwany", "Dług 24 złp i 2 złp")
    ]),
    ("Wojciech", "Pałka", "Petka?, Pełka?", "Kraśnik (przedmieście)", "Pozwany przez Mikołaja Nowaka o groźbę podpalenia (1758)", [
        w(145, 1758, "uciwy Woyciech Pałka [Petka? / Pełka?]", "Pozwany", "Zarzut groźby podpalenia")
    ]),
    ("Wawrzyniec", "Starobrat", "", "Kraśnik", "Uczciwy nabywca ćwierci roli Luszkowskiej od Antoniego Trypraka (1758)", [
        w(146, 1758, "uciwy Wawrzyniec Starobrat", "Kupujący", "Kupno ćwierci Luszkowskiej")
    ]),
    ("Antoni", "Tryprak", "Truprak?", "Kraśnik", "Sprzedający ćwierć roli Luszkowskiej Wawrzyńcowi Starobratowi (1758)", [
        w(146, 1758, "uciwy Antoni Tryprak [lub Truprak?]", "Sprzedający", "Ćwierć Luszkowska")
    ]),
    ("Katarzyna", "Tryprakowa", "", "Kraśnik", "Siostra rodzona wyrażająca zgodę na sprzedaż ćwierci Luszkowskiej (1758)", [
        w(146, 1758, "uciwa Katarzyna Tryprakowa (+)", "Siostra / Zbywająca", "Donacja Starobrata")
    ]),
    ("Zofia", "Krasowska", "", "Kraśnik", "Siostra rodzona wyrażająca zgodę na sprzedaż ćwierci Luszkowskiej (1758)", [
        w(146, 1758, "Zofiya Krasowska (+)", "Siostra / Zbywająca", "Donacja Starobrata")
    ]),
    ("Adam", "Zadka", "Zadet?, Mar...?", "Kraśnik", "Ławnik kraśnicki obecny przy donacji ćwierci Luszkowskiej (1758)", [
        w(146, 1758, "Adam Zadet [Zadka?] Ław. Kraś.", "Ławnik", "Donacja Starobrata")
    ]),
    ("Andrzej", "Bombor", "", "Gałęzów (wieś)", "Sprzedający konia za 34 złp 15 gr (odebrano 10 tynfów) (1758)", [
        w(147, 1758, "Andrzey Bombor ze wsi Gałęzowa", "Strona transakcji", "Sprzedaż konia za 34 złp 15 gr")
    ]),
    ("Prokop", "[Ksiądz z Dobrodzi]", "", "Dobrodzia [?]", "Duchowny zlecający prezentację pstrokatej krowy w urzędzie miejskim (1758)", [
        w(147, 1758, "Imość X. Prokop z Dobrodzi [?]", "Zlecający", "Prezentacja krowy")
    ]),
    ("Szymon", "Szankiewicz", "Stankiewicz?, Kańkiewicz?", "Kraśnik", "Burmistrz i prezydent kraśnicki (1758–1759)", [
        w(147, 1758, "Sławet. P. Szankiewicz", "Burmistrz", "List protestacyjny przeciw Bryszkiewiczowi"),
        w(149, 1759, "Szymon Szankiewicz Prezyd. Kras.", "Prezydent", "Intromisja Herszka")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt i pisarz miejski kraśnicki (1759)", [
        w(148, 1759, "M. J. Krzywicki Woyt y Pis. m. Kras. mpp.", "Wójt / Pisarz", "Podpis i intromisja Herszka")
    ]),
    ("Franciszek", "Koszyński", "Koszyk?", "Kraśnik", "Mieszczanin manifestujący przeciw Żydowi Haimowi magistrowi ciesielskiemu o pobicie (1759)", [
        w(148, 1759, "uciwy Franciszek Koszyński [lub Koszyk?]", "Manifestujący", "Pobicie w grzbiet")
    ]),
    ("Haim", "[Mistrz ciesielski]", "Heym?", "Kraśnik (kahał)", "Niewierny magister kunsztu ciesielskiego oskarżony o pobicie Franciszka Koszyńskiego (1759)", [
        w(148, 1759, "niewierny Heym [Haim] magister kunsztu Ciesielskiego", "Oskarżony", "Manifestacja Koszyńskiego")
    ]),
    ("Herszek", "[Kupiec kramnicy]", "", "Kraśnik (kahał)", "Żyd kupujący wraz z żoną Chawą kramnicę z kuchenką za 16 dukatów (1759)", [
        w(148, 1759, "niewierny Herszek", "Kupujący", "Intromisja w kramnicę za 16 dukatów")
    ]),
    ("Chawa", "[Żona Herszka]", "Faba?", "Kraśnik (kahał)", "Żona Herszka współkupująca kramnicę za 16 dukatów (1759)", [
        w(148, 1759, "Chawa [Faba?] żona Herszka", "Współkupująca", "Intromisja za 16 dukatów")
    ]),
    ("Berek", "[Arendarz]", "", "Kraśnik (kahał)", "Arendarz żydowski sąsiadujący kramnicą z kramnicą kupioną przez Herszka (1759)", [
        w(148, 1759, "Berek arendarz", "Sąsiad", "Intromisja Herszka")
    ]),
    ("[NN]", "Haymkowa", "", "Kraśnik (kahał)", "Wdowa sprzedająca wraz z synami Judką i Szmulem kramnicę za 16 dukatów (1759)", [
        w(148, 1759, "niewierna Haymkowa wdowa matka", "Sprzedająca", "Kramnica za 16 czerwonych złotych")
    ]),
    ("Judko", "[Syn Haymkowej]", "", "Kraśnik (kahał)", "Syn Haymkowej współsprzedający kramnicę Herszkowi (1759)", [
        w(148, 1759, "niewierny Judko syn Haymkowej", "Współsprzedający", "Intromisja za 16 dukatów")
    ]),
    ("Szmul", "[Syn Haymkowej]", "", "Kraśnik (kahał)", "Syn Haymkowej współsprzedający kramnicę Herszkowi (1759)", [
        w(148, 1759, "niewierny Szmul syn Haymkowej", "Współsprzedający", "Intromisja za 16 dukatów")
    ]),
    ("Bruś", "[Dłużnik]", "Aruś?", "Kraśnik (kahał)", "Żyd pozwany przez Szymona Krzeszowskiego wraz z siostrą Peslą o 35 złp długu (1759)", [
        w(149, 1759, "niewierny Bruś [lub Aruś?]", "Pozwany", "Sprawa długu 35 złp")
    ]),
    ("Pesla", "[Siostra Brusia]", "", "Kraśnik (kahał)", "Żydówka współpozwana z bratem Brusiem o 35 złp długu (1759)", [
        w(149, 1759, "siostra Pesla", "Współpozwana", "Sprawa długu 35 złp")
    ]),
    ("[NN]", "Leyzorowicz", "", "Kraśnik (kahał)", "Starszy kahalny odsyłający sprawę długu 35 złp do sądu wójtowskiego (1759)", [
        w(149, 1759, "starszy pan Leyzorowicz", "Starszy kahalny", "Odesłanie sprawy do sądu wójtowskiego")
    ]),
    ("Łukasz", "Pełka", "Petka?", "Kraśnik", "Oskarżony wspólnie z Wojciechem Pełką o pobicie Wojciecha Ćwieka w gospodzie żydowskiej (1759)", [
        w(150, 1759, "uciwy Łukasz Petka [Pełka?]", "Oskarżony", "Obdukcja Wojciecha Ćwieka")
    ]),
    ("Wojciech", "Pełka", "Petka?", "Kraśnik", "Oskarżony wspólnie z Łukaszem Pełką o pobicie Wojciecha Ćwieka (1759)", [
        w(150, 1759, "Woyciech Petka [Pełka?]", "Oskarżony", "Obdukcja Wojciecha Ćwieka")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Brat rodzony Wawrzyńca zakładający areszt przeciw ojcu Grzegorzowi Pilaszkiewiczowi (1759)", [
        w(150, 1759, "uciwy Tomasz Pilaszkiewicz brat rodzony", "Aresztujący", "Areszt przeciw ojcu Grzegorzowi")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Ojciec Tomasza i Wawrzyńca Pilaszkiewiczów w sprawie o areszt majątkowy (1759)", [
        w(150, 1759, "Sławet. Grzegorz Pilaszkiewicz", "Pozwany / Ojciec", "Areszt synów z 14 IX 1759")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part6.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part6.json ({len(gen_data)} profili) i CSV.")
