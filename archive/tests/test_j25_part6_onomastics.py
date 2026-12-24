# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part6.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j25_part6.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 150, f"Oczekiwano 150 skanów, jest {len(main_data)}"
assert [x['nr_skanu'] for x in main_data] == list(range(1, 151)), "Luki w numeracji skanów!"

keys = [(p['nazwisko'], p['imie'], p['miejsce']) for p in gen_data]
assert len(keys) == len(set(keys)), "Wykryto duplikaty (nazwisko, imie, miejsce)!"

variants_to_check = [
    "Skowacz", "Kłopot", "Śmietko", "Ciele", "Lutorek", "Żbik", "Staworzak",
    "Skrzypczyk", "Krzemiński", "Szyma", "Szwiec", "Krowina", "Kafarski",
    "Moskalik", "Wosikowska", "Doświadczyński", "Budzyna", "Szwedzki",
    "Knapek", "Boblowa", "Stachowicz", "Wojtek", "Królik", "Sochwata",
    "Kłyniecki", "Wosik", "Sadowski", "Kasprowicz", "Lisiński", "Kwasiewicz",
    "Węgrzyn", "Piekarczyk", "Rahowicz", "Babianowa", "Bębik", "Łojkowski",
    "Chudzicki", "Poszek", "Machowicz", "Foryciński", "Kaczor", "Szymanowczyk",
    "Ziemkowa", "Starobrat", "Kaletka", "Kępa", "Orłowiczówna", "Gronowski",
    "Gałczyński", "Jagiełek", "Mróz", "Prós", "Orowiczowa", "Skrzypcowa",
    "Szlęk", "Cioch"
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
assert not missing, f"Brakujące warianty onomastyczne w gen_data_j25_part6.json: {missing}"

print(f"TEST ONOMASTYCZNY J25 PARTIA 6: PASS ({len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {len(variants_to_check)}/{len(variants_to_check)} wariantów)")
