# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part20.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part21.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1684,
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

# Skan 501
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Powód", 501, "Powód", "Protestacja i kontrowersja przeciw Pilaszkowicowi o 1012 złp [1812 złp?] i spustoszenie domu (7 VIII 1684)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Pozwany", 501, "Pozwany", "Wzajemna protestacja i termin zawity na dowód rachunku", wariant="Pilaszkowic, Pilaszkowicz")

# Skan 502
add_mention("Wymiarkowa", "Markowa", "Kraśnik", "Powódka", 502, "Powódka", "Dylacja w sprawie z żoną młynarza")
add_mention("Martemberg", "Aleksander", "Kraśnik", "Powód", 502, "Powód", "Spór z Maciejem Wolakiem o ogrodzenie i zniewagi")
add_mention("Wolak", "Maciej", "Kraśnik", "Pozwany", 502, "Pozwany", "Spór z Aleksandrem Martembergiem")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód / Rękojemca", 502, "Powód / Rękojemca", "Deliberacja z Pilaszkowicem; pozwany jako rękojemca Grudniewicza (9 VIII 1684)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Pozwany / Powód", 502, "Pozwany / Powód", "Pozew przeciw rękojemcom Jana Grudniewicza o sfałszowanie cyrografu", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Konkowski", "Paweł", "Kraśnik", "Podwójci / Rękojemca", 502, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza")
add_mention("Boszkowic", "Wojciech", "Kraśnik", "Młynarz miejski / Rękojemca", 502, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza", wariant="Roszkowic [?]")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Młynarczyk / Rękojemca", 502, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza")
add_mention("Młynarczyk", "Jakub", "Kraśnik (Przedmieście)", "Rękojemca", 502, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza", wariant="Potynowczyk [?]")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Rękojemca", 502, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza")
add_mention("Grudniewic", "Jan", "Kraśnik", "Więzień / Dłużnik główny", 502, "Wzmiankowany", "Sprawa o sfałszowanie cyrografu", wariant="Grudniewicz")

# Skan 503
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 503, "Powód", "Wyrok zasądzający spłatę od rękojemców Grudniewicza (9 VIII 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rękojemca", 503, "Pozwany (Skazany)", "Nakaz zapłaty Pilaszkowicowi z prawem regresu do Grudniewiczów")
add_mention("Boszkowic", "Wojciech", "Kraśnik", "Młynarz miejski / Rękojemca", 503, "Pozwany (Skazany)", "Nakaz zapłaty Pilaszkowicowi", wariant="Roszkowic [?]")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Rękojemca", 503, "Pozwany (Skazany)", "Nakaz zapłaty Pilaszkowicowi")
add_mention("Młynarczyk", "Jakub", "Kraśnik (Przedmieście)", "Rękojemca (Contumax)", 503, "Contumax", "Podany w kontumację i banicję więzienną")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Rękojemca (Contumax)", 503, "Contumax", "Podany w kontumację i banicję więzienną")
add_mention("Grudniewic", "Jan", "Kraśnik", "Więzień / Dłużnik główny", 503, "Wzmiankowany", "Regres rękojemców do jego dóbr", wariant="Grudniewicz")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Ojciec Jana Grudniewicza", 503, "Wzmiankowany", "Regres rękojemców do jego dóbr")

# Skan 504
add_mention("Martemberg", "Aleksander", "Kraśnik", "Powód", 504, "Powód", "Spór z Maciejem Wolakiem o szkodę w ogrodzie i płot (11 VIII 1684)")
add_mention("Wolak", "Maciej", "Kraśnik", "Pozwany", 504, "Pozwany", "Nakaz wynagrodzenia szkody w ogrodzie")
add_mention("Kopel", "Fersik", "Kraśnik", "Niewierny / Żyd / Powód", 504, "Powód", "Skarga na Marcina Sitarskiego o 5 łokci, 15 złp i pół łyżki srebrnej", wariant="Ferszko Kopel [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 504, "Pozwany", "Spór z Fersikiem Koplem Żydem")

# Skan 505
add_mention("Martemberg", "Aleksander", "Kraśnik", "Powód", 505, "Powód", "Koniec dekretu z Maciejem Wolakiem")
add_mention("Wolak", "Maciej", "Kraśnik", "Pozwany", 505, "Pozwany", "Nakaz zagrodzenia płotu")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Strona", 505, "Strona", "Odroczenie deliberacji z Pilaszkowicem")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Strona", 505, "Strona", "Odroczenie deliberacji z Nawrockim", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Przysięgający", 505, "Pozwany (Uwolniony)", "Przysięga na krucyfiksie przeciw Ablikowi Żydowi o 40 złp Piotra Poniatowskiego")
add_mention("Abel", "Andrzej", "Kraśnik", "Niewierny / Żyd / Powód", 505, "Powód", "Obecny przy przysiędze Marcina Sitarskiego", wariant="Ablik, Eblik [?]")
add_mention("Poniatowski", "Piotr", "Urzędów / Kraśnik", "Wójt urzędowski", 505, "Wzmiankowany", "Odbiorca 40 złp za woły")

# Skan 506
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny przysięgły", 506, "Woźny (Relator)", "Relacja z położenia pozwu na domu Grudniewiczów")
add_mention("Grudniewic", "Jan", "Kraśnik", "Pozwany", 506, "Pozwany", "Pozew rękojemców", wariant="Grudniewicz")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Pozwany", 506, "Pozwany", "Pozew rękojemców")
add_mention("Rączkowic", "Mikołaj", "Kraśnik", "Uczciwy / Poszkodowany", 506, "Obdukowany", "Obdukcja ciężkich ran zadanych przez Marcina Sitarskiego", wariant="Ręczkowic [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Oskarżony o pobicie", 506, "Oskarżony", "Oskarżony o pobicie Mikołaja Rączkowica i zabranie 2 złp, butów i pasa")

# Skan 507
add_mention("Majowski", "Jan", "Kraśnik", "Cieśla / Pozwany", 507, "Pozwany", "Areszt z instancji Moszkowicza Lejby; protestacja Felixa Judy o podlanie syna smołą (18 VIII 1684)", wariant="Majowik [?]")
add_mention("Moszkowicz", "Lejba", "Kraśnik", "Niewierny / Żyd / Instygator", 507, "Instygator aresztu", "Areszt na cieślę Jana Majowskiego o niewykonaną robotę")
add_mention("Cucha", "Grzegorz", "Kraśnik", "Sługa", 507, "Sługa (Rękojemca?)", "Opowiedzenie aresztu na Majowskim", wariant="Guch [?]")
add_mention("Juda", "Felix", "Kraśnik", "Żyd / Protestujący", 507, "Protestujący", "Protestacja przeciw Janowi Majowskiemu o podlanie syna smołą")
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny", 507, "Woźny (Relator)", "Relacja z 2. pozwu Grudniewiczów")
add_mention("Grudniewic", "Jan", "Kraśnik", "Contumax", 507, "Contumax", "Niestawiennictwo w sprawie rękojemców", wariant="Grudniewicz")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Contumax", 507, "Contumax", "Niestawiennictwo w sprawie rękojemców")
add_mention("Rożeński", "Stanisław", "Kraśnik", "Uczciwy / Sprzedający", 507, "Kwitujący", "Kwitacja z żoną Elżbietą dla brata stryjecznego Stanisława (21 VIII 1684)")
add_mention("Rożeńska", "Elżbieta", "Kraśnik", "Małżonka Stanisława", 507, "Kwitująca", "Współkwitująca za sad i ogród")
add_mention("Rożeńska", "Agnieszka", "Kraśnik", "Małżonka brata stryjecznego", 507, "Kwitowana", "Odbiorczyni kwitacji za sad i ogród")

# Skan 508
add_mention("Rożeński", "Stanisław", "Kraśnik", "Uczciwy / Kwitujący", 508, "Kwitujący", "Kwitacja z 60 złp za sad i ogród")
add_mention("Rożeńska", "Elżbieta", "Kraśnik", "Kwitująca", 508, "Kwitująca", "Kwitacja z 60 złp")
add_mention("Rożeńska", "Agnieszka", "Kraśnik", "Kwitowana", 508, "Kwitowana", "Kwitacja z 60 złp")
add_mention("Lebeniowic", "Abraham", "Kraśnik", "Niewierny / Żyd / Powód", 508, "Powód", "Sprawa przeciw Stanisławowi Mazurowi z Budzynia o konia", wariant="Lebeniewic [?]")
add_mention("Mazur", "Stanisław", "Budzyń", "Pozwany", 508, "Pozwany", "Spór z Abrahamem Lebeniowicem Żydem")
add_mention("Smoczek", "Jan", "Kraśnik", "Przedmieszczanin / Powód", 508, "Powód", "Skarga na Szymona Chmielarczyka o zabranie żyta do kopy")
add_mention("Chmielarczyk", "Szymon", "Kraśnik", "Pozwany (Skazany)", 508, "Pozwany (Skazany)", "Skazany na zwrot żyta, 50 kary i kunę z zawieszeniem snopków")

# Skan 509
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Rajca", 509, "Strona ugody", "Komplanacja z Maciejem Pilaszkowicem (30 złp + 5 złp, umorzenie zarzutu 1200 złp pod vadium 50 grzywien, 21 VIII 1684)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 509, "Strona ugody", "Komplanacja ze Stanisławem Nawrockim", wariant="Pilaszkowic, Pilaszkowicz")

# Skan 510
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny", 510, "Woźny (Relator)", "Relacje z 3. i 4. pozwu na domu Grudniewiczów (23 i 28 VIII 1684)")
add_mention("Grudniewic", "Jan", "Kraśnik", "Contumax", 510, "Contumax", "Kontumacje z 23 i 25 VIII 1684 r.", wariant="Grudniewicz")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Contumax", 510, "Contumax", "Kontumacje z 23 i 25 VIII 1684 r.")
add_mention("Kilian", "Wojciech", "Kraśnik", "Uczciwy / Poszkodowany", 510, "Obdukowany", "Obdukcja guzów na plecach przeciw Feliksowi Wawrzyńczukowi (28 VIII 1684)", wariant="Kielion [?]")
add_mention("Wawrzyńczuk", "Feliks", "Kraśnik", "Oskarżony o pobicie", 510, "Oskarżony", "Oskarżony o pobicie kijem Wojciecha Kiliana", wariant="Wawrzyńczyk [?]")

# Skan 511
add_mention("Bartoszkowa", "Dorota", "Kraśnik", "Obdukowana / Oskarżana", 511, "Obdukowana", "Obdukcja ran w bójce ze Świetkową i Kasprową (28 VIII 1684)")
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Obdukowany", 511, "Obdukowany", "Obdukcja ran między łopatkami w bójce z Kasprową", wariant="Adam [?]")

# Skan 512
add_mention("Młynarzonka", "Zofia", "Kraśnik", "Świadek", 512, "Świadek (1)", "Zeznanie dla wdowy Świetkowej o bójce Bartoszkowej z Kasprowną (30 VIII 1684)")
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Wzmiankowany", 512, "Rozwadzający", "Rozwadzał żonę w bójce na spuście", wariant="Adam [?]")
add_mention("Babiarczyk", "Stanisław", "Kraśnik", "Oskarżony o pobicie", 512, "Oskarżony", "Bicie Kasprowny na grobli; protestacja wdowy Świetkowej")
add_mention("Kosiński", "Szymon", "Kraśnik", "Strona", 512, "Instygator świadka", "Zeznanie Jana Tokarza o żołnierzach i Bielusie", wariant="Koseński [?]")
add_mention("Tokarz", "Jan", "Kraśnik", "Świadek", 512, "Świadek", "Zeznanie o czeladzi żołnierskiej z Bielusem")
add_mention("Starybrat", "Tomasz", "Kraśnik", "Wzmiankowany", 512, "Wzmiankowany", "Obecny przy zabraniu snopów przez żołnierzy")

# Skan 513
add_mention("Tokarz", "Jan", "Kraśnik", "Świadek", 513, "Świadek", "Dokończenie zeznania o zabraniu snopków żyta przez żołnierzy")
add_mention("Starybrat", "Tomasz", "Kraśnik", "Wzmiankowany", 513, "Poszkodowany", "Pytanie żołnierzy o zabrane żyto")
add_mention("Martemberg", "Aleksander", "Kraśnik", "Oświadczający", 513, "Oświadczający", "Oświadczenie w sprawie kupionej chałupy")
add_mention("Łysko", "Wojciech", "Kraśnik", "Świadek", 513, "Świadek (1)", "Zeznanie dla Bartoszka o bójce Bartoszkowej ze Świetkową (1 IX 1684)")
add_mention("Babiarczyk", "Stanisław", "Kraśnik", "Uczestnik bójki", 513, "Uczestnik bójki", "Bójka na grobli w obronie matki")

# Skan 514
add_mention("Sitarski", "Marcin", "Kraśnik", "Przysięgający", 514, "Przysięgający", "Wszyta cedula z brudnopisem roty przysięgi o woły P. Poniatowskiego")
add_mention("Poniatowski", "Piotr", "Urzędów / Kraśnik", "Wierzyciel", 514, "Wzmiankowany", "Wzmiankowany na wszytej ceduli k. 259")

# Skan 515
add_mention("Łysko", "Wojciech", "Kraśnik", "Świadek", 515, "Świadek (1)", "Dokończenie zeznania o bójce Bartoszka z Babiarczykiem")
add_mention("Babiarczyk", "Stanisław", "Kraśnik", "Uczestnik bójki", 515, "Uczestnik bójki", "Zacięcie palcatem podczas bójki")
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny", 515, "Woźny (Relator)", "Relacja z 4. pozwu na domu Grudniewiczów (4 IX 1684)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany (Contumax)", 515, "Contumax", "Kondemnata o 20 złp z instancji Fersika Kopla (6 IX 1684)")
add_mention("Kopel", "Fersik", "Kraśnik", "Żyd / Powód", 515, "Powód", "Uzyskanie kondemnaty na Marcina Sitarskiego o 20 złp", wariant="Ferszko Kopel [?]")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany (Contumax)", 515, "Contumax", "Kondemnata o 23 złp z instancji Macieja Pilaszkowica (6 IX 1684)", wariant="Dzierżanowski [?]")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca / Powód", 515, "Powód", "Uzyskanie kondemnaty na Wojciecha Dziewanowskiego o 23 złp", wariant="Pilaszkowic, Pilaszkowicz")

