#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 (skany #26-#50) — Generator bazy genealogicznej J27:
tworzy gen_data_j27_part2.json oraz krasnik_j27_slownik_genealogiczny.csv
na bazie gen_data_j27_part1.json i main_data_j27_part2.json.
"""

import csv
import json
import re

with open("gen_data_j27_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j27_part2.json", "r", encoding="utf-8") as f:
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


# #26–#50
merge_or_add("Józef", "Macak", "Macak, Macaka, Sławetnym Jozefem Macakiem, Jozefowi Macakowi", "Kraśnik", "mieszczanin", [
    w(26, 1701, "dokończenie zeznania przed sądem", "Dekret"),
    w(29, 1701, "aktor przeciw Pinchasowi Dawidowiczowi o egzekucję dekretu", "Dekret"),
    w(32, 1701, "pozwany w manifestacji Pinchasa Dawidowicza", "Manifestacja"),
])
merge_or_add("Izrael", "Żyd Lubelski", "Żyd Lubelski, Niewiernym Ickiem Zydem Obywatelem Lubelskim, Starozakonnym Izraelem Zydem", "Lublin", "obywatel żydowski lubelski", [
    w(26, 1701, "aktor przeciw Stanisławowi Berkiewiczowi o 160 zł i Maciejowi Parzyce o 70 zł", "Dekret"),
    w(28, 1701, "aktor przeciw Matyaszowi Olczykowi o 3 zł 23 gr i wosk", "Dekret"),
])
merge_or_add("Stanisław", "Berkiewicz", "Berkiewicz, Stanisławem Berkiewiczem?", "Kraśnik", "mieszczanin", [
    w(26, 1701, "pozwany przez Icka z Lublina o 160 zł z komplanacji", "Długi"),
])
merge_or_add("Maciej", "Parzyka", "Parzyka, Macieiem Parzyką", "Kraśnik", "mieszczanin", [
    w(26, 1701, "pozwany przez Izraela o 70 zł i 130 zł długu", "Długi"),
])
merge_or_add("Icek", "Moszkowicz", "Moszkowicz, Niewiernym Ickiem Moszkowiczem", "Kraśnik", "obywatel żydowski", [
    w(26, 1701, "aktor przeciw Stanisławowi Pękaczowi", "Długi"),
])
merge_or_add("Stanisław", "Pękacz", "Pękacz, Stanisławem Pękaczem", "Kraśnik", "mieszczanin", [
    w(26, 1701, "pozwany przez Icka Moszkowicza", "Długi"),
])
merge_or_add("Jan", "Barankiewicz", "Barankiewicz, Sławetnym Panem Janem Barankowiczem Ławnikiem, Sławetnym Panem Janem Barankowiczem, Janem Barankowiczem, Sławetnym Janem Barankowiczem, Panem Janem Barankowiczem, Famati Joannis Barankowicz, Joanne Barankowicz, Joanne Barankowicz Viceadvocato, Fam. Jan Barankowicz Podwójci, Jan Barankowicz Podwójci, w domu Sławetnego Pana Jana Barankowicza", "Kraśnik", "ławnik / podwójci kraśnicki", [
    w(27, 1701, "aktor przeciw Lutardemu i Dalmaczykowi", "Protestacja"),
    w(30, 1701, "pozwany przez Wojciecha Dalmaczyka", "Dylacja"),
    w(32, 1701, "pozwany przez Katarzynę Nowacką o 70 zł", "Dylacja"),
    w(35, 1701, "ławnik przy sprzedaży gruntu Kłaka dla nowej fundacji", "Fundacja klasztorna"),
    w(39, 1701, "podwójci przewodniczący sesji z 14 III 1701 r.", "Dylacja"),
    w(41, 1701, "strona zawieszonej sprawy z W. Dalmaczykiem", "Dylacja"),
    w(42, 1701, "aktor przeciw Katarzynie Nowackiej", "Inkwizycja"),
    w(43, 1701, "podwójci składający relację urzędową", "Relacja"),
    w(45, 1701, "pozwany z żoną i córką przez W. Dalmaczyka i Beatę", "Proces o zniesławienie"),
    w(49, 1701, "podwójci nadający intromisje Luterkom i ksieni L.S. Zamoyskiej", "Intromisja"),
    w(50, 1701, "w jego domu zawarto komplanację przyjacielską", "Komplanacja"),
])
merge_or_add("Stanisław", "Lutardy", "Lutardy, Stanisławem Lutardym?, Stanisław Lutardy?", "Kraśnik", "mieszczanin", [
    w(27, 1701, "pozwany przez ławnika Jana Barankowicza o zniewagę", "Protestacja"),
    w(31, 1701, "wzmiankowany na końcu fol. 14v", "Kwitacja"),
])
merge_or_add("Wojciech", "Dalmaczyk", "Dalmaczyk, Ucciwemu Dalmaczykowi, Ucciwym Woyciechem Dalmaczykiem, Woyciechem Dalmaczykiem, Ucciwym Woyciechem Dalmaczykiem, Woyciecha Dalmaczyka", "Kraśnik", "mieszczanin", [
    w(27, 1701, "obwiniony w protestacji Jana Barankowicza o gwałt w sądzie", "Protestacja"),
    w(30, 1701, "aktor przeciw Janowi Barankowiczowi o inkwizycję", "Dylacja"),
    w(32, 1701, "strona w dylacji z Janem Barankowiczem", "Dylacja"),
    w(39, 1701, "strona w dylacji z Janem Barankowiczem", "Dylacja"),
    w(41, 1701, "aktor w zawieszonej sprawie z J. Barankowiczem", "Dylacja"),
    w(45, 1701, "aktor z żoną Beatą przeciw Barankowiczom", "Proces o zniesławienie"),
    w(46, 1701, "dokończenie dekretu z rotą przysięgi dla Agnieszki Barankowiczówny", "Dekret"),
    w(47, 1701, "sąsiad domu sprzedanego przez Kazimierza Jasieńskiego", "Sprzedaż nieruchomości"),
])
merge_or_add("Zelik", "Żyd", "Żyd, Zyda Zelika", "Kraśnik", "obywatel żydowski", [
    w(27, 1701, "instygator przeciw Matyaszowi Ablowi", "Dylacja"),
])
merge_or_add("Matyasz", "Abel", "Abel, Ucciwy Matyasz Abel", "Kraśnik", "mieszczanin", [
    w(27, 1701, "niestawający pozwany na instancję Żyda Zelika", "Dylacja"),
])
merge_or_add("Matyasz", "Nowak", "Nowak, Matyasz Nowacy, Maciejem Nowakami, Mathias Nowak", "Kraśnik", "mieszczanin", [
    w(27, 1701, "współprotestujący z Pawłem Nowakiem przeciw Marynie", "Protestacja"),
    w(29, 1701, "współaktor z Pawłem Nowakiem przeciw Marynie Nowackiej", "Spór obyczajowy"),
    w(31, 1701, "wzmiankowany w sporze z Katarzyną Golińską", "Kwitacja"),
    w(44, 1701, "wzmiankowany w zeznaniu Matyasza Wadziana", "Inkwizycja"),
])
merge_or_add("Paweł", "Nowak", "Nowak, Paweł Nowacy, Pawłem Nowakiem", "Kraśnik", "mieszczanin", [
    w(27, 1701, "współprotestujący z Matyaszem Nowakiem przeciw Marynie", "Protestacja"),
    w(29, 1701, "współaktor przeciw Marynie Nowackiej i Stanisławowi Lubelskiemu", "Spór obyczajowy"),
    w(31, 1701, "wzmiankowany w sprawie Katarzyny Golińskiej", "Kwitacja"),
])
merge_or_add("Maryna", "Baranuszka", "Baranuszka, Marynie Ucciwiej Baranuszce?, Maryny Nowackiey", "Kraśnik", "mieszczka", [
    w(27, 1701, "pozwana przez Matyasza i Pawła Nowaków", "Protestacja"),
    w(29, 1701, "pozwana o mieszkanie ze Stanisławem Lubelskim bez małżeństwa", "Spór obyczajowy"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, PP. Woyciech Grzymałowski, Alberti Grzymałowski, Burmistrza Woyciecha Grzymałowskiego, Alberto Grzymałowski, Woyciech Grzymałowski Burmistrz, Sławetnemu Panu Woyciechowi Grzymałowskiemu, Pana Grzymałowskiego", "Kraśnik", "burmistrz kraśnicki", [
    w(27, 1701, "protestujący z żoną Teresą przeciw Katarzynie Nowackiej", "Protestacja"),
    w(30, 1701, "aktor przeciw Katarzynie Nowackiej (kontumacja na 14 grzywien)", "Kontumacja"),
    w(34, 1701, "burmistrz zlecający taksę w domu Maryanki", "Taksa"),
    w(39, 1701, "obecny na sesji z 14 III 1701 r. i aktor przeciw Połokowiczowi", "Dylacja"),
    w(43, 1701, "burmistrz składający relację urzędową", "Relacja"),
    w(46, 1701, "pozwany w protestacji Adama Połokowicza o zniewagę", "Protestacja"),
    w(47, 1701, "dokończenie protestacji Adama Połokowicza", "Protestacja"),
])
merge_or_add("Teresa", "Grzymałowska", "Grzymałowska, Teressy małżonkami, Theresiae Conjugum", "Kraśnik", "żona burmistrza Wojciecha Grzymałowskiego", [
    w(27, 1701, "współprotestująca z mężem przeciw Katarzynie Nowackiej", "Protestacja"),
    w(30, 1701, "współaktorka w sprawie o kontumację 14 grzywien", "Kontumacja"),
])
merge_or_add("Katarzyna", "Nowacka", "Nowacka, Katarzynie Nowackiey, Catarina Nowacka, Panią Katarzyną Nowacką, Catharinam Nowacka, Catharina Nowacka", "Kraśnik", "mieszczka", [
    w(27, 1701, "obwiniona w protestacji Grzymałowskich", "Protestacja"),
    w(30, 1701, "skazana kontumacyjnie na 14 grzywien", "Kontumacja"),
    w(32, 1701, "aktorka przeciw Barankowiczowi i Połokowiczowi o 70 zł", "Dylacja"),
    w(39, 1701, "kontumacja na instancję Jana Barankowicza", "Dylacja"),
    w(42, 1701, "kontumacja na instancję Jana Barankowicza", "Inkwizycja"),
])
merge_or_add("Jan", "Damraz", "Damraz, Ucciwy Jan Damraz Obywatel Krasnicki", "Kraśnik", "obywatel kraśnicki", [
    w(28, 1701, "protestujący przeciw Stanczykowi z Wilkołaza o pobicie u Szmula", "Protestacja"),
])
merge_or_add("Stanisław", "Krawiec", "Krawiec, Pracowitym Stanczykiem? z Wilkołaza", "Wilkołaz", "pracowity z Wilkołaza", [
    w(28, 1701, "obwiniony o gwałt i pobicie w domu krawca Szmula", "Protestacja"),
])
merge_or_add("Szmul", "Krawiec", "Krawiec, Starozakonnego Szmula Zyda Krawca Krasnickiego", "Kraśnik", "krawiec żydowski", [
    w(28, 1701, "w jego domu doszło do najścia przez ludzi z Wilkołaza", "Protestacja"),
])
merge_or_add("Matyasz", "Olczyk", "Olczyk, Matyaszem Olczykiem", "Kraśnik", "mieszczanin", [
    w(28, 1701, "pozwany przez Izraela o 3 zł 23 gr i wosk", "Dekret"),
])
merge_or_add("Stanisław", "Lubelski", "Lubelski, Stanisławem Lubelskim", "Kraśnik", "mieszkaniec", [
    w(29, 1701, "pozwany przez Nowaków o mieszkanie z Maryną bez małżeństwa", "Spór obyczajowy"),
])
merge_or_add("Pinchas", "Dawidowicz", "Dawidowicz, Starozakonnym Pinchasem Dawidowiczem Obywatelem Arendarzem Krasnickim, Pinchas Dawidowicz", "Kraśnik", "arendarz kraśnicki", [
    w(29, 1701, "pozwany przez Józefa Macaka o spisanie regestru długów", "Dekret"),
    w(32, 1701, "manifestujący przeciw Józefowi Macakowi", "Manifestacja"),
])
merge_or_add("Szmul", "Żyd Lubelski", "Żyd Lubelski, Niewiernym Szmulem Zydem Lubelskim, Niewiernym Szmulem Zydem Lubelskim", "Lublin", "obywatel żydowski lubelski", [
    w(30, 1701, "aktor przeciw Szymonowi Krotkiemu o oddanie do więzienia", "Dekret"),
    w(38, 1701, "aktor przeciw Stanisławowi Laskowi o dług", "Dekret"),
])
merge_or_add("Szymon", "Krotki", "Krotki, Szymonem Krotkim", "Kraśnik", "mieszczanin", [
    w(30, 1701, "skazany na więzienie w sprawie Żyda Szmula", "Dekret"),
])
merge_or_add("Jan", "Tułaszek", "Tułaszek, Janem Tułaszkiem?", "Kraśnik", "mieszczanin", [
    w(30, 1701, "aktor przeciw Stanisławowi Słocie o warsztat tkacki", "Dekret"),
])
merge_or_add("Stanisław", "Słota", "Słota, Stanisławem Słotą? Tkaczem", "Kraśnik", "tkacz", [
    w(30, 1701, "zobowiązany do zwrotu warsztatu tkackiego Janowi Tułaszkowi", "Dekret"),
])
merge_or_add("Stanisław", "Rządkowski", "Rządkowski, Stanisławem Rządkowskim", "Kraśnik", "mieszczanin", [
    w(30, 1701, "aktor przeciw Wojciechowi Dubajowi", "Dekret"),
])
merge_or_add("Wojciech", "Dubaj", "Dubaj, Woyciechem Dubaiem", "Kraśnik", "mieszczanin", [
    w(30, 1701, "pozwany przez Stanisława Rządkowskiego", "Dekret"),
    w(41, 1701, "pozwany przez Jakuba Żyda o dług z regestru", "Dekret"),
])
merge_or_add("Lejbuś", "Markowicz", "Markowicz, Niewierny Zyd Leybus Markowicz obywatel Krasnicki", "Kraśnik", "obywatel żydowski", [
    w(31, 1701, "kwitujący Wojciecha Skibkę i Pawła Kłopota z długów", "Kwitacja"),
])
merge_or_add("Wojciech", "Skibka", "Skibka, Ucciwy Woyciech Skibka?", "Kraśnik", "mieszczanin", [
    w(31, 1701, "spłacający 24 zł długu Lejbusiowi Markowiczowi", "Kwitacja"),
])
merge_or_add("Paweł", "Kłopot", "Kłopot, Paweł Kłopot, Pawłem Kłopotem, Pauli Kłopot", "Kraśnik", "mieszczanin", [
    w(31, 1701, "spłacający 15 zł długu Lejbusiowi Markowiczowi", "Kwitacja"),
    w(32, 1701, "aktor przeciw Andrzejowi Świgoniowi", "Dylacja"),
    w(33, 1701, "instygator inkwizycji przeciw Andrzejowi Gzymkowi", "Inkwizycja"),
    w(34, 1701, "aktor w dekrecie przeciw Andrzejowi Gzymkowi", "Dekret"),
])
merge_or_add("Katarzyna", "Golińska", "Golińska, Katarzyna żona Stanisława Golińskiego?", "Kraśnik", "żona Stanisława Golińskiego", [
    w(31, 1701, "strona w sporze z Pawłem i Matyaszem Nowakami", "Kwitacja"),
])
merge_or_add("Stanisław", "Goliński", "Goliński, Stanisława Golińskiego?", "Kraśnik", "mieszczanin", [
    w(31, 1701, "mąż Katarzyny Golińskiej", "Kwitacja"),
])
merge_or_add("Adam", "Połokowicz", "Połokowicz, Adamem Połokowiczem, Adamo Połokowicz Proconsule, Adama Połokowicza?, Adamo Połokowicz, Sławetny Pan Adam Połokowicz Rezydent, Adam Połokowicz", "Kraśnik", "burmistrz / prokonsul / rezydent", [
    w(32, 1701, "pozwany przez Katarzynę Nowacką o 70 zł", "Dylacja"),
    w(34, 1701, "zlecający z burmistrzem taksę w domu Maryanki", "Taksa"),
    w(35, 1701, "prokonsul na sesji z 8 III 1701 r.", "Fundacja klasztorna"),
    w(39, 1701, "współpozwany przez Wojciecha Grzymałowskiego", "Dylacja"),
    w(46, 1701, "rezydent protestujący przeciw burmistrzowi W. Grzymałowskiemu", "Protestacja"),
    w(47, 1701, "dokończenie protestacji przeciw Grzymałowskiemu", "Protestacja"),
])
merge_or_add("Tomasz", "Kaczmarek", "Kaczmarek, Tomasz Kaczmarek?", "Kraśnik", "mieszczanin", [
    w(32, 1701, "w sporze z Żydem Herszkiem", "Dylacja"),
])
merge_or_add("Herszek", "Żyd", "Żyd, Zydem Herszkiem", "Kraśnik", "obywatel żydowski", [
    w(32, 1701, "w sporze z Tomaszem Kaczmarkiem", "Dylacja"),
])
merge_or_add("Andrzej", "Świgoń", "Świgoń, Andrzeiem Swigoniem?", "Kraśnik", "mieszczanin", [
    w(32, 1701, "pozwany przez Pawła Kłopota", "Dylacja"),
])
merge_or_add("Tomasz", "Pająk", "Pająk, Thomas Payąk", "Kraśnik", "mieszczanin", [
    w(33, 1701, "strona w sporze z Janem Boszkiewiczem", "Dekret"),
])
merge_or_add("Jan", "Boszkiewicz", "Boszkiewicz, Jana Boszkiewicza?", "Kraśnik", "mieszczanin", [
    w(33, 1701, "strona w sporze z Tomaszem Pająkiem", "Dekret"),
])
merge_or_add("Paweł", "Słomkowski", "Słomkowski, Pawłem Słomkowskim?, Pana Pawła Słomkowskiego", "Kraśnik", "ławnik / mieszczanin", [
    w(33, 1701, "pozwany w egzekucji dekretu z 1700 r.", "Dekret"),
    w(34, 1701, "dłużnik w taksie towaru w domu Maryanki (30 zł)", "Taksa"),
])
merge_or_add("Jan", "Krypka", "Krypka, Joannes Krypka", "Kraśnik", "mieszczanin", [
    w(33, 1701, "współinstygator inkwizycji z Pawłem Kłopotem", "Inkwizycja"),
])
merge_or_add("Andrzej", "Gzymek", "Gzymek, Andrzeia Gzymka", "Kraśnik", "mieszczanin", [
    w(33, 1701, "obwiniony w inkwizycji Pawła Kłopota", "Inkwizycja"),
    w(34, 1701, "strona w dekrecie z Pawłem Kłopotem", "Dekret"),
])
merge_or_add("Tomasz", "Matyasz", "Matyasz, Thomas Matyasz?", "Kraśnik", "mieszczanin", [
    w(34, 1701, "submittujący się Żydowi na 15 zł", "Dekret"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk, Marcin Rymarczyk, Marcin Rymarczyk Woyt z Przedmiescia Piaski", "Piaski", "wójt przedmieścia Piaski / taksator", [
    w(34, 1701, "składający relację z taksy u Maryanki", "Relacja"),
    w(50, 1701, "wójt z Piasków uczestniczący w komplanacji w domu J. Barankowicza", "Komplanacja"),
])
merge_or_add("Stanisław", "Szafranek", "Szafranek, Stanisław Safranek", "Kraśnik / Zarzyce", "taksator miejski", [
    w(34, 1701, "współskładający relację z taksy u Maryanki", "Relacja"),
])
merge_or_add("Maryanka", "Maryanka", "Maryanka, Maryanki", "Kraśnik", "mieszkanka", [
    w(34, 1701, "w jej domu otaksowano towar w sekwestrze P. Słomkowskiego", "Taksa"),
])
merge_or_add("Jan", "Majowski", "Majowski, Joanne Maiowski Advocato", "Kraśnik", "wójt kraśnicki", [
    w(35, 1701, "wójt obecny przy sprzedaży gruntu Kłaka dla nowej fundacji", "Fundacja klasztorna"),
])
merge_or_add("Bartłomiej", "Kłak", "Kłak, Bartłomiey Kłak Młynarz Grzebienny, Bartłomiey", "Kraśnik", "młynarz grzebienny", [
    w(35, 1701, "sprzedawca połowy półłanka Jachowski dla nowej fundacji", "Fundacja klasztorna"),
    w(36, 1701, "dokończenie sprzedaży roli Jachowski za 240 zł", "Fundacja klasztorna"),
])
merge_or_add("Dorota", "Kłakowa", "Kłakowa, Dorota małżonkowie", "Kraśnik", "żona Bartłomieja Kłaka", [
    w(35, 1701, "współsprzedawczyni roli Jachowski dla nowej fundacji", "Fundacja klasztorna"),
])
merge_or_add("Tomasz", "Kłak", "Kłak, Tomasza", "Kraśnik", "syn Bartłomieja Kłaka", [
    w(35, 1701, "obecny przy sprzedaży ojcowskiej roli Jachowski", "Fundacja klasztorna"),
])
merge_or_add("Andrzej", "Kłak", "Kłak, Andrzeia Kłakow synow swoich", "Kraśnik", "syn Bartłomieja Kłaka", [
    w(35, 1701, "obecny przy sprzedaży ojcowskiej roli Jachowski", "Fundacja klasztorna"),
])
merge_or_add("Wojciech", "Warda", "Warda, Woyciecha Wardy", "Kraśnik", "przedmieszczanin", [
    w(35, 1701, "sąsiad kwatery roli sprzedanej przez Bartłomieja Kłaka", "Fundacja klasztorna"),
])
merge_or_add("Anna", "Zamoyska", "Zamoyska, JeyMci Pani Anny z Gnińskich Zamoyskiey Podskarbiney Wielkiey Koronney, Jasnie Wielmozney JeyMci Pani Anny z Gnińskich, Zamoyskiey Podskarbiney Wielkiey Koronney, JeyMci Pani Podskarbiney W.K.", "Zamość / Ordynacja", "podskarbina wielka koronna / fundatorka", [
    w(35, 1701, "nabywczyni gruntu B. Kłaka na nową fundację przy kościele", "Fundacja klasztorna"),
    w(36, 1701, "nabywczyni gruntu T. Łosieka na Zarzyce", "Fundacja klasztorna"),
    w(37, 1701, "fundatorka konwentu Obserwantek św. Klary w Kraśniku", "Fundacja klasztorna"),
    w(49, 1701, "wzmiankowana jako fundatorka przy intromisji dla ksieni", "Intromisja"),
])
merge_or_add("Tomasz", "Łosiek", "Łosiek, Tomasz Łosiek?", "Zarzyce", "przedmieszczanin kraśnicki", [
    w(36, 1701, "sprzedawca roli na Zarzyce z ogrodem i budynkiem za rzeką", "Fundacja klasztorna"),
])
merge_or_add("Maryna", "Łopasiowa", "Łopasiowa, Maryna de gente Łopasiowa? małżonkowie", "Zarzyce", "żona Tomasza Łosieka", [
    w(36, 1701, "współsprzedawczyni roli na Zarzyce", "Fundacja klasztorna"),
])
merge_or_add("Jan", "Prowokal", "Prowokal, Jana Króla?", "Zarzyce", "przedmieszczanin", [
    w(36, 1701, "sąsiad roli sprzedanej przez Tomasza Łosieka", "Fundacja klasztorna"),
])
merge_or_add("Piotr", "Kowalski", "Kowalski, Piotra Kowalskiego", "Zarzyce", "przedmieszczanin", [
    w(36, 1701, "sąsiad roli sprzedanej przez Tomasza Łosieka", "Fundacja klasztorna"),
])
merge_or_add("Ludwika Salomea", "Zamoyska", "Zamoyska, Przewielebney w Bogu JeyMci Panny Ludowiki Salomei Zamoyskiey Ksieni, Panny Ludowiki Salomei Zamoyskiey Ksieni, JeyMci Panny Ludowiki Salomei Zamoyskiey", "Kraśnik", "ksieni konwentu Obserwantek św. Klary w Kraśniku", [
    w(37, 1701, "odbiorczyni zapisu roli na Zarzyce za 220 zł na nową fundację", "Fundacja klasztorna"),
    w(48, 1701, "nabywczyni ćwierci roli od Grzegorza Piotrkowskiego za 160 zł", "Fundacja klasztorna"),
    w(49, 1701, "odbiorczyni urzędowej intromisji w nabytą ćwierć roli", "Intromisja"),
])
merge_or_add("Stanisław", "Lasek", "Lasek, Stanisławem Laskiem?", "Kraśnik", "mieszczanin", [
    w(38, 1701, "pozwany przez Szmula Żyda lubelskiego o dług", "Dekret"),
])
merge_or_add("Piotr", "Korpak", "Korpak, Piotrem Korpakiem?", "Kraśnik", "mieszczanin", [
    w(38, 1701, "pozwany z Wojciechem Parzyką o czynsz i dług", "Dekret"),
])
merge_or_add("Wojciech", "Parzyka", "Parzyka, Woyciechem Parzyką", "Kraśnik", "mieszczanin", [
    w(38, 1701, "współpozwany z Piotrem Korpakiem", "Dekret"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Tomaszem Kępką", "Kraśnik", "mieszczanin", [
    w(38, 1701, "pozwany w sprawie z 11 III 1701 r.", "Dylacja"),
])
merge_or_add("Jakub", "Kłopot", "Kłopot, Jakubem Kłopotem, Jacobi Kłopot", "Kraśnik", "mieszczanin", [
    w(38, 1701, "aktor przeciw Janowi Grymuzie o składki", "Dekret"),
    w(39, 1701, "strona w sprawie przeciw Janowi Grymuzie", "Dylacja"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Janem Grymuzą, Joannes Grymuza", "Kraśnik", "mieszczanin", [
    w(38, 1701, "pozwany przez Jakuba Kłopota o składki", "Dekret"),
    w(39, 1701, "niestawający pozwany w sprawie Jakuba Kłopota", "Dylacja"),
])
merge_or_add("Stanisław", "Szczutkowicz", "Szczutkowicz, Stanislao Szczutkowicz", "Kraśnik", "burmistrz kraśnicki", [
    w(39, 1701, "obecny na sesji sądu 14 III 1701 r.", "Dylacja"),
])
merge_or_add("Wojciech", "Boszkiewicz", "Boszkiewicz, Alberto Boszkiewicz, Woyciech Boszkiewicz Ławnik", "Kraśnik", "ławnik miejski", [
    w(39, 1701, "ławnik na sesji 14 III 1701 r.", "Dylacja"),
    w(49, 1701, "ławnik nadający intromisje Luterkom i ksieni Zamoyskiej", "Intromisja"),
])
merge_or_add("Tomasz", "Wodzik", "Wodzik, Thomas Wodzik?", "Kraśnik", "mieszczanin", [
    w(39, 1701, "aktor w sprawie sądowej z 14 III 1701 r.", "Dylacja"),
])
merge_or_add("Jan", "Żminda", "Żminda, Joannes Zminda", "Kraśnik", "mieszczanin", [
    w(39, 1701, "protestujący przeciw Matyaszowi Bielakowi o najście domu", "Protestacja"),
])
merge_or_add("Matyasz", "Bielak", "Bielak, Mathiam Bielak?", "Kraśnik", "mieszczanin", [
    w(39, 1701, "pozwany przez Jana Żmindę o najście domu", "Protestacja"),
])
merge_or_add("Szypko", "Dawidowicz", "Dawidowicz, Szypko Dawidowicz incola Crasnic.", "Kraśnik", "obywatel żydowski", [
    w(39, 1701, "aktor przeciw Kazimierzowi Koszykowiczowi o 28 zł", "Dekret"),
])
merge_or_add("Kazimierz", "Koszykowicz", "Koszykowicz, Kazimirz Koszykowicz?", "Kraśnik", "mieszczanin", [
    w(39, 1701, "pozwany przez Szypka Dawidowicza o 28 zł", "Dekret"),
])
merge_or_add("Cyryl", "Żyd", "Żyd, Niewierny Cyryl Żyd Obywatel Krasnicki", "Kraśnik", "obywatel żydowski", [
    w(40, 1701, "protestujący przeciw Sobkowi młynarzowi budzyńskiemu o pobicie", "Obdukcja"),
])
merge_or_add("Sobek", "Młynarz Budzyński", "Młynarz Budzyński, Sobek Młynarz Budzyński, Sobkowi Młynarzowi Budzyńskiemu", "Budzyń", "młynarz budzyński", [
    w(40, 1701, "obwiniony o pobicie Cyrla Żyda przy młynie o miarkę zboża", "Obdukcja"),
])
merge_or_add("Matyasz", "Zaleski", "Zaleski, Pomiernym Panem Matyaszem Zaleskim?", "Kraśnik", "mieszczanin", [
    w(41, 1701, "aktor przeciw Piotrowi Żmindzie o 4 zł", "Dekret"),
])
merge_or_add("Piotr", "Żminda", "Żminda, Piotrem Zmindą", "Kraśnik", "mieszczanin", [
    w(41, 1701, "pozwany przez Matyasza Zaleskiego o 4 zł", "Dekret"),
])
merge_or_add("Jan", "Stawiński", "Stawiński, Ucciwym Janem Stawińskim, Joannes Stawiński", "Kraśnik", "mieszczanin", [
    w(41, 1701, "aktor przeciw Elżbiecie Władyszkowej o 12 zł na chatce", "Dekret"),
    w(42, 1701, "2. świadek w sprawie bójki u Czayki", "Inkwizycja"),
])
merge_or_add("Elżbieta", "Władyszkowa", "Władyszkowa, Ucciwą Elzbietą Władyszkową?", "Kraśnik", "wdowa", [
    w(41, 1701, "pozwana przez Jana Stawińskiego o 12 zł na chatce na Podwalu", "Dekret"),
])
merge_or_add("Tomasz", "Kępa", "Kępa, H. Thomae Kępa", "Kraśnik", "mieszczanin", [
    w(41, 1701, "instygator inkwizycji w sprawie bójki u Czayki", "Inkwizycja"),
])
merge_or_add("Jan", "Sabat", "Sabat, Joannes Sabat", "Kraśnik", "mieszczanin", [
    w(41, 1701, "współinstygator inkwizycji z Tomaszem Kępą", "Inkwizycja"),
])
merge_or_add("Czayka", "Czayka", "Czayka, u Czayki", "Kraśnik", "gospodarz", [
    w(41, 1701, "w jego domu doszło do bójki między Tomaszem a Maciejem", "Inkwizycja"),
])
merge_or_add("Paweł", "Abel", "Abel, Paweł Abel", "Kraśnik", "mieszczanin", [
    w(42, 1701, "sprzedawca gruntu z chałupą Kazimierzowi Połokowiczowi za 110 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Anna", "Ablowa", "Ablowa, Anna małżonkowie", "Kraśnik", "żona Pawła Abla", [
    w(42, 1701, "współsprzedawczyni gruntu z chałupą za 110 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Kazimierz", "Połokowicz", "Połokowicz, Ucciwemu Kazimirzowi Połokowiczowi", "Podlesie", "przedmieszczanin", [
    w(42, 1701, "nabywca gruntu z chałupą od Pawła Abla za 110 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Katarzyna", "Łypikowa", "Łypikowa, Katarzynie Łypikowey?", "Podlesie", "żona Kazimierza Połokowicza", [
    w(42, 1701, "współnabywczyni gruntu z chałupą za 110 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Stanisławowa", "Parzyczyna", "Parzyczyna, Pani Stanisławowey Parzyczyny", "Podlesie", "przedmieszczka", [
    w(43, 1701, "sąsiadka gruntu sprzedanego przez Pawła Abla na Podlesiu", "Sprzedaż nieruchomości"),
])
merge_or_add("Stanisław", "Połokowicz", "Połokowicz, Pana Stanisława Połokowicza", "Podlesie", "przedmieszczanin", [
    w(43, 1701, "sąsiad gruntu sprzedanego Kazimierzowi Połokowiczowi", "Sprzedaż nieruchomości"),
])
merge_or_add("Szymon", "Połokowicz", "Połokowicz, Szymona Połokowiczów", "Podlesie", "przedmieszczanin", [
    w(43, 1701, "sąsiad gruntu na Podlesiu", "Sprzedaż nieruchomości"),
])
merge_or_add("Stefan", "Czutkowicz", "Czutkowicz, Stefan Czutkowicz Ławnik", "Kraśnik", "ławnik miejski", [
    w(43, 1701, "ławnik składający relację urzędową", "Relacja"),
])
merge_or_add("Matyasz", "Wadzian", "Wadzian, H. Mathiae Wadzian", "Kraśnik", "świadek", [
    w(44, 1701, "1. świadek w sprawie Macieja Nowaka", "Inkwizycja"),
])
merge_or_add("Marcin", "Kępka", "Kępka, Martinus Kępka", "Kraśnik", "świadek", [
    w(44, 1701, "2. świadek w sprawie Macieja Nowaka", "Inkwizycja"),
])
merge_or_add("Ewa", "Sosnkowiczowa", "Sosnkowiczowa, Ewa Sosnkowiczowa?", "Kraśnik", "świadek", [
    w(44, 1701, "3. świadek w sprawie Macieja Nowaka", "Inkwizycja"),
])
merge_or_add("Matyasz", "Olszyński", "Olszyński, Sławetnym Matyaszem Olszyńskim?, Olszyńskim", "Kraśnik", "mieszczanin", [
    w(44, 1701, "aktor przeciw Tomaszowi Kopciowi (14 III 1701 r.)", "Spór sądowy"),
    w(45, 1701, "dokończenie dekretu z Tomaszem Kopciem", "Dekret"),
])
merge_or_add("Tomasz", "Kopiec", "Kopiec, Tomaszem Kopciem, Kopciem", "Kraśnik", "mieszczanin", [
    w(44, 1701, "pozwany przez Matyasza Olszyńskiego", "Spór sądowy"),
    w(45, 1701, "dokończenie dekretu z Matyaszem Olszyńskim", "Dekret"),
])
merge_or_add("Beata", "Dalmaczykowa", "Dalmaczykowa, Beatą małżonką Jego", "Kraśnik", "żona Wojciecha Dalmaczyka", [
    w(45, 1701, "współaktorka z mężem przeciw Barankowiczom o zniesławienie", "Proces o zniesławienie"),
])
merge_or_add("Agnieszka", "Barankowiczówna", "Barankowiczówna, Agnieszka, Agnieszki Barankowiczowey", "Kraśnik", "córka Jana Barankowicza", [
    w(45, 1701, "pozwana o znieważenie Beaty Dalmaczykowej w domu Icka", "Proces o zniesławienie"),
    w(46, 1701, "objęta rotą przysięgi oczyszczającej przed Krucyfiksem", "Dekret"),
])
merge_or_add("Icek", "Żyd", "Żyd, w domu Icka", "Kraśnik", "mieszkaniec żydowski", [
    w(45, 1701, "w jego domu miało dojść do znieważenia Beaty Dalmaczykowej", "Proces o zniesławienie"),
])
merge_or_add("Zofia", "Zdebiowska", "Zdebiowska, Zofia Zdebiowska", "Kraśnik", "mieszczka", [
    w(46, 1701, "wzmiankowana w odwiedzeniu z Adamem Zdebiowiczem", "Dekret"),
])
merge_or_add("Adam", "Zdebiowicz", "Zdebiowicz, Adama Zdebiowicza", "Kraśnik", "mieszczanin", [
    w(46, 1701, "wzmiankowany w dekrecie obok Zofii Zdebiowskiej", "Dekret"),
    w(47, 1701, "sąsiad domu sprzedanego przez Kazimierza Jasieńskiego", "Sprzedaż nieruchomości"),
])
merge_or_add("Matyasz", "Kiciński", "Kiciński, Matyasza Kicińskiego?", "Kraśnik", "mieszczanin", [
    w(46, 1701, "wzmiankowany w dekrecie na fol. 22r", "Dekret"),
])
merge_or_add("Matyasz", "Szostayka", "Szostayka, H. Mathiae Szostayka?", "Kraśnik", "mieszczanin", [
    w(46, 1701, "aktor przeciw Janowi Gzymkowi (kontumacja)", "Kontumacja"),
])
merge_or_add("Jan", "Gzymek", "Gzymek, Joannes Gzymek", "Kraśnik", "mieszczanin", [
    w(46, 1701, "niestawający pozwany w sprawie Matyasza Szostayki", "Kontumacja"),
])
merge_or_add("Kazimierz", "Jasieński", "Jasieński, Kazimirz Jasienski Młynarz Krasnicki, Kazimirz Jasienski, Kazimirza Jasienskiego", "Kraśnik", "młynarz kraśnicki", [
    w(47, 1701, "sprzedawca domu drewnianego z placem Stanisławowi Luterkowi za 130 zł", "Sprzedaż nieruchomości"),
    w(48, 1701, "dokończenie sprzedaży domu Luterkom", "Sprzedaż nieruchomości"),
    w(49, 1701, "poprzedni właściciel domu przekazanego intromisją Luterkom", "Intromisja"),
])
merge_or_add("Anna", "Olkowska", "Olkowska, Anna Olkowska małżonkowie", "Kraśnik", "żona Kazimierza Jasieńskiego", [
    w(47, 1701, "współsprzedawczyni domu drewnianego za 130 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Stanisław", "Luterek", "Luterek, Ucciwym Stanisławowi Luterkowi Przedmieszczaninowi Krasnickiemu, Stanisławowi Luterkowi, Stanisława Luterka", "Kraśnik", "przedmieszczanin / mieszczanin kraśnicki", [
    w(47, 1701, "nabywca domu drewnianego z placem od K. Jasieńskiego za 130 zł", "Sprzedaż nieruchomości"),
    w(48, 1701, "dokończenie kupna domu od Jasieńskiego", "Sprzedaż nieruchomości"),
    w(49, 1701, "odbiorca urzędowej intromisji w kupiony dom", "Intromisja"),
])
merge_or_add("Anna", "Luterek", "Luterek, Annie małżonkom, Anny małżonków", "Kraśnik", "żona Stanisława Luterka", [
    w(47, 1701, "współnabywczyni domu drewnianego za 130 zł", "Sprzedaż nieruchomości"),
    w(49, 1701, "współodbiorczyni intromisji w dom po Jasieńskim", "Intromisja"),
])
merge_or_add("Grzegorz", "Piotrkowski", "Piotrkowski, Ucciwy Grzegorz Piotrkowski?, Grzegorza", "Kraśnik", "mieszczanin", [
    w(48, 1701, "sprzedawca ćwierci roli ksieni L.S. Zamoyskiej za 160 zł", "Fundacja klasztorna"),
    w(50, 1701, "poprzedni właściciel roli przekazanej intromisją", "Intromisja"),
])
merge_or_add("Ewa", "Bogdańska", "Bogdańska, Ewą Bogdańską?, Ewy małżonkow", "Kraśnik", "żona Grzegorza Piotrkowskiego", [
    w(48, 1701, "współsprzedawczyni ćwierci roli za 160 zł", "Fundacja klasztorna"),
    w(50, 1701, "współsprzedawczyni roli w akcie intromisji", "Intromisja"),
])
merge_or_add("Wojciech", "Kępka", "Kępka, Woyciecha Kępki", "Kraśnik", "przedmieszczanin", [
    w(48, 1701, "sąsiad ćwierci roli sprzedanej przez Grzegorza Piotrkowskiego", "Fundacja klasztorna"),
])
merge_or_add("Boguta", "Boguta", "Boguta, Boguty", "Kraśnik", "przedmieszczanin", [
    w(48, 1701, "sąsiad ćwierci roli sprzedanej konwentowi Obserwantek", "Fundacja klasztorna"),
])
merge_or_add("Adam Michał", "Pawełczyk", "Pawełczyk, Adam Michał Pawełczyk? Pisarz", "Kraśnik", "pisarz przysięgły", [
    w(49, 1701, "pisarz przysięgły obecny przy intromisjach Luterków i ksieni Zamoyskiej", "Intromisja"),
])
merge_or_add("Jakub", "Lis", "Lis, Jakub Lis z Przedmiescia Gory", "Góry", "przedmieszczanin z Gór", [
    w(50, 1701, "mediator w komplanacji o grunta Widorowska na Górach", "Komplanacja"),
])
merge_or_add("Paweł", "Kępka", "Kępka, Pawła Kępki", "Zarzyce", "przedmieszczanin z Zarzyc", [
    w(50, 1701, "mediator w komplanacji w domu Jana Barankowicza", "Komplanacja"),
])
merge_or_add("Jędrzej", "Gzymek", "Gzymek, Jędrzeia Gzymka Przedmieszczanina Krasnickiego", "Kraśnik", "przedmieszczanin kraśnicki", [
    w(50, 1701, "strona komplanacji zawartej w domu Jana Barankowicza", "Komplanacja"),
])
merge_or_add("Jakub", "Młynarczyk", "Młynarczyk, Jakub Młynarczyk Przedmieszczanin", "Kraśnik", "przedmieszczanin", [
    w(50, 1701, "mediator w komplanacji o grunta Widorowska na Górach", "Komplanacja"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 2 (#26-#50)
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
    if int(rec["nr_skanu"]) < 26:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j27_part2.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j27_part2.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j27_part2.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 2: {total_tokens}/{total_tokens} (100%).")
