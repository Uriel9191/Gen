#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 28 (skany #676-#700) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part28.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part27.json i main_data_j26_part28.json.
"""

import csv
import json
import re

with open("gen_data_j26_part27.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part28.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1733–1736")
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


# #676–#700
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(676, 1733, "wójt obecny przy poręczeniu za Marcina Kozę", "Poręczenie"),
    w(694, 1733, "wójt obecny przy protestacji przeciw Janowi Jazdzykowi", "Protestacja"),
])
merge_or_add("Wojciech", "Krasny", "Krasny, Woyciech Krasny?", "Kraśnik", "burmistrz", [
    w(676, 1733, "burmistrz obecny przy poręczeniu za Marcina Kozę", "Poręczenie"),
])
merge_or_add("Szymon", "Szankiewicz", "Szankiewicz, Szymon Szankiewicz", "Kraśnik", "burmistrz", [
    w(676, 1733, "burmistrz obecny przy poręczeniu za Marcina Kozę", "Poręczenie"),
    w(681, 1733, "burmistrz przy intromisji chlewka pod Górą Lipską", "Intromisja"),
])
merge_or_add("Franciszek", "Kosiołta", "Kosiołta, Franciszek Kosiolto", "Kraśnik", "ławnik", [
    w(676, 1733, "ławnik obecny przy poręczeniu za Marcina Kozę", "Poręczenie"),
    w(679, 1736, "deputowany do wizji szkody w owsie na Sławisku", "Wizja"),
])
merge_or_add("Marcin", "Rzepka", "Rzepka, Marcin Rzepka", "Kraśnik", "mieszczanin", [
    w(676, 1733, "poręczyciel za Marcina Kozę z więzienia", "Poręczenie"),
])
merge_or_add("Mikołaj", "Grzymek", "Grzymek, Mikołay Grzymek", "Kraśnik", "mieszczanin", [
    w(676, 1733, "poręczyciel za Marcina Kozę z więzienia", "Poręczenie"),
])
merge_or_add("Marcin", "Koza", "Koza, Marcina Kozę, Marcina Syna Swego", "Kraśnik", "więzień / mieszczanin", [
    w(676, 1733, "wypuszczony z więzienia za poręczeniem Rzepki i Grzymka", "Poręczenie"),
    w(680, 1733, "wypuszczony z więzienia za poręczeniem rodziców i brata", "Poręczenie"),
])
merge_or_add("Piotr", "Wolak", "Wolak, Piotr Wolak", "Kraśnik", "mieszczanin", [
    w(676, 1733, "protestant przeciw Bartoszowi Zdybowi o kradzież żyta ze stodoły", "Protestacja"),
    w(695, 1733, "obducent ciężko pobity przez syna Majera Sendyka", "Obdukcja"),
    w(696, 1733, "instygator inkwizycji przeciw synowi Majera Sendyka", "Inkwizycja"),
    w(697, 1733, "aktor nagrodzony 10 grzywnami za pobicie na swoim gruncie", "Dekret"),
])
merge_or_add("Bartosz", "Zdyb", "Zdyb, Bartosz Zdyb", "Kraśnik", "mieszczanin", [
    w(676, 1733, "pozwany przez Piotra Wolaka o kradzież żyta", "Protestacja"),
    w(678, 1736, "świadek w sprawie Wawrzyńca Jarząbka o proso", "Dylacja"),
    w(679, 1736, "wzmiankowany w zeznaniu Maryasza Wilczka", "Inkwizycja"),
])
merge_or_add("Marcin", "Cwieka", "Cwieka, Marcin Cwieka Stary", "Kraśnik", "mieszczanin", [
    w(676, 1733, "świadek śladów kradzieży żyta u Piotra Wolaka", "Protestacja"),
])
merge_or_add("Jan", "Cwieka", "Cwieka, Jan Cwieka", "Kraśnik", "mieszczanin", [
    w(676, 1733, "świadek śladów kradzieży żyta u Piotra Wolaka", "Protestacja"),
    w(678, 1736, "pozwany o szkodę w prosie Wawrzyńca Jarząbka", "Dylacja"),
    w(679, 1736, "skazany na 2 grzywny i 2 dni więzienia za syna w prosie", "Dekret"),
])
merge_or_add("Błażej", "Zduncarz", "Zduncarz, Błazey Zduncarz", "Kraśnik", "zdun / mieszczanin", [
    w(676, 1733, "świadek śladów kradzieży żyta u Piotra Wolaka", "Protestacja"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(677, 1733, "wyprowadzający deputowanych do wizji zdechłej świni", "Wizja"),
])
merge_or_add("Józef", "Latoszowicz", "Latoszowicz, Jozef Latoszowicz, Jozef Latoszowic", "Kraśnik", "ławnik", [
    w(677, 1733, "deputowany do wizji zdechłej świni Piotrowczyka", "Wizja"),
    w(679, 1736, "deputowany do wizji szkody w owsie na Sławisku", "Wizja"),
    w(685, 1733, "jeden z 6 świadków przy przeprosinach Latoszowicza", "Manifestacja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski", "Kraśnik", "pisarz miejski", [
    w(677, 1733, "deputowany do wizji zdechłej świni Piotrowczyka", "Wizja"),
    w(681, 1733, "pisarz przy intromisji chlewka pod Górą Lipską", "Intromisja"),
    w(688, 1733, "pisarz przy intromisji ogródka dla Frugi", "Intromisja"),
    w(694, 1733, "pisarz przy protestacji przeciw Janowi Jazdzykowi", "Protestacja"),
])
merge_or_add("Bartosz", "Rzadkowski", "Rzadkowski, Bartosz Rzadkowski", "Kraśnik", "mieszczanin", [
    w(677, 1733, "deputowany do wizji zdechłej świni Piotrowczyka", "Wizja"),
    w(683, 1733, "świadek bójki Marcina Latoszowicza z młynarzem", "Inkwizycja"),
    w(684, 1733, "świadek bójki i pobicia młynarki w Bramie", "Inkwizycja"),
    w(688, 1733, "oskarżony o ciężkie pobicie Pawła Postruchego", "Obdukcja"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisław Kilianek", "Kraśnik", "podskarbi bracki / mieszczanin", [
    w(677, 1733, "wzmiankowany w wizji świni Piotrowczyka", "Wizja"),
    w(688, 1733, "pomówiony przez Jana Jazdzyka o kradzież", "Protestacja"),
    w(689, 1733, "wzmiankowany w zeznaniu Lizmana o obelgach Jazdzyka", "Protestacja"),
    w(694, 1733, "protestant przeciw Janowi Jazdzykowi (jarmark w Modliborzycach)", "Protestacja"),
    w(697, 1733, "przedmieszczanin zeznający w sprawie łąki konwentu", "Spór sądowy"),
    w(698, 1733, "aktor przeciw Janowi Jazdzykowi o zniesławienie", "Dylacja"),
    w(699, 1733, "aktor nagrodzony 10 grzywnami w dekrecie przeciw Jazdzykowi", "Dekret"),
    w(700, 1733, "skazany na 3 dni więzienia i 1 zł w sprawie łąki proboszcza", "Dekret"),
])
merge_or_add("Krzysztof", "Czelepa", "Czelepa, Krzysztof Czelepa?", "Kraśnik", "mieszczanin", [
    w(677, 1733, "aktor przeciw Pawłowej Jędrzejowej o krowę", "Dekret"),
])
merge_or_add("Pawłowa", "Jędrzej", "Jędrzejowa, Pawłowa Jędrzeiowa?", "Kraśnik", "mieszczka", [
    w(677, 1733, "pozwana przez Krzysztofa Czelepę o zajęcie krowy", "Dekret"),
])
merge_or_add("Wawrzyniec", "Jarząbek", "Jarząbek, Wawrzyniec Jarzębek", "Kraśnik", "mieszczanin", [
    w(678, 1736, "aktor przeciw Cwiece i Żbikowskiemu o proso", "Dylacja"),
    w(679, 1736, "aktor nagrodzony w dekrecie za szkodę w prosie", "Dekret"),
])
merge_or_add("Wojciech", "Żbikowski", "Żbikowski, Woyciech Zbikowski", "Kraśnik", "mieszczanin", [
    w(678, 1736, "pozwany o szkodę w prosie Wawrzyńca Jarząbka", "Dylacja"),
    w(679, 1736, "skazany na 1 grzywnę sądowi i 1 dzień więzienia", "Dekret"),
])
merge_or_add("Maciej", "Pasierb", "Pasierb, Maciey Pasierb Wilczyński", "Kraśnik", "mieszczanin", [
    w(678, 1736, "świadek w sprawie Wawrzyńca Jarząbka o proso", "Dylacja"),
])
merge_or_add("Tomasz", "Szymański", "Szymański, Thomasz Szymanski Młynarz", "Kraśnik", "młynarz podmiejski", [
    w(678, 1736, "protestant przeciw Grzegorzowi Rycerzowi o najście młyna", "Protestacja"),
])
merge_or_add("Grzegorz", "Rycerz", "Rycerz, Grzegorz Rycerz", "Kraśnik", "cechmistrz kowalski", [
    w(678, 1736, "pozwany o nocne najście młyna i pobicie czeladnika", "Protestacja"),
    w(679, 1736, "pozwany o zwalenie czapki w popiół", "Protestacja"),
    w(683, 1733, "cechmistrz kowalski zeznający o bójce Latoszowicza", "Inkwizycja"),
])
merge_or_add("Jan", "Malec", "Malec, Jan Malec", "Kraśnik", "czeladnik młynarski", [
    w(678, 1736, "obducent ciężko pobity w młynie przez Rycerza i Bartoszka", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Bartoszek", "Bartoszek, Wawrzyniec Bartoszek", "Stróża", "pracowity ze wsi Stróży", [
    w(678, 1736, "współsprawca pobicia czeladnika Jana Malca w młynie", "Protestacja"),
])
merge_or_add("Maryasz", "Wilczek", "Wilczek, Maryasz Wilczek", "Kraśnik", "mieszczanin", [
    w(679, 1736, "świadek zeznający o żęciu prosa przez syna Wojciecha Cwieki", "Inkwizycja"),
])
merge_or_add("Wojciech", "Cwieka", "Cwieka, Woyciech Cwieki syn", "Kraśnik", "mieszczanin", [
    w(679, 1736, "ojciec syna obwinionego o żęcie prosa Jarząbka", "Inkwizycja"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz", [
    w(679, 1736, "burmistrz przy wizji szkody w owsie na Sławisku", "Wizja"),
    w(688, 1733, "burmistrz przy intromisji ogródka dla Frugi", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzey Zdybiowicz", "Kraśnik", "burmistrz", [
    w(679, 1736, "burmistrz przy wizji szkody w owsie na Sławisku", "Wizja"),
])
merge_or_add("Paweł", "Biegaj", "Biegaj, Paweł Biegay", "Kraśnik", "mieszczanin", [
    w(679, 1736, "obwiniony o szkodę w owsie na Górach na Sławisku", "Wizja"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołay Biegay", "Kraśnik", "mieszczanin", [
    w(679, 1736, "obwiniony o szkodę w owsie na Górach na Sławisku", "Wizja"),
])
merge_or_add("Wawrzyniec", "Koza", "Koza, Wawrzyniec Koza", "Kraśnik", "ojciec Marcina Kozy", [
    w(680, 1733, "poręczyciel z żoną Katarzyną za syna Marcina (znak krzyża)", "Poręczenie"),
])
merge_or_add("Katarzyna", "Koza", "Kozina, Katarzyna Kozina", "Kraśnik", "matka Marcina Kozy", [
    w(680, 1733, "poręczycielka za syna Marcina (znak krzyża)", "Poręczenie"),
])
merge_or_add("Wojciech", "Koza", "Koza, Woyciech Koza", "Kraśnik", "mieszczanin", [
    w(680, 1733, "poręczyciel za brata Marcina (znak krzyża)", "Poręczenie"),
    w(696, 1733, "właściciel zastawionych szat (żupan granatowy 6 zł, jupka 1 zł)", "Taksa"),
])
merge_or_add("Jan", "Borzęcki", "Borzęcki, Jan Borzęcki Administrator", "Kraśnik", "administrator klucza kraśnickiego", [
    w(680, 1733, "administrator obecny przy poręczeniu za Marcina Kozę", "Poręczenie"),
    w(697, 1733, "administrator obecny i podpisany pod dekretem przeciw synowi Sendyka", "Dekret"),
])
merge_or_add("Antoni", "Latoszowicz", "Latoszowicz, Antoniego Latoszowicza", "Kraśnik", "ojciec zranionego syna", [
    w(680, 1733, "występujący w obdukcji syna zranionego kamieniem", "Obdukcja"),
])
merge_or_add("Jakub", "Wietrzycki", "Wietrzycki, Jakuba Wietrzyckiego?", "Kraśnik", "mieszczanin", [
    w(680, 1733, "obwiniony o zranienie kamieniem syna Antoniego Latoszowicza", "Obdukcja"),
])
merge_or_add("Katarzyna", "Boroniówna", "Boroniówna, Katarzyna Boroniowna, Boroniowna", "Kraśnik", "wdowa po Janie Chudziku", [
    w(680, 1733, "sprzedawczyni chlewka i ogródka Antoniemu Kamieńskiemu", "Intromisja"),
    w(681, 1733, "dokonująca intromisji za 20 zł pod Górą Lipską", "Intromisja"),
])
merge_or_add("Jan", "Chudzik", "Chudzik, Jana Chudzika", "Kraśnik", "zmarły mieszczanin", [
    w(680, 1733, "zmarły mąż Katarzyny Boroniówny", "Intromisja"),
])
merge_or_add("Antoni", "Kamieński", "Kamieński, Antoniemu Kamienskiemu, Kamienski", "Kraśnik", "mieszczanin", [
    w(680, 1733, "nabywca chlewka i ogródka od Katarzyny Boroniówny", "Intromisja"),
    w(681, 1733, "nabywca chlewka i ogródka za 20 zł", "Intromisja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczynski", "Kraśnik", "burmistrz", [
    w(681, 1733, "burmistrz przy intromisji chlewka pod Górą Lipską", "Intromisja"),
    w(687, 1733, "świadek i burmistrz przy intromisji ogródka dla Frugi", "Intromisja"),
    w(688, 1733, "burmistrz przy intromisji ogródka dla Frugi", "Intromisja"),
    w(694, 1733, "burmistrz przy protestacji przeciw Janowi Jazdzykowi", "Protestacja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Woyciech Tokarz", "Kraśnik", "ławnik", [
    w(681, 1733, "ławnik przy intromisji chlewka pod Górą Lipską", "Intromisja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzey Gawlik", "Kraśnik", "sługa miejski", [
    w(681, 1733, "sługa miejski przy intromisji pod Górą Lipską", "Intromisja"),
    w(688, 1733, "sługa miejski przy intromisji ogródka dla Frugi", "Intromisja"),
])
merge_or_add("Łukaszewiczowa", "Łukaszewicz", "Łukaszewicz, Łukaszewiczowa?", "Kraśnik", "wdowa", [
    w(681, 1733, "właścicielka taksowanych fantów (kożuch 8 zł, cyna, spódnica)", "Taksa"),
])
merge_or_add("Jakub", "Bielecki", "Bielecki, Jakub Bielecki", "Kraśnik", "mieszczanin", [
    w(682, 1733, "aktor w sprawie pasierbicy przeciw Mikołajowi Biegajczykowi", "Dekret"),
])
merge_or_add("Mikołaj", "Biegajczyk", "Biegajczyk, Mikołay Biegayczyk", "Kraśnik", "mieszczanin", [
    w(682, 1733, "pozwany o służbę pasierbicy Bieleckiego i chusty", "Dekret"),
])
merge_or_add("Stanisław", "Wilczek", "Wilczek, Stanisław Wilczek Młynarz, Stanisław Wilczek", "Kraśnik", "młynarz podmiejski", [
    w(682, 1733, "obducent ze złamanym zębem po bójce z Latoszowiczem", "Obdukcja"),
    w(683, 1733, "instygator inkwizycji w sprawie bójki z Latoszowiczem", "Inkwizycja"),
    w(684, 1733, "aktor w dekrecie przeciw Marcinowi Latoszowiczowi", "Dekret"),
    w(685, 1733, "aktor apelujący do ekonoma i żądający przeprosin", "Dekret"),
])
merge_or_add("Marcin", "Latoszowicz", "Latoszowicz, Marcin Latoszowicz Winiarz, Marcin Latoszowic", "Kraśnik", "winiarz", [
    w(682, 1733, "obwiniony o pobicie młynarza Stanisława Wilczka", "Obdukcja"),
    w(683, 1733, "pozwany o uderzenie młynarza i wywabianie pod Winiarnię", "Inkwizycja"),
    w(684, 1733, "uczestnik bójki w Bramie Kraśnickiej", "Inkwizycja"),
    w(685, 1733, "skazany na 3 grzywny i 3 dni więzienia, odmawiający przeprosin", "Dekret"),
    w(690, 1733, "pozwany przez Stanisława Kidackiego w dylacji", "Protestacja"),
])
merge_or_add("Piotrowa", "Poskowicz", "Poskowiczowa, Piotrowa Poskowiczowa", "Kraśnik", "mieszczka", [
    w(683, 1733, "obwiniona o dwukrotne pobicie żony młynarza Wilczka w Bramie", "Obdukcja"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Woyciech Zakowski", "Kraśnik", "kowal / mieszczanin", [
    w(683, 1733, "świadek bójki Marcina Latoszowicza z młynarzem", "Inkwizycja"),
    w(684, 1733, "rozdzielający bójkę między Latoszowiczem a młynarzem w Bramie", "Inkwizycja"),
])
merge_or_add("Wojciech", "Michoń", "Michoń, Woyciech Michon", "Kraśnik", "mieszczanin", [
    w(683, 1733, "świadek wywabiania młynarza na pojedynek pod Winiarnię", "Inkwizycja"),
])
merge_or_add("Maryasz", "Fruga", "Fruga, Maryasz Fruga", "Kraśnik", "mieszczanin", [
    w(684, 1733, "świadek uderzony przez Latoszowicza w Stróżskim i w Bramie", "Inkwizycja"),
    w(685, 1733, "wzmiankowany w dekrecie jako uderzony przez Latoszowicza", "Dekret"),
    w(687, 1733, "nabywca ogródka i pastwiska w intromisji (19 i 20 łokci)", "Intromisja"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "ławnik", [
    w(685, 1733, "ławnik przy niedoszłych przeprosinach Marcina Latoszowicza", "Manifestacja"),
    w(688, 1733, "ławnik przy intromisji ogródka dla Frugi", "Intromisja"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michał Grymuza", "Kraśnik", "cechmistrz szewski", [
    w(685, 1733, "świadek przy przeprosinach Marcina Latoszowicza", "Manifestacja"),
    w(686, 1733, "instygator inkwizycji w sprawie poswaru kobiet o 2 grosze", "Inkwizycja"),
    w(687, 1733, "pozwany w dylacji z Andrzejem Jankowiczem", "Dylacja"),
    w(689, 1733, "aktor z żoną przeciw Andrzejowi Jankowiczowi z żoną", "Dekret"),
    w(692, 1733, "wzmiankowany w sprawie aresztu na dworze u Grymuzy", "Dylacja"),
    w(695, 1733, "cechmistrz szewski ręczący za Antoniego Petrykowskiego", "Poręczenie"),
])
merge_or_add("Szymon", "Dudkowicz", "Dudkowicz, Szymon Dudkowicz", "Kraśnik", "mieszczanin", [
    w(685, 1733, "jeden z 6 świadków przy przeprosinach Latoszowicza", "Manifestacja"),
])
merge_or_add("Jan", "Chodziejowski", "Chodziejowski, Jan Chodziejowski", "Kraśnik", "mieszczanin", [
    w(685, 1733, "jeden z 6 świadków przy przeprosinach Latoszowicza", "Manifestacja"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński, Woyciech Wilczynski", "Kraśnik", "mieszczanin", [
    w(686, 1733, "aktor w sprawie najmu stajka na tatarkę przeciw Jazdzykowi", "Dekret"),
])
merge_or_add("Jan", "Jazdzyk", "Jazdzyk, Jazdzyk, Jan Jazdzyk", "Kraśnik", "mieszczanin", [
    w(686, 1733, "pozwany przez Wilczyńskiego o najem stajka i czynsz", "Dekret"),
    w(688, 1733, "pozwany przez Herszka Kapnika o wywoływanie złodziejstwa", "Protestacja"),
    w(689, 1733, "wzmiankowany w zeznaniu Lizmana o obelgach", "Protestacja"),
    w(691, 1733, "strona w sprawie z Adamową Głowacką", "Dekret"),
    w(692, 1733, "zobowiązany dekretem wobec Adamowej Głowackiej", "Dekret"),
    w(694, 1733, "pozwany o zniesławienie na jarmarku w Modliborzycach", "Protestacja"),
    w(695, 1733, "pozwany w dokończeniu protestacji", "Protestacja"),
    w(698, 1733, "skazany na więzienie za kłódką za niestawiennictwo", "Dylacja"),
    w(699, 1733, "skazany na odwołanie słów pod ławą i 24 grzywny łącznie", "Dekret"),
])
merge_or_add("Mikołajowa", "Okuniowa", "Okuniowa, Mikołaiowa Okuniowa", "Kraśnik", "mieszczka", [
    w(686, 1733, "poręczycielka 2 groszy i uczestniczka kłótni na rynku", "Inkwizycja"),
])
merge_or_add("Andrzejowa", "Jankowicz", "Jankowiczowa, Jędrzeiowa Jankowiczowa", "Kraśnik", "mieszczka", [
    w(686, 1733, "uczestniczka poswaru z Michałem i żoną Grymuzów", "Inkwizycja"),
])
merge_or_add("Andrzej", "Jankowicz", "Jankowicz, Andrzey Jankowicz, Jędrzey Jankowicz", "Kraśnik", "mieszczanin", [
    w(686, 1733, "aktor przeciw Michałowi Grymuzie o poswary", "Inkwizycja"),
    w(687, 1733, "aktor w dylacji z Michałem Grymuzą", "Dylacja"),
    w(689, 1733, "pozwany z żoną o obelgi przeciw Grymuzom na rynku", "Dekret"),
])
merge_or_add("Marcinowa", "Okuniowa", "Okuniowa, Marcinowa Okuniowa", "Kraśnik", "mieszczka", [
    w(687, 1733, "świadek w dylacji między Jankowiczem a Grymuzą", "Dylacja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimirz Barankowicz", "Kraśnik", "mieszczanin", [
    w(687, 1733, "aktor w dylacji przeciw Janowi Kępie o żyto z pola", "Dylacja"),
    w(688, 1733, "instygator inkwizycji przeciw Janowi Kępie o 35 snopków", "Inkwizycja"),
    w(690, 1733, "wzmiankowany jako dłużnik w sprawie Rzepki z Małborskim", "Dekret"),
])
merge_or_add("Jan", "Kępa", "Kępa, Jan Kępa", "Kraśnik", "mieszczanin", [
    w(687, 1733, "pozwany o zebranie żyta bez opowiedzenia", "Dylacja"),
    w(688, 1733, "pozwany w zeznaniu Józefa Godowskiego o 35 snopków", "Inkwizycja"),
])
merge_or_add("Marcin", "Panka", "Panka, Marcin Panka", "Kraśnik", "mieszczanin", [
    w(687, 1733, "sąsiad ogródka w intromisji dla Maryasza Frugi", "Intromisja"),
])
merge_or_add("Tomasz", "Zdyb", "Zdyb, Thomasz Zdyb", "Kraśnik", "mieszczanin", [
    w(687, 1733, "świadek mieszkający przy spornym placu/pastwisku", "Intromisja"),
])
merge_or_add("Stanisław", "Wilczyński", "Wilczyński, Stanisław Wilczynski", "Kraśnik", "mieszczanin", [
    w(687, 1733, "uczestnik pomiaru pastwiska po stodołę (24 łokcie)", "Intromisja"),
])
merge_or_add("Józef", "Godowski", "Godowski, Jozef Godowski", "Kraśnik", "mieszczanin", [
    w(688, 1733, "świadek ugody między Barankowiczem a Janem Kępą", "Inkwizycja"),
    w(696, 1733, "pozwany zapierający długu 9 zł wobec Maryanki wdowy", "Dylacja"),
    w(700, 1733, "protestujący z żoną przeciw dekretowi Maryanki wdowy", "Protestacja"),
])
merge_or_add("Paweł", "Postruchy", "Postruchy, Paweł Postruchy", "Kraśnik", "mieszczanin", [
    w(688, 1733, "obducent ciężko pobity przez Bartosza Rzadkowskiego (22 sińce)", "Obdukcja"),
])
merge_or_add("Herszek", "Kapnik", "Kapnik, Herszek Kapnik", "Kraśnik", "obywatel żydowski", [
    w(688, 1733, "protestant przeciw Janowi Jazdzykowi o wywoływanie złodziejstwa", "Protestacja"),
])
merge_or_add("Jan", "Małborski", "Małborski, Jan Małborski, Jan Malborski", "Kraśnik", "mieszczanin", [
    w(689, 1733, "świadek testamentu Błażeja Kopyty na 10 zł", "Inkwizycja"),
    w(690, 1733, "pozwany przez Grzegorza Rzepkę o połowę słoniny", "Dekret"),
    w(692, 1733, "strona w sprawie testamentu 10 zł", "Inkwizycja"),
    w(693, 1733, "protestant o znieważenie żony i zabezpieczający stajko roli", "Protestacja"),
])
merge_or_add("Jan", "Posoniak", "Posoniak, Jan Possoniak", "Kraśnik", "mieszczanin", [
    w(689, 1733, "świadek testamentu Błażeja Kopyty", "Inkwizycja"),
])
merge_or_add("Błażej", "Kopyto", "Kopyto, Błazey Kopyto?, Błazey Kopyto", "Kraśnik", "zmarły mieszczanin", [
    w(689, 1733, "zmarły testator legujący 10 zł z łąki dla syna Jacka", "Inkwizycja"),
    w(693, 1733, "zmarły testator w dekrecie spadkowym", "Dekret"),
])
merge_or_add("Katarzyna", "Kopytowa", "Kopytowa, Katarzyna", "Kraśnik", "zmarła żona Błażeja Kopyty", [
    w(689, 1733, "zmarła matka Jacka Kopyty", "Inkwizycja"),
    w(693, 1733, "zmarła wdowa Kłopotkowa w dekrecie spadkowym", "Dekret"),
])
merge_or_add("Jacek", "Kopyto", "Kopyto, Jacek", "Kraśnik", "sierota po Błażeju Kopycie", [
    w(689, 1733, "małoletni spadkobierca 10 zł z testamentu", "Inkwizycja"),
    w(693, 1733, "spadkobierca w dekrecie przeciw Ruchalskiemu", "Dekret"),
])
merge_or_add("Wojciech", "Kłopotek", "Kłopotek, Woyciech Kłopotek", "Kraśnik", "mieszczanin", [
    w(689, 1733, "zobowiązany z bratem Janem do wypłaty 10 zł", "Inkwizycja"),
    w(693, 1733, "zobowiązany w dekrecie do wydania 10 zł", "Dekret"),
])
merge_or_add("Jan", "Kłopotek", "Kłopotek, Jan Kłopotek", "Kraśnik", "mieszczanin", [
    w(689, 1733, "zobowiązany z bratem Wojciechem do wypłaty 10 zł", "Inkwizycja"),
    w(693, 1733, "zobowiązany w dekrecie do wydania 10 zł", "Dekret"),
])
merge_or_add("Grzegorz", "Rzepka", "Rzepka, Grzegorz Rzepka", "Kraśnik", "mieszczanin", [
    w(690, 1733, "aktor przeciw Janowi Małborskiemu o połowę słoniny", "Dekret"),
])
merge_or_add("Szymon", "Rzeczycki", "Rzeczycki, Szymon Rzeczyto winiarz", "Kraśnik", "winiarz Leybusia", [
    w(690, 1733, "skazany na 60 plag na rynku za połów ryb w stawie dworskim", "Rozporządzenie dworskie"),
])
merge_or_add("Maryaszowa", "Kępa", "Kępina, Maryaszowa Kępina", "Kraśnik", "mieszczka", [
    w(691, 1733, "aktorka w sporze z Dominową skazana na górne więzienie", "Dekret"),
])
merge_or_add("Dominowa", "Domin", "Dominowa", "Kraśnik", "mieszczka", [
    w(691, 1733, "pozwana o besztanie katolików i Żydów, skazana na dolne więzienie", "Dekret"),
])
merge_or_add("Adamowa", "Głowacka", "Głowacka, Adamowa Głowacka", "Kraśnik", "mieszczka", [
    w(691, 1733, "strona w sporze z Janem Jazdzykiem", "Dekret"),
    w(692, 1733, "strona otrzymująca przeprosiny, wosk i koszta", "Dekret"),
])
merge_or_add("Marcin", "Ruchalski", "Ruchalski, Marcin Ruchalski", "Kraśnik", "mieszczanin", [
    w(692, 1733, "pozwany w dylacji na przysięgę żony o 10 zł", "Dylacja"),
    w(693, 1733, "pozwany z żoną Zofią w sprawie stajka w niwce Kłopotowskiej", "Dekret"),
])
merge_or_add("Maryasz", "Kidacz", "Kidacz, Maryasz Kidacz", "Kraśnik", "mieszczanin", [
    w(692, 1733, "świadek o 20 zł schowanych w szafie podczas wojsk moskiewskich", "Dylacja"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacz, Stanisław Kidacz", "Kraśnik", "mieszczanin", [
    w(692, 1733, "strona w dylacji z Maryanką wdową o 10 zł 18 gr", "Dylacja"),
])
merge_or_add("Maryanka", "Maryanka", "wdowa, Maryanka wdowa, Maryanka Wdowa", "Kraśnik", "wdowa", [
    w(692, 1733, "aktorka o areszt na 16 zł przeciw Stanisławowi Kidaczowi", "Dylacja"),
    w(696, 1733, "wierzycielka Józefa Godowskiego o 9 zł i zastawów Kozy", "Taksa"),
    w(700, 1733, "pozwana w protestacji Józefa Godowskiego", "Protestacja"),
])
merge_or_add("Zofia", "Ruchalska", "Ruchalska, Zofia", "Kraśnik", "mieszczka", [
    w(693, 1733, "żona Marcina Ruchalskiego w sprawie niwki Kłopotowskiej", "Dekret"),
])
merge_or_add("Marcinowa", "Ruchalska", "Ruchalska, Marcinowa Ruchalska", "Kraśnik", "mieszczka", [
    w(693, 1733, "strona w dylacji z Janową Małborską", "Dylacja"),
])
merge_or_add("Antoni", "Petrykowski", "Petrykowski, Antoni Petrykowski młodzian, Antoni Petrykowski", "Kraśnik", "młodzian", [
    w(694, 1733, "skazany na 5 grzywien za życie z dziewką 'na wiarę' od 3 lat", "Dekret"),
    w(695, 1733, "wyręczony z więzienia z nakazem ślubu po św. Kilianie", "Poręczenie"),
])
merge_or_add("Franciszek", "Wietrzycki", "Wietrzycki, Franciszek Wietrzycki", "Kraśnik", "ławnik / mieszczanin", [
    w(695, 1733, "poręczyciel za Antoniego Petrykowskiego", "Poręczenie"),
])
merge_or_add("Marcin", "Marczewicz", "Marczewicz, Marcin Marczewicz", "Kraśnik", "mieszczanin", [
    w(695, 1733, "poręczyciel za Antoniego Petrykowskiego (znak krzyża)", "Poręczenie"),
])
merge_or_add("Majer", "Sendyk", "Sendyk, Syn Majera Sendyka, Syn Majerow Sendyka", "Kraśnik", "syndyk synagogi kraśnickiej", [
    w(695, 1733, "ojciec syna obwinionego o pobicie Piotra Wolaka", "Obdukcja"),
    w(697, 1733, "ojciec skazanego na 26 grzywien i więzienie za pobicie Wolaka", "Dekret"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "mieszczanin", [
    w(696, 1733, "właściciel taksowanej spódnicy papuziej za 13 zł", "Taksa"),
])
merge_or_add("Maryasz", "Kostrzański", "Kostrzański, Maryasz Kostrzanski", "Kraśnik", "mieszczanin", [
    w(696, 1733, "1. świadek szarpaniny Żydów z Piotrem Wolakiem", "Inkwizycja"),
])
merge_or_add("Paweł", "Wiatrek", "Wiatrek, Paweł Wiatrek", "Kraśnik (Przedmieście)", "przedmieszczanin", [
    w(697, 1733, "zeznający w sprawie wypasienia łąki konwentu", "Spór sądowy"),
    w(700, 1733, "zobowiązany do zapłaty 1 zł z Kiliankiem", "Dekret"),
])
merge_or_add("Dawid", "Michałowicz", "Michałowicz, Dawid Michałowicz", "Kraśnik", "obywatel żydowski", [
    w(698, 1733, "oddający do taksy kożuch za 6 zł", "Taksa"),
])
merge_or_add("Szymon", "Mularz", "Mularz, Szymon Mularz", "Kraśnik", "mularz", [
    w(698, 1733, "przechowujący taksowany kożuch Dawida Michałowicza", "Taksa"),
])
merge_or_add("Jan Franciszek", "Luby", "Lubi, Jan Franciszek Luby?", "Lubelszczyzna", "szlachcic / towarzysz chorągwi wojewody lubelskiego", [
    w(699, 1733, "wystawca pisemnego świadectwa szlacheckiego dla Kilianka", "Dekret"),
])
merge_or_add("Stanisław", "Mendalka", "Mendalka, Stanisław parobek Mendalkowy", "Kraśnik", "parobek Mendalkowy", [
    w(700, 1733, "oddający znalezione/skradzione czerwone złote w urzędzie", "Zwrot pieniędzy"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk, Walenty Tokarczyk", "Kraśnik", "mieszczanin", [
    w(700, 1733, "odbierający część pieniędzy od parobka Mendalkowego", "Zwrot pieniędzy"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Szapsa Lewkowicz", "Kraśnik", "obywatel żydowski", [
    w(700, 1733, "odbierający 2 czerwone złote zwrócone przez urząd", "Zwrot pieniędzy"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 28 (#676-#700)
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
    if int(rec["nr_skanu"]) < 676:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part28.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part28.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part28.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 28: {total_tokens}/{total_tokens} (100%).")
