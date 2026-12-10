#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part8.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#200 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part8.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part7.json", "r", encoding="utf-8") as f:
    part7_gen = json.load(f)

profiles = {}
order = []

for rec in part7_gen:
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


# --- Rachunki, elekcje i dekrety z lat 1746–1750 (#176-#198) ---
merge_or_add("Zultowski", "P.", "Zultowski", "Kraśnik (okolice)", "urzędnik / poseł", [
    w(179, 1749, "wydatek 2 zł 4 gr w drodze do granicy", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Pikusinski", "P.", "Pikusinski", "Kraśnik (okolice)", "urzędnik / przyjezdny", [
    w(179, 1749, "wydatek 3 zł 20 gr podczas pobytu w Kraśniku", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Kołubowski", "P.", "Kołubowski?", "Kraśnik (okolice)", "odbiorca honorarium", [
    w(179, 1749, "honorarium 16 gr", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Deputat", "Trybunalski", "Deputat Trybunalski", "Miasto Kraśnik", "deputat na Trybunał Zamojski", [
    w(179, 1749, "opłata 138 zł 9 gr", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Deputat", "Pogłówniany", "Deputat Pogłówniany", "Miasto Kraśnik", "deputat do Lublina", [
    w(179, 1749, "honorarium 42 zł 20 gr", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Żydówka", "Czarna", "Czarna Żydówka, Żydówka Czarna", "Miasto Kraśnik (gmina żydowska)", "wierzycielka", [
    w(180, 1749, "spłata długu za ciąg (4 zł 24 gr)", "Rachunki skarbowe 1746–1749"),
    w(194, 1750, "spłata dawnego długu (3 zł 29 gr)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Berkowa", "Wdowa", "Wdowa Berkowa", "Miasto Kraśnik (gmina żydowska)", "wierzycielka", [
    w(180, 1749, "spłata długu (3 zł)", "Rachunki skarbowe 1746–1749"),
])
merge_or_add("Abrahamowicz", "Berko", "Berko Abrahamowicz", "Miasto Kraśnik (gmina żydowska)", "arendarz, wierzyciel", [
    w(180, 1749, "wypłata 234 zł", "Rachunki skarbowe 1746–1749"),
    w(194, 1750, "spłata dawnego długu (25 zł 20 gr)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Pilaszkiewicz", "Jan", "Jan Pilaszkiewicz", "Miasto Kraśnik", "poborca symplowy", [
    w(181, 1749, "poborca z Szymonem Rzeszowskim (1746–1747)", "Retenta symplów 1746–1748"),
])
merge_or_add("Słomkowski", "Kazimierz", "Kazimierz Słomkowski", "Miasto Kraśnik", "poborca, szafarz, mieszczanin", [
    w(181, 1749, "poborca w 1748 r.", "Retenta symplów 1746–1748"),
    w(182, 1749, "retenta pogłówniane 1748 r.", "Retenta pogłównego i bilans 1749"),
    w(188, 1749, "Sympla 1749 (Szafarz)", "Sympla 1749"),
    w(195, 1750, "retenta z W. Frankiewiczem 1749–1750", "Retenta symplów i pogłównego 1750"),
    w(199, 1750, "Sympla 1750 (1 zł 10 gr)", "Sympla 1750"),
])
merge_or_add("Frankiewicz", "Wojciech", "Wojciech Frankiewicz", "Miasto Kraśnik", "poborca, szafarz miejski", [
    w(181, 1749, "poborca w 1748 r.", "Retenta symplów 1746–1748"),
    w(182, 1749, "retenta pogłówniane 1748 r.", "Retenta pogłównego i bilans 1749"),
    w(188, 1749, "Sympla 1749 (Szafarz)", "Sympla 1749"),
    w(195, 1750, "retenta z K. Słomkowskim 1749–1750", "Retenta symplów i pogłównego 1750"),
    w(199, 1750, "Sympla 1750 (Szafarz)", "Sympla 1750"),
])
merge_or_add("Wilczek", "Antoni", "Antoni Wilczek", "Góry i Podlesie", "poborca przedmiejski", [
    w(181, 1749, "retenta symplowe 1748 r. (17 zł 15 gr, 40 zł 6 gr)", "Retenta symplów 1746–1748"),
    w(182, 1749, "retenta pogłówniane 1748 r.", "Retenta pogłównego i bilans 1749"),
    w(190, 1749, "Sympla 1749 (1 zł 3 gr)", "Sympla 1749"),
])
merge_or_add("Marszałek", "Szymon", "Szymon Marszałkowski", "Miasto Kraśnik", "wójt, radziecki", [
    w(183, 1749, "obrany wójtem (11 II 1749)", "Elekcja Magistratu 11 II 1749"),
    w(196, 1750, "obrany radzieckim (26 IX 1750)", "Elekcja Magistratu 26 IX 1750"),
])
merge_or_add("Skarbowy", "Pisarz", "Pisarz Skarbowy", "Ordynacja Zamojska", "pisarz skarbowy", [
    w(193, 1750, "rewizja pól (48 zł 16 gr 2 szel.)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Szmulowa", "Żydówka", "Szmulowa Żydówka", "Miasto Kraśnik (gmina żydowska)", "wierzycielka", [
    w(194, 1750, "spłata dawnego długu (4 zł 26 gr)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Eliaszowa", "Żydówka", "Eliaszowa Żydówka", "Miasto Kraśnik (gmina żydowska)", "wierzycielka", [
    w(194, 1750, "spłata dawnego długu (25 zł 1 gr)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Młynarczyk", "Tomek", "Tomek Młynarczyk", "Góry i Podlesie", "poborca przedmiejski", [
    w(195, 1750, "retenta symplowe i pogłówniane 1749–1750", "Retenta symplów i pogłównego 1750"),
])
merge_or_add("Sadowski", "Andrzej", "Andrzej Sadowski, Pisarz (Andrzej Sadowski)", "Miasto Kraśnik", "pisarz miejski", [
    w(183, 1749, "obrany pisarzem miejskim (11 II 1749)", "Elekcja Magistratu 11 II 1749"),
    w(186, 1749, "weryfikacja rachunków pisarza", "Ordynacja komisarska 11 II 1749"),
])
merge_or_add("Trybunału Zamojskiego", "Pisarz", "Pisarz Trybunału Zamojskiego, Pisarz Trybunału", "Zamość", "pisarz Trybunału", [
    w(180, 1749, "podbytnon Pana Pisarza Trybunału (2 zł 16 gr)", "Rachunki skarbowe 1746–1749"),
    w(193, 1750, "solarium pro A. 1749 (13 zł 20 gr)", "Rachunki skarbowe 1749–1750"),
])
merge_or_add("Janicki", "Antoni", "Antoni Janicki", "Miasto Kraśnik", "pisarz miejski (zastępca, szlachcic)", [
    w(196, 1750, "obligowany na pisarstwo w braku pisarza przysięgłego (26 IX 1750)", "Elekcja Magistratu 26 IX 1750"),
    w(198, 1750, "wyznaczenie pensji 10 zł kwartalnie", "Ordynacja i nota o cenie żyta 1750"),
])
merge_or_add("Jorgiel", "Walenty", "Walenty Jorgiel", "Kraśnik (przedmieście)", "majster kunsztu stolarskiego", [
    w(198, 1750, "oczyszczenie z zarzutów wójta Sz. Szankiewicza pod winą 30 grzywien", "Ordynacja i nota o cenie żyta 1750"),
])

# --- Sympla 1749 (#188-#190) ---
sympla_1749_188 = [
    ("Kosidło", "Franciszek", "Franciszek Kosidło", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Firzer", "Jan", "Jan Firzer", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Zanieski", "Antoni", "Antoni Zanieski", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Wolakowa", "Wdowa", "Wolakowa wdowa, Wdowa Wolakowa", "Miasto Kraśnik", "wdowa", "5 gr"),
    ("Ślusarz", "Jakub", "Jakub Ślusarz", "Miasto Kraśnik", "mieszczanin, ślusarz", "16 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "14 gr"),
    ("Przecławski", "Jan", "Jan Przecławski", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Morel", "Jan", "Jan Morel", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Latosiewicz", "Maciej", "Maciej Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Zdybik", "Antoni", "Antoni Zdybik", "Miasto Kraśnik", "mieszczanin", "22 gr"),
    ("Latosiewiczowa", "Wdowa", "Latosiewiczowa wdowa, Wdowa Latosiewiczowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Łożoniak", "Adam", "Adam Łożoniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Krzękowski", "Łukasz", "Łukasz Krzękowski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Łożoniak", "Wawrzyniec", "Wawrzyniec Łożoniak", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Okoń", "Jan", "Jan Okoń", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Stachowicz", "Wojciech", "Wojciech Stachowicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Kwiatkowski", "Marcin", "Marcin Kwiatkowski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Łożoniak", "Michał", "Michał Łożoniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Młynarski", "Kazimierz", "Kazimierz Młynarski", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Barankiewicz", "Kazimierz", "Kazimierz Barankiewicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Tokarski", "Kazimierz", "Kazimierz Tokarski", "Miasto Kraśnik", "mieszczanin, szafarz", "18 gr"),
    ("Wilczek", "Wojciech", "Wojciech Wilczek, Wojciech Wilk", "Miasto Kraśnik", "mieszczanin", "27 gr"),
    ("Barankiewicz", "Franciszek", "Franciszek Barankiewicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Połokowicz", "Antoni", "Antoni Połokowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kępa", "Antoni", "Antoni Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł 20 gr"),
    ("Kępa", "Jan", "Jan Kępa", "Miasto Kraśnik", "mieszczanin", "27 gr"),
    ("Puczyńska", "Wdowa", "Puczyńska wdowa", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Lachoniowa", "Wdowa", "Wdowa Lachoniowa", "Miasto Kraśnik", "wdowa", "8 gr"),
    ("Boguła", "Jędrzej", "Jędrzej Boguła", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Kacimirski", "Balcer", "Balcer Kacimirski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Pilaszkiewicz", "Kazimierz", "Kazimierz Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Chmurowiczowa", "Wdowa", "Wdowa Chmurowiczowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Macąb", "Łukasz", "Łukasz Macąb", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Jardzykowa", "Janowa", "Janowa Jardzykowa", "Miasto Kraśnik", "mieszkanka", "18 gr"),
    ("Keykowa", "Jędrzejowa", "Jędrzejowa Keykowa", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Morel", "Marcin", "Marcin Morel", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Fiałkowicz", "Jan", "Jan Fiałkowicz", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Radziwiłowa", "Józefowa", "Józefowa Radziwiłowa", "Miasto Kraśnik", "mieszkanka", "12 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Wolak", "Stanisław", "Stanisław Wolak", "Przedmieście Piasek", "przedmieszczanin", "1 zł 13 gr"),
    ("Antonikowa", "Wdowa", "Antonikowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Kilianek", "Piotr", "Piotr Kilianek", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Bieniek", "Paweł", "Paweł Bieniek", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Łapka", "Bartłomiej", "Bartłomiej Łapka", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Rymarczyk", "Matyasz", "Matyasz Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "23 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1749_188:
    merge_or_add(naz, im, war, miej, funk, [w(188, 1749, f"Sympla 1749 ({kw})", "Sympla 1749")])

sympla_1749_189 = [
    ("Jeś", "Wawrzyniec", "Wawrzyniec Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł 3 gr"),
    ("Jeś", "Jędrzej", "Jędrzej Jeś", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Nowak", "Tomasz", "Tomasz Nowak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Pyzik", "Antoni", "Antoni Pyzik", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Tokarczyk", "Jędrzej", "Jędrzej Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Taraszkiewicz", "Maciej", "Maciej Taraszkiewicz", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Tokarczyk", "Wojciech", "Wojciech Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 6 gr"),
    ("Laganka", "Jan", "Jan Laganka", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "29 gr"),
    ("Czelej", "Maciej", "Maciej Czelej", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Ćwieka", "Wojciech", "Wojciech Ćwieka", "Przedmieście Piasek", "przedmieszczanin", "14 gr"),
    ("Tokarczykowa", "Pawłowa", "Pawłowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Wiatrkowa", "Wdowa", "Wdowa Wiatrkowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Drąg", "Wojciech", "Wojciech Drąg", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "przedmieszczanin, młynarz", "22 gr"),
    ("Pełka", "Łukasz", "Łukasz Pełka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Tokarczyk", "Piotr", "Piotr Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Tokarczykowa", "Kazimierzowa", "Kazimierzowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "20 gr"),
    ("Rępniak", "Błażej", "Błażej Rępniak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Jajczyk", "Marcin", "Marcin Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Jajczyk", "Jędrzej", "Jędrzej Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Garczyński", "Jan", "Jan Garczyński", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Pyzik", "Jakub", "Jakub Pyzik", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Troyczak", "Wojciech", "Wojciech Troyczak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Troyczak", "Józef", "Józef Troyczak", "Przedmieście Piasek", "przedmieszczanin", "24 gr"),
    ("Decykowa", "Wdowa", "Decykowa wdowa, Wdowa Decykowa", "Przedmieście Zarzecze", "wdowa", "5 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Wiatrek", "Jan", "Jan Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Tokarczykowa", "Adamowa", "Adamowa Tokarczykowa", "Przedmieście Zarzecze", "mieszkanka", "10 gr"),
    ("Madejczyk", "Marcin", "Marcin Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Starobrat", "Wawrzyniec", "Wawrzyniec Starobrat", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Rachoń", "Tomasz", "Tomasz Rachoń", "Przedmieście Zarzecze", "przedmieszczanin (pogorzelec)", "15 gr"),
    ("Ćwieka", "Kazimierz", "Kazimierz Ćwieka", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Marzec", "Szymon", "Szymon Marzec", "Przedmieście Zarzecze", "przedmieszczanin (z matką)", "24 gr"),
    ("Rodzenkowa", "Wdowa", "Rodzenkowa wdowa, Wdowa Rodzenkowa", "Przedmieście Zarzecze", "wdowa", "15 gr"),
    ("Kilianek", "Stanisław", "Stanisław Kilianek", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Rodzenek", "Piotr", "Piotr Rodzenek", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 12 gr"),
    ("Piotrowczyk", "Maciej", "Maciej Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Politanski", "Jan", "Jan Politanski", "Przedmieście Zarzecze", "przedmieszczanin", "23 gr"),
    ("Kozak", "Sebastyan", "Sebastyan Kozak, Sobek Kozak", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rymarczyk", "Jędrzej", "Jędrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Rymarczyk", "Marcin", "Marcin Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Laska", "Józef", "Józef Laska", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rzadkowski", "Jędrzej", "Jędrzej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Łysakowa", "Kazimierzowa", "Kazimierzowa Łysakowa", "Przedmieście Zarzecze", "mieszkanka", "15 gr"),
    ("Dubajowa", "Wdowa", "Dubajowa wdowa", "Przedmieście Zarzecze", "wdowa", "20 gr"),
    ("Dubajczyk", "Sebastyan", "Sebastyan Dubajczyk, Sobek Dubajczyk", "Przedmieście Zarzecze", "przedmieszczanin", "5 gr"),
    ("Grzączyna", "Wdowa", "Grzączyna wdowa, Wdowa Grzączyna", "Przedmieście Zarzecze", "wdowa", "12 gr"),
    ("Grządka", "Grzegorz", "Grzegorz Grządka", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal", "Przedmieście Zarzecze", "przedmieszczanin", "14 gr"),
    ("Piorkowski", "Sebastyan", "Sebastyan Piorkowski", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Biegaj", "Paweł", "Paweł Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 8 gr"),
    ("Wójcik", "Stanisław", "Stanisław Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1749_189:
    merge_or_add(naz, im, war, miej, funk, [w(189, 1749, f"Sympla 1749 ({kw})", "Sympla 1749")])

sympla_1749_190 = [
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Kępa", "Wojciech", "Wojciech Kępa", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Koza", "Marcin", "Marcin Koza", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Orzuss", "Jan", "Jan Orzuss", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Młynarczyk", "Maciej", "Maciej Młynarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Piotrowczyk", "Stanisław", "Stanisław Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Michot", "Wojciech", "Wojciech Michot", "Góry i Podlesie", "przedmieszczanin", "18 gr"),
    ("Kępa", "Tomasz", "Tomasz Kępa", "Góry i Podlesie", "przedmieszczanin", "1 zł 18 gr"),
    ("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Góry i Podlesie", "wójt przedmiejski", "-"),
    ("Rzadkowski", "Jakub", "Jakub Rzadkowski", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Troyczak", "Antoni", "Antoni Troyczak", "Góry i Podlesie", "przedmieszczanin", "1 zł 10 gr"),
    ("Strażniczek", "Maciej", "Maciej Strażniczek", "Góry i Podlesie", "przedmieszczanin", "23 gr"),
    ("Szubattowski", "Jan", "Jan Szubattowski", "Góry i Podlesie", "przedmieszczanin", "16 gr"),
    ("Rupak", "Krzysztof", "Krzysztof Rupak", "Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Kusakowa", "Wdowa", "Wdowa Kusakowa", "Góry i Podlesie", "wdowa", "10 gr"),
    ("Latosiewicz", "Jakub", "Jakub Latosiewicz", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Gąska", "Józef", "Józef Gąska", "Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Zdyb", "Bartłomiej", "Bartłomiej Zdyb", "Góry i Podlesie", "przedmieszczanin", "8 gr"),
    ("Ćwieka", "Jan", "Jan Ćwieka", "Góry i Podlesie", "przedmieszczanin", "1 zł 18 gr"),
    ("Wilczek", "Maciej", "Maciej Wilczek", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Góry i Podlesie", "przedmieszczanin", "8 gr"),
    ("Zimniak", "Jakub", "Jakub Zimniak", "Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Furman", "Błażej", "Błażej Furman", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Kawka", "Mikołaj", "Mikołaj Kawka", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Świetlińska", "Wdowa", "Wdowa Świetlińska", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Bus", "Wojciech", "Wojciech Bus", "Góry i Podlesie", "przedmieszczanin", "1 zł 3 gr"),
    ("Ćwieka", "Marcin", "Marcin Ćwieka", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Koza", "Józef", "Józef Koza", "Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Rzeszowski", "Szymon", "Szymon Rzeszowski", "Góry i Podlesie", "przedmieszczanin", "8 gr"),
    ("Zakoński", "Wojciech", "Wojciech Zakoński", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Bogucina", "Wdowa", "Wdowa Bogucina", "Góry i Podlesie", "wdowa", "6 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Krzywiński", "Jan", "Jan Krzywiński", "Góry i Podlesie", "przedmieszczanin", "12 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1749_190:
    merge_or_add(naz, im, war, miej, funk, [w(190, 1749, f"Sympla 1749 ({kw})", "Sympla 1749")])

# --- Sympla 1750 (#199-#200) ---
sympla_1750_199 = [
    ("Kosidło", "Franciszek", "Franciszek Kosidło", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Firzer", "Jan", "Jan Firzer", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Zanieski", "Antoni", "Antoni Zanieski", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Wolakowa", "Wdowa", "Wdowa Wolakowa", "Miasto Kraśnik", "wdowa", "5 gr"),
    ("Ślusarz", "Jakub", "Jakub Ślusarz", "Miasto Kraśnik", "mieszczanin, ślusarz", "12 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "14 gr"),
    ("Przecławski", "Jan", "Jan Przecławski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Morel", "Jan", "Jan Morel", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Latosiewicz", "Maciej", "Maciej Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Latosiewiczowa", "Wdowa", "Wdowa Latosiewiczowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Łożoniak", "Adam", "Adam Łożoniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Krzękowski", "Łukasz", "Łukasz Krzękowski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Łożoniak", "Wawrzyniec", "Wawrzyniec Łożoniak", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Okoń", "Jan", "Jan Okoń", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Stachowicz", "Wojciech", "Wojciech Stachowicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Kwiatkowski", "Marcin", "Marcin Kwiatkowski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Łożoniak", "Michał", "Michał Łożoniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Młynarski", "Kazimierz", "Kazimierz Młynarski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Barankiewicz", "Franciszek", "Franciszek Barankiewicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Połokowicz", "Antoni", "Antoni Połokowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kępa", "Antoni", "Antoni Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł 20 gr"),
    ("Kępa", "Jan", "Jan Kępa", "Miasto Kraśnik", "mieszczanin", "29 gr"),
    ("Zayda", "Adam", "Adam Zayda", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Puczyńska", "Wdowa", "Puczyńska wdowa", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Lachoniowa", "Wdowa", "Wdowa Lachoniowa", "Miasto Kraśnik", "wdowa", "8 gr"),
    ("Boguła", "Jędrzej", "Jędrzej Boguła", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Kacimirski", "Balcer", "Balcer Kacimirski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Pilaszkiewicz", "Kazimierz", "Kazimierz Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Chmurowiczowa", "Wdowa", "Wdowa Chmurowiczowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Macąb", "Łukasz", "Łukasz Macąb", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Panczyk", "Franciszek", "Franciszek Panczyk", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Połokowicz", "Andrzej", "Andrzej Połokowicz", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Jardzykowa", "Janowa", "Janowa Jardzykowa", "Miasto Kraśnik", "mieszkanka", "18 gr"),
    ("Keykowa", "Jędrzejowa", "Jędrzejowa Keykowa", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Morel", "Marcin", "Marcin Morel", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Fiałkowicz", "Jan", "Jan Fiałkowicz", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Radziwiłowa", "Józefowa", "Józefowa Radziwiłowa", "Miasto Kraśnik", "mieszkanka", "6 gr"),
    ("Walczyński", "Maciej", "Maciej Walczyński", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Sadowska", "Wdowa", "Wdowa Sadowska", "Miasto Kraśnik", "wdowa", "1 zł 5 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Wolak", "Stanisław", "Stanisław Wolak", "Przedmieście Piasek", "przedmieszczanin", "1 zł 3 gr"),
    ("Antonikowa", "Wdowa", "Antonikowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Kilianek", "Piotr", "Piotr Kilianek", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Bieniek", "Paweł", "Paweł Bieniek", "Przedmieście Piasek", "przedmieszczanin", "28 gr"),
    ("Łapka", "Bartłomiej", "Bartłomiej Łapka", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Rymarczyk", "Matyasz", "Matyasz Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "23 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1750_199:
    merge_or_add(naz, im, war, miej, funk, [w(199, 1750, f"Sympla 1750 ({kw})", "Sympla 1750")])

sympla_1750_200 = [
    ("Biedroński", "Andrzej", "Andrzej Biedroński", "Przedmieście Piasek", "przedmieszczanin", "1 zł 10 gr"),
    ("Jeś", "Jędrzej", "Jędrzej Jeś", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Nowak", "Tomek", "Tomek Nowak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Pyzik", "Antoni", "Antoni Pyzik", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Tokarczyk", "Jędrzej", "Jędrzej Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Barankiewicz", "Maciej", "Maciej Barankiewicz", "Przedmieście Piasek", "przedmieszczanin", "7 gr"),
    ("Tokarczyk", "Wojciech", "Wojciech Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "6 gr"),
    ("Laganka", "Jan", "Jan Laganka", "Przedmieście Piasek", "przedmieszczanin", "26 gr"),
    ("Jaczniak", "Jakub", "Jakub Jaczniak", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "29 gr"),
    ("Czelej", "Maciej", "Maciej Czelej", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Ćwieka", "Wojciech", "Wojciech Ćwieka", "Przedmieście Piasek", "przedmieszczanin", "14 gr"),
    ("Tokarczykowa", "Pawłowa", "Pawłowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Wiatrkowa", "Wdowa", "Wdowa Wiatrkowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Drąg", "Wojciech", "Wojciech Drąg", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "przedmieszczanin, młynarz", "22 gr"),
    ("Pełka", "Łukasz", "Łukasz Pełka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Kłopot", "Jachim", "Jachim Kłopot", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Tokarczyk", "Piotr", "Piotr Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Tokarczykowa", "Kazimierzowa", "Kazimierzowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "20 gr"),
    ("Rępniak", "Błażej", "Błażej Rępniak", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Kozatka", "Wojciech", "Wojciech Kozatka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Jajczyk", "Marcin", "Marcin Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Jajczyk", "Jędrzej", "Jędrzej Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Garczyński", "Jan", "Jan Garczyński", "Przedmieście Piasek", "przedmieszczanin", "18 gr"),
    ("Pyzik", "Jakub", "Jakub Pyzik", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Troyczak", "Wojciech", "Wojciech Troyczak", "Przedmieście Piasek", "przedmieszczanin", "9 gr"),
    ("Decyb", "Maciej", "Maciej Decyb", "Przedmieście Piasek", "przedmieszczanin", "5 gr"),
    ("Troyczak", "Józef", "Józef Troyczak", "Przedmieście Piasek", "przedmieszczanin", "24 gr"),
    ("Czelej", "Bartek", "Bartek Czelej", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Rymarczyk", "Marcin", "Marcin Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "5 gr"),
    ("Decykowa", "Wdowa", "Wdowa Decykowa", "Przedmieście Zarzecze", "wdowa", "9 gr"),
    ("Łysak", "Maciej", "Maciej Łysak", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Wiatrek", "Jan", "Jan Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Madejczyk", "Marcin", "Marcin Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Starobrat", "Wawrzyniec", "Wawrzyniec Starobrat", "Przedmieście Zarzecze", "przedmieszczanin", "26 gr"),
    ("Lachon", "Tomasz", "Tomasz Lachon", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Ćwieka", "Kazimierz", "Kazimierz Ćwieka", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Marzec", "Szymon", "Szymon Marzec", "Przedmieście Zarzecze", "przedmieszczanin", "9 gr"),
    ("Rodzenkowa", "Wdowa", "Wdowa Rodzenkowa", "Przedmieście Zarzecze", "wdowa", "18 gr"),
    ("Kilianek", "Stanisław", "Stanisław Kilianek", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Rodzenek", "Piotr", "Piotr Rodzenek", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Zięba", "Wojciech", "Wojciech Zięba", "Przedmieście Zarzecze", "przedmieszczanin", "17 gr"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "23 gr"),
    ("Piotrowczyk", "Maciej", "Maciej Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Rymarczyk", "Maciej", "Maciej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "23 gr"),
    ("Rymarczyk", "Jędrzej", "Jędrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Laska", "Józef", "Józef Laska", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rzadkowski", "Bartek", "Bartek Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
    ("Rzadkowski", "Jędrzej", "Jędrzej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "28 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Łysakowa", "Kazimierzowa", "Kazimierzowa Łysakowa", "Przedmieście Zarzecze", "mieszkanka", "12 gr"),
    ("Dubajowa", "Wdowa", "Dubajowa wdowa", "Przedmieście Zarzecze", "wdowa", "25 gr"),
    ("Grzączyna", "Wdowa", "Wdowa Grzączyna", "Przedmieście Zarzecze", "wdowa", "8 gr"),
    ("Grządka", "Grzegorz", "Grzegorz Grządka", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal", "Przedmieście Zarzecze", "przedmieszczanin", "4 gr"),
    ("Piotrowski", "Sebastyan", "Sobek Piotrowski", "Przedmieście Zarzecze", "przedmieszczanin (pogorzelec)", "-"),
    ("Biegaj", "Paweł", "Paweł Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "19 gr"),
    ("Wójcik", "Stanisław", "Stanisław Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "18 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1750_200:
    merge_or_add(naz, im, war, miej, funk, [w(200, 1750, f"Sympla 1750 ({kw})", "Sympla 1750")])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..200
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part8.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part8.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part8.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–8: {total_tokens}/{total_tokens} (100%).")
