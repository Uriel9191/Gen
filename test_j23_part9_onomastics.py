import csv
import json

with open("main_data_j23_part9.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j23_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 225, f"Oczekiwano 225 skanów, jest {len(main_data)}"

# 1. Brak duplikatów (imie, nazwisko) w genData
keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w genData!"

# 2. Wszystkie warianty z nawiasów [...] z Partii 9 muszą być wyszukiwalne w genData
tokens_to_test = [
    "Kudzik", "Białorowska", "Gryniewic", "Skrzypczak", "Korgi",
    "Świetrychowski", "Ciechanowski", "Balma", "Popowicz", "Heliasconii",
    "Paszkowski", "Rymarzyk", "Przybak", "Periba", "Lasa", "Lisak",
    "Goczanowski", "Piechiewicz", "Kopowicz", "Tokarski", "Muszkowichow",
    "Bzowski", "Choszki", "Kawrocki", "Kubikowa", "Reszka", "Berek",
    "Zamostki", "Selas", "Żółkiewki", "Pańkowa", "Mikulski", "Bączak",
    "Kudrelik", "Dubikowa", "Płonek", "Opatowski", "Połownik", "Chrzelewska",
    "Płonka", "Słokotówna", "Ćwiklik", "Trusko", "Stanisławowic",
    "Zamieszańska", "Ferchen", "Pruszyna", "Kępka"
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

print(f"TEST ONOMASTYKI J23 PARTIA 9: PASS (225 skanów, {len(gen_data)} unikalnych profili, {len(rows)} wierszy CSV).")
