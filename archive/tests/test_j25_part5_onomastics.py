# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part5.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j25_part5.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 125, f"Oczekiwano 125 skanów, jest {len(main_data)}"
assert [x['nr_skanu'] for x in main_data] == list(range(1, 126)), "Luki w numeracji skanów!"

keys = [(p['nazwisko'], p['imie'], p['miejsce']) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (nazwisko, imie, miejsce)!"

variants_to_check = [
    "Skarbnikowa", "Łyspik", "Łukasik", "Serwinek", "Karaban", "Okszewski",
    "Urzędzik", "Słomnikowa", "Grot", "Mrocha", "Żyta", "Luty", "Kmieciak",
    "Jaszczyk", "Świętek", "Twardoszek", "Witek", "Maślanka", "Szpilka",
    "Lorek", "Różycki", "Kapłowicz", "Babiańczyk", "Zając", "Szpilla",
    "Sroka", "Błachy", "Szwiec", "Roszkowski", "Hawryłkiewicz", "Szwedzic",
    "Jaskowicz", "Czmielak", "Danek", "Tkaczyk", "Mrokomierza", "Mautenberger",
    "Stankowiczowa", "Zieliński", "Skarżyński", "Siwiec", "Siwcówna",
    "Lisówna", "Dobrowolski", "Wydor", "Dąbkowski", "Satmowicz", "Malarczyk",
    "Grąbka", "Dudiatka", "Marianna"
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
assert not missing, f"Brakujące warianty onomastyczne w gen_data_j25_part5.json: {missing}"

print(f"TEST ONOMASTYCZNY J25 PARTIA 5: PASS ({len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {len(variants_to_check)}/{len(variants_to_check)} wariantów)")
