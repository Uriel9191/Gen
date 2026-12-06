#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 20 (skany #476-#500) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part20.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part19.json i main_data_j26_part20.json.
"""

import csv
import json
import re

with open("gen_data_j26_part19.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part20.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1726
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


# --- Aktualizacje i nowe profile z Partii 20 (skany #476-#500, lata 1726-1727) ---

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "mieszczanin", [
    w(476, 1726, "Chordejowski", "powód / pozwany", "prowadzi inkwizycję i zostaje pozwany przez Antoniego Nowackiego o mięso i siekierę"),
    w(477, 1726, "Chordejowski", "skazany", "skazany na oddanie 2 zł i 3 zł 26 gr kosztów w sprawie Antoniego Nowackiego"),
    w(483, 1726, "Chordejowski", "oskarżony", "wzmiankowany w zeznaniu Jana Kępy o postronku żydówki na jarmarku w Józefowie"),
    w(484, 1726, "Chordejowski", "powód", "w sporze z Marcinem Cwoką o dług po Mazurku i Kidaczowej"),
])

merge_or_add("Jan", "Grabowski", "Grabowski", "Kraśnik", "mieszczanin, świadek", [
    w(476, 1726, "Grabowski", "świadek", "zeznaje w inkwizycji Jana Chordejowskiego o 7 kawałkach mięsa Nowackiej"),
])

merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "mieszczanin", [
    w(476, 1726, "Nowacki", "powód", "pozywa Jana Chordejowskiego o zabranie mięsa, szafla i siekiery w Bychawie"),
    w(477, 1726, "Nowacki", "powód", "uzyskuje dekret przeciw Janowi Chordejowskiemu"),
])

merge_or_add("Stanisław", "Kidacz", "Kidacz, Kidaczyk", "Kraśnik", "mieszczanin, świadek", [
    w(476, 1726, "Kidaczyk", "świadek", "zeznaje w inkwizycji Chordejowskiego przeciw Kazimierzowi Barankowiczowi"),
])

merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(476, 1726, "Barankowicz", "pozwany", "w sporze z Janem Chordejowskim o pobicie kijem i szablą"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(477, 1726, "Jardzyk", "skazany", "skazany na 2 zł grzywny, 3 dni więzienia i przeprosiny w sprawie Pana Rotmistrza"),
])

merge_or_add("(nieznany z imienia)", "Rotmistrz", "Rotmistrz", "Kraśnik / wojsko", "rotmistrz", [
    w(477, 1726, "Rotmistrz", "powód", "uzyskuje wyrok przeciw Józefowi Jardzykowi za pobicie"),
])

merge_or_add("Michał", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(477, 1726, "Grządka", "protestujący", "protestuje przeciw Pawłowi Tokarczykowi o spasienie 45 snopków tatarki"),
    w(478, 1726, "Grządka", "powód", "uzyskuje karę kontumacji przeciw Pawłowi Tokarczykowi w dzień św. Łukasza 1726"),
])

merge_or_add("Paweł", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(477, 1726, "Tokarczyk", "pozwany w protestacji", "oskarżony przez Michała Grządkę o spasienie tatarki"),
    w(478, 1726, "Tokarczyk", "ukarany za niestawiennictwo", "skazany na kary kontumacji w sprawach Marcina Kępy i Michała Grządki"),
])

merge_or_add("Stanisław", "Relianek", "Relianek, Kielianek", "Kraśnik", "mieszczanin", [
    w(477, 1726, "Relianek", "współposzkodowany", "wzmiankowany przy spasionych 45 snopkach tatarki"),
    w(482, 1726, "Relianek", "poszkodowany", "składa obdukcję ran oraz pociętego żupana i sukmany (zapisany jako Kielianek)"),
    w(500, 1727, "Relianek", "protestujący", "protestuje po Zielonych Świątkach 1727 przeciw kotlarzowi Franciszkowi Wietrzyckiemu"),
])

merge_or_add("Wojciech", "Cielęczyk", "Cielęczyk?", "Kraśnik", "mieszczanin", [
    w(478, 1726, "Cielęczyk?", "uczestnik zajścia", "wzmiankowany przy sporze Michała Grządki z Pawłem Tokarczykiem"),
])

merge_or_add("Matyjasz", "Frustek", "Frustek?", "Kraśnik", "mieszczanin", [
    w(478, 1726, "Frustek?", "poszkodowany", "składa obdukcję po pobiciu na winiarni Pinkwasowej"),
])

merge_or_add("(nieznany z imienia)", "Pinkwas", "Pinkwas", "Kraśnik", "żyd kraśnicki, winiarz", [
    w(478, 1726, "Pinkwas", "gospodarz winiarni", "na podwórzu jego winiarni pobito Matyjasza Frustka"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "mieszczanin", [
    w(478, 1726, "Kępa", "powód", "uzyskuje karę kontumacji przeciw Pawłowi Tokarczykowi"),
    w(480, 1726, "Kępa", "powód", "w sporze ze Stanisławem Pyzikiem o pobicie chłopca"),
    w(481, 1726, "Kępa", "powód", "uzyskuje wyrok przeciw Stanisławowi Pyzikowi"),
])

merge_or_add("Stanisław", "Zysk", "Zysk", "Kraśnik", "mieszczanin", [
    w(478, 1726, "Zysk", "wzmiankowany", "wzmiankowany przy wpisie z 18 X 1726 r."),
])

merge_or_add("Wojciech", "Wardęga", "Wardęga", "Kraśnik", "mieszczanin", [
    w(479, 1726, "Wardęga", "powód", "prowadzi inkwizycję o omłócenie tatarki"),
    w(480, 1726, "Wardęga", "powód", "wygrywa spór ze Stanisławem Pyzikiem o 30 snopów tatarki"),
    w(481, 1726, "Wardęga", "powód", "otrzymuje przysądzony korzec tatarki od Stanisława Pyzika"),
])

merge_or_add("Jan", "Ciełczyk", "Ciełczyk?", "Kraśnik", "mieszczanin, świadek", [
    w(479, 1726, "Ciełczyk?", "świadek", "zeznaje w inkwizycji Wojciecha Wardęgi o omłóceniu półkorca tatarki"),
    w(480, 1726, "Ciełczyk?", "świadek", "obecny przy omłóceniu 20 snopów tatarki"),
])

merge_or_add("Xender", "Eliaszowicz", "Xender Eliaszowicz", "Kraśnik / Zamość", "żyd, kupiec", [
    w(479, 1726, "Xender Eliaszowicz", "powód", "pozywa Szmula Wigdorowicza z sądów komisarskich Zamku Zamojskiego"),
])

merge_or_add("Szmul", "Wigdorowicz", "Szmul Wigdorowicz", "Kraśnik", "żyd kraśnicki", [
    w(479, 1726, "Szmul Wigdorowicz", "pozwany", "pozwany przez Xendra Eliaszowicza o jarmark w Gorzkowie i stawiennictwo w Zamościu"),
])

merge_or_add("Wojciech", "Rejek", "Rejek", "Kraśnik", "woźny miejski", [
    w(479, 1726, "Rejek", "woźny miejski", "składa relację z doręczenia pozwu zamojskiego"),
])

merge_or_add("Moszek", "Rubinek", "Moszek Rubinek", "Kraśnik", "żyd kraśnicki, sprzedawca winiarni", [
    w(479, 1726, "Moszek Rubinek", "sprzedawca winiarni", "sprzedaje swoją winiarnię Szymonowi Eliaszowiczowi i Rochli Pinkwasowej"),
])

merge_or_add("Szymon", "Eliaszowicz", "Szymon Eliaszowicz", "Kraśnik", "żyd kraśnicki, nabywca winiarni", [
    w(479, 1726, "Szymon Eliaszowicz", "nabywca winiarni", "kupuje winiarnię od Moszka Rubinka z Rochlą Pinkwasową"),
    w(480, 1726, "Szymon Eliaszowicz", "nabywca", "zakończenie intromisji winiarni na k. 236r"),
])

merge_or_add("Rochla", "Pinkwasowa", "Pinkwasowa", "Kraśnik", "żydówka kraśnicka, nabywca winiarni", [
    w(479, 1726, "Pinkwasowa", "nabywca winiarni", "kupuje wspólnie z Szymonem Eliaszowiczem winiarnię Moszka Rubinka"),
])

merge_or_add("Berko", "Chayka", "Berko Chayka", "Kraśnik", "żyd kraśnicki, kupiec", [
    w(479, 1726, "Berko Chayka", "świadek / uczestnik", "obecny przy intromisji winiarni Moszka Rubinka"),
    w(488, 1727, "Berko Chayka", "powód / protestujący", "protestuje i prowadzi inkwizycję przeciw furmanowi Frankowi Prędocie o przewóz do Wrocławia"),
    w(489, 1727, "Berko Chayka", "powód (dublet)", "wzmiankowany na dublecie fol. 240r"),
])

merge_or_add("Mikołaj", "Grzybek", "Grzybek?", "Kraśnik", "mieszczanin", [
    w(480, 1726, "Grzybek?", "strona komplanacji", "zawiera komplanację z Janem Malborskim przy Adamie Potokowiczu i Mikołaju Okoniu"),
])

merge_or_add("Jan", "Malborski", "Malborski", "Kraśnik", "mieszczanin / szlachcic", [
    w(480, 1726, "Malborski", "strona komplanacji", "zawiera ugodę z Mikołajem Grzybkiem"),
    w(481, 1726, "Malborski", "wzmiankowana rodzina", "wzmiankowana Pani Malborska w zeznaniu Maryanny Wróblowej"),
])

merge_or_add("Adam", "Potokowicz", "Adam Potokowicz", "Kraśnik", "mieszczanin", [
    w(480, 1726, "Adam Potokowicz", "komplanator", "obecny przy komplanacji Mikołaja Grzybka z Janem Malborskim"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń", "Kraśnik", "mieszczanin", [
    w(480, 1726, "Okoń", "komplanator", "obecny przy komplanacji Grzybka z Malborskim"),
])

merge_or_add("Stanisław", "Pyzik", "Pyzik", "Kraśnik", "mieszczanin", [
    w(480, 1726, "Pyzik", "pozwany", "pozwany przez Marcina Kępę i Wojciecha Wardęgę o pobicie chłopca i tatarkę"),
    w(481, 1726, "Pyzik", "skazany", "skazany na oddanie korca tatarki Wardędze i wadium 10 grzywien"),
    w(496, 1727, "Pyzik", "mąż obducentki", "wzmiankowana Stanisławowa Pyzikowa w obdukcji przeciw Kazimierzowi Łysakowi"),
])

merge_or_add("Andrzej", "Pełka", "Pełka", "Kraśnik", "mieszczanin", [
    w(481, 1726, "Pełka", "poszkodowany", "składa obdukcję ran głowy i palca przeciw panom Kołodyńskim"),
])

merge_or_add("Adam", "Głowacki", "Głowacki", "Kraśnik", "mieszczanin", [
    w(481, 1726, "Głowacki", "poszkodowany", "składa obdukcję rany lewej ręki przeciw Kołodyńskiemu"),
])

merge_or_add("(nieznany z imienia)", "Kołodyński", "Kołodyński?", "Kraśnik / okolica", "szlachcic (bracia Kołodyńscy)", [
    w(481, 1726, "Kołodyński?", "obwiniony", "oskarżony w obdukcjach Pełki, Głowackiego i Józefa Lwarskiego"),
    w(482, 1726, "Kołodyński?", "napastnik", "wskazany w zeznaniu Antoniego Słupskiego o napaści szablą w domu żydowskim"),
])

merge_or_add("Józef", "Lwarski", "Lwarski?", "Ćmielów / Kraśnik", "sługa książęcy z miasta Ćmielowa", [
    w(481, 1726, "Lwarski?", "poszkodowany", "składa obdukcję przeciętego nosa przeciw braciom Kołodyńskim"),
])

merge_or_add("Maryanna", "Wróblowa", "Wróblowa?", "Kraśnik", "mieszczka, świadek", [
    w(481, 1726, "Wróblowa?", "świadek", "zeznaje o napaści szlachty z szablami w domu żydówki Rochli"),
])

merge_or_add("Antoni", "Słupski", "Słupski", "Kraśnik", "mieszczanin, świadek", [
    w(482, 1726, "Słupski", "świadek", "zeznaje pod przysięgą o zajściu z Kołodyńskimi u żydówki Rochli"),
])

merge_or_add("Maryanka", "Moszkowiczowa", "Moszkowiczowa", "Kraśnik", "żydówka kraśnicka, wdowa", [
    w(482, 1726, "Moszkowiczowa", "powódka / protestująca", "wygrywa proces o 16 zł 16 gr z Kazimierzem Stachowiczem i protestuje przeciw Bochniakowi o 15 zł"),
])

merge_or_add("Kazimierz", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(482, 1726, "Stachowicz", "pozwany / dłużnik", "zobowiązany do zapłaty 16 zł 16 gr wdowie Maryance Moszkowiczowej"),
    w(494, 1727, "Stachowicz", "sprzedawca chałupki", "sprzedaje z Janem Grymuzą chałupkę za Bramą Krakowską"),
])

merge_or_add("(nieznany z imienia)", "Bochniak", "Bochniak?", "Kraśnik", "mieszczanin", [
    w(482, 1726, "Bochniak?", "oskarżony o dług", "przedmiot protestacji Maryanki Moszkowiczowej o 15 zł"),
])

merge_or_add("Bartosz", "Bagayczyk", "Bagayczyk?", "Kraśnik", "mieszczanin", [
    w(482, 1726, "Bagayczyk?", "poszkodowany", "składa obdukcję ran głowy i ręki przed św. Marcinem 1726"),
])

merge_or_add("(nieznany z imienia)", "Simon", "Simon?", "Kraśnik", "mieszczanin", [
    w(482, 1726, "Simon?", "obwiniony", "obwiniony w obdukcji Bartosza Bagayczyka"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "mieszczanin, burmistrz / prezydent", [
    w(483, 1726, "Szymon Stankiewicz", "burmistrz", "przyjmuje prawo miejskie Błażeja Pędowskiego i Mikołaja Grymka"),
    w(490, 1727, "Szymon Stankiewicz", "prezydent / taksator", "współtaksator odzieży Matyjasza Zagoyskiego (22 zł 1 gr)"),
    w(495, 1727, "Szymon Stankiewicz", "gospodarz / mieszczanin", "w jego domu toczyła się rozmowa w sprawie obrazy wójta Frankiewicza"),
    w(499, 1727, "Szymon Stankiewicz", "ustępujący burmistrz", "oddaje rezydencję Adamowi Wilczyńskiemu 16 V 1727"),
])

merge_or_add("Błażej", "Pędowski", "Pędowski?", "Kraśnik", "nowy obywatel miejski", [
    w(483, 1726, "Pędowski?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie za burmistrzostwa Szymona Stankiewicza"),
])

merge_or_add("Mikołaj", "Grymek", "Grymek?", "Kraśnik", "nowy obywatel miejski", [
    w(483, 1726, "Grymek?", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie wraz z Błażejem Pędowskim"),
])

merge_or_add("Adam", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, burmistrz", [
    w(483, 1726, "Zdyb", "burmistrz", "pod jego rezydencją 30 XI 1726 Matyjasz Mazurek przyjął prawo miejskie"),
])

merge_or_add("Matyjasz", "Mazurek", "Mazurek", "Kraśnik", "nowy obywatel miejski", [
    w(483, 1726, "Mazurek", "przyjmujący prawo miejskie", "składa przysięgę na prawo magdeburskie 30 XI 1726"),
    w(487, 1727, "Mazurek", "pozwany / dłużnik", "zobowiązany do spłaty 6 zł 15 gr długu ojca Lachmanowi Słomowiczowi"),
])

merge_or_add("Jędrych", "Jaroszowski", "Jaroszowski?", "Kraśnik", "mieszczanin", [
    w(483, 1726, "Jaroszowski?", "właściciel / dłużnik", "jego spódnicę otaksowano na 16 zł (20 XI 1726)"),
])

merge_or_add("Paweł", "Biegaj", "Biegaj", "Kraśnik", "nowy obywatel miejski", [
    w(483, 1726, "Biegaj", "przyjmujący prawo miejskie", "składa przysięgę na prawo miejskie 19 XI 1726"),
])

merge_or_add("Jan", "Kępa", "Jan Kępa", "Kraśnik", "mieszczanin, świadek", [
    w(483, 1726, "Jan Kępa", "świadek", "zeznaje w inkwizycji Jana Chordejowskiego o jarmarku w Józefowie"),
])

merge_or_add("Marcinowa", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(483, 1726, "Kępina", "wzmiankowana", "wzmiankowana przy zeznaniu o postronku żydówki na k. 237v"),
    w(496, 1727, "Kępina", "świadek", "zeznaje w inkwizycji żydówki Maryanki Szymonowiczowej o Wielkim Czwartku"),
])

merge_or_add("(nieznany z imienia)", "Wolak", "Wolak", "Kraśnik", "mieszczanin (bracia Wolacy)", [
    w(484, 1726, "Wolak", "dłużnik", "bracia Wolacy rozliczają 36 zł długu wobec szwagra Matyjasza Koszykowicza"),
])

merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(484, 1726, "Koszykowicz", "wierzyciel", "odbiera raty długu od braci Wolaków"),
])

merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "żydówka kraśnicka", [
    w(484, 1726, "Maryanka", "powódka", "wygrywa sprawę przeciw Jakubowi Trycakiemu o 5 zł 12 gr"),
    w(493, 1727, "Maryanka", "powódka", "uzyskuje wyrok przeciw Janowi Łodzonkowi o 3 zł 14 gr i ćwierć jęczmienia"),
    w(497, 1727, "Maryanka", "powódka", "uzyskuje wyrok przeciw Maryannie Tokarzowej o półkorca żyta"),
    w(499, 1727, "Maryanka", "manifestująca", "manifestuje w sprawie przysięgi przeciw Matyjaszowej Tokarzowej o 5 zł 24 gr"),
])

merge_or_add("Jakub", "Trycaki", "Trycaki?", "Kraśnik", "mieszczanin", [
    w(484, 1726, "Trycaki?", "pozwany", "nakazany do przysięgi w sprawie żydówki Maryanki o 5 zł 12 gr"),
])

merge_or_add("Marcin", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin", [
    w(484, 1726, "Cwoka", "pozwany", "w sporze z Janem Chordejowskim o dług po Mazurku i Kidaczowej"),
])

merge_or_add("(nieznany z imienia)", "Mazurek", "Mazurek", "Kraśnik", "mieszczanin (zm. przed 1726)", [
    w(484, 1726, "Mazurek", "zmarły dłużnik", "wspomniany w sporze Chordejowskiego z Cwoką"),
])

merge_or_add("N.", "Kidaczowa", "Kidaczowa", "Kraśnik", "mieszczka", [
    w(484, 1726, "Kidaczowa", "wzmiankowana", "wspomniana obok Mazurka w sprawie Chordejowskiego z Cwoką"),
])

merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(485, 1726, "Tokarczyk", "manifestujący", "manifestuje przed św. Łucją 1726 przeciw Mikołajowi Nowaczkowi (wadium 8 grzywien)"),
])

merge_or_add("Mikołaj", "Nowaczek", "Nowaczek", "Kraśnik", "mieszczanin", [
    w(485, 1726, "Nowaczek", "pozwany w manifestacji", "wadium 8 grzywien w sporze z Kazimierzem Tokarczykiem"),
])

merge_or_add("Szymon", "Młynarczyk", "Młynarczyk", "Kraśnik", "mieszczanin", [
    w(485, 1726, "Młynarczyk", "strona ugody", "zawiera ugodę z Katarzyną Kudrelikową pod wadium 4 grzywien"),
])

merge_or_add("Katarzyna", "Kudrelikowa", "Kudrelikowa", "Kraśnik", "mieszczka", [
    w(485, 1726, "Kudrelikowa", "strona ugody", "zawiera ugodę z Szymonem Młynarczykiem pod wadium 4 grzywien"),
])

merge_or_add("J.M. Pan Jan", "Janicki", "Janicki", "Kraśnik", "podleśniczy kraśnicki", [
    w(485, 1727, "Janicki", "powód", "pozywa Annę Hapaliową o zabranie 30 snopów zboża z zapola"),
    w(486, 1727, "Janicki", "powód", "uzyskuje wyrok przeciw Annie Hapaliowej"),
])

merge_or_add("Anna", "Hapaliowa", "Hapaliowa", "Kraśnik", "mieszczka", [
    w(485, 1727, "Hapaliowa", "pozwana", "nakazana do przysięgi w sprawie o 30 snopów zboża Jana Janickiego"),
    w(486, 1727, "Hapaliowa", "skazana", "skazana na 3 dni więzienia, 2 grzywny i przeprosiny"),
])

merge_or_add("Wigdor", "Markowicz", "Wigdor Markowicz", "Kraśnik / Lublin", "żyd, starszy lubelski i obywatel kraśnicki", [
    w(486, 1727, "Wigdor Markowicz", "protestujący", "protestuje przeciw Józefowi Rabinowi Opolskiemu o podarcie kwitu na 50 czerwonych złotych"),
])

merge_or_add("Józef", "Rabin Opolski", "Rabin Opolski", "Opole / Kraśnik", "rabin opolski", [
    w(486, 1727, "Rabin Opolski", "oskarżony w protestacji", "oskarżony o podarcie i wrzucenie w ogień kwitu na 50 czerwonych złotych"),
])

merge_or_add("Majer", "Moszkowicz", "Majer Moszkowicz", "Kraśnik", "żyd kraśnicki, podpisujący", [
    w(486, 1727, "Majer Moszkowicz", "podpisujący", "podpisany pod protestacją Wigdora Markowicza"),
])

merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(487, 1727, "Lachman Słomowicz", "powód / wierzyciel", "uzyskuje dekret ratalny na 6 zł 15 gr od Matyjasza Mazurka"),
    w(498, 1727, "Lachman Słomowicz", "wierzyciel zastawny", "u niego zastawiono dwie niwki Boruniowskiej na 13 zł 10 gr"),
])

merge_or_add("Jan", "Sępiak", "Sępiak?", "Kraśnik", "mieszczanin, świadek", [
    w(487, 1727, "Sępiak?", "świadek", "zeznaje na warcie przy aresztowanym Pawle Mazurze o jego długu"),
])

merge_or_add("Paweł", "Mazurek", "Mazurek", "Kraśnik", "mieszczanin (zm. przed 1727)", [
    w(487, 1727, "Mazurek", "zmarły dłużnik", "w areszcie przyznał się do długu 6 zł 15 gr Lachmanowi i 15 gr Leybusiowi"),
])

merge_or_add("Jan", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin, wartownik", [
    w(487, 1727, "Cwoka", "świadek / wartownik", "pełnił wartę z Janem Sępiakiem przy Pawle Mazurze"),
])

merge_or_add("Niewierny", "Laybuś", "Laybuś", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(487, 1727, "Laybuś", "wierzyciel", "wspomniany jako wierzyciel 15 gr po Pawle Mazurze"),
])

merge_or_add("Wojciechowa", "Kaszyna", "Kaszyna?", "Kraśnik", "mieszczka", [
    w(488, 1727, "Kaszyna?", "powódka", "w sporze z Marcinem Kozą o czapkę i pobicie (dylacja)"),
    w(489, 1727, "Kaszyna?", "powódka (dublet)", "wzmiankowana na dublecie fol. 240r"),
])

merge_or_add("Marcin", "Koza", "Marcin Koza", "Kraśnik", "mieszczanin", [
    w(488, 1727, "Marcin Koza", "pozwany", "dylacja w sprawie Wojciechowej Kaszyny"),
    w(489, 1727, "Marcin Koza", "pozwany (dublet)", "wzmiankowany na dublecie fol. 240r"),
])

merge_or_add("Wojciech", "Bernacki", "Bernacki", "Kraśnik", "mieszczanin, świadek", [
    w(488, 1727, "Bernacki", "świadek", "zeznaje o umowie Berka Chayki z furmanem Frankiem Prędotą na przewóz do Wrocławia"),
    w(489, 1727, "Bernacki", "świadek (dublet)", "wzmiankowany na dublecie fol. 240r"),
])

merge_or_add("Franek", "Prędota", "Prędota", "Kraśnik / okolica", "furman", [
    w(488, 1727, "Prędota", "pozwany w protestacji", "oskarżony przez Berka Chaykę o niewywiązanie się z umowy przewozu do Wrocławia"),
    w(489, 1727, "Prędota", "pozwany (dublet)", "wzmiankowany na dublecie fol. 240r"),
])

merge_or_add("Walenty", "Prędota", "Prędota", "Kraśnik / okolica", "świadek", [
    w(490, 1727, "Prędota", "świadek", "drugi świadek w sprawie Berka Chayki z Frankiem Prędotą"),
])

merge_or_add("Grzegorz", "Pelicowski", "Pelicowski?", "Kraśnik", "mieszczanin", [
    w(490, 1727, "Pelicowski?", "powód", "wygrywa sprawę z Bartoszem Rycierzem o indyka (24 gr)"),
])

merge_or_add("Bartosz", "Rycierz", "Rycierz?", "Kraśnik", "mieszczanin", [
    w(490, 1727, "Rycierz?", "pozwany", "zobowiązany do zapłaty 24 gr Grzegorzowi Pelicowskiemu za indyka"),
])

merge_or_add("Matyjasz", "Zagoyski", "Zagoyski", "Kraśnik", "mieszczanin", [
    w(490, 1727, "Zagoyski", "właściciel zastawu", "jego odzież (spódnica kitajkowa itd., 22 zł 1 gr) była zastawiona u Szapsy Lewkowicza"),
    w(491, 1727, "Zagoyski", "skazany", "skazany na oddanie 16 gr i więzienie w sprawie Chaimowej o siekierę"),
    w(493, 1727, "Zagoyski", "pozwany", "w procesie z Janem Jarzyńskim i Antonim Latosiewiczem o chałupę i ogród"),
    w(494, 1727, "Zagoyski", "ustępujący", "nakazany do wyprowadzki z chałupy Jarzyńskiego w ciągu 2 tygodni"),
])

merge_or_add("Szapsa", "Lewkowicz", "Szapsa Lewkowicz", "Kraśnik", "żyd kraśnicki, zastawnik", [
    w(490, 1727, "Szapsa Lewkowicz", "zastawnik", "u niego zastawiono odzież Matyjasza Zagoyskiego"),
])

merge_or_add("Herszko", "Wargat", "Wargat?", "Kraśnik", "żyd kraśnicki, taksator", [
    w(490, 1727, "Wargat?", "taksator", "współoszacowuje z Szymonem Stankiewiczem odzież Zagoyskiego"),
])

merge_or_add("Berek", "Ratuszny", "Berek Ratuszny", "Kraśnik", "żyd kraśnicki, dzierżawca prowentu?", [
    w(490, 1727, "Berek Ratuszny", "protestujący", "protestuje w wigilię Zwiastowania NMP 1727"),
    w(491, 1727, "Berek Ratuszny", "protestujący", "protestuje o sprzedaż naczyń żydowskich wielkosocnych dla prowentu ratusznego"),
])

merge_or_add("Niewierna", "Chaimowa", "Chaimowa", "Kraśnik", "żydówka kraśnicka", [
    w(491, 1727, "Chaimowa", "powódka", "wygrywa proces z Matyjaszem Zagoyskim o siekierę"),
])

merge_or_add("Stanisław", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin", [
    w(491, 1727, "Wiatr", "powód", "prowadzi inkwizycję przeciw Wojciechowej Kozinie"),
])

merge_or_add("Wojciechowa", "Kozina", "Kozina", "Kraśnik", "mieszczka", [
    w(491, 1727, "Kozina", "pozwana", "przedmiot inkwizycji Stanisława Wiatrka"),
])

merge_or_add("Szymon", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin, świadek", [
    w(491, 1727, "Wiatr", "świadek", "zeznaje o pożyczonych 40 zł u Zorucha i kupnie chałupy od Jana Wiącka"),
])

merge_or_add("Niewierny", "Zoruch", "Zoruch", "Kraśnik", "żyd kraśnicki", [
    w(491, 1727, "Zoruch", "gospodarz / depozytariusz", "w jego domu odliczono 40 zł na chałupę"),
    w(492, 1727, "Zoruch", "zatrzymujący pieniądze", "w zeznaniu Pawła Wiatrka 40 zł pozostało u Zoruchowej"),
])

merge_or_add("Jan", "Wiącek", "Wiącek", "Kraśnik", "mieszczanin", [
    w(491, 1727, "Wiącek", "sprzedawca chałupy", "sprzedał chałupę za 30 zł bratu Wiatrka"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin, świadek", [
    w(492, 1727, "Wiatr", "świadek", "zeznaje o zamordowaniu brata i syna Borucha w drodze do Wrocławia"),
])

merge_or_add("Niewierny", "Boruch", "Boruch", "Kraśnik", "żyd kraśnicki", [
    w(492, 1727, "Boruch", "ojciec zabitego", "jego syn został zabity w drodze do Wrocławia"),
])

merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski", "Kraśnik", "mieszczanin", [
    w(492, 1727, "Strzałkowski", "powód", "wygrywa proces z Kazimierzem Kępą o kradzież jęczmienia i słomy"),
])

merge_or_add("Kazimierz", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(492, 1727, "Kępa", "skazany", "skazany na zwrot zboża i chłostę postronkami pod pręgierzem na rynku"),
])

merge_or_add("Jan", "Łodzonek", "Łodzonek", "Kraśnik", "mieszczanin", [
    w(493, 1727, "Łodzonek", "pozwany / dłużnik", "zobowiązany do zwrotu 3 zł 14 gr i jęczmienia żydówce Maryance"),
    w(495, 1727, "Łodzonek", "oskarżony / pozwany", "oskarżony przez wójta Kaspra Frankiewicza o zniewagi w domu Stankiewicza"),
])

merge_or_add("Jan", "Jarzyński", "Jarzyński?", "Kraśnik", "młodzieniec", [
    w(493, 1727, "Jarzyński?", "powód", "dochodzi chałupy i ogrodu po rodzicach przeciw Matyjaszowi Zagoyskiemu"),
    w(494, 1727, "Jarzyński?", "powód", "odzyskuje chałupę oszacowaną na 35 zł"),
])

merge_or_add("Antoni", "Latosiewicz", "Latosiewicz?", "Kraśnik", "mieszczanin", [
    w(493, 1727, "Latosiewicz?", "współpowód", "występuje z Janem Jarzyńskim przeciw Matyjaszowi Zagoyskiemu"),
])

merge_or_add("Kuźmin", "Latosiewicz", "Latosiewicz?", "Kraśnik", "mieszczanin (zm. przed 1727)", [
    w(493, 1727, "Latosiewicz?", "ojciec", "wzmiankowany jako ojciec Jakuba i Antoniego Latosiewiczów"),
])

merge_or_add("Jakub", "Latosiewicz", "Latosiewicz?", "Kraśnik", "mieszczanin", [
    w(493, 1727, "Latosiewicz?", "brat", "wzmiankowany w sprawie chałupy Jarzyńskiego"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, ławnik / taksator", [
    w(493, 1727, "Tokarz", "ławnik / taksator", "taksator chałupy w sprawie Jarzyńskiego z Zagoyskim"),
])

merge_or_add("Jakub", "Zysk", "Zysk", "Kraśnik", "mieszczanin, ławnik / taksator", [
    w(493, 1727, "Zysk", "ławnik / taksator", "taksator chałupy w sprawie Jarzyńskiego z Zagoyskim"),
    w(495, 1727, "Zysk", "świadek / ławnik", "zeznaje w inkwizycji wójta Kaspra Frankiewicza"),
])

merge_or_add("Maryasz", "Kidacz", "Kidacz", "Kraśnik", "cieśla", [
    w(493, 1727, "Kidacz", "cieśla / taksator", "oszacowuje chałupę jako cieśla z Marcinem Kępą"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "cieśla", [
    w(493, 1727, "Kępa", "cieśla / taksator", "oszacowuje chałupę jako cieśla z Maryaszem Kidaczem"),
])

merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(494, 1727, "Piotrowczyk", "powód", "prowadzi inkwizycję w sprawie 3 ćwierci żyta"),
])

merge_or_add("Wawrzyniec", "Borosikowski", "Borosikowski?", "Kraśnik", "mieszczanin, świadek", [
    w(494, 1727, "Borosikowski?", "świadek", "zeznaje o 3 ćwierciach żyta Jana Jasiewicza"),
])

merge_or_add("Jan", "Jasiewicz", "Jasiewicz?", "Kraśnik", "mieszczanin", [
    w(494, 1727, "Jasiewicz?", "strona transakcji zbożem", "wzmiankowany przy 3 ćwierciach żyta po 13 zł 10 gr"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin, sprzedawca chałupki", [
    w(494, 1727, "Grymuza", "sprzedawca chałupki", "sprzedaje z Kazimierzem Stachowiczem chałupkę za Bramą Krakowską"),
])

merge_or_add("Wojciech", "Lorenc", "Lorenc?", "Kraśnik", "mieszczanin, nabywca chałupki", [
    w(494, 1727, "Lorenc?", "nabywca chałupki", "kupuje chałupkę za Bramą Krakowską ku kościółkowi Loretańskiemu"),
    w(495, 1727, "Lorenc?", "nabywca chałupki", "wpis intromisji za 40 zł z żoną Ewą Więckowską"),
])

merge_or_add("Ewa", "Więckowska", "Więckowska", "Kraśnik", "mieszczka, nabywca chałupki", [
    w(494, 1727, "Więckowska", "nabywca chałupki", "kupuje z Wojciechem Lorencem chałupkę za Bramą Krakowską"),
    w(495, 1727, "Więckowska", "nabywca chałupki", "intromisja chałupki za 40 zł"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin, wójt kraśnicki", [
    w(495, 1727, "Frankiewicz", "powód / wójt", "prowadzi inkwizycję przeciw Janowi Łodzonkowi o obrazę urzędu wójtowskiego"),
])

merge_or_add("Wojciech", "Koza", "Koza", "Kraśnik", "mieszczanin, świadek", [
    w(495, 1727, "Koza", "świadek", "zeznaje w inkwizycji wójta Kaspra Frankiewicza"),
])

merge_or_add("Niewierna", "Rochla", "Rochla", "Kraśnik", "żydówka kraśnicka", [
    w(496, 1727, "Rochla", "powódka", "pozywa Tomasza Tyrawskiego o wywiezienie żyda winiarza i straty w zbożu"),
])

merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik / okolica", "szlachcic / mieszczanin", [
    w(496, 1727, "Tyrawski", "pozwany", "pozwany przez żydówkę Rochlę o wywiezienie winiarza"),
    w(499, 1727, "Tyrawski", "skazany / apelujący", "skazany w sprawie Szai Markowicza Koplika na 2 tygodnie więzienia, apeluje do Zamku"),
    w(500, 1727, "Tyrawski", "apelujący", "dokończenie apelacji do Zamku na k. 245v"),
])

merge_or_add("Maryanna", "Tokarzowa", "Tokarzowa", "Kraśnik", "mieszczka, wdowa", [
    w(496, 1727, "Tokarzowa", "powódka", "dylacja z Pawłem Rymarczykiem"),
    w(497, 1727, "Tokarzowa", "pozwana", "zobowiązana do oddania 2 zł 24 gr i półkorca żyta Maryance oraz przedmiot manifestacji Rymarczyka"),
])

merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(496, 1727, "Rymarczyk", "pozwany", "dylacja w sprawie Maryanny Tokarzowej"),
    w(497, 1727, "Rymarczyk", "pozwany / manifestujący", "w sporze z Bartoszem Mędałą i manifestujący przeciw Maryannie Tokarzowej"),
])

merge_or_add("Kazimierz", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(496, 1727, "Łysak", "obwiniony", "obwiniony w obdukcji Stanisławowej Pyzikowej"),
])

merge_or_add("Maryanka", "Szymonowiczowa", "Szymonowiczowa", "Kraśnik", "żydówka kraśnicka", [
    w(496, 1727, "Szymonowiczowa", "powódka", "prowadzi inkwizycję o procesję w Wielki Czwartek"),
])

merge_or_add("Wojciech", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(496, 1727, "Grządka", "oskarżony", "wskazany w zeznaniu Marcinowej Kępiny z kijem podczas procesji"),
])

merge_or_add("Jakub", "Witkowski", "Witkowski", "Kraśnik", "mieszczanin", [
    w(497, 1727, "Witkowski", "powód", "w sporze z Wojciechem Potyrnym o piwo po Zofii Słomowiczowej"),
    w(498, 1727, "Witkowski", "powód", "wygrywa z Katarzyną Boroniową sprawę o dwie niwki przeciw Potyrnemu"),
])

merge_or_add("Wojciech", "Potyrny", "Potyrny", "Kraśnik", "mieszczanin", [
    w(497, 1727, "Potyrny", "pozwany", "dylacja w sprawie Jakuba Witkowskiego"),
    w(498, 1727, "Potyrny", "pozwany", "otrzymuje 26 zł 20 gr po przysiędze w sprawie dwóch niwek"),
])

merge_or_add("Zofia", "Słomowiczowa", "Słomowiczowa", "Kraśnik", "żydówka kraśnicka", [
    w(497, 1727, "Słomowiczowa", "wzmiankowana", "wzmiankowana w sprawie piwa między Witkowskim a Potyrnym"),
])

merge_or_add("Bartosz", "Mędała", "Mędała?", "Kraśnik", "mieszczanin", [
    w(497, 1727, "Mędała?", "powód", "w sprawie przeciw Pawłowi Rymarczykowi"),
])

merge_or_add("Jankiel", "Gorayski", "Jankiel Gorayski", "Kraśnik", "żyd kraśnicki", [
    w(497, 1727, "Jankiel Gorayski", "powód", "w sporze z Janem Celejem o skórę olszową (dylacja)"),
])

merge_or_add("Jan", "Celej", "Celej?", "Kraśnik", "mieszczanin", [
    w(497, 1727, "Celej?", "pozwany", "pozwany przez Jankiela Gorayskiego o skórę olszową"),
])

merge_or_add("Katarzyna", "Boroniowa", "Boroniowa", "Kraśnik", "mieszczka, wdowa po Maryaszu Borunie", [
    w(498, 1727, "Boroniowa", "powódka", "występuje z Jakubem Witkowskim przeciw Wojciechowi Potyrnemu o dwie niwki"),
])

merge_or_add("Maryasz", "Borun", "Borun", "Kraśnik", "mieszczanin (zm. przed 1727)", [
    w(498, 1727, "Borun", "zmarły mąż", "po nim pozostała Katarzyna Boroniowa i dwie niwki Boruniowskiej"),
])

merge_or_add("Maryasz", "Nowacki", "Nowacki", "Kraśnik", "mieszczanin", [
    w(498, 1727, "Nowacki", "wzmiankowany", "wzmiankowany w opisie dwóch niwek na k. 244v"),
])

merge_or_add("Leyba", "Cherszkowicz", "Leyba Cherszkowicz", "Kraśnik", "żyd kraśnicki", [
    w(498, 1727, "Leyba Cherszkowicz", "protestujący / pozwany", "protestuje przeciw Janowi Potokowiczowi o dwie kaczki i wyrwanie brody"),
])

merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(498, 1727, "Potokowicz", "reprotestujący", "reprotestuje przeciw Leybie Herszkowiczowi"),
])

merge_or_add("Franciszek", "Sirawski", "Sirawski?", "Kraśnik", "mieszczanin (zm. przed 1727)", [
    w(499, 1727, "Sirawski?", "zmarły były właściciel", "po nim pusty plac sprzedany Chaimowi Herszkowiczowi"),
])

merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Kraśnik", "żyd kraśnicki, sąsiad", [
    w(499, 1727, "Ozyjasz Moszkowicz", "sąsiad graniczny", "sąsiad pustego placu po Franciszku Sirawskim"),
])

merge_or_add("(nieznany z imienia)", "Ubaldowski", "Ubaldowski?", "Kraśnik", "właściciel kamienicy", [
    w(499, 1727, "Ubaldowski?", "sąsiad graniczny", "wzmiankowana kamienica Ubaldowska przy placu Sirawskiego"),
])

merge_or_add("Chaim", "Herszkowicz", "Chaim Herszkowicz", "Kraśnik", "żyd kraśnicki, nabywca placu", [
    w(499, 1727, "Chaim Herszkowicz", "nabywca placu", "kupuje pusty plac po Sirawskim za 36 zł dla syna Joska"),
])

merge_or_add("Josko", "Chaimowicz", "Chaimowicz", "Kraśnik", "żyd kraśnicki (syn Chaima Herszkowicza)", [
    w(499, 1727, "Chaimowicz", "obdarowany syn", "na jego rzecz ojciec kupił plac za 36 zł"),
])

merge_or_add("Matyjaszowa", "Tokarzowa", "Tokarzowa", "Kraśnik", "mieszczka", [
    w(499, 1727, "Tokarzowa", "pozwana", "przedmiot manifestacji żydówki Maryanki o 5 zł 24 gr"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "mieszczanin, burmistrz", [
    w(499, 1727, "Wilczyński", "obejmujący burmistrz", "odbiera rezydencję od Szymona Stankiewicza 16 V 1727"),
])

merge_or_add("Szaja", "Markowicz Koplik", "Szaja Koplik", "Kraśnik", "żyd kraśnicki, kupiec", [
    w(499, 1727, "Szaja Koplik", "powód", "wygrywa proces z Tomaszem Tyrawskim o najętą furę do Kazimierza"),
])

merge_or_add("Franciszek", "Wietrzycki", "Wietrzycki", "Kraśnik", "kotlarz", [
    w(500, 1727, "Wietrzycki", "oskarżony w protestacji", "oskarżony przez Stanisława Kielianka o pobicie przed klasztorem"),
])

merge_or_add("Lewko", "Szymonowicz", "Lewko Szymonowicz", "Kraśnik", "żyd kraśnicki, zięć Eliasza Cyrulika", [
    w(500, 1727, "Lewko Szymonowicz", "powód", "prowadzi inkwizycję o zaginione rzeczy na gościńcu sandomierskim"),
])

merge_or_add("Eliasz", "Cyrulik", "Eliasz Cyrulik", "Kraśnik", "żyd kraśnicki, cyrulik", [
    w(500, 1727, "Eliasz Cyrulik", "współpowód / teść", "występuje z zięciem Lewkiem Szymonowiczem w sprawie zaginionego zawiniątka"),
])

merge_or_add("Sebastyjan", "Sołchowski", "Sołchowski?", "Popkowice", "pracowity (poddany ze wsi Popkowice)", [
    w(500, 1727, "Sołchowski?", "świadek", "zeznaje o znalezieniu zawiniątka z kontuszem i żupanem atłasowym przy drodze"),
])

merge_or_add("Jan", "Prażski", "Prażski?", "Popkowice / Rabsztyn", "starosta rabsztyński, pan dóbr", [
    w(500, 1727, "Prażski?", "właściciel dóbr", "pan dóbr Popkowice w zeznaniu Sebastyjana Sołchowskiego"),
])

merge_or_add("J.M. Pan", "Żółkiewski", "Żółkiewski", "Kraśnik / okolica", "szlachcic", [
    w(500, 1727, "Żółkiewski", "wzmiankowany odbiorca", "do niego jechał wysłannik z Sandomierza w zeznaniu Sołchowskiego"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 20 (skany >= 476)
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
    if int(rec["nr_skanu"]) < 476:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part20.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part20.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part20.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 20: {total_tokens}/{total_tokens} (100%).")
