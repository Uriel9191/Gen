# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part5.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1673,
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
    # #101
    ("Kowalczyńska", "Marianna", "Kraśnik", "Aktorka / Powódka", 101, "Aktorka / Powódka", "Spór z J. Pieniążkiem o najem roli."),
    ("Pieniążek", "Jan", "Kraśnik", "Pozwany", 101, "Pozwany", "Nakaz zapłaty M. Kowalczyńskiej za najem roli."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 101, "Aktor / Powód", "Dylacja w sporze z B. Wielickim."),
    ("Wielicki", "Bartosz", "Kraśnik", "Pozwany", 101, "Pozwany", "Spór z B. Kołodziejczykiem.", "Winiączek [?]"),
    ("Zdeb", "Adam", "Kraśnik", "Pozwany / Właściciel", 101, "Pozwany", "Zeznania świadków na jego rzecz w sprawie wieprza.", "Zdebik [?]"),
    ("Winiarz", "Samuel", "Kraśnik", "Stolarz / Świadek", 101, "Świadek", "Zeznał w sprawie Adama Zdeba.", "Winiarski [?]"),
    ("Zdebik", "Błażej", "Kraśnik", "Świadek", 101, "Świadek", "Zeznał o wieprzu u Adama Zdeba."),
    ("Jabłonic", "Matys", "Kraśnik", "Świadek", 101, "Świadek", "Zeznał, że wieprz był własnością A. Zdeba.", "Jabłoński [?]"),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 101, "Aktor / Powód", "Zeznania bedela Jakuba i B. Nowaka w sprawie wieprza."),
    ("Brzękowski", "Jan", "Kraśnik", "Aktor / Powód", 101, "Aktor / Powód", "Dylacja ze S. Białym.", "Brzękowic [?]"),
    ("Biały", "Stanisław", "Kraśnik", "Pozwany", 101, "Pozwany", "Spór z J. Brzękowskim."),
    ("Targosz", "Jerzy", "Kraśnik", "Aktor / Powód", 101, "Aktor / Powód", "Spór z M. Kukułkową."),
    ("Kukułkowa", "Marianna", "Kraśnik", "Pozwana", 101, "Pozwana", "Spór z J. Targoszem.", "Kukułka [?]"),
    ("Majerowski", "Stanisław", "Kraśnik", "Pozwany", 101, "Pozwany", "Wyrok w procesie z B. Rodzonkiem."),
    ("Majerowska", "Zuzanna", "Kraśnik", "Pozwana", 101, "Pozwana", "Wyrok w procesie z B. Rodzonkiem."),
    ("Szwedowa", "Katarzyna", "Kraśnik", "Świadek", 101, "Świadek", "Zeznała o kłótni Maryny z Rodzonkową."),
    ("Rodzonek", "Bartłomiej", "Kraśnik", "Aktor / Powód", 101, "Aktor / Powód", "Wyrok w sprawie z Majerowskimi."),
    ("Nowak", "Benedykt", "Kraśnik", "Świadek", 101, "Świadek", "Zeznał w sprawie wieprza P. Dubielowica."),

    # #102
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 102, "Aktor / Powód", "Uwolnienie A. Zdeba z jego pozwu."),
    ("Zdeb", "Adam", "Kraśnik", "Pozwany", 102, "Pozwany", "Uwolniony od zarzutu kradzieży wieprza.", "Zdebik [?]"),
    ("Balajowa", "Balajowa", "Kraśnik", "Aktorka / Powódka", 102, "Aktorka / Powódka", "Dylacja z B. Kołodziejczykiem."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 102, "Pozwany", "Spór z Balajową."),
    ("Kilianek", "Sebastian", "Kraśnik", "Pozwany / Składający przysięgę", 102, "Składający przysięgę", "Złożył przysięgę przeciw T. Taiczykowicowi."),
    ("Taiczykowic", "Tomasz", "Kraśnik", "Aktor / Powód", 102, "Aktor / Powód", "Spór z S. Kiliankiem."),
    ("Tonkowski", "Paweł", "Kraśnik", "Aktor / Protestujący", 102, "Aktor / Protestujący", "Spór o fartuszek i manifestacja o podpalenie."),
    ("Pacanowski", "Łukasz", "Kraśnik", "Pozwany", 102, "Pozwany", "Spór z P. Tonkowskim."),
    ("Pacanowski", "Sebastian", "Kraśnik", "Protestujący", 102, "Protestujący", "Manifestacja o podpalenie domu K. Troickiego."),
    ("Troicki", "Krzysztof", "Kraśnik", "Pokrzywdzony / Manifestant", 102, "Manifestant", "Podpalono mu dom w Kraśniku z namowy Balaja."),
    ("Balaj", "Jan", "Kraśnik", "Podżegacz", 102, "Wzmiankowany jako podżegacz", "Wskazany w sprawie podpalenia domu K. Troickiego."),

    # #103
    ("Troicki", "Krzysztof", "Kraśnik", "Pokrzywdzony", 103, "Manifestant", "Dokończenie manifestacji o podpalenie."),
    ("Wiązkowic", "Szymon", "Kraśnik", "Rajca kraśnicki", 103, "Protestujący", "Protestacja przeciw kuśnierzowi T. Łążkowicowi."),
    ("Łążkowic", "Tomasz", "Kraśnik", "Kuśnierz (Pellio)", 103, "Pozwany", "Spory o długi z Sz. Wiązkowicem i G. Foxem."),
    ("Nawrocki", "Stanisław", "Kraśnik", "Stary rajca", 103, "Aktor / Powód", "Wyroki przeciw T. Paichowicowi (16 złp, 30 grzywien)."),
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz (Pellio)", 103, "Pozwany", "Skazany na zapłatę S. Nawrockiemu pod groźbą wieży."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 103, "Aktor / Powód", "Wyrok z żoną Anną przeciw T. Łążkowicowi."),
    ("Foxowa", "Anna", "Kraśnik", "Małżonka G. Foxa", 103, "Aktorka / Powódka", "Wyrok przeciw T. Łążkowicowi."),

    # #104
    ("Kępka", "Maciej", "Kraśnik", "Aktor / Powód", 104, "Aktor / Powód", "Wyrok przeciw B. Kępce o 40 złp na wykup roli."),
    ("Kępka", "Bartłomiej", "Kraśnik", "Stryjeczny (Patruelis) / Pozwany", 104, "Pozwany", "Nakaz zapłaty 40 złp M. Kępce."),
    ("Sitarski", "Marcin", "Kraśnik", "Aktor / Protestujący", 104, "Aktor / Protestujący", "Spór z T. Paichowicem."),
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz", 104, "Pozwany / Aktor", "Przysięga vs M. Sitarski; wyrok o 40 złp vs Sz. Więzikowic."),
    ("Balajowski", "Stanisław", "Kraśnik", "Kontumax", 104, "Kontumax", "Kontumacja z instancji B. Kołodziejczyka.", "Balajowic [?]"),
    ("Więzikowic", "Szymon", "Kraśnik", "Pozwany", 104, "Pozwany", "Spór o 40 złp z T. Paichowicem."),
    ("Kołodziejczyk", "Błażej", "Kraśnik", "Ławnik przysięgły", 104, "Aktor / Powód", "Finałowy wyrok przeciw Marynie Balajowej o oszczerstwo."),
    ("Balajowa", "Maryna", "Kraśnik", "Żona Jana Balaja / Skazana", 104, "Pozwana / Skazana", "Skazana na 2 tygodnie więzienia i grzywnę za oszczerstwo."),
    ("Balaj", "Jan", "Kraśnik", "Mąż Maryny Balajowej", 104, "Wzmiankowany", "Mąż skazanej Maryny Balajowej."),

    # #105
    ("Kiliankowa", "Katarzyna", "Kraśnik", "Aktorka / Powódka", 105, "Aktorka / Powódka", "Wyrok spadkowy przeciw W. Kilianowi (100 złp, 15 kóp żyta)."),
    ("Kilian", "Wojciech", "Kraśnik", "Pozwany", 105, "Pozwany", "Spór spadkowy z K. Kiliankową."),
    ("Kilianek", "Sebastian", "Kraśnik", "Zmarły mąż / Syn", 105, "Zmarły", "Wzmiankowany jako zmarły w wyroku z 1673 r."),
    ("Mazianowski", "Sebastian", "Kraśnik", "Aktor / Powód", 105, "Aktor / Powód", "Spór z J. Wilczkiem i J. Liskiem o porękę.", "Mazianowicz [?]"),
    ("Wilczek", "Jan", "Kraśnik", "Rękojmia / Pozwany", 105, "Pozwany (rękojmia)", "Rękojmia za dług Macieja Wilczka."),
    ("Lisek", "Jakub", "Kraśnik", "Rękojmia / Pozwany", 105, "Pozwany (rękojmia)", "Rękojmia za dług Macieja Wilczka."),
    ("Wilczek", "Maciej", "Kraśnik", "Dłużnik", 105, "Wzmiankowany dłużnik", "Za niego ręczyli J. Wilczek i J. Lisek."),

    # #106
    ("Kulka", "Jakub", "Kraśnik", "Aktor / Powód", 106, "Aktor / Powód", "Spór z P. Tokarzem o 2 kozy i Balaja."),
    ("Tokarz", "Piotr", "Kraśnik", "Pozwany", 106, "Pozwany", "Pozwany przez J. Kulkę o 2 kozy."),
    ("Zwięglowicz", "Wojciech", "Kraśnik", "Pozwany", 106, "Pozwany", "Nakaz okazania rejestru bractwu różańcowemu.", "Zwięzłowicz [?]"),
    ("Poddubski", "Poddubski", "Kraśnik", "Wzmiankowany", 106, "Wzmiankowany", "Wzmiankowany w dekrecie bractwa różańcowego.", "Poddębski [?]"),
    ("Smoczek", "Smoczek", "Kraśnik", "Aktor / Powód", 106, "Aktor / Powód", "Spór z Sz. Szczygłem o żyto.", "Smoszek [?]"),
    ("Szczygieł", "Szymon", "Kraśnik", "Pozwany", 106, "Pozwany", "Nakaz oddania ćwiertni żyta."),
    ("Szafankowic", "Wojciech", "Kraśnik", "Aktor / Powód", 106, "Aktor / Powód", "Spór z Sz. Sasiolskim o wycinanie sadu."),
    ("Sasiolski", "Szymon", "Kraśnik", "Pozwany", 106, "Pozwany", "Szymon Sasiolski alias Porecza.", "Jasielski [?], Porecza"),
    ("Wilczek", "Jan", "Kraśnik", "Aktor / Powód", 106, "Aktor / Powód", "Skarga przeciw G. Wolakowi o pomówienie."),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 106, "Pozwany", "Pozwany o pomówienie żony J. Wilczka."),
    ("Olechowa", "Regina", "Kraśnik", "Sprzedająca (z domu Srebińska)", 106, "Sprzedająca", "Sprzedała ćwierć roli Grzebieniowskiej J. Wardęszce za 60 złp.", "Srebińska [?]"),
    ("Olech", "Marcin", "Kraśnik", "Mąż Reginy", 106, "Małżonek", "Wzmiankowany jako mąż Reginy Olechowej."),
    ("Wardęszka", "Jakub", "Kraśnik", "Kupujący", 106, "Kupujący", "Kupił ćwierć roli Grzebieniowskiej za 60 złp."),

    # #107
    ("Olechowa", "Regina", "Kraśnik", "Sprzedająca", 107, "Sprzedająca", "Odebrała 40 złp za rolę Grzebieniowską (20 złp w 1674 r.)."),
    ("Wardęszka", "Jakub", "Kraśnik", "Kupujący", 107, "Kupujący", "Areszty G. Szadzika i W. Bartoszka na kupioną rolę."),
    ("Szadzik", "Grzegorz", "Kraśnik", "Wierzyciel / Aresztujący", 107, "Zakładający areszt", "Założył areszt na 30 złp raty u J. Wardęszki."),
    ("Bartoszek", "Wojciech", "Kraśnik", "Aresztujący (prawo bliskości)", 107, "Zakładający areszt", "Założył z żoną Zofią areszt na rolę Grzebieniowską."),
    ("Bartoszkowa", "Zofia", "Kraśnik", "Małżonka W. Bartoszka", 107, "Zakładająca areszt", "Wspólnie z mężem założyła areszt na rolę."),
    ("Kępka", "Maciej", "Kraśnik", "Aktor / Powód", 107, "Aktor / Powód", "Wyrok przeciw M. Deckowi za pobicie córki."),
    ("Decek", "Marcin", "Kraśnik", "Pozwany / Skazany", 107, "Pozwany / Skazany", "Skazany na 3 dni więzienia za pobicie córki M. Kępki.", "Dec [?]"),

    # #108
    ("Dobroski", "Dobroski", "Wolbrom (Chorągiew)", "Namiestnik chorągwi", 108, "Sprawca najazdu", "Cisnął uniwersał hetmański o ziemię i poprowadził najazd na Kraśnik."),
    ("Psarski", "Stanisław", "Wolbrom", "Starosta wolbromski", 108, "Dowódca chorągwi", "Jego chorągiew najechała i złupiła Kraśnik 25 VI 1673 r."),
    ("Zaleski", "Zaleski", "Kraśnik / Lublin", "Sługa wojewodziński", 108, "Współsprawca najazdu", "Uczestniczył w najeździe chorągwi na Kraśnik."),
    ("Wiśniowiecki", "Dymitr", "Rzeczpospolita", "Hetman polny koronny", 108, "Wystawca uniwersału", "Jego uniwersał chroniący Kraśnik został znieważony."),
    ("Zydkowicz", "Wawrzyniec", "Kraśnik", "Burmistrz kraśnicki", 108, "Poszkodowany / Burmistrz", "Porąbany w głowę i palce przez żołnierzy podczas okazania uniwersału."),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 108, "Ławnik / Obducent", "Dokonywał obdukcji ran po najeździe."),
    ("Kędziora", "Krzysztof", "Kraśnik", "Poszkodowany", 108, "Ranny", "Ciężko pobity przez żołnierzy.", "Królik [?]"),
    ("Kochański", "Tomasz", "Kraśnik", "Mieszczanin kraśnicki", 108, "Ranny", "Rany krwawe na obu rękach i plecach od szabel."),
    ("Kamieński", "Jan", "Kraśnik", "Kowal", 108, "Ranny", "Stłuczenie głowy i rana krwawa lewej ręki."),

    # #109
    ("Koziński", "Kazimierz", "Kraśnik", "Mieszczanin / Ranny", 109, "Ranny", "Stłuczenie głowy, rana krwawa, zdarto czapkę."),
    ("Macala", "Andrzej", "Kraśnik", "Mieszczanin / Ranny", 109, "Ranny", "Rana głowy i stłuczenie ręki, zdarto czapkę."),
    ("Częstkowski", "Stanisław", "Kraśnik", "Wdowiec / Mieszczanin", 109, "Ranny", "Stłuczona lewa ręka podczas najazdu."),
    ("Horowicz", "Jakub", "Kraśnik", "Żyd kraśnicki", 109, "Ranny", "Stłuczenie głowy i rana krwawa pod prawym ramieniem."),
    ("Necha", "Abraham", "Kraśnik", "Żyd kraśnicki", 109, "Ranny", "Ciężkie rany głowy, szyi, pleców i boku, zdarto czapkę.", "Neika [?]"),
    ("Dzierżek", "Piotr", "Kraśnik", "Szlachetny / Obducent", 109, "Obducent / Protestujący", "Obdukował rany i protestował do akt grodzkich."),
    ("Kowalik", "Marcin", "Kraśnik", "Woźny przysięgły", 109, "Woźny / Protestujący", "Protestował przeciw chorągwi starosty wolbromskiego."),
    ("Dzierżanowski", "Stanisław", "Bełżyce", "Syn burmistrza bełżyckiego", 109, "Poszkodowany / Manifestant", "Odebrano mu 332 czerwone złote i konia w Kraśniku 13 VI 1673 r."),
    ("Dzierżanowski", "Jakub", "Bełżyce", "Burmistrz bełżycki", 109, "Ojciec poszkodowanego", "Wzmiankowany jako ojciec Stanisława."),
    ("Dęmba", "Grzegorz", "Kraśnik", "Kowal / Gospodarz", 109, "Gospodarz gospody", "W jego gospodzie zatrzymali się Dzierżanowski i Michałowski."),
    ("Michałowski", "Michałowski", "Kraśnik", "Sługa JM P. Zaleskiego", 109, "Sprawca sekwestru", "Odebrał S. Dzierżanowskiemu 332 czerwone złote."),

    # #110
    ("Michałowski", "Michałowski", "Kraśnik", "Sługa JM P. Zaleskiego", 110, "Zwracający sekwestr", "Pojechał z Żydem Feliksem do Bełżyc i zwrócił pieniądze."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 110, "Świadek / Towarzysz", "Pojechał z Michałowskim do Bełżyc."),
    ("Dzierżanowski", "Jakub", "Bełżyce", "Burmistrz bełżycki", 110, "Kwitujący", "Odebrał 332 czerwone złote za kwitem."),
    ("Kurewic", "Wojciech", "Kraśnik", "Burmistrz kraśnicki", 110, "Burmistrz rezydujący", "W jego domu uchwalono Laudum Commune o pożyczce 600 złp."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca / Opiekun", 110, "Opiekun / Aresztujący", "Opiekun Błażejowej Kołodziejczykowej; areszt przeciw Zofii."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca / Opiekun", 110, "Opiekun / Aresztujący", "Opiekun Błażejowej Kołodziejczykowej."),
    ("Świdnicki", "Jan", "Kraśnik", "Obwiniony", 110, "Obwiniony", "Pomógł Zofii w kradzieży krowy u Balajowej."),
    ("Balajowa", "Balajowa", "Kraśnik", "Właścicielka domu", 110, "Wzmiankowana", "W jej domu ukryto krowę Błażejowej."),

    # #111
    ("Szafrankowicz", "Wojciech", "Kraśnik", "Obywatel kraśnicki", 111, "Aktor / Powód", "Skarga na Sz. Więcka o wycinanie sadu.", "Szafankowic"),
    ("Więcek", "Szymon", "Kraśnik", "Pozwany", 111, "Pozwany", "Oskarżony o wycinanie drzew w sadzie.", "Więzikowic [?]"),
    ("Szymański", "Jędrzej", "Kraśnik", "Poprzedni właściciel sadu", 111, "Wzmiankowany", "Sprzedał sad W. Szafrankowiczowi przed 20 laty."),
    ("Kołodziejczykowa", "Zofia", "Kraśnik", "Wdowa / Mieszka kraśnicka", 111, "Aktorka / Pokrzywdzona", "Oskarżyła J. Grudzieńka o okradzenie skrzyni."),
    ("Grudzieńek", "Jan", "Kraśnik", "Syn B. Grudnia / Obwiniony", 111, "Obwiniony", "Oskarżony o kradzież złota, srebra i korali ze skrzyni."),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Kuśnierz", 111, "Ojciec obwinionego", "Ojciec Jana Grudzieńka."),

    # #112
    ("Kołodziejczykowa", "Zofia", "Kraśnik", "Wdowa", 112, "Aktorka / Powódka", "Dalszy ciąg procesu przeciw J. Grudzieńkowi."),
    ("Grudzieńek", "Jan", "Kraśnik", "Skazany", 112, "Skazany", "Skazany na tortury, następnie darowano mu gardło na 30 plag."),
    ("Pańkowa", "Pańkowa", "Kraśnik", "Wdowa", 112, "Wzmiankowana", "U niej J. Grudzieńek oddał skradzione rzeczy."),
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz", 112, "Wzmiankowany", "U niego J. Grudzieńek oddał część rzeczy."),

    # #113
    ("Grudzieńek", "Jan", "Kraśnik", "Skazany", 113, "Skazany", "Skazany na 12 niedziel więzienia w Bramie Krakowskiej."),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Kuśnierz", 113, "Ojciec skazanego", "Zakaz trzymania syna w domu pod karą wygnania."),
    ("Janowa", "Zofia", "Kraśnik", "Wdowa / Paserka", 113, "Skazana zaocznie", "Skazana na infamię i wywołanie z miasta za paserstwo."),
    ("Oraśkowicowa", "Monika", "Kraśnik", "Wdowa", 113, "Aktorka / Pokrzywdzona", "Oskarżyła P. Muszkę o kradzież sukni, żupana i żyta.", "Orzechowicowa [?]"),
    ("Muszka", "Piotr", "Kraśnik (Przedmieście)", "Przedmieszczanin", 113, "Obwiniony", "Oskarżony o kradzież u M. Oraśkowicowej."),

    # #114
    ("Oraśkowicowa", "Monika", "Kraśnik", "Wdowa", 114, "Aktorka / Powódka", "Wstawiła się za P. Muszką (darowanie gardła).", "Orzechowicowa [?]"),
    ("Muszka", "Piotr", "Kraśnik (Przedmieście)", "Przedmieszczanin / Skazany", 114, "Skazany", "Skazany na 50 plag pod pręgierzem i 10 grzywien."),
    ("Wilczek", "Jan", "Kraśnik", "Aktor / Powód", 114, "Aktor / Powód", "Ugoda z G. Wolakiem pod vadium 10 grzywien."),
    ("Wolak", "Grzegorz", "Kraśnik", "Pozwany", 114, "Pozwany", "Przeprosił J. Wilczka z żoną."),
    ("Kochański", "Tomasz", "Kraśnik", "Aktor / Powód", 114, "Aktor / Powód", "Pozwał młynarza W. Łazińskiego o otwarcie furtki żołnierzom."),
    ("Łaziński", "Wojciech", "Kraśnik", "Młynarz", 114, "Pozwany", "Przysiągł i został uwolniony z pozwu T. Kochańskiego."),

    # #115
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 115, "Protestujący", "Protestacja przeciw D. Scrybowskiej o zelżenie i pobicie."),
    ("Scrybowska", "Dorota", "Kraśnik", "Małżonka G. Scrybowskiego", 115, "Pozwana w protestacji", "Oskarżona przez Żyda Feliksa.", "Bambina [?]"),
    ("Scrybowski", "Grzegorz", "Kraśnik", "Mieszkaniec Kraśnika", 115, "Małżonek", "Mąż Doroty Scrybowskiej."),
    ("Budzik", "Jan", "Kraśnik", "Aktor / Powód", 115, "Aktor / Powód", "Wyrok przeciw Z. Postrzygaczce na 14 złp."),
    ("Postrzygaczka", "Zuzanna", "Kraśnik", "Wdowa / Pozwana", 115, "Pozwana", "Nakazana zapłacić 14 złp J. Budzikowi."),
    ("Klecowa", "Krystyna", "Kraśnik", "Wdowa", 115, "Aktorka / Powódka", "Wyrok przeciw J. Sobolczykowi o zwrot krowy.", "Kleczowa [?]"),
    ("Sobolczyk", "Józef", "Kraśnik", "Pozwany", 115, "Pozwany", "Skazany na zwrot krowy K. Klecowej."),
    ("Dubielowic", "Michał", "Kraśnik", "Rajca kraśnicki", 115, "Aktor / Powód", "Ugoda z M. Skrzypkiem o 20 złp za wieprza."),
    ("Skrzypek", "Mateusz", "Kraśnik", "Pozwany", 115, "Pozwany", "Ugoda o 20 złp z M. Dubielowicem."),
    ("Kiliankowa", "Katarzyna", "Kraśnik", "Wdowa", 115, "Aktorka / Powódka", "Spór z Sz. Miedźwiedzkiem o 30 złp."),
    ("Miedźwiedzek", "Szymon", "Kraśnik", "Pozwany", 115, "Pozwany", "Pozwany o 30 złp za ćwierć roli."),
    ("Cukielka", "Maciej", "Kraśnik (Przedmieście)", "Przedmieszczanin", 115, "Aktor / Pokrzywdzony", "Skarga przeciw W. Głuszkowi o kradzież płótna i żywności."),
    ("Głuszek", "Wawrzyniec", "Rzeczyca", "Poddany z Rzeczycy", 115, "Obwiniony", "Oskarżony o kradzież u M. Cukielki."),

    # #116
    ("Głuszek", "Wawrzyniec", "Rzeczyca", "Poddany z Rzeczycy / Skazany", 116, "Skazany na szubienicę", "Przyznał się do wspólnictwa z Balajem; skazany na śmierć."),
    ("Szumna", "Wojciech", "Pasieka", "Poddany z Pasieki", 116, "Oskarżyciel", "Oskarżył W. Głuszka o kradzież krowy i klaczy podczas najazdu wołoskiego."),
    ("Bartoszek", "Wojciech", "Kraśnik", "Aktor / Powód", 116, "Aktor / Powód", "Proces o prawo bliskości do roli Grzebieniowskiej."),
    ("Wardęszka", "Jakub", "Kraśnik", "Pozwany", 116, "Pozwany", "Pozwany przez W. Bartoszka o rolę Grzebieniowską."),

    # #117
    ("Bartoszek", "Wojciech", "Kraśnik", "Aktor / Wykupujący", 117, "Wykupujący rolę", "Otrzymał prawo wykupu roli Grzebieniowskiej za 60 złp."),
    ("Wardęszka", "Jakub", "Kraśnik", "Pozwany", 117, "Pozwany", "Zobowiązany odsprzedać rolę W. Bartoszkowi."),
    ("Koniecpolski", "Stanisław", "Zamość / Koniecpol", "Starosta doliński", 117, "Wydawca komisji", "Z jego komisji sądzono spór spadkowy Bobów vs Blinów."),
    ("Zarzeczna", "Zofia", "Bobów", "Aktorka / Powódka", 117, "Aktorka / Powódka", "Spór spadkowy po córce Katarzynie z M. Łysiakiem."),
    ("Pawłowicz", "Wawrzyniec", "Bobów", "Aktor / Powód", 117, "Aktor / Powód", "Syn Zofii Zarzecznej; spór spadkowy z M. Łysiakiem."),
    ("Łysiak", "Maciej", "Blinów", "Pozwany", 117, "Pozwany", "Zięć Zofii Zarzecznej; wyrok o spadek po żonie Katarzynie."),
    ("Zarzeczna", "Katarzyna", "Bobów / Blinów", "Zmarła żona M. Łysiaka", 117, "Zmarła", "Po niej toczył się proces o garderobę i 20 złp."),

    # #118
    ("Troyczak", "Krzysztof", "Kraśnik", "Aktor / Powód", 118, "Aktor / Powód", "Wyrok przeciw G. Lesikowi o ćwierć roli."),
    ("Lesik", "Grzegorz", "Kraśnik", "Pozwany", 118, "Pozwany", "Nakaz zwrotu ćwierci roli K. Troyczakowi.", "Leśnik [?]"),
    ("Głuszek", "Wawrzyniec", "Rzeczyca", "Ułaskawiony / Skazany", 118, "Ułaskawiony od szubienicy", "Kara śmierci zamieniona na 60 plag, leżenie krzyżem i przysięgę."),
    ("Maj", "Jędrzej", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Maj", "Jakub", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Krocik", "Szymon", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Surmaczka", "Jakub", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Krocik", "Wawrzyniec", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Szost", "Stanisław", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Kostka", "Jędrzej", "Rzeczyca", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Kosień", "Jan", "Rzeczyca", "Wójt z Rzeczycy", 118, "Wójt / Rękojmia", "Poręczył za W. Głuszka."),
    ("Maruszek", "Marcin", "Pasieka", "Woźny z Pasieki", 118, "Woźny / Rękojmia", "Poręczył za W. Głuszka."),
    ("Krupka", "Piotr", "Pasieka", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Skała", "Wawrzyniec", "Pasieka", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),
    ("Sałabuga", "Stanisław", "Pasieka", "Gospodarz / Rękojmia", 118, "Rękojmia", "Poręczył za W. Głuszka."),

    # #119
    ("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Poborca akcyzy", 119, "Protestujący", "Protestował przeciw Żydowi Sz. Joskowi o bunt na targu."),
    ("Josko", "Szymon", "Blinów", "Żyd / Arendarz blinowski", 119, "Pozwany w protestacji", "Podburzał chłopów przeciw płaceniu akcyzy w Kraśniku."),
    ("Wróbel", "Wojciech", "Kraśnik", "Świadek", 119, "Świadek", "Zeznał o zwadzie między Sz. Joskiem a S. Nawrockim.", "Mikołajczyk [?]"),
    ("Judzielski", "Szymon", "Kraśnik", "Obywatel kraśnicki / Świadek", 119, "Świadek", "Potwierdził podburzanie chłopów przez Żyda."),
    ("Krawczyk", "Stanisław", "Kraśnik", "Świadek", 119, "Świadek", "Zeznał o zbiegowisku przeciw S. Nawrockiemu.", "Kacper [?]"),

    # #120
    ("Grudzień", "Bartłomiej", "Kraśnik", "Mieszczanin / Świadek", 120, "Świadek", "Zeznał o odradzaniu akcyzy przez Żyda Sz. Joska."),
    ("Dzięcioł", "Marcin", "Opoka", "Wójt z Opoki", 120, "Świadek", "Zeznał o słowach Sz. Joska i uderzeniu go laską przez Nawrockiego.", "Dziurdzel [?]"),
    ("Piech", "Wincenty", "Opoka", "Gospodarz z Opoki / Świadek", 120, "Świadek", "Potwierdził zeznanie wójta z Opoki.", "Piec [?]"),
    ("Kowalik", "Marcin", "Kraśnik", "Woźny przysięgły", 120, "Świadek", "Zeznał o rozmowie M. Skowronka z Żydem Joskiem."),
    ("Skowronek", "Matyjasz", "Rzeczyca", "Wzmiankowany", 120, "Wzmiankowany", "Rozmawiał z Żydem Joskiem o akcyzę."),
    ("Obrzowski", "Matyjasz", "Kraśnik", "Pozwany w protestacji", 120, "Pozwany w protestacji", "Objęty protestacją S. Nawrockiego."),

    # #121
    ("Josko", "Szymon", "Blinów", "Żyd / Arendarz blinowski", 121, "Protestujący", "Kontraprotestacja przeciw S. Nawrockiemu o pobicie laską.", "Joszek [?]"),
    ("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Poborca akcyzy", 121, "Pozwany w protestacji", "Uderzył Żyda Sz. Joska laską na targu."),
    ("Kociuba", "Matysz", "Kraśnik", "Sprzedający konia", 121, "Wzmiankowany", "Targował konia z Żydem Joskiem.", "Kocuba [?]"),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 121, "Ławnik / Obducent", "Obdukcja sinego znaku na ręce Żyda Joska."),
    ("Szymura", "Jan", "Kraśnik", "Ławnik przysięgły", 121, "Ławnik / Obducent", "Obdukcja Żyda Joska."),
    ("Skoczek", "Maciej", "Rzeczyca", "Świadek", 121, "Świadek", "Zeznał o uderzeniu Żyda Joska przez Nawrockiego."),
    ("Strzemiecki", "Maciej", "Rudnik Mały", "Świadek", 121, "Świadek", "Zeznał o zatargu przy sprzedaży jęczmienia.", "Strzelecki [?]"),
    ("Kufira", "Stanisław", "Chrzanów", "Świadek", 121, "Świadek", "Widział ucieczkę Żyda do domu Wójta."),

    # #122
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 122, "Protestujący", "Protestacja przeciw M. Kępce o zdeptanie 24 zagonów pszenicy.", "Chrzanowski [?]"),
    ("Kępka", "Maciej", "Łomna", "Poddany z Łomny", 122, "Pozwany w protestacji", "Przejechał wozem przez pole pszenicy J. Chrzelewskiego."),
    ("Nawrocki", "Stanisław", "Kraśnik", "Właściciel pola", 122, "Wzmiankowany", "Od niego J. Chrzelewski trzymał pole w arendzie."),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 122, "Ławnik / Wizjator", "Wizja lokalna zdeptanych 24 zagonów zboża."),
    ("Szymura", "Jan", "Kraśnik", "Ławnik przysięgły", 122, "Ławnik / Wizjator", "Wizja lokalna szkody w zbożu."),
    ("Janaszkowic", "Ubald", "Kraśnik", "Wójt kraśnicki", 122, "Wójt zlecający wizję", "Zlecił wizję szkody J. Chrzelewskiego."),
    ("Balusik", "Michał", "Kraśnik", "Mieszczanin / Świadek wizji", 122, "Świadek wizji", "Obecny przy szacowaniu 30 kop szkody."),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 122, "Świadek wizji", "Obecny przy wizji szkody."),
    ("Młynarczek", "Jakub", "Kraśnik", "Świadek wizji", 122, "Świadek wizji", "Obecny przy szacowaniu szkody."),
    ("Rymarzek", "Marcin", "Kraśnik", "Świadek wizji", 122, "Świadek wizji", "Obecny przy szacowaniu szkody."),
    ("Karbek", "Walenty", "Kraśnik", "Świadek wizji", 122, "Świadek wizji", "Obecny przy szacowaniu szkody."),

    # #123
    ("Surmacz", "Matyjasz", "Kraśnik", "Współprzysięgły", 123, "Świadek", "Wzmiankowany w zapisce przysięgi."),
    ("Ćwikiełka", "Matyjasz", "Kraśnik", "Współprzysięgły", 123, "Świadek", "Wzmiankowany w zapisce przysięgi."),
    ("Dubielowic", "Michał", "Kraśnik", "Prowizor Bractwa Różańcowego", 123, "Aktor / Powód", "Pozwy bractwa różańcowego przeciw dłużnikom."),
    ("Wiązkowic", "Szymon", "Kraśnik", "Prowizor Bractwa Różańcowego", 123, "Aktor / Powód", "Pozwy bractwa różańcowego przeciw dłużnikom."),
    ("Zaziębło", "Wojciech", "Kraśnik", "Kontumax", 123, "Kontumax", "Pozwany przez prowizorów bractwa różańcowego."),
    ("Macał", "Andrzej", "Kraśnik", "Kontumax", 123, "Kontumax", "Pozwany przez prowizorów bractwa różańcowego."),
    ("Karbek", "Walenty", "Kraśnik", "Kontumax", 123, "Kontumax", "Pozwany przez prowizorów bractwa różańcowego."),
    ("Kresowski", "Jan", "Kraśnik", "Bedel przysięgły", 123, "Bedel sądowy", "Relacja z pozwów bractwa różańcowego."),
    ("Musza", "Dawid", "Kraśnik", "Żyd kraśnicki", 123, "Aktor / Wierzyciel", "Spór z Szypłową i taksa kożuszka (14 złp 11 gr)."),
    ("Szypłowa", "Szypłowa", "Kraśnik", "Miecznikowa / Pozwana", 123, "Pozwana", "Dylacja w sporze z Żydem D. Muszą.", "Szypulowa [?]"),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 123, "Taksator", "Oszacował kożuszek na 14 złp 11 gr."),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 123, "Taksator", "Oszacował kożuszek na 14 złp 11 gr."),

    # #124
    ("Stolarz", "Kazimierz", "Kraśnik", "Aktor / Powód", 124, "Aktor / Powód", "Spór spadkowy z żoną Ewą przeciw A. Tokarce."),
    ("Stolarzowa", "Ewa", "Kraśnik", "Małżonka K. Stolarza", 124, "Aktorka / Powódka", "Spór spadkowy przeciw A. Tokarce."),
    ("Tokarka", "Anna", "Kraśnik", "Wdowa / Pozwana", 124, "Pozwana", "Spór spadkowy ze Stolarzami."),
    ("Karemowski", "Ignacy", "Kraśnik", "Proboszcz konwentu kraśnickiego", 124, "Zlecający taksę", "Na jego instancję oszacowano chałupę W. Butki.", "Karczewski [?]"),
    ("Janaszkowic", "Ubald", "Kraśnik", "Wójt kraśnicki", 124, "Wójt / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Kurewic", "Wojciech", "Kraśnik", "Rajca kraśnicki", 124, "Rajca / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Czarowicz", "Paweł", "Kraśnik", "Burmistrz kraśnicki", 124, "Burmistrz / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 124, "Ławnik / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik przysięgły", 124, "Ławnik / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Szymura", "Jan", "Kraśnik", "Ławnik przysięgły", 124, "Ławnik / Taksator", "Obecny przy taksie chałupy W. Butki."),
    ("Kondupek", "Jan", "Kraśnik", "Cieśla / Taksator", 124, "Cieśla / Taksator", "Oszacował chałupę W. Butki na 70 złp."),
    ("Badubek", "Jan", "Kraśnik", "Cieśla / Taksator", 124, "Cieśla / Taksator", "Oszacował chałupę W. Butki na 70 złp.", "Poddubek [?]"),
    ("Butka", "Wojciech", "Kraśnik", "Właściciel chałupy", 124, "Właściciel taksowanej chałupy", "Jego chałupę oszacowano na 70 złp."),

    # #125
    ("Grudzieńek", "Jan", "Kraśnik", "Obwiniony", 125, "Obwiniony", "Pierwotne oskarżenie o kradzież u Z. Kołodziejczykowej i Pańkowej."),
    ("Kołodziejczykowa", "Zofia", "Kraśnik", "Wdowa / Pokrzywdzona", 125, "Aktorka / Pokrzywdzona", "Skarga o kradzież 2 czerwonych złotych i srebra."),
    ("Fox", "Grzegorz", "Kraśnik", "Opiekun", 125, "Opiekun", "Opiekun wdowy Z. Kołodziejczykowej."),
    ("Dubielowic", "Michał", "Kraśnik", "Opiekun", 125, "Opiekun", "Opiekun wdowy Z. Kołodziejczykowej."),
    ("Pańkowa", "Pańkowa", "Kraśnik", "Wdowa / Pokrzywdzona", 125, "Aktorka / Pokrzywdzona", "Skarga o kradzież 20 złp ze skrzyni.")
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

with open("gen_data_j21_part5.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part5.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
