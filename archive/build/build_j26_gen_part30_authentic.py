#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 30 (skany #726-#750) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part30.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part29.json i main_data_j26_part30.json.
"""

import csv
import json
import re

with open("gen_data_j26_part29.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part30.json", "r", encoding="utf-8") as f:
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


# #726–#750
merge_or_add("Antoni", "Latoszowicz", "Latoszowicz, Antoni Latoszowicz", "Kraśnik", "mieszczanin", [
    w(726, 1734, "aktor w dokończeniu dekretu przeciw Stanisławowi Wilkowi", "Dekret"),
])
merge_or_add("Stanisław", "Wilk", "Wilk, Stanisław Wilk Młynarz", "Kraśnik", "młynarz podmiejski", [
    w(726, 1734, "pozwany zobowiązany do zniesienia kontumacji", "Dekret"),
    w(739, 1735, "uczestnik bójki w winiarni Lejbusia", "Protestacja"),
])
merge_or_add("Abram", "Borwowicz", "Borwowicz, Abram, Abram Żyd", "Kraśnik", "obywatel żydowski", [
    w(726, 1734, "protestujący z żoną przeciw Sebastyanowej Sowinie o pobicie", "Protestacja"),
])
merge_or_add("Sebastyanowa", "Sowina", "Sowina, Sebastyjanowa Sowina", "Kraśnik", "mieszczka", [
    w(726, 1734, "pozwana o uderzenie kwaterką w oko przy sporze o olej", "Protestacja"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb, Marcina Zdybia", "Kraśnik", "mieszczanin", [
    w(726, 1734, "wzmiankowany przy sporze o olej w domu Abrama", "Protestacja"),
])
merge_or_add("Józef", "Latoszowicz", "Latoszowicz, Jozef Latoszowicz", "Kraśnik", "ławnik", [
    w(726, 1734, "protestujący przeciw Kidackiemu i Posoniakowi o najście na ratusz", "Protestacja"),
    w(731, 1735, "ławnik przy wizji skradzionej kapusty Józefa Jazdzyka", "Wizja"),
    w(732, 1735, "ławnik przy wizji prosa Józefa Godowskiego", "Wizja"),
])
merge_or_add("Stanisław", "Kidacki", "Kidacki, Stanisław Kidacki, Stanisławowi Kidackiemu", "Kraśnik", "mieszczanin", [
    w(726, 1734, "pozwany przez Józefa Latoszowicza o najście na ratusz", "Protestacja"),
    w(736, 1735, "oskarżony w zeznaniu Grymuzy o napaść na Koszykowicza", "Inkwizycja"),
    w(737, 1735, "skazany na 1 grzywnę i areszt w sprawie Koszykowicza", "Dekret"),
    w(747, 1735, "manifestujący po ugodzeniu się z Maryaszem Joskowiczem", "Manifestacja"),
])
merge_or_add("Adam", "Posoniak", "Posoniak, Adam Possoniak", "Kraśnik", "mieszczanin", [
    w(726, 1734, "pozwany o najście na ratusz i pogróżki wobec Latoszowicza", "Protestacja"),
])
merge_or_add("Mikołaj", "Grzymek", "Grzymek, Mikołay Grzymek Szafarz, Mikołaiowi Grzymkowi, Mikołay Grzymek", "Kraśnik", "szafarz miejski przysięgły", [
    w(727, 1735, "szafarz pobity kijem przy poszukiwaniu koni na podwody do Opola", "Protestacja"),
    w(739, 1735, "pozwany przez Michała Szkutnika o pobicie", "Protestacja"),
    w(741, 1735, "uczestnik bójki w winiarni w zeznaniu Wojciecha Michonia", "Inkwizycja"),
    w(742, 1735, "uczestnik bójki w winiarni w zeznaniu Maryasza Frugi", "Inkwizycja"),
])
merge_or_add("Toruchowa", "Toruch", "Toruchowa, Toruchowey Wdowy", "Kraśnik", "wdowa", [
    w(727, 1735, "właścicielka chałupy przy szukaniu koni na podwody", "Protestacja"),
    w(730, 1735, "wnioskująca z synem o pomiar placu przy Bramie Lubelskiej", "Rozporządzenie"),
    w(731, 1735, "wzmiankowana przy pomiarze placów przy Bramie Lubelskiej", "Rozporządzenie"),
])
merge_or_add("Dawid", "Toruch", "Toruch, Dawid syn Toruchowey, Dawida Toruchowicza", "Kraśnik", "obywatel / syn Toruchowej", [
    w(727, 1735, "pozwany przez szafarza Mikołaja Grzymka o pobicie kijem", "Protestacja"),
    w(730, 1735, "wnioskujący z matką o pomiar placu przy Bramie Lubelskiej", "Rozporządzenie"),
])
merge_or_add("Zyndel", "Szmulowicz", "Szmulowicz, Zyndel Szmulowicz?, Zygmunt Szmulowicz", "Kraśnik", "obywatel żydowski", [
    w(728, 1735, "sprzedawca placu z murowanymi piwnicami Kisielowi Lewkowiczowi za 470 zł", "Intromisja"),
])
merge_or_add("Szmul", "Zaimowicz", "Zaimowicz, Szmul Zaimowicz", "Kraśnik", "obywatel żydowski", [
    w(728, 1735, "ojciec Zyndla Szmulowicza dający plenipotencję do sprzedaży", "Intromisja"),
])
merge_or_add("Leja", "Tobiaszówna", "Tobiaszówna, Leja Tobiaszowna", "Kraśnik", "obywatelka żydowska", [
    w(728, 1735, "sprzedawczyni placu z mężem Zyndlem Szmulowiczem za 470 zł", "Intromisja"),
])
merge_or_add("Kisiel", "Lewkowicz", "Lewkowicz, Kissiel Lewkowicz", "Kraśnik", "obywatel żydowski", [
    w(728, 1735, "nabywca placu z murowanymi piwnicami za 470 zł", "Intromisja"),
])
merge_or_add("Ryfka", "Dawidowiczówna", "Dawidowiczówna, Rywka Dawidowiczowna", "Kraśnik", "obywatelka żydowska", [
    w(728, 1735, "nabywczyni placu z mężem Kisielem Lewkowiczem", "Intromisja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(728, 1735, "wójt obecny przy intromisji placu Żmiendzińskiego", "Intromisja"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek, Szymonowi Marszałkowi", "Kraśnik", "burmistrz", [
    w(728, 1735, "burmistrz obecny przy intromisji placu Żmiendzińskiego", "Intromisja"),
    w(731, 1735, "burmistrz przy wizji skradzionej kapusty Józefa Jazdzyka", "Wizja"),
    w(732, 1735, "burmistrz przy wizji prosa Jana Fijałkowicza", "Wizja"),
    w(738, 1735, "przyjaciel chorej Elżbiety Chmarowiczowej w sprawie dożywocia", "Spór o dożywocie"),
    w(739, 1735, "reprezentujący Elżbietę Chmarowiczową przed panią Wilgocką", "Dekret"),
])
merge_or_add("Franciszek", "Kosiołta", "Kosiołta, Franciszek Kosiolto, Franciszkiem Kosioltem", "Kraśnik", "ławnik / kowal", [
    w(728, 1735, "ławnik obecny przy intromisji placu Żmiendzińskiego", "Intromisja"),
    w(732, 1735, "ławnik przy wizjach żyta i prosa", "Wizja"),
    w(744, 1735, "kowal aktor przeciw Wojciechowi Żakowskiemu i obducent", "Dekret"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski, A. Sadowski", "Kraśnik", "pisarz miejski", [
    w(728, 1735, "pisarz obecny przy intromisji placu Żmiendzińskiego", "Intromisja"),
    w(731, 1735, "pisarz przy wizji skradzionej kapusty Józefa Jazdzyka", "Wizja"),
    w(732, 1735, "pisarz przy wizji prosa Jana Fijałkowicza", "Wizja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzeia Gawlika", "Kraśnik", "sługa miejski", [
    w(728, 1735, "sługa miejski przy intromisji placu Żmiendzińskiego", "Intromisja"),
])
merge_or_add("Anna", "Jasiewiczówna", "Jasiewiczówna, Anna Jasiewiczowna", "Kraśnik", "dziewka służebna", [
    w(728, 1735, "protestująca przeciw Marcinowej Cwiekowej o pobicie pociaskiem", "Protestacja"),
])
merge_or_add("Marcinowa", "Cwiekowa", "Cwiekowa, Marcinowa Cwiekowa", "Kraśnik", "mieszczka", [
    w(728, 1735, "pozwana przez Annę Jasiewiczównę o pobicie pociaskiem", "Protestacja"),
])
merge_or_add("Kazimierz", "Słomkowski", "Słomkowski, Kazimirz Słomkowski", "Kraśnik", "mieszczanin", [
    w(728, 1735, "świadek pobicia Anny Jasiewiczówny", "Protestacja"),
])
merge_or_add("Stanisław", "Mendalka", "Mendalka, Stanisław Mendalka, Stanisława Mendalkę", "Kraśnik", "mieszczanin", [
    w(729, 1735, "protestujący przeciw Franciszkowi i Wojciechowi Poskowiczom o pobicie", "Protestacja"),
    w(737, 1735, "szwagier Walentego Tokarczyka wzmiankowany w protestacji matki", "Protestacja"),
])
merge_or_add("Franciszek", "Poskowicz", "Poskowicz, Franciszkowi Poskowiczowi, Franciszkiem Poskowiczem", "Kraśnik", "mieszczanin", [
    w(729, 1735, "pozwany z synem Wojciechem o pobicie Stanisława Mendalki", "Protestacja"),
    w(736, 1735, "rozdzielający z Grymuzą awanturę Kidackiego w sieni", "Inkwizycja"),
    w(740, 1735, "komplanator w ugodzie Jana Jaganki z Łapkami", "Ugoda"),
])
merge_or_add("Wojciech", "Poskowicz", "Poskowicz, Synowi iego Woyciechowi", "Kraśnik", "mieszczanin", [
    w(729, 1735, "pozwany z ojcem Franciszkiem o pobicie Stanisława Mendalki", "Protestacja"),
])
merge_or_add("Maryasz", "Wójtowicz", "Wójtowicz, Maryaszowi Wuyłowiczowi?", "Kraśnik", "mieszczanin / czeladnik", [
    w(730, 1735, "obducent z raną na lewej ręce pobity przez Jana Kowala", "Obdukcja"),
])
merge_or_add("Paweł", "Kowalczyk", "Kowalczyk, Pawła Kowalczyka", "Kraśnik", "mieszczanin / kowal", [
    w(730, 1735, "wzmiankowany w obdukcji Maryasza Wójtowicza", "Obdukcja"),
])
merge_or_add("Jan", "Kowal", "Kowal, Janowi Kowalowi", "Kraśnik", "mieszczanin / kowal", [
    w(730, 1735, "obwiniony o pobicie Maryasza Wójtowicza", "Obdukcja"),
])
merge_or_add("Dominik", "Młynarczyk", "Młynarczyk, Dominik Młynarczyk", "Kraśnik", "mieszczanin", [
    w(730, 1735, "protestujący przeciw Janowi Jazdzykowi o zabicie prosięcia i pobicie", "Protestacja"),
])
merge_or_add("Jan", "Jazdzyk", "Jazdzyk, Janowi Jazdzykowi, Jan Jazdzyk", "Kraśnik", "mieszczanin", [
    w(730, 1735, "pozwany przez Dominika Młynarczyka o zabicie prosięcia", "Protestacja"),
    w(738, 1735, "taksator 36 główek kapusty z burmistrzami", "Wizja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń, Mikołaiem Okuniem, Mikołaia Okunia", "Kraśnik", "ławnik / deputat Trybunału Zamojskiego", [
    w(730, 1735, "ławnik i deputat przy odbiorze prosięcia oraz pomiarze placu", "Rozporządzenie"),
])
merge_or_add("Bartłomiej", "Kędziora", "Kędziora, Bartłomiey Kędziora", "Kraśnik", "cieśla", [
    w(731, 1735, "protestujący przeciw winiarzowi Szymonowi o zasadzenie się z siekierą", "Protestacja"),
])
merge_or_add("Szymon", "Czyżykowicz", "Czyżykowicz, Szymonowi Winiarzowi Leybusia Czyżykowicza", "Kraśnik", "winiarz Leybusia Czyżykowicza", [
    w(731, 1735, "pozwany przez Bartłomieja Kędziorę o zniewagi i groźbę siekierą", "Protestacja"),
])
merge_or_add("Lejbuś", "Czyżykowicz", "Czyżykowicz, Leybus, Leybusia Czyżykowicza", "Kraśnik", "obywatel żydowski / arendarz winiarni", [
    w(731, 1735, "gospodarz ostrzegający Kędziorę przed winiarzem z siekierą", "Protestacja"),
    w(739, 1735, "właściciel winiarni, w której doszło do bójki Skatki", "Protestacja"),
])
merge_or_add("Wojciech", "Rogulski", "Rogulski, Woyciechem Rogulskim", "Kraśnik", "mistrz ciesielski", [
    w(731, 1735, "starszy mistrz ciesielski obesłany z Kędziorą do winiarza", "Protestacja"),
])
merge_or_add("Jan", "Morel", "Morel, Janem Morelem, Jan Morel", "Kraśnik", "cechmistrz / mieszczanin", [
    w(731, 1735, "świadek przy obesłaniu winiarza Szymona", "Protestacja"),
    w(732, 1735, "oglądający szkodę w życie Maryasza Frugi", "Wizja"),
])
merge_or_add("Józef", "Jazdzyk", "Jazdzyk, Jozefa Jazdzyka, Jozefowi Jazdzykowi", "Kraśnik", "mieszczanin", [
    w(731, 1735, "poszkodowany w wizji skradzionej kapusty (50 głów)", "Wizja"),
    w(732, 1735, "odnajdujący swoją kapustę w komorze Kudrelowej i na rynku", "Wizja"),
    w(743, 1735, "pozwany w manifestacji Maryasza Frugi o 43 snopki żyta", "Manifestacja"),
])
merge_or_add("Paweł", "Kudrel", "Kudrel, Pawłowi Kudrelowi, Pawłowey Kudrelowey", "Kraśnik", "mieszczanin", [
    w(731, 1735, "obwiniony o kradzież 50 głów kapusty Józefa Jazdzyka", "Wizja"),
    w(732, 1735, "mąż Kudrelowej, u której znaleziono skradzioną kapustę", "Wizja"),
    w(750, 1736, "poszkodowany w wizji marchwi przez świnie Łukasza Wójcika", "Wizja"),
])
merge_or_add("Józef", "Godowski", "Godowski, Jozefa Godowskiego, Jozef Godowski", "Kraśnik", "mieszczanin", [
    w(732, 1735, "poszkodowany w wizji 16 snopków prosa", "Wizja"),
    w(749, 1735, "1. świadek w inkwizycji Rochli Ozyjowej o kilimek", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Jazdzyk", "Jazdzyk, Wawrzynca Jazdzyka", "Kraśnik", "mieszczanin", [
    w(732, 1735, "wzmiankowany jako pan dziewczyny obwinionej o szkodę w prosie", "Wizja"),
])
merge_or_add("Maryasz", "Fruga", "Fruga, Maryasz Fruga", "Kraśnik", "mieszczanin", [
    w(732, 1735, "poszkodowany w wizji 43 snopków żyta spaśnych przez świnie", "Wizja"),
    w(742, 1735, "3. świadek bójki w winiarni w sprawie Skatki", "Inkwizycja"),
    w(743, 1735, "manifestujący przeciw Józefowi Jazdzykowi o 43 snopki żyta", "Manifestacja"),
])
merge_or_add("Błażejowa", "Furman", "Furmanowa, Błazeyowey Furmanowey", "Kraśnik", "wdowa", [
    w(732, 1735, "obwiniona o wypasienie świniami 43 snopków żyta Frugi", "Wizja"),
])
merge_or_add("Jan", "Fijałkowski", "Fijałkowski, Jan Fijałkowicz, Janowi Fijałkowiczowi", "Kraśnik", "mieszczanin", [
    w(732, 1735, "poszkodowany w wizji 30 snopków prosa", "Wizja"),
    w(733, 1735, "aktor składający przysięgę w sprawie prosa przeciw Racimińskiemu", "Dekret"),
])
merge_or_add("Balcer", "Racimiński", "Racimiński, Balcer Raciminski, Balcerem Raciminskim", "Kraśnik", "mieszczanin", [
    w(732, 1735, "obwiniony o wymlócenie prosa Jana Fijałkowicza", "Wizja"),
    w(733, 1735, "pozwany w dekrecie o 30 snopków prosa", "Dekret"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzeia Boguty, Andrzeiem Bogutą, Andrzey Boguta", "Kraśnik", "mieszczanin", [
    w(733, 1735, "instygator inkwizycji przeciw komornikowi Józefowi Furmanowi", "Inkwizycja"),
    w(735, 1735, "aktor otrzymujący 10 zł na pogrzeb zmarłej żony", "Dekret"),
    w(736, 1735, "kwitujący Józefa Furmana z zaspokojenia dekretu (znak krzyża)", "Kwitacja"),
])
merge_or_add("Adamowa", "Skatczyna", "Skatczyna, Adamowa Skatczyna", "Kraśnik", "mieszczka", [
    w(733, 1735, "1. świadek awantury i pobicia gospodyni przez Józefa Furmana", "Inkwizycja"),
])
merge_or_add("Józef", "Furman", "Furman, Jozef Furman, Jozefem Furmanem, Jozefa Furmana", "Kraśnik", "komornik u Boguty", [
    w(733, 1735, "komornik oskarżony o wszczęcie burdy w domu Andrzeja Boguty", "Inkwizycja"),
    w(734, 1735, "sprawca rzucenia gospodyni o ziemię w zeznaniach świadków", "Inkwizycja"),
    w(735, 1735, "skazany na 10 zł na pogrzeb, 5 grzywien i 3 dni więzienia", "Dekret"),
    w(736, 1735, "skwitowany przez Andrzeja Bogutę", "Kwitacja"),
])
merge_or_add("Tomek", "Szewczyk", "Szewczyk, Tomek Szewczyk", "Kraśnik", "szewczyk / mieszczanin", [
    w(734, 1735, "świadek uderzony w gębę drewnem przez Józefa Furmana", "Inkwizycja"),
])
merge_or_add("Augustynowa", "Zdybiowa", "Zdybiowa, Augustynowa Zdybiowa", "Kraśnik", "mieszczka", [
    w(734, 1735, "2. świadek zajścia w domu Boguty (przyszła po kwartę mąki)", "Inkwizycja"),
])
merge_or_add("Katarzyna", "Bogutówna", "Bogutówna, Katarzyny Corki Gospodarskiey", "Kraśnik", "córka Andrzeja Boguty", [
    w(734, 1735, "wzmiankowana jako napastowana przez Józefa Furmana", "Inkwizycja"),
])
merge_or_add("Mateusz", "Koszykowicz", "Koszykowicz, Mathaeusza Koszykowicza, Mathaeuszem Koszykowiczem", "Kraśnik", "mieszczanin", [
    w(736, 1735, "instygator inkwizycji przeciw Stanisławowi Kidackiemu", "Inkwizycja"),
    w(737, 1735, "aktor nagrodzony 1 grzywną w dekrecie przeciw Kidackiemu", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michał Grymuza", "Kraśnik", "cechmistrz / mieszczanin", [
    w(736, 1735, "świadek napaści Kidackiego na Koszykowicza w sieni Poskowicza", "Inkwizycja"),
])
merge_or_add("Bartoszowa", "Mendalina", "Mendalina, Bartoszowa Mendalina", "Kraśnik", "wdowa / mieszczka", [
    w(737, 1735, "protestująca przeciw zięciowi Walentemu Tokarczykowi o pobicie", "Protestacja"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk, Walenty Tokarczyk, Walenty", "Kraśnik", "mieszczanin", [
    w(737, 1735, "pozwany przez teściową Bartoszową Mendalinę o pobicie", "Protestacja"),
    w(738, 1735, "wzmiankowany w dokończeniu zeznania Wojciechowej Tokarzowej", "Inkwizycja"),
])
merge_or_add("Wojciechowa", "Tokarz", "Tokarzowa, Woyciechową Tokarzową, Woyciechowa Tokarzowa", "Kraśnik", "mieszczka", [
    w(737, 1735, "świadek bójki między Mendaliną a Walentym Tokarczykiem", "Inkwizycja"),
    w(738, 1735, "poszkodowana w wizji 36 główek kapusty", "Wizja"),
])
merge_or_add("Jan", "Jaganka", "Jaganka, Jana Jaganki, Janem Jaganką", "Kraśnik", "mieszczanin", [
    w(738, 1735, "obducent raniony kijem w głowę przez Marcina Łapkę na swoim polu", "Obdukcja"),
    w(740, 1735, "strona ugody otrzymująca 4 zł 10 gr i 20 snopków żyta", "Ugoda"),
])
merge_or_add("Marcin", "Łapka", "Łapka, Marcinowi Łapce, Marcina Łapki", "Kraśnik", "mieszczanin", [
    w(738, 1735, "oskarżony o zranienie Jana Jaganki na polu", "Obdukcja"),
    w(740, 1735, "sprawca zranienia reprezentowany w komplanacji przez brata Maryasza", "Ugoda"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzey Zdybiowicz", "Kraśnik", "burmistrz", [
    w(738, 1735, "burmistrz przy wizji 36 główek kapusty", "Wizja"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Grzegorzowi Pilaszkiewiczowi", "Kraśnik", "mieszczanin", [
    w(738, 1735, "właściciel koni przywiązanych w kapuście Tokarzowej", "Wizja"),
])
merge_or_add("Elżbieta", "Chmarowiczowa", "Chmarowiczowa, Elżbieta Chmarowiczowa, Pani Chmarowiczowa", "Kraśnik", "chora mieszczka", [
    w(738, 1735, "składająca skargę na Wilgockich o niewypłacane dożywocie", "Spór o dożywocie"),
    w(739, 1735, "upoważniona do zastawienia gruntu siestrzenicowego na pogrzeb", "Dekret"),
])
merge_or_add("Antoni", "Wilgocki", "Wilgocki, Antonim Wilgockim", "Kraśnik", "mieszczanin / szlachcic", [
    w(738, 1735, "pozwany z żoną o niewypłacanie dożywocia Elżbiecie Chmarowiczowej", "Spór o dożywocie"),
])
merge_or_add("Katarzyna", "Pilaszkiewiczówna", "Pilaszkiewiczówna, Katarzyną Pilaszkiewiczowną, Pania Wilgocka, Wilgocka", "Kraśnik", "siostrzenica męża Chmarowiczowej", [
    w(738, 1735, "pozwana o niewypłacanie dożywocia ciotce", "Spór o dożywocie"),
    w(739, 1735, "odmawiająca wsparcia chorej ciotce przed Szymonem Marszałkiem", "Dekret"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuela Wierzbowskiego", "Zamość / Kraśnik", "ekonom generalny Ordynacji Zamoyskiej", [
    w(738, 1735, "wzmiankowany jako aprobujący dekret z 1728 r.", "Spór o dożywocie"),
])
merge_or_add("Michał", "Szkutnik", "Szkutnik, Michał Szkutnik", "Kraśnik", "cieśla przychodzień", [
    w(739, 1735, "protestujący przeciw Mikołajowi Grzymkowi i parobkom o pobicie butem", "Protestacja"),
])
merge_or_add("Andrzej", "Skatka", "Skatka, Andrzey Skatka, Andrzeia Skatki, Jędrzeiem Skatką, Skatce", "Pasieka", "pracowity ze wsi Pasieki", [
    w(739, 1735, "protestujący o bójkę w winiarni Lejbusia Czyżykowicza", "Protestacja"),
    w(740, 1735, "protestujący o pobicie po ciemku w winiarni", "Protestacja"),
    w(741, 1735, "instygator inkwizycji o bójkę w winiarni", "Inkwizycja"),
    w(742, 1735, "aktor przeciw Stanisławowi Wilczyńskiemu o guz na głowie", "Dekret"),
    w(743, 1735, "aktor nagrodzony 1 grzywną w dekrecie przeciw Wilczyńskiemu", "Dekret"),
])
merge_or_add("Andrzej", "Pionka", "Pionka, Andrzeiem Pionką", "Kraśnik / Pasieka", "mieszczanin / chłop", [
    w(739, 1735, "towarzysz Andrzeja Skatki w winiarni Lejbusia", "Protestacja"),
])
merge_or_add("Mikołaj", "Majka", "Majka, Mikołay Majka", "Kraśnik", "mieszczanin", [
    w(739, 1735, "uczestnik kłótni w winiarni z żoną", "Protestacja"),
])
merge_or_add("Krzysztof", "Grzymek", "Grzymek, Krzysztofa Grzymka, Krzysztof Grzymek", "Kraśnik", "mieszczanin", [
    w(739, 1735, "pozwany w skardze Majki w winiarni", "Protestacja"),
    w(741, 1735, "uczestnik bójki w winiarni uderzony przez młynarza", "Inkwizycja"),
    w(742, 1735, "wzmiankowany w zeznaniach świadków o bójce w winiarni", "Inkwizycja"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk, Augustynem Piotrowczykiem", "Kraśnik", "mieszczanin", [
    w(740, 1735, "komplanator w ugodzie Jana Jaganki z Łapkami", "Ugoda"),
    w(741, 1735, "komplanator podpisany znakiem krzyża", "Ugoda"),
    w(746, 1735, "pozwany z Kiliankiem przez Wojciecha Kawkę o poszarpanie żony", "Dekret"),
])
merge_or_add("Kazimierz", "Łyszczak", "Łyszczak, Kazimirz Łyszczak, Kazimirz Łyszak", "Kraśnik", "mieszczanin", [
    w(740, 1735, "komplanator w ugodzie Jana Jaganki z Łapkami", "Ugoda"),
    w(741, 1735, "komplanator podpisany znakiem krzyża", "Ugoda"),
])
merge_or_add("Maryasz", "Łapka", "Łapka, Maryasz Łapka", "Kraśnik", "mieszczanin", [
    w(740, 1735, "ręczący za brata Marcina i płacący 4 zł 10 gr oraz 20 snopków żyta", "Ugoda"),
    w(741, 1735, "zobowiązany w ugodzie z Jaganką", "Ugoda"),
])
merge_or_add("Wojciech", "Michoń", "Michoń, Woyciech Michon", "Kraśnik", "mieszczanin", [
    w(741, 1735, "1. świadek bójki w winiarni uderzony w głowę przez winiarza", "Inkwizycja"),
    w(742, 1735, "wzmiankowany w zeznaniu Maryasza Frugi", "Inkwizycja"),
])
merge_or_add("Jakub", "Pasierb", "Pasierb, Jakubowi Pasierbowi, Jakub Pasierb", "Kraśnik", "pasierb młynarza", [
    w(741, 1735, "uczestnik bójki w winiarni z kopycią", "Inkwizycja"),
    w(743, 1735, "wzmiankowany w dekrecie i dylacji w sprawie Skatki", "Dekret"),
])
merge_or_add("Szymon", "Winiarz", "Winiarz, Szymon Winiarz", "Kraśnik", "winiarz", [
    w(741, 1735, "uderzający kijem w głowę Wojciecha Michonia w winiarni", "Inkwizycja"),
])
merge_or_add("Jakub", "Latoszowicz", "Latoszowicz, Jakub Latoszowicz", "Pasieka", "pracowity ze wsi Pasieki", [
    w(741, 1735, "2. świadek bójki w winiarni Lejbusia", "Inkwizycja"),
    w(742, 1735, "dokończenie zeznania o bójce w winiarni", "Inkwizycja"),
])
merge_or_add("Stanisław", "Wilczyński", "Wilczyński, Stanisławem Wilczynskim, Stanisław Wilczynski", "Kraśnik", "młynarz / mieszczanin", [
    w(742, 1735, "pozwany z żoną o pobicie Jędrzeja Skatki w winiarni", "Dekret"),
    w(743, 1735, "skazany na 1 grzywnę za guz i koszta prawne", "Dekret"),
])
merge_or_add("Wojciech", "Załaskowski", "Załaskowski, Woyciech Załaskowski", "Kraśnik", "mieszczanin", [
    w(743, 1735, "protestujący przeciw Tomaszowi Młynarczykowi o wyrwanie czupryny", "Protestacja"),
    w(744, 1735, "dokończenie protestacji o 14 podrapań", "Protestacja"),
])
merge_or_add("Tomasz", "Młynarczyk", "Młynarczyk, Tomaszowi Młynarczykowi", "Kraśnik", "mieszczanin", [
    w(743, 1735, "pozwany przez Wojciecha Załaskowskiego o wyrwanie czupryny", "Protestacja"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Woyciechem Zakowskim", "Kraśnik", "kowal", [
    w(744, 1735, "kowal skazany na 3 zł dla Kosiołty i obducent po bójce", "Dekret"),
])
merge_or_add("Wojciech", "Kawka", "Kawka, Woyciech Kawka, Woyciecha Kawki", "Kraśnik", "mieszczanin", [
    w(745, 1735, "protestujący przeciw Kiliankowi o najście domu po rydel i pobicie żony", "Protestacja"),
    w(746, 1735, "aktor nagrodzony 1 grzywną w dekrecie przeciw Kiliankowi i Piotrowczykowi", "Dekret"),
    w(747, 1735, "dokończenie dekretu w sprawie o rydel", "Dekret"),
])
merge_or_add("Józef", "Zdyb", "Zdyb, Jozef Zdyb", "Kraśnik", "mieszczanin", [
    w(745, 1735, "wzmiankowany jako przynoszący rydel do domu Kawki", "Protestacja"),
    w(746, 1735, "wzmiankowany w dekrecie o rydel", "Dekret"),
])
merge_or_add("Stanisław", "Rzadkowski", "Rzadkowski, Stanisław Rzadkowski", "Kraśnik", "mieszczanin", [
    w(745, 1735, "świadek zbiegowiska przy domu Wojciecha Kawki", "Protestacja"),
    w(746, 1735, "świadek zeznający o szarpaniu żony Kawki na dworze", "Inkwizycja"),
])
merge_or_add("Jakubowa", "Zyskowa", "Zyskowa, Jakubowey Zyskowey, Zyskowa", "Kraśnik", "mieszczka", [
    w(745, 1735, "aktorka w rozliczeniu długów z Eliaszową Jaśkową i Manesem", "Rozliczenie długu"),
    w(746, 1735, "zaspokajająca Jaśkową według dekretu", "Dekret"),
])
merge_or_add("Eliaszowa", "Jaśkowa", "Jaśkowa, Eliaszowey Jaskowey, Jaskowey", "Kraśnik", "obywatelka żydowska", [
    w(745, 1735, "pozwana i wierzycielka 5 zł 28 gr wobec Jakubowej Zyskowej", "Rozliczenie długu"),
    w(746, 1735, "zaspokojona przez Zyskową w dekrecie", "Dekret"),
])
merge_or_add("Manes", "Manes", "Manes zięć, Manes", "Kraśnik", "obywatel żydowski / szynkarz", [
    w(745, 1735, "zięć Eliaszowej Jaśkowej rozliczający 18 zł za trunki", "Rozliczenie długu"),
    w(746, 1735, "zobowiązany do przysięgi w bożnicy na rodale o 11 zł", "Dekret"),
])
merge_or_add("Maryasz", "Joskowicz", "Joskowicz, Maryaszowi Joskowiczowi", "Kraśnik", "mieszczanin / obywatel", [
    w(747, 1735, "pojednany ze Stanisławem Kidackim po przeprosinach", "Manifestacja"),
])
merge_or_add("Sebastyanowa", "Bartoszek", "Bartoszkowa, Sebastyjanowey Bartoszkowey", "Kraśnik", "wdowa po Sebastyanem Bartoszku", [
    w(747, 1735, "instygatorka inkwizycji o przedśmiertnych wyznaniach męża", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk, Kazimirz Tokarczyk", "Kraśnik", "mieszczanin", [
    w(747, 1735, "1. świadek wyznania umierającego Bartoszka o długu u Symy", "Inkwizycja"),
])
merge_or_add("Stanisław", "Decyk", "Decyk, Stanisław Decyk", "Kraśnik", "mieszczanin", [
    w(747, 1735, "3. świadek przedśmiertnych słów Sebastyana Bartoszka", "Inkwizycja"),
])
merge_or_add("Antoni", "Jajczyk", "Jajczyk, Antoni Jayczyk, Antoniego Jayczyka", "Kraśnik", "mieszczanin", [
    w(747, 1735, "2. świadek wyznania przedśmiertnego Bartoszka o długach", "Inkwizycja"),
    w(750, 1736, "poszkodowany skaleczeniem przez ogiera Jakuba Młynarza", "Ugoda"),
])
merge_or_add("Abroza", "Pinkwasowicz", "Pinkwasowicz, Abroza Pinkwasowicz", "Kraśnik", "obywatel żydowski", [
    w(748, 1735, "kwitujący miasto z siana i owsa własnoręcznym podpisem hebrajskim", "Kwitacja"),
])
merge_or_add("Jakub", "Troyczak", "Troyczak, Jakub Troyczak", "Kraśnik", "mieszczanin", [
    w(748, 1735, "zastawiający granatowy żupan za 5 zł u Mośka Markowicza", "Taksa"),
])
merge_or_add("Mosiek", "Markowicz", "Markowicz, Moska Markowicza", "Kraśnik", "obywatel żydowski", [
    w(748, 1735, "zastawnik granatowego żupana Jakuba Troyczaka", "Taksa"),
])
merge_or_add("Szymonowa", "Podlasianka", "Podlasianka, Szymonowa Podlasianka", "Kraśnik", "szynkarka / mieszczka", [
    w(748, 1735, "protestująca przeciw Sebastyanówce i Szulcińskiemu o pobicie w jarmark", "Protestacja"),
])
merge_or_add("Sebastyanówka", "Suwka", "Suwka, Sebastyjanowce", "Kraśnik", "mieszczka / mieszczanin", [
    w(748, 1735, "pozwana o udział w bójce i wypicie trunków u Szymonowej Podlasianki", "Protestacja"),
])
merge_or_add("Antoni", "Szulciński", "Szulciński, Antoniemu Szulcinskiemu", "Kraśnik", "mieszczanin", [
    w(748, 1735, "pozwany o udział w zajściu u Szymonowej Podlasianki", "Protestacja"),
])
merge_or_add("Rochla", "Ozyjowa", "Ozyjowa, Rochli Ozyjowey", "Kraśnik", "obywatelka żydowska", [
    w(749, 1735, "instygatorka inkwizycji w sprawie kilimka i poduszek Cwiekowych", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimirz Barankowicz", "Kraśnik", "mieszczanin", [
    w(749, 1735, "2. świadek w inkwizycji Rochli Ozyjowej", "Inkwizycja"),
])
merge_or_add("Wojciech", "Chorąbała", "Chorąbała, Woyciecha Chorąbały", "Rzeczyca Ziemiańska", "poddany stolnika Wronowskiego", [
    w(749, 1736, "obducent ciężko pobity przez chłopów w Wyżnicy", "Obdukcja"),
])
merge_or_add("Jan Michał", "Wronowski", "Wronowski, Jana Michała Wronowskiego", "Rzeczyca Ziemiańska", "stolnik wyszogrodzki", [
    w(749, 1736, "pan poddanego Wojciecha Chorąbały z Rzeczycy Ziemiańskiej", "Obdukcja"),
])
merge_or_add("Antoni", "Janicki", "Janicki, Antoni Janicki", "Kraśnik", "komplanator", [
    w(749, 1736, "komplanator w ugodzie o skaleczenie Antoniego Jajczyka", "Ugoda"),
    w(750, 1736, "komplanator podpisany pod ugodą z Jakubem Młynarzem", "Ugoda"),
])
merge_or_add("Paweł", "Dworak", "Dworak, Paweł Dworak", "Kraśnik", "komplanator", [
    w(749, 1736, "komplanator w ugodzie o skaleczenie Antoniego Jajczyka", "Ugoda"),
    w(750, 1736, "komplanator podpisany znakiem krzyża", "Ugoda"),
])
merge_or_add("Jan", "Rzepka", "Rzepka, Jan Rzepka", "Kraśnik", "komplanator", [
    w(749, 1736, "komplanator w ugodzie o skaleczenie Antoniego Jajczyka", "Ugoda"),
    w(750, 1736, "komplanator podpisany znakiem krzyża", "Ugoda"),
])
merge_or_add("Jakub", "Grzebienny", "Grzebienny, Jakuba Młynarza Grzebiennego", "Kraśnik", "młynarz grzebienny", [
    w(750, 1736, "właściciel ogiera, zobowiązany do zapłaty 11 zł cyrulikowi", "Ugoda"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukasza Wuycika", "Kraśnik", "mieszczanin", [
    w(750, 1736, "właściciel dwóch świń z połamanymi nogami w chlewie Kudrela", "Wizja"),
])
merge_or_add("Krzysztofowa", "Barankowicz", "Barankowiczowa, Krzysztofową Barankowiczową Wdową", "Kraśnik", "wdowa", [
    w(750, 1736, "aktorka przeciw Janowej Garczyńskiej o zabranie chust", "Spór sądowy"),
])
merge_or_add("Janowa", "Garczyńska", "Garczyńska, Janową Garczynską", "Kraśnik", "mieszczka", [
    w(750, 1736, "pozwana przez Krzysztofową Barankowiczową o zabranie chust i pończoch", "Spór sądowy"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek, Stanisławem Kiliankiem, Stanisławowi Kiliankowi", "Kraśnik", "mieszczanin", [
    w(740, 1735, "komplanator w ugodzie Jana Jaganki z Łapkami", "Ugoda"),
    w(745, 1735, "pozwany przez Wojciecha Kawkę o najście domu po rydel", "Protestacja"),
    w(746, 1735, "skazany na 1 grzywnę w sprawie o rydel Kawki", "Dekret"),
    w(749, 1736, "komplanator w ugodzie o skaleczenie Antoniego Jajczyka", "Ugoda"),
    w(750, 1736, "komplanator podpisany znakiem krzyża", "Ugoda"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 30 (#726-#750)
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
    if int(rec["nr_skanu"]) < 726:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part30.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part30.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part30.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 30: {total_tokens}/{total_tokens} (100%).")
