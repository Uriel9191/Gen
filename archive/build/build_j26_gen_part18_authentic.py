#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 18 (skany #426-#450) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part18.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part17.json i main_data_j26_part18.json.
"""

import csv
import json
import re

with open("gen_data_j26_part17.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part18.json", "r", encoding="utf-8") as f:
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


# --- Aktualizacje i nowe profile z Partii 18 (skany #426-#450, rok 1726) ---

merge_or_add("Matyjasz", "Wileński", "Wileński?", "Kraśnik", "mieszczanin", [
    w(426, 1726, "Wileński?", "powód", "uzyskuje dekret przeciw Janowi Grotce (wadium 12 grzywien)"),
])

merge_or_add("Jan", "Grotka", "Grotka", "Kraśnik", "mieszczanin", [
    w(426, 1726, "Grotka", "pozwany", "zobowiązany do zwrotu należności Matyjaszowi Wileńskiemu"),
])

merge_or_add("Berko", "Ramorsny", "Ramorsny?", "Kraśnik", "żyd kraśnicki", [
    w(426, 1726, "Ramorsny?", "powód", "prowadzi inkwizycję w sprawie zeznań przeciw Marcinowej Kowkowej"),
])

merge_or_add("Marcinowa", "Pantowa", "Pantowa?", "Kraśnik", "mieszczka, świadek", [
    w(426, 1726, "Pantowa?", "świadek", "zeznaje w inkwizycji Berka Ramorsnego"),
])

merge_or_add("Marcinowa", "Cwikowa", "Cwikowa?", "Kraśnik", "mieszczka", [
    w(426, 1726, "Cwikowa?", "wzmiankowana", "wzmiankowana w zeznaniu Marcinowej Pantowej"),
])

merge_or_add("Antoni", "Wilgocki", "Wilgocki", "Kraśnik / okolica", "szlachcic (Urodzony)", [
    w(426, 1726, "Wilgocki", "świadek", "zeznaje w inkwizycji Berka przeciw Marcinowej Kowkowej i Rochnie"),
    w(449, 1726, "Wilgocki", "sprzedawca chałupki", "sprzedaje chałupkę Kazimierzowi i Ewie Stachowiczom za 46 zł"),
])

merge_or_add("Marcinowa", "Kowkowa", "Kowkowa?", "Kraśnik", "mieszczka", [
    w(426, 1726, "Kowkowa?", "obwiniona", "wzmiankowana w zeznaniu Antoniego Wilgockiego o obronę strony żydowskiej"),
])

merge_or_add("Niewierna", "Rochna", "Rochna", "Kraśnik", "żydówka kraśnicka", [
    w(426, 1726, "Rochna", "uczestniczka", "wzmiankowana w zeznaniu Antoniego Wilgockiego"),
])

merge_or_add("Niewierny", "Marek", "Marek", "Kraśnik", "żyd kraśnicki", [
    w(426, 1726, "Marek", "wzmiankowany", "wzmiankowany na k. 210r"),
])

merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(427, 1726, "Lachman Słomowicz", "powód / wierzyciel", "pozywa sukcesorów Michała Piotrowczyka o 7 zł"),
])

merge_or_add("Michał", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin (zm. przed 1726)", [
    w(427, 1726, "Piotrowczyk", "zmarły dłużnik", "jego sukcesorzy pozwani przez Lachmana Słomowicza o 7 zł"),
])

merge_or_add("Adam", "Lesiecki", "Lesiecki?", "Kraśnik", "mieszczanin", [
    w(427, 1726, "Lesiecki?", "wzmiankowany", "wzmiankowany przy przysiędze w sprawie Lachmana Słomowicza"),
])

merge_or_add("Laybuś", "Ryzykowicz", "Ryzykowicz", "Kraśnik", "żyd kraśnicki, karczmarz", [
    w(427, 1726, "Ryzykowicz", "powód", "prowadzi inkwizycję o zajście Maryanny Koszykowej z Andrzejem Kurkiem"),
    w(428, 1726, "Ryzykowicz", "powód", "dylacja w sporze z Matyjaszem Koszykowiczem"),
    w(429, 1726, "Ryzykowicz", "powód", "prowadzi inkwizycję i otrzymuje nakaz przysięgi w bóżnicy przeciw Koszykowiczowi"),
    w(430, 1726, "Ryzykowicz", "powód", "uzyskuje dekret przeciw Matyjaszowi Koszykowiczowi (apelacja do Asesorii)"),
])

merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin, świadek", [
    w(427, 1726, "Rymarczyk", "świadek", "zeznaje o kłótni Maryanny Koszykowej z Andrzejem Kurkiem o 24 zł u Laybusia"),
])

merge_or_add("Maryanna", "Koszykowa", "Koszykowa", "Kraśnik", "mieszczka", [
    w(427, 1726, "Koszykowa", "strona kłótni", "zarzuca Andrzejowi Kurkowi kradzież 24 zł u Laybusia"),
])

merge_or_add("Andrzej", "Kurek", "Kurek", "Kraśnik", "mieszczanin", [
    w(427, 1726, "Kurek", "oskarżony o kradzież", "pomówiony przez Maryannę Koszykową o kradzież 24 zł"),
    w(435, 1726, "Kurek", "wzmiankowany", "wzmiankowany w sprawie leśnego na k. 214v"),
])

merge_or_add("Szymon", "Olchowski", "Olchowski", "Kraśnik", "dziadek szpitalny", [
    w(428, 1726, "Olchowski", "powód / dziadek szpitalny", "pozywa Marynę Piotrowczykową o 70 zł na nabożeństwo i szpital"),
    w(430, 1726, "Olchowski", "powód", "pozywa Wojciecha Grządkę o pustą ćwierć roli Sobocińskiej"),
    w(431, 1726, "Olchowski", "powód", "uzyskuje dekret w sprawie ćwierci Sobocińskiej (raty do szpitala i na św. Ducha)"),
])

merge_or_add("Maryna", "Piotrowczykowa", "Piotrowczykowa", "Kraśnik", "mieszczka, wdowa po Michale Piotrowczyku", [
    w(428, 1726, "Piotrowczykowa", "pozwana", "rozlicza 70 zł oraz dług 7 zł z Augustynem Piotrowczykiem"),
])

merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(428, 1726, "Piotrowczyk", "strona rozliczeń", "wzmiankowany przy długu wdowy Piotrowczykowej"),
])

merge_or_add("Leybuś", "Chayka", "Leybuś Chayka, Chayka", "Kraśnik", "żyd kraśnicki", [
    w(428, 1726, "Leybuś Chayka", "powód", "skarży Jana Grymuzę i Kazimierza Stachowicza o niestawiennictwo (2 grzywny)"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin", [
    w(428, 1726, "Grymuza", "ukarany za niestawiennictwo", "skazany na 2 grzywny za niestawiennictwo w sprawie Leybusia Chayki"),
])

merge_or_add("Kazimierz", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(428, 1726, "Stachowicz", "ukarany za niestawiennictwo", "skazany na 2 grzywny w sprawie Leybusia Chayki"),
    w(436, 1726, "Stachowicz", "świadek", "zeznaje w inkwizycji Jana Malborskiego o nocy Wielkiego Czwartku"),
    w(449, 1726, "Stachowicz", "nabywca chałupki", "kupuje z żoną Ewą chałupkę od Antoniego Wilgockiego za 46 zł"),
])

merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(428, 1726, "Koszykowicz", "pozwany", "dylacja w sprawie z Laybusiem Ryzykowiczem"),
    w(429, 1726, "Koszykowicz", "pozwany", "pozwany przez Ryzykowicza o zadanie złodziejstwa"),
    w(430, 1726, "Koszykowicz", "pozwany / apelujący", "skazany na 4 grzywny i 3 dni więzienia, apeluje do Asesorii Zamku Zamojskiego"),
])

merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "mieszczanin, burmistrz", [
    w(428, 1726, "Wilczyński", "obejmujący burmistrz", "odbiera rezydencję burmistrzowską od Wawrzyńca Pilaszkowicza 30 III 1726"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "mieszczanin, ustępujący burmistrz", [
    w(428, 1726, "Pilaszkowicz", "ustępujący burmistrz", "oddaje rezydencję Adamowi Wilczyńskiemu 30 III 1726"),
])

merge_or_add("Józef", "Kowalski", "Kowalski", "Kraśnik", "mieszczanin, świadek", [
    w(429, 1726, "Kowalski", "świadek", "zeznaje o słowach Koszykowicza na temat ochrzczonej żydówki Leybusiowej"),
])

merge_or_add("Niewierna", "Leybusiowa", "Leybusiowa", "Kraśnik", "żydówka (ochrzczona)", [
    w(429, 1726, "Leybusiowa", "wzmiankowana", "wspomniana w zeznaniu Józefa Kowalskiego jako ta, co się ochrzciła"),
])

merge_or_add("Ignacy", "Grabowski", "Grabowski", "Kraśnik", "mieszczanin, świadek", [
    w(429, 1726, "Grabowski", "świadek", "potwierdza zeznanie Józefa Kowalskiego w sprawie Ryzykowicza"),
])

merge_or_add("Szymon", "Okoński", "Okoński", "Kraśnik", "mieszczanin", [
    w(429, 1726, "Okoński", "powód", "w sporze z Wojciechem Grządką (dylacja)"),
])

merge_or_add("Wojciech", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(429, 1726, "Grządka", "pozwany", "w sporze z Szymonem Okońskim"),
    w(430, 1726, "Grządka", "pozwany", "pozwany przez Szymona Olchowskiego o ćwierć roli Sobocińskiej"),
    w(431, 1726, "Grządka", "pozwany / apelujący", "skazany na oddanie 30 zł Olchowskiemu, apeluje do Trybunału Zamojskiego"),
])

merge_or_add("Tomasz", "Olchowski", "Olchowski", "Kraśnik", "mieszczanin (zm. przed 1726, syn Szymona)", [
    w(430, 1726, "Olchowski", "zmarły syn / nabywca z 1699 r.", "wzmiankowany zapis z 1699 r. na 240 zł za ćwierć Sobocińską"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin, pisarz / brat cechu kuśnierskiego", [
    w(431, 1726, "Barankowicz", "dłużnik cechowy", "zeznaje dług 50 zł do cechu kuśnierskiego na swoich gruntach"),
    w(432, 1726, "Barankowicz", "dłużnik (autograf)", "podpisuje zapis 50 zł (Jan Barankowicz P.K.)"),
    w(443, 1726, "Barankowicz", "pisarz / wystawca kwitu (autograf)", "wystawia kwit urzędowy dla Marcina Kozy z 6 zł 15 gr"),
])

merge_or_add("Wojciech", "Szafrankowicz", "Szafrankowicz", "Kraśnik", "mieszczanin, wójt", [
    w(431, 1726, "Szafrankowicz", "sprzedawca / dawny wójt", "od niego Jan Barankowicz kupił grunty przy niwce Fotowskiej"),
])

merge_or_add("Stanisław", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(432, 1726, "Zdyb", "brat / spadkobierca", "zawiera ugodę spadkową z bratem Andrzejem Zdybem (10 zł)"),
])

merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(432, 1726, "Zdyb", "brat / spadkobierca (krzyżyk)", "kwituje brata Stanisława z 10 zł spadku i stawia znak krzyża"),
])

merge_or_add("Jan", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(432, 1726, "Zdyb", "brat / spadkobierca", "wzmiankowany w ugodzie spadkowej braci Stanisława i Andrzeja Zdybów"),
    w(440, 1726, "Zdyb", "komplanator / sąsiad", "pośredniczy w komplanacji Jana Chordejowskiego z Marcinem Kozą"),
])

merge_or_add("Paweł", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(433, 1726, "Tokarczyk", "powód", "w sporze z bratem Kazimierzem Tokarczykiem o garniec gorzałki"),
    w(449, 1726, "Tokarczyk", "poszkodowany / pozwany", "obdukcja przeciw Mikołajowi Nowaczkowi i wzajemna protestacja o czary"),
])

merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(433, 1726, "Tokarczyk", "pozwany", "godzi się z bratem Pawłem Tokarczykiem przed sądem (6 grzywien wadium)"),
])

merge_or_add("Matyjasz", "Janikowski", "Janikowski?", "Kraśnik / okolica", "pracowity (poddany / przedmieszczanin)", [
    w(433, 1726, "Janikowski?", "protestujący", "protestuje przed Wielkanocą 1726 przeciw Grzegorzowi Rycierzowi"),
    w(434, 1726, "Janikowski?", "protestujący", "dalszy ciąg skargi o pobicie dwiema szynami żelaza podczas jarmarku"),
])

merge_or_add("Grzegorz", "Rycierz", "Rycierz", "Kraśnik", "przedmieszczanin kraśnicki", [
    w(433, 1726, "Rycierz", "oskarżony", "oskarżony przez Matyjasza Janikowskiego o pobicie"),
    w(434, 1726, "Rycierz", "oskarżony", "dalszy ciąg sprawy o pobicie na jarmarku"),
])

merge_or_add("Kazimierz", "Grządka", "Grządka?", "Kraśnik", "szlachcic / mieszczanin", [
    w(434, 1726, "Grządka?", "protestujący", "protestuje przed Wielkanocą 1726 przeciw Bartoszowi Zdybowi i Wawrzyńcowi Jardzykowi"),
])

merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "przedmieszczanin kraśnicki", [
    w(434, 1726, "Zdyb", "oskarżony", "oskarżony przez Kazimierza Grządkę o zatrzymanie konia na rynku"),
    w(450, 1726, "Zdyb", "poszkodowany", "składa obdukcję ran przeciw Marcinowi Ryssakowi"),
])

merge_or_add("Wawrzyniec", "Jardzyk", "Jardzyk", "Kraśnik", "przedmieszczanin kraśnicki", [
    w(434, 1726, "Jardzyk", "oskarżony", "oskarżony przez Kazimierza Grządkę i Szymona Stankiewicza o najście i zniewagi"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "mieszczanin, burmistrz", [
    w(434, 1726, "Szymon Stankiewicz", "protestujący", "protestuje o najście domu i zniewagi przez Wawrzyńca Jardzyka"),
])

merge_or_add("Jan", "Gołęb", "Gołęb?", "Piaski (Kraśnik)", "wójt z Przedmieścia Piaski", [
    w(434, 1726, "Gołęb?", "powód / wójt", "na jego instancję wysłuchano inkwizycję w sprawie leśnego"),
])

merge_or_add("Matyjasz", "Kołacz", "Kołacz?", "Piaski (Kraśnik)", "pracowity, świadek", [
    w(434, 1726, "Kołacz?", "świadek", "zeznaje w inkwizycji wójta Jana Gołębia"),
])

merge_or_add("Marcinowa", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(435, 1726, "Kępina", "protestująca", "protestuje przeciw Mikołajowej Okoniowej o rozdrapanie ust na rynku"),
])

merge_or_add("Mikołajowa", "Okoniowa", "Okoniowa", "Kraśnik", "mieszczka", [
    w(435, 1726, "Okoniowa", "oskarżona", "oskarżona przez Marcinową Kępinę o rozdrapanie wargi na rynku"),
])

merge_or_add("Adam", "Potokowicz", "Adam Potokowicz", "Kraśnik", "mieszczanin", [
    w(435, 1726, "Adam Potokowicz", "protestujący", "protestuje przeciw Matyjaszowi Kidaczowi o wyzwiska wobec żony"),
    w(436, 1726, "Adam Potokowicz", "powód", "w sporze z Matyjaszem Kidaczem o 22 zł długu (dylacja)"),
    w(440, 1726, "Adam Potokowicz", "komplanator", "pośredniczy w ugodzie Jana Chordejowskiego z Marcinem Kozą"),
])

merge_or_add("Matyjasz", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin", [
    w(435, 1726, "Kidacz", "oskarżony", "oskarżony przez Adama Potokowicza o zniewagi"),
    w(436, 1726, "Kidacz", "pozwany", "pozwany przez Adama Potokowicza o 22 zł długu"),
    w(437, 1726, "Kidacz", "dłużnik", "skazany na spłatę 50 zł w 4 ratach Janowi Chudzikowi (z 71 zł długu)"),
    w(438, 1726, "Kidacz", "dłużnik (dublet)", "wzmiankowany na dublecie fol. 215v"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin, wójt / sędzia", [
    w(435, 1726, "Frankiewicz", "wzmiankowany sędzia", "wzmiankowany w protestacji Adama Potokowicza"),
])

merge_or_add("Stanisław", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin", [
    w(435, 1726, "Kidacz", "intromitowany", "uzyskuje intromisję na ogródek Kanaskowski (30 zł długu Wojciecha Zdyba)"),
])

merge_or_add("Wojciech", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(435, 1726, "Zdyb", "dłużnik", "jego dług 30 zł ciążył na ogródku Kanaskowskim"),
    w(436, 1726, "Zdyb", "wierzyciel", "wzmiankowany przy długu Stanisława Grymuzy i Marcina Kozy"),
])

merge_or_add("Marcin", "Koza", "Marcin Koza", "Kraśnik", "mieszczanin", [
    w(436, 1726, "Marcin Koza", "mąż wdowy po Grymuzie", "wzmiankowany przy intromisji i długu u Wojciecha Zdyba"),
    w(437, 1726, "Marcin Koza", "pozwany", "w sporze z Janem Chordejowskim (dylacja)"),
    w(438, 1726, "Marcin Koza", "pozwany (dublet)", "wzmiankowany na dublecie fol. 215v"),
    w(440, 1726, "Marcin Koza", "strona komplanacji", "zawiera ugodę z Janem Chordejowskim o grunt i 6 zł kosztów"),
    w(442, 1726, "Marcin Koza", "pozwany", "wyrok w sprawie ogródka Więckowskiego przeciw Janowi Chordejowskiemu"),
    w(443, 1726, "Marcin Koza", "kwitowany", "otrzymuje kwit urzędowy od Jana Barankowicza na 6 zł 15 gr"),
    w(445, 1726, "Marcin Koza", "pozwany", "wyrok w sprawie kontraktu mieszkania z Antonim Nowackim (20 zł)"),
    w(446, 1726, "Marcin Koza", "pozwany", "zobowiązany przez żonę do oddania 10 zł 22 gr Nowackiemu po przysiędze"),
    w(447, 1726, "Marcin Koza", "protestujący", "protestuje z żoną przeciw małżonce Antoniego Nowackiego o konfuzję"),
    w(448, 1726, "Marcin Koza", "strona", "sprawa z Antonim Nowackim przed św. Trójcą 1726"),
])

merge_or_add("Stanisław", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin (zm. przed 1726)", [
    w(436, 1726, "Grymuza", "zmarły", "wzmiankowany jako poprzedni mąż żony Marcina Kozy"),
    w(442, 1726, "Grymuza", "zmarły ojczym", "wzmiankowany jako ojczym Ignacego Więckowskiego"),
])

merge_or_add("Józef", "Latosiewicz", "Latosiewicz?", "Kraśnik", "mieszczanin", [
    w(436, 1726, "Latosiewicz?", "intromitowany", "przeprowadza intromisję na ogród za Bramą Lubelską po rodzicach"),
])

merge_or_add("Jan", "Malborski", "Malborski", "Kraśnik", "mieszczanin / szlachcic", [
    w(436, 1726, "Malborski", "powód", "prowadzi inkwizycję po św. Stanisławie 1726 o zajście w Wielki Czwartek"),
    w(437, 1726, "Malborski", "powód", "dalsze zeznania w jego inkwizycji (Szymon Dudek)"),
    w(438, 1726, "Malborski", "powód (dublet)", "wzmiankowany na dublecie fol. 215v"),
    w(439, 1726, "Malborski", "powód", "zeznanie żyda Lawka Abramowicza w jego inkwizycji"),
])

merge_or_add("Szymon", "Dudek", "Dudek", "Kraśnik", "mieszczanin, świadek", [
    w(437, 1726, "Dudek", "świadek", "zeznaje w sprawie Jana Malborskiego"),
    w(438, 1726, "Dudek", "świadek (dublet)", "wzmiankowany na dublecie fol. 215v"),
])

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "mieszczanin, pisarz / nabywca gruntu", [
    w(437, 1726, "Chordejowski", "powód", "w sporze z Marcinem Kozą (dylacja)"),
    w(438, 1726, "Chordejowski", "powód (dublet)", "wzmiankowany na dublecie fol. 215v"),
    w(440, 1726, "Chordejowski", "strona komplanacji", "zawiera komplanację z Marcinem Kozą"),
    w(442, 1726, "Chordejowski", "powód", "wyrok w sprawie ogródka Więckowskiego z Marcinem Kozą"),
    w(443, 1726, "Chordejowski", "powód / apelujący", "sprawa apelacji do Trybunału Najwyższego o ogródek Więckowski"),
])

merge_or_add("Jan", "Chudzik", "Chudzik", "Kraśnik", "mieszczanin, wierzyciel", [
    w(437, 1726, "Chudzik", "powód / wierzyciel", "uzyskuje dekret ratalny przeciw Matyjaszowi Kidaczowi na 50 zł"),
    w(438, 1726, "Chudzik", "powód (dublet)", "wzmiankowany na dublecie fol. 215v"),
    w(443, 1726, "Chudzik", "sąsiad / strona", "wzmiankowany w kwicie Jana Barankowicza dla Marcina Kozy"),
])

merge_or_add("Niewierny", "Boruch", "Boruch", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(437, 1726, "Boruch", "wierzyciel", "jego synowi przypada 12 zł prowizji z długu Matyjasza Kidacza"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(437, 1726, "Biegaj", "powód", "początek sprawy przeciw Grzegorzowi Janowskiemu"),
    w(438, 1726, "Biegaj", "powód (dublet)", "wzmiankowany na dublecie fol. 215v"),
    w(439, 1726, "Biegaj", "powód", "uzyskuje dekret przeciw Grzegorzowi Janowskiemu o zamianę konia"),
    w(444, 1726, "Biegaj", "protestujący", "protestuje przeciw Wojciechowi Kawce o pobicie syna na pastwisku"),
    w(445, 1726, "Biegaj", "powód", "prowadzi inkwizycję o szkody na łąkach i sianie"),
    w(446, 1726, "Biegaj", "powód", "uzyskuje dekret przeciw Wojciechowi Kawce o pobicie syna"),
    w(447, 1726, "Biegaj", "powód", "wygrywa sprawę z Jakubem Trojczakiem o szynę żelaza"),
])

merge_or_add("Grzegorz", "Janowski", "Janowski?", "Kraśnik", "mieszczanin", [
    w(439, 1726, "Janowski?", "pozwany", "skazany na więzienie i przeprosiny w sporze ze Stanisławem Biegajem o konia"),
])

merge_or_add("Lawek", "Abramowicz", "Lawek Abramowicz", "Kraśnik", "żyd kraśnicki, obywatel", [
    w(439, 1726, "Lawek Abramowicz", "świadek", "zeznaje w inkwizycji Jana Malborskiego o procesji w Wielki Czwartek"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń", "Kraśnik", "mieszczanin, cechmistrz szewski", [
    w(439, 1726, "Okoń", "cechmistrz szewski / powód", "pozywa Grzegorza Pilaszkiewicza o nieposłuszeństwo cechowe"),
])

merge_or_add("Marcin", "Kołyski", "Kołyski?", "Kraśnik", "mieszczanin, cechmistrz szewski", [
    w(439, 1726, "Kołyski?", "cechmistrz szewski / powód", "występuje z Mikołajem Okoniem przeciw Grzegorzowi Pilaszkiewiczowi"),
])

merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin, brat cechowy", [
    w(439, 1726, "Pilaszkiewicz", "skazany", "skazany na 20 zł i tydzień więzienia za nieposłuszeństwo w cechu szewskim"),
])

merge_or_add("Szymon", "Lulakowski", "Lulakowski?", "Kraśnik", "kantor", [
    w(440, 1726, "Lulakowski?", "komplanator / kantor", "pośredniczy w komplanacji Jana Chordejowskiego z Marcinem Kozą"),
])

merge_or_add("Michał", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(440, 1726, "Grządka", "komplanator", "pośredniczy w ugodzie Chordejowskiego z Kozą"),
])

merge_or_add("Adam", "Płownik", "Płownik", "Kraśnik", "mieszczanin", [
    w(440, 1726, "Płownik", "poszkodowany", "składa obdukcję ran po pobiciu kłonicą przez Andrzeja Pionka"),
    w(444, 1726, "Płownik", "powód", "uzyskuje dekret przeciw Andrzejowi Pionkowi (3 grzywny, 3 dni więzienia)"),
])

merge_or_add("Andrzej", "Pionek", "Pionek", "Kraśnik", "mieszczanin", [
    w(440, 1726, "Pionek", "obwiniony", "obwiniony w obdukcji Adama Płownika o pobicie kłonicą"),
    w(444, 1726, "Pionek", "skazany", "skazany na 3 grzywny i 3 dni więzienia w sprawie Adama Płownika"),
])

merge_or_add("Wojciech", "Chomula", "Chomula", "Wyżnica / okolica", "pracowity (poddany / chłop)", [
    w(441, 1726, "Chomula", "poszkodowany", "składa szczegółową obdukcję ran po pobiciu kijami wraz z synem Jędrzejem"),
])

merge_or_add("Jędrzej", "Chomula", "Chomula", "Wyżnica / okolica", "pracowity (syn Wojciecha Chomuli)", [
    w(441, 1726, "Chomula", "poszkodowany", "składa z ojcem Wojciechem obdukcję ran po pobiciu"),
])

merge_or_add("Wojciech", "Steczyk", "Steczyk", "Wyżnica / okolica", "pracowity", [
    w(441, 1726, "Steczyk", "obwiniony", "obwiniony o pobicie Wojciecha i Jędrzeja Chomulów"),
])

merge_or_add("Matyjasz", "Grotko", "Grotko", "Wyżnica / okolica", "pracowity", [
    w(441, 1726, "Grotko", "obwiniony", "współobwiniony w obdukcji Chomulów"),
])

merge_or_add("Szczepan", "Steczyk", "Steczyk", "Wyżnica / okolica", "pracowity", [
    w(441, 1726, "Steczyk", "obwiniony", "współobwiniony w obdukcji Chomulów"),
])

merge_or_add("Jędrzej", "Młynarczyk", "Młynarczyk", "Kraśnik / okolica", "pracowity", [
    w(441, 1726, "Młynarczyk", "powód", "pozywa Adama Głowackiego o zabraną jałowicę"),
    w(442, 1726, "Młynarczyk", "powód", "uzyskuje dekret na 4 zł od Adama Głowackiego"),
])

merge_or_add("Adam", "Głowacki", "Głowacki", "Kraśnik", "mieszczanin", [
    w(441, 1726, "Głowacki", "pozwany", "pozwany przez Jędrzeja Młynarczyka o jałowicę oddaną burgrabiemu"),
    w(442, 1726, "Głowacki", "skazany", "skazany na zapłatę 4 zł Jędrzejowi Młynarczykowi"),
])

merge_or_add("J.M. Pan", "Rynas", "Rynas?", "Kraśnik / okolica", "burgrabia klucza kraśnickiego", [
    w(441, 1726, "Rynas?", "wzmiankowany burgrabia", "wzmiankowany jako Pan Rynas / burgrabia w sprawie jałowicy"),
])

merge_or_add("Ignacy", "Więckowski", "Więckowski", "Kraśnik", "mieszczanin (sukcesor ogródka Więckowskiego)", [
    w(442, 1726, "Więckowski", "sukcesor", "sukcesor ogródka Więckowskiego, którego ojczymem był Stanisław Grymuza"),
])

merge_or_add("Tomasz", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(443, 1726, "Trojczak", "sąsiad / strona", "wzmiankowany w kwicie Jana Barankowicza dla Marcina Kozy"),
])

merge_or_add("Samson", "Dawidowicz", "Samson Dawidowicz", "Kraśnik", "żyd kraśnicki, nabywca placu", [
    w(443, 1726, "Samson Dawidowicz", "obdarowany / nabywca placu", "otrzymuje z żoną pusty plac wymierzony przez urząd obok Jana Potokowicza"),
])

merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(443, 1726, "Potokowicz", "sąsiad graniczny", "sąsiad pustego placu nadanego Samsonowi Dawidowiczowi"),
])

merge_or_add("Wojciech", "Kawka", "Kawka", "Kraśnik", "mieszczanin", [
    w(444, 1726, "Kawka", "oskarżony", "oskarżony przez Stanisława Biegaja o pobicie syna na pastwisku"),
    w(446, 1726, "Kawka", "pozwany", "w procesie ze Stanisławem Biegajem o pobicie syna i szkody"),
    w(447, 1726, "Kawka", "pozwany", "zakończenie wyroku ze Stanisławem Biegajem"),
])

merge_or_add("(nieznany z imienia)", "Młynarz Podleski", "Podleski?", "Podlesie (Kraśnik)", "młynarz na Podlesiu", [
    w(445, 1726, "Podleski?", "świadek", "zeznaje w inkwizycji Stanisława Biegaja o szkodach na łąkach"),
])

merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "mieszczanin", [
    w(445, 1726, "Nowacki", "powód", "pozywa Marcina Kozę o rozliczenie kontraktu najmu mieszkania (20 zł)"),
    w(446, 1726, "Nowacki", "powód", "uzyskuje dekret na 10 zł 22 gr po przysiędze żony Marcina Kozy"),
    w(447, 1726, "Nowacki", "mąż pozwanej", "przedmiot protestacji Marcina Kozy przeciw żonie Nowackiego"),
    w(448, 1726, "Nowacki", "pozwany", "w sprawie z Marcinem Kozą przed św. Trójcą 1726"),
])

merge_or_add("Matyjasz", "Korczak", "Korczak", "Kraśnik", "dworski", [
    w(446, 1726, "Korczak", "oskarżony", "oskarżony przez Stanisława Relianka o dobycie szabli i zranienie palca u Jana Dawidowicza"),
])

merge_or_add("Jan", "Dawidowicz", "Dawidowicz", "Kraśnik", "mieszczanin, gospodarz", [
    w(446, 1726, "Dawidowicz", "gospodarz", "w jego gospodzie doszło do zajścia z udziałem Stanisława Relianka i Matyjasza Korczaka"),
])

merge_or_add("Jakub", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(447, 1726, "Trojczak", "pozwany", "nakazany do odkupienia szyny żelaza Stanisławowi Biegajowi"),
])

merge_or_add("Stanisław", "Mędałka", "Mędałka", "Kraśnik", "mieszczanin", [
    w(447, 1726, "Mędałka", "oskarżony", "oskarżony przez Stanisława Relianka o zniewagę żony"),
    w(450, 1726, "Mędałka", "uczestnik zwady", "wzmiankowany w zeznaniu Jana Skrzypka o zwadzie z Reliankiem"),
])

merge_or_add("Matyjasz", "Frustek", "Frustek?", "Kraśnik", "mieszczanin", [
    w(448, 1726, "Frustek?", "powód", "występuje przeciw Kazimierzowi Olchowskiemu"),
])

merge_or_add("Kazimierz", "Olchowski", "Olchowski?", "Kraśnik", "mieszczanin", [
    w(448, 1726, "Olchowski?", "pozwany", "pozwany przez Matyjasza Frustka"),
])

merge_or_add("Jan", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(448, 1726, "Jardzyk", "powód", "uzyskuje 10 zł odszkodowania od Jana Boguty za okaleczoną świnię"),
])

merge_or_add("Jan", "Boguta", "Boguta", "Kraśnik", "mieszczanin", [
    w(448, 1726, "Boguta", "pozwany", "skazany na 10 zł za okaleczenie świni Jana Jardzyka"),
])

merge_or_add("Jakub", "Gostyński", "Gostyński?", "Kraśnik", "pisarz / podpisujący", [
    w(448, 1726, "Gostyński?", "podpisujący", "podpisany pod dekretem na k. 220v"),
])

merge_or_add("Antoniowa", "Nowacka", "Nowacka", "Kraśnik", "mieszczka, żona Antoniego Nowackiego", [
    w(449, 1726, "Nowacka", "poszkodowana", "składa obdukcję ran przeciw Marcinowej Kozie"),
])

merge_or_add("Marcinowa", "Koza", "Koza", "Kraśnik", "mieszczka, żona Marcina Kozy", [
    w(449, 1726, "Koza", "obwiniona", "obwiniona w obdukcji Antoniowej Nowackiej"),
])

merge_or_add("Mikołaj", "Nowaczek", "Nowaczek", "Kraśnik", "mieszczanin", [
    w(449, 1726, "Nowaczek", "obwiniony / protestujący", "obwiniony przez Pawła Tokarczyka i protestujący z żoną o wyzwiska o czary"),
])

merge_or_add("Ewa", "Stachowiczowa", "Stachowiczowa", "Kraśnik", "mieszczka, żona Kazimierza Stachowicza", [
    w(449, 1726, "Stachowiczowa", "nabywca chałupki", "kupuje z mężem Kazimierzem chałupkę od Antoniego Wilgockiego za 46 zł"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(450, 1726, "Relianek", "powód", "prowadzi inkwizycję w wigilię Nawiedzenia NMP 1726 (świadek Jan Skrzypek)"),
])

merge_or_add("Jan", "Skrzypek", "Skrzypek", "Rzeczyca Księża", "mieszkaniec Rzeczycy Księżej, świadek", [
    w(450, 1726, "Skrzypek", "świadek", "zeznaje pod przysięgą o zwadzie Relianka z Mędałką, Jardzykiem i Pawłowskim"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(450, 1726, "Jardzyk", "uczestnik zajścia", "wykręca gołą szablę Pawłowskiemu podczas zwady w gospodzie"),
])

merge_or_add("(nieznany z imienia)", "Pawłowski", "Pawłowski", "Kraśnik / okolica", "szlachcic / uczestnik zwady", [
    w(450, 1726, "Pawłowski", "napastnik", "dobywa szabli w zwadzie z Reliankiem, rozbrojony przez Wojciecha Jardzyka"),
])

merge_or_add("Maryasz", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin, sprzedawca gruntu", [
    w(450, 1726, "Kidacz", "sprzedawca gruntu", "sprzedaje grunt z chałupą i stodołą Błażejowi Jasińskiemu i Katarzynie Jardzykowej za 100 zł"),
])

merge_or_add("Błażej", "Jasiński", "Jasiński?", "Kraśnik", "mieszczanin, nabywca gruntu", [
    w(450, 1726, "Jasiński?", "nabywca gruntu", "kupuje z żoną Katarzyną Jardzykową grunt z chałupą i stodołą za 100 zł"),
])

merge_or_add("Katarzyna", "Jardzykowa", "Jardzykowa", "Kraśnik", "mieszczka, nabywca gruntu", [
    w(450, 1726, "Jardzykowa", "nabywca gruntu", "kupuje z Błażejem Jasińskim grunt z chałupą i stodołą od Maryasza Kidacza za 100 zł"),
])

merge_or_add("Marcin", "Ryssak", "Ryssak?", "Kraśnik", "mieszczanin", [
    w(450, 1726, "Ryssak?", "obwiniony", "obwiniony o pobicie w obdukcji Bartosza Zdyba"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 18 (skany >= 426)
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
    if int(rec["nr_skanu"]) < 426:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part18.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part18.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part18.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 18: {total_tokens}/{total_tokens} (100%).")
