#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 (Finalna, skany #1-#318) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part12.json z wpisami ze skanów #301-#318,
tworzy gen_data_j29_part13.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part13.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part12.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1722–1827")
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


# #301–#305
merge_or_add("Paul", "Berkowicz", "Berkowicz, Paul Berkowicz", "Kraśnik", "obywatel kraśnicki", [
    w(301, 1746, "sprzedający półtora placu i 2 ławki w bóżnicy za 700 złp", "Sprzedaż placów i ławek"),
])
merge_or_add("Chana", "Berkowiczowa", "Berkowiczowa, Chana Berkowiczowa", "Kraśnik", "żona Paula Berkowicza", [
    w(301, 1746, "współsprzedająca place i ławki w bóżnicy za 700 złp", "Sprzedaż placów i ławek"),
])
merge_or_add("Jakub", "Moskowicz", "Moskowicz, Jakub Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(301, 1746, "współsprzedający place Kondrowskiego i Muszyńskiego", "Sprzedaż placów i ławek"),
])
merge_or_add("Moszek", "Abramowicz", "Abramowicz, Moszek Abramowicz", "Kraśnik", "obywatel kraśnicki", [
    w(301, 1746, "współsprzedający place Kondrowskiego i Muszyńskiego", "Sprzedaż placów i ławek"),
])
merge_or_add("Jakub", "Manuszewicz", "Manuszewicz [? / Monuszewicz], Jakub Manuszewicz [? / Monuszewicz]", "Kraśnik", "obywatel kraśnicki", [
    w(301, 1746, "nabywca półtora placu i 2 ławek w bóżnicy za 700 złp", "Sprzedaż placów i ławek"),
])
merge_or_add("Rechna", "Manuszewiczowa", "Rechna [? / Rechla]", "Kraśnik", "żona Jakuba Manuszewicza", [
    w(301, 1746, "współnabywczyni półtora placu i 2 ławek za 700 złp", "Sprzedaż placów i ławek"),
])
merge_or_add("Szmul", "Eliaszowicz", "Eliaszowicz, Szmul Eliaszowicz", "Kraśnik", "sąsiad w bóżnicy", [
    w(301, 1746, "właściciel sąsiedniej ławki w szkole męskiej", "Sąsiedztwo"),
])
merge_or_add("Nawsel", "Leyzorowicz", "Leyzorowicz, Nawsel Leyzorowicz", "Kraśnik", "sąsiad w bóżnicy", [
    w(301, 1746, "właściciel sąsiedniej ławki w szkole męskiej", "Sąsiedztwo"),
])
merge_or_add("Leybuś", "Wulwowicz", "Wulwowicz, Leybuś Wulwowicz", "Kraśnik", "sąsiad w bóżnicy", [
    w(301, 1746, "właściciel sąsiedniej ławki w szkole białogłowskiej", "Sąsiedztwo"),
])
merge_or_add("Wulw", "Faywlowicz", "Faywlowicz [?], Wulw Faywlowicz [?]", "Kraśnik", "sąsiad", [
    w(301, 1746, "właściciel sąsiedniego domostwa", "Sąsiedztwo"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz, Franciszek Potokowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(301, 1746, "burmistrz przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
    w(312, 1749, "burmistrz przy intromisji domu po Radziwiłowej", "Intromisja"),
])
merge_or_add("Antoni", "Jerzykowski", "Jerzykowski, Antoni Jerzykowski", "Kraśnik", "burmistrz kraśnicki", [
    w(301, 1746, "burmistrz przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
    w(312, 1749, "burmistrz przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "burmistrz przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Grzegorz Pilaszkiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(301, 1746, "burmistrz przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
    w(303, 1747, "burmistrz przy intromisji placu dla Mośka Irskowicza", "Intromisja"),
    w(311, 1749, "burmistrz przy testamencie Katarzyny Radziwiłowej", "Testament"),
    w(312, 1749, "burmistrz przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "brat stryjeczny i burmistrz przy sprzedaży niwki Radziwiłowej", "Sprzedaż niwki"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "ławnik kraśnicki", [
    w(301, 1746, "ławnik przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
])
merge_or_add("Maciej", "Laszkowicz", "Laszkowicz, Maciej Laszkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(301, 1746, "ławnik przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
    w(312, 1749, "ławnik przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "ławnik przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz miejski", [
    w(301, 1746, "pisarz przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
    w(303, 1747, "pisarz przy intromisji placu dla Mośka Irskowicza", "Intromisja"),
    w(311, 1749, "pisarz przy testamencie Katarzyny Radziwiłowej", "Testament"),
    w(312, 1749, "właściciel sąsiedniego sadu za Bramą Krakowską i pisarz", "Intromisja"),
    w(314, 1749, "pisarz przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Wojciech", "Pitar", "Pitar [? / Piskorz], Wojciech Pitar [? / Piskorz], Wojciech Pitar [?]", "Kraśnik", "sługa miejski", [
    w(301, 1746, "sługa miejski przy intromisji placów i ławek dla Manuszewicza", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "prezydent (1722–1724), burmistrz (1747)", [
    w(302, 1722, "prezydent podczas uchwalania składek z lat 1722–1724", "Regestr podatkowy"),
    w(303, 1747, "burmistrz przy intromisji placu dla Mośka Irskowicza", "Intromisja"),
])
merge_or_add("Andrzej", "Ignikowicz", "Ignikowicz [? / Ignatowicz], Andrzej Ignikowicz [? / Ignatowicz]", "Kraśnik", "szafarz miejski", [
    w(302, 1722, "szafarz wybierający składki i pogłówne w latach 1722–1724", "Regestr podatkowy"),
])
merge_or_add("Adam", "Głowacki", "Głowacki, Adam Głowacki", "Kraśnik", "szafarz miejski", [
    w(302, 1722, "szafarz wybierający składki i pogłówne w latach 1722–1723", "Regestr podatkowy"),
])
merge_or_add("Jakub", "Giżyński", "Giżyński, Jakub Giżyński", "Kraśnik", "prezydent kraśnicki (1723–1725)", [
    w(302, 1723, "prezydent podczas uchwalania składek z lat 1723–1725", "Regestr podatkowy"),
])
merge_or_add("Antoni", "Mrozowski", "Mrozowski, Antoni Mrozowski", "Kraśnik", "szafarz miejski", [
    w(302, 1724, "szafarz wybierający składkę i pogłówne w 1724 r.", "Regestr podatkowy"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "prezydent kraśnicki (1725)", [
    w(303, 1725, "prezydent podczas uchwalania składki z 1 XI 1725 r. (602 zł)", "Regestr podatkowy"),
])
merge_or_add("Antoni", "Zanieski", "Zanieski [? / Zalewski], Antoni Zanieski [? / Zalewski]", "Kraśnik", "mieszczanin", [
    w(303, 1747, "sprzedający plac pusty Mośkowi Irskowiczowi za 35 złp", "Sprzedaż placu"),
])
merge_or_add("Elc", "Abramowicz", "Abramowicz, Elc Abramowicz [?]", "Kraśnik", "sąsiad", [
    w(303, 1747, "właściciel sąsiedniego domu", "Sąsiedztwo"),
])
merge_or_add("Costek", "Abramowicz", "Abramowicz, Costek Abramowicz [?]", "Kraśnik", "sąsiad", [
    w(303, 1747, "właściciel sąsiedniego domu", "Sąsiedztwo"),
])
merge_or_add("Mosiek", "Irskowicz", "Irskowicz [? / Ickowicz], Mosiek Irskowicz [? / Ickowicz]", "Kraśnik", "obywatel kraśnicki", [
    w(303, 1747, "nabywca placu pustego za 35 złp", "Sprzedaż placu"),
])
merge_or_add("Andrzej", "Surowiak", "Surowiak, Andrzej Surowiak, Jędrzej Surowiak", "Kraśnik", "sługa miejski", [
    w(303, 1747, "sługa miejski przy intromisji placu dla Mośka Irskowicza", "Intromisja"),
    w(312, 1749, "sługa miejski przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(314, 1749, "sługa miejski przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Instytucja", "Konwent Kraśnicki Kanoników Regularnych Lateraneńskich", "Konwent Kraśnicki Kanoników Regularnych Lateraneńskich", "Kraśnik", "zgromadzenie zakonne", [
    w(304, 1731, "odbiorca wyderkafu od sumy 1025 złp zasądzonej przez Trybunał", "Kwitacje wyderkafowe"),
])
merge_or_add("Stanisław", "Ziemowski", "Ziemowski, ks. Stanisław Ziemowski", "Kraśnik", "ks. CRL", [
    w(304, 1731, "podpisujący kwitację wyderkafową z 13 I 1731 r.", "Kwitacje wyderkafowe"),
])
merge_or_add("Roman", "Lednicki", "Lednicki, ks. Roman Lednicki", "Kraśnik", "ks. CRL", [
    w(304, 1732, "podpisujący kwitację na 71 zł 22 gr 2 szel. z 2 I 1732 r.", "Kwitacje wyderkafowe"),
])
merge_or_add("Wojciech", "Forzuński", "Forzuński [? / Porzyński], ks. Wojciech Forzuński [? / Porzyński]", "Kraśnik", "ks. CRL", [
    w(305, 1733, "podpisujący kwitację na 71 zł 22 gr 2 szel. za rok 1733", "Kwitacje wyderkafowe"),
])
merge_or_add("Marcin", "Kraszyński", "Kraszyński, ks. Marcin Kraszyński", "Kraśnik", "ks. CRL", [
    w(305, 1734, "podpisujący kwitację na 71 zł 22 gr 2 szel. za rok 1734", "Kwitacje wyderkafowe"),
])
merge_or_add("Józef", "Pałkowski", "Pałkowski, ks. Józef Pałkowski", "Kraśnik", "ks. CRL", [
    w(305, 1735, "podpisujący kwitację na 71 zł 22 gr 2 szel. za rok 1735", "Kwitacje wyderkafowe"),
])
merge_or_add("Melani", "Kordacki", "Kordacki, ks. Melani Kordacki", "Kraśnik", "ks. CRL, proboszcz kraśnicki", [
    w(305, 1736, "odbiorca wyderkafu za rok 1736 od mieszczan i Żydów", "Kwitacje wyderkafowe"),
    w(306, 1736, "proboszcz podpisujący kwitacje za lata 1736–1739", "Kwitacje wyderkafowe"),
    w(307, 1741, "proboszcz podpisujący kwitację za rok 1740", "Kwitacje wyderkafowe"),
])

# #306–#318
merge_or_add("Patrycyusz", "Procewicz", "Procewicz, ks. Patrycyusz Procewicz", "Kraśnik / Polska", "ks., prałat generalny, doktor teologii", [
    w(306, 1736, "autor dekretu wizytacyjnego z 30 VI 1736 r. o poborze wyderkafu przez proboszcza", "Kwitacje wyderkafowe"),
])
merge_or_add("Tomasz", "Banaszowski", "Banaszowski, ks. Tomasz Banaszowski, ks. Tomasz Banaszowski [Banaszewski], Banaszewski", "Kraśnik", "ks. CRL, proboszcz kraśnicki", [
    w(307, 1742, "proboszcz kwitujący po 71 zł 25 gr 2 szel. za lata 1741, 1742, 1744, 1745", "Kwitacje wyderkafowe"),
    w(308, 1746, "proboszcz kwitujący 2 VIII 1746 r. za 4 lata Bractwa Imienia Jezus (po 14 zł)", "Kwitacje wyderkafowe"),
])
merge_or_add("Melani", "Malczewski", "Malczewski, ks. Melani Malczewski", "Kraśnik", "ks. CRL, proboszcz kraśnicki, przeor nieświeski [?]", [
    w(308, 1747, "proboszcz kwitujący po 71 zł 25 gr za lata 1746–1748", "Kwitacje wyderkafowe"),
    w(309, 1750, "proboszcz kwitujący po 71 zł 25 gr 1 szel. za lata 1749–1753", "Kwitacje wyderkafowe"),
    w(310, 1755, "proboszcz kwitujący wyderkaf za lata 1754–1756", "Kwitacje wyderkafowe"),
])
merge_or_add("Instytucja", "Bractwo Imienia Jezus i Różańcowe", "Bractwo Imienia Jezus i Różańcowe", "Kraśnik", "bractwa kościelne", [
    w(308, 1746, "odbiorcy po 14 zł rocznie z miejskiego wyderkafu", "Kwitacje wyderkafowe"),
])
merge_or_add("Bernard", "Krzykowski", "Krzykowski, ks. Bernard Krzykowski", "Kraśnik", "ks. CRL, proboszcz kraśnicki", [
    w(310, 1760, "proboszcz kwitujący po 71 zł 25 gr 1 szel. za lata 1760–1762", "Kwitacje wyderkafowe"),
])
merge_or_add("Katarzyna", "z Pilaszkiewiczów Radziwiłowa", "Radziwiłowa, Katarzyna z Pilaszkiewiczów Radziwiłowa", "Kraśnik", "mieszczka kraśnicka, testatorka", [
    w(311, 1749, "testatorka przekazująca niwkę na pogrzeb i domek pasierbicy Joannie Kępinej", "Testament"),
    w(312, 1749, "zmarła testatorka podpisująca testament krzyżykiem", "Testament"),
    w(313, 1749, "sprzedająca niwkę Chmarowiczowską Mikołajowi Biegajowi za 100 zł", "Sprzedaż niwki"),
    w(315, 1749, "zmarła, której pogrzeb rozliczono na 70 zł", "Rachunek pogrzebu"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "wójt kraśnicki", [
    w(311, 1749, "wójt delegujący burmistrzów do testamentu Radziwiłowej", "Testament"),
    w(312, 1749, "wójt delegujący komisję do zapisu niwki Chmarowiczowskiej", "Sprzedaż niwki"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołaj Biegaj", "Kraśnik", "burmistrz kraśnicki", [
    w(311, 1749, "burmistrz wyznaczony do sprawienia pogrzebu Radziwiłowej z niwki za 100 zł", "Testament"),
    w(312, 1749, "burmistrz przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "nabywca niwki Chmarowiczowskiej za 100 zł", "Sprzedaż niwki"),
    w(315, 1749, "nabywca niwki finansujący pogrzeb Radziwiłowej (70 zł)", "Rachunek pogrzebu"),
])
merge_or_add("Józef", "Szymkowski", "Szymkowski, ks. Józef Szymkowski", "Kraśnik", "ks. CRL, przeor i promotor Różańca", [
    w(311, 1749, "przeor obecny przy testamencie Katarzyny Radziwiłowej", "Testament"),
    w(315, 1749, "przeor rozliczający rachunek pogrzebu Radziwiłowej (70 zł)", "Rachunek pogrzebu"),
])
merge_or_add("Jan", "Szubartowski", "Szubartowski, Jan Szubartowski", "Kraśnik", "ławnik kraśnicki, sąsiad", [
    w(311, 1749, "ławnik obecny przy testamencie Katarzyny Radziwiłowej", "Testament"),
    w(313, 1749, "ławnik przy sprzedaży niwki Chmarowiczowskiej", "Sprzedaż niwki"),
    w(314, 1749, "właściciel sąsiedniej ćwierci na Górach", "Sąsiedztwo"),
])
merge_or_add("Dominik", "Frankiewicz", "Frankiewicz, Dominik Frankiewicz", "Kraśnik", "organista kraśnicki", [
    w(311, 1749, "organista obecny przy testamencie Katarzyny Radziwiłowej", "Testament"),
])
merge_or_add("Szymon", "Brzozowski", "Brzozowski [? / Brzezowski], Szymon Brzozowski [? / Brzezowski]", "Kraśnik / Góry", "mieszczanin", [
    w(311, 1749, "odbiorca 30 zł długu z ceny niwki Chmarowiczowskiej", "Testament"),
    w(313, 1749, "wierzyciel spłacany 30 zł przez Mikołaja Biegaja", "Sprzedaż niwki"),
    w(314, 1749, "nabywca niwki na Górach od Rodzenków za 76 złp", "Sprzedaż niwki"),
])
merge_or_add("Joanna", "z Wilgockich Kępina", "Kępina, Joanna Kępina, Joanna z Wilgockich", "Kraśnik", "pasierbica Radziwiłowej, żona Jędrzeja Kępy", [
    w(311, 1749, "obdarowana testamentem domkiem z gruntem i ruchomościami", "Testament"),
    w(312, 1749, "odbiorczyni intromisji domku za Bramą Krakowską", "Intromisja"),
])
merge_or_add("Pani", "Chmarowiczowa", "Chmarowiczowa, Pani Chmarowiczowa", "Kraśnik", "wujna Katarzyny Radziwiłowej", [
    w(312, 1749, "upoważniona w testamencie do swobodnego dysponowania sadkiem", "Testament"),
])
merge_or_add("N.", "Stachowicz", "Stachowicz", "Kraśnik", "sąsiad za Bramą Krakowską", [
    w(312, 1749, "właściciel sąsiedniego sadu za Bramą Krakowską", "Sąsiedztwo"),
])
merge_or_add("Jędrzej", "Kępa", "Kępa, Jędrzej Kępa", "Kraśnik", "mąż Joanny z Wilgockich", [
    w(312, 1749, "współodbiorca intromisji domku i ogródka za Bramą Krakowską", "Intromisja"),
])
merge_or_add("Antoni", "Wilgocki", "Wilgocki, Antoni Wilgocki", "Kraśnik", "nieboszczyk ojciec Joanny Kępinej", [
    w(312, 1749, "zmarły objęty fundacją 30 Mszy św.", "Intromisja"),
])
merge_or_add("Antoni", "Tokarczyk", "Tokarczyk, Antoni Tokarczyk, Antoni Tokarz", "Kraśnik", "ławnik kraśnicki", [
    w(312, 1749, "ławnik przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "ławnik przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michał Grymuza", "Kraśnik", "ławnik kraśnicki", [
    w(312, 1749, "ławnik przy intromisji domu po Radziwiłowej", "Intromisja"),
    w(313, 1749, "ławnik przy intromisji niwki Chmarowiczowskiej", "Intromisja"),
])
merge_or_add("Maryanna", "Biegajowa", "Biegajowa, Maryanna Biegajowa", "Kraśnik", "żona Mikołaja Biegaja", [
    w(313, 1749, "współnabywczyni niwki Chmarowiczowskiej za 100 zł", "Sprzedaż niwki"),
])
merge_or_add("Jakub", "Zimniak", "Zimniak, Jakub Zimniak", "Kraśnik / Podlesie", "sąsiad", [
    w(313, 1749, "właściciel sąsiedniej niwki na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Stanisław", "Rodzenek", "Rodzenek, Stanisław Rodzenek", "Kraśnik / Góry", "młodzian, przedmieszczanin", [
    w(314, 1749, "sprzedający z ramienia matki niwkę na Górach za 76 złp", "Sprzedaż niwki"),
])
merge_or_add("Paweł", "Skalczyk", "Skalczyk, Paweł Skalczyk", "Kraśnik / Góry", "szwagier Stanisława Rodzenka", [
    w(314, 1749, "współsprzedający niwkę na Górach za 76 złp", "Sprzedaż niwki"),
])
merge_or_add("Maryanna", "Rodzenkowa", "Rodzenkowa, Maryanna Rodzenkowa", "Kraśnik / Góry", "wdowa, chora matka", [
    w(314, 1749, "właścicielka niwki na Górach sprzedanej za 76 złp", "Sprzedaż niwki"),
])
merge_or_add("Wojciech", "Potokowicz", "Potokowicz, Wojciech Potokowicz", "Kraśnik / Góry", "sąsiad", [
    w(314, 1749, "właściciel sąsiedniej niwki na Górach", "Sąsiedztwo"),
])
merge_or_add("Katarzyna", "Brzozowska", "Brzozowska, Katarzyna Brzozowska", "Kraśnik / Góry", "żona Szymona Brzozowskiego", [
    w(314, 1749, "współnabywczyni niwki na Górach za 76 złp", "Sprzedaż niwki"),
])
merge_or_add("N.", "Eliaszowa", "Eliaszowa", "Kraśnik", "Żydówka, wierzycielka", [
    w(315, 1749, "odbiorczyni 1 zł 5 gr długu z rachunku pogrzebu Radziwiłowej", "Rachunek pogrzebu"),
])
merge_or_add("Feliks", "Dolinowski", "Dolinowski [? / Doliński], Feliks Dolinowski [? / Doliński]", "Kraśnik", "sędzia pokoju pow. kraśnickiego (1827)", [
    w(316, 1827, "podpisujący atestację zamknięcia księgi nr 13 dnia 14 VII 1827 r.", "Atestacja urzędowa"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part13.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part13.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part13.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part13.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
