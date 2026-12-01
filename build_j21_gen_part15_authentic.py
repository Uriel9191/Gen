# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part15.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1682,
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

# === PARTIA 15 (skany 351-375) ===

# Skan 351
add_mention("Sitarski", "Marcin", "Kraśnik", "Rajca / Powód / Pozwany", 351, "Powód / Pozwany", "Dok. sporu z Pałką i Rabackim; manifestacja Grudniewica")
add_mention("Sitarska", "Marianna", "Kraśnik", "Powódka", 351, "Powódka", "Odpowiedź w sporze z Pałką i Rabackim")
add_mention("Solecki", "Szymon", "Kraśnik", "Uczestnik zajścia", 351, "Uczestnik zajścia", "Wypowiedź w sporze Sitarskich")
add_mention("Pałka", "Maciej", "Kraśnik", "Pozwany", 351, "Pozwany", "Dok. sporu z Sitarskimi")
add_mention("Rabacki", "Józef", "Kraśnik", "Pozwany / Sprawca", 351, "Pozwany / Sprawca", "Spór z Sitarskimi; wskazany jako sprawca ran Porębowskiego", wariant="Łabakow [?]")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 351, "Wzmiankowany", "Wzmianka w sporze Sitarskich")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Manifestujący", 351, "Manifestujący", "Manifestacja przeciw Marcinowi Sitarskiemu o zniewagę")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny / Poszkodowany", 351, "Poszkodowany (obdukcja)", "Obdukcja ran na policzku i lewej ręce", wariant="Ponębowski [?]")
add_mention("Kufarski", "Stanisław", "Kraśnik", "Szlachetny / Powód", 351, "Powód", "Sprawa przeciw Jakubowi Lisikowi o żyto", wariant="Kucharski [?]")
add_mention("Lisek", "Jakub", "Kraśnik", "Uczciwy / Pozwany", 351, "Pozwany", "Sprawa z Stanisławem Kufarskim o kwotę żyta", wariant="Lisik [?]")

# Skan 352
add_mention("Pałka", "Maciej", "Kraśnik", "Manifestujący", 352, "Manifestujący", "Manifestacja przeciw Kazimierzowi Rzozowskiemu")
add_mention("Rzozowski", "Kazimierz", "Kraśnik", "Pozwany", 352, "Pozwany", "Relacje Dudka i Kłopotka o namawianiu Porębowskiego")
add_mention("Zyszkowic", "Wawrzyniec", "Kraśnik", "Uczciwy Mieszczanin / Świadek", 352, "Świadek", "Relacja z instancji Pawła Klonowskiego o rozmowie w domu Rzeczyckiego", wariant="Tyszkowic [?]")
add_mention("Klonowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 352, "Instygator", "Instancja o relację Wawrzyńca Zyszkowica", wariant="Kloniowski [?]")
add_mention("Rzeczycki", "[Pan]", "Kraśnik", "Właściciel domu", 352, "Wzmiankowany", "Dom w którym odbyła się rozmowa o sukienniku")
add_mention("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Uczciwy Mieszczanin / Świadek", 352, "Świadek (1)", "Zeznanie przeciw Kazimierzowi Rzozowskiemu")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny", 352, "Wzmiankowany", "Namawiany przez Rzozowskiego", wariant="Ponębowski [?]")
add_mention("Kłopotek", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 352, "Świadek (2)", "Potwierdzenie zeznania Dudka przeciw Rzozowskiemu")
add_mention("Wąsik", "Walenty", "Wilkołaz", "Pracowity / Poszkodowany", 352, "Poszkodowany (obdukcja)", "Obdukcja ran głowy, oka i ręki")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 352, "Wójt Kraśnicki", "Delegacja ławy na obdukcję ran Wąsika")
add_mention("Kułakowski", "[Nieznany]", "Opole [?]", "Sprawca", 352, "Sprawca", "Oskarżony o zranienie Walentego Wąsika", wariant="Kułakowic [?], z Opata [?]")

