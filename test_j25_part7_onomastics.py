# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part7.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j25_part7.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 179, f"Oczekiwano 179 skanów, jest {len(main_data)}"
assert [x['nr_skanu'] for x in main_data] == list(range(1, 180)), "Luki w numeracji skanów!"

keys = [(p['nazwisko'], p['imie'], p['miejsce']) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (nazwisko, imie, miejsce)!"

variants_to_check = [
    "Gnot", "Grzybek", "Smorzek", "Chmiel", "Kmieć", "Joachym", "Marczochowa",
    "Koszaczek", "Piłasiewicz", "Szmarhaianka", "Macias", "Słonowczyk", "Dąb",
    "Przytulski", "Łukasik", "Krzyżówna", "Piotrowczyk", "Kałmucki", "Szymkowicz",
    "Dubaj", "Sadowa", "Sychowicz", "Wróbel", "Szafranek", "Łukasiewicz",
    "Łopatyk", "Starobrat", "Katka", "Szymanowczyk", "Pliszczówna", "Staszek",
    "Łazarowicz", "Derak", "Płachta", "Kłodziński", "Kłos", "Kapłowicz",
    "Młynarczykówna", "Bańka", "Łoziński", "Piwnik", "Stachowiak", "Wosikowa"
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
assert not missing, f"Brakujące warianty onomastyczne w gen_data_j25_part7.json: {missing}"

print(f"TEST ONOMASTYCZNY J25 PARTIA 7 (100%): PASS ({len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {len(variants_to_check)}/{len(variants_to_check)} wariantów)")
