# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part15.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part16.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

scan_meta = {s["nr_skanu"]: s for s in main_data}

def find_profile(nazwisko, imie, miejsce=None):
    for p in gen_data:
        if p["nazwisko"] == nazwisko and p["imie"] == imie:
            if miejsce is None or p["miejsce"] == miejsce:
                return p
    return None

def add_mention(nazwisko, imie, miejsce, funkcja, skan, rola, szczegoly, wariant=None):
    p = find_profile(nazwisko, imie, miejsce)
    if p is None:
        matches = [x for x in gen_data if x["nazwisko"] == nazwisko and x["imie"] == imie]
        if len(matches) == 1:
            p = matches[0]
    rok_str = str(scan_meta[skan]["data_rok"])
    if p is None:
        p = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant or "",
            "skany_list": [],
            "skany_roboczo": "",
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1682,
            "zakres_lat": rok_str,
            "liczba_wystapien": 0,
            "wystapienia": [],
            "notatka_biograficzna": ""
        }
        gen_data.append(p)
    else:
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja
        if wariant:
            existing_vars = [v.strip() for v in (p.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in wariant.split(",") if x.strip()]:
                if v not in existing_vars:
                    existing_vars.append(v)
            p["wariant_nazwiska"] = ", ".join(existing_vars)

    if skan not in p["skany_list"]:
        p["skany_list"].append(skan)
        p["skany_list"].sort()

    zapis_oryg = f"{imie} {nazwisko}" if imie and not imie.startswith("[") else nazwisko
    if not any(w["skan"] == skan and w["rola"] == rola and w.get("kwota_ctx") == szczegoly for w in p["wystapienia"]):
        p["wystapienia"].append({
            "skan": skan,
            "fol": scan_meta[skan]["strona_pagina"],
            "rok": rok_str,
            "rola": rola,
            "kwota_ctx": szczegoly,
            "zapis_oryg": zapis_oryg,
            "opis": scan_meta[skan]["opis_pozycji"]
        })

# === PARTIA 16 (skany 376-400) ===

# Skan 376
add_mention("Łaciński", "Jan", "Kraśnik", "Młodzieniec (Adolescens) / Świadek", 376, "Świadek", "Zeznanie o pobiciu Stanisława Rzackowskiego przez Łukasza Soloja")
add_mention("Rzackowski", "Stanisław", "Kraśnik", "Poszkodowany / Instygator", 376, "Instygator / Poszkodowany", "Pobicie przez Łukasza Soloja w dzień Wszystkich Świętych")
add_mention("Soloy", "Łukasz", "Kraśnik", "Pozwany / Sprawca", 376, "Pozwany / Sprawca", "Pobicie Stanisława Rzackowskiego z dwoma synami")
add_mention("Xender", "[Żyd]", "Kraśnik", "Żyd / Powód", 376, "Powód", "Nagłówek rozprawy z Andrzejem Macalem (10 XI 1682)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 376, "Obwiniony", "Nagłówek rozprawy przed połączonym sądem", wariant="Macal")
add_mention("Korzennik", "Heliasz", "Kraśnik", "Niewierny Żyd / Powód", 376, "Powód", "Sprawa przeciw St. Soleckiemu i W. Borowskiemu o dług za towar (70 złp [?])")
add_mention("Solecki", "Stanisław", "Kraśnik", "Pozwany", 376, "Pozwany", "Dług za towar wobec Żyda Heliasza Korzennika")
add_mention("Borowski", "Wojciech", "Kraśnik", "Pozwany", 376, "Pozwany", "Dług za towar wobec Żyda Heliasza Korzennika", wariant="Bozowski [?]")
add_mention("Borowicz", "Wojciech", "Kraśnik", "Wzmiankowany", 376, "Wzmiankowany", "Nieobecny współuczestnik rozliczeń Borowskiego")

# Skan 377
add_mention("Waszkowski", "Kazimierz", "Kraśnik", "Uczciwy / Powód", 377, "Powód", "Skarga przeciw ławnikowi Tomaszowi Pazikiewicowi", wariant="Wasiekowski [?]")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Ławnik / Pozwany", 377, "Pozwany / Reprotestujący", "Spór z Kazimierzem Waszkowskim i jego żoną")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt i Sędzia Ordynaryjny Kraśnicki", 377, "Manifestujący (Wójt)", "Manifestacja przeciw Łukaszowi Korbanowskiemu i Ignacemu")
add_mention("Korbanowski", "Łukasz", "Kraśnik", "Pozwany", 377, "Pozwany", "Manifestacja wójta Walentego Janaszkowica", wariant="Korbanowski [?]")

# Skan 378
add_mention("Solecki", "Stanisław", "Kraśnik", "Manifestujący", 378, "Manifestujący", "Manifestacja o zapis na kilkanaście złotych")
add_mention("Borowski", "Wojciech", "Kraśnik", "Manifestujący", 378, "Manifestujący", "Manifestacja o zapis na kilkanaście złotych")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Pozwany", 378, "Pozwany", "Manifestacja Soleckiego i Borowskiego")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany", 378, "Pozwany", "Manifestacja Soleckiego i Borowskiego")
add_mention("Bermiateł", "Marcin", "Kraśnik", "Pozwany", 378, "Pozwany", "Manifestacja Soleckiego i Borowskiego o kilkanaście złp", wariant="Bermiateł [?]")

