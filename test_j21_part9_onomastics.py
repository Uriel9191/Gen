# -*- coding: utf-8 -*-
import json
import csv

with open("main_data_j21_part9.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j21_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 225, f"Oczekiwano 225 skanow, jest {len(main_data)}"
assert len(gen_data) == 762, f"Oczekiwano 762 profili, jest {len(gen_data)}"

for s in main_data:
    assert s.get("transkrypcja") and len(s["transkrypcja"].strip()) > 30, f"Pusta transkrypcja na skanie #{s['nr_skanu']}"
    assert s.get("link_swa") == "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

seen = set()
for p in gen_data:
    key = (p["nazwisko"].strip(), p["imie"].strip(), p["miejsce"].strip())
    assert key not in seen, f"Duplikat tozsamosci: {key}"
    seen.add(key)
    assert p.get("funkcja") and p["funkcja"].strip(), f"Pusta funkcja: {p['nazwisko']} {p['imie']}"
    for w in p["wystapienia"]:
        assert w.get("rola") and w["rola"].strip(), f"Pusta rola: {p['nazwisko']} {p['imie']}"

tokens_to_test = [
    "Płaszkowa", "Tchórzowski", "Bąkowski", "Rzątkowski", "Łazowicki",
    "Wąsiewicz", "Grochowicz", "Paluchowiczowa", "Jagiełłowicz", "Mularz",
    "Sopel", "Pąskowic", "Kosowski", "Łytkowic", "Boznica", "Homicz",
    "Chaja", "Klekocki", "Palusiewicz", "Szewc", "Kładzik", "Dynek",
    "Kucharek", "Bzurowski", "Sędziński", "Grzymski", "Jasiek",
    "Babusiński", "Stawicki", "Trzebański", "Sardzik", "Miedziorek",
    "Łucki", "Strasyńska", "Franek", "Sadzioski"
]

def search_gen(q):
    ql = q.lower()
    return [
        p for p in gen_data
        if ql in p["nazwisko"].lower()
        or ql in p["imie"].lower()
        or ql in (p.get("wariant_nazwiska") or "").lower()
    ]

for tok in tokens_to_test:
    res = search_gen(tok)
    assert len(res) >= 1, f"Brak trafienia dla wariantu: {tok}"

with open("krasnik_j21_slownik_genealogiczny.csv", "r", encoding="utf-8-sig") as f:
    reader = list(csv.reader(f, delimiter=";"))
    assert reader[0] == ['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska']
    assert len(reader) == 763

print(f"PASS: test_j21_part9_onomastics (225 skanow, 762 profili, {len(tokens_to_test)}/{len(tokens_to_test)} wariantow OK, CSV 9 kolumn OK)")
