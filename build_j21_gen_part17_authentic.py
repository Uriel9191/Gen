# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part16.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part17.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1683,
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

# === PARTIA 17 (skany 401-425) ===

# Skan 401
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Poszkodowany (obdukcja)", 401, "Poszkodowany (obdukcja)", "Obdukcja ran ręki, boku i głowy", wariant="Przybył [?]")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 401, "Wójt Kraśnicki", "Delegacja ławników na obdukcję ran Przyłuby")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 401, "Ławnik delegowany", "Obdukcja ran Krzysztofa Przyłuby")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Ławnik Kraśnicki", 401, "Ławnik delegowany", "Obdukcja ran Krzysztofa Przyłuby")
add_mention("Sklara", "Józef", "Kraśnik", "Niewierny Żyd / Poszkodowany", 401, "Poszkodowany (obdukcja)", "Pobity w drodze do miasta przez Chudzika i Kowalewica")
add_mention("Chudzik", "Jan", "Kraśnik", "Sprawca", 401, "Sprawca", "Wskazany jako sprawca pobicia Żyda Sklary Józefa")
add_mention("Kowalewic", "[Nieznany]", "Kraśnik", "Sprawca", 401, "Sprawca", "Wskazany jako współsprawca pobicia Żyda Sklary Józefa")
add_mention("Jakub", "[Żyd]", "Kraśnik", "Niewierny Żyd / Poszkodowany", 401, "Poszkodowany (obdukcja)", "Obdukcja ran na policzku i ręce")
add_mention("Maślarczyk", "Sobestian", "Kraśnik", "Submittent", 401, "Submittent", "Nagłówek submisji z 5 II 1683 r.")

# Skan 402
add_mention("Rabacki", "Józef", "Kraśnik", "Pracowity / Instygator / Manifestujący", 402, "Instygator / Manifestujący", "Inkwizycja przeciw Krzysztofowi Przybyłowi [Przyłubie?] i manifestacja", wariant="Rabak [?]")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Uczciwy / Pozwany", 402, "Pozwany", "Bójka u Żyda Muchy z Józefem Rabakiem", wariant="Przybył [?]")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Uczciwy Rzeźnik / Świadek", 402, "Świadek (1)", "Zeznanie o bójce Rabaka z Przybyłem u Żyda Muchy")
add_mention("Mucha", "[Żyd]", "Kraśnik", "Niewierny Żyd / Świadek", 402, "Świadek (2)", "Zeznanie o hałasie między Przybyłem a Rabakiem")
add_mention("Tarkowa", "[Niewiasta]", "Kraśnik", "Uczciwa / Świadek", 402, "Świadek (3)", "Zeznanie o wołaniu Rabakowej na ratunek", wariant="Tarkowa [?]")
add_mention("Piotrowa", "[Żydówka]", "Kraśnik", "Niewierna Żydówka / Świadek", 402, "Świadek (4)", "Zeznanie o bójce w sieni między synem Przybyła a Rabakiem")

# Skan 403
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Poszkodowany / Instygator", 403, "Instygator / Poszkodowany", "Inkwizycja w sprawie pobicia przez Rabaka", wariant="Przybył [?]")
add_mention("Rabacki", "Józef", "Kraśnik", "Pozwany / Protestujący", 403, "Pozwany / Protestujący", "Bójka u Muchy i protestacja przeciw Przybyłowi", wariant="Rabak [?]")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Rzeźnik Kraśnicki / Świadek", 403, "Świadek (1)", "Zeznanie o bójce Rabaka z synem Przybyła")
add_mention("Mucha", "[Żyd]", "Kraśnik", "Niewierny Żyd / Świadek", 403, "Świadek (2)", "Zeznanie o zakrwawionym Rabaku")
add_mention("Bąkowa", "Anna", "Kraśnik", "Uczciwa / Świadek", 403, "Świadek (3)", "Zeznanie o hałasie między Przybyłem a Rabakiem", wariant="Bejowa [?]")
add_mention("Gąsiorowa", "[Żydówka]", "Kraśnik", "Niewierna Żydówka / Świadek", 403, "Świadek (4)", "Zeznanie o zajściu w domu Żyda Muchy")

# Skan 404
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik Kraśnicki / Sprzedający", 404, "Sprzedający", "Sprzedaż ćwierci roli Bielska na Zarzeczu Dubayom za 100 złp (przekr.)")
add_mention("Dubay", "Sobestian", "Kraśnik (Zarzecze)", "Uczciwy Przedmieszczanin / Nabywca", 404, "Nabywca", "Kupno ćwierci roli Bielska na Zarzeczu za 100 złp")
add_mention("Dubayowa", "Zuzanna", "Kraśnik (Zarzecze)", "Nabywczyni (małżonka)", 404, "Nabywczyni", "Kupno ćwierci roli Bielska z mężem Sobestianem")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 404, "Wójt Kraśnicki", "Rezygnacja w domu wójtowskim")
add_mention("Bogackowska", "[Niewiasta]", "Kraśnik (Zarzecze)", "Sąsiadka", 404, "Wzmiankowana (miedza)", "Miedza ćwierci roli Bielska")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Zarzecze)", "Sąsiad", 404, "Wzmiankowany (miedza)", "Miedza ćwierci roli Bielska")

