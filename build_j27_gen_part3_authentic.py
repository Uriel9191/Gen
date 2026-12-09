#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 (skany #51-#75) — Generator bazy genealogicznej J27:
tworzy gen_data_j27_part3.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie gen_data_j27_part2.json i main_data_j27_part3.json.
"""

import csv
import json
import re

with open("gen_data_j27_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j27_part3.json", "r", encoding="utf-8") as f:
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


# #51–#75
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Sławetny Pan Wojciech Grzymałowski Burmistrz Kraśnicki, Nobilis et Honoratus Albertus Grzymałowski Consul, Famatus Albertus Grzymałowski", "Kraśnik", "burmistrz / rajca kraśnicki", [
    w(51, 1701, "burmistrz z żoną Teresą w dekrecie rozrachunkowym", "Dekret"),
    w(55, 1701, "rajca składający relację z Przedmieścia Góry oraz pozwany przez Herszka", "Relacja"),
    w(56, 1701, "protestujący przeciw Żydowi Herszkowi oraz wpisujący zabezpieczenie dla K. Nowackiej", "Oblata"),
])
merge_or_add("Teresa", "Grzymałowska", "Grzymałowska, Teresa Grzymałowska", "Kraśnik", "żona Wojciecha Grzymałowskiego", [
    w(51, 1701, "żona burmistrza W. Grzymałowskiego w dekrecie rozrachunkowym", "Dekret"),
    w(56, 1701, "współwystawiająca zabezpieczenie dla Katarzyny Nowackiej", "Oblata"),
])
merge_or_add("Jan", "Szlachetka", "Szlachetka, Jan Szlachetka", "Kraśnik", "mieszczanin / wójt?", [
    w(51, 1701, "wzmiankowany w rozliczeniach rodzinnych Grzymałowskich", "Dekret"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, Sławetny Pan Jan Barankowicz Podwójci Kraśnicki, Sławetny Jan Barankowicz, Joannes Barankowicz, Famatus Joannes Barankowicz Viceadvocatus, Sławetnego Pana Jana Barankowicza, Famatus Joannes Barankowicz, Sławetny Pan Jan Barankowicz", "Kraśnik", "podwójci kraśnicki", [
    w(51, 1701, "podwójci obecny przy dekrecie rozrachunkowym", "Dekret"),
    w(55, 1701, "pozwany przez Wojciecha Dalmatyka o córkę Agnieszkę i protestujący", "Protestacja"),
    w(58, 1701, "wzmiankowany w sprawie A. Pawlika", "Protestacja"),
    w(60, 1701, "podwójci w sądzie potrzebnym przy testamencie Z. Cnociny", "Testament"),
    w(69, 1701, "protestujący w imieniu żony Agnieszki przeciw W. Dalmatykowi", "Protestacja"),
    w(72, 1701, "uzyskujący kontumację na Wojciechu Dalmatyku", "Dekret"),
])
merge_or_add("Herszek", "Żyd", "Żyd, Niewierny Żyd Herszko Obywatel Kraśnicki, Niewierny Żyd Herszko, Infidelis Herszko Judaeus, Infideles Judaei Herszko et Moszko", "Kraśnik", "obywatel żydowski", [
    w(51, 1701, "strona w rozliczeniu sumy 496 zł", "Dekret"),
    w(52, 1701, "strona w rozliczeniu rejestrów z K. Nowacką", "Dekret"),
    w(55, 1701, "protestujący przeciw W. Grzymałowskiemu", "Protestacja"),
    w(56, 1701, "strona w relacji bedela i protestacji Grzymałowskiego", "Protestacja"),
])
merge_or_add("Katarzyna", "Nowacka", "Nowacka, Sławetna Pani Katarzyna Nowacka, Katarzyna Nowacka Obywatelka Kraśnicka", "Kraśnik", "wdowa po Wojciechu Nowackim lentwójcie", [
    w(51, 1701, "strona w dekrecie rozrachunkowym (150 zł, 80 zł)", "Dekret"),
    w(52, 1701, "rozliczająca się z Żydem Herszkiem z rejestrów", "Dekret"),
    w(56, 1701, "odbiorczyni zabezpieczenia od W. i T. Grzymałowskich", "Oblata"),
    w(57, 1701, "kwitująca zakończenie rozliczenia (155 zł, 80 zł)", "Kwitacja"),
])
merge_or_add("Wojciech", "Nowacki", "Nowacki, Sławetny Wojciech Nowacki Lentwójt, Sławetny Pan Wojciech Nowacki Lentwójt Kraśnicki", "Kraśnik", "lentwójt kraśnicki", [
    w(51, 1701, "wzmiankowany jako lentwójt przy Katarzynie Nowackiej", "Dekret"),
    w(57, 1701, "wzmiankowany jako mąż Katarzyny Nowackiej", "Kwitacja"),
])
merge_or_add("Wawrzyniec", "Jagiełka", "Jagiełka, Wawrzyniec Jagiełka, Honestus Laurentius Jagiełko, Uczciwy Wawrzyniec Jagiełka, Honestus Laurentius Jagiełko, Honesti Laurentii Jagiełko", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(53, 1701, "zeznający dług 158 zł wobec wdowy K. Smołowej", "Oblig"),
    w(67, 1701, "protestujący przeciw Szymonowi Stolarczykowi o Suchynia", "Protestacja"),
    w(68, 1701, "aktor przeciw ojcu Tomaszowi Jagiełce o pracę na Suchyniach", "Dekret"),
    w(70, 1701, "strona w inkwizycji przeciw ojcu Tomaszowi Jagiełce", "Inkwizycja"),
    w(71, 1701, "wzmiankowany w zeznaniu Zofii Madejczykowej", "Inkwizycja"),
    w(72, 1701, "aktor z Szymonem Stolarczykiem w dekrecie przeciw T. Jagiełce", "Dekret"),
])
merge_or_add("Tomasz", "Jagiełka", "Jagiełka, Tomasz Jagiełka, Honestus Thomas Jagiełko Pater", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(53, 1701, "współzeznający dług 158 zł wobec wdowy K. Smołowej", "Oblig"),
    w(68, 1701, "pozwany przez syna Wawrzyńca Jagiełkę", "Dekret"),
    w(70, 1701, "pozwany przez syna w inkwizycji z 8 IV 1701 r.", "Inkwizycja"),
    w(71, 1701, "wzmiankowany w zeznaniu Zofii Madejczykowej", "Inkwizycja"),
    w(72, 1701, "skazany dekretem na oddanie za beczkę synowi i S. Stolarczykowi", "Dekret"),
])
merge_or_add("Katarzyna", "Smołowa", "Smołowa, Wdowa Katarzyna Smołowa, Katarzyna Smołkówna?", "Kraśnik", "wdowa", [
    w(53, 1701, "wierzycielka obligu na 158 zł od Jagiełków", "Oblig"),
])
merge_or_add("Sąd", "Zamku Zamoyskiego", "Zamku Zamoyskiego, Sąd Zamku Zamoyskiego", "Zamość", "sąd apelacyjny ordynacki", [
    w(53, 1701, "sąd apelacyjny w dekrecie z 1701 r.", "Dekret"),
])
merge_or_add("Józef", "Wołek", "Wołek, Uczciwy Józef Wołek mieszczanin Kraśnicki, Józef Wołek", "Kraśnik", "mieszczanin kraśnicki", [
    w(54, 1701, "aktor przeciw matce Katarzynie Gnebiance o kocioł i 20 zł", "Dekret"),
    w(55, 1701, "dokończenie sprawy o szafunek", "Dekret"),
])
merge_or_add("Katarzyna", "Gnebianka", "Gnebianka, Katarzyna Gnebianka, Gnebianka matka", "Kraśnik", "mieszkanka (matka Józefa Wołka)", [
    w(54, 1701, "pozwana przez syna Józefa Wołka o kocioł miedziany i 20 zł", "Dekret"),
])
merge_or_add("Trybunał", "Zamoyski", "Zamoyski, Trybunał Zamoyski", "Zamość", "trybunał ordynacki", [
    w(54, 1701, "instancja wzmiankowana w protestacji z 10 III 1701", "Protestacja"),
])
merge_or_add("Maciej", "Biernacki", "Biernacki, Mathiae Biernacki", "Kraśnik", "mieszczanin", [
    w(55, 1701, "współaktor kontumacji", "Kontumacja"),
])
merge_or_add("Jan", "Furtak", "Furtak, Joannis Furtak, Joannes Fuit?", "Kraśnik", "mieszczanin", [
    w(55, 1701, "współaktor kontumacji z Maciejem Biernackim", "Kontumacja"),
])
merge_or_add("Wojciech", "Dalmatyk", "Dalmatyk, Uczciwy Wojciech Dalmatyk, Uczciwy Wojciech Dalmatyk Krawiec Kraśnicki, Albertus Dalmatyk", "Kraśnik", "krawiec kraśnicki", [
    w(55, 1701, "aktor przeciw Janowi Barankowiczowi o córkę Agnieszkę", "Protestacja"),
    w(69, 1701, "pozwany w protestacji J. Barankowicza o kontumację", "Protestacja"),
    w(72, 1701, "uznany za kontumaksa z instancji J. Barankowicza", "Dekret"),
])
merge_or_add("Agnieszka", "Dalmatykówna", "Dalmatykówna, Agnieszka Dalmatykówna", "Kraśnik", "córka Wojciecha Dalmatyka", [
    w(55, 1701, "przedmiot sporu między W. Dalmatykiem a J. Barankowiczem", "Protestacja"),
])
merge_or_add("Jan", "Stefanowicz", "Stefanowicz, Joannes Stefanowicz Scabinus", "Kraśnik", "ławnik kraśnicki", [
    w(55, 1701, "ławnik składający relację z Przedmieścia Góry", "Relacja"),
])
merge_or_add("Tomasz", "Ziołek", "Ziołek, Thomas Ziołek, Tomasz Ziobro? de Suburbio Góra", "Przedmieście Góra", "przedmieszczanin", [
    w(55, 1701, "wzmiankowany w relacji ławnika i rajcy z Przedmieścia Góry", "Relacja"),
])
merge_or_add("Maciej", "Magierski", "Magierski, Bedellus Mathias Magierski", "Kraśnik", "bedel miejski", [
    w(55, 1701, "bedel składający relację na Przedmieściu Góra", "Relacja"),
    w(56, 1701, "bedel składający relację w sprawie Żydów Herszka i Moszka", "Relacja"),
])
merge_or_add("Moszko", "Żyd", "Żyd, Infideles Judaei Herszko et Moszko", "Kraśnik", "obywatel żydowski", [
    w(56, 1701, "wzmiankowany w relacji bedela Macieja Magierskiego", "Relacja"),
])
merge_or_add("Andrzej", "Pawlik", "Pawlik, Uczciwy Andrzej Pawlik?, Andrzej Pawlik", "Przedmieście Góra", "przedmieszczanin", [
    w(57, 1701, "pozwany w protestacji z 24 III 1701 r.", "Protestacja"),
    w(58, 1701, "wzmiankowany w ciągu dalszym protestacji", "Protestacja"),
])
merge_or_add("Jan", "Marowski", "Marowski, Pan Jan Marowski?", "Kraśnik", "mieszczanin", [
    w(58, 1701, "wzmiankowany w wpisie na fol. 28r", "Protestacja"),
])
merge_or_add("Tomasz", "Kłodka", "Kłodka, Uczciwy Tomasz Kłodka, Słodka?, Tomasz Kłodka", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(58, 1701, "protestujący przeciw Marcinowi Pańkowi o zniesławienie", "Protestacja"),
    w(59, 1701, "pozwany w kontrmanifestacji Marcina Pańka", "Manifestacja"),
])
merge_or_add("Marcin", "Pańko", "Pańko, Uczciwy Marcin Pańko, Paszek?", "Przedmieście Kraśnickie", "przedmieszczanin", [
    w(58, 1701, "pozwany w protestacji Tomasza Kłodki", "Protestacja"),
    w(59, 1701, "składający kontrmanifestację przeciw Tomaszowi Kłodce", "Manifestacja"),
])
merge_or_add("Stanisław", "Jesiurkiewicz", "Jesiurkiewicz, Sławetny Pan Stanisław Jesiurkiewicz Burmistrz, Stanislaus Jesiurkiewicz Consul, Stanisław Jesiurkiewicz Burmistrz", "Kraśnik", "burmistrz / rajca kraśnicki / opiekun testamentowy", [
    w(59, 1701, "burmistrz wnoszący do ksiąg testament Zofii Cnociny", "Oblata testamentu"),
    w(60, 1701, "rajca obecny przy spisywaniu testamentu Zofii Cnociny (11 III 1701)", "Testament"),
    w(61, 1701, "wyznaczony opiekunem testamentowym Zofii Cnociny", "Testament"),
    w(62, 1701, "opiekun przystępujący do sprzedaży chałupy Z. Cnociny", "Kontrakt kupna-sprzedaży"),
    w(64, 1701, "opiekun spisujący inwentarz chałupy Zofii Cnociny", "Inwentarz"),
    w(65, 1701, "opiekun przy spisie inwentarza budynków (16 III 1701)", "Inwentarz"),
])
merge_or_add("Stanisław", "Solecki", "Solecki, Stanisław Solecki Radca Dawny, Stanislaus Solecki Antiquus Consul, Sławetny Pan Stanisław Solecki", "Kraśnik", "radca dawny kraśnicki / opiekun testamentowy", [
    w(59, 1701, "radca dawny wnoszący testament Zofii Cnociny", "Oblata testamentu"),
    w(60, 1701, "radca dawny obecny przy testamencie Zofii Cnociny", "Testament"),
    w(61, 1701, "wyznaczony opiekunem testamentowym Zofii Cnociny", "Testament"),
    w(62, 1701, "opiekun przy sprzedaży chałupy Zofii Cnociny", "Kontrakt kupna-sprzedaży"),
    w(64, 1701, "opiekun spisujący inwentarz chałupy Zofii Cnociny", "Inwentarz"),
    w(65, 1701, "opiekun przy spisie inwentarza budynków (16 III 1701)", "Inwentarz"),
    w(66, 1701, "rozstrzygający w sporze Tomasza Zdebika z Andrzejem Pankiem", "Protestacja"),
])
merge_or_add("Zofia", "Cnocina", "Cnocina, Uczciwa Zofia Cnocina, Uczciwa Zofia z domu Wolakowa, Zofia Cnocina", "Kraśnik", "mieszczka kraśnicka (wdowa po M. Skrzypku i W. Cnocie)", [
    w(59, 1701, "testatorka, której testament wnoszą opiekunowie", "Oblata testamentu"),
    w(60, 1701, "sporządzająca testament z 11 III 1701 r.", "Testament"),
    w(62, 1701, "zakończenie testamentu i wykaz odzieży", "Testament"),
    w(63, 1701, "sprzedaż chałupy po zmarłej dla Grzegorza Wilka", "Kontrakt kupna-sprzedaży"),
    w(64, 1701, "inwentarz ruchomości po zmarłej", "Inwentarz"),
])
merge_or_add("Maciej", "Skrzypek", "Skrzypek, Maciej Skrzypek", "Kraśnik", "pierwszy mąż Zofii Cnociny", [
    w(59, 1701, "wzmiankowany jako pierwszy mąż Zofii Cnociny", "Oblata testamentu"),
    w(61, 1701, "ojciec Augustyna Skrzypka w testamencie Zofii Cnociny", "Testament"),
    w(62, 1701, "wzmiankowany przy sprzedaży chałupy", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Wojciech", "Cnota", "Cnota, Wojciech Cnota mieszczanin y kuśnierz Kraśnicki, Wojciech Cnota", "Kraśnik", "mieszczanin i kuśnierz kraśnicki (drugi mąż Zofii)", [
    w(59, 1701, "wzmiankowany jako zmarły mąż Zofii Cnociny", "Oblata testamentu"),
    w(60, 1701, "wzmiankowany w testamencie Zofii z Wolaków", "Testament"),
    w(62, 1701, "wzmiankowany przy sprzedaży chałupy", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Adam Michał", "Chmielowicz", "Chmielowicz, Adamus Michael Chmielowicz Notarius Juratus, Adam Michał Chmielowicz Pisarz Miejski Przysięgły", "Kraśnik", "pisarz miejski przysięgły", [
    w(60, 1701, "pisarz przy testamencie Zofii Cnociny (11 III 1701)", "Testament"),
    w(65, 1701, "pisarz przy spisie inwentarza budynków (16 III 1701)", "Inwentarz"),
])
merge_or_add("Jan", "Majewski", "Majewski, Spectabilis ac Famosus Joannes Majewski Advocatus Crasnicensis", "Kraśnik", "wójt kraśnicki", [
    w(60, 1701, "wójt kraśnicki delegujący sąd potrzebny do testamentu Z. Cnociny", "Testament"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Honestus Martinus Rymarczyk", "Kraśnik", "mieszczanin i przedmieszczanin kraśnicki", [
    w(60, 1701, "świadek przy testamencie Zofii Cnociny", "Testament"),
])
merge_or_add("Jan", "Szypka", "Szypka, Uczciwy Jan Szypka, Jan Szypka", "Kraśnik", "mieszczanin kraśnicki", [
    w(60, 1701, "posiadacz sumy 80 zł z testamentu Zofii Cnociny", "Testament"),
    w(61, 1701, "dłużnik 20 zł 15 gr za sad Zofii Cnociny", "Testament"),
])
merge_or_add("Augustyn", "Skrzypek", "Skrzypek, Augustyn Skrzypek", "Kraśnik", "syn Zofii Cnociny i Macieja Skrzypka", [
    w(61, 1701, "spadkobierca chałupy i ćwierci roli na Podlesiu (w wojsku)", "Testament"),
    w(63, 1701, "zastrzeżenie praw na wypadek powrotu w ciągu 3 lat", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Anna", "Nieboskówna", "Nieboskówna, Anna Nieboskówna?", "Kraśnik", "mieszkanka", [
    w(61, 1701, "wzmiankowana jako wierzycielka w testamencie Zofii Cnociny", "Testament"),
])
merge_or_add("Marina", "Dzierlatczyna", "Dzierlatczyna, Marina Dzierlatczyna?", "Kraśnik", "siostra Zofii Cnociny", [
    w(61, 1701, "przechowująca ruchomości siostry Zofii Cnociny", "Testament"),
])
merge_or_add("Jan", "Szarfa", "Szarfa, Uczciwy Jan Szarfa?", "Kraśnik", "mieszczanin i opiekun testamentowy", [
    w(62, 1701, "współopiekun testamentu Zofii Cnociny", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Grzegorz", "Wilk", "Wilk, Uczciwy Grzegorz Wilk mieszczanin Kraśnicki", "Kraśnik", "mieszczanin kraśnicki", [
    w(63, 1701, "nabywca chałupy z ogrodem po Zofii Cnocinie za 180 zł", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Zofia", "Wilkowa", "Wilkowa, Zofia Wilkowa", "Kraśnik", "żona Grzegorza Wilka", [
    w(63, 1701, "współnabywczyni chałupy po Zofii Cnocinie", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Stefan", "Cieszkowic", "Cieszkowic, Stefan Cieszkowic Ławnik Przysięgły", "Kraśnik", "ławnik przysięgły", [
    w(65, 1701, "ławnik przy spisie inwentarza budynków Z. Cnociny (16 III 1701)", "Inwentarz"),
])
merge_or_add("Marcin", "Chudek", "Chudek, Marcin Chudek?", "Kraśnik", "sąsiad", [
    w(65, 1701, "sąsiad obecny przy spisie inwentarza budynków Z. Cnociny", "Inwentarz"),
])
merge_or_add("Józef", "Macała", "Macała, Józef Macała", "Kraśnik", "sąsiad", [
    w(65, 1701, "sąsiad obecny przy spisie inwentarza budynków Z. Cnociny", "Inwentarz"),
])
merge_or_add("Kazimierz", "Ostrowski", "Ostrowski, Uczciwy Kazimierz Ostrowski? tkacz Kraśnicki", "Kraśnik", "mieszczanin i tkacz kraśnicki", [
    w(65, 1701, "świadek w sprawie Jana Pielaszkowicza i Anny", "Świadectwo"),
])
merge_or_add("Jan", "Pielaszkowicz", "Pielaszkowicz, Uczciwy Jan Pielaszkowicz, Jan Pielaszkowicz", "Kraśnik", "mieszczanin", [
    w(65, 1701, "strona w przewodzie o sukcesję po żonie Annie", "Świadectwo"),
    w(71, 1701, "wzmiankowany w zeznaniu Tomasza Celeja", "Inkwizycja"),
])
merge_or_add("Anna", "Pielaszkowiczowa", "Pielaszkowiczowa, Anna z domu Kurowska?, Kubacka?", "Kraśnik", "zmarła żona Jana Pielaszkowicza", [
    w(65, 1701, "wzmiankowana w zeznaniu Kazimierza Ostrowskiego", "Świadectwo"),
])
merge_or_add("Tomasz", "Zdebik", "Zdebik, Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki, Uczciwy Tomasz Zdebik, Tomasz Zdebik", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(66, 1701, "protestujący przeciw Andrzejowi Pankowi o kontrakt", "Protestacja"),
    w(67, 1701, "nabywca roli na Przedmieściu Góra za 150 zł", "Kontrakt kupna-sprzedaży"),
    w(68, 1701, "dokończenie kontraktu kupna roli", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Maryna", "Zdebikowa", "Zdebikowa, Maryna Zdebikowa", "Przedmieście Kraśnickie", "żona Tomasza Zdebika", [
    w(67, 1701, "współnabywczyni roli na Przedmieściu Góra", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Andrzej", "Panek", "Panek, Uczciwy Andrzej Panek, Honestus Andreas Panek, Uczciwy Andrzej Panek", "Przedmieście Góra", "przedmieszczanin kraśnicki", [
    w(66, 1701, "pozwany przez Tomasza Zdebika", "Protestacja"),
    w(67, 1701, "sprzedawca roli na Przedmieściu Góra za 150 zł", "Kontrakt kupna-sprzedaży"),
    w(69, 1701, "aktor przeciw wdowie Guckiej o ogród na Kupiskach", "Dylacja"),
])
merge_or_add("Zofia", "Pankowa", "Pankowa, Zofia Pankowa z Wójcików", "Przedmieście Góra", "żona Andrzeja Panka", [
    w(67, 1701, "współsprzedawczyni roli po Wójcikach", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Marcin", "Panek", "Panek, Marcin Panek", "Przedmieście Góra", "syn Andrzeja Panka", [
    w(67, 1701, "współsprzedawca roli z rodzicami", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Szymon", "Wójcik", "Wójcik, Szymon Wójcik", "Przedmieście Góra", "przedmieszczanin", [
    w(67, 1701, "wzmiankowany jako przodek Zofii Pankowej", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Wojciech", "Szlachetka", "Szlachetka, Uczciwy Wojciech Szlachetka", "Przedmieście Góra", "przedmieszczanin", [
    w(67, 1701, "sąsiad roli sprzedanej przez Panków", "Kontrakt kupna-sprzedaży"),
])
merge_or_add("Maciej", "Mozołek", "Mozołek, Opatrzny Maciej Mozołek? famulus", "Kraśnik", "sługa urzędowy / woźny", [
    w(66, 1701, "zeznający położenie aresztu na dobra Kurdupów (1 IV 1701)", "Relacja"),
])
merge_or_add("Agnieszka", "Kurdupowa", "Kurdupowa, Uczciwa Agnieszka Kurdupowa wdowa, Honesta Agnes Kurdupowa Vidua, Wdowa Agnieszka Kurdupowa", "Przedmieście Kraśnickie", "wdowa po Janie Kurdupie", [
    w(66, 1701, "strona objęta aresztem urzędowym", "Relacja"),
    w(71, 1701, "powódka w inkwizycji przeciw pasierbowi Wojciechowi Kurdupowi", "Inkwizycja"),
    w(72, 1701, "uzyskująca dożywotnie mieszkanie w chałupie na mocy dekretu", "Dekret"),
])
merge_or_add("Zofia", "Kurdupowa", "Kurdupowa, Uczciwa Zofia Kurdupowa wdowa", "Przedmieście Zarzecze", "wdowa po Wojciechu Kurdupie", [
    w(69, 1701, "wdowa w sporze z pasierbem Wojciechem Kurdupem o rolę na Zarzeczu", "Dylacja"),
])
merge_or_add("Wojciech", "Kurdup", "Kurdup, Uczciwy Wojciech Kurdup, Uczciwy Wojciech Kurdup pasierb, Albertus Kurdup Pasierb, Wojciech Kurdup", "Przedmieście Góra / Zarzecze", "przedmieszczanin kraśnicki", [
    w(66, 1701, "strona objęta aresztem urzędowym", "Relacja"),
    w(67, 1701, "sąsiad roli sprzedanej przez Panków", "Kontrakt kupna-sprzedaży"),
    w(68, 1701, "posiadacz prawa przyrodzonego do gruntu", "Kontrakt kupna-sprzedaży"),
    w(69, 1701, "pozwany przez macochę o rolę na Zarzeczu", "Dylacja"),
    w(71, 1701, "strona w zeznaniu Tomasza Celeja", "Inkwizycja"),
    w(72, 1701, "zobowiązany dekretem do zapewnienia dożywocia macosze", "Dekret"),
])
merge_or_add("Jan", "Kurdup", "Kurdup, Joannes Kurdup", "Przedmieście Kraśnickie", "przedmieszczanin (zmarły mąż Agnieszki)", [
    w(71, 1701, "wzmiankowany jako zmarły testator w zeznaniu K. Szczęsnego", "Inkwizycja"),
])
merge_or_add("Szymon", "Stolarczyk", "Stolarczyk, Honestus Simon Stolarczyk, Szymon Stolarczyk", "Kraśnik", "teść Wawrzyńca Jagiełki", [
    w(67, 1701, "pozwany w protestacji Wawrzyńca Jagiełki", "Protestacja"),
    w(70, 1701, "wzmiankowany w zeznaniu Jana Nowaczka (ojciec żony Jagiełki)", "Inkwizycja"),
    w(72, 1701, "współaktor z W. Jagiełkiem w dekrecie przeciw Tomaszowi Jagiełce", "Dekret"),
])
merge_or_add("Tomasz", "Kowalski", "Kowalski, Uczciwy Tomasz Kowalski?", "Kraśnik", "mieszczanin", [
    w(68, 1701, "strona w sporze procesowym z 6 IV 1701 r.", "Dekret"),
])
merge_or_add("Tomasz", "Nowaczek", "Nowaczek, Tomasz Nowaczek?", "Kraśnik", "mieszczanin", [
    w(68, 1701, "strona w sporze procesowym z 6 IV 1701 r.", "Dekret"),
])
merge_or_add("Gucka", "Wdowa", "Wdowa, Uczciwa Gucka wdowa", "Przedmieście Kraśnickie", "wdowa", [
    w(69, 1701, "pozwana przez Andrzeja Panka o ogród na Kupiskach", "Dylacja"),
])
merge_or_add("Agnieszka", "Barankowiczowa", "Barankowiczowa, Agnieszka Barankowiczowa", "Kraśnik", "żona podwójciego Jana Barankowicza", [
    w(69, 1701, "strona reprezentowana przez męża w protestacji przeciw Dalmatykowi", "Protestacja"),
])
merge_or_add("Stanisław", "Grzymała", "Grzymała, Sławetny Pan Stanisław Grzymała Radca Dawny Kraśnicki", "Kraśnik", "radca dawny kraśnicki", [
    w(70, 1701, "współporęczyciel za Jacka Abramowicza na 76 zł", "Poręczenie"),
])
merge_or_add("Maciej", "Gorzowski", "Gorzowski, Maciej Gorzowski?", "Kraśnik", "mieszczanin kraśnicki", [
    w(70, 1701, "współporęczyciel za Jacka Abramowicza na 76 zł", "Poręczenie"),
])
merge_or_add("Stanisław", "Luterak", "Luterak, Stanisław Luterak", "Kraśnik", "mieszczanin kraśnicki", [
    w(70, 1701, "współporęczyciel za Jacka Abramowicza na 76 zł", "Poręczenie"),
])
merge_or_add("Jacek", "Abramowicz", "Abramowicz, Jacek Abramowicz Obywatel Kraśnicki", "Kraśnik", "obywatel kraśnicki", [
    w(70, 1701, "dłużnik objęty rękojmią na sumę 76 zł", "Poręczenie"),
])
merge_or_add("Walenty", "Janeczek", "Janeczek, Honestus Walenty Janeczek? Suburbanus Crasnicensis", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(70, 1701, "1. świadek w sprawie Wawrzyńca i Tomasza Jagiełków", "Inkwizycja"),
])
merge_or_add("Jan", "Nowaczek", "Nowaczek, Honestus Joannes Nowaczek?", "Kraśnik", "mieszczanin", [
    w(70, 1701, "2. świadek w sprawie Jagiełków i S. Stolarczyka", "Inkwizycja"),
])
merge_or_add("Zofia", "Madejczykowa", "Madejczykowa, Honesta Sophia Madejczykowa", "Przedmieście Kraśnickie", "żona Szymona Madejczyka", [
    w(71, 1701, "3. świadek w sprawie Jagiełków", "Inkwizycja"),
])
merge_or_add("Szymon", "Madejczyk", "Madejczyk, Simon Madejczyk, Szymon Madejczyk", "Przedmieście Kraśnickie", "przedmieszczanin (syn Pawła Madeja)", [
    w(71, 1701, "mąż świadka Zofii Madejczykowej", "Inkwizycja"),
    w(73, 1701, "syn otrzymujący posag matki Zofii (30 zł, para wołów)", "Ordynacja majątkowa"),
    w(74, 1701, "odbiorca gruntów na Suchyniach i krowy od ojca", "Ordynacja majątkowa"),
])
merge_or_add("Krzysztof", "Szczęsny", "Szczęsny, Christophorus Szczęsny?", "Kraśnik", "świadek", [
    w(71, 1701, "1. świadek w sprawie Agnieszki Kurdupowej (obecny przy testamencie)", "Inkwizycja"),
])
merge_or_add("Tomasz", "Celej", "Celej, Thomas Celej, Tomasz Celej", "Kraśnik", "świadek", [
    w(71, 1701, "2. świadek w sprawie Wojciecha Kurdupa i Agnieszki Kurdupowej", "Inkwizycja"),
    w(72, 1701, "dokończenie zeznania", "Dekret"),
])
merge_or_add("Wojciech", "Biegaj", "Biegaj, Wojciech Biegaj?", "Kraśnik", "mieszczanin", [
    w(71, 1701, "wzmiankowany w zeznaniu Tomasza Celeja", "Inkwizycja"),
])
merge_or_add("Hychiel", "Dawidowicz", "Dawidowicz, Niewierny Hychiel Dawidowicz Żyd", "Kraśnik", "obywatel żydowski", [
    w(72, 1701, "aktor przeciw Kazimierzowi Maziarzykowi o 3 zł", "Dekret"),
])
merge_or_add("Kazimierz", "Maziarzyk", "Maziarzyk, Kazimierz Maziarzyk", "Kraśnik", "mieszczanin", [
    w(72, 1701, "pozwany przez Hychla Dawidowicza o oddanie 3 zł", "Dekret"),
])
merge_or_add("Paweł", "Madej", "Madej, Uczciwy Paweł Madej Przedmieszczanin Kraśnicki, Paweł Madej", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(73, 1701, "czyniący ordynację majątkową z 11 IV 1701 r.", "Ordynacja majątkowa"),
    w(74, 1701, "zakończenie zapisu na rzecz syna Szymona Madejczyka", "Ordynacja majątkowa"),
])
merge_or_add("Zofia", "Madejowa", "Madejowa, Zofia Madejowa", "Przedmieście Kraśnickie", "pierwsza żona Pawła Madeja", [
    w(73, 1701, "wzmiankowana jako matka Szymona Madejczyka", "Ordynacja majątkowa"),
])
merge_or_add("Anna", "Madejowa", "Madejowa, Anna z Kotarskich?", "Przedmieście Kraśnickie", "druga żona Pawła Madeja", [
    w(73, 1701, "wzmiankowana w ordynacji majątkowej Pawła Madeja", "Ordynacja majątkowa"),
])
merge_or_add("Jan", "Madej", "Madej, Jan Madej?", "Przedmieście Kraśnickie", "syn / pasierb w ordynacji P. Madeja", [
    w(73, 1701, "wzmiankowany jako zmarły w ordynacji Pawła Madeja", "Ordynacja majątkowa"),
])
merge_or_add("Błażej", "Stachowicz", "Stachowicz, Uczciwy Błażej Stachowicz Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(74, 1701, "zastawiający niwkę roli na 3 lata za 80 zł B. Piękciowi", "Zastaw"),
])
merge_or_add("Katarzyna", "Stachowiczowa", "Stachowiczowa, Katarzyna Stachowiczowa", "Przedmieście Kraśnickie", "żona Błażeja Stachowicza", [
    w(74, 1701, "współzastawiająca niwkę roli", "Zastaw"),
])
merge_or_add("Katarzyna", "Wójtówna", "Wójtówna, Katarzyna Wójtówna?", "Przedmieście Kraśnickie", "sąsiadka gruntu", [
    w(74, 1701, "wzmiankowana jako dawna sąsiadka niwki Stachowiczów", "Zastaw"),
])
merge_or_add("Bartłomiej", "Piękieć", "Piękieć, Uczciwy Bartłomiej Piękieć, Piękoś?, Bartłomiej Piękieć / Piękoś", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(74, 1701, "biorący w zastaw niwkę roli od Stachowiczów za 80 zł", "Zastaw"),
    w(75, 1701, "dokończenie zapisu zastawnego", "Zastaw"),
])
merge_or_add("Agnieszka", "Piękciowa", "Piękciowa, Agnieszka Piękciowa", "Przedmieście Kraśnickie", "żona Bartłomieja Piękcia", [
    w(74, 1701, "współbiorąca w zastaw niwkę roli", "Zastaw"),
    w(75, 1701, "dokończenie zapisu zastawnego", "Zastaw"),
])
merge_or_add("Krystyna", "Furklina", "Furklina, Uczciwa Krystyna Furklina wdowa", "Przedmieście Kraśnickie", "wdowa (teściowa Tomasza Kępki)", [
    w(75, 1701, "protestująca z córką przeciw zięciowi Tomaszowi Kępce o pobicie", "Protestacja i obdukcja"),
])
merge_or_add("Katarzyna", "Furklina", "Furklina, Katarzyna Furklina", "Przedmieście Kraśnickie", "żona Tomasza Kępki", [
    w(75, 1701, "pobita przez męża Tomasza Kępkę (z obdukcją ran)", "Protestacja i obdukcja"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Uczciwy Tomasz Kępka Przedmieszczanin Kraśnicki", "Przedmieście Kraśnickie", "przedmieszczanin kraśnicki", [
    w(75, 1701, "pozwany w protestacji żony Katarzyny i teściowej Krystyny Furkliny", "Protestacja i obdukcja"),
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
    if int(rec["nr_skanu"]) < 51:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part3.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part3.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j27_part3.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 3: {total_tokens}/{total_tokens} (100%).")
