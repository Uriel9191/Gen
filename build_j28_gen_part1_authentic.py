#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 (skany #1-#25) — Generator bazy genealogicznej J28:
tworzy gen_data_j28_part1.json oraz krasnik_j28_slownik_genealogiczny.csv
na bazie main_data_j28_part1.json.
"""

import csv
import json
import re

with open("main_data_j28_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

gen_data = []
by_key = {}
by_name_loose = {}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    target = by_key.get(key) or by_name_loose.get((imie.lower(), nazwisko.lower()))
    if target is not None:
        p = target
        existing_vars = [v.strip() for v in p.get("wariant_nazwiska", "").split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        p["wariant_nazwiska"] = ", ".join(list(dict.fromkeys(existing_vars + new_vars)))
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w_item in wystapienia_nowe:
            if not any(ew["skan"] == w_item["skan"] and ew["rola"] == w_item["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w_item)
            existing_skans.add(w_item["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w_item["rok"]) for w_item in p["wystapienia"] if str(w_item["rok"]).isdigit()})
        if years:
            p["zakres_lat"] = f"{years[0]}" if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1708–1711")
        new_rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "skany_list": skany_list,
            "zakres_lat": zakres,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(new_rec)
        by_key[key] = new_rec
        by_name_loose[(imie.lower(), nazwisko.lower())] = new_rec


def w(skan, rok, rola, kategoria):
    return {"skan": skan, "rok": str(rok), "rola": rola, "kategoria": kategoria}


# #5–#25
merge_or_add("Wojciech", "Frankiewicz", "Frankiewicz, Wojciech Frankiewicz", "Kraśnik", "właściciel wpisu na wyklejce", [
    w(5, 1708, "podpis na wyklejce przedniej księgi elekcyjnej", "Kodykologia"),
])
merge_or_add("Tomasz Józef", "Zamoyski", "Zamoyski, Tomasz Józef Zamoyski Ordynat na Zamościu, Tomasz Józef Zamoyski Ordynat", "Zamość / Ordynacja", "V ordynat zamoyski, starosta płoskirowski, grodecki i knyszyński", [
    w(6, 1708, "wystawca księgi elekcyjnej Miasta Kraśnika (27 VII 1708)", "Karta tytułowa"),
    w(7, 1708, "zwierzchnik ekonomiczny w prologu elekcji 1708 r.", "Elekcja"),
    w(18, 1709, "zwierzchnik ekonomiczny w prologu elekcji 1709 r.", "Elekcja"),
    w(25, 1711, "zwierzchnik ekonomiczny w prologu elekcji 1711 r.", "Elekcja"),
])
merge_or_add("Jan", "Majowski", "Majowski, Jan Majowski, Majowski, Sławetny Pan Jan Majowski", "Kraśnik", "wójt / deputat trybunalski", [
    w(7, 1708, "wzmiankowany jako zarządzający papierami miejskimi", "Elekcja"),
    w(9, 1708, "wierzyciel miasta na 90 zł (uznane 45 zł)", "Rejestr długów"),
    w(10, 1708, "obrany deputatem do Trybunału Zamoyskiego", "Elekcja Magistratu"),
    w(21, 1709, "obrany na urząd wójta kraśnickiego (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Wojciech Grzymałowski, Grzymałowski", "Kraśnik", "pisarz / burmistrz / mieszczanin", [
    w(7, 1708, "wzmiankowany jako zarządzający papierami miejskimi", "Elekcja"),
    w(9, 1708, "wierzyciel miasta na 12 zł 29 gr", "Rejestr długów"),
    w(11, 1708, "wzmiankowany jako dawny pisarz", "Ordynacja miejska"),
    w(23, 1709, "właściciel zastawionego kożucha oraz strona w relacji Pinkwasa", "Ordynacja miejska"),
])
merge_or_add("Szczepan", "Kłęk", "Kłęk, Szczepan Kłęk?", "Kraśnik", "mieszczanin / magister", [
    w(8, 1708, "wzmiankowany w ordynacji komisarza z 1708 r.", "Rejestr długów"),
])
merge_or_add("Mokotowski", "Podczaszy Winnicki", "Podczaszy Winnicki, Pan Podczaszy Winnicki, Pan Mokotowski? Podczaszy Winnicki", "Kraśnik / Zamojszczyzna", "podczaszy winnicki", [
    w(8, 1708, "wierzyciel miasta na 500 zł (uznane 300 zł)", "Rejestr długów"),
    w(13, 1708, "wzmiankowany w punkcie 12 ordynacji", "Ordynacja miejska"),
])
merge_or_add("Wietrzychowski", "Wietrzychowski", "Wietrzychowski, Pan Wietrzychowski?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 80 zł", "Rejestr długów"),
])
merge_or_add("Moszyński", "Moszyński", "Moszyński, Pan Moszyński", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wzmiankowany jako wierzyciel osobisty w rejestrze długów", "Rejestr długów"),
])
merge_or_add("Żydówka", "Dubińska", "Dubińska, Żydówka Dubińska?", "Kraśnik", "wierzycielka miasta", [
    w(8, 1708, "wierzycielka miasta na 60 zł", "Rejestr długów"),
])
merge_or_add("Sobiecki", "Sobiecki", "Sobiecki, Pan Sobiecki?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 130 zł (uznane 65 zł)", "Rejestr długów"),
])
merge_or_add("Dzierzgowski", "Dzierzgowski", "Dzierzgowski, Pan Dzierzgowski", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 92 zł", "Rejestr długów"),
])
merge_or_add("Gorzkowski", "Gorzkowski", "Gorzkowski, Gorzkowski", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 35 zł (uznane 17 zł 15 gr)", "Rejestr długów"),
])
merge_or_add("Jan", "Jan", "Jan, Pan Jan?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 220 zł bez przysięgi", "Rejestr długów"),
])
merge_or_add("Nowacki", "Nowacki", "Nowacki, Nowacki", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 20 zł", "Rejestr długów"),
])
merge_or_add("Piotrowicz", "Piotrowicz", "Piotrowicz, Piotrowicz?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 10 zł (uznane 5 zł)", "Rejestr długów"),
])
merge_or_add("Tomasz", "Zadecki", "Zadecki, Tomasz Zadecki?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 6 zł", "Rejestr długów"),
])
merge_or_add("Biegaj", "Biegaj", "Biegaj, Biegaj", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 6 zł", "Rejestr długów"),
])
merge_or_add("Matyasz", "Solanowicz", "Solanowicz, Matyasz Solanowicz?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Marcin", "Grzymała", "Grzymała, Marcin Grzymała", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 6 zł", "Rejestr długów"),
])
merge_or_add("Paweł", "Rymarczyk", "Rymarczyk, Paweł Rymarczyk", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 30 zł (uznane 15 zł)", "Rejestr długów"),
])
merge_or_add("Wojtek", "Panek", "Panek, Wojtek Panek", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Organista", "Organista", "Organista, Organista", "Kraśnik", "organista kraśnicki", [
    w(8, 1708, "wierzyciel miasta na 50 zł (uznane 25 zł)", "Rejestr długów"),
])
merge_or_add("Grymuzka", "Budzichowa", "Budzichowa, Grymuzka Budzichowa?", "Kraśnik", "wierzycielka miasta", [
    w(8, 1708, "wierzycielka miasta na 18 zł (uznane 9 zł)", "Rejestr długów"),
])
merge_or_add("Jan", "Grymuła", "Grymuła, Jan Grymuła", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 90 zł (uznane 38 zł)", "Rejestr długów"),
])
merge_or_add("Pielaszkowicz", "Pielaszkowicz", "Pielaszkowicz, Pielaszkowicz", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 75 zł (uznane 37 zł)", "Rejestr długów"),
])
merge_or_add("Umiastowski", "Umiastowski", "Umiastowski, Umiastowski?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 24 zł (uznane 12 zł)", "Rejestr długów"),
])
merge_or_add("Michał", "Michał", "Michał, Michał?", "Kraśnik", "wierzyciel miasta", [
    w(8, 1708, "wierzyciel miasta na 12 zł (uznane 6 zł)", "Rejestr długów"),
])
merge_or_add("Czapka", "Czapka", "Czapka, Czapka?", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Stanisław", "Andrzejczyk", "Andrzejczyk, Stanisław Andrzejczyk?", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, Połokowicz, Sławetny Adam Połokowicz", "Kraśnik", "deputat / mieszczanin", [
    w(9, 1708, "wierzyciel miasta na 60 zł (uznane 30 zł)", "Rejestr długów"),
    w(21, 1709, "obrany deputatem miejskim (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Maciej", "Prostek", "Prostek, Maciej Prostek?", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 25 zł (uznane 12 zł)", "Rejestr długów"),
])
merge_or_add("Jan", "Kępa", "Kępa, Jan Kępa", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Wolakowa", "z Podlesia", "z Podlesia, Wolakowa z Podlesia", "Przedmieście Podlesie", "wierzycielka miasta", [
    w(9, 1708, "wierzycielka miasta na 15 zł (uznane 7 zł)", "Rejestr długów"),
])
merge_or_add("Maziarzyk", "Maziarzyk", "Maziarzyk, Maziarzyk", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 40 zł (uznane 20 zł)", "Rejestr długów"),
])
merge_or_add("Dzierlatka", "Dzierlatka", "Dzierlatka, Dzierlatka", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 30 zł (uznane 15 zł)", "Rejestr długów"),
])
merge_or_add("Matyasz", "Połokowicz", "Połokowicz, Matyasz Połokowicz", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 16 zł (uznane 8 zł)", "Rejestr długów"),
])
merge_or_add("Wojciech", "Boszkiewicz", "Boszkiewicz, Wojciech Boszkiewicz?", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Michał", "Pełka", "Pełka, Michał Pełka?", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 24 zł (uznane 12 zł)", "Rejestr długów"),
])
merge_or_add("Biernacka", "Biernacka", "Biernacka, Pani Biernacka?", "Kraśnik", "wierzycielka miasta", [
    w(9, 1708, "wierzycielka miasta na 50 zł (uznane 25 zł)", "Rejestr długów"),
])
merge_or_add("Szymon", "Moszkowicz", "Moszkowicz, Szymon Moszkowicz", "Kraśnik", "wierzyciel miasta", [
    w(9, 1708, "wierzyciel miasta na 20 zł (uznane 10 zł)", "Rejestr długów"),
])
merge_or_add("Pinkwas", "Arendarz", "Arendarz, Pinkwas Arendarz, Pinkwas", "Kraśnik", "arendarz kraśnicki", [
    w(9, 1708, "główny wierzyciel miasta na 2313 zł 11 gr", "Rejestr długów"),
    w(22, 1709, "zobowiązany do stawania na rozliczenia", "Ordynacja miejska"),
    w(23, 1709, "oczyszczony z zarzutu w sprawie dekretu trybunalskiego", "Ordynacja miejska"),
])
merge_or_add("Wigdor", "Żyd", "Żyd, Wigdor", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 400 zł (uznane 206 zł)", "Rejestr długów"),
])
merge_or_add("Moszko", "Rubinowicz", "Rubinowicz, Moszko Rubinowicz", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 622 zł", "Rejestr długów"),
])
merge_or_add("Herszko", "Żyd", "Żyd, Herszko Żyd", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 903 zł (uznane 200 zł)", "Rejestr długów"),
])
merge_or_add("Szmul", "Żyd", "Żyd, Szmul Żyd", "Kraśnik", "szafarz miejski / obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 70 zł (uznane 30 zł)", "Rejestr długów"),
    w(10, 1708, "obrany szafarzem miejskim z ramienia Żydów", "Elekcja Magistratu"),
])
merge_or_add("Izaak", "Gorajski", "Gorajski, Izaak Gorajski?", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 160 zł (uznane 70 zł)", "Rejestr długów"),
])
merge_or_add("Abram", "Erzyk", "Erzyk, Abram Erzyk?", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 40 zł (uznane 20 zł)", "Rejestr długów"),
])
merge_or_add("Lewek", "Maziarzyk", "Maziarzyk, Lewek Maziarzyk?", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 29 zł (uznane 12 zł)", "Rejestr długów"),
])
merge_or_add("Rabusz", "Gąsior", "Gąsior, Rabusz Gąsior?", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 8 zł", "Rejestr długów"),
])
merge_or_add("Boruch", "Żyd", "Żyd, Boruch", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 127 zł (uznane 63 zł)", "Rejestr długów"),
])
merge_or_add("Manias", "Żyd", "Żyd, Manias?", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 15 zł (uznane 7 zł)", "Rejestr długów"),
])
merge_or_add("Eliasz", "Żyd", "Żyd, Eliasz Żyd, Elias Żyd", "Kraśnik", "szafarz miejski / obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 140 zł (uznane 70 zł)", "Rejestr długów"),
    w(10, 1708, "obrany szafarzem miejskim z ramienia Żydów", "Elekcja Magistratu"),
])
merge_or_add("Herszko", "Moszkowicz", "Moszkowicz, Herszko Moszkowicz", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 100 zł (uznane 50 zł)", "Rejestr długów"),
])
merge_or_add("Berdo", "Moszkowicz", "Moszkowicz, Berdo Moszkowicz", "Kraśnik", "obywatel żydowski", [
    w(9, 1708, "wierzyciel miasta na 100 zł (uznane 50 zł)", "Rejestr długów"),
])
merge_or_add("Stefanowicz", "Stefanowicz", "Stefanowicz, Pan Stefanowicz?", "Kraśnik", "wójt kraśnicki (1708 r.)", [
    w(10, 1708, "obrany na urząd wójtowski w 1708 r.", "Elekcja Magistratu"),
])
merge_or_add("Stefan", "Boszkowicz", "Boszkowicz, Stefan Boszkowicz?", "Kraśnik", "burmistrz / ławnik (1708 r.)", [
    w(10, 1708, "obrany pierwszym burmistrzem/ławnikiem w 1708 r.", "Elekcja Magistratu"),
])
merge_or_add("Wawrzyniec", "Błaszkowicz", "Błaszkowicz, Wawrzyniec Błaszkowicz", "Kraśnik", "burmistrz / ławnik (1708 r.)", [
    w(10, 1708, "obrany drugim burmistrzem/ławnikiem w 1708 r.", "Elekcja Magistratu"),
])
merge_or_add("Jan", "Zminda", "Zminda, Jan Zminda?, Pan Zminda, Jan Zminda", "Kraśnik", "burmistrz / ławnik (1708 r.)", [
    w(10, 1708, "obrany trzecim burmistrzem/ławnikiem w 1708 r.", "Elekcja Magistratu"),
    w(19, 1709, "wzmiankowany przy składce 200 zł", "Rachunki przedelekcyjne"),
    w(20, 1709, "wierzyciel miasta na 29 zł 17 gr", "Rachunki przedelekcyjne"),
])
merge_or_add("Matyasz", "Rzewacki", "Rzewacki, Matyasz Rzewacki?", "Kraśnik", "burmistrz / ławnik (1708 r.)", [
    w(10, 1708, "obrany czwartym burmistrzem/ławnikiem w 1708 r.", "Elekcja Magistratu"),
])
merge_or_add("Kasper", "Frankiewicz", "Frankiewicz, Kasper Frankiewicz, Kasper Frankiewicz Notarius", "Kraśnik", "pisarz miejski (1708 r.)", [
    w(10, 1708, "obrany pisarzem miejskim w 1708 r.", "Elekcja Magistratu"),
    w(11, 1708, "zobowiązany do spisania inwentarza praw i ksiąg", "Ordynacja miejska"),
])
merge_or_add("Matyasz", "Rzepecki", "Rzepecki, Matyasz Rzepecki?", "Kraśnik", "szafarz miejski (1708 r.)", [
    w(10, 1708, "obrany szafarzem miejskim z ramienia chrześcijan", "Elekcja Magistratu"),
])
merge_or_add("Administrator", "Ekonomiczny", "Ekonomiczny, Pan Administrator", "Kraśnik", "administrator ordynacki", [
    w(11, 1708, "organ kontrolny nad składkami miejskimi", "Ordynacja miejska"),
    w(12, 1708, "organ odbierający rachunki percept i expens", "Ordynacja miejska"),
])
merge_or_add("Heyzyk", "Żyd", "Żyd, Heyzyk Żyd?", "Kraśnik", "obywatel żydowski", [
    w(13, 1708, "strona w sporze z Podczaszym Winnickim o ratusz", "Ordynacja miejska"),
])
merge_or_add("Stefan", "Nawrocki", "Nawrocki, Stefan Nawrocki", "Kraśnik", "mieszczanin / dłużnik", [
    w(14, 1708, "wzmiankowany jako dłużnik miasta na 400 zł", "Ordynacja miejska"),
])
merge_or_add("Michał", "Piotrowski", "Piotrowski, Michał Piotrowski", "Kraśnik", "właściciel ogrodu", [
    w(14, 1708, "z jego ogrodu płacono 82 zł wyderkafu Konwentowi", "Ordynacja miejska"),
])
merge_or_add("Zamoyska", "Panna", "Panna, Panna Zamoyska", "Kraśnik / Zamość", "fundatorka klasztoru św. Klary", [
    w(14, 1708, "wzmiankowana jako fundatorka klasztoru Panien św. Klary", "Ordynacja miejska"),
])
merge_or_add("Gordol", "Rzeźnik", "Rzeźnik, Gordol rzeźnik?", "Kraśnik", "rzeźnik kraśnicki", [
    w(17, 1708, "zobowiązany do spłaty kredytów żołnierskich i wykupu zastawów", "Ordynacja miejska"),
])
merge_or_add("Krzysztof", "Mycielski", "Mycielski, Krzysztof Mycielski Komisarz", "Zamość / Kraśnik", "komisarz ekonomiczny ordynacji zamoyskiej", [
    w(17, 1708, "komisarz podpisujący i pieczętujący ordynację z 1708 r.", "Ordynacja miejska"),
    w(24, 1709, "komisarz podpisujący ordynację z 1709 r.", "Ordynacja miejska"),
])
merge_or_add("Matyasz", "Rzewiński", "Rzewiński, Szafarz Matyasz Rzewiński", "Kraśnik", "szafarz miejski", [
    w(20, 1709, "rozliczający dług 18 zł 23 gr w rachunkach przedelekcyjnych", "Rachunki przedelekcyjne"),
])
merge_or_add("Berek", "Szajka", "Szajka, Berek Szajka?", "Kraśnik", "obywatel żydowski", [
    w(20, 1709, "wierzyciel pospólstwa na 15 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Tomasz", "Wójt z Piasku", "Wójt z Piasku, Tomasz Wójt z Piasku", "Przedmieście Piaski", "wójt z Piasku", [
    w(20, 1709, "dłużnik Żyda Musznego? na 14 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Muszny", "Żyd", "Żyd, Żyd Muszny?", "Kraśnik", "obywatel żydowski", [
    w(20, 1709, "wierzyciel Tomasza Wójta z Piasku na 14 zł", "Rachunki przedelekcyjne"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Sławetny Jan Barankowicz", "Kraśnik", "burmistrz kraśnicki (1709 r.)", [
    w(21, 1709, "obrany burmistrzem kraśnickim (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Wawrzyniec", "Pielaszkowicz", "Pielaszkowicz, Sławetny Wawrzyniec Pielaszkowicz", "Kraśnik", "burmistrz kraśnicki (1709 r.)", [
    w(21, 1709, "obrany burmistrzem kraśnickim (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Banaszek", "Banaszek", "Banaszek, Sławetny Banaszek", "Kraśnik", "burmistrz kraśnicki (1709 r.)", [
    w(21, 1709, "obrany burmistrzem kraśnickim (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Stanisław", "Luterek", "Luterek, Sławetny Stanisław Luterek", "Kraśnik", "burmistrz kraśnicki (1709 r.)", [
    w(21, 1709, "obrany burmistrzem kraśnickim (12 VII 1709)", "Elekcja Magistratu"),
])
merge_or_add("Proboszcz", "Kraśnicki", "Kraśnicki, JMć X. Proboszcz", "Kraśnik", "proboszcz kraśnicki", [
    w(22, 1709, "skarżący Żydów o pędzenie gorzałki w niedziele i święta", "Ordynacja miejska"),
])
merge_or_add("Sosnowski", "Sosnowski", "Sosnowski, JMć Pan Sosnowski", "Kraśnik", "wierzyciel miasta", [
    w(22, 1709, "wzmiankowany w punkcie 9 ordynacji o spłacie długów", "Ordynacja miejska"),
])
merge_or_add("Wierzbowski", "Wierzbowski", "Wierzbowski, JMć Pan Wierzbowski", "Kraśnik", "wierzyciel miasta", [
    w(22, 1709, "wzmiankowany w punkcie 9 ordynacji o spłacie długów", "Ordynacja miejska"),
])
merge_or_add("Arendarz", "Skarbowy", "Skarbowy, Arendarz Skarbowy", "Kraśnik", "arendarz skarbowy", [
    w(23, 1709, "wzmiankowany w punkcie 10 ordynacji (wolność domu od podwód)", "Ordynacja miejska"),
])
merge_or_add("Pisarz", "Miejski", "Miejski, Pisarz Miejski", "Kraśnik", "pisarz miejski", [
    w(23, 1709, "oczyszczony z zarzutu w sprawie dekretu trybunalskiego", "Ordynacja miejska"),
])


known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            known_vocab.add(v)
            known_vocab.add(v.rstrip("?"))

missing = set()
total_tokens = 0
for rec in main_data:
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        if "Brak podmiotów" in bracket:
            continue
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in known_vocab
                and clean not in known_vocab
                and f"{clean}?" not in known_vocab
                and last_word not in known_vocab
            ):
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part1.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j28_part1.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

fieldnames = [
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
with open("krasnik_j28_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for p in gen_data:
        writer.writerow({
            "Lp": p["lp"],
            "Nazwisko": p["nazwisko"],
            "Imię": p["imie"],
            "Miejsce": p["miejsce"],
            "Funkcja społeczna / zawód": p["funkcja"],
            "Skany źródłowe": p["skany_roboczo"],
            "Zakres lat": p["zakres_lat"],
            "Liczba wzmianek": p["liczba_wystapien"],
            "Warianty nazwiska": p["wariant_nazwiska"],
        })

print(f"Wygenerowano gen_data_j28_part1.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 1: {total_tokens}/{total_tokens} (100%).")
