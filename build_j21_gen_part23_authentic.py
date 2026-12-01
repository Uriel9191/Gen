# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part22.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part23.json", "r", encoding="utf-8") as f:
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
            "rok": rok_str,
            "zapis_oryginalny": zapis_oryg,
            "rola": rola,
            "kwota_ctx": szczegoly
        })

# Skan 551
add_mention("Kiliankowa", "Katarzyna", "Kraśnik", "Uczciwa / Kwitująca (żona Wawrzyńca)", 551, "Kwitująca", "Kwitacja Grzegorza i Agnieszki Łazików z 25 złp po zm. matce Zuzannie (4 V 1683)")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Mąż Katarzyny", 551, "Wzmiankowany (mąż)", "Asystencja przy kwitacji żony Katarzyny na 25 złp")
add_mention("Kafarski", "Stanisław", "Kraśnik", "Sławetny / Opiekun prawny", 551, "Opiekun", "Asystencja opiekuna przy kwitacji Katarzyny Kiliankowej")
add_mention("Łazik", "Grzegorz", "Kraśnik", "Uczciwy / Kwitowany", 551, "Kwitowany", "Otrzymanie kwitacji na 25 złp od szwagierki Katarzyny Kiliankowej", wariant="Łozik [?]")
add_mention("Łazikowa", "Agnieszka", "Kraśnik", "Uczciwa / Kwitowana (przyrodnia siostra)", 551, "Kwitowana", "Otrzymanie kwitacji na 25 złp po matce Zuzannie", wariant="Łozikowa [?]")
add_mention("Magierowska", "Zuzanna", "Kraśnik", "Zmarła matka", 551, "Zmarła", "Spadek 25 złp (primo voto Czichietkowa, secundo voto Stanisławowa Magierowska)")
add_mention("Czichietka [?]", "Wawrzyniec", "Kraśnik", "Zmarły (1. mąż Zuzanny)", 551, "Zmarły", "Wzmiankowany jako pierwszy mąż Zuzanny, ojciec Katarzyny", wariant="Czichietki [?]")
add_mention("Magierowski", "Stanisław", "Kraśnik", "Zmarły (2. mąż Zuzanny)", 551, "Zmarły", "Wzmiankowany jako drugi mąż Zuzanny, ojciec Agnieszki")

# Skan 552
add_mention("Kiliankowa", "Katarzyna", "Kraśnik", "Kwitująca", 552, "Kwitująca", "Dokończenie zapisu kwitacji z 25 złp (4 V 1683)")
add_mention("Łazik", "Grzegorz", "Kraśnik", "Kwitowany", 552, "Kwitowany", "Dokończenie kwitacji na 25 złp", wariant="Łozik [?]")
add_mention("Łazikowa", "Agnieszka", "Kraśnik", "Kwitowana", 552, "Kwitowana", "Dokończenie kwitacji na 25 złp", wariant="Łozikowa [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Rajca dawny / Powód", 552, "Powód", "Pozew przeciw Jakubowi Wardędze o 14 złp ze składek publicznych (5 V 1683)")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Sławetny / Pozwany", 552, "Pozwany", "Spór ze Stanisławem Nawrockim o składki i zbiegostwo do Dzierzkowic")
add_mention("Młodowski", "Jan", "Kraśnik", "Sławetny / Wójt kraśnicki", 552, "Urzędnik (Wójt)", "Wzmiankowany w procesie Nawrockiego z Wardęgą")

# Skan 553
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 553, "Powód", "Kontynuacja procesu o składki, konia za 15 złp i świnię za 26 złp")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 553, "Pozwany", "Zarzuty wyjazdu do Dzierzkowic i bezprawnego zajęcia bydła")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 553, "Urzędnik (Wójt)", "Wzmiankowany przy kompromisie w sporze Nawrockiego z Wardęgą")

# Skan 554
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 554, "Powód", "Żądanie zwrotu 70 złp i 30 złp od Jakuba Wardęgi")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 554, "Pozwany", "Odpowiedź na zarzuty w procesie ze Stanisławem Nawrockim")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 554, "Urzędnik (Wójt)", "Wzmiankowana nieobecność wójta przebywającego we Gdańsku")