# Skan 379
add_mention("Korzennik", "Heliasz", "Kraśnik", "Niewierny Żyd / Powód", 379, "Powód", "Wyrok o 70 złp 18 gr [?] przeciw Soleckiemu i Borowskiemu")
add_mention("Solecki", "Stanisław", "Kraśnik", "Pozwany", 379, "Pozwany", "Nakaz zapłaty 70 złp 18 gr [?] Żydowi Heliaszowi Korzennikowi")
add_mention("Borowski", "Wojciech", "Kraśnik", "Pozwany", 379, "Pozwany", "Nakaz zapłaty 70 złp 18 gr [?] Żydowi Heliaszowi Korzennikowi")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Uczciwy / Powód", 379, "Powód", "Sprawa przeciw Stefanowi Strycharzowi o pobicie", wariant="Skulator [?], Mulator [?]")
add_mention("Strycharz", "Stefan", "Kraśnik", "Pozwany", 379, "Pozwany", "Sprawa z Mikołajem Mularzem o pobicie", wariant="Orzecharz [?]")
add_mention("Waszkowski", "Kazimierz", "Kraśnik", "Uczciwy / Powód", 379, "Powód", "Zeznania w sprawie z Pazikiewicem u Żyda Mośka")
add_mention("Sitarska", "Zofia", "Kraśnik", "Żona Sitarskiego / Świadek", 379, "Świadek", "Zeznanie o zajściu między Waszkowską a Pazikiewicem u Mośka")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 379, "Wzmiankowany", "Dom Żyda Mośka miejscem zajścia")
add_mention("Chrzelewski", "Jan", "Kraśnik", "Sławetny / Świadek", 379, "Świadek (2)", "Zeznanie na rzecz Tomasza Pazikiewica")
add_mention("Szymowski", "Jan", "Kraśnik", "Świadek obecny", 379, "Wzmiankowany", "Obecny u Żyda Mośka z Chrzelewskim")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Ławnik / Pozwany", 379, "Pozwany", "Zeznanie Jana Chrzelewskiego na jego rzecz")

# Skan 380
add_mention("Szymowski", "Stanisław", "Kraśnik", "Sławetny / Świadek", 380, "Świadek", "Relacja na rzecz Tomasza Pazikiewica o lżeniu go przez Waszkowską", wariant="Grymowski [?]")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Ławnik", 380, "Strona", "Relacja Stanisława Szymowskiego")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Instygator / Poszkodowany", 380, "Instygator", "Zeznania świadków o zwadzie ze Strycharzem", wariant="Mulator [?]")
add_mention("Strycharz", "Stefan", "Kraśnik", "Sprawca", 380, "Sprawca", "Zwada i porwanie się ze szklanicą na Mularza na weselu u Mośka")
add_mention("Siadkowski", "Sobestian", "Kraśnik", "Uczciwy / Świadek", 380, "Świadek (1)", "Zeznanie na rzecz Mikołaja Mularza", wariant="Siedlecki [?]")
add_mention("Łapczyński", "Wojciech", "Kraśnik", "Uczciwy / Świadek", 380, "Świadek (2)", "Zeznanie o weselu Żyda Mośka", wariant="Kowalczyk, Łapczycki [?]")
add_mention("Sosnowski", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 380, "Świadek (3)", "Potwierdzenie zeznania Łapczyńskiego przeciw Strycharzowi", wariant="Srokowski [?]")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 380, "Wzmiankowany", "Wesele w domu Żyda Mośka")

