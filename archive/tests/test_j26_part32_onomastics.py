#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test onomastyczno-strukturalny dla Partii 32 Jednostki 26 (skany #1-#800)."""

import csv
import json
import os
import re

BASE_DIR = "/home/ubuntu/workspace/Gen"


def main():
    main_path = os.path.join(BASE_DIR, "main_data_j26_part32.json")
    gen_path = os.path.join(BASE_DIR, "gen_data_j26_part32.json")
    csv_path = os.path.join(BASE_DIR, "krasnik_j26_slownik_genealogiczny.csv")
    html_path = os.path.join(BASE_DIR, "krasnik_j26_kompendium_calosc.html")
    index_path = os.path.join(BASE_DIR, "index.html")

    with open(main_path, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(gen_path, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    assert len(main_data) == 800, f"Oczekiwano 800 skanów, jest {len(main_data)}"
    assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 801)), "Luki w numeracji skanów 1..800"

    vocab = set()
    for p in gen_data:
        if p.get("nazwisko"):
            vocab.add(p["nazwisko"].strip())
        if p.get("imie"):
            vocab.add(p["imie"].strip())
        for v in p.get("wariant_nazwiska", "").split(","):
            v = v.strip()
            if v:
                vocab.add(v)
                vocab.add(v.rstrip("?"))

    total_tokens = 0
    missing = set()
    for rec in main_data:
        for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
            for part in [x.strip() for x in bracket.split("/") if x.strip()]:
                total_tokens += 1
                clean = part.rstrip("?")
                last_word = clean.split()[-1] if clean.split() else clean
                if (
                    part not in vocab
                    and clean not in vocab
                    and f"{clean}?" not in vocab
                    and last_word not in vocab
                ):
                    missing.add(part)

    assert not missing, f"Brakujące tokeny w gen_data_j26_part32.json: {sorted(missing)}"

    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f, delimiter=";")
        rows = list(reader)
    expected_header = [
        "Lp",
        "Nazwisko",
        "Imię",
        "Miejsce",
        "Funkcja społeczna / zawód",
        "Skany źródłowe",
        "Zakres lat",
        "Liczba wzmianek",
        "Warianty nazwiska",
    ]
    assert rows[0] == expected_header, f"Niepoprawny nagłówek CSV: {rows[0]}"
    assert len(rows) - 1 == len(gen_data), f"Niezgodna liczba wierszy CSV ({len(rows)-1}) vs JSON ({len(gen_data)})"

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    assert "Partie 1–32 (skany 1–800 z 835)" in html
    assert "Rozdziały I–CXXVIII" in html
    assert "Karty 1–128" in html
    assert 'id="rozdzial-128"' in html

    with open(index_path, "r", encoding="utf-8") as f:
        idx = f.read()
    assert "<strong>800</strong> / 835 skanów archiwalnych" in idx
    assert f"<strong>{len(gen_data)}</strong> unikalnych profili" in idx

    print(
        f"PASS: test_j26_part32_onomastics.py — 800 skanów, {len(gen_data)} profili, "
        f"{total_tokens}/{total_tokens} tokenów nawiasowych (100%), CSV + HTML + index.html OK."
    )


if __name__ == "__main__":
    main()
