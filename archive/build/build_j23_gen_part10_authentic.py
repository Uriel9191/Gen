import csv
import json

with open("gen_data_j23_part9.json", "r", encoding="utf-8") as f:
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
        for w in wystapienia_nowe:
            if not any(ew["skan"] == w["skan"] and ew["rola"] == w["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w)
            existing_skans.add(w["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w["rok"]) for w in p["wystapienia"] if str(w["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w["skan"] for w in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w["rok"]) for w in wystapienia_nowe if str(w["rok"]).isdigit()})
        min_rok = years[0] if years else 1678
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in wystapienia_nowe))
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
    ("Jakub", "Wardeszka", "", "Zarzecze (Kraśnik)", "Syn Andrzeja Wardeszki, brat Wojciecha, strona działu spadkowego (1679)", [
        w(226, 1679, "Jakub Wardeszka", "Dziedzic (starszy brat)", "Dział półłanku i 62 złp długu"),
        w(227, 1679, "Jakub Wardeszka", "Powód", "Dekret o naruszenie działu"),
        w(228, 1679, "Jakub Wardeszka", "Skazany", "Najście z siekierą, kara klatki i 10 grzywien"),
        w(229, 1679, "Jacobus Wardeszka", "Strona działu", "Regest sprawy")
    ]),
    ("Wojciech", "Wardeszka", "", "Zarzecze (Kraśnik)", "Młodszy syn Andrzeja Wardeszki, brat Jakuba (1679)", [
        w(226, 1679, "Wojciech Wardeszka", "Dziedzic (młodszy brat)", "Ćwierć roli, izba i wóz"),
        w(227, 1679, "Wojciech Wardeszka", "Pozwany", "Naruszenie działu ojcowskiego"),
        w(228, 1679, "Wojciech Wardeszka", "Powód", "Ofiara najścia brata z siekierą"),
        w(229, 1679, "Albertus Wardeszka", "Strona działu", "Regest sprawy")
    ]),
    ("Andrzej", "Wardeszka", "", "Zarzecze (Kraśnik)", "Zmarły ojciec Jakuba i Wojciecha Wardeszków (przed 1679)", [
        w(226, 1679, "Andrzej Wardeszka", "Spadkodawca (zmarły)", "Półłanek na Zarzeczu")
    ]),
    ("Paweł", "Chmarowic", "", "Kraśnik", "Rajca przysięgły kraśnicki, deputowany do działu Wardeszków (1679)", [
        w(226, 1679, "Paweł Chmarowic Rajca", "Deputowany radziecki", "Dział Wardeszków")
    ]),
    ("Jakub", "Młoczanowski", "[Moczanowski?]", "Kraśnik", "Rajca przysięgły kraśnicki (1678–1679)", [
        w(226, 1679, "Jakub Młoczanowski [lub Moczanowski?] Rajca", "Deputowany radziecki", "Dział Wardeszków"),
        w(242, 1678, "Jacobus Młoczanowski [lub Moczanowski?]", "Powód", "Spór z W. Sośką o zniewagę")
    ]),
    ("Krzysztof", "Pryszbak", "", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków i opiekun dzieci Kudrelika (1678–1679)", [
        w(226, 1679, "Krzysztof Pryszbak", "Świadek działu", "Dział Wardeszków"),
        w(233, 1678, "Christophorus Prysbak", "Opiekun małoletnich", "Spór o 70 złp za rolę na Budzyniu")
    ]),
    ("Stanisław", "Chagierowski", "[Chagierowicz?]", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków (1679)", [
        w(226, 1679, "Stanisław Chagierowski [lub Chagierowicz?]", "Świadek działu", "Dział Wardeszków")
    ]),
    ("Marcin", "Starybrat", "", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków (1679)", [
        w(226, 1679, "Marcin Stary Brat", "Świadek działu", "Dział Wardeszków")
    ]),
    ("Tomasz", "Jajczyk", "", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków i powód o szkodę w zbożu (1678–1679)", [
        w(226, 1679, "Thomasz Jajczyk", "Świadek działu", "Dział Wardeszków"),
        w(230, 1678, "Thomas Jajczyk", "Powód", "Szkoda w życie i pszenicy (po 8 snopków)")
    ]),
    ("Jan", "Tokarz", "", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków (1679)", [
        w(226, 1679, "Jan Tokarz", "Świadek działu", "Dział Wardeszków")
    ]),
    ("Kacper", "Świętek", "[Święch?]", "Kraśnik", "Przedmieszczanin, świadek działu Wardeszków (1679)", [
        w(226, 1679, "Kasper Świętek [lub Święch?]", "Świadek działu", "Dział Wardeszków")
    ]),
    ("Jan", "Tkaczyk", "", "Kraśnik", "Mieszczanin, uczestnik sprawy o bójkę z zięciem Kogutowicem (1678)", [
        w(230, 1678, "Joannes Tkaczyk", "Strona", "Zeznania świadków o bójce"),
        w(231, 1678, "Joannes Tkaczyk", "Strona", "Zeznanie Żyda Marka Ulanowskiego")
    ]),
    ("Zofia", "Pietruszkowa", "[Pietruchowa?]", "Kraśnik", "Wdowa, świadek w sprawie Jana Tkaczyka (1678)", [
        w(230, 1678, "Zophia Pietruszkowa [lub Pietruchowa?] Vidua", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Kogutowicz", "(nieznany z imienia)", "[Kogut?]", "Kraśnik", "Zięć wzmiankowany w bójce z żoną Tkaczyka (1678)", [
        w(230, 1678, "Kogutowicz [lub Kogut?]", "Uczestnik bójki", "Bójka przy domu"),
        w(231, 1678, "Zięć Kogutowy", "Uczestnik bójki", "Zajście pod piwnicą")
    ]),
    ("Zofia", "Durowa", "[Durowska?]", "Kraśnik", "Małżonka chłopowa, świadek w sprawie Tkaczyka (1678)", [
        w(231, 1678, "Zophia Durowa [lub Durowska?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Marek", "Ulanowski Żyd", "", "Kraśnik", "Stary Żyd kraśnicki, świadek przysięgły na rzecz Jana Tkaczyka (1678)", [
        w(231, 1678, "Stary Marek Ulanowski Judeus", "Świadek", "Przysięga według zakonu żydowskiego")
    ]),
    ("Jan", "Piotrowski", "", "Kraśnik", "Powód przeciwko Stanisławowi Młynarczykowi (1678)", [
        w(231, 1678, "Joannes Piotrowski", "Powód", "Dylacja ze Stanisławem Młynarczykiem")
    ]),
    ("Stanisław", "Młynarczyk", "[Młynarzowic?]", "Kraśnik", "Pozwany przez Jana Piotrowskiego (1678)", [
        w(231, 1678, "Stanislaus Młynarczyk [lub Młynarzowic?]", "Pozwany", "Sprawa z J. Piotrowskim")
    ]),
    ("Anna", "Boroniowa", "[Boroniówna?]", "Kraśnik", "Powódka przeciw zięciowi Jakubowi Wajdzikowi o żyto i 2 złp (1678)", [
        w(231, 1678, "Anna Boroniowa [lub Boroniowna?]", "Powódka", "Skarga na zięcia"),
        w(232, 1678, "Anna Boroniowa", "Powódka", "Dekret o podatki i 2 złp")
    ]),
    ("Jakub", "Wajdzik", "[Woydzik?]", "Kraśnik", "Zięć Anny Boroniowej, pozwany o pół korca żyta i 2 złp (1678)", [
        w(231, 1678, "Jacobus Wajdzik [lub Woydzik?]", "Pozwany", "Spór z teściową"),
        w(232, 1678, "Jacobus Wajdzik", "Pozwany", "Dekret z wadium 10 grzywien")
    ]),
    ("Ubald", "Janaszkowicz", "", "Kraśnik", "Wójt przysięgły kraśnicki (1678)", [
        w(232, 1678, "Ubald Janaszkowicz Wójt", "Wójt", "Kontrakt sprzedaży domu przy ul. Lubelskiej")
    ]),
    ("Wawrzyniec", "Zychowicz", "", "Kraśnik", "Mieszczanin sprzedający dom przy ul. Lubelskiej Żydom za 70 złp (1678)", [
        w(232, 1678, "Laurentius Zychowicz", "Sprzedający", "Dom na ul. Lubelskiej"),
        w(233, 1678, "Laurentius Zychowicz", "Sprzedający", "Cena 70 złp")
    ]),
    ("Barbara", "Zychowiczowa", "", "Kraśnik", "Żona Wawrzyńca Zychowicza, współsprzedająca dom przy ul. Lubelskiej (1678)", [
        w(232, 1678, "Barbara Zychowiczowa", "Współsprzedająca", "Dom na ul. Lubelskiej"),
        w(233, 1678, "Barbara Zychowiczowa", "Współsprzedająca", "Cena 70 złp")
    ]),
    ("Herszko", "Wigdorowicz Żyd", "", "Kraśnik", "Obywatel kraśnicki kupujący z Majerem Józefowicem dom na ul. Lubelskiej za 70 złp (1678)", [
        w(232, 1678, "Herszko Wigdorowicz Judeus", "Kupujący", "Dom na ul. Lubelskiej"),
        w(233, 1678, "Herszko Wigdorowicz Judeus", "Kupujący", "Cena 70 złp")
    ]),
    ("Majer", "Józefowicz Żyd", "", "Kraśnik", "Obywatel kraśnicki kupujący z Herszkiem Wigdorowiczem dom na ul. Lubelskiej za 70 złp (1678)", [
        w(232, 1678, "Maier Jozefowic Judeus", "Kupujący", "Dom na ul. Lubelskiej"),
        w(233, 1678, "Maier Jozefowic Judeus", "Kupujący", "Cena 70 złp")
    ]),
    ("Grzegorz", "Gucki", "", "Kraśnik", "Sąsiad sprzedawanego domu przy ul. Lubelskiej (1678)", [
        w(232, 1678, "Grzegorz Gucki", "Sąsiad posesji", "Miedza przy ul. Lubelskiej")
    ]),
    ("Adam", "Zdebek", "Zdeb", "Kraśnik", "Mieszczanin, powód o 70 złp za rolę na Budzyniu i pozwany o pobicia/obelgi (1678)", [
        w(233, 1678, "Adamus Zdebek", "Powód", "Spór o 70 złp z roli na Budzyniu"),
        w(239, 1678, "Adamus Zdeb", "Pozwany", "Pobicie służącej Zofii u Sendry"),
        w(240, 1678, "Adamus Zdebek", "Pozwany", "Protestacja W. Dudka"),
        w(243, 1678, "Adamus Zdeb", "Skazany", "Kara na szpital w sprawie J. Dudka")
    ]),
    ("Wojciech", "Tardzik", "[Twardzik?]", "Kraśnik", "Opiekun małoletnich dzieci zmarłego Macieja Kudrelika (1678)", [
        w(233, 1678, "Albertus Tardzik [lub Twardzik?]", "Opiekun małoletnich", "Rola na Budzyniu (120 złp)")
    ]),
    ("Maciej", "Kudrelik", "", "Kraśnik", "Zmarły mieszczanin, właściciel ćwierci roli na Budzyniu (przed 1678)", [
        w(233, 1678, "Mathias Kudrelik", "Zmarły (spadkodawca)", "Ćwierć roli na Budzyniu")
    ]),
    ("Andrzej", "Gmyta", "[Gamza?]", "Kraśnik", "Skarżący szlachcica Bełżyckiego (1678)", [
        w(234, 1678, "Andreas Gmyta [lub Gamza?]", "Powód", "Skarga na Bełżyckiego")
    ]),
    ("Bełżycki", "(nieznany z imienia)", "", "Kraśnik (szlachcic)", "Szlachcic pozwany przez Andrzeja Gmtyę (1678)", [
        w(234, 1678, "Gnosus Bełżycki", "Pozwany", "Wpis z listopada 1678")
    ]),
    ("Anna", "Pudka", "[Dudka?]", "Kraśnik", "Córka Wojciecha Kaglika, obdukcja ran (1678)", [
        w(234, 1678, "Anna Pudka [lub Dudka?] filia Alberti Kaglik", "Poszkodowana", "Obdukcja ran na plecach i włosów")
    ]),
    ("Wojciech", "Kaglik", "[Kąglik?]", "Kraśnik", "Szewc na ul. Lubelskiej, ojciec Anny Pudki (1678)", [
        w(234, 1678, "Albertus Kaglik [lub Kąglik?]", "Ojciec poszkodowanej", "Obdukcja córki"),
        w(235, 1678, "Albertus Kaglik sutor", "Szewc / sąsiad", "Sąsiad na ul. Lubelskiej")
    ]),
    ("Stanisław", "Grotka", "[Grotko?]", "Kraśnik", "Tkacz (textor), dłużnik 20 złp (1678)", [
        w(234, 1678, "Stanislaus Grotka [lub Grotko?] textor", "Tkacz (dłużnik)", "Dług 20 złp")
    ]),
    ("Andrzej", "Rzepka", "", "Kraśnik", "Strona w sprawie długu tkacza Stanisława Grotki (1678)", [
        w(234, 1678, "Andreas Rzepka", "Wierzyciel", "20 złp od tkacza Grotki")
    ]),
    ("Andrzej", "Jamiołek", "[Janik?]", "Sułów", "Powód z Sułowa przeciw Janowi Gurskiemu (1678)", [
        w(234, 1678, "Andreas Jamiołek [lub Janik?] de Sulow", "Powód", "Spór z J. Gurskim")
    ]),
    ("Jan", "Gurski", "[Gusik?]", "Kraśnik", "Pozwany przez Andrzeja Jamiołka z Sułowa (1678)", [
        w(234, 1678, "Joannes Gurski [lub Gusik?]", "Pozwany", "Obdukcja rany")
    ]),
    ("Agnieszka", "Kępina", "[Kępczyna?]", "Kraśnik", "Strona w sprawie z Wojciechem Kłobuckim (1678)", [
        w(234, 1678, "Agnes Kępina [lub Kępczyna?]", "Pozwana", "Oczyszczenie pod sumieniem")
    ]),
    ("Wojciech", "Kłobucki", "[Kłobuś?]", "Kraśnik", "Strona w sprawie z Agnieszką Kępiną (1678)", [
        w(234, 1678, "Albertus Kłobucki [lub Kłobuś?]", "Powód", "Sprawa z A. Kępiną")
    ]),
    ("Agnieszka", "Kłobucka", "", "Kraśnik", "Powódka przeciw Stanisławowi (1678)", [
        w(234, 1678, "Agnes Kłobucka", "Powódka", "Spór ze Stanisławem")
    ]),
    ("Wojciech", "Janaszkowicz", "", "Kraśnik", "Wójt kraśnicki, w którego domu zawarto kupno domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Albertus Janaszkowicz Advocatus", "Wójt", "Transakcja Rzepki z Gotarczykową")
    ]),
    ("Anna", "Grymuzianka", "[Grzymuszanka?]", "Kraśnik", "Żona Macieja Gotarczyka, sprzedająca dom na ul. Lubelskiej za 170 złp (1678)", [
        w(235, 1678, "Anna Grimuzianka [lub Grzymuszanka?]", "Sprzedająca", "Dom na ul. Lubelskiej za 170 złp")
    ]),
    ("Maciej", "Gotarczyk", "[Gotardzik?]", "Kraśnik", "Mąż Anny Grymuzianki, wyrażający zgodę na sprzedaż domu (1678)", [
        w(235, 1678, "Matthias Gotarczyk [lub Gotardzik?]", "Mąż sprzedającej", "Zgoda na sprzedaż domu")
    ]),
    ("Jan", "Rzepka", "", "Kraśnik", "Nabywca domu na ul. Lubelskiej za 170 złp (1678)", [
        w(235, 1678, "Joannes Rzepka", "Kupujący", "Dom za 170 złp (zadatek 100 złp)")
    ]),
    ("Katarzyna", "Rzepkowa", "", "Kraśnik", "Żona Jana Rzepki, współnabywczyni domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Catherina Rzepkowa", "Współkupująca", "Dom na ul. Lubelskiej")
    ]),
    ("Marcin", "Milk", "", "Kraśnik", "Stary rajca (consul antiquus), świadek transakcji na ul. Lubelskiej (1678)", [
        w(235, 1678, "Martinus Milk consul antiquus", "Świadek (stary rajca)", "Kontrakt 170 złp")
    ]),
    ("Marcin", "Krasowicz", "", "Kraśnik", "Ławnik przysięgły, świadek transakcji na ul. Lubelskiej (1678)", [
        w(235, 1678, "Martinus Krasowicz scabinus", "Świadek (ławnik)", "Kontrakt 170 złp")
    ]),
    ("Andrzej", "Jurzyk", "", "Kraśnik", "Ławnik przysięgły, świadek transakcji na ul. Lubelskiej (1678)", [
        w(235, 1678, "Andreas Jurzyk scabinus", "Świadek (ławnik)", "Kontrakt 170 złp")
    ]),
    ("Szymon", "Łączkowski", "", "Kraśnik", "Świadek transakcji kupna domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Simon Laczkowski", "Świadek", "Kontrakt 170 złp")
    ]),
    ("Andrzej", "Ligoń", "", "Kraśnik", "Świadek transakcji kupna domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Andreas Ligoń", "Świadek", "Kontrakt 170 złp")
    ]),
    ("Andrzej", "Pacyka", "", "Kraśnik", "Świadek transakcji kupna domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Andreas Pacyka", "Świadek", "Kontrakt 170 złp")
    ]),
    ("Jan", "Rymarczyk", "", "Kraśnik", "Świadek transakcji kupna domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Joannes Rymarczyk", "Świadek", "Kontrakt 170 złp")
    ]),
    ("Stanisław", "Rymarczyk", "", "Kraśnik", "Świadek transakcji kupna domu na ul. Lubelskiej (1678)", [
        w(235, 1678, "Stanislaus Rymarczyk", "Świadek", "Kontrakt 170 złp")
    ]),
    ("Jan", "Szczepanik", "", "Kraśnik", "Rzeźnik (lanio), pozwany w sprawie o suknię (1678)", [
        w(235, 1678, "Szczepanik lanio", "Rzeźnik (pozwany)", "Spór o suknię"),
        w(237, 1678, "Joannes Szczepanik", "Pozwany", "Spór z Marcinem Dudą o suknię")
    ]),
    ("Jan", "Piekarzyk", "[Piekarczyk?]", "Kraśnik", "Powód przeciw Mrowczynie o słowa obelżywe (1678)", [
        w(236, 1678, "Joannes Piekarzyk [lub Piekarczyk?]", "Powód", "Spór o zniesławienie")
    ]),
    ("Barbara", "Badalówna", "[Bądalówna?]", "Kraśnik", "Świadek w sprawie Jana Piekarzyka przeciw Mrowczynie (1678)", [
        w(236, 1678, "Barbara Badalowna [lub Bądalówna?]", "Świadek", "Zeznanie o zajściu w izbie")
    ]),
    ("Mrowczyna", "(nieznana z imienia)", "", "Kraśnik", "Skazana na więzienie i grzywny za obelgi (1678)", [
        w(236, 1678, "Mrowczyna", "Skazana", "Kara więzienia i grzywny")
    ]),
    ("Wawrzyniec", "Kramarczyk", "", "Kraśnik", "Zobowiązany do przysięgi w sporze z Żydem Ickiem o woły (1678)", [
        w(236, 1678, "Laurentius Kramarczyk", "Strona", "Odgonienie wołów do Lublina")
    ]),
    ("Icko", "Żyd", "[Jisko?]", "Kraśnik", "Strona w sporze z Wawrzyńcem Kramarczykiem o woły i kopę na polu (1678)", [
        w(236, 1678, "Icko [lub Jisko?] Judeus", "Strona", "Spór o woły i szkodę")
    ]),
    ("Bartłomiej", "Płaza", "[Płasa?]", "Kraśnik", "Skarżący Stanisława Płachowicza o niestawiennictwo (1678)", [
        w(236, 1678, "Bartolomeus Płaza [lub Płasa?]", "Powód", "Skarga na niestawiennictwo")
    ]),
    ("Stanisław", "Płachowicz", "[Błachowicz?]", "Kraśnik", "Pozwany przez Bartłomieja Płazę (1678)", [
        w(236, 1678, "Stanislaus Płachowicz [lub Błachowicz?]", "Pozwany", "Niestawiennictwo")
    ]),
    ("Paweł", "Kępka", "", "Kraśnik", "Powód przeciw Andrzejowi Paduszkowi i Tomaszowi Dziubkowi o pobicie (1678)", [
        w(237, 1678, "Paulus Kępka", "Powód", "Sprawa o pobicie")
    ]),
    ("Andrzej", "Paduszek", "", "Kraśnik", "Skazany na 2 grzywny za pobicie Pawła Kępki, apelujący do rajców (1678)", [
        w(237, 1678, "Andreas Paduszek", "Skazany / Apelujący", "2 grzywny za rany")
    ]),
    ("Tomasz", "Dziubek", "[Dzibek?]", "Kraśnik", "Współpozwany o pobicie Pawła Kępki (1678)", [
        w(237, 1678, "Thomas Dziubek [lub Dzibek?]", "Pozwany", "Sprawa o pobicie")
    ]),
    ("Marcin", "Duda", "", "Fałkowo [Falgovo?]", "Powód z Fałkowa przeciw Janowi Szczepanikowi o suknię (1678)", [
        w(237, 1678, "Martinus Duda de Falgovo [lub Fałkowo?]", "Powód", "Spór o suknię")
    ]),
    ("Zofia", "Dubajowa", "", "Kraśnik", "Skarżąca Stanisława Sokoła o niestawiennictwo do przysięgi (1678)", [
        w(237, 1678, "Zophia Dubajowa", "Powódka", "Gotowość do przysięgi")
    ]),
    ("Stanisław", "Sokół", "", "Kraśnik", "Pozwany przez Zofię Dubajową (1678)", [
        w(237, 1678, "Stanislaus Sokół", "Pozwany", "Niestawiennictwo do przysięgi")
    ]),
    ("Augustyn", "Marek", "", "Kraśnik", "Pozwany o szkodę w ogrodzie przez świnie (1678)", [
        w(238, 1678, "Augustinus Marek", "Pozwany", "Szkoda w ogrodzie")
    ]),
    ("Wojciech", "Kogut", "[Kozaj?]", "Kraśnik", "Powód przeciw Pawłowi Różyńskiemu o zniewagę (1678)", [
        w(238, 1678, "Albertus Kogut [lub Kozaj?]", "Powód", "Kontumacja na P. Różyńskiego")
    ]),
    ("Paweł", "Różyński", "Rozyński", "Kraśnik", "Kontumax w sprawie Wojciecha Koguta i uczestnik bójki w gospodzie Strzyżowskiego (1678)", [
        w(238, 1678, "Paulus Rozyński", "Kontumax", "Sprawa o zniewagę"),
        w(249, 1678, "Paweł Różyński", "Uczestnik zajścia", "Kłótnia w gospodzie Strzyżowskiego")
    ]),
    ("Wawrzyniec", "Dudek", "[Dudka?]", "Kraśnik", "Świadek, opiekun dzieci Chudzika oraz protestujący przeciw Zdebkowi (1678)", [
        w(239, 1678, "Wawrzyniec Dudek [lub Dudka?]", "Świadek", "Sprawa służącej Sendry"),
        w(240, 1678, "Laurentius Dudek", "Protestujący", "Przeciw Adamowi Zdebkowi"),
        w(242, 1678, "Laurentius Dudek", "Opiekun sukcesorów", "Spór spadkowy Chudzików"),
        w(245, 1678, "Wawrzyniec Dudek", "Strona (mąż Katarzyny?)", "Spór spadkowy Chudzików")
    ]),
    ("Sendra", "Żydówka", "", "Kraśnik", "Prowadząca browar na Rynku, pracodawczyni służącej Zofii (1678)", [
        w(239, 1678, "Sendra Judaea", "Świadek tła / Pracodawczyni", "Browar na Rynku")
    ]),
    ("Muszyna", "Żydówka", "[Chuszyna?]", "Kraśnik", "Świadek w sprawie pobicia w browarze Sendry (1678)", [
        w(239, 1678, "Muszyna [lub Chuszyna?] Judaea", "Świadek", "Zeznanie pod sumieniem")
    ]),
    ("Zofia", "(służąca Sendry)", "", "Kraśnik", "Służąca Żydówki Sendry, pobita przez Adama Zdebka (1678)", [
        w(239, 1678, "Sophia Ancilla Sendrae Judeae", "Powódka", "Pobicie w browarze")
    ]),
    ("Jan", "Połetekowicz", "[Połekoński?]", "Kraśnik", "Powód przeciw Jakubowi Sobolewskiemu o 12 [17?] złp (1678)", [
        w(240, 1678, "Joannes Połetekowicz [lub Połekoński?]", "Powód", "Dekret o 12 [17?] złp")
    ]),
    ("Jakub", "Sobolewski", "[Sobolczyk?]", "Kraśnik", "Pozwany przez Jana Połetekowicza o 12 [17?] złp (1678)", [
        w(240, 1678, "Jacobus Sobolewski [lub Sobolczyk?]", "Pozwany", "Nakaz spłaty za 2 niedziele")
    ]),
    ("Sebastian", "Bałuszowic", "", "Kraśnik", "Ławnik przysięgły składający relację o zapisie pogrzebowym na Konwent (1678)", [
        w(240, 1678, "Sobestianus Bałuszowic Scab. Jur.", "Ławnik", "Relacja o 50 złp Niebieskiej")
    ]),
    ("Chubetowska", "(nieznana z imienia)", "[Chubetowa?]", "Kraśnik", "Poddanka kraśnicka wnosząca o relację w sprawie zapisu 50 złp (1678)", [
        w(240, 1678, "Chubetowska [lub Chubetowa?]", "Wnosząca", "Zapis pośmiertny 50 złp")
    ]),
    ("Niebieska", "(nieznana z imienia)", "[Nieborska?]", "Budzyń / Kraśnik", "Zmarła chora z Budzynia, zapisująca 50 złp na mszę i pogrzeb w Konwencie Kraśnickim (przed 1678)", [
        w(240, 1678, "Niebieska [lub Nieborska?]", "Zmarła (testatorka)", "50 złp dla Konwentu Kraśnickiego"),
        w(242, 1678, "Niebieska [lub Nieborska?]", "Matka (zmarła)", "Pierwsza żona W. Chudzika")
    ]),
    ("Michał", "Hubilowicz", "[Kubiłowicz?]", "Kraśnik", "Przechowujący pieniądze zmarłej Niebieskiej (1678)", [
        w(240, 1678, "Michał Hubilowicz [lub Kubiłowicz?]", "Depozytariusz", "50 złp po Niebieskiej")
    ]),
    ("Jakub", "Sobieszowski", "", "Kraśnik", "Podstarości kraśnicki, opiekun pochówku Niebieskiej z jej zapisu (1678)", [
        w(240, 1678, "Pan Sobieszowski", "Depozytariusz / Wykonawca", "Pogrzeb w Konwencie Kraśnickim")
    ]),
    ("Józef", "Groch", "", "Kraśnik", "Protestujący przeciwko Stanisławowi Częstochowicowi o obelgi (1678)", [
        w(241, 1678, "Josephus Groch", "Protestujący", "Przeciw Częstochowicowi")
    ]),
    ("Stanisław", "Częstochowic", "", "Kraśnik", "Pozwany w protestacji Józefa Grocha o zuchwałe słowa (1678)", [
        w(241, 1678, "Stanislaus Częstochowic", "Pozwany", "Protestacja J. Grocha")
    ]),
    ("Marcin", "Kowalikowic", "", "Kraśnik", "Powód w sprawie o 2 złp za robotę (1678)", [
        w(241, 1678, "Martinus Kowalikowic", "Powód", "2 złp za robotę")
    ]),
    ("Krzysztof", "Przyczak", "[Pryszbak?]", "Kraśnik", "Powód przeciw Janowi Kudrelikowi o znieważenie Wójta Gromadzkiego (1678)", [
        w(241, 1678, "Christophorus Przyczak [lub Pryszbak?]", "Powód", "Obrona autorytetu Wójta Gromadzkiego")
    ]),
    ("Jan", "Kudrelik", "", "Kraśnik", "Skazany za znieważenie Wójta Gromadzkiego (1678)", [
        w(241, 1678, "Joannes Kudrelik", "Pozwany", "Znieważenie Wójta Gromadzkiego")
    ]),
    ("Maciej", "Sarniak", "[Sarnik?]", "Kraśnik", "Pozwany przez pana Paszkiewicza (1678)", [
        w(241, 1678, "Mathias Sarniak [lub Sarnik?]", "Pozwany", "Dylacja na świadków")
    ]),
    ("Wawrzyniec", "Sośka", "[Sówka?]", "Kraśnik", "Pozwany z żoną przez Jakuba Młoczanowskiego o zniewagę (1678)", [
        w(242, 1678, "Laurentius Sośka [lub Sówka?]", "Pozwany", "Spór o zniewagę")
    ]),
    ("Wawrzyniec", "Chudzik Senior", "", "Kraśnik", "Zmarły ojciec Jana, Wojciecha, Katarzyny, Jadwigi i Maryny Chudzików (przed 1678)", [
        w(242, 1678, "Laurentius Chudzik Senior", "Zmarły (spadkodawca)", "Domek na przedmieściu"),
        w(245, 1678, "Laurentius Chudzik", "Spadkodawca", "Spór o spłatę domku"),
        w(246, 1678, "Wawrzyniec Chudzik", "Spadkodawca", "32 złp czystej masy spadkowej")
    ]),
    ("Jan", "Chudzik", "", "Kraśnik", "Syn Wawrzyńca Chudzika z drugiej żony, pozwany przez rodzeństwo przyrodnie o spłatę domku (1678)", [
        w(242, 1678, "Joannes Chudzik", "Pozwany (brat przyrodni)", "Domek po ojcu"),
        w(243, 1678, "Jan Chudzik", "Pozwany", "Obrona o utrzymanie domu"),
        w(245, 1678, "Joannes Chudzik", "Pozwany", "Spłata rodzeństwa"),
        w(246, 1678, "Jan Chudzik", "Pozwany", "Rozliczenie 32 złp"),
        w(247, 1678, "Jan Chudzik", "Lokator / Dłużnik", "4 złp arendy rocznie")
    ]),
    ("Wojciech", "Chudzik", "[Kudzik?]", "Kraśnik", "Syn Wawrzyńca Chudzika, spadkobierca 8 złp z domku ojcowskiego (1678)", [
        w(242, 1678, "Wojciech Chudzik", "Spadkobierca", "Domek po ojcu"),
        w(245, 1678, "Wojciech Chudzik", "Spadkobierca", "Spłata domku"),
        w(246, 1678, "Wojciech Chudzik", "Spadkobierca", "8 złp udziału"),
        w(247, 1678, "Wojciech Chudzik", "Spadkobierca", "Pod kuratelą opiekunów"),
        w(248, 1678, "Albertus Chudzik", "Powód", "Spór z M. Kępką o suknię")
    ]),
    ("Katarzyna", "Chudzikówna", "", "Kraśnik", "Córka Wawrzyńca Chudzika, spadkobierczyni 8 złp z domku ojcowskiego (1678)", [
        w(242, 1678, "Katarzyna Chudzikówna", "Spadkobierczyni", "Domek po ojcu"),
        w(245, 1678, "Katarzyna Chudzikówna", "Spadkobierczyni", "Spłata domku"),
        w(246, 1678, "Katarzyna Chudzikówna", "Spadkobierczyni", "8 złp udziału"),
        w(247, 1678, "Katarzyna Chudzikówna", "Spadkobierczyni", "8 złp udziału")
    ]),
    ("Jadwiga", "Chudzikówna", "", "Kraśnik", "Córka Wawrzyńca Chudzika, spadkobierczyni 8 złp z domku ojcowskiego (1678)", [
        w(242, 1678, "Jadwiga Chudzikówna", "Spadkobierczyni", "Domek po ojcu"),
        w(245, 1678, "Jadwiga Chudzikówna", "Spadkobierczyni", "Spłata domku"),
        w(246, 1678, "Jadwiga Chudzikówna", "Spadkobierczyni", "8 złp udziału"),
        w(247, 1678, "Jadwiga Chudzikówna", "Spadkobierczyni", "8 złp udziału")
    ]),
    ("Maryna", "Chudzikówna", "", "Kraków / Kraśnik", "Córka Wawrzyńca Chudzika zamężna w Krakowie, spadkobierczyni 8 złp z domku (1678)", [
        w(242, 1678, "Maryna Chudzikówna", "Spadkobierczyni", "Domek po ojcu"),
        w(245, 1678, "Maryna z Krakowa", "Spadkobierczyni", "Przybyła z Krakowa na dział"),
        w(246, 1678, "Maryna Chudzikówna", "Spadkobierczyni", "8 złp udziału"),
        w(247, 1678, "Maryna Chudzikówna", "Spadkobierczyni", "8 złp udziału")
    ]),
    ("Tomasz", "Oparowski", "[Opatowski?]", "Kraśnik", "Opiekun małoletnich sukcesorów Wawrzyńca Chudzika (1678)", [
        w(242, 1678, "Tomasz Oparowski", "Opiekun sukcesorów", "Sprawa domku Chudzików"),
        w(245, 1678, "Tomasz Oparowski", "Opiekun sukcesorów", "Spłata domku"),
        w(247, 1678, "Tomasz Oparowski", "Opiekun kuratorski", "Zarząd udziałami małoletnich")
    ]),
    ("Jan", "Dudek", "", "Kraśnik", "Powód przeciw Adamowi Zdebkowi o zniewagę (1678)", [
        w(243, 1678, "Joannes Dudek", "Powód", "Kara na szpital dla Zdebka")
    ]),
    ("Augustyn", "Maraszek", "[Marszałek?]", "Kraśnik", "Kontumax z instancji Ignacego Baranowskiego (1678)", [
        w(243, 1678, "Augustinus Maraszek [lub Marszałek?]", "Kontumax", "Spór z I. Baranowskim")
    ]),
    ("Ignacy", "Baranowski", "[Baranowicz?]", "Kraśnik", "Powód w sprawie przeciw Augustynowi Maraszkowi (1678)", [
        w(243, 1678, "Ignatius Baranowski [lub Baranowicz?]", "Powód", "Kontumacja na Maraszka")
    ]),
    ("Jan", "Muszyński", "[Sosnowski?]", "Kraśnik", "Sługa wójtowski składający relację z pozwania (1678)", [
        w(243, 1678, "Jan Muszyński [lub Sosnowski?]", "Sługa wójtowski", "Relacja z niestawiennictwa")
    ]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Wierzyciel Żyda Marka Chai o 20 złp na garniec gorzałczany i 33 złp na słodownię (1678)", [
        w(244, 1678, "Petrus Kołodziej", "Powód", "Garniec gorzałczany i słodownia"),
        w(245, 1678, "Petrus Kołodziej", "Powód", "Dekret pod 10 grzywnami"),
        w(250, 1678, "Petrus Kołodziej", "Powód", "Zeznanie J. Guckiego o browarze")
    ]),
    ("Marek", "Chaim Żyd", "Chaia", "Kraśnik", "Żyd kraśnicki pozwany przez Piotra Kołodzieja o garniec gorzałczany i słodownię (1678)", [
        w(244, 1678, "Marek Chaia [lub Chaim?] Judeus", "Pozwany", "20 złp na garniec i 33 złp na słodownię"),
        w(245, 1678, "Marek Chaia", "Pozwany", "Dekret sądu wójtowskiego"),
        w(250, 1678, "Marek Judeus", "Pozwany", "Wywóz z browaru")
    ]),
    ("Sebastian", "Mazurek", "[Mazurkiewicz?]", "Kraśnik", "Opiekun małoletnich dzieci zmarłego Wawrzyńca Chudzika (1678)", [
        w(247, 1678, "Sobestian Mazurek [lub Mazurkiewicz?]", "Opiekun kuratorski", "Zarząd majątkiem Chudzików")
    ]),
    ("Stanisław", "Majerowski", "[Mazurkowski?]", "Kraśnik", "Protestujący przeciw młynarzowi Bartłomiejowi Wilkowi o krwawe pobicie na drodze (1678)", [
        w(247, 1678, "Stanislaus Majerowski [lub Mazurkowski?]", "Poszkodowany", "Pobicie na drodze"),
        w(248, 1678, "Stanislaus Majerowski", "Poszkodowany", "Obdukcja ran skroni, nosa i policzka")
    ]),
    ("Bartłomiej", "Wilk", "", "Przedbórz [Podgórze?]", "Młynarz oskarżony o krwawe pobicie Stanisława Majerowskiego (1678)", [
        w(247, 1678, "Bartholomeus Wilk Molitor de Przedbórz [lub Podgórze?]", "Młynarz (pozwany)", "Pobicie na drodze"),
        w(248, 1678, "Bartłomiej Wilk młynarz", "Pozwany", "Obdukcja ran ofiary")
    ]),
    ("Maciej", "Kempka", "Kępka", "Kraśnik", "Pozwany przez Wojciecha Chudzika o zwrot zastawionej sukni (1678)", [
        w(248, 1678, "Mathias Kempka", "Pozwany", "Zastaw sukni przy oraniu")
    ]),
    ("Grzegorz", "Strzyżowski", "", "Kraśnik", "Gospodarz, pokrzywdzony w bójce przez Pawła Różyńskiego i jego syna (1678)", [
        w(248, 1678, "Gregorius Strzyżowski", "Powód", "Inkwizycja w sprawie bójki"),
        w(249, 1678, "Gregorius Strzyżowski", "Powód", "Zeznania 3 świadków")
    ]),
    ("Sebastian", "Śliwicki", "[Siedlecki?]", "Kraśnik", "Świadek na rzecz Grzegorza Strzyżowskiego (1678)", [
        w(248, 1678, "Sebastian Śliwicki [lub Siedlecki?]", "Świadek", "Zajście w gospodzie"),
        w(249, 1678, "Sebastian Śliwicki", "Świadek", "Dokończenie zeznania")
    ]),
    ("Pawełek", "Różyński", "Rozyński", "Kraśnik", "Syn Pawła Różyńskiego, uczestnik zajścia w gospodzie Strzyżowskiego (1678)", [
        w(249, 1678, "Pawełek syn Różyńskiego", "Uczestnik zajścia", "Obelgi i kłótnia o czapkę")
    ]),
    ("Jerzy", "Mazur", "Jędrzej Mazur", "Kraśnik", "Świadek w sprawie Grzegorza Strzyżowskiego (1678)", [
        w(249, 1678, "Jerzy [lub Jędrzej] Mazur", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Stanisław", "Grymowicz", "", "Kraśnik", "Mieszczanin kraśnicki, świadek w sprawie Strzyżowskiego (1678)", [
        w(249, 1678, "Stanislaus Grymowicz", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Jakub", "Gucki", "[Guzik?]", "Kraśnik", "Parobek, świadek na rzecz Piotra Kołodzieja przeciw Żydowi Markowi (1678)", [
        w(250, 1678, "Jakub Gucki [lub Guzik?] Parobek", "Świadek (parobek)", "Wywóz z browaru")
    ]),
    ("Paweł", "Łonkowicz", "[Bąkowicz?]", "Kraśnik", "Powód w sprawie o najście i czeladź (1678)", [
        w(250, 1678, "Paulus Łonkowicz [lub Bąkowicz?]", "Powód", "Spór o najście i czeladź")
    ]),
    ("Bartłomiej", "Dudek", "", "Kraśnik", "Świadek w sprawie zajścia przy ogrodzie (1678)", [
        w(250, 1678, "Bartłomiej Dudek", "Świadek", "Zajście przy ogrodzie")
    ]),
    ("Łukasz", "Bieliński", "", "Kraśnik", "Powód w sprawie o zniewagę i pobicie (1678)", [
        w(250, 1678, "Łukasz Bieliński", "Powód", "Wyrok z karą na szpital")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, rec in enumerate(gen_data, start=1):
    rec["lp"] = idx

with open("gen_data_j23_part10.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja / Rola", "Warianty nazwiska", "Skany", "Zakres lat", "Liczba wystąpień"])
    for rec in gen_data:
        writer.writerow([
            rec["lp"],
            rec["nazwisko"],
            rec["imie"],
            rec["miejsce"],
            rec["funkcja"],
            rec["wariant_nazwiska"],
            rec["skany_roboczo"],
            rec["zakres_lat"],
            rec["liczba_wystapien"],
        ])

print(f"Zapisano gen_data_j23_part10.json ({len(gen_data)} unikalnych profili) oraz zaktualizowano CSV.")