# Skan 381
add_mention("Goczyński", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 381, "Świadek", "Zeznanie na rzecz Stefana Strycharza", wariant="Górczyński [?]")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Powód", 381, "Powód", "Wyrok przeciw Stefanowi Strycharzowi")
add_mention("Strycharz", "Stefan", "Kraśnik", "Pozwany / Skazany", 381, "Pozwany / Skazany", "Skazany na niedzielę więzienia, koszty i vadium pokoju")
add_mention("Maślarczyk", "Sobestian", "Kraśnik", "Uczciwy / Pozwany", 381, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Wigdora o 4 złp", wariant="Maślarz [?]")
add_mention("Wigdor", "Wigdor", "Kraśnik", "Żyd / Instygator", 381, "Instygator", "Kontumacja Sobestiana Maślarczyka o 4 złp")
add_mention("Gąsiorek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 381, "Powód", "Sprawa przeciw Marcinowi Rowernatowi o dług")
add_mention("Rowernat", "Marcin", "Kraśnik", "Uczciwy / Pozwany", 381, "Pozwany", "Sprawa z Żydem Gąsiorkiem o dług pożyczony", wariant="Bernat [?]")

# Skan 382
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 382, "Powód", "Ponowienie skargi po torturach Macala (26 XI 1682)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony / Uwolniony", 382, "Obwiniony (Uwolniony)", "Wytrzymał tortury bez przyznania się; uwolniony przez połączony sąd", wariant="Macal")
add_mention("Macal", "Mikołaj", "Kraśnik", "Brat Andrzeja", 382, "Wzmiankowany", "Żyd Xender domagał się jego poręczenia")

# Skan 383
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 383, "Powód (Apelujący)", "Nakaz zwrotu 10 złp kosztów egzekutora; apelacja do Pani Zamoyskiej")
add_mention("Macala", "Andrzej", "Kraśnik", "Uwolniony", 383, "Uwolniony (Stawiający porękę)", "Postawienie czterech rękojemców po uwolnieniu z więzienia", wariant="Macal")
add_mention("Zamoyska", "Dorota", "Kraśnik", "Jaśnie Wielmożna Pani Kraśnika", 383, "Sąd apelacyjny", "Apelacja Żyda Xendra skierowana do Jaśnie Wielmożnej Pani")
add_mention("Macal", "Józef", "Kraśnik", "Syn Andrzeja", 383, "Współporęczony", "Objęty poręczeniem po uwolnieniu ojca")
add_mention("Grzymała", "Jan", "Kraśnik", "Ławnik Kraśnicki", 383, "Poręczyciel (Fideiussor)", "Rękojemca za Andrzeja Macala", wariant="Grymuszka [?]")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Mieszczanin Kraśnicki", 383, "Poręczyciel (Fideiussor)", "Rękojemca za Andrzeja Macala")
add_mention("Lisek", "Jakub", "Kraśnik", "Mieszczanin Kraśnicki", 383, "Poręczyciel (Fideiussor)", "Rękojemca za Andrzeja Macala")
add_mention("Siadkowski", "Sobestian", "Kraśnik", "Mieszczanin Kraśnicki", 383, "Poręczyciel (Fideiussor)", "Rękojemca za Andrzeja Macala", wariant="Siedlecki [?]")

# Skan 384
add_mention("Wigdor", "Wigdor", "Kraśnik", "Niewierny Żyd / Aresztujący", 384, "Aresztujący", "Potrójny areszt na uwięzionym Wojciechu Kogayu o 6 złp")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Uwięziony", 384, "Objęty aresztem (Carceratus)", "Areszt na 6 złp z instancji Żyda Wigdora")
add_mention("Pastuszkowa", "[Wdowa]", "Kraśnik", "Uczciwa Wdowa / Powódka", 384, "Powódka", "Sprawa przeciw Maciejowi Peonikowi o 6 złp za rolę")
add_mention("Peonik", "Maciej", "Kraśnik", "Pozwany (Submittent)", 384, "Pozwany (Submittent)", "Submisja na oddanie 6 złp wdowie Pastuszkowej")
add_mention("Kuczewiczowa", "Elżbieta", "Kraśnik", "Uczciwa Wdowa / Sprzedająca", 384, "Sprzedająca", "Sprzedaż połowy niwy Grzymałowskiej Szymonowi Kosińskiemu za 50 złp")
add_mention("Kuczewicz", "Wojciech", "Kraśnik", "Zmarły mąż Elżbiety", 384, "Wzmiankowany (zmarły)", "Po nim połowa niwy Grzymałowskiej")
add_mention("Grzymała", "Jan", "Kraśnik", "Opiekun", 384, "Opiekun / Asystujący", "Asystencja przy sprzedaży niwy przez Elżbietę Kuczewiczową")
add_mention("Kosiński", "Szymon", "Kraśnik", "Sławetny / Nabywca", 384, "Nabywca", "Kupno połowy niwy Grzymałowskiej za 50 złp")
add_mention("Kowalik", "Tomasz", "Kraśnik", "Sąsiad", 384, "Wzmiankowany (miedza)", "Sąsiad niwy Grzymałowskiej", wariant="Staś")
add_mention("Sandomierski", "Józef", "Kraśnik", "Sąsiad", 384, "Wzmiankowany (miedza)", "Sąsiad niwy Grzymałowskiej", wariant="Kusz")

