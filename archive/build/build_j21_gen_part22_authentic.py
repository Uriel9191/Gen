# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part21.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part22.json", "r", encoding="utf-8") as f:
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

# Skan 526
add_mention("Koczanowski", "Tomasz", "Kraśnik", "Pozwany (Contumax)", 526, "Contumax", "Kondemnata na 16 złp 10 gr dla Herszka Wigdora (2 X 1684)")
add_mention("Wigdor", "Herszko", "Kraśnik", "Niewierny / Żyd / Powód", 526, "Powód", "Uzyskanie kondemnaty na T. Koczanowskiego o 16 złp 10 gr", wariant="Wydgor")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Manifestujący", 526, "Manifestujący", "Manifestacja przeciw Marcinowi Sitarskiemu")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany w manifeście", 526, "Strona", "Manifestacja Tomasza Jajczyka")
add_mention("Pochwata", "Stanisław", "Kraśnik", "Poszkodowany", 526, "Obdukowany", "Obdukcja ran zadanych na drodze przez Adama Foxa", wariant="Pochfata")
add_mention("Fox", "Adam", "Kraśnik", "Oskarżony o pobicie", 526, "Oskarżony", "Oskarżony o pobicie Stanisława Pochwaty")
add_mention("Batykowicz", "Paweł", "Kraśnik", "Sławetny / Ławnik / Deputat", 526, "Deputat (Obdukcja)", "Oględziny ran Stanisława Pochwaty", wariant="Balukowicz [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik / Deputat", 526, "Deputat (Obdukcja)", "Oględziny ran Stanisława Pochwaty")
add_mention("Łanaszkowic", "Wojciech", "Kraśnik", "Pisarz miejski / Deputat", 526, "Deputat (Obdukcja)", "Oględziny ran Stanisława Pochwaty")

# Skan 527
add_mention("Fox", "Adam", "Kraśnik", "Poszkodowany", 527, "Obdukowany", "Obdukcja ran przeciw Stanisławowi Pochwacie i Stanisławowi Rożeńskiemu")
add_mention("Batykowicz", "Paweł", "Kraśnik", "Ławnik / Deputat", 527, "Deputat (Obdukcja)", "Oględziny ran Adama Foxa", wariant="Balukowicz [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Ławnik / Deputat", 527, "Deputat (Obdukcja)", "Oględziny ran Adama Foxa")
add_mention("Pochwata", "Stanisław", "Kraśnik", "Oskarżony", 527, "Oskarżony", "Wskazany w obdukcji Adama Foxa")
add_mention("Rożeński", "Stanisław", "Kraśnik", "Protestujący / Oskarżony", 527, "Protestujący", "Protestacja przeciw Adamowi Foxowi o groźbę przebicia nożem")
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Powód", 527, "Powód", "Sprawa przeciw Błażejowi Kobieszowskiemu o kontusz w Lublinie (6 X 1684)")
add_mention("Kobieszowski", "Błażej", "Kraśnik / Lublin", "Pozwany", 527, "Pozwany", "Spór z Wojciechem Dziewanowskim o kontusz", wariant="Kobierzowski [?]")

# Skan 528
add_mention("Dziewanowski", "Wojciech", "Kraśnik", "Powód", 528, "Powód", "Spór o kontusz wartości 30 złp i wyrok burgrabski lubelski")
add_mention("Kobieszowski", "Błażej", "Kraśnik / Lublin", "Pozwany", 528, "Pozwany", "Odpowiedź w sprawie kontusza", wariant="Kobierzowski [?]")
add_mention("Kobieszowska", "Marianna", "Kraśnik / Lublin", "Pozwana (małżonka)", 528, "Pozwana", "Wyjaśnienie w sprawie zatrzymanego kontusza przed 6 laty", wariant="Kobierzowska [?]")

# Skan 529
add_mention("Pyzik", "Adam", "Kraśnik (Przedmieście)", "Uczciwy / Powód (teść)", 529, "Powód", "Sprawa przeciw zięciowi Pawłowi Kusirkowi o grunt córki")
add_mention("Kusirek", "Paweł", "Kraśnik", "Uczciwy / Pozwany (zięć)", 529, "Pozwany", "Dylacja w sporze z teściem Adamem Pyzikiem", wariant="Kusiorek [?], Kuśmierek [?]")
add_mention("Konkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci", 529, "Urzędnik (Wizja)", "Spisanie dyspozycji Katarzyny Zdebikowej (21 IV 1684)")
add_mention("Batykowicz", "Sebastian", "Kraśnik", "Sławetny / Ławnik", 529, "Urzędnik (Wizja)", "Spisanie dyspozycji Katarzyny Zdebikowej")
add_mention("Grymuza", "Jan", "Kraśnik", "Sławetny / Ławnik", 529, "Urzędnik (Wizja)", "Spisanie dyspozycji Katarzyny Zdebikowej")
add_mention("Łogakowski", "Jan", "Kraśnik", "Sławetny / Pisarz przysięgły", 529, "Urzędnik (Pisarz)", "Spisanie dyspozycji Katarzyny Zdebikowej")
add_mention("Zdebikowa", "Katarzyna", "Kraśnik", "Wdowa / Dziedziczka", 529, "Zeznająca", "Przekazanie ćwierci roli synowi Tomaszowi Zdebikowi")
add_mention("Zdebik", "Tomasz", "Kraśnik", "Syn / Sukcesor", 529, "Odbiorca dziedzictwa", "Przejęcie ćwierci roli od matki Katarzyny")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Zięć Zdebików", 529, "Wzmiankowany", "Dekret z Tomaszem Zdebikiem")

