import csv
import json

with open("main_data_j25_part2.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j25_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 50, f"Oczekiwano 50 skanów, jest {len(main_data)}"

# 1. Brak duplikatów (imie, nazwisko) w genData i 0 pustych ról
keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w genData!"
empty_roles = [
    (p["imie"], p["nazwisko"], w_item)
    for p in gen_data
    for w_item in p["wystapienia"]
    if not w_item.get("rola", "").strip()
]
assert not empty_roles, f"Wykryto puste role: {empty_roles}"

# 2. Wszystkie warianty nazwisk z nawiasów [...] z Partii 2 J25 muszą być wyszukiwalne w genData
tokens_to_test = [
    "Wilobek", "Badziak", "Bebik", "Tuszków", "Piotrowczyk",
    "Kotul", "Skarbnik", "Gnycki", "Kujak", "Wojcik",
    "Taraszczek", "Świt", "Pisanka", "Babrawczyk", "Łękowski",
    "Półchłopkowski", "Bakałarzewski", "Łazuk", "Bęc", "Kruszyński",
    "Jędrzejowska", "Koszykowski", "Miednicki", "Pecławski", "Krakowa",
    "Sobek", "Rutkowa", "Derakowa", "Szczepański", "Łyżwik",
    "Biskupski", "Saszko", "Buteżyna", "Orzeszowski", "Kłopocik",
    "Łabęcki", "Małyszewicz", "Bałaczyńska", "Pikut", "Wojak",
    "Kuma", "Gorczyk", "Dubaczyk", "Sówka", "Małysz",
    "Paczka", "Taraszkowa", "Krysiak", "Nichnowski"
]

def search_hit(tok):
    q = tok.lower()
    for d in gen_data:
        hay = f"{d['nazwisko']} {d['imie']} {d.get('wariant_nazwiska', '')} {d.get('miejsce', '')} {d.get('funkcja', '')}".lower()
        if q in hay:
            return True
    return False

missing = [t for t in tokens_to_test if not search_hit(t)]
assert not missing, f"Brak trafień dla wariantów: {missing}"

# 3. Sprawdzenie pliku CSV (UTF-8-SIG, ';', 9 kolumn)
with open("krasnik_j25_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f, delimiter=";"))

assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
assert len(rows[0]) == 9, f"Oczekiwano 9 kolumn CSV, jest {len(rows[0])}"

print(f"TEST ONOMASTYKI J25 PARTIA 2: PASS (50 skanów, {len(gen_data)} unikalnych profili, 0 pustych ról, {len(rows)} wierszy CSV).")
