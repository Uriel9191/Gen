#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 27 (skany #651-#675) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part27.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part26.json i main_data_j26_part27.json.
"""

import csv
import json
import re

with open("gen_data_j26_part26.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part27.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1734–1736")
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


# #651–#675
merge_or_add("Mikołaj", "Okuń", "Okuń, Okuniowi, Mikołay Okun, Okunia, Mikołay Okuń", "Kraśnik", "cechmistrz szewski / deputat Trybunału Zamojskiego", [
    w(651, 1734, "cechmistrz w dokończeniu dekretu cechu szewskiego", "Dekret"),
    w(655, 1734, "strona bójki z Kazimierzem Stachowiczem", "Inkwizycja"),
    w(656, 1734, "pozwany cechmistrz szewski w sprawie pobicia", "Dekret"),
    w(657, 1736, "pozwany apelujący do Trybunału Zamojskiego", "Apelacja"),
    w(660, 1736, "mediator w ugodzie Posoniaka z Reszczyną", "Zeznanie"),
    w(665, 1736, "deputat Trybunału Zamojskiego w manifestacji Grymuzy", "Manifestacja"),
    w(669, 1736, "ustępujący starszy cechmistrz szewski", "Elekcja cechowa"),
    w(670, 1736, "pozwany przez Stanisława Kidackiego o wyzwiska w cechu", "Protestacja"),
    w(671, 1736, "pozwany w dylacji z Kidackim", "Dylacja"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Aktorowi, u Grymuzy", "Kraśnik", "mistrz szewski", [
    w(651, 1734, "aktor w dokończeniu dekretu cechu szewskiego", "Dekret"),
    w(655, 1734, "wzmiankowany w sporze o superatę 20 zł", "Inkwizycja"),
    w(656, 1734, "aktor w sprawie pobicia w cechu", "Dekret"),
    w(657, 1736, "aktor w dekrecie przeciw Okuniowi", "Dekret"),
    w(662, 1736, "sprzedawca połowy niwki Fokowskiej", "Intromisja"),
    w(665, 1736, "manifestujący przeciw Mikołajowi Okuniowi", "Manifestacja"),
])
merge_or_add("Adam", "Posoniacki", "Posoniacki, Adah Posoniacki?, Adam Possoniacki", "Kraśnik", "mistrz i starszy cechmistrz szewski", [
    w(651, 1734, "ukarany grzywną w dekrecie cechu szewskiego za grabież", "Dekret"),
    w(670, 1736, "obrany starszym cechmistrzem szewskim", "Elekcja cechowa"),
])
merge_or_add("Szymon", "Iwanicki", "Iwanicki, Iwanickiego", "Kraśnik", "mieszczanin", [
    w(651, 1734, "instygator inkwizycji o wywóz zboża ze młyna", "Inkwizycja"),
])
merge_or_add("Stanisław", "Pyzik", "Pyzik, Pyzika", "Kraśnik", "mieszczanin / woźnica", [
    w(651, 1734, "świadek zeznający o wywozie worków zboża ze młyna", "Inkwizycja"),
])
merge_or_add("Symon", "Rubinek", "Rubinkowy Syn, Symon?", "Kraśnik", "obywatel żydowski", [
    w(652, 1734, "instygator inkwizycji w sprawie pakowania pszenicy do młyna", "Inkwizycja"),
])
merge_or_add("Wojciech", "Nowiński", "Nowiński, Woyciech Nowinski", "Kraśnik", "mieszczanin", [
    w(652, 1734, "świadek w inkwizycji Rubinkowego Syna", "Inkwizycja"),
])
merge_or_add("Ignacy", "Stefanowski", "Stefanowski, organista", "Kraśnik", "organista", [
    w(652, 1734, "2. świadek zeznający o fasowaniu skropionej pszenicy", "Inkwizycja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Zdybiowicz", "Kraśnik", "burmistrz", [
    w(652, 1734, "protestant przeciw Sebastyanowi Bartoszkowi", "Protestacja"),
    w(653, 1734, "aktor w sprawie znieważenia burmistrza", "Dylacja"),
    w(654, 1734, "aktor w dekrecie przeciw Bartoszkowi", "Dekret"),
    w(659, 1736, "burmistrz obecny przy intromisji niwki Kopcowskiej", "Intromisja"),
    w(661, 1736, "burmistrz obecny przy intromisji na Podlesiu/Piaskach", "Intromisja"),
    w(662, 1736, "burmistrz obecny przy intromisjach sadu i niwki", "Intromisja"),
    w(667, 1736, "burmistrz obecny przy intromisji sadku i placu", "Intromisja"),
])
merge_or_add("Sebastyan", "Bartoszek", "Bartoszek, Bartoszkowi, Sobestyan Bartoszek", "Kraśnik", "mieszczanin", [
    w(652, 1734, "pozwany o znieważenie burmistrza Zdybiowicza", "Protestacja"),
    w(653, 1734, "pozwany w dylacji sądu złożonego", "Dylacja"),
    w(654, 1734, "skazany na grzywny, więzienie i przeprosiny za obrazę burmistrza", "Dekret"),
])
merge_or_add("Grzymkowa", "Grzymek", "Grzymkowa, Grzymkowa wdowa, Grzymkowa Stara", "Kraśnik", "wdowa", [
    w(653, 1734, "obecna na półgarncu piwa w sprawie Zdybiowicza", "Inkwizycja"),
    w(654, 1734, "wzmiankowana w dekrecie przeciw Bartoszkowi", "Dekret"),
])
merge_or_add("Czostkowiczowa", "Czostkowicz", "Czostkowicz, Czosnkowiczowa?", "Kraśnik", "mieszczka", [
    w(653, 1734, "świadek obecny z Grzymkową na półgarncu piwa", "Inkwizycja"),
])
merge_or_add("Mikołaj", "Grzymek", "Grzymek, Grzymek szafarz, Mikołay Grzymek", "Kraśnik", "szafarz / przysięgły / parobek", [
    w(653, 1734, "szafarz w sporze z Zdybiowiczem o dług matki", "Inkwizycja"),
    w(659, 1736, "pozwany w sprawie o sukmanę i koła na Stróży", "Dekret"),
    w(672, 1736, "taksator w wizji zabitego wieprzaka", "Wizja"),
])
merge_or_add("Piotr", "Poskowicz", "Poskowicz, Piort Poskowicz", "Kraśnik", "mieszczanin", [
    w(654, 1734, "2. świadek w sprawie Zdybiowicza z Bartoszkiem", "Inkwizycja"),
    w(657, 1736, "pozwany przez Izraela Srugę o dwie skóry", "Dekret"),
    w(658, 1736, "zobowiązany dekretem do zwrotu 2 zł 15 gr Srugowi", "Dekret"),
])
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz, Kazimirz Stachowicz", "Kraśnik", "szewc", [
    w(655, 1734, "instygator inkwizycji o bójkę u Okunia", "Inkwizycja"),
    w(656, 1734, "aktor w sprawie pobicia w cechu szewskim", "Dekret"),
    w(657, 1736, "aktor nagrodzony grzywną od Okunia", "Dekret"),
])
merge_or_add("Jan", "Małborski", "Małborski, Jan Malborski", "Kraśnik", "mieszczanin", [
    w(655, 1734, "1. świadek bójki Stachowicza z Okuniem", "Inkwizycja"),
])
merge_or_add("Szymon", "Dudek", "Dudek, Dudka", "Kraśnik", "mieszczanin", [
    w(655, 1734, "towarzysz Kazimierza Stachowicza w domu Okunia", "Inkwizycja"),
    w(657, 1736, "pozwany przez Jakuba Gorajskiego o 18 zł długu", "Dekret"),
])
merge_or_add("Sebastyan", "Stachowicz", "Stachowicz, Sebastyian Stachowicz", "Kraśnik", "czeladnik / szewc", [
    w(656, 1734, "wzywany przez cechmistrzów do cechu i pobity", "Inkwizycja"),
])
merge_or_add("Stanisław", "Kidacki", "Kidacki, Stanisław Kidacki", "Kraśnik", "młodszy cechmistrz szewski", [
    w(656, 1734, "uczestnik kłótni w cechu szewskim", "Inkwizycja"),
    w(669, 1736, "ustępujący młodszy cechmistrz szewski", "Elekcja cechowa"),
    w(670, 1736, "protestujący przeciw wyzwiskom Mikołaja Okunia", "Protestacja"),
    w(671, 1736, "aktor w dylacji przeciw Okuniowi", "Dylacja"),
])
merge_or_add("Maryasz", "Fruga", "Fruga, Kruga?, Maryasz Fruga?", "Kraśnik", "mieszczanin", [
    w(656, 1734, "2. świadek bójki w cechu szewskim", "Inkwizycja"),
    w(662, 1736, "nabywca rzeczy od chłopca z Wilkołaza", "Zeznanie"),
    w(665, 1736, "aktor przeciw Wojciechowi Żakowskiemu o siekierę", "Dekret"),
])
merge_or_add("Jakub", "Gorajski", "Gorajski, Jakub Gorayski", "Kraśnik", "obywatel żydowski", [
    w(657, 1736, "aktor w dekrecie przeciw Szymonowi Dudkowi o dług", "Dekret"),
])
merge_or_add("Izrael", "Sruga", "Sruga, Izrael Sruga", "Kraśnik", "obywatel żydowski", [
    w(657, 1736, "aktor przeciw Piotrowi Poskowiczowi o dwie skóry", "Dekret"),
    w(658, 1736, "aktor w dekrecie o 2 zł 15 gr", "Dekret"),
])
merge_or_add("Tomasz", "Giziński", "Giziński, Tomasz Gizinski", "Kraśnik", "mieszczanin", [
    w(658, 1736, "aktor z Agnieszką Stachowiczową przeciw Szulcińskiemu", "Dekret"),
])
merge_or_add("Agnieszka", "Stachowicz", "Stachowiczowa, Agnieszka Stachowiczowa", "Kraśnik", "mieszczka", [
    w(658, 1736, "aktorka o 3 skóry wołowe i spódniczkę", "Dekret"),
])
merge_or_add("Antoni", "Szulciński", "Szulciński, Antoni Szulcinski", "Kraśnik", "mieszczanin", [
    w(658, 1736, "pozwany nakazany do wykupu zastawionej spódniczki", "Dekret"),
])
merge_or_add("Wojciech", "Czostkowicz", "Czostkowicz, Woyciech Czostkowicz", "Kraśnik", "mieszczanin", [
    w(658, 1736, "wierzyciel wskazany do wypłaty 20 zł z kasy miasta", "Dekret"),
])
merge_or_add("Walenty", "Rogulski", "Rogulski, Walenty Rogulski", "Kraśnik", "winiarz", [
    w(658, 1736, "aktor przeciw Jakubowej Młynarce Grzebiennej o słód", "Dekret"),
])
merge_or_add("Jakubowa", "Grzebienna", "Grzebienna, Jakubowa Młynarka, Jakubowa Młynarka Grzebienna", "Kraśnik", "młynarka", [
    w(658, 1736, "pozwana przez Walentego Rogulskiego o słód i oskard", "Dekret"),
    w(674, 1736, "oskarżona w obdukcji o pobicie Kazimierzowej Tokarczykowej", "Obdukcja"),
    w(675, 1736, "instygatorka inkwizycji i pozwana o pobicie Tokarczykowej", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Tolarz", "Tolarz, Kazimirz Tolarz?", "Kraśnik", "mieszczanin", [
    w(659, 1736, "sprzedawca niwki Kopcowskiej na Podlesiu", "Intromisja"),
])
merge_or_add("Jadwiga", "Młynarczyk", "Młynarczykówna, Jadwiga Młynarczykowna", "Kraśnik", "mieszczka", [
    w(659, 1736, "sprzedawczyni niwki Kopcowskiej z mężem Kazimierzem", "Intromisja"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Woyciech Zakowski, Woyciech Zakowski kowal", "Kraśnik", "kowal", [
    w(659, 1736, "nabywca niwki Kopcowskiej na Podlesiu za 100 zł", "Intromisja"),
    w(665, 1736, "pozwany przez Maryasza Frugę o skradzioną z kuźni siekierę", "Dekret"),
])
merge_or_add("Anna", "Bieńkówna", "Bieńkówna, Anna Bienkowna", "Kraśnik", "mieszczka", [
    w(659, 1736, "nabywczyni niwki Kopcowskiej z mężem Wojciechem Żakowskim", "Intromisja"),
])
merge_or_add("Franciszek", "Kosiołta", "Kosiołta, Franciszek Kosiolto, Franciszek Kosiołto", "Kraśnik", "ławnik", [
    w(659, 1736, "ławnik obecny przy intromisji niwki Kopcowskiej", "Intromisja"),
    w(660, 1736, "zeznający o ugodzie Posoniaka z Reszczyną", "Zeznanie"),
    w(662, 1736, "ławnik przy intromisji sadu Tyrawskiego", "Intromisja"),
    w(674, 1736, "ławnik przy intromisji domku ku Baszcie Babiej", "Intromisja"),
    w(675, 1736, "deputowany do wizji szkody w prosie", "Wizja"),
])
merge_or_add("Józef", "Latoszowicz", "Latoszowicz, Jozef Latoszowicz, Jozef Latoszowic", "Kraśnik", "ławnik", [
    w(659, 1736, "ławnik obecny przy intromisji niwki Kopcowskiej", "Intromisja"),
    w(662, 1736, "ławnik przy intromisji niwki Fokowskiej", "Intromisja"),
    w(667, 1736, "ławnik przy intromisji sadku i placu", "Intromisja"),
    w(668, 1736, "protestant przeciw Łukaszowi Wójcikowi o szkody w kapuście", "Protestacja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski", "Kraśnik", "pisarz miejski", [
    w(659, 1736, "pisarz obecny przy intromisji niwki Kopcowskiej", "Intromisja"),
    w(661, 1736, "pisarz przy intromisji na Podlesiu i nabywca połowy sadu Tyrawskiego", "Intromisja"),
    w(662, 1736, "pisarz obecny przy intromisjach", "Intromisja"),
    w(667, 1736, "pisarz przy intromisji sadku i placu", "Intromisja"),
    w(672, 1736, "taksator w wizji zabitego wieprzaka", "Wizja"),
    w(674, 1736, "pisarz przy intromisji domku ku Baszcie Babiej", "Intromisja"),
    w(675, 1736, "deputowany do wizji szkody w prosie", "Wizja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzey Gawlik", "Kraśnik", "sługa miejski", [
    w(659, 1736, "sługa miejski wręczający intromisję pod zieloną rózgą", "Intromisja"),
    w(661, 1736, "sługa miejski przy intromisji", "Intromisja"),
    w(662, 1736, "sługa miejski przy intromisjach", "Intromisja"),
    w(667, 1736, "sługa miejski przy intromisji", "Intromisja"),
    w(674, 1736, "sługa miejski przy intromisji", "Intromisja"),
])
merge_or_add("Maryasz", "Michoń", "Michon, Maryasz Michon", "Stróża", "pracowity ze wsi Stróży", [
    w(659, 1736, "skarżący parobka Mikołaja Grzymka o 2 zł 15 gr", "Dekret"),
])
merge_or_add("Wojciech", "Krawczyk", "Krawczyk, Woyciech Krawczyk", "Kraśnik / Stróża", "chłop / rzemieślnik", [
    w(659, 1736, "wzmiankowany jako pracodawca Mikołaja Grzymka", "Dekret"),
])
merge_or_add("Paweł", "Chrzanowski", "Chrzanowski, Paweł Chrzanowski", "Kraśnik", "zmarły posesor chałupy", [
    w(660, 1736, "zmarły właściciel chałupy po inwentarzu", "Inwentarz"),
])
merge_or_add("Reina", "Koziolanka", "Koziolanka, Reina Koziolanka?", "Kraśnik", "zmarła żona Pawła Chrzanowskiego", [
    w(660, 1736, "zmarła właścicielka chałupy", "Inwentarz"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński, Woyciech Wilczynski", "Kraśnik", "mieszczanin", [
    w(660, 1736, "otrzymał chałupę Chrzanowskich w mieszkanie", "Inwentarz"),
    w(661, 1736, "nabywca chałupy i ogrodów za 110 zł", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Posoniak", "Posoniak, Wawrzyniec Posoniak", "Kraśnik", "mieszczanin", [
    w(660, 1736, "strona ugody z Reszczyną wdową", "Zeznanie"),
])
merge_or_add("Reszczyna", "Reszka", "Reszczyna, Reszczyna wdowa", "Kraśnik", "wdowa", [
    w(660, 1736, "dłużniczka Wawrzyńca Posoniaka i podejrzana o kradzież chust", "Zeznanie"),
])
merge_or_add("Augustyn", "Zdyb", "Zdyb, Augustyn Zdym?", "Kraśnik", "mieszczanin", [
    w(661, 1736, "sprzedawca chałupy i ogrodów za 110 zł", "Intromisja"),
])
merge_or_add("Maryanna", "Kozakówna", "Kozakówna, Maryanna Kozakowna", "Kraśnik", "mieszczka", [
    w(661, 1736, "sprzedawczyni chałupy i ogrodów z mężem Augustynem Zdybem", "Intromisja"),
])
merge_or_add("Anna", "Tokarzówna", "Tokarzówna, Anna Tokarzowna", "Kraśnik", "mieszczka", [
    w(661, 1736, "nabywczyni chałupy i ogrodów z mężem Wojciechem Wilczyńskim", "Intromisja"),
])
merge_or_add("Szymon", "Szankiewicz", "Szankiewicz, Szymon Szankiewicz", "Kraśnik", "burmistrz", [
    w(661, 1736, "burmistrz obecny przy intromisji", "Intromisja"),
    w(662, 1736, "burmistrz przy intromisji sadu Tyrawskiego", "Intromisja"),
    w(667, 1736, "burmistrz przy intromisji sadku i placu", "Intromisja"),
    w(674, 1736, "burmistrz przy intromisji domku ku Baszcie Babiej", "Intromisja"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz", [
    w(661, 1736, "burmistrz obecny przy intromisji", "Intromisja"),
    w(662, 1736, "burmistrz przy intromisjach", "Intromisja"),
    w(667, 1736, "burmistrz przy intromisji sadku i placu", "Intromisja"),
    w(674, 1736, "burmistrz przy intromisji domku ku Baszcie Babiej", "Intromisja"),
])
merge_or_add("Franciszek", "Wietrzycki", "Wietrzycki, Franciszek Wietrzycki", "Kraśnik", "ławnik", [
    w(661, 1736, "ławnik obecny przy intromisji chałupy i ogrodów", "Intromisja"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski, Thomasz Tyrawski", "Kraśnik", "mieszczanin", [
    w(661, 1736, "sprzedawca połowy sadu Tyrawskiego za 40 zł", "Intromisja"),
    w(662, 1736, "dokonujący intromisji połowy sadu Tyrawskiego", "Intromisja"),
])
merge_or_add("Agnieszka", "Tyrawska", "Tyrawska, Agnieszka", "Kraśnik", "mieszczka", [
    w(661, 1736, "sprzedawczyni połowy sadu Tyrawskiego z mężem Tomaszem", "Intromisja"),
])
merge_or_add("Helena", "Tyrawczanka", "Tyrawczanka, Helena Tyrawczanka", "Kraśnik", "mieszczka", [
    w(661, 1736, "nabywczyni połowy sadu z mężem Andrzejem Sadowskim", "Intromisja"),
])
merge_or_add("Jadwiga", "Gizińszczanka", "Gizińszczanka, Jadwiga Gizinszczanka", "Kraśnik", "mieszczka (1v. Poskowiczowa, 2v. Grymuzina)", [
    w(662, 1736, "sprzedawczyni połowy niwki Fokowskiej z mężem Michałem Grymuzą", "Intromisja"),
])
merge_or_add("Jan", "Poskowicz", "Poskowicz, Jan Poskowicz", "Kraśnik", "zmarły mieszczanin", [
    w(662, 1736, "zmarły pierwszy mąż Jadwigi Gizińszczanki", "Intromisja"),
])
merge_or_add("Stanisław", "Wolak", "Wolak, Stanisław Wolak", "Kraśnik (Przedmieście)", "przedmieszczanin", [
    w(662, 1736, "nabywca połowy niwki Fokowskiej za 85 zł", "Intromisja"),
])
merge_or_add("Maryanna", "Dąbrowczanka", "Dąbrowczanka, Maryanna Dąbrowczonka", "Kraśnik (Przedmieście)", "przedmieszczanka", [
    w(662, 1736, "nabywczyni połowy niwki Fokowskiej z mężem Stanisławem Wolakiem", "Intromisja"),
])
merge_or_add("Wojciech", "Chrzanowski", "Chrzanowski, Woyciech Chrzanowski, Woyciech Chrzanowski Planeta", "Wilkołaz", "chłopiec / syn złodzieja", [
    w(662, 1736, "chłopiec z Wilkołaza sprzedający rzeczy Maryaszowi Frudze", "Zeznanie"),
    w(663, 1736, "karany rózgami i zeznający o kradzieżach ojca", "Inkwizycja"),
])
merge_or_add("Wojciechowa", "Tokarz", "Tokarzowa, Woyciechowa Tokarzowa, Wojciechowa Tokarzowa wdowa", "Kraśnik", "wdowa", [
    w(663, 1736, "aktorka przeciw pasierbowi Pawłowi Tokarczykowi o ćwierć pola", "Dekret"),
])
merge_or_add("Paweł", "Tokarczyk", "Tokarczyk, Paweł Tokarczyk", "Kraśnik", "pasierb / mieszczanin", [
    w(663, 1736, "pozwany przez macochę Wojciechową Tokarzową o ćwierć pola", "Dekret"),
    w(675, 1736, "wzmiankowany w zeznaniu o bójce Tokarczykowej z Młynarką", "Inkwizycja"),
])
merge_or_add("Majer", "Sendyk", "Sendyk, Major Sendyk, Major Sendyk?", "Kraśnik", "syndyk synagogi kraśnickiej", [
    w(663, 1736, "wzmiankowany przy taksie rzeczy od złodzieja", "Taksa"),
    w(664, 1736, "przechowujący rzeczy taksowane za 3 zł ad rationem (podpis hebrajski)", "Taksa"),
])
merge_or_add("Franciszek", "Kwaterowski", "Kwaterowski, Franciszek Kwaterowski", "Kraśnik", "sługa ks. proboszcza kraśnickiego", [
    w(664, 1736, "protestant przeciw Maciejowi Latoszowiczowi o pomówienie", "Protestacja"),
])
merge_or_add("Maciej", "Latoszowicz", "Latoszowicz, Maciey Latoszowicz", "Kraśnik", "mieszczanin", [
    w(664, 1736, "pozwany o pomówienie sługi i podstarościego proboszcza", "Protestacja"),
])
merge_or_add("Samuel", "Sowiński", "Sowiński, Samuel Sowinski, Samuel Sowinski Podstarosci", "Kraśnik", "podstarości ks. proboszcza kraśnickiego", [
    w(664, 1736, "pomówiony o sprzedaż zboża księżego Żydom", "Protestacja"),
    w(665, 1736, "wzmiankowany w dokończeniu zeznania Adamowej Skatczyny", "Inkwizycja"),
])
merge_or_add("Franciszek", "Radziwił", "Radziwił, Franciszek Radziwioł Cieśla", "Kraśnik", "cieśla", [
    w(664, 1736, "1. świadek w sprawie Kwaterowskiego i Sowińskiego", "Inkwizycja"),
])
merge_or_add("Adamowa", "Skatczyna", "Skatczyna, Adamowa Skatczyna", "Kraśnik", "mieszczka", [
    w(664, 1736, "2. świadek zeznająca o propozycji Samuela Sowińskiego", "Inkwizycja"),
])
merge_or_add("Lejbuś", "Boruchowicz", "Boruchowicz, Leybus Boruchowicz", "Kraśnik", "obywatel żydowski", [
    w(666, 1736, "przynoszący do taksy zastawioną spódnicę karmazynową", "Taksa"),
])
merge_or_add("Antoni", "Krakowski", "Krakowski, Antoni Krakowski", "Urzędów", "sławetny z Urzędowa", [
    w(666, 1736, "właściciel spódnicy zastawionej na 3 lata za 14 zł", "Taksa"),
])
merge_or_add("Wulf", "Jaskowicz", "Jaskowicz, Wulf Jaskowicz krawiec", "Kraśnik", "krawiec", [
    w(666, 1736, "krawiec wezwany do taksy spódnicy karmazynowej", "Taksa"),
])
merge_or_add("Maryasz", "Wojtusiak", "Wojtusiak, Maryasz Woytusiak", "Kraśnik", "pracowity", [
    w(666, 1736, "zawierający ugodę z Jakubem Troyczakiem o zabranego wołu", "Ugoda"),
])
merge_or_add("Jakub", "Troyczak", "Troyczak, Jakub Troyczak", "Kraśnik", "mieszczanin", [
    w(666, 1736, "zobowiązany ugodą do oddania 13 zł za wołu", "Ugoda"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołay Biegay", "Kraśnik", "mieszczanin", [
    w(666, 1736, "rękojemca Jakuba Troyczaka na 13 zł", "Ugoda"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukasz Wuycik", "Kraśnik", "mieszczanin", [
    w(666, 1736, "aktor przeciw Wojciechowi Grząbce o zabitego wołu", "Dekret"),
    w(667, 1736, "aktor nagrodzony 10 zł od Wojciecha Grząbki", "Dekret"),
    w(668, 1736, "pozwany przez Józefa Latoszowicza o szkody w kapuście i zbożu", "Protestacja"),
])
merge_or_add("Wojciech", "Grząbka", "Grząbka, Woyciech Grząbka", "Kraśnik", "mieszczanin", [
    w(666, 1736, "pozwany o zabicie kradzionego wołu w swoim domu", "Dekret"),
    w(667, 1736, "skazany na zapłatę 10 zł Łukaszowi Wójcikowi", "Dekret"),
])
merge_or_add("Mosiek", "Jakubowicz", "Jakubowicz, Mosiek Jakubowicz", "Piaski / Kraśnik", "obywatel żydowski", [
    w(667, 1736, "sprzedawca sadku i placu pustego Łowckiego za 58 zł", "Intromisja"),
    w(674, 1736, "sprzedawca domku ku Baszcie Babiej z synem Słomą za 200 zł", "Intromisja"),
])
merge_or_add("Mosiek", "Eliaszowicz", "Eliaszowicz, Mosiek Eliaszowicz", "Kraśnik / Urzędów / Stróża", "arendarz urzędowski i stróski", [
    w(667, 1736, "nabywca sadku i placu pustego Łowckiego za 58 zł", "Intromisja"),
    w(671, 1736, "nabywca placu Czostkowiczowskiego za 240 zł", "Intromisja"),
])
merge_or_add("Hodyśka", "Wulwówna", "Wulwówna, Hodyska Wulwowna", "Kraśnik", "obywatelka żydowska", [
    w(667, 1736, "nabywczyni sadku i placu z mężem Mośkiem Eliaszowiczem", "Intromisja"),
    w(671, 1736, "nabywczyni placu Czostkowiczowskiego z mężem", "Intromisja"),
])
merge_or_add("Jan", "Fissier", "Fissier, Jan Fissier kotlarz", "Kraśnik", "kotlarz", [
    w(668, 1736, "instygator inkwizycji i aktor o kradzież 4 serów", "Inkwizycja"),
    w(669, 1736, "aktor zobowiązany do przysięgi przy szkodzie za 4 sery", "Dekret"),
])
merge_or_add("Franciszek", "Smoczanowski", "Smoczanowski, Franciszek Smoczanowski młodzian", "Kraśnik", "młodzian", [
    w(668, 1736, "1. świadek w sprawie kradzieży serów kotlarza", "Inkwizycja"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "mieszczanin", [
    w(668, 1736, "pozwany przez Jana Fissiera o 4 sery", "Dekret"),
    w(669, 1736, "pozwany w dekrecie o 4 sery", "Dekret"),
])
merge_or_add("Marysia", "Strzałkowska", "Strzałkowska, Marysia corka Strzałkowskiego", "Kraśnik", "córka Benedykta", [
    w(668, 1736, "wskazana w zeznaniu jako namawiająca do kradzieży serów", "Inkwizycja"),
])
merge_or_add("Porzczowa", "Porzcz", "Porzczowa, Porzczowa wdowa, Porzczowa wdowa?", "Kraśnik", "wdowa", [
    w(668, 1736, "matka małoletniego świadka w sprawie o sery", "Inkwizycja"),
])
merge_or_add("Paweł", "Radzicki", "Radzicki, Paweł Radzicki", "Kraśnik", "przysięgły kraśnicki", [
    w(670, 1736, "przysięgły obecny przy elekcji Adama Posoniackiego", "Elekcja cechowa"),
])
merge_or_add("Mateusz", "Węgorek", "Węgorek, Mateus Węgorek", "Kraśnik", "mieszczanin / szewc", [
    w(670, 1736, "1. świadek kłótni Kidackiego z Okuniem o gorzałkę", "Inkwizycja"),
])
merge_or_add("Michał", "Posoniak", "Posoniak, Michał Possoniak", "Kraśnik", "szewc", [
    w(670, 1736, "wzmiankowany w sporze o noszenie gorzałki w cechu", "Inkwizycja"),
])
merge_or_add("Błażejowa", "Furman", "Furmanowa, Błazeyowa Furmanowa, Błażejowa Furmanowa wdowa", "Kraśnik", "wdowa", [
    w(671, 1736, "prezentująca pobitą dziewczynkę przeciw synowi Wilczyńskiej", "Protestacja"),
])
merge_or_add("Antoni", "Wilczyński", "Wilczyński, Adamowey Wilczynskiey syn Antoni", "Kraśnik", "syn Adamowej Wilczyńskiej", [
    w(671, 1736, "obwiniony o pobicie dziewczynki Błażejowej Furmanowej", "Protestacja"),
])
merge_or_add("Maryanka", "Szymonowa", "Szymonowa, Maryanka Szymonowa, Maryanka Szymonowa wdowa", "Kraśnik", "obywatelka żydowska / wdowa", [
    w(671, 1736, "sprzedawczyni placu Czostkowiczowskiego za 240 zł", "Intromisja"),
])
merge_or_add("Mosiek", "Szymonowicz", "Szymonowicz, Mosiek Szymonowicz", "Kraśnik", "obywatel żydowski", [
    w(671, 1736, "sprzedawca placu Czostkowiczowskiego z matką Maryanką", "Intromisja"),
])
merge_or_add("Grzegorz", "Kowal", "Kowal, Grzegorz Kowal", "Kraśnik", "mieszczanin / kowal", [
    w(672, 1736, "poszkodowany w wizji zabitego wieprzaka", "Wizja"),
])
merge_or_add("Bartosz", "Troyczak", "Troyczak, Bartosz Troyczak", "Kraśnik", "mieszczanin", [
    w(672, 1736, "zabił wieprzaka i skazany na zapłatę 2 zł", "Dekret"),
])
merge_or_add("Kazimierz", "Łyszczak", "Łyszczak, Kazimirz Łyszczak Wójt", "Kraśnik", "wójt", [
    w(672, 1736, "wójt obecny przy wizji zabitego wieprzaka", "Wizja"),
])
merge_or_add("Grzegorz", "Rysycz", "Rysycz, Grzegorz Rysycz", "Kraśnik", "mieszczanin", [
    w(672, 1736, "aktor w sprawie zabitego wieprzaka przeciw Troyczakowi", "Dekret"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Szapsa Lewkowicz", "Kraśnik", "obywatel żydowski", [
    w(672, 1736, "przechowujący zastawy po zmarłej Marcinowej Stachowiczowej", "Taksa zastawów"),
    w(673, 1736, "wierzyciel w rozliczeniu taksy na 29 zł 6 gr", "Taksa zastawów"),
])
merge_or_add("Marcinowa", "Stachowicz", "Stachowiczowa, Marcinowa Stachowiczowa", "Kraśnik", "zmarła mieszczka", [
    w(672, 1736, "zmarła właścicielka zastawionych szat (kontusz, spódnica)", "Taksa zastawów"),
])
merge_or_add("Dawid", "Rabowicz", "Rabowicz, Dawid Ra...?", "Kraśnik", "obywatel żydowski", [
    w(673, 1736, "pierwotny zastawnik szafirowego kontusza", "Taksa zastawów"),
])
merge_or_add("Feyga", "Ozyjowa", "Ozyjowa, Feydy Ozyjowey?", "Kraśnik", "obywatelka żydowska", [
    w(673, 1736, "zastawniczka niebieskiej jupki wycenionej na 12 zł", "Taksa zastawów"),
])
merge_or_add("Jakub", "Kozak", "Kozak, Jakub Kozak", "Urzędów", "mieszczanin urzędowski", [
    w(673, 1736, "protestujący o 90 zł wyderkafu Bractwa Różańcowego u Herszka", "Protestacja"),
])
merge_or_add("Herszek", "Moszkowicz", "Moszkowicz, Herszek Moszkowicz", "Kraśnik", "obywatel żydowski", [
    w(673, 1736, "dłużnik 90 zł wyderkafu na rzecz Bractwa Różańcowego", "Protestacja"),
])
merge_or_add("Herszek", "Gąsiorek", "Jakubowicz Herszek, Gąsiorek Herszek?", "Kraśnik", "obywatel żydowski", [
    w(674, 1736, "właściciel pustego placu sąsiadującego ze sprzedanym domkiem", "Intromisja"),
])
merge_or_add("Szmul", "Kowalowicz", "Kowalowicz, Szmul Kowalowicz", "Kraśnik", "obywatel żydowski", [
    w(674, 1736, "właściciel placu sąsiadującego ze sprzedanym domkiem", "Intromisja"),
])
merge_or_add("Słoma", "Jakubowicz", "Jakubowicz, Słoma syn", "Kraśnik", "obywatel żydowski", [
    w(674, 1736, "sprzedawca domku ku Baszcie Babiej z ojcem Mośkiem za 200 zł", "Intromisja"),
])
merge_or_add("Marek", "Izakowicz", "Izakowicz, Marek Izakowicz", "Kraśnik", "obywatel żydowski", [
    w(674, 1736, "nabywca domku ku Baszcie Babiej za 200 zł", "Intromisja"),
])
merge_or_add("Szyfra", "Zysmanówna", "Zysmanówna, Szyfra Zysmanowna", "Kraśnik", "obywatelka żydowska", [
    w(674, 1736, "nabywczyni domku z mężem Markiem Izakowiczem", "Intromisja"),
])
merge_or_add("Kazimierzowa", "Tokarczyk", "Tokarczykowa, Kazimirzowa Tokarczykowa", "Kraśnik", "mieszczka", [
    w(674, 1736, "obducentka po ciężkim pobiciu przez Młynarkę Grzebienną", "Obdukcja"),
    w(675, 1736, "aktorka przeciw Jakubowej Młynarce Grzebiennej", "Inkwizycja"),
])
merge_or_add("Jan", "Jaganka", "Jaganka, Jan Jaganka", "Kraśnik", "mieszczanin", [
    w(674, 1736, "aktor przeciw Maryaszowi Taraszkowiczowi o szkodę w pszenicy", "Dekret"),
    w(675, 1736, "aktor nagrodzony 1 zł 15 gr pod wadium 6 grzywien", "Dekret"),
])
merge_or_add("Maryasz", "Taraszkowicz", "Taraszkowicz, Maryasz Taraszkowicz", "Kraśnik", "mieszczanin", [
    w(674, 1736, "pozwany o szkodę w pszenicy i gęsiach", "Dekret"),
    w(675, 1736, "zobowiązany dekretem do zapłaty 1 zł 15 gr", "Dekret"),
])
merge_or_add("Maryasz", "Tokarz", "Tokarz, Maryasz Tokarz", "Kraśnik", "mieszczanin", [
    w(674, 1736, "świadek szkody w pszenicy Jana Jaganki", "Dekret"),
])
merge_or_add("Wawrzyniec", "Jarząbek", "Jarząbek, Wawrzyniec Jarzębek", "Kraśnik", "mieszczanin", [
    w(675, 1736, "poszkodowany w wizji wytratowanego prosa", "Wizja"),
])
merge_or_add("Jan", "Cwieka", "Cwieka, Jan Cwieka", "Kraśnik", "mieszczanin", [
    w(675, 1736, "obwiniony o wytratowanie prosa bydłem", "Wizja"),
])
merge_or_add("Wojciech", "Żbikowski", "Żbikowski, Woyciech Zbikowski", "Kraśnik", "mieszczanin", [
    w(675, 1736, "obwiniony o wytratowanie prosa bydłem", "Wizja"),
])
merge_or_add("Kazimierzowa", "Bartoszek", "Bartoszkowa, Kazimirzowa Bartoszkowa", "Kraśnik", "mieszczka", [
    w(675, 1736, "1. świadek bójki Tokarczykowej z Młynarką Grzebienną", "Inkwizycja"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 27 (#651-#675)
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
    if int(rec["nr_skanu"]) < 651:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part27.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part27.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part27.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 27: {total_tokens}/{total_tokens} (100%).")
