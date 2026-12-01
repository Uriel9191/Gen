# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part10.json", "r", encoding="utf-8") as f:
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
    # #226-#227
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 226, "Strona kompromisu", "Spór z Piotrem Kołodziejem o garce gorzałczane (32 złp)."),
    ("Kołodziej", "Piotr", "Kraśnik", "Mieszczanin / Kołodziej", 226, "Strona kompromisu", "Kompromis z Żydem Markiem w domu Barbary o 32 złp i 90 złp.", "Kołodziejski [?]"),
    ("Barbara", "Barbara", "Kraśnik", "Gospodyni domu", 226, "Wzmiankowana", "W jej domu odbył się kompromis Marka Żyda z Piotrem Kołodziejem."),
    ("Saraciński", "Serzy", "Kraśnik", "Mieszczanin", 226, "Wzmiankowany", "Wzmiankowany przy rozliczeniu 90 złp."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 227, "Pozwany", "Nakaz odkupienia spalonego garca gorzałczanego (22 złp) u kotlarza."),
    ("Kołodziej", "Piotr", "Kraśnik", "Mieszczanin / Kołodziej", 227, "Aktor / Powód", "Przyznano mu odkupienie garca od Żyda Marka Chaja."),

    # #228
    ("Sokołowski", "Grzegorz", "Kraśnik", "Mieszczanin", 228, "Protestujący", "Protestacja przeciwko Pawłowi Stankowskiemu o najście i pobicie żony.", "Sokołowic [?]"),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin / Szlachetny", 228, "Pozwany / Protestujący", "Wzajemne protestacje z Grzegorzem Sokołowskim."),
    ("Duzik", "Wawrzyniec", "Kraśnik", "Mieszczanin", 228, "Pozwany (Contumax)", "Contumax z instancji ks. Augustyna Pomorackiego (1 złp 15 gr kosztów).", "Duzia [?]"),
    ("Pomoracki", "Augustyn", "Kraśnik", "Ksiądz / Dyrektor Bractwa Różańcowego", 228, "Aktor / Powód", "Instancja przeciwko W. Duzikowi oraz sprawa z Pawłem Szubką."),
    ("Janowski", "Jakub", "Kraśnik", "Relator", 228, "Relator", "Złożył relację w sprawie ks. A. Pomorackiego vs W. Duzika."),
    ("Szubka", "Paweł", "Kraśnik", "Mieszczanin", 228, "Pozwany", "Sprawa z ks. A. Pomorackim o 14,5/15 złp.", "Szubek [?]"),
    ("Chomątowska", "Chomątowska", "Kraśnik", "Mieszczanka", 228, "Pozwana", "Nakaz zapłaty 20 złp Żydówce we dwie niedzieli.", "Chmielowska [?]"),

    # #229
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin / Szlachetny", 229, "Aktor / Powód", "Wygrana sprawa z Kobyłeckim o 8 złp po wykonaniu przysięgi."),
    ("Kobyłecki", "Kobyłecki", "Kraśnik", "Mieszczanin", 229, "Pozwany", "Nakaz zapłaty 8 złp Pawłowi Stankowskiemu.", "Kobyłkowski [?]"),
    ("Bzurek", "Piotr", "Kraśnik (za Bramą Lubelską)", "Mieszczanin / Kołodziej", 229, "Sprzedający", "Sprzedaż chałupy nad gościńcem lubelskim naprzeciw szpitala św. Ducha Żydowi Markowi Chai za 150 złp.", "Kołodziej"),
    ("Bzurkowa", "Anna", "Kraśnik (za Bramą Lubelską)", "Mieszczanka", 229, "Sprzedająca", "Współsprzedająca chałupę z mężem Piotrem Bzurkiem."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 229, "Kupujący", "Nabył chałupę od Piotra i Anny Bzurków za 150 złp (z czynszem 15 złp do kościoła św. Ducha)."),
    ("Kowal", "Mikołaj", "Kraśnik (za Bramą Lubelską)", "Sąsiad", 229, "Sąsiad", "Sąsiad sprzedawanej chałupy Bzurków za Bramą Lubelską."),

    # #230
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa po Michale Dubielu", 230, "Aktorka / Powódka", "Skarga przeciwko Pokorze o zaoranie roli i 30 złp."),
    ("Dubiel", "Michał", "Kraśnik", "Zmarły rajca/mieszczanin", 230, "Zmarły mąż", "Wdowa po nim Anna Dubielowa procesuje się z Pokorą."),
    ("Pokora", "S.", "Kraśnik", "Mieszczanin", 230, "Pozwany", "Nakaz zapłaty 30 złp Annie Dubielowej."),
    ("Sokołowski", "Grzegorz", "Kraśnik", "Mieszczanin", 230, "Aktor / Powód", "Dylacja na inkwizycję przeciwko P. Stankowskiemu o pobicie żony."),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin", 230, "Pozwany", "Spór z Grzegorzem Sokołowskim o pobicie żony."),
    ("Bączykowa", "Katarzyna", "Kraśnik", "Wdowa", 230, "Aktorka / Powódka", "Spór z Benedyktem Kowalem o 40 złp długu.", "Bączkiewiczowa [?]"),
    ("Kowal", "Benedykt", "Kraśnik", "Mieszczanin / Kowal", 230, "Pozwany", "Przyznał dług 40 złp K. Bączykowej (zastaw połowy niwki)."),

    # #231
    ("Paluchówna", "Agnieszka", "Wyżnica", "Pracowita", 231, "Cedująca", "Cesja długu 40 złp na Benedykcie Kowalu dla szwagra Sz. Tokarskiego.", "Paluszkówna [?]"),
    ("Kępka", "Maciej", "Wyżnica", "Pracowity / Asystent", 231, "Asystent", "Asystował Agnieszce Paluchównie przy cesji długu."),
    ("Tokarski", "Szymon", "Kraśnik", "Zięć / Szwagier", 231, "Cesjonariusz", "Otrzymał cesję 40 złp na Benedykcie Kowalu i niwę na Piaskach."),
    ("Tokarska", "Agnieszka", "Kraśnik", "Żona Sz. Tokarskiego", 231, "Cesjonariuszka", "Współnabywczyni cesji 40 złp z mężem Szymonem."),
    ("Kowal", "Benedykt", "Kraśnik (Przedmieście)", "Dłużnik", 231, "Dłużnik", "Dług 40 złp na połowie niwy na Piaskach."),
    ("Sadzioszek", "Jan", "Kraśnik", "Mieszczanin", 231, "Aktor / Powód", "Spór z Andrzejem Pankiem o spasiony grunt."),
    ("Panek", "Andrzej", "Kraśnik", "Mieszczanin", 231, "Pozwany", "Nakaz wynagrodzenia spasionego gruntu Janowi Sadzioszkowi."),
    ("Malicki", "Andrzej", "Kraśnik", "Szlachetny", 231, "Manifestujący", "Manifestacja przeciwko ławnikom w sprawie z Żydem o 27 złp."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 231, "Ławnik", "Wzmiankowany w manifestacji Andrzeja Malickiego."),

    # #232
    ("Malicki", "Andrzej", "Kraśnik", "Szlachetny", 232, "Pozwany / Protestowany", "Protestacja Żydów o tumult w bóżnicy podczas odbierania przysięgi."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 232, "Deputowany do bóżnicy", "Delegowany z S. Grymuszką do szkoły żydowskiej po przysięgę."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 232, "Deputowany do bóżnicy", "Delegowany z S. Polusiewiczem do szkoły żydowskiej po przysięgę."),

    # #233-#234
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 233, "Protestujący", "Kontraprotestacja w asyście Szkolnika przeciw A. Malickiemu o tumult w bóżnicy."),
    ("Malicki", "Andrzej", "Kraśnik", "Szlachetny", 233, "Pozwany / Protestowany", "Oskarżony przez Żyda Moszka o niedopuszczenie do przysięgi i tumult."),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 234, "Protestujący (dublet)", "Klatka #234 stanowi dublet mikrofilmu skanu #233."),

    # #235
    ("Malicki", "Andrzej", "Kraśnik", "Szlachetny", 235, "Kwitowany", "Otrzymał kwitację starszych synagogi kraśnickiej ze sporu o 27 złp."),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 235, "Kwitujący", "Kwitował A. Malickiego w asyście starszych szkolnych zboru."),
    ("Grymuszka", "Jan", "Kraśnik", "Ławnik przysięgły", 235, "Relator", "Relacja w sprawie 50 złp złożonych w depozycie przez T. Świechowicza dla konwentu."),
    ("Świechowicz", "Tomasz", "Kraśnik", "Mieszczanin", 235, "Płacący / Depozytariusz", "Złożył 50 złp w depozyt urzędowy dla konwentu."),

    # #236
    ("Pomoracki", "Augustyn", "Kraśnik", "Ksiądz / Dyrektor Bractwa Różańcowego", 236, "Aktor / Powód", "Dylacja na poszukiwanie w księgach sumy 50 złp."),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin / Brat starszy", 236, "Aktor / Powód", "Spór z bratem Wojciechem o dział majątkowy, klacz, pług i zboże."),
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin / Brat młodszy", 236, "Pozwany", "Nakaz oddania lub zapłaty klaczy starszemu bratu Jakubowi."),

    # #237
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 237, "Aktor / Powód", "Zakończenie dekretu działowego z bratem Wojciechem."),
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin", 237, "Pozwany", "Zakończenie dekretu działowego z bratem Jakubem."),
    ("Kachorowski", "Stanisław", "Kraśnik", "Uczciwy / Świadek", 237, "Świadek", "Zeznanie z instancji P. Stankowskiego o długu 8 złp Błażeja Kowala.", "Kaczorowski [?]"),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin / Szlachetny", 237, "Instancja / Pozwany", "Świadek S. Kachorowski zeznawał z jego instancji; pozwany przez Z. Dzierzbową."),
    ("Dzierzbowa", "Zofia", "Kraśnik", "Wdowa", 237, "Aktorka / Powódka", "Skarga przeciwko P. Stankowskiemu o 3-letnią dzierżawę ogródka (50 złp).", "Dzierżkowa [?]"),

    # #238
    ("Dzierzbowa", "Zofia", "Kraśnik", "Wdowa", 238, "Aktorka / Powódka", "Wygrana sprawa z P. Stankowskim o zwrot ogródka."),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin", 238, "Pozwany", "Nakaz zwrotu ogródka Zofii Dzierzbowej."),
    ("Kogay", "Wojciech", "Kraśnik", "Mieszczanin", 238, "Protestujący", "Protestacja przeciwko Janowi Frankowiczowi o zadanie złodziejstwa."),
    ("Frankowicz", "Jan", "Kraśnik", "Mieszczanin", 238, "Pozwany", "Oskarżony przez W. Kogaya o słowne znieważenie.", "Franek [?]"),
    ("Frankowiczowa", "Frankowiczowa", "Kraśnik", "Wdowa", 238, "Pozwana", "Pozwana przez Jana o zniewagę oraz 25 złp za kożuch i 12 złp za suknię."),

    # #239
    ("Olechowa", "Olechowa", "Kraśnik", "Wdowa / Pozwana", 239, "Pozwana", "Replika sądowa w sprawie pustki po Grzebieniewskim."),
    ("Grzebieniewski", "Grzebieniewski", "Kraśnik", "Poprzedni właściciel", 239, "Wzmiankowany", "Pustka po Grzebieniewskim będąca przedmiotem sporu."),
    ("Kawrocki", "Paweł", "Kraśnik", "Wzmiankowany", 239, "Wzmiankowany", "Otrzymywał opłaty od suplikanta."),

    # #241
    ("Chudzikowa", "Katarzyna", "Kraśnik", "Mieszczanka", 241, "Poszkodowana", "Obdukcja ciężkich ran zadanych kijem przez szwagra Wojciecha Chudzika."),
    ("Chudzik", "Wojciech", "Kraśnik", "Mieszczanin / Szwagier", 241, "Pozwany / Sprawca", "Skazany na grzywny i nakłady prawne za pobicie bratowej."),
    ("Chudzik", "Jan", "Kraśnik", "Mieszczanin / Brat", 241, "Aktor / Powód", "Skarga przeciwko bratu Wojciechowi o pobicie żony."),
    ("Chudzikowa", "Zofia", "Kraśnik", "Mieszczanka / Bratowa", 241, "Aktorka / Poszkodowana", "Wystąpiła z mężem Janem przeciwko Wojciechowi Chudzikowi."),

    # #242
    ("Borzkowska", "Maryna", "Kraśnik", "Wdowa", 242, "Instancja", "Instancja w sprawie zeznań J. Kuśnierza o koligacjach rodzinnych z Izbicy.", "Borkowska [?]"),
    ("Kuśnierz", "Jan", "Kraśnik", "Stary mieszczanin / Świadek", 242, "Świadek 1", "Zeznanie o Janie Furmanie, Róży Rybakowej i Stanisławie Kowalu.", "Krawiec [?]"),
    ("Furman", "Jan", "Izbica", "Zmarły mieszkaniec Izbicy", 242, "Wzmiankowany", "Mąż Róży Rybakowej, zmarły w drodze do Kraśnika."),
    ("Furmanowa", "Róża", "Izbica / Kraśnik", "Żona J. Furmana (primo voto Rybakowa)", 242, "Wzmiankowana", "Sprzedała dom w Izbicy, matka Stanisława Kowala i Maryny Cieszkowiczowej.", "Rybakowa"),
    ("Kowal", "Stanisław", "Kraśnik", "Zmarły mieszczanin", 242, "Wzmiankowany", "Syn Róży i brat przyrodni Maryny Cieszkowiczowej."),
    ("Cieszkowiczowa", "Maryna", "Kraśnik", "Córka Róży", 242, "Wzmiankowana", "Córka Róży Rybakowej/Furmanowej."),

    # #243
    ("Kowal", "Stanisław", "Kraśnik", "Zmarły mieszczanin", 243, "Wzmiankowany", "Otrzymał 50 złp ze sprzedaży domu w Izbicy."),
    ("Furman", "Jan", "Izbica", "Zmarły", 243, "Wzmiankowany", "Po jego śmierci córka Maryna upominała się o 50 złp."),
    ("Furmanowa", "Róża", "Izbica / Kraśnik", "Zmarła", 243, "Wzmiankowana", "Sprzedała dom w Izbicy z synem Stanisławem."),
    ("Cieszkowiczowa", "Maryna", "Kraśnik", "Spadkobierczyni", 243, "Wzmiankowana", "Odebrała swoją część z 50 złp."),
    ("Kowalowa", "Dorota", "Kraśnik", "Wdowa po Stanisławie Kowalu", 243, "Świadek 2", "Zeznanie pod przysięgą o rozliczeniach rodzinnych."),

    # #244
    ("Kowalowa", "Dorota", "Kraśnik", "Wdowa po Stanisławie Kowalu", 244, "Świadek 2", "Potwierdziła wypłatę 50 złp dla Maryny oraz brak sukcesji z 60 złp."),
    ("Cieszkowiczowa", "Maryna", "Kraśnik", "Żona Stanisława Cieszkowica", 244, "Wzmiankowana", "Wyszła za mąż za Stanisława Cieszkowica."),
    ("Furman", "Jan", "Izbica", "Zmarły", 244, "Wzmiankowany", "Zmarł w drodze; majątek 60 złp poszedł na pogrzeb."),

    # #245
    ("Chomikowa", "Zofia", "Kraśnik", "Mieszczanka", 245, "Instancja", "Instancja w sprawie pożyczki 50 złp dla Tomasza Cieszkowica.", "Chmielowa [?]"),
    ("Kogay", "Wojciech", "Kraśnik (Przedmieście)", "Świadek", 245, "Świadek", "Zeznał o pożyczce 50 złp T. Cieszkowica u Z. Chomikowej."),
    ("Cieszkowic", "Tomasz", "Kraśnik", "Dłużnik", 245, "Wzmiankowany", "Pożyczył 50 złp od Zofii Chomikowej.", "Cieślik [?]"),
    ("Grudzień", "Jan", "Kraśnik", "Służący / Protestujący", 245, "Protestujący / Instancja", "Protestacja przeciwko J. Paluchowej oraz zeznania oczyszczające go z kradzieży konia."),
    ("Paluch", "Jadwiga", "Kraśnik", "Wdowa", 245, "Pozwana", "Oskarżona przez J. Grudzienia o wywleczenie rzeczy z komory z Żydem Moszkiem."),
    ("Cieszkowic", "Stanisław", "Kraśnik", "Mieszczanin", 245, "Oskarżyciel", "Oskarżył Jana Grudzienia o kradzież konia."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 245, "Urzędnik sądu", "Obecny przy zeznaniu dla Jana Grudzienia."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 245, "Urzędnik sądu", "Obecny przy zeznaniu dla Jana Grudzienia."),

    # #246
    ("Grudzień", "Jan", "Kraśnik", "Służący", 246, "Oczyszczony z zarzutu", "Czterech świadków oczyściło go z kradzieży konia i skrzynki."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 246, "Świadek 2", "Potwierdził zeznanie w sprawie Jana Grudzienia."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 246, "Świadek 3", "Potwierdził zeznanie w sprawie Jana Grudzienia."),
    ("Kurkowski", "Walenty", "Kraśnik", "Świadek", 246, "Świadek 4", "Potwierdził zeznanie w sprawie Jana Grudzienia."),
    ("Wronka", "Józef", "Kraśnik", "Świadek", 246, "Świadek 5", "Zeznał o niewinności Jana Grudzienia podczas stróży."),
    ("Cieszkowiczowa", "Zofia", "Kraśnik", "Wdowa", 246, "Pozwana (Contumax)", "Contumax z instancji Jana Grudzienia."),
    ("Dąbicki", "Walenty", "Wyżnica", "Uczciwy / Poszkodowany", 246, "Aktor / Powód", "Rozpoznał na jarmarku w Kraśniku swoje skradzione konie u Reginy Maśkowskiej.", "Dubicki [?]"),
    ("Maśkowska", "Regina", "Turobin", "Mieszczka turobińska", 246, "Pozwana", "Posiadaczka rozpoznanych koni z Turobina."),

    # #247
    ("Dąbicki", "Walenty", "Wyżnica", "Uczciwy", 247, "Aktor / Powód", "Sprawa o dwa konie (białego i karego z gwiazdką) odesłana do Turobina."),
    ("Maśkowska", "Regina", "Turobin", "Mieszczka turobińska", 247, "Pozwana", "Odesłana do sądu w Turobinie w sprawie pochodzenia koni."),
    ("Ptaszek", "Jan", "Kraśnik", "Mieszczanin / Garncarz", 247, "Protestujący", "Protestacja przeciwko G. Guckiemu o pobicie matki w domu.", "Garncarz"),
    ("Gucki", "Grzegorz", "Kraśnik", "Mieszczanin", 247, "Pozwany / Sprawca", "Oskarżony przez Jana Ptaszka o pobicie matki."),

    # #248
    ("Pielaszkiewicz", "Maciej", "Kraśnik", "Mieszczanin", 248, "Instancja / Poszkodowany", "Zeznania 3 świadków o napaści B. Kowala na jarmarku w św. Stanisława."),
    ("Kowal", "Benedykt", "Kraśnik", "Mieszczanin / Kowal", 248, "Sprawca", "Szarpali się i gonił M. Pielaszkiewica z laską na jarmarku."),
    ("Gąsiorowski", "Jerzy", "Kraśnik", "Mieszczanin / Świadek", 248, "Świadek 1", "Widział napaść Benedykta Kowala na Pielaszkiewica między kramami.", "Gąsior [?]"),
    ("Jabłoński", "Błażej", "Kraśnik", "Świadek", 248, "Świadek 2", "Potwierdził zelżenie i pobicie Pielaszkiewica przez B. Kowala."),
    ("Dąbrowski", "Szymon", "Osiek", "Kramarz z Osieka / Świadek", 248, "Świadek 3", "Widział przed swoją budą szarpanie Pielaszkiewica przez B. Kowala."),

    # #249
    ("Pielaszkiewicz", "Maciej", "Kraśnik", "Mieszczanin", 249, "Protestujący / Pozwany", "Protestacja przeciw B. Kowalowi o najście z kordem oraz kontraprotestacja."),
    ("Kowal", "Benedykt", "Kraśnik", "Mieszczanin / Kowal", 249, "Pozwany / Protestujący", "Wzajemne protestacje i dylacja z Maciejem Pielaszkiewiczem."),
    ("Ptaszek", "Jan", "Kraśnik", "Mieszczanin", 249, "Aktor / Powód", "Wygrana sprawa z Strączkową/Dzierzbową o koło od wozu."),
    ("Gucki", "Grzegorz", "Kraśnik", "Mieszczanin / Relator", 249, "Relator", "Relacja w sprawie Jana Ptaszka o koło od wozu."),
    ("Dzierzbowa", "Zofia", "Kraśnik", "Pozwana", 249, "Pozwana", "Nakaz zwrotu koła od wozu Janowi Ptaszkowi.", "Strączkowa [?]"),

    # #250
    ("Pielaszkiewicz", "Maciej", "Kraśnik", "Mieszczanin", 250, "Aktor / Powód", "Dylacja w sprawie z Benedyktem Kowalem."),
    ("Stryjowski", "Maciej", "Kraśnik", "Mieszczanin", 250, "Protestujący", "Protestacja przeciwko Pawłowi Stankowskiemu o zadanie kradzieży sukni.", "Strzyżowski [?]"),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin", 250, "Pozwany", "Protestowany przez Macieja Stryjowskiego i Grzegorza Sokołowskiego o zadanie złodziejstwa."),
    ("Sokołowski", "Grzegorz", "Kraśnik", "Mieszczanin", 250, "Protestujący", "Protestacja przeciwko Pawłowi Stankowskiemu o zadanie złodziejstwa."),
    ("Dzierzba", "Wojciech", "Kraśnik", "Mieszczanin", 250, "Pozwany (Contumax)", "Skazany na kontumację w sesji przed Zesłaniem Ducha Św. 1679 r.")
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

with open("gen_data_j21_part10.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part10.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