# Skan 405
add_mention("Piotrowska", "Barbara", "Kraśnik", "Szlachetna Wdowa / Sprzedająca", 405, "Sprzedająca", "Sprzedaż placu w Rynku przy ul. Żydowskiej Żydowi Musze za 110 złp (przekr.)")
add_mention("Piotrowski", "Paweł", "Kraśnik", "Szlachetny (zmarły mąż)", 405, "Wzmiankowany (zmarły)", "Zmarły mąż Barbary Piotrowskiej")
add_mention("Grymuza", "Jan", "Kraśnik", "Opiekun przybrany", 405, "Opiekun / Asystujący", "Asystencja przy sprzedaży placu przez Barbarę Piotrowską")
add_mention("Mucha", "[Żyd]", "Kraśnik", "Niewierny Żyd / Nabywca", 405, "Nabywca (w imieniu zboru)", "Kupno placu w Rynku za 110 złp")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca Kraśnicki / Sąsiad", 405, "Wzmiankowany (miedza)", "Plac sąsiadujący w Rynku Kraśnickim")

# Skan 406
add_mention("Grzymała", "Wojciech", "Kraśnik", "Powód", 406, "Powód", "Sprawa przeciw Jakubowi Lisowi o kozę")
add_mention("Lisek", "Jakub", "Kraśnik", "Pozwany / Instygator", 406, "Pozwany / Instygator", "Sprawa o kozę; zeznania przeciw Wojciechowi Piaseckiemu", wariant="Lis")
add_mention("Dudkowski", "Marcin", "Kraśnik", "Uczciwy / Świadek", 406, "Świadek (1)", "Zeznanie o szkodzie w życie na wygonie do Cegielni")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Pozwany", 406, "Pozwany", "Wyzwiska wobec Jakuba Liska w Cegielni", wariant="Prasecki [?]")
add_mention("Rzepka", "Maciej", "Kraśnik", "Uczciwy Mieszczanin / Świadek", 406, "Świadek (2)", "Zeznanie o wyzwiskach Piaseckiego wobec Liska", wariant="Rzyga [?]")
add_mention("Maślarczyk", "Sobestian", "Kraśnik", "Uczciwy / Submittent", 406, "Submittent", "Submisja na 36 złp dla Żyda Marka Chaima (2 raty po 18 złp)")
add_mention("Chaim", "Marek", "Kraśnik", "Niewierny Żyd / Wierzyciel", 406, "Wierzyciel", "Submisja Maślarczyka na 36 złp")
add_mention("Swietec", "Kasper", "Kraśnik", "Uczciwy / Powód", 406, "Powód", "Wyrok przeciw Pawłowi Mądremu (7 złp [?])", wariant="Swietek [?]")
add_mention("Mądry", "Paweł", "Kraśnik", "Uczciwy / Pozwany", 406, "Pozwany", "Nakaz zapłaty Kasprowi Swietcowi", wariant="Mądrzyk [?]")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 406, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Mośka o 7 złp")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 406, "Instygator", "Kontumacja Tomasza Korbanowskiego o 7 złp")
add_mention("Peonik", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 406, "Świadek", "Zeznanie z instancji Jakuba Liska o świniach Piaseckiego", wariant="Pionik [?]")

