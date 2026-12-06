#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 24 (skany #576-#600) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part24.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part23.json i main_data_j26_part24.json.
"""

import csv
import json
import re

with open("gen_data_j26_part23.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part24.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1731–1732")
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


# #576–#600
merge_or_add("Michał", "Grymuza", "Grymuza", "Kraśnik", "cechmistrz kowalski / szewski", [
    w(576, 1731, "dokończenie protestacji przeciw Mikołajowi Okuniowi", "Protestacja"),
    w(579, 1731, "cechmistrz szewski pozwany przez Okunia i Potokowicza", "Protestacja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń", "Kraśnik", "ławnik / mieszczanin", [
    w(576, 1731, "pozwany w dokończeniu protestacji Michała Grymuzy", "Protestacja"),
    w(579, 1731, "protestujący przeciw Michałowi Grymuzie i Adamowi Posoniackiemu", "Protestacja"),
])
merge_or_add("Rochla", "Ayzykowiczowa", "Rochla Ayzykowiczowa", "Kraśnik", "mieszkanka żydowska", [
    w(576, 1731, "protestująca przeciw Sarze Wigdorowiczowej o 2 ławki w szkole", "Protestacja"),
    w(577, 1731, "płacąca za taksowane konie Tomasza Tyrawskiego", "Taksa"),
])
merge_or_add("Sara", "Wigdorowiczowa", "Sara Wigdorowiczowa", "Kraśnik", "mieszkanka żydowska", [
    w(576, 1731, "pozwana przez Rochlę o 2 ławki w szkole", "Protestacja / Reprotestacja"),
    w(577, 1731, "strona w dokończeniu reprotestacji zięcia Herszyna", "Reprotestacja"),
])
merge_or_add("Leybuś", "Ayzykowicz", "Leybuś Ayzykowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(576, 1731, "brat Rochli, strona w ugodzie o ławki", "Protestacja / Reprotestacja"),
    w(583, 1732, "wymieniony w protestacji Lewka Faiwlowicza", "Protestacja"),
    w(584, 1732, "aktor w dylacji przeciw Maryaszowi Strudze o pszenicę", "Dylacja"),
    w(592, 1732, "protestujący przeciw Janowi Chordejowskiemu i Matyjaszowi Strudze", "Dekret / Protestacja"),
    w(594, 1732, "aktor w dekrecie przeciw Matyjaszowi Strudze o zboże", "Dekret"),
    w(595, 1732, "strona w apelacji z Matyjaszem Strugą", "Dekret"),
])
merge_or_add("Lewko", "Biały", "Lewko Biały", "Kraśnik", "mieszkaniec żydowski", [
    w(576, 1731, "nabywca 2 ławek za 180 zł", "Protestacja"),
])
merge_or_add("Herszyn", "Bryniowicz", "Herszyn Bryniowicz?", "Baranów / Kraśnik", "arendarz, zięć Sary Wigdorowiczowej", [
    w(576, 1731, "reprotestujący przeciw Rochli i Leybusiowi Ayzykowiczom", "Reprotestacja"),
    w(577, 1731, "dokończenie reprotestacji o ławki przedamowe", "Reprotestacja"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik", "mieszczanin", [
    w(577, 1731, "właściciel taksowanych koni (32 zł i 24 zł)", "Taksa"),
    w(578, 1731, "skazany na łój, leżenie w kapie, 6 zł i 3 dni więzienia za bicie żony", "Dekret"),
    w(597, 1732, "inicjator inkwizycji w sprawie winiarni", "Inkwizycja"),
])
merge_or_add("Lachman", "Słomka", "Lachman Słomowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(577, 1731, "aktor przeciw Stanisławowi Grasiowi o 3 zł", "Dekret"),
    w(578, 1731, "strona w dokończeniu dekretu ze Stanisławem Grasiem", "Dekret"),
    w(579, 1731, "pozwany w manifestacji Stanisława Grasia", "Manifestacja"),
    w(595, 1732, "inicjator inkwizycji w sprawie pszenicy", "Inkwizycja"),
])
merge_or_add("Stanisław", "Graś", "Graś?", "Kraśnik", "mieszczanin", [
    w(577, 1731, "pozwany przez Lachmana Słomowicza o 3 zł", "Dekret"),
    w(578, 1731, "zobowiązany do przysięgi o 3 zł", "Dekret"),
    w(579, 1731, "manifestujący o gotowość do przysięgi", "Manifestacja"),
    w(597, 1732, "pozwany w obdukcji Maryasza syna Antoniego", "Obdukcja"),
])
merge_or_add("Wojciech", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(578, 1731, "poręczający (krzyżyk) za Wawrzyńca Kozę o 20 tynfów", "Poręczenie"),
])
merge_or_add("Szymon", "Młynarczyk", "Młynarczyk", "Kraśnik", "mieszczanin", [
    w(578, 1731, "poręczający (krzyżyk) za Wawrzyńca Kozę o 20 tynfów", "Poręczenie"),
])
merge_or_add("Bartosz", "Rzadkowski", "Rzadkowski", "Kraśnik", "mieszczanin", [
    w(578, 1731, "poręczający (krzyżyk) za Wawrzyńca Kozę o 20 tynfów", "Poręczenie"),
])
merge_or_add("Józef", "Dawidowicz", "Dawidowicz?", "Kraśnik", "mieszkaniec", [
    w(578, 1731, "dopisek jako współporęczający za Wawrzyńca Kozę", "Poręczenie"),
])
merge_or_add("Wawrzyniec", "Koza", "Koza", "Kraśnik", "mieszczanin", [
    w(578, 1731, "wyręczony z więzienia za poręczeniem 20 tynfów", "Poręczenie"),
    w(583, 1732, "zobowiązany do zapłaty 126 zł 20 gr za syna za kotły w Janowie", "Dekret"),
    w(584, 1732, "właściciel taksowanego bydła (4 krowy i 2 ciołki na 110 zł)", "Taksa"),
])
merge_or_add("Piotr", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(579, 1731, "protestujący przeciw Grymuzie, Posoniackiemu i Cwiekowej", "Protestacja"),
    w(580, 1731, "aktor w dekrecie przeciw Adamowi Posoniackiemu o szklankę", "Dekret"),
])
merge_or_add("Adam", "Posoniacki", "Posoniacki?", "Kraśnik", "szewc / mieszczanin", [
    w(579, 1731, "pozwany o rzucenie szklanką w Piotra Potokowicza", "Protestacja"),
    w(580, 1731, "skazany na grzywny i 2 dni więzienia za rzucenie szklanką", "Dekret"),
])
merge_or_add("Marcinowa", "Cwieka", "Cwiekowa", "Kraśnik", "mieszczka", [
    w(579, 1731, "pozwana w protestacji Piotra Potokowicza i żony", "Protestacja"),
])
merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "szynkarka żydowska", [
    w(580, 1731, "właścicielka izby, w której rzucono szklanką", "Dekret"),
])
merge_or_add("Błażej", "Kamieński", "Kamieński", "Strusiewice / Stróża", "pracowity ze wsi Strusiewicz", [
    w(580, 1731, "aktor przeciw Jakubowi Węgorkiewiczowi o krowę", "Dekret"),
    w(581, 1731, "zobowiązany do przedstawienia świadectwa od Księdza Prałata", "Dekret"),
])
merge_or_add("Jakub", "Węgorkiewicz", "Węgorkiewicz?", "Kraśnik", "mieszczanin", [
    w(580, 1731, "pozwany przez Błażeja Kamieńskiego o krowę", "Dekret"),
    w(581, 1731, "zobowiązany do trzymania gotówki za krowę", "Dekret"),
])
merge_or_add("Jakub", "Kamieński", "Kamieński", "Strusiewice / Stróża", "syn Błażeja Kamieńskiego", [
    w(581, 1731, "wspomniany w sprawie o wino i świadectwo Księdza Prałata", "Dekret"),
])
merge_or_add("Maryasz", "Turoń", "Turoń?", "Kraśnik / okolice", "mieszkaniec", [
    w(581, 1731, "wspomniany razem z Jakubem Kamieńskim", "Dekret"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz", "Kraśnik", "sławetny", [
    w(581, 1731, "protestujący przeciw Stanisławowi Peretaczowi o napaść", "Protestacja"),
])
merge_or_add("Stanisław", "Peretacz", "Peretacz?", "Kraśnik", "sławetny", [
    w(581, 1731, "pozwany w protestacji Franciszka Potokowicza", "Protestacja"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacz, Kidacki", "Kraśnik", "mieszczanin", [
    w(582, 1731, "obducent i protestujący przeciw Szymonowi Dudkowi", "Obdukcja / Protestacja"),
    w(597, 1732, "pozwany w obdukcji Maryasza syna Antoniego", "Obdukcja"),
])
merge_or_add("Szymon", "Dudek", "Dudek", "Kraśnik", "mieszczanin", [
    w(582, 1731, "pozwany o pobicie Stanisława Kidacza kłonicą", "Obdukcja / Protestacja"),
])
merge_or_add("Niewierny", "Herszko", "Herszko", "Kraśnik", "mieszkaniec żydowski", [
    w(582, 1731, "broniący Stanisława Kidacza w bójce", "Obdukcja / Protestacja"),
])
merge_or_add("Niewierna", "Łochowa", "Łochowa", "Kraśnik", "wdowa", [
    w(582, 1731, "skarżąca Balcerową Kaźmierską o zalanie piwnicy", "Wizja"),
])
merge_or_add("Balcerowa", "Kaźmierska", "Kaźmierski", "Kraśnik", "mieszczka", [
    w(582, 1731, "pozwana o zaniedbanie chałupy i zalanie piwnicy", "Wizja"),
    w(600, 1732, "aktorka przeciw Kazimierzowej Pilaszkiewiczowej o pobicie", "Inkwizycja / Dekret"),
])
merge_or_add("Lewko", "Faiwlowicz", "Lewko Faiwlowicz", "Kraśnik", "urodzony w Kraśniku", [
    w(583, 1732, "protestujący przeciw Pinkwasowi Dawidowiczowi o dom Rubinkowski", "Protestacja"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Pinkwas Dawidowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(583, 1732, "pozwany w protestacji Lewka Faiwlowicza", "Protestacja"),
])
merge_or_add("Majer", "Skotnik", "Majer", "Kraśnik", "starszy syndyk synagogi kraśnickiej", [
    w(583, 1732, "syndyk kraśnicki obsyłający Pinkwasa", "Protestacja"),
    w(585, 1732, "pozwany przez rabina Wigdora Leybusiowicza o napaść", "Protestacja"),
])
merge_or_add("Bartosz", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(583, 1732, "protestujący przeciw Mikołajowi Grymkowi o pobicie", "Protestacja"),
    w(589, 1732, "aktor w dekrecie przeciw Pawłowi Biegajowi o zboże i 14 zł", "Dekret"),
    w(590, 1732, "aktor w dekrecie (dublet fol. 289r)", "Dekret (Dublet)"),
])
merge_or_add("Mikołaj", "Grymek", "Grymek", "Kraśnik", "mieszczanin", [
    w(583, 1732, "pozwany w protestacji Bartosza Trojczaka", "Protestacja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "ławnik", [
    w(584, 1732, "ławnik obecny przy taksacji bydła Wawrzyńca Kozy", "Taksa"),
])
merge_or_add("Jan", "Gozka", "Gozka?", "Kraśnik", "mieszczanin", [
    w(584, 1732, "obecny przy taksacji bydła Wawrzyńca Kozy", "Taksa"),
])
merge_or_add("Maryasz", "Struga", "Struga", "Kraśnik", "mieszczanin", [
    w(584, 1732, "pozwany przez Leybusia Ayzykowicza o ćwierć pszenicy", "Dylacja"),
    w(592, 1732, "pozwany w protestacji Leybusia Ayzykowicza o winiarza i zboże", "Protestacja"),
    w(594, 1732, "skazany na spłatę za żyto i owies oraz 2 dni więzienia", "Dekret"),
    w(595, 1732, "strona w apelacji z Leybusiem Ayzykowiczem", "Dekret"),
    w(597, 1732, "świadek pierwszy w inkwizycji Tomasza Tyrawskiego o winiarnię", "Inkwizycja"),
    w(600, 1732, "świadek drugi w inkwizycji przeciw Kazimierzowej Pilaszkiewiczowej", "Inkwizycja"),
])
merge_or_add("Grzegorz", "Janda", "Janda?", "Kraśnik", "mieszczanin", [
    w(584, 1732, "wspomniany w sprawie o pszenicę", "Dylacja"),
])
merge_or_add("Wojciech", "Koza", "Koza", "Kraśnik", "mieszczanin", [
    w(584, 1732, "wskazany jako świadek w dylacji Strugi", "Dylacja"),
])
merge_or_add("Kazimierz", "Słomkowski", "Słomkowski", "Kraśnik", "młodzian", [
    w(584, 1732, "aktor przeciw Janowi Zdybowi o zerwane zaręczyny z Anną", "Dylacja"),
    w(585, 1732, "dokończenie dylacji oraz protestacja przeciw Annie Tokarównie", "Dylacja / Protestacja"),
    w(586, 1732, "podpisujący ugodę (krzyżyk) na 24 zł z Janem Zdybem", "Komplanacja"),
])
merge_or_add("Jan", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(584, 1732, "pozwany przez Kazimierza Słomkowskiego", "Dylacja"),
    w(585, 1732, "strona w dokończeniu dylacji o zaręczyny", "Dylacja"),
    w(586, 1732, "strona w komplanacji z Kazimierzem Słomkowskim", "Komplanacja"),
])
merge_or_add("Anna", "Zdybówna", "Zdyb", "Kraśnik", "córka Jana Zdyba", [
    w(584, 1732, "narzeczona wspomniana w dylacji o zerwane zaręczyny", "Dylacja"),
    w(586, 1732, "wspomniana w ugodzie małżeńskiej", "Komplanacja"),
])
merge_or_add("Wigdor", "Leybusiowicz", "Wigdor Leybusiowicz", "Kraśnik", "starszy rabin synagogi kraśnickiej", [
    w(585, 1732, "protestujący przeciw syndykowi Majerowi o napaść i 8 talarów", "Protestacja"),
])
merge_or_add("Anna", "Tokarówna", "Tokarz", "Kraśnik", "mieszczka", [
    w(585, 1732, "pozwana w protestacji Kazimierza Słomkowskiego", "Protestacja"),
])
merge_or_add("Leybuś", "Boruchowicz", "Leybuś Boruchowicz", "Kraśnik", "szynkarz żydowski", [
    w(586, 1732, "właściciel szynku, gdzie przepito 10 zł z ugody", "Komplanacja"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński", "Kraśnik", "zięć Jana Zdyba", [
    w(586, 1732, "współstrona w komplanacji z Kazimierzem Słomkowskim", "Komplanacja"),
])
merge_or_add("Moszek", "Rubinek", "Mosiek Rubinek", "Kraśnik", "mieszkaniec żydowski", [
    w(587, 1732, "dający do taksy kontusz niebieski na 9 zł", "Taksa"),
])
merge_or_add("Wawrzyniec", "Nowaczek", "Nowaczek?", "Kraśnik", "gospodarz", [
    w(587, 1732, "skazany na więzienie w sprawie Towarzystwa Skarbowego", "Dekret"),
    w(588, 1732, "skazany na 2 niedziele więzienia i grzywny", "Dekret"),
])
merge_or_add("Krzysztof", "Nowaczek", "Nowaczek?", "Kraśnik", "gospodarz", [
    w(587, 1732, "skazany na więzienie w sprawie Towarzystwa Skarbowego", "Dekret"),
    w(588, 1732, "skazany na 2 niedziele więzienia i grzywny", "Dekret"),
])
merge_or_add("Marcin", "Pasionek", "Pasionek", "Kraśnik", "gospodarz", [
    w(587, 1732, "pozwany w sprawie Towarzystwa Skarbowego", "Dekret"),
])
merge_or_add("Mosiek", "Chomiowicz", "Mosiek Chomiowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(588, 1732, "sprzedający dom za 450 zł Mośkowi Eliaszowiczowi", "Intromisja"),
])
merge_or_add("Chaja", "Nachymowiczówna", "Nachymowicz", "Kraśnik", "mieszkanka żydowska", [
    w(588, 1732, "współsprzedająca dom za 450 zł", "Intromisja"),
])
merge_or_add("Mosiek", "Eliaszowicz", "Mosiek Eliaszowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(588, 1732, "nabywca domu za 450 zł", "Intromisja"),
    w(593, 1732, "inicjator wstrzymania pisma dla Zelmana z Lublina", "Dekret"),
    w(594, 1732, "dokończenie zapisu o wstrzymaniu pisma", "Dekret"),
])
merge_or_add("Siana", "Nachymowiczówna", "Nachymowicz", "Kraśnik", "mieszkanka żydowska", [
    w(588, 1732, "współnabywczyni domu za 450 zł", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(588, 1732, "wójt obecny przy intromisji domu za 450 zł", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "burmistrz", [
    w(588, 1732, "burmistrz obecny przy intromisji domu za 450 zł", "Intromisja"),
])
merge_or_add("Szymon", "Wiatrek", "Wiatrek", "Kraśnik", "burmistrz", [
    w(588, 1732, "burmistrz obecny przy intromisji domu za 450 zł", "Intromisja"),
])
merge_or_add("Benedykt", "Świątkowski", "Świątkowski", "Kraśnik", "burmistrz", [
    w(588, 1732, "burmistrz obecny przy intromisji domu za 450 zł", "Intromisja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "pisarz przysięgły miejski", [
    w(588, 1732, "pisarz obecny przy intromisji domu za 450 zł", "Intromisja"),
    w(593, 1732, "pisarz delegowany do starszych synagogi kraśnickiej", "Dekret"),
    w(595, 1732, "obwiniony w obdukcji ran Wojciecha Gołanta", "Obdukcja"),
    w(598, 1732, "inicjator inkwizycji oraz pozwany przez Wojciecha Gołanta", "Inkwizycja / Dekret"),
    w(599, 1732, "zobowiązany do opatrzenia i przeproszenia Gołanta", "Dekret"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk", "Kraśnik", "woźny miejski", [
    w(588, 1732, "woźny obwołujący intromisję domu", "Intromisja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin", [
    w(588, 1732, "obducent ran na głowie, ręce i gardle", "Obdukcja"),
])
merge_or_add("Paweł", "Czapliński", "Czapliński", "Kraśnik", "mieszczanin", [
    w(588, 1732, "obducent ran razem z Łukaszem Wójcikiem", "Obdukcja"),
    w(589, 1732, "dokończenie obdukcji ran przeciw Marcinowi Latosiewiczowi", "Obdukcja"),
    w(590, 1732, "obducent ran (dublet fol. 289r)", "Obdukcja (Dublet)"),
])
merge_or_add("Marcin", "Latosiewicz", "Latosiewicz", "Kraśnik", "młodzian wroniarz", [
    w(589, 1732, "pozwany w obdukcji Pawła Czaplińskiego", "Obdukcja"),
    w(590, 1732, "pozwany w obdukcji (dublet fol. 289r)", "Obdukcja (Dublet)"),
])
merge_or_add("Paweł", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(589, 1732, "pozwany w dekrecie Bartosza Trojczaka o zboże i 14 zł", "Dekret"),
    w(590, 1732, "pozwany w dekrecie (dublet fol. 289r)", "Dekret (Dublet)"),
])
merge_or_add("Jan", "Małborski", "Małborski", "Kraśnik", "mieszczanin", [
    w(589, 1732, "aktor przeciw Janowej Chudzikowej o pobicie", "Dekret"),
    w(590, 1732, "aktor w dekrecie (dublet fol. 289r)", "Dekret (Dublet)"),
    w(591, 1732, "skazany na więzienie i wyprowadzenie za 2 niedziele", "Dekret"),
])
merge_or_add("Janowa", "Chudzikowa", "Chudzik", "Kraśnik", "wdowa", [
    w(589, 1732, "pozwana przez Jana Małborskiego", "Dekret"),
    w(590, 1732, "pozwana w dekrecie (dublet fol. 289r)", "Dekret (Dublet)"),
    w(591, 1732, "skazana na więzienie i 100 plag rózgami za konfuzję urzędu", "Dekret"),
])
merge_or_add("(N)", "Zofia", "Zofia", "Kraśnik", "siostra Janowej Chudzikowej", [
    w(591, 1732, "współwinna publicznego lżenia sądu miejskiego", "Dekret"),
])
merge_or_add("Jan", "Chordejowski", "Chordejowski?", "Kraśnik", "sławetny", [
    w(592, 1732, "skazany zaocznie na instancję Leybusia Ayzykowicza", "Dekret"),
])
merge_or_add("Leszek", "Abramowicz", "Leszek Abramowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(593, 1732, "protestujący przeciw Mendlowi Abramowiczowi o pobicie i pejsy", "Protestacja"),
])
merge_or_add("Mendel", "Abramowicz", "Mendel Abramowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(593, 1732, "pozwany o pobicie Leszka Abramowicza na rynku", "Protestacja"),
])
merge_or_add("Zelman", "(Żyd lubelski)", "Zelman", "Lublin", "mieszkaniec żydowski", [
    w(593, 1732, "strona w sporze komisarskim z Mośkiem Eliaszowiczem", "Dekret"),
])
merge_or_add("(N)", "Szymon", "Szymon", "Kraśnik", "mieszkaniec", [
    w(594, 1732, "skazany na grzywnę i 2 dni więzienia razem ze Strugą", "Dekret"),
])
merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(595, 1732, "świadek w inkwizycji Lachmana Słomowicza o pszenicę", "Inkwizycja"),
])
merge_or_add("Wojciech", "Gołant", "Gołant", "Kraśnik", "mieszczanin", [
    w(595, 1732, "obducent z raną głowy przeciw pisarzowi Andrzejowi Sadowskiemu", "Obdukcja"),
    w(598, 1732, "uczestnik bójki u Jasiewicza i aktor przeciw pisarzowi Sadowskiemu", "Inkwizycja / Dekret"),
    w(599, 1732, "wygrany w dekrecie o pobicie, odesłany o zadanie złodziejstwa", "Dekret"),
])
merge_or_add("Wojciech", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(596, 1732, "aktor przeciw wdowie Głowackiej o talara bitego", "Dekret"),
])
merge_or_add("(N)", "Głowacka", "Głowacka", "Kraśnik", "wdowa", [
    w(596, 1732, "pozwana o talara bitego po mężu", "Dekret"),
])
merge_or_add("Machel", "Abramowicz", "Machel Abramowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(596, 1732, "zobowiązany do przysięgi w bóżnicy na Rodale o talara bitego", "Dekret"),
])
merge_or_add("Szmul", "Wigdorowicz", "Szmul Wigdorowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(596, 1732, "aktor przeciw Stanisławowi Mendalowi o dług 29 zł", "Dekret"),
])
merge_or_add("Stanisław", "Mendalka", "Mendal", "Kraśnik", "mieszczanin", [
    w(596, 1732, "pozwany przez Szmulka Wigdorowicza o 29 zł", "Dekret"),
])
merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Zamość / Kraśnik", "kupiec / winiarz", [
    w(597, 1732, "wymieniony w zeznaniu o sprzedaży winiarni", "Inkwizycja"),
])
merge_or_add("Niewierna", "Rochla", "Rochla", "Kraśnik", "mieszkanka żydowska", [
    w(597, 1732, "wspomniana w zeznaniu o rewizji pszenicy w winiarni", "Inkwizycja"),
])
merge_or_add("Maryasz", "Antoniowicz", "Antoniowicz?", "Kraśnik", "syn Antoniego winiarza", [
    w(597, 1732, "obducent ran i pozwany w obdukcji Sebestyjana Stachowicza", "Obdukcja"),
    w(598, 1732, "pozwany w dokończeniu obdukcji Sebestyjana Stachowicza", "Obdukcja"),
])
merge_or_add("Sebestyjan", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(597, 1732, "obducent ran głowy, ręki i łopatki", "Obdukcja"),
    w(598, 1732, "dokończenie obdukcji ran przeciw Maryaszowi synowi Antoniego", "Obdukcja"),
])
merge_or_add("Stanisław", "Dębek", "Dębek?", "Kraśnik", "mieszczanin", [
    w(598, 1732, "świadek pierwszy w inkwizycji pisarza Andrzeja Sadowskiego", "Inkwizycja"),
])
merge_or_add("Wojciech", "Jasiewicz", "Jasiewicz?", "Kraśnik", "mieszczanin", [
    w(598, 1732, "gospodarz domu, w którym doszło do bójki o rękawicę", "Inkwizycja"),
])
merge_or_add("Juda", "Berkowicz", "Juda Berkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(599, 1732, "protestujący przeciw rodzicom i szwagrowi o 2 ławki w szkole", "Protestacja"),
])
merge_or_add("Berek", "(ojciec Judy)", "Berek", "Kraśnik", "mieszkaniec żydowski", [
    w(599, 1732, "ojciec Judy Berkowicza w sporze o ławki", "Protestacja"),
])
merge_or_add("Kazimierzowa", "Solicka", "Solicki", "Kraśnik", "mieszczka", [
    w(600, 1732, "aktorka przeciw Kazimierzowej Pilaszkiewiczowej o pobicie", "Inkwizycja / Dekret"),
])
merge_or_add("Kazimierzowa", "Pielaszkiewiczowa", "Pilaszkiewicz", "Kraśnik", "mieszczka", [
    w(600, 1732, "skazana na grzywny, 3 dni więzienia i przeprosiny za pobicie", "Inkwizycja / Dekret"),
])
merge_or_add("Antoni", "Nowaczek", "Nowaczek", "Kraśnik", "mieszczanin", [
    w(600, 1732, "świadek pierwszy w sprawie Balcerowej i Solickiej", "Inkwizycja"),
])

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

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
    if int(rec["nr_skanu"]) < 576:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part24.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part24.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part24.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 24: {total_tokens}/{total_tokens} (100%).")
