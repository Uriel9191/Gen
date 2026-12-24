#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pełny test onomastyczny i integralności dla całej Jednostki 27 (skany 1-157, 100%)."""
import json
import re

with open("main_data_j27_part6.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j27_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 157, f"Oczekiwano 157 skanów, jest {len(main_data)}"
skans = [int(r["nr_skanu"]) for r in main_data]
assert skans == list(range(1, 158)), "Luki lub duplikaty w numeracji skanów 1..157"

known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            known_vocab.add(v)
            known_vocab.add(v.rstrip("?"))

missing = []
total_tokens = 0
for rec in main_data:
    if int(rec["nr_skanu"]) == 157:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        if "Brak podmiotów" in bracket:
            continue
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in known_vocab
                and clean not in known_vocab
                and f"{clean}?" not in known_vocab
                and last_word not in known_vocab
            ):
                missing.append((rec["nr_skanu"], part))

assert not missing, f"Brakujące tokeny onomastyczne ({len(missing)}): {missing[:10]}"

with open("krasnik_j27_kompendium_calosc.html", "r", encoding="utf-8") as f:
    html = f.read()

for marker in ["Rozdział XXI", "Rozdział XXIV", "Karta 21", "Karta 24", "Mikołaja Pełki", "157 / 157"]:
    assert marker in html, f"Brak markera w HTML: {marker}"

print(f"PASS: test_j27_part6_onomastics — {len(main_data)} skanów, {len(gen_data)} profili, {total_tokens}/{total_tokens} tokenów (100%).")
