#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 29 (skany #701-#725) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part29.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part28.json i main_data_j26_part29.json.
"""

import csv
import json
import re

with open("gen_data_j26_part28.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part29.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}
by_name_loose = {}
for p in gen_data:
    by_name_loose.setdefault((p["imie"].lower(), p["nazwisko"].lower()), p)


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1733–1734")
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


# #701–#725
merge_or_add("Józef", "Godowski", "Godowski, Jozef Godowski", "Kraśnik", "mieszczanin", [
    w(701, 1733, "dokończenie protestacji przeciw Maryance wdowie", "Protestacja"),
])
merge_or_add("Maryanka", "Maryanka", "Maryanka, Maryanka wdowa", "Kraśnik", "wdowa", [
    w(701, 1733, "pozwana w dokończeniu protestacji Godowskiego", "Protestacja"),
])
merge_or_add("Paweł", "Wiatrek", "Wiatrek, Paweł Wiatrek", "Kraśnik (Przedmieście)", "przedmieszczanin", [
    w(701, 1733, "instygator inkwizycji przeciw Janowi Rodzenkowi", "Inkwizycja"),
    w(702, 1733, "odchodzący przed przysięgą Marcinowej Wardężyny", "Spór sądowy"),
    w(703, 1733, "protestant przeciw Janowi Rodzenkowi o pomówienie córki", "Protestacja"),
    w(710, 1734, "komplanator w ugodzie o niwkę Kępińską", "Ugoda"),
])
merge_or_add("Stanisław", "Deryda", "Deryda, Stanisław Deryda?", "Kraśnik", "mieszczanin", [
    w(701, 1733, "świadek w sprawie Pawła Wiatrka przeciw Rodzenkowi", "Inkwizycja"),
    w(710, 1734, "komplanator w ugodzie o niwkę Kępińską", "Ugoda"),
])
merge_or_add("Jan", "Rodzenek", "Rodzenek, Jan Rodzenek", "Kraśnik", "mieszczanin", [
    w(701, 1733, "wzmiankowany w zeznaniu Derydy o córce", "Inkwizycja"),
    w(702, 1733, "odchodzący przed przysięgą Marcinowej Wardężyny", "Spór sądowy"),
    w(703, 1733, "pozwany przez Pawła Wiatrka o pomówienie", "Protestacja"),
])
merge_or_add("Franciszek", "Jazdzyk", "Jazdzyk, Franciszek Jazdzyk", "Kraśnik", "mieszczanin", [
    w(701, 1733, "aktor przeciw Józefowi Zdybowi o skaleczenie źrebca", "Dekret"),
])
merge_or_add("Józef", "Zdyb", "Zdyb, Jozef Zdyb, Jozef", "Kraśnik", "mieszczanin", [
    w(701, 1733, "skazany na 18 zł za skaleczenie źrebca i 2 dni więzienia", "Dekret"),
    w(708, 1734, "najmłodszy brat spłacający braci po 11 zł po Tomaszu Zdybie", "Ugoda spadkowa"),
])
merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk, Kazimirza Tokarczyka, Kazimirz Tokarczyk, Kazimirzowi Tokarczykowi Stasiu, Kazimirzowi Tokarczykowi", "Kraśnik", "mieszczanin", [
    w(702, 1733, "wnioskodawca wizji kopaniny i ogrodu przy rzece", "Wizja"),
    w(703, 1733, "aktor przeciw Wojciechowi Tokarzowi o kopaninę i drogę", "Dekret"),
    w(704, 1733, "aktor otrzymujący prawo siewu na 3 lata bez podatku", "Dekret"),
    w(723, 1734, "pozwany z żoną o pobicie Adamowej Głowackiej o gruszki", "Protestacja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz", [
    w(702, 1733, "burmistrz deputowany na wizję kopaniny", "Wizja"),
    w(714, 1734, "zobowiązany płacić czynsz od pierścionka po Kacprze Frankiewiczu", "Legat"),
    w(715, 1734, "zapisujący coroczny wyderkaf 20 groszy konwentowi", "Legat"),
    w(718, 1734, "świadek targu ogrodu i chałupy między Strzałkowskim a Sadowskim", "Dekret"),
    w(720, 1734, "burmistrz przy intromisji ćwierci Tyrawskiej", "Intromisja"),
    w(723, 1734, "burmistrz przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik", "ławnik", [
    w(702, 1733, "ławnik deputowany na wizję kopaniny", "Wizja"),
    w(703, 1733, "ławnik przy intromisji kwatery Kępińskiej", "Intromisja"),
    w(704, 1733, "taksator zabitej świni Młynarki Grzebiennej", "Wizja"),
    w(711, 1734, "ławnik deputowany do testamentu Bartosza Mendali", "Zapis testamentowy"),
    w(713, 1734, "ławnik podpisany pod testamentem Bartosza Mendali", "Testament"),
    w(720, 1734, "ławnik przy intromisji ćwierci Tyrawskiej", "Intromisja"),
    w(723, 1734, "ławnik przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, A. Sadowski, Andrzey Sadowski", "Kraśnik", "pisarz miejski", [
    w(702, 1733, "pisarz deputowany na wizję kopaniny", "Wizja"),
    w(703, 1733, "pisarz przy intromisji kwatery Kępińskiej", "Intromisja"),
    w(708, 1734, "pisarz obecny przy testamencie Tomasza Zdyba", "Testament"),
    w(711, 1734, "pisarz deputowany do testamentu Bartosza Mendali", "Zapis testamentowy"),
    w(713, 1734, "pisarz podpisany pod testamentem Bartosza Mendali", "Testament"),
    w(718, 1734, "pozwany przez Benedykta Strzałkowskiego o zamianę ogrodu na chałupę", "Dekret"),
    w(720, 1734, "sprzedawca ćwierci Tyrawskiej za 80 zł i pisarz", "Intromisja"),
    w(721, 1734, "nabywca chałupy Pankowskiej w zamian za ćwierć Tyrawską", "Intromisja"),
    w(723, 1734, "pisarz przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Sebastyan", "Bartoszek", "Bartoszek, Sobestyan Bartoszek", "Kraśnik", "mieszczanin", [
    w(702, 1733, "deputowany na wizję kopaniny Tokarczyka", "Wizja"),
])
merge_or_add("Wawrzyniec", "Tokarz", "Tokarz, Wawrzyniec Tokarz", "Kraśnik", "zmarły mieszczanin", [
    w(702, 1733, "zmarły posiadacz ćwierci roli", "Wizja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Woyciech Tokarz", "Kraśnik", "ławnik / mieszczanin", [
    w(702, 1733, "strona w wizji kopaniny i zagrodzonej drogi do rzeki", "Wizja"),
    w(703, 1733, "pozwany przez Kazimierza Tokarczyka o zagrodzenie drogi", "Dekret"),
    w(704, 1733, "skazany na 1 grzywnę i 1 dzień więzienia; taksator świni", "Dekret"),
    w(711, 1734, "ławnik deputowany do testamentu Bartosza Mendali", "Zapis testamentowy"),
    w(713, 1734, "ławnik podpisany pod testamentem Bartosza Mendali", "Testament"),
    w(723, 1734, "ławnik przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Marcinowa", "Wardężyna", "Wardężyna, Marcinowa Wardężyna", "Kraśnik", "mieszczka", [
    w(702, 1733, "stawiająca się dwukrotnie do przysięgi", "Spór sądowy"),
    w(703, 1733, "wzmiankowana w protestacji Pawła Wiatrka", "Protestacja"),
])
merge_or_add("Wojciech", "Michoń", "Michoń, Woyciech Michołko?", "Kraśnik", "mieszczanin", [
    w(703, 1733, "nabywca kwatery pola Kępińskiej za 35 zł", "Intromisja"),
])
merge_or_add("Paweł", "Kępa", "Kępa, Paweł Kępa", "Kraśnik", "mieszczanin", [
    w(703, 1733, "sprzedawca kwatery pola Kępińskiej za 35 zł", "Intromisja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczynski", "Kraśnik", "burmistrz", [
    w(703, 1733, "burmistrz przy intromisji kwatery Kępińskiej", "Intromisja"),
    w(720, 1734, "burmistrz przy intromisji ćwierci Tyrawskiej", "Intromisja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Jędrzey Gawlik, Jędrzeia Gawlika", "Kraśnik", "woźny / sługa miejski", [
    w(703, 1733, "woźny przy intromisji kwatery Kępińskiej", "Intromisja"),
    w(720, 1734, "woźny przy intromisji ćwierci Tyrawskiej", "Intromisja"),
    w(723, 1734, "sługa miejski przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Jakubowa", "Grzebienna", "Grzebienna, Jakubowa Młynarka Grzebienna", "Kraśnik", "młynarka", [
    w(704, 1733, "właścicielka świni zabitej przez Żydówkę Zaruchową", "Wizja"),
])
merge_or_add("Jan", "Lenart", "Lenart, Jan Lenart", "Kraśnik", "mieszczanin", [
    w(704, 1733, "taksator zabitej świni Młynarki Grzebiennej", "Wizja"),
])
merge_or_add("Stanisław", "Benda", "Benda, Stanisław Benda?", "Kraśnik", "mieszczanin", [
    w(704, 1733, "taksator zabitej świni Młynarki Grzebiennej", "Wizja"),
])
merge_or_add("Błażej", "Ziarno", "Ziarno, Błazey Ziarno Winiarz", "Kraśnik", "winiarz wigilowski", [
    w(705, 1733, "obducent ciężko pobity i okradziony przez Chruściela", "Obdukcja"),
])
merge_or_add("Wojciech", "Chruściel", "Chruściel, Wojciech Chrusciel, Woyciech Chrusciel ze Struży", "Stróża", "mieszkaniec wsi Stróży", [
    w(705, 1733, "oskarżony o pobicie Błażeja Ziarna i kradzież krowy oraz słoniny", "Obdukcja"),
])
merge_or_add("Bartosz", "Rzadkowski", "Rzadkowski, Bartosz Rzadkowski", "Kraśnik", "mieszczanin", [
    w(705, 1733, "pan pobitego chłopca służebnego na łąkach", "Obdukcja"),
    w(706, 1733, "zobowiązany w dylacji do opieki nad pobitym chłopcem", "Dylacja"),
])
merge_or_add("Antoni", "Jazdzyk", "Jazdzyk, Antoni Woyciecha Jazdzyka syn", "Kraśnik", "młodzian", [
    w(705, 1733, "oskarżony o ciężkie pobicie chłopca służebnego Rzadkowskiego", "Obdukcja"),
])
merge_or_add("Michał Zdzisław", "Zamoyski", "Zamoyski, Michał Zdzisław Zamoyski", "Zamość", "Ordynat Zamoyski / wojewoda smoleński", [
    w(707, 1733, "wystawca uniwersału zakazującego wożenia miedzi do obcych hamerni", "Uniwersał Ordynata"),
])
merge_or_add("Karol Szariusz", "Gomoliński", "Gomoliński, Karol Szariusz Gomolinski", "Zamość / Łęczyca", "miecznik inowłodzki i pisarz grodzki łęczycki", [
    w(707, 1733, "podpisany pod uniwersałem Ordynata Zamoyskiego", "Uniwersał Ordynata"),
])
merge_or_add("Antoni", "Szulciński", "Szulciński, Antoni Szulcinski, Antoniego Szulcinskiego", "Kraśnik", "mieszczanin / szewc", [
    w(707, 1733, "obducent zraniony pod okiem i szarpany za czuprynę w cechu", "Obdukcja"),
    w(719, 1734, "aktor z Michałem Grymuzą przeciw Wojciechowi Poskowiczowi", "Dekret"),
    w(720, 1734, "aktor w dylacji z Franciszkiem Poskowiczem i apelujący do dworu", "Dekret"),
    w(723, 1734, "nabywca/beneficjent intromisji chałupy po Marcinowej Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Kazimierz", "Czerniak", "Czerniak, Kazimirz Czeladnik Czerniak?", "Kraśnik", "czeladnik", [
    w(707, 1733, "oskarżony o zranienie Antoniego Szulcińskiego w cechu", "Obdukcja"),
])
merge_or_add("Tomasz", "Zdyb", "Zdyb, Thomasz Zdyb", "Kraśnik", "zmarły mieszczanin", [
    w(708, 1734, "zmarły testator z podziału majątku między synami", "Testament"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(708, 1734, "wójt przyjmujący testament Tomasza Zdyba", "Testament"),
    w(720, 1734, "wójt przy intromisji ćwierci Tyrawskiej", "Intromisja"),
])
merge_or_add("Bartosz", "Zdyb", "Zdyb, Bartosz", "Kraśnik", "mieszczanin", [
    w(708, 1734, "syn Tomasza Zdyba w ugodzie spadkowej", "Ugoda spadkowa"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb, Marcin", "Kraśnik", "mieszczanin", [
    w(708, 1734, "syn Tomasza Zdyba w ugodzie spadkowej", "Ugoda spadkowa"),
])
merge_or_add("Jakub", "Zdyb", "Zdyb, Jakub", "Kraśnik", "mieszczanin", [
    w(708, 1734, "syn Tomasza Zdyba zrzekający się kwatery pola", "Ugoda spadkowa"),
])
merge_or_add("Franciszek", "Kosiołta", "Kosiołta, Franciszek Kosiolto", "Kraśnik", "ławnik", [
    w(708, 1734, "komplanator w ugodzie spadkowej po Tomaszu Zdybie", "Ugoda spadkowa"),
    w(709, 1734, "komplanator podpisany znakiem krzyża", "Ugoda spadkowa"),
    w(710, 1734, "komplanator w ugodzie o niwkę Kępińską", "Ugoda"),
    w(711, 1734, "ławnik deputowany do testamentu Bartosza Mendali", "Zapis testamentowy"),
    w(713, 1734, "ławnik podpisany pod testamentem Bartosza Mendali", "Testament"),
    w(723, 1734, "ławnik przy intromisji chałupy po Stachowiczowej", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
    w(725, 1734, "ławnik przy wizji pobitego dziecka Antoniego Latoszowicza", "Wizja"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik", "mieszczanin", [
    w(708, 1734, "komplanator w ugodzie spadkowej po Tomaszu Zdybie", "Ugoda spadkowa"),
    w(709, 1734, "komplanator podpisany znakiem krzyża", "Ugoda spadkowa"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Woyciech Zakowski", "Kraśnik", "mieszczanin / kowal", [
    w(708, 1734, "komplanator w ugodzie spadkowej po Tomaszu Zdybie", "Ugoda spadkowa"),
    w(709, 1734, "komplanator podpisany znakiem krzyża", "Ugoda spadkowa"),
])
merge_or_add("Maryasz", "Kidacz", "Kidacz, Maryasz Kidacz", "Kraśnik", "mieszczanin", [
    w(708, 1734, "komplanator w ugodzie spadkowej po Tomaszu Zdybie", "Ugoda spadkowa"),
    w(709, 1734, "komplanator podpisany kółkiem", "Ugoda spadkowa"),
])
merge_or_add("Adamowa", "Głowacka", "Głowacka, Adamowa Głowacka", "Kraśnik", "wdowa", [
    w(709, 1734, "aktorka w sprawie o niwkę Kępińską", "Dylacja"),
    w(710, 1734, "strona ugody o niwkę Kępińską i ogród Macalowski", "Ugoda"),
    w(723, 1734, "protestująca i obducentka pobita o gruszki przez Tokarczyków", "Protestacja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Jan", "Jazdzyk", "Jazdzyk, Jan Jazdzyk", "Kraśnik", "mieszczanin", [
    w(709, 1734, "strona w wycenie zasiewów na niwce Kępińskiej", "Dylacja"),
    w(710, 1734, "strona ugody otrzymująca 1 zł 15 gr od Głowackiej", "Ugoda"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński, Woyciech Wilczynski", "Kraśnik", "mieszczanin", [
    w(709, 1734, "strona w wycenie zasiewów na niwce Kępińskiej", "Dylacja"),
])
merge_or_add("Józef", "Jazdzyk", "Jazdzyk, Jozef Jazdzyk", "Kraśnik", "ławnik", [
    w(710, 1734, "ławnik i komplanator w ugodzie o niwkę Kępińską", "Ugoda"),
])
merge_or_add("Maryasz", "Kępa", "Kępa, Maryasz Kępa", "Kraśnik", "mieszczanin", [
    w(710, 1734, "strona ugody płacąca 5 zł Adamowej Głowackiej", "Ugoda"),
])
merge_or_add("Macalowa", "Macała", "Macalowa", "Kraśnik", "wdowa / mieszczka", [
    w(710, 1734, "zobowiązana dekretem do spłaty 20 zł Adamowej Głowackiej", "Ugoda"),
])
merge_or_add("Tomasz", "Kępa", "Kępa, Tomasz Kępa", "Kraśnik", "zmarły mieszczanin", [
    w(710, 1734, "zmarły ojciec Maryasza Kępy", "Ugoda"),
])
merge_or_add("Szymonowa", "Jamatkowa", "Jamatkowa, Szymonowa Jamatkowa", "Kraśnik", "wdowa po Marcinie Rymarzu", [
    w(710, 1734, "stająca przed urzędem w sprawie po Marcinie Rymarzu", "Protestacja"),
])
merge_or_add("Marcin", "Rymarz", "Rymarz, Marcina Rymarza", "Kraśnik", "zmarły rymarz / mieszczanin", [
    w(710, 1734, "zmarły mąż Szymonowej Jamatkowej / Katarzyny Kępionki", "Protestacja"),
    w(711, 1734, "zmarły mąż Katarzyny Kępionki", "Kwitacja"),
])
merge_or_add("Katarzyna", "Kępionka", "Kępionka, Katarzyna Kepionka", "Kraśnik", "wdowa po Marcinie Rymarzu", [
    w(711, 1734, "kwitująca Jędrzeja Rymarczyka z odbioru 12 zł na Zarzeczu", "Kwitacja"),
])
merge_or_add("Jędrzej", "Rymarczyk", "Rymarczyk, Jędrzey Rymarczyk", "Kraśnik (Zarzecze)", "mieszczanin", [
    w(711, 1734, "spłacający 12 zł Katarzynie Kępionce za ćwierć Wiatrakowską", "Kwitacja"),
])
merge_or_add("Tomasz", "Dubay", "Dubay, Thomasz Dubay", "Kraśnik (Zarzecze)", "mieszczanin", [
    w(711, 1734, "sąsiad ćwierci Wiatrakowskiej na Zarzeczu", "Kwitacja"),
])
merge_or_add("Bartosz", "Troyczak", "Troyczak, Bartosz Troyczak", "Kraśnik (Zarzecze)", "mieszczanin", [
    w(711, 1734, "sąsiad ćwierci Wiatrakowskiej na Zarzeczu", "Kwitacja"),
])
merge_or_add("Józefowa", "Zdybiowa", "Zdybiowa, Jozefowa Zdybiowa", "Kraśnik", "sukcesorka Katarzyny Kępionki", [
    w(711, 1734, "wzmiankowana w kwitacji z ćwierci na Zarzeczu", "Kwitacja"),
])
merge_or_add("Ewa", "Kulawa", "Kulawa, Ewa siostra iey Kulawa", "Kraśnik", "siostra Józefowej Zdybiowej", [
    w(711, 1734, "wzmiankowana w kwitacji z ćwierci na Zarzeczu", "Kwitacja"),
])
merge_or_add("Bartosz", "Mendala", "Mendala, Bartosz Mendala", "Kraśnik", "mieszczanin", [
    w(711, 1734, "testator czyniący dyspozycję majątkową z żoną Katarzyną", "Zapis testamentowy"),
    w(712, 1734, "testator rozdysponowujący ćwierci i posagi dzieciom", "Testament"),
    w(713, 1734, "testator podpisujący testament znakiem krzyża", "Testament"),
])
merge_or_add("Katarzyna", "Ratajówna", "Ratajówna, Katarzyna Ratajowna z Blinowa, Katarzyna Ratajowna, Bartoszowa Mendalina", "Blinów / Kraśnik", "żona Bartosza Mendali", [
    w(711, 1734, "testatorka z Blinowa z mężem Bartoszem Mendalą", "Zapis testamentowy"),
    w(712, 1734, "testatorka wnosząca 200 zł i zapisująca 50 zł wnuczce", "Testament"),
    w(713, 1734, "testatorka podpisująca testament znakiem krzyża", "Testament"),
])
merge_or_add("Stanisław", "Mendala", "Mendala, Stanisław Syn", "Kraśnik", "syn Bartosza Mendali", [
    w(712, 1734, "spadkobierca ćwierci z budynkami po rodzicach", "Testament"),
])
merge_or_add("Maryanna", "Mendalanka", "Mendalanka, Maryanna", "Kraśnik", "córka Bartosza Mendali", [
    w(712, 1734, "spadkobierczyni ćwierci pustej z mężem", "Testament"),
])
merge_or_add("Ubald", "Budzisławski", "Budzisławski, Ubald Budzisławski", "Kraśnik", "zmarły ojciec Katarzyny Ubaldzionki", [
    w(712, 1734, "wzmiankowany w testamencie Bartosza Mendali", "Testament"),
])
merge_or_add("Agnieszka", "Hurońka", "Hurońka, Agnieszka Hurońka?", "Kraśnik", "matka Katarzyny Ubaldzionki", [
    w(712, 1734, "wzmiankowana w testamencie Bartosza Mendali", "Testament"),
])
merge_or_add("Katarzyna", "Baza", "Bazajówna, Katarzyna Bazajowna?", "Kraśnik", "żona Bartosza Mendali (lub wzmiankowana)", [
    w(712, 1734, "wzmiankowana przy wniesieniu 200 zł posagu", "Testament"),
])
merge_or_add("Józef", "Latoszowicz", "Latoszowicz, Jozef Latoszowicz", "Kraśnik", "ławnik", [
    w(714, 1734, "aktor przeciw Krzysztofowi Czelepie o grunt na Stawisku", "Dekret"),
    w(717, 1734, "protestujący z braćmi przeciw Janowi Morelowi", "Protestacja"),
    w(719, 1734, "aktor w dekrecie przeciw Janowi Morelowi", "Dekret"),
    w(720, 1734, "ławnik przy intromisji ćwierci Tyrawskiej", "Intromisja"),
    w(722, 1734, "pozwany przez Żydówkę Maryankę o zadanie złodziejstwa", "Dylacja"),
    w(725, 1734, "ławnik przy wizji dziecka Antoniego Latoszowicza", "Wizja"),
])
merge_or_add("Krzysztof", "Czelepa", "Czelepa, Krzysztof Czelepa", "Kraśnik", "mieszczanin", [
    w(714, 1734, "pozwany przez Józefa Latoszowicza o grunt na Stawisku", "Dekret"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski Ekonom", "Zamość / Kraśnik", "ekonom generalny Ordynacji Zamoyskiej", [
    w(714, 1734, "wystawca konsensu na grunt na Stawisku", "Dekret"),
])
merge_or_add("Józef", "Pałkowski", "Pałkowski, Xiądz Jozef Pałkowski", "Kraśnik", "przeor konwentu kraśnickiego kanoników regularnych", [
    w(714, 1734, "przypozywający Szymona Marszałka o legat pierścionka", "Legat"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kasper Frankiewicz", "Kraśnik", "zmarły mieszczanin", [
    w(714, 1734, "zmarły testator legujący pierścionek do Matki Bożej Różańcowej", "Legat"),
])
merge_or_add("Jan", "Chodziejowski", "Chodziejowski, Jan Chodziejowski, z Chodziejowskim", "Kraśnik", "mieszczanin", [
    w(715, 1734, "protestujący z żoną przeciw Maryaszowi Frudze", "Protestacja"),
    w(716, 1734, "protestujący o pobicie syna i wepchnięcie żony w błoto", "Protestacja"),
    w(725, 1734, "wzmiankowany w oskarżeniu Frugi przeciw Kidackiemu", "Protestacja"),
])
merge_or_add("Maryasz", "Fruga", "Fruga, Maryasz Fruga", "Kraśnik", "mieszczanin", [
    w(715, 1734, "pozwany przez Jana Chodziejowskiego o napaść w jarmark", "Protestacja"),
    w(716, 1734, "pozwany o wepchnięcie Chodziejowskiej w błoto i pobicie syna", "Protestacja"),
    w(725, 1734, "pozwany przez Stanisława Kidackiego o pomówienie o kradzież", "Protestacja"),
])
merge_or_add("Tomasz", "Troyczak", "Troyczak, Thomasz Troyczak", "Kraśnik", "mieszczanin", [
    w(716, 1734, "obducent uderzony kijem w głowę przez parobka Biegaja", "Obdukcja"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołay Biegay", "Kraśnik", "mieszczanin", [
    w(716, 1734, "pan parobka obwinionego o pobicie Tomasza Troyczaka", "Obdukcja"),
])
merge_or_add("Maryasz", "Latoszowicz", "Latoszowicz, Maryasz Latoszowicz", "Kraśnik", "mieszczanin", [
    w(717, 1734, "protestujący z braćmi przeciw Janowi Morelowi", "Protestacja"),
    w(718, 1734, "uderzony czterokrotnie w gębę przez żonę Jana Morela", "Inkwizycja"),
    w(719, 1734, "aktor w dekrecie przeciw Janowi Morelowi", "Dekret"),
])
merge_or_add("Antoni", "Latoszowicz", "Latoszowicz, Antoni Latoszowicz, Antoniego Latoszowicza", "Kraśnik", "mieszczanin", [
    w(717, 1734, "protestujący z braćmi przeciw Janowi Morelowi", "Protestacja"),
    w(718, 1734, "uderzony przez żonę Jana Morela", "Inkwizycja"),
    w(719, 1734, "aktor w dekrecie przeciw Janowi Morelowi", "Dekret"),
    w(723, 1734, "ojciec dziecka uderzonego kłębkami przez młynarza Wilka", "Wizja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
    w(725, 1734, "aktor w sprawie pobicia dziecka przeciw Stanisławowi Wilkowi", "Wizja"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "cechmistrz tkacki", [
    w(717, 1734, "pozwany przez braci Latoszowiczów o obelgi i pobicie", "Protestacja"),
    w(718, 1734, "pozwany w zeznaniu Walentego Tokarczyka", "Inkwizycja"),
    w(719, 1734, "skazany na 11 grzywien łącznie i tydzień więzienia na skarbnicy", "Dekret"),
])
merge_or_add("Mikołaj", "Nowacki", "Nowacki, Mikołay Nowacki", "Kraśnik", "mieszczanin", [
    w(717, 1734, "aktor przeciw Walentemu Tokarczykowi o napaść kłonicą", "Dekret"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk, Walenty Tokarczyk", "Kraśnik", "mieszczanin", [
    w(717, 1734, "skazany na 3 grzywny i dzień i noc więzienia; świadek", "Dekret"),
    w(718, 1734, "świadek w sprawie braci Latoszowiczów przeciw Morelowi", "Inkwizycja"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "mieszczanin", [
    w(718, 1734, "aktor przeciw Andrzejowi Sadowskiemu o zamianę ogrodu i chałupy", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michał Grymuza", "Kraśnik", "cechmistrz szewski", [
    w(719, 1734, "aktor przeciw Wojciechowi Poskowiczowi o pobicie w cechu", "Dekret"),
    w(720, 1734, "aktor apelujący do dworu w sprawie Poskowicza", "Apelacja"),
])
merge_or_add("Wojciech", "Poskowicz", "Poskowicz, Woyciech Poskowicz", "Kraśnik", "szewc / mieszczanin", [
    w(719, 1734, "pozwany w cechu przez Grymuzę i Szulcińskiego", "Dekret"),
    w(720, 1734, "skazany na 1 grzywnę sądowi i publiczną deprekację", "Dekret"),
])
merge_or_add("Franciszek", "Poskowicz", "Poskowicz, Franciszek Poskowicz", "Kraśnik", "mieszczanin", [
    w(719, 1734, "wzmiankowany w sporze z Antonim Szulcińskim", "Dekret"),
    w(720, 1734, "strona w dylacji z Szulcińskim o ściganie ku kościołowi", "Dekret"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski, Tomasz Tyrawski", "Kraśnik", "mieszczanin", [
    w(720, 1734, "sąsiad ćwierci pola Tyrawskiej", "Intromisja"),
])
merge_or_add("Helena", "Tyrawczanka", "Tyrawczanka, Helena Tyrawczanka, Helena", "Kraśnik", "żona Andrzeja Sadowskiego", [
    w(720, 1734, "sprzedawczyni ćwierci Tyrawskiej za 80 zł", "Intromisja"),
    w(721, 1734, "nabywczyni chałupy Pankowskiej w zamian za ćwierć Tyrawską", "Intromisja"),
])
merge_or_add("Stanisław", "Wilczyński", "Wilczyński, Stanisław Wilczynski Młynarz, Stanisław Wilczynski", "Kraśnik", "młynarz podmiejski", [
    w(720, 1734, "nabywca ćwierci Tyrawskiej za 80 zł", "Intromisja"),
    w(721, 1734, "puszczający chałupę Pankowską w zamian za ćwierć Tyrawską", "Intromisja"),
])
merge_or_add("Maryanna", "Jaroszewiczówna", "Jaroszewiczówna, Maryanna Jaroszewiczowna", "Kraśnik", "żona Stanisława Wilczyńskiego", [
    w(720, 1734, "nabywczyni ćwierci Tyrawskiej z mężem", "Intromisja"),
    w(721, 1734, "zamieniająca chałupę Pankowską z mężem", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzey Zdybiowicz", "Kraśnik", "burmistrz", [
    w(720, 1734, "burmistrz przy intromisji ćwierci Tyrawskiej", "Intromisja"),
])
merge_or_add("Franciszek", "Wietrzycki", "Wietrzycki, Franciszek Wietrzycki", "Kraśnik", "ławnik", [
    w(720, 1734, "ławnik przy intromisji ćwierci Tyrawskiej", "Intromisja"),
    w(723, 1734, "ławnik przy wizji dziecka Antoniego Latoszowicza", "Wizja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
    w(725, 1734, "ławnik przy wizji dziecka Antoniego Latoszowicza", "Wizja"),
])
merge_or_add("Lachman", "Słomowicz", "Słomowicz, Lachman Słomowicz", "Kraśnik", "obywatel żydowski", [
    w(721, 1734, "aktor przeciw Jędrzejowi Jankowiczowi o rzeczy ze skrzyni", "Dekret"),
    w(722, 1734, "aktor apelujący do ekonoma przeciw dekretowi", "Apelacja"),
])
merge_or_add("Resia", "Senderówna", "Senderówna, Resia Sendrowna", "Kraśnik", "obywatelka żydowska", [
    w(721, 1734, "aktorka z Lachmanem Słomowiczem przeciw Jankowiczowi", "Dekret"),
])
merge_or_add("Jędrzej", "Jankowicz", "Jankowicz, Jędrzey Jankowicz", "Kraśnik", "mieszczanin", [
    w(721, 1734, "pozwany z żoną o zaginięcie rzeczy z komory Słomowicza", "Dekret"),
    w(722, 1734, "pozwany w sprawie apelowanej przez Słomowicza do ekonoma", "Apelacja"),
])
merge_or_add("Maryanka", "Żydówka", "Żydówka, Niewierna Maryanka", "Kraśnik", "obywatelka żydowska", [
    w(722, 1734, "aktorka w dylacji przeciw Józefowi Latoszowiczowi o zadanie złodziejstwa", "Dylacja"),
])
merge_or_add("Jan", "Fissier", "Fissier, Jan Fissier kotlarz", "Kraśnik", "kotlarz", [
    w(722, 1734, "obducent podrapany i pogryziony przez Kazimierzową Pilaszkiewiczową", "Obdukcja"),
])
merge_or_add("Kazimierzowa", "Pilaszkiewiczowa", "Pilaszkiewiczowa, Kazimirzowa Pilaszkiewiczowa", "Kraśnik", "mieszczka", [
    w(722, 1734, "obducentka pobita przez Jana Fissiera kotlarza", "Obdukcja"),
])
merge_or_add("Marcinowa", "Stachowicz", "Stachowiczowa, Marcinowa Stachowiczowa", "Kraśnik", "zmarła mieszczka", [
    w(722, 1734, "zmarła testatorka chałupy i ogrodu", "Intromisja"),
])
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz, Kazimirz Stachowicz", "Kraśnik", "mieszczanin", [
    w(723, 1734, "czyniący reces z chałupy po bracie Marcinie na rzecz Szulcińskiego", "Intromisja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
])
merge_or_add("Błażej", "Stachowicz", "Stachowicz, Błazeia", "Kraśnik", "zmarły mieszczanin", [
    w(723, 1734, "zmarły ojciec Kazimierza i Marcina Stachowiczów", "Intromisja"),
])
merge_or_add("Marcin", "Stachowicz", "Stachowicz, Marcina", "Kraśnik", "zmarły mieszczanin", [
    w(723, 1734, "zmarły brat Kazimierza Stachowicza", "Intromisja"),
])
merge_or_add("Stanisław", "Wilk", "Wilk, Stanisław Wilk Młynarz", "Kraśnik", "młynarz podmiejski", [
    w(723, 1734, "obwiniony o rzucenie kłębkami konopnymi na dziecko Latoszowicza", "Wizja"),
    w(724, 1734, "dublet mikrofilmowy karty fol. 354v (#723)", "Dublet mikrofilmowy"),
    w(725, 1734, "skazany kontumacyjnie na 2 grzywny za niestawiennictwo", "Dekret kontumacyjny"),
])
merge_or_add("Stanisław", "Kidacki", "Kidacki, Stanisław Kidacki", "Kraśnik", "mieszczanin", [
    w(725, 1734, "protestujący przeciw Maryaszowi Frudze o pomówienie o kradzież", "Protestacja"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 29 (#701-#725)
known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            known_vocab.add(v)
            known_vocab.add(v.rstrip("?"))

missing = set()
total_tokens = 0
for rec in main_data:
    if int(rec["nr_skanu"]) < 701:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in known_vocab
                and clean not in known_vocab
                and f"{clean}?" not in known_vocab
                and last_word not in known_vocab
            ):
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part29.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part29.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow(fieldnames)
    for p in gen_data:
        writer.writerow([
            p.get("lp", ""),
            p.get("nazwisko", ""),
            p.get("imie", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", ""),
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j26_part29.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 29: {total_tokens}/{total_tokens} (100%).")
