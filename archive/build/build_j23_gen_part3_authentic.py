import csv
import json

with open("gen_data_j23_part2.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1684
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
    ("Paweł", "Chmarowic", "Chmarowicz", "Kraśnik", "Strona dekretu opiekuńczego i rozliczenia długu szpitalnego", [w(51, 1683, "Paweł Chmarowic", "Dłużnik / strona dekretu", "50 złp (68 złp z prowizją); 17 złp 15 gr dla Szpitala Kraśnickiego")]),
    ("Wojciech", "Dziwanowski", "", "Kraśnik", "Opiekun sądowy przy dekrecie Pawła Chmarowica", [w(51, 1683, "Wojciech Dziwanowski", "Opiekun", "Asysta przy dekrecie opiekuńczym Chmarowica")]),
    ("Piotr", "Kołodziej", "Petrus Kołodziej", "Kraśnik", "Powód w sprawie o niedochowanie dekretu i areszt wozu", [w(52, 1683, "Petrus Kołodziej", "Powód", "Spór z Andrzejem Pankiem")]),
    ("Andrzej", "Panek", "Andreas Panek", "Kraśnik", "Pozwany o niedochowanie dekretu i areszt wozu", [w(52, 1683, "Andreas Panek", "Pozwany", "Spór z Piotrem Kołodziejem")]),
    ("Błażej", "Młynarz", "", "Stróża", "Świadek przysięgły w sprawie zniewagi Ćwikliny", [w(53, 1684, "Błażej Młynarz ze Stróży", "Świadek", "Zeznanie o zajściu w domu Żyda Mośka")]),
    ("Mosiek", "Żyd", "", "Kraśnik", "Gospodarz domu, w którym pito gorzałkę", [w(53, 1684, "Żyd Mosiek", "Gospodarz domu", "Zajście z udziałem Pionika, Pankowej i Ćwikliny")]),
    ("Maciej", "Pionik", "", "Kraśnik", "Skazany za zniewagę żony Macieja Ćwikliny", [w(53, 1684, "Maciej Pionik", "Sprawca zniewagi", "Obelgi w domu Żyda Mośka"), w(56, 1684, "Mathias Pionik", "Pozwany", "Wyrok po inkwizycji"), w(57, 1684, "Maciej Pionik", "Skazany", "Wosk do fary, grzywna, 4 dni wieży")]),
    ("Zuzanna", "Pankowa", "", "Kraśnik", "Współsprawczyni obelg wobec Ćwikliny", [w(53, 1684, "Zuzanna Pankowa", "Współsprawczyni", "Obelgi wobec żony Ćwikliny")]),
    ("Maciej", "Ćwiklina", "[Czyż?], Mathias Ćwiklina", "Kraśnik", "Powód w sprawie o zniewagę żony Ćwikliny", [w(53, 1684, "Maciej Ćwiklina [Czyż?]", "Mąż poszkodowanej", "Sprawa zniewagi w domu Mośka"), w(56, 1684, "Mathias Ćwiklina", "Powód", "Wyrok przeciwko Pionikowi"), w(57, 1684, "Maciej Ćwiklina", "Powód", "Wyrok przeciwko Pionikowi")]),
    ("Jan", "Grudniewicz", "", "Kraśnik", "Zbiegły dłużnik, syn Bartłomieja Grudniewicza", [w(53, 1684, "Jan Grudniewicz", "Zbiegły dłużnik", "Poręczenie 5 mieszczan"), w(55, 1684, "Jan Grudniewicz", "Dłużnik", "Dług 40 złp u Laskowskiego"), w(64, 1684, "Jan Grudniewicz", "Szwagier kwitowanego", "Kwitacja na 40 złp")]),
    ("Bartłomiej", "Grudniewicz", "", "Kraśnik", "Ojciec zbiegłego Jana Grudniewicza", [w(53, 1684, "Bartłomiej Grudniewicz", "Ojciec dłużnika", "Poręczenie za syna Jana"), w(55, 1684, "Bartłomiej Grudniewicz", "Ojciec dłużnika", "Dług 40 złp"), w(64, 1684, "Bartłomiej Grudniewicz", "Ojciec", "Kwitacja Andrzeja Szyszkowskiego")]),
    ("Paweł", "Słomka", "", "Kraśnik", "Ręczyciel za dług Jana Grudniewicza", [w(53, 1684, "Paweł Słomka", "Ręczyciel", "Poręczenie za Jana Grudniewicza")]),
    ("Wojciech", "Bęben", "[Bębenik?]", "Kraśnik", "Ręczyciel za dług Jana Grudniewicza", [w(53, 1684, "Wojciech Bęben [Bębenik?]", "Ręczyciel", "Poręczenie za Jana Grudniewicza")]),
    ("Wojciech", "Kominkowic", "", "Kraśnik", "Ręczyciel za dług Jana Grudniewicza", [w(53, 1684, "Wojciech Kominkowic", "Ręczyciel", "Poręczenie za Jana Grudniewicza")]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Ręczyciel za dług Jana Grudniewicza", [w(53, 1684, "Jakub Młynarczyk", "Ręczyciel", "Poręczenie za Jana Grudniewicza")]),
    ("Wojciech", "Lisiński", "[Łysiński?]", "Kraśnik", "Ręczyciel za dług Jana Grudniewicza", [w(53, 1684, "Wojciech Lisiński [Łysiński?]", "Ręczyciel", "Poręczenie za Jana Grudniewicza")]),
    ("Szlachetny", "Bielawski", "[Bielawski?]", "Lublin / Kraśnik", "Wierzyciel w sprawie długu Jana Grudniewicza", [w(55, 1684, "Szlachetny Bielawski [Bielawski?]", "Wierzyciel", "Sprawa długu Jana Grudniewicza")]),
    ("Andrzej", "Laskowski", "[Łyskowski?]", "Lublin", "Mieszczanin lubelski, wierzyciel na 40 złp", [w(55, 1684, "Andrzej Laskowski [Łyskowski?]", "Wierzyciel", "40 złp długu Jana Grudniewicza")]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Rajca kraśnicki i plenipotent ręczycieli Grudniewicza", [w(55, 1684, "Stanisław Nawrocki", "Plenipotent / rajca", "Odebranie kwitu na 40 złp"), w(58, 1684, "Stanislaus Nawrocki", "Powód", "Prolongata przysięgi przeciwko Markowi Ulanowskiemu"), w(59, 1684, "Stanisław Nawrocki", "Instygator pozwu", "Pozew trybunalski na Pielaszkowica"), w(64, 1684, "Stanisław Nawrocki", "Kwitujący", "Kwitacja 40 złp dla Andrzeja Szyszkowskiego")]),
    ("Józef", "Rzeźnik Żyd", "[Szeznik?], Josefus", "Kraśnik", "Strona sporów z Wojciechem Boczkowicem", [w(55, 1684, "Josephus Szeznik [Rzeźnik?]", "Poszkodowany / powód", "Zajście w domu Koczanowskiego"), w(56, 1684, "Josefus Rzeźnik [Szeznik?]", "Powód", "Dekret dylacyjny"), w(59, 1684, "Josephus Rzeźnik [Szeznik?]", "Strona", "Przysięga"), w(64, 1684, "Józef Rzeźnik Żyd", "Lokator", "Wyprowadzka z domu Boczkowica"), w(65, 1684, "Józef Rzeźnik Żyd", "Lokator", "Zeznanie Janka z Jankowic")]),
    ("Stanisław", "Baranowski", "", "Kraśnik", "Świadek w sprawie Żyda Józefa Rzeźnika", [w(55, 1684, "Stanisław Baranowski", "Świadek", "Zajście w domu Koczanowskiego")]),
    ("Sebastian", "Studnicki", "", "Kraśnik", "Drugi świadek w sprawie Żyda Józefa Rzeźnika", [w(55, 1684, "Sebastian Studnicki", "Świadek", "Zajście w domu Koczanowskiego"), w(56, 1684, "Sebastian Studnicki", "Świadek", "Dokończenie zeznania")]),
    ("Koczanowski", "(nieznany z imienia)", "", "Kraśnik", "Właściciel domu w Kraśniku", [w(55, 1684, "Koczanowski", "Gospodarz domu", "Miejsce zajścia z Żydem Józefem")]),
    ("Wojciech", "Boczkowic", "[Roszkowic?], Albertus", "Kraśnik", "Mistrz szewski pozwany przez Żyda Józefa Rzeźnika", [w(55, 1684, "Wojciech Roszkowic [Boczkowic?]", "Pozwany", "Zajście w domu Koczanowskiego"), w(56, 1684, "Albertus Boczkowic [Roszkowic?]", "Pozwany", "Dekret dylacyjny"), w(64, 1684, "Wojciech Boczkowic", "Gospodarz", "Zeznanie Mariny Woźnej"), w(65, 1684, "Wojciech Boczkowic", "Mistrz szewski", "Zeznanie czeladnika Janka z Jankowic")]),
    ("Jędrzej", "Leśnik", "[Lewicki?]", "Kraśnik", "Skazany na 10 grzywien za obrazę sądu i bicie brata", [w(57, 1684, "Jędrzej Leśnik [Lewicki?]", "Skazany", "10 grzywien kary za zwadę w izbie sądowej")]),
    ("Marek", "Ulanowski Żyd", "Vlianowski, [Ulanowski?]", "Kraśnik", "Strona sporów kredytowych i przysięgi", [w(58, 1684, "Marek Vlianowski [Ulanowski?]", "Pozwany / powód", "Spór z Nawrockim oraz z Buszkowską o 20 złp")]),
    ("Katarzyna", "Buszkowska", "[Buczkowska?]", "Kraśnik", "Wdowa pozwana o 20 złp długu po zmarłym mężu", [w(58, 1684, "Catharina Buszkowska [Buczkowska?]", "Pozwana", "Dług 20 złp")]),
    ("Kazimierz", "Buszkowski", "[Buczkowski?]", "Kraśnik", "Strona przejmująca termin w sprawie długu 20 złp", [w(58, 1684, "Kazimierz Buszkowski [Buczkowski?]", "Pozwany", "Przełożenie terminu długu 20 złp")]),
    ("Jan", "Srebnicki", "Joannes Srebnicki", "Kraśnik", "Woźny miejski przysięgły", [w(59, 1684, "Joannes Srebnicki", "Woźny / poszkodowany", "Obdukcja ran po pobiciu przez Jakuba Rzeźnika oraz relacja z pozwu trybunalskiego")]),
    ("Marcin", "Pietrusza", "", "Kraśnik", "Woźny miejski asystujący przy obdukcji", [w(59, 1684, "Marcin Pietrusza", "Woźny", "Obdukcja ran Jana Srebnickiego")]),
    ("Jakub", "Rzeźnik Żyd", "", "Kraśnik", "Sprawca pobicia woźnego Jana Srebnickiego", [w(59, 1684, "Jakub Rzeźnik Żyd", "Sprawca pobicia", "Pobicie woźnego kijami i pięściami")]),
    ("Maciej", "Pielaszkowic", "Matyasz Pielaszkowic", "Kraśnik", "Rajca kraśnicki, pozwany trybunalski i współkwitujący", [w(59, 1684, "Maciej Pielaszkowic", "Pozwany trybunalski", "Pozew z instancji ręczycieli Nawrockiego"), w(64, 1684, "Matyasz Pielaszkowic", "Rajca", "Kwitacja 40 złp dla Szyszkowskiego")]),
    ("Sebastian", "Studziński", "[Studzik?]", "Kraśnik", "Mieszczanin składający protestacje o zastaw, lichwę i pobicie", [w(60, 1684, "Sebastian Studziński [Studzik?]", "Protestujący", "Zastaw 5 złp, 2 złp lichwy, pobicie kijem"), w(61, 1684, "Sebastian Studzik", "Poszkodowany", "Świadek Grzegorz Sadzik"), w(62, 1684, "Sebastian Studzik", "Poszkodowany", "Świadek Stanisław Partika"), w(63, 1684, "Sebastian Studzik", "Poszkodowany", "Świadek Józef Kabak"), w(67, 1684, "Sebastian Studzik", "Poszkodowany", "Świadek Aleksander Mandemberk")]),
    ("Marek", "Chaim Żyd", "[Chai?]", "Kraśnik", "Lichwiarz pozwany o zatrzymanie zastawu i pobicie", [w(60, 1684, "Marek Chai [Chaim?] Żyd", "Pozwany", "Zastaw 5 złp, lichwa 2 złp i 5 tynfów"), w(61, 1684, "Chaim Żyd", "Pozwany", "Zajście w domu Chaima"), w(62, 1684, "Marek Chaim Żyd", "Pozwany", "Dekret na kopę i 5 gr; pobicie"), w(63, 1684, "Marek Chaim", "Pozwany", "Zeznanie Kabaka"), w(67, 1684, "Marek Chaim", "Pozwany", "Zeznanie Mandemberka")]),
    ("Mendel", "Żyd", "", "Kraśnik", "Zastawnik zbiegły z Kraśnika z żoną", [w(60, 1684, "Mendel Żyd", "Zastawnik", "Zastaw Studzika"), w(62, 1684, "Mendel Żyd", "Zbiegły zastawnik", "Ucieczka z Kraśnika"), w(67, 1684, "Mendel Żyd", "Zastawnik", "Sprawa zastawu Studzika")]),
    ("Grzegorz", "Sadzik", "", "Kraśnik", "Świadek przysięgły ze strony Studzika", [w(61, 1684, "Grzegorz Sadzik", "Świadek", "Zeznanie o pobiciu Studzika w domu Chaima")]),
    ("Stanisław", "Partika", "[Partyka?]", "Kraśnik", "Mieszczanin kraśnicki, świadek Studzika", [w(62, 1684, "Stanisław Partika [Partyka?]", "Świadek", "Zeznanie o zastawie u Mendla i pobiciu przez Chaima")]),
    ("Józef", "Kabak", "[Rabak?]", "Kraśnik", "Trzeci świadek ze strony Studzika", [w(63, 1684, "Józef Kabak [Rabak?]", "Świadek", "Zajście w domu Marka Chaima")]),
    ("Dzierlatczyna", "(nieznana z imienia)", "", "Kraśnik", "Poszkodowana poddana obdukcji ran", [w(63, 1684, "Dzierlatczyna", "Poszkodowana", "Obdukcja ran zadanych przez Mancenberkową")]),
    ("Ubald", "Janaszkowic", "Ubaldus Janaszkowic", "Kraśnik", "Wójt kraśnicki delegujący na obdukcje", [w(63, 1684, "Ubald Janaszkowic", "Wójt", "Delegacja na obdukcję Dzierlatczyny"), w(72, 1684, "Ubald Janaszkowic", "Wójt", "Delegacja na obdukcję Jakuba Pruszki")]),
    ("Sebastian", "Balusiewic", "Balusowic, Balusowicz", "Kraśnik", "Ławnik i pisarz miejski kraśnicki", [w(63, 1684, "Sebastian Balusiewic", "Ławnik", "Obdukcja Dzierlatczyny"), w(69, 1684, "Sebastian Balusowic", "Ławnik i pisarz", "Obdukcja Tomasza Zdebika"), w(70, 1684, "Sebastian Balusowic", "Ławnik i pisarz", "Obdukcja Stanisława Derki"), w(72, 1684, "Sebastian Balusowic", "Ławnik i pisarz", "Obdukcja Jakuba Pruszki")]),
    ("Mancenberkowa", "Żona", "[Mautenberkowa?]", "Kraśnik", "Sprawczyni pobicia Dzierlatczyny", [w(63, 1684, "Żona Mancenberkowa [Mautenberkowa?]", "Sprawczyni pobicia", "Pobicie Dzierlatczyny")]),
    ("Andrzej", "Szyszkowski", "Jan Szyszkowski (w tytule)", "Lublin", "Mieszczanin lubelski kwitowany z 40 złp", [w(64, 1684, "Andrzej Szyszkowski", "Kwitowany", "Odbiór 40 złp za Jana i Bartłomieja Grudniewiczów")]),
    ("Marina", "Woźna", "[Woskowa?]", "Kraśnik", "Żona Józefa Woźnego, świadek Boczkowica", [w(64, 1684, "Marina żona Józefa Woźnego [Woska?]", "Świadek", "Wyprowadzka Józefa Rzeźnika")]),
    ("Janek", "z Jankowic", "", "Jankowice / Kraśnik", "Rzemieślnik szewski, czeladnik Boczkowica", [w(65, 1684, "Janek z Jankowic", "Świadek", "Zeznanie o wyprowadzce Żyda Józefa Rzeźnika")]),
    ("Wojciech", "Oleśko", "[Olesko?], Albertus", "Kraśnik", "Obywatel kraśnicki oskarżający Szymona Rygata", [w(65, 1684, "Albertus Oleśko [Olesko?]", "Oskarżyciel", "Kradzież zboża, chust i słoniny"), w(66, 1684, "Wojciech Oleśko", "Oskarżyciel", "Proces Szymona Rygata"), w(68, 1684, "Wojciech Oleśko [Olesko?]", "Oskarżyciel", "Drugi termin procesu Rygata")]),
    ("Aleksander", "Jałmużnik Szpitalny", "", "Kraśnik", "Jałmużnik ubogiego szpitala kraśnickiego", [w(65, 1684, "Aleksander jałmużnik", "Oskarżyciel", "Oskarżenie Szymona Rygata o kradzież"), w(66, 1684, "Aleksander jałmużnik", "Oskarżyciel", "Proces Rygata")]),
    ("Szymon", "Rygat", "", "Kraśnik", "Syn Dymka, sądzony za kradzieże z komory szpitalnej", [w(65, 1684, "Simon Rygat", "Oskarżony", "Ślady lewego buta bez podkowy"), w(66, 1684, "Szymon Rygat", "Oskarżony", "Przyznanie do kradzieży butów i mięsa"), w(67, 1684, "Szymon Rygat", "Oskarżony", "Odłożenie na ewentualne tortury"), w(68, 1684, "Szymon Rygat", "Oskarżony", "Wskazanie Dziada Stanisława"), w(69, 1684, "Szymon Rygat", "Więzień", "Zatrzymany w więzieniu")]),
    ("Dymek", "Rygat", "", "Kraśnik", "Ojciec oskarżonego Szymona Rygata", [w(65, 1684, "Dymek", "Ojciec oskarżonego", "Ojciec Szymona Rygata")]),
    ("Jakub", "Lazarowic Żyd", "", "Kraśnik", "Zięć Marka Starego, pobity przez Wawrzyńca Żydka", [w(67, 1684, "Jakub Lazarowic Żyd", "Poszkodowany", "Obdukcja ran szyi, ręki i pleców")]),
    ("Marek", "Stary Żyd", "", "Kraśnik", "Teść Jakuba Lazarowica Żyda", [w(67, 1684, "Marek Stary", "Teść poszkodowanego", "Wspomniany w obdukcji Lazarowica")]),
    ("Wawrzyniec", "Żydek", "[Zydek?]", "Kraśnik", "Sprawca pobicia Jakuba Lazarowica", [w(67, 1684, "Wawrzyniec Żydek [Zydek?]", "Sprawca pobicia", "Pobicie Jakuba Lazarowica")]),
    ("Aleksander", "Mandemberk", "", "Kraśnik", "Świadek przysięgły w sprawie Studzika", [w(67, 1684, "Aleksander Mandemberk", "Świadek", "Zeznanie o zastawie u Chaima i Mendla")]),
    ("Jan", "Fatmurczyk", "[Fatmurczyk?]", "Kraśnik", "Plenipotent oskarżający Szymona Rygata", [w(68, 1684, "Jan Fatmurczyk [?]", "Plenipotent", "Proces Szymona Rygata")]),
    ("Stanisław", "Dziad", "", "Perica [?]", "Współoskarżony przez Szymona Rygata o kradzież", [w(68, 1684, "Dziad Stanisław", "Współoskarżony", "Konfrontacja w sprawie kradzieży ze szpitala")]),
    ("Wojciech", "Rygat", "", "Kraśnik", "Świadek wskazany przez Szymona Rygata", [w(68, 1684, "Wojciech Rygat", "Świadek", "Alibi Szymona Rygata")]),
    ("Tomasz", "Zdebik", "Tomas Zdebik", "Kraśnik", "Kuśnierz poszkodowany przez Stanisława Czeszkowica", [w(69, 1684, "Tomasz Zdebik", "Poszkodowany", "Obdukcja ran głowy i oka; kwarta wódki")]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Podwojski miejski kraśnicki", [w(69, 1684, "Paweł Słomkowski", "Podwojski", "Obdukcja Tomasza Zdebika"), w(70, 1684, "Paweł Słomkowski", "Podwojski", "Obdukcja Stanisława Derki"), w(72, 1684, "Paweł Słomkowski", "Podwojski", "Obdukcja Jakuba Pruszki")]),
    ("Stanisław", "Czeszkowic", "", "Kraśnik", "Sprawca napaści na kuśnierza Tomasza Zdebika", [w(69, 1684, "Stanisław Czeszkowic", "Sprawca napaści", "Napaść w domu Zdebika")]),
    ("Stanisław", "Derka", "", "Kraśnik", "Poszkodowany przez Wojciecha Biegujczyka", [w(69, 1684, "Stanisław Derka", "Poszkodowany", "Wniosek o obdukcję ran"), w(70, 1684, "Stanisław Derka", "Poszkodowany", "Rany na nosie i policzku")]),
    ("Wojciech", "Biegujczyk", "[Biegajczyk?]", "Kraśnik", "Sprawca pobicia Stanisława Derki", [w(70, 1684, "Wojciech Biegujczyk [Biegajczyk?]", "Sprawca pobicia", "Pobicie Stanisława Derki")]),
    ("Zygmunt", "Żelazowski (ks.)", "", "Kraśnik", "Proboszcz Kanoników Regularnych Konwentu Kraśnickiego", [w(70, 1684, "X. Zygmunt Żelazowski", "Proboszcz / instygator", "Obdukcja śmiertelnie pobitego poddanego Wawrzyńca Maja")]),
    ("Hieronim", "Roszkowski", "", "Kraśnik", "Świadek przy obdukcji Wawrzyńca Maja", [w(70, 1684, "Hieronim Roszkowski", "Świadek", "Obdukcja w domu Żyda Cyrulika")]),
    ("Stanisław", "Przysłopski", "[Przystopski?]", "Kraśnik", "Świadek przy obdukcji Wawrzyńca Maja", [w(70, 1684, "Stanisław Przysłopski [Przystopski?]", "Świadek", "Obdukcja w domu Żyda Cyrulika")]),
    ("Andrzej", "Puka", "", "Kraśnik", "Woźny przysięgły dokonujący obdukcji", [w(70, 1684, "Andrzej Puka", "Woźny przysięgły", "Obdukcja Wawrzyńca Maja"), w(71, 1684, "Andrzej Puka", "Woźny przysięgły", "Przyjęcie manifestacji przeciwko szlachcie")]),
    ("Wawrzyniec", "Maj", "Laurentius May", "Rzeczyca", "Poddany proboszcza ze wsi Rzeczycy, skatowany na Rynku", [w(70, 1684, "Wawrzyniec Maj ze wsi Rzeczycy", "Poszkodowany", "Okrutne pobicie obuchami"), w(71, 1684, "Wawrzyniec Maj", "Manifestujący", "Złamane żebro; oskarżenie szlachty")]),
    ("Jan", "Łowicki", "[Łowickimu?]", "ok. Kraśnika", "Szlachcic współsprawca skatowania Wawrzyńca Maja", [w(71, 1684, "Jan Łowicki [Łowickimu?]", "Współsprawca", "Napaść szablami i obuchami na Rynku")]),
    ("Franciszek", "Sobieszczański", "", "ok. Kraśnika", "Szlachcic współsprawca skatowania Wawrzyńca Maja", [w(71, 1684, "Franciszek Sobieszczański", "Współsprawca", "Napaść na Rynku Kraśnickim")]),
    ("Krzysztof", "Nagórka", "", "ok. Kraśnika", "Szlachcic współsprawca skatowania Wawrzyńca Maja", [w(71, 1684, "Krzysztof Nagórka", "Współsprawca", "Napaść na Rynku Kraśnickim")]),
    ("Sobieszczański", "(pasierb Nagórki)", "", "ok. Kraśnika", "Szlachcic, pasierb P. Nagórki", [w(71, 1684, "Sobieszczański pasierb P. Nagórki", "Współsprawca", "Napaść na Rynku Kraśnickim")]),
    ("Maryna", "Szatkowa", "", "Kraśnik", "Matka śmiertelnie pobitego Jakuba Pruszki [Szatka?]", [w(72, 1684, "Maryna Szatkowa", "Powódka / matka", "Skarga na Jakuba Łysa"), w(73, 1684, "Maryna Szatkowa", "Matka", "Obdukcja śmiertelnych ran syna")]),
    ("Wojciech", "Szotek", "", "Kraśnik", "Drugi mąż Maryny Szatkowej, mieszczanin kraśnicki", [w(72, 1684, "Wojciech Szotek", "Współskarżący", "Skarga na Jakuba Łysa")]),
    ("Jakub", "Łys", "", "Kraśnik (Przedmieście)", "Przedmieszczanin oskarżony o zabicie czeladnika Jakuba", [w(72, 1684, "Jakub Łys", "Oskarżony", "Śmiertelne pobicie sługi"), w(73, 1684, "Jakub Łys", "Sprawca", "Skatowanie siekierą i obuchiem"), w(74, 1684, "Łyś", "Oskarżony", "Process Sprawy z Łysiem o zabicie Czeladnika")]),
    ("Jakub", "Pruszka", "[Szatek?]", "Kraśnik", "Służebny Jakuba Łysa, śmiertelnie pobity (zmarły)", [w(72, 1684, "Jakub Pruszka [?]", "Ofiara pobicia", "Syn Maryny Szatkowej i Stanisława"), w(73, 1684, "Jakub", "Ofiara śmiertelna", "Rany głowy, kości i mózgu")]),
    ("Stanisław", "Szatek", "", "Kraśnik", "Pierwszy mąż Maryny Szatkowej, ojciec Jakuba", [w(72, 1684, "Stanisław", "Ojciec (zmarły)", "Pierwszy mąż Maryny Szatkowej")]),
    ("Leyba", "Żyd", "", "Kraśnik", "Pozwany o wyderkaufy kościelne i grunt (1674)", [w(75, 1674, "Leyba Judaeus", "Pozwany", "Wyderkaufy kościoła i bractwa; spór z Cyrulikiem")]),
    ("Cyrulik", "Żyd", "", "Kraśnik", "Cyrulik i właściciel domu w Kraśniku", [w(70, 1684, "Żyd Cyrulik", "Gospodarz domu", "Oględziny Wawrzyńca Maja"), w(75, 1674, "Cyrulik", "Strona sporu", "Spór gruntowy z Leybą Żydem")]),
    ("Jakub", "Lisek", "Jacobus Lisek", "Kraśnik", "Powód przeciwko Maciejowi Szczepikowi o 7 złp (1674)", [w(75, 1674, "Jacobus Lisek", "Powód", "7 złp za rolę")]),
    ("Maciej", "Szczepik", "[Szezepik?], Mathias", "Kraśnik", "Pozwany przez Jakuba Liska o 7 złp (1674)", [w(75, 1674, "Mathias Szczepik [Szezepik?]", "Pozwany", "Dług 7 złp za rolę")]),
    ("Katarzyna", "Piotrowska", "Catharina Piotrowska", "Kraśnik", "Wdowa, powódka przeciwko Stanisławowi Kierdalowi (1674)", [w(75, 1674, "Catharina Piotrowska", "Powódka", "Dług 6 złp")]),
    ("Stanisław", "Kierdal", "Stanislaus Kierdal", "Kraśnik", "Pozwany przez Katarzynę Piotrowską o 6 złp (1674)", [w(75, 1674, "Stanislaus Kierdal", "Pozwany", "Nakaz spłaty 6 złp pod winą i więzieniem")]),
    ("Jan", "Orłowski", "Joannes Orłowski", "Kraśnik", "Sławetny, powód w sprawach przeciwko Stolarzowi i Tokarzowi (1674)", [w(75, 1674, "Joannes Orłowski", "Powód", "Spór o mieszkanie i czynsz")]),
    ("Kazimierz", "Stolarz", "Casimirus Stolarz", "Kraśnik", "Rzemieślnik pozwany przez Jana Orłowskiego (1674)", [w(75, 1674, "Casimirus Stolarz", "Pozwany", "Spór o mieszkanie i czynsz")]),
    ("Jan", "Tokarz", "Joannes Tokarz", "Kraśnik", "Rzemieślnik pozwany przez Jana Orłowskiego (1674)", [w(75, 1674, "Joannes Tokarz", "Pozwany", "Wizja przedniejsza")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part3.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part3.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
