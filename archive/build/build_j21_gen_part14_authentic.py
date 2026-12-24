# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part13.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part14.json", "r", encoding="utf-8") as f:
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

# === PARTIA 14 (skany 326-350) ===

# Skan 326
add_mention("Grymus", "Wojciech", "Kraśnik", "Mieszkaniec / Strona", 326, "Instygator / Strona", "Zeznanie w sprawie płotu między Kurelem a Kołakowskim")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Mieszczanin Kraśnicki / Świadek", 326, "Świadek", "Zeznanie z instancji Wojciecha Grymusa")
add_mention("Kurel", "[Nieznany]", "Kraśnik", "Sąsiad", 326, "Wzmiankowany", "Spór o płot między Kurelem a Kołakowskim")
add_mention("Kołakowski", "[Nieznany]", "Kraśnik", "Sąsiad", 326, "Wzmiankowany", "Spór o płot między Kurelem a Kołakowskim")
add_mention("Starobrat", "Tomasz", "Kraśnik", "Pozwany", 326, "Pozwany (Contumax)", "Niestawiennictwo z instancji Szymona Kosińskiego [?]")
add_mention("Kosiński", "Szymon", "Kraśnik", "Powód", 326, "Powód", "Instancja przeciw Tomaszowi Starobratowi", wariant="Kosiński [?]")
add_mention("Nosidło", "Stefan", "Błonie", "Pracowity (Kmiec / Chłop)", 326, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran zadanych przez brata Jana Nosidłę")
add_mention("Nosidło", "Jan", "Błonie", "Pozwany", 326, "Pozwany / Sprawca", "Pobicie brata rodzonego Stefana Nosidły")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 326, "Ławnik delegowany", "Obdukcja ran Stefana Nosidły")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 326, "Ławnik delegowany", "Obdukcja ran Stefana Nosidły")

# Skan 327
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Mieszkaniec / Powód", 327, "Powód", "Sprawa o konie zabrane przez Jakuba Wardęgę")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Mieszkaniec / Pozwany", 327, "Pozwany", "Zajęcie koni po Stanisławie Kawrockim")
add_mention("Bachowski", "Wawrzyniec", "Kraśnik", "Mieszczanin Kraśnicki / Świadek", 327, "Świadek (1)", "Zeznanie o koniach zabranych przez Wardęgę")
add_mention("Chmarowic", "Andrzej", "Kraśnik", "Świadek", 327, "Świadek (2)", "Zeznanie o koniach Kawrockiego")
add_mention("Lis", "Albert", "Kraśnik", "Świadek", 327, "Świadek (3)", "Zeznanie o koniach zabranych przez Wardęgę")

# Skan 328
add_mention("Lis", "Albert", "Kraśnik", "Świadek", 328, "Świadek (dok.)", "Dokończenie zeznania o koniach Kawrockiego")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Przysięgły Taksator", 328, "Taksator przysięgły", "Oszacowanie dwóch koni na 70 złp [?]")
add_mention("Krupka", "Stanisław", "Kraśnik", "Przysięgły Taksator", 328, "Taksator przysięgły", "Oszacowanie dwóch koni na 70 złp [?]")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Mieszkaniec / Powód", 328, "Powód", "Odesłanie sprawy o konie do sądu zamkowego")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Mieszkaniec / Pozwany / Powód", 328, "Pozwany / Powód", "Sprawa o konie oraz spór z Sobestianem Zogayem o stodołę")
add_mention("Zogay", "Sobestian", "Kraśnik", "Pozwany", 328, "Pozwany", "Spór z Wardęgą o stodołę i kłody", wariant="Rogay [?]")

# Skan 329
add_mention("Szyszka", "Grzegorz", "Kraśnik", "Świadek", 329, "Świadek", "Zeznanie o zwadzie i bójce w stodole", wariant="Szyszka [?]")
add_mention("Anton", "Szymon", "Kraśnik", "Pracowity / Powód", 329, "Powód", "Spór z Wojciechem Bartoszkiem o żniwo i zboże")
add_mention("Antonowa", "Zofia", "Kraśnik", "Pracowita / Powódka", 329, "Powódka (małżonka)", "Spór z Wojciechem Bartoszkiem o żniwo i zboże")
add_mention("Bartoszek", "Wojciech", "Kraśnik", "Pozwany", 329, "Pozwany", "Spór z Szymonem i Zofią Antonami o plon")

