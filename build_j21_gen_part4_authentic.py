# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part4.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1672,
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
    # #76
    ("Sascewicz", "Jan", "Kraśnik (Przedmieście)", "Przedmieszczanin kraśnicki", 76, "Zgłaszający wizję / Protestujący", "Wizja szkody i protestacja o zajęcie koni.", "Sascewic [?]"),
    ("Baszkowski", "Kazimierz", "Kraśnik", "Mieszczanin kraśnicki", 76, "Pozwany w protestacji", "Zajął i przetrzymywał konie J. Sascewicza.", "Baszkowic [?]"),
    ("Kurowic", "Wojciech", "Kraśnik", "Ławnik przysięgły", 76, "Ławnik / Deputowany", "Deputowany na wizję szkody J. Sascewicza."),
    ("Czarowicz", "Paweł", "Kraśnik", "Ławnik przysięgły", 76, "Ławnik / Deputowany", "Deputowany na wizję szkody J. Sascewicza.", "Szarowicz [?]"),
    ("Nawrocki", "Stanisław", "Kraśnik", "Stary rajca", 76, "Aktor / Powód", "Dekret z 8 III 1672 r. o wyznaczenie kompromisarzów."),
    ("Bielaszkowic", "Maciej", "Kraśnik", "Ławnik przysięgły", 76, "Pozwany", "Dekret z 8 III 1672 r. vs S. Nawrocki."),

    # #77
    ("Nawrocki", "Stanisław", "Kraśnik", "Stary rajca", 77, "Aktor / Powód", "Dokończenie dekretu (13 gr na szkołę)."),
    ("Bielaszkowic", "Maciej", "Kraśnik", "Ławnik przysięgły", 77, "Pozwany", "Dokończenie dekretu vs S. Nawrocki."),
    ("Kordaczek", "Wojciech", "Kraśnik", "Aktor / Powód", 77, "Aktor / Powód", "Spór z P. Madyjem.", "Kordaszek [?]"),
    ("Madyj", "Piotr", "Kraśnik", "Pozwany", 77, "Pozwany", "Uwolniony od pretensji W. Kordaczka.", "Madey [?]"),
    ("Sopelka", "Marcin", "Kraśnik", "Strona / Obdukowany", 77, "Obdukowany", "Tytuł obdukcji z 1672 r."),
    ("Janaszkowicz", "Jan", "Kraśnik", "Wójt kraśnicki", 77, "Wójt (zlecający obdukcję)", "Wzmiankowany jako wójt Janowskowic.", "Janowskowic"),

    # #78
    ("Szedzibachowicz", "Jan", "Kraśnik", "Aktor / Powód", 78, "Aktor / Powód", "Spór z Kowalikiem o kurę.", "Szedzibachorem [?]"),
    ("Sopelka", "Marcin", "Kraśnik", "Obwiniony", 78, "Obwiniony", "Oskarżony o kradzież 3 par butów na jarmarku."),
    ("Karczczyk", "Sebastian", "Kraśnik", "Cechmistrz", 78, "Świadek", "Zeznał o kradzieży 3 par butów przez M. Sopelkę.", "Kaszczyk [?]"),
    ("Kołodziejczyk", "Łukasz", "Kraśnik", "Mieszczanin / Wozak", 78, "Poszkodowany", "Z jego wozu ukradziono buty (Łukasz Błażek).", "Błażek [Błażej?]"),
    ("Saczek", "Kasper", "Kraśnik (Przedmieście)", "Przedmieszczanin kraśnicki", 78, "Świadek", "Zeznał o kradzieży butów w Bychawie i u Żyda.", "Sacek [?]"),

    # #79
    ("Szedzibachowicz", "Jan", "Kraśnik", "Aktor / Powód", 79, "Aktor / Powód", "Wyrok w sprawie o kurę, paciorki i siano.", "Szedzibachorem [?]"),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 79, "Aktor / Powód", "Sprawa przeciw G. Wolakowi o 2 złp."),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 79, "Pozwany", "Zobowiązany do zapłaty 2 złp Żydowi Moszkowi."),
    ("Zając", "Wawrzyniec", "Kraśnik", "Wzmiankowany", 79, "Wzmiankowany", "Wzmiankowany przy sprawie Moszka i Wolaka."),

    # #80
    ("Więzikowic", "Szymon", "Kraśnik", "Aktor / Powód", 80, "Aktor / Powód", "Proces o szkodę w zbożu przez bydło sąsiadów."),
    ("Starybracik", "Marcin", "Kraśnik", "Sąsiad / Pozwany", 80, "Pozwany", "Pozwany o szkodę w zbożu Sz. Więzikowica.", "Starybrat [?]"),
    ("Stadnicki", "Marcin", "Kraśnik", "Sąsiad / Pozwany", 80, "Pozwany", "Pozwany o szkodę w zbożu Sz. Więzikowica."),

    # #81
    ("Sitarski", "Marcin", "Kraśnik", "Aktor / Powód", 81, "Aktor / Powód", "Dylacja w sporze z T. Paichowicem."),
    ("Paichowic", "Tomasz", "Kraśnik", "Pozwany / Składający przysięgę", 81, "Pozwany", "Spór z M. Sitarskim i złożenie przysięgi.", "Paychowicz [?]"),
    ("Okropowa", "Dorota", "Kraśnik", "Strona", 81, "Strona z opiekunem", "Dylacja w urzędzie.", "Okropowczanka [?]"),
    ("Tokarz", "Wojciech", "Kraśnik", "Mieszczanin", 81, "Strona", "Sprawa o czapeczki fioletową i zieloną."),
    ("Sado", "Krzysztof", "Kraśnik", "Mieszczanin / Pokrzywdzony", 81, "Aktor / Powód", "Proces przeciw A. Łazenkowskiej o spalenie domu.", "Szado / Sadowski [?]"),
    ("Łazenkowska", "Agnieszka", "Wiśniówka / Korona", "Skazana za podpalenie", 81, "Obwiniona / Skazana", "Skazana na ścięcie i spalenie na stosie za podpalenie.", "Łazękowska [?]"),
    ("Balaj", "Jan", "Kraśnik", "Wspólnik / Poszukiwany", 81, "Wzmiankowany jako podżegacz", "Wskazany przez A. Łazenkowską jako namawiający do podpalenia."),

    # #82
    ("Łazenkowska", "Agnieszka", "Wiśniówka / Korona", "Skazana za podpalenie", 82, "Skazana / Confessata", "Zatwierdzenie wyroku przez Sąd Komisarski i zeznanie przed ścięciem.", "Łazękowska [?]"),
    ("Sado", "Krzysztof", "Kraśnik", "Pokrzywdzony", 82, "Aktor / Powód", "Sprawa podpalenia jego domu."),
    ("Balaj", "Jan", "Kraśnik", "Poszukiwany listem gończym", 82, "Wskazany wspólnik", "Potwierdzony w ostatnim zeznaniu przed śmiercią A. Łazenkowskiej."),

    # #83
    ("Łazenkowska", "Agnieszka", "Wiśniówka / Korona", "Skazana za podpalenie", 83, "Stracona", "Relacja ławników o wykonaniu wyroku śmierci."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 83, "Aktor / Powód", "Sprawa o piwo z Pawłem tkaczem."),
    ("Czałowski", "Jan", "Kraśnik", "Mieszczanin", 83, "Protestujący / Powód", "Protestacja przeciw B. Grudniowi i J. Ziębie."),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin", 83, "Pozwany / Aktor", "Spór z J. Czałowskim oraz skarga o pobicie przeciw Szafankowicowi."),
    ("Zięba", "Jan", "Kraśnik", "Pozwany", 83, "Pozwany", "Pozwany przez J. Czałowskiego."),
    ("Szafankowic", "Wojciech", "Kraśnik", "Mieszczanin / Pozwany", 83, "Pozwany", "Pozwany przez B. Grudnia o pobicie.", "Szafankowicz [?]"),
    ("Strzelewski", "Jan", "Kraśnik", "Organista kraśnicki", 83, "Pozwany", "Pozwany przez B. Grudnia o pobicie.", "Strzelecki [?]"),

    # #84
    ("Strzelewski", "Jan", "Kraśnik", "Organista kraśnicki", 84, "Strona / Organista", "Bójka w jego domu i w domu Wójtowej.", "Strzelecki [?]"),
    ("Gorajski", "Aleksander", "Kraśnik", "Świadek", 84, "Świadek", "Zeznał o bójce u Strzelewskiego i Wójtowej.", "Goraiski [?]"),
    ("Balcerowic", "Bartosz", "Kraśnik", "Uczestnik bójki", 84, "Wzmiankowany", "Brał udział w bójce w domu Strzelewskiego.", "Balcerek [?]"),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 84, "Aktor / Powód", "Sprawy o 18 złp z T. Paichowicem i 30 złp z P. Kołodziejem.", "Chaia [?]"),
    ("Paichowic", "Tomasz", "Kraśnik", "Pozwany", 84, "Pozwany", "Nakaz zapłaty 3 złp Żydowi M. Chai."),
    ("Peruk", "Adam", "Kraśnik", "Pozwany", 84, "Pozwany", "Nakaz zapłaty 2 złp za tatarak.", "Peruck [?]"),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 84, "Aktor / Powód", "Spór z Pawłem tkaczem o beczkę piwa."),
    ("Kołodziej", "Piotr", "Kraśnik", "Pozwany", 84, "Pozwany", "Nakaz zapłaty 20 złp Żydowi M. Chai."),
    ("Czarowicz", "Paweł", "Kraśnik", "Ławnik przysięgły", 84, "Aktor / Powód", "Spór z G. Czobernikiem o 8 złp za piwo.", "Szarowicz [?]"),
    ("Czobernik", "Grzegorz", "Kraśnik", "Pozwany", 84, "Pozwany", "Nakaz zapłaty 7 złp P. Czarowiczowi.", "Czołownik [?]"),

    # #85
    ("Szafankowic", "Baltazar", "Kraśnik", "Mieszczanin", 85, "Strona", "Zeznania świadków na jego rzecz w sprawie bójki."),
    ("Strzelewski", "Jan", "Kraśnik", "Organista kraśnicki", 85, "Strona", "Zeznania świadków na jego rzecz w sprawie bójki."),
    ("Borzuchowski", "Marcin", "Kraśnik", "Świadek", 85, "Świadek", "Zeznał o bójce na ulicy.", "Boruchowski [?]"),
    ("Kociński", "Kazimierz", "Kraśnik", "Młodzieniec / Szlachetny", 85, "Świadek", "Syn Pawła Kocińskiego; zeznał o bójce po pogrzebie."),
    ("Kociński", "Paweł", "Kraśnik", "Mieszczanin", 85, "Ojciec świadka", "Wzmiankowany jako ojciec Kazimierza."),
    ("Szczurkowic", "Jan", "Kraśnik", "Uczestnik bójki", 85, "Wzmiankowany", "Brał udział w bójce po pogrzebie u Balcerowskiego."),
    ("Zieliński", "Matys", "Kraśnik", "Mieszczanin", 85, "Sąsiad", "Pod jego domem i domem Organisty doszło do bójki."),
    ("Żorówka", "Jakub", "Kraśnik", "Świadek", 85, "Świadek", "Syn Pawła Żorówki; zeznał o bójce.", "Zorowka [?]"),
    ("Żorówka", "Paweł", "Kraśnik", "Mieszczanin", 85, "Ojciec świadka", "Wzmiankowany jako ojciec Jakuba."),

    # #86
    ("Dubiński", "Mikołaj", "Kraśnik", "Rajca kraśnicki (Consul)", 86, "Relator", "Relacja na rzecz B. Szafankowica o bójce u Wójta.", "Dubitowski [?]"),
    ("Szafankowic", "Baltazar", "Kraśnik", "Mieszczanin", 86, "Strona", "Uczestnik nocnego zajścia w domu Wójta."),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin", 86, "Strona", "Kłótnia z B. Szafankowicem."),
    ("Strzelewski", "Jan", "Kraśnik", "Organista kraśnicki", 86, "Strona", "Zeznanie W. Zielenki na jego rzecz."),
    ("Zielenka", "Wojciech", "Kraśnik", "Świadek", 86, "Świadek", "Zeznał o powrocie do miasta z P. Balcerem.", "Zielonka [?]"),

    # #87
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin", 87, "Aktor / Powód", "Zeznania świadków na rzecz pobitego syna."),
    ("Łapicki", "Stanisław", "Kraśnik", "Świadek (lat ok. 18)", 87, "Świadek", "Zeznał o cięciu szablą przez P. Balcera.", "Łapiński [?]"),
    ("Wieliczka", "Katarzyna", "Kraśnik", "Służebnica pani wójtowej", 87, "Świadek", "Naoczny świadek wtargnięcia B. Szafankowica i Organisty."),
    ("Peruk", "Adam", "Kraśnik", "Aktor / Powód", 87, "Aktor / Powód", "Sprawa z J. Kozulichą o wybite okno."),
    ("Kozulicha", "Jadwiga", "Kraśnik", "Pozwana", 87, "Pozwana", "Nakazana do przeprosin i zwrotu kosztów A. Perukowi.", "Kozulowa [?]"),
    ("Paichowic", "Tomasz", "Kraśnik", "Pozwany / Kontumax", 87, "Kontumax", "Kontumacja z instancji Macieja Dudzicy."),
    ("Dudzica", "Maciej", "Kraśnik", "Aktor / Powód", 87, "Aktor / Powód", "Uzyskał kontumację przeciw T. Paichowicowi."),
    ("Gmarowicz", "Paweł", "Kraśnik", "Promotor Różańca Świętego", 87, "Aktor / Kontumax", "Spór z T. Taiczykiem."),
    ("Taiczyk", "Tomasz", "Kraśnik", "Pozwany", 87, "Pozwany", "Pozwany przez P. Gmarowica."),
    ("Piotruszyna", "Zofia", "Kraśnik", "Wdowa / Sługa pani wójtowej", 87, "Świadek", "Zeznała o bójce u pani wójtowej."),

    # #88
    ("Szafankowic", "Wojciech", "Kraśnik", "Mieszczanin", 88, "Uczestnik bójki", "Dobył szabli w izbie pani wójtowej."),
    ("Szafankowic", "Baltazar", "Kraśnik", "Mieszczanin", 88, "Pozwany", "Bójka obuchem w izbie pani wójtowej; dylacja z Grudniami."),
    ("Strzelewski", "Jan", "Kraśnik", "Organista kraśnicki", 88, "Pozwany", "Szarpanina przez stół za czuprynę; dylacja z Grudniami."),
    ("Szklarz", "Tomasz", "Kraśnik", "Mieszczanin / Świadek", 88, "Świadek", "Zeznał pod przysięgą o szarpaninie w izbie wójtowej.", "Sklarz"),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin", 88, "Aktor / Powód", "Dylacja na inkwizycję z synem Janem."),
    ("Grudzień", "Jan", "Kraśnik", "Mieszczanin / Pokrzywdzony", 88, "Aktor / Powód", "Syn Bartłomieja; pobity w domu wójtowej."),

    # #89
    ("Świętosławski", "Adam", "Kraśnik", "Wzmiankowany", 89, "Wzmiankowany", "Adnotacja z grudnia 1671 r."),
    ("Nawrocki", "Stanisław", "Kraśnik", "Stary rajca", 89, "Strona", "Odbiór 3 złp nakładów prawnych od M. Ratusznego."),
    ("Kwiatek", "Piotr", "Kraśnik", "Świadek", 89, "Świadek", "Zeznał o oddaniu 3 złp przez M. Ratusznego."),
    ("Bielaszkowic", "Maciej", "Kraśnik", "Ławnik przysięgły", 89, "Strona", "Jako Matyjasz Ratuszny oddał 3 złp i protestował przeciw Nawrockiemu.", "Ratuszny"),
    ("Zielenkowski", "Wojciech", "Kraśnik", "Aktor / Powód", 89, "Aktor / Powód", "Spór z P. Tonkowskim o konia; dopuszczenie przysięgi."),
    ("Tonkowski", "Paweł", "Kraśnik", "Pozwany", 89, "Pozwany", "Dopuszczenie przysięgi w sprawie z W. Zielenkowskim."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 89, "Aktor / Powód", "Pozew przeciw P. Dziorzkowi o dług 16 złp (z 1656 r.)."),
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny / Pozwany", 89, "Pozwany", "Pozwany przez A. Pieniążka o 16 złp.", "Dziorek [?]"),
    ("Polak", "Jan", "Kraśnik", "Wzmiankowany", 89, "Wzmiankowany", "Wzmiankowany w protestacji M. Ratusznego."),

    # #90
    ("Janaszkowicz", "Jan", "Kraśnik", "Wójt kraśnicki", 90, "Wójt", "Sesja w jego domu (jako Jan Sadowic Wójt).", "Sadowic"),
    ("Skarbek", "Stanisław", "Kraśnik", "Szlachetny / Opiekun", 90, "Sprzedający (opiekun)", "Stanisław Sebastian Skarbek sprzedał dom po A. Kapkowskim."),
    ("Skarbkowa", "Zuzanna", "Kraśnik", "Szlachetna (z Łaszczów)", 90, "Sprzedająca (małżonka)", "Zuzanna z Łaszczów małżonka S. Skarbka.", "Wierowicha [?]"),
    ("Kapkowski", "Antoni", "Kraśnik", "Zmarły mieszczanin", 90, "Zmarły właściciel", "Po nim pozostały dziatki i długi."),
    ("Kapkowska", "Anna", "Kraśnik", "Siostra rodzona", 90, "Wzmiankowana", "Wzmiankowana przy sprzedaży domu po A. Kapkowskim."),
    ("Zając", "Wawrzyniec", "Kraśnik", "Poprzedni właściciel", 90, "Wzmiankowany", "Od niego kupiono dawniej sprzedawany dom."),
    ("Kurowic", "Wojciech", "Kraśnik", "Ławnik / Kupujący", 90, "Kupujący", "Kupił dom za 70 złp (litkup / mercipotus)."),

    # #91
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 91, "Aktor / Powód", "Dylacja i protestacja przeciw W. Dziorzkowi."),
    ("Dziorzek", "Wojciech", "Kraśnik", "Pozwany", 91, "Pozwany", "Pozwany przez A. Pieniążka.", "Dziorek [?]"),
    ("Stryjowski", "Grzegorz", "Kraśnik", "Mieszczanin", 91, "Aktor / Powód", "Wyrok przeciw P. Brudowskiemu.", "Stryowski [?]"),
    ("Brudowski", "Paweł", "Kraśnik", "Pozwany", 91, "Pozwany", "Spór z G. Stryjowskim.", "Brudowicz [?]"),
    ("Poznańska", "Matwiejka", "Kraśnik", "Wzmiankowana", 91, "Wzmiankowana", "Wzmiankowana w sprawie G. Stryjowskiego."),
    ("Kowal", "Stanisław", "Kraśnik", "Wzmiankowany", 91, "Wzmiankowany", "Wzmiankowany w sprawie G. Stryjowskiego."),
    ("Zięba", "Jakub", "Kraśnik", "Aktor / Powód", 91, "Aktor / Powód", "Spór z A. Składnikiem o dług za piwo."),
    ("Składnik", "Andrzej", "Kraśnik", "Pozwany", 91, "Pozwany", "Pozwany o dług za piwo.", "Sładnik [?]"),
    ("Czarowicz", "Paweł", "Kraśnik", "Ławnik przysięgły", 91, "Ławnik obecny", "Obecny w Urzędzie Wójtowskim."),
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny", 91, "Aktor / Powód", "Zeznanie P. Storkowa na jego rzecz."),
    ("Storkow", "Paweł", "Kraśnik", "Świadek", 91, "Świadek", "Zeznał o budowie stodoły dla P. Dziorzka.", "Szorkow [?]"),
    ("Szczurkowic", "Stanisław", "Kraśnik", "Kontumax", 91, "Kontumax", "Kontumacja z piątku w oktawę Trzech Króli."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 91, "Strona / Ratujący", "Zeznania o pożarze i gaszeniu ognia u Bartosza."),
    ("Winiączek", "Andrzej", "Kraśnik", "Świadek", 91, "Świadek", "Zeznał o wizycie Żyda Moszka i pożarze w kominie.", "Winiącek [?]"),
    ("Moszko", "Moszko", "Kraśnik", "Żyd kraśnicki", 91, "Wzmiankowany", "Przyszedł po gorzałkę w czasie pożaru."),
    ("Bączek", "Krzysztof", "Kraśnik", "Świadek", 91, "Świadek", "Potwierdził wybuch ognia i gaszenie przez Błażeja."),

    # #92
    ("Kanaszek", "Wojciech", "Kraśnik", "Aktor / Powód", 92, "Aktor / Powód", "Spór z A. Wiączkiem o pomówienie o złodziejstwo.", "Kanasiek [?]"),
    ("Wiączek", "Andrzej", "Kraśnik", "Pozwany", 92, "Pozwany", "Pozwany przez W. Kanaszka."),
    ("Taiczyk", "Tomasz", "Kraśnik", "Aktor / Powód", 92, "Aktor / Powód", "Dylacja z M. Stanickim."),
    ("Stanicki", "Marcin", "Kraśnik", "Pozwany", 92, "Pozwany", "Spór z T. Taiczykiem."),
    ("Kozetowa", "Berta", "Kraśnik", "Szewcówna / Pokrzywdzona", 92, "Obdukowana", "Obdukcja ran na piersiach i poszarpanej sukni."),
    ("Abraski", "Józef", "Kraśnik", "Sprawca ran", 92, "Obwiniony", "Zadał rany Bercie Kozetowej.", "Atraski [?]"),
    ("Stryjowski", "Grzegorz", "Kraśnik", "Mieszczanin", 92, "Protestujący", "Protestował przeciw J. Zakowiczowi."),
    ("Paichowic", "Tomasz", "Kraśnik", "Mieszczanin", 92, "Protestujący", "Protestował przeciw J. Zakowiczowi."),
    ("Tonkowski", "Paweł", "Kraśnik", "Mieszczanin", 92, "Protestujący", "Protestował przeciw J. Zakowiczowi."),
    ("Stolarz", "Kazimierz", "Kraśnik", "Mieszczanin", 92, "Protestujący", "Protestował przeciw J. Zakowiczowi."),
    ("Zakowicz", "Jan", "Kraśnik", "Pozwany w protestacji", 92, "Obwiniony", "Oskarżony o najście domu Markowicza.", "Zaikowicz [?]"),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin", 92, "Obdukowany", "Obdukcja ran zadanych przez B. Szafankowica i Organistę."),
    ("Grudzień", "Jan", "Kraśnik", "Mieszczanin", 92, "Obdukowany", "Obdukcja ran zadanych przez B. Szafankowica i Organistę."),

    # #93
    ("Stryjowski", "Grzegorz", "Kraśnik", "Mieszczanin", 93, "Aktor / Powód", "Proces z Ł. Pacanowskim."),
    ("Storkow", "Paweł", "Kraśnik", "Mieszczanin", 93, "Aktor / Powód", "Proces z Ł. Pacanowskim."),
    ("Paichowic", "Tomasz", "Kraśnik", "Mieszczanin", 93, "Aktor / Powód", "Proces z Ł. Pacanowskim."),
    ("Stolarz", "Kazimierz", "Kraśnik", "Mieszczanin", 93, "Aktor / Powód", "Proces z Ł. Pacanowskim."),
    ("Pacanowski", "Łukasz", "Kraśnik", "Mieszczanin", 93, "Pozwany / Strona", "Zeznania świadków na jego rzecz o bójce w karczmie.", "Zacanowski [?]"),
    ("Ławiński", "Wojciech", "Kraśnik", "Szlachetny", 93, "Aktor / Powód", "Spór z W. Żydkiem o zabranie pieniędzy.", "Łazowski [?]"),
    ("Żydek", "Wawrzyniec", "Kraśnik", "Pozwany / Protestujący", 93, "Pozwany", "Protestował przeciw W. Ławińskiemu."),
    ("Kruk", "Antoni", "Budzyń", "Przedmieszczanin z Budzynia", 93, "Aktor / Powód", "Spór z M. Pimarzykiem o konia i dług.", "Nuk [?]"),
    ("Pimarzyk", "Marcin", "Kraśnik", "Pozwany", 93, "Pozwany", "Pozwany przez A. Kruka.", "Limarzyk [?]"),
    ("Zając", "Tomasz", "Kraśnik", "Aktor / Powód", 93, "Aktor / Powód", "Spór z G. Kalwanką o 60 złp za zboże."),
    ("Kalwanka", "Grzegorz", "Kraśnik", "Pozwany", 93, "Pozwany", "Pozwany o 60 złp za zboże.", "Kalwanek [?]"),
    ("Świderski", "Maciej", "Kraśnik", "Świadek", 93, "Świadek", "Zeznał o bójce Paichowica z Pacanowskim w karczmie."),
    ("Tłok", "Maciej", "Kraśnik", "Świadek", 93, "Świadek", "Zeznał o awanturze przy stole u karczmarza.", "Sotek [?]"),
    ("Tonkowski", "Paweł", "Kraśnik", "Świadek", 93, "Świadek", "Zeznał o starciu Pacanowskiego z Paichowicem i Stolarzem."),

    # #94
    ("Pacanowski", "Łukasz", "Kraśnik", "Mieszczanin", 94, "Strona / Poszkodowany", "Zeznania S. Zięby i J. Kłocha o wybiciu mu zębów."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 94, "Pozwany", "Spór z Ł. Pacanowskim."),
    ("Zięba", "Stanisław", "Kraśnik", "Świadek", 94, "Świadek", "4. świadek: zeznał o wybiciu zębów Pacanowskiemu."),
    ("Kłoch", "Jan", "Kraśnik", "Świadek", 94, "Świadek", "5. świadek: potwierdził bójkę i wybicie zębów.", "Kłos [?]"),
    ("Zięta", "Zięta", "Kraśnik", "Młynarz", 94, "Strona", "Zeznanie Olchowiaka o kradzieży z młyna.", "Zęta [?]"),
    ("Olchowiak", "Olchowiak", "Kraśnik", "Świadek", 94, "Świadek", "Zeznał w sprawie młynarza Zięty.", "Olech [?]"),
    ("Stryjowski", "Maciej", "Kraśnik", "Aktor / Powód", 94, "Aktor / Powód", "Dylacja z W. Siennickim."),
    ("Siennicki", "Wojciech", "Kraśnik", "Pozwany", 94, "Pozwany", "Spór z M. Stryjowskim.", "Siniak [?]"),
    ("Cukielka", "Maciej", "Kraśnik", "Aktor / Powód", 94, "Aktor / Powód", "Dylacja z Sz. Więzikiem.", "Kukielka [?]"),
    ("Więzikowic", "Szymon", "Kraśnik", "Pozwany", 94, "Pozwany", "Spór z M. Cukielką."),

    # #95
    ("Rimanik", "Rimanik", "Kraśnik", "Pozwany", 95, "Pozwany", "Nakaz zapłaty 2 złp Antoniemu z Budzynia.", "Rymarczyk [?]"),
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny", 95, "Aktor / Powód", "Termin z A. Pieniążkiem."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 95, "Pozwany", "Spór z P. Dziorzkiem."),
    ("Piotrowic", "Stanisław", "Kraśnik", "Skarżący", 95, "Aktor / Powód", "Skarga o pobicie na Budzyniu.", "Piotrowski [?]"),
    ("Kudelkowic", "Matyska", "Budzyń", "Pozwany", 95, "Pozwany", "Pozwany przez S. Piotrowica."),
    ("Cukielka", "Maciej", "Kraśnik", "Mieszczanin", 95, "Strona", "Zeznania dla niego i żony Maryny o kłótnię o cebrzyk."),
    ("Cukielkowa", "Maryna", "Kraśnik", "Małżonka M. Cukielki", 95, "Strona", "Kłótnia sąsiedzka o cebrzyk."),
    ("Baluchowa", "Zofia", "Kraśnik", "Świadek", 95, "Świadek", "Zeznała o kłótni Maryny z Matronką."),
    ("Bielaski", "Walenty", "Kraśnik", "Świadek", 95, "Świadek", "Potwierdził kłótnię o cebrzyk.", "Belaski [?]"),
    ("Więzikowic", "Szymon", "Kraśnik", "Mieszczanin", 95, "Strona", "Zeznania świadków na jego rzecz w sprawie o krowę."),
    ("Kleszczyk", "Maciej", "Kraśnik", "Świadek", 95, "Świadek", "Zeznał o krowie i długu na Budzyniu.", "Kleszcz [?]"),
    ("Dziewięcki", "Grzegorz", "Kraśnik", "Świadek", 95, "Świadek", "Zeznał o kłótni i kradzieży.", "Dziewiątka [?]"),
    ("Kowal", "Wojciech", "Kraśnik", "Świadek", 95, "Świadek", "Zeznał o krowie dla Sz. Więzikowica."),

    # #96
    ("Cyrunias", "Samuel", "Kraśnik", "Żyd kraśnicki", 96, "Pozwany", "Sprawa z M. Strykowskim o zniesławienie.", "Cyruniak [?]"),
    ("Strykowski", "Maciej", "Kraśnik", "Aktor / Powód", 96, "Aktor / Powód", "Oskarżył Żyda Samuela Cyruniasa."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 96, "Aktor / Powód", "Zeznania świadków o gaszeniu pożaru i pomówieniu przez Balajową."),
    ("Zaziębło", "Grzegorz", "Kraśnik", "Świadek / Aktor", 96, "Świadek / Powód", "Zeznał o pożarze u Bartosza; pozywa Stoparkę o 8 złp."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 96, "Świadek", "4. świadek: zeznał o gaszeniu ognia przez Żydów i chrześcijan."),
    ("Hankowska", "Marianna", "Kraśnik", "Świadek", 96, "Świadek", "6. świadek: zeznała o okrzyku Balajowej przeciw Błażejowi.", "Hanczowska [?]"),
    ("Balajowa", "Balajowa", "Kraśnik", "Pozwana", 96, "Pozwana", "Pomawiała Błażeja o pożar; dylacja na świadków."),
    ("Stoparka", "Stoparka", "Kraśnik", "Wdowa / Pozwana", 96, "Pozwana", "Pozwana przez G. Zaziębłę o 8 złp."),
    ("Kołodziejczyk", "Bartłomiej", "Kraśnik", "Świadek", 96, "Świadek", "Zeznał w sprawie Rodzonka z Majerową."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki (Consul)", 96, "Protestujący / Powód", "Protestacja i proces z W. Piekarzem przeciw Sz. Więzikowiczowi."),
    ("Piekarz", "Walenty", "Kraśnik", "Mieszczanin", 96, "Aktor / Powód", "Spór z Sz. Więzikowiczem o kram."),
    ("Więzikowic", "Szymon", "Kraśnik", "Pozwany", 96, "Pozwany", "Pozwany przez M. Dubielowica i W. Piekarza."),
    ("Dzieżyk", "Maciej", "Kraśnik", "Wzmiankowany", 96, "Wzmiankowany", "Sprawa z Majerową/Zielińskim.", "Dziezik [?]"),

    # #97
    ("Majerowska", "Zuzanna", "Kraśnik", "Obdukowana", 97, "Obdukowana", "Obdukcja ran zadanych przez Rodzonkową."),
    ("Bąk", "Piotr", "Kraśnik", "Ławnik / Relator", 97, "Dokonujący obdukcji", "Obdukcja ran Z. Majerowskiej."),
    ("Orzeł", "Jan", "Kraśnik", "Ławnik / Relator", 97, "Dokonujący obdukcji", "Obdukcja ran Z. Majerowskiej."),
    ("Zielińska", "Zofia", "Kraśnik", "Świadek", 97, "Świadek", "Zeznała w sprawie P. Dziorzka przeciw A. Pieniążkowi."),
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny", 97, "Strona", "Zeznanie Z. Zielińskiej na jego rzecz."),
    ("Sitarski", "Walenty", "Kraśnik", "Aktor / Powód", 97, "Aktor / Powód", "Spór z M. Sitarskim o szkodę i pomówienie."),
    ("Sitarski", "Maciej", "Kraśnik", "Pozwany", 97, "Pozwany", "Spór z W. Sitarskim."),
    ("Paichowic", "Maciej", "Kraśnik", "Aktor / Powód", 97, "Aktor / Powód", "Proces z Sz. Więzikowicem i Maryną o obelgi."),
    ("Więzikowic", "Szymon", "Kraśnik", "Pozwany", 97, "Pozwany", "Pozwany przez M. Paichowica, M. Cukielkę oraz W. Piekarza i M. Dubielowica (20 złp)."),
    ("Więzikowa", "Maryna", "Kraśnik", "Małżonka Sz. Więzikowica", 97, "Pozwana", "Sprawa z M. Paichowicem o obelgi sąsiedzkie."),
    ("Piekarz", "Walenty", "Kraśnik", "Aktor / Powód", 97, "Aktor / Powód", "Spór o 20 złp długu i porękę z Sz. Więzikowicem."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 97, "Aktor / Powód", "Spór o 20 złp z Sz. Więzikowicem."),

    # #98
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny", 98, "Aktor / Powód", "Wyrok na 4 złp i koszty przeciw A. Pieniążkowi."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 98, "Pozwany", "Skazany na 4 złp dla P. Dziorzka."),
    ("Zaikowic", "Paweł", "Kraśnik", "Szlachetny", 98, "Aktor / Powód", "Spór z S. Litankiem o zabrane zboże.", "Zaikowski [?]"),
    ("Litanek", "Sebastian", "Kraśnik", "Pozwany", 98, "Pozwany", "Dylacja na inkwizycję o zboże.", "Litanik [?]"),
    ("Rodzonek", "Bartłomiej", "Kraśnik", "Aktor / Powód", 98, "Aktor / Powód", "Spór ze S. i Z. Majerowskimi o pobicie."),
    ("Majerowski", "Stanisław", "Kraśnik", "Pozwany", 98, "Pozwany", "Spór z B. Rodzonkiem."),
    ("Majerowska", "Zuzanna", "Kraśnik", "Pozwana", 98, "Pozwana", "Oskarżona o pobicie B. Rodzonka."),
    ("Kondusek", "Wojciech", "Kraśnik", "Pozwany", 98, "Pozwany", "Uwolniony od pretensji Borowiowej.", "Kondrasek [?]"),
    ("Copelkowa", "Krystyna", "Kraśnik", "Żona Marcina Copelki", 98, "Świadek", "Zeznała o pomówieniu Błażeja przez Balajową.", "Sopelkowa [?]"),
    ("Turek", "Maciej", "Kraśnik", "Świadek", 98, "Świadek", "Zeznał o ratowaniu domu Bartosza przez Błażeja."),
    ("Zapalski", "Zapalski", "Kraśnik", "Świadek", 98, "Świadek", "Słyszał krzyki Balajowej o podpaleniu."),
    ("Słoń", "Jakub", "Kraśnik", "Świadek", 98, "Świadek", "Potwierdził ratowanie domu Bartosza z Błażejem."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 98, "Strona / Aktor", "Cztery zeznania świadków w sprawie pożaru."),

    # #99
    ("Ładnorek", "Ignacy", "Kraśnik", "Cieśla (Lignifaber)", 99, "Świadek", "Zeznał jako cieśla o ogniu z komina Bartosza.", "Ładniak [?]"),
    ("Ładnorkowa", "Ładnorkowa", "Kraśnik", "Małżonka I. Ładnorka", 99, "Świadek", "Potwierdziła ogień z komina Bartosza."),
    ("Gniła", "Zofia", "Kraśnik", "Świadek", 99, "Świadek", "Zeznała w sprawie pożaru u Bartosza."),
    ("Czepek", "Paweł", "Kraśnik", "Świadek", 99, "Świadek", "Zeznał o ratowaniu ognia przez Błażeja."),
    ("Skolnik", "Moszek", "Kraśnik", "Żyd kraśnicki (Skolnik)", 99, "Świadek (sub lege Mosaica)", "Zeznał pod przysięgą Mojżeszową przeciw Balajowej."),
    ("Debedajka", "Dorota", "Kraśnik", "Świadek", 99, "Świadek", "Zeznała o kłótni Rodzonkowej z Majerową.", "Biedajka [?]"),
    ("Kłopot", "Krzysztof", "Kraśnik", "Świadek", 99, "Świadek", "Zeznał o pożarze i kłótni Bartosza z Błażejem."),
    ("Szafankowic", "Wojciech", "Kraśnik", "Mieszczanin", 99, "Relator", "Obdukcja i relacja w sprawie Błażeja Kołodziejczyka."),
    ("Piskorzowa", "Dorota", "Kraśnik", "Wzmiankowana", 99, "Wzmiankowana", "Dorota Marzanna Piskorzowa w sprawie Balajowej."),
    ("Dziorzek", "Piotr", "Kraśnik", "Szlachetny", 99, "Składający przysięgę", "Przysięga przeciw A. Pieniążkowi."),
    ("Kurowa", "Katarzyna", "Kraśnik", "Aktorka / Powódka", 99, "Aktorka / Powódka", "Sprawa z Balajową o dług 6 złp.", "Kurowska [?]"),

    # #100
    ("Rodzonek", "Maciej", "Kraśnik", "Aktor / Powód", 100, "Aktor / Powód", "Dylacja w sporze ze S. i Z. Majerowskimi."),
    ("Majerowski", "Stanisław", "Kraśnik", "Pozwany", 100, "Pozwany", "Spór z M. Rodzonkiem."),
    ("Majerowska", "Zuzanna", "Kraśnik", "Pozwana", 100, "Pozwana", "Spór z M. Rodzonkiem."),
    ("Taiczyk", "Tomasz", "Kraśnik", "Aktor / Powód", 100, "Aktor / Powód", "Proces z S. Kiliankiem o rejestr radziecki i podatki."),
    ("Kilianek", "Sebastian", "Kraśnik", "Pozwany / Poborca", 100, "Pozwany", "Pozwany o zbieranie zboża i podatków z konsensu Rady."),
    ("Łapka", "Paweł", "Kraśnik", "Szlachetny", 100, "Aktor / Powód", "Spór z B. Ryniewiczem o zastawiony grunt."),
    ("Ryniewicz", "Bartłomiej", "Kraśnik", "Pozwany", 100, "Pozwany", "Pozwany przez P. Łapkę o zagon."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 100, "Aktor / Powód", "Spór ze S. Balajowskim o obelgi."),
    ("Balajowski", "Stanisław", "Kraśnik", "Pozwany", 100, "Pozwany", "Spór z B. Kołodziejczykiem.", "Balajowic [?]"),
    ("Lejzor", "Lejzor", "Kraśnik / Janowiec", "Żyd", 100, "Protestujący (Manifestant)", "Manifestacja przeciw mieszczaninowi janowskiemu o 90 złp."),
    ("Bel", "Ber", "Kraśnik", "Żyd (świadek)", 100, "Świadek", "Obecny przy manifestacji Żyda Lejzora."),
    ("Orzeł", "Jan", "Kraśnik", "Ławnik przysięgły", 100, "Ławnik obecny", "Obecny przy manifestacji Żyda Lejzora."),
    ("Pieniążek", "Andrzej", "Kraśnik", "Ślusarz", 100, "Aktor / Powód", "Rozliczenie 24 złp z T. Opatowskim."),
    ("Opatowski", "Tomasz", "Kraśnik", "Pozwany", 100, "Pozwany", "Uwolniony po rozliczeniu 24 złp."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki (Consul)", 100, "Aktor / Powód", "Spór z A. Zdebem o zaginionego wieprza."),
    ("Zdeb", "Adam", "Kraśnik", "Pozwany", 100, "Pozwany", "Pozwany przez rajcę M. Dubielowica o wieprza."),
    ("Kępka", "Bartosz", "Kraśnik", "Aktor / Powód", 100, "Aktor / Powód", "Manifestacja przeciw Matyjaszowi.", "Kępa [?]"),
    ("Turek", "Bartłomiej", "Kraśnik", "Pozwany / Kontumax", 100, "Kontumax", "Bartłomiej Turek alias Grochowski.", "Grochowski"),
    ("Skorkowski", "Paweł", "Kraśnik", "Kontumax", 100, "Kontumax", "Kontumax z instancji Bartosza Grudnia w sprawie pożaru.")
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

with open("gen_data_j21_part4.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part4.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
