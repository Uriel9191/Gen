# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part17.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part18.json", "r", encoding="utf-8") as f:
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

# === PARTIA 18 (skany 426-450) ===

# Skan 426
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Sławetny / Ławnik / Powód", 426, "Powód", "Sprawa przeciw Janowi Ryczkowskiemu o plac pusty", wariant="Balcerowic")
add_mention("Ryczkowski", "Jan", "Kraśnik", "Pozwany", 426, "Pozwany", "Sprawa o plac pusty z Sobestianem Balcerowicem", wariant="Ryckowski [?], Jabłoński [?]")
add_mention("Zaydowa", "[Wdowa]", "Kraśnik", "Uczciwa / Przysięgająca", 426, "Przysięgająca", "Przysięga o niewinność 28 złp")
add_mention("Peonik", "Maciej", "Kraśnik (Podlesie)", "Manifestujący", 426, "Manifestujący", "Nagłówek manifestacji (fracta)")
add_mention("Kominkowicowa", "Zofia", "Kraśnik", "Uczciwa / Protestująca", 426, "Protestująca", "Protestacja przeciw Marcinowi Sitarskiemu o plac po bracie")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Mąż Zofii", 426, "Wzmiankowany (małżonek)", "Mąż Zofii Kominkowicowej")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 426, "Pozwany", "Protestacja Zofii Kominkowicowej o plac pod kamienicą")
add_mention("Różyński", "Paweł", "Kraśnik", "Uczciwy / Protestujący", 426, "Protestujący", "Protestacja przeciw młynarzowi Wojciechowi Łacie o owies", wariant="Roziński")
add_mention("Lata", "Wojciech", "Kraśnik", "Młynarz / Pozwany", 426, "Pozwany", "Spór z Pawłem Różyńskim o owies", wariant="Łata")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Powód", 426, "Powód", "Sprawa przeciw Jakubowi Liskowi")
add_mention("Lisek", "Jakub", "Kraśnik", "Pozwany", 426, "Pozwany", "Sprawa z Wojciechem Piaseckim")

# Skan 427
add_mention("Kominkowicowa", "Zofia", "Kraśnik", "Uczciwa / Powódka", 427, "Powódka", "Skarga przeciw Marcinowi Sitarskiemu o plac po Bełżeckim")
add_mention("Solecki", "Szymon", "Kraśnik", "Asystujący", 427, "Asystujący", "Asystencja przy skardze Zofii Kominkowicowej")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 427, "Pozwany", "Spór o plac w rynku po Bełżeckim")
add_mention("Bełżecki", "[Nieznany]", "Kraśnik", "Zmarły właściciel placu", 427, "Wzmiankowany (zmarły)", "Po nim plac w rynku kraśnickim", wariant="Bielski [?]")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Uczciwy / Submittent", 427, "Submittent", "Submisja na 30 złp dla Wojciecha Tuszyńskiego", wariant="Macek")
add_mention("Mularzowa", "Marianna", "Kraśnik", "Małżonka Mikołaja / Submittentka", 427, "Submittentka", "Submisja z mężem na 30 złp dla Tuszyńskiego")
add_mention("Tuszyński", "Wojciech", "Kraśnik", "Wierzyciel", 427, "Wierzyciel", "Komplanacja rodzinna z Mikołajem Mularzem (30 złp)")
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Rajca / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")
add_mention("Chmarowic", "Paweł", "Kraśnik", "Rajca / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")
add_mention("Klonowski", "Paweł", "Kraśnik", "Ławnik / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Ławnik / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Ławnik / Rozjemca", 427, "Rozjemca / Przyjaciel", "Obecny przy komplanacji Mularza i Tuszyńskiego")