# Skan 516
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Oświadczający", 516, "Strona", "Oświadczenie o niestawiennictwie aktorki", wariant="Adam [?]")
add_mention("Kłopotek", "Jan", "Kraśnik", "Poszkodowany / Powód", 516, "Obdukowany / Powód", "Obdukcja ciężkich ran zadanych przez Macieja Peonika (11 IX 1684)")
add_mention("Peonik", "Maciej", "Kraśnik", "Oskarżony o pobicie", 516, "Pozwany", "Oskarżony o pobicie kijem Jana Kłopotka na drodze", wariant="Pionek [?], Pionik [?]")
add_mention("Dudkowa", "Wawrzyńcowa", "Kraśnik", "Świadek", 516, "Świadek (1)", "Zeznanie o ratowaniu Jana Kłopotka z rąk Peonika (11 IX 1684)")

# Skan 517
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny / Świadek", 517, "Świadek (2)", "Relacja o pobiciu Kłopotka przez Peonika")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Wzmiankowany", 517, "Wzmiankowany", "Wzmianka o służebnicy Tomasza Jardzika [Jajczyka?]", wariant="Jardzik [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Powód", 517, "Powód", "Wygrana z Izaakiem Beruchem Żydem o 6 złp")
add_mention("Beruch", "Izaak", "Kraśnik", "Niewierny / Żyd / Pozwany", 517, "Pozwany (Skazany)", "Nakaz zapłaty 6 złp Janowi Grymuzie przed zachodem słońca")
add_mention("Kłopotkowa", "Pawłowa", "Kraśnik", "Świadek", 517, "Świadek (3)", "Zeznanie o pobiciu Jana Kłopotka przy pędzeniu krów (13 IX 1684)")
add_mention("Kopel", "Fersik", "Kraśnik", "Żyd / Mieszczanin / Powód", 517, "Powód", "Wyrok kontumacyjny przeciw Marcinowi Sitarskiemu o 15 złp, sukno i pół łyżki srebrnej", wariant="Ferszko Kopel [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 517, "Pozwany", "Sprawa kontumacyjna z Fersikiem Koplem")

# Skan 518
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Banitus", 518, "Pozwany (Skazany)", "Wyrok kontumacyjny na rzecz Fersika Kopla + 20 grzywien miastu i 6 szpitalowi oraz banicja")
add_mention("Kopel", "Fersik", "Kraśnik", "Żyd / Powód", 518, "Powód", "Wygrana kontumacyjna z Marcinem Sitarskim", wariant="Ferszko Kopel [?]")
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Uczestnik bójki", 518, "Uczestnik bójki", "Bicie kijem na grobli młyna", wariant="Adam [?]")
add_mention("Babiarczyk", "Stanisław", "Kraśnik", "Uczestnik bójki", 518, "Uczestnik bójki", "Bójka kijem i pięścią na grobli młyna")

# Skan 519
add_mention("Szadzikówna", "Katarzyna", "Kraśnik", "Świadek", 519, "Świadek (3)", "Potwierdzenie zeznań młynarki grzebiennej dla wdowy Świetkowej", wariant="Sadzikówna [?]")
add_mention("Rzepka", "Wojciech", "Kraśnik", "Świadek", 519, "Świadek (1)", "Zeznanie pod przysięgą w śledztwie o podpalenie młyna grzebiennego")
add_mention("Konopacik", "Adam", "Kraśnik", "Świadek", 519, "Świadek (2)", "Świadek w śledztwie o podpalenie młyna grzebiennego", wariant="Jadom Konopacik")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 519, "Powód", "Wyrok o 29 złp przeciw Dziewanowskiemu i dylacja z Dudkiem (15 IX 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany", 519, "Pozwany (Skazany)", "Nakaz zapłaty 29 złp z gruntów Nawrockiego", wariant="Dzierżanowski [?]")
add_mention("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Pozwany", 519, "Pozwany", "Spór z Pilaszkowicem o 20 złp z gruntów Nawrockiego")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Wzmiankowany", 519, "Wzmiankowany", "Grunty Nawrockiego trzymane przez Dziewanowskiego i Dudka")

