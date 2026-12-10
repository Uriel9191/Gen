#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 11 (skany #1-#275) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part10.json z wpisami ze skanów #251-#275,
tworzy gen_data_j29_part11.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part11.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part10.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1730–1744")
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


# #251–#256
merge_or_add("Nosyn", "Moskowicz", "Moskowicz, Nosyn Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(251, 1740, "zbywca 3 nieruchomości (plac 12 zł, dom 40 zł, winiarnia 315 zł)", "Darowizna i intromisja"),
])
merge_or_add("Chaim", "Moskowicz", "Moskowicz, Chaim Moskowicz", "Kraśnik", "brat Nosyna", [
    w(251, 1740, "brat Nosyna wyłączony z roszczeń do dóbr", "Darowizna i intromisja"),
])
merge_or_add("Rejza", "Moskowiczówna", "Moskowiczówna, Rejza Moskowiczówna", "Kraśnik", "siostra Nosyna", [
    w(251, 1740, "siostra Nosyna wyłączona z roszczeń do dóbr", "Darowizna i intromisja"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "burmistrz kraśnicki", [
    w(251, 1740, "burmistrz przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(258, 1740, "burmistrz przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(259, 1741, "burmistrz przy intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "burmistrz przy intromisji chałupy Boguty", "Intromisja"),
    w(262, 1735, "świadek testamentu Ewy Szulcińskiej", "Testament"),
    w(263, 1742, "chory sprzedawca niwki Barankiewiczowskiej za 80 złp", "Sprzedaż niwki"),
])
merge_or_add("Franciszek", "Kosidło", "Kosidło, Franciszek Kosidło", "Kraśnik", "burmistrz kraśnicki", [
    w(251, 1740, "burmistrz przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(258, 1740, "burmistrz przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(266, 1742, "burmistrz przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(270, 1742, "burmistrz przy intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "burmistrz przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Adam", "Soponiak", "Soponiak, Adam Soponiak", "Kraśnik", "burmistrz kraśnicki", [
    w(251, 1740, "burmistrz przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(258, 1740, "burmistrz przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(261, 1741, "burmistrz przy intromisji chałupy Boguty", "Intromisja"),
    w(264, 1742, "burmistrz przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(266, 1742, "burmistrz przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(270, 1742, "burmistrz przy intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "burmistrz przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "ławnik kraśnicki", [
    w(251, 1740, "ławnik przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(258, 1740, "ławnik przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(259, 1741, "ławnik przy intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "ławnik przy intromisji chałupy Boguty", "Intromisja"),
    w(264, 1742, "ławnik przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(266, 1742, "ławnik przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(270, 1742, "ławnik przy intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "ławnik przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Józef", "Laszkowicz", "Laszkowicz, Józef Laszkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(251, 1740, "ławnik przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(258, 1740, "ławnik przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(259, 1741, "ławnik przy intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "ławnik przy intromisji chałupy Boguty", "Intromisja"),
    w(264, 1742, "ławnik przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(270, 1742, "ławnik przy intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "ławnik przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz miejski przysięgły", [
    w(251, 1740, "pisarz przy intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(252, 1740, "mąż Heleny Sadowskiej sprzedający ogródek po pożarze za 50 złp", "Sprzedaż ogrodu"),
    w(253, 1740, "podpisujący sprzedaż ogródka po pożarze", "Rezygnacja ogrodu"),
    w(258, 1740, "pisarz przy intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(259, 1741, "pisarz przy intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "pisarz przy intromisji chałupy Boguty i oblaty testamentu", "Intromisja / Testament"),
    w(262, 1735, "pisarz przysięgły przy testamencie Ewy Szulcińskiej", "Testament"),
    w(264, 1742, "pisarz przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(265, 1742, "obecny przy komplanacji braci Troyczaków", "Dział spadkowy"),
    w(266, 1742, "pisarz przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(270, 1742, "pisarz przy intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "pisarz przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Andrzej", "Surowiak", "Surowiak, Andrzej Surowiak, Jędrzej Surowiak", "Kraśnik", "sługa miejski", [
    w(251, 1740, "sługa miejski dokonujący intromisji dóbr Nosyna Moskowicza", "Intromisja"),
    w(259, 1741, "sługa miejski dokonujący intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "sługa miejski dokonujący intromisji chałupy Boguty", "Intromisja"),
    w(264, 1742, "sługa miejski dokonujący intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(266, 1742, "sługa miejski dokonujący intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(270, 1742, "sługa miejski dokonujący intromisji domu Pinkwasa Szmulowicza", "Intromisja"),
    w(271, 1742, "sługa miejski dokonujący intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Helena", "Sadowska", "Sadowska, Helena Sadowska", "Kraśnik", "żona Andrzeja Sadowskiego", [
    w(252, 1740, "pogorzelczyni sprzedająca ogródek przy Mogiłkach Żydowskich za 50 złp", "Sprzedaż ogrodu"),
    w(253, 1740, "podpisująca krzyżykiem rezygnację ogródka", "Rezygnacja ogrodu"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski, Tomasz Tyrawski", "Kraśnik / Zarzecze", "przedmieszczanin kraśnicki", [
    w(252, 1740, "brat Heleny Sadowskiej, współwłaściciel ogrodu po rodzicach", "Wzmianka"),
    w(253, 1740, "szwagier Sadowskich winien im 20 zł na kartę", "Wzmianka"),
    w(270, 1742, "sprzedający ojczystą ćwierć roli na Zarzeczu", "Rezygnacja ćwierci"),
    w(271, 1742, "sprzedający ćwierć roli na Zarzeczu Maciejowi Laszkowiczowi za 32 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Maciej", "Łatoszewicz", "Łatoszewicz [? / Laszkowicz], Maciej Łatoszewicz [? / Laszkowicz]", "Kraśnik", "sąsiad", [
    w(252, 1740, "właściciel gruntu graniczącego z ogródkiem przy Mogiłkach", "Sąsiedztwo"),
])
merge_or_add("Instytucja", "Starsi Bractwa Mogiłek Żydowskich", "Starsi Bractwa Mogiłek Żydowskich", "Kraśnik", "bractwo pogrzebowe żydowskie", [
    w(252, 1740, "nabywcy ogródka ze śliwinami przy Mogiłkach Żydowskich za 50 złp", "Sprzedaż ogrodu"),
    w(253, 1740, "odbiorcy rezygnacji ogródka przy Mogiłkach Żydowskich", "Rezygnacja ogrodu"),
])
merge_or_add("Jakub", "Markowicz", "Markowicz, Jakub Markowicz", "Kraśnik", "obywatel kraśnicki", [
    w(254, 1740, "oblatujący kopię donacji z 1730 r. po Pinkwasie Dawidowiczu", "Oblata donacji"),
    w(255, 1740, "obdarowany placem po Pinkwasie i dwiema ławkami w bóżnicy", "Oblata donacji"),
    w(256, 1730, "obdarowany szwagier chroniony przed roszczeniami sukcesorów", "Oblata donacji"),
    w(257, 1740, "nabywca połowy ogrodu Grymuzińskiego za 75 złp", "Sprzedaż ogrodu"),
    w(258, 1740, "odbiorca intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(260, 1741, "nabywca ostatniej chałupki Stachowiczów za 15 złp", "Sprzedaż chałupki"),
])
merge_or_add("Czarna", "z Pinkwasów", "z Pinkwasów, Czarna z Pinkwasów", "Kraśnik", "żona Jakuba Markowicza", [
    w(254, 1740, "współoblatująca donację po ojcu Pinkwasie Dawidowiczu", "Oblata donacji"),
    w(257, 1740, "współnabywczyni połowy ogrodu Grymuzińskiego za 75 złp", "Sprzedaż ogrodu"),
    w(258, 1740, "współodbiorczyni intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
    w(260, 1741, "współnabywczyni chałupki Stachowiczów za 15 złp", "Sprzedaż chałupki"),
])
merge_or_add("Marek", "Łazarz", "Łazarz [?], Marek Łazarz [?]", "Kraśnik", "tłumacz z hebrajskiego", [
    w(254, 1740, "tłumacz donacji Pinkwasowej z języka hebrajskiego na polski", "Oblata donacji"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Dawidowicz, Pinkwas Dawidowicz", "Kraśnik", "nieboszczyk", [
    w(254, 1740, "zmarły, którego długi spłacił zięć Jakub Markowicz", "Wzmianka"),
    w(255, 1740, "pierwotny właściciel placu, browaru i 2 ławek w bóżnicy", "Wzmianka"),
])
merge_or_add("Instytucja", "Rabin Szczebrzeski", "Rabin Szczebrzeski [? / Przedborski]", "Szczebrzeszyn / Kraśnik", "rabin delegowany", [
    w(254, 1740, "wydający dekret w sprawie podziału majątku po Pinkwasie Dawidowiczu", "Wzmianka"),
])
merge_or_add("N.", "Wigdorowski", "Wigdorowski", "Kraśnik", "sąsiad w Rynku", [
    w(255, 1740, "właściciel sąsiedniego domu w Rynku", "Sąsiedztwo"),
])
merge_or_add("Chaja", "Pinkwasowa", "Pinkwasowa, Chaja Pinkwasowa", "Kraśnik", "sąsiadka w Rynku", [
    w(255, 1740, "właścicielka sąsiedniego domu w Rynku", "Sąsiedztwo"),
])
merge_or_add("Szymon", "Eliaszowicz", "Eliaszowicz, Szymon Eliaszowicz", "Kraśnik", "obywatel kraśnicki", [
    w(255, 1740, "właściciel sąsiedniego miejsca w bóżnicy męskiej", "Sąsiedztwo"),
    w(256, 1730, "sukcesor Pinkwasa podpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
    w(257, 1740, "właściciel sąsiedniej winiarni przy ogrodzie Grymuzińskim", "Sąsiedztwo"),
])
merge_or_add("Szendla", "Moskowiczowa", "Moskowiczowa, Szendla Moskowiczowa", "Kraśnik", "wdowa po Pinkwasie", [
    w(256, 1730, "podpisująca donację dla zięcia Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Ayzik", "Moskowicz", "Moskowicz, Ayzik Moskowicz", "Kraśnik", "sukcesor Pinkwasa", [
    w(256, 1730, "podpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Lowa", "Aizikowa", "Aizikowa, Lowa Aizikowa", "Kraśnik", "żona Ayzika Moskowicza", [
    w(256, 1730, "podpisująca donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Rechla", "Szymonowa Eliaszowiczowa", "Rechla", "Kraśnik", "żona Szymona Eliaszowicza", [
    w(256, 1730, "podpisująca donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Mordko", "Abramowicz", "Abramowicz, Mordko Abramowicz", "Kraśnik", "wnuk Pinkwasa", [
    w(256, 1730, "podpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Chaia", "Herszkowiczowa", "Herszkowiczowa, Chaia Herszkowiczowa", "Kraśnik", "sukcesorka Pinkwasa", [
    w(256, 1730, "podpisująca z synami donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Dawid", "syn Chai Herszkowiczowej", "Dawid", "Kraśnik", "syn Chai Herszkowiczowej", [
    w(256, 1730, "współpodpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Wulw", "syn Chai Herszkowiczowej", "Wulw", "Kraśnik", "syn Chai Herszkowiczowej", [
    w(256, 1730, "współpodpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Sentiman", "syn Chai Herszkowiczowej", "Sentiman [?]", "Kraśnik", "syn Chai Herszkowiczowej", [
    w(256, 1730, "współpodpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Wulw", "Berek", "Berek, Wulw Berek", "Kraśnik", "wnuk Pinkwasa", [
    w(256, 1730, "podpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Leybuś", "Berkowicz", "Berkowicz, Leybuś Berkowicz", "Kraśnik", "wnuk Pinkwasa", [
    w(256, 1730, "podpisujący donację dla Jakuba Markowicza", "Oblata donacji"),
])
merge_or_add("Lachman", "Zelikowicz", "Zelikowicz, Lachman Zelikowicz", "Kraśnik", "syndyk żydowski, świadek", [
    w(256, 1730, "syndyk poświadczający podpisy pod donacją", "Oblata donacji"),
])
merge_or_add("Nausel", "Leyzorowicz", "Leyzorowicz, Nausel Leyzorowicz", "Kraśnik", "świadek, sąsiad w Rynku", [
    w(256, 1730, "świadek przy podpisaniu donacji dla Jakuba Markowicza", "Oblata donacji"),
    w(269, 1742, "właściciel sąsiedniego domu w Rynku", "Sąsiedztwo"),
])

# #257–#262
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz, Kazimierz Stachowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(257, 1740, "sprzedający połowę ogrodu Grymuzińskiego Jakubowi Markowiczowi za 75 złp", "Sprzedaż ogrodu"),
    w(258, 1740, "zastrzegający sobie chałupkę przy intromisji ogrodu", "Intromisja"),
    w(259, 1741, "przystępujący do sprzedaży ostatniej chałupki", "Sprzedaż chałupy"),
    w(260, 1741, "sprzedający chałupkę z małym gruntem za 15 złp", "Sprzedaż chałupki"),
])
merge_or_add("Ewa", "z Grymuzińskich", "z Grymuzińskich, Ewa z Grymuzińskich", "Kraśnik", "żona Kazimierza Stachowicza", [
    w(257, 1740, "współsprzedająca połowę ogrodu Grymuzińskiego za 75 złp", "Sprzedaż ogrodu"),
    w(258, 1740, "współzbywczyni ogrodu Grymuzińskiego", "Intromisja"),
    w(259, 1741, "współzbywczyni ostatniej chałupki", "Sprzedaż chałupy"),
    w(260, 1741, "współsprzedająca chałupkę za 15 złp", "Sprzedaż chałupki"),
])
merge_or_add("Marek", "Jozefowicz", "Jozefowicz, Marek Jozefowicz", "Kraśnik", "sąsiad", [
    w(257, 1740, "właściciel sąsiedniej winiarni przy ogrodzie Grymuzińskim", "Sąsiedztwo"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzej Gawlik", "Kraśnik", "woźny miejski", [
    w(258, 1740, "woźny miejski dokonujący intromisji połowy ogrodu Grymuzińskiego", "Intromisja"),
])
merge_or_add("Ezera", "Libermanowicz", "Libermanowicz [?], Ezera Libermanowicz [?]", "Kraśnik", "obywatel kraśnicki", [
    w(258, 1741, "sprzedający dom w Rynku z półplacem", "Sprzedaż domu"),
    w(259, 1741, "sprzedający dom w Rynku za 50 czerwonych złotych", "Sprzedaż domu"),
])
merge_or_add("Sara", "Moskowiczówna", "Moskowiczówna, Sara Moskowiczówna", "Kraśnik", "żona Ezery Libermanowicza", [
    w(258, 1741, "współsprzedająca dom z półplacem w Rynku", "Sprzedaż domu"),
    w(259, 1741, "współsprzedająca dom w Rynku za 50 czerwonych złotych", "Sprzedaż domu"),
])
merge_or_add("Izrael", "Eliaszowicz", "Eliaszowicz, Izrael Eliaszowicz", "Kraśnik", "sąsiad w Rynku", [
    w(259, 1741, "właściciel sąsiedniego pustego domu w Rynku", "Sąsiedztwo"),
])
merge_or_add("Leyzor", "Dawidowicz", "Dawidowicz, Leyzor Dawidowicz", "Kraśnik", "sąsiad w Rynku, obywatel kraśnicki", [
    w(259, 1741, "właściciel sąsiedniego pustego domu w Rynku", "Sąsiedztwo"),
    w(269, 1742, "sprzedający dom, łąkę Rymarzowską i miejsce w bóżnicy za 1600 złp", "Sprzedaż domu i łąki"),
])
merge_or_add("Sławetny", "Leyzerowicz", "Leyzerowicz, Sławetny Leyzerowicz [? / Szawel]", "Kraśnik", "obywatel kraśnicki", [
    w(259, 1741, "nabywca domu z półplacem w Rynku za 50 czerwonych złotych", "Sprzedaż domu"),
])
merge_or_add("Estera", "Majerowiczówna", "Majerowiczówna, Estera Majerowiczówna", "Kraśnik", "żona Sławetnego Leyzerowicza", [
    w(259, 1741, "współnabywczyni domu w Rynku za 50 czerwonych złotych", "Sprzedaż domu"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "deputat Trybunału Zamoyskiego, burmistrz", [
    w(259, 1741, "deputat przy intromisji domu w Rynku", "Intromisja"),
    w(261, 1741, "burmistrz przy oblatowaniu testamentu Ewy Szulcińskiej", "Testament"),
    w(262, 1735, "burmistrz podpisujący testament Ewy Szulcińskiej", "Testament"),
    w(264, 1742, "deputat przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(265, 1742, "obecny przy komplanacji braci Troyczaków", "Dział spadkowy"),
    w(266, 1742, "deputat przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(267, 1733, "dłużnik Ożyi Moskowicza na 70 zł na niwce Buczyńskiej", "Skrypt dłużny"),
    w(268, 1734, "dłużnik spłacony przez Wojciechową Rawczynę (110 zł)", "Kwitacja"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzej Boguta", "Kraśnik / Podlesie", "przedmieszczanin kraśnicki", [
    w(260, 1741, "sprzedający chałupę z ogrodem ku Podlesiu za 215 złp", "Sprzedaż chałupy"),
    w(261, 1741, "oddający intromisję chałupy Grzegorzowi Prystańskiemu", "Intromisja"),
])
merge_or_add("Zofia", "z Staniuchów", "z Staniuchów [?], Zofia z Staniuchów [?]", "Kraśnik / Podlesie", "żona Andrzeja Boguty", [
    w(260, 1741, "współsprzedająca chałupę z ogrodem ku Podlesiu za 215 złp", "Sprzedaż chałupy"),
])
merge_or_add("N.", "Ćwikliński", "Ćwikliński", "Kraśnik / Podlesie", "sąsiad", [
    w(260, 1741, "właściciel sąsiedniego ogrodu ku Podlesiu", "Sąsiedztwo"),
])
merge_or_add("N.", "Kamiński", "Kamiński", "Kraśnik / Podlesie", "sąsiad", [
    w(260, 1741, "właściciel sąsiedniego ogrodu ku Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Grzegorz", "Prystański", "Prystański [? / Pryszemski], Grzegorz Prystański [? / Pryszemski], Grzegorz Prystański [?]", "Kraśnik", "mieszczanin", [
    w(260, 1741, "nabywca chałupy z ogrodem Andrzeja Boguty za 215 złp", "Sprzedaż chałupy"),
    w(261, 1741, "odbiorca intromisji chałupy z ogrodem", "Intromisja"),
])
merge_or_add("Petronella", "z Frankiewiczów", "z Frankiewiczów, Petronella z Frankiewiczów", "Kraśnik", "żona Grzegorza Prystańskiego", [
    w(260, 1741, "współnabywczyni chałupy z ogrodem za 215 złp", "Sprzedaż chałupy"),
    w(261, 1741, "współodbiorczyni intromisji chałupy z ogrodem", "Intromisja"),
])
merge_or_add("Mikołaj", "Grzymek", "Grzymek, Mikołaj Grzymek", "Kraśnik", "ławnik, podskarbi bracki", [
    w(261, 1741, "ławnik przy intromisji chałupy Boguty", "Intromisja"),
    w(264, 1742, "ławnik przy intromisji niwki Barankiewiczowskiej", "Intromisja"),
    w(272, 1742, "podskarbi Bractwa Różańcowego kwitujący Józefa Troyczaka z 30 zł", "Kwitacja bracka"),
])
merge_or_add("Ewa", "z Giżyńskich Szulcińska", "Szulcińska, Ewa z Giżyńskich Szulcińska", "Kraśnik", "żona Antoniego Szulcińskiego", [
    w(261, 1741, "testatorka zapisująca niwkę Mazurkowską mężowi i córce Barbarze", "Oblata testamentu"),
    w(262, 1735, "testatorka dzieląca chałupy, bydło i ruchomości między dzieci", "Testament"),
])
merge_or_add("Antoni", "Szulciński", "Szulciński, Antoni Szulciński", "Kraśnik", "mąż Ewy z Giżyńskich", [
    w(261, 1741, "obdarowany niwką Mazurkowską w testamencie żony", "Oblata testamentu"),
    w(262, 1735, "zobowiązany do spłaty długu 19 zł 2 gr i wychowania pasierbów", "Testament"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(261, 1741, "wójt obecny przy oblatowaniu testamentu Ewy Szulcińskiej", "Oblata testamentu"),
    w(262, 1735, "wójt podpisujący testament Ewy Szulcińskiej", "Testament"),
])
merge_or_add("Barbara", "Szulcińska", "Szulcińska, Barbara Szulcińska", "Kraśnik", "najmłodsza córka Ewy i Antoniego", [
    w(261, 1741, "współobdarowana niwką Mazurkowską", "Oblata testamentu"),
])
merge_or_add("Antoni", "syn Ewy Szulcińskiej", "Antoni", "Kraśnik", "syn Ewy Szulcińskiej", [
    w(262, 1735, "obdarowany łąką w Żłobku i kontuszem z 9 srebrnymi guzikami", "Testament"),
])
merge_or_add("Agnieszka", "córka Ewy Szulcińskiej", "Agnieszka", "Kraśnik", "córka Ewy Szulcińskiej", [
    w(262, 1735, "obdarowana połową chałupy z sadkiem i jupką niebieską", "Testament"),
])
merge_or_add("Katarzyna", "córka Ewy Szulcińskiej", "Katarzyna", "Kraśnik", "córka Ewy Szulcińskiej", [
    w(262, 1735, "obdarowana połową chałupy z sadkiem i spódnicą zieloną", "Testament"),
])
merge_or_add("Justyna", "córka Ewy Szulcińskiej", "Justyna", "Kraśnik", "młodsza córka Ewy Szulcińskiej", [
    w(262, 1735, "obdarowana połową chałupy po dziadku i babce", "Testament"),
])
merge_or_add("Ewa", "córka Ewy Szulcińskiej", "Ewa", "Kraśnik", "młodsza córka Ewy Szulcińskiej", [
    w(262, 1735, "obdarowana połową chałupy po dziadkach i jałówką", "Testament"),
])

# #263–#268
merge_or_add("Maryanna", "Strzałkowska", "Strzałkowska, Maryanna Strzałkowska", "Kraśnik", "żona Benedykta Strzałkowskiego", [
    w(263, 1742, "sprzedająca niwkę Barankiewiczowską z chorym mężem za 80 złp", "Sprzedaż niwki"),
])
merge_or_add("Józef", "Godowski", "Godowski, Józef Godowski", "Kraśnik", "sąsiad", [
    w(263, 1742, "właściciel gruntu graniczącego z niwką Barankiewiczowską", "Sąsiedztwo"),
])
merge_or_add("Grzegorz", "Kopa", "Kopa, Grzegorz Kopa", "Kraśnik", "sąsiad", [
    w(263, 1742, "właściciel gruntu graniczącego z niwką Barankiewiczowską", "Sąsiedztwo"),
])
merge_or_add("Maciej", "Laszkowicz", "Laszkowicz, Maciej Laszkowicz", "Kraśnik / Zarzecze", "przedmieszczanin kraśnicki", [
    w(263, 1742, "nabywca niwki Barankiewiczowskiej za 80 złp", "Sprzedaż niwki"),
    w(271, 1742, "nabywca ćwierci roli na Zarzeczu od Tomasza Tyrawskiego za 32 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Anna", "Laszkowiczowa", "Laszkowiczowa, Anna Laszkowiczowa", "Kraśnik", "żona Macieja Laszkowicza", [
    w(263, 1742, "współnabywczyni niwki Barankiewiczowskiej za 80 złp", "Sprzedaż niwki"),
])
merge_or_add("Wojciech", "Troyczak", "Troyczak, Wojciech Troyczak", "Kraśnik", "wychowanek Jakuba Zyska", [
    w(264, 1742, "otrzymujący ćwierć pustą, 15 zł, chlew i udział w bydle", "Dział spadkowy"),
    w(265, 1742, "otrzymujący pług, bronę i koła przednie w dziale z bratem", "Dział spadkowy"),
])
merge_or_add("Józef", "Troyczak", "Troyczak, Józef Troyczak", "Kraśnik", "wychowanek Jakuba Zyska", [
    w(264, 1742, "otrzymujący ćwierć siedzianą ze stodołą i krowę", "Dział spadkowy"),
    w(265, 1742, "otrzymujący radło, koła poślednie i zboże", "Dział spadkowy"),
    w(272, 1742, "wpłacający 30 zł legatu po Jakubie Zysku do Bractwa Różańcowego", "Kwitacja bracka"),
])
merge_or_add("Jakub", "Zysk", "Zysk, Jakub Zysk", "Kraśnik", "nieboszczyk, swak Troyczaków", [
    w(264, 1742, "zmarły testator zapisujący majątek wychowankom Troyczakom", "Wzmianka"),
    w(272, 1742, "testator 30 zł dla Bractwa Różańcowego", "Wzmianka"),
])
merge_or_add("Agnieszka", "Zyskowa", "Zyskowa, Agnieszka Zyskowa", "Kraśnik", "nieboszczka ciotka Troyczaków", [
    w(264, 1742, "zmarła ciotka i wychowawczyni braci Troyczaków", "Wzmianka"),
])
merge_or_add("Instytucja", "Bractwo Różańca Świętego", "Bractwo Różańca Świętego", "Kraśnik", "bractwo kościelne", [
    w(264, 1742, "odbiorca legatu 30 zł z testamentu Jakuba Zyska", "Dział spadkowy"),
    w(272, 1742, "odbiorca wpłaty 30 zł od Józefa Troyczaka", "Kwitacja bracka"),
])
merge_or_add("N.", "Bartoszkowa", "Bartoszkowa", "Kraśnik", "właścicielka pola", [
    w(265, 1742, "właścicielka pola, na którym Józef Troyczak siał żyto jare", "Sąsiedztwo"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołaj Biegaj", "Kraśnik", "świadek komplanacji, opiekun, kompromisarz", [
    w(265, 1742, "świadek działu braci Troyczaków", "Dział spadkowy"),
    w(272, 1742, "opiekun przy wpłacie Troyczaka oraz kompromisarz w sprawie Deykowej", "Kwitacja / Kompromis"),
])
merge_or_add("Bartłomiej", "Rzadkowski", "Rzadkowski, Bartłomiej Rzadkowski", "Kraśnik", "świadek komplanacji", [
    w(265, 1742, "świadek działu braci Troyczaków", "Dział spadkowy"),
])
merge_or_add("Paweł", "Wiatrek", "Wiatrek, Paweł Wiatrek", "Kraśnik / Zarzecze", "świadek komplanacji, nabywca", [
    w(265, 1742, "świadek działu braci Troyczaków", "Dział spadkowy"),
    w(272, 1743, "strona kompromisu z Zofią Deykową", "Kompromis spadkowy"),
    w(273, 1743, "płacący długi i należności z kwatery Biernatowskiej", "Kwitacja"),
])
merge_or_add("Andrzej", "Jankowicz", "Jankowicz, Andrzej Jankowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(265, 1742, "współsprzedający ogródek Kwasowiczowski na Podlesiu", "Sprzedaż ogrodu"),
    w(266, 1742, "sprzedający ogródek Kwasowiczowski Kazimierzowi Rachoniowi za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Stanisław", "Janczyk", "Janczyk, Stanisław Janczyk", "Kraśnik", "krewny Jankowiczów", [
    w(265, 1742, "współsprzedający ogródek Kwasowiczowski", "Sprzedaż ogrodu"),
    w(266, 1742, "współsprzedający ogródek za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Agnieszka", "Janczykowa", "Janczykowa, Agnieszka Janczykowa", "Kraśnik", "żona Stanisława Janczyka, siostra stryjeczna", [
    w(265, 1742, "współsprzedająca ogródek Kwasowiczowski", "Sprzedaż ogrodu"),
    w(266, 1742, "współsprzedająca ogródek za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Maryanna", "Jankowiczówna", "Jankowiczówna, Maryanna Jankowiczówna", "Kraśnik", "wdowa, synowica Andrzeja", [
    w(265, 1742, "współsprzedająca ogródek Kwasowiczowski w imieniu brata Franciszka", "Sprzedaż ogrodu"),
    w(266, 1742, "współsprzedająca ogródek za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Franciszek", "Jankowicz", "Jankowicz, Franciszek Jankowicz", "Kraśnik", "młodzian, brat Maryanny", [
    w(265, 1742, "współwłaściciel ogrodu reprezentowany przez siostrę", "Sprzedaż ogrodu"),
    w(266, 1742, "współzbywca ogrodu Kwasowiczowskiego", "Sprzedaż ogrodu"),
])
merge_or_add("Wojciech", "Frankiewicz", "Frankiewicz, Wojciech Frankiewicz", "Kraśnik / Podlesie", "były sąsiad", [
    w(266, 1742, "niegdyś właściciel sąsiedniego gruntu na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Kazimierz", "Rachoń", "Rachoń, Kazimierz Rachoń", "Kraśnik / Podlesie", "przedmieszczanin", [
    w(266, 1742, "nabywca ogródka Kwasowiczowskiego na Podlesiu za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Agnieszka", "Rachoniowa", "Rachoniowa, Agnieszka Rachoniowa", "Kraśnik / Podlesie", "żona Kazimierza Rachonia", [
    w(266, 1742, "współnabywczyni ogródka Kwasowiczowskiego za 40 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Mikołaj", "Okun", "Okun, Mikołaj Okun", "Kraśnik", "ławnik kraśnicki", [
    w(266, 1742, "ławnik przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz [? / Petokowicz], Franciszek Potokowicz [? / Petokowicz], Franciszek Potokowicz [?]", "Kraśnik", "ławnik kraśnicki", [
    w(266, 1742, "ławnik przy intromisji ogrodu Kwasowiczowskiego", "Intromisja"),
    w(271, 1742, "ławnik przy intromisji ćwierci na Zarzeczu", "Intromisja"),
])
merge_or_add("Małgorzata", "Marszałkowa", "Marszałkowa, Małgorzata Marszałkowa", "Kraśnik", "żona Szymona Marszałka", [
    w(267, 1733, "współzeznająca dług 70 zł u Ożyi Moskowicza (podpis krzyżykiem)", "Skrypt dłużny"),
])
merge_or_add("Ożyja", "Moskowicz", "Moskowicz, Ożyja Moskowicz", "Kraśnik", "starozakonny wierzyciel, ojciec Herszka", [
    w(267, 1733, "wierzyciel Szymona Marszałka na 70 zł", "Skrypt dłużny"),
    w(268, 1742, "kwitujący 110 zł spłaty i cedujący prawo do niwki Buczyńskiej", "Kwitacja i cesja"),
    w(275, 1744, "ojciec Herszka Ożyjowicza proszący lekarza J. B. Engiela o kurację syna", "Ekspertyza lekarska"),
])
merge_or_add("Rochla", "Ryzykówna", "Ryzykówna [?], Rochla Ryzykówna [?]", "Kraśnik", "żona Ożyi Moskowicza", [
    w(267, 1733, "współwierzycielka Szymona Marszałka na 70 zł", "Skrypt dłużny"),
])
merge_or_add("Wojciechowa", "Rawczyna", "Rawczyna, Wojciechowa Rawczyna", "Kraśnik", "wdowa, potem żona Tomasza Kępy", [
    w(268, 1741, "spłacająca 40 zł długu za Szymona Marszałka", "Kwitacja"),
])
merge_or_add("Sara", "Ickowa Ożyjowiczowa", "Ożyjowiczowa, Sara Ickowa Ożyjowiczowa", "Kraśnik", "wierzycielka", [
    w(268, 1741, "odbierająca 40 zł i kwitująca ze 110 zł długu Marszałka", "Kwitacja"),
])
merge_or_add("Tomaszowa", "Kępina", "Kępina, Tomaszowa Kępina", "Kraśnik", "żona Tomasza Kępy (dawniej Wojciechowa Rawczyna)", [
    w(268, 1742, "odbiorczyni cesji prawa do niwki Buczyńskiej po spłacie 110 zł", "Cesja długu"),
])

# #269–#275
merge_or_add("Dawid", "Leyzorowicz", "Leyzorowicz, Dawid Leyzorowicz", "Kraśnik", "syn Leyzora Dawidowicza", [
    w(269, 1742, "współsprzedający dom, łąkę Rymarzowską i miejsce w bóżnicy za 1600 złp", "Sprzedaż domu i łąki"),
])
merge_or_add("Zelman", "Leyzorowicz", "Leyzorowicz, Zelman Leyzorowicz", "Kraśnik", "syn Leyzora Dawidowicza", [
    w(269, 1742, "współsprzedający dom, łąkę Rymarzowską i miejsce w bóżnicy za 1600 złp", "Sprzedaż domu i łąki"),
])
merge_or_add("Wojciech", "Cząstkowicz", "Cząstkowicz, Wojciech Cząstkowicz", "Kraśnik", "właściciel sadku", [
    w(269, 1742, "właściciel sadku nad łąką Rymarzowską", "Sąsiedztwo"),
])
merge_or_add("Jan", "Zdyb", "Zdyb, Jan Zdyb", "Kraśnik", "właściciel łąki", [
    w(269, 1742, "właściciel łąki graniczącej z łąką Rymarzowską", "Sąsiedztwo"),
])
merge_or_add("Walenty", "Rogulski", "Rogulski, Walenty Rogulski", "Kraśnik", "właściciel ogródka", [
    w(269, 1742, "właściciel ogródka przy łące Rymarzowskiej", "Sąsiedztwo"),
])
merge_or_add("Pinkwas", "Szmulowicz", "Szmulowicz, Pinkwas Szmulowicz", "Kraśnik", "obywatel kraśnicki", [
    w(269, 1742, "nabywca domu w Rynku, łąki Rymarzowskiej i miejsca w bóżnicy za 1600 złp", "Sprzedaż domu i łąki"),
    w(270, 1742, "odbiorca intromisji nabytych dóbr", "Intromisja"),
])
merge_or_add("Dobra", "z Boruchów", "z Boruchów, Dobra z Boruchów", "Kraśnik", "żona Pinkwasa Szmulowicza", [
    w(269, 1742, "współnabywczyni domu, łąki i miejsca w bóżnicy za 1600 złp", "Sprzedaż domu i łąki"),
    w(270, 1742, "współodbiorczyni intromisji", "Intromisja"),
])
merge_or_add("N.", "Frotkowski", "Frotkowski [? / Frokotowski]", "Kraśnik / Zarzecze", "sąsiad", [
    w(271, 1742, "właściciel sąsiedniej ćwierci na Zarzeczu", "Sąsiedztwo"),
])
merge_or_add("Katarzyna", "Laszkowiczowa", "Laszkowiczowa, Katarzyna Laszkowiczowa", "Kraśnik / Zarzecze", "żona Macieja Laszkowicza", [
    w(271, 1742, "współnabywczyni ćwierci roli na Zarzeczu za 32 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Maciej", "Truga", "Truga, Maciej Truga", "Kraśnik", "wicepodskarbi bracki", [
    w(272, 1742, "wicepodskarbi Bractwa Różańcowego kwitujący z 30 zł (krzyżyk)", "Kwitacja bracka"),
])
merge_or_add("Zofia", "Deykowa", "Deykowa, Zofia Deykowa", "Kraśnik / Zarzecze", "wdowa po Bartłomieju Deyku", [
    w(272, 1743, "zeznająca kompromis z Pawłem Wiatrkiem w obecności zięcia", "Kompromis spadkowy"),
    w(273, 1743, "kwitująca 23 zł i rezygnująca kwaterę Biernatowską wdowie Wiatrkowej", "Kwitacja i rezygnacja"),
])
merge_or_add("Bartłomiej", "Deyk", "Deyk, Bartłomiej Deyk", "Kraśnik / Zarzecze", "nieboszczyk", [
    w(272, 1743, "zmarły mąż Zofii Deykowej", "Wzmianka"),
    w(273, 1743, "zmarły, za którego spłacono dług i mszę św.", "Wzmianka"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Marcin Rymarczyk", "Kraśnik", "zięć Zofii Deykowej", [
    w(272, 1743, "obecny przy zeznaniu teściowej Zofii Deykowej", "Kompromis spadkowy"),
])
merge_or_add("Antoni", "Jajczyk", "Jajczyk, Antoni Jajczyk", "Kraśnik", "kompromisarz", [
    w(272, 1743, "kompromisarz w sprawie Zofii Deykowej i Pawła Wiatrka", "Kompromis spadkowy"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik", "kompromisarz", [
    w(272, 1743, "kompromisarz w sprawie Zofii Deykowej i Pawła Wiatrka", "Kompromis spadkowy"),
])
merge_or_add("Kazimierz", "Łyssak", "Łyssak, Kazimierz Łyssak", "Kraśnik", "kompromisarz", [
    w(272, 1743, "kompromisarz w sprawie Zofii Deykowej i Pawła Wiatrka", "Kompromis spadkowy"),
])
merge_or_add("Bartosz", "Deyk", "Deyk, Bartosz Deyk", "Kraśnik", "członek rodziny Deyków", [
    w(273, 1743, "odbiorca 5 zł z rozliczenia kwatery Biernatowskiej", "Kwitacja"),
])
merge_or_add("Katarzyna", "Wiatrkowa", "Wiatrkowa, Katarzyna Wiatrkowa", "Kraśnik / Zarzecze", "żona Pawła, potem wdowa", [
    w(273, 1743, "nabywczyni kwatery Biernatowskiej na Zarzeczu", "Kwitacja i rezygnacja"),
])
merge_or_add("Paweł", "Tokarz", "Tokarz, Paweł Tokarz", "Kraśnik / Zarzecze", "sąsiad", [
    w(273, 1743, "właściciel gruntu sąsiadującego z kwaterą Biernatowską", "Sąsiedztwo"),
])
merge_or_add("Tomasz", "Zamoyski", "Zamoyski, Tomasz Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski, starosta płoskirowski", [
    w(274, 1744, "delegujący komisję śledczą w sprawie oderwania Krucyfiksa", "Dekret komisarski"),
])
merge_or_add("Herszko", "Ożyjowicz", "Ożyjowicz, Herszko Ożyjowicz", "Kraśnik", "obywatel kraśnicki", [
    w(274, 1744, "obwiniony o oderwanie Krucyfiksa ze ściany szpitalnej 22 XII 1743 r.", "Dekret komisarski"),
    w(275, 1744, "uznany za chorego umysłowo na podstawie inkwizycji i opinii lekarza", "Ekspertyza lekarska"),
])
merge_or_add("Józef", "Pałkowski", "Pałkowski, ks. Józef Pałkowski", "Kraśnik", "kanonik lateraneński, kaznodzieja", [
    w(274, 1744, "informujący komisję w imieniu proboszcza o oderwaniu Krucyfiksa", "Dekret komisarski"),
])
merge_or_add("Tomasz", "Banaszowski", "Banaszowski, ks. Tomasz Banaszowski", "Kraśnik", "kanonik lateraneński, proboszcz konwentu kraśnickiego", [
    w(274, 1744, "proboszcz delegujący ks. Pałkowskiego przed komisję", "Dekret komisarski"),
    w(275, 1744, "chory proboszcz leczony przez lekarza wiedeńskiego J. B. Engiela", "Ekspertyza lekarska"),
])
merge_or_add("Jan Bernard", "Engiel", "Engiel, Jan Bernard Engiel", "Wiedeń / Kraśnik", "lekarz z Wiednia", [
    w(275, 1744, "lekarz wiedeński wydający opinię o chorobie umysłowej Herszka Ożyjowicza", "Ekspertyza lekarska"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part11.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part11.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part11.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part11.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
