#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje gen_data_j28_part3.json oraz krasnik_j28_slownik_genealogiczny.csv (skany #1-#75 J28)."""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j28_part3.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part2.json", "r", encoding="utf-8") as f:
    part2_gen = json.load(f)

profiles = {}
order = []

for rec in part2_gen:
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


# --- Aktualizacje i nowe osoby ze skanów #51-#75 ---
merge_or_add("Jeś", "Matyasz", "Matyasz Jeś", "Przedmieście Piasek", "dziesiętnik, exactor", [
    w(51, 1717, "dziesiętnik Piasku 1712–1716 (składki 1016 zł oraz z innymi dziesiętnikami)", "Rachunki przedelekcyjne"),
    w(56, 1717, "dziesiętnik, potrącenia ze składki 128 zł (1715) oraz 6 zł za wóz siana", "Rachunki przedelekcyjne"),
    w(57, 1717, "remanent dłużny miastu z r. 1715–1716 (3 zł i 2 zł 23 gr)", "Długi szafarzy"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 7)", "Przysięga urzędników"),
])

merge_or_add("Głazewski", "N.", "JM Pan Głazewski", "Ordynacja Zamoyska", "pisarz generalny prowentowy", [
    w(51, 1717, "skombinował rachunki przedmieść Piasku oraz Gór i Podlesia", "Rachunki przedelekcyjne"),
    w(54, 1717, "kombinacja regestrów ekspensy żydowskiej (169 zł 15 gr 6 den.)", "Rachunki przedelekcyjne"),
    w(55, 1717, "kombinacja potrąceń z regestru Jana Barankowicza", "Rachunki przedelekcyjne"),
    w(67, 1717, "wzmiankowany w konkluzji przy kombinacji Piasku", "Summaryusz"),
])

merge_or_add("Zycha", "Jakub", "Jakub Zycha", "Przedmieście Piasek", "wójt gromadzki, dziesiętnik, exactor", [
    w(51, 1717, "dziesiętnik Piasku w latach 1714–1716", "Rachunki przedelekcyjne"),
    w(55, 1717, "potrącenie 3 zł dla Jędrzeja Tkaczyka z jego regestru", "Rachunki przedelekcyjne"),
    w(56, 1717, "otrzymał 2 zł ze składki 128 zł", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 8)", "Przysięga urzędników"),
])

merge_or_add("Branka", "Matyasz", "Matyasz Branka?, Bianka?", "Przedmieście Piasek", "dziesiętnik", [
    w(51, 1717, "dziesiętnik Piasku w latach 1714–1716", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 9)", "Przysięga urzędników"),
])

merge_or_add("Świątek", "Jakub", "Jakub Świątek, Świątek", "Przedmieście Piasek", "dziesiętnik", [
    w(51, 1717, "dziesiętnik Piasku w latach 1714–1716", "Rachunki przedelekcyjne"),
    w(56, 1717, "otrzymał 1 zł 18 gr za chleb ze składki 128 zł", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 10)", "Przysięga urzędników"),
])

merge_or_add("Bartoszek", "Kazimierz", "Kazimierz Bartoszek, Bartoszek", "Przedmieście Piasek", "dziesiętnik", [
    w(51, 1717, "dziesiętnik Piasku w latach 1714–1716", "Rachunki przedelekcyjne"),
    w(56, 1717, "otrzymał 8 zł za wózek siana", "Rachunki przedelekcyjne"),
    w(57, 1717, "remanent dłużny miastu z 30 VI 1716 r. (29 gr)", "Długi szafarzy"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 11)", "Przysięga urzędników"),
])

merge_or_add("Szymek", "Andrzej", "Andrzej Grzymek?, Andrzej Szymek", "Przedmieście Góry i Podlesie", "dziesiętnik, exactor", [
    w(51, 1717, "dziesiętnik Gór i Podlesia (2784 zł 14 gr uchwał, 2336 zł 18 gr percepty)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 12)", "Przysięga urzędników"),
])

merge_or_add("Porożak", "Jan", "Jan Porożak?, Roszolak?", "Przedmieście Góry i Podlesie", "dziesiętnik", [
    w(51, 1717, "dziesiętnik Gór i Podlesia 1714–1716 (2488 zł 21 gr uchwał)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 13)", "Przysięga urzędników"),
])

