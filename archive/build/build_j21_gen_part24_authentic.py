# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part23.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part24.json", "r", encoding="utf-8") as f:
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

# Skan 576
add_mention("Bractwo Różańca Świętego", "[Instytucja]", "Kraśnik", "Instytucja kościelna / Powód", 576, "Powód", "Zawieszenie sprawy przeciw Jurkowej/Taraskowej i nowy pozew Bractwa (19 XI 1683)")
add_mention("Taraszek", "[Pawłowa]", "Kraśnik (Piasek)", "Pozwana", 576, "Pozwana", "Zawieszenie sprawy do powrotu posesorów z roli", wariant="Jurkowa")
add_mention("Jureka", "Stefan", "Kraśnik (Przedmieście)", "Przedmieszczanin / Powód", 576, "Powód", "Skarga na braci Augustyna i Marcina o podatki i składki z pola ojcowskiego", wariant="Augustinus Jureka [?]")
add_mention("Jureka", "Augustyn", "Kraśnik (Przedmieście)", "Przedmieszczanin / Pozwany (brat)", 576, "Pozwany", "Spór z bratem o podatki zimne i składki")
add_mention("Jureka", "Marcin", "Kraśnik (Przedmieście)", "Przedmieszczanin / Pozwany (brat)", 576, "Pozwany", "Spór z bratem o podatki zimne i składki")

# Skan 577
add_mention("Bractwo Różańca Świętego", "[Instytucja]", "Kraśnik", "Powód", 577, "Powód", "Pozwy przeciw Annie Foxowej i Grzegorzowi Gutskiemu o wyderkauf")
add_mention("Foxowa", "Anna", "Kraśnik", "Sławetna / Wdowa po Grzegorzu Foxie / Pozwana", 577, "Pozwana", "Pozew o 3-letni czynsz wyderkafowy od 50, 20 i 75 złp (19 XI 1683)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Sławetny / Zmarły rajca", 577, "Zmarły", "Wzmiankowany jako zmarły mąż Anny Foxowej")
add_mention("Gutski", "Grzegorz", "Kraśnik", "Sławetny / Ławnik przysięgły / Pozwany", 577, "Pozwany", "Pozew Bractwa Różańca Św. o 3-letni czynsz wyderkafowy od 100 złp")

# Skan 578
add_mention("Gutski", "Grzegorz", "Kraśnik", "Ławnik przysięgły / Pozwany", 578, "Pozwany", "Udzielenie frysztu do niedzieli w sprawie wyderkaufu")
add_mention("Gąsiorek", "Abram", "Kraśnik", "Niewierny / Żyd / Powód", 578, "Powód", "Odłożenie terminu przysięgi w sprawie przeciw W. Kominkowiczowi", wariant="Abraham Gąsiorek")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Uczciwy / Szewc / Pozwany", 578, "Pozwany", "Spór o dług z Żydem Abrahamem Gąsiorkiem", wariant="Kominkowicz")
add_mention("Koczanowski", "Tomasz", "Kraśnik", "Uczciwy / Szewc / Pozwany (Contumax)", 578, "Contumax", "Kontumacja na rzecz Wigdora Herszkowica (3 XII 1683)")
add_mention("Koczanowska", "Anna", "Kraśnik", "Pozwana (małżonka, Contumax)", 578, "Contumax", "Kontumacja z mężem Tomaszem na instancję W. Herszkowica")
add_mention("Wigdor", "Herszko", "Kraśnik", "Niewierny / Żyd / Powód", 578, "Powód", "Uzyskanie kontumacji na Koczanowskich (3 XII 1683)", wariant="Wigdor Herszkowic")
add_mention("Chmarzyński", "Józef", "Kraśnik", "Wielebny Ksiądz (KRL) / Powód", 578, "Powód", "Początek sprawy Konwentu przeciw braciom Wardęgom")