# Skan 353
add_mention("Mazurowa", "Krystyna", "Kraśnik", "Powódka (Siostra)", 353, "Powódka", "Spłata 10 złp z ojcowizny przez braci Mazurków")
add_mention("Mazurek", "Wawrzyniec", "Kraśnik", "Brat / Powód", 353, "Strona (Brat)", "Moderacja ojcowizny z siostrą Krystyną i bratem Tomaszem")
add_mention("Chwiejek", "Tomasz", "Kraśnik", "Brat / Pozwany", 353, "Pozwany (Brat)", "Moderacja ojcowizny z Krystyną i Wawrzyńcem Mazurkami", wariant="Chwurek [?]")
add_mention("Peonik", "Maciej", "Kraśnik", "Powód", 353, "Powód", "Sprawa przeciw Janowi Kłopotkowi o wypasienie trawy (8 złp)")
add_mention("Kłopotek", "Jan", "Kraśnik", "Pozwany", 353, "Pozwany", "Nakaz zapłaty 8 złp kosztów Maciejowi Peonikowi")
add_mention("Rogalik", "Jakub", "Kraśnik", "Uczciwy / Poszkodowany", 353, "Poszkodowany (wizja)", "Wizja szkody w tatarce i życie", wariant="Kowalik [?], Wogalik [?]")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 353, "Wójt Kraśnicki", "Delegacja ławnika Norkowskiego i pisarza na wizję")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 353, "Ławnik delegowany", "Wizja szkody na gruncie Jakuba Rogalika")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Sprawca szkody", 353, "Wzmiankowany (sprawca)", "Ślady koni i świń ze szkody prowadziły do Rymarczyka")

# Skan 354
add_mention("Chaim", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 354, "Instygator", "Zeznania o pobiciu przez Korbanowskiego")
add_mention("Ćwikiełka", "Matyjasz", "Kraśnik", "Uczciwy / Świadek", 354, "Świadek (1)", "Zeznanie z instancji Żyda Chaima")
add_mention("Szulc", "Marcin", "Kraśnik", "Uczciwy / Świadek", 354, "Świadek (2)", "Zeznanie o zajściu Żyda Chaima w cechu z Korbanowskim", wariant="Sulej [?]")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Sprawca", 354, "Sprawca", "Uderzenie Żyda Chaima")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny / Manifestujący", 354, "Manifestujący", "Manifestacja przeciw Mariannie Sitarskiej o pieniądze z woreczka")
add_mention("Sitarska", "Marianna", "Kraśnik", "Pozwana", 354, "Pozwana", "Podejrzana o wyjęcie pieniędzy z woreczka Porębowskiego")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Świadek", 354, "Świadek", "Relacja na Talmud o zaginięciu pieniędzy Porębowskiego przy płaceniu za miód")

# Skan 355
add_mention("Piotrowczykówna", "Zofia", "Kraśnik", "Uczciwa Kucharka Żyda Mośka / Świadek", 355, "Świadek (2)", "Zeznanie o schowaniu pieniędzy Porębowskiego przez Sitarską pod fartuch", wariant="Piotrowczonka [?]")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 355, "Wzmiankowany", "Chlebodawca kucharki Zofii; gospoda")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny / Powód", 355, "Powód", "Sprawa przeciw Mariannie Sitarskiej o pieniądze")
add_mention("Sitarska", "Marianna", "Kraśnik", "Pozwana", 355, "Pozwana", "Dylacja i dekret w sprawie pieniędzy Porębowskiego; relacja Pastuszki")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 355, "Pozwany (Contumax)", "Kontumacja z instancji Bartłomieja Grudnia")
add_mention("Grudzień", "Bartłomiej", "Kraśnik", "Instygator", 355, "Instygator", "Kontumacja Marcina Sitarskiego")
add_mention("Pastuszka", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 355, "Świadek", "Zeznanie na rzecz Sitarskiej o płaceniu za miód")