# Skan 407
add_mention("Peonik", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 407, "Świadek (dok.)", "Dokończenie zeznania dla Jakuba Liska", wariant="Pionik [?]")
add_mention("Lisek", "Jakub", "Kraśnik", "Powód / Pozwany", 407, "Powód / Pozwany", "Spory z Wojciechem Grzymałą i Wojciechem Piaseckim", wariant="Lis")
add_mention("Wozganka", "Maciej", "Kraśnik", "Wzmiankowany świadek", 407, "Wzmiankowany", "Świadczył o wyzwiskach Piaseckiego wobec Liska", wariant="Wozganka [?]")
add_mention("Skramiński", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 407, "Powód", "Sprawa przeciw Tomaszowi Korbanowskiemu o kożuch i 6 złp", wariant="Kramiński [?]")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 407, "Pozwany", "Nakaz oddania 6 złp lub przysięgi Żydowi Skramińskiemu")
add_mention("Grzymała", "Wojciech", "Kraśnik", "Uczciwy / Powód", 407, "Powód", "Sprawa z Jakubem Liskiem o grunt i zboże")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 407, "Pozwany", "Sprawa z Jakubem Liskiem odesłana na inkwizycję", wariant="Prasecki [?]")
add_mention("Pełka", "Maciej", "Kraśnik", "Powód", 407, "Powód", "Sprawa przeciw Maciejowi Młynarczykowi o komorne")
add_mention("Młynarczyk", "Maciej", "Kraśnik", "Pozwany", 407, "Pozwany", "Sprawa z Maciejem Pełką o komorne i zboże")
add_mention("Abusiek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 407, "Powód", "Sprawa przeciw Marcinowi Pietraszki o 6 złp", wariant="Abus [?]")
add_mention("Pietraszki", "Marcin", "Kraśnik", "Pozwany", 407, "Pozwany", "Nakaz oddania 6 złp Żydowi Abusiekowi", wariant="Pietraski [?]")
add_mention("Czerwoniak", "Stanisław", "Kraśnik", "Pozwany", 407, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Hirscha", wariant="Czerwonka [?]")
add_mention("Hirsch", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 407, "Instygator", "Kontumacja Stanisława Czerwoniaka")

# Skan 408
add_mention("Luboniecki", "Maciej", "Lublin", "Sławetny Szewc / Powód", 408, "Powód", "Spór z Tomaszem Pazikiewicem o plac po zmarłym Piotrze (2 wpisy)", wariant="Łubnicki [?]")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Sławetny / Powód / Pozwany", 408, "Powód / Pozwany", "Spór z M. Lubonieckim; sprawa z T. Korbanowskim wg dekretu cechu szewskiego")
add_mention("Abrahamowic", "Mojżesz", "Kraśnik", "Powód", 408, "Powód", "Sprawa o dług żydowski przeciw Stanisławowi Leszkowicowi")
add_mention("Leszkowic", "Stanisław", "Kraśnik", "Pozwany", 408, "Pozwany (Skazany ad carceres)", "Skazany na więzienie za dług żydowski", wariant="Leszkowic [?]")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Instygator", 408, "Instygator", "Inkwizycja przeciw Jakubowi Liskowi", wariant="Prasecki [?]")
add_mention("Młynarczyk", "Jakub", "Kraśnik (Przedmieście)", "Uczciwy / Świadek", 408, "Świadek (1)", "Zeznanie z instancji Wojciecha Piaseckiego")
add_mention("Dąbkowa", "Ewa", "Kraśnik", "Świadek", 408, "Świadek (2)", "Zeznanie o kłótni Liska z Piaseckim", wariant="Dąbska [?]")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 408, "Pozwany", "Sprawa z Tomaszem Pazikiewicem według dekretu cechu szewskiego")

# Skan 409
add_mention("Luboniecki", "Maciej", "Lublin", "Uczciwy Szewc z Lublina / Manifestujący", 409, "Powód / Manifestujący", "Manifestacja z żoną Moniką Kościerzanką przeciw T. Pazikiewicowi o plac")
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Małżonka Macieja Lubonieckiego", 409, "Manifestująca (małżonka)", "Współmanifestująca z mężem o dziedzictwo placu po zmarłym Piotrze")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Mieszczanin Kraśnicki / Pozwany", 409, "Pozwany", "Spór z małżonkami Lubonieckimi o plac")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Protestujący / Sprawca", 409, "Protestujący / Sprawca", "Protestacja przeciw Liskowi; wskazany jako sprawca ran Liska")
add_mention("Lisek", "Jakub", "Kraśnik", "Pozwany / Poszkodowany", 409, "Pozwany / Poszkodowany", "Obdukcja ran głowy zadanych kołem przez Piaseckiego", wariant="Lis")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 409, "Wójt Kraśnicki", "Delegacja ławnika na obdukcję ran Liska")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 409, "Ławnik delegowany", "Obdukcja ran Jakuba Liska")