# Skan 579
add_mention("Chmarzyński", "Józef", "Kraśnik", "Ksiądz (KRL) / Powód", 579, "Powód", "Pozew przeciw Jakubowi i Wojciechowi Wardęgom o wyderkauf od 50 złp (3 XII 1683)")
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Uczciwy / Pozwany", 579, "Pozwany", "Spór z Konwentem o czynsz wyderkafowy po ojcu Andrzeju")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Uczciwy / Pozwany (brat)", 579, "Pozwany", "Spór z Konwentem o czynsz wyderkafowy od 50 złp", wariant="Albert Wardęga")
add_mention("Wardęga", "Andrzej", "Kraśnik (Przedmieście)", "Zmarły ojciec", 579, "Zmarły", "Wzmiankowany jako ojciec Jakuba i Wojciecha Wardęgów")

# Skan 580
add_mention("Chmarzyński", "Józef", "Kraśnik", "Ksiądz (KRL) / Powód", 580, "Powód", "Wyrok nakazujący braciom Wardęgom zapłatę czynszów w tydzień")
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Pozwany", 580, "Pozwany", "Skazany na zapłatę wyderkaufu pod rygorem 5 grzywien i więzienia")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Pozwany", 580, "Pozwany", "Skazany z bratem Jakubem na zapłatę czynszów Konwentowi")

# Skan 581
add_mention("Chmarzyński", "Józef", "Kraśnik", "Ksiądz (KRL) / Oblatujący", 581, "Oblatujący", "Oblata dekretu z 15 III 1682 r. przeciw braciom Wardęgom (3 XII 1683)")
add_mention("Chrzczowski", "Jan", "Kraśnik", "Sławetny / Organista / Plenipotent (1682)", 581, "Pełnomocnik (oblata)", "Plenipotent Konwentu w dekrecie z 15 III 1682 r.", wariant="Chrzczonowski [?]")
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 581, "Pozwany (oblata)", "Pozwany w oblatowanym dekrecie z 15 III 1682 r.")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 581, "Pozwany (oblata)", "Pozwany w oblatowanym dekrecie z 15 III 1682 r.")

# Skan 582
add_mention("Wardęga", "Andrzej", "Kraśnik (Przedmieście)", "Zmarły (oblata 1682)", 582, "Zmarły", "Wzmiankowany jako płacący wyderkauf od 50 złp")
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 582, "Pozwany (oblata)", "Przerzucanie winy za wyderkauf na Magierowskiego")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 582, "Pozwany (oblata)", "Wspólna obrona z bratem Jakubem")
add_mention("Magierowski", "[Nieznany]", "Kraśnik", "Wzmiankowany (oblata 1682)", 582, "Wzmiankowany", "Wskazany przez Wardęgów jako rzekomy dłużnik wyderkaufu")
add_mention("Chrzczowski", "Jan", "Kraśnik", "Organista / Plenipotent (1682)", 582, "Pełnomocnik (oblata)", "Replika przeciw wymówkom braci Wardęgów")

# Skan 583
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 583, "Pozwany (oblata)", "Podział długu po ojcu po 25 złp na brata")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 583, "Pozwany (oblata)", "Podział długu po ojcu po 25 złp na brata")
add_mention("Wardęga", "Andrzej", "Kraśnik (Przedmieście)", "Zmarły (oblata 1682)", 583, "Zmarły", "30-letnia tradycja płacenia wyderkaufu Konwentowi")

# Skan 584
add_mention("Wardęga", "Jakub", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 584, "Pozwany (oblata)", "Nakaz płacenia 3 złp 15 gr rocznie z bratem Wojciechem")
add_mention("Wardęga", "Wojciech", "Kraśnik (Przedmieście)", "Pozwany (oblata 1682)", 584, "Pozwany (oblata)", "Nakaz płacenia wyderkaufu Konwentowi")
add_mention("Łogakowski", "Jan", "Kraśnik", "Sławetny / Pisarz przysięgły", 584, "Urzędnik (Pisarz)", "Podpisanie ekstraktu dekretu z 15 III 1682 r.")
add_mention("Chmarzyński", "Józef", "Kraśnik", "Ksiądz (KRL) / Oblatujący", 584, "Oblatujący", "Odbiór oryginału dekretu i kwitacja urzędu")
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 584, "Powódka", "Rozpoczęcie głównej rozprawy przeciw Marcinowi Sitarskiemu", wariant="Lubowiecka")
add_mention("Luboniecki", "Maciej", "Lublin", "Szewc lubelski / Mąż Moniki", 584, "Wzmiankowany (mąż)", "Asystencja przy żonie Monice", wariant="Lubowiecki")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Sławetny / Patron", 584, "Pełnomocnik (Patron)", "Asystencja przy Monice Kościerzance")