# Skan 530
add_mention("Grymuza", "Jan", "Kraśnik", "Sławetny / Ławnik", 530, "Świadek urzędowy", "Przybrany do dyspozycji Katarzyny Zdebikowej")
add_mention("Zdebikowa", "Katarzyna", "Kraśnik", "Wdowa", 530, "Testatorka", "Podział wartości roli na 6 części między siebie i dzieci")
add_mention("Zdebik", "Tomasz", "Kraśnik", "Syn / Dziedzic", 530, "Dziedzic", "Obowiązek utrzymania matki i spłaty rodzeństwa")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Zięć", 530, "Wzmiankowany", "Mąż Katarzyny Zdebikówny")
add_mention("Chudzikowa", "Katarzyna", "Kraśnik", "Córka Zdebików", 530, "Sukcesorka (3. część)", "Spłata za 3. część roli Zdebiowskiej", wariant="Zdebikówna")
add_mention("Zdebikówna", "Anna", "Kraśnik", "Córka małoletnia", 530, "Sukcesorka (4. część)", "4. część roli Zdebiowskiej")
add_mention("Zdebik", "Jan", "Kraśnik", "Syn małoletni", 530, "Sukcesor (5. część)", "5. część roli Zdebiowskiej")
add_mention("Zdebik", "Szymon", "Kraśnik", "Syn małoletni", 530, "Sukcesor (6. część)", "6. część roli Zdebiowskiej")

# Skan 531 (Elekcja 10 I 1662)
add_mention("Zamoyski", "Jan", "Zamość / Kraśnik", "Wojewoda Sandomierski / Pan Dziedziczny", 531, "Pan Dziedziczny", "Elekcja władz miejskich Kraśnika z ramienia J. Zamoyskiego (10 I 1662)")
add_mention("Sarmułtowski", "Bartłomiej", "Kraśnik", "Wielmożny / Tenutariusz kraśnicki", 531, "Tenutariusz (Elektor)", "Wybór rajców z ramienia wojewody sandomierskiego")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Sławetny / Rajca rezydent", 531, "Wybrany (Rajca)", "Wybrany na rajcę rezydenta na rok 1662", wariant="Szafrankowic")
add_mention("Thazka", "Walenty", "Kraśnik", "Sławetny / Rajca / Cechmistrz kuśnierzy", 531, "Wybrany (Rajca i Cechmistrz)", "Wybrany rajcą i cechmistrzem kuśnierzy (1662)", wariant="Tharzka [?], Tarka [?]")
add_mention("Kołodziejczyk", "Błażej", "Kraśnik", "Sławetny / Rajca / Cechmistrz szewców", 531, "Wybrany (Rajca i Cechmistrz)", "Potwierdzony rajcą i wybrany cechmistrzem szewców (1662)", wariant="Kołodzieiczyk")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Rajca / Burmistrz", 531, "Wybrany (Rajca i Burmistrz)", "Dobrany na 4. rajcę i wybrany burmistrzem (1662)")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Sławetny / Wójt i Sędzia Ordynaryjny", 531, "Wybrany (Wójt)", "Elekcja odbyła się w jego domu; wybrany wójtem na 1662 r.", wariant="Waldy [?]")
add_mention("Starzyński", "Marcin", "Kraśnik", "Sławetny / Ławnik przysięgły", 531, "Ławnik", "Ławnik przysięgły na rok 1662")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Sławetny / Ławnik przysięgły", 531, "Ławnik", "Ławnik przysięgły na rok 1662")
add_mention("Chudzikowic", "Jan", "Kraśnik", "Sławetny / Ławnik przysięgły", 531, "Ławnik", "Ławnik przysięgły na rok 1662")
add_mention("Fox", "Grzegorz", "Kraśnik", "Sławetny / Ławnik / Asesor trybunalski / Egzaktor", 531, "Ławnik / Asesor / Egzaktor", "Ławnik, asesor trybunału zamojskiego i egzaktor dochodów miejskich (1662)")
add_mention("Cichoń", "Stanisław", "Kraśnik", "Sławetny / Ławnik przysięgły", 531, "Ławnik", "Ławnik przysięgły na rok 1662")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Ławnik / Dawny rajca", 531, "Wybrany (Ławnik)", "Wybrany ławnikiem i złożył przysięgę na prawo magdeburskie (1662)")
add_mention("Reikiett", "Jan", "Kraśnik", "Wiceburmistrz [?]", 531, "Towarzysz burmistrza", "Objął urząd wraz z burmistrzem Marcinem Sitarskim (1662)", wariant="Reichet [?]")
add_mention("Lenta", "Uczciwy [Lenta]", "Kraśnik", "Mieszczanin / Cechmistrz krawców", 531, "Wybrany (Cechmistrz krawców)", "Cechmistrz krawców na rok 1662", wariant="Penta [?]")
add_mention("Dąbrowski", "Bartłomiej", "Kraśnik", "Mieszczanin / Cechmistrz kowali", 531, "Wybrany (Cechmistrz kowali)", "Cechmistrz kowali na rok 1662")
add_mention("Balusik", "Sebastian", "Kraśnik", "Mieszczanin / Cechmistrz tkaczy", 531, "Wybrany (Cechmistrz tkaczy)", "Cechmistrz tkaczy na rok 1662", wariant="Batusik")
add_mention("Zarębek", "Wojciech", "Kraśnik", "Uczciwy / Egzaktor publiczny", 531, "Wybrany (Egzaktor)", "Egzaktor podatków publicznych na rok 1662")
add_mention("Baczan", "Łukasz", "Kraśnik", "Uczciwy / Egzaktor publiczny", 531, "Wybrany (Egzaktor)", "Egzaktor podatków publicznych na rok 1662", wariant="Paczan [?]")

