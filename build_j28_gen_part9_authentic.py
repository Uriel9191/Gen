#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part9.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#225 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part9.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part8.json", "r", encoding="utf-8") as f:
    part8_gen = json.load(f)

profiles = {}
order = []

for rec in part8_gen:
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


# --- Dokończenie Sympli 1750 (#201) ---
sympla_1750_201 = [
    ("Czelej", "Krzysztof", "Krzysztof Czelej", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Zdyb", "Bartek", "Bartek Zdyb", "Góry i Podlesie", "przedmieszczanin", "8 gr"),
    ("Wolak", "Grzegorz", "Grzegorz Wolak", "Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Zdyb", "Antek", "Antek Zdyb", "Góry i Podlesie", "przedmieszczanin", "5 gr"),
    ("Krzywiński", "P.", "P. Krzywiński, Krzywiński", "Góry i Podlesie", "przedmieszczanin, pisarz miejski", "12 gr"),
    ("Miejski", "Młynarz", "Młynarz Miejski", "Góry i Podlesie", "młynarz miejski", "10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1750_201:
    merge_or_add(naz, im, war, miej, funk, [w(201, 1750, f"Sympla 1750 ({kw})", "Sympla 1750")])

# --- Komisje 1752–1757 (#202-#207, #212-#217, #221-#225) ---
merge_or_add("Prowentowy", "Pisarz", "Pisarz Prowentowy", "Ordynacja Zamojska", "pisarz prowentowy", [
    w(204, 1752, "rewizja (7 zł 6 gr)", "Rachunki skarbowe 1750–1752"),
])
merge_or_add("Jasperski", "Im Pan", "Jasperski, Gasponki, Gasperski", "Kraśnik (okolice)", "wierzyciel", [
    w(205, 1752, "spłata dawnego długu (126 zł 20 gr)", "Elekcja Magistratu 22 III 1752"),
    w(215, 1753, "spłata dawnego długu (79 zł)", "Rachunki skarbowe 1752–1753"),
])
merge_or_add("Beruś", "(wierzyciel)", "Beruś", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(205, 1752, "spłata dawnego długu (130 zł 7 gr)", "Elekcja Magistratu 22 III 1752"),
])
merge_or_add("Szmul", "(wierzyciel)", "Szmul", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(205, 1752, "spłata dawnego długu (2 zł)", "Elekcja Magistratu 22 III 1752"),
])
merge_or_add("Krzeszowski", "Łukasz", "Łukasz Krzeszowski", "Miasto Kraśnik", "radziecki, burmistrz, mieszczanin", [
    w(205, 1752, "obrany radzieckim (22 III 1752)", "Elekcja Magistratu 22 III 1752"),
    w(208, 1752, "Sympla 1752 (10 gr)", "Sympla 1752"),
    w(213, 1753, "rezydencja: 6 sympel (559 zł 6 gr)", "Rachunki skarbowe 1752–1753"),
    w(216, 1753, "obrany burmistrzem (1 IX 1753)", "Elekcja Magistratu 1 IX 1753"),
    w(218, 1753, "Sympla 1753 (-)", "Sympla 1753"),
    w(223, 1757, "uchwały symplowe 1753–1754", "Komisja elekcyjna 9 V 1757"),
])
merge_or_add("Krzywiński", "Michał", "Michał Krzywiński, P. Krzywiński", "Miasto Kraśnik", "deputat na Trybunał, pisarz miejski", [
    w(205, 1752, "obrany deputatem na Trybunał Zamoyski (22 III 1752)", "Elekcja Magistratu 22 III 1752"),
    w(223, 1757, "korekta dawnych rachunków z lat 1753–1755", "Komisja elekcyjna 9 V 1757"),
])
merge_or_add("Bryśkiewicz", "Stanisław", "Stanisław Bryśkiewicz", "Miasto Kraśnik", "pisarz miejski", [
    w(205, 1752, "obrany pisarzem miejskim (22 III 1752)", "Elekcja Magistratu 22 III 1752"),
    w(220, 1753, "Sympla 1753 (10 gr)", "Sympla 1753"),
    w(223, 1757, "złożenie skorygowanych regestrów 1753–1757", "Komisja elekcyjna 9 V 1757"),
])
merge_or_add("Laskowski", "JP", "Laskowski", "Ordynacja Zamojska", "wysłannik", [
    w(215, 1753, "przekazanie punktów ordynacji (1 zł 16 gr)", "Rachunki skarbowe 1752–1753"),
])
merge_or_add("Miejski", "Pisarz", "Pisarz Miejski", "Miasto Kraśnik", "pisarz miejski", [
    w(215, 1753, "pensja i melioracja (36 zł)", "Rachunki skarbowe 1752–1753"),
])
merge_or_add("Morelowski", "Marcin", "Marcin Morelowski", "Miasto Kraśnik", "deputat na Trybunał", [
    w(216, 1753, "obrany deputatem (1 IX 1753)", "Elekcja Magistratu 1 IX 1753"),
])
merge_or_add("Jodłowski", "Marcin", "Marcin Jodłowski", "Miasto Kraśnik", "pisarz miejski (urodzony)", [
    w(216, 1753, "obrany pisarzem miejskim (1 IX 1753)", "Elekcja Magistratu 1 IX 1753"),
    w(217, 1753, "nakaz czytania Saxona 2 razy w tygodniu", "Ordynacja i podpis 1 IX 1753"),
])
merge_or_add("Bartłomiej", "(pisarz Trybunału)", "Bartłomiej (pisarz Trybunału)", "Zamość", "pisarz Trybunału", [
    w(224, 1757, "pensja trybunalska (40 zł)", "Rachunki skarbowe 1753–1757"),
])
merge_or_add("Jardzykówna", "(więźniarka)", "Jardzykówna", "Miasto Kraśnik", "więźniarka", [
    w(225, 1757, "utrzymanie w więzieniu (21 zł 27 gr)", "Rachunki skarbowe 1753–1757"),
])
merge_or_add("Szafarz", "(miejski)", "Szafarz", "Miasto Kraśnik", "szafarz miejski", [
    w(225, 1757, "melioracja zasług po 24 zł (96 zł)", "Rachunki skarbowe 1753–1757"),
])

# --- Sympla 1752 (#208-#211) ---
sympla_1752_208 = [
    ("Firzerowa", "Janowa", "Janowa Firzerowa", "Miasto Kraśnik", "mieszkanka", "3 gr"),
    ("Morelowa", "Janowa", "Janowa Morelowa", "Miasto Kraśnik", "mieszkanka", "3 gr"),
    ("Bryczkowa", "Maciejowa", "Maciejowa Bryczkowa", "Miasto Kraśnik", "mieszkanka", "10 gr"),
    ("Zandel", "Adam", "Adam Zandel", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Puczyńska", "Wdowa", "Wdowa Puczyńska", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Rachoniowa", "Wdowa", "Wdowa Rachoniowa", "Miasto Kraśnik", "wdowa", "8 gr"),
    ("Bogucina", "Andrzejowa", "Andrzejowa Bogucina", "Miasto Kraśnik", "mieszkanka", "6 gr"),
    ("Kępa", "Maciej", "Maciej Kępa", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński, Antoni Suliczyński", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Szubattowski", "Jan", "Jan Szubattowski, Jan Szubartowski", "Góry i Podlesie", "przedmieszczanin", "5 gr"),
    ("Kępa", "Andrzej", "Andrzej Kępa", "Miasto Kraśnik", "mieszczanin", "3 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1752_208:
    merge_or_add(naz, im, war, miej, funk, [w(208, 1752, f"Sympla 1752 ({kw})", "Sympla 1752")])

sympla_1752_209 = [
    ("Piotrowczyk", "Andrzej", "Andrzej Piotrowczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 10 gr"),
    ("Tokarz", "Wojciech", "Wojciech Tokarz", "Przedmieście Piasek", "przedmieszczanin", "29 gr"),
    ("Jaczniak", "Jakub", "Jakub Jaczniak", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Tokarzowa", "Pawłowa", "Pawłowa Tokarzowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Bielecki", "Jakub", "Jakub Bielecki", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Karabacz", "Joachim", "Joachim Karabacz", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Tokarz", "Antoni", "Antoni Tokarz", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Tokarz", "Piotr", "Piotr Tokarz", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Tokarzowa", "Kazimierzowa", "Kazimierzowa Tokarzowa", "Przedmieście Piasek", "mieszkanka", "20 gr"),
    ("Kosatka", "Wojciech", "Wojciech Kosatka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Pełka", "Wojciech", "Wojciech Pełka", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Decyk", "Maciej", "Maciej Decyk", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Kilianek", "Bartosz", "Bartosz Kilianek", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Rachoniowa", "Tomaszowa", "Tomaszowa Rachoniowa", "Przedmieście Zarzecze", "mieszkanka", "15 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1752_209:
    merge_or_add(naz, im, war, miej, funk, [w(209, 1752, f"Sympla 1752 ({kw})", "Sympla 1752")])

sympla_1752_210 = [
    ("Rodzenek", "Stanisław", "Stanisław Rodzenek", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Dubajowa", "Wdowa", "Wdowa Dubajowa", "Przedmieście Zarzecze", "wdowa", "20 gr"),
    ("Biegajowa", "Wdowa", "Wdowa Biegajowa", "Przedmieście Zarzecze", "wdowa", "25 gr"),
    ("Orzust", "Jan", "Jan Orzust", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Michotowa", "Wdowa", "Wdowa Michotowa", "Góry i Podlesie", "wdowa", "15 gr"),
    ("Rzionek", "Szymon", "Szymon Rzionek", "Góry i Podlesie", "przedmieszczanin", "16 gr"),
    ("Kępina", "Tomaszowa", "Tomaszowa Kępina", "Góry i Podlesie", "mieszkanka", "1 zł 18 gr"),
    ("Strażnik", "Matyasz", "Matyasz Strażnik", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Tokarz", "Antoni", "Antoni Tokarz (Burmistrz), Antoni Tokarz", "Góry i Podlesie", "burmistrz, przedmieszczanin", "-"),
    ("Szubattowski", "Antoni", "Antoni Szubattowski", "Góry i Podlesie", "przedmieszczanin", "18 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1752_210:
    merge_or_add(naz, im, war, miej, funk, [w(210, 1752, f"Sympla 1752 ({kw})", "Sympla 1752")])

sympla_1752_211 = [
    ("Ćwieka", "Maciej", "Maciej Ćwieka", "Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Krzeszowski", "Szymon", "Szymon Krzeszowski", "Góry i Podlesie", "przedmieszczanin", "26 gr"),
    ("Ćwiekowa", "Marcinowa", "Marcinowa Ćwiekowa", "Góry i Podlesie", "mieszkanka", "13 gr"),
    ("Zdybik", "Antoni", "Antoni Zdybik", "Góry i Podlesie", "przedmieszczanin", "1 zł 5 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1752_211:
    merge_or_add(naz, im, war, miej, funk, [w(211, 1752, f"Sympla 1752 ({kw})", "Sympla 1752")])

# --- Sympla 1753 (#218-#220) ---
sympla_1753_218 = [
    ("Matuszkowicz", "Michał", "Michał Matuszkowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kawęcki", "Antoni", "Antoni Kawęcki", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Jardzykowa", "Andrzejowa", "Andrzejowa Jardzykowa", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Walaszczyński", "Maciej", "Maciej Walaszczyński", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Kołton", "Antoni", "Antoni Kołton", "Miasto Kraśnik", "mieszczanin", "6 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1753_218:
    merge_or_add(naz, im, war, miej, funk, [w(218, 1753, f"Sympla 1753 ({kw})", "Sympla 1753")])

sympla_1753_220 = [
    ("Łysakowa", "Wdowa", "Wdowa Łysakowa", "Przedmieście Zarzecze", "wdowa", "15 gr"),
    ("Wójcik", "Stach", "Stach Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Biegaj", "Wawrzyniec", "Wawrzyniec Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Świetlicka", "Wdowa", "Świetlicka wdowa", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Bogucina", "Wdowa", "Bogucina wdowa", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Bieniakowski", "Wojciech", "Wojciech Bieniakowski", "Góry i Podlesie", "przedmieszczanin", "6 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1753_220:
    merge_or_add(naz, im, war, miej, funk, [w(220, 1753, f"Sympla 1753 ({kw})", "Sympla 1753")])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..225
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part9.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part9.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part9.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–9: {total_tokens}/{total_tokens} (100%).")