# Skan 428
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy Mieszczanin / Protestujący / Powód", 428, "Protestujący / Powód", "Protestacja przeciw Stanisławowi Cieszkowicowi o zniewagi")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Pozwany", 428, "Pozwany", "Znieważenie Bartłomieja Grudniewica w gospodzie")
add_mention("Grudniewic", "Jan", "Kraśnik", "Protestujący", 428, "Protestujący", "Protestacja przeciw Maciejowi Pielaszkiewiczowi o uwięzienie")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany", 428, "Pozwany", "Spór z Janem Grudniewicem o dług w Tarnogrodzie")
add_mention("Dankiewic", "Maciej", "Opole", "Wzmiankowany", 428, "Wzmiankowany", "Dług od Furmana w Tarnogrodzie")
add_mention("Winiarkowicowa", "Alchomona", "Kraśnik", "Sławetna Wdowa / Powódka", 428, "Powódka", "Sprawa przeciw Wojciechowi Kanaszkowicowi o 8 złp 20 gr", wariant="Alchomona [?]")
add_mention("Kanaszkowic", "Wojciech", "Kraśnik", "Sławetny / Pozwany", 428, "Pozwany", "Nakaz oddania 8 złp 20 gr Winiarkowicowej")
add_mention("Kauberski", "Stanisław", "Kraśnik", "Uczciwy / Pozwany", 428, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Wigdora o 11 złp 24 gr", wariant="Kaubecki [?]")
add_mention("Wigdor", "Wigdor", "Kraśnik", "Niewierny Żyd / Instygator", 428, "Instygator", "Kontumacja Stanisława Kauberskiego o 11 złp 24 gr")
add_mention("Srebrnicki", "Jan", "Kraśnik", "Sługa wójtowski (Woźny)", 428, "Woźny", "Relacja o pozwaniu Stanisława Kauberskiego")

# Skan 429
add_mention("Solecki", "Szymon", "Kraśnik", "Powód (w imieniu rodzica)", 429, "Powód", "Sprawa przeciw Marcinowi Sitarskiemu o plac z kamienicą")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 429, "Pozwany", "Spór z Szymonem Soleckim o plac")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Submittent", 429, "Submittent", "Submisja na oddanie wyderkafu szpitalowi św. Ducha")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik Przysięgły / Submittent", 429, "Submittent", "Submisja na oddanie wyderkafu")
add_mention("Dańkowa", "Jadwiga", "Kraśnik", "Instygatorka", 429, "Instygatorka", "Zeznania świadków o braciach Szafrankach z Modliborzyc", wariant="Deukowa [?]")
add_mention("Starobrat", "Marcin", "Kraśnik", "Uczciwy / Świadek", 429, "Świadek (1)", "Zeznanie o szwagrze Tomaszu Szafranku i 15 złp ze stodoły", wariant="Starybrat")
add_mention("Szafranek", "Tomasz", "Kraśnik / Modliborzyce", "Zmarły", 429, "Wzmiankowany (zmarły)", "Rodem z Modliborzyc, brat Macieja Szafranka")
add_mention("Szafranek", "Maciej", "Kraśnik / Modliborzyce", "Wzmiankowany", 429, "Wzmiankowany", "Rodem z Modliborzyc, otrzymał 15 złp ze stodoły")
add_mention("Swietec", "Kasper", "Kraśnik", "Uczciwy / Świadek", 429, "Świadek (2)", "Potwierdzenie zeznania o braciach Szafrankach z Modliborzyc")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 429, "Świadek (3)", "Zeznanie o 15 złp i krowie Macieja Szafranka")
add_mention("Kłopotek", "Tomasz", "Kraśnik", "Pozwany (Submittent)", 429, "Pozwany (Submittent)", "Submisja na 14 złp dla szpitala")
add_mention("Cwieczek", "Stefan", "Kraśnik", "Pozwany", 429, "Pozwany", "Sprawa z prowizorem szpitala o 14 złp")

# Skan 430
add_mention("Wigdor", "Wigdor", "Kraśnik", "Niewierny Żyd / Powód", 430, "Powód", "Sprawa przeciw Stanisławowi Kaczorowskiemu o zastaw")
add_mention("Kaczorowski", "Stanisław", "Kraśnik", "Pozwany", 430, "Pozwany", "Nakaz wykupu zastawu od Żyda Wigdora")
add_mention("Solecki", "Szymon", "Kraśnik", "Powód / Instygator", 430, "Powód / Instygator", "Spór z Marcinem Sitarskim (dylacja i relacja ławnika)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 430, "Pozwany", "Zelżenie ławnika Balcerowica i Szymona Soleckiego")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Powód", 430, "Powód", "Ugoda z Janem Ryckiem o 1 złp i pobicie w ogrodzie")
add_mention("Rycek", "Jan", "Kraśnik", "Kowal / Pozwany", 430, "Pozwany", "Ugoda z Wojciechem Chudzikiem (15 gr)")
add_mention("Grudzień", "Bartłomiej", "Kraśnik", "Uczciwy / Powód", 430, "Powód", "Wyrok przeciw Stanisławowi Cieszkowicowi o zniewagę")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Pozwany (Skazany)", 430, "Pozwany (Skazany)", "Skazany na karę do woli Bartłomieja Grudnia")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Przysięgły Kraśnicki", 430, "Ławnik relacjonujący", "Relacja o zelżeniu przez Marcina Sitarskiego", wariant="Balcerowic")