# Skan 385
add_mention("Kuczewiczowa", "Elżbieta", "Kraśnik", "Sprzedająca", 385, "Sprzedająca (dok.)", "Dok. rezygnacji niwy Grzymałowskiej")
add_mention("Kosiński", "Szymon", "Kraśnik", "Nabywca", 385, "Nabywca (dok.)", "Dok. rezygnacji niwy Grzymałowskiej")
add_mention("Dębik", "Marcin", "Kraśnik", "Powód", 385, "Powód", "Sprawa przeciw Jakubowi Cwieczkowi i żonie o słowa zelżywe")
add_mention("Cwieczek", "Jakub", "Kraśnik", "Pozwany", 385, "Pozwany", "Sprawa z Marcinem Dębikiem o zniewagę żony")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Submittent", 385, "Submittent", "Submisja na 12 złp dla proboszcza konwentu kraśnickiego")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Woźny / Poręczyciel", 385, "Poręczyciel", "Ręczy za dług 12 złp Wojciecha Kogaya")
add_mention("Siadkowski", "Sobestian", "Kraśnik", "Poręczyciel", 385, "Poręczyciel", "Ręczy za dług 12 złp Wojciecha Kogaya")
add_mention("Kowalska", "Jadwiga", "Kraśnik", "Poręczycielka", 385, "Poręczycielka", "Ręczy za dług 12 złp Wojciecha Kogaya", wariant="Kowalikowa [?]")
add_mention("Erszko", "Wigdorowic", "Kraśnik", "Niewierny Żyd / Powód", 385, "Powód", "Sprawa przeciw Sobestianowi Maślarczykowi")
add_mention("Maślarczyk", "Sobestian", "Kraśnik", "Pozwany", 385, "Pozwany", "Dylacja w sprawie z Żydem Wigdorem Erskowicem")

# Skan 386
add_mention("Reszka", "Stanisław", "Kraśnik", "Uczciwy / Sprzedający", 386, "Sprzedający", "Sprzedaż ogrodu Węgłowskiego na Podlesiu Stanisławowi Grymuszce za 100 złp")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Rajca Kraśnicki / Nabywca", 386, "Nabywca", "Kupno ogrodu Węgłowskiego na Podlesiu za 100 złp")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Uczciwy / Sprzedający", 386, "Sprzedający", "Sprzedaż ogrodu Reszce; sprzedaż części roli na niwie Łęczyńskiej Peonikowi za 36 złp")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sąsiad", 386, "Wzmiankowany (miedza)", "Folwark sąsiadujący z ogrodem Węgłowskim")
add_mention("Kogay", "Wojciech", "Kraśnik", "Sąsiad", 386, "Wzmiankowany (miedza)", "Ogród sąsiadujący z ogrodem Węgłowskim")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 386, "Wójt Kraśnicki", "Rezygnacja w domu wójtowskim")
add_mention("Peonik", "Maciej", "Kraśnik (Podlesie)", "Uczciwy / Nabywca", 386, "Nabywca", "Kupno roli na niwie Łęczyńskiej od St. Kawrockiego za 36 złp")
add_mention("Posławski", "Stanisław", "Kraśnik (Podlesie)", "Sąsiad", 386, "Wzmiankowany (miedza)", "Miedza roli sprzedawanej na niwie Łęczyńskiej", wariant="Posławski [?]")
add_mention("Kowalik", "Wojciech", "Kraśnik (Podlesie)", "Sąsiad", 386, "Wzmiankowany (miedza)", "Miedza roli na niwie Łęczyńskiej", wariant="Pielaszkiewicz")

# Skan 387
add_mention("Solecki", "Stanisław", "Kraśnik", "Uczciwy / Protestujący", 387, "Protestujący", "Protestacja przeciw Kogayowi o pobicie przy egzekucji")
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczciwy / Protestujący", 387, "Protestujący", "Protestacja przeciw Kogayowi o pobicie przy egzekucji")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany / Reprotestujący", 387, "Pozwany / Reprotestujący", "Reprotestacja i obdukcja ran przeciw Soleckiemu i Borowskiemu")
add_mention("Błażej", "[Czeladnik Kogaya]", "Kraśnik", "Czeladnik Wojciecha Kogaya", 387, "Współsprawca", "Udział z Kogayem w wypchnięciu egzekutorów")
add_mention("Korzennik", "Heliasz", "Kraśnik", "Żyd", 387, "Wzmiankowany", "Egzekucja o dług za skóry dla Żyda Heliasza")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 387, "Ławnik delegowany", "Obdukcja ran Wojciecha Kogaya")

