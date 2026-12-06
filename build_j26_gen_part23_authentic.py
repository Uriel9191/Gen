#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 23 (skany #551-#575) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part23.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part22.json i main_data_j26_part23.json.
"""

import csv
import json
import re

with open("gen_data_j26_part22.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part23.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1728–1731")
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


# #551–#575
merge_or_add("Marian", "Rzeczycki", "Rzeczycki", "Kraśnik / okolice", "szlachetny", [
    w(551, 1728, "strona w dokończeniu dekretu o konia", "Dekret"),
])
merge_or_add("Matyjasz", "Latosiewicz", "Latosiewicz", "Kraśnik", "mieszczanin", [
    w(551, 1728, "aktor przeciw Matyjaszowi Kruczkowi o 5 zł 23 gr i pobicie", "Dekret"),
])
merge_or_add("Matyjasz", "Kruczek", "Kruczek", "Kraśnik", "mieszczanin", [
    w(551, 1728, "pozwany przez Latosiewicza, Leybę Herszkowicza i Maryasza Mariańczyka", "Dekret / Komplanacja"),
    w(552, 1728, "strona w ugodzie z Leybą Herszkowiczem o żyto", "Komplanacja"),
    w(560, 1728, "pozwany przez Matyjasza Mariańczyka", "Dekret"),
    w(561, 1728, "pozwany w dekrecie o korzec żyta i 3 zł 25 gr", "Dekret"),
])
merge_or_add("Leyba", "Herszkowicz", "Leyba Herszkowicz, Leybuś Herszkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(551, 1728, "aktor przeciw Matyjaszowi Kruczkowi o 4 korce żyta", "Dekret"),
    w(552, 1728, "strona w ugodzie z Matyjaszem Kruczkiem", "Komplanacja"),
    w(565, 1728, "aktor przeciw Stanisławowi Bałasowi", "Dekret"),
    w(566, 1728, "aktor o 50 zł 15 gr za gorzałkę i słód", "Dekret"),
])
merge_or_add("Maryasz", "Mariańczyk", "Mariańczyk", "Kraśnik", "mieszczanin", [
    w(551, 1728, "strona w komplanacji z Matyjaszem Kruczkiem o pobicie", "Komplanacja"),
])
merge_or_add("Moszek", "Jakubowicz", "Moszek Jakubowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(552, 1728, "składający przysięgę o 30 tynfów zginionych w Urzędowie (z podpisem)", "Przysięga"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin", [
    w(552, 1728, "protestujący przeciw Stanisławowi Medalowi o pobicie", "Protestacja"),
    w(565, 1728, "świadek na wizji szkody w sprawie Stanisława Biegaja", "Dylacja"),
    w(568, 1728, "świadek w inkwizycji Stanisława Brzesia o tatarkę", "Inkwizycja"),
    w(569, 1728, "świadek w inkwizycji Stanisława Brzesia (dublet fol. 279r)", "Inkwizycja (Dublet)"),
    w(571, 1728, "inicjator inkwizycji przeciw Tomaszowi Gołębiowi", "Inkwizycja"),
])
merge_or_add("Stanisław", "Medal", "Medal", "Kraśnik", "młodzian", [
    w(552, 1728, "pozwany w protestacji Łukasza Wójcika", "Protestacja"),
])
merge_or_add("Mikołaj", "Truszkowski", "Truszkowski?", "Kraśnik", "młodzian", [
    w(553, 1728, "aktor w dylacji przeciw Wojciechowi Jardzykowi", "Dylacja"),
])
merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(553, 1728, "pozwany przez Mikołaja Truszkowskiego", "Dylacja"),
    w(554, 1728, "teść zmarłego Stanisława Wiatrka (25 zł)", "Inkwizycja"),
    w(563, 1728, "protestujący przeciw Janowi Jardzykowi", "Protestacja"),
])
merge_or_add("Jan", "Chudzikowski", "Chudzikowski", "Kraśnik", "mieszczanin", [
    w(553, 1728, "aktor przeciw wdowie młynarce grzebiennej o 20 zł", "Dylacja"),
])
merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "mieszkanka żydowska / szynkarka", [
    w(553, 1728, "aktorka w sprawach z Józefem Gadowskim, Piotrem Wolakiem i Szymonem Kyktą", "Dylacja / Dekret"),
])
merge_or_add("Józef", "Gadowski", "Gadowski", "Kraśnik", "mieszczanin", [
    w(553, 1728, "pozwany w dylacji przez Maryankę", "Dylacja"),
])
merge_or_add("Piotr", "Wolak", "Wolak", "Kraśnik", "mieszczanin", [
    w(553, 1728, "pozwany przez Maryankę o 3 zł 5 gr", "Dekret"),
])
merge_or_add("Szymon", "Kykta", "Kykta?", "Kraśnik", "mieszczanin", [
    w(553, 1728, "pozwany przez Maryankę o gorzałkę i słód", "Dekret"),
])
merge_or_add("Juda", "Moszkowicz", "Juda Moszkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(553, 1728, "strona w sprawie o dług z Lewkiem", "Dylacja"),
    w(554, 1728, "strona w ugodzie o 40 zł z Lewkiem", "Ugoda"),
])
merge_or_add("Lewko", "Szymonowicz", "Lewko", "Kraśnik", "mieszkaniec żydowski", [
    w(553, 1728, "strona w sprawie o dług z Judą Moszkowiczem", "Dylacja"),
    w(554, 1728, "strona w ugodzie o 40 zł z Judą Moszkowiczem", "Ugoda"),
])
merge_or_add("Wojciech", "Koza", "Koza", "Przedmieście Kraśnika", "przedmieszczanin", [
    w(554, 1728, "inicjator inkwizycji i nabywca kwatery za 26 zł", "Inkwizycja / Intromisja"),
    w(557, 1728, "współaktor w sprawie spadku po Marcinie Celeju", "Dekret"),
])
merge_or_add("Szymon", "Wiatrek", "Wiatrek", "Kraśnik", "mieszczanin", [
    w(554, 1728, "świadek testamentu brata Stanisława i obecny przy intromisji", "Inkwizycja / Intromisja"),
    w(557, 1728, "obecny przy wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Stanisław", "Wiatrek", "Wiatrek", "Kraśnik", "mieszczanin (zmarły)", [
    w(554, 1728, "testator wspomniany w zeznaniu brata Szymona", "Inkwizycja"),
])
merge_or_add("Paweł", "Wiatrek", "Wiatrek", "Kraśnik", "mieszczanin", [
    w(554, 1728, "młodszy brat obdarowany wozem w testamencie", "Inkwizycja"),
    w(565, 1728, "ojciec chłopca, który zepchnął syna Relianka ze szranku", "Obdukcja"),
])
merge_or_add("Maryanna", "Jardzykówna", "Jardzyk", "Kraśnik", "mieszczka", [
    w(554, 1728, "sprzedająca kwaterę z domostwem za 26 zł", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "burmistrz", [
    w(554, 1728, "burmistrz przy intromisji kwatery", "Intromisja"),
    w(568, 1728, "obecny przy dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "obecny przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "burmistrz / prezydent", [
    w(554, 1728, "burmistrz przy intromisji kwatery", "Intromisja"),
    w(557, 1728, "burmistrz na wizji gruntowej na Błoniu", "Wizja"),
    w(561, 1728, "odebrał prezydencję 23 VIII 1728 od Adama Potokowicza", "Elekcja"),
])
merge_or_add("Jan", "Chrzanowski", "Chrzanowski", "Kraśnik", "pisarz miejski", [
    w(554, 1728, "pisarz przy intromisji kwatery", "Intromisja"),
    w(557, 1728, "pisarz przy wizji gruntowej na Błoniu", "Wizja"),
    w(565, 1728, "pisarz przysięgły na wizji szkody w tatarce", "Wizja"),
    w(567, 1728, "pisarz przy intromisji domu za Bramą Lubelską", "Intromisja"),
])
merge_or_add("Jan", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(554, 1728, "obecny przy intromisji kwatery", "Intromisja"),
    w(562, 1728, "obducent ran przeciw Wawrzyńcowi Rymarczykowi", "Obdukcja"),
    w(563, 1728, "pozwany w przysiędze i skardze o zaginioną świnię", "Przysięga / Protestacja"),
    w(565, 1728, "pozwany o szkodę w tatarce Kazimierzowej Pielaszkiewiczowej", "Wizja"),
    w(566, 1728, "pozwany w dylacji przez Kazimierzową Pielaszkiewiczową", "Dylacja"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk", "Kraśnik", "sługa miejski / woźny", [
    w(554, 1728, "sługa miejski obwołujący intromisję", "Intromisja"),
    w(567, 1728, "woźny obwołujący intromisję", "Intromisja"),
])
merge_or_add("Lachman", "Słomka", "Lachman Słomowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(554, 1728, "aktor przeciw Jędrzejowej młynarce grzebiennej", "Dekret"),
    w(555, 1728, "składający przysięgę w bóżnicy o 19 zł 15 gr", "Dekret"),
])
merge_or_add("Kazimierz", "Banek", "Banek", "Kraśnik", "mieszczanin", [
    w(555, 1728, "manifestujący przeciw Janowi Małborskiemu", "Manifestacja"),
])
merge_or_add("Jan", "Małborski", "Małborski", "Kraśnik", "mieszczanin", [
    w(555, 1728, "pozwany w manifestacji Kazimierza Banka", "Manifestacja"),
])
merge_or_add("Bartosz", "Medal", "Medal", "Kraśnik", "mieszczanin", [
    w(555, 1728, "strona w komplanacji o 60 zł z Pawłem Rymarczykiem", "Komplanacja"),
])
merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(555, 1728, "strona zobowiązana do spłaty 40 zł z 60 zł długu", "Komplanacja"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz", "Kraśnik", "prezydent / burmistrz", [
    w(555, 1728, "prezydent, w którego domu zawarto komplanację 15 VI 1728", "Komplanacja"),
    w(557, 1728, "burmistrz na wizji gruntowej na Błoniu", "Wizja"),
    w(558, 1728, "prezydent protestujący przeciw starszym cechu szewskiego", "Protestacja"),
    w(559, 1728, "strona w dokończeniu protestacji", "Protestacja"),
    w(561, 1728, "ustępujący prezydent (23 VIII 1728)", "Elekcja"),
])
merge_or_add("Marcin", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin (zmarły)", [
    w(555, 1728, "zmarły, po którym pozostał dług 60 zł", "Komplanacja"),
])
merge_or_add("Janowa", "Jardzykowa", "Jardzyk", "Kraśnik", "mieszczka", [
    w(555, 1728, "obducentka pobita przez Rymarczykową i syna", "Obdukcja"),
])
merge_or_add("(N)", "Rymarczykowa", "Rymarczyk", "Kraśnik", "mieszczka", [
    w(555, 1728, "oskarżona o pobicie Janowej Jardzykowej", "Obdukcja"),
])
merge_or_add("Maryanka", "Moszkowiczowa", "Moszkowicz", "Kraśnik", "wdowa żydowska", [
    w(556, 1728, "protestująca z synem przeciw Pinkwasowi Dawidowiczowi", "Protestacja"),
])
merge_or_add("Abram", "Moszek", "Abram Moszek", "Kraśnik", "mieszkaniec żydowski", [
    w(556, 1728, "współprotestujący z matką przeciw Pinkwasowi Dawidowiczowi", "Protestacja"),
])
merge_or_add("Pinkwas", "Dawidowicz", "Pinkwas Dawidowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(556, 1728, "pozwany o wbudowanie się w drogę publiczną", "Protestacja"),
])
merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "przedmieszczanin", [
    w(556, 1728, "inicjator inkwizycji w sprawie kłótni u Jakuba", "Inkwizycja"),
    w(559, 1728, "obducent ran na ręce, łopatce i nodze", "Obdukcja"),
    w(563, 1728, "poręczający za Walentego Tokarczyka", "Poręczenie"),
    w(565, 1728, "ojciec małoletniego Bartłomieja ze złamaną nogą", "Obdukcja"),
])
merge_or_add("Sebestyjan", "Bartoszek", "Bartoszek", "Kraśnik", "mieszczanin", [
    w(556, 1728, "świadek pierwszy w inkwizycji Stanisława Relianka", "Inkwizycja"),
])
merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(556, 1728, "uczestnik kłótni w gospodzie o czarownicę", "Inkwizycja"),
    w(559, 1728, "pozwany w protestacji Wojciecha Tokarza o świnie na suchyńskim polu", "Protestacja"),
])
merge_or_add("Krzysztof", "Rogatek", "Rogatek", "Kraśnik", "mieszczanin", [
    w(556, 1728, "uczestnik kłótni w gospodzie u Jakuba", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Koza", "Koza", "Kraśnik", "mieszczanin", [
    w(557, 1728, "współaktor w sprawie spadku po Marcinie Celeju", "Dekret"),
])
merge_or_add("Zofia", "Celejowa", "Celej", "Kraśnik", "wdowa", [
    w(557, 1728, "aktorka o spadek po Marcinie Celeju", "Dekret"),
])
merge_or_add("Maryanna", "Celejówna", "Celej", "Kraśnik", "córka Zofii Celejowej", [
    w(557, 1728, "współaktorka o spadek po Marcinie Celeju", "Dekret"),
])
merge_or_add("Jan", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(557, 1728, "pozwany w sprawie spadku po Marcinie Celeju", "Dekret"),
])
merge_or_add("Wojciech", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(557, 1728, "pozwany w sprawie spadku po Marcinie Celeju", "Dekret"),
])
merge_or_add("Marcin", "Celej", "Celej", "Kraśnik", "mieszczanin (zmarły)", [
    w(557, 1728, "zmarły, po którym toczył się spór spadkowy", "Dekret"),
])
merge_or_add("Wojciech", "Kawka", "Kawka", "Kraśnik", "mieszczanin", [
    w(557, 1728, "skarżący na wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "wójt kraśnicki", [
    w(557, 1728, "wójt obecny na wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "ławnik", [
    w(557, 1728, "ławnik obecny na wizji gruntowej na Błoniu", "Wizja"),
    w(567, 1728, "ławnik, donator domu za Bramą Lubelską dla zięcia i córki", "Donacja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Zdziebłowski, Zdybiowski", "Kraśnik", "ławnik", [
    w(557, 1728, "ławnik obecny na wizji gruntowej na Błoniu", "Wizja"),
    w(565, 1728, "ławnik przysięgły na wizji szkody w tatarce", "Wizja"),
    w(567, 1728, "ławnik przy intromisji domu za Bramą Lubelską", "Intromisja"),
])
merge_or_add("Jakub", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(557, 1728, "mieszczanin obecny na wizji gruntowej na Błoniu", "Wizja"),
    w(568, 1728, "pozwany w inkwizycji Stanisława Brzesia o pobicie świń", "Inkwizycja"),
    w(569, 1728, "pozwany w inkwizycji Brzesia (dublet fol. 279r)", "Inkwizycja (Dublet)"),
])
merge_or_add("Stanisław", "Rzatkowski", "Rzatkowski", "Kraśnik", "mieszczanin", [
    w(557, 1728, "mieszczanin obecny na wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Andrzej", "Pasionek", "Pasionek", "Kraśnik", "mieszczanin", [
    w(557, 1728, "mieszczanin obecny na wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Tomasz", "Młynarczyk", "Młynarczyk", "Kraśnik", "mieszczanin", [
    w(557, 1728, "mieszczanin obecny na wizji gruntowej na Błoniu", "Wizja"),
])
merge_or_add("Tomasz", "Gołąb", "Gołąb", "Kraśnik", "mieszczanin", [
    w(557, 1728, "mieszczanin obecny na wizji gruntowej na Błoniu", "Wizja"),
    w(570, 1728, "aktor w dylacji przeciw Łukaszowi Rzepielikowi", "Dylacja"),
    w(571, 1728, "pozwany w inkwizycji Łukasza Wójcika na gospodzie", "Inkwizycja"),
])
merge_or_add("Eliasz", "Bratuła", "Bratuła?", "Kraśnik", "mieszkaniec żydowski", [
    w(557, 1728, "obducent ran po pobiciu", "Obdukcja"),
])
merge_or_add("Kazimierz", "Sokorski", "Sokorski?", "Kraśnik", "kupiec", [
    w(558, 1728, "strona oczyszczona z zarzutu złodziejstwa w komplanacji", "Komplanacja"),
])
merge_or_add("Antoni", "Chudy", "Chudy", "Kraśnik", "kupiec", [
    w(558, 1728, "przepraszający Kazimierza Sokorskiego, wadium 14 grzywien", "Komplanacja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "deputowany / pisarz", [
    w(558, 1728, "aktor w dylacji o zadanie niepoczciwości", "Dylacja"),
    w(567, 1728, "deputowany przy intromisji domu za Bramą Lubelską", "Intromisja"),
    w(568, 1728, "deputowany przy donacji Grymuzów", "Donacja"),
    w(569, 1728, "deputowany przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
    w(573, 1731, "pisarz przy intromisji Maryanny Potorskiej", "Intromisja"),
])
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz", "Kraśnik", "brat cechu szewskiego", [
    w(558, 1728, "pozwany w protestacji prezydenta Adama Potokowicza", "Protestacja"),
    w(567, 1728, "obdarowany domem za Bramą Lubelską przez teściów Grymuzów", "Donacja"),
    w(568, 1728, "obdarowany w dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "obdarowany (dublet fol. 279r)", "Donacja (Dublet)"),
    w(570, 1728, "protestujący przeciw Janowi Potokowiczowi o pobicie", "Protestacja"),
])
merge_or_add("Szymon", "Dudek", "Dudek", "Kraśnik", "mieszczanin / szewc", [
    w(558, 1728, "pozwany w protestacji prezydenta Adama Potokowicza", "Protestacja"),
])
merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "radny / cechmistrz / szafarz", [
    w(558, 1728, "cechmistrz wspomniany w protestacji ojca Adama Potokowicza", "Protestacja"),
    w(561, 1728, "radny wybrany na szafarza pogłównego na wrzesień 1728", "Elekcja"),
    w(562, 1728, "protestujący przeciw Maryanowi Cegłowskiemu", "Protestacja"),
    w(564, 1728, "cechmistrz kowalski pozwany w protestacji Franciszka Wróblewskiego", "Protestacja"),
    w(568, 1728, "obecny przy dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "obecny przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
    w(570, 1728, "cechmistrz pozwany w protestacji Kazimierza Stachowicza", "Protestacja"),
])
merge_or_add("Maryasz", "Barcewicz", "Barcewicz?", "Kraśnik", "szewc", [
    w(558, 1728, "szewc wymieniony w protestacji Adama Potokowicza", "Protestacja"),
])
merge_or_add("Jakub", "Żyłka", "Żyłka?", "Kraśnik", "mieszczanin", [
    w(559, 1728, "aktor w dylacji przeciw Andrzejowi Łożczynie", "Dylacja"),
])
merge_or_add("Andrzej", "Łożczyna", "Łożczyna?", "Kraśnik", "młynarz grzebienny", [
    w(559, 1728, "pozwany przez Jakuba Żyłkę", "Dylacja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "ławnik", [
    w(559, 1728, "ławnik protestujący przeciw Adamowi Tokarczykowi", "Protestacja"),
    w(573, 1731, "ławnik przy intromisji Maryanny Potorskiej", "Intromisja"),
])
merge_or_add("Zofia", "Szymonowa", "Szymonowa", "Kraśnik", "mieszczka", [
    w(559, 1728, "obducentka ran przeciw Stanisławowi Pyzkowi", "Obdukcja"),
    w(560, 1728, "dokończenie obdukcji ran", "Obdukcja"),
])
merge_or_add("Stanisław", "Pyzek", "Pyzek", "Kraśnik", "mieszczanin", [
    w(559, 1728, "pozwany w obdukcji Zofii Szymonowej", "Obdukcja"),
    w(568, 1728, "strona w komplanacji z Augustynem Piotrowczykiem o prosiaka", "Komplanacja"),
    w(569, 1728, "strona w komplanacji (dublet fol. 279r)", "Komplanacja (Dublet)"),
])
merge_or_add("Fait", "Joskowicz", "Fait Joskowicz", "Kraśnik", "krawiec i obywatel kraśnicki", [
    w(560, 1728, "manifestujący przeciw własnemu synowi Złotnikowi o pobicie", "Manifestacja"),
])
merge_or_add("Złotnik", "Faitowicz", "Złotnik Faitowicz?", "Kraśnik", "syn Faita Joskowicza", [
    w(560, 1728, "pozwany przez ojca o pobicie i list libertacyjny z Lublina", "Manifestacja"),
])
merge_or_add("Matyjasz", "Mariańczyk", "Mariańczyk", "Kraśnik", "mieszczanin", [
    w(560, 1728, "aktor przeciw Matyjaszowi Kruczkowi", "Dekret"),
    w(561, 1728, "aktor o korzec żyta i 3 zł 25 gr", "Dekret"),
])
merge_or_add("Stanisław", "Bałas", "Bałas?", "Kraśnik", "mieszczanin", [
    w(561, 1728, "pozwany z Matyjaszem Kruczkiem w sprawie o żyto", "Dekret"),
    w(565, 1728, "pozwany przez Leybusia Herszkowicza", "Dekret"),
    w(566, 1728, "skazany na spłatę 50 zł 15 gr za gorzałkę i słód", "Dekret"),
])
merge_or_add("Marcin", "Stachowicz", "Stachowicz", "Kraśnik", "ławnik / szafarz", [
    w(561, 1728, "ławnik wybrany na szafarza pogłównego na wrzesień 1728", "Elekcja"),
])
merge_or_add("Jan", "Mikołajewski", "Mikołajewski?", "Kraśnik / okolice", "ordynowany do koni rotmistrza", [
    w(561, 1728, "odbierający konia od Jmci Pana Rotmistrza", "Relacja"),
])
merge_or_add("(N)", "Romanowski", "Romanowski", "Kraśnik / okolice", "szlachetny", [
    w(562, 1728, "protestujący przeciw Pawłowi Biegajczykowi", "Protestacja"),
])
merge_or_add("Paweł", "Biegajczyk", "Biegajczyk", "Kraśnik", "mieszczanin", [
    w(562, 1728, "pozwany w protestacji Pana Romanowskiego", "Protestacja"),
])
merge_or_add("Paweł", "Żydowski", "Żydowski?", "Kraśnik", "mieszczanin", [
    w(562, 1728, "aktor w dylacji przeciw Stanisławowi młynarzowi podmiejskiemu", "Dylacja"),
])
merge_or_add("Stanisław", "Brześ", "Brześ", "Podlesie", "młynarz podmiejski / podleski", [
    w(562, 1728, "pozwany o pobicie żony aktora", "Dylacja"),
    w(568, 1728, "inicjator inkwizycji przeciw Jakubowi Trojczakowi", "Inkwizycja"),
    w(569, 1728, "inicjator inkwizycji (dublet fol. 279r)", "Inkwizycja (Dublet)"),
])
merge_or_add("Maryan", "Cegłowski", "Cegłowski", "Kraśnik", "mieszczanin", [
    w(562, 1728, "pozwany w protestacji Jana Potokowicza", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(562, 1728, "pozwany w obdukcji Jana Jardzyka", "Obdukcja"),
])
merge_or_add("Kazimierz", "Kaźmierski", "Kaźmierski", "Kraśnik", "mieszczanin", [
    w(562, 1728, "aktor o zaginioną świnię", "Dekret"),
    w(563, 1728, "składający przysięgę z małżonką o zaginioną świnię", "Przysięga"),
    w(564, 1728, "wykonanie przysięgi z żoną Judytą", "Przysięga"),
])
merge_or_add("Grzegorz", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(562, 1728, "pozwany przez Kazimierza Kaźmierskiego o świnię", "Dekret"),
])
merge_or_add("Wawrzyniec", "Pasek", "Pasek", "Kraśnik", "mieszczanin", [
    w(562, 1728, "świadek w sprawie o zaginioną świnię", "Dekret"),
])
merge_or_add("Kazimierz", "Drozd", "Drozd", "Kraśnik", "mieszczanin", [
    w(562, 1728, "świadek w sprawie o zaginioną świnię", "Dekret"),
])
merge_or_add("Kazimierzowa", "Pielaszkiewiczowa", "Pilaszkiewicz", "Kraśnik", "mieszczka", [
    w(563, 1728, "składająca przysięgę w sprawie zaginionej świni", "Przysięga"),
    w(564, 1728, "wykonanie przysięgi o ukradzioną świnię", "Przysięga"),
    w(565, 1728, "skarżąca o szkodę w tatarce (40 snopów)", "Wizja"),
    w(566, 1728, "aktorka w dylacji przeciw Janowi Jardzykowi", "Dylacja"),
])
merge_or_add("Bartłomiej", "Rzadkowski", "Rzadkowski", "Kraśnik", "mieszczanin", [
    w(563, 1728, "skarżący Jana Jardzyka", "Protestacja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "były burmistrz / radny", [
    w(563, 1728, "poręczający za Walentego Tokarczyka i manifestujący przeciw Zdybowi", "Poręczenie / Manifestacja"),
    w(565, 1728, "były burmistrz na wizji szkody w tatarce", "Wizja"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(563, 1728, "wyręczony z więzienia do tygodnia", "Poręczenie"),
])
merge_or_add("Stanisław", "Zdyb", "Zdyb", "Przedmieście Kraśnika", "przedmieszczanin", [
    w(563, 1728, "pozwany w manifestacji Szymona Frankiewicza", "Manifestacja"),
])
merge_or_add("Paweł", "Żurawski", "Żurawski", "Rzeczyca", "świadek ze wsi Rzeczycy", [
    w(563, 1728, "świadek o wtargnięciu Żyda z szablą", "Inkwizycja"),
    w(564, 1728, "dokończenie zeznania o napaści z szablą", "Inkwizycja"),
])
merge_or_add("Abram", "Szmulowicz", "Abramek?", "Kraśnik", "mieszkaniec żydowski", [
    w(564, 1728, "wymieniony w zeznaniu Pawła Żurawskiego", "Inkwizycja"),
])
merge_or_add("Franciszek", "Wróblewski", "Wróblewski?", "Kraśnik", "kotlarz", [
    w(564, 1728, "protestujący przeciw cechmistrzowi Janowi Potokowiczowi", "Protestacja"),
])
merge_or_add("Judyta", "Kaźmierska", "Kaźmierski", "Kraśnik", "mieszczka", [
    w(564, 1728, "składająca przysięgę z mężem o ukradzioną świnię", "Przysięga"),
])
merge_or_add("Bartłomiej", "Relianek", "Relianek", "Przedmieście Kraśnika", "małoletni syn Stanisława", [
    w(565, 1728, "obducent ze złamaną prawą nogą", "Obdukcja"),
])
merge_or_add("Błażej", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(565, 1728, "obecny przy wizji szkody w tatarce", "Wizja"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(565, 1728, "aktor w dylacji przeciw Józefowi Tyrawskiemu", "Dylacja"),
    w(566, 1728, "aktor przeciw Grzegorzowi Rzeczyckiemu o zniewagę żony", "Dekret"),
])
merge_or_add("Józef", "Tyrawski", "Tyrawski", "Kraśnik", "mieszczanin", [
    w(565, 1728, "pozwany przez Stanisława Biegaja", "Dylacja"),
])
merge_or_add("Grzegorz", "Rzeczycki", "Rzeczycki", "Kraśnik", "kowal", [
    w(566, 1728, "pozwany przez Stanisława Biegaja o zniewagę żony", "Dekret"),
])
merge_or_add("Jan", "Rodzic", "Rodzic", "Kraśnik", "wdowiec", [
    w(566, 1728, "sprzedający dom z ogrodem za Bramą Lubelską za 200 zł", "Intromisja"),
])
merge_or_add("Piotr", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(566, 1728, "nabywca domu z ogrodem za Bramą Lubelską za 200 zł", "Intromisja"),
])
merge_or_add("Jadwiga", "Wołokówna", "Wołok", "Kraśnik", "mieszczka", [
    w(566, 1728, "współnabywczyni domu z ogrodem za 200 zł", "Intromisja"),
])
merge_or_add("Matyjasz", "Kozyński", "Kozyński", "Kraśnik", "burmistrz", [
    w(567, 1728, "burmistrz przy intromisji domu za Bramą Lubelską", "Intromisja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń", "Kraśnik", "ławnik", [
    w(567, 1728, "ławnik przy intromisji domu za Bramą Lubelską", "Intromisja"),
    w(568, 1728, "ławnik przy dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "ławnik przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
    w(575, 1731, "pozwany w protestacji cechmistrza Michała Grymuzy", "Protestacja"),
])
merge_or_add("(N)", "Szymon", "Szymon", "Kraśnik", "zięć Pinkwasowy", [
    w(567, 1728, "posiadacz sąsiedniej miedzy za Bramą Lubelską", "Donacja"),
])
merge_or_add("Niewierny", "Pinkwas", "Pinkwas", "Kraśnik", "mieszkaniec żydowski", [
    w(567, 1728, "teść Szymona z miedzy sąsiedniej", "Donacja"),
])
merge_or_add("Bartosz", "Czajka", "Czajka", "Kraśnik", "mieszczanin", [
    w(567, 1728, "posiadacz sąsiedniej miedzy za Bramą Lubelską", "Donacja"),
])
merge_or_add("Ewa", "Grymuzowa", "Grymuza", "Kraśnik", "mieszczka", [
    w(567, 1728, "współdonatorka domu z ogrodem zięciowi i córce", "Donacja"),
])
merge_or_add("Ewa", "Stachowiczowa", "Stachowicz", "Kraśnik", "córka Jana Grymuzy", [
    w(567, 1728, "obdarowana domem za Bramą Lubelską", "Donacja"),
])
merge_or_add("Maryasz", "Rzeczycki", "Rzeczycki", "Kraśnik", "sławetny", [
    w(568, 1728, "obecny przy dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "obecny przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
])
merge_or_add("Andrzej", "Edybik", "Edybik?", "Kraśnik", "ławnik", [
    w(568, 1728, "ławnik przy dokończeniu donacji Grymuzów", "Donacja"),
    w(569, 1728, "ławnik przy donacji Grymuzów (dublet fol. 279r)", "Donacja (Dublet)"),
])
merge_or_add("Jan", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(568, 1728, "zobowiązany do oddawania czynszów i podatków", "Donacja"),
    w(569, 1728, "zobowiązany do czynszów (dublet fol. 279r)", "Donacja (Dublet)"),
])
merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(568, 1728, "świadek w inkwizycji Stanisława Brzesia", "Inkwizycja"),
    w(569, 1728, "świadek w inkwizycji Brzesia (dublet fol. 279r)", "Inkwizycja (Dublet)"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(568, 1728, "strona w komplanacji ze Stanisławem Pyzkiem o prosiaka", "Komplanacja"),
    w(569, 1728, "strona w komplanacji (dublet fol. 279r)", "Komplanacja (Dublet)"),
    w(574, 1731, "aktor przeciw Kazimierzowi Łysakowi o sukcesję po żonie", "Dekret"),
    w(575, 1731, "aktor przeciw Kazimierzowi Łysakowi o 2,5 korca owsa", "Dekret"),
])
merge_or_add("Mikołaj", "Grymek", "Grymek", "Kraśnik", "mieszczanin", [
    w(570, 1728, "skazany zaocznie na instancję Leybusia Eyzykowicza", "Dekret"),
])
merge_or_add("Leybuś", "Ayzykowicz", "Leybuś Ayzykowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(570, 1728, "aktor przeciw Mikołajowi Grymkowi", "Dekret"),
])
merge_or_add("Jakub", "Łysko", "Łysko", "Kraśnik", "mieszczanin", [
    w(570, 1728, "aktor w dylacji przeciw Józefowi Gołębiowi o 2 zł powoźnego", "Dylacja"),
])
merge_or_add("Józef", "Gołąb", "Gołąb", "Kraśnik", "mieszczanin", [
    w(570, 1728, "pozwany przez Jakuba Łyskę", "Dylacja"),
])
merge_or_add("Adam", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin", [
    w(570, 1728, "wspomniany przy sprawie powoźnego", "Dylacja"),
])
merge_or_add("Marcin", "Pełka", "Pełka", "Kraśnik", "mieszczanin", [
    w(570, 1728, "świadek w sprawie Jakuba Łyski i Józefa Gołębia", "Dylacja"),
])
merge_or_add("Łukasz", "Rzepielik", "Rzepielik?", "Kraśnik", "mieszczanin", [
    w(570, 1728, "pozwany przez Tomasza Gołębia o pobicie", "Dylacja"),
])
merge_or_add("Stanisław", "Jedlicki", "Jedlicki?", "Kraśnik", "mieszczanin", [
    w(571, 1728, "świadek pierwszy w inkwizycji Łukasza Wójcika", "Inkwizycja"),
])
merge_or_add("Wojciech", "Celejczyk", "Celejczyk", "Kraśnik", "mieszczanin", [
    w(571, 1728, "świadek drugi w inkwizycji Łukasza Wójcika", "Inkwizycja"),
    w(572, 1728, "dokończenie zeznania w sprawie bójki u Wójcika", "Inkwizycja"),
])
merge_or_add("Paweł", "Tokarski", "Tokarski", "Kraśnik", "mieszczanin", [
    w(572, 1728, "świadek trzeci w inkwizycji Łukasza Wójcika", "Inkwizycja"),
])
merge_or_add("Jędrzej", "Pcion", "Pcion", "Lublin (przedmieście)", "przedmieszczanin lubelski", [
    w(572, 1728, "strona w komplanacji z Ozyjaszem Moszkowiczem (krzyżyk)", "Komplanacja"),
])
merge_or_add("Zofia", "Pcionowa", "Pcion", "Lublin (przedmieście)", "żona Jędrzeja Pciona", [
    w(572, 1728, "współstrona w komplanacji z Ozyjaszem Moszkowiczem (krzyżyk)", "Komplanacja"),
])
merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Zamość / Kraśnik", "doktor zamojski", [
    w(572, 1728, "strona w komplanacji z Jędrzejem i Zofią Pcionami", "Komplanacja"),
])
merge_or_add("Szymon", "Hankiewicz", "Hankiewicz?", "Kraśnik", "cechmistrz krawiecki", [
    w(572, 1728, "cechmistrz krawiecki taksujący spódnicę granatową", "Taksa"),
])
merge_or_add("Wojciech", "Łapkowicz", "Łapkowicz?", "Kraśnik", "mieszczanin", [
    w(572, 1728, "aktor w dylacji przeciw Janowi Chudemu", "Dylacja"),
    w(573, 1731, "wygrany w sprawie o 30 zł za chałupę", "Dekret"),
])
merge_or_add("Jan", "Chudy", "Chudy", "Kraśnik", "mieszczanin", [
    w(572, 1728, "pozwany przez Wojciecha Łapkowicza", "Dylacja"),
    w(573, 1731, "zobowiązany do zapłaty 30 zł za chałupę", "Dekret"),
])
merge_or_add("Maryanna", "Potorska", "Potorska?", "Kraśnik", "mieszczka", [
    w(573, 1731, "aktorka i nabywczyni spalonego placu po Franciszku Potokowiczu", "Dekret / Intromisja"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin", [
    w(573, 1731, "pozwany o spaloną chałupę zastawioną w 40 zł", "Dekret / Intromisja"),
])
merge_or_add("Sebestyjan", "Turczyński", "Turczyński", "Kraśnik", "mieszczanin (zmarły)", [
    w(573, 1731, "zmarły mąż Maryanny Potorskiej", "Dekret"),
])
merge_or_add("Błażej", "Świątkowski", "Świątkowski?", "Kraśnik", "burmistrz", [
    w(573, 1731, "burmistrz przy intromisji Maryanny Potorskiej", "Intromisja"),
])
merge_or_add("Jan", "Morel", "Morel?", "Kraśnik", "ławnik", [
    w(573, 1731, "ławnik przy intromisji Maryanny Potorskiej", "Intromisja"),
])
merge_or_add("Kazimierz", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(574, 1731, "pozwany przez Augustyna Piotrowczyka o sukcesję po żonie", "Dekret"),
    w(575, 1731, "pozwany o 2,5 korca owsa i rachunki pogrzebowe", "Dekret"),
])
merge_or_add("Szymon", "Harabiaszek", "Harabiaszek?", "Kraśnik", "mieszczanin (zmarły)", [
    w(574, 1731, "pierwszy mąż wspomniany w sprawie sukcesyjnej", "Dekret"),
])
merge_or_add("Anna", "Kobasiówna", "Kobaś?", "Kraśnik", "matka wspomniana w sprawie sukcesyjnej", [
    w(574, 1731, "matka w sprawie sukcesyjnej Piotrowczyka i Łysaka", "Dekret"),
])
merge_or_add("Wojciech", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(574, 1731, "brat Augustyna Piotrowczyka otrzymujący 13 zł", "Dekret"),
])
merge_or_add("Leybuś", "Herszkowicz", "Leybuś", "Kraśnik", "mieszkaniec żydowski", [
    w(574, 1731, "wierzyciel wskazany do spłaty 11 zł", "Dekret"),
    w(575, 1731, "wspomniany w dokończeniu dekretu", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza", "Kraśnik", "cechmistrz kowalski", [
    w(575, 1731, "cechmistrz kowalski protestujący przeciw Mikołajowi Okuniowi", "Protestacja"),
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
    if int(rec["nr_skanu"]) < 551:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part23.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part23.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part23.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 23: {total_tokens}/{total_tokens} (100%).")
