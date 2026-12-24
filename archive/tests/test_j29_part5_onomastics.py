#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test regresyjny onomastyki i pokrycia Partii 5 Jednostki 29 (skany #1-#125)."""

import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part5.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part5.json', encoding='utf-8') as f:
    gen_data = json.load(f)

assert len(main_data) == 125, f"Oczekiwano 125 rekordow, jest {len(main_data)}"
assert len(gen_data) == 621, f"Oczekiwano 621 profili, jest {len(gen_data)}"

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

# Test 3: Kluczowe rekordy i profile Partii 5 (#101-#125)
names = {(p['imie'], p['nazwisko']) for p in gen_data}
expected_profiles = [
    ("Kazimierz", "Solecki"),
    ("Sebastian", "Duraczyński"),
    ("Zymbel", "Kapłowicz"),
    ("Andrzej", "Boguta"),
    ("Wojciech", "Kawka"),
    ("Benedykt", "Strzałkowski"),
    ("Szymon", "Wiatrek"),
    ("Grzegorz", "Ryć"),
    ("Wojciech", "Wolaczek"),
    ("Stanisław", "Brog"),
    ("Adam", "Słownik"),
    ("Mateusz", "Kielacz"),
    ("Błażej", "Mielcarz"),
    ("Marcin", "Stachowicz"),
    ("Szymon", "Dudek"),
    ("Andrzej", "Petka"),
    ("Tomasz", "Iżewski"),
    ("Jan", "Potokowicz"),
    ("Nofthyn", "Chemicicz"),
    ("Moszek", "Eliaszowic"),
    ("Maryanna", "Tuderkówna"),
    ("Wojciech", "Koza"),
    ("Szymon", "Zawacki"),
    ("Augustyn", "Piotrowczyk"),
]
for fn, ln in expected_profiles:
    assert (fn, ln) in names, f"Brak oczekiwanego profilu: {fn} {ln}"

print(f"PASS: test_j29_part5_onomastics ({len(main_data)} rekordow, {len(gen_data)} profili, 0 duplikatow, 100% pokrycia).")