# Skan 555
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 555, "Pozwany", "Ograniczenie odpowiedzi i termin do 12 V 1683")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 555, "Powód", "Uznanie dylacji w procesie z Jakubem Wardęgą")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 555, "Urzędnik (Wójt)", "Oczekiwanie na powrót wójta ze Gdańska")

# Skan 556
add_mention("Gnidmowicz", "Bartłomiej", "Kraśnik", "Uczciwy / Młodszy brat cechu kuśnierskiego", 556, "Protestujący", "Protestacja młodszych braci cechu kuśnierskiego przeciw cechmistrzowi T. Paszkowicowi (7 V 1683)", wariant="Gnidmiewicz [?]")
add_mention("Rata", "Wojciech", "Kraśnik", "Uczciwy / Młodszy brat cechu kuśnierskiego", 556, "Protestujący", "Protestacja przeciw zadłużeniu cechu kuśnierskiego", wariant="Rafa [?]")
add_mention("Gnidmowicz", "Jan", "Kraśnik", "Uczciwy / Młodszy brat cechu kuśnierskiego", 556, "Protestujący", "Protestacja przeciw Tomaszowi Paszkowicowi")
add_mention("Lęskowic", "Stanisław", "Kraśnik", "Uczciwy / Młodszy brat cechu kuśnierskiego", 556, "Protestujący", "Protestacja przeciw Tomaszowi Paszkowicowi", wariant="Łęskowic [?]")
add_mention("Paszkowic", "Tomasz", "Kraśnik", "Sławetny / Cechmistrz kuśnierski", 556, "Pozwany w proteście", "Oskarżony o zadłużenie cechu kuśnierskiego na kilkaset złotych")
add_mention("Sadzik", "Stanisław", "Kraśnik", "Uczciwy / Powód", 556, "Powód", "Spór z przyrodnim bratem Andrzejem Jasiewiczem o spadek po Jakubie Sadziku (7 V 1683)")
add_mention("Jasiewic", "Andrzej", "Kraśnik", "Uczciwy / Pozwany (brat przyrodni)", 556, "Pozwany", "Spór spadkowy ze Stanisławem Sadzikiem", wariant="Jasiewicz")
add_mention("Sadzik", "Jakub", "Kraśnik", "Zmarły ojciec", 556, "Zmarły", "Wzmiankowany jako zmarły ojciec Stanisława Sadzika")
add_mention("Mataczka", "Dorota", "Kraśnik", "Matka (wdowa po Jakubie Sadziku)", 556, "Wzmiankowana", "Matka Andrzeja Jasiewicza i macocha Stanisława Sadzika", wariant="Matziorka [?]")

# Skan 557
add_mention("Sadzik", "Stanisław", "Kraśnik", "Powód", 557, "Powód", "Spór z Andrzejem Jasiewiczem o inwentarz i dobytek po ojcu")
add_mention("Jasiewic", "Andrzej", "Kraśnik", "Pozwany", 557, "Pozwany", "Spór ze Stanisławem Sadzikiem o wyderkauf na kościół i podział dóbr", wariant="Jasiewicz")
add_mention("Sadzik", "Jakub", "Kraśnik", "Zmarły", 557, "Zmarły", "Rozliczenie długów i ruchomości po zm. Jakubie Sadziku")
add_mention("Mataczka", "Dorota", "Kraśnik", "Wzmiankowana", 557, "Wzmiankowana", "Wzmiankowana przy rozliczeniu domu i bydła po Jakubie Sadziku", wariant="Matziorka [?]")