# Skan 431
add_mention("Srebrnicki", "Jan", "Kraśnik", "Woźny", 431, "Woźny", "Relacja o areszcie na ogrodzie i placu Bełżyckim")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Powód", 431, "Powód", "Sprawa przeciw Stanisławowi Cieszkowicowi")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Pozwany", 431, "Pozwany", "Termin zawity w sprawie Grudniewica")
add_mention("Majowska", "Elżbieta", "Kraśnik", "Powódka", 431, "Powódka", "Wyrok o podział kwatery roli po Tomaszu Szafranku")
add_mention("Majowski", "Wojciech", "Kraśnik", "Mąż Elżbiety", 431, "Wzmiankowany (małżonek)", "Mąż Elżbiety Majowskiej")
add_mention("Dębik", "Stanisław", "Kraśnik", "Współpowód", 431, "Współpowód", "Otrzymał 8 złp kosztów w sprawie Szafranków")
add_mention("Dębikowa", "Jadwiga", "Kraśnik", "Współpowódka", 431, "Współpowódka", "Współstrona w sprawie kwatery roli")
add_mention("Szafranek", "Maciej", "Kraśnik", "Pozwany", 431, "Pozwany", "Podział kwatery roli z siostrą Elżbietą Majowską", wariant="Mroczek")
add_mention("Szafranek", "Tomasz", "Kraśnik", "Zmarły ojciec", 431, "Wzmiankowany (zmarły)", "Po nim kwatera roli")
add_mention("Kominkowicowa", "Zofia", "Kraśnik", "Uczciwa / Powódka", 431, "Powódka", "Sprawa z Marcinem Sitarskim")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pan / Pozwany", 431, "Pozwany", "Dylacja na ewiktorów")
add_mention("Kielianek", "Jan", "Kraśnik", "Powód", 431, "Powód", "Spór z Grzegorzem Siadzikiem o szacunek ćwierci roli (100 złp)")
add_mention("Kieliankowa", "Katarzyna", "Kraśnik", "Powódka (małżonka)", 431, "Powódka", "Współpowódka z mężem Janem Kieliankiem")
add_mention("Siadzik", "Grzegorz", "Kraśnik", "Pozwany", 431, "Pozwany", "Spór z Kieliankami o szacunek roli")
add_mention("Stadnicki", "Marcin", "Kraśnik", "Taksator", 431, "Taksator (w r. 1679)", "Oszacował rolę na 100 złp")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Taksator", 431, "Taksator (w r. 1679)", "Oszacował rolę na 100 złp")
add_mention("Szafranek", "Wawrzyniec", "Kraśnik", "Taksator", 431, "Taksator (w r. 1679)", "Oszacował rolę na 100 złp")

# Skan 432
add_mention("Kielianek", "Jan", "Kraśnik", "Powód", 432, "Powód (dok.)", "Wyrok przyznający 20 złp 5 gr od Grzegorza Siadzika")
add_mention("Siadzik", "Grzegorz", "Kraśnik", "Pozwany (Skazany)", 432, "Pozwany (Skazany)", "Nakaz zapłaty 20 złp 5 gr Kieliankowi i 12 złp na kościół")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Uczciwa / Mocodawczyni", 432, "Mocodawczyni", "Udzielenie pełnomocnictwa Tomaszowi Jajczykowi", wariant="Smolówna, Smółkówna, Smokówna")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Pełnomocnik", 432, "Pełnomocnik", "Pełnomocnik Marianny Kowalikówny przeciw Andrzejowi Kowalikowi")
add_mention("Kowalik", "Andrzej", "Kraśnik", "Pozwany", 432, "Pozwany", "Spór z bratanicą Marianną o kwaterę roli")
add_mention("Koczuła", "Jan", "Budzyń", "Pracowity / Świadek", 432, "Świadek", "Zeznanie o kupnie kwatery roli przez Wojciecha Kowalika za 15–20 złp")
add_mention("Kowalik", "Wojciech", "Kraśnik", "Zmarły ojciec Andrzeja", 432, "Wzmiankowany (zmarły)", "Kupił kwaterę roli od brata Grzegorza")
add_mention("Kowalik", "Grzegorz", "Kraśnik", "Zmarły", 432, "Wzmiankowany (zmarły)", "Sprzedał kwaterę roli bratu Wojciechowi")
add_mention("Piasecki", "Wojciech", "Kraśnik", "Powód", 432, "Powód", "Komplanacja z Jakubem Liskiem (9 IV 1683)")
add_mention("Lisek", "Jakub", "Kraśnik", "Pozwany", 432, "Pozwany", "Komplanacja z Wojciechem Piaseckim")

