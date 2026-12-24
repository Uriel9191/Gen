# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j22_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j22_part3.json", "r", encoding="utf-8") as f:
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

# Skan 51
add_mention("Dubaj", "Sebastian", "Kraśnik (Przedmieście)", "Uczciwy / Przedmieszczanin / Powód", 51, "Powód", "Pozew przeciw Tomaszowi Starybratowi o zabór żyta z kóp (15 VII 1667)")
add_mention("Starybrat", "Tomasz", "Kraśnik (Przedmieście)", "Przedmieszczanin / Skazany", 51, "Skazany", "Skazany na areszt i 5 grzywien za zabór żyta S. Dubajowi")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 51, "Powód (Instygator)", "Kolejny pozew przeciw Michałowi Dubikowi")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Pozwany", 51, "Pozwany", "Pozew instygatora o składki")

# Skan 52
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 52, "Powód (Instygator)", "Zarzuty przeciw Michałowi Dubikowi o niewybieranie składek")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Pozwany", 52, "Pozwany", "Nakaz natychmiastowego poboru składek od Żydów i mieszczan")
add_mention("Świątek", "Kasper", "Kraśnik", "Powód", 52, "Powód", "Pozew przeciw Bartłomiejowi Kowaliczkowi o zaoranie ogrodu (15 VII 1667)")
add_mention("Kowaliczek", "Bartłomiej", "Kraśnik", "Pozwany", 52, "Pozwany", "Spór z Kasprem Świątkiem o ogród", wariant="Kowalik [?]")

# Skan 53
add_mention("Świątek", "Kasper", "Kraśnik", "Powód", 53, "Powód", "Wyrok przyznający plony z ogrodu od B. Kowaliczka")
add_mention("Kowaliczek", "Bartłomiej", "Kraśnik", "Pozwany", 53, "Pozwany", "Kara 2 grzywien na suplement podymnego za zaoranie cudzego ogrodu", wariant="Kowalik [?]")
add_mention("Balusik", "Sebastian", "Kraśnik", "Opiekun sierot / Skazany", 53, "Strona (Opiekun)", "Spór opiekunów sierot przeciw Krzysztofowi Troyczakowi")
add_mention("Grymuza", "Jan", "Kraśnik", "Opiekun sierot / Skazany", 53, "Strona (Opiekun)", "Spór opiekunów sierot przeciw Krzysztofowi Troyczakowi", wariant="Grymuszka")
add_mention("Wzgorkowic", "Sebastian", "Kraśnik", "Opiekun sierot / Skazany", 53, "Strona (Opiekun)", "Spór opiekunów sierot przeciw Krzysztofowi Troyczakowi", wariant="Wzgorek [?]")
add_mention("Troycak", "Krzysztof", "Kraśnik", "Pozwany", 53, "Pozwany", "Spór z opiekunami sierot odesłany z sądu wójtowskiego", wariant="Troyczak")

# Skan 54
add_mention("Grymuza", "Jan", "Kraśnik", "Opiekun sierot / Skazany", 54, "Skazany", "Kara więzienia i 5 grzywien za pozywanie przed niewłaściwy sąd", wariant="Grymuszka")
add_mention("Balusik", "Sebastian", "Kraśnik", "Opiekun sierot / Skazany", 54, "Skazany", "Kara więzienia i 5 grzywien za pozywanie przed sąd wójtowski")
add_mention("Wzgorkowic", "Sebastian", "Kraśnik", "Opiekun sierot / Skazany", 54, "Skazany", "Kara więzienia i 5 grzywien za pozywanie przed sąd wójtowski", wariant="Wzgorek [?]")
add_mention("Troycak", "Krzysztof", "Kraśnik", "Posiadacz gruntu", 54, "Pozwany", "Utrzymanie przy posesji gruntu sierocego", wariant="Troyczak")
add_mention("Instygator sądowy", "[Urzędnik]", "Kraśnik", "Instygator / Powód", 54, "Powód (Instygator)", "Sprawa przeciw Marcinowi Sitarskiemu i Maciejowi Komiędze (16 VII 1667)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Dawny rajca / Pozwany", 54, "Pozwany", "Nakaz zapłaty zaległych składek do zachodu słońca")
add_mention("Komięga", "Maciej", "Kraśnik", "Pozwany", 54, "Contumax", "Niestawiennictwo w sprawie składek (16 VII 1667)")