# Skan 410
add_mention("Lisek", "Jakub", "Kraśnik", "Uczciwy / Powód", 410, "Powód", "Dylacja w sprawie pobicia przeciw Wojciechowi Piaseckiemu", wariant="Lis")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Pozwany", 410, "Pozwany", "Sprawa z Jakubem Liskiem (22 II 1683)")
add_mention("Dubielowa", "Anna", "Kraśnik", "Uczciwa Wdowa / Testatorka", 410, "Testatorka", "Pierwsza redakcja testamentu (adnotacja Nullitatis, zapis 100 złp dla Bractwa Różańcowego)")
add_mention("Dubiel", "Michał", "Kraśnik", "Sławetny (zmarły mąż)", 410, "Wzmiankowany (zmarły)", "Zmarły mąż Anny Dubielowej")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 410, "Wójt Kraśnicki", "Delegacja ławników do spisania testamentu Dubielowej")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 410, "Ławnik delegowany", "Spisanie testamentu Anny Dubielowej")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 410, "Ławnik delegowany", "Spisanie testamentu Anny Dubielowej")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Ławnik Kraśnicki", 410, "Ławnik delegowany", "Spisanie testamentu Anny Dubielowej")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pisarz miejski / Rajca", 410, "Pisarz delegowany", "Spisanie testamentu Anny Dubielowej")
add_mention("Szmul", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel", 410, "Wierzyciel testamentowy", "Zapis 12 złp w testamencie Anny Dubielowej", wariant="Szmulek")
add_mention("Zelman", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel", 410, "Wierzyciel testamentowy", "Zapis 3 złp w testamencie Anny Dubielowej")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Wierzyciel testamentowy", 410, "Wierzyciel testamentowy", "Zapis 4 złp 15 gr w testamencie Dubielowej")
add_mention("Katarzyna", "[Wnuczka Dubielowej]", "Kraśnik (Zarzecze)", "Wnuczka Anny Dubielowej / Córka Mularza", 410, "Spadkobierczyni (Wnuczka)", "Legat chałupy na Zarzeczu")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Zięć Anny Dubielowej", 410, "Zięć / Egzekutor", "Ma sprawić pogrzeb Anny Dubielowej")
add_mention("Pilichowski", "Andrzej", "Kraśnik", "Wierzyciel", 410, "Wierzyciel testamentowy", "Obrachunek 70 złp w testamencie Dubielowej")
add_mention("Korbanowska", "Anna", "Kraśnik", "Córka Anny Dubielowej", 410, "Spadkobierczyni (Córka)", "Dziedziczka w testamencie Anny Dubielowej")

# Skan 411
add_mention("Dubielowa", "Anna", "Kraśnik", "Uczciwa Wdowa / Testatorka", 411, "Testatorka", "Oficjalny testament z 24 II 1683 r. (100 złp na Bractwo Różańca Św.)")
add_mention("Dubiel", "Michał", "Kraśnik", "Sławetny (zmarły mąż)", 411, "Wzmiankowany (zmarły)", "Mąż Anny Dubielowej")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 411, "Wójt przyjmujący testament", "Obecny przy spisaniu testamentu Dubielowej")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 411, "Ławnik obecny", "Obecny przy spisaniu testamentu Dubielowej")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Ławnik Kraśnicki", 411, "Ławnik obecny", "Obecny przy spisaniu testamentu Dubielowej")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 411, "Ławnik obecny", "Obecny przy spisaniu testamentu Dubielowej")
add_mention("Szmul", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel", 411, "Wierzyciel testamentowy", "Zapis 12 złp na msze św.", wariant="Szmulek")
add_mention("Zelman", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel", 411, "Wierzyciel testamentowy", "Zapis 3 złp 10 gr")
add_mention("Korzeń", "[Wójt z Rzeczycy]", "Rzeczyca", "Wójt z Rzeczycy", 411, "Wierzyciel testamentowy", "Zapis 2 złp w testamencie Dubielowej")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Wierzyciel", 411, "Wierzyciel testamentowy", "Zapis 1 złp 20 gr")
add_mention("Katarzyna", "[Wnuczka Dubielowej]", "Kraśnik (Zarzecze)", "Wnuczka Anny Dubielowej", 411, "Spadkobierczyni (Wnuczka)", "Legat chałupy z ogrodem")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Zięć / Egzekutor testamentu", 411, "Egzekutor testamentu", "Mianowany egzekutorem testamentu Anny Dubielowej")
add_mention("Korbanowska", "Anna", "Kraśnik", "Córka Anny Dubielowej", 411, "Spadkobierczyni (Córka)", "Podział ćwierci roli z Mikołajem Mularzem")

# Skan 412
add_mention("Józefowic", "Jakub", "Kraśnik", "Niewierny Żyd / Pozwany", 412, "Pozwany", "Manifestacja kuśnierza z Goraja o dług 55 złp z Modliborzyc")
add_mention("Szafranek", "Maciej", "Kraśnik", "Uczciwy / Sprzedający", 412, "Sprzedający", "Sprzedaż kwatery roli na Zarzeczu St. i A. Siadzikom za 36 złp")
add_mention("Szafrankowa", "Katarzyna", "Kraśnik", "Sprzedająca (małżonka)", 412, "Sprzedająca", "Sprzedaż kwatery roli na Zarzeczu z mężem Maciejem")
add_mention("Siadzik", "Stanisław", "Kraśnik (Zarzecze)", "Uczciwy / Nabywca", 412, "Nabywca", "Kupno kwatery roli na Zarzeczu za 36 złp")
add_mention("Siadzikowa", "Agnieszka", "Kraśnik (Zarzecze)", "Nabywczyni (małżonka)", 412, "Nabywczyni", "Kupno kwatery roli na Zarzeczu z mężem Stanisławem")

# Skan 413
add_mention("Chrzanowski", "Wojciech", "Łany [Ławki?]", "Pracowity / Powód", 413, "Powód", "Wyrok o płótno za 7 złp przeciw Kazimierzowi Krochmalowi")
add_mention("Krochmal", "Kazimierz", "Kraśnik", "Pracowity / Pozwany", 413, "Pozwany (Skazany)", "Nakaz oddania płótna za 7 złp i 2 złp kosztów", wariant="Krochmal [?]")
add_mention("Lisek", "Jakub", "Kraśnik", "Powód / Pozwany", 413, "Powód / Pozwany", "Zeznania w sprawie z Wojciechem Piaseckim", wariant="Lis")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Pozwany / Powód", 413, "Pozwany / Powód", "Spór o pobicie z Jakubem Liskiem")
add_mention("Ćwikiełka", "Matyjasz", "Kraśnik", "Uczciwy / Świadek", 413, "Świadek (1)", "Zeznanie o krzyku w domu Przyłuby", wariant="Mikiełka [?]")
add_mention("Peonik", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 413, "Świadek (2)", "Zeznanie o uderzeniu Liska kijem przez Piaseckiego", wariant="Pionik [?]")
add_mention("Dąbkowa", "Ewa", "Kraśnik", "Uczciwa / Świadek", 413, "Świadek", "Zeznanie na rzecz Piaseckiego o porwaniu kołka z płotu", wariant="Dąbska [?]")

# Skan 414
add_mention("Złobek", "Adam", "Kraśnik", "Powód", 414, "Powód", "Sprawa przeciw Krzysztofowi Przyłubie o sukcesję", wariant="Żłobek [?]")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Uczciwy / Pozwany", 414, "Pozwany", "Sprawa z Adamem Złobkiem o sukcesję", wariant="Przybył [?]")
add_mention("Rogalowski", "Jan", "Kraśnik", "Ksiądz Proboszcz / Powód", 414, "Powód (Sukcesor archidiakona)", "Spór sukcesyjny po śp. archidiakonie Sobestianie Wężykowskim")
add_mention("Wężykowski", "Sobestian", "Kraśnik", "Ksiądz Archidiakon Kraśnicki (zmarły)", 414, "Wzmiankowany (zmarły)", "Po nim sukcesja dochodzona przez ks. Jana Rogalowskiego")
add_mention("Srebrnicki", "Andrzej", "Kraśnik", "Wzmiankowany", 414, "Wzmiankowany", "Wpis łaciński w sprawie sukcesji archidiakona")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Uczciwy / Poręczyciel", 414, "Poręczyciel (Fideiussor)", "Poręczenie za uwięzionego szewca Marcina Biernatka")
add_mention("Biernatek", "Marcin", "Kraśnik", "Szewc / Uwięziony", 414, "Uwolniony za poręką", "Uwięziony o dług Żyda Gąsiorka", wariant="Szewc")
add_mention("Gąsiorek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Wierzyciel", 414, "Wierzyciel", "Dług Marcina Biernatka")

# Skan 415
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Powód (w imieniu Czernika)", 415, "Powód", "Sprawa przeciw braciom Czernikom o krowę i testament", wariant="Przybył [?]")
add_mention("Czernik", "Andrzej", "Kraśnik", "Strona", 415, "Strona", "Spór z braćmi o krowę i testament")
add_mention("Czernik", "Maciej", "Kraśnik", "Pozwany (Brat)", 415, "Pozwany", "Spór majątkowy z Andrzejem Czernikiem")
add_mention("Czernik", "Wojciech", "Kraśnik", "Pozwany (Brat)", 415, "Pozwany", "Spór majątkowy z Andrzejem Czernikiem")
add_mention("Czernik", "Stanisław", "Kraśnik", "Pozwany (Brat)", 415, "Pozwany", "Spór majątkowy z Andrzejem Czernikiem")
add_mention("Gąsiorek", "Abis", "Kraśnik", "Niewierny Żyd / Powód", 415, "Powód", "Wyrok przeciw Marcinowi Biernatkowi", wariant="Abus")
add_mention("Biernatek", "Marcin", "Kraśnik", "Uczciwy / Pozwany", 415, "Pozwany", "Nakaz zapłaty długu Żydowi Abusowi Gąsiorkowi")
add_mention("Grzybowa", "[Wdowa]", "Kraśnik", "Wdowa / Powódka", 415, "Powódka", "Sprawa przeciw Adamowi Złobkowi o rozebraną chałupę", wariant="Gzibowa [?]")
add_mention("Złobek", "Adam", "Kraśnik", "Uczciwy / Pozwany", 415, "Pozwany", "Sprawa z wdową Grzybową o chałupę", wariant="Żłobek [?]")
add_mention("Szafrański", "Wawrzyniec", "Kraśnik", "Ksiądz Bakałarz / Powód", 415, "Powód", "Wyrok przeciw Tomaszowi Korbanowskiemu (3 złp i więzienie)")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Pozwany (Skazany)", 415, "Pozwany / Skazany", "Skazany na więzienie i oddanie 3 złp Bakałarzowi")
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 415, "Powód", "Sprawa o 30 złp przeciw Wojciechowi Kogayowi")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany", 415, "Pozwany", "Dylacja na dług 30 złp wobec Marcina Sitarskiego")
add_mention("Pużyński", "Wojciech", "Kraśnik", "Uczciwy / Pełnomocnik", 415, "Pełnomocnik", "Protestacja w imieniu Jana Łubienieckiego i Katarzyny Mularzowej przeciw testamentowi Dubielowej", wariant="Płużyński [?]")
add_mention("Łubieniecki", "Jan", "Kraśnik", "Mocodawca", 415, "Protestujący (przez pełnomocnika)", "Protestacja przeciw testamentowi Anny Dubielowej", wariant="Luboniecki [?]")
add_mention("Dubielowa", "Anna", "Kraśnik", "Zmarła testatorka", 415, "Wzmiankowana (zmarła)", "Jej testament oprotestowany przez Pużyńskiego")

# Skan 416
add_mention("Pużyński", "Wojciech", "Kraśnik", "Pełnomocnik", 416, "Pełnomocnik (dok.)", "Dokończenie protestacji o 20 złp po Michale Dubielu", wariant="Płużyński [?]")
add_mention("Dubiel", "Michał", "Kraśnik", "Zmarły", 416, "Wzmiankowany (zmarły)", "Po nim 20 złp i rzeczy bez inwentarza")
add_mention("Rogalowski", "Jan", "Kraśnik", "Ksiądz / Powód", 416, "Powód", "Dylacja w sprawie z Grzegorzem Sielskim i Dorotą")
add_mention("Sielski", "Grzegorz", "Kraśnik", "Uczciwy / Pozwany", 416, "Pozwany", "Spór z ks. Janem Rogalowskim", wariant="Sielski [?]")
add_mention("Złobek", "Adam", "Kraśnik", "Uczciwy / Powód", 416, "Powód", "Sprawa przeciw sukcesorom Kudreliki i Krzysztofowi Przyłubie")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Pozwany", 416, "Pozwany", "Sprawa z Adamem Złobkiem", wariant="Przybył [?]")
add_mention("Peonik", "Stanisław", "Kraśnik", "Uczciwy / Manifestujący", 416, "Manifestujący", "Manifestacja przeciw Maciejowi Młynarczykowi o kawałek roli", wariant="Pionik [?]")
add_mention("Młynarczyk", "Maciej", "Kraśnik", "Uczciwy / Pozwany", 416, "Pozwany", "Oskarżony o zabranie kawałka roli przy łące")
add_mention("Bednarczyk", "Marcin", "Kraśnik", "Pozwany", 416, "Pozwany", "Sprawa spadkowa po zmarłej Biernackiej", wariant="Bednarczyk [?]")

# Skan 417
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Opiekun Kudrelów / Powód", 417, "Powód (Opiekun)", "Wyrok przeciw Kazimierzowi Pąskowskiemu o 8 złp", wariant="Przybył [?]")
add_mention("Pąskowski", "Kazimierz", "Kraśnik", "Pozwany (Skazany)", 417, "Pozwany (Skazany)", "Nakaz oddania 8 złp za grunty kupione od Mikołaja Mularza", wariant="Paskowski [?]")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Wzmiankowany", 417, "Wzmiankowany", "Poprzedni sprzedawca gruntów")
add_mention("Rogalowski", "Jan", "Kraśnik", "Ksiądz / Powód", 417, "Powód", "Limitacja sprawy do wójta")
add_mention("Pastuszka", "Stanisław", "Kraśnik", "Uczciwy / Powód", 417, "Powód", "Sprawa przeciw Wojciechowi Jardkowi o spasienie grochu")
add_mention("Jardek", "Wojciech", "Kraśnik", "Pozwany (Skazany)", 417, "Pozwany (Skazany)", "Nakaz oddania półtora korca grochu Stanisławowi Pastuszce", wariant="Jardejko [?]")

# Skan 418
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 418, "Powód", "Sprawa przeciw Tomaszowi Pazikiewicowi o 12 złp za skóry baranie")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 418, "Pozwany", "Sprawa z Żydem Mendlem o 12 złp")
add_mention("Dębik", "Stanisław", "Kraśnik", "Powód", 418, "Powód", "Spór z Maciejem Szafrankiem o kwaterę roli sprzedaną Siadzikowi")
add_mention("Szafranek", "Maciej", "Kraśnik", "Uczciwy / Pozwany", 418, "Pozwany", "Spór ze Stanisławem Dębikiem o kwaterę roli")
add_mention("Tuszyński", "Wojciech", "Kraśnik", "Powód", 418, "Powód", "Sprawa przeciw Mikołajowi Mularzowi o 100 złp i 50 złp")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Uczciwy / Pozwany", 418, "Pozwany", "Spór z Wojciechem Tuszyńskim o sumy na placu i domu", wariant="Skulator")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Uczciwy Mieszczanin / Protestujący", 418, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw tkaczowi Stanisławowi Reszce")
add_mention("Reszka", "Stanisław", "Kraśnik", "Tkacz / Pozwany", 418, "Pozwany / Sprawca", "Napad i pobicie Wojciecha Kominkowica u Żyda Bara [?]", wariant="Tkacz")

