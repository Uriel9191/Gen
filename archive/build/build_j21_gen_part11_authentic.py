# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part10.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part11.json", "r", encoding="utf-8") as f:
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
    # #251
    ("Grudzień", "Jan", "Kraśnik", "Służący / Suplikant", 251, "Autor repliki", "Odpowiedź procesowa w sprawie rzekomego pobicia i obdukcji."),
    ("Balcerowski", "Sobestian", "Kraśnik", "Mieszczanin", 251, "Wzmiankowany", "Wzmiankowany w replice Jana Grudzienia (obdukcja na syna)."),

    # #252
    ("Studzicki", "Sobestian", "Kraśnik", "Mieszczanin", 252, "Protestujący / Pozwany", "Wzajemne protestacje z Andrzejem Maciejewskim alias Cymbalistą."),
    ("Maciejewski", "Andrzej", "Kraśnik", "Cymbalista / Mieszczanin", 252, "Protestujący / Poszkodowany", "Kontraprotestacja o najście w gospodzie, pobicie i wybicie 2 zębów.", "Cymbalista, Cimbalista"),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 252, "Deputowany do obdukcji", "Dokonał obdukcji ran Andrzeja Maciejewskiego Cymbalisty."),
    ("Balcerowski", "Sobestian", "Kraśnik", "Ławnik przysięgły", 252, "Deputowany do obdukcji", "Dokonał obdukcji ran Andrzeja Maciejewskiego Cymbalisty."),

    # #253
    ("Grudzień", "Jan", "Kraśnik", "Mieszczanin", 253, "Aktor / Powód", "Sprawa z żoną Zofią przeciwko wdowie Marynie Cieszkowiczowej."),
    ("Grudzieniowa", "Zofia", "Kraśnik", "Mieszczanka", 253, "Aktorka / Powódka", "Współpowódka z mężem Janem Grudzieniem."),
    ("Cieszkowiczowa", "Maryna", "Kraśnik", "Wdowa", 253, "Pozwana", "Pozwana przez Jana i Zofię Grudzieniów."),
    ("Kołodziej", "Walenty", "Kraśnik (za Bramą Lubelską)", "Mieszczanin / Kołodziej", 253, "Sprzedający", "Sprzedaż słodowni nad rzeką ku szpitalowi św. Ducha Żydowi Markowi za 150 złp.", "Kołodziejski [?]"),
    ("Kołodziejowa", "Anna", "Kraśnik (za Bramą Lubelską)", "Mieszczanka", 253, "Sprzedająca", "Żona Walentego Kołodzieja (z domu Duzikówna?) współsprzedająca słodownię.", "Duzikówna [?]"),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 253, "Kupujący", "Nabył słodownię za Bramą Lubelską od Walentego Kołodzieja za 150 złp."),
    ("Łysy", "Wojciech", "Kraśnik (za Bramą Lubelską)", "Sąsiad", 253, "Sąsiad", "Sąsiad sprzedanej słodowni W. Kołodzieja."),
    ("Kowalczyk", "Maciej", "Kraśnik (za Bramą Lubelską)", "Sąsiad", 253, "Sąsiad", "Sąsiad sprzedanej słodowni W. Kołodzieja."),

    # #254
    ("Stolarz", "Wojciech", "Budzyń", "Uczciwy / Świadek", 254, "Świadek 1", "Zeznał z instancji A. Gąsiorka o długu 15 złp Jakuba Wardęgi."),
    ("Gąsiorek", "Andrzej", "Budzyń", "Mieszkaniec Budzynia", 254, "Aktor / Powód", "Spór z Jakubem Wardęgą o 15 złp długu.", "Gąsiorkiewicz [?]"),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 254, "Pozwany", "Pozwany przez Andrzeja Gąsiorka o 15 złp (przyznał 6 złp)."),
    ("Chmielowa", "Dorota", "Budzyń", "Mieszkanka Budzynia / Świadek", 254, "Świadek 2", "Zeznała w sprawie długu 15 złp A. Gąsiorka u J. Wardęgi.", "Chaiowa [?]"),
    ("Maśka", "Wawrzyniec", "Kraśnik", "Poddany / Poszkodowany", 254, "Poszkodowany", "Obdukcja ran tłuczonych na lewym boku i ręce.", "Maśko [?]"),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 254, "Deputowany do obdukcji", "Dokonał obdukcji ran Wawrzyńca Maśki."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 254, "Deputowany do obdukcji", "Dokonał obdukcji ran Wawrzyńca Maśki."),

    # #255-#256
    ("Pielaszkiewicz", "Maciej", "Kraśnik", "Mieszczanin", 255, "Aktor / Powód", "Dylacja do środy w sprawie z Benedyktem Kowalem."),
    ("Kowal", "Benedykt", "Kraśnik", "Mieszczanin / Kowal", 255, "Pozwany", "Dylacja do środy w sprawie z M. Pielaszkiewiczem."),
    ("Kofranowic", "Wojciech", "Kraśnik", "Szlachetny / Sprzedający", 255, "Sprzedający", "Sprzedaż domu Żydowi Heliaszowi Korzennikowi za 250 złp.", "Kafrankowic [?]"),
    ("Kofranowicowa", "Jadwiga", "Kraśnik", "Szlachetna / Sprzedająca", 255, "Sprzedająca", "Współsprzedająca dom z mężem Wojciechem."),
    ("Korzennik", "Heliasz", "Kraśnik", "Żyd kraśnicki", 255, "Kupujący", "Nabył dom W. Kofranowica za 250 złp (z czynszem 50 złp Bractwu Różańcowemu)."),
    ("Janaszkowic", "Wojciech", "Kraśnik", "Wójt i sędzia kraśnicki", 255, "Urzędnik sądu", "Przed nim dokonano rezygnacji domu W. Kofranowica."),
    ("Stawicki", "Marcin", "Kraśnik", "Sąsiad", 255, "Sąsiad", "Sąsiad sprzedanego domu W. Kofranowica."),
    ("Kofranowic", "Wojciech", "Kraśnik", "Szlachetny", 256, "Sprzedający", "Zwolnienie z czynszu wyderkafowego 50 złp Bractwu Różańcowemu."),
    ("Korzennik", "Heliasz", "Kraśnik", "Żyd kraśnicki", 256, "Kupujący", "Przejęcie ciężaru 3,5 złp wyderkafu rocznego od 50 złp dla Bractwa Różańcowego."),

    # #257
    ("Kowal", "Benedykt", "Kraśnik", "Mieszczanin / Kowal", 257, "Instancja / Poszkodowany", "Czterech świadków zeznawało o pobiciu go laską przez M. Pielaszkiewicza."),
    ("Berek", "Berek", "Kraśnik", "Żyd kraśnicki / Świadek", 257, "Świadek 1", "Zeznał o kłótni i uderzeniu laską B. Kowala przez M. Pielaszkiewicza."),
    ("Pielaszkiewicz", "Maciej", "Kraśnik", "Mieszczanin", 257, "Sprawca", "Wskazany przez świadków jako bijący laską B. Kowala na jarmarku."),
    ("Bobowski", "Jakub", "Kraśnik", "Sługa radziecki / Świadek", 257, "Świadek 2", "Zeznał o dwukrotnym uderzeniu laską B. Kowala."),
    ("Niedźwionek", "Jan", "Kraśnik", "Świadek", 257, "Świadek 3", "Potwierdził uderzenie laską B. Kowala."),
    ("Dukowa", "Maryna", "Kraśnik", "Żona Wawrzyńca Duka / Świadek", 257, "Świadek 4", "Zeznała o kłótni Pielaszkiewicza z Kowalem o skradzione buty.", "Regina [?]"),

    # #258
    ("Sokołowski", "Grzegorz", "Kraśnik", "Mieszczanin", 258, "Aktor / Powód", "Spór z P. Stankowskim o zadanie złodziejstwa odesłany do zgody sąsiedzkiej."),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin", 258, "Pozwany", "Spory z G. Sokołowskim oraz Zofią Dzierzbową."),
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin", 258, "Pozwany (Contumax)", "Contumax z instancji Bractwa Różańcowego o 30 złp."),
    ("Grudzień", "Jan", "Kraśnik", "Mieszczanin", 258, "Aktor / Powód", "Sprawa z wdową M. Cieszkowiczową (dylacja na inkwizycję)."),
    ("Cieszkowiczowa", "Maryna", "Kraśnik", "Wdowa", 258, "Pozwana", "Sprawa z Janem Grudzieniem."),
    ("Dzierzbowa", "Zofia", "Kraśnik", "Wdowa", 258, "Aktorka / Powódka", "Proces przeciwko P. Stankowskiemu o 3-letnie trzymanie łąki."),

    # #259
    ("Dzierzbowa", "Zofia", "Kraśnik", "Wdowa", 259, "Aktorka / Powódka", "Nakaz spłaty 40 złp P. Stankowskiemu za wykup łąki."),
    ("Stankowski", "Paweł", "Kraśnik", "Mieszczanin", 259, "Pozwany", "Trzymał łąkę Z. Dzierzbowej w zastawie za 40 złp."),
    ("Gawlikowa", "Zofia", "Kraśnik", "Wdowa po Gawliku", 259, "Manifestująca", "Manifestacja w asyście ławnika S. Grymuszki."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 259, "Asystent", "Asystował Zofii Gawlikowej przy manifestacji."),

    # #260
    ("Soptowa", "Magdalena", "Kraśnik", "Wdowa / Siostra M. Krawca", 260, "Zeznająca / Kwitująca", "Kwitacja 20 złp od Żyda Moszka na duszę śp. brata Macieja Krawca.", "Sobkowa [?]"),
    ("Krawiec", "Maciej", "Kraśnik", "Zmarły mieszczanin", 260, "Zmarły", "Po jego śmierci siostra Magdalena i córki rozliczyły 20 złp."),
    ("Krawcówna", "Anna", "Kraśnik", "Córka Macieja Krawca", 260, "Spadkobierczyni", "Córka z pierwszego małżeństwa uczestnicząca w rozliczeniu 20 złp."),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 260, "Dłużnik / Kwitowany", "Wypłacił 20 złp spadkobiercom Macieja Krawca."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 260, "Asystent", "Asystował Magdalenie Soptowej i Annie Krawcównie."),

    # #261
    ("Sandomierski", "Jan", "Kraśnik", "Mieszczanin", 261, "Aktor / Powód", "Sprawa przeciwko W. Łatce o partactwo płótna i czapek.", "Sandomirski [?]"),
    ("Łatka", "Wojciech", "Kraśnik", "Mieszczanin / Rzemieślnik", 261, "Pozwany", "Pozwany przez Jana Sandomierskiego o partactwo."),
    ("Gąsiorek", "Andrzej", "Budzyń", "Mieszkaniec Budzynia", 261, "Aktor / Powód", "Spór z Jakubem Wardęgą o 15 złp długu."),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 261, "Pozwany", "Przyznał 6 złp długu A. Gąsiorkowi."),

    # #262
    ("Ogonek", "Piotr", "Kraśnik (za Bramą Lubelską)", "Mieszczanin / Kołodziej", 262, "Sprzedający", "Sprzedaż słodowni ze stodołą Żydowi Markowi Chai za 150 złp.", "Kołodziej"),
    ("Ogonkowa", "Anna", "Kraśnik (za Bramą Lubelską)", "Mieszczanka", 262, "Sprzedająca", "Współsprzedająca słodownię z mężem Piotrem Ogonkiem."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 262, "Kupujący", "Nabył słodownię z obowiązkiem płacenia 3 złp 15 gr wyderkafu Bractwu Różańcowemu."),
    ("Janaszkowic", "Wojciech", "Kraśnik", "Wójt i sędzia kraśnicki", 262, "Urzędnik sądu", "Przed nim dokonano rezygnacji słodowni P. Ogonka."),
    ("Kowalczyk", "Maciej", "Kraśnik (za Bramą Lubelską)", "Sąsiad", 262, "Sąsiad", "Sąsiad słodowni P. Ogonka."),

    # #263
    ("Baranowa", "Baranowa", "Kraśnik", "Żydówka kraśnicka", 263, "Poszkodowana", "Obdukcja ran na skroni, głowie, ręce i nodze oraz poszarpanej sukni."),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 263, "Deputowany do obdukcji", "Dokonał obdukcji Żydówki Baranowej."),
    ("Babiński", "Sobestian", "Kraśnik", "Ławnik przysięgły", 263, "Deputowany do obdukcji", "Dokonał obdukcji Żydówki Baranowej."),
    ("Siemianowski", "J. C.", "Kraśnik", "Szlachetny", 263, "Aktor / Poszkodowany", "Skarga przeciwko czeladzi Mateusza Ćwikły o kradzież sukien w pożarze."),
    ("Ćwikła", "Mateusz", "Kraśnik", "Mieszczanin / Mistrz", 263, "Pozwany / Pracodawca czeladzi", "Jego czeladź posądzona o kradzież sukien u J. C. Siemianowskiego.", "Cwikła [?]"),

    # #264
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin", 264, "Aktor / Powód", "Sprawa przeciwko bratu Jakubowi o siekierę, konia i napaść z siekierą."),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 264, "Pozwany / Sprawca", "Trzy świadkinie potwierdziły jego najście z siekierą na dom brata."),
    ("Jacikowa", "Dorota", "Kraśnik", "Uczciwa / Świadek", 264, "Świadek 1", "Zeznała o napaści Jakuba Wardęgi z siekierą na brata."),
    ("Jędrzejowska", "Jadwiga", "Kraśnik", "Uczciwa / Świadek", 264, "Świadek 2", "Zeznała o napaści Jakuba Wardęgi z siekierą na dom brata."),
    ("Mazurkowa", "Zofia", "Kraśnik", "Uczciwa / Świadek", 264, "Świadek 3", "Zeznała o napaści Jakuba Wardęgi na młodszego brata i żonę."),

    # #265
    ("Mikołajowa", "Marcyanna", "Kraśnik", "Uczciwa / Świadek", 265, "Świadek", "Zeznała o pobiciu Andrzeja Cymbalisty przez Sobestiana Studzickiego w domu Chmielowej."),
    ("Maciejewski", "Andrzej", "Kraśnik", "Cymbalista", 265, "Instancja / Poszkodowany", "Pobity przez S. Studzickiego w domu Chmielowej (wybite 2 zęby)."),
    ("Studzicki", "Sobestian", "Kraśnik", "Mieszczanin", 265, "Sprawca", "Wskazany przez M. Mikołajową jako bijący Cymbalistę."),

    # #266
    ("Studzicki", "Sobestian", "Kraśnik", "Mieszczanin", 266, "Pozwany (Contumax)", "Contumax z instancji Andrzeja Cymbalisty."),
    ("Maciejewski", "Andrzej", "Kraśnik", "Cymbalista", 266, "Aktor / Powód", "Uzyskał kontumację przeciwko S. Studzickiemu."),
    ("Pąskiewicz", "Tomasz", "Kraśnik", "Mieszczanin", 266, "Wykonujący przysięgę", "Wykonał przysięgę dekretem przeciwko Żydowi Perkowi Koplowi."),
    ("Kopel", "Perek", "Kraśnik", "Żyd kraśnicki", 266, "Pozwany / Strona", "Zakończenie sprawy z T. Pąskiewiczem."),

    # #267
    ("Przyłuba", "Jan", "Kraśnik", "Ksiądz", 267, "Aktor / Powód", "Sprawa przeciw Krystynie Trybałowej o czynsz z roli."),
    ("Trybałowa", "Krystyna", "Kraśnik", "Uczciwa", 267, "Pozwana", "Spór z ks. Janem Przyłubą o zaległy czynsz.", "Trybulka [?]"),
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin", 267, "Aktor / Powód", "Sprawa z Wawrzyńcem Sławickim o snopy na polu."),
    ("Sławicki", "Wawrzyniec", "Stary Kraśnik", "Mieszkaniec Starego Kraśnika", 267, "Pozwany", "Wykonał przysięgę w sprawie o snopy.", "Kielich [?]"),
    ("Dubiel", "Walenty", "Kraśnik", "Mieszczanin", 267, "Pozwany", "Proces Bractwa Różańcowego o 100 złp wyderkafu na placu w rynku."),
    ("Dubiel", "Michał", "Kraśnik", "Zmarły mieszczanin", 267, "Poprzedni dłużnik", "Asekurował 100 złp wyderkafu Bractwu Różańcowemu."),

    # #268-#269
    ("Dubiel", "Walenty", "Kraśnik", "Mieszczanin", 268, "Pozwany", "Przyznał dług 100 złp wyderkafu na placu w rynku."),
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa po Michale Dubielu", 268, "Wzmiankowana", "Wdowa po Michale Dubielu w sprawie wyderkafu."),
    ("Dubiel", "Walenty", "Kraśnik", "Mieszczanin", 269, "Pozwany / Aktor", "Nakaz płacenia 3 złp rocznie Bractwu Różańcowemu oraz spór z Anną Dubielową o zapisy."),
    ("Dubielowa", "Anna", "Kraśnik", "Wdowa", 269, "Pozwana", "Nakaz wydania dokumentów po śp. Michale Dubielu Walentemu Dubielowi."),

    # #270
    ("Izydor", "Izydor", "Kraśnik", "Żyd kraśnicki", 270, "Aktor / Powód", "Spór z Janem Papajem o kradzież korca przez podkopanie żłobu."),
    ("Papaj", "Jan", "Kraśnik", "Mieszczanin", 270, "Pozwany", "Nakaz przysięgi oczyszczającej w sprawie kradzieży korca."),
    ("Wardęga", "Wojciech", "Kraśnik", "Mieszczanin", 270, "Aktor / Powód", "Wygrany proces przeciw bratu Jakubowi o najście z siekierą."),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 270, "Pozwany / Skazany", "Skazany na więzienie w wieży, 10 grzywien sądowi i 30 grzywien bratu."),

    # #271
    ("Cielak", "Łukasz", "Kraśnik", "Mieszczanin", 271, "Aktor / Powód", "Skarga przeciwko Józefowi Babakowi o pobicie dziecka.", "Cieląg [?]"),
    ("Babak", "Józef", "Kraśnik", "Mieszczanin", 271, "Pozwany", "Pozwany przez Łukasza Cielaka o pobicie dziecka."),
    ("Karaski", "Wojciech", "Kraśnik", "Uczciwy / Protestujący", 271, "Protestujący", "Protestacja przeciw Żydowi Szmulowi o bezpodstawne oskarżenie o podpalenie."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 271, "Pozwany / Protestowany", "Zarzucił W. Karaskiemu podłożenie ognia podczas pożaru miasta."),

    # #272
    ("Szulowa", "Dorota", "Kraśnik", "Uczciwa / Świadek", 272, "Świadek 1", "Zeznała o pobiciu dziecka Łukasza Cielaka przez Józefa Babaka."),
    ("Tokarz", "Piotr", "Kraśnik", "Uczciwy / Świadek", 272, "Świadek 3", "Zeznał o pobiciu dziecka Cielaka na ulicy przez J. Babaka."),
    ("Cielak", "Łukasz", "Kraśnik", "Mieszczanin", 272, "Instancja", "Trzech świadków potwierdziło pobicie jego dziecka."),
    ("Babak", "Józef", "Kraśnik", "Mieszczanin", 272, "Sprawca", "Wskazany przez 3 świadków jako bijący dziecko Cielaka."),

    # #273
    ("Cielak", "Łukasz", "Kraśnik", "Mieszczanin", 273, "Aktor / Powód", "Wygrany proces przeciwko Józefowi Babakowi."),
    ("Babak", "Józef", "Kraśnik", "Mieszczanin", 273, "Skazany", "Skazany na 3 niedziele więzienia i 3 grzywny sądowi pod zakładem 20 grzywien."),
    ("Kołodziej", "Piotr", "Kraśnik", "Mieszczanin", 273, "Aktor / Powód", "Sprawa przeciwko Zofii Pąskowej o zadanie złodziejstwa."),
    ("Pąskowa", "Zofia", "Kraśnik", "Mieszczanka", 273, "Pozwana", "Dylacja do tygodnia w sprawie z Piotrem Kołodziejem."),

    # #274
    ("Karaski", "Wojciech", "Kraśnik", "Uczciwy", 274, "Instancja", "Zeznania oczyszczające go z zarzutów Żyda Szmula i Ryfki."),
    ("Kwiatkowa", "Maryna", "Kraśnik", "Wdowa / Świadek", 274, "Świadek 1", "Zeznała o rozmowie z Żydówką Ryfką i Szmulem o koszulach z pożaru."),
    ("Ryfka", "Ryfka", "Kraśnik", "Żydówka (żona Szmula)", 274, "Wzmiankowana", "Rozmawiała ze świadkami po pożarze miasta."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 274, "Wzmiankowany", "Mieszkał po pożarze u ławnika T. Pąskowicza."),
    ("Pąskowicz", "Tomasz", "Kraśnik", "Ławnik przysięgły / Świadek", 274, "Świadek 2", "Zeznał o pobycie Szmula i Ryfki w jego domu po pożarze."),

    # #275
    ("Dąbrowska", "Marianna", "Kraśnik", "Żona Stanisława Dąbrowskiego / Świadek", 275, "Świadek 3", "Zeznała o rozmowie z Ryfką Żydówką po ogniu."),
    ("Dąbrowski", "Stanisław", "Kraśnik", "Mąż Marianny", 275, "Wzmiankowany", "Mąż świadkini Marianny Dąbrowskiej."),
    ("Karaski", "Wojciech", "Kraśnik", "Uczciwy", 275, "Instancja", "Świadkowie potwierdzili jego obecność na jarmarku w Opolu w dzień pożaru."),
    ("Kogay", "Wojciech", "Kraśnik", "Świadek", 275, "Świadek 5", "Potwierdził pod sumieniem pobyt z W. Karaskim na jarmarku w Opolu w dzień pożaru.")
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

with open("gen_data_j21_part11.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part11.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
