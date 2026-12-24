#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part2.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#50 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part2.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part1.json", "r", encoding="utf-8") as f:
    part1_gen = json.load(f)

profiles = {}
order = []

for rec in part1_gen:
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


# --- Aktualizacje i nowe osoby ze skanów #26-#50 ---
merge_or_add("Żuryński", "Matyasz", "Szafarz Żuryński, Matyasz Żuryński", "Miasto Kraśnik", "szafarz, burmistrz", [
    w(26, 1711, "odebrał 4 zł z retent; pożyczka 76 zł 14 gr z Felixem", "Rachunki przedelekcyjne"),
    w(27, 1711, "odebrał 4 zł z retent przeszłej elekcji", "Rachunki przedelekcyjne"),
    w(28, 1711, "obrany burmistrzem/rajcą (3. miejsce)", "Elekcja Magistratu"),
    w(29, 1711, "przedłożył regestr składkowy na 13 zł 22 gr", "Rejestr długów"),
    w(31, 1711, "przedłożył regestr składkowy na 13 zł 22 gr (dublet)", "Dublet mikrofilmu"),
    w(34, 1712, "burmistrz, rozliczył perceptę 151 zł 24 gr 2 den. i expensę 174 zł 24 gr 2 den.", "Rachunki przedelekcyjne"),
    w(38, 1712, "obrany burmistrzem (2. miejsce)", "Elekcja Magistratu"),
    w(45, 1712, "wypłata 8 zł Józefowi Wilkowi z jego regestru", "Rejestr spłaconych długów"),
    w(48, 1717, "remanent 183 zł 6 gr z r. 1709 oraz wzmianka o zagubieniu sympli", "Rachunki przedelekcyjne"),
    w(50, 1717, "burmistrz, regestr talerzy szeflowych od kucharzy żydowskich (58 zł 2 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Szafarz", "Felix", "Felix, Szafarz Felix, Felix Szmul", "Miasto Kraśnik", "szafarz żydowski", [
    w(26, 1711, "pożyczył miastu z Żuryńskim 76 zł 14 gr", "Rachunki przedelekcyjne"),
    w(28, 1711, "obrany szafarzem żydowskim przy Stanisławie Opatowskim", "Elekcja Magistratu"),
    w(29, 1711, "wierzyciel miasta na 20 zł za konia wziętego z komendy", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 20 zł za konia (dublet)", "Dublet mikrofilmu"),
])

merge_or_add("Stolnik Buski", "N.", "Stolnik Buski, Marszałek Domu Pańskiego", "Ordynacja Zamoyska", "stolnik buski, marszałek domu pańskiego", [
    w(27, 1711, "wydał list z 21 I 1710 r. nakazujący równy podział percepty z Żydami", "Rachunki przedelekcyjne"),
])

merge_or_add("Miączyński", "N.", "JMP Miączyński? / Sieniawski?, Sieniawski?", "Korona / Zamojszczyzna", "egzekutor podatków [?]", [
    w(27, 1711, "wzmiankowany przy ekspensie 90 zł Żydów podczas przyjazdu na egzekucję pogłównego", "Rachunki przedelekcyjne"),
])

merge_or_add("Pinkwas", "N.", "Pinkwas", "Miasto Kraśnik", "arendarz żydowski", [
    w(28, 1711, "rozliczony z wójtem Połokowiczem, reszta do pogłównego 23 zł 24 gr", "Elekcja Magistratu"),
    w(46, 1712, "otrzymał spłaty od Żaka (150 zł), Leśka (100 zł), Rodzonka (65 zł), Wysołka (110 zł) i Jeść (18 zł)", "Rejestr spłaconych długów"),
    w(48, 1717, "remanent 23 zł 24 gr z r. 1711 od pogłównego", "Rachunki przedelekcyjne"),
])

merge_or_add("Połokowicz", "Adam", "Adam Połokowicz", "Miasto Kraśnik", "wójt, burmistrz", [
    w(28, 1711, "obrany na urząd wójtowski", "Elekcja Magistratu"),
    w(29, 1711, "wierzyciel miasta na 34 zł", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 34 zł (dublet)", "Dublet mikrofilmu"),
    w(33, 1711, "wójt i sędzia, odebrał wszystkie regestra i dokumenty do archiwum", "Nota archiwalno-skarbowa"),
    w(38, 1712, "obrany wójtem miasta Kraśnika", "Elekcja Magistratu"),
    w(48, 1717, "remanent wg jego regestru z r. 1711 (1009 zł 9 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Barankowicz", "Jan", "Jan Barankowicz", "Miasto Kraśnik", "burmistrz, lentwójt, deputat, szafarz", [
    w(28, 1711, "obrany burmistrzem/rajcą (1. miejsce)", "Elekcja Magistratu"),
    w(29, 1711, "wierzyciel miasta na 34 zł", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 34 zł (dublet)", "Dublet mikrofilmu"),
    w(38, 1712, "obrany lentwójtem i deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
    w(39, 1712, "obrany szafarzem miejskim z Kazimierzem Soleckim", "Elekcja Magistratu"),
    w(50, 1717, "szafarz generalny w latach 1712–1715 (regestra na 840 zł 20 gr, 2033 zł 10 gr, 1865 zł 10 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Pilaszkiewicz", "Wawrzyniec", "Wawrzyniec Pilaszkiewicz", "Miasto Kraśnik", "burmistrz / rajca", [
    w(28, 1711, "obrany burmistrzem/rajcą (2. miejsce)", "Elekcja Magistratu"),
    w(38, 1712, "obrany burmistrzem (1. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Nowacki", "Matyasz", "Matyasz Nowacki", "Miasto Kraśnik", "burmistrz / rajca", [
    w(28, 1711, "obrany burmistrzem/rajcą (4. miejsce)", "Elekcja Magistratu"),
    w(29, 1711, "wierzyciel miasta na 12 zł 5 gr", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 12 zł 5 gr (dublet)", "Dublet mikrofilmu"),
])

merge_or_add("Zminda", "Jan", "Jan Zminda, Żmindlina", "Miasto Kraśnik", "lentwójt, burmistrz", [
    w(28, 1711, "obrany lentwójtem miasta Kraśnika", "Elekcja Magistratu"),
    w(29, 1711, "wierzyciel miasta na 40 zł", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 40 zł (dublet)", "Dublet mikrofilmu"),
    w(38, 1712, "obrany burmistrzem (3. miejsce)", "Elekcja Magistratu"),
    w(41, 1712, "trzymał wygon miejski w zastawie za dług", "Ordynacja miejska"),
    w(45, 1712, "Żmindlina — wypłata 12 zł 10 gr za piwo na stację", "Rejestr spłaconych długów"),
])

merge_or_add("Boszkowski", "Wawrzyniec", "Wawrzyniec Boszkowski, Broszkowski?", "Miasto Kraśnik", "deputat miejski", [
    w(28, 1711, "obrany na deputację z urzędu miejskiego", "Elekcja Magistratu"),
])

merge_or_add("Wilk", "Adam", "Adam Wilk", "Miasto Kraśnik", "pisarz miejski", [
    w(28, 1711, "obrany pisarzem miejskim", "Elekcja Magistratu"),
])

merge_or_add("Opatowski", "Stanisław", "Stanisław Opatowski, Opatowski", "Miasto Kraśnik", "szafarz miejski, exactor", [
    w(28, 1711, "obrany szafarzem miejskim wraz z Felixem Szmulem", "Elekcja Magistratu"),
    w(34, 1712, "podał regestr percepty i expensy od 8 IV 1711 r. (152 zł 12 gr)", "Rachunki przedelekcyjne"),
    w(35, 1712, "rozliczył 6 kolejnych regestrów składkowych z lat 1711–1712", "Rachunki przedelekcyjne"),
    w(45, 1712, "wzmiankowany jego regestr ze składki 16 V 1711 r.", "Rejestr spłaconych długów"),
    w(48, 1717, "remanenty z r. 1712 (54 zł oraz 9 zł 26 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Młynarz", "Jan", "Młynarz Jan", "Miasto Kraśnik", "młynarz", [
    w(29, 1711, "wierzyciel miasta na 44 zł [14 zł?]", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 44 zł [14 zł?] (dublet)", "Dublet mikrofilmu"),
])

merge_or_add("Krawiec", "Żyd", "Żyd Krawiec", "Miasto Kraśnik", "krawiec", [
    w(29, 1711, "wierzyciel miasta na 12 zł", "Rejestr długów"),
    w(31, 1711, "wierzyciel miasta na 12 zł (dublet)", "Dublet mikrofilmu"),
])

merge_or_add("Maryanka", "N.", "Maryanka", "Miasto Kraśnik", "mieszkanka / wierzycielka", [
    w(29, 1711, "wierzycielka miasta na 2 zł za kozę wziętą na potrzebę miejską", "Rejestr długów"),
    w(31, 1711, "wierzycielka miasta na 2 zł za kozę (dublet)", "Dublet mikrofilmu"),
    w(45, 1712, "liczne wypłaty długów i dostaw (13 zł, 35 zł, 9 zł, 16 zł 15 gr, 3 zł, 11 zł 15 gr, 12 zł)", "Rejestr spłaconych długów"),
])

merge_or_add("Berko", "Moszkowicz", "Berko Żyd, Berko Moszkowicz", "Miasto Kraśnik", "arendarz Ratusza kraśnickiego", [
    w(30, 1711, "arendarz Ratusza (waga, sól, jatki, garnki)", "Dyspozycja"),
    w(32, 1711, "arendarz Ratusza (dublet)", "Dublet mikrofilmu"),
    w(42, 1712, "kontrakt na arendę Ratusza za 200 zł rocznie (4 raty po 50 zł)", "Ordynacja miejska"),
    w(49, 1717, "rozliczenie arendy Ratusza od 1706 r. i za 4 lata i kwartał 1712–1717 (850 zł)", "Rachunki przedelekcyjne"),
])

merge_or_add("Miecznik Kaliski", "N.", "P. Miecznik Kaliski", "Ordynacja Zamoyska", "miecznik kaliski, komisarz", [
    w(30, 1711, "autor wcześniejszej dyspozycji elekcyjnej zaleconej do egzekucji", "Dyspozycja"),
    w(32, 1711, "autor wcześniejszej dyspozycji (dublet)", "Dublet mikrofilmu"),
    w(41, 1712, "wydał wcześniejszy dekret w sprawie długu Kędzielińskiego?", "Ordynacja miejska"),
])

merge_or_add("Piotrowski", "Paweł Stanisław", "Paweł Stan. Piotrowski", "Ordynacja Zamoyska", "starosta horodelski, podskarbi ordynacji, komisarz", [
    w(30, 1711, "podpisał dyspozycję z 24 III 1711 r.", "Podpis komisarza"),
    w(32, 1711, "podpisał dyspozycję (dublet)", "Dublet mikrofilmu"),
    w(33, 1711, "podpisał notę o oddaniu regestrów wójtowi Połokowiczowi", "Nota archiwalno-skarbowa"),
    w(43, 1712, "podpisał ordynację z 12 XI 1712 r.", "Podpis komisarza"),
    w(46, 1712, "podpisał wykaz spłaconych długów z 12 XI 1712 r.", "Rejestr spłaconych długów"),
    w(48, 1717, "wzmiankowany jako autor regestru i sympli z r. 1712", "Rachunki przedelekcyjne"),
    w(49, 1717, "wzmiankowany przy rozliczeniu arendy Berka", "Rachunki przedelekcyjne"),
])

merge_or_add("Rodzonek", "Jan", "Jan Rodzonek", "Przedmieście Piasek / Zarzecze", "exactor, przedmieszczanin", [
    w(35, 1712, "przedmieszczanin zarzeczny, zapłacił składkę Stanisławowi Opatowskiemu", "Rachunki przedelekcyjne"),
    w(37, 1712, "exactor z Piasku, rozliczył 693 zł 8 gr (zostało 22 zł 3 gr)", "Rachunki przedelekcyjne"),
    w(45, 1712, "rozliczony w wykazie spłaconych długów (10 zł dla P. Dzierżawcy)", "Rejestr spłaconych długów"),
    w(46, 1712, "oddał arendarzowi Pinkwasowi 65 zł", "Rejestr spłaconych długów"),
])

merge_or_add("Żak", "Mikołaj", "Mikołaj Żak", "Miasto Kraśnik", "exactor, szafarz", [
    w(36, 1712, "exactor ze składki 6 VIII 1712 r. (238 zł 28 gr, restat 22 zł 28 gr 1 den.)", "Rachunki przedelekcyjne"),
    w(46, 1712, "oddał arendarzowi Pinkwasowi 150 zł", "Rejestr spłaconych długów"),
    w(48, 1717, "remanent 2 zł 18 gr 12 den. z r. 1712", "Rachunki przedelekcyjne"),
    w(50, 1717, "szafarz wraz z Janem Barankowiczem na symplę 1713–1714 (1865 zł 10 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Zycha", "Jakub", "Jakub Zycha, Łycha?", "Przedmieście Piasek", "wójt gromadzki, exactor", [
    w(36, 1712, "wójt gromadzki z Piasku, rozliczył 3 regestra na podymne (502 zł 18 gr)", "Rachunki przedelekcyjne"),
    w(45, 1712, "wzmiankowany jego regestr spłaconych długów", "Rejestr spłaconych długów"),
])

merge_or_add("Jeść", "Matyasz", "Matyasz Jeść", "Przedmieście Piasek", "exactor przedmiejski", [
    w(36, 1712, "rozliczył regestr z Piasku (417 zł 20 gr percepty, 453 zł 24 gr expensy)", "Rachunki przedelekcyjne"),
    w(46, 1712, "oddał Pinkwasowi 18 zł za jęczmień dla Moskwy", "Rejestr spłaconych długów"),
])

merge_or_add("Kwiatek", "Szymon", "Szymon Kwiatek", "Przedmieście Zarzecze", "exactor przedmiejski", [
    w(36, 1712, "rozliczył składkę na podymne z 16 V 1711 r. (151 zł)", "Rachunki przedelekcyjne"),
    w(46, 1712, "dostarczył krowę na dług Szmula Moszkowicza (34 zł)", "Rejestr spłaconych długów"),
])

merge_or_add("Kieliszek", "Stanisław", "Stanisław Kieliszek, Kiełbasa?", "Przedmieście Zarzecze", "exactor przedmiejski", [
    w(37, 1712, "rozliczył rachunki na podymne (229 zł 29 gr 1 den. percepty, 238 zł 11 gr expensy)", "Rachunki przedelekcyjne"),
])

merge_or_add("Szymek", "Andrzej", "Andrzej Szymek", "Przedmieście Góry i Podlesie", "dziesiętnik, exactor", [
    w(37, 1712, "exactor z Gór i Podlesia (1142 zł 8 gr percepty, restat 52 zł 29 gr)", "Rachunki przedelekcyjne"),
    w(45, 1712, "wypłata 5 zł Wojciechowi Doktorowi z jego regestru", "Rejestr spłaconych długów"),
    w(48, 1717, "dziesiętnik, remanent 52 zł 29 gr za regestrem P. Piotrowskiego", "Rachunki przedelekcyjne"),
])

merge_or_add("Taszyński", "Jan", "Jan Taszyński", "Miasto Kraśnik", "burmistrz", [
    w(38, 1712, "obrany burmistrzem (4. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Frankowicz", "Kacper", "Kacper Frankowicz", "Miasto Kraśnik", "pisarz miejski", [
    w(38, 1712, "ustanowiony pisarzem miejskim z pensją 80 zł rocznie", "Elekcja Magistratu"),
    w(39, 1712, "zasady wypłaty kwartalnej salarium pisarza", "Ordynacja miejska"),
    w(43, 1712, "wypłata ze składek za parę wołów wziętych na potrzebę miejską", "Ordynacja miejska"),
])

merge_or_add("Solecki", "Kazimierz", "Kazimierz Solecki, Kazimierz Solecki?, Kaliński?", "Miasto Kraśnik", "szafarz miejski", [
    w(39, 1712, "obrany szafarzem miejskim z Janem Barankowiczem", "Elekcja Magistratu"),
    w(50, 1717, "szafarz miejski z Janem Barankowiczem w latach 1712–1715", "Rachunki przedelekcyjne"),
])

merge_or_add("Dzierżawca", "N.", "JPan Pisarzewicz, P. Dzierżawca", "Klucz Kraśnicki", "dzierżawca klucza kraśnickiego", [
    w(39, 1712, "wzmiankowany przy nadzorze regensa nad szafarstwem", "Ordynacja miejska"),
    w(45, 1712, "spłata 10 zł za konia z regestru Jana Rodzonka", "Rejestr spłaconych długów"),
])

merge_or_add("Wójtowie Przedmiejscy", "Zbiorczo", "Wójtowie Przedmiejscy", "Przedmieścia Kraśnika", "wójtowie przedmiejscy", [
    w(40, 1712, "uregulowanie trybu ewentualnej zmiany wójtów przedmiejskich", "Ordynacja miejska"),
])

merge_or_add("Marońska", "Wdowa", "Wdowa Marońska, Maronchowa?", "Miasto Kraśnik", "wdowa, właścicielka domu", [
    w(41, 1712, "wdowa po nieboszczyku Maronchu?, jej podupadły dom ma odrestaurować Magistrat", "Ordynacja miejska"),
])

merge_or_add("Kędzieliński", "N.", "Kędzieliński?, Szczygliński?", "Miasto Kraśnik", "wierzyciel [?]", [
    w(41, 1712, "wzmiankowany przy dawnym długu 903 zł 8 gr", "Ordynacja miejska"),
])

merge_or_add("Morelowski", "Stanisław Antoni", "Morelowski, Stanisław Antoni Morelowski", "Ordynacja Zamoyska", "ekonom generalny, podczaszy winnicki", [
    w(41, 1712, "wzmiankowana jego dyspozycja z 16 V 1707 r. jako nieboszczyka", "Ordynacja miejska"),
    w(49, 1717, "ekonom generalny z 1706 r. przy kontrakcie Berka Moszkowicza", "Rachunki przedelekcyjne"),
])

merge_or_add("Stańczyk", "N.", "Stańczyk, Staryk?", "Miasto Kraśnik", "wierzyciel miasta", [
    w(42, 1712, "zapis na prowentach ratusznych na spłatę jego długu po 200 zł rocznie", "Ordynacja miejska"),
])

merge_or_add("Wilk", "Józef", "Józef Wilk", "Miasto Kraśnik", "młynarz", [
    w(45, 1712, "otrzymał 8 zł z regestru Matyasza Żuryńskiego", "Rejestr spłaconych długów"),
    w(46, 1712, "otrzymał 18 zł i 8 zł za dług", "Rejestr spłaconych długów"),
])

merge_or_add("Jędrzej", "N.", "Jędrzej", "Miasto Kraśnik", "mieszkaniec [?]", [
    w(45, 1712, "potrącił 1 zł za wóz z regestru Opatowskiego", "Rejestr spłaconych długów"),
])

merge_or_add("Moszkowicz", "Szmul", "Szmul Moszkowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(45, 1712, "wypłata 36 zł z regestru Jakuba Zychy?", "Rejestr spłaconych długów"),
    w(46, 1712, "otrzymał krowę wartości 34 zł z kwitka Szymona Kwiatka", "Rejestr spłaconych długów"),
])

merge_or_add("Szmulka", "N.", "Szmulka Szafarz", "Miasto Kraśnik", "szafarz żydowski", [
    w(45, 1712, "wypłata 8 zł za dług lubelski", "Rejestr spłaconych długów"),
])

merge_or_add("Matyasz", "N.", "Matyasz", "Miasto Kraśnik", "mieszkaniec / płatnik", [
    w(45, 1712, "wypłata 12 zł 10 gr na dług Abramów", "Rejestr spłaconych długów"),
])

merge_or_add("Abram", "N.", "Abram", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(45, 1712, "wielokrotne spłaty na dług Abramów (12 zł 10 gr, 14 zł, 10 zł, 13 zł 15 gr, 12 zł 12 gr)", "Rejestr spłaconych długów"),
])

merge_or_add("Tokarczyk", "N.", "Tokarczyk", "Miasto Kraśnik", "mieszkaniec", [
    w(45, 1712, "potrącił 23 zł 10 gr za krowę", "Rejestr spłaconych długów"),
])

merge_or_add("Doktor", "Wojciech", "Wojciech Doktor", "Miasto Kraśnik", "mieszkaniec", [
    w(45, 1712, "otrzymał należności za jałowicę (8 zł 6 gr, 7 zł, 5 zł)", "Rejestr spłaconych długów"),
])

merge_or_add("Klegnik", "Abram", "Abram Klegnik, Szlegnik?", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(45, 1712, "spłata na jego dług 13 zł 24 gr", "Rejestr spłaconych długów"),
])

merge_or_add("Tkaczyk", "Jędrzej", "Jędrzej Tkaczyk", "Miasto Kraśnik", "mieszkaniec", [
    w(45, 1712, "potrącone 3 zł 21 gr za siano", "Rejestr spłaconych długów"),
])

merge_or_add("Barańkowa", "N.", "Barańkowa, Brańkowa?", "Miasto Kraśnik", "wierzycielka / mieszkanka", [
    w(45, 1712, "potrącenie 6 zł na jej dług", "Rejestr spłaconych długów"),
])

merge_or_add("Ickowicz", "Abram", "Abram Ickowicz", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(46, 1712, "otrzymał 60 zł długu należącego z komisji (kwit z 16 IX)", "Rejestr spłaconych długów"),
])

merge_or_add("Leśko", "N.", "Leśko", "Miasto Kraśnik", "mieszkaniec / płatnik", [
    w(46, 1712, "oddał arendarzowi Pinkwasowi 100 zł", "Rejestr spłaconych długów"),
])

merge_or_add("Wysołek", "Andrzej", "Andrzej Wysołek", "Miasto Kraśnik", "mieszkaniec / płatnik", [
    w(46, 1712, "oddał arendarzowi Pinkwasowi 110 zł", "Rejestr spłaconych długów"),
])

merge_or_add("Zamoyski", "Tomasz Józef", "Tomasz Józef Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, starosta grodecki i płoskirowski", [
    w(47, 1717, "wystawca komisji na kalkulację i elekcję z 3 II 1717 r.", "Elekcja / Prolog ordynacki"),
])

merge_or_add("Jakub", "Żyd", "Jakub Żyd", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(48, 1717, "remanent 1 zł ze trzech regestrów", "Rachunki przedelekcyjne"),
])

merge_or_add("Józef", "Pan", "Józef", "Miasto Kraśnik / Dwór", "wierzyciel [?]", [
    w(49, 1717, "otrzymał 114 zł długu pańskiego i soli z arendy Berka", "Rachunki przedelekcyjne"),
])

merge_or_add("Głazewski", "N.", "JM Pan Głazewski", "Ordynacja Zamoyska", "pisarz generalny prowentowy", [
    w(50, 1717, "przeprowadził kombinację rachunków szafarskich za lata 1712–1715", "Rachunki przedelekcyjne"),
])

merge_or_add("Grymuza", "Jan", "Grymuza, Jan Grymuza", "Miasto Kraśnik", "szafarz", [
    w(50, 1717, "szafarz, dał regestr szeflowego od kucharzy (12 zł)", "Rachunki przedelekcyjne"),
])

merge_or_add("Zacharowski", "N.", "Zacharowski?, Zachory?", "Przedmieście Zarzecze [?]", "mieszkaniec / płatnik", [
    w(50, 1717, "rozliczony z rat na regestr (71 zł 25 gr)", "Rachunki przedelekcyjne"),
])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..50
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part2.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part2.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part2.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–2: {total_tokens}/{total_tokens} (100%).")