# Skan 356
add_mention("Pastuszka", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 356, "Świadek (dok.)", "Dokończenie zeznania o płaceniu przez Sitarską")
add_mention("Raimak", "Maciej", "Kraśnik", "Świadek", 356, "Świadek (2)", "Zeznanie na rzecz Sitarskiej w domu Mośka")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny / Powód", 356, "Powód", "Sprawa o 9 złp [?] przeciw Mariannie Sitarskiej")
add_mention("Sitarska", "Marianna", "Kraśnik", "Pozwana", 356, "Pozwana", "Dylacja do poniedziałku w sprawie 9 złp [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 356, "Pozwany (Skazany)", "Kondemnata na koszty, grzywny i 8 dni więzienia")
add_mention("Srebrnicki", "Jan", "Kraśnik", "Opatrzny / Woźny", 356, "Woźny", "Relacja o pozwaniu Marcina Sitarskiego")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Instygator", 356, "Instygator", "Uzyskanie kondemnaty na Marcina Sitarskiego")
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn Macalów", 356, "Zeznający (Confessata)", "Dobrowolne zeznanie o nocnym wyjściu z sieni")

# Skan 357
add_mention("Siadzik", "Stanisław", "Kraśnik", "Uczciwy / Protestujący", 357, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Wojciechowi Chudzikowi")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Pozwany / Sprawca", 357, "Pozwany / Sprawca", "Zadanie ran Stanisławowi Siadzikowi")
add_mention("Porębowski", "Jan", "Kraśnik", "Szlachetny / Powód", 357, "Powód (Przysięgający)", "Przysięga przeciw Mariannie Sitarskiej i odbiór 9 złp 3 gr")
add_mention("Sitarska", "Marianna", "Kraśnik", "Pozwana", 357, "Pozwana", "Oddanie 9 złp 3 gr [6 gr?] Janowi Porębowskiemu")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 357, "Pozwany / Asystujący", "Oddanie pieniędzy Porębowskiemu; dylacja w sprawie Grudniewica")
add_mention("Kufarski", "Stanisław", "Kraśnik", "Uczciwy / Powód", 357, "Powód", "Sprawa przeciw Jakubowi Liskowi; protestacja o zniewagę")
add_mention("Lisek", "Jakub", "Kraśnik", "Uczciwy / Pozwany", 357, "Pozwany", "Dylacja do środy w sprawie z Kufarskim")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy / Powód", 357, "Powód", "Sprawa przeciw Marcinowi Sitarskiemu o najście")

# Skan 358
add_mention("Kufarski", "Stanisław", "Kraśnik", "Powód", 358, "Powód", "Zeznania o sprzedaży żyta po 11–12 złp")
add_mention("Kłopotowa", "Zofia", "Kraśnik", "Uczciwa Wdowa / Świadek", 358, "Świadek", "Zeznanie po niegd. Jakubie Kłopotku o cenie żyta (11 złp [?])")
add_mention("Lisek", "Jakub", "Kraśnik", "Uczciwy / Pozwany", 358, "Pozwany", "Zeznanie świadka na jego rzecz o cenie żyta")
add_mention("Mularczykowa", "Krystyna", "Kraśnik", "Uczciwa / Świadek", 358, "Świadek", "Małżonka niegd. Pawła Mularczyka [Muraszewica?] o życie po 12 złp", wariant="Muraszewicowa [?]")
add_mention("Siadzik", "Stanisław", "Kraśnik", "Parobek P. Kłocińskiego / Powód", 358, "Powód", "Wyrok w sprawie pobicia na jarmarku w Białej")
add_mention("Pylko", "Wojciech", "Kraśnik", "Uczciwy / Świadek", 358, "Świadek", "Zeznanie o bójce w Białej na jarmarku świętomichalskim", wariant="Pytko [?]")
add_mention("Kłociński", "[Pan]", "Kraśnik", "Chlebodawca Siadzika", 358, "Wzmiankowany", "Stanisław Siadzik był jego parobkiem", wariant="Kłociński [?]")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Pozwany / Skazany", 358, "Pozwany / Skazany", "Skazany na grzywny sądowi i Siadzikowi za pobicie")

