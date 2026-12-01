# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j22_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j22_part2.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1667,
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
            "rok": rok_str,
            "zapis_oryginalny": zapis_oryg,
            "rola": rola,
            "kwota_ctx": szczegoly
        })

# Skan 26
add_mention("Masiarczyk", "Sebastian", "Kraśnik", "Powód", 26, "Powód", "Wyrok w sprawie przeciw Zofii Kłopotowej (17 V 1667)", wariant="Maślarczyk [?]")
add_mention("Kłopotowa", "Zofia", "Kraśnik", "Pozwana", 26, "Pozwana", "Nakaz dojścia do zgody z S. Masiarczykiem (17 V 1667)")
add_mention("Pansa", "Maciej", "Kraśnik", "Sławetny / Ustępujący prokonsul", 26, "Urzędnik (Prokonsul)", "Rezygnacja z urzędu prokonsula i przekazanie skrzynki miejskiej (17 V 1667)", wariant="Pańsa [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Nowy prokonsul", 26, "Urzędnik (Prokonsul)", "Objęcie urzędu prokonsula kraśnickiego (17 V 1667)")

# Skan 27
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca / Ustępujący prokonsul", 27, "Urzędnik (Prokonsul)", "Przekazanie pieczęci i przywilejów miejskich (17 V 1667)", wariant="Pańsa [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul / Burmistrz", 27, "Urzędnik (Burmistrz)", "Objęcie burmistrzostwa wobec protestacji wójta", wariant="")
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Sławetny / Wójt i radca przysięgły", 27, "Protestujący (Wójt)", "Protestacja przeciw przedwczesnemu złożeniu urzędu przez M. Pansę (17 V 1667)", wariant="Janaszkowicz")

# Skan 28
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul kraśnicki", 28, "Manifestujący (Burmistrz)", "Kontrmanifestacja w obronie legalności elekcji prokonsulatu (17 V 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Uczciwy / Egzaktor miejski", 28, "Powód (Egzaktor)", "Sprawa egzakcyjna (7 VI 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor miejski", 28, "Powód (Egzaktor)", "Sprawa egzakcyjna (7 VI 1667)", wariant="Szytomil [?], Zytomił [?]")

# Skan 29
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor", 29, "Powód (Egzaktor)", "Uzyskanie dekretu przeciw dłużnikowi podatkowemu (7 VI 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor", 29, "Powód (Egzaktor)", "Uzyskanie dekretu przeciw dłużnikowi podatkowemu", wariant="Szytomil [?]")
add_mention("Sandomirski", "Paweł", "Kraśnik", "Uczciwy / Szewc (Sutor) / Manifestujący", 29, "Manifestujący", "Manifestacja gotowości przeciw Żydowi Iczkowi Łobodce (7 VI 1667)")
add_mention("Łobodka", "Izaak", "Kraśnik", "Niewierny / Żyd / Pozwany w manifeście", 29, "Pozwany", "Niestawiennictwo w sprawie z Pawłem Sandomirskim", wariant="Iczek Łobodka")

# Skan 30
add_mention("Grot", "Franciszek Antoni", "Kraśnik", "Szlachetny i Wielebny Ksiądz / Notariusz apostolski i pisarz miejski", 30, "Protestujący (Pisarz)", "Uroczysta protestacja przeciwko wszystkim Żydom kraśnickim (10 VI 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul", 30, "Urzędnik (Burmistrz)", "Przyjęcie protestacji ks. F. A. Grota (10 VI 1667)")

# Skan 31
add_mention("Grot", "Franciszek Antoni", "Kraśnik", "Notariusz apostolski i pisarz miejski", 31, "Protestujący (Pisarz)", "Zarzuty przeciwko Żydom kraśnickim o oszczerstwa i tumulty")

# Skan 32
add_mention("Grot", "Franciszek Antoni", "Kraśnik", "Notariusz apostolski i pisarz miejski", 32, "Protestujący (Pisarz)", "Wpisanie protestacji za zgodą całego magistratu")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator urzędu / Powód", 32, "Powód (Instygator)", "Pozew przeciw egzaktorowi Michałowi Dubikowi o zaniedbania (10/17 VI 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Pozwany", 32, "Pozwany", "Oskarżenie o zaniedbania w poborze składek")

# Skan 33
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 33, "Powód (Instygator)", "Proces przeciw Michałowi Dubikowi o 35 złp i 14 złp")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Skazany", 33, "Skazany", "Wyrok więzienia na ratuszu aż do rozliczenia składek")

# Skan 34
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Więzień / Pozwany", 34, "Skazany / Pozwany", "Odrzucenie apelacji w sprawie o 39 złp 9 gr i nowy pozew instygatora (15 VI 1667)")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 34, "Powód (Instygator)", "Nowy pozew przeciw Michałowi Dubikowi (15 VI 1667)")

# Skan 35
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor", 35, "Pozwany", "Warunkowe zwolnienie z więzienia za poręczeniem w sprawie 63 złp 6 gr (15 VI 1667)")
add_mention("Balusik", "Sebastian", "Kraśnik", "Mieszczanin / Poręczyciel", 35, "Poręczyciel", "Poręczenie za Michała Dubika (15 VI 1667)", wariant="Batusik")
add_mention("Wiaszek", "Szymon", "Kraśnik", "Mieszczanin / Poręczyciel", 35, "Poręczyciel", "Poręczenie za Michała Dubika (15 VI 1667)", wariant="Wiązkowic [?]")
add_mention("Nogaj", "Wojciech", "Kraśnik", "Mieszczanin / Poręczyciel", 35, "Poręczyciel", "Poręczenie za Michała Dubika (15 VI 1667)")

# Skan 36
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Burmistrz rezydujący / Protestujący", 36, "Protestujący (Burmistrz)", "Protestacja przeciw Michałowi Dubikowi o dobycie szabli i znieważenie urzędu (18 VI 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Mieszczanin / Oskarżony", 36, "Oskarżony", "Dobycie szabli i obelgi wobec burmistrza podczas osadzania w więzieniu")

# Skan 37
add_mention("Łobodka", "Izaak", "Kraśnik", "Żyd / Powód", 37, "Powód", "Pozwy przeciw P. Sandomirskiemu (11 złp) i M. Pionikowi (70 gr) (18 VI 1667)")
add_mention("Sandomirski", "Paweł", "Kraśnik", "Szewc / Pozwany", 37, "Pozwany", "Uznanie długu 11 złp za skóry i prośba o 4 raty")
add_mention("Pionik", "Matyjasz", "Kraśnik", "Pozwany", 37, "Pozwany", "Spór z I. Łobodką o 70 gr za skóry", wariant="Peonik [?]")
add_mention("Dużyło", "Jakub", "Kraśnik", "Opatrzny / Sługa urzędu (Famulus) / Świadek", 37, "Świadek (Sługa urzędu)", "Wskazany jako świadek w sprawie Łobodki z Pionikiem", wariant="Ruczyło [?]")

# Skan 38
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt przysięgły / Protestujący", 38, "Protestujący (Wójt)", "Protestacja przeciw Marcinowi Sitarskiemu i Grzegorzowi Onaszkowicowi (20 VI 1667)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny rajca / Pozwany w proteście", 38, "Pozwany w proteście", "Przedmiot protestacji wójta Ubalda Janaszkowica (20 VI 1667)")
add_mention("Onaszkowic", "Grzegorz", "Kraśnik", "Rajca rezydent / Pozwany w proteście", 38, "Pozwany w proteście", "Przedmiot protestacji wójta Ubalda Janaszkowica (20 VI 1667)")

# Skan 39
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt / Protestujący", 39, "Protestujący (Wójt)", "Żądanie kopii protestacji przeciw Sitarskiemu i Onaszkowicowi")
add_mention("Onaszkowic", "Grzegorz", "Kraśnik", "Rajca rezydent", 39, "Pozwany w proteście", "Dokończenie protestacji wójta")
add_mention("Sitarski", "Marcin", "Kraśnik", "Przeszły rajca / Poszkodowany", 39, "Obdukowany", "Obdukcja ciężkich ran głowy, oczu i ręki po pobiciu (20 VI 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Burmistrz rezydujący", 39, "Urzędnik (Burmistrz)", "Delegowanie rajców na obdukcję Marcina Sitarskiego")
add_mention("Pansa", "Maciej", "Kraśnik", "Sławetny / Rajca rezydent / Deputat", 39, "Deputat (Obdukcja)", "Oględziny ran Marcina Sitarskiego (20 VI 1667)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Sławetny / Rajca rezydent / Deputat", 39, "Deputat (Obdukcja)", "Oględziny ran Marcina Sitarskiego (20 VI 1667)")

# Skan 40
add_mention("Sitarski", "Marcin", "Kraśnik", "Poszkodowany", 40, "Obdukowany", "Zeznanie o pobiciu przez wójta U. Janaszkowica przed jego kamienicą (20 VI 1667)")
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt kraśnicki / Oskarżony o pobicie", 40, "Oskarżony", "Oskarżony o pobicie Marcina i Reginy Sitarskich przed kamienicą")
add_mention("Janaszkowicowa", "[Pani Wójtowa]", "Kraśnik", "Małżonka wójta Ubalda", 40, "Świadek / Interweniująca", "Odratowanie pobitego M. Sitarskiego przed kamienicą wójta")
add_mention("Sitarska", "Regina", "Kraśnik", "Uczciwa / Małżonka Marcina / Poszkodowana", 40, "Obdukowana", "Obdukcja ran ręki i palców zadanych kijem dębowym przez wójta (20 VI 1667)")
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca / Deputat", 40, "Deputat (Obdukcja)", "Oględziny ran Reginy Sitarskiej")
add_mention("Fox", "Grzegorz", "Kraśnik", "Rajca / Deputat", 40, "Deputat (Obdukcja)", "Oględziny ran Reginy Sitarskiej")

# Skan 41
add_mention("Sitarska", "Regina", "Kraśnik", "Poszkodowana", 41, "Obdukowana", "Dokończenie obdukcji ran po pobiciu przez wójta (20 VI 1667)")
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt / Oskarżony", 41, "Oskarżony", "Wskazany jako sprawca pobicia Reginy i Walentego Sitarskich")
add_mention("Sitarski", "Walenty", "Kraśnik", "Uczciwy / Poszkodowany", 41, "Obdukowany", "Obdukcja stłuczonej lewej ręki i pleców w komorze domu M. Sitarskiego (20 VI 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Burmistrz rezydujący", 41, "Urzędnik (Burmistrz)", "Delegowanie rajców na obdukcję Walentego Sitarskiego")
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca / Deputat", 41, "Deputat (Obdukcja)", "Oględziny ran Walentego Sitarskiego")
add_mention("Fox", "Grzegorz", "Kraśnik", "Rajca / Deputat", 41, "Deputat (Obdukcja)", "Oględziny ran Walentego Sitarskiego")

# Skan 42
add_mention("Sitarski", "Walenty", "Kraśnik", "Poszkodowany", 42, "Obdukowany", "Zeznanie o pobiciu przez wójta przed domkiem Paczanowskiego")
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt / Oskarżony i Protestujący", 42, "Oskarżony / Protestujący", "Sprawca pobicia Sitarskiego; protestacja przeciw W. Szafrankowiczowi i synom (25 VI 1667)")
add_mention("Janaszkowicowa", "[Pani Wójtowa]", "Kraśnik", "Małżonka wójta", 42, "Interweniująca", "Obrona pobitego Walentego Sitarskiego")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Sławetny / Rajca / Pozwany w proteście", 42, "Pozwany w proteście", "Przedmiot protestacji wójta Ubalda Janaszkowica (25 VI 1667)")

# Skan 43
add_mention("Janaszkowic", "Ubald", "Kraśnik", "Wójt / Protestujący", 43, "Protestujący (Wójt)", "Protestacja przed sądem złożonym przeciw Szafrankowiczom (25 VI 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul", 43, "Sędzia (Prokonsul)", "Zasiadanie w sądzie złożonym (25 VI 1667)")
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca", 43, "Sędzia (Rajca)", "Zasiadanie w sądzie złożonym (25 VI 1667)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Rajca", 43, "Sędzia (Rajca)", "Zasiadanie w sądzie złożonym (25 VI 1667)")
add_mention("Kurzewic", "Wojciech", "Kraśnik", "Ławnik", 43, "Sędzia (Ławnik)", "Zasiadanie w sądzie złożonym (25 VI 1667)")
add_mention("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik kraśnicki", 43, "Sędzia (Ławnik)", "Zasiadanie w sądzie złożonym (25 VI 1667)")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Pozwany w proteście", 43, "Pozwany w proteście", "Protestacja wójta przeciw niemu i synom")
add_mention("Szafrankowicz", "Stefan", "Kraśnik", "Szlachetny (Ingenuus) / Syn Wojciecha", 43, "Pozwany w proteście", "Poszukiwanie wójta na błoniu przez Stefana Szafrankowicza")
add_mention("Szafrankowicz", "Baltazar", "Kraśnik", "Szlachetny (Ingenuus) / Syn Wojciecha", 43, "Pozwany w proteście", "Współpozwany w protestacji wójta")
add_mention("Łaciński", "Wojciech", "Kraśnik", "Uczciwy / Młynarz (Molitor) / Świadek", 43, "Świadek", "Zeznanie pod przysięgą o spotkaniu Stefana Szafrankowicza przy młynie (25 VI 1667)")

# Skan 44
add_mention("Łaciński", "Wojciech", "Kraśnik", "Młynarz / Świadek", 44, "Świadek", "Zeznanie o biegu Stefana Szafrankowicza z szablą za wójtem")
add_mention("Szafrankowicz", "Stefan", "Kraśnik", "Oskarżony", 44, "Wzmiankowany", "Szukanie wójta z przypasaną szablą")
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca", 44, "Wzmiankowany", "Rozmowa z młynarzem Łacińskim o Szafrankowiczu")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 44, "Powód (Instygator)", "Protestacja przeciw M. Dubikowi i sprawa przeciw G. Strzyżewskiemu (11 VII 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Oskarżony", 44, "Pozwany w proteście", "Oskarżony o znieważenie osób w urzędzie radzieckim")
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Cechmistrz kowalski / Skazany", 44, "Skazany", "Skazany na więzienie za nieposłuszeństwo przy suplemencie podymnego (11 VII 1667)", wariant="Strzyżewski")

# Skan 45
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 45, "Powód (Instygator)", "Rozprawa przeciw Grzegorzowi Strzyżewskiemu (11 VII 1667)")
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Cechmistrz kowalski / Pozwany", 45, "Pozwany", "Zwolnienie z kary więzienia na prośbę braci cechowych pod rygorem 10 grzywien")

# Skan 46
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 46, "Powód (Instygator)", "Uzyskanie kontumacji na Michale Dubiku (11 VII 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Skazany (Contumax / Rebellis)", 46, "Contumax", "Uznany za buntownika przeciw prawu i magistratowi")
add_mention("Dużyło", "Jakub", "Kraśnik", "Sługa urzędu / Relator", 46, "Urzędnik (Woźny)", "Relacja z pozwania Michała Dubika", wariant="Ruczyło [?]")

# Skan 47
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca / Opiekun sierot", 47, "Wnioskodawca (Opiekun)", "Wniosek o wizję opustoszałego domu po zm. Paczkach (11 VII 1667)")
add_mention("Starzyński", "Marcin", "Kraśnik", "Sławetny / Dawny rajca / Taksator", 47, "Deputat (Wizja)", "Wyznaczony do wizji domu Paczków")
add_mention("Łuczek", "Marcin", "Kraśnik", "Ławnik / Taksator", 47, "Deputat (Wizja)", "Wyznaczony do wizji domu Paczków", wariant="Łuczyk [?]")
add_mention("Durzyr", "Marcin", "Kraśnik (Przedmieście)", "Taksator", 47, "Deputat (Wizja)", "Wyznaczony do wizji domu Paczków")
add_mention("Grot", "Franciszek Antoni", "Kraśnik", "Notariusz apostolski i pisarz miejski", 47, "Manifestujący", "Manifestacja przeciw Żydom kraśnickim o przetrzymywanie zastawów (12 VII 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul", 47, "Urzędnik (Prokonsul)", "Przyjęcie manifestacji ks. F. A. Grota")
add_mention("Fox", "Grzegorz", "Kraśnik", "Rajca rezydent", 47, "Urzędnik (Rajca)", "Przyjęcie manifestacji ks. F. A. Grota")
add_mention("Marek", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel zastawny", 47, "Pozwany w manifeście", "Zatrzymanie kilimu tureckiego w zastawie", wariant="Miarowicz [?], Mianowicz [?]")

# Skan 48
add_mention("Grot", "Franciszek Antoni", "Kraśnik", "Notariusz apostolski i pisarz miejski", 48, "Manifestujący", "Manifestacja o zastaw spódnicy i szuby na 8 i 70 złp (12 VII 1667)")
add_mention("Jakub", "[Żyd]", "Kraśnik", "Żyd / Wierzyciel zastawny", 48, "Pozwany w manifeście", "Przetrzymywanie zastawionych rzeczy ks. Grota")

# Skan 49
add_mention("Starzyński", "Marcin", "Kraśnik", "Dawny rajca / Taksator", 49, "Taksator (Wizja)", "Relacja z wizji zniszczonego przez żołnierzy i Szwedów domu Paczków (12 VII 1667)")
add_mention("Łuczek", "Marcin", "Kraśnik", "Ławnik / Taksator", 49, "Taksator (Wizja)", "Wycena pustki po zm. Paczkach na 12 złp", wariant="Łuczyk [?]")
add_mention("Durzyr", "Marcin", "Kraśnik", "Taksator", 49, "Taksator (Wizja)", "Wycena pustki po zm. Paczkach na 12 złp")
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca rezydent / Opiekun", 49, "Manifestujący (Opiekun)", "Manifestacja o sprzedaży pustek po Wawrzyńcu Paczku za 12 złp")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Burmistrz", 49, "Urzędnik (Burmistrz)", "Obecność przy relacji wizji domu Paczków")
add_mention("Solecki", "Jan", "Kraśnik", "Uczciwy / Mularz / Nabywca", 49, "Nabywca", "Kupno pustek po zm. Paczkach za 12 złp (12 VII 1667)")
add_mention("Paczek", "Wawrzyniec", "Kraśnik", "Zmarły", 49, "Zmarły", "Wzmiankowany jako zmarły właściciel spustoszałego domu")

# Skan 50
add_mention("Pansa", "Maciej", "Kraśnik", "Rajca / Opiekun sierot", 50, "Sprzedający (Opiekun)", "Sprzedaż pustki po zm. Paczkach mularzowi Janowi Soleckiemu za 12 złp")
add_mention("Paczek", "Wawrzyniec", "Kraśnik", "Zmarły", 50, "Zmarły", "Wzmiankowany jako zmarły ojciec sierot")
add_mention("Solecki", "Jan", "Kraśnik", "Uczciwy / Mularz / Dłużnik", 50, "Dłużnik (Nabywca)", "Zeznanie długu 12 złp dla opiekuna M. Pansy i sukcesorów Paczków (12 VII 1667)")
add_mention("Solecka", "Zofia", "Kraśnik", "Uczciwa / Małżonka Jana / Dłużniczka", 50, "Dłużniczka", "Wspólne zeznanie długu 12 złp z mężem Janem Soleckim")

# Reconcile duplicates and rebuild derived fields
seen = {}
reconciled = []
for p in gen_data:
    key = (p["nazwisko"].strip(), p["imie"].strip())
    if key in seen:
        existing = seen[key]
        for s in p["skany_list"]:
            if s not in existing["skany_list"]:
                existing["skany_list"].append(s)
        for w in p["wystapienia"]:
            if w not in existing["wystapienia"]:
                existing["wystapienia"].append(w)
        if p.get("wariant_nazwiska"):
            ev = [v.strip() for v in (existing.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in p["wariant_nazwiska"].split(",") if x.strip()]:
                if v not in ev:
                    ev.append(v)
            existing["wariant_nazwiska"] = ", ".join(ev)
        if p.get("funkcja"):
            for fn in [x.strip() for x in p["funkcja"].split(";") if x.strip()]:
                if fn not in existing["funkcja"]:
                    existing["funkcja"] = f"{existing['funkcja']}; {fn}" if existing["funkcja"] else fn
    else:
        seen[key] = p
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
    else:
        p["funkcja"] = p["funkcja"].replace("]; ", "], ")
    roles_summary = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j22_part2.json", "w", encoding="utf-8") as f:
    json.dump(reconciled, f, ensure_ascii=False, indent=2)

with open("krasnik_j22_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Zapisano gen_data_j22_part2.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