# Skan 419
add_mention("Pełka", "Maciej", "Kraśnik", "Powód", 419, "Powód", "Sprawa z Maciejem Młynarczykiem o mieszkanie i komorne")
add_mention("Młynarczyk", "Maciej", "Kraśnik", "Pozwany", 419, "Pozwany", "Uwolniony od domostwa przez Macieja Pełkę")
add_mention("Solecki", "Szymon", "Kraśnik", "Powód (w imieniu ojca)", 419, "Powód", "Skarga przeciw Stanisławowi Reszce o pobicie i utratę 50 złp")
add_mention("Reszka", "Stanisław", "Kraśnik", "Tkacz / Pozwany", 419, "Pozwany", "Oskarżony o pobicie w gospodzie i zaginięcie 50 złp")
add_mention("Kielianek", "Jan", "Kraśnik", "Powód", 419, "Powód", "Sprawa przeciw Grzegorzowi Siadzikowi")
add_mention("Siadzik", "Grzegorz", "Kraśnik", "Pozwany", 419, "Pozwany", "Dylacja na okazanie dekretu w sprawie Kielianka")
add_mention("Zaydowa", "[Wdowa]", "Kraśnik", "Wdowa / Powódka", 419, "Powódka", "Sprawa przeciw Tomaszowi Złobikowi o dawny dług 28 złp", wariant="Sadowa [?]")
add_mention("Złobek", "Tomasz", "Kraśnik", "Pozwany", 419, "Pozwany", "Nakaz przysięgi w sprawie długu 28 złp wdowy Zaydowej", wariant="Złebik [?]")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 419, "Powód", "Odesłanie sprawy o 12 złp z Pazikiewicem do poniedziałku")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Pozwany", 419, "Pozwany", "Sprawa z Żydem Mendlem o 12 złp")
add_mention("Peonik", "Maciej", "Kraśnik (Podlesie)", "Brat rodzony", 419, "Strona (Brat)", "Podział dóbr po rodzicach na Podlesiu")

