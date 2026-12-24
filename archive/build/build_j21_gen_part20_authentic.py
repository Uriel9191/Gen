# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part19.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part20.json", "r", encoding="utf-8") as f:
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

# Skan 476
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik przysięgły / Deputat", 476, "Asekurujący / Deputat", "Asekuracja 7 złp dla Herszka Wigdora; wizja szkód wodnych (17 III 1684)")
add_mention("Wigdor", "Herszko", "Kraśnik", "Niewierny / Żyd kraśnicki", 476, "Wierzyciel", "Asekuracja na 7 złp do Kwietnej Niedzieli")
add_mention("Konkowski", "Paweł", "Kraśnik", "Podwójci / Deputat", 476, "Deputat (Wizja)", "Wizja szkód wodnych w polach Wardęgów i Jajczyka")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Przedmieszczanin / Instygator", 476, "Instygator wizji", "Szkody wodne w polach (17 III 1684)")
add_mention("Wardęga", "Wojciech", "Kraśnik", "Przedmieszczanin / Instygator", 476, "Instygator wizji", "Szkody wodne w polach (17 III 1684)")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Przedmieszczanin / Strona", 476, "Strona wizji", "Przekopanie zatamowania wody na drodze")

# Skan 477
add_mention("Stachowicz", "Błażej", "Kraśnik", "Uczciwy / Towarzysz szewski / Powód", 477, "Powód", "Spór z Wojciechem Nogajem o pobicie, zniewagi, myto zarobne i dług")
add_mention("Nogaj", "Wojciech", "Kraśnik", "Szewc / Mieszczanin / Pozwany", 477, "Pozwany (Skazany)", "Skazany na grzywnę, nawiązkę i rozliczenie myta", wariant="Nogay")
add_mention("Pochwata", "Stanisław", "Kraśnik", "Uczciwy / Przedmieszczanin / Powód", 477, "Powód", "Pozew przeciw Jakubowi Lisowi o 15 złp za źrebca", wariant="Pochwała [?]")
add_mention("Lis", "Jakub", "Kraśnik (Przedmieście)", "Uczciwy / Przedmieszczanin / Pozwany", 477, "Pozwany", "Spór ze Stanisławem Pochwatą o 15 złp za konia")

# Skan 478
add_mention("Grotowa", "Maryna", "Kraśnik", "Uczciwa / Powódka (teściowa)", 478, "Powódka", "Spór z Sebastianem Koreckim o rzeczy po zm. córce (bawełnica, skrzynia, spódnica)")
add_mention("Korecki", "Sebastian", "Kraśnik", "Uczciwy / Szewc / Mieszczanin / Pozwany", 478, "Pozwany", "Nakaz zwrotu skrzyni teściowej Marynie Grotowej")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 478, "Powód", "Przesłuchanie świadków w sporze ze Stanisławem Nawrockim", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Pozwany", 478, "Pozwany", "Spór z Maciejem Pilaszkowicem")
add_mention("Juda", "Felix", "Kraśnik", "Niewierny / Żyd obywatel kraśnicki / Świadek", 478, "Świadek (1)", "Zeznanie pod przysięgą w bóżnicy o kłótni Pilaszkowica z Nawrockim")

# Skan 479
add_mention("Juda", "Felix", "Kraśnik", "Świadek", 479, "Świadek (1)", "Zeznanie o wzajemnych zarzutach Pilaszkowica (1200 złp) i Nawrockiego (drzewo)")
add_mention("Icyk", "Żyd [Icyk]", "Kraśnik", "Niewierny / Żyd obywatel kraśnicki / Świadek", 479, "Świadek (2)", "Potwierdzenie zeznania Felixa Judy", wariant="Ileyzyk [?], Leyzyk [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Protestujący", 479, "Protestujący", "Protestacja przeciw Pilaszkowicowi o kalumnię 1200 złp")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Strona", 479, "Strona", "Zarzut przeciw Nawrockiemu o 1200 złp", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 479, "Świadek", "Weryfikacja protestacji Nawrockiego pod przysięgą")

