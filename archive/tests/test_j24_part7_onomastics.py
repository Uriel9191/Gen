import csv
import json

with open("main_data_j24_part7.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j24_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 175, f"Oczekiwano 175 skanów, jest {len(main_data)}"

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

# 2. Wszystkie warianty z nawiasów [...] z Partii 7 J24 muszą być wyszukiwalne w genData
tokens_to_test = [
    "Puławski", "Bajalski", "Elia", "Łyka", "Anczarek",
    "Janówek", "Kuśmierczyk", "Jardzikowa", "Jardak", "Zdyb",
    "Wierzbicki", "Suchanski", "Łazarczyk", "Stacho", "Kurek",
    "Łatko", "Łacina", "Łatkowa", "Biegayczyk", "Franko",
    "Flinder", "Smircius", "Fruga", "Jajczyk", "Zaleski",
    "Wuycik", "Rychta", "Krasnowski", "Srajowski", "Ruś",
    "Paszkowski"
]

def search_hit(tok):
    q = tok.lower()
    for d in gen_data:
        hay = f"{d['nazwisko']} {d['imie']} {d.get('wariant_nazwiska', '')} {d.get('miejsce', '')}".lower()
        if q in hay:
            return True
    return False

missing = [t for t in tokens_to_test if not search_hit(t)]
assert not missing, f"Brak trafień dla wariantów: {missing}"

# 3. Sprawdzenie pliku CSV (UTF-8-SIG, ';', 9 kolumn)
with open("krasnik_j24_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f, delimiter=";"))

assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
assert len(rows[0]) == 9, f"Oczekiwano 9 kolumn CSV, jest {len(rows[0])}"

print(f"TEST ONOMASTYKI J24 PARTIA 7: PASS (175 skanów, {len(gen_data)} unikalnych profili, 0 pustych ról, {len(rows)} wierszy CSV).")