merge_or_add("Rodzonek", "Jan", "Jan Rodzonek", "Przedmieście Piasek / Zarzecze", "dziesiętnik, exactor", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
    w(57, 1717, "remanenty dłużne miastu z lat 1712–1715 (69 zł 20 gr, 20 zł, 1 zł, 10 gr, 1 zł)", "Długi szafarzy"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 14)", "Przysięga urzędników"),
])

merge_or_add("Kwiatek", "Szymon", "Szymon Kwiatek", "Przedmieście Zarzecze", "dziesiętnik, exactor", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
])

merge_or_add("Desiatek", "Stanisław", "Stanisław Desiatek?", "Przedmieście Zarzecze", "dziesiętnik", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
])

merge_or_add("Kieliszek", "Stanisław", "Stanisław Kieliszek", "Przedmieście Zarzecze", "dziesiętnik, exactor", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
    w(61, 1717, "wzmiankowany przy zwrocie zagrabionych fantów", "Ordynacja pokalkulacyjna"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 16)", "Przysięga urzędników"),
])

merge_or_add("Gardyń", "Józef", "Józef Gardyń?, Sardyń?", "Przedmieście Zarzecze", "dziesiętnik", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 17)", "Przysięga urzędników"),
])

merge_or_add("Myga", "Marcin", "Marcin Myga?", "Przedmieście Zarzecze", "dziesiętnik", [
    w(52, 1717, "dziesiętnik Przedmieścia Zarzecza (1712–1716)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 18)", "Przysięga urzędników"),
])

merge_or_add("Roszecki", "Stanisław", "Stanisław Roszecki, Kostecki?, JM P. Roszecki?", "Województwo Lubelskie", "subkolektor województwa lubelskiego", [
    w(53, 1717, "wystawca kwitu na pogłówne (303 zł, reszta 113 zł)", "Rachunki przedelekcyjne"),
    w(54, 1717, "wzmiankowany przy dymowym od wagi do Lublina (18 zł za trzy głowy cukru)", "Rachunki przedelekcyjne"),
])

merge_or_add("Tarło", "Hieronim", "Hieronim Tarło", "Województwo Lubelskie", "wojewoda lubelski", [
    w(53, 1717, "wzmiankowany w kwicie pogłównego województwa lubelskiego", "Rachunki przedelekcyjne"),
])

merge_or_add("Lachman", "Szkolnik", "Lachman Żyd, Lachman Szkolnik", "Miasto Kraśnik", "szkolnik żydowski, poborca", [
    w(53, 1717, "wybierał 4 regestra składki na długi targowe (196 zł 14 gr netto)", "Rachunki przedelekcyjne"),
    w(54, 1717, "rozliczył ekspensy żydowskie na chorągwie i Podlasie (2478 zł 4 gr i 2328 zł 7 gr 9 den.)", "Rachunki przedelekcyjne"),
    w(60, 1717, "wierzyciel miasta na 311 zł 15 gr", "Rejestr długów miasta"),
    w(64, 1717, "wyszczególniony do przysięgi żydowskiej na Rodał", "Przysięga urzędników"),
])

merge_or_add("Barankowicz", "Jan", "Jan Barankowicz, Jan Barankiewicz", "Miasto Kraśnik", "burmistrz, lentwójt, deputat, szafarz", [
    w(53, 1717, "szafarz miejski przysięgły (regestra od 15 XI 1712 r.)", "Rachunki przedelekcyjne"),
    w(54, 1717, "starszy rajca potwierdzający ekspensy żydowskie", "Rachunki przedelekcyjne"),
    w(55, 1717, "potrącenia z jego regestru (94 zł 20 gr); także Barankowicz stary (26 zł 20 gr)", "Rachunki przedelekcyjne"),
    w(58, 1717, "podał regestra długów na wiktuały (227 zł 15 gr i 239 zł 29 gr)", "Rejestr długów miasta"),
    w(64, 1717, "na czele listy przysięgających (nr 1); też Kazimierz Barankowicz? (nr 2)", "Przysięga urzędników"),
    w(71, 1719, "remanent 49 zł z wybranych składek", "Rachunki przedelekcyjne"),
    w(72, 1719, "obrany burmistrzem (3. miejsce) i lentwójtem", "Elekcja Magistratu"),
])

merge_or_add("Kwieciński", "N.", "JM P. Kwieciński?, Kowieński?", "Zamojszczyzna / Wojsko", "oficer / komisarz [?]", [
    w(54, 1717, "ekspensa żydowska 114 zł 20 gr 9 den.", "Rachunki przedelekcyjne"),
])