# Skan 420
add_mention("Biernatek", "Maciej", "Kraśnik", "Brat / Strona", 420, "Strona (Spadkobierca)", "Dekret działowy z siostrą Jadwigą (przyznanie ćwierci roli, spłata 30 złp)")
add_mention("Dańkowa", "Jadwiga", "Kraśnik", "Siostra Macieja Biernatka / Małżonka St. Dańka", 420, "Strona (Siostra)", "Spłata 30 złp w dwóch ratach po 15 złp oraz krowa albo 18 złp", wariant="Biernatkowa, Danikowa [?]")
add_mention("Danek", "Stanisław", "Kraśnik", "Mąż Jadwigi Biernatkówny", 420, "Wzmiankowany (małżonek)", "Mąż Jadwigi Biernatkowej", wariant="Danik [?]")
add_mention("Biernatek", "Adam", "Kraśnik", "Zmarły ojciec", 420, "Wzmiankowany (zmarły)", "Ojciec Macieja i Jadwigi Biernatków")

# Skan 421
add_mention("Biernatek", "Maciej", "Kraśnik", "Strona", 421, "Strona (dok.)", "Nakaz oddania siostrze dodatkowych 4 złp")
add_mention("Dańkowa", "Jadwiga", "Kraśnik", "Strona", 421, "Strona (dok.)", "Odbiór 4 złp od brata Macieja Biernatka")
add_mention("Tuszyński", "Wojciech", "Kraśnik", "Powód", 421, "Powód", "Sprawa przeciw Marcinowi Stadnickiemu o zapis testamentowy matki")
add_mention("Stadnicki", "Marcin", "Kraśnik", "Pozwany", 421, "Pozwany", "Nakaz oddania legatu testamentowego do bractwa")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Powód", 421, "Powód", "Sprawa przeciw Jakubowi Wardędze o zabranie koni")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 421, "Pozwany", "Dylacja do środy z Zygmuntem Gromadzkim")
add_mention("Gromadzki", "Zygmunt", "Kraśnik", "Wzmiankowany", 421, "Wzmiankowany", "Ma się stawić przed wójtem w sprawie Kawrocki vs Wardęga", wariant="Gromadzki [?]")
add_mention("Rogalowski", "Jan", "Kraśnik", "Ksiądz / Powód", 421, "Powód", "Dylacja w sprawie z Grzegorzem Sielskim")
add_mention("Sielski", "Grzegorz", "Kraśnik", "Uczciwy / Pozwany", 421, "Pozwany", "Spór z ks. Janem Rogalowskim")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Instygator / Poszkodowany", 421, "Poszkodowany (wizja)", "Wizja szkody w ogrodzie od wody puszczonej przez Jana Smoczka")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 421, "Ławnik delegowany", "Wizja szkody na gruncie Tomasza Jajczyka")
add_mention("Smoczek", "Jan", "Kraśnik", "Sprawca szkody", 421, "Sprawca", "Puszczenie wody gościńcowej na grunt Jajczyka")