# Skan 388
add_mention("Szafrankowa", "Marianna", "Kraśnik", "Uczciwa Wdowa / Testatorka", 388, "Testatorka", "Testament przed ławnikiem Pawłem Norkowskim (podział ćwierci roli)")
add_mention("Szafranek", "Adam", "Kraśnik", "Zmarły mąż Marianny", 388, "Wzmiankowany (zmarły)", "Mąż testatorki Marianny Szafrankowej")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 388, "Wójt Kraśnicki", "Delegacja ławnika do spisania testamentu")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 388, "Ławnik spisujący testament", "Spisanie ostatniej woli Marianny Szafrankowej")
add_mention("Szafranek", "Tomasz", "Kraśnik", "Syn Adama i Marianny", 388, "Spadkobierca (Syn)", "Zapis ćwierci roli i spłaty długu")
add_mention("Szafranek", "Bartosz", "Kraśnik", "Syn Adama i Marianny", 388, "Spadkobierca (Syn)", "Zapis ćwierci roli i spłaty długu")
add_mention("Szafranek", "Stanisław", "Kraśnik", "Syn Adama i Marianny", 388, "Spadkobierca (Syn najmłodszy)", "Zapis ćwierci roli pod opieką P. Zielińskiego")
add_mention("Kempa", "Tomasz", "Kraśnik", "Wierzyciel", 388, "Wierzyciel", "Spłata 15 złp z testamentu Szafrankowej")
add_mention("Kempa", "Bartosz", "Kraśnik", "Wierzyciel", 388, "Wierzyciel", "Spłata 15 złp z testamentu Szafrankowej")
add_mention("Pielaszkowa", "Jadwiga", "Kraśnik", "Wzmiankowana", 388, "Wzmiankowana", "Dług 15 złp po Jadwidze Pielaszkowej")
add_mention("Zieliński", "[Pan]", "Kraśnik", "Opiekun", 388, "Opiekun testamentowy", "Wyznaczony opiekunem najmłodszego Stanisława Szafranka", wariant="Zieliński [?]")
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczciwy / Powód", 388, "Powód", "Sprawa przeciw Kogayowi o pobicie (11 XII 1682)")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 388, "Pozwany", "Sprawa z Borowskim; nakaz zapłaty 8 złp Żydowi Korzennikowi")
add_mention("Korzennik", "Heliasz", "Kraśnik", "Niewierny Żyd / Powód", 388, "Powód", "Sprawa o 8 złp przeciw Wojciechowi Kogayowi")