# Skan 558
add_mention("Sadzik", "Stanisław", "Kraśnik", "Powód", 558, "Powód", "Wyrok sądu z 2 niedzielami terminu na dokumenty")
add_mention("Jasiewic", "Andrzej", "Kraśnik", "Pozwany", 558, "Pozwany", "Zakończenie sprawy z S. Sadzikiem", wariant="Jasiewicz")
add_mention("Darszyna", "Katarzyna", "Kraśnik", "Uczciwa / Powódka", 558, "Powódka", "Sprawa przeciw Wawrzyńcowi Piotrowskiemu o rolę po zm. Grzegorzu Sułce", wariant="Darzyna [?]")
add_mention("Grudniewic", "Jan", "Kraśnik", "Sławetny / Opiekun prawny", 558, "Opiekun", "Asystencja przy powództwie Katarzyny Darszyny", wariant="Grudniewicz")
add_mention("Piotrowski", "Wawrzyniec", "Kraśnik", "Uczciwy / Pozwany", 558, "Pozwany", "Spór z Katarzyną Darszyną o rolę po Grzegorzu Sułce")
add_mention("Sułka", "Grzegorz", "Kraśnik", "Zmarły", 558, "Zmarły", "Wzmiankowana rola po zm. Grzegorzu Sułce")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 558, "Urzędnik (Wójt)", "Wzmiankowany w dekrecie sprawy Darszyny z Piotrowskim")
add_mention("Grząska", "Szymon", "Kraśnik", "Uczciwy / Powód", 558, "Powód", "Sprawa przeciw Janowi Jasiewiczowi z 30 IV 1683 (przysięga)", wariant="Grzązka [?]")
add_mention("Jasiewicz", "Jan", "Kraśnik", "Uczciwy / Pozwany (Przysięgający)", 558, "Pozwany", "Wykonanie przysięgi przed sądem w sprawie z Szymonem Grząską (30 IV 1683)")

# Skan 559
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Powód", 559, "Powód", "Wznowienie procesu przeciw Jakubowi Wardędze przed sądem złożonym (12 V 1683)")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 559, "Pozwany", "Kontynuacja procesu ze Stanisławem Nawrockim")
add_mention("Dudkowic", "[Nieznany]", "Kraśnik", "Egzaktor", 559, "Urzędnik (Egzaktor)", "Wzmiankowany przy poborze składek 14 złp")

# Skan 560
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 560, "Powód", "Spór o rolę na Podlesiu i skasowanie kompromisu")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 560, "Pozwany", "Zarzuty w procesie o ziemię i składki")
add_mention("Troyczak", "Krzysztof", "Kraśnik (Przedmieście)", "Sławetny / Wójt przedmiejski", 560, "Sędzia (Wójt przedmiejski)", "Zasiadanie w sądzie złożonym w sprawie Nawrocki vs Wardęga", wariant="Troycak")
add_mention("Maciej", "Paweł", "Kraśnik (Przedmieście)", "Sławetny / Wójt przedmiejski", 560, "Sędzia (Wójt przedmiejski)", "Zasiadanie w sądzie złożonym w sprawie Nawrocki vs Wardęga")
add_mention("Lis", "Maciej", "Kraśnik (Przedmieście)", "Sławetny / Wójt przedmiejski", 560, "Sędzia (Wójt przedmiejski)", "Zasiadanie w sądzie złożonym w sprawie Nawrocki vs Wardęga")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sławetny / Rajca", 560, "Sędzia (Rajca)", "Zasiadanie w sądzie złożonym w sprawie Nawrocki vs Wardęga", wariant="Pilaszkowic")
add_mention("Konkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci", 560, "Sędzia (Podwójci)", "Zasiadanie w sądzie złożonym w sprawie Nawrocki vs Wardęga")

# Skan 561
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 561, "Powód", "Wyrok zasądzający 26 złp, 15 złp, 70 złp i 30 złp od J. Wardęgi")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 561, "Pozwany", "Skazanie na zapłatę szkód i 14 grzywien kary sądowej")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 561, "Urzędnik (Wójt)", "Skasowanie kompromisu spisanego pod nieobecność wójta")

# Skan 562
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany / Apelujący", 562, "Apelujący", "Apelacja od wyroku do Pani Dziedziczki i podstarościego")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 562, "Powód", "Przyjęcie apelacji J. Wardęgi za złożeniem grzywien")
add_mention("Zamoyska", "Dorota z Leszczyńskich", "Kraśnik / Zamość", "Jaśnie Wielmożna Pani Dziedziczka", 562, "Instancja apelacyjna", "Wskazana jako instancja apelacyjna w procesie Wardęgi")

