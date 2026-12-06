import csv
import json

with open("gen_data_j25_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

# Aktualizacja rekordu ks. Malachiasza Nichnowskiego (zidentyfikowanego na skanie #38, wcześniej jako Walenty Malaczewski na #10)
for p in gen_data:
    if p["imie"] == "Walenty" and p["nazwisko"] == "Malaczewski":
        p["imie"] = "Malachiasz"
        p["nazwisko"] = "Nichnowski"
        p["wariant_nazwiska"] = "Malaczewski?, Malarz?"
        p["funkcja"] = "Ksiądz kanonik regularny laterański, prowizor czynszów kościoła parafialnego kraśnickiego (1689)"

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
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
        min_rok = years[0] if years else 1689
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
    ("Bartłomiej", "Witobek", "Wilobek?", "Kraśnik", "Młynarz grobelny pobity i znieważony przez własnego syna Adama (1689)", [
        w(26, 1689, "Pan Bartłomiey Witobek [Wilobek?] Młynarz Grobelny", "Poszkodowany / Młynarz", "Obdukcja z 21 III 1689")
    ]),
    ("Adam", "Witobek", "Wilobek?", "Kraśnik", "Syn młynarza Bartłomieja Witobka oskarżony o pobicie ojca na drodze (1689)", [
        w(26, 1689, "Adam Witobek syn Bartłomieja", "Obwiniony", "Obdukcja z 21 III 1689")
    ]),
    ("Józef", "Kowal", "", "Kraśnik", "Powód przeciw Wojciechowi Biegajowi o 24 gr należności młynarskiej (1689)", [
        w(26, 1689, "H. Iosephus Kowal", "Powód", "Dekret z 21 III 1689")
    ]),
    ("Wojciech", "Biegaj", "Biegay", "Kraśnik", "Pozwany przez Józefa Kowala o 24 gr (1689)", [
        w(26, 1689, "H. Albertus Biegay", "Pozwany", "Dekret z 21 III 1689")
    ]),
    ("Marcin", "Badzik", "Badziak?", "Kraśnik", "Powód przeciw Tomaszowi Bębikowi o niedokonanie zlecenia do Lublina (1689)", [
        w(26, 1689, "H. Martinus Badzik [Badziak?]", "Powód", "Sprawa z 21 III 1689")
    ]),
    ("Tomasz", "Bębik", "Bebik?", "Kraśnik", "Pozwany przez Marcina Badzika o 1 zł za sprawę lubelską (1689)", [
        w(26, 1689, "H. Thomas Bębik [Bebik?]", "Pozwany", "Sprawa z 21 III 1689")
    ]),
    ("Stanisław", "Łożeński", "Łosieński?", "Kraśnik", "Powód przeciw Wojciechowi Janaszkiewiczowi o pobicie i zniewagę (1689)", [
        w(26, 1689, "H. Stanislaus Łożeński", "Wnioskodawca inkwizycji", "Inkwizycja z 23 III 1689"),
        w(27, 1689, "H. Stanislaus Łożeński", "Powód", "Sprawa z 30 III 1689")
    ]),
    ("Wojciech", "Janaszkiewicz", "", "Kraśnik", "Pozwany przez Stanisława Łożeńskiego o pobicie i zniewagę (1689)", [
        w(26, 1689, "Janaszkiewicz", "Pozwany", "Inkwizycja Łożeńskiego"),
        w(27, 1689, "F. Albertus Janaszkiewicz", "Pozwany", "Sprawa z 30 III 1689")
    ]),
    ("Jadwiga", "Tuszkowa", "Tuszków?", "Kraśnik", "Żona Tomasza, świadek w sprawie Łożeńskiego przeciw Janaszkiewiczowi (1689)", [
        w(26, 1689, "H. Jadwiga H. Thomae Tuszkowa [Tuszków?]", "Świadek", "Inkwizycja z 23 III 1689"),
        w(27, 1689, "Jadwiga Tuszkowa", "Świadek", "Dokończenie zeznania")
    ]),
    ("Jakubowa", "Kuklina", "", "Kraśnik", "Wzmiankowana w zeznaniu Jadwigi Tuszkowej (1689)", [
        w(26, 1689, "Kuklina", "Uczestniczka zajścia", "Zeznanie Jadwigi Tuszkowej")
    ]),
    ("Michał", "Piotrowski", "Piotrowczyk?", "Kraśnik", "Powód przeciw Marcinowi Skrzypkowi o kamień wosku (1689)", [
        w(27, 1689, "H. Michael Piotrowski [Piotrowczyk?]", "Powód", "Sprawa z 23–30 III 1689")
    ]),
    ("Marcin", "Skrzypek", "", "Kraśnik", "Pozwany przez Michała Piotrowskiego o kamień wosku (1689)", [
        w(27, 1689, "H. Martinus Skrzypek", "Pozwany", "Sprawa z 23–30 III 1689")
    ]),
    ("Maciej", "Kotula", "Kotul?", "Kraśnik", "Pozwany z instancji Marcina Skarbka (1689)", [
        w(27, 1689, "H. Mathias Kotula [Kotul?]", "Pozwany", "Kontumacja z 1689 r.")
    ]),
    ("Marcin", "Skarbek", "Skarbnik?", "Kraśnik", "Wierzyciel z instancji przeciw Maciejowi Kotuli (1689)", [
        w(27, 1689, "Martinus Skarbek [Skarbnik?]", "Powód", "Kontumacja z 1689 r.")
    ]),
    ("Jakub", "Gnyka", "Gnycki?", "Kraśnik", "Powód przeciw Szymonowi Kujatowi o 1 zł 15 gr (1689)", [
        w(27, 1689, "Iacobus Gnyka [Gnycki?]", "Powód", "Sprawa z 30 III 1689")
    ]),
    ("Szymon", "Kujat", "Kujak?", "Kraśnik", "Pozwany przez Jakuba Gnykę o 1 zł 15 gr za chleb (1689)", [
        w(27, 1689, "H. Simon Kujat [Kujak?]", "Pozwany", "Sprawa z 30 III 1689")
    ]),
    ("Szymon", "Wójcik", "Wojcik?", "Kraśnik", "Powód przeciw Stanisławowi Taraszkowi o zapis długu na domu (1689)", [
        w(28, 1689, "H. Simon Wójcik [Wojcik?]", "Powód", "Sprawa z 1 IV 1689"),
        w(33, 1689, "Simon Wójcik", "Powód", "Sprawa z 2 V 1689")
    ]),
    ("Stanisław", "Taraszek", "Taraszczek?", "Kraśnik", "Pozwany przez Szymona Wójcika o zapis na domu oraz z żoną Katarzyną Jurkówną dłużnik 30 zł (1689)", [
        w(28, 1689, "H. Stanislaus Taraszek [Taraszczek?]", "Pozwany", "Sprawa z 1 IV 1689"),
        w(33, 1689, "Stanislaus Taraszek", "Pozwany", "Sprawa z 2 V 1689"),
        w(50, 1689, "H. Stanislaus Taraszek", "Dłużnik (obligacja 30 zł)", "Obligacja z 20 VI 1689")
    ]),
    ("Tomasz", "Dudkowicz", "Dudek?", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "H. Thomas Dudek", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Tomasz", "Kłopot", "Kłopota?", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Thomas Kłopot [Kłopota?]", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Maciej", "Świtek", "Świt?", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Mathias Świtek [Świt?]", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Ignacy", "Pizanka", "Pisanka?", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Ignacy Pizanka [Pisanka?]", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("[N.N.]", "Boguta", "", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Boguta", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Marcin", "Piekła", "Pukła?", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Martinus Piekła", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Tomasz", "Lionik", "", "Kraśnik", "Pozwany w zbiorczej kontumacji Stanisława Babrawskiego (1689)", [
        w(28, 1689, "Thomas Lionik", "Pozwany", "Kontumacja z 1 IV 1689")
    ]),
    ("Stanisław", "Babrawski", "Babrawczyk?", "Kraśnik", "Powód w zbiorczej kontumacji 7 mieszczan (1689)", [
        w(28, 1689, "H. Stanislaus Babrawski [Babrawczyk?]", "Powód", "Kontumacja z 1 IV 1689")
    ]),
    ("Jakub", "Smosnowski", "", "Kraśnik", "Zmarły rajca kraśnicki, po którym sukcesorowie podzielili dom na Rynku i grunty w Budzyniu (1689)", [
        w(29, 1689, "niegdyś Jakub Smosnowski Rayca Kraśnicki", "Spadkodawca (zm.)", "Dział majątkowy z IV 1689"),
        w(49, 1689, "olim Iacobus Smosnowski", "Spadkodawca (zm.)", "Sprawa sukcesorów 20 VI 1689")
    ]),
    ("Maryna", "Smosnowska", "", "Kraśnik", "Wdowa po rajcy Jakubie Smosnowskim uczestnicząca w dziale spadkowym (1689)", [
        w(29, 1689, "F. Maryna Jakuba Smosnowskiego małżonka pozostała", "Wdowa / Spadkobierczyni", "Dział majątkowy z IV 1689")
    ]),
    ("Tomasz", "Łętkowski", "Łękowski?", "Kraśnik", "Uczestnik działu spadkowego po rajcy Jakubie Smosnowskim (1689)", [
        w(29, 1689, "sławetny Tomasz Łętkowski [Łękowski?]", "Strona działu", "Dział majątkowy Smosnowskich")
    ]),
    ("Bartłomiej", "Półchłopek", "Półchłopkowski?", "Kraśnik", "Zięć rajcy Jakuba Smosnowskiego, uczestnik działu majątkowego (1689)", [
        w(29, 1689, "Bartłomiey Półchłopek [Półchłopkowski?]", "Zięć / Spadkobierca", "Dział majątkowy Smosnowskich")
    ]),
    ("Stanisław", "Bakałarczyk", "Bakałarzewski?", "Kraśnik", "Zięć rajcy Jakuba Smosnowskiego oraz mąż Maryny z Mroczkowskich (1689)", [
        w(29, 1689, "Stanisław Bakałarczyk", "Zięć / Spadkobierca", "Dział majątkowy Smosnowskich"),
        w(39, 1689, "Stanisław Bakałarzewski", "Mąż spadkobierczyni", "Kwitacja dla Tokarczyków 11 V 1689")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Ławnik obecny przy dziale spadkowym Smosnowskich (1689)", [
        w(29, 1689, "Paweł Słomkowski ławnik", "Ławnik", "Dział majątkowy Smosnowskich")
    ]),
    ("Tomasz", "Paszkowicz", "Paszkovic?", "Kraśnik", "Ławnik i kuśnierz w sporze z Łukaszem Morazem z Dzierzkowic oraz obecny przy dziale Smosnowskich (1689)", [
        w(29, 1689, "Tomasz Paszkowicz ławnik", "Ławnik", "Dział majątkowy Smosnowskich"),
        w(33, 1689, "F. Thomas Paszkowicz", "Pozwany (ławnik)", "Sprawa z chłopem z Rzeczycy 29 IV 1689"),
        w(36, 1689, "Famatus Thomas Paszkowicz Scabinus & Magister Pellionum", "Pozwany (ławnik / cechmistrz)", "Sprawa Łukasza Moraza 6 V 1689"),
        w(37, 1689, "F. Thomas Paszkowicz", "Pozwany", "Inkwizycja Łukasza Moraza 9 V 1689"),
        w(38, 1689, "Famatus Thomas Paszkowicz", "Strona dekretu", "Dekret z Morazem 9 V 1689")
    ]),
    ("Franciszek Marcin", "Opalski", "", "Kraśnik", "Pisarz miejski obecny przy dziale Smosnowskich (1689)", [
        w(29, 1689, "Franciszek Marcin Opalski Pisarz", "Pisarz", "Dział majątkowy Smosnowskich")
    ]),
    ("Jan", "Nowaczek", "", "Kraśnik", "Wzmiankowany w dziale Smosnowskich oraz pozwany przez Tomasza Wójcika (1689)", [
        w(29, 1689, "Jan Nowaczek", "Sąsiad / Uczestnik", "Dział majątkowy Smosnowskich"),
        w(48, 1689, "H. Ioannes Nowaczek", "Pozwany", "Sprawa z Tomaszem Wójcikiem 17 VI 1689"),
        w(50, 1689, "H. Ioannes Nowaczek", "Pozwany", "Sprawa z Tomaszem Wójcikiem 20 VI 1689")
    ]),
    ("[N.N.]", "Lejba", "Leyba", "Kraśnik", "Żyd skarżący Tomasza Łazucha o pobicie w łaźni (1689)", [
        w(30, 1689, "Leyba Żyd", "Protestant", "Protestacja z 4 IV 1689")
    ]),
    ("Tomasz", "Łazuch", "Łazuk?", "Kraśnik", "Obwiniony o pobicie Żyda Lejby w łaźni (1689)", [
        w(30, 1689, "Tomasz Łazuch [Łazuk?]", "Obwiniony", "Protestacja z 4 IV 1689")
    ]),
    ("Feliks", "Krzemiński", "", "Kraśnik", "Powód przeciw Justynie Dudkowej o szkody (1689)", [
        w(30, 1689, "F. Krzemiński", "Powód", "Sprawa z 4 IV 1689")
    ]),
    ("Justyna", "Dudkowa", "", "Kraśnik", "Pozwana przez Feliksa Krzemińskiego (1689)", [
        w(30, 1689, "Justyna Dudkowa", "Pozwana", "Sprawa z 4 IV 1689")
    ]),
    ("[N.N.]", "Zelman", "", "Rzeczyca", "Żyd ze wsi Rzeczycy dochodzący 26 zł długu od Matyaszka Beca (1689)", [
        w(30, 1689, "Infidus Zelman Iudaeus de Villa Rzeczyca", "Powód", "Sprawa z 6 IV 1689")
    ]),
    ("Matyaszek", "Bec", "Bęc?", "Kraśnik", "Pozwany przez Żyda Zelmana o 26 zł długu (1689)", [
        w(30, 1689, "H. Mathias Bec [Bęc?]", "Pozwany", "Sprawa z 6 IV 1689")
    ]),
    ("Jakub", "Moskowicz", "", "Kraśnik", "Żyd kraśnicki dokonujący obdukcji ran małoletniego syna Abraama (1689)", [
        w(31, 1689, "Niewierny Jakub Moskowicz Żyd Kraśnicki", "Ojciec poszkodowanego", "Obdukcja z 21 IV 1689")
    ]),
    ("Abraam", "Moskowicz", "", "Kraśnik", "Małoletni syn Jakuba Moskowicza ze złamanym palcem (1689)", [
        w(31, 1689, "Abraam chłopiec małoletni", "Poszkodowany", "Obdukcja z 21 IV 1689")
    ]),
    ("Maciej", "Jozefowicz", "", "Kraśnik", "Starszy synagogi kraśnickiej oblatujący kwit prowizyjny od Andrzeja Węglińskiego (1689)", [
        w(31, 1689, "Infidelis Maciej Jozefowicz Senior Synagogae Crasnicensis", "Starszy synagogi", "Oblata kwitu 21 IV 1689")
    ]),
    ("Andrzej", "Węgliński", "", "Rudka / Kraśnik", "Szlachcic wystawiający w Rudce kwit synagodze kraśnickiej z odbioru prowizji za rok 1688 (1688–1689)", [
        w(31, 1689, "Gnosus Andreas Węgliński", "Wystawca kwitu (szlachcic)", "Oblata kwitu 21 IV 1689")
    ]),
    ("Wojciech", "Kuczyński", "Kruszyński?", "Rzeczyca", "Mieszkaniec Rzeczycy w sprawie przeciw Marcinowi Becowi (1689)", [
        w(31, 1689, "H. Albertus Kuczyński [Kruszyński?] de Villa Rzeczyca", "Powód", "Sprawa z 22 IV 1689")
    ]),
    ("Marcin", "Bec", "Bęc?", "Kraśnik", "Pozwany przez Wojciecha Kuczyńskiego z Rzeczycy (1689)", [
        w(31, 1689, "H. Martinus Bec", "Pozwany", "Sprawa z 22 IV 1689")
    ]),
    ("Jędrzej", "Łyżkowski", "Jędrzejowska?", "Kraśnik", "Powód przeciw Szymonowi Dudkowi o zniewagę (1689)", [
        w(32, 1689, "H. Andreas Łyżkowski [Jędrzejowska?]", "Powód", "Sprawa z IV 1689")
    ]),
    ("Szymon", "Dudek", "Dudkowicz?", "Kraśnik", "Pozwany przez Jędrzeja Łyżkowskiego (1689)", [
        w(32, 1689, "H. Simon Dudek", "Pozwany", "Sprawa z IV 1689")
    ]),
    ("Walenty", "Półchłopek", "", "Kraśnik", "Powód przeciw Janowi Świniarzowi o 1 zł 15 gr (1689)", [
        w(32, 1689, "H. Valentinus Półchłopek", "Powód", "Sprawa z IV 1689")
    ]),
    ("Jan", "Świniarz", "", "Kraśnik", "Pozwany przez Walentego Półchłopka o 1 zł 15 gr (1689)", [
        w(32, 1689, "H. Ioannes Świniarz", "Pozwany", "Sprawa z IV 1689")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Powód przeciw Kępinie o 2 zł 20 gr długu z jarmarku św. Józefa (1689)", [
        w(32, 1689, "H. Andreas Panek", "Powód", "Sprawa z 25 IV 1689")
    ]),
    ("[N.N.]", "Kępina", "", "Kraśnik", "Pozwana przez Andrzeja Panka o 2 zł 20 gr (1689)", [
        w(32, 1689, "H. Kępina", "Pozwana", "Sprawa z 25 IV 1689")
    ]),
    ("Teresa", "Pilaszkiewiczowa", "", "Kraśnik", "Żona Macieja Pilaszkiewicza pozwana przez Jakubową Kuklinę (1689)", [
        w(32, 1689, "H. Theresia F. Mathiae Pilaszkiewicz Consors", "Pozwana", "Sprawa z 25 IV 1689")
    ]),
    ("Kazimierz", "Kosiński", "Koszykowski?", "Kraśnik", "Powód przeciw Katarzynie i Maciejowi Borowikowym o zadanie czarów (1689)", [
        w(32, 1689, "H. Casimirus Kosiński", "Powód", "Sprawa o czary 27 IV 1689"),
        w(33, 1689, "Casimirus Kosiński", "Powód", "Dylacja na świadków"),
        w(34, 1689, "H. Casimirus Koszykowski [Kosiński?]", "Wnioskodawca inkwizycji", "Inkwizycja o czary 4 V 1689"),
        w(35, 1689, "H. Casimirus Koszykowski", "Powód", "Dekret uniewinniający 4 V 1689")
    ]),
    ("Katarzyna", "Borowikowa", "", "Kraśnik", "Oskarżona przez Kazimierza Kosińskiego o zadanie czarów i uwolniona wyrokiem sądu (1689)", [
        w(32, 1689, "H. Catharina Borowikowa", "Pozwana", "Sprawa o czary 27 IV 1689"),
        w(33, 1689, "Borowikowa", "Pozwana", "Dylacja na świadków"),
        w(34, 1689, "Borowikowa", "Pozwana", "Inkwizycja z 4 V 1689"),
        w(35, 1689, "Catharina Borowikowa", "Uniewinniona", "Dekret z 4 V 1689")
    ]),
    ("Maciej", "Borowik", "", "Kraśnik", "Współpozwany z Katarzyną Borowikową w procesie o czary (1689)", [
        w(32, 1689, "Mathias Borowik", "Pozwany", "Sprawa o czary 27 IV 1689"),
        w(35, 1689, "H. Mathias Borowik", "Pozwany", "Dekret z 4 V 1689")
    ]),
    ("Paweł", "Chrzanowski", "", "Kraśnik (szlachcic)", "Szlachcic dochodzący należności z domu od Jana Świdnickiego (1689)", [
        w(33, 1689, "Gnosus Paulus Chrzanowski", "Powód (szlachcic)", "Sprawa z 27 IV 1689")
    ]),
    ("Jan", "Świdnicki", "Miednicki?", "Kraśnik", "Pozwany przez szlachcica Pawła Chrzanowskiego (1689)", [
        w(33, 1689, "H. Ioannes Świdnicki [Miednicki?]", "Pozwany", "Sprawa z 27 IV 1689")
    ]),
    ("[N.N.]", "Prazgi", "", "Kraśnik", "Żyd kraśnicki pozywający Franciszka Sadowskiego o 2 zł (1689)", [
        w(33, 1689, "Infidus Prazgi", "Powód", "Sprawa z 27 IV 1689")
    ]),
    ("Franciszek", "Sadowski", "", "Kraśnik", "Pozwany przez Żyda Prazgiego o 2 zł (1689)", [
        w(33, 1689, "F. Franciscus Sadowski", "Pozwany", "Sprawa z 27 IV 1689")
    ]),
    ("Jan", "Wiatrek", "", "Kraśnik", "Odnotowany w wykazie należności na kwotę 2 zł (1689)", [
        w(33, 1689, "H. Ioannes Wiatrek", "Dłużnik / Strona wykazu", "Wykaz z 2 V 1689")
    ]),
    ("Sebastian", "Maziarz", "", "Kraśnik", "Odnotowany w wykazie należności na kwotę 4 zł 15 gr (1689)", [
        w(33, 1689, "Sebastianus Maziarz", "Dłużnik / Strona wykazu", "Wykaz z 2 V 1689")
    ]),
    ("Szymonowa", "Winiarka", "", "Kraśnik", "Odnotowana w wykazie należności na kwotę 5 zł 20 gr (1689)", [
        w(33, 1689, "H. Simonowa Winiarka", "Dłużniczka / Strona wykazu", "Wykaz z 2 V 1689")
    ]),
    ("Wojciech", "Dudek", "", "Kraśnik", "Odnotowany w wykazie należności na kwotę 5 zł (1689)", [
        w(33, 1689, "Albertus Dudek", "Dłużnik / Strona wykazu", "Wykaz z 2 V 1689")
    ]),
    ("Grzegorz", "Pęcławski", "Pecławski?", "Kraśnik", "Pierwszy świadek w inkwizycji o czary na rzecz Kazimierza Kosińskiego (1689)", [
        w(34, 1689, "H. Gregorius Pęcławski [Pecławski?]", "Świadek", "Inkwizycja z 4 V 1689")
    ]),
    ("Jan", "Nolak", "", "Kraśnik", "Młodzieniec, drugi świadek w inkwizycji o czary (1689)", [
        w(34, 1689, "H. Ioannes Nolak młodzieniec", "Świadek", "Inkwizycja z 4 V 1689")
    ]),
    ("Maryna", "Dąbkowa", "Krakowa?", "Kraśnik", "Trzeci świadek w inkwizycji o czary na rzecz Kazimierza Kosińskiego (1689)", [
        w(34, 1689, "H. Maryna Dąbkowa [Krakowa?]", "Świadek", "Inkwizycja z 4 V 1689")
    ]),
    ("Mateusz", "Krawiec", "", "Kraśnik", "Czwarty świadek w inkwizycji o czary (1689)", [
        w(34, 1689, "H. Mathaeus Krawiec", "Świadek", "Inkwizycja z 4 V 1689")
    ]),
    ("Stanisław", "Soból", "Sobek?", "Kraśnik", "Piąty świadek w procesie o czary (1689)", [
        w(35, 1689, "H. Stanislaus Soból [Sobek?]", "Świadek", "Dekret z 4 V 1689")
    ]),
    ("Szymon", "Kosiński", "", "Kraśnik", "Burmistrz, rajca i skarbnik bractwa NMP Różańcowej dochodzący zaległych wyderkafów (1689)", [
        w(35, 1689, "F. Simon Kosiński Proconsul et Thesaurarius Confraternitatis", "Burmistrz / Skarbnik bractwa", "Sprawy czynszowe 4 V 1689"),
        w(37, 1689, "F. Kosiński", "Powód", "Kontumacja Wojciecha Nogaja"),
        w(39, 1689, "S. Kosiński", "Starszy bractwa", "Wizja gruntu 11 V 1689"),
        w(43, 1689, "Honoratus Simon Kosiński Proconsul et Thesaurarius Confraternitatis B. V. Mariae Rosariae", "Burmistrz / Skarbnik bractwa", "Sprawa z Wojciechem Nogajem 27 V 1689"),
        w(46, 1689, "Szymon Kosiński", "Uczestnik / Świadek", "Inkwizycja modliborzycka"),
        w(50, 1689, "F. Simon Kosiński Proconsul", "Burmistrz / Powód", "Dekret z Maciejem Kaczką 20 VI 1689")
    ]),
    ("Anna", "Tokarzowa", "", "Kraśnik", "Pozwana przez burmistrza Szymona Kosińskiego o 27 zł 15 gr wyderkafu (1689)", [
        w(35, 1689, "H. Anna Tokarzowa", "Pozwana", "Sprawa wyderkafowa 4 V 1689")
    ]),
    ("[N.N.]", "Butekowa", "Rutkowa?", "Kraśnik", "Wdowa pozwana przez burmistrza Kosińskiego o czynsz z ogrodu (1689)", [
        w(35, 1689, "H. Vidua Butekowa [Rutkowa?]", "Pozwana (wdowa)", "Sprawa czynszowa 4 V 1689")
    ]),
    ("[N.N.]", "Dereszkowa", "Derakowa?", "Kraśnik", "Powódka przeciw Lagunowej o potwarz przy warzeniu piwa (1689)", [
        w(36, 1689, "H. Dereszkowa [Derakowa?]", "Powódka", "Sprawa z V 1689")
    ]),
    ("[N.N.]", "Lagunowa", "", "Kraśnik", "Pozwana przez Dereszkową przy warzeniu piwa i słodów (1689)", [
        w(36, 1689, "H. Lagunowa", "Pozwana", "Sprawa z V 1689")
    ]),
    ("Łukasz", "Moraz", "", "Dzierzkowice", "Kuśnierz ze wsi Dzierzkowic w głośnym sporze z ławnikiem Tomaszem Paszkowiczem o bójkę na jarmarku (1689)", [
        w(36, 1689, "H. Lucas Moraz de Villa Dzierzkowice Pellio", "Powód (kuśnierz)", "Sprawa z 6 V 1689"),
        w(37, 1689, "H. Lucas Moraz", "Powód", "Inkwizycja z 9 V 1689"),
        w(38, 1689, "Lucas Moraz Pellio de Villa Dzierzkowice", "Strona dekretu", "Dekret z 9 V 1689")
    ]),
    ("Stanisław", "Skurzkiewicz", "Skurkiewicz?", "Kraśnik", "Ławnik składający relację w sprawie Moraza oraz zapisujący 25 zł wyderkafu dla Konwentu (1689)", [
        w(36, 1689, "F. Stanislaus Skurzkiewicz Scabinus Juratus", "Ławnik (relacja)", "Sprawa Moraza 6 V 1689"),
        w(39, 1689, "Famatus Stanislaus Skurzkiewicz", "Zapisujący wyderkaf 25 zł", "Wpis Konwentu 11 V 1689")
    ]),
    ("Jakub", "Szczepanowski", "Szczepański?", "Kraśnik", "Świadek w sprawie Łukasza Moraza z Tomaszem Paszkowiczem (1689)", [
        w(37, 1689, "H. Iacobus Szczepanowski [Szczepański?]", "Świadek", "Inkwizycja z V 1689")
    ]),
    ("Wojciech", "Nogaj", "Nogay", "Kraśnik", "Mieszczanin w sporze z bractwem różańcowym i Szymonem Kosińskim o czynsze wyderkafowe (1689)", [
        w(37, 1689, "H. Albertus Nogay", "Pozwany", "Kontumacja z V 1689"),
        w(43, 1689, "Honestus Albertus Nogay", "Pozwany", "Sprawa z 27 V 1689"),
        w(44, 1689, "H. Albertus Nogay", "Protestant", "Protestacja z 6 VI 1689")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Ławnik zeznający w sprawie Łukasza Moraza z Tomaszem Paszkowiczem (1689)", [
        w(37, 1689, "F. Gregorius Pilaszkiewicz Ławnik", "Ławnik / Świadek", "Inkwizycja z 9 V 1689")
    ]),
    ("Malachiasz", "Nichnowski", "Malaczewski?, Malarz?", "Kraśnik", "Ksiądz kanonik regularny laterański, prowizor czynszów kościoła parafialnego kraśnickiego (1689)", [
        w(38, 1689, "Adm. Rndus Malachias Nichnowski Canonicus Regularis Lateranensis", "Prowizor czynszów kościelnych", "Kwitacja Jakuba Wardęgi z 25 zł"),
        w(40, 1689, "Adm. Rnd. Malachias Nichnowski", "Powód (duchowny)", "Kontumacja Witobka i Kubeckiej")
    ]),
    ("Jakub", "Wardęga", "", "Kraśnik", "Posiadacz czwartej części roli Wardężyńskiej, kwitowany z 25 zł wyderkafu (1689)", [
        w(38, 1689, "H. Iacobus Wardęga", "Kwitowany z wyderkafu", "Wpis z 9 V 1689")
    ]),
    ("Wojciech", "Lis", "", "Kraśnik", "Pozwany przez Sobóla (1689)", [
        w(39, 1689, "H. Albertus Lis", "Pozwany", "Kontumacja z 11 V 1689")
    ]),
    ("Marcin", "Łyżwa", "Łyżwik?", "Kraśnik", "Mieszczanin odnotowany w rejestrze sądowym z 11 V 1689 r.", [
        w(39, 1689, "H. Martinus Łyżwa [Łyżwik?]", "Strona sprawy", "Wpis z 11 V 1689")
    ]),
    ("Maryna", "Skurzkiewiczowa", "", "Kraśnik", "Żona Stanisława Skurzkiewicza obciążająca dobra wyderkafem 25 zł dla Konwentu (1689)", [
        w(39, 1689, "Maryna Consors Stanislai Skurzkiewicz", "Współwystawczyni wyderkafu", "Wpis z 11 V 1689")
    ]),
    ("Wojciech", "Biskupi", "Biskupski?", "Kraśnik", "Poprzedni posiadacz sumy 25 zł wyderkafu Konwentu (wzm. 1689)", [
        w(39, 1689, "Wojciech Biskupi [Biskupski?]", "Poprzedni dłużnik (wzm.)", "Wpis z 11 V 1689")
    ]),
    ("Maryna", "Bakałarzewska", "", "Kraśnik", "Córka śp. rajcy Jakuba Mroczkowskiego, żona Stanisława Bakałarzewskiego, kwitująca siostrę Zofię Tokarczykową (1689)", [
        w(39, 1689, "uczciwa Maryna Jakuba Mroczkowskiego córka", "Kwitująca", "Kwitacja z 11 V 1689")
    ]),
    ("Zofia", "Tokarczykowa", "", "Kraśnik", "Córka śp. rajcy Jakuba Mroczkowskiego, żona Wojciecha Tokarczyka (1689)", [
        w(39, 1689, "Zofia Tokarczykowa", "Kwitowana", "Kwitacja z 11 V 1689")
    ]),
    ("Jakub", "Mroczkowski", "", "Kraśnik", "Zmarły rajca kraśnicki, ojciec Maryny Bakałarzewskiej i Zofii Tokarczykowej (wzm. 1689)", [
        w(39, 1689, "niegdyś Jakub Mroczkowski Rayca Kraśnicki", "Ojciec spadkobierczyń (zm.)", "Kwitacja z 11 V 1689")
    ]),
    ("Marcin", "Kępa", "", "Kraśnik", "Powód przeciw Pawłowi Saszkowi oraz Sebastianowi Maziarzykowi (1689)", [
        w(40, 1689, "H. Martinus Kępa", "Powód", "Sprawa z V 1689"),
        w(41, 1689, "H. Martinus Kępa", "Powód", "Sprawa z 27 V 1689"),
        w(42, 1689, "H. Martinus Kępa", "Powód", "Dublet karty fol. 18r")
    ]),
    ("Paweł", "Saszek", "Saszko?", "Kraśnik", "Pozwany przez Marcina Kępę o obrazy (1689)", [
        w(40, 1689, "H. Paulus Saszek [Saszko?]", "Pozwany", "Sprawa z V 1689")
    ]),
    ("Maryna", "Dziewiątczyna", "Dziewiątkówna?", "Kraśnik", "Powódka w przedłużającym się sporze przeciw Jadwidze Pankowej (1689)", [
        w(40, 1689, "H. Dziewiątczyna", "Powódka", "Sprawa z V 1689"),
        w(43, 1689, "H. Maryna Dziewiątczyna", "Powódka", "Sprawa z 27 V 1689"),
        w(44, 1689, "Dziewiątczyna", "Wnioskodawczyni inkwizycji", "Inkwizycja z 1 VI 1689"),
        w(46, 1689, "H. Dziewiątczyna", "Manifestantka", "Manifestacja z VI 1689")
    ]),
    ("Jadwiga", "Pankowa", "", "Kraśnik", "Pozwana przez Marynę Dziewiątczynę i strona inkwizycji przeciw Kałaczyńskiej (1689)", [
        w(40, 1689, "H. Pankowa", "Pozwana", "Sprawa z V 1689"),
        w(41, 1689, "Pankowa", "Wnioskodawczyni inkwizycji", "Inkwizycja z 27 V 1689"),
        w(42, 1689, "Pankowa", "Wnioskodawczyni", "Dublet karty fol. 18r"),
        w(43, 1689, "H. Hedvigis Pankowa", "Pozwana", "Sprawa z 27 V 1689"),
        w(44, 1689, "Pankowa", "Pozwana", "Inkwizycja z 1 VI 1689"),
        w(46, 1689, "Pankowa", "Pozwana", "Manifestacja z VI 1689")
    ]),
    ("Jan", "Zagórski", "", "Kraśnik", "Powód przeciw Wawrzyńcowi Filipkowi i jego pasierbowi o pobicie chłopca w ogrodzie (1689)", [
        w(40, 1689, "Ioannes Zagórski", "Powód", "Sprawa z V 1689"),
        w(43, 1689, "H. Ioannes Zagórski", "Powód", "Dekret z 27 V 1689")
    ]),
    ("Wawrzyniec", "Filipek", "", "Kraśnik", "Pozwany przez Jana Zagórskiego oraz świadek na rzecz Pankowej (1689)", [
        w(40, 1689, "H. Laurentius Filipek", "Pozwany", "Sprawa z V 1689"),
        w(41, 1689, "H. Laurentius Filipek", "Świadek", "Inkwizycja Pankowej 27 V 1689"),
        w(42, 1689, "H. Laurentius Filipek", "Świadek", "Dublet karty fol. 18r"),
        w(43, 1689, "H. Laurentius Filipek", "Pozwany / Świadek", "Dekret i zeznanie 27 V 1689")
    ]),
    ("Jadwiga", "Batczyna", "Buteżyna?", "Kraśnik", "Wdowa w sporach z Adamem Pezykiem i Adamem Łabędziem (1689)", [
        w(40, 1689, "H. Hedvigis Batczyna [Buteżyna?] Vidua", "Powódka", "Sprawa z V 1689"),
        w(41, 1689, "Hedvigis Batczyna", "Pozwana", "Inkwizycja Adama Łabędzia 27 V 1689"),
        w(42, 1689, "Hedvigis Batczyna", "Pozwana", "Dublet karty fol. 18r"),
        w(43, 1689, "H. Hedvigis Batczyna", "Powódka", "Sprawa z 27 V 1689")
    ]),
    ("Adam", "Pezyk", "Perzyk?", "Kraśnik", "Pozwany przez Jadwigę Batczynę o zniewagę (1689)", [
        w(40, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa z V 1689"),
        w(43, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa z 27 V 1689")
    ]),
    ("Jan", "Witobek", "Wilobek?", "Kraśnik", "Mieszczanin pozwany o czynsz wyderkafowy przez ks. Nichnowskiego oraz o zaoranie miedzy przez Jakuba Lisa (1689)", [
        w(40, 1689, "H. Ioannes Witobek", "Pozwany", "Kontumacja czynszowa"),
        w(49, 1689, "H. Ioannes Witobek", "Pozwany", "Spór graniczny Jakuba Lisa 20 VI 1689")
    ]),
    ("Agnieszka", "Kubecka", "", "Kraśnik", "Pozwana o zaległy czynsz wyderkafowy przez ks. Malachiasza Nichnowskiego (1689)", [
        w(40, 1689, "H. Agnes Kubecka", "Pozwana", "Kontumacja czynszowa")
    ]),
    ("Krzysztof", "Orzechowski", "Orzeszowski?", "Kraśnik", "Szlachetny administrator/urzędnik dochodzący z Grzegorzem Guckim szkód leśnych w Zakrzówku (1689)", [
        w(41, 1689, "Nobilis Christophorus Orzechowski [Orzeszowski?]", "Powód (szlachcic)", "Dekret z Marcinem Kłopotem"),
        w(42, 1689, "Nobilis Christophorus Orzechowski", "Powód", "Dublet karty fol. 18r")
    ]),
    ("Grzegorz", "Gucki", "Jan Gucki?", "Kraśnik", "Rajca współpowód z Krzysztofem Orzechowskim przeciw Marcinowi Kłopotowi (1689)", [
        w(41, 1689, "Famatus Gregorius Gucki [Ioannes Gucki?]", "Rajca / Powód", "Dekret z Marcinem Kłopotem"),
        w(42, 1689, "Famatus Gregorius Gucki", "Rajca / Powód", "Dublet karty fol. 18r")
    ]),
    ("Marcin", "Kłopot", "Kłopocik?", "Zakrzówek", "Mieszkaniec Zakrzówka skazany za bezprawne wycięcie drzewa i desek na gonty (1689)", [
        w(41, 1689, "Martinus Kłopot [Kłopocik?] de Villa Zakrzówek", "Pozwany / Skazany", "Dekret z 1689 r."),
        w(42, 1689, "Martinus Kłopot de Villa Zakrzówek", "Pozwany / Skazany", "Dublet karty fol. 18r")
    ]),
    ("Adam", "Łabędź", "Łabęcki?", "Kraśnik", "Wnioskodawca inkwizycji przeciw Jadwidze Batczynie (1689)", [
        w(41, 1689, "H. Adamus Łabędź [Łabęcki?]", "Wnioskodawca inkwizycji", "Inkwizycja z 27 V 1689"),
        w(42, 1689, "H. Adamus Łabędź", "Wnioskodawca", "Dublet karty fol. 18r")
    ]),
    ("Józef", "Kępka", "", "Kraśnik", "Świadek w sprawie Adama Łabędzia przeciw Jadwidze Batczynie (1689)", [
        w(41, 1689, "H. Iosephus Kępka", "Świadek", "Inkwizycja z 27 V 1689"),
        w(42, 1689, "H. Iosephus Kępka", "Świadek", "Dublet karty fol. 18r")
    ]),
    ("Sebastian", "Maziarzyk", "Małyszewicz?", "Kraśnik", "Pozwany przez Marcina Kępę o niedosyćuczynienie (1689)", [
        w(41, 1689, "H. Sebastianus Maziarzyk [Małyszewicz?]", "Pozwany", "Sprawa z 27 V 1689"),
        w(42, 1689, "H. Sebastianus Maziarzyk", "Pozwany", "Dublet karty fol. 18r")
    ]),
    ("[N.N.]", "Kałaczyńska", "Bałaczyńska?", "Kraśnik", "Pozwana w inkwizycji Pankowej (1689)", [
        w(41, 1689, "Kałaczyńska [Bałaczyńska?]", "Pozwana", "Inkwizycja z 27 V 1689")
    ]),
    ("Anna", "Drągowa", "", "Kraśnik", "Żona Macieja Drąga, świadek w sprawie Dziewiątczyny przeciw Pankowej (1689)", [
        w(44, 1689, "H. Anna Mathiae Drąg Consors", "Świadek", "Inkwizycja z 1 VI 1689")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Były rajca kraśnicki sprzedający dwie zagrody (Kaczmarską za 160 zł i Kraczkowską za 500 zł) Maciejowi i Piotrowi Kępom (1689)", [
        w(44, 1689, "F. Stanislaus Nawrocki Civis & Consul Antiquus", "Sprzedający (były rajca)", "Sprzedaż za 160 zł (8 VI 1689)"),
        w(45, 1689, "Pan Stanisław Nawrocki", "Sprzedający (były rajca)", "Sprzedaż za 500 zł (8 VI 1689)")
    ]),
    ("Maciej", "Kępa", "", "Kraśnik", "Przedmieszczanin kraśnicki nabywający wraz z Piotrem Kępą dwie zagrody od Stanisława Nawrockiego za łącznie 660 zł (1689)", [
        w(44, 1689, "Honestus Mathias Kępa Anteurbanus Crasnicensis", "Nabywca", "Kupno zagrody Kaczmarskiej (160 zł)"),
        w(45, 1689, "Maciej Kępa", "Nabywca", "Kupno zagrody Kraczkowskiej (500 zł)")
    ]),
    ("Piotr", "Kępa", "", "Kraśnik", "Przedmieszczanin kraśnicki współnabywca dwóch zagród od Stanisława Nawrockiego za łącznie 660 zł (1689)", [
        w(44, 1689, "Honestus Petrus Kępa Anteurbanus Crasnicensis", "Nabywca", "Kupno zagrody Kaczmarskiej (160 zł)"),
        w(45, 1689, "Piotr Kępa", "Nabywca", "Kupno zagrody Kraczkowskiej (500 zł)")
    ]),
    ("Stanisław", "Paciorek", "", "Kraśnik", "Skarżący o pobicie na jarmarku w Modliborzycach przez Szymona Łyżkę i braci Pikułów (1689)", [
        w(46, 1689, "Stanisław Paciorek", "Poszkodowany / Powód", "Inkwizycja modliborzycka"),
        w(47, 1689, "Paciorek", "Poszkodowany", "Zeznania świadków")
    ]),
    ("Szymon", "Łyżka", "Łyżwik?", "Kraśnik", "Obwiniony o wywołanie bójki na jarmarku w Modliborzycach (1689)", [
        w(46, 1689, "Szymon Łyżka [Łyżwik?]", "Obwiniony", "Inkwizycja modliborzycka"),
        w(47, 1689, "Szymon Łyżka", "Obwiniony", "Zeznania świadków"),
        w(48, 1689, "Szymon Łyżka", "Obwiniony", "Zeznania świadków")
    ]),
    ("Tomasz", "Kuczyński", "", "Kraśnik", "Współskarżący w sprawie o bójkę na jarmarku w Modliborzycach (1689)", [
        w(46, 1689, "Tomasz Kuczyński", "Współpowód", "Inkwizycja modliborzycka")
    ]),
    ("Matyasz", "Górka", "", "Kraśnik", "Współskarżący w sprawie o bójkę na jarmarku w Modliborzycach (1689)", [
        w(46, 1689, "Matyasz Górka", "Współpowód", "Inkwizycja modliborzycka")
    ]),
    ("Józef", "Pikuła", "Pikut?", "Kraśnik", "Brat Stanisława Pikuły, obwiniony o pobicie kijem Paciorka na jarmarku w Modliborzycach (1689)", [
        w(46, 1689, "Józef Pikuła [Pikut?]", "Obwiniony", "Inkwizycja modliborzycka"),
        w(47, 1689, "Józef Pikuła", "Obwiniony", "Zeznania świadków"),
        w(48, 1689, "Józef Pikuła", "Obwiniony", "Zeznania świadków")
    ]),
    ("Stanisław", "Pikuła", "Pikut?", "Kraśnik", "Brat Józefa Pikuły, obwiniony o udział w bójce na jarmarku w Modliborzycach (1689)", [
        w(47, 1689, "Stanisław Pikuła", "Obwiniony", "Zeznania świadków")
    ]),
    ("Jakub", "Kaczka", "", "Kraśnik (okolice)", "Pierwszy świadek opisujący bójkę przed kramem Antoniego Chmielowskiego w Modliborzycach (1689)", [
        w(46, 1689, "Pracowity Jakub Kaczka", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Antoni", "Chmielowski", "", "Modliborzyce / Kraśnik", "Kramarz, przed którego kramem doszło do bójki na jarmarku (1689)", [
        w(46, 1689, "Antoni Chmielowski", "Kramarz (wzm.)", "Inkwizycja modliborzycka")
    ]),
    ("Stanisław", "Baran", "", "Kłodnica", "Drugi świadek bójki na jarmarku w Modliborzycach (1689)", [
        w(47, 1689, "Pracowity Stanisław Baran", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Stanisław", "Rzepka", "", "Kalinów / Kalinówka", "Trzeci świadek bójki na jarmarku w Modliborzycach (1689)", [
        w(47, 1689, "Stanisław Rzepka z Kalinowa", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Tomasz", "Wójcik", "Wojak?", "Kraśnik", "Powód przeciw Janowi Nowaczkowi o pobicie i należność (1689)", [
        w(48, 1689, "H. Thomas Wójcik [Wojak?]", "Powód", "Sprawa z 17 VI 1689"),
        w(50, 1689, "H. Thomas Wójcik", "Powód", "Sprawa z 20 VI 1689")
    ]),
    ("Paweł", "Kuna", "Kuma?", "Kraśnik", "Wzmiankowany w sprawie Tomasza Wójcika z Janem Nowaczkiem (1689)", [
        w(48, 1689, "Paweł Kuna [Kuma?]", "Uczestnik / Świadek (wzm.)", "Sprawa z 17 VI 1689")
    ]),
    ("Adam", "Porczyk", "Gorczyk?", "Modliborzyce", "Czwarty świadek w sprawie bójki na jarmarku w Modliborzycach (1689)", [
        w(48, 1689, "Pracowity Adam Porczyk [Gorczyk?] de Villa Modliborzyce", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Sebastian", "Gąska", "", "Polichna / Sól", "Piąty świadek w sprawie bójki na jarmarku w Modliborzycach (1689)", [
        w(48, 1689, "Pracowity Sebastian Gąska de Villa Polichna [Sól?]", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Stanisław", "Kowalik", "", "Kraśnik (okolice)", "Szósty świadek w sprawie bójki na jarmarku w Modliborzycach (1689)", [
        w(48, 1689, "Stanisław Kowalik", "Świadek", "Inkwizycja modliborzycka")
    ]),
    ("Jakub", "Dubayczyk", "Dubaczyk?", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Moszka Lejbowicza (1689)", [
        w(49, 1689, "H. Iacobus Dubayczyk [Dubaczyk?]", "Pozwany", "Kontumacja z 17–20 VI 1689")
    ]),
    ("Moszek", "Lejbowicz", "", "Kraśnik", "Żyd kraśnicki z instancji przeciw Jakubowi Dubayczykowi (1689)", [
        w(49, 1689, "Infidelis Moszko Lejbowicz", "Powód", "Kontumacja z 17–20 VI 1689")
    ]),
    ("Jakub", "Lis", "", "Kraśnik / Budzyń", "Powód przeciw sześciu sąsiadom o zaoranie miedzy i starej drogi (1689)", [
        w(49, 1689, "H. Iacobus Lis", "Powód", "Spór graniczny z 20 VI 1689")
    ]),
    ("Andrzej", "Dudek", "", "Kraśnik", "Sąsiad pozwany przez Jakuba Lisa o zaoranie miedzy (1689)", [
        w(49, 1689, "H. Andreas Dudek", "Pozwany", "Spór graniczny z 20 VI 1689")
    ]),
    ("Andrzej", "Wolak", "", "Kraśnik", "Sąsiad pozwany przez Jakuba Lisa o zaoranie miedzy (1689)", [
        w(49, 1689, "H. Andreas Wolak", "Pozwany", "Spór graniczny z 20 VI 1689")
    ]),
    ("Paweł", "Surka", "Sówka?", "Kraśnik", "Sąsiad pozwany przez Jakuba Lisa o zaoranie miedzy (1689)", [
        w(49, 1689, "H. Paulus Surka [Sówka?]", "Pozwany", "Spór graniczny z 20 VI 1689")
    ]),
    ("Wojciech", "Skubisz", "", "Kraśnik", "Sąsiad pozwany przez Jakuba Lisa o zaoranie miedzy (1689)", [
        w(49, 1689, "H. Albertus Skubisz", "Pozwany", "Spór graniczny z 20 VI 1689")
    ]),
    ("Tomasz", "Dębicki", "Żebik?, Żebikowicz?", "Kraśnik", "Sąsiad pozwany przez Jakuba Lisa o zaoranie miedzy (1689)", [
        w(49, 1689, "Thomas Żebik [Dębicki?]", "Pozwany", "Spór graniczny z 20 VI 1689")
    ]),
    ("Jakub", "Koptom", "", "Kraśnik", "Żyd dochodzący 28 zł długu z zastawu od Jacka Maziarza (1689)", [
        w(49, 1689, "Infidus Iacobus Koptom", "Powód", "Sprawa z 20 VI 1689")
    ]),
    ("Jacek", "Maziarz", "Małysz?", "Kraśnik", "Pozwany przez Żyda Jakuba Koptoma o 28 zł długu (1689)", [
        w(49, 1689, "H. Hiacinthus Maziarz [Małysz?]", "Pozwany", "Sprawa z 20 VI 1689")
    ]),
    ("Maciej", "Kaczka", "Paczka?", "Kraśnik", "Skazany na 2 zł kary za zniewagę rajcy Szymona Kosińskiego (1689)", [
        w(50, 1689, "H. Mathias Kaczka [Paczka?]", "Pozwany / Skazany", "Dekret z 20 VI 1689")
    ]),
    ("Katarzyna", "Jurkówna", "Taraszkowa", "Kraśnik", "Córka śp. Stanisława Turka, żona Stanisława Taraszka, współstrona obligacji 30 zł (1689)", [
        w(50, 1689, "uczciwa Katarzyna Jurkówna żona Stanisława Taraszka", "Współdłużniczka", "Obligacja z 20 VI 1689")
    ]),
    ("Paweł", "Turek", "", "Kraśnik", "Asystent Katarzyny Jurkówny przy zapisie obligacji 30 zł (1689)", [
        w(50, 1689, "H. Paulus Turek", "Asystent / Krewny", "Obligacja z 20 VI 1689")
    ]),
    ("Szymon", "Krysik", "Krysiak?", "Kraśnik", "Świadek/asystent obligacji na 30 zł (1689)", [
        w(50, 1689, "Simon Krysik [Krysiak?]", "Asystent", "Obligacja z 20 VI 1689")
    ]),
    ("Wojciech", "Taraszek", "", "Kraśnik", "Krewny asystujący przy obligacji Stanisława Taraszka (1689)", [
        w(50, 1689, "Albertus Taraszek", "Asystent / Krewny", "Obligacja z 20 VI 1689")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part2.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j25_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Imię", "Wariant nazwiska", "Miejsce zamieszkania",
        "Funkcja / Rola / Kontekst", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p.get("wariant_nazwiska", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", 0),
        ])

print(f"Zapisano gen_data_j25_part2.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
