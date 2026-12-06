#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 14 (skany #326-#350) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part14.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part13.json i main_data_j26_part14.json.
"""

import csv
import json
import re

with open("gen_data_j26_part13.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part14.json", "r", encoding="utf-8") as f:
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
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        min_rok = years[0] if years else 1724
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": skany_roboczo,
            "skany_list": skany_list,
            "zakres_lat": zakres_lat,
            "min_rok": min_rok,
            "liczba_wystapien": len(wystapienia_nowe),
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(rec)
        by_key[key] = rec
        by_name_loose[(imie.lower(), nazwisko.lower())] = rec


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# --- PROFILE ISTNIEJĄCE ORAZ NOWE W PARTII 14 (SKANY #326-#350) ---

merge_or_add("Józef", "Jakubowicz", "Józef Jakubowicz, Kapłowicz", "Kraśnik / Opole", "Niewierny mieszkaniec kwitujący synagogę kraśnicką za konia (1724)", [
    w(326, "1724", "Jozef Jakubowicz alias Kapłowicz", "Kwitujący", "Kwitacja synagogi kraśnickiej za białego konia z 1723 r. z podpisem hebrajskim"),
])

merge_or_add("Tomasz", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w polu (1724)", [
    w(326, "1724", "Tomasz Zdyb", "Poszkodowany", "Wizja szkód w grochu, owsie i tatarce (50 snopów)"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński, Wilczynski", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(326, "1724", "Adam Wilczyński", "Burmistrz / poszkodowany", "Wizja szkód Zdyba oraz własnej pszenicy (40 snopów)"),
    w(327, "1724", "Adam Wilczynski", "Komisarz / urzędnik", "Wizja szkód Bartosza Rymarczyka"),
    w(337, "1724", "Adam Wilczynski", "Burmistrz", "Wzmiankowany w protestacji Wojciecha Tokarza przeciw Mikołajowi Okoniowi"),
    w(342, "1724", "Adam Wilczyński", "Burmistrz (rezydent)", "Pod jego rezydencją przeprowadzono obdukcję córki burmistrza Jakubowskiego"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(326, "1724", "Woyciech Tokarz", "Ławnik", "Wizja szkód polnych Tomasza Zdyba i Adama Wilczyńskiego"),
    w(327, "1724", "Woyciech Tokarz", "Ławnik", "Wizja szkód owsa Bartosza Rymarczyka"),
    w(331, "1724", "Woyciech Tokarz", "Ławnik", "Wizja szkód Kazimierza Łabęckiego w owsie i tatarce"),
    w(337, "1724", "Woyciech Tokarz", "Protestant / ławnik", "Protestacja przeciw Mikołajowi Okoniowi o znieważenie deputowanych"),
    w(348, "1724", "Woyciech Tokarz", "Ławnik", "Wizja rozlanego piwa w piwnicy Michała Żmindy"),
])

merge_or_add("Jakub", "Zysk", "Zysk, Zysko", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(326, "1724", "Jakub Zysko", "Ławnik", "Wizja szkód polnych Tomasza Zdyba"),
    w(327, "1724", "Jakub Zysko", "Ławnik", "Wizja szkód Bartosza Rymarczyka"),
    w(331, "1724", "Jakub Zysko", "Ławnik", "Wizja szkód Kazimierza Łabęckiego"),
    w(337, "1724", "Jakub Zysko", "Ławnik", "Wizje szkód w tatarce Wawrzyńca Rymarczyka i Andrzeja Boguty"),
    w(348, "1724", "Jakub Zysko", "Ławnik", "Wizja rozlanego piwa w piwnicy Michała Żmindy"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń, Okon", "Kraśnik", "Sławetny mieszczanin i ławnik kraśnicki (1724)", [
    w(326, "1724", "Mikołay Okoń", "Obwiniony o szkodę", "Wskazany przy szkodzie w tatarce Tomasza Zdyba"),
    w(337, "1724", "Mikołay Okoń", "Pozwany", "Protestacje Michała Grządki oraz ławnika Wojciecha Tokarza o zniewagę"),
])

merge_or_add("Stanisław", "Balasa", "Balasa, Balassa", "Kraśnik", "Mieszczanin kraśnicki obwiniony o szkodę w polu (1724)", [
    w(326, "1724", "St. Balassa", "Obwiniony o szkodę", "Wskazany wspólnie z Mikołajem Okoniem przy szkodzie w tatarce Tomasza Zdyba"),
])

merge_or_add("Jan", "Kaczorek", "Kaczorek", "Kraśnik", "Opatrzny sługa miejski kraśnicki (1724)", [
    w(326, "1724", "Jan Kaczorek", "Sługa miejski", "Zeznanie przed radą o doręczeniu pozwu trybunalskiego wójtowi Frankiewiczowi"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "Sławetny wójt kraśnicki (1724)", [
    w(326, "1724", "Kasper Frankiewicz", "Wójt / strona pozwu", "Pozew trybunalski doręczony przez sługę miejskiego"),
    w(327, "1724", "Kasper Frankiewicz", "Wójt / powód", "Dokończenie relacji o pozwie trybunalskim Józefa Jardzyka"),
    w(328, "1724", "Kasper Frankiewicz", "Instygator inkwizycji", "Inkwizycja o słowach Józefa Jardzyka w sprawie Trybunału Zamoyskiego"),
    w(339, "1724", "Kasper Frankiewicz", "Instygator inkwizycji", "Zeznanie Stanisława Relianka o odmowie wykonania dekretu przez Jardzyka"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze z wójtem i synagogą/Żydami (1724)", [
    w(327, "1724", "Jozef Jardzyk", "Strona pozwu", "Odmówił stawienia się do Trybunału Zamoyskiego ('bom ia chłop')"),
    w(328, "1724", "Jozef Jardzyk", "Wzmiankowany", "Zeznanie Marcinowej Szymkowej o wypowiedzi Jardzyka u Żyda"),
    w(336, "1724", "Jozef Jardzyk", "Obwiniony", "Wskazany w wizji zniszczeń w szynku Michała Żmindy"),
    w(337, "1724", "Jozef Jardzyk", "Pozwany / poszkodowany", "Dylacja z Antonim Słupskim oraz obdukcja własnych ran"),
    w(339, "1724", "Jozef Jardzyk", "Obwiniony", "Zeznania Katarzyny Atcorkówny oraz Stanisława Relianka"),
    w(345, "1724", "Jozef Jardzyk", "Kontumax / świadek", "Kontumacja z pozwu Lachmana Słomowicza oraz rozmowa z Marcinem Kępą"),
    w(347, "1724", "Jozef Jardzyk", "Pozwany", "Sprawa z Lachmanem Słomowiczem o wybicie okna (dylacja)"),
    w(350, "1724", "J. Jardzyk", "Kontumax / świadek", "Kontumacja za niestawiennictwo oraz zeznanie Augustyna Parowczyka"),
])

merge_or_add("Bartosz", "Rymarczyk", "Rymarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w owsie (1724)", [
    w(327, "1724", "Bartosz Rymarczyk", "Poszkodowany", "Ugoda z przedmieszczanami o 40 snopów owsa po wizji szkód"),
])

merge_or_add("J.M. Pan", "Dawid Herw", "Herw", "Kraśnik / Regiment", "Jegomość pan oficer dochodzący zniewagi komendy (1724)", [
    w(327, "1724", "Dawid Herw", "Instygator inkwizycji", "Inkwizycja przeciw Rudnickiemu o słowa przeciw komendzie regimentu"),
])

merge_or_add("Michał", "Żminda", "Żminda, Zminda", "Kraśnik", "Sławetny mieszczanin i szynkarz kraśnicki (1724)", [
    w(327, "1724", "Michał Zminda", "Świadek", "Zeznanie o piciu miodu w jego domu z Rudnickim"),
    w(336, "1724", "Michał Zminda", "Poszkodowany", "Wizja wybitych okien, rozlanej gorzałki i zrabowanych przedmiotów w jego domu"),
    w(347, "1724", "Michał Zminda", "Pozwany", "Rozliczenie kontraktu szynkowego za zł 30 z Lachmanem Słomowiczem"),
    w(348, "1724", "Michał Zminda", "Protestant", "Protestacja przeciw Lachmanowi Słomowiczowi oraz wizja piwnicy z rozlanym piwem"),
    w(349, "1724", "Michał Zminda", "Pozwany", "Reprotestacja Lachmana Słomowicza o wylanie piwa w ziemię"),
])

merge_or_add("N.", "Rudnicki", "Rudnicki", "Kraśnik / Regiment", "Żołnierz / podkomendny regimentu (1724)", [
    w(327, "1724", "Rudnicki", "Obwiniony", "Oskarżony o wypowiedzi przy miodzie o komendzie regimentu"),
    w(330, "1724", "Rudnicki", "Poszkodowany / wzmiankowany", "Wskazany przez Icka Chaimowicza jako pobity z rozkazu chorążego Gordana"),
])

merge_or_add("Walenty", "Mijkiewicz", "Mijkiewicz", "Miśkocin", "Uczciwy ze wsi Miśkocina, zeznający o podatkach (1724)", [
    w(328, "1724", "Walenty Miykiewicz", "Zeznający", "Zeznanie o wpłacie za pana Malborskiego na rzecz burmistrza Pilaszkowicza"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz, Pilaszkiewicz", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(328, "1724", "P. Pilaszkiewicz", "Burmistrz / dłużnik", "Odbiór kwoty od Mijkiewicza oraz rozliczenie żony z Maryanką"),
])

merge_or_add("Marcinowa", "Szymkowa", "Szymkowa", "Kraśnik", "Uczciwa mieszczka, świadek wójta Frankiewicza (1724)", [
    w(328, "1724", "Marcinowa Szymkowa", "Świadek", "Zeznanie o słowach Józefa Jardzyka u Żyda na temat Trybunału"),
])

merge_or_add("Jakub", "Giziński", "Giziński, Gizinski", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(328, "1724", "Pan Gizinski", "Wzmiankowany", "Wspomniany w wypowiedzi Jardzyka jako inicjator sporu"),
    w(339, "1724", "Jakub Gizinski", "Burmistrz / instygator", "Inkwizycja w sprawie słów Antoniego Sroczyńskiego na gospodzie"),
    w(345, "1724", "Jakub Gizinski", "Powód", "Sprawa z małżonką przeciw Janowi Jardzykowi o pobicie dziewczyny powodów"),
    w(346, "1724", "Jakub Gizinski", "Powód", "Wyrok zasądzający 2 grzywny, dzień więzienia i przeprosiny dla rodziny Gizińskiego"),
    w(348, "1724", "Jakub Gizinski", "Burmistrz", "Komisarz przy wizji rozlanego piwa u Michała Żmindy"),
])

merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "Niewierna wierzycielka i winiarka kraśnicka (1724)", [
    w(328, "1724", "Maryanka", "Instygatorka inkwizycji", "Inkwizycja o długu Wawrzyńcowej Pilaszkiewiczowej"),
    w(335, "1724", "Maryanka", "Powódka", "Wyrok przeciw Wawrzyńcowej Pilaszkiewiczowej na zł 12"),
    w(338, "1724", "Maryanka", "Powódka", "Wyrok przeciw Szymonowi Dutkowskiemu o dług zł 3 gr 24"),
    w(350, "1724", "Maryanka", "Wzmiankowana", "Według zeznań Augustyna Parowczyka powtarzała pogłoski o kradzieży żyta"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "Sławetny mieszczanin kraśnicki, świadek (1724)", [
    w(328, "1724", "Jan Grymuza", "Świadek", "Zeznanie o rozliczeniu Pilaszkiewiczowej z Maryanką"),
    w(334, "1724", "Jan Grymuza", "Świadek / obecny", "Obecny przed gospodą Leybusia podczas rozmowy z Marcinem Kępą"),
])

merge_or_add("Stanisław", "Stankiewicz", "Stanisław Stankiewicz", "Kraśnik", "Sławetny mieszczanin kraśnicki, jego żona wspomniana przy długu (1724)", [
    w(328, "1724", "Sław. Stankiewiczowa", "Płatniczka", "Dała 3 gr w rozliczeniu Pilaszkiewiczowej z Maryanką"),
])

merge_or_add("Stanisław", "Kozon", "Kozon", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(328, "1724", "Stanisław Kozon", "Świadek", "Potwierdzenie zeznań Jana Grymuzy w sprawie Maryanki"),
    w(340, "1724", "Stanisław Kozon", "Świadek", "Zeznanie o pobiciu Józefowej Macałowej kijem przez Chordejowską na jarmarku"),
])

merge_or_add("Kazimierz", "Łabęcki", "Łabęcki", "Kraśnik", "Sławetny mieszczanin kraśnicki (1724)", [
    w(328, "1724", "Kazimierz Łabęcki", "Powód", "Uzyskanie kontumacji na Szymonie Łabęckim Truskawce i Marcinie Cwiku"),
    w(331, "1724", "Kazimierz Łabęcki", "Poszkodowany", "Wizja szkód w owsie i tatarce"),
    w(335, "1724", "Kazimierz Łabęcki", "Powód", "Wyrok przeciw Szymonowi Truskawce i Marcinowi Cwikowi za szkody polne"),
    w(336, "1724", "Kazimierz Łabęcki", "Powód", "Dokończenie wyroku nakazującego wynagrodzenie szkód"),
])

merge_or_add("Szymon", "Łabęcki", "Szymon Łabęcki, Truskawka", "Kraśnik", "Uczciwy mieszczanin kraśnicki zwany Truskawką (1724)", [
    w(328, "1724", "Szymon Łabęcki Truskawka", "Kontumax", "Kontumacja z instancji Kazimierza Łabęckiego"),
    w(335, "1724", "Szymon Truskawka", "Pozwany", "Sprawa z Marcinem Cwikiem o szkodę w owsie i tatarce Kazimierza Łabęckiego"),
    w(336, "1724", "Szymon Truskawka", "Skazany", "Nakaz wynagrodzenia szkód polnych Kazimierzowi Łabęckiemu"),
])

merge_or_add("Marcin", "Cwik", "Cwik", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(328, "1724", "Marcin Cwik", "Kontumax", "Kontumacja z instancji Kazimierza Łabęckiego"),
    w(335, "1724", "Marcin Cwik", "Pozwany", "Współpozwany z Szymonem Truskawką o szkodę w polu Łabęckiego"),
    w(336, "1724", "Marcin Cwik", "Skazany", "Nakaz wynagrodzenia szkód polnych Kazimierzowi Łabęckiemu"),
])

merge_or_add("Wojciech", "Kawka", "Kawka", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(328, "1724", "Woyciech Kawka", "Powód", "Uzyskanie kontumacji na Jakubie Trojczaku i Andrzeju Peronku"),
    w(331, "1724", "Woyciech Kawka", "Uczestnik zajścia", "Wzmiankowany w zeznaniu Józefa Kowalskiego u Kielmana"),
    w(332, "1724", "Woyciech Kawka", "Wzmiankowany", "Przyszedł z Marcinową Grymkową do chałupy Andrzeja Peronka"),
])

merge_or_add("Jakub", "Trojczak", "Trojczak, Troyczak", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(328, "1724", "Jakub Troyczak", "Kontumax", "Kontumacja z instancji Wojciecha Kawki"),
])

merge_or_add("Andrzej", "Peronek", "Peronek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(328, "1724", "Andrzej Peronek", "Kontumax", "Kontumacja z instancji Wojciecha Kawki"),
    w(332, "1724", "Andrzej Peronek", "Świadek", "Zeznanie w sprawie Marcinowej Grymkowej o najściu z Wojciechem Kawką"),
    w(333, "1724", "Andrzej Peronek", "Wzmiankowany", "Wspomniany w zeznaniu Marcina Kępy o słupkach w chałupie"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj, Biegay, Biegayelianek", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze z Marcinem Kępą (1724)", [
    w(329, "1724", "Stanisław Biegayelianek", "Protestant", "Protestacja przeciw Marcinowi Kępie o obelgę dotyczącą kradzionej tatarki w Stróży"),
    w(334, "1724", "Stanisław Biegay", "Protestant / instygator", "Protestacja i inkwizycja przeciw Marcinowi Kępie o wyzwanie od złodzieja"),
    w(335, "1724", "Stanisław Biegay", "Powód", "Dylacja przeciw Marcinowi Kępie na świadka Szymona na Wiatrze"),
    w(336, "1724", "Stanisl. Biegay", "Powód", "Wyrok skazujący Marcina Kępę na 1 dzień więzienia i przeprosiny"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "Uczciwy wójt zarzecki i przedmiejski (1724)", [
    w(329, "1724", "Marcin Kępa", "Pozwany", "Protestacja Stanisława Biegaja o posądzenie o kradzież tatarki"),
    w(333, "1724", "Marcin Kępa", "Świadek / protestant", "Zeznanie o Andrzeju Peronku oraz protestacja przeciw Stanisławowi Reliankowi"),
    w(334, "1724", "Marcin Kępa", "Pozwany / wójt", "Protestacja Stanisława Biegaja i zeznania Ignatowicza oraz Relianka"),
    w(335, "1724", "Marcin Kępa", "Pozwany", "Dokończenie zeznań przeciw niemu i dylacja ze Stanisławem Biegajem"),
    w(336, "1724", "Marcin Kępa", "Skazany", "Wyrok: 1 dzień dobrowolnego więzienia i przeproszenie Biegaja"),
    w(337, "1724", "Marcin Kępa", "Obwiniony o szkodę", "Wskazany w wizji szkody w tatarce Wawrzyńca Rymarczyka"),
    w(342, "1724", "Marcin Kępa", "Pozwany / wójt", "Protestacja Stanisława Relianka o posądzenie o kradzież pary wołów"),
    w(343, "1724", "Marcin Kępa", "Pozwany / proszący o dylację", "Inkwizycja Relianka i prośba o dylację w sprawie zniewagi"),
    w(345, "1724", "Marcin Kępa", "Instygator inkwizycji", "Inkwizycja w sporze o kradzież tatarki i wołów grabarskich"),
    w(346, "1724", "Marcin Kępa", "Wzmiankowany", "Zeznanie Marcinowej Wardzychy o słowach Jana Barankowicza wobec Kępy"),
    w(349, "1724", "Marcin Kępa", "Pozwany / instygator", "Protestacja Relianka o złamanie dekretu oraz inkwizycja z zeznaniem Parowczyka"),
    w(350, "1724", "Marcin Kępa", "Pozwany / skazany", "Wyrok w sprawie z Wawrzyńcem Kępą (5 grzywien sądowi, 2 na mury i 3 dni więzienia)"),
])

merge_or_add("N.", "Rozwowa Mankowa", "Rozwowa Mankowa", "Kraśnik", "Uczciwa wdowa pobita kijem na rynku (1724)", [
    w(329, "1724", "Rozwowa Mankowa", "Protestantka", "Protestacja przeciw Jędrzejowi Bordziejowskiemu o pobicie na jarmarku"),
])

merge_or_add("Jędrzej", "Bordziejowski", "Bordziejowski", "Kraśnik", "Uczciwy mieszczanin oskarżony o pobicie na jarmarku (1724)", [
    w(329, "1724", "Jędrzey Bordziejowski", "Obwiniony", "Oskarżony przez Rozwową Mankową o pobicie kijem w rynku"),
])

merge_or_add("Jan", "Jędrzejczyk", "Jędrzejczyk", "Kraśnik", "Pracowity ojciec pobitej dziewczyny (1724)", [
    w(329, "1724", "Jan Jędrzejczyk", "Ojciec poszkodowanej", "Obdukcja ran dziewczyny pracowitego Jana Jędrzejczyka"),
])

merge_or_add("Jakub", "Ponarek", "Ponarek", "Kraśnik", "Uczestnik bójki w lesie pod łąką (1724)", [
    w(329, "1724", "Jakub Ponarek", "Sprawca bójki", "Bójka z włodarzem Józefem Wroną z udziałem Matyjasza Mazurka"),
])

merge_or_add("Matyjasz", "Mazurek", "Mazurek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(329, "1724", "Matyasz Mazurek", "Sprawca bójki", "Bójka z włodarzem Józefem Wroną pod łąką"),
    w(341, "1724", "Matyasz Mazurek", "Manifestant / pozwany", "Manifestacja za rękojmię syna oraz wyrok za pobicie kantora Józefa Woźnicy"),
])

merge_or_add("Józef", "Wrona", "Wrona", "Kraśnik", "Włodarz miejski / dworski pobity w lesie pod łąką (1724)", [
    w(329, "1724", "Jozef Wrona", "Poszkodowany / włodarz", "Pobity przez Matyjasza Mazurka i Jakuba Ponarka"),
])

merge_or_add("Franciszek", "Mazurek", "Franciszek Mazurek", "Kraśnik", "Świadek bójki pod łąką (1724)", [
    w(329, "1724", "Franciszek Mazurek", "Świadek", "Zeznanie pod przysięgą o biciu włodarza Józefa Wrony"),
])

merge_or_add("Małgorzata", "Młynarczykowa", "Młynarczykowa", "Kraśnik", "Świadek bójki i kopania przez Rogalskiego (1724)", [
    w(329, "1724", "Małgorzata Młynarczykowa", "Świadek", "Zeznanie o biciu i targaniu za włosy przez Rogalskiego"),
])

merge_or_add("Walenty", "Rogalski", "Rogalski", "Kraśnik", "Uczciwy młodzian oskarżony o pobicia (1724)", [
    w(329, "1724", "Rogalski", "Sprawca bójki", "Zeznanie Małgorzaty Młynarczykowej o kopaniu i targaniu za włosy"),
    w(341, "1724", "Walenty Rogalski", "Skazany", "Wyrok za pobicie śpiącego kantora Józefa Woźnicy (4 grzywny i więzienie)"),
])

merge_or_add("Herszek", "Moszkowicz", "Herszek Moszkowicz, Moskowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika, świadek w sprawie oficerów (1724)", [
    w(330, "1724", "Herszek Moskowicz", "Świadek", "Zeznanie o wezwaniu złotnika Abnosia dla chorążego Gorlińskiego"),
])

merge_or_add("J.M. Pan", "Gorliński", "Gorliński, Gorlinski", "Kraśnik / Regiment", "Jegomość pan chorąży regimentu (1724)", [
    w(330, "1724", "Gorlinski", "Oficer / zleceniodawca", "Zamawiał roboty srebrne u złotników żydowskich Abnosia i Abrama Jozefowicza"),
])

merge_or_add("Abram", "Jozefowicz", "Abram Jozefowicz", "Kraśnik", "Niewierny złotnik kraśnicki wykonujący rzędy końskie (1724)", [
    w(330, "1724", "Abram Jozefowicz", "Świadek / złotnik", "Zeznanie o wyrobieniu z własnego srebra (26 łutów) nagłówka i podogonia dla porucznika"),
])

merge_or_add("Icek", "Chaimowicz", "Icek Chaimowicz, Jcek Chaimowicz", "Kraśnik", "Niewierny świadek w sprawie chorążego Gordana i Rudnickiego (1724)", [
    w(330, "1724", "Jcek Chaimowicz", "Świadek", "Zeznanie o rozmowie na Leyzorowym rogu i pobiciu Rudnickiego"),
])

merge_or_add("J.M. Pan", "Chorąży Gordan", "Chorąży Gordan", "Kraśnik / Regiment", "Jegomość pan chorąży regimentu (1724)", [
    w(330, "1724", "Chorąży Gordan", "Oficer", "Kazał bić Rudnickiego za rozmowy o abdakowaniu"),
])

merge_or_add("N.", "Berek", "Berek", "Rzeczyca", "Niewierny arendarz rzeczycki dochodzący sochacznego (1724)", [
    w(331, "1724", "Berek", "Powód / arendarz", "Proces przeciw Janowi Chordejowskiemu o zł 22 gr 16 sochacznego"),
    w(334, "1724", "Berek", "Pozwany / kramarz", "Manifestacja Jana Chodowskiego i wdowy Minczowej o niestawiennictwo do przysięgi"),
])

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "Sławetny rzeźnik i mieszczanin kraśnicki (1724)", [
    w(331, "1724", "Jan Chordejowski", "Pozwany", "Spory o sochaczne (zł 22 gr 16) i taksę od bicia wieprzków (48 sztuk)"),
    w(343, "1724", "Jan Chordejowski", "Instygator inkwizycji", "Inkwizycja w sprawie jarmarcznej z udziałem Marcinowej Cwikowej"),
    w(344, "1724", "Jan Chordejowski", "Pozwany / apelujący", "Wyrok w sprawie pobicia Józefowej Macałowej (apelacja do burmistrzów)"),
])

merge_or_add("Józef", "Kowalski", "Kowalski", "Kraśnik", "Uczciwy świadek w sprawach miejskich (1724)", [
    w(331, "1724", "Jozef Kowalski", "Świadek", "Zeznanie o rozmowie u Kielmana z udziałem Wojciecha Kawki i oskarżeniach o Moskali"),
    w(339, "1724", "Jozef Kowalski", "Świadek", "Zeznanie o słowach Antoniego Sroczyńskiego na gospodzie przeciw Gizińskiemu"),
])

merge_or_add("N.", "Kielman", "Kielman", "Kraśnik", "Niewierny gospodarz gospody w Kraśniku (1724)", [
    w(331, "1724", "Kielman", "Gospodarz", "W jego gospodzie rozmawiano o zysku od Stankiewicza"),
])

merge_or_add("Berdys", "Łabusiowicz", "Berdys Łabusiowicz", "Kraśnik", "Niewierny poborca opłat od rzezi wieprzów (1724)", [
    w(331, "1724", "Berdys Łabusiowicz", "Powód", "Proces przeciw rzeźnikom o po 6 gr od wieprzka i dawne długi"),
    w(332, "1724", "Berdys Łabusiowicz", "Powód", "Wyrok nakazujący rzeźnikom przysięgę i zapłatę zaległości"),
])

merge_or_add("Paweł", "Gorczyca", "Gorczyca", "Kraśnik", "Uczciwy ojciec pobitego syna na błoniu (1724)", [
    w(332, "1724", "Paweł Gorczyca", "Ojciec poszkodowanego", "Obdukcja ran syna zadanych przez Bartosza Kładkowskiego"),
])

merge_or_add("Bartosz", "Kładkowski", "Kładkowski", "Kraśnik", "Uczciwy mieszczanin oskarżony o pobicie syna Gorczycy (1724)", [
    w(332, "1724", "Bartosz Kładkowski", "Obwiniony", "Wskazany w obdukcji ran syna Pawła Gorczycy na błoniu i wygonie"),
])

merge_or_add("Marcinowa", "Grymkowa", "Grymkowa", "Kraśnik", "Uczciwa mieszczka kraśnicka (1724)", [
    w(332, "1724", "Marcinowa Grymkowa", "Instygatorka inkwizycji", "Inkwizycja w sprawie zajścia z Andrzejem Peronkiem i Wojciechem Kawką"),
    w(339, "1724", "Marcinowa Grymkowa", "Ręczycielka", "Rękojmia za posądzoną dziewkę Maryankę"),
])

merge_or_add("Andrzejowa", "Peronkowa", "Peronkowa", "Kraśnik", "Uczciwa żona Andrzeja Peronka (1724)", [
    w(332, "1724", "Peronkowa", "Wzmiankowana", "Kłótnia słowna z córką Marcinowej Grymkowej"),
    w(333, "1724", "Andrzejowa Peronkowa", "Świadek", "Potwierdzenie zeznań męża (similia recognovit)"),
])

merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze o zasiew owsa (1724)", [
    w(333, "1724", "Jan Potokowicz", "Powód", "Wyrok z Janem Ćwiekiem o zwrot kosztów orania i koszenia owsa (zł 4 gr 18)"),
])

merge_or_add("Jan", "Ćwiek", "Ćwiek, Cwiek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(333, "1724", "Jan Cwiek", "Pozwany", "Sprawa z Janem Potokowiczem o wspólne zasianie owsa"),
])

merge_or_add("Niewierna", "Lachmanowa", "Lachmanowa", "Kraśnik", "Żona Lachmana, wierzycielka (1724)", [
    w(333, "1724", "Lachmanowa", "Wierzycielka", "Jej dług ma zostać spłacony po św. Franciszku z rozliczenia Potokowicza z Ćwiekiem"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(333, "1724", "Stanisław Relianek", "Obwiniony", "Protestacja Marcina Kępy o szkody w kapuście i zniewagi na polu"),
    w(334, "1724", "Stanisław Relianek", "Świadek", "Zeznanie o słowach Marcina Kępy przed gospodą Leybusia"),
    w(335, "1724", "Stanisław Relianek", "Świadek", "Dokończenie zeznania przeciw Marcinowi Kępie"),
    w(336, "1724", "Stanisław Relianek", "Obwiniony", "Wskazany jako sprawca zdemolowania szynku Michała Żmindy i pobicia Słupskiej"),
    w(337, "1724", "Stanisław Relianek", "Pozwany", "Dylacja z Antonim Słupskim"),
    w(339, "1724", "Stanisław Relianek", "Świadek", "Zeznanie o rozmowie z Józefem Jardzykiem w imieniu wójta Frankiewicza"),
    w(341, "1724", "Stanisław Relianek", "Świadek", "Zeznanie o słowach Jana Rodzonka przeciw Wojciechowej Jardzykowej"),
    w(342, "1724", "Stanisław Relianek", "Świadek / protestant", "Protestacja przeciw Marcinowi Kępie o zarzut kradzieży pary wołów w Piaskach"),
    w(343, "1724", "Stanisław Relianek", "Instygator / pozwany", "Inkwizycja w sprawie plotek o tatarce z popkowskich pól"),
    w(345, "1724", "Stanisław Relianek", "Wzmiankowany", "Oskarżany przez Rodzonka i Jardzyka o wożenie snopków i kradzież wołów"),
    w(346, "1724", "Stani. Relianek", "Świadek / wzmiankowany", "Wspomniany w zeznaniu Marcinowej Wardzychy"),
    w(349, "1724", "Stanisław Relianek", "Protestant", "Protestacja przeciw Marcinowi Kępie o złamanie dawnego dekretu"),
])

merge_or_add("Jan", "Chodowski", "Chodowski", "Kraśnik", "Sławetny mieszczanin kraśnicki (1724)", [
    w(334, "1724", "Jan Chodowski", "Manifestant", "Manifestacja z wdową Minczową przeciw kramarzowi Berkowi o niestawiennictwo"),
])

merge_or_add("N.", "Minczowa", "Minczowa", "Kraśnik", "Uczciwa wdowa manifestująca przeciw Berkowi (1724)", [
    w(334, "1724", "Wdowa Minczowa", "Manifestantka", "Współmanifestantka z Janem Chodowskim przeciw kramarzowi Berkowi"),
])

merge_or_add("Andrzej", "Ignatowicz", "Ignatowicz", "Kraśnik", "Sławetny szafarz miejski kraśnicki (1724)", [
    w(334, "1724", "Andrzej Ignatowicz", "Świadek / szafarz", "Zeznanie o spotkaniu ze Stanisławem Biegajem i rozmowie z wójtem Kępą o zł 50"),
])

merge_or_add("Laybuś", "Boruchowicz", "Laybuś Boruchowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika, ojciec właściciela gospody (1724)", [
    w(334, "1724", "Leybuś Boruchowicz", "Wzmiankowany", "Przed gospodą jego syna toczyła się rozmowa o Biegaju"),
])

merge_or_add("Andrzej", "Jankowicz", "Jankowicz", "Kraśnik", "Mieszczanin obecny przed gospodą syna Leybusia (1724)", [
    w(334, "1724", "Andrzej Jankowicz", "Obecny", "Świadek rozmowy Marcina Kępy przed gospodą"),
])

merge_or_add("N.", "Szymon", "Szymon", "Kraśnik", "Uczciwy mieszczanin mieszkający 'na Wiatrze', powołany na świadka (1724)", [
    w(335, "1724", "Szymon na Wiatrze", "Świadek", "Wskazany w dylacji Biegaja z Kępą"),
])

merge_or_add("Wawrzyńcowa", "Pilaszkiewiczowa", "Pilaszkiewiczowa", "Kraśnik", "Sławetna mieszczka kraśnicka, żona Wawrzyńca Pilaszkowicza (1724)", [
    w(335, "1724", "Wawrzyńcowa Pilaszkiewiczowa", "Pozwana", "Wyrok nakazujący spłatę zł 12 Maryance w dwóch ratach"),
])

merge_or_add("Antoni", "Słupski", "Słupski", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(336, "1724", "Słupski", "Poszkodowany", "Pobity wraz z żoną podczas najścia na szynk Michała Żmindy"),
    w(337, "1724", "Antoni Słupski", "Powód / obwiniony", "Dylacja z Jardzykiem i Reliankiem oraz oskarżenie w obdukcjach ran Jardzyka i Wójcika"),
    w(344, "1724", "Antoni Słupski", "Pozwany", "Wyrok w sprawie długu zł 29 wobec Lachmana Słomowicza (4 raty)"),
    w(345, "1724", "Antoni Słupski", "Pozwany / obecny", "Dokończenie rat dla Lachmana oraz wzmianka o ugodzie i przeprosinach"),
])

merge_or_add("Antoniowa", "Słupska", "Słupska", "Kraśnik", "Uczciwa żona Antoniego Słupskiego (1724)", [
    w(336, "1724", "Słupska", "Poszkodowana", "Targana za włosy i uderzona w rękę przez Stanisława Relianka"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(336, "1724", "Woyciech Jardzyk", "Obwiniony", "Wskazany w wizji zniszczeń u Michała Żmindy"),
    w(340, "1724", "Woyciech Jardzyk", "Protestant", "Protestacja przeciw Janowi Rodzonkowi o zniewagę żony"),
    w(341, "1724", "Woyciech Jardzyk", "Instygator inkwizycji", "Inkwizycja przeciw Janowi Rodzonkowi (zeznanie Stanisława Relianka)"),
    w(342, "1724", "Woyciech Jardzyk", "Powód / świadek", "Dylacja z Janem Rodzonkiem oraz zeznanie dla Stanisława Relianka"),
    w(343, "1724", "Woyciech Jardzyk", "Instygator inkwizycji", "Zeznanie Walentego Salamona o obelgach Rodzonkowej"),
    w(346, "1724", "Woyciech Jardzyk", "Obwiniony", "Wskazany przez Pawła Właska jako sprawca pobicia dziewczyny Rodzonka"),
    w(348, "1724", "Woyciech Jardzyk", "Powód", "Wyrok przeciw Janowi Rodzonkowi z żoną o zniewagę słowną"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik, Woycik", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(336, "1724", "Łukasz Woycik", "Obwiniony", "Wskazany w wizji zniszczeń u Michała Żmindy"),
    w(337, "1724", "Łukasz Woycik", "Poszkodowany", "Obdukcja rany nosa zadanej przez Antoniego Słupskiego"),
])

merge_or_add("Kazimierz", "Tchorz", "Tchorz", "Kraśnik", "Uczestnik najścia na szynk Michała Żmindy (1724)", [
    w(336, "1724", "Kazimierz Tchorz", "Obwiniony", "Wymieniony wśród sprawców hałasu i szkód w domu Żmindy"),
])

merge_or_add("Michał", "Grządka", "Grządka", "Kraśnik", "Uczciwy mieszczanin protestujący przeciw Mikołajowi Okoniowi (1724)", [
    w(337, "1724", "Michał Grządka", "Protestant", "Protestacja o niegodziwe słowa mówione przy ludziach"),
])

merge_or_add("Wawrzyniec", "Rymarczyk", "Rymarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w tatarce (1724)", [
    w(337, "1724", "Wawrzyniec Rymarczyk", "Poszkodowany", "Wizja szkody 30 snopów tatarki przez Kępę i Pyzika"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(337, "1724", "Szymon Stankiewicz", "Burmistrz", "Komisarz przy wizji szkody w tatarce Wawrzyńca Rymarczyka"),
])

merge_or_add("Jan", "Pyzik", "Jan Pyzik", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(337, "1724", "Jan Pyzik", "Obwiniony o szkodę", "Wskazany w wizji szkody w tatarce Wawrzyńca Rymarczyka"),
    w(345, "1724", "Jan Pyzik", "Świadek", "Zeznania w inkwizycji Marcina Kępy o plotkach Rodzonka i Jardzyka"),
])

merge_or_add("Andrzej", "Boguta", "Boguta", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w tatarce (1724)", [
    w(337, "1724", "Andrzej Boguta", "Poszkodowany", "Wizja szkody (1 kopa tatarki) przez Sadowskiego i Zyska"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "Sławetny pisarz miejski kraśnicki (1724)", [
    w(337, "1724", "Andrzej Sadowski", "Pisarz miejski", "Wizja szkody w tatarce Andrzeja Boguty"),
])

merge_or_add("Jan", "Tarachowski", "Tarachowski", "Kraśnik", "Mieszczanin obwiniony o szkodę w tatarce Andrzeja Boguty (1724)", [
    w(338, "1724", "Jan Tarachowski", "Obwiniony o szkodę", "Wskazany w dokończeniu wizji szkody Boguty"),
])

merge_or_add("Matyjasz", "Lis", "Lis", "Kraśnik", "Mieszczanin obwiniony o szkodę w tatarce Andrzeja Boguty (1724)", [
    w(338, "1724", "Matyasz Lis", "Obwiniony o szkodę", "Wskazany w dokończeniu wizji szkody Boguty"),
])

merge_or_add("Niewierna", "Boruchowa", "Boruchowa", "Kraśnik", "Niewierna mieszkanka Kraśnika w sporze z Zagoyskim (1724)", [
    w(338, "1724", "Boruchowa", "Powódka", "Dylacja z synem przeciw Matyjaszowi Zagoyskiemu o poswar i pobicie"),
])

merge_or_add("Matyjasz", "Zagoyski", "Zagoyski", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(338, "1724", "Matyasz Zagoyski", "Pozwany / właściciel odzieży", "Spór z Boruchową oraz taksacja dwóch żupanów i czapki ze spinką srebrną"),
])

merge_or_add("Szymon", "Dutkowski", "Dutkowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o dług przez Maryankę (1724)", [
    w(338, "1724", "Szymon Dutkowski", "Pozwany", "Sprawa z Maryanką o dług zł 3 gr 24"),
])

merge_or_add("Leybuś", "Markowicz", "Leybuś Markowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący zboża (1724)", [
    w(338, "1724", "Leybuś Markowicz", "Powód", "Wyrok przeciw Marcinowi Chudkowi o wydanie 42,5 korca żyta i 26 korcy jęczmienia"),
])

merge_or_add("Marcin", "Chudek", "Chudek", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o zboże (1724)", [
    w(338, "1724", "Marcin Chudek", "Pozwany", "Nakaz wydania zboża lub zapłaty pieniędzmi Leybusiowi Markowiczowi"),
])

merge_or_add("Jan", "Suromiński", "Suromiński, Surominski", "Kraśnik", "Sławetny starszy cechmistrz kowalski ustępujący z urzędu (1724)", [
    w(338, "1724", "Jan Surominski", "Ustępujący cechmistrz", "Rozliczenie i przekazanie urzędu cechmistrza bractwa kowalskiego Janowi Kwaśnicy"),
])

merge_or_add("Jan", "Kwaśnica", "Kwaśnica", "Kraśnik", "Sławetny nowo obrany starszy cechmistrz rzemiosła kowalskiego (1724)", [
    w(338, "1724", "Jan Kwaśnica", "Cechmistrz kowalski", "Zatwierdzony przez urząd na starszego cechmistrza rzemiosła kowalskiego"),
])

merge_or_add("Jan", "Kołodziej", "Kołodziej", "Kraśnik", "Uczciwy mieszczanin kraśnicki ręczący za dziewkę (1724)", [
    w(339, "1724", "Jan Kołodziey", "Ręczyciel", "Rękojmia do dwóch niedziel za dziewkę Łucyę Wujakównę"),
])

merge_or_add("Łucya", "Wujakówna", "Wujakówna, Wuiakowna", "Kraśnik", "Służąca dziewka posądzona w sprawie obyczajowej (1724)", [
    w(339, "1724", "Łucya Wuiakowna", "Posądzona", "Pod rękojmią Jana Kołodzieja"),
])

merge_or_add("Katarzyna", "Atcorkówna", "Atcorkówna, Atcorkowna", "Kraśnik", "Zeznająca przed sądem w sprawie Józefa Jardzyka (1724)", [
    w(339, "1724", "Katarzyna Atcorkowna", "Zeznająca", "Relacja o przyjściu Józefa Jardzyka w zapusty"),
])

merge_or_add("Antoni", "Sroczyński", "Sroczyński", "Kraśnik", "Mieszkaniec oskarżony o zniewagę burmistrza Gizińskiego na gospodzie (1724)", [
    w(339, "1724", "Antoni Sroczyński", "Obwiniony", "Podpity wygadywał na gospodzie na burmistrza Jakuba Gizińskiego"),
])

merge_or_add("Antoni", "Kowalski", "Kowalski", "Kraśnik", "Uczestnik zajścia na gospodzie w obronie burmistrza (1724)", [
    w(340, "1724", "Antoni Kowalski", "Uczestnik zajścia", "Skarcił Sroczyńskiego za słowa przeciw burmistrzowi"),
])

merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "Świadek zajścia na gospodzie (1724)", [
    w(340, "1724", "Antoni Nowacki", "Świadek", "Potwierdzenie zeznań Józefa Kowalskiego (hac similia)"),
])

merge_or_add("Jan", "Rodzonek", "Rodzonek", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze z Wojciechem Jardzykiem (1724)", [
    w(340, "1724", "Jan Rodzonek", "Pozwany", "Protestacja Wojciecha Jardzyka o obelgę wobec małżonki"),
    w(341, "1724", "Jan Rodzonek", "Pozwany", "Zeznanie Stanisława Relianka o słowach Rodzonka przeciw Jardzykowej"),
    w(342, "1724", "Jan Rodzonek", "Pozwany", "Dylacja z Wojciechem Jardzykiem na świadków"),
    w(343, "1724", "Jan Rodzonek", "Pozwany", "Zeznanie Walentego Salamona o wyzwiskach Rodzonkowej"),
    w(345, "1724", "Jan Rodzonek", "Świadek", "Zeznanie o snopkach wiezionych przez Relianka z popkowskich pól"),
    w(346, "1724", "Jan Rodzonek", "Wzmiankowany", "Zeznanie Pawła Właska o kłótni z Wojciechem Jardzykiem"),
    w(348, "1724", "Jan Rodzonek", "Skazany", "Wyrok: 3 grzywny Jardzykowi, 2 grzywny sądowi, 3 dni więzienia i przeprosiny"),
    w(350, "1724", "Jan Rodzonek", "Wzmiankowany", "Obecny przy rozmowie na ławie w sprawie tatarki i kobyły"),
])

merge_or_add("Józefowa", "Macałowa", "Macałowa", "Kraśnik", "Uczciwa wdowa pobita kijem na jarmarku św. Franciszka (1724)", [
    w(340, "1724", "Jozefowa Macałowa", "Instygatorka / powódka", "Inkwizycja przeciw Janowej Chordejowskiej o pobicie przy sprzedaży słoniny"),
    w(341, "1724", "Jozefowa Macałowa", "Pozwana / powódka", "Dylacja wzajemna z Janową Chordejowską"),
    w(344, "1724", "Jozefowa Macałowa", "Powódka", "Wygrana w pierwszej instancji przeciw Chordejowskiemu (2 grzywny), apelacja pozwanych"),
])

merge_or_add("Janowa", "Chordejowska", "Chordejowska", "Kraśnik", "Sławetna żona Jana Chordejowskiego (1724)", [
    w(340, "1724", "Janowa Chordejowska", "Pozwana", "Sprawa pobicia Józefowej Macałowej kijem podczas jarmarku"),
    w(341, "1724", "P. Chodowska", "Powódka / pozwana", "Dylacja na świadków w sporze z Macałową"),
    w(344, "1724", "Janowa Chordejowska", "Pozwana / świadek", "Zeznanie Marcinowej Cwikowej o donicy z mięsem oraz apelacja do burmistrzów"),
])

merge_or_add("Marcinowa", "Pankowa", "Pankowa", "Kraśnik", "Uczciwa mieszczka kraśnicka, świadek jarmarczny (1724)", [
    w(340, "1724", "Marcinowa Pankowa", "Świadek", "Zeznanie o kłótni o drągi i słoninę między Macałową a Chordejowską"),
])

merge_or_add("Jakub", "Zdyb", "Zdyb", "Kraśnik", "Ręczyciel nieobecny w sprawie Matyjasza Mazurka (1724)", [
    w(341, "1724", "Jakub Zdybek", "Ręczyciel niestawający", "Manifestacja Matyjasza Mazurka za niestawiennictwo rękojmi"),
])

merge_or_add("Józef", "Woźnica", "Woźnica", "Kraśnik", "Kantor kraśnicki pobity we śnie przez młodzianów (1724)", [
    w(341, "1724", "Jozef Woźnica", "Powód / kantor", "Wyrok przyznający 4 grzywny i przeprosiny od Mazurka, Rymka i Rogalskiego"),
])

merge_or_add("Jakub", "Rymek", "Rymek", "Kraśnik", "Młodzian skazany za pobicie kantora Józefa Woźnicy (1724)", [
    w(341, "1724", "Jakub Rymek", "Skazany", "Kara 4 grzywien, więzienia i przeproszenia kantora oraz księdza"),
])

merge_or_add("Walenty", "Salamon", "Salamon", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(342, "1724", "Walenty Salamon", "Świadek", "Powołany w zeznaniu Relianka o słowach Rodzonkowej"),
    w(343, "1724", "Walenty Salamon", "Świadek", "Zeznanie pod przysięgą o obelgach Rodzonkowej podczas młocki"),
])

merge_or_add("Szymon", "Wiatr", "Wiatr", "Kraśnik", "Mieszczanin wzmiankowany w sprawie wołów i Marcina Kępy (1724)", [
    w(342, "1724", "Szymon Wiatr", "Świadek / uczestnik rozmowy", "Rozmowa z Marcinem Kępą w sprawie oskarżenia Relianka"),
])

merge_or_add("N.", "Jakubowski", "Jakubowski", "Kraśnik", "Sławetny burmistrz kraśnicki, ojciec pobitej córki (1724)", [
    w(342, "1724", "Jakubowski", "Burmistrz / ojciec poszkodowanej", "Obdukcja ran jego córki pobitej kijem przez Jana Jardzyka"),
])

merge_or_add("Jan", "Jardzyk", "Jan Jardzyk", "Kraśnik", "Mieszczanin oskarżony o pobicia kobiet kijem (1724)", [
    w(342, "1724", "Jan Jardzyk", "Obwiniony", "Wskazany w obdukcji ran córki burmistrza Jakubowskiego"),
    w(345, "1724", "Jan Jardzyk", "Pozwany", "Sprawa z burmistrzem Jakubem Gizińskim o pobicie dziewczyny przez żonę Jardzyka"),
    w(346, "1724", "Jan Jardzyk", "Skazany", "Wyrok: 2 grzywny dla Gizińskiego, dzień więzienia dla żony i przeprosiny"),
])

merge_or_add("Sobestyjan", "Madeyczyk", "Madeyczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(343, "1724", "Sobestyan Madeyczyk", "Świadek", "Zeznanie o rozmowie Marcina Kępy z Pyzikową i starą Kiełbasową"),
])

merge_or_add("N.", "Pyzikowa", "Pyzikowa", "Kraśnik", "Mieszczka rozmawiająca z Marcinem Kępą o tatarce (1724)", [
    w(343, "1724", "Pani Pyzikowa", "Obecna", "Wymieniona w zeznaniu Sobestyjana Madeyczyka"),
])

merge_or_add("Marcinowa", "Cwikowa", "Cwikowa", "Kraśnik", "Uczciwa mieszczka kraśnicka, świadek jarmarczny (1724)", [
    w(343, "1724", "Marcinowa Cwikowa", "Świadek", "Początek zeznania w inkwizycji Jana Chordejowskiego"),
    w(344, "1724", "Marcinowa Cwikowa", "Świadek", "Relacja ze sprzedaży słoniny i rozbicia donicy z mięsem na jarmarku"),
])

merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "Niewierny kupiec i szynkarz kraśnicki (1724)", [
    w(344, "1724", "Lachman", "Powód", "Wyrok przeciw Antoniemu Słupskiemu o dług zł 29 (4 raty)"),
    w(345, "1724", "Lachman", "Powód", "Kontumacja na Józefie Jardzyku o 4 grzywny"),
    w(347, "1724", "Lachman Słomowicz", "Powód", "Dylacja z Jardzykiem o okno oraz wyrok z Michałem Żmindą (zł 15)"),
    w(348, "1724", "Lachman Słomowicz", "Pozwany / reprotestant", "Protestacja Żmindy o najście i wylewanie piwa oraz reprotestacja Lachmana"),
    w(349, "1724", "Lachman Słomowicz", "Protestant", "Dokończenie reprotestacji i dodatkowa protestacja przeciw Michałowi Żmindzie"),
])

merge_or_add("Jan", "Leśniczy", "Leśniczy", "Kraśnik", "Pan Leśniczy przeprowadzający inkwizycję (1724)", [
    w(346, "1724", "Jan Lesniczy", "Instygator inkwizycji", "Inkwizycja z zeznaniami Tokarczykowej, Wardzychy i Właska"),
])

merge_or_add("Marcinowa", "Tokarczykowa", "Tokarczykowa", "Kraśnik", "Uczciwa mieszczka zeznająca o krowie w potrawie (1724)", [
    w(346, "1724", "Marcinowa Tokarczykowa", "Świadek", "Relacja o wejściu krowy w potrawę pana Janickiego i kłótni z Antonikową"),
])

merge_or_add("J.M. Pan Jan", "Janicki", "Janicki", "Kraśnik", "Szlachetnie urodzony pan skarbny / mieszkaniec Kraśnika (1724)", [
    w(346, "1724", "Jan Janicki", "Właściciel potrawy", "Jego córka suszyła potrawę, w którą weszła krowa"),
    w(347, "1724", "Pan Janicki", "Powód", "Wygrana z Bartoszem Chrościkiem z żoną o zniewagę słowami złodziejskimi"),
])

merge_or_add("N.", "Antonikowa", "Antonikowa", "Kraśnik", "Mieszczka kraśnicka kłócąca się z córką Jana Janickiego (1724)", [
    w(346, "1724", "Antonikowa", "Uczestniczka zajścia", "Kłótnia przy krowie i wzmianka o zjedzonej kurce"),
])

merge_or_add("Marcinowa", "Wardzycha", "Wardzycha, Wardzyna", "Kraśnik", "Uczciwa mieszczka, świadek (1724)", [
    w(346, "1724", "Marcinowa Wardzyna", "Świadek", "Zeznanie o słowach Jana Barankowicza wobec Marcina Kępy o zł 40 za woły"),
])

merge_or_add("Paweł", "Własek", "Własek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(346, "1724", "Paweł Własek", "Świadek", "Zeznanie o rozmowie z Janem Rodzonkiem po klucz od sklepu"),
])

merge_or_add("Bartosz", "Chrościk", "Chrościk", "Kraśnik", "Mieszczanin skazany wraz z żoną za zniewagę państwa Janickich (1724)", [
    w(347, "1724", "Bartosz Chrościk", "Pozwany / skazany", "Kara 2 grzywien, 3 dni więzienia dla żony i przeproszenie z zagrożeniem odszczekiwania pod ławą"),
])

merge_or_add("Szymon", "Frankiewicz", "Szymon Frankiewicz", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(348, "1724", "Szymon Frankiewicz", "Burmistrz", "Komisarz przy wizji rozlanego piwa w piwnicy Michała Żmindy"),
])

merge_or_add("Adam", "Potokowicz", "Potokowicz", "Kraśnik", "Sławetny deputowany kraśnicki (1724)", [
    w(348, "1724", "Adam Potokowicz", "Deputowany", "Komisarz przy wizji rozlanego piwa w piwnicy Michała Żmindy"),
])

merge_or_add("Augustyn", "Parowczyk", "Parowczyk", "Kraśnik", "Uczciwy świadek w inkwizycji Marcina Kępy (1724)", [
    w(349, "1724", "Augustyn Parowczyk", "Świadek", "Początek zeznania w sprawie Marcina Kępy"),
    w(350, "1724", "Augustyn Parowczyk", "Świadek", "Relacja z rozmowy na ławie o tatarce, Jardzyku i Maryance"),
])

merge_or_add("Kazimierz", "Łysak", "Łysak", "Kraśnik", "Uczciwy świadek w inkwizycji Marcina Kępy (1724)", [
    w(350, "1724", "Kazimierz Łysak", "Świadek", "Potwierdzenie zeznań Augustyna Parowczyka (similia recognovit)"),
])

merge_or_add("Wawrzyniec", "Kępa", "Wawrzyniec Kępa", "Kraśnik", "Uczciwy syn Kiliana Kępy skazany w sporze z Marcinem Kępą (1724)", [
    w(350, "1724", "Wawrzyniec Kępa", "Powód / skazany", "Wyrok za złamanie dekretu z 1720 r.: 15 grzywien sądowi, 4 na Bramę Krakowską i tydzień więzienia"),
])

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #326-#350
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
    if int(rec["nr_skanu"]) < 326:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part14.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part14.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part14.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 14: {total_tokens}/{total_tokens} (100%).")
