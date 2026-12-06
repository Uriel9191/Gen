#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 (skany #301-#325) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part13.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part12.json i main_data_j26_part13.json.
"""

import csv
import json
import re

with open("gen_data_j26_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part13.json", "r", encoding="utf-8") as f:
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


# --- PROFILE ISTNIEJĄCE ORAZ NOWE W PARTII 13 (SKANY #301-#325) ---

merge_or_add("Paweł", "Tokarz", "Tokarz", "Kraśnik", "Pasierb Wojciechowey Tokarzowej skazany za zniewagę macochy (1724)", [
    w(301, "1724", "Paweł Tokarz", "Skazany", "Dokończenie wyroku: vadium pod groźbą plag i wyświecenia wobec macochy"),
])

merge_or_add("Wojciechowa", "Tokarzowa", "Tokarzowa", "Kraśnik", "Sławetna mieszczka kraśnicka, macocha Pawła Tokarza (1724)", [
    w(301, "1724", "Woyciechowa Tokarzowa", "Powódka", "Ochrona sądowa vadium przed pasierbem Pawłem Tokarzem"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "Zacnie sławetny wójt kraśnicki (1724)", [
    w(301, "1724", "Kasper Frankiewicz", "Powód / wójt", "Spór z Józefem Jardzykiem o sprzedaż klaczy za zł 24 i obelgę"),
    w(302, "1724", "P. Woyt", "Powód / wójt", "Inkwizycja przeciw Józefowi Jardzykowi w sprawie klaczy"),
    w(303, "1724", "P. Woyt", "Powód / wójt", "Wyrok skazujący Józefa Jardzyka na grzywny, więzienie i przeprosiny"),
    w(304, "1724", "P. Woyt", "Protestant", "Protestacja po dekrecie o niewydanie konia przez Jardzyka"),
    w(306, "1724", "Kasper Frankiewicz", "Instygator inkwizycji", "Inkwizycja o wypowiedziach Stanisława Tobiaszka"),
    w(316, "1724", "P. Woyt", "Poszkodowany", "Wizja szkód w marchwi, prosie i jęczmieniu poczynionych przez świnie Wojciecha Potyrnego"),
    w(317, "1724", "P. Woyt", "Właściciel koni", "Wizja szkody w grochu i jęczmieniu Wojciecha Potyrnego"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki skazany w sporze z wójtem o klacz (1724)", [
    w(301, "1724", "Jozef Jardzyk", "Pozwany", "Spór z wójtem Kasprem Frankiewiczem o klacz i publikę"),
    w(302, "1724", "Jozef Jardzyk", "Pozwany", "Zeznania świadków o biciu konia pięściami na podwórzu wójta"),
    w(303, "1724", "Jozef Jardzyk", "Skazany", "Wyrok: 8 grzywien na kościół, 6 sądowi, tydzień więzienia i zwrot konia"),
    w(304, "1724", "Jozef Jardzyk", "Pozwany", "Protestacja wójta po dekrecie o niewydanie klaczy"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik, Woycik", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wójta (1724)", [
    w(301, "1724", "Łukasz Woycik", "Świadek", "Zeznanie o targu o klacz (zł 24) w domu wójta Frankiewicza"),
])

merge_or_add("Antoni", "Kowalik", "Kowalik", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wójta (1724)", [
    w(302, "1724", "Antoni Kowalik", "Świadek", "Zeznanie o rozmowie o owsie i bójce Jardzyka z koniem wójta"),
])

merge_or_add("Józef", "Godowski", "Godowski, Jardzyk Gołowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki, pośrednik i dłużnik (1724)", [
    w(302, "1724", "Jozef Jardzyk Gołowski", "Świadek", "Zeznanie o próbie zapłaty 2 czerwonych złotych za klacz wójta"),
    w(304, "1724", "Jozef Godowski", "Posłaniec", "Zaniósł pieniądze za klacz od wójta do domu Józefa Jardzyka"),
    w(305, "1724", "Jozef Godowski", "Pozwany", "Proces z Maryanką o zboże i gorzałkę (rozliczenie zł 22 gr 10)"),
    w(306, "1724", "Jozef Godowski", "Skazany", "Nakaz spłaty zł 25 gr 5 w dwie niedziele i kara więzienia"),
])

merge_or_add("Niewierny", "Lubinek", "Lubinek", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący długu (1724)", [
    w(304, "1724", "Lubinek", "Powód", "Sprawa przeciw Michałowi Żmindzie o dług zł 22 na dwie karty"),
])

merge_or_add("Michał", "Żminda", "Żminda, Zminda", "Kraśnik", "Sławetny mieszczanin kraśnicki pozwany o dług (1724)", [
    w(304, "1724", "Michał Zminda", "Pozwany", "Dylacja w sprawie długu zł 22 wobec Lubinka"),
])

merge_or_add("N.", "Berek", "Berek", "Kraśnik", "Niewierny mieszkaniec Kraśnika protestujący o łaźnię i bóżnicę (1724)", [
    w(304, "1724", "Berek", "Protestant", "Protestacja przeciw Zoruchowej o zawalenie drzewem drogi do łaźni i bóżnicy"),
])

merge_or_add("N.", "Zoruchowa", "Zoruchowa", "Kraśnik", "Niewierna wdowa i szynkarka w Kraśniku (1724)", [
    w(304, "1724", "Zoruchowa", "Pozwana / sąsiadka", "Oskarżona o zawalenie drzewem drogi do łaźni oraz sąsiadka sprzedawanego domu"),
    w(305, "1724", "Zoruchowa", "Instygatorka inkwizycji", "Inkwizycja o pożyczce zł 30 przez Terenia Janowi Kowalikowi"),
    w(311, "1724", "Zoruchowa", "Dzierżawczyni ogrodu", "Wypuściła ogródek kowalikowski Wawrzyńcowi Laskowskiemu za czynsz w trzewikach"),
])

merge_or_add("Zelman", "Laybowicz", "Zelman Laybowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika sprzedający dom w rynku (1724)", [
    w(304, "1724", "Zelman Laybowicz", "Sprzedawca domu", "Sprzedaż domu w rynku z żoną Chaną Szmulowną za 700 zł"),
])

merge_or_add("Chana", "Szmulowna", "Chana Szmulowna", "Kraśnik", "Żona Zelmana Laybowicza, współsprzedawczyni domu w rynku (1724)", [
    w(304, "1724", "Chana Szmulowna", "Sprzedawczyni domu", "Współsprzedaż domu w rynku Laybusiowi Boruchowiczowi za 700 zł"),
])

merge_or_add("Laybuś", "Boruchowicz", "Laybuś Boruchowicz, Leybuś Borachowy", "Kraśnik", "Niewierny szynkarz i nabywca domu w rynku (1724)", [
    w(304, "1724", "Laybuś Boruchowicz", "Nabywca domu", "Kupno domu w rynku za 700 zł z żoną Esterą Dawidowiczową"),
    w(310, "1724", "Leybuś Borachowy", "Szynkarz / ojciec", "W szynku jego syna doszło do bójki Stanisława Relianka z Antonim Jajczykiem"),
])

merge_or_add("Estera", "Dawidowiczowa", "Estera Dawidowiczowa", "Kraśnik", "Żona Laybusia Boruchowicza, współnabywczyni domu w rynku (1724)", [
    w(304, "1724", "Estera Dawidowiczowa", "Nabywczyni domu", "Współzakup domu w rynku za 700 zł"),
])

merge_or_add("Maryanka", "Szymonowiczowa", "Maryanka Szymonowiczowa, Maryanka", "Kraśnik", "Niewierna winiarka i wierzycielka kraśnicka (1724)", [
    w(304, "1724", "Maryanka Szymonowiczowa", "Powódka", "Początek sprawy przed Bożym Ciałem przeciw Jakubowi Zyskowi"),
    w(305, "1724", "Maryanka Szymonowiczowa", "Powódka", "Wyrok przeciw Jakubowi Zyskowi (zł 8) oraz proces z Józefem Godowskim"),
    w(306, "1724", "Maryanka", "Powódka", "Wyrok końcowy przeciw Józefowi Godowskiemu na zł 25 gr 5"),
    w(311, "1724", "Maryanka", "Powódka", "Sprawa przeciw Kazimierzowi Łabęckiemu o dług zł 9 gr 3"),
    w(312, "1724", "Maryanka", "Powódka", "Uzyskanie kontumacji i grabienia na Tomaszu Zdybie"),
    w(324, "1724", "Maryanka Szymonowiczowa", "Składająca fanty do taksacji", "Przyniosła do rady odzienie zbiegłego żupnika niebuskiego do otaksowania"),
])

merge_or_add("Jakub", "Zysk", "Zysk, Zysko", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(305, "1724", "Jakub Zysk", "Pozwany", "Nakaz zapłaty zł 8 przyznanych Maryance Szymonowiczowej"),
    w(306, "1724", "Jakub Zysko", "Świadek", "Zeznanie w inkwizycji wójta Frankiewicza i Szymona Stankiewicza"),
    w(316, "1724", "Jakub Zysko", "Ławnik przysięgły", "Wizja szkód wójta oraz taksacja chałupy i stodoły Nowaczyków"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "Sławetny podwójci kraśnicki i były urzędnik (1724)", [
    w(305, "1724", "Jan Barankowicz", "Świadek", "Zeznanie o długu zł 30 z czasów swego podwójtostwa między Tereniem a Kowalikiem"),
    w(307, "1724", "Jan Barankowicz", "Były rezydent", "Wzmianka o pieniądzach kupionych za jego prezydentury"),
    w(312, "1724", "Pan Barankowicz", "Podwójci / świadek", "Potwierdzenie zeznania o długu zł 30 ojca Jana Kowalika wobec Terenia Kapłowicza"),
    w(318, "1724", "Jan Barankowicz", "Urzędnik / świadek pojednania", "Obecny przy deprekacji Jadwigi Śmigurowej przed magistratem"),
])

merge_or_add("Niewierny", "Tereń", "Tereń, Tereń Kapłowicz", "Kraśnik", "Zmarły niewierny wierzyciel, dziad Tomichowej Wdowy (zm. przed 1724)", [
    w(305, "1724", "Tereń", "Zmarły wierzyciel", "Pożyczył zł 30 kowalowi Janowi Kowalikowi"),
    w(312, "1724", "Tereń Kapłowicz", "Zmarły wierzyciel / dziad", "Wzmiankowany jako dziad Tomichowej Wdowy, któremu ojciec Kowalika ustąpił ogrodu za zł 30"),
])

merge_or_add("Jan", "Kowalik", "Kowalik", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(305, "1724", "Jan Kowalik", "Dłużnik", "Zubożały dłużnik Terenia na zł 30"),
    w(311, "1724", "Kowalik", "Były posiadacz ogrodu", "Wzmiankowany przy opisie ogródka kowalikowskiego"),
    w(312, "1724", "Jan Kowalik", "Pozwany", "Ustępstwo z sukcesji ogrodu na rzecz Tomichowej Wdowy z powodu niemożności spłaty zł 30"),
])

merge_or_add("N.", "Szymanowski", "Szymanowski", "Kraśnik", "Winiarz w winiarni Maryanki Szymonowiczowej (1724)", [
    w(305, "1724", "Szymanowski", "Winiarz / współuczestnik", "Rozliczenie z Józefem Godowskim za jęczmień, żyto i gorzałkę (nakaz przysięgi z żoną)"),
])

merge_or_add("Franciszek", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w zbożu (1724)", [
    w(306, "1724", "Franciszek Jardzyk", "Poszkodowany", "Wizja popasionego żyta (6 snopów) i owsa na 8 zagonach"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(306, "1724", "Szymon Stankiewicz", "Instygator inkwizycji", "Inkwizycja wójta i Stankiewicza w sprawie słów Stanisława Tobiaszka"),
    w(309, "1724", "Szymon Stankiewicz", "Powód / burmistrz", "Spór z parobkiem Kazimierzem Kępką o porzucenie służby przed żniwami"),
    w(318, "1724", "Szymon Stankiewicz", "Przeproszony / burmistrz", "Przyjęcie publicznej deprekacji od Jadwigi Śmigurowej"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "Uczciwy wójt zarzecki, świadek i protestant (1724)", [
    w(306, "1724", "Marcin Kępa", "Świadek / protestant", "Zeznania przeciw Stanisławowi Tobiaszkowi i Pawłowi Wiatrowi oraz protestacja przeciw Reliankowi"),
    w(307, "1724", "Marcin Kępa", "Protestant", "Dokończenie protestacji przeciw Stanisławowi Reliankowi o zniewagę na gospodzie"),
])

merge_or_add("Stanisław", "Tobiaszek", "Tobiaszek", "Kraśnik", "Mieszczanin rozpytujący wójta zarzeckiego o pieniądze z komory (1724)", [
    w(306, "1724", "Stanisław Tobiaszek", "Wzmiankowany", "Pytał Marcina Kępę o rozliczenia pieniędzy miejskich"),
])

merge_or_add("Jakub", "Giziński", "Giziński, Gizinski", "Kraśnik", "Sławetny burmistrz i rajca kraśnicki (1724)", [
    w(306, "1724", "Jakub Gizinski", "Instygator / pokrzywdzony", "Inkwizycja o groźby Pawła Wiatra na cmentarzu"),
    w(318, "1724", "Jakub Gizinski", "Burmistrz / świadek pojednania", "Podpis własnoręczny (B. Kras.) pod aktem deprekacji dla Szymona Stankiewicza"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr, Wiatrek", "Kraśnik", "Mieszczanin oskarżony o pogróżki przeciw Jakubowi Gizińskiemu (1724)", [
    w(306, "1724", "Paweł Wiatr", "Obwiniony", "Zeznanie Marcina Kępy o groźbach Wiatra na cmentarzu"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, uczestnik licznych bójek i sporów (1724)", [
    w(307, "1724", "Stanisław Relianek", "Pozwany", "Protestacja Marcina Kępy o zniewagę na gospodzie"),
    w(308, "1724", "Stanisław Relianek", "Pozwany", "Sprawa z Antonim Jajczykiem o pobicie na gospodzie (dylacja)"),
    w(310, "1724", "Stanisław Relianek", "Sprawca bójki", "Inkwizycja w szynku Leybusia Borachowego o uderzenie Jajczyka w gębę"),
    w(314, "1724", "Stanisław Relianek", "Skazany", "Wyrok: 6 grzywien, 3 dni więzienia i publiczne przeproszenie Antoniego Jajczyka"),
    w(319, "1724", "Stanisław Relianek", "Pozwany", "Spór działowy ze Stanisławem Pyzikiem po zmarłym bracie Kazimierzu Relianku"),
])

merge_or_add("Wawrzyniec", "Bzdzik", "Bzdzik", "Kraśnik", "Uczciwy mieszczanin kraśnicki, brat Łukaszowej Zarabiaczkowej (1724)", [
    w(307, "1724", "Wawrzyniec Bzdzik", "Powód", "Wyrok przeciw Łukaszowi Kamińskiemu i sąsiadom o wyprowadzenie z domu i poswar"),
])

merge_or_add("Łukaszowa", "Zarabiaczka", "Zarabiaczka, Zarabiaczkowa", "Kraśnik", "Wdowa, siostra Wawrzyńca Bzdzika (1724)", [
    w(307, "1724", "Łukaszowa Zarabiaczkowa", "Powódka", "Współpowódka z bratem w sporze sąsiedzkim z Kamińskim, Kępiną i Pyzikową"),
])

merge_or_add("Łukasz", "Kamiński", "Kamiński", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(307, "1724", "Łukasz Kamiński", "Pozwany", "Nakaz wyprowadzenia się od Wawrzyńca Bzdzika w ciągu tygodnia"),
])

merge_or_add("Marcinowa", "Kępina", "Kępina", "Kraśnik", "Żona Marcina Kępy, oskarżona w sporze sąsiedzkim (1724)", [
    w(307, "1724", "Marcinowa Kępina", "Pozwana / skazana", "Skazana na 1 dzień więzienia i przeprosiny oraz wzmiankowana przy rozmowie z pastuchem"),
])

merge_or_add("Stanisławowa", "Pyzikowa", "Pyzikowa", "Kraśnik", "Żona Stanisława Pyzika, skazana za najście i bicie kamieniami (1724)", [
    w(307, "1724", "Stanisławowa Pyzikowa", "Skazana", "Skazana na 1 dzień więzienia i przeprosiny za najście na dom Bzdzika"),
])

merge_or_add("Piotr", "Kubinek", "Kubinek", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący skradzionej krowy (1724)", [
    w(307, "1724", "Piotr Kubinek", "Instygator inkwizycji", "Przesłuchanie Bartłomiejowej Kowalczykowej i Anny Sosnowikowej o krowie"),
    w(308, "1724", "Kubinek", "Poszkodowany", "Dokończenie zeznań Anny Sosnowikowej o krowie Kubinkowej"),
])

merge_or_add("Anna", "Sosnowikowa", "Sosnowikowa", "Kraśnik", "Wdowa zeznająca w sprawie skradzionej krowy Kubinka (1724)", [
    w(307, "1724", "Anna Sosnowikowa", "Świadek", "Zeznanie pod przysięgą o wypędzeniu krowy przez pastucha"),
    w(308, "1724", "Anna Sosnowikowa", "Świadek", "Dokończenie zeznania o chromiejącej krowie Kubinkowej"),
])

merge_or_add("Bartłomiejowa", "Kowalczykowa", "Kowalczyk", "Kraśnik", "Świadek w sprawie krowy Piotra Kubinka (1724)", [
    w(307, "1724", "Bartłomieyowa Kowalczykowa", "Świadek", "Zeznanie o wygnaniu krowy i rozmowie pastucha z Kępiną"),
])

merge_or_add("Moszko", "Kubinek", "Moszko Kubinek", "Kraśnik", "Niewierny mieszkaniec Kraśnika pozywający o krowę (1724)", [
    w(308, "1724", "Moszko Kubinek", "Powód", "Sprawa z małżonką przeciw Janowi Garnczkiemu i Wojciechowi Sińskiemu o zaginioną krowę"),
])

merge_or_add("Jan", "Garnczki", "Garnczki", "Kraśnik", "Mieszczanin kraśnicki pozwany o krowę (1724)", [
    w(308, "1724", "Jan Garnczki", "Pozwany", "Dylacja na świadków w sprawie zaginionej krowy Moszka Kubinka"),
])

merge_or_add("Wojciech", "Siński", "Siński", "Kraśnik", "Mieszczanin kraśnicki pozwany o krowę (1724)", [
    w(308, "1724", "Woyciech Siński", "Pozwany", "Współpozwany z Janem Garnczkim przez Moszka Kubinka"),
])

merge_or_add("Stanisław", "Decyk", "Decyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, brat Bartosza Decyka (1724)", [
    w(308, "1724", "Stanisław Decyk", "Protestant", "Protestacja przeciw bratu Bartoszowi o zniewagę w bóżnicy"),
    w(313, "1724", "Stanisław Decyk", "Powód", "Wyrok pojednawczy z bratem Bartoszem i jego żoną (nakaz zgody)"),
])

merge_or_add("Bartosz", "Decyk", "Bartosz Decyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, brat Stanisława Decyka (1724)", [
    w(308, "1724", "Bartosz Decyk", "Pozwany", "Oskarżony o zniewagę brata Stanisława Decyka"),
    w(313, "1724", "Bart. Decyk", "Pozwany", "Nakaz pojednania się z bratem Stanisławem i vadium tygodnia więzienia"),
])

merge_or_add("Antoni", "Jajczyk", "Jajczyk, Jayczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(308, "1724", "Antoni Jayczyk", "Powód", "Sprawa przeciw Stanisławowi Reliankowi o pobicie na gospodzie"),
    w(310, "1724", "Antoni Jayczyk", "Poszkodowany", "Inkwizycja o bójkę ze Stanisławem Reliankiem w szynku Leybusia Borachowego"),
    w(314, "1724", "Antoni Jayczyk", "Powód", "Wyrok skazujący Stanisława Relianka na 6 grzywien i więzienie"),
    w(316, "1724", "Ant. Jayczyk", "Przyjaciel / arbiter", "Uczestnik taksacji chałupy i stodoły Nowaczyków z ramienia Nowaczyków"),
])

merge_or_add("Stanisław", "Bzdzik", "Bzdzik", "Kraśnik", "Mieszczanin kraśnicki w sporze ze Stanisławem Balasą (1724)", [
    w(308, "1724", "Stanisław Bzdzik", "Powód", "Dylacja z małżonką przeciw Stanisławowi Balasie i Janowej Pyzikowej o poswar"),
])

merge_or_add("Stanisław", "Balasa", "Balasa, Balassa", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(308, "1724", "Stanisław Balasa", "Pozwany", "Spór z Stanisławem Bzdzikiem o poswar (dylacja)"),
    w(312, "1724", "Stanisław Balassa", "Kontumax", "Kontumacja za niestawiennictwo ze świadkami"),
    w(313, "1724", "Stanisław Balassa", "Skazany kontumacyjnie", "Kara 2 grzywien per medium parti et Judicio"),
    w(314, "1724", "Stanisław Balasa", "Pozwany", "Spór z żoną przeciw Stanisławowi Podmiejskiemu o wzajemny poswar kobiet"),
    w(315, "1724", "Stanisław Balasa", "Pozwany", "Nakaz przeprosin w domu Podmiejskich i vadium 10 grzywien"),
])

merge_or_add("Janowa", "Pyzikowa", "Pyzikowa", "Kraśnik", "Mieszczka kraśnicka pozwana przez Stanisława Bzdzika (1724)", [
    w(308, "1724", "Janowa Pyzikowa", "Pozwana", "Współpozwana ze Stanisławem Balasą o poswar ze Stanisławem Bzdzikiem"),
])

merge_or_add("Stanisław", "Podmiejski", "Podmiejski", "Kraśnik", "Młynarz podmiejski kraśnicki (1724)", [
    w(308, "1724", "Stanisław Młynarz Podmiejski", "Powód", "Początek sprawy z małżonką przeciw Janowi Pyzikowi o poswar z dzieci"),
    w(309, "1724", "Stanisław Podmiejski", "Powód", "Wyrok nakazujący Janowi Pyzikowi przeprosić Aktorów"),
    w(314, "1724", "Stanisław Młynarz Podmiejski", "Powód", "Sprawa przeciw Stanisławowi Balasie o poswar kobiet"),
    w(315, "1724", "Stanisław Podmiejski", "Powód", "Nakaz przeprosin ze strony Balasy i zwrotu kosztów prawnych"),
])

merge_or_add("Jan", "Pyzik", "Jan Pyzik", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany przez Stanisława Podmiejskiego (1724)", [
    w(308, "1724", "Jan Pyzik", "Pozwany", "Początek sprawy o poswar z czeladzi i dzieci"),
    w(309, "1724", "Jan Pyzik", "Pozwany", "Nakaz przeprosin rodziny Stanisława Podmiejskiego pod vadium 6 grzywien"),
])

merge_or_add("Wojciech", "Wolarczyk", "Wolarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze spadkowym ze szwagrami Nowaczykami (1724)", [
    w(309, "1724", "Woyciech Wolarczyk", "Powód", "Dylacja z Mikołajem Nowaczykiem o sukcesję po rodzicach żony"),
    w(316, "1724", "Woyciech Wolarczyk", "Powód", "Taksacja chałupy i stodoły Nowaczyków (dniówka reparacji po gr 10)"),
    w(317, "1724", "Woyciech Wolarczyk", "Powód", "Wyrok działowy przyznający zł 46 gr 10 od braci Nowaczyków"),
])

merge_or_add("Mikołaj", "Nowaczyk", "Nowaczyk", "Kraśnik", "Uczciwy młodzian, brat Tomasza Nowaczyka i szwagier Wolarczyka (1724)", [
    w(309, "1724", "Mikołay Nowaczyk", "Pozwany", "Spór spadkowy i poswar z Wojciechem Wolarczykiem"),
    w(316, "1724", "Mikołay Nowaczyk", "Pozwany", "Dylacja na oszacowanie chałupy i stodoły rodzinnej"),
    w(317, "1724", "Mikołay Nowaczyk", "Pozwany / spadkobierca", "Nakaz spłaty zł 46 gr 10 Wojciechowi Wolarczykowi z żoną"),
])

merge_or_add("Bartosz", "Mędala", "Mędala", "Kraśnik", "Świadek w sporze spadkowym Wolarczyka z Nowaczykiem (1724)", [
    w(309, "1724", "Bartosz Mędala", "Świadek", "Wskazany jako świadek przez strony sporu Wolarczyka i Nowaczyka"),
])

merge_or_add("Kazimierz", "Kępka", "Kępka", "Kraśnik", "Parobek młodzieniec pozwany przez burmistrza o porzucenie służby (1724)", [
    w(309, "1724", "Kazimierz Kępka", "Pozwany", "Nakaz powrotu do służby u burmistrza Szymona Stankiewicza na czas żniw"),
])

merge_or_add("Marcin", "Tasowicz", "Tasowicz", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek bójki u Leybusia (1724)", [
    w(310, "1724", "Mar. Tasowicz", "Świadek", "Relacja z początku bójki Relianka z Jajczykiem przy półkwarterku gorzałki"),
])

merge_or_add("Jakub", "Świątek", "Świątek, Swiątek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek bójki u Leybusia (1724)", [
    w(310, "1724", "Jakub Swiątek", "Świadek", "Zeznanie o uderzeniu Antoniego Jajczyka w gębę przez Relianka przy stole"),
])

merge_or_add("Jakub", "Chutek", "Chutek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, wierzyciel Kazimierza Młynarczyka (1724)", [
    w(311, "1724", "Jakub Chutek", "Powód", "Odebranie półtrzeciego talara przy sądzie od Kazimierza Młynarczyka"),
])

merge_or_add("Kazimierz", "Młynarczyk", "Młynarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, dłużnik Jakuba Chutka (1724)", [
    w(311, "1724", "Kazimierz Młynarczyk", "Pozwany", "Oddał półtrzeciego talara przy sądzie Jakubowi Chutkowi"),
])

merge_or_add("Wawrzyniec", "Laskowski", "Wawrzyniec Laskowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki dzierżawiący ogródek kowalikowski (1724)", [
    w(311, "1724", "Wawrzyniec Laskowski", "Zeznający / dzierżawca", "Zeznał o oczyszczeniu i dzierżawie ogródka kowalikowskiego od Zoruchowej"),
])

merge_or_add("Kazimierz", "Łabęcki", "Łabęcki", "Kraśnik", "Sławetny mieszczanin kraśnicki pozwany przez Maryankę (1724)", [
    w(311, "1724", "Kazimierz Łabęcki", "Pozwany", "Nakaz przysięgi w sprawie nieuznanego długu zł 9 gr 3"),
])

merge_or_add("Niewierna", "Tomichowa Wdowa", "Tomichowa Wdowa", "Kraśnik", "Niewierna wdowa kraśnicka, wnuczka Terenia Kapłowicza (1724)", [
    w(311, "1724", "Tomichowa Wdowa", "Powódka", "Sprawa przeciw Janowi Kowalikowi o ogródek kowalikowski z długiem zł 30"),
    w(312, "1724", "Tomichowa Wdowa", "Powódka / nabywczyni", "Przejęcie sukcesji ogródka po ojcu Kowalika z racji długu dziada Terenia"),
])

merge_or_add("Niewierny", "Zoruch", "Zoruch", "Kraśnik", "Zmarły mąż Tomichowej Wdowy, były posiadacz ogródka kowalikowskiego (zm. przed 1724)", [
    w(312, "1724", "Zoruch", "Zmarły posiadacz", "Posiadał ogródek kowalikowski, z którego pobierał czynsz"),
])

merge_or_add("N.", "Wronina", "Wronina", "Kraśnik", "Zmarła mieszczka trzymająca niegdyś ogródek od Zorucha (zm. przed 1724)", [
    w(312, "1724", "Wronina", "Była dzierżawczyni", "Trzymała ogródek kowalikowski od Zorucha przed burkami"),
])

merge_or_add("Dawid", "Lisowski", "Dawid Lisowski", "Kraśnik", "Uczciwy dzierżawca ogródka kowalikowskiego (1724)", [
    w(312, "1724", "Dawid Lisowski", "Były dzierżawca", "Płacił czynsz Tomichowej Wdowie przez dwa lata przed Janem Kowalikiem"),
])

merge_or_add("Tomasz", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy mieszczanin kraśnicki skazany kontumacyjnie (1724)", [
    w(312, "1724", "Tomasz Zdyb", "Kontumax", "Wyrok pograbienia za niestawiennictwo na pozew Maryanki"),
])

merge_or_add("Marcinowa", "Pankowa", "Pankowa", "Kraśnik", "Uczciwa mieszczka kraśnicka, powódka przeciw Rozyńskiemu (1724)", [
    w(313, "1724", "Marcinowa Pankowa", "Powódka", "Rozliczenie długu zł 3 gr 15 z Matyjaszem Rozyńskim za sadło, słoninę i wełnę"),
])

merge_or_add("Matyjasz", "Rozyński", "Rozyński, Rozynskim", "Kraśnik", "Sławetny mieszczanin kraśnicki (1724)", [
    w(313, "1724", "Matyasz Rozyński", "Pozwany", "Spór z Marcinową Pankową o sadło, słoninę, kiełbasy i wełnę"),
])

merge_or_add("Paweł", "Jedencarz", "Jedencarz", "Kraśnik", "Uczciwy furman kraśnicki (1724)", [
    w(315, "1724", "Paweł Jedencarz", "Powód", "Wygrana ze Stanisławem Brzezinem o klacz stawioną do konowała (zł 10 kosztów)"),
])

merge_or_add("Stanisław", "Brzezin", "Brzezin", "Kraśnik", "Uczciwy młynarz podmiejski kraśnicki (1724)", [
    w(315, "1724", "Stanisław Brzezin Młynarz Podmieyski", "Pozwany / skazany", "Nakaz zapłaty zł 10 kosztów i przeproszenia Pawła Jedencarza"),
])

merge_or_add("Jan", "Potokowski", "Potokowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki, odbiorca pustego placu (1724)", [
    w(315, "1724", "Jan Potokowski", "Nabywca placu", "Nadanie przez urząd pustego placu Sacrozowskiego przy baszcie Baba na budowanie się"),
])

merge_or_add("Tomasz", "Nowaczyk", "Tomasz Nowaczyk, Nowaczyk", "Kraśnik", "Młodszy brat Mikołaja Nowaczyka, współspadkobierca (1724)", [
    w(316, "1724", "Tomasz Nowaczyk", "Pozwany", "Wezwany na widzenie chałupy w sporze z Wojciechem Wolarczykiem"),
    w(317, "1724", "Tomasz Nowaczyk", "Pozwany / spadkobierca", "Nakaz spłaty zł 46 gr 10 Wojciechowi Wolarczykowi wspólnie z bratem Mikołajem"),
])

merge_or_add("Matyjasz", "Lis", "Lis", "Kraśnik", "Mieszczanin kraśnicki zabierający głos na zgromadzeniu pospólstwa (1724)", [
    w(316, "1724", "Matyasz Lis", "Członek pospólstwa", "Odmówił wożenia drzewa i cegły na schadzce pospólstwa (wzmianka o 400 zł)"),
])

merge_or_add("Wojciech", "Potyrny", "Potyrny", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(316, "1724", "Woyciech Potyrny", "Sprawca szkody", "Jego świnie poczyniły szkody w marchwi, prosie i jęczmieniu wójta"),
    w(317, "1724", "Woyciech Potyrny", "Poszkodowany", "Wizja szkody w grochu i jęczmieniu poczynionej przez konie wójta"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński, Wilczynski", "Kraśnik", "Sławetny burmistrz kraśnicki (1724)", [
    w(316, "1724", "Adam Wilczynski", "Komisarz / urzędnik", "Wizja szkód wójta Frankiewicza"),
    w(318, "1724", "Adam Wilczynski", "Burmistrz", "Podpis własnoręczny (B. K.) pod deprekacją Jadwigi Śmigurowej"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(316, "1724", "Woyciech Tokarz", "Ławnik", "Wizja szkód wójta oraz taksacja chałupy i stodoły Nowaczyków"),
    w(317, "1724", "Woyciech Tokarz", "Ławnik", "Wizja szkody w grochu i jęczmieniu Wojciecha Potyrnego"),
])

merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "Uczciwy przyjaciel ze strony Wolarczyka przy taksacji (1724)", [
    w(316, "1724", "Paweł Rymarczyk", "Przyjaciel / arbiter", "Uczestnik taksacji chałupy i stodoły Nowaczyków ze strony Wolarczyka"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "Sławetny pisarz miejski kraśnicki (1724)", [
    w(317, "1724", "Andrzej Sadowski", "Pisarz miejski", "Wizja szkody Wojciecha Potyrnego"),
    w(322, "1724", "Andrzej Sadowski", "Pisarz / nabywca placu", "Otrzymał pusty plac od Adama Potokowicza za spadek i sekwestr żony"),
])

merge_or_add("Ks. Piotr", "Chrapowicki", "Chrapowicki", "Kraśnik", "Kanonik regularny laterański i kaznodzieja kraśnicki (1724)", [
    w(318, "1724", "X. Piotr Chrapowicki", "Rozjemca / świadek", "Podpis własnoręczny (Kaznodzieia proszony przyiaciel mp.) pod aktem pojednania Śmigurowej"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz, Pilaszkiewicz", "Kraśnik", "Sławetny burmistrz i rajca kraśnicki (1724)", [
    w(318, "1724", "Wawrzyniec Pilaszkiewicz", "Burmistrz", "Podpis własnoręczny (R.) pod aktem deprekacji Jadwigi Śmigurowej"),
    w(321, "1724", "Wawrzyniec Pilaszkowicz", "Gospodarz domu", "W jego domu doszło do awantury Kielmana Ayzykowicza z Maryanną Bednarką"),
    w(323, "1724", "Wawrzyniec Pilaszkowicz", "Urząd / świadek", "W jego obecności Bednarka uderzyła Kielmana w gębę"),
])

merge_or_add("Adam", "Potokowicz", "Potokowicz", "Kraśnik", "Sławetny burmistrz i były wójt kraśnicki (1724)", [
    w(318, "1724", "Adam Potokowicz", "Deputowany", "Obecny przy deprekacji Jadwigi Śmigurowej"),
    w(322, "1724", "Adam Potokowicz", "Zbywca placu / burmistrz", "Dobrowolne ustąpienie placu pustego pisarzowi Andrzejowi Sadowskiemu (autograf)"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "Sławetny deputowany kraśnicki (1724)", [
    w(318, "1724", "Jan Grymuza", "Deputowany", "Obecny przy deprekacji Jadwigi Śmigurowej przed magistratem"),
])

merge_or_add("Jadwiga", "Śmigurowa", "Śmigurowa, Smigurowa", "Kraśnik", "Uczciwa żona Andrzeja Śmigury przepraszająca magistrat (1724)", [
    w(318, "1724", "Jadwiga Smigurowa", "Przepraszająca", "Uroczysta deprekacja wobec Szymona Stankiewicza z małżonką przed księdzem i burmistrzami"),
])

merge_or_add("Andrzej", "Śmigura", "Śmigura, Smigura", "Kraśnik", "Uczciwy mieszczanin kraśnicki, mąż Jadwigi Śmigurowej (1724)", [
    w(318, "1724", "Andrzej Smigura", "Strona pojednania", "Objęty wzajemnym vadium 5 grzywien w akcie pojednania ze Stankiewiczem"),
])

merge_or_add("Stanisław", "Pyzik", "Pyzik", "Kraśnik", "Uczciwy mieszczanin kraśnicki w sporze spadkowym (1724)", [
    w(319, "1724", "Stanisław Pyzik", "Powód", "Wyrok działowy z małżonką przeciw Stanisławowi Reliankowi po Kazimierzu Relianku"),
])

merge_or_add("Łukasz", "Relianek", "Łukasz Relianek", "Kraśnik", "Brat Stanisława i zmarłego Kazimierza Relianków (1724)", [
    w(319, "1724", "Łukasz Relianek", "Nieobecny brat", "Jego trzecią część ze spadku (zł 12 gr 10) ma przechować brat Stanisław do wyrośnięcia córki zmarłego"),
])

merge_or_add("Kazimierz", "Relianek", "Kazimierz Relianek", "Kraśnik", "Zmarły pierwszy mąż żony Stanisława Pyzika, brat Stanisława i Łukasza (zm. przed 1724)", [
    w(319, "1724", "Kazimierz Relianek", "Zmarły spadkodawca", "Pozostawił dwie beczki szronu (zł 37), zboże i radlicę"),
])

merge_or_add("Sobestyjan", "Madeyczyk", "Madeyczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki protestujący przeciw Kłosowi (1724)", [
    w(319, "1724", "Sobestyan Madeyczyk", "Protestant", "Protestacja przeciw Wojciechowi Kłosowi z małżonką o pobicie chłopców i wyzwiska"),
])

merge_or_add("Wojciech", "Kłos", "Kłos", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o pobicie chłopców (1724)", [
    w(319, "1724", "Woyciech Kłos", "Pozwany", "Protestacja Sobestyjana Madeyczyka o pobicie chłopców w piekarni lub stajni"),
])

merge_or_add("Jan", "Iwanicki", "Iwanicki", "Kraśnik", "Pan podstarości kraśnicki (1724)", [
    w(320, "1724", "Jan Iwanicki", "Instygator inkwizycji", "Inkwizycja o zaginionym świdrze ks. proboszcza u kowala"),
])

merge_or_add("Wojciech", "Skałka", "Skałka", "Kraśnik", "Pracowity świadek podstarościego kraśnickiego (1724)", [
    w(320, "1724", "Woyciech Skałka", "Świadek", "Zeznanie o naprawie koła u kowala Grzesia i rozmowie z Wojciechem Kawką w Modliborzycach"),
])

merge_or_add("Mikołaj", "Koza", "Koza", "Kraśnik", "Pracowity świadek zeznający na pańszczyźnie (1724)", [
    w(320, "1724", "Mikołay Koza", "Świadek", "Zeznanie o rozmowie Łukasza Skałki ze Stanisławem Kawką o żelazie na świder"),
])

merge_or_add("Łukasz", "Skałka", "Łukasz Skałka", "Kraśnik", "Sługa podstarościego kraśnickiego (1724)", [
    w(320, "1724", "Łukasz Skałka", "Sługa / pośrednik", "Pytał Wojciecha/Stanisława Kawkę o zaginiony świder podczas pańszczyzny"),
])

merge_or_add("Walenty", "Bądzko", "Bądzko", "Kraśnik", "Mieszkaniec wzmiankowany w sprawie świdra i żelaza (1724)", [
    w(320, "1724", "Walenty Bądzko", "Informator", "Od niego Mikołaj Koza słyszał o żelazie dla Kawki"),
])

merge_or_add("Stanisław", "Kawka", "Kawka", "Kraśnik", "Mieszczanin kraśnicki podejrzewany w sprawie świdra (1724)", [
    w(320, "1724", "Stanisław Kawka", "Wzmiankowany", "Miał otrzymać żelazo; jego krewny Wojciech Kawka zastał się u kowala"),
])

merge_or_add("Kazimierz", "Bakałarczyk", "Bakałarczyk", "Kraśnik", "Pracowity mieszkaniec dochodzący zdartej sukmany (1724)", [
    w(320, "1724", "Kazimierz Bakałarczyk", "Instygator inkwizycji", "Inkwizycja w sprawie sukmany otaksowanej na zł 9"),
    w(321, "1724", "Kazimierz Bakałarczyk", "Powód", "Zeznanie Wojciecha Dubaja o sukmanie i trzech złotych"),
    w(323, "1724", "Kazimierz Bakałarczyk", "Powód", "Sprawa przeciw Adamowi Płownikowi o zdartą sukmanę (dylacja do św. Bartłomieja)"),
])

merge_or_add("Michał", "Piotrowski", "Piotrowski", "Kraśnik", "Uczciwy 'dziadek' zeznający w sprawie sukmany (1724)", [
    w(320, "1724", "Michał Piotrowski", "Świadek", "Zeznanie o taksacji sukmany na zł 9 w gospodzie u Komita"),
])

merge_or_add("Adam", "Płownik", "Płownik", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o sukmanę (1724)", [
    w(320, "1724", "Adam Płownik", "Sprawca / taksujący", "Zdjął sukmanę z Jana Kudrelika"),
    w(323, "1724", "Adam Płownik", "Pozwany", "Spór z Kazimierzem Bakałarczykiem o zdartą sukmanę (uznaje zł 6 zamiast zł 9)"),
])

merge_or_add("Jan", "Kudrelik", "Kudrelik", "Kraśnik", "Mieszkaniec, z którego zdjęto sukmanę (1724)", [
    w(320, "1724", "Jan Kudrelik", "Wzmiankowany", "Z niego Adam Płownik zdjął sukmanę"),
    w(323, "1724", "Jan Kudrelik", "Wzmiankowany", "Wskazany jako osoba, z której zdjęto sukmanę"),
])

merge_or_add("Wojciech", "Dubay", "Dubay", "Kraśnik", "Uczciwy świadek w sprawie sukmany Bakałarczyka (1724)", [
    w(321, "1724", "Woyciech Dubay", "Świadek", "Zeznanie o 3 złotych w sukmanie"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń, Okon", "Kraśnik", "Sławetny ławnik kraśnicki (1724)", [
    w(321, "1724", "Mikołay Okon", "Manifestant", "Manifestacja o niestawiennictwo Wawrzyńca Lisowskiego"),
])

merge_or_add("Wawrzyniec", "Lisowski", "Lisowski", "Kraśnik", "Uczciwy mieszczanin niestawający na swój własny pozew (1724)", [
    w(321, "1724", "Wawrzyniec Lisowski", "Powód niestawający", "Nie stawił się do sprawy z pozwanym Mikołajem Okoniem"),
])

merge_or_add("Kielman", "Ayzykowicz", "Kielman Ayzykowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika pobity przez Maryannę Bednarkę (1724)", [
    w(321, "1724", "Kielman Ayzykowicz", "Powód", "Sprawa z małżonką przeciw Maryannie Zagoyskiej Bednarce o pobicie w domu własnym i u Pilaszkowicza"),
    w(323, "1724", "Kielman Ayzykowicz", "Powód", "Inkwizycja z zeznaniem Adama Tokarczyka oraz początek wyroku"),
    w(324, "1724", "Kielman Ayzykowicz", "Powód", "Wyrok skazujący Maryannę Bednarkę na więzienie, plagi i zakaz szynkowania u Żydów"),
])

merge_or_add("Maryanna", "Bednarka", "Bednarka, Maryanna Zagoyska Bednarka", "Kraśnik", "Uczciwa mieszczka skazana za pobicie Żydów i szynkowanie u nich (1724)", [
    w(321, "1724", "Maryanna Zagoyska Bednarka", "Pozwana", "Dylacja w sporze z Kielmanem Ayzykowiczem"),
    w(323, "1724", "Maryanna Bednarka", "Pozwana", "Uderzyła Kielmana w gębę w domu Wawrzyńca Pilaszkowicza"),
    w(324, "1724", "Maryanna Bednarka", "Skazana", "Wyrok: 3 dni za kłódkę, 20 dni/plag, przeprosiny oraz vadium 6 grzywien w razie szynkowania u Żydów"),
])

merge_or_add("Mikołaj", "Monczak", "Monczak", "Ostróg (Mazury)", "Pracowity przybysz z Ostroga pobity przez rzemieślników kraśnickich (1724)", [
    w(321, "1724", "Mikołay Monczak", "Protestant / poszkodowany", "Protestacja przeciw Gabryelowi Hendlowi i Janowi Bochnerowi o pobicie na gospodzie"),
    w(322, "1724", "Mikołay Monczak", "Instygator inkwizycji", "Zeznanie Józefa Kowalskiego o awanturze u Pinkwasa z powodu psa Monczaka"),
    w(324, "1724", "Mikołay Monczak", "Powód", "Wyrok przyznający mu zł 6 od Hendla i Bochnera"),
])

merge_or_add("Gabryel", "Hendel", "Hendel", "Kraśnik", "Uczciwy kowal kraśnicki skazany za udział w bójce na gospodzie (1724)", [
    w(321, "1724", "Gabryel Hendel", "Pozwany", "Oskarżony przez Mikołaja Monczaka o napaść na gospodzie"),
    w(322, "1724", "Gabryel Hendel", "Sprawca bójki", "Ścisnął Monczaka za pierś i zamierzył się młotkiem"),
    w(324, "1724", "Gabryel Hendel", "Skazany", "Nakaz zapłaty połowy z zł 6 Mikołajowi Monczakowi"),
])

merge_or_add("Jan", "Bochner", "Bochner", "Kraśnik", "Uczciwy ślusarz kraśnicki skazany za pobicie Mikołaja Monczaka (1724)", [
    w(321, "1724", "Jan Bochner", "Pozwany", "Uderzył Monczaka w gębę ręką na gospodzie"),
    w(322, "1724", "Jan Bochner", "Sprawca bójki", "Skoczył do Monczaka i uderzył go u Pinkwasa"),
    w(324, "1724", "Jan Bochner", "Skazany", "Nakaz zapłaty połowy z zł 6 Mikołajowi Monczakowi"),
])

merge_or_add("Józef", "Kowalski", "Kowalski", "Ostróg / Kraśnik", "Towarzysz Mikołaja Monczaka z Ostroga (1724)", [
    w(322, "1724", "Jozef Kowalski", "Świadek", "Relacja z picia gorzałki i miodu u Pinkwasa oraz bójki z Hendlem i Bochnerem"),
])

merge_or_add("N.", "Dzięgielski", "Dzięgielski", "Kraśnik", "Właściciel posesji w mieście sąsiadującej z placem Potokowicza (1724)", [
    w(322, "1724", "Dzięgielski", "Sąsiad", "Jego miedza graniczyła z pustym placem przekazanym Andrzejowi Sadowskiemu"),
])

merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek w sprawie Kielmana (1724)", [
    w(323, "1724", "Adam Tokarczyk", "Świadek", "Zeznanie o kłótni Maryanny Bednarki z Kielmanem przy piciu trunku"),
])

merge_or_add("Anna", "Bartkówna", "Bartkówna", "Kraśnik", "Mieszczka oczyszczona z pomówienia o ciążę (1724)", [
    w(325, "1724", "Anna Bartkowna", "Oczyszczona z zarzutu", "Zbadana przez mądrą białogłowę i uwolniona bez zarzutu przez urząd"),
])

merge_or_add("Leybuś", "Ayzykowicz", "Leybuś Ayzykowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika pobity czekanikiem (1724)", [
    w(325, "1724", "Leybuś Ayzykowicz", "Poszkodowany", "Obdukcja ran na jagodzie, ręce i dłoni zadanych przez pana Głęboczowskiego"),
])

merge_or_add("J.M. Pan", "Głęboczowski", "Głęboczowski", "Kraśnik / okolica", "Szlachcic (Jegomość Pan) oskarżony o zranienie Leybusia Ayzykowicza (1724)", [
    w(325, "1724", "Głęboczowski", "Obwiniony", "Wskazany w obdukcji ran Leybusia Ayzykowicza"),
])

merge_or_add("Wojciechowa", "Kozina", "Kozina", "Kraśnik", "Uczciwa mieszczka kraśnicka pobita przez młynarkę Brzezinową (1724)", [
    w(325, "1724", "Woyciechowa Kozina", "Protestantka", "Protestacja o pobicie drewnem po plecach i ręce na drodze przed młynem"),
])

merge_or_add("Stanisławowa", "Brzezinowa", "Brzezinowa", "Kraśnik", "Młynarka podmiejska oskarżona o pobicie Wojciechowey Koziny (1724)", [
    w(325, "1724", "Stanisławowa Brzezinowa", "Obwiniona", "Zastąpiła drogę Wojciechowey Kozinie przed młynem i pobiła ją"),
])

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #301-#325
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
    if int(rec["nr_skanu"]) < 301:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part13.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part13.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part13.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 13: {total_tokens}/{total_tokens} (100%).")
