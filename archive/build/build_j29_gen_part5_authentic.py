#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 (skany #1-#125) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part4.json z wpisami ze skanów #101-#125,
tworzy gen_data_j29_part5.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part5.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {}
by_name_loose = {}
for p in gen_data:
    by_key[(p["imie"], p["nazwisko"], p["miejsce"])] = p
    by_name_loose[(p["imie"].lower(), p["nazwisko"].lower())] = p


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko, miejsce)
    target = by_key.get(key) or by_name_loose.get((imie.lower(), nazwisko.lower()))
    if target is not None:
        p = target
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
            p["zakres_lat"] = f"{years[0]}" if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1728")
        new_rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "skany_list": skany_list,
            "zakres_lat": zakres,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(new_rec)
        by_key[key] = new_rec
        by_name_loose[(imie.lower(), nazwisko.lower())] = new_rec


def w(skan, rok, rola, kategoria):
    return {"skan": skan, "rok": str(rok), "rola": rola, "kategoria": kategoria}


# #101–#105
merge_or_add("Matyjasz", "Nagórny", "Nagórny, Matyjasz Nagórny", "Kraśnik / Podwale", "mieszczanin, sprzedający", [
    w(101, 1722, "sprzedający chałupę z ogrodem na Podwalu Kazimierzowi Soleckiemu za 150 zł", "Rezygnacja i intromisja"),
])
merge_or_add("Marianna", "Gontarzówna", "Gontarzówna, Marianna Gancarówna", "Kraśnik / Podwale", "żona Matyjasza Nagórnego", [
    w(101, 1722, "współsprzedająca chałupę z ogrodem na Podwalu za 150 zł", "Rezygnacja i intromisja"),
])
merge_or_add("Józef", "Maziarzek", "Maziarzek, Józef Maziarzek", "Kraśnik / Podwale", "mieszczanin, sąsiad", [
    w(101, 1722, "właściciel sąsiedniego ogrodu na Podwalu", "Rezygnacja i intromisja"),
])
merge_or_add("Icek", "Jarosławski", "Jarosławski, Icek Jarosławski", "Kraśnik / Podwale", "niewierny, sąsiad", [
    w(101, 1722, "sąsiad chałupy na Podwalu", "Rezygnacja i intromisja"),
])
merge_or_add("Jan", "Tarliński", "Tarliński, Jan Tarliński", "Kraśnik / Podwale", "nieboszczyk, sąsiad", [
    w(101, 1722, "były właściciel ogrodu granicznego na Podwalu", "Rezygnacja i intromisja"),
])
merge_or_add("Kazimierz", "Solecki", "Solecki, Kazimierz Solecki", "Kraśnik / Podwale", "burmistrz kraśnicki", [
    w(101, 1722, "nabywca chałupy z ogrodem na Podwalu za 150 zł", "Rezygnacja i intromisja"),
    w(104, 1723, "sąsiad ogródka Gołębiowskiego za Bramą Lubelską", "Rezygnacja ogródka"),
])
merge_or_add("Marianna", "Łośkówna", "Łośkówna, Marianna Łośkówna", "Kraśnik / Podwale", "żona Kazimierza Soleckiego", [
    w(101, 1722, "współnabywczyni chałupy z ogrodem na Podwalu za 150 zł", "Rezygnacja i intromisja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz, Laurentius Pilaskowic", "Kraśnik", "burmistrz, konsul, cechmistrz kuśnierski", [
    w(101, 1722, "burmistrz obecny przy intromisji na Podwalu", "Rezygnacja i intromisja"),
    w(102, 1722, "konsul i starszy cechu kuśnierskiego (Pellionum)", "Elekcja magistratu"),
    w(110, 1724, "sąsiad ogródka Foxowskiego", "Rezygnacja ogródka"),
    w(115, 1726, "burmistrz przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(117, 1727, "burmistrz przy intromisji niwki", "Odkupna rezygnacja"),
    w(119, 1727, "burmistrz przy intromisji niwki Stawki", "Rezygnacja niwki"),
    w(120, 1727, "burmistrz przy intromisji ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(121, 1728, "burmistrz przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(122, 1728, "konsul i cechmistrz kuśnierski", "Elekcja magistratu"),
    w(123, 1728, "burmistrz i sąsiad niwki Foxowskiej na Podlesiu", "Rezygnacja niwki"),
    w(124, 1728, "burmistrz przy intromisji roli Łysyków na Górach", "Rezygnacja roli"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "burmistrz, podwójci, brat rodzony", [
    w(101, 1722, "drugi burmistrz i stary podwójci przy intromisji na Podwalu", "Rezygnacja i intromisja"),
    w(102, 1722, "podwójci (Viceadvocatus) w elekcji 1722", "Elekcja magistratu"),
    w(108, 1723, "podwójci przy intromisji ogrodu Wołoszyńskiego", "Rezygnacja ogrodu"),
    w(109, 1724, "podwójci przy intromisji ćwierci Młynarczykowskiej", "Rezygnacja roli"),
    w(119, 1727, "sprzedający niwkę Stawkę z bratem Kazimierzem Benedyktowi Strzałkowskiemu za 70 zł", "Rezygnacja niwki"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "ławnik, konsul, deputat Trybunału Zamojskiego", [
    w(101, 1722, "ławnik przy intromisji na Podwalu", "Rezygnacja i intromisja"),
    w(118, 1727, "deputat Trybunału Zamojskiego przy intromisji chałupy przy baszcie Babie", "Rezygnacja chałupy"),
    w(122, 1728, "konsul w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz, Simon Frankowicz", "Kraśnik", "ławnik, prokonsul, burmistrz, cechmistrz krawiecki", [
    w(101, 1722, "ławnik przy intromisji na Podwalu", "Rezygnacja i intromisja"),
    w(102, 1722, "prokonsul i cechmistrz krawiecki (Sartorum)", "Elekcja magistratu"),
    w(104, 1723, "prezydent przy intromisji w Rynku", "Intromisja w Rynku"),
    w(109, 1724, "burmistrz przy intromisji ćwierci Młynarczykowskiej", "Rezygnacja roli"),
    w(110, 1724, "burmistrz przy intromisji ogródka Foxowskiego", "Rezygnacja ogródka"),
    w(112, 1725, "burmistrz przy intromisji kwatery na Zarzeczu", "Rezygnacja roli"),
    w(114, 1725, "burmistrz przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
    w(115, 1726, "burmistrz przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(117, 1727, "burmistrz przy intromisji niwki", "Odkupna rezygnacja"),
    w(119, 1727, "burmistrz przy intromisji niwki Stawki", "Rezygnacja niwki"),
    w(120, 1727, "burmistrz przy intromisji ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(122, 1728, "cechmistrz krawiecki (Sartorum)", "Elekcja magistratu"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kacper Frankiewicz, Kasper Frankiewicz, Kacper Antoni Frankiewicz, Gaspar Antonius Frankiewicz", "Kraśnik", "pisarz, wójt kraśnicki", [
    w(101, 1722, "pisarz przy intromisji na Podwalu", "Rezygnacja i intromisja"),
    w(102, 1722, "wójt przysięgły (Advocatus Juratus)", "Elekcja magistratu"),
    w(104, 1723, "wójt przy intromisji w Rynku", "Intromisja w Rynku"),
    w(115, 1726, "wójt sprzedający ogród Piotrowczykowski Andrzejowi Zdybiowi za 80 zł", "Rezygnacja ogrodu"),
    w(122, 1728, "wójt przysięgły (Gaspar Antonius Frankiewicz Advocatus Juratus)", "Elekcja magistratu"),
])
merge_or_add("Szymon", "Mogielak", "Mogielak, Szymon Mogielak", "Kraśnik", "sługa miejski", [
    w(101, 1722, "sługa miejski ogłaszający intromisję na Podwalu", "Rezygnacja i intromisja"),
    w(105, 1723, "sługa miejski ogłaszający intromisję za Bramą Lubelską", "Rezygnacja ogródka"),
    w(106, 1723, "sługa miejski ogłaszający intromisję ogrodu Rubiszowskiego", "Rezygnacja ogrodu"),
    w(107, 1723, "sługa miejski ogłaszający intromisję na Podlesiu", "Rezygnacja ogrodu"),
])
merge_or_add("Jakub", "Giżyński", "Giżyński, Jakub Giżyński", "Kraśnik", "konsul, burmistrz", [
    w(102, 1722, "konsul w elekcji 1722", "Elekcja magistratu"),
    w(104, 1723, "burmistrz przy intromisji w Rynku", "Intromisja w Rynku"),
    w(109, 1724, "burmistrz przy intromisji ćwierci Młynarczykowskiej", "Rezygnacja roli"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "konsul, burmistrz", [
    w(102, 1722, "konsul w elekcji 1722", "Elekcja magistratu"),
    w(115, 1726, "burmistrz przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(116, 1726, "burmistrz przy intromisji niwki na Górach", "Rezygnacja niwki"),
    w(122, 1728, "konsul w elekcji 1728", "Elekcja magistratu"),
    w(123, 1728, "burmistrz przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(124, 1728, "burmistrz przy intromisji roli na Górach", "Rezygnacja roli"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz, Albertus Tokarz", "Kraśnik", "ławnik kraśnicki", [
    w(102, 1722, "ławnik (Albertus Tokarz) w elekcji 1722", "Elekcja magistratu"),
    w(110, 1724, "ławnik przy intromisji ogródka Foxowskiego", "Rezygnacja ogródka"),
    w(112, 1725, "ławnik przy intromisji kwatery na Zarzeczu", "Rezygnacja roli"),
    w(115, 1726, "ławnik przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(116, 1726, "ławnik przy intromisji niwki na Górach", "Rezygnacja niwki"),
    w(120, 1727, "ławnik przy intromisji ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(121, 1728, "ławnik przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(122, 1728, "ławnik w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik / Piasek", "ławnik, wójt na Piasku", [
    w(102, 1722, "ławnik i wójt przedmiejski na Piasku", "Elekcja magistratu"),
    w(110, 1724, "ławnik przy intromisji ogródka Foxowskiego", "Rezygnacja ogródka"),
    w(115, 1726, "ławnik przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(116, 1726, "ławnik przy intromisji niwki na Górach", "Rezygnacja niwki"),
    w(120, 1727, "ławnik przy intromisji ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(122, 1728, "ławnik w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Mikołaj", "Okoń", "Okoń, Mikołaj Okoń", "Kraśnik", "ławnik, cechmistrz szewski", [
    w(102, 1722, "ławnik i cechmistrz szewski (Sutorum)", "Elekcja magistratu"),
    w(107, 1723, "ławnik przy intromisji na Podlesiu", "Rezygnacja ogrodu"),
    w(108, 1723, "ławnik przy intromisji ogrodu Wołoszyńskiego", "Rezygnacja ogrodu"),
    w(109, 1724, "ławnik przy intromisji ćwierci Młynarczykowskiej", "Rezygnacja roli"),
    w(114, 1725, "ławnik przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
    w(115, 1726, "ławnik przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(122, 1728, "ławnik w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzej Zdyb, Andrzej Zdybiowicz", "Kraśnik", "ławnik, nabywca ogrodu", [
    w(102, 1722, "ławnik (Andrzej Zdybiowicz) w elekcji 1722", "Elekcja magistratu"),
    w(112, 1725, "ławnik przy intromisji kwatery na Zarzeczu", "Rezygnacja roli"),
    w(115, 1726, "nabywca ogrodu Piotrowczykowskiego od Kacpra Frankiewicza za 80 zł", "Rezygnacja ogrodu"),
    w(117, 1727, "ławnik przy intromisji niwki", "Odkupna rezygnacja"),
    w(118, 1727, "ławnik przy intromisji chałupy przy baszcie Babie", "Rezygnacja chałupy"),
    w(121, 1728, "ławnik przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(122, 1728, "ławnik (Andrzej Zdybiowicz) w elekcji 1728", "Elekcja magistratu"),
    w(123, 1728, "ławnik przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(124, 1728, "ławnik przy intromisji roli na Górach", "Rezygnacja roli"),
])
merge_or_add("Stanisław", "Staromieyski", "Staromieyski, Stanisław Staromieyski", "Kraśnik", "cechmistrz kowalski", [
    w(102, 1722, "cechmistrz kowalski (Fabrorum) w elekcji 1722", "Elekcja magistratu"),
])
merge_or_add("Matyjasz", "Ruczyński", "Ruczyński, Matyjasz Ruczyński", "Kraśnik", "cechmistrz tkacki", [
    w(102, 1722, "cechmistrz tkacki (Textorum) w elekcji 1722", "Elekcja magistratu"),
])
merge_or_add("Marcin", "Kępa", "Kępa, Marcin Kępa", "Kraśnik / Zarzecze", "wójt przedmiejski na Zarzeczu", [
    w(102, 1722, "wójt na Zarzeczu w elekcji 1722", "Elekcja magistratu"),
])
merge_or_add("Paweł", "Mazurek", "Mazurek, Paweł Mazurek", "Kraśnik / Góry i Podlesie", "wójt przedmiejski na Górach i Podlesiu", [
    w(102, 1722, "wójt na Górach i Podlesiu w elekcji 1722", "Elekcja magistratu"),
])
merge_or_add("Sebastian", "Duraczyński", "Duraczyński, Sebastian Duraczyński", "Kraśnik", "kotlarz kraśnicki, powód, nabywca", [
    w(103, 1723, "kotlarz kraśnicki pozywający Antoniego Mrozowskiego o kontrakt arendy domu", "Dekret komisarski"),
    w(106, 1723, "nabywca ogrodu Rubiszowskiego od Antoniego Mrozowskiego za 26 zł", "Rezygnacja ogrodu"),
    w(108, 1723, "kotlarz odważający kotły gorzałczane i piwny z Wilkołaza (238,5 funta)", "Waga kotłów"),
])
merge_or_add("Antoni", "Mrozowski", "Mrozowski, Antoni Mrozowski", "Kraśnik", "mieszczanin, pozwany, sprzedający", [
    w(103, 1723, "pozwany o kontrakt arendy domu (nakaz zwrotu 10 zł i opłaty podatków)", "Dekret komisarski"),
    w(104, 1723, "sprzedający ogródek Gołębiowski za Bramą Lubelską Andrzejowi Sękowiczowi za 15 zł", "Rezygnacja ogródka"),
    w(105, 1723, "sprzedający ogródek Gołębiowski i ogród Rubiszowski za Bramą Lubelską", "Rezygnacja ogrodu"),
    w(106, 1723, "sprzedający ogród Rubiszowski Sebastianowi Duraczyńskiemu za 26 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik", "komisarz sądowy", [
    w(103, 1723, "podpisujący dekret w sprawie Duraczyński vs Mrozowski", "Dekret komisarski"),
])
merge_or_add("Jakub A.", "Makowski", "Makowski, Jakub A. Makowski", "Kraśnik", "komisarz sądowy", [
    w(103, 1723, "podpisujący dekret w sprawie Duraczyński vs Mrozowski", "Dekret komisarski"),
])
merge_or_add("Andrzej", "Rta...", "Rta..., Andrzej Rta...", "Kraśnik / Rynek", "uczestnik intromisji w Rynku", [
    w(104, 1723, "obecny przy intromisji domu Zamczewskiego w Rynku", "Intromisja w Rynku"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz miejski, sprzedający", [
    w(104, 1723, "pisarz przy intromisji w Rynku", "Intromisja w Rynku"),
    w(105, 1723, "pisarz przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
    w(106, 1723, "pisarz przy intromisji ogrodu Rubiszowskiego", "Rezygnacja ogrodu"),
    w(107, 1723, "pisarz przy intromisji na Podlesiu", "Rezygnacja ogrodu"),
    w(108, 1723, "pisarz przy intromisji ogrodu Wołoszyńskiego", "Rezygnacja ogrodu"),
    w(109, 1724, "pisarz oraz sprzedający ogródek Foxowski z żoną Heleną", "Rezygnacja ogródka"),
    w(110, 1724, "sprzedający ogródek Foxowski Benedyktowi Strzałkowskiemu za 36 zł i pisarz", "Rezygnacja ogródka"),
    w(112, 1725, "pisarz przy intromisji kwatery na Zarzeczu", "Rezygnacja roli"),
    w(114, 1725, "pisarz przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
    w(115, 1726, "pisarz przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(116, 1726, "pisarz przy intromisji niwki na Górach", "Rezygnacja niwki"),
    w(117, 1727, "pisarz przy intromisji niwki", "Odkupna rezygnacja"),
    w(118, 1727, "pisarz przy intromisji chałupy przy baszcie Babie", "Rezygnacja chałupy"),
    w(119, 1727, "pisarz przy intromisji niwki Stawki", "Rezygnacja niwki"),
    w(120, 1727, "pisarz przy intromisji ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(121, 1728, "nieboszczyk, były właściciel gruntu granicznego na Podlesiu", "Rezygnacja niwki"),
    w(123, 1728, "sprzedający 1/8 niwki Foxowskiej z żoną Heleną Janowi Potokowiczowi za 20 zł", "Rezygnacja niwki"),
])
merge_or_add("Marianna", "Wolakówna", "Wolakówna, Marianna Wolakówna, Maryanna Wolakówna", "Kraśnik", "żona Antoniego Mrozowskiego", [
    w(104, 1723, "współsprzedająca ogródek Gołębiowski za 15 zł", "Rezygnacja ogródka"),
    w(105, 1723, "współsprzedająca ogródek Gołębiowski i ogród Rubiszowski", "Rezygnacja ogrodu"),
    w(106, 1723, "współsprzedająca ogród Rubiszowski za 26 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Karol", "Mrozowski", "Mrozowski, Karol Mrozowski", "Kraśnik", "nieboszczyk, ojciec Antoniego", [
    w(104, 1723, "poprzedni właściciel ogródka Gołębiowskiego za Bramą Lubelską", "Rezygnacja ogródka"),
    w(105, 1723, "poprzedni właściciel ogrodu Rubiszowskiego za Bramą Lubelską", "Rezygnacja ogrodu"),
])
merge_or_add("N.", "Kanaszkowski", "Kanaszkowski", "Kraśnik / Brama Lubelska", "sąsiad za Bramą Lubelską", [
    w(104, 1723, "właściciel sąsiedniego ogródka za Bramą Lubelską", "Rezygnacja ogródka"),
])
merge_or_add("Andrzej", "Sękowicz", "Sękowicz, Andrzej Sękowicz", "Kraśnik", "uczciwy, nabywca ogródka", [
    w(104, 1723, "nabywca ogródka Gołębiowskiego za Bramą Lubelską za 15 zł", "Rezygnacja ogródka"),
    w(105, 1723, "nabywca ogródka Gołębiowskiego (dokończenie intromisji)", "Rezygnacja ogródka"),
])
merge_or_add("Marianna", "Pakulanka", "Pakulanka, Marianna Pakulanka", "Kraśnik", "żona Andrzeja Sękowicza", [
    w(104, 1723, "współnabywczyni ogródka Gołębiowskiego za 15 zł", "Rezygnacja ogródka"),
    w(105, 1723, "współnabywczyni ogródka Gołębiowskiego (dokończenie intromisji)", "Rezygnacja ogródka"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Jan Grymuza, Joanne Grymuza", "Kraśnik", "ławnik, sąsiad na Górach", [
    w(105, 1723, "ławnik przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
    w(106, 1723, "ławnik przy intromisji ogrodu Rubiszowskiego", "Rezygnacja ogrodu"),
    w(107, 1723, "ławnik przy intromisji na Podlesiu", "Rezygnacja ogrodu"),
    w(108, 1723, "ławnik przy intromisji ogrodu Wołoszyńskiego", "Rezygnacja ogrodu"),
    w(112, 1725, "ławnik przy intromisji kwatery na Zarzeczu", "Rezygnacja roli"),
    w(114, 1725, "ławnik przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
    w(115, 1726, "ławnik przy intromisji ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(117, 1727, "ławnik przy intromisji niwki", "Odkupna rezygnacja"),
    w(118, 1727, "ławnik przy intromisji chałupy przy baszcie Babie", "Rezygnacja chałupy"),
    w(119, 1727, "ławnik przy intromisji niwki Stawki", "Rezygnacja niwki"),
    w(122, 1728, "ławnik w elekcji 1728", "Elekcja magistratu"),
    w(124, 1728, "sąsiad kawałka roli Łysyków na Górach", "Rezygnacja roli"),
])
merge_or_add("Icek", "Dawidowic", "Dawidowic, Icek Dawidowic", "Kraśnik / Brama Lubelska", "niewierny, właściciel winiarni", [
    w(105, 1723, "właściciel winiarni przy ogrodzie Rubiszowskim za Bramą Lubelską", "Rezygnacja ogrodu"),
])

# #106–#110
merge_or_add("Teresa", "Iwanówna", "Iwanówna, Teresa Iwanówna", "Kraśnik", "żona Sebastiana Duraczyńskiego", [
    w(106, 1723, "współnabywczyni ogrodu Rubiszowskiego za 26 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Stanisław", "Koczón", "Koczón, Stanisław Koczón", "Kraśnik / Podlesie", "uczciwy, sprzedający", [
    w(106, 1723, "sprzedający ogród własny po rodzicach na Podlesiu", "Rezygnacja ogrodu"),
    w(107, 1723, "sprzedający ogród Kuczyński Andrzejowi Bogucie za 20 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Katarzyna", "Koczónka", "Koczónka, Katarzyna Koczónka", "Kraśnik / Podlesie", "żona Stanisława Koczóna", [
    w(106, 1723, "współsprzedająca ogród po rodzicach na Podlesiu", "Rezygnacja ogrodu"),
    w(107, 1723, "współsprzedająca ogród Kuczyński za 20 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Jerzy", "Łucki", "Łucki, Jerzy Łucki", "Kraśnik / Podlesie", "sąsiad na Podlesiu", [
    w(107, 1723, "właściciel miedzy sąsiedniej przy ogrodzie Kuczyńskim", "Rezygnacja ogrodu"),
])
merge_or_add("Marcin", "N. (sąsiad na Podlesiu)", "Marcin", "Kraśnik / Podlesie", "sąsiad na Podlesiu", [
    w(107, 1723, "sąsiad ogrodu Kuczyńskiego na Podlesiu", "Rezygnacja ogrodu"),
])
merge_or_add("Rodzina", "Ćwikłowie", "Ćwikłowie", "Kraśnik / Podlesie", "sąsiedzi na Podlesiu", [
    w(107, 1723, "właściciele ogrodu granicznego na Podlesiu", "Rezygnacja ogrodu"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzej Boguta", "Kraśnik / Podlesie", "uczciwy, nabywca", [
    w(107, 1723, "nabywca ogrodu Kuczyńskiego (20 zł) oraz ogrodu Wołoszyńskiego (70 zł)", "Rezygnacja ogrodu"),
])
merge_or_add("Jadwiga", "Byrakówna", "Byrakówna, Jadwiga Byrakówna", "Kraśnik / Podlesie", "żona Andrzeja Boguty", [
    w(107, 1723, "współnabywczyni ogrodu Kuczyńskiego (20 zł) i Wołoszyńskiego (70 zł)", "Rezygnacja ogrodu"),
])
merge_or_add("Michał", "Żminda", "Żminda, Michał Żminda", "Kraśnik", "uczciwy, sprzedający, ławnik", [
    w(107, 1723, "sprzedający ogród Wołoszyński Andrzejowi Bogucie za 70 zł", "Rezygnacja ogrodu"),
    w(108, 1723, "sprzedający ogród Wołoszyński (dokończenie intromisji)", "Rezygnacja ogrodu"),
    w(118, 1727, "ławnik przy intromisji chałupy przy baszcie Babie", "Rezygnacja chałupy"),
])
merge_or_add("Helena", "Buraczonka", "Buraczonka, Helena Buraczonka", "Kraśnik", "żona Michała Żmindy", [
    w(107, 1723, "współsprzedająca ogród Wołoszyński za 70 zł", "Rezygnacja ogrodu"),
    w(108, 1723, "współsprzedająca ogród Wołoszyński (dokończenie intromisji)", "Rezygnacja ogrodu"),
])
merge_or_add("Wojciech", "Boyko", "Boyko, Wojciech Boyko", "Kraśnik", "strażnik miejski", [
    w(108, 1723, "strażnik miejski ogłaszający intromisję ogrodu Wołoszyńskiego", "Rezygnacja ogrodu"),
])
merge_or_add("Eliasz", "Abramowicz", "Abramowicz, Eliasz Abramowicz", "Kraśnik / Wilkołaz", "niewierny, faktor skarbowy", [
    w(108, 1723, "faktor skarbowy obecny przy ważeniu kotłów z Wilkołaza", "Waga kotłów"),
])
merge_or_add("Zymbel", "Kapłowicz", "Kapłowicz, Zymbel Kapłowicz", "Wilkołaz", "niewierny, arendarz wilkołaski", [
    w(108, 1723, "odbiorca odważonych kotłów gorzałczanych i piwnego (238,5 funta)", "Waga kotłów"),
])
merge_or_add("Anna", "Młynarczykówna", "Młynarczykówna, Anna Młynarczykówna", "Kraśnik", "uczciwa, sprzedająca", [
    w(108, 1724, "sprzedająca ćwierć roli Młynarczykowską (początek wpisu)", "Rezygnacja roli"),
    w(109, 1724, "sprzedająca ćwierć roli Młynarczykowską Wojciechowi Kawce za 60 zł", "Rezygnacja roli"),
])
merge_or_add("N.", "Świerczyńska", "Świerczyńska [? / Sierakowska]", "Kraśnik", "sąsiadka roli", [
    w(109, 1724, "właścicielka sąsiedniej ćwierci roli", "Rezygnacja roli"),
])
merge_or_add("Rodzina", "Młynarczykowscy", "Młynarczykowscy", "Kraśnik", "sąsiedzi roli", [
    w(109, 1724, "właściciele sąsiedniej ćwierci Młynarczykowskiej", "Rezygnacja roli"),
])
merge_or_add("Wojciech", "Kawka", "Kawka, Wojciech Kawka", "Kraśnik", "uczciwy, nabywca", [
    w(109, 1724, "nabywca ćwierci roli Młynarczykowskiej za 60 zł", "Rezygnacja roli"),
])
merge_or_add("Katarzyna", "Grzymkówna", "Grzymkówna, Katarzyna Grzymkówna", "Kraśnik", "żona Wojciecha Kawki", [
    w(109, 1724, "współnabywczyni ćwierci roli Młynarczykowskiej za 60 zł", "Rezygnacja roli"),
])
merge_or_add("Jan", "Ślosarczyk", "Ślosarczyk, Jan Ślosarczyk", "Kraśnik", "woźny i strażnik miejski", [
    w(109, 1724, "woźny miejski ogłaszający intromisję ćwierci Młynarczykowskiej", "Rezygnacja roli"),
    w(110, 1724, "woźny miejski ogłaszający intromisję ogródka Foxowskiego", "Rezygnacja ogródka"),
    w(112, 1725, "woźny i strażnik miejski ogłaszający intromisję na Zarzeczu", "Rezygnacja roli"),
    w(114, 1725, "woźny ogłaszający intromisję ćwierci Troyczakowskiej", "Rezygnacja roli"),
    w(115, 1726, "strażnik miejski ogłaszający intromisję na Zarzeczu i ogrodu Piotrowczykowskiego", "Rezygnacja ogrodu"),
    w(116, 1726, "sługa miejski ogłaszający intromisję niwki na Górach", "Rezygnacja niwki"),
    w(117, 1727, "sługa i woźny miejski ogłaszający intromisję niwki", "Odkupna rezygnacja"),
    w(118, 1727, "woźny miejski ogłaszający intromisję chałupy przy baszcie Babie", "Rezygnacja chałupy"),
    w(119, 1727, "sługa miejski ogłaszający intromisję niwki Stawki", "Rezygnacja niwki"),
    w(120, 1727, "sługa miejski ogłaszający intromisję ćwierci Boroniowskiej", "Rezygnacja roli"),
    w(121, 1728, "woźny ogłaszający intromisję niwki Foxowskiej", "Rezygnacja niwki"),
    w(123, 1728, "sługa miejski ogłaszający intromisję niwki Foxowskiej", "Rezygnacja niwki"),
    w(124, 1728, "woźny ogłaszający intromisję roli na Górach", "Rezygnacja roli"),
])
merge_or_add("Helena", "Iwaniczonka", "Iwaniczonka, Helena Iwaniczonka", "Kraśnik", "żona Andrzeja Sadowskiego", [
    w(109, 1724, "współsprzedająca ogródek Foxowski (początek wpisu)", "Rezygnacja ogródka"),
    w(110, 1724, "współsprzedająca ogródek Foxowski Benedyktowi Strzałkowskiemu za 36 zł", "Rezygnacja ogródka"),
])
merge_or_add("Kazimierz", "Chrzanowicz", "Chrzanowicz, Kazimierz Chrzanowicz", "Kraśnik", "uczciwy, sąsiad", [
    w(110, 1724, "właściciel miedzy sąsiedniej przy ogródku Foxowskim", "Rezygnacja ogródka"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "uczciwy, nabywca", [
    w(110, 1724, "nabywca ogródka Foxowskiego za 36 zł", "Rezygnacja ogródka"),
    w(119, 1727, "nabywca niwki Stawki od Jana i Kazimierza Barankowiczów za 70 zł", "Rezygnacja niwki"),
])
merge_or_add("Marianna", "Bodnicka", "Bodnicka, Marianna Bodnicka, Marianna Janczarkówna alias Bodnicka", "Kraśnik", "żona Benedykta Strzałkowskiego", [
    w(110, 1724, "współnabywczyni ogródka Foxowskiego za 36 zł", "Rezygnacja ogródka"),
    w(119, 1727, "współnabywczyni niwki Stawki za 70 zł", "Rezygnacja niwki"),
])

# #111–#115
merge_or_add("Szymon", "Wiatrek", "Wiatrek, Szymon Wiatrek", "Kraśnik / Zarzecze", "uczciwy, sprzedający", [
    w(111, 1725, "sprzedający kwaterę półanka na Zarzeczu Grzegorzowi Ryciowi za 120 zł", "Rezygnacja roli"),
    w(112, 1725, "sprzedający kwaterę półanka (dokończenie intromisji)", "Rezygnacja roli"),
])
merge_or_add("Anna", "Troyczakówna", "Troyczakówna, Anna Troyczakówna", "Kraśnik / Zarzecze", "żona Szymona Wiatrka", [
    w(111, 1725, "współsprzedająca kwaterę półanka na Zarzeczu za 120 zł", "Rezygnacja roli"),
    w(112, 1725, "współsprzedająca kwaterę półanka (dokończenie intromisji)", "Rezygnacja roli"),
])
merge_or_add("Kwatera", "Opiekowska", "Opiekowska", "Kraśnik / Zarzecze", "grunt sąsiedni na Zarzeczu", [
    w(111, 1725, "miedza sąsiednia przy kwaterze na Zarzeczu", "Rezygnacja roli"),
])
merge_or_add("Jan", "Troyczak", "Troyczak, Jan Troyczak", "Kraśnik / Zarzecze", "sąsiad na Zarzeczu", [
    w(111, 1725, "właściciel sąsiedniej miedzy na Zarzeczu", "Rezygnacja roli"),
])
merge_or_add("Grzegorz", "Ryć", "Ryć, Grzegorz Ryć", "Kraśnik / Zarzecze", "uczciwy, nabywca", [
    w(111, 1725, "nabywca kwatery półanka z chałupą i stodołą na Zarzeczu za 120 zł", "Rezygnacja roli"),
])
merge_or_add("Jadwiga", "Bronkówna", "Bronkówna, Jadwiga Bronkówna", "Kraśnik / Zarzecze", "żona Grzegorza Rycia", [
    w(111, 1725, "współnabywczyni kwatery półanka na Zarzeczu za 120 zł", "Rezygnacja roli"),
])
merge_or_add("Wojciech", "Wolaczek", "Wolaczek, Wojciech Wolaczek, Wojciech Wolak", "Kraśnik / Zarzecze", "uczciwy, szwagier Nowaczków, nabywca", [
    w(112, 1725, "kwitujący szwagrów Nowaczków z odbioru 40 zł spłaty sukcesyjnej", "Kwit rodzinny"),
    w(114, 1725, "nabywca trzeciej części półanka Słownikowskiej na Zarzeczu za 50 zł", "Rezygnacja roli"),
])
merge_or_add("Teresa", "Nowakówna", "Nowakówna, Teresa Nowakówna, Teresa Wolakówna", "Kraśnik / Zarzecze", "żona Wojciecha Wolaczka / Wolaka", [
    w(112, 1725, "kwitująca braci Nowaczków z odbioru 40 zł spłaty sukcesyjnej", "Kwit rodzinny"),
    w(114, 1725, "współnabywczyni trzeciej części półanka Słownikowskiej za 50 zł", "Rezygnacja roli"),
])
merge_or_add("Mikołaj", "Nowaczek", "Nowaczek, Mikołaj Nowaczek", "Kraśnik", "brat Teresy Nowakówny", [
    w(112, 1725, "spłacający siostrę Teresę i szwagra kwotą 40 zł", "Kwit rodzinny"),
])
merge_or_add("Tomasz", "Nowaczek", "Nowaczek, Tomasz Nowaczek", "Kraśnik", "brat Teresy Nowakówny", [
    w(112, 1725, "spłacający siostrę Teresę i szwagra kwotą 40 zł", "Kwit rodzinny"),
])
merge_or_add("Rodzina", "Troyczakowie", "Troyczakowie", "Kraśnik / Zarzecze", "sukcesorowie ćwierci Troyczakowskiej", [
    w(113, 1725, "sprzedający ćwierć Troyczakowską na Zarzeczu Stanisławowi Brogowi za 100 zł", "Rezygnacja roli"),
])
merge_or_add("Ćwierć", "Chałupowska", "Chałupowska [? / Kałupowska]", "Kraśnik / Zarzecze", "ćwierć sąsiednia na Zarzeczu", [
    w(113, 1725, "miedza sąsiednia przy ćwierci Troyczakowskiej", "Rezygnacja roli"),
])
merge_or_add("Tomasz", "Troyczak", "Troyczak, Tomasz Troyczak", "Kraśnik / Zarzecze", "uczciwy, sąsiad", [
    w(113, 1725, "właściciel sąsiedniej miedzy na Zarzeczu", "Rezygnacja roli"),
])
merge_or_add("Stanisław", "Brog", "Brog, Stanisław Brog", "Kraśnik / Zarzecze", "uczciwy, zięć i nabywca", [
    w(113, 1725, "nabywca ćwierci Troyczakowskiej na Zarzeczu za 100 zł", "Rezygnacja roli"),
])
merge_or_add("Marianna", "Troyczakówna (żona Broga)", "Troyczakówna, Marianna Troyczakówna", "Kraśnik / Zarzecze", "żona Stanisława Broga", [
    w(113, 1725, "współnabywczyni ćwierci Troyczakowskiej (córka) za 100 zł", "Rezygnacja roli"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukasz Wójcik", "Kraśnik / Zarzecze", "uczciwy, sąsiad", [
    w(114, 1725, "zaproszony sąsiad przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
])
merge_or_add("Józef", "Jarczyk", "Jarczyk, Józef Jarczyk", "Kraśnik / Zarzecze", "uczciwy, sąsiad", [
    w(114, 1725, "zaproszony sąsiad przy intromisji ćwierci Troyczakowskiej", "Rezygnacja roli"),
])
merge_or_add("Adam", "Słownik", "Słownik, Adam Słownik", "Kraśnik / Zarzecze", "uczciwy, sprzedający", [
    w(114, 1725, "sprzedający trzecią część półanka Słownikowską Wojciechowi Wolakowi za 50 zł", "Rezygnacja roli"),
])
merge_or_add("Jadwiga", "Czyżówna", "Czyżówna, Jadwiga Czyżówna", "Kraśnik / Zarzecze", "żona Adama Słownika", [
    w(114, 1725, "współsprzedająca część półanka na Zarzeczu za 50 zł", "Rezygnacja roli"),
])
merge_or_add("Bartosz", "Piecyk", "Piecyk, Bartosz Piecyk", "Kraśnik / Zarzecze", "sąsiad na Zarzeczu", [
    w(114, 1725, "właściciel sąsiedniej miedzy na Zarzeczu", "Rezygnacja roli"),
])
merge_or_add("Sebastian", "Kilian", "Kilian, Sebastian Kilian", "Kraśnik / Zarzecze", "sąsiad na Zarzeczu", [
    w(114, 1725, "właściciel sąsiedniej miedzy na Zarzeczu", "Rezygnacja roli"),
])
merge_or_add("Ewa", "Nowacka", "Nowacka, Ewa Nowacka", "Kraśnik", "żona Kacpra Frankiewicza", [
    w(115, 1726, "współsprzedająca ogród Piotrowczykowski Andrzejowi Zdybiowi za 80 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Regina", "Burzynczonka", "Burzynczonka, Regina Burzynczonka", "Kraśnik", "żona Andrzeja Zdyba", [
    w(115, 1726, "współnabywczyni ogrodu Piotrowczykowskiego za 80 zł", "Rezygnacja ogrodu"),
])

# #116–#120
merge_or_add("Mateusz", "Kielacz", "Kielacz, Mateusz Kielacz, Matyasz Kielacz", "Kraśnik / Góry", "uczciwy, sprzedający", [
    w(116, 1726, "sprzedający niwkę z chałupą i stodołą na Górach Błażejowi Mielcarzowi za 120 zł", "Rezygnacja niwki"),
])
merge_or_add("Błażej", "Mielcarz", "Mielcarz, Błażej Mielcarz", "Kraśnik / Góry", "uczciwy, nabywca", [
    w(116, 1726, "nabywca niwki z chałupą i stodołą na Górach za 120 zł", "Rezygnacja niwki"),
])
merge_or_add("Katarzyna", "Łaździkówna", "Łaździkówna, Katarzyna Łaździkówna", "Kraśnik / Góry", "żona Błażeja Mielcarza", [
    w(116, 1726, "współnabywczyni niwki na Górach za 120 zł", "Rezygnacja niwki"),
])
merge_or_add("Stanisław", "Kubiśn", "Kubiśn, Stanisław Kubiśn", "Kraśnik / Góry", "sąsiad na Górach", [
    w(116, 1726, "właściciel sąsiedniej miedzy na Górach", "Rezygnacja niwki"),
])
merge_or_add("Matyjasz", "Wolak", "Wolak, Matyjasz Wolak", "Kraśnik / Góry", "sąsiad na Górach", [
    w(116, 1726, "właściciel sąsiedniej miedzy na Górach", "Rezygnacja niwki"),
])
merge_or_add("Jan", "Mrozowicz", "Mrozowicz, Jan Mrozowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(116, 1726, "burmistrz przy intromisji niwki na Górach", "Rezygnacja niwki"),
])
merge_or_add("Jakub", "Wirkowski", "Wirkowski, Jakub Wirkowski", "Kraśnik", "uczciwy, sprzedający", [
    w(117, 1727, "sprzedający odkupnym sposobem niwkę Marcinowi Stachowiczowi za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Katarzyna", "Wirkowska", "Wirkowska, Katarzyna Wirkowska", "Kraśnik", "żona Jakuba Wirkowskiego", [
    w(117, 1727, "współsprzedająca niwkę za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Mateusz", "Borusia", "Borusia, Mateusz Borusia", "Ruchynin / Kraśnik", "małżonek sprzedający", [
    w(117, 1727, "współsprzedający niwkę odkupnym sposobem za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Katarzyna", "Mazurówna", "Mazurówna, Katarzyna Mazurówna", "Ruchynin / Kraśnik", "żona Mateusza Borusi", [
    w(117, 1727, "współsprzedająca niwkę za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Sebastian", "Studziszek", "Studziszek, Sebastian Studziszek", "Kraśnik", "nieboszczyk, zastawca", [
    w(117, 1727, "poprzedni właściciel niwki danej w zastawie", "Odkupna rezygnacja"),
])
merge_or_add("Marcin", "Stachowicz", "Stachowicz, Marcin Stachowicz", "Kraśnik", "uczciwy, nabywca", [
    w(117, 1727, "nabywca niwki odkupnym sposobem za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Ewa", "Kiliańska", "Kiliańska, Ewa Kiliańska", "Kraśnik", "żona Marcina Stachowicza", [
    w(117, 1727, "współnabywczyni niwki za 70 zł", "Odkupna rezygnacja"),
])
merge_or_add("Wawrzyniec", "Burzyński", "Burzyński, Wawrzyniec Burzyński", "Kraśnik", "uczciwy, sprzedający", [
    w(118, 1727, "sprzedający chałupę przy baszcie Babie Szymonowi Dudkowi za 78 zł", "Rezygnacja chałupy"),
])
merge_or_add("Teresa", "Burzyńska", "Burzyńska, Teresa Burzyńska", "Kraśnik", "żona Wawrzyńca Burzyńskiego", [
    w(118, 1727, "współsprzedająca chałupę przy baszcie Babie za 78 zł", "Rezygnacja chałupy"),
])
merge_or_add("Szymon", "Dudek", "Dudek, Szymon Dudek", "Kraśnik", "uczciwy, nabywca", [
    w(118, 1727, "nabywca chałupy przy baszcie Babie za 78 zł", "Rezygnacja chałupy"),
])
merge_or_add("Zofia", "Laskoszówna", "Laskoszówna, Zofia Laskoszówna", "Kraśnik", "żona Szymona Dudka", [
    w(118, 1727, "współnabywczyni chałupy przy baszcie Babie za 78 zł", "Rezygnacja chałupy"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimierz Barankowicz", "Kraśnik", "sławetny, brat rodzony", [
    w(119, 1727, "współsprzedający niwkę Stawkę Benedyktowi Strzałkowskiemu za 70 zł", "Rezygnacja niwki"),
])
merge_or_add("Anna", "Łysa", "Łysa, Anna Łysa", "Kraśnik", "żona Jana Barankowicza", [
    w(119, 1727, "współsprzedająca niwkę Stawkę za 70 zł", "Rezygnacja niwki"),
])
merge_or_add("Agnieszka", "Ożarówna", "Ożarówna, Agnieszka Ożarówna", "Kraśnik", "żona Kazimierza Barankowicza", [
    w(119, 1727, "współsprzedająca niwkę Stawkę za 70 zł", "Rezygnacja niwki"),
])
merge_or_add("Niwka", "Grymuziowska", "Grymuziowska", "Kraśnik", "niwka sąsiednia", [
    w(119, 1727, "miedza sąsiednia przy niwce Stawce", "Rezygnacja niwki"),
])
merge_or_add("Niwka", "Frankowska", "Frankowska", "Kraśnik", "niwka sąsiednia", [
    w(119, 1727, "miedza sąsiednia przy niwce Stawce", "Rezygnacja niwki"),
])
merge_or_add("Jan", "Potokowicz", "Potokowicz, Jan Potokowicz, Joannes Potokowic", "Kraśnik / Podlesie", "cechmistrz szewski, nabywca", [
    w(119, 1727, "cechmistrz cechu szewskiego przy intromisji niwki Stawki", "Rezygnacja niwki"),
    w(121, 1728, "nabywca połowy niwki Foxowskiej na Podlesiu za 100 zł", "Rezygnacja niwki"),
    w(122, 1728, "cechmistrz szewski (Sutorum) w elekcji 1728", "Elekcja magistratu"),
    w(123, 1728, "nabywca 1/8 niwki Foxowskiej na Podlesiu za 20 zł", "Rezygnacja niwki"),
    w(124, 1728, "nabywca kawałka roli Łysyków na Górach za 42 zł", "Rezygnacja roli"),
])
merge_or_add("Jakub", "Wrótkowski", "Wrótkowski, Jakub Wrótkowski", "Kraśnik / Piasek", "uczciwy, sprzedający", [
    w(120, 1727, "sprzedający ćwierć roli Boroniowską na Piasku Andrzejowi Petce za 70 zł", "Rezygnacja roli"),
])
merge_or_add("Katarzyna", "Boroniowa", "Boroniowa, Katarzyna Boroniowa", "Kraśnik / Piasek", "żona Jakuba Wrótkowskiego (1. voto Boroniowa)", [
    w(120, 1727, "współsprzedająca ćwierć Boroniowską na Piasku za 70 zł", "Rezygnacja roli"),
])
merge_or_add("Bartłomiej", "Mendal", "Mendal, Bartłomiej Mendal", "Kraśnik / Piasek", "uczciwy, sąsiad na Piasku", [
    w(120, 1727, "właściciel sąsiedniej miedzy przy ćwierci Boroniowskiej", "Rezygnacja roli"),
])
merge_or_add("Andrzej", "Tokarz", "Tokarz, Andrzej Tokarz", "Kraśnik / Piasek", "uczciwy, sąsiad na Piasku", [
    w(120, 1727, "właściciel sąsiedniej miedzy przy ćwierci Boroniowskiej", "Rezygnacja roli"),
])
merge_or_add("Andrzej", "Petka", "Petka, Andrzej Petka", "Kraśnik / Piasek", "uczciwy, młynarz grobelny, nabywca", [
    w(120, 1727, "nabywca ćwierci Boroniowskiej na Piasku za 70 zł", "Rezygnacja roli"),
])
merge_or_add("Łucja", "Tokarzówna", "Tokarzówna, Łucja Tokarzówna", "Kraśnik / Piasek", "żona Andrzeja Petki", [
    w(120, 1727, "współnabywczyni ćwierci Boroniowskiej na Piasku za 70 zł", "Rezygnacja roli"),
])

# #121–#125
merge_or_add("Tomasz", "Iżewski", "Iżewski, Tomasz Iżewski", "Kraśnik / Podlesie", "uczciwy, sprzedający, brat rodzony", [
    w(121, 1728, "sprzedający połowę niwki Foxowskiej na Podlesiu Janowi Potokowiczowi za 100 zł", "Rezygnacja niwki"),
    w(123, 1728, "sąsiad i brat przy rezygnacji 1/8 niwki Foxowskiej", "Rezygnacja niwki"),
])
merge_or_add("Agnieszka", "Dudkówna", "Dudkówna, Agnieszka Dudkówna", "Kraśnik / Podlesie", "żona Tomasza Iżewskiego", [
    w(121, 1728, "współsprzedająca połowę niwki Foxowskiej za 100 zł", "Rezygnacja niwki"),
])
merge_or_add("Marcin", "Ryka", "Ryka, Marcin Ryka [? / Rych]", "Kraśnik / Podlesie", "uczciwy, sąsiad na Podlesiu", [
    w(121, 1728, "właściciel sąsiedniej miedzy na Podlesiu", "Rezygnacja niwki"),
])
merge_or_add("Jadwiga", "Giżyńczonka", "Giżyńczonka, Jadwiga Giżyńczonka, Jadwiga Giżyńka", "Kraśnik / Podlesie", "żona Jana Potokowicza", [
    w(121, 1728, "współnabywczyni połowy niwki Foxowskiej za 100 zł", "Rezygnacja niwki"),
    w(123, 1728, "współnabywczyni 1/8 niwki Foxowskiej za 20 zł", "Rezygnacja niwki"),
    w(124, 1728, "współnabywczyni kawałka roli Łysyków na Górach za 42 zł", "Rezygnacja roli"),
])
merge_or_add("Jan", "Chrzanowski", "Chrzanowski, Jan Chrzanowski", "Kraśnik", "sławetny, pisarz miejski", [
    w(121, 1728, "pisarz przy intromisji niwki Foxowskiej", "Rezygnacja niwki"),
    w(123, 1728, "pisarz przy intromisji 1/8 niwki Foxowskiej", "Rezygnacja niwki"),
    w(124, 1728, "pisarz przy intromisji roli Łysyków na Górach", "Rezygnacja roli"),
])
merge_or_add("Matyjasz", "Rozyński", "Rozyński, Matyjasz Rozyński, Mathias Rozyński", "Kraśnik", "konsul, burmistrz", [
    w(122, 1728, "konsul w elekcji 1728", "Elekcja magistratu"),
    w(124, 1728, "burmistrz przy intromisji roli na Górach", "Rezygnacja roli"),
])
merge_or_add("Marcin", "Marczewicz", "Marczewicz, Marcin Marczewicz", "Kraśnik", "cechmistrz kowalski", [
    w(122, 1728, "cechmistrz kowalski (Fabrorum) w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Jan", "Nowel", "Nowel, Jan Nowel", "Kraśnik", "cechmistrz tkacki", [
    w(122, 1728, "cechmistrz tkacki (Textorum) w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Jan", "Czelej", "Czelej, Jan Czelej", "Kraśnik / Piasek", "wójt na Przedmieściu Piasku", [
    w(122, 1728, "wójt na Przedmieściu Piasku potwierdzony w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Stanisław", "Decyk", "Decyk, Stanisław Decyk", "Kraśnik / Zarzecze", "wójt na Zarzeczu", [
    w(122, 1728, "wójt na Zarzeczu w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Szymon", "Trzaskawka", "Trzaskawka, Szymon Trzaskawka", "Kraśnik / Góry i Podlesie", "wójt na Górach i Podlesiu", [
    w(122, 1728, "wójt na Górach i Podlesiu w elekcji 1728", "Elekcja magistratu"),
])
merge_or_add("Helena", "Frankiewiczówna", "Frankiewiczówna, Helena Frankiewiczówna", "Kraśnik", "żona Andrzeja Sadowskiego, córka Stanisława", [
    w(123, 1728, "współsprzedająca 1/8 niwki Foxowskiej za 20 zł", "Rezygnacja niwki"),
])
merge_or_add("Stanisław", "Frankiewicz", "Frankiewicz, Stanisław Frankiewicz", "Kraśnik", "nieboszczyk, ojciec Heleny", [
    w(123, 1728, "poprzedni właściciel niwki Foxowskiej po rodzicach", "Rezygnacja niwki"),
])
merge_or_add("Anna", "Frankiewiczowa", "Frankiewiczowa, Anna Frankiewiczowa", "Kraśnik", "nieboszczka, matka Heleny", [
    w(123, 1728, "poprzednia współwłaścicielka niwki Foxowskiej", "Rezygnacja niwki"),
])
merge_or_add("Maciej", "Łysyk", "Łysyk, Maciej Łysyk", "Kraśnik / Góry", "uczciwy, sprzedający", [
    w(124, 1728, "sprzedający kawałek roli na Górach Janowi Potokowiczowi za 42 zł", "Rezygnacja roli"),
])
merge_or_add("Marianna", "Wolakówna (żona Łysyka)", "Wolakówna, Marianna Wolakówna, Maryanna Wolakówna", "Kraśnik / Góry", "żona Macieja Łysyka", [
    w(124, 1728, "współsprzedająca kawałek roli na Górach za 42 zł", "Rezygnacja roli"),
])
merge_or_add("Kazimierz", "Łysyk", "Łysyk, Kazimierz Łysyk", "Kraśnik / Góry", "nieboszczyk", [
    w(124, 1728, "poprzedni właściciel kawałka roli na Górach", "Rezygnacja roli"),
])
merge_or_add("Józef", "Świętoszyński", "Świętoszyński, Józef Świętoszyński", "Kraśnik / Góry", "sąsiad na Górach", [
    w(124, 1728, "właściciel sąsiedniej miedzy na Górach", "Rezygnacja roli"),
])
merge_or_add("N.", "Solecki", "Solecki", "Kraśnik / Góry", "nieboszczyk, sąsiad na Górach", [
    w(124, 1728, "były właściciel niwy granicznej na Górach", "Rezygnacja roli"),
])
merge_or_add("Moszek", "Eliaszowic", "Eliaszowic, Moszek Eliaszowic", "Izbica / Kraśnik", "niewierny, syn arendarza izbickiego, wierzyciel", [
    w(124, 1728, "pożyczający 500 zł na prowizję Nofthynowi Chemiciczowi", "Oblata karty"),
    w(125, 1728, "wierzyciel w oblatowanej karcie na 500 zł", "Oblata karty"),
])
merge_or_add("Nofthyn", "Chemicicz", "Chemicicz, Nofthyn Chemicicz", "Kraśnik / Rynek", "niewierny, dłużnik", [
    w(124, 1728, "pożyczający 500 zł pod zastaw domostwa w Rynku", "Oblata karty"),
    w(125, 1728, "dłużnik w karcie z 7 czerwca 1728", "Oblata karty"),
])
merge_or_add("Chaja", "Lachmanówna", "Lachmanówna, Chaja Lachmanówna", "Kraśnik / Rynek", "niewierna, żona Nofthyna", [
    w(124, 1728, "współdłużniczka na 500 zł pod zastaw domostwa w Rynku", "Oblata karty"),
])
merge_or_add("Estera", "Lachmanowa Cyruliczka", "Lachmanowa Cyruliczka, Estera Lachmanowa Cyruliczka", "Kraśnik / Rynek", "niewierna, matka", [
    w(124, 1728, "współdłużniczka na 500 zł z córką i zięciem", "Oblata karty"),
])
merge_or_add("Maryanna", "Tuderkówna", "Tuderkówna, Maryanna Tuderkówna", "Kraśnik", "uczciwa, córka Stanisława Tuderka", [
    w(125, 1727, "kwitująca Wojciecha Kozę z odbioru 22 zł za kwaterę roli Jardzikowskiej", "Kwit na rolę"),
])
merge_or_add("Stanisław", "Tuderek", "Tuderek, Stanisław Tuderek", "Kraśnik", "nieboszczyk, ojciec Maryanny", [
    w(125, 1727, "ojciec Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Anna", "Pastuszkowska", "Pastuszkowska, Anna Pastuszkowska", "Kraśnik", "matka Maryanny Tuderkówny", [
    w(125, 1727, "matka Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Wojciech", "Koza", "Koza, Wojciech Koza", "Kraśnik", "przedmieszczanin kraśnicki, nabywca", [
    w(125, 1727, "spłacający 22 zł Maryannie Tuderkównie za kwaterę roli Jardzikowskiej", "Kwit na rolę"),
])
merge_or_add("Zofia", "Jardzikówna", "Jardzikówna, Zofia Jardzikówna", "Kraśnik", "żona Wojciecha Kozy", [
    w(125, 1727, "współspłacająca 22 zł Maryannie Tuderkównie", "Kwit na rolę"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj, Stanisław Biegaj", "Kraśnik", "przedmieszczanin, świadek", [
    w(125, 1727, "świadek podpisany krzyżykiem na kwicie Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Stanisław", "Kieliszek", "Kieliszek, Stanisław Kieliszek", "Kraśnik", "przedmieszczanin, świadek", [
    w(125, 1727, "świadek podpisany krzyżykiem na kwicie Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Wojciech", "Piotrowczyk", "Piotrowczyk, Wojciech Piotrowczyk", "Kraśnik", "przedmieszczanin, świadek", [
    w(125, 1727, "świadek podpisany krzyżykiem na kwicie Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Józef", "Jardzik", "Jardzik, Józef Jardzik", "Kraśnik", "przedmieszczanin, świadek", [
    w(125, 1727, "świadek podpisany krzyżykiem na kwicie Maryanny Tuderkówny", "Kwit na rolę"),
])
merge_or_add("Szymon", "Zawacki", "Zawacki, Szymon Zawacki", "Kraśnik", "Wielebny ImX., proboszcz kraśnicki", [
    w(125, 1728, "kwitujący Augustyna Piotrowczyka z odbioru 90 zł z ogrodu Michała Piotrowczyka", "Kwit proboszcza"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik", "uczciwy, przedmieszczanin kraśnicki", [
    w(125, 1728, "wpłacający 90 zł ks. Szymonowi Zawackiemu z ogrodu Michała Piotrowczyka", "Kwit proboszcza"),
])
merge_or_add("Michał", "Piotrowczyk", "Piotrowczyk, Michał Piotrowczyk", "Kraśnik", "nieboszczyk, właściciel ogrodu w zastawie", [
    w(125, 1728, "były właściciel ogrodu będącego w zastawie u Kościoła Kraśnickiego", "Kwit proboszcza"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part5.json
known_vocab = set()
for p in gen_data:
    full = f"{p['imie']} {p['nazwisko']}".strip()
    known_vocab.add(full)
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_entities = 0
for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        entity = item.split("(")[0].strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part5.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part5.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j29_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for p in gen_data:
        writer.writerow({
            "Lp": p["lp"],
            "Nazwisko": p["nazwisko"],
            "Imię": p["imie"],
            "Miejsce": p["miejsce"],
            "Funkcja społeczna / zawód": p["funkcja"],
            "Skany źródłowe": p["skany_roboczo"],
            "Zakres lat": p["zakres_lat"],
            "Liczba wzmianek": p["liczba_wystapien"],
            "Warianty nazwiska": p["wariant_nazwiska"],
        })

print(f"Wygenerowano gen_data_j29_part5.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
