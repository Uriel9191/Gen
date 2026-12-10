#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part6.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#150 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part6.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part5.json", "r", encoding="utf-8") as f:
    part5_gen = json.load(f)

profiles = {}
order = []

for rec in part5_gen:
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


# --- Osoby i podmioty ze skanów #126-#145 (komisje 1737, 1738 i początek 1744) ---
merge_or_add("Jardzyk", "Wojciech", "Wojciech Jardzyk", "Góry i Podlesie", "poborca przedmiejski", [
    w(126, 1737, "poborca z Gór i Podlesia (percepta 59 zł 25 gr, retenta 13 zł)", "Rachunki skarbowe 1737"),
])
merge_or_add("Łysak", "Kazimierz", "Kazimierz Łysak", "Przedmieście Zarzecze", "poborca przedmiejski", [
    w(126, 1737, "poborca z Zarzecza (percepta 610 zł 23 gr, retenta 189 zł 7 gr)", "Rachunki skarbowe 1737"),
    w(148, 1744, "Sympla 1744 (20 gr)", "Sympla 1744"),
])
merge_or_add("Pinkwas", "(nieboszczyk)", "Pinkwas (nieboszczyk)", "Kraśnik (mieszkańcy / kupcy)", "wierzyciel miejski", [
    w(126, 1737, "zalecenie spłaty długu za zboże dla przedmieszczan", "Rachunki skarbowe 1737"),
])
merge_or_add("Ekonom Generalny", "Pan Miecznik (nieboszczyk)", "Pan Miecznik Ekonom Generalny (nieboszczyk)", "Ordynacja Zamojska", "ekonom generalny", [
    w(127, 1737, "wspomnienie dekretu z 3 IX 1733 r.", "Dekret przedelekcyjny XII 1737"),
    w(128, 1737, "dublet klatki #127", "Dublet mikrofilmu"),
])
merge_or_add("Grzymek", "Mikołaj", "Mikołaj Grzymek", "Góry i Podlesie", "ławnik, przedmieszczanin", [
    w(127, 1737, "skazany na drugie więzienie i podwójną grzywnę za nieoddanie rachunku", "Dekret przedelekcyjny XII 1737"),
    w(128, 1737, "dublet klatki #127", "Dublet mikrofilmu"),
    w(132, 1737, "obrany ławnikiem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(148, 1744, "Sympla 1744 (20 gr)", "Sympla 1744"),
])
merge_or_add("Magistrat", "Kraśnicki", "Magistrat Kraśnicki", "Miasto Kraśnik", "władza miejska", [
    w(127, 1737, "sąd przedelekcyjny XII 1737", "Dekret przedelekcyjny XII 1737"),
    w(128, 1737, "dublet klatki #127", "Dublet mikrofilmu"),
    w(130, 1737, "wyrok więzienia i 50 funtów wosku na kościół", "Dekret karny XII 1737"),
    w(131, 1737, "strona w sporze z Synagogą", "Dekret przeciwko Synagodze XII 1737"),
    w(136, 1738, "zapowiedź rozliczenia i elekcji 30 XII 1738", "Komisja elekcyjna 30 XII 1738"),
    w(139, 1738, "ordynacja komisarska o rachunkach i kwitach", "Ordynacja komisarska 30 XII 1738"),
    w(140, 1738, "napomnienie o karności i świętach niedzielnych", "Ordynacja komisarska 30 XII 1738"),
    w(141, 1738, "obowiązek naprawy parkanów, dróg i bram", "Ordynacja komisarska 30 XII 1738"),
    w(142, 1738, "nakaz urzędowania kwartałami", "Ordynacja komisarska 30 XII 1738"),
    w(143, 1738, "nakaz spłaty długów i ściągnięcia retentów", "Remanenta i długi 30 XII 1738"),
    w(144, 1738, "końcowe zalecenie sumiennego sprawowania urzędu", "Podpis komisarza 30 XII 1738"),
    w(145, 1744, "zwołanie przedelekcyjnych rachunków 25 IV 1744", "Komisja elekcyjna 25 IV 1744"),
])
merge_or_add("Pilaszkiewicz", "Wawrzyniec", "Wawrzyniec Pilaszkiewicz", "Miasto Kraśnik", "ustępujący rajca / burmistrz", [
    w(129, 1737, "wymieniony wśród ustępującego Magistratu", "Dekret przedelekcyjny XII 1737"),
])
merge_or_add("Szankiewicz", "Szymon", "Szymon Szankiewicz", "Miasto Kraśnik", "wójt, burmistrz", [
    w(129, 1737, "ustępujący członek Magistratu", "Dekret przedelekcyjny XII 1737"),
    w(132, 1737, "obrany wójtem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany wójtem miejskim (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(149, 1744, "Regestr Pogłównego 1744 (2 zł 10 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Marszałek", "Szymon", "Szymon Marszałek", "Miasto Kraśnik", "burmistrz, deputat na Trybunał", [
    w(129, 1737, "ustępujący członek Magistratu", "Dekret przedelekcyjny XII 1737"),
    w(132, 1737, "obrany burmistrzem (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(134, 1738, "aktor w sprawie przeciw Synagodze o 300 zł i 324 zł", "Dekret komisarski 3 I 1738"),
    w(138, 1738, "obrany deputatem na Trybunał (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(139, 1738, "odesłany z przysięgą na Trybunał Zamoyski", "Ordynacja komisarska 30 XII 1738"),
    w(149, 1744, "Regestr Pogłównego 1744 (1 zł 1 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Zdybowicz", "Jędrzej", "Jędrzej Zdybowicz", "Miasto Kraśnik", "burmistrz", [
    w(129, 1737, "ustępujący członek Magistratu", "Dekret przedelekcyjny XII 1737"),
    w(132, 1737, "obrany burmistrzem (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany burmistrzem (30 XII 1738, jako Andrzej)", "Elekcja Magistratu XII 1738"),
])
merge_or_add("Synagoga", "Kraśnicka", "Synagoga, Żydzi Kraśniccy", "Miasto Kraśnik (gmina żydowska)", "gmina żydowska", [
    w(129, 1737, "zarzuty o pieczenie chleba i gorzałkę w święta oraz kucharki katolickie", "Dekret przedelekcyjny XII 1737"),
    w(130, 1737, "skarga mieszczan przeciwko Synagodze", "Dekret karny XII 1737"),
    w(131, 1737, "skazana na 200 grzywien na kościół, 14 grzywien sądowi i 4 niedziele więzienia", "Dekret przeciwko Synagodze XII 1737"),
    w(134, 1738, "pozwana o 300 zł na parkany i 324 zł z taryfy komisarzy", "Dekret komisarski 3 I 1738"),
    w(135, 1738, "nakaz przedłożenia kwitu lub zapłaty do Skarbu Miejskiego", "Dekret komisarski 3 I 1738"),
    w(140, 1738, "zakaz naruszania świąt", "Ordynacja komisarska 30 XII 1738"),
    w(141, 1738, "zakaz pieczenia chleba i trzymania kucharek katolickich", "Ordynacja komisarska 30 XII 1738"),
    w(142, 1738, "rygor konfiskaty fortun i wygnania dla nieposłusznych", "Ordynacja komisarska 30 XII 1738"),
    w(143, 1738, "uregulowanie rzetelnych długów miejskich u Żydów", "Remanenta i długi 30 XII 1738"),
])
merge_or_add("Proboszcz", "Kraśnicki (JM Ksiądz)", "Ksiądz Proboszcz Kraśnicki", "Kościół parafialny w Kraśniku", "duchowny", [
    w(130, 1737, "odbiorca 50 funtów wosku z kary Magistratu", "Dekret karny XII 1737"),
    w(131, 1737, "odbiorca 200 grzywien z kary Synagogi na reparację kościoła", "Dekret przeciwko Synagodze XII 1737"),
])
merge_or_add("Kowal", "Franciszek", "Franciszek Kowal", "Miasto Kraśnik", "burmistrz", [
    w(132, 1737, "obrany burmistrzem (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany burmistrzem (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(149, 1744, "Regestr Pogłównego 1744 (1 zł 1 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Sidacz", "Stanisław", "Stanisław Sidacz, Sidacki", "Miasto Kraśnik", "burmistrz", [
    w(132, 1737, "obrany burmistrzem (XII 1737)", "Elekcja Magistratu XII 1737"),
])
merge_or_add("Okoń", "Mikołaj", "Mikołaj Okoń, Okoniewicz", "Miasto Kraśnik", "deputat, koekwator", [
    w(132, 1737, "obrany deputatem na Trybunał Zamoyski (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
    w(147, 1744, "Sympla 1744 (6 gr)", "Sympla 1744"),
])
merge_or_add("Sadowski", "Andrzej", "Andrzej Sadowski, Pisarz Miejski (Andrzej Sadowski)", "Miasto Kraśnik", "pisarz miejski, koekwator", [
    w(132, 1737, "obrany pisarzem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany pisarzem miejskim (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(142, 1738, "obowiązek płacenia sympli z pól i gruntów ponad pensję łanową", "Ordynacja komisarska 30 XII 1738"),
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
    w(149, 1744, "zobowiązany do spisywania regestrów; Regestr Pogłównego 1744 (1 zł 1 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Połokowicz", "Franciszek", "Franciszek Połokowicz", "Miasto Kraśnik", "ławnik, mieszczanin", [
    w(132, 1737, "obrany ławnikiem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(150, 1744, "Regestr Pogłównego 1744 (1 zł 1 gr + syn 2 zł 2 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Pilaszkiewicz", "Grzegorz", "Grzegorz Pilaszkiewicz", "Miasto Kraśnik", "szafarz miejski", [
    w(132, 1737, "obrany szafarzem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany szafarzem miejskim (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(150, 1744, "Regestr Pogłównego 1744 (1 zł 1 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Wilczyński", "Wojciech", "Wojciech Wilczyński", "Miasto Kraśnik", "szafarz miejski", [
    w(132, 1737, "obrany szafarzem miejskim (XII 1737)", "Elekcja Magistratu XII 1737"),
    w(138, 1738, "obrany szafarzem miejskim (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(147, 1744, "Sympla 1744 (1 zł)", "Sympla 1744"),
    w(150, 1744, "Regestr Pogłównego 1744 (3 zł 3 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Biegaj", "Mikołaj", "Mikołaj Biegaj", "Kraśnik (szafarz)", "szafarz miejski", [
    w(132, 1737, "wymieniony w dopisku jako szafarz", "Elekcja Magistratu XII 1737"),
    w(137, 1738, "rozliczenie ze składek, 7 sympel i pogłównego 1738 r.", "Rachunki skarbowe 1738"),
    w(143, 1738, "remanent gotówkowy 30 zł 17 gr", "Remanenta i długi 30 XII 1738"),
    w(145, 1744, "wykazanie błędu sumowania o 30 zł (do zwrotu 17 gr)", "Komisja elekcyjna 25 IV 1744"),
])
merge_or_add("Dzierżanowski", "F. Grzymała", "F. Grzymała Dzierżanowski", "Ordynacja Zamojska", "komisarz ordynacki", [
    w(132, 1737, "podpis pod elekcją Magistratu XII 1737", "Elekcja Magistratu XII 1737"),
    w(134, 1738, "sędzia komisarski w dekrecie z 3 I 1738", "Dekret komisarski 3 I 1738"),
    w(135, 1738, "podpis pod dekretem z 3 I 1738", "Dekret komisarski 3 I 1738"),
    w(136, 1738, "wspomnienie ubiegłorocznej komisji pana Dzierżanowskiego", "Komisja elekcyjna 30 XII 1738"),
])
merge_or_add("Kommissarz", "Pan", "Pan Kommissarz", "Ordynacja Zamojska", "komisarz", [
    w(133, 1738, "przekreślona nota na fol. 66v", "Brudnopis przekreślony"),
])
merge_or_add("Administrator", "Pan", "Pan Administrator", "Ordynacja Zamojska", "administrator", [
    w(133, 1738, "przekreślona nota na fol. 66v", "Brudnopis przekreślony"),
])
merge_or_add("Strzałkowski", "Benedykt", "Benedykt Strzałkowski, Strzałkowski", "Miasto Kraśnik", "burmistrz, aktor", [
    w(134, 1738, "aktor w sprawie przeciw Synagodze o 300 zł i 324 zł", "Dekret komisarski 3 I 1738"),
    w(138, 1738, "obrany burmistrzem (30 XII 1738)", "Elekcja Magistratu XII 1738"),
])
merge_or_add("Moszkowicz", "Eliasz", "Eliasz Moszkowicz", "Miasto Kraśnik (gmina żydowska)", "starszy synagogi", [
    w(134, 1738, "pozwany od całej Synagogi Kraśnickiej", "Dekret komisarski 3 I 1738"),
])
merge_or_add("Szlomowicz", "Jakub", "Jakub Szlomowicz", "Miasto Kraśnik (gmina żydowska)", "starszy synagogi", [
    w(134, 1738, "pozwany od całej Synagogi Kraśnickiej", "Dekret komisarski 3 I 1738"),
])
merge_or_add("Zamoyski", "Tomasz Antoni", "Tomasz Antoni Zamoyski", "Ordynacja Zamojska", "ordynat zamojski, starosta płoskirowski", [
    w(136, 1738, "zleceniodawca komisji z 30 XII 1738 r.", "Komisja elekcyjna 30 XII 1738"),
    w(145, 1744, "zleceniodawca komisji z 25 IV 1744 r.", "Komisja elekcyjna 25 IV 1744"),
])
merge_or_add("Sawicz", "Stefan", "Stefan Sawicz", "Ordynacja Zamojska", "miecznik buski, komisarz generalny", [
    w(136, 1738, "przewodniczący komisji z 30 XII 1738 r.", "Komisja elekcyjna 30 XII 1738"),
    w(144, 1738, "podpis pod ordynacją i dopiskiem na marginesie (30 XII 1738)", "Podpis komisarza 30 XII 1738"),
    w(145, 1744, "przewodniczący komisji z 25 IV 1744 r.", "Komisja elekcyjna 25 IV 1744"),
])
merge_or_add("Czeleja", "Jan", "Jan Czeleja", "Przedmieście Piasek", "egzaktor, wójt przedmiejski, koekwator", [
    w(137, 1738, "egzaktor z Przedmieścia Piaskowego (413 zł 25 gr)", "Rachunki skarbowe 1738"),
    w(143, 1738, "remanent gotówkowy 3 zł 6 gr", "Remanenta i długi 30 XII 1738"),
    w(145, 1744, "wójt przedmiejski (do wypłacenia 3 zł 6 gr)", "Komisja elekcyjna 25 IV 1744"),
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
    w(147, 1744, "Sympla 1744 (1 zł 25 gr)", "Sympla 1744"),
])
merge_or_add("Taraszkiewicz", "Matyasz", "Matyasz Taraszkiewicz", "Przedmieście Piasek", "egzaktor, wójt przedmiejski", [
    w(137, 1738, "egzaktor z Przedmieścia Piaskowego (413 zł 25 gr)", "Rachunki skarbowe 1738"),
    w(143, 1738, "remanent gotówkowy 3 zł 6 gr", "Remanenta i długi 30 XII 1738"),
    w(145, 1744, "wójt przedmiejski (do wypłacenia 3 zł 6 gr)", "Komisja elekcyjna 25 IV 1744"),
])
merge_or_add("Białkowski", "Bartosz", "Bartosz Białkowski", "Przedmieście Zarzecze", "egzaktor przedmiejski", [
    w(137, 1738, "percepta z Zarzecza (456 zł 25 gr)", "Rachunki skarbowe 1738"),
    w(138, 1738, "expensa z Zarzecza (447 zł 15 gr)", "Elekcja Magistratu XII 1738"),
])
merge_or_add("Wołczko", "Kawiec? / Karzec?", "Kawiec Wołczko?, Karzec Wołczko?", "Góry i Podlesie", "egzaktor przedmiejski", [
    w(138, 1738, "percepta z Gór i Podlesia (327 zł 20 gr)", "Elekcja Magistratu XII 1738"),
])
merge_or_add("Łożoniak", "Adam", "Adam Łożoniak", "Miasto Kraśnik", "burmistrz, mieszczanin", [
    w(138, 1738, "obrany burmistrzem (30 XII 1738)", "Elekcja Magistratu XII 1738"),
    w(147, 1744, "Sympla 1744 (12 gr)", "Sympla 1744"),
    w(150, 1744, "Regestr Pogłównego 1744 (2 zł 2 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Deputaci", "(Magistratu)", "Deputaci", "Miasto Kraśnik", "deputaci", [
    w(140, 1738, "odbiorcy pogłównego", "Ordynacja komisarska 30 XII 1738"),
])
merge_or_add("Rzadkowski", "(egzaktor)", "Rzadkowski", "Kraśnik (przedmieścia)", "egzaktor", [
    w(143, 1738, "remanent gotówkowy 9 zł 21 gr 6 szel.", "Remanenta i długi 30 XII 1738"),
])
merge_or_add("Witecha", "(egzaktor)", "Witecha", "Kraśnik (przedmieścia)", "egzaktor", [
    w(143, 1738, "remanent gotówkowy 11 zł 26 gr", "Remanenta i długi 30 XII 1738"),
])
merge_or_add("Firzer", "Jan", "Jan Firzer", "Miasto Kraśnik", "mieszczanin", [
    w(144, 1738, "oddalenie nieudowodnionych zarzutów przeciw przeszłemu Magistratowi", "Podpis komisarza 30 XII 1738"),
    w(146, 1744, "Sympla 1744 (10 gr)", "Sympla 1744"),
    w(149, 1744, "Regestr Pogłównego 1744 (2 zł 17 gr)", "Regestr pogłównego 1744"),
])
merge_or_add("Młynarski", "Domin", "Domin Młynarski", "Miasto Kraśnik", "mieszczanin", [
    w(144, 1738, "napomnienie za nieuzasadnione zeznania przeciw Magistratowi", "Podpis komisarza 30 XII 1738"),
])

# --- Koekwatorzy i podatnicy ze skanów #146-#150 (Sympla 1744 i Regestr Pogłównego 1744) ---
merge_or_add("Sroka", "Jan", "Jan Sroka", "Miasto Kraśnik", "koekwator", [
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
])
merge_or_add("Piotrowczyk", "Augustyn", "Augustyn Piotrowczyk", "Przedmieście Zarzecze", "koekwator, przedmieszczanin", [
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
    w(147, 1744, "Sympla 1744 (1 zł 15 gr)", "Sympla 1744"),
])
merge_or_add("Kilianek", "Stanisław", "Stanisław Kilianek", "Przedmieście Zarzecze", "koekwator, przedmieszczanin", [
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r.", "Sympla 1744"),
    w(147, 1744, "Sympla 1744 (25 gr)", "Sympla 1744"),
])
merge_or_add("Tokarczyk", "Antoni", "Antoni Tokarczyk (z Zalków)", "Przedmieście Zalki", "koekwator", [
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r. z Zalków", "Sympla 1744"),
])
merge_or_add("Tokarczyk", "Antoni", "Antoni Tokarczyk (z Piasku), Antoni Tokarczyk", "Przedmieście Piasek", "koekwator, przedmieszczanin", [
    w(146, 1744, "wyznaczony koekwatorem Sympli 1744 r. z Piasku", "Sympla 1744"),
    w(147, 1744, "Sympla 1744 (15 gr)", "Sympla 1744"),
    w(150, 1744, "Regestr Pogłównego 1744 (2 zł 2 gr)", "Regestr pogłównego 1744"),
])

sympla_1744_146 = [
    ("Kosidło", "Franciszek", "Franciszek Kosidło", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Dudek", "Szymon", "Szymon Dudek", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Szymura", "Michał", "Michał Szymura", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Zanieski", "Antoni", "Antoni Zanieski", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Wolak", "Matyasz", "Matyasz Wolak", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Ślusarz", "Jakub", "Jakub Ślusarz", "Miasto Kraśnik", "mieszczanin, ślusarz", "10 gr"),
    ("Paprzyk", "Stanisław", "Stanisław Paprzyk", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Drąga", "Matyasz", "Matyasz Drąga", "Miasto Kraśnik", "mieszczanin", "22 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", "22 gr"),
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1744_146:
    merge_or_add(naz, im, war, miej, funk, [w(146, 1744, f"Sympla 1744 ({kw})", "Sympla 1744")])

sympla_1744_147 = [
    ("Zychowska", "Wdowa", "Wdowa Zychowska", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Kość", "Jan", "Jan Kość", "Miasto Kraśnik", "mieszczanin", "6 gr"),
    ("Latosiewicz", "Matyasz", "Matyasz Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł 2 gr"),
    ("Zdybowiczowa", "Wdowa", "Wdowa Zdybowiczowa", "Miasto Kraśnik", "wdowa", "6 gr"),
    ("Latosiewiczowa", "Wdowa", "Wdowa Latosiewiczowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Łożoniak", "Wawrzyniec", "Wawrzyniec Łożoniak", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Sidaczowa", "Wdowa", "Sidaczowa wdowa", "Miasto Kraśnik", "wdowa", "10 gr"),
    ("Kępa", "Grzegorz", "Grzegorz Kępa", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Kępa", "Antoni", "Antoni Kępa", "Miasto Kraśnik", "mieszczanin", "1 zł 10 gr"),
    ("Barankiewicz", "Franciszek", "Franciszek Barankiewicz", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Barankiewicz", "Kazimierz", "Kazimierz Barankiewicz", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Młynarski", "Kazimierz", "Kazimierz Młynarski", "Miasto Kraśnik", "mieszczanin", "5 gr"),
    ("Młynarski", "Dominik", "Dominik Młynarski", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Ponikowski", "Kazimierz", "Kazimierz Ponikowski", "Miasto Kraśnik", "mieszczanin", "1 zł"),
    ("Połokowicz", "Wojciech", "Wojciech Połokowicz", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Strzałkowska", "Wdowa", "Strzałkowska wdowa", "Miasto Kraśnik", "wdowa", "10 gr"),
    ("Witkowa", "Wdowa", "Witkowa wdowa, Wdowa Witkowa", "Miasto Kraśnik", "wdowa", "10 gr"),
    ("Boguła", "Andrzej", "Andrzej Boguła", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Puczyński", "Grzegorz", "Grzegorz Puczyński", "Miasto Kraśnik", "mieszczanin", "12 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Miasto Kraśnik", "mieszczanin", "20 gr"),
    ("Lachon", "Kazimierz", "Kazimierz Lachon", "Miasto Kraśnik", "mieszczanin", "10 gr"),
    ("Kacimirski", "Balcer", "Balcer Kacimirski", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński", "Miasto Kraśnik", "mieszczanin", "15 gr"),
    ("Cieśla", "Józef", "Józef Cieśla", "Miasto Kraśnik", "mieszczanin, cieśla", "20 gr"),
    ("Chmurowiczowa", "Wdowa", "Chmurowiczowa wdowa", "Miasto Kraśnik", "wdowa", "3 gr"),
    ("Jardzyk", "Jan", "Jan Jardzyk", "Miasto Kraśnik", "mieszczanin", "1 zł 10 gr"),
    ("Macąb", "Łukasz", "Łukasz Macąb", "Miasto Kraśnik", "mieszczanin", "4 gr"),
    ("Keykowa", "Jędrzejowa", "Jędrzejowa Keykowa", "Miasto Kraśnik", "mieszkanka", "12 gr"),
    ("Pilaszkiewicz", "Antoni", "Antoni Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "3 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Wolak", "Stanisław", "Stanisław Wolak", "Przedmieście Piasek", "przedmieszczanin", "1 zł 20 gr"),
    ("Antonikowa", "Wdowa", "Antonikowa wdowa", "Przedmieście Piasek", "wdowa", "10 gr"),
    ("Tokarczykowa", "Kazimierzowa", "Kazimierzowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Piasek", "przedmieszczanin", "3 gr"),
    ("Pašek", "Jan", "Jan Pašek", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Bieniek", "Paweł", "Paweł Bieniek", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Rząd...", "Bartłomiej", "Bartłomiej Rząd...", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Jeś", "Wawrzyniec", "Wawrzyniec Jeś", "Przedmieście Piasek", "przedmieszczanin", "1 zł 5 gr"),
    ("Nowak", "Tomasz", "Tomasz Nowak", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Rymarczyk", "Matheusz", "Matheusz Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "3 gr"),
    ("Komor...", "Jaśkiewiczowa", "Jaśkiewiczowa Komor...", "Przedmieście Piasek", "mieszkanka", "6 gr"),
    ("Tokarczyk", "Wojciech", "Wojciech Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "12 gr"),
    ("Laganka", "Jan", "Jan Laganka", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Łapka", "Matyasz", "Matyasz Łapka", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "25 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Czeleja", "Matyasz", "Matyasz Czeleja", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Nowaczek", "Mikołaj", "Mikołaj Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "1 zł 15 gr"),
    ("Tokarczykowa", "Pawłowa", "Pawłowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "15 gr"),
    ("Wiatrkowa", "Wdowa", "Wiatrkowa wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Walkowa", "Wdowa", "Walkowa wdowa", "Przedmieście Piasek", "wdowa", "15 gr"),
    ("Młynarz", "Jakub", "Jakub Młynarz", "Przedmieście Piasek", "przedmieszczanin, młynarz", "20 gr"),
    ("Tokarczyk", "Kazimierz", "Kazimierz Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "25 gr"),
    ("Kępa", "Jan", "Jan Kępa", "Przedmieście Piasek", "przedmieszczanin", "1 zł 10 gr"),
    ("Troyczak", "Wojciech", "Wojciech Troyczak", "Przedmieście Piasek", "przedmieszczanin", "10 gr"),
    ("Rzadkowski", "Jędrzej", "Jędrzej Rzadkowski", "Przedmieście Piasek", "przedmieszczanin", "20 gr"),
    ("Jajczyk", "Antoni", "Antoni Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Garczyński", "Jan", "Jan Garczyński", "Przedmieście Piasek", "przedmieszczanin", "1 zł"),
    ("Bartoszkówna", "Zofia", "Zofia Bartoszkówna", "Przedmieście Piasek", "mieszkanka", "12 gr"),
    ("Troyczak", "Józef", "Józef Troyczak", "Przedmieście Piasek", "przedmieszczanin", "15 gr"),
    ("Jardzyk", "Grzegorz", "Grzegorz Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Decykowa", "Wdowa", "Decykowa wdowa", "Przedmieście Zarzecze", "wdowa", "5 gr"),
    ("Wiatrek", "Jan", "Jan Wiatrek", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Łachan", "Tomasz", "Tomasz Łachan", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Wardęga", "Łukasz", "Łukasz Wardęga", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Ćwieka", "Kazimierz", "Kazimierz Ćwieka", "Przedmieście Zarzecze", "przedmieszczanin", "12 gr"),
    ("Jardzikowa", "Wdowa", "Jardzikowa wdowa", "Przedmieście Zarzecze", "wdowa", "25 gr"),
    ("Rodzenkowa", "Wdowa", "Rodzenkowa wdowa", "Przedmieście Zarzecze", "wdowa", "20 gr"),
    ("Rodzenek", "Piotr", "Piotr Rodzenek", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 10 gr"),
    ("Politanski", "Jan", "Jan Politanski", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1744_147:
    merge_or_add(naz, im, war, miej, funk, [w(147, 1744, f"Sympla 1744 ({kw})", "Sympla 1744")])

sympla_1744_148 = [
    ("Przepań", "Mikołaj", "Mikołaj Przepań", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Kosaczek", "Sebastyan", "Sebastyan Kosaczek", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Rymarczyk", "Jędrzej", "Jędrzej Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Rymarczyk", "Marcin", "Marcin Rymarczyk", "Przedmieście Zarzecze", "przedmieszczanin", "10 gr"),
    ("Kieliszek", "Szymon", "Szymon Kieliszek", "Przedmieście Zarzecze", "przedmieszczanin", "25 gr"),
    ("Przybylski", "Jędrzej", "Jędrzej Przybylski", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Rzadkowski", "Bartłomiej", "Bartłomiej Rzadkowski", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 10 gr"),
    ("Olichowski", "Józef", "Józef Olichowski", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Dubacowa", "Wdowa", "Dubacowa wdowa", "Przedmieście Zarzecze", "wdowa", "25 gr"),
    ("Grządka", "Wojciech", "Wojciech Grządka", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Kowal", "Grzegorz", "Grzegorz Kowal", "Przedmieście Zarzecze", "przedmieszczanin", "15 gr"),
    ("Troyczak", "Tomasz", "Tomasz Troyczak", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Biegaj", "Paweł", "Paweł Biegaj", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 15 gr"),
    ("Wójcik", "Stanisław", "Stanisław Wójcik", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Czelej", "Krzysztof", "Krzysztof Czelej", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Jardzyk", "Józef", "Józef Jardzyk", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł 10 gr"),
    ("Koza", "Wojciech", "Wojciech Koza", "Przedmieście Zarzecze", "przedmieszczanin", "1 zł"),
    ("Koza", "Marcin", "Marcin Koza", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Rudzeń", "Paweł", "Paweł Rudzeń", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Młynarczekowa", "Wdowa", "Młynarczekowa wdowa", "Przedmieście Zarzecze", "wdowa", "15 gr"),
    ("Piotrowczyk", "Stanisław", "Stanisław Piotrowczyk", "Przedmieście Zarzecze", "przedmieszczanin", "20 gr"),
    ("Michot", "Wojciech", "Wojciech Michot", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Kępa", "Tomasz", "Tomasz Kępa", "Góry i Podlesie", "przedmieszczanin", "1 zł 20 gr"),
    ("Młynarczyk", "Tomasz", "Tomasz Młynarczyk", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Grzymek", "Krzysztof", "Krzysztof Grzymek", "Góry i Podlesie", "przedmieszczanin", "1 zł 6 gr"),
    ("Troyczak", "Jakub", "Jakub Troyczak", "Góry i Podlesie", "przedmieszczanin", "1 zł 20 gr"),
    ("Strażniczek", "Matyasz", "Matyasz Strażniczek", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Ziętak", "Andrzej", "Andrzej Ziętak", "Góry i Podlesie", "przedmieszczanin", "3 gr"),
    ("Tokarczyk", "Antoni", "Antoni Tokarczyk", "Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Kusakowa", "Wdowa", "Kusakowa wdowa", "Góry i Podlesie", "wdowa", "25 gr"),
    ("Wilczyński", "Antoni", "Antoni Wilczyński", "Góry i Podlesie", "przedmieszczanin", "1 zł 5 gr"),
    ("Łapka", "Józef", "Józef Łapka", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Zdyb", "Bartłomiej", "Bartłomiej Zdyb", "Góry i Podlesie", "przedmieszczanin", "12 gr"),
    ("Ćwieka", "Jan", "Jan Ćwieka", "Góry i Podlesie", "przedmieszczanin", "1 zł 10 gr"),
    ("Wilczyński", "Matyasz", "Matyasz Wilczyński", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Wardęga", "Wojciech", "Wojciech Wardęga", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Furman", "Błażej", "Błażej Furman", "Góry i Podlesie", "przedmieszczanin", "20 gr"),
    ("Kawka", "Mikołaj", "Mikołaj Kawka", "Góry i Podlesie", "przedmieszczanin", "10 gr"),
    ("Świetliczka", "Wdowa", "Świetliczka wdowa", "Góry i Podlesie", "wdowa", "8 gr"),
    ("Szustakowa", "Wdowa", "Szustakowa wdowa", "Góry i Podlesie", "wdowa", "7 gr"),
    ("Koza", "Józef", "Józef Koza", "Góry i Podlesie", "przedmieszczanin", "6 gr"),
    ("Ćwieka", "Marcin", "Marcin Ćwieka", "Góry i Podlesie", "przedmieszczanin", "1 zł"),
    ("Zakoński", "Wojciech", "Wojciech Zakoński", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Boguta", "Jan", "Jan Boguta", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
    ("Jardzyk", "Wawrzyniec", "Wawrzyniec Jardzyk", "Góry i Podlesie", "przedmieszczanin", "25 gr"),
    ("Latosiewicz", "Jakub", "Jakub Latosiewicz", "Góry i Podlesie", "przedmieszczanin", "15 gr"),
]
for naz, im, war, miej, funk, kw in sympla_1744_148:
    merge_or_add(naz, im, war, miej, funk, [w(148, 1744, f"Sympla 1744 ({kw})", "Sympla 1744")])

poglowne_1744_149 = [
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Szymura", "Michał", "Michał Szymura", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Stachowicz", "Kazimierz", "Kazimierz Stachowicz", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Połokowicz", "Andrzej", "Andrzej Połokowicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Sulkowski", "Antoni", "Antoni Sulkowski", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Zdyb", "Stanisław", "Stanisław Zdyb", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Zdyb", "Jan", "Jan Zdyb", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Zanieski", "Antoni", "Antoni Zanieski", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Wolak", "Matyasz", "Matyasz Wolak", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Janczyk", "Stanisław", "Stanisław Janczyk", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
]
for naz, im, war, miej, funk, kw in poglowne_1744_149:
    merge_or_add(naz, im, war, miej, funk, [w(149, 1744, f"Regestr Pogłównego 1744 ({kw})", "Regestr pogłównego 1744")])

poglowne_1744_150 = [
    ("Ślusarz", "Jakub", "Jakub Ślusarz", "Miasto Kraśnik", "mieszczanin, ślusarz", "2 zł 2 gr"),
    ("Drąga", "Matyasz", "Matyasz Drąga", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Gierka", "Michał", "Michał Gierka", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Brygida", "Wojciech", "Wojciech Brygida", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Młynarz", "Jan", "Jan Młynarz", "Miasto Kraśnik", "mieszczanin, młynarz", "3 zł 3 gr"),
    ("Połokowicz", "Piotr", "Piotr Połokowicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Latosiewicz", "Antoni", "Antoni Latosiewicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Zychowa", "Wdowa", "Zychowa wdowa", "Miasto Kraśnik", "wdowa", "15 gr"),
    ("Latosiewicz", "Matyasz", "Matyasz Latosiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Zdybowiczowa", "Szymonowa", "Szymonowa Zdybowiczowa", "Miasto Kraśnik", "mieszkanka", "15 gr"),
    ("Latosiewiczowa", "Wdowa", "Latosiewiczowa wdowa", "Miasto Kraśnik", "wdowa", "15 gr"),
    ("Szubciński", "Antoni", "Antoni Szubciński", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Korol", "Marcin", "Marcin Korol", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Młynarski", "Dominik", "Dominik Młynarski", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Łożoniak", "Michał", "Michał Łożoniak", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Fundoniak", "Łukasz", "Łukasz Fundoniak", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Łożoniak", "Wawrzyniec", "Wawrzyniec Łożoniak", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Wojtowiczówna", "(brak imienia)", "Wojtowiczówna", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Okoń", "Jan", "Jan Okoń", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Okoń", "Antoni", "Antoni Okoń", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Sidaczowa", "Wdowa", "Sidaczowa wdowa", "Miasto Kraśnik", "wdowa", "16 gr"),
    ("Ponikowska", "Łukaszowa", "Łukaszowa Ponikowska", "Miasto Kraśnik", "mieszkanka", "16 gr"),
    ("Barankiewicz", "Franciszek", "Franciszek Barankiewicz", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Janczyk", "Franciszek", "Franciszek Janczyk", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Młynarczyk", "Kazimierz", "Kazimierz Młynarczyk", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Połokowicz", "Wojciech", "Wojciech Połokowicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Kępa", "Antoni", "Antoni Kępa", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Witkowa", "Wdowa", "Wdowa Witkowa", "Miasto Kraśnik", "wdowa", "1 zł 1 gr"),
    ("Boguła", "Andrzej", "Andrzej Boguła", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Tokarczykowa", "Adamowa", "Adamowa Tokarczykowa", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Piasecki", "Augustyn", "Augustyn Piasecki", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Lachon", "Kazimierz", "Kazimierz Lachon", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Kacimirski", "Balcer", "Balcer Kacimirski", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Pilaszkiewicz", "Kazimierz", "Kazimierz Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Jardzyk", "Jan", "Jan Jardzyk", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Chmurowiczowa", "Wdowa", "Chmurowiczowa wdowa", "Miasto Kraśnik", "wdowa", "1 zł 1 gr"),
    ("Pilaszkiewicz", "Antoni", "Antoni Pilaszkiewicz", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Macąb", "Łukasz", "Łukasz Macąb", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Winniczek", "Michał", "Michał Winniczek", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Skakba", "Adam", "Adam Skakba", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Winniczek", "Antoni", "Antoni Winniczek", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Balysa", "Stanisław", "Stanisław Balysa", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Winniczek", "Garczarek", "Garczarek Winniczek", "Miasto Kraśnik", "mieszczanin", "1 zł 1 gr"),
    ("Stachowiczowa", "Sobkowa", "Sobkowa Stachowiczowa", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Łysina", "Marcinowa", "Marcinowa Łysina", "Miasto Kraśnik", "mieszkanka (z córką)", "1 zł 10 gr"),
    ("Wieczorkowa", "Łukaszowa", "Łukaszowa Wieczorkowa", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Zdybiowa", "Wdowa", "Zdybiowa wdowa", "Miasto Kraśnik", "wdowa", "1 zł 1 gr"),
    ("Woźniczówna", "Dudkowa", "Dudkowa Woźniczówna", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Kaczkówna", "Agnieszka", "Agnieszka Kaczkówna", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Kaczkówna", "Krzyska", "Krzyska Kaczkówna", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Gorczyczonka", "Anna", "Anna Gorczyczonka", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Banachówna", "Jadwiga", "Jadwiga Banachówna", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Zysikówna", "Wdowa", "Zysikówna wdowa", "Miasto Kraśnik", "wdowa", "1 zł 1 gr"),
    ("Boguczonka", "Petryna", "Petryna Boguczonka", "Miasto Kraśnik", "mieszkanka", "1 zł 1 gr"),
    ("Rogalski", "Walenty", "Walenty Rogalski", "Miasto Kraśnik", "mieszczanin", "2 zł 2 gr"),
    ("Tkaczyk", "Paweł", "Paweł Tkaczyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Wolak", "Stanisław", "Stanisław Wolak", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Antonikowa", "Wdowa", "Antonikowa wdowa", "Przedmieście Piasek", "wdowa", "1 zł 1 gr"),
    ("Pašek", "Jan", "Jan Pašek", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Bieniek", "Paweł", "Paweł Bieniek", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Łapka", "Matyasz", "Matyasz Łapka", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Łapka", "Bartosz", "Bartosz Łapka", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Nowak", "Tomasz", "Tomasz Nowak", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Jeś", "Wawrzyniec", "Wawrzyniec Jeś", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Rymarczyk", "Matheusz", "Matheusz Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Tokarczykowa", "Szymonowa", "Szymonowa Tokarczykowa", "Przedmieście Piasek", "mieszkanka", "1 zł 1 gr"),
    ("Tokarczyk", "Wojciech", "Wojciech Tokarczyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Laganka", "Jan", "Jan Laganka", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Jajczyk", "Jan", "Jan Jajczyk", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Zdyb", "Marcin", "Marcin Zdyb", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Czeleja", "Matyasz", "Matyasz Czeleja", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
    ("Czeleja", "Wojciech", "Wojciech Czeleja", "Przedmieście Piasek", "przedmieszczanin", "1 zł 1 gr"),
    ("Nowaczek", "Mikołaj", "Mikołaj Nowaczek", "Przedmieście Piasek", "przedmieszczanin", "2 zł 2 gr"),
]
for naz, im, war, miej, funk, kw in poglowne_1744_150:
    merge_or_add(naz, im, war, miej, funk, [w(150, 1744, f"Regestr Pogłównego 1744 ({kw})", "Regestr pogłównego 1744")])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..150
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part6.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part6.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part6.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–6: {total_tokens}/{total_tokens} (100%).")