# Skan 330
add_mention("Grudniowic", "Jan", "Kraśnik", "Powód / Poszkodowany", 330, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Majowskiemu i Foxikowi")
add_mention("Majowski", "Jan", "Kraśnik", "Pozwany", 330, "Pozwany / Sprawca", "Napaść i pobicie Jana Grudniowica", wariant="Lymbar")
add_mention("Foxik", "Wojciech", "Kraśnik", "Pozwany", 330, "Pozwany / Sprawca", "Napaść i pobicie Jana Grudniowica")
add_mention("Chrzelewski", "Jan", "Kraśnik", "Ławnik Kraśnicki", 330, "Ławnik delegowany", "Obdukcja ran Jana Grudniowica")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 330, "Ławnik delegowany", "Obdukcja ran Jana Grudniowica")
add_mention("Macala", "Andrzej", "Kraśnik", "Uczciwy / Protestujący", 330, "Protestujący / Poszkodowany", "Protestacja przeciw Stanisławowi i Szymonowi Soleckim o pobicie", wariant="Macal")
add_mention("Solecki", "Stanisław", "Kraśnik", "Pozwany", 330, "Pozwany / Sprawca", "Pobicie Andrzeja Macala u Żyda i na ulicy")
add_mention("Solecki", "Szymon", "Kraśnik", "Pozwany", 330, "Pozwany / Sprawca", "Pobicie Andrzeja Macala u Żyda i na ulicy")

# Skan 331
add_mention("Macal", "Mikołaj", "Kraśnik", "Protestujący", 331, "Protestujący", "Protestacja przeciw Tomaszowi Kochanowskiemu o zniewagę i pobicie")
add_mention("Kochanowski", "Tomasz", "Kraśnik", "Pozwany", 331, "Pozwany", "Zniewaga słowna i pobicie Mikołaja Macala")
add_mention("Grudzień", "Bartłomiej", "Kraśnik", "Instygator / Poszkodowany", 331, "Instygator / Poszkodowany", "Zeznania świadków o bójce z Cieszkowicem u Żyda")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Niewierny Żyd / Świadek", 331, "Świadek (1)", "Zeznanie z instancji Grudnia o bójce z Cieszkowicem")
add_mention("Lemel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Świadek", 331, "Świadek (2)", "Zeznanie o bójce Grudnia z Cieszkowicem", wariant="Lewek [?]")
add_mention("Chmarowicowa", "Katarzyna", "Kraśnik", "Świadek", 331, "Świadek (3)", "Zeznanie o bójce Grudnia z Cieszkowicem", wariant="Komornikowa [?]")
add_mention("Cieszkowic", "Stanisław", "Kraśnik", "Pozwany", 331, "Pozwany / Sprawca", "Bójka z Bartłomiejem Grudniem u Żyda", wariant="Cieślik [?]")

# Skan 332
add_mention("Samborska", "Dorota", "Kraśnik", "Świadek", 332, "Świadek (4)", "Zeznanie z instancji Bartłomieja Grudnia", wariant="Samborska [?]")
add_mention("Różyński", "Stanisław", "Kraśnik", "Świadek", 332, "Świadek (5)", "Zeznanie z instancji Bartłomieja Grudnia")
add_mention("Grudzień", "Bartłomiej", "Kraśnik", "Powód", 332, "Powód", "Sprawa przeciw Annie Foxowej wdowie")
add_mention("Foxowa", "Anna", "Kraśnik", "Wdowa / Pozwana", 332, "Pozwana", "Sprawa z Bartłomiejem Grudniem (dylacja)")
add_mention("Sitarski", "Marcin", "Kraśnik", "Rajca / Pozwany", 332, "Pozwany (Contumax)", "Kontumacja z instancji Katarzyny Starsińskiej [?] o sukcesję")
add_mention("Starsińska", "Katarzyna", "Kraśnik", "Powódka", 332, "Powódka", "Sprawa o sukcesję i część domu przeciw Marcinowi Sitarskiemu", wariant="Starsińska [?]")

# Skan 333
add_mention("Sitarski", "Marcin", "Kraśnik", "Rajca / Pozwany / Manifestujący", 333, "Pozwany / Manifestujący", "Dok. kontumacji oraz manifestacja z zeznaniem Wojciecha Lisa")
add_mention("Starsińska", "Katarzyna", "Kraśnik", "Powódka", 333, "Powódka", "Dok. kontumacji Marcina Sitarskiego", wariant="Starsińska [?]")
add_mention("Kawrocki", "Stanisław", "Kraśnik", "Powód", 333, "Powód", "Sprawa z Jakubem Wardęgą")
add_mention("Wardęga", "Jakub", "Kraśnik / Dzierzkowice", "Pozwany", 333, "Pozwany", "Sprawa ze Stanisławem Kawrockim")
add_mention("Przyłuba", "Krzysztof", "Kraśnik", "Powód", 333, "Powód", "Spór z Wojciechem Wardęgą o granicę i zaoranie miedzy")
add_mention("Wardęga", "Wojciech", "Kraśnik", "Pozwany / Strona", 333, "Pozwany / Strona", "Spór z Krzysztofem Przyłubą; relacja")
add_mention("Zając", "Wojciech", "Kraśnik", "Uczciwy / Manifestujący", 333, "Manifestujący", "Manifestacja o szkodę w ogrodzie i płocie przez bydło", wariant="Zając [?]")
add_mention("Lis", "Wojciech", "Kraśnik", "Świadek", 333, "Świadek", "Zeznanie w manifestacji Marcina Sitarskiego")