# Skan 433
add_mention("Solecki", "Szymon", "Kraśnik", "Uczciwy / Nabywca", 433, "Cesjonariusz", "Ustąpienie placu na 100 złp przez Konwent Kraśnicki")
add_mention("Tuszyński", "Wojciech", "Kraśnik", "Uczciwy / Kwitujący", 433, "Kwitujący", "Kwitacja Mikołaja Mularza i Marianny z sumy 60 złp")
add_mention("Tuszyński", "Mikołaj", "Kraśnik", "Zmarły ojciec Wojciecha", 433, "Wzmiankowany (zmarły)", "Ojciec Wojciecha Tuszyńskiego")
add_mention("Mularz", "Mikołaj", "Kraśnik", "Uczciwy / Kwitowany", 433, "Kwitowany", "Spłata 60 złp Wojciechowi Tuszyńskiemu")
add_mention("Mularzowa", "Marianna", "Kraśnik", "Kwitowana (małżonka)", 433, "Kwitowana", "Współkwitowana przez Wojciecha Tuszyńskiego")

# Skan 434
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Pełnomocnik", 434, "Pełnomocnik", "Spór w imieniu Marianny Kowalikówny przeciw Andrzejowi Kowalikowi")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Mocodawczyni", 434, "Mocodawczyni", "Spór o kwaterę roli po ojcu", wariant="Smolówna, Smółkówna")
add_mention("Kowalik", "Andrzej", "Kraśnik", "Pozwany", 434, "Pozwany", "Spór o kwaterę roli (dylacja 4 tygodnie)")
add_mention("Siadzik", "Stanisław", "Kraśnik (Zarzecze)", "Powód / Pozwany", 434, "Powód / Pozwany", "Spór z Andrzejem Jasiewicem; spór z Maciejem Szafrankiem")
add_mention("Jasiewic", "Andrzej", "Kraśnik", "Pozwany", 434, "Pozwany", "Spór ze Stanisławem Siadzikiem o kwaterę roli", wariant="Jasiowic [?]")
add_mention("Szafranek", "Maciej", "Kraśnik", "Powód", 434, "Powód", "Sprawa przeciw Stanisławowi Siadzikowi")
add_mention("Złobek", "Adam", "Kraśnik", "Powód", 434, "Powód", "Sprawa przeciw Krzysztofowi Przyłubie", wariant="Złebik")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Opiekun Kudrelików / Pozwany", 434, "Pozwany (Opiekun)", "Sprawa z Adamem Złobkiem", wariant="Przybył")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Powód", 434, "Powód", "Sprawa przeciw Stanisławowi Cieszkowicowi")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Pozwany", 434, "Pozwany", "Nakaz przysięgi po Niedzieli Przewodniej")

# Skan 435
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt i Sędzia Ordynaryjny Kraśnicki", 435, "Wójt Kraśnicki", "Limitatio Causarum na Święta Wielkanocne 1683 r.")

# Skan 436
add_mention("Solecki", "Szymon", "Kraśnik", "Uczciwy / Powód", 436, "Powód", "Wyrok kontumacyjny przeciw Marcinowi Sitarskiemu o plac")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca (Consul Antiquus) / Pozwany", 436, "Pozwany (Skazany / Infamis)", "Przegrana kontumacyjna placu i ogłoszenie infamii")
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Kwitująca", 436, "Kwitująca", "Kwitacja stryja Andrzeja Kowalika (4 VI 1683)", wariant="Smokówna")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Opiekun", 436, "Opiekun / Asystujący", "Asystencja przy kwitacji Marianny Kowalikówny")
add_mention("Kowalik", "Andrzej", "Kraśnik", "Stryj / Kwitowany", 436, "Kwitowany", "Kwitowany przez bratanicę Mariannę")