# Skan 563
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Apelujący", 563, "Apelujący", "Dokończenie formuły apelacji (12 V 1683)")
add_mention("Jarozina", "Katarzyna", "Kraśnik", "Uczciwa / Wdowa / Wnioskodawczyni", 563, "Wnioskodawczyni", "Wniosek o wyznaczenie opiekunów do dóbr brata Jana Kulki na Piasku", wariant="Jarożowa [?]")
add_mention("Jaroza", "Maciej", "Kraśnik", "Zmarły mąż Katarzyny", 563, "Zmarły", "Wzmiankowany jako zmarły mąż Katarzyny Jaroziny", wariant="Jaroż [?]")
add_mention("Grudniewic", "Jan", "Kraśnik", "Sławetny / Opiekun prawny", 563, "Opiekun", "Asystencja przy wniosku Katarzyny Jaroziny", wariant="Grudniewicz")
add_mention("Kulka", "Jan", "Kraśnik (Piasek)", "Nieobecny właściciel", 563, "Wzmiankowany", "Ustanowienie kurateli nad jego majątkiem na Piasku")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Sławetny / Prokonsul / Opiekun dóbr", 563, "Opiekun sądowy", "Ustanowiony opiekunem dóbr Jana Kulki i protestujący przeciw Szafarzowi", wariant="Grymuza")
add_mention("Troyczak", "Krzysztof", "Kraśnik (Przedmieście)", "Sławetny / Wójt przedmiejski / Opiekun dóbr", 563, "Opiekun sądowy", "Ustanowiony opiekunem dóbr Jana Kulki i protestujący przeciw Szafarzowi", wariant="Troycak")
add_mention("Szafarz", "[Nieznany]", "Urzędów", "Sławetny / Mieszkaniec urzędowski", 563, "Pozwany w proteście", "Protestacja opiekunów dóbr Kulki przeciw Szafarzowi z Urzędowa", wariant="Mensator")

# Skan 564
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Uczciwa / Powódka (Lubowiecka)", 564, "Powódka", "Pozew przeciw Marcinowi Sitarskiemu o 80 złp ze 100 złp z kontraktu z 26 VII 1657 r. (12 V 1683)", wariant="Lubowiecka")
add_mention("Luboniecki", "Maciej", "Lublin", "Uczciwy / Szewc lubelski / Mąż Moniki", 564, "Wzmiankowany (mąż)", "Asystencja przy żonie Monice w procesie z M. Sitarskim", wariant="Lubowiecki")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Sławetny / Patron", 564, "Pełnomocnik (Patron)", "Zastępstwo procesowe Moniki Lubowieckiej przeciw M. Sitarskiemu")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Dawny rajca / Pozwany", 564, "Pozwany", "Obrona w sprawie długu 80 złp po Pawle Dzierżku")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Zmarły", 564, "Zmarły", "Wzmiankowany jako strona kontraktu z 26 VII 1657 r.")

# Skan 565
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 565, "Powódka", "Wyrok odkładający sprawę z M. Sitarskim do przyszłego sądu", wariant="Lubowiecka")
add_mention("Luboniecki", "Maciej", "Lublin", "Mąż Moniki", 565, "Wzmiankowany", "Wzmiankowany w dekrecie sądu z 12 V 1683", wariant="Lubowiecki")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Patron", 565, "Pełnomocnik (Patron)", "Wzmiankowany w dekrecie")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 565, "Pozwany", "Zobowiązanie do odpowiedzi w sprawie 80 złp")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Uczciwa / Powódka", 565, "Powódka", "Pozew przeciw Andrzejowi Kowalikowi z Urzędowa o spadek", wariant="Smokówna")
add_mention("Kowalik", "Andrzej", "Urzędów", "Uczciwy / Pozwany", 565, "Pozwany", "Spór z Maryną Smokówną i zarzut 40-letniego przedawnienia")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Sławetny / Opiekun prawny", 565, "Opiekun", "Asystencja przy powództwie Maryny Smokówny")
add_mention("Kowalikowa", "Zuzanna", "Kraśnik", "Uczciwa / Wdowa / Świadek", 565, "Świadek", "Zeznanie leciwej wdowy o dawnych dziejach rodziny Kowalików")