# Skan 334
add_mention("Grudniowic", "Jan", "Kraśnik", "Manifestujący", 334, "Manifestujący", "Manifestacja o niedotrzymanie terminu")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 334, "Wójt Kraśnicki", "Limitatio Causarum na czas żniw 1682 r.")
add_mention("Łaciński", "Wojciech", "Kraśnik", "Młynarz", 334, "Właściciel posesji", "Wizja ławników w domu i ogrodzie przy granicy z gruntem żydowskim")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 334, "Ławnik delegowany", "Wizja w domu młynarza Wojciecha Łacińskiego")
add_mention("Chrzelewski", "Jan", "Kraśnik", "Ławnik Kraśnicki", 334, "Ławnik delegowany", "Wizja w domu młynarza Wojciecha Łacińskiego")

# Skan 335
add_mention("Mendel", "[Żyd]", "Kraśnik", "Żyd / Powód", 335, "Powód", "Sprawa przeciw Wojciechowi Zarzieckiemu [?] o dług", wariant="Mendel Josekowic")
add_mention("Zarziecki", "Wojciech", "Kraśnik", "Pozwany", 335, "Pozwany", "Nakaz zapłaty długu Żydowi Mendlowi Josekowicowi", wariant="Zarziecki [?]")
add_mention("Paszkowski", "Paweł", "Kraśnik", "Powód", 335, "Powód", "Sprawa przeciw Janowi Barankowicowi o zniewagę i dług (2 sesje)", wariant="Pąskowski [?]")
add_mention("Barankowic", "Jan", "Kraśnik", "Pozwany", 335, "Pozwany", "Sprawa z Pawłem Paszkowskim (2 sesje)")
add_mention("Grabiec", "Wojciech", "Kraśnik", "Powód", 335, "Powód", "Spór z Mikołajem Słabowiczem [?] o grunt i miedzę", wariant="Grzebień [?]")
add_mention("Słabowicz", "Mikołaj", "Kraśnik", "Pozwany", 335, "Pozwany", "Spór z Wojciechem Grabcem o grunt i miedzę", wariant="Słabowicz [?]")

# Skan 336
add_mention("Kowalik", "Tomasz", "Kraśnik", "Pozwany", 336, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Mendla")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Instygator", 336, "Instygator", "Instancja przeciw Tomaszowi Kowalikowi")
add_mention("Grudniewic", "Bartłomiej", "Kraśnik", "Uczciwy / Protestujący", 336, "Protestujący", "Protestacja przeciw Marcinowi Sitarskiemu o zasługi")
add_mention("Sitarski", "Marcin", "Kraśnik", "Uczciwy / Pozwany", 336, "Pozwany", "Protestacja Bartłomieja Grudniewica")
add_mention("Łachorowski", "Aleksander", "Kraśnik", "Powód", 336, "Powód", "Sprawa przeciw żonie Andrzeja Kantorka o ekspensa", wariant="Lachorowski [?]")
add_mention("Kantorek", "Andrzej", "Kraśnik", "Mąż pozwanej", 336, "Wzmiankowany (małżonek)", "Sprawa Aleksandra Łachorowskiego przeciw żonie Kantorka")
add_mention("Erszko", "Wigdorowic", "Kraśnik", "Żyd / Powód", 336, "Powód", "Sprawa przeciw wdowie Grochowej o 15 złp")
add_mention("Grochowa", "[Wdowa]", "Kraśnik", "Uczciwa Wdowa / Pozwana", 336, "Pozwana", "Nakaz zapłaty 15 złp Żydowi Erszkowi Wigdorowicowi")
add_mention("Korbanowski", "Tomasz", "Kraśnik", "Uczciwy / Pozwany", 336, "Submittent / Pozwany", "Submisja na 15 złp; protestacja Benedykta Kowalczyka o pobicie")
add_mention("Kowalczyk", "Benedykt", "Kraśnik", "Protestujący / Poszkodowany", 336, "Protestujący", "Protestacja przeciw Tomaszowi Korbanowskiemu o pobicie w głowę")