# Skan 480
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 480, "Strona", "Ponowny zarzut wobec Nawrockiego przed sądem", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny", 480, "Protestujący", "Powtórna protestacja; dylacja na dowody")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Powód", 480, "Powód", "Skarga na Wardęgów o zatamowanie wody")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 480, "Pozwany (Uwolniony)", "Uwolniony od skargi Jajczyka o szkody wodne")
add_mention("Wardęga", "Wojciech", "Kraśnik", "Pozwany", 480, "Pozwany (Uwolniony)", "Uwolniony od skargi Jajczyka o szkody wodne")
add_mention("Stadnicki", "Marcin", "Kraśnik", "Przedmieszczanin", 480, "Współpozwany", "Obrona w sprawie spływu wody z góry")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Przedmieszczanin", 480, "Współpozwany", "Obrona w sprawie spływu wody z góry")
add_mention("Rodzonek", "Bartłomiej", "Kraśnik", "Przedmieszczanin", 480, "Współpozwany", "Obrona w sprawie spływu wody z góry")

# Skan 481
add_mention("Konkowski", "Paweł", "Kraśnik", "Podwójci / Deputat", 481, "Deputat", "Deputacja wodna i wizja w domu Pilaszkowica")
add_mention("Batykowicz", "Sebastian", "Kraśnik", "Sławetny / Ławnik / Deputat", 481, "Deputat", "Deputacja wodna i wizja w domu Pilaszkowica", wariant="Małachowicz [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik / Deputat", 481, "Deputat", "Deputacja wodna i wizja w domu Pilaszkowica")
add_mention("Łanaszkowic", "Wojciech", "Kraśnik", "Sławetny / Ławnik / Deputat", 481, "Deputat", "Deputacja wodna i wizja w domu Pilaszkowica", wariant="Banachowic [?]")
add_mention("Łogakowski", "Jan", "Kraśnik", "Pisarz przysięgły / Deputat", 481, "Deputat (Pisarz)", "Deputacja wodna i wizja w domu Pilaszkowica")
add_mention("Sala", "Krzysztof", "Kraśnik", "Wójt przedmiejski / Deputat", 481, "Deputat (Wójt przedm.)", "Wyznaczenie miedzów wodnych", wariant="Sała [?]")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Rajca / Deputat", 481, "Deputat (Rajca)", "Wizja drzewa Nawrockiego w domu Pilaszkowica", wariant="Grymuza")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Instygator wizji", 481, "Instygator wizji", "Wskazanie drzewa sosnowego i dębowego w ścianie domu Pilaszkowica")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 481, "Właściciel domu", "Wizja w jego domu (izdebka Moszkowicza)", wariant="Pilaszkowic, Pilaszkowicz")

# Skan 482
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Instygator wizji", 482, "Instygator wizji", "Wskazanie szafy zastawionej przez Herszka")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 482, "Strona", "Oświadczenie w sprawie szafy u Herszka", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Konkowski", "Paweł", "Kraśnik", "Podwójci / Deputat", 482, "Deputat", "Wyznaczenie miedzów na przedmieściu Piasek")
add_mention("Batykowicz", "Sebastian", "Kraśnik", "Ławnik / Deputat", 482, "Deputat", "Wyznaczenie miedzów na Piasku", wariant="Małachowicz [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik / Deputat", 482, "Deputat", "Wyznaczenie miedzów na Piasku")
add_mention("Łanaszkowic", "Wojciech", "Kraśnik", "Ławnik / Deputat", 482, "Deputat", "Wyznaczenie miedzów na Piasku", wariant="Banachowic [?]")
add_mention("Łogakowski", "Jan", "Kraśnik", "Pisarz / Deputat", 482, "Deputat", "Wyznaczenie miedzów na Piasku")
add_mention("Sala", "Krzysztof", "Kraśnik", "Wójt przedmiejski / Deputat", 482, "Deputat", "Wyznaczenie miedzów na Piasku", wariant="Sała [?]")
add_mention("Jajczyk", "Tomasz", "Kraśnik (Piasek)", "Właściciel gruntu", 482, "Sąsiad (1. miedza)", "Pierwsza miedza z Bartłomiejem Rodzonkiem")
add_mention("Rodzonek", "Bartłomiej", "Kraśnik (Piasek)", "Właściciel gruntu", 482, "Sąsiad (1–2. miedza)", "Miedze z Tomaszem Jajczykiem i Janem Kilianem")
add_mention("Kilian", "Jan", "Kraśnik (Piasek)", "Właściciel gruntu", 482, "Sąsiad (2. miedza)", "Druga miedza z Bartłomiejem Rodzonkiem")
add_mention("Stadnicki", "Marcin", "Kraśnik (Piasek)", "Właściciel gruntu", 482, "Sąsiad (3. miedza)", "Trzecia miedza z Grzegorzem Siadzikiem")
add_mention("Siadzik", "Grzegorz", "Kraśnik (Piasek)", "Właściciel gruntu", 482, "Sąsiad (3. miedza)", "Trzecia miedza z Marcinem Stadnickim")