# Skan 585
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 585, "Powódka", "Proces przeciw M. Sitarskiemu (16 XII 1683)", wariant="Lubowiecka")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny rajca / Pozwany", 585, "Pozwany", "Replika obronna w sprawie 40 złp i 20 złp przekazanych kościołowi")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Zmarły", 585, "Zmarły", "Przekazanie 20 złp do zakrystii za dzwonienie")
add_mention("Mstowski", "Marcin", "Kraśnik", "Wielebny Ksiądz (KRL) / Zakrystian (1658)", 585, "Wzmiankowany", "Strona dekretu z 1658 r. w sprawie 20 złp dla zakrystii")

# Skan 586
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 586, "Pozwany", "Przedłożenie dekretu z 1659 r. i kontraktu spisanego przez S. Siedonkiewicza")
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 586, "Powódka", "Intromisja i wybór opiekunów P. Dzierżka i G. Foxa", wariant="Lubowiecka")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Zmarły opiekun", 586, "Zmarły", "Dawny opiekun Moniki Kościerzanki")
add_mention("Fox", "Grzegorz", "Kraśnik", "Zmarły opiekun", 586, "Zmarły", "Dawny opiekun i dzierżawca domu Moniki Kościerzanki")
add_mention("Siedonkiewicz", "Stanisław", "Kraśnik", "Sławetny / Ławnik i pisarz przysięgły", 586, "Urzędnik (Pisarz)", "Sporządzenie dawnego kontraktu między stronami", wariant="Siedon...? [?]")

# Skan 587
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 587, "Pozwany", "Żądanie zwrotu 20 złp i kosztów od M. Kościerzanki")
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 587, "Powódka", "Spór o 60 złp i 20 złp przed sądem złożonym", wariant="Lubowiecka")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Zmarły", 587, "Zmarły", "Wzmiankowany w rozliczeniu 60 złp")

# Skan 588
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka", 588, "Powódka", "Uwolnienie Sitarskiego od pozwu o 60 złp", wariant="Lubowiecka")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 588, "Pozwany", "Wygranie sprawy o 60 złp i wykazanie nienależnej zapłaty 20 złp")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Zmarły", 588, "Zmarły", "Dawny nabywca domu powódki")
add_mention("Fox", "Grzegorz", "Kraśnik", "Zmarły", 588, "Zmarły", "Najemca domu z rąk opiekunów powódki")
add_mention("Pasieczka", "Andrzej", "Kraśnik", "Pracowity / Dawny posiadacz domu", 588, "Wzmiankowany", "Przekazanie 20 złp konwentowi przed sprzedażą domu")

# Skan 589
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Powódka / Apelująca", 589, "Apelująca", "Nakaz zwrotu 20 złp i 20 złp kosztów Sitarskiemu; apelacja do D. Zamoyskiej", wariant="Lubowiecka")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 589, "Pozwany", "Zasądzenie zwrotu 20 złp i 20 złp kosztów na rzecz Sitarskiego")
add_mention("Zamoyska", "Dorota z Leszczyńskich", "Kraśnik / Zamość", "Jaśnie Wielmożna Pani Krakowska / Dziedziczka", 589, "Instancja apelacyjna", "Przyjęcie apelacji Moniki Kościerzanki")
add_mention("Wigdor", "Herszko", "Kraśnik", "Żyd / Powód", 589, "Powód", "Egzekucja przeciw Koczanowskim (4 XII 1683)")
add_mention("Koczanowski", "Tomasz", "Kraśnik", "Pozwany", 589, "Pozwany", "Nakaz opieczętowania mieszkania na kaźni")
add_mention("Koczanowska", "Anna", "Kraśnik", "Pozwana", 589, "Pozwana", "Nakaz opieczętowania mieszkania na kaźni")