# Skan 422
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Uczciwy / Protestujący", 422, "Protestujący", "Protestacja przeciw Janowi Smoczkowi o zalanie ogrodu (20 III 1683)")
add_mention("Smoczek", "Jan", "Kraśnik", "Pozwany", 422, "Pozwany", "Zalanie ogrodu Tomasza Jajczyka wodą gościńcową")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 422, "Ławnik delegowany", "Potwierdzenie wizji u Jajczyka")
add_mention("Kolarz", "Jan", "Kraśnik", "Pracowity / Powód", 422, "Powód", "Sprawa przeciw Pawłowi Chudzikowi o 20 złp", wariant="Kolas [?]")
add_mention("Chudzik", "Paweł", "Kraśnik", "Pozwany", 422, "Pozwany", "Nakaz zapłaty 20 złp Janowi Kolarzowi", wariant="Chudy [?]")
add_mention("Rogalowski", "Jan", "Kraśnik", "Ksiądz / Powód", 422, "Powód", "Limitacja w sprawie z Grzegorzem Sielskim i Dorotą")
add_mention("Sielski", "Grzegorz", "Kraśnik", "Pozwany", 422, "Pozwany", "Spór z ks. Janem Rogalowskim")
add_mention("Majowska", "Elżbieta", "Kraśnik", "Córka niegd. Tomasza Szafranka / Powódka", 422, "Powódka", "Skarga przeciw Maciejowi Szafrankowi alias Mroczkowi o sprzedaż bydła i roli", wariant="Szafrankowa, Majowska [?]")
add_mention("Majowski", "Wojciech", "Kraśnik", "Mąż Elżbiety Szafrankowej", 422, "Wzmiankowany (małżonek)", "Mąż powódki Elżbiety Szafrankowej", wariant="Majowski [?]")
add_mention("Szafranek", "Maciej", "Kraśnik", "Pozwany", 422, "Pozwany", "Oskarżony o bezprawną sprzedaż bydła i kwatery roli", wariant="Mroczek [?]")
add_mention("Szafranek", "Tomasz", "Kraśnik", "Zmarły ojciec Elżbiety", 422, "Wzmiankowany (zmarły)", "Po nim kwatera roli")
add_mention("Dębik", "Stanisław", "Kraśnik", "Pełnomocnik", 422, "Pełnomocnik", "Wyznaczony na pełnomocnika Elżbiety Szafrankowej")

# Skan 423
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 423, "Pozwany (Contumax)", "Kontumacja z instancji Stanisława Kawrockiego (24 III 1683)")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Pan / Instygator", 423, "Instygator", "Kontumacja Jakuba Wardęgi")
add_mention("Tuszyński", "Wojciech", "Kraśnik", "Powód", 423, "Powód", "Wyrok oddalający roszczenie o 150 złp i 100 złp z nieważnego testamentu")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Pozwany", 423, "Pozwany (Utrzymany przy kupnie)", "Utrzymanie ważności kupna w sporze z Wojciechem Tuszyńskim")
add_mention("Bakalarz", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 423, "Powód", "Nagłówek sprawy przeciw Mikołajowi Mularzowi", wariant="Bakalarz [?]")

