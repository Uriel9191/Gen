#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part7.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#175 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part7.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part6.json", "r", encoding="utf-8") as f:
    part6_gen = json.load(f)

profiles = {}
order = []

for rec in part6_gen:
    key = (rec["nazwisko"], rec["imie"], rec["miejsce"])
    profiles[key] = rec
    order.append(key)


def w(skan, rok, opis, kat):
    return {"skan": skan, "rok": rok, "opis": opis, "kategoria": kat}


def merge_or_add(nazwisko, imie, wariant, miejsce, funkcja, occs):
    key = (nazwisko, imie, miejsce)
    if key in profiles:
        p = profiles[key]
        existing_vars = [x.strip() for x in (p.get("wariant_nazwiska") or "").split(",") if x.strip()]
        for v in [x.strip() for x in (wariant or "").split(",") if x.strip()]:
            if v not in existing_vars:
                existing_vars.append(v)
        p["wariant_nazwiska"] = ", ".join(existing_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja
        existing_pairs = {(o["skan"], o["opis"]) for o in p["wystapienia"]}
        for o in occs:
            if (o["skan"], o["opis"]) not in existing_pairs:
                p["wystapienia"].append(o)
                existing_pairs.add((o["skan"], o["opis"]))
        p["wystapienia"].sort(key=lambda x: (x["skan"], x["rok"]))
        skany_list = sorted({o["skan"] for o in p["wystapienia"]})
        p["skany_list"] = skany_list
        p["skany_roboczo"] = ", ".join(str(s) for s in skany_list)
        lata = sorted({o["rok"] for o in p["wystapienia"]})
        p["zakres_lat"] = f"{lata[0]}–{lata[-1]}" if len(lata) > 1 else str(lata[0])
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        occs_sorted = sorted(occs, key=lambda x: (x["skan"], x["rok"]))
        skany_list = sorted({o["skan"] for o in occs_sorted})
        lata = sorted({o["rok"] for o in occs_sorted})
        lata_str = f"{lata[0]}–{lata[-1]}" if len(lata) > 1 else str(lata[0])
        profiles[key] = {
            "lp": len(order) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": ", ".join(str(s) for s in skany_list),
            "skany_list": skany_list,
            "zakres_lat": lata_str,
            "liczba_wystapien": len(occs_sorted),
            "wystapienia": occs_sorted,
        }
        order.append(key)


# --- Regestr Pogłównego 1744 (#151-#152) ---
poglowne_151 = [
    ("Pawłowa", "Wdowa", "Pawłowa wdowa", "Przedmieście Piasek", "wdowa", "16 gr"),
    ("Tokarczyk", "Kazimierz", "Kazimierz Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Walkowa", "Wdowa", "Walkowa wdowa", "Przedmieście Piasek", "wdowa", "1 zł 1 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Jajczyk", "Andrzej", "Andrzej Jajczyk", "Przedmieście Piasek", "przedmieszczanin (syn Jajczyków)", "1 zł 1 gr"),
    ("Kępa", "Jan", "Jan Kępa", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Kusakowa", "Wdowa", "Wdowa Kusakowa", "Przedmieście Piasek", "wdowa", "16 gr"),
    ("Rzadkowski", "Andrzej", "Andrzej Rzadkowski", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Szymanówna", "(brak imienia)", "Szymanówna", "Przedmieście Piasek", "mieszkanka", "1 zł 1 gr"),
    ("Troyczak", "Wojciech", "Wojciech Troyczak", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Garczyński", "Jan", "Jan Garczyński", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Troyczak", "Józef", "Józef Troyczak", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "przedmieszczanin, młynarz", "2 zł 2 gr"),
    ("Bartoszkówna", "Zofia", "Zofia Bartoszkówna", "Przedmieście Piasek", "mieszkanka", "1 zł 1 gr"),
    ("Decykowa", "Stachowa", "Stachowa Decykowa", "Przedmieście Piasek", "mieszkanka", "1 zł 1 gr"),
    ("Czelej", "Jan", "Jan Czelej", "Przedmieście Piasek", "przedmieszczanin", "1 zł 1 gr"),
    ("Lachon", "Tomasz", "Tomasz Lachon", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 1 gr"),
    ("Ćwieka", "Kazimierz", "Kazimierz Ćwieka", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Rodzenkowa", "Córka", "Rodzenkowa córka", "Przedmieście Zarzecze", "mieszkanka", "1 zł 1 gr"),
    ("Kilianek", "Stanisław", "Stanisław Kilianek", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 1 gr"),
    ("Rodzenek", "Piotr", "Piotr Rodzenek", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "3 zł 3 gr"),
    ("Politanski", "Jan", "Jan Politanski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 1 gr"),
    ("Jaśkiewiczówna", "(brak imienia)", "Jaśkiewiczówna", "Przedmieście Zarzecze", "mieszkanka", "15 gr"),
    ("Wardęga", "(brak imienia)", "Wardęga", "Przedmieście Zarzecze", "mieszkaniec", "15 gr"),
    ("Kosaczek", "Sebastyan", "Sebastyan Kosaczek", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Rymarczyk", "Andrzej", "Andrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Rymarczyk", "Marcin", "Marcin Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Decykówna", "(brak imienia)", "Decykówna", "Przedmieście Zarzecze", "mieszkanka", "1 zł 1 gr"),
    ("Przybylski", "Andrzej", "Andrzej Przybylski", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Zdyb", "Tomasz", "Tomasz Zdyb", "Przedmieście Zarzecze", "przedmieszczanin (na Zdybowskiego)", "1 zł 1 gr"),
    ("Rzadkowski", "Bartłomiej", "Bartłomiej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 16 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Łysak", "Kazimierz", "Kazimierz Łysak", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Dubasowa", "Wdowa", "Dubasowa wdowa", "Przedmieście Zarzecze", "wdowa", "1 zł 1 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 1 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Biegaj", "Mikołaj", "Mikołaj Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Zawadzka", "Pani", "Pani Zawadzka", "Przedmieście Zarzecze", "mieszkanka", "1 zł 1 gr"),
    ("Troyczak", "Tomasz", "Tomasz Troyczak", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Biegaj", "Paweł", "Paweł Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "3 zł 3 gr"),
    ("Wójcik", "Stanisław", "Stanisław Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Czelej", "Krzysztof", "Krzysztof Czelej", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Szymon", "(komornik)", "Szymon", "Przedmieście Zarzecze", "mieszkaniec (u K. Czeleja)", "1 zł 1 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 1 gr"),
    ("Wiatrek", "Jan", "Jan Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Koza", "Marcin", "Marcin Koza", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Kudrel", "Paweł", "Paweł Kudrel", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Młynarczykowa", "Wdowa", "Młynarczykowa wdowa", "Przedmieście Zarzecze", "wdowa", "16 gr"),
    ("Piotrowczyk", "Stanisław", "Stanisław Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł 2 gr"),
    ("Michot", "Wojciech", "Wojciech Michot", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Kępa", "Tomasz", "Tomasz Kępa", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Grzymek", "Krzysztof", "Krzysztof Grzymek", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Rzadkowczyk", "(komornik)", "Rzadkowczyk", "Góry i Podlesie", "mieszkaniec", "16 gr"),
    ("Sołtyska", "Wdowa", "Sołtyska wdowa", "Góry i Podlesie", "wdowa", "16 gr"),
    ("Rzadkowska", "Wdowa", "Rzadkowska wdowa", "Góry i Podlesie", "wdowa", "16 gr"),
    ("Troyczak", "Jakub", "Jakub Troyczak", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Grzymek", "Mikołaj", "Mikołaj Grzymek", "Góry i Podlesie", "przedmieszczanin", "1 zł 1 gr"),
    ("Strażniczek", "Matyasz", "Matyasz Strażniczek", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Ziętak", "Andrzej", "Andrzej Ziętak", "Góry i Podlesie", "przedmieszczanin", "1 zł 1 gr"),
    ("Tokarczyk", "Antoni", "Antoni Tokarczyk", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Wilczyński", "Antoni", "Antoni Wilczyński", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Jardzykowa", "Frankowa", "Frankowa Jardzykowa", "Góry i Podlesie", "mieszkanka", "16 gr"),
    ("Łapka", "Józef", "Józef Łapka", "Góry i Podlesie", "przedmieszczanin", "2 zł 17 gr"),
    ("Wardężanka", "Anka", "Anka Wardężanka", "Góry i Podlesie", "mieszkanka", "1 zł 1 gr"),
    ("Zdyb", "Bartosz", "Bartosz Zdyb", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Ćwieka", "Jan", "Jan Ćwieka", "Góry i Podlesie", "przedmieszczanin", "3 zł 3 gr"),
    ("Wilczyński", "Matyasz", "Matyasz Wilczyński", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Furman", "Błażej", "Błażej Furman", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Kawka", "Mikołaj", "Mikołaj Kawka", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Szustakowina", "Wdowa", "Wdowa Szustakowina", "Góry i Podlesie", "wdowa", "15 gr"),
    ("Świetlińska", "Wdowa", "Świetlińska wdowa", "Góry i Podlesie", "wdowa", "15 gr"),
    ("Sidacz", "Matyasz", "Matyasz Sidacz", "Góry i Podlesie", "przedmieszczanin", "1 zł 1 gr"),
    ("Koza", "Józef", "Józef Koza", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Ćwieka", "Marcin", "Marcin Ćwieka", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
]
for naz, im, war, miej, funk, kw in poglowne_151:
    merge_or_add(naz, im, war, miej, funk, [w(151, 1744, f"Regestr Pogłównego 1744 ({kw})", "Regestr pogłównego 1744")])

for naz, im, war, miej, funk, kw in [
    ("Zakoński", "Wojciech", "Wojciech Zakoński", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Boguta", "Jan", "Jan Boguta", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Góry i Podlesie", "przedmieszczanin", "2 zł 2 gr"),
    ("Latosiewicz", "Jakub", "Jakub Latosiewicz", "Góry i Podlesie", "przedmieszczanin", "1 zł 1 gr"),
]:
    merge_or_add(naz, im, war, miej, funk, [w(152, 1744, f"Regestr Pogłównego 1744 ({kw})", "Regestr pogłównego 1744")])

# --- Postacie z ordynacji, rachunków i elekcji (#152-#171) ---
merge_or_add("Wierzbowski", "Samuel", "Wierzbowski", "Ordynacja Zamojska", "ekonom, komisarz", [
    w(153, 1744, "wspomnienie dyspozycji z 1728 r.", "Ordynacja komisarska 1744"),
    w(158, 1744, "wspomnienie dyspozycji z 1719 i 1722 r.", "Ordynacja komisarska ok. 1744"),
])
merge_or_add("Wilczyński", "Matyasz", "Matyasz Wilczyński, Maciej Wilczyński", "Góry i Podlesie", "wójt przedmiejski, poborca", [
    w(154, 1744, "wójt przedmiejski (4 symple = 96 zł 8 gr)", "Rachunki skarbowe ok. 1744"),
    w(174, 1746, "Sympla 1746 (20 gr)", "Sympla 1746"),
])
merge_or_add("Latosiewicz", "Matyasz", "Matyasz Latosiewicz", "Miasto Kraśnik", "poborca, mieszczanin", [
    w(154, 1744, "poborca 2 sympel (95 zł 6 gr)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Petrykowski", "Antoni", "Antoni Petrykowski", "Miasto Kraśnik", "poborca, radziecki", [
    w(154, 1744, "poborca 2 sympel i pogłównego", "Rachunki skarbowe ok. 1744"),
    w(155, 1744, "poborca 1 raty pogłównego (109 zł 15 gr)", "Rachunki skarbowe ok. 1744"),
    w(157, 1744, "obrany radzieckim", "Elekcja Magistratu ok. 1744"),
    w(161, 1746, "rezydencja: 5 sympel (451 zł 25 gr)", "Rachunki skarbowe 1744–1746"),
    w(166, 1746, "obrany radzieckim (11 VII 1746)", "Elekcja Magistratu 11 VII 1746"),
])
merge_or_add("Nowak", "Mikołaj", "Mikołaj Nowak", "Przedmieście Piasek", "poborca", [
    w(154, 1744, "poborca na podwody solne (20 zł 24 gr)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Kołton", "Szymon", "Szymon Kołton, Szymon Kołtonek", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(154, 1744, "poborca 4 sympel (117 zł 22 gr) i regestru (106 zł 20 gr)", "Rachunki skarbowe ok. 1744"),
    w(155, 1744, "poborca 1 raty pogłównego (56 zł 26 gr)", "Rachunki skarbowe ok. 1744"),
    w(165, 1746, "justyfikacja retentów", "Justyfikacja retentów 1746"),
    w(166, 1746, "retenta pogłówniane (12 gr)", "Elekcja Magistratu 11 VII 1746"),
    w(173, 1746, "Sympla 1746 (23 gr)", "Sympla 1746"),
])
merge_or_add("Wiatrek", "Matyasz", "Matyasz Wiatrek", "Góry i Podlesie", "poborca przedmiejski", [
    w(155, 1744, "poborca 1 raty pogłównego na Podlesiu (60 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Taroczkiewicz", "(pisarz Trybunału)", "Taroczkiewicz", "Zamość (Trybunał Zamojski)", "pisarz Trybunału Zamojskiego", [
    w(156, 1744, "opłata 26 zł 20 gr", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Derbedrasiewicz", "(pisarz sądów)", "Derbedrasiewicz", "Zamość (Trybunał Zamojski)", "pisarz sądowy", [
    w(156, 1744, "opłata 40 zł", "Rachunki skarbowe ok. 1744"),
    w(159, 1744, "kwity od pisarza Trybunału Zamoyskiego", "Dekret i podpis komisarza ok. 1744"),
])
merge_or_add("Pinkwasowa", "Stara", "Pinkwasowa Stara", "Miasto Kraśnik (gmina żydowska)", "wierzycielka", [
    w(156, 1744, "spłata zatrzymanego długu (30 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Arendarz", "Kraśnicki", "Arendarz Kraśnicki", "Miasto Kraśnik", "arendarz", [
    w(156, 1744, "spłata długu (3 zł)", "Rachunki skarbowe ok. 1744"),
    w(175, 1746, "budowa domu arendarza (Berka Abrahamowicza)", "Dekret uniewinniający 24 X 1746"),
])
merge_or_add("Bakałarz", "Szachna", "Szachna Bakałarz", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(156, 1744, "spłata zaległego długu (145 zł 15 gr)", "Rachunki skarbowe ok. 1744"),
    w(159, 1744, "ugoda o pożyczkę 110 zł (prowizja 50 zł)", "Dekret i podpis komisarza ok. 1744"),
    w(164, 1746, "wypłata długu (50 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Szachna", "(syn korzennik)", "Szachna (syn korzennik)", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(156, 1744, "spłata długu (10 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Chajka", "Berek", "Berek Chajka", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(156, 1744, "spłata długu (12 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Wigdorowicz", "Szloma", "Szloma Wigdorowicz", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(156, 1744, "spłata długu (152 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Jarosławski", "Żyd", "Jarosławski Żyd", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(156, 1744, "spłata długu (29 zł)", "Rachunki skarbowe ok. 1744"),
])
merge_or_add("Sadowski", "Józef", "Józef Sadowski", "Miasto Kraśnik", "egzaktor, szafarz miejski", [
    w(157, 1744, "obrany egzaktorem / szafarzem", "Elekcja Magistratu ok. 1744"),
    w(165, 1746, "justyfikacja retentów", "Justyfikacja retentów 1746"),
    w(172, 1746, "Sympla 1746 (18 gr)", "Sympla 1746"),
])
merge_or_add("Blumberg", "Marszałek", "Blumberg (Marszałek)", "Ordynacja Zamojska", "marszałek", [
    w(159, 1744, "dyspozytor w sprawach Żydów kraśnickich", "Dekret i podpis komisarza ok. 1744"),
])
merge_or_add("Piotrowski", "Jakub", "Jakub Piotrowski", "Ordynacja Zamojska", "ekonom, komisarz", [
    w(159, 1744, "podpis pod ordynacją: Jakub Piotrowski Ekon.", "Dekret i podpis komisarza ok. 1744"),
    w(162, 1746, "opłata od uczynionej elekcji (144 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Kamiński", "JP", "Kamiński", "Kraśnik (okolice)", "wierzyciel", [
    w(161, 1746, "pożyczka dla miasta (114 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Różańcowe", "Bractwo Ś.", "Bractwo Ś. Różańca, Bractwo Różańcowe", "Kościół parafialny w Kraśniku", "bractwo kościelne", [
    w(161, 1746, "pożyczka dla miasta (12 zł 10 gr)", "Rachunki skarbowe 1744–1746"),
    w(169, 1746, "spór z burmistrzem S. Szankiewiczem o 25 zł z legacji J. Zycha", "Dekrety komisarskie 11 VII 1746"),
])
merge_or_add("Będziński", "(pisarz komisarza)", "Będziński", "Ordynacja Zamojska", "pisarz komisarza", [
    w(162, 1746, "opłata od pisania (12 zł 15 gr)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Sandomierska", "Scholasteria", "Scholasteria Sandomierska", "Sandomierz", "instytucja kościelna", [
    w(163, 1746, "ekspensa na egzekucję (4 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Miejski", "Strażnik", "Strażnik Miejski", "Miasto Kraśnik", "strażnik miejski", [
    w(163, 1746, "pensja (4 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Miejski", "Sługa", "Sługa Miejski", "Miasto Kraśnik", "sługa miejski", [
    w(163, 1746, "suchedni staremu i nowotnemu (52 zł 20 gr 1 szel.)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Trybunału Zamojskiego", "Pisarz", "Pisarz Trybunału Zamojskiego", "Zamość", "pisarz Trybunału", [
    w(163, 1746, "opłata (26 zł 20 gr)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Trybunał", "Deputat na", "Deputat na Trybunał", "Miasto Kraśnik", "deputat", [
    w(163, 1746, "opłata (105 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Michałek", "(drwal / cieśla)", "Michałek", "Miasto Kraśnik", "rzemieślnik", [
    w(164, 1746, "rżnięcie drzewa na młyn (7 zł 28 gr)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Ratuszny", "(z łaźni)", "Ratuszny", "Miasto Kraśnik", "wierzyciel", [
    w(164, 1746, "spłata długu (18 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Berek", "Żyd", "Berek Żyd", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(164, 1746, "spłata długu (2 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Maliński", "P.", "Maliński", "Miasto Kraśnik", "wierzyciel", [
    w(164, 1746, "spłata długu (27 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Eliaszowicz", "Szymon", "Szymon Eliaszowicz", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(164, 1746, "spłata długu (5 zł)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Abcio", "(wierzyciel)", "Abcio", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(164, 1746, "spłata długu (6 zł 3 gr)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Kisiel", "(wierzyciel)", "Kisiel", "Miasto Kraśnik", "wierzyciel", [
    w(164, 1746, "spłata długu (1 zł 28 gr)", "Rachunki skarbowe 1744–1746"),
])
merge_or_add("Dryga", "Maciej", "Maciej Dryga, Maciey Dryga", "Miasto Kraśnik", "poborca, mieszczanin", [
    w(165, 1746, "justyfikacja retentów", "Justyfikacja retentów 1746"),
    w(166, 1746, "retenta pogłówniane", "Elekcja Magistratu 11 VII 1746"),
    w(172, 1746, "Sympla 1746 (16 gr)", "Sympla 1746"),
])
merge_or_add("Zdyb", "Maciej", "Maciej Zdyb", "Przedmieście Piasek", "poborca", [
    w(165, 1746, "justyfikacja retentów (6 zł 2 gr)", "Justyfikacja retentów 1746"),
])
merge_or_add("Bryczek", "Maciej", "Maciej Bryczek", "Miasto Kraśnik", "poborca, mieszczanin", [
    w(165, 1746, "justyfikacja retentów", "Justyfikacja retentów 1746"),
    w(166, 1746, "retenta pogłówniane", "Elekcja Magistratu 11 VII 1746"),
    w(172, 1746, "Sympla 1746 (10 gr)", "Sympla 1746"),
])
merge_or_add("Krasowski", "Tomasz", "Tomasz Krasowski", "Miasto Kraśnik", "poborca, mieszczanin", [
    w(165, 1746, "justyfikacja retentów", "Justyfikacja retentów 1746"),
    w(166, 1746, "retenta pogłówniane", "Elekcja Magistratu 11 VII 1746"),
    w(172, 1746, "Sympla 1746 (8 gr)", "Sympla 1746"),
])
merge_or_add("Dzierżanowski", "Franciszek Grzymała", "Franciszek Grzymała Dzierżanowski", "Ordynacja Zamojska", "łowczy ziemi liwskiej, komisarz generalny", [
    w(167, 1746, "kondonowanie kary w ordynacji z 11 VII 1746", "Ordynacja komisarska 11 VII 1746"),
    w(171, 1746, "podpis pod ordynacją z 11 VII 1746", "Ordynacja i podpis 11 VII 1746"),
    w(174, 1746, "podpis pod Symplą 1746 (Dzierżanowski ŁZL)", "Sympla 1746"),
    w(175, 1746, "podpis pod dekretem z 24 X 1746", "Dekret uniewinniający 24 X 1746"),
])
merge_or_add("Chaimek", "Lejbuś", "Lejbuś Chaimek", "Miasto Kraśnik (gmina żydowska)", "mieszkaniec, suplikant", [
    w(168, 1746, "suplika o nadpłacony wyderkaf z placu Giżycowskiego", "Dekrety komisarskie 11 VII 1746"),
    w(169, 1746, "wyrok przyznający zwrot 69 zł 10 gr", "Dekrety komisarskie 11 VII 1746"),
])
merge_or_add("Moszkowicz", "Szachna", "Szachna Moszkowicz", "Miasto Kraśnik (gmina żydowska)", "mieszkaniec", [
    w(168, 1746, "posiadacz półplacu Giżycowskiego", "Dekrety komisarskie 11 VII 1746"),
    w(169, 1746, "nakaz zwrotu 34 zł 20 gr L. Chaimkowi", "Dekrety komisarskie 11 VII 1746"),
])
merge_or_add("Zycha", "Jakub (nieboszczyk)", "Jakub Zycha (nieboszczyk)", "Miasto Kraśnik", "testator", [
    w(169, 1746, "legacja 30 zł (25 zł) dla Bractwa Różańcowego", "Dekrety komisarskie 11 VII 1746"),
])
merge_or_add("Grzymek", "Mikołaj (nieboszczyk)", "Mikołaj Grzymek (nieboszczyk)", "Miasto Kraśnik", "zmarły dłużnik", [
    w(169, 1746, "rzekomy pożyczkobiorca 25 zł", "Dekrety komisarskie 11 VII 1746"),
    w(170, 1746, "odesłanie roszczeń do wdowy Grzymkowej", "Dekrety i ochrona ppoż. 11 VII 1746"),
])
merge_or_add("Grzymkowa", "Mikołajowa", "Mikołajowa Grzymkowa, Grzymkowa wdowa", "Miasto Kraśnik", "wdowa", [
    w(169, 1746, "przysięga w sprawie 25 zł Bractwa Różańcowego", "Dekrety komisarskie 11 VII 1746"),
    w(170, 1746, "wzmianka w wyroku", "Dekrety i ochrona ppoż. 11 VII 1746"),
    w(174, 1746, "Sympla 1746 (15 gr)", "Sympla 1746"),
])
merge_or_add("Strug", "Maciej", "Maciej Strug", "Miasto Kraśnik", "podskarbi Bractwa Różańcowego", [
    w(169, 1746, "przysięga jako podskarbi Bractwa Różańcowego", "Dekrety komisarskie 11 VII 1746"),
])

# --- Sympla 1746 (#172-#174) i Dekret 24 X 1746 (#175) ---
sympla_1746_172 = [
    ("Kosidło", "Franciszek", "Franciszek Kosidło", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Firzer", "Jan", "Jan Firzer", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Dudek", "Szymon", "Szymon Dudek", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Szymura", "Michał", "Michał Szymura", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "18 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Zanieski", "Antoni", "Antoni Zanieski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Wolak", "Maciej", "Maciej Wolak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Ślusarz", "Jakub", "Jakub Ślusarz", "Miasto Kraśnik", "mieszczanin, ślusarz", "18 gr"),
    ("Janczyk", "Stanisław", "Stanisław Janczyk", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Zychowska", "Wdowa", "Zychowska wdowa", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Morel", "Jan", "Jan Morel", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Latosiewicz", "Maciej", "Maciej Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Latosiewiczowa", "Wdowa", "Latosiewiczowa wdowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Łożoniak", "Adam", "Adam Łożoniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Krzękowski", "Łukasz", "Łukasz Krzękowski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Łożoniak", "Wawrzyniec", "Wawrzyniec Łożoniak", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Okoń", "Antoni", "Antoni Okoń", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Okoń", "Jan", "Jan Okoń", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Sidaczowa", "Wdowa", "Sidaczowa wdowa", "Miasto Kraśnik", "wdowa", "10 gr"),
    ("Młynarski", "Dominik", "Dominik Młynarski", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Ponikowski", "Kazimierz", "Kazimierz Ponikowski", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Młynarski", "Kazimierz", "Kazimierz Młynarski", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Barankiewicz", "Kazimierz", "Kazimierz Barankiewicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Witkowa", "Wdowa", "Witkowa wdowa", "Miasto Kraśnik", "wdowa", "10 gr"),
    ("Wilczyński", "Wojciech", "Wojciech Wilczyński", "Miasto Kraśnik", "mieszczanin", "27 gr"),
    ("Połokowicz", "Franciszek", "Franciszek Połokowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Barankiewicz", "Franciszek", "Franciszek Barankiewicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Połokowicz", "Antoni", "Antoni Połokowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kępa", "Antoni", "Antoni Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł 20 gr"),
    ("Kępa", "Jan", "Jan Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Puczyńska", "P.", "P. Puczyńska", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Miasto Kraśnik", "mieszczanin", "26 gr"),
    ("Frankowicz", "Wojciech", "Wojciech Frankowicz", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Lachoniowa", "Wdowa", "Lachoniowa wdowa", "Miasto Kraśnik", "wdowa", "8 gr"),
    ("Boguła", "Jędrzej", "Jędrzej Boguła", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Kacimirski", "Balcer", "Balcer Kacimirski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Pilaszkiewicz", "Kazimierz", "Kazimierz Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Chmurowiczowa", "Wdowa", "Chmurowiczowa wdowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Macąb", "Łukasz", "Łukasz Macąb", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Jardzykowa", "Janowa", "Janowa Jardzykowa", "Miasto Kraśnik", "mieszkanka", "25 gr"),
    ("Keykowa", "Jędrzejowa", "Jędrzejowa Keykowa", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Morel", "Marcin", "Marcin Morel", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Pilaszkiewicz", "Antoni", "Antoni Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Fiałkowicz", "Jan", "Jan Fiałkowicz", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Wolak", "Stanisław", "Stanisław Wolak", "Przedmieście Piasek", "przedmieszczanin", "1 zł 25 gr"),
    ("Antonikowa", "Wdowa", "Antonikowa wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Pašek", "Jan", "Jan Pašek", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Bieniek", "Paweł", "Paweł Bieniek", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Łapka", "Bartłomiej", "Bartłomiej Łapka", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Rymarczyk", "Mateusz", "Mateusz Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "23 gr"),
    ("Jeś", "Wawrzyniec", "Wawrzyniec Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł 3 gr"),
    ("Jeś", "Jędrzej", "Jędrzej Jeś", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Nowak", "Tomasz", "Tomasz Nowak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Jaśkiewiczówna", "Teresa", "Teresa Jaśkiewiczówna", "Przedmieście Piasek", "mieszkanka", "10 gr"),
    ("Jaśkiewiczówna", "Maryna", "Maryna Jaśkiewiczówna", "Przedmieście Piasek", "mieszkanka", "5 gr"),
    ("Tokarczykowa", "Szymonowa", "Szymonowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "20 gr"),
    ("Taraszkiewicz", "Maciej", "Maciej Taraszkiewicz", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1746_172:
    merge_or_add(naz, im, war, miej, funk, [w(172, 1746, f"Sympla 1746 ({kw})", "Sympla 1746")])

sympla_1746_173 = [
    ("Tokarczyk", "Wojciech", "Wojciech Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 10 gr"),
    ("Laganka", "Jan", "Jan Laganka", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Łapka", "Maciej", "Maciej Łapka", "Przedmieście Piasek", "przedmieszczanin", "1 zł 3 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "29 gr"),
    ("Czelej", "Maciej", "Maciej Czelej", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Czelej", "Wojciech", "Wojciech Czelej", "Przedmieście Piasek", "przedmieszczanin", "19 gr"),
    ("Nowaczek", "Mikołaj", "Mikołaj Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Tokarczykowa", "Pawłowa", "Pawłowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Walkowa", "Wdowa", "Walkowa wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Drąg", "Wojciech", "Wojciech Drąg", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "przedmieszczanin, młynarz", "1 zł"),
    ("Tokarczyk", "Antoni", "Antoni Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 13 gr"),
    ("Rępniak", "Błażej", "Błażej Rępniak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Tokarczykowa", "Kazimierzowa", "Kazimierzowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "20 gr"),
    ("Jajczyk", "Marcin", "Marcin Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Jajczyk", "Jędrzej", "Jędrzej Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Garczyński", "Jan", "Jan Garczyński", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Bartoszkówna", "Zofia", "Zofia Bartoszkówna", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Troyczak", "Józef", "Józef Troyczak", "Przedmieście Piasek", "przedmieszczanin", "24 gr"),
    ("Troyczak", "Wojciech", "Wojciech Troyczak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Czelej", "Jan", "Jan Czelej", "Przedmieście Piasek", "przedmieszczanin", "1 zł 25 gr"),
    ("Decykowa", "Wdowa", "Decykowa wdowa", "Przedmieście Zarzecze", "wdowa", "5 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Wiatrek", "Jan", "Jan Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Lachon", "Tomasz", "Tomasz Lachon", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Madejczyk", "Marcin", "Marcin Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Starobrat", "Wawrzyniec", "Wawrzyniec Starobrat", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Wardęga", "Łukasz", "Łukasz Wardęga", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Ćwieka", "Kazimierz", "Kazimierz Ćwieka", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Jardzykowa", "Wdowa", "Jardzykowa wdowa", "Przedmieście Zarzecze", "wdowa", "20 gr"),
    ("Rodzenkowa", "Wdowa", "Rodzenkowa wdowa", "Przedmieście Zarzecze", "wdowa", "15 gr"),
    ("Kilianek", "Stanisław", "Stanisław Kilianek", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 8 gr"),
    ("Piotrowczyk", "Maciej", "Maciej Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Politanski", "Jan", "Jan Politanski", "Przedmieście Zarzecze", "przedmieszczanin", "23 gr"),
    ("Kozak", "Sebastyan", "Sebastyan Kozak", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rymarczyk", "Jędrzej", "Jędrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Rymarczyk", "Marcin", "Marcin Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "9 gr"),
    ("Laska", "Józef", "Józef Laska", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rzadkowski", "Bartłomiej", "Bartłomiej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 4 gr"),
    ("Rzadkowski", "Jędrzej", "Jędrzej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Łysak", "Kazimierz", "Kazimierz Łysak", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Dubajowa", "Wdowa", "Dubajowa wdowa", "Przedmieście Zarzecze", "wdowa", "25 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Zarzecze", "przedmieszczanin", "22 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Biegaj", "Mikołaj", "Mikołaj Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 3 gr"),
    ("Troyczak", "Tomasz", "Tomasz Troyczak", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Biegaj", "Paweł", "Paweł Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 13 gr"),
    ("Wójcik", "Stanisław", "Stanisław Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Czelej", "Krzysztof", "Krzysztof Czelej", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 8 gr"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Kępa", "Wojciech", "Wojciech Kępa", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Koza", "Marcin", "Marcin Koza", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Kudrel", "Paweł", "Paweł Kudrel", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Młynarczyk", "Maciej", "Maciej Młynarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Piotrowczyk", "Stanisław", "Stanisław Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Michot", "Wojciech", "Wojciech Michot", "Góry i Podlesie", "przedmieszczanin", "18 gr"),
    ("Kępa", "Tomasz", "Tomasz Kępa", "Góry i Podlesie", "przedmieszczanin", "1 zł 18 gr"),
    ("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Góry i Podlesie", "przedmieszczanin", "1 zł 6 gr"),
    ("Rzadkowski", "Jakub", "Jakub Rzadkowski", "Góry i Podlesie", "przedmieszczanin", "5 gr"),
    ("Grzymek", "Krzysztof", "Krzysztof Grzymek", "Góry i Podlesie", "przedmieszczanin", "1 zł 2 gr"),
    ("Troyczak", "Antoni", "Antoni Troyczak", "Góry i Podlesie", "przedmieszczanin", "1 zł 10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1746_173:
    merge_or_add(naz, im, war, miej, funk, [w(173, 1746, f"Sympla 1746 ({kw})", "Sympla 1746")])

sympla_1746_174 = [
    ("Strażniczek", "Maciej", "Maciej Strażniczek", "Góry i Podlesie", "przedmieszczanin", "23 gr"),
    ("Ziętak", "Andrzej", "Andrzej Ziętak", "Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Bednarz", "Jan", "Jan Bednarz", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Latosiewicz", "Jakub", "Jakub Latosiewicz", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Kusakowa", "Wdowa", "Kusakowa wdowa", "Góry i Podlesie", "wdowa", "20 gr"),
    ("Wilczyński", "Antoni", "Antoni Wilczyński", "Góry i Podlesie", "przedmieszczanin", "1 zł 3 gr"),
    ("Łapka", "Józef", "Józef Łapka", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Zdyb", "Bartłomiej", "Bartłomiej Zdyb", "Góry i Podlesie", "przedmieszczanin", "8 gr"),
    ("Ćwieka", "Jan", "Jan Ćwieka", "Góry i Podlesie", "przedmieszczanin", "1 zł 18 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Furman", "Błażej", "Błażej Furman", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Kawka", "Mikołaj", "Mikołaj Kawka", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Szarotkińska", "Wdowa", "Szarotkińska wdowa", "Góry i Podlesie", "wdowa", "8 gr"),
    ("Bus", "Wojciech", "Wojciech Bus", "Góry i Podlesie", "przedmieszczanin", "1 zł 3 gr"),
    ("Koza", "Józef", "Józef Koza", "Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Ćwieka", "Marcin", "Marcin Ćwieka", "Góry i Podlesie", "przedmieszczanin", "1 zł 6 gr"),
    ("Rzeszowski", "Szymon", "Szymon Rzeszowski", "Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Zakoński", "Wojciech", "Wojciech Zakoński", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Bogucina", "Wdowa", "Bogucina wdowa", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Dąbrowski", "Michał", "Michał Dąbrowski", "Góry i Podlesie", "przedmieszczanin", "12 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1746_174:
    merge_or_add(naz, im, war, miej, funk, [w(174, 1746, f"Sympla 1746 ({kw})", "Sympla 1746")])

merge_or_add("Abrahamowicz", "Berko", "Berko Abrahamowicz", "Miasto Kraśnik (gmina żydowska)", "arendarz kraśnicki", [
    w(175, 1746, "dekret uniewinniający z zarzutu zaprószenia pożaru (24 X 1746)", "Dekret uniewinniający 24 X 1746"),
])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..175
vocab = set()
for p in gen_list:
    if p.get("nazwisko"):
        vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        vocab.add(p["imie"].strip())
    for v in (p.get("wariant_nazwiska") or "").split(","):
        v = v.strip()
        if v:
            vocab.add(v)
            vocab.add(v.rstrip("?"))

total_tokens = 0
missing = set()
for rec in main_data:
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            if part.startswith("Brak podmiotów"):
                continue
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in vocab
                and clean not in vocab
                and f"{clean}?" not in vocab
                and last_word not in vocab
            ):
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part7.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part7.json", "w", encoding="utf-8") as f:
    json.dump(gen_list, f, ensure_ascii=False, indent=2)

with open("/home/ubuntu/workspace/Gen/krasnik_j28_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp",
        "Nazwisko",
        "Imię",
        "Miejsce",
        "Funkcja społeczna / zawód",
        "Skany źródłowe",
        "Zakres lat",
        "Liczba wzmianek",
        "Warianty nazwiska",
    ])
    for p in gen_list:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j28_part7.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–7: {total_tokens}/{total_tokens} (100%).")