# Skan 532
add_mention("Węgorzkowic", "Sebastian", "Kraśnik", "Jałmużnik ubogich / Powód", 532, "Powód", "Sprawa przeciw Janowi Grymuszce o 10 złp dla sierot po W. Rogalowskim (18 I 1662)")
add_mention("Grymuszka", "Jan", "Kraśnik", "Przedmieszczanin / Opiekun / Pozwany", 532, "Pozwany (Opiekun)", "Nakaz zapłaty 10 złp długu po zm. Wojciechu Rogalowskim")
add_mention("Rogalowski", "Wojciech", "Kraśnik", "Zmarły", 532, "Wzmiankowany (zmarły)", "Ojciec Zofii i Ewy Rogalowskich")
add_mention("Rogalowska", "Zofia", "Kraśnik", "Sierota", 532, "Wzmiankowana (sierota)", "Córka zm. Wojciecha Rogalowskiego")
add_mention("Rogalowska", "Ewa", "Kraśnik", "Sierota", 532, "Wzmiankowana (sierota)", "Córka zm. Wojciecha Rogalowskiego")
add_mention("Cichoprawic", "Grzegorz", "Kraśnik", "Kanonik regularny / Przeor / Prepozyt szpitala", 532, "Powód", "Sprawa przeciw Stanisławowi Ćwieczce o 50 złp wyderkaufu szpitala św. Ducha")
add_mention("Tharzka", "Maciej", "Kraśnik", "Sławetny / Rajca / Prowizor szpitalny", 532, "Powód", "Sprawa przeciw S. Ćwieczce oraz H. Zwierdzinie alias Sobieszczce", wariant="Tarka [?]")
add_mention("Ćwieczka", "Stanisław", "Kraśnik", "Przedmieszczanin / Pozwany", 532, "Pozwany", "Egzekucja 50 złp wyderkaufu szpitalnego")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Ławnik / Taksator", 532, "Taksator", "Taksacja bydła u Stanisława Ćwieczki")
add_mention("Fox", "Grzegorz", "Kraśnik", "Ławnik / Taksator", 532, "Taksator", "Taksacja bydła u Stanisława Ćwieczki")
add_mention("Zwierdzina", "Jadwiga", "Kraśnik", "Pozwana", 532, "Pozwana", "Sprawa z prowizorem szpitala M. Tharzką", wariant="Sobieszcza [?], Sobieska [?]")

# Skan 533
add_mention("Mucha", "Jakub", "Budzyń", "Pracowity / Poddany / Oskarżony", 533, "Oskarżony", "Oskarżony o pobicie w karczmie i zabranie czapki podczas poboru podatku")
add_mention("Starzyński", "Marcin", "Kraśnik", "Sławetny / Ławnik / Pozwany", 533, "Pozwany", "Spór z Izraelem Żydem o 7 złp z cyrografu (1 II 1662)")
add_mention("Izrael", "Izrael", "Kraśnik", "Niewierny / Żyd / Powód", 533, "Powód", "Pozew przeciw ławnikowi M. Starzyńskiemu o 7 złp (zięć Konieczkorisa)")
add_mention("Baczanowski", "Łukasz", "Kraśnik", "Uczciwy / Powód", 533, "Powód", "Pozew przeciw Janowi Grymuszce o 100 złp pożyczki", wariant="Paczanowski [?]")
add_mention("Grymuszka", "Jan", "Kraśnik", "Uczciwy / Pozwany", 533, "Pozwany", "Spór z Łukaszem Baczanowskim o 100 złp")

