#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 (skany #1-#175) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part6.json z wpisami ze skanów #151-#175,
tworzy gen_data_j29_part7.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part7.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part6.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1741")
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


# #151–#155
merge_or_add("Leybus", "Ayzykowicz", "Ayzykowicz, Leybus Ayzykowicz", "Kraśnik / Brama Lubelska", "niewierny, obywatel kraśnicki", [
    w(151, 1731, "współwłaściciel izby wielkiej, kuchni murowanej, dwóch sklepów podziemnych i placu pod browar", "Dział domostwa"),
    w(152, 1731, "strona komplanacji przed Trybunałem Zamoyskim z Andrzejem Grzymałowskim", "Komplanacja"),
    w(164, 1731, "zeznający w sprawie dwóch miejsc w Bóżnicy Kraśnickiej", "Kwitacja z bóżnicy"),
    w(165, 1731, "kwitujący Sarę Wigdorowiczównę z pretensji do dwóch ławek sprzedanych przez ojca w 1709 r.", "Kwitacja z bóżnicy"),
    w(166, 1731, "zobowiązujący się nie niepokoić Sary Wigdorowiczówny", "Dokończenie kwitacji"),
])
merge_or_add("Oszyja", "Moszkowic", "Moszkowic, Oszyja Moszkowic", "Kraśnik / Brama Lubelska", "niewierny, szwagier Leybusia, nabywca", [
    w(151, 1731, "współwłaściciel trzech nisz, dwóch sklepów górnych, kramnicy i izby przy wrotach tylnych", "Dział domostwa"),
    w(152, 1731, "strona komplanacji z Andrzejem Grzymałowskim", "Komplanacja"),
    w(158, 1731, "pozwany przez Chaję Toruchową przed Sąd Komisarski o membran z 1727 r.", "Dekret komisarski"),
    w(159, 1731, "odbiorca zasądzonej reszty 97 zł 20 gr od Chai Toruchowej", "Dekret komisarski"),
    w(174, 1732, "nabywca ogrodu Jaroszewej Chudzikowej za dług żyta (30 zł)", "Rezygnacja ogrodu"),
    w(175, 1732, "nabywca i zamieniający ławki w Bóżnicy Kraśnickiej z Perecem i Leybusiem Boruchowiczami", "Zamiana ławek"),
])
merge_or_add("Ayzyk", "Herszkowic", "Herszkowic, Ayzyk Herszkowic, Ayzyk", "Kraśnik", "nieboszczyk, ojciec Leybusia", [
    w(151, 1731, "ojciec Leybusia przy określeniu sklepu", "Dział domostwa"),
    w(165, 1731, "były sprzedawca dwóch miejsc w bóżnicy Lewkowi Białemu w 1709 r.", "Kwitacja z bóżnicy"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Dawidowicz, Pinkwas Dawidowicz", "Kraśnik", "niewierny, sąsiad", [
    w(151, 1731, "właściciel sklepu sąsiedniego przy kramnicy Oszyi", "Dział domostwa"),
    w(168, 1732, "właściciel pustego placu w kompromisie Wulfa", "Dokończenie kompromisu"),
])
merge_or_add("Rodzina", "Grzymałowscy", "Grzymałowscy", "Kraśnik", "nieboszczyki, poprzedni właściciele", [
    w(152, 1731, "poprzedni właściciele domostwa przy Bramie Lubelskiej", "Komplanacja"),
])
merge_or_add("Andrzej", "Grzymałowski", "Grzymałowski, Andrzej Grzymałowski", "Janów / Kraśnik", "uczciwy, mieszczanin janowski", [
    w(152, 1731, "syn Grzymałowskich kwitujący Leybusia i Oszyję w komplanacji zamojskiej", "Komplanacja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(153, 1731, "wójt przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "wójt przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(161, 1731, "wójt obecny przy testamencie Jakuba Zyski", "Testament"),
    w(164, 1731, "wójt przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(170, 1732, "wójt, w którego domu zeznawano aprobatę sprzedaży ławek", "Aprobata ławek"),
    w(172, 1732, "wójt przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
    w(173, 1732, "wójt przy pomiarze placu i intromisji domku Eliasza Moszkowica", "Pomiar placu"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(153, 1731, "burmistrz przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "burmistrz przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(164, 1731, "burmistrz przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(172, 1732, "burmistrz przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "burmistrz kraśnicki", [
    w(153, 1731, "burmistrz przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "burmistrz przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(172, 1732, "burmistrz przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
    w(173, 1732, "burmistrz przy pomiarze placu Eliasza Moszkowica", "Pomiar placu"),
    w(174, 1732, "burmistrz przy intromisji ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "burmistrz kraśnicki, opiekun testamentu", [
    w(153, 1731, "burmistrz przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "burmistrz przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(161, 1731, "burmistrz obecny przy testamencie Jakuba Zyski", "Testament"),
    w(162, 1731, "wyznaczony na opiekuna testamentu Jakuba Zyski", "Dokończenie testamentu"),
    w(164, 1731, "burmistrz przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(173, 1732, "burmistrz przy pomiarze placu Eliasza Moszkowica", "Pomiar placu"),
    w(174, 1732, "burmistrz przy intromisji ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz kraśnicki, opiekun testamentu", [
    w(153, 1731, "burmistrz przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "burmistrz przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(161, 1731, "burmistrz obecny przy testamencie Jakuba Zyski", "Testament"),
    w(162, 1731, "wyznaczony na opiekuna testamentu Jakuba Zyski", "Dokończenie testamentu"),
    w(164, 1731, "burmistrz przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(172, 1732, "burmistrz przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzej Zdybiowicz", "Kraśnik", "ławnik kraśnicki, sąsiad", [
    w(153, 1731, "ławnik przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "sąsiad domku za Bramą Lubelską", "Rezygnacja domku"),
    w(173, 1732, "ławnik przy pomiarze placu Eliasza Moszkowica", "Pomiar placu"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel, Jan Moryl", "Kraśnik", "ławnik kraśnicki, sąsiad", [
    w(153, 1731, "ławnik przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "sąsiad domku za Bramą Lubelską i ławnik przy intromisji", "Rezygnacja domku"),
    w(174, 1732, "ławnik przy intromisji ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz miejski", [
    w(153, 1731, "pisarz przy intromisji domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(157, 1731, "pisarz przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(161, 1731, "pisarz obecny przy testamencie Jakuba Zyski", "Testament"),
    w(164, 1731, "pisarz przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(172, 1732, "pisarz przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
    w(173, 1732, "pisarz przy pomiarze placu Eliasza Moszkowica", "Pomiar placu"),
])
merge_or_add("Jan", "Ślosarczyk", "Ślosarczyk, Jan Ślosarczyk", "Kraśnik", "woźny i sługa miejski", [
    w(153, 1731, "woźny miejski ogłaszający intromisję domostwa Leybusia i Oszyi", "Dokończenie intromisji"),
    w(158, 1731, "sługa miejski ogłaszający intromisję domku Macieja Ruczyńskiego", "Dokończenie intromisji"),
    w(164, 1731, "sługa miejski ogłaszający intromisję domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(172, 1732, "woźny miejski ogłaszający intromisję ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
    w(173, 1732, "woźny miejski ogłaszający intromisję domku Eliasza Moszkowica", "Pomiar placu"),
    w(175, 1732, "woźny miejski ogłaszający intromisję ogrodu Jaroszewej Chudzikowej", "Dokończenie intromisji"),
])
merge_or_add("Leta", "Tobiaszówna", "Tobiaszówna, Leta Tobiaszówna", "Kraśnik", "niewierna, wdowa, sprzedająca", [
    w(153, 1734, "sprzedająca dwa miejsca w Bóżnicy Kraśnickiej Leybusiowi Wulwowiczowi", "Sprzedaż ławek"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Szapsa Lewkowicz", "Kraśnik", "starozakonny, sąsiad w bóżnicy", [
    w(153, 1734, "posiadacz sąsiedniego miejsca w męskiej szkole bóżnicy", "Sprzedaż ławek"),
])
merge_or_add("Zięć", "Boruchowy", "Boruchowy, Zięć Boruchowy", "Kraśnik", "starozakonny, sąsiad w bóżnicy", [
    w(153, 1734, "posiadacz sąsiedniego miejsca w męskiej szkole bóżnicy", "Sprzedaż ławek"),
])
merge_or_add("N.", "Boruchowa", "Boruchowa", "Kraśnik", "niewierna, wdowa, sąsiadka w bóżnicy", [
    w(153, 1734, "posiadaczka sąsiedniego miejsca w białogłowskiej szkole bóżnicy", "Sprzedaż ławek"),
    w(175, 1732, "nieboszczka, była właścicielka miejsca w szkole białogłowskiej", "Zamiana ławek"),
])
merge_or_add("Berek", "Felix", "Felix, Berek Felix", "Kraśnik", "niewierny, sąsiad w bóżnicy", [
    w(153, 1734, "posiadacz sąsiedniego miejsca w białogłowskiej szkole bóżnicy", "Sprzedaż ławek"),
])
merge_or_add("Leybus", "Wulwowicz", "Wulwowicz, Leybus Wulwowicz", "Kraśnik", "starozakonny, nabywca", [
    w(153, 1734, "nabywca dwóch ławek w Bóżnicy Kraśnickiej", "Sprzedaż ławek"),
    w(154, 1734, "nabywca dwóch ławek z żoną Diną Peysakówną", "Dokończenie sprzedaży"),
])
merge_or_add("Dina", "Peysakówna", "Peysakówna, Dina Peysakówna", "Kraśnik", "żona Leybusia Wulwowicza", [
    w(154, 1734, "współnabywczyni dwóch ławek w Bóżnicy Kraśnickiej", "Dokończenie sprzedaży"),
])
merge_or_add("Dawid", "N. (zięć Lety Tobiaszówny)", "Dawid", "Kraśnik", "zięć Lety Tobiaszówny", [
    w(154, 1734, "wyrażający zgodę na sprzedaż ławek przez teściową", "Dokończenie sprzedaży"),
])
merge_or_add("Marchas", "Abramowicz", "Abramowicz, Marchas Abramowicz", "Kraśnik", "zięć Lety Tobiaszówny", [
    w(154, 1734, "wyrażający zgodę na sprzedaż ławek przez teściową", "Dokończenie sprzedaży"),
])
merge_or_add("Kopel", "Zymbłowic", "Zymbłowic, Kopel Zymbłowic [? / Szymblowic]", "Kraśnik", "syn Lety Tobiaszówny", [
    w(154, 1734, "wyrażający zgodę na sprzedaż ławek przez matkę", "Dokończenie sprzedaży"),
])
merge_or_add("Chaja", "Juszkówna", "Juszkówna, Chaja Juszkówna", "Kraśnik", "niewierna, wdowa, obywatelka kraśnicka, sprzedająca", [
    w(155, 1734, "sprzedająca domek pod murem z placem pustym Rozi Chaimowej za 130 zł", "Rezygnacja domku"),
    w(156, 1734, "potwierdzająca ewikcję na rzecz Rozi Chaimowej", "Dokończenie rezygnacji"),
])
merge_or_add("Tamchan", "Moszkowic", "Moszkowic, Tamchan Moszkowic", "Kraśnik", "niewierny, krawiec, sąsiad", [
    w(155, 1734, "właściciel domku sąsiedniego pod murem", "Rezygnacja domku"),
])
merge_or_add("Marek", "Szczebrzeski", "Szczebrzeski, Marek Szczebrzeski", "Kraśnik", "niewierny, bakałarz, sąsiad", [
    w(155, 1734, "właściciel domku sąsiedniego pod murem", "Rezygnacja domku"),
])
merge_or_add("Rozia", "Chaimowa", "Chaimowa, Rozia Chaimowa, Ruzia Chaimowa", "Kraśnik", "niewierna, wdowa, nabywczyni", [
    w(155, 1734, "nabywczyni domku pod murem za 130 zł", "Rezygnacja domku"),
    w(156, 1741, "wdowa uprawniona do budowy na placu pod murem w aprobacie z 21 IV 1741", "Aprobata kompromisu"),
])

# #156–#160
merge_or_add("Haim", "N. (strona kompromisu)", "Haim", "Kraśnik", "niewierny, strona kompromisu", [
    w(156, 1741, "strona kompromisu z Nosonem zatwierdzonego 21 IV 1741", "Aprobata kompromisu"),
])
merge_or_add("Noson", "N. (strona kompromisu)", "Noson [? / Mojżesz]", "Kraśnik", "niewierny, strona kompromisu", [
    w(156, 1741, "strona kompromisu z Haimem zatwierdzonego 21 IV 1741", "Aprobata kompromisu"),
])
merge_or_add("I. A.", "Blumberg", "Blumberg, I. A. Blumberg", "Kraśnik", "komisarz / zwierzchność zamkowa", [
    w(156, 1741, "zatwierdzający kompromis między Haimem a Nosonem", "Aprobata kompromisu"),
])
merge_or_add("Maciej", "Ruczyński", "Ruczyński, Maciej Ruczyński", "Kraśnik / Brama Lubelska", "sławetny, rajca stary kraśnicki, sprzedający", [
    w(157, 1731, "sprzedający domek z ogródkiem za Bramą Lubelską Matyjaszowi Latoszewiczowi za 94 zł", "Rezygnacja domku"),
])
merge_or_add("Matyjasz", "Latoszewicz", "Latoszewicz, Matyjasz Latoszewicz", "Kraśnik / Brama Lubelska", "uczciwy, nabywca", [
    w(157, 1731, "nabywca domku z ogródkiem za Bramą Lubelską za 94 zł", "Rezygnacja domku"),
])
merge_or_add("Katarzyna", "Piechowiczówna", "Piechowiczówna, Katarzyna Piechowiczówna", "Kraśnik / Brama Lubelska", "żona Matyjasza Latoszewicza", [
    w(157, 1731, "współnabywczyni domku z ogródkiem za Bramą Lubelską za 94 zł", "Rezygnacja domku"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz", "Kraśnik", "ławnik kraśnicki", [
    w(157, 1731, "ławnik przy intromisji domku Macieja Ruczyńskiego", "Rezygnacja domku"),
    w(164, 1731, "ławnik przy intromisji domostwa Hercka Eliaszowica", "Dokończenie intromisji"),
    w(174, 1732, "ławnik przy intromisji ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Chaja", "Toruchowa", "Toruchowa, Chaja Toruchowa", "Kraśnik", "niewierna, wdowa, obywatelka kraśnicka, aktorka", [
    w(158, 1731, "aktorka w sporze z Oszyją Moszkowicem o membran na 210 zł", "Dekret komisarski"),
    w(159, 1731, "zobowiązana do dopłaty 97 zł 20 gr Oszyi Moszkowicowi", "Dekret komisarski"),
    w(164, 1731, "właścicielka domu sąsiedniego przy domostwie Hercka Eliaszowica", "Dokończenie intromisji"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik / Zamość", "komisarz i ekonom generalny", [
    w(159, 1731, "wydający dekret o pogłówne na taryfę 1676 (201 katolików, 126 Żydów)", "Dekret o pogłówne"),
    w(160, 1731, "wydający rozporządzenie o domu ratusznym i domu Maiewskiego na Ratusz", "Konsens na Ratusz"),
    w(163, 1731, "ekonom generalny zlecający intromisję Hercka Eliaszowica", "Intromisja domostwa"),
    w(173, 1732, "ekonom generalny zlecający pomiar placu Eliasza Moszkowica", "Pomiar placu"),
])
merge_or_add("Jan", "Kołtowicz", "Kołtowicz, Jan Kołtowicz [? / Kochowski]", "Kraśnik", "podpisujący dekret", [
    w(160, 1731, "podpisujący dekret o pogłówne i szarwarki", "Dekret o pogłówne"),
])
merge_or_add("Michał Zdzisław", "Zamoyski", "Zamoyski, Michał Zdzisław Zamoyski", "Zamość / Kraśnik", "Ordynat Zamoyski, Łowczy Koronny", [
    w(160, 1731, "nadający konsens na domostwo ratuszne i Ratusz w Rynku (22 XI 1731)", "Konsens na Ratusz"),
    w(163, 1731, "Ordynat zlecający intromisję Herckowi Eliaszowicowi", "Intromisja domostwa"),
])
merge_or_add("Gabryel", "Maiewski", "Maiewski, Gabryel Maiewski", "Kraśnik / Rynek", "obywatel kraśnicki", [
    w(160, 1731, "właściciel domu w Rynku przeznaczonego na Ratusz Kraśnicki", "Konsens na Ratusz"),
    w(163, 1731, "spłacony przez Synagogę Kraśnicką za dom przekazany na Ratusz", "Intromisja domostwa"),
])
merge_or_add("Herszek", "Eliaszowic", "Eliaszowic, Herszek Eliaszowic, Hercek Eliaszowic", "Kraśnik", "niewierny, nabywca domostwa za Ratuszem i ogródka", [
    w(160, 1731, "odbiorca konsensu ordynata na domostwo ratuszne", "Konsens na Ratusz"),
    w(163, 1731, "wprowadzony w intromisję domostwa za Ratuszem z żoną Basią", "Intromisja domostwa"),
    w(164, 1731, "nabywca domostwa z kramnicą między domem Toruchowej a węgłem Judy Berkowica", "Dokończenie intromisji"),
    w(172, 1732, "nabywca ogródka Paigkowskiego przy murze za 15 zł", "Rezygnacja ogródka"),
])

# #161–#165
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik / Piasek", "sławetny, przedmieszczanin, testator, ławnik", [
    w(161, 1731, "testator z 20 II 1731 zapisujący żonie Agnieszce ćwierć roli i domostwo", "Testament"),
    w(162, 1731, "zapisujący majątek dzieciom szwagra Wojciecha Troyczaka po śmierci swojej i żony", "Dokończenie testamentu"),
    w(163, 1731, "zatwierdzający kodycyl z 23 XI 1731", "Dokończenie testamentu"),
    w(174, 1732, "ławnik przy intromisji ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Agnieszka", "Troyczakówna", "Troyczakówna, Agnieszka Troyczakówna", "Kraśnik / Piasek", "żona Jakuba Zyski", [
    w(161, 1731, "obdarowana dożywociem na ćwierci roli i domostwie", "Testament"),
    w(162, 1731, "współtestatorka podpisana znakiem krzyża", "Dokończenie testamentu"),
])
merge_or_add("Stanisław", "Zysko", "Zysko, Stanisław Zysko", "Kraśnik", "nieboszczyk, brat Jakuba Zyski", [
    w(161, 1731, "były współwłaściciel drugiej ćwierci roli", "Testament"),
])
merge_or_add("Katarzyna", "N. (siostra Jakuba Zyski)", "Katarzyna", "Kraśnik", "siostra Jakuba Zyski", [
    w(161, 1731, "siostra wywianowana w testamencie Jakuba Zyski", "Testament"),
])
merge_or_add("Paweł", "Rymarz", "Rymarz, Paweł Rymarz", "Kraśnik", "nieboszczyk, dłużnik", [
    w(162, 1731, "dłużnik na 23 zł na kwaterze Łyskowskiej w testamencie Zyski", "Dokończenie testamentu"),
])
merge_or_add("Lachman", "Słomowic", "Słomowic, Lachman Słomowic", "Kraśnik", "niewierny, wierzyciel, rozjemca", [
    w(162, 1731, "wierzyciel na 7 zł 10 gr w testamencie Jakuba Zyski", "Dokończenie testamentu"),
    w(167, 1732, "rozjemca z strony Wulfa Mendlowicza w kompromisie żydowskim", "Dokończenie kompromisu"),
])
merge_or_add("N.", "Rochla (wierzycielka Zyski)", "Rochla", "Kraśnik", "niewierna, wierzycielka", [
    w(162, 1731, "wierzycielka na 20 zł za miód rozlany w testamencie Zyski", "Dokończenie testamentu"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik", "uczciwy, opiekun testamentu", [
    w(162, 1731, "opiekun testamentu Jakuba Zyski", "Dokończenie testamentu"),
])
merge_or_add("Bartosz", "Bradkowski", "Bradkowski, Bartosz Bradkowski", "Kraśnik", "uczciwy, opiekun testamentu", [
    w(162, 1731, "opiekun testamentu Jakuba Zyski", "Dokończenie testamentu"),
])
merge_or_add("Jan", "Czelej", "Czelej, Jan Czelej", "Kraśnik / Piasek", "uczciwy, opiekun żony Zyski", [
    w(162, 1731, "wyznaczony na opiekuna Agnieszki Zyskowej", "Dokończenie testamentu"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołaj Biegaj", "Kraśnik", "uczciwy, opiekun żony Zyski", [
    w(162, 1731, "wyznaczony na opiekuna Agnieszki Zyskowej", "Dokończenie testamentu"),
])
merge_or_add("Wojciech", "Troyczak", "Troyczak, Wojciech Troyczak", "Kraśnik", "brat żony Jakuba Zyski", [
    w(162, 1731, "ojciec trojga dzieci wychowanych przez Jakuba Zyskę", "Dokończenie testamentu"),
])
merge_or_add("Basia", "Lewkowiczówna", "Lewkowiczówna, Basia Lewkowiczówna", "Kraśnik", "niewierna, żona Hercka Eliaszowica", [
    w(163, 1731, "współodbiorczyni domostwa za Ratuszem", "Intromisja domostwa"),
    w(164, 1731, "współodbiorczyni intromisji domostwa przy ulicy do fary", "Dokończenie intromisji"),
    w(172, 1732, "współnabywczyni ogródka Paigkowskiego przy murze za 15 zł", "Rezygnacja ogródka"),
])
merge_or_add("Juda", "Berkowic", "Berkowic, Juda Berkowic", "Kraśnik", "niewierny, sąsiad za Ratuszem", [
    w(164, 1731, "właściciel domu sąsiedniego przy placu Hercka Eliaszowica", "Dokończenie intromisji"),
])
merge_or_add("Lewek", "Biały", "Biały, Lewek Biały", "Kraśnik", "niewierny, nabywca z 1709 r.", [
    w(165, 1731, "nabywca dwóch miejsc w bóżnicy od Ayzyka w 1709 r.", "Kwitacja z bóżnicy"),
])
merge_or_add("Izrael", "Melichowic", "Melichowic, Izrael Melichowic", "Kraśnik", "niewierny, nabywca ławek", [
    w(165, 1731, "nabywca dwóch miejsc w bóżnicy od Lewka Białego", "Kwitacja z bóżnicy"),
])
merge_or_add("Sara", "Wigdorowiczówna", "Wigdorowiczówna, Sara Wigdorowiczówna", "Kraśnik", "niewierna, żona Izraela Melichowica", [
    w(165, 1731, "skwitowana przez Leybusia Ayzykowicza z pretensji do dwóch ławek w bóżnicy", "Kwitacja z bóżnicy"),
    w(166, 1731, "utwierdzona w spokojnym posiadaniu ławek", "Dokończenie kwitacji"),
])

# #166–#170
merge_or_add("Wulf", "Mendlowicz", "Mendlowicz, Wulf Mendlowicz", "Kraśnik", "niewierny, szwagier", [
    w(166, 1732, "strona kompromisu z Maryanką Szymonową o zapis po Mendlu i 80 zł", "Kompromis żydowski"),
    w(167, 1732, "zrzekający się wszelkich pretensji do Maryanki i jej syna Moszka", "Dokończenie kompromisu"),
    w(168, 1732, "zobowiązany wydać dekret na plac pusty Pinkwasa Dawidowicza", "Dokończenie kompromisu"),
])
merge_or_add("Mendel", "N. (ojciec Wulfa)", "Mendel", "Kraśnik", "nieboszczyk", [
    w(166, 1732, "ojciec wymieniony w kompromisie o podział majątku", "Kompromis żydowski"),
])
merge_or_add("Maryanka", "Szymonowa", "Szymonowa, Maryanka Szymonowa", "Kraśnik", "niewierna, wdowa", [
    w(166, 1732, "strona kompromisu z szwagrem Wulfem Mendlowiczem", "Kompromis żydowski"),
    w(167, 1732, "utwierdzona w posiadaniu domostwa, winiarni i miejsc w bóżnicy", "Dokończenie kompromisu"),
])
merge_or_add("Moszek", "N. (syn Maryanki Szymonowej)", "Moszek", "Kraśnik", "niewierny, syn Maryanki Szymonowej", [
    w(166, 1732, "strona kompromisu z wujem Wulfem Mendlowiczem", "Kompromis żydowski"),
    w(167, 1732, "utwierdzony z matką w posiadaniu majątku", "Dokończenie kompromisu"),
    w(168, 1732, "odbiorca dekretu na plac pusty od Wulfa", "Dokończenie kompromisu"),
])
merge_or_add("Majer", "Moszkowic", "Moszkowic, Majer Moszkowic", "Kraśnik", "niewierny, rozjemca Maryanki", [
    w(167, 1732, "rozjemca z strony Maryanki Szymonowej w kompromisie z Wulfem", "Dokończenie kompromisu"),
])
merge_or_add("Pinkwas", "Szmulowicz", "Szmulowicz, Pinkwas Szmulowicz", "Kraśnik", "niewierny, mediator", [
    w(167, 1732, "mediator godzący Wulfa Mendlowicza z Maryanką Szymonową", "Dokończenie kompromisu"),
])
merge_or_add("Berek", "Moskowicz", "Moskowicz, Berek Moskowicz", "Kraśnik", "niewierny, teść Moyżesza Abramowicza", [
    w(168, 1732, "zeznający dług 500 zł wobec zięcia Moyżesza Abramowicza", "Zapis w bóżnicy"),
    w(169, 1732, "zapisujący zięciowi miejsca w Bóżnicy Kraśnickiej", "Dokończenie zapisu"),
])
merge_or_add("Rochla", "Faywłowiczówna", "Faywłowiczówna, Rochla Faywłowiczówna", "Kraśnik", "niewierna, żona Berka Moskowicza", [
    w(168, 1732, "współzeznająca dług 500 zł wobec zięcia Moyżesza Abramowicza", "Zapis w bóżnicy"),
    w(169, 1732, "współzapisująca zięciowi miejsca w Bóżnicy Kraśnickiej", "Dokończenie zapisu"),
])
merge_or_add("Moyżesz", "Abramowicz", "Abramowicz, Moyżesz Abramowicz", "Kraśnik", "niewierny, zięć Berka Moskowicza", [
    w(168, 1732, "zięć otrzymujący zapis miejsc w Bóżnicy za 500 zł nakładów", "Zapis w bóżnicy"),
    w(169, 1732, "utwierdzony w posiadaniu miejsc w Bóżnicy Kraśnickiej", "Dokończenie zapisu"),
])
merge_or_add("Sara", "Berkowiczówna", "Berkowiczówna, Sara Berkowiczówna", "Kraśnik", "niewierna, córka Berka, żona Moyżesza", [
    w(168, 1732, "córka wspomagająca rodziców z mężem Moyżeszem Abramowiczem", "Zapis w bóżnicy"),
])
merge_or_add("Moszek", "Korzennik", "Korzennik, Moszek Korzennik", "Kraśnik", "niewierny, wierzyciel", [
    w(168, 1732, "odbiorca 300 zł za wykupione miejsca w Bóżnicy", "Zapis w bóżnicy"),
])
merge_or_add("Mosiek", "Ickowicz", "Ickowicz, Mosiek Ickowicz", "Kraśnik", "niewierny, obywatel kraśnicki", [
    w(170, 1732, "aprobujący sprzedaż dwóch ławek po Szmulu Moszkowiczu Moszkowi Eliaszowicowi", "Aprobata ławek"),
])
merge_or_add("Zelman", "Leybowicz", "Leybowicz, Zelman Leybowicz", "Kraśnik", "niewierny, obywatel kraśnicki", [
    w(170, 1732, "aprobujący sprzedaż dwóch ławek po Szmulu Moszkowiczu", "Aprobata ławek"),
])
merge_or_add("Marek", "Iłotowicz", "Iłotowicz, Marek Iłotowicz [? / Hotowicz]", "Kraśnik", "niewierny, obywatel kraśnicki", [
    w(170, 1732, "aprobujący sprzedaż dwóch ławek po Szmulu Moszkowiczu", "Aprobata ławek"),
])
merge_or_add("Szmul", "Moszkowicz", "Moszkowicz, Szmul Moszkowicz", "Kraśnik", "nieboszczyk, ojciec Mirlle i Chasi", [
    w(170, 1732, "były właściciel dwóch ławek w Bóżnicy Kraśnickiej", "Aprobata ławek"),
])
merge_or_add("Mirlle", "Szmulówna", "Mirlle", "Kraśnik", "żona jednego z zeznających", [
    w(170, 1732, "córka Szmula Moszkowicza wymieniona przy sprzedaży ławek", "Aprobata ławek"),
])
merge_or_add("Chasia", "Szmulówna", "Chasia", "Kraśnik", "siostra Mirlle", [
    w(170, 1732, "córka Szmula Moszkowicza wymieniona przy sprzedaży ławek", "Aprobata ławek"),
])
merge_or_add("Moszek", "Eliaszowic", "Eliaszowic, Moszek Eliaszowic", "Stróża / Kraśnik", "niewierny, arendarz stróski, nabywca ławek", [
    w(170, 1732, "nabywca dwóch ławek w Bóżnicy po Szmulu Moszkowiczu", "Aprobata ławek"),
    w(171, 1732, "utwierdzony z żoną Hodyśką Wulwówną w posiadaniu dwóch ławek", "Dokończenie aprobaty"),
])

# #171–#175
merge_or_add("Hodyśka", "Wulwówna", "Wulwówna, Hodyśka Wulwówna", "Stróża / Kraśnik", "niewierna, żona Moszka Eliaszowica", [
    w(171, 1732, "współnabywczyni dwóch ławek w Bóżnicy Kraśnickiej", "Dokończenie aprobaty"),
])
merge_or_add("Regina", "Kaczorkowiczówna", "Kaczorkowiczówna, Regina Kaczorkowiczówna", "Kraśnik", "wdowa po Jakubie Wójciku, sprzedająca", [
    w(171, 1732, "zeznająca sprzedaż ogródka przy murze", "Rezygnacja ogródka"),
    w(172, 1732, "sprzedająca ogródek Paigkowski Herckowi Eliaszowicowi za 15 zł", "Rezygnacja ogródka"),
])
merge_or_add("Jakub", "Wójcik", "Wójcik, Jakub Wójcik", "Kraśnik", "nieboszczyk, kucharz klasztorny", [
    w(171, 1732, "zmarły mąż Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
])
merge_or_add("Franciszek", "Lorenycki", "Lorenycki, Franciszek Lorenycki [? / Lorenscki]", "Kraśnik", "sławetny, ławnik kraśnicki", [
    w(172, 1732, "ławnik przy intromisji ogródka Reginy Kaczorkowiczówny", "Rezygnacja ogródka"),
])
merge_or_add("Eliasz", "Moszkowic", "Moszkowic, Eliasz Moszkowic", "Kraśnik", "niewierny, obywatel kraśnicki, nabywca", [
    w(172, 1732, "okazujący konsens Wojewody Smoleńskiego na plac", "Konsens na plac"),
    w(173, 1732, "nabywca domku od Izraela Noszyna za 260 zł z przydanym placem", "Pomiar placu"),
    w(174, 1732, "sąsiad ogrodu Jaroszewej Chudzikowej", "Rezygnacja ogrodu"),
])
merge_or_add("Chaia", "Jakubowa", "Jakubowa, Chaia Jakubowa", "Kraśnik", "niewierna, żona Eliasza Moszkowica", [
    w(172, 1732, "współokazująca konsens na plac", "Konsens na plac"),
    w(173, 1732, "współnabywczyni domku od Izraela Noszyna za 260 zł", "Pomiar placu"),
])
merge_or_add("Izrael", "Noszyn", "Noszyn, Izrael Noszyn [? / Nofsyn]", "Kraśnik", "niewierny, sprzedający domek", [
    w(173, 1732, "sprzedający domek Eliaszowi Moszkowicowi za 260 zł", "Pomiar placu"),
])
merge_or_add("Sara", "Majerówna", "Majerówna, Sara Majerówna", "Kraśnik", "niewierna, żona Izraela Noszyna", [
    w(173, 1732, "współsprzedająca domek Eliaszowi Moszkowicowi za 260 zł", "Pomiar placu"),
])
merge_or_add("Jaroszewa", "Chudzikowa", "Chudzikowa, Jaroszewa Chudzikowa, Boroniówna", "Kraśnik", "uczciwa, wdowa z domu Boroniówna, sprzedająca", [
    w(174, 1732, "sprzedająca ogród Oszyi Moszkowicowi za dług żyta (30 zł)", "Rezygnacja ogrodu"),
])
merge_or_add("Rochla", "Ayzykowska", "Ayzykowska, Rochla Ayzykowska, Rochla Ayzykowówna", "Kraśnik", "niewierna, żona Oszyi Moszkowica", [
    w(174, 1732, "współnabywczyni ogrodu Jaroszewej Chudzikowej za 30 zł", "Rezygnacja ogrodu"),
])
merge_or_add("Perec", "Boruchowicz", "Boruchowicz, Perec Boruchowicz", "Kraśnik", "starozakonny, brat Leybusia", [
    w(175, 1732, "rezygnujący z miejsc w Bóżnicy Kraśnickiej na rzecz Oszyi Moszkowica", "Zamiana ławek"),
])
merge_or_add("Leybus", "Boruchowicz", "Boruchowicz, Leybus Boruchowicz", "Kraśnik", "starozakonny, brat Pereca", [
    w(175, 1732, "współrezygnujący z miejsc w Bóżnicy na rzecz Oszyi Moszkowica (z zachowaniem 3 ćwierci łokcia)", "Zamiana ławek"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part7.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part7.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part7.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part7.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