# Skan 437
add_mention("Kowalikówna", "Maryna", "Kraśnik", "Kwitująca", 437, "Kwitująca (dok.)", "Kwitacja stryja z 6 złp za połowę kwatery roli", wariant="Smokówna")
add_mention("Kowalik", "Andrzej", "Kraśnik", "Przedmieszczanin Kraśnicki / Kwitowany", 437, "Kwitowany (dok.)", "Kwitowany z 6 złp")
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Uczciwa / Powódka", 437, "Powódka", "Proces przeciw Marcinowi Sitarskiemu przed połączonym sądem (11 VI 1683)")
add_mention("Luboniecki", "Maciej", "Lublin", "Sławetny Szewc / Mąż Moniki", 437, "Wzmiankowany (małżonek)", "Mąż powódki Moniki Kościerzanki", wariant="Lubowiecki")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Sławetny / Pełnomocnik", 437, "Pełnomocnik", "Pełnomocnik Moniki Kościerzanki przeciw Marcinowi Sitarskiemu")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca / Pozwany", 437, "Pozwany", "Proces z Moniką Kościerzanką przed połączonym sądem")

# Skan 438
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Powódka", 438, "Powódka", "Spór o 40 złp z Marcinem Sitarskim")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca / Pozwany", 438, "Pozwany", "Obrona w sprawie 40 złp i rozliczeń z Dzierżkiem")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Pełnomocnik", 438, "Pełnomocnik", "Replika w imieniu Moniki Kościerzanki")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Kupiec", 438, "Wzmiankowany", "Nabywca placu i domu za 100 złp")

# Skan 439
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Powódka", 439, "Powódka (Skazana na przysięgę)", "Dekret nakazujący przysięgę co do odebrania tylko 20 złp z 40 złp")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca / Pozwany", 439, "Pozwany", "Nakaz zwrotu 20 złp po przysiędze Kościerzanki")
add_mention("Dzierżek", "Paweł", "Kraśnik", "Sławetny (zmarły)", 439, "Wzmiankowany (zmarły)", "Kupił dom i plac za 100 złp")
add_mention("Dzierżek", "Piotr", "Kraśnik", "Sławetny (zmarły)", 439, "Wzmiankowany (zmarły)", "Odesłanie do jego sukcesorów w sprawie reszty 60 złp")

# Skan 440
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Uczciwa / Powódka", 440, "Powódka (Przysięgająca)", "Stawienie się z mężem do przysięgi (2 VI 1684 [1683?])")
add_mention("Luboniecki", "Maciej", "Lublin", "Sławetny Szewc / Mąż Moniki", 440, "Asystujący (małżonek)", "Obecny przy przysiędze żony", wariant="Lubowiecki")
add_mention("Dzierżek", "Piotr", "Kraśnik", "Zmarły", 440, "Wzmiankowany (zmarły)", "Sukcesorowie Piotra Dzierżka w sprawie reszty 60 złp")

# Skan 441
add_mention("Kościerzanka", "Monika", "Lublin / Kraśnik", "Powódka / Kwitująca", 441, "Przysięgająca / Kwitująca", "Złożenie przysięgi przed krucyfiksem i pokwitowanie Sitarskiego z 40 złp")
add_mention("Luboniecki", "Maciej", "Lublin", "Szewc / Mąż Moniki", 441, "Asystujący (małżonek)", "Obecny przy przysiędze i kwitacji", wariant="Lubowiecki")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Sławetny / Pełnomocnik", 441, "Pełnomocnik", "Asystencja przy przysiędze i kwitacji Moniki Kościerzanki")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca / Pozwany / Kwitowany", 441, "Pozwany / Kwitowany", "Wypłata 20 złp i uzyskanie kwitacji z 40 złp")

# Skan 442
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny Rajca / Pozwany", 442, "Pozwany (Uwolniony z infamii)", "Skasowanie procesu kontumacyjnego i infamii z 21 VI 1683 r.")
add_mention("Solecki", "Szymon", "Kraśnik", "Powód", 442, "Powód", "Skasowanie procesu kontumacyjnego z powodu braku pełnomocnictwa matki")
add_mention("Bełżecki", "[Nieznany]", "Kraśnik", "Sławetny (zmarły)", 442, "Wzmiankowany (zmarły)", "Spór o plac po Bełżeckim")

