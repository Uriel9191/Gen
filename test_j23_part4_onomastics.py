import csv
import json

with open("main_data_j23_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j23_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanów, jest {len(main_data)}"
assert [r["nr_skanu"] for r in main_data] == list(range(1, 101)), "Niespójna numeracja skanów 1..100"

keys = [(p["imie"], p["nazwisko"]) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (imie, nazwisko) w gen_data_j23_part4.json!"

all_variants_text = " ".join(p["wariant_nazwiska"] for p in gen_data)
expected_variants = [
    "[Kudlina?]", "[Kudelina?]", "[Kadziebkowa?]", "[Dabkowski?]", "[Gajowczyk?]",
    "[Przypiec?]", "[Kudelski?]", "[Paciorek?]", "[Progutta?]", "[Szymonik?]",
    "[Bogucka?]", "[Smolski?]", "[Łysk?]", "[Promieronka?]", "[Dziewanowski?]",
    "[Duda?]", "[Łyżkowicz?]", "[Paszkowic?]", "[Kudrelkowa?]", "[Rebiszek?]",
    "[Szymowic?]", "[Paśki?]", "[Zawadzkiego?]", "[Górecki?]", "[Rosołowicowa?]",
    "[Kogot?]", "[Puszczak?]", "[Pochwalski?]", "[Galiński?]", "[Lubelowa?]",
    "[Kobanowski?]", "[Karwowski?]", "[Ragan?]", "[Borówka?]", "[Pokrzywski?]",
    "[Stan?]", "Ćwikła", "[Mosarzyk?]", "[Starglewiczowa?]", "[Rzępkowski?]",
    "[Zielewski?]", "[Ćwiętek?]", "[Kacper?]", "Pielaszkiewic", "[Chiliwna?]"
]
for v in expected_variants:
    assert v in all_variants_text, f"Brak wariantu {v} w gen_data_j23_part4.json!"

with open("krasnik_j23_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f, delimiter=";"))

assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
assert all(len(r) == 9 for r in rows), "Niektóre wiersze CSV nie mają 9 kolumn!"

print(f"TEST ONOMASTYKI J23 PARTIA 4: PASS ({len(main_data)} skanów, {len(gen_data)} unikalnych profili, {len(rows)} wierszy CSV).")
