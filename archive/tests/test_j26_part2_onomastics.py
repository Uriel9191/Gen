import csv
import json
import re

with open("main_data_j26_part2.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j26_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 50, f"Oczekiwano 50 skanów, jest {len(main_data)}"
assert [r["nr_skanu"] for r in main_data] == list(range(1, 51)), "Brak ciągłości nr_skanu 1..50"

# Zbierz wszystkie warianty w nawiasach [...] z osoby_i_podmioty dla skanów 1..50
all_bracket_tokens = []
for row in main_data:
    osoby = row.get("osoby_i_podmioty", "")
    for bracket in re.findall(r"\[([^\]]+)\]", osoby):
        parts = [p.strip() for p in bracket.split("/") if p.strip()]
        for p in parts:
            all_bracket_tokens.append((row["nr_skanu"], p))

# Zbuduj zbiór wszystkich rozpoznanych nazwisk i wariantów z gen_data
gen_vocab = set()
for prof in gen_data:
    if prof.get("nazwisko"):
        gen_vocab.add(prof["nazwisko"].strip())
    if prof.get("imie"):
        gen_vocab.add(prof["imie"].strip())
    for v in prof.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            gen_vocab.add(v)
            gen_vocab.add(v.rstrip("?"))

missing = []
for skan, token in all_bracket_tokens:
    # Sprawdź token dokładnie lub w wersji z '?' / bez '?' lub ostatni człon przy imię+nazwisko
    clean = token.rstrip("?")
    last_word = clean.split()[-1] if clean.split() else clean
    if (
        token not in gen_vocab
        and clean not in gen_vocab
        and f"{clean}?" not in gen_vocab
        and last_word not in gen_vocab
    ):
        missing.append((skan, token))

assert not missing, f"Brakujące warianty onomastyczne w gen_data_j26_part2.json: {missing}"

with open("krasnik_j26_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

assert len(rows) == len(gen_data), f"Niezgodna liczba wierszy CSV ({len(rows)}) vs JSON ({len(gen_data)})"
assert len(gen_data) == 274, f"Oczekiwano 274 profili, jest {len(gen_data)}"

print(f"TEST ONOMASTYCZNY J26 PARTIA 2 PASS: 50 skanów, {len(gen_data)} profili, {len(all_bracket_tokens)} tokenów nawiasowych 100% pokrytych.")