# Skan 55
add_mention("Dużyło", "Jakub", "Kraśnik", "Sługa urzędu / Relator", 55, "Urzędnik (Woźny)", "Relacja z pozwów przeciw Dubikowi, Bałajowi i Komiędze (16 VII 1667)", wariant="Ruczyło [?]")
add_mention("Dubiko", "Michał", "Kraśnik", "Egzaktor / Contumax", 55, "Contumax", "Zaoczne skazanie w sprawie skarbowej")
add_mention("Bałaj", "Jan", "Kraśnik (Przedmieście)", "Przedmieszczanin / Contumax", 55, "Contumax", "Nakaz uwięzienia do złożenia kaucji za kontrybucje", wariant="Bataj [?]")
add_mention("Komięga", "Maciej", "Kraśnik", "Contumax", 55, "Contumax", "Niestawiennictwo w sprawie składek")

# Skan 56
add_mention("Komięga", "Maciej", "Kraśnik", "Contumax", 56, "Contumax", "Nakaz uwięzienia przez woźnego")
add_mention("Kederkina", "Maryna", "Kraśnik", "Wdowa / Powódka", 56, "Powódka", "Pozew przeciw Matyjaszowi Pielińskiemu o zajęcie ogrodu (30 VII 1667)", wariant="Kederkowa [?]")
add_mention("Pieliński", "Matyjasz", "Kraśnik", "Uczciwy / Pozwany", 56, "Pozwany", "Obrona praw do ogrodu na podstawie karty od Matyjasza Zytomila", wariant="Pielinski [?]")
add_mention("Zytomil", "Matyjasz", "Kraśnik", "Zbywca", 56, "Wzmiankowany", "Wskazany jako sprzedawca ogrodu M. Pielińskiemu")

# Skan 57
add_mention("Dużyło", "Jakub", "Kraśnik", "Sługa urzędu / Relator", 57, "Urzędnik (Woźny)", "Relacja z aresztu zboża w ogrodzie M. Pielińskiego (30 VII 1667)")
add_mention("Pieliński", "Matyjasz", "Kraśnik", "Pozwany", 57, "Pozwany", "Areszt zboża w ogrodzie pod karą 14 grzywien")
add_mention("Kederkina", "Maryna", "Kraśnik", "Powódka", 57, "Powódka", "Zabezpieczenie zboża na ogrodzie", wariant="Kederkowa [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 57, "Powód", "Spór z Grzegorzem Foxem o szkody wyrządzone przez bydło (5 IX 1667)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Rajca / Powód i Pozwany", 57, "Pozwany / Powód", "Spór z Sitarskim o szkody; pozew przeciw prokonsulowi St. Nawrockiemu (20 IX 1667)")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Prokonsul / Pozwany", 57, "Pozwany (Prokonsul)", "Pozew rajcy Grzegorza Foxa (20 IX 1667)")

# Skan 58
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Ustępujący prokonsul", 58, "Urzędnik (Prokonsul)", "Złożenie urzędu prokonsula na rzecz Grzegorza Foxa (24 IX 1667)")
add_mention("Fox", "Grzegorz", "Kraśnik", "Nowy prokonsul", 58, "Urzędnik (Prokonsul)", "Objęcie urzędu prokonsula kraśnickiego i odebranie pieczęci (24 IX 1667)")

