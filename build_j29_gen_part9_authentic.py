#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 9 (skany #1-#225) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part8.json z wpisami ze skanów #201-#225,
tworzy gen_data_j29_part9.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part9.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part8.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {}
by_name_loose = {}
for p in gen_data:
    by_key[(p["imie"], p["nazwisko"], p["miejsce"])] = p
    by_name_loose[(p["imie"].lower(), p["nazwisko"].lower())] = p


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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1641–1734")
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


# #201–#205
merge_or_add("Jakub", "Paczek", "Paczek, Jakub Paczek", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(201, 1641, "zapisujący 4 fl. czynszu na Podlesiu oraz 50 fl. z testamentu Szymona Kwiechowicza", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Łatkowski", "Łatkowski, Szymon Łatkowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(201, 1641, "zapisujący 50 fl. (3 fl. 15 gr wyderkafu) dla szpitala", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Kuczowicz", "Kuczowicz, Andrzej Kuczowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(201, 1641, "zapisujący 100 fl. (7 fl. czynszu) i opiekun po Andrzeju Jurkiewiczu", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Kuczowicz", "Kuczowicz, Albert Kuczowicz", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(205, 1667, "zapisujący 50 fl. z żoną Katarzyną na gruncie Worsotowskim na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Fox", "Fox, Jan Fox", "Kraśnik", "mieszczanin kraśnicki", [
    w(201, 1642, "opiekun po Andrzeju Jurkiewiczu oraz zapisujący 50 fl. na domu w Rynku", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Mroczek", "Mroczek, Jan Mroczek", "Kraśnik", "mieszczanin kraśnicki", [
    w(201, 1642, "opiekun po Andrzeju Jurkiewiczu (50 fl.)", "Sumariusz zapisów"),
    w(202, 1647, "zapisujący 50 fl. po Augustynie Janowczyku", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Jurkiewicz", "Jurkiewicz, Andrzej Jurkiewicz", "Kraśnik", "nieboszczyk", [
    w(201, 1642, "były testator 50 fl. dla Bractwa Różańcowego", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Kowski", "Kowski, Jan Kowski", "Sulów / Kraśnik", "mieszczanin", [
    w(201, 1642, "zapisujący 50 fl. z żoną Dorotą", "Sumariusz zapisów"),
])
merge_or_add("Gabriel", "Butta", "Butta, Gabriel Butta", "Kraśnik", "nieboszczyk", [
    w(201, 1642, "były dłużnik 50 fl. dla Bractwa", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Pistoris", "Pistoris, Jakub Pistoris", "Kraśnik", "ks.", [
    w(201, 1642, "kwitujący Marcina Suśca z 50 grzywien", "Sumariusz zapisów"),
])
merge_or_add("Herkulan", "Wybranowski", "Wybranowski, Herkulan Wybranowski, Andrzej Herkulan Wybranowski", "Kraśnik", "ks.", [
    w(201, 1646, "kwitujący Marcina Suśca i Alberta Giżyka", "Sumariusz zapisów"),
    w(202, 1647, "kwitujący Alberta Janaszkiewicza z 200 fl.", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Susiec", "Susiec, Marcin Susiec", "Kraśnik", "przedmieszczanin", [
    w(201, 1642, "skwitowany z 50 grzywien testamentu Barbary Młynarki", "Sumariusz zapisów"),
])
merge_or_add("Bartłomiej", "Kwiechowicz", "Kwiechowicz, Bartłomiej Kwiechowicz", "Kraśnik", "ks.", [
    w(201, 1646, "kwitujący Alberta Giżyka ze 100 i 200 fl.", "Sumariusz zapisów"),
    w(202, 1647, "przekazujący 100 fl. z legatu ks. Sebastiana Wilkoławskiego", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Giżyk", "Giżyk, Albert Giżyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(201, 1646, "skwitowany ze 100 i 200 fl.", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Janaszkiewicz", "Janaszkiewicz, Albert Janaszkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(202, 1647, "skwitowany z 200 fl. testamentu Doroty Skroczkowej", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Szafranek", "Szafranek, Albert Szafranek, Albert Szafrankowicz", "Kraśnik", "wójt kraśnicki", [
    w(202, 1647, "zapisujący 200 fl., 50 fl. i 100 fl. (skwitowany z 50 fl.)", "Sumariusz zapisów"),
    w(204, 1657, "sprzedający plac Nogajewski przy ul. Lubelskiej", "Sumariusz zapisów"),
    w(205, 1658, "wójt zapisujący 200 fl. (14 fl. czynszu) na roli Stalmachowskiej", "Sumariusz zapisów"),
])
merge_or_add("Kasper", "Bronowski", "Bronowski, Kasper Bronowski", "Kraśnik", "malarz", [
    w(202, 1647, "zapisujący 50 fl. po Stanisławie Betzyckim", "Sumariusz zapisów"),
])
merge_or_add("Marianna", "Stachanka", "Stachanka, Marianna Stachanka", "Kraśnik", "mieszczka kraśnicka", [
    w(202, 1647, "współzapisująca 50 fl. po Stanisławie Betzyckim", "Sumariusz zapisów"),
    w(205, 1659, "skwitowana z 50 fl. legatu Stanisława Stachika", "Sumariusz zapisów"),
])
merge_or_add("Sebastian", "Wilkoławski", "Wilkoławski, Sebastian Wilkoławski", "Wilkołaz / Kraśnik", "ks.", [
    w(202, 1647, "fundator legatu 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Kępa", "Kępa, Albert Kępa", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(202, 1647, "zapisujący 100 fl. (7 fl. czynszu) za Bramą Krakowską i na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Regina", "Bocianka", "Bocianka, Regina Bocianka", "Kraśnik / Podlesie", "żona Alberta Kępy", [
    w(202, 1647, "współzapisująca 100 fl. za Bramą Krakowską i na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Betzycki", "Betzycki, Stanisław Betzycki", "Kraśnik", "nieboszczyk", [
    w(202, 1647, "testator 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Kowal", "Kowal, Jakub Kowal, Ferrifaber", "Kraśnik", "kowal kraśnicki", [
    w(202, 1647, "zapisujący 50 fl. z żoną Marianną", "Sumariusz zapisów"),
    w(203, 1647, "zapisujący 50 fl. (3 fl. 15 gr czynszu) z żoną Marianną Pawłówną", "Sumariusz zapisów"),
])
merge_or_add("Marianna", "Pawłówna", "Pawłówna, Marianna Pawłówna", "Kraśnik", "żona Jakuba Kowala", [
    w(203, 1647, "współzapisująca 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Tomasz", "Kwaśniewic", "Kwaśniewic, Tomasz Kwaśniewic [? / Kwasniewic]", "Kraśnik / Zarzecze", "donator", [
    w(203, 1654, "darujący 30 fl. na Zarzeczu konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Młotnicki", "Młotnicki, Albert Młotnicki", "Kraśnik", "testator", [
    w(203, 1654, "legujący 400 fl. u Borkowskich konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Wawrzyniec", "Ząbek", "Ząbek, Wawrzyniec Ząbek", "Kraśnik", "donator", [
    w(203, 1656, "darujący domek przy ul. Wąskiej ku Bramie Krakowskiej", "Sumariusz zapisów"),
])
merge_or_add("Tomasz", "Kwiechowicz", "Kwiechowicz, Tomasz Kwiechowicz", "Kraśnik", "ks. zakrystian, prepozyt szpitala", [
    w(203, 1657, "sprzedający dom Mroczkowski w Rynku Maciejowi Tarsze za 150 fl.", "Sumariusz zapisów"),
    w(204, 1657, "sprzedający dom po Wawrzyńcu Rządkowskim za 50 fl.", "Sumariusz zapisów"),
    w(205, 1659, "kwitujący Jana Piaseckiego i Mariannę Stachankę z 50 fl.", "Sumariusz zapisów"),
    w(206, 1659, "prepozyt szpitala sprzedający dom Sankowy za 34 fl.", "Sumariusz zapisów"),
    w(207, 1660, "sprzedający plac Betzyckiego Marcinowi Litańskiemu i kwitujący Andrzeja Miecznika", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Tarsha", "Tarsha, Maciej Tarsha", "Kraśnik", "nabywca domu w Rynku", [
    w(203, 1657, "nabywca domu Mroczkowskiego w Rynku za 150 fl.", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Kulanka", "Kulanka, Katarzyna Kulanka", "Kraśnik", "żona Macieja Tarshy", [
    w(203, 1657, "współnabywczyni domu Mroczkowskiego w Rynku", "Sumariusz zapisów"),
])
merge_or_add("Barbara", "Piotrowska", "Piotrowska, Barbara Piotrowska", "Kraśnik", "wierzycielka", [
    w(203, 1657, "strona cesji 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Budric", "Budric, Marcin Budric", "Kraśnik / Zarzecze", "mieszczanin kraśnicki", [
    w(204, 1657, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na Zarzeczu", "Sumariusz zapisów"),
])
merge_or_add("Regina", "Rylska", "Rylska, Regina Rylska", "Kraśnik", "nieboszczka, testatorka", [
    w(204, 1657, "testatorka 50 fl. konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Stefan", "Kwaśniewic", "Kwaśniewic, Stefan Kwaśniewic", "Kraśnik", "ks.", [
    w(204, 1657, "sprzedający dom po Wawrzyńcu Rządkowskim za 50 fl.", "Sumariusz zapisów"),
    w(205, 1657, "kwitujący Pawła Konedorowicza z 26 fl.", "Sumariusz zapisów"),
])
merge_or_add("Wawrzyniec", "Rządkowski", "Rządkowski, Wawrzyniec Rządkowski", "Kraśnik", "nieboszczyk", [
    w(204, 1657, "poprzedni właściciel domu sprzedanego Kusatkiewiczowej", "Sumariusz zapisów"),
])
merge_or_add("N.", "Kusatkiewiczowa", "Kusatkiewiczowa", "Kraśnik", "nabywczyni domu", [
    w(204, 1657, "kupująca dom po Wawrzyńcu Rządkowskim za 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Grzegorz", "Tucholowicz", "Tucholowicz, Grzegorz Tucholowicz", "Kraśnik", "ks. przeor", [
    w(204, 1657, "sprzedający plac Nogajewski Bartłomiejowi Grudniowi", "Sumariusz zapisów"),
    w(207, 1664, "przeor kwitujący Szymona Paczka i sprzedający grunt Kuczyński", "Sumariusz zapisów"),
])
merge_or_add("Bartłomiej", "Grudzień", "Grudzień, Bartłomiej Grudzień", "Kraśnik", "nabywca placu", [
    w(204, 1657, "kupujący plac Nogajewski przy ul. Lubelskiej", "Sumariusz zapisów"),
])
merge_or_add("Dorota", "Skarżyna", "Skarżyna, Dorota Skarżyna", "Kraśnik", "żona Bartłomieja Grudnia", [
    w(204, 1657, "współnabywczyni placu Nogajewskiego", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Paczek", "Paczek, Szymon Paczek", "Kraśnik", "mieszczanin kraśnicki", [
    w(205, 1657, "zapisujący 30 fl. z legatu matki Zofii Paczkowej", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Paczkowa", "Paczkowa, Zofia Paczkowa", "Kraśnik", "nieboszczka, matka Szymona", [
    w(205, 1657, "legująca 30 fl. i 26 fl. konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Ostrowski", "Ostrowski, Marcin Ostrowski", "Kraśnik", "ks.", [
    w(205, 1657, "kwitujący Pawła Konedorowicza i Elżbietę Rylską", "Sumariusz zapisów"),
])
merge_or_add("Paweł", "Konedorowicz", "Konedorowicz, Paweł Konedorowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(205, 1657, "skwitowany z 26 fl. legatu Zofii Paczkowej", "Sumariusz zapisów"),
])
merge_or_add("Elżbieta", "Rylska", "Rylska, Elżbieta Rylska", "Kraśnik", "mieszczka kraśnicka", [
    w(205, 1657, "skwitowana z 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Elżbieta", "Kotuka", "Kotuka, Elżbieta Kotuka", "Kraśnik", "wierzycielka", [
    w(205, 1658, "współstrona zapisu 200 fl. na roli Stalmachowskiej", "Sumariusz zapisów"),
])
merge_or_add("Łukasz", "Szczygieł", "Szczygieł, Łukasz Szczygieł", "Kraśnik", "nieboszczyk", [
    w(205, 1658, "były dłużnik 50 fl. na ogrodzie Pogorzelowskim", "Sumariusz zapisów"),
])
merge_or_add("Benedykt", "Nowacki", "Nowacki, Benedykt Nowacki", "Kraśnik", "nabywca ogrodu", [
    w(205, 1658, "odbiorca cesji ogrodu Pogorzelowskiego (50 fl.)", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Łomięga", "Łomięga, Maciej Łomięga [? / Komięga]", "Kraśnik", "ławnik kraśnicki", [
    w(205, 1658, "zapisujący 25 fl. dla szpitala z żoną Krystyną", "Sumariusz zapisów"),
    w(206, 1659, "ławnik przy sprzedaży domu Sankowego za 34 fl.", "Sumariusz zapisów"),
    w(208, 1666, "donator dla konwentu z żoną Krystyną", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Piasecki", "Piasecki, Jan Piasecki", "Kraśnik", "mieszczanin kraśnicki", [
    w(205, 1659, "skwitowany z 50 fl. legatu Stanisława Stachika", "Sumariusz zapisów"),
    w(206, 1659, "zapisujący 50 fl. (3 fl. 15 gr czynszu) dla szpitala", "Sumariusz zapisów"),
])

# #206–#210
merge_or_add("Marcin", "Kurcz", "Kurcz, Marcin Kurcz", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(206, 1659, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Ewa", "Bujwałówna", "Bujwałówna, Ewa Bujwałówna", "Kraśnik / Podlesie", "żona Marcina Kurcza", [
    w(206, 1659, "współzapisująca 50 fl. na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Cichoń", "Cichoń, Stanisław Cichoń", "Kraśnik", "nabywca domu", [
    w(206, 1659, "nabywca domu Sankowego przy ul. Lubelskiej za 34 fl.", "Sumariusz zapisów"),
])
merge_or_add("Elżbieta", "Pełka", "Pełka, Elżbieta Pełka", "Kraśnik", "żona Stanisława Cichonia", [
    w(206, 1659, "współnabywczyni domu Sankowego za 34 fl.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Nawrocki", "Nawrocki, Stanisław Nawrocki", "Kraśnik", "płatnik szpitalny", [
    w(206, 1659, "skwitowany z 34 fl. dla szpitala", "Sumariusz zapisów"),
])
merge_or_add("Paweł", "Tudorek", "Tudorek, Paweł Tudorek", "Kraśnik", "mieszczanin kraśnicki", [
    w(206, 1659, "zapisujący 20 grzywien (2 fl. czynszu) na kwaterze roli", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Litański", "Litański, Marcin Litański", "Kraśnik", "nabywca placu", [
    w(207, 1660, "nabywca placu Betzyckiego za 50 fl. (3 fl. 15 gr czynszu)", "Sumariusz zapisów"),
])
merge_or_add("Regina", "Kistwałówna", "Kistwałówna, Regina Kistwałówna", "Kraśnik", "żona Marcina Litańskiego", [
    w(207, 1660, "współnabywczyni placu Betzyckiego", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Miecznik", "Miecznik, Andrzej Miecznik, Gladiator", "Kraśnik", "miecznik kraśnicki", [
    w(207, 1662, "skwitowany z 50 fl. przez ks. Tomasza Kwiechowicza", "Sumariusz zapisów"),
])
merge_or_add("Grzegorz", "Onufrykiewicz", "Onufrykiewicz, Grzegorz Onufrykiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(207, 1662, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na ul. Kościelnej", "Sumariusz zapisów"),
])
merge_or_add("Ubald", "Szczepankowicz", "Szczepankowicz, Ubald Szczepankowicz", "Kraśnik", "starszy bractwa", [
    w(207, 1664, "kwitujący Szymona Paczka ze 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Jackowski", "Jackowski, Jan Jackowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(207, 1664, "zapisujący 100 fl. i kupujący grunt Kuczyński za 150 fl.", "Sumariusz zapisów"),
    w(208, 1665, "zapisujący 10 fl. 15 gr czynszu na gruncie Kuczyńskim", "Sumariusz zapisów"),
])
merge_or_add("Michał", "Dubiło", "Dubiło, Michał Dubiło", "Kraśnik", "mieszczanin kraśnicki", [
    w(207, 1665, "zapisujący 100 fl. (7 fl. czynszu) konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Ludwik", "Jastrzębski", "Jastrzębski, Ludwik Jastrzębski", "Kraśnik", "ks. prepozyt", [
    w(207, 1665, "sprzedający grunt Kuczyński Janowi Jackowskiemu za 150 fl.", "Sumariusz zapisów"),
])
merge_or_add("Herkulan", "Kozubski", "Kozubski, Herkulan Kozubski", "Kraśnik", "ks. przeor", [
    w(207, 1665, "sprzedający grunt Kuczyński za 150 fl.", "Sumariusz zapisów"),
    w(208, 1669, "sprzedający dom po Macieju Łomiędze za 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Koziołek", "Koziołek, Albert Koziołek", "Kraśnik", "mieszczanin kraśnicki", [
    w(208, 1665, "rezygnujący z ćwierci roli Łudziszowskiej konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Ubald", "Janaszkiewicz", "Janaszkiewicz, Ubald Janaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(208, 1667, "wójt kwitujący Alberta Szafrankowicza z 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Zieliński", "Zieliński, Maciej Zieliński", "Kraśnik", "mieszczanin kraśnicki", [
    w(208, 1667, "zapisujący 200 fl. (14 fl. czynszu) na niwie Płaksińskiej", "Sumariusz zapisów"),
])
merge_or_add("Piotr", "Dzierżek", "Dzierżek, Piotr Dzierżek", "Kraśnik", "mieszczanin kraśnicki", [
    w(208, 1667, "sprzedający niwę Płaksińską Maciejowi Zielińskiemu", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Naramowski", "Naramowski, Jan Naramowski", "Kraśnik", "ks. prepozyt", [
    w(208, 1669, "sprzedający dom po Macieju Łomiędze za 100 fl.", "Sumariusz zapisów"),
    w(209, 1671, "prepozyt przy zapisie 100 fl. Leyby Miskowicza", "Sumariusz zapisów"),
])
merge_or_add("Tomasz", "Paszkowicz", "Paszkowicz, Tomasz Paszkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(208, 1669, "kupujący dom po Macieju Łomiędze za 100 fl.", "Sumariusz zapisów"),
    w(209, 1679, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na niwie Wołosławskiej", "Sumariusz zapisów"),
])
merge_or_add("Grzegorz", "Fox", "Fox, Grzegorz Fox", "Kraśnik", "mieszczanin kraśnicki", [
    w(208, 1671, "zapisujący 165 fl. 9 gr dla Bractwa Różańcowego", "Sumariusz zapisów"),
])
merge_or_add("Tomasz Augustyn", "Domaradzki", "Domaradzki, Tomasz Augustyn Domaradzki", "Kraśnik", "ks. przeor różańcowy", [
    w(209, 1671, "przeor kwitujący Ewę Starzyńską i Leybę Miskowicza, sprzedający ćwierć na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Ewa", "Starzyńska", "Starzyńska, Ewa Starzyńska", "Kraśnik", "wdowa po Janie Starzyńskim", [
    w(209, 1671, "skwitowana z czynszu przez ks. Domaradzkiego", "Sumariusz zapisów"),
])
merge_or_add("Leyba", "Miskowicz", "Miskowicz, Leyba Miskowicz", "Kraśnik", "niewierny", [
    w(209, 1671, "zapisujący 100 fl. i 50 fl. na browarze i ogrodzie za murami", "Sumariusz zapisów"),
])
merge_or_add("Marek", "Haja", "Haja, Marek Haja", "Kraśnik", "niewierny", [
    w(209, 1678, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na domu od Marianny Jakubowiczowej", "Sumariusz zapisów"),
])
merge_or_add("Monika", "Onopkiewiczowa", "Onopkiewiczowa, Monika Onopkiewiczowa", "Kraśnik / Podlesie", "wdowa", [
    w(209, 1679, "kupująca ćwierć Borkowiczowską na Podlesiu za 140 fl.", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Rypowski", "Rypowski, Szymon Rypowski", "Kraśnik", "ks.", [
    w(209, 1687, "kwitujący Macieja Zyska z 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Aleksander Michał", "Galiński", "Galiński, Aleksander Michał Galiński, Aleksander Galiński", "Kraśnik", "ks. prepozyt", [
    w(209, 1687, "zlecający kwitację Macieja Zyska", "Sumariusz zapisów"),
    w(211, 1702, "prepozyt przy zapisie grodzkim Synagogi na 1000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Zysko", "Zysko, Maciej Zysko", "Kraśnik", "mieszczanin kraśnicki", [
    w(209, 1687, "skwitowany z 50 fl. po Albercie Kępie", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Kaczorowski", "Kaczorowski, Stanisław Kaczorowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(210, 1687, "zapisujący 50 fl. (3 fl. 15 gr czynszu) z żoną Marianną Łomiężanką", "Sumariusz zapisów"),
])
merge_or_add("Marianna", "Łomiężanka", "Łomiężanka, Marianna Łomiężanka", "Kraśnik", "żona Stanisława Kaczorowskiego", [
    w(210, 1687, "współzapisująca 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Malachiasz", "Tuchowski", "Tuchowski, Malachiasz Tuchowski", "Kraśnik", "ks.", [
    w(210, 1695, "przenoszący zapis 200 fl. na dom Baltazara Szafrankowicza", "Sumariusz zapisów"),
])
merge_or_add("Baltazar", "Szafrankowicz", "Szafrankowicz, Baltazar Szafrankowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(210, 1695, "zapisujący 14 fl. czynszu od 200 fl. na domu własnym", "Sumariusz zapisów"),
])
merge_or_add("Instytucja", "Starsi Synagogi Kraśnickiej", "Starsi Synagogi Kraśnickiej", "Kraśnik", "reprezentacja gminy żydowskiej", [
    w(210, 1695, "zapisujący 400 fl. (28 fl. czynszu) na bóżnicy z legatu Stanisława Betzyckiego", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Solecki", "Solecki, Stanisław Solecki", "Kraśnik", "mieszczanin kraśnicki", [
    w(210, 1700, "sprzedający z bratem Szymonem grunt w Rynku Pinkwasowi za 280 fl.", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Solecki", "Solecki, Szymon Solecki", "Kraśnik", "mieszczanin kraśnicki", [
    w(210, 1700, "współsprzedający grunt w Rynku Pinkwasowi za 280 fl.", "Sumariusz zapisów"),
])
merge_or_add("Pinkwas", "N. (nabywca z 1700 r.)", "Pinkwas", "Kraśnik", "niewierny, nabywca gruntu", [
    w(210, 1700, "nabywca gruntu w Rynku od Soleckich za 280 fl.", "Sumariusz zapisów"),
])
merge_or_add("N.", "Arabinda", "Arabinda", "Kraśnik", "ks. prepozyt", [
    w(210, 1709, "prepozyt przy zapisie 200 fl. Kemii Eliaszowica", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Sadowski", "Sadowski, Maciej Sadowski", "Kraśnik", "ks.", [
    w(210, 1709, "występujący przy zapisie 200 fl. Kemii Eliaszowica", "Sumariusz zapisów"),
])
merge_or_add("Kemia", "Eliaszowicz", "Eliaszowicz, Kemia Eliaszowicz", "Kraśnik", "niewierny", [
    w(210, 1709, "dłużnik 200 fl. (14 fl. czynszu) za duszę ks. Marcina Nieborskiego", "Sumariusz zapisów"),
])
merge_or_add("Hadaszka", "Ickielówna", "Ickielówna, Hadaszka Ickielówna", "Kraśnik", "niewierna, żona Kemii", [
    w(210, 1709, "współdłużniczka na 200 fl.", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Nieborski", "Nieborski, Marcin Nieborski", "Kraśnik", "ks., zabity", [
    w(210, 1709, "wspomniany jako okrutnie zabity (fundacja za jego duszę)", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Kozak", "Kozak, Jakub Kozak", "Kraśnik", "mieszczanin kraśnicki", [
    w(210, 1717, "zapisujący 90 fl. od Berka Moszkowica Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Berek", "Moszkowic", "Moszkowic, Berek Moszkowic", "Kraśnik", "niewierny", [
    w(210, 1717, "dłużnik 90 fl. w zapisie Jakuba Kozaka", "Sumariusz zapisów"),
])

# #211–#215
merge_or_add("Mikołaj", "Młynarczyk", "Młynarczyk, Mikołaj Młynarczyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(211, 1719, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na ogrodzie Nowacki", "Sumariusz zapisów"),
])
merge_or_add("Stanisław Józef", "Niemowski", "Niemowski, Stanisław Józef Niemowski", "Kraśnik", "ks. prepozyt", [
    w(211, 1723, "redukujący dług Borucha Ickowica ze 100 do 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Boruch", "Ickowicz", "Ickowicz, Boruch Ickowicz", "Kraśnik", "niewierny", [
    w(211, 1723, "zapisujący 50 fl. (3 fl. 15 gr czynszu) na domu własnym", "Sumariusz zapisów"),
])
merge_or_add("Halka", "Ferensówna", "Ferensówna, Halka Ferensówna", "Kraśnik", "żona Borucha Ickowica", [
    w(211, 1723, "współzapisująca 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Rzepecki", "Rzepecki, Stanisław Rzepecki", "Lublin / Kraśnik", "wojski lubelski", [
    w(211, 1702, "odbiorca zapisu 1000 fl. od Starszych Synagogi Kraśnickiej", "Sumariusz zapisów"),
])
merge_or_add("Wigdor", "Markowicz", "Markowicz, Wigdor Markowicz", "Kraśnik", "niewierny, starszy synagogi", [
    w(211, 1714, "starszy synagogi przy zapisach grodzkich na 1000 i 3000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Icek", "Moszkowicz", "Moszkowicz, Icek Moszkowicz", "Kraśnik", "niewierny, starszy synagogi", [
    w(211, 1714, "starszy synagogi przy zapisach grodzkich na 1000 i 3000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Dawidowicz, Pinkwas Dawidowicz", "Kraśnik", "niewierny, starszy synagogi", [
    w(211, 1714, "starszy synagogi przy zapisie grodzkim na 3000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Hersz", "Litmanowicz", "Litmanowicz, Hersz Litmanowicz", "Kraśnik", "niewierny, starszy synagogi", [
    w(211, 1714, "starszy synagogi przy zapisie grodzkim na 3000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Marek", "Eliaszowicz", "Eliaszowicz, Marek Eliaszowicz", "Kraśnik", "niewierny, starszy synagogi", [
    w(211, 1714, "starszy synagogi przy zapisie grodzkim na 3000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Zaborski", "Zaborski, Andrzej Zaborski", "Kraśnik", "ks. przeor", [
    w(211, 1710, "przeor przy zapisie grodzkim Synagogi na 1000 fl.", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Sikuta", "Sikuta, Andrzej Sikuta", "Stróża / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający w inkwizycji ożenek w Rzeczycy przed 18 laty", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Maciej", "Zwolak", "Zwolak, Maciej Zwolak", "Stróża / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający w inkwizycji zamieszkanie w Rzeczycy od 36 lat", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Konwentowi Kraśnickiemu", "Wyrok o poddanych"),
])
merge_or_add("Jakub", "Trela", "Trela, Jakub Trela", "Kraśnik / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający przejście z matką z Kraśnika do Rzeczycy", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Konwentowi Kraśnickiemu", "Wyrok o poddanych"),
])
merge_or_add("Jakub", "Maziarzczyk", "Maziarzczyk, Jakub Maziarzczyk", "Kraśnik / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający ożenek w Rzeczycy z wdową Agnieszką Zagrodniczką", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Konwentowi Kraśnickiemu", "Wyrok o poddanych"),
])
merge_or_add("Agnieszka", "Zagrodniczka", "Zagrodniczka, Agnieszka Zagrodniczka", "Rzeczyca", "wdowa", [
    w(212, 1729, "żona Jakuba Maziarzczyka", "Inkwizycja poddanych"),
])
merge_or_add("Jakub", "Wójtowicz", "Wójtowicz, Jakub Wójtowicz", "Kraśnik / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający ożenek w Rzeczycy przed 20 laty", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Paweł", "Zięba", "Zięba, Paweł Zięba", "Janów / Rzeczyca", "pracowity, kowal", [
    w(212, 1729, "kowal z Janowa zamieszkały od 20 lat w Rzeczycy (płacący 15 zł)", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Albert", "Antoniak", "Antoniak, Albert Antoniak", "Budzyń / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający ożenek w Rzeczycy", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Albert", "Pyzyk", "Pyzyk, Albert Pyzyk", "Kraśnik / Rzeczyca", "pracowity", [
    w(212, 1729, "zeznający w inkwizycji poddanych", "Inkwizycja poddanych"),
    w(213, 1729, "zeznający ożenek w Rzeczycy", "Inkwizycja poddanych"),
])
merge_or_add("Mikołaj", "Koza", "Koza, Mikołaj Koza", "Wilkołaz / Rzeczyca", "pracowity", [
    w(213, 1729, "zeznający ożenek w Rzeczycy przed 16 laty", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Marcin", "Marcewicz", "Marcewicz, Marcin Marcewicz", "Lwów / Rzeczyca", "pracowity", [
    w(213, 1729, "ze Lwowa, żonaty z wdową pod Rzeczycą przy szpitalu", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Konwentowi Kraśnickiemu", "Wyrok o poddanych"),
])
merge_or_add("Andrzej Michał", "Cichowski", "Cichowski, Andrzej Michał Cichowski", "Krasnystaw / Kraśnik", "podstoli podolski, sędzia grodzki krasnostawski", [
    w(213, 1729, "komisarz sądowy odraczający sprawę czynszów", "Kondescencja"),
    w(222, 1729, "sędzia grodzki podpisujący wyrok kondescencyjny", "Wyrok kondescencyjny"),
])
merge_or_add("Michał", "Trzciński", "Trzciński, Michał Trzciński", "Lublin / Kraśnik", "stolnik parnawski, sędzia grodzki lubelski", [
    w(213, 1729, "komisarz sądowy w kondescencji 1729 r.", "Kondescencja"),
    w(223, 1729, "sędzia grodzki lubelski podpisujący wyrok", "Wyrok kondescencyjny"),
])
merge_or_add("Andrzej", "Korzman", "Korzman, Andrzej Korzman", "Krasnystaw / Kraśnik", "pisarz grodzki krasnostawski", [
    w(213, 1729, "pisarz grodzki w kondescencji 1729 r.", "Kondescencja"),
    w(223, 1729, "pisarz grodzki podpisujący wyrok", "Wyrok kondescencyjny"),
])
merge_or_add("Ayzyk", "Moszkowic", "Moszkowic, Ayzyk Moszkowic", "Kraśnik", "niewierny, właściciel domu", [
    w(213, 1729, "właściciel domu, w którym wznowiono sąd kondescencyjny", "Kondescencja"),
])
merge_or_add("Grzegorz Michał", "Wronowski", "Wronowski, Grzegorz Michał Wronowski", "Kraśnik", "stolnik wyszogrodzki, komisarz", [
    w(213, 1729, "komisarz obecny przy wznowieniu sądu", "Kondescencja"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik", "ekonom ordynacji", [
    w(213, 1729, "ekonom obecny przy wznowieniu sądu", "Kondescencja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz kraśnicki", [
    w(213, 1729, "obecny przy wznowieniu sądu", "Kondescencja"),
    w(225, 1734, "pisarz przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Jakub", "Napierak", "Napierak, Jakub Napierak", "Kraśnik", "woźny generalny", [
    w(214, 1729, "woźny generalny przy wznowieniu sądu", "Kondescencja"),
])
merge_or_add("Szymon", "Zawacki", "Zawacki, Szymon Zawacki", "Kraśnik", "ks. prepozyt kraśnicki", [
    w(214, 1729, "prepozyt reprezentujący Konwent Kraśnicki", "Kondescencja"),
    w(218, 1729, "odbiorca spłaty 90 fl. od Piotrowczyka", "Wyrok o zapisy"),
    w(222, 1729, "prepozyt w zakończeniu wyroku kondescencyjnego", "Wyrok kondescencyjny"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "prokonsul, burmistrz", [
    w(214, 1729, "prokonsul reprezentujący miasto Kraśnik", "Kondescencja"),
    w(225, 1734, "burmistrz przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Albert", "Frankiewicz", "Frankiewicz, Albert Frankiewicz", "Kraśnik", "wójt kraśnicki", [
    w(214, 1729, "wójt reprezentujący miasto Kraśnik", "Kondescencja"),
])
merge_or_add("N.", "Jeziorowski", "Jeziorowski [? / Jeziorański], N. Jeziorowski [? / Jeziorański]", "Kraśnik", "administrator klucza kraśnickiego", [
    w(214, 1729, "administrator reprezentujący Ordynację Zamoyską", "Kondescencja"),
])
merge_or_add("Bartłomiej", "Moskalik", "Moskalik, Bartłomiej Moskalik", "Kraśnik / Góry", "pracowity", [
    w(214, 1729, "zeznający przejście ojca z Gór Kraśnickich do Wilkołaza", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Ordynacji Zamoyskiej", "Wyrok o poddanych"),
])
merge_or_add("Jan", "Moskalik", "Moskalik, Jan Moskalik", "Kraśnik / Wilkołaz", "ojciec Bartłomieja", [
    w(214, 1729, "ojciec Bartłomieja zamieszkały na Górach i w Wilkołazie", "Inkwizycja poddanych"),
])
merge_or_add("N.", "Glinkowa", "Glinkowa", "Kraśnik / Góry", "wdowa na Górach", [
    w(214, 1729, "pierwsza żona Jana Moskalika na Górach", "Inkwizycja poddanych"),
])
merge_or_add("Mikołaj", "Maik", "Maik, Mikołaj Maik", "Rzeczyca / Kraśnik", "pracowity", [
    w(214, 1729, "zeznający pochodzenie z Rzeczycy konwentowej", "Inkwizycja poddanych"),
    w(215, 1729, "przysądzony Konwentowi Kraśnickiemu", "Wyrok o poddanych"),
])
merge_or_add("Jan", "Pyzyk", "Pyzyk, Jan Pyzyk", "Kraśnik / Rzeczyca", "pracowity", [
    w(215, 1729, "brat Wawrzyńca, zamieszkały w winiarni w Rzeczycy i przysądzony Ordynacji", "Wyrok o poddanych"),
])
merge_or_add("Wawrzyniec", "Pyzyk", "Pyzyk, Wawrzyniec Pyzyk", "Kraśnik / Rzeczyca", "pracowity", [
    w(215, 1729, "brat Jana, zamieszkały w winiarni w Rzeczycy i przysądzony Ordynacji", "Wyrok o poddanych"),
])

# #216–#220
merge_or_add("Jan", "z Tęczyna", "z Tęczyna, Jan z Tęczyna [? / z Morzyna]", "Kraśnik", "fundator konwentu 1468", [
    w(216, 1468, "wystawca przywileju erekcyjnego z 1468 r.", "Wyrok o grunty"),
])
merge_or_add("Jakub", "Łagana", "Łagana, Jakub Łagana", "Kraśnik", "mąż Agnieszki Zadrzykówny", [
    w(216, 1729, "strona sporu o łąkę Zadrzykowską", "Wyrok o grunty"),
    w(217, 1729, "współodbiorca łąki Zadrzykowskiej", "Wyrok o grunty"),
])
merge_or_add("Agnieszka", "Zadrzykówna", "Zadrzykówna, Agnieszka Zadrzykówna", "Kraśnik", "żona Jakuba Łagany", [
    w(217, 1729, "dziedziczka łąki Zadrzykowskiej wyrokiem sądu", "Wyrok o grunty"),
])
merge_or_add("Grzegorz", "Piotrowski", "Piotrowski, Grzegorz Piotrowski", "Kraśnik", "ks. były przeor", [
    w(217, 1729, "były przeor przy domku ubogich pod Bramą Sandomierską", "Wyrok o grunty"),
])
merge_or_add("N.", "Więczorek", "Więczorek", "Kraśnik", "mieszczanin kraśnicki", [
    w(217, 1729, "odkupujący dom od Bractwa za 20 fl.", "Wyrok o grunty"),
    w(218, 1729, "wzmiankowany przy rozliczeniu domków", "Wyrok o zapisy"),
    w(220, 1729, "zwolniony z czynszu po spłacie", "Rozliczenie legatów"),
])
merge_or_add("Michał", "Piotrowczyk", "Piotrowczyk, Michał Piotrowczyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(218, 1709, "wystawca zapisu 90 fl. na ogrodzie", "Wyrok o zapisy"),
])
merge_or_add("N.", "Miernicki", "Miernicki", "Kraśnik", "komisarz z 1709 r.", [
    w(218, 1709, "komisarz zatwierdzający zapis Piotrowczyka", "Wyrok o zapisy"),
])
merge_or_add("Wawrzyniec", "Michorek", "Michorek, Wawrzyniec Michorek [? / Cichocki]", "Kraśnik", "mieszczanin kraśnicki", [
    w(218, 1647, "wystawca zapisu 200 fl. z 1647 r.", "Wyrok o zapisy"),
])
merge_or_add("Andrzej", "Betzycki", "Betzycki, Andrzej Betzycki", "Kraśnik", "mieszczanin kraśnicki", [
    w(218, 1644, "zapisujący 50 fl. szpitalowi", "Wyrok o zapisy"),
])
merge_or_add("N.", "Cząstkowiczowa", "Cząstkowiczowa", "Kraśnik", "wdowa", [
    w(218, 1649, "zapisująca 50 fl. z legatu Reginy z Miedzeszyna", "Wyrok o zapisy"),
])
merge_or_add("Regina", "z Miedzeszyna", "z Miedzeszyna, Regina z Miedzeszyna", "Miedzeszyn / Kraśnik", "testatorka", [
    w(218, 1649, "legująca 50 fl. konwentowi", "Wyrok o zapisy"),
])
merge_or_add("Albert", "Kozda", "Kozda, Albert Kozda", "Kraśnik", "mieszczanin kraśnicki", [
    w(219, 1729, "zapisujący 100 fl. konwentowi", "Bilans wyderkafów"),
])
merge_or_add("Marianna", "Sorurkiewiczowa", "Sorurkiewiczowa, Marianna Sorurkiewiczowa", "Kraśnik", "1. voto Kasprowa, 2. voto Sorurkiewiczowa", [
    w(219, 1729, "wzmiankowana przy rozliczeniu zapisów", "Bilans wyderkafów"),
])
merge_or_add("N.", "Dubay", "Dubay", "Kraśnik", "testator z 1636 r.", [
    w(219, 1636, "testator z 25 III 1636 r.", "Bilans wyderkafów"),
])
merge_or_add("Bracia", "Wardęgowie", "Wardęgowie", "Kraśnik", "mieszczanie kraśniccy", [
    w(219, 1682, "strona dekretów miejskich z 1682 i 1683 r. na 50 fl.", "Bilans wyderkafów"),
])
merge_or_add("N.", "Sienicki", "Sienicki", "Kraśnik", "szlachetny", [
    w(220, 1729, "fundator legatu 50 fl. dla szpitala", "Rozliczenie legatów"),
])
merge_or_add("N.", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(220, 1729, "zwolniony z czynszu po spłacie", "Rozliczenie legatów"),
])

# #221–#225
merge_or_add("Andrzej", "z Tęczyna", "z Tęczyna, Andrzej z Tęczyna", "Kraśnik", "dawny dziedzic", [
    w(222, 1729, "dawny wystawca przywileju na cło mostowe", "Wyrok kondescencyjny"),
])
merge_or_add("Kazimierzowa", "Solecka", "Solecka, Kazimierzowa Solecka", "Kraśnik", "sławetna, wdowa, sprzedająca", [
    w(224, 1734, "sprzedająca chałupę z ogrodem przy Bramie Lubelskiej Mikołajowi Przepadowi za 80 zł", "Rezygnacja chałupy"),
    w(225, 1734, "kwitująca 80 zł i dopuszczająca intromisji", "Dokończenie intromisji"),
])
merge_or_add("Mikołaj", "Przepad", "Przepad, Mikołaj Przepad", "Kraśnik", "pracowity, nabywca", [
    w(224, 1734, "nabywca chałupy z ogrodem przy Bramie Lubelskiej za 80 zł", "Rezygnacja chałupy"),
])
merge_or_add("Marianna", "Młynarczykówna", "Młynarczykówna, Marianna Młynarczykówna", "Kraśnik", "żona Mikołaja Przepada", [
    w(224, 1734, "współnabywczyni chałupy z ogrodem za 80 zł", "Rezygnacja chałupy"),
])
merge_or_add("Adam", "Soponiak", "Soponiak, Adam Soponiak [? / Possoniak]", "Kraśnik", "obecny przy sprzedaży", [
    w(224, 1734, "ojciec obecny przy kupnie chałupy przez Mikołaja Przepada", "Rezygnacja chałupy"),
])
merge_or_add("Ewa", "Soponiakowa", "Soponiakowa, Ewa Soponiakowa", "Kraśnik", "żona Adama Soponiaka", [
    w(224, 1734, "matka obecna przy kupnie chałupy", "Rezygnacja chałupy"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "sławetny, wójt", [
    w(225, 1734, "wójt przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "sławetny, burmistrz", [
    w(225, 1734, "burmistrz przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "sławetny, burmistrz", [
    w(225, 1734, "burmistrz przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzej Zdybiowicz", "Kraśnik", "sławetny, burmistrz", [
    w(225, 1734, "burmistrz (Andrzej Zdybiowicz) przy intromisji chałupy Kazimierzowej Soleckiej", "Dokończenie intromisji"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzej Gawlik", "Kraśnik", "opatrzny, woźny miejski", [
    w(225, 1734, "woźny miejski ogłaszający intromisję chałupy przy Bramie Lubelskiej", "Dokończenie intromisji"),
])
merge_or_add("Agnieszka", "Woytowiczka Tyrawska", "Woytowiczka Tyrawska, Agnieszka Woytowiczka Tyrawska", "Kraśnik", "uczciwa, żona zbiegłego męża", [
    w(225, 1734, "oświadczająca wyjazd męża i zaległości podymnego", "Oświadczenie"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part9.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part9.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part9.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part9.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