# Skan 359
add_mention("Kufarski", "Stanisław", "Kraśnik", "Uczciwy / Powód", 359, "Powód", "Dekret przeciw Jakubowi Liskowi")
add_mention("Lisek", "Jakub", "Kraśnik", "Uczciwy / Pozwany", 359, "Pozwany", "Nakaz przysięgi w sprawie ceny żyta (12 złp vs 4,5 złp)")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy / Powód", 359, "Powód", "Sprawa przeciw Marcinowi Sitarskiemu (2 wpisy)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Uczciwy / Pozwany", 359, "Pozwany", "Nakaz zniesienia kondemnaty; dylacja do piątku")

# Skan 360
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 360, "Powód", "Oskarżenie Andrzeja Macala o włamanie do komory i kradzież odzieży", wariant="Kender [?], Sender [?]")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 360, "Obwiniony (Inculpatus)", "Oskarżony o kradzież z komory Żyda Xendra", wariant="Macal")
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn Andrzeja", 360, "Zeznający (Confessata)", "Szczegółowe zeznanie o włamaniu do komory Żyda Xendra")
add_mention("Macal", "Mikołaj", "Kraśnik", "Brat / Współsprawca", 360, "Współsprawca", "Namawiał Józefa i odbierał skradzione rzeczy")

# Skan 361
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn", 361, "Zeznający (dok.)", "Dokończenie zeznania o ucieczce przez płoty")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 361, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Chaima")
add_mention("Chaim", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 361, "Instygator", "Kontumacja Tomasza Korbanowskiego")
add_mention("Rogalik", "Wojciech", "Kraśnik", "Powód", 361, "Powód", "Sprawa przeciw Marcinowi Rymarczykowi o szkodę", wariant="Wogalik [?]")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Uczciwy / Pozwany", 361, "Pozwany", "Odesłanie sprawy z Wojciechem Rogalikiem do piątku")

# Skan 362
add_mention("Ewa", "[Służąca Rogalika]", "Kraśnik", "Dziewczyna Jakuba Rogalika / Świadek", 362, "Świadek", "Zeznanie o pobiciu Smochanowskiego cepami na wygonie")
add_mention("Smochanowski", "Jakub", "Kraśnik", "Pan / Instygator", 362, "Instygator / Poszkodowany", "Pobicie cepami przez Tomasza Starobrata")
add_mention("Starobrat", "Tomasz", "Kraśnik", "Pozwany / Sprawca", 362, "Pozwany / Sprawca", "Pobicie Jakuba Smochanowskiego cepami", wariant="Starybrat")
add_mention("Rogalik", "Jakub", "Kraśnik", "Powód", 362, "Powód", "Wyrok o spasienie tatarki (2 kopy)", wariant="Wogalik [?]")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Pozwany", 362, "Pozwany", "Nakaz oddania 20 snopów tatarki Rogalikowi")
add_mention("Dudek", "Wojciech", "Kraśnik", "Pozwany", 362, "Pozwany", "Nakaz oddania 40 snopów tatarki Rogalikowi")
add_mention("Taraszek", "[Pawłowa]", "Kraśnik", "Pozwana", 362, "Pozwana", "Nakaz oddania 10 snopów tatarki Rogalikowi")
add_mention("Ragana", "[Nieznany]", "Kraśnik", "Pozwany", 362, "Pozwany", "Nakaz oddania 20 snopów tatarki Rogalikowi")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany", 362, "Pozwany", "Nakaz oddania 20 snopów tatarki Rogalikowi", wariant="Zogay [?]")
add_mention("Siadzik", "Grzegorz", "Kraśnik", "Uczciwy / Pozwany", 362, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Chaima")
add_mention("Chaim", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 362, "Instygator", "Kontumacja Grzegorza Siadzika")
add_mention("Korbanowski", "Wojciech", "Kraśnik", "Powód", 362, "Powód (przez pełnomocnika)", "Sprawa przeciw Tomaszowi Pazikiewicowi")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Pozwany", 362, "Pozwany", "Dylacja w sprawie z pełnomocnikiem W. Korbanowskiego")
add_mention("Skarbek", "Jan", "Kraśnik", "Powód", 362, "Powód", "Sprawa przeciw Karasiewiczowi (nakaz przysięgi)", wariant="Skalczyk [?]")
add_mention("Karasiewicz", "[Nieznany]", "Kraśnik", "Pozwany", 362, "Pozwany", "Sprawa z Janem Skarbkiem")

# Skan 363
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Świadek", 363, "Świadek (1)", "Zeznanie z instancji Żyda Xendra o dawnej kradzieży Macala")
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 363, "Powód", "Zeznania świadków i pisemna propozycja przeciw Andrzejowi Macalowi")
add_mention("Korzanowski", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 363, "Świadek (2)", "Zeznanie o łopatce, garnkach i kapeluszu żydowskim u Macala")
add_mention("Łusa", "Wojciech", "Szarcz [?]", "Uczciwy / Świadek", 363, "Świadek (3)", "Zeznanie o kradzieży Macala sprzed 3 lat", wariant="Kusa [?]")
add_mention("Muza", "Jakub", "Kraśnik", "Opatrzny / Świadek", 363, "Świadek (4)", "Zeznanie o dawnych kradzieżach Macala", wariant="Miga [?]")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 363, "Obwiniony (Inculpatus)", "Propozycja oskarżenia Żyda Xendra przeciw Macalowi", wariant="Macal")

