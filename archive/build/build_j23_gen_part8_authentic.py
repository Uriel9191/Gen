import csv
import json

with open("gen_data_j23_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}

def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        merged_vars = list(dict.fromkeys(existing_vars + new_vars))
        p["wariant_nazwiska"] = ", ".join(merged_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w in wystapienia_nowe:
            if not any(ew["skan"] == w["skan"] and ew["rola"] == w["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w)
            existing_skans.add(w["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w["rok"]) for w in p["wystapienia"] if str(w["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w["skan"] for w in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w["rok"]) for w in wystapienia_nowe if str(w["rok"]).isdigit()})
        min_rok = years[0] if years else 1680
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant,
            "skany_list": skany_list,
            "skany_roboczo": skany_roboczo,
            "min_rok": min_rok,
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
        }
        gen_data.append(rec)
        by_key[key] = rec

def w(skan, rok, zapis, rola, ctx):
    return {"skan": skan, "rok": str(rok), "zapis_oryginalny": zapis, "rola": rola, "kwota_ctx": ctx}

entries = [
    ("Marek", "Ulanowski Żyd", "", "Kraśnik", "Manifestujący przeciwko Janowi Raganowi o 20 złp z litkupu (1680)", [w(176, 1680, "Marek Ulanowski Judaeus", "Manifestujący", "20 złp z litkupu")]),
    ("Jan", "Ragan", "", "Kraśnik", "Pozwany przez Żyda Marka Ulanowskiego o 20 złp (1680)", [w(176, 1680, "Joannes Ragan", "Pozwany", "20 złp z litkupu")]),
    ("Maciej", "Dadek", "[Dadek?]", "Kraśnik", "Powód przeciwko Janowi Słabzykowi o grunt (1680)", [w(176, 1680, "Mathias Dadek [?]", "Powód", "Spór o grunt")]),
    ("Jan", "Słabzyk", "[Słabyk?]", "Kraśnik", "Pozwany o grunt przez Macieja Dadka (1680)", [w(176, 1680, "Joannes Słabzyk [Słabyk?]", "Pozwany", "Dawność czterech lat")]),
    ("Wodzonek", "(nieznany z imienia)", "[Wodzońko?]", "Kraśnik", "Oskarżony o szkodę w życie i prosie Kiechanka (1680)", [w(177, 1680, "Wodzonek [Wodzońko?]", "Sprawca szkody", "6 snopków prosa")]),
    ("Jan", "Pałka", "alias Szałki, [Szałkowski?]", "Kraśnik", "Protestujący przeciwko Wojciechowi Kiechankowi o ćwierć gruntu (1680)", [w(177, 1680, "Jan Pałka alias Szałki [Szałkowski?]", "Protestujący", "Ćwierć gruntu")]),
    ("Wojciech", "Kiechanek", "", "Kraśnik", "Pozwany przez Jana Pałkę o zajęcie ćwierci gruntu (1680)", [w(177, 1680, "Albertus Kiechanek", "Pozwany", "Ćwierć gruntu")]),
    ("Wawrzyniec", "Rodzonek", "", "Kraśnik", "Pozwany przez Kiechanka i powód w sprawie cielęcia (1680)", [w(177, 1680, "Rodzonek", "Pozwany", "Szkoda w ogrodzie"), w(178, 1680, "Rodzonek", "Skazany", "Przeprosiny i nakłady"), w(182, 1680, "Laurentius Rodzonek", "Powód", "Spór o cielę")]),
    ("Jan", "Wilczek", "", "Kraśnik", "Powód przeciwko Andrzejowi Pankowi o szkody w ogrodzie (1680)", [w(178, 1680, "Joannes Wilczek", "Powód", "Szkoda w ogrodzie"), w(179, 1680, "Joannes Wilczek", "Powód", "Wyrok 2 grzywny na Panka")]),
    ("Andrzej", "Panek", "", "Kraśnik", "Skazany na 2 grzywny w sprawie Jana Wilczka (1680)", [w(178, 1680, "Andreas Panek", "Pozwany", "Dylacja"), w(179, 1680, "Andreas Panek", "Skazany", "2 grzywny i zwrot szkody")]),
    ("Sebastian", "Jasiewicz", "[Jaskiewicz?]", "Kraśnik", "Świadek Wojciecha Bartoszka o 55 złp za ćwierć roli (1680)", [w(178, 1680, "Sebastian Jasiewicz [Jaskiewicz?]", "Świadek", "55 złp za ćwierć roli"), w(179, 1680, "Sebastian Jasiewicz", "Świadek", "Dokończenie zeznania")]),
    ("Jan", "Wrzosek", "", "Kraśnik", "Powód przeciwko Wojciechowi Bartoszkowi o ćwierć roli po Ziółkowskim (1680)", [w(179, 1680, "Joannes Wrzosek", "Powód", "Sukcesja po Ziółkowskim")]),
    ("Wojciech", "Burka", "[Burka?]", "Kraśnik", "Powód przeciwko Adamowi Pesikowi (1680)", [w(179, 1680, "Albertus Burka [?]", "Powód", "Spór z Adamem Pesikiem")]),
    ("Adam", "Pesik", "", "Kraśnik", "Pozwany przez Wojciecha Burkę i mąż świadka Agnieszki (1680)", [w(179, 1680, "Adamus Pesik", "Pozwany", "Spór z Burką"), w(184, 1680, "Adam Pesik", "Mąż świadka", "Mąż Agnieszki")]),
    ("Cecylia", "Gucka", "", "Kraśnik", "Żona Grzegorza Guckiego, kładąca areszt na 7 złp 15 gr (1680)", [w(180, 1680, "Cecilia consors Greg. Gucki", "Aresztująca", "7 złp 15 gr za skradzione płótno")]),
    ("Tomasz", "Pałczyński", "[Pałka?]", "Kraśnik", "Poszkodowany w ogrodzie przez bydło Pesika (1680)", [w(180, 1680, "Tomasz Pałczyński [Pałka?]", "Poszkodowany", "Wizja szkody w ogrodzie")]),
    ("Stanisław", "Sołecki", "", "Kraśnik", "Pozwany o pogróżki zabicia i uczestnik wpisu radzieckiego (1680)", [w(182, 1680, "Stanislaus Sołecki", "Pozwany", "Pogróżki wobec Kominkowica"), w(196, 1680, "Stanisław Sołecki", "Uczestnik", "Wpis radziecki")]),
    ("Szymon", "Sołecki", "", "Kraśnik", "Pozwany o pogróżki zabicia wobec Wojciecha Kominkowica (1680)", [w(182, 1680, "Simon Sołecki", "Pozwany", "Pogróżki wobec Kominkowica")]),
    ("Stanisław", "Raciborkowic", "", "Kraśnik", "Nabywca placu w Rynku od wdowy Ewy Starzyńskiej za 12 złp (1680)", [w(182, 1680, "Stanislaus Raciborkowic", "Kupujący", "Plac w Rynku za 12 złp"), w(183, 1680, "Stanislaus Raciborkowic", "Kupujący", "Czystopis litkupu")]),
    ("Ewa", "Starzyńska alias Szalicha", "Starzyńska", "Kraśnik", "Wdowa po Marcinie Starzyńskim, sprzedająca plac w Rynku (1680)", [w(182, 1680, "Eva Starzyńska", "Sprzedająca", "Plac w Rynku"), w(183, 1680, "Eva Starzyńska Vidua", "Sprzedająca", "Plac przy ul. Rynkowej")]),
    ("Martyn", "Starzyński", "Marcin Starzyński", "Kraśnik", "Zmarły mąż Ewy Starzyńskiej (przed 1680)", [w(183, 1680, "Martini Starzyński", "Mąż (zmarły)", "Plac w Rynku")]),
    ("Wilczkowa", "(wdowa po Tomaszu)", "", "Grzebień [?] / Kraśnik", "Wdowa po młynarzu Tomaszu, kwitująca Wojciecha Brząka z 45 złp (1680)", [w(183, 1680, "Wilczkowa consors olim Thomae Molitoris", "Kwitująca", "45 złp za ćwierć roli")]),
    ("Bartosz", "Wilczek", "", "Kraśnik", "Syn młynarza Tomasza i Wilczkowej (1680)", [w(183, 1680, "Bartosz Wilczek", "Syn kwitującej", "Asysta przy kwitacji 45 złp")]),
    ("Jędrzej", "Wilczek", "", "Kraśnik", "Syn młynarza Tomasza i Wilczkowej (1680)", [w(183, 1680, "Jędrzej Wilczek", "Syn kwitującej", "Asysta przy kwitacji 45 złp")]),
    ("Piotr", "Wilczek", "", "Kraśnik", "Syn młynarza Tomasza i Wilczkowej (1680)", [w(183, 1680, "Piotr Wilczek", "Syn kwitującej", "Asysta przy kwitacji 45 złp")]),
    ("Wojciech", "Brząk", "[Brzęk?]", "Kraśnik (Przedmieście)", "Kwitowany z 45 złp za ćwierć roli przez wdowę Wilczkową (1680)", [w(183, 1680, "Albertus Brząk [Brzęk?]", "Kwitowany", "45 złp za ćwierć roli")]),
    ("Czeszkowicowa", "(wdowa)", "", "Kraśnik", "Wdowa poszkodowana w ogrodzie (7 zagonów pasternaku, 1680)", [w(183, 1680, "Czeszkowicowa Vidua", "Poszkodowana", "7 zagonów pasternaku")]),
    ("Maciej", "Szypuła", "[Czapla?]", "Kraśnik", "Właściciel świń, które zniszczyły pasternak Czeszkowicowej (1680)", [w(183, 1680, "Maciej Szypuła [Czapla?]", "Sprawca szkody", "Szkoda w pasternaku")]),
    ("Wojciech", "Kozaj", "", "Kraśnik (Przedmieście)", "Protestujący przeciwko rajcy Pawłowi Chmarowicowi o pobicie i pozwany o parobka (1680)", [w(184, 1680, "Albertus Kozaj", "Protestujący", "Pobicie szablą i drągiem; 7 zagonów jarzyn"), w(195, 1680, "Albertus Kozaj", "Pozwany", "Spór z Chobelewskim o parobka")]),
    ("Paweł", "Chmarowic", "", "Kraśnik", "Rajca kraśnicki oskarżony o pobicie Wojciecha Kozaja i szkodę w jarzynach (1680)", [w(184, 1680, "Paulus Chmarowic Consul", "Sprawca pobicia", "Pobicie Kozaja i szkoda 7 zagonów")]),
    ("Agnieszka", "Pesikowa", "", "Kraśnik", "Żona Adama Pesika, świadek Wojciecha Kozaja (1680)", [w(184, 1680, "Agnieszka małżonka Adama Pesika", "Świadek", "Pobicie Kozaja przez Chmarowica"), w(185, 1680, "Agnieszka Pesikowa", "Świadek", "Dokończenie zeznania")]),
    ("Maryna", "Salabudzina", "", "Kraśnik", "Żona Stanisława Salabugi, pomówiona o czary (branie ziemi z drogi, 1680)", [w(185, 1680, "Marina Salabudzina", "Powódka / oskarżona", "Spór o czary z Muszyną"), w(186, 1680, "Maryna Salabudzina", "Powódka", "Wyrok o zadanie czarów")]),
    ("Stanisław", "Salabuga", "", "Kraśnik", "Mąż Maryny Salabudziny, powód w sprawie o zadanie czarów (1680)", [w(186, 1680, "Stanislaus Salabuga", "Powód", "Spór z Muchową i Muszyną")]),
    ("Maryna", "Muszyna", "", "Kraśnik", "Pozwana przez Salabugów w sprawie o zadanie czarów (1680)", [w(185, 1680, "Muszyna", "Pozwana", "Spór z Salabudziną"), w(186, 1680, "Marina Muszyna", "Pozwana", "Wyrok o przeprosiny")]),
    ("Jadwiga", "Smorągówna", "[Smętkówna?]", "Kraśnik", "Drugi świadek zeznający o braniu ziemi przez Salabudzinę (1680)", [w(186, 1680, "Jadwiga Smorągówna [Smętkówna?]", "Świadek", "Zarzut czarów wobec Salabudziny")]),
    ("Jadwiga", "Muchowa", "", "Kraśnik", "Żona Jakuba Muchy, współpozwana w sprawie Salabugów (1680)", [w(186, 1680, "Jadwiga małżonka Jakuba Muchy", "Pozwana", "Spór o zadanie czarów")]),
    ("Jakub", "Mucha", "", "Kraśnik", "Mąż Jadwigi Muchowej (1680)", [w(186, 1680, "Jakub Mucha", "Mąż pozwanej", "Sprawa Salabugów")]),
    ("Bartłomiej", "Rodzonek", "", "Kraśnik", "Powód przeciwko Wawrzyńcowi Kiechankowi o zadanie złodziejstwa (1680)", [w(185, 1680, "Bartholomaeus Rodzonek", "Powód", "Spór o złodziejstwo")]),
    ("Elżbieta", "Wilczkowa", "", "Kraśnik", "Powódka przeciwko Wojciechowi Łysce o 5 złp (1680)", [w(187, 1680, "Elisabetha Wilczkowa", "Powódka", "5 złp za drzewo i mięso")]),
    ("Wojciech", "Łysko", "", "Kraśnik", "Pozwany przez Elżbietę Wilczkową (5 złp) i Kacpra Świetka (1680)", [w(187, 1680, "Albertus Łysko", "Pozwany", "5 złp dla Wilczkowej")]),
    ("Kacper", "Świetek", "", "Kraśnik", "Powód przeciwko Wojciechowi Łysce (1680)", [w(187, 1680, "Gaspar Świetek", "Powód", "Spór z Łyską")]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Powód przeciwko Andrzejowi Pankowi (1680)", [w(188, 1680, "Petrus Kołodziej", "Powód", "Uwolnienie Panka")]),
    ("Kazimierz", "Różycki", "", "Kraśnik", "Protestujący imieniem żony przeciwko Katarzynie Gralinie (1680)", [w(188, 1680, "Casimirus Różycki", "Protestujący", "Pobicie żony")]),
    ("Katarzyna", "Gralina", "[Gralanka?]", "Kraśnik", "Oskarżona o pobicie żony Kazimierza Różyckiego (1680)", [w(188, 1680, "Catharina Gralina [Gralanka?]", "Sprawczyni pobicia", "Okrwawienie twarzy Różyckiej")]),
    ("Wojciech", "Choina", "[Chojna?]", "Kraśnik", "Oskarżony o pobicie Jana Piaseckiego na niwie (1680)", [w(188, 1680, "Albertus Choina [Chojna?]", "Sprawca pobicia", "Pobicie Piaseckiego")]),
    ("Zofia", "(służąca)", "", "Kraśnik", "Służąca u Pawła Madeja oskarżona o dzieciobójstwo i skazana na tortury (1680)", [w(189, 1680, "Zofia służąca", "Obwiniona", "Inkwizycja o dzieciobójstwo"), w(190, 1680, "Zofia", "Skazana na tortury", "Odesłanie do Sądów Zamkowych")]),
    ("Pawłowa", "Madejowa", "", "Kraśnik", "Żona Pawła Madeja, gospodyni zeznająca w procesie o dzieciobójstwo (1680)", [w(189, 1680, "Pawłowa Madejowa gospodyni", "Świadek", "Zeznanie o porodzie służącej Zofii")]),
    ("Jan", "Budziński", "[Budzyński?]", "Kraśnik", "Składający relację w sporze arendarzy z młynarzem (1680)", [w(191, 1680, "Jan Budziński [Budzyński?]", "Relacjonujący", "Spór o wodę w młynie")]),
    ("Grzegorz", "Budziński", "[Budzyński?]", "Kraśnik", "Młynarz pozwany przez arendarzy o tamowanie wody (1680)", [w(191, 1680, "Grzegorz Budziński [Budzyński?]", "Młynarz / pozwany", "Tamowanie wody przy młynie")]),
    ("Perka", "Żyd", "[Perka?]", "Kraśnik", "Arendarz kraśnicki w sporze z młynarzem Budzińskim (1680)", [w(191, 1680, "Perka [?] Żyd", "Arendarz", "Spór o słód i wodę")]),
    ("Tomasz", "Krzyżanowski", "", "Kraśnik", "Powód w sprawie o zniewagę (1680)", [w(191, 1680, "Thomas Krzyżanowski", "Powód", "Dylacja do piątku")]),
    ("Tomasz", "Kochanowski", "Kochan", "Kraśnik", "Powód przeciwko Janowi Grudniewiczowi o pobicie i 12 złp (1680)", [w(192, 1680, "Thomas Kochan [Kochanowski?]", "Powód", "Wyrok przeciwko Grudniewiczowi")]),
    ("Szymon", "Wójcik", "", "Kraśnik", "Świadek Tomasza Kochanowskiego (1680)", [w(192, 1680, "Szymon Wójcik", "Świadek", "Bójka u Marka")]),
    ("Błażej", "Baranowski", "", "Kraśnik", "Rozjemca rozdzielający Kochanowskiego i Grudniewicza (1680)", [w(192, 1680, "Błażej Baranowski", "Rozjemca", "Bójka w domu Marka")]),
    ("Maciej", "Ćwiklina", "Ćwiklik, Ćwikła", "Kraśnik (Piaski)", "Powód przeciwko Jakubowi Karczmarczykowi o parobka (1680)", [w(193, 1680, "Mathias Ćwiklik [Ćwikła?]", "Powód", "Parobek na Piaskach"), w(194, 1680, "Mathias Ćwikła", "Powód", "Zeznanie Wawrzyńca Dadka")]),
    ("Jakub", "Karczmarczyk", "[Kaczmarczyk?]", "Kraśnik (Piaski)", "Pozwany przez Macieja Ćwikłę o przyjęcie parobka (1680)", [w(193, 1680, "Jacobus Karczmarczyk [Kaczmarczyk?]", "Pozwany", "Spór o parobka"), w(194, 1680, "Jacobus Karczmarczyk", "Pozwany", "Nakaz stawienia parobka")]),
    ("Sebastian", "Jarzębski", "[Jardębski?]", "Kraśnik", "Strona kompromisu z remisy podstarościego o pobicie w gospodzie (1680)", [w(193, 1680, "Sebastian Jarzębski [Jardębski?]", "Pozwany", "Kompromis o pobicie")]),
    ("Łukasz", "Jarzębski", "[Jardębski?]", "Kraśnik", "Syn Sebastiana, współuczestnik pobicia w gospodzie (1680)", [w(193, 1680, "Łukasz syn Sebastiana", "Współsprawca", "Kompromis w domu burmistrza")]),
    ("Paweł", "Skibowski", "[Słomkowski?]", "Kraśnik", "Burmistrz kraśnicki, w którego domu zawarto kompromis (1680)", [w(193, 1680, "Paweł Skibowski [Słomkowski?] Burmistrz", "Burmistrz", "Miejsce kompromisu")]),
    ("Świderek", "(nieznany z imienia)", "", "Kraśnik", "Zastawnik u Żyda na 3 złp (1680)", [w(194, 1680, "Świderek", "Zastawnik", "Zastaw za 3 złp")]),
    ("Maryna", "Prusiecka", "[Prusiecka?]", "Kraśnik", "Wdowa, pierwszy świadek podwojskiego Jana Chobelewskiego (1680)", [w(195, 1680, "Maryna wdowa po Janie Prusieckim [?]", "Świadek", "Namawianie syna Wojciecha przez piwowarczyka")]),
    ("Jan", "Piwowarczyk", "[Piwowarczyk?]", "Kraśnik", "Pozwany przez podwojskiego Jana Chobelewskiego o odmówienie służby (1680)", [w(195, 1680, "Piwowarczyk", "Pozwany", "Inkwizycja"), w(196, 1680, "Ingenuus Piwowarczyk", "Pozwany", "Nakaz powrotu do służby")]),
    ("Jacek", "Szafrański", "Hiacinthus Szafrański", "Kraśnik", "Pierwszy świadek Stanisława Różyckiego w sprawie zajścia u Mośka Żyda (1680)", [w(197, 1680, "Hiacinthus Szafrański", "Świadek", "Kłótnia o grę u Mośka")]),
    ("Piasecka", "(nieznana z imienia)", "[Piaseczna?]", "Kraśnik (Przedmieście)", "Przedmieszczanka, drugi świadek Różyckiego (1680)", [w(197, 1680, "Piaseczna [Piasecka?]", "Świadek", "Bójka u Mośka Żyda")]),
    ("Szafrańska", "(nieznana z imienia)", "", "Kraśnik", "Trzeci świadek Stanisława Różyckiego (1680)", [w(197, 1680, "Szafrańska", "Świadek", "Bójka u Mośka Żyda")]),
    ("Karbek", "(nieznany z imienia)", "[Karbek?]", "Kraśnik", "Pierwszy świadek Mośka Żyda (1680)", [w(197, 1680, "Karbek [?]", "Świadek", "Zajście przed św. Maciejem")]),
    ("Nogajowa", "(nieznana z imienia)", "", "Kraśnik", "Trzeci świadek Mośka Żyda (1680)", [w(198, 1680, "Nogajowa", "Świadek", "Bójka Różyckiego z Grudniem")]),
    ("Jan", "Mularz", "", "Kraśnik", "Obywatel kraśnicki, piąty świadek Mośka Żyda (1680)", [w(198, 1680, "Joannes Mularz", "Świadek", "Pobity kijem brzozowym u Mośka")]),
    ("Jan", "Łukielski", "[Lukielski?]", "Kraśnik", "Powód przeciwko Żydowi Andzelowi o 12 złp (1680)", [w(198, 1680, "Joannes Łukielski [Lukielski?]", "Powód", "Spór o 12 złp"), w(199, 1680, "Jan Łukielski", "Powód", "Wyrok na 3 złp i beczułki")]),
    ("Wojciech", "Bączek", "[Bofonik?]", "Kraśnik", "Pozwany przez Marcina Rymarczyka o porzucenie służby parobka (1680)", [w(199, 1680, "Albertus Bączek [Bofonik?]", "Pozwany", "Spór o służbę przy matce")]),
    ("Wojciech", "Piasecki", "", "Kraśnik (Przedmieście)", "Przedmieszczanin przyjmujący prawo miejskie (Jus Civile) w 1680 r.", [w(200, 1680, "Albertus Piasecki", "Nowy mieszczanin (Jus Civile)", "Przyjęcie prawa miejskiego i przysięga")]),
    ("Wojciech", "Kudrelski", "Kudrelik", "Kraśnik (Przedmieście)", "Przedmieszczanin przyjmujący prawo miejskie (Jus Civile) w 1680 r.", [w(200, 1680, "Albertus Kudrelik [Kudrelski?]", "Nowy mieszczanin (Jus Civile)", "Przyjęcie prawa miejskiego i przysięga")]),
    ("Jakub", "Kłopot", "", "Kraśnik", "Niestanny z instancji Jana Wrońskiego o 23 złp długu (1680)", [w(200, 1680, "Jacobus Kłopot", "Niestanny", "23 złp długu")]),
    ("Jan", "Wroński", "[Wroński?]", "Kraśnik", "Powód przeciwko Jakubowi Kłopotowi o 23 złp (1680)", [w(200, 1680, "Joannes Wroński [?]", "Powód", "Niestanne Kłopota")]),
    ("Walenty", "Dąb", "[Dębski?]", "Kraśnik", "Zięć Michała Dabińskiego, pozwany o drzewo przez Tomasza Paźkiewicza (1680)", [w(200, 1680, "Walenty Dąb [Dębski?]", "Pozwany", "Spór o drzewo przed placem Dabińskiego")]),
    ("Moszko", "Łyżka Żyd", "[Łysko?]", "Kraśnik", "Mieszkaniec Kraśnika protestujący przeciwko ławnikowi Tomaszowi Paźkiewiczowi o areszt drzewa (1680)", [w(200, 1680, "Moszko Łyżka [Łysko?] Judaeus", "Protestujący", "Areszt kupionego drzewa")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part8.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja / Rola", "Warianty nazwiska", "Skany", "Zakres lat", "Liczba wystąpień"])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"].replace("]; ", "], "),
            p["wariant_nazwiska"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
        ])

print(f"Zapisano gen_data_j23_part8.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