merge_or_add("Zamoyski", "Hetman", "Hetman Zamoyski", "Zamość / Korona", "hetman wielki koronny [?]", [
    w(54, 1717, "wzmiankowany przy załogach wojskowych w latach 1714–1716", "Rachunki przedelekcyjne"),
])

merge_or_add("Czarniecki", "N.", "JM P. Czarniecki", "Zamość / Wojsko", "oficer / dowódca załogi", [
    w(54, 1717, "wzmiankowany przy załogach wojskowych (626 zł 18 gr)", "Rachunki przedelekcyjne"),
])

merge_or_add("Frankowicz", "Kacper", "Kacper Frankowicz, Kacper Frankiewicz", "Miasto Kraśnik", "pisarz miejski", [
    w(54, 1717, "pisarz miejski obecny przy weryfikacji ekspens żydowskich", "Rachunki przedelekcyjne"),
    w(72, 1719, "obrany pisarzem miejskim", "Elekcja Magistratu"),
])

merge_or_add("Majer", "Szkolnik", "Majer Szkolnik", "Miasto Kraśnik", "szkolnik żydowski", [
    w(54, 1717, "rozliczył 4700 zł ekspens na żołnierzy (XII 1715 – III 1717) oraz podróż 135 zł", "Rachunki przedelekcyjne"),
    w(64, 1717, "wyszczególniony do przysięgi żydowskiej na Rodał", "Przysięga urzędników"),
])

merge_or_add("Podstarości", "N.", "JM P. Podstarości", "Klucz Kraśnicki", "podstarości", [
    w(54, 1717, "wzmiankowany przy podróży do Sandomierza (60 zł / 135 zł)", "Rachunki przedelekcyjne"),
])

merge_or_add("Blacha", "N.", "JM P. Blacha", "Wojsko / Kijowszczyzna", "rotmistrz", [
    w(54, 1717, "otrzymał od Żydów 12 talarów bitych (96 zł), korzenie (24 zł) i płótno śląskie (60 zł)", "Rachunki przedelekcyjne"),
])

merge_or_add("Podkomorzy Kijowski", "N.", "JM P. Podkomorzy Kijowski", "Kijowszczyzna / Wojsko", "podkomorzy kijowski", [
    w(54, 1717, "zwierzchnik rotmistrza Blachy", "Rachunki przedelekcyjne"),
])

merge_or_add("Młynarz", "Jan", "Młynarz Jan", "Miasto Kraśnik", "młynarz", [
    w(55, 1717, "potrącono mu 20 zł z regestru Jana Barankowicza (na dług 50 zł z 1708 r.)", "Rachunki przedelekcyjne"),
])

merge_or_add("Nowacki", "Matyasz", "Matyasz Nowacki", "Miasto Kraśnik", "burmistrz / rajca", [
    w(55, 1717, "potrącono 6 zł na dług 12 zł 15 gr", "Rachunki przedelekcyjne"),
])

merge_or_add("Macała", "Jerzy", "Jerzy Macała", "Miasto Kraśnik", "mieszkaniec / rzeźnik", [
    w(55, 1717, "potrącono 12 zł z regestru Jana Barankowicza", "Rachunki przedelekcyjne"),
])

merge_or_add("Solecki", "Kazimierz", "Kazimierz Solecki, Kazimierz Barankowicz", "Miasto Kraśnik", "szafarz miejski, burmistrz", [
    w(55, 1717, "szafarz z Mikołajem Żakiem (potrącenie 20 zł)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę (nr 2 i 3)", "Przysięga urzędników"),
    w(72, 1719, "obrany burmistrzem (4. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Żak", "Mikołaj", "Mikołaj Żak", "Miasto Kraśnik", "exactor, szafarz", [
    w(55, 1717, "szafarz z Kazimierzem Soleckim (2013–2014 -> 1713–1714)", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 4)", "Przysięga urzędników"),
])

merge_or_add("Tkaczyk", "Jędrzej", "Jędrzej Tkaczyk", "Miasto Kraśnik / Piasek", "mieszkaniec", [
    w(55, 1717, "potrącono 3 zł za 3 wozy siana z regestru Jakuba Zychy", "Rachunki przedelekcyjne"),
])

merge_or_add("Marcz", "Matyasz", "Matyasz Marcz?, Mazur?", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 16 zł za wieprza dla Sasów", "Rachunki przedelekcyjne"),
])

merge_or_add("Kaczor", "Matyasz", "Matyasz Kaczor?", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "wzmiankowany w rozliczeniach Przedmieścia Piasku (1717)", "Rachunki przedelekcyjne"),
])

