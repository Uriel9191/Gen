# -*- coding: utf-8 -*-
import json
import csv

with open("main_data_j22_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

scan_meta = {s["nr_skanu"]: s for s in main_data}
gen_data = []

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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1664,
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

# Skan 6
add_mention("Pichowski", "[Sławetny]", "Kraśnik", "Sławetny / Świadek (brat Florowej)", 6, "Świadek", "Zeznanie w sprawie kradzieży pieniędzy u Żyda Rubina (28 I 1664)")
add_mention("Florowa", "[Szlachetna]", "Kraśnik", "Szlachetna / Siostra Pichowskiego", 6, "Wzmiankowana", "Wzmiankowana jako siostra sławetnego Pichowskiego")
add_mention("Rubin", "[Żyd]", "Kraśnik", "Karczmarz / Gospodarz", 6, "Wzmiankowany", "Gospoda u Żyda Rubina, w której skradziono pieniądze furmanom")
add_mention("Rubinowa", "[Żydówka]", "Kraśnik", "Żona karczmarza Rubina", 6, "Wzmiankowana", "Rozmowa o pieniądzach liczonych w beczce")
add_mention("Łobodka", "Izaak", "Kraśnik", "Niewierny / Żyd / Świadek", 6, "Świadek", "Zeznanie o dwóch ludziach idących nocą po sabacie ku gospodzie Rubina (28 I 1664)")
add_mention("Zandel", "Dawid", "Kraśnik", "Żyd / Mieszkaniec", 6, "Wzmiankowany", "Wzmiankowany w zeznaniu Izaaka Łobodki")
add_mention("Sidor", "Jeremiasz", "Zamość (Przedmieście)", "Uczciwy / Furman zamojski", 6, "Poszkodowany", "Kradzież pieniędzy na noclegu w Kraśniku")
add_mention("Białasza", "Marcin", "Zamość (Przedmieście)", "Uczciwy / Furman zamojski", 6, "Poszkodowany", "Kradzież pieniędzy na noclegu w Kraśniku", wariant="Białacha [?]")

# Skan 7
add_mention("Ledel", "Luvens", "Zamość", "Sławetny / Kupiec zamojski / Powód", 7, "Powód", "Pozew przeciw furmanom o 140 złp skradzionych w drodze do Wrocławia (28 I 1664)", wariant="Laurentius Ledel [?]")
add_mention("Sidor", "Jeremiasz", "Zamość (Przedmieście)", "Furman zamojski / Pozwany", 7, "Pozwany", "Spór z kupcem L. Ledelem o 140 złp")
add_mention("Białasza", "Marcin", "Zamość (Przedmieście)", "Furman zamojski / Pozwany", 7, "Pozwany", "Spór z kupcem L. Ledelem o 140 złp", wariant="Białacha [?]")

# Skan 8
add_mention("Ledel", "Luvens", "Zamość", "Kupiec zamojski / Powód", 8, "Powód", "Nakaz przysięgi na 140 złp (28 I 1664)", wariant="Laurentius Ledel [?]")
add_mention("Sidor", "Jeremiasz", "Zamość (Przedmieście)", "Furman zamojski / Pozwany", 8, "Pozwany", "Nakaz spłaty 140 złp w dwóch ratach")
add_mention("Białasza", "Marcin", "Zamość (Przedmieście)", "Furman zamojski / Pozwany", 8, "Pozwany", "Nakaz spłaty 140 złp w dwóch ratach", wariant="Białacha [?]")

# Skan 9
add_mention("Postrzygacz", "Stanisław", "Kraśnik", "Egzaktor składek / Powód", 9, "Powód (Egzaktor)", "Pozew przeciw Janowi Grzymale o 7 złp składek")
add_mention("Grzymała", "Jan", "Kraśnik", "Uczciwy / Pozwany", 9, "Pozwany", "Spór ze Stanisławem Postrzygaczem o 7 złp składek", wariant="Grymuza [?]")
add_mention("Baszkowski", "Kazimierz", "Kraśnik", "Uczciwy / Powód", 9, "Powód", "Skarga na służącą Jadwigę Czerepaszcką", wariant="Paszkowski [?]")
add_mention("Czerepaszcka", "Jadwiga", "Kraśnik", "Służąca (Ancilla) / Pozwana", 9, "Pozwana", "Sprawa przeciw Kazimierzowi Baszkowskiemu")

# Skan 10
add_mention("Czerepaszcka", "Jadwiga", "Kraśnik", "Służąca / Pozwana", 10, "Pozwana", "Wyrok w sprawie z K. Baszkowskim")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator urzędu / Powód", 10, "Powód (Instygator)", "Pozew przeciw Ewie Przyzmuszce Rogalowszczance (14 IV 1667)")
add_mention("Przyzmuszka", "Ewa", "Kraśnik", "Pozwana (Rogalowszczanka)", 10, "Pozwana", "Sprawa o zuchwalstwo z udziałem Grzegorza Stryjewskiego", wariant="Przyznuszka [?], Rogalowszczanka")
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Cechmistrz kowalski / Wzmiankowany", 10, "Wzmiankowany", "Wzmiankowany w sprawie Ewy Przyzmuszki", wariant="Strzyżewski [?]")

# Skan 11
add_mention("Przyzmuszka", "Ewa", "Kraśnik", "Pozwana", 11, "Pozwana", "Wyrok sądu radzieckiego z uwzględnieniem płci", wariant="Przyznuszka [?], Rogalowszczanka")
add_mention("Grzymała", "Jan", "Kraśnik", "Wzmiankowany", 11, "Wzmiankowany", "Wzmiankowany w dekrecie sprawy Przyzmuszki", wariant="Grymuza [?]")

# Skan 12
add_mention("Komięga", "Maciej", "Kraśnik", "Sławetny / Składający rachunek", 12, "Strona", "Kalkulacja rachunków poborowych (22 IV 1667)", wariant="Komissa [?], Matyjasz Komissa")

# Skan 13
add_mention("Dubiko", "Michał", "Kraśnik", "Uczciwy / Egzaktor / Powód", 13, "Powód (Egzaktor)", "Spór z Tomaszem Paszkowskim o składki i zastaw (22 IV 1667)")
add_mention("Paszkowic", "Tomasz", "Kraśnik", "Pozwany", 13, "Pozwany", "Spór z Michałem Dubikiem o składki", wariant="Paszkowski [?], Paszkowicz")

# Skan 14
add_mention("Postrzygacz", "Stanisław", "Kraśnik", "Egzaktor / Powód", 14, "Powód (Egzaktor)", "Pozew przeciw Grzegorzowi Działkowicowi o składki (22 IV 1667)")
add_mention("Działkowic", "Grzegorz", "Kraśnik", "Pozwany", 14, "Pozwany", "Spór z egzaktorem Stanisławem Postrzygaczem o składki", wariant="Działkowski [?]")
add_mention("Kilianek", "[Nieznany]", "Kraśnik", "Podatnik", 14, "Składający submisję", "Submisja wobec egzaktorów co do kontrybucji", wariant="Kilian")
add_mention("Stadnicki", "[Nieznany]", "Kraśnik", "Podatnik", 14, "Składający submisję", "Submisja wobec egzaktorów co do kontrybucji")

# Skan 15
add_mention("Postrzygacz", "Stanisław", "Kraśnik", "Egzaktor / Powód", 15, "Powód (Egzaktor)", "Skarga na współegzaktora Tomasza Paszkowicza o brak rozliczenia (22 IV 1667)")
add_mention("Paszkowic", "Tomasz", "Kraśnik", "Egzaktor / Pozwany", 15, "Pozwany (Egzaktor)", "Nakaz rozliczenia się ze składek przed urzędem radzieckim", wariant="Paszkowicz")

# Skan 16
add_mention("Łaś", "Maciej", "Kraśnik", "Sławetny / Prokonsul kraśnicki", 16, "Urzędnik (Prokonsul)", "Obecność przy taksacji jałowicy Andrzeja Pieniążka (23 IV 1667)", wariant="Laś [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Rajca kraśnicki", 16, "Urzędnik (Rajca)", "Obecność przy taksacji jałowicy Pieniążka (23 IV 1667)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Sławetny / Rajca kraśnicki", 16, "Urzędnik (Rajca)", "Obecność przy taksacji jałowicy Pieniążka (23 IV 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Uczciwy / Egzaktor miejski", 16, "Wnioskodawca (Egzaktor)", "Wniosek o taksację jałowicy Andrzeja Pieniążka")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Uczciwy / Egzaktor miejski", 16, "Wnioskodawca (Egzaktor)", "Wniosek o taksację jałowicy Andrzeja Pieniążka", wariant="Zytomił [?]")
add_mention("Pieniążek", "Andrzej", "Kraśnik", "Dłużnik podatkowy", 16, "Dłużnik", "Zajęcie jałowicy za zaległe kontrybucje publiczne")

# Skan 17
add_mention("Jada", "Krzysztof", "Kraśnik (Zarzecze)", "Wójt przedmieścia Zarzecza / Taksator", 17, "Taksator", "Oszacowanie jałowicy A. Pieniążka (18 złp) i cielęcia W. Sadzika (25 złp)")
add_mention("Tkacz", "Wojciech", "Kraśnik (Przedmieście)", "Przedmieszczanin / Taksator", 17, "Taksator", "Udział w taksacji bydła Pieniążka i Sadzika (23 IV 1667)")
add_mention("Jasiewicz", "Sebastian", "Kraśnik (Przedmieście)", "Przedmieszczanin / Taksator", 17, "Taksator", "Udział w taksacji bydła Pieniążka i Sadzika (23 IV 1667)")
add_mention("Durzyr", "Marcin", "Kraśnik (Przedmieście)", "Przedmieszczanin / Taksator", 17, "Taksator", "Udział w taksacji bydła Pieniążka i Sadzika (23 IV 1667)", wariant="Dużyra [?], Duzyr")
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Uczciwy / Cechmistrz kowalski / Taksator", 17, "Taksator (Cechmistrz)", "Taksacja bydła Pieniążka i Sadzika (23 IV 1667)", wariant="Strzyżewski [?]")
add_mention("Słomkowski", "Paweł", "Kraśnik", "Uczciwy / Cechmistrz kowalski młodszy / Taksator", 17, "Taksator (Cechmistrz)", "Taksacja bydła Pieniążka i Sadzika (23 IV 1667)")
add_mention("Postrzygacz", "Stanisław", "Kraśnik", "Egzaktor kontrybucji lubelskiej", 17, "Wnioskodawca (Egzaktor)", "Wniosek o taksację cielęcia W. Sadzika za 13 złp 7 gr")
add_mention("Paszkowic", "Tomasz", "Kraśnik", "Egzaktor kontrybucji lubelskiej", 17, "Wnioskodawca (Egzaktor)", "Wniosek o taksację cielęcia W. Sadzika", wariant="Paszkowicz")
add_mention("Sadzik", "Wawrzyniec", "Kraśnik", "Dłużnik podatkowy", 17, "Dłużnik", "Zajęcie i taksacja cielęcia na 25 złp za zaległe 13 złp 7 gr")
add_mention("Pieniążek", "Andrzej", "Kraśnik", "Dłużnik podatkowy", 17, "Dłużnik", "Oszacowanie jałowicy na 18 złp")

# Skan 18
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Starszy cechmistrz kowalski", 18, "Wnioskodawca (Cechmistrz)", "Areszt drzewa A. Pieniążka w Budzyniu w imieniu cechu kowalskiego (23 IV 1667)", wariant="Strzyżewski [?]")
add_mention("Słomkowski", "Paweł", "Kraśnik", "Młodszy cechmistrz kowalski", 18, "Wnioskodawca (Cechmistrz)", "Areszt drzewa A. Pieniążka w Budzyniu")
add_mention("Pieniążek", "Andrzej", "Kraśnik / Budzyń", "Zbiegły dłużnik", 18, "Dłużnik", "Areszt jego drzewa w Budzyniu po opuszczeniu Kraśnika")
add_mention("Lęskowic", "Stanisław", "Kraśnik", "Ławnik kraśnicki / Dozorca aresztu", 18, "Dozorca sądowy", "Przyjęcie pod dozór zaaresztowanego drzewa Pieniążka", wariant="Sędkowic [?]")

# Skan 19
add_mention("Lęskowic", "Stanisław", "Kraśnik", "Ławnik / Dozorca", 19, "Dozorca sądowy", "Przyjęcie aresztu drzewa Pieniążka", wariant="Sędkowic [?]")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor miejski / Powód", 19, "Powód (Egzaktor)", "Proces przeciw rajcy Paczanowskiemu o składki (27 IV 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor miejski / Powód", 19, "Powód (Egzaktor)", "Proces przeciw rajcy Paczanowskiemu o składki", wariant="Zytomił [?]")
add_mention("Paczanowski", "Łukasz", "Kraśnik", "Sławetny / Stary rajca / Pozwany", 19, "Pozwany", "Spór z egzaktorami o zaległe składki publiczne")

# Skan 20
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Wnioskodawca", 20, "Wnioskodawca (Egzaktor)", "Wniosek o taksację żyta Paczanowskiego (27 IV 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor / Wnioskodawca", 20, "Wnioskodawca (Egzaktor)", "Wniosek o taksację żyta Paczanowskiego", wariant="Zytomił [?]")
add_mention("Paczanowski", "Łukasz", "Kraśnik", "Stary rajca / Dłużnik", 20, "Dłużnik", "Taksacja 2 kóp jego żyta na 4 złp 12 gr")
add_mention("Szygimoto", "Wojciech", "Kraśnik", "Uczciwy / Taksator przysięgły", 20, "Taksator", "Oszacowanie 2 kóp żyta Paczanowskiego na 4 złp 12 gr", wariant="Szygiło [?]")
add_mention("Sujzik", "Tomasz", "Kraśnik", "Uczciwy / Taksator przysięgły", 20, "Taksator", "Oszacowanie 2 kóp żyta Paczanowskiego na 4 złp 12 gr", wariant="Sujczyk [?]")

# Skan 21
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Wnioskodawca", 21, "Wnioskodawca (Egzaktor)", "Wniosek o taksację drewna z ogrodu M. Rożyńskiego (16 V 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor / Wnioskodawca", 21, "Wnioskodawca (Egzaktor)", "Wniosek o taksację drewna M. Rożyńskiego", wariant="Zytomił [?]")
add_mention("Rożyński", "Matyjasz", "Kraśnik", "Uczciwy / Dłużnik", 21, "Dłużnik", "Zajęcie drewna z jego ogrodu za składki")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Taksator", 21, "Taksator (Rajca)", "Delegowany do taksacji drewna Rożyńskiego (16 V 1667)")
add_mention("Kurzewic", "Wojciech", "Kraśnik", "Starszy / Taksator", 21, "Taksator", "Delegowany do taksacji drewna Rożyńskiego")
add_mention("Stryjewski", "Grzegorz", "Kraśnik", "Mieszczanin / Taksator", 21, "Taksator", "Delegowany do taksacji drewna Rożyńskiego", wariant="Strzyżewski [?]")

# Skan 22
add_mention("Bałaj", "Jan", "Kraśnik", "Uczciwy / Pozwany", 22, "Pozwany", "Dekret z 16 V 1667 r. w sprawie z egzaktorami", wariant="Bataj [?]")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor", 22, "Powód (Egzaktor)", "Sprawa z Janem Bałajem i wniosek o sprzedaż drewna Rożyńskiego")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor", 22, "Powód (Egzaktor)", "Sprawa z Janem Bałajem i wniosek o sprzedaż drewna Rożyńskiego", wariant="Zytomił [?]")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca rezydent / Relator", 22, "Taksator (Rajca)", "Relacja z taksacji drewna Matyjasza Rożyńskiego na 13 złp")
add_mention("Rożyński", "Matyjasz", "Kraśnik", "Dłużnik", 22, "Dłużnik", "Oszacowanie drewna na 13 złp")

# Skan 23
add_mention("Durzyr", "Marcin", "Kraśnik (Przedmieście)", "Powód", 23, "Powód", "Pozew przeciw Janowi Winiarzowi o pobicie i stratowanie chłopa (18 V 1667)", wariant="Duzyr")
add_mention("Winiarz", "Jan", "Kraśnik", "Pozwany", 23, "Pozwany", "Spór z Marcinem Duzyrem o poranienie chłopa (18 V 1667)")

# Skan 24
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Manifestujący", 24, "Powód (Egzaktor)", "Manifestacja przeciw Maciejowi Komiędze za złamanie intromisji (18 V 1667)")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor / Manifestujący", 24, "Powód (Egzaktor)", "Manifestacja przeciw Maciejowi Komiędze za złamanie intromisji", wariant="Zytomił [?]")
add_mention("Komięga", "Maciej", "Kraśnik", "Sławetny / Skazany buntownik", 24, "Skazany", "Skazany na więzienie i 30 złp kary za samowolne sianie na zajętym gruncie", wariant="Komissa [?]")

# Skan 25
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Dawny rajca / Manifestujący", 25, "Manifestujący", "Manifestacja gotowości przeciw egzaktorom Dubikowi i Zytomilowi (23 IV 1667)")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor", 25, "Pozwany w manifeście", "Niestawiennictwo na termin przeciw Marcinowi Sitarskiemu")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Egzaktor", 25, "Pozwany w manifeście", "Niestawiennictwo na termin przeciw Marcinowi Sitarskiemu", wariant="Zytomił [?]")
add_mention("Masiarczyk", "Sebastian", "Kraśnik", "Powód", 25, "Powód", "Skarga przeciw Zofii Kłopotowej o zniesławienie żony w dzień targowy (27 IV 1667)", wariant="Maślarczyk [?]")
add_mention("Kłopotowa", "Zofia", "Kraśnik", "Pozwana", 25, "Pozwana", "Spór z Sebastianem Masiarczykiem o obelgę (27 IV 1667)")

# Reconcile and build derived fields
for idx, p in enumerate(gen_data, 1):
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

with open("gen_data_j22_part1.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j22_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'])
    for p in gen_data:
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

print(f"Zapisano gen_data_j22_part1.json: {len(gen_data)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in gen_data)}")
