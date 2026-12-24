#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test regresyjny onomastyki i pokrycia Partii 6 Jednostki 29 (skany #1-#150)."""

import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part6.json', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 150, f"Oczekiwano 150 rekordow, jest {len(main_data)}"
assert len(gen_data) == 700, f"Oczekiwano 700 profili, jest {len(gen_data)}"

# Test 1: 0 duplikatow (nazwisko, imie, miejsce)
seen = set()
for p in gen_data:
    k = (p['nazwisko'], p['imie'], p['miejsce'])
    assert k not in seen, f"Duplikat: {k}"
    seen.add(k)

# Test 2: 100% pokrycia podmiotow
vocab = set()
for p in gen_data:
    vocab.add(f"{p['imie']} {p['nazwisko']}".strip())
    vocab.add(p['nazwisko'])
    for v in p.get('wariant_nazwiska', '').split(','):
        if v.strip():
            vocab.add(v.strip())

missing = []
for r in main_data:
    if "Brak podmiotów" in r['osoby_i_podmioty']:
        continue
    for item in [x.strip() for x in r['osoby_i_podmioty'].split(';') if x.strip()]:
        ent = item.split('(')[0].strip()
        if ent and ent not in vocab:
            missing.append((r['nr_skanu'], ent))

assert not missing, f"Brakujace podmioty: {missing}"

# Test 3: Kluczowe rekordy i profile Partii 6 (#126-#150)
names = {(p['imie'], p['nazwisko']) for p in gen_data}
expected_profiles = [
    ("Stanisław", "Jankowicz"),
    ("Szymon", "Synkowicz"),
    ("Piotr", "Potokowicz"),
    ("Jan", "Kozłowicz"),
    ("Wojciech", "Gąda"),
    ("Bartłomiej", "Bradkowski"),
    ("Zofia", "Jardzikówna"),
    ("Piotr", "Połczyński"),
    ("Zymbel", "Zymbłowicz"),
    ("Herszek", "Leybusiowic"),
    ("Berek", "Moskowicz"),
    ("Moszek", "Abrahamowicz"),
    ("Abraham", "Ickowic"),
    ("Freyduśka", "Judkowiczowa"),
    ("Franciszek", "Wiernycki"),
    ("Wigdor", "Markowic"),
    ("Tomchowa", "Jaskiówna"),
    ("Oszyja", "Moszkowic"),
    ("Marcin", "Panek"),
    ("Wawrzyniec", "Jeś"),
    ("Szymon", "Rymarczyk"),
    ("Lewek", "Michlowicz"),
    ("Ruchoma", "Zelmanowiczowa"),
    ("Leybus", "Ayzykowicz"),
]
for fn, ln in expected_profiles:
    assert (fn, ln) in names, f"Brak oczekiwanego profilu: {fn} {ln}"

print(f"PASS: test_j29_part6_onomastics ({len(main_data)} rekordow, {len(gen_data)} profili, 0 duplikatow, 100% pokrycia).")