merge_or_add("Tokarz", "Matyasz", "Matyasz Tokarz", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 19 zł na Sasy z Żydem", "Rachunki przedelekcyjne"),
])

merge_or_add("Jaszkiewicz", "Marcin", "Marcin Jaszkiewicz", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 6 zł za podwodę", "Rachunki przedelekcyjne"),
])

merge_or_add("Tokarz", "Wojciech", "Wojciech Tokarz", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 11 zł 20 gr (z Antonim) oraz 11 zł za słoninę Sasom", "Rachunki przedelekcyjne"),
])

merge_or_add("Antoni", "N.", "Antoni", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono mu z Wojciechem Tokarzem (11 zł 20 gr) oraz 2 zł od Jasia Jesia", "Rachunki przedelekcyjne"),
])

merge_or_add("Budzik", "N.", "Budzik", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 15 gr oraz 1 zł za czynsz", "Rachunki przedelekcyjne"),
])

merge_or_add("Mendalina", "N.", "Mendalina", "Przedmieście Piasek", "przedmieszczanka", [
    w(56, 1717, "potrącono 1 zł za mięso", "Rachunki przedelekcyjne"),
])

merge_or_add("Tokarz", "Wawrzyniec", "Wawrzyniec Tokarz", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 2 zł 20 gr za mięso", "Rachunki przedelekcyjne"),
])

merge_or_add("Jeś", "Jaś", "Jaś Jeś", "Przedmieście Piasek", "dziesiętnik / przedmieszczanin", [
    w(56, 1717, "potrącił ze składki 30 zł w r. 1715 (5 zł)", "Rachunki przedelekcyjne"),
])

merge_or_add("Łapka", "N.", "Łapka", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "otrzymał 4 zł 5 gr, 2 zł za chleb i 7 zł za chleb i krupy", "Rachunki przedelekcyjne"),
])

merge_or_add("Wiatr", "N.", "Wiatr", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 8 zł 15 gr za słoninę Sasom", "Rachunki przedelekcyjne"),
])

merge_or_add("Jeś", "Jan", "Jan Jeś", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 10 zł za słoninę Sasom", "Rachunki przedelekcyjne"),
])

merge_or_add("Tokarz", "Tomasz", "Tomasz Tokarz", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 15 zł 8 gr za słoninę Sasom", "Rachunki przedelekcyjne"),
])

merge_or_add("Rymarczyk", "N.", "Rymarczyk", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 12 zł za 3 wozy siana", "Rachunki przedelekcyjne"),
])

merge_or_add("Dębicki", "N.", "Dębicki", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 4 zł za wóz siana", "Rachunki przedelekcyjne"),
])

merge_or_add("Mordziałek", "N.", "Mordziałek?", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 2 zł za krupy", "Rachunki przedelekcyjne"),
])

merge_or_add("Czerw", "N.", "Czerw?", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 9 zł za owies", "Rachunki przedelekcyjne"),
])

merge_or_add("Gorayski", "N.", "Gorayski", "Przedmieście Piasek", "przedmieszczanin", [
    w(56, 1717, "potrącono 2 zł 9 gr do ćwierci mięsa", "Rachunki przedelekcyjne"),
])

merge_or_add("Wiatr", "Stanisław", "Stanisław Wiatr, Stan. Wiatrek", "Przedmieście Zarzecze", "dziesiętnik, przedmieszczanin", [
    w(57, 1717, "potrącono 24 zł gotowizny pożyczanej z dwu składek z X 1716 r.", "Rachunki przedelekcyjne"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 15)", "Przysięga urzędników"),
])

merge_or_add("Roszak", "Matyasz", "Matyasz Roszak", "Miasto Kraśnik / Przedmieścia", "szafarz / poborca", [
    w(57, 1717, "remanent dłużny miastu z 17 I 1714 r. (1 zł 7 gr)", "Długi szafarzy"),
])

merge_or_add("Wiatrek", "Szymon", "Szymon Wiatrek", "Przedmieście Zarzecze", "dziesiętnik, szafarz", [
    w(57, 1717, "remanent dłużny miastu z r. 1714 (35 zł 7 gr)", "Długi szafarzy"),
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 19)", "Przysięga urzędników"),
])

merge_or_add("Czyżyk", "N.", "Czyżyk, Zycha?", "Miasto Kraśnik", "wierzyciel miasta", [
    w(58, 1717, "dawny dług z 8 V 1706 r. (993 zł 8 gr, prowizja 1254 zł, suma Grzymałowskiego 500 zł, za ranę 44 zł)", "Rejestr długów miasta"),
])