# Skan 534
add_mention("Baczanowski", "Łukasz", "Kraśnik", "Powód", 534, "Powód", "Zasądzenie 72 złp reszty długu od Jana Grymuszki", wariant="Paczanowski [?]")
add_mention("Grymuszka", "Jan", "Kraśnik", "Pozwany", 534, "Pozwany (Skazany)", "Nakaz zapłaty 72 złp (po odliczeniu 28 złp rat)")
add_mention("Cichoprawic", "Grzegorz", "Kraśnik", "Przeor konwentu / Prepozyt szpitala", 534, "Wierzyciel", "Submisja Stanisława Ćwieczki na 18 złp wyderkaufu szpitalnego")
add_mention("Tafiszewski", "Adam", "Kraśnik", "Ksiądz / Doktor teologii / Prepozyt", 534, "Wierzyciel", "Wzmiankowany w submisji szpitalnej Ćwieczki", wariant="Tafiszowski [?]")
add_mention("Tharzka", "Maciej", "Kraśnik", "Rajca / Prowizor szpitalny", 534, "Wierzyciel", "Odbiorca submisji Ćwieczki", wariant="Tarka [?]")
add_mention("Ćwieczka", "Stanisław", "Kraśnik", "Przedmieszczanin / Submittent", 534, "Submittent", "Wpłata 8 złp i submisja na 10 złp dla szpitala")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Burmistrz", 534, "Protestujący", "Wieczorna protestacja przeciw Żydom Ickowi Łobodzie i Dawidowi Rzeźnikowi (1 II 1662)")

# Skan 535
add_mention("Sitarski", "Marcin", "Kraśnik", "Burmistrz", 535, "Protestujący", "Protestacja o pobicie trzech sług miejskich przez Żydów")
add_mention("Łoboda", "Icek", "Kraśnik", "Niewierny / Żyd / Oskarżony", 535, "Oskarżony", "Oskarżony o pobicie sług miejskich przy egzekucji podatku", wariant="Jek [?]")
add_mention("Rzeźnik", "Dawid", "Kraśnik", "Niewierny / Żyd / Oskarżony", 535, "Oskarżony", "Oskarżony o pobicie sług miejskich przy egzekucji podatku")
add_mention("Fox", "Grzegorz", "Kraśnik", "Egzaktor miejski", 535, "Egzaktor", "Pobór podatków od Żydów kraśnickich")
add_mention("Jastrzębski", "Stanisław", "Kraśnik", "Pachołek miejski / Hajduk", 535, "Obdukowany", "Obdukcja ran ręki po pobiciu przez Żydów")
add_mention("Rzepka", "Łukasz", "Kraśnik", "Sługa radziecki", 535, "Obdukowany", "Obdukcja ran twarzy i szyi po pobiciu przez Żydów")
add_mention("Łokieć", "Jakub", "Kraśnik", "Sługa radziecki", 535, "Obdukowany", "Obdukcja ręki związanej postronkiem przez Żydów", wariant="Kocot [?]")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Ławnik", 535, "Deputat (Obdukcja)", "Obdukcja pobitych sług miejskich")
add_mention("Cichoń", "Stanisław", "Kraśnik", "Ławnik", 535, "Deputat (Obdukcja)", "Obdukcja pobitych sług miejskich")
add_mention("Węgorzkowic", "Sebastian", "Kraśnik", "Powód", 535, "Powód", "Ugoda z Janem Grymuszką (3 II 1662)")
add_mention("Grymuszka", "Jan", "Kraśnik", "Pozwany", 535, "Pozwany", "Ugoda z Sebastianem Węgorzkowicem")

