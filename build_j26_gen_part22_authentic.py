#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 22 (skany #526-#550) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part22.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part21.json i main_data_j26_part22.json.
"""

import csv
import json
import re

with open("gen_data_j26_part21.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part22.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1727–1728")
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


# #526–#550
merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Zamość / Kraśnik", "obywatel zamojski", [
    w(526, 1727, "manifestujący o 166 zł z dekretu przeciw Tomaszowi Tyrawskiemu", "Manifestacja"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik", "mieszczanin", [
    w(526, 1727, "pozwany w sprawie wywiezienia winiarza i 166 zł", "Manifestacja"),
])
merge_or_add("Abram", "Szmulowicz", "Abram Szmulowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(526, 1727, "manifestujący przeciw Grzegorzowi Pilaszkiewiczowi", "Manifestacja"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz", "Przedmieście Kraśnika", "przedmieszczanin", [
    w(526, 1727, "pozwany w manifestacji Abrama Szmulowicza", "Manifestacja"),
])
merge_or_add("Szymon", "Dudkowski", "Dudkowicz", "Kraśnik", "mieszczanin", [
    w(526, 1727, "nabywca chałupy przy Babie za 95 zł", "Intromisja"),
    w(539, 1728, "pozwany przez Maryankę o dług za drzewka i trunki (25 zł)", "Dekret"),
    w(543, 1728, "pozwany przez Maryannę o 6 zł i 2 zł za miód", "Dekret"),
])
merge_or_add("Zofia", "Laszkowska", "Laszkowska", "Kraśnik", "mieszczka (żona Szymona Dudkowicza)", [
    w(526, 1727, "współnabywczyni chałupy przy Babie za 95 zł", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Lisowski", "Lisowski", "Kraśnik", "mieszczanin / szewc", [
    w(526, 1727, "sprzedający chałupę przy Babie za 95 zł", "Intromisja"),
    w(528, 1727, "protestujący i obducent pobity przez cechmistrzów szewskich", "Protestacja / Obdukcja"),
    w(529, 1727, "strona w sprawie z cechmistrzami szewskimi", "Dekret"),
])
merge_or_add("Teresa", "Lisowska", "Lisowska", "Kraśnik", "mieszczka", [
    w(526, 1727, "współsprzedająca chałupę przy Babie za 95 zł", "Intromisja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "burmistrz / prezydent", [
    w(526, 1727, "deputowany burmistrz przy intromisji chałupy", "Intromisja"),
    w(530, 1727, "obecny przy intromisji ogrodu Berauskiego", "Intromisja"),
    w(535, 1728, "burmistrz przy taksie sukni", "Taksa"),
    w(536, 1728, "odebrał prezydencję 24 I 1728 od Szymona Frankiewicza", "Elekcja"),
    w(540, 1728, "pozwany w protestacji Jakuba Łyski o pobicie żerdzią", "Protestacja"),
    w(545, 1728, "burmistrz wspomniany w zeznaniu Relianka", "Inkwizycja"),
    w(546, 1728, "burmistrz, aktor w sprawie przeciw Augustynowi Piotrowczykowi", "Dekret"),
    w(548, 1728, "burmistrz przy intromisji gruntu Koszykowskiego", "Intromisja"),
])
merge_or_add("Michał", "Żminda", "Żminda", "Kraśnik", "ławnik / cechmistrz szewski", [
    w(526, 1727, "ławnik przy intromisji chałupy", "Intromisja"),
    w(536, 1728, "pozwany przez Maryankę Podolską o dług na jęczmień", "Dekret"),
    w(544, 1728, "cechmistrz szewski pozwany przez Mikołaja Grymka", "Dekret"),
])
merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "ławnik", [
    w(526, 1727, "ławnik przy intromisji chałupy", "Intromisja"),
    w(527, 1727, "ławnik przy intromisji niwki Kraskiej", "Intromisja"),
    w(539, 1728, "pozwany przez Maryankę o dług 11 zł 28 gr", "Dekret"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "pisarz miejski", [
    w(526, 1727, "pisarz przy intromisji chałupy", "Intromisja"),
    w(527, 1727, "pisarz przy przysiędze Maryanki", "Przysięga"),
    w(530, 1727, "pisarz przy intromisji ogrodu Berauskiego", "Intromisja"),
    w(548, 1728, "nabywca gruntu za 14 zł i protestujący przeciw Stachowiczowi", "Intromisja / Protestacja"),
])
merge_or_add("Benedykt", "Świątkowski", "Świątkowski", "Kraśnik", "mieszczanin", [
    w(527, 1727, "nabywca niwki Kraskiej za 90 zł", "Intromisja"),
])
merge_or_add("Maryanna", "Świątkowska", "Świątkowska", "Kraśnik", "mieszczka", [
    w(527, 1727, "współnabywczyni niwki Kraskiej za 90 zł", "Intromisja"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(527, 1727, "sprzedający niwkę Kraską za 90 zł", "Intromisja"),
])
merge_or_add("Agnieszka", "Barankowiczowa", "Barankowicz", "Kraśnik", "mieszczka", [
    w(527, 1727, "współsprzedająca niwkę Kraską za 90 zł", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "prezydent / burmistrz", [
    w(527, 1727, "prezydent przy intromisji niwki Kraskiej", "Intromisja"),
    w(530, 1727, "burmistrz przy intromisji ogrodu Berauskiego", "Intromisja"),
    w(533, 1728, "prezydent, protestujący przeciw Stanisławowi Reliankowi o bójkę", "Protestacja"),
    w(534, 1728, "strona wspomniana w sprawie długu u Lachmana Słomki", "Dekret"),
    w(535, 1728, "burmistrz przy taksie i autor repliki na Relianka", "Taksa / Replika"),
    w(536, 1728, "obducent ran i ustępujący prezydent (24 I 1728)", "Obdukcja / Elekcja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "burmistrz", [
    w(527, 1727, "burmistrz przy intromisji niwki Kraskiej", "Intromisja"),
    w(530, 1727, "burmistrz przy intromisji ogrodu Berauskiego", "Intromisja"),
    w(535, 1728, "burmistrz przy taksie sukni", "Taksa"),
    w(537, 1728, "burmistrz deputowany, inicjator inkwizycji o trawę", "Inkwizycja"),
])
merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "podcechmistrz szewski / mieszczanin", [
    w(527, 1727, "sąsiad przy intromisji niwki Kraskiej", "Intromisja"),
    w(528, 1727, "podcechmistrz pozwany w protestacji o pobicie", "Protestacja"),
    w(529, 1727, "podcechmistrz szewski w dekrecie i komplanacji", "Dekret / Komplanacja"),
    w(530, 1727, "podcechmistrz w komplanacji cechu szewskiego", "Komplanacja"),
    w(548, 1728, "nabywca gruntu Koszykowskiego nad stokami za 32 zł", "Intromisja"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk", "Kraśnik", "sługa miejski / woźny", [
    w(527, 1727, "sługa miejski obwołujący intromisję", "Intromisja"),
    w(530, 1727, "woźny miejski obwołujący intromisję", "Intromisja"),
])
merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "mieszkanka żydowska / szynkarka", [
    w(527, 1727, "składająca przysięgę o 8 zł przeciw Maryaszowi Strudze", "Przysięga"),
    w(537, 1728, "wierzycielka Jana Rodzonka (14 zł) oraz strona w sprawie o trawę", "Inkwizycja / Ugoda"),
    w(539, 1728, "aktorka o długi przeciw Szymonowi Dudkowskiemu i Janowi Grymuzie", "Dekret"),
    w(542, 1728, "szynkarka, w której gospodzie doszło do bójki po pogrzebie", "Inkwizycja"),
    w(543, 1728, "aktorka o dług 6 zł i 2 zł przeciw Szymonowi Dudkowskiemu", "Dekret"),
])
merge_or_add("Franciszek", "Poniatowski", "Poniatowski", "Kraśnik", "administrator krakowski", [
    w(527, 1727, "administrator krakowski, autor wcześniejszego dekretu", "Dekret"),
])
merge_or_add("Maryasz", "Struga", "Struga", "Kraśnik", "mieszczanin", [
    w(527, 1727, "pozwany w sprawie przysięgi o 8 zł", "Przysięga"),
])
merge_or_add("Wojciech", "Sokół", "Sokół", "Kraśnik", "ławnik", [
    w(527, 1727, "ławnik obecny przy przysiędze", "Przysięga"),
])
merge_or_add("Andrzej", "Edybik", "Edybik?", "Kraśnik", "ławnik", [
    w(527, 1727, "ławnik obecny przy przysiędze", "Przysięga"),
])
merge_or_add("Jan", "Bogura", "Bogura", "Kraśnik", "mieszczanin / szewc", [
    w(528, 1727, "protestujący przeciw cechmistrzom szewskim", "Protestacja"),
])
merge_or_add("Piotr", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin / brat cechu szewskiego", [
    w(528, 1727, "protestujący i obducent ran", "Protestacja / Obdukcja"),
    w(529, 1727, "brat cechu szewskiego w dekrecie i komplanacji", "Dekret / Komplanacja"),
    w(541, 1728, "uczestnik bójki wymieniony w inkwizycji", "Inkwizycja"),
    w(542, 1728, "wymieniony w zeznaniu Andrzeja Rzepki", "Inkwizycja"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin / brat cechu szewskiego", [
    w(528, 1727, "protestujący i obducent ran", "Protestacja / Obdukcja"),
    w(529, 1727, "brat cechu szewskiego w dekrecie i komplanacji", "Dekret / Komplanacja"),
    w(530, 1727, "strona objęta wadium 20 grzywien w komplanacji", "Komplanacja"),
])
merge_or_add("Michał", "Posoniak", "Posoniak", "Kraśnik", "mieszczanin / brat cechu szewskiego", [
    w(528, 1727, "protestujący, wytargany za włosy przez Jana Potokowicza", "Protestacja"),
    w(529, 1727, "brat cechu szewskiego w dekrecie i komplanacji", "Dekret / Komplanacja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń", "Kraśnik", "ławnik / starszy cechmistrz szewski", [
    w(528, 1727, "cechmistrz pozwany w protestacji o pobicie", "Protestacja"),
    w(529, 1727, "ławnik i starszy cechmistrz szewski w dekrecie i komplanacji", "Dekret / Komplanacja"),
    w(530, 1727, "cechmistrz w komplanacji cechu szewskiego", "Komplanacja"),
    w(541, 1728, "cechmistrz szewski, inicjator inkwizycji o bójkę", "Inkwizycja"),
    w(542, 1728, "wymieniony w zeznaniu o bójce", "Inkwizycja"),
    w(543, 1728, "aktor w sprawie z Mikołajem Skangą", "Dylacja"),
    w(544, 1728, "aktor w sprawie z Mikołajem Skangą", "Dylacja"),
])
merge_or_add("Grzegorz", "Rycz", "Rycz?", "Kraśnik", "mieszczanin", [
    w(529, 1727, "protestujący przeciw Szymonowi Życowi i Stanisławowi Mosanowi", "Protestacja"),
])
merge_or_add("Szymon", "Życ", "Życ", "Kraśnik", "mieszkaniec", [
    w(529, 1727, "pozwany w protestacji Grzegorza Rycza", "Protestacja"),
])
merge_or_add("Stanisław", "Mosan", "Mosan?", "Kraśnik", "mieszkaniec", [
    w(529, 1727, "pozwany w protestacji Grzegorza Rycza", "Protestacja"),
])
merge_or_add("Marek", "Wargat", "Wargat", "Kraśnik", "mieszkaniec żydowski", [
    w(530, 1727, "protestujący przeciw Mendlowi Abramowiczowi o pobicie", "Protestacja"),
])
merge_or_add("Mendel", "Abramowicz", "Mendel Abramowicz", "Kraśnik", "rzeźnik", [
    w(530, 1727, "pozwany w protestacji Marka Wargata o pobicie i wybicie okna", "Protestacja"),
])
merge_or_add("Niewierny", "Pinkwas", "Pinkwas", "Kraśnik", "rzeźnik", [
    w(530, 1727, "świadek zajścia przed jego domem", "Protestacja"),
])
merge_or_add("Kazimierz", "Kowalski", "Kowalski", "Kraśnik", "mieszczanin", [
    w(530, 1727, "ojciec świadka w protestacji Marka Wargata", "Protestacja"),
])
merge_or_add("Bartosz", "Mendal", "Mendal", "Kraśnik", "mieszczanin", [
    w(530, 1727, "sąsiad ogrodu Berauskiego", "Intromisja"),
])
merge_or_add("Jędrzej", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin", [
    w(530, 1727, "sąsiad ogrodu Berauskiego", "Intromisja"),
])
merge_or_add("Andrzej", "Pełka", "Pełka", "Kraśnik / Podlesie", "młynarz podleski", [
    w(530, 1727, "nabywca ogrodu Berauskiego za 40 zł", "Intromisja"),
    w(531, 1727, "pozwany przez Maryasza Tokarczyka o wieprza i marchew", "Dekret"),
])
merge_or_add("Łucja", "Pełkowa", "Pełka", "Kraśnik", "mieszczka", [
    w(530, 1727, "współnabywczyni ogrodu Berauskiego za 40 zł", "Intromisja"),
])
merge_or_add("Jakub", "Witkowski", "Witkowski", "Kraśnik", "mieszczanin", [
    w(530, 1727, "sprzedający ogród Berauski za 40 zł", "Intromisja"),
])
merge_or_add("Katarzyna", "Witkowska", "Witkowski", "Kraśnik", "mieszczka", [
    w(530, 1727, "współsprzedająca ogród Berauski za 40 zł", "Intromisja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "ławnik", [
    w(530, 1727, "ławnik przy intromisji ogrodu Berauskiego", "Intromisja"),
])
merge_or_add("Jakub", "Łysko", "Łysko", "Kraśnik", "ławnik", [
    w(530, 1727, "ławnik przy intromisji ogrodu Berauskiego", "Intromisja"),
    w(533, 1728, "wymieniony jako karczmarz w bójce Frankiewicza z Reliankiem", "Protestacja"),
    w(535, 1728, "wspomniany w replice Szymona Frankiewicza", "Replika"),
    w(536, 1728, "wymieniony na Bandziaskach", "Dekret"),
    w(537, 1728, "pozwany w manifestacji Stanisława Relianka", "Manifestacja"),
    w(538, 1728, "pozwany w dekrecie przez Stanisława Relianka", "Dekret"),
    w(539, 1728, "skazany na 12 grzywien, 4 zł dla Bractwa Różańcowego i więzienie", "Dekret"),
    w(540, 1728, "protestujący przeciw Adamowi Wilczyńskiemu", "Protestacja / Manifestacja"),
])
merge_or_add("Maryasz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(531, 1727, "aktor przeciw Andrzejowi Pełce o wieprza", "Dekret"),
])
merge_or_add("Jan", "Zdyb", "Zdyb", "Kraśnik", "czapnik", [
    w(531, 1727, "manifestujący przeciw Leybie Herszkowiczowi", "Manifestacja"),
])
merge_or_add("Leyba", "Herszkowicz", "Leyba Herszkowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(531, 1727, "pozwany o niestawienie się na przysięgę", "Manifestacja"),
])
merge_or_add("Wawrzyniec", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(531, 1727, "obducent ran głowy aż do kości", "Obdukcja"),
    w(532, 1727, "poszkodowany w bójce z Grześkiem pocztowym", "Inkwizycja"),
])
merge_or_add("Paweł", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(531, 1727, "świadek pierwszy w sprawie brata Wawrzyńca", "Inkwizycja"),
    w(532, 1727, "świadek opisujący spór o siano i napaść z szablą", "Inkwizycja"),
])
merge_or_add("Grześko", "(pocztowy)", "Grześko", "Kraśnik", "pocztowy Jmci Pana Rotmistrza", [
    w(532, 1727, "sprawca pobicia żerdzią i szablą", "Inkwizycja"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(532, 1727, "świadek drugi w sprawie pobicia Rymarczyka", "Inkwizycja"),
])
merge_or_add("Maryasz", "Rymarczyk", "Rymarczyk", "Kraśnik", "mieszczanin", [
    w(532, 1727, "towarzysz świadka Marcina Zdyba", "Inkwizycja"),
])
merge_or_add("Stanisław", "Lachowski", "Lachowski", "Kraśnik", "szlachetny", [
    w(532, 1727, "wspomniany w zeznaniu świadka", "Inkwizycja"),
])
merge_or_add("Piotr", "Witkowski", "Witkowski", "Kraśnik", "szlachetny", [
    w(532, 1727, "rozmawiający przy płocie z pocztowym", "Inkwizycja"),
])
merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(533, 1728, "reprotestujący przeciw Szymonowi Frankiewiczowi", "Protestacja / Reprotestacja"),
    w(535, 1728, "strona w replice Szymona Frankiewicza", "Replika"),
    w(536, 1728, "obducent ran w sprawie z Frankiewiczem", "Obdukcja"),
    w(537, 1728, "manifestujący przeciw Jakubowi Łysce", "Manifestacja"),
    w(538, 1728, "aktor oczyszczony przysięgą przeciw Jakubowi Łysce", "Dekret"),
    w(539, 1728, "wygrany w dekrecie z Jakubem Łyską", "Dekret"),
    w(540, 1728, "manifestujący o gotowość do przysięgi", "Manifestacja"),
    w(545, 1728, "świadek w inkwizycji Piotrowczyka", "Inkwizycja"),
    w(549, 1728, "pozwany przez Mariana Rzeczyckiego o konia z kulbaką", "Dekret"),
    w(550, 1728, "zobowiązany z żoną do przysięgi w sprawie konia", "Dekret / Przysięga"),
])
merge_or_add("Piotr", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(533, 1728, "brat wspomniany w reprotestacji", "Reprotestacja"),
])
merge_or_add("Lachman", "Słomka", "Lachman Słomka", "Kraśnik", "mieszkaniec żydowski", [
    w(534, 1728, "aktor o dług 34 zł 15 gr", "Dekret"),
])
merge_or_add("Franciszek", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin", [
    w(534, 1728, "wspomniany w sprawie długu u Lachmana Słomki", "Dekret"),
])
merge_or_add("Jan", "Iwaśnicki", "Iwaśnicki", "Kraśnik", "podstarości kraśnicki", [
    w(534, 1728, "aktor przeciw Jakubowi Trojczakowi o pasiekę w lesie", "Dekret"),
])
merge_or_add("Jakub", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin", [
    w(534, 1728, "pozwany o wywiezienie pasieki z lasu grabowego", "Dekret"),
])
merge_or_add("Kazimierz", "Frankiewicz", "Frankiewicz", "Kraśnik", "młodzian", [
    w(535, 1728, "protestujący przeciw Marcinowej Cwiekowej", "Protestacja"),
])
merge_or_add("Wojciech", "Frankiewicz", "Frankiewicz", "Kraśnik", "młodzian", [
    w(535, 1728, "protestujący przeciw Marcinowej Cwiekowej", "Protestacja"),
])
merge_or_add("Marcinowa", "Cwieka", "Cwiekowa", "Kraśnik", "mieszczka", [
    w(535, 1728, "pozwana przez braci Frankiewiczów", "Protestacja"),
])
merge_or_add("Andrzej", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin (zmarły)", [
    w(535, 1728, "właściciel taksowanej sukni niebieskiej", "Taksa"),
])
merge_or_add("Jędrzej", "Zmigra", "Zmigra", "Kraśnik", "mieszczanin (matka Andrzeja Jankowicza: Andrzejowa Zmigra)", [
    w(535, 1728, "matka zastawiająca suknię za 20 zł", "Taksa"),
])
merge_or_add("Jacek", "Sekulakowski", "Sekulakowski?", "Kraśnik", "mieszkaniec", [
    w(535, 1728, "przyjmujący w zastaw suknię niebieską za 20 zł", "Taksa"),
])
merge_or_add("Maryanka", "Podolska", "Podolska", "Kraśnik", "mieszkanka żydowska", [
    w(536, 1728, "aktorka przeciw Michałowi Żmindzie o dług na jęczmień", "Dekret"),
])
merge_or_add("Jadwiga", "Kozłowska", "Kozłowska", "Kraśnik", "służąca", [
    w(537, 1728, "świadek zeznający o żęciu trawy w ogrodzie", "Inkwizycja"),
])
merge_or_add("Małgorzata", "(służąca)", "Małgorzata", "Kraśnik", "służąca", [
    w(537, 1728, "wspomniana w zeznaniu Jadwigi Kozłowskiej", "Inkwizycja"),
])
merge_or_add("Jan", "Rodzonek", "Rodzonek", "Kraśnik", "mieszczanin", [
    w(537, 1728, "dłużnik Maryanki na 14 zł oraz aktor przeciw Wojciechowi Jardzykowi", "Ugoda / Dylacja"),
])
merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(537, 1728, "pozwany przez Jana Rodzonka", "Dylacja"),
    w(539, 1728, "aktor w sprawie z Jakubem Rodzonkiem (wadium 20 grzywien)", "Dekret"),
])
merge_or_add("Maryanka", "Szymonowa", "Szymonowa", "Kraśnik", "mieszkanka żydowska", [
    w(537, 1728, "aktorka przeciw Łukaszowi Wójcikowi o 4 zł 15 gr", "Dylacja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin", [
    w(537, 1728, "pozwany przez Maryankę Szymonową", "Dylacja"),
])
merge_or_add("Juda", "Lejmanowicz", "Juda Lejmanowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(538, 1728, "aktor przeciw Kazimierzowi Tokarczykowi o 2 zł 15 gr", "Dekret"),
])
merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(538, 1728, "pozwany przez Judę Lejmanowicza", "Dekret"),
])
merge_or_add("Jakub", "Rodzonek", "Rodzonek", "Kraśnik", "mieszczanin", [
    w(539, 1728, "pozwany przez Wojciecha Jardzyka (wadium 20 grzywien)", "Dekret"),
])
merge_or_add("Marcinowa", "Kępa", "Kępina", "Kraśnik", "mieszczka", [
    w(540, 1728, "protestująca o pojmanie złodzieja z czapką", "Protestacja"),
])
merge_or_add("Janowa", "Barankowiczowa", "Barankowicz", "Kraśnik", "mieszczka", [
    w(540, 1728, "obducentka ran głowy, rąk i pleców", "Obdukcja"),
    w(541, 1728, "poszkodowana przy bramie w sporze o 20 zł", "Obdukcja"),
])
merge_or_add("Jan", "Jaconiak", "Jaconiak", "Suchynia", "pracowity ze wsi Suchyni", [
    w(541, 1728, "świadek pierwszy w inkwizycji o bójkę", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Rokita", "Rokita", "Kraśnik", "mieszczanin / szewc", [
    w(541, 1728, "uczestnik bójki uderzający Mikołaja Grymka", "Inkwizycja"),
    w(542, 1728, "uderzony w pięść przez Wojciecha Michockiego", "Inkwizycja"),
])
merge_or_add("Mikołaj", "Grymek", "Grymek", "Kraśnik", "mieszczanin / szewc", [
    w(541, 1728, "uczestnik bójki, któremu zginęła czapka", "Inkwizycja"),
    w(542, 1728, "inicjator inkwizycji w sprawie bójki u Maryanki", "Inkwizycja"),
    w(543, 1728, "strona w inkwizycji oraz z Mikołajem Skangą", "Inkwizycja / Dylacja"),
    w(544, 1728, "aktor w dekrecie przeciw cechmistrzom szewskim", "Dylacja / Dekret"),
])
merge_or_add("Szymon", "Dudek", "Dudek", "Kraśnik", "mieszczanin", [
    w(541, 1728, "wytargany za czuprynę w bójce", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz", "Kraśnik", "starszy brat cechu szewskiego", [
    w(541, 1728, "uczestnik bójki", "Inkwizycja"),
    w(542, 1728, "trzymający Grymka za czuprynę", "Inkwizycja"),
    w(544, 1728, "starszy brat szewski pozwany przez Grymka", "Dekret"),
])
merge_or_add("Mikołajowa", "Okuniowa", "Okuń", "Kraśnik", "mieszczka", [
    w(541, 1728, "żona Mikołaja Okunia poszkodowana w bójce", "Inkwizycja"),
    w(546, 1728, "donatorka ogrodu Cwiklińskiego na Podlesiu córce i zięciowi", "Donacja"),
])
merge_or_add("Jan", "Gołos", "Gołos", "Kraśnik", "pracowity", [
    w(542, 1728, "świadek pierwszy w inkwizycji Grymka", "Inkwizycja"),
])
merge_or_add("Andrzej", "Rzepka", "Rzepka", "Kraśnik", "mieszczanin", [
    w(542, 1728, "świadek drugi w inkwizycji Grymka", "Inkwizycja"),
])
merge_or_add("Wojciech", "Michocki", "Michocki", "Kraśnik", "mieszczanin", [
    w(542, 1728, "uderzający Kazimierza Rokitę podczas bójki", "Inkwizycja"),
    w(543, 1728, "wspomniany w zeznaniu Wawrzyńca Bartnika", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Bartnik", "Bartnik", "Kraśnik", "mieszczanin", [
    w(542, 1728, "świadek trzeci w inkwizycji Grymka", "Inkwizycja"),
    w(543, 1728, "dokończenie zeznania o bójce u Maryanki", "Inkwizycja"),
])
merge_or_add("Jan", "Chrusielik", "Chrusielik", "Kraśnik", "mieszczanin", [
    w(543, 1728, "świadek czwarty w inkwizycji Grymka", "Inkwizycja"),
])
merge_or_add("Leybuś", "Ayzykowicz", "Leybuś Ayzykowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(543, 1728, "inicjator inkwizycji przeciw Andrzejowi Pasionkowi", "Inkwizycja"),
    w(544, 1728, "pozwany w manifestacji Andrzeja Pasionka", "Manifestacja"),
])
merge_or_add("Wawrzyniec", "Pasiok", "Pasiok", "Kraśnik", "mieszczanin", [
    w(543, 1728, "świadek w sprawie Andrzeja Pasionka z sianem", "Inkwizycja"),
])
merge_or_add("Andrzej", "Pasionek", "Pasionek", "Kraśnik", "mieszczanin", [
    w(543, 1728, "obwiniony o wyniesienie siana w worku", "Inkwizycja"),
    w(544, 1728, "manifestujący przeciw Leybusiowi Ayzykowiczowi", "Manifestacja"),
])
merge_or_add("Mikołaj", "Skanga", "Skanga", "Kraśnik", "cechmistrz", [
    w(543, 1728, "pozwany przez Okunia i Grymka", "Dylacja"),
    w(544, 1728, "cechmistrz w dylacji z Okuniem i Grymkiem", "Dylacja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "starszy brat cechu szewskiego", [
    w(544, 1728, "starszy brat szewski pozwany przez Grymka", "Dekret"),
])
merge_or_add("Niewierny", "Mendel", "Mendel", "Kraśnik", "mieszkaniec żydowski", [
    w(545, 1728, "właściciel taksowanego sukna niebieskiego (9 zł 10 gr)", "Taksa"),
])
merge_or_add("Zysk", "Jarosławski", "Zysk Jarosławski?", "Kraśnik", "mieszkaniec żydowski", [
    w(545, 1728, "współokreślenie dłużnika przy taksie sukna", "Taksa"),
])
merge_or_add("Wdowa", "Gabryelowa", "Gabryel", "Kraśnik", "mieszczka", [
    w(545, 1728, "protestująca i obducentka pobita przez Jana Kotlarza", "Protestacja"),
])
merge_or_add("Jan", "Kotlarz", "Kotlarz", "Kraśnik", "lokator / rzemieślnik", [
    w(545, 1728, "pozwany o pobicie wdowy Gabryelowej", "Protestacja"),
])
merge_or_add("Stanisław", "Rzatkowski", "Rzatkowski", "Kraśnik", "mieszczanin", [
    w(545, 1728, "aktor przeciw Pawłowi Drogaczowi o 3 zł", "Dekret"),
])
merge_or_add("Paweł", "Drogacz", "Drogacz", "Kraśnik", "mieszczanin", [
    w(545, 1728, "pozwany o 3 zł na mięso weselne", "Dekret"),
])
merge_or_add("Moszek", "Gorayski", "Moszek Gorayski", "Kraśnik", "rzeźnik żydowski", [
    w(545, 1728, "dostawca mięsa na wesele za 3 zł", "Dekret"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(545, 1728, "inicjator inkwizycji", "Inkwizycja"),
    w(546, 1728, "skazany na 6 grzywien i 3 dni więzienia za zniewagę Adama Wilczyńskiego", "Dekret"),
    w(547, 1728, "aktor przeciw Janowi Jardzykowi o bójkę u Rochli", "Inkwizycja / Dekret"),
])
merge_or_add("Bartłomiej", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(546, 1728, "świadek drugi w sprawie Adama Wilczyńskiego", "Dekret"),
])
merge_or_add("Szymon", "Kępa", "Kępa", "Podlesie", "posiadacz ogrodu sąsiedniego", [
    w(546, 1728, "posiadacz sąsiedniej miedzy na Podlesiu", "Donacja"),
])
merge_or_add("Józef", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik / Podlesie", "zięć Mikołajowej Okoniowej", [
    w(546, 1728, "obdarowany ogrodem Cwiklińskim na Podlesiu", "Donacja"),
])
merge_or_add("Maryanna", "Pilaszkiewiczowa", "Pilaszkiewicz", "Kraśnik / Podlesie", "córka Mikołajowej Okoniowej", [
    w(546, 1728, "obdarowana ogrodem Cwiklińskim na Podlesiu", "Donacja"),
])
merge_or_add("Jan", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(547, 1728, "skazany na 3 zł i tydzień więzienia za bójkę z Piotrowczykiem", "Dekret"),
])
merge_or_add("Niewierna", "Rochla", "Rochla", "Kraśnik", "szynkarka żydowska", [
    w(547, 1728, "szynkarka sprzedająca wódkę i miód", "Inkwizycja"),
])
merge_or_add("Leyba", "Zerekowicz", "Leyba Zerekowicz", "Kraśnik", "czapnik", [
    w(547, 1728, "inicjator inkwizycji o napaść przy okiennicy", "Inkwizycja"),
])
merge_or_add("Marcin", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(547, 1728, "świadek w inkwizycji Leyby Zerekowicza", "Inkwizycja"),
])
merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(548, 1728, "sprzedający grunt za 14 zł oraz nad stokami za 32 zł", "Intromisja"),
])
merge_or_add("Maryanna", "Wołokówna", "Wołok", "Kraśnik", "mieszczka", [
    w(548, 1728, "współsprzedająca grunty za 14 zł i 32 zł", "Intromisja"),
])
merge_or_add("Helena", "Tyrawska", "Tyrawski", "Kraśnik", "mieszczka (żona Andrzeja Sadowskiego)", [
    w(548, 1728, "współnabywczyni gruntu za 14 zł", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "ławnik", [
    w(548, 1728, "ławnik deputowany do intromisji za 14 zł", "Intromisja"),
])
merge_or_add("Jan", "Chrzanowski", "Chrzanowski", "Kraśnik", "pisarz przysięgły kraśnicki", [
    w(548, 1728, "pisarz przysięgły przy obu intromisjach", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(548, 1728, "pozwany w protestacji Andrzeja Sadowskiego", "Protestacja"),
])
merge_or_add("Jadwiga", "Gizynczanka", "Giza?", "Kraśnik", "mieszczka (żona Jana Potokowicza)", [
    w(548, 1728, "współnabywczyni gruntu nad stokami za 32 zł", "Intromisja"),
])
merge_or_add("Matyjasz", "Kozyński", "Kozyński", "Kraśnik", "burmistrz", [
    w(548, 1728, "burmistrz przy intromisji gruntu nad stokami", "Intromisja"),
])
merge_or_add("Matyjasz", "Magnowski", "Magnowski", "Kraśnik", "mieszczanin", [
    w(548, 1728, "aktor w sprawie o pobicie przeciw Latosiewiczom", "Dylacja"),
])
merge_or_add("Józef", "Latosiewicz", "Latosiewicz", "Kraśnik", "mieszczanin", [
    w(548, 1728, "współaktor z Matyjaszem Magnowskim", "Dylacja"),
])
merge_or_add("Paweł", "Latosiewicz", "Latosiewicz", "Kraśnik", "mieszczanin", [
    w(548, 1728, "strona pozwana w dylacji o pobicie", "Dylacja"),
])
merge_or_add("Katarzyna", "Pilaszkiewiczowa", "Pilaszkiewicz", "Kraśnik", "wdowa", [
    w(548, 1728, "wdowa w sprawie z Chmowiczem", "Dylacja"),
])
merge_or_add("Marian", "Rzeczycki", "Rzeczycki", "Kraśnik / okolice", "szlachetny", [
    w(549, 1728, "aktor w sprawie o zaginionego konia z kulbaką", "Dekret"),
    w(550, 1728, "odbierający konia przed urzędem", "Dekret"),
])
merge_or_add("Stanisław", "Pyzek", "Pyzek", "Kraśnik", "mieszczanin", [
    w(549, 1728, "pozwany ze Stanisławem Reliankiem w sprawie konia", "Dekret"),
    w(550, 1728, "zobowiązany do przysięgi o nieposiadaniu kulbaki", "Dekret / Przysięga"),
])
merge_or_add("Adam", "Korz", "Korz", "Rzeczyca / okolice", "mieszkaniec", [
    w(549, 1728, "zabrany z domu w drodze powrotnej do miasta", "Dekret"),
    w(550, 1728, "świadek doprowadzenia konia do gospody w mieście", "Dekret"),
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
    if int(rec["nr_skanu"]) < 526:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part22.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part22.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part22.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 22: {total_tokens}/{total_tokens} (100%).")