# Skan 590
add_mention("Wigdor", "Herszko", "Kraśnik", "Żyd / Powód", 590, "Powód", "Opieczętowanie mieszkania Koczanowskich (4 XII 1683)")
add_mention("Koczanowski", "Tomasz", "Kraśnik", "Pozwany (Contumax)", 590, "Contumax", "Wyrok opieczętowania mieszkania")
add_mention("Koczanowska", "Anna", "Kraśnik", "Pozwana (Contumax)", 590, "Contumax", "Wyrok opieczętowania mieszkania")
add_mention("Luboniecki", "Maciej", "Lublin", "Szewc lubelski / Zeznający", 590, "Zeznający", "Reces od apelacji w sprawie z M. Sitarskim (17 XII 1683)", wariant="Lubowiecki")
add_mention("Kościerzanka", "Monika", "Kraśnik / Lublin", "Zeznająca", 590, "Zeznająca", "Odstąpienie od apelacji i obietnica zapłaty 20 złp Sitarskiemu", wariant="Lubowiecka")
add_mention("Sitarski", "Marcin", "Kraśnik", "Wierzyciel", 590, "Wierzyciel", "Uznanie wyroku na rzecz Sitarskiego (17 XII 1683)")

# Skan 591
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Manifestujący", 591, "Manifestujący", "Manifestacja poręczycieli Jana Grudniewicza przeciw M. Pilaszkowicowi (22 XII 1683)")
add_mention("Grudniewic", "Jan", "Kraśnik", "Wzmiankowany", 591, "Wzmiankowany", "Manifestacja jego poręczycieli przed urzędem", wariant="Grudniewicz")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz kraśnicki", 591, "Pozwany w manifeście", "Niestawiennictwo na termin przeciw poręczycielom J. Grudniewicza", wariant="Pilaszkowic")
add_mention("Aleksander", "[Prefekt szpitala]", "Kraśnik", "Uczciwy / Prefekt szpitala św. Ducha", 591, "Protestujący", "Protestacja przeciw Stanisławowi Cestkowicowi o rozbieranie płotów szpitalnych (22 XII 1683)")
add_mention("Cestkowic", "Stanisław", "Kraśnik", "Kuśnierz / Oskarżony", 591, "Oskarżony", "Oskarżony o kradzież drewna i rozbieranie płotów szpitalnych", wariant="Czestkowicz [?]")

# Skan 592
add_mention("Cestkowic", "Stanisław", "Kraśnik", "Oskarżony", 592, "Oskarżony", "Obciążony zeznaniem kowala Jana Ryczewczyka", wariant="Czestkowicz [?]")
add_mention("Ryczewczyk", "Jan", "Kraśnik", "Uczciwy / Kowal (Ferrifaber) / Świadek", 592, "Świadek", "Zeznanie pod przysięgą o kradzieży drewna szpitalnego przez Cestkowica", wariant="Rycerzczyk [?]")
add_mention("Woytek", "Szymon", "Kraśnik", "Wzmiankowany (w dacie)", 592, "Wzmiankowany", "Wzmiankowany przy określeniu czasu zeznania kowala", wariant="Woytek [?]")
add_mention("Plewnikowa", "Katarzyna", "Kraśnik", "Uczciwa / Powódka", 592, "Powódka", "Spór z Sebastianem Dubajem o nawóz (22 XII 1683)")
add_mention("Dubaj", "Sebastian", "Kraśnik", "Uczciwy / Pozwany", 592, "Pozwany", "Spór z Katarzyną Plewnikową o nawóz")