# Skan 364
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 364, "Powód", "Ciąg dalszy propozycji oskarżenia (ślady stóp i fartuch)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 364, "Obwiniony", "Wskazany przez ślady i zeznanie syna", wariant="Macal")
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn", 364, "Wzmiankowany", "Powołanie się na jego dobrowolne zeznanie")

# Skan 365
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 365, "Powód", "Udzielenie dylacji Macalowi")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 365, "Obwiniony", "Dylacja na odpowiedź i patrona do poniedziałku", wariant="Macal")
add_mention("Plewnik", "Jakub", "Kraśnik", "Mąż / Strona", 365, "Strona (Vadium)", "Nałożenie wadium pokoju w małżeństwie z Katarzyną")
add_mention("Plewnikowa", "Katarzyna", "Kraśnik", "Żona / Strona", 365, "Strona (Vadium)", "Nałożenie wadium pokoju z mężem Jakubem Plewnikiem")
add_mention("Smochanowski", "Jakub", "Kraśnik", "Sławetny / Powód", 365, "Powód", "Sprawa przeciw Tomaszowi Starybratowi o pograbienie klaczy")
add_mention("Starobrat", "Tomasz", "Kraśnik", "Pozwany", 365, "Pozwany", "Sprawa z Jakubem Smochanowskim o pograbienie klaczy", wariant="Starybrat")

# Skan 366
add_mention("Kufarski", "Stanisław", "Kraśnik", "Uczciwy / Powód", 366, "Powód", "Submisja Jakuba Liska na zapłatę w dwóch ratach")
add_mention("Lisek", "Jakub", "Kraśnik", "Pozwany", 366, "Pozwany (Submittent)", "Submisja zapłaty Stanisławowi Kufarskiemu")
add_mention("Xender", "[Żyd]", "Kraśnik", "Żyd / Powód", 366, "Powód", "Ponowienie skargi przeciw Andrzejowi Macalowi (14 X 1682)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 366, "Obwiniony", "Prośba o patrona z Lublina i zwłoka z powodu wyjazdu żony do Rachowa", wariant="Macal")

# Skan 367
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 367, "Powód / Manifestujący", "Manifestacja przeciw Macalowi i synom; ponowienie oskarżenia (23 X 1682)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 367, "Obwiniony", "Manifestacja Xendra; ponowna propozycja oskarżenia", wariant="Macal")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 367, "Powód", "Wyrok przeciw Wojciechowi Kogayowi o 6 złp")
add_mention("Syszka", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 367, "Powód", "Współpowód z Mendlem przeciw Wojciechowi Kogayowi o 6 złp", wariant="Erszko [?]")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 367, "Pozwany", "Nakaz zapłaty 6 złp Żydom Mendlowi i Syszce", wariant="Zogay [?]")
add_mention("Smochanowski", "Jakub", "Kraśnik", "Sławetny / Powód", 367, "Powód (Przysięgający)", "Przysięga przeciw Tomaszowi Starybratowi na szkodę w klaczy")
add_mention("Starobrat", "Tomasz", "Kraśnik", "Pozwany", 367, "Pozwany", "Nakaz zapłaty szkody Smochanowskiemu", wariant="Starybrat")

