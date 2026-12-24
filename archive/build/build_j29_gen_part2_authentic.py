#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 (skany #1-#50) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part1.json z wpisami ze skanów #26-#50,
tworzy gen_data_j29_part2.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part2.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {}
by_name_loose = {}
for p in gen_data:
    by_key[(p["imie"], p["nazwisko"], p["miejsce"])] = p
    by_name_loose[(p["imie"].lower(), p["nazwisko"].lower())] = p


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko, miejsce)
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1717")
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


# #26–#27
merge_or_add("Jan", "Kempa", "Kempa, Jan Kempa", "Kraśnik", "mieszczanin, nabywca", [
    w(26, 1715, "nabywca roli Piaskowej z żoną Anną Sędzikówną?", "Sprzedaż roli"),
    w(39, 1716, "nabywca działki po Piaseckich (120 zł) i kwitowany z 15 zł", "Sprawa spadkowa / Kwitacja"),
    w(40, 1716, "odbiorca intromisji działki po Piaseckich", "Kwitacja"),
])
merge_or_add("Anna", "Sędzikówna", "Sędzikówna, Anna Sędzikówna", "Kraśnik", "żona Jana Kempy", [
    w(26, 1715, "współnabywczyni roli Piaskowej", "Sprzedaż roli"),
])
merge_or_add("Józef", "Macała", "Macała, Józef Macała", "Kraśnik", "przedmieszczanin", [
    w(26, 1712, "sprzedający ogród Gawrzyłowska starszym Bractwa Żydowskiego", "Sprzedaż gruntu"),
])
merge_or_add("Elżbieta", "Balcerówna", "Balcerówna, Elżbieta Balcerówna", "Kraśnik", "żona Józefa Macały", [
    w(26, 1712, "współsprzedająca ogród Gawrzyłowska", "Sprzedaż gruntu"),
])
merge_or_add("Szyszka", "Szyszka", "Szyszka", "Kraśnik", "właściciel ogrodu na Podlesiu", [
    w(26, 1712, "właściciel sąsiedniego ogrodu", "Sprzedaż gruntu"),
])
merge_or_add("Pinkus", "Dawidowicz", "Dawidowicz, Pinkus Dawidowic, Pinkus Dawidowicz", "Kraśnik", "arendarz, starszy bractwa żydowskiego", [
    w(26, 1712, "starszy bractwa żydowskiego nabywający ogród Gawrzyłowska", "Sprzedaż gruntu"),
    w(29, 1715, "arendarz obejmujący chałupę po Jakubie Kłopotku za 520 zł", "Zastaw"),
    w(35, 1716, "wierzyciel Ignacego Śmigielskiego na 12 zł 18 gr", "Testament"),
])
merge_or_add("Lejzor", "Markowic", "Markowic, Lejzor Markowic", "Kraśnik", "starszy bractwa żydowskiego (Żyd)", [
    w(26, 1712, "starszy bractwa żydowskiego nabywający ogród Gawrzyłowska", "Sprzedaż gruntu"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "podwójci kraśnicki", [
    w(26, 1712, "podwójci deputowany do intromisji ogrodu", "Sprzedaż gruntu"),
    w(28, 1715, "podwójci przy sprzedaży roli przez Zysków", "Sprzedaż roli"),
    w(29, 1715, "podwójci przy taksie domu po Soleckim", "Taksa nieruchomości"),
    w(30, 1715, "podwójci zjeżdżający w sprawie domu Waldowskiego", "Sprawa opiekuńcza"),
    w(34, 1715, "obecny przy taksie zastawu Rotermantowej", "Taksa zastawu"),
    w(40, 1716, "podwójci przy kwitacji i sprzedaży chałupy Piaseckich", "Sprzedaż nieruchomości"),
    w(49, 1717, "podwójci szacujący spalony dom po Józefie Eliaszowicu", "Taksa domu"),
])
merge_or_add("Franciszek", "Brodowicz", "Brodowicz, Franciszek Brodowicz", "Kraśnik", "ławnik kraśnicki", [
    w(26, 1712, "ławnik deputowany do intromisji ogrodu", "Sprzedaż gruntu"),
    w(27, 1715, "ławnik przy intromisji chałupy na Targowisku", "Sprzedaż chałupy"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kacper Frankiewicz", "Kraśnik", "pisarz miejski", [
    w(26, 1712, "pisarz przy intromisji ogrodu", "Sprzedaż gruntu"),
    w(27, 1715, "pisarz przy intromisji chałupy na Targowisku", "Sprzedaż chałupy"),
    w(29, 1715, "pisarz przy taksie domu po Soleckim", "Taksa nieruchomości"),
    w(30, 1715, "pisarz przy sprawie domu Waldowskiego", "Sprawa opiekuńcza"),
    w(40, 1716, "pisarz przy kwitacji i sprzedaży chałupy Piaseckich", "Sprzedaż nieruchomości"),
    w(50, 1717, "pisarz przy sprzedaży roli przez Katarzynę Kempinową", "Sprzedaż roli"),
])
merge_or_add("Agnieszka", "Wdowa (z fol. 11r)", "Agnieszka", "Kraśnik", "wdowa", [
    w(26, 1715, "sprzedająca chałupkę nad Skałą ku Targowisku", "Sprzedaż chałupy"),
])
merge_or_add("Stanisław", "Grymuza", "Grymuza, Stanisław Grymuza", "Kraśnik", "sąsiad, opiekun", [
    w(26, 1715, "obecny przy sprzedaży chałupki wdowy Agnieszki", "Sprzedaż chałupy"),
])
merge_or_add("Stanisław", "Kędzierski", "Kędzierski, Stanisław Kędzierski", "Kraśnik", "przedmieszczanin, nabywca", [
    w(27, 1715, "nabywca chałupki na Targowisku za 44 zł", "Sprzedaż chałupy"),
])
merge_or_add("Zofia", "Kędzierska", "Kędzierska, Zofia Kędzierska", "Kraśnik", "żona Stanisława", [
    w(27, 1715, "współnabywczyni chałupki na Targowisku za 44 zł", "Sprzedaż chałupy"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimierz Barankowicz", "Kraśnik", "podwójci", [
    w(27, 1715, "deputowany do intromisji chałupki Kędzierskich", "Sprzedaż chałupy"),
])
merge_or_add("Katarzyna", "Bogutowa", "Bogutowa, Katarzyna Bogutowa", "Kraśnik / Podlesie", "wdowa po Grzegorzu Bogucie", [
    w(27, 1715, "sprzedająca chałupę z ogrodem na Podlesiu za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Grzegorz", "Boguta", "Boguta, Grzegorz Boguta", "Kraśnik", "nieboszczyk", [
    w(27, 1715, "zmarły mąż Katarzyny Bogutowej", "Sprzedaż chałupy"),
])
merge_or_add("Jan", "Boguta", "Boguta, Jan Boguta", "Kraśnik / Podlesie", "syn Grzegorza i Katarzyny", [
    w(27, 1715, "współsprzedający chałupę z ogrodem za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Jędrzej", "Boguta", "Boguta, Jędrzej Boguta", "Kraśnik / Podlesie", "nabywca, brat Kazimierza", [
    w(27, 1715, "nabywca chałupy z ogrodem na Podlesiu za 20 zł", "Sprzedaż chałupy"),
    w(36, 1716, "brat Kazimierza Boguty ze spłatą 30 zł", "Sprzedaż roli"),
])
merge_or_add("Jadwiga", "Bogutowa", "Bogutowa, Jadwiga Kędzierska, Jadwiga Bogutowa", "Kraśnik / Podlesie", "żona Jędrzeja Boguty", [
    w(27, 1715, "współnabywczyni chałupy z ogrodem za 20 zł", "Sprzedaż chałupy"),
])
merge_or_add("Tomasz", "Kempa", "Kempa, Tomasz Kempa", "Kraśnik / Podlesie", "nieboszczyk, sąsiad", [
    w(27, 1715, "właściciel sąsiedniego ogrodu na Podlesiu", "Sprzedaż chałupy"),
    w(50, 1717, "zmarły mąż Katarzyny Kempinowej", "Sprzedaż roli"),
])
merge_or_add("Gawrzyłowski", "Gawrzyłowski", "Gawrzyłowski", "Kraśnik / Podlesie", "właściciel ogrodu", [
    w(27, 1715, "właściciel sąsiedniego ogrodu na Podlesiu", "Sprzedaż chałupy"),
])

# #28–#30
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik / Piaski", "przedmieszczanin, świadek", [
    w(28, 1715, "strona i nabywca pół kwatery roli Gębczanowskiej za 50 zł", "Sprzedaż roli"),
    w(50, 1717, "1. świadek w śledztwie Józefa Wilka o kontrybucję 1716 r.", "Śledztwo podatkowe"),
])
merge_or_add("Zofia", "Twarogówna", "Twarogówna, Zofia Twarogówna", "Kraśnik / Piaski", "żona Jakuba Zyski", [
    w(28, 1715, "współuczestniczka aktu sprzedaży roli na Piaskach", "Sprzedaż roli"),
])
merge_or_add("Marianna", "Rzędzikowska", "Rzędzikowska, Marianna Piotrowczykówna, Marianna Rzędzikowska", "Kraśnik / Piaski", "chora, sprzedająca", [
    w(28, 1715, "sprzedająca swoją część roli Gębczanowskiej za 50 zł", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Rzędzikowski", "Rzędzikowski, Stanisław Rzędzikowski", "Kraśnik / Piaski", "nieboszczyk", [
    w(28, 1715, "ojciec/mąż w akcie sprzedaży roli na Piaskach", "Sprzedaż roli"),
])
merge_or_add("Jakub", "Szyszka", "Szyszka, Jakub Szyszka", "Kraśnik / Piaski", "wójt kraśnicki", [
    w(28, 1715, "wójt przy akcie Marianny Rzędzikowskiej", "Sprzedaż roli"),
    w(45, 1717, "wójt z Przedmieścia Piasku ręczący za Stanisława Zdebika", "Poręczenie"),
])
merge_or_add("Kazimierz", "Bartoszek", "Bartoszek, Kazimierz Bartoszek", "Kraśnik / Piaski", "nieboszczyk, sąsiad", [
    w(28, 1715, "właściciel sąsiedniej miedzy na Piaskach", "Sprzedaż roli"),
])
merge_or_add("Agnieszka", "Zyskowa", "Zyskowa, Agnieszka Zyskowa", "Kraśnik / Piaski", "żona Jakuba Zyski", [
    w(28, 1715, "współnabywczyni pół kwatery roli za 50 zł", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Wiatrak", "Wiatrak, Stanisław Wiatrak", "Kraśnik", "mieszczanin", [
    w(28, 1715, "wnioskujący o rewizję szkód bydła w życie", "Rewizja szkód"),
])
merge_or_add("Szymon", "Rojkowic", "Rojkowic, Szymon Rojkowic", "Kraśnik", "wierzyciel (Żyd)", [
    w(29, 1715, "wnioskujący o taksę chałupy po Soleckim (280 zł)", "Taksa nieruchomości"),
])
merge_or_add("Marianna", "Rojkowicowa", "Rojkowicowa, Marianna Rojkowicowa", "Kraśnik", "żona Szymona Rojkowica (Żydówka)", [
    w(29, 1715, "współwnioskująca o taksę chałupy po Soleckim", "Taksa nieruchomości"),
])
merge_or_add("Jan", "Szyszka", "Szyszka, Jan Szyszka", "Kraśnik", "burmistrz / wójt", [
    w(29, 1715, "burmistrz przy taksie chałupy po Soleckim", "Taksa nieruchomości"),
    w(34, 1715, "obecny przy taksie zastawu Rotermantowej", "Taksa zastawu"),
])
merge_or_add("Stanisław", "Zwierzchowski", "Zwierzchowski, Stanisław Zwierzchowski", "Kraśnik / Góry", "sąsiad, taksator", [
    w(29, 1715, "taksator chałupy po Soleckim na Górach", "Taksa nieruchomości"),
])
merge_or_add("Solecki", "Solecki", "Solecki", "Kraśnik / Góry", "nieboszczyk, burmistrz kraśnicki", [
    w(29, 1715, "zmarły burmistrz, po którym pozostała chałupa na Górach", "Taksa nieruchomości"),
])
merge_or_add("Kazimierz", "Solecki", "Solecki, Kazimierz Solecki", "Kraśnik / Góry", "syn burmistrza", [
    w(29, 1715, "obecny przy taksie chałupy po Soleckim (60 zł)", "Taksa nieruchomości"),
])
merge_or_add("Jakub", "Kłopotek", "Kłopotek, Jakub Kłopotek", "Kraśnik", "nieboszczyk", [
    w(29, 1715, "zmarły, po którym chałupę objął Pinkus Dawidowic za 520 zł", "Zastaw"),
])
merge_or_add("Jędrzej", "Młynarczyk", "Młynarczyk, Jędrzej Młynarczyk", "Wieś Wyżnica", "pracowity", [
    w(29, 1715, "powód w sprawie przysięgi żydowskiej Abrama Zelowica", "Przysięga żydowska"),
])
merge_or_add("Abram", "Zelowicz", "Zelowicz, Abram Zelowicz", "Kraśnik", "kupiec (Żyd)", [
    w(29, 1715, "składający przysięgę w Bóżnicy Kraśnickiej", "Przysięga żydowska"),
    w(30, 1715, "dokończenie roty przysięgi w Bóżnicy", "Przysięga żydowska"),
])
merge_or_add("Stanisław", "Rejzner", "Rejzner, Stanisław Rejzner", "Kraśnik", "administrator kraśnicki", [
    w(29, 1715, "wydający dekret w sprawie przysięgi Abrama Zelowica", "Przysięga żydowska"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "wójt, opiekun", [
    w(30, 1715, "opiekun Kazimierza i Andrzeja Grzymałowskich", "Sprawa opiekuńcza"),
    w(35, 1716, "wójt przy testamencie Ignacego Śmigielskiego", "Testament"),
    w(37, 1715, "wójt i sędzia przy komplanacji Scionka i Twojczaka", "Komplanacja"),
    w(49, 1717, "wójt szacujący spalony dom po Józefie Eliaszowicu", "Taksa domu"),
])
merge_or_add("Kazimierz", "Grzymałowski", "Grzymałowski, Kazimierz Grzymałowski", "Kraśnik", "syn Wojciecha Grzymałowskiego", [
    w(30, 1715, "pupil Adama Potokowicza w sprawie domu Waldowskiego", "Sprawa opiekuńcza"),
])
merge_or_add("Andrzej", "Grzymałowski", "Grzymałowski, Andrzej Grzymałowski", "Kraśnik", "syn Wojciecha Grzymałowskiego", [
    w(30, 1715, "pupil Adama Potokowicza w sprawie domu Waldowskiego", "Sprawa opiekuńcza"),
])
merge_or_add("Wojciech", "Grzymałowski", "Grzymałowski, Wojciech Grzymałowski", "Kraśnik", "mieszczanin", [
    w(30, 1715, "ojciec Kazimierza i Andrzeja Grzymałowskich", "Sprawa opiekuńcza"),
    w(31, 1715, "pozwany przez Wawrzyńca Brzostowskiego o wygnanie z domu", "Sprawa sądowa"),
    w(32, 1715, "skazany na kary w sprawie z Wawrzyńcem Brzostowskim", "Wyrok sądowy"),
])
merge_or_add("Ejzyk", "Łepkowicz", "Łepkowicz, Ejzyk Łepkowicz", "Kraśnik", "pozwany (Żyd)", [
    w(30, 1715, "pozwany w sprawie o Dom Waldowskiego", "Sprawa opiekuńcza"),
])
merge_or_add("Waldowski", "Waldowski", "Waldowski", "Kraśnik", "właściciel domu", [
    w(30, 1715, "wzmiankowany o Dom Waldowskiego", "Sprawa opiekuńcza"),
])
merge_or_add("Albert", "Grzymałowski", "Grzymałowski, Albertus Grzymałowski, Albert Grzymałowski", "Kraśnik", "protestujący", [
    w(30, 1715, "protestujący przeciw Żydowi Ejzykowi o pobicie", "Protestacja"),
])
merge_or_add("Ejzyk", "Niewierny (z fol. 13r)", "Ejzyk", "Kraśnik", "pozwany (Żyd)", [
    w(30, 1715, "pozwany w protestacji Alberta Grzymałowskiego", "Protestacja"),
])

# #31–#35
merge_or_add("Wawrzyniec", "Brzostowski", "Brzostowski, Wawrzyniec Brzostowski", "Kraśnik", "sławetny, ławnik", [
    w(31, 1715, "aktor przeciw Rotermantowej, Grzymałowskiemu i Mrozowskiemu", "Sprawa sądowa"),
    w(32, 1715, "apelujący do Trybunału Zamoyskiego", "Wyrok sądowy"),
    w(39, 1716, "aktor przeciw Stanisławowi Górskiemu o drzewo ze stodoły", "Sprawa o szkodę"),
    w(40, 1716, "ławnik przy kwitacji i sprzedaży chałupy Piaseckich", "Sprzedaż nieruchomości"),
    w(49, 1717, "ławnik szacujący spalony dom po Józefie Eliaszowicu", "Taksa domu"),
])
merge_or_add("Katarzyna", "Rotermantowa", "Rotermantowa, Katarzyna Rotermantowa", "Kraśnik", "szlachetna, testatorka", [
    w(31, 1715, "pozwana przez Wawrzyńca Brzostowskiego", "Sprawa sądowa"),
    w(32, 1716, "testatorka z 14 I 1716 r. (mąż Wojciech Szwacki)", "Testament"),
    w(33, 1716, "autorka drugiego testamentu (folwark w Górach, Konwent)", "Testament"),
    w(34, 1716, "podpis pod testamentem i wykaz klejnotów", "Testament / Taksa"),
])
merge_or_add("Antoni", "Mrozowski", "Mrozowski, Antoni Mrozowski", "Kraśnik", "urodzony, dziedzic po Karolu i Barbarze", [
    w(31, 1715, "pozwany w sprawie edykcji przez W. Brzostowskiego", "Sprawa sądowa"),
    w(32, 1715, "pozwany skazany w sprawie z W. Brzostowskim", "Wyrok sądowy"),
])
merge_or_add("Karol", "Mrozowski", "Mrozowski, Karol Mrozowski", "Kraśnik", "nieboszczyk", [
    w(31, 1715, "ojciec Antoniego Mrozowskiego", "Sprawa sądowa"),
])
merge_or_add("Barbara", "Mrozowska", "Mrozowska, Barbara Mrozowska", "Kraśnik", "nieboszczka", [
    w(31, 1715, "matka Antoniego Mrozowskiego", "Sprawa sądowa"),
])
merge_or_add("Marcin", "Golczewski", "Golczewski, Marcin Golczewski", "Kraśnik", "szlachetny, pełnomocnik", [
    w(31, 1715, "pełnomocnik Katarzyny Rotermantowej przed sądem", "Sprawa sądowa"),
])
merge_or_add("Wojciech", "Szwacki", "Szwacki, Wojciech Szwacki", "Kraśnik", "nieboszczyk", [
    w(32, 1716, "zmarły mąż Katarzyny Rotermantowej", "Testament"),
])
merge_or_add("Pan", "Pikorski", "Pikorski, Pan Pikorski", "Topolnica", "wierzyciel", [
    w(32, 1716, "wierzyciel wymieniony w testamencie Rotermantowej (30 zł)", "Testament"),
])
merge_or_add("Jakub", "Klimek", "Klimek, Jakub Klimek", "Kraśnik", "wierzyciel", [
    w(32, 1716, "wymieniony w testamencie Rotermantowej (30 zł)", "Testament"),
])
merge_or_add("Jan", "Nowacki", "Nowacki, Jan Nowacki", "Kraśnik", "wierzyciel", [
    w(32, 1716, "wierzyciel wymieniony w testamencie Rotermantowej (100 zł)", "Testament"),
])
merge_or_add("Jan", "Kozłowski", "Kozłowski, Jan Kozłowski", "Kraśnik", "wierzyciel", [
    w(32, 1716, "wymieniony w testamencie Rotermantowej", "Testament"),
])
merge_or_add("Mateusz", "Kukiel", "Kukiel, Mateusz Kukiel", "Olbięcin", "dłużnik", [
    w(32, 1716, "dłużnik Rotermantowej za 12 korcy tatarki (150 zł)", "Testament"),
])
merge_or_add("Pan Michał", "Opatowski", "Opatowski, Pan Michał Opatowski", "Kraśnik", "wierzyciel / dłużnik", [
    w(32, 1716, "wymieniony przy browarze w testamencie Rotermantowej (80 zł)", "Testament"),
])
merge_or_add("Jan", "Dębowski", "Dębowski, Jan Dębowski", "Kraśnik", "wzmiankowany", [
    w(32, 1716, "wzmiankowany w testamencie Rotermantowej", "Testament"),
])
merge_or_add("Kacper", "Żelechowicz", "Żelechowicz, Kasper Żelechowicz, Kacper Żelechowicz", "Kraśnik", "opiekun testamentowy", [
    w(33, 1716, "opiekun wyznaczony w testamencie Rotermantowej", "Testament"),
])
merge_or_add("Andrzej", "Sikora", "Sikora, Andrzej Sikora", "Kraśnik", "opiekun testamentowy", [
    w(33, 1716, "opiekun wyznaczony w testamencie Rotermantowej", "Testament"),
])
merge_or_add("Jan", "Klimecki", "Klimecki, Jan Klimecki", "Kraśnik", "wierzyciel", [
    w(33, 1716, "wierzyciel Rotermantowej na 200 zł", "Testament"),
])
merge_or_add("Pani", "Morawska", "Morawska, Pani Morawska", "Białopole", "wierzycielka", [
    w(33, 1716, "wierzycielka darująca 250 zł długu Rotermantowej", "Testament"),
])
merge_or_add("Pani", "Pstrągowska", "Pstrągowska, Pani Pstrągowska", "Kraśnik", "wierzycielka", [
    w(33, 1716, "wierzycielka Rotermantowej na 14 zł", "Testament"),
])
merge_or_add("Konwent", "Kraśnicki", "Kraśnicki, Konwent Kraśnicki", "Kraśnik", "klasztor", [
    w(33, 1716, "odbiorca legatu dwóch łanów Horakowskiej w testamencie Rotermantowej", "Testament"),
])
merge_or_add("Pan", "Poniatowski", "Poniatowski, Pan Poniatowski", "Kraśnik", "zastawnik", [
    w(34, 1716, "przechowujący zastaw srebrnych łyżek Rotermantowej", "Testament"),
])
merge_or_add("Pan", "Bronowski", "Bronowski, Pan Bronowski", "Kraśnik", "egzekutor testamentu", [
    w(34, 1716, "proszony o opiekę nad dobrami przez Rotermantową", "Testament"),
])
merge_or_add("Lejba", "Joskowicz", "Joskowicz, Lejba Joskowicz", "Tarłów", "kupiec (Żyd)", [
    w(34, 1715, "taksator zastawu po Katarzynie Rotermantowej", "Taksa zastawu"),
])
merge_or_add("Ignacy", "Śmigielski", "Śmigielski, Ignatius Śmigielski, Ignacy Śmigielski", "Kraśnik", "sławetny, testator", [
    w(35, 1716, "testator z 25 IV 1716 r. (dom w Rynku pod Ratuszem)", "Testament"),
])
merge_or_add("Katarzyna", "Śmigielska", "Śmigielska, Katarzyna Śmigielska", "Kraśnik", "małoletnia córka Ignacego", [
    w(35, 1716, "dziedziczka w testamencie Ignacego Śmigielskiego", "Testament"),
])
merge_or_add("Michał", "Brak nazwiska (z fol. 15v)", "Michał", "Kraśnik", "wzmiankowany", [
    w(35, 1716, "wymieniony w testamencie Ignacego Śmigielskiego (12 zł)", "Testament"),
])
merge_or_add("Anna", "Opatowska", "Opatowska, Anna Opatowska", "Kraśnik", "wierzycielka", [
    w(35, 1716, "wierzycielka w testamencie Ignacego Śmigielskiego", "Testament"),
])
merge_or_add("Tomasz", "Tokarz", "Tokarz, Tomasz Tokarz", "Kraśnik / Piaski", "przedmieszczanin, opiekun, nabywca", [
    w(35, 1716, "opiekun testamentowy dzieci Ignacego Śmigielskiego", "Testament"),
    w(40, 1716, "nabywca chałupy i gruntu od Marianny Piaseckiej za 100 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Jacek", "Przedmieszczanin z Piasku", "Jacek", "Kraśnik / Piaski", "opiekun testamentowy", [
    w(35, 1716, "opiekun testamentowy dzieci Ignacego Śmigielskiego", "Testament"),
])
merge_or_add("Szymon", "Zielianek", "Zielianek, Szymon Zielianek", "Kraśnik / Zarzecze", "przedmieszczanin, opiekun", [
    w(35, 1716, "opiekun testamentowy dzieci Ignacego Śmigielskiego", "Testament"),
])
merge_or_add("Pinkus", "Arendarz (z fol. 15v)", "Pinkus", "Kraśnik", "arendarz (Żyd)", [
    w(35, 1716, "wierzyciel Ignacego Śmigielskiego na 12 zł 18 gr", "Testament"),
])

# #36–#40
merge_or_add("Paweł", "Wilczyński", "Wilczyński, Paweł Wilczyński", "Kraśnik / Podlesie", "nabywca", [
    w(36, 1716, "nabywca ćwierci roli na Podlesiu za 20 zł", "Sprzedaż roli"),
])
merge_or_add("Marianna", "Będkowska", "Będkowska, Marianna Będkowska", "Kraśnik / Podlesie", "żona Pawła Wilczyńskiego", [
    w(36, 1716, "współnabywczyni ćwierci roli na Podlesiu za 20 zł", "Sprzedaż roli"),
])
merge_or_add("Mendla", "Moszkowiczowa", "Moszkowiczowa, Mendla Moszkowiczowa", "Kraśnik", "wdowa po Lejzorze Boruchowicu (Żydówka)", [
    w(36, 1716, "sprzedająca izbę z placem w Rynku za 230 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Lejzor", "Boruchowic", "Boruchowic, Lejzor Boruchowic", "Kraśnik", "nieboszczyk (Żyd)", [
    w(36, 1716, "zmarły mąż Mendli Moszkowiczowej", "Sprzedaż nieruchomości"),
])
merge_or_add("Szmul", "Dubrowicz", "Dubrowicz, Szmul Dubrowicz", "Kraśnik", "sąsiad w Rynku (Żyd)", [
    w(36, 1716, "właściciel sąsiedniego domu w Rynku", "Sprzedaż nieruchomości"),
])
merge_or_add("Szyszko", "Łebkowic", "Łebkowic, Szyszko Łebkowic", "Kraśnik", "sąsiad w Rynku (Żyd)", [
    w(36, 1716, "dawny właściciel sąsiedniego domu w Rynku", "Sprzedaż nieruchomości"),
])
merge_or_add("Berek", "Joskowic", "Joskowic, Berek Joskowic", "Kraśnik", "nabywca (Żyd)", [
    w(36, 1716, "nabywca izby z placem w Rynku za 230 zł", "Sprzedaż nieruchomości"),
    w(37, 1716, "wpłacający 230 zł na dług P. Orłowskiej", "Sprzedaż nieruchomości"),
])
merge_or_add("Hana", "Koszkowiczówna", "Koszkowiczówna, Hana Koszkowiczówna", "Kraśnik", "żona Berka Joskowica (Żydówka)", [
    w(36, 1716, "współnabywczyni izby w Rynku za 230 zł", "Sprzedaż nieruchomości"),
    w(37, 1716, "współnabywczyni izby w Rynku", "Sprzedaż nieruchomości"),
])
merge_or_add("Pani", "Orłowska", "Orłowska, Pani Orłowska", "Kraśnik", "dzierżawczyni klucza kraśnickiego", [
    w(37, 1716, "odbiorczyni 230 zł na poczet długu z izby Boruchowica", "Sprzedaż nieruchomości"),
])
merge_or_add("Jakub", "Twojczak", "Twojczak, Jakub Twojczak", "Kraśnik / Góry", "brat Andrzeja Scionka", [
    w(37, 1715, "uczestnik komplanacji o role na Górach i dług 50 zł", "Komplanacja"),
])
merge_or_add("Wojciech", "Scionek", "Scionek, Wojciech Scionek", "Kraśnik / Góry", "nieboszczyk", [
    w(37, 1715, "stryj Andrzeja Scionka i Jakuba Twojczaka", "Komplanacja"),
])
merge_or_add("Mateusz", "Scionek", "Scionek, Mateusz Scionek", "Kraśnik / Góry", "nieboszczyk", [
    w(37, 1715, "ojciec Andrzeja Scionka", "Komplanacja"),
])
merge_or_add("Bractwo", "Różańcowe", "Różańcowe, Bractwo Różańcowe", "Kraśnik", "bractwo kościelne", [
    w(37, 1715, "wierzyciel na 50 zł z czynszem 2 zł 15 gr rocznie", "Komplanacja"),
])
merge_or_add("Wojciech", "Koziak", "Koziak, Wojciech Koziak", "Kraśnik", "winiarz", [
    w(37, 1716, "pozwany przez Icka Moszkowica o 15 zł i zboże", "Sprawa o dług"),
    w(38, 1716, "pozwany w wyroku sądu o rozliczenie z P. Ornowskim", "Sprawa o dług"),
])
merge_or_add("Andrzej", "Ornowski", "Ornowski, Andrzej Ornowski", "Kraśnik", "komisarz / rozjemca", [
    w(38, 1716, "wzmiankowany w dekrecie między Moszkowicem a Koziakiem", "Sprawa o dług"),
])
merge_or_add("Maciej", "Kolęski", "Kolęski, Mathias Kolęski, Maciej Kolęski", "Kraśnik", "sławetny, protestujący", [
    w(38, 1716, "protestujący przeciw Józefowi Wilkowi o zniesławienie", "Protestacja"),
])
merge_or_add("Marianna", "Piasecka", "Piasecka, Marianna Piasecka", "Kraśnik / Piaski", "córka Wojciecha Piaseckiego", [
    w(38, 1716, "aktorka przeciw Jadwidze Kłopotkowej o sukcesję po ojcu", "Sprawa spadkowa"),
    w(39, 1716, "kwitująca Jana Kempę z 15 zł po bracie Stanisławie", "Sprawa spadkowa / Kwitacja"),
    w(40, 1716, "sprzedająca chałupę z gruntem Tomaszowi Tokarzowi za 100 zł", "Sprzedaż nieruchomości"),
])
merge_or_add("Wojciech", "Piasecki", "Piasecki, Wojciech Piasecki", "Kraśnik / Piaski", "nieboszczyk", [
    w(38, 1716, "ojciec Marianny i Mateusza Piaseckich", "Sprawa spadkowa"),
    w(39, 1716, "spadkodawca w sprawie Piaseckich", "Sprawa spadkowa"),
    w(40, 1716, "zmarły ojciec Marianny Piaseckiej", "Sprzedaż nieruchomości"),
])
merge_or_add("Jadwiga", "Kłopotkowa", "Kłopotkowa, Jadwiga Kłopotkowa", "Kraśnik / Piaski", "wdowa po Mateuszu Piaseckim", [
    w(38, 1716, "pozwana przez Mariannę Piasecką o sukcesję", "Sprawa spadkowa"),
    w(39, 1716, "strona wyroku o podziale działki Piaseckich", "Sprawa spadkowa"),
])
merge_or_add("Mateusz", "Piasecki", "Piasecki, Matyasz Piasecki, Mateusz Piasecki", "Kraśnik / Piaski", "nieboszczyk", [
    w(38, 1716, "zmarły brat Marianny Piaseckiej, mąż Jadwigi Kłopotkowej", "Sprawa spadkowa"),
])
merge_or_add("Antoni", "Piasecki", "Piasecki, Antoni Piasecki", "Kraśnik / Piaski", "małoletni syn Mateusza", [
    w(39, 1716, "małoletni spadkobierca uwzględniony w wyroku", "Sprawa spadkowa"),
])
merge_or_add("Stanisław", "Piasecki", "Piasecki, Stanisław Piasecki", "Kraśnik / Piaski", "nieboszczyk", [
    w(39, 1716, "zmarły brat, po którym Marianna kwituje 15 zł", "Kwitacja"),
])
merge_or_add("Stanisław", "Górski", "Górski, Stanisław Górski", "Kraśnik", "pozwany", [
    w(39, 1716, "pozwany przez Wawrzyńca Brzostowskiego o drzewo ze stodoły", "Sprawa o szkodę"),
])
merge_or_add("Stanisław", "Trzciński", "Trzciński, Stanisław Trzciński", "Kraśnik / Piaski", "nieboszczyk, sąsiad", [
    w(40, 1716, "właściciel sąsiedniej miedzy na Piaskach", "Sprzedaż nieruchomości"),
])
merge_or_add("Andrzej", "Krupa", "Krupa, Andrzej Krupa", "Kraśnik / Piaski", "sąsiad", [
    w(40, 1716, "właściciel sąsiedniej miedzy na Piaskach", "Sprzedaż nieruchomości"),
])
merge_or_add("Józef", "Piasecki", "Piasecki, Józef Piasecki", "Kraśnik / Piaski", "brat Marianny", [
    w(40, 1716, "uprawniony do spłaty z chałupy sprzedanej Tokarzowi", "Sprzedaż nieruchomości"),
])

# #41–#45
merge_or_add("Tomasz Józef", "Zamoyski", "Zamoyski, Tomasz Józef Zamoyski, Thomasz Zamoyski", "Zamość / Ordynacja", "ordynat na Zamościu, starosta płoskirowski i grodecki", [
    w(41, 1716, "wystawca uniwersału z 16 II 1716 r. o równym rozkładzie podatków", "Uniwersał ordynata"),
    w(45, 1717, "wystawca uniwersału z 22 V 1717 r. wzywającego zbiegłych poddanych", "Uniwersał ordynata"),
])
merge_or_add("Michał", "Kempa", "Kempa, Michał Kempa", "Kraśnik", "świadek", [
    w(41, 1717, "1. świadek w śledztwie o spalenie stodoły Jana Soponiaka", "Śledztwo o pożar"),
])
merge_or_add("Józef", "Kowalski", "Kowalski, Józef Kowalski", "Kraśnik", "świadek", [
    w(41, 1717, "2. świadek w śledztwie o spalenie stodoły Jana Soponiaka", "Śledztwo o pożar"),
    w(42, 1717, "zeznania o nocy pożaru u Soponiaka", "Śledztwo o pożar"),
])
merge_or_add("Jan", "Grabowski", "Grabowski, Jan Grabowski", "Kraśnik", "świadek", [
    w(42, 1717, "3. świadek w śledztwie o spalenie stodoły Jana Soponiaka", "Śledztwo o pożar"),
])
merge_or_add("Stanisławowa", "Smokowa", "Smokowa, Stanisławowa Smokowa", "Kraśnik", "świadek", [
    w(42, 1717, "5. świadek zeznająca o poranku pożaru stodoły", "Śledztwo o pożar"),
])
merge_or_add("Agnieszka", "Kłopotkowa", "Kłopotkowa, Agnieszka Kłopotkowa", "Kraśnik", "komornica, świadek", [
    w(42, 1717, "1. świadek w kontrinquisitio Jana Piechy przeciw Soponiakowi", "Śledztwo o pożar"),
    w(43, 1717, "dokończenie zeznań o pożarze", "Śledztwo o pożar"),
])
merge_or_add("Stanisław", "Lejb", "Lejb, Stanisław Lejb", "Kraśnik", "poszkodowany (Żyd)", [
    w(43, 1717, "wnioskujący o przesłuchanie świadków pobicia przy kupnie wołów (97 zł 20 gr)", "Zeznania"),
])
merge_or_add("Andrzej", "Młynarczyk", "Młynarczyk, Andrzej Młynarczyk", "Stróża", "pracowity, świadek", [
    w(43, 1717, "1. świadek o napaści chłopów i kradzieży chustki z pieniędzmi", "Zeznania"),
])
merge_or_add("Szymon", "Puzan", "Puzan, Szymon Puzan", "Budzyń", "pracowity, świadek", [
    w(43, 1717, "2. świadek o kupnie wołów za 97 zł 20 gr", "Zeznania"),
])
merge_or_add("Jan", "Dąb", "Dąb, Jan Dąb", "Kraśnik / Wyżnica", "napastnik", [
    w(43, 1717, "wskazany w zeznaniach jako zabierający chustkę na drodze", "Zeznania"),
])
merge_or_add("Michał", "Gontarczyk", "Gontarczyk, Michał Gontarczyk", "Budzyń", "siostrzeniec Szymona Puzana", [
    w(43, 1717, "wzmiankowany jako nabywca wołów", "Zeznania"),
])
merge_or_add("Wojciech", "Sojka", "Sojka, Wojciech Sojka", "Świeciechów", "pracowity", [
    w(43, 1717, "sprzedający woły za 97 zł 20 gr", "Zeznania"),
])
merge_or_add("Jan", "Śmigła", "Śmigła, Jan Śmigła", "Kraśnik", "pozwany (Żyd)", [
    w(43, 1717, "pozwany przez Jana Soponiaka", "Sprawa sądowa"),
])
merge_or_add("Stanisław", "Mazur", "Mazur, Stanisław Mazur", "Kraśnik", "dłużnik", [
    w(43, 1717, "wzmiankowany o dług 8 zł za skórę", "Sprawa o dług"),
])
merge_or_add("Ks. Maciej", "Zabłocki", "Zabłocki, Ks. Maciej Zabłocki", "Kraśnik", "rektor szpitala kraśnickiego", [
    w(44, 1717, "wnioskujący o oddanie placu szpitalnego przy kościele św. Ducha", "Grunt szpitalny"),
])
merge_or_add("Szymon", "Kotarski", "Kotarski, Szymon Kotarski", "Kraśnik", "dziad szpitalny", [
    w(44, 1717, "współwnioskujący o oddanie placu szpitalnego", "Grunt szpitalny"),
])
merge_or_add("Szymon", "Żyd (z fol. 20r)", "Szymon", "Kraśnik", "sąsiad", [
    w(44, 1717, "wzmiankowany przy opisie placu szpitalnego", "Grunt szpitalny"),
])
merge_or_add("Szmuł", "Eliaszowic", "Eliaszowic, Szmuł Eliaszowic", "Kraśnik", "sąsiad (Żyd)", [
    w(44, 1717, "właściciel sąsiedniego ogrodu przy placu szpitalnym", "Grunt szpitalny"),
])
merge_or_add("Katarzyna", "Piotrowczykówna", "Piotrowczykówna, Katarzyna Piotrowczykówna", "Kraśnik / Zarzecze", "córka Michała Piotrowczyka", [
    w(44, 1717, "współsprzedająca ćwierć roli na Zarzeczu za 30 zł", "Sprzedaż roli"),
])
merge_or_add("Wojciech", "Gardzik", "Gardzik, Wojciech Gardzik", "Kraśnik / Zarzecze", "nabywca", [
    w(44, 1717, "nabywca ćwierci roli na Zarzeczu za 30 zł", "Sprzedaż roli"),
    w(45, 1717, "zobowiązany do spłaty reszty sumy", "Sprzedaż roli"),
])
merge_or_add("Zofia", "Bonkowska", "Bonkowska, Zofia Bonkowska", "Kraśnik / Zarzecze", "żona Wojciecha Gardzika", [
    w(44, 1717, "współnabywczyni ćwierci roli na Zarzeczu za 30 zł", "Sprzedaż roli"),
])
merge_or_add("Sadzikowska", "Sadzikowska", "Sadzikowska", "Kraśnik / Zarzecze", "właścicielka miedzy", [
    w(44, 1717, "sąsiadka sprzedawanej roli na Zarzeczu", "Sprzedaż roli"),
])
merge_or_add("Jan", "Kozak", "Kozak, Jan Kozak", "Kraśnik / Zarzecze", "sąsiad", [
    w(44, 1717, "właściciel sąsiedniej miedzy na Zarzeczu", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Zdebik", "Zdebik, Stanisław Zdebik", "Kraśnik", "poręczony mieszczanin", [
    w(45, 1717, "mający powrócić z browaru Mieroszewskich do Kraśnika", "Poręczenie"),
])

# #46–#50
merge_or_add("Sławetny", "Magistrat Kraśnicki", "Magistrat Kraśnicki, Sławetny Magistrat Kraśnicki", "Kraśnik", "władza miejska", [
    w(46, 1717, "strona w sporze z Pospólstwem Żydowskim o podatki i szarwarki", "Dekret komisarski"),
    w(47, 1717, "aktor przeciw Ejzykowi Herszkowicowi o prowent z Ratusza", "Spór o arendę"),
])
merge_or_add("Pospólstwo", "Chrześcijańskie", "Chrześcijańskie, Pospólstwo Chrześcijańskie", "Kraśnik", "wspólnota miejska", [
    w(46, 1717, "strona w sporze z Pospólstwem Żydowskim", "Dekret komisarski"),
])
merge_or_add("Pospólstwo", "Żydowskie", "Żydowskie, Pospólstwo Żydowskie", "Kraśnik", "kahał / gmina żydowska", [
    w(46, 1717, "strona zobowiązana do szarwarków przy Bramie Krakowskiej", "Dekret komisarski"),
])
merge_or_add("Tomasz", "Zamoyski", "Zamoyski, Tomasz Zamoyski", "Zamość / Ordynacja", "kanclerz koronny, fundator", [
    w(47, 1717, "wspomniany jako fundator zakazu szynkowania podczas nabożeństw", "Dekret komisarski"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik / Ordynacja", "komisarz ordynacki", [
    w(47, 1717, "komisarz podpisujący dekret z lipca 1717 r.", "Dekret komisarski"),
    w(48, 1717, "komisarz rozliczający dług Ejzyka Herszkowica", "Dekret komisarski"),
])
merge_or_add("Ejzyk", "Herszkowic", "Herszkowic, Ejzyk Herszkowic", "Kraśnik", "arendarz Ratusza (Żyd)", [
    w(47, 1717, "pozwany przez Magistrat o prowent ratuszny", "Spór o arendę"),
    w(48, 1717, "rozliczony na 374 zł 8 gr reszty do wypłaty przez miasto", "Dekret komisarski"),
])
merge_or_add("Berek", "Niewierny (z fol. 22r)", "Berek", "Kraśnik", "arendarz Ratusza (Żyd)", [
    w(48, 1717, "wskazany jako właściwy dzierżawca Ratusza w skrypcie z 1713 r.", "Dekret komisarski"),
])
merge_or_add("Pan", "Szanski", "Szanski, Pan Szanski", "Kraśnik", "wierzyciel", [
    w(48, 1717, "odbiorca asygnacji 300 zł za dom Grzymałowskiego", "Dekret komisarski"),
])
merge_or_add("Grzymałowski", "Grzymałowski", "Grzymałowski", "Kraśnik", "mieszczanin", [
    w(48, 1717, "zaciągający dług w skarbie na naprawę domu zajmowanego przez Ejzyka", "Dekret komisarski"),
])
merge_or_add("Icko", "Dawidowic", "Dawidowic, Icko Dawidowic", "Kraśnik", "protestujący (Żyd)", [
    w(49, 1717, "protestujący przeciw Jakubowi Molakowi i chłopom o pobicie", "Protestacja"),
])
merge_or_add("Lewek", "Boruchowic", "Boruchowic, Lewek Boruchowic", "Kraśnik", "protestujący (Żyd)", [
    w(49, 1717, "protestujący przeciw Jakubowi Molakowi o pobicie", "Protestacja"),
])
merge_or_add("Lejzor", "Zelkowic", "Zelkowic, Lejzor Zelkowic", "Kraśnik", "protestujący (Żyd)", [
    w(49, 1717, "protestujący przeciw Jakubowi Molakowi o pobicie", "Protestacja"),
])
merge_or_add("Jakub", "Molak", "Molak, Jakub Molak", "Kraśnik", "pozwany", [
    w(49, 1717, "pozwany w protestacji Żydów o pobicie na drodze", "Protestacja"),
])
merge_or_add("Jakub", "Giżyński", "Giżyński, Jakub Giżyński", "Kraśnik", "murarz kraśnicki", [
    w(49, 1717, "strona komplanacji z Antonim Żółtowskim oraz biegły taksator domu", "Komplanacja / Taksa"),
])
merge_or_add("Antoni", "Żółtowski", "Żółtowski, Antoni Żółtowski", "Kraśnik", "pan, strona komplanacji", [
    w(49, 1717, "strona komplanacji z Jakubem Giżyńskim o grunt", "Komplanacja"),
])
merge_or_add("Lachman", "Szlomowic", "Szlomowic, Lachman Szlomowic", "Kraśnik", "wnioskodawca (Żyd)", [
    w(49, 1717, "żądający taksy pustego domu Józefa Eliaszowica w Rynku", "Taksa domu"),
])
merge_or_add("Józef", "Eliaszowic", "Eliaszowic, Józef Eliaszowic", "Kraśnik", "nieboszczyk (Żyd)", [
    w(49, 1717, "dawny właściciel zdesolowanego domu w Rynku (taksa 360 zł)", "Taksa domu"),
])
merge_or_add("Stanisław", "Szyszka", "Szyszka, Stanisław Szyszka", "Urzędów", "murarz urzędowski", [
    w(49, 1717, "biegły szacujący murowanie domu po Józefie Eliaszowicu", "Taksa domu"),
])
merge_or_add("Stanisław", "Pełka", "Pełka, Stanisław Pełka", "Modliborzyce", "cieśla modliborski", [
    w(49, 1717, "biegły szacujący drzewo domu po Józefie Eliaszowicu", "Taksa domu"),
])
merge_or_add("Katarzyna", "Kempinowa", "Kempinowa, Katarzyna Kempinowa", "Kraśnik / Podlesie", "wdowa po Tomaszu Kempie", [
    w(50, 1717, "sprzedająca niwkę roli na Podlesiu za 100 zł", "Sprzedaż roli"),
])
merge_or_add("Adam", "Brodowicz", "Brodowicz, Adam Brodowicz", "Kraśnik", "sławetny, opiekun i szwagier", [
    w(50, 1717, "opiekun Katarzyny Kempinowej przy sprzedaży roli", "Sprzedaż roli"),
])
merge_or_add("Antoni", "Brodowicz", "Brodowicz, Antoni Brodowicz", "Kraśnik / Podlesie", "sąsiad", [
    w(50, 1717, "właściciel sąsiedniej miedzy na Podlesiu", "Sprzedaż roli"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz", "Kraśnik / Podlesie", "nabywca", [
    w(50, 1717, "nabywca niwki na Podlesiu za 100 zł", "Sprzedaż roli"),
])
merge_or_add("Marianna", "Potokowiczówna", "Potokowiczówna, Marianna Potokowiczówna", "Kraśnik / Podlesie", "żona Wojciecha Tokarza", [
    w(50, 1717, "współnabywczyni niwki na Podlesiu za 100 zł", "Sprzedaż roli"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz, Franciszek Potokowicz", "Kraśnik", "ławnik kraśnicki", [
    w(50, 1717, "deputowany do intromisji niwki na Podlesiu", "Sprzedaż roli"),
])
merge_or_add("Szymon", "Kwiatek", "Kwiatek, Szymon Kwiatek", "Kraśnik / Zarzecze", "wójt Zarzecza, świadek", [
    w(50, 1717, "2. świadek w śledztwie Józefa Wilka o kontrybucję 1716 r.", "Śledztwo podatkowe"),
])
merge_or_add("Stanisław", "Piotrowczyk", "Piotrowczyk, Stanisław Piotrowczyk", "Kraśnik", "świadek", [
    w(50, 1717, "3. świadek w śledztwie Józefa Wilka o kontrybucję 1716 r.", "Śledztwo podatkowe"),
])
merge_or_add("Jan", "Rodzonek", "Rodzonek, Jan Rodzonek", "Kraśnik", "pozwany", [
    w(50, 1717, "pozwany przez wdowę Jadwigę Dębkównę o 2 talary", "Sprawa o dług"),
])

# Wpisy łączące powtarzające się osoby z Partii 1 na skanach #26-#50:
merge_or_add("Jan", "Soponiak", "Soponiak, Jan Soponiak", "Kraśnik", "aktor", [
    w(41, 1717, "aktor przeciw Janowi Piechowi o spalenie stodoły", "Śledztwo o pożar"),
    w(42, 1717, "strona w zeznaniach świadków pożaru", "Śledztwo o pożar"),
    w(43, 1717, "aktor przeciw Janowi Śmigle", "Sprawa sądowa"),
])
merge_or_add("Jan", "Piecha", "Piecha, Jan Piecha", "Kraśnik", "pozwany / aktor", [
    w(41, 1717, "pozwany o spalenie stodoły Jana Soponiaka", "Śledztwo o pożar"),
    w(42, 1717, "aktor w kontrinquisitio przeciw Soponiakowi", "Śledztwo o pożar"),
])
merge_or_add("Franciszek", "Sędzik", "Sędzik, Franciszek Sędzik", "Kraśnik", "świadek", [
    w(42, 1717, "4. świadek w sprawie pożaru stodoły Jana Soponiaka", "Śledztwo o pożar"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Jan Grymuza", "Kraśnik", "pozwany", [
    w(43, 1717, "pozwany przez niewierną Mariankę o dług 9 zł", "Sprawa o dług"),
])
merge_or_add("Michał", "Piotrowczyk", "Piotrowczyk, Michał Piotrowczyk", "Kraśnik / Zarzecze", "sprzedający", [
    w(44, 1717, "sprzedający ćwierć roli na Zarzeczu z córką Katarzyną za 30 zł", "Sprzedaż roli"),
    w(45, 1717, "zakończenie aktu sprzedaży roli Gardzikom", "Sprzedaż roli"),
])
merge_or_add("Stanisław", "Zielianek", "Zielianek, Stanisław Zielianek", "Kraśnik / Zarzecze", "przedmieszczanin", [
    w(45, 1717, "ręczący za powrót Stanisława Zdebika", "Poręczenie"),
])
merge_or_add("Marianna", "Moszkowiczowa", "Moszkowiczowa, Marianna Moszkowiczowa", "Kraśnik", "wierzycielka (Żydówka)", [
    w(34, 1715, "dochodząca 12 zł na zastawie po Katarzynie Rotermantowej", "Taksa zastawu"),
])
merge_or_add("Kazimierz", "Boguta", "Boguta, Kazimierz Boguta", "Kraśnik", "sprzedający", [
    w(36, 1716, "sprzedający ćwierć roli na Podlesiu za 20 zł", "Sprzedaż roli"),
])
merge_or_add("Andrzej", "Scionek", "Scionek, Andrzej Scionek", "Kraśnik / Góry", "przedmieszczanin", [
    w(37, 1715, "strona komplanacji z bratem Jakubem Twojczakiem", "Komplanacja"),
])
merge_or_add("Icko", "Moszkowic", "Moszkowic, Icko Moszkowic", "Kraśnik", "aktor (Żyd)", [
    w(37, 1716, "aktor przeciw Wojciechowi Koziakowi o 15 zł i zboże", "Sprawa o dług"),
    w(38, 1716, "strona dekretu o rozliczenie z P. Ornowskim", "Sprawa o dług"),
])
merge_or_add("Józef", "Wilk", "Wilk, Józef Wilk", "Kraśnik", "młynarz podmiejski", [
    w(38, 1716, "pozwany w protestacji Macieja Kolęskiego", "Protestacja"),
    w(50, 1717, "wnioskujący o śledztwo ws. kontrybucji za 1716 r.", "Śledztwo podatkowe"),
])
merge_or_add("Marianna", "Niewierna (z fol. 8v)", "Marianna", "Kraśnik", "aktorka (Żydówka)", [
    w(38, 1716, "aktorka przeciw Bartłomiejowi Zdebikowi o 29 zł", "Sprawa o dług"),
    w(43, 1717, "aktorka przeciw Janowi Grymuzie o 9 zł", "Sprawa o dług"),
])
merge_or_add("Bartłomiej", "Zdebik", "Zdebik, Bartłomiej Zdebik", "Kraśnik", "pozwany", [
    w(38, 1716, "zobowiązany do zapłaty 29 zł w dwóch ratach", "Sprawa o dług"),
])
merge_or_add("Jan", "Żmiendza", "Żmiendza, Jan Żmiendza", "Kraśnik", "wójt / burmistrz", [
    w(39, 1716, "zastawnik części działki po Piaseckich (90 zł)", "Sprawa spadkowa"),
])
merge_or_add("Jadwiga", "Dębkówna", "Dębkówna, Jadwiga Dębkówna", "Kraśnik", "wdowa, aktorka", [
    w(50, 1717, "aktorka przeciw Janowi Rodzonkowi o 2 talary", "Sprawa o dług"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part2.json
known_vocab = set()
for p in gen_data:
    full = f"{p['imie']} {p['nazwisko']}".strip()
    known_vocab.add(full)
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_entities = 0
for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        entity = item.split("(")[0].strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part2.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part2.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j29_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j29_part2.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
