# -*- coding: utf-8 -*-
import json
import csv

with open("main_data_j21_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j21_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanow, jest {len(main_data)}"
assert len(gen_data) == 367, f"Oczekiwano 367 profili, jest {len(gen_data)}"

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
    "Sascewic", "Baszkowic", "Szarowicz", "Kordaszek", "Madey", "Janowskowic",
    "Szedzibachorem", "Kaszczyk", "Sacek", "Starybrat", "Paychowicz",
    "Okropowczanka", "Szado", "Łazękowska", "Szafankowicz", "Strzelecki",
    "Goraiski", "Balcerek", "Chaia", "Peruck", "Czołownik", "Boruchowski",
    "Zorowka", "Dubitowski", "Zielonka", "Łapiński", "Kozulowa", "Dziorek",
    "Sadowic", "Wierowicha", "Stryowski", "Brudowicz", "Sładnik", "Szorkow",
    "Winiącek", "Kanasiek", "Atraski", "Zaikowicz", "Zacanowski", "Łazowski",
    "Nuk", "Limarzyk", "Kalwanek", "Sotek", "Kłos", "Zęta", "Olech",
    "Siniak", "Kukielka", "Rymarczyk", "Piotrowski", "Belaski", "Kleszcz",
    "Dziewiątka", "Cyruniak", "Hanczowska", "Dziezik", "Zaikowski", "Litanik",
    "Kondrasek", "Sopelkowa", "Ładniak", "Biedajka", "Kurowska", "Balajowic",
    "Kępa", "Grochowski"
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
    assert len(reader) == 368

print(f"PASS: test_j21_part4_onomastics (100 skanow, 367 profili, {len(tokens_to_test)}/{len(tokens_to_test)} wariantow OK, CSV 9 kolumn OK)")
