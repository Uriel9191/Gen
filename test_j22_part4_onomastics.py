import csv
import json

with open('main_data_j22_part4.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j22_part4.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanów, jest {len(main_data)}"
assert [r['nr_skanu'] for r in main_data] == list(range(1, 101)), "Błąd ciągłości nr_skanu 1..100"

# Sprawdzenie braku duplikatów (imie, nazwisko) w gen_data
keys = [(p['imie'], p['nazwisko']) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty profili w gen_data_j22_part4.json!"

# Sprawdzenie kluczowych wariantów [?] z Partii 4
all_vars = ' | '.join(p['wariant_nazwiska'] for p in gen_data)
for expected in ['Płomideł [?]', 'Pielaszkiewicz [?]', 'Barbara z Musiów [?]', 'Barankiewicz [?]', 'Jaworza [?]', 'Czaykowski [?]']:
    assert expected in all_vars, f"Brak wariantu '{expected}' w gen_data_j22_part4.json!"

# Sprawdzenie CSV
with open('krasnik_j22_slownik_genealogiczny.csv', 'r', encoding='utf-8-sig') as f:
    rows = list(csv.reader(f, delimiter=';'))
assert len(rows) == len(gen_data) + 1, f"Oczekiwano {len(gen_data)+1} wierszy CSV, jest {len(rows)}"
for i, row in enumerate(rows):
    assert len(row) == 9, f"Wiersz {i} CSV ma {len(row)} kolumn zamiast 9!"

print(f"TEST PARTII 4 J22 PASS: {len(main_data)} skanów, {len(gen_data)} unikalnych profili, CSV {len(rows)} wierszy x 9 kolumn.")
