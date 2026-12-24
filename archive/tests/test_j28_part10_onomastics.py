#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test onomastyczno-strukturalny dla Partii 1-10 Jednostki 28 (skany #1-#237 — całość)."""

import csv
import json
import os
import re

BASE_DIR = "/home/ubuntu/workspace/Gen"


def main():
    main_path = os.path.join(BASE_DIR, "main_data_j28_part10.json")
    gen_path = os.path.join(BASE_DIR, "gen_data_j28_part10.json")
    csv_path = os.path.join(BASE_DIR, "krasnik_j28_slownik_genealogiczny.csv")
    html_path = os.path.join(BASE_DIR, "krasnik_j28_kompendium_calosc.html")
    index_path = os.path.join(BASE_DIR, "index.html")

    with open(main_path, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(gen_path, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    assert len(main_data) == 237, f"Oczekiwano 237 skanów, jest {len(main_data)}"
    assert [int(x["nr_skanu"]) for x in main_data] == list(range(1, 238)), "Luki w numeracji skanów 1..237"
    for rec in main_data:
        assert rec.get("transkrypcja", "").strip(), f"Pusta transkrypcja na skanie {rec['nr_skanu']}"
        assert rec.get("link_swa") == "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228", (
            f"Niepoprawny link SwA na skanie {rec['nr_skanu']}"
        )

    assert len(gen_data) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_data}), "Duplikaty w gen_data!"

    vocab = set()
    for p in gen_data:
        if p.get("nazwisko"):
            vocab.add(p["nazwisko"].strip())
        if p.get("imie"):
            vocab.add(p["imie"].strip())
        for v in (p.get("wariant_nazwiska") or "").split(","):
            v = v.strip()
            if v:
                vocab.add(v)
                vocab.add(v.rstrip("?"))

    total_tokens = 0
    missing = set()
    for rec in main_data:
        for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
            for part in [x.strip() for x in bracket.split("/") if x.strip()]:
                if part.startswith("Brak podmiotów"):
                    continue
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

    assert not missing, f"Brakujące tokeny w gen_data_j28_part10.json: {sorted(missing)}"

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
    assert "Partie 1–10 (100% woluminu • skany 1–237 z 237)" in html
    assert "Rozdziały I–XL (Kompletna Monografia)" in html
    assert "Karty 1–40 (Pełna Synteza)" in html
    assert 'id="rozdzial-40"' in html

    with open(index_path, "r", encoding="utf-8") as f:
        idx = f.read()
    assert "<strong>237</strong> / 237 skanów archiwalnych (100%)" in idx
    assert f"<strong>{len(gen_data)}</strong> unikalnych profili" in idx
    assert "krasnik_j28_kompendium_calosc.html" in idx

    print(
        f"PASS: test_j28_part10_onomastics.py — 237 skanów, {len(gen_data)} profili, "
        f"{total_tokens}/{total_tokens} tokenów nawiasowych (100%), CSV + HTML + index.html OK."
    )


if __name__ == "__main__":
    main()
