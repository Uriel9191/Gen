import csv
import json

with open("gen_data_j26_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p.get("wariant_nazwiska", "").split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        p["wariant_nazwiska"] = ", ".join(list(dict.fromkeys(existing_vars + new_vars)))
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
        min_rok = years[0] if years else 1719
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": skany_roboczo,
            "skany_list": skany_list,
            "zakres_lat": zakres_lat,
            "min_rok": min_rok,
            "liczba_wystapien": len(wystapienia_nowe),
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(rec)
        by_key[key] = rec


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# Skan 26
merge_or_add("Jędrzej", "Boguta", "", "Kraśnik", "Strona sporu o ogród z Jakubem Kazanką (1719)", [w(26, 1719, "Jędrzej Boguta", "Aktor", "Spór o ogród i fl. 16")])
merge_or_add("Jakub", "Kazanka", "", "Kraśnik", "Pozwany w sporze o ogród z Jędrzejem Bogutą (1719)", [w(26, 1719, "Jakub Kazanka", "Pozwany", "Spór o ogród i fl. 16")])
merge_or_add("Kazimierz", "Zielonek", "", "Kraśnik", "Mieszczanin protestujący przeciw Stanisławowi i Janowi Solskim o pobicie (1719)", [
    w(26, 1719, "Kazimierz Zielonek", "Protestujący", "Protestacja o pobicie"),
    w(27, 1719, "Kazimierz Zielonek", "Aktor", "Dylacja na zgodę ze Stanisławem Solskim"),
])
merge_or_add("Stanisław", "Solski", "", "Kraśnik", "Pozwany o pobicie Kazimierza Zielonka oraz żony Kazimierza Żywaka, skazany na kary pieniężne i więzienie (1719)", [
    w(26, 1719, "Stanisław Solski", "Pozwany", "Protestacja Zielonka"),
    w(27, 1719, "Stanisław Solski", "Pozwany", "Dylacja na zgodę"),
    w(28, 1719, "Stanisław Solski", "Skazany", "Wyrok za pobicie żony Żywaka"),
])
merge_or_add("Jan", "Solski", "", "Kraśnik", "Współpozwany o wieczorny napad na Kazimierza Zielonka (1719)", [w(26, 1719, "Jan Solski", "Pozwany", "Protestacja Zielonka")])
merge_or_add("Jakub", "Michałek", "Michalski?", "Kraśnik", "Leśny protestujący przeciw Janowi Chudzikowi o pobicie i zabór pieniędzy (1719)", [w(26, 1719, "Jakub Michałek leśny", "Protestujący", "Obdukcja i protestacja")])
merge_or_add("Jan", "Chudzik", "", "Kraśnik", "Rymarz, zięć Żyda Bandka; wielokrotnie pozywany o pobicia, najście na gospodę i zabór pieniędzy (1719)", [
    w(26, 1719, "Jan Chudzik zięć Bandka", "Pozwany", "Protestacja Jakuba Michałka"),
    w(27, 1719, "Jan Chudzik Rymarz", "Pozwany", "Inkwizycja sługi Głowackiego"),
    w(29, 1719, "Jan Chudzik", "Skazany", "Wyrok za najście u Rubinka"),
    w(30, 1719, "Jan Chudzik", "Strona ugody", "Komplanacja z Błażejem Nowakiem"),
    w(43, 1719, "Jan Chudzik", "Pozwany", "Protestacja Jana Grymuzy o 19 zł"),
])
merge_or_add("Bandek", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki, teść Jana Chudzika (1719)", [w(26, 1719, "Bandek Żyd", "Teść pozwanego", "Wzmianka przy Janie Chudziku")])

# Skan 27
merge_or_add("Marianna", "Sapra", "Szapira?", "Kraśnik", "Lewkowiczowa, sprzedająca dom z komorą i sklepem na rogu rynku Żydowi Berdowi za 400 zł (1719)", [w(27, 1719, "Marianna Sapra Lewkowiczowa", "Sprzedająca", "Sprzedaż domu za 400 zł")])
merge_or_add("(nieznana z imienia)", "Józefowiczówna", "", "Kraśnik", "Współsprzedająca dom z komorą na rogu rynku Żydowi Berdowi za 400 zł (1719)", [w(27, 1719, "Józefowiczówna", "Współsprzedająca", "Sprzedaż domu za 400 zł")])
merge_or_add("Berdo", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki nabywający dom z komorą i sklep na rogu rynku za 400 zł (1719)", [w(27, 1719, "Berdo Żyd", "Nabywca", "Kupno domu za 400 zł")])
merge_or_add("Jan", "Barankiewicz", "", "Kraśnik", "Burmistrz, podwójci i deputowany kraśnicki (1719–1720)", [
    w(27, 1719, "Jan Barankiewicz", "Deputowany", "Intromisja domu Berda"),
    w(33, 1719, "Jan Barankiewicz", "Deputat", "Zeznanie o Trybunale Zamojskim"),
    w(35, 1719, "Jan Barankiewicz burmistrz", "Arbiter", "Ugoda Jankiewicza z Zagórskim"),
    w(40, 1719, "Jan Barankiewicz", "Pozwany", "Protestacja Adama Bielejskiego"),
    w(45, 1719, "Jan Barankiewicz", "Deputowany", "Intromisja Reginy Soleckiej"),
    w(46, 1719, "Jan Barankiewicz burmistrz / podwójci", "Deputowany / Urzędnik", "Intromisja i obdukcja Boguty"),
    w(50, 1720, "Jan Barankiewicz podwójci / burmistrz", "Pozwany", "Spory długowe z Lachmanem i Rejzą"),
])
merge_or_add("Jan", "Grymuza", "", "Kraśnik", "Deputowany miejski oraz powód w sporze z Janem Chudzikiem o 19 zł (1719)", [
    w(27, 1719, "Jan Grymuza", "Deputowany", "Intromisja domu Berda"),
    w(43, 1719, "P. Jan Grymuza", "Protestujący", "Protestacja przeciw Chudzikowi"),
])
merge_or_add("Szymon", "Frankiewicz", "", "Kraśnik", "Burmistrz, rajca i deputowany kraśnicki (1719–1720)", [
    w(27, 1719, "Szymon Frankiewicz", "Deputowany", "Intromisja domu Berda"),
    w(30, 1719, "Famat. Simon Frankiewicz", "Protestujący", "Protestacja przeciw Żmigrodowi"),
    w(34, 1719, "Szymon Frankiewicz", "Wzmiankowany", "Zeznanie Szymona Chrósta"),
    w(35, 1719, "Szymon Frankiewicz", "Arbiter / Strona", "Ugoda i diligentia"),
    w(38, 1719, "D. Szymon Frankiewicz", "Protestujący", "Protestacja przeciw Mnichowi"),
    w(45, 1719, "Szymon Frankiewicz burmistrz", "Pozwany", "Protestacja Jakuba Opolskiego"),
    w(46, 1719, "Szymon Frankiewicz", "Deputowany", "Intromisja Józefa Kidrego"),
    w(48, 1719, "P. Szymon Frankiewicz burmistrz", "Rewizor / Świadek", "Rewizja winnic i gospoda Leybusia"),
    w(49, 1720, "Pan Szymon burmistrz", "Odbierający przysięgę", "Przysięga synagogalna Jakuba Józefowicza"),
])
merge_or_add("Kasper", "Frankiewicz", "", "Kraśnik", "Deputowany i urzędnik kraśnicki (1719)", [
    w(27, 1719, "Kasper Frankiewicz", "Deputowany", "Intromisja domu Berda"),
    w(32, 1719, "Kasper Frankiewicz", "Deputowany", "Sprawa zabicia krowy"),
    w(45, 1719, "Kasper Frankiewicz", "Deputowany", "Intromisja Reginy Soleckiej"),
    w(46, 1719, "Kasper Frankiewicz", "Urzędnik", "Obdukcja ran Kazimierza Boguty"),
    w(47, 1719, "D. Gaspar Frankiewicz", "Protestujący", "Protestacja o testament przeciw Żmigrodowi"),
])
merge_or_add("Andrzej", "(sługa miejski)", "", "Kraśnik", "Woźny / sługa miejski asystujący przy intromisji (1719)", [w(27, 1719, "Andrzej sługa miejski", "Sługa miejski", "Intromisja domu Berda")])
merge_or_add("(nieznany z imienia)", "Głowacki", "Głowicki?", "Kraśnik", "Szlachcic / pan, którego sługa prowadził inkwizycję przeciw Janowi Chudzikowi (1719)", [w(27, 1719, "J.P. Głowacki", "Mocodawca", "Inkwizycja przeciw Chudzikowi")])
merge_or_add("Wawrzyniec", "Ziółkowski", "", "Kraśnik", "Świadek w inkwizycji przeciw Janowi Chudzikowi (1719)", [w(27, 1719, "Wawrzyniec Ziółkowski", "Świadek", "Inkwizycja przeciw Chudzikowi")])

# Skan 28
merge_or_add("Kazimierz", "Żywak", "", "Kraśnik", "Mieszczanin, aktor w wygranym sporze ze Stanisławem Solskim o pobicie żony (1719)", [w(28, 1719, "Kazimierz Żywak", "Aktor", "Sprawa o pobicie żony")])
merge_or_add("Wojciech", "Rymarczyk", "", "Kraśnik", "Mieszczanin, aktor w sporze z Jędrzejem Rygałem o zapłatę za krowę (1719)", [w(28, 1719, "Wojciech Rymarczyk", "Aktor", "Spór o krowę (34 fl.)")])
merge_or_add("Jędrzej", "Rygał", "Krygał", "Kraśnik", "Zieleniarz pozwany przez Wojciecha Rymarczyka o dopłatę 6 fl. za krowę (1719)", [w(28, 1719, "Jędrzej Rygał zieleniarz", "Pozwany", "Spór o krowę")])

# Skan 29
merge_or_add("Franciszek", "Krzętowski", "Krzękowski?", "Kraśnik", "Sługa J.P. Jana Bogusława Starońskiego, aktor w sprawie przeciw Janowi Chudzikowi (1719)", [w(29, 1719, "Franciszek Krzętowski", "Aktor", "Sprawa o najście gospody")])
merge_or_add("Jan Bogusław", "Staroński", "Sarnowski?", "Kraśnik", "Szlachcic, mocodawca Franciszka Krzętowskiego (1719)", [w(29, 1719, "J.P. Jan Bogusław Staroński", "Mocodawca", "Sprawa u Rubinka")])
merge_or_add("Berko", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki współpozwany z Janem Chudzikiem o najście gospody (1719)", [w(29, 1719, "Berko Żyd", "Pozwany", "Sprawa o najście gospody")])
merge_or_add("Rubinek", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki, u którego doszło do najścia na gospodę (1719)", [w(29, 1719, "Rubinek Żyd", "Gospodarz", "Miejsce zajścia")])
merge_or_add("(nieznany z imienia)", "Grzybowski", "", "Kraśnik", "Osoba wzmiankowana w dekrecie przeciw Janowi Chudzikowi (1719)", [w(29, 1719, "P. Grzybowski", "Wzmiankowany", "Dekret z 2 VI 1719")])
merge_or_add("Wojciech", "Wąsowik", "", "Kraśnik", "Mieszczanin składający przysięgę na krucyfiksie wraz z żoną Katarzyną Wiatrówną (1719)", [w(29, 1719, "Wojciech Wąsowik", "Przysięgający", "Przysięga na krucyfiksie")])
merge_or_add("Katarzyna", "Wiatrówna", "", "Kraśnik", "Żona Wojciecha Wąsowika, składająca przysięgę na krucyfiksie (1719)", [w(29, 1719, "Katarzyna Wiatrówna", "Przysięgająca", "Przysięga na krucyfiksie")])
merge_or_add("Adam", "Głowacki", "", "Kraśnik", "Strona dekretu w sprawie z Wojciechem Wąsowikiem (1719)", [w(29, 1719, "Adam Głowacki", "Strona dekretu", "Przysięga Wąsowików")])

# Skan 30
merge_or_add("Janowa", "Saplińska", "Jabłońska?", "Kraśnik", "Aktorka w sporze z Grzegorzową Sielachowiczową (1719)", [w(30, 1719, "Janowa Saplińska", "Aktorka", "Dylacja na świadków")])
merge_or_add("Grzegorzowa", "Sielachowiczowa", "", "Kraśnik", "Pozwana w sporze z Janową Saplińską (1719)", [w(30, 1719, "Grzegorzowa Sielachowiczowa", "Pozwana", "Dylacja na świadków")])
merge_or_add("Michał", "Żmigrod", "Żmigrodzki?", "Kraśnik", "Burmistrz i rezydent kraśnicki, pozywany i wzmiankowany w sporach urzędowych (1719)", [
    w(30, 1719, "Famat. Michael Żmigrod", "Pozwany", "Protestacja Szymona Frankiewicza"),
    w(33, 1719, "Michał Żmigrod burmistrz", "Pozwany", "Protestacja Szymona Jankiewicza"),
    w(34, 1719, "Michał Żmigrod", "Wzmiankowany", "Zeznanie Szymona Chrósta"),
    w(35, 1719, "Famatus Michael Żmigrod Proconsul", "Burmistrz", "Ugoda w rezydencji"),
    w(45, 1719, "Michał Żmigrod burmistrz", "Deputowany", "Intromisja Reginy Soleckiej"),
    w(46, 1719, "Sł. Michał Żmigrod", "Zbywca ogrodu", "Intromisja Józefa Kidrego"),
    w(47, 1719, "D. Michael Żmigroda", "Pozwany", "Protestacja Kaspra Frankiewicza"),
])
merge_or_add("Józef", "Mulik", "Malik?", "Urzędów", "Mieszczanin urzędowski pozywający Berda / Berka Moszkowicza o przysięgę synagogalną (1719)", [
    w(30, 1719, "Józef Mulik mieszczanin urzędowski", "Protestujący", "Protestacja o przysięgę"),
    w(31, 1719, "Sł. Józef Mulik mieszczanin urzędowski", "Aktor", "Przysięga Berka Moszkowicza na rodał"),
])
merge_or_add("Berdo", "Moszkowicz", "", "Kraśnik", "Obywatel kraśnicki wyznania mojżeszowego pozwany przez Józefa Mulika (1719)", [w(30, 1719, "Berdo Moszkowicz", "Pozwany", "Spór o przysięgę w synagodze")])
merge_or_add("Błażej", "Nowak", "", "Krakowskie Przedmieście", "Pracowity z Krakowskiego Przedmieścia, strona ugody z Janem Chudzikiem (1719)", [w(30, 1719, "Błażej Nowak z Krakowskiego Przedmieścia", "Strona ugody", "Komplanacja z Chudzikiem")])
merge_or_add("Szymon", "Chodorowski", "", "Kraśnik", "Świadek komplanacji Jana Chudzika z Błażejem Nowakiem (1719)", [w(30, 1719, "Szymon Chodorowski", "Świadek", "Komplanacja z 17 VI 1719")])
merge_or_add("Mateusz", "Zagórski", "", "Kraśnik", "Bednarz, ławnik i świadek ugód miejskich (1719)", [
    w(30, 1719, "Mateusz Zagórski", "Świadek", "Komplanacja z 17 VI 1719"),
    w(35, 1719, "Mateusz Zagórski bednarz i ławnik", "Strona ugody", "Ugoda z Szymonem Jankiewiczem"),
    w(46, 1719, "Mateusz Zagórski ławnik", "Deputowany", "Intromisja Józefa Kidrego"),
])

# Skan 31
merge_or_add("(nieznany z imienia)", "Kawecki", "Kavecki?", "Kraśnik", "Strona wpisu ugodowego (1719)", [w(31, 1719, "Kawecki", "Strona", "Wpis ugodowy")])
merge_or_add("Łukasz", "Sobestyjan", "", "Kraśnik", "Strona wpisu ugodowego (1719)", [w(31, 1719, "Łukasz Sobestyjan", "Strona", "Wpis ugodowy")])
merge_or_add("Berek", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki składający przysięgę na rodał w bóżnicy kraśnickiej (1719)", [w(31, 1719, "Berek Moszkowicz", "Przysięgający", "Przysięga w bóżnicy kraśnickiej")])
merge_or_add("(nieznany z imienia)", "Awramowicz", "", "Kraśnik", "Żyd kraśnicki, przeciw któremu manifestował się Berek Moszkowicz (1719)", [w(31, 1719, "Awramowicz Żyd", "Pozwany", "Manifestacja o przysięgę")])
merge_or_add("Andrzej", "Boryszowski", "", "Klucz kraśnicki", "Stolnik parnawski, dzierżawca klucza kraśnickiego (1719–1720)", [
    w(31, 1719, "J.P. Andrzej Boryszowski dzierżawca", "Dzierżawca", "Aprobata dekretu synagogi"),
    w(48, 1719, "J.P. Andrzej Boryszowski", "Dzierżawca", "Dekret rewizji winnic"),
    w(49, 1720, "W.J.P. Andrzej Boryszowski stolnik parnawski", "Dzierżawca", "Dekret przysięgi synagogalnej"),
])
merge_or_add("Jakob", "Ickowicz", "", "Kraśnik", "Żyd kraśnicki współprzysięgający na rodał z Berkiem Moszkowiczem (1719)", [w(31, 1719, "Jakob Ickowicz", "Współprzysięgający", "Przysięga na rodał")])
merge_or_add("Icko", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki współprzysięgający na rodał z Berkiem Moszkowiczem (1719)", [w(31, 1719, "Icko Moszkowicz", "Współprzysięgający", "Przysięga na rodał")])

# Skan 32
merge_or_add("Wawrzyniec", "Stasica", "", "Przedmieście Piaski (Kraśnik)", "Mieszczanin powracający na Przedmieście Piaski i składający asekurację podatkową (1719)", [w(32, 1719, "Wawrzyniec Stasica X", "Wystawca asekuracji", "Asekuracja z 18 VI 1719")])
merge_or_add("Wawrzyniec", "Polaskiewicz", "", "Kraśnik", "Burmistrz i deputowany kraśnicki (1719)", [
    w(32, 1719, "P. Wawrzyniec Polaskiewicz burmistrz", "Burmistrz", "Asekuracja Stasicy"),
    w(45, 1719, "Wawrzyniec Polaskiewicz", "Deputowany", "Intromisja Reginy Soleckiej"),
    w(46, 1719, "Wawrzyniec Polaskiewicz", "Deputowany", "Intromisja Józefa Kidrego"),
])
merge_or_add("Kazimierz", "Solecki", "", "Kraśnik", "Burmistrz i rezydent kraśnicki (1719)", [
    w(32, 1719, "P. Kazimierz Solecki burmistrz", "Burmistrz", "Asekuracja Stasicy"),
    w(35, 1719, "Kazimierz Solecki burmistrz", "Arbiter", "Ugoda Jankiewicza z Zagórskim"),
    w(39, 1719, "P. Kazimierz Solecki burmistrz", "Pozwany", "Spór z Kazimierzem Barankiewiczem"),
    w(42, 1719, "P. Kazimierz Solecki burmistrz", "Strona ugody / Pozwany", "Kwitacja z Barankiewiczem i protestacja Okonia"),
    w(44, 1719, "Kazimierz Solecki burmistrz", "Pozwany", "Spór z Kazimierzem Baranem"),
    w(46, 1719, "Kazimierz Solecki rezydent", "Deputowany", "Intromisja Józefa Kidrego"),
])
merge_or_add("Adam", "Bielejski", "", "Kraśnik", "Wójt kraśnicki (1719)", [
    w(32, 1719, "P. Adam Bielejski wójt", "Wójt", "Asekuracja Stasicy"),
    w(40, 1719, "Famatus Adamus Bielejski", "Protestujący", "Protestacja przeciw Janowi Barankiewiczowi"),
])
merge_or_add("Marcin", "Wardęga", "", "Kraśnik", "Mieszczanin wypuszczający rolę Antoniemu Sajdzikowi na 3 lata (1719)", [w(32, 1719, "Marcin Wardęga X", "Zeznający", "Dzierżawa roli")])
merge_or_add("Antoni", "Sajdzik", "", "Kraśnik", "Mieszczanin obejmujący rolę Marcina Wardęgi i pozywający o łódkę (1719)", [
    w(32, 1719, "Antoni Sajdzik", "Dzierżawca", "Dzierżawa roli na 3 lata"),
    w(33, 1719, "Uczciwy Sajdzik", "Aktor", "Spór o łódkę z Jankiem Rożankiem"),
])
merge_or_add("Tomasz", "Szczęsny", "Grzęda?", "Kraśnik", "Pozwany o zabicie krowy (1719)", [w(32, 1719, "Tomasz Szczęsny", "Pozwany", "Protestacja o zabicie krowy")])
merge_or_add("Stanisław", "Grymuza", "", "Kraśnik", "Deputowany, świadek w procesie o słód i pozwany o zniewagę (1719)", [
    w(32, 1719, "Stanisław Grymuza", "Deputowany", "Sprawa zabicia krowy"),
    w(47, 1719, "Stanisław Grymuza", "Świadek", "Proces Leybusia z Klinowskim"),
    w(48, 1719, "Stanisław Grymuza", "Pozwany", "Protestacja Józefa Kordasiewicza"),
])

# Skan 33
merge_or_add("Szymon", "Jankiewicz", "", "Kraśnik", "Krawiec kraśnicki, protestant przeciw Żmigrodowi, strona ugody z Zagórskim i świadek (1719)", [
    w(33, 1719, "P. Szymon Jankiewicz", "Protestujący / Deputat", "Protestacja przeciw Żmigrodowi i Trybunał"),
    w(35, 1719, "Szymon Jankiewicz krawiec", "Strona ugody", "Ugoda z Mateuszem Zagórskim"),
    w(41, 1719, "Szymon Jankiewicz", "Świadek", "Inkwizycja Błażeja Księżyca"),
])
merge_or_add("Janek", "Rożanek", "Barankiewicz?", "Kraśnik", "Pozwany w sporze z Antonim Sajdzikiem o łódkę (1719)", [w(33, 1719, "Janek Rożanek", "Pozwany", "Spór o łódkę za fl. 20")])
merge_or_add("Marianna", "Moszkowiczowa", "", "Kraśnik", "Żydówka kraśnicka pozywająca Icka Jędrzejowskiego i aresztująca dług u Katarzyny Czystek (1719)", [
    w(33, 1719, "Marianna Moszkowiczowa", "Protestująca", "Protestacja przeciw Ickowi"),
    w(41, 1719, "Marianna Moszkowiczowa", "Aresztująca", "Areszt fl. 11 gr 12 u Katarzyny Czystek"),
])
merge_or_add("Icko", "Jędrzejowski", "", "Kraśnik", "Żyd pozwany przez Mariannę Moszkowiczową (1719)", [w(33, 1719, "Icko Jędrzejowski", "Pozwany", "Protestacja Marianny Moszkowiczowej")])

# Skan 34
merge_or_add("Szymon", "Chróst", "Chróścik?", "Kraśnik", "Pracowity zeznający o wyjeździe wozem z domu Michała Żmigroda (1719)", [w(34, 1719, "Szymon Chróst", "Zeznający", "Zeznanie pod sumieniem")])
merge_or_add("Maciej", "Rutkowski", "", "Kraśnik", "Szlachcic protestujący przeciw Kazimierzowi Kazimierskiemu i o pobicie Skalińskiego (1719)", [
    w(34, 1719, "Nobilis Mathias Rutkowski", "Protestujący", "Protestacja o zniewagę cielesną"),
    w(42, 1719, "D. Mathias Rutkowski", "Protestujący", "Protestacja o pobicie Skalińskiego"),
])
merge_or_add("Kazimierz", "Kazimierski", "", "Kraśnik", "Pozwany przez Macieja Rutkowskiego o zniewagę cielesną (1719)", [w(34, 1719, "Honestus Casimirus Kazimierski", "Pozwany", "Protestacja Rutkowskiego")])

# Skan 35
merge_or_add("Jan", "Kaczorski", "", "Kraśnik", "Aktor w sporze czynszowym przeciw Jakubowi Żywickiemu (1719)", [w(35, 1719, "Jan Kaczorski", "Aktor", "Spór o czynsz za 2 lata")])
merge_or_add("Jakub", "Żywicki", "Rzywicki?", "Kraśnik", "Pozwany o niezapłacony czynsz za 2 lata (1719)", [w(35, 1719, "Jakub Żywicki", "Pozwany", "Spór czynszowy")])
merge_or_add("Mikołaj", "Okoń", "", "Kraśnik", "Pisarz miejski kraśnicki, arbiter i protestant przeciw Kazimierzowi Soleckiemu (1719)", [
    w(35, 1719, "Mikołaj Okoń pisarz", "Arbiter", "Ugoda Jankiewicza z Zagórskim"),
    w(42, 1719, "D. Nicolaus Okoń", "Protestujący", "Protestacja przeciw Soleckiemu"),
])
merge_or_add("Andrzej", "Kędzierski", "", "Kraśnik", "Ławnik kraśnicki, arbiter i deputowany do intromisji (1719)", [
    w(35, 1719, "Andrzej Kędzierski ławnik", "Arbiter", "Ugoda Jankiewicza z Zagórskim"),
    w(45, 1719, "Andrzej Kędzierski ławnik", "Deputowany", "Intromisja Reginy Soleckiej"),
])
merge_or_add("Antoni", "Rzążewski", "", "Kraśnik / Urzędów", "Szlachcic, uczestnik diligentii w sprawie Szymona Frankiewicza (1719)", [w(35, 1719, "J.P. Antoni Rzążewski", "Uczestnik diligentii", "Diligentia z 14 VII 1719")])
merge_or_add("Andrzej", "Prusieński", "", "Urzędów", "Burmistrz urzędowski toczący spór z Szymonem Iwanickim o pograbione suknie na jarmarku kraśnickim (1719)", [
    w(35, 1719, "Andrzej Prusieński burmistrz urzędowski", "Uczestnik diligentii", "Diligentia z 14 VII 1719"),
    w(36, 1719, "P. Andrzej Prusieński burmistrz urzędowski", "Aktor", "Spór o pograbienie na jarmarku"),
    w(37, 1719, "Andrzej Prusieński burmistrz urzędowski", "Pozwany", "Inkwizycja Szymona Iwanickiego"),
    w(38, 1719, "Famatus Andreas Prusieński Consul Urzedoviensis", "Manifestujący", "Manifestacja przeciw Iwanickiemu"),
])
merge_or_add("Jakub", "Kozieł", "", "Urzędów", "Mieszczanin urzędowski obecny przy diligentii (1719)", [w(35, 1719, "Jakub Kozieł mieszczanin urzędowski", "Uczestnik diligentii", "Diligentia z 14 VII 1719")])

# Skan 36
merge_or_add("Stanisław", "Dziwik", "Duwik?", "Wola Jaworowska", "Mieszkaniec Woli Jaworowskiej manifestujący się w sprawie dekretu Ordynacji Zamojskiej (1719)", [w(36, 1719, "Stanisław Dziwik z Woli Jaworowskiej", "Manifestujący", "Manifestacja z 17 VII 1719")])
merge_or_add("Szymon", "Iwanicki", "", "Kraśnik / Urzędów", "Szlachcic w sporze jarmarcznym z burmistrzem urzędowskim Andrzejem Prusieńskim (1719)", [
    w(36, 1719, "P. Szymon Iwanicki", "Pozwany", "Spór o pograbienie na jarmarku"),
    w(37, 1719, "Nobilis Simon Iwanicki", "Manifestujący", "Inkwizycja o sukmany"),
    w(38, 1719, "D. Simon Iwanicki", "Pozwany", "Manifestacja Prusieńskiego"),
])
merge_or_add("Jakub", "Korol", "", "Kraśnik", "Osoba wzmiankowana w sporze Prusieńskiego z Iwanickim (1719)", [w(36, 1719, "Jakub Korol", "Wzmiankowany", "Spór jarmarczny")])
merge_or_add("Rabin", "Synagogi Kraśnickiej", "", "Kraśnik", "Rabin kraśnicki przyaresztowany przez ekonoma Ordynacji Zamojskiej w domu Błażowskiego (1719)", [w(36, 1719, "Rabin Synagogi Kraśnickiej", "Aresztowany", "Areszt z woli Ordynata (NB. Arest Rabina)")])
merge_or_add("(nieznany z imienia)", "Błażowski", "", "Kraśnik", "Właściciel domu, w którym aresztowano Rabina Synagogi Kraśnickiej (1719)", [w(36, 1719, "Pan Błażowski", "Gospodarz domu", "Miejsce aresztu Rabina")])

# Skan 37
merge_or_add("Szymon", "Jachimek", "Jachimiec", "Kraśnik", "Pierwszy świadek w inkwizycji Szymona Iwanickiego przeciw Andrzejowi Prusieńskiemu (1719)", [w(37, 1719, "Szymon Jachimek", "Świadek", "Inkwizycja o sukmany")])
merge_or_add("Szymon", "Janik", "", "Polesie", "Wójt z Polesia, drugi świadek w inkwizycji Szymona Iwanickiego (1719)", [w(37, 1719, "Szymon Janik wójt z Polesia", "Świadek", "Inkwizycja o sukmany")])
merge_or_add("Jan", "Budzisławski", "", "Kraśnik", "Strona komplanacji o rolę z Szymanowskimi (1719)", [w(37, 1719, "Jan Budzisławski", "Strona ugody", "Komplanacja o rolę")])
merge_or_add("Paweł", "Szymanowski", "", "Kraśnik", "Strona komplanacji o rolę z Janem Budzisławskim (1719)", [w(37, 1719, "Paweł Szymanowski", "Strona ugody", "Komplanacja o rolę")])
merge_or_add("Marcin", "Szymanowski", "", "Kraśnik", "Strona komplanacji o rolę z Janem Budzisławskim (1719)", [w(37, 1719, "Marcin Szymanowski", "Strona ugody", "Komplanacja o rolę")])

# Skan 38
merge_or_add("Józef", "Mnich", "Kmieć?", "Kraśnik", "Pozwany przez Szymona Frankiewicza o zniewagę (1719)", [w(38, 1719, "Honestus Josephus Mnich", "Pozwany", "Protestacja Frankiewicza")])
merge_or_add("Stanisław", "Biegaj", "", "Kraśnik", "Mieszczanin manifestujący się przeciw Grzegorzowi Zięciowi (1719)", [w(38, 1719, "Stanisław Biegaj", "Manifestujący", "Manifestacja o dekret")])
merge_or_add("Grzegorz", "Zięć", "", "Kraśnik", "Pozwany w manifestacji Stanisława Biegaja (1719)", [w(38, 1719, "Grzegorz Zięć", "Pozwany", "Manifestacja Biegaja")])
merge_or_add("Mendel", "(Żyd)", "", "Kraśnik / Zamość", "Żyd uczestniczący w sprawie starszych synagogi kraśnickiej (1719)", [w(38, 1719, "Mendel", "Strona", "Sprawa starszych synagogi")])
merge_or_add("Nataniel", "(kupiec zamojski)", "", "Zamość", "Kupiec zamojski w sprawie ze starszymi synagogi kraśnickiej (1719)", [w(38, 1719, "Nataniel kupiec zamojski", "Strona", "Sprawa starszych synagogi")])
merge_or_add("Jakub", "Chróst", "", "Słupie", "Pracowity ze wsi Słupie, któremu dokonano obdukcji ran twarzy (1719)", [w(38, 1719, "Jacobus Chróst de villa Słupie", "Poszkodowany", "Obdukcja ran")])
merge_or_add("Matyjasz", "Dziwak", "", "Kraśnik / Słupie", "Wzmiankowany przy obdukcji ran Jakuba Chrósta (1719)", [w(38, 1719, "Matyjasz Dziwak", "Wzmiankowany", "Obdukcja Chrósta")])

# Skan 39
merge_or_add("Maciej", "Świt", "", "Kraśnik", "Chłop z obdukcją rany na lewej ręce (1719)", [w(39, 1719, "Maciej Świt", "Poszkodowany", "Obdukcja ran")])
merge_or_add("Jakub", "Szaniawski", "Bieniasz?", "Kraśnik", "Żyd protestujący przeciw Maneli Abramowiczowi o pobicie w mieście (1719)", [w(39, 1719, "Jakob Szaniawski", "Protestujący", "Protestacja o pobicie")])
merge_or_add("Manela", "Abramowicz", "", "Kraśnik", "Żyd pozwany przez Jakuba Szaniawskiego o pobicie w mieście (1719)", [w(39, 1719, "Manela Abramowicz", "Pozwany", "Protestacja Szaniawskiego")])
merge_or_add("Kazimierz", "Barankiewicz", "", "Kraśnik", "Mieszczanin w sporze o pograbienie mienia z burmistrzem Soleckim oraz z Lachmanem (1719–1720)", [
    w(39, 1719, "P. Kazimierz Barankiewicz", "Aktor", "Spór z burmistrzem Soleckim"),
    w(40, 1719, "Barankiewicz", "Poszkodowany", "Obdukcja ran"),
    w(42, 1719, "P. Kazimierz Barankiewicz", "Strona ugody", "Kwitacja z Kazimierzem Soleckim"),
    w(50, 1720, "Kazimierz Barankiewicz", "Pozwany", "Sprawa z Lachmanem i Rejzą"),
])
merge_or_add("Łukasz", "Grzegorzyk", "", "Kraśnik", "Współpozwany w sprawie Kazimierza Barankiewicza i poszkodowany w bójce u Józefa Janika (1719)", [w(39, 1719, "Łukasz Grzegorzyk", "Pozwany", "Spór z Barankiewiczem")])
merge_or_add("Wawrzyniec", "Sołtysik", "", "Kraśnik", "Młodszy kraśnicki, współpozwany w sprawie Kazimierza Barankiewicza (1719)", [w(39, 1719, "Wawrzyniec Sołtysik młodszy", "Pozwany", "Spór z Barankiewiczem")])
merge_or_add("Maciej", "Kidry", "Widry", "Kraśnik", "Świadek w inkwizycji Kazimierza Barankiewicza zeznający o bójce dragonów (1719)", [w(39, 1719, "Honestus Mathias Kidry", "Świadek", "Inkwizycja Barankiewicza")])
merge_or_add("Józef", "Janik", "", "Kraśnik", "Żyd, w którego gospodzie doszło do bójki z udziałem dragonów (1719)", [w(39, 1719, "Żyd Józef Janik", "Gospodarz", "Miejsce bójki")])
merge_or_add("Wawrzyniec", "Piwowarski", "", "Kraśnik", "Uczestnik bójki u Żyda Józefa Janika z udziałem dragonów (1719)", [w(39, 1719, "Wawrzyniec Piwowarski", "Wzmiankowany", "Inkwizycja Barankiewicza")])

# Skan 40
merge_or_add("Józef", "Kidry", "Dym?", "Kraśnik", "Mieszczanin protestujący o wyżęcie zboża ze Słodowego i obejmujący ogród od Michała Żmigroda (1719)", [
    w(40, 1719, "N. Josephus Kidry", "Protestujący", "Protestacja o zboże ze Słodowego"),
    w(46, 1719, "Sł. Józef Kidry", "Nabywca / Intromitowany", "Intromisja na ogród"),
])
merge_or_add("(nieznany z nazwiska)", "Lucek", "", "Kraśnik", "Pozwany przez Józefa Kidrego o wyżęcie zboża ze Słodowego (1719)", [w(40, 1719, "N. Lucek", "Pozwany", "Spór o zboże")])
merge_or_add("Józef", "Wilk", "", "Kraśnik", "Mieszczanin w sporach o zboże na Pułanku wójta kraśnickiego i kradzież żyta (1719)", [
    w(40, 1719, "Josephus Wilk", "Protestujący", "Protestacja przeciw Biegajowi"),
    w(44, 1719, "Józef Wilk", "Pozwany", "Protestacja Szymona Matysa"),
    w(47, 1719, "Josephus Wilk", "Protestujący", "Protestacja przeciw Janowi Biesiadzie"),
])
merge_or_add("Szymon", "Biegaj", "", "Kraśnik", "Pozwany przez Józefa Wilka o zniewagę przy zbiorze zboża na Pułanku (1719)", [w(40, 1719, "Simon Biegaj", "Pozwany", "Protestacja Wilka")])
merge_or_add("Kazimierz", "Radosz", "", "Kraśnik", "Mieszczanin protestujący i manifestujący się przeciw Żydowi Jakubowi (1719)", [
    w(40, 1719, "N. Casimirus Radosz", "Protestujący", "Protestacja przeciw Jakubowi"),
    w(46, 1719, "Kazimierz Radosz", "Manifestujący", "Manifestacja o niestawienie do przysięgi"),
])
merge_or_add("Jakub", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki pozywany przez Kazimierza Radosza i Wojciecha Tokarza (1719)", [
    w(40, 1719, "N. Jacobus Żyd", "Pozwany", "Protestacja Radosza"),
    w(46, 1719, "Jakub Żyd", "Pozwany", "Sprawy Radosza i Tokarza"),
])
merge_or_add("Józef", "Radliński", "", "Kraśnik", "Mieszczanin stający przed urzędem 1 IX 1719 (1719)", [w(40, 1719, "Józef Radliński", "Stający", "Wpis z 1 IX 1719")])

# Skan 41
merge_or_add("Jan", "Iwanicki", "", "Kraśnik / Urzędów", "Szlachcic składający 20 fl. do sekwestru u burmistrza Jana Prusieńskiego i manifestujący się o więzienie (1719)", [w(41, 1719, "Jan Iwanicki", "Manifestujący", "Sekwestr i manifestacja")])
merge_or_add("Jan", "Prusieński", "", "Urzędów", "Burmistrz urzędowski przyjmujący 20 fl. do sekwestru od Jana Iwanickiego (1719)", [w(41, 1719, "P. Jan Prusieński burmistrz urzędowski", "Sekwestrator", "Przyjęcie 20 fl.")])
merge_or_add("Jakub", "Kwiatkowski", "", "Urzędów", "Burmistrz urzędowski pozwany w manifestacji Jana Iwanickiego (1719)", [w(41, 1719, "P. Jakub Kwiatkowski burmistrz urzędowski", "Pozwany", "Manifestacja Iwanickiego")])
merge_or_add("Katarzyna", "Czystek", "", "Kraśnik", "Mieszkanka na gruncie Szymona Żmigroda, u której Marianna Moszkowiczowa aresztowała fl. 11 gr 12 (1719)", [w(41, 1719, "Katarzyna Czystek", "Dłużniczka", "Areszt pieniędzy")])
merge_or_add("Szymon", "Żmigrod", "", "Kraśnik", "Właściciel gruntu, na którym mieszkała Katarzyna Czystek (1719)", [w(41, 1719, "Szymon Żmigrod", "Właściciel gruntu", "Wzmianka gruntowa")])
merge_or_add("Jan", "Morzowicz", "Morawiec", "Kraśnik", "Poszkodowany z przeciętą ręką w sporze z Matyjaszem Dragonem i pozwany przez Józefa Macala (1719)", [w(41, 1719, "Jan Morzowicz", "Poszkodowany / Pozwany", "Obdukcja i protestacja")])
merge_or_add("Matyjasz", "Dragon", "", "Kraśnik", "Pozwany przez Jana Morzowicza o zranienie ręki (1719)", [w(41, 1719, "Matyjasz Dragon", "Pozwany", "Obdukcja Morzowicza")])
merge_or_add("Józef", "Macal", "Mąka", "Kraśnik", "Protestujący przeciw Janowi Morzowiczowi o pobicie in facie officii (1719)", [w(41, 1719, "N. Josephus Macal", "Protestujący", "Protestacja o pobicie")])
merge_or_add("Błażej", "Księżyc", "", "Kraśnik", "Uczciwy prowadzący inkwizycję przeciw Janowi Trzaskowskiemu (1719)", [w(41, 1719, "Błażej Księżyc", "Powód", "Inkwizycja z 1719 r.")])
merge_or_add("Jan", "Trzaskowski", "", "Kraśnik", "Pozwany w inkwizycji Błażeja Księżyca (1719)", [w(41, 1719, "Jan Trzaskowski", "Pozwany", "Inkwizycja Księżyca")])
merge_or_add("Stanisław", "Kocon", "", "Kraśnik", "Drugi świadek w inkwizycji Błażeja Księżyca (1719)", [w(41, 1719, "Stanisław Kocon", "Świadek", "Inkwizycja Księżyca")])

# Skan 42
merge_or_add("Krzysztof", "Kwiatkowski", "", "Kraśnik", "Prowadzący inkwizycję przeciw młynarzowi Wawrzyńcowi Kozie, któremu darował przysięgę (1719)", [w(42, 1719, "Pan Krzysztof Kwiatkowski", "Powód", "Inkwizycja przeciw młynarzowi Kozie")])
merge_or_add("Wawrzyniec", "Koza", "", "Kraśnik", "Młynarz pozwany przez Krzysztofa Kwiatkowskiego (1719)", [w(42, 1719, "Wawrzyniec Koza młynarz", "Pozwany", "Darowana przysięga")])
merge_or_add("(nieznany z imienia)", "Skaliński", "", "Kraśnik", "Poszkodowany w pobiciu, o które protestował Maciej Rutkowski (1719)", [w(42, 1719, "Skaliński", "Poszkodowany", "Protestacja Rutkowskiego")])

# Skan 43
merge_or_add("Stanisław", "Balasa", "", "Kraśnik", "Mieszczanin rozliczający 7 grzywien z Żydem Ickiem (1720)", [w(43, 1720, "Stanisław Balasa", "Dłużnik", "Dopisek z 17 I 1720")])
merge_or_add("Icko", "(Żyd)", "", "Kraśnik", "Żyd odbierający 7 grzywien od Stanisława Balasy (1720)", [w(43, 1720, "Icko Żyd", "Wierzyciel", "Dopisek z 17 I 1720")])
merge_or_add("Lejba", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki manifestujący się przeciw Łukaszowi Kołdonowi (1719)", [
    w(43, 1719, "Lejba Moszkowicz", "Manifestujący", "Manifestacja przeciw Kołdonowi"),
    w(44, 1719, "Lejba", "Strona", "Dokończenie zeznań świadków"),
])
merge_or_add("Łukasz", "Kołdon", "", "Kraśnik", "Pozwany w manifestacji Lejby Moszkowicza (1719)", [w(43, 1719, "Łukasz Kołdon", "Pozwany", "Manifestacja Lejby Moszkowicza")])
merge_or_add("Mikołaj", "Grotowski", "", "Kraśnik", "Urodzony, żołnierz zeznający jako świadek w sprawie Lejby Moszkowicza (1719)", [w(43, 1719, "Urodzony Mikołaj Grotowski żołnierz", "Świadek", "Zeznanie w sprawie Lejby")])
merge_or_add("(nieznany z imienia)", "Kamiński", "", "Kraśnik", "Żołnierz zeznający pod przysięgą w sprawie Lejby Moszkowicza (1719)", [w(43, 1719, "Pan Kamiński żołnierz", "Świadek", "Zeznanie w sprawie Lejby")])

# Skan 44
merge_or_add("Michał", "(świadek)", "", "Kraśnik", "Świadek zeznający pod przysięgą w sprawie Lejby (1719)", [w(44, 1719, "P. Michał", "Świadek", "Zeznanie w sprawie Lejby")])
merge_or_add("Kazimierz", "Baran", "Barankiewicz?", "Kraśnik", "Aktor w sporze przeciw burmistrzowi Kazimierzowi Soleckiemu (1719)", [w(44, 1719, "Pan Kazimierz Baran", "Aktor", "Spór z burmistrzem Soleckim")])
merge_or_add("Andrzej", "Boguta", "", "Kraśnik", "Piwowar skazany za warzenie piwa w święto św. Macieja oraz mąż Jadwigi Dzikówny, syn Kazimierza Boguty (1719)", [
    w(44, 1719, "Andrzej Boguta piwowar", "Skazany", "Kara 5 grzywien i 3 dni więzienia"),
    w(45, 1719, "Andrzej Boguta", "Sprzedający", "Sprzedaż domu Reginie Soleckiej"),
    w(46, 1719, "Andrzej Boguta syn Kazimierza", "Syn poszkodowanego", "Instancja o obdukcję ojca"),
])
merge_or_add("Szymon", "Matys", "", "Kraśnik", "Protestujący przeciw Józefowi Wilkowi o sprzątanie zboża na Pułanku (1719)", [w(44, 1719, "Szymon Matys", "Protestujący", "Spór o zboże na Pułanku")])
merge_or_add("Szymon", "Jamika", "", "Wyżnica", "Wójt z Wyżnicy wzmiankowany w sporze o zboże na Pułanku (1719)", [w(44, 1719, "Szymon Jamika wójt z Wyżnicy", "Wzmiankowany", "Spór o zboże na Pułanku")])

# Skan 45
merge_or_add("Jakub", "Opolski", "", "Kraśnik", "Towarzysz Konstantego Kosińskiego protestujący przeciw burmistrzowi Szymonowi Frankiewiczowi o pobicie w gospodzie (1719)", [w(45, 1719, "Jakub Opolski", "Protestujący", "Protestacja o pobicie w gospodzie")])
merge_or_add("Konstanty", "Kosiński", "", "Kraśnik", "Zwierzchnik / towarzysz Jakuba Opolskiego (1719)", [w(45, 1719, "Konstanty Kosiński", "Wzmiankowany", "Wpis Jakuba Opolskiego")])
merge_or_add("Jadwiga", "Dzikówna", "", "Kraśnik", "Żona Andrzeja Boguty sprzedająca dom z chałupą i ogrodem Reginie Soleckiej za 55 złp. (1719)", [w(45, 1719, "Jadwiga Dzikówna", "Sprzedająca", "Sprzedaż domu za 55 złp.")])
merge_or_add("Tomasz", "Kempa", "", "Kraśnik", "Właściciel ogrodu sąsiadującego z posesją sprzedaną Reginie Soleckiej (1719)", [w(45, 1719, "Tomasz Kempa", "Sąsiad", "Granica ogrodu przy drodze na Podlesie")])
merge_or_add("Regina", "Solecka", "", "Kraśnik", "Sławetna nabywająca dom z chałupą i ogrodem od Andrzeja Boguty i Jadwigi Dzikówny za 55 złp. (1719)", [w(45, 1719, "P. Regina Solecka", "Nabywca", "Kupno domu za 55 złp.")])
merge_or_add("Szymon", "Miziołek", "", "Kraśnik", "Poprzedni posiadacz lub sąsiad gruntu przy intromisji Reginy Soleckiej (1719)", [w(45, 1719, "Szymon Miziołek", "Wzmiankowany", "Intromisja Reginy Soleckiej")])

# Skan 46
merge_or_add("Wojciech", "Tokarz", "", "Kraśnik", "Mieszczanin protestujący i pozywający Żyda Jakuba i Jakuba Krótka o najście chałupy (1719)", [w(46, 1719, "Wojciech Tokarz", "Protestujący / Aktor", "Spór o najście i pobicie")])
merge_or_add("Jakub", "Krótek", "", "Kraśnik", "Współpozwany z Żydem Jakubem przez Wojciecha Tokarza (1719)", [w(46, 1719, "Jakub Krótek", "Pozwany", "Spór z Wojciechem Tokarzem")])
merge_or_add("Kazimierz", "Boguta", "", "Kraśnik", "Ojciec Andrzeja Boguty, któremu dokonano obdukcji ran na plecach i ręce (1719)", [w(46, 1719, "N. Casimirus Boguta", "Poszkodowany", "Obdukcja ran")])
merge_or_add("Józef", "Kędzierski", "", "Kraśnik", "Urzędnik miejski obecny przy obdukcji ran Kazimierza Boguty (1719)", [w(46, 1719, "Józef Kędzierski", "Urzędnik", "Obdukcja Kazimierza Boguty")])

# Skan 47
merge_or_add("Jan", "Biesiada", "Biega?", "Kraśnik", "Pozwany przez Józefa Wilka o kradzież żyta (1719)", [w(47, 1719, "N. Joannes Biesiada", "Pozwany", "Protestacja Wilka")])
merge_or_add("Leybuś", "Szynkownik", "", "Kraśnik", "Żyd szynkownik kraśnicki pozywający liniarza Mikołaja Klinowskiego o zły słód i piwo (1719)", [
    w(47, 1719, "Leybuś Szynkownik", "Aktor", "Proces o słód i piwo"),
    w(48, 1719, "Leybuś Szynkownik", "Aktor / Gospodarz", "Wyrok o 2 korce żyta i gospoda"),
])
merge_or_add("Wojciech", "Kotory", "", "Kraśnik", "Pierwszy świadek w procesie Leybusia Szynkownika przeciw Mikołajowi Klinowskiemu (1719)", [w(47, 1719, "Wojciech Kotory", "Świadek", "Proces o słód")])
merge_or_add("Mikołaj", "Klinowski", "", "Kraśnik", "Liniarz pozwany przez Żyda Leybusia o zły słód i zepsute piwo (1719)", [
    w(47, 1719, "Mikołaj Klinowski liniarz", "Pozwany", "Proces o słód"),
    w(48, 1719, "Mikołaj Klinowski", "Skazany", "Nakaz oddania 2 korców dobrego żyta"),
])

# Skan 48
merge_or_add("Józef", "Kordasiewicz", "Kordaszewski?", "Kraśnik", "Pisarz protestujący przeciw Stanisławowi Grymuzie o zniewagę u Żyda Leybusia (1719)", [w(48, 1719, "Józef Kordasiewicz pisarz", "Protestujący", "Protestacja przeciw Grymuzie")])
merge_or_add("Jan", "Kordasiewicz", "", "Kraśnik", "Pisarz miejski przeprowadzający z burmistrzem Szymonem Frankiewiczem rewizję winnic (1719)", [w(48, 1719, "P. Jan Kordasiewicz pisarz", "Rewizor", "Rewizja winnic z 29–31 XII 1719")])

# Skan 49
merge_or_add("Jakub", "Józefowicz", "", "Kraśnik", "Żyd składający przysięgę na rodał w bóżnicy kraśnickiej wraz z ojcem Józefem (1720)", [w(49, 1720, "Jakob Józefowicz", "Przysięgający", "Przysięga z 4 I 1720")])
merge_or_add("Józef", "(Żyd)", "", "Kraśnik", "Ojciec Jakuba Józefowicza składający przysięgę na rodał w bóżnicy kraśnickiej (1720)", [w(49, 1720, "Józef ojciec Jakuba", "Przysięgający", "Przysięga z 4 I 1720")])
merge_or_add("Stanisław", "Zdeb", "", "Kraśnik", "Brat Krzysztofa Zdeba, aktor w sporze przeciw Józefowi Jarzyckiemu o 20 korców żyta (1720)", [w(49, 1720, "Stanisław Zdeb brat Krzysztofa", "Aktor", "Spór o 20 korców żyta")])
merge_or_add("Krzysztof", "Zdeb", "", "Kraśnik", "Brat Stanisława Zdeba (1720)", [w(49, 1720, "Krzysztof Zdeb", "Brat aktora", "Spór o 20 korców żyta")])
merge_or_add("Józef", "Jarzycki", "Zarzycki", "Kraśnik", "Pozwany przez Stanisława Zdeba o 20 korców żyta ozimego (1720)", [w(49, 1720, "Józef Jarzycki", "Pozwany", "Spór o 20 korców żyta")])
merge_or_add("Lachman", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki dochodzący długów od Jakuba Zajączka oraz Barankiewiczów (1720)", [
    w(49, 1720, "Lachman", "Powód", "Kara na Jakuba Zajączka"),
    w(50, 1720, "Lachman", "Aktor", "Spory z Barankiewiczami o długi"),
])
merge_or_add("Jakub", "Zajączek", "", "Kraśnik", "Skazany na 1 grzywnę kary za niestawiennictwo w sprawie Lachmana (1720)", [w(49, 1720, "Jakub Zajączek", "Ukarany", "Kara 1 grzywny")])
merge_or_add("Stanisław", "Bojanowski", "", "Kraśnik", "Szlachcic zapisujący gniadego konia z Żydem Moszkowiczem za fl. 8 na jarmark do Biłgoraja (1720)", [
    w(49, 1720, "P. Stanisław Bojanowski", "Zeznający", "Zapis konia z 12 I 1720"),
    w(50, 1720, "P. Stanisław Bojanowski", "Zeznający", "Dokończenie zapisu (Podole, Boremel)"),
])
merge_or_add("Czarny", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki uczestniczący w zapisie konia ze Stanisławem Bojanowskim (1720)", [w(49, 1720, "Czarny Moszkowicz", "Kontrahent", "Zapis konia na jarmark do Biłgoraja")])

# Skan 50
merge_or_add("(nieznany z imienia)", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki w zapisie konia ze Stanisławem Bojanowskim (1720)", [w(50, 1720, "Żyd Moszkowicz", "Kontrahent", "Dokończenie zapisu z 12 I 1720")])
merge_or_add("Grzegorz", "Bożny", "", "Rzeczyca Ziemiańska", "Świadek z Rzeczycy Ziemiańskiej zeznający o koniu wziętym przez Stanisława Mazurka od Tomasza Zdeba (1720)", [w(50, 1720, "Grzegorz Bożny z Rzeczycy Ziemiańskiej", "Świadek", "Zeznanie z 15 I 1720")])
merge_or_add("Stanisław", "Mazurek", "", "Rzeczyca Ziemiańska", "Mieszkaniec Rzeczycy Ziemiańskiej, który wziął konia od Tomasza Zdeba (1720)", [w(50, 1720, "Stanisław Mazurek z Rzeczycy Ziemiańskiej", "Strona", "Sprawa o konia")])
merge_or_add("Tomasz", "Zdeb", "", "Przedmieście (Kraśnik)", "Mieszkaniec przedmieścia, od którego Stanisław Mazurek wziął konia (1720)", [w(50, 1720, "Tomasz Zdeb z przedmieścia", "Właściciel konia", "Zeznanie Bożnego")])
merge_or_add("Rejza", "(Żydówka)", "", "Kraśnik", "Żona Żyda Lachmana dochodząca długów od Barankiewiczów (1720)", [w(50, 1720, "Rejza", "Aktorka", "Spory z Barankiewiczami")])
merge_or_add("Anna", "Barankiewiczowa", "", "Kraśnik", "Żona podwójciego Jana Barankiewicza pozwana przez Lachmana i Rejzę o dług fl. 3 gr 21 i fl. 2 gr 27 (1720)", [w(50, 1720, "Anna Barankiewiczowa", "Pozwana", "Wyrok o spłatę długu")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

with open("gen_data_j26_part2.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

fieldnames = [
    "Lp",
    "Nazwisko",
    "Imię",
    "Miejsce",
    "Funkcja społeczna / zawód",
    "Skany źródłowe",
    "Zakres lat",
    "Liczba wzmianek",
    "Warianty nazwiska",
]
with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow(fieldnames)
    for p in gen_data:
        writer.writerow([
            p.get("lp", ""),
            p.get("nazwisko", ""),
            p.get("imie", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", ""),
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j26_part2.json ({len(gen_data)} profili) i krasnik_j26_slownik_genealogiczny.csv.")
