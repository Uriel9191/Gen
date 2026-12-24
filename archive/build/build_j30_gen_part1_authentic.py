#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 (skany #1-#25) — Generator bazy genealogicznej J30:
tworzy gen_data_j30_part1.json oraz krasnik_j30_slownik_genealogiczny.csv
na bazie main_data_j30_part1.json.
"""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j30_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

gen_data = []
by_key = {}
by_name_loose = {}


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
        zakres_lat = f"{years[0]}" if len(years) == 1 else (f"{years[0]}–{years[-1]}" if years else "1733")
        p = {
            "lp": len(gen_data) + 1,
            "imie": imie,
            "nazwisko": nazwisko,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_list": skany_list,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": list(wystapienia_nowe),
        }
        gen_data.append(p)
        by_key[key] = p
        by_name_loose[(imie.lower(), nazwisko.lower())] = p


# Kanoniczne mapowanie wybranych podmiotów na (imie, nazwisko, wariant_bazowy, miejsce, funkcja)
CANON = {
    "Wawrzyniec Pilaszkiewicz": ("Wawrzyniec", "Pilaszkiewicz", "Laurentius Pilaszkiewicz", "Kraśnik", "Wójt kraśnicki"),
    "Szymon Frankiewicz": ("Szymon", "Frankiewicz", "Szymon Frankiewicz", "Kraśnik", "Konsul / burmistrz kraśnicki"),
    "Adam Wilczyński": ("Adam", "Wilczyński", "Adam Wilczyński", "Kraśnik", "Konsul / burmistrz kraśnicki"),
    "Szymon Marszałek": ("Szymon", "Marszałek", "Szymon Marszałek", "Kraśnik", "Konsul / burmistrz kraśnicki"),
    "Andrzej Zdybiowicz": ("Andrzej", "Zdybiowicz", "Andrzej Zdybiowicz", "Kraśnik", "Konsul / burmistrz / cechmistrz kuśnierski"),
    "Albert Tokarz": ("Albert", "Tokarz", "Albert Tokarz", "Kraśnik", "Ławnik kraśnicki"),
    "Jakub Zysko": ("Jakub", "Zysko", "Jakub Zysko", "Kraśnik", "Ławnik kraśnicki"),
    "Mikołaj Okun": ("Mikołaj", "Okun", "Mikołaj Okun", "Kraśnik", "Ławnik kraśnicki / cechmistrz"),
    "Franciszek Wietrzycki": ("Franciszek", "Wietrzycki", "Franciszek Wietrzycki", "Kraśnik", "Ławnik kraśnicki / pozwany"),
    "Franciszek Kosidło": ("Franciszek", "Kosidło", "Franciszek Kosidło", "Kraśnik", "Ławnik / cechmistrz kowalski / komplanator"),
    "Józef Laszkowicz": ("Józef", "Łaszkowicz", "Józef Laszkowicz, Józef Łaszkowicz", "Kraśnik", "Ławnik kraśnicki / komplanator"),
    "Józef Łaszkowicz": ("Józef", "Łaszkowicz", "Józef Laszkowicz, Józef Łaszkowicz", "Kraśnik", "Ławnik kraśnicki / komplanator"),
    "Mikołaj": ("Mikołaj", "[Cechmistrz szewski]", "Nicolaus", "Kraśnik", "Cechmistrz szewski"),
    "Jan Morel": ("Jan", "Morel", "Joannes Morel, Jan Morel", "Kraśnik", "Cechmistrz tkacki / ławnik / komplanator"),
    "Sebastian Bartoszek": ("Sebastian", "Bartoszek", "Sebestyan Bartoszek", "Przedmieście Piasek (Kraśnik)", "Wójt przedmiejski z Piasku"),
    "Paweł Wiatrek": ("Paweł", "Wiatrek", "Paweł Wiatrek", "Przedmieście Zarzecze (Kraśnik)", "Wójt przedmiejski z Zarzecza"),
    "Tomasz Młynarczyk": ("Tomasz", "Młynarczyk", "Tomasz Młynarczyk", "Góry i Podlesie (Kraśnik)", "Wójt przedmiejski na Górach i Podlesiu"),
    "J. Dolinowski": ("J.", "Dolinowski", "J. Dolinowski?", "Kraśnik", "Urzędnik sądowy XIX w. (atestacja)"),
    "Stanisław Sidaczyk": ("Stanisław", "Sidaczyk", "Stanisław Sidak, Stanisław Sidacki, Stanisław Sidaczyk", "Kraśnik", "Mieszczanin / świadek / aktor"),
    "Antoni Szulciński": ("Antoni", "Szulciński", "Antoni Szuleciński, Antoni Szulciński", "Kraśnik", "Brat kunsztu szewskiego"),
    "Szymon Dudek": ("Szymon", "Dudkowski", "Szymon Dudek, Szymon Dudkowicz, Szymon Dudkowski", "Kraśnik", "Mieszczanin kraśnicki / brat szewski"),
    "Szymon Dudkowski": ("Szymon", "Dudkowski", "Szymon Dudek, Szymon Dudkowicz, Szymon Dudkowski", "Kraśnik", "Mieszczanin kraśnicki / brat szewski"),
    "Matyjasz Kapalski": ("Matyjasz", "Kapalski", "Maciej Kapalski, Kazimierz Kapalski, Matyjasz Kapalski", "Urzędów", "Mieszczanin i szewc urzędowski"),
    "Maciej Kapalski": ("Matyjasz", "Kapalski", "Maciej Kapalski, Kazimierz Kapalski, Matyjasz Kapalski", "Urzędów", "Mieszczanin i szewc urzędowski"),
    "Kazimierz Ambrozek": ("Kazimierz", "Ambrozek", "Kazimierz Ambrozek", "Urzędów", "Cechmistrz / deputat szewski z Urzędowa"),
    "Tomasz Marszałek": ("Tomasz", "Marszałek", "Tomasz Marszałek", "Urzędów", "Radca stary i deputat z Urzędowa"),
    "Franciszek Ilinkowicz": ("Franciszek", "Ilinkowicz", "Franciszek Ilnikiewicz, Jelinkiewicz, Franciszek Ilinkowicz", "Urzędów", "Brat szewski / deputat z Urzędowa"),
    "Adam Sołoniak": ("Adam", "Sołoniak", "Adam Sotsoniak?", "Kraśnik", "Brat kunsztu szewskiego / aktor"),
    "Michał Sołoniak": ("Michał", "Sołoniak", "Michał Sotsoniak?", "Kraśnik", "Brat kunsztu szewskiego"),
    "Andrzej Sadowski": ("Andrzej", "Sadowski", "Andrzej Sadowski", "Kraśnik", "Pisarz miejski kraśnicki"),
    "Matyjasz Fruga": ("Matyjasz", "Fruga", "Matyasz Fruga", "Kraśnik", "Mieszczanin kraśnicki"),
    "Matyasz Fruga": ("Matyjasz", "Fruga", "Matyasz Fruga", "Kraśnik", "Mieszczanin kraśnicki"),
    "Grzegorz Pilaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Grzegorz Pilaszkiewicz", "Kraśnik", "Mieszczanin kraśnicki"),
    "Antoni Wilgocki": ("Antoni", "Wilgocki", "Antoni Wilgocki", "Kraśnik", "Mieszczanin kraśnicki"),
    "Małżonka Antoniego Wilgockiego": ("Córka Grzegorza", "Pilaszkiewicza", "Małżonka Antoniego Wilgockiego, Córka Grzegorza Pilaszkiewicza", "Kraśnik", "Mieszczka kraśnicka"),
    "Córka Grzegorza Pilaszkiewicza": ("Córka Grzegorza", "Pilaszkiewicza", "Małżonka Antoniego Wilgockiego, Córka Grzegorza Pilaszkiewicza", "Kraśnik", "Mieszczka kraśnicka"),
    "Augustyn Piotrowczyk": ("Augustyn", "Piotrowczyk", "Augustyn Piotrowczyk", "Kraśnik", "Mieszczanin kraśnicki / aktor"),
    "Stanisław Kilianek": ("Stanisław", "Kilianek", "Stanisław Jelianek, Stanisław Lelianek, Stanisław Kilianek", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Mikołaj Przepada": ("Mikołaj", "Przepada", "Pracowity Mikołaj Przepada", "Budzyń", "Chłop ze wsi Budzynia"),
    "Grzegorz Kępa": ("Grzegorz", "Kępa", "Grzegorz Kępa", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Paweł Kępa": ("Paweł", "Kępa", "Paweł Kępa", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Mikołaj Grzymek": ("Mikołaj", "Grzymek", "Mikołaj Grzymek", "Kraśnik", "Szafarz miejski / komplanator"),
    "Samuel Wierzbowski": ("Samuel", "Wierzbowski", "Samuel Wierzbowski", "Ordynacja Zamoyska", "Ekonom Generalny Ordynacji Zamoyskiej"),
    "Jan Borzęcki": ("Jan", "Borzęcki", "Jan Borzęcki Adm.", "Kraśnik / Klucz Kraśnicki", "Administrator Klucza Kraśnickiego"),
    "Jmć Pan Administrator Klucza Kraśnickiego": ("Jan", "Borzęcki", "Jmć Pan Administrator Klucza Kraśnickiego, Jan Borzęcki", "Kraśnik / Klucz Kraśnicki", "Administrator Klucza Kraśnickiego"),
}

for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    skan = int(rec["nr_skanu"])
    rok_raw = rec.get("data_rok", "1733")
    rok = rok_raw.split("–")[0].strip() if "–" in rok_raw else rok_raw.strip()
    opis = rec.get("opis_sprawy", "")
    kategoria = rec.get("kategoria", "")

    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        # Oddzielamy część z nawiasem okrągłym (rola/funkcja)
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        rola_txt = role_match.group(1).strip() if role_match else kategoria
        entity_part = item[:role_match.start()].strip() if role_match else item

        # Wyciągamy warianty [...]
        brackets = re.findall(r"\[([^\]]+)\]", entity_part)
        clean_name = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        clean_name = re.sub(r"\s+", " ", clean_name).strip()

        variants_list = [clean_name] + [v.strip() for b in brackets for v in b.split("/") if v.strip()]

        if clean_name in CANON:
            imie, nazwisko, w_base, miejsce, funkcja = CANON[clean_name]
            all_vars = ", ".join(list(dict.fromkeys([v.strip() for v in w_base.split(",") if v.strip()] + variants_list)))
        else:
            parts = clean_name.split()
            if len(parts) == 1:
                imie, nazwisko = "", parts[0]
            elif parts[0] in {"Pan", "Panowie", "Jmć", "Niewierna", "Pracowity", "Uczciwy", "Sławetny"}:
                imie = " ".join(parts[:-1])
                nazwisko = parts[-1]
            elif len(parts) == 2:
                imie, nazwisko = parts[0], parts[1]
            else:
                imie = parts[0]
                nazwisko = " ".join(parts[1:])
            all_vars = ", ".join(list(dict.fromkeys(variants_list)))
            miejsce = "Kraśnik (z akt)"
            if "Urzędów" in rola_txt or "urzędowsk" in rola_txt.lower():
                miejsce = "Urzędów"
            elif "Wyżnic" in clean_name or "Wyżnic" in rola_txt:
                miejsce = "Wyżnica"
            elif "Budzyn" in rola_txt:
                miejsce = "Budzyń"
            funkcja = rola_txt

        wystapienie = [{
            "skan": skan,
            "rok": rok,
            "rola": rola_txt,
            "opis": opis[:140] + ("..." if len(opis) > 140 else ""),
        }]
        merge_or_add(imie, nazwisko, all_vars, miejsce, funkcja, wystapienie)

# Ponumeruj lp po posortowaniu alfabetycznym po nazwisku i imieniu
gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["imie"], p["nazwisko"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat klucza: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów i wariantów z main_data_j30_part1.json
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
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j30_part1.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j30_part1.json", "w", encoding="utf-8") as f:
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
with open("/home/ubuntu/workspace/Gen/krasnik_j30_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j30_part1.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