# Skan 536
add_mention("Węgorzkowic", "Sebastian", "Kraśnik", "Powód", 536, "Powód", "Zatwierdzenie ugody o 10 złp na św. Jerzego")
add_mention("Grymuszka", "Jan", "Kraśnik", "Pozwany", 536, "Pozwany", "Nakaz zapłaty 10 złp do św. Jerzego")
add_mention("Starzyński", "Marcin", "Kraśnik", "Sławetny / Ławnik", 536, "Przysięgający", "Złożenie przysięgi przeciw Izraelowi Żydowi o 7 złp")
add_mention("Izrael", "Izrael", "Kraśnik", "Żyd / Powód", 536, "Powód", "Przegrana po przysiędze ławnika Starzyńskiego")
add_mention("Golicki", "Jan", "Kraśnik", "Uczciwy / Powód", 536, "Powód", "Wyrok przeciw Szl. Piotrowi Dzierżkowi o 2 grzywny")
add_mention("Dzierżek", "Piotr", "Kraśnik", "Szlachetny / Mieszczanin / Pozwany", 536, "Pozwany (Skazany)", "Nakaz zapłaty 2 grzywien winy Janowi Golickiemu")
add_mention("Karczmarzowic", "Jan", "Lublin", "Sławetny Młodzieniec / Instygator", 536, "Instygator świadków", "Świadkowie o podziale niwki po zm. rajcy Adamie Karczmarzowicu (14 II 1662)")
add_mention("Ciechowicz", "Wojciech", "Kraśnik", "Sławetny / Starszy ławnik / Świadek", 536, "Świadek (1)", "Zeznanie o dziale niwki po Adamie Karczmarzowicu", wariant="Kuśmierz")
add_mention("Karczmarzowic", "Adam", "Kraśnik", "Zmarły rajca", 536, "Wzmiankowany (zmarły)", "Po nim niwka z ogrodem i sadkiem podzielona na 4 części")
add_mention("Karczmarzyk", "Krzysztof", "Kraśnik", "Zmarły", 536, "Wzmiankowany (zmarły)", "Ojciec Maryny zamężnej za Jakubem Kalutą")
add_mention("Kaluta", "Jakub", "Kraśnik (Przedmieście)", "Przedmieszczanin", 536, "Małżonek sukcesorki", "Mąż Maryny Karczmarzykówny", wariant="Kulata [?]")
add_mention("Karczmarzyk", "Marcin", "Lublin", "Przedmieszczanin lubelski", 536, "Sukcesor (3. część)", "Odbiorca 3. części niwki po Adamie Karczmarzowicu")

# Skan 537
add_mention("Szczerbak", "Marcin", "Kraśnik (Przedmieście)", "Uczciwy / Sołtys przedm. / Świadek", 537, "Świadek (2)", "Potwierdzenie zeznania dla Jana Karczmarzowica", wariant="Szczerbus [?]")
add_mention("Maraszek", "Sebastian", "Kraśnik", "Powód", 537, "Powód", "Spór z Wawrzyńcem Mysakiem i siostrą Mariną o długi po zm. matce i bracie (17 II 1662)")
add_mention("Mysak", "Wawrzyniec", "Kraśnik", "Grabarz (Cmentarny) / Winiarz / Pozwany", 537, "Pozwany", "Replika o wydatkach na pochówek Marcina Kwaszowica i skarga o pobicie w domu wójta Szafrankowica")
add_mention("Mysakowa", "Marina", "Kraśnik", "Pozwana (siostra powoda)", 537, "Pozwana", "Żona Wawrzyńca Mysaka", wariant="Maraszkówna")
add_mention("Kwaszowic", "Marcin", "Kraśnik", "Zmarły", 537, "Wzmiankowany (zmarły)", "Brat Sebastiana Maraszka; pożyczki na jego pochówek")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Wójt", 537, "Wzmiankowany", "Pobicie w domu wójta Szafrankowica", wariant="Szafrankowic")

# Skan 538
add_mention("Maraszek", "Sebastian", "Kraśnik", "Powód", 538, "Powód", "Zasądzenie 5 złp od Wawrzyńca i Mariny Mysaków")
add_mention("Mysak", "Wawrzyniec", "Kraśnik", "Pozwany", 538, "Pozwany (Skazany)", "Nakaz zapłaty 5 złp Maraszkowi w 2 tygodnie")
add_mention("Mysakowa", "Marina", "Kraśnik", "Pozwana", 538, "Pozwana (Skazana)", "Nakaz zapłaty 5 złp bratu")
add_mention("Tharzka", "Maciej", "Kraśnik", "Sławetny / Rajca / Protestujący", 538, "Protestujący", "Protestacja z W. Kurzowicem przeciw Pawłowi Kozyckiemu (18 II 1662)", wariant="Tarka [?]")
add_mention("Kurzowic", "Wojciech", "Kraśnik", "Sławetny / Rajca / Protestujący", 538, "Protestujący", "Protestacja z M. Tharzką przeciw Pawłowi Kozyckiemu")
add_mention("Kozycki", "Paweł", "Kraśnik", "Mieszczanin / Pozwany", 538, "Pozwany w proteście", "Niewykonanie dekretu Trybunału Zamojskiego")