# Skan 424
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Powód", 424, "Powód", "Nakaz oddania 8 złp przez Kazimierza Pąskowskiego", wariant="Przybył [?]")
add_mention("Pąskowski", "Kazimierz", "Kraśnik", "Pozwany (Skazany)", 424, "Pozwany (Skazany)", "Nakaz zapłaty 8 złp Krzysztofowi Przyłubie", wariant="Baszkowski [?]")
add_mention("Dębik", "Stanisław", "Kraśnik", "Powód / Pełnomocnik", 424, "Powód", "Sprawa z żoną Jadwigą przeciw Maciejowi Mroczkowi Szafrankowi o dwa zagony")
add_mention("Dębikowa", "Jadwiga", "Kraśnik", "Powódka (małżonka)", 424, "Powódka", "Sprawa przeciw Maciejowi Szafrankowi")
add_mention("Szafranek", "Maciej", "Kraśnik", "Pozwany", 424, "Pozwany", "Spór ze Stanisławem i Jadwigą Dębikami o dwa zagony", wariant="Mroczek")
add_mention("Kielianek", "Wawrzyniec", "Kraśnik", "Powód", 424, "Powód", "Sprawa przeciw Grzegorzowi Siadzikowi o szacunek ćwierci roli")
add_mention("Siadzik", "Grzegorz", "Kraśnik", "Pozwany", 424, "Pozwany", "Sprawa o szacunek ćwierci roli z Wawrzyńcem Kieliankiem")
add_mention("Peonik", "Andrzej", "Kraśnik", "Zmarły ojciec", 424, "Wzmiankowany (zmarły)", "Po nim podział ćwierci roli i dobytku między dzieci z dwóch małżeństw")
add_mention("Peonik", "Maciej", "Kraśnik (Podlesie)", "Najstarszy syn (z 1. żony Anny)", 424, "Strona (Syn)", "Dekret działowy rodziny Peoników")
add_mention("Peonik", "Stanisław", "Kraśnik", "Syn (z 2. małżeństwa)", 424, "Strona (Syn)", "Dekret działowy rodziny Peoników")
add_mention("Peonik", "Wojciech", "Kraśnik", "Syn (z 2. małżeństwa)", 424, "Strona (Syn)", "Dekret działowy rodziny Peoników")
add_mention("Peonikówna", "Anna", "Kraśnik", "Córka (z 2. małżeństwa)", 424, "Strona (Córka)", "Dekret działowy rodziny Peoników")

# Skan 425
add_mention("Peonik", "Maciej", "Kraśnik (Podlesie)", "Najstarszy syn", 425, "Strona (dok.)", "Obowiązek spłaty braci po 40 złp i wydania krowy siostrze Annie")
add_mention("Peonik", "Stanisław", "Kraśnik", "Syn", 425, "Strona (dok.)", "Otrzymuje 40 złp spłaty od brata Macieja")
add_mention("Peonik", "Wojciech", "Kraśnik", "Syn", 425, "Strona (dok.)", "Otrzymuje 40 złp spłaty od brata Macieja")
add_mention("Peonikówna", "Anna", "Kraśnik", "Córka", 425, "Strona (dok.)", "Otrzymuje krowę i wyprawę od brata Macieja")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Córka niegd. Grzegorza Kowalika / Powódka", 425, "Powódka", "Sprawa przeciw Jędrzejowi Kowalikowi o kwaterę roli")
add_mention("Kowalik", "Grzegorz", "Kraśnik", "Zmarły ojciec Maryny", 425, "Wzmiankowany (zmarły)", "Ojciec powódki Maryny Kowalikówny")
add_mention("Kowalik", "Andrzej", "Kraśnik", "Brat stryjeczny / Pozwany", 425, "Pozwany", "Spór z Maryną Kowalikówną o kwaterę roli")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Pan / Powód", 425, "Powód", "Skazanie Jakuba Wardęgi na więzienie; protestacja o 12 złp")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany (Skazany na więzienie)", 425, "Pozwany / Skazany", "Skazany na więzienie w sprawie klaczy; zeznania o 12 złp")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 425, "Świadek (1)", "Zeznanie o 12 złp w sprawie Kawrocki vs Wardęga")
add_mention("Wardęga", "Wawrzyniec", "Kraśnik", "Pan / Świadek", 425, "Świadek (2)", "Potwierdzenie zeznania Stanisława Cieszkowica")
add_mention("Chrzanowski", "Wojciech", "Podlesie [Siedliska?]", "Pracowity / Aresztujący", 425, "Aresztujący", "Areszt na domu po zmarłym Szpadyce")
add_mention("Szpadyka", "[Nieznany]", "Kraśnik", "Zmarły właściciel domu", 425, "Wzmiankowany (zmarły)", "Dom jego sukcesorów objęty aresztem", wariant="Szpadyka [?]")
add_mention("Kanaszkowic", "Wojciech", "Kraśnik", "Ławnik Kraśnicki", 425, "Ławnik delegowany", "Egzekucja 8 złp z instancji Wawrzyńca Chrzanowskiego [?]")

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

with open("gen_data_j21_part17.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part17.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
