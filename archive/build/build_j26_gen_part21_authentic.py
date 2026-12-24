#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 21 (skany #501-#525) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part21.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part20.json i main_data_j26_part21.json.
"""

import csv
import json
import re

with open("gen_data_j26_part20.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part21.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1727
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


# --- Aktualizacje i nowe profile z Partii 21 (skany #501-#525, rok 1727) ---

merge_or_add("Lewko", "Szymonowicz", "Lewko Szymonowicz", "Kraśnik", "żyd kraśnicki", [
    w(501, 1727, "Lewko Szymonowicz", "powód / protestujący", "spis zaginionej odzieży i protestacja przeciw Mosynowi o kaczkę"),
])

merge_or_add("J.M. Pan", "Wierzbicki", "Wierzbicki", "Kraśnik / okolica", "szlachcic", [
    w(501, 1727, "Wierzbicki", "właściciel pasa", "od niego pochodził pas za 16 zł w depozycie żydowskim"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "mieszczanin, pisarz miejski", [
    w(501, 1727, "Sadowski", "powód / sukcesor", "prowadzi inkwizycję o plac ze sklepami po Grzegorzu Foxie"),
    w(503, 1727, "Sadowski", "pisarz / deputat", "przeprowadza wizję szkód w zbożu przed św. Wawrzyńcem 1727"),
    w(508, 1727, "Sadowski", "pisarz miejski", "obecny przy intromisji ogrodu Jana Grymuzy"),
])

merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik / okolica", "szlachcic / mieszczanin", [
    w(501, 1727, "Tyrawski", "powód / sukcesor", "występuje z Andrzejem Sadowskim jako sukcesor Stanisława Tyrawskiego i Grzegorza Foxa"),
    w(525, 1727, "Tyrawski", "pozwany / skazany", "skazany na zapłatę 166 zł Ozyjaszowi Moszkowiczowi za wywiezienie żyda winiarza i straty w zbożu"),
])

merge_or_add("Stanisław", "Tyrawski", "Tyrawski", "Kraśnik", "mieszczanin (zm. przed 1727, ojciec Tomasza)", [
    w(501, 1727, "Tyrawski", "zmarły ojciec", "wzmiankowany w inkwizycji sukcesorów placu po Grzegorzu Foxie"),
])

merge_or_add("Grzegorz", "Fox", "Fox", "Kraśnik", "mieszczanin (zm. przed 1727, dziad sukcesorów)", [
    w(501, 1727, "Fox", "zmarły dziad / właściciel placu", "po nim pozostał plac ze sklepami (Wielki sklep i mały sklepik murowany)"),
])

merge_or_add("Wawrzyniec", "Kozieł", "Kozieł", "Kraśnik", "mieszczanin, świadek", [
    w(501, 1727, "Kozieł", "świadek", "zeznaje o sklepach na placu Foxowskim"),
])

merge_or_add("Jan", "Kowalik", "Kowalik", "Kraśnik", "mieszczanin", [
    w(501, 1727, "Kowalik", "świadek", "potwierdza zeznanie Wawrzyńca Kozła o placu Foxowskim"),
    w(517, 1727, "Kowalik", "obwiniony", "obwiniony w obdukcji Jakuba Kucharza o uderzenie siekierą w głowę"),
])

merge_or_add("Niewierny", "Mosyn", "Mosyn?", "Kraśnik", "żyd kraśnicki", [
    w(501, 1727, "Mosyn?", "oskarżony w protestacji", "oskarżony przez Lewka Szymonowicza o zatrzymanie kaczki"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(502, 1727, "Barankowicz", "kwitowany", "otrzymuje kwitację z chałupy i gruntu od Matyjasza Koszykowicza"),
])

merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(502, 1727, "Koszykowicz", "kwitujący (autograf)", "kwituje Jana Barankowicza i podpisuje się własnoręcznie"),
])

merge_or_add("Kazimierz", "Solicki", "Solicki", "Kraśnik / okolica", "szlachcic", [
    w(502, 1727, "Solicki", "protestujący", "protestuje przeciw Mendlowi Abramowiczowi o pobicie i wyciągnięcie pistoletów"),
])

merge_or_add("Mendel", "Abramowicz", "Mendel Abramowicz", "Kraśnik", "żyd kraśnicki, rzeźnik", [
    w(502, 1727, "Mendel Abramowicz", "oskarżony w protestacji", "oskarżony przez Kazimierza Solickiego o napaść i pobicie na rynku"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(503, 1727, "Biegaj", "poszkodowany", "szkody w pszenicy od świń (6 snopów)"),
    w(505, 1727, "Biegaj", "powód", "wizja na jego żądanie przy Szymonie Stankiewiczu i Adamie Wilczyńskim"),
    w(507, 1727, "Biegaj", "komplanator (krzyżyk)", "współpośredniczy w komplanacji Jakuba Dubaya z Bartoszem Radkowskim"),
    w(511, 1727, "Biegaj", "taksator / świadek", "przeprowadza wizję w owsie młynarza Stanisława Brzesia"),
    w(513, 1727, "Biegaj", "poszkodowany", "zgłasza szkodę w tatarce i spór o pola z Szymonem Grymkiem"),
    w(514, 1727, "Biegaj", "powód", "wygrywa proces z Mikołajem Grzybkiem o cztery snopy tatarki"),
    w(521, 1727, "Biegaj", "świadek / urzędnik", "poświadcza wyzwiska Marcinowej Kępiny wobec Marcina Wardęgi"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "mieszczanin, prezydent / burmistrz", [
    w(503, 1727, "Szymon Stankiewicz", "poszkodowany / deputat", "szkoda 40 snopów i udział w wizji szkód"),
    w(504, 1727, "Szymon Stankiewicz", "prezydent", "przyjmuje prawo miejskie nowych obywateli (I–III 1727) i uczestniczy w wizji"),
    w(505, 1727, "Szymon Stankiewicz", "deputat", "obecny przy wizji Stanisława Biegaja"),
    w(508, 1727, "Szymon Stankiewicz", "burmistrz", "obecny przy intromisji ogrodu Jana Grymuzy"),
])

merge_or_add("Marcinowa", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(503, 1727, "Kępina", "poszkodowana", "szkoda 30 snopów od świń"),
    w(506, 1727, "Kępina", "powódka", "dylacja z Marcinową Wardężyną o pobicie chłopca"),
    w(521, 1727, "Kępina", "skazana za niestawiennictwo", "skazana na więzienie i koszty w sprawie Marcina Wardęgi"),
    w(522, 1727, "Kępina", "skazana", "skazana na przeprosiny i 10 grzywien wadium w sprawie Wardęgi"),
])

merge_or_add("Wawrzyniec", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(503, 1727, "Jardzyk", "poszkodowany", "szkoda 30 snopów z Wojciechem Jardzykiem"),
    w(505, 1727, "Jardzyk", "pozwany / strona komplanacji", "zawiera ugodę z Matyjaszem Zagoyskim i Maryaszem Strugą"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(503, 1727, "Jardzyk", "poszkodowany", "szkoda 30 snopów od świń"),
    w(516, 1727, "Jardzyk", "obwiniony", "obwiniony z braćmi Janem i Kazimierzem o pobicie Wojciecha Potyrnego"),
    w(523, 1727, "Jardzyk", "protestujący", "protestuje przeciw żydowi Jurkowi Rudzonkowi o kradzież kaczek i szubki"),
    w(524, 1727, "Jardzyk", "powód", "dylacja w sprawie z Janem Rodzerkiem"),
])

merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(503, 1727, "Piotrowczyk", "poszkodowany", "szkoda 15 snopów pszenicy od świń"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "mieszczanin, burmistrz / deputat", [
    w(503, 1727, "Wilczyński", "deputat", "uczestniczy w wizji szkód przed św. Wawrzyńcem 1727"),
    w(505, 1727, "Wilczyński", "deputat", "obecny przy wizji Stanisława Biegaja"),
    w(518, 1727, "Wilczyński", "ustępujący burmistrz", "oddaje rezydencję Wawrzyńcowi Pilaszkowiczowi"),
])

merge_or_add("Adam", "Potokowicz", "Adam Potokowicz", "Kraśnik", "mieszczanin, deputat", [
    w(503, 1727, "Adam Potokowicz", "deputat", "uczestniczy w wizji szkód"),
    w(504, 1727, "Adam Potokowicz", "deputat / świadek", "obecny przy incydencie u młynarza Błażeja"),
])

merge_or_add("Andrzej", "Pełka", "Pełka", "Kraśnik", "mieszczanin, wójt", [
    w(503, 1727, "Pełka", "powód", "wygrywa proces z Janem Celejem o pobicie parobka"),
    w(520, 1727, "Pełka", "młynarz / świadek", "obecny przy obdukcji Jędrzeja Miłego"),
    w(523, 1727, "Pełka", "wójt", "obecny przy komplanacji Składki i Słomkowskiego z Piotrem Wolakiem"),
])

merge_or_add("Jakub", "Staszek", "Staszek?", "Kraśnik", "mieszczanin, świadek", [
    w(503, 1727, "Staszek?", "świadek", "zeznaje w inkwizycji Andrzeja Pełki"),
])

merge_or_add("Jan", "Celej", "Celej?", "Kraśnik", "mieszczanin", [
    w(503, 1727, "Celej?", "skazany", "skazany na 6 grzywien i tydzień więzienia w sprawie Andrzeja Pełki"),
])

merge_or_add("Andrzej", "Błażejowski", "Błażejowski", "Kraśnik / okolica", "szlachcic (Urodzony)", [
    w(503, 1727, "Błażejowski", "protestujący", "protestuje przeciw Janowi Potokowiczowi"),
])

merge_or_add("Józef", "Latosiewicz", "Latosiewicz?", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Latosiewicz?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 22 I 1727"),
])

merge_or_add("Michał", "Żminda", "Żminda", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Żminda", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 22 I 1727"),
])

merge_or_add("Wojciech", "Kochoń", "Kochoń?", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Kochoń?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 9 II 1727"),
])

merge_or_add("Józef", "Baradziej", "Baradziej?", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Baradziej?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 9 II 1727"),
])

merge_or_add("Antoni", "Latosiewicz", "Latosiewicz?", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Latosiewicz?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 5 III 1727"),
])

merge_or_add("Kazimierz", "Bzdzik", "Bzdzik", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Bzdzik", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 5 III 1727"),
])

merge_or_add("Maciej", "Celej", "Celej?", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Celej?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 5 III 1727"),
])

merge_or_add("Stanisław", "Myśliński", "Myśliński", "Kraśnik", "nowy obywatel miejski", [
    w(504, 1727, "Myśliński", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 5 III 1727"),
])

merge_or_add("Jan", "Bzdzik", "Bzdzik?", "Kraśnik", "mieszczanin", [
    w(504, 1727, "Bzdzik?", "wzmiankowany", "wzmiankowany przy wpisach na k. 247v"),
])

merge_or_add("Błażej", "Młynarz", "Młynarz?", "Podlesie (Kraśnik)", "młynarz podleski", [
    w(504, 1727, "Młynarz?", "oskarżony w protestacji", "oskarżony o próbę pozabijania świń siekierą"),
])

merge_or_add("Szymon", "Świątek", "Świątek?", "Kraśnik", "mieszczanin, deputat", [
    w(505, 1727, "Świątek?", "deputat", "obecny przy wizji Stanisława Biegaja"),
])

merge_or_add("Maryasz", "Struga", "Struga?", "Kraśnik", "mieszczanin", [
    w(505, 1727, "Struga?", "poszkodowany / strona komplanacji", "obdukcja przeciw Marcinowej Cwiekowej i ugoda przed Narodzeniem NMP 1727"),
    w(523, 1727, "Struga?", "pozwany", "dylacja w sprawie Marcinowej Piątkowej"),
])

merge_or_add("Marcinowa", "Cwiekowa", "Cwiekowa?", "Kraśnik", "mieszczka", [
    w(505, 1727, "Cwiekowa?", "obwiniona / strona komplanacji", "obwiniona w obdukcji Maryasza Strugi i uczestniczka ugody"),
])

merge_or_add("Matyjasz", "Zagoyski", "Zagoyski", "Kraśnik", "mieszczanin", [
    w(505, 1727, "Zagoyski", "powód / strona komplanacji", "zawiera ugodę z Wawrzyńcem Jardzykiem i Augustynem Piaseckim"),
    w(520, 1727, "Zagoyski", "strona", "wzmiankowany w wyroku z Kazimierzem Tokarczykiem"),
])

merge_or_add("Augustyn", "Piasecki", "Piasecki", "Kraśnik", "mieszczanin", [
    w(505, 1727, "Piasecki", "pozwany / strona komplanacji", "uczestniczy w ugodzie z Zagoyskim i Strugą"),
])

merge_or_add("N.", "Marcinowa Wardężyna", "Wardężyna", "Kraśnik", "mieszczka, żona Marcina Wardęgi", [
    w(506, 1727, "Wardężyna", "poszkodowana / pozwana", "składa obdukcję przeciw Pawłowi Wiatrkowi i dylacja z Marcinową Kępiną"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin", [
    w(506, 1727, "Wiatr", "obwiniony", "obwiniony w obdukcji Marcinowej Wardężyny"),
])

merge_or_add("Rochla", "Szyszowa", "Szyszowa?", "Kraśnik", "żydówka kraśnicka", [
    w(506, 1727, "Szyszowa?", "protestująca", "protestuje przeciw Grzegorzowi Rycierzowi o pobicie służącej i wybicie drzwi"),
])

merge_or_add("Grzegorz", "Rycierz", "Rycierz", "Kraśnik", "mieszczanin", [
    w(506, 1727, "Rycierz", "oskarżony w protestacji", "oskarżony przez Rochlę Szyszową o pobicie dziewki służebnej"),
])

merge_or_add("Antoni", "Jagiełka", "Jagiełka?", "Kraśnik", "mieszczanin", [
    w(506, 1727, "Jagiełka?", "powód", "w sporze z Kazimierzem Tokarczykiem o zadanie złodziejstwa (dylacja)"),
])

merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(506, 1727, "Tokarczyk", "pozwany", "dylacja w sprawie z Antonim Jagiełką"),
    w(510, 1727, "Tokarczyk", "pozwany", "przedmiot inkwizycji Antoniego Jardzyka"),
    w(511, 1727, "Tokarczyk", "pozwany", "wyrok w sprawie z Antonim Jardzykiem"),
    w(512, 1727, "Tokarczyk", "pozwany (dublet)", "wzmiankowany na dublecie fol. 251r"),
    w(514, 1727, "Tokarczyk", "powód", "dylacja z Janem Nowaczykiem"),
    w(516, 1727, "Tokarczyk", "poszkodowany", "obdukcja z teściem Wojciechem Potyrnym przeciw Jardzykom"),
    w(520, 1727, "Tokarczyk", "strona", "wyrok w sprawie z Matyjaszem Zagoyskim"),
])

merge_or_add("Jakub", "Dubay", "Dubay", "Kraśnik", "mieszczanin", [
    w(507, 1727, "Dubay", "strona komplanacji (krzyżyk)", "zawiera komplanację z Bartoszem Radkowskim (leguje 10 zł na obrazy do fary)"),
])

merge_or_add("Bartosz", "Radkowski", "Radkowski?", "Kraśnik", "mieszczanin", [
    w(507, 1727, "Radkowski?", "strona komplanacji", "zawiera ugodę z Jakubem Dubayem"),
])

merge_or_add("Andrzej", "Radkowski", "Radkowski?", "Kraśnik", "mieszczanin", [
    w(507, 1727, "Radkowski?", "kwitujący", "wspomniany w ugodzie Jakuba Dubaya"),
])

merge_or_add("Tomasz", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, komplanator", [
    w(507, 1727, "Zdyb", "komplanator (krzyżyk)", "pośredniczy w komplanacji Dubaya z Radkowskim"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin, komplanator", [
    w(507, 1727, "Jardzyk", "komplanator (krzyżyk)", "pośredniczy w komplanacji Dubaya z Radkowskim"),
])

merge_or_add("Eliasz", "Koplik", "Eliasz Koplik", "Kraśnik", "żyd kraśnicki, kupiec", [
    w(507, 1727, "Eliasz Koplik", "powód", "prowadzi inkwizycję (świadek Franciszek Gorzałkowski)"),
    w(508, 1727, "Eliasz Koplik", "protestujący", "protestuje przeciw chłopom z Rzeczycy Księżej o napaść o tabakę"),
    w(509, 1727, "Eliasz Koplik", "protestujący", "dalszy ciąg protestacji przeciw Stanisławowi Bryczkowi"),
])

merge_or_add("Franciszek", "Gorzałkowski", "Gorzałkowski", "Kraśnik / okolica", "szlachcic, posesor dóbr", [
    w(507, 1727, "Gorzałkowski", "świadek", "zeznaje o zajściu w niedzielny targ u Eliasza Koplika"),
    w(508, 1727, "Gorzałkowski", "świadek (autograf)", "podpisuje własnoręcznie zeznanie"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin, sprzedawca ogrodu", [
    w(508, 1727, "Grymuza", "sprzedawca ogrodu", "sprzedaje ogród za Bramą Lubelską Szymonowi Eliaszowiczowi i Rochli Pinkwasowej za 50 zł"),
])

merge_or_add("Szymon", "Eliaszowicz", "Szymon Eliaszowicz", "Kraśnik", "żyd kraśnicki, nabywca ogrodu", [
    w(508, 1727, "Szymon Eliaszowicz", "nabywca ogrodu", "kupuje ogród za Bramą Lubelską za 50 zł"),
])

merge_or_add("Rochla", "Pinkwasowa", "Pinkwasowa", "Kraśnik", "żydówka kraśnicka, nabywca ogrodu", [
    w(508, 1727, "Pinkwasowa", "nabywca ogrodu", "kupuje wspólnie ogród za 50 zł"),
])

merge_or_add("Jakub", "Zysk", "Zysk", "Kraśnik", "mieszczanin, ławnik", [
    w(508, 1727, "Zysk", "ławnik", "obecny przy intromisji ogrodu Jana Grymuzy"),
    w(515, 1727, "Zysk", "ławnik / taksator", "oszacowuje ćwierć Pilachowską na 40 zł"),
    w(520, 1727, "Zysk", "ławnik", "obecny przy obdukcji Jędrzeja Miłego (22 X 1727)"),
])

merge_or_add("Jan", "Mrożek", "Mrożek?", "Kraśnik", "mieszczanin", [
    w(508, 1727, "Mrożek?", "świadek / obecny", "obecny przy intromisji ogrodu Jana Grymuzy"),
])

merge_or_add("Jakub", "Skrzypek", "Skrzypek", "Rzeczyca Księża", "chłop ze wsi Rzeczyca Księża", [
    w(508, 1727, "Skrzypek", "oskarżony w protestacji", "oskarżony przez Eliasza Koplika o napaść w dzień targowy"),
])

merge_or_add("Stanisław", "Bryczek", "Bryczek", "Rzeczyca Księża", "chłop ze wsi Rzeczyca Księża", [
    w(508, 1727, "Bryczek", "oskarżony w protestacji", "oskarżony przez Eliasza Koplika o pobicie"),
    w(509, 1727, "Bryczek", "oskarżony", "dalszy ciąg protestacji Koplika o pobicie córki"),
])

merge_or_add("Leyzor", "Dawidowicz", "Leyzor Dawidowicz", "Kraśnik", "żyd kraśnicki", [
    w(509, 1727, "Leyzor Dawidowicz", "poszkodowany", "składa obdukcję ran przeciw Józefowi Zdybowi"),
])

merge_or_add("Józef", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(509, 1727, "Zdyb", "obwiniony", "obwiniony w obdukcji Leyzora Dawidowicza"),
])

merge_or_add("Antoni", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(510, 1727, "Jardzyk", "powód", "prowadzi inkwizycję przeciw Kazimierzowi Tokarczykowi"),
    w(511, 1727, "Jardzyk", "powód", "wyrok w sprawie z Kazimierzem Tokarczykiem"),
    w(512, 1727, "Jardzyk", "powód (dublet)", "wzmiankowany na dublecie fol. 251r"),
])

merge_or_add("Kazimierz", "Bartoszek", "Bartoszek", "Kraśnik", "mieszczanin, świadek", [
    w(510, 1727, "Bartoszek", "świadek", "zeznaje w inkwizycji Antoniego Jardzyka"),
    w(518, 1727, "Bartoszek", "pozwany", "w procesie z Wojciechem Jagiełkowiczem o 15 zł od matki"),
])

merge_or_add("Andrzej", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, świadek", [
    w(510, 1727, "Tokarz", "świadek", "zeznaje o zwadzie Kazimierzowej Tokarczykowej z Jardzykową"),
])

merge_or_add("Pantowa", "Rymarczykowa", "Rymarczykowa", "Kraśnik", "mieszczka, świadek", [
    w(511, 1727, "Rymarczykowa", "świadek", "trzeci świadek w inkwizycji Antoniego Jardzyka"),
])

merge_or_add("Mikołaj", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(511, 1727, "Biegaj", "powód", "dylacja w sprawie z Matyjaszem Skangą o ćwierć Pilachowską"),
    w(512, 1727, "Biegaj", "powód (dublet)", "wzmiankowany na dublecie fol. 251r"),
    w(513, 1727, "Biegaj", "powód", "prowadzi inkwizycję o ćwierć Pilachowską i ogród Nowakowski"),
    w(514, 1727, "Biegaj", "powód", "uzyskuje dekret w sprawie ćwierci roli przeciw Matyjaszowi Tokarczykowi"),
    w(516, 1727, "Biegaj", "kwitowany / nabywca", "kwituje go Maryasz Tokarczyk z 20 zł"),
])

merge_or_add("Tomasz", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(511, 1727, "Trojczak", "współpowód", "występuje z Mikołajem Biegajem przeciw Skandze"),
    w(512, 1727, "Trojczak", "współpowód (dublet)", "wzmiankowany na dublecie fol. 251r"),
    w(514, 1727, "Trojczak", "współpowód", "występuje z Mikołajem Biegajem przeciw Matyjaszowi Tokarczykowi"),
])

merge_or_add("Matyjasz", "Skanga", "Skanga?", "Kraśnik", "mieszczanin", [
    w(511, 1727, "Skanga?", "pozwany", "dylacja w sprawie Mikołaja Biegaja i Tomasza Trojczaka"),
    w(513, 1727, "Skanga?", "nabywca ogrodu", "zapłacił 20 zł na ogród Nowakowski w ugodzie Tokarczyków"),
    w(514, 1727, "Skanga?", "brat / strona", "wzmiankowany w wyroku Mikołaja Biegaja z Matyjaszem Tokarczykiem"),
])

merge_or_add("Stanisław", "Brześ", "Brześ?", "Kraśnik", "młynarz podmiejski", [
    w(511, 1727, "Brześ?", "poszkodowany", "wizja szkody w owsie przeciw Wojciechowi Kozie (2 kopy)"),
    w(515, 1727, "Brześ?", "powód", "uzyskuje karę kontumacji przeciw Wojciechowi Kozie"),
    w(517, 1727, "Brześ?", "powód", "wygrywa proces z Wojciechem Kozą o 2 kopy owsa i pobicie chłopca"),
])

merge_or_add("Szymon", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin", [
    w(511, 1727, "Wiatr", "taksator / świadek", "oszacowuje szkodę w owsie młynarza Brzesia"),
    w(513, 1727, "Wiatr", "świadek", "zeznaje o ugodzie Szymona Tokarczyka z dziećmi"),
])

merge_or_add("Wojciech", "Koza", "Koza", "Kraśnik", "mieszczanin", [
    w(511, 1727, "Koza", "obwiniony", "obwiniony o szkodę w owsie młynarza Brzesia"),
    w(512, 1727, "Koza", "obwiniony (dublet)", "wzmiankowany na dublecie fol. 251r"),
    w(515, 1727, "Koza", "ukarany za niestawiennictwo", "skazany na 2 grzywny za niestawiennictwo (contumax)"),
    w(517, 1727, "Koza", "pozwany", "zobowiązany do zwrotu 2 kóp owsa młynarzowi Brzesiowi"),
    w(521, 1727, "Koza", "świadek / urzędnik", "poświadcza wyzwiska Marcinowej Kępiny wobec Wardęgi"),
])

merge_or_add("Szymon", "Grymek", "Grymek?", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Grymek?", "sprawca szkody", "w sporze o pola i szkodę w tatarce ze Stanisławem Biegajem"),
])

merge_or_add("Stanisław", "Relianek", "Relianek, Kielianek", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Relianek", "taksator / świadek", "przeprowadza wizję w tatarce Biegaja i zeznaje w sprawie Tokarczyków"),
    w(515, 1727, "Kielianek", "taksator", "oszacowuje ćwierć Pilachowską na 40 zł"),
    w(521, 1727, "Relianek", "świadek / urzędnik", "poświadcza wyzwiska Marcinowej Kępiny wobec Wardęgi"),
])

merge_or_add("Adam", "Składka", "Składka?", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Składka?", "poszkodowany", "składa obdukcję ran przeciw Piotrowi Wolakowi"),
    w(515, 1727, "Składka?", "powód", "otrzymuje 4 grzywny od Piotra Wolaka za pobicie"),
    w(522, 1727, "Składka?", "strona komplanacji", "zawiera komplanację z Piotrem Wolakiem po św. Janie Kantym 1727"),
    w(523, 1727, "Składka?", "strona komplanacji", "zakończenie komplanacji pod wadium 10 grzywien"),
])

merge_or_add("Kazimierz", "Słomkowski", "Słomkowski", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Słomkowski", "poszkodowany", "składa obdukcję ran przeciw Piotrowi Wolakowi"),
    w(515, 1727, "Słomkowski", "powód", "otrzymuje 2 grzywny od Piotra Wolaka za pobicie"),
    w(522, 1727, "Słomkowski", "strona komplanacji", "zawiera komplanację z Piotrem Wolakiem"),
    w(523, 1727, "Słomkowski", "strona komplanacji", "zakończenie komplanacji pod wadium 10 grzywien"),
])

merge_or_add("Piotr", "Wolak", "Wolak", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Wolak", "obwiniony", "obwiniony w obdukcjach Adama Składki i Kazimierza Słomkowskiego"),
    w(515, 1727, "Wolak", "skazany", "skazany na grzywny, tydzień więzienia i opłacenie cyrulika"),
    w(522, 1727, "Wolak", "strona komplanacji", "zawiera ugodę ze Składką i Słomkowskim"),
    w(523, 1727, "Wolak", "strona komplanacji", "zakończenie komplanacji przy wójcie Pełce"),
])

merge_or_add("Szymon", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin (zm. przed 1727)", [
    w(513, 1727, "Tokarczyk", "zmarły ojciec", "legował synowi Matyjaszowi ćwierć Pilachowską a córkom posag"),
])

merge_or_add("Matyjasz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(513, 1727, "Tokarczyk", "syn / spadkobierca", "otrzymał ćwierć Pilachowską po ojcu Szymonie Tokarczyku"),
    w(514, 1727, "Tokarczyk", "pozwany", "pozwany przez Mikołaja Biegaja i Tomasza Trojczaka o ćwierć roli"),
    w(516, 1727, "Tokarczyk", "kwitujący (autograf / krzyżyk)", "kwituje Mikołaja Biegaja z 20 zł (zapisany jako Maryasz Tokarczyk)"),
])

merge_or_add("Maryanna", "Tokarczykówna", "Tokarczykówna", "Kraśnik", "mieszczka (córka Szymona Tokarczyka)", [
    w(513, 1727, "Tokarczykówna", "córka / spadkobierczyni", "wzmiankowana w ugodzie posagowej Szymona Tokarczyka"),
])

merge_or_add("Katarzyna", "Tokarczykówna", "Tokarczykówna", "Kraśnik", "mieszczka (córka Szymona Tokarczyka)", [
    w(513, 1727, "Tokarczykówna", "córka / spadkobierczyni", "wzmiankowana w ugodzie posagowej Szymona Tokarczyka"),
])

merge_or_add("Jan", "Nowaczyk", "Nowaczyk", "Kraśnik", "mieszczanin", [
    w(514, 1727, "Nowaczyk", "pozwany", "dylacja w sprawie Kazimierza Tokarczyka o zasiew żyta"),
])

merge_or_add("Paweł", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(514, 1727, "Biegaj", "współpowód", "występuje z ojcem Stanisławem przeciw Mikołajowi Grzybkowi o tatarkę"),
])

merge_or_add("Mikołaj", "Grzybek", "Grzybek?", "Kraśnik", "mieszczanin", [
    w(514, 1727, "Grzybek?", "skazany", "skazany na 2 grzywny i przeprosiny za zabranie 4 snopów tatarki"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, ławnik / taksator", [
    w(515, 1727, "Tokarz", "ławnik / taksator", "oszacowuje ćwierć Pilachowską na 40 zł"),
])

merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin, taksator", [
    w(515, 1727, "Rymarczyk", "taksator", "oszacowuje ćwierć Pilachowską na 40 zł"),
])

merge_or_add("Wojciech", "Potyrny", "Potyrny", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Potyrny", "poszkodowany", "składa obdukcję ran przeciw braciom Jardzykom"),
    w(517, 1727, "Potyrny", "powód", "dylacja w sprawie przeciw Janowi Jardzykowi i Kazimierzowi Kępie"),
])

merge_or_add("Jan", "Potyrny", "Potyrny", "Kraśnik", "mieszczanin (syn Wojciecha)", [
    w(516, 1727, "Potyrny", "poszkodowany", "składa obdukcję z ojcem Wojciechem przeciw Jardzykom"),
    w(517, 1727, "Potyrny", "współpowód", "dylacja z ojcem Wojciechem przeciw Jardzykowi i Kępie"),
])

merge_or_add("Jan", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Jardzyk", "obwiniony", "obwiniony o pobicie Wojciecha Potyrnego i rodziny"),
    w(517, 1727, "Jardzyk", "pozwany", "dylacja z Potyrnymi"),
    w(519, 1727, "Jardzyk", "ukarany za niestawiennictwo", "skazany na 3 grzywny za niestawiennictwo (contumax)"),
])

merge_or_add("Kazimierz", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Jardzyk", "obwiniony", "obwiniony z braćmi Wojciechem i Janem o pobicie Potyrnych"),
])

merge_or_add("Wawrzyniec", "Lisowski", "Lisowski", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Lisowski", "poszkodowany", "obdukcja dwóch ran w głowie"),
    w(517, 1727, "Lisowski", "poszkodowany", "dalsza obdukcja ran ręki"),
    w(518, 1727, "Lisowski", "powód", "w sporze z Antonim Mrozowskim i Wojciechem Frankiewiczem o pobicie"),
    w(519, 1727, "Lisowski", "powód", "uzyskuje dekret na 3 zł za cierpliwość i opłacenie cyrulika"),
])

merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Pilaszkiewicz", "powód", "dylacja w sprawie przeciw Kazimierzowi Chmielikowi o zadanie złodziejstwa"),
])

merge_or_add("Kazimierz", "Chmielik", "Chmielik", "Kraśnik", "mieszczanin", [
    w(516, 1727, "Chmielik", "pozwany", "dylacja w sprawie z Grzegorzem Pilaszkiewiczem"),
])

merge_or_add("Kazimierz", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(517, 1727, "Kępa", "pozwany", "dylacja w sprawie z Wojciechem i Janem Potyrnymi"),
])

merge_or_add("Jakub", "Kucharz", "Kucharz", "Kraśnik", "mieszczanin", [
    w(517, 1727, "Kucharz", "poszkodowany", "składa obdukcję rany głowy przeciw Janowi Kowalikowi"),
])

merge_or_add("Wojciech", "Jagiełkowicz", "Jagiełkowicz?", "Kraśnik", "mieszczanin", [
    w(518, 1727, "Jagiełkowicz?", "powód", "wygrywa sprawę z Kazimierzem Bartoszkiem o rozliczenie 15 zł od matki"),
])

merge_or_add("Antoni", "Mrozowski", "Mrozowski", "Kraśnik", "mieszczanin", [
    w(518, 1727, "Mrozowski", "pozwany", "w procesie z Wawrzyńcem Lisowskim o pobicie"),
    w(519, 1727, "Mrozowski", "skazany", "skazany na 4 dni więzienia i opłacenie cyrulika w sprawie Lisowskiego"),
])

merge_or_add("Wojciech", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin (syn wójta Kaspra Frankiewicza)", [
    w(518, 1727, "Frankiewicz", "pozwany", "w procesie z Wawrzyńcem Lisowskim o pobicie"),
    w(519, 1727, "Frankiewicz", "pozwany / skazany", "współpozwany z Antonim Mrozowskim w sprawie Lisowskiego"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin, wójt kraśnicki", [
    w(518, 1727, "Frankiewicz", "wójt / ojciec pozwanego", "wzmiankowany jako ojciec Wojciecha Frankiewicza"),
    w(520, 1727, "Frankiewicz", "wójt", "obecny przy obdukcji Jędrzeja Miłego (22 X 1727)"),
])

merge_or_add("Andrzej", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin, świadek", [
    w(518, 1727, "Jankowicz", "świadek", "zeznaje w sprawie Lisowskiego przeciw Mrozowskiemu i Frankiewiczowi"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "mieszczanin, prezydent / burmistrz", [
    w(518, 1727, "Pilaszkowicz", "obejmujący burmistrz", "odbiera rezydencję od Adama Wilczyńskiego"),
    w(520, 1727, "Pilaszkowicz", "prezydent", "obecny przy obdukcji Jędrzeja Miłego"),
    w(524, 1727, "Pilaszkowicz", "prezydent / powód", "prowadzi inkwizycję w sprawie napaści wojskowych przy podwodzie"),
])

merge_or_add("Marcin", "Wardęga", "Wardęga", "Kraśnik", "mieszczanin", [
    w(519, 1727, "Wardęga", "powód", "pozywa Maryannę Kępinę o pobicie chłopca"),
    w(520, 1727, "Wardęga", "uczestnik", "wzmiankowany w zeznaniach Katarzyny Wiatrkówki i Izaaka Eliaszowicza"),
    w(521, 1727, "Wardęga", "powód", "uzyskuje karę kontumacji przeciw Marcinowej Kępinie"),
    w(522, 1727, "Wardęga", "powód", "uzyskuje dekret przeciw Marcinowej Kępinie o zniewagi"),
])

merge_or_add("Maryanna", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(519, 1727, "Kępina", "pozwana", "dylacja w sprawie Marcina Wardęgi"),
])

merge_or_add("Kazimierz", "Zysk", "Zysk", "Kraśnik", "mieszczanin", [
    w(519, 1727, "Zysk", "ukarany za niestawiennictwo", "skazany na 3 grzywny za niestawiennictwo (contumax)"),
])

merge_or_add("Wojciechowa", "Wardężyna", "Wardężyna", "Kraśnik", "mieszczka, świadek", [
    w(519, 1727, "Wardężyna", "świadek", "zeznaje w inkwizycji Marcina Wardęgi"),
])

merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(519, 1727, "Zdyb", "wzmiankowany", "wzmiankowany w zeznaniu o chłopcu"),
])

merge_or_add("Katarzyna", "Wiatrkówka", "Wiatrkówka", "Kraśnik", "mieszczka, świadek", [
    w(520, 1727, "Wiatrkówka", "świadek", "zeznaje o zajściu z chłopcem Marcina Wardęgi"),
])

merge_or_add("Izaak", "Eliaszowicz", "Izaak Eliaszowicz", "Kraśnik", "żyd kraśnicki, świadek", [
    w(520, 1727, "Izaak Eliaszowicz", "świadek", "składa zeznanie w sprawie Marcina Wardęgi"),
])

merge_or_add("Józef", "Wilczyński", "Wilczyński", "Kraśnik", "młynarz", [
    w(520, 1727, "Wilczyński", "młynarz / świadek", "obecny przy poświadczeniu ran Jędrzeja Miłego"),
])

merge_or_add("Jędrzej", "Miły", "Miły", "Kraśnik", "mieszczanin", [
    w(520, 1727, "Miły", "poszkodowany", "składa obdukcję ciężkich ran głowy, ręki i nogi"),
    w(521, 1727, "Miły", "poszkodowany", "oskarża dzierżawcę gorayskiego Pana Godowskiego o pobicie"),
])

merge_or_add("J.M. Pan", "Godowski", "Godowski", "Goraj / Kraśnik", "szlachcic, dzierżawca gorayski", [
    w(521, 1727, "Godowski", "obwiniony", "obwiniony przez Jędrzeja Miłego o pobicie w sporze o miarę skarbową od arendy"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin, świadek / ławnik", [
    w(521, 1727, "Wójcik", "świadek / urzędnik", "poświadcza wyzwiska Marcinowej Kępiny wobec Marcina Wardęgi"),
])

merge_or_add("Marcin", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin, furman / podwoda", [
    w(522, 1727, "Cwoka", "poszkodowany", "pobity przy dostarczaniu podwody dla kucharzy do Stróży"),
])

merge_or_add("Łukasz", "Gorzyca", "Gorzyca", "Kraśnik", "mieszczanin", [
    w(522, 1727, "Gorzyca", "poszkodowany", "pobity z Marcinem Cwieką i pisarzem przy dostarczaniu podwody"),
])

merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "pisarz miejski", [
    w(522, 1727, "Pilaszkiewicz", "pisarz miejski / poszkodowany", "pobity po plecach przy zamieszaniu z podwodą"),
])

merge_or_add("Bartosz", "Kładkowski", "Kładkowski", "Kraśnik", "mieszczanin, urzędnik", [
    w(523, 1727, "Kładkowski", "urzędnik / świadek", "obecny przy komplanacji Składki i Słomkowskiego z Piotrem Wolakiem"),
])

merge_or_add("Jurek", "Rudzonek", "Rudzonek", "Kraśnik", "żyd kraśnicki", [
    w(523, 1727, "Rudzonek", "oskarżony w protestacji", "oskarżony przez Wojciecha Jardzyka o obelgi i kradzież kaczek, szubki i koszuli"),
])

merge_or_add("Marcinowa", "Piątkowa", "Piątkowa", "Kraśnik", "mieszczka", [
    w(523, 1727, "Piątkowa", "powódka", "dylacja w sprawie przeciw Maryaszowi Strudze"),
])

merge_or_add("Jan", "Czołgosz", "Czołgosz?", "Kraśnik", "mieszczanin", [
    w(523, 1727, "Czołgosz?", "powód", "pozywa Sebastyjana Bartosika o zoranie pola po bracie Kazimierzu"),
    w(524, 1727, "Czołgosz?", "powód", "uzyskuje 2 zł w wyroku przeciw Sebastyjanowi Bartosikowi"),
])

merge_or_add("Sebastyjan", "Bartosik", "Bartosik?", "Kraśnik", "mieszczanin", [
    w(523, 1727, "Bartosik?", "pozwany", "pozwany przez Jana Czołgosza o zoranie pola"),
    w(524, 1727, "Bartosik?", "skazany", "skazany na 2 zł dla powoda i grzywnę sądowi"),
])

merge_or_add("Kazimierz", "Czołgosz", "Czołgosz?", "Kraśnik", "mieszczanin", [
    w(523, 1727, "Czołgosz?", "brat powoda", "od niego Jan Czołgosz wyzwolił sporne pole"),
])

merge_or_add("Jan", "Rodzerek", "Rodzerek?", "Kraśnik", "mieszczanin", [
    w(524, 1727, "Rodzerek?", "pozwany", "dylacja w sprawie z Wojciechem Jardzykiem"),
])

merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "przedmieszczanin, świadek", [
    w(524, 1727, "Zdyb", "świadek", "zeznaje w inkwizycji prezydenta Wawrzyńca Pilaszkowicza o pobiciu przy podwodzie"),
])

merge_or_add("J.M. Pan Jan", "Janicki", "Janicki", "Kraśnik", "podleśniczy / szlachcic", [
    w(524, 1727, "Janicki", "wzmiankowany", "wzmiankowany w zeznaniu Bartosza Zdyba o zajściu przy cmentarzu"),
])

merge_or_add("Ks.", "Lednicki", "Lednicki?", "Kraśnik", "duchowny (ksiądz)", [
    w(524, 1727, "Lednicki?", "wzmiankowany duchowny", "wzmiankowany w zeznaniu Bartosza Zdyba"),
])

merge_or_add("(nieznany z imienia)", "Rotmistrz", "Rotmistrz", "Kraśnik / wojsko", "rotmistrz", [
    w(524, 1727, "Rotmistrz", "dowódca / uczestnik", "przed nim toczyła się rozmowa o zabraniu koni na podwodę"),
])

merge_or_add("Maryanka", "Szymonowa", "Szymonowa?", "Kraśnik", "żydówka kraśnicka, wdowa", [
    w(525, 1727, "Szymonowa?", "powódka", "uzyskuje dekret przeciw Wojciechowi Grządce o rozdarcie sukmany w Wielki Czwartek"),
])

merge_or_add("Wojciech", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(525, 1727, "Grządka", "pozwany", "nakazany do oddania sukmany i przeprosin Maryanki Szymonowej"),
])

merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Kraśnik", "żyd kraśnicki, kupiec", [
    w(525, 1727, "Ozyjasz Moszkowicz", "powód", "uzyskuje wyrok na 166 zł przeciw Tomaszowi Tyrawskiemu za wywiezienie żyda winiarza"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 21 (skany >= 501)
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
    if int(rec["nr_skanu"]) < 501:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part21.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part21.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part21.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 21: {total_tokens}/{total_tokens} (100%).")
