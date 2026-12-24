# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part13.json", "r", encoding="utf-8") as f:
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
    # #301
    ("Solecki", "Szymon", "Kraśnik", "Mieszczanin", 301, "Zwolniony za poręczeniem", "Wypuszczony z więzienia za poręczeniem 6 mieszczan."),
    ("Mikołajowic", "Maciej", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego."),
    ("Górka", "Tomasz", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego.", "Górkowski [?]"),
    ("Borkowski", "Ignacy", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego."),
    ("Partyka", "Stanisław", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego."),
    ("Sadzeń", "Bartosz", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego."),
    ("Dudek", "Wawrzyniec", "Kraśnik", "Poręczyciel", 301, "Poręczyciel", "Ręczył za Szymona Soleckiego."),
    ("Tokarz", "Piotr", "Kraśnik", "Mieszczanin", 301, "Aktor / Powód", "Spór ze Stanisławem Cieszkowicem o pożyczone złote."),
    ("Cieszkowic", "Stanisław", "Kraśnik", "Kuśnierz", 301, "Pozwany", "Pozwany przez Piotra Tokarza oraz cech kuśnierski."),
    ("Pąskowicz", "Tomasz", "Kraśnik", "Cechmistrz kuśnierski / Ławnik", 301, "Aktor / Cechmistrz", "Skarga przeciwko Stanisławowi Cieszkowicowi o pobicie."),

    # #302
    ("Cieszkowic", "Stanisław", "Kraśnik", "Kuśnierz", 302, "Skazany", "Skazany na 12 niedziel wieży, 20 grzywien sądowi, 10 grzywien szpitalowi i 30 plag lub wosk.", "Cieślik [?]"),
    ("Pąskowicz", "Tomasz", "Kraśnik", "Cechmistrz kuśnierski", 302, "Poszkodowany", "Wyrok nakazał publiczne przeprosiny cechmistrza i cechu."),

    # #303
    ("Cieszkowic", "Stanisław", "Kraśnik", "Kuśnierz", 303, "Skazany", "Zakończenie wyroku w sprawie cechu kuśnierskiego."),
    ("Grot", "Józef", "Kraśnik", "Mieszczanin", 303, "Pozwany", "Nakaz rozliczenia 6 złp wdowie Zofii."),
    ("Wawrzyka", "Wojciech", "Kraśnik", "Mieszczanin", 303, "Aktor / Powód", "Spór z Jakubem Lisem o zaoranie gruntu.", "Wawrzyko [?]"),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 303, "Pozwany", "Spór z Wojciechem Wawrzyką o grunt."),

    # #304
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 304, "Aktor / Powód", "Spór z Jakubem Lisem i żoną o dług po śp. Julianku."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 304, "Pozwany", "Spór z Żydem Feliksem oraz z W. Wawrzyką."),
    ("Szaja", "Marek", "Kraśnik", "Żyd kraśnicki", 304, "Aktor / Powód", "Spór z Kazimierzem Barcheńskim o gorzałkę."),
    ("Barcheński", "Kazimierz", "Kraśnik", "Mieszczanin", 304, "Pozwany", "Nakaz zapłaty za gorzałkę Żydowi Markowi Szai."),
    ("Wawrzyka", "Wojciech", "Kraśnik", "Mieszczanin", 304, "Aktor / Powód", "Nakaz przysięgi oczyszczającej J. Lisa w sprawie gruntu."),

    # #305
    ("Wawrzyka", "Wojciech", "Kraśnik", "Mieszczanin", 305, "Aktor / Powód", "Zakończenie sprawy o grunt (12 groszy zgody)."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 305, "Pozwany", "Uwolniony po przysiędze w sprawie W. Wawrzyki."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Mieszczanin", 305, "Aktor / Powód", "Spory z Janem Rzepą oraz Wojciechem Bartoszem."),
    ("Rzepa", "Jan", "Kraśnik", "Mieszczanin", 305, "Pozwany", "Sprawa z Tomaszem Jajczykiem o szkodę."),
    ("Bartosz", "Wojciech", "Kraśnik", "Mieszczanin", 305, "Pozwany", "Spór z Tomaszem Jajczykiem o pożyczone pieniądze."),
    ("Zyzik", "Wojciech", "Kraśnik", "Mieszczanin", 305, "Aktor / Powód", "Spór z Maciejem Bieszczadkiem o dług i rachunek.", "Żyzik [?]"),
    ("Bieszczadek", "Maciej", "Kraśnik", "Mieszczanin", 305, "Pozwany", "Nakaz stawienia się z rachunkami w sporze z W. Zyzikiem.", "Bieszczad [?]"),

    # #306
    ("Sadowska", "Marianna", "Kraśnik", "Mieszczanka", 306, "Aktorka / Powódka", "Spór ze Stanisławem Postą o zniewagę słowną.", "Sulejowska [?]"),
    ("Posta", "Stanisław", "Kraśnik", "Mieszczanin", 306, "Pozwany", "Spór z Marianną Sadowską."),
    ("Wilkowa", "Dorota", "Kraśnik", "Wdowa po Tomaszu Wilku młynarzu", 306, "Sprzedająca", "Rezygnacja gruntu przy młynie na rzecz Andrzeja Mostrąga z Wąwolnicy."),
    ("Wilk", "Jan", "Kraśnik", "Młynarz / Syn Tomasza", 306, "Sprzedający", "Współsprzedający grunt przy młynie z matką Dorotą."),
    ("Mostrąg", "Andrzej", "Wąwolnica", "Pracowity / Nabywca", 306, "Kupujący", "Nabył grunt przy młynie od rodziny Wilków."),
    ("Kilian", "Wojciech", "Kraśnik", "Sąsiad", 306, "Sąsiad", "Sąsiad gruntu przy młynie."),

    # #307
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik przysięgły", 307, "Protestujący", "Protestacja przeciw Janowi Kozłowskiemu o obrazę słowną i pomówienie."),
    ("Kozłowski", "Jan", "Kraśnik", "Szlachetny", 307, "Pozwany", "Oskarżony przez ławnika W. Dubiela o obrazę i pomówienie."),

    # #308
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik / Aktor", 308, "Aktor / Powód", "Proces z bratową Anną Dubielową o stodołę i ogród po Michale Dubielu (30 złp)."),
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa po Michale Dubielu", 308, "Pozwana", "Nakaz zapłaty 30 złp W. Dubielowi za 3-letnie trzymanie ogrodu i stodoły."),
    ("Grymuszka", "Jan", "Kraśnik", "Ławnik i opiekun", 308, "Opiekun pozwanej", "Asystował Annie Dubielowej w sprawie z W. Dubielem."),

    # #309
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik / Sprzedający", 309, "Sprzedający", "Sprzedaż dóbr po śp. Michale Dubielu rajcy Pawłowi Chmarowicowi za 120 złp."),
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa", 309, "Pozwana / Uwolniona", "Uwolniona od odpowiedzialności za spalenie stodoły w wielkim pożarze."),
    ("Paluch", "Jan", "Kraśnik", "Ławnik przysięgły", 309, "Uczestnik rezygnacji", "Obecny przy rezygnacji dóbr dla Pawła Chmarowica."),
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca kraśnicki", 309, "Kupujący", "Nabył dobra po M. Dubielu od W. Dubiela za 120 złp."),

    # #310
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik przysięgły", 310, "Kwitowany", "Otrzymał uroczystą kwitację Bractwa Różańcowego ze spłaty 50 złp."),
    ("Pomoracki", "Augustyn", "Kraśnik", "Ksiądz / Prepozyt różańcowy", 310, "Kwitujący", "Kwitował Walentego Dubielowica z 50 złp."),
    ("Chmarowic", "Paweł", "Kraśnik", "Starszy Bractwa Różańcowego", 310, "Kwitujący", "Wystąpił ze starszymi bractwa przy kwitacji W. Dubielowica."),
    ("Balcerowski", "Sobestian", "Kraśnik", "Starszy Bractwa Różańcowego", 310, "Kwitujący", "Wystąpił przy kwitacji W. Dubielowica."),

    # #311
    ("Pąskowicz", "Tomasz", "Kraśnik", "Ławnik przysięgły", 311, "Zapisujący czynsz", "Zapisał czynsz 3 złp 15 gr od 50 złp Bractwu Różańcowemu na niwie wrocławskiej."),
    ("Pąskowiczowa", "Anna", "Kraśnik", "Żona T. Pąskowicza", 311, "Współzapisująca", "Wspólnie z mężem Tomaszem zapisała czynsz Bractwu Różańcowemu."),
    ("Kuflowicz", "Stanisław", "Kraśnik", "Zmarły mieszczanin", 311, "Testator", "Z jego testamentu pochodziła suma 50 złp na niwie wrocławskiej.", "Kuflowic [?]"),

    # #312
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca kraśnicki", 312, "Kładący areszt", "Położył areszt na sumach po śp. Michale Dubielowicu."),
    ("Szulowski", "Jan", "Kraśnik", "Bednarz", 312, "Składający submisję", "Zobowiązał się do opłacania czynszu kościołowi i Bractwu Różańcowemu.", "Brulowski [?]"),
    ("Jajczyk", "Tomasz", "Kraśnik", "Mieszczanin", 312, "Aktor / Powód", "Spory z Wojciechem Bartoszem i Pagaczem."),
    ("Bartosz", "Wojciech", "Kraśnik", "Mieszczanin", 312, "Pozwany", "Nakaz przysięgi oczyszczającej."),
    ("Pagacz", "Pagacz", "Kraśnik", "Mieszczanin", 312, "Pozwany", "Sprawa z T. Jajczykiem o spasienie manny."),

    # #313-#314
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 313, "Aktor / Instancja", "Zeznania świadków o długu po śp. Julianku przeciwko J. Lisowi."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 313, "Pozwany", "Spór z Żydem Feliksem o dług pierwszego męża żony."),
    ("Duda", "Marcin", "Kraśnik", "Mieszczanin / Świadek", 313, "Świadek 1", "Zeznał o długu śp. Julianka u Żyda Feliksa."),
    ("Dudek", "Wawrzyniec", "Kraśnik", "Pracowity / Świadek", 314, "Świadek 2", "Potwierdził upominanie się Żyda Feliksa u Julianka i J. Lisa."),

    # #315-#316
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik", 315, "Mocodawca / Instancja", "Ustanowił pełnomocnikiem J. Palucha w sprawie opiekuńczej przeciw P. Chmarowicowi."),
    ("Paluch", "Jan", "Kraśnik", "Ławnik przysięgły", 315, "Pełnomocnik", "Pełnomocnik W. Dubielowica w sporze z P. Chmarowicem."),
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca kraśnicki", 315, "Pozwany", "Rozliczany przez świadków z opieki nad dobrami po M. Dubielu."),
    ("Komica", "Sobestian", "Kraśnik", "Mieszczanin / Świadek", 315, "Świadek 1", "Zeznał o odbieraniu dóbr po M. Dubielu przez P. Chmarowica.", "Kmieć [?]"),
    ("Wiatrowic", "Szymon", "Kraśnik", "Mieszczanin / Świadek", 315, "Świadek 2", "Zeznał o odebraniu dwóch kłód żyta po 12 złp przez P. Chmarowica.", "Wiatrek [?]"),
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa / Świadek", 315, "Świadek 3", "Potwierdziła odbiór dóbr komornianych przez P. Chmarowica."),
    ("Korzanowski", "Tomasz", "Kraśnik", "Świadek", 316, "Świadek 4", "Zeznał o dwóch korcach żyta po 12 złp po śp. Michale Dubielu.", "Kaczorowski [?]"),

    # #317
    ("Zyzik", "Wojciech", "Kraśnik", "Mieszczanin", 317, "Aktor / Powód", "Wygrana sprawa przeciwko M. Bieszczadkowi o 27 złp 15 gr."),
    ("Bieszczadek", "Maciej", "Kraśnik", "Mieszczanin", 317, "Pozwany", "Nakaz zapłaty 27 złp 15 gr W. Zyzikowi."),
    ("Dubiel", "Walenty", "Kraśnik", "Ławnik", 317, "Strona ugody", "Ugoda przyjazna z rajcą Pawłem Chmarowicem (25 złp dla Chmarowica, 20 złp od Pąskowicza)."),
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca kraśnicki", 317, "Strona ugody", "Ugoda z Walentym Dubielowicem w sprawie opieki."),

    # #318-#319
    ("Wójcik", "Andrzej", "Kraśnik", "Mieszczanin", 318, "Aktor / Powód", "Skarga przeciwko Józefowi Babaczkowi o pobicie na drodze."),
    ("Babaczek", "Józef", "Kraśnik", "Pracowity", 318, "Pozwany", "Spór z Andrzejem Wójcikiem o bójkę na saniach.", "Babak [?]"),
    ("Plewnikowa", "Katarzyna", "Kraśnik", "Mieszczanka", 318, "Aktorka / Powódka", "Skarga przeciwko mężowi Jakubowi Plewnikowi o bicie i wygnanie z domu."),
    ("Plewnik", "Jakub", "Kraśnik", "Mieszczanin / Mąż", 318, "Pozwany", "Oskarżony o tyranizowanie żony i pasierbów."),
    ("Plewnik", "Jakub", "Kraśnik", "Mieszczanin", 319, "Skazany / Przepraszający", "Przeprosił żonę Katarzynę; skazany na 3 grzywny na szpital i zakaz bicia pod zakładem 20 grzywien."),
    ("Korecki", "Stanisław", "Kraśnik", "Młodzieniec / Świadek", 319, "Świadek 1", "Zeznał w sprawie Józefa Babaczka.", "Kozłowski [?]"),

    # #320
    ("Korecki", "Stanisław", "Kraśnik", "Młodzieniec / Świadek", 320, "Świadek 1", "Zeznał o bójce na saniach pod borem w drodze z Urzędowa."),
    ("Pezik", "Grzegorz", "Kraśnik", "Uczciwy / Świadek", 320, "Świadek 2", "Zeznał z instancji Józefa Babaczka."),
    ("Wójcik", "Andrzej", "Kraśnik", "Mieszczanin", 320, "Aktor / Pogodzony", "Darował przysięgę J. Babaczkowi i pogodził się."),

    # #321
    ("Solecki", "Szymon", "Kraśnik", "Mieszczanin", 321, "Skazany (pryncypał)", "Wyrok więzienia i grzywien za tumult w mieście."),
    ("Różyński", "Jakub", "Kraśnik", "Mieszczanin", 321, "Skazany", "Wyrok więzienia i grzywien."),
    ("Dymowski", "Paweł", "Kraśnik", "Mieszczanin", 321, "Skazany", "Wyrok więzienia i grzywien."),

    # #322-#324
    ("Dzięciołowa", "Anna", "Kraśnik", "Wdowa / Świadek", 322, "Świadek", "Zeznała o kłótni Zuzanny Pankowej z żoną Andrzeja Panka."),
    ("Panek", "Andrzej", "Kraśnik", "Mieszczanin", 322, "Aktor / Powód", "Sprawa przeciwko Zuzannie Pankowej."),
    ("Pankowa", "Zuzanna", "Stary Kraśnik", "Wdowa", 322, "Pozwana", "Sprawa z Andrzejem Pankiem."),
    ("Grymus", "Wojciech", "Kraśnik", "Uczciwy", 322, "Aktor / Powód", "Spór z Jakubem Liskiem o zaoranie gruntu.", "Grymuszka [?]"),
    ("Lisek", "Jakub", "Kraśnik", "Uczciwy", 322, "Pozwany", "Spór z Wojciechem Grymusem o grunt."),
    ("Borkowski", "Stanisław Dunin", "Kraśnik / Połaniec", "Kasztelan połaniecki / Sędzia delegowany", 322, "Sędzia delegowany", "Wydał w Lublinie dekret w sporze Żyda Abrahama z Opola z Żydami kraśnickimi."),
    ("Zamoyska", "Dorota z Leszczyńskich", "Kraśnik", "Kasztelanowa kijowska / Pani dożywotnia Kraśnika", 322, "Zleceniodawczyni delegacji", "Delegowała kasztelana S. D. Borkowskiego do rozstrzygnięcia sporu żydowskiego."),
    ("Abraham", "Abraham", "Opole Lubelskie", "Żyd z Opola", 322, "Aktor / Powód", "Spór o 2000 złp i 800 złp przeciwko Żydom kraśnickim."),
    ("Markowic", "Wigdor", "Kraśnik", "Żyd kraśnicki", 322, "Pozwany", "Pozwany przez Abrahama z Opola o 2000 złp."),
    ("Koplowicz", "Ersko", "Kraśnik", "Żyd kraśnicki", 322, "Pozwany", "Współpozwany w sporze z Abrahamem z Opola.", "Herszko"),
    ("Moskowic", "Kopel", "Kraśnik", "Żyd kraśnicki", 322, "Pozwany", "Współpozwany o 2000 złp i 800 złp."),
    ("Borkowski", "Stanisław Dunin", "Kraśnik / Połaniec", "Kasztelan połaniecki", 324, "Sędzia delegowany", "Podpisał dekret w Lublinie (800 złp przeciw Koplowi)."),
    ("Bachowski", "Wawrzyniec", "Kraśnik", "Uczciwy / Relator", 324, "Relator", "Złożył relację w sprawie śp. Stanisława Kawrockiego i koni wojennych."),
    ("Kawrocki", "Stanisław", "Kraśnik", "Zmarły mieszczanin", 324, "Wzmiankowany", "Rozliczenie podatków lubelskich i koni po jego śmierci."),

    # #325
    ("Nowak", "Tomasz", "Kraśnik", "Sąsiad / Świadek", 325, "Świadek", "Zeznał o kłótni Zuzanny Pankowej z żoną Andrzeja Panka."),
    ("Przyłuba", "Krzysztof", "Kraśnik", "Mieszczanin", 325, "Aktor / Powód", "Uzyskał kontumację przeciw Maciejowi Skrzypkowi."),
    ("Skrzypek", "Maciej", "Kraśnik", "Mieszczanin", 325, "Pozwany (Contumax)", "Contumax z powództwa Krzysztofa Przyłuby."),
    ("Korzennik", "Heliasz", "Kraśnik", "Żyd kraśnicki", 325, "Aktor / Powód", "Spór z Wojciechem Sosnowskim o białogłowską lisią szubkę w zastawie."),
    ("Sosnowski", "Wojciech", "Kraśnik", "Mieszczanin", 325, "Pozwany", "Spór z Heliaszem Korzennikiem o szubkę lisią."),
    ("Kępka", "Maciej", "Kraśnik", "Pracowity", 325, "Aktor / Powód", "Sprawa przeciwko Łukaszowi Cielakowi o pobicie dzieci i ogrodzenie."),
    ("Cielak", "Łukasz", "Kraśnik", "Mieszczanin", 325, "Pozwany", "Spór z Maciejem Kępką."),
    ("Gąsior", "Wojciech", "Kraśnik", "Sąsiad / Świadek", 325, "Świadek 1", "Zeznał o przynależności roli do Jakuba Liska."),
    ("Pabianek", "Jakub", "Kraśnik", "Świadek", 325, "Świadek 2", "Potwierdził zeznanie W. Gąsiora dla Jakuba Liska."),
    ("Lisek", "Jakub", "Kraśnik", "Uczciwy", 325, "Instancja / Pozwany", "Świadkowie potwierdzili jego prawa do roli przeciw W. Grymusowi.")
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

with open("gen_data_j21_part13.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part13.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