# Skan 443
add_mention("Solecki", "Szymon", "Kraśnik", "Powód", 443, "Powód (dok.)", "Nakaz uzyskania plenipotencji od matki")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 443, "Pozwany (dok.)", "Dokończenie dekretu z 21 VI 1683 r.")
add_mention("Sówka", "Paweł", "Kraśnik", "Uczciwy / Syn Wojciecha / Powód", 443, "Powód", "Spór przeciw Stanisławowi Kowalikowi o ogród (6 złp) i łąkę")
add_mention("Sówkówna", "Maryna", "Kraśnik", "Córka Wojciecha / Powódka", 443, "Powódka", "Współpowódka z bratem Pawłem Sówką")
add_mention("Sówka", "Wojciech", "Kraśnik", "Uczciwy (zmarły ojciec)", 443, "Wzmiankowany (zmarły)", "Zastawił ogród w 6 złp Stanisławowi Kowalikowi")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Przedmieszczanin / Opiekun", 443, "Opiekun dzieci Sówki", "Wyznaczony do złożenia przysięgi w sprawie zastawu")
add_mention("Kowalik", "Stanisław", "Kraśnik", "Przedmieszczanin / Pozwany", 443, "Pozwany", "Spór z sukcesorami Sówki o ogród i łąkę")

# Skan 444
add_mention("Sówka", "Paweł", "Kraśnik", "Powód", 444, "Powód (dok.)", "Dokończenie dekretu z Kowalikiem")
add_mention("Kowalik", "Stanisław", "Kraśnik", "Pozwany", 444, "Pozwany (dok.)", "Dokończenie dekretu z Sówkami")
add_mention("Tokarczyk", "Szymon", "Kraśnik (Przedmieście)", "Uczciwy Przedmieszczanin / Powód", 444, "Powód", "Skarga przeciw Szymonowi Starybratowi o kradzież koła wozowego")
add_mention("Starybrat", "Szymon", "Kraśnik", "Pozwany / Sprawca", 444, "Pozwany / Sprawca", "Oskarżony o kradzież koła wozowego i żelaz płużnych", wariant="Starobrat")
add_mention("Biernatek", "Maciej", "Kraśnik (Przedmieście)", "Uczciwy Przedmieszczanin / Powód", 444, "Powód (dołączony)", "Skarga o kradzież żelaz płużnych tej samej nocy", wariant="Bernatek")

# Skan 445
add_mention("Tokarczyk", "Szymon", "Kraśnik (Przedmieście)", "Powód", 445, "Powód", "Wyrok nakazujący zwrot koła i przeprosiny")
add_mention("Starybrat", "Szymon", "Kraśnik", "Pozwany / Skazany", 445, "Pozwany / Skazany", "Skazany na tydzień gąsiora na Ratuszu do południa i 6 złp dla Bernatka", wariant="Starobrat")
add_mention("Biernatek", "Maciej", "Kraśnik (Przedmieście)", "Powód", 445, "Powód", "Zasądzono mu 6 złp za skradzione żelaza płużne", wariant="Bernatek")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Opiekun dzieci Sówki", 445, "Przysięgający (Opiekun)", "Stawienie się 25 VI 1683 r. w sprawie Sówków")
add_mention("Sówka", "Wojciech", "Kraśnik", "Uczciwy (zmarły)", 445, "Wzmiankowany (zmarły)", "Ojciec dzieci pod opieką Tomasza Jajczyka")

# Skan 446
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Opiekun", 446, "Opiekun", "Okazanie testamentu Wojciecha Sówki (zastaw 5 złp 12 gr)")
add_mention("Sówka", "Wojciech", "Kraśnik", "Przedmieszczanin (zmarły)", 446, "Wzmiankowany (zmarły)", "Jego testament określił zastaw na 5 złp 12 gr")
add_mention("Kowalik", "Stanisław", "Kraśnik", "Uczciwy Przedmieszczanin / Pozwany", 446, "Pozwany", "Nakaz zwrotu ogrodu sukcesorom Sówki za 5 złp 12 gr")
add_mention("Herszkowic", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 446, "Powód", "Sprawa przeciw Wojciechowi Kogayowi o wydanie rzeźnika Stanisława Studzica", wariant="Hertzkowicz [?]")
add_mention("Kogay", "Wojciech", "Kraśnik", "Sławetny / Pozwany", 446, "Pozwany", "Sprawa z Żydem Herszkowicem o rzeźnika Studzica")
add_mention("Studzic", "Stanisław", "Kraśnik", "Rzeźnik", 446, "Wzmiankowany (dłużnik)", "Posiada jatkę rzeźniczą w Kraśniku")
add_mention("Grymuza", "Jan", "Kraśnik", "Sławetny Ławnik", 446, "Świadek powołany", "Powołany przez Kogaya w sprawie osiadłości Studzica")
add_mention("Kanaszkowic", "Wojciech", "Kraśnik", "Sławetny Ławnik", 446, "Świadek powołany", "Powołany przez Kogaya w sprawie osiadłości Studzica")