# Skan 520
add_mention("Kłopotek", "Jan", "Kraśnik", "Powód", 520, "Powód", "Odroczenie sprawy o pobicie na świadków")
add_mention("Peonik", "Maciej", "Kraśnik", "Pozwany", 520, "Pozwany", "Odroczenie sprawy z Kłopotkiem na świadków", wariant="Pionek [?], Pionik [?]")
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Powód (Skazany)", 520, "Strona", "Dekret kończący bójkę sąsiedzką ze Świetkową", wariant="Adam [?]")
add_mention("Mauckrowicz", "Mikołaj", "Kraśnik", "Pozwany", 520, "Pozwany", "Spór z wdową Buszkowską [Buczkowską?] o zniewagę przed kościołem klasztornym (18 IX 1684)", wariant="Muckrowic [?], Manckrowicz [?]")

# Skan 521
add_mention("Pochwata", "Stanisław", "Kraśnik", "Oskarżony", 521, "Oskarżony", "Protestacja Żydów o nocny gwałt w bóżnicy (pobicie wielkiej świecy i lichtarzy)", wariant="Pochwatka [?], Pochwała [?]")
add_mention("Kafarski", "Stanisław", "Kraśnik", "Świadek", 521, "Świadek (1)", "Zeznanie dla Buszkowskiej [Baszkowskiej] o spisywaniu szkód żołnierskich i wyzwiskach (20 IX 1684)")
add_mention("Jezierski", "Marcin", "Kraśnik", "Świadek", 521, "Świadek (2)", "Zeznanie dla Buszkowskiej [Baszkowskiej]", wariant="Jeziorski [?], Joziorski [?]")

