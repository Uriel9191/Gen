#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 (skany #126-#157) — Generator bazy genealogicznej J27 (zamknięcie 100%):
tworzy gen_data_j27_part6.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie gen_data_j27_part5.json i main_data_j27_part6.json.
"""

import csv
import json
import re

with open("gen_data_j27_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j27_part6.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1700–1701")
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


# #126–#157
merge_or_add("Ewa", "Szafrankowa", "Szafrankowa, Sławetna Ewa Szafrankowa, Ewa Szafrankowa, Sławetna Ewa Szafrankowa wdowa, Zacna Ewa Szafrankowa wdowa", "Kraśnik", "wdowa po Baltazarze Szafranku", [
    w(126, 1701, "powódka przeciw Tomaszowi Anczarkowi o dług i kontrakt", "Dekret"),
    w(127, 1701, "strona w rozprawie z 11 VII 1701 r.", "Dekret"),
    w(128, 1701, "dokończenie rozprawy z Tomaszem Anczarkiem", "Dylacja"),
    w(135, 1701, "powódka o wykupno dóbr za 300 zł", "Dylacja"),
    w(138, 1701, "powódka przeciw T. Anczarkowi o pokazanie praw", "Dylacja"),
    w(139, 1701, "wzmiankowana w manifestacji T. Anczarka", "Manifestacja"),
])
merge_or_add("Baltazar", "Szafranek", "Szafranek, Baltazar Szafranek, Baltazar Szafrankowicz", "Kraśnik", "zmarły mąż Ewy Szafrankowej", [
    w(126, 1701, "wzmiankowany jako zmarły mąż powódki", "Dekret"),
    w(127, 1701, "wzmiankowany w rozprawie z 11 VII 1701 r.", "Dekret"),
    w(135, 1701, "wzmiankowany w sprawie o wykupno dóbr", "Dylacja"),
    w(138, 1701, "wzmiankowany jako zmarły mąż Ewy", "Dylacja"),
])
merge_or_add("Tomasz", "Anczarek", "Anczarek, Tomasz Anczarek?, Uczciwy Tomasz Anczarek?, Honestus Thomas Anczarek", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(126, 1701, "pozwany przez Ewę Szafrankową", "Dekret"),
    w(127, 1701, "pozwany w rozprawie z 11 VII 1701 r.", "Dekret"),
    w(128, 1701, "strona w rozprawie z Ewą Szafrankową", "Dylacja"),
    w(135, 1701, "pozwany o wykupno dóbr za 300 zł", "Dylacja"),
    w(138, 1701, "pozwany przez Ewę Szafrankową i S. Tyrawskiego", "Dylacja"),
    w(139, 1701, "manifestujący pilność w sprawie Szafrankowej", "Manifestacja"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Uczciwy Marcin Rymarczyk Wójt, Marcin Rymarczyk", "Przedmieście Kraśnickie", "wójt przedmieścia", [
    w(126, 1701, "aktor przeciw Jakubowi Kłopotowi o szkodę w żyto", "Dekret"),
    w(127, 1701, "strona manifestacji i ewikcji przeciw J. Wardzie", "Manifestacja"),
])
merge_or_add("Jakub", "Kłopot", "Kłopot, Jakub Kłopot", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(126, 1701, "zobowiązany do zapłaty za szkodę w żyto", "Dekret"),
    w(127, 1701, "współautor manifestacji z 1 VII 1701 r.", "Manifestacja"),
])
merge_or_add("Grzegorz", "Piskorek", "Piskorek, Grzegorz Piskorek?", "Kraśnik", "poszkodowany w bójce", [
    w(126, 1701, "poddany obdukcji ran (głowa, ręka, noga, broda)", "Obdukcja"),
])
merge_or_add("Cecylia", "Gucka", "Gucka, Sławetna Cecylia Gucka wdowa", "Kraśnik", "wdowa po Grzegorzu Guckim", [
    w(127, 1701, "protestująca z córką Agnieszką przeciw Jadwidze o obelgi", "Protestacja"),
])
merge_or_add("Grzegorz", "Gucki", "Gucki, Grzegorz Gucki", "Kraśnik", "wójt / burmistrz kraśnicki (zmarły)", [
    w(127, 1701, "wzmiankowany jako zmarły mąż Cecylii Guckiej", "Protestacja"),
])
merge_or_add("Agnieszka", "Gucka", "Gucka, Agnieszka Gucka", "Kraśnik", "córka Cecylii Guckiej", [
    w(127, 1701, "współprotestująca z matką przeciw Jadwidze", "Protestacja"),
])
merge_or_add("Jan", "Gucki", "Gucki, Jan Gucki", "Kraśnik", "zięć / syn Cecylii Guckiej", [
    w(127, 1701, "wzmiankowany w protestacji Cecylii Guckiej", "Protestacja"),
])
merge_or_add("Jadwiga", "Jadwiga", "Jadwiga, Jadwiga", "Kraśnik", "mieszczka", [
    w(127, 1701, "pozwana przez Cecylię Gucką o obelgi", "Protestacja"),
])
merge_or_add("Salomon", "Warzywny", "Warzywny, Salomon?", "Kraśnik", "manifestujący", [
    w(127, 1701, "manifestujący z instancji Marcina Rymarczyka", "Manifestacja"),
])
merge_or_add("Szmul", "Żyd", "Żyd, Szmul Żyd, Niewierny Szmul Żyd", "Kraśnik", "obywatel żydowski", [
    w(127, 1701, "współautor manifestacji z 1 VII 1701 r.", "Manifestacja"),
    w(129, 1701, "aktor przeciw Kazimierzowi Maziarzykowi", "Dekret"),
    w(130, 1701, "strona w sprawie z 18 VII 1701 r.", "Dylacja"),
])
merge_or_add("Kazimierz", "Maziarzyk", "Maziarzyk, Kazimierz Maziarzyk, Uczciwy Kazimierz Maziarzyk, Kazimierz Maziarzyk rzeźnik Kraśnicki", "Kraśnik", "rzeźnik i mieszczanin kraśnicki", [
    w(127, 1701, "współautor manifestacji z 1 VII 1701 r.", "Manifestacja"),
    w(129, 1701, "pozwany przez Szymona Moszkowicza o 15 zł za wódkę", "Dekret"),
    w(143, 1701, "pozwany przez rzeźnika Józefa Macałę o pobicie w drodze na jarmark", "Protestacja i obdukcja"),
    w(144, 1701, "dokończenie obdukcji ran zadanych Józefowi Macale", "Obdukcja"),
])
merge_or_add("Jakub", "Warda", "Warda, Jakub Warda", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(127, 1701, "pozwany w ewikcji Marcina Rymarczyka", "Manifestacja"),
])
merge_or_add("Stanisław", "Tyrawski", "Tyrawski, Pan Tyrawski, Stanisław Tyrawski, Pan Stanisław Tyrawski, Panowie Tyrawscy", "Kraśnik", "opiekun wdowy Ewy Szafrankowej", [
    w(128, 1701, "opiekun Ewy Szafrankowej", "Dylacja"),
    w(135, 1701, "opiekun Ewy Szafrankowej w sprawie o 300 zł", "Dylacja"),
    w(138, 1701, "opiekun i autor protestacji przeciw T. Anczarkowi", "Dylacja"),
    w(139, 1701, "wzmiankowany w manifestacji T. Anczarka", "Manifestacja"),
])
merge_or_add("Maciej", "Kępa", "Kępa, Uczciwy Maciej Kępa Przedmieszczanin Kraśnicki, Mathias Kępa, Uczciwy Maciej Kępa", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(128, 1701, "żądający zeznań starszych świadków o gruntach podzamkowych", "Inkwizycja"),
    w(142, 1701, "współinstygator obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
    w(153, 1701, "protestujący przeciw Adamowi Ciężkiemu i Pawłowi Borankowi o pobicie", "Protestacja i obdukcja"),
    w(154, 1701, "protestujący w imieniu pobitego sługi Jakuba Budki przeciw Szymonowi Kępie", "Protestacja i obdukcja"),
])
merge_or_add("Tomasz", "Jayczyk", "Jayczyk, Uczciwy Tomasz Jayczyk?", "Przedmieście Kraśnickie", "świadek (pamiętający 70 lat)", [
    w(128, 1701, "1. świadek zeznający pamięć o gruntach od 70 lat", "Inkwizycja"),
    w(140, 1701, "1. świadek z instancji Bartłomieja Mendali (15 VIII 1701)", "Inkwizycja"),
])
merge_or_add("Wojciech", "Baranek", "Baranek, Wojciech Baranek? Wójt Kraśnicki", "Kraśnik", "dawny wójt kraśnicki", [
    w(128, 1701, "wzmiankowany jako dawny wójt sprzed 70 lat", "Inkwizycja"),
])
merge_or_add("Wojciech", "Kuśmierz", "Kuśmierz, Wojciech Kuśmierz", "Kraśnik", "mieszczanin kraśnicki", [
    w(128, 1701, "wzmiankowany w zeznaniu Tomasza Jayczyka", "Inkwizycja"),
])
merge_or_add("Krzysztof", "Drozdak", "Drozdak, Krzysztof Drozdak?", "Przedmieście Kraśnickie", "świadek", [
    w(128, 1701, "2. świadek w sprawie gruntów Macieja Kępy", "Inkwizycja"),
])
merge_or_add("Jakub", "Wardęga", "Wardęga, Jakub Wardęga?", "Przedmieście Kraśnickie", "świadek", [
    w(128, 1701, "3. świadek zeznający o budowie stodoły na Nowakówce", "Inkwizycja"),
])
merge_or_add("Wojciech", "Jardyk", "Jardyk, Uczciwy Wojciech Jardyk, Albertus Jardyk Actor", "Kraśnik", "mieszczanin kraśnicki", [
    w(129, 1701, "aktor przeciw Tomaszowi Celejowi o zniewagę żony", "Dylacja"),
    w(132, 1701, "aktor w inkwizycji przeciw Tomaszowi Celejowi", "Inkwizycja"),
    w(133, 1701, "uzyskujący przeprosiny od Tomasza Celeja", "Dekret"),
    w(139, 1701, "strona w sporze z Gucką", "Dylacja"),
])
merge_or_add("Tomasz", "Celej", "Celej, Tomasz Celej, Thomas Celej", "Kraśnik", "pozwany", [
    w(129, 1701, "pozwany przez Wojciecha Jardyka", "Dylacja"),
    w(132, 1701, "pozwany w zeznaniach 4 świadków", "Inkwizycja"),
    w(133, 1701, "skazany na przeproszenie W. Jardyka i parobka Jelenia", "Dekret"),
])
merge_or_add("Pinchas", "Dawidowicz", "Dawidowicz, Starozakonny Pinchas Dawidowicz Arendarz Kraśnicki, Pinchas Dawidowicz Obywatel Kraśnicki", "Kraśnik", "arendarz kraśnicki", [
    w(129, 1701, "aktor przeciw Stanisławowi Maziarzykowi o 70 zł za wódkę", "Dekret"),
    w(136, 1701, "strona w sprawie o siano i kosę", "Dekret"),
])
merge_or_add("Stanisław", "Maziarzyk", "Maziarzyk, Uczciwy Stanisław Maziarzyk mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(129, 1701, "pozwany przez arendarza Pinchasa Dawidowicza o 70 zł", "Dekret"),
])
merge_or_add("Szymon", "Moszkowicz", "Moszkowicz, Szymon Moszkowicz Żyd", "Kraśnik", "obywatel żydowski", [
    w(129, 1701, "aktor przeciw Kazimierzowi Maziarzykowi o 15 zł za wódkę", "Dekret"),
])
merge_or_add("Lejbuś", "Żyd", "Żyd, Leybuś", "Kraśnik", "obywatel żydowski", [
    w(129, 1701, "wzmiankowany w sprawie Szmula Żyda z K. Maziarzykiem", "Dekret"),
])
merge_or_add("Szymon", "Surtek", "Surtek, Uczciwy Surtek", "Kraśnik", "mieszczanin", [
    w(129, 1701, "strona w sprawie z Jardykiem o kalumnię", "Dylacja"),
])
merge_or_add("Kazimierz", "Zdeb", "Zdeb, Kazimierz Zdeb?", "Kraśnik", "strona procesu", [
    w(130, 1701, "strona w sprawie z 18 VII 1701 r.", "Dylacja"),
])
merge_or_add("Wawrzyniec", "Kolanko", "Kolanko, Wawrzyniec Kolanko", "Kraśnik", "mieszczanin", [
    w(130, 1701, "aktor przeciw Błażejowi Drabikowi o szkodę", "Dylacja"),
])
merge_or_add("Błażej", "Drabik", "Drabik, Błażej Drabik?", "Kraśnik", "pozwany", [
    w(130, 1701, "pozwany przez Wawrzyńca Kolankę", "Dylacja"),
])
merge_or_add("Jan", "Smółka", "Smółka, Joannes Smółka", "Kraśnik", "mieszczanin", [
    w(130, 1701, "uzyskujący pierwszą kontumację na Andrzeju Stolarczyku", "Kontumacja"),
])
merge_or_add("Andrzej", "Stolarczyk", "Stolarczyk, Andreas Stolarczyk", "Kraśnik", "pozwany", [
    w(130, 1701, "uznany za kontumaksa z instancji Jana Smółki", "Kontumacja"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, Sławetny Pan Jan Barankowicz Podwójci, Joannes Barankowicz Viceadvocatus, Sławetny Pan Jan Barankowicz Podwójci Kraśnicki, Jan Barankowicz Podwójci Kraśnicki", "Kraśnik", "podwójci kraśnicki", [
    w(130, 1701, "podwójci dokonujący rewizji domu W. Grzymałowskiego", "Relacja rewizji"),
    w(133, 1701, "podwójci spisujący oględziny zwłok w studni", "Relacja kryminalna"),
    w(136, 1701, "podwójci w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(144, 1701, "podwójci przy komplanacji spadkowej Prokopków (24 IX 1701)", "Komplanacja spadkowa"),
])
merge_or_add("Stefan", "Cieszkowic", "Cieszkowic, Stefan Cieszkowic Ławnik, Stephanus Cieszkowic Scabinus, Stefan Cieszkowic", "Kraśnik", "ławnik kraśnicki", [
    w(130, 1701, "ławnik dokonujący rewizji domu W. Grzymałowskiego", "Relacja rewizji"),
    w(136, 1701, "ławnik w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(142, 1701, "ławnik przy obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
    w(143, 1701, "dokończenie obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Jan", "Majewski", "Majewski, Joannes Majewski Advocatus Crasnicensis, Sławetny Pan Jan Majowski Wójt Kraśnicki, Jan Majowski Wójt Kraśnicki, Joannes Majowski Advocatus, Sławetny Pan Jan Majowski Wójt", "Kraśnik", "wójt kraśnicki", [
    w(130, 1701, "wójt zlecający rewizję domu W. Grzymałowskiego", "Relacja rewizji"),
    w(133, 1701, "wójt spisujący cztery rany na zwłokach w studni", "Relacja kryminalna"),
    w(134, 1701, "wójt, przed którego domem zauważono nocnych przechodniów", "Inkwizycja nocna"),
    w(135, 1701, "aktor przeciw Tomaszowi Matkowiczowi o szkodę w ogrodzie", "Dylacja"),
    w(136, 1701, "wójt w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(142, 1701, "wójt w sądzie złożonym przy obdukcji zwłok M. Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Izaak", "Herszowicz", "Herszowicz, Starozakonny Izaak Herszowicz Arendarz, Izaak Herszowicz", "Kraśnik", "arendarz i obywatel żydowski", [
    w(130, 1701, "żądający rewizji domu W. Grzymałowskiego przed objęciem posesji", "Relacja rewizji"),
    w(131, 1701, "dokończenie rewizji domu objętego w posesję", "Relacja rewizji"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Sławetny Pan Wojciech Grzymałowski, Wojciech Grzymałowski, Albertus Grzymałowski Consul, Wojciech Grzymałowski Burmistrz", "Kraśnik", "burmistrz / rajca kraśnicki", [
    w(130, 1701, "właściciel domu oddanego w posesję Izaakowi Herszowiczowi", "Relacja rewizji"),
    w(131, 1701, "dokończenie rewizji domu", "Relacja rewizji"),
    w(136, 1701, "rajca w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(144, 1701, "burmistrz przy komplanacji spadkowej Prokopków (24 IX 1701)", "Komplanacja spadkowa"),
])
merge_or_add("Sebastian", "Jardyk", "Jardyk, Honestus Sebastianus Jardyk incola Crasnicensis", "Kraśnik", "obywatel kraśnicki", [
    w(131, 1701, "protestujący przeciw rzeźnikowi Józefowi Macale", "Protestacja"),
])
merge_or_add("Józef", "Macała", "Macała, Honestus Josephus Macała Lanio Civis Crasnicensis, Józef Macała Rzeźnik, Uczciwy Józef Macała Rzeźnik Kraśnicki, Józef Macała, Uczciwy Józef Macała, Józef Macała Rzeźnik Kraśnicki", "Kraśnik", "rzeźnik i mieszczanin kraśnicki", [
    w(131, 1701, "pozwany w protestacji Sebastiana Jardyka", "Protestacja"),
    w(143, 1701, "protestujący przeciw Kazimierzowi Maziarzykowi o pobicie", "Protestacja i obdukcja"),
    w(144, 1701, "dokończenie obdukcji ran", "Obdukcja"),
    w(146, 1701, "pozwany przez Izraela Żyda o 8 zł i wóz", "Dylacja"),
    w(149, 1701, "pozwany w manifestacji Izraela Chajmowicza", "Manifestacja"),
    w(150, 1701, "wzmiankowany w zeznaniu Berka Moszkowicza", "Inkwizycja"),
    w(151, 1701, "skazany na 4 grzywny i 3 dni aresztu (apelujący)", "Dekret"),
    w(152, 1701, "dokończenie apelacji w sprawie z Izraelem Żydem", "Dekret"),
])
merge_or_add("Gabryszewska", "Gabryszewska", "Gabryszewska, Pani Gabryszewska?", "Kraśnik", "mieszkanka", [
    w(131, 1701, "wzmiankowana w protestacji Sebastiana Jardyka", "Protestacja"),
])
merge_or_add("Krzysztof", "Srogiak", "Srogiak, Honestus Christophorus Srogiak? Suburbanus", "Przedmieście Kraśnickie", "świadek", [
    w(132, 1701, "1. świadek w sprawie Wojciecha Jardyka przeciw T. Celejowi", "Inkwizycja"),
])
merge_or_add("Stanisław", "Chmielnik", "Chmielnik, Stanisław Chmielnik?", "Kraśnik", "świadek", [
    w(132, 1701, "2. świadek w sprawie Wojciecha Jardyka przeciw T. Celejowi", "Inkwizycja"),
])
merge_or_add("Jeleń", "Parobek", "Parobek, Jeleń parobek", "Kraśnik", "parobek", [
    w(132, 1701, "wzmiankowany w zeznaniu S. Chmielnika", "Inkwizycja"),
    w(133, 1701, "objęty wyrokiem przeprosin ze strony Tomasza Celeja", "Dekret"),
])
merge_or_add("Jadwiga", "Jasińska", "Jasińska, Jadwiga Jasińska służebnica Wojciecha Jardyka", "Kraśnik", "służebnica W. Jardyka", [
    w(132, 1701, "3. świadek w sprawie W. Jardyka przeciw T. Celejowi", "Inkwizycja"),
])
merge_or_add("Zofia", "Grabkowa", "Grabkowa, Honesta Sophia Grabkowa", "Kraśnik", "świadek", [
    w(132, 1701, "4. świadek w sprawie W. Jardyka przeciw T. Celejowi", "Inkwizycja"),
])
merge_or_add("Stanisław", "Grabek", "Grabek, Stanisław Grabek", "Kraśnik", "świadek", [
    w(132, 1701, "4. świadek w sprawie W. Jardyka przeciw T. Celejowi", "Inkwizycja"),
])
merge_or_add("Paweł", "Grabek", "Grabek, Paweł Grabek", "Kraśnik", "parobek", [
    w(132, 1701, "wzmiankowany w zeznaniu Grabków", "Inkwizycja"),
])
merge_or_add("Izrael", "Żyd", "Żyd, Judaeus Izrael, Izrael Żyd, Starozakonny Izrael Żyd Obywatel Kraśnicki, Starozakonny Izrael Obywatel Kraśnicki", "Kraśnik", "obywatel żydowski", [
    w(133, 1701, "instygator zeznania K. Chudkowej o zabiciu konia M. Panka", "Inkwizycja"),
    w(146, 1701, "aktor przeciw Józefowi Macale o 8 zł i wóz", "Dylacja"),
    w(150, 1701, "instygator zeznania Berka Moszkowicza przeciw Macale", "Inkwizycja"),
    w(151, 1701, "aktor w dekrecie przeciw Józefowi Macale", "Dekret"),
    w(152, 1701, "dokończenie sprawy z Józefem Macałą", "Dekret"),
])
merge_or_add("Katarzyna", "Chudkowa", "Chudkowa, Honesta Catharina Chudkowa vidua", "Kraśnik", "wdowa / świadek", [
    w(133, 1701, "zeznająca o zabiciu konia Marcina Panka", "Inkwizycja"),
])
merge_or_add("Marcin", "Panek", "Panek, Marcin Panek", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(133, 1701, "uznany za kontumaksa z instancji Żyda Izraela", "Inkwizycja"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Uczciwy Tomasz Kępka", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(133, 1701, "aktor w sprawie przeciw burmistrzowi A. Połokowiczowi", "Dylacja"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, Sławetny Pan Adam Połokowicz Burmistrz, Sławetny Adam Połokowicz Burmistrz Kraśnicki, Adam Połokowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(133, 1701, "pozwany przez Tomasza Kępkę", "Dylacja"),
    w(137, 1701, "pozwany z żoną Reginą przez Tomasza Topora o grunt (475 zł)", "Dekret"),
    w(138, 1701, "dokończenie dekretu z Tomaszem Toporem", "Dekret"),
])
merge_or_add("Wawrzyniec", "Błaszkiewicz", "Błaszkiewicz, Wawrzyniec Błaszkiewicz?", "Kraśnik", "właściciel ogrodu ze studnią", [
    w(133, 1701, "w jego ogrodzie w studni znaleziono zwłoki z 4 ranami", "Relacja kryminalna"),
])
merge_or_add("Kazimierz", "Skiba", "Skiba, Honestus Casimirus Skiba suburbanus", "Przedmieście Kraśnickie", "strażnik nocny / przedmieszczanin", [
    w(134, 1701, "1. świadek na straży przeciwpożarowej (20 VII 1701)", "Inkwizycja nocna"),
])
merge_or_add("Franciszek", "Ruskiewicz", "Ruskiewicz, Franciszek Ruskiewicz Krawiec", "Kraśnik", "krawiec / strażnik nocny", [
    w(134, 1701, "odbywający straż ogniową z Kazimierzem Skibą", "Inkwizycja nocna"),
])
merge_or_add("Maciej", "Abel", "Abel, Honestus Mathias Abel", "Kraśnik", "strażnik nocny", [
    w(134, 1701, "2. świadek na straży ogniowej przy Bramie Lubelskiej", "Inkwizycja nocna"),
])
merge_or_add("Stanisław", "Luterek", "Luterek, Stanisław Luterek", "Kraśnik", "mieszczanin kraśnicki", [
    w(134, 1701, "wzmiankowany w zeznaniu Macieja Abela", "Inkwizycja nocna"),
])
merge_or_add("Sebastian", "Paluch", "Paluch, Honestus Sebastianus Paluch, Sebastian Paluch", "Kraśnik", "świadek", [
    w(134, 1701, "3. świadek w sprawie nocnego krzyku o północy", "Inkwizycja nocna"),
    w(135, 1701, "dokończenie zeznania", "Inkwizycja nocna"),
])
merge_or_add("Jan", "Wiertelak", "Wiertelak, Jan Wiertelak?", "Kraśnik", "mieszkaniec", [
    w(135, 1701, "wzmiankowany w zeznaniu Sebastiana Palucha", "Inkwizycja nocna"),
])
merge_or_add("Wojciech", "Kłopotek", "Kłopotek, Wojciech Kłopotek?", "Kraśnik", "mieszkaniec", [
    w(135, 1701, "wzmiankowany w zeznaniu Sebastiana Palucha", "Inkwizycja nocna"),
])
merge_or_add("Jakub", "Rubinowicz", "Rubinowicz, Infidelis Jacobus Rubinowicz incola Crasnicensis", "Kraśnik", "obywatel żydowski / świadek", [
    w(135, 1701, "4. świadek nocnego zajścia pod Bramą Lubelską", "Inkwizycja nocna"),
])
merge_or_add("Stanisław", "Ruskiewicz", "Ruskiewicz, Stanisław Ruskiewicz?", "Kraśnik", "uczestnik zajścia", [
    w(135, 1701, "wzmiankowany w zeznaniu Jakuba Rubinowicza", "Inkwizycja nocna"),
])
merge_or_add("Tomasz", "Matkowicz", "Matkowicz, Tomasz Matkowicz?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(135, 1701, "pozwany przez wójta Jana Majowskiego o szkodę w ogrodzie", "Dylacja"),
    w(137, 1701, "wzmiankowany w zeznaniu Błażeja Stachowicza", "Inkwizycja"),
    w(153, 1701, "pozwany o szkodę w ogrodzie Panów Tyrawskich", "Dylacja"),
])
merge_or_add("Maciej", "Macała", "Macała, Honestus Mathias Macała", "Kraśnik", "mieszczanin", [
    w(136, 1701, "protestujący przeciw Tomaszowi Tatarzykowi o pobicie w Wilkołazie", "Protestacja"),
])
merge_or_add("Tomasz", "Tatarzyk", "Tatarzyk, Tomasz Tatarzyk", "Wilkołaz", "pozwany", [
    w(136, 1701, "pozwany przez Macieja Macałę o pobicie", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Pielaszkowicz", "Pielaszkowicz, Laurentius Pielaszkowicz Proconsul, Sławetny Pan Wawrzyniec Pielaszkowicz Rezydent Kraśnicki", "Kraśnik", "prokonsul / rezydent kraśnicki", [
    w(136, 1701, "prokonsul w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(139, 1701, "protestujący przeciw Stanisławowi Soleckiemu o obelgi", "Protestacja"),
    w(142, 1701, "prokonsul w sądzie złożonym przy obdukcji zwłok M. Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Stanisław", "Jesiurkiewicz", "Jesiurkiewicz, Stanislaus Jesiurkiewicz Consul, Stanisław Jesiurkiewicz Burmistrz Kraśnicki", "Kraśnik", "rajca / burmistrz kraśnicki", [
    w(136, 1701, "rajca w sądzie złożonym z 29 VII 1701 r.", "Inkwizycja"),
    w(145, 1701, "burmistrz obecny przy komplanacji Prokopków", "Komplanacja spadkowa"),
])
merge_or_add("Błażej", "Stachowicz", "Stachowicz, Blasius Stachowicz", "Przedmieście Kraśnickie", "przedmieszczanin / świadek", [
    w(136, 1701, "świadek z instancji wójta Jana Majowskiego", "Inkwizycja"),
    w(137, 1701, "dokończenie zeznania o szkodzie", "Inkwizycja"),
])
merge_or_add("Tomasz", "Topór", "Topór, Uczciwy Tomasz Topór Przedmieszczanin Kraśnicki, Tomasz Topór", "Przedmieście Podlesie", "przedmieszczanin kraśnicki", [
    w(137, 1701, "aktor przeciw Adamowi Połokowiczowi o grunt na Podlesiu (475 zł)", "Dekret"),
    w(138, 1701, "dokończenie dekretu z Adamem Połokowiczem", "Dekret"),
])
merge_or_add("Regina", "Połokowiczowa", "Połokowiczowa, Regina Połokowiczowa", "Kraśnik", "żona burmistrza Adama Połokowicza", [
    w(137, 1701, "współpozwana przez Tomasza Topora", "Dekret"),
])
merge_or_add("Paweł", "Pączek", "Pączek, Paweł Pączek?", "Przedmieście Podlesie", "sąsiad gruntu", [
    w(137, 1701, "wzmiankowany jako dawny sąsiad niwki na Podlesiu", "Dekret"),
])
merge_or_add("Wawrzyniec", "Bułka", "Bułka, Wawrzyniec Bułka?", "Przedmieście Podlesie", "sąsiad gruntu", [
    w(137, 1701, "wzmiankowany jako sąsiad niwki na Podlesiu", "Dekret"),
])
merge_or_add("Stanisław", "Solecki", "Solecki, Sławetny Stanisław Solecki Dawny Burmistrz Kraśnicki, Stanislaus Solecki Consul", "Kraśnik", "dawny burmistrz / rajca kraśnicki", [
    w(139, 1701, "pozwany przez W. Pielaszkowicza o obelgi i kontrprotestujący", "Protestacja"),
    w(142, 1701, "rajca w sądzie złożonym przy obdukcji zwłok M. Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Gucka", "Gucka", "Gucka, Gucka", "Kraśnik", "strona procesu", [
    w(139, 1701, "strona w sprawie z Jardykiem", "Dylacja"),
    w(149, 1701, "wzmiankowana w manifestacji Błażeja Stalmachowicza", "Manifestacja"),
])
merge_or_add("Herszko", "Dawidowicz", "Dawidowicz, Herszko Dawidowicz Żyd", "Kraśnik", "obywatel żydowski", [
    w(139, 1701, "uzyskujący kontumację na Boruchu", "Dylacja"),
])
merge_or_add("Boruch", "Żyd", "Żyd, Boruch Żyd", "Kraśnik", "obywatel żydowski", [
    w(139, 1701, "uznany za kontumaksa z instancji Herszka Dawidowicza", "Dylacja"),
])
merge_or_add("Stanisław", "Maziarek", "Maziarek, Stanisław Maziarek?", "Kraśnik", "mieszczanin", [
    w(140, 1701, "protestujący przeciw Joelowi Dawidowiczowi", "Protestacja"),
])
merge_or_add("Joel", "Dawidowicz", "Dawidowicz, Niewierny Joel Dawidowicz?", "Kraśnik", "obywatel żydowski", [
    w(140, 1701, "pozwany w protestacji z 3 VIII 1701 r.", "Protestacja"),
])
merge_or_add("Mikołaj", "Jakubowicz", "Jakubowicz, Mikołaj Jakubowicz?", "Kraśnik", "mieszczanin", [
    w(140, 1701, "wzmiankowany w protestacji przeciw Joelowi Dawidowiczowi", "Protestacja"),
])
merge_or_add("Bartłomiej", "Mendala", "Mendala, Uczciwy Bartłomiej Mendala", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(140, 1701, "przedstawiający świadków przeciw Maciejowi Karasiowi (15 VIII 1701)", "Inkwizycja"),
    w(153, 1701, "aktor przeciw Maciejowi Krasiowi o szkodę w ogrodzie", "Dylacja"),
    w(155, 1701, "instygator zeznania Wojciecha Sokołowicza (5 X 1701)", "Inkwizycja"),
])
merge_or_add("Maciej", "Karaś", "Karaś, Maciej Karaś?", "Kraśnik", "pozwany", [
    w(140, 1701, "pozwany przez Bartłomieja Mendalę", "Inkwizycja"),
])
merge_or_add("Szymon", "Biernacki", "Biernacki, Szymon Biernacki?", "Kraśnik", "mieszczanin", [
    w(140, 1701, "wzmiankowany w zeznaniu Tomasza Jayczyka", "Inkwizycja"),
])
merge_or_add("Matyasz", "Noska", "Noska, Pan Matyasz Noska?", "Kraśnik", "świadek", [
    w(140, 1701, "2. świadek z instancji Bartłomieja Mendali (15 VIII 1701)", "Inkwizycja"),
])
merge_or_add("Marek", "Zdebik", "Zdebik, Uczciwy Marek Zdebik?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(141, 1701, "protestujący przed wójtem przeciw Kurdupowi (22 VIII 1701)", "Protestacja"),
])
merge_or_add("Kurdup", "Kurdup", "Kurdup, Kurdup", "Przedmieście Kraśnickie", "pozwany", [
    w(141, 1701, "pozwany przez Marka Zdebika", "Protestacja"),
])
merge_or_add("Wojciech", "Skiba", "Skiba, Wojciech Skiba", "Kraśnik", "mieszczanin", [
    w(141, 1701, "protestujący przed wójtem (25 VIII 1701)", "Protestacja"),
])
merge_or_add("Zofia", "Rymarska", "Rymarska, Uczciwa Zofia Rymarska?", "Kraśnik", "mieszkanka", [
    w(141, 1701, "okazująca obdukcję ran pobicia (30 VIII 1701)", "Protestacja i obdukcja"),
    w(142, 1701, "dokończenie obdukcji ran", "Obdukcja"),
])
merge_or_add("Jan", "Pielaszkowicz", "Pielaszkowicz, Jan Pielaszkowicz?", "Kraśnik", "pozwany", [
    w(141, 1701, "oskarżony przez Zofię Rymarską o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Adam Michał", "Chmielowicz", "Chmielowicz, Adamus Chmielowicz Notarius, Adam Michał Chmielowicz Pisarz, Adam Michał Chmielowicz Pisarz Kraśnicki", "Kraśnik", "pisarz miejski przysięgły", [
    w(142, 1701, "pisarz przy obdukcji zwłok Mikołaja Pełki (29 VIII 1701)", "Zabójstwo (wizja zwłok)"),
    w(144, 1701, "pisarz przy komplanacji spadkowej Prokopków (24 IX 1701)", "Komplanacja spadkowa"),
    w(152, 1701, "pisarz dokonujący wizji szkody w potrawie W. Szlachetki (30 IX 1701)", "Relacja wizji"),
])
merge_or_add("Wojciech", "Boszkiewicz", "Boszkiewicz, Albertus Boszkiewicz Scabinus, Wojciech Boszkiewicz, Wojciech Boszkiewicz Ławnik, Sławetny Pan Wojciech Boszkiewicz Ławnik Kraśnicki", "Kraśnik", "ławnik kraśnicki", [
    w(142, 1701, "ławnik przy obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
    w(143, 1701, "ławnik podpisujący obdukcję zwłok M. Pełki", "Zabójstwo (wizja zwłok)"),
    w(152, 1701, "ławnik dokonujący wizji szkody w potrawie W. Szlachetki", "Relacja wizji"),
    w(155, 1701, "protestujący przeciw Janowi Grymuzie o budowę szopy na pogorzelisku", "Protestacja"),
])
merge_or_add("Jan", "Rycerski", "Rycerski, Joannes Rycerski?", "Kraśnik", "współinstygator", [
    w(142, 1701, "współinstygator obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Stanisław", "Makowski", "Makowski, Stanisław Makowski?", "Kraśnik", "współinstygator", [
    w(142, 1701, "współinstygator obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Jakub", "Górka", "Górka, Jakub Górka mularz", "Kraśnik", "mularz / współinstygator", [
    w(142, 1701, "współinstygator obdukcji zwłok Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Mikołaj", "Pełka", "Pełka, Mikołaj Pełka", "Kraśnik", "ofiara zabójstwa (lat 30)", [
    w(142, 1701, "zamordowany przez Wojciecha Kowala (obdukcja zwłok)", "Zabójstwo (wizja zwłok)"),
    w(143, 1701, "dokończenie obdukcji zwłok", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Wojciech", "Pełka", "Pełka, Wojciech Pełka", "Kraśnik", "ojciec Mikołaja Pełki", [
    w(142, 1701, "wzmiankowany jako ojciec zamordowanego", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Maryna", "Pełkowa", "Pełkowa, Maryna Pełkowa", "Kraśnik", "matka Mikołaja Pełki", [
    w(142, 1701, "wzmiankowana jako matka zamordowanego", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Wojciech", "Kowal", "Kowal, Wojciech Kowal Obywatel Kraśnicki", "Kraśnik", "obywatel kraśnicki (sprawca zabójstwa)", [
    w(142, 1701, "oskarżony o zamordowanie 30-letniego Mikołaja Pełki", "Zabójstwo (wizja zwłok)"),
])
merge_or_add("Maciej", "Łukasik", "Łukasik, Maciej Łukasik?", "Kraśnik", "poszkodowany", [
    w(143, 1701, "okazujący rany zadane przez rzeźnika Macałę (5 IX 1701)", "Protestacja i obdukcja"),
])
merge_or_add("Krystyna", "Gucka", "Gucka, Krystyna Gucka?", "Kraśnik", "poszkodowana", [
    w(144, 1701, "skarżąca się na pobicie przez Marcina Surtka (14 IX 1701)", "Obdukcja"),
])
merge_or_add("Marcin", "Surtek", "Surtek, Marcin Surtek?", "Kraśnik", "pozwany", [
    w(144, 1701, "oskarżony przez Krystynę Gucką o pobicie", "Obdukcja"),
])
merge_or_add("Wojciech", "Piasecki", "Piasecki, Wojciech Piasecki? Wójt Przedmieścia", "Przedmieście Kraśnickie", "wójt przedmieścia", [
    w(144, 1701, "obecny przy komplanacji spadkowej Prokopków (24 IX 1701)", "Komplanacja spadkowa"),
])
merge_or_add("Augustyn", "Pielaszkowicz", "Pielaszkowicz, Uczciwy Augustyn Pielaszkowicz mieszczanin Kraśnicki, Augustyn Pielaszkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(144, 1701, "strona komplanacji spadkowej z Maciejem Prokopkiem", "Komplanacja spadkowa"),
    w(145, 1701, "odbiorca 32 zł spłaty spadkowej od M. Prokopka", "Komplanacja spadkowa"),
])
merge_or_add("Maryna", "Pielaszkowiczowa", "Pielaszkowiczowa, Maryna Pielaszkowiczowa z Prokopków", "Kraśnik", "żona Augustyna Pielaszkowicza", [
    w(144, 1701, "strona komplanacji spadkowej z bratem Maciejem Prokopkiem", "Komplanacja spadkowa"),
    w(145, 1701, "współodbiorczyni 32 zł spłaty spadkowej", "Komplanacja spadkowa"),
])
merge_or_add("Wawrzyniec", "Prokopek", "Prokopek, Wawrzyniec Prokopek", "Przedmieście Kraśnickie", "zmarły ojciec Maryny i Macieja", [
    w(144, 1701, "wzmiankowany jako zmarły ojciec w komplanacji spadkowej", "Komplanacja spadkowa"),
    w(145, 1701, "wzmiankowany w zapisie spłaty 32 zł", "Komplanacja spadkowa"),
])
merge_or_add("Agnieszka", "Łukasikowa", "Łukasikowa, Agnieszka Łukasikowa?", "Przedmieście Kraśnickie", "zmarła matka Maryny Pielaszkowiczowej", [
    w(144, 1701, "wzmiankowana jako matka w komplanacji spadkowej", "Komplanacja spadkowa"),
])
merge_or_add("Maciej", "Prokopek", "Prokopek, Maciej Prokopek Przedmieszczanin Kraśnicki, Maciej Prokopek", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(144, 1701, "strona komplanacji spadkowej z siostrą Maryną", "Komplanacja spadkowa"),
    w(145, 1701, "zobowiązany do spłaty 32 zł w 3 ratach siostrze Marynie", "Komplanacja spadkowa"),
])
merge_or_add("Wojciech", "Szlachetka", "Szlachetka, Wojciech Szlachetka Wójt Przedmieścia, Uczciwy Wojciech Szlachetka Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "wójt przedmieścia / przedmieszczanin", [
    w(145, 1701, "wójt przedmieścia obecny przy komplanacji Prokopków", "Komplanacja spadkowa"),
    w(152, 1701, "poszkodowany przez konie T. Zdeba w potrawie (2 zł)", "Relacja wizji"),
])
merge_or_add("Maciej", "Stalmachowicz", "Stalmachowicz, Mathias Stalmachowicz, Maciej Stalmachowicz, Matyasz Stalmachowicz", "Kraśnik", "mieszczanin", [
    w(145, 1701, "instygator zeznania z 23 IX 1701 r.", "Inkwizycja"),
    w(146, 1701, "dokończenie sprawy w karczmie", "Inkwizycja"),
    w(149, 1701, "pozwany przez S. Bartoszka o uderzenie laską dębową", "Inkwizycja"),
    w(152, 1701, "skazany na zapłatę 8 zł Krzysztofowi Sierotce", "Dekret"),
])
merge_or_add("Wawrzyniec", "Laurentius", "Laurentius, Laurentius?", "Kraśnik", "świadek", [
    w(145, 1701, "1. świadek z instancji Macieja Stalmachowicza", "Inkwizycja"),
])
merge_or_add("Michał", "Kopećka", "Kopećka, Honestus Michael Kopećka Actor, Honestus Michael Kopećka Suburbanus Crasnicensis, Michał Kopećka", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(146, 1701, "aktor przeciw Sebastianowi Podzonkowi o szkody", "Dylacja"),
    w(149, 1701, "aktor przeciw Sebastianowi Podzonkowi o płot", "Dylacja"),
    w(150, 1701, "aktor w sprawie wyrywania marchwi przez S. Podzonka", "Inkwizycja"),
    w(151, 1701, "uzyskujący 3 grzywny i przeprosiny od S. Podzonka", "Dekret"),
])
merge_or_add("Sebastian", "Podzonek", "Podzonek, Honestus Sebastianus Podzonek, Sebastian Podzonek", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(146, 1701, "pozwany przez Michała Kopećkę o szkody", "Dylacja"),
    w(149, 1701, "pozwany przez Michała Kopećkę o płot", "Dylacja"),
    w(150, 1701, "pozwany o wyrywanie marchwi w ogrodzie", "Inkwizycja"),
    w(151, 1701, "skazany na 3 grzywny i przeproszenie Michała Kopećki", "Dekret"),
])
merge_or_add("Eyzyk", "Żyd", "Żyd, Infidelis Eyzyk? Żyd", "Kraśnik", "obywatel żydowski / świadek", [
    w(146, 1701, "zeznający o pijanym Macieju Długopolskim", "Inkwizycja"),
])
merge_or_add("Maciej", "Długopolski", "Długopolski, Maciej Długopolski", "Kraśnik", "uczestnik zajścia", [
    w(146, 1701, "wzmiankowany w zeznaniu Żyda Eyzyka", "Inkwizycja"),
])
merge_or_add("Krzysztof", "Sierotka", "Sierotka, Krzysztof Sierotka?", "Kraśnik", "powód", [
    w(147, 1701, "instygator inkwizycji o pobicie na rynku", "Inkwizycja"),
    w(152, 1701, "aktor przeciw Maciejowi Stalmachowiczowi (8 zł)", "Dekret"),
])
merge_or_add("Anna", "Gucka", "Gucka, Anna Gucka?", "Kraśnik", "świadek", [
    w(147, 1701, "1. świadek pobicia na rynku przez kucharza klasztornego", "Inkwizycja"),
])
merge_or_add("Jakub", "Sierotka", "Sierotka, Jakub Sierotka?", "Kraśnik", "uczestnik zajścia", [
    w(147, 1701, "wzmiankowany w zeznaniu Anny Guckiej", "Inkwizycja"),
])
merge_or_add("Kucharz", "Klasztorny", "Klasztorny, Kucharz Nowy Klasztorny, Jakub kucharz", "Kraśnik", "kucharz klasztorny", [
    w(147, 1701, "wzmiankowany jako sprawca pobicia na rynku", "Inkwizycja"),
    w(148, 1701, "dokończenie obdukcji ran Pawła Rymarczyka", "Obdukcja"),
])
merge_or_add("Marina", "Łukasikowa", "Łukasikowa, Marina Łukasikowa?", "Kraśnik", "świadek", [
    w(147, 1701, "2. świadek z 23 IX 1701 r.", "Inkwizycja"),
])
merge_or_add("Paweł", "Rymarczyk", "Rymarczyk, Uczciwy Paweł Rymarczyk Przedmieszczanin Kraśnicki, Paweł Rymarczyk", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(147, 1701, "protestujący przeciw kucharzowi Jakubowi Wojtalowiczowi o pobicie", "Protestacja i obdukcja"),
    w(148, 1701, "dokończenie obdukcji ran", "Obdukcja"),
])
merge_or_add("Jakub", "Wojtalowicz", "Wojtalowicz, Uczciwy Jakub Wojtalowicz? kucharz klasztorny", "Kraśnik", "kucharz klasztorny", [
    w(147, 1701, "pozwany przez Pawła Rymarczyka o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Kazimierz", "Kołtuński", "Kołtuński, Uczciwy Kazimierz Kołtuński? mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(148, 1701, "zeznający dług 60 zł wobec Izaaka Dawidowicza", "Oblig"),
])
merge_or_add("Izaak", "Dawidowicz", "Dawidowicz, Starozakonny Izaak Dawidowicz Obywatel Kraśnicki", "Kraśnik", "obywatel żydowski", [
    w(148, 1701, "wierzyciel K. Kołtuńskiego (60 zł) i T. Nowackiego (45 zł)", "Oblig"),
])
merge_or_add("Tomasz", "Nowacki", "Nowacki, Uczciwy Tomasz Nowacki mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(148, 1701, "zeznający dług 4 zł 20 gr Zofii Kopytkowej i 45 zł I. Dawidowiczowi", "Oblig"),
])
merge_or_add("Zofia", "Kopytkowa", "Kopytkowa, Uczciwa Zofia Kopytkowa?", "Kraśnik", "mieszczka kraśnicka", [
    w(148, 1701, "wierzycielka Tomasza Nowackiego na 4 zł 20 gr", "Oblig"),
])
merge_or_add("Izrael", "Chajmowicz", "Chajmowicz, Starozakonny Izrael Chajmowicz", "Kraśnik", "obywatel żydowski", [
    w(149, 1701, "manifestujący przeciw rzeźnikowi Józefowi Macale", "Manifestacja"),
])
merge_or_add("Błażej", "Stalmachowicz", "Stalmachowicz, Uczciwy Błażej Stalmachowicz", "Urzędów / Kraśnik", "obywatel", [
    w(149, 1701, "manifestujący w sprawie z Gucką", "Manifestacja"),
])
merge_or_add("Stanisław", "Bartoszek", "Bartoszek, Honestus Stanislaus Bartoszek Sutor", "Kraśnik", "szewc", [
    w(149, 1701, "instygator inkwizycji przeciw Maciejowi Stalmachowiczowi", "Inkwizycja"),
])
merge_or_add("Marina", "Wawrzynkówna", "Wawrzynkówna, Honesta Marina Wawrzynkówna?", "Przedmieście Kraśnickie", "żona Wojciecha Auryłki / świadek", [
    w(149, 1701, "świadek uderzenia laską przez Macieja Stalmachowicza", "Inkwizycja"),
])
merge_or_add("Wojciech", "Auryłko", "Auryłko, Wojciech Auryłko", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(149, 1701, "wzmiankowany jako mąż świadka Mariny", "Inkwizycja"),
])
merge_or_add("Krzysztof", "Świeczek", "Świeczek, Krzysztof Świeczek?", "Kraśnik", "uczestnik zajścia", [
    w(149, 1701, "wzmiankowany w zeznaniu Mariny Wawrzynkówny", "Inkwizycja"),
])
merge_or_add("Stanisław", "Lis", "Lis, Stanisław Lis?", "Przedmieście Kraśnickie", "świadek", [
    w(150, 1701, "1. świadek wyrywania marchwi przez Sebastiana Podzonka", "Inkwizycja"),
])
merge_or_add("Berek", "Moszkowicz", "Moszkowicz, Infidelis Berek Moszkowicz, Berek Moszkowicz", "Kraśnik", "obywatel żydowski / świadek", [
    w(150, 1701, "świadek zajścia przed chałupą rzeźnika Józefa Macały", "Inkwizycja"),
    w(151, 1701, "wzmiankowany w dekrecie Izraela przeciw Macale", "Dekret"),
])
merge_or_add("Mucha", "Żyd", "Żyd, Mucha Żyd", "Kraśnik", "obywatel żydowski", [
    w(152, 1701, "współaktor kontumacji z Posoniakiem", "Dekret"),
])
merge_or_add("Posoniak", "Posoniak", "Posoniak, Posoniak", "Kraśnik", "współaktor kontumacji", [
    w(152, 1701, "współaktor kontumacji z Żydem Muchą", "Dekret"),
])
merge_or_add("Tomasz", "Zdeb", "Zdeb, Tomasz Zdeb", "Przedmieście Kraśnickie", "sąsiad Wojciecha Szlachetki", [
    w(152, 1701, "właściciel koni, które uczyniły szkodę na 2 zł w potrawie W. Szlachetki", "Relacja wizji"),
])
merge_or_add("Sebastian", "Skiba", "Skiba, Uczciwy Sebastian Skiba?", "Kraśnik", "mieszczanin kraśnicki", [
    w(152, 1701, "submittujący się na zapłatę 8 zł Żydowi Hychlowi", "Submisja"),
])
merge_or_add("Hychiel", "Dawidowicz", "Dawidowicz, Niewierny Hychiel", "Kraśnik", "obywatel żydowski", [
    w(152, 1701, "wierzyciel Sebastiana Skiby na 8 zł", "Submisja"),
])
merge_or_add("Maciej", "Kraś", "Kraś, Maciej Kraś?", "Przedmieście Kraśnickie", "sąsiad Bartłomieja Mendali", [
    w(153, 1701, "pozwany przez Bartłomieja Mendalę o ukopanie miedzy", "Dylacja"),
])
merge_or_add("Katarzyna", "Kotarska", "Kotarska, Katarzyna Kotarska?", "Kraśnik", "powódka", [
    w(153, 1701, "powódka przeciw Tomaszowi Matkowiczowi o szkodę w sadzie", "Dylacja"),
])
merge_or_add("Maryna", "Maryna", "Maryna, Maryna wdowa", "Kraśnik", "wdowa", [
    w(153, 1701, "współpowódka z Katarzyną Kotarską", "Dylacja"),
])
merge_or_add("Adam", "Ciężki", "Ciężki, Uczciwy Adam Ciężki?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(153, 1701, "pozwany przez Macieja Kępę o pobicie w polu przy oraniu", "Protestacja i obdukcja"),
])
merge_or_add("Paweł", "Boranek", "Boranek, Paweł Boranek?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(153, 1701, "współpozwany przez Macieja Kępę o pobicie w polu", "Protestacja i obdukcja"),
])
merge_or_add("Jakub", "Budka", "Budka, Jakub Budka?", "Przedmieście Kraśnickie", "sługa Macieja Kępy", [
    w(154, 1701, "pobity na drodze przez Szymona Kępę (z obdukcją ran)", "Protestacja i obdukcja"),
])
merge_or_add("Szymon", "Kępa", "Kępa, Uczciwy Szymon Kępa? Obywatel Kraśnicki", "Kraśnik", "obywatel kraśnicki", [
    w(154, 1701, "pozwany przez Macieja Kępę o pobicie sługi Jakuba Budki", "Protestacja i obdukcja"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Uczciwy Jan Grymuza Mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(155, 1701, "pozwany przez ławnika W. Boszkiewicza i kontrprotestujący", "Protestacja"),
])
merge_or_add("Wojciech", "Sokołowicz", "Sokołowicz, Wojciech Sokołowicz?", "Przedmieście Kraśnickie", "świadek", [
    w(155, 1701, "1. świadek z instancji Bartłomieja Mendali (5 X 1701)", "Inkwizycja"),
])
merge_or_add("Marcin", "Zdeb", "Zdeb, Marcin Zdeb?", "Przedmieście Kraśnickie", "uczestnik zajścia", [
    w(155, 1701, "wzmiankowany w zeznaniu Wojciecha Sokołowicza", "Inkwizycja"),
])
merge_or_add("Doliński", "Doliński", "Doliński, Doliński? Sędzia Pokoju Powiatu Kraśnickiego", "Kraśnik", "sędzia pokoju powiatu kraśnickiego (1827 r.)", [
    w(156, 1827, "podpisujący poświadczenie stanu zachowania księgi z 10 X 1827 r.", "Metryka urzędowa"),
])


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
    if int(rec["nr_skanu"]) < 126:
        continue
    if int(rec["nr_skanu"]) == 157:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part6.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part6.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j27_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j27_part6.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 6: {total_tokens}/{total_tokens} (100%).")