# Skan 337
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Ławnik Przysięgły Kraśnicki", 337, "Aresztujący", "Potrójny areszt na gruncie Błam P. Sikorskiego przeciw Monice Niużkiewiczowej")
add_mention("Sikorski", "[Pan]", "Kraśnik", "Właściciel gruntu", 337, "Wzmiankowany", "Grunt zwany Błam objęty aresztem")
add_mention("Niużkiewiczowa", "Monika", "Kraśnik", "Pani / Pozwana", 337, "Objęta aresztem", "Zakaz orania gruntu Błam", wariant="Miuszkiewiczowa [?]")
add_mention("Cwieczek", "Augustyn", "Kraśnik", "Uczciwy / Nabywca", 337, "Nabywca", "Kwitacja (przekr.) i kupno placu/ogrodu na Przedmieściu Podleśnym za 50 złp")
add_mention("Cwieczkowa", "Elżbieta", "Kraśnik", "Nabywczyni (małżonka)", 337, "Nabywczyni", "Kupno placu i ogrodu na Przedmieściu Podleśnym z mężem Augustynem")
add_mention("Jerecbuscowa", "Jadwiga", "Kraśnik", "Wdowa / Sprzedająca", 337, "Sprzedająca", "Sprzedaż placu i ogrodu na Przedmieściu Podleśnym za 50 złp")
add_mention("Dudek", "Wawrzyniec", "Kraśnik (Przedmieście)", "Opiekun dzieci", 337, "Opiekun / Asystujący", "Zezwolenie na sprzedaż ogrodu przez Jadwigę Jerecbuscową")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt i Sędzia Kraśnicki", 337, "Wójt i Sędzia", "Rezygnacja w domu wójtowskim")
add_mention("Jaroszka", "Andrzej", "Kraśnik (Przedmieście Podleśne)", "Sąsiad", 337, "Wzmiankowany (miedza)", "Sąsiad sprzedawanego ogrodu", wariant="Taraska [?]")
add_mention("Prugi", "Wojciech", "Kraśnik (Przedmieście Podleśne)", "Sąsiad", 337, "Wzmiankowany (miedza)", "Sąsiad sprzedawanego ogrodu", wariant="Prugi [?]")

# Skan 338
add_mention("Zajączek", "Wojciech", "Kraśnik", "Uczciwy / Ławnik Kraśnicki / Powód", 338, "Powód / Ławnik", "Skarga na Jana Dziadupka o zburzenie ściany; wizja szkody na gruncie Zioski")
add_mention("Dziadupek", "Jan", "Kraśnik", "Uczciwy / Pozwany", 338, "Pozwany", "Spór z Wojciechem Zajączkiem o wybicie ściany przez żonę")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Sławetny / Ławnik / Powód", 338, "Powód", "Sprawa przeciw Monice Niużkiewiczowej o sukcesję i zapis")
add_mention("Niużkiewiczowa", "Monika", "Kraśnik", "Pani / Pozwana", 338, "Pozwana", "Sprawa z Tomaszem Pazikiewicem o sukcesję (dylacja)", wariant="Miuszkiewiczowa [?]")
add_mention("Ziosko", "Wojciech", "Kraśnik", "Uczciwy / Poszkodowany", 338, "Poszkodowany", "Wizja szkody w zbożu i grochu przez bydło", wariant="Ziosko [?]")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 338, "Wójt Kraśnicki", "Delegacja ławnika i pisarza na wizję szkody")

# Skan 339
add_mention("Srebrnicki", "Jan", "Kraśnik", "Sługa miejski (Woźny)", 339, "Protestujący / Poszkodowany", "Protestacja przeciw Tomaszowi Kowalczykowi o pobicie na drodze", wariant="Serebnicki [?]")
add_mention("Kowalczyk", "Tomasz", "Kraśnik", "Pozwany", 339, "Pozwany / Sprawca", "Pobicie woźnego Jana Srebrnickiego z Błażejem", wariant="Banaszek")
add_mention("Błażej", "[Nieznany]", "Kraśnik", "Współsprawca", 339, "Współsprawca", "Współudział w pobiciu woźnego Jana Srebrnickiego")
add_mention("Banaszkiewic", "Wojciech", "Kraśnik", "Instygator / Sławetny", 339, "Powód (Instygator)", "Sprawa przeciw braciom Soleckim o niezapłacenie grzywien")
add_mention("Solecki", "Stanisław", "Kraśnik", "Pozwany", 339, "Pozwany", "Nakaz aresztowania za niezapłacenie grzywien dekretowych")
add_mention("Solecki", "Szymon", "Kraśnik", "Pozwany", 339, "Pozwany", "Nakaz aresztowania za niezapłacenie grzywien dekretowych")
add_mention("Baranowic", "Jan", "Kraśnik", "Pan / Pozwany", 339, "Pozwany (Contumax)", "Niestawiennictwo z instancji Józefa [?]")

