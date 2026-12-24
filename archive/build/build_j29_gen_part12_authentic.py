#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 (skany #1-#300) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part11.json z wpisami ze skanów #276-#300,
tworzy gen_data_j29_part12.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part12.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part11.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1730–1746")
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


# #276–#280
merge_or_add("Herszko", "Ożyjowicz", "Ożyjowicz, Herszko Ożyjowicz", "Kraśnik", "obywatel kraśnicki", [
    w(276, 1744, "uwolniony od kary jako chory umysłowo, oddany pod dozór Kahału", "Dekret komisarski"),
])
merge_or_add("Instytucja", "Kahał Kraśnicki", "Kahał Kraśnicki", "Kraśnik", "władze gminy żydowskiej", [
    w(276, 1744, "zobowiązany do pilnego dozoru nad Herszkiem Ożyjowiczem", "Dekret komisarski"),
])
merge_or_add("Tomasz", "Banaszowski", "Banaszowski, ks. Tomasz Banaszowski", "Kraśnik", "kanonik lateraneński, proboszcz kraśnicki", [
    w(276, 1744, "składający skargi na Żydów i pretensje o dziesięciny i skopczyznę", "Dekret komisarski"),
    w(277, 1744, "podpisujący dekret komisarski z 3 II 1744 r.", "Dekret komisarski"),
])
merge_or_add("Tomasz", "Zamoyski", "Zamoyski, Tomasz Zamoyski", "Zamość / Kraśnik", "ordynat zamoyski", [
    w(276, 1744, "adresat postulatów komisji w sprawach kościelnych", "Dekret komisarski"),
    w(282, 1744, "aprobujący z 23 VIII 1744 r. dawny zakaz zabudowy z 1730 r.", "Oblata listu"),
])
merge_or_add("Michał", "Runczewski", "Runczewski [? / Dunczewski], ks. Michał Runczewski [? / Dunczewski]", "Chełm / Zamość", "kanonik chełmski i zamoyski, komisarz", [
    w(277, 1744, "komisarz podpisujący dekret z 3 II 1744 r. w Kraśniku", "Dekret komisarski"),
])
merge_or_add("Jacek", "Hondzyński", "Hondzyński, Jacek Hondzyński", "Zakroczym / Kraśnik", "cześnik zakroczymski, komisarz", [
    w(277, 1744, "komisarz podpisujący dekret z 3 II 1744 r. w Kraśniku", "Dekret komisarski"),
])
merge_or_add("Jakub", "Piotrowski", "Piotrowski, Jakub Piotrowski", "Kraśnik", "ekonom ordynacji, delegowany", [
    w(277, 1744, "delegat komisji podpisujący dekret z 3 II 1744 r.", "Dekret komisarski"),
    w(282, 1744, "poświadczający autentyczność listu z 23 VIII 1744 r.", "Oblata listu"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz, Franciszek Potokowicz", "Kraśnik", "burmistrz kraśnicki, deputat", [
    w(278, 1744, "obrany burmistrzem 25 IV 1744 r.", "Elekcja magistratu"),
    w(286, 1744, "burmistrz przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(287, 1745, "burmistrz przy intromisji niwki Truskawińskiej", "Intromisja"),
    w(289, 1745, "burmistrz przy intromisji chałupy Ćwieki", "Intromisja"),
    w(290, 1745, "burmistrz przy intromisji domu Strzałkowskich", "Intromisja"),
    w(294, 1746, "burmistrz deputat przy dziale spadkowym Jayczyków", "Dział spadkowy"),
    w(296, 1746, "burmistrz przy intromisji sznura na Rzeczycy", "Intromisja"),
    w(299, 1746, "burmistrz przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
])
merge_or_add("Antoni", "Jerzykowski", "Jerzykowski, Antoni Jerzykowski", "Kraśnik", "burmistrz, prezydent kraśnicki", [
    w(278, 1744, "obrany burmistrzem 25 IV 1744 r.", "Elekcja magistratu"),
    w(284, 1744, "prezydent przy zapisie Anny Banaszkowej", "Zapis bracki"),
    w(286, 1744, "burmistrz przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(289, 1745, "burmistrz przy intromisji chałupy Ćwieki", "Intromisja"),
    w(290, 1745, "burmistrz przy intromisji domu Strzałkowskich", "Intromisja"),
    w(299, 1746, "burmistrz przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "burmistrz przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Grzegorz Pilaszkiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(278, 1744, "obrany burmistrzem 25 IV 1744 r.", "Elekcja magistratu"),
    w(284, 1744, "burmistrz przy zapisie Anny Banaszkowej", "Zapis bracki"),
    w(286, 1744, "burmistrz przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(287, 1745, "burmistrz przy intromisji niwki Truskawińskiej", "Intromisja"),
    w(290, 1745, "burmistrz przy intromisji domu Strzałkowskich", "Intromisja"),
    w(299, 1746, "burmistrz przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "burmistrz przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołaj Biegaj", "Kraśnik", "burmistrz kraśnicki, opiekun, deputat", [
    w(278, 1744, "obrany burmistrzem 25 IV 1744 r.", "Elekcja magistratu"),
    w(284, 1744, "burmistrz przy zapisie Anny Banaszkowej", "Zapis bracki"),
    w(286, 1744, "burmistrz przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(289, 1745, "burmistrz obejmujący w opiekę domek Strzałkowskich", "Opieka"),
    w(290, 1745, "opiekun sprzedający domek Strzałkowskich za 120 zł", "Sprzedaż opiekuńcza"),
    w(294, 1746, "burmistrz deputat przy dziale spadkowym Jayczyków", "Dział spadkowy"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "wójt kraśnicki", [
    w(278, 1744, "obrany wójtem 25 IV 1744 r.", "Elekcja magistratu"),
    w(287, 1745, "wójt przy rozliczeniu długu Strzałkowskich", "Dług bracki"),
    w(294, 1746, "wójt przechowujący 21 zł dla braci Jayczyków", "Dział spadkowy"),
])
merge_or_add("Mikołaj", "Okun", "Okun, Mikołaj Okun", "Kraśnik", "ławnik kraśnicki", [
    w(278, 1744, "obrany ławnikiem 25 IV 1744 r.", "Elekcja magistratu"),
    w(286, 1744, "ławnik przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(290, 1745, "ławnik przy intromisji domu Strzałkowskich", "Intromisja"),
    w(296, 1746, "ławnik przy intromisji sznura na Rzeczycy", "Intromisja"),
    w(299, 1746, "ławnik przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "ławnik kraśnicki", [
    w(278, 1744, "obrany ławnikiem 25 IV 1744 r.", "Elekcja magistratu"),
    w(283, 1741, "ławnik przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
    w(286, 1744, "ławnik przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(290, 1745, "ławnik przy intromisji domu Strzałkowskich", "Intromisja"),
    w(299, 1746, "ławnik przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "ławnik przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Mikołaj", "Grzymek", "Grzymek, Mikołaj Grzymek", "Kraśnik", "ławnik, podskarbi bracki", [
    w(278, 1744, "obrany ławnikiem 25 IV 1744 r.", "Elekcja magistratu"),
    w(286, 1744, "ławnik przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(287, 1745, "ławnik i podskarbi bracki przy sprawie Strzałkowskich", "Intromisja / Dług"),
    w(289, 1745, "ławnik przy intromisji chałupy Ćwieki", "Intromisja"),
    w(290, 1745, "ławnik przy intromisji domu Strzałkowskich", "Intromisja"),
])
merge_or_add("Maciej", "Laszkowicz", "Laszkowicz, Maciej Laszkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(278, 1744, "obrany ławnikiem 25 IV 1744 r.", "Elekcja magistratu"),
    w(286, 1744, "ławnik przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(289, 1745, "ławnik przy intromisji chałupy Ćwieki", "Intromisja"),
    w(299, 1746, "ławnik przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "ławnik przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Wojciech", "Potokowicz", "Potokowicz, Wojciech Potokowicz", "Kraśnik", "ławnik kraśnicki", [
    w(278, 1744, "obrany ławnikiem 25 IV 1744 r.", "Elekcja magistratu"),
    w(286, 1744, "ławnik przy intromisji chałupy Dąbrowskiego", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "deputat na Trybunał Zamoyski", [
    w(278, 1744, "obrany deputatem na Trybunał Zamoyski 25 IV 1744 r.", "Elekcja magistratu"),
    w(284, 1744, "dłużnik Anny Banaszkowej na 60 zł zapisane Bractwu", "Zapis bracki"),
    w(290, 1745, "właściciel sąsiedniego ogrodu za Bramą Sandomierską", "Sąsiedztwo"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "pisarz miejski", [
    w(278, 1744, "obrany pisarzem miejskim 25 IV 1744 r.", "Elekcja magistratu"),
    w(283, 1741, "pisarz przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
    w(286, 1744, "pisarz przy intromisji chałupy Dąbrowskiego", "Intromisja"),
    w(287, 1745, "pisarz przy intromisji niwki Truskawińskiej", "Intromisja"),
    w(289, 1745, "pisarz przy intromisji chałupy Ćwieki", "Intromisja"),
    w(290, 1745, "pisarz przy intromisji domu Strzałkowskich", "Intromisja"),
    w(296, 1746, "pisarz przy intromisji sznura na Rzeczycy", "Intromisja"),
    w(299, 1746, "pisarz przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "pisarz przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Józef", "Godowski", "Godowski, Józef Godowski", "Kraśnik", "exaktor (szafarz) miejski", [
    w(278, 1744, "obrany exaktorem (szafarzem) 25 IV 1744 r.", "Elekcja magistratu"),
])
merge_or_add("Michał", "Soponiak", "Soponiak, Michał Soponiak", "Kraśnik", "exaktor (szafarz) miejski", [
    w(278, 1744, "obrany exaktorem (szafarzem) 25 IV 1744 r.", "Elekcja magistratu"),
])
merge_or_add("Mikołaj", "Nowaczek", "Nowaczek, Mikołaj Nowaczek", "Kraśnik / Zarzecze", "przedmieszczanin", [
    w(279, 1744, "ojczym Wawrzyńca Starobrata dochodzący praw do ćwierci na Zarzeczu", "Wywód genealogiczny"),
])
merge_or_add("Anna", "Nowaczkowa", "Nowaczkowa, Anna Nowaczkowa", "Kraśnik / Zarzecze", "żona Mikołaja Nowaczka (dawniej Starobratowa)", [
    w(279, 1744, "matka Wawrzyńca Starobrata i wdowa po Łukaszu Starobracie", "Wywód genealogiczny"),
])
merge_or_add("Łukasz", "Starobrat", "Starobrat, Łukasz Starobrat", "Kraśnik", "nieboszczyk", [
    w(279, 1744, "pierwszy mąż Anny Nowaczkowej, ojciec Wawrzyńca", "Wywód genealogiczny"),
])
merge_or_add("Wawrzyniec", "Starobrat", "Starobrat, Wawrzyniec Starobrat", "Kraśnik / Zarzecze", "sukcesor na Zarzeczu", [
    w(279, 1744, "uznany za bliższego sukcesora ćwierci na Zarzeczu po Wojciechu Starobracie", "Wywód genealogiczny"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik / Rzeczyca", "świadek, przedmieszczanin", [
    w(279, 1744, "sędziwy świadek zeznający genealogię Starobratów", "Wywód genealogiczny"),
    w(296, 1746, "sprzedający sznur na Rzeczycy Jędrzejowi Rzadkowskiemu za 26 złp", "Sprzedaż sznura"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik", "świadek, przyjaciel", [
    w(279, 1744, "sędziwy świadek zeznający genealogię Starobratów", "Wywód genealogiczny"),
    w(294, 1746, "przyjaciel przy dziale spadkowym braci Jayczyków", "Dział spadkowy"),
])
merge_or_add("Wojciech", "Starobrat", "Starobrat, Wojciech Starobrat", "Kraśnik / Zarzecze", "nieboszczyk", [
    w(279, 1744, "zmarły bezpotomnie właściciel ćwierci na Zarzeczu", "Wywód genealogiczny"),
])
merge_or_add("Symon", "Starobrat", "Starobrat, Symon Starobrat", "Kraśnik", "nieboszczyk", [
    w(279, 1744, "brat Wojciecha, dziad stryjeczny Wawrzyńca Starobrata", "Wywód genealogiczny"),
])
merge_or_add("N.", "Woycikówna", "Woycikówna", "Kraśnik", "zmarła żona Wojciecha Starobrata", [
    w(279, 1744, "zmarła żona Wojciecha Starobrata", "Wywód genealogiczny"),
])
merge_or_add("Jan", "Czelej", "Czelej, Jan Czelej", "Kraśnik", "mąż krewnej Starobratów, przyjaciel", [
    w(279, 1744, "strona przegrana w sporze o ćwierć po Wojciechu Starobracie", "Wywód genealogiczny"),
    w(294, 1746, "przyjaciel przy dziale spadkowym braci Jayczyków", "Dział spadkowy"),
])
merge_or_add("Wojciech", "Stec", "Stec, Wojciech Stec", "Wilkołaz / Kraśnik", "gumienny z Wilkołaza", [
    w(280, 1744, "ofiarodawca 100 zł dla Bractwa Różańcowego", "Fundacja pobożna"),
    w(281, 1744, "podpisujący krzyżykiem fundację 100 zł", "Fundacja pobożna"),
])
merge_or_add("Józef", "Pałkowski", "Pałkowski, ks. Józef Pałkowski", "Kraśnik", "promotor i przeor Bractwa Różańcowego", [
    w(280, 1744, "odbiorca 100 zł fundacji Wojciecha Steca", "Fundacja pobożna"),
    w(284, 1744, "pełnomocnik do odbioru 60 zł na chorągiew bracką", "Zapis bracki"),
    w(287, 1745, "przeor przy sprawie długu brackiego Strzałkowskich", "Dług bracki"),
])
merge_or_add("Maciej", "Kamiński", "Kamiński, Maciej Kamiński", "Kraśnik / Wilkołaz", "administrator klucza kraśnickiego i wilkołaskiego", [
    w(280, 1744, "świadek przekazania 100 zł fundacji Wojciecha Steca", "Fundacja pobożna"),
])
merge_or_add("Jakub", "Sawicki", "Sawicki, Jakub Sawicki", "Kraśnik / Wilkołaz", "administrator klucza kraśnickiego i wilkołaskiego", [
    w(280, 1744, "świadek przekazania 100 zł fundacji Wojciecha Steca", "Fundacja pobożna"),
])

# #281–#285
merge_or_add("Anna", "Stecowa", "Stecowa, Anna Stecowa", "Wilkołaz", "żona Wojciecha Steca", [
    w(281, 1744, "objęta modlitwami fundacji męża Wojciecha Steca", "Fundacja pobożna"),
])
merge_or_add("Sebastyan", "z fundacji Steca", "Sebastyan", "Wilkołaz", "nieboszczyk", [
    w(281, 1744, "zmarły objęty wieczystą Mszą św. z fundacji Steca", "Fundacja pobożna"),
])
merge_or_add("Maryanna", "z fundacji Steca", "Maryanna", "Wilkołaz", "nieboszczka", [
    w(281, 1744, "zmarła objęta wieczystą Mszą św. z fundacji Steca", "Fundacja pobożna"),
])
merge_or_add("Stefan", "z fundacji Steca", "Stefan", "Wilkołaz", "nieboszczyk", [
    w(281, 1744, "zmarły objęty wieczystą Mszą św. z fundacji Steca", "Fundacja pobożna"),
])
merge_or_add("Franciszek", "Chubelec", "Chubelec [? / Kubełek], Franciszek Chubelec [? / Kubełek]", "Wilkołaz / Kraśnik", "szwagier Wojciecha Steca", [
    w(281, 1744, "świadek fundacji podpisujący krzyżykiem", "Fundacja pobożna"),
])
merge_or_add("Jan", "Jeziorkowski", "Jeziorkowski, Jan Jeziorkowski", "Kraśnik", "oficjalista ordynacji", [
    w(282, 1730, "adresat listu Michała Zamoyskiego o zakazie zabudowy", "Oblata listu"),
])
merge_or_add("Mosiek", "Maryanczyn", "Maryanczyn, Mosiek Maryanczyn", "Kraśnik", "syn Maryanny", [
    w(282, 1730, "budujący bezprawnie w tyle domów Pinkwasowych i Ficowych", "Oblata listu"),
])
merge_or_add("Michał", "Zamoyski", "Zamoyski, Michał Zamoyski", "Zamość", "łowczy koronny", [
    w(282, 1730, "wystawca listu z 20 V 1730 r. zakazującego zabudowy", "Oblata listu"),
])
merge_or_add("Nosyn", "Moskowicz", "Moskowicz, Nosyn Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(282, 1741, "wystawca zapisu placu pustego (oblata 1744)", "Oblata ekstraktu"),
    w(283, 1741, "sprzedający plac pusty w ul. Lubelskiej za 210 złp", "Oblata zapisu"),
])
merge_or_add("Royza", "Moskowiczówna", "Moskowiczówna, Royza Moskowiczówna", "Kraśnik", "siostra Nosyna", [
    w(283, 1741, "wyłączona z roszczeń do placu przy ul. Lubelskiej", "Oblata zapisu"),
])
merge_or_add("Berek", "Majerowicz", "Majerowicz, Berek Majerowicz", "Kraśnik", "sąsiad w ul. Lubelskiej", [
    w(283, 1741, "właściciel sąsiedniego domu w ul. Lubelskiej", "Sąsiedztwo"),
])
merge_or_add("Abram", "Moskowicz", "Moskowicz, Abram Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(283, 1741, "nabywca placu pustego w ul. Lubelskiej za 210 złp", "Oblata zapisu"),
])
merge_or_add("Lea", "z Pinkwasów", "z Pinkwasów, Lea z Pinkwasów", "Kraśnik", "żona Abrama Moskowicza", [
    w(283, 1741, "współnabywczyni placu pustego w ul. Lubelskiej za 210 złp", "Oblata zapisu"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "burmistrz kraśnicki, nieboszczyk", [
    w(283, 1741, "burmistrz przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
    w(290, 1745, "zmarły były właściciel domku za Bramą Sandomierską", "Sprzedaż opiekuńcza"),
])
merge_or_add("Franciszek", "Kosidło", "Kosidło, Franciszek Kosidło", "Kraśnik", "burmistrz kraśnicki", [
    w(283, 1741, "burmistrz przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
])
merge_or_add("Adam", "Soponiak", "Soponiak, Adam Soponiak", "Kraśnik", "burmistrz kraśnicki, sąsiad", [
    w(283, 1741, "burmistrz przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
    w(292, 1745, "właściciel sąsiedniego domku blisko miasta", "Sąsiedztwo"),
])
merge_or_add("Józef", "Laszkowicz", "Laszkowicz, Józef Laszkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(283, 1741, "ławnik przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
])
merge_or_add("Andrzej", "Surowiak", "Surowiak, Andrzej Surowiak, Jędrzej Surowiak", "Kraśnik", "sługa miejski", [
    w(283, 1741, "sługa miejski przy intromisji placu dla Abrama Moskowicza", "Intromisja"),
    w(286, 1744, "sługa miejski przy intromisji chałupy Dąbrowskiego", "Intromisja"),
])
merge_or_add("Aroń", "Lewkowicz", "Lewkowicz, Aroń Lewkowicz", "Kraśnik", "kupiec sukienniczy", [
    w(284, 1743, "sprzedający sukno niebieskie i granatowe za 98 zł 15 gr", "Kwit sukienniczy"),
])
merge_or_add("Stanisław", "Wybranowski", "Wybranowski, Stanisław Wybranowski", "Kraśnik", "szlachcic/nabywca sukna", [
    w(284, 1743, "wystawca kwitu na sukno za 98 zł 15 gr u Aronia Lewkowicza", "Kwit sukienniczy"),
])
merge_or_add("Anna", "Banaszkowa", "Banaszkowa, Anna Banaszkowa", "Kraśnik", "ofiarodawczyni", [
    w(284, 1744, "zapisująca 60 zł na chorągiew Bractwa Różańcowego", "Zapis bracki"),
])
merge_or_add("Antoni", "Tokarczyk", "Tokarczyk, Antoni Tokarczyk", "Kraśnik", "zięć Anny Banaszkowej, brat stryjeczny", [
    w(284, 1744, "świadek zapisu teściowej 60 zł dla Bractwa (krzyżyk)", "Zapis bracki"),
    w(294, 1746, "jeden z dwóch braci stryjecznych przy dziale Jayczyków", "Dział spadkowy"),
])
merge_or_add("Nausel", "Leyzorowicz", "Leyzorowicz, Nausel Leyzorowicz", "Kraśnik", "obywatel kraśnicki", [
    w(285, 1744, "sprzedający chałupę i ogród Foxowski za 150 złp", "Sprzedaż ogrodu"),
])
merge_or_add("Franciszek", "Grzymała Dzierżanowski", "Dzierżanowski, Franciszek Grzymała Dzierżanowski", "Kraśnik / Zamość", "komisarz generalny Ordynacji Zamoyskiej", [
    w(285, 1744, "wydający konsens Nauselowi Leyzorowiczowi na ogród Foxowski", "Wzmianka"),
])
merge_or_add("Stanisław", "Myśliwiec", "Myśliwiec, Stanisław Myśliwiec", "Kraśnik", "były właściciel ogrodu Foxowskiego", [
    w(285, 1744, "dawny właściciel ogrodu zajętego w długu przez Nausela", "Wzmianka"),
])
merge_or_add("N.", "Barankowicz", "Barankowicz", "Kraśnik / Podlesie", "bednarz, sąsiad", [
    w(285, 1744, "właściciel sąsiedniego gruntu na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Wawrzyniec", "Pazdyka", "Pazdyka, Wawrzyniec Pazdyka", "Kraśnik / Podlesie", "sąsiad", [
    w(285, 1744, "właściciel sąsiedniego gruntu na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Michał", "Dąbrowski", "Dąbrowski, Michał Dąbrowski", "Kraśnik", "mieszczanin", [
    w(285, 1744, "nabywca chałupy i ogrodu Foxowskiego za 150 złp", "Sprzedaż ogrodu"),
])
merge_or_add("Zuzanna", "Dąbrowska", "Dąbrowska, Zuzanna Dąbrowska", "Kraśnik", "żona Michała Dąbrowskiego", [
    w(285, 1744, "współnabywczyni chałupy i ogrodu Foxowskiego za 150 złp", "Sprzedaż ogrodu"),
])

# #286–#290
merge_or_add("Maciej", "Wilczyński", "Wilczyński, Maciej Wilczyński", "Kraśnik / Podlesie", "przedmieszczanin z Podlesia", [
    w(286, 1745, "sukcesor połowy niwki Truskawińskiej (taksa 20 zł)", "Rozliczenie spadkowe"),
    w(287, 1745, "odbierający 2 zł 3 gr 2 szel. dopłaty od Wojciecha Busia (krzyżyk)", "Spłata niwki"),
])
merge_or_add("Maryanna", "z Truskawków", "z Truskawków, Maryanna z Truskawków, Maryanna Wilczyńska", "Kraśnik / Podlesie", "żona Macieja Wilczyńskiego", [
    w(286, 1745, "współsukcesorka połowy niwki Truskawińskiej", "Rozliczenie spadkowe"),
    w(287, 1745, "zrzekająca się niwki na rzecz Wojciecha Busia (krzyżyk)", "Spłata niwki"),
])
merge_or_add("Mikołaj", "Truskawka", "Truskawka, Mikołaj Truskawka", "Kraśnik", "nieboszczyk", [
    w(286, 1745, "testator połowy niwki Truskawińskiej", "Wzmianka"),
])
merge_or_add("Agnieszka", "Truskawina", "Truskawina, Agnieszka Truskawina", "Kraśnik", "wdowa po Szymonie Truskawce", [
    w(286, 1745, "spłacająca 17 zł 20 gr długów z niwki Truskawińskiej", "Rozliczenie spadkowe"),
    w(287, 1745, "strona przejmująca niwkę Truskawińską", "Spłata niwki"),
])
merge_or_add("Szymon", "Truskawka", "Truskawka, Szymon Truskawka", "Kraśnik", "nieboszczyk", [
    w(286, 1745, "zmarły mąż Agnieszki Truskawiny", "Wzmianka"),
])
merge_or_add("Wojciech", "Buś", "Buś [? / Ruś], Wojciech Buś [? / Ruś]", "Kraśnik", "przedmieszczanin", [
    w(287, 1745, "płacący Wilczyńskim dopłatę 2 zł 3 gr 2 szel. za niwkę Truskawińską", "Spłata niwki"),
])
merge_or_add("Maciej", "Kuska", "Kuska [? / Kustra], Maciej Kuska [? / Kustra]", "Kraśnik", "sługa miejski", [
    w(287, 1745, "sługa miejski dokonujący intromisji niwki Truskawińskiej", "Intromisja"),
])
merge_or_add("Maryanna", "Strzałkowska", "Strzałkowska, Maryanna Strzałkowska, Maryanna Strzałkowska [?]", "Kraśnik", "matka Strzałkowskich, potem nieboszczka", [
    w(287, 1745, "chora właścicielka chałupy obciążonej 60 zł długu brackiego", "Dług bracki"),
    w(290, 1745, "zmarła była właścicielka domku za Bramą Sandomierską", "Sprzedaż opiekuńcza"),
])
merge_or_add("Helena", "Strzałkowska", "Strzałkowska, Helena Strzałkowska", "Kraśnik", "córka Strzałkowskiej", [
    w(288, 1745, "zrzekająca się chałupy na rzecz Bractwa Różańcowego (krzyżyk)", "Cesja chałupy"),
])
merge_or_add("Szymon", "Strzałkowski", "Strzałkowski, Szymon Strzałkowski", "Kraśnik", "syn Strzałkowskiej", [
    w(288, 1745, "zrzekający się chałupy na rzecz Bractwa Różańcowego (krzyżyk)", "Cesja chałupy"),
])
merge_or_add("Marcin", "Ćwieka", "Ćwieka [? / Gwicki], Marcin Ćwieka [? / Gwicki], Marcin Ćwieka [?]", "Kraśnik / Podlesie", "przedmieszczanin", [
    w(288, 1745, "sprzedający chałupę z gruntem i górą na Podlesiu", "Sprzedaż chałupy"),
    w(289, 1745, "oddający intromisję chałupy na Podlesiu", "Intromisja"),
])
merge_or_add("Zofia", "Ćwiekowa", "Ćwiekowa, Zofia Ćwiekowa", "Kraśnik / Podlesie", "żona Marcina Ćwieki", [
    w(288, 1745, "współsprzedająca chałupę z gruntem na Podlesiu", "Sprzedaż chałupy"),
    w(289, 1745, "współoddająca intromisję chałupy", "Intromisja"),
])
merge_or_add("Jędrzej", "Boguta", "Boguta, Jędrzej Boguta", "Kraśnik / Podlesie", "sąsiad", [
    w(288, 1745, "właściciel sąsiedniego ogródka na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Wojciech", "Pitar", "Pitar [? / Piskorz], Wojciech Pitar [? / Piskorz], Wojciech Pitar [?]", "Kraśnik", "sługa miejski", [
    w(289, 1745, "sługa miejski przy intromisji chałupy Ćwieki", "Intromisja"),
    w(290, 1745, "sługa miejski przy intromisji domu Strzałkowskich", "Intromisja"),
    w(296, 1746, "sługa miejski przy intromisji sznura na Rzeczycy", "Intromisja"),
    w(299, 1746, "sługa miejski przy intromisji ogrodu Cząstkowiczowskiego", "Intromisja"),
    w(300, 1746, "sługa miejski przy intromisji ćwierci na Piasku", "Intromisja"),
])
merge_or_add("Antoni", "Pilaszkiewicz", "Pilaszkiewicz, Antoni Pilaszkiewicz", "Kraśnik", "sąsiad", [
    w(290, 1745, "właściciel sąsiedniego sadku za Bramą Sandomierską", "Sąsiedztwo"),
])
merge_or_add("Marcin", "Morel", "Morel, Marcin Morel", "Kraśnik", "mieszczanin", [
    w(290, 1745, "nabywca domku Strzałkowskich za 120 zł", "Sprzedaż opiekuńcza"),
])
merge_or_add("Helena", "Morelowa", "Morelowa, Helena Morelowa", "Kraśnik", "żona Marcina Morela", [
    w(290, 1745, "współnabywczyni domku Strzałkowskich za 120 zł", "Sprzedaż opiekuńcza"),
])

# #291–#295
merge_or_add("Maryanna", "Kondupowa", "Kondupowa, Maryanna Kondupowa", "Kraśnik / Zarzecze", "wdowa po Piotrze Kondupie", [
    w(291, 1745, "sprzedająca ćwierć Kondupowską na Zarzeczu Pawłowi Kątkowi za 40 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Piotr", "Kondupa", "Kondupa, Piotr Kondupa", "Kraśnik", "nieboszczyk", [
    w(291, 1745, "zmarły przedmieszczanin, mąż Maryanny Kondupowej", "Wzmianka"),
])
merge_or_add("Paweł", "Kątek", "Kątek [? / Piątek], Paweł Kątek [? / Piątek]", "Kraśnik / Zarzecze", "przedmieszczanin", [
    w(291, 1745, "nabywca ćwierci Kondupowskiej na Zarzeczu za 40 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Stanisław", "Wuycik", "Wuycik, Stanisław Wuycik", "Kraśnik / Zarzecze", "sąsiad", [
    w(291, 1745, "właściciel sąsiedniej roli na Zarzeczu", "Sąsiedztwo"),
])
merge_or_add("Michał", "N.", "N., Michał N. [?]", "Kraśnik", "mąż Agnieszki z Kudrelów", [
    w(292, 1745, "sprzedający domek z ogródkiem przy dawnej Łaźni Żydowskiej za 60 złp", "Sprzedaż domku"),
])
merge_or_add("Agnieszka", "z Kudrelów", "z Kudrelów, Agnieszka z Kudrelów", "Kraśnik", "żona Michała", [
    w(292, 1745, "współsprzedająca domek z ogródkiem za 60 złp", "Sprzedaż domku"),
])
merge_or_add("Łukasz", "Krączkowski", "Krączkowski [? / Kraszkowski], Łukasz Krączkowski [? / Kraszkowski]", "Kraśnik", "mieszczanin", [
    w(292, 1745, "nabywca domku z ogródkiem blisko miasta za 60 złp", "Sprzedaż domku"),
])
merge_or_add("Anna", "Krączkowska", "Krączkowska, Anna Krączkowska", "Kraśnik", "żona Łukasza Krączkowskiego", [
    w(292, 1745, "współnabywczyni domku z ogródkiem za 60 złp", "Sprzedaż domku"),
])
merge_or_add("Bartłomiej", "Zdyb", "Zdyb, Bartłomiej Zdyb", "Kraśnik", "przedmieszczanin", [
    w(292, 1745, "sprzedający kwaterę roli", "Sprzedaż kwatery"),
    w(293, 1745, "zbywca kwatery roli", "Rezygnacja kwatery"),
])
merge_or_add("Agnieszka", "Zdybowa", "Zdybowa, Agnieszka Zdybowa", "Kraśnik", "żona Bartłomieja Zdyba", [
    w(292, 1745, "współsprzedająca kwaterę roli", "Sprzedaż kwatery"),
    w(293, 1745, "współzbywczyni kwatery roli", "Rezygnacja kwatery"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb, Marcin Zdyb", "Kraśnik", "sąsiad", [
    w(292, 1745, "właściciel sąsiedniej kwatery roli", "Sąsiedztwo"),
])
merge_or_add("Jan", "Pyzik", "Pyzik, Jan Pyzik", "Kraśnik", "sąsiad", [
    w(293, 1736, "sąsiad góry Polakowskiej", "Sąsiedztwo"),
])
merge_or_add("Michał", "Grymuziński", "Grymuziński, Michał Grymuziński", "Kraśnik", "sąsiad", [
    w(293, 1736, "sąsiad góry Polakowskiej", "Sąsiedztwo"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacz, Stanisław Kidacz", "Kraśnik", "mieszczanin", [
    w(293, 1736, "nabywca góry Polakowskiej za 6 zł", "Oblata karty"),
])
merge_or_add("Maryanna", "z Zaydlów", "z Zaydlów, Maryanna z Zaydlów", "Kraśnik", "żona Stanisława Kidacza", [
    w(293, 1736, "współnabywczyni góry Polakowskiej za 6 zł", "Oblata karty"),
])
merge_or_add("Marcin", "Jayczyk", "Jayczyk, Marcin Jayczyk", "Kraśnik / Piasek", "młodzian, syn Antoniego", [
    w(294, 1746, "otrzymujący chałupę i ćwierć siedzianą w dziale spadkowym", "Dział spadkowy"),
    w(295, 1746, "zobowiązany do spłaty Jana Jayczyka i Apolonii (krzyżyk)", "Dział spadkowy"),
    w(300, 1746, "właściciel sąsiedniej ćwierci na Piasku", "Sąsiedztwo"),
])
merge_or_add("Antoni", "Jayczyk", "Jayczyk, Antoni Jayczyk", "Kraśnik", "nieboszczyk ojciec", [
    w(294, 1746, "zmarły, po którym nastąpił dział spadkowy synów", "Wzmianka"),
])
merge_or_add("Jędrzej", "Jayczyk", "Jayczyk, Jędrzej Jayczyk", "Kraśnik / Piasek", "starszy brat Marcina", [
    w(294, 1746, "otrzymujący ćwierć Smokowską, wołu i pług w dziale spadkowym", "Dział spadkowy"),
    w(295, 1746, "podpisujący krzyżykiem dział spadkowy", "Dział spadkowy"),
    w(300, 1746, "nabywca ćwierci roli na Piasku od Jadwigi Tokarzówny za 60 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Grzegorz", "Pazdyk", "Pazdyk, Grzegorz Pazdyk", "Kraśnik", "szwagier Jayczyków", [
    w(294, 1746, "uczestnik działu spadkowego po Antonim Jayczyku", "Dział spadkowy"),
    w(295, 1746, "podpisujący krzyżykiem dział spadkowy", "Dział spadkowy"),
])
merge_or_add("Jan", "Jayczyk", "Jayczyk, Jan Jayczyk", "Kraśnik", "wierzyciel", [
    w(295, 1746, "odbiorca 5 tynfów i bitego szóstaka pożyczki po Antonim Jayczyku", "Dział spadkowy"),
])
merge_or_add("Apolonia", "Jayczykówna", "Jayczykówna, Apolonia Jayczykówna", "Kraśnik", "siostra Jędrzeja i Marcina", [
    w(295, 1746, "odbiorczyni 20 zł spłaty od braci po omłocie zbóż", "Dział spadkowy"),
])

# #296–#300
merge_or_add("Maryanna", "Kiliankowa", "Kiliankowa, Maryanna Kiliankowa", "Kraśnik / Rzeczyca", "żona Stanisława Kilianka", [
    w(296, 1746, "współsprzedająca sznur na Rzeczycy za 26 złp", "Sprzedaż sznura"),
])
merge_or_add("Szymon", "Jelton", "Jelton [? / Jeltonia], Szymon Jelton [? / Jeltonia]", "Kraśnik / Rzeczyca", "sąsiad", [
    w(296, 1746, "właściciel sąsiedniego sznura na Rzeczycy", "Sąsiedztwo"),
])
merge_or_add("Jędrzej", "Rzadkowski", "Rzadkowski, Jędrzej Rzadkowski", "Kraśnik / Rzeczyca", "przedmieszczanin", [
    w(296, 1746, "nabywca sznura na Rzeczycy od Stanisława Kilianka za 26 złp", "Sprzedaż sznura"),
])
merge_or_add("Jadwiga", "Rzadkowska", "Rzadkowska, Jadwiga Rzadkowska", "Kraśnik / Rzeczyca", "żona Jędrzeja Rzadkowskiego", [
    w(296, 1746, "współnabywczyni sznura na Rzeczycy za 26 złp", "Sprzedaż sznura"),
])
merge_or_add("Manelis", "Abramowicz", "Abramowicz, Manelis Abramowicz", "Kraśnik", "obywatel kraśnicki", [
    w(297, 1746, "sprzedający chałupkę z placem przy furtce zięciowi za 100 złp", "Sprzedaż chałupki"),
])
merge_or_add("Lowa", "Manelisowa", "Manelisowa, Lowa Manelisowa", "Kraśnik", "żona Manelisa Abramowicza", [
    w(297, 1746, "współsprzedająca chałupkę przy furtce za 100 złp", "Sprzedaż chałupki"),
])
merge_or_add("Maryanka", "Zelikowa", "Zelikowa, Maryanka Zelikowa", "Kraśnik", "sąsiadka przy furtce", [
    w(297, 1746, "właścicielka sąsiedniego domku przy furtce ku Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Eliasz", "Herckowicz", "Herckowicz, Eliasz Herckowicz", "Kraśnik", "zięć Manelisa Abramowicza", [
    w(297, 1746, "nabywca chałupki z placem przy furtce za 100 złp", "Sprzedaż chałupki"),
    w(298, 1746, "odbiorca intromisji chałupki przy furtce", "Intromisja"),
])
merge_or_add("Peszla", "z Manelów", "z Manelów, Peszla z Manelów", "Kraśnik", "żona Eljasza Herckowicza", [
    w(297, 1746, "współnabywczyni chałupki przy furtce za 100 złp", "Sprzedaż chałupki"),
    w(298, 1746, "współodbiorczyni intromisji chałupki", "Intromisja"),
])
merge_or_add("Berek", "Markowicz", "Markowicz, Berek Markowicz", "Kraśnik", "obywatel kraśnicki", [
    w(298, 1746, "zobowiązany kompromisem do zapłaty 850 zł Mośkowi Lewkowiczowi", "Kompromis żydowski"),
])
merge_or_add("Wulw", "Berkowicz", "Berkowicz, Wulw Berkowicz", "Kraśnik", "syn Berka Markowicza", [
    w(298, 1746, "strona kompromisu z Mośkiem Lewkowiczem", "Kompromis żydowski"),
])
merge_or_add("Mosiek", "Lewkowicz", "Lewkowicz, Mosiek Lewkowicz", "Kraśnik", "wierzyciel", [
    w(298, 1746, "odbiorca przysądzonej sumy 850 zł w kompromisie z Berkiem Markowiczem", "Kompromis żydowski"),
])
merge_or_add("Lewko", "z Lublina", "z Lublina, Lewko z Lublina", "Lublin / Kraśnik", "rabin kraśnicki", [
    w(298, 1746, "rozjemca podpisujący kompromis z 9 III 1746 r.", "Kompromis żydowski"),
])
merge_or_add("Icko", "Ożyjowicz", "Ożyjowicz, Icko Ożyjowicz", "Kraśnik", "rozjemca", [
    w(298, 1746, "rozjemca podpisujący kompromis z 9 III 1746 r.", "Kompromis żydowski"),
])
merge_or_add("Szymon", "Herszkowicz", "Herszkowicz, Szymon Herszkowicz", "Kraśnik", "syndyk kraśnicki", [
    w(298, 1746, "syndyk podpisujący kompromis z 9 III 1746 r.", "Kompromis żydowski"),
])
merge_or_add("Wojciech", "Cząstkowicz", "Cząstkowicz, Wojciech Cząstkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(299, 1746, "sprzedający ogród Cząstkowiczowski na podwalu za 46 złp", "Sprzedaż ogrodu"),
])
merge_or_add("Anna", "Cząstkowiczowa", "Cząstkowiczowa, Anna Cząstkowiczowa", "Kraśnik", "żona Wojciecha Cząstkowicza", [
    w(299, 1746, "współsprzedająca ogród Cząstkowiczowski za 46 złp", "Sprzedaż ogrodu"),
])
merge_or_add("N.", "Wilkowa", "Wilkowa", "Kraśnik / Podlesie", "wdowa, sąsiadka", [
    w(299, 1746, "właścicielka sąsiedniego ogrodu na podwalu ku Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Antoni", "Potokowicz", "Potokowicz, Antoni Potokowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(299, 1746, "nabywca ogrodu Cząstkowiczowskiego za 46 złp", "Sprzedaż ogrodu"),
])
merge_or_add("Ewa", "Potokowiczowa", "Potokowiczowa, Ewa Potokowiczowa", "Kraśnik", "żona Antoniego Potokowicza", [
    w(299, 1746, "współnabywczyni ogrodu Cząstkowiczowskiego za 46 złp", "Sprzedaż ogrodu"),
])
merge_or_add("Jadwiga", "Tokarzówna", "Tokarzówna, Jadwiga Tokarzówna", "Kraśnik / Piasek", "panna", [
    w(299, 1746, "przystępująca do sprzedaży ćwierci roli na Piasku", "Rezygnacja ćwierci"),
    w(300, 1746, "sprzedająca ćwierć roli na Piasku Jędrzejowi Jayczykowi za 60 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Anna", "z Bryczków", "z Bryczków, Anna z Bryczków", "Kraśnik / Piasek", "żona Jędrzeja Jayczyka", [
    w(300, 1746, "współnabywczyni ćwierci roli na Piasku za 60 złp", "Sprzedaż ćwierci"),
])
merge_or_add("Paul", "Berkowicz", "Berkowicz, Paul Berkowicz", "Kraśnik", "obywatel kraśnicki", [
    w(300, 1746, "współsprzedający place Kondrowski i Muszyński", "Sprzedaż placów"),
])
merge_or_add("Chana", "Berkowiczowa", "Berkowiczowa, Chana Berkowiczowa", "Kraśnik", "żona Paula Berkowicza", [
    w(300, 1746, "współsprzedająca place Kondrowski i Muszyński", "Sprzedaż placów"),
])
merge_or_add("Jakub", "Moskowicz", "Moskowicz, Jakub Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(300, 1746, "współsprzedający place Kondrowski i Muszyński", "Sprzedaż placów"),
])
merge_or_add("Estera", "z Izraelowiczów", "z Izraelowiczów, Estera z Izraelowiczów", "Kraśnik", "żona Jakuba Moskowicza", [
    w(300, 1746, "współsprzedająca place Kondrowski i Muszyński", "Sprzedaż placów"),
])
merge_or_add("Moszek", "Abramowicz", "Abramowicz, Moszek Abramowicz", "Kraśnik", "obywatel kraśnicki", [
    w(300, 1746, "współsprzedający place Kondrowski i Muszyński", "Sprzedaż placów"),
])
merge_or_add("Jachweta", "z Izraelowiczów", "z Izraelowiczów, Jachweta z Izraelowiczów", "Kraśnik", "żona Moszka Abramowicza", [
    w(300, 1746, "współsprzedająca place Kondrowski i Muszyński", "Sprzedaż placów"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part12.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part12.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part12.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part12.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
