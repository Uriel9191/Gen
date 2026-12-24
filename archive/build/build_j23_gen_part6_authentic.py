import csv
import json

with open("gen_data_j23_part5.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1681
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
    ("Wojciech", "Grzymek", "", "Kraśnik (Góry)", "Skazany na 10 grzywien za wyoranie wygonu (1682)", [w(126, 1682, "Wojciech Grzymek", "Skazany", "Wyoranie wygonu (80 łokci)")]),
    ("Tomasz", "Jaszek", "", "Kraśnik (Góry)", "Skazany na 10 grzywien za wyoranie wygonu (1682)", [w(126, 1682, "Tomasz Jaszek", "Skazany", "Wyoranie wygonu")]),
    ("Kazimierz", "Rosyński", "", "Kraśnik", "Tkacz w sporze o ogród Krubewicowej (1682)", [w(126, 1682, "Casimirus Rosyński", "Powód", "Spór o ogród"), w(127, 1682, "Kazimierz Rosyński", "Powód", "Oddalenie pretensji")]),
    ("Anna", "Rosyńska", "", "Kraśnik", "Żona Kazimierza Rosyńskiego (1682)", [w(126, 1682, "Anna Rosyńska", "Powódka", "Spór o ogród Krubewicowej"), w(127, 1682, "Anna Rosyńska", "Powódka", "Oddalenie pretensji")]),
    ("Elżbieta", "Krubewicowa", "[Krużewicowa?]", "Kraśnik", "Wdowa po Andrzeju Krubewicu, uwalniana z aresztu ogrodu i poszkodowana (1680, 1682)", [w(126, 1682, "Elisabetha Andreae Krużewic [Krubewic?]", "Pozwana", "Spór o ogród"), w(127, 1682, "Elżbieta Krubewicowa", "Pozwana", "Uwolnienie od aresztu"), w(141, 1680, "Elisabetha Krubewicowa", "Poszkodowana", "Obdukcja ran (7 złp szkody)")]),
    ("Andrzej", "Krubewic", "[Krużewic?], [Wojciech?]", "Kraśnik", "Mąż Elżbiety Krubewicowej (w 1680 r. skarżący, w 1682 r. zbiegły)", [w(126, 1682, "Andreas Krużewic [Krubewic?]", "Mąż pozwanej", "Spór o ogród"), w(127, 1682, "Andrzej Krubewic", "Zbiegły mąż", "Długi i podatki"), w(141, 1680, "Andrzej Krubewic", "Powód", "Obdukcja ran żony"), w(142, 1680, "Albertus [Andreas?] Krubewic", "Powód", "Dylacja w sporze z Ćwiekówną")]),
    ("Regina", "Niepogajowa", "[Rogajowa?]", "Kraśnik", "Żona Andrzeja, skarżąca Stanisława Derkę o pobicie syna (1682)", [w(128, 1682, "Regina Consors Andreae Niepogaj [Rogaj?]", "Powódka", "Pobicie syna")]),
    ("Andrzej", "Niepogaj", "[Rogaj?]", "Kraśnik", "Mąż Reginy Niepogajowej (1682)", [w(128, 1682, "Andreas Niepogaj [Rogaj?]", "Mąż powódki", "Spór z Derką")]),
    ("Stanisław", "Derka", "", "Kraśnik", "Pozwany przez Reginę Niepogajową o pobicie syna (1682)", [w(128, 1682, "Stanislaus Derka", "Pozwany", "Spór o krowę i pobicie")]),
    ("Szymon", "Węgrzek", "[Węgrzyn?]", "Kraśnik", "Zobowiązany do poprawy akt na rzecz Konwentu (1682)", [w(128, 1682, "Simon Węgrzek [Węgrzyn?]", "Pozwany", "Submisja Konwentowi")]),
    ("Sebastian", "Kmiega", "", "Kraśnik", "Strona bójki i procesu ze Studzickim i Boczkowicem (1682)", [w(128, 1682, "Sebastianus Kmiega", "Powód", "Spór ze Studzickim"), w(129, 1682, "Sebastian Kmiega", "Uczestnik bójki", "Zeznania Młynarczyka i Mazura"), w(130, 1682, "Sebastianus Kmiega", "Powód", "Wyrok na Boczkowica")]),
    ("Sebastian", "Studziński", "Studzicki", "Kraśnik", "Strona bójki z Kmiegą i tumultów z Różyckimi (1680, 1682)", [w(128, 1682, "Sebastianus Studzicki", "Pozwany", "Spór z Kmiegą"), w(129, 1682, "Sebastianus Studzicki", "Instygator świadków", "Bójka z Kmiegą i Boczkowicem"), w(130, 1682, "Sebastianus Studzicki", "Strona", "Wyrok na Boczkowica"), w(145, 1680, "Sebastianus Studzicki", "Protestujący", "Tumult Stanisława Różyckiego"), w(146, 1680, "Sebastianus Studzicki", "Pozwany", "Protestacja Pawła Różyckiego"), w(148, 1680, "Sebastianus Studzicki", "Świadek / asysta", "Submisja Wojciecha Kozy")]),
    ("Adam", "Dąb", "[Deb?]", "Kraśnik", "Pozwany przez Konwent o wywalenie parkanu (1682)", [w(128, 1682, "Adamus Deb [Dąb?]", "Pozwany", "Wywalenie parkanu")]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Rajca kraśnicki w sporach z Piaseckim, Ruszczakiem i Skrzypkową (1682)", [w(129, 1682, "Martinus Sitarski", "Rajca / powód", "Szkoda w sadzie i tabliczka"), w(130, 1682, "Martinus Sitarski", "Powód / pozwany", "Spór z Ruszczakiem i obdukcja Skrzypkowej"), w(131, 1682, "Martinus Sitarski", "Powód / pozwany", "Spór z Czeszkowicową i Ruszczakiem")]),
    ("Jan", "Piasecki", "", "Kraśnik", "Pozwany przez Sitarskiego o oderwanie tabliczki i szkodę w sadzie (1682)", [w(129, 1682, "Joannes Piasecki", "Pozwany", "Oderwanie tabliczki i bydło w sadzie")]),
    ("Jan", "Ruszczak", "[Ruszak?]", "Kraśnik", "Pozwany przez Marcina Sitarskiego o 15 złp za konia, uwolniony po przysiędze (1682)", [w(129, 1682, "Joannes Ruszczak [Ruszak?]", "Pozwany", "15 złp za konia"), w(130, 1682, "Joannes Ruszczak", "Pozwany", "Uwolnienie"), w(131, 1682, "Joannes Ruszczak", "Pozwany", "Przysięga")]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Pierwszy świadek Sebastiana Studzickiego (1682)", [w(129, 1682, "Jakub Młynarczyk", "Świadek", "Bójka Studzickiego z Kmiegą")]),
    ("Andrzej", "Mazur", "", "Kraśnik", "Drugi świadek Sebastiana Studzickiego (1682)", [w(129, 1682, "Andrzej Mazur", "Świadek", "Bójka z Boczkowicem")]),
    ("Wojciech", "Boczkowic", "", "Kraśnik", "Skazany na tydzień więzienia i 6 grzywien w sprawie Kmiegi i Studzickiego (1682)", [w(129, 1682, "Wojciech Boczkowic", "Uczestnik bójki", "Zeznania świadków"), w(130, 1682, "Wojciech Boczkowic", "Skazany", "Tydzień więzienia i 6 grzywien")]),
    ("Sebastian", "Balusiewic", "", "Kraśnik", "Ławnik kraśnicki i opiekun Rogalewskich (1681–1682)", [w(129, 1682, "Sebastian Balusiewic", "Ławnik", "Wizja sadu Sitarskiego"), w(130, 1682, "Sebastian Balusiewic", "Ławnik", "Obdukcja Skrzypkowej"), w(132, 1682, "Sebastian Balusiewic", "Ławnik", "Wizja szkody Przystaka"), w(134, 1681, "Sebastian Balusiewic", "Opiekun", "Kwitacja Rogalewskich"), w(135, 1681, "Sebastian Balusiewic", "Opiekun", "Kwitacja Rogalewskich"), w(138, 1681, "Sebastian Balusiewic", "Ławnik / protestujący", "Protestacja przeciwko Słomkowskiemu")]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Ławnik kraśnicki dokonujący wizji sadu (1682)", [w(129, 1682, "Jan Chobelewski", "Ławnik", "Wizja sadu Sitarskiego")]),
    ("Tomasz", "Kochanowski", "[Kobanowski?]", "Kraśnik", "Pierwszy świadek Sebastiana Kmiegi (1682)", [w(130, 1682, "Tomasz Kochanowski [Kobanowski?]", "Świadek", "Bójka Kmiegi ze Studzickim")]),
    ("Szymon", "Wójcikiewicz", "[Wąsikiewicz?]", "Kraśnik", "Drugi świadek Sebastiana Kmiegi (1682)", [w(130, 1682, "Szymon Wójcikiewicz [Wąsikiewicz?]", "Świadek", "Bójka Kmiegi ze Studzickim")]),
    ("Zofia", "Skrzypkowa", "", "Kraśnik", "Żona Macieja Skrzypka, poszkodowana przez Marcina Sitarskiego (1682)", [w(130, 1682, "Zophia consors Mathiae Skrzypek", "Poszkodowana", "Obdukcja ran"), w(131, 1682, "Zofia Skrzypkowa", "Poszkodowana", "Dokończenie obdukcji")]),
    ("Maciej", "Skrzypek", "", "Kraśnik", "Mąż Zofii Skrzypkowej (1682)", [w(130, 1682, "Mathias Skrzypek", "Mąż poszkodowanej", "Obdukcja żony Zofii")]),
    ("Paweł", "Słomkowski", "[Słonkowski?]", "Kraśnik", "Podwojski i ławnik kraśnicki (1681–1682)", [w(130, 1682, "Paweł Słomkowski", "Ławnik / podwojski", "Obdukcja Skrzypkowej"), w(138, 1681, "Paweł Słomkowski", "Pozwany", "Protestacja ławników")]),
    ("Jan", "Grzymek", "[Grzymek?]", "Kraśnik", "Ławnik i asystujący przy protestacjach (1682)", [w(131, 1682, "Jan Grzymek [?]", "Ławnik", "Obdukcja syna Rebisza"), w(139, 1682, "Jan Grzymek [?]", "Świadek / pisarz", "Protestacja Jakuba Lisa")]),
    ("Wojciech", "Dziwanowski", "", "Kraśnik", "Ławnik kraśnicki dokonujący obdukcji (1682)", [w(131, 1682, "Wojciech Dziwanowski", "Ławnik", "Obdukcja syna Rebisza")]),
    ("Grzegorz", "Rebisz", "[Rebik?]", "Kraśnik", "Ojciec pobitego chłopca i pozwany przez Przystaka (1682)", [w(131, 1682, "Gregorius Rebisz [Rebik?]", "Ojciec poszkodowanego", "Obdukcja ran syna"), w(132, 1682, "Gregorius Rebisz", "Pozwany", "Szkoda w kapuście i pobicie")]),
    ("Krzysztof", "Przystak", "", "Kraśnik", "Oskarżony przez Rebisza i protestujący o szkodę w kapuście (1682)", [w(131, 1682, "Krzysztof Przystak", "Sprawca pobicia", "Obdukcja syna Rebisza"), w(132, 1682, "Christophorus Przystak", "Protestujący", "12 kawałków kapusty")]),
    ("Szymon", "Przystak", "", "Kraśnik", "Syn Krzysztofa Przystaka, współsprawca pobicia syna Rebisza (1682)", [w(131, 1682, "Szymon syn Krzysztofa Przystaka", "Sprawca pobicia", "Obdukcja syna Rebisza")]),
    ("Stanisław", "Magierowski", "", "Kraśnik", "Niestanny z instancji Żyda Marka Staszewskiego (1682)", [w(131, 1682, "Stanislaus Magierowski", "Niestanny", "15 złp długu u Marka Żyda")]),
    ("Marek", "Chaim Żyd", "Staszewski, Chaia", "Kraśnik", "Wierzyciel Magierowskiego i pozwany przez Adama Rządkowskiego (1680, 1682)", [w(131, 1682, "Marek Staszewski Judaeus", "Powód", "15 złp od Magierowskiego"), w(132, 1682, "Marek Żyd", "Najemca furmana", "Podróż do Szczebrzeszyna za 5 złp"), w(149, 1680, "Marek Chaia [Chaim?]", "Pozwany", "Ugoda o 150 złp z Rządkowskim")]),
    ("Adam", "Puka", "", "Kraśnik", "Woźny składający relację w sprawie Magierowskiego (1682)", [w(131, 1682, "Adam woźny", "Woźny", "Niestanne Magierowskiego")]),
    ("Sebastian", "Paluchowic", "[Paluchowicz?]", "Kraśnik", "Świadek o jarmarku w Szczebrzeszynie (1682)", [w(132, 1682, "Sebastianus Paluchowic [Paluchowicz?]", "Świadek", "Podróż Marka Żyda do Szczebrzeszyna")]),
    ("Tomasz", "Pański", "Paźkiewicz", "Kraśnik", "Ławnik kraśnicki (1680, 1682)", [w(132, 1682, "Tomasz Paźkiewicz", "Ławnik", "Wizja kapusty Przystaka"), w(141, 1680, "Tomasz Paźkiewicz", "Ławnik", "Obdukcja Elżbiety Krubewicowej")]),
    ("Jan", "Rogalewski", "", "Kraśnik", "Kwitujący opiekunów i powód przeciwko Strzyżowskiemu (1681)", [w(133, 1681, "Joannes Rogalewski", "Powód", "Sprawa Węgrzynowiców"), w(134, 1681, "Joannes Rogalewski", "Kwitujący", "Kwitacja opiekunów"), w(135, 1681, "Joannes Rogalewski", "Kwitujący / powód", "Rola ku Budzyniowi"), w(136, 1681, "Joannes Rogalewski", "Powód", "Spór o ogród"), w(138, 1681, "Joannes Rogalewski", "Kwitujący", "Kwitacja 80 złp dla Grotha")]),
    ("Agnieszka", "Rogalewska", "Strzyżowska", "Kraśnik", "Siostra Jana Rogalewskiego, żona szewca Grzegorza Strzyżowskiego (1680–1681)", [w(133, 1681, "Agnes Rogalewska", "Powódka", "Sprawa Węgrzynowiców"), w(134, 1681, "Agnes Rogalewska", "Kwitująca", "Kwitacja opiekunów"), w(135, 1681, "Agnes Rogalewska", "Kwitująca", "Rola ku Budzyniowi"), w(138, 1681, "Agnes Rogalewsczonka Strzyżowska", "Kwitująca", "Kwitacja 80 złp dla Grotha"), w(144, 1680, "Agnieszka żona Grzegorza Strzyżowskiego", "Poszkodowana", "Pobicie przez Annę Foxównę")]),
    ("Grzegorz", "Strzyżowski", "[Strzyżewski?]", "Kraśnik", "Szewc kraśnicki, mąż Agnieszki Rogalewskiej (1680–1681)", [w(133, 1681, "Gregorius Strzyżowski [Strzyżewski?]", "Pozwany", "Spór z Rogalewskimi"), w(134, 1681, "Gregorius Strzyżowski", "Mąż Agnieszki", "Asysta przy kwitacji"), w(135, 1681, "Gregorius Strzyżowski", "Pozwany", "Dobra po Węgrzynowicach"), w(136, 1681, "Gregorius Strzyżowski", "Pozwany", "Spór o ogród"), w(138, 1681, "Gregorius Strzyżowski Sutor", "Mąż kwitującej", "Kwitacja dla Grotha"), w(144, 1680, "Gregorius Strzyżowski", "Protestujący", "Pobicie żony przez Foxównę")]),
    ("Sebastian", "Węgrzynowic", "[Węgrzynowicz?]", "Kraśnik", "Zmarły dziad Rogalewskich (przed 1681)", [w(133, 1681, "Sebastianus Węgrzynowic [Węgrzynowicz?]", "Dziad (zmarły)", "Grunty spadkowe")]),
    ("Maciej", "Wolarek", "", "Kraśnik", "Powód przeciwko Janowi Milorkowi (1681)", [w(133, 1681, "Mathias Wolarek", "Powód", "Spór z Milorkiem")]),
    ("Jan", "Milorek", "", "Kraśnik", "Pozwany przez Macieja Wolarka (1681)", [w(133, 1681, "Joannes Milorek", "Pozwany", "Dylacja na świadków")]),
    ("Kazimierz", "Baszkowski", "", "Kraśnik", "Powód przeciwko Dubajowi i pozwany przez Dubaja (1681)", [w(134, 1681, "Casimirus Baszkowski", "Powód", "Spór z Dubajem"), w(137, 1681, "Casimirus Baszkowski", "Pozwany", "Protestacja Dubaja"), w(138, 1681, "Casimirus Baszkowski", "Pozwany", "Dokończenie protestacji")]),
    ("Sebastian", "Dubaj", "Dubay", "Kraśnik (Przedmieście)", "Przedmieszczanin w sporze z Baszkowskim i transakcji 50 złp u Zelmana Żyda (1680–1681)", [w(134, 1681, "Sebastianus Dubaj", "Pozwany", "Spór z Baszkowskim"), w(137, 1681, "Sebastianus Dubay", "Protestujący", "Protestacja przeciwko Baszkowskiemu"), w(138, 1681, "Sebastianus Dubay", "Protestujący", "Dokończenie protestacji"), w(143, 1680, "Sebastianus Dubay", "Strona", "Wręczenie 50 złp Zelmanowej"), w(144, 1680, "Sebastianus Dubay", "Strona", "Zeznanie Podosowej")]),
    ("Stanisław", "Czeszkowic", "", "Kraśnik", "Powód przeciwko ławnikowi Guckiemu o 6 głów kapusty (1681)", [w(134, 1681, "Stanislaus Czeszkowic", "Powód", "6 głów kapusty")]),
    ("Grzegorz", "Gucki", "[Pucki?]", "Kraśnik", "Ławnik pozwany o szkodę w kapuście Czeszkowica (1681)", [w(134, 1681, "Gregorius Gucki [Pucki?] Scabinus", "Pozwany", "6 głów kapusty")]),
    ("Stanisław", "Sołecki", "", "Kraśnik", "Cechmistrz szewski protestujący przeciwko mularzowi Jakubowi z Opola (1681)", [w(137, 1681, "Stanislaus Sołecki", "Cechmistrz szewski", "Protestacja cechu szewskiego")]),
    ("Wojciech", "Zaziębkowicz", "[Zaziębkowicz?]", "Kraśnik", "Cechmistrz szewski protestujący w imieniu cechu (1681)", [w(137, 1681, "Albertus Zaziębkowicz [?]", "Cechmistrz szewski", "Protestacja cechu szewskiego")]),
    ("Jakub", "Mularz z Opola", "", "Opole", "Mularz oskarżony o najście i znieważenie cechu szewskiego w Kraśniku (1681)", [w(137, 1681, "Jacobus de Oppido Opole Murator", "Pozwany", "Najście cechu szewskiego")]),
    ("Józef", "Groth", "", "Kraśnik", "Kuśnierz kraśnicki, ojciec Jana i nabywca ogrodu na Podlesiu za 80 złp (1681)", [w(137, 1681, "Josephus Groth Pellio", "Protestujący", "Pobicie syna Jana"), w(138, 1681, "Josephus Groth Pellio", "Kupujący", "Kwitacja na 80 złp od Rogalewskich")]),
    ("Jan", "Groth", "", "Kraśnik", "Syn kuśnierza Józefa Grotha, pobity i okradziony w gospodzie (1681)", [w(137, 1681, "Joannes Groth", "Poszkodowany", "Pobicie przez Szymona Sołeckiego")]),
    ("Szymon", "Sołecki", "", "Kraśnik", "Szewc oskarżony o pobicie i okradzenie Jana Grotha (1681)", [w(137, 1681, "Simon Sołecki Sutor", "Sprawca pobicia", "Pobicie Jana Grotha")]),
    ("Jan", "Trzeboński", "[Trzeboński?]", "Kraśnik", "Ławnik kraśnicki protestujący przeciwko Pawłowi Słomkowskiemu (1681)", [w(138, 1681, "Joannes Trzeboński [?]", "Ławnik / protestujący", "Protestacja przeciwko Słomkowskiemu")]),
    ("Jakub", "Lisek", "Lis", "Kraśnik", "Przedmieszczanin pobity prawie na śmierć przez Józefa Rabaka (1682)", [w(139, 1682, "Jacobus Lis", "Protestujący", "Pobicie prawie na śmierć przez Rabaka")]),
    ("Józef", "Rabak", "", "Kraśnik", "Oskarżony o pobicie Jakuba Lisa i całej rodziny Łetyków oraz kupno skradzionej siekiery (1680, 1682)", [w(139, 1682, "Josephus Rabak", "Sprawca pobicia", "Pobicie Jakuba Lisa"), w(148, 1680, "Josephus Rabak", "Sprawca pobicia", "Pobicie Łukasza Łetyka i rodziny"), w(149, 1680, "Josephus Rabak", "Sprawca pobicia", "Obdukcja Tomasza Łetyka"), w(150, 1680, "Rabak", "Paser / kupujący", "Kupno siekiery za 2 złp od Perdziaka")]),
    ("Grzegorz", "Zagórski", "", "Kraśnik", "Organista kraśnicki skazany na 10 grzywien za nieposłuszeństwo wobec proboszcza (1681)", [w(140, 1681, "Gregorius Zagórski Organista", "Skazany", "10 grzywien kary i przeprosiny proboszcza")]),
    ("Katarzyna", "Bułsanka", "[Bułsanka?]", "Kraśnik", "Protestująca przeciwko winiarzowi Chudzikowi o pobicie (1680)", [w(141, 1680, "Catharina Bułsanka [?]", "Protestująca", "Pobicie w domu żydowskim")]),
    ("Wojciech", "Chudzik", "", "Kraśnik", "Winiarz oskarżony o pobicie Katarzyny Bułsanki (1680)", [w(141, 1680, "Albertus Chudzik Viniator", "Sprawca pobicia", "Pobicie w domu żydowskim")]),
    ("Agnieszka", "Ćwiekówna", "[Ćwiekówna?]", "Kraśnik", "Pozwana przez Andrzeja i Elżbietę Krubewiców o pobicie (1680)", [w(141, 1680, "Agnieszka Ćwiekówna [?]", "Sprawczyni pobicia", "Obdukcja Elżbiety Krubewicowej"), w(142, 1680, "Agnes Ćwiekówna [?]", "Pozwana", "Dylacja na świadków")]),
    ("Piotr", "Tokarz", "", "Kraśnik", "Ojciec Mariny Tokarzówny, powód przeciwko Pawłowi Kłopotkowi (1680)", [w(142, 1680, "Petrus Tokarz", "Powód", "Sprawa o wianek córki Mariny"), w(143, 1680, "Petrus Tokarz", "Powód", "Dokończenie wyroku")]),
    ("Maryna", "Tokarzówna", "", "Kraśnik", "Córka Piotra Tokarza w sprawie o wianek przeciwko Pawłowi Kłopotkowi (1680)", [w(142, 1680, "Marinna Tokarzówna", "Pokrzywdzona", "10 grzywien za wianek"), w(143, 1680, "Marinna Tokarzówna", "Pokrzywdzona", "Dokończenie sprawy")]),
    ("Paweł", "Kłopotek", "", "Kraśnik", "Skazany na 10 grzywien za ujęcie panieństwa Mariny Tokarzówny (1680)", [w(142, 1680, "Paulus Kłopotek", "Skazany", "10 grzywien za wianek"), w(143, 1680, "Paulus Kłopotek", "Skazany", "Dokończenie wyroku")]),
    ("Wojciech", "Czaban", "[Chaban?]", "Kraśnik (Przedmieście)", "Pierwszy świadek Sebastiana Dubaja w sprawie 50 złp u Zelmana Żyda (1680)", [w(143, 1680, "Wojciech Czaban [Chaban?]", "Świadek", "Transakcja 50 złp u Zelmana Żyda")]),
    ("Zelman", "Żyd", "", "Kraśnik", "Mieszkaniec Kraśnika, w którego domu doszło do sporu o 50 złp (1680)", [w(143, 1680, "Zelman Żyd", "Gospodarz domu", "Spór z Dubajem")]),
    ("Jadwiga", "Jasiewiczowa", "", "Kraśnik", "Żona Jana Jasiewicza, drugi świadek Sebastiana Dubaja (1680)", [w(143, 1680, "Jadwiga małżonka Jana Jasiewicza", "Świadek", "50 złp dobrej monety")]),
    ("Maryna", "Podosowa", "[Podosowa?]", "Kraśnik", "Wdowa, trzeci świadek Sebastiana Dubaja (1680)", [w(144, 1680, "Maryna Podosowa [?] Vidua", "Świadek", "50 złp w monecie")]),
    ("Anna", "Foxówna", "", "Kraśnik", "Córka Grzegorza Foxa, oskarżona o pobicie Agnieszki Strzyżowskiej (1680)", [w(144, 1680, "Anna filia Gregorii Fox", "Sprawczyni pobicia", "Pobicie Agnieszki Strzyżowskiej")]),
    ("Grzegorz", "Fox", "", "Kraśnik", "Ojciec Anny Foxówny (1680)", [w(144, 1680, "Gregorius Fox", "Ojciec", "Sprawa Strzyżowskiego")]),
    ("Adam", "Fox", "", "Kraśnik", "Syn Grzegorza Foxa (1680)", [w(144, 1680, "Adam Fox", "Brat pozwanej", "Sprawa Strzyżowskiego")]),
    ("Jan", "Grudniewicz", "", "Kraśnik", "Uczestnik tumultu z Różyckimi i asystent submisji Kozy (1680)", [w(145, 1680, "Joannes Grudniewicz", "Protestujący", "Tumult Stanisława Różyckiego"), w(146, 1680, "Joannes Grudniewicz", "Pozwany", "Protestacja Pawła Różyckiego"), w(147, 1680, "Joannes Grudniewicz", "Powód", "Dylacja Różyckiego"), w(148, 1680, "Joannes Grudniewicz", "Asystent", "Submisja Wojciecha Kozy")]),
    ("Stanisław", "Różycki", "", "Kraśnik", "Oskarżony o tumult i pobicia w izbie radzieckiej (1680)", [w(145, 1680, "Stanislaus Różycki", "Sprawca tumultu", "Pobicie 5 osób"), w(146, 1680, "Stanislaus Różycki", "Syn / strona", "Protestacja Pawła Różyckiego"), w(147, 1680, "Stanislaus Różycki", "Pozwany", "Dylacja z powodu roboty pańskiej")]),
    ("Jan", "Gąsiorowski", "", "Kraśnik", "Protestujący przeciwko Stanisławowi Różyckiemu o pobicie (1680)", [w(145, 1680, "Joannes Gąsiorowski", "Protestujący", "Pobicie w tumulcie")]),
    ("Jan", "Barankowic", "", "Kraśnik", "Rajca kraśnicki pobity przez Stanisława Różyckiego (1680)", [w(145, 1680, "Joannes Barankowic Consul", "Rajca / protestujący", "Pobicie w tumulcie")]),
    ("Grzegorz", "Pesik", "", "Kraśnik", "Pozwany przez Proboszcza o wycięcie grabiny w lesie (1680)", [w(145, 1680, "Gregorius Pesik", "Pozwany", "Wycięcie grabiny"), w(146, 1680, "Pesik", "Pozwany", "Szkoda w lesie proboszcza"), w(147, 1680, "Pesik", "Pozwany", "Dylacja na relację")]),
    ("Wojciech", "Pieron", "[Piosek?]", "Kraśnik", "Współpozwany przez Proboszcza o wycięcie grabiny w lesie (1680)", [w(145, 1680, "Albertus Pieron [Piosek?]", "Pozwany", "Wycięcie grabiny")]),
    ("Paweł", "Różycki", "", "Kraśnik", "Protestujący przeciwko Grudniewiczowi i Studzickiemu (1680)", [w(146, 1680, "Paulus Różycki", "Protestujący", "Pobicie i groźby wobec Stanisława")]),
    ("Krystyna", "Ćwiklina", "", "Kraśnik", "Żona Macieja Ćwikły, protestująca przeciwko Ewie Łasinie (1680)", [w(146, 1680, "Christina Ćwiklina", "Protestująca", "Publiczne obelgi na rynku")]),
    ("Ewa", "Łasina", "[Łaszkowa?]", "Kraśnik", "Oskarżona o publiczne lżenie Krystyny Ćwikliny na rynku (1680)", [w(146, 1680, "Eva Łasina [Łaszkowa?]", "Pozwana", "Obelgi na rynku")]),
    ("Aleksander", "Łaskoroński", "", "Kraśnik", "Sługa i plenipotent Proboszcza w sprawach leśnych (1680)", [w(146, 1680, "Alexander Łaskoronski", "Powód / sługa proboszcza", "Szkoda w lesie"), w(147, 1680, "Alexander Łaskoroński", "Powód", "Przysięga Pionika")]),
    ("Maciej", "Pionik", "[Piosek?]", "Kraśnik", "Uwolniony po przysiędze w sprawie wycinki drzew w lesie proboszcza (1680)", [w(146, 1680, "Pion [Piosek?]", "Pozwany", "Szkoda w lesie"), w(147, 1680, "Pionik", "Pozwany", "Uwolnienie po przysiędze")]),
    ("Wojciech", "Chaniorek", "[Kaniorek?]", "Kraśnik", "Asystent przy submisji Wojciecha Kozy (1680)", [w(148, 1680, "Albertus Chaniorek [Kaniorek?]", "Asystent", "Submisja Kozy")]),
    ("Walenty", "Karbak", "[Karbak?]", "Kraśnik", "Asystent przy submisji Wojciecha Kozy (1680)", [w(148, 1680, "Valentinus Karbak [?]", "Asystent", "Submisja Kozy")]),
    ("Łukasz", "Łetyk", "[Łętyk?]", "Kraśnik", "Ojciec rodziny pobity z żoną i synami przez Józefa Rabaka (1680)", [w(148, 1680, "Lucas Łetyk [Łętyk?]", "Protestujący", "Obdukcja ran całej rodziny")]),
    ("Jadwiga", "Łetykowa", "[Łętykowa?]", "Kraśnik", "Żona Łukasza Łetyka, pobita przez Józefa Rabaka (1680)", [w(148, 1680, "Jadwiga Łetykowa", "Poszkodowana", "Obdukcja ran głowy i łopatki")]),
    ("Jędrzej", "Łetyk", "[Łętyk?]", "Kraśnik", "Syn Łukasza Łetyka, pobity przez Józefa Rabaka (1680)", [w(148, 1680, "Andrzej Łetyk", "Poszkodowany", "Obdukcja ran twarzy i piersi")]),
    ("Tomasz", "Łetyk", "[Łętyk?]", "Kraśnik", "Syn Łukasza Łetyka, pobity przez Józefa Rabaka (1680)", [w(149, 1680, "Thomas filius Łetyka", "Poszkodowany", "Obdukcja ran czoła i ręki")]),
    ("Adam", "Rządkowski", "", "ok. Kraśnika", "Szlachcic w sporze z Żydem Markiem Chaimem o 150 złp (1680)", [w(149, 1680, "Nobilis Adamus Rządkowski", "Powód", "Ugoda z Markiem Chaimem")]),
    ("Jakub", "Sobieszowski", "", "Kraśnik", "Starosta kraśnicki wspomniany w dekrecie z 5 IV 1680", [w(149, 1680, "Jakub Sobieszowski Starosta", "Starosta kraśnicki", "Dekret dla Rządkowskiego")]),
    ("Stanisław", "Wojcik Kowalczyk", "", "Kraśnik", "Oskarżony o włamanie do klasztoru i kradzież alembika, zatrzymany w więzieniu (1680)", [w(149, 1680, "Stanislaus Wojcik Kowalczyk", "Inculpatus", "Włamanie do klasztoru"), w(150, 1680, "Stanisław Kowalczyk", "Więzień", "Przyznanie do kradzieży alembika i siekier")]),
    ("Perdziak", "(nieznany z imienia)", "[Perdziak?]", "Kraśnik", "Zbiegły z więzienia wspólnik Stanisława Kowalczyka (1680)", [w(150, 1680, "Perdziak [?]", "Współsprawca (zbiegły)", "Kradzież siekiery i żelaza")]),
    ("Jan", "Kowal", "", "Kraśnik", "Nabywca skradzionego żelaza od kół (1680)", [w(150, 1680, "Jan Kowal", "Kupujący", "Żelazo od kół")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part6.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part6.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