# Skan 566
add_mention("Kowalikowa", "Zuzanna", "Kraśnik", "Wdowa / Świadek", 566, "Świadek", "Zeznanie o czasach zarazy po Kozakach i losach Grzegorza oraz Wojciecha Kowalików")
add_mention("Kowalik", "Grzegorz", "Kraśnik", "Zmarły", 566, "Zmarły", "Wzmiankowany w zeznaniu Zuzanny Kowalikowej")
add_mention("Kowalik", "Wojciech", "Kraśnik", "Zmarły", 566, "Zmarły", "Wzmiankowany w zeznaniu Zuzanny Kowalikowej")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Powódka", 566, "Powódka", "Spór o spadek po dziadkach z Andrzejem Kowalikiem", wariant="Smokówna")
add_mention("Kowalik", "Andrzej", "Urzędów", "Pozwany", 566, "Pozwany", "Obrona przed roszczeniami Maryny Smokówny")

# Skan 567
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Powódka", 567, "Powódka", "Ostateczny wyrok uznający 40-letnie przedawnienie na korzyść A. Kowalika", wariant="Smokówna")
add_mention("Kowalik", "Andrzej", "Urzędów", "Pozwany", 567, "Pozwany", "Oddalenie powództwa Maryny Smokówny (12 V 1683)")
add_mention("Młynarczyk", "Jakub", "Kraśnik", "Uczciwy / Powód", 567, "Powód", "Pozew przeciw Wawrzyńcowi Kiliankowi o 4 złp (14 V 1683)")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Uczciwy / Pozwany", 567, "Pozwany", "Spór z Jakubem Młynarczykiem o dług 4 złp")

# Skan 568
add_mention("Młynarczyk", "Jakub", "Kraśnik", "Powód", 568, "Powód", "Dokończenie dekretu przeciw W. Kiliankowi o 4 złp")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Pozwany", 568, "Pozwany", "Nakaz zapłaty 4 złp Jakubowi Młynarczykowi")
add_mention("Zataszowicz", "Wojciech", "Kraśnik", "Wielebny Ksiądz / Zakrystian konwentu kraśnickiego / Powód", 568, "Powód", "Pozew przeciw Chyłkom o 16 złp po zm. Grzegorzu Główce (19 V 1683)", wariant="Tafiszowicz [?]")
add_mention("Chyłka", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 568, "Pozwany", "Spór z ks. Zataszowiczem o 16 złp")
add_mention("Chyłkowa", "Katarzyna", "Kraśnik", "Uczciwa / Pozwana (małżonka)", 568, "Pozwana", "Spór z ks. Zataszowiczem o 16 złp po zm. Główce")
add_mention("Główka", "Grzegorz", "Kraśnik", "Zmarły", 568, "Zmarły", "Wzmiankowany dług 16 złp po zm. Grzegorzu Główce")

# Skan 569
add_mention("Solecki", "Szymon", "Kraśnik", "Sławetny / Powód", 569, "Powód", "Uzyskanie kontumacji przeciw M. Sitarskiemu o plac po wuju A. Bełżeckim (19 V 1683)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny rajca / Pozwany (Contumax)", 569, "Contumax", "Niestawiennictwo w sprawie placu po Andrzeju Bełżeckim")
add_mention("Bełżecki", "Andrzej", "Kraśnik", "Zmarły wuj Szymona Soleckiego", 569, "Zmarły", "Wzmiankowany jako dawny właściciel placu")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Uczciwy / Przedmieszczanin / Oblatujący", 569, "Oblatujący", "Oblata trzech dokumentów (1675 i 1681) spalonych w pożarze miasta (19 V 1683)")
add_mention("Wiatrek", "Jan", "Kraśnik", "Zbywca (1675 r.)", 569, "Wzmiankowany", "Sprzedaż półćwierci na Zarzeczu M. Rymarczykowi (8 XI 1675)")
add_mention("Karbecka", "Agnieszka", "Kraśnik (Podzamcze)", "Wdowa / Zbywczyni (1681 r.)", 569, "Wzmiankowana", "Sprzedaż ogrodu na Podzamczu M. Rymarczykowi (26 II 1681)", wariant="Harbecka [?]")