# Skan 340
add_mention("Baranowic", "Jan", "Kraśnik", "Pan / Pozwany", 340, "Pozwany (Contumax)", "Nakaz zapłaty szkody w dwie niedziele")
add_mention("Zogay", "Wojciech", "Kraśnik", "Pozwany", 340, "Pozwany (Contumax)", "Kontumacja z instancji Żyda Erszka Wigdorowicza o 6 złp", wariant="Rogay [?]")
add_mention("Erszko", "Wigdorowic", "Kraśnik", "Niewierny Żyd / Instygator", 340, "Instygator", "Sprawa o 6 złp przeciw Wojciechowi Zogayowi")
add_mention("Tarabowicz", "Konran", "Kraśnik", "Przeor / Dyrektor Różańca Św.", 340, "Powód", "Sprawa przeciw Marcinowi Sitarskiemu o zapis na Różaniec Św.", wariant="Konran [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 340, "Pozwany / Sprawca", "Sprawa o zapis na Różaniec Św.; napaść na Macieja Kopta")
add_mention("Piotrowczykowa", "Maryna", "Kraśnik", "Świadek", 340, "Świadek", "Zeznanie o wykopaniu garnków i miedzi spod progu")
add_mention("Kopt", "Maciej", "Kraśnik", "Protestujący / Poszkodowany", 340, "Protestujący", "Protestacja przeciw Kazimierzowi Spodniewicowi i Marcinowi Sitarskiemu", wariant="Kopt [?]")
add_mention("Spodniewic", "Kazimierz", "Kraśnik", "Tkacz / Pozwany", 340, "Pozwany / Sprawca", "Napaść z szablą i kijami na Macieja Kopta w domu Sitarskiego")

# Skan 341
add_mention("Rabacki", "Józef", "Kraśnik", "Pracowity / Protestujący", 341, "Protestujący", "Protestacja przeciw Szymonowi Soleckiemu i Mariannie Sitarskiej", wariant="Kabacki [?]")
add_mention("Solecki", "Szymon", "Kraśnik", "Pozwany", 341, "Pozwany", "Zwołanie ludzi przeciw Józefowi Rabackiemu")
add_mention("Sitarska", "Marianna", "Kraśnik", "Pozwana", 341, "Pozwana", "Podżeganie do bicia Józefa Rabackiego")
add_mention("Kłopotek", "Tomasz", "Kraśnik", "Uczciwy / Protestujący", 341, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Andrzejowi słudze Twardowica", wariant="Kłopotko [?]")
add_mention("Andrzej", "[Sługa Twardowica]", "Kraśnik", "Sługa Stanisława Twardowica", 341, "Pozwany / Sprawca", "Pobicie Tomasza Kłopotka na drodze")
add_mention("Twardowic", "Stanisław", "Kraśnik", "Pan sługi Andrzeja", 341, "Wzmiankowany", "Chlebodawca Andrzeja pozwanego przez Kłopotka")
add_mention("Kłopotek", "Paweł", "Kraśnik", "Brat stryjeczny Tomasza", 341, "Wzmiankowany (sąsiad)", "Dom przy którym pobito Tomasza Kłopotka")
add_mention("Norkowski", "Paweł", "Kraśnik", "Ławnik Kraśnicki", 341, "Wzmiankowany", "Parobek P. Norkowskiego świadkiem pobicia Kłopotka")
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 341, "Powód", "Wyrok przeciw Wojciechowi Zogayowi o 40 złp [?]", wariant="Mendel Josekowic")
add_mention("Zogay", "Wojciech", "Kraśnik", "Pozwany", 341, "Pozwany", "Nakaz zapłaty 40 złp [?] Żydowi Mendlowi Josekowicowi", wariant="Rogay [?]")

# Skan 342
add_mention("Chmarowic", "Paweł", "Kraśnik", "Sławetny / Powód", 342, "Powód", "Ugoda z Maciejem Kempą o zaoranie miedzy i siano")
add_mention("Kempa", "Maciej", "Kraśnik", "Uczciwy / Pozwany", 342, "Pozwany", "Ugoda z Pawłem Chmarowicem o miedzę i siano")
add_mention("Raimak", "Maciej", "Kraśnik", "Instygator / Poszkodowany", 342, "Instygator / Poszkodowany", "Zeznania świadków o pobiciu przez Kazimierza Pawelca", wariant="Rainak [?]")
add_mention("Heliasz", "[Żyd Karczmarz]", "Kraśnik", "Niewierny Żyd Karczmarz / Obywatel", 342, "Świadek (1)", "Zeznanie o bójce Kazimierza Pawelca z Maciejem Raimakiem; zajście z Pałką")
add_mention("Pawelec", "Kazimierz", "Kraśnik", "Sprawca", 342, "Sprawca", "Bójka z Maciejem Raimakiem w karczmie Żyda Heliasza", wariant="Pawełek [?]")
add_mention("Staszyńska", "Ewa", "Kraśnik", "Uczciwa / Świadek", 342, "Świadek (2)", "Zeznanie o pobiciu żony Raimaka przez Kostygową [?]", wariant="Grulicha, Stasikowa [?]")
add_mention("Kostygowa", "[Niewiasta]", "Kraśnik", "Wzmiankowana", 342, "Wzmiankowana (sprawczyni)", "Pobicie żony Macieja Raimaka", wariant="Kostygowa [?]")
add_mention("Pasek", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 342, "Świadek", "Zeznanie z instancji Macieja Pałki o napaści u Żyda Heliasza")
add_mention("Pałka", "Maciej", "Kraśnik", "Instygator", 342, "Instygator", "Sprawa o napaść przy piwie u Żyda Heliasza")

# Skan 343
add_mention("Gorlicka", "Ewa", "Kraśnik", "Uczciwa / Świadek", 343, "Świadek (1)", "Zeznanie o 5 złp na wykupienie czapki z zakrystii i o Sitarskim")
add_mention("Gacławski", "Piotr", "Kraśnik", "Nieboszczyk", 343, "Wzmiankowany (zmarły)", "Za niego dano 5 złp na wykupienie czapki", wariant="Gacławski [?]")
add_mention("Rybowski", "[Pan]", "Kraśnik", "Mieszkaniec", 343, "Wzmiankowany", "Rozmowa z Sitarskim o skradzionej czapce", wariant="Rybowski [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Rajca Kraśnicki / Pozwany", 343, "Pozwany", "Sprawa z przeorem klasztoru kraśnickiego o skradzioną czapkę")
add_mention("Michał", "[Mieszczanin Kraśnicki]", "Kraśnik", "Uczciwy Mieszczanin / Świadek", 343, "Świadek (2)", "Zeznanie o słowach żony Sitarskiego w sprawie czapki")
add_mention("Baszkowska", "Anna", "Kraśnik", "Świadek", 343, "Świadek (3)", "Zeznanie o rozmowie w domu Sitarskich o czapce i srebrze")
add_mention("Pielaszkowa", "Agnieszka", "Kraśnik", "Pani", 343, "Wzmiankowana", "Obecna przy rozmowie u Sitarskich o czapce")

# Skan 344
add_mention("Sitarski", "Marcin", "Kraśnik", "Rajca Kraśnicki / Pozwany", 344, "Pozwany", "Odroczenie sprawy o czapkę z przeorem do środy")
add_mention("Kominkowic", "Wojciech", "Kraśnik", "Uczciwy / Ojciec", 344, "Manifestujący", "Manifestacja z żoną Zofią przeciw Mariannie Sitarskiej o czary i uwodzenie syna")
add_mention("Kominkowicowa", "Zofia", "Kraśnik", "Uczciwa / Matka", 344, "Manifestująca", "Manifestacja przeciw Mariannie Sitarskiej o syna Szymona")
add_mention("Sitarska", "Marianna", "Kraśnik", "Małżonka Marcina Sitarskiego", 344, "Pozwana", "Oskarżenie o uwodzenie Szymona Kominkowica i dawanie mu korzeni/ziela")
add_mention("Kominkowic", "Szymon", "Kraśnik", "Syn Wojciecha i Zofii", 344, "Wzmiankowany (syn)", "Uwodzony od dwóch lat przez Mariannę Sitarską")

# Skan 345
add_mention("Mendel", "[Żyd]", "Kraśnik", "Niewierny Żyd / Powód", 345, "Powód", "Sprawa przeciw Wojciechowi Zogayowi o 17 złp", wariant="Mendel Josekowic")
add_mention("Zogay", "Wojciech", "Kraśnik", "Uczciwy / Pozwany", 345, "Pozwany", "Dylacja na zapłacenie 17 złp Żydowi Mendlowi po św. Michale", wariant="Rogay [?]")
add_mention("Pałka", "Maciej", "Kraśnik", "Powód", 345, "Powód", "Wyrok przeciw Kazimierzowi Rzozowskiemu za napaść w gospodzie")
add_mention("Rzozowski", "Kazimierz", "Kraśnik", "Pozwany", 345, "Pozwany / Skazany", "Kara więzienia w niedzielę i przeprosiny za napaść na Macieja Pałkę")
add_mention("Łężyński", "Paweł", "Kraśnik", "Współsprawca", 345, "Współsprawca", "Udział z Rzozowskim w napaści na Macieja Pałkę w gospodzie")
add_mention("Kłopotek", "Tomasz", "Kraśnik", "Powód", 345, "Powód", "Sprawa przeciw Andrzejowi o pobicie (nakaz przysięgi oczyszczającej)")
add_mention("Andrzej", "[Sługa Twardowica]", "Kraśnik", "Sługa / Pozwany", 345, "Pozwany", "Nakaz przysięgi iż niewinien rany zadanej Tomaszowi Kłopotkowi")

# Skan 346
add_mention("Chmarowic", "Paweł", "Kraśnik", "Sławetny / Powód", 346, "Powód", "Sprawa przeciw Maciejowi Peonikowi o spasienie trawy")
add_mention("Peonik", "Maciej", "Kraśnik", "Pozwany", 346, "Pozwany", "Sprawa z Pawłem Chmarowicem o spasienie trawy", wariant="Pionek [?], Pionik [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Pozwany", 346, "Pozwany / Skazany", "Wyrok nakazujący oddanie czapki ze srebrnymi krzyżykami lub zapłatę konwentowi")

# Skan 347
add_mention("Mazurowa", "Krystyna", "Kraśnik", "Powódka", 347, "Powódka", "Ugoda z bratem Tomaszem Haburem o sukcesję", wariant="Kuyonkowa")
add_mention("Habur", "Tomasz", "Kraśnik", "Brat Krystyny / Pozwany", 347, "Pozwany", "Ugoda z siostrą Krystyną Mazurową o sukcesję")
add_mention("Pazikiewic", "Tomasz", "Kraśnik", "Sławetny / Powód", 347, "Powód", "Dylacja na świadków w sprawie przeciw Monice Niużkiewiczowej")
add_mention("Niużkiewiczowa", "Monika", "Kraśnik", "Sławetna / Pozwana", 347, "Pozwana", "Dylacja na świadków w sprawie z Tomaszem Pazikiewicem", wariant="Miuszkiewiczowa [?]")
add_mention("Srebrnicki", "Jan", "Kraśnik", "Opatrzny / Powód", 347, "Powód", "Sprawa przeciw Sobestianowi Kowalskiemu o pobicie i wydarcie sukni", wariant="Serebnicki [?]")
add_mention("Kowalski", "Sobestian", "Kraśnik", "Uczciwy / Pozwany", 347, "Pozwany", "Sprawa z Janem Srebrnickim o pobicie i wydarcie sukni", wariant="Kondrat [?]")
add_mention("Poronin", "Michał", "Kraśnik", "Poszkodowany", 347, "Poszkodowany (obdukcja)", "Obdukcja ran zadanych przez Grzymułę w karczmie na sobótce")
add_mention("Grzymuła", "[Nieznany]", "Kraśnik", "Sprawca", 347, "Sprawca", "Pobicie Michała Poronina w karczmie na sobótce")
add_mention("Małkowiczowic", "Stanisław", "Kraśnik", "Uczciwy Mieszczanin / Kowal", 347, "Protestujący / Poszkodowany", "Protestacja i obdukcja ran przeciw Janowi Rycekowi kowalowi", wariant="Kowal")
add_mention("Rycek", "Jan", "Kraśnik", "Kowal / Pozwany", 347, "Pozwany / Sprawca", "Napaść i zranienie Stanisława Małkowiczowica w gospodzie", wariant="Ryczek [?]")
add_mention("Balcerowski", "Sobestian", "Kraśnik", "Ławnik Kraśnicki", 347, "Ławnik delegowany", "Obdukcja ran Stanisława Małkowiczowica")
add_mention("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Ławnik Kraśnicki", 347, "Ławnik delegowany", "Obdukcja ran Stanisława Małkowiczowica")
add_mention("Janaszkowic", "Walenty", "Kraśnik", "Wójt Kraśnicki", 347, "Wójt Kraśnicki", "Delegacja ławników na obdukcję ran Małkowiczowica")

# Skan 348
add_mention("Małkowiczowic", "Stanisław", "Kraśnik", "Mieszczanin / Kowal", 348, "Poszkodowany (obdukcja)", "Dok. opisu ran na głowie, nad brwią i na ramieniu od Jana Ryceka", wariant="Kowal")
add_mention("Rycek", "Jan", "Kraśnik", "Kowal / Sprawca", 348, "Sprawca", "Wskazany jako sprawca ran Stanisława Małkowiczowica", wariant="Ryczek [?]")
add_mention("Pastuszkowa", "Agnieszka", "Kraśnik", "Uczciwa / Świadek", 348, "Świadek", "Zeznanie na rzecz Józefa Rabackiego o bójce u Żyda Mośka")
add_mention("Pastuszka", "Stanisław", "Kraśnik", "Mąż Agnieszki", 348, "Wzmiankowany (małżonek)", "Mąż świadka Agnieszki Pastuszkowej")
add_mention("Rabacki", "Józef", "Kraśnik", "Instygator / Poszkodowany", 348, "Instygator / Poszkodowany", "Szarpanie za włosy przed sienią Żyda Mośka")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 348, "Wzmiankowany", "Gospoda u Żyda Mośka miejscem bójki")
add_mention("Sitarski", "Marcin", "Kraśnik", "Uczestnik zajścia", 348, "Wzmiankowany", "Obecny przy bójce u Żyda Mośka")
add_mention("Sitarska", "Marianna", "Kraśnik", "Uczestniczka zajścia", 348, "Wzmiankowana", "Obecna z mężem przy bójce u Żyda Mośka")
add_mention("Pałka", "Maciej", "Kraśnik", "Uczestnik zajścia", 348, "Wzmiankowany", "Obecny przy bójce u Żyda Mośka")