merge_or_add("Morelowski", "Stanisław Antoni", "Stanisław Antoni Morelowski", "Ordynacja Zamoyska", "ekonom generalny, podczaszy winnicki", [
    w(58, 1717, "podpisał komisję w sprawie długu Czyżyka? z 1706 r.", "Rejestr długów miasta"),
])

merge_or_add("Grzymałowski", "N.", "Grzymałowski", "Miasto Kraśnik", "mieszczanin / płatnik", [
    w(58, 1717, "wzmiankowany przy sumie 500 zł w długu Czyżyka?", "Rejestr długów miasta"),
])

merge_or_add("Berko", "Batut", "Berko Batut?, Baruch?", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(58, 1717, "dług 487 zł z dokumentu z 4 V 1713 r.", "Rejestr długów miasta"),
    w(59, 1717, "doliczenie prowizji 173 zł z arendy (łącznie 607 zł)", "Rejestr długów miasta"),
])

merge_or_add("Pinkwas", "N.", "Pinkwas", "Miasto Kraśnik", "arendarz żydowski", [
    w(59, 1717, "wielki dług z r. 1706 (2313 zł 11 gr + prowizja 2541 zł + gotówka 1500 zł + 300 korcy pszenicy = 3054 zł)", "Rejestr długów miasta"),
])

merge_or_add("Rzeźnik", "Abram", "Abram Rzeźnik", "Miasto Kraśnik", "rzeźnik, wierzyciel żydowski", [
    w(59, 1717, "dług 80 zł (oddano 40 zł, reszty 40 zł)", "Rejestr długów miasta"),
])

merge_or_add("Wegner", "N.", "Wegner", "Lublin / Kraśnik", "obywatel ziemski lubelski i kraśnicki", [
    w(59, 1717, "wierzyciel miasta na 450 zł według dawnych dekretów", "Rejestr długów miasta"),
])

merge_or_add("Moszkowicz", "Hasz", "Hasz Moszkowicz", "Miasto Kraśnik", "stary obywatel kraśnicki, wierzyciel", [
    w(59, 1717, "wierzyciel miasta na 106 zł", "Rejestr długów miasta"),
])

merge_or_add("Wasilewski", "N.", "P. Wasilewski?, Brosiliński?", "Miasto Kraśnik", "wierzyciel", [
    w(59, 1717, "upomina się o dług 2623 zł za dokumentami", "Rejestr długów miasta"),
])

merge_or_add("Rojski", "Szymon", "Szymon Rojski?, Bójski?", "Miasto Kraśnik", "wierzyciel", [
    w(59, 1717, "wierzyciel miasta na 214 zł za dokumentami", "Rejestr długów miasta"),
])

merge_or_add("Dudinek", "Moszek", "Moszek Dudinek?, Rudinek?", "Miasto Kraśnik", "wierzyciel żydowski", [
    w(60, 1717, "wierzyciel miasta na 30 zł", "Rejestr długów miasta"),
])

merge_or_add("Łazarz", "Żyd", "Łazarz Żyd", "Miasto Kraśnik", "mieszkaniec żydowski", [
    w(60, 1717, "pretensja długu 152 zł bez podpisu na regestrach", "Rejestr długów miasta"),
])

merge_or_add("Połokowicz", "Adam", "Adam Połokowicz", "Miasto Kraśnik", "wójt, deputat na Trybunał Zamoyski", [
    w(60, 1717, "sprawa prowiantów saskich złożonych w jego domu", "Prowianty"),
    w(72, 1719, "obrany deputatem na Trybunał Zamoyski", "Elekcja Magistratu"),
])

merge_or_add("Sobkowski", "N.", "Sobkowski, Broszkowski?", "Miasto Kraśnik", "mieszkaniec", [
    w(61, 1717, "nakaz zwrotu zagrabionych fantów", "Ordynacja pokalkulacyjna"),
])

merge_or_add("Przyjmakowska", "N.", "Przyjmakowska?", "Miasto Kraśnik", "mieszkanka", [
    w(61, 1717, "nakaz zwrotu zagrabionych fantów", "Ordynacja pokalkulacyjna"),
])

merge_or_add("Maryanka", "N.", "Maryanka", "Miasto Kraśnik", "mieszkanka / wierzycielka", [
    w(61, 1717, "nakaz rozliczenia i zwrotu w sprawie zagrabionych fantów", "Ordynacja pokalkulacyjna"),
])