# Skan 59 (1799)
add_mention("Chruścielewski", "Błażej", "Kraśnik", "Sławetny / Wójt kraśnicki (1799)", 59, "Kwitowany (Wójt)", "Spłata 250 złp Bractwu Różańca Św. za dom pisarza Świerczyńskiego (1 V 1799)")
add_mention("Gąska", "Jakób", "Kraśnik", "Sławetny / Prezydent kraśnicki (1799)", 59, "Kwitowany (Prezydent)", "Spłata 250 złp Bractwu Różańca Św. (1 V 1799)")
add_mention("Wilczyński", "Marcin", "Kraśnik", "Sławetny / Urzędnik miejski (Prezydent)", 59, "Kwitowany (Urzędnik)", "Spłata 250 złp Bractwu Różańca Św. (1 V 1799)")
add_mention("Pilaszkiewicz", "Walenty", "Kraśnik", "Sławetny / Urzędnik miejski (Prezydent)", 59, "Kwitowany (Urzędnik)", "Spłata 250 złp Bractwu Różańca Św. (1 V 1799)")
add_mention("Sadowski", "Stanisław", "Kraśnik", "Sławetny / Urzędnik miejski (Prezydent)", 59, "Kwitowany (Urzędnik)", "Spłata 250 złp Bractwu Różańca Św. (1 V 1799)")
add_mention("Świerczyński", "Jakób", "Kraśnik", "Szlachetny / Pisarz miejski kraśnicki", 59, "Beneficjent", "Zakup dla niego domu z placem ze środków pożyczonych w Bractwie")
add_mention("Cieszkowski", "Antoni", "Kraśnik", "Ksiądz (KRL) / Promotor Bractwa Różańca Św.", 59, "Kwitujący (Promotor)", "Wystawienie kwitacji na 250 złp w konwencie (1 V 1799)", wariant="Cieślikowski [?], Ciespiskowski [?]")
add_mention("Pilaszkiewicz", "Wojciech", "Kraśnik", "Podskarbi Bractwa Różańca Św.", 59, "Kwitujący (Podskarbi)", "Podpisanie kwitacji na 250 złp (1 V 1799)")

# Skan 60 (1799)
add_mention("Potkiewicz", "Walenty", "Kraśnik", "Syn / Kwitujący", 60, "Kwitujący", "Kwit na 100 złp otrzymanych od rodziców na poczet sukcesji (8 IV 1799)")
add_mention("Potkiewicz", "Jan", "Kraśnik", "Ojciec / Kwitowany", 60, "Kwitowany", "Wypłata 100 złp synowi Walentemu (8 IV 1799)")
add_mention("Potkiewiczowa", "Apolonia z Karwankiewiczów", "Kraśnik", "Matka / Kwitowana", 60, "Kwitowana", "Wypłata 100 złp synowi Walentemu (8 IV 1799)")
add_mention("Wilczyński", "J.", "Kraśnik", "Urzędnik przyjmujący akt", 60, "Urzędnik", "Poświadczenie kwitu Walentego Potkiewicza (Coram me)")

# Skan 61 (1800)
add_mention("Lejzorowicz", "Szmulko", "Kraśnik", "Żyd / Obywatel / Sprzedawca", 61, "Sprzedawca", "Sprzedaż pustego placu za drogą tylną zięciowi Jakóbowi Dawidowiczowi (14 VIII 1800)")
add_mention("Krawiec", "Herszko", "Kraśnik", "Żyd / Właściciel sąsiedniej posesji", 61, "Sąsiad", "Sąsiedztwo sprzedawanego placu (14 VIII 1800)")
add_mention("Abramowicz", "Gecel", "Kraśnik", "Żyd / Szynkarz / Sąsiad", 61, "Sąsiad", "Sąsiedztwo sprzedawanego placu (14 VIII 1800)")
add_mention("Czapnik", "Mendel Abramowicz", "Kraśnik", "Żyd / Czapnik / Sąsiad", 61, "Sąsiad", "Wzmiankowana chałupa graniczna (14 VIII 1800)")
add_mention("Dawidowicz", "Jakób", "Kraśnik", "Żyd / Zięć Szmulka / Nabywca", 61, "Nabywca", "Nabycie placu o wymiarach 16 na 36 łokci (14 VIII 1800)")

# Skan 62 (1801)
add_mention("Wilk", "Wojciech", "Kraśnik", "Kwitujący", 62, "Kwitujący", "Odbiór 20 złp od brata Wawrzyńca i zrzeczenie się praw do działu (2 I 1801)")
add_mention("Wilk", "Wawrzyniec", "Kraśnik", "Brat / Kwitowany", 62, "Kwitowany", "Spłata brata Wojciecha kwotą 20 złp (2 I 1801)")