# Skan 389
add_mention("Wigdor", "Wigdor", "Kraśnik", "Niewierny Żyd / Powód", 389, "Powód", "Wyrok przeciw Sobestianowi Maślarczykowi (36 złp / 3 raty po 6 złp)")
add_mention("Maślarczyk", "Sobestian", "Kraśnik", "Furman / Pozwany", 389, "Pozwany (Skazany)", "Podróże furmańskie do Żmigrodu i Wrocławia; spłata długu w 3 ratach po 6 złp")
add_mention("Polak", "Grzegorz", "Kraśnik", "Uczciwy / Pozwany", 389, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Heliasza Srebrnickiego o 26 złp")
add_mention("Srebrnicki", "Heliasz", "Kraśnik", "Niewierny Żyd / Instygator", 389, "Instygator", "Kontumacja Grzegorza Polaka o 26 złp", wariant="Korzennik [?]")
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczciwy / Powód", 389, "Powód", "Odesłanie sprawy z Kogayem do przysięgi (14 XII 1682)")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 389, "Pozwany", "Odesłanie sprawy z Borowskim do przysięgi")
add_mention("Dorek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Mieszczanin / Protestujący", 389, "Protestujący", "Protestacja przeciw Sobestianowi Studnickiemu o uderzenie", wariant="Dorotka [?]")
add_mention("Studnicki", "Sobestian", "Kraśnik", "Uczciwy / Pozwany", 389, "Pozwany / Sprawca", "Uderzenie Żyda Dorka w sieni")

# Skan 390
add_mention("Macala", "Andrzej", "Kraśnik", "Uczciwy / Sprzedający", 390, "Sprzedający", "Sprzedaż placu na ulicy Lubelskiej Żydowi Berkowi Koplowiczowi za 60 złp", wariant="Macal")
add_mention("Koplowicz", "Berek", "Kraśnik", "Niewierny Żyd / Nabywca", 390, "Nabywca", "Kupno placu na ulicy Lubelskiej od Andrzeja Macala za 60 złp", wariant="Peretz [?]")
add_mention("Ćmul", "[Malarz]", "Kraśnik (ul. Lubelska)", "Malarz / Sąsiad", 390, "Wzmiankowany (miedza)", "Sąsiad sprzedawanego placu na ulicy Lubelskiej")
add_mention("Wigdor", "Wigdor", "Kraśnik", "Niewierny Żyd / Protestujący", 390, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Sobestianowi Studnickiemu")
add_mention("Studnicki", "Sobestian", "Kraśnik", "Pozwany / Sprawca", 390, "Pozwany / Sprawca", "Napastowanie Żyda Chaima i pobicie Żyda Wigdora")
add_mention("Chaim", "[Żyd]", "Kraśnik", "Żyd", 390, "Wzmiankowany", "Broniony przez Wigdora przed Studnickim")

# Skan 391
add_mention("Kogay", "Wojciech", "Kraśnik", "Powód", 391, "Powód", "Odesłanie sprawy z Wojciechem Borowskim po świętach")
add_mention("Borowski", "Wojciech", "Kraśnik", "Pozwany", 391, "Pozwany", "Odesłanie sprawy z Kogayem po świętach")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt i Sędzia Ordynaryjny Kraśnicki", 391, "Wójt Kraśnicki", "Limitatio Causarum na Święta Bożego Narodzenia 1682 r.")

# Skan 392
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt i Sędzia Ordynaryjny Kraśnicki", 392, "Przewodniczący sądu", "Otwarcie pierwszej sesji Wielkiego Sądu Gajonego w 1683 r.")

# Skan 393
add_mention("Kogay", "Wojciech", "Kraśnik", "Garbarz / Instygator", 393, "Instygator", "Zeznania pięciu świadków o najściu Borowskiego i Soleckiego")
add_mention("Kaczorowski", "Stanisław", "Kraśnik", "Uczciwy Mieszczanin / Świadek", 393, "Świadek (1)", "Zeznanie z instancji Wojciecha Kogaya", wariant="Kaczkowski [?]")
add_mention("Potocki", "Adam", "Kraśnik", "Uczciwy / Świadek", 393, "Świadek (2)", "Zeznanie o egzekucji w domu Kogaya")
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczestnik zajścia", 393, "Sprawca", "Zabranie kożucha i pobicie Kogaya podczas egzekucji")
add_mention("Solecki", "Stanisław", "Kraśnik", "Uczestnik zajścia", 393, "Uczestnik zajścia", "Obecny przy egzekucji w domu Kogaya")
add_mention("Banaszek", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 393, "Świadek (3)", "Zeznanie o zabraniu kożucha przez Borowskiego")
add_mention("Kempa", "Maciej", "Kraśnik", "Pracowity / Świadek", 393, "Świadek (4)", "Zeznanie o krzykach w domu Kogaya", wariant="Kempka")
add_mention("Świerszczek", "Wojciech", "Kraśnik", "Uczciwy / Świadek", 393, "Świadek (5)", "Zeznanie o szarpaninie o kożuch", wariant="Świerszczowicz [?]")

# Skan 394
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczciwy / Powód", 394, "Powód", "Zeznania na jego rzecz o pobiciu podczas egzekucji")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany", 394, "Pozwany", "Oskarżony o pobicie Borowskiego podczas egzekucji")
add_mention("Słowiecki", "Sobestian", "Kraśnik", "Uczciwy / Świadek", 394, "Świadek (1)", "Wysłany przez cechmistrza na egzekucję do Kogaya", wariant="Słoniecki [?]")
add_mention("Solecki", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 394, "Świadek (2)", "Potwierdzenie zeznania Słowieckiego przeciw Kogayowi")
add_mention("Błażej", "[Czeladnik Kogaya]", "Kraśnik", "Czeladnik Kogaya", 394, "Współsprawca", "Udział z Kogayem w pobiciu Borowskiego")
add_mention("Korzennik", "Heliasz", "Kraśnik", "Żyd", 394, "Wzmiankowany", "Dług za skóry dla Żyda Heliasza")

# Skan 395
add_mention("Gąsiorek", "Abis", "Kraśnik", "Niewierny Żyd / Protestujący", 395, "Protestujący", "Protestacja przeciw Szymonowi Soleckiemu o uderzenie i zabranie chustki", wariant="Abus [?]")
add_mention("Solecki", "Szymon", "Kraśnik", "Pozwany / Świadek", 395, "Pozwany / Świadek (4)", "Protestacja Gąsiorka; zeznanie o bójce w Bramie Murowanej")
add_mention("Kanaszkowic", "Wojciech", "Kraśnik", "Sławetny / Poszkodowany", 395, "Instygator / Poszkodowany", "Pobicie w Bramie Murowanej na Trzech Króli przez Żydów", wariant="Janaszkowic [?]")
add_mention("Solecki", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 395, "Świadek (1, 5)", "Zeznania o pobiciu Kanaszkowica przez Żyda Feliksa w Bramie Murowanej", wariant="Czerwoniak [?]")
add_mention("Feliks", "[Żyd]", "Kraśnik", "Żyd / Sprawca", 395, "Sprawca", "Bicie Wojciecha Kanaszkowica w Bramie Murowanej")
add_mention("Słowiecki", "Sobestian", "Kraśnik", "Uczciwy / Świadek", 395, "Świadek (2)", "Zeznanie o biciu Kanaszkowica przez Żyda Feliksa", wariant="Słoniecki [?]")
add_mention("Borowikowa", "Ewa", "Kraśnik", "Uczciwa / Świadek", 395, "Świadek (3)", "Małżonka Wojciecha Borowika o biciu Kanaszkowica")
add_mention("Borowski", "Wojciech", "Kraśnik", "Mąż Ewy", 395, "Wzmiankowany (małżonek)", "Mąż świadka Ewy Borowikowej", wariant="Borowik")

# Skan 396
add_mention("Feliks", "[Żyd]", "Kraśnik", "Żyd / Sprawca", 396, "Sprawca (dok.)", "Wyrwanie kija i wołanie na Kanaszkowica")
add_mention("Kanaszkowic", "Wojciech", "Kraśnik", "Poszkodowany", 396, "Poszkodowany (dok.)", "Dokończenie zeznań o pobiciu w bramie")
add_mention("Sęk", "Grzegorz", "Kraśnik", "Uczciwy / Świadek", 396, "Świadek", "Zeznanie z instancji Żyda Mośka o ciskaniu kamieniami", wariant="Sękowski [?]")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 396, "Instygator / Powód", "Sprawa przeciw Maciejowi Pielaszkiewiczowi")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany", 396, "Pozwany", "Sprawy z Żydem Mośkiem oraz z Maciejem Dankiewicem z Opola")
add_mention("Solecki", "Szymon", "Kraśnik", "Pozwany", 396, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Abrahama")
add_mention("Abraham", "[Żyd]", "Kraśnik", "Żyd / Instygator", 396, "Instygator", "Kontumacja Szymona Soleckiego")
add_mention("Dankiewic", "Maciej", "Opole", "Mieszczanin Opolski / Powód", 396, "Powód", "Proces przeciw Maciejowi Pielaszkiewiczowi o dług po Wojciechu Furmanie")
add_mention("Furman", "Wojciech", "Tarnogród", "Zmarły / Dłużnik", 396, "Wzmiankowany", "Dług po Wojciechu Furmanie z Tarnogrodu")
add_mention("Pielaszkiewicz", "Marcin", "Kraśnik", "Wzmiankowany", 396, "Wzmiankowany", "Wzmiankowany w procesie Dankiewica z Pielaszkiewiczem")
add_mention("Grudniewic", "Jan", "Kraśnik", "Wzmiankowany (uwięziony)", 396, "Wzmiankowany", "Wzmiankowany w procesie o dług po Furmanie")

# Skan 397
add_mention("Dankiewic", "Maciej", "Opole", "Mieszczanin Opolski / Powód", 397, "Powód (dok.)", "Wyrok nakazujący zapłatę 110 złp")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany", 397, "Pozwany (Skazany)", "Nakaz zadośćuczynienia Maciejowi Dankiewicowi (110 złp)")
add_mention("Furman", "Wojciech", "Tarnogród", "Wzmiankowany", 397, "Wzmiankowany", "Dług po Wojciechu Furmanie z Tarnogrodu")
add_mention("Pielaszkiewicz", "Marcin", "Kraśnik", "Wzmiankowany", 397, "Wzmiankowany", "Wzmiankowany w wyroku")
add_mention("Grudniewic", "Jan", "Kraśnik", "Uwolniony z więzienia", 397, "Uwolniony za poręką", "Uwolniony z więzienia za poręką mieszczan kraśnickich")

# Skan 398
add_mention("Grudniewic", "Jan", "Kraśnik", "Uwolniony z więzienia", 398, "Uwolniony (Podpisujący)", "Poręczenie sześciu mieszczan w sprawie 110 złp")
add_mention("Kominkowski", "Paweł", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica", wariant="Klonowski [?]")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica")
add_mention("Borowski", "Wojciech", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica")
add_mention("Młynarczyk", "Jakub", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Sławetny Obywatel / Poręczyciel", 398, "Poręczyciel (Fideiussor)", "Ręczy za Jana Grudniewica")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sławetny / Wierzyciel", 398, "Wierzyciel", "Submisja na 110 złp")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Ojciec Jana", 398, "Podpisujący (Ojciec)", "Współpodpisany pod poręczeniem syna Jana")
add_mention("Grudniewicowa", "Zofia", "Kraśnik", "Żona Jana", 398, "Podpisująca (Małżonka)", "Współpodpisana pod poręczeniem męża Jana")

# Skan 399
add_mention("Grudniewic", "Jan", "Kraśnik", "Uwolniony", 399, "Uwolniony (dok.)", "Dokończenie klauzuli poręczenia")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Wierzyciel", 399, "Wierzyciel (dok.)", "Dokończenie klauzuli poręczenia")
add_mention("Ziółkowski", "Maciej", "Kraśnik", "Uczciwy Kowal / Protestujący", 399, "Protestujący", "Protestacja przeciw Sobestianowi Stadnickiemu o zniewagę", wariant="Kowal, Dziubkowski [?]")
add_mention("Stadnicki", "Sobestian", "Kraśnik", "Pozwany", 399, "Pozwany", "Oskarżony o nazwanie Macieja Ziółkowskiego czarownikiem")
add_mention("Polak", "Grzegorz", "Kraśnik", "Uczciwy / Pozwany", 399, "Pozwany", "Sprawa z prowizorami szpitala o 3-letnią prowizję od 100 złp")
add_mention("Bąb", "Sobestian", "Kraśnik", "Uczciwy / Pozwany", 399, "Pozwany", "Sprawa z prowizorami szpitala o czynsz z roli kupionej od Grymuzy", wariant="Bub [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Poprzedni właściciel roli", 399, "Wzmiankowany (ewiktor)", "Sprzedał rolę Sobestianowi Bąbowi")

# Skan 400
add_mention("Borowski", "Wojciech", "Kraśnik", "Uczciwy / Powód", 400, "Powód", "Wyrok połączonego sądu przeciw Wojciechowi Kogayowi")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany / Skazany", 400, "Pozwany / Skazany", "Skazany na grzywny, przeprosiny w cechu i koszty w sprawie Borowskiego")
add_mention("Korzennik", "Heliasz", "Kraśnik", "Żyd", 400, "Wzmiankowany", "Dług za skóry będący powodem egzekucji")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 400, "Świadek", "Relacja o nieboszczyku Balcerze, Janie Pacanowskim i dziewce Zofii")
add_mention("Pacanowski", "Jan", "Kraśnik", "Pan", 400, "Wzmiankowany", "Relacje Kawrockiego i Przyłuby o zajściu z jego udziałem")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Uczciwy / Świadek", 400, "Świadek", "Zeznanie o Janie Pacanowskim, Ignacym i Dankowicu")
add_mention("Dankowic", "[Nieznany]", "Kraśnik", "Uczestnik zajścia", 400, "Wzmiankowany", "Wzmiankowany w relacji Krzysztofa Przyłuby")

# Rekoncyliacja i deduplikacja profili (1 fizyczna osoba = 1 rekord)
seen_keys = {}
reconciled = []
for p in gen_data:
    key = (p["nazwisko"].strip().lower(), p["imie"].strip().lower(), p["miejsce"].strip().lower())
    if key in seen_keys:
        target = seen_keys[key]
        for s in p["skany_list"]:
            if s not in target["skany_list"]:
                target["skany_list"].append(s)
        if p.get("wariant_nazwiska"):
            ex = [v.strip() for v in (target.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in p["wariant_nazwiska"].split(",") if x.strip()]:
                if v not in ex:
                    ex.append(v)
            target["wariant_nazwiska"] = ", ".join(ex)
        for w in p["wystapienia"]:
            if not any(tw["skan"] == w["skan"] and tw["rola"] == w["rola"] and tw.get("kwota_ctx") == w.get("kwota_ctx") for tw in target["wystapienia"]):
                target["wystapienia"].append(w)
        continue
    seen_keys[key] = p
    reconciled.append(p)

for idx, p in enumerate(reconciled, 1):
    p["lp"] = idx
    p["skany_list"] = sorted(list(set(p["skany_list"])))
    p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
    years = sorted(list(set(int(str(w["rok"])[:4]) for w in p["wystapienia"] if str(w.get("rok", ""))[:4].isdigit())))
    if years:
        p["min_rok"] = years[0]
        p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
    p["liczba_wystapien"] = len(p["wystapienia"])
    for w in p["wystapienia"]:
        if not w.get("rola") or not w["rola"].strip():
            w["rola"] = "Wzmiankowany"
    if not p.get("funkcja") or not p["funkcja"].strip():
        p["funkcja"] = "Mieszkaniec / Strona"
    roles_summary = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part16.json", "w", encoding="utf-8") as f:
    json.dump(reconciled, f, ensure_ascii=False, indent=2)

with open("krasnik_j21_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'])
    for p in reconciled:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p.get("wariant_nazwiska", "")
        ])

print(f"Zapisano gen_data_j21_part16.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
