#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 1 (skany #1–#25 z 482)
Generator bazy genealogicznej genData oraz słownika CSV (Wariant 2).
"""
import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j37_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

CANON = {
    "Stanisław Bryszkiewicz": ("Stanisław", "Bryszkiewicz", "Bryszkiewicz, Briszkiewicz, Briskiewicz", "Kraśnik", "Sławetny burmistrz, rajca i pisarz miejski kraśnicki (1757)"),
    "Antoni Kołton": ("Antoni", "Kołton", "Kołton", "Kraśnik", "Uczciwy obywatel / przedmieszczanin kraśnicki (1757)"),
    "Mikołaj Kawka": ("Mikołaj", "Kawka", "Kawka, Kawko", "Kraśnik", "Uczciwy obywatel / przedmieszczanin kraśnicki (1757)"),
    "Jan Szubertowski": ("Jan", "Szubertowski", "Szubertowski", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Łukasz Trzeszkowski": ("Łukasz", "Trzeszkowski", "Trzeszkowski", "Kraśnik", "Sławetny rajca kraśnicki (1757)"),
    "Grzegorz Jardzik": ("Grzegorz", "Jardzik", "Jardzik, Gardzik?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Wojciech Laska": ("Wojciech", "Laska", "Laska", "Kraśnik", "Uczciwy pozwany w sprawie o 16 złt (1757)"),
    "Kazimierz Laska": ("Kazimierz", "Laska", "Laska", "Kraśnik", "Świadek / strona w sprawie z Łukaszem Trzeszkowskim (1757)"),
    "Łukasz Pałka": ("Łukasz", "Pałka", "Pałka", "Kraśnik", "Uczciwy obywatel kraśnicki, aktor w sporze z A. Pankiem (1757)"),
    "Antoni Panek": ("Antoni", "Panek", "Panek", "Kraśnik", "Uczciwy obywatel kraśnicki, pozwany przez Ł. Pałkę (1757)"),
    "Wojciech Drąś": ("Wojciech", "Drąś", "Drąś, Drąg?, Drąs", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Wojciech Pałka": ("Wojciech", "Pałka", "Pałka", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Wawrzyniec Jardzik": ("Wawrzyniec", "Jardzik", "Jardzik, Gardzik?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Jan Łypa": ("Jan", "Łypa", "Łypa", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wizji (1757)"),
    "Mateusz Łapka": ("Mateusz", "Łapka", "Łapka, Matyasz", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wizji (1757)"),
    "Antoni Mazurkiewicz": ("Antoni", "Mazurkiewicz", "Mazurkiewicz", "Kraśnik", "Sławetny obywatel kraśnicki, posiadacz ćwierci Chmarowiczowskiej (1757)"),
    "Antoni Wilk": ("Antoni", "Wilk", "Wilk", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757)"),
    "Józef Gyska": ("Józef", "Gyska", "Gyska", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757)"),
    "Wojciech Bzuś": ("Wojciech", "Bzuś", "Bzuś, Buś?, Bzduch?", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757)"),
    "Franciszek Barankiewicz": ("Franciszek", "Barankiewicz", "Barankiewicz", "Kraśnik", "Sławetny ławnik kraśnicki, szwagier Kazimierza Młynarskiego (1757)"),
    "Kazimierz Młynarski": ("Kazimierz", "Młynarski", "Młynarski", "Kraśnik", "Sławetny cechmistrz kunsztu szewskiego, szwagier F. Barankiewicza (1757)"),
    "Krzysztof Rupak": ("Krzysztof", "Rupak", "Rupak", "Kraśnik", "Uczciwy dłużnik na 40 złt (1757)"),
    "Szymon Koszowski": ("Szymon", "Koszowski", "Koszowski, Kroszowski?", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Szymon Kroszowski": ("Szymon", "Koszowski", "Koszowski, Kroszowski?", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Franciszek Grabowski": ("Franciszek", "Grabowski", "Grabowski", "Kraśnik", "Uczciwy obywatel kraśnicki, nabywca chałupki (1757)"),
    "Jakub Latoszkowicz": ("Jakub", "Latoszkowicz", "Latoszkowicz", "Kraśnik", "Uczciwy zbywca chałupki (1757)"),
    "Stanisław Wójcik": ("Stanisław", "Wójcik", "Wójcik, Woycik", "Kraśnik", "Uczciwy obywatel kraśnicki, poszkodowany przez J. Kozę (1757)"),
    "Józef Koza": ("Józef", "Koza", "Koza", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Maciej Łapka": ("Maciej", "Łapka", "Łapka, Mathias", "Kraśnik", "Uczciwy obywatel kraśnicki, aktor przeciw M. Nowakowi (1757)"),
    "Mikołaj Nowak": ("Mikołaj", "Nowak", "Nowak", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Grzegorz Grymusa": ("Grzegorz", "Grymusa", "Grymusa, Grymus?, Grymuska?", "Kraśnik", "Oskarżony o kradzież krowy (1757)"),
    "Adam Wyszyski": ("Adam", "Wyszyski", "Wyszyski, Wyszyński?", "Kraśnik", "Osadzony w detencji, świadek w sprawie kradzieży krowy (1757)"),
    "Józef Kośka": ("Józef", "Kośka", "Kośka, Koska?", "Kraśnik", "Oskarżony o podżeganie do kradzieży krowy Majera Ickowicza (1757)"),
    "Majer Ickowicz": ("Majer", "Ickowicz", "Ickowicz", "Kraśnik", "Starozakonny obywatel kraśnicki (1757)"),
    "Żona Majera Ickowicza": ("Majerowa", "Ickowicz", "Ickowiczowa", "Kraśnik", "Żona starozakonnego Majera Ickowicza (1757)"),
    "Michał Stachowicz": ("Michał", "Stachowicz", "Stachowicz", "Kraśnik", "Świadek w sprawie o kradzież krowy (1757)"),
    "Sebastian Piotrkowski": ("Sebastian", "Piotrkowski", "Piotrkowski, Sobestyan", "Kraśnik", "Uczciwy aktor w sprawie działu rodzinnego (1757)"),
    "Tomaszowa Piotrkowska?": ("Tomaszowa", "Piotrkowski", "Piotrkowska?", "Kraśnik", "Pozwana matka w sprawie działu rodzinnego z S. Piotrkowskim (1757)"),
    "Marianna Młynarczykówna": ("Marianna", "Młynarczyk", "Młynarczykówna, Młynarczikówna, Maryanna", "Kraśnik", "Pozwana córka Tomaszowej w sprawie działu rodzinnego (1757)"),
    "Małgorzata Sekułówna": ("Małgorzata", "Sekuła", "Sekułówna, Sekyłówna?", "Kraśnik", "Pozwana córka Tomaszowej w sprawie działu rodzinnego (1757)"),
    "Wawrzyniec Starobrat": ("Wawrzyniec", "Starobrat", "Starobrat", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Wulf Witkoławski": ("Wulf", "Witkoławski", "Witkoławski", "Kraśnik", "Niewierny obywatel kraśnicki, skazany za kontumację (1757)"),
    "Walenty Szafrański": ("Walenty", "Szafrański", "Szafrański", "Kraśnik", "Uczciwy majster kunsztu szewskiego (1757)"),
    "Jakub Pałka": ("Jakub", "Pałka", "Pałka, Jakób", "Kraśnik", "Uczciwy obywatel kraśnicki, aresztujący pole W. Pałki (1757)"),
    "Antoni Suliczyński": ("Antoni", "Suliczyński", "Suliczyński", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Wojciech Latoszkowicz": ("Wojciech", "Latoszkowicz", "Latoszkowicz", "Kraśnik", "Sławetny rajca dawny kraśnicki (1757)"),
    "Wojciech Marszałkowski": ("Wojciech", "Marszałkowski", "Marszałkowski", "Kraśnik", "Urodzony, syn sławetnego Szymona Marszałkowskiego (1757)"),
    "Szymon Marszałkowski": ("Szymon", "Marszałkowski", "Marszałkowski", "Kraśnik", "Sławetny mieszczanin kraśnicki, deputat Trybunału Zamoyskiego (1757)"),
    "Antoni Okoń": ("Antoni", "Okoń", "Okoń", "Kraśnik", "Uczciwy majster kunsztu szewskiego (1757)"),
    "Dawid Ulanowski": ("Dawid", "Ulanowski", "Ulanowski", "Kraśnik", "Starozakonny majster kunsztu krawieckiego, obywatel kraśnicki (1757)"),
    "Andrzej Kosecki": ("Andrzej", "Kosecki", "Kosecki", "Kraśnik / okolice", "Jegomość Pan, dłużnik krawca D. Ulanowskiego i rzeźnika Srula (1757)"),
    "Srul Rzeźnik": ("Srul", "Rzeźnik", "Rzeźnik", "Kraśnik", "Niewierny rzeźnik, obywatel kraśnicki (1757)"),
    "Dominik Frankiewicz": ("Dominik", "Frankiewicz", "Frankiewicz", "Kraśnik", "Urodzony, organista konwentu kraśnickiego (1757)"),
    "Marcin Koza": ("Marcin", "Koza", "Koza", "Kraśnik", "Uczciwy posiadacz ćwierci pola i chałupy (1757)"),
    "Wawrzyniec Janczorkiewicz": ("Wawrzyniec", "Janczorkiewicz", "Janczorkiewicz, Janczarek?", "Kraśnik", "Uczciwy strona sporu o sukcesję ćwierci pola i chałupy (1757)"),
    "Wawrzyniec Janczarek": ("Wawrzyniec", "Janczorkiewicz", "Janczorkiewicz, Janczarek?", "Kraśnik", "Uczciwy strona sporu o sukcesję ćwierci pola i chałupy (1757)"),
    "Andrzej Janczorkiewicz": ("Andrzej", "Janczorkiewicz", "Janczorkiewicz, Jędrzej", "Kraśnik", "Uczciwy strona w tekście polskim sporu z Marcinem Kozą (1757)"),
    "Zofia Witkowska": ("Zofia", "Witkowska", "Witkowska", "Kraśnik", "Starozakonna aktorka w sporze o długi z W. Szafrańskim (1757)"),
    "Lejba Pantolowicz": ("Lejba", "Pantolowicz", "Pantolowicz, Pantełowicz?, Lepon?", "Kraśnik", "Starozakonny aktor w sprawie z F. Barankiewiczem o 10 złt (1757)"),
}

SKIP_NO_FULLNAME = {
    "Wojewódzkie Archiwum Państwowe w Lublinie",
    "F. Doliński",
    "Konopacki",
    "Rojza",
    "Kachna wdowa",
    "Wójt kraśnicki",
}

gen_data = []
index_map = {}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia):
    key = (imie, nazwisko)
    if key not in index_map:
        rec = {
            "lp": 0,
            "imie": imie,
            "nazwisko": nazwisko,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": "",
            "zakres_lat": "",
            "liczba_wystapien": 0,
            "wystapienia": [],
        }
        gen_data.append(rec)
        index_map[key] = rec
    rec = index_map[key]
    existing = {(w["skan"], w["rok"], w["rola"]) for w in rec["wystapienia"]}
    for w in wystapienia:
        tup = (w["skan"], w["rok"], w["rola"])
        if tup not in existing:
            rec["wystapienia"].append(w)
            existing.add(tup)
    rec["liczba_wystapien"] = len(rec["wystapienia"])
    seen_skany = []
    for w in sorted(rec["wystapienia"], key=lambda x: x["skan"]):
        tag = f"#{w['skan']}"
        if tag not in seen_skany:
            seen_skany.append(tag)
    rec["skany_roboczo"] = ", ".join(seen_skany)
    years = sorted({int(w["rok"]) for w in rec["wystapienia"] if str(w["rok"]).isdigit()})
    if years:
        rec["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"


for rec in main_data:
    nr = int(rec["nr_skanu"])
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    rok_match = re.findall(r"\b17\d{2}\b|\b18\d{2}\b", rec.get("data_rok", ""))
    rok = rok_match[0] if rok_match else "1757"
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        rola = role_match.group(1).strip() if role_match else "Wystąpienie"
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        if entity in SKIP_NO_FULLNAME:
            continue
        if entity not in CANON:
            raise ValueError(f"Nieznany podmiot w skanie #{nr}: {entity!r}")
        imie, nazwisko, wariant, miejsce, funkcja = CANON[entity]
        merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, [{"skan": nr, "rok": rok, "rola": rola}])

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

out_json = "/home/ubuntu/workspace/Gen/gen_data_j37_part1.json"
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

out_csv = "/home/ubuntu/workspace/Gen/krasnik_j37_slownik_genealogiczny.csv"
with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja społeczna / zawód", "Skany źródłowe", "Zakres lat", "Liczba wzmianek", "Warianty nazwiska"])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p["wariant_nazwiska"],
        ])

total_mentions = sum(p["liczba_wystapien"] for p in gen_data)
print(f"Zapisano {len(gen_data)} profili ({total_mentions} wzmianek) do {out_json} i {out_csv}")
