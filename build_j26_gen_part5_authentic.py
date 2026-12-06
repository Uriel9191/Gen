import csv
import json

with open("gen_data_j26_part4.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1698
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


# Skan 101–115 (wszyty fascykuł spadkowy 1698–1699 po wójcie Witalisie Taraszkiewiczu)
merge_or_add("Katarzyna", "Nowacka", "", "Urzędów / Kraśnik", "Córka zmarłego wójta Witalisa Taraszkiewicza, żona podwojciego urzędowskiego Wojciecha Nowackiego (1698–1699)", [
    w(101, 1698, "Katarzyna Nowacka", "Powódka", "Sprawa inwentarza po Witalisie Taraszkiewiczu"),
    w(104, 1698, "Katarzyna Nowacka", "Spadkobierczyni", "Podział kotłów między siostrami"),
    w(107, 1699, "Katarzyna Nowacka", "Składająca rachunki", "Wykaz długów i pogrzebu"),
    w(108, 1699, "Katarzyna Nowacka", "Strona", "Protestacja o inwentarz"),
])
merge_or_add("Wojciech", "Nowacki", "", "Urzędów / Kraśnik", "Podwójci urzędowski, mąż Katarzyny Taraszkiewiczówny (Nowackiej) (1698–1699)", [
    w(101, 1698, "Albertus Nowacki Viceadvocatus Urzedoviensis", "Mąż powódki", "Sprawa inwentarza"),
    w(102, 1698, "Albertus Nowacki", "Stający", "Sesja z 12 XII 1698"),
    w(107, 1699, "Wojciech Nowacki podwójci urzędowski", "Mąż spadkobierczyni", "Sesja z 15 I 1699"),
    w(115, 1699, "Wojciech Nowacki", "Strona", "Zamknięcie sprawy spadkowej"),
])
merge_or_add("Witalis", "Taraszkiewicz", "", "Kraśnik", "Zmarły wójt kraśnicki, po którym sporządzono obszerny inwentarz i bilans długów 7702 zł (1698–1699)", [
    w(101, 1698, "Olim famatus Vitalis Taraszkiewicz Advocatus Crasnicensis", "Spadkodawca", "Spisanie inwentarza"),
    w(115, 1699, "Witalis Taraszkiewicz", "Spadkodawca", "Zakończenie sprawy spadkowej"),
])
merge_or_add("Teresa", "Grzymałowska", "", "Kraśnik", "Siostra Katarzyny Nowackiej, żona Wojciecha Grzymałowskiego (1698)", [
    w(101, 1698, "Theresa Grzymałowska", "Pozwana", "Sprawa o inwentarz"),
    w(104, 1698, "Grzymałowska", "Spadkobierczyni", "Podział majątku"),
])
merge_or_add("Adam", "Sokołowicz", "", "Kraśnik", "Burmistrz kraśnicki i opiekun w sprawie spadkowej Taraszkiewicza (1698–1699)", [
    w(101, 1698, "Adamus Sokołowicz Proconsul", "Burmistrz", "Sąd z 11 XII 1698"),
    w(102, 1698, "Adamus Sokołowicz Proconsul", "Burmistrz", "Sąd z 12 XII 1698"),
    w(104, 1698, "P. Sokołowicz opiekun", "Opiekun", "Zakup szuby za 20 zł"),
    w(108, 1699, "Sławetny P. Sokołowicz burmistrz", "Burmistrz", "Sesja z 15 I 1699"),
    w(109, 1699, "Adamus Sokołowicz Proconsul", "Burmistrz / Wierzyciel", "Zeznanie długu 30 zł"),
])
merge_or_add("Jan", "Mazowski", "", "Kraśnik", "Rajca kraśnicki i wierzyciel na 34 zł w masie spadkowej Taraszkiewicza (1698–1699)", [
    w(101, 1698, "Joannes Mazowski", "Rajca", "Sąd z 11 XII 1698"),
    w(102, 1698, "Joannes Mazowski Consul", "Rajca", "Sąd z 12 XII 1698"),
    w(108, 1699, "Jan Mazowski", "Rajca", "Sesja z 15 I 1699"),
    w(109, 1699, "Joannes Mazowski Consul", "Rajca / Wierzyciel", "Zeznanie długu 34 zł"),
])
merge_or_add("Jan", "Barankiewicz", "", "Kraśnik", "Rajca kraśnicki z 1698–1699 r. oraz burmistrz/podwójci w latach 1721–1722 (1698–1722)", [
    w(101, 1698, "Joannes Barankiewicz", "Rajca", "Sąd z 11 XII 1698"),
    w(102, 1698, "Joannes Barankiewicz Consul", "Rajca", "Sąd z 12 XII 1698"),
    w(108, 1699, "Jan Barankiewicz", "Rajca", "Sesja z 15 I 1699"),
    w(109, 1699, "Joannes Barankiewicz Consul", "Rajca", "Sesja z 16 I 1699"),
    w(118, 1721, "Jan Barankiewicz podwójci", "Deputowany", "Intromisja placu przy Bramie Lubelskiej"),
    w(119, 1721, "Jan Barankiewicz", "Deputowany", "Intromisja placu za 100 zł"),
])
merge_or_add("Stanisław", "Solecki", "", "Kraśnik", "Rajca kraśnicki i wierzyciel na 50 zł (1698–1699)", [
    w(101, 1698, "Stanislaus Solecki", "Rajca", "Sąd z 11 XII 1698"),
    w(102, 1698, "Stanislaus Solecki Consul", "Rajca", "Sąd z 12 XII 1698"),
    w(108, 1699, "Stanisław Solecki", "Rajca", "Sesja z 15 I 1699"),
    w(109, 1699, "Pan Solecki", "Wierzyciel", "Dług 50 zł"),
])
merge_or_add("Stanisław", "Serurkiewicz", "", "Kraśnik", "Dawny rajca i ławnik kraśnicki (1698–1699)", [
    w(101, 1698, "Stanislaus Serurkiewicz", "Ławnik / Rajca", "Sąd z 11 XII 1698"),
    w(102, 1698, "Stanislaus Serurkiewicz antiquus Consul", "Dawny rajca", "Sąd z 12 XII 1698"),
    w(109, 1699, "Stanislaus Serurkiewicz", "Ławnik", "Sesja z 16 I 1699"),
])
merge_or_add("Jan", "Chruszczewicz", "", "Kraśnik", "Wójt ordynaryjny kraśnicki i wierzyciel na 140 zł (1698–1699)", [
    w(101, 1698, "Joannes Chruszczewicz Advocatus", "Wójt", "Sąd z 11 XII 1698"),
    w(102, 1698, "Joannes Chruszczewicz Advocatus Ordinarius", "Wójt", "Sąd z 12 XII 1698"),
    w(108, 1699, "Jan Chruszczewicz wójt", "Wójt", "Protestacja o inwentarz"),
    w(109, 1699, "Joannes Chruszczewicz Advocatus", "Wójt", "Sesja z 16 I 1699"),
    w(111, 1699, "Jan Chruszczewicz wójt kraśnicki", "Wierzyciel", "Dług 140 zł"),
])
merge_or_add("Wojciech", "Bąkowski", "", "Kraśnik", "Ławnik kraśnicki (1698)", [w(101, 1698, "Albertus Bąkowski Scabinus", "Ławnik", "Sąd z 11 XII 1698")])
merge_or_add("Paweł", "Słomkowski", "", "Kraśnik", "Podwójci kraśnicki i wierzyciel na 80 zł (1698–1699)", [
    w(102, 1698, "Paulus Słomkowski Viceadvocatus", "Podwójci", "Sąd z 12 XII 1698"),
    w(114, 1698, "P. Słomkowski", "Wierzyciel", "Rozliczenie 80 zł"),
])
merge_or_add("Stanisław", "Grymuza", "", "Kraśnik", "Ławnik i dawny rajca kraśnicki (1698)", [w(102, 1698, "Stanislaus Grymuza antiquus Consul", "Ławnik", "Sąd z 12 XII 1698")])
merge_or_add("Stefan", "Czosłowicz", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1698–1699)", [
    w(102, 1698, "Stephanus Czosłowicz scabinus juratus", "Ławnik", "Sąd z 12 XII 1698"),
    w(109, 1699, "Stephanus Czosłowicz scabinus juratus", "Ławnik", "Sesja z 16 I 1699"),
])
merge_or_add("Wojciech", "Boskowski", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1698)", [w(102, 1698, "Albertus Boskowski scabinus juratus", "Ławnik", "Sąd z 12 XII 1698")])