# Skan 539
add_mention("Bańka", "Stanisław", "Budzyń", "Pracowity / Poddany / Obdukowany", 539, "Obdukowany", "Ciężkie pobicie w karczmie u Żydówki w Budzyniu (28 II 1662)")
add_mention("Bańka", "Maciej", "Budzyń", "Poddany / Ojciec", 539, "Ojciec poszkodowanego", "W jego domu w Budzyniu odbyła się obdukcja syna")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Wójt", 539, "Zlecający obdukcję", "Wysłał ławników na obdukcję do Budzynia", wariant="Waldy [?]")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Ławnik / Deputat", 539, "Deputat (Obdukcja)", "Obdukcja pobitego Stanisława Bańki w Budzyniu")
add_mention("Cichoń", "Stanisław", "Kraśnik", "Ławnik / Deputat", 539, "Deputat (Obdukcja)", "Obdukcja pobitego Stanisława Bańki w Budzyniu")
add_mention("Maryszek", "Augustyn", "Budzyń", "Oskarżony o pobicie", 539, "Oskarżony", "Oskarżony o pobicie Stanisława Bańki przy karczmie w Budzyniu", wariant="Marypek [?]")
add_mention("Gaiowczyk", "Bartosz", "Budzyń", "Oskarżony o pobicie", 539, "Oskarżony", "Oskarżony o pobicie Stanisława Bańki przy karczmie w Budzyniu", wariant="Gaiowczak [?]")

# Skan 540
add_mention("Bańka", "Stanisław", "Budzyń", "Manifestujący", 540, "Manifestujący", "Manifestacja z powołaniem na Speculum Saxonum Lib. 2 Artic. 13")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Rajca / Powód", 540, "Powód", "Sprawa przeciw wdowie Marynie Kwaszowicy (22 II 1662)", wariant="Szafrankowic")
add_mention("Kwaszowica", "Maryna", "Kraśnik", "Uczciwa / Wdowa / Pozwana", 540, "Pozwana", "Dylacja w sprawie z Wojciechem Szafrankowicem")
add_mention("Orłowa", "Zofia", "Kraśnik", "Uczciwa / Przedmieszczanka / Powódka", 540, "Powódka", "Sprawa przeciw Szymonowi Szynglowi o zaginione dziecko", wariant="Ortowa [?]")
add_mention("Szyngiel", "Szymon", "Kraśnik", "Uczciwy / Przedmieszczanin / Pozwany", 540, "Pozwany", "Nakaz stawienia świadków w sprawie po zm. Jadwidze Szynglowej")
add_mention("Kozycki", "Paweł", "Kraśnik", "Pozwany (Contumax)", 540, "Contumax", "Kontumacja z instancji rajców M. Tharzki i W. Kurzowica")
add_mention("Krzowski", "Jan", "Kraśnik", "Woźny przysięgły", 540, "Woźny (Relator)", "Relacja z pozwów na Pawła Kozyckiego")

# Skan 541
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Rajca / Powód", 541, "Powód", "Skarga na wdowę Marynę Kwaszowicę o 61 złp długu (3 III 1662)", wariant="Szafrankowic")
add_mention("Kwaszowica", "Maryna", "Kraśnik", "Wdowa / Pozwana", 541, "Pozwana", "Spór o 61 złp długu i wyderkauf z niwki Foxowskiej")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Ławnik / Opiekun urzędowy", 541, "Opiekun pozwanej", "Przydany przez sąd jako opiekun wdowy M. Kwaszowicy")
add_mention("Kwaszowic", "Andrzej", "Kraśnik", "Zmarły", 541, "Wzmiankowany (zmarły)", "Mąż Maryny Kwaszowicy")
add_mention("Grząskowski", "Jan", "Kraśnik", "Zmarły", 541, "Wzmiankowany (zmarły)", "Wzmiankowany przy wyderkaufie konwentu", wariant="Gryńkowski [?]")

# Skan 542
add_mention("Kwaszowica", "Maryna", "Kraśnik", "Wdowa / Pozwana", 542, "Pozwana (Replika)", "Przyznanie 20 złp długu mężowskiego i skarga na areszt niwki")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Rajca / Powód", 542, "Powód", "Spór z wdową Maryną Kwaszowicą", wariant="Szafrankowic")

# Skan 543
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Powód", 543, "Powód", "Deliberacja sądu złożonego w sprawie z Kwaszowicą", wariant="Szafrankowic")
add_mention("Kwaszowica", "Maryna", "Kraśnik", "Pozwana", 543, "Pozwana", "Deliberacja sądu do 3 dni")
add_mention("Kwaszowic", "Tomasz", "Kraśnik", "Wzmiankowany", 543, "Wzmiankowany", "Wystawca obligu dla Szafrankowica")
add_mention("Baczanowski", "Łukasz", "Kraśnik", "Powód", 543, "Powód", "Wyrok zasądzający 72 złp od Jana Grymuszki", wariant="Paczanowski [?]")
add_mention("Grymuszka", "Jan", "Kraśnik", "Pozwany", 543, "Pozwany (Skazany)", "Nakaz niezwłocznej zapłaty 72 złp")
add_mention("Krzowski", "Jan", "Kraśnik", "Woźny przysięgły", 543, "Woźny (Relator)", "Relacja z wywołania Pawła Kozyckiego")

