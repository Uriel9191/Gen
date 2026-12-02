import csv
import json

with open("main_data_j24_part3.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j24_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 75, f"Oczekiwano 75 skanów, jest {len(main_data)}"

# 1. Brak duplikatów (imie, nazwisko) w genData
keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w genData!"

# 2. Wszystkie warianty z nawiasów [...] z Partii 3 J24 muszą być wyszukiwalne w genData
tokens_to_test = [
    "Karwecki", "Strykowski", "Stankiewicz", "Piłostawski",
    "Kuyczak", "Gundek", "Pielawski", "Postawski",
    "Piżyk", "Bieniecki", "Przyśkiewicz", "Iruchowicz",
    "Chaskowicz", "Gyszka", "Okoński", "Rosiatkowicz",
    "Korycki", "Szujarski"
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

print(f"TEST ONOMASTYKI J24 PARTIA 3: PASS (75 skanów, {len(gen_data)} unikalnych profili, {len(rows)} wierszy CSV).")