# Skan 104–105
merge_or_add("(nieznany z imienia)", "Żelazowski", "", "Kraśnik", "Zastawnik sreber po zmarłym wójcie (1698)", [w(104, 1698, "P. Żelazowski", "Wierzyciel / Zastawnik", "Wykup sreber")])
merge_or_add("Kacper", "Krzewski", "", "Kraśnik", "Kontrahent przy wykupie sreber za 300 zł (1698)", [w(104, 1698, "Kacper Krzewski", "Kontrahent", "Wykup kufla i łyżek")])
merge_or_add("(nieznany z imienia)", "Okopiński", "", "Kraśnik / Lublin", "Zakonnik / obdarowany srebrem według inwentarza (1698)", [w(104, 1698, "O. Okopiński", "Obdarowany", "Inwentarz z 12 XII 1698")])
merge_or_add("Szymon", "Kosiński", "", "Kraśnik", "Zakonnik / krewny obdarowany odzieżą po wójcie Taraszkiewiczu (1698)", [w(105, 1698, "O. Szymon Kosiński", "Obdarowany", "Zapis odzieży")])
merge_or_add("Antoni", "Klimecki", "", "Kraśnik", "Wnuk obdarowany w inwentarzu po wójcie Taraszkiewiczu (1698)", [w(105, 1698, "Antoni Klimecki wnuk", "Obdarowany", "Inwentarz z 12 XII 1698")])
merge_or_add("Jan", "Klimecki", "", "Kraśnik", "Wnuk obdarowany w inwentarzu po wójcie Taraszkiewiczu (1698)", [w(105, 1698, "Jan Klimecki", "Obdarowany", "Inwentarz z 12 XII 1698")])
merge_or_add("(nieznany z imienia)", "Opolski", "", "Kraśnik", "Osoba wzmiankowana przy podziale szat po wójcie (1698)", [w(105, 1698, "Opolski", "Wzmiankowany", "Inwentarz z 12 XII 1698")])

