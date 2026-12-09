#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 (skany #76-#100) — Generator bazy genealogicznej J27:
tworzy gen_data_j27_part4.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie gen_data_j27_part3.json i main_data_j27_part4.json.
"""

import csv
import json
import re

with open("gen_data_j27_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j27_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}
by_name_loose = {}
for p in gen_data:
    by_name_loose.setdefault((p["imie"].lower(), p["nazwisko"].lower()), p)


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


# #76–#100
merge_or_add("Anna", "Pelaszyńska", "Pelaszyńska, Anna Pelaszyńska?, Peleszyna", "Przedmieście Kraśnickie", "spadkobierczyni", [
    w(76, 1701, "strona w ugodzie spadkowej z Sebastianem Łopatką", "Komplanacja"),
])
merge_or_add("Ewa", "Bębenkowa", "Bębenkowa, Ewa Bębenkowa?", "Przedmieście Kraśnickie", "spadkobierczyni", [
    w(76, 1701, "strona w ugodzie spadkowej z Sebastianem Łopatką", "Komplanacja"),
])
merge_or_add("Katarzyna", "Grzegorzowa", "Grzegorzowa, Katarzyna Grzegorzowa", "Przedmieście Kraśnickie", "wdowa", [
    w(76, 1701, "strona w ugodzie spadkowej z Sebastianem Łopatką", "Komplanacja"),
])
merge_or_add("Maryna", "Grzegorzowa", "Grzegorzowa, Maryna Grzegorzowa", "Przedmieście Kraśnickie", "spadkobierczyni", [
    w(76, 1701, "strona w ugodzie spadkowej z Sebastianem Łopatką", "Komplanacja"),
])
merge_or_add("Sebastian", "Łopatka", "Łopatka, Uczciwy Sebastian Łopatka, Sebastian Łopatka", "Przedmieście Polesie", "przedmieszczanin kraśnicki", [
    w(76, 1701, "strona w ugodzie o ćwierć roli i chałupę na Polesiu za 35 zł", "Komplanacja"),
    w(77, 1701, "zakończenie komplanacji (dożywocie w połowie domu)", "Komplanacja"),
])
merge_or_add("Zofia", "Łopatkowa", "Łopatkowa, Zofia Łopatkowa", "Przedmieście Polesie", "żona Sebastiana Łopatki", [
    w(76, 1701, "współuczestniczka ugody o rolę na Polesiu", "Komplanacja"),
])
merge_or_add("Jan", "Łopatka", "Łopatka, Jan Łopatka", "Przedmieście Polesie", "przedmieszczanin (zapis z 1664 r.)", [
    w(76, 1701, "wzmiankowany jako poprzedni posiadacz roli z 1664 r.", "Komplanacja"),
])
merge_or_add("Stanisław", "Solecki", "Solecki, Sławetny Pan Stanisław Solecki", "Kraśnik", "radca dawny kraśnicki", [
    w(76, 1701, "sąsiad roli na Polesiu i świadek ugody Łopatków", "Komplanacja"),
    w(96, 1701, "pozwany w protestacji S. Cieszkowica o ścianę domu", "Protestacja"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, Sławetny Pan Jan Barankowicz, Sławetny Pan Jan Barankowicz Podwójci, Sławetny Pan Jan Barankowicz Podwójci Kraśnicki, Famatus Joannes Barankowicz Viceadvocatus", "Kraśnik", "podwójci kraśnicki", [
    w(76, 1701, "sąsiad roli na Polesiu", "Komplanacja"),
    w(78, 1701, "podwójci dokonujący intromisji A. Panka Za Bramą Lubelską", "Intromisja"),
    w(80, 1701, "pozwany przez W. Dalmatyka (gotów do przysięgi)", "Dekret"),
    w(81, 1701, "dokończenie dekretu z W. Dalmatykiem", "Dekret"),
    w(83, 1701, "aktor przeciw W. Dalmatykowi (dylacja inkwizycji)", "Dylacja"),
    w(88, 1701, "aktor w inkwizycji (świadek W. Gordel)", "Inkwizycja"),
    w(93, 1701, "aktor przeciw W. Dalmatykowi", "Dylacja"),
    w(94, 1701, "strona w sprawie odesłanej do Trybunału Zamoyskiego", "Apelacja"),
])
merge_or_add("Bartłomiej", "Piasecki", "Piasecki, Bartłomiej Piasecki", "Przedmieście Polesie", "sąsiad roli", [
    w(76, 1701, "sąsiad roli na Polesiu", "Komplanacja"),
])
merge_or_add("Stanisław", "Jesiurkiewicz", "Jesiurkiewicz, Stanisław Jesiurkiewicz Burmistrz, Famosus Stanislaus Jesiurkiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(76, 1701, "przyjaciel przy ugodzie Łopatków", "Komplanacja"),
    w(89, 1701, "współaktor kontumacji z Wawrzyńcem Strażnikiem", "Kontumacja"),
])
merge_or_add("Wojciech", "Piasecki", "Piasecki, Wojciech Piasecki", "Przedmieście Polesie", "przyjaciel przy ugodzie", [
    w(76, 1701, "przyjaciel obecny przy ugodzie Łopatków", "Komplanacja"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Tomasz Kępka", "Przedmieście Kraśnickie", "przyjaciel przy ugodzie", [
    w(76, 1701, "przyjaciel obecny przy ugodzie Łopatków", "Komplanacja"),
])
merge_or_add("Wawrzyniec", "Auryłko", "Auryłko, Wawrzyniec Auryłko?", "Kraśnik", "przyjaciel przy ugodzie", [
    w(76, 1701, "przyjaciel obecny przy ugodzie Łopatków", "Komplanacja"),
])
merge_or_add("Maryna", "Dzierlatczyna", "Dzierlatczyna, Wdowa Maryna Dzierlatczyna, Maryna Dzierlatczyna", "Przedmieście Za Bramą Lubelską", "wdowa po Jakubie Dzierlatce", [
    w(77, 1701, "sprzedawczyni ogrodu z chałupką A. Pankowi za 30 zł", "Kontrakt kupna-sprzedaży"),
    w(78, 1701, "wzmiankowana przy intromisji A. Panka", "Intromisja"),
])
merge_or_add("Jakub", "Dzierlatka", "Dzierlatka, Jakub Dzierlatka", "Przedmieście Za Bramą Lubelską", "zmarły mąż Maryny Dzierlatczyny", [
    w(77, 1701, "wzmiankowany jako zmarły mąż sprzedawczyni", "Kontrakt kupna-sprzedaży"),
    w(78, 1701, "wzmiankowany przy intromisji A. Panka", "Intromisja"),
])
merge_or_add("Kasper", "Sawka", "Sawka, Kasper Sawka?", "Przedmieście Kraśnickie", "brat Maryny Dzierlatczyny", [
    w(77, 1701, "asystujący siostrze przy sprzedaży ogrodu", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Andrzej", "Panek", "Panek, Uczciwy Andrzej Panek", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(77, 1701, "nabywca ogrodu i chałupki Za Bramą Lubelską za 30 zł", "Kontrakt kupna-sprzedaży"),
    w(78, 1701, "intromitowany w grunt kupiony od M. Dzierlatczyny", "Intromisja"),
    w(79, 1701, "strona w sporze z wdową Gucką o ogród", "Dylacja"),
    w(82, 1701, "aktor przeciw Zofii Guckiej (dekret na 30 zł)", "Dekret"),
    w(87, 1701, "kwitowany przez Cecylię Gucką z zapłaty 46 zł", "Kwitacja"),
])
merge_or_add("Zofia", "Pankowa", "Pankowa, Zofia Pankowa", "Przedmieście Kraśnickie", "żona Andrzeja Panka", [
    w(77, 1701, "współnabywczyni ogrodu Za Bramą Lubelską", "Kontrakt kupna-sprzedaży"),
    w(78, 1701, "współintromitowana w zakupiony grunt", "Intromisja"),
    w(87, 1701, "współkwitowana przez Cecylię Gucką z 46 zł", "Kwitacja"),
])
merge_or_add("Tomasz", "Zdebik", "Zdebik, Tomasz Zdebik Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(77, 1701, "sąsiad ogrodu sprzedanego Pankom", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Stefan", "Cieszkowic", "Cieszkowic, Stefan Cieszkowic Ławnik", "Kraśnik", "ławnik kraśnicki", [
    w(78, 1701, "ławnik przy intromisji A. Panka", "Intromisja"),
])
merge_or_add("Adam Michał", "Chmielowicz", "Chmielowicz, Adam Michał Chmielowicz Pisarz", "Kraśnik", "pisarz miejski przysięgły", [
    w(78, 1701, "pisarz przy intromisji A. Panka", "Intromisja"),
])
merge_or_add("Anna", "Zamoyska", "Zamoyska, Anna z Gnińskich Zamoyska Podskarbina Wielka Koronna", "Zamość / Ordynacja", "podskarbina wielka koronna", [
    w(78, 1701, "wzmiankowana jako zwierzchność przy intromisji A. Panka", "Intromisja"),
])
merge_or_add("Wojciech", "Karaszkiewicz", "Karaszkiewicz, Famatus Albertus Karaszkiewicz?", "Kraśnik", "mieszczanin / świadek", [
    w(79, 1701, "1. świadek w sprawie ogrodu Pankowskiego i Grzegorza Guckiego", "Inkwizycja"),
])
merge_or_add("Grzegorz", "Gucki", "Gucki, Grzegorz Gucki, Grzegorz Gucki Burmistrz Kraśnicki", "Kraśnik", "burmistrz kraśnicki (zmarły)", [
    w(79, 1701, "wzmiankowany jako nabywca ogrodu za kościołem za 70 zł", "Inkwizycja"),
    w(82, 1701, "wzmiankowany jako zmarły mąż Zofii Guckiej", "Dekret"),
    w(87, 1701, "wzmiankowany jako zmarły mąż Cecylii Guckiej", "Kwitacja"),
])
merge_or_add("Stanisław", "Grymuza", "Grymuza, Stanisław Grymuza?, Pan Stanisław Grymuza Radca Dawny", "Kraśnik", "radca dawny kraśnicki", [
    w(79, 1701, "2. świadek w sprawie ogrodu Pankowskiego (40 zł)", "Inkwizycja"),
    w(81, 1701, "pozwany przez burmistrza A. Połokowicza o rewizję i obelgi", "Dekret"),
])
merge_or_add("Zofia", "Gucka", "Gucka, Wdowa Gucka, Zofia Gucka wdowa", "Kraśnik", "wdowa po Grzegorzu Guckim", [
    w(79, 1701, "pozwana przez Andrzeja Panka o ogród", "Dylacja"),
    w(82, 1701, "zobowiązana dekretem do zapłaty 30 zł A. Pankowi", "Dekret"),
])
merge_or_add("Anna", "Kłosowa", "Kłosowa, Sławetna Pani Anna Kłosowa? wdowa, Zacna Sławetna Pani Anna Kłosowa? wdowa", "Kraśnik", "wdowa", [
    w(79, 1701, "powódka przeciw Matyaszowi?", "Dylacja"),
    w(82, 1701, "powódka przeciw Pawłowi Mazurkowi", "Dylacja"),
])
merge_or_add("Matyasz", "Matyasz", "Matyasz, Matyasz?", "Kraśnik", "pozwany", [
    w(79, 1701, "pozwany przez Annę Kłosową", "Dylacja"),
])
merge_or_add("Jan", "Karwowski", "Karwowski, Uczciwy Jan Karwowski?", "Kraśnik", "mieszczanin", [
    w(80, 1701, "aktor przeciw Adamowi? o pobicie", "Dekret"),
])
merge_or_add("Adam", "Adam", "Adam, Adam?", "Kraśnik", "pozwany", [
    w(80, 1701, "pozwany przez Jana Karwowskiego o pobicie", "Dekret"),
])
merge_or_add("Wojciech", "Dalmatyk", "Dalmatyk, Uczciwy Wojciech Dalmatyk, Wojciech Dalmatyk, Wojciech Dalmatyk Krawiec, Uczciwy Wojciech Dalmatyk", "Kraśnik", "krawiec kraśnicki", [
    w(80, 1701, "apelujący do Trybunału Zamoyskiego w sprawie z J. Barankowiczem", "Dekret"),
    w(83, 1701, "pozwany w sprawie z J. Barankowiczem", "Dylacja"),
    w(88, 1701, "strona zwady o chleb na podsieniu Barankowicza", "Inkwizycja"),
    w(93, 1701, "pozwany przez J. Barankowicza", "Dylacja"),
    w(94, 1701, "strona w apelacji do Trybunału Zamoyskiego", "Apelacja"),
])
merge_or_add("Paweł", "Łęcki", "Łęcki, Paweł Łęcki?", "Kraśnik", "świadek", [
    w(80, 1701, "świadek przy gotowości do przysięgi J. Barankowicza", "Dekret"),
])
merge_or_add("Trybunał", "Państwa Zamoyskiego", "Państwa Zamoyskiego, Trybunał Państwa Zamoyskiego", "Zamość", "trybunał ordynacki", [
    w(80, 1701, "sąd apelacyjny w sprawie W. Dalmatyka z J. Barankowiczem", "Dekret"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, Sławetny Pan Adam Połokowicz Burmistrz Kraśnicki", "Kraśnik", "burmistrz kraśnicki", [
    w(81, 1701, "aktor przeciw S. Grymuzie i W. Boszkiewiczowi oraz autor protestacji o tumult", "Dekret"),
])
merge_or_add("Wojciech", "Boszkiewicz", "Boszkiewicz, Wojciech Boszkiewicz Ławnik Kraśnicki", "Kraśnik", "ławnik kraśnicki", [
    w(81, 1701, "pozwany przez burmistrza A. Połokowicza", "Dekret"),
])
merge_or_add("Tomasz", "Thomas", "Thomas, Thomas", "Kraśnik", "strona procesu", [
    w(82, 1701, "strona w sprawie o 35 zł z W. Kowaczkiem?", "Dekret"),
])
merge_or_add("Wojciech", "Kowaczek", "Kowaczek, Albertus Kowaczek?", "Kraśnik", "strona procesu", [
    w(82, 1701, "strona w sprawie o 35 zł", "Dekret"),
])
merge_or_add("Paweł", "Mazurek", "Mazurek, Paweł Mazurek, Uczciwy Paweł Mazurek", "Kraśnik", "mieszczanin kraśnicki", [
    w(82, 1701, "pozwany przez Annę Kłosową", "Dylacja"),
    w(83, 1701, "sąsiad ćwierci roli Macieja Kłopota na Podlesiu", "Zastaw"),
    w(86, 1701, "strona submisji z Anną Foxową o czynsz dworski", "Submisja"),
    w(87, 1701, "podpisujący submisję znakiem krzyża", "Submisja"),
])
merge_or_add("Jan", "Kusakiewicz", "Kusakiewicz, Joannes Kusakiewicz?", "Kraśnik", "mieszczanin", [
    w(83, 1701, "aktor kontumacji", "Kontumacja"),
])
merge_or_add("Mendelina", "Mendelina", "Mendelina, Mendelina, Honesta Mendalina", "Kraśnik", "mieszkanka", [
    w(83, 1701, "manifestująca w sprawie z matką", "Manifestacja"),
    w(91, 1701, "protestująca i manifestująca przeciw Janowi Smółce o rolę Baranowską", "Protestacja"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Spectabilis Albertus Grzymałowski Proconsul, Sławetny Pan Wojciech Grzymałowski Rezydent, Wojciech Grzymałowski Rezydent Kraśnicki, Wojciech Grzymałowski, Sławetny Pan Wojciech Grzymałowski Rezydent", "Kraśnik", "prokonsul / rezydent kraśnicki", [
    w(83, 1701, "prokonsul protestujący przeciw S. Olchowskiemu", "Protestacja"),
    w(89, 1701, "rezydent rozpoczynający protestację", "Protestacja"),
    w(90, 1701, "protestujący przeciw Żydowi Herszkowi o egzekucję 90 zł", "Protestacja"),
    w(91, 1701, "dokończenie protestacji przeciw Żydowi Herszkowi", "Protestacja"),
    w(95, 1701, "strona w manifestacji Izaaka Herszowicza", "Manifestacja"),
])
merge_or_add("Stanisław", "Olchowski", "Olchowski, Famatus Stanislaus Olchowski?", "Kraśnik", "mieszczanin", [
    w(83, 1701, "pozwany w protestacji prokonsula W. Grzymałowskiego", "Protestacja"),
])
merge_or_add("Maciej", "Kłopot", "Kłopot, Uczciwy Maciej Kłopot, Maciej Kłopot", "Przedmieście Podlesie", "przedmieszczanin kraśnicki", [
    w(83, 1701, "zeznający obciążenie ćwierci roli na Podlesiu", "Zastaw"),
    w(84, 1701, "podpisujący zapis 15 zł dla J. Marowskiego znakiem krzyża", "Zastaw"),
])
merge_or_add("Anna", "Kłopotowa", "Kłopotowa, Anna Kłopotowa", "Przedmieście Podlesie", "żona Macieja Kłopota", [
    w(83, 1701, "współzeznająca obciążenie gruntu na Podlesiu", "Zastaw"),
])
merge_or_add("Jan", "Marowski", "Marowski, Jan Marowski?", "Kraśnik", "obywatel kraśnicki", [
    w(84, 1701, "wierzyciel Macieja Kłopota na sumę 15 zł", "Zastaw"),
])
merge_or_add("Izaak", "Herszowicz", "Herszowicz, Starozakonny Izaak Herszowicz Arendarz Kraśnicki, Izaak Herszowicz, Starozakonny Izaak Herszowicz? Obywatel Kraśnicki", "Kraśnik", "arendarz i obywatel żydowski kraśnicki", [
    w(84, 1701, "protestujący w imieniu syna Moszka przeciw młynarzowi Józefowi Wilkowi o pobicie", "Protestacja i obdukcja"),
    w(85, 1701, "pozwany w kontrprotestacji młynarza Józefa Wilka", "Protestacja"),
    w(95, 1701, "manifestujący gotowość do przysięgi wg dekretu zamojskiego", "Manifestacja"),
])
merge_or_add("Moszko", "Izaakowicz", "Izaakowicz, Moszko Izaakowicz", "Kraśnik", "syn arendarza Izaaka Herszowicza", [
    w(84, 1701, "pobity przy młynie przez Józefa Wilka (z obdukcją ran)", "Protestacja i obdukcja"),
    w(85, 1701, "wzmiankowany w kontrprotestacji Józefa Wilka", "Protestacja"),
])
merge_or_add("Józef", "Wilk", "Wilk, Uczciwy Józef Wilk młynarz pod miastem, Uczciwy Józef Wilk młynarz", "Kraśnik", "młynarz pod miastem", [
    w(84, 1701, "pozwany przez Izaaka Herszowicza o pobicie Moszka", "Protestacja i obdukcja"),
    w(85, 1701, "składający kontrprotestację przeciw Izaakowi Herszowiczowi", "Protestacja"),
])
merge_or_add("Bartłomiej", "Mendala", "Mendala, Bartholomaeus Mendala, Bartłomiej Mendala, Uczciwy Bartłomiej Mendala", "Przedmieście Kraśnickie", "przedmieszczanin (syn Sebastiana Mendali)", [
    w(85, 1701, "wnoszący do ksiąg testament ojca Sebastiana Mendali", "Testament"),
    w(86, 1701, "wzmiankowany w zakończeniu testamentu ojca", "Testament"),
    w(92, 1701, "w sporze z M. Borowcem oraz z matką Elżbietą Mendaliną o alimenty", "Dekret"),
    w(95, 1701, "protestujący przeciw Janowi Smółce o szkody na gruncie", "Protestacja"),
])
merge_or_add("Sebastian", "Mendala", "Mendala, Sebastian Mendala", "Przedmieście Kraśnickie", "przedmieszczanin / testator", [
    w(85, 1701, "testator zapisujący dwa woły na pogrzeb i rolę synowi Bartłomiejowi", "Testament"),
    w(86, 1701, "zakończenie testamentu", "Testament"),
    w(92, 1701, "wzmiankowany jako zmarły ojciec Bartłomieja Mendali", "Dekret"),
])
merge_or_add("Anna", "Mendalowa", "Mendalowa, Anna Mendalowa?", "Przedmieście Kraśnickie", "żona testatora", [
    w(86, 1701, "wzmiankowana w testamencie Sebastiana Mendali", "Testament"),
])
merge_or_add("Katarzyna", "Mendalowa", "Mendalowa, Katarzyna, Katarzyna Mendalowa", "Przedmieście Kraśnickie", "żona Bartłomieja Mendali", [
    w(86, 1701, "wzmiankowana w testamencie Sebastiana Mendali", "Testament"),
    w(92, 1701, "współpozwana z mężem Bartłomiejem przez Elżbietę Mendalinę", "Dekret"),
])
merge_or_add("Anna", "Foxowa", "Foxowa, Zacna Sławetna Pani Anna Foxowa wdowa, Anna Foxowa", "Kraśnik", "wdowa po burmistrzu Grzegorzu Foxie", [
    w(86, 1701, "zawierająca submisję z Pawłem Mazurkiem o czynsz dworski", "Submisja"),
    w(87, 1701, "podpisująca submisję z Pawłem Mazurkiem", "Submisja"),
])
merge_or_add("Grzegorz", "Fox", "Fox, Grzegorz Fox Burmistrz Kraśnicki", "Kraśnik", "burmistrz kraśnicki (zmarły)", [
    w(86, 1701, "wzmiankowany jako zmarły mąż Anny Foxowej", "Submisja"),
])
merge_or_add("Stanisław", "Piwowarski", "Piwowarski, Pan Stanisław Piwowarski?, Stanisław Piwowarski?", "Kraśnik", "zięć Anny Foxowej", [
    w(86, 1701, "współstrona submisji z Pawłem Mazurkiem", "Submisja"),
    w(87, 1701, "podpisujący submisję z Pawłem Mazurkiem", "Submisja"),
])
merge_or_add("Anna", "Piwowarska", "Piwowarska, Anna z Foxów Piwowarska", "Kraśnik", "córka Anny Foxowej, żona S. Piwowarskiego", [
    w(86, 1701, "współstrona submisji z Pawłem Mazurkiem", "Submisja"),
])
merge_or_add("Zofia", "Mazurkowa", "Mazurkowa, Zofia Mazurkowa", "Kraśnik", "żona Pawła Mazurka", [
    w(86, 1701, "współstrona submisji z Anną Foxową", "Submisja"),
])
merge_or_add("Matyasz", "Zięba", "Zięba, Matyasz Zięba?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(86, 1701, "wzmiankowany w submisji Foxowej z Mazurkiem", "Submisja"),
])
merge_or_add("Cecylia", "Gucka", "Gucka, Sławetna Pani Cecylia Gucka wdowa, Cecylia Gucka", "Kraśnik", "wdowa po burmistrzu Grzegorzu Guckim", [
    w(87, 1701, "kwitująca Andrzeja i Zofię Panków z 46 zł za ogród", "Kwitacja"),
    w(88, 1701, "dokończenie kwitacji dla Panków", "Kwitacja"),
])
merge_or_add("Jan", "Gucki", "Gucki, Jan Gucki", "Kraśnik", "syn Cecylii Guckiej", [
    w(87, 1701, "współkwitujący Andrzeja Panka z 46 zł", "Kwitacja"),
])
merge_or_add("Agnieszka", "Gucka", "Gucka, Agnieszka Gucka", "Kraśnik", "żona Jana Guckiego", [
    w(87, 1701, "współkwitująca Andrzeja Panka z 46 zł", "Kwitacja"),
])
merge_or_add("Krystyna", "Sawicka", "Sawicka, Krystyna Sawicka?", "Przedmieście Podlesie", "sąsiadka ogrodu", [
    w(87, 1701, "sąsiadka ogrodu sprzedanego A. Pankowi", "Kwitacja"),
])
merge_or_add("Walenty", "Gordel", "Gordel, Honestus Valentinus Gordel ex Cives Crasnicensis, Walenty Gordel", "Kraśnik", "obywatel kraśnicki / świadek", [
    w(88, 1701, "1. świadek zwady o chleb na podsieniu Barankowicza", "Inkwizycja"),
    w(89, 1701, "dokończenie zeznania", "Inkwizycja"),
])
merge_or_add("Agnieszka", "Barankowiczowa", "Barankowiczowa, Agnieszka Barankowiczowa", "Kraśnik", "żona podwójciego Jana Barankowicza", [
    w(88, 1701, "strona zwady o chleb z Wojciechem Dalmatykiem", "Inkwizycja"),
    w(89, 1701, "wzmiankowana w zeznaniach świadków o zwadzie na podsieniu", "Inkwizycja"),
])
merge_or_add("Regina", "Bąkówna", "Bąkówna, Regina Bąkówna?", "Kraśnik", "świadek", [
    w(89, 1701, "2. świadek zwady o chleb na podsieniu Barankowicza", "Inkwizycja"),
])
merge_or_add("Zofia", "Odolanka", "Odolanka, Honesta Sophia Odolanka?", "Kraśnik", "świadek", [
    w(89, 1701, "3. świadek z instancji W. Dalmatyka w sprawie zwady o chleb", "Inkwizycja"),
])
merge_or_add("Stanisław", "Jasiński", "Jasiński, Uczciwy Stanisław Jasiński?", "Przedmieście Podlesie", "przedmieszczanin", [
    w(89, 1701, "strona sporu o grunt na Podlesiu", "Inkwizycja"),
])
merge_or_add("Tomasz", "Anczarik", "Anczarik, Tomasz Anczarik?", "Przedmieście Podlesie", "przedmieszczanin", [
    w(89, 1701, "strona sporu ze Stanisławem Jasińskim o grunt na Podlesiu", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Strażnik", "Strażnik, Laurentius Strażnik?", "Kraśnik", "mieszczanin", [
    w(89, 1701, "współaktor kontumacji ze Stanisławem Jesiurkiewiczem", "Kontumacja"),
])
merge_or_add("Herszek", "Żyd", "Żyd, Niewierny Żyd Herszko, Żyd Herszko", "Kraśnik", "obywatel żydowski", [
    w(90, 1701, "pozwany w protestacji W. Grzymałowskiego o 90 zł", "Protestacja"),
    w(91, 1701, "dokończenie protestacji W. Grzymałowskiego", "Protestacja"),
])
merge_or_add("Katarzyna", "Nowacka", "Nowacka, Katarzyna Nowacka, Sławetna Pani Katarzyna Nowacka", "Kraśnik", "wdowa po Wojciechu Nowackim", [
    w(90, 1701, "uzyskująca pierwszą kontumację", "Kontumacja"),
    w(95, 1701, "niestawiająca się do słuchania przysięgi Izaaka Herszowicza", "Manifestacja"),
])
merge_or_add("Jan", "Majowski", "Majowski, Sławetny Pan Jan Majowski Wójt Kraśnicki", "Kraśnik", "wójt kraśnicki", [
    w(90, 1701, "w jego domu miała odbyć się egzekucja dekretu na 90 zł", "Protestacja"),
])
merge_or_add("Jan", "Smółka", "Smółka, Honestus Joannes Smółka, Jan Smółka, Uczciwy Jan Smółka", "Kraśnik", "mieszczanin kraśnicki", [
    w(91, 1701, "pozwany w protestacji i manifestacji Mendeliny", "Protestacja"),
    w(92, 1701, "opiekun wdowy Elżbiety Mendaliny", "Dekret"),
    w(95, 1701, "pozwany przez Bartłomieja Mendalę o szkody w ogrodzie", "Protestacja"),
])
merge_or_add("Andrzej", "Gładyszewicz", "Gładyszewicz, Uczciwy Andrzej Gładyszewicz? Bednarz", "Kraśnik (pod Klasztorem)", "bednarz / obywatel kraśnicki", [
    w(91, 1701, "protestujący przeciw Jakubowi Kłopotowi o grunt pod klasztorem", "Protestacja"),
])
merge_or_add("Jakub", "Kłopot", "Kłopot, Jakub Kłopot Przedmieszczanin Kraśnicki, Jakub Kłopot", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(91, 1701, "pozwany przez bednarza Andrzeja Gładyszewicza", "Protestacja"),
    w(97, 1701, "pozwany przez Szymona Justka o 10 zł", "Dekret"),
])
merge_or_add("Zalewski", "Zalewski", "Zalewski, Pan Zalewski?", "Kraśnik", "właściciel / sąsiad", [
    w(91, 1701, "wzmiankowany w protestacji bednarza Andrzeja Gładyszewicza", "Protestacja"),
])
merge_or_add("Marcin", "Borowiec", "Borowiec, Marcin Borowiec?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(92, 1701, "pozwany przez Bartłomieja Mendalę o półkopy żyta z 1700 r.", "Dekret"),
])
merge_or_add("Elżbieta", "Mendalińska", "Mendalińska, Uczciwa Elżbieta Mendalina wdowa", "Przedmieście Kraśnickie", "wdowa po Sebastianie Mendali", [
    w(92, 1701, "powódka przeciw synowi Bartłomiejowi o opiekę i dział majątku", "Dekret"),
])
merge_or_add("Jan", "Nowaczek", "Nowaczek, Jan Nowaczek", "Przedmieście Kraśnickie", "brat Elżbiety Mendaliny", [
    w(92, 1701, "opiekun siostry Elżbiety Mendaliny w sporze z jej synem", "Dekret"),
])
merge_or_add("Stanisław", "Tyrawski", "Tyrawski, Pan Stanisław Tyrawski, Stanisław Tyrawski", "Kraśnik", "mieszczanin / szlachcic", [
    w(93, 1701, "aktor przeciw szwagrowi Adamowi Foxowi o groźbę spalenia stodoły", "Inkwizycja"),
    w(94, 1701, "dokończenie sprawy z Adamem Foxem", "Apelacja"),
])
merge_or_add("Adam", "Fox", "Fox, Uczciwy Adam Fox, Adam Fox", "Kraśnik", "szwagier Stanisława Tyrawskiego", [
    w(93, 1701, "pozwany o groźby w stodole (świadek W. Śniarski)", "Inkwizycja"),
    w(94, 1701, "dokończenie sprawy ze Stanisławem Tyrawskim", "Apelacja"),
])
merge_or_add("Wojciech", "Śniarski", "Śniarski, Wojciech Śniarski z Zaklikowa", "Zaklików", "świadek", [
    w(93, 1701, "świadek w sprawie Stanisława Tyrawskiego przeciw Adamowi Foxowi", "Inkwizycja"),
])
merge_or_add("Maciej", "Mogiłak", "Mogiłak, Maciej Mogiłak?", "Kraśnik", "sługa miejski", [
    w(94, 1701, "składający protestację", "Protestacja"),
])
merge_or_add("Tomasz", "Matkowicz", "Matkowicz, Uczciwy Tomasz Matkowicz, Maćkowicz Przedmieszczanin Kraśnicki, Tomasz Matkowicz", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(94, 1701, "protestujący przeciw Błażejowi Stachowiczowi o najście i pobicie", "Protestacja"),
    w(95, 1701, "strona w dylacji z Błażejem Stachowiczem", "Dylacja"),
    w(96, 1701, "strona w zeznaniach świadków o pobicie za Bramą Sandomierską", "Inkwizycja"),
])
merge_or_add("Katarzyna", "Matkowiczowa", "Matkowiczowa, Katarzyna Matkowiczowa", "Przedmieście Kraśnickie", "żona Tomasza Matkowicza", [
    w(94, 1701, "obecna podczas najścia Błażeja Stachowicza na dom", "Protestacja"),
])
merge_or_add("Błażej", "Stachowicz", "Stachowicz, Uczciwy Błażej Stachowicz, Błażej Stachowicz", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(94, 1701, "pozwany przez Tomasza Matkowicza o pobicie kijem", "Protestacja"),
    w(95, 1701, "strona w dylacji z Tomaszem Matkowiczem", "Dylacja"),
    w(96, 1701, "wzmiankowany w zeznaniach świadków jako sprawca pobicia", "Inkwizycja"),
])
merge_or_add("Stanisław", "Cieszkowic", "Cieszkowic, Uczciwy Stanisław Cieszkowic? Mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(96, 1701, "protestujący przeciw braciom Soleckim o ścianę domu", "Protestacja"),
])
merge_or_add("Szymon", "Solecki", "Solecki, Szymon Solecki", "Kraśnik", "brat Stanisława Soleckiego", [
    w(96, 1701, "współpozwany w protestacji S. Cieszkowica o ścianę domu", "Protestacja"),
])
merge_or_add("Paweł", "Nowaczek", "Nowaczek, Honestus Paulus Nowaczek?", "Kraśnik", "świadek", [
    w(96, 1701, "1. świadek pobicia Tomasza Matkowicza", "Inkwizycja"),
])
merge_or_add("Anna", "Popłakowa", "Popłakowa, Anna Popłakowa?", "Kraśnik", "świadek", [
    w(96, 1701, "świadek w sprawie Tomasza Matkowicza", "Inkwizycja"),
])
merge_or_add("Bartłomiej", "Kępka", "Kępka, Bartłomiej Kępka?", "Kraśnik", "świadek", [
    w(96, 1701, "świadek pobicia Matkowicza za Bramą Sandomierską", "Inkwizycja"),
])
merge_or_add("Szmul", "Moszkowicz", "Moszkowicz, Starozakonny Szmul Moszkowicz Żyd Kraśnicki, Szmul Moszkowicz", "Kraśnik", "obywatel żydowski", [
    w(96, 1701, "strona w sprawie sądowej z 4 V 1701 r.", "Dekret"),
    w(97, 1701, "dokończenie sprawy pod sekwestrem", "Dekret"),
])
merge_or_add("Maciej", "Jaroszyk", "Jaroszyk, Maciej Jaroszyk?", "Kraśnik", "mieszczanin", [
    w(97, 1701, "powód przeciw Szymonowi Górskiemu", "Dekret"),
])
merge_or_add("Szymon", "Górski", "Górski, Szymon Górski?", "Kraśnik", "mieszczanin", [
    w(97, 1701, "pozwany przez Macieja Jaroszyka", "Dekret"),
])
merge_or_add("Gabryel", "Pokrzywka", "Pokrzywka, Gabryel Pokrzywka?", "Kraśnik", "młynarz", [
    w(97, 1701, "submittujący się na zapłatę 30 zł na św. Jana 1701 r.", "Dekret"),
])
merge_or_add("Stanisław", "Odomowski", "Odomowski, Uczciwy Stanisław Odomowski?", "Kraśnik", "mieszczanin", [
    w(97, 1701, "protestujący przeciw Lejzorowi Starszemu Synagogi o paserstwo", "Protestacja"),
])
merge_or_add("Lejzor", "Starszy Synagogi", "Starszy Synagogi, Lejzor? Starszy Synagogi Kraśnickiej", "Kraśnik", "starszy synagogi kraśnickiej", [
    w(97, 1701, "pozwany przez Stanisława Odomowskiego o przyjmowanie rzeczy kradzionych", "Protestacja"),
])
merge_or_add("Jakub", "Kocot", "Kocot, Jakub Kocot", "Kraśnik", "obywatel kraśnicki", [
    w(97, 1701, "wzmiankowany w protestacji przeciw Lejzorowi Starszemu Synagogi", "Protestacja"),
])
merge_or_add("Jan", "Pielaszkowicz", "Pielaszkowicz, Jan Pielaszkowicz", "Kraśnik", "mieszczanin", [
    w(97, 1701, "strona w sprawie z Kazimierzem Maziarzykiem", "Dekret"),
])
merge_or_add("Kazimierz", "Maziarzyk", "Maziarzyk, Kazimierz Maziarzyk, Uczciwy Kazimierz Maziarzyk rzeźnik", "Kraśnik", "rzeźnik / obywatel kraśnicki", [
    w(97, 1701, "strona w sprawie z Janem Pielaszkowiczem", "Dekret"),
    w(98, 1701, "protestujący o pobicie siebie, żony i parobka", "Protestacja"),
    w(99, 1701, "dokończenie protestacji i obdukcja ran", "Protestacja i obdukcja"),
    w(100, 1701, "wzmiankowany w zeznaniach świadków o bójce", "Inkwizycja"),
])
merge_or_add("Szymon", "Justek", "Justek, Szymon Justek?", "Kraśnik", "mieszczanin", [
    w(97, 1701, "powód przeciw Jakubowi Kłopotowi o 10 zł", "Dekret"),
])
merge_or_add("Marcin", "Kościelewski", "Kościelewski, Marcin Kościelewski?", "Kraśnik", "mieszczanin", [
    w(98, 1701, "strona w sprawie o 180 zł i 10 zł na św. Jana 1701 r.", "Dekret"),
])
merge_or_add("Matyasz", "Mogiłak", "Mogiłak, Opatrzny Matyasz Mogiłak", "Przedmieście Zarzecze", "przedmieszczanin (syn Mateusza Mogiłaka)", [
    w(98, 1701, "ustępujący Marynie ogrodu na Zarzeczu za 20 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Mateusz", "Mogiłak", "Mogiłak, Mateusz Mogiłak", "Przedmieście Zarzecze", "ojciec Matyasza Mogiłaka", [
    w(98, 1701, "wzmiankowany jako ojciec przy kontrakcie na Zarzeczu", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Maryna", "Maryna", "Maryna, Uczciwa Maryna", "Przedmieście Zarzecze", "wdowa po Marcinie", [
    w(98, 1701, "nabywczyni ogrodu na Zarzeczu od Matyasza Mogiłaka za 20 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Józef", "Madejczyk", "Madejczyk, Józef Madejczyk", "Przedmieście Zarzecze", "sąsiad ogrodu", [
    w(98, 1701, "sąsiad ogrodu na Zarzeczu", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Stanisław", "Maziarzyk", "Maziarzyk, Stanisław Maziarzyk", "Kraśnik", "parobek / brat Kazimierza Maziarzyka", [
    w(99, 1701, "pobity w bójce na placu w mieście", "Protestacja i obdukcja"),
    w(100, 1701, "wzmiankowany w zeznaniach świadków o bójce", "Inkwizycja"),
])
merge_or_add("Marianna", "Maziarzykowa", "Maziarzykowa, Marianna Maziarzykowa", "Kraśnik", "żona Kazimierza Maziarzyka", [
    w(99, 1701, "okazująca rany na ręce po pobiciu", "Protestacja i obdukcja"),
])
merge_or_add("Stanisław", "Tomaszewski", "Tomaszewski, Uczciwy Stanisław Tomaszewski mieszczanin urzędowski", "Urzędów", "mieszczanin urzędowski", [
    w(99, 1701, "manifestujący przeciw Żydowi Izraelowi o niezapłaconego konia", "Manifestacja"),
])
merge_or_add("Izrael", "Żyd", "Żyd, Izrael Żyd", "Kraśnik", "obywatel żydowski", [
    w(99, 1701, "pozwany w manifestacji Stanisława Tomaszewskiego o zapłatę za konia", "Manifestacja"),
])
merge_or_add("Jan", "Piskorek", "Piskorek, Joannes Piskorek?", "Kraśnik", "instygator inkwizycji", [
    w(99, 1701, "instygator inkwizycji przeciw Janowi Smoczkowi", "Inkwizycja"),
])
merge_or_add("Jan", "Smoczek", "Smoczek, Joannes Smoczek de Wyżnica, Jan Smoczek", "Wyżnica", "świadek z Wyżnicy", [
    w(99, 1701, "1. świadek w sprawie bójki Stanisława Maziarzyka", "Inkwizycja"),
    w(100, 1701, "dokończenie zeznania", "Inkwizycja"),
])
merge_or_add("Jan", "Jacniak", "Jacniak, Jan Jacniak z Suchyni", "Suchynia", "świadek z Suchyni", [
    w(100, 1701, "2. świadek zeznający o bójce u chałupy", "Inkwizycja"),
])
merge_or_add("Grzegorz", "Pawik", "Pawik, Grzegorz Pawik?", "Kraśnik", "uczestnik zajścia", [
    w(100, 1701, "wzmiankowany w zeznaniu Jana Jacniaka o bójce", "Inkwizycja"),
])
merge_or_add("Bartłomiej", "Młynarczyk", "Młynarczyk, Bartłomiej Młynarczyk z Zarzyckich", "Zarzyce", "uczestnik zajścia", [
    w(100, 1701, "wzmiankowany w zeznaniu Jana Jacniaka o bójce", "Inkwizycja"),
])
merge_or_add("Jan", "Posoniak", "Posoniak, Jan Posoniak?", "Kraśnik", "uczestnik zajścia", [
    w(100, 1701, "wzmiankowany w zeznaniach J. Jacniaka i F. Smoczka", "Inkwizycja"),
])
merge_or_add("Franciszek", "Smoczek", "Smoczek, Franciszek Smoczek z Wyżnicy", "Wyżnica", "świadek z Wyżnicy", [
    w(100, 1701, "3. świadek zeznający o zajściu przed Żydem", "Inkwizycja"),
])
merge_or_add("Onufrowa", "Onufrowa", "Onufrowa, Pani Onufrowa?", "Kraśnik", "mieszkanka", [
    w(100, 1701, "wzmiankowana w zeznaniu Franciszka Smoczka", "Inkwizycja"),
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
    if int(rec["nr_skanu"]) < 76:
        continue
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part4.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part4.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j27_part4.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 4: {total_tokens}/{total_tokens} (100%).")
