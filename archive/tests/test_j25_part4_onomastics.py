# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part4.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

with open('gen_data_j25_part4.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanów, jest {len(main_data)}"
assert [x['nr_skanu'] for x in main_data] == list(range(1, 101)), "Luki w numeracji skanów!"

variants_to_check = [
    "Łyspik", "Jasieniec", "Bączkowicz", "Wiatrzanka", "Jarzyński", "Grymuza",
    "Rożek", "Swiątek", "Szwiec", "Anzel", "Bebik", "Butczyna", "Butek",
    "Głowa", "Mroźny", "Łaz", "Pasiecka", "Skarbnikowa", "Róbczyk", "Słomka",
    "Kałaczyńska", "Zbawiciel", "Kudrel", "Ryzko", "Myzyk", "Krzik",
    "Kłoczewski", "Trefa", "Puchacz", "Kiermasz", "Makowski", "Dymowska",
    "Błachy", "Karbowska", "Serwinek", "Kulka", "Kraszyńska", "Kępka"
]

all_variants_text = " ".join(
    " ".join([
        str(p.get("wariant_nazwiska", "")),
        str(p.get("nazwisko_kanoniczne", "")),
        str(p.get("imie", "")),
    ])
    for p in gen_data
)

missing = [v for v in variants_to_check if v not in all_variants_text]
assert not missing, f"Brakujące warianty onomastyczne w gen_data_j25_part4.json: {missing}"

print(f"TEST ONOMASTYCZNY J25 PARTIA 4: PASS ({len(main_data)} skanów, {len(gen_data)} profili, {len(variants_to_check)}/{len(variants_to_check)} wariantów)")
