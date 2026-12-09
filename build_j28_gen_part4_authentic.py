#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part4.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#100 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part3.json", "r", encoding="utf-8") as f:
    part3_gen = json.load(f)

profiles = {}
order = []

for rec in part3_gen:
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


# --- Aktualizacje i nowe osoby ze skanów #76-#100 ---
merge_or_add("Pilaszkiewicz", "Wawrzyniec", "Wawrzyniec Pilaszkiewicz", "Miasto Kraśnik", "burmistrz / rajca", [
    w(77, 1719, "wyznaczony do wymierzenia kłody miary lubelskiej pod Ratuszem", "Miary miejskie"),
    w(86, 1722, "obrany burmistrzem (3. miejsce)", "Elekcja Magistratu"),
    w(89, 1722, "przyznany dług 40 zł", "Regestr długów"),
    w(90, 1722, "burmistrz w sympli miejskiej", "Sympla 1722"),
    w(94, 1728, "wypłacono mu 29 zł długu", "Rachunki przedelekcyjne"),
    w(96, 1728, "obrany burmistrzem (1. miejsce)", "Elekcja Magistratu"),
    w(100, 1728, "burmistrz w sympli z 2 III 1728 r.", "Sympla 1728"),
])

merge_or_add("Pinkwas", "Dawidowicz", "Pinkwas Dawidowicz", "Miasto Kraśnik", "arendarz żydowski", [
    w(77, 1719, "dług z 1706 r. (1767 zł) i 1708 r. (606 zł)", "Długi miejskie"),
    w(78, 1719, "po spłacie 2100 zł zostaje rzetelnego długu 867 zł 11 gr", "Długi miejskie"),
    w(85, 1722, "spłata 1010 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
    w(89, 1722, "przyznany dług 62 zł", "Regestr długów"),
    w(94, 1728, "wypłacono mu 104 zł dawnego długu", "Rachunki przedelekcyjne"),
])

merge_or_add("Mycielski", "Krzysztof", "Krzysztof Mycielski", "Ordynacja Zamoyska", "miecznik kaliski, komisarz", [
    w(77, 1719, "wzmiankowany jako autor instrumentu z 1708 r. dla Pinkwasa", "Długi miejskie"),
    w(78, 1719, "przyznał w 1708 r. długi Wigdorowi Herszkowiczowi i Boruchowi Herszkowiczowi", "Długi miejskie"),
    w(79, 1719, "przyznał w 1708 r. dług 220 zł Janowi Zmindzie na wygonie", "Długi miejskie"),
    w(80, 1719, "wzmiankowany przy przysiędze Broszkowskiego w 1708 r.", "Długi miejskie"),
])

merge_or_add("Herszkowicz", "Wigdor", "Wigdor Herszkowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(78, 1719, "z długu 500 zł (1708 r.) spłacono 200 zł, zostaje 300 zł", "Długi miejskie"),
    w(85, 1722, "spłata 344 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Herszkowicz", "Boruch", "Boruch Herszkowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(78, 1719, "dług 127 zł zaprzysiężony w Bożnicy w 1718 r.", "Długi miejskie"),
    w(85, 1722, "spłata 162 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Moszkowicz", "Icko", "Icko Moszkowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(78, 1719, "dług 80 zł (z 70 zł + 40 zł za sukno)", "Długi miejskie"),
])

merge_or_add("Szymowicz", "Herszek", "Herszek Szymowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(79, 1719, "z 372 zł dekretowanych w 1717 r. zostało 92 zł", "Długi miejskie"),
])

merge_or_add("Lachman", "Szkolnik", "Lachman, Lachman Szlomowicz", "Miasto Kraśnik", "szkolnik żydowski, poborca", [
    w(79, 1719, "z długu 311 zł 15 gr (1710 r.) zostało 34 zł 17 gr", "Długi miejskie"),
    w(85, 1722, "spłata 28 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
    w(89, 1722, "przyznany dług 21 zł 17 gr", "Regestr długów"),
    w(94, 1728, "wypłacono mu 21 zł 17 gr (jako Lachmanowi Szlomowiczowi)", "Rachunki przedelekcyjne"),
])

merge_or_add("Macała", "Józef", "Józef Macała", "Przedmieście Góry i Podlesie", "mieszkaniec / przedmieszczanin", [
    w(79, 1719, "dług 90 zł z dekretu Piotrowskiego z 1712 r.", "Długi miejskie"),
    w(91, 1722, "w sympli na Górach i Podlesiu (3 gr)", "Sympla 1722"),
])

merge_or_add("Piotrowski", "Paweł Stanisław", "Paweł Stan. Piotrowski", "Ordynacja Zamoyska", "starosta horodelski, podskarbi ordynacji, komisarz", [
    w(79, 1719, "wzmiankowany jego dekret z 1712 r. dla Józefa Macały", "Długi miejskie"),
])

merge_or_add("Błona", "Lachman", "Lachman Błona?, Błonewicz?", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(79, 1719, "z długu 77 zł 15 gr zostało 35 zł", "Długi miejskie"),
])

merge_or_add("Broszkowski", "N.", "Broszkowski", "Miasto Kraśnik", "mieszkaniec / wierzyciel", [
    w(79, 1719, "nakaz wykupienia jego konia z wagi z 1708 r.", "Długi miejskie"),
    w(80, 1719, "dług 35 zł po przysiędze z 1708 r.", "Długi miejskie"),
    w(85, 1722, "spłata 30 zł długu (Bronkowskiemu / Broszkowskiemu)", "Rachunki przedelekcyjne"),
])

merge_or_add("Połokowicz", "Adam", "Adam Połokowicz", "Miasto Kraśnik", "wójt, burmistrz, deputat", [
    w(79, 1719, "dług 40 zł 22 gr na potrzeby miasta", "Długi miejskie"),
    w(82, 1719, "podpisał jako były wójt kartę na 260 zł dla JM Pana Rojskiego", "Długi miejskie"),
    w(86, 1722, "obrany deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
    w(90, 1722, "deputat w sympli miejskiej", "Sympla 1722"),
    w(94, 1728, "wypłacono mu 20 zł jako deputatowi", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono mu 120 zł z Ratusza jako deputatowi", "Rachunki przedelekcyjne"),
    w(96, 1728, "obrany burmistrzem (2. miejsce)", "Elekcja Magistratu"),
    w(100, 1728, "burmistrz w sympli z 2 III 1728 r.", "Sympla 1728"),
])

merge_or_add("Kożuchowski", "Matyasz", "Matyasz Kożuchowski?, Roszowski?", "Miasto Kraśnik", "wierzyciel", [
    w(79, 1719, "dług 16 zł 14 gr na potrzeby miasta", "Długi miejskie"),
])

merge_or_add("Zycha", "Jakub", "Jakub Zycha", "Przedmieście Piasek", "wójt gromadzki, dziesiętnik, exactor", [
    w(79, 1719, "dług 254 zł 18 gr na potrzeby miasta", "Długi miejskie"),
    w(85, 1722, "spłaty długów: 122 zł oraz 30 zł", "Rachunki przedelekcyjne"),
    w(91, 1722, "w sympli na Piasku (15 gr)", "Sympla 1722"),
])

merge_or_add("Zminda", "Jan", "Jan Zminda", "Miasto Kraśnik", "lentwójt, burmistrz", [
    w(79, 1719, "dług 220 zł z 1708 r. na wygonie na Podlesiu", "Długi miejskie"),
    w(80, 1719, "ma trzymać wygon do św. Michała Archanioła, a potem oddać miastu", "Długi miejskie"),
])

merge_or_add("Wilk", "Józef", "Józef Wilk", "Miasto Kraśnik", "młynarz miejski", [
    w(80, 1719, "dług 90 zł (po moderacji ze 166 zł)", "Długi miejskie"),
    w(85, 1722, "spłata 20 zł długu", "Rachunki przedelekcyjne"),
    w(89, 1722, "przyznany dług 50 zł", "Regestr długów"),
    w(94, 1728, "wypłacono mu 14 zł dawnego długu", "Rachunki przedelekcyjne"),
])

merge_or_add("Tarnawski", "Stanisław", "Stanisław Tarnawski", "Klucz Kraśnicki", "dzierżawca kraśnicki", [
    w(80, 1719, "dług pożyczany 80 zł", "Długi miejskie"),
])

merge_or_add("Rojski", "Szymon", "Szymon Rojski", "Miasto Kraśnik", "wierzyciel", [
    w(82, 1719, "pretensja 260 zł z karty miasta (wypłacono 94 zł, zostaje 166 zł)", "Długi miejskie"),
    w(89, 1722, "przyznany dług 32 zł (Jm P. Boyskiemu)", "Regestr długów"),
    w(94, 1728, "wypłacono mu 44 zł 15 gr z prowizją", "Rachunki przedelekcyjne"),
])

merge_or_add("Uszczyński", "Adam", "Adam Uszczyński?, Adam Wilk?", "Miasto Kraśnik", "wójt nowoobrany [?]", [
    w(82, 1719, "zwrot 37 zł założonych podczas przechodów wojsk", "Długi miejskie"),
])

merge_or_add("Frankowicz", "Kacper", "Kacper Frankowicz", "Miasto Kraśnik", "pisarz miejski, wójt", [
    w(82, 1719, "należność 50 zł z 1708 r. i 56 zł za woły", "Długi miejskie"),
    w(86, 1722, "obrany na urząd wójtowski (Kasper Frankiewicz)", "Elekcja Magistratu"),
    w(89, 1722, "wójt, przyznane 50 zł + 80 zł za pisarstwo + 20 zł za woły", "Regestr długów"),
    w(90, 1722, "wójt w sympli miejskiej", "Sympla 1722"),
    w(94, 1728, "wypłacono mu 142 zł 23 gr jako wójtowi", "Rachunki przedelekcyjne"),
    w(96, 1728, "ponownie obrany na urząd wójtowski", "Elekcja Magistratu"),
])

merge_or_add("Wierzbowski", "Samuel", "Samuel Wierzbowski", "Ordynacja Zamoyska", "komisarz ordynacki", [
    w(83, 1719, "podpisał protokół i ordynację z 12 I 1719 r.", "Podpis komisarza"),
    w(92, 1722, "podpisał ordynację z 21 XI 1722 r.", "Podpis komisarza"),
])

merge_or_add("Żochowski", "Jan", "Jan Żochowski", "Ordynacja Zamoyska", "komisarz ordynacki", [
    w(83, 1719, "podpisał protokół i ordynację z 12 I 1719 r.", "Podpis komisarza"),
])

merge_or_add("Zamoyski", "Tomasz Józef", "Tomasz Józef Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, starosta grodecki i płoskirowski", [
    w(84, 1722, "wystawca komisji elekcyjnej z 21 XI 1722 r.", "Elekcja / Prolog"),
    w(92, 1722, "własnoręczna rezolucja z 30 I 1723 r. o długach żydowskich", "Dekret ordynacki"),
    w(97, 1728, "wzmiankowana jego deklaracja z 30 I 1723 r.", "Ordynacja miejska"),
])

merge_or_add("Dzierżawca", "N.", "WJP Dzierżawca", "Klucz Kraśnicki", "dzierżawca klucza kraśnickiego", [
    w(84, 1722, "pożyczył miastu 290 zł", "Rachunki przedelekcyjne"),
    w(85, 1722, "spłaty długów: 2029 zł 28 gr (dług żydowski) oraz 669 zł 5 gr", "Rachunki przedelekcyjne"),
    w(89, 1722, "przyznane 142 zł oraz 20 zł za sznury", "Regestr długów"),
])

merge_or_add("Lechel", "N.", "Lechel?, Zechel?", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(84, 1722, "pożyczył miastu 65 zł", "Rachunki przedelekcyjne"),
])

merge_or_add("Żydówka", "N.", "Żydówka", "Miasto Kraśnik", "mieszkanka żydowska", [
    w(84, 1722, "pożyczyła miastu 27 zł", "Rachunki przedelekcyjne"),
])

merge_or_add("Opatowski", "Stanisław", "Stanisław Opatowski", "Miasto Kraśnik", "szafarz miejski, exactor", [
    w(84, 1722, "pieniądze sekwestrowane (25 zł)", "Rachunki przedelekcyjne"),
    w(89, 1722, "sekwestrowane za jego chałupę (25 zł)", "Regestr długów"),
])

merge_or_add("Barankowicz", "Jan", "Jan Barankowicz", "Miasto Kraśnik", "burmistrz, lentwójt, deputat, szafarz", [
    w(84, 1722, "pieniądze sekwestrowane Barankiewicza (17 zł)", "Rachunki przedelekcyjne"),
    w(86, 1722, "obrany lentwójtem; ukarany za niedopatrzenie bram", "Elekcja Magistratu"),
    w(89, 1722, "sekwestrowane Jana Barankiewicza Starego (17 zł)", "Regestr długów"),
    w(90, 1722, "w sympli miejskiej (Jan Barankiewicz 15 gr, Jan Barankiewicz Stary 10 gr)", "Sympla 1722"),
    w(100, 1728, "w sympli z 2 III 1728 r. (25 gr)", "Sympla 1728"),
])

merge_or_add("Czyżyk", "N.", "Czyżyk, Cyryk?", "Miasto Kraśnik", "wierzyciel", [
    w(85, 1722, "spłata 65 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Maryanka", "N.", "Maryanka", "Miasto Kraśnik", "mieszkanka / wierzycielka", [
    w(85, 1722, "spłata 87 zł 15 gr z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Organista", "N.", "Organista", "Miasto Kraśnik", "organista", [
    w(85, 1722, "spłata 28 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Szkolnik", "N.", "Szkolnik", "Miasto Kraśnik", "szkolnik żydowski", [
    w(85, 1722, "spłata 35 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Leybuś", "N.", "Leybuś", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(85, 1722, "wymieniony w wykazie spłat długu żydowskiego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Hayka", "N.", "Hayka", "Miasto Kraśnik", "mieszkanka żydowska", [
    w(85, 1722, "spłata 38 zł 12 gr z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Lubinek", "N.", "Lubinek", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(85, 1722, "spłata 18 zł z długu zapisanego u Dzierżawcy", "Rachunki przedelekcyjne"),
])

merge_or_add("Hirszko", "Stary", "Hirszko Stary", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(85, 1722, "spłata 80 zł długu", "Rachunki przedelekcyjne"),
])

merge_or_add("Hayzykówna", "Rochla", "Rochla Hayzykówna", "Miasto Kraśnik", "wierzycielka żydowska", [
    w(85, 1722, "spłata 48 zł długu", "Rachunki przedelekcyjne"),
])

merge_or_add("Rożyński", "N.", "Rożyński?, Koźmiński?", "Miasto Kraśnik", "wierzyciel", [
    w(85, 1722, "spłata 6 zł długu", "Rachunki przedelekcyjne"),
])

merge_or_add("Szankiewicz", "Szymon", "Szymon Szankiewicz", "Miasto Kraśnik", "burmistrz", [
    w(86, 1722, "obrany burmistrzem (1. miejsce)", "Elekcja Magistratu"),
    w(90, 1722, "burmistrz w sympli miejskiej", "Sympla 1722"),
    w(100, 1728, "w sympli z 2 III 1728 r. (10 gr)", "Sympla 1728"),
])

merge_or_add("Giżyński", "N.", "Giżyński", "Miasto Kraśnik", "burmistrz", [
    w(86, 1722, "obrany burmistrzem (2. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Wilczyński", "Adam", "Adam Wilczyński", "Miasto Kraśnik", "burmistrz, rajca", [
    w(86, 1722, "obrany burmistrzem (4. miejsce); kara za niedopatrzenie bram w 1719 r.", "Elekcja Magistratu"),
    w(89, 1722, "przyznane długi 32 zł oraz 150 zł 17 gr", "Regestr długów"),
    w(91, 1722, "zwolniony (liber) w sympli z Gór i Podlesia", "Sympla 1722"),
    w(94, 1728, "wypłacono mu 35 zł 15 gr jako burmistrzowi", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono dług 23 zł za jego wójtostwa", "Rachunki przedelekcyjne"),
    w(96, 1728, "obrany burmistrzem (3. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Sadowski", "Andrzej", "Sadowski, Andrzej Sadowski, P. Sadowski", "Miasto Kraśnik", "pisarz miejski, deputat", [
    w(86, 1722, "obrany pisarzem miejskim", "Elekcja Magistratu"),
    w(91, 1722, "pisarz w sympli na Zarzeczu", "Sympla 1722"),
    w(95, 1728, "wypłacono mu 290 zł zasług jako pisarzowi", "Rachunki przedelekcyjne"),
    w(96, 1728, "obrany deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
])

merge_or_add("Jankowicz", "Andrzej", "Andrzej Jankowicz", "Miasto Kraśnik", "szafarz miejski", [
    w(86, 1722, "obrany szafarzem miejskim z Adamem Głowackim", "Elekcja Magistratu"),
    w(90, 1722, "szafarz w sympli miejskiej", "Sympla 1722"),
])

merge_or_add("Głowacki", "Adam", "Adam Głowacki", "Przedmieście Piasek", "szafarz miejski", [
    w(86, 1722, "obrany szafarzem miejskim z Andrzejem Jankowiczem", "Elekcja Magistratu"),
    w(90, 1722, "szafarz w sympli na Piasku", "Sympla 1722"),
])

merge_or_add("Solecki", "Kazimierz", "Kazimierz Solecki", "Miasto Kraśnik", "szafarz miejski, burmistrz", [
    w(86, 1722, "ukarany za niedopatrzenie obowiązków z poprzedniej elekcji", "Elekcja Magistratu"),
    w(90, 1722, "w sympli na Podwalu (1 zł 10 gr)", "Sympla 1722"),
])

merge_or_add("Berko", "Moszkowicz", "Berko Moszkowicz", "Miasto Kraśnik", "arendarz Ratusza kraśnickiego", [
    w(89, 1722, "kontrola wagi i miary w Ratuszu pod karą 50 grzywien", "Ordynacja"),
    w(90, 1722, "dług 434 zł (potrącenie 135 zł 22 gr z arendy)", "Regestr długów"),
    w(94, 1728, "wypłacono mu 234 zł jako ratusznemu", "Rachunki przedelekcyjne"),
    w(95, 1728, "rozliczenie wypłat Berka Ratusznego dla miasta", "Rachunki przedelekcyjne"),
])

merge_or_add("Hayzyk", "Stary", "Hayzyk Stary", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(89, 1722, "przyznany dług 29 zł", "Regestr długów"),
])

merge_or_add("Gorayski", "Moszek", "Moszek Gorayski", "Miasto Kraśnik", "rzeźnik / wierzyciel żydowski", [
    w(89, 1722, "przyznany dług 10 zł za mięso", "Regestr długów"),
    w(94, 1728, "wypłacono mu 20 zł długu", "Rachunki przedelekcyjne"),
])

# --- Nowi mieszkańcy z Sympli 1722 (#90-#91) i Sympli 1728 (#100) ---
sympla_1722_90 = [
    ("Kowal", "Gabryel", "Gabryel Kowal", "Miasto Kraśnik", "mieszczanin", "16 gr"),
    ("Roski", "Wawrzyniec", "Wawrzyniec Roski?, Broski?", "Miasto Kraśnik", "mieszczanin (budujący)", "6 gr"),
    ("Śmigura", "Andrzej", "Andrzej Śmigura", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Połokowicz", "Franciszek", "Franciszek Połokowicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Strzałkowski", "Benedykt", "Benedykt Strzałkowski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Wienczurek", "Łukasz", "Łukasz Wienczurek, Łukasz Wieczorek", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Na Podwalu", "mieszkaniec", "15 gr"),
    ("Czostkiewicz", "Wojciech", "Wojciech Czostkiewicz", "Na Podwalu", "mieszkaniec", "10 gr"),
    ("Szymańska", "Wdowa", "Wdowa Szymańska", "Na Podwalu", "wdowa", "6 gr"),
    ("Koza", "Marcin", "Marcin Koza", "Na Podwalu", "mieszkaniec", "15 gr"),
    ("Kotlarz", "Sebastyan", "Sebastyan Kotlarz", "Na Podwalu", "mieszkaniec / kotlarz [?]", "26 gr"),
    ("Panek", "Marcin", "Marcin Panek", "Na Podwalu", "mieszkaniec", "15 gr"),
    ("Grymuza", "Jan", "Jan Grymuza", "Na Podwalu", "mieszkaniec / szafarz", "10 gr"),
    ("Jankowicz", "Szymon", "Szymon Jankowicz", "Na Podwalu", "mieszkaniec / szafarz", "15 gr"),
    ("Zagórski", "Matyasz", "Matyasz Zagórski?, Zagoyski?, Matyasz Zagayski", "Na Podwalu", "mieszkaniec", "15 gr"),
    ("Morel", "Jan", "Jan Morel", "Na Podwalu", "mieszkaniec", "8 gr"),
    ("Kuzyński", "Matyasz", "Matyasz Kuzyński, Maciej Kuzyński", "Na Podwalu", "mieszkaniec, burmistrz", "12 gr"),
    ("Nagórny", "Matyasz", "Matyasz Nagórny", "Na Podwalu", "mieszkaniec (budujący)", "10 gr"),
    ("Okoń", "Mikołaj", "Mikołaj Okoń", "Na Podwalu", "mieszkaniec (budujący)", "12 gr"),
    ("Ząbek", "Józef", "Józef Ząbek", "Na Podwalu", "mieszkaniec", "18 gr"),
    ("Chrzanowski", "Jan", "Jan Chrzanowski", "Na Podwalu", "mieszkaniec, pisarz miejski", "4 gr"),
    ("Barankowicz", "Kazimierz", "Kazimierz Barankiewicz, Kazimierz Barankowicz", "Na Podwalu", "mieszkaniec", "12 gr"),
    ("Kęmpa", "Jan", "Jan Kęmpa, Jan Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł 15 gr"),
    ("Stachowicz", "Błażej", "Błażej Stachowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Smarowicz", "Kazimierz", "Kazimierz Smarowicz?", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Kęmpka", "Michał", "Michał Kęmpka", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Potęczny", "Wojciech", "Wojciech Potęczny?, Postny?", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Jardzyk", "Jan", "Jan Jardzyk", "Miasto Kraśnik", "mieszczanin", "26 gr"),
    ("Kmieć", "Tomasz", "Tomasz Kmieć?, Kneć?", "Winiarze", "winiarz / mieszkaniec", "4 gr"),
    ("Chudzik", "Jan", "Jan Chudzik", "Winiarze", "winiarz / mieszkaniec", "8 gr"),
    ("Maziarczyk", "Matyasz", "Matyasz Maziarczyk", "Winiarze", "winiarz / mieszkaniec", "3 gr"),
    ("Pruszka", "Matyasz", "Matyasz Pruszka", "Winiarze", "winiarz / mieszkaniec", "3 gr"),
    ("Panek", "Wawrzyniec", "Wawrzyniec Panek", "Winiarze", "winiarz / mieszkaniec", "16 gr"),
    ("Pyzik", "Jan", "Jan Pyzik", "Winiarze", "winiarz / mieszkaniec", "6 gr"),
    ("Hudzik", "Marcin", "Marcin Hudzik", "Winiarze", "winiarz / mieszkaniec", "4 gr"),
    ("Szymański", "Walek", "Walek Szymański", "Winiarze", "winiarz / mieszkaniec", "4 gr"),
    ("Tkaczyk", "Andrzej", "Andrzej Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "16 gr"),
    ("Grządka", "Michał", "Michał Grządka", "Przedmieście Piasek", "przedmieszczanin", "1 zł 12 gr"),
    ("Antonik", "Bartosz", "Bartosz Antonik", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Szpakowa", "Wdowa", "Wdowa Szpakowa", "Przedmieście Piasek", "wdowa", "10 gr"),
    ("Tokarczyk", "Wawrzyniec", "Wawrzyniec Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "16 gr"),
    ("Ziętaczek", "Andrzej", "Andrzej Ziętaczek?", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Łapka", "Sebastyan", "Sebastyan Łapka", "Przedmieście Piasek", "przedmieszczanin", "1 zł 8 gr"),
    ("Jeś", "Jan", "Jan Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł 20 gr"),
    ("Jeś", "Matyasz", "Matyasz Jeś", "Przedmieście Piasek", "przedmieszczanin, dziesiętnik", "20 gr"),
    ("Jasiowicz", "Marcin", "Marcin Jasiowicz", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Jasiowicz", "Wojciech", "Wojciech Jasiowicz", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Taraszek", "Jan", "Jan Taraszek?, Tarabzek?", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Tokarzowa", "Matyaszowa", "Matyaszowa Tokarzowa", "Przedmieście Piasek", "wdowa / żona Tokarza", "1 zł 10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1722_90:
    merge_or_add(naz, im, war, miej, funk, [w(90, 1722, f"w sympli z 21 XI 1722 r. ({kw})", "Sympla 1722")])

sympla_1722_91 = [
    ("Tkacz", "Maryasz", "Maryasz Tkacz", "Przedmieście Piasek", "przedmieszczanin (budujący)", "15 gr"),
    ("Brodzik", "Szymon", "Szymon Brodzik", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Sucha", "Sebastyan", "Sebastyan Sucha", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Żak", "Marcin", "Marcin Żak", "Przedmieście Piasek", "przedmieszczanin", "1 zł 20 gr"),
    ("Nowaczek", "Mikołaj", "Mikołaj Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Tokarz", "Wojciech", "Wojciech Tokarz", "Przedmieście Piasek", "przedmieszczanin", "2 zł"),
    ("Decyk", "Bartosz", "Bartosz Decyk", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Mędala", "Bartosz", "Bartosz Mędala", "Przedmieście Piasek", "przedmieszczanin", "2 zł"),
    ("Tokarczyk", "Andrzej", "Andrzej Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Tokarczyk", "Kazimierz", "Kazimierz Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 10 gr"),
    ("Kęmpa", "Jan", "Jan Kęmpa", "Przedmieście Piasek", "przedmieszczanin", "2 zł"),
    ("Rymarczyk", "Paweł", "Paweł Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł 15 gr"),
    ("Jajczyk", "Antoni", "Antoni Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Bartoszek", "Kazimierz", "Kazimierz Bartoszek", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Żak", "Jan", "Jan Żak", "Przedmieście Piasek", "przedmieszczanin", "27 gr"),
    ("Nowaczek", "Krzysztof", "Krzysztof Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "6 gr"),
    ("Trayczak", "Tomasz", "Tomasz Trayczak", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Decyk", "Stanisław", "Stanisław Decyk", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Wiatrek", "Paweł", "Paweł Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin (budujący)", "1 zł"),
    ("Madejczyk", "Sebastyan", "Sebastyan Madejczyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Salamon", "Szymon", "Szymon Salamon", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Wardęga", "Marcin", "Marcin Wardęga", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Jardzyk", "Wojciech", "Wojciech Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 20 gr"),
    ("Rodzonek", "Jan", "Jan Rodzonek", "Przedmieście Zarzecze", "przedmieszczanin, dziesiętnik", "1 zł 10 gr"),
    ("Kieliszek", "Stanisław", "Stanisław Kieliszek", "Przedmieście Zarzecze", "przedmieszczanin, dziesiętnik", "1 zł 20 gr"),
    ("Kęmpka", "Marcin", "Marcin Kęmpka", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 20 gr"),
    ("Łysak", "Kazimierz", "Kazimierz Łysak", "Przedmieście Zarzecze", "przedmieszczanin", "26 gr"),
    ("Pyzik", "Stanisław", "Stanisław Pyzik", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Drąsik", "Wawrzyniec", "Wawrzyniec Drąsik", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 10 gr"),
    ("Plewnik", "Adam", "Adam Plewnik", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Rzadkowski", "Bartosz", "Bartosz Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 10 gr"),
    ("Dubay", "Wojciech", "Wojciech Dubay", "Przedmieście Zarzecze", "przedmieszczanin (budujący)", "1 zł 10 gr"),
    ("Grząka", "Wojciech", "Wojciech Grząka", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Wiatrek", "Szymon", "Szymon Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin (budujący)", "15 gr"),
    ("Biegay", "Stanisław", "Stanisław Biegay", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 20 gr"),
    ("Wójcik", "Łukasz", "Łukasz Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 20 gr"),
    ("Soley", "Tomasz", "Tomasz Soley", "Przedmieście Zarzecze", "przedmieszczanin", "26 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "2 zł"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 15 gr"),
    ("Janczurkowa", "Wdowa", "Wdowa Janczurkowa", "Przedmieście Zarzecze", "wdowa", "10 gr"),
    ("Kudryś", "Paweł", "Paweł Kudryś", "Przedmieście Zarzecze", "przedmieszczanin", "26 gr"),
    ("Młynarczyk", "Szymon", "Szymon Młynarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Piotrowczyk", "Wojciech", "Wojciech Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Szymek", "Andrzej", "Andrzej Szymek", "Przedmieście Góry i Podlesie", "przedmieszczanin, dziesiętnik", "20 gr"),
    ("Pełonek", "Andrzej", "Andrzej Pełonek", "Przedmieście Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Trayczak", "Jakub", "Jakub Trayczak", "Przedmieście Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Rzadkowski", "Stanisław", "Stanisław Rzadkowski", "Przedmieście Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Kawka", "Wojciech", "Wojciech Kawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Grzymkowa", "Wdowa", "Wdowa Grzymkowa", "Przedmieście Góry i Podlesie", "wdowa", "10 gr"),
    ("Tomakowa", "Wdowa", "Wdowa Tomakowa", "Przedmieście Góry i Podlesie", "wdowa", "20 gr"),
    ("Zdyb", "Tomasz", "Tomasz Zdyb", "Przedmieście Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Ćwieka", "Marcin Stary", "Marcin Ćwieka Stary", "Przedmieście Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Ćwieka", "Marcin Młody", "Marcin Ćwieka Młody", "Przedmieście Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Łucak", "Marcin", "Marcin Łucak", "Przedmieście Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Jardzyk", "Franek", "Franek Jardzyk", "Przedmieście Góry i Podlesie", "przedmieszczanin", "1 zł 10 gr"),
    ("Zdyb", "Bartosz", "Bartosz Zdyb", "Przedmieście Góry i Podlesie", "przedmieszczanin", "26 gr"),
    ("Gurela", "Jan", "Jan Gurela?", "Przedmieście Góry i Podlesie", "przedmieszczanin (budujący)", "26 gr"),
    ("Truskawka", "Matyasz Zięć", "Matyasz Zięc Truskawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "26 gr"),
    ("Mazurek", "Paweł", "Paweł Mazurek", "Przedmieście Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Wolakowa", "Wdowa", "Wdowa Wolakowa", "Przedmieście Góry i Podlesie", "wdowa", "1 zł 10 gr"),
    ("Kidacz", "Matyasz", "Matyasz Kidacz", "Przedmieście Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Truskawka", "Szymon", "Szymon Truskawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "1 zł 12 gr"),
    ("Strażniczka", "Wdowa", "Wdowa Strażniczka", "Przedmieście Góry i Podlesie", "wdowa uboga", "10 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Przedmieście Góry i Podlesie", "przedmieszczanin", "26 gr"),
    ("Boguta", "Andrzej", "Andrzej Boguta", "Przedmieście Góry i Podlesie", "przedmieszczanin (budujący)", "1 zł 10 gr"),
    ("Kęmpa", "Marcin", "Marcin Kęmpa", "Przedmieście Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Chodowa", "Wdowa", "Wdowa Chodowa", "Przedmieście Góry i Podlesie", "wdowa", "6 gr"),
    ("Posuniak", "Jan", "Jan Posuniak", "Przedmieście Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Zdybik", "Marcin", "Marcin Zdybik", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Pielaszkowiczowa", "Grzegorzowa", "Grzegorzowa Pielaszkowiczowa", "Przedmieście Góry i Podlesie", "przedmieszczanka", "3 gr"),
    ("Starobracik", "Łukasz", "Łukasz Starobracik", "Przedmieście Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Bałara", "Stanisław", "Stanisław Bałara", "Przedmieście Góry i Podlesie", "przedmieszczanin", "4 gr"),
    ("Zdyb", "Andrzej", "Andrzej Zdyb", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Kowalik", "Jan", "Jan Kowalik", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Piwowar", "Józef", "Józef Piwowar", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Piwowar", "Marcin", "Marcin Piwowar", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Bogutka", "Jan", "Jan Bogutka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Stachowicz", "Kazimierz", "Kazimierz Stachowicz", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Dudek", "Szymon", "Szymon Dudek", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Koczon", "Stanisław", "Stanisław Koczon", "Przedmieście Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Kozioł", "Wawrzyniec", "Wawrzyniec Kozioł", "Przedmieście Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Bednarz", "Marcin", "Marcin Bednarz", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Mordyowski", "Jan", "Jan Mordyowski", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Sawka", "Tomasz", "Tomasz Sawka", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Pesla", "Marcin", "Marcin Pesla", "Przedmieście Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Pesla", "Wdowa Antoniego", "Wdowa Antoniego Pesli", "Przedmieście Góry i Podlesie", "wdowa", "3 gr"),
    ("Woźnica", "Matyasz", "Matyasz Woźnica", "Przedmieście Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Mularz", "Szymon", "Szymon Mularz", "Przedmieście Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Przedmieście Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Młynarz", "Józef", "Józef Młynarz", "Przedmieście Góry i Podlesie", "młynarz miejski", "6 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1722_91:
    merge_or_add(naz, im, war, miej, funk, [w(91, 1722, f"w sympli z 21 XI 1722 r. ({kw})", "Sympla 1722")])

merge_or_add("Felix", "Berko", "Berko Felix", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(92, 1722, "konfiskata jego domu na rzecz Pana na podstawie wyroku komisji", "Ordynacja"),
])

merge_or_add("Zamoyski", "Michał Zdzisław", "Michał Zdzisław Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, łowczy koronny", [
    w(93, 1728, "wystawca komisji elekcyjnej z 27 II 1728 r.", "Elekcja / Prolog"),
])

merge_or_add("Borysowski", "N.", "WJP Borysowski?", "Klucz Kraśnicki", "dzierżawca klucza kraśnickiego", [
    w(93, 1728, "pożyczył miastu 1600 zł", "Rachunki przedelekcyjne"),
    w(94, 1728, "wypłacono mu 1289 zł 3 gr", "Rachunki przedelekcyjne"),
    w(95, 1728, "otrzymał 90 zł z jatek rzeźnickich od Berka Ratusznego", "Rachunki przedelekcyjne"),
])

merge_or_add("Błażejowski", "N.", "JM Pan Błażejowski", "Klucz Kraśnicki", "oficjalista / wierzyciel", [
    w(93, 1728, "pożyczył miastu 152 zł na dopłacenie pogłównego", "Rachunki przedelekcyjne"),
    w(94, 1728, "wypłacono mu 167 zł z prowizją", "Rachunki przedelekcyjne"),
])

merge_or_add("Jarosławski", "Icko", "Icko Jarosławski", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(93, 1728, "pożyczył miastu 261 zł na grobelne i granadierów", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono mu 261 zł oraz 26 zł 3 gr prowizji", "Rachunki przedelekcyjne"),
])

merge_or_add("Rochla", "Żydówka", "Rochla Żydówka", "Miasto Kraśnik", "mieszkanka żydowska, wierzycielka", [
    w(93, 1728, "pożyczyła miastu 20 zł na pogłówne", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono jej 50 zł (w tym za wójtostwa Wilczyńskiego)", "Rachunki przedelekcyjne"),
])

merge_or_add("Maryanka", "Żydówka", "Maryanka Żydówka", "Miasto Kraśnik", "mieszkanka żydowska, wierzycielka", [
    w(93, 1728, "pożyczyła miastu 29 zł na granadierów", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono jej 29 zł 3 gr", "Rachunki przedelekcyjne"),
])

merge_or_add("Wanat", "N.", "Wanat", "Urzędów", "wierzyciel", [
    w(93, 1728, "pożyczył miastu 10 zł z Urzędowa", "Rachunki przedelekcyjne"),
])

merge_or_add("Dawidowicz", "Icko", "Icko Dawidowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(93, 1728, "pożyczył 90 zł na woły dla Ordynata", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono mu 101 zł 29 gr z prowizją", "Rachunki przedelekcyjne"),
])

merge_or_add("Jeziorkowski", "N.", "JM Pan Jeziorkowski", "Stróża / Klucz Kraśnicki", "administrator stróski", [
    w(93, 1728, "pożyczył 50 zł na granadierów i puszkarzów", "Rachunki przedelekcyjne"),
    w(94, 1728, "wypłacono mu 50 zł", "Rachunki przedelekcyjne"),
])

merge_or_add("Rotmistrz", "N.", "JM Pan Rotmistrz", "Kraśnik / Wojsko", "rotmistrz", [
    w(94, 1728, "pożyczył miastu 3 czerwone złote (52 zł 15 gr)", "Rachunki przedelekcyjne"),
    w(94, 1728, "wypłacono mu 55 zł 5 gr", "Rachunki przedelekcyjne"),
])

merge_or_add("Szymonowicz", "Moszek", "Moszek Szymonowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(94, 1728, "pożyczył 150 zł na podwody poselskie", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono mu 200 zł (jako Szymonowi Moszkowiczowi)", "Rachunki przedelekcyjne"),
])

merge_or_add("Hayzykowicz", "Leybuś", "Leybuś Hayzykowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(94, 1728, "pożyczył 60 zł na granadierów konnych", "Rachunki przedelekcyjne"),
    w(95, 1728, "wypłacono mu 62 zł z prowizją", "Rachunki przedelekcyjne"),
])

merge_or_add("Szymszewicz", "Moszek", "Moszek Szymszewicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(94, 1728, "pożyczył 72 zł na granadierów i puszkarzów", "Rachunki przedelekcyjne"),
])

merge_or_add("Moszkowicz", "Szymon", "Szymon Moszkowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(95, 1728, "wypłacono mu 200 zł długu z prowizją", "Rachunki przedelekcyjne"),
])

merge_or_add("Chrzanowski", "Jan", "Jan Chrzanowski", "Miasto Kraśnik", "pisarz miejski", [
    w(96, 1728, "obrany pisarzem miejskim", "Elekcja Magistratu"),
])

merge_or_add("Nowacki", "Adam", "Adam Nowacki", "Miasto Kraśnik", "szafarz / exactor", [
    w(96, 1728, "obrany szafarzem miejskim z Józefem Zadałą?", "Elekcja Magistratu"),
])

merge_or_add("Zadała", "Józef", "Józef Zadała?, Ladała?", "Miasto Kraśnik", "szafarz / exactor", [
    w(96, 1728, "obrany szafarzem miejskim z Adamem Nowackim", "Elekcja Magistratu"),
])

# Sympla 1728 (#100)
sympla_1728_100 = [
    ("Zminda", "Michał", "Michał Zminda", "Miasto Kraśnik", "burmistrz, mieszczanin", "23 gr + 15 gr"),
    ("Szankiewicz", "Szymon", "Szymon Szankiewicz", "Miasto Kraśnik", "mieszczanin, burmistrz", "10 gr"),
    ("Szczygłowa", "Wdowa", "Wdowa Szczygłowa?, Sabigłowa?", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Strzałkowski", "Benedykt", "Benedykt Strzałkowski", "Miasto Kraśnik", "mieszczanin", "24 gr"),
    ("Wienczurek", "Łukasz", "Łukasz Wienczurek, Łukasz Wieczorek", "Miasto Kraśnik", "mieszczanin", "2 gr"),
    ("Połokowicz", "Stasar", "Stasar Połokowicz?", "Miasto Kraśnik", "mieszkaniec z chałupy Połokowicza", "3 gr"),
    ("Szankiewicz", "Jędrzej", "Jędrzej Szankiewicz", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Dudek", "Szymon", "Szymon Dudek", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Połokowicz", "Jan", "Jan Połokowicz", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Czostkiewicz", "Wojciech", "Wojciech Czostkiewicz", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Piwowar", "Marcin", "Marcin Piwowar", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Szymańska", "Wdowa", "Wdowa Szymańska", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Koza", "Marcin", "Marcin Koza", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Mordelowski", "Jan", "Jan Mordelowski?, Gordelowski?", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Sidaczyk", "Stanisław", "Stanisław Sidaczyk?", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Chudzik", "Jan", "Jan Chudzik", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Panek", "Marcin", "Marcin Panek", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Traszka", "Matyasz", "Matyasz Traszka", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Grymuza", "Jan", "Jan Grymuza", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Stachowicz", "Kazimierz", "Kazimierz Stachowicz", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Jankowicz", "Szymon", "Szymon Jankowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Latoszowicz", "Antoni", "Antoni Latoszowicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Zagórski", "Matyasz", "Matyasz Zagayski", "Miasto Kraśnik", "mieszczanin", "2 gr"),
    ("Moryk", "Jan", "Jan Moryk?, Morys?", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kuzyński", "Maciej", "Maciej Kuzyński", "Miasto Kraśnik", "burmistrz", "-"),
    ("Zdybowicz", "Jędrzej", "Jędrzej Zdybowicz", "Miasto Kraśnik", "mieszczanin", "8 gr"),
    ("Latoszowicz", "Józef", "Józef Latoszowicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Posuniak", "Michał", "Michał Posuniak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Okoń", "Mikołaj", "Mikołaj Okoń", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Nagórny", "Matyasz", "Matyasz Nagórny", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Kęmpa", "Jan", "Jan Kępa", "Miasto Kraśnik", "mieszczanin", "10 gr + 1 zł 6 gr + 8 gr"),
    ("Barankowicz", "Kazimierz", "Kazimierz Barankiewicz", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Bogutka", "Jan", "Jan Bogutka", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Bogutka", "Jędrzej", "Jędrzej Bogutka", "Miasto Kraśnik", "mieszczanin", "10 gr + 22 gr"),
    ("Strażnicka", "Wdowa", "Wdowa Strażnicka", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Trzaskawka", "Szymon", "Szymon Trzaskawka", "Miasto Kraśnik", "mieszczanin", "10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1728_100:
    merge_or_add(naz, im, war, miej, funk, [w(100, 1728, f"w sympli z 2 III 1728 r. ({kw})", "Sympla 1728")])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..100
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part4.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part4.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part4.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–4: {total_tokens}/{total_tokens} (100%).")
