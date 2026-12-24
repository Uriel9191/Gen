# -*- coding: utf-8 -*-
import json

with open('main_data_j26_part1.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j26_part1.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 25, f"Oczekiwano 25 skanów, jest {len(main_data)}"
assert [x['nr_skanu'] for x in main_data] == list(range(1, 26)), "Luki w numeracji skanów!"

keys = [(p['nazwisko'], p['imie'], p['miejsce']) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (nazwisko, imie, miejsce)!"

variants_to_check = [
    "Goliński", "Błesik", "Moszko", "Kędzierski", "Bołata", "Chudzicki",
    "Słomkowski", "Kowalczyk", "Szczygieł", "Zięba", "Knap", "Rybak",
    "Stopa", "Grzela", "Gołębiowa", "Stachowicz", "Szymczyk", "Łaszewski",
    "Baroń", "Walentyna", "Sordzik", "Golkowski", "Olesiowa", "Brodzińska"
]

all_variants_text = " ".join(
    " ".join([
        str(p.get("wariant_nazwiska", "")),
        str(p.get("nazwisko", "")),
        str(p.get("imie", "")),
    ])
    for p in gen_data
)

missing = [v for v in variants_to_check if v not in all_variants_text]
assert not missing, f"Brakujące warianty onomastyczne w gen_data_j26_part1.json: {missing}"

print(f"TEST ONOMASTYCZNY J26 PARTIA 1: PASS ({len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {len(variants_to_check)}/{len(variants_to_check)} wariantów)")