# Skan 368
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 368, "Powód", "Ostatnia dylacja dla Andrzeja Macala")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 368, "Obwiniony", "Ostatnia dylacja do poniedziałku pod rygorem sekwestru", wariant="Macal")
add_mention("Kowalczyk", "Tomasz", "Kraśnik", "Uczciwy Szewc / Pozwany", 368, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Mendla; nakaz zapieczętowania komory", wariant="Banaszek")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 368, "Instygator", "Kontumacja szewca Tomasza Banaszka", wariant="Szydło [?], Szaja [?]")
add_mention("Kogay", "Wojciech", "Kraśnik", "Poręczyciel", 368, "Poręczyciel", "Ręczył za Tomasza Banaszka")

# Skan 369
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Pozwany", 369, "Pozwany (Contumax)", "Kontumacja z instancji Bartłomieja Grudniewica")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy / Instygator", 369, "Instygator", "Kontumacja Marcina Sitarskiego")
add_mention("Xender", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 369, "Powód", "Rozprawa przed połączonym sądem radziecko-wójtowskim (26 X 1682)")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 369, "Obwiniony", "Złożenie pisemnej obrony przed połączonym sądem", wariant="Macal")
add_mention("Pałka", "Maciej", "Kraśnik", "Świadek", 369, "Świadek", "Zeznanie przeciw Macalowi o podkopanie pod komorę")
add_mention("Kowalczyk", "Maryna", "Kraśnik", "Świadek", 369, "Świadek", "Zeznanie przeciw Macalowi o kradzież chleba", wariant="Kowalczuk [?]")
add_mention("Dudek", "Wojciech", "Kraśnik", "Świadek", 369, "Świadek", "Zeznanie przeciw Andrzejowi Macalowi")

# Skan 370
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 370, "Obwiniony", "Dalszy ciąg pisemnej obrony (kwestionowanie zeznań syna)", wariant="Macal")
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn", 370, "Wzmiankowany", "Ojciec twierdzi że zeznania wymuszono draganami i rózgami")
add_mention("Xender", "[Żyd]", "Kraśnik", "Żyd / Powód", 370, "Powód", "Wzmiankowany w obronie Macala")

# Skan 371
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony", 371, "Obwiniony", "Dok. obrony oraz inkwizycja czterech świadków przeciw niemu", wariant="Macal")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Świadek", 371, "Świadek (1)", "Inkwizycja przeciw Macalowi (rozpoznanie towaru)")
add_mention("Ryczelewski", "Jan", "Kraśnik", "Uczciwy Mieszczanin / Kowal / Świadek", 371, "Świadek (2)", "Zeznanie o bywaniu Macala w szynkach z podejrzanymi rzeczami", wariant="Kowal, Rzeczycki [?]")
add_mention("Pietraszkowic", "Marcin", "Wyżna [Wólka?]", "Pracowity / Świadek", 371, "Świadek (3)", "Zeznanie o rozpoznaniu rzeczy kradzionych u Macala", wariant="Piotraszkowic [?]")
add_mention("Szafrański", "Wawrzyniec", "Kraśnik", "Uczciwy Bakałarz Kraśnicki / Świadek", 371, "Świadek (4)", "Zeznanie o naprawie butów i rzeczach podejrzanych u Macala", wariant="Brzoza [?]")

# Skan 372
add_mention("Xender", "[Żyd]", "Kraśnik", "Żyd / Powód", 372, "Powód", "Wyrok połączonego sądu przeciw Macalowi")
add_mention("Macala", "Andrzej", "Kraśnik", "Obwiniony / Skazany", 372, "Skazany na tortury", "Wyrok skazujący na przesłuchanie nadzwyczajne (ad extraordinarias quaestiones)", wariant="Macal")
add_mention("Macal", "Józef", "Kraśnik", "Małoletni syn", 372, "Wzmiankowany", "Zeznania syna podstawą wyroku")
add_mention("Pałka", "Maciej", "Kraśnik", "Poszkodowany / Świadek", 372, "Wzmiankowany", "Skarga o podkopanie pod komorę")

