#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 (skany #1-#150) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part5.json z wpisami ze skanów #126-#150,
tworzy gen_data_j29_part6.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part6.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part5.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1731")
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


# #126–#130
merge_or_add("Szymon", "Zawacki", "Zawacki, Szymon Zawacki", "Kraśnik", "Wielebny ImX., proboszcz kraśnicki", [
    w(126, 1728, "podpisujący kwit konwentu dla Augustyna Piotrowczyka z obowiązkiem 3 zł prowizji rocznie", "Dokończenie kwitu"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik / Zarzecze", "uczciwy, przedmieszczanin, nabywca", [
    w(126, 1728, "zobowiązany do 3 zł rocznie konwentowi z ogrodu Michała Piotrowczyka", "Dokończenie kwitu"),
    w(133, 1729, "nabywca ćwierci roli Kilianowskiej na Zarzeczu za 40 zł", "Rezygnacja roli"),
])
merge_or_add("Andrzej", "Zynkowicz", "Zynkowicz, Andrzej Zynkowicz [? / Ignikowicz]", "Kraśnik", "uczciwy, sprzedający", [
    w(126, 1728, "sprzedający ogródek Gołębiowski za basztą Babą Stanisławowi Jankowicowi za 40 zł", "Rezygnacja ogródka"),
])
merge_or_add("Magdalena", "Kagłówna", "Kagłówna, Magdalena Kagłówna [? / Kozłówna]", "Kraśnik", "żona Andrzeja Zynkowicza", [
    w(126, 1728, "współsprzedająca ogródek Gołębiowski za basztą Babą za 40 zł", "Rezygnacja ogródka"),
])
merge_or_add("Wojciech", "Zdyb", "Zdyb, Wojciech Zdyb", "Kraśnik", "sąsiad za basztą Babą", [
    w(126, 1728, "właściciel sąsiedniej miedzy przy ogródku Gołębiowskim", "Rezygnacja ogródka"),
])
merge_or_add("Zofia", "Solecka", "Solecka, Zofia Solecka", "Kraśnik", "sąsiadka za basztą Babą", [
    w(126, 1728, "właścicielka ogrodu granicznego za basztą Babą", "Rezygnacja ogródka"),
])
merge_or_add("Stanisław", "Jankowicz", "Jankowicz, Stanisław Jankowicz", "Kraśnik", "uczciwy, mieszczanin kraśnicki, nabywca", [
    w(126, 1728, "nabywca ogródka Gołębiowskiego za basztą Babą za 40 zł", "Rezygnacja ogródka"),
])
merge_or_add("N.", "Kwasowiczówna", "Kwasowiczówna", "Kraśnik", "żona Stanisława Jankowicza", [
    w(126, 1728, "współnabywczyni ogródka Gołębiowskiego za 40 zł", "Rezygnacja ogródka"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz, Laurentius Pilaszkiewicz", "Kraśnik", "prezydent, burmistrz, wójt przysięgły", [
    w(126, 1728, "prezydent przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
    w(127, 1728, "burmistrz przy intromisji domku za Bramą Lubelską", "Rezygnacja domku"),
    w(129, 1728, "burmistrz przy intromisji na Piasku oraz przy zeznaniu Zofii Koziny", "Rezygnacja łąki"),
    w(132, 1729, "burmistrz obecny przy testamencie Zofii Koziny", "Testament"),
    w(133, 1729, "burmistrz przy intromisji ćwierci Kilianowskiej", "Rezygnacja roli"),
    w(137, 1730, "burmistrz przy intromisji domu Berka Moskowicza", "Dokończenie intromisji"),
    w(142, 1730, "wójt przysięgły (Advocatus Juratus) w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński, Adamus Wilczyński", "Kraśnik", "burmistrz, konsul", [
    w(126, 1728, "burmistrz przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
    w(128, 1729, "burmistrz przy intromisji chałupki na Błoniu", "Rezygnacja chałupki"),
    w(129, 1728, "burmistrz przy intromisji na Piasku i przy zeznaniu Zofii Koziny", "Rezygnacja łąki"),
    w(133, 1729, "burmistrz przy intromisji ćwierci Kilianowskiej", "Rezygnacja roli"),
    w(137, 1730, "burmistrz przy intromisji domu Berka Moskowicza", "Dokończenie intromisji"),
    w(142, 1730, "konsul w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(126, 1728, "burmistrz przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
    w(128, 1729, "burmistrz przy intromisji chałupki na Błoniu", "Rezygnacja chałupki"),
])
merge_or_add("Stanisław", "Decyk", "Decyk, Stanisław Decyk", "Kraśnik / Zarzecze", "wójt przedmiejski", [
    w(126, 1728, "wójt przedmiejski przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
])
merge_or_add("Jan", "Chrzanowski", "Chrzanowski, Jan Chrzanowski", "Kraśnik", "pisarz miejski", [
    w(126, 1728, "pisarz przy intromisji ogródka Gołębiowskiego", "Rezygnacja ogródka"),
])
merge_or_add("Jan", "Ślosarczyk", "Ślosarczyk, Jan Ślosarczyk", "Kraśnik", "sługa i woźny miejski", [
    w(127, 1728, "sługa miejski ogłaszający intromisję ogródka Gołębiowskiego i domku za Bramą Lubelską", "Rezygnacja domku"),
    w(128, 1729, "sługa miejski ogłaszający intromisję chałupki na Błoniu", "Rezygnacja chałupki"),
    w(134, 1729, "sługa miejski ogłaszający intromisję ćwierci Kilianowskiej", "Rezygnacja roli"),
    w(146, 1731, "woźny miejski ogłaszający intromisję chałupy Marcina Panka", "Rezygnacja chałupy"),
])
merge_or_add("Szymon", "Synkowicz", "Synkowicz, Szymon Synkowicz", "Kraśnik / Brama Lubelska", "uczciwy, wdowiec, sprzedający", [
    w(127, 1728, "sprzedający domek z ogródkiem za Bramą Lubelską Piotrowi Potokowiczowi za 180 zł", "Rezygnacja domku"),
])
merge_or_add("N.", "Jackowski", "Jackowski", "Kraśnik / Brama Lubelska", "sąsiad za Bramą Lubelską", [
    w(127, 1728, "właściciel ogrodu sąsiedniego za Bramą Lubelską", "Rezygnacja domku"),
])
merge_or_add("Berek", "Najka", "Najka, Berek Najka", "Kraśnik / Brama Lubelska", "niewierny, właściciel winiarni", [
    w(127, 1728, "właściciel winiarni za Bramą Lubelską", "Rezygnacja domku"),
])
merge_or_add("N.", "Kowalczykowski", "Kowalczykowski", "Kraśnik / Brama Lubelska", "sąsiad za Bramą Lubelską", [
    w(127, 1728, "właściciel sąsiedniego ogródka za Bramą Lubelską", "Rezygnacja domku"),
])
merge_or_add("Piotr", "Potokowicz", "Potokowicz, Piotr Potokowicz", "Kraśnik / Brama Lubelska", "uczciwy, nabywca", [
    w(127, 1728, "nabywca domku z ogródkiem za Bramą Lubelską za 180 zł", "Rezygnacja domku"),
])
merge_or_add("Jadwiga", "Boczkówna", "Boczkówna, Jadwiga Boczkówna", "Kraśnik / Brama Lubelska", "żona Piotra Potokowicza", [
    w(127, 1728, "współnabywczyni domku z ogródkiem za Bramą Lubelską za 180 zł", "Rezygnacja domku"),
])
merge_or_add("Matyjasz", "Rozyński", "Rozyński, Matyjasz Rozyński", "Kraśnik", "burmistrz kraśnicki", [
    w(127, 1728, "burmistrz przy intromisji domku za Bramą Lubelską", "Rezygnacja domku"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "deputat Trybunału Zamojskiego, pisarz", [
    w(127, 1728, "deputat przy intromisji domku za Bramą Lubelską", "Rezygnacja domku"),
    w(128, 1729, "deputat przy intromisji chałupki na Błoniu", "Rezygnacja chałupki"),
    w(129, 1729, "deputat przy intromisji sznura łąki na Piasku", "Rezygnacja łąki"),
    w(132, 1729, "deputat obecny przy testamencie Zofii Koziny", "Testament"),
    w(133, 1729, "deputat przy intromisji ćwierci Kilianowskiej", "Rezygnacja roli"),
    w(137, 1730, "deputat Trybunału Zamojskiego przy intromisji domu Berka Moskowicza", "Dokończenie intromisji"),
    w(139, 1730, "deputat Trybunału Zamojskiego przy ważeniu kotłów z Wilkołaza", "Waga kotłów"),
    w(146, 1731, "pisarz przy intromisji chałupy Marcina Panka", "Rezygnacja chałupy"),
])
merge_or_add("Mikołaj", "Okoń", "Okoń, Mikołaj Okoń", "Kraśnik", "ławnik kraśnicki", [
    w(127, 1728, "ławnik przy intromisji domku za Bramą Lubelską", "Rezygnacja domku"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzej Zdyb, Andrzej Zdybiowicz, Andreas Zdyb", "Kraśnik", "ławnik, deputat Trybunału Zamojskiego, cechmistrz kuśnierski", [
    w(127, 1728, "ławnik przy intromisji domku za Bramą Lubelską", "Rezygnacja domku"),
    w(132, 1729, "ławnik (Andrzej Zdybiowicz) przy testamencie Zofii Koziny", "Testament"),
    w(134, 1729, "deputat Trybunału Zamojskiego przy intromisji ćwierci Kilianowskiej", "Rezygnacja roli"),
    w(142, 1730, "cechmistrz kuśnierski (Pellionum) w elekcji 1730", "Elekcja magistratu"),
    w(146, 1731, "ławnik (Andrzej Zdybiowicz) przy intromisji chałupy Marcina Panka", "Rezygnacja chałupy"),
])
merge_or_add("Jan", "Kozłowicz", "Kozłowicz, Jan Kozłowicz [? / Kotowicz]", "Kraśnik / Błonie", "ławnik kraśnicki, sprzedający", [
    w(128, 1729, "sprzedający chałupkę z dwoma ogródkami na Błoniu Wojciechowi Gądzie za 80 zł", "Rezygnacja chałupki"),
])
merge_or_add("Barbara", "Kozłowiczowa", "Kozłowiczowa, Barbara Kozłowiczowa", "Kraśnik / Błonie", "żona Jana Kozłowicza", [
    w(128, 1729, "współsprzedająca chałupkę z dwoma ogródkami na Błoniu za 80 zł", "Rezygnacja chałupki"),
])
merge_or_add("Izrael", "Markowic", "Markowic, Izrael Markowic", "Kraśnik / Błonie", "niewierny, właściciel winiarni", [
    w(128, 1729, "właściciel winiarni na Błoniu", "Rezygnacja chałupki"),
])
merge_or_add("Wojciech", "Gąda", "Gąda, Wojciech Gąda [? / Gajda]", "Kraśnik / Błonie", "uczciwy, nabywca", [
    w(128, 1729, "nabywca chałupki z dwoma ogródkami na Błoniu za 80 zł", "Rezygnacja chałupki"),
])
merge_or_add("Regina", "Zagojczonka", "Zagojczonka, Regina Zagojczonka", "Kraśnik / Błonie", "żona Wojciecha Gądy", [
    w(128, 1729, "współnabywczyni chałupki na Błoniu za 80 zł", "Rezygnacja chałupki"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz, Simon Frankiewicz", "Kraśnik", "rajca, konsul, cechmistrz krawiecki", [
    w(128, 1729, "rajca przy intromisji chałupki na Błoniu", "Rezygnacja chałupki"),
    w(142, 1730, "konsul i cechmistrz krawiecki (Sartorum) w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik / Piasek", "ławnik, sprzedający", [
    w(128, 1729, "ławnik przy intromisji na Błoniu oraz sprzedający sznur łąki na Piasku", "Rezygnacja chałupki"),
    w(129, 1729, "sprzedający sznur łąki Grzebieniowski na Piasku Bartłomiejowi Bradkowskiemu za 21 zł", "Rezygnacja łąki"),
])
merge_or_add("Agnieszka", "Troyczakówna", "Troyczakówna, Agnieszka Troyczakówna", "Kraśnik / Piasek", "żona Jakuba Zyski", [
    w(129, 1729, "współsprzedająca sznur łąki Grzebieniowski na Piasku za 21 zł", "Rezygnacja łąki"),
])
merge_or_add("Rodzina", "Kminowie Zafranowscy", "Kminowie Zafranowscy", "Kraśnik / Piasek", "sąsiedzi na Piasku", [
    w(129, 1729, "właściciele gruntu sąsiedniego przy łące Grzebieniowskiej na Piasku", "Rezygnacja łąki"),
])
merge_or_add("Bartłomiej", "Bradkowski", "Bradkowski, Bartłomiej Bradkowski [? / Białkowski]", "Kraśnik / Piasek", "uczciwy, nabywca", [
    w(129, 1729, "nabywca sznura łąki Grzebieniowskiego na Piasku za 21 zł", "Rezygnacja łąki"),
])
merge_or_add("Marianna", "Bradkowska", "Bradkowska, Marianna Bradkowska", "Kraśnik / Piasek", "żona Bartłomieja Bradkowskiego", [
    w(129, 1729, "współnabywczyni sznura łąki Grzebieniowskiego za 21 zł", "Rezygnacja łąki"),
])
merge_or_add("Wojciech", "Boyko", "Boyko, Wojciech Boyko", "Kraśnik", "strażnik i sługa miejski", [
    w(129, 1729, "strażnik miejski ogłaszający intromisję łąki na Piasku", "Rezygnacja łąki"),
    w(137, 1730, "sługa miejski ogłaszający intromisję domu Berka Moskowicza", "Dokończenie intromisji"),
])
merge_or_add("Zofia", "Jardzikówna", "Jardzikówna, Zofia Jardzikówna, Zofia Kozina", "Kraśnik / Zarzecze", "testatorka (1. voto Wiatrkowa, 2. voto Kozina)", [
    w(129, 1728, "zeznająca ostatnią wolę na Zarzeczu (23 V 1728)", "Zeznanie dożywotnie"),
    w(130, 1728, "zapisująca cały wspólny dorobek mężowi Wojciechowi Kozie", "Zeznanie dożywotnie"),
    w(131, 1729, "testatorka z 8 V 1729 zapisująca mężowi chałupę, stodołę i role", "Testament"),
    w(132, 1729, "testatorka legująca 39 zł 12 gr Bractwu Różańca NMP", "Testament"),
])
merge_or_add("Stanisław", "Wiatrek", "Wiatrek, Stanisław Wiatrek", "Kraśnik / Zarzecze", "nieboszczyk, 1. mąż Zofii Koziny", [
    w(129, 1728, "pierwszy mąż Zofii z Jardzików", "Zeznanie dożywotnie"),
    w(131, 1729, "były mąż, po którym zostały woły na pogrzeb testatorki", "Testament"),
])
merge_or_add("Wojciech", "Koza", "Koza, Wojciech Koza", "Kraśnik / Zarzecze", "uczciwy, 2. mąż Zofii Koziny", [
    w(129, 1728, "drugi mąż Zofii z Jardzików", "Zeznanie dożywotnie"),
    w(130, 1728, "obdarowany całym wspólnym dorobkiem przez żonę", "Zeznanie dożywotnie"),
    w(131, 1729, "spadkobierca chałupy, stodoły i roli po żonie", "Testament"),
    w(132, 1729, "kwitujący Stanisława Kilianka z odbioru 10 zł na pogrzeb żony", "Kwit pogrzebowy"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj, Stanisław Biegaj", "Kraśnik / Zarzecze", "uczciwy, świadek na Zarzeczu", [
    w(129, 1728, "świadek przy zeznaniu Zofii Koziny na Zarzeczu", "Zeznanie dożywotnie"),
])
merge_or_add("Szymon", "Wiatrek", "Wiatrek, Szymon Wiatrek", "Kraśnik / Zarzecze", "świadek na Zarzeczu", [
    w(130, 1728, "świadek przy zeznaniu Zofii Koziny na Zarzeczu", "Zeznanie dożywotnie"),
])
merge_or_add("Józef", "Jardzyk", "Jardzyk, Józef Jardzyk", "Kraśnik / Zarzecze", "brat rodzony Zofii Koziny, świadek, dłużnik", [
    w(130, 1728, "brat i świadek przy zeznaniu Zofii Koziny (wzmiankowany dług z Popkowic)", "Zeznanie dożywotnie"),
    w(132, 1729, "dłużnik na 31 zł zapisanych Bractwu Różańca", "Testament"),
])
merge_or_add("Maryanna", "Tuderkówna", "Tuderkówna, Maryanna Tuderkówna", "Kraśnik", "sprzedająca kwaterę pola", [
    w(130, 1728, "była właścicielka kwatery pola kupionej przez Wojciecha Kozę za 22 zł", "Zeznanie dożywotnie"),
])

# #131–#135
merge_or_add("Jan", "Bryczek", "Bryczek, Jan Bryczek", "Kraśnik / Zarzecze", "wierzyciel za sieczkę", [
    w(131, 1729, "dłużnik/wierzyciel na 13 zł za sieczkę w testamencie Zofii Koziny", "Testament"),
])
merge_or_add("Jan", "Tokarczyk", "Tokarczyk, Jan Tokarczyk", "Kraśnik / Zarzecze", "wierzyciel za strój", [
    w(131, 1729, "wymieniony na 7 zł 12 gr w testamencie Zofii Koziny", "Testament"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik / Zarzecze", "świadek i płatnik legatu", [
    w(131, 1729, "wymieniony na 10 zł w testamencie Zofii Koziny", "Testament"),
    w(132, 1729, "świadek testamentu i wpłacający 10 zł na pogrzeb Zofii Koziny", "Kwit pogrzebowy"),
])
merge_or_add("Jakub", "Słobiejko", "Słobiejko, Jakub Słobiejko [? / Słobieyko]", "Kraśnik / Zarzecze", "strona rozliczenia w testamencie", [
    w(131, 1729, "wymieniony w testamencie Zofii Koziny", "Testament"),
])
merge_or_add("Piotr", "Połczyński", "Połczyński, Piotr Połczyński [? / Pałczyński]", "Zamość / Kraśnik", "sługa i plenipotent zamku zamojskiego", [
    w(133, 1729, "opiekun nieboszczyka Sebastiana Kiliana sprzedający ćwierć Kilianowską za 40 zł", "Rezygnacja roli"),
])
merge_or_add("Sebastian", "Kilian", "Kilian, Sebastian Kilian", "Kraśnik / Zarzecze", "nieboszczyk, czeladnik szewski", [
    w(133, 1729, "były właściciel ćwierci Kilianowskiej na Zarzeczu (koszt leczenia i pogrzebu 40 zł)", "Rezygnacja roli"),
])
merge_or_add("Wojciech", "Wolak", "Wolak, Wojciech Wolak", "Kraśnik / Zarzecze", "sąsiad na Zarzeczu", [
    w(133, 1729, "właściciel sąsiedniej miedzy przy ćwierci Kilianowskiej", "Rezygnacja roli"),
])
merge_or_add("Jadwiga", "Olachówna", "Olachówna, Jadwiga Olachówna", "Kraśnik / Zarzecze", "żona Augustyna Piotrowczyka", [
    w(133, 1729, "współnabywczyni ćwierci Kilianowskiej na Zarzeczu za 40 zł", "Rezygnacja roli"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Zamość / Kraśnik", "Ekonom Generalny Ordynacji Zamojskiej", [
    w(134, 1729, "wydający rozporządzenie o równym czynszu piekarzy katolików i Żydów (po 12 zł)", "Ordynacja czynszu"),
])
merge_or_add("Zymbel", "Zymbłowicz", "Zymbłowicz, Zymbel Zymbłowicz", "Kraśnik", "niewierny, strona kompromisu", [
    w(135, 1730, "kwitujący Herszka Leybusiowica z pretensji o pożar domostwa pod vadium 100 grzywien", "Kompromis i kwitacja"),
])
merge_or_add("Herszek", "Leybusiowic", "Leybusiowic, Herszek Leybusiowic", "Kraśnik", "niewierny, pozwany o pogorzelstwo", [
    w(135, 1730, "uniewinniony w inkwizycji żydowskiej od winy za pożar i skwitowany", "Kompromis i kwitacja"),
])

# #136–#140
merge_or_add("Berek", "Moskowicz", "Moskowicz, Berek Moskowicz", "Kraśnik", "niewierny, sprzedający", [
    w(136, 1730, "sprzedający dom z pustym placem zięciowi Moszkowi Abrahamowiczowi za 400 zł", "Rezygnacja domu"),
])
merge_or_add("Rochla", "Faywłówna", "Faywłówna, Rochla Faywłówna", "Kraśnik", "niewierna, żona Berka Moskowicza", [
    w(136, 1730, "współsprzedająca dom z pustym placem zięciowi i córce za 400 zł", "Rezygnacja domu"),
])
merge_or_add("Moszek", "Abrahamowicz", "Abrahamowicz, Moszek Abrahamowicz", "Kraśnik", "niewierny, zięć, nabywca", [
    w(136, 1730, "nabywca domu z pustym placem od teściów za 400 zł", "Rezygnacja domu"),
])
merge_or_add("Frajda", "Berkowiczówna", "Berkowiczówna, Frajda Berkowiczówna", "Kraśnik", "niewierna, córka Berka, żona Moszka", [
    w(136, 1730, "współnabywczyni domu z pustym placem od rodziców za 400 zł", "Rezygnacja domu"),
])
merge_or_add("Abraham", "Ickowic", "Ickowic, Abraham Ickowic", "Kraśnik / Rynek", "niewierny, złotnik kraśnicki", [
    w(137, 1730, "odbiorca konsensu ordynata na wymierzenie placu Chylińskiego (36 x 24 łokci)", "Pomiar placu"),
])
merge_or_add("Majer", "N. (sąsiad przy Rynku)", "Majer", "Kraśnik / Rynek", "niewierny, sąsiad przy Rynku", [
    w(137, 1730, "właściciel pustego placu przy placu Chylińskim", "Pomiar placu"),
])
merge_or_add("N.", "Ubaldowski", "Ubaldowski", "Kraśnik / Rynek", "sąsiad przy Rynku", [
    w(137, 1730, "właściciel pustego placu granicznego", "Pomiar placu"),
    w(138, 1730, "sąsiad placu Chylińskiego (zostawiono 7 łokci widoku)", "Dokończenie pomiaru"),
])
merge_or_add("Freyduśka", "Judkowiczowa", "Judkowiczowa, Freyduśka Judkowiczowa", "Kraśnik", "niewierna, wdowa po Judku Abramowiczu", [
    w(138, 1730, "ustępująca z placu spalonego na rzecz Jankla Berkowicza i Zyśmanowej", "Ustąpienie z placu"),
])
merge_or_add("Judek", "Abramowicz", "Abramowicz, Judek Abramowicz", "Kraśnik", "nieboszczyk", [
    w(138, 1730, "były mąż Freyduśki", "Ustąpienie z placu"),
])
merge_or_add("Chaja", "Judkowiczówna", "Judkowiczówna, Chaja Judkowiczówna", "Kraśnik", "niewierna, wdowa po Jozefie Lewkowiczu", [
    w(138, 1730, "ustępująca z placu spalonego na rzecz Jankla Berkowicza i Zyśmanowej", "Ustąpienie z placu"),
])
merge_or_add("Jozef", "Lewkowicz", "Lewkowicz, Jozef Lewkowicz", "Kraśnik", "nieboszczyk", [
    w(138, 1730, "były mąż Chai Judkowiczówny", "Ustąpienie z placu"),
])
merge_or_add("Jankiel", "Berkowicz Boguszowic", "Berkowicz Boguszowic, Jankiel Berkowicz Boguszowic", "Kraśnik", "niewierny, nabywca placu", [
    w(138, 1730, "nabywca spalonego placu po rezygnacji wdów żydowskich", "Ustąpienie z placu"),
])
merge_or_add("N.", "Zyśmanowa", "Zyśmanowa", "Kraśnik", "niewierna, współnabywczyni", [
    w(138, 1730, "współnabywczyni spalonego placu po rezygnacji wdów żydowskich", "Ustąpienie z placu"),
])
merge_or_add("Franciszek", "Tokarzewski", "Tokarzewski, Franciszek Tokarzewski", "Wilkołaz / Kraśnik", "Wielmożny Imć Pan, kapitan dragonii polowej, dzierżawca", [
    w(139, 1730, "dzierżawca klucza wilkołaskiego przy ważeniu kotła i baniek", "Waga kotłów"),
])
merge_or_add("Franciszek", "Wiernycki", "Wiernycki, Franciszek Wiernycki", "Kraśnik", "uczciwy, kotlarz mieszczanin kraśnicki", [
    w(139, 1730, "kotlarz ważący kocioł piwny (85 f.), trzy banie (89 f.) i czapki z rurami (47 f.) z Wilkołaza", "Waga kotłów"),
])
merge_or_add("Wigdor", "Markowic", "Markowic, Wigdor Markowic", "Kraśnik", "niewierny, ojciec Sary", [
    w(140, 1730, "przekazujący córce Sarze cały plac po spalonym domostwie zapisem z 17 III 1730", "Oblata zapisu"),
    w(141, 1730, "podpisujący zapis hebrajski przekazania placu córce Sarze", "Dokończenie oblaty"),
])
merge_or_add("Eliasz", "Horennik", "Horennik, Eliasz Horennik", "Kraśnik", "niewierny, poprzedni właściciel", [
    w(140, 1730, "poprzedni właściciel domostwa sprzedanego Wigdorowi Markowicowi", "Oblata zapisu"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Dawidowicz, Pinkwas Dawidowicz", "Kraśnik", "niewierny, sąsiad", [
    w(140, 1730, "właściciel sąsiedniej miedzy przy placu Wigdora Markowica", "Oblata zapisu"),
])
merge_or_add("Berek", "Chajka", "Chajka, Berek Chajka", "Kraśnik", "niewierny, brat Wigdora, sąsiad", [
    w(140, 1730, "brat Wigdora Markowica i sąsiad placu", "Oblata zapisu"),
])
merge_or_add("Sara", "Markowicówna", "Markowicówna, Sara Markowicówna", "Kraśnik", "niewierna, córka Wigdora", [
    w(140, 1730, "obdarowana placem po spalonym domostwie za sumy wyłożone ojcu", "Oblata zapisu"),
])

# #141–#145
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski, Benedictus Strzałkowski", "Kraśnik", "konsul, burmistrz kraśnicki", [
    w(142, 1730, "konsul w elekcji 1730", "Elekcja magistratu"),
    w(144, 1731, "burmistrz cedujący kartę zastawną po Michale Żmindzie (32 zł 15 gr) Janowi Czelejowi", "Cesja zastawnej"),
    w(145, 1731, "strona rozliczenia na niwce Szafrankowskiej", "Dokończenie cesji"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek, Simon Marszałek", "Kraśnik", "konsul, burmistrz kraśnicki", [
    w(142, 1730, "konsul w elekcji 1730", "Elekcja magistratu"),
    w(146, 1731, "burmistrz przy intromisji chałupy Marcina Panka", "Rezygnacja chałupy"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michał Grymuza, Michael Grymuza", "Kraśnik", "cechmistrz szewski", [
    w(142, 1730, "cechmistrz szewski (Sutorum) w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Grzegorz", "Rycerz", "Rycerz, Grzegorz Rycerz, Gregorio Rycerz [? / Ryczerz]", "Kraśnik", "cechmistrz kowalski", [
    w(142, 1730, "cechmistrz kowalski (Fabrorum) w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel, Joannes Morel [? / Nowel]", "Kraśnik", "cechmistrz tkacki", [
    w(142, 1730, "cechmistrz tkacki (Textorum) w elekcji 1730", "Elekcja magistratu"),
])
merge_or_add("Jan", "Czelej", "Czelej, Jan Czelej", "Kraśnik / Piasek", "wójt na Przedmieściu Piasku", [
    w(142, 1730, "wójt na Przedmieściu Piasku w elekcji 1730", "Elekcja magistratu"),
    w(144, 1731, "przejmujący kartę zastawną na niwce Szafrankowskiej (łącznie 73 zł 15 gr)", "Cesja zastawnej"),
    w(145, 1731, "użytkownik zastawnej niwki Szafrankowskiej za 73 zł 15 gr", "Dokończenie cesji"),
])
merge_or_add("Tomchowa", "Jaskiówna", "Jaskiówna, Tomchowa Jaskiówna", "Kraśnik", "niewierna, wdowa, dłużniczka", [
    w(143, 1731, "zeznająca dług 290 zł wobec Oszyi Moszkowica na dwie raty po 145 zł", "Zobowiązanie długu"),
    w(144, 1731, "zabezpieczająca dług na ruchomościach i domostwie", "Dokończenie zobowiązania"),
])
merge_or_add("Oszyja", "Moszkowic", "Moszkowic, Oszyja Moszkowic", "Kraśnik", "niewierny, wierzyciel, mąż Rochli", [
    w(143, 1731, "wierzyciel Tomchowej Jaskiówny na 290 zł z karty z 17 XII 1729", "Zobowiązanie długu"),
    w(144, 1731, "wierzyciel z prawem intromisji w razie niespłacenia długu", "Dokończenie zobowiązania"),
    w(150, 1731, "strona rozmiarkowania spalonego domostwa po Ayzyku Herszkowicu przy Bramie Lubelskiej", "Dział domostwa"),
])
merge_or_add("Majer", "Moszkowic", "Moszkowic, Majer Moszkowic", "Kraśnik", "niewierny, zięć/krewny", [
    w(143, 1731, "obecny przy zobowiązaniu Tomchowej Jaskiówny", "Zobowiązanie długu"),
])
merge_or_add("Michał", "Żminda", "Żminda, Michał Żminda", "Kraśnik", "nieboszczyk", [
    w(144, 1731, "wystawca karty zastawnej z 24 V 1721 na niwce Szafrankowskiej", "Cesja zastawnej"),
])
merge_or_add("Lachman", "Słomowic", "Słomowic, Lachman Słomowic", "Kraśnik", "niewierny, wierzyciel z dekretu", [
    w(144, 1731, "wierzyciel z dekretu na 26 zł zapłaconych przez Jana Czeleja", "Cesja zastawnej"),
    w(145, 1731, "kwitujący 26 zł od Jana Czeleja", "Dokończenie cesji"),
])
merge_or_add("Marcin", "Panek", "Panek, Marcin Panek", "Kraśnik", "uczciwy, sprzedający", [
    w(145, 1731, "sprzedający chałupę ze stodołą i ogródkiem za 34 zł", "Rezygnacja chałupy"),
    w(146, 1731, "sprzedający chałupę za winiarnią Leybusia Ayzykowicza", "Dokończenie rezygnacji"),
])
merge_or_add("Agnieszka", "Kłopotówna", "Kłopotówna, Agnieszka Kłopotówna", "Kraśnik", "żona Marcina Panka", [
    w(145, 1731, "współsprzedająca chałupę ze stodołą i ogródkiem za 34 zł", "Rezygnacja chałupy"),
    w(146, 1731, "współsprzedająca chałupę za winiarnią Leybusia Ayzykowicza", "Dokończenie rezygnacji"),
])
merge_or_add("Stanisław", "Zielianek", "Zielianek, Stanisław Zielianek", "Kraśnik", "uczciwy, świadek targu", [
    w(145, 1731, "świadek targu chałupy Marcina Panka", "Rezygnacja chałupy"),
])

# #146–#150
merge_or_add("Leybus", "Ayzykowicz", "Ayzykowicz, Leybus Ayzykowicz", "Kraśnik", "niewierny, obywatel kraśnicki, syn Ayzyka", [
    w(146, 1731, "właściciel winiarni przy drodze ku Zaklikowu", "Dokończenie rezygnacji"),
    w(150, 1731, "strona rozmiarkowania spalonego domostwa przy Bramie Lubelskiej", "Dział domostwa"),
])
merge_or_add("Wawrzyniec", "Jeś", "Jeś, Wawrzyniec Jeś", "Wielkie Łazy / Kraśnik", "uczciwy, posiadacz ćwierci Jesiowskiej", [
    w(146, 1731, "wnoszący sprawę o łąkę do ćwierci pola Jesiowskiej", "Sprawa ćwierci Jesiowskiej"),
    w(147, 1731, "otrzymujący wyrok przysądzający łąkę za spłatą 16 zł Szymonowi Rymarczykowi", "Dekret o łąkę"),
])
merge_or_add("Jan", "Tkaczyk", "Tkaczyk, Jan Tkaczyk", "Kraśnik", "nieboszczyk", [
    w(147, 1731, "były zastawca łąki Marcinowi Rymarczykowi za 50 zł", "Dekret o łąkę"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Marcin Rymarczyk", "Kraśnik", "nieboszczyk, zastawnik łąki", [
    w(147, 1731, "były zastawnik łąki za 50 zł", "Dekret o łąkę"),
])
merge_or_add("Szymon", "Rymarczyk", "Rymarczyk, Szymon Rymarczyk", "Kraśnik", "wnuk Marcina Rymarczyka", [
    w(147, 1731, "odbiorca 16 zł zasądzonej spłaty od Wawrzyńca Jesia", "Dekret o łąkę"),
])
merge_or_add("Matyjasz", "Tkaczyk", "Tkaczyk, Matyjasz Tkaczyk", "Kraśnik / Urzędów", "zbiegły do Urzędowa", [
    w(148, 1731, "wzmiankowany jako zbiegły z Kraśnika do Urzędowa za dziada kościelnego", "Dokończenie dekretu"),
])
merge_or_add("Aron", "Moszkowic", "Moszkowic, Aron Moszkowic", "Kraśnik", "niewierny, zięć Pinkwasowy, sąsiad w bóżnicy", [
    w(148, 1731, "posiadacz sąsiedniego miejsca w męskiej bóżnicy kraśnickiej", "Zapis w bóżnicy"),
])
merge_or_add("Berek", "N. (sąsiad w bóżnicy)", "Berek", "Kraśnik", "niewierny, sąsiad w bóżnicy", [
    w(148, 1731, "posiadacz sąsiedniego miejsca w białogłowskiej bóżnicy kraśnickiej", "Zapis w bóżnicy"),
])
merge_or_add("Lewek", "Michlowicz", "Michlowicz, Lewek Michlowicz", "Kraśnik", "niewierny, obywatel kraśnicki, nabywca", [
    w(149, 1731, "nabywca dwóch miejsc w Bóżnicy Kraśnickiej i skwitowany po procesie w Zamościu", "Kwitacja z bóżnicy"),
])
merge_or_add("Juda", "Leyzorowicz", "Leyzorowicz, Juda Leyzorowicz", "Kraśnik", "nieboszczyk, obywatel kraśnicki", [
    w(149, 1731, "poprzedni właściciel dwóch miejsc w Bóżnicy Kraśnickiej", "Kwitacja z bóżnicy"),
])
merge_or_add("Ruchoma", "Zelmanowiczowa", "Zelmanowiczowa, Ruchoma Zelmanowiczowa", "Kraśnik", "niewierna, podpisująca kwit", [
    w(149, 1731, "kwitująca Lewka Michlowicza z pretensji o dwa miejsca w Bóżnicy", "Kwitacja z bóżnicy"),
])
merge_or_add("Maier", "Judowicz", "Judowicz, Maier Judowicz", "Kraśnik", "niewierny, syn Ruchomy", [
    w(149, 1731, "współkwitujący Lewka Michlowicza z pretensji o miejsca w Bóżnicy", "Kwitacja z bóżnicy"),
])
merge_or_add("Rochla", "Ayzykowska", "Ayzykowska, Rochla Ayzykowska", "Kraśnik", "niewierna, żona Oszyi Moszkowica, córka Ayzyka", [
    w(150, 1731, "strona rozmiarkowania spalonego domostwa przy Bramie Lubelskiej", "Dział domostwa"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Wojciech Grzymałowski", "Kraśnik", "sławetny, nieboszczyk", [
    w(150, 1731, "były sprzedawca domostwa przy Bramie Lubelskiej Ayzykowi Herszkowicowi", "Dział domostwa"),
])
merge_or_add("Teresa", "Ubaldzionka", "Ubaldzionka, Teresa Ubaldzionka", "Kraśnik", "żona Wojciecha Grzymałowskiego", [
    w(150, 1731, "współsprzedająca domostwo przy Bramie Lubelskiej Ayzykowi Herszkowicowi", "Dział domostwa"),
])
merge_or_add("Ayzyk", "Herszkowic", "Herszkowic, Ayzyk Herszkowic", "Kraśnik", "niewierny, nieboszczyk, nabywca", [
    w(150, 1731, "były nabywca domostwa przy Bramie Lubelskiej od Grzymałowskich", "Dział domostwa"),
])
merge_or_add("Roda", "Dawidówna", "Dawidówna, Roda Dawidówna", "Kraśnik", "niewierna, żona Ayzyka Herszkowica", [
    w(150, 1731, "współnabywczyni domostwa przy Bramie Lubelskiej", "Dział domostwa"),
])
merge_or_add("Kielman", "Ayzykowicz", "Ayzykowicz, Kielman Ayzykowicz", "Kraśnik", "niewierny, nieboszczyk, syn Ayzyka", [
    w(150, 1731, "zmarły współwłaściciel połowy spalonego domostwa przy Bramie Lubelskiej", "Dział domostwa"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part6.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part6.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part6.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part6.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