# Skan 593
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator urzędu / Powód", 593, "Powód (Instygator)", "Oskarżenie Stanisława Cestkowicza o napaść na Marka Chaję i gwałt w domu wójta (23 XII 1683)")
add_mention("Chaja", "Marek", "Kraśnik", "Niewierny / Żyd / Delator", 593, "Delator (Poszkodowany)", "Napaść na dom i pobicie przez S. Cestkowicza (23 XII 1683)", wariant="Chaia [?]")
add_mention("Cestkowic", "Stanisław", "Kraśnik", "Kuśnierz (Pellio) / Oskarżony", 593, "Oskarżony", "Pijacka napaść na Żyda M. Chaję i próba uderzenia go w domu wójta", wariant="Czestkowicz [?]")
add_mention("Cestkowicowa", "[Matka Stanisława]", "Kraśnik", "Oskarżona (matka)", 593, "Oskarżona", "Bronienie syna przed uwięzieniem", wariant="Czestkowiczowa [?]")

# Skan 594
add_mention("Cestkowic", "Stanisław", "Kraśnik", "Kuśnierz / Oskarżony", 594, "Oskarżony", "Przyznanie do pijaństwa i ustalenie winy gwałtu na domu wójtowskim", wariant="Czestkowicz [?]")
add_mention("Cestkowicowa", "[Matka Stanisława]", "Kraśnik", "Oskarżona (matka)", 594, "Oskarżona", "Tłumaczenie się matczynym politowaniem", wariant="Czestkowiczowa [?]")
add_mention("Chaja", "Marek", "Kraśnik", "Delator", 594, "Delator", "Wzmiankowany w uzasadnieniu wyroku sądu", wariant="Chaia [?]")

# Skan 595
add_mention("Cestkowic", "Stanisław", "Kraśnik", "Skazany", 595, "Skazany", "Wyrok 100 plag, 4 niedziel więzienia o chlebie i wodzie i zakaz picia gorzałki na rok (23 XII 1683)", wariant="Czestkowicz [?]")
add_mention("Cestkowicowa", "[Matka Stanisława]", "Kraśnik", "Skazana", 595, "Skazana", "Kara 2 grzywien dla instygatora i sług miejskich")
add_mention("Pełka", "Maciej", "Kraśnik (Przedmieście)", "Uczciwy / Powód (1684)", 595, "Powód", "Pozew przeciw Marcinowi Rymarczykowi o sumę po zm. S. Rymarczyku (10 I 1684)")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Uczciwy / Pozwany (1684)", 595, "Pozwany", "Spór z Maciejem Pełką o spadek po bracie Stefanie (10 I 1684)")

# Skan 596
add_mention("Pełka", "Maciej", "Kraśnik (Przedmieście)", "Powód (ojczym)", 596, "Powód", "Żądanie 20 złp na utrzymanie pasierbicy Katarzyny (10 I 1684)")
add_mention("Rymarczykówna", "Katarzyna", "Kraśnik (Przedmieście)", "Małoletnia sierota", 596, "Wzmiankowana", "Córka zm. Stefana Rymarczyka, uprawniona do 20 złp i spadku")
add_mention("Rymarczyk", "Stefan", "Kraśnik (Przedmieście)", "Zmarły ojciec Katarzyny", 596, "Zmarły", "Wzmiankowany jako zmarły brat Marcina Rymarczyka")
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Pozwany (stryj)", 596, "Pozwany", "Obrona majątku sierocego bratanicy Katarzyny; dylacja na inwentarz")