# Skan 373
add_mention("Macala", "Andrzej", "Kraśnik", "Skazany", 373, "Skazany na tortury (dok.)", "Dokończenie dekretu tortur w obecności dwóch ławników i pisarza", wariant="Macal")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy / Powód", 373, "Powód", "Sprawa przeciw Marcinowi Sitarskiemu (30 X 1682)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 373, "Pozwany", "Termin zawity na środę w sprawie Grudniewica")
add_mention("Kayduk", "Marcin", "Kraśnik", "Uczciwy / Kwitujący", 373, "Kwitujący (Małżonek)", "Kwitacja Tomasza Mazurka z 15 złp z sukcesji na Podlesiu", wariant="Hayduk [?]")
add_mention("Mazurowa", "Krystyna", "Kraśnik", "Uczciwa / Kwitująca", 373, "Kwitująca (Żona Kayduka)", "Kwitacja brata Tomasza Mazurka z 15 złp")
add_mention("Pałka", "Maciej", "Kraśnik", "Opiekun", 373, "Opiekun / Asystujący", "Asystencja przy kwitacji Kayduków dla Mazurka", wariant="Pazikiewic [?]")
add_mention("Mazurek", "Tomasz", "Kraśnik", "Kwitowany (Brat)", 373, "Kwitowany", "Spłata 15 złp siostrze Krystynie i Marcinowi Kaydukowi")

# Skan 374
add_mention("Kayduk", "Marcin", "Kraśnik", "Kwitujący", 374, "Kwitujący (dok.)", "Dok. kwitacji z 15 złp na Podlesiu", wariant="Hayduk [?]")
add_mention("Mazurowa", "Krystyna", "Kraśnik", "Kwitująca", 374, "Kwitująca (dok.)", "Dok. kwitacji brata Tomasza Mazurka z 15 złp")
add_mention("Mazurek", "Tomasz", "Kraśnik", "Kwitowany", 374, "Kwitowany (dok.)", "Kwitacja z 15 złp z sukcesji na Podlesiu")
add_mention("Kogay", "Wojciech", "Kraśnik", "Uczciwy / Protestujący", 374, "Protestujący", "Protestacja przeciw Żydowi o zatrzymanie towaru (2 XI 1682)")
add_mention("Rzackowski", "Stanisław", "Kraśnik", "Protestujący / Poszkodowany", 374, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Łukaszowi i Tomaszowi Solojom", wariant="Rządkowski [?]")
add_mention("Soloy", "Łukasz", "Kraśnik", "Uczciwy / Pozwany", 374, "Pozwany / Sprawca", "Napaść pod borem na Stanisława Rzackowskiego", wariant="Solej [?]")
add_mention("Soloy", "Tomasz", "Kraśnik", "Syn Łukasza / Pozwany", 374, "Pozwany / Sprawca", "Napaść z ojcem na Stanisława Rzackowskiego", wariant="Solej [?]")

# Skan 375
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 375, "Powód", "Sprawa z Wojciechem Kogayem (odesłanie do wójta)")
add_mention("Kogay", "Wojciech", "Kraśnik", "Pozwany", 375, "Pozwany", "Sprawa z Żydem Mendlem o dług i towar")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Powód", 375, "Powód", "Nagłówek dekretu przeciw Marcinowi Sitarskiemu")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 375, "Pozwany", "Nagłówek dekretu Bartłomieja Grudniewica")
add_mention("Smoczek", "Jan", "Kraśnik", "Powód", 375, "Powód", "Wyrok przeciw Marcinowi Zyskowi o szkodę w trawie (pół kopy żyta)")
add_mention("Zysk", "Marcin", "Kraśnik", "Pozwany / Skazany", 375, "Pozwany / Skazany", "Nakaz oddania pół kopy żyta i 3 dni więzienia za kalumnię", wariant="Zych [?]")
add_mention("Polak", "Grzegorz", "Kraśnik", "Pozwany", 375, "Pozwany (Contumax)", "Kontumacja z instancji prowizora szpitala o czynsz wyderkafowy")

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

with open("gen_data_j21_part15.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part15.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
