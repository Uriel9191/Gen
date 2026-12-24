#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test onomastyczny i integralności dla Partii 4 Jednostki 30 (skany 1–100 z 176)."""
import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j30_part4.json", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j30_part4.json", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanów, jest {len(main_data)}"
assert [int(r["nr_skanu"]) for r in main_data] == list(range(1, 101)), "Brak ciągłości nr_skanu 1..100"

for r in main_data:
    for k in ("nr_skanu", "pagina", "data_rok", "osoby_i_podmioty", "kategoria", "opis_sprawy", "kwoty_i_podatki", "transkrypcja", "link_swa"):
        assert k in r and r[k], f"Brak pola {k} w skanie {r.get('nr_skanu')}"
    assert r["link_swa"] == "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

seen = set()
known_vocab = set()
for p in gen_data:
    key = (p["nazwisko"], p["imie"], p["miejsce"])
    assert key not in seen, f"Duplikat w gen_data: {key}"
    seen.add(key)
    known_vocab.add(f"{p['imie']} {p['nazwisko']}".strip())
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_entities = 0
for r in main_data:
    raw = r["osoby_i_podmioty"]
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

assert not missing, f"Brakujące podmioty w gen_data: {sorted(missing)}"

with open("/home/ubuntu/workspace/Gen/krasnik_j30_slownik_genealogiczny.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))
assert len(rows) == len(gen_data), f"Niezgodna liczba wierszy CSV ({len(rows)}) vs gen_data ({len(gen_data)})"

print(f"PASS: test_j30_part4_onomastics ({len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {total_entities}/{total_entities} podmiotów = 100%).")