# Skan 522
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik", 522, "Egzekwowany", "Intromisja rękojemców w jego dom i pola", wariant="Grudniewicz")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Dłużnik", 522, "Egzekwowany", "Intromisja rękojemców w jego dom i pola", wariant="Bartosz")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 522, "Powód", "Wyrok o 5 złp przeciw Wawrzyńcowi Dudkowicowi (22 IX 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Pozwany", 522, "Pozwany (Skazany)", "Nakaz zapłaty 5 złp Pilaszkowicowi z gruntów Nawrockiego", wariant="Dudkowic")
add_mention("Peonik", "Maciej", "Kraśnik", "Powód", 522, "Powód", "Wyrok o 4 złp przeciw Stanisławowi Rożeńskiemu za sad", wariant="Pionek [?], Pionik [?]")
add_mention("Rożeński", "Stanisław", "Kraśnik", "Pozwany", 522, "Pozwany (Skazany)", "Nakaz zapłaty 4 złp Maciejowi Peonikowi za sad")

# Skan 523
add_mention("Dziewanowski", "Marcin", "Kraśnik", "Protestujący", 523, "Protestujący", "Wtóra protestacja przeciw Marcinowi Sitarskiemu (22 IX 1684)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany w proteście", 523, "Strona", "Protestacja Marcina Dziewanowskiego")
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny / Powód", 523, "Powód (Poszkodowany)", "Świadkowie o pobiciu i znieważeniu go przez Magierowskiego")
add_mention("Sołecki", "Stanisław", "Kraśnik", "Świadek", 523, "Świadek (1)", "Zeznanie o bójce Magierowskiego z woźnym w sieni Fendrowej", wariant="Sobiecki [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Świadek", 523, "Świadek (2)", "Zeznanie o bójce Magierowskiego z woźnym")
add_mention("Malisz", "Karol", "Kraśnik", "Świadek", 523, "Świadek (3)", "Zeznanie o zniewagach Magierowskiego przed domem wójtowym", wariant="Malik [?]")