# Skan 107–111
merge_or_add("(nieznana z imienia)", "Kasztelanowa Lwowska", "", "Lwów / Kraśnik", "Wierzycielka masy spadkowej na sumę 2400 zł za arendę (1699)", [w(107, 1699, "Jejmość Pani Kasztelanowa Lwowska", "Wierzycielka", "Dług 2400 zł za arendę")])
merge_or_add("(nieznany z imienia)", "Kochanowski", "Sadowski?", "Kraśnik", "Wierzyciel na sumę 1000 zł (1699)", [w(107, 1699, "J.P. Kochanowski", "Wierzyciel", "Dług 1000 zł")])
merge_or_add("(nieznany z imienia)", "Obiecki", "", "Kraśnik", "Wierzyciel na sumę 300 zł za czapki (1699)", [w(107, 1699, "J.P. Obiecki", "Wierzyciel", "Dług 300 zł")])
merge_or_add("(nieznany z imienia)", "Świeciechowski", "", "Świeciechów", "Pleban świeciechowski, wierzyciel na 280 zł (1699)", [w(107, 1699, "J.M.X. Pleban Świeciechowski", "Wierzyciel", "Dług 280 zł")])
merge_or_add("(nieznany z imienia)", "Soroka", "", "Kraśnik", "Mieszczanin kraśnicki, wierzyciel na 90 zł (1699)", [w(108, 1699, "Soroka Kraśnicki", "Wierzyciel", "Dług 90 zł")])
merge_or_add("(nieznany z imienia)", "Boradzyński", "", "Kraśnik", "Wierzyciel na sumę 40 zł (1699)", [w(108, 1699, "J.P. Boradzyński", "Wierzyciel", "Dług 40 zł")])
merge_or_add("(nieznany z imienia)", "Zasłomny", "", "Kraśnik", "Młynarz / wierzyciel z młyna na 50 zł (1699)", [w(108, 1699, "Zasłomny z młyna", "Wierzyciel", "Dług 50 zł")])
merge_or_add("(nieznany z imienia)", "Czalski", "", "Kraśnik", "Wierzyciel na 24 zł według testamentu (1699)", [w(108, 1699, "Pan Czalski", "Wierzyciel", "Dług 24 zł")])
merge_or_add("(nieznany z imienia)", "Guch", "", "Kraśnik", "Wierzyciel od browaru na sumę 80 zł (1699)", [w(108, 1699, "P. Guch", "Wierzyciel", "Dług 80 zł")])
merge_or_add("Szaj", "(Żyd)", "", "Kraśnik", "Żyd wierzyciel za łój na sumę 60 zł (1699)", [w(108, 1699, "Szaj Żyd", "Wierzyciel", "Dług 60 zł")])
merge_or_add("(nieznany z imienia)", "Gorajski", "", "Kraśnik", "Żyd wierzyciel za mięso na sumę 60 zł (1699)", [w(108, 1699, "Gorajski Żyd", "Wierzyciel", "Dług 60 zł")])
merge_or_add("Abram", "(Żyd)", "", "Kraśnik", "Żyd wierzyciel na 7 zł (1699)", [w(108, 1699, "Abram Żyd", "Wierzyciel", "Dług 7 zł")])
merge_or_add("Wojciech", "Grzymałowski", "", "Kraśnik", "Ławnik, deputat Trybunału Miast Państwa Zamojskiego i mąż Teresy Taraszkiewiczówny (1698–1699)", [
    w(108, 1699, "Wojciech Grzymałowski", "Strona", "Protestacja o inwentarz"),
    w(109, 1699, "Pan Grzymałowski", "Wierzyciel", "Dług 400 zł z Mrożkówną"),
    w(110, 1699, "P. Grzymałowski", "Wierzyciel", "Rozliczenie 300 zł"),
    w(114, 1698, "P. Grzymałowski", "Wierzyciel", "Rozliczenie 300 zł"),
    w(115, 1699, "Wojciech Grzymałowski ławnik i deputat", "Strona", "Zamknięcie sprawy spadkowej"),
])
merge_or_add("Chaim", "(Żyd)", "", "Kraśnik", "Obywatel kraśnicki, wierzyciel oraz arendarz/kupiec w latach 1699–1722 (1699–1722)", [
    w(109, 1699, "Żyd Chaim obywatel kraśnicki", "Wierzyciel", "Rozliczenie 86 zł 6 gr"),
    w(116, 1721, "Niewierny Chaim", "Pozwany", "Inkwizycja o odpieczętowanie sklepu"),
    w(117, 1722, "Chaim", "Karczmarz", "Miejsce bójki z 6 V 1722"),
    w(118, 1721, "Chaim handlowy", "Nabywca", "Intromisja placu za 250 złp."),
    w(119, 1721, "Chaim", "Wzmiankowany", "Taksa zboża z 23 III 1721"),
])
merge_or_add("Lejzor", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki, odbiorca 30 fl. na rzecz Reformatów (1699)", [w(109, 1699, "Lejzor Żyd", "Odbiorca", "Rozliczenie 30 fl.")])
merge_or_add("Józef", "Macalski", "", "Kraśnik", "Wierzyciel na sumę 30 fl. (1699)", [w(109, 1699, "Józef Macalski", "Wierzyciel", "Dług 30 fl.")])
merge_or_add("Grzegorz", "Bożny", "", "Kraśnik", "Wierzyciel za mięso na 15 zł (1699)", [w(109, 1699, "Grzegorz Bożny", "Wierzyciel", "Dług 15 zł")])
merge_or_add("Mateusz", "Mogielski", "", "Kraśnik", "Wierzyciel na 25 zł (1699)", [w(109, 1699, "Mateusz Mogielski", "Wierzyciel", "Dług 25 zł")])
merge_or_add("Kazimierz", "Szewc", "", "Kraśnik", "Rzemieślnik, wierzyciel za robotę na 15 zł (1699)", [w(109, 1699, "Kazimierz za robotę", "Wierzyciel", "Dług 15 zł")])
merge_or_add("Wojciech", "Czosłowicz", "", "Kraśnik", "Wierzyciel na 50 zł (1699)", [w(109, 1699, "Wojciech Czosłowicz", "Wierzyciel", "Dług 50 zł")])
merge_or_add("Piotr", "Oleszyński", "", "Kraśnik", "Wierzyciel na 15 zł (1699)", [w(109, 1699, "Piotr Oleszyński", "Wierzyciel", "Dług 15 zł")])
merge_or_add("(nieznany z imienia)", "Sadowski", "", "Kraśnik", "Ksiądz proboszcz kraśnicki, wierzyciel na 20 zł (1699)", [w(109, 1699, "Ks. Sadowski proboszcz kraśnicki", "Wierzyciel", "Dług 20 zł")])
merge_or_add("Barbara", "Mrożkówna", "", "Kraśnik", "Współwierzycielka na sumę 400 zł (1699)", [w(109, 1699, "Barbara Mrożkówna", "Wierzycielka", "Dług 400 zł")])
merge_or_add("Jan", "Wronowski", "", "Kraśnik", "Wierzyciel na sumy 373 zł i 200 zł (1699)", [w(110, 1699, "Jan Wronowski", "Wierzyciel", "Długi 373 zł i 200 zł")])
merge_or_add("Jan", "Pruszkowicz", "", "Kraśnik", "Wierzyciel na sumę 40 zł (1699)", [w(110, 1699, "Jan Pruszkowicz", "Wierzyciel", "Dług 40 zł")])
merge_or_add("(nieznany z imienia)", "Mikłaszewicz", "", "Kraśnik", "Wierzyciel za wino na sumę 20 zł (1699)", [w(110, 1699, "P. Mikłaszewicz", "Wierzyciel", "Dług 20 zł za wino")])
merge_or_add("(nieznany z imienia)", "Koźmiński", "", "Kraśnik", "Strona rozliczenia sądowego na 150 zł (1699)", [w(110, 1699, "P. Koźmiński", "Strona", "Rozliczenie 150 zł")])
merge_or_add("(nieznany z imienia)", "Choranicki", "", "Kraśnik", "Wierzyciel na sumę 250 zł (1699)", [w(110, 1699, "P. Choranicki", "Wierzyciel", "Dług 250 zł")])
merge_or_add("(nieznany z imienia)", "Modliborski", "", "Modliborzyce", "Ksiądz pleban modliborski, wierzyciel na 400 zł (1699)", [w(110, 1699, "Ks. Pleban Modliborski", "Wierzyciel", "Dług 400 zł")])
merge_or_add("(nieznany z imienia)", "Stadnicki", "", "Kraśnik", "Szlachcic, wierzyciel na sumę 500 zł (1699)", [w(110, 1699, "J.P. Stadnicki", "Wierzyciel", "Dług 500 zł")])
merge_or_add("Andrzej", "Boryszowski", "", "Kraśnik", "Wierzyciel na 40 talarów (90 zł) w 1699 r. oraz dzierżawca klucza kraśnickiego w 1721 r. (1699–1721)", [
    w(110, 1699, "P. Boryszowski", "Wierzyciel", "Dług 40 talarów"),
    w(118, 1721, "Andrzej Boryszowski", "Dzierżawca", "Konsens na plac Żmigrodzki"),
])
merge_or_add("(nieznany z imienia)", "Świderski", "", "Kraśnik", "Wierzyciel na sumę 100 zł (1699)", [w(111, 1699, "J.P. Świderski", "Wierzyciel", "Dług 100 zł")])
merge_or_add("(nieznany z imienia)", "Bronic", "", "Lublin", "Wierzyciel z Lublina na sumę 130 zł (1699)", [w(111, 1699, "J.P. Bronic z Lublina", "Wierzyciel", "Dług 130 zł")])
merge_or_add("Jan", "Chmielowski", "", "Kraśnik", "Wierzyciel na sumę 60 zł (1699)", [w(111, 1699, "Jan Chmielowski", "Wierzyciel", "Dług 60 zł")])
merge_or_add("Jan", "Laskowski", "", "Kraśnik", "Wierzyciel na 700 zł po Stanisławie Dąbrowskim (1699)", [w(111, 1699, "Jan Laskowski", "Wierzyciel", "Dług 700 zł")])
merge_or_add("Stanisław", "Dąbrowski", "", "Kraśnik", "Zmarły wierzyciel, którego dług 700 zł przeszedł na Jana Laskowskiego (1699)", [w(111, 1699, "Nieboszczyk Stanisław Dąbrowski", "Zmarły wierzyciel", "Dług 700 zł")])

# Skan 114–115
merge_or_add("(nieznany z imienia)", "Bratkowski", "", "Lublin", "Wierzyciel z Lublina na sumę 300 zł (1698)", [w(114, 1698, "P. Bratkowski w Lublinie", "Wierzyciel", "Rozliczenie 300 zł")])
merge_or_add("(nieznany z imienia)", "Dubetowski", "", "Kraśnik", "Wierzyciel na sumę 310 zł (1698)", [w(114, 1698, "Dubetowski", "Wierzyciel", "Rozliczenie 310 zł")])
merge_or_add("Teresa", "Taraszkiewiczówna", "", "Kraśnik", "Spadkobierczyni po wójcie Witalisie Taraszkiewiczu (1699)", [w(115, 1699, "Teresa Taraszkiewiczówna", "Spadkobierczyni", "Sesja z 16 VI 1699")])
merge_or_add("Walenty", "Samoszkowicz", "", "Kraśnik", "Wójt ordynaryjny kraśnicki (1699)", [w(115, 1699, "Walenty Samoszkowicz wójt ordynaryjny", "Wójt", "Sesja z 16 VI 1699")])
merge_or_add("Jan Paweł", "Mrozowski", "", "Kraśnik", "Uczestnik ugody spadkowej Taraszkiewiczów (1699)", [w(115, 1699, "Jan Paweł Mrozowski", "Strona", "Sesja z 16 VI 1699")])
merge_or_add("Bartłomiej", "Taraszkiewicz", "", "Kraśnik", "Krewny i uczestnik sprawy spadkowej po Witalisie Taraszkiewiczu (1699)", [w(115, 1699, "Bartłomiej Taraszkiewicz", "Strona", "Sesja z 16 VI 1699")])
merge_or_add("Katarzyna", "Taraszkiewiczówna", "", "Kraśnik / Urzędów", "Córka wójta Witalisa Taraszkiewicza, żona Wojciecha Nowackiego (1699)", [w(115, 1699, "Katarzyna Taraszkiewiczówna", "Spadkobierczyni", "Sesja z 16 VI 1699")])

# Skan 116–125 (1721–1722)
merge_or_add("Lejbuś", "Chaimowicz", "", "Kraśnik", "Syn Chaima pozwany o odpieczętowanie sklepu (1721)", [w(116, 1721, "Lejbuś syn Chaima", "Pozwany", "Inkwizycja z 1721 r.")])
merge_or_add("Antoni", "Nowacki", "", "Kraśnik", "Świadek zeznający w sprawie odpieczętowania sklepu Chaima (1721)", [w(116, 1721, "Antoni Nowacki", "Świadek", "Inkwizycja z 1721 r.")])
merge_or_add("(nieznany z imienia)", "Kulski", "", "Kraśnik", "Sługa Pana Dzierżawcy obecny przy pieczętowaniu sklepu (1721)", [w(116, 1721, "P. Kulski sługa", "Sługa dzierżawcy", "Inkwizycja z 1721 r.")])
merge_or_add("Tomasz", "Wiardowski", "", "Kraśnik", "Ksiądz kanonik regularny reguły św. Augustyna protestujący przeciw Adamowi Sokołowiczowi (1722)", [w(116, 1722, "Ks. Tomasz Wiardowski kanonik regularny", "Protestujący", "Protestacja z 14 IV 1722")])
merge_or_add("Adam", "Sokołowicz", "", "Kraśnik", "Pozwany przez ks. Tomasza Wiardowskiego o dawny dług i zniewagę (1722)", [w(116, 1722, "P. Adam Sokołowicz", "Pozwany", "Protestacja z 14 IV 1722")])
merge_or_add("Matyjasz", "Kidacz", "Kidry", "Kraśnik", "Protestujący przeciw Janowi Bieńkowi o pobicie w gospodzie (1722)", [w(116, 1722, "Matyjasz Kidacz", "Protestujący", "Protestacja z 14 IV 1722")])
merge_or_add("Jan", "Bieniek", "Gniec", "Kraśnik", "Pozwany przez Matyjasza Kidacza o pobicie w gospodzie (1722)", [w(116, 1722, "Jan Bieniek", "Pozwany", "Protestacja z 14 IV 1722")])
merge_or_add("Paweł", "Kudrel", "", "Kraśnik", "Przedmieszczanin sprzedający rolę Kudrelowską Józefowi Zardzikowi za 55 złp. (1722)", [w(117, 1722, "Paweł Kudrel", "Sprzedający", "Sprzedaż roli za 55 złp.")])
merge_or_add("Józef", "Zardzik", "", "Kraśnik", "Nabywca roli Kudrelowskiej za 55 złp. (1722)", [w(117, 1722, "Józef Zardzik", "Nabywca", "Kupno roli za 55 złp.")])
merge_or_add("Stanisław", "Pękalski", "", "Kraśnik", "Sąsiad roli Kudrelowskiej (1722)", [w(117, 1722, "Stanisław Pękalski", "Sąsiad", "Granica roli Kudrelowskiej")])
merge_or_add("Stanisław", "Zielionek", "", "Kraśnik", "Przedmieszczanin z Zarzecza, sąsiad, deputowany do pomiaru ról oraz uczestnik sporów z Zardzikiem (1722)", [
    w(117, 1722, "Stanisław Zielionek", "Sąsiad", "Granica roli Kudrelowskiej"),
    w(121, 1722, "Stanisław Zielionek", "Protestujący", "Protestacja o zarzut czarów"),
    w(123, 1722, "Stanisław Zielionek z Zarzecza", "Deputowany / Aktor", "Pomiar ról i spór z Zardzikiem"),
    w(125, 1722, "Stanisław Zielionek", "Strona", "Spór z Zardzikiem"),
])
merge_or_add("Stanisław", "Biegaj", "", "Kraśnik", "Sąsiad roli Kudrelowskiej oraz protestant przeciw Marcinowi Kempie (1722)", [
    w(117, 1722, "Stanisław Biegaj", "Sąsiad", "Granica roli Kudrelowskiej"),
    w(120, 1722, "Stanisław Biegaj", "Protestujący", "Protestacja przeciw Kempie"),
])
merge_or_add("Szymon", "Frankiewicz", "", "Kraśnik", "Burmistrz kraśnicki, sąsiad i deputowany do pomiaru ról (1722)", [
    w(117, 1722, "Szymon Frankiewicz", "Sąsiad", "Granica roli Kudrelowskiej"),
    w(123, 1722, "Szymon Frankiewicz burmistrz", "Deputowany", "Pomiar roli Ryczywołkowskiej"),
])
merge_or_add("Jan", "Kudrel", "", "Kraśnik", "Krewny Pawła Kudrela otrzymujący 12 zł ze sprzedaży roli (1722)", [w(117, 1722, "Jan Kudrel", "Odbiorca", "Sprzedaż roli Kudrelowskiej")])
merge_or_add("Sobestyjan", "Kudrel", "", "Kraśnik", "Krewny Pawła Kudrela otrzymujący 12 zł ze sprzedaży roli (1722)", [w(117, 1722, "Sobestyjan Kudrel", "Odbiorca", "Sprzedaż roli Kudrelowskiej")])
merge_or_add("Wawrzyniec", "Polaskiewicz", "", "Kraśnik", "Rezydent kraśnicki obecny przy intromisjach i sprzedaży roli (1721–1722)", [
    w(117, 1722, "Wawrzyniec Polaskiewicz rezydent", "Rezydent", "Targ roli Kudrelowskiej"),
    w(118, 1721, "Wawrzyniec Polaskiewicz rezydent", "Deputowany", "Intromisja placu za 250 złp."),
])
merge_or_add("Grzegorz", "Lisiecki", "", "Kraśnik", "Pracowity prowadzący inkwizycję przeciw Janowi Stefaniakowi (1722)", [w(117, 1722, "Grzegorz Lisiecki", "Powód", "Inkwizycja z 6 V 1722")])
merge_or_add("Jan", "Stefaniak", "", "Kraśnik", "Pozwany przez Grzegorza Lisieckiego o bójkę w karczmie Chaima (1722)", [w(117, 1722, "Jan Stefaniak", "Pozwany", "Inkwizycja z 6 V 1722")])
merge_or_add("Mikołaj", "Rzepa", "", "Budzyń", "Wójt ze wsi Budzynia, pierwszy świadek w inkwizycji Grzegorza Lisieckiego (1722)", [w(117, 1722, "Mikołaj Rzepa wójt ze wsi Budzynia", "Świadek", "Inkwizycja z 6 V 1722")])
merge_or_add("Szymon", "Magieluk", "", "Kraśnik", "Sługa miejski, drugi świadek w inkwizycji Grzegorza Lisieckiego (1722)", [w(117, 1722, "Szymon Magieluk sługa miejski", "Świadek", "Inkwizycja z 6 V 1722")])

# Skan 118–119
merge_or_add("Lejba", "Ickowicz", "", "Kraśnik", "Żyd sprzedający plac Żmigrodzki przy Bramie Lubelskiej za 250 złp. (1721)", [w(118, 1721, "Lejba Ickowicz", "Sprzedający", "Sprzedaż placu za 250 złp.")])
merge_or_add("Szmul", "Kopłowicz", "", "Wilkołaz", "Arendarz wilkołaski wymieniony w konsensie dzierżawcy na plac Żmigrodzki (1721)", [w(118, 1721, "Szmul Kopłowicz arendarz wilkołaski", "Nabywca", "Konsens z 15 III 1721")])
merge_or_add("Samuel", "Kopłowicz", "", "Wilkołaz / Kraśnik", "Arendarz nabywający plac przy Bramie Lubelskiej za 250 złp. (1721)", [w(118, 1721, "Samuel Kopłowicz arendarz", "Nabywca", "Intromisja z 18 III 1721")])
merge_or_add("Kasper", "Frankiewicz", "", "Kraśnik", "Pisarz miejski uczestniczący w intromisjach placów (1721)", [
    w(118, 1721, "Kasper Frankiewicz pisarz", "Pisarz / Deputowany", "Intromisja placu za 250 złp."),
    w(119, 1721, "Kasper Frankiewicz pisarz", "Pisarz / Deputowany", "Intromisja placu za 100 zł"),
])
merge_or_add("Tomasz", "Biesiek", "", "Urzędów", "Mieszczanin urzędowski protestujący przeciw Janowi Lisieckiemu (1721)", [w(118, 1721, "Tomasz Biesiek mieszczanin urzędowski", "Protestujący", "Protestacja z 18 III 1721")])
merge_or_add("Jan", "Lisiecki", "", "Kraśnik", "Pozwany przez Tomasza Biesieka o napaść przed domem burmistrzowskim (1721)", [w(118, 1721, "Jan Lisiecki", "Pozwany", "Protestacja Biesieka")])
merge_or_add("Matyjasz", "Maziarczyk", "", "Kraśnik", "Protestujący przeciw liniarzowi Stanisławowi Balasie o pobicie (1721)", [w(119, 1721, "Matyjasz Maziarczyk", "Protestujący", "Protestacja z 22 III 1721")])
merge_or_add("Stanisław", "Balasa", "", "Kraśnik", "Liniarz pozwany przez Matyjasza Maziarczyka o pobicie (1721)", [w(119, 1721, "Stanisław Balasa liniarz", "Pozwany", "Protestacja z 22 III 1721")])
merge_or_add("Szymon", "Rybak", "", "Kraśnik", "Osoba wzmiankowana przy marcowej taksie zboża (1721)", [w(119, 1721, "Szymon Rybak", "Wzmiankowany", "Taksa z 23 III 1721")])
merge_or_add("Tomasz", "Mazurek", "", "Wola", "Mieszkaniec Woli wzmiankowany przy taksie zboża (1721)", [w(119, 1721, "Tomasz Mazurek z Woli", "Wzmiankowany", "Taksa z 23 III 1721")])
merge_or_add("(nieznany z imienia)", "Jarosławski", "", "Kraśnik", "Właściciel domu na rogu przy intromisji placu za 100 zł (1721)", [w(119, 1721, "P. Jarosławski", "Sąsiad", "Intromisja z 24 III 1721")])
merge_or_add("Matyjasz", "Zagórski", "", "Kraśnik", "Ławnik kraśnicki obecny przy intromisji placu za 100 zł (1721)", [w(119, 1721, "Matyjasz Zagórski ławnik", "Deputowany", "Intromisja z 24 III 1721")])
merge_or_add("Szymon", "Miziołek", "", "Kraśnik", "Sługa miejski asystujący przy intromisji placu za 100 zł (1721)", [w(119, 1721, "Szymon Miziołek sługa", "Sługa miejski", "Intromisja z 24 III 1721")])

# Skan 120–125
merge_or_add("Szymon", "Trzaskowski", "", "Kraśnik", "Aktor wygrywający sprawę przeciw Andrzejowi Bogucie o 3 kopy tatarki (1722)", [w(120, 1722, "Szymon Trzaskowski", "Aktor", "Spór o 3 kopy tatarki")])
merge_or_add("Andrzej", "Boguta", "", "Kraśnik", "Przedmieszczanin w sporach o 3 kopy tatarki i krowę za 24 zł dla Babek Szpitalnych (1722)", [
    w(120, 1722, "Andrzej Boguta", "Pozwany", "Spór o 3 kopy tatarki"),
    w(123, 1722, "Andrzej Boguta", "Pozwany", "Sprawa Babek Szpitalnych"),
    w(124, 1722, "Andrzej Boguta przedmieszczanin", "Pozwany", "Wyrok o zł 24"),
])
merge_or_add("Majer", "Skotnik", "", "Kraśnik", "Przedstawiciel synagogi kraśnickiej zeznający o tygodniowej składce 10 fl. (1722)", [w(120, 1722, "Majer Skotnik z synagogi kraśnickiej", "Zeznający", "Zeznanie z 12 XI 1722")])
merge_or_add("Lewek", "Jarosławski", "", "Kraśnik", "Żyd protestujący o zagrabienie rzeczy na jarmarku (1722)", [w(120, 1722, "Lewek Jarosławski", "Protestujący", "Protestacja z 16 XI 1722")])
merge_or_add("Kazimierz", "Solecki", "", "Kraśnik", "Rezydent kraśnicki oraz pozwany przez cech szewski (1722)", [
    w(120, 1722, "Kazimierz Solecki rezydent", "Rezydent", "Protestacja Jarosławskiego"),
    w(122, 1722, "Kazimierz Solecki", "Pozwany", "Protestacja cechu szewskiego"),
])
merge_or_add("Marcin", "Kempa", "", "Kraśnik", "Pozwany przez Stanisława Biegaja o zniewagę publiczną (1722)", [w(120, 1722, "Marcin Kempa", "Pozwany", "Protestacja Biegaja")])
merge_or_add("Wojciech", "Zardzik", "", "Kraśnik", "Pozwany przez Stanisława Zielonka o oskarżanie o czary i zabranie przędziwa (1722)", [
    w(121, 1722, "Wojciech Zardzik", "Pozwany", "Protestacja Zielonka"),
    w(123, 1722, "Wojciech Zardzik", "Pozwany", "Dylacja na świadków"),
    w(125, 1722, "Wojciech Zardzik", "Strona", "Spór z Zielonkiem"),
])
merge_or_add("Teresa", "Nowakowa", "", "Kraśnik", "Protestująca przeciw Kazimierzowi Tokarzowi i zięciowi Stasicowemu o pobicie (1722)", [w(121, 1722, "Teresa Nowakowa", "Protestująca", "Protestacja z 19 XI 1722")])
merge_or_add("Kazimierz", "Tokarz", "", "Kraśnik", "Syn Jędrzeja Tokarza pozwany przez Teresę Nowakową (1722)", [w(121, 1722, "Kazimierz syn Jędrzeja Tokarza", "Pozwany", "Protestacja Nowakowej")])
merge_or_add("Jędrzej", "Tokarz", "", "Kraśnik", "Ojciec Kazimierza Tokarza (1722)", [w(121, 1722, "Jędrzej Tokarz", "Ojciec pozwanego", "Protestacja Nowakowej")])
merge_or_add("(nieznany z imienia)", "Stasic", "", "Kraśnik", "Teść zięcia współpozwanego przez Teresę Nowakową (1722)", [w(121, 1722, "Stasic", "Teść pozwanego", "Protestacja Nowakowej")])
merge_or_add("Łukasz", "Wieczorkowicz", "", "Kraśnik", "Starszy cechu szewskiego protestujący przeciw Kazimierzowi Soleckiemu (1722)", [w(122, 1722, "Łukasz Wieczorkowicz starszy cechu szewskiego", "Protestujący", "Protestacja cechu szewskiego")])
merge_or_add("Lachman", "Słomowicz", "", "Kraśnik", "Żyd wygrywający spór o dług zł 12/13 i owies zł 8 z Jakubem Zyskiem (1722)", [w(122, 1722, "Lachman Słomowicz", "Aktor", "Wyrok z 27 XI 1722")])
merge_or_add("Jakub", "Zysk", "", "Kraśnik", "Ławnik kraśnicki, deputowany do pomiaru ról i pozwany przez Lachmana Słomowicza (1722)", [
    w(122, 1722, "Sławetny Jakub Zysk", "Pozwany", "Wyrok o dług"),
    w(123, 1722, "Jakub Zysk ławnik", "Deputowany", "Pomiar ról na Zarzeczu"),
])
merge_or_add("Izrael", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki, u którego mieszkali uczestnicy rozliczenia za owies (1722)", [w(122, 1722, "Izrael", "Gospodarz", "Sprawa Słomowicza z Zyskiem")])
merge_or_add("Lachman", "Jakubowicz", "", "Kraśnik", "Żyd cyrulik kraśnicki dochodzący zapłaty 36 zł za leczenie nogi (1722)", [
    w(123, 1722, "Lachman Jakubowicz", "Powód", "Kara na Wawrzyńca Janka"),
    w(125, 1722, "Lachman Jakubowicz cyrulik", "Aktor", "Wyrok o honorarium lekarskie"),
])
merge_or_add("Wawrzyniec", "Janek", "", "Kraśnik", "Ukarany 1 grzywną na instancję Lachmana Jakubowicza (1722)", [w(123, 1722, "Wawrzyniec Janek", "Ukarany", "Kara 1 grzywny")])
merge_or_add("Paweł", "Wiatrowicz", "", "Zarzecze (Kraśnik)", "Przedmieszczanin, na rzecz którego wymierzono rolę Ryczywołkowską i Jazorykowską (1722)", [w(123, 1722, "Paweł Wiatrowicz", "Wnioskodawca", "Pomiar ról")])
merge_or_add("(nieznana z imienia)", "Amornowa", "", "Kraśnik", "Poszkodowana z obdukcją ran ręki, łopatki i biodra (1722)", [w(124, 1722, "H. Amornowa", "Poszkodowana", "Obdukcja z 4 XII 1722")])
merge_or_add("Stanisław", "Dudzik", "", "Kraśnik", "Sprawca pobicia Amornowej (1722)", [w(124, 1722, "Stanisław Dudzik", "Sprawca", "Obdukcja Amornowej")])
merge_or_add("Jan", "Kordasowski", "Kordasiewicz", "Kraśnik", "Protestujący przeciw Franciszkowi Sokołowiczowi i Andrzejowi Śmigurze (1722)", [w(124, 1722, "Pan Jan Kordasowski", "Protestujący", "Protestacja z 4 XII 1722")])
merge_or_add("Franciszek", "Sokołowicz", "", "Kraśnik", "Pozwany przez Jana Kordasowskiego (1722)", [w(124, 1722, "Franciszek Sokołowicz", "Pozwany", "Protestacja z 4 XII 1722")])
merge_or_add("Andrzej", "Śmigura", "", "Kraśnik", "Współpozwany przez Jana Kordasowskiego (1722)", [w(124, 1722, "Andrzej Śmigura", "Pozwany", "Protestacja z 4 XII 1722")])
merge_or_add("Wawrzyniec", "Pękalka", "Janek", "Kraśnik", "Pacjent cyrulika Lachmana Jakubowicza zobowiązany do zapłaty za leczenie nogi (1722)", [w(125, 1722, "Wawrzyniec Pękalka", "Pozwany", "Wyrok z 4 XII 1722")])
merge_or_add("Jan", "Owczarz", "", "Kraśnik", "Mąż Anny Wilczyńskiej zawierający kwitację długu 156 zł z Wolakami (1722)", [w(125, 1722, "Jan Owczarz", "Strona kwitacji", "Kwitacja z 4 XII 1722")])
merge_or_add("Anna", "Wilczyńska", "", "Kraśnik", "Żona Jana Owczarza przy kwitacji długu 156 zł (1722)", [w(125, 1722, "Anna Wilczyńska", "Strona kwitacji", "Kwitacja z 4 XII 1722")])
merge_or_add("Katarzyna", "Wolakowa", "", "Kraśnik", "Wdowa kwitująca dług 156 zł wraz z synem Michałem (1722)", [w(125, 1722, "Katarzyna Wolakowa wdowa", "Strona kwitacji", "Kwitacja z 4 XII 1722")])
merge_or_add("Michał", "Wolak", "", "Kraśnik", "Syn Katarzyny Wolakowej przy kwitacji 156 zł (1722)", [w(125, 1722, "Michał Wolak", "Strona kwitacji", "Kwitacja z 4 XII 1722")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

with open("gen_data_j26_part5.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part5.json ({len(gen_data)} profili) i krasnik_j26_slownik_genealogiczny.csv.")