# Skan 349
add_mention("Chmarowic", "Paweł", "Kraśnik", "Sławetny / Powód", 349, "Powód", "Zeznania świadków i wyrok przeciw Maciejowi Peonikowi")
add_mention("Peonik", "Maciej", "Kraśnik", "Uczciwy / Pozwany", 349, "Pozwany / Skazany", "Wyrok za pasienie bydła na łące Grochowskiej i zniesławienie przez żonę", wariant="Pionek [?], Pionik [?]")
add_mention("Prokopek", "Wawrzyniec", "Kraśnik", "Uczciwy człowiek sędziwy / Świadek", 349, "Świadek (1)", "Zeznanie o pasieniu bydła przez Peonika na łące Grochowskiej")
add_mention("Mazurek", "Tomasz", "Kraśnik", "Uczciwy / Świadek", 349, "Świadek (2)", "Zeznanie o zniesławieniu syna Chmarowica przez żonę Peonika")
add_mention("Kułakówna", "Katarzyna", "Kraśnik", "Świadek", 349, "Świadek", "Zeznanie na rzecz Józefa Rabackiego o zabawie u Sitarskiego i bójce u Mośka Żyda", wariant="Kuliszówna [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Gospodarz", 349, "Wzmiankowany", "Muzyka i zabawa w domu Sitarskiego")
add_mention("Solecki", "Szymon", "Kraśnik", "Uczestnik zajścia", 349, "Wzmiankowany", "Obecny u Sitarskiego i u Mośka Żyda")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 349, "Wzmiankowany", "Zajście u Mośka Żyda")
add_mention("Pałka", "Maciej", "Kraśnik", "Uczestnik zajścia", 349, "Wzmiankowany", "Przyjście do Mośka Żyda z Rabackim")
add_mention("Rabacki", "Józef", "Kraśnik", "Instygator", 349, "Instygator", "Zeznanie Katarzyny Kułakówny na rzecz Rabackiego")

