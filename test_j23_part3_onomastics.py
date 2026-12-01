import csv
import json

with open("main_data_j23_part3.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j23_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 75, f"Oczekiwano 75 skanów, jest {len(main_data)}"
assert [r["nr_skanu"] for r in main_data] == list(range(1, 76)), "Niespójna numeracja skanów 1..75"

# Brak duplikatów (imie, nazwisko) zgodnie z Wariantem 2
keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w gen_data_j23_part3.json!"

# Sprawdzenie synchronizacji wybranych wariantów onomastycznych [?] z Partii 3
all_variants_text = " ".join(p["wariant_nazwiska"] for p in gen_data)
expected_variants = [
    "[Czyż?]", "[Bębenik?]", "[Łysiński?]", "[Bielawski?]", "[Łyskowski?]",
    "[Szeznik?]", "[Roszkowic?]", "[Lewicki?]", "[Ulanowski?]", "[Buczkowska?]",
    "[Buczkowski?]", "[Studzik?]", "[Chai?]", "[Partyka?]", "[Rabak?]",
    "[Mautenberkowa?]", "[Woskowa?]", "[Olesko?]", "[Zydek?]", "[Biegajczyk?]",
    "[Przystopski?]", "[Łowickimu?]", "[Szatek?]", "[Szezepik?]"
]
for v in expected_variants:
    assert v in all_variants_text, f"Brak wariantu {v} w gen_data_j23_part3.json!"

with open("krasnik_j23_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f, delimiter=";"))

assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
assert all(len(r) == 9 for r in rows), "Niektóre wiersze CSV nie mają 9 kolumn!"

print(f"TEST ONOMASTYKI J23 PARTIA 3: PASS ({len(main_data)} skanów, {len(gen_data)} unikalnych profili, {len(rows)} wierszy CSV).")