# Skan 63 (1805)
add_mention("Pielach", "Maciej", "Kraśnik", "Szewc / Obywatel / Wystawca ewikcji", 63, "Wystawca ewikcji", "Zabezpieczenie 300 złp na domu Nr 210 dla małoletniej córki Maryanny (7 V 1805)")
add_mention("Pielachowa", "Jadwiga z Zdybiów", "Kraśnik", "Małżonka Macieja / Wystawczyni ewikcji", 63, "Wystawczyni ewikcji", "Wspólna ewikcja na 300 złp na domu Nr 210 (7 V 1805)")
add_mention("Łukasik", "Szymon", "Kraśnik", "Wierzyciel / Kontrahent", 63, "Kontrahent", "Przekazanie 300 złp na ewikcję małżonkom Pielachom (7 V 1805)")
add_mention("Pielachówna", "Maryanna", "Kraśnik", "Małoletnia córka Macieja i Elżbiety", 63, "Beneficjentka", "Zabezpieczenie jej posagu w wysokości 300 złp")
add_mention("Pielachowa", "Elżbieta", "Kraśnik", "Zmarła 1. żona Macieja", 63, "Zmarła", "Wzmiankowana jako matka małoletniej Maryanny")
add_mention("Żebro", "Andrzej", "Kraśnik", "Dawny właściciel domu Nr 210", 63, "Zbywca", "Sprzedaż domu i ogrodu Nr 210 małżonkom Pielachom")
add_mention("Żebrowa", "Tekla z Teperów", "Kraśnik", "Dawna właścicielka domu Nr 210", 63, "Zbywczyni", "Wspólna sprzedaż domu Nr 210 z mężem Andrzejem")
add_mention("Zdybiel", "Wawrzyniec", "Kraśnik", "Świadek tabularny", 63, "Świadek", "Podpisanie aktu ewikcji z 7 V 1805 r.")
add_mention("Teper", "Józef", "Kraśnik", "Świadek tabularny", 63, "Świadek", "Podpisanie aktu ewikcji z 7 V 1805 r.", wariant="Teper [?]")
add_mention("Sierpiński", "[Urzędnik]", "Kraśnik", "Urzędnik sądowy", 63, "Urzędnik", "Poświadczenie ewikcji z 7 V 1805 r. (Coram Me)")

# Skan 64 (1799)
add_mention("Bubaczek", "Maciej", "Kraśnik", "Zmarły właściciel domu", 64, "Zmarły", "Wycena jego domu pod Nr 20 na 150 złp (9 I 1799)", wariant="Bubałek [?]")
add_mention("Gąska", "Jakób", "Kraśnik", "Taksator", 64, "Taksator", "Oszacowanie domu po zm. Macieju Bubaczku na 150 złp (9 I 1799)")
add_mention("Sadowski", "Stanisław", "Kraśnik", "Taksator", 64, "Taksator", "Oszacowanie domu po zm. Macieju Bubaczku na 150 złp (9 I 1799)")
add_mention("Białach", "Paweł", "Kraśnik", "Taksator", 64, "Taksator", "Oszacowanie domu po zm. Macieju Bubaczku na 150 złp (9 I 1799)")
add_mention("Brudkowski", "Szymon", "Kraśnik", "Majster ciesielski (Magister Ciesielski) / Taksator", 64, "Taksator (Cieśla)", "Oszacowanie domu po zm. Macieju Bubaczku na 150 złp (9 I 1799)")

# Skan 65 (1798)
add_mention("Pielaszkiewiczowa", "Łucya", "Kraśnik", "Wdowa (1mo voto Pielaszkiewiczowa, 2do voto Grzybkowa)", 65, "Zeznająca", "Zrzeczenie się praw do połowy chałupy Nr 171 na rzecz syna Walentego (20 X 1798)")
add_mention("Pielaszkiewicz", "Marcin", "Kraśnik", "Zmarły 1. mąż Łucyi", 65, "Zmarły", "Wzmiankowany jako zmarły ojciec Walentego")
add_mention("Grzybek", "Józef", "Kraśnik", "2. mąż Łucyi", 65, "Asystujący (mąż)", "Wspólne oświadczenie z żoną Łucyą (20 X 1798)")
add_mention("Pielaszkiewicz", "Walenty", "Kraśnik", "Syn Marcina i Łucyi", 65, "Beneficjent", "Zachowanie wyłącznych praw do połowy chałupy Nr 171")
add_mention("Gąska", "Jakób", "Kraśnik", "Świadek", 65, "Świadek", "Podpisanie oświadczenia z 20 X 1798 r.")
add_mention("Pilaszkiewicz", "Wojciech", "Kraśnik", "Świadek", 65, "Świadek", "Podpisanie oświadczenia z 20 X 1798 r.", wariant="Pielaszkiewicz")