merge_or_add("Grymuza", "Jan", "Jan Grymuza", "Miasto Kraśnik", "szafarz", [
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 5)", "Przysięga urzędników"),
])

merge_or_add("Żuryński", "Matyasz", "Matyasz Żuryński", "Miasto Kraśnik", "szafarz, burmistrz", [
    w(64, 1717, "na liście składających przysięgę z rachunków (nr 6)", "Przysięga urzędników"),
])

merge_or_add("Piotrowski", "Paweł Stanisław", "Paweł Stan. Piotrowski", "Ordynacja Zamoyska", "starosta horodelski, podskarbi ordynacji, komisarz", [
    w(66, 1717, "określony jako nieboszczyk; jego symplę zagubiono", "Summaryusz"),
])

merge_or_add("Berko", "Moszkowicz", "Berko Moszkowicz", "Miasto Kraśnik", "arendarz Ratusza kraśnickiego", [
    w(66, 1717, "wzmiankowany w konkluzji przy arendzie Ratusza (200 zł/rok, 850 zł)", "Summaryusz"),
])

merge_or_add("Langiewicz", "N.", "P. Langiewicz", "Ordynacja Zamoyska", "komisarz delegowany do rachunków", [
    w(70, 1719, "komisarz prowadzący kalkulację z 1717 r. (od 10 XI 1712 do 30 IV 1717 r.)", "Elekcja / Prolog"),
    w(71, 1719, "wzmiankowany dług 390 zł zaciągnięty po jego rachunkach", "Rachunki przedelekcyjne"),
])

merge_or_add("Mrożek", "N.", "Mrożek?", "Miasto Kraśnik", "exactor / poborca", [
    w(71, 1719, "remanent 120 zł z wybranych składek", "Rachunki przedelekcyjne"),
])

merge_or_add("Wilk", "Adam", "Adam Wilk", "Miasto Kraśnik", "pisarz miejski, wójt", [
    w(72, 1719, "obrany na urząd wójtowski miasta Kraśnika", "Elekcja Magistratu"),
])

merge_or_add("Pilaszkiewicz", "Wawrzyniec", "Wawrzyniec Pilaszkiewicz", "Miasto Kraśnik", "burmistrz / rajca", [
    w(72, 1719, "obrany burmistrzem (1. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Zminda", "Michał", "Michał Zminda", "Miasto Kraśnik", "burmistrz", [
    w(72, 1719, "obrany burmistrzem (2. miejsce)", "Elekcja Magistratu"),
])

merge_or_add("Morowski", "Antoni", "Antoni Morowski, Mrożowski?", "Miasto Kraśnik", "szafarz miejski", [
    w(72, 1719, "obrany szafarzem miejskim z Szymonem Jankowiczem", "Elekcja Magistratu"),
])

merge_or_add("Jankowicz", "Szymon", "Szymon Jankowicz", "Miasto Kraśnik", "szafarz miejski", [
    w(72, 1719, "obrany szafarzem miejskim z Antonim Morowskim?", "Elekcja Magistratu"),
])

merge_or_add("Dzierżawca", "N.", "JPan Dzierżawca", "Klucz Kraśnicki", "dzierżawca klucza kraśnickiego", [
    w(72, 1719, "podpisujący uchwały składkowe według sympli", "Ordynacja miejska"),
    w(73, 1719, "instancja przyjmowania apelacji sądowych", "Ordynacja miejska"),
])

merge_or_add("Berczowicz", "Heyzyk", "Heyzyk Berczowicz?, Lynczowicz?", "Miasto Kraśnik", "arendarz Ratusza", [
    w(75, 1719, "trzymał prowent ratuszny, miał dekretowany dług 378 zł z 1717 r. (spłacono 94 zł)", "Ordynacja miejska"),
])

# Renumeracja lp 1..N
gen_list = []
for idx, k in enumerate(order, 1):
    p = profiles[k]
    p["lp"] = idx
    gen_list.append(p)

# Walidacja 0 duplikatów
assert len(gen_list) == len({(p["nazwisko"], p["imie"], p["miejsce"]) for p in gen_list}), "Wykryto duplikaty klucza tożsamości!"

# Walidacja 100% tokenów nawiasowych dla skanów 1..75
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j28_part3.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j28_part3.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j28_part3.json ({len(gen_list)} profili) i CSV. Pokrycie tokenów Partii 1–3: {total_tokens}/{total_tokens} (100%).")