# Skan 597
add_mention("Włoszek", "Maciej", "Wyżnica", "Pracowity / Młynarz / Manifestujący", 597, "Manifestujący", "Gotowość do przysięgi o pszenicę przed podstarościm St. Bielickim (14 I 1684)")
add_mention("Włoszkowa", "Maryna", "Wyżnica", "Pracowita / Małżonka / Manifestująca", 597, "Manifestująca", "Gotowość do przysięgi z mężem Maciejem (14 I 1684)")
add_mention("Włoszek", "Wojciech", "Wyżnica", "Pracowity / Brat / Manifestujący", 597, "Manifestujący", "Gotowość do przysięgi w sprawie o pszenicę (14 I 1684)")
add_mention("Skorowski", "Jakub", "Kraśnik / Zamość", "Szlachetny / Namiestnik pani Zamoyskiej", 597, "Sędzia (Namiestnik)", "Wydanie wcześniejszego dekretu w sprawie Włoszków", wariant="Skorowoski [?]")
add_mention("Zamoyska", "Dorota z Leszczyńskich", "Kraśnik / Zamość", "Kasztelanowa kijowska", 597, "Wzmiankowana", "Wskazana w tytulaturze namiestnika")
add_mention("Bielicki", "Stanisław", "Kraśnik", "Szlachetny / Podstarości kraśnicki", 597, "Strona / Urzędnik", "Strona w sprawie o pszenicę przeciw młynarzom z Wyżnicy", wariant="Belizcki [?]")
add_mention("Pełka", "Maciej", "Kraśnik (Przedmieście)", "Manifestujący", 597, "Manifestujący", "Manifestacja de diligentia z 19 I 1684 r.")

# Skan 598
add_mention("Szotkowa", "Maryna", "Kraśnik (Przedmieście)", "Uczciwa / Protestująca (matka)", 598, "Protestująca (Powódka)", "Kryminalna protestacja przeciw Jakubowi Łysowi o skatowanie 15-letniego syna Jakuba")
add_mention("Szotek", "Wojciech", "Kraśnik (Przedmieście)", "Asystujący (2. mąż)", 598, "Wzmiankowany (mąż)", "Asystencja przy protestacji żony Maryny")
add_mention("Ćwika", "Augustyn", "Kraśnik", "Krewny Maryny Szotkowej", 598, "Wzmiankowany (krewny)", "Asystencja przy protestacji kryminalnej")
add_mention("Łys", "Jakub", "Kraśnik (Przedmieście)", "Uczciwy / Oskarżony o zabójstwo", 598, "Oskarżony", "Oskarżony o okrutne pobicie czeladnika Jakuba siekierą, obuchem i kijem")
add_mention("Gruszka", "Jakub", "Kraśnik (Przedmieście)", "15-letni czeladnik / Ofiara", 598, "Ofiara", "Skatowany przez swego pana Jakuba Łysa (utrata mowy, stan agonalny)")

# Skan 599
add_mention("Szotkowa", "Maryna", "Kraśnik (Przedmieście)", "Powódka (matka)", 599, "Powódka", "Żądanie powtórnej obdukcji i uwięzienia J. Łysa (3 XI 1684)")
add_mention("Łys", "Jakub", "Kraśnik (Przedmieście)", "Oskarżony", 599, "Oskarżony", "Skazany na sekwestrację w więzieniu po obdukcji rannego chłopca")
add_mention("Gruszka", "Jakub", "Kraśnik (Przedmieście)", "Czeladnik / Ofiara", 599, "Ofiara", "Obdukcja śmiertelnej rany głowy i złamania krzyża")
add_mention("Słomkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci / Rajca / Deputat", 599, "Deputat (Obdukcja)", "Oględziny ran pobitego Jakuba Gruszki (3 XI 1684)")
add_mention("Balusik", "Sebastian", "Kraśnik", "Sławetny / Ławnik przysięgły / Deputat", 599, "Deputat (Obdukcja)", "Oględziny ran pobitego Jakuba Gruszki (3 XI 1684)", wariant="Batusik, Batusiowic [?]")

# Skan 600
add_mention("Łys", "Jakub", "Kraśnik (Przedmieście)", "Skazany na śmierć", 600, "Skazany", "Uznany za zabójcę po śmierci czeladnika 5. dnia; odesłanie do aprobaty Państwa")
add_mention("Gruszka", "Jakub", "Kraśnik (Przedmieście)", "Zamordowany czeladnik", 600, "Ofiara (Zmarły)", "Zgon piątego dnia wskutek odniesionych ran")
add_mention("Szotkowa", "Maryna", "Kraśnik (Przedmieście)", "Powódka (matka)", 600, "Powódka", "Uzyskanie wyroku śmierci na zabójcę syna")
add_mention("Kościński", "Szymon", "Kraśnik", "Pisarz przysięgły", 600, "Urzędnik (Pisarz)", "Podpisanie ekstraktu wyroku śmierci w sprawie Jakuba Łysa")

