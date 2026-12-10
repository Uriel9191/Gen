#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 8 (skany #1-#200) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part7.json z wpisami ze skanów #176-#200,
tworzy gen_data_j29_part8.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part8.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part7.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1611–1733")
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


# #176–#180
merge_or_add("Icek", "Pinkwasowicz", "Pinkwasowicz, Icek Pinkwasowicz", "Kraśnik", "niewierny, z bóżnicy", [
    w(176, 1732, "wzmiankowany przy zamianie ławki z Leybusiem Boruchowiczem", "Zamiana ławek"),
])
merge_or_add("Leybus", "Boruchowicz", "Boruchowicz, Leybus Boruchowicz", "Kraśnik", "starozakonny, nabywca ławki", [
    w(176, 1732, "nabywca miejsca w męskiej szkole bóżnicy", "Dokończenie zamiany"),
    w(177, 1732, "skwitowany przez Leybę Zeldowicza z pretensji do ławek", "Kwitacja z bóżnicy"),
])
merge_or_add("Tomasz", "Zamoyski", "Zamoyski, Tomasz Zamoyski", "Stróża / Zamość", "Ordynat / dziedzic", [
    w(176, 1732, "nakazujący Starszym Synagogi dołożenie 15 zł na dziesięcinę", "Rozkaz T. Zamoyskiego"),
])
merge_or_add("Leyba", "Zeldowicz", "Zeldowicz, Leyba Zeldowicz", "Ulanów / Kraśnik", "niewierny, dawny obywatel kraśnicki", [
    w(177, 1732, "kwitujący Leybusia Boruchowicza z pretensji do ławek w bóżnicy", "Kwitacja z bóżnicy"),
])
merge_or_add("Abram", "Jozefowicz", "Jozefowicz, Abram Jozefowicz", "Kraśnik", "niewierny, złotnik z Kraśnika, szwagier Leyby", [
    w(177, 1732, "współkwitujący Leybusia Boruchowicza z pretensji do ławek", "Kwitacja z bóżnicy"),
])
merge_or_add("Oszyja", "Moszkowic", "Moszkowic, Oszyja Moszkowic", "Kraśnik", "niewierny, sąsiad w bóżnicy", [
    w(177, 1732, "posiadacz sąsiedniej ławki w męskiej szkole", "Kwitacja z bóżnicy"),
])
merge_or_add("Dawid", "Leyba", "Leyba, Dawid Leyba", "Kraśnik", "nieboszczyk, ojciec Leyzorowy", [
    w(177, 1732, "dawny właściciel ławki w męskiej szkole", "Kwitacja z bóżnicy"),
])
merge_or_add("N.", "Doktorka alias Rabinowa", "Doktorka alias Rabinowa", "Kraśnik", "niewierna, sąsiadka w bóżnicy białogłowskiej", [
    w(177, 1732, "posiadaczka sąsiedniego miejsca w białogłowskiej szkole", "Kwitacja z bóżnicy"),
])
merge_or_add("Saba", "Dawidowiczówna", "Dawidowiczówna, Saba Dawidowiczówna [? / Taba]", "Kraśnik", "żona Leybusia Boruchowicza", [
    w(177, 1732, "współodbiorczyni kwitacji z ławek w bóżnicy", "Kwitacja z bóżnicy"),
])
merge_or_add("Maryachowa", "Tokarzowa", "Tokarzowa, Maryachowa Tokarzowa [? / Maryasowa]", "Kraśnik", "uczciwa, siostra Stanisława Biernatowicza", [
    w(178, 1733, "cedująca ćwierć Bakalarzykowską synowi Szymonowi Tokarczykowi", "Cesja roli"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz", "Kraśnik", "sławetny, ławnik kraśnicki", [
    w(178, 1733, "cedujący ćwierć Bakalarzykowską synowi Szymonowi i ławnik", "Cesja roli"),
])
merge_or_add("Stanisław", "Biernatowicz", "Biernatowicz, Stanisław Biernatowicz", "Kraśnik", "nieboszczyk, brat Maryachowej", [
    w(178, 1733, "poprzedni właściciel ćwierci Bakalarzykowskiej", "Cesja roli"),
])
merge_or_add("Katarzyna", "Smoczanowczanka", "Smoczanowczanka, Katarzyna Smoczanowczanka", "Kraśnik", "nieboszczka, żona Wojciecha Tokarza", [
    w(178, 1733, "poprzednia współwłaścicielka ćwierci Bakalarzykowskiej", "Cesja roli"),
])
merge_or_add("Szymon", "Tokarczyk", "Tokarczyk, Szymon Tokarczyk", "Kraśnik", "syn, nabywca ćwierci Bakalarzykowskiej", [
    w(178, 1733, "odbiorca cesji ćwierci Bakalarzykowskiej", "Cesja roli"),
    w(179, 1733, "wprowadzony w intromisję ćwierci Bakalarzykowskiej", "Dokończenie intromisji"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "sławetny, burmistrz", [
    w(178, 1733, "burmistrz przy intromisji ćwierci Bakalarzykowskiej", "Cesja roli"),
    w(182, 1733, "burmistrz przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "sławetny, pisarz", [
    w(178, 1733, "pisarz przy intromisji ćwierci Bakalarzykowskiej", "Cesja roli"),
    w(180, 1732, "pisarz przy sprzedaży stodołki Jana Barankowicza", "Sprzedaż stodołki"),
    w(182, 1733, "pisarz przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Wojciech", "Boyko", "Boyko, Wojciech Boyko", "Kraśnik", "opatrzny, woźny miejski", [
    w(179, 1733, "woźny ogłaszający intromisję ćwierci Bakalarzykowskiej", "Dokończenie intromisji"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "sławetny, sprzedający stodołkę", [
    w(179, 1732, "sprzedający stodołkę i 13 łokci ogrodu Szymonowi Frankiewiczowi", "Sprzedaż stodołki"),
])
merge_or_add("Anna", "Łysaczonka", "Łysaczonka, Anna Łysaczonka [? / Łysakówna]", "Kraśnik", "żona Jana Barankowicza", [
    w(179, 1732, "współsprzedająca stodołkę i 13 łokci ogrodu", "Sprzedaż stodołki"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "sławetny, burmistrz kraśnicki", [
    w(179, 1732, "nabywca stodołki i ogrodu od Jana Barankowicza", "Sprzedaż stodołki"),
    w(180, 1732, "nabywca za 24 zł oraz odbiorca konsensu na ogród Gabrysiowski", "Konsens na ogród"),
    w(181, 1733, "obdarowany ogrodem Gabrysiowskim pod folwark (9 III 1733)", "Dokończenie konsensu"),
    w(182, 1733, "burmistrz przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Marianna", "Pasierżonka", "Pasierżonka, Marianna Pasierżonka [? / Pasiówna]", "Kraśnik", "żona Szymona Frankiewicza", [
    w(180, 1732, "współnabywczyni stodołki i ogrodu za 24 zł", "Sprzedaż stodołki"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "sławetny, burmistrz", [
    w(180, 1732, "burmistrz przy sprzedaży stodołki Jana Barankowicza", "Sprzedaż stodołki"),
    w(182, 1733, "burmistrz przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Michał Zdzisław", "Zamoyski", "Zamoyski, Michał Zdzisław Zamoyski", "Zamość / Kraśnik", "Ordynat Zamoyski, Wojewoda Smoleński", [
    w(180, 1733, "nadający ogród Gabrysiowski burmistrzowi Szymonowi Frankiewiczowi", "Konsens na ogród"),
    w(181, 1733, "podpisujący konsens w Zamku Zamojskim 9 III 1733", "Dokończenie konsensu"),
    w(184, 1729, "strona procesu przed sądami grodzkimi z Konwentem Kraśnickim", "Kondescencja"),
    w(186, 1729, "Ordynat w sporze kondescencyjnym z Konwentem", "Reprodukcja przywilejów"),
])

# #181–#185
merge_or_add("Kazimierz", "Chmarowicz", "Chmarowicz, Kazimierz Chmarowicz", "Kraśnik", "sąsiad za Bramą Sandomierską", [
    w(181, 1733, "były posiadacz gruntu sąsiedniego przy ogrodzie Gabrysiowskim", "Dokończenie konsensu"),
])
merge_or_add("N.", "Płotonicki", "Płotonicki", "Kraśnik", "rewizor Skarbu Koronnego", [
    w(181, 1733, "dawny dożywotni użytkownik ogrodu Gabrysiowskiego", "Dokończenie konsensu"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzej Boguta", "Kraśnik / Podlesie", "uczciwy, sprzedający", [
    w(182, 1733, "sprzedający chałupę ze stodołą na Podlesiu Wojciechowi Żakowskiemu za 106 zł", "Rezygnacja chałupy"),
])
merge_or_add("Jadwiga", "Byrakówna", "Byrakówna, Jadwiga Byrakówna", "Kraśnik / Podlesie", "żona Andrzeja Boguty", [
    w(182, 1733, "współsprzedająca chałupę ze stodołą na Podlesiu za 106 zł", "Rezygnacja chałupy"),
])
merge_or_add("Jan", "Boguta", "Boguta, Jan Boguta", "Kraśnik / Podlesie", "uczciwy, sąsiad na Podlesiu", [
    w(182, 1733, "właściciel sąsiedniej chałupy i ogródka na Podlesiu", "Rezygnacja chałupy"),
])
merge_or_add("N.", "Zagórski", "Zagórski", "Kraśnik / Podlesie", "nieboszczyk, sąsiad na Podlesiu", [
    w(182, 1733, "były właściciel sąsiedniego ogródka na Podlesiu", "Rezygnacja chałupy"),
])
merge_or_add("Wojciech", "Żakowski", "Żakowski, Wojciech Żakowski [? / Latkowski]", "Kraśnik / Podlesie", "uczciwy, nabywca", [
    w(182, 1733, "nabywca chałupy ze stodołą na Podlesiu za 106 zł", "Rezygnacja chałupy"),
])
merge_or_add("Anna", "Bieńkówna", "Bieńkówna, Anna Bieńkówna", "Kraśnik / Podlesie", "żona Wojciecha Żakowskiego", [
    w(182, 1733, "współnabywczyni chałupy ze stodołą na Podlesiu za 106 zł", "Rezygnacja chałupy"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(182, 1733, "wójt przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
    w(183, 1733, "wójt, w którego domu zeznano kwitację dla Nosyna Słomowicza", "Kwitacja z ławki"),
])
merge_or_add("Jan", "Morel", "Morel, Jan Morel", "Kraśnik", "ławnik kraśnicki", [
    w(182, 1733, "ławnik przy intromisji chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Jan", "Ślosarczyk", "Ślosarczyk, Jan Ślosarczyk", "Kraśnik", "sługa miejski", [
    w(182, 1733, "sługa miejski ogłaszający intromisję chałupy Andrzeja Boguty", "Rezygnacja chałupy"),
])
merge_or_add("Nosyn", "Słomowicz", "Słomowicz, Nosyn Słomowicz [? / Nofsyn Słomowicz]", "Kraśnik", "starozakonny, nabywca ławki", [
    w(183, 1733, "nabywca trzech ćwierci ławki w szkole męskiej od sukcesorów Kendera", "Kwitacja z ławki"),
])
merge_or_add("Kender", "Eliaszowicz", "Eliaszowicz, Kender Eliaszowicz", "Kraśnik", "nieboszczyk, ojciec braci", [
    w(183, 1733, "poprzedni sprzedawca ławki w szkole męskiej", "Kwitacja z ławki"),
])
merge_or_add("Dawid", "Kenderowicz", "Kenderowicz, Dawid Kenderowicz", "Kraśnik", "niewierny, syn Kendera", [
    w(183, 1733, "kwitujący Nosyna Słomowicza z trzech ćwierci ławki", "Kwitacja z ławki"),
])
merge_or_add("Chaim", "Kenderowicz", "Kenderowicz, Chaim Kenderowicz", "Kraśnik", "niewierny, syn Kendera", [
    w(183, 1733, "kwitujący Nosyna Słomowicza z trzech ćwierci ławki", "Kwitacja z ławki"),
])
merge_or_add("Chaim młodszy", "Kenderowicz", "Kenderowicz, Chaim młodszy Kenderowicz", "Kraśnik", "niewierny, syn Kendera", [
    w(183, 1733, "kwitujący Nosyna Słomowicza z trzech ćwierci ławki", "Kwitacja z ławki"),
])
merge_or_add("Rosia", "Kendrowa", "Kendrowa, Rosia Kendrowa", "Kraśnik", "niewierna, czwarta siostra", [
    w(183, 1733, "współkwitująca Nosyna Słomowicza z trzech ćwierci ławki", "Kwitacja z ławki"),
])
merge_or_add("Berek", "Moskowicz", "Moskowicz, Berek Moskowicz", "Kraśnik", "niewierny, sąsiad w bóżnicy", [
    w(183, 1733, "posiadacz sąsiedniej ławki w szkole męskiej", "Kwitacja z ławki"),
])
merge_or_add("Chaim", "Moszkowicz", "Moszkowicz, Chaim Moszkowicz [? / Chaja Eliasowiczowa]", "Kraśnik", "niewierny, właściciel domu", [
    w(184, 1729, "właściciel domu, w którym odbył się sąd kondescencyjny 14 IX 1729", "Kondescencja"),
])
merge_or_add("Instytucja", "Konwent Kraśnicki Kanoników Regularnych", "Konwent Kraśnicki Kanoników Regularnych", "Kraśnik", "strona procesu kondescencyjnego", [
    w(184, 1729, "strona sporu z Ordynacją Zamoyską przed sądami grodzkimi", "Kondescencja"),
    w(185, 1729, "strona przedstawiająca prawa do gruntów i czynszów", "Dokończenie kondescencji"),
])
merge_or_add("Instytucja", "Ordynacja Zamoyska", "Ordynacja Zamoyska", "Zamość / Kraśnik", "strona procesu kondescencyjnego", [
    w(185, 1729, "strona w sporze kondescencyjnym z Konwentem Kraśnickim", "Dokończenie kondescencji"),
])
merge_or_add("Józef", "Kurdwanowski", "Kurdwanowski, Józef Kurdwanowski", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Józef", "Trzciński", "Trzciński, Józef Trzciński", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Karol", "Gostawski", "Gostawski, Karol Gostawski", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Kazimierz", "Bychawski", "Bychawski, Kazimierz Bychawski", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Łukasz", "Jaskółowicz", "Jaskółowicz, Łukasz Jaskółowicz, Łukasz Jaskółowicz [?]", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Antoni", "Nieciecki", "Nieciecki, Antoni Nieciecki", "Kraśnik / Lubelskie", "szlachetny, świadek", [
    w(184, 1729, "świadek sądu kondescencyjnego", "Kondescencja"),
])
merge_or_add("Jan", "Hankowski", "Hankowski, Jan Hankowski", "Lubelskie / Kraśnik", "woźny generalny", [
    w(184, 1729, "woźny generalny przy kondescencji sądów grodzkich", "Kondescencja"),
])

# #186–#190
merge_or_add("Kazimierz", "Borkowski", "Borkowski, Kazimierz Borkowski [? / Żółkowski]", "Zamość / Kraśnik", "plenipotent Ordynata", [
    w(186, 1729, "plenipotent Ordynata Zamoyskiego podczas kondescencji 14 IX 1729", "Reprodukcja przywilejów"),
])
merge_or_add("Szymon", "Zawacki", "Zawacki, Szymon Zawacki", "Kraśnik", "prepozyt Konwentu Kraśnickiego", [
    w(186, 1729, "prepozyt reprodukujący przywileje konwentu z lat 1468–1611", "Reprodukcja przywilejów"),
])
merge_or_add("Maciej", "Łagana", "Łagana, Maciej Łagana", "Modliborzyce / Kraśnik", "donator", [
    w(187, 1611, "rezygnujący dom konwentowi w 1611 r.", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Karwat", "Karwat, Jan Karwat [? / Garek]", "Kraśnik", "donator", [
    w(187, 1612, "wzmiankowany przy donacji dla konwentu w 1612 r.", "Sumariusz zapisów"),
])
merge_or_add("Adam", "Świątek", "Świątek, Adam Świątek", "Kraśnik", "donator", [
    w(187, 1612, "donator dla konwentu w 1612 r.", "Sumariusz zapisów"),
])
merge_or_add("Ewa", "Jedynakowa", "Jedynakowa, Ewa Jedynakowa", "Kraśnik", "wdowa po Stanisławie Jedynaku", [
    w(187, 1612, "donatorka domu konwentowi w 1612 r.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Jedynak", "Jedynak, Stanisław Jedynak", "Kraśnik", "nieboszczyk", [
    w(187, 1612, "były mąż Ewy Jedynakowej", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Ożimek", "Ożimek, Albert Ożimek", "Kraśnik", "mieszczanin kraśnicki", [
    w(187, 1614, "zapisujący 70 fl. konwentowi w 1614 r.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Płaszkiewicz", "Płaszkiewicz, Stanisław Płaszkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(187, 1614, "zapisujący 70 fl. (4 fl. czynszu) konwentowi w 1614 r.", "Sumariusz zapisów"),
    w(189, 1624, "zapisujący 250 fl. (20 fl. czynszu) w sumariuszu", "Sumariusz zapisów"),
])
merge_or_add("Agnieszka", "Świątkowa", "Świątkowa, Agnieszka Świątkowa", "Kraśnik", "żona Stanisława Płaszkiewicza", [
    w(187, 1614, "współzapisująca 70 fl. konwentowi w 1614 r.", "Sumariusz zapisów"),
])
merge_or_add("Piotr", "Kowal", "Kowal, Piotr Kowal, Ferrifaber", "Kraśnik", "kowal kraśnicki", [
    w(187, 1614, "sprzedający plac przy ul. Sandomierskiej za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("N.", "Więckowa", "Więckowa", "Kraśnik", "mieszczka kraśnicka", [
    w(187, 1614, "sprzedająca plac przed kościołem konwentu za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Stalmach", "Stalmach, Stanisław Stalmach", "Kraśnik", "krawiec kraśnicki", [
    w(187, 1614, "sprzedający plac konwentowi za 24 fl.", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Kuźniowa", "Kuźniowa, Katarzyna Kuźniowa", "Kraśnik", "wdowa po Janie Kuźni kowalu", [
    w(187, 1614, "rezygnująca plac przy bramie klasztornej za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Krzyżkowa", "Krzyżkowa, Katarzyna Krzyżkowa", "Kraśnik", "mieszczka kraśnicka", [
    w(187, 1614, "sprzedająca plac konwentowi za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Krycingówna", "Krycingówna, Zofia Krycingówna", "Kraśnik", "mieszczka kraśnicka", [
    w(187, 1614, "sprzedająca plac pod murem klasztornym za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Żmindzina", "Żmindzina, Zofia Żmindzina", "Kraśnik", "mieszczka kraśnicka", [
    w(188, 1614, "sprzedająca plac konwentowi za 12 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Barber", "Barber, Jan Barber", "Kraśnik", "konsul kraśnicki", [
    w(188, 1615, "zapisujący 100 fl. (6 fl. czynszu) w Rynku konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Kantorkowiczówna", "Kantorkowiczówna, Katarzyna Kantorkowiczówna", "Kraśnik", "żona Jana Barbera", [
    w(188, 1615, "współzapisująca 100 fl. konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Adam", "Kantorkiewicz", "Kantorkiewicz, Adam Kantorkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(188, 1615, "rezygnujący ogród konwentowi za 8 grzywien", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Łapata", "Łapata, Albert Łapata [? / Zapata]", "Kraśnik", "mieszczanin kraśnicki", [
    w(188, 1617, "zapisujący 50 fl. (3 fl. czynszu) Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Nagórszczanka", "Nagórszczanka, Zofia Nagórszczanka", "Kraśnik", "żona Alberta Łapaty", [
    w(188, 1617, "współzapisująca 50 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Młynek", "Młynek, Albert Młynek", "Kraśnik", "mieszczanin kraśnicki", [
    w(188, 1620, "zapisujący czynsz Bractwu Różańcowemu w Rynku", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Mały", "Mały, Marcin Mały, Martinus Parvus", "Kraśnik", "mieszczanin kraśnicki", [
    w(188, 1620, "zapisujący 50 fl. (3 fl. czynszu) Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Mikołaj", "Brona", "Brona, Mikołaj Brona", "Kraśnik", "mieszczanin kraśnicki", [
    w(188, 1621, "donator dla kościoła św. Ducha", "Sumariusz zapisów"),
])
merge_or_add("Agnieszka", "Bronowa", "Bronowa, Agnieszka Bronowa", "Kraśnik", "żona Mikołaja Brony", [
    w(188, 1621, "współdonatorka dla kościoła św. Ducha", "Sumariusz zapisów"),
])
merge_or_add("Jan Baptysta", "Malonowski", "Malonowski, Jan Baptysta Malonowski, Jan Malonowski", "Kraśnik", "ks. przeor Konwentu Kraśnickiego", [
    w(188, 1624, "przeor konwentu w zapisie z 1624 r.", "Sumariusz zapisów"),
    w(189, 1624, "przeor konwentu i prefekt Bractwa Różańcowego", "Sumariusz zapisów"),
    w(190, 1625, "sprzedający dom po Janie Danielaku za 300 fl.", "Sumariusz zapisów"),
    w(195, 1635, "sprzedający rolę Danielowską Szymonowi Kwiechowiczowi za 1200 fl.", "Sumariusz zapisów"),
    w(196, 1636, "sprzedający rolę Wieczorkowską organiście Albertowi Giżykowi", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Szymkowski", "Szymkowski, Andrzej Szymkowski", "Kraśnik", "konsul i wójt kraśnicki", [
    w(189, 1624, "konsul zapisujący 50 fl. (4 fl. czynszu) Bractwu", "Sumariusz zapisów"),
    w(192, 1631, "zapisujący 50 fl. (4 fl. czynszu) z legatu Anny Rylskiej", "Sumariusz zapisów"),
    w(193, 1632, "wójt zapisujący 100 fl. (8 fl. czynszu) konwentowi", "Sumariusz zapisów"),
    w(195, 1635, "zapisujący 200 fl. (14 fl. czynszu) na niwie Górakowskiej", "Sumariusz zapisów"),
    w(196, 1638, "zapisujący 100 fl. (7 fl. czynszu) konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Bartłomiej", "Kraniec", "Kraniec, Bartłomiej Kraniec", "Kraśnik", "mieszczanin kraśnicki", [
    w(189, 1624, "zapisujący 50 fl. (4 fl. czynszu) Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Marianna", "Krancowa", "Krancowa, Marianna Krancowa", "Kraśnik", "żona Bartłomieja Kranca", [
    w(189, 1624, "współzapisująca 50 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Tkacz", "Tkacz, Marcin Tkacz", "Kraśnik", "nieboszczyk, testator", [
    w(189, 1624, "legujący 250 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Batkowicz", "Batkowicz, Jan Batkowicz", "Kraśnik", "wójt kraśnicki", [
    w(189, 1624, "wójt obecny przy sprzedaży roli Szymonowi Kwiechowiczowi", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Biarkowicz", "Biarkowicz, Jakub Biarkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(189, 1624, "ławnik obecny przy sprzedaży roli", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Fox", "Fox, Jan Fox", "Kraśnik", "ławnik / mieszczanin kraśnicki", [
    w(189, 1624, "obecny przy sprzedaży roli", "Sumariusz zapisów"),
    w(196, 1636, "kupujący dwie niwki Włochowską i Płaksińską za 160 fl.", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Gryzakowski", "Gryzakowski, Andrzej Gryzakowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(189, 1624, "obecny przy sprzedaży roli", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Kwiechowicz", "Kwiechowicz, Szymon Kwiechowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(189, 1624, "nabywca roli za 200 fl.", "Sumariusz zapisów"),
    w(195, 1635, "nabywca roli Danielowskiej za 1200 fl.", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Świątkowicz", "Świątkowicz, Albert Świątkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(189, 1624, "zapisujący 8 fl. czynszu Bractwu", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Żakowicz", "Żakowicz, Jakub Żakowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(190, 1624, "nabywca placu od Bractwa za 70 grzywien", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Pilaszkiewicz", "Pilaszkiewicz, Jakub Pilaszkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(190, 1624, "zapisujący 50 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Paweł", "Dura", "Dura, Paweł Dura", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(190, 1624, "zapisujący 50 fl. (4 fl. czynszu) na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Kowalczyk", "Kowalczyk, Albert Kowalczyk", "Kraśnik / Piasek", "donator", [
    w(190, 1624, "darujący łąkę na Piasku Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Wawrzyniec", "Czepek", "Czepek, Wawrzyniec Czepek", "Kraśnik", "mieszczanin kraśnicki", [
    w(190, 1624, "nabywca niwy Bractwa za 60 fl.", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Tarnowski", "Tarnowski, Albert Tarnowski", "Kraśnik", "ks. prepozyt", [
    w(190, 1625, "prepozyt sprzedający dom po Janie Danielaku za 300 fl.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Danielak", "Danielak, Stanisław Danielak", "Kraśnik", "mieszczanin kraśnicki", [
    w(190, 1625, "strona zrzeczenia się majątku po Janie Danielaku", "Sumariusz zapisów"),
])
merge_or_add("Krzysztof", "Sukiennik", "Sukiennik, Krzysztof Sukiennik", "Kraśnik", "mieszczanin kraśnicki", [
    w(190, 1625, "obdarowany domem z legatu kościelnego", "Sumariusz zapisów"),
])
merge_or_add("N.", "Czastkowska", "Czastkowska", "Kraśnik", "mieszczka kraśnicka", [
    w(190, 1626, "skwitowana z wykonania testamentu ojca", "Sumariusz zapisów"),
])
merge_or_add("Dorota", "Moskwina", "Moskwina, Dorota Moskwina", "Kraśnik", "wdowa po Albercie Moskwie", [
    w(190, 1626, "skwitowana z legatu 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Mikołaj", "Kowal", "Kowal, Mikołaj Kowal, Ferrifaber", "Kraśnik", "kowal kraśnicki", [
    w(190, 1626, "nabywca domu po Jakubie Kantorkowiczu za 120 fl.", "Sumariusz zapisów"),
])

# #191–#195
merge_or_add("Łukasz", "Tarnowski", "Tarnowski, Łukasz Tarnowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(191, 1626, "nabywca domu za 80 fl.", "Sumariusz zapisów"),
])
merge_or_add("Małgorzata", "Piwowarkowa", "Piwowarkowa, Małgorzata Piwowarkowa", "Kraśnik", "wdowa po Albercie Piwowarku", [
    w(191, 1627, "skwitowana z legatu 50 fl. Bractwu", "Sumariusz zapisów"),
])
merge_or_add("Paweł", "Duracz", "Duracz, Paweł Duracz", "Kraśnik", "mieszczanin kraśnicki", [
    w(191, 1627, "przenoszący 50 fl. zapisu Bractwa na ogród (1627, 1630)", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Krypkowa", "Krypkowa, Katarzyna Krypkowa", "Kraśnik", "testatorka", [
    w(191, 1627, "legująca 50 fl. ołtarzowi Narodzenia Pańskiego", "Sumariusz zapisów"),
])
merge_or_add("Ks.", "Vitus", "Vitus", "Kraśnik", "przeor konwentu", [
    w(191, 1630, "przeor konwentu w zapisach z lat 1630–1631", "Sumariusz zapisów"),
])
merge_or_add("Adam", "Stogniew", "Stogniew, Adam Stogniew, Adam Stogniew dictus Kamiński", "Kraśnik", "mieszczanin kraśnicki", [
    w(191, 1630, "zapisujący 50 fl. (4 fl. czynszu) na domu w Rynku", "Sumariusz zapisów"),
    w(192, 1631, "zapisujący 100 fl. (8 fl. czynszu) konwentowi", "Sumariusz zapisów"),
    w(193, 1633, "zapisujący 100 fl. konwentowi z żoną Zofią Barczówną", "Sumariusz zapisów"),
    w(194, 1634, "zapisujący 200 fl. z legatu Mogilnickiej i Rylskiej", "Sumariusz zapisów"),
    w(195, 1635, "odnawiający zapis 100 fl. dla szpitala", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Tokarz", "Tokarz, Marcin Tokarz", "Kraśnik", "nieboszczyk, testator", [
    w(191, 1631, "legujący 300 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Giżyk", "Giżyk, Albert Giżyk", "Kraśnik", "organista kraśnicki, mieszczanin", [
    w(191, 1631, "zapisujący 100 fl. (8 fl. czynszu) Bractwu", "Sumariusz zapisów"),
    w(192, 1631, "zapisujący 100 fl. z legatu Anny Rylskiej", "Sumariusz zapisów"),
    w(196, 1636, "organista kraśnicki kupujący rolę Wieczorkowską za 50 fl.", "Sumariusz zapisów"),
    w(197, 1638, "zapisujący 200 fl. konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Dorota", "Giżykowa", "Giżykowa, Dorota Giżykowa", "Kraśnik", "żona Alberta Giżyka", [
    w(191, 1631, "współzapisująca 100 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Dorota", "Skroczkowa", "Skroczkowa, Dorota Skroczkowa", "Kraśnik", "donatorka szpitalna", [
    w(191, 1631, "przekazująca 100 fl. szpitalowi ubogich", "Sumariusz zapisów"),
    w(192, 1631, "przekazująca 140 fl. ubogim szpitalnym", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Sienkiewicz", "Sienkiewicz, Jan Sienkiewicz", "Kraśnik", "piekarz kraśnicki", [
    w(191, 1631, "wzmiankowany przy ogrodach szpitalnych", "Sumariusz zapisów"),
])
merge_or_add("Anna", "Rylska", "Rylska, Anna Rylska", "Kraśnik", "szlachetna, fundatorka legatu", [
    w(192, 1631, "fundatorka legatów dla konwentu i Bractwa Różańcowego", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Kwaskowicz", "Kwaskowicz, Marcin Kwaskowicz", "Kraśnik", "konsul kraśnicki", [
    w(192, 1631, "zapisujący 5 fl. czynszu na domu w Rynku", "Sumariusz zapisów"),
    w(193, 1632, "konsul w rozliczeniu testamentu Wincentego Rybatkowicza", "Sumariusz zapisów"),
])
merge_or_add("Vitus", "Wnuczkowski", "Wnuczkowski, Vitus Wnuczkowski", "Kraśnik", "ks. prefekt różańcowy", [
    w(192, 1632, "prefekt różańcowy kwitujący zapis 50 fl.", "Sumariusz zapisów"),
])
merge_or_add("Dorota", "Kuczowiczowa", "Kuczowiczowa, Dorota Kuczowiczowa", "Kraśnik", "siostra Macieja Dziedzica", [
    w(192, 1632, "legująca 50 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Goraszkiewicz", "Goraszkiewicz, Albert Goraszkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(192, 1632, "skwitowany ze 100 fl. legatu Anny Rylskiej", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Butta", "Butta, Jan Butta", "Kraśnik", "mieszczanin kraśnicki", [
    w(192, 1632, "zapisujący 50 fl. (4 fl. czynszu) Bractwu", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Gisarkowicz", "Gisarkowicz, Jakub Gisarkowicz", "Kraśnik", "konsul kraśnicki", [
    w(193, 1632, "konsul w rozliczeniu testamentu Wincentego Rybatkowicza", "Sumariusz zapisów"),
])
merge_or_add("Wincenty", "Rybatkowicz", "Rybatkowicz, Wincenty Rybatkowicz", "Kraśnik", "nieboszczyk", [
    w(193, 1632, "testator zapisujący legat Bractwu i szpitalowi", "Sumariusz zapisów"),
])
merge_or_add("Marek", "Rybatkowicz", "Rybatkowicz, Marek Rybatkowicz", "Kraśnik", "ks. rektor szkoły kraśnickiej", [
    w(193, 1632, "rektor szkoły kraśnickiej wykonujący testament Wincentego Rybatkowicza", "Sumariusz zapisów"),
])
merge_or_add("Heliasz", "Rybatkowicz", "Rybatkowicz, Heliasz Rybatkowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(193, 1632, "współkwitowany przy testamencie Wincentego Rybatkowicza", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Orłowicz", "Orłowicz, Andrzej Orłowicz", "Kraśnik", "ks.", [
    w(193, 1632, "kwitujący 50 fl. dla szpitala", "Sumariusz zapisów"),
])
merge_or_add("Grzegorz", "Ciechowicz", "Ciechowicz, Grzegorz Ciechowicz", "Kraśnik", "ks.", [
    w(193, 1632, "kwitujący 50 fl. dla szpitala", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Budka", "Budka, Stanisław Budka", "Kraśnik", "mieszczanin kraśnicki", [
    w(193, 1632, "zapisujący 50 fl. (4 fl. czynszu) ubogim szpitala", "Sumariusz zapisów"),
])
merge_or_add("Tomasz", "Kamiński", "Kamiński, Tomasz Kamiński", "Kraśnik", "mieszczanin kraśnicki", [
    w(193, 1632, "skwitowany z 50 fl. legatu Doroty Moskwiny", "Sumariusz zapisów"),
])
merge_or_add("Herkulan", "Wybranowski", "Wybranowski, Herkulan Wybranowski", "Kraśnik", "ks. zakrystian", [
    w(193, 1633, "zakrystian kwitujący Jana Jardzyka", "Sumariusz zapisów"),
    w(196, 1636, "kwitujący Bartłomieja Płaksę ze 100 fl.", "Sumariusz zapisów"),
    w(199, 1640, "sprzedający plac Pawłowi Niedbałce za 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Jardzyk", "Jardzyk, Jan Jardzyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(193, 1633, "skwitowany z legatu Anny Janasówny", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Barczówna", "Barczówna, Zofia Barczówna", "Kraśnik", "żona Adama Stogniewa", [
    w(193, 1633, "współzapisująca 100 fl. konwentowi", "Sumariusz zapisów"),
    w(194, 1634, "współzapisująca 200 fl. z legatu Mogilnickiej i Rylskiej", "Sumariusz zapisów"),
])
merge_or_add("Michał", "Zdyb", "Zdyb, Michał Zdyb", "Kraśnik", "mieszczanin kraśnicki", [
    w(194, 1634, "zapisujący 50 fl. ubogim szpitala kraśnickiego", "Sumariusz zapisów"),
])
merge_or_add("Bartłomiej", "Janczek", "Janczek, Bartłomiej Janczek", "Kraśnik", "mieszczanin kraśnicki", [
    w(194, 1634, "zapisujący 50 fl. ubogim szpitala kraśnickiego", "Sumariusz zapisów"),
])
merge_or_add("Albert", "Janaszkiewicz", "Janaszkiewicz, Albert Janaszkiewicz", "Kraśnik", "konserwator i przeor bractwa", [
    w(194, 1634, "konserwator Bractwa Różańcowego", "Sumariusz zapisów"),
    w(199, 1641, "przeor bractwa sprzedający plac Jakubowi Łazikowi za 60 fl.", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Jurkiewicz", "Jurkiewicz, Andrzej Jurkiewicz", "Kraśnik", "konserwator bractwa, mieszczanin", [
    w(194, 1634, "konserwator Bractwa Różańcowego", "Sumariusz zapisów"),
    w(198, 1639, "zapisujący 50 fl. (3 fl. 13 gr czynszu) na ul. Kościelnej", "Sumariusz zapisów"),
])
merge_or_add("Marianna", "Stachanka", "Stachanka, Marianna Stachanka", "Kraśnik", "żona Kaspra Broniewskiego", [
    w(194, 1634, "zapisująca 200 fl. (8 fl. czynszu) na domu w Rynku", "Sumariusz zapisów"),
])
merge_or_add("Kasper", "Broniewski", "Broniewski, Kasper Broniewski", "Kraśnik", "tkacz kraśnicki", [
    w(194, 1634, "mąż Marianny Stachanki", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Mitek", "Mitek, Marcin Mitek", "Kraśnik", "prowizor szpitala", [
    w(195, 1635, "prowizor szpitala przy odnowieniu zapisu Adama Stogniewa", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Ostrogacz", "Ostrogacz, Szymon Ostrogacz", "Kraśnik", "prowizor szpitala", [
    w(195, 1635, "prowizor szpitala przy odnowieniu zapisu Adama Stogniewa", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Pistoris", "Pistoris, Jakub Pistoris, Jakub Antoni Pistoris", "Kraśnik", "ks. przeor różańcowy", [
    w(195, 1635, "sprzedający rolę Danielowską za 1200 fl.", "Sumariusz zapisów"),
    w(196, 1636, "przeor różańcowy sprzedający rolę Wieczorkowską", "Sumariusz zapisów"),
    w(199, 1640, "sprzedający plac Pawłowi Niedbałce za 100 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Daniłek", "Daniłek, Jan Daniłek", "Kraśnik", "nieboszczyk", [
    w(195, 1635, "legujący rolę Danielowską konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Kuczowicz", "Kuczowicz, Andrzej Kuczowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(195, 1635, "zapisujący 50 fl. z legatu Doroty Moskwiny", "Sumariusz zapisów"),
])
merge_or_add("Zofia", "Kwabówna", "Kwabówna, Zofia Kwabówna", "Kraśnik", "żona Andrzeja Kuczowicza", [
    w(195, 1635, "współzapisująca 50 fl. z legatu Doroty Moskwiny", "Sumariusz zapisów"),
])

# #196–#200
merge_or_add("Bartłomiej", "Płaksa", "Płaksa, Bartłomiej Płaksa", "Kraśnik", "mieszczanin kraśnicki", [
    w(196, 1636, "skwitowany ze 100 fl. testamentu Katarzyny Kochanówny", "Sumariusz zapisów"),
])
merge_or_add("Katarzyna", "Kochanówna", "Kochanówna, Katarzyna Kochanówna", "Kraśnik", "żona Bartłomieja Płaksy", [
    w(196, 1636, "testatorka 100 fl. konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Daniel", "Struga", "Struga, Daniel Struga", "Kraśnik", "mieszczanin kraśnicki", [
    w(196, 1636, "zapisujący 100 fl. (8 fl. czynszu) na ul. Lubelskiej", "Sumariusz zapisów"),
])
merge_or_add("N.", "Janaszkiewicz", "Janaszkiewicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1638, "zapisujący 7 fl. czynszu na roli Kozicowskiej", "Sumariusz zapisów"),
])
merge_or_add("Jadwiga", "Janaszkiewiczowa", "Janaszkiewiczowa, Jadwiga Janaszkiewiczowa", "Kraśnik", "mieszczka kraśnicka", [
    w(197, 1638, "współzapisująca 7 fl. czynszu na roli Kozicowskiej", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Baśkowski", "Baśkowski, Marcin Baśkowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1638, "zapisujący 100 fl. (7 fl. czynszu) konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Kasper", "Bronowski", "Bronowski, Kasper Bronowski", "Kraśnik / Podlesie", "malarz (Pictor)", [
    w(197, 1638, "malarz zapisujący 130 fl. na Podlesiu i darujący plac w Rynku za 170 fl.", "Sumariusz zapisów"),
])
merge_or_add("Jadwiga", "Krygowa", "Krygowa, Jadwiga Krygowa", "Kraśnik / Podlesie", "wdowa po Albercie Krygu", [
    w(197, 1638, "zapisująca 50 fl. (4 fl. czynszu) na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Andrzej", "Tarnowski", "Tarnowski, Andrzej Tarnowski", "Kraśnik", "ks.", [
    w(197, 1638, "kwitujący Jana Rymarczyka z ogrodu Dubczowskiego", "Sumariusz zapisów"),
])
merge_or_add("Bartłomiej", "Kwiechowicz", "Kwiechowicz, Bartłomiej Kwiechowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1638, "współkwitujący Jana Rymarczyka", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Rymarczyk", "Rymarczyk, Jan Rymarczyk", "Kraśnik / Podlesie", "mieszczanin kraśnicki", [
    w(197, 1638, "skwitowany z ogrodu Dubczowskiego na Podlesiu", "Sumariusz zapisów"),
])
merge_or_add("Augustyn", "Sudołowski", "Sudołowski, Augustyn Sudołowski [? / Ludoracki]", "Kraśnik", "ks.", [
    w(197, 1638, "sprzedający grunt Komorowski Stanisławowi Betzyckiemu za 350 fl.", "Sumariusz zapisów"),
])
merge_or_add("Stanisław", "Betzycki", "Betzycki, Stanisław Betzycki", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1638, "kupujący grunt Komorowski za 350 fl.", "Sumariusz zapisów"),
    w(198, 1639, "kupujący grunt Korwowski za 150 fl.", "Sumariusz zapisów"),
])
merge_or_add("Mikołaj", "Młynarczyk", "Młynarczyk, Mikołaj Młynarczyk", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1638, "zapisujący 50 fl. (4 fl. czynszu) Bractwu", "Sumariusz zapisów"),
])
merge_or_add("Szymon", "Laskowski", "Laskowski, Szymon Laskowski", "Kraśnik", "mieszczanin kraśnicki", [
    w(197, 1639, "zapisujący 50 fl. (3 fl. 13 gr czynszu) Bractwu", "Sumariusz zapisów"),
    w(198, 1639, "zabezpieczający czynsz na ul. Lubelskiej", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Betzycki", "Betzycki, Jan Betzycki", "Kraśnik", "mieszczanin kraśnicki", [
    w(198, 1639, "zapisujący 100 fl. dla szpitala z testamentu Zachariasza Rzewuskiego", "Sumariusz zapisów"),
])
merge_or_add("Zachariasz", "Rzewuski", "Rzewuski, Zachariasz Rzewuski", "Kraśnik", "szlachetny, nieboszczyk", [
    w(198, 1639, "testator 100 fl. dla szpitala kraśnickiego", "Sumariusz zapisów"),
])
merge_or_add("Jan", "Młoczek", "Młoczek, Jan Młoczek", "Kraśnik", "mieszczanin kraśnicki", [
    w(198, 1640, "zapisujący 100 fl. (7 fl. czynszu) na domu w Rynku", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Starzyński", "Starzyński, Marcin Starzyński", "Kraśnik", "cyrulik (Chirurgus)", [
    w(198, 1640, "cyrulik zapisujący 100 fl. (7 fl. czynszu) konwentowi", "Sumariusz zapisów"),
])
merge_or_add("Wawrzyniec", "Nogay", "Nogay, Wawrzyniec Nogay", "Kraśnik", "mieszczanin kraśnicki", [
    w(198, 1640, "zapisujący 150 fl. (10 fl. 15 gr czynszu) na ul. Lubelskiej", "Sumariusz zapisów"),
])
merge_or_add("Marcin", "Konedorowicz", "Konedorowicz, Marcin Konedorowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(198, 1640, "zapisujący 50 fl. konwentowi", "Sumariusz zapisów"),
    w(199, 1640, "zabezpieczający czynsz 3 fl. 15 gr na domu własnym", "Sumariusz zapisów"),
    w(200, 1640, "dublet wpisu ze skanu #199", "Dublet mikrofilmu"),
])
merge_or_add("Szymon", "Kulepa", "Kulepa, Szymon Kulepa", "Kraśnik", "mieszczanin kraśnicki", [
    w(199, 1640, "zapisujący 50 fl. (3 fl. 15 gr czynszu) ubogim", "Sumariusz zapisów"),
])
merge_or_add("Maciej", "Kirczak", "Kirczak, Maciej Kirczak", "Kraśnik", "mieszczanin kraśnicki", [
    w(199, 1640, "zapisujący 32 fl. (2 fl. czynszu) na ul. Kościelnej", "Sumariusz zapisów"),
])
merge_or_add("Paweł", "Niedbałka", "Niedbałka, Paweł Niedbałka", "Kraśnik", "mieszczanin kraśnicki", [
    w(199, 1640, "kupujący plac za 100 fl. (7 fl. czynszu)", "Sumariusz zapisów"),
    w(200, 1640, "dublet wpisu ze skanu #199", "Dublet mikrofilmu"),
])
merge_or_add("Marcin", "Kurasowicz", "Kurasowicz, Marcin Kurasowicz", "Kraśnik", "mieszczanin kraśnicki", [
    w(199, 1640, "skwitowany z 80 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])
merge_or_add("Jakub", "Łazik", "Łazik, Jakub Łazik", "Kraśnik", "krawiec kraśnicki", [
    w(199, 1641, "krawiec kupujący plac w Rynku za 60 fl.", "Sumariusz zapisów"),
    w(200, 1641, "dublet wpisu ze skanu #199", "Dublet mikrofilmu"),
])
merge_or_add("Jakub", "Paczek", "Paczek, Jakub Paczek", "Kraśnik", "mieszczanin kraśnicki", [
    w(199, 1641, "zapisujący 60 fl. Bractwu Różańcowemu", "Sumariusz zapisów"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part8.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part8.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part8.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part8.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
