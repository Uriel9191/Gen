import csv
import json

with open("main_data_j23_part14.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j23_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 350, f"Oczekiwano 350 skanów, jest {len(main_data)}"

# 1. Brak duplikatów (imie, nazwisko) w genData
keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w genData!"

# 2. Wszystkie warianty z nawiasów [...] z Partii 14 muszą być wyszukiwalne w genData
tokens_to_test = [
    "Kuśnierczanka", "Zajac", "Bąba", "Wiackowic", "Zarzebliński",
    "Szadził", "Lich", "Sosypka", "Jerensen", "Grymuga",
    "Roznoski", "Janfarski", "Sandreliki", "Gizycki", "Sokońska",
    "Seron", "Skawowski", "Szafrańkowicz", "Zych",
    "Staszkowa", "Szegorczyk", "Dudek", "Koziołoński", "Warchoz",
    "Banaczkowic", "Pęsak", "Szewko", "Sawiecki", "Bałuszewski",
    "Jasko", "Prudniewski", "Łysiakowa", "Romiga", "Jędruchowa",
    "Chrestkowicowa", "Piekarz", "Ożonka", "Arcon", "Anton",
    "Brestkowicowa", "Bałajczyk", "Marka", "Dzik", "Gordka",
    "Skowronek", "Kucharski"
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
with open("krasnik_j23_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f, delimiter=";"))

assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
assert len(rows[0]) == 9, f"Oczekiwano 9 kolumn CSV, jest {len(rows[0])}"

print(f"TEST ONOMASTYKI J23 PARTIA 14: PASS (350 skanów, {len(gen_data)} unikalnych profili, {len(rows)} wierszy CSV).")