# Skan 544
add_mention("Tharzka", "Maciej", "Kraśnik", "Rajca / Odbiorca intromisji", 544, "Odbiorca intromisji", "Intromisja w dobra i ogród Pawła i Katarzyny Kozyckich na ul. Lubelskiej za 55 złp", wariant="Tarka [?]")
add_mention("Kurzowic", "Wojciech", "Kraśnik", "Rajca / Odbiorca intromisji", 544, "Odbiorca intromisji", "Intromisja w dobra Pawła i Katarzyny Kozyckich")
add_mention("Kozycki", "Paweł", "Kraśnik", "Egzekwowany", 544, "Egzekwowany", "Intromisja w jego dobra i ogród na ul. Lubelskiej")
add_mention("Kozycka", "Katarzyna", "Kraśnik", "Małżonka Pawła Kozyckiego", 544, "Egzekwowana", "Intromisja w jej dobra")
add_mention("Drąg", "Jan", "Kraśnik", "Sąsiad (ul. Lubelska)", 544, "Sąsiad (granica)", "Plac przy ogrodzie Kozyckich na ul. Lubelskiej", wariant="Drągi, Drąś [?]")
add_mention("Pszczoła", "Jan", "Kraśnik", "Sąsiad (ul. Lubelska)", 544, "Sąsiad (granica)", "Plac przy ogrodzie Kozyckich na ul. Lubelskiej")
add_mention("Orłowa", "Zofia", "Kraśnik", "Powódka", 544, "Powódka", "Sprawa z Szymonem Szynglem", wariant="Ortowa [?]")
add_mention("Jurek", "Paweł", "Kraśnik", "Opiekun Zofii Orłowej", 544, "Opiekun powódki", "Współdziałający z Zofią Orłową")
add_mention("Szyngiel", "Szymon", "Kraśnik", "Pozwany", 544, "Pozwany", "Sprawa o zaginione dziecko")

# Skan 545
add_mention("Orłowa", "Zofia", "Kraśnik", "Powódka (ciotka)", 545, "Powódka", "Skarga o zaginięcie 5-letniej bratanicy Maryny Szynglówny i majątek sierocy", wariant="Ortowa [?]")
add_mention("Jurek", "Paweł", "Kraśnik", "Przedmieszczanin / Opiekun", 545, "Opiekun powódki", "Opiekun Zofii Orłowej")
add_mention("Szyngiel", "Szymon", "Kraśnik", "Pozwany", 545, "Pozwany", "Oskarżony o zaginięcie małej Maryny i przejęcie jej dóbr")
add_mention("Szyngiel", "Stanisław", "Kraśnik", "Zmarły brat powódki", 545, "Wzmiankowany (zmarły)", "Ojciec zaginionej 5-letniej Maryny")
add_mention("Szynglowa", "Elżbieta", "Kraśnik", "Zmarła", 545, "Wzmiankowana (zmarła)", "Matka zaginionej 5-letniej Maryny")
add_mention("Szynglówna", "Maryna", "Kraśnik", "Sierota (5 lat) / Zaginiona", 545, "Zaginione dziecko", "Córka zm. Stanisława i Elżbiety Szynglów zaginiona u Szymona Szyngla")

# Skan 546
add_mention("Szyngiel", "Szymon", "Kraśnik", "Pozwany", 546, "Pozwany (Skazany)", "Nakaz odszukania zaginionego dziecka i zdania rachunku z dóbr")
add_mention("Orłowa", "Zofia", "Kraśnik", "Powódka", 546, "Powódka", "Przyjęcie dekretu w sprawie bratanicy", wariant="Ortowa [?]")
add_mention("Maraszek", "Sebastian", "Kraśnik", "Dobrze urodzony / Kwitujący", 546, "Kwitujący", "Kwitacja z 5 złp dla Wawrzyńca i Mariny Mysaków")
add_mention("Mysak", "Wawrzyniec", "Kraśnik", "Kwitowany (szwagier)", 546, "Kwitowany", "Odbiorca kwitacji od Sebastiana Maraszka")
add_mention("Mysakowa", "Marina", "Kraśnik", "Kwitowana (siostra)", 546, "Kwitowana", "Odbiorczyni kwitacji od brata Sebastiana Maraszka", wariant="Maraszkówna")
add_mention("Onaszkowic", "Grzegorz", "Kraśnik", "Szlachetny / Kupujący", 546, "Kupujący", "Kupno domu na ul. Kościelnej od Andrzeja Miedzianki (13 III 1662)")
add_mention("Miedzianka", "Andrzej", "Kraśnik", "Uczciwy / Mieszczanin / Sprzedający", 546, "Sprzedający", "Sprzedaż domu na ul. Kościelnej")