# Skan 570
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Oblatujący", 570, "Oblatujący", "Przedstawienie transumptu z ksiąg z 1675 i 1681 r.")
add_mention("Butka", "Wojciech", "Kraśnik", "Wystawca kwitacji (1681 r.)", 570, "Wzmiankowany", "Kwitacja z 15 złp z 3 III 1681 r.")
add_mention("Janaszkowicz", "Ubald", "Kraśnik", "Sławetny / Wójt kraśnicki (1675, 1681)", 570, "Urzędnik (Wójt)", "Wzmiankowany jako wójt w oblatowanych zapisach z 1675 i 1681 r.", wariant="Janaszkowic")
add_mention("Wiatrek", "Jan", "Kraśnik", "Uczciwy / Sprzedawca (1675)", 570, "Zbywca (oblata)", "Zapis sprzedaży półćwierci na Zarzeczu za 25 złp (8 XI 1675)")
add_mention("Wiatrkowa", "Anna", "Kraśnik", "Uczciwa / Sprzedawczyni (małżonka)", 570, "Zbywca (oblata)", "Wspólna sprzedaż półćwierci z mężem Janem Wiatrkiem (8 XI 1675)")

# Skan 571
add_mention("Wiatrek", "Jan", "Kraśnik", "Sprzedawca (1675)", 571, "Zbywca (oblata)", "Opis granic półćwierci na Zarzeczu")
add_mention("Wiatrkowa", "Anna", "Kraśnik", "Sprzedawczyni (1675)", 571, "Zbywca (oblata)", "Opis granic półćwierci na Zarzeczu")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Nabywca (1675) / Oblatujący", 571, "Nabywca (oblata)", "Kupno półćwierci od Wiatrków i 3 zagonów od W. Myszaka za 7 złp")
add_mention("Grudnik", "Tomasz", "Kraśnik", "Właściciel gruntów sąsiednich", 571, "Sąsiad", "Wzmiankowana rola graniczna na Zarzeczu", wariant="Grudniewic [?]")
add_mention("Zajączkowska", "[Nieznana]", "Kraśnik", "Właścicielka gruntów sąsiednich", 571, "Sąsiadka", "Wzmiankowana rola graniczna na Zarzeczu")
add_mention("Myszak", "Wawrzyniec", "Kraśnik", "Zbywca (1675)", 571, "Zbywca (oblata)", "Sprzedaż 3 zagonów M. Rymarczykowi za 7 złp")

# Skan 572
add_mention("Myszak", "Wawrzyniec", "Kraśnik", "Zbywca (1675)", 572, "Zbywca (oblata)", "Dokończenie aktu sprzedaży 3 zagonów")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Nabywca (1681) / Oblatujący", 572, "Nabywca (oblata)", "Kupno ogrodu na Podzamczu od Agnieszki Karbeckiej za 20 złp (26 II 1681)")
add_mention("Karbecka", "Agnieszka", "Kraśnik (Podzamcze)", "Uczciwa / Wdowa / Sprzedawczyni (1681)", 572, "Zbywca (oblata)", "Sprzedaż ogrodu na Podzamczu za 20 złp (9 + 11 złp)", wariant="Harbecka [?]")
add_mention("Karbecki", "Walenty", "Kraśnik (Podzamcze)", "Zmarły mąż Agnieszki", 572, "Zmarły", "Wzmiankowany jako zmarły mąż Agnieszki Karbeckiej", wariant="Harbecki [?]")
add_mention("Janaszkowicz", "Ubald", "Kraśnik", "Wójt kraśnicki (1681)", 572, "Urzędnik (Wójt)", "Wójt w oblatowanym akcie z 26 II 1681 r.", wariant="Janaszkowic")
add_mention("Kępka", "Piotr", "Kraśnik (Podzamcze)", "Właściciel łąki sąsiedniej", 572, "Sąsiad", "Wzmiankowana łąka graniczna na Podzamczu")