# Skan 66 (1799)
add_mention("Janoszek", "Jędrzej", "Kraśnik (Zarzecze)", "Dłużnik", 66, "Dłużnik", "Skrypt dłużny na 80 złp z depozytu sierocego na 5% rocznie na domu Nr 240 (22 IV 1799)")
add_mention("Koza", "Józef", "Kraśnik (Zarzecze)", "Zmarły przedmieszczanin", 66, "Zmarły", "Wzmiankowany jako zmarły ojciec sierot (kapitał 80 złp)")
add_mention("Gąska", "Jakób", "Kraśnik", "Świadek", 66, "Świadek", "Poświadczenie skryptu Jędrzeja Janoszka (22 IV 1799)")

# Skan 67 (1799)
add_mention("Grądka", "Aleksander", "Kraśnik (Zarzecze)", "Przedmieszczanin / Nabywca", 67, "Nabywca", "Kupno chałupy Nr 104 w Miedziance za 150 złp (10 I 1799)", wariant="Grądek [?]")
add_mention("Grądkowa", "Maryanna", "Kraśnik (Zarzecze)", "Małżonka Aleksandra / Nabywczyni", 67, "Nabywczyni", "Wspólne kupno chałupy Nr 104 (10 I 1799)")
add_mention("Grzymek", "Franciszek", "Kraśnik (Zarzecze)", "Zmarły właściciel", 67, "Zmarły", "Wzmiankowany przy sprzedaży chałupy Nr 104", wariant="Grzymek [?]")
add_mention("Rachoń", "Jędrzej", "Kraśnik (Zarzecze)", "Sąsiad", 67, "Sąsiad", "Sąsiedztwo chałupy Nr 104 w Miedziance")
add_mention("Szubartowska", "Maryanna z Chodunków", "Kraśnik / Wierzbica", "1mo voto Szubartowska, 2do voto Kowalska", 67, "Uprawniona do spłaty", "Otrzymanie 75 złp z taksy chałupy Nr 104")
add_mention("Szubartowski", "Maciej", "Kraśnik", "Zmarły 1. mąż Maryanny", 67, "Zmarły", "Wzmiankowany jako zmarły ojciec Zuzanny")
add_mention("Kowalski", "Antoni", "Wierzbica", "2. mąż Maryanny z Chodunków", 67, "Wzmiankowany (mąż)", "Wzmiankowany w zapisie spłaty")
add_mention("Szubartowska", "Zuzanna", "Kraśnik", "Nieobecna od 8 lat córka", 67, "Uprawniona do spłaty", "Zabezpieczenie dla niej 75 złp w depozycie")
add_mention("Chruścielewski", "Błażej", "Kraśnik", "Świadek", 67, "Świadek", "Podpisanie aktu z 10 I 1799 r.")
add_mention("Gąska", "Jakób", "Kraśnik", "Świadek", 67, "Świadek", "Podpisanie aktu z 10 I 1799 r.")

# Skan 68 (1799)
add_mention("Pawlicka", "Sebastianowa", "Kraśnik (Podlesie)", "Wdowa / Dłużniczka", 68, "Dłużniczka", "Asekuracja dłużna na 24 złp dla Żyda Januka Aronowicza (15 III 1799)")
add_mention("Aronowicz", "Januk", "Kraśnik", "Starozakonny / Wierzyciel", 68, "Wierzyciel", "Wierzyciel wdowy Pawlickiej na sumę 24 złp (15 III 1799)")

# Skan 69 (1805)
add_mention("Szydłowski", "Piotr", "Kraśnik", "Obywatel / Powód", 69, "Powód", "Uzyskanie wyroku zaocznego na 147 złp przeciw Sz. Barankiewiczowi (20 VI 1805)", wariant="Szejtowski [?]")
add_mention("Barankiewicz", "Szymon", "Kraśnik", "Obywatel / Pozwany (Contumax)", 69, "Contumax", "Wyrok zaoczny nakazujący zapłatę 147 złp w 14 dni (20 VI 1805)")
add_mention("Kramota", "Franciszek", "Kraśnik", "Urzędnik sądowy / Justycjariusz", 69, "Urzędnik (Justycjariusz)", "Wydanie i ingrosacja dekretu z 20 VI i 3 IX 1805 r.", wariant="Krawota [?]")
add_mention("Sierpiński", "[Urzędnik]", "Kraśnik", "Urzędnik sądowy", 69, "Urzędnik", "Podpis na dokumencie z 1805 r.")

