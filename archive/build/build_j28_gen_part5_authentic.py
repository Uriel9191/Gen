#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part5.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#125 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part5.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part4.json", "r", encoding="utf-8") as f:
    part4_gen = json.load(f)

profiles = {}
order = []

for rec in part4_gen:
    key = (rec["nazwisko"], rec["imie"], rec["miejsce"])
    profiles[key] = rec
    order.append(key)


def w(skan, rok, opis, kat):
    return {"skan": skan, "rok": rok, "opis": opis, "kategoria": kat}


def merge_or_add(nazwisko, imie, wariant, miejsce, funkcja, occs):
    key = (nazwisko, imie, miejsce)
    if key in profiles:
        p = profiles[key]
        existing_vars = [x.strip() for x in (p.get("wariant_nazwiska") or "").split(",") if x.strip()]
        for v in [x.strip() for x in (wariant or "").split(",") if x.strip()]:
            if v not in existing_vars:
                existing_vars.append(v)
        p["wariant_nazwiska"] = ", ".join(existing_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja
        existing_pairs = {(o["skan"], o["opis"]) for o in p["wystapienia"]}
        for o in occs:
            if (o["skan"], o["opis"]) not in existing_pairs:
                p["wystapienia"].append(o)
                existing_pairs.add((o["skan"], o["opis"]))
        p["wystapienia"].sort(key=lambda x: (x["skan"], x["rok"]))
        skany_list = sorted({o["skan"] for o in p["wystapienia"]})
        p["skany_list"] = skany_list
        p["skany_roboczo"] = ", ".join(str(s) for s in skany_list)
        lata = sorted({o["rok"] for o in p["wystapienia"]})
        p["zakres_lat"] = f"{lata[0]}–{lata[-1]}" if len(lata) > 1 else str(lata[0])
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        occs_sorted = sorted(occs, key=lambda x: (x["skan"], x["rok"]))
        skany_list = sorted({o["skan"] for o in occs_sorted})
        lata = sorted({o["rok"] for o in occs_sorted})
        lata_str = f"{lata[0]}–{lata[-1]}" if len(lata) > 1 else str(lata[0])
        profiles[key] = {
            "lp": len(order) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": ", ".join(str(s) for s in skany_list),
            "skany_list": skany_list,
            "zakres_lat": lata_str,
            "liczba_wystapien": len(occs_sorted),
            "wystapienia": occs_sorted,
        }
        order.append(key)


# --- Aktualizacje i nowe osoby ze skanów #101-#125 ---
sympla_1728_101 = [
    ("Trzaskawka", "Mikołaj", "Mikołaj Trzaskawka", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Furman", "Błażej", "Błażej Furman", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Pilaszkiewicz", "Grzegorz", "Grzegorz Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin, szafarz", "6 gr + 3 gr"),
    ("Wolakowa", "Wdowa", "Wdowa Wolakowa", "Miasto Kraśnik", "wdowa", "1 zł"),
    ("Zdyb", "Bartosz", "Bartosz Zdyb", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Stolaniak", "Jan", "Jan Stolaniak?", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Jardzyk", "Franek", "Franek Jardzyk", "Miasto Kraśnik", "mieszczanin", "22 gr"),
    ("Kłopotek", "Augustyn", "Augustyn Kłopotek", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Stachowicz", "Błażej", "Błażej Stachowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Łępka", "Michał", "Michał Łępka", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Potęczny", "Wojciech", "Wojciech Potęczny", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Jardzyk", "Jan", "Jan Jardzyk", "Miasto Kraśnik", "mieszczanin", "25 gr"),
    ("Chmurowa", "Kazimierzowa", "Kazimierzowa Chmurowa", "Miasto Kraśnik", "mieszkanka", "9 gr"),
    ("Zdyb", "Augustyn", "Augustyn Zdyb", "Miasto Kraśnik", "mieszczanin", "2 gr"),
    ("Witkowski", "Jakub", "Jakub Witkowski", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Krasowski", "Jakub", "Jakub Krasowski", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Bednarz", "Marcin", "Marcin Bednarz", "Miasto Kraśnik", "mieszczanin", "2 gr"),
    ("Tkaczyk", "Jędrzej", "Jędrzej Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Grządka", "Michał", "Michał Grządka", "Przedmieście Piasek", "przedmieszczanin", "1 zł + 12 gr"),
    ("Antonik", "Bartosz", "Bartosz Antonik", "Przedmieście Piasek", "przedmieszczanin", "2 zł 10 gr"),
    ("Tokarczyk", "Kazimierz", "Kazimierz Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "12 gr + 1 zł 4 gr"),
    ("Ziętak", "Andrzej", "Andrzej Ziętak", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Głowacki", "Adam", "Adam Głowacki", "Przedmieście Piasek", "szafarz", "-"),
    ("Łapka", "Sebastyan", "Sebastyan Łapka", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Jeś", "Matyasz", "Matyasz Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł 4 gr"),
    ("Jeś", "Wawrzyniec", "Wawrzyniec Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Jasiowicz", "Marcin", "Marcin Jasiowicz", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Tokarczyk", "Paweł", "Paweł Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Rymarczyk", "Wawrzyniec", "Wawrzyniec Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Tokarzowa", "Matyaszowa", "Matyaszowa Tokarzowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Tokarczyk", "Szymon", "Szymon Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "6 gr"),
    ("Tokarczyk", "Matyasz", "Matyasz Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "24 gr + 6 gr"),
    ("Sowka", "Sebastyan", "Sebastyan Sowka", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Żak", "Wojciech", "Wojciech Żak, Wojciech Celi?", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Żakowa", "Marcinowa", "Marcinowa Żakowa, Celi?", "Przedmieście Piasek", "przedmieszczanka", "12 gr"),
    ("Nowaczek", "Mikołaj", "Mikołaj Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "24 gr + 12 gr + 6 gr"),
    ("Tokarz", "Wojciech", "Wojciech Tokarz", "Przedmieście Piasek", "przedmieszczanin", "24 gr + 6 gr"),
    ("Mędala", "Bartosz", "Bartosz Mędala", "Przedmieście Piasek", "przedmieszczanin", "1 zł 6 gr"),
    ("Tokarczyk", "Adam", "Adam Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Kęmpa", "Jan", "Jan Kępa", "Przedmieście Piasek", "przedmieszczanin", "1 zł 23 gr"),
    ("Rymarczyk", "Paweł", "Paweł Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 12 gr"),
    ("Jajczyk", "Antoni", "Antoni Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "24 gr"),
    ("Bartoszek", "Sebastyan", "Sebastyan Bartoszek", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Bartoszek", "Kazimierz", "Kazimierz Bartoszek", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Zycha", "Jakub", "Jakub Zycha", "Przedmieście Piasek", "przedmieszczanin", "1 zł 2 gr"),
    ("Żak", "Jan", "Jan Żak, Jan Celi?", "Przedmieście Piasek", "przedmieszczanin", "1 zł 2 gr"),
    ("Decyk", "Stanisław", "Stanisław Decyk", "Przedmieście Zarzecze", "przedmieszczanin, wójt przedmiejski", "4 gr"),
    ("Wiatrek", "Paweł", "Paweł Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr + 6 gr"),
    ("Madejczyk", "Sebastyan", "Sebastyan Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Madejczyk", "Szymon", "Szymon Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Wardęga", "Marcin", "Marcin Wardęga", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Jardzyk", "Wojciech", "Wojciech Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Rodzonek", "Jan", "Jan Rodzonek", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Kieliszek", "Stanisław", "Stanisław Kieliszek", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 6 gr"),
    ("Kęmpka", "Marcin", "Marcin Kępa", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 6 gr"),
    ("Łysak", "Kazimierz", "Kazimierz Łysak", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Pyzik", "Stanisław", "Stanisław Pyzik", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Drąsik", "Wawrzyniec", "Wawrzyniec Drąsik", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Wolak", "Wojciech", "Wojciech Wolak", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Decyk", "Bartosz", "Bartosz Decyk", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Kołton", "Szymon", "Szymon Kołton", "Przedmieście Zarzecze", "przedmieszczanin", "6 gr"),
    ("Rzadkowski", "Bartosz", "Bartosz Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Kuśmierczyk", "Józef", "Józef Kuśmierczyk", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Dubay", "Wojciech", "Wojciech Dubay", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 6 gr"),
    ("Grząka", "Wojciech", "Wojciech Grząka", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1728_101:
    merge_or_add(naz, im, war, miej, funk, [w(101, 1728, f"w sympli z 2 III 1728 r. ({kw})", "Sympla 1728")])

sympla_1728_102 = [
    ("Sadowski", "Andrzej", "Andrzej Sadowski", "Przedmieście Zarzecze", "pisarz miejski", "12 gr"),
    ("Tyrawski", "Tomasz", "Tomasz Tyrawski", "Przedmieście Zarzecze", "przedmieszczanin, exactor", "10 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal, Grzegorz Rycers", "Przedmieście Zarzecze", "kowal", "12 gr"),
    ("Biegayczyk", "Mikołaj", "Mikołaj Biegayczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 6 gr"),
    ("Biegay", "Stanisław", "Stanisław Biegay", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Trayczak", "Tomasz", "Tomasz Trayczak", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Wójcik", "Łukasz", "Łukasz Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr + 24 gr"),
    ("Żak", "Tomasz", "Tomasz Żak, Tomasz Celi?", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr + 12 gr"),
    ("Kępa", "Tomasz", "Tomasz Kępa", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr + 12 gr"),
    ("Janczurek", "Grzegorz", "Grzegorz Janczurek", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr + 6 gr"),
    ("Kudryś", "Paweł", "Paweł Kudryś", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Młynarczyk", "Szymon", "Szymon Młynarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "24 gr"),
    ("Piekarczyk", "Wojciech", "Wojciech Piekarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Szymek", "Andrzej", "Andrzej Szymek", "Przedmieście Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Mikołajek", "Wojciech", "Wojciech Mikołajek?", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Pełonek", "Andrzej", "Andrzej Pełonek", "Przedmieście Góry i Podlesie", "przedmieszczanin", "24 gr"),
    ("Kawka", "Wojciech", "Wojciech Kawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "24 gr"),
    ("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Przedmieście Góry i Podlesie", "przedmieszczanin, exactor", "24 gr"),
    ("Rzadkowski", "Stanisław", "Stanisław Rzadkowski", "Przedmieście Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Grzymkowa", "Wdowa", "Wdowa Grzymkowa", "Przedmieście Góry i Podlesie", "wdowa", "24 gr"),
    ("Prymkowa", "Wdowa", "Wdowa Prymkowa?", "Przedmieście Góry i Podlesie", "wdowa", "12 gr"),
    ("Trayczak", "Jakub", "Jakub Trayczak", "Przedmieście Góry i Podlesie", "przedmieszczanin", "24 gr + 6 gr + 6 gr"),
    ("Zdyb", "Józef", "Józef Zdyb", "Przedmieście Góry i Podlesie", "przedmieszczanin", "12 gr + 12 gr"),
    ("Tomakowa", "Wdowa", "Wdowa Tomakowa", "Przedmieście Góry i Podlesie", "wdowa", "12 gr"),
    ("Połokowicz", "Bartłomiej", "Bartłomiej Połokowicz", "Przedmieście Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Kantor", "Kościelny", "Kantor Kościelny", "Przedmieście Góry i Podlesie", "kantor kościelny", "12 gr"),
    ("Ćwieka", "Marcin Stary", "Marcin Ćwieka Stary", "Przedmieście Góry i Podlesie", "przedmieszczanin", "24 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Ćwieka", "Marcin Młody", "Marcin Ćwieka Młody", "Przedmieście Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Łucak", "Marcin", "Marcin Łucak", "Przedmieście Góry i Podlesie", "przedmieszczanin, wójt przedmiejski", "1 zł"),
    ("Ćwieka", "Jan", "Jan Ćwieka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "24 gr"),
    ("Truskawka", "Matyasz", "Matyasz Truskawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Rymarczyk", "Bartosz", "Bartosz Rymarczyk", "Pod Zamce", "mieszkaniec", "10 gr"),
    ("Stachowicz", "Marcin", "Marcin Stachowicz", "Pod Zamce", "mieszkaniec", "6 gr"),
    ("Kaźmierski", "Kazimierz", "Kazimierz Kaźmierski?", "Pod Zamce", "mieszkaniec", "10 gr"),
    ("Błaszkowicz", "Kazimierz", "Kazimierz Błaszkowicz", "Pod Zamce", "mieszkaniec", "10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1728_102:
    merge_or_add(naz, im, war, miej, funk, [w(102, 1728, f"w sympli z 2 III 1728 r. ({kw})", "Sympla 1728")])

# #103-#125 pozostałe wpisy
merge_or_add("Opatowski", "Stanisław", "Stanisław Opatowski", "Miasto Kraśnik", "szafarz miejski", [
    w(103, 1728, "spłata 25 zł za chałupę Opatowskiego", "Długi miejskie"),
])
merge_or_add("Wilczyński", "Adam", "Adam Wilczyński", "Miasto Kraśnik", "burmistrz", [
    w(103, 1728, "spłata 150 zł długu", "Długi miejskie"),
    w(106, 1730, "podróże do Lublina i Zamościa w sprawie z Proboszczem; obrany radnym (2. miejsce)", "Elekcja Magistratu"),
    w(116, 1733, "obrany radnym (2. miejsce)", "Elekcja Magistratu"),
])
merge_or_add("Pilaszkiewicz", "Wawrzyniec", "Wawrzyniec Pilaszkiewicz", "Miasto Kraśnik", "wójt, burmistrz", [
    w(103, 1728, "spłata 11 zł długu", "Długi miejskie"),
    w(106, 1730, "obrany wójtem miasta Kraśnika; otrzymał 6 zł na dług", "Elekcja Magistratu"),
    w(116, 1733, "ponownie obrany wójtem miasta Kraśnika", "Elekcja Magistratu"),
    w(117, 1733, "wójt zobowiązany do sądów środowych z ławnikami", "Ordynacja miejska"),
])
merge_or_add("Jarosławski", "Icko", "Icko Jarosławski", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(103, 1728, "otrzymał 21 zł prowizji", "Długi miejskie"),
    w(108, 1730, "dług do zapłacenia 33 zł", "Długi miejskie"),
    w(115, 1733, "otrzymał 30 zł 8 gr długu", "Rachunki przedelekcyjne"),
    w(123, 1733, "dług do zapłacenia 29 zł 15 gr", "Długi miejskie"),
])
merge_or_add("Wierzbowski", "Samuel", "Samuel Wierzbowski", "Ordynacja Zamoyska", "komisarz ordynacki", [
    w(103, 1728, "podpisał protokół elekcji z 1728 r.", "Podpis komisarza"),
    w(113, 1730, "podpisał protokół i ordynację z 28 XI 1730 r.", "Podpis komisarza"),
    w(123, 1733, "podpisał protokół z 4 IX 1733 r.", "Podpis komisarza"),
])

merge_or_add("Głowacki", "Adam", "Adam Głowacki", "Przedmieście Piasek", "szafarz, deputat na Trybunał", [
    w(104, 1730, "szafarz, wybrał 16 sympel (1250 zł 25 gr)", "Rachunki przedelekcyjne"),
    w(105, 1730, "pozostało u niego na retentach 73 zł 25,5 gr", "Rachunki przedelekcyjne"),
    w(106, 1730, "obrany deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
    w(107, 1730, "deputat odesłany po przysięgę na kadencję trybunalską", "Ordynacja miejska"),
    w(108, 1730, "retent 73 zł 26 gr do wybrania", "Retenta"),
])
merge_or_add("Tyrawski", "Tomasz", "Tomasz Tyrawski", "Przedmieście Zarzecze", "szafarz, exactor", [
    w(104, 1730, "wybrał 10 sympel (767 zł)", "Rachunki przedelekcyjne"),
    w(105, 1730, "na retentach 74 zł", "Rachunki przedelekcyjne"),
    w(106, 1730, "obrany exakorem ze Stanisławem Sidaczem", "Elekcja Magistratu"),
    w(108, 1730, "retent 74 zł do wybrania", "Retenta"),
    w(114, 1733, "exactor ze Stanisławem Sidaczem (20 sympel, 395 zł 1 gr)", "Rachunki przedelekcyjne"),
    w(122, 1733, "w sympli na Zarzeczu (6 gr)", "Sympla 1733"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Pinkwas Dawidowicz", "Miasto Kraśnik", "arendarz żydowski", [
    w(104, 1730, "pożyczył miastu 94 zł i 100 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "spłaty 62 zł i 100 zł", "Rachunki przedelekcyjne"),
    w(108, 1730, "dług do zapłacenia 7 zł", "Długi miejskie"),
    w(115, 1733, "pożyczył 90 zł, otrzymał 98 zł", "Rachunki przedelekcyjne"),
    w(123, 1733, "dług do zapłacenia 108 zł", "Długi miejskie"),
])
merge_or_add("Boruchowicz", "Leybuś", "Leybuś Boruchowicz, Leybuś Boruch", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(104, 1730, "pożyczył miastu 60 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "spłata 18 zł i 10 zł 24 gr prowizji", "Rachunki przedelekcyjne"),
    w(115, 1733, "otrzymał 58 zł długu", "Rachunki przedelekcyjne"),
])
merge_or_add("Korzenikowy", "Szachna", "Szachna Korzenikowy", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(104, 1730, "pożyczył miastu 236 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 156 zł", "Rachunki przedelekcyjne"),
    w(108, 1730, "dług do zapłacenia 80 zł", "Długi miejskie"),
    w(115, 1733, "pożyczył 72 zł, otrzymał 316 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Rotmistrz", "N.", "JM Pan Rotmistrz", "Kraśnik / Wojsko", "rotmistrz", [
    w(104, 1730, "pożyczył miastu 72 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 39 zł 19 gr", "Rachunki przedelekcyjne"),
    w(108, 1730, "dług do zapłacenia 42 zł", "Długi miejskie"),
    w(115, 1733, "otrzymał 26 zł długu", "Rachunki przedelekcyjne"),
])
merge_or_add("Dawidowicz", "Icko", "Icko Dawidowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(104, 1730, "pożyczył miastu 100 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 100 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Majerowy", "Zięć", "Zięć Majerowy", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(104, 1730, "pożyczył miastu 100 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 100 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Arendarz Stróski", "Eliasz", "Eliasz Arendarz Stróski", "Stróża / Kraśnik", "arendarz stróski", [
    w(104, 1730, "pożyczył miastu 15 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 15 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Jeziorkowski", "N.", "JM Pan Jeziorkowski", "Stróża / Klucz Kraśnicki", "administrator stróski", [
    w(104, 1730, "pożyczył miastu 70 zł", "Rachunki przedelekcyjne"),
    w(105, 1730, "otrzymał 70 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Piziński", "Jakub", "Piziński?, Jakub Piziński?, Biziński?", "Lublin / Kraśnik", "wierzyciel", [
    w(104, 1730, "pożyczył miastu 23 zł 5 gr w Lublinie", "Rachunki przedelekcyjne"),
    w(108, 1730, "dług do zapłacenia 23 zł 5 gr", "Długi miejskie"),
])
merge_or_add("Berko", "Moszkowicz", "Berko Moszkowicz, Berko Żyd", "Miasto Kraśnik", "arendarz Ratusza kraśnickiego", [
    w(104, 1730, "czynsz z Ratusza po 50 zł rocznie = 150 zł", "Rachunki przedelekcyjne"),
    w(109, 1730, "nakaz reparacji Ratusza za wiedzą Magistratu", "Ordynacja miejska"),
])
merge_or_add("Tarachowicz", "N.", "P. Pisarz Tarachowicz?, P. Tarachowicz?", "Zamość / Trybunał", "pisarz Trybunału Zamoyskiego", [
    w(105, 1730, "pensja roczna 25 zł 10 gr (za 2 lata 3 kwartały 66 zł 12,5 gr)", "Rachunki przedelekcyjne"),
    w(115, 1733, "pensja 35 zł jako pisarz Trybunału Zamoyskiego", "Rachunki przedelekcyjne"),
])
merge_or_add("Trzaskawka", "Szymon", "Szymon Trzaskawka", "Miasto Kraśnik", "poborca / mieszkaniec", [
    w(105, 1730, "na retentach 52 zł", "Rachunki przedelekcyjne"),
    w(108, 1730, "retent 52 zł do wybrania", "Retenta"),
])
merge_or_add("Sadowski", "Józef", "Józef Sadowski", "Miasto Kraśnik", "szafarz / poborca", [
    w(105, 1730, "zostało u niego 40 zł 20 gr wybranych pieniędzy", "Rachunki przedelekcyjne"),
    w(108, 1730, "ma oddać 40 zł 20 gr exaktorom", "Retenta"),
])
merge_or_add("Sadowski", "Andrzej", "Andrzej Sadowski", "Miasto Kraśnik", "pisarz miejski, deputat", [
    w(105, 1730, "otrzymał 20 zł jako deputat", "Rachunki przedelekcyjne"),
    w(106, 1730, "obrany pisarzem miejskim", "Elekcja Magistratu"),
    w(116, 1733, "ukarany 2 niedzielami więzienia i 14 grzywnami za niewpisanie uchwał", "Kara sądowa"),
    w(117, 1733, "ponownie obrany pisarzem miejskim", "Elekcja Magistratu"),
])
merge_or_add("Żak", "Jan", "Jan Żak, Jan Celi?, Jan Cegley?", "Przedmieście Piasek", "przedmieszczanin, poborca", [
    w(115, 1733, "reszta 6 zł 24 gr", "Rachunki przedelekcyjne"),
])
merge_or_add("Połokowiczowa", "Adamowa", "Adamowa Połokowiczowa", "Miasto Kraśnik", "wdowa / mieszkanka", [
    w(110, 1730, "w sympli miejskiej (3 gr)", "Sympla 1730"),
    w(121, 1733, "w sympli miejskiej (3 gr)", "Sympla 1733"),
])
merge_or_add("Tokarczykowa", "Adamowa", "Adamowa Tokarczykowa", "Przedmieście Piasek", "wdowa / przedmieszczanka", [
    w(122, 1733, "w sympli na Piasku (liber)", "Sympla 1733"),
])
merge_or_add("Pielaszkiewiczowa", "Grzegorzowa", "Grzegorzowa Pielaszkiewiczowa", "Miasto Kraśnik", "mieszkanka", [
    w(111, 1730, "w sympli miejskiej (6 gr)", "Sympla 1730"),
])
merge_or_add("Kusarczyk", "Jan", "Jan Kusarczyk?", "Miasto Kraśnik", "sługa miejski", [
    w(105, 1730, "otrzymał 12 zł jako sługa miejski", "Rachunki przedelekcyjne"),
])
merge_or_add("Proboszcz Kraśnicki", "JM X.", "JM X. Proboszcz Kraśnicki", "Kraśnik", "proboszcz kraśnicki", [
    w(106, 1730, "proces z miastem w Lublinie i Zamościu", "Expensa"),
    w(109, 1730, "skarga o nieoddawanie dziesięcin przez mieszczan", "Ordynacja miejska"),
    w(115, 1733, "otrzymał 60 zł długu", "Rachunki przedelekcyjne"),
])
merge_or_add("Leśko", "Wojciech", "Wojciech Leśko?", "Miasto Kraśnik", "strażnik miejski", [
    w(106, 1730, "otrzymał 2 zł 20 gr z łaniowego", "Expensa"),
])
merge_or_add("Szankiewicz", "Szymon", "Szymon Szankiewicz", "Miasto Kraśnik", "burmistrz, rezydent", [
    w(106, 1730, "obrany radnym i rezydentem", "Elekcja Magistratu"),
    w(116, 1733, "obrany radnym (1. miejsce)", "Elekcja Magistratu"),
])
merge_or_add("Strzałkowski", "Benedykt", "Benedykt Strzałkowski", "Miasto Kraśnik", "burmistrz / radny", [
    w(106, 1730, "obrany radnym (3. miejsce)", "Elekcja Magistratu"),
    w(116, 1733, "ukarany 2 niedzielami więzienia i 14 grzywnami za zniewagę", "Kara sądowa"),
    w(122, 1733, "w sympli na Podwalu (1 zł)", "Sympla 1733"),
])
merge_or_add("Marszałek", "Szymon", "Szymon Marszałek", "Miasto Kraśnik", "burmistrz / radny", [
    w(106, 1730, "obrany radnym (4. miejsce)", "Elekcja Magistratu"),
    w(116, 1733, "obrany radnym (3. miejsce)", "Elekcja Magistratu"),
])
merge_or_add("Sidacz", "Stanisław", "Stanisław Sidacz", "Na Podwalu", "exactor, mieszkaniec", [
    w(106, 1730, "obrany exakorem z Tomaszem Tyrawskim", "Elekcja Magistratu"),
    w(114, 1733, "exactor z Tyrawskim (20 sympel, 395 zł 1 gr)", "Rachunki przedelekcyjne"),
    w(121, 1733, "w sympli na Podwalu (8 gr)", "Sympla 1733"),
])
merge_or_add("Zamoyski", "Michał Zdzisław", "Michał Zdzisław Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, łowczy koronny", [
    w(107, 1730, "wystawca ordynacji przeciwpożarowej z 28 XI 1730 r.", "Ordynacja miejska"),
])
merge_or_add("Herszkowicz", "Boruch", "Boruch", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(108, 1730, "dług do zapłacenia 42 zł", "Długi miejskie"),
    w(115, 1733, "otrzymał 20 zł długu", "Rachunki przedelekcyjne"),
])
merge_or_add("Syma", "Żydówka", "Syma Żydówka", "Miasto Kraśnik", "wierzycielka żydowska", [
    w(108, 1730, "dług do zapłacenia 10 zł", "Długi miejskie"),
])
merge_or_add("Ożyja", "Starszy Kraśnicki", "Ożyja? Starszy Kraśnicki, Ożyja?", "Miasto Kraśnik", "starszy żydowski kraśnicki", [
    w(108, 1730, "dług do zapłacenia 120 zł", "Długi miejskie"),
    w(115, 1733, "otrzymał 93 zł długu", "Rachunki przedelekcyjne"),
])

# Sympla 1730 (#110-#112) nowi i aktualizacje
sympla_1730_new = [
    ("Kaźmierski", "Balcer", "Balcer Kaźmierski?", "Miasto Kraśnik", "mieszczanin", 110, "10 gr"),
    ("Fiszer", "Jan", "Jan Fiszer?", "Miasto Kraśnik", "kotlarz", 110, "6 gr"),
    ("Kowal", "Franciszek", "Franciszek Kowal", "Miasto Kraśnik", "kowal / mieszczanin", 110, "20 gr"),
    ("Wietrzyk", "Franciszek", "Franciszek Wietrzyk", "Miasto Kraśnik", "mieszczanin", 110, "3 gr + 15 gr"),
    ("Grymuza", "Michał", "Michał Grymuza", "Miasto Kraśnik", "mieszczanin", 110, "10 gr"),
    ("Śmigura", "Andrzej", "Andrzej Śmigura", "Miasto Kraśnik", "mieszczanin", 110, "6 gr"),
    ("Mordejowski", "Jan", "Jan Mordejowski", "Miasto Kraśnik", "mieszczanin", 110, "6 gr"),
    ("Jagiełczyk", "Stanisław", "Stanisław Jagiełczyk?", "Miasto Kraśnik", "mieszczanin", 110, "10 gr"),
    ("Chudzikowa", "Janowa", "Janowa Chudzikowa", "Miasto Kraśnik", "mieszkanka", 110, "10 gr"),
    ("Młynarka", "Wdowa", "Młynarka Wdowa", "Miasto Kraśnik", "wdowa", 110, "10 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", 110, "3 gr"),
    ("Pełon", "Franciszek", "Franciszek Pełon?", "Miasto Kraśnik", "mieszczanin", 110, "10 gr"),
    ("Dominik", "z Chałupki", "Dominik z Chałupki, Dominik", "Miasto Kraśnik", "mieszczanin", 110, "3 gr"),
    ("Piatkowski", "Jan", "Jan Piatkowski?", "Miasto Kraśnik", "mieszczanin", 110, "12 gr"),
    ("Rusakowa", "Wojciechowa", "Wojciechowa Rusakowa?", "Miasto Kraśnik", "mieszkanka", 110, "3 gr"),
    ("Rzadkowski", "Mikołaj", "Mikołaj Rzadkowski", "Miasto Kraśnik", "mieszczanin", 111, "4 gr"),
    ("Godowski", "Józef", "Józef Godowski?", "Miasto Kraśnik", "mieszczanin", 111, "1 zł 6 gr"),
    ("Węgorkiewicz", "Jakub", "Jakub Węgorkiewicz, Jakub Węgorek", "Miasto Kraśnik", "mieszczanin", 111, "18 gr"),
    ("Potęczna", "Wdowa", "Wdowa Potęczna", "Miasto Kraśnik", "wdowa", 111, "2 gr"),
    ("Frankowicz", "Wojciech", "Wojciech Frankowicz", "Miasto Kraśnik", "mieszczanin", 111, "12 gr"),
    ("Ruga", "Matyasz", "Matyasz Ruga?", "Miasto Kraśnik", "mieszczanin", 111, "4 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", 111, "10 gr"),
    ("Taraszek", "Matyasz", "Matyasz Taraszek", "Przedmieście Piasek", "przedmieszczanin", 111, "8 gr"),
    ("Flisiak", "Stanisław", "Stanisław Flisiak", "Przedmieście Piasek", "przedmieszczanin", 111, "6 gr"),
    ("Łaganka", "Jan", "Jan Łaganka?", "Przedmieście Piasek", "przedmieszczanin", 111, "12 gr"),
    ("Tkacz", "Matyasz", "Matyasz Tkacz", "Przedmieście Piasek", "przedmieszczanin", 111, "20 gr"),
    ("Bartoszowa", "Wdowa", "Wdowa Bartoszowa", "Przedmieście Piasek", "wdowa", 111, "10 gr"),
    ("Gniebienny", "Młynarz", "Młynarz Gniebienny?", "Przedmieście Piasek", "młynarz", 111, "12 gr"),
    ("Rymarzowa", "Pawłowa", "Pawłowa Rymarzowa", "Przedmieście Piasek", "wdowa", 111, "27 gr"),
    ("Wardężyna", "Wdowa", "Wdowa Wardężyna", "Przedmieście Zarzecze", "wdowa", 111, "18 gr"),
    ("Rodzonek", "Piotr", "Piotr Rodzonek", "Przedmieście Zarzecze", "przedmieszczanin", 111, "20 gr"),
    ("Olechowski", "Józef", "Józef Olechowski", "Przedmieście Zarzecze", "przedmieszczanin", 111, "12 gr"),
    ("Dubay", "Tomasz", "Tomasz Dubay", "Przedmieście Zarzecze", "przedmieszczanin", 112, "1 zł 6 gr"),
    ("Trayczak", "Bartosz", "Bartosz Trayczak", "Przedmieście Zarzecze", "przedmieszczanin", 112, "16 gr"),
    ("Biegayczyk", "Paweł", "Paweł Biegayczyk", "Przedmieście Zarzecze", "przedmieszczanin", 112, "24 gr"),
    ("Truskawka", "Walek", "Walek Truskawka?", "Przedmieście Zarzecze", "przedmieszczanin", 112, "12 gr"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Zarzecze", "przedmieszczanin", 112, "12 gr"),
    ("Pazowski", "Józef", "Józef Pazowski?", "Przedmieście Góry i Podlesie", "przedmieszczanin", 112, "6 gr"),
]
for naz, im, war, miej, funk, sk, kw in sympla_1730_new:
    merge_or_add(naz, im, war, miej, funk, [w(sk, 1730, f"w regestrze symplowym z 28 XI 1730 r. ({kw})", "Sympla 1730")])

merge_or_add("Mager", "Żyd", "Mager Żyd", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(113, 1730, "dług miasta 26 zł do zapłacenia ze składek", "Ordynacja"),
])
merge_or_add("Żochowski", "Jan", "Jan Żochowski", "Ordynacja Zamoyska", "komisarz ordynacki", [
    w(113, 1730, "podpisał protokół i ugodę z Konwentem Kraśnickim (28 XI 1730)", "Podpis komisarza"),
])

merge_or_add("Łucak", "Marcin", "Marcin Łucak", "Przedmieście Góry i Podlesie", "wójt przedmiejski, poborca", [
    w(115, 1733, "wybrał 10 sympel (103 zł 20 gr)", "Rachunki przedelekcyjne"),
    w(123, 1733, "wójt w sympli z Gór i Podlesia", "Sympla 1733"),
])
merge_or_add("Ickówna", "N.", "Ickówna", "Miasto Kraśnik", "wierzycielka żydowska", [
    w(115, 1733, "otrzymała 14 zł długu", "Rachunki przedelekcyjne"),
])
merge_or_add("Zdybowicz", "Jędrzej", "Jędrzej Zdybowicz", "Miasto Kraśnik", "burmistrz / radny", [
    w(116, 1733, "obrany radnym (4. miejsce)", "Elekcja Magistratu"),
    w(121, 1733, "burmistrz w sympli na Podwalu", "Sympla 1733"),
])
merge_or_add("Okoniewicz", "Mikołaj", "Mikołaj Okoniewicz, Mikołaj Okoń", "Na Podwalu", "deputat na Trybunał Zamoyski", [
    w(117, 1733, "obrany deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
    w(121, 1733, "deputat w sympli na Podwalu", "Sympla 1733"),
])
merge_or_add("Grzymek", "Mikołaj", "Mikołaj Grzymek", "Miasto Kraśnik", "szafarz, poborca", [
    w(117, 1733, "obrany szafarzem miejskim z Grzegorzem Pilaszkiewiczem", "Elekcja Magistratu"),
    w(125, 1737, "poborca z lat 1733–1737 (1257 zł + 197 zł + 597 zł)", "Rachunki przedelekcyjne"),
])
merge_or_add("Wigdorowicz", "Saulek", "Saulek Wigdorowicz", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(120, 1733, "nakaz zburzenia komina w jego izbie na piętrze pod karą 100 grzywien", "Ordynacja miejska"),
])

# Sympla 1733 (#121-#123) nowi
sympla_1733_new = [
    ("Młynarz", "Stanisław", "Stanisław Młynarz", "Na Podwalu", "młynarz", 121, "-"),
    ("Pruga", "Matyasz", "Matyasz Pruga?", "Na Podwalu", "mieszkaniec", 121, "9 gr"),
    ("Rokicka", "Kazimierzowa", "Kazimierzowa Rokicka?", "Na Podwalu", "mieszkanka", 121, "4 gr"),
    ("Latoszewicz", "Matyasz", "Matyasz Latoszewicz", "Na Podwalu", "mieszkaniec", 121, "7 gr"),
    ("Posuniak", "Adam", "Adam Posuniak", "Na Podwalu", "mieszkaniec", 121, "6 gr + 2 gr"),
    ("Solecka", "Wdowa", "Wdowa Solecka", "Na Podwalu", "wdowa", 121, "6 gr"),
    ("Kępy", "Synowie Jana", "Synowie Jana Kępy", "Na Podwalu", "mieszkańcy", 122, "6 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Na Podwalu", "mieszkaniec", 122, "4 gr"),
    ("Pilaszkiewicz", "Kazimierz", "Kazimierz Pilaszkiewicz", "Na Podwalu", "mieszkaniec", 122, "6 gr"),
    ("Szulczyński", "Antoni", "Antoni Szulczyński", "Na Podwalu", "mieszkaniec", 122, "15 gr"),
    ("Chmielowiczowa", "Wdowa", "Wdowa Chmielowiczowa", "Na Podwalu", "wdowa", 122, "2 gr"),
    ("Frankowicz", "Jan", "Jan Frankowicz", "Na Podwalu", "mieszkaniec", 122, "10 gr"),
    ("Wolak", "Stach", "Stach Wolak", "Przedmieście Piasek", "przedmieszczanin", 122, "1 zł 10 gr"),
    ("Głowacka", "Adamowa", "Adamowa Głowacka", "Przedmieście Piasek", "mieszkanka", 122, "12 gr"),
    ("Łapina", "Wdowa", "Wdowa Łapina", "Przedmieście Piasek", "wdowa", 122, "1 zł 5 gr"),
    ("Jeś", "Maryasz", "Maryasz Jeś", "Przedmieście Piasek", "przedmieszczanin", 122, "24 gr"),
    ("Wdowa", "Matyaszowa", "Matyaszowa Wdowa", "Przedmieście Piasek", "wdowa", 122, "20 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "młynarz", 122, "12 gr"),
    ("Rymarczyk", "Jędrzej", "Jędrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", 122, "12 gr"),
    ("Kołtonek", "Szymon", "Szymon Kołtonek", "Przedmieście Zarzecze", "przedmieszczanin", 122, "1 zł"),
    ("Pyzik", "Wojciech", "Wojciech Pyzik", "Przedmieście Zarzecze", "przedmieszczanin", 122, "6 gr"),
    ("Janczurkowy", "Walek Zięć", "Walek Zięć Janczurkowy", "Przedmieście Zarzecze", "przedmieszczanin", 123, "18 gr"),
    ("Michoł", "Wojciech", "Wojciech Michoł?", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "20 gr"),
    ("Strażniczek", "Matyasz", "Matyasz Strażniczek", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "12 gr"),
    ("Kępka", "Paweł", "Paweł Kępka", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "6 gr"),
    ("Wolak", "Michał", "Michał Wolak", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "18 gr (z Piotrem)"),
    ("Wolak", "Piotr", "Piotr Wolak", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "18 gr (z Michałem)"),
    ("Jedynacz", "Błażej", "Błażej Jedynacz?", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "10 gr"),
    ("Żakowski", "Wojciech", "Wojciech Żakowski?", "Przedmieście Góry i Podlesie", "przedmieszczanin (budujący)", 123, "-"),
    ("Rochla", "z Niwki", "Rochla z Niwki", "Przedmieście Góry i Podlesie", "mieszkanka", 123, "6 gr"),
    ("Wilgocki", "Antoni", "Antoni Wilgocki", "Przedmieście Góry i Podlesie", "przedmieszczanin", 123, "9 gr"),
]
for naz, im, war, miej, funk, sk, kw in sympla_1733_new:
    merge_or_add(naz, im, war, miej, funk, [w(sk, 1733, f"w sympli z 4 IX 1733 r. ({kw})", "Sympla 1733")])

merge_or_add("Giżyński", "Jakub", "Jakub Giżyński", "Miasto Kraśnik", "wierzyciel", [
    w(123, 1733, "dług do zapłacenia 25 zł 5 gr", "Długi miejskie"),
])
merge_or_add("Chemiowy", "Zięć", "Zięć Chemiowy?", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(123, 1733, "dług do zapłacenia 17 zł 15 gr", "Długi miejskie"),
])
merge_or_add("Borzęcki", "N.", "JM Pan Borzęcki", "Ordynacja Zamoyska / Skarb", "poborca / oficjalista skarbowy", [
    w(123, 1733, "odbiorca 60 zł długu skarbowego z pieniędzy solnych", "Długi miejskie"),
])
merge_or_add("Leyzor", "N.", "Leyzor", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(123, 1733, "dawny dług do wyrachowania przez Magistrat", "Długi miejskie"),
])
merge_or_add("Zamoyski", "Tomasz Antoni", "Tomasz Antoni Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, starosta płoskirowski", [
    w(124, 1737, "wystawca komisji elekcyjnej z 17 XII 1737 r.", "Elekcja / Prolog"),
])
merge_or_add("Bartoszek", "Sebastyan", "Sebastyan Bartoszek", "Przedmieście Piasek", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (488 zł 27 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Wiatrek", "Paweł", "Paweł Wiatrek", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (538 zł 10 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Przedmieście Góry i Podlesie", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (861 zł 29 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Zdyb", "Józef", "Józef Zdyb", "Przedmieście Góry i Podlesie", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (303 zł 26 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Tokarczyk", "Kazimierz", "Kazimierz Tokarczyk", "Przedmieście Piasek", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (221 zł 4 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Decyk", "Stanisław", "Stanisław Decyk", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (167 zł 5 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Kieliszek", "Stanisław", "Stanisław Kieliszek", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (204 zł 3 gr)", "Rachunki przedelekcyjne"),
])
merge_or_add("Rzadkowski", "Bartosz", "Bartosz Rzadkowski", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(125, 1737, "poborca z lat 1733–1737 (198 zł 22 gr)", "Rachunki przedelekcyjne"),
])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..125
vocab = set()
for p in gen_list:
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

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part5.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part5.json", "w", encoding="utf-8") as f:
    json.dump(gen_list, f, ensure_ascii=False, indent=2)

with open("/home/ubuntu/workspace/Gen/krasnik_j28_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp",
        "Nazwisko",
        "Imię",
        "Miejsce",
        "Funkcja społeczna / zawód",
        "Skany źródłowe",
        "Zakres lat",
        "Liczba wzmianek",
        "Warianty nazwiska",
    ])
    for p in gen_list:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j28_part5.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–5: {total_tokens}/{total_tokens} (100%).")
