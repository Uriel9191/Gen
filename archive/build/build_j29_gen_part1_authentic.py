#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 (skany #1-#25) — Generator bazy genealogicznej J29:
tworzy gen_data_j29_part1.json oraz krasnik_j29_slownik_genealogiczny.csv
na bazie main_data_j29_part1.json.
"""

import csv
import json
import re

with open("main_data_j29_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

gen_data = []
by_key = {}
by_name_loose = {}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko, miejsce)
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1715")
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


# #6–#7
merge_or_add("Ejtla", "Lewkowiczówna", "Lewkowiczówna, Ejtla Lewkowiczówna", "Olbięcin / Kraśnik", "wdowa po arendarzu olbięckim (Żydówka)", [
    w(6, 1713, "powódka o zabicie męża Jakuba Herszkowica", "Sprawa kryminalna"),
])
merge_or_add("Jakub", "Herszkowic", "Herszkowic, Jakub Herszkowic", "Olbięcin", "arendarz olbięcki (Żyd)", [
    w(6, 1713, "zabity pod Kraśnikiem 4 XII 1712 r.", "Sprawa kryminalna"),
    w(7, 1713, "wzmiankowany w dekrecie komisarskim jako zabity arendarz", "Sprawa kryminalna"),
])
merge_or_add("Piotr Aleksander", "Lubieński", "Lubieński, Piotr Aleksander Lubieński", "Olbięcin", "administrator dóbr Olbięcina", [
    w(6, 1713, "uczestnik procesu kryminalnego z ramienia łowczego łukowskiego", "Sprawa kryminalna"),
])
merge_or_add("Mikołaj", "Węgorowski", "Węgorowski, Mikołaj Węgorowski", "Ziemia łukowska / Olbięcin", "łowczy ziemi łukowskiej", [
    w(6, 1713, "strona roszcząca o rachunki arendarskie", "Sprawa kryminalna"),
    w(7, 1713, "strona odesłana do grodu lubelskiego w sprawie długu arendarskiego", "Sprawa kryminalna"),
])
merge_or_add("Jakub", "Jarołek", "Jarołek, Jakub Jarołek", "Wieś Kotara", "poddany ze wsi Kotara", [
    w(6, 1713, "oskarżony o zabicie Żyda Jakuba Herszkowica", "Sprawa kryminalna"),
    w(7, 1713, "skazany na 1 rok i 6 niedziel w kajdanach we dworze olbięckim", "Sprawa kryminalna"),
])
merge_or_add("Paweł", "Greymek", "Greymek, Paweł Greymek", "Wieś Kotara", "poddany ze wsi Kotara", [
    w(6, 1713, "oskarżony w sprawie zabicia Jakuba Herszkowica", "Sprawa kryminalna"),
    w(7, 1713, "skazany na 40 plag postronkami", "Sprawa kryminalna"),
])
merge_or_add("Sąd", "Komisarski", "Komisarski, Sąd Komisarski z ramienia Ordynata Zamoyskiego", "Kraśnik / Ordynacja", "sąd komisarski", [
    w(6, 1713, "organ orzekający w sprawie kryminalnej", "Sprawa kryminalna"),
])
merge_or_add("Samuel", "Arendarz Popkowski", "Arendarz Popkowski, Samuel", "Popkowice", "arendarz popkowski (Żyd)", [
    w(7, 1713, "zastany z wozem w bramie podczas zajścia", "Sprawa kryminalna"),
])
merge_or_add("Paweł Jan", "Cichowski", "Cichowski, Paweł Jan Cichowski", "Szczebrzeszyn / Ordynacja", "starosta szczebrzeski, podskarbi ordynacji, komisarz", [
    w(7, 1713, "podpis pod dekretem sądu komisarskiego", "Sprawa kryminalna"),
])

# #8–#9
merge_or_add("Lewek", "Biechawski", "Biechawski, Lewkowicz, Lewek Biechawski", "Kraśnik / Bychawa", "kupiec (Żyd)", [
    w(8, 1713, "poszkodowany w komplanacji z 17 II 1713 r.", "Komplanacja"),
])
merge_or_add("Bartłomiej", "Młynarczyk", "Młynarczyk, Bartłomiej Młynarczyk", "Iżbica", "pracowity", [
    w(8, 1713, "sprawca szkód zobowiązany do zapłaty 93 zł 15 gr w ratach", "Komplanacja"),
])
merge_or_add("Adam", "Krolowicz", "Krolowicz, Adam Krolowicz", "Kraśnik", "rozjemca", [
    w(8, 1713, "przyjaciel rozjemca ze strony Żyda Lewkowicza", "Komplanacja"),
    w(9, 1713, "podpis pod komplanacją", "Komplanacja"),
])
merge_or_add("Samuel", "Moszkowicz", "Moszkowicz, Samuel Moszkowicz", "Kraśnik", "rozjemca (Żyd)", [
    w(8, 1713, "przyjaciel rozjemca ze strony Żyda Lewkowicza", "Komplanacja"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kacper Frankiewicz, Kasper Frankiewicz", "Kraśnik", "pisarz miejski kraśnicki, rozjemca", [
    w(8, 1713, "rozjemca ze strony Bartłomieja Młynarczyka", "Komplanacja"),
    w(9, 1713, "podpis pod komplanacją", "Komplanacja"),
    w(11, 1709, "pisarz deputowany do działu Zielianków", "Dział majątkowy"),
    w(13, 1714, "pisarz przy spisaniu długu Piotrowczyka", "Zapis długu"),
    w(16, 1714, "pisarz deputowany przy sprzedaży chałupy Krowickich", "Sprzedaż nieruchomości"),
    w(17, 1714, "pisarz przy zapisie zastawu u Pinkusa Dawidowicza", "Zastaw"),
    w(21, 1714, "pisarz deputowany do intromisji roli Łejków", "Sprzedaż roli"),
])
merge_or_add("Grzegorz", "Markowicz", "Markowicz, Grzegorz Markowicz", "Kraśnik", "rozjemca", [
    w(8, 1713, "rozjemca ze strony Bartłomieja Młynarczyka", "Komplanacja"),
])
merge_or_add("Grzegorz", "Boguta", "Boguta, Grzegorz Boguta", "Kraśnik", "mieszczanin", [
    w(9, 1709, "aktor przeciw bratu Kazimierzowi o grunty po matce", "Sprawa spadkowa"),
])
merge_or_add("Kazimierz", "Boguta", "Boguta, Kazimierz Boguta", "Kraśnik", "mieszczanin, ławnik", [
    w(9, 1709, "pozwany przez brata Grzegorza o grunty i koszty pogrzebu", "Sprawa spadkowa"),
    w(22, 1714, "ławnik kraśnicki przy oględzinach ran Józefa Wilka", "Oględziny ran"),
])
merge_or_add("Piotr", "Boguta", "Boguta, Piotr Boguta", "Kraśnik", "brat Grzegorza i Kazimierza", [
    w(9, 1709, "nieobecny trzeci brat w dziale po matce", "Sprawa spadkowa"),
])
merge_or_add("Franciszek", "Sędzik", "Sędzik, Franciszek Sędzik", "Kraśnik", "mieszczanin", [
    w(9, 1709, "aktor przeciw szwagrowi Janowi Soponiakowi o sukcesję", "Sprawa spadkowa"),
    w(10, 1709, "strona w dziale majątku po ojcu i manifestujący", "Sprawa spadkowa"),
    w(11, 1709, "strona końcowego dekretu przeciw Soponiakowi", "Sprawa spadkowa"),
])
merge_or_add("Jan", "Soponiak", "Soponiak, Jan Soponiak", "Kraśnik", "szwagier Franciszka Sędzika", [
    w(9, 1709, "pozwany o sukcesję po Tomaszu Sędziku", "Sprawa spadkowa"),
    w(10, 1709, "zobowiązany do przysięgi i podziału majątku", "Sprawa spadkowa"),
    w(11, 1709, "pozwany w dekrecie z karą 20 grzywien", "Sprawa spadkowa"),
])
merge_or_add("Tomasz", "Sędzik", "Sędzik, Tomasz Sędzik", "Kraśnik", "nieboszczyk", [
    w(9, 1709, "ojciec stron w sporze o sukcesję", "Sprawa spadkowa"),
    w(10, 1709, "spadkodawca majątku dzielonego na 3 części", "Sprawa spadkowa"),
])

# #10–#12
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "podwójci kraśnicki", [
    w(10, 1709, "deputowany do podziału majątku po Tomaszu Sędziku", "Podział majątku"),
    w(11, 1709, "deputowany do działu Zielianków", "Dział majątkowy"),
    w(13, 1714, "podwójci przy spisaniu długu Szymona Piotrowczyka", "Zapis długu"),
    w(16, 1714, "podwójci deputowany przy sprzedaży chałupy Krowickich", "Sprzedaż nieruchomości"),
    w(17, 1714, "podwójci przy zapisie zastawu u Pinkusa Dawidowicza", "Zastaw"),
    w(21, 1714, "podwójci deputowany do intromisji roli Łejków", "Sprzedaż roli"),
])
merge_or_add("Mateusz", "Kowacki", "Kowacki, Matyasz Kowacki, Matyjasz Kowacki", "Kraśnik", "burmistrz, mieszczanin", [
    w(10, 1709, "burmistrz deputowany do podziału majątku Sędzików", "Podział majątku"),
    w(25, 1715, "sprzedający część roli Piaskowej Janowi Brodowiczowi", "Sprzedaż roli"),
])
merge_or_add("Kazimierz", "Brak nazwiska (z fol. 3r)", "Kazimierz", "Kraśnik", "nabywca gruntu/chałupy", [
    w(10, 1709, "wzmiankowany jako nabywca chałupy", "Sprawa spadkowa"),
])
merge_or_add("Kazimierz", "Zielianek", "Zielianek, Kazimierz Zielianek", "Kraśnik", "mieszczanin, brat Stanisława i Bartłomieja", [
    w(11, 1709, "uczestnik działu po Wawrzyńcu Zielianku (50 zł spłaty)", "Dział majątkowy"),
    w(11, 1711, "kwitujący brata Stanisława z odbioru 25 zł", "Kwitacja"),
])
merge_or_add("Stanisław", "Zielianek", "Zielianek, Stanisław Zielianek", "Kraśnik", "mieszczanin, brat Kazimierza i Bartłomieja", [
    w(11, 1709, "uczestnik działu po ojcu (stodoła i chata wielka)", "Dział majątkowy"),
    w(11, 1711, "kwitowany przez brata Kazimierza z 25 zł", "Kwitacja"),
])
merge_or_add("Bartłomiej", "Zielianek", "Zielianek, Bartłomiej Zielianek", "Kraśnik", "mieszczanin, brat Kazimierza i Stanisława", [
    w(11, 1709, "uczestnik działu po ojcu (chałupa i chlewy)", "Dział majątkowy"),
])
merge_or_add("Wawrzyniec", "Zielianek", "Zielianek, Wawrzyniec Zielianek", "Kraśnik", "nieboszczyk", [
    w(11, 1709, "spadkodawca w dziale braci Zielianków", "Dział majątkowy"),
])
merge_or_add("Łukasz", "Zielianek", "Zielianek, Łukasz Zielianek", "Kraśnik", "czwarty brat, nieobecny", [
    w(11, 1709, "nieobecny brat z zastrzeżoną spłatą 37 zł", "Dział majątkowy"),
])
merge_or_add("Szczepan", "Kostkowicz", "Kostkowicz, Szczepan Kostkowicz", "Kraśnik", "burmistrz, podwójci, opiekun sierot", [
    w(11, 1709, "burmistrz deputowany do działu Zielianków", "Dział majątkowy"),
    w(12, 1711, "podwójci i opiekun sierot po Adamie i Zofii Żelechach", "Sprzedaż nieruchomości"),
])
merge_or_add("Tomasz", "Dąbek", "Dąbek, Tomasz Dąbek", "Kraśnik", "wójt przysięgły", [
    w(11, 1709, "wójt przysięgły przy dziale Zielianków", "Dział majątkowy"),
])
merge_or_add("Tomasz", "Żelechowicz", "Żelechowicz, Tomasz Żelechowicz", "Kraśnik", "ławnik, opiekun sierot", [
    w(12, 1711, "ławnik i opiekun sprzedający chałupę Żelechów (5 zł należności)", "Sprzedaż nieruchomości"),
    w(17, 1714, "ławnik przy zapisie zastawu u Pinkusa Dawidowicza", "Zastaw"),
])
merge_or_add("Adam", "Żelech", "Żelech, Adam Żelech", "Kraśnik", "nieboszczyk", [
    w(12, 1711, "nieboszczyk mąż Zofii, po którym pozostała chałupa", "Sprzedaż nieruchomości"),
])
merge_or_add("Zofia", "Żelechowa", "Żelechowa, Zofia Żelechowa", "Kraśnik", "nieboszczka", [
    w(12, 1711, "nieboszczka żona Adama Żelecha", "Sprzedaż nieruchomości"),
])
merge_or_add("Jakub", "Rzeźnik", "Rzeźnik, Jakub Rzeźnik Młochion", "Kraśnik", "kupiec (Żyd)", [
    w(12, 1711, "nabywca chałupy po Adamie i Zofii Żelechach za 40 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Katarzyna", "Żelechówna", "Żelechówna, Katarzyna Żelechówna", "Kraśnik", "starsza córka Adama i Zofii", [
    w(12, 1711, "beneficjentka środków ze sprzedaży chałupy", "Sprzedaż nieruchomości"),
])
merge_or_add("Marianna", "Żelechówna", "Żelechówna, Marianna Żelechówna", "Kraśnik", "córka Adama i Zofii", [
    w(12, 1711, "beneficjentka środków ze sprzedaży chałupy", "Sprzedaż nieruchomości"),
])
merge_or_add("Agnieszka", "Kędzierska", "Kędzierska, Agnieszka Kędzierska", "Kraśnik", "wdowa po Stanisławie Radzińskim", [
    w(12, 1713, "sprzedająca grunt za 12 zł Mateuszowi Nagórnemu", "Sprzedaż gruntu"),
])
merge_or_add("Stanisław", "Radziński", "Radziński, Stanisław Radziński", "Kraśnik", "nieboszczyk", [
    w(12, 1713, "zmarły mąż Agnieszki Kędzierskiej", "Sprzedaż gruntu"),
])
merge_or_add("Stanisław", "Skrzyniarczyk alias Łabos", "Skrzyniarczyk, Łabos, Stanisław Skrzyniarczyk alias Łabos", "Kraśnik", "sąsiad", [
    w(12, 1713, "właściciel sąsiedniego ogrodu", "Sprzedaż gruntu"),
])
merge_or_add("Szmolak", "Żyd", "Szmolak", "Kraśnik", "mydlarz (Żyd)", [
    w(12, 1713, "właściciel sąsiedniej chałupy", "Sprzedaż gruntu"),
])
merge_or_add("Mateusz", "Nagórny", "Nagórny, Mateusz Nagórny", "Kraśnik", "mieszczanin, nabywca i sąsiad", [
    w(12, 1713, "nabywca gruntu od Agnieszki Kędzierskiej za 12 zł", "Sprzedaż gruntu"),
    w(16, 1714, "właściciel sąsiednich płotów przy chałupie Krowickich", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Gontarzówna", "Gontarzówna, Marianna Gontarzówna", "Kraśnik", "żona Mateusza Nagórnego", [
    w(12, 1713, "współnabywczyni gruntu za 12 zł", "Sprzedaż gruntu"),
])

# #13–#16
merge_or_add("Wojciech", "Radomski", "Radomski, Wojciech Radomski", "Kraśnik", "młodzieniec", [
    w(13, 1714, "sprzedający sukcesję po bracie Stanisławie Radomskim", "Sprzedaż spadku"),
])
merge_or_add("Stanisław", "Radomski", "Radomski, Stanisław Radomski", "Kraśnik", "nieboszczyk", [
    w(13, 1714, "zmarły brat Wojciecha Radomskiego", "Sprzedaż spadku"),
])
merge_or_add("Piotr", "Bieniecki", "Bieniecki, Piotr Bieniecki", "Kraśnik", "nabywca chałupy", [
    w(13, 1714, "nabywca chałupy z ogrodem za 20 zł", "Sprzedaż spadku"),
])
merge_or_add("Jan", "Jabłkowski", "Jabłkowski, Jan Jabłkowski", "Kraśnik", "nabywca gruntu", [
    w(13, 1714, "nabywca gruntu za 25 zł", "Sprzedaż spadku"),
])
merge_or_add("Mateusz", "Kotara", "Kotara, Mateusz Kotara, Matyasz Kotara", "Kraśnik", "mąż Barbary Bakałarczykówny, wierzyciel", [
    w(13, 1714, "wierzyciel na 60 zł z zapisem roli Piotrowszczyzna", "Zapis długu"),
    w(14, 1714, "wierzyciel objęty zapisem roli Piotrowszczyzna", "Zapis długu"),
])
merge_or_add("Barbara", "Bakałarczykówna", "Bakałarczykówna, Kotarowa, Barbara Bakałarczykówna, Barbara Kotarowa", "Kraśnik", "żona Mateusza Kotary", [
    w(13, 1714, "współwierzycielka na 60 zł", "Zapis długu"),
    w(14, 1714, "współwierzycielka objęta zapisem roli", "Zapis długu"),
])
merge_or_add("Szymon", "Piotrowczyk", "Piotrowczyk, Szymon Piotrowczyk", "Kraśnik", "dłużnik", [
    w(13, 1714, "chory dłużnik zeznający 60 zł długu Kotarom", "Zapis długu"),
    w(14, 1714, "współzapisodawca roli Piotrowszczyzna", "Zapis długu"),
])
merge_or_add("Marianna", "Lusiewiczówna", "Lusiewiczówna, Piotrowczykowa, Marianna Lusiewiczówna, Marianna Piotrowczykowa", "Kraśnik", "żona Szymona Piotrowczyka", [
    w(13, 1714, "współdłużniczka na 60 zł", "Zapis długu"),
    w(14, 1714, "współzapisodawczyni roli Piotrowszczyzna", "Zapis długu"),
])
merge_or_add("Franciszek", "Dąbrowski", "Dąbrowski, Franciszek Dąbrowski", "Kraśnik", "nieboszczyk, sąsiad", [
    w(13, 1714, "sąsiad miedzy roli Piotrowszczyzna", "Zapis długu"),
])
merge_or_add("Szydłowska", "Szydłowska", "Szydłowska", "Kraśnik", "właścicielka granicznego gruntu", [
    w(13, 1714, "właścicielka granicy przy roli Piotrowszczyzna", "Zapis długu"),
])
merge_or_add("Sebastian", "Madejczyk", "Madejczyk, Sebastian Madejczyk", "Kraśnik", "starszy syn Józefa", [
    w(14, 1714, "uczestnik działu po ojcu Józefie Madejczyku", "Dział majątkowy"),
])
merge_or_add("Szymon", "Madejczyk", "Madejczyk, Szymon Madejczyk", "Kraśnik", "młodszy syn Józefa", [
    w(14, 1714, "uczestnik działu po ojcu (kwatera roli z chałupą)", "Dział majątkowy"),
])
merge_or_add("Jadwiga", "Madejczykówna", "Madejczykówna, Kieliankowa, Jadwiga Madejczykówna", "Kraśnik", "starsza córka Józefa", [
    w(14, 1714, "uczestniczka działu po ojcu", "Dział majątkowy"),
])
merge_or_add("Marianna", "Madejczykówna", "Madejczykówna, Marianna Madejczykówna", "Kraśnik", "młodsza córka Józefa", [
    w(14, 1714, "uczestniczka działu po ojcu", "Dział majątkowy"),
])
merge_or_add("Józef", "Madejczyk", "Madejczyk, Józef Madejczyk", "Kraśnik", "nieboszczyk", [
    w(14, 1714, "spadkodawca w dziale dzieci Madejczyków", "Dział majątkowy"),
])
merge_or_add("Jakub", "Szyszka", "Szyszka, Jakub Szyszka", "Kraśnik", "wójt kraśnicki", [
    w(14, 1714, "wójt zaproszony do działu Madejczyków", "Dział majątkowy"),
])
merge_or_add("Tomasz", "Jaworek", "Jaworek, Tomasz Jaworek", "Kraśnik", "podwójci, świadek", [
    w(14, 1714, "podwójci zaproszony do działu Madejczyków", "Dział majątkowy"),
    w(15, 1714, "4. świadek w sprawie pożaru u Ejzyka Moszkowica", "Śledztwo o pożar"),
])
merge_or_add("Michał", "Piotrowczyk", "Piotrowczyk, Michał Piotrowczyk", "Kraśnik", "przysiężny / spadkobierca", [
    w(14, 1714, "obecny przy dziale Madejczyków", "Dział majątkowy"),
    w(22, 1714, "wzmiankowany przy oględzinach ciała Żyda", "Oględziny"),
])
merge_or_add("Wojciech", "Wardęga", "Wardęga, Wojciech Wardęga", "Kraśnik", "sąsiad", [
    w(14, 1714, "właściciel sąsiedniej miedzy przy dziale Madejczyków", "Dział majątkowy"),
])
merge_or_add("Ejzyk", "Moszkowic", "Moszkowic, Eyko Moszkowic, Ejzyk Moszkowic", "Kraśnik", "obywatel kraśnicki (Żyd)", [
    w(14, 1714, "żądający przesłuchania świadków w sprawie pożaru swego domu", "Śledztwo o pożar"),
    w(15, 1714, "poszkodowany w pożarze opisanym przez świadków", "Śledztwo o pożar"),
])
merge_or_add("Andrzej", "Petrykowski", "Petrykowski, Andreas Petrykowski, Jędrzej Petrykowski, Andrzej Petrykowski", "Kraśnik", "mieszczanin kraśnicki, cechmistrz", [
    w(14, 1714, "1. świadek w sprawie pożaru u Ejzyka Moszkowica", "Śledztwo o pożar"),
    w(17, 1714, "pozwany w protestacji Icka Jakubowica o 14 zł", "Protestacja"),
    w(18, 1714, "cechmistrz pozwany przez Fabiana Gąsiorka", "Sprawa cechowa"),
    w(19, 1714, "pozwany apelujący do pana wójta w sprawie skór", "Sprawa cechowa"),
])
merge_or_add("Szymon", "Solski", "Solski, Simon Solski, Szymon Solski", "Kraśnik", "świadek", [
    w(15, 1714, "2. świadek w sprawie pożaru u Ejzyka Moszkowica", "Śledztwo o pożar"),
])
merge_or_add("Stanisław", "Kacperek", "Kacperek, Stanisław Kacperek", "Kraśnik", "świadek", [
    w(15, 1714, "3. świadek w sprawie pożaru u Ejzyka Moszkowica", "Śledztwo o pożar"),
])
merge_or_add("Hana", "Baranowiczówna", "Baranowiczówna, Hana Baranowiczówna", "Kraśnik", "służebnica Ejzyka Moszkowica (Żydówka)", [
    w(15, 1714, "5. świadek zeznająca pod przysięgą o pożarze", "Śledztwo o pożar"),
])
merge_or_add("Pan", "Bieńkowski", "Bieńkowski, Pan Bieńkowski", "Kraśnik", "szlachcic / obywatel", [
    w(15, 1714, "powiadamiany o pożarze u Ejzyka", "Śledztwo o pożar"),
])
merge_or_add("Jan", "Kowalski", "Kowalski, Jan Kowalski", "Kraśnik", "świadek", [
    w(16, 1714, "6. świadek w sprawie pożaru u Ejzyka Moszkowica", "Śledztwo o pożar"),
])
merge_or_add("Bojarski", "Bojarski", "Bojarski", "Kraśnik", "sąsiad", [
    w(16, 1714, "wzmiankowany przy ratowaniu z pożaru", "Śledztwo o pożar"),
])
merge_or_add("Dąbrowski", "Dąbrowski", "Dąbrowski", "Kraśnik", "sąsiad", [
    w(16, 1714, "wzmiankowany przy ratowaniu z pożaru", "Śledztwo o pożar"),
])
merge_or_add("Paweł", "Krowicki alias Bunykiel", "Krowicki, Bunykiel, Paweł Krowicki alias Bunykiel", "Kraśnik", "mieszczanin kraśnicki", [
    w(16, 1714, "sprzedający chałupę Janowi Szyszkowiczowi za 30 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Elżbieta", "Madejówna alias Organiścianka", "Madejówna, Organiścianka, Elżbieta Madejówna alias Organiścianka", "Kraśnik", "żona Pawła Krowickiego", [
    w(16, 1714, "współsprzedająca chałupę za 30 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Franciszek", "Gołdowski", "Gołdowski, Franciszek Gołdowski", "Kraśnik", "sąsiad", [
    w(16, 1714, "właściciel domu graniczącego z chałupą Krowickich", "Sprzedaż nieruchomości"),
])
merge_or_add("Jan", "Szyszkowicz", "Szyszkowicz, Jan Szyszkowicz", "Kraśnik", "mieszczanin, nabywca", [
    w(16, 1714, "nabywca chałupy od Krowickich za 30 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Jadwiga", "Szyszkowiczowa", "Szyszkowiczowa, Jadwiga Krowicka, Jadwiga Szyszkowiczowa", "Kraśnik", "żona Jana Szyszkowicza", [
    w(16, 1714, "współnabywczyni chałupy za 30 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Józef", "Wilk", "Wilk, Józef Wilk", "Kraśnik", "młynarz, szynkarz królewski", [
    w(16, 1714, "strona w sprawie sądowej z czerwca 1714 r.", "Sprawa sądowa"),
    w(17, 1714, "aktor przeciw Marcinowi Pawłkowi o dług 9 zł", "Sprawa o dług"),
    w(22, 1714, "poszkodowany szynkarz poddany oględzinom ran", "Oględziny ran"),
])

# #17–#21
merge_or_add("Pinkus", "Dawidowicz", "Dawidowicz, Pinkus Dawidowicz", "Kraśnik", "arendarz kraśnicki (Żyd)", [
    w(17, 1714, "wierzyciel zapisujący zastaw 150 zł na chałupie Szymona Gałki", "Zastaw"),
])
merge_or_add("Szymon", "Gałka", "Gałka, Szymon Gałka", "Kraśnik", "mieszczanin, dłużnik", [
    w(17, 1714, "właściciel chałupy obciążonej długiem 150 zł", "Zastaw"),
])
merge_or_add("Józef", "Zieliński", "Zieliński, Józef Zieliński", "Kraśnik", "ławnik kraśnicki", [
    w(17, 1714, "ławnik przy zapisie zastawu u Pinkusa Dawidowicza", "Zastaw"),
])
merge_or_add("Antoni", "Skotnicki", "Skotnicki, Ks. Antoni Skotnicki", "Kraśnik", "proboszcz kraśnicki", [
    w(17, 1714, "dochodzący długu kościoła św. Ducha od Żyda Lejzora", "Sprawa kościelna"),
])
merge_or_add("Lejzor", "Zyman", "Zyman, Lejzor Zyman", "Kraśnik", "dłużnik (Żyd)", [
    w(17, 1714, "pozwany przez proboszcza Antoniego Skotnickiego", "Sprawa kościelna"),
])
merge_or_add("Icko", "Jakubowicz", "Jakubowicz, Ickus Jakubowic, Icko Jakubowicz", "Kraśnik", "protestujący (Żyd)", [
    w(17, 1714, "protestujący przeciw Andrzejowi Petrykowskiemu o 14 zł", "Protestacja"),
])
merge_or_add("Marcin", "Pawłek", "Pawłek, Marcin Pawłek", "Kraśnik", "dłużnik", [
    w(17, 1714, "pozwany przez Józefa Wilka o dług", "Sprawa o dług"),
])
merge_or_add("Walenty", "Budzisławski", "Budzisławski, Walenty Budzisławski", "Kraśnik", "mieszczanin, świadek", [
    w(17, 1714, "aktor przeciw Pawłowi i Sebastianowi Szymańczykom o dług", "Sprawa o dług"),
    w(18, 1714, "aktor (12 zł + 9 gr) oraz 1. świadek w sprawie o skórę", "Sprawa o dług / Zeznania"),
])
merge_or_add("Paweł", "Szymańczyk", "Szymańczyk, Paweł Szymańczyk", "Kraśnik", "pozwany o dług", [
    w(17, 1714, "pozwany przez Walentego Budzisławskiego", "Sprawa o dług"),
    w(18, 1714, "zobowiązany do zapłaty 12 zł i 9 gr", "Sprawa o dług"),
])
merge_or_add("Sebastian", "Szymańczyk", "Szymańczyk, Sebastian Szymańczyk", "Kraśnik", "pozwany", [
    w(17, 1714, "pozwany przez Walentego Budzisławskiego", "Sprawa o dług"),
    w(18, 1714, "zobowiązany do zapłaty 12 zł i 9 gr", "Sprawa o dług"),
    w(24, 1714, "skazany na karę kontumacji 2 grzywien z pozwu Jadwigi Dębkówny", "Kontumacja"),
])
merge_or_add("Mateusz", "Kugiel", "Kugiel, Mateusz Kugiel", "Kraśnik", "świadek", [
    w(18, 1714, "2. świadek w sprawie zajścia między Żydem a chłopem", "Zeznania"),
])
merge_or_add("Fabian", "Gąsiorek", "Gąsiorek, Fabian Gąsiorek", "Kraśnik", "garbarz / handlarz skórami", [
    w(18, 1714, "aktor przeciw cechmistrzowi Jędrzejowi Petrykowskiemu", "Sprawa cechowa"),
    w(19, 1714, "aktor w sprawie o skóry za 14 zł", "Sprawa cechowa"),
])
merge_or_add("Kacper", "Gąsiorek", "Gąsiorek, Kacper Gąsiorek", "Kraśnik", "wzmiankowany", [
    w(19, 1714, "wzmiankowany w sprawie Fabiana Gąsiorka", "Sprawa cechowa"),
])
merge_or_add("Jan", "Żmiendza", "Żmiendza, Jan Żmiendza", "Kraśnik", "burmistrz kraśnicki", [
    w(19, 1714, "otrzymujący konsens na remont pustego domu po Szymonie Kocińskim", "Konsens na dom"),
    w(20, 1714, "odbiorca skryptu komisarskiego z 28 VI 1714 r.", "Konsens komisarski"),
    w(22, 1714, "burmistrz obecny przy relacji Jana Łukowskiego", "Zajście w mieście"),
    w(25, 1715, "burmistrz, sąsiad roli Piaskowej i gospodarz aktu", "Sprzedaż roli"),
])
merge_or_add("Szymon", "Kociński", "Kociński, Szymon Kociński", "Kraśnik", "nieboszczyk", [
    w(19, 1714, "dawny właściciel pustego domu przejętego przez Jana Żmiendzę", "Konsens na dom"),
])
merge_or_add("Jan", "Majewski", "Majewski, Jan Majewski", "Kraśnik", "nieboszczyk", [
    w(19, 1714, "wcześniejszy posiadacz domu po Szymonie Kocińskim", "Konsens na dom"),
    w(20, 1714, "wzmiankowany w deklaracji komisarskiej", "Konsens komisarski"),
])
merge_or_add("Komisarze", "Ordynacji", "Ordynacji, Komisarze Ordynacji", "Kraśnik / Ordynacja", "komisarze ordynaccy", [
    w(19, 1714, "wystawcy konsensu dla Jana Żmiendzy", "Konsens na dom"),
])
merge_or_add("Samuel", "Cieńkowski", "Cieńkowski, Samuel Cieńkowski", "Kraśnik / Ordynacja", "komisarz ordynacki", [
    w(20, 1714, "podpis pod skryptem komisarskim z 28 VI 1714 r.", "Konsens komisarski"),
])
merge_or_add("Świętosław", "Szukowski", "Szukowski, Świętosław Szukowski", "Kraśnik / Ordynacja", "komisarz ordynacki", [
    w(20, 1714, "podpis pod skryptem komisarskim z 28 VI 1714 r.", "Konsens komisarski"),
])
merge_or_add("Andrzej", "Scionek", "Scionek, Andreas Scionek, Andrzej Scionek", "Kraśnik", "protestujący", [
    w(20, 1714, "protestujący przeciw Janowi Słomce o pobicie w domu wójtowskim", "Protestacja"),
])
merge_or_add("Jan", "Słomka", "Słomka, Joannes Słomka, Jan Słomka", "Kraśnik", "sławetny", [
    w(20, 1714, "pozwany w protestacji Andrzeja Scionka", "Protestacja"),
])
merge_or_add("Paweł", "Łejek", "Łejek, Paweł Łejek", "Kraśnik", "mąż Agnieszki Hadzikówny", [
    w(20, 1714, "sprzedający połowę roli Kopielińskiej za 76 zł", "Sprzedaż roli"),
    w(21, 1714, "współsprzedający rolę Kopielińską", "Sprzedaż roli"),
])
merge_or_add("Agnieszka", "Hadzikówna", "Hadzikówna, Łejkowa, Agnieszka Hadzikówna, Agnieszka Łejkowa", "Kraśnik", "żona Pawła Łejka", [
    w(20, 1714, "sprzedająca rolę po matce za 76 zł", "Sprzedaż roli"),
    w(21, 1714, "współsprzedająca rolę Kopielińską", "Sprzedaż roli"),
])
merge_or_add("Jakub", "Wardęga", "Wardęga, Jakub Wardęga", "Kraśnik", "nieboszczyk, sąsiad", [
    w(20, 1714, "właściciel sąsiedniej miedzy na Przedmieściu Zatyłu", "Sprzedaż roli"),
])
merge_or_add("Mikołaj", "Piotrowczyk", "Piotrowczyk, Mikołaj Piotrowczyk", "Kraśnik", "sąsiad", [
    w(20, 1714, "właściciel sąsiedniej miedzy na Przedmieściu Zatyłu", "Sprzedaż roli"),
])
merge_or_add("Kazimierz", "Łejek", "Łejek, Zielianek, Kazimierz Łejek", "Kraśnik", "nabywca", [
    w(20, 1714, "nabywca połowy roli Kopielińskiej za 76 zł", "Sprzedaż roli"),
    w(21, 1714, "wprowadzony w posiadanie roli", "Sprzedaż roli"),
])
merge_or_add("Katarzyna", "Piotrowczykówna", "Piotrowczykówna, Łejkowa, Katarzyna Piotrowczykówna, Katarzyna Łejkowa", "Kraśnik", "żona Kazimierza Łejka", [
    w(20, 1714, "współnabywczyni połowy roli Kopielińskiej", "Sprzedaż roli"),
    w(21, 1714, "wprowadzona w posiadanie roli", "Sprzedaż roli"),
])
merge_or_add("Szymon", "Mogiła", "Mogiła, Szymon Mogiła", "Kraśnik", "sąsiad", [
    w(21, 1714, "wzmiankowany przy intromisji roli Łejków", "Sprzedaż roli"),
])
merge_or_add("Ks.", "Latermanowicz", "Latermanowicz, Ks. Latermanowicz", "Kraśnik", "duchowny", [
    w(21, 1714, "aktor przeciw Tomaszowi Zdąbkowi o kamień młyński", "Sprawa o szkodę"),
])
merge_or_add("Tomasz", "Zdąbek", "Zdąbek, Tomasz Zdąbek", "Kraśnik", "pozwany", [
    w(21, 1714, "pozwany o kamień młyński na olej", "Sprawa o szkodę"),
])
merge_or_add("Marianna", "Niewierna (z fol. 8v)", "Marianna", "Kraśnik", "aktorka (Żydówka)", [
    w(21, 1714, "aktorka przeciw Stanisławowi Kaczanowskiemu o dług", "Sprawa o dług"),
])
merge_or_add("Stanisław", "Kaczanowski", "Kaczanowski, Stanisław Kaczanowski", "Kraśnik", "pozwany", [
    w(21, 1714, "pozwany przez niewierną Mariannę", "Sprawa o dług"),
])
merge_or_add("Michał", "Dębowski", "Dębowski, Michael Dębowski, Michał Dębowski", "Kraśnik", "urodzony / szlachcic", [
    w(21, 1714, "manifestujący przeciw Żydowi Ickowi Moszkowicowi o 40 zł", "Sprawa o dług"),
])
merge_or_add("Jan", "Szymański", "Szymański, Joannes Szymański, Jan Szymański", "Kraśnik", "pracowity", [
    w(21, 1714, "współmanifestujący o dług 40 zł", "Sprawa o dług"),
])
merge_or_add("Icko", "Moszkowic", "Moszkowic, Ickus Moszkowic, Icko Moszkowic", "Kraśnik", "dłużnik (Żyd)", [
    w(21, 1714, "dłużnik w sprawie manifestacji o 40 zł", "Sprawa o dług"),
])

# #22–#25
merge_or_add("Marianna", "Orzikowa", "Orzikowa, Marianna Orzikowa", "Kraśnik", "protestująca", [
    w(22, 1714, "protestująca przeciw Stanisławowi Gębskiemu o pobicie", "Protestacja"),
])
merge_or_add("Stanisław", "Gębski", "Gębski, Stanisław Gębski", "Kraśnik", "pozwany", [
    w(22, 1714, "pozwany o pobicie Marianny Orzikowej", "Protestacja"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "wójt kraśnicki", [
    w(22, 1714, "wójt zlecający oględziny ran Józefa Wilka", "Oględziny ran"),
])
merge_or_add("Józef", "Dobrowolski", "Dobrowolski, Józef Dobrowolski, Jan Dobrowolski", "Kraśnik", "urzędnik miejski", [
    w(22, 1714, "deputowany do oględzin ran Józefa Wilka", "Oględziny ran"),
])
merge_or_add("Mateusz", "Stolarski", "Stolarski, Mateusz Stolarski", "Kraśnik", "burmistrz kraśnicki", [
    w(22, 1714, "burmistrz obecny przy oględzinach ran Józefa Wilka", "Oględziny ran"),
])
merge_or_add("Franciszek", "Dębowski", "Dębowski, Franciszek Dębowski", "Kraśnik", "ławnik kraśnicki", [
    w(22, 1714, "ławnik obecny przy oględzinach ran Józefa Wilka", "Oględziny ran"),
])
merge_or_add("Wojciech", "Kazimierczak", "Kazimierczak, Wojciech Kazimierczak", "Kraśnik", "mieszczanin", [
    w(22, 1714, "wzmiankowany przy oględzinach ciała zabitego Żyda", "Oględziny"),
])
merge_or_add("Jan", "Łukowski", "Łukowski, Jan Łukowski", "Kraśnik", "szlachetny, sługa starosty", [
    w(22, 1714, "zgłaszający relację o zajściu z Żydami i Panem Pisarzem", "Zajście w mieście"),
])
merge_or_add("Jan", "Pisarz", "Pisarz, Jan Pisarz", "Kraśnik", "pisarz", [
    w(22, 1714, "wzmiankowany w relacji Jana Łukowskiego", "Zajście w mieście"),
])
merge_or_add("Katarzyna", "Dąbrowska", "Dąbrowska, Catharina Dąbrowska, Katarzyna Dąbrowska", "Kraśnik", "wdowa, protestująca", [
    w(23, 1714, "protestująca przeciw Maciejowi Tkaczykowi o pobicie", "Protestacja"),
    w(24, 1714, "strona potwierdzona zeznaniami świadków o pobiciu", "Zeznania"),
])
merge_or_add("Maciej", "Tkaczyk", "Tkaczyk, Mathias Tkaczyk, Maciej Tkaczyk", "Kraśnik", "pozwany", [
    w(23, 1714, "pozwany o pobicie Katarzyny Dąbrowskiej", "Protestacja"),
    w(24, 1714, "wskazany w zeznaniach świadków jako bijący Dąbrowską", "Zeznania"),
])
merge_or_add("Sebastian", "Małek", "Małek, Sebastianus Małek, Sebastian Małek", "Kraśnik", "protestujący", [
    w(23, 1714, "protestujący przeciw Żydowi Ickowi o pobicie", "Protestacja"),
])
merge_or_add("Icko", "Niewierny (z fol. 9v)", "Ickus, Icko", "Kraśnik", "pozwany (Żyd)", [
    w(23, 1714, "pozwany w protestacji Sebastiana Małka", "Protestacja"),
])
merge_or_add("Jan", "Skawiński", "Skawiński, Jan Skawiński", "Kraśnik", "aktor", [
    w(23, 1714, "aktor przeciw Marcinowi Słocie o 16 zł", "Sprawa o dług"),
])
merge_or_add("Marcin", "Słota", "Słota, Marcin Słota", "Kraśnik", "pozwany", [
    w(23, 1714, "pozwany przez Jana Skawińskiego o 16 zł", "Sprawa o dług"),
])
merge_or_add("Ejzyk", "Śmigła", "Śmigła, Eyko Śmigła, Ejzyk Śmigła", "Kraśnik", "aktor (Żyd)", [
    w(23, 1714, "powód w sprawie kontumacji Jana Dragania", "Kontumacja"),
])
merge_or_add("Jan", "Dragań", "Dragań, Jan Dragań", "Kraśnik", "pozwany", [
    w(23, 1714, "skazany na 2 grzywny kary za niestawiennictwo", "Kontumacja"),
])
merge_or_add("Kasia", "Eliaszowiczowa", "Eliaszowiczowa, Kasia Eliaszowiczowa", "Kraśnik", "aktorka (Żydówka)", [
    w(23, 1714, "powódka w sprawie kontumacji Józefa Ząbka i Marcina Kempy", "Kontumacja"),
])
merge_or_add("Józef", "Ząbek", "Ząbek, Józef Ząbek", "Kraśnik", "pozwany", [
    w(23, 1714, "skazany na 2 grzywny kary kontumacji", "Kontumacja"),
])
merge_or_add("Marcin", "Kempa", "Kempa, Marcin Kempa", "Kraśnik", "pozwany", [
    w(23, 1714, "skazany na 2 grzywny kary kontumacji", "Kontumacja"),
])
merge_or_add("Marianna", "Moszkowiczowa", "Moszkowiczowa, Marianna Moszkowiczowa", "Kraśnik", "aktorka (Żydówka)", [
    w(23, 1714, "dochodząca długu 11 zł 6 gr od Jana Kłopotka", "Sprawa o dług"),
])
merge_or_add("Jan", "Kłopotek", "Kłopotek, Jan Kłopotek", "Kraśnik", "dłużnik", [
    w(23, 1714, "zobowiązany do zwrotu 11 zł 6 gr długu pogrzebowego", "Sprawa o dług"),
])
merge_or_add("Wojciech", "Kłopotek", "Kłopotek, Wojciech Kłopotek", "Kraśnik", "nieboszczyk / świadek", [
    w(23, 1714, "zmarły, na którego pogrzeb zaciągnięto dług 11 zł 6 gr", "Sprawa o dług"),
    w(25, 1714, "świadek zeznający o wożeniu żyta ze Stróży", "Zeznania"),
])
merge_or_add("Marcin", "Piecha", "Piecha, Martinus Piecha, Marcin Piecha", "Kraśnik", "manifestujący / pozwany", [
    w(23, 1714, "manifestujący przeciw Janowi Grymuzie o bezprawne zatrzymanie", "Manifestacja"),
    w(24, 1714, "wskazany w zeznaniach o kradzież żyta z komory", "Zeznania"),
    w(25, 1714, "pozwany zobowiązany z synami do przysięgi w sprawie 18 korcy żyta", "Wyrok sądowy"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Joannes Grymuza, Jan Grymuza", "Kraśnik", "aktor", [
    w(23, 1714, "pozwany w manifestacji Marcina Piechy i aktor przeciw Słupczykowi", "Manifestacja / Pozew"),
    w(24, 1714, "aktor w sprawie przeciw Marcinowi Piechowi o kradzież żyta", "Zeznania"),
    w(25, 1714, "aktor przeciw Marcinowi Piechowi o 18 korcy żyta ozimego", "Wyrok sądowy"),
])
merge_or_add("Marcin", "Słupczyk", "Słupczyk, Marcin Słupczyk", "Kraśnik", "pozwany / świadek", [
    w(23, 1714, "pozwany przez Jana Grymuzę", "Pozew"),
    w(24, 1714, "skazany na 3 grzywny kontumacji oraz 2. świadek przeciw Piechowi", "Kontumacja / Zeznania"),
    w(25, 1714, "świadek zeznający o snopkach żyta", "Zeznania"),
])
merge_or_add("Jadwiga", "Dębkówna", "Dębkówna, Jadwiga Dębkówna", "Kraśnik", "wdowa, aktorka", [
    w(24, 1714, "powódka w sprawie kontumacji Sebastiana Szymańczyka", "Kontumacja"),
])
merge_or_add("Jakub", "Siedlak", "Siedlak, Jacobus Siedlak, Jakub Siedlak", "Kraśnik", "świadek", [
    w(24, 1714, "1. świadek w sprawie pobicia Katarzyny Dąbrowskiej", "Zeznania"),
])
merge_or_add("Wawrzyniec", "Tkaczyk", "Tkaczyk, Laurentius Tkaczyk, Wawrzyniec Tkaczyk", "Kraśnik", "świadek", [
    w(24, 1714, "2. świadek w sprawie pobicia Katarzyny Dąbrowskiej", "Zeznania"),
])
merge_or_add("Bartłomiej", "Zdebik", "Zdebik, Bartłomiej Zdebik", "Kraśnik", "świadek", [
    w(24, 1714, "1. świadek zeznający o kradzieży żyta po powrocie z Janowa", "Zeznania"),
])
merge_or_add("Bartłomiej", "Kociński", "Kociński, Bartłomiej Kociński", "Kraśnik", "sąsiad", [
    w(25, 1715, "właściciel sąsiedniej miedzy przy roli Piaskowej", "Sprzedaż roli"),
])
merge_or_add("Jan", "Brodowicz", "Brodowicz, Jan Brodowicz", "Kraśnik", "nabywca roli", [
    w(25, 1715, "nabywca części roli Piaskowej od Matyjasza Kowackiego", "Sprzedaż roli"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part1.json
known_vocab = set()
for p in gen_data:
    full = f"{p['imie']} {p['nazwisko']}".strip()
    known_vocab.add(full)
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_entities = 0
for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        entity = item.split("(")[0].strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part1.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part1.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j29_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j29_part1.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
