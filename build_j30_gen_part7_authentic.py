#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 (komplet: skany #1-#176) — Generator bazy genealogicznej J30:
tworzy gen_data_j30_part7.json oraz aktualizuje krasnik_j30_slownik_genealogiczny.csv
na bazie main_data_j30_part7.json.
"""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j30_part7.json", "r", encoding="utf-8") as f:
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
        zakres_lat = f"{years[0]}" if len(years) == 1 else (f"{years[0]}–{years[-1]}" if years else "1733")
        p = {
            "lp": len(gen_data) + 1,
            "imie": imie,
            "nazwisko": nazwisko,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_list": skany_list,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": list(wystapienia_nowe),
        }
        gen_data.append(p)
        by_key[key] = p
        by_name_loose[(imie.lower(), nazwisko.lower())] = p


CANON = {
    "Grzegorz Pilaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Grzegorz Pilaszkiewicz, Grzegorz Pitaszkiewicz", "Kraśnik", "Burmistrz / rezydent kraśnicki"),
    "Grzegorz Pitaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Grzegorz Pilaszkiewicz, Grzegorz Pitaszkiewicz", "Kraśnik", "Burmistrz / rezydent kraśnicki"),
    "Szymon Szankiewicz": ("Szymon", "Frankiewicz", "Szymon Frankiewicz, Szymon Szankiewicz?, S. Szankiewicz?", "Kraśnik", "Konsul / burmistrz / wójt kraśnicki"),
    "S. Szankiewicz": ("Szymon", "Frankiewicz", "Szymon Frankiewicz, Szymon Szankiewicz?, S. Szankiewicz?", "Kraśnik", "Konsul / burmistrz / wójt kraśnicki"),
    "Sebastyan Bartoszek": ("Sebastian", "Bartoszek", "Sebestyan Bartoszek, Sebastyan Bartoszek", "Przedmieście Piasek (Kraśnik)", "Wójt przedmiejski z Piasku"),
    "Łukasz Młynarczyk": ("Łukasz", "Młynarczyk", "Łukasz Młynarczyk, Łukasz Młynarczykowski", "Budzyń / Kraśnik", "Ręczyciel / poszkodowany z Budzynia"),
    "Łukasz Młynarczykowski": ("Łukasz", "Młynarczyk", "Łukasz Młynarczyk, Łukasz Młynarczykowski", "Budzyń / Kraśnik", "Ręczyciel / poszkodowany z Budzynia"),
    "Szymon Pietrzyk": ("Szymon", "Kostka", "Szymon Kostka, Szymon Pietrzyk", "Kraśnik (z akt)", "Zeznający / oskarżony o kradzież"),
    "Szymon Kostka": ("Szymon", "Kostka", "Szymon Kostka, Szymon Pietrzyk", "Kraśnik (z akt)", "Zeznający / oskarżony o kradzież"),
    "Wojciechowa Kaweyna": ("Wojciechowa", "Kaweyska", "Wojciechowa Kaweyska, Wojciechowa Kaweyka?, Wojciechowa Kaweyna", "Kraśnik (z akt)", "Strona sporu o płot i łąkę"),
    "Wojciechowa Kaweyska": ("Wojciechowa", "Kaweyska", "Wojciechowa Kaweyska, Wojciechowa Kaweyka?, Wojciechowa Kaweyna", "Kraśnik (z akt)", "Strona sporu o płot i łąkę"),
    "Szymkowski": ("", "Szymkowski", "X. Szymkowski", "Kraśnik", "Ksiądz, promotor bracki"),
    "Krzywińska": ("", "Krzywińska", "JMć Pani Krzywińska", "Okolice Kraśnika (szlachta)", "Szlachcianka (wcześniej Zbysławowa)"),
    "Zbysławowa": ("", "Zbysławowa", "Zbysławowa", "Okolice Kraśnika (szlachta)", "Szlachcianka (1. voto)"),
    "Politanski": ("", "Politanski", "JMć Pan Politanski", "Korona (wojsko J.K.M.)", "Towarzysz frejkompanii J.K.M."),
    "Żychliński": ("", "Żychliński", "JMć Pan Żychliński", "Okolice Kraśnika (szlachta)", "Szlachcic, świadek"),
    "Mikołaj Okuń": ("Mikołaj", "Okun", "Mikołaj Okun, Mikołay Okun, Mikołaj Okuń", "Kraśnik", "Ławnik / cechmistrz szewski / deputat"),
    "Antoni Szulcinski": ("Antoni", "Szulciński", "Antoni Szuleciński, Antoni Szulciński, Antoni Szulcinski", "Kraśnik", "Brat kunsztu szewskiego / ławnik"),
    "Paweł Wiatrka": ("Paweł", "Wiatrek", "Paweł Wiatrek, Paweł Wiatrka", "Przedmieście Zarzecze (Kraśnik)", "Wójt przedmiejski z Zarzecza / świadek"),
    "Szaul Wigdorowicz": ("Szauł", "Wigdorowicz", "Szauł Wigdorowicz, Szaul Wigdorowicz", "Kraśnik", "Obywatel kraśnicki / deputowany Synagogi"),
    "Krzeczkowski": ("Leon", "Krzeczkowski", "Leon Krzeczowski, Krzeczkowski", "Korona (wojsko J.K.M.)", "Rotmistrz J.K.M."),
    "Leon Krzeczowski": ("Leon", "Krzeczkowski", "Leon Krzeczowski, Krzeczkowski", "Korona (wojsko J.K.M.)", "Rotmistrz J.K.M."),
    "Brzozowski": ("", "Brzozowski", "Brzozowski", "Korona (wojsko J.K.M.)", "Towarzysz chorągwi J.K.M."),
    "Kulikowski": ("", "Kulikowski", "Kulikowski", "Korona (wojsko J.K.M.)", "Towarzysz chorągwi J.K.M."),
    "Abramowicz": ("", "Abramowicz", "Abramowicz", "Józefów", "Gubernator józefowski (JW Pan)"),
    "Arendarz dzierzkowski": ("", "Arendarz dzierzkowski", "Arendarz dzierzkowski", "Dzierzkowice", "Arendarz dzierzkowski"),
    "Synagoga Kraśnicka": ("", "Synagoga Kraśnicka", "Synagoga Kraśnicka", "Kraśnik", "Instytucja kahalna (gmina żydowska)"),
    "Jasiowicz": ("", "Jasiowicz", "Jasiowicz", "Kraśnik (z akt)", "Sprzedawca drabinki"),
    "Zalesowski": ("", "Zalesowski", "Zalesowski, Ziezowski?", "Kraśnik (z akt)", "Gospodarz"),
    "Mendalina": ("", "Mendalina", "Mendalina", "Kraśnik (z akt)", "Nieboszczka żona Stanisława Mendały"),
    "Mendalonka": ("", "Mendalonka", "Mendalonka", "Kraśnik (z akt)", "Córka Stanisława Mendały (pod opieką M. Nowaczka)"),
    "Wawrzyniec Pilaszkiewicz": ("Wawrzyniec", "Pilaszkiewicz", "Laurentius Pilaszkiewicz", "Kraśnik", "Wójt kraśnicki"),
    "Szymon Frankiewicz": ("Szymon", "Frankiewicz", "Szymon Frankiewicz", "Kraśnik", "Konsul / burmistrz / wójt kraśnicki"),
    "Adam Wilczyński": ("Adam", "Wilczyński", "Adam Wilczyński", "Kraśnik", "Konsul / burmistrz kraśnicki"),
    "Szymon Marszałek": ("Szymon", "Marszałek", "Szymon Marszałek, Szymon Marszałkowski", "Kraśnik", "Konsul / burmistrz / wójt kraśnicki"),
    "Szymon Marszałkowski": ("Szymon", "Marszałek", "Szymon Marszałek, Szymon Marszałkowski", "Kraśnik", "Konsul / burmistrz / wójt / prezydent kraśnicki"),
    "Andrzej Zdybiowicz": ("Andrzej", "Zdybiowicz", "Andrzej Zdybiowicz", "Kraśnik", "Konsul / burmistrz / cechmistrz kuśnierski"),
    "Albert Tokarz": ("Albert", "Tokarz", "Albert Tokarz", "Kraśnik", "Ławnik kraśnicki"),
    "Jakub Zysko": ("Jakub", "Zysko", "Jakub Zysko", "Przedmieście Piasek (Kraśnik)", "Ławnik / taksator / podatnik"),
    "Mikołaj Okun": ("Mikołaj", "Okun", "Mikołaj Okun, Mikołay Okun", "Kraśnik", "Ławnik / cechmistrz szewski / deputat"),
    "Franciszek Wietrzycki": ("Franciszek", "Wietrzycki", "Franciszek Wietrzycki", "Kraśnik", "Ławnik kraśnicki / podatnik"),
    "Franciszek Kosidło": ("Franciszek", "Kosidło", "Franciszek Kosidło", "Kraśnik", "Ławnik / cechmistrz kowalski / komplanator"),
    "Józef Laszkowicz": ("Józef", "Łaszkowicz", "Józef Laszkowicz, Józef Łaszkowicz", "Kraśnik", "Ławnik kraśnicki / komplanator"),
    "Józef Łaszkowicz": ("Józef", "Łaszkowicz", "Józef Laszkowicz, Józef Łaszkowicz", "Kraśnik", "Ławnik kraśnicki / komplanator"),
    "Mikołaj": ("Mikołaj", "[Cechmistrz szewski]", "Nicolaus", "Kraśnik", "Cechmistrz szewski"),
    "Jan Morel": ("Jan", "Morel", "Joannes Morel, Jan Morel", "Kraśnik", "Cechmistrz tkacki / ławnik / komplanator"),
    "Sebastian Bartoszek": ("Sebastian", "Bartoszek", "Sebestyan Bartoszek", "Przedmieście Piasek (Kraśnik)", "Wójt przedmiejski z Piasku"),
    "Paweł Wiatrek": ("Paweł", "Wiatrek", "Paweł Wiatrek", "Przedmieście Zarzecze (Kraśnik)", "Wójt przedmiejski z Zarzecza / świadek"),
    "Tomasz Młynarczyk": ("Tomasz", "Młynarczyk", "Tomasz Młynarczyk, Tomek Młynarczyk", "Góry i Podlesie (Kraśnik)", "Wójt przedmiejski na Górach i Podlesiu / dziesiętnik"),
    "Tomek Młynarczyk": ("Tomasz", "Młynarczyk", "Tomasz Młynarczyk, Tomek Młynarczyk", "Góry i Podlesie (Kraśnik)", "Wójt przedmiejski na Górach i Podlesiu / dziesiętnik"),
    "J. Dolinowski": ("J.", "Dolinowski", "J. Dolinowski?", "Kraśnik", "Urzędnik sądowy XIX w. (atestacja)"),
    "Stanisław Sidaczyk": ("Stanisław", "Sidaczyk", "Stanisław Sidak, Stanisław Sidacki, Stanisław Sidacz, Stanisław Sidaczyk", "Kraśnik", "Mieszczanin / cechmistrz młodszy / poborca"),
    "Stanisław Sidacki": ("Stanisław", "Sidaczyk", "Stanisław Sidak, Stanisław Sidacki, Stanisław Sidacz, Stanisław Sidaczyk", "Kraśnik", "Mieszczanin / cechmistrz młodszy / poborca"),
    "Stanisław Sidacz": ("Stanisław", "Sidaczyk", "Stanisław Sidak, Stanisław Sidacki, Stanisław Sidacz, Stanisław Sidaczyk", "Kraśnik", "Mieszczanin / cechmistrz młodszy / poborca"),
    "Antoni Szulciński": ("Antoni", "Szulciński", "Antoni Szuleciński, Antoni Szulciński", "Kraśnik", "Brat kunsztu szewskiego / ławnik"),
    "Szymon Dudek": ("Szymon", "Dudkowski", "Szymon Dudek, Szymon Dudkowicz, Szymon Dudkowski", "Kraśnik", "Mieszczanin kraśnicki / brat szewski / podatnik"),
    "Szymon Dudkowski": ("Szymon", "Dudkowski", "Szymon Dudek, Szymon Dudkowicz, Szymon Dudkowski", "Kraśnik", "Mieszczanin kraśnicki / brat szewski / podatnik"),
    "Matyjasz Kapalski": ("Matyjasz", "Kapalski", "Maciej Kapalski, Kazimierz Kapalski, Matyjasz Kapalski", "Urzędów", "Mieszczanin i szewc urzędowski"),
    "Maciej Kapalski": ("Matyjasz", "Kapalski", "Maciej Kapalski, Kazimierz Kapalski, Matyjasz Kapalski", "Urzędów", "Mieszczanin i szewc urzędowski"),
    "Kazimierz Ambrozek": ("Kazimierz", "Ambrozek", "Kazimierz Ambrozek", "Urzędów", "Cechmistrz / deputat szewski z Urzędowa"),
    "Tomasz Marszałek": ("Tomasz", "Marszałek", "Tomasz Marszałek", "Urzędów", "Radca stary i deputat z Urzędowa"),
    "Franciszek Ilinkowicz": ("Franciszek", "Ilinkowicz", "Franciszek Ilnikiewicz, Jelinkiewicz, Franciszek Ilinkowicz", "Urzędów", "Brat szewski / deputat z Urzędowa"),
    "Adam Sołoniak": ("Adam", "Sołoniak", "Adam Sotsoniak?", "Kraśnik", "Brat kunsztu szewskiego / rezydent"),
    "Michał Sołoniak": ("Michał", "Sołoniak", "Michał Sotsoniak?", "Kraśnik", "Brat kunsztu szewskiego / poborca"),
    "Andrzej Sadowski": ("Andrzej", "Sadowski", "Andrzej Sadowski", "Kraśnik", "Pisarz miejski kraśnicki"),
    "Matyjasz Fruga": ("Matyjasz", "Fruga", "Matyasz Fruga, Maciej Fruga, Matyjasz Fruga", "Kraśnik", "Mieszczanin / poborca / podskarbi bracki"),
    "Matyasz Fruga": ("Matyjasz", "Fruga", "Matyasz Fruga, Maciej Fruga, Matyjasz Fruga", "Kraśnik", "Mieszczanin / poborca / podskarbi bracki"),
    "Maciej Fruga": ("Matyjasz", "Fruga", "Matyasz Fruga, Maciej Fruga, Matyjasz Fruga", "Kraśnik", "Mieszczanin / poborca / podskarbi bracki"),
    "Grzegorz Pilaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Grzegorz Pilaszkiewicz", "Kraśnik", "Mieszczanin / szafarz / konsul / burmistrz"),
    "Antoni Wilgocki": ("Antoni", "Wilgocki", "Antoni Wilgocki", "Kraśnik", "Mieszczanin kraśnicki"),
    "Małżonka Antoniego Wilgockiego": ("Córka Grzegorza", "Pilaszkiewicza", "Małżonka Antoniego Wilgockiego, Córka Grzegorza Pilaszkiewicza", "Kraśnik", "Mieszczka kraśnicka"),
    "Córka Grzegorza Pilaszkiewicza": ("Córka Grzegorza", "Pilaszkiewicza", "Małżonka Antoniego Wilgockiego, Córka Grzegorza Pilaszkiewicza", "Kraśnik", "Mieszczka kraśnicka"),
    "Augustyn Piotrowczyk": ("Augustyn", "Piotrowczyk", "Augustyn Piotrowczyk", "Przedmieście Zarzecze (Kraśnik)", "Mieszczanin / podatnik"),
    "Stanisław Kilianek": ("Stanisław", "Kilianek", "Stanisław Jelianek, Stanisław Lelianek, Stanisław Kilianek", "Przedmieście Zarzecze (Kraśnik)", "Wójt z Zarzecza / podatnik"),
    "Mikołaj Przepada": ("Mikołaj", "Przepada", "Pracowity Mikołaj Przepada", "Budzyń", "Chłop ze wsi Budzynia"),
    "Grzegorz Kępa": ("Grzegorz", "Kępa", "Grzegorz Kępa", "Kraśnik", "Mieszczanin kraśnicki / podatnik"),
    "Paweł Kępa": ("Paweł", "Kępa", "Paweł Kępa", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Mikołaj Grzymek": ("Mikołaj", "Grzymek", "Mikołaj Grzymek", "Kraśnik", "Szafarz miejski / komplanator"),
    "Samuel Wierzbowski": ("Samuel", "Wierzbowski", "Samuel Wierzbowski", "Ordynacja Zamoyska", "Miecznik żytomierski / Ekonom Generalny Ordynacji Zamoyskiej"),
    "Jan Borzęcki": ("Jan", "Borzęcki", "Jan Borzęcki Adm.", "Kraśnik / Klucz Kraśnicki", "Administrator Klucza Kraśnickiego"),
    "Jmć Pan Administrator Klucza Kraśnickiego": ("Jan", "Borzęcki", "Jmć Pan Administrator Klucza Kraśnickiego, Jan Borzęcki", "Kraśnik / Klucz Kraśnicki", "Administrator Klucza Kraśnickiego"),
    "Jmć Pan Administrator": ("Jan", "Borzęcki", "Jmć Pan Administrator, Jan Borzęcki", "Kraśnik / Klucz Kraśnicki", "Administrator Klucza Kraśnickiego"),
    "Wojtek Strażnik Miejski": ("Wojciech", "Bojek", "Wojtek Strażnik Miejski, Wojciech Bojek Strażnik, Wojtek Strażnik", "Kraśnik", "Strażnik miejski kraśnicki"),
    "Wojtek Strażnik": ("Wojciech", "Bojek", "Wojtek Strażnik Miejski, Wojciech Bojek Strażnik, Wojtek Strażnik", "Kraśnik", "Strażnik miejski kraśnicki"),
    "Wojciech Bojek": ("Wojciech", "Bojek", "Wojtek Strażnik Miejski, Wojciech Bojek Strażnik, Wojtek Strażnik", "Kraśnik", "Strażnik miejski kraśnicki"),
    "Mikołaj Biega": ("Mikołaj", "Biegańczyk", "Mikołaj Biega, Mikołay Biegańczyk, Mikołaj Biegańczyk, Mikołaj Biegay", "Przedmieście Zarzecze (Kraśnik)", "Mieszczanin / szafarz / burmistrz / podskarbi bracki"),
    "Mikołaj Biegańczyk": ("Mikołaj", "Biegańczyk", "Mikołaj Biega, Mikołay Biegańczyk, Mikołaj Biegańczyk, Mikołaj Biegay", "Przedmieście Zarzecze (Kraśnik)", "Mieszczanin / szafarz / burmistrz / podskarbi bracki"),
    "Mikołaj Biegay": ("Mikołaj", "Biegańczyk", "Mikołaj Biega, Mikołay Biegańczyk, Mikołaj Biegańczyk, Mikołaj Biegay", "Przedmieście Zarzecze (Kraśnik)", "Mieszczanin / szafarz / burmistrz / podskarbi bracki"),
    "Leyzor": ("Leyzor", "Dawidowicz", "Niewierny Leyzor Dawidowicz, Leyzor", "Kraśnik", "Szynkarz żydowski"),
    "Leyzor Dawidowicz": ("Leyzor", "Dawidowicz", "Niewierny Leyzor Dawidowicz, Leyzor", "Kraśnik", "Szynkarz żydowski"),
    "Stanisław Wilczyński": ("Stanisław", "Wilczyński", "Stanisław Młynarz, Stanisław Wilczyński", "Kraśnik / Podwale", "Młynarz podmiejski / podatnik"),
    "Stanisław Młynarz": ("Stanisław", "Wilczyński", "Stanisław Młynarz, Stanisław Wilczyński", "Kraśnik / Podwale", "Młynarz podmiejski / podatnik"),
    "Młynarka podmiejska": ("Stanisławowa", "Wilczyńska", "Młynarka podmiejska, Stanisławowa Wilczyńska", "Przedmieście (Kraśnik)", "Młynarka podmiejska"),
    "Stanisławowa Wilczyńska": ("Stanisławowa", "Wilczyńska", "Młynarka podmiejska, Stanisławowa Wilczyńska", "Przedmieście (Kraśnik)", "Młynarka podmiejska"),
    "Jan Fiszer": ("Jan", "Fiszer", "Jan Kotlarz, Jan Fisior, Jan Fisier, Jan Fiszer Kotlarz", "Kraśnik", "Kotlarz kraśnicki / poborca / podatnik"),
    "Jan Kotlarz": ("Jan", "Fiszer", "Jan Kotlarz, Jan Fisior, Jan Fisier, Jan Fiszer Kotlarz", "Kraśnik", "Kotlarz kraśnicki / poborca / podatnik"),
    "Jan Fiszer Kotlarz": ("Jan", "Fiszer", "Jan Kotlarz, Jan Fisior, Jan Fisier, Jan Fiszer Kotlarz", "Kraśnik", "Kotlarz kraśnicki / poborca / podatnik"),
    "Grzegorz Kowal": ("Grzegorz", "Kowal", "Grzegorz Rycyk, Grzegorz Kowal", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Grzegorz Bitka": ("Grzegorz", "Bitka", "Grzegorz Bitka", "Rzeczyca Ziemiańska", "Poddany Jmć Pana Michała Wronowskiego"),
    "Marcin Zdyb": ("Marcin", "Zdyb", "Marcin Zdyb", "Rzeczyca Ziemiańska / Przedmieście Piasek (Kraśnik)", "Poddany z Rzeczycy / poborca / podatnik"),
    "Jan Jazdyk": ("Jan", "Jazdyk", "Jan Jazdyk", "Kraśnik", "Mieszczanin kraśnicki / podatnik"),
    "Japsz Leskowicz": ("Japsz", "Leskowicz", "Japsz Leybowicz, Japsz Leskowicz", "Kraśnik", "Aktor / kredytor żydowski"),
    "Mosiek Szymonowicz": ("Mosiek", "Szymonowicz", "Niewierny Mosiek Szymonowicz", "Kraśnik", "Obywatel żydowski"),
    "Mosko Hoplikowicz": ("Mosiek", "Hoplikowicz", "Mosko Hoplikowicz, Mosiek Hoplikowicz", "Kraśnik", "Obywatel żydowski"),
    "Mosiek Hoplikowicz": ("Mosiek", "Hoplikowicz", "Mosko Hoplikowicz, Mosiek Hoplikowicz", "Kraśnik", "Obywatel żydowski"),
    "Syn Maryanczyn": ("Mosiek", "[Syn Maryanczyn]", "Syn Maryanczyn, Mosiek syn Maryanczyn", "Kraśnik", "Sługa Jmć Pana Rotmistrza"),
    "Stanisław Wilk": ("Stanisław", "Wilk", "Stanisław Wilk", "Kraśnik", "Młynarz miejski kraśnicki"),
    "Maryanna Wilkowa": ("Maryanna", "Wilkowa", "Maryanna Brzeska, Maryanna Wilkowa", "Kraśnik", "Młynarka miejska (żona Stanisława Wilka)"),
    "Janowa Chodejowska": ("Barbara", "Chodejowska", "Janowa Chodejowska, Janowa Hordyjowska, Barbara Chodejowska", "Kraśnik", "Mieszczka kraśnicka (żona Jana Chodejowskiego)"),
    "Barbara Chodejowska": ("Barbara", "Chodejowska", "Janowa Chodejowska, Janowa Hordyjowska, Barbara Chodejowska", "Kraśnik", "Mieszczka kraśnicka (żona Jana Chodejowskiego)"),
    "Jan Chodejowski": ("Jan", "Chodejowski", "Jan Chodejowski", "Kraśnik", "Mieszczanin kraśnicki / podatnik"),
    "Mosiek Eliaszowicz": ("Mosiek", "Eliaszowicz", "Mosko Eliaszowicz, Mosiek Eliaszowicz", "Kraśnik", "Rzeźnik żydowski"),
    "Mosko Jakubowicz": ("Mosiek", "Jakubowicz", "Niewierny Mosko Jakubowicz, Mosiek Jakubowicz", "Kraśnik", "Obywatel żydowski / nabywca"),
    "Mosiek Jakubowicz": ("Mosiek", "Jakubowicz", "Niewierny Mosko Jakubowicz, Mosiek Jakubowicz", "Kraśnik", "Obywatel żydowski / nabywca"),
    "Andrzej Synkowicz": ("Andrzej", "Synkowicz", "Andrzej Synkowicz", "Kraśnik", "Mieszczanin kraśnicki"),
    "Magdalena Śmigurówna": ("Magdalena", "Synkowiczowa", "Magdalena Śmigurówna, Magdalena Synkowiczowa", "Kraśnik", "Mieszczka kraśnicka (żona Andrzeja Synkowicza)"),
    "Magdalena Synkowiczowa": ("Magdalena", "Synkowiczowa", "Magdalena Śmigurówna, Magdalena Synkowiczowa", "Kraśnik", "Mieszczka kraśnicka (żona Andrzeja Synkowicza)"),
    "Stanisław Zdybiowicz": ("Stanisław", "Zdybiowicz", "Stanisław Zdybiowicz", "Kraśnik", "Mieszczanin / cechmistrz kuśnierski"),
    "Wojciech Tokarz": ("Wojciech", "Tokarz", "Wojciech Tokarz", "Przedmieście Piasek (Kraśnik)", "Mieszczanin / rękojemca / podatnik"),
    "Wojciech Czeley": ("Wojciech", "Czeley", "Wojciech Czeley", "Przedmieście Piasek (Kraśnik)", "Mieszczanin / wójt z Piasku / podatnik"),
    "Antoni Jayczyk": ("Antoni", "Jayczyk", "Antoni Jayczyk", "Przedmieście Piasek (Kraśnik)", "Mieszczanin / rękojemca / podatnik"),
    "Stanisław Pyzik": ("Stanisław", "Pyzik", "Stanisław Pyzik", "Przedmieście Zarzecze (Kraśnik)", "Świadek / podatnik"),
    "Jan Rodzonek": ("Jan", "Rodzonek", "Jaś Rodzonek, Jan Rodzonek", "Przedmieście Zarzecze (Kraśnik)", "Świadek / podatnik"),
    "Maier Moskowicz": ("Maier", "Moskowicz", "Maier Moskowicz", "Kraśnik", "Syndyk synagogi kraśnickiej"),
    "Zaimwel Lewkowicz": ("Zaimwel", "Lewkowicz", "Zaimwel Lewkowicz", "Kraśnik", "Obywatel żydowski"),
    "Jakubowa Słomowiczowa": ("Jakubowa", "Słomowiczowa", "Niewierna Jakubowa Słomowiczowa", "Kraśnik", "Wdowa / obywatelka kraśnicka"),
    "Izrael Jakubowicz": ("Izrael", "Jakubowicz", "Izrael Jakubowicz", "Kraśnik", "Obywatel żydowski"),
    "Maier Jakubowicz": ("Maier", "Jakubowicz", "Maier Jakubowicz", "Kraśnik", "Obywatel żydowski"),
    "Szyja Moskowicz": ("Szyja", "Moskowicz", "Szyja Moskowicz", "Kraśnik", "Obywatel żydowski"),
    "Wulf Chemiowicz": ("Wulf", "Chemiowicz", "Wulf Chemiowicz", "Kraśnik", "Obywatel żydowski"),
    "Wojciech Grząska z Budzynia": ("Wojciech", "Grząska", "Wojciech Grząska z Budzynia, Wojciech Grząska", "Przedmieście Piasek / Zarzecze (Kraśnik)", "Podatnik sympli"),
    "Wojciech Grząska": ("Wojciech", "Grząska", "Wojciech Grząska z Budzynia, Wojciech Grząska", "Przedmieście Piasek / Zarzecze (Kraśnik)", "Podatnik sympli"),
    "Matyasz Taraszek": ("Maciej", "Taraszkiewicz", "Matyasz Taraszek, Matyasz Taraszkiewicz, Maciej Taraszkiewicz", "Przedmieście Piasek (Kraśnik)", "Wójt / poborca z Piasku / pogorzelec"),
    "Matyasz Taraszkiewicz": ("Maciej", "Taraszkiewicz", "Matyasz Taraszek, Matyasz Taraszkiewicz, Maciej Taraszkiewicz", "Przedmieście Piasek (Kraśnik)", "Wójt / poborca z Piasku / pogorzelec"),
    "Maciej Taraszkiewicz": ("Maciej", "Taraszkiewicz", "Matyasz Taraszek, Matyasz Taraszkiewicz, Maciej Taraszkiewicz", "Przedmieście Piasek (Kraśnik)", "Wójt / poborca z Piasku / pogorzelec"),
    "Matyasz Wilczek": ("Maciej", "Wilczek", "Matyasz Wilczek, Maciej Wilczek", "Góry i Podlesie (Kraśnik)", "Wójt / poborca / świadek"),
    "Maciej Wilczek": ("Maciej", "Wilczek", "Matyasz Wilczek, Maciej Wilczek", "Góry i Podlesie (Kraśnik)", "Wójt / poborca / świadek"),
    "Bartosz Rzadkowski": ("Bartłomiej", "Rzadkowski", "Bartosz Rzadkowski, Bartłomiej Rzadkowski", "Przedmieście Zarzecze (Kraśnik)", "Poborca z Zarzecza / przyjaciel ugody"),
    "Bartłomiej Rzadkowski": ("Bartłomiej", "Rzadkowski", "Bartosz Rzadkowski, Bartłomiej Rzadkowski", "Przedmieście Zarzecze (Kraśnik)", "Poborca z Zarzecza / przyjaciel ugody"),
    "Bartosz Zdyb": ("Bartłomiej", "Zdyb", "Bartosz Zdyb, Bartłomiej Zdyb", "Góry i Podlesie (Kraśnik)", "Wójt / poborca / podskarbi bracki"),
    "Bartłomiej Zdyb": ("Bartłomiej", "Zdyb", "Bartosz Zdyb, Bartłomiej Zdyb", "Góry i Podlesie (Kraśnik)", "Wójt / poborca / podskarbi bracki"),
    "Maciej Łaszkowicz": ("Maciej", "Łaszkowicz", "Maciey Łaszkowic, Maciej Łaszkowicz, Mathias Łaszkowicz", "Kraśnik", "Poborca / ławnik / cechmistrz tkacki"),
    "Matyasz Łaszkowicz": ("Maciej", "Łaszkowicz", "Matyasz Łaszkowicz, Maciey Łaszkowic, Maciej Łaszkowicz", "Kraśnik", "Poborca / ławnik / cechmistrz tkacki"),
    "Marcyall Blumberg": ("Marcyall", "Blumberg", "P. C. A. Blumberg, P: C: A: Blumberk", "Zamość / Ordynacja Zamoyska", "Urzędnik ordynacki (aprobator zapisów)"),
    "Mosiek Lewkowicz": ("Mosiek", "Lewkowicz", "Mosko Lewkowicz, Mosiek Lewkowicz", "Kraśnik", "Obywatel żydowski / nabywca"),
    "Franciszek Potokowicz": ("Franciszek", "Potokowicz", "Franciszek Potokowicz", "Kraśnik", "Burmistrz kraśnicki"),
    "Antoni Petrykowski": ("Antoni", "Petrykowski", "Antoni Petrykowski", "Kraśnik", "Poborca / konsul / burmistrz / cechmistrz kowalski"),
    "Wojciech Potokowicz": ("Wojciech", "Potokowicz", "Adalbertus Potokowicz, Wojciech Potokowicz", "Kraśnik", "Konsul kraśnicki"),
    "Antoni Pilaszkowicz": ("Antoni", "Pilaszkowicz", "Antoni Pilaszkowicz", "Kraśnik", "Ławnik kraśnicki"),
    "Jędrzej Świtała": ("Jędrzej", "Świtała", "Jędrzej Świtała", "Kraśnik", "Woźny / sługa miejski kraśnicki"),
    "Franciszek Barankiewicz": ("Franciszek", "Barankiewicz", "Franciszek Barankiewicz", "Kraśnik", "Mieszczanin kraśnicki / aktor"),
    "Kazimierzowa Barankiewiczowa": ("Kazimierzowa", "Barankiewiczowa", "Kazimierzowa Barankiewiczowa", "Kraśnik", "Mieszczka kraśnicka / pozwana"),
    "Kazimierz Młynarski": ("Kazimierz", "Młynarski", "Kazimierz Młynarski", "Kraśnik", "Mieszczanin kraśnicki / pozwany"),
    "Jan Barankiewicz": ("Jan", "Barankiewicz", "Jan Barankiewicz", "Kraśnik", "Mieszczanin kraśnicki (nieboszczyk)"),
    "Józef Godowski": ("Józef", "Godowski", "Józef Godowski", "Kraśnik", "Mieszczanin kraśnicki / świadek"),
    "Kazimierzowa Lachuniowa": ("Kazimierzowa", "Lachowa", "Kazimierzowa Lachuniowa, Kazimierzowa Lachowa", "Kraśnik", "Mieszczka kraśnicka / aktorka"),
    "Kazimierzowa Lachowa": ("Kazimierzowa", "Lachowa", "Kazimierzowa Lachuniowa, Kazimierzowa Lachowa", "Kraśnik", "Mieszczka kraśnicka / aktorka"),
    "Janowa Jazdykowa": ("Janowa", "Jazdykowa", "Janowa Jazdykowa", "Kraśnik", "Mieszczka kraśnicka / pozwana"),
    "Jan Okoń": ("Jan", "Okoń", "Jan Okoń", "Kraśnik", "Mieszczanin kraśnicki / aktor"),
    "Maciej Młynarczyk": ("Maciej", "Młynarczyk", "Maciej Młynarczyk", "Kraśnik", "Pozwany w ugodzie"),
    "Jędrzej Marcowicz": ("Jędrzej", "Marcowicz", "Jędrzej Marcowicz", "Kraśnik", "Strona komplanacji rodzinnej"),
    "Maciej Łapka": ("Maciej", "Łapka", "Maciej Łapka", "Przedmieście Piasek (Kraśnik)", "Wójt z Piasku / strona komplanacji"),
    "Bartłomiej Łapka": ("Bartłomiej", "Łapka", "Bartłomiej Łapka", "Kraśnik", "Strona komplanacji rodzinnej"),
    "Jan Szubartowski": ("Jan", "Szubartowski", "Jan Szubartowski", "Kraśnik", "Podskarbi Bractwa Różańca Świętego / pozwany"),
    "Wojciech Buś": ("Wojciech", "Buś", "Wojciech Bus, Wojciech Buś", "Kraśnik", "Mieszczanin kraśnicki"),
}

for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    skan = int(rec["nr_skanu"])
    rok_raw = rec.get("data_rok", "1733")
    rok = rok_raw.split("–")[0].strip() if "–" in rok_raw else rok_raw.strip()
    opis = rec.get("opis_sprawy", "")
    kategoria = rec.get("kategoria", "")

    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        rola_txt = role_match.group(1).strip() if role_match else kategoria
        entity_part = item[:role_match.start()].strip() if role_match else item

        brackets = re.findall(r"\[([^\]]+)\]", entity_part)
        clean_name = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        clean_name = re.sub(r"\s+", " ", clean_name).strip()

        variants_list = [clean_name] + [v.strip() for b in brackets for v in b.split("/") if v.strip()]

        if clean_name in CANON:
            imie, nazwisko, w_base, miejsce, funkcja = CANON[clean_name]
            all_vars = ", ".join(list(dict.fromkeys([v.strip() for v in w_base.split(",") if v.strip()] + variants_list)))
        else:
            parts = clean_name.split()
            if len(parts) == 1:
                imie, nazwisko = "", parts[0]
            elif parts[0] in {"Pan", "Panowie", "Jmć", "Niewierna", "Pracowity", "Uczciwy", "Sławetny", "Ksiądz", "Pani", "Wdowa", "Żyd", "Sługa", "Córka", "Żona", "Małżonka"}:
                imie = " ".join(parts[:-1])
                nazwisko = parts[-1]
            elif len(parts) == 2:
                imie, nazwisko = parts[0], parts[1]
            else:
                imie = parts[0]
                nazwisko = " ".join(parts[1:])
            all_vars = ", ".join(list(dict.fromkeys(variants_list)))
            miejsce = "Kraśnik (z akt)"
            if "Przedmieście Piasek" in kategoria or "Piasku" in rola_txt:
                miejsce = "Przedmieście Piasek (Kraśnik)"
            elif "Przedmieście Zarzecze" in kategoria or "Zarzecza" in rola_txt:
                miejsce = "Przedmieście Zarzecze (Kraśnik)"
            elif "Góry i Podlesie" in kategoria or "Gór i Podlesia" in rola_txt:
                miejsce = "Góry i Podlesie (Kraśnik)"
            elif "Miasto" in kategoria:
                miejsce = "Kraśnik"
            elif "Urzędów" in rola_txt or "urzędowsk" in rola_txt.lower() or "Urzędowa" in clean_name:
                miejsce = "Urzędów"
            elif "Wyżnic" in clean_name or "Wyżnic" in rola_txt:
                miejsce = "Wyżnica"
            elif "Budzyn" in clean_name or "Budzyn" in rola_txt:
                miejsce = "Budzyń"
            elif "Rzeczycy" in clean_name or "Rzeczycy" in rola_txt:
                miejsce = "Rzeczyca Ziemiańska"
            elif "Stróży" in rola_txt:
                miejsce = "Stróża"
            elif "Dzierzkowic" in rola_txt:
                miejsce = "Dzierzkowice"
            funkcja = rola_txt

        wystapienie = [{
            "skan": skan,
            "rok": rok,
            "rola": rola_txt,
            "opis": opis[:140] + ("..." if len(opis) > 140 else ""),
        }]
        merge_or_add(imie, nazwisko, all_vars, miejsce, funkcja, wystapienie)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

seen_keys = set()
for p in gen_data:
    k = (p["imie"], p["nazwisko"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat klucza: {k}")
    seen_keys.add(k)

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
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j30_part7.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j30_part7.json", "w", encoding="utf-8") as f:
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
with open("/home/ubuntu/workspace/Gen/krasnik_j30_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j30_part7.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