# Skan 447
add_mention("Herszkowic", "[Żyd]", "Kraśnik", "Żyd / Powód", 447, "Powód", "Uzyskanie aresztu na jatce rzeźniczej Stanisława Studzica")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany (Uwolniony)", 447, "Pozwany (Uwolniony)", "Uwolniony przez sąd od odpowiedzialności za Studzica")
add_mention("Studzic", "Stanisław", "Kraśnik", "Rzeźnik (osiadły)", 447, "Objęty aresztem (jatka)", "Jatka rzeźnicza warta 50 złp zajęta aresztem")
add_mention("Studzic", "Andrzej", "Kraśnik / Zamość", "Brat Stanisława", 447, "Wzmiankowany", "Wyjechał z Kraśnika do Zamościa")

# Skan 448
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Uczciwy Przedmieszczanin / Powód", 448, "Powód", "Sprawa przeciw Janowi Tokarczykowi o 3 stajania roli (12 złp)")
add_mention("Tokarczyk", "Jan", "Kraśnik (Przedmieście)", "Przedmieszczanin / Pozwany", 448, "Pozwany", "Zastawił rolę Rymarczykowi i sprzedał Wojtalikowi za 10 złp")
add_mention("Wojtalik", "Jan", "Kraśnik (Przedmieście)", "Przedmieszczanin / Nabywca", 448, "Uczestnik / Nabywca", "Kupił rolę od Jana Tokarczyka za 10 złp")

# Skan 449
add_mention("Rymarczyk", "Marcin", "Kraśnik (Przedmieście)", "Powód", 449, "Powód", "Wyrok przyznający zbiory i 10 złp w 1684 r.")
add_mention("Tokarczyk", "Jan", "Kraśnik (Przedmieście)", "Pozwany", 449, "Pozwany", "Dokończenie dekretu z Rymarczykiem i Wojtalikiem")
add_mention("Wojtalik", "Jan", "Kraśnik (Przedmieście)", "Nabywca", 449, "Uczestnik", "Nakaz oddania 10 złp Rymarczykowi w 1684 r.")
add_mention("Skokowska", "Elżbieta", "Opole [?]", "Uczciwa Wdowa / Powódka", 449, "Powódka", "Proces o czary przeciw małżonkom Diakom w Opolu")
add_mention("Skokowski", "Andrzej", "Opole [?]", "Szlachetny (zmarły)", 449, "Wzmiankowany (ofiara)", "Według oskarżenia zgładzony czarami przez Diaków")
add_mention("Diak", "Szymon", "Opole", "Obwiniony", 449, "Obwiniony (Inculpatus)", "Oskarżony z żoną Zofią o czary przed sądem opolskim")
add_mention("Diakowa", "Zofia", "Opole", "Obwiniona", 449, "Obwiniona (Inculpata)", "Oskarżona z mężem o zgładzenie Andrzeja Skokowskiego czarami")

# Skan 450
add_mention("Skokowska", "Elżbieta", "Opole [?]", "Powódka", 450, "Powódka", "Uzyskanie wyroku śmierci na Diaków w sądzie opolskim")
add_mention("Diakowa", "Zofia", "Opole", "Obwiniona / Skazana na spalenie", 450, "Skazana na spalenie żywcem", "Wytrzymała tortury, próba samobójstwa nożem, skazana na stos")
add_mention("Diak", "Szymon", "Opole", "Obwiniony / Skazany na ścięcie", 450, "Skazany na ścięcie mieczem", "Skazany za pomoc żonie w czarach; apelacja do kasztelana Borkowskiego")
add_mention("Borkowski", "Stanisław Dunin", "Kraśnik / Połaniec", "Jaśnie Wielmożny Kasztelan Połaniecki", 450, "Sąd apelacyjny (Pan dziedziczny)", "Apelacja Diaków do kasztelana będącego w Opolu")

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

with open("gen_data_j21_part18.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part18.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
