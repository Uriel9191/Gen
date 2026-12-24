#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 (skany #1-#100) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part3.json z wpisami ze skanów #76-#100,
tworzy gen_data_j29_part4.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part3.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1722")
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


# #76–#80
merge_or_add("Bartłomiej", "Piasecki", "Piasecki, Bartłomiej Piasecki", "Kraśnik / Podlesie", "mieszczanin, nabywca", [
    w(77, 1719, "nabywca działki na Podlesiu od Matyjasza Piaseckiego za 23 zł", "Oblata sprzedaży"),
])
merge_or_add("Agnieszka", "Tokarzówna", "Tokarzówna, Agnieszka Tokarzówna", "Kraśnik / Podlesie", "żona Bartłomieja Piaseckiego", [
    w(77, 1719, "współnabywczyni działki na Podlesiu za 23 zł", "Oblata sprzedaży"),
])
merge_or_add("Bartłomiej", "Kłopot", "Kłopot, Bartholomaeus Kłopot, Bartłomiej Kłopot", "Sulów", "pracowity", [
    w(77, 1719, "protestujący o 1,5 korca tatarki z 1718 r.", "Protestacja"),
])
merge_or_add("Marianna", "Zyskowa", "Zyskowa, Marianna Zyskowa", "Kraśnik", "żona Kazimierza Zyski", [
    w(77, 1719, "pozwana o spłatę po pierwszym mężu Bartłomieju Zielianku", "Spłata braterska"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik / Zarzecze", "przedmieszczanin, poręczyciel", [
    w(78, 1719, "poręczający za osiadanie Kazimierza Zyski na Zarzeczu", "Poręczenie"),
])
merge_or_add("Jan", "Orzekiewicz", "Orzekiewicz, Jan Orzekiewicz", "Kraśnik", "nieboszczyk, sąsiad", [
    w(78, 1719, "właściciel sąsiedniej miedzy przy działce Piaseckich", "Sprzedaż działki"),
])
merge_or_add("Helena", "Bielińska", "Bielińska, Helena Bielińska", "Kraśnik", "żona Michała Żmiendzy", [
    w(78, 1719, "współnabywczyni działki po Wojciechu Piaseckim za 124 zł", "Sprzedaż działki"),
])
merge_or_add("Kazimierz", "Potokowicz", "Potokowicz, Kazimierz Potokowicz", "Kraśnik", "sławetny, wójt/ławnik", [
    w(79, 1719, "deputowany do intromisji działki Michała Żmiendzy", "Intromisja działki"),
])
merge_or_add("Szymon", "Dąbek", "Dąbek, Szymon Dąbek", "Kraśnik / Podlesie", "wójt podleski", [
    w(79, 1719, "wójt podleski przy intromisji działki Michała Żmiendzy", "Intromisja działki"),
])
merge_or_add("Szymon", "Mogielak", "Mogielak, Szymon Mogielak", "Kraśnik", "sługa miejski", [
    w(79, 1719, "sługa miejski obwołujący intromisję działki M. Żmiendzy", "Intromisja działki"),
    w(82, 1719, "sługa miejski obwołujący intromisję domu żydowskiego w Rynku", "Sprzedaż domu"),
])
merge_or_add("Katarzyna", "Lisowa", "Lisowa, Katarzyna Lisowa", "Kraśnik / Góry", "wdowa po Jakubie Lisie", [
    w(79, 1719, "sprzedająca stajkę roli na Górach za 40 zł", "Sprzedaż roli"),
])
merge_or_add("Jakub", "Lis", "Lis, Jakub Lis", "Kraśnik / Góry", "nieboszczyk", [
    w(79, 1719, "zmarły mąż Katarzyny Lisowej", "Sprzedaż roli"),
])
merge_or_add("Katarzyna", "Lisówna", "Lisówna, Katarzyna Lisówna", "Kraśnik / Góry", "córka Jakuba i Katarzyny", [
    w(79, 1719, "współsprzedająca stajkę roli na Górach", "Sprzedaż roli"),
])
merge_or_add("Kasper", "Matwiejek", "Matwiejek, Kasper Matwiejek", "Kraśnik / Góry", "zięć Katarzyny Lisowej", [
    w(79, 1719, "mąż Katarzyny Lisówny sprzedający rolę na Górach", "Sprzedaż roli"),
])
merge_or_add("Jan", "Zbałkowski", "Zbałkowski, Jan Zbałkowski", "Kraśnik / Góry", "nieboszczyk, sąsiad", [
    w(79, 1719, "właściciel sąsiedniej miedzy na Górach", "Sprzedaż roli"),
])
merge_or_add("Jan", "Turowski", "Turowski, Jan Turowski", "Kraśnik / Góry", "sąsiad", [
    w(79, 1719, "właściciel sąsiedniej miedzy na Górach", "Sprzedaż roli"),
])
merge_or_add("Katarzyna", "Giżyńska", "Giżyńska, Katarzyna Giżyńska", "Kraśnik", "nabywczyni", [
    w(79, 1719, "nabywczyni stajki roli na Górach za 40 zł", "Sprzedaż roli"),
    w(80, 1719, "odbiorczyni intromisji stajki roli na Górach", "Intromisja roli"),
])
merge_or_add("Matyjasz", "Zagojski", "Zagojski, Matyasz Zagojski, Maciej Zagojski", "Kraśnik", "ławnik, burmistrz", [
    w(80, 1719, "ławnik przy intromisji roli K. Giżyńskiej", "Intromisja roli"),
    w(84, 1719, "ławnik przy intromisji ogrodu Wilka i placu Żmiendzy", "Intromisja / Sprzedaż"),
    w(89, 1720, "ławnik przy intromisji chałupy J. Latoskowica", "Sprzedaż chałupy"),
    w(90, 1720, "ławnik przy intromisji chałupy po A. Petrykowskim", "Sprzedaż chałupy"),
    w(91, 1721, "ławnik przy intromisji placu Lejbusia Jakobowica", "Sprzedaż placu"),
    w(94, 1721, "burmistrz przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
])
merge_or_add("Wawrzyniecowa Wiatrakowa", "Głowacka", "Głowacka, Wiatrakowa, Wawrzyniecowa Wiatrakowa", "Kraśnik", "żona Adama Głowackiego, wdowa po W. Wiatraku", [
    w(80, 1719, "pozwana w sprawie sukcesji po Wawrzyńcu Wiatraku", "Spór o sukcesję"),
])

# #81–#85
merge_or_add("Jakub", "Barankowicz", "Barankowicz, Jakub Barankowicz", "Kraśnik / Podlesie", "pozwany", [
    w(81, 1719, "pozwany przez Jędrzeja Bogutę o ogród i łąkę po Dziubałowej", "Spór o ogród"),
])
merge_or_add("Dziubałowa", "Nieboszczka (z fol. 38v)", "Dziubałowa", "Kraśnik / Podlesie", "nieboszczka", [
    w(81, 1719, "dawna właścicielka ogrodu i łąki na Podlesiu", "Spór o ogród"),
])
merge_or_add("Szymon", "Lewkowic", "Lewkowic, Szymon Lewkowic", "Kraśnik", "mieszczanin (Żyd)", [
    w(82, 1719, "sprzedający dom murowany w Rynku za 700 zł", "Sprzedaż domu"),
])
merge_or_add("Józef", "Lewkowic", "Lewkowic, Józef Lewkowic", "Kraśnik", "ojciec Szymona (Żyd)", [
    w(82, 1719, "wzmiankowany przy sprzedaży domu w Rynku", "Sprzedaż domu"),
])
merge_or_add("Ruchama", "Michalowa", "Michalowa, Ruchama Michalowa", "Kraśnik", "żona Szymona Lewkowica (Żydówka)", [
    w(82, 1719, "współsprzedająca dom murowany w Rynku za 700 zł", "Sprzedaż domu"),
])
merge_or_add("Berek", "Falikowic", "Falikowic, Berek Falikowic", "Kraśnik", "szwagier Szymona Lewkowica (Żyd)", [
    w(82, 1719, "spłacony kwotą 80 zł przy sprzedaży domu w Rynku", "Sprzedaż domu"),
])
merge_or_add("Moszek", "Jakubowicz", "Jakubowicz, Moszek Jakubowicz", "Kraśnik", "nabywca (Żyd)", [
    w(82, 1719, "nabywca domu murowanego w Rynku za 700 zł", "Sprzedaż domu"),
])
merge_or_add("Raiza", "Moszkowiczowa", "Moszkowiczowa, Raiza Moszkowiczowa", "Kraśnik", "żona Moszka Jakubowicza (Żydówka)", [
    w(82, 1719, "współnabywczyni domu w Rynku za 700 zł", "Sprzedaż domu"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzej Boguta", "Kraśnik", "mieszczanin, sprzedający", [
    w(82, 1719, "sprzedający chałupę z ogrodem Ruchli Soleckiej za 55 zł", "Sprzedaż chałupy"),
    w(83, 1719, "zakończenie aktu sprzedaży chałupy Ruchli Soleckiej", "Sprzedaż chałupy"),
])
merge_or_add("Jadwiga", "Działkówna", "Działkówna, Jadwiga Działkówna", "Kraśnik", "żona Andrzeja Boguty", [
    w(82, 1719, "współsprzedająca chałupę z ogrodem za 55 zł", "Sprzedaż chałupy"),
    w(83, 1719, "współsprzedająca chałupę Ruchli Soleckiej", "Sprzedaż chałupy"),
])
merge_or_add("Ruchla", "Solecka", "Solecka, Ruchla Solecka", "Kraśnik", "nabywczyni (Żydówka)", [
    w(83, 1719, "nabywczyni chałupy i ogrodu od Bogutów za 55 zł", "Sprzedaż chałupy"),
])
merge_or_add("Wawrzyniec", "Roszkowski", "Roszkowski, Wawrzyniec Roszkowski", "Kraśnik", "ławnik kraśnicki", [
    w(83, 1719, "ławnik przy intromisji chałupy Ruchli Soleckiej", "Sprzedaż chałupy"),
])
merge_or_add("Helena", "Świńska", "Świńska, Helena Świńska", "Kraśnik", "żona Michała Żmiendzy", [
    w(83, 1719, "współsprzedająca ogród ze stodołką Józefowi Wilkowi za 165 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Wojciech", "Zięba", "Zięba, Wojciech Zięba", "Kraśnik / Podlesie", "sąsiad", [
    w(83, 1719, "właściciel sąsiedniego ogrodu na drodze ku Podlesiu", "Sprzedaż ogrodu"),
])
merge_or_add("Marianna", "Wilkowa", "Wilkowa, Marianna Wilkowa", "Kraśnik", "żona Józefa Wilka", [
    w(83, 1719, "współnabywczyni ogrodu ze stodołką za 165 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Erka", "Moszkowicz", "Moszkowicz, Erka Moszkowicz", "Kraśnik", "starzec, sąsiad (Żyd)", [
    w(84, 1719, "właściciel sąsiedniego placu przy Bramie Lubelskiej", "Sprzedaż placu"),
])
merge_or_add("Lejbuś", "Zięć", "Zięć, Lejbuś Zięć", "Kraśnik", "sąsiad (Żyd)", [
    w(84, 1719, "właściciel sąsiedniego placu przy Bramie Lubelskiej", "Sprzedaż placu"),
])
merge_or_add("Eliasz", "Cymbaliński", "Cymbaliński, Eliasz Cymbaliński", "Kraśnik", "sąsiad (Żyd)", [
    w(84, 1719, "właściciel sąsiedniego placu przy Bramie Lubelskiej", "Sprzedaż placu"),
])
merge_or_add("Lejba", "Ickowic", "Ickowic, Lejba Ickowic", "Kraśnik", "nabywca (Żyd)", [
    w(84, 1719, "nabywca placu ze sklepami po Janie i Agnieszce Żmiendzach za 90 zł", "Sprzedaż placu"),
])
merge_or_add("Stanisław", "Olecki", "Olecki, Stanisław Olecki", "Kraśnik", "wójt / rezydent kraśnicki", [
    w(84, 1719, "deputowany do intromisji placu Lejby Ickowica", "Sprzedaż placu"),
])
merge_or_add("Jakub", "Wojcikiewicz", "Wojcikiewicz, Jakub Wojcikiewicz", "Kraśnik", "sprzedający", [
    w(85, 1720, "sprzedający plac Szymonowi Frankiewiczowi za 20 zł", "Sprzedaż placu"),
])
merge_or_add("Regina", "Kucówna", "Kucówna, Regina Kucówna", "Kraśnik", "żona Jakuba Wojcikiewicza", [
    w(85, 1720, "współsprzedająca plac za 20 zł", "Sprzedaż placu"),
])
merge_or_add("Anna", "Opatowska (Potoczna)", "Opatowska, Anna Opatowska, Anna Potoczna", "Kraśnik", "żona Wojciecha Potocznego, testatorka", [
    w(85, 1720, "spisująca testament w domu Wojciecha Potocznego", "Testament"),
    w(86, 1720, "zapisująca 29 zł na mszę św., męża i brata Kazimierza", "Testament"),
])
merge_or_add("Wojciech", "Potoczny", "Potoczny, Wojciech Potoczny", "Kraśnik", "mąż Anny Opatowskiej", [
    w(85, 1720, "gospodarz domu przy testamencie żony Anny", "Testament"),
    w(86, 1720, "odbiorca połowy legatu 29 zł i krowy po żonie", "Testament"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(85, 1720, "burmistrz delegowany do testamentu Anny Potocznej", "Testament"),
    w(91, 1721, "burmistrz przy intromisji placu Samuela Kopłowica", "Intromisja placu"),
    w(94, 1721, "burmistrz przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(97, 1722, "burmistrz przy sprzedaży roli Mazurków", "Sprzedaż roli"),
    w(98, 1722, "burmistrz przy sprzedaży roli Tokarzówien", "Sprzedaż roli"),
])

# #86–#90
merge_or_add("Kazimierz", "Brat Anny Potocznej", "Kazimierz", "Kraśnik", "brat Anny Opatowskiej Potocznej", [
    w(86, 1720, "spadkobierca drugiej połowy legatu 29 zł w testamencie siostry", "Testament"),
])
merge_or_add("Jan", "Piecerz Kowal", "Piecerz Kowal, Jan Piecerz Kowal", "Kraśnik", "nieboszczyk, kowal", [
    w(86, 1720, "zmarły właściciel pustej chałupki przy murze klasztornym", "Sprzedaż chałupy"),
])
merge_or_add("Łukasz", "Piwowar", "Piwowar, Łukasz Piwowar", "Kraśnik", "nabywca", [
    w(86, 1720, "nabywca pustej chałupki po Janie Kowalu za 22 zł", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Piwowarowa", "Piwowarowa, Marianna Piwowarowa", "Kraśnik", "żona Łukasza Piwowara", [
    w(86, 1720, "współnabywczyni chałupki po Janie Kowalu za 22 zł", "Sprzedaż chałupy"),
])
merge_or_add("Paweł", "Zarzecki", "Zarzecki, Paweł Zarzecki", "Wieś Wyżnica", "pracowity, opiekun", [
    w(87, 1720, "opiekun małoletniej Marianny Opatowskiej przy sprzedaży chałupy", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Opatowska", "Opatowska, Marianna Opatowska", "Kraśnik", "małoletnia córka Stanisława", [
    w(87, 1720, "współsprzedająca chałupę przy Bramie Krakowskiej za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Stanisław", "Opatowski", "Opatowski, Stanisław Opatowski", "Kraśnik", "nieboszczyk", [
    w(87, 1720, "zmarły ojciec Marianny Opatowskiej", "Sprzedaż chałupy"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "sławetny, nabywca", [
    w(87, 1720, "nabywca chałupy przy Bramie Krakowskiej za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Janczarkówna", "Janczarkówna, Marianna Janczarkówna", "Kraśnik", "żona Benedykta Strzałkowskiego", [
    w(87, 1720, "współnabywczyni chałupy przy Bramie Krakowskiej za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Wojciech", "Szukowski", "Szukowski, Wojciech Szukowski, Wójt i Wojciech Szukowski", "Sulinów", "przedstawiciel gromady", [
    w(88, 1722, "obecny w Ratuszu przy wadze kotłów do Wilkołaza", "Waga kotłów"),
])
merge_or_add("Józef", "Latoszkowic", "Latoszkowic, Józef Latoszkowic, Józef Latoskowic", "Kraśnik", "mieszczanin, sprzedający", [
    w(89, 1720, "sprzedający chałupkę na Podwalu Mordkowi Moszkowicowi za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Lejba", "Niewierny (z fol. 48r)", "Lejba", "Kraśnik", "sąsiad (Żyd)", [
    w(100, 1722, "właściciel sąsiedniego placu przy sadku Mrozowskich", "Sprzedaż sadu"),
])
merge_or_add("Matyjasz", "Małczyński", "Małczyński, Matyjasz Małczyński", "Kraśnik", "nieboszczyk, sąsiad", [
    w(89, 1720, "właściciel sąsiedniej miedzy na Podwalu za Bramą Lubelską", "Sprzedaż chałupy"),
])
merge_or_add("Mordko", "Moszkowic", "Moszkowic, Mordko Moszkowic", "Kraśnik", "nabywca (Żyd)", [
    w(89, 1720, "nabywca chałupy Józefa Latoskowica za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Bracha", "Mordkowa", "Mordkowa, Bracha Mordkowa", "Kraśnik", "żona Mordka Moszkowica (Żydówka)", [
    w(89, 1720, "współnabywczyni chałupy za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Petrykowska", "Petrykowska, Marianna Grymuziaka, Marianna Petrykowska", "Kraśnik", "wdowa po Andrzeju Petrykowskim", [
    w(89, 1720, "sprzedająca opustoszałą chałupkę po mężu za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Dawid", "Laszkowic", "Laszkowic, Dawid Laszkowic", "Kraśnik", "nabywca (Żyd)", [
    w(90, 1720, "nabywca chałupki po Andrzeju Petrykowskim za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Estera", "Laszkowicowa", "Laszkowicowa, Estera Laszkowicowa", "Kraśnik", "żona Dawida Laszkowica (Żydówka)", [
    w(90, 1720, "współnabywczyni chałupki za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Lejba", "Herszkowic", "Herszkowic, Lejba Herszkowic", "Kraśnik", "sprzedający (Żyd)", [
    w(90, 1721, "sprzedający plac ze sklepem przy Bramie Lubelskiej za 260 zł", "Sprzedaż placu"),
])
merge_or_add("Hana", "Izraelówna", "Izraelówna, Hana Izraelówna", "Kraśnik", "żona Lejby Herszkowica (Żydówka)", [
    w(90, 1721, "współsprzedająca plac przy Bramie Lubelskiej za 260 zł", "Sprzedaż placu"),
])
merge_or_add("Icko", "Cymbalik", "Cymbalik, Icko Cymbalik", "Kraśnik", "sąsiad (Żyd)", [
    w(90, 1721, "właściciel sąsiedniego placu przy Bramie Lubelskiej", "Sprzedaż placu"),
])
merge_or_add("Samuel", "Kopłowic", "Kopłowic, Samuel Kopłowic", "Kraśnik", "nabywca (Żyd)", [
    w(90, 1721, "nabywca placu i sklepu przy Bramie Lubelskiej za 260 zł", "Sprzedaż placu"),
])
merge_or_add("Chaia", "Szlomówna", "Szlomówna, Chaia Szlomówna", "Kraśnik", "żona Samuela Kopłowica (Żydówka)", [
    w(90, 1721, "współnabywczyni placu za 260 zł", "Sprzedaż placu"),
])

# #91–#95
merge_or_add("Tomasz", "Żyrawski", "Żyrawski, Tomasz Żyrawski", "Kraśnik", "szwagier Andrzeja Sadowskiego", [
    w(91, 1721, "współsprzedający plac narożny w Rynku za 85 zł", "Sprzedaż placu"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "szwagier Tomasza Żyrawskiego", [
    w(91, 1721, "współsprzedający plac narożny w Rynku za 85 zł", "Sprzedaż placu"),
])
merge_or_add("Icko", "Jarosławski", "Jarosławski, Icko Jarosławski", "Kraśnik", "sąsiad w Rynku (Żyd)", [
    w(91, 1721, "właściciel sąsiedniego placu w Rynku", "Sprzedaż placu"),
])
merge_or_add("Lejbuś", "Jakobowic", "Jakobowic, Lejbuś Jakobowic", "Kraśnik", "nabywca (Żyd)", [
    w(91, 1721, "nabywca placu narożnego w Rynku za 85 zł", "Sprzedaż placu"),
])
merge_or_add("Hestera", "Żona Lejbusia", "Hestera", "Kraśnik", "żona Lejbusia Jakobowica (Żydówka)", [
    w(91, 1721, "współnabywczyni placu narożnego w Rynku za 85 zł", "Sprzedaż placu"),
])
merge_or_add("Bogusław", "Płazowski", "Płazowski, Bogusław Płazowski", "Zamość / Ordynacja", "pisarz prowentowy ordynacji", [
    w(92, 1721, "komisarz prowadzący rejestr długów i gruntów wykupionych", "Rejestr gruntów"),
])
merge_or_add("Andrzej", "Borysowski", "Borysowski, Andrzej Borysowski", "Kraśnik / Ordynacja", "stolnik parnawski, dzierżawca klucza kraśnickiego", [
    w(92, 1721, "dzierżawca obecny przy spisie gruntów wykupionych", "Rejestr gruntów"),
])
merge_or_add("Ludwika", "Zamoyska", "Zamoyska, Ludwika Zamoyska", "Zamość / Ordynacja", "pani ordynatowa", [
    w(92, 1721, "nabywczyni i spłacająca zadłużone grunty miejskie w Kraśniku", "Rejestr gruntów"),
])
merge_or_add("Tomasz", "Kopeć", "Kopeć, Tomasz Kopeć", "Kraśnik / Zarzecze", "mieszczanin", [
    w(92, 1721, "właściciel folwarku na Zarzeczu wykupionego za 1200 zł", "Rejestr gruntów"),
])
merge_or_add("Bartłomiej", "Wilkowski", "Wilkowski, Bartłomiej Wilkowski", "Kraśnik", "mieszczanin", [
    w(92, 1721, "właściciel Sulanka wykupionego za 400 zł", "Rejestr gruntów"),
])
merge_or_add("Jan", "Onofrowicz", "Onofrowicz, Jan Onofrowicz", "Kraśnik", "właściciel kamienicy", [
    w(92, 1721, "właściciel kamienicy Gołowej przejętej za 500 zł", "Rejestr gruntów"),
])
merge_or_add("Jan", "Maronczyk", "Maronczyk, Jan Maronczyk", "Kraśnik", "nieboszczyk", [
    w(93, 1721, "dłużnik na 250 zł z ogrodem i chałupą", "Rejestr gruntów"),
])
merge_or_add("Kazimierz", "Młynarczyk", "Młynarczyk, Kazimierz Młynarczyk", "Kraśnik / Podlesie", "nieboszczyk", [
    w(93, 1721, "dłużnik na 100 zł z ćwiercią roli na Podlesiu", "Rejestr gruntów"),
])
merge_or_add("Sobek", "Gieło", "Gieło, Sobek Gieło", "Kraśnik / Podlesie", "nieboszczyk", [
    w(93, 1721, "dłużnik na 100 zł z niwką i ćwiercią roli na Podlesiu", "Rejestr gruntów"),
])
merge_or_add("Andrzej", "Tokarz", "Tokarz, Andrzej Tokarz", "Kraśnik", "mieszczanin", [
    w(93, 1721, "dłużnik na 120 zł płacący prowizję", "Rejestr gruntów"),
])
merge_or_add("Andrzej", "Kudzik", "Kudzik, Andrzej Kudzik", "Kraśnik", "mieszczanin", [
    w(93, 1721, "dłużnik na 50 zł płacący prowizję", "Rejestr gruntów"),
])
merge_or_add("Matyjasz", "Kudzik", "Kudzik, Matyjasz Kudzik", "Kraśnik", "mieszczanin", [
    w(93, 1721, "dłużnik na 50 zł", "Rejestr gruntów"),
])
merge_or_add("Jan", "Kudzik", "Kudzik, Jan Kudzik", "Kraśnik", "mieszczanin", [
    w(93, 1721, "dłużnik na 50 zł", "Rejestr gruntów"),
])
merge_or_add("Matyjasz", "Piszczoła", "Piszczoła, Matyjasz Piszczoła", "Kraśnik", "nieboszczyk", [
    w(93, 1721, "dłużnik na 200 zł ze spalonym ogrodem", "Rejestr gruntów"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "wójt kraśnicki", [
    w(94, 1721, "wójt przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(95, 1721, "wójt przy intromisji placu Borusza Gerszkowica", "Konsens na plac"),
    w(97, 1722, "nabywca chałupy i roli od Mazurków za 60 zł", "Sprzedaż roli"),
    w(98, 1722, "nabywca ćwierci roli od Tokarzówien za 60 zł", "Sprzedaż roli"),
    w(99, 1722, "nabywca chałupy po Marcinie Grzymale za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Andrzej", "Zagojski", "Zagojski, Andrzej Zagojski", "Kraśnik", "ławnik kraśnicki", [
    w(94, 1721, "ławnik przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
])
merge_or_add("Zofia", "Piotrowczykowa", "Piotrowczykowa, Zofia Piotrowczykowa", "Kraśnik / Podlesie", "żona Szymona Piotrowczyka", [
    w(94, 1721, "współdarująca ogród zięciowi Matyjaszowi Równemu", "Darowizna"),
])
merge_or_add("Matyjasz", "Równy", "Równy, Matyjasz Równy", "Kraśnik / Podlesie", "zięć Szymona Piotrowczyka", [
    w(94, 1721, "obdarowany ogrodem w Rynku Podleskim za dożywotnią opiekę", "Darowizna"),
])
merge_or_add("Eliasz", "Moszkowic", "Moszkowic, Eliasz Moszkowic", "Stróża / Kraśnik", "arendarz stróski (Żyd)", [
    w(94, 1721, "odbiorca konsensu ordynata na plac Żmiendzowski", "Konsens na plac"),
    w(95, 1721, "dokończenie wpisu konsensu na plac Żmiendzowski", "Konsens na plac"),
])
merge_or_add("Borusz", "Gerszkowic", "Gerszkowic, Borusz Gerszkowic", "Kraśnik", "obywatel (Żyd)", [
    w(95, 1721, "odbiorca konsensu ordynata na pusty plac Krawcowski w Rynku", "Konsens na plac"),
])
merge_or_add("Szyfra", "Majerówna", "Majerówna, Szyfra Majerówna", "Kraśnik", "żona Borusza Gerszkowica (Żydówka)", [
    w(95, 1721, "współodbiorczyni konsensu na plac Krawcowski", "Konsens na plac"),
])
merge_or_add("Tomasz", "Pilaszkiewicz", "Pilaszkiewicz, Tomasz Pilaszkiewicz", "Kraśnik", "kowal, sąsiad", [
    w(95, 1721, "właściciel domu obok placu Krawcowskiego w Rynku", "Konsens na plac"),
])

# #96–#100
merge_or_add("Paweł", "Kudrel", "Kudrel, Paweł Kudrel", "Kraśnik / Zarzecze", "przedmieszczanin, sprzedający", [
    w(96, 1722, "sprzedający ćwierć roli na Zarzeczu Józefowi Pazdzikowi za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Szafranek", "Szafranek, Stanisław Szafranek", "Kraśnik / Zarzecze", "nieboszczyk, sąsiad", [
    w(96, 1722, "właściciel sąsiedniej miedzy na Zarzeczu", "Sprzedaż roli"),
])
merge_or_add("Józef", "Pazdzik", "Pazdzik, Józef Pazdzik", "Kraśnik / Zarzecze", "sąsiad, nabywca", [
    w(96, 1722, "nabywca ćwierci roli na Zarzeczu za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Katarzyna", "Pazdzikowa", "Pazdzikowa, Katarzyna Pazdzikowa", "Kraśnik / Zarzecze", "żona Józefa Pazdzika", [
    w(96, 1722, "współnabywczyni ćwierci roli na Zarzeczu za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Jakub", "Dałaj", "Dałaj, Jakub Dałaj", "Kraśnik", "wierzyciel (Żyd)", [
    w(96, 1722, "wierzyciel Pawła Kudrela na 26 zł", "Sprzedaż roli"),
])
merge_or_add("Jan", "Kudrelik", "Kudrelik, Jan Kudrelik", "Kraśnik / Zarzecze", "starszy brat Pawła", [
    w(96, 1722, "uprawniony do spłaty z roli sprzedanej Pazdzikowi", "Sprzedaż roli"),
])
merge_or_add("Sebastian", "Kudrelik", "Kudrelik, Sebastian Kudrelik", "Kraśnik / Zarzecze", "brat Pawła", [
    w(96, 1722, "uprawniony do 10 zł po powrocie do Kraśnika", "Sprzedaż roli"),
])
merge_or_add("Paweł", "Mazurek", "Mazurek, Paweł Mazurek", "Kraśnik / Podlesie", "sprzedający", [
    w(97, 1722, "sprzedający chałupę i ćwierć roli wójtowi A. Wilczyńskiemu za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Zofia", "Kłopotkówna", "Kłopotkówna, Zofia Kłopotkówna", "Kraśnik / Podlesie", "żona Pawła Mazurka", [
    w(97, 1722, "współsprzedająca chałupę i ćwierć roli za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Augustyn", "Kłopotek", "Kłopotek, Augustyn Kłopotek", "Kraśnik / Podlesie", "sąsiad", [
    w(97, 1722, "właściciel sąsiedniej miedzy na Podlesiu", "Sprzedaż roli"),
])
merge_or_add("Marianna", "Bęczkowska", "Bęczkowska, Wilczyńska, Marianna Bęczkowska, Marianna Wilczyńska", "Kraśnik", "żona wójta Adama Wilczyńskiego", [
    w(97, 1722, "współnabywczyni chałupy i roli na Podlesiu za 60 zł", "Sprzedaż roli"),
    w(98, 1722, "współnabywczyni ćwierci roli Tokarzówien za 60 zł", "Sprzedaż roli"),
    w(99, 1722, "współnabywczyni chałupy po Marcinie Grzymale za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Katarzyna", "Tokarzówna", "Tokarzówna, Katarzyna Tokarzówna", "Kraśnik / Podlesie", "córka Stanisława Tokarza, żona M. Grzymały", [
    w(97, 1722, "współsprzedająca ćwierć roli na Podlesiu wójtowi Wilczyńskiemu", "Sprzedaż roli"),
    w(98, 1722, "sprzedająca ćwierć roli za 60 zł", "Sprzedaż roli"),
    w(99, 1722, "współsprzedająca chałupę z mężem Marcinem Grzymałą za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Ewa", "Tokarzówna", "Tokarzówna, Ewa Tokarzówna", "Kraśnik / Podlesie", "córka Stanisława Tokarza", [
    w(97, 1722, "współsprzedająca ćwierć roli na Podlesiu", "Sprzedaż roli"),
    w(98, 1722, "współsprzedająca ćwierć roli za 60 zł", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Tokarz", "Tokarz, Stanisław Tokarz", "Kraśnik / Podlesie", "nieboszczyk", [
    w(97, 1722, "zmarły ojciec Katarzyny i Ewy Tokarzówien", "Sprzedaż roli"),
])
merge_or_add("Marcin", "Grzymała", "Grzymała, Marcin Grzymała", "Kraśnik / Podlesie", "nieboszczyk", [
    w(99, 1722, "zmarły budowniczy i sprzedawca chałupy za 40 zł", "Sprzedaż chałupy"),
])
merge_or_add("Ubaldy", "Jaroszkovic", "Jaroszkovic, Ubaldy Jaroszkovic", "Kraśnik", "nieboszczyk, sąsiad w Rynku", [
    w(99, 1722, "dawny właściciel sąsiedniego domu w Rynku", "Sprzedaż domu"),
])
merge_or_add("Hajzyk", "Szewc", "Szewc, Hajzyk Szewc", "Kraśnik", "szewc, sąsiad (Żyd)", [
    w(99, 1722, "właściciel sąsiedniego domu w Rynku", "Sprzedaż domu"),
])
merge_or_add("Marianna", "Polakówna", "Polakówna, Marianna Polakówna", "Kraśnik", "żona Antoniego Mrozowskiego", [
    w(100, 1722, "współsprzedająca sadek Janowi Chudzikowi za 36 zł", "Sprzedaż sadu"),
])
merge_or_add("Jan", "Mrozowski", "Mrozowski, Jan Mrozowski", "Kraśnik", "nieboszczyk", [
    w(100, 1722, "ojciec Antoniego Mrozowskiego, dawny właściciel sadku", "Sprzedaż sadu"),
])
merge_or_add("Jan", "Chudzik", "Chudzik, Jan Chudzik", "Kraśnik", "nabywca", [
    w(100, 1722, "nabywca sadku od Antoniego Mrozowskiego za 36 zł", "Sprzedaż sadu"),
])
merge_or_add("Katarzyna", "Borowiecówna", "Borowiecówna, Katarzyna Borowiecówna", "Kraśnik", "żona Jana Chudzika", [
    w(100, 1722, "współnabywczyni sadku za 36 zł", "Sprzedaż sadu"),
])

# Dodatkowe wystąpienia osób z Partii 1–3 na skanach #76–#100:
merge_or_add("Józef", "Wilk", "Wilk, Józef Wilk", "Kraśnik", "młynarz podmiejski, rozjemca, nabywca", [
    w(76, 1719, "rozjemca w komplanacji Barankowicza z Piechą", "Komplanacja"),
    w(83, 1719, "nabywca ogrodu ze stodołką od Michała Żmiendzy za 165 zł", "Sprzedaż ogrodu"),
])
merge_or_add("Tomasz", "Tokarz", "Tokarz, Tomasz Tokarz", "Kraśnik / Piaski", "rozjemca", [
    w(76, 1719, "rozjemca w komplanacji Barankowicza z Piechą", "Komplanacja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimierz Barankowicz", "Kraśnik", "strona komplanacji", [
    w(76, 1719, "odbiorca 26 zł od Jana Piechy w komplanacji o krowę", "Komplanacja"),
])
merge_or_add("Jan", "Piecha", "Piecha, Jan Piecha", "Kraśnik", "strona komplanacji", [
    w(76, 1719, "zobowiązany do zapłaty 26 zł Kazimierzowi Barankowiczowi", "Komplanacja"),
])
merge_or_add("Stanisław", "Zielianek", "Zielianek, Stanisław Zielianek", "Kraśnik", "rozjemca, aktor", [
    w(76, 1719, "rozjemca w komplanacji Barankowicza z Piechą", "Komplanacja"),
    w(77, 1719, "aktor przeciw Kazimierzowi Zysce o spłatę 23 zł", "Spłata braterska"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukasz Wójcik", "Kraśnik", "rozjemca, ławnik", [
    w(76, 1719, "rozjemca w komplanacji Barankowicza z Piechą", "Komplanacja"),
    w(96, 1722, "ławnik przy intromisji roli Józefa Pazdzika", "Sprzedaż roli"),
])
merge_or_add("Mateusz", "Piasecki", "Piasecki, Matyjasz Piasecki, Mateusz Piasecki", "Kraśnik / Podlesie", "syn Wojciecha", [
    w(76, 1713, "sprzedający działkę na Podlesiu w oblacie z 1719 r.", "Oblata zapisu"),
    w(77, 1713, "zakończenie oblaty sprzedaży działki Bartłomiejowi Piaseckiemu za 23 zł", "Oblata sprzedaży"),
])
merge_or_add("Jan", "Żmiendza", "Żmiendza, Jan Żmiendza", "Kraśnik", "opiekun, nieboszczyk", [
    w(76, 1713, "opiekun Matyjasza Piaseckiego przy sprzedaży działki", "Oblata zapisu"),
    w(78, 1719, "nieboszczyk, były zastawnik działki Piaseckich", "Sprzedaż działki"),
    w(84, 1719, "nieboszczyk, ojciec Michała Żmiendzy", "Sprzedaż placu"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "burmistrz, wójt, opiekun", [
    w(77, 1719, "burmistrz kraśnicki, sąsiad działki Piaseckich", "Oblata sprzedaży"),
    w(86, 1720, "wójt i opiekun sprzedający pustą chałupkę po Janie Kowalu za 22 zł", "Sprzedaż chałupy"),
    w(93, 1721, "dłużnik na 250 zł z chałupą i ogrodem na Podlesiu", "Rejestr gruntów"),
])
merge_or_add("Kazimierz", "Zysko", "Zysko, Kazimierz Zysko", "Kraśnik", "pozwany, poręczony", [
    w(77, 1719, "zobowiązany do odbioru 23 zł i wyprowadzenia z chałupy Zielianka", "Spłata braterska"),
    w(78, 1719, "poręczony przez Biegaja i Piotrowczyka na Zarzeczu", "Poręczenie"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj, Stanisław Biegaj", "Kraśnik / Zarzecze", "poręczyciel, ławnik", [
    w(78, 1719, "poręczający za Kazimierza Zyskę na Zarzeczu", "Poręczenie"),
    w(96, 1722, "ławnik przy intromisji roli Józefa Pazdzika", "Sprzedaż roli"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "burmistrz, ławnik, nabywca", [
    w(78, 1719, "burmistrz sprzedający działkę Piaseckich Michałowi Żmiendzy", "Sprzedaż działki"),
    w(80, 1719, "ławnik przy intromisji roli K. Giżyńskiej", "Intromisja roli"),
    w(82, 1719, "ławnik przy intromisji domu żydowskiego w Rynku", "Sprzedaż domu"),
    w(84, 1719, "ławnik przy intromisji ogrodu Józefa Wilka", "Intromisja ogrodu"),
    w(85, 1720, "nabywca placu od Jakuba Wojcikiewicza za 20 zł", "Sprzedaż placu"),
    w(86, 1720, "ławnik przy sprzedaży chałupy po Janie Kowalu", "Sprzedaż chałupy"),
    w(87, 1720, "ławnik przy sprzedaży chałupy Marianny Opatowskiej", "Sprzedaż chałupy"),
    w(98, 1722, "ławnik przy sprzedaży roli Tokarzówien", "Sprzedaż roli"),
    w(99, 1722, "ławnik przy sprzedaży domu Jana Barankowicza", "Sprzedaż domu"),
])
merge_or_add("Marianna", "Piasecka", "Piasecka, Marianna Piasecka", "Kraśnik", "żona Szymona Frankiewicza", [
    w(78, 1719, "współsprzedająca działkę po ojcu Michałowi Żmiendzy za 124 zł", "Sprzedaż działki"),
    w(85, 1720, "współnabywczyni placu od Jakuba Wojcikiewicza za 20 zł", "Sprzedaż placu"),
])
merge_or_add("Michał", "Żmiendza", "Żmiendza, Michał Żmiendza", "Kraśnik", "burmistrz kraśnicki, nabywca, sprzedający", [
    w(78, 1719, "nabywca działki po Wojciechu Piaseckim za 124 zł", "Sprzedaż działki"),
    w(83, 1719, "burmistrz sprzedający ogród ze stodołką Józefowi Wilkowi za 165 zł", "Sprzedaż ogrodu"),
    w(84, 1719, "burmistrz sprzedający plac ze sklepami Lejbie Ickowicowi za 90 zł", "Sprzedaż placu"),
    w(85, 1720, "sąsiad placu Wojcikiewicza", "Sprzedaż placu"),
    w(86, 1720, "burmistrz przy sprzedaży chałupy po Janie Kowalu", "Sprzedaż chałupy"),
    w(87, 1720, "burmistrz przy sprzedaży chałupy Marianny Opatowskiej", "Sprzedaż chałupy"),
    w(90, 1720, "wójt/burmistrz przy sprzedaży chałupy po A. Petrykowskim", "Sprzedaż chałupy"),
    w(94, 1721, "burmistrz przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "burmistrz, podwójci, prezydent", [
    w(79, 1719, "burmistrz przy intromisji działki Michała Żmiendzy", "Intromisja działki"),
    w(80, 1719, "podwójci przy intromisji roli K. Giżyńskiej", "Intromisja roli"),
    w(82, 1719, "podwójci przy intromisji domu żydowskiego w Rynku", "Sprzedaż domu"),
    w(83, 1719, "podwójci przy intromisji chałupy Ruchli Soleckiej", "Sprzedaż chałupy"),
    w(84, 1719, "burmistrz przy intromisji ogrodu Wilka i placu Żmiendzy", "Intromisja / Sprzedaż"),
    w(86, 1720, "podwójci przy sprzedaży chałupy po Janie Kowalu", "Sprzedaż chałupy"),
    w(87, 1720, "podwójci przy sprzedaży chałupy Marianny Opatowskiej", "Sprzedaż chałupy"),
    w(89, 1720, "burmistrz przy sprzedaży chałupy Józefa Latoskowica", "Sprzedaż chałupy"),
    w(90, 1720, "burmistrz przy sprzedaży chałupy po A. Petrykowskim", "Sprzedaż chałupy"),
    w(91, 1721, "podwójci przy intromisji placów Kopłowica i Jakobowica", "Sprzedaż placów"),
    w(93, 1721, "dłużnik w rejestrze na 250 zł", "Rejestr gruntów"),
    w(94, 1721, "podwójci przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(95, 1721, "podwójci przy intromisji placu Borusza Gerszkowica", "Konsens na plac"),
    w(98, 1722, "prezydent i podwójci przy sprzedaży roli Tokarzówien", "Sprzedaż roli"),
    w(99, 1722, "sprzedający opustoszały dom w Rynku Pinkusowi Dawidowicowi za 460 zł", "Sprzedaż domu"),
    w(100, 1722, "podwójci przy sprzedaży sadku Mrozowskich", "Sprzedaż sadu"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kacper Frankiewicz, Kacper Antoni Frankiewicz", "Kraśnik", "pisarz miejski", [
    w(79, 1719, "pisarz przy intromisji działki Michała Żmiendzy", "Intromisja działki"),
    w(80, 1719, "pisarz przy intromisji roli K. Giżyńskiej", "Intromisja roli"),
    w(82, 1719, "pisarz przy intromisji domu żydowskiego w Rynku", "Sprzedaż domu"),
    w(83, 1719, "pisarz przy intromisji chałupy Ruchli Soleckiej", "Sprzedaż chałupy"),
    w(84, 1719, "pisarz przy intromisji ogrodu Wilka i placu Żmiendzy", "Intromisja / Sprzedaż"),
    w(85, 1720, "pisarz przy intromisji placu Szymona Frankiewicza", "Sprzedaż placu"),
    w(86, 1720, "pisarz przy sprzedaży chałupy po Janie Kowalu", "Sprzedaż chałupy"),
    w(87, 1720, "pisarz przy sprzedaży chałupy Marianny Opatowskiej", "Sprzedaż chałupy"),
    w(89, 1720, "pisarz przy sprzedaży chałupy Józefa Latoskowica", "Sprzedaż chałupy"),
    w(90, 1720, "pisarz przy sprzedaży chałupy po A. Petrykowskim", "Sprzedaż chałupy"),
    w(91, 1721, "pisarz przy intromisji placów Kopłowica i Jakobowica", "Sprzedaż placów"),
    w(92, 1721, "ławnik/pisarz przy intromisji placu Jakobowica", "Sprzedaż placu"),
    w(94, 1721, "pisarz przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(95, 1721, "pisarz przy intromisji placu Borusza Gerszkowica", "Konsens na plac"),
    w(96, 1722, "pisarz przy intromisji roli Józefa Pazdzika", "Sprzedaż roli"),
    w(97, 1722, "pisarz przy sprzedaży roli Mazurków", "Sprzedaż roli"),
    w(98, 1722, "pisarz przy sprzedaży roli Tokarzówien", "Sprzedaż roli"),
    w(99, 1722, "pisarz przy sprzedaży domu Jana Barankowicza", "Sprzedaż domu"),
    w(100, 1722, "pisarz przy sprzedaży sadku Mrozowskich", "Sprzedaż sadu"),
])
merge_or_add("Wojciech", "Potrosowski", "Potrosowski, Wojciech Potrosowski", "Kraśnik", "ławnik, sąsiad", [
    w(79, 1719, "ławnik przy intromisji działki Michała Żmiendzy", "Intromisja działki"),
    w(83, 1719, "właściciel sąsiedniego ogrodu na drodze ku Podlesiu", "Sprzedaż ogrodu"),
])
merge_or_add("Jakub", "Twojczak", "Twojczak, Jakub Twojczak", "Kraśnik / Góry", "sąsiad", [
    w(79, 1719, "właściciel sąsiedniej miedzy na Górach", "Sprzedaż roli"),
])
merge_or_add("Wojciech", "Kłopotek", "Kłopotek, Wojciech Kłopotek", "Kraśnik", "aktor", [
    w(80, 1719, "aktor w sprawie sukcesji po Wawrzyńcu Wiatraku", "Spór o sukcesję"),
])
merge_or_add("Adam", "Głowacki", "Głowacki, Adam Głowacki", "Kraśnik", "pozwany", [
    w(80, 1719, "pozwany o sukcesję po Wawrzyńcu Wiatraku", "Spór o sukcesję"),
])
merge_or_add("Jędrzej", "Boguta", "Boguta, Jędrzej Boguta", "Kraśnik / Podlesie", "aktor", [
    w(81, 1719, "aktor przeciw Jakubowi Barankowiczowi o ogród na Podlesiu", "Spór o ogród"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Jan Grymuza", "Kraśnik", "ławnik, opiekun", [
    w(82, 1719, "ławnik przy intromisji domu żydowskiego w Rynku", "Sprzedaż domu"),
    w(84, 1719, "ławnik przy intromisji placu Żmiendzy", "Sprzedaż placu"),
    w(89, 1720, "ławnik i opiekun Marianny Petrykowskiej", "Sprzedaż chałupy"),
    w(90, 1720, "ławnik przy intromisji chałupy po A. Petrykowskim", "Sprzedaż chałupy"),
    w(94, 1721, "ławnik przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(95, 1721, "ławnik przy intromisji placu Borusza Gerszkowica", "Konsens na plac"),
    w(96, 1722, "ławnik przy intromisji roli Józefa Pazdzika", "Sprzedaż roli"),
    w(97, 1722, "ławnik przy sprzedaży roli Mazurków", "Sprzedaż roli"),
    w(99, 1722, "ławnik przy sprzedaży domu Jana Barankowicza", "Sprzedaż domu"),
    w(100, 1722, "ławnik przy sprzedaży sadku Mrozowskich", "Sprzedaż sadu"),
])
merge_or_add("Kazimierz", "Solecki", "Solecki, Kazimierz Solecki", "Kraśnik", "burmistrz kraśnicki", [
    w(84, 1719, "burmistrz przy intromisji ogrodu Józefa Wilka", "Intromisja ogrodu"),
    w(85, 1720, "burmistrz przy intromisji placu Szymona Frankiewicza", "Sprzedaż placu"),
    w(94, 1721, "burmistrz przy darowiźnie Szymona Piotrowczyka", "Darowizna"),
    w(95, 1721, "burmistrz przy intromisji placu Borusza Gerszkowica", "Konsens na plac"),
    w(96, 1722, "burmistrz przy intromisji roli Józefa Pazdzika", "Sprzedaż roli"),
    w(98, 1722, "burmistrz przy sprzedaży roli Tokarzówien", "Sprzedaż roli"),
    w(99, 1722, "burmistrz przy sprzedaży domu Jana Barankowicza", "Sprzedaż domu"),
    w(100, 1722, "burmistrz przy sprzedaży sadku Mrozowskich", "Sprzedaż sadu"),
])
merge_or_add("Tomasz", "Śmigielski", "Śmigielski, Tomasz Śmigielski", "Kraśnik", "sąsiad", [
    w(85, 1720, "właściciel sąsiedniego placu przy placu Wojcikiewicza", "Sprzedaż placu"),
])
merge_or_add("Józef", "Gołdowski", "Gołdowski, Józef Gołdowski", "Kraśnik", "opiekun", [
    w(89, 1720, "opiekun Marianny Petrykowskiej przy sprzedaży chałupki", "Sprzedaż chałupy"),
])
merge_or_add("Andrzej", "Petrykowski", "Petrykowski, Andrzej Petrykowski", "Kraśnik", "nieboszczyk, sprzedający", [
    w(89, 1720, "zmarły mąż Marianny Petrykowskiej", "Sprzedaż chałupy"),
    w(90, 1720, "dawny właściciel sprzedanej chałupki", "Sprzedaż chałupy"),
    w(92, 1721, "sprzedający ćwierć roli na Zarzeczu Pani Zamoyskiej za 60 zł", "Rejestr gruntów"),
])
merge_or_add("Tomasz Józef", "Zamoyski", "Zamoyski, Tomasz Józef Zamoyski", "Zamość / Ordynacja", "ordynat na Zamościu", [
    w(92, 1721, "zlecający spis gruntów wykupionych w Kraśniku", "Rejestr gruntów"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Wojciech Grzymałowski", "Kraśnik / Góry", "nieboszczyk", [
    w(93, 1721, "dłużnik w rejestrze na 250 zł z rolą na Górach", "Rejestr gruntów"),
])
merge_or_add("Szymon", "Madejczyk", "Madejczyk, Szymon Madejczyk", "Kraśnik", "nieboszczyk", [
    w(93, 1721, "dłużnik w rejestrze na 50 zł", "Rejestr gruntów"),
])
merge_or_add("Szymon", "Piotrowczyk", "Piotrowczyk, Szymon Piotrowczyk", "Kraśnik / Podlesie", "darczyńca", [
    w(94, 1721, "darujący ogród z sadem zięciowi Matyjaszowi Równemu", "Darowizna"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik / Ordynacja", "ekonom ordynacji", [
    w(95, 1721, "wystawca konsensu na plac Krawcowski dla Borusza Gerszkowica", "Konsens na plac"),
])
merge_or_add("Pinkus", "Dawidowicz", "Dawidowicz, Pinkus Dawidowic, Pinkus Dawidowicz", "Kraśnik", "nabywca (Żyd)", [
    w(99, 1722, "nabywca opustoszałego domu Jana Barankowicza w Rynku za 460 zł", "Sprzedaż domu"),
])
merge_or_add("Antoni", "Mrozowski", "Mrozowski, Antoni Mrozowski", "Kraśnik", "sprzedający", [
    w(100, 1722, "sprzedający sadek po Janie Mrozowskim za 36 zł", "Sprzedaż sadu"),
])
merge_or_add("Matyjasz", "Nagórny", "Nagórny, Mateusz Nagórny, Matyjasz Nagórny", "Kraśnik", "mąż Marianny Gancarówny", [
    w(100, 1722, "strona wpisu małżeńskiego (kontynuacja na fol. 48v)", "Zapis małżeński"),
])
merge_or_add("Marianna", "Gontarzówna", "Gontarzówna, Marianna Gancarówna, Marianna Gontarzówna", "Kraśnik", "żona Matyjasza Nagórnego", [
    w(100, 1722, "strona wpisu małżeńskiego (kontynuacja na fol. 48v)", "Zapis małżeński"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part4.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part4.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part4.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part4.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
