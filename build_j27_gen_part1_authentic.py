#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 (skany #1-#25) — Generator bazy genealogicznej J27:
tworzy gen_data_j27_part1.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie main_data_j27_part1.json.
"""

import csv
import json
import re

with open("main_data_j27_part1.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1700–1701")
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


# #1–#25
merge_or_add("Szymon", "Budzikowski", "Budzikowski, Szymona Budzikos?", "Kraśnik", "mieszczanin / opiekun", [
    w(5, 1700, "występujący przy protestacji z 1700 r.", "Protestacja"),
])
merge_or_add("Piotr", "Tokarczyk", "Tokarczyk, Piotra Tokarczyka", "Kraśnik", "przedmieszczanin", [
    w(5, 1700, "przedmieszczanin w protestacji o włamanie do komory", "Protestacja"),
])
merge_or_add("Jakub", "Pacanek", "Pacanek, Jakuba Pacanka?", "Kraśnik", "mieszczanin", [
    w(5, 1700, "występujący przy protestacji z 1700 r.", "Protestacja"),
])
merge_or_add("Tomasz", "Stasiak", "Stasiak, Tomasza Stasiaka", "Kraśnik", "mieszczanin", [
    w(5, 1700, "protestujący z matką Maryanną o włamanie do komory", "Protestacja"),
])
merge_or_add("Maryanna", "Stasiakowa", "Stasiakowa, Maryanny matki", "Kraśnik", "matka Tomasza Stasiaka", [
    w(5, 1700, "współprotestująca z synem Tomaszem", "Protestacja"),
])
merge_or_add("Wojciech", "Zdebiowicz", "Zdebiowicz, Woyciech Zdebiowicz Pisarz Mieyski Krasnicki, Ucciwemu Woyciechowi Zdebiowiczowi", "Kraśnik", "pisarz miejski kraśnicki", [
    w(6, 1700, "sprzedawca gruntu na Zarzyce Wojciechowi Kudrelowi", "Sprzedaż gruntu"),
    w(8, 1700, "nabywca ogrodu Wojcierzowskiego od S. Grymuzy za 160 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Adam", "Zdebiowicz", "Zdebiowicz, Adama Zdebiowicza", "Kraśnik", "mieszczanin", [
    w(6, 1700, "poprzedni posiadacz gruntu na Zarzyce", "Sprzedaż gruntu"),
])
merge_or_add("Wojciech", "Kudrel", "Kudrel, Woyciechowi Kudrelowi", "Kraśnik / Zarzyce", "mieszczanin / przedmieszczanin", [
    w(6, 1700, "nabywca gruntu na Zarzyce od Wojciecha Zdebiowicza", "Sprzedaż gruntu"),
])
merge_or_add("Zofia", "Kudrelowa", "Kudrelowa, Zofii małżonkom", "Kraśnik / Zarzyce", "żona Wojciecha Kudrela", [
    w(6, 1700, "współnabywczyni gruntu na Zarzyce", "Sprzedaż gruntu"),
])
merge_or_add("Stanisław", "Szafranek", "Szafranek, Stanisława Safranka", "Zarzyce", "przedmieszczanin", [
    w(6, 1700, "sąsiad sprzedanego gruntu na przedmieściu Zarzyce", "Sprzedaż gruntu"),
])
merge_or_add("Wojciech", "Jardzyk", "Jardzyk, Woyciecha Jardzyka", "Zarzyce", "przedmieszczanin", [
    w(6, 1700, "sąsiad sprzedanego gruntu na przedmieściu Zarzyce", "Sprzedaż gruntu"),
])
merge_or_add("Paweł", "Słomkowski", "Słomkowski, Sławetny Pan Paweł Słomkowski Ławnik", "Kraśnik", "ławnik miejski", [
    w(7, 1700, "ławnik składający protestację o tamowanie sprawy", "Protestacja"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Sławetny Pan Woyciech Grzymałowski, P. Grzymałowskiego Rezydenta, P. Grzymałowskiego, R. Woyciech Grzymałowski, Sławetnym Panem Woyciechem Grzymałowskim Burmistrzem, Alberti Grzymałowski", "Kraśnik", "radca / burmistrz / rezydent kraśnicki", [
    w(7, 1700, "radca i burmistrz przywołany w protestacji P. Słomkowskiego", "Protestacja"),
    w(10, 1701, "rezydent składający rachunek z uchwały 2000 zł (remanent 293 zł 27 gr)", "Rachunki miejskie"),
    w(11, 1701, "rozliczający 1600 zł percepty i ekspensę", "Rachunki miejskie"),
    w(12, 1701, "zakończenie ekspensy za swojej rezydencji (1600 zł)", "Rachunki miejskie"),
    w(13, 1701, "obrany drugim burmistrzem w elekcji 1701 r.", "Elekcja"),
    w(17, 1701, "aktor przeciw młynarzowi Józefowi Wilkowi o wymiar kapusty", "Dekret"),
    w(25, 1701, "aktor w sprawie o niestawienie się pozwanego", "Dylacja"),
])
merge_or_add("Jan", "Onupkowicz", "Onupkowicz, Jan Onupkowicz Radca", "Kraśnik", "radca / burmistrz kraśnicki", [
    w(7, 1700, "radca przywołany w protestacji Pawła Słomkowskiego", "Protestacja"),
])
merge_or_add("Boruch", "Boruch", "Boruch, Nieewiernym Boruchem Zydem, Boruchem Zydem", "Kraśnik", "obywatel żydowski", [
    w(7, 1700, "aktor przeciw Marcinowi Rymarczykowi", "Spór sądowy"),
    w(9, 1700, "aktor przeciw Marcinowi Rymarczykowi o kaszę", "Dekret"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Rymarczyk, Rymarczyka, Marcinem Rymarczykiem", "Kraśnik", "mieszczanin", [
    w(7, 1700, "pozwany przez Borucha Żyda", "Spór sądowy"),
    w(9, 1700, "skazany na oddanie 3 zł i w sporze o kaszę", "Dekret"),
    w(17, 1701, "aktor przeciw Franciszkowi Dąbrowskiemu", "Dylacja"),
])
merge_or_add("Stanisław", "Grymuza", "Grymuza, Sławetny Stanisław Grymuza Burmistrz dawny Krasnicki", "Kraśnik", "dawny burmistrz kraśnicki", [
    w(8, 1700, "sprzedawca ogrodu Wojcierzowskiego z żoną Anną za 160 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Anna", "Żebrówna", "Żebrówna, Anna Zebrowna Małżonkowie", "Kraśnik", "żona Stanisława Grymuzy", [
    w(8, 1700, "współsprzedawczyni ogrodu Wojcierzowskiego za 160 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Matyasz", "Plewik", "Plewik, Matyaszem Plewikiem", "Kraśnik", "mieszczanin", [
    w(9, 1700, "aktor przeciw Wojciechowi Skalskiemu o 8 zł długu", "Dekret"),
])
merge_or_add("Wojciech", "Skalski", "Skalski, Woyciechem Skalskim", "Kraśnik", "mieszczanin", [
    w(9, 1700, "skazany na zapłacenie 8 zł i kosztów Matyaszowi Plewikowi", "Dekret"),
])
merge_or_add("Stanisław", "Tyrawski", "Tyrawski, Stanislaum Tyrawski", "Kraśnik", "mieszczanin / szlachetny", [
    w(9, 1700, "aktor z małżonką w sprawie z 1700 r.", "Spór sądowy"),
])
merge_or_add("Anna", "Zamoyska", "Zamoyska, Jasnie Wielmozney JeyMci Pani Anny z Gnińskich Zamoyskiey Podskarbiney Wielkiey Koronney", "Zamość / Ordynacja", "podskarbina wielka koronna / ordynatowa", [
    w(10, 1701, "z jej woli odbyła się elekcja magistratu z 19 I 1701 r.", "Elekcja"),
])
merge_or_add("Jan", "Świrski", "Świrski, JM Pana Jana Swinskiego?, Jan Swirski?", "Ordynacja Zamoyska", "komisarz ordynacki", [
    w(10, 1701, "komisarz prowadzący rachunki i elekcję z 19 I 1701 r.", "Elekcja"),
    w(15, 1701, "podpisujący ordynację pokomisyjną dla magistratu kraśnickiego", "Ordynacja"),
])
merge_or_add("Małoński", "Małoński", "Małoński, P. Małońskiego", "Kraśnik", "rezydent miejski z 1699 r.", [
    w(10, 1701, "wzmiankowany przy rozliczeniu remanentu z 1699 r. (195 zł 17 gr)", "Rachunki miejskie"),
])
merge_or_add("Andrzej", "Kopecki", "Kopecki, IMci Panu Andrzejowi Kopeckiemu", "Kraśnik (okolice)", "szlachcic / wierzyciel miasta", [
    w(11, 1701, "otrzymał 350 zł spłaty długu miejskiego", "Rachunki miejskie"),
])
merge_or_add("Gorayski", "Gorayski", "Gorayski, Gorayskiemu", "Kraśnik (okolice)", "wierzyciel miasta", [
    w(12, 1701, "otrzymał 13 zł na poczet długu miejskiego", "Rachunki miejskie"),
])
merge_or_add("Pinkwas", "Pinkwas", "Pinkwas, Pinkwasowi Arendarzowi", "Kraśnik", "arendarz kraśnicki", [
    w(12, 1701, "otrzymał 33 zł spłaty długu miejskiego", "Rachunki miejskie"),
])
merge_or_add("Szypek", "Szypek", "Szypek, Szypkowi Arendarzowi", "Kraśnik", "arendarz kraśnicki", [
    w(12, 1701, "otrzymał 30 zł 10 gr spłaty długu miejskiego", "Rachunki miejskie"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, P. Połokowicza Rezydenta, R. Adam Połokowicz, Sławetnym Panem Adamem Połokowiczem Rezydentem Podskarbim Bractwa", "Kraśnik", "rezydent / burmistrz / podskarbi bractwa Różańca Świętego", [
    w(12, 1701, "rezydent rozliczający 1757 zł 27 gr percepty miejskiej", "Rachunki miejskie"),
    w(13, 1701, "rozliczający ekspensę (1757 zł 27 gr) i obrany pierwszym burmistrzem", "Elekcja"),
    w(17, 1701, "aktor przeciw Tomaszowi Jardzykowi o znieważenie bractwa", "Dekret"),
])
merge_or_add("Jan", "Majowski", "Majowski, Sławetny Jan Maionski?, Joannis Maiowski Advocati", "Kraśnik", "wójt kraśnicki", [
    w(13, 1701, "konfirmowany na urząd wójtowski w elekcji z 19 I 1701 r.", "Elekcja"),
    w(16, 1701, "wójt przewodniczący sesji sądu z 28 I 1701 r.", "Dekret"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, R. Wawrzyniec Pilaszkowic, Pilaszkowic", "Kraśnik", "burmistrz kraśnicki", [
    w(13, 1701, "obrany trzecim burmistrzem w elekcji 1701 r.", "Elekcja"),
    w(14, 1701, "zaprzysiężony na prawo magdeburskie", "Elekcja"),
])
merge_or_add("Stanisław", "Szczutkowicz", "Szczutkowicz, R. Stanisław Szczutkowicz, Szczutkowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(13, 1701, "obrany czwartym burmistrzem w elekcji 1701 r.", "Elekcja"),
    w(14, 1701, "zaprzysiężony na prawo magdeburskie", "Elekcja"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, P. Jan Barankiewicz, Jan Barankowicz, Joannis Barankowic, Famati Joannis Barankowic, Joannis Barankowic Actoris", "Kraśnik", "deputat Trybunału Zamojskiego / ławnik miejski", [
    w(13, 1701, "obrany deputatem na sądy Trybunału Zamojskiego", "Elekcja"),
    w(16, 1701, "ławnik na sesji z 28 I 1701 r.", "Dekret"),
    w(21, 1701, "świadek i strona w sprawie Dalmaczyka z córką Agnieszką", "Inkwizycja"),
    w(25, 1701, "aktor w sprawie o niestawienie się pozwanego", "Dylacja"),
])
merge_or_add("Stefan", "Czutkowicz", "Czutkowicz, Stephani Czutkowic, Stefan Czutkowic Ławnik", "Kraśnik", "ławnik miejski", [
    w(16, 1701, "ławnik na sesji sądu z 28 I 1701 r.", "Dekret"),
    w(20, 1701, "ławnik obecny przy zeznaniu młynarza Józefa Wilka", "Zeznanie"),
])
merge_or_add("Wojciech", "Boszkiewicz", "Boszkiewicz, Alberti Boszkiewic? Scabini", "Kraśnik", "ławnik nowo obrany", [
    w(16, 1701, "nowo obrany ławnik na sesji z 28 I 1701 r.", "Dekret"),
])
merge_or_add("Jakub", "Żyd", "Żyd, Niewiernym Jakubem Zydem", "Kraśnik", "dzierżawca wapienny", [
    w(16, 1701, "aktor przeciw Wojciechowej Szyrynie o zabranie drzewa", "Dekret"),
])
merge_or_add("Wojciechowa", "Szyryna", "Szyryna, Ucciwa Woyciechowa Szyryna?", "Kraśnik", "wdowa", [
    w(16, 1701, "pozwana przez Jakuba Żyda o zabranie drzewa", "Dekret"),
])
merge_or_add("Izrael", "Żyd", "Żyd, Niewiernym Izraelem Zydem Obywatelem Krasnickim", "Kraśnik", "obywatel żydowski", [
    w(16, 1701, "aktor przeciw Pawłowi Szafrance o dług z karty i skórę wołową", "Dekret"),
])
merge_or_add("Paweł", "Szafranko", "Szafranko, Pawłem Safrankiem?", "Kraśnik", "mieszczanin", [
    w(16, 1701, "pozwany przez Izraela o dług i skórę wołową", "Dekret"),
])
merge_or_add("Szymon", "Manakowicz", "Manakowicz, Niewiernym Szymonem Manakowiczem?, Zydem", "Kraśnik", "obywatel żydowski", [
    w(16, 1701, "aktor w sprawie sądowej z 28 I 1701 r.", "Dylacja"),
    w(17, 1701, "dokończenie sprawy z Panem Dąbrowskim", "Dylacja"),
])
merge_or_add("Dąbrowski", "Dąbrowski", "Dąbrowski, P. Dąbrowskim", "Kraśnik", "mieszczanin", [
    w(17, 1701, "pozwany przez Szymona Manakowicza", "Dylacja"),
])
merge_or_add("Stanisław", "Parzyka", "Parzyka, Stanisławem Parzyką, Stanislaum Parzyka", "Kraśnik", "mieszczanin", [
    w(17, 1701, "aktor przeciw Adamowi i Maciejowi Jakubczykom", "Dylacja"),
    w(20, 1701, "pozwany przez Jakuba Wadziana o gwałt", "Dekret"),
    w(22, 1701, "pozwany przez Katarzynę o konfuzję i sukmanę", "Dekret"),
])
merge_or_add("Adam", "Jakubczyk", "Jakubczyk, Adamem y Macieiem Jakubczykami", "Kraśnik", "mieszczanin", [
    w(17, 1701, "pozwany przez Stanisława Parzykę", "Dylacja"),
])
merge_or_add("Maciej", "Jakubczyk", "Jakubczyk, Macieiem Jakubczykami", "Kraśnik", "mieszczanin", [
    w(17, 1701, "współpozwany z Adamem przez Stanisława Parzykę", "Dylacja"),
])
merge_or_add("Tomasz", "Jardzyk", "Jardzyk, Thomą Jardzykiem", "Kraśnik", "mieszczanin", [
    w(17, 1701, "pozwany przez Adama Połokowicza o znieważenie bractwa", "Dylacja"),
])
merge_or_add("Józef", "Wilk", "Wilk, Ucciwym Jozefem Wilkiem Młynarzem Krasnickim, Josephum Wilk Molitorem", "Kraśnik", "młynarz miejski kraśnicki", [
    w(17, 1701, "pozwany przez burmistrza W. Grzymałowskiego o wymiar kapusty", "Dylacja"),
    w(20, 1701, "strona sporu z Tomaszem Wojtowiczem i składający zeznanie przed ławnikiem", "Zeznanie"),
])
merge_or_add("Franciszek", "Dąbrowski", "Dąbrowski, Franciszkiem Dąbrowskim", "Kraśnik", "mieszczanin", [
    w(17, 1701, "pozwany przez Marcina Rymarczyka", "Dylacja"),
])
merge_or_add("Paweł", "Bednarz", "Bednarz, Paweł Bednarz?", "Kraśnik", "świadek", [
    w(18, 1701, "świadek w sprawie między Jardzykami (1 II 1701 r.)", "Inkwizycja"),
])
merge_or_add("Tomasz", "Okowski", "Okowski, Thomas Okowski", "Kraśnik", "świadek", [
    w(18, 1701, "świadek w sprawie z Adamem Jardzykiem", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Jardzyk", "Jardzyk, Laurentii Jardzykow, Jardzykow", "Kraśnik", "mieszczanin", [
    w(18, 1701, "instygator inkwizycji z bratem Grzegorzem przeciw Adamowi Jardzykowi", "Inkwizycja"),
    w(19, 1701, "dokończenie inkwizycji z 1 II 1701 r.", "Inkwizycja"),
])
merge_or_add("Grzegorz", "Jardzyk", "Jardzyk, Gregorii Jardzykow, Gregorii", "Kraśnik", "mieszczanin", [
    w(18, 1701, "współinstygator inkwizycji z bratem Wawrzyńcem", "Inkwizycja"),
    w(19, 1701, "dokończenie inkwizycji braci Jardzyków", "Inkwizycja"),
])
merge_or_add("Jan", "Piskorowski", "Piskorowski, Honestus Joannes Piskorowski Lateritanus Conventus Crasnicensis", "Kraśnik", "świecki sługa konwentu kraśnickiego", [
    w(18, 1701, "świadek zajścia przed domem Żyda Cyrla", "Inkwizycja"),
])
merge_or_add("Cyryl", "Żyd", "Żyd, Cyrla Zyda", "Kraśnik", "mieszkaniec żydowski", [
    w(18, 1701, "przed jego domem doszło do zwady Jardzyków", "Inkwizycja"),
])
merge_or_add("Stanisław", "Łosiński", "Łosiński, Honestus Stanislaus Losinski?", "Kraśnik", "świadek", [
    w(19, 1701, "świadek pobicia Piotra Jardzyka przez Adama w domu Żyda Helki", "Inkwizycja"),
])
merge_or_add("Helka", "Żyd", "Żyd, Helki Zyda Krasnickiego", "Kraśnik", "mieszkaniec żydowski", [
    w(19, 1701, "w jego domu Adam Jardzyk pobił brata Piotra", "Inkwizycja"),
])
merge_or_add("Adam", "Jardzyk", "Jardzyk, Adam Jardzyk", "Kraśnik", "mieszczanin", [
    w(19, 1701, "obwiniony o pobicie Piotra Jardzyka w domu Żyda Helki", "Inkwizycja"),
])
merge_or_add("Piotr", "Jardzyk", "Jardzyk, Piotra", "Kraśnik", "mieszczanin", [
    w(19, 1701, "pobity przez Adama Jardzyka w domu Żyda Helki", "Inkwizycja"),
])
merge_or_add("Stanisław", "Szwatkowicz", "Szwatkowicz, Stanisław ...owicz?", "Kraśnik", "mieszczanin", [
    w(19, 1701, "protestujący w poniedziałek zapustny o gwałt i najście domu", "Protestacja"),
])
merge_or_add("Stanisław", "Bratkowski", "Bratkowski, Ucciwym Stanisławem Bratkowskim Przedmieszczaninem", "Kraśnik", "przedmieszczanin", [
    w(20, 1701, "aktor w komplanacji z Jakubem Wielhazym z Zarzyc", "Komplanacja"),
])
merge_or_add("Jakub", "Wielhazy", "Wielhazy, Jakubem Wielhazym? z Zarzyc", "Zarzyce", "przedmieszczanin z Zarzyc", [
    w(20, 1701, "pozwany o 1 zł 1 gr za furę żyta", "Komplanacja"),
])
merge_or_add("Tomasz", "Pająk", "Pająk, Thomasa Payąka", "Kraśnik / Zarzyce", "mieszczanin / przedmieszczanin", [
    w(20, 1701, "wzmiankowany w komplanacji o szkodę", "Komplanacja"),
])
merge_or_add("Jakub", "Wadzian", "Wadzian, Jacobus Wadzian", "Kraśnik", "mieszczanin", [
    w(20, 1701, "aktor z żoną przeciw Stanisławowi Parzyce o gwałt", "Dekret"),
])
merge_or_add("Tomasz", "Wojtowicz", "Wojtowicz, Thomas Woytowicz", "Kraśnik", "mieszczanin", [
    w(20, 1701, "aktor przeciw młynarzowi Józefowi Wilkowi", "Dekret"),
])
merge_or_add("Stanisław", "Pisarzkowicz", "Pisarzkowicz, Stanisław Pisarzkowicz", "Kraśnik", "mieszczanin", [
    w(20, 1701, "aktor przeciw Tomaszowi Banaszkowi o 1 zł 10 gr", "Dekret"),
])
merge_or_add("Tomasz", "Banaszek", "Banaszek, Thoma Banaszek, Thomae Banaszek", "Kraśnik", "mieszczanin", [
    w(20, 1701, "pozwany przez Stanisława Pisarzkowicza o 1 zł 10 gr", "Dekret"),
    w(25, 1701, "aktor w sprawie o niestawienie się pozwanego", "Dylacja"),
])
merge_or_add("Wojciech", "Dalmaczyk", "Dalmaczyk, Alberti Dalmaczyk", "Kraśnik", "mieszczanin", [
    w(21, 1701, "instygator inkwizycji przeciw Agnieszce Barankowiczównie", "Inkwizycja"),
])
merge_or_add("Agnieszka", "Barankowiczówna", "Barankowiczówna, D. Agnetem Barankowiczową", "Kraśnik", "córka Jana Barankowicza", [
    w(21, 1701, "pozwana przez Wojciecha Dalmaczyka", "Inkwizycja"),
])
merge_or_add("Katarzyna", "Barankowiczowa", "Barankowiczowa, Katarzyna", "Kraśnik", "żona Jana Barankowicza", [
    w(21, 1701, "matka Agnieszki Barankowiczówny", "Inkwizycja"),
])
merge_or_add("Paweł", "Niedziałek", "Niedziałek, Paweła Niedziałka", "Kraśnik", "świadek / domownik Barankowicza", [
    w(21, 1701, "świadek mieszkający u Jana Barankowicza", "Inkwizycja"),
])
merge_or_add("Maciej", "Bida", "Bida, Mathias Bida", "Kraśnik", "świadek", [
    w(21, 1701, "świadek na instancję Wojciecha Dalmaczyka", "Inkwizycja"),
])
merge_or_add("Izrael", "Żyd Lubelski", "Żyd Lubelski, Niewiernym Izraelem Zydem Obywatelem Lubelskim", "Lublin", "obywatel żydowski lubelski", [
    w(22, 1701, "aktor przeciw Janowi Taszyńskiemu o 24 zł z karty lubelskiej", "Dekret"),
])
merge_or_add("Jan", "Taszyński", "Taszyński, Ucciwym Janem Tasynskim", "Kraśnik", "mieszczanin", [
    w(22, 1701, "pozwany przez Izraela z Lublina o 24 zł", "Dekret"),
])
merge_or_add("Katarzyna", "Katarzyna", "Katarzyna, Ucciwą Katarzyną", "Kraśnik", "mieszczka", [
    w(22, 1701, "aktorka przeciw Stanisławowi Parzyce o konfuzję", "Dekret"),
])
merge_or_add("Lejbuś", "Markowicz", "Markowicz, Niewiernym Leybusiem Markowiczem Zydem Obywatelem Krasnickim", "Kraśnik", "obywatel żydowski", [
    w(22, 1701, "aktor przeciw Wojciechowi Słocie o 12 zł długu", "Dekret"),
])
merge_or_add("Wojciech", "Słota", "Słota, Woyciechem Słotą?", "Kraśnik", "mieszczanin / syn Smichanki", [
    w(22, 1701, "pozwany przez Lejbusia Markowicza o 12 zł", "Dekret"),
])
merge_or_add("Jakub", "Kiełbasa", "Kiełbasa, Ucciwym Jakubem Kiełbasą", "Kraśnik", "mieszczanin", [
    w(22, 1701, "aktor przeciw Wawrzyńcowi Włochowiczowi o żyto i 2 zł 2 gr", "Dekret"),
])
merge_or_add("Wawrzyniec", "Włochowicz", "Włochowicz, Wawrzyncem Włochowiczem?", "Kraśnik", "mieszczanin", [
    w(22, 1701, "pozwany przez Jakuba Kiełbasę", "Dekret"),
])
merge_or_add("Pinchas", "Dawidowicz", "Dawidowicz, Starozakonny Pinchas Dawidowicz Arendarz Krasnicki", "Kraśnik", "arendarz kraśnicki", [
    w(22, 1701, "manifestujący gotowość do wykonania przysięgi", "Manifestacja"),
])
merge_or_add("Stanisław", "Pękacz", "Pękacz, Stanisław Pękacz?", "Kraśnik", "mieszczanin", [
    w(23, 1701, "sprzedawca kwatery roli Janowi Mielcowi", "Sprzedaż gruntu"),
])
merge_or_add("Andrzej", "Pękacz", "Pękacz, Andrzeia Pękacza", "Kraśnik", "mieszczanin", [
    w(23, 1701, "wzmiankowany przy rezygnacji kwatery roli", "Sprzedaż gruntu"),
])
merge_or_add("Dorota", "Kozaryna", "Kozaryna, Doroty", "Kraśnik", "matka Stanisława Pękacza", [
    w(23, 1701, "wzmiankowana jako matka z domu Kozaryna", "Sprzedaż gruntu"),
])
merge_or_add("Anna", "Piwowarka", "Piwowarka, Anną Piwowarką?", "Kraśnik", "mieszczka", [
    w(23, 1701, "współwystępująca przy sprzedaży kwatery roli", "Sprzedaż gruntu"),
])
merge_or_add("Jan", "Mielec", "Mielec, Ucciwemu Janowi Mielcowi?", "Piaski", "mieszczanin / obywatel na Piasku", [
    w(23, 1701, "nabywca kwatery roli od Stanisława Pękacza", "Sprzedaż gruntu"),
])
merge_or_add("Wojciech", "Czapla", "Czapla, Alberti Czapla?", "Kraśnik", "świadek", [
    w(23, 1701, "świadek w sprawie sądowej z lutego 1701 r.", "Dylacja"),
])
merge_or_add("Stanisław", "Goliszewski", "Goliszewski, Stanisław Goliszewski?", "Kraśnik", "mieszczanin", [
    w(24, 1701, "zeznający przed prezydentem w sprawie ogrodu i płotów", "Zeznanie"),
])
merge_or_add("Wawrzyniec", "Koszorek", "Koszorek, Wawrzyncem Koszorkiem?", "Kraśnik", "mieszczanin", [
    w(24, 1701, "pozwany przez Marcina o 17 zł 22 gr długu", "Dekret"),
])
merge_or_add("Jakub", "Jasiński", "Jasiński, Jakubem Jasinskim?", "Kraśnik", "mieszczanin", [
    w(24, 1701, "pozwany przez Marcina o dług z karty", "Dekret"),
])
merge_or_add("Bartłomiej", "Macak", "Macak, Ucciwym Bartłomiejem Macakiem Mieszczaninem Krasnickim", "Kraśnik", "mieszczanin kraśnicki", [
    w(25, 1701, "aktor przeciw Lejzorowi Dawidowiczowi o egzekucję dekretu trybunalskiego", "Dekret"),
])
merge_or_add("Lejzor", "Dawidowicz", "Dawidowicz, Leyzorem Dawidowiczem Obywatelem Krasnickim", "Kraśnik", "obywatel żydowski", [
    w(25, 1701, "pozwany przez Bartłomieja Macaka o egzekucję dekretu z Trybunału Zamojskiego", "Dekret"),
])
merge_or_add("Józef", "Macak", "Macak, Ucciwy Jozef Macak Mieszczanin", "Kraśnik", "mieszczanin", [
    w(25, 1701, "zeznający przed sądem wójtowsko-ławniczym 25 II 1701 r.", "Zeznanie"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 1 (#1-#25)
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part1.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part1.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j27_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j27_part1.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 1: {total_tokens}/{total_tokens} (100%).")