# Skan 70 (1805)
add_mention("Szydłowski", "Piotr", "Kraśnik", "Powód", 70, "Powód", "Adnotacja dekretu z 20 VI 1805 r. (opłata stemplowa 15 kr.)", wariant="Szejtowski [?]")
add_mention("Barankiewicz", "Szymon", "Kraśnik", "Pozwany", 70, "Pozwany", "Adnotacja dekretu z 20 VI 1805 r.")

# Skan 71 (1806)
add_mention("Szulik", "Franciszek", "Kraśnik", "Wystawca ewikcji", 71, "Wystawca ewikcji", "Ewikcja na 200 złp dla małoletnich sióstr na domu Nr 110 (22 IV 1806)", wariant="Julik [?]")
add_mention("Szulikówna", "Katarzyna", "Kraśnik", "Małoletnia siostra Franciszka", 71, "Beneficjentka", "Zabezpieczenie kapitału 200 złp na 10% rocznie", wariant="Julikówna [?]")
add_mention("Szulikówna", "Maryanna", "Kraśnik", "Małoletnia siostra Franciszka", 71, "Beneficjentka", "Zabezpieczenie kapitału 200 złp na 10% rocznie", wariant="Julikówna [?]")
add_mention("Łukasik", "Szymon", "Kraśnik", "Zaręczyciel (Poręczyciel)", 71, "Poręczyciel", "Poręczenie za Franciszka Szulika na 200 złp (22 IV 1806)")
add_mention("Potkiewicz", "Walenty", "Kraśnik", "Świadek", 71, "Świadek", "Podpisanie ewikcji z 22 IV 1806 r.")
add_mention("Pielach", "Jan", "Kraśnik", "Świadek", 71, "Świadek", "Podpisanie ewikcji z 22 IV 1806 r.")
add_mention("Okoń", "Antoni", "Kraśnik", "Świadek", 71, "Świadek", "Podpisanie ewikcji z 22 IV 1806 r.")

# Skan 72 (1797 / 1806)
add_mention("Leyzor", "Henryk", "Kraśnik", "Starozakonny / Wnioskodawca", 72, "Wnioskodawca", "Wizja i pomiar gruntu oraz pustego placu (15 II 1797)")
add_mention("Herckowicz", "Ajsyk", "Kraśnik", "Starozakonny / Sąsiad", 72, "Sąsiad", "Sąsiedztwo mierzonego gruntu (15 II 1797)")
add_mention("Leyzerowicz", "Berek", "Kraśnik", "Starozakonny / Sąsiad", 72, "Sąsiad", "Sąsiedztwo mierzonego gruntu (15 II 1797)")
add_mention("Krawiec", "Herszko", "Kraśnik", "Żyd / Sąsiad", 72, "Sąsiad", "Sąsiedztwo pustego placu (15 II 1797)")
add_mention("Symchowa", "[Żydówka]", "Kraśnik", "Żydówka / Sąsiadka", 72, "Sąsiadka", "Sąsiedztwo pustego placu (15 II 1797)")
add_mention("Czapnik", "Mendel Abramowicz", "Kraśnik", "Żyd / Czapnik / Sąsiad", 72, "Sąsiad", "Chałupa graniczna przy placu (15 II 1797)")
add_mention("Chruścielewski", "Błażej", "Kraśnik", "Wójt kraśnicki (1797)", 72, "Urzędnik (Wójt)", "Przeprowadzenie wizji gruntowej (15 II 1797)")
add_mention("Pilaszkiewicz", "Walenty", "Kraśnik", "Prezydent kraśnicki (1797)", 72, "Urzędnik (Prezydent)", "Przeprowadzenie wizji gruntowej (15 II 1797)")
add_mention("Gąska", "Jakób", "Kraśnik", "Prezydent (1797)", 72, "Urzędnik (Prezydent)", "Przeprowadzenie wizji gruntowej (15 II 1797)")
add_mention("Sadowski", "Stanisław", "Kraśnik", "Prezydent (1797)", 72, "Urzędnik (Prezydent)", "Przeprowadzenie wizji gruntowej (15 II 1797)")
add_mention("Wilczyński", "Marcin", "Kraśnik", "Prezydent (1797)", 72, "Urzędnik (Prezydent)", "Przeprowadzenie wizji gruntowej (15 II 1797)")
add_mention("Pilaszkiewicz", "Wojciech", "Kraśnik", "Ławnik (1797)", 72, "Urzędnik (Ławnik)", "Udział w wizji gruntowej (15 II 1797)")
add_mention("Pilaszkiewicz", "Paweł", "Kraśnik", "Ławnik (1797)", 72, "Urzędnik (Ławnik)", "Udział w wizji gruntowej (15 II 1797)")
add_mention("Kotłan", "Kasper", "Kraśnik", "Ławnik (1797)", 72, "Urzędnik (Ławnik)", "Udział w wizji gruntowej (15 II 1797)")
add_mention("Świerczyński", "Jakób", "Kraśnik", "Pisarz miejski (1797)", 72, "Urzędnik (Pisarz)", "Sporządzenie aktu wizji gruntowej (15 II 1797)")
add_mention("Kramota", "Franciszek", "Kraśnik", "Justycjariusz (1806)", 72, "Urzędnik (Justycjariusz)", "Poświadczenie ekstraktu z ksiąg dawnych wizji (22 VII 1806)")