# Skan 524
add_mention("Juda", "Felix", "Kraśnik", "Niewierny / Żyd / Świadek", 524, "Świadek", "Zeznanie dla Magierowskiego o bójce z woźnym")
add_mention("Dębnicki", "Jan", "Kraśnik", "Sługa miejski / Woźny / Powód", 524, "Powód", "Wygrana sprawa z Magierowskim (przeprosiny z 6 mężami i grzywny)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Powód", 524, "Powód", "Sprawa z Wojciechem Nogajem", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nogaj", "Wojciech", "Kraśnik", "Pozwany", 524, "Pozwany", "Dylacja w sprawie z Pilaszkowicem", wariant="Nogay")
add_mention("Batykowicz", "Sebastian", "Kraśnik", "Sławetny / Plenipotent", 524, "Plenipotent", "Plenipotent Macieja Pilaszkowica")

# Skan 525
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany (Contumax)", 525, "Contumax", "Kontumacja z instancji Marcina Sitarskiego (27 IX 1684)", wariant="Dzierżanowski [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 525, "Powód", "Kontumacja na Wojciechu Dziewanowskim")
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny", 525, "Woźny (Relator)", "Relacja o pozwie Dziewanowskiego")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Protestujący", 525, "Protestujący", "Protestacja przeciw Pilaszkowicowi o niedotrzymanie komplanacji i 30 złp")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 525, "Pozwany w proteście / Powód", "Protestacja Nawrockiego; sprawa z rękojemcami", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Burmistrz / Świadek", 525, "Świadek (1)", "Zeznanie dla Wojciecha Nogaja o arendzie ogrodu Nawrockiego", wariant="Grymuza")
add_mention("Nowak", "Tomasz", "Kraśnik", "Świadek", 525, "Świadek (2)", "Potwierdzenie zeznania dla Wojciecha Nogaja")
add_mention("Nogaj", "Wojciech", "Kraśnik", "Strona", 525, "Instygator świadków", "Świadkowie o arendzie ogrodu Nawrockiego", wariant="Nogay")

# Rekoncyliacja i Wariant 2 (0 duplikatów tożsamości)
seen = {}
reconciled = []
for p in gen_data:
    key = (p["nazwisko"].strip().lower(), p["imie"].strip().lower(), p["miejsce"].strip().lower())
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
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part21.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part21.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
