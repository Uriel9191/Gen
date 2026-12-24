#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 (skany #101-#125) — Generator bazy genealogicznej J27:
tworzy gen_data_j27_part5.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie gen_data_j27_part4.json i main_data_j27_part5.json.
"""

import csv
import json
import re

with open("gen_data_j27_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j27_part5.json", "r", encoding="utf-8") as f:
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


# #101–#125
merge_or_add("Franciszek", "Smoczek", "Smoczek, Franciszek Smoczek", "Wyżnica", "świadek z Wyżnicy", [
    w(101, 1701, "dokończenie zeznania o bójce S. Maziarzyka", "Inkwizycja"),
])
merge_or_add("Stanisław", "Maziarzyk", "Maziarzyk, Stanisław Maziarzyk", "Kraśnik", "parobek / brat Kazimierza Maziarzyka", [
    w(101, 1701, "wzmiankowany w zeznaniu F. Smoczka", "Inkwizycja"),
    w(102, 1701, "wzmiankowany w dekrecie G. Parobka", "Dekret"),
])
merge_or_add("Marianna", "Maziarzykowa", "Maziarzykowa, Marianna Maziarzykowa", "Kraśnik", "żona Kazimierza Maziarzyka", [
    w(101, 1701, "wzmiankowana w zeznaniu F. Smoczka", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Maziarzyk", "Maziarzyk, Kazimierz Maziarzyk", "Kraśnik", "rzeźnik / obywatel kraśnicki", [
    w(101, 1701, "wzmiankowany w zeznaniu F. Smoczka", "Inkwizycja"),
    w(102, 1701, "pozwany przez Grzegorza Parobka? (nakaz zapłaty abusu)", "Dekret"),
])
merge_or_add("Jan", "Posoniak", "Posoniak, Jan Posoniak?", "Kraśnik", "uczestnik zajścia", [
    w(101, 1701, "wzmiankowany w zeznaniu F. Smoczka", "Inkwizycja"),
])
merge_or_add("Stanisław", "Łaskowski", "Łaskowski, Stanisław Łaskowski?", "Kraśnik", "uczestnik zajścia", [
    w(101, 1701, "wzmiankowany w zeznaniu F. Smoczka", "Inkwizycja"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Sławetny Pan Wojciech Grzymałowski Rezydent Kraśnicki, Wojciech Grzymałowski, Spectabilis ac Honoratus Albertus Grzymałowski Consul Crasnicensis", "Kraśnik", "rezydent / burmistrz kraśnicki", [
    w(101, 1701, "kwitujący z K. Nowacką arendarza Herszka na 2230 zł", "Kwitacja"),
    w(102, 1701, "dokończenie kwitacji z Żydem Herszkiem", "Kwitacja"),
    w(109, 1701, "protestujący przeciw Herszkowi Herszkowiczowi o pobicie", "Protestacja"),
])
merge_or_add("Katarzyna", "Nowacka", "Nowacka, Katarzyna Nowacka", "Kraśnik", "wdowa po Wojciechu Nowackim lentwójcie", [
    w(101, 1701, "współkwitująca Żyda Herszka z 2230 zł", "Kwitacja"),
    w(102, 1701, "dokończenie kwitacji z Żydem Herszkiem", "Kwitacja"),
])
merge_or_add("Wojciech", "Nowacki", "Nowacki, Wojciech Nowacki Lentwójt Kraśnicki", "Kraśnik", "lentwójt kraśnicki (zmarły)", [
    w(101, 1701, "wzmiankowany jako zmarły mąż Katarzyny Nowackiej", "Kwitacja"),
])
merge_or_add("Herszek", "Żyd", "Żyd, Niewierny Herszko Arendarz Obywatel Kraśnicki, Żyd Herszko", "Kraśnik", "arendarz i obywatel żydowski", [
    w(101, 1701, "kwitowany przez Grzymałowskiego i Nowacką z 2230 zł", "Kwitacja"),
    w(102, 1701, "dokończenie kwitacji", "Kwitacja"),
])
merge_or_add("Grzegorz", "Parobek", "Parobek, Pracowity Grzegorz Parobek?", "Kraśnik", "parobek / powód", [
    w(102, 1701, "aktor przeciw Kazimierzowi Maziarzykowi", "Dekret"),
])
merge_or_add("Wojciech", "Kłopot", "Kłopot, Uczciwy Wojciech Kłopot, Wojciech Kłopot", "Kraśnik", "mieszczanin kraśnicki", [
    w(102, 1701, "składający do sekwestru 10 zł z komplanacji z S. Justkiem", "Manifestacja"),
    w(103, 1701, "wzmiankowany przy areszcie J. Wilka", "Areszt"),
    w(106, 1701, "wzmiankowany w zapisie Szymona Surtka", "Zapis"),
])
merge_or_add("Szymon", "Justek", "Justek, Szymon Justek", "Kraśnik", "mieszczanin kraśnicki", [
    w(102, 1701, "strona komplanacji z Wojciechem Kłopotem (10 zł)", "Manifestacja"),
    w(103, 1701, "wierzyciel w areszcie na dobrach młynarza J. Wilka", "Areszt"),
])
merge_or_add("Stanisław", "Luterak", "Luterak, Uczciwy Stanisław Luterak mieszczanin Kraśnicki, Stanisław Luterak", "Kraśnik", "mieszczanin kraśnicki", [
    w(102, 1701, "rozpoczynający protestację", "Protestacja"),
    w(103, 1701, "protestujący z Szymonem Zdebą przeciw Janowi Strawińskiemu", "Protestacja i obdukcja"),
])
merge_or_add("Szymon", "Zdeba", "Zdeba, Szymon Zdeba?, Honestus Simon Zdeba?, Szymon Zdeba", "Kraśnik", "mieszczanin kraśnicki", [
    w(103, 1701, "współprotestujący przeciw J. Strawińskiemu o pobicie żony", "Protestacja i obdukcja"),
    w(104, 1701, "instygator inkwizycji przeciw J. Strawińskiemu", "Inkwizycja"),
    w(105, 1701, "aktor przeciw Janowi Strawińskiemu o krzywdę żony", "Dylacja"),
    w(106, 1701, "wzmiankowany jako mąż Agnieszki Zdebowej", "Obdukcja"),
])
merge_or_add("Katarzyna", "Zdebowa", "Zdebowa, Katarzyna Zdebowa", "Kraśnik", "żona Szymona Zdeby", [
    w(103, 1701, "pobita przez Jana i Katarzynę Strawińskich", "Protestacja i obdukcja"),
])
merge_or_add("Jan", "Strawiński", "Strawiński, Uczciwy Jan Strawiński Obywatel Kraśnicki, Jan Strawiński, Uczciwy Jan Strawiński rzeźnik Kraśnicki", "Kraśnik", "obywatel / rzeźnik kraśnicki", [
    w(103, 1701, "pozwany przez S. Luteraka i S. Zdebę o pobicie", "Protestacja i obdukcja"),
    w(104, 1701, "pozwany w zeznaniach świadków o bójkę w chałupie", "Inkwizycja"),
    w(105, 1701, "protestujący przeciw Szymonowej Zdebowej", "Protestacja"),
    w(106, 1701, "wzmiankowany w obdukcji Agnieszki Zdebowej w izbie szpitalnej", "Obdukcja"),
])
merge_or_add("Katarzyna", "Strawińska", "Strawińska, Katarzyna Strawińska", "Kraśnik", "żona Jana Strawińskiego", [
    w(103, 1701, "współpozwana z mężem o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Tomasz", "Kowalczyk", "Kowalczyk, Uczciwy Tomasz Kowalczyk mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(103, 1701, "zeznający dług płatny na św. Jana 1701 r.", "Oblig"),
])
merge_or_add("Józef", "Wilk", "Wilk, Honestus Joseph Wilk młynarz Kraśnicki", "Kraśnik", "młynarz kraśnicki", [
    w(103, 1701, "objęty aresztem urzędowym na rzecz S. Justka i Żyda Moszka", "Areszt"),
])
merge_or_add("Moszko", "Żyd", "Żyd, Moszko Żyd", "Kraśnik", "obywatel żydowski", [
    w(103, 1701, "wierzyciel w areszcie na dobrach Józefa Wilka", "Areszt"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, Jan Barankowicz Wójt Kraśnicki, Pan Barankowicz", "Kraśnik", "wójt / podwójci kraśnicki", [
    w(103, 1701, "wzmiankowany przy areszcie na 10 zł", "Areszt"),
    w(115, 1701, "wzmiankowany jako właściciel domu w rynku", "Inkwizycja"),
])
merge_or_add("Tomasz", "Wójtowicz", "Wójtowicz, Honestus Thomas Wójtowicz?", "Kraśnik", "współinstygator", [
    w(104, 1701, "współinstygator inkwizycji przeciw J. Strawińskiemu", "Inkwizycja"),
])
merge_or_add("Bartłomiej", "Kłopot", "Kłopot, Bartłomiej Kłopot?", "Kraśnik", "świadek", [
    w(104, 1701, "1. świadek bójki u Strawińskiego", "Inkwizycja"),
])
merge_or_add("Janek", "Starzyna", "Starzyna, Janek Starzyna", "Kraśnik", "uczestnik zajścia", [
    w(104, 1701, "wzmiankowany w zeznaniu 1. świadka (gałąź)", "Inkwizycja"),
])
merge_or_add("Anna", "Macałowa", "Macałowa, Anna Macałowa", "Kraśnik", "świadek", [
    w(104, 1701, "2. świadek bójki w chałupie Strawińskiego", "Inkwizycja"),
])
merge_or_add("Marianna", "Starzyna", "Starzyna, Marianna Starzyna", "Kraśnik", "świadek", [
    w(104, 1701, "3. świadek bójki u Strawińskiego", "Inkwizycja"),
    w(105, 1701, "dokończenie zeznania", "Inkwizycja"),
])
merge_or_add("Andrzej", "Kowalik", "Kowalik, Andrzej Kowalik?", "Kraśnik", "świadek", [
    w(105, 1701, "4. świadek z instancji Jana Strawińskiego", "Inkwizycja"),
])
merge_or_add("Szymonowa", "Zdebowa", "Zdebowa, Szymonowa Zdebowa", "Kraśnik", "żona Szymona Zdeby", [
    w(105, 1701, "pozwana w protestacji Jana Strawińskiego", "Protestacja"),
])
merge_or_add("Stachowicz", "Stachowicz", "Stachowicz, Stachowicz", "Przedmieście Kraśnickie", "pozwany", [
    w(105, 1701, "uznany za kontumaksa z instancji Matkowicza", "Dylacja"),
])
merge_or_add("Tomasz", "Matkowicz", "Matkowicz, Matkowicz", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(105, 1701, "uzyskujący kontumację na Stachowiczu", "Dylacja"),
])
merge_or_add("Szymon", "Surtek", "Surtek, Uczciwy Szymon Surtek? winiarz, Szymon Surtek", "Przedmieście Kraśnickie", "winiarz / przedmieszczanin", [
    w(105, 1701, "rozpoczynający zapis z żoną Jadwigą (10 V 1701)", "Zapis"),
    w(106, 1701, "dokończenie zapisu", "Zapis"),
])
merge_or_add("Jadwiga", "Surtkowa", "Surtkowa, Jadwiga Surtkowa", "Przedmieście Kraśnickie", "żona Szymona Surtka", [
    w(105, 1701, "współzeznająca zapis (10 V 1701)", "Zapis"),
    w(106, 1701, "dokończenie zapisu", "Zapis"),
])
merge_or_add("Szymon", "Kłopot", "Kłopot, Szymon Kłopot", "Kraśnik", "mieszczanin", [
    w(106, 1701, "wzmiankowany w zapisie Szymona Surtka", "Zapis"),
])
merge_or_add("Krystyna", "Furklina", "Furklina, Krystyna Furklina wdowa", "Przedmieście Kraśnickie", "wdowa", [
    w(106, 1701, "wzmiankowana w zapisie Szymona Surtka", "Zapis"),
])
merge_or_add("Stefan", "Cieszkowic", "Cieszkowic, Stefan Cieszkowic Ławnik", "Kraśnik", "ławnik kraśnicki", [
    w(106, 1701, "ławnik dokonujący obdukcji Agnieszki Zdebowej w szpitalu", "Obdukcja"),
    w(111, 1701, "ławnik dokonujący obdukcji Zofii Zdebowej", "Obdukcja"),
    w(122, 1701, "ławnik obecny przy przysiędze P. Dawidowicza w bożnicy", "Przysięga w bożnicy"),
])
merge_or_add("Adam Michał", "Chmielowicz", "Chmielowicz, Adam Chmielowicz Pisarz, Adam Michał Chmielowicz Pisarz", "Kraśnik", "pisarz miejski przysięgły", [
    w(106, 1701, "pisarz dokonujący obdukcji Agnieszki Zdebowej w szpitalu", "Obdukcja"),
    w(111, 1701, "pisarz dokonujący obdukcji Zofii Zdebowej", "Obdukcja"),
    w(122, 1701, "pisarz obecny przy przysiędze P. Dawidowicza w bożnicy", "Przysięga w bożnicy"),
])
merge_or_add("Agnieszka", "Zdebowa", "Zdebowa, Agnieszka Zdebowa", "Kraśnik", "żona Szymona Zdeby", [
    w(106, 1701, "ciężko pobita przez J. Strawińskiego, badana w izbie szpitalnej", "Obdukcja"),
])
merge_or_add("Andrzej", "Panek", "Panek, Uczciwy Andrzej Panek", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(107, 1701, "protestujący przeciw Tomaszowi Zdebikowi o pobicie", "Protestacja i obdukcja"),
    w(113, 1701, "aktor przeciw Tomaszowi Zdebikowi o wymierzenie gruntu", "Dylacja"),
    w(114, 1701, "pozwany przez Tomasza Zdebika o miedzę i płot", "Protestacja"),
    w(116, 1701, "uczestnik zwady z Tomaszem Zdebem", "Inkwizycja"),
    w(117, 1701, "strona dekretu z Tomaszem Zdebem oraz ugody z synem Marcinem (30 zł)", "Dekret"),
    w(118, 1701, "ojciec zawierający zgodę z synem Marcinem Pankiem", "Zgoda"),
])
merge_or_add("Tomasz", "Zdebik", "Zdebik, Honestus Thomas Zdebik?, Tomasz Zdebik, Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki, Thomas Zdeb, Tomasz Zdeb", "Przedmieście Góra", "przedmieszczanin kraśnicki", [
    w(107, 1701, "pozwany przez Andrzeja Panka o pobicie", "Protestacja i obdukcja"),
    w(113, 1701, "pozwany przez Andrzeja Panka o wymierzenie gruntu", "Dylacja"),
    w(114, 1701, "protestujący przeciw Andrzejowi Pankowi o miedzę i płot", "Protestacja"),
    w(116, 1701, "instygator inkwizycji w sporze z Andrzejem Pankiem", "Inkwizycja"),
    w(117, 1701, "strona dekretów z A. Pankiem oraz z Krystyną i Anną Lenartkami", "Dekret"),
])
merge_or_add("Szymon", "Łęcki", "Łęcki, Uczciwy Szymon Łęcki?", "Wyżnica", "przedmieszczanin / chłop", [
    w(107, 1701, "protestujący z żoną Katarzyną przeciw Janowi Bartoszowi", "Protestacja"),
])
merge_or_add("Katarzyna", "Łęcka", "Łęcka, Katarzyna z Wyżnicy", "Wyżnica", "żona Szymona Łęckiego", [
    w(107, 1701, "współprotestująca przeciw Janowi Bartoszowi", "Protestacja"),
])
merge_or_add("Jan", "Bartosz", "Bartosz, Jan Bartosz?", "Kraśnik", "pozwany", [
    w(107, 1701, "pozwany przez Szymona Łęckiego o niedotrzymanie umowy", "Protestacja"),
])
merge_or_add("Tomasz", "Tomasz", "Tomasz, Tomasz", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(107, 1701, "rozpoczynający protestację", "Protestacja"),
    w(108, 1701, "protestujący przeciw Wawrzyńcowi Cieszkowiczowi o grunt", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Cieszkowicz", "Cieszkowicz, Wawrzyniec Cieszkowicz?", "Kraśnik", "pozwany", [
    w(108, 1701, "pozwany przez Tomasza o łąkę i grunt", "Protestacja"),
])
merge_or_add("Zofia", "Skibina", "Skibina, Uczciwa Zofia Skibina wdowa", "Kraśnik", "wdowa po Adamie Skibie", [
    w(108, 1701, "protestująca przeciw Krystynie Łopatce i Annie Ropinej o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Adam", "Skiba", "Skiba, Adam Skiba", "Kraśnik", "mieszczanin kraśnicki (zmarły)", [
    w(108, 1701, "wzmiankowany jako zmarły mąż Zofii Skibiny", "Protestacja i obdukcja"),
])
merge_or_add("Krystyna", "Łopatka", "Łopatka, Uczciwa Krystyna Łopatka?", "Kraśnik", "pozwana", [
    w(108, 1701, "pozwana przez Zofię Skibinę o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Anna", "Ropina", "Ropina, Anna Ropina", "Kraśnik", "żona Jana Ropy", [
    w(108, 1701, "współpozwana z matką Krystyną o pobicie Zofii Skibiny", "Protestacja i obdukcja"),
])
merge_or_add("Jan", "Ropa", "Ropa, Jan Ropa", "Kraśnik", "mąż Anny Ropinej", [
    w(108, 1701, "wzmiankowany jako mąż pozwanej Anny", "Protestacja i obdukcja"),
])
merge_or_add("Krystyna", "Krystyna", "Krystyna, Uczciwa Krystyna", "Kraśnik", "wdowa mieszczka kraśnicka", [
    w(108, 1701, "rozpoczynająca protestację", "Protestacja"),
    w(109, 1701, "protestująca o bochenek chleba i pobicie", "Protestacja"),
])
merge_or_add("Herszko", "Herszkowicz", "Herszkowicz, Infidelis Herszko Herszkowicz incola Crasnicensis", "Kraśnik", "obywatel żydowski", [
    w(109, 1701, "pozwany przez burmistrza W. Grzymałowskiego o pobicie i zniewagę", "Protestacja"),
])
merge_or_add("Maciej", "Barniak", "Barniak, Laboriosus Mathias Barniak? de Villa Rzeczyca, Maciej Barniak?", "Rzeczyca", "chłop z Rzeczycy", [
    w(109, 1701, "protestujący przeciw Wojciechowi Chmielowi o najście i pobicie", "Protestacja"),
    w(110, 1701, "dokończenie obdukcji ran", "Protestacja i obdukcja"),
])
merge_or_add("Wojciech", "Chmiel", "Chmiel, Wojciech Chmiel", "Rzeczyca", "pozwany", [
    w(109, 1701, "pozwany przez Macieja Barniaka o pobicie", "Protestacja"),
])
merge_or_add("Wojciech", "Ambrozik", "Ambrozik, Pracowity Wojciech Ambrozik? de Villa Wierzbica?", "Wierzbica", "chłop z Wierzbicy", [
    w(110, 1701, "protestujący przeciw Janowi Chmielowi o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Jan", "Chmiel", "Chmiel, Jan Chmiel?", "Wierzbica / Rzeczyca", "pozwany", [
    w(110, 1701, "pozwany przez Wojciecha Ambrozika", "Protestacja i obdukcja"),
])
merge_or_add("Anna", "Wójtówna", "Wójtówna, Honesta Anna Wójtówna? de Wilkołaz", "Wilkołaz", "mieszkanka Wilkołaza", [
    w(110, 1701, "dokonująca obdukcji przeciw Marinie Chmielowej?", "Obdukcja"),
])
merge_or_add("Marina", "Chmielowa", "Chmielowa, Marina Chmielowa?", "Kraśnik", "pozwana", [
    w(110, 1701, "pozwana w obdukcji Anny Wójtówny", "Obdukcja"),
])
merge_or_add("Adam", "Zdeb", "Zdeb, Uczciwy Adam Zdeb mieszczanin Kraśnicki, Adam Zdeb", "Kraśnik", "mieszczanin kraśnicki", [
    w(110, 1701, "proszący o obdukcję ran żony Zofii", "Protestacja"),
    w(113, 1701, "asystujący żonie Zofii w procesie przeciw Lenartkom", "Dylacja"),
])
merge_or_add("Zofia", "Zdebowa", "Zdebowa, Zofia Zdebowa, Adamowa Zdebowa", "Kraśnik", "żona Adama Zdeba", [
    w(110, 1701, "pobita przez Krystynę i Annę Lenartki", "Protestacja"),
    w(111, 1701, "poddana urzędowej obdukcji ran", "Obdukcja"),
    w(113, 1701, "powódka przeciw Lenartkom o pobicie", "Dylacja"),
    w(115, 1701, "wzmiankowana w zeznaniach świadków o bójce o chleb", "Inkwizycja"),
    w(116, 1701, "wzmiankowana w zeznaniu P. Foxowej", "Inkwizycja"),
    w(117, 1701, "współpowódka z mężem Tomaszem? przeciw Lenartkom", "Dekret"),
])
merge_or_add("Krystyna", "Lenartka", "Lenartka, Uczciwa Krystyna Lenartka wdowa, Krystyna Lenartka, Honesta Christina Lenartka Mater, Lenartka", "Kraśnik", "wdowa (matka Anny)", [
    w(110, 1701, "pozwana przez Adama Zdeba o pobicie żony", "Protestacja"),
    w(111, 1701, "wzmiankowana w obdukcji Zofii Zdebowej", "Obdukcja"),
    w(113, 1701, "pozwana przez Zofię Zdebową o pobicie", "Dylacja"),
    w(115, 1701, "strona w zeznaniach świadków o bójce o bochenek chleba", "Inkwizycja"),
    w(116, 1701, "wzmiankowana w zeznaniu P. Foxowej", "Inkwizycja"),
    w(117, 1701, "pozwana w sprawie odesłanej do zgody", "Dekret"),
])
merge_or_add("Anna", "Lenartka", "Lenartka, Anna Lenartka, Anna Lenartka Filia", "Kraśnik", "córka Krystyny Lenartki", [
    w(110, 1701, "współpozwana z matką przez Adama Zdeba", "Protestacja"),
    w(111, 1701, "wzmiankowana w obdukcji Zofii Zdebowej", "Obdukcja"),
    w(113, 1701, "współpozwana z matką o pobicie", "Dylacja"),
    w(115, 1701, "wzmiankowana w zeznaniach świadków", "Inkwizycja"),
    w(117, 1701, "współpozwana z matką Krystyną", "Dekret"),
])
merge_or_add("Wojciech", "Anczarek", "Anczarek, Laboriosus Albertus Anczarek de Wilkołaz", "Wilkołaz", "chłop z Wilkołaza", [
    w(111, 1701, "porąbany szablą przez Chmiela na jarmarku (świadek J. Sobol)", "Inkwizycja"),
])
merge_or_add("Jakub", "Sobol", "Sobol, Honestus Jacobus Sobol suburbanus Crasnicensis", "Przedmieście Kraśnickie", "przedmieszczanin / świadek", [
    w(111, 1701, "1. świadek porąbania Wojciecha Anczarka przez Chmiela", "Inkwizycja"),
])
merge_or_add("Jakub", "Dąbrowski", "Dąbrowski, Jakub Dąbrowski", "Kraśnik", "młynarz", [
    w(111, 1701, "wzmiankowany w zeznaniu Jakuba Sobola", "Inkwizycja"),
])
merge_or_add("Piotr", "Sienkiewicz", "Sienkiewicz, Piotr Sienkiewicz?", "Kraśnik", "mieszczanin", [
    w(111, 1701, "przed jego domem doszło do zajścia W. Anczarka z Chmielem", "Inkwizycja"),
])
merge_or_add("Chmiel", "Chmiel", "Chmiel, Chmiel", "Kraśnik", "sprawca pobicia", [
    w(111, 1701, "raniący szablą Wojciecha Anczarka na jarmarku", "Inkwizycja"),
])
merge_or_add("Jakub", "Młynarczyk", "Młynarczyk, Honestus Jacobus Młynarczyk, Jakub Młynarczyk", "Przedmieście Kraśnickie", "przedmieszczanin / świadek", [
    w(111, 1701, "2. świadek porąbania W. Anczarka", "Inkwizycja"),
    w(112, 1701, "dokończenie zeznania", "Inkwizycja"),
    w(114, 1701, "sąsiad przy sporze granicznym Tomasza Zdebika z A. Pankiem", "Protestacja"),
])
merge_or_add("Piotr", "Barankowicz", "Barankowicz, Piotr Barankowicz?", "Kraśnik", "mieszczanin", [
    w(112, 1701, "wzmiankowany w zeznaniu Jakuba Młynarczyka", "Inkwizycja"),
])
merge_or_add("Tomasz", "Jagiełka", "Jagiełka, Uczciwy Tomasz Jagiełka Przedmieszczanin Kraśnicki, Tomasz Jagiełka", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(112, 1701, "protestujący w imieniu syna Antoniego przeciw A. Pielaszkowiczowi", "Protestacja i obdukcja"),
    w(113, 1701, "aktor przeciw Augustynowi Pielaszkowiczowi", "Dylacja"),
    w(117, 1701, "uzyskujący nakaz kary na Augustynie Pielaszkowiczu", "Dekret"),
])
merge_or_add("Antoni", "Jagiełka", "Jagiełka, Antoni Jagiełka", "Przedmieście Kraśnickie", "syn Tomasza Jagiełki", [
    w(112, 1701, "pobity w polu koło Kopanin przez A. Pielaszkowicza", "Protestacja i obdukcja"),
])
merge_or_add("Augustyn", "Pielaszkowicz", "Pielaszkowicz, Uczciwy Augustyn Pielaszkowicz mieszczanin Kraśnicki, Augustyn Pielaszkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(112, 1701, "pozwany przez Tomasza Jagiełkę o pobicie syna Antoniego", "Protestacja i obdukcja"),
    w(113, 1701, "pozwany o pobicie", "Dylacja"),
    w(117, 1701, "zobowiązany do zapłaty grzywien i kosztów za pobicie", "Dekret"),
])
merge_or_add("Jan", "Konieczek", "Konieczek, Jan Konieczek", "Kraśnik", "syn Sebastiana Konieczka", [
    w(113, 1701, "aktor przeciw wdowie Elżbiecie Skibowej o ogród", "Dylacja"),
])
merge_or_add("Sebastian", "Konieczek", "Konieczek, Sebastian Konieczek", "Kraśnik", "ojciec Jana Konieczka", [
    w(113, 1701, "wzmiankowany jako ojciec powoda", "Dylacja"),
])
merge_or_add("Elżbieta", "Skibowa", "Skibowa, Elżbieta Skibowa? wdowa", "Kraśnik", "wdowa", [
    w(113, 1701, "pozwana przez Jana Konieczka o ogród", "Dylacja"),
])
merge_or_add("Stanisław", "Dańkowski", "Dańkowski, Stanisław Dańkowski?", "Kraśnik", "mieszczanin", [
    w(113, 1701, "protestujący przeciw Janowi Rycerskiemu o pobicie", "Protestacja"),
])
merge_or_add("Jan", "Rycerski", "Rycerski, Jan Rycerski?", "Kraśnik", "mieszczanin", [
    w(113, 1701, "pozwany w protestacji Stanisława Dańkowskiego", "Protestacja"),
    w(115, 1701, "wzmiankowany w zeznaniu S. Szafranka", "Inkwizycja"),
    w(118, 1701, "pozwany przez Stanisława Dudka", "Dylacja"),
    w(119, 1701, "strona kłótni w kościele ze Stanisławem Dudkiem", "Inkwizycja"),
    w(120, 1701, "strona dekretu o zgodę w kościele i wierzyciel M. Chudka", "Dekret"),
])
merge_or_add("Wojciech", "Kurdup", "Kurdup, Wojciech Kurdup, Kurdup", "Przedmieście Góra", "przedmieszczanin", [
    w(114, 1701, "wzmiankowany jako dawny posiadacz roli T. Zdebika", "Protestacja"),
    w(116, 1701, "świadek/rozjemca przy zwadzie Panka i Zdeba", "Inkwizycja"),
])
merge_or_add("Jakub", "Lis", "Lis, Jakub Lis", "Przedmieście Góra", "sąsiad", [
    w(114, 1701, "sąsiad przy sporze granicznym Tomasza Zdebika z A. Pankiem", "Protestacja"),
])
merge_or_add("Wojciech", "Skibka", "Skibka, Wojciech Skibka?", "Przedmieście Góra", "sąsiad", [
    w(114, 1701, "sąsiad przy sporze granicznym Tomasza Zdebika z A. Pankiem", "Protestacja"),
])
merge_or_add("Stanisław", "Dudek", "Dudek, Honestus Stanislaus Dudek, Honestus Stanislaus Dudek incola Crasnicensis, Uczciwy Stanisław Dudek, Stanisław Dudek", "Kraśnik", "obywatel kraśnicki", [
    w(115, 1701, "instygator zeznania Stanisława Szafranka", "Inkwizycja"),
    w(118, 1701, "aktor przeciw Janowi Rycerskiemu", "Dylacja"),
    w(119, 1701, "aktor w sprawie kłótni w kościele (świadek W. Machowicz)", "Inkwizycja"),
    w(120, 1701, "strona dekretu o zgodę w bractwie kościelnym", "Dekret"),
])
merge_or_add("Stanisław", "Szafranek", "Szafranek, Honestus Stanislaus Szafranek", "Kraśnik", "świadek", [
    w(115, 1701, "świadek w sprawie Stanisława Dudka", "Inkwizycja"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Honestus Thomas Kępka?", "Kraśnik", "świadek", [
    w(115, 1701, "1. świadek bójki Lenartki ze Zdebową na rynku", "Inkwizycja"),
])
merge_or_add("Ewa", "Laskowska", "Laskowska, Honesta Eva Laskowska? vidua", "Kraśnik", "wdowa / świadek", [
    w(115, 1701, "2. świadek bójki o bochenek chleba pod domem Barankowicza", "Inkwizycja"),
])
merge_or_add("Petronella", "Foxowa", "Foxowa, Petronella Foxowa?", "Kraśnik", "świadek", [
    w(115, 1701, "3. świadek z instancji Zdebowej o zajście na rynku", "Inkwizycja"),
    w(116, 1701, "dokończenie zeznania", "Inkwizycja"),
])
merge_or_add("Jan", "Jasiewicz", "Jasiewicz, Honestus Joannes Jasiewicz?", "Kraśnik", "świadek", [
    w(116, 1701, "świadek zwady Andrzeja Panka z Tomaszem Zdebem", "Inkwizycja"),
])
merge_or_add("Marianna", "Sołtysówna", "Sołtysówna, Marianna Sołtysówna służebnica Tomasza Zdeba", "Przedmieście Kraśnickie", "służebnica Tomasza Zdeba", [
    w(116, 1701, "świadek zajścia między Pankiem a Tomaszem Zdebem", "Inkwizycja"),
])
merge_or_add("Marcin", "Panek", "Panek, Marcin Panek", "Przedmieście Kraśnickie", "syn Andrzeja Panka", [
    w(117, 1701, "pozwany przez ojca o 30 zł ze sprzedaży dóbr", "Dekret"),
    w(118, 1701, "zawierający zgodę z ojcem Andrzejem Pankiem", "Zgoda"),
])
merge_or_add("Marina", "Służebnica Zagórskiego", "Służebnica Zagórskiego, Marina służebnica Zagórskiego", "Kraśnik", "służebnica", [
    w(117, 1701, "świadek z instancji Zdebowej", "Dekret"),
])
merge_or_add("Maciej", "Kłopot", "Kłopot, Uczciwy Maciej Kłopot Obywatel Kraśnicki, Maciej Kłopot", "Kraśnik", "obywatel kraśnicki (syn Sebastiana i Zofii)", [
    w(118, 1701, "sprzedający część roli Kłopotowskiej ku granicy Budzynia", "Kontrakt kupna-sprzedaży"),
    w(119, 1701, "dokończenie sprzedaży siostrze Annie za 33 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Sebastian", "Kłopot", "Kłopot, Sebastian Kłopot", "Przedmieście Kraśnickie", "zmarły ojciec Macieja i Anny Kłopotów", [
    w(118, 1701, "wzmiankowany jako ojciec sprzedawcy", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Zofia", "Kłopotowa", "Kłopotowa, Zofia z Mazurków Kłopotowa", "Przedmieście Kraśnickie", "matka Macieja i Anny Kłopotów", [
    w(118, 1701, "wzmiankowana jako matka sprzedawcy", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Jan", "Pielaszkowicz", "Pielaszkowicz, Jan Pielaszkowicz", "Kraśnik", "sąsiad / opiekun", [
    w(118, 1701, "sąsiad roli Kłopotowskiej", "Kontrakt kupna-sprzedaży"),
    w(124, 1701, "opiekun i przyjaciel wdowy Jadwigi Mazurkowej", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Paweł", "Mazurek", "Mazurek, Paweł Mazurek", "Przedmieście Kraśnickie", "przedmieszczanin (syn Tomasza Mazurka)", [
    w(118, 1701, "sąsiad roli Kłopotowskiej", "Kontrakt kupna-sprzedaży"),
    w(124, 1701, "współsprzedawca roli na Podlesiu z matką Jadwigą", "Kontrakt kupna-sprzedaży"),
    w(125, 1701, "dokończenie sprzedaży roli Augustynowi Kłopotowi za 57 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Jan", "Majowski", "Majowski, Sławetny Pan Jan Majowski Wójt Kraśnicki", "Kraśnik", "wójt kraśnicki", [
    w(118, 1701, "wzmiankowany jako wierzyciel 15 zł na roli Kłopotowskiej", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Jan", "Młynarczyk", "Młynarczyk, Uczciwy Jan Młynarczyk?", "Kraśnik", "mieszczanin (mąż Anny Kłopotowej)", [
    w(119, 1701, "nabywca części roli Kłopotowskiej z żoną Anną za 33 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Anna", "Kłopotowa", "Kłopotowa, Anna Kłopotowa siostra", "Kraśnik", "siostra Macieja Kłopota", [
    w(119, 1701, "współnabywczyni części roli Kłopotowskiej za 33 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Wojciech", "Machowicz", "Machowicz, Honestus Albertus Machowicz?", "Kraśnik", "świadek", [
    w(119, 1701, "świadek kłótni w kościele między S. Dudkiem a J. Rycerskim", "Inkwizycja"),
])
merge_or_add("Marcin", "Chudek", "Chudek, Marcin Chudek", "Kraśnik / Rzeczyca", "mieszczanin / przedmieszczanin", [
    w(120, 1701, "zobowiązany do zapłaty 3 zł", "Dekret"),
    w(121, 1701, "pozwany przez Żyda Borucha o 15 zł za spust wódki", "Dekret"),
])
merge_or_add("Jan", "Smółka", "Smółka, Uczciwy Jan Smółka", "Kraśnik", "mieszczanin kraśnicki", [
    w(120, 1701, "aktor przeciw Tomaszowi Nowaczkowi o dług za 7 korcy pszenicy", "Dekret"),
])
merge_or_add("Tomasz", "Nowaczek", "Nowaczek, Tomasz Nowaczek", "Kraśnik", "mieszczanin", [
    w(120, 1701, "skazany na spłatę długu za pszenicę Janowi Smółce", "Dekret"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Uczciwy Jan Grymuza Mieszczanin Kraśnicki, Jan Grymuza", "Kraśnik", "mieszczanin kraśnicki", [
    w(120, 1701, "rozpoczynający protestację przeciw Żydowi", "Protestacja"),
    w(121, 1701, "protestujący i manifestujący przeciw Żydowi o wódkę", "Protestacja"),
])
merge_or_add("Kazimierz", "Kopciński", "Kopciński, Kazimierz Kopciński?", "Kraśnik", "opiekun wdowy", [
    w(121, 1701, "asystujący wdowie w sporze z Pawłem Rymarczykiem", "Dekret"),
])
merge_or_add("Paweł", "Rymarczyk", "Rymarczyk, Paweł Rymarczyk Przedmieszczanin Kraśnicki, Uczciwy Paweł Rymarczyk Mieszczanin Kraśnicki, Paweł Rymarczyk", "Kraśnik / Zarzyce", "mieszczanin / przedmieszczanin kraśnicki", [
    w(121, 1701, "strona w sporze o grunt Widorowski", "Dekret"),
    w(123, 1701, "dzierżawca roli Maryny Starobratowej na Zarzeczu", "Kontrakt dzierżawy"),
    w(124, 1701, "dokończenie kontraktu dzierżawy do 1702 r.", "Kontrakt dzierżawy"),
])
merge_or_add("Boruch", "Żyd", "Żyd, Starozakonny Żyd Boruch", "Kraśnik", "obywatel żydowski", [
    w(121, 1701, "aktor przeciw Marcinowi Chudkowi o 15 zł za spust wódki", "Dekret"),
])
merge_or_add("Jan", "Nowak", "Nowak, Honestus Joannes Nowak?", "Kraśnik", "mieszczanin", [
    w(122, 1701, "protestujący przeciw rajcy Adamowi Połokowiczowi", "Protestacja"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, Adamus Połokowicz Consul Crasnicensis", "Kraśnik", "rajca kraśnicki", [
    w(122, 1701, "pozwany w protestacji Jana Nowaka", "Protestacja"),
])
merge_or_add("Pinchas", "Markowicz", "Markowicz, Starozakonny Pinchas Markowicz", "Kraśnik", "obywatel żydowski", [
    w(122, 1701, "aktor przeciw Józefowi Macale o dług za miód i wódkę", "Dekret"),
])
merge_or_add("Józef", "Macała", "Macała, Józef Macała Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(122, 1701, "pozwany przez Pinchasa Markowicza o dług za miód i wódkę", "Dekret"),
])
merge_or_add("Pinchas", "Dawidowicz", "Dawidowicz, Starozakonny Pinchas Dawidowicz Arendarz Kraśnicki", "Kraśnik", "arendarz kraśnicki", [
    w(122, 1701, "składający przysięgę na Rodał w bożnicy kraśnickiej (17 VI 1701)", "Przysięga w bożnicy"),
])
merge_or_add("Jacek", "Macała", "Macała, Jacek Macała Rzeźnik Mieszczanin Kraśnicki", "Kraśnik", "rzeźnik i mieszczanin kraśnicki", [
    w(122, 1701, "strona żądająca przysięgi od arendarza P. Dawidowicza", "Przysięga w bożnicy"),
])
merge_or_add("Wawrzyniec", "Kochanowski", "Kochanowski, Wawrzyniec Kochanowski Obywatel Kraśnicki", "Kraśnik", "obywatel kraśnicki", [
    w(122, 1701, "świadek przysięgi P. Dawidowicza w bożnicy", "Przysięga w bożnicy"),
])
merge_or_add("Maciej", "Mogiłak", "Mogiłak, Maciej Mogiłak sługa", "Kraśnik", "sługa urzędowy / woźny", [
    w(122, 1701, "woźny obecny przy przysiędze P. Dawidowicza w bożnicy", "Przysięga w bożnicy"),
])
merge_or_add("Hersz", "Lewkowic", "Lewkowic, Niewierny Hersz Lewkowic Szkolnik Synagogi Kraśnickiej", "Kraśnik", "szkolnik synagogi kraśnickiej", [
    w(122, 1701, "szkolnik obecny przy przysiędze na Rodał w bożnicy", "Przysięga w bożnicy"),
])
merge_or_add("Maryna", "Starobratowa", "Starobratowa, Maryna Starobratowa wdowa", "Przedmieście Zarzyce", "wdowa / przedmieszczka", [
    w(123, 1701, "wydzierżawiająca rolę na Zarzeczu Pawłowi Rymarczykowi", "Kontrakt dzierżawy"),
    w(124, 1701, "dokończenie kontraktu dzierżawy do 1702 r.", "Kontrakt dzierżawy"),
])
merge_or_add("Wojciech", "Babiarz", "Babiarz, Wojciech Babiarz? Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(123, 1701, "aktor przeciw Szymonowi Kurakowi o siano", "Dekret"),
])
merge_or_add("Szymon", "Kurak", "Kurak, Szymon Kurak?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(123, 1701, "pozwany przez Wojciecha Babiarza o siano", "Dekret"),
])
merge_or_add("Kazimierz", "Kopryk", "Kopryk, Uczciwy Kazimierz Kopryk? Mieszczanin Kraśnicki", "Kraśnik", "mieszczanin / opiekun", [
    w(123, 1701, "brat i opiekun wdowy Maryny Starobratowej", "Kontrakt dzierżawy"),
])
merge_or_add("Jadwiga", "Mazurkowa", "Mazurkowa, Uczciwa Jadwiga Mazurkowa wdowa, Jadwiga Mazurkowa", "Przedmieście Podlesie", "wdowa po Tomaszu Mazurku", [
    w(124, 1701, "sprzedająca z synami półćwierci roli na Podlesiu", "Kontrakt kupna-sprzedaży"),
    w(125, 1701, "dokończenie sprzedaży Augustynowi Kłopotowi za 57 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Tomasz", "Mazurek", "Mazurek, Tomasz Mazurek", "Przedmieście Podlesie", "zmarły mąż Jadwigi Mazurkowej", [
    w(124, 1701, "wzmiankowany jako zmarły ojciec Pawła i Józefa Mazurków", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Marcin", "Ćwik", "Ćwik, Uczciwy Marcin Ćwik Wójt Podleski", "Przedmieście Podlesie", "wójt podleski", [
    w(124, 1701, "opiekun i przyjaciel wdowy Jadwigi Mazurkowej", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Józef", "Mazurek", "Mazurek, Józef Mazurek", "Przedmieście Podlesie", "syn Tomasza i Jadwigi Mazurków", [
    w(124, 1701, "współsprzedawca roli na Podlesiu", "Kontrakt kupna-sprzedaży"),
    w(125, 1701, "dokończenie sprzedaży Augustynowi Kłopotowi za 57 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Augustyn", "Kłopot", "Kłopot, Uczciwy Augustyn Kłopot Przedmieszczanin Kraśnicki", "Przedmieście Podlesie", "przedmieszczanin kraśnicki", [
    w(125, 1701, "nabywca półćwierci roli na Podlesiu od Mazurków za 57 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Matyasz", "Matyasz", "Matyasz, Matyasz", "Przedmieście Podlesie", "sąsiad", [
    w(125, 1701, "wzmiankowany jako dawny sąsiad roli na Podlesiu", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Anna", "Pachowiczowa", "Pachowiczowa, Uczciwa Anna Pachowiczowa? wdowa", "Kraśnik", "wdowa", [
    w(125, 1701, "powódka przeciw Wojciechowi Roszkowi o 3 zł z 1699 r.", "Dekret"),
])
merge_or_add("Wojciech", "Roszek", "Roszek, Wojciech Roszek?", "Kraśnik", "mieszczanin kraśnicki", [
    w(125, 1701, "skazany na natychmiastową spłatę 3 zł Annie Pachowiczowej", "Dekret"),
])
merge_or_add("Ewa", "Szafrankowa", "Szafrankowa, Sławetna Ewa Szafrankowa wdowa", "Kraśnik", "wdowa po Baltazarze Szafranku", [
    w(125, 1701, "strona w sprawie sądowej z 27 VI 1701 r.", "Dekret"),
])
merge_or_add("Baltazar", "Szafranek", "Szafranek, Sławetny Pan Baltazar Szafranek", "Kraśnik", "zmarły mąż Ewy Szafrankowej", [
    w(125, 1701, "wzmiankowany jako zmarły mąż powódki", "Dekret"),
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
    if int(rec["nr_skanu"]) < 101:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part5.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part5.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j27_part5.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 5: {total_tokens}/{total_tokens} (100%).")
