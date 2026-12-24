#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 25 (skany #601-#625) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part25.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part24.json i main_data_j26_part25.json.
"""

import csv
import json
import re

with open("gen_data_j26_part24.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part25.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1732")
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


# #601–#625
merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik", "mieszczanin", [
    w(601, 1732, "kwitujący Ozyjasza Moszkowicza z 62 zł 15 gr (podpis)", "Kwitacja"),
    w(602, 1732, "kwitujący Ozyjasza Moszkowicza (dublet fol. 294v)", "Kwitacja (Dublet)"),
])
merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Zamość / Kraśnik", "kupiec", [
    w(601, 1732, "kwitowany z 62 zł 15 gr przez Tomasza Tyrawskiego", "Kwitacja"),
    w(602, 1732, "kwitowany (dublet fol. 294v)", "Kwitacja (Dublet)"),
])
merge_or_add("Mendel", "Abramowicz", "Mendel Abramowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(601, 1732, "zrzekający się pretensji na rzecz braci i szwagra", "Zapis"),
    w(602, 1732, "zrzekający się pretensji (dublet fol. 294v)", "Zapis (Dublet)"),
    w(603, 1732, "dokończenie zapisu z podpisem hebrajskim", "Zapis"),
])
merge_or_add("Dawid", "Abramowicz", "Dawid Abramowicz?", "Kraśnik", "mieszkaniec żydowski", [
    w(601, 1732, "brat Mendla Abramowicza", "Zapis"),
    w(602, 1732, "brat Mendla Abramowicza (dublet fol. 294v)", "Zapis (Dublet)"),
])
merge_or_add("Jankiel", "Abramowicz", "Jankiel Abramowicz?", "Kraśnik", "mieszkaniec żydowski", [
    w(601, 1732, "brat Mendla Abramowicza", "Zapis"),
    w(602, 1732, "brat Mendla Abramowicza (dublet fol. 294v)", "Zapis (Dublet)"),
])
merge_or_add("Zelik", "(szwagier Mendla)", "Zelik?", "Kraśnik", "szwagier Mendla Abramowicza", [
    w(601, 1732, "szwagier Mendla Abramowicza", "Zapis"),
    w(602, 1732, "szwagier Mendla Abramowicza (dublet fol. 294v)", "Zapis (Dublet)"),
])
merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "winiarz", [
    w(603, 1732, "obducent ran twarzy i nosa", "Obdukcja"),
    w(604, 1732, "aktor w dekrecie ze Stanisławem Wilczyńskim", "Dekret"),
])
merge_or_add("Anna", "Nowacka", "Nowacki", "Kraśnik", "żona Antoniego Nowackiego", [
    w(603, 1732, "obducentka z palcem przebitym nożem", "Obdukcja"),
    w(604, 1732, "współaktorka w dekrecie ze Stanisławem Wilczyńskim", "Dekret"),
])
merge_or_add("Stanisław", "Wilczyński", "Wilczyński", "Podlesie / Kraśnik", "młynarz podmiejski / podleski", [
    w(603, 1732, "pozwany w obdukcji Antoniego i Anny Nowackich", "Obdukcja"),
    w(604, 1732, "skazany na grzywny i więzienie w dekrecie z Nowackim", "Dekret"),
])
merge_or_add("Mikołaj", "Nowaczek", "Nowaczek", "Kraśnik", "mieszczanin", [
    w(603, 1732, "aktor przeciw Wawrzyńcowi Drąsiowi o zgnojenie żyta", "Dekret"),
    w(604, 1732, "wygrany w dokończeniu dekretu z Drąsiem", "Dekret"),
    w(608, 1732, "aktor przeciw Wawrzyńcowi Drąsiowi o 15 gr", "Dekret"),
    w(609, 1732, "aktor w dekrecie (dublet fol. 297v)", "Dekret (Dublet)"),
])
merge_or_add("Wawrzyniec", "Drąś", "Drąś", "Kraśnik", "mieszczanin", [
    w(603, 1732, "skazany na zwrot żyta i 3 grzywny sądowi", "Dekret"),
    w(604, 1732, "skazany na 2 dni więzienia i wadium 10 grzywien", "Dekret"),
    w(605, 1732, "wyręczony przez Stanisława Zdyba", "Poręczenie"),
    w(608, 1732, "zobowiązany do zapłaty 15 gr Nowaczkowi", "Dekret"),
    w(609, 1732, "pozwany w dekrecie (dublet fol. 297v)", "Dekret (Dublet)"),
])
merge_or_add("Zelik", "Mendlowicz", "Zelik Mendlowicz?", "Kraśnik", "mieszkaniec żydowski", [
    w(604, 1732, "aktor przeciw Adamowej Głowackiej o dług po mężu", "Dekret"),
    w(605, 1732, "wygrany na sumę 18 zł 15 gr", "Dekret"),
])
merge_or_add("Adamowa", "Głowacka", "Głowacki", "Kraśnik", "wdowa", [
    w(604, 1732, "pozwana przez Zelika Mendlowicza o dług po mężu", "Dekret"),
    w(605, 1732, "zobowiązana do spłaty 18 zł 15 gr", "Dekret"),
])
merge_or_add("Stanisław", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(605, 1732, "poręczający za Wawrzyńca Drąsia", "Poręczenie"),
])
merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "wdowa / szynkarka", [
    w(605, 1732, "aktorka przeciw Piotrowi Potokowiczowi i Stanisławowi Reliankowi", "Dekret"),
    w(608, 1732, "aktorka przeciw Antoniemu Krasnowskiemu i manifestująca przeciw Potokowiczowi", "Dekret / Manifestacja"),
    w(609, 1732, "aktorka i manifestująca (dublet fol. 297v)", "Dekret / Manifestacja (Dublet)"),
    w(611, 1732, "aktorka przeciw Grymuzie, sukcesorom Solickiego i Skandze", "Dekret / Dylacja"),
    w(612, 1732, "aktorka przeciw Skandze, Barankowiczowi i Zdybiowiczowi", "Dekret / Dylacja"),
    w(614, 1732, "aktorka przeciw Kazimierzowi Barankowiczowi o 10 zł", "Dylacja"),
    w(622, 1732, "skarżąca o zaginiony słód we młynie podmiejskim", "Protestacja"),
])
merge_or_add("Piotr", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(605, 1732, "pozwany przez Maryankę o dług za trunki", "Dekret"),
    w(608, 1732, "pozwany w manifestacji Maryanki o niestawienie na przysięgę", "Manifestacja"),
    w(609, 1732, "pozwany w manifestacji (dublet fol. 297v)", "Manifestacja (Dublet)"),
])
merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(605, 1732, "zobowiązany do spłaty 11 zł 10 gr Maryance w 2 ratach", "Dekret"),
    w(617, 1732, "skarżący Wojciecha Jardzyka o szkodę w życie", "Wizja"),
    w(620, 1732, "aktor w dekrecie przeciw Wojciechowi Jardzykowi (30 snopów)", "Dekret"),
    w(623, 1732, "świadek drugi w inkwizycji Marcina Golińskiego o wołu", "Inkwizycja"),
])
merge_or_add("Józefowa", "Macułowa", "Macuła?", "Kraśnik", "wdowa", [
    w(606, 1732, "aktorka przeciw Janowi Fijałkowiczowi o ogród", "Dekret"),
])
merge_or_add("Jan", "Fijałkowicz", "Fijałkowicz", "Kraśnik", "mieszczanin", [
    w(606, 1732, "pozwany o zagnojenie i zasianie ogrodu oraz naprawę płotów", "Dekret"),
])
merge_or_add("Stanisław", "Wolańczyk", "Wolańczyk", "Kraśnik", "mieszczanin", [
    w(606, 1732, "aktor przeciw Jakubowi młynarzowi grzebiennemu o 14 zł", "Dylacja"),
    w(607, 1732, "inicjator inkwizycji i aktor o staje pola zasianego tatarką", "Inkwizycja / Dekret"),
])
merge_or_add("Jakub", "Brześ", "Brześ?", "Kraśnik / okolice", "młynarz grzebienny", [
    w(606, 1732, "pozwany przez Stanisława Wolańczyka o 14 zł", "Dylacja"),
    w(607, 1732, "pozwany w dekrecie o staje pola na roli tokarskiej", "Dekret"),
])
merge_or_add("Adamowa", "Tokarczykowa", "Tokarczyk", "Kraśnik", "mieszczka", [
    w(606, 1732, "wskazana na świadka w dylacji Wolańczyka", "Dylacja"),
])
merge_or_add("Tomasz", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(606, 1732, "aktor przeciw Matyjaszowi Tokarzowi o kwaterę na Piasku", "Dylacja"),
    w(607, 1732, "strona w dokończeniu dylacji o kwaterę na Piasku", "Dylacja"),
])
merge_or_add("Matyjasz", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin", [
    w(606, 1732, "pozwany przez Tomasza Trojczaka o kwaterę na Piasku", "Dylacja"),
    w(607, 1732, "pozwany w dokończeniu dylacji Trojczaka", "Dylacja"),
])
merge_or_add("Antoni", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin", [
    w(607, 1732, "świadek w dylacji Tomasza Trojczaka", "Dylacja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "ławnik / mieszczanin", [
    w(607, 1732, "świadek w dylacji Tomasza Trojczaka", "Dylacja"),
    w(615, 1732, "ławnik przy intromisji niwki Pajczowskiej", "Intromisja"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(607, 1732, "świadek w dylacji Tomasza Trojczaka", "Dylacja"),
])
merge_or_add("Wojciech", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(607, 1732, "świadek w inkwizycji Stanisława Wolańczyka", "Inkwizycja"),
])
merge_or_add("Michał", "Grzęda", "Grzęda", "Kraśnik", "mieszczanin (zmarły)", [
    w(607, 1732, "pożyczający 10 zł i zboże na staje pola", "Inkwizycja"),
])
merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin (zmarły)", [
    w(607, 1732, "wymieniony w inkwizycji i dekrecie Wolańczyka", "Inkwizycja / Dekret"),
])
merge_or_add("Antoni", "Krasnowski", "Krasnowski?", "Kraśnik", "mieszczanin", [
    w(608, 1732, "pozwany przez Maryankę wdowę o zwrot kufy", "Dekret"),
    w(609, 1732, "pozwany w dekrecie (dublet fol. 297v)", "Dekret (Dublet)"),
])
merge_or_add("Jan", "Małborski", "Małborski", "Kraśnik", "mieszczanin", [
    w(608, 1732, "skarżący Janową Chudzikową o zbicie żony i krwawiący fartuch", "Protestacja"),
    w(609, 1732, "skarżący (dublet fol. 297v)", "Protestacja (Dublet)"),
    w(622, 1732, "wymieniony w zeznaniu Maryasza Strugi o mąkę", "Inkwizycja"),
])
merge_or_add("Janowa", "Chudzikowa", "Chudzik", "Kraśnik", "wdowa", [
    w(608, 1732, "pozwana przez Jana Małborskiego", "Protestacja"),
    w(609, 1732, "pozwana (dublet fol. 297v)", "Protestacja (Dublet)"),
    w(615, 1732, "strona w dekrecie z Wawrzyńcową Pyzikową o 4 korce żyta", "Dekret"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(610, 1732, "aresztujący niwkę i sprzedający niwkę szafrankowską za 20 zł", "Areszt / Intromisja"),
    w(612, 1732, "pozwany przez Maryankę o 6 zł", "Dylacja"),
    w(614, 1732, "pozwany przez Maryankę (10 zł) i przez cech kuśnierski (50 zł)", "Dylacja / Dekret"),
    w(615, 1732, "pozwany w dokończeniu dekretu cechu kuśnierskiego", "Dekret"),
    w(625, 1732, "wspomniany w zeznaniu o długu wobec Cwiekowej", "Inkwizycja"),
])
merge_or_add("Grzegorz", "Rzepka", "Rzepka", "Kraśnik", "mieszczanin", [
    w(610, 1732, "nabywca niwki szafrankowskiej za 20 zł", "Areszt / Intromisja"),
])
merge_or_add("Agnieszka", "Czorówna", "Czorówna?", "Kraśnik", "mieszczka", [
    w(610, 1732, "współsprzedająca niwkę szafrankowską za 20 zł", "Intromisja"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "sławetny", [
    w(610, 1732, "pozwany w protestacji Marcinowej Cwiekowej", "Intromisja / Protestacja"),
    w(614, 1732, "zmarły ojciec, który zapisał 50 zł na niwce Pajczowskiej", "Dekret"),
    w(615, 1732, "zmarły ojciec wspomniany w dokończeniu dekretu", "Dekret"),
    w(619, 1732, "pozwany przez Marcinową Cwiekową o zadanie złodziejstwa", "Dylacja"),
    w(621, 1732, "pozwany przez Marcina Walaguskiego", "Dylacja"),
    w(624, 1732, "pozwany w manifestacji Marcina Golińskiego", "Manifestacja"),
    w(625, 1732, "uczestnik kłótni w stodole w zeznaniu Kidackiego", "Inkwizycja"),
])
merge_or_add("Małgorzata", "Zdybiówna", "Zdyb", "Kraśnik", "mieszczka", [
    w(610, 1732, "współnabywczyni niwki szafrankowskiej za 20 zł", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(610, 1732, "wójt przy intromisji niwki szafrankowskiej", "Intromisja"),
    w(613, 1732, "wójt przy intromisji gruntu kowalskiego", "Intromisja"),
    w(614, 1732, "wójt w dekrecie cechu kuśnierskiego o 50 zł", "Dekret"),
    w(620, 1732, "wójt przy intromisji ogródka Pańskiego", "Intromisja"),
    w(625, 1732, "wójt przy intromisji domu Eliasza Moszkowicza", "Intromisja"),
])
merge_or_add("Benedykt", "Świątkowski", "Świątkowski", "Kraśnik", "burmistrz", [
    w(610, 1732, "burmistrz przy intromisji niwki szafrankowskiej", "Intromisja"),
    w(613, 1732, "burmistrz przy intromisji gruntu kowalskiego", "Intromisja"),
    w(616, 1732, "aktor przeciw Szymonowi Marszałkowi o długi i rozliczenia", "Dekret"),
    w(625, 1732, "burmistrz przy intromisji domu Eliasza Moszkowicza", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Zdybiowicz", "Kraśnik", "ławnik", [
    w(610, 1732, "ławnik przy intromisji niwki szafrankowskiej", "Intromisja"),
    w(612, 1732, "pozwany przez Maryankę o 6 zł 15 gr", "Dekret"),
    w(615, 1732, "ławnik przy intromisji niwki Pajczowskiej", "Intromisja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "pisarz miejski", [
    w(610, 1732, "pisarz przy intromisji niwki szafrankowskiej", "Intromisja"),
    w(613, 1732, "pisarz przy intromisji gruntu kowalskiego", "Intromisja"),
    w(615, 1732, "pisarz przy intromisji niwki Pajczowskiej", "Intromisja"),
    w(620, 1732, "pisarz przy intromisji ogródka Pańskiego", "Intromisja"),
])
merge_or_add("Marcinowa", "Cwieka", "Cwiekowa", "Kraśnik", "mieszczka", [
    w(610, 1732, "protestująca przeciw Janowi Barankowiczowi i żonie", "Protestacja"),
    w(619, 1732, "aktorka przeciw Janowi Barankowiczowi", "Dylacja"),
    w(621, 1732, "wspomniana w dylacji Marcina Walaguskiego", "Dylacja"),
    w(624, 1732, "współinicjatorka inkwizycji przeciw Barankowiczowej", "Inkwizycja"),
    w(625, 1732, "strona w kłótni z Barankowiczową w zeznaniu Kidackiego", "Inkwizycja"),
])
merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "sławetny", [
    w(610, 1732, "protestujący przeciw Matyjaszowi Strudze", "Protestacja"),
    w(611, 1732, "dokończenie protestacji o pobicie żony i głowy", "Protestacja"),
    w(624, 1732, "aktor w dekrecie przeciw Matyjaszowi Strudze o zniewagę żony", "Dekret"),
])
merge_or_add("Matyjasz", "Struga", "Struga", "Kraśnik", "mieszczanin", [
    w(610, 1732, "pozwany w protestacji Jana Chordejowskiego", "Protestacja"),
    w(611, 1732, "pozwany w dokończeniu protestacji Chordejowskiego", "Protestacja"),
    w(624, 1732, "zobowiązany do przeproszenia żony Chordejowskiego", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin", [
    w(611, 1732, "pozwany przez Maryankę o 32 zł 15 gr", "Dekret"),
    w(624, 1732, "świadek pierwszy w inkwizycji Marcina Cwieki", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Solicki", "Solicki", "Kraśnik", "mieszczanin (zmarły)", [
    w(611, 1732, "zmarły, po którym pozostał dług 60 zł na niwce", "Dylacja"),
])
merge_or_add("Mikołaj", "Skanga", "Skanga", "Kraśnik", "sławetny", [
    w(611, 1732, "pozwany przez Maryankę o 21 zł", "Dekret"),
    w(612, 1732, "dokończenie dekretu z Maryanką", "Dekret"),
])
merge_or_add("Józef", "Godowski", "Godowski?", "Kraśnik", "mieszczanin", [
    w(612, 1732, "wskazany do porachowania w dylacji Barankowicza", "Dylacja"),
])
merge_or_add("Esterka", "Boruchowa", "Esterka Boruchowa", "Kraśnik", "wdowa żydowska", [
    w(612, 1732, "protestująca przeciw pasierbowi Leybusiowi Boruchowiczowi", "Protestacja"),
])
merge_or_add("Leybuś", "Boruchowicz", "Leybuś Boruchowicz", "Kraśnik", "pasierb Esterki Boruchowej", [
    w(612, 1732, "pozwany o złamanie dekretu ekonoma generalnego", "Protestacja"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski", "Ordynacja Zamojska", "ekonom generalny Ordynacji Zamojskiej", [
    w(612, 1732, "ekonom generalny, autor dekretu w Szczebrzeszynie", "Protestacja"),
    w(625, 1732, "ekonom generalny zlecający przydanie placu Eliaszowi Moszkowiczowi", "Intromisja"),
])
merge_or_add("Leyba", "Herszkowicz", "Leyba Herszkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(613, 1732, "aresztujący budowę domu przez Fendla Zymbolowicza", "Areszt"),
])
merge_or_add("Fendel", "Zymbolowicz", "Fendel Zymbolowicz?", "Kraśnik", "mieszkaniec żydowski", [
    w(613, 1732, "budujący dom na placu niegdyś Żmindińskim", "Areszt"),
])
merge_or_add("Stanisław", "Kowalski", "Kowalski?", "Kraśnik", "mieszczanin (zmarły)", [
    w(613, 1732, "zmarły, po którym nadano ogródek pod łaźnią żydowską", "Intromisja"),
])
merge_or_add("Kazimierzowa", "Solicka", "Solicki", "Kraśnik", "wdowa", [
    w(613, 1732, "sąsiadka ogródka pod łaźnią żydowską", "Intromisja"),
    w(614, 1732, "aktorka przeciw Michałowi Posoniakowi o komorne", "Dekret"),
])
merge_or_add("Michał", "Posoniak", "Posoniak", "Kraśnik", "mieszczanin", [
    w(613, 1732, "obdarowany ogródkiem pod łaźnią żydowską", "Intromisja"),
    w(614, 1732, "pozwany przez Kazimierzową Solicką o komorne", "Dekret"),
    w(621, 1732, "odbierający po 20 gr widerkaufu z winiarni Icka Jarosławskiego", "Nadanie"),
])
merge_or_add("Jadwiga", "Posoniakowa", "Posoniak", "Kraśnik", "mieszczka", [
    w(613, 1732, "współobdarowana ogródkiem pod łaźnią żydowską", "Intromisja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "burmistrz", [
    w(613, 1732, "burmistrz przy intromisji gruntu kowalskiego", "Intromisja"),
    w(620, 1732, "burmistrz przy intromisji ogródka Pańskiego", "Intromisja"),
    w(625, 1732, "burmistrz przy intromisji domu Eliasza Moszkowicza", "Intromisja"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek", "Kraśnik", "burmistrz", [
    w(613, 1732, "burmistrz przy intromisji gruntu kowalskiego", "Intromisja"),
    w(615, 1732, "burmistrz przy intromisji niwki Pajczowskiej", "Intromisja"),
    w(616, 1732, "pozwany przez Benedykta Świątkowskiego o długi", "Dekret"),
    w(617, 1732, "burmistrz na wizji szkody Stanisława Relianka", "Wizja"),
    w(620, 1732, "burmistrz przy intromisji ogródka Pańskiego", "Intromisja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń", "Kraśnik", "ławnik", [
    w(613, 1732, "ławnik przy intromisji gruntu kowalskiego", "Intromisja"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk", "Kraśnik", "woźny miejski", [
    w(613, 1732, "woźny przy intromisji gruntu kowalskiego", "Intromisja"),
    w(615, 1732, "woźny przy intromisji niwki Pajczowskiej", "Intromisja"),
    w(620, 1732, "woźny przy intromisji ogródka Pańskiego", "Intromisja"),
])
merge_or_add("Wojciech", "Łoza", "Łoza", "Kraśnik", "mieszczanin (zmarły)", [
    w(614, 1732, "testator 50 zł legowanych do cechu kuśnierskiego", "Dekret"),
])
merge_or_add("Wawrzyńcowa", "Pyzikowa", "Pyzik", "Kraśnik", "mieszczka", [
    w(615, 1732, "strona w dekrecie przeciw Janowej Chudzikowej o 4 korce żyta", "Dekret"),
])
merge_or_add("Jan", "Morel", "Morel", "Kraśnik", "ławnik", [
    w(615, 1732, "ławnik przy intromisji niwki Pajczowskiej", "Intromisja"),
])
merge_or_add("(N)", "Rzatkowski", "Rzatkowski", "Kraśnik", "sławetny", [
    w(616, 1732, "wymieniony w rozliczeniach Świątkowskiego i Marszałka", "Dekret"),
])
merge_or_add("(N)", "Janicki", "Janicki", "Kraśnik / okolice", "wierzyciel na 49 zł", [
    w(616, 1732, "wierzyciel wymieniony w dekrecie Świątkowskiego", "Dekret"),
])
merge_or_add("Niewierny", "Herszko", "Herszko", "Kraśnik", "mieszkaniec żydowski", [
    w(616, 1732, "wskazany do inkwizycji w sprawie przemyty", "Dekret"),
])
merge_or_add("Szymon", "Tokarski", "Tokarski", "Kraśnik", "mieszczanin", [
    w(617, 1732, "protestujący przeciw Kazimierzowej Pilaszkiewiczowej", "Protestacja"),
    w(619, 1732, "aktor w dekrecie przeciw Kazimierzowi Pilaszkiewiczowi", "Dekret"),
])
merge_or_add("Kazimierzowa", "Pielaszkiewiczowa", "Pilaszkiewicz", "Kraśnik", "mieszczka", [
    w(617, 1732, "pozwana w protestacji Szymona Tokarskiego", "Protestacja"),
])
merge_or_add("Benedykt", "Rzatkowski", "Rzatkowski", "Kraśnik", "sławetny (pracodawca parobka)", [
    w(617, 1732, "wymieniony przy obdukcji swojego parobka", "Obdukcja"),
])
merge_or_add("Janowa", "Jardzykowa", "Jardzyk", "Kraśnik", "mieszczka (brzemienna)", [
    w(617, 1732, "obducentka z rozciętym palcem i ranami ciała", "Obdukcja"),
])
merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(617, 1732, "pozwany przez Stanisława Relianka o szkodę w życie", "Wizja"),
    w(620, 1732, "skazany na zwrot 30 snopów żyta i 2 grzywny", "Dekret"),
    w(623, 1732, "uczestnik kradzieży wołu w zeznaniu Jana Rodzonka", "Inkwizycja"),
])
merge_or_add("Franciszek", "Wilczyński", "Wilczyński", "Kraśnik", "ławnik kraśnicki", [
    w(617, 1732, "ławnik na wizji szkody Stanisława Relianka", "Wizja"),
    w(620, 1732, "ławnik przy intromisji ogródka Pańskiego", "Intromisja"),
])
merge_or_add("Jan", "Rodzonek", "Rodzonek", "Kraśnik", "mieszczanin", [
    w(617, 1732, "obecny na wizji szkody Stanisława Relianka", "Wizja"),
    w(623, 1732, "świadek pierwszy w inkwizycji Marcina Golińskiego o wołu", "Inkwizycja"),
])
merge_or_add("Jędrzej", "Leśniowski", "Leśniowski", "Radomyśl / Radom", "mieszczanin i kramarz jarmarczny", [
    w(618, 1732, "aktor w sprawie jarmarcznej przeciw Józefowi Okrasińskiemu", "Dekret"),
])
merge_or_add("Mateusz", "Leśniowski", "Leśniowski", "Radomyśl / Radom", "syn Jędrzeja Leśniowskiego", [
    w(618, 1732, "współaktor w sprawie jarmarcznej", "Dekret"),
])
merge_or_add("Józef", "Okrasiński", "Okrasiński", "Urzędów", "mieszczanin urzędowski / kramarz", [
    w(618, 1732, "pozwany w sprawie jarmarcznej (wadium 15 grzywien)", "Dekret"),
])
merge_or_add("Jakub", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(619, 1732, "aktor w dylacji przeciw Andrzejowi Pcionkowi", "Dylacja"),
])
merge_or_add("Andrzej", "Pcionek", "Pcionek", "Kraśnik", "mieszczanin", [
    w(619, 1732, "pozwany w dylacji Jakuba Trojczaka", "Dylacja"),
])
merge_or_add("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin", [
    w(619, 1732, "skazany na 2 grzywny, 2 dni więzienia i deprekację za żonę", "Dekret"),
])
merge_or_add("Regina", "Tenorowiczówna", "Tenorowicz?", "Kraśnik", "sukcesorka", [
    w(620, 1732, "sprzedająca ogródek Pański przy murze za 15 zł", "Intromisja"),
])
merge_or_add("Herszek", "Eliaszowicz", "Herszek Eliaszowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(620, 1732, "nabywca ogródka Pańskiego przy murze za 15 zł", "Intromisja"),
])
merge_or_add("Basia", "Lewkowiczówna", "Lewkowicz", "Kraśnik", "mieszkanka żydowska", [
    w(620, 1732, "współnabywczyni ogródka Pańskiego przy murze za 15 zł", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "burmistrz", [
    w(620, 1732, "burmistrz przy intromisji ogródka Pańskiego", "Intromisja"),
])
merge_or_add("Marcin", "Walaguski", "Walaguski?", "Urzędów", "mieszczanin urzędowski", [
    w(621, 1732, "aktor przeciw Janowi Barankowiczowi o pomówienie Cwiekowej", "Dylacja"),
])
merge_or_add("Icek", "Jarosławski", "Icek Jarosławski", "Kraśnik", "mieszkaniec żydowski (zmarły)", [
    w(621, 1732, "zmarły, po którym winiarnię za furtką nadano Ickowi Mendlowiczowi", "Nadanie"),
])
merge_or_add("Icek", "Mendlowicz", "Icek Mendlowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(621, 1732, "obdarowany winiarnią za furtką przy łaźni żydowskiej", "Nadanie"),
])
merge_or_add("Hodyca", "Jarosławska", "Hodyca Jarosławska?", "Kraśnik", "córka Icka", [
    w(621, 1732, "współobdarowana winiarnią za furtką", "Nadanie"),
])
merge_or_add("Marcin", "Chudzik", "Chudzik", "Kraśnik", "winiarz / pasierb młynarza", [
    w(622, 1732, "winiarz w sprawie zaginionego słodu oraz sprzedaży mąki", "Protestacja / Inkwizycja"),
])
merge_or_add("Niewierny", "Pinkwas", "Pinkwas", "Kraśnik", "arendarz żydowski", [
    w(622, 1732, "protestujący przeciw młynarzowi Stanisławowi Wilkowi", "Protestacja / Inkwizycja"),
])
merge_or_add("Stanisław", "Wilk", "Wilk", "Podlesie / Kraśnik", "młynarz podmiejski", [
    w(622, 1732, "pozwany przez Pinkwasa o 2 spusty gorzałki i napaść z siekierą", "Protestacja / Inkwizycja"),
])
merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(622, 1732, "wymieniony w zeznaniu Maryasza Strugi o mąkę", "Inkwizycja"),
])
merge_or_add("Marcin", "Goliński", "Goliński", "Urzędów", "pisarz urzędowski", [
    w(623, 1732, "inicjator inkwizycji w sprawie zabłąkanego wołu", "Inkwizycja"),
    w(624, 1732, "manifestujący przeciw Janowi Barankowiczowi", "Manifestacja"),
    w(625, 1732, "wymieniony w zeznaniu Stanisława Kidackiego", "Inkwizycja"),
])
merge_or_add("(N)", "Regina", "Regina", "Kraśnik", "siostra wymieniona w zeznaniu Rodzonka", [
    w(623, 1732, "zagnająca wołu do chlewa w zeznaniu Rodzonka", "Inkwizycja"),
])
merge_or_add("Abram", "Szmulowicz", "Abramek", "Kraśnik", "mieszkaniec żydowski", [
    w(623, 1732, "nabywca wołu w zeznaniu Jana Rodzonka", "Inkwizycja"),
])
merge_or_add("Marcin", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(623, 1732, "świadek trzeci w inkwizycji o wołu i 2 bitych talarach", "Inkwizycja"),
])
merge_or_add("Marcinowa", "Wardężyna", "Wardęga", "Kraśnik", "mieszczka", [
    w(623, 1732, "wymieniona w zeznaniu Marcina Kępy", "Inkwizycja"),
])
merge_or_add("Marcin", "Cwieka", "Cwieka", "Kraśnik", "mieszczanin", [
    w(624, 1732, "inicjator inkwizycji w sprawie kłótni w stodole", "Inkwizycja"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacki", "Kraśnik", "sławetny", [
    w(624, 1732, "świadek drugi w inkwizycji Marcina Cwieki", "Inkwizycja"),
    w(625, 1732, "dokończenie zeznania o kłótni Cwiekowej z Barankowiczową", "Inkwizycja"),
])
merge_or_add("Janowa", "Barankowiczowa", "Barankowicz", "Kraśnik", "mieszczka", [
    w(624, 1732, "strona w kłótni z Marcinową Cwiekową", "Inkwizycja"),
])
merge_or_add("Antoni", "Wilgocki", "Wilgocki", "Kraśnik", "sławetny", [
    w(625, 1732, "świadek drugi w inkwizycji Marcina Cwieki", "Inkwizycja"),
])
merge_or_add("Szymon", "Wiatrek", "Wiatrek", "Kraśnik", "mieszczanin", [
    w(625, 1732, "sąsiad szacujący szkodę w życie (36 snopów)", "Wizja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin", [
    w(625, 1732, "sąsiad szacujący szkodę w życie (36 snopów)", "Wizja"),
])
merge_or_add("(N)", "Paweł", "Paweł", "Kraśnik", "parobek / sprawca szkody", [
    w(625, 1732, "sprawca szkody 36 snopów u Tomasza Celeja", "Wizja"),
])
merge_or_add("Tomasz", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(625, 1732, "poszkodowany w życie na 36 snopów", "Wizja"),
])
merge_or_add("Eliasz", "Moszkowicz", "Eliasz Moszkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(625, 1732, "nabywca domu za 240 zł z przydaniem placu", "Intromisja"),
])
merge_or_add("Chana", "Ickówna", "Ickówna?", "Kraśnik", "mieszkanka żydowska", [
    w(625, 1732, "współnabywczyni domu za 240 zł", "Intromisja"),
])
merge_or_add("Izrael", "Rossynowicz", "Izrael Rossynowicz?", "Kraśnik", "mieszkaniec żydowski", [
    w(625, 1732, "sprzedający dom za 240 zł", "Intromisja"),
])
merge_or_add("Sara", "Majerówna", "Majer", "Kraśnik", "mieszkanka żydowska", [
    w(625, 1732, "współsprzedająca dom za 240 zł", "Intromisja"),
])
merge_or_add("Chaim", "Ickowicz", "Chaim Ickowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(625, 1732, "właściciel sąsiedniego domu przy przydanym placu", "Intromisja"),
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
    if int(rec["nr_skanu"]) < 601:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part25.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part25.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part25.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 25: {total_tokens}/{total_tokens} (100%).")