# Skan 350
add_mention("Kułakówna", "Katarzyna", "Kraśnik", "Świadek", 350, "Świadek (dok.)", "Dokończenie zeznania o czapce Soleckiego i Pałce", wariant="Kuliszówna [?]")
add_mention("Chmielik", "Mikołaj", "Kraśnik", "Świadek", 350, "Świadek (1)", "Zeznanie z instancji Sitarskiej o bójce u Mośka Żyda")
add_mention("Młynarczyk", "Jan", "Kraśnik", "Uczciwy Mieszczanin Kraśnicki / Świadek", 350, "Świadek (2)", "Zeznanie z instancji Sitarskiej o szarpaniu żony Sitarskiego", wariant="Młynarz [?]")
add_mention("Sitarski", "Marcin", "Kraśnik", "Powód", 350, "Powód", "Skarga z żoną przeciw Maciejowi Pałce i Józefowi Rabackiemu")
add_mention("Sitarska", "Marianna", "Kraśnik", "Powódka / Poszkodowana", 350, "Powódka / Poszkodowana", "Zniesławienie i pobicie u Mośka Żyda")
add_mention("Pałka", "Maciej", "Kraśnik", "Pozwany", 350, "Pozwany", "Skarga Marcina i Marianny Sitarskich")
add_mention("Rabacki", "Józef", "Kraśnik", "Pozwany", 350, "Pozwany", "Skarga Marcina i Marianny Sitarskich")
add_mention("Raimak", "Maciej", "Kraśnik", "Uczestnik zajścia", 350, "Wzmiankowany", "Współudział z Rabackim w szarpaniu Sitarskiej u Mośka Żyda", wariant="Rainak [?]")
add_mention("Solecki", "Szymon", "Kraśnik", "Uczestnik zajścia", 350, "Wzmiankowany", "Wypadł bez czapki do sieni u Mośka Żyda")
add_mention("Mosiek", "[Żyd]", "Kraśnik", "Żyd", 350, "Wzmiankowany", "Gospoda u Mośka Żyda miejscem zajścia")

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

with open("gen_data_j21_part14.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part14.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