# Skan 601
add_mention("Łys", "Jakub", "Kraśnik (Przedmieście)", "Skazany na ścięcie", 601, "Skazany", "Ostateczny wyrok ścięcia mieczem do wykonania w tym tygodniu")
add_mention("Gruszka", "Jakub", "Kraśnik (Przedmieście)", "Zamordowany czeladnik", 601, "Ofiara (Zmarły)", "Zasądzenie 5-letniej zasługi po zmarłym")
add_mention("Szotkowa", "Maryna", "Kraśnik (Przedmieście)", "Powódka (matka)", 601, "Powódka", "Przyznanie 5-letniej zasługi po zamordowanym synu")

# Skan 602
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Skarżący (1685)", 602, "Strona", "Wznowienie sporu z S. Nawrockim o świnię (26 złp), konia (15 złp) i konie na polu (120 złp)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Pozwany (1685)", 602, "Strona", "Obrona w sprawie wznowionej przez J. Wardęgę w 1685 r.")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 602, "Wzmiankowany", "Wzmiankowane dawne dekrety pana Młodowskiego")

# Skan 603
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Powód (1685)", 603, "Powód", "Ponowienie procesu przeciw J. Wardędze przed sądem złożonym (12 V 1685)")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany (1685)", 603, "Pozwany", "Powołanie się na dawny dekret i kompromis (12 V 1685)")
add_mention("Dudkowic", "[Nieznany]", "Kraśnik", "Egzaktor", 603, "Świadek (Egzaktor)", "Relacja egzaktora o zaległych składkach J. Wardęgi")

# Skan 604
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód (1685)", 604, "Powód", "Oczyszczenie z zarzutu zaboru koni (zabrali je żołnierze Ordynata)")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany (1685)", 604, "Pozwany", "Udowodnienie zaległości 8 złp składek i ucieczki do Dzierzkowic")
add_mention("Troyczak", "Krzysztof", "Kraśnik (Przedmieście)", "Wójt przedmiejski / Relator", 604, "Świadek (Wójt przedmiejski)", "Relacja o taksacji świni i składkach Wardęgi (12 V 1685)", wariant="Troycak")
add_mention("Maciej", "Paweł", "Kraśnik (Przedmieście)", "Wójt przedmiejski / Relator", 604, "Świadek (Wójt przedmiejski)", "Relacja o taksacji świni i składkach Wardęgi (12 V 1685)")
add_mention("Matyjasz", "[Wójt przedmiejski]", "Kraśnik (Przedmieście)", "Wójt przedmiejski / Relator", 604, "Świadek (Wójt przedmiejski)", "Relacja o składkach Wardęgi (12 V 1685)")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sławetny / Rajca / Relator", 604, "Świadek (Rajca)", "Relacja o proteście Nawrockiego przeciw kompromisowi (12 V 1685)", wariant="Pilaszkowic")
add_mention("Słomkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci / Relator", 604, "Świadek (Podwójci)", "Relacja o odrzuceniu kompromisu (12 V 1685)")

# Skan 605
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany (1685)", 605, "Pozwany", "Wyrok z 12 V 1685 r. nakazujący zwrot 26 złp, 15 złp i 70 złp Nawrockiemu")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód (1685)", 605, "Powód", "Wygranie procesu z J. Wardęgą (12 V 1685)")
add_mention("Zaleski", "Wojciech", "Kraśnik", "Wzmiankowany", 605, "Wzmiankowany", "Wzmiankowany w kontekście dawnych sporów z Wardęgą", wariant="Zatorski [?]")
add_mention("Młodowski", "Jan", "Kraśnik", "Wójt kraśnicki", 605, "Wzmiankowany", "Skasowanie naganionego sądu pana Młodowskiego")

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

with open("gen_data_j21_part24.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part24.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