# Skan 73 (1798)
add_mention("Żurawowa", "Rozalia z Łępów", "Kraśnik / Maslenków", "Kwitująca", 73, "Kwitująca", "Kwitacja braci Augustyna i Michała ze 130 złp z komplanacji spadkowej (6 X 1798)", wariant="Zuzawowa [?]")
add_mention("Żuraw", "Michał", "Kraśnik / Maslenków", "Mąż Rozalii", 73, "Asystujący (mąż)", "Asystencja przy kwitacji żony (6 X 1798)", wariant="Zuzaw [?]")
add_mention("Łępa", "Antoni", "Kraśnik", "Zmarły ojciec", 73, "Zmarły", "Wzmiankowany jako ojciec Rozalii, Augustyna i Michała", wariant="Łępa [?]")
add_mention("Łępowa", "Anna z Żegotów", "Kraśnik", "Zmarła matka", 73, "Zmarła", "Wzmiankowana jako matka Rozalii", wariant="Żegotów [?]")
add_mention("Łępa", "Augustyn", "Kraśnik", "Brat / Kwitowany", 73, "Kwitowany", "Wypłata 130 złp siostrze Rozalii (6 X 1798)")
add_mention("Łępa", "Michał", "Kraśnik", "Brat / Kwitowany", 73, "Kwitowany", "Wypłata 130 złp siostrze Rozalii (6 X 1798)")
add_mention("Chruścielewski", "Błażej", "Kraśnik", "Wójt Miasta Kraśnika / Świadek", 73, "Świadek (Wójt)", "Poświadczenie kwitacji z 6 X 1798 r.")
add_mention("Łukasik", "Walenty", "Kraśnik", "Świadek", 73, "Świadek", "Poświadczenie kwitacji z 6 X 1798 r.")

# Skan 74 (1795)
add_mention("Petrykowski", "Michał", "Kraśnik", "Suplikujący", 74, "Suplikujący", "Suplika o zwrot 43 złp za trawę i potraw po spłacie długów A. Petrykowskiego (1795)")
add_mention("Petrykowska", "Agnieszka", "Kraśnik", "Małżonka Michała / Suplikująca", 74, "Suplikująca", "Wspólna suplika o zwrot 43 złp (1795)")
add_mention("Petrykowski", "Antoni", "Kraśnik", "Zmarły", 74, "Zmarły", "Spłata jego długów na sumę 300 złp")
add_mention("Kępa", "Maciej", "Kraśnik", "Nabywca potrawu", 74, "Wzmiankowany", "Kupno potrawu za 15 złp z łąki Petrykowskich")
add_mention("Krajkowski", "[Urzędnik]", "Kraśnik", "Urzędnik wydający rezolucję", 74, "Urzędnik", "Rezolucja z 16 IX 1795 r. na suplice Petrykowskich", wariant="Czaykowski [?]")

# Skan 75 (1795)
add_mention("Petrykowski", "Michał", "Kraśnik", "Suplikujący", 75, "Suplikujący", "Adnotacja kancelaryjna na odwrocie supliki z 1795 r.")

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

with open("gen_data_j22_part3.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j22_part3.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
