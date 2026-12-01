# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part8.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1679,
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

mentions = [
    # #176
    ("Sobiecki", "Stanisław", "Kraśnik", "Nowy mieszczanin (Civis)", 176, "Przyjęty do prawa miejskiego", "Przyjęcie do prawa miejskiego (Ius Civile) w 1679 r."),
    ("Kostka", "Wojciech", "Kraśnik", "Nowy mieszczanin (Civis)", 176, "Przyjęty do prawa miejskiego", "Przyjęcie do prawa miejskiego (Ius Civile) w 1679 r."),
    ("Cwieka", "Szczepan", "Kraśnik", "Nowy mieszczanin (Civis)", 176, "Przyjęty do prawa miejskiego", "Przyjęcie do prawa miejskiego (Ius Civile) w 1679 r.", "Ćwieka [?]"),
    ("Kwiatkowski", "Stanisław", "Kraśnik", "Nowy mieszczanin (Civis)", 176, "Przyjęty do prawa miejskiego", "Przyjęcie do prawa miejskiego (Ius Civile) w 1679 r."),

    # #177
    ("Mikowski", "Maciej", "Kraśnik", "Nowy mieszczanin / Instygator", 177, "Przyjęty do prawa miejskiego", "Przyjęcie do prawa miejskiego w 1679 r.", "Mikorski [?]"),
    ("Sitarski", "Marcin", "Kraśnik", "Burmistrz / Rajca", 177, "Świadek przyjęcia", "Obecny przy przyjęciu M. Mikowskiego."),
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca kraśnicki", 177, "Świadek przyjęcia", "Obecny przy przyjęciu M. Mikowskiego."),
    ("Krosnowski", "Jakub", "Kraśnik", "Mieszczanin", 177, "Świadek przyjęcia", "Obecny przy przyjęciu M. Mikowskiego."),
    ("Zogay", "Wojciech", "Kraśnik (Przedmieście)", "Przedmieszczanin / Świadek", 177, "Relator / Świadek", "Zeznał o pobiciu Żyda A. Gąsiorka pod gospodą E. Korzennika.", "Kogay"),
    ("Gąsiorek", "Abram", "Kraśnik", "Żyd kraśnicki", 177, "Poszkodowany", "Pobity za korę pod Łaźnią.", "Gąsiorowski [?]"),
    ("Korzennik", "Eliasz", "Kraśnik", "Żyd / Gospodarz gospody", 177, "Wzmiankowany", "Przed jego gospodą wszczęła się kłótnia."),

    # #178
    ("Tarzanowski", "Tomasz", "Kraśnik", "Świadek", 178, "Świadek", "Potwierdził zeznanie W. Zogaya.", "Baranowski [?]"),
    ("Lorkowic", "Mosiek", "Kraśnik", "Żyd kraśnicki", 178, "Aktor / Powód", "Wyrok przeciw winiarzowi J. Chudzikowi o gorzałkę.", "Borkowic [?]"),
    ("Chudzik", "Jan", "Kraśnik", "Winiarz", 178, "Pozwany / Skazany", "Skazany na zapłatę Żydowi Mośkowi i tydzień więzienia."),
    ("Świechowicz", "Walenty", "Kraśnik", "Aktor / Powód", 178, "Aktor / Powód", "Spór z G. Wolakiem o sprzedaż gruntu za 16 złp.", "Swiechowic [?]"),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 178, "Pozwany", "Spór z W. Świechowiczem o grunt."),

    # #179
    ("Świechowicz", "Walenty", "Kraśnik", "Aktor / Powód", 179, "Aktor / Powód", "Wyrok na 16 złp i 16 łokci płótna przeciw G. Wolakowi."),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 179, "Pozwany", "Nakaz zapłaty 16 złp i 16 łokci płótna W. Świechowiczowi."),
    ("Lisek", "Jakub", "Kraśnik", "Aktor / Powód", 179, "Aktor / Powód", "Spór z E. Waliszczyńską o chłopca służącego Jana."),
    ("Waliszczyńska", "Ewa", "Kraśnik", "Wdowa / Pozwana", 179, "Pozwana", "Spór z J. Liskiem o służbę chłopca.", "Waliszewska [?]"),
    ("Mikowski", "Maciej", "Kraśnik", "Instygator urzędu", 179, "Instygator / Powód", "Dylacja przeciw A. Skrzypkowej."),
    ("Skrzypkowa", "Anna", "Kraśnik", "Pozwana", 179, "Pozwana", "Pozwana przez instygatora M. Mikowskiego."),

    # #180
    ("Mikowski", "Maciej", "Kraśnik", "Instygator urzędu", 180, "Instygator / Powód", "Oskarżył M. Skrzypka o fałszywy korzec i rzucenie kamieniem w sługę."),
    ("Skrzypek", "Maciej", "Kraśnik", "Pozwany / Skazany", 180, "Skazany", "Skazany na tydzień więzienia i 12 grzywien za fałszywy korzec i napaść na sługę."),
    ("Wolak", "Grzegorz", "Kraśnik", "Sprzedający", 180, "Sprzedający", "Sprzedał ogródek z żoną Sumisławą W. Świechowiczowi za 20 złp."),
    ("Wolakowa", "Sumisława", "Kraśnik", "Małżonka G. Wolaka", 180, "Sprzedająca", "Sprzedała z mężem ogródek W. Świechowiczowi za 20 złp."),
    ("Świechowicz", "Walenty", "Kraśnik", "Kupujący", 180, "Kupujący", "Kupił ogródek od G. Wolaka za 20 złp."),

    # #181
    ("Świechowicz", "Walenty", "Kraśnik", "Kupujący", 181, "Kupujący", "Termin ostatniej raty na św. Jana."),
    ("Rymarzek", "Szczepan", "Kraśnik", "Aktor / Powód", 181, "Aktor / Powód", "Spór o miedzę z J. Robakiem."),
    ("Robak", "Józef", "Kraśnik", "Pozwany", 181, "Pozwany", "Spór o miedzę ze Sz. Rymarzkiem.", "Bobak [?]"),
    ("Wardęga", "Wojciech", "Kraśnik", "Aresztujący", 181, "Zakładający areszt", "Założył areszt na brata do rozprawy."),
    ("Kucharskówna", "Helena", "Kraśnik", "Aktorka / Powódka", 181, "Aktorka / Powódka", "Wyrok przeciw K. Pabianowskiej o kradzież chust.", "Kucharkowna [?]"),
    ("Pabianowska", "Katarzyna", "Kraśnik", "Pozwana", 181, "Pozwana", "Nakaz zwrotu skradzionych chust i płócien.", "Babiarzowa [?]"),

    # #182
    ("Świderski", "Bartłomiej", "Kraśnik", "Pozwany", 182, "Pozwany", "Protestacja Katarzyny z Sulisławic oraz wyrok dla służącej Marianny."),
    ("Marianna", "Marianna", "Trzebień / Kraśnik", "Służąca", 182, "Aktorka / Powódka", "Wyrok przeciw B. Świderskiemu o zniewagę."),
    ("Smul", "Smul", "Kraśnik", "Żyd kraśnicki", 182, "Aktor / Powód", "Spór z młynarzem W. Łazińskim odesłany do sądu wójtowskiego."),
    ("Łaziński", "Wojciech", "Kraśnik", "Młynarz", 182, "Pozwany", "Spór z Żydem Smulem."),
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 182, "Aktor / Powód", "Proces z J. Pieniążkiem o 2 korce słodu i szkodę w stodole.", "Koplikowicz"),
    ("Pieniążek", "Jan", "Kraśnik", "Pozwany", 182, "Pozwany", "Pozwany o 2 korce słodu przez Żyda Mośka."),

    # #183
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 183, "Aktor / Protestujący", "Wyrok vs J. Pieniążek; protestacja vs Janowa Winiarka."),
    ("Pieniążek", "Jan", "Kraśnik", "Pozwany", 183, "Pozwany", "Nakaz zwrotu 2 korców słodu i naprawy stodoły pod winą 5 grzywien."),
    ("Winiarz", "Grzegorz", "Kraśnik", "Gospodarz", 183, "Wzmiankowany", "W jego domu Janowa Winiarka lżyła Żyda Mośka."),
    ("Jasek", "Tomasz", "Kraśnik", "Pozwany", 183, "Pozwany", "Skarga o niewypłacone płótno i suknie W. Kołodziejowi.", "Jasiek [?]"),
    ("Kołodziej", "Wojciech", "Kraśnik", "Poszkodowany", 183, "Wzmiankowany", "Należało mu się płótno i suknie od T. Jaska."),

    # #184
    ("Ancel", "Ancel", "Kraśnik", "Żyd kraśnicki", 184, "Aktor / Powód", "Wyrok przeciw G. Pyzikowi o zatrzymanie konia."),
    ("Pyzik", "Grzegorz", "Kraśnik", "Pozwany / Skazany", 184, "Skazany", "Skazany na półtalara, 3 dni więzienia i wynagrodzenie szkody K. Troyczakowi.", "Pezik [?]"),
    ("Troyczak", "Krzysztof", "Kraśnik", "Poszkodowany", 184, "Wzmiankowany", "Należało mu się odszkodowanie za szkodę przez konia."),
    ("Chrzelewski", "Jan", "Kraśnik", "Burmistrz / Ławnik", 184, "Protestujący", "Protestacja przeciw J. Curelikowi o napaść z obuchem w domu Mośka Koplowica."),
    ("Curelik", "Józef", "Kraśnik", "Sprawca napaści", 184, "Obwiniony", "Rzucił się z obuchem na J. Chrzelewskiego.", "Kurelik [?]"),
    ("Ularowski", "Marek", "Kraśnik", "Żyd kraśnicki", 184, "Aktor / Powód", "Spór z J. Kłopotem o talar za słód i pszenicę."),
    ("Kłopot", "Jakub", "Kraśnik", "Pozwany", 184, "Pozwany", "Spór z Żydem M. Ularowskim."),

    # #185
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 185, "Aresztujący", "Areszt na zbożu J. Lisa na ćwierci Balajowskiej."),
    ("Lis", "Jakub", "Kraśnik (Przedmieście)", "Przedmieszczanin", 185, "Pozwany w areszcie", "Areszt jego zboża na ćwierci Balajowskiej."),
    ("Stadnicki", "Marcin", "Kraśnik", "Aktor / Powód", 185, "Aktor / Powód", "Przegrał spór z B. Hubką o zgubienie koni przez parobka."),
    ("Hubka", "Bartłomiej", "Modliborzyce", "Mieszkaniec Modliborzyc", 185, "Pozwany / Uwolniony", "Uwolniony od pozwu M. Stadnickiego o konie.", "Subka [?]"),
    ("Magierowski", "Stanisław", "Kraśnik", "Świadek", 185, "Świadek", "Zeznał na rzecz B. Hubki."),

    # #186
    ("Wilczek", "Bartłomiej", "Kraśnik", "Młynarz / Kontumax", 186, "Kontumax", "Skazany zaocznie z pozwu Żyda Feliksa."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 186, "Aktor / Powód", "Uzyskał kontumacje przeciw B. Wilczkowi i S. Kiliankowi."),
    ("Kilianek", "Sebastian", "Kraśnik", "Kontumax", 186, "Kontumax", "Skazany zaocznie na egzekucję na dobrach."),
    ("Pomoracki", "Augustyn", "Kraśnik", "Kanonik regularny", 186, "Manifestant", "Manifestacja przeciw G. Foxowi o dekret Trybunału Zamojskiego."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 186, "Pozwany w manifestacji", "Manifestacja ks. A. Pomorackiego o dekret trybunalski."),

    # #187
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 187, "Oblatujący", "Złożył oblatę dekretu komisarskiego S. Koniecpolskiego z 1672 r."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 187, "Oblatujący", "Złożył z G. Foxem oblatę dekretu komisarskiego."),
    ("Koniecpolski", "Stanisław", "Zamość / Koniecpol", "Starosta doliński", 187, "Wystawca dekretu", "Jego dekret komisarski z 25 VI 1672 r. wpisano do akt."),

    # #188
    ("Pomoracki", "Augustyn", "Kraśnik", "Kanonik regularny", 188, "Aktor / Powód", "Procesy z T. Jajczykiem (30 złp) i G. Foxem (dekret trybunalski)."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Pozwany", 188, "Pozwany", "Spór o 30 złp z ks. A. Pomorackim."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 188, "Pozwany", "Submisja według dekretu trybunalskiego."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 188, "Aktor / Powód", "Sprawy z G. Sadzikiem (12 złp) i Karolem (10 złp)."),
    ("Sadzik", "Grzegorz", "Kraśnik", "Pozwany", 188, "Pozwany", "Spór o 12 złp z Żydem Feliksem."),

    # #189 (dublet #188)
    ("Pomoracki", "Augustyn", "Kraśnik", "Kanonik regularny", 189, "Aktor / Powód", "Dublet mikrofilmu skanu #188."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 189, "Pozwany", "Dublet mikrofilmu skanu #188."),

    # #190
    ("Wolak", "Grzegorz", "Kraśnik", "Kontumax", 190, "Kontumax", "Skazany zaocznie na 5 złp dla Żyda Feliksa."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 190, "Aktor / Powód", "Uzyskał kontumację przeciw G. Wolakowi."),
    ("Wilczek", "Bartłomiej", "Kraśnik", "Młynarz / Kontumax", 190, "Kontumax", "Skazany zaocznie o arendę półtanka i 20 złp długu M. Dubielowicowi."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 190, "Aktor / Powód", "Uzyskał kontumację przeciw B. Wilczkowi."),
    ("Kresowski", "Jan", "Kraśnik", "Bedel przysięgły", 190, "Bedel sądowy", "Relacja z pozwu młynarza B. Wilczka."),

    # #191
    ("Sopelka", "Marcin", "Kraśnik", "Strona", 191, "Strona", "Bójka z Młynarzem w domu żydowskim podczas picia gorzałki."),
    ("Kłopotek", "Jakub", "Kraśnik (Przedmieście)", "Przedmieszczanin / Świadek", 191, "Świadek", "Zeznał o bójce M. Sopelki z Młynarzem."),
    ("Baczek", "Tomasz", "Kraśnik", "Świadek", 191, "Świadek", "Potwierdził zeznanie J. Kłopotka.", "Bączek [?]"),
    ("Więzikowic", "Szymon", "Kraśnik", "Aktor / Powód", 191, "Aktor / Powód", "Dylacja z Kanaszkiem."),
    ("Kanaszek", "Wojciech", "Kraśnik", "Pozwany", 191, "Pozwany", "Spór z Sz. Więzikowicem.", "Kanasiek [?]"),
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 191, "Aktor / Powód", "Skarga przeciw Sobotce alias Rożniatowskiemu o rabunek w czasie trwogi."),
    ("Sobotka", "Sobotka", "Kraśnik", "Pozwany (alias Rożniatowski)", 191, "Pozwany", "Oskarżony o rabunek domu Żyda M. Koplika w czasie trwogi.", "Rożniatowski [Rozniatowski?]"),

    # #192
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 192, "Aktor / Powód", "Nakaz okazania rejestru strat wojennych; skarga vs M. Szypska."),
    ("Sobotka", "Sobotka", "Kraśnik", "Pozwany", 192, "Pozwany", "Zaprzeczył rabunkowi domu Żyda M. Koplika."),
    ("Szypska", "Maciej", "Kraśnik", "Pozwany", 192, "Pozwany", "Oskarżony o zrabowanie 3 garców gorzałki i 6 garców żyta w czasie trwogi.", "Szyszka [?]"),
    ("Wolak", "Jakub", "Kraśnik", "Wzmiankowany", 192, "Wzmiankowany", "Wzmiankowany w sprawie rabunku podczas trwogi."),

    # #193
    ("Wolski", "Jakub", "Kraśnik", "Mieszczanin / Świadek", 193, "Świadek", "Zeznał o niesieniu garców gorzałczanych Żyda Mośka przez Partykę i Macala podczas trwogi tatarskiej.", "Wolak [?]"),
    ("Zając", "Tomasz", "Kraśnik", "Wzmiankowany", 193, "Wzmiankowany", "Wzmiankowany w zeznaniu J. Wolskiego."),

    # #194
    ("Wolski", "Jakub", "Kraśnik", "Mieszczanin / Świadek", 194, "Świadek", "Dokończenie zeznania dla Żyda Mośka."),
    ("Butka", "Wojciech", "Kraśnik", "Świadek", 194, "Świadek", "Zeznał o pobycie Partyki i Macala u Winiarki Kołodziejowej."),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 194, "Pozwany", "Spór z Żydem Mośkiem o koła od wozu."),

    # #195
    ("Różyński", "Paweł", "Kraśnik", "Aktor / Protestujący", 195, "Aktor / Protestujący", "Proces i protestacja przeciw G. Stryjowskiemu o pobicie i zniewagę."),
    ("Stryjowski", "Grzegorz", "Kraśnik", "Pozwany", 195, "Pozwany", "Pozwany przez P. Różyńskiego o pobicie i zniewagę.", "Strzegowski [?]"),
    ("Brzęczek", "Maciej", "Kraśnik", "Kontumax", 195, "Kontumax", "Kontumacja o dług według relacji woźnego J. Kresowskiego.", "Brezaczek [?]"),
    ("Kresowski", "Jan", "Kraśnik", "Woźny / Bedel", 195, "Woźny sądowy", "Relacja w sprawie M. Brzęczka."),
    ("Sobol", "Jakub", "Kraśnik (Przedmieście)", "Przedmieszczanin / Świadek", 195, "Świadek", "Zeznał dla P. Różyńskiego o bójce w gospodzie."),

    # #196
    ("Różyński", "Jan", "Kraśnik", "Świadek", 196, "Świadek", "Zeznał w sprawie P. Różyńskiego."),
    ("Różyński", "Paweł", "Kraśnik", "Aktor / Powód", 196, "Aktor / Powód", "Dylacja z G. Stryjowskim."),
    ("Stryjowski", "Grzegorz", "Kraśnik", "Pozwany", 196, "Pozwany", "Spór z P. Różyńskim."),
    ("Smoczek", "Jan", "Kraśnik", "Aktor / Powód", 196, "Aktor / Powód", "Dylacja z J. Wojtalikiem.", "Smoszek [?]"),
    ("Wojtalik", "Jakub", "Kraśnik", "Pozwany", 196, "Pozwany", "Spór z J. Smoczkiem."),
    ("Panek", "Andrzej", "Kraśnik", "Aktor / Powód", 196, "Aktor / Powód", "Dwie sprawy przeciw T. Jaszkowi o 45 snopów żyta i owsa."),
    ("Jaszek", "Tomasz", "Kraśnik", "Pozwany", 196, "Pozwany", "Pozwany przez A. Panka o 45 snopów żyta i owsa.", "Jasiek [?]"),

    # #197
    ("Panek", "Andrzej", "Kraśnik", "Aktor / Powód", 197, "Aktor / Powód", "Zeznanie M. Słabka na jego rzecz."),
    ("Jaszek", "Tomasz", "Kraśnik", "Pozwany", 197, "Pozwany", "Zeznanie parobka G. Kłopotka na jego rzecz."),
    ("Słabek", "Maciej", "Kraśnik", "Świadek", 197, "Świadek", "Zeznał dla A. Panka o wywozie żyta i owsa.", "Stabek [?]"),
    ("Kłopotek", "Grzegorz", "Kraśnik", "Parobek T. Jaszka / Świadek", 197, "Świadek", "Zeznał dla T. Jaszka, że wozili własne zboże."),

    # #198
    ("Skrzypek", "Maciej", "Kraśnik", "Aktor / Powód", 198, "Aktor / Powód", "Spór z T. Jaszkiem o żyto przy miedzy Wójtowskiej."),
    ("Jaszek", "Tomasz", "Kraśnik", "Pozwany", 198, "Pozwany", "Pozwany przez M. Skrzypka o żyto."),
    ("Potocki", "Marcin", "Kraśnik", "Aktor / Powód", 198, "Aktor / Powód", "Spór z M. Skrzypkiem o rzeczy z komory."),
    ("Smoczek", "Jan", "Kraśnik", "Aktor / Powód", 198, "Aktor / Powód", "Zeznanie T. Jajczyka w sprawie 40 złp u Wojtalika.", "Smoszek [?]"),
    ("Jajczyk", "Tomasz", "Kraśnik", "Świadek", 198, "Świadek", "Zeznał dla J. Smoczka o długu 40 złp u Wojtalika."),
    ("Wojtalik", "Jakub", "Kraśnik", "Dłużnik", 198, "Wzmiankowany", "Obiecał zapłacić 40 złp w ratach."),

    # #199
    ("Wardęga", "Wojciech", "Kraśnik", "Aktor / Powód", 199, "Aktor / Powód", "Spór z M. Stadnickim, W. Kieleńskim i B. Rodzonkiem o szkodę w owsie."),
    ("Stadnicki", "Marcin", "Kraśnik", "Pozwany", 199, "Pozwany", "Pozwany przez W. Wardęgę o szkodę w owsie."),
    ("Kieleński", "Wawrzyniec", "Kraśnik", "Pozwany", 199, "Pozwany", "Pozwany przez W. Wardęgę o szkodę w owsie."),
    ("Rodzonek", "Bartłomiej", "Kraśnik", "Pozwany", 199, "Pozwany", "Pozwany przez W. Wardęgę o szkodę w owsie."),
    ("Panek", "Andrzej", "Kraśnik", "Aktor / Powód", 199, "Aktor / Powód", "Zeznanie T. Dębskiego na jego rzecz."),
    ("Dębski", "Tomasz", "Kraśnik", "Parobek / Świadek", 199, "Świadek", "Zeznał dla A. Panka o zabraniu owsa przez Jaszka."),

    # #200
    ("Jaszek", "Tomasz", "Kraśnik", "Pozwany", 200, "Pozwany", "Zeznanie W. Dudka na jego rzecz; nakaz stawienia parobka."),
    ("Dudek", "Wawrzyniec", "Kraśnik", "Świadek", 200, "Świadek", "Zeznał o nocnym wywozie zboża w sprawie T. Jaszka."),
    ("Kłopot", "Jakub", "Kraśnik", "Wzmiankowany", 200, "Wzmiankowany", "Jechał na drugim wozie z Żydem."),
    ("Panek", "Andrzej", "Kraśnik", "Aktor / Powód", 200, "Aktor / Powód", "Proces o 45 snopów żyta."),
    ("Okuń", "Jan", "Kraśnik", "Kontumax", 200, "Kontumax", "Skazany zaocznie z instancji M. Skrzypka."),
    ("Skrzypek", "Maciej", "Kraśnik", "Aktor / Powód", 200, "Aktor / Powód", "Uzyskał kontumację przeciw J. Okuniowi.")
]

for m in mentions:
    add_mention(*m)

reconciled = []
seen_keys = {}

for p in gen_data:
    key = (p["nazwisko"].strip(), p["imie"].strip(), p["miejsce"].strip())
    if key in seen_keys:
        target = seen_keys[key]
        for s in p["skany_list"]:
            if s not in target["skany_list"]:
                target["skany_list"].append(s)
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

with open("gen_data_j21_part8.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part8.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
