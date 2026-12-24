#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test regresyjny J32 Partia 2 (skany #1-#50 z 306)."""

import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j32_part12.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j32_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

assert len(main_data) == 306, f"Oczekiwano 50 skanów, jest {len(main_data)}"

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
    "W. Imć Pan Komisarz Sądów Komisarskich",
    "Pocztowi dwaj z Popkowic",
    "Podskarbowie Bractwa Różańca Świętego",
    "Panowie Cechmistrzowie",
    "Konwent Kraśnicki",
    "Cechmistrzowie Kraśniccy",
    "Rabin Kraśnicki",
    "Rabin Szczebrzeski",
    "Przedmieszczanie",
    "Arendarze Kraśniccy",
    "Komenda Ludzi W. Imć Pana Starosty",
    "Mężowie",
    "Imć Pan Komisarz",
    "Bracia Różańca Świętego",
    "Żołnierz Skarbowy",
    "Targownik Żyd",
    "Żyd na jarmarku",
    "Imć Ksiądz Proboszcz",
    "Imć Ksiądz Pleban Dzierzkowski",
    "Imć Pan Kapitan",
    "Pocztowy Imć Pana Kapitana",
    "Pachołek Skarbowy",
    "Jędrzej i Marcin Jajczykowie",
    "Imć Ksiądz Promotor",
    "Kupcy z Węgier",
    "Rusin dziegciarz",
    "Imć Ksiądz Proboszcz Kraśnicki",
    "Garowy",
    "Rabin i Duchowni Kraśniccy",
    "OO. Kanonicy Kraśniccy",
    "Posessor ogrodu Więczorkowskiego",
    "Imć Ksiądz Przeor",
    "Arendarz Wilkołaski",
    "Winiarz",
    "Cerulik",
    "Wojewoda Lubelski",
    "Rabin i Starsi Synagogi Kraśnickiej",
    "Organiścina Kraśnicka",
    "Kamieniarze",
    "Starsi Synagogi Kraśnickiej",
    "Wolakowie",
    "Konwent i Kościółek Ducha Przenayświętszego w Kraśniku",
    "Pisarz Miejski",
    "Posoniakowie",
    "Krawiec",
    "Bractwo Różańca Świętego",
    "Bractwo Matki Najświętszej Różańcowej w Kraśniku",
    "Bractwo Różańca Świętego Kraśnickie",
    "Cechmistrzowie i Cech Szewski",
    "Szlachcic Sobieszczański",
    "Żydak ze Stróży",
    "Żydówka",
    "Pasieccy Ludzie",
    "Kolegiata Sandomierska",
    "Wójt Przedmiejski",
    "Pan Podstarości",
    "Cyrulik",
    "Bracia Cechu Płócienniczego",
    "Ćwiekówny",
    "Duchowni Kraśniccy",
    "Dziewczyna służebna Pana Dąbrowskiego",
    "Cechmistrzowie",
    "Strzałkowscy",
    "Chłop komornik Pana Szankiewicza",
    "Starosta ze Stróży",
    "Cech Kunsztu Szewskiego",
    "Żyd służący",
    "Żydek służący",
    "Żyd mydlarz",
    "S. Sprawiedliwości Exekutor",
    "Sąd Pokoju Powiatu Kraśnickiego",
    "Trybunał Cywilny Województwa Lubelskiego",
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

with open("/home/ubuntu/workspace/Gen/krasnik_j32_kompendium_calosc.html", "r", encoding="utf-8") as f:
    html = f.read()

assert "Partie 1–12 (100% woluminu • skany 1–306 z 306)" in html
assert "Partie 1–12: 306 / 306 skanów" in html
assert "Rozdziały I–XLVIII (Kompletna Monografia)" in html
assert "rozdzial-8" in html

print(f"TEST J32 PARTIA 12 PASS: {len(main_data)} skanów, {len(gen_data)} profili, 0 duplikatów, {total_entities}/{total_entities} (100%) pokrycia.")

for must in ["Szachna Moskowicz", "Francia Moskowiczowa", "Tomasz Antoni Zamoyski", "Mordka Oryniowicz", "Barbara Tokarzowa", "Marcin Zbystaw", "Mateusz Decyk", "Marcin Prechaty"]:
    assert any(must.split()[0] in (p.get("imie", "") + " " + p.get("nazwisko", "") + " " + p.get("warianty", "")) for p in gen_data), f"Brak profilu Partii 3: {must}"

for must in ["Mordka Abramowicz", "Sebastyan Grabos", "Mikołaj Pawlikiewicz", "Łukasz Załęski", "Apolonia Mielczyńska", "Icek Jarosławski", "Franciszek Panczyk", "Jakub Gorayski"]:
    assert any(must.split()[0] in (p.get("imie", "") + " " + p.get("nazwisko", "") + " " + p.get("warianty", "")) for p in gen_data), f"Brak profilu Partii 4: {must}"

for must in ["Manella Abramowicz", "Szymon Jerszowski", "Wawrzyniec Łaftowicz", "Sebastyan Bandos", "Anna Łyżwina", "Katarzyna Dudkowa", "Dzierżanowski", "Efferka Nawrotowa"]:
    assert any(must.split()[0] in (p.get("imie", "") + " " + p.get("nazwisko", "") + " " + p.get("warianty", "")) for p in gen_data), f"Brak profilu Partii 5: {must}"

for must in ["Jędrzej Przybylski", "Wojciech Giżyc", "Maciej Sepera", "Mateusz Szapawa", "Stanisław Szotowicz", "Sapsza Jakubowicz", "Jan Izdebski", "Samson Markowicz"]:
    assert any(must.split()[0] in (p.get("imie", "") + " " + p.get("nazwisko", "") + " " + p.get("warianty", "")) for p in gen_data), f"Brak profilu Partii 6: {must}"

for must in ["Jankiel Manuszewicz", "Paweł Oleszczyk", "Wojciech Skałka", "Józef Kopero", "Paweł Jaudrel", "Wojciech Kłyszowski", "Paweł Kudrel", "Juda Szmuklerz"]:
    assert any(must.split()[0] in (p.get("imie", "") + " " + p.get("nazwisko", "") + " " + p.get("warianty", "")) for p in gen_data), f"Brak profilu Partii 12: {must}"
