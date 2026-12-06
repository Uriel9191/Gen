#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 31 (skany #751-#775) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part31.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part30.json i main_data_j26_part31.json.
"""

import csv
import json
import re

with open("gen_data_j26_part30.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part31.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1732–1737")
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


# #751–#775
merge_or_add("Szymon", "Szankiewicz", "Szankiewicz, Szymon Szankiewicz", "Kraśnik", "burmistrz", [
    w(751, 1732, "burmistrz spłacający Jana Fijałkowicza z niwki Piaseckiej (20 zł)", "Kwitacja"),
    w(752, 1732, "burmistrz przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
    w(756, 1736, "burmistrz przy intromisji chałupy pod Sadem Szpitalnym", "Intromisja"),
    w(758, 1736, "burmistrz przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
])
merge_or_add("Maryanna", "Piaseczanka", "Piaseczanka, Maryanna de gente Piaseczonka", "Kraśnik", "żona Szymona Szankiewicza", [
    w(751, 1732, "spłacająca Jana Fijałkowicza z niwki Piaseckiej z mężem", "Kwitacja"),
])
merge_or_add("Jan", "Fijałkowski", "Fijałkowski, Jasiowi Fijałkowiczowi", "Kraśnik", "mieszczanin", [
    w(751, 1732, "kwitujący burmistrza Szankiewicza z odbioru 20 zł (znak krzyża)", "Kwitacja"),
])
merge_or_add("Stanisław", "Myśliwiec", "Myśliwiec, Stanisława Mysliwca, Stanisławowi Mysliwcowi", "Kraśnik (Przedmieście)", "mieszczanin / przedmieszczanin", [
    w(751, 1732, "wierzyciel skwitowany ze skasowanej karty przez Fijałkowicza", "Kwitacja"),
    w(752, 1732, "nabywca połowy niwki Szlacheckiej za 50 zł", "Intromisja"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyna Piotrowczyka, Augustyn", "Kraśnik", "mieszczanin", [
    w(751, 1732, "wnioskodawca inkwizycji przeciw Kępom o kradzież zboża", "Inkwizycja"),
    w(752, 1732, "protestujący po wysłuchaniu inkwizycji", "Protestacja"),
])
merge_or_add("Marcinowa", "Kępa", "Kępina, Marcinowa Kepina", "Kraśnik", "mieszczka", [
    w(751, 1732, "świadek zeznający o wynoszeniu worków zboża przez męża i syna", "Inkwizycja"),
])
merge_or_add("Józef", "Szymański", "Szymański, Jozef", "Kraśnik", "mieszczanin", [
    w(752, 1732, "sprzedawca połowy niwki Szlacheckiej za 50 zł", "Intromisja"),
])
merge_or_add("Agnieszka", "Powązkówna", "Powązkówna, Agnieszka de gente Powązowna?", "Kraśnik", "mieszczka", [
    w(752, 1732, "sprzedawczyni połowy niwki Szlacheckiej z mężem Józefem", "Intromisja"),
])
merge_or_add("Anna", "Tokarzówna", "Tokarzówna, Annie de gente Tokarzownie", "Kraśnik", "mieszczka", [
    w(752, 1732, "nabywczyni połowy niwki Szlacheckiej z mężem Stanisławem Myśliwcem", "Intromisja"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz", [
    w(752, 1732, "burmistrz przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
    w(756, 1736, "burmistrz przy intromisji chałupy pod Sadem Szpitalnym", "Intromisja"),
    w(758, 1736, "burmistrz przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(766, 1736, "burmistrz przy intromisji połowy niwki Łowczyckiej", "Intromisja"),
    w(768, 1737, "burmistrz przy intromisji ogródka za furtą miejską", "Intromisja"),
    w(773, 1737, "burmistrz przy intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Andrzey Zdybiowicz", "Kraśnik", "burmistrz", [
    w(752, 1732, "burmistrz przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
    w(756, 1736, "burmistrz przy intromisji chałupy pod Sadem Szpitalnym", "Intromisja"),
    w(758, 1736, "burmistrz przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(768, 1737, "burmistrz przy intromisji ogródka za furtą miejską", "Intromisja"),
    w(773, 1737, "burmistrz przy intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń, Mikołay Okun", "Kraśnik", "deputat Trybunału Zamojskiego", [
    w(752, 1732, "deputat obecny przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski", "Kraśnik", "pisarz miejski", [
    w(752, 1732, "pisarz przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
    w(756, 1736, "pisarz przy intromisji chałupy pod Sadem Szpitalnym", "Intromisja"),
    w(758, 1736, "pisarz przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(765, 1736, "pisarz przy oględzinach zmarłego parobka Michała", "Oględziny zmarłego"),
    w(766, 1736, "pisarz przy intromisji połowy niwki Łowczyckiej", "Intromisja"),
    w(773, 1737, "pisarz przy intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzeia Gawlika", "Kraśnik", "woźny / sługa miejski", [
    w(752, 1732, "sługa miejski przy intromisji połowy niwki Szlacheckiej", "Intromisja"),
    w(756, 1736, "woźny przy intromisji chałupy pod Sadem Szpitalnym", "Intromisja"),
    w(758, 1736, "woźny przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(766, 1736, "sługa miejski przy intromisji połowy niwki Łowczyckiej", "Intromisja"),
    w(773, 1737, "sługa miejski przy intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Adamowa", "Wilczyńska", "Wilczyńska, Adamową Wilczynską, Adamową Wilczynską Wdową", "Kraśnik", "wdowa", [
    w(752, 1732, "prosząca urząd o podział majątku między dzieci", "Dekret"),
    w(760, 1736, "aktorka przeciw Kazimierzowi Słomkowskiemu o sprzedanie kół i osi wozu", "Dekret"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński, Woyciecha", "Kraśnik", "syn Adamowej Wilczyńskiej", [
    w(752, 1732, "uczestnik podziału majątku po ojcu", "Dekret"),
])
merge_or_add("Antoni", "Wilczyński", "Wilczyński, Antoniego", "Kraśnik", "syn Adamowej Wilczyńskiej", [
    w(752, 1732, "uczestnik podziału majątku po ojcu", "Dekret"),
])
merge_or_add("Krzysztofowa", "Barankowicz", "Barankowiczowa, Krzysztofowej Barankowiczowej", "Kraśnik", "wdowa", [
    w(753, 1736, "aktorka nagrodzona 2 zł 24 gr w dokończeniu dekretu przeciw Garczyńskiej", "Dekret"),
])
merge_or_add("Janowa", "Garczyńska", "Garczyńska, Janowej Garczyńskiej", "Kraśnik", "mieszczka", [
    w(753, 1736, "skazana na zapłatę 2 zł 24 gr i zwrot chust Barankowiczowej", "Dekret"),
])
merge_or_add("Jan", "Jajczyk", "Jajczyk, Jan Jayczyk", "Kraśnik", "synowiec Antoniego Jajczyka", [
    w(753, 1736, "plenipotent protestujący w imieniu okaleczonego stryja", "Protestacja"),
])
merge_or_add("Jakub", "Bielecki", "Bielecki, Jakubowi Bieleckiemu", "Kraśnik", "młynarz grzebienny", [
    w(753, 1736, "pozwany przez Jana Jajczyka o niewypłacenie 11 zł cyrulikowi", "Protestacja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukaszem Wuycikiem, Łukasza Wuycika", "Kraśnik", "mieszczanin", [
    w(754, 1736, "aktor nagrodzony 8 zł za okaleczone świnie od Pawła Kudrela", "Dekret"),
    w(755, 1736, "aktor przeciw Pawłowi Kudrelowi o kradzież 3 ćwierci żyta", "Dekret"),
    w(765, 1736, "pozwany przez Wojciecha Grząbkę o sukmanę i zboże", "Dekret"),
])
merge_or_add("Paweł", "Kudrel", "Kudrel, Pawłem Kudrelem", "Kraśnik", "mieszczanin", [
    w(754, 1736, "skazany na 8 zł za świnie i podejrzany o kradzież żelaz płużnych", "Dekret"),
    w(755, 1736, "zobowiązany do przysięgi z dwoma sąsiadami o żelaza i żyto", "Dekret"),
])
merge_or_add("Stanisław", "Swiechowski", "Swiechowski, JMci Pana Swiechowskiego, Stanisławem Swiechowskim", "Kraśnik", "szlachcic / posesor", [
    w(754, 1736, "wnioskodawca rewizji śladów w domu Pawła Kudrela", "Wizja śledcza"),
    w(755, 1736, "aktor przeciw Pawłowi Kudrelowi o skradzione żelaza płużne", "Dekret"),
])
merge_or_add("Berko", "Markowicz", "Markowicz, Berkiem Markowiczem", "Kraśnik", "obywatel żydowski", [
    w(755, 1736, "aktor przeciw Benedyktowi Strzałkowskiemu o 2 talary bite za konia", "Dekret"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedyktem Strzałkowskim, Benedykta Strzałkowskiego", "Kraśnik", "mieszczanin", [
    w(755, 1736, "skazany na spłatę 16 zł Berkowi Markowiczowi w dwóch ratach", "Dekret"),
    w(756, 1736, "pozwany pod rygorem zagrabienia w dokończeniu dekretu", "Dekret"),
])
merge_or_add("Ozya", "Moszkowicz", "Moszkowicz, Ozyi Moskowicza, Ozyią Moskowiczem", "Kraśnik", "obywatel żydowski", [
    w(756, 1736, "właściciel winiarni przy Błoniu obok sprzedawanej chałupy", "Intromisja"),
    w(758, 1736, "instygator inkwizycji o skradziony stolik podczas pożaru miasta", "Inkwizycja"),
    w(760, 1736, "aktor z synem przeciw Janowi Cwiece o kradzież stolika i kół", "Dekret"),
])
merge_or_add("Katarzyna", "Boroniówna", "Boroniówna, Katarzyna de gente Boroniowna", "Kraśnik", "wdowa po Janie Chudziku", [
    w(756, 1736, "sprzedawczyni chałupy pod Sadem Szpitalnym za 75 zł", "Intromisja"),
])
merge_or_add("Jan", "Chudzik", "Chudzik, Jana Chudzika", "Kraśnik", "zmarły mieszczanin", [
    w(756, 1736, "zmarły mąż Katarzyny Boroniówny", "Intromisja"),
])
merge_or_add("Maciej", "Fruga", "Fruga, Mathyaszowi Frudze", "Kraśnik", "mieszczanin", [
    w(756, 1736, "nabywca chałupy pod Sadem Szpitalnym za 75 zł", "Intromisja"),
])
merge_or_add("Zofia", "Chruścielówna", "Chruścielówna, Zofii de gente Chruscielownie", "Kraśnik", "żona Macieja Frugi", [
    w(756, 1736, "nabywczyni chałupy pod Sadem Szpitalnym z mężem", "Intromisja"),
])
merge_or_add("Janowa", "Barankowiczowa", "Barankowiczowa, Janowey Barankowiczowey", "Kraśnik", "wdowa", [
    w(756, 1736, "właścicielka zastawionej jupy niebieskiej i spódnicy u Szapsy Lewkowicza", "Taksa zastawów"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Szapsy Lewkowicza", "Kraśnik", "obywatel żydowski", [
    w(756, 1736, "zastawnik szat wdowy Janowej Barankowiczowej", "Taksa zastawów"),
])
merge_or_add("Józefowa", "Wilkowa", "Wilkowa, Jozefowey Wilkowey Wdowy, Wilkowa Wdowa", "Kraśnik", "wdowa", [
    w(757, 1736, "właścicielka zastawionych koralików i kapika atłasowego", "Taksa zastawów"),
    w(768, 1737, "oskarżona w sprawie nocowania złodzieja Andrzeja Błażejowskiego", "Spór sądowy"),
    w(769, 1737, "zobowiązana do przysięgi i aresztu do piątku w sprawie kanaczka", "Dekret"),
])
merge_or_add("Majer", "Eliaszowicz", "Eliaszowicz, Majer Eliaszowicz", "Kraśnik", "obywatel żydowski", [
    w(757, 1736, "kwitujący brata Lewka i nabywający domostwo przy ul. Lubelskiej za 881 zł 15 gr", "Intromisja"),
])
merge_or_add("Cyprza", "Hendzlówna", "Hendzlówna, Cyprza Hendzlowna, Cyprza Hendzlowa", "Kraśnik", "obywatelka żydowska", [
    w(757, 1736, "nabywczyni domostwa przy ul. Lubelskiej z mężem Majerem Eliaszowiczem", "Intromisja"),
])
merge_or_add("Lewek", "Eliaszowicz", "Eliaszowicz, Lewkiem Eliaszowiczem", "Kraśnik", "obywatel żydowski", [
    w(757, 1736, "spłacający brata Majera z placu Baszkiewiczowskiego (800 zł)", "Kwitacja"),
])
merge_or_add("Mirla", "Markówna", "Markówna, Mirla Markowna", "Kraśnik", "obywatelka żydowska", [
    w(757, 1736, "żona Lewka Eliaszowicza w kwitacji brata Majera", "Kwitacja"),
])
merge_or_add("Toruchowa", "Toruch", "Toruchowa, Toruchowey Wdowy", "Kraśnik", "obywatelka / wdowa", [
    w(757, 1736, "wzmiankowana przy sprzedaży placu Baszkiewiczowskiego w 1735 r.", "Kwitacja"),
])
merge_or_add("Dawid", "Toruch", "Toruch, Dawida Toruchowicza", "Kraśnik", "obywatel / syn Toruchowej", [
    w(757, 1736, "wzmiankowany przy sprzedaży placu Baszkiewiczowskiego w 1735 r.", "Kwitacja"),
])
merge_or_add("Eliasz", "Pinkwasowicz", "Pinkwasowicz, Eliasza Pinkwasowicza Cyrulika", "Kraśnik", "cyrulik żydowski", [
    w(757, 1736, "sąsiad sprzedawanego domostwa przy ul. Lubelskiej blisko Rynku", "Intromisja"),
])
merge_or_add("Zelman", "Herckowicz", "Herckowicz, Zelman Herckowicz", "Kraśnik", "obywatel żydowski", [
    w(757, 1736, "sprzedawca domostwa przy ul. Lubelskiej za 500 zł + długi", "Intromisja"),
])
merge_or_add("Dawid", "Herckowicz", "Herckowicz, Dawidem Bratem Swym", "Kraśnik", "obywatel żydowski", [
    w(757, 1736, "współsprzedawca domostwa przy ul. Lubelskiej z bratem Zelmanem", "Intromisja"),
])
merge_or_add("Dobra", "Herckowiczówna", "Herckowiczówna, Dobrą", "Kraśnik", "obywatelka żydowska", [
    w(757, 1736, "siostra Zelmana Herckowicza przy sprzedaży domostwa", "Intromisja"),
])
merge_or_add("Sulka", "Herckowiczówna", "Herckowiczówna, Sulką", "Kraśnik", "obywatelka żydowska", [
    w(757, 1736, "siostra Zelmana Herckowicza przy sprzedaży domostwa", "Intromisja"),
])
merge_or_add("Cypra", "Herckowiczówna", "Herckowiczówna, Cyprą", "Kraśnik", "obywatelka żydowska", [
    w(757, 1736, "siostra Zelmana Herckowicza przy sprzedaży domostwa", "Intromisja"),
])
merge_or_add("Franciszek", "Kosiołta", "Kosiołta, Franciszek Kosiolto", "Kraśnik", "ławnik", [
    w(758, 1736, "ławnik przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(768, 1737, "ławnik przy intromisji ogródka za furtą miejską", "Intromisja"),
    w(773, 1737, "ławnik przy intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Józef", "Latoszowicz", "Latoszowicz, Jozef Latoszowicz", "Kraśnik", "ławnik", [
    w(758, 1736, "ławnik przy intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
    w(765, 1736, "ławnik przy oględzinach zmarłego parobka Michała", "Oględziny zmarłego"),
    w(766, 1736, "ławnik przy intromisji połowy niwki Łowczyckiej", "Intromisja"),
    w(768, 1737, "ławnik przy intromisji ogródka za furtą miejską", "Intromisja"),
])
merge_or_add("Maciej", "Wilczek", "Wilczek, Maciey Wilczek", "Kraśnik", "komornik", [
    w(758, 1736, "świadek zeznający o stoliku zabranym przez Jana Cwiekę", "Inkwizycja"),
])
merge_or_add("Jan", "Cwieka", "Cwieka, Jana Cwieki, Janem Cwieką, Jan Cwieka", "Kraśnik", "mieszczanin", [
    w(758, 1736, "wzmiankowany w zeznaniu o kradzieży stolika podczas pożaru", "Inkwizycja"),
    w(760, 1736, "pozwany przez Ozyię Moszkowicza o stolik i parę kół", "Dekret"),
    w(761, 1736, "skazany i apelujący do Samuela Wierzbowskiego", "Dekret"),
])
merge_or_add("Paweł", "Pastucha", "Pastucha, Paweł Pastucha", "Kraśnik", "młock / robotnik", [
    w(758, 1736, "młock u Macieja Wilczka wzmiankowany w inkwizycji", "Inkwizycja"),
])
merge_or_add("Szymon", "Szymon", "Szymon, z Szymonem", "Kraśnik", "parobek / towarzysz młocka", [
    w(758, 1736, "towarzysz Pawła Pastuchy w drodze do sadu podczas pożaru", "Inkwizycja"),
])
merge_or_add("Zelman", "Jelenkowicz", "Jelenkowicz, Zelmanem Jelenkowiczem", "Kraśnik", "obywatel żydowski", [
    w(758, 1736, "aktor przeciw Pilaszkiewiczowi i Ptasikowiczowi o krowę", "Spór sądowy"),
])
merge_or_add("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz, Kazimirzem Pilaszkiewiczem, Kazimirza Pilaszkiewicza", "Kraśnik", "mieszczanin", [
    w(758, 1736, "pozwany przez Zelmana Jelenkowicza o kradzież krowy", "Spór sądowy"),
    w(759, 1736, "skazany na chłostę i zastaw połowy niwki Pilaszkiewiczowskiej", "Dekret"),
])
merge_or_add("Tomasz", "Ptasikowicz", "Ptasikowicz, Thomaszem Ptasikowiczem, Thomaszowi Ptasikowiczowi", "Kraśnik", "mieszczanin", [
    w(758, 1736, "pozwany w sprawie krowy Zelmana Jelenkowicza", "Spór sądowy"),
    w(759, 1736, "skazany na zwrot krowy i kosztów w zamian za posesję połowy niwki", "Dekret"),
    w(760, 1736, "chroniony zakładem 6 grzywien przed zarzucaniem złodziejstwa", "Dekret"),
])
merge_or_add("Wojciech", "Czostkowicz", "Czostkowicz, Woyciech Czostkowicz", "Kraśnik", "mieszczanin", [
    w(759, 1736, "posiadacz staja od ogrodu na niwce Pilaszkiewiczowskiej za 26 zł", "Dekret"),
])
merge_or_add("Mateusz", "Pilaszkiewicz", "Pilaszkiewicz, Mathaeuszem Pilaszkiewiczem", "Kraśnik", "mieszczanin", [
    w(759, 1736, "właściciel drugiej połowy niwki Pilaszkiewiczowskiej", "Dekret"),
])
merge_or_add("Kazimierz", "Słomkowski", "Słomkowski, Kazimirzem Słomkowskim", "Kraśnik", "mieszczanin", [
    w(760, 1736, "pozwany przez Adamową Wilczyńską o sprzedanie kół i osi żołnierzom", "Dekret"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Woyciecha Zakowskiego", "Kraśnik", "kowal", [
    w(760, 1736, "wzmiankowany jako pan parobka Macieja", "Dekret"),
])
merge_or_add("Maciej", "Maciej", "Maciej, Maciejem Parobkiem", "Kraśnik", "parobek u kowala Wojciecha Żakowskiego", [
    w(760, 1736, "parobek Wojciecha Żakowskiego powołany jako świadek w sprawie o wóz", "Dekret"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk, Jana Slosarczyka, Jan Slosarczyk", "Kraśnik", "zmarły ślusarz / mieszczanin", [
    w(761, 1736, "wzmiankowany jako rzekomy sprzedawca stolika Janowi Cwiece", "Dekret"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuela Wierzbowskiego Miecznika Żytomierskiego", "Zamość / Żytomierz", "miecznik żytomierski / ekonom generalny", [
    w(761, 1736, "odbiorca apelacji Jana Cwieki", "Apelacja"),
])
merge_or_add("Janowa", "Małborska", "Małborska, Janowey Małborskiey Wdowy", "Kraśnik", "wdowa", [
    w(761, 1736, "właścicielka niebieskiego kontusza wycenionego na 12 zł", "Taksa zastawów"),
])
merge_or_add("Jakub", "Izkowicz", "Izkowicz, Izkowicza?", "Kraśnik", "obywatel żydowski", [
    w(761, 1736, "zastawnik kontusza Janowej Małborskiej", "Taksa zastawów"),
])
merge_or_add("Jan", "Garczyński", "Garczyński, Janem Garczynskim, Jan Garczyński", "Kraśnik", "mieszczanin", [
    w(761, 1736, "aktor z żoną przeciw Krzysztofowej Nowaczkowej o klacz", "Dylacja"),
    w(763, 1736, "aktor przeciw Krzysztofowej Nowaczkowej o kobyłę po Bartoszku", "Spór sądowy"),
    w(764, 1736, "aktor nagrodzony 3 zł od Krzysztofowej Nowaczkowej", "Dekret"),
])
merge_or_add("Krzysztofowa", "Nowaczkowa", "Nowaczkowa, Krzysztofową Nowaczkową, Krzysztofowey Nowaczkowey, Krzysztofowa Nowaczkowa", "Kraśnik", "wdowa po Krzysztofie Nowaczku", [
    w(761, 1736, "pozwana przez Jana Garczyńskiego o klacz", "Dylacja"),
    w(763, 1736, "instygatorka inkwizycji o kobyłę po Bartoszku i Nowaczku", "Inkwizycja"),
    w(764, 1736, "skazana na 3 zł Garczyńskim i spłatę Żyda Eliasza", "Dekret"),
])
merge_or_add("Kazimierz", "Łyszczak", "Łyszczak, Kazimirz Łyszak", "Kraśnik", "mieszczanin", [
    w(761, 1736, "świadek ugody u Symy Żydówki", "Dylacja"),
    w(763, 1736, "1. świadek rozmowy z Krzysztofem Nowaczkiem o parze szkap", "Inkwizycja"),
])
merge_or_add("Tomasz", "Młynarczyk", "Młynarczyk, Tomasz Młynarczyk", "Kraśnik", "mieszczanin", [
    w(761, 1736, "świadek ugody u Symy Żydówki", "Dylacja"),
    w(763, 1736, "2. świadek biesiady u Symy z Bartoszkiem i Nowaczkiem", "Inkwizycja"),
])
merge_or_add("Naftali", "Lejzorowicz", "Lejzorowicz, Nawtoli Zięcia Majerowego, Nawtolemu Leyzorowiczowi", "Kraśnik", "obywatel żydowski", [
    w(762, 1736, "aktor przeciw Antoniemu Gajczykowi i wierzyciel Antoniego Szulcińskiego", "Dekret"),
])
merge_or_add("Antoni", "Gajczyk", "Gajczyk, Antonim Gayczykiem", "Kraśnik", "mieszczanin", [
    w(762, 1736, "pozwany przez Naftalego Lejzorowicza o 5 zł z prowizją", "Dekret"),
])
merge_or_add("Antoni", "Szulciński", "Szulciński, Antoni Szulcinski, Szulcinski", "Kraśnik", "mieszczanin", [
    w(762, 1736, "przyznający dług 22 zł 15 gr Naftalemu Lejzorowiczowi", "Obligacja długu"),
    w(763, 1736, "zobowiązany w razie niewypłaty do aresztu i 2 grzywien sądowi", "Obligacja długu"),
])
merge_or_add("Krzysztof", "Nowaczek", "Nowaczek, Krzysztofem Nowaczkiem", "Kraśnik", "zmarły mieszczanin", [
    w(763, 1736, "zmarły mąż Krzysztofowej Nowaczkowej", "Inkwizycja"),
])
merge_or_add("Sebastyan", "Bartoszek", "Bartoszek, Sebastyan Bartoszek", "Kraśnik", "zmarły mieszczanin", [
    w(763, 1736, "zmarły pierwszy mąż żony Jana Garczyńskiego", "Inkwizycja"),
])
merge_or_add("Jan", "Czelej", "Czelej, Jan Czeley", "Kraśnik", "mieszczanin", [
    w(763, 1736, "3. świadek zeznający o bitych talarach od Bartoszka", "Inkwizycja"),
])
merge_or_add("Eliasz", "Moszkowicz", "Moszkowicz, Eliasza Moskowicza", "Kraśnik", "obywatel żydowski", [
    w(764, 1736, "zastawnik niebieskiego kontusza Michała Grymuzy (13 zł)", "Taksa zastawów"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michała Grymuzy, Michał Grymuza", "Kraśnik", "mistrz szewski / mieszczanin", [
    w(764, 1736, "właściciel kontusza zastawionego od 3 lat u Eliasza Moszkowicza", "Taksa zastawów"),
    w(766, 1736, "sprzedawca połowy niwki Łowczyckiej za 90 zł", "Intromisja"),
])
merge_or_add("Wojciech", "Grząbka", "Grząbka, Woyciech Grząbka, Woyciechowi Grząbce", "Kraśnik", "mieszczanin", [
    w(764, 1736, "płacący 5 zł za wieprzka zabitego za dwie pobite świnie", "Taksa szkody"),
    w(765, 1736, "aktor z żoną przeciw Łukaszowi Wójcikowi o sukmanę i zboże", "Dekret"),
])
merge_or_add("Walek", "Walek", "Walek, Nieboszczykowi Walkowi", "Kraśnik", "zmarły pierwszy mąż żony Grząbki", [
    w(765, 1736, "zmarły pierwszy mąż aktorki w sprawie o sukmanę", "Dekret"),
])
merge_or_add("Paweł", "Biegaj", "Biegaj, Pawła Biegaja", "Kraśnik", "mieszczanin", [
    w(765, 1736, "pan zamarzniętego w lesie parobka Michała", "Oględziny zmarłego"),
])
merge_or_add("Michał", "Michał", "Michał, Zmarłego Michała parobka", "Kraśnik", "parobek u Pawła Biegaja", [
    w(765, 1736, "parobek zmarły z zimna, przywieziony na saniach przed stodołę Czelcia", "Oględziny zmarłego"),
])
merge_or_add("Krzysztof", "Czelec", "Czelec, Krzysztofa Czelcia", "Kraśnik", "mieszczanin", [
    w(765, 1736, "zgłaszający sanie ze zmarłym parobkiem przed wrotami stodoły", "Oględziny zmarłego"),
])
merge_or_add("Tomasz", "Czelej", "Czelej, Tomasz Czeley", "Kraśnik", "mieszczanin", [
    w(766, 1736, "świadek oblekający zmarłego parobka Michała w koszulę", "Oględziny zmarłego"),
])
merge_or_add("Stanisław", "Pyzik", "Pyzik, Stanisław Pyzik", "Kraśnik", "mieszczanin", [
    w(766, 1736, "świadek oblekający zmarłego parobka Michała w koszulę", "Oględziny zmarłego"),
])
merge_or_add("Jadwiga", "Gizińszczanka", "Gizińszczanka, Jadwiga Gizinszczanka", "Kraśnik", "żona Michała Grymuzy", [
    w(766, 1736, "sprzedawczyni połowy niwki Łowczyckiej z mężem", "Intromisja"),
])
merge_or_add("Szymon", "Bania", "Bania, Szymonowi Bani z Budzynia", "Budzyń", "mieszkaniec Budzynia", [
    w(766, 1736, "nabywca połowy niwki Łowczyckiej na Podlesiu za 90 zł", "Intromisja"),
])
merge_or_add("Jadwiga", "Grzędzanka", "Grzędzanka, Jadwidze Grzędzonce", "Budzyń", "żona Szymona Bani", [
    w(766, 1736, "nabywczyni połowy niwki Łowczyckiej z mężem", "Intromisja"),
])
merge_or_add("Andrzej", "Pilaszkiewicz", "Pilaszkiewicz, Antoniego Pilaszkiewicza", "Kraśnik (Podlesie)", "mieszczanin", [
    w(766, 1736, "sąsiad połowy niwki Łowczyckiej na Podlesiu", "Intromisja"),
])
merge_or_add("Adam", "Posoniacki", "Posoniacki, Adam Possoniacki", "Kraśnik", "starszy cechmistrz szewski", [
    w(767, 1737, "starszy cechmistrz protestujący przeciw Piotrowi Poskowiczowi", "Protestacja"),
])
merge_or_add("Stanisław", "Kidacki", "Kidacki, Stanisław Kidacki", "Kraśnik", "młodszy cechmistrz szewski", [
    w(767, 1737, "młodszy cechmistrz protestujący przeciw Piotrowi Poskowiczowi", "Protestacja"),
])
merge_or_add("Piotr", "Poskowicz", "Poskowicz, Piotrowi Poskowiczowi, Piotra Poskowicza", "Kraśnik", "szewc / mieszczanin", [
    w(767, 1737, "pozwany przez cechmistrzów o niewypłacenie kary cechowej", "Protestacja"),
    w(768, 1737, "reprotestujący przeciw cechmistrzom o zabranie gradu", "Reprotestacja"),
])
merge_or_add("Grzegorz", "Ryszkiewicz", "Ryszkiewicz, Grzegorza Ryszkiewicza", "Kraśnik (Podlesie)", "mieszczanin", [
    w(767, 1737, "sąsiad opuszczonego ogródka za furtą miejską ku Podlesiu", "Intromisja"),
])
merge_or_add("Jan", "Borzechowski", "Borzechowski, Jana Borzechowskiego", "Kraśnik (Podlesie)", "mieszczanin", [
    w(767, 1737, "właściciel chałupy graniczącej z ogródkiem za furtą miejską", "Intromisja"),
])
merge_or_add("Mateusz", "Latoszowicz", "Latoszowicz, Mathyaszowi Latoszowiczowi", "Kraśnik", "mieszczanin", [
    w(768, 1737, "nabywca opuszczonego ogródka z sadkiem pod warunkiem płacenia podatków", "Intromisja"),
])
merge_or_add("Katarzyna", "Piechowiczówna", "Piechowiczówna, Katarzynie de gente Piechowiczownie", "Kraśnik", "żona Mateusza Latoszowicza", [
    w(768, 1737, "nabywczyni opuszczonego ogródka z mężem", "Intromisja"),
])
merge_or_add("Andrzej", "Błażejowski", "Błażejowski, Andrzejem Błazejowskim, Ich Mciow Panstwa Błazejowskich", "Kraśnik / okolice", "szlachcic", [
    w(768, 1737, "aktor przeciw okradzionemu przez parobka mieniu i wdowom", "Spór sądowy"),
    w(769, 1737, "aktor w dekrecie z Józefową Wilkową o kanaczek", "Dekret"),
])
merge_or_add("Lejbuś", "Boruchowicz", "Boruchowicz, Leybusiem Boruchowiczem", "Kraśnik", "obywatel żydowski", [
    w(769, 1737, "aktor przeciw Grzegorzowi Kępce o 7 spustów gorzałki i 2 korce pszenicy", "Dylacja"),
    w(770, 1737, "aktor nagrodzony 15 zł w 3 ratach od Grzegorza Kępki", "Dekret"),
])
merge_or_add("Grzegorz", "Kępka", "Kępka, Grzegorzem Kepką, Grzegorzem Kępką", "Kraśnik", "mieszczanin", [
    w(769, 1737, "pozwany w dylacji przez Lejbusia Boruchowicza", "Dylacja"),
    w(770, 1737, "skazany na spłatę 15 zł w 3 ratach za 4 spusty gorzałki", "Dekret"),
])
merge_or_add("Jan", "Rodzenek", "Rodzenek, Jan Rodzenek", "Kraśnik", "mieszczanin", [
    w(769, 1737, "świadek porachunku Boruchowicza z Kępką", "Dylacja"),
])
merge_or_add("Józef", "Godowski", "Godowski, Jozefa Godowskiego, Jozefowi Godowskiemu", "Kraśnik", "sławetny / mieszczanin", [
    w(770, 1737, "zgłaszający pretensje o 5 świń i baniaki przeciw Młynarskiemu i Kępie", "Pretensje i protestacje"),
    w(771, 1737, "zgłaszający kradzież grochu i rzeczy od Augustyna Pasieckiego", "Ugoda"),
    w(772, 1737, "aktor nagrodzony 14 zł w dekrecie przeciw Młynarskiemu", "Dekret"),
    w(773, 1737, "współwierzyciel objęty intromisją niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Dominik", "Młynarski", "Młynarski, Dominikowi Młynarczykowi, Dominika Młynarskiego, Dominikowi Młynarskiemu", "Kraśnik", "mieszczanin / młynarz", [
    w(770, 1737, "pozwany o świnie i warzywa z komornikiem Maryaszem Kępą", "Pretensje i protestacje"),
    w(771, 1737, "wzmiankowany w zeznaniu pasierba Kępy o dzieleniu się mięsem", "Inkwizycja"),
    w(772, 1737, "skazany na spłatę 22 zł powodom i otrzymujący niwkę Kępy", "Dekret"),
    w(773, 1737, "obejmujący intromisją niwkę Cwiklińską za 35 zł", "Intromisja"),
])
merge_or_add("Maryasz", "Kępa", "Kępa, Maryaszowi Kepie, Maryasza Kępy", "Kraśnik", "komornik u Dominika Młynarskiego", [
    w(770, 1737, "pozwany o kradzież świń, wieprzków i warzyw", "Pretensje i protestacje"),
    w(771, 1737, "ojczym obciążony zeznaniem pasierba pod rózgami", "Inkwizycja"),
    w(772, 1737, "pozwany tracący niwkę w intromisję za długi", "Dekret"),
    w(773, 1737, "dawny posiadacz 3 staj na niwce Cwiklińskiej", "Intromisja"),
])
merge_or_add("Adam", "Posoniak", "Posoniak, Adama Possoniaka, Adamowi Possoniakowi", "Kraśnik", "mieszczanin", [
    w(770, 1737, "zgłaszający pretensje o 3 wieprzki przeciw Kępie i Młynarskiemu", "Pretensje i protestacje"),
    w(771, 1737, "aktor przeciw Maryaszowi Kępie i Dominikowi Młynarskiemu", "Inkwizycja"),
    w(772, 1737, "aktor nagrodzony 4 zł za dwoje prosiąt", "Dekret"),
    w(773, 1737, "współwierzyciel objęty intromisją niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Franciszek", "Poskowicz", "Poskowicz, Franciszkowi Poskowiczowi", "Kraśnik", "mieszczanin", [
    w(770, 1737, "zgłaszający wybrane warzywo z dołu", "Pretensje i protestacje"),
    w(771, 1737, "wzmiankowany w zeznaniu pasierba Kępy", "Inkwizycja"),
    w(774, 1737, "pozwany z Kazimierzem Barankowiczem o zabranie poduszek Żydowi", "Protestacja"),
])
merge_or_add("Grzegorz", "Barankowicz", "Barankowicz, Grzegorz Barankowicz", "Kraśnik", "mieszczanin", [
    w(770, 1737, "zgłaszający stratę w sporze przeciw Kępie i Młynarskiemu", "Pretensje i protestacje"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimirzowi Barankowiczowi", "Kraśnik", "mieszczanin", [
    w(770, 1737, "zgłaszający wybrane warzywo z dołu", "Pretensje i protestacje"),
    w(774, 1737, "pozwany przez Berka Moszkowicza o bezprawne zabranie 2 poduszek", "Protestacja"),
])
merge_or_add("Janowa", "Barankowicz", "Barankowiczowa, Janowey Barankowiczowey", "Kraśnik", "wdowa", [
    w(770, 1737, "zgłaszająca zabraną świnię", "Pretensje i protestacje"),
    w(771, 1737, "aktorka przeciw Maryaszowi Kępie i Dominikowi Młynarskiemu", "Inkwizycja"),
    w(772, 1737, "aktorka nagrodzona 4 zł za świnię", "Dekret"),
    w(773, 1737, "współwierzycielka objęta intromisją niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Maryanna", "Młynarska", "Młynarska, Maryanna, Maryannie Małżonce iego", "Kraśnik", "żona Dominika Młynarskiego", [
    w(773, 1737, "współwierzycielka z mężem w intromisji niwki Cwiklińskiej", "Intromisja"),
])
merge_or_add("Augustyn", "Pasiecki", "Pasiecki, Augustynowi Pasieckiemu", "Kraśnik / Pasieka", "mieszczanin / przedmieszczanin", [
    w(771, 1737, "pozwany o kradzież 70 snopów grochu i odzieży Godowskiego", "Ugoda"),
])
merge_or_add("Jan", "Jazdzyk", "Jazdzyk, Jana Jazdyka", "Kraśnik", "mieszczanin", [
    w(772, 1737, "sąsiad niwki Cwiklińskiej za Starym Zamczyskiem", "Intromisja"),
])
merge_or_add("Michał", "Kępa", "Kępa, Michała Kępy", "Kraśnik", "mieszczanin", [
    w(772, 1737, "sąsiad niwki Cwiklińskiej za Starym Zamczyskiem", "Intromisja"),
    w(773, 1737, "sąsiad niwki Cwiklińskiej w intromisji", "Intromisja"),
])
merge_or_add("Adamowa", "Głowacka", "Głowacka, Adamowa Głowacka", "Kraśnik", "mieszczka", [
    w(772, 1737, "sąsiadka pierwszego staja na niwce Cwiklińskiej", "Intromisja"),
    w(773, 1737, "posiadaczka pierwszego staja od ścieżki na niwce Cwiklińskiej", "Intromisja"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Grzegorza Pilaszkiewicza", "Kraśnik", "szafarz regestrowy przysięgły miejski", [
    w(773, 1737, "aktor przeciw Antoniemu Pilaszkiewiczowi o wyderkaf 100 zł", "Dekret"),
    w(774, 1737, "aktor w dokończeniu dekretu o wyderkaf z niwy Ptasińskiej", "Dekret"),
])
merge_or_add("Antoni", "Pilaszkiewicz", "Pilaszkiewicz, Antonim Pilaszkiewiczem, Antoniego Pilaszkiewicza", "Kraśnik", "młodzian / syn wójta Wawrzyńca", [
    w(773, 1737, "pozwany o przykładanie się do wyderkafu z niwy Ptasińskiej", "Dekret"),
    w(774, 1737, "uwolniony dekretem od obowiązku dokładania się do wyderkafu", "Dekret"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzynca Pilaszkiewicza", "Kraśnik", "zmarły wójt kraśnicki", [
    w(773, 1737, "zmarły ojciec Antoniego Pilaszkiewicza płacący wyderkaf", "Dekret"),
])
merge_or_add("Szymon", "Kuna", "Kuna, Szymona Kuny?", "Kraśnik", "mieszczanin", [
    w(774, 1737, "dawny sprzedawca trzeciej części niwki za 86 zł", "Dekret"),
])
merge_or_add("Piotr", "Dzierski", "Dzierski, Piotra Dzierskiego?", "Kraśnik", "mieszczanin", [
    w(774, 1737, "dawny sprzedawca niwki Ptasińskiej za 270 zł", "Dekret"),
])
merge_or_add("Berek", "Moszkowicz", "Moszkowicz, Berek Moskowicz, Berka Moszkowicza", "Kraśnik", "obywatel żydowski", [
    w(774, 1737, "protestujący przeciw Barankowiczowi i Poskowiczowi o poduszki", "Protestacja"),
    w(775, 1737, "dokończenie protestacji o rąbki i chustkę", "Protestacja"),
])
merge_or_add("Jan", "Fissier", "Fissier, Jana Fissiera Kotlarza", "Kraśnik", "kotlarz", [
    w(775, 1737, "pozwany przez Adamową Poskowiczową o zadanie czarostwa", "Proces o czary"),
])
merge_or_add("Jan", "Skrzypek", "Skrzypek, Jan Skrzypek ze Wsi Rzeczyce Xiężey", "Rzeczyca Księża", "pracowity ze wsi Rzeczycy Księżej / muzyk", [
    w(775, 1737, "1. świadek rozmowy z Fissierem w kościele o zaczarowanej krowie", "Inkwizycja"),
])
merge_or_add("Michał", "Mazurek", "Mazurek, Michałem Mazurkiem", "Kraśnik / Rzeczyca Księża", "świadek", [
    w(775, 1737, "świadek potwierdzający słowa Skrzypka i Fissiera", "Inkwizycja"),
])
merge_or_add("Adamowa", "Poskowiczowa", "Poskowiczowa, Adamową Poskowiczową Wdową", "Kraśnik", "wdowa / komornica u Fissiera", [
    w(775, 1737, "aktorka przeciw Janowi Fissierowi o zadanie czarostwa", "Proces o czary"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 31 (#751-#775)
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
    if int(rec["nr_skanu"]) < 751:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part31.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part31.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part31.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 31: {total_tokens}/{total_tokens} (100%).")
