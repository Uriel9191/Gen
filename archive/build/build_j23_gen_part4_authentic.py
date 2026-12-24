import csv
import json

with open("gen_data_j23_part3.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1681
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
    ("Paweł", "Chmarowic", "", "Kraśnik", "Strona spraw opiekuńczych i niestannego (1674, 1682)", [w(76, 1674, "Paulus Chmarowic", "Niestanny", "Pozew Stanisława Nawrockiego"), w(82, 1682, "Paulus Chmarowic", "Pozwany ojciec", "Sprawa opiekuńcza o 45 złp"), w(95, 1682, "Paulus Chmarowic", "Pozwany", "Intromisja i areszt pola Wronińskiego"), w(96, 1682, "Paulus Chmarowic", "Kwitowany", "Kwitacja na 75 złp dla Marianny Komieronki")]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Powód w sprawach przeciwko Chmarowicowi i Biegajowi", [w(76, 1674, "Stanisław Nawrocki", "Powód", "Niestanne Pawła Chmarowica"), w(85, 1681, "Stanisław Nawrocki", "Powód", "Niestanne Grzegorza Biegaja")]),
    ("Jakub", "Lisek", "", "Kraśnik", "Powód o 7 złp za rolę (1674)", [w(76, 1674, "Jacobus Lisek", "Powód", "7 złp za rolę")]),
    ("Maciej", "Szczepik", "[Szezepik?]", "Kraśnik", "Pozwany o 7 złp za rolę (1674)", [w(76, 1674, "Mathias Szczepik [Szezepik?]", "Pozwany", "Dylacja na spłatę 7 złp")]),
    ("Katarzyna", "Kudelina", "[Kudlina?]", "Kraśnik", "Strona zeznania świadka (1674)", [w(76, 1674, "Catharina Kudelina [Kudlina?]", "Strona", "Testimonium świadka")]),
    ("Zofia", "Kudlina", "[Kudelina?]", "Kraśnik", "Uczestniczka zajścia przed domem (1674)", [w(76, 1674, "Zofia Kudlina [Kudelina?]", "Uczestniczka zajścia", "Zeznanie świadka Jakuba")]),
    ("Maryna", "Kadziebkowa", "[Kadziebkowa?]", "Kraśnik", "Uczestniczka zajścia przed domem (1674)", [w(76, 1674, "Maryna Kadziebkowa [?]", "Uczestniczka zajścia", "Zeznanie świadka Jakuba")]),
    ("Abraham", "Żyd", "", "Kraśnik", "Poszkodowany (obdukcja ran w 1674 r.)", [w(77, 1674, "Abraham Żyd", "Poszkodowany", "Pobicie przez karczmarza Piotra Rzepkę")]),
    ("Ubald", "Janaszkowic", "", "Kraśnik", "Wójt kraśnicki delegujący ławników", [w(77, 1674, "Ubald Janaszkowic", "Wójt", "Obdukcje Abrahama Żyda i Kostki"), w(78, 1674, "Ubald Janaszkowic", "Wójt", "Obdukcja Biernatka i litkup Zająca"), w(79, 1682, "Ubald Janaszkowic", "Wójt", "Rezygnacja roli Tokarza"), w(85, 1681, "Ubald Janaszkowic", "Wójt", "Obdukcja Zofii Kempkówny"), w(86, 1681, "Ubald Janaszkowic", "Wójt", "Wizje szkód"), w(89, 1681, "Ubald Janaszkowic", "Wójt", "Obdukcja Agnieszki Bakalarki"), w(100, 1682, "Ubaldus Janaszkowic", "Wójt i sędzia", "Sąd wielki gajony")]),
    ("Maciej", "Dabiński", "[Dabkowski?]", "Kraśnik", "Ławnik przysięgły kraśnicki (1674)", [w(77, 1674, "Maciej Dabiński [Dabkowski?]", "Ławnik", "Obdukcja Abrahama Żyda")]),
    ("Sebastian", "Balusiewic", "Balusowic", "Kraśnik", "Ławnik i strona sporów z Marcinem Sitarskim oraz opiekun Rogalewskich", [w(77, 1674, "Sebastian Balusowic", "Ławnik", "Obdukcje"), w(78, 1674, "Sebastian Balusowic", "Ławnik", "Obdukcja Biernatka"), w(79, 1682, "Sebastian Balusiewic", "Powód", "Spór z Marcinem Sitarskim"), w(80, 1682, "Sebastian Balusiewic", "Powód", "Świadkowie przeciwko Sitarskiemu"), w(82, 1682, "Sebastian Balusiewic", "Powód", "Termin na ugodę z Sitarskim"), w(88, 1681, "Sebastian Balusiewic", "Świadek / ławnik", "Zeznanie w sprawie sukni Łyżkowica"), w(89, 1681, "Sebastian Balusiewic", "Ławnik", "Obdukcja Agnieszki Bakalarki"), w(90, 1681, "Sebastian Balusiewic", "Ławnik", "Wizja szkody w kapuście"), w(91, 1681, "Sebastian Balusiewic", "Opiekun", "Sprawa Rogalewskich"), w(93, 1681, "Sebastian Balusiewic", "Opiekun", "Dobra Rogalewskich"), w(95, 1682, "Sebastian Balusiewic", "Ławnik", "Intromisja w pole Wronińskie")]),
    ("Piotr", "Rzepka", "", "Kraśnik / Wólka [?]", "Karczmarz oskarżony o pobicie Abrahama Żyda (1674)", [w(77, 1674, "Piotr Rzepka karczmarz", "Sprawca pobicia", "Pobicie Abrahama Żyda")]),
    ("Wojciech", "Kostka", "", "Kraśnik", "Poszkodowany (obdukcja ran zadanych przez brata Marcina, 1674)", [w(77, 1674, "Albertus Kostka", "Poszkodowany", "Obdukcja ran"), w(78, 1674, "Wojciech Kostka", "Poszkodowany", "Oskarżenie brata Marcina")]),
    ("Michał", "Dulikowic", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1674)", [w(77, 1674, "Michał Dulikowic", "Ławnik", "Obdukcja Wojciecha Kostki"), w(78, 1674, "Michał Dulikowic", "Ławnik", "Obdukcja Macieja Biernatka")]),
    ("Marcin", "Kostka", "", "Kraśnik", "Brat Wojciecha Kostki, oskarżony o jego pobicie (1674)", [w(78, 1674, "Marcin brat rodzony", "Sprawca pobicia", "Pobicie brata Wojciecha Kostki")]),
    ("Maciej", "Biernatek", "", "Kraśnik (Przedmieście)", "Przedmieszczanin poddany obdukcji ran (1674)", [w(78, 1674, "Mathias Biernatek", "Poszkodowany", "Obdukcja ran ręki i łopatki")]),
    ("Karol", "Gąsiorczyk", "[Gajowczyk?] Szczygłowy", "Kraśnik", "Sprawca pobicia Macieja Biernatka (1674)", [w(78, 1674, "Gąsiorczyk [Gajowczyk?] Karol Szczygłowy", "Sprawca pobicia", "Pobicie Biernatka")]),
    ("Mosiek", "Koplik Żyd", "", "Kraśnik", "Uczestnik litkupu z Wawrzyńcem Zającem (1674)", [w(78, 1674, "Moszko Koplik Judaeus", "Strona litkupu", "Litkup z Zającem")]),
    ("Wawrzyniec", "Zając", "", "Kraśnik", "Mieszczanin kraśnicki, strona litkupu (1674)", [w(78, 1674, "Laurentius Zając", "Strona litkupu", "Litkup z Mośkiem Koplikiem")]),
    ("Elżbieta", "Zającowa", "", "Kraśnik", "Żona Wawrzyńca Zająca, strona litkupu (1674)", [w(78, 1674, "Elżbieta małżonka Zająca", "Strona litkupu", "Litkup z Mośkiem Koplikiem")]),
    ("Wawrzyniec", "Przypiec", "[Przypiec?]", "Kraśnik", "Świadek przy litkupie Zająca i Koplika (1674)", [w(78, 1674, "Wawrzyniec Przypiec [?]", "Świadek", "Litkup")]),
    ("Bartłomiej", "Grudniewicz", "", "Kraśnik", "Powód przeciwko Marcinowi Sitarskiemu i Czeszkowicowi", [w(79, 1682, "Bartholomaeus Grudniewicz", "Powód", "Ugoda z Sitarskim w domu Barankowicza"), w(86, 1681, "Bartholomaeus Grudniewicz", "Poszkodowany", "Szkoda w ogrodzie"), w(88, 1681, "Bartholomaeus Grudniewicz", "Powód", "Sprawa z Czeszkowicem")]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Pozwany przez Grudniewicza i Balusiewica o pobicie (1682)", [w(79, 1682, "Martinus Sitarski", "Pozwany", "Spory z Grudniewiczem i Balusiewicem"), w(80, 1682, "Martinus Sitarski", "Niestanny", "Zeznania o pobiciu Balusiewica"), w(82, 1682, "Martinus Sitarski", "Pozwany", "Termin na ugodę")]),
    ("Piotr", "Tokarz", "", "Kraśnik (Przedmieście)", "Przedmieszczanin sprzedający rolę za 70 złp (1682)", [w(79, 1682, "Petrus Tokarz", "Sprzedający", "Rezygnacja roli za 70 złp")]),
    ("Wojciech", "Kudrelski", "[Kudelski?]", "Kraśnik (Przedmieście)", "Przedmieszczanin kupujący rolę i oskarżony o pobicie Bakalarki", [w(79, 1682, "Albertus Kudrelski [Kudelski?]", "Kupujący", "Kupno roli za 70 złp"), w(89, 1681, "Wojciech Kudrelski [Kudelski?]", "Sprawca pobicia", "Pobicie Agnieszki Bakalarki")]),
    ("Maciej", "Pacionek", "[Paciorek?]", "Kraśnik", "Protestujący przeciwko Jakubowi Progutowi o pobicie (1682)", [w(80, 1682, "Mathias Pacionek [Paciorek?]", "Protestujący", "Pobicie na rynku")]),
    ("Jakub", "Progut", "[Progutta?]", "Kraśnik", "Sprawca pobicia Macieja Pacionka na rynku (1682)", [w(80, 1682, "Jacobus Progutta [Progut?]", "Sprawca pobicia", "Pobicie na rynku")]),
    ("Jan", "Barankowic", "", "Kraśnik", "Rajca kraśnicki, pierwszy świadek Balusiewica (1682)", [w(80, 1682, "Joannes Barankowic", "Rajca / świadek", "Zeznanie w sprawie Balusiewica")]),
    ("Jan", "Szymowicz", "[Szymonik?]", "Kraśnik", "Drugi świadek w sprawie Balusiewica (1682)", [w(80, 1682, "Joannes Szymowicz [Szymonik?]", "Świadek", "Zeznanie w sprawie Balusiewica")]),
    ("Wojciech", "Janaszkowic", "", "Kraśnik", "Ławnik i trzeci świadek w sprawie Balusiewica", [w(80, 1682, "Albertus Janaszkowic", "Świadek", "Zeznanie w sprawie Balusiewica"), w(84, 1681, "Albertus Janaszkowic", "Ławnik / niestanny", "Ratyfikacja rezygnacji")]),
    ("Jakub", "Sosnowski", "", "Kraśnik", "Sługa miejski kraśnicki (woźny) i świadek", [w(80, 1682, "Jakub Sosnowski", "Sługa miejski", "Relacja o pozwie na Sitarskiego"), w(100, 1682, "Jakub Sosnowski", "Sługa miejski / świadek", "Zeznanie w sprawie Łyżkowica")]),
    ("Wojciech", "Boguszka", "[Bogucka?]", "Kraśnik", "Skazany za znieważenie i pobicie Dziesiętnika (1682)", [w(81, 1682, "Albertus Boguszka [Bogucka?]", "Skazany", "Grzywny na szpital pański")]),
    ("Tomasz", "Stasica", "", "Kraśnik", "Powód o poszarpanie kożucha przez psa (1682)", [w(81, 1682, "Thomas Stasica", "Powód", "Poszarpanie kożucha"), w(82, 1682, "Thomas Stasica", "Powód", "Dekret o naprawę kożucha")]),
    ("Jan", "Smolecki", "[Smolski?]", "Kraśnik", "Pozwany o kożuch Stasicy i świadek Pokarzewskiego", [w(81, 1682, "Joannes Smolecki [Smolski?]", "Pozwany", "Spór o kożuch"), w(82, 1682, "Joannes Smolecki [Smolski?]", "Pozwany", "Dekret o kożuch"), w(91, 1681, "Jan Smolecki [Smolski?]", "Świadek", "Sprawa Szymona Pokarzewskiego")]),
    ("Szymon", "Wojcik", "", "Kraśnik (Przedmieście)", "Świadek w sprawie kożucha Stasicy (1682)", [w(81, 1682, "Szymon Wojcik", "Świadek", "Zeznanie o psach Smoleckiego")]),
    ("Tomasz", "Łysik", "[Łysk?]", "Kraśnik", "Współpozwany w sprawie kożucha Stasicy (1682)", [w(82, 1682, "Thomas Łysik [Łysk?]", "Pozwany", "Dekret o kożuch")]),
    ("Marianna", "Komieronka", "[Promieronka?]", "Kraśnik", "Sierota dochodząca 45 złp (z prowizją 75 złp) z opieki Pawła Chmarowica", [w(82, 1682, "Marianna Promieronka [Komieronka?]", "Powódka", "Sprawa o 45 złp"), w(95, 1682, "Marianna Komieronka", "Powódka", "Intromisja i areszt pola Wronińskiego"), w(96, 1682, "Marianna Komieronka", "Kwitująca", "Kwitacja na 75 złp dla Chmarowica")]),
    ("Wojciech", "Dziwanowski", "[Dziewanowski?]", "Kraśnik", "Opiekun i prolocutor Marianny Komieronki (1682)", [w(82, 1682, "Albertus Dziwanowski", "Opiekun", "Sprawa przeciwko Chmarowicowi"), w(96, 1682, "Albertus Dziewanowski", "Opiekun", "Asysta przy kwitacji 75 złp")]),
    ("Wawrzyniec", "Dadek", "[Duda?]", "Kraśnik", "Świadek w sprawie Wawrzyńca Łyżkowica (1681)", [w(83, 1681, "Wawrzyniec Dadek [Duda?]", "Świadek", "Poprawa żupana i targ domku za 6 złp")]),
    ("Wawrzyniec", "Łyżkowic", "[Łyżkowicz?]", "Kraśnik", "Krawiec i strona licznych sporów o sukno, domek oraz pobicia (1681–1682)", [w(83, 1681, "Laurentius Łyżkowic", "Pozwany", "Targ domku za 6 złp"), w(86, 1681, "Laurentius Łyżkowic", "Strona", "Naprawa sukni"), w(87, 1681, "Laurentius Łyżkowic", "Krawiec / strona", "Zastaw sukni"), w(88, 1681, "Laurentius Łyżkowic", "Powód", "Dekret o zapłatę za suknie i czapki"), w(90, 1681, "Laurentius Łyżkowic", "Powód", "Niestanne Jacka Chmary"), w(97, 1682, "Laurentius Łyżkowic", "Protestujący", "Pobicie przez Jacka Mularza"), w(100, 1682, "Laurentius Łyżkowic", "Poszkodowany", "Zeznania świadków w domu Smula")]),
    ("Tomasz", "Paszkiewic", "", "Kraśnik", "Powód przeciwko Łyżkowicowi o targ domku za 6 złp (1681)", [w(83, 1681, "Thomas Paszkiewic", "Powód", "Targ domku za 6 złp")]),
    ("Jakub", "Bogutka", "", "Kraśnik", "Powód przeciwko braciom Parczkowicom o pobicie (1681)", [w(83, 1681, "Jacobus Bogutka", "Powód", "Pobicie na gospodzie")]),
    ("Maciej", "Parczkowic", "[Paszkowic?]", "Kraśnik", "Skazany na 6 grzywien za pobicie Bogutki (1681)", [w(83, 1681, "Mathias Parczkowic [Paszkowic?]", "Skazany", "6 grzywien kary")]),
    ("Andrzej", "Parczkowic", "[Paszkowic?]", "Kraśnik", "Skazany na 6 grzywien za pobicie Bogutki (1681)", [w(83, 1681, "Andreas Parczkowic [Paszkowic?]", "Skazany", "6 grzywien kary")]),
    ("Marianna", "Kudrelowa", "[Kudrelkowa?]", "Kraśnik", "Wdowa poszkodowana przez Tomasza Pebiszka (1681)", [w(84, 1681, "Marianna Kudrelowa [Kudrelkowa?]", "Powódka", "Obdukcja ran; wyrok 6 grzywien")]),
    ("Tomasz", "Pebiszek", "[Rebiszek?]", "Kraśnik", "Skazany za pobicie wdowy Kudrelowej (1681)", [w(84, 1681, "Thomas Pebiszek [Rebiszek?]", "Skazany", "6 grzywien i 5 dni wieży")]),
    ("Sobiesław", "Kmiega", "", "Kraśnik", "Niestanny z instancji Stefana Ćwieka (1681)", [w(84, 1681, "Sobiesławus Kmiega", "Niestanny", "Pozew Stefana Ćwieka")]),
    ("Stefan", "Ćwiek", "", "Kraśnik", "Instygator pozwu na Sobiesława Kmiegi (1681)", [w(84, 1681, "Stephanus Ćwiek", "Powód", "Niestanne Kmiegi")]),
    ("Smul", "Żyd", "Smul Baruch [?]", "Kraśnik", "Obywatel kraśnicki, protestujący przeciwko Pawłowi Łyżkowicowi i świadek (1681–1682)", [w(84, 1681, "Smul Judaeus", "Protestujący", "Publiczne pobicie przez Pawła Łyżkowica"), w(97, 1682, "Smul Żyd", "Gospodarz domu", "Zajście Łyżkowica z Mularzem"), w(100, 1682, "Smul Baruch [?] Żyd", "Świadek", "Zeznanie o pobiciu Łyżkowica przez Mularza")]),
    ("Paweł", "Łyżkowic", "", "Kraśnik", "Oskarżony o publiczne pobicie Żyda Smula (1681)", [w(84, 1681, "Paulus Łyżkowic", "Pozwany", "Protestacja Żyda Smula")]),
    ("Monika", "Janaszkowicowa", "", "Kraśnik", "Powódka przeciwko Jackowi Chmarze (1681)", [w(85, 1681, "Monika Janaszkowicowa", "Powódka", "Spór z Jackiem Chmarą")]),
    ("Jacek", "Chmara", "", "Kraśnik", "Pozwany przez Janaszkowicową i Łyżkowica (1681)", [w(85, 1681, "Hiacinthus Chmara", "Pozwany", "Spór z Moniką Janaszkowicową"), w(90, 1681, "Hiacintus Chmara", "Niestanny", "Pozew Łyżkowica")]),
    ("Zofia", "Kempkówna", "", "Kraśnik", "Córka Macieja Kempki, poszkodowana (1681)", [w(85, 1681, "Sophia filia Mathiae Kempka", "Poszkodowana", "Obdukcja ran")]),
    ("Maciej", "Kempka", "", "Kraśnik", "Ojciec Zofii, strona licznych sporów z Janem Piaseckim (1681)", [w(85, 1681, "Mathias Kempka", "Ojciec poszkodowanej", "Obdukcja córki Zofii"), w(86, 1681, "Mathias Kempka", "Strona", "Szkoda w tatarce i protestacja przeciwko Piaseckiemu"), w(87, 1681, "Mathias Kempka", "Strona", "Zeznania świadków w polu"), w(90, 1681, "Mathias Kempka", "Niestanny / powód", "Zeznanie Małgorzaty Borawki")]),
    ("Jan", "Szymański", "[Szymowic?]", "Kraśnik", "Ławnik przysięgły kraśnicki (1681)", [w(85, 1681, "Jan Szymański [Szymowic?]", "Ławnik", "Obdukcja Zofii Kempkówny i wizja szkody"), w(86, 1681, "Jan Szymański [?]", "Ławnik", "Wizja szkody u Grudniewicza")]),
    ("Tomasz", "Pański", "[Paśki?]", "Kraśnik", "Ławnik przysięgły kraśnicki (1681)", [w(85, 1681, "Tomasz Pański [Paśki?]", "Ławnik", "Obdukcja Zofii Kempkówny"), w(89, 1681, "Tomasz Pański [Paśki?]", "Ławnik", "Obdukcja Agnieszki Bakalarki"), w(90, 1681, "Tomasz Pański [Paśki?]", "Ławnik", "Wizja szkody w kapuście")]),
    ("Jędrzej", "Gawłowski", "[Zawadzkiego?]", "Kraśnik", "Oskarżony o pobicie Zofii Kempkówny (1681)", [w(85, 1681, "Jędrzej syn Gawłowskiego [Zawadzkiego?]", "Sprawca pobicia", "Pobicie Zofii Kempkówny")]),
    ("Grzegorz", "Biegaj", "", "Kraśnik", "Niestanny z instancji Stanisława Nawrockiego (1681)", [w(85, 1681, "Gregorius Biegay", "Niestanny", "Pozew Nawrockiego")]),
    ("Adam", "Puka", "", "Kraśnik", "Woźny wójtowski (sługa miejski) (1681–1682)", [w(85, 1681, "Adam Puka", "Woźny", "Relacja w sprawie Biegaja"), w(92, 1681, "Adamus famulus", "Sługa miejski", "Sprawa Szymona Mosarczyka"), w(95, 1682, "Adamus bedellus", "Woźny", "Relacja woźnego")]),
    ("Błażej", "Stachowic", "", "Kraśnik", "Poszkodowany w gospodzie (1681)", [w(85, 1681, "Blasius Stachowic", "Poszkodowany", "Obdukcja ran po pobiciu przez Górkę")]),
    ("Jakub", "Górka", "[Górecki?]", "Kraśnik", "Sprawca pobicia Błażeja Stachowica w gospodzie (1681)", [w(85, 1681, "Jakub Górka [Górecki?]", "Sprawca pobicia", "Pobicie Stachowica po wylaniu piwa")]),
    ("Jan", "Piasecki", "", "Kraśnik", "Strona długiego sporu z Maciejem Kempką o szkodę w tatarce i pobicie (1681)", [w(85, 1681, "Joannes Piasecki", "Poszkodowany", "Szkoda w tatarce"), w(86, 1681, "Joannes Piasecki", "Strona", "Szkoda i zeznanie Koguta"), w(87, 1681, "Joannes Piasecki", "Strona", "Zeznania Puszczyka i Pochwały"), w(90, 1681, "Joannes Piasecki", "Powód / pozwany", "Spór z Kempką")]),
    ("Bartłomiej", "Grudzień", "", "Kraśnik", "Powód o kradzież chust i świadek Łyżkowica (1681)", [w(86, 1681, "Bartholomaeus Grudzień", "Powód / świadek", "Sprawa z Fesołowicową i Łyżkowicem")]),
    ("Maryna", "Fesołowicowa", "[Rosołowicowa?]", "Kraśnik", "Pozwana przez Bartłomieja Grudnia o kradzież chust (1681)", [w(86, 1681, "Marinna Fesołowicowa [Rosołowicowa?]", "Pozwana", "Kradzież chust")]),
    ("Wojciech", "Kogut", "[Kogot?]", "Kraśnik", "Pierwszy świadek Jana Piaseckiego (1681)", [w(86, 1681, "Wojciech Kogut [Kogot?]", "Świadek", "Zajście w polu"), w(87, 1681, "Wojciech Kogut", "Świadek", "Dokończenie zeznania")]),
    ("Jan", "Puszczyk", "[Puszczak?]", "Kraśnik", "Karczmarz, drugi świadek Piaseckiego (1681)", [w(87, 1681, "Jan Puszczyk [Puszczak?]", "Świadek / karczmarz", "Zajście w polu")]),
    ("Mikołaj", "Pochwała", "[Pochwalski?]", "Kraśnik", "Młodzian, trzeci świadek Piaseckiego (1681)", [w(87, 1681, "Mikołaj Pochwała [Pochwalski?]", "Świadek", "Napaść konna w polu")]),
    ("Wojciech", "Gawiński", "[Galiński?]", "Kraśnik", "Młynarz pozwany przez Łyżkowica o zapłatę za suknie i czapki (1681)", [w(87, 1681, "Albertus Gawiński [Galiński?] Molitor", "Strona", "Zastaw sukni"), w(88, 1681, "Albertus Gawiński [Galiński?]", "Pozwany", "Dekret o zapłatę krawcowi")]),
    ("Marbuta", "Żydówka Jakubowa", "[Lubelowa?]", "Kraśnik", "Świadek w sprawie zastawu sukni za 2 złp 12 gr (1681)", [w(87, 1681, "Żydówka Jakubowa [Lubelowa?] Marbuta", "Świadek", "Zastaw sukni za 2 złp 12 gr")]),
    ("Andrzej", "Młynarz", "", "Kraśnik", "Drugi świadek w sprawie sukni Łyżkowica (1681)", [w(87, 1681, "Andrzej Młynarz", "Świadek", "Sprawa sukni")]),
    ("Maciej", "Kochanowski", "[Kobanowski?]", "Kraśnik", "Trzeci świadek o wykupie sukni przez Łyżkowica (1681)", [w(87, 1681, "Maciej Kochanowski [Kobanowski?]", "Świadek", "Wykup sukni")]),
    ("Jachimowic", "Żyd", "", "Kraśnik", "Powód przeciwko Boczkowicowi o kontrakt najmu na 50 złp (1681)", [w(88, 1681, "Jachimowic Judaeus", "Powód", "Kontrakt najmu izby"), w(89, 1681, "Jachimowic Żyd", "Powód", "Dylacja na świadków (50 złp)")]),
    ("Wojciech", "Karnowski", "[Karwowski?]", "Kraśnik", "Bednarz miejski, świadek w sprawie Chaima Żyda (1681)", [w(89, 1681, "Wojciech Karnowski [Karwowski?]", "Bednarz / świadek", "Kontrakt najmu na 50 złp")]),
    ("Agnieszka", "Bakalarka", "", "Zaklików", "Poszkodowana poddana obdukcji ran (1681)", [w(89, 1681, "Agnes Bakalarka de Zaklików", "Poszkodowana", "Obdukcja ran zadanych przez Kudrelskiego")]),
    ("Jan", "Rogala", "[Ragan?]", "Kraśnik", "Poszkodowany w ogrodzie (szkoda w kapuście, 1681)", [w(90, 1681, "Joannes Rogala [Ragan?]", "Poszkodowany", "Wizja szkody w kapuście")]),
    ("Małgorzata", "Borawka", "[Borówka?]", "Kraśnik", "Świadek ze strony Macieja Kempki (1681)", [w(90, 1681, "Małgorzata Borawka [Borówka?]", "Świadek", "Pobicie chłopa Kempkowego")]),
    ("Maciej", "Kowalik", "", "Kraśnik", "Dłużnik przyznający 6 złp za mięso (1681)", [w(90, 1681, "Mathias Kowalik", "Dłużnik", "6 złp za mięso")]),
    ("Szymon", "Pokarzewski", "[Pokrzywski?]", "Kraśnik", "Strona sporu z Tomaszem Stangrickim (1681)", [w(91, 1681, "Simon Pokarzewski [Pokrzywski?]", "Powód", "Testimonium Jana Smoleckiego")]),
    ("Tomasz", "Stangricki", "[Stan?]", "Kraśnik", "Pozwany przez Szymona Pokarzewskiego (1681)", [w(91, 1681, "Thomas Stan [Stangricki?]", "Pozwany", "Spór z Pokarzewskim")]),
    ("Jan", "Rogalewski", "", "Kraśnik", "Syn Wacława i Anny, powód o rozliczenie opieki (1681)", [w(91, 1681, "Joannes Rogalewski", "Powód / sukcesor", "Sprawa o inwentarz po rodzicach"), w(93, 1681, "Joannes Rogalewski", "Powód", "Rozliczenie opieki 1660–1680"), w(94, 1681, "Jan Rogalewski", "Sukcesor", "Rachunek czynszów")]),
    ("Agnieszka", "Rogalewska", "", "Kraśnik", "Siostra Jana Rogalewskiego, sukcesorka (1681)", [w(93, 1681, "Agnes Rogalewska", "Powódka / sukcesorka", "Rozliczenie opieki 1660–1680"), w(94, 1681, "Agnieszka Rogalewska", "Sukcesorka", "Rachunek czynszów")]),
    ("Wacław", "Rogalewski", "", "Kraśnik", "Zmarły ojciec Jana i Agnieszki Rogalewskich (przed 1681)", [w(91, 1681, "Wacław Rogalewski", "Ojciec (zmarły)", "Dobra spadkowe"), w(93, 1681, "Wacław Rogalewski", "Ojciec (zmarły)", "Opieka od 1660 r.")]),
    ("Anna", "Rogalewska", "", "Kraśnik", "Zmarła matka Jana i Agnieszki Rogalewskich (przed 1681)", [w(93, 1681, "Anna Rogalewska", "Matka (zmarła)", "Dobra spadkowe od 1660 r.")]),
    ("Maciej", "Ćwiklina", "Ćwikła", "Kraśnik", "Opiekun dóbr Rogalewskich (1681)", [w(91, 1681, "Mathias Ćwikła [Ćwiklina?]", "Opiekun", "Sprawa Rogalewskich"), w(93, 1681, "Mathias Ćwikła", "Opiekun", "Rozliczenie opieki 1660–1680"), w(94, 1681, "Maciej Ćwikła", "Opiekun", "Rachunek czynszów")]),
    ("Grzegorz", "Bąk", "", "Kraśnik", "Opiekun sierot Rogalewskich (1681)", [w(91, 1681, "Gregorius Bąk", "Opiekun", "Sprawa o inwentarz po Rogalewskich")]),
    ("Jan", "Gryz", "", "Kraśnik", "Opiekun wspomniany w sprawie Rogalewskich (1681)", [w(91, 1681, "Jan Gryz", "Opiekun", "Sprawa Rogalewskich")]),
    ("Szymon", "Mosarczyk", "[Mosarzyk?]", "Kraśnik", "Oskarżony o zuchwałe złamanie bezpieczeństwa publicznego i odbicie więzienia (1681)", [w(92, 1681, "Simon Mosarczyk [Mosarzyk?]", "Inculpatus", "Kara więzienia i chłosty")]),
    ("Jan", "Tokarczyk", "", "Kraśnik", "Powód o pokoszenie prosa (1681)", [w(92, 1681, "Joannes Tokarczyk", "Powód", "Spór o proso"), w(93, 1681, "Jan Tokarczyk", "Powód", "Wyrok na Starzykiewicową")]),
    ("Bożena", "Starzykiewicowa", "[Starglewiczowa?]", "Kraśnik", "Skazana na tydzień więzienia o chlebie i wodzie za kradzież prosa (1681)", [w(92, 1681, "Bożena Starzykiewic [Starglewicz?]", "Pozwana", "Kradzież prosa"), w(93, 1681, "Bożena Starzykiewicowa", "Skazana", "Tydzień więzienia o chlebie i wodzie")]),
    ("Jan", "Szypuła", "", "Kraśnik", "Opiekun dóbr Rogalewskich (1681)", [w(93, 1681, "Joannes Szyputa", "Opiekun", "Rozliczenie opieki 1660–1680"), w(94, 1681, "Jan Szypuła", "Opiekun", "Rachunek czynszów")]),
    ("Grzegorz", "Rzepkowski", "[Rzępkowski?]", "Kraśnik", "Opiekun dóbr Rogalewskich (1681)", [w(93, 1681, "Gregorius Rzepkowski [Rzępkowski?]", "Opiekun", "Rozliczenie opieki 1660–1680"), w(94, 1681, "Grzegorz Rzepkowski", "Opiekun", "Rachunek czynszów")]),
    ("Jan", "Cebulski", "[Zielewski?]", "Kraśnik", "Ławnik kraśnicki dokonujący intromisji w pole Wronińskie (1682)", [w(95, 1682, "Jan Cebulski [Zielewski?]", "Ławnik", "Intromisja Marianny Komieronki")]),
    ("Paweł", "Słowakowski", "[Słowakowski?]", "Kraśnik", "Podwojski przy kwitacji Marianny Komieronki (1682)", [w(96, 1682, "Paweł Słowakowski [?]", "Podwojski", "Kwitacja 75 złp dla Chmarowica")]),
    ("Wojciech", "Baranek", "", "Kraśnik", "Powód przeciwko Kacprowi Świetkowi (1682)", [w(96, 1682, "Albertus Baranek", "Powód", "Spór ze Świetkiem")]),
    ("Kacper", "Świetek", "[Ćwiętek?]", "Kraśnik", "Pozwany przez Wojciecha Baranka (1682)", [w(96, 1682, "Gaspar Świetek [Ćwiętek?]", "Pozwany", "Spór z Barankiem")]),
    ("Jacek", "Mularz", "[Kacper?], Hiacinthus Mularz", "Kraśnik", "Oskarżony o pobicie Wawrzyńca Łyżkowica w domu Żyda Smula (1682)", [w(97, 1682, "Hiacenthus Mularz", "Sprawca pobicia", "Protestacja Łyżkowica"), w(100, 1682, "Jacek Mularz", "Sprawca pobicia", "Zeznania świadków na sądzie wielkim gajonym")]),
    ("Maciej", "Pielaszkowic", "Pielaszkiewic", "Kraśnik", "Powód przeciwko Adamowi Zaklikowskiemu o niwkę (1682)", [w(100, 1682, "Mathias Pielaszkiewic", "Powód", "Przysądzenie niwki z kontraktu 1680 r.")]),
    ("Adam", "Zaklikowski", "", "Kraśnik", "Pozwany przez Macieja Pielaszkiewica o niwkę (1682)", [w(100, 1682, "Adamus Zaklikowski", "Pozwany", "Kontrakt na niwkę z 1680 r.")]),
    ("Katarzyna", "Chilińska", "[Chiliwna?]", "Kraśnik", "Drugi świadek w sprawie pobicia Łyżkowica przez Mularza (1682)", [w(100, 1682, "Katarzyna Chilińska [Chiliwna?]", "Świadek", "Zeznanie na sądzie wielkim gajonym")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part4.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja / Rola", "Warianty nazwiska", "Skany", "Zakres lat", "Liczba wystąpień"])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"].replace("]; ", "], "),
            p["wariant_nazwiska"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
        ])

print(f"Zapisano gen_data_j23_part4.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
