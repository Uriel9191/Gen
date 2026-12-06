#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 16 (skany #376-#400) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part16.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part15.json i main_data_j26_part16.json.
"""

import csv
import json
import re

with open("gen_data_j26_part15.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part16.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1725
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


# --- Aktualizacje i nowe profile z Partii 16 (skany #376-#400, rok 1725) ---

merge_or_add("Szymon", "Stankiewicz", "Stankiewicz, Szymon Stankiewicz", "Kraśnik", "mieszczanin, burmistrz / sędzia miejski", [
    w(376, 1725, "Szymon Stankiewicz", "burmistrz", "przewodniczy sądowi miejskiemu w sprawie Kwasiewicza i sprzedaży pola"),
    w(396, 1725, "Szymon Stankiewicz", "burmistrz", "przewodniczy sądowi i zatwierdza taksę konia"),
])

merge_or_add("Jan", "Kwasiewicz", "Kwasiewicz", "Kraśnik", "cechmistrz cechu szewskiego", [
    w(376, 1725, "Kwasiewicz", "oskarżony / skazany", "skazany na stanie w kunie pod pręgierzem i grzywnę za zniewagę podczas sporu o ołtarze"),
])

merge_or_add("Gabryel", "Hendel", "Hendel", "Kraśnik", "mieszczanin, urzędnik miejski", [
    w(376, 1725, "Hendel", "strona / uczestnik sporu", "wzmiankowany w wyroku przeciw Kwasiewiczowi w sprawie o ołtarze na Boże Ciało"),
])

merge_or_add("Jan", "Bochner", "Bochner", "Kraśnik", "mieszczanin, rajca / ławnik", [
    w(376, 1725, "Bochner", "uczestnik / mieszczanin", "wzmiankowany obok Hendla w sprawie cechmistrza Kwasiewicza"),
])

merge_or_add("Tomasz", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, sprzedawca gruntu", [
    w(376, 1725, "Zdyb", "sprzedawca", "sprzedaje część pola Koprowskiego Mikołajowi Biegajczykowi"),
])

merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(376, 1725, "Tokarczyk", "sąsiad graniczny", "sąsiad sprzedanego pola Koprowskiego (od strony Kazimierza Tokarczyka)"),
    w(395, 1725, "Tokarczyk", "pozwany", "pozwany przez Adama Tokarczyka o granice i część domu"),
])

merge_or_add("Tomasz", "Kępa", "Tomasz Kępa, Kępa", "Kraśnik", "mieszczanin", [
    w(376, 1725, "Tomasz Kępa", "sąsiad graniczny", "sąsiad sprzedanego pola Koprowskiego"),
])

merge_or_add("Mikołaj", "Biegajczyk", "Biegajczyk", "Kraśnik", "mieszczanin, nabywca gruntu", [
    w(376, 1725, "Biegajczyk", "nabywca", "kupuje pole zwane Koprowskie od Tomasza Zdyba"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin, ławnik / sędzia", [
    w(376, 1725, "Wójcik", "sąsiad / strona", "wzmiankowany przy transakcji sprzedaży pola Koprowskiego"),
    w(377, 1725, "Wójcik", "sąsiad / strona", "wzmiankowany przy zapisie na rzecz Stanisława Nowaczyka"),
])

merge_or_add("Jan", "Kępa", "Jan Kępa, Kępa", "Kraśnik", "mieszczanin", [
    w(376, 1725, "Jan Kępa", "sąsiad / świadek", "obecny przy sprzedaży pola Koprowskiego"),
    w(386, 1725, "Jan Kępa", "świadek / obecny", "obecny przy wizji i sprawach na ratuszu"),
])

merge_or_add("Kazimierz", "Stankiewicz", "Kazimierz Stankiewicz, Stankiewicz", "Kraśnik", "mieszczanin, urzędnik", [
    w(377, 1725, "Kazimierz Stankiewicz", "świadek / uczestnik", "wzmiankowany przy rokowaniu i sprawie Mikołaja Okonia"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń", "Kraśnik", "mieszczanin, cechmistrz / urzędnik", [
    w(377, 1725, "Okoń", "strona", "wzmiankowany przy sprawie obrazy czci"),
    w(380, 1725, "Okoń", "powód", "pozywa Jana Potokowicza o pomówienie szwagra względem krowy u Pinkwasa"),
    w(382, 1725, "Okoń", "pozwany", "pozwany wraz z cechem szewskim przez żydówkę Maryankę o dzieciągi/skóry"),
    w(385, 1725, "Okoń", "pozwany", "wzmiankowany przy inkwizycji w sprawie kłótni i długów"),
    w(400, 1725, "Okoń", "świadek / ławnik", "wzmiankowany na końcu księgi z roku 1725"),
])

merge_or_add("Wojciechowa", "Kozina", "Kozina", "Kraśnik", "mieszczka", [
    w(377, 1725, "Kozina", "strona oskarżona o czary", "w sporze z Jancorkową, która wyzywała ją od wiedźm i czarownic"),
])

merge_or_add("Ewa", "Strażniczka", "Strażniczka", "Kraśnik", "mieszczka, żona strażnika", [
    w(377, 1725, "Strażniczka", "świadek", "zeznaje w sprawie kłótni między Koziną a Jancorkową"),
])

merge_or_add("Tomaszowa", "Jancorkowa", "Jancorkowa", "Kraśnik", "mieszczka", [
    w(377, 1725, "Jancorkowa", "oskarżona o zniewagę", "oskarżona o wyzwanie Wojciechowej Koziny od wiedźm i czarownic"),
    w(379, 1725, "Jancorkowa", "strona", "dalszy ciąg sprawy zniewagi z Wojciechem Kozą i żoną"),
])

merge_or_add("N.", "Kudrelikowa", "Kępowa Kudrelikowa, Kudrelikowa", "Kraśnik", "mieszczka", [
    w(377, 1725, "Kępowa Kudrelikowa", "świadek", "wzmiankowana jako Kępowa Kudrelikowa przy sprawie zniewagi"),
])

merge_or_add("Wojciech", "Koza", "Koza", "Kraśnik", "mieszczanin", [
    w(377, 1725, "Koza", "powód", "występuje w obronie żony w sprawie z Jancorkową"),
    w(379, 1725, "Koza", "powód", "kontynuuje sprawę przeciw Jancorkowej"),
    w(386, 1725, "Koza", "ławnik / urzędnik", "wzmiankowany jako ławnik przy sądzie miejskim"),
])

merge_or_add("Stanisław", "Nowaczyk", "Nowaczyk", "Kraśnik", "mieszczanin", [
    w(377, 1725, "Nowaczyk", "strona", "wzmiankowany przy wpisie obok Wojciecha Tokarza"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, wójt / ławnik / sędzia", [
    w(377, 1725, "Tokarz", "sędzia / urzędnik", "zasiada przy sprawie Nowaczyka"),
    w(378, 1725, "Tokarz", "świadek / sędzia", "obecny przy rozpatrywaniu bójki u Szymona Jankowicza"),
    w(389, 1725, "Tokarz", "wójt / urzędnik", "prowadzi wizję szkód z bydła żydowskiego"),
    w(393, 1725, "Tokarz", "wójt / sędzia", "wysłuchuje obdukcji Antoniego Nowackiego i skargi Jana Janickiego"),
    w(395, 1725, "Tokarz", "sędzia / ławnik", "orzeka w sprawie Adama Tokarczyka oraz postrzelenia wołu"),
    w(396, 1725, "Tokarz", "sędzia / ławnik", "obecny przy sądzie burmistrzowsko-wójtowskim"),
])

merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Barankowicz", "strona / świadek", "wzmiankowany na k. 186v"),
])

merge_or_add("Szymon", "Jankowicz", "Szymon Jankowicz, Jankowicz", "Kraśnik", "mieszczanin, gospodarz", [
    w(378, 1725, "Szymon Jankowicz", "gospodarz domu", "w jego domu dochodzi do bójki między winiarzem a mieszczanami"),
])

merge_or_add("Matyjasz", "Rudkowski", "Rudkowski", "Kraśnik", "mieszczanin, ławnik", [
    w(378, 1725, "Rudkowski", "świadek / uczestnik", "wzmiankowany przy sprawie bójki u Szymona Jankowicza"),
])

merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Strzałkowski", "świadek / uczestnik", "obecny przy zajściu u Szymona Jankowicza"),
    w(389, 1725, "Strzałkowski", "poszkodowany", "zgłasza szkodę wyrządzoną przez krowy żydowskie"),
    w(396, 1725, "Strzałkowski", "właściciel konia", "bierze udział w taksacji konia znajdującego się u Eliasza Pinkwasiewicza"),
])

merge_or_add("Antoni", "Sokołowski", "Sokołowski", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Sokołowski", "uczestnik bójki / świadek", "zaangażowany w zajście z winiarzem w domu Jankowicza"),
])

merge_or_add("Jan", "Chudzik", "Chudzik", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Chudzik", "świadek / uczestnik", "wzmiankowany w sprawie bójki u Szymona Jankowicza"),
])

merge_or_add("Józef", "Koszyk", "Koszyk", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Koszyk", "powód", "pozywa Wojciecha Kładkowskiego o sukmanę"),
    w(379, 1725, "Koszyk", "powód", "dalszy ciąg sporu o sukmanę z Kładkowskim"),
])

merge_or_add("Wojciech", "Kładkowski", "Kładkowski", "Kraśnik", "mieszczanin", [
    w(378, 1725, "Kładkowski", "pozwany", "pozwany przez Józefa Koszyka o zatrzymaną sukmanę"),
    w(379, 1725, "Kładkowski", "pozwany", "broni się w sporze z Józefem Koszykiem"),
])

merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "żydówka kraśnicka", [
    w(379, 1725, "Maryanka", "powódka", "wchodzi w spór z Matyjaszem Krugiem"),
    w(380, 1725, "Maryanka", "powódka", "występuje w sprawie przeciw Matyjaszowi Krugowi i Matyjaszowi Zagoyskiemu"),
    w(382, 1725, "Maryanka", "powódka", "uzyskuje dekret przeciw Mikołajowi Okoniowi i cechowi szewskiemu o dzieciągi/skóry"),
    w(385, 1725, "Maryanka", "powódka", "prowadzi inkwizycję przeciw winiarzowi Matyjaszowi Krugowi"),
])

merge_or_add("Matyjasz", "Krug", "Krug", "Kraśnik", "winiarz / mieszczanin", [
    w(379, 1725, "Krug", "pozwany", "w sporze z Maryanką"),
    w(380, 1725, "Krug", "pozwany", "pozwany przez żydówkę Lochlę oraz Maryankę"),
    w(384, 1725, "Krug", "pozwany", "przedmiot zeznań świadków w sprawie przeciw Maryance"),
    w(385, 1725, "Krug", "pozwany", "oskarżony w inkwizycji żydówki Maryanki"),
])

merge_or_add("Niewierna", "Lochla", "Lochla", "Kraśnik", "żydówka kraśnicka", [
    w(380, 1725, "Lochla", "powódka", "pozywa Matyjasza Kruga"),
])

merge_or_add("Matyjasz", "Zagoyski", "Zagoyski", "Kraśnik", "mieszczanin (alias Koczon)", [
    w(380, 1725, "Zagoyski", "pozwany", "pozwany przez Maryankę"),
])

merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(380, 1725, "Potokowicz", "pozwany", "pozwany przez Mikołaja Okonia o pomówienie szwagra w sprawie krowy Pinkwasa"),
])

merge_or_add("J.M. Pan Jan", "Janicki", "Janicki", "Kraśnik", "podleśniczy kraśnicki, szlachcic", [
    w(381, 1725, "Janicki", "powód", "pozywa Bartłomiejową Antonikową o dzbanek z jego domu"),
    w(383, 1725, "Janicki", "powód", "dalszy ciąg sprawy o dzbanek (świadectwo Anny Hapaliowej)"),
    w(393, 1725, "Janicki", "powód / strona", "spór z Michałem Grządką"),
    w(394, 1725, "Janicki", "strona komplanacji", "zawiera ugodę (komplanację) z Michałem Grządką"),
])

merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, świadek / ławnik", [
    w(381, 1725, "Zdyb", "świadek", "zeznaje w sprawie Jana Janickiego z Antonikową"),
    w(385, 1725, "Zdyb", "świadek", "zeznaje w inkwizycji Maryanki przeciw Matyjaszowi Krugowi"),
])

merge_or_add("N.", "Antonikowa", "Antonikowa", "Kraśnik", "mieszczka, żona Bartłomieja", [
    w(381, 1725, "Antonikowa", "pozwana", "pozwana przez podleśniczego Jana Janickiego o dzbanek"),
    w(383, 1725, "Antonikowa", "pozwana", "dalszy ciąg sprawy o dzbanek"),
])

merge_or_add("Stanisław", "Sępik", "Sępik", "Słodków / Kraśnik", "mieszkaniec Słodkowa", [
    w(381, 1725, "Sępik", "poszkodowany", "zgłasza pobicie przez Kazimierza Łysaka"),
    w(382, 1725, "Sępik", "powód", "występuje przeciw Kazimierzowi Łysakowi za pobicie"),
    w(383, 1725, "Sępik", "strona komplanacji", "zawiera komplanację z Kazimierzem Łysakiem w sprawie pobicia"),
])

merge_or_add("Jan", "Hayduk", "Hayduk", "Kraśnik", "mieszczanin, świadek", [
    w(381, 1725, "Hayduk", "świadek", "wzmiankowany przy sprawie Stanisława Sępika"),
])

merge_or_add("Stach", "Sępik", "Stach Sępik, Sępik", "Kraśnik / Słodków", "mieszkaniec / krewny Stanisława Sępika", [
    w(381, 1725, "Stach Sępik", "świadek / uczestnik", "wzmiankowany na k. 188r w sprawie Sępika"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin, ławnik", [
    w(382, 1725, "Grymuza", "ławnik / urzędnik", "wzmiankowany na k. 188v"),
])

merge_or_add("Kazimierz", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(382, 1725, "Łysak", "pozwany", "pozwany o pobicie Stanisława Sępika ze Słodkowa"),
    w(383, 1725, "Łysak", "strona komplanacji", "zawiera komplanację ze Stanisławem Sępikiem"),
])

merge_or_add("Józef", "Kowalski", "Kowalski", "Kraśnik", "mieszczanin", [
    w(383, 1725, "Kowalski", "świadek / uczestnik", "wzmiankowany na k. 189r"),
])

merge_or_add("Szymon", "Gąsiorek", "Gąsiorek", "Kraśnik", "mieszczanin", [
    w(383, 1725, "Gąsiorek", "świadek / uczestnik", "wzmiankowany na k. 189r"),
])

merge_or_add("Anna", "Hapaliowa", "Hapaliowa, Hapalicha", "Kraśnik", "mieszczka", [
    w(383, 1725, "Hapaliowa", "świadek", "zeznaje w sprawie Jana Janickiego i Bartłomiejowej Antonikowej"),
    w(385, 1725, "Hapalicha", "kwitowana", "otrzymuje kwitację od ks. przeora Sebastyjana Korzennego"),
])

merge_or_add("Wawrzyniec", "Kowalik", "Kowalik", "Kraśnik", "mieszczanin (zm. przed 1725)", [
    w(383, 1725, "Kowalik", "były właściciel", "po nim pozostał ogródek kowalikowski poddany taksacji"),
])

merge_or_add("(rodzina)", "Korczyków", "Korczyków", "Kraśnik", "rodzina mieszczańska", [
    w(383, 1725, "Korczyków", "właściciele gruntu", "wzmiankowany ogródek kowalikowski i Korczyków w taksacji miejskiej"),
])

merge_or_add("Jakub", "Zysk", "Zysk", "Kraśnik", "mieszczanin, wójt / urzędnik miejski", [
    w(383, 1725, "Zysk", "taksator / urzędnik", "bierze udział w taksacji ogródka kowalikowskiego"),
    w(385, 1725, "Zysk", "urzędnik miejski", "obecny przy inkwizycji i sprawach sądowych"),
    w(386, 1725, "Zysk", "urzędnik / świadek", "uczestniczy w wizji szkód i sprawach miejskich"),
    w(387, 1725, "Zysk", "urzędnik miejski", "uczestniczy w czynnościach intromisji"),
    w(389, 1725, "Zysk", "taksator / urzędnik", "bierze udział w wizji szkód z bydła żydowskiego"),
    w(393, 1725, "Zysk", "sędzia / urzędnik", "obecny przy obdukcjach i skardze Janickiego"),
    w(394, 1725, "Zysk", "sędzia / urzędnik", "zatwierdza komplanację Janickiego z Grządką"),
    w(395, 1725, "Zysk", "sędzia / urzędnik", "obecny przy sądzie w sprawie Tokarczyków i postrzelenia wołu"),
    w(396, 1725, "Zysk", "sędzia / urzędnik", "zasiada przy taksacji konia i sprawie szkód od wojska"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "mieszczanin, pisarz / urzędnik miejski", [
    w(383, 1725, "Sadowski", "taksator / urzędnik", "bierze udział w taksacji ogródka kowalikowskiego"),
    w(385, 1725, "Sadowski", "pisarz / urzędnik", "obecny przy czynnościach sądowych na k. 190r"),
    w(388, 1725, "Sadowski", "pisarz / urzędnik", "notuje kontrakt o chałupę i ogród między Koszykowiczem a Barankowiczem"),
    w(393, 1725, "Sadowski", "pisarz / urzędnik", "zapisuje obdukcje i skargę Jana Janickiego"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(383, 1725, "Biegaj", "taksator / sąsiad", "uczestniczy w taksacji ogródka kowalikowskiego"),
    w(391, 1725, "Biegaj", "świadek / ławnik", "występuje przy inkwizycji Peronka przeciw Kawce"),
])

merge_or_add("Jan", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin", [
    w(383, 1725, "Cwoka", "taksator / sąsiad", "uczestniczy w taksacji ogródka kowalikowskiego"),
])

merge_or_add("Jędrzejowa", "Bogacina", "Bogacina", "Kraśnik", "mieszczka, wdowa po Jędrzeju", [
    w(384, 1725, "Bogacina", "strona działu spadkowego", "dokonuje działu majątkowego z Janem Kaganem"),
    w(389, 1725, "Bogacina", "strona", "wzmiankowana w sporze z Janem Kaganem i Maryanną Nowakową"),
    w(390, 1725, "Bogacina", "strona", "dalszy ciąg rozliczeń z Janem Kaganem i Maryanną Nowakową"),
])

merge_or_add("Jakub", "Kagan", "Kagan", "Kraśnik", "mieszczanin", [
    w(384, 1725, "Kagan", "strona / spadkobierca", "uczestniczy w dziale majątkowym z Jędrzejową Bogaciną"),
])

merge_or_add("Jan", "Kagan", "Jan Kagan, Kagan", "Kraśnik", "mieszczanin", [
    w(384, 1725, "Jan Kagan", "strona działu spadkowego", "rozlicza spadek z Jędrzejową Bogaciną"),
    w(389, 1725, "Jan Kagan", "strona", "uczestniczy w sprawie z Bogaciną i Maryanną Nowakową"),
    w(390, 1725, "Jan Kagan", "strona", "rozlicza się z Bogaciną i Nowakową"),
])

merge_or_add("Maryanna", "Nowakowa", "Maryanna, Nowakowa", "Kraśnik", "mieszczka", [
    w(384, 1725, "Maryanna", "strona działu spadkowego", "uczestniczka działu majątkowego Kagana i Bogaciny"),
    w(389, 1725, "Nowakowa", "strona", "występuje obok Bogaciny i Jana Kagana"),
    w(390, 1725, "Nowakowa", "strona", "uczestniczy w sprawie z Janem Kaganem i Bogaciną"),
])

merge_or_add("Józef", "Godowski", "Godowski", "Kraśnik", "mieszczanin, świadek", [
    w(384, 1725, "Godowski", "świadek", "zeznaje w inkwizycji przeciw winiarzowi Matyjaszowi Krugowi"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(384, 1725, "Barankowicz", "świadek / uczestnik", "wzmiankowany na k. 189v"),
    w(388, 1725, "Barankowicz", "strona kontraktu", "w sporze z Matyjaszem Koszykowiczem o chałupę i ogród (apelacja do ekonoma)"),
    w(389, 1725, "Barankowicz", "strona kontraktu", "dalszy ciąg sporu o chałupę i ogród z Koszykowiczem"),
])

merge_or_add("Andrzej", "Boguta", "Boguta", "Kraśnik", "mieszczanin, świadek", [
    w(384, 1725, "Boguta", "świadek", "zeznaje w inkwizycji przeciw Matyjaszowi Krugowi"),
])

merge_or_add("Ks. Sebastyjan", "Korzenny", "Korzenny", "Kraśnik", "przeor konwentu kraśnickiego (kanonicy regularni)", [
    w(385, 1725, "Korzenny", "wystawca kwitu (autograf)", "własnoręcznym podpisem kwituje Annę Hapalichę"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "mieszczanin", [
    w(385, 1725, "Pilaszkowicz", "świadek", "wzmiankowany przy kwitacji Hapalichy"),
])

merge_or_add("Wojciech", "Choyko", "Choyko", "Kraśnik", "mieszczanin", [
    w(385, 1725, "Choyko", "strona / uczestnik", "wzmiankowany przy sprawie kwitu dla Hapalichy"),
])

merge_or_add("Maryna", "Wujakówna", "Wujakówna", "Kraśnik", "mieszczka", [
    w(385, 1725, "Wujakówna", "świadek / strona", "wzmiankowana przy wpisie dotyczącym Hapalichy"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin, ławnik / taksator", [
    w(385, 1725, "Relianek", "urzędnik / świadek", "wzmiankowany na k. 190r"),
    w(386, 1725, "Relianek", "taksator / ławnik", "przeprowadza wizję szkód miejskich"),
    w(389, 1725, "Relianek", "taksator / ławnik", "bierze udział w wizji szkód z bydła żydowskiego"),
    w(390, 1725, "Relianek", "ławnik / urzędnik", "wysłuchuje zeznań w sprawie Peronka przeciw Kawce"),
    w(391, 1725, "Relianek", "ławnik / urzędnik", "wysłuchuje dalszych zeznań i obdukcji na k. 193r"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin, wójt / burmistrz / ławnik", [
    w(386, 1725, "Jardzyk", "urzędnik sądowy", "zasiada przy wizjach i sprawach miejskich na k. 190v"),
    w(399, 1725, "Jardzyk", "urzędnik sądowy", "zasiada przy sądzie na k. 197r"),
])

merge_or_add("Tomasz", "Cetla", "Cetla", "Kraśnik", "mieszczanin", [
    w(386, 1725, "Cetla", "świadek / uczestnik", "wzmiankowany na k. 190v"),
    w(392, 1725, "Cetla", "powód", "występuje w sprawie przeciw Józefowi Zdybowi"),
])

merge_or_add("Adam", "Płownik", "Płownik", "Kraśnik", "mieszczanin", [
    w(386, 1725, "Płownik", "świadek / uczestnik", "wzmiankowany na k. 190v"),
    w(392, 1725, "Płownik", "świadek / obecny", "wzmiankowany przy obdukcji i sprawach na k. 193v"),
])

merge_or_add("Szymon", "Rymarz", "Rymarz", "Kraśnik", "mieszczanin, rymarz", [
    w(386, 1725, "Rymarz", "świadek / uczestnik", "wzmiankowany na k. 190v"),
])

merge_or_add("Maryjanka", "Ciołek", "Ciołek", "Kraśnik", "mieszczka", [
    w(386, 1725, "Ciołek", "poszkodowana / strona bójki", "uczestniczy w bójce z Marcinem Kozą w domu Zorucha"),
    w(387, 1725, "Ciołek", "strona", "dalszy ciąg sprawy bójki u Zorucha"),
])

merge_or_add("Marcin", "Koza", "Marcin Koza, Koza", "Kraśnik", "mieszczanin", [
    w(386, 1725, "Marcin Koza", "strona bójki", "uczestniczy w bójce z Maryjanką Ciołek u Zorucha"),
    w(387, 1725, "Marcin Koza", "strona bójki", "wzmiankowany w zeznaniach z zajścia u Zorucha"),
])

merge_or_add("Niewierny", "Zoruch", "Zoruch", "Kraśnik", "żyd kraśnicki, gospodarz / szynkarz", [
    w(386, 1725, "Zoruch", "gospodarz miejsca zajścia", "w jego domu dochodzi do bójki Maryjanki Ciołek z Marcinem Kozą"),
    w(387, 1725, "Zoruch", "gospodarz", "wzmiankowany w zeznaniach o bójce"),
])

merge_or_add("Sobestyjan", "Legnymek", "Legnymek", "Kraśnik", "mieszczanin, świadek", [
    w(386, 1725, "Legnymek", "świadek", "zeznaje w sprawie bójki u Zorucha"),
])

merge_or_add("Stanisław", "Wypyszek", "Wypyszek", "Kraśnik", "mieszczanin, świadek", [
    w(387, 1725, "Wypyszek", "świadek", "zeznaje w sprawie bójki między Maryjanką Ciołek a Marcinem Kozą"),
])

merge_or_add("Sobestyjan", "Augustyn", "Augustyn", "Kraśnik", "mieszczanin, świadek", [
    w(387, 1725, "Augustyn", "świadek", "zeznaje w sprawie bójki u Zorucha"),
])

merge_or_add("Walenty", "Secyga", "Secyga", "Kraśnik", "mieszczanin, świadek", [
    w(387, 1725, "Secyga", "świadek", "zeznaje w sprawie bójki u Zorucha"),
])

merge_or_add("Jakub", "Bagaż", "Bagaż", "Kraśnik", "mieszczanin", [
    w(387, 1725, "Bagaż", "powód", "występuje w sprawie przeciw pasierbicy Szymonowej Madeyczykowej"),
])

merge_or_add("Szymonowa", "Madeyczykowa", "Madeyczykowa", "Kraśnik", "mieszczka, pasierbica Jakuba Bagaża", [
    w(387, 1725, "Madeyczykowa", "pozwana", "pozwana przez ojczyma Jakuba Bagaża"),
])

merge_or_add("Anna", "Macałowa", "Macałowa", "Kraśnik", "mieszczka", [
    w(387, 1725, "Macałowa", "nabywca / intromitowana", "otrzymuje powtórną intromisję na ogród Gabrysiowski"),
])

merge_or_add("Antoni", "Mrozowski", "Mrozowski", "Kraśnik", "mieszczanin, urzędnik / pisarz", [
    w(387, 1725, "Mrozowski", "urzędnik", "obecny przy intromisji Anny Macałowej na ogród Gabrysiowski"),
])

merge_or_add("Kazimierz", "Chmurowicz", "Chmurowicz", "Kraśnik", "mieszczanin, woźny / sługa miejski", [
    w(387, 1725, "Chmurowicz", "woźny / świadek intromisji", "asystuje przy intromisji Anny Macałowej"),
])

merge_or_add("Matyjasz", "Maruszczyk", "Maruszczyk", "Kraśnik", "mieszczanin", [
    w(388, 1725, "Maruszczyk", "strona / opiekun chłopca", "zgłasza obdukcję pobitego chłopca przeciw Stanisławowi Bzdzikowi"),
])

merge_or_add("Stanisław", "Bzdzik", "Bzdzik", "Kraśnik", "mieszczanin", [
    w(388, 1725, "Bzdzik", "pozwany", "pozwany o pobicie chłopca w sprawie Matyjasza Maruszczyka"),
])

merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(388, 1725, "Koszykowicz", "strona kontraktu", "spiera się z Janem Barankowiczem o chałupę i ogród (apelacja do ekonoma)"),
    w(389, 1725, "Koszykowicz", "strona kontraktu", "dalszy ciąg sporu z Janem Barankowiczem"),
    w(397, 1725, "Koszykowicz", "powód", "skarży Antoniową Wdowę o zerwane zaręczyny i zwrot zadatku/wydatków"),
    w(398, 1725, "Koszykowicz", "powód", "kontynuuje sprawę o zerwane zaręczyny z Antoniową Wdową i Maryanną Koszykowiczową"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "mieszczanin, urzędnik miejski", [
    w(388, 1725, "Wilczyński", "sędzia / urzędnik", "obecny przy rozpatrywaniu apelacji do ekonoma w sprawie Koszykowicza"),
    w(396, 1725, "Wilczyński", "sędzia / ławnik", "zasiada w sądzie miejskim przy sprawie Pinkwasiewicza i Szkód od wojska"),
])

merge_or_add("Bartosz", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(389, 1725, "Rymarczyk", "poszkodowany", "zgłasza szkodę wyrządzoną na gruncie przez krowy żydowskie"),
])

merge_or_add("Andrzej", "Peronek", "Peronek", "Kraśnik", "mieszczanin", [
    w(390, 1725, "Peronek", "powód", "prowadzi inkwizycję przeciw Wojciechowi Kawce"),
    w(391, 1725, "Peronek", "powód", "kontynuuje inkwizycję przeciw Wojciechowi Kawce"),
    w(395, 1725, "Peronek", "powód / uczestnik", "występuje wraz z Jakubem Trojczakiem przeciw Mikołajowi Szymko"),
])

merge_or_add("Jan", "Kędziora", "Kędziora", "Kraśnik", "mieszczanin, świadek", [
    w(390, 1725, "Kędziora", "świadek", "zeznaje w sprawie Andrzeja Peronka przeciw Wojciechowi Kawce"),
])

merge_or_add("Wojciech", "Kawka", "Kawka", "Kraśnik", "mieszczanin", [
    w(390, 1725, "Kawka", "pozwany", "pozwany przez Andrzeja Peronka"),
    w(391, 1725, "Kawka", "pozwany", "przedmiot dalszych zeznań świadków w sprawie Peronka"),
])

merge_or_add("Mikołaj", "Koza", "Koza", "Kraśnik", "mieszczanin, świadek", [
    w(390, 1725, "Koza", "świadek", "zeznaje w sprawie Peronka przeciw Kawce"),
])

merge_or_add("Janowa", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(391, 1725, "Kępina", "świadek / strona", "wzmiankowana na k. 193r przed obdukcją Maryny Kamykowskiej"),
])

merge_or_add("Maryna", "Kamykowska", "Kamykowska", "Kraśnik", "mieszczka", [
    w(391, 1725, "Kamykowska", "poszkodowana", "składa obdukcję na ratuszu kraśnickim"),
])

merge_or_add("Jakub", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(391, 1725, "Trojczak", "świadek", "zeznaje w sprawie Andrzeja Peronka przeciw Wojciechowi Kawce"),
    w(396, 1725, "Trojczak", "powód", "występuje z Andrzejem Peronkiem przeciw Mikołajowi Szymko"),
])

merge_or_add("J.M. Pan", "Starowski", "Starowski", "Brzozówka / Kraśnik", "szlachcic, posesor / sąsiad", [
    w(391, 1725, "Starowski", "wzmiankowany / sąsiad", "wzmiankowany w zeznaniach w sprawie Peronka przeciw Kawce"),
    w(395, 1725, "Starowski", "pozwany / sprawca szkody", "oskarżony przez Matyjasza Cwokę o postrzelenie wołu"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "mieszczanin", [
    w(392, 1725, "Kępa", "świadek / uczestnik", "wzmiankowany przy sporze Antoniego Nowackiego"),
    w(398, 1725, "Kępa", "świadek / ławnik", "obecny przy sprawie zerwanych zaręczyn Koszykowicza"),
])

merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "mieszczanin", [
    w(392, 1725, "Nowacki", "strona", "wzmiankowany na k. 193v"),
    w(393, 1725, "Nowacki", "poszkodowany", "zgłasza obdukcję pobicia przeciw Kazimierzowi Bzdzikowi"),
])

merge_or_add("Józef", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(392, 1725, "Zdyb", "pozwany", "pozwany przez Tomasza Cetlę"),
])

merge_or_add("Wojciech", "Dubay", "Dubay", "Kraśnik", "mieszczanin", [
    w(392, 1725, "Dubay", "świadek / uczestnik", "wzmiankowany na k. 193v"),
])

merge_or_add("Szymon", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin (Szymon Wiatrek)", [
    w(392, 1725, "Wiatr", "świadek / uczestnik", "wzmiankowany jako Szymon Wiatrek na k. 193v"),
])

merge_or_add("Laybuś", "Szmulowicz", "Laybuś Szmulowicz, Szmulowicz", "Kraśnik", "żyd kraśnicki", [
    w(392, 1725, "Laybuś Szmulowicz", "poszkodowany", "poddany obdukcji chirurgicznej (flajtruk) po pobiciu wraz z zięciem Markiem"),
])

merge_or_add("Niewierny", "Marek", "Marek", "Kraśnik", "żyd kraśnicki, zięć Laybusia Szmulowicza", [
    w(392, 1725, "Marek", "poszkodowany", "poddany obdukcji chirurgicznej wraz z teściem Laybusiem Szmulowiczem"),
])

merge_or_add("Kazimierz", "Bzdzik", "Bzdzik", "Kraśnik", "mieszczanin", [
    w(393, 1725, "Bzdzik", "pozwany", "oskarżony w obdukcji Antoniego Nowackiego"),
])

merge_or_add("Michał", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(393, 1725, "Grządka", "pozwany", "w sporze z podleśniczym Janem Janickim"),
    w(394, 1725, "Grządka", "strona komplanacji", "zawiera komplanację z Janem Janickim"),
])

merge_or_add("Andrzej", "Pełka", "Pełka", "Kraśnik", "mieszczanin", [
    w(394, 1725, "Pełka", "świadek / pośrednik", "obecny przy komplanacji Jana Janickiego z Michałem Grządką"),
])

merge_or_add("Józef", "Jeżowski", "Jeżowski", "Kraśnik / okolica", "szlachcic (Szlachetny)", [
    w(394, 1725, "Jeżowski", "protestujący", "składa protestację przeciw Tomaszowi Tyrawskiemu"),
])

merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik / okolica", "szlachcic / pozwany", [
    w(394, 1725, "Tyrawski", "pozwany w protestacji", "przedmiot protestacji szlachetnego Józefa Jeżowskiego"),
])

merge_or_add("Agnieszka", "Kotlarzowa", "Kotlarzowa", "Kraśnik", "mieszczka", [
    w(394, 1725, "Kotlarzowa", "przysięgająca", "składa przysięgę przed sądem miejskim"),
])

merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(395, 1725, "Tokarczyk", "powód", "uzyskuje dekret w sprawie przeciw Kazimierzowi Tokarczykowi"),
])

merge_or_add("Matyjasz", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin", [
    w(395, 1725, "Cwoka", "poszkodowany", "skarży Starowskiego o postrzelenie wołu"),
])

merge_or_add("Mikołaj", "Szymko", "Szymko", "Kraśnik", "mieszczanin", [
    w(395, 1725, "Szymko", "pozwany", "w sporze z Andrzejem Peronkiem"),
    w(396, 1725, "Szymko", "pozwany", "pozwany przez Andrzeja Peronka i Jakuba Trojczaka"),
])

merge_or_add("Eliasz", "Pinkwasiewicz", "Eliasz Pinkwasiewicz, Pinkwasiewicz", "Kraśnik", "żyd kraśnicki", [
    w(396, 1725, "Eliasz Pinkwasiewicz", "posiadacz konia", "w sprawie taksacji konia Benedykta Strzałkowskiego znajdującego się u niego"),
])

merge_or_add("Mikołaj", "Przypad", "Przypad", "Kraśnik", "mieszczanin", [
    w(396, 1725, "Przypad", "poszkodowany", "zgłasza szkodę wyrządzoną na soli ruskiej przez konie Rotmistrza"),
])

merge_or_add("(nieznany z imienia)", "Rotmistrz", "Rotmistrz", "Kraśnik / wojsko", "rotmistrz wojskowy", [
    w(396, 1725, "Rotmistrz", "właściciel koni", "jego konie wyrządziły szkodę w soli ruskiej Mikołaja Przypada"),
])

merge_or_add("Moszek", "Szmulowicz", "Moszek Szmulowicz, Szmulowicz", "Kraśnik", "żyd kraśnicki, arendarz", [
    w(396, 1725, "Moszek Szmulowicz", "poszkodowany", "zgłasza rabunek na sobie i wskazuje na Pawła Wiatra"),
    w(397, 1725, "Moszek Szmulowicz", "powód", "dalszy ciąg sprawy rabunku przeciw Pawłowi Wiatrowi"),
])

merge_or_add("J.M. Pan", "Linowski", "Linowski", "Kraśnik / okolica", "szlachcic, urzędnik / ekonom", [
    w(396, 1725, "Linowski", "wzmiankowany / zwierzchnik", "wzmiankowany w sprawie rabunku na arendarzu Moszku Szmulowiczu"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin", [
    w(396, 1725, "Wiatr", "oskarżony o rabunek", "pozwany przez arendarza Moszka Szmulowicza"),
    w(397, 1725, "Wiatr", "oskarżony", "dalszy ciąg sprawy o rabunek na arendarzu"),
])

merge_or_add("N.", "Antoniowa Wdowa", "Antoniowa Wdowa", "Kraśnik", "mieszczka, wdowa", [
    w(397, 1725, "Antoniowa Wdowa", "pozwana", "pozwana przez Matyjasza Koszykowicza o zerwane zaręczyny"),
    w(398, 1725, "Antoniowa Wdowa", "pozwana", "dalszy ciąg sporu o zerwane zaręczyny i zwrot kosztów"),
])

merge_or_add("Kazimierz", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin, cechmistrz / członek cechu", [
    w(397, 1725, "Stachowicz", "świadek / uczestnik", "wzmiankowany na k. 196r"),
    w(399, 1725, "Stachowicz", "powód", "występuje przeciw Andrzejowi Jankowiczowi w sprawie cechowej i wosku do ołtarza św. Antoniego"),
    w(400, 1725, "Stachowicz", "powód", "uzyskuje dekret w sprawie z Andrzejem Jankowiczem"),
])

merge_or_add("Andrzej", "Wiśniowski", "Wiśniowski", "Kraśnik", "mieszczanin", [
    w(397, 1725, "Wiśniowski", "świadek / uczestnik", "wzmiankowany na k. 196r"),
])

merge_or_add("Wojciechowa", "Czosnkowiczowa", "Czosnkowiczowa", "Kraśnik", "mieszczka", [
    w(398, 1725, "Czosnkowiczowa", "świadek / strona", "występuje w sprawie zerwanych zaręczyn Koszykowicza"),
])

merge_or_add("Maryanna", "Koszykowiczowa", "Koszykowiczowa", "Kraśnik", "mieszczka", [
    w(398, 1725, "Koszykowiczowa", "strona / świadek", "wzmiankowana w sprawie zerwanych zaręczyn Matyjasza Koszykowicza"),
])

merge_or_add("Wojciech", "Potyrny", "Potyrny", "Kraśnik", "mieszczanin", [
    w(399, 1725, "Potyrny", "strona / świadek", "wzmiankowany na k. 197r"),
])

merge_or_add("Szymon", "Łabęcki", "Szymon Łabęcki, Łabęcki", "Kraśnik", "mieszczanin", [
    w(399, 1725, "Szymon Łabęcki", "świadek / uczestnik", "wzmiankowany na k. 197r"),
])

merge_or_add("Andrzej", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin, członek cechu", [
    w(399, 1725, "Jankowicz", "pozwany", "pozwany przez Kazimierza Stachowicza w sprawie cechowej o wosk do ołtarza św. Antoniego"),
    w(400, 1725, "Jankowicz", "pozwany", "rozlicza się w sprawie z Kazimierzem Stachowiczem"),
])

merge_or_add("Jędrzej", "Moskalik", "Moskalik", "Kraśnik", "mieszczanin", [
    w(399, 1725, "Moskalik", "powód / wierzyciel", "występuje przeciw żydowi Eliaszowi Koplikowi"),
])

merge_or_add("Eliasz", "Koplik", "Eliasz Koplik, Koplik", "Kraśnik", "żyd kraśnicki", [
    w(399, 1725, "Eliasz Koplik", "pozwany / dłużnik", "pozwany przez Jędrzeja Moskalika"),
])

merge_or_add("N.", "Wolakowa Wdowa", "Wolakowa Wdowa", "Kraśnik", "mieszczka, wdowa", [
    w(400, 1725, "Wolakowa Wdowa", "powódka", "występuje w sprawie przeciw Marcinowi Zdybowi"),
])

merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(400, 1725, "Zdyb", "pozwany", "pozwany przez Wolakową Wdowę"),
])

merge_or_add("Jan", "Sępik", "Sępik", "Kraśnik", "mieszczanin", [
    w(400, 1725, "Sępik", "świadek / uczestnik", "wzmiankowany na k. 197v"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 16 (skany >= 376)
for idx, p in enumerate(gen_data, start=1):
    p["lp"] = idx

known_vocab = set()
for p in gen_data:
    for w_item in p.get("wystapienia", []):
        z = (w_item.get("zapis_zrodlowy") or "").strip()
        if z:
            known_vocab.add(z)
            known_vocab.add(z.rstrip("?"))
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
    if int(rec["nr_skanu"]) < 376:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part16.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part16.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part16.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 16: {total_tokens}/{total_tokens} (100%).")