# Skan 547
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Wójt i Sędzia Przysięgły", 547, "Urzędnik", "Transakcja domu w jego domu (13 III 1662)", wariant="Waldy [?]")
add_mention("Miedzianka", "Andrzej", "Kraśnik", "Uczciwy / Sprzedający", 547, "Sprzedający", "Sprzedaż domu na ul. Kościelnej za 130 złp")
add_mention("Miedziankowa", "Anna", "Kraśnik", "Sprzedająca (małżonka)", 547, "Sprzedająca", "Współsprzedająca dom na ul. Kościelnej")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Landwójt / Opiekun", 547, "Opiekun (Landwójt)", "Opiekun sprzedających Miedzianków")
add_mention("Onaszkowic", "Grzegorz", "Kraśnik", "Szlachetny / Kupujący", 547, "Kupujący", "Kupno domu na ul. Kościelnej za 130 złp")
add_mention("Onaszkowicowa", "Marika", "Kraśnik", "Szlachetna / Kupująca", 547, "Kupująca", "Współkupująca dom na ul. Kościelnej", wariant="Maryna [?]")
add_mention("Kopyto", "Stanisław", "Kraśnik (ul. Kościelna)", "Sąsiad", 547, "Sąsiad (granica)", "Dom przy sprzedanym domu na ul. Kościelnej", wariant="Kogut [?]")
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Rajca / Instygator aresztu", 547, "Instygator aresztu / Manifestujący", "Areszt na skrzynię zm. Pawła Listowskiego u M. Dłanowskiego (10 III 1662)", wariant="Szafrankowic")
add_mention("Listowski", "Paweł", "Kraśnik", "Zmarły", 547, "Wzmiankowany (zmarły)", "Po nim skrzynia aresztowana u Marka Dłanowskiego")
add_mention("Dłanowski", "Marek", "Kraśnik", "Kramarz", 547, "Przechowujący skrzynię", "U niego aresztowano skrzynię zm. Pawła Listowskiego")
add_mention("Krzowski", "Jan", "Kraśnik", "Sługa przysięgły", 547, "Woźny", "Wykonawca aresztu na skrzynię")

# Skan 548
add_mention("Szafrankowicz", "Wojciech", "Kraśnik", "Rajca / Manifestujący", 548, "Manifestujący", "Manifestacja o niestawiennictwo Maryny Kwaszowicy", wariant="Szafrankowic")
add_mention("Kwaszowica", "Maryna", "Kraśnik", "Wdowa / Pozwana", 548, "Niestawająca", "Niestawiennictwo w sporze z Szafrankowicem")
add_mention("Zacharski", "Paweł", "Kraśnik", "Uczciwy / Sługa gruntowy / Poszkodowany", 548, "Obdukowany", "Obdukcja ran zadanych przez Stanisława Trelę przy karczmie (14 III 1662)")
add_mention("Trela", "Stanisław", "Kraśnik", "Pracowity / Oskarżony o pobicie", 548, "Oskarżony", "Wyrwanie konwi piwa i pobicie Pawła Zacharskiego")
add_mention("Szczurkowic", "Stanisław", "Kraśnik", "Ławnik", 548, "Deputat (Obdukcja)", "Obdukcja ran Pawła Zacharskiego")
add_mention("Cichoń", "Stanisław", "Kraśnik", "Ławnik", 548, "Deputat (Obdukcja)", "Obdukcja ran Pawła Zacharskiego")

# Skan 549
add_mention("Sitarski", "Marcin", "Kraśnik", "Burmistrz / Powód", 549, "Powód", "Spór ze starym rajcą Maciejem Koniecą (15 III 1662)")
add_mention("Konieca", "Maciej", "Kraśnik", "Sławetny / Rajca dawny / Świadek", 549, "Pozwany / Świadek (1)", "Dylacja z Sitarskim; zeznanie dla egzaktora M. Jerzykowica o zajściu u Żyda Lejby", wariant="Konopka [?]")
add_mention("Jerzykowic", "Maciej", "Kraśnik", "Uczciwy / Egzaktor miejski", 549, "Instygator świadków", "Świadkowie o egzekucji podatków u Żyda Lejby")
add_mention("Zacharski", "Jan", "Kraśnik", "Opatrzny / Świadek", 549, "Świadek (2)", "Zeznanie o pobiciu sług przy sianie u Żydówki")

# Skan 550 (Powrót do 1683 r.)
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny przysięgły", 550, "Woźny (Relator)", "Relacja z aresztu ćwierci roli Zdebiowskiej (1683)")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Uczciwy / Instygator aresztu", 550, "Instygator aresztu", "Areszt w imieniu własnym i żony Katarzyny Zdebikówny przeciw Tomaszowi Zdebikowi")
add_mention("Chudzikowa", "Katarzyna", "Kraśnik", "Uczciwa / Małżonka W. Chudzika", 550, "Strona (Sukcesorka)", "Prawo sukcesyjne do ćwierci Zdebiowskiej", wariant="Zdebikówna")
add_mention("Zdebik", "Tomasz", "Kraśnik", "Przedmieszczanin / Pozwany", 550, "Pozwany", "Areszt na ćwierci Zdebiowskiej")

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

with open("gen_data_j21_part22.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part22.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