# Skan 573
add_mention("Karbecka", "Agnieszka", "Kraśnik (Podzamcze)", "Sprzedawczyni (1681)", 573, "Zbywca (oblata)", "Odbiór raty 11 złp za ogród na Podzamczu", wariant="Harbecka [?]")
add_mention("Karbecki", "Walenty", "Kraśnik (Podzamcze)", "Zmarły", 573, "Zmarły", "Wzmiankowany w zapisie z 26 II 1681 r.", wariant="Harbecki [?]")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Nabywca (1681) / Oblatujący", 573, "Nabywca (oblata)", "Kupno ogrodu na Podzamczu i uzyskanie kwitacji W. Butki (3 III 1681)")
add_mention("Stadnicki", "Marcin", "Kraśnik (Podzamcze)", "Właściciel ogrodu sąsiedniego", 573, "Sąsiad", "Wzmiankowany ogród graniczny na Podzamczu")
add_mention("Janaszkowicz", "Ubald", "Kraśnik", "Wójt kraśnicki (1681)", 573, "Urzędnik (Wójt)", "Wójt w akcie kwitacji z 3 III 1681 r.", wariant="Janaszkowic")
add_mention("Butka", "Wojciech", "Kraśnik", "Uczciwy / Kwitujący (1681)", 573, "Kwitujący (oblata)", "Kwitacja Marcina Rymarczyka z 15 złp (3 III 1681)")

# Skan 574
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sławetny / Burmistrz kraśnicki", 574, "Protestujący (Burmistrz)", "Protestacja przeciw Marcinowi i Mariannie Sitarskim o składkę i zniewagę egzekucji", wariant="Pilaszkowic")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Stary rajca / Pozwany w proteście", 574, "Pozwany w proteście", "Oskarżony o niepłacenie składki publicznej i opór przy egzekucji")
add_mention("Sitarska", "Marianna", "Kraśnik", "Sławetna / Pozwana w proteście (małżonka)", 574, "Pozwana w proteście", "Współoskarżona o zniewagę burmistrza i egzekucji")

# Skan 575
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz kraśnicki", 575, "Protestujący (Burmistrz)", "Dokończenie protestacji przeciw Sitarskim", wariant="Pilaszkowic")
add_mention("Sitarski", "Marcin", "Kraśnik", "Stary rajca", 575, "Pozwany w proteście", "Dokończenie protestacji o składkę")
add_mention("Sitarska", "Marianna", "Kraśnik", "Małżonka", 575, "Pozwana w proteście", "Dokończenie protestacji o zniewagę egzekucji")
add_mention("Jurek", "Paweł", "Kraśnik (Piasek)", "Zmarły", 575, "Zmarły", "Wzmiankowany jako pierwszy mąż pozwanej o wyderkauf")
add_mention("Taraszek", "[Pawłowa]", "Kraśnik (Piasek)", "Pozwana (wdowa po Pawle Jurku, żona Wojciecha Taraska)", 575, "Pozwana", "Pozew Bractwa Różańca Św. o wyderkauf od 20 złp na Piasku (19 XI 1683)", wariant="Jurkowa")
add_mention("Tarasek", "Wojciech", "Kraśnik (Piasek)", "Mąż pozwanej", 575, "Wzmiankowany (mąż)", "Wzmiankowany jako obecny mąż wdowy po Pawle Jurku", wariant="Puraszek [?]")
add_mention("Bractwo Różańca Świętego", "[Instytucja]", "Kraśnik", "Instytucja kościelna / Powód", 575, "Powód", "Pozew przeciw Jurkowej (Taraskowej) o wyderkauf od 20 złp (19 XI 1683)")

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
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part23.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part23.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
