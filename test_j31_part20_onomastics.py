#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test regresyjny J31 Partia 20 — 100% woluminu (skany #1-#497 z 497)."""

import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j31_part20.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j31_part20.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 497, f"Oczekiwano 497 skanów, jest {len(main_data)}"

for idx, rec in enumerate(main_data, 1):
    assert int(rec["nr_skanu"]) == idx, f"Błąd ciągłości skanów na pozycji {idx}: {rec['nr_skanu']}"
    assert len(rec.get("transkrypcja", "").strip()) > 30, f"Za krótka transkrypcja na skanie #{idx}"

seen_keys = set()
known_vocab = set()
for p in gen_data:
    key = (p["nazwisko"], p["imie"], p["miejsce"])
    assert key not in seen_keys, f"Duplikat w gen_data: {key}"
    seen_keys.add(key)
    known_vocab.add(f"{p['imie']} {p['nazwisko']}".strip())
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

SKIP_COLLECTIVE = {
    "Cechmistrzowie",
    "Starsi y Duchowni Synagogi Kraśnickiej",
    "Mieszczanie Janowscy",
    "Lazarzowie ze wsi Wyżnicy",
    "Lazarzowie",
    "Cyrulik",
    "Sługa Miejski",
    "Komisarz z Woli",
    "Sąd Pokoju Powiatu Kraśnickiego",
    "Trybunał Cywilny Województwa Lubelskiego",
    "Sąd Radziecki",
    "Chłopiec klasztorny",
}

total_entities = 0
missing = []
for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        if entity in SKIP_COLLECTIVE:
            continue
        total_entities += 1
        if entity not in known_vocab:
            missing.append((rec["nr_skanu"], entity))

assert not missing, f"Brakujące podmioty: {missing}"

with open("/home/ubuntu/workspace/Gen/krasnik_j31_kompendium_calosc.html", "r", encoding="utf-8") as f:
    html = f.read()

assert "Partie 1–20 (100% woluminu • skany 1–497 z 497)" in html
assert "Partie 1–20: 497 / 497 skanów" in html
assert "Rozdziały I–LXXX (Kompletna Monografia 100%)" in html
assert "rozdzial-80" in html
assert "aneks-syntetyczny-j31" in html

print(f"TEST J31 PARTIA 20 (100%) PASS: {len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {total_entities}/{total_entities} (100%) pokrycia.")
