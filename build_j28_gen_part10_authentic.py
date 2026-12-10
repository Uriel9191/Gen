#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part10.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#237 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part10.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part9.json", "r", encoding="utf-8") as f:
    part9_gen = json.load(f)

profiles = {}
order = []

for rec in part9_gen:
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


# --- Elekcja i dekrety 9 V 1757 (#228-#231) ---
merge_or_add("Mazurkiewicz", "Antoni", "Antoni Mazakiewicz?, Antoni Mazurkiewicz", "Góry i Podlesie", "egzaktor miejski, szafarz", [
    w(228, 1757, "obrany egzaktorem miejskim (9 V 1757)", "Elekcja Magistratu 9 V 1757"),
    w(233, 1757, "Sympla 1757 (Szafarz)", "Sympla 1757"),
])
merge_or_add("Stachowicz", "Michał", "Michał Stachowicz", "Miasto Kraśnik", "mieszczanin, poszkodowany", [
    w(229, 1757, "sprawa przeciw burmistrzowi S. Bryśkiewiczowi", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Rekas", "Tomasz", "Tomasz Rekas", "Miasto Kraśnik", "winiarz, poszkodowany", [
    w(229, 1757, "sprawa o pobicie przeciw burmistrzowi S. Bryśkiewiczowi", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Dudek", "Antoni", "Antoni Dudek", "Miasto Kraśnik", "mieszczanin", [
    w(229, 1757, "potwierdzenie gruntu na mocy 30-letniej preskrypcji", "Dekrety szczegółowe 9 V 1757"),
    w(234, 1757, "Sympla 1757 (5 gr)", "Sympla 1757"),
])
merge_or_add("Rycerz", "Grzegorz", "Grzegorz Rycerz", "Miasto Kraśnik", "mieszczanin", [
    w(229, 1757, "oddalenie pretensji o konia posłanego do Warszawy", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Wojciechowski", "Jakub", "Jakub Wojciechowski, Jakub Wojciechowski (ślusarz)", "Miasto Kraśnik", "ślusarz", [
    w(229, 1757, "spór o ogród i płot", "Dekrety szczegółowe 9 V 1757"),
    w(230, 1757, "sprawa przeciw cieśli Szymonowi Bieleckiemu", "Dekrety szczegółowe 9 V 1757"),
    w(234, 1757, "Sympla 1757 (6 gr)", "Sympla 1757"),
])
merge_or_add("Bielecki", "Szymon", "Szymon Bielecki", "Miasto Kraśnik", "cieśla", [
    w(230, 1757, "skazany na 1/3 kosztów w sporze z J. Wojciechowskim", "Dekrety szczegółowe 9 V 1757"),
    w(234, 1757, "Sympla 1757 (3 gr)", "Sympla 1757"),
])
merge_or_add("Dura", "Jan", "Jan Dura", "Kraśnik (przedmieście)", "parobek Szubartowskiego", [
    w(230, 1757, "oddalenie pretensji o grunt przeciw Antoniemu Pankowi", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Panek", "Antoni", "Antoni Panek", "Przedmieście Zarzecze", "przedmieszczanin", [
    w(230, 1757, "potwierdzenie własności gruntu w sporze z J. Durą", "Dekrety szczegółowe 9 V 1757"),
    w(233, 1757, "Sympla 1757 (21 gr)", "Sympla 1757"),
])
merge_or_add("Leyzorowicz", "Nautyl", "Nautyl Leyzorowicz", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(230, 1757, "nakaz spłaty długu 24 zł z prowizją", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Icko", "(wierzyciel)", "Icko", "Miasto Kraśnik (gmina żydowska)", "wierzyciel", [
    w(230, 1757, "nakaz spłaty długu 18 zł", "Dekrety szczegółowe 9 V 1757"),
])
merge_or_add("Wróbel", "Jakub", "Jakub Wróbel", "Miasto Kraśnik", "mieszczanin", [
    w(230, 1757, "sprawa przeciw burmistrzowi S. Bryśkiewiczowi", "Dekrety szczegółowe 9 V 1757"),
    w(234, 1757, "Sympla 1757 (12 gr)", "Sympla 1757"),
])

# --- Sympla 1757 (#232-#234) ---
sympla_1757_232 = [
    ("Tkaczykowa", "Wdowa", "Tkaczykowa wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Antonik", "Szymon", "Szymon Antonik", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Grządka", "Wojciechowa", "Wojciechowa Grządka", "Przedmieście Piasek", "mieszkanka", "5 gr"),
    ("Łapczyna", "Wdowa", "Łapczyna wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Pełka", "Franciszek", "Franciszek Pełka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Jacniak", "Jakub", "Jakub Jacniak", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Wiatrek", "Wojciech", "Wojciech Wiatrek", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Wiatrkówna", "Maryanna", "Maryanna Wiatrkówna", "Przedmieście Piasek", "mieszkanka", "9 gr"),
    ("Pałka", "Wojciech", "Wojciech Pałka", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Pałka", "Łukasz", "Łukasz Pałka", "Przedmieście Piasek", "przedmieszczanin", "23 gr"),
    ("Młynarka", "Stara", "Młynarka Stara", "Przedmieście Piasek", "mieszkanka", "5 gr"),
    ("Tokarczyk", "Jan", "Jan Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Koszatka", "Wojciech", "Wojciech Koszatka", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Jasiowicz", "Jakub", "Jakub Jasiowicz", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Czelej", "Kazimierz", "Kazimierz Czelej", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Laganka", "Jan", "Jan Laganka, Jan Lagana", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Łysakowa", "Wdowa", "Wdowa Łysakowa, Łysakowa wdowa", "Przedmieście Zarzecze", "wdowa", "18 gr"),
    ("Rachoń", "Maciej", "Maciej Rachoń", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1757_232:
    merge_or_add(naz, im, war, miej, funk, [w(232, 1757, f"Sympla 1757 ({kw})", "Sympla 1757")])

sympla_1757_233 = [
    ("Rymarz", "Łukasz", "Łukasz Rymarz", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Rymarz", "Jędrzej", "Jędrzej Rymarz", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Rymarz", "Marcin", "Marcin Rymarz", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Kołtonowa", "Wdowa", "Kołtonowa wdowa", "Przedmieście Zarzecze", "wdowa", "23 gr"),
    ("Olichowska", "Wdowa", "Olichowska wdowa", "Przedmieście Zarzecze", "wdowa", "18 gr"),
    ("Dubay", "Józef", "Józef Dubay", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Dubay", "Sebastyan", "Sebastyan Dubay", "Przedmieście Zarzecze", "przedmieszczanin", "9 gr"),
    ("Rymarz", "Maciej", "Maciej Rymarz", "Przedmieście Zarzecze", "przedmieszczanin", "23 gr"),
    ("Janczorek", "Jędrzej", "Jędrzej Janczorek", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Kuśmierczyk", "Maciej", "Maciej Kuśmierczyk", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Michot", "Walenty", "Walenty Michot", "Góry i Podlesie", "przedmieszczanin", "18 gr"),
    ("Kawka", "Wojciech", "Wojciech Kawka", "Góry i Podlesie", "przedmieszczanin", "9 gr"),
    ("Gąska", "Wojciech", "Wojciech Gąska", "Góry i Podlesie", "przedmieszczanin", "9 gr"),
    ("Kawka", "Maciej", "Maciej Kawka", "Góry i Podlesie", "przedmieszczanin", "28 gr"),
    ("Gołębiowski", "Piotr", "Piotr Gołębiowski", "Góry i Podlesie", "przedmieszczanin", "5 gr"),
    ("Tokarz", "Wawrzyniec", "Wawrzyniec Tokarz", "Góry i Podlesie", "przedmieszczanin", "18 gr"),
    ("Wardężonka", "(brak imienia)", "Wardężonka", "Góry i Podlesie", "mieszkanka", "8 gr"),
    ("Wilczek", "Józef", "Józef Wilczek", "Góry i Podlesie", "przedmieszczanin", "4 gr"),
    ("Skalina", "Wdowa", "Skalina wdowa", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Maluśkiewicz", "Michał", "Michał Maluśkiewicz?", "Miasto Kraśnik", "mieszczanin", "23 gr"),
    ("Budalski", "Antoni", "Antoni Budalski", "Miasto Kraśnik", "mieszczanin", "3 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1757_233:
    merge_or_add(naz, im, war, miej, funk, [w(233, 1757, f"Sympla 1757 ({kw})", "Sympla 1757")])

sympla_1757_234 = [
    ("Połokowiczowa", "Jędrzejowa", "Jędrzejowa Połokowiczowa", "Miasto Kraśnik", "mieszkanka", "3 gr"),
    ("Zdybik", "Sobek", "Sobek Zdybik", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Zdybicki", "Jan", "Jan Zdybicki", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Zdyb", "Grzegorz", "Grzegorz Zdyb", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Lantowski", "Antoni", "Antoni Lantowski", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Raiowski", "Szymon", "Szymon Raiowski", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Pilaszkiewicz", "Stanisław", "Stanisław Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Grzymek", "Jakub", "Jakub Grzymek", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Szubrowski", "Franciszek", "Franciszek Szubrowski", "Miasto Kraśnik", "mieszczanin", "2 gr"),
    ("Słomkowska", "Wdowa", "Wdowa Słomkowska", "Miasto Kraśnik", "wdowa", "1 zł 10 gr"),
    ("Kusak", "Krzysztof", "Krzysztof Kusak", "Miasto Kraśnik", "mieszczanin", "26 gr"),
    ("Łapa", "Maciej", "Maciej Łapa", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Rachoń", "Walenty", "Walenty Rachoń", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Tokarzowa", "Adamowa", "Adamowa Tokarzowa", "Miasto Kraśnik", "mieszkanka", "3 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Miasto Kraśnik", "mieszczanin", "7 gr"),
    ("Kędziora", "Jędrzej", "Jędrzej Kędziora", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Budalski", "Alexander", "Alexander Budalski", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Kołecki", "Jan", "Jan Kołecki", "Miasto Kraśnik", "mieszczanin", "16 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1757_234:
    merge_or_add(naz, im, war, miej, funk, [w(234, 1757, f"Sympla 1757 ({kw})", "Sympla 1757")])

# --- Kwity wyderkafu 1763–1769 (#235) i Nota lustracyjna 1827 (#236) ---
merge_or_add("Kraśnicki", "Konwent", "Konwent Kraśnicki, Konwent Kraśnicki Kanoników Regularnych", "Kościół i Konwent w Kraśniku", "instytucja kościelna", [
    w(235, 1763, "odbiorca corocznego wyderkafu 71 zł 25 gr 1 szel. (1763–1769)", "Kwity wyderkafu kościelnego 1763–1769"),
])
merge_or_add("Skrzyszewski", "Bernard (Xiądz)", "Bernard Skrzyszewski (Proboszcz Kraśnicki)", "Kościół parafialny w Kraśniku", "proboszcz kraśnicki, kanonik regularny", [
    w(235, 1766, "kwit wyderkafu 71 zł 25 gr 1 szel. (11 I 1766)", "Kwity wyderkafu kościelnego 1763–1769"),
    w(235, 1768, "kwit wyderkafu 71 zł 25 gr 1 szel. (15 I 1768)", "Kwity wyderkafu kościelnego 1763–1769"),
])
merge_or_add("Konopacki", "(Pisarz Sądu)", "Konopacki (Pisarz Sądu)", "Kraśnik (Sąd)", "pisarz sądu", [
    w(235, 1769, "dopisek na dole karty wyderkafowej", "Kwity wyderkafu kościelnego 1763–1769"),
])
merge_or_add("Doliński", "(Sąd Pokoju)", "Doliński (Sąd Pokoju Powiatu Kraśnickiego)", "Kraśnik (Sąd Pokoju)", "urzędnik Sądu Pokoju (1827)", [
    w(236, 1827, "podpis pod notą lustracyjną z 14 VII 1827 r.", "Nota lustracyjna 1827"),
])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..237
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part10.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part10.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part10.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–10: {total_tokens}/{total_tokens} (100%).")