# Skan 483
add_mention("Kośka", "Wojciech", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (4. miedza)", "Czwarta miedza z Wojciechem Wardęgą", wariant="Kostka [?]")
add_mention("Wardęga", "Wojciech", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (4. miedza)", "Czwarta miedza z Wojciechem Kośką")
add_mention("Madejczyk", "Józef", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (5. miedza)", "Piąta miedza z Wojciechem Chyłką")
add_mention("Chyłka", "Wojciech", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (5. miedza)", "Piąta miedza z Józefem Madejczykiem", wariant="Chyta [?]")
add_mention("Łazarski", "Stanisław", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (6. miedza)", "Szósta miedza z Sebastianem Jajczykiem", wariant="Łafański [?]")
add_mention("Jajczyk", "Sebastian", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (6. miedza)", "Szósta miedza ze Stanisławem Łazarskim")
add_mention("Swietec", "Kasper", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (7. miedza)", "Siódma miedza z Marcinem Rymarczykiem")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (7. miedza)", "Siódma miedza z Kasprem Świetcem")
add_mention("Pałyk", "Stanisław", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (8. miedza)", "Ósma miedza z Marcinem Starymbratem", wariant="Pacyk [?]")
add_mention("Starobrat", "Marcin", "Kraśnik (Piasek)", "Właściciel gruntu", 483, "Sąsiad (8. miedza)", "Ósma miedza ze Stanisławem Pałykiem")

# Skan 484
add_mention("Pochwata", "Stanisław", "Kraśnik", "Powód", 484, "Powód", "Stawienie świadków w sprawie o 15 złp za konia (20 III 1684)", wariant="Pochwała [?]")
add_mention("Lis", "Jakub", "Kraśnik (Przedmieście)", "Pozwany", 484, "Pozwany", "Kupno źrebca za 15 złp")
add_mention("Kaczorkowicz", "Stanisław", "Kraśnik", "Uczciwy / Ślusarz / Mieszczanin / Świadek", 484, "Świadek (1)", "Zeznanie o targu na konia za 15 złp")

# Skan 485
add_mention("Gudel", "Wawrzyniec", "Kraśnik", "Uczciwy / Świadek", 485, "Świadek (2)", "Zeznanie o upominaniu się o 15 złp u Jakuba Lisa", wariant="Cudel [?], Pądel [?]")
add_mention("Pochwata", "Stanisław", "Kraśnik", "Powód", 485, "Powód", "Wygrana sprawa o 15 złp za konia", wariant="Pochwała [?]")
add_mention("Lis", "Jakub", "Kraśnik (Przedmieście)", "Pozwany", 485, "Pozwany (Skazany)", "Nakaz zapłaty 15 złp Pochwacie")

# Skan 486
add_mention("Pochwata", "Stanisław", "Kraśnik", "Powód", 486, "Powód", "Koniec dekretu z Lisem", wariant="Pochwała [?]")
add_mention("Lis", "Jakub", "Kraśnik (Przedmieście)", "Pozwany", 486, "Pozwany", "Nakaz zwrotu kosztów procesu")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Instygator świadków", 486, "Strona", "Przesłuchanie świadków przeciw Pilaszkowicowi (22 III 1684)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 486, "Strona", "Oskarżany o rozbieranie domu Nawrockiego", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Uczciwy / Szewc / Mieszczanin / Świadek", 486, "Świadek (1)", "Zeznanie o wynoszeniu drzewa i tarcic z domu Nawrockiego", wariant="Kominkowicz, Komunikowicz [?]")

# Skan 487
add_mention("Nogaj", "Wojciech", "Kraśnik", "Uczciwy / Szewc / Świadek", 487, "Świadek (2)", "Zeznanie o arendzie ogrodu na Podlesiu i sprzedaży stodoły Nawrockiego za 5 złp 15 gr", wariant="Nogay")
add_mention("Błotnicki", "Walenty", "Kraśnik", "Kupujący stodołę", 487, "Wzmiankowany", "Kupił stodołę Nawrockiego od Pilaszkowica za 5 złp 15 gr")
add_mention("Koczanowski", "Tomasz", "Kraśnik", "Uczciwy / Szewc / Świadek", 487, "Świadek (3)", "Zeznanie o zwożeniu gontów z domu Nawrockiego")
add_mention("Sedellus", "Jakub", "Kraśnik", "Starszy urzędu / Świadek", 487, "Świadek (4)", "Początek zeznania w sprawie Nawrockiego i Pilaszkowica", wariant="Szydłowski [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Strona", 487, "Strona", "Wskazywanie świadków przeciw Pilaszkowicowi")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz", 487, "Strona", "Przedmiot zeznań świadków", wariant="Pilaszkowic, Pilaszkowicz")

# Skan 488
add_mention("Piskorek", "Wawrzyniec", "Kraśnik", "Powód", 488, "Powód", "Spór ze Stanisławem Myszką o ćwierć roli (5 VII 1684)", wariant="Piskorz [?]")
add_mention("Myszka", "Stanisław", "Kraśnik", "Pozwany", 488, "Pozwany", "Spór z Wawrzyńcem Piskorkiem o ćwierć roli", wariant="Majka [?]")
add_mention("Arwanek", "Jan", "Kraśnik", "Prokonsul / Strona", 488, "Powód", "Sprawa z 5 VII 1684 r.", wariant="Drewnik [?]")
add_mention("Soroń", "Władysław", "Kraśnik", "Powód", 488, "Powód", "Sprawa o łąkę (5 VII 1684)", wariant="Sroka [?]")
add_mention("Butka", "Jan", "Kraśnik", "Składający relację", 488, "Relator", "Relacja po śmierci Wojciecha Siadzika")
add_mention("Siadzik", "Wojciech", "Kraśnik", "Zmarły", 488, "Wzmiankowany (zmarły)", "Po nim opieka nad córką Katarzyną", wariant="Siedzik [?]")

# Skan 489
add_mention("Sadzik", "Grzegorz", "Kraśnik", "Pozwany", 489, "Pozwany", "Sprawa zakrystiana kościoła kraśnickiego (5 VII 1684)", wariant="Siadzik [?]")
add_mention("Abel", "Andrzej", "Kraśnik", "Niewierny / Żyd / Powód", 489, "Powód", "Spór z Marcinem Sitarskim o 40 złp dla Pana Poniatowskiego", wariant="Ablik, Eblik [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 489, "Pozwany", "Spór z Ablikiem Żydem o 40 złp")
add_mention("Poniatowski", "Piotr", "Kraśnik / okolice", "Szlachetny / Wierzyciel", 489, "Wzmiankowany", "Odbiorca 40 złp za woły")
add_mention("Oparowski", "Tomasz", "Kraśnik", "Powód (w imieniu własnym i J. Polakowej)", 489, "Powód", "Kompromis z Wojciechem Butką", wariant="Opacki [?]")
add_mention("Polakowa", "Jadwiga", "Kraśnik", "Powódka", 489, "Powódka", "Sprawa z Wojciechem Butką", wariant="Wolakowa [?]")
add_mention("Butka", "Wojciech", "Kraśnik", "Pozwany", 489, "Pozwany", "Sprawa z Oparowskim i Polakową")

# Skan 490
add_mention("Abel", "Andrzej", "Kraśnik", "Niewierny / Żyd / Powód", 490, "Powód (Apelujący)", "Sprawa z Marcinem Sitarskim o 40 złp (12 VII 1684); apelacja", wariant="Ablik, Eblik [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 490, "Pozwany (Przysięgający)", "Przysięga cielesna o oddaniu 40 złp Piotrowi Poniatowskiemu")
add_mention("Poniatowski", "Piotr", "Kraśnik / okolice", "Szlachetny / Landwójt [?]", 490, "Wzmiankowany", "Otrzymał 40 złp za woły od Sitarskiego")

# Skan 491
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca", 491, "Oblatujący", "Oblata kopii pisma przeciw Maciejowi Pilaszkowicowi")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca", 491, "Strona", "Oblata przeciw niemu", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Bieszkowski", "Wojciech", "Kraśnik", "Pozwany", 491, "Pozwany", "Sprawa o miarę żyta", wariant="Biernatowski [?]")

# Skan 492
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Stary rajca / Powód", 492, "Powód", "Skarga przeciw Pilaszkowicowi (wzmianka o Trybunale Lubelskim)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca / Pozwany", 492, "Pozwany", "Dylacja 2-niedzielna w sporze z Nawrockim", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Pławnikowa", "Katarzyna", "Kraśnik", "Powódka (siostra)", 492, "Powódka (1)", "Spór działowy z bratem Grzegorzem Sadzikiem o łąkę ojczystą")
add_mention("Łyskowa", "Agnieszka", "Kraśnik", "Powódka (siostra)", 492, "Powódka (2)", "Spór działowy z bratem Grzegorzem Sadzikiem o łąkę ojczystą", wariant="Łyszkowa [?]")
add_mention("Sadzik", "Grzegorz", "Kraśnik", "Pozwany (brat)", 492, "Pozwany", "Spór z siostrami o łąkę ojczystą", wariant="Siadzik [?]")

# Skan 493
add_mention("Pławnikowa", "Katarzyna", "Kraśnik", "Powódka", 493, "Powódka (1)", "Roszczenie działu z łąki po ojcu Wawrzyńcu Sadziku")
add_mention("Łyskowa", "Agnieszka", "Kraśnik", "Powódka", 493, "Powódka (2)", "Roszczenie działu z łąki po ojcu Wawrzyńcu Sadziku", wariant="Łyszkowa [?]")
add_mention("Sadzik", "Grzegorz", "Kraśnik", "Pozwany", 493, "Pozwany", "Wykupienie łąki z długów ojcowskich", wariant="Siadzik [?]")
add_mention("Sadzik", "Wawrzyniec", "Kraśnik", "Zmarły ojciec", 493, "Wzmiankowany (zmarły)", "Ojciec Grzegorza, Katarzyny i Agnieszki; zastawił łąkę", wariant="Siadzik [?]")

# Skan 494
add_mention("Pławnikowa", "Katarzyna", "Kraśnik", "Powódka", 494, "Powódka", "Ugoda działowa w sprawie łąki")
add_mention("Łyskowa", "Agnieszka", "Kraśnik", "Powódka", 494, "Powódka", "Ugoda działowa w sprawie łąki", wariant="Łyszkowa [?]")
add_mention("Sadzik", "Grzegorz", "Kraśnik", "Pozwany", 494, "Pozwany", "Ugoda działowa z siostrami", wariant="Siadzik [?]")
add_mention("Rzepka", "Maciej", "Kraśnik", "Powód", 494, "Powód", "Sprawa z W. Dziączukiem o 3 złp oraz z W. Dudkiem o 6 złp podatku", wariant="Kępka [?]")
add_mention("Dziączuk", "Wojciech", "Kraśnik", "Pozwany", 494, "Pozwany (Contumax)", "Sprawa z Maciejem Rzepką o 3 złp za żyto", wariant="Dworczek [?]")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Powód", 494, "Powód", "Sprawa z rękojemcami Grudniewicza", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Pozwany", 494, "Pozwany", "Nakaz przysięgi w sprawie 6 złp podatków z roli")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Sławetny / Powód", 494, "Powód", "Sprawa przeciw Mendelowiczowi o szkodę w sadzie", wariant="Balcerowicz, Batykowicz [?]")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Pozwany", 494, "Pozwany", "Spór z Sebastianem Balcerowicem o szkodę w sadzie", wariant="Mendelowicz, Mendalowicz [?]")

# Skan 495
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Powód", 495, "Powód", "Skargi na J. Smoczka (grusza) i W. Kiełbasę (płot) (21 VII 1684)")
add_mention("Smoczek", "Jan", "Kraśnik", "Pozwany", 495, "Pozwany", "Oskarżony o ucięcie gruszy w sadzie Jajczyka")
add_mention("Kiełbaska", "Wawrzyniec", "Kraśnik", "Pozwany", 495, "Pozwany", "Oskarżony o szkodę w zbożu", wariant="Kiełbasa, Kiełbasz [?]")
add_mention("Rożeński", "Stanisław", "Kraśnik", "Powód", 495, "Powód", "Sprawa z Herszkowiczem Żydem o konia w zastawie", wariant="Różyński [?]")
add_mention("Herszkowic", "[Żyd]", "Kraśnik", "Pozwany", 495, "Pozwany", "Spór ze Stanisławem Rożeńskim o konia", wariant="Herszkowicz")
add_mention("Psikit", "Grzegorz", "Kraśnik", "Powód", 495, "Powód (1)", "Sprawa z Agnieszką Rogalczonkową przeciw Mariannie Kocierskiej o ogród", wariant="Pszkit [?]")
add_mention("Rogalczonkowa", "Agnieszka", "Kraśnik", "Powódka", 495, "Powódka (2)", "Sprawa o ogród darowany")
add_mention("Kocierska", "Marianna", "Kraśnik", "Pozwana", 495, "Pozwana", "Spór o ogród darowany", wariant="Koczerska [?]")

# Skan 496
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca / Powód", 496, "Powód", "Sprawa z rękojemcami Grudniewicza (21 VII 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik główny", 496, "Wzmiankowany", "Sprawa o rękojemstwo", wariant="Grudniewicz")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Powód", 496, "Powód", "Sprawa z Wojciechem Dziewanowskim oraz z Ablikiem Żydem")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany", 496, "Pozwany", "Spór z Marcinem Sitarskim", wariant="Dzierżanowski [?]")
add_mention("Juda", "Felix", "Kraśnik", "Żyd / Powód", 496, "Powód", "Sprawa przeciw Butkowicowi")
add_mention("Abel", "Andrzej", "Kraśnik", "Żyd / Niestawający (Contumax)", 496, "Contumax", "Niestawiennictwo w sprawie Marcina Sitarskiego", wariant="Ablik, Eblik [?]")
add_mention("Sędzik", "Teofil", "Kraśnik", "Niestawający (Contumax)", 496, "Contumax", "Sprawa z instancji Stanisława Nawrockiego", wariant="Sądzik [?]")
add_mention("Piotrowski", "Wawrzyniec", "Kraśnik", "Niestawający (Contumax)", 496, "Contumax", "Sprawa z instancji Stanisława Nawrockiego")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Instygator", 496, "Instygator", "Wniosek przeciw Sędzikowi i Piotrowskiemu")

# Skan 497
add_mention("Barankowic", "Jan", "Kraśnik", "Rajca dawny / Świadek", 497, "Świadek", "Zeznanie dla St. Nawrockiego o wozie drzewa zabranego przez Pilaszkowica (28 VII 1684)", wariant="Barankowicz [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 497, "Powód", "Spór z Pilaszkowicem oraz z Piotrowczykiem alias Kubiszem i Tkaczykiem")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca / Pozwany", 497, "Pozwany", "Spór z Nawrockim (odroczenie o 2 niedziele)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Piotrowczyk", "Michał", "Kraśnik", "Pozwany", 497, "Pozwany", "Spór o żonę zwiedzioną przez Jana Tkaczyka", wariant="Kubisz [?], Kubon [?]")
add_mention("Tkaik", "Jan", "Kraśnik", "Pozwany (Contumax)", 497, "Contumax (Skazany)", "Skazany za niestawiennictwo na 12 grzywien i więzienie", wariant="Tkaczyk [?]")

# Skan 498
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Powód", 498, "Powód", "Wygrana z Janem Smoczkiem o grunt i jabłonkę; skarga na Kiełbasza (28 VII 1684)")
add_mention("Smoczek", "Jan", "Kraśnik", "Pozwany", 498, "Pozwany (Skazany)", "Nakaz zwrotu 3 łokci gruntu w ogrodzie Jajczyka")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Pozwany", 498, "Pozwany", "Spór z wdową Turmarkową [Kaczmarkową?] o zastaw")
add_mention("Kiełbaska", "Wawrzyniec", "Kraśnik", "Pozwany", 498, "Pozwany", "Spór z Jajczykiem o szkodę w zbożu", wariant="Piotrowski alias Kiełbasz")

# Skan 499
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 499, "Powód", "Odroczenie sprawy z Dziewanowskim z powodu choroby jego żony")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany", 499, "Pozwany", "Odroczenie sprawy z Sitarskim o tydzień", wariant="Dzierżanowski [?]")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 499, "Powód", "Manifestacja przeciw Nawrockiemu i kondemnata na rękojemców Grudniewicza (4 VIII 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Powód", 499, "Strona", "Spór z Pilaszkowicem po zniesionej kontumacji")
add_mention("Konkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci", 499, "Obecny rękojemca", "Wyłączony z kondemnaty rękojemców Grudniewicza")
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik główny", 499, "Wzmiankowany", "Kondemnata na jego nieobecnych rękojemców", wariant="Grudniewicz")

# Skan 500
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Strona", 500, "Strona", "Wyznaczenie terminu zawitego z Pilaszkowicem (4–7 VIII 1684)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Strona", 500, "Strona", "Spór z Nawrockim (4–7 VIII 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 500, "Powód", "Odroczenie sprawy z Dziewanowskim do 2 niedziel")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pozwany", 500, "Pozwany", "Odroczenie sprawy z Sitarskim do 2 niedziel", wariant="Dzierżanowski [?]")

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
    roles_summary = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part20.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part20.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
