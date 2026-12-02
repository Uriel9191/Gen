import csv
import json

with open("gen_data_j24_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}

def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        merged_vars = list(dict.fromkeys(existing_vars + new_vars))
        p["wariant_nazwiska"] = ", ".join(merged_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w_item in wystapienia_nowe:
            if not any(ew["skan"] == w_item["skan"] and ew["rola"] == w_item["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w_item)
            existing_skans.add(w_item["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w_item["rok"]) for w_item in p["wystapienia"] if str(w_item["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        min_rok = years[0] if years else 1757
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant,
            "skany_list": skany_list,
            "skany_roboczo": skany_roboczo,
            "min_rok": min_rok,
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
        }
        gen_data.append(rec)
        by_key[key] = rec

def w(skan, rok, zapis, rola, ctx):
    return {"skan": skan, "rok": str(rok), "zapis_oryginalny": zapis, "rola": rola, "kwota_ctx": ctx}

entries = [
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt kraśnicki i pisarz przysięgły (1757)", [
        w(76, 1757, "Woyt Kraśnicki [Michał Krzywicki]", "Wójt / Manifestujący", "Kłótnia z Chrzanowskim i Kańkiewiczem"),
        w(77, 1757, "Sławetny Michał Krzywicki Woyt Kraśnicki", "Wójt / Manifestujący", "Spór z burmistrzem Kruszowskim"),
        w(78, 1757, "Michael Ignat[ius] Krzywicki Advocatus et Not[arius] Jurat[us]", "Wójt / Pisarz", "Zapis opieki Kempów"),
        w(97, 1757, "Michael Ignat: Krzywicki advocatus et not: jurat cras:", "Wójt / Pisarz", "Ugoda i zapis Marianny Zdunikowej")
    ]),
    ("Szymon", "Kańkiewicz", "Stankiewicz?", "Kraśnik", "Burmistrz kraśnicki (1757)", [
        w(76, 1757, "Szymon Kańkiewicz", "Pozwany / Burmistrz", "Dokończenie manifestacji wójta")
    ]),
    ("[NN]", "Chrzanowski", "", "Kraśnik", "Szlachcic / posesor w zatargu z wójtem kraśnickim i w sprawie o Litara (1757)", [
        w(76, 1757, "P. Chrzanowski", "Sprawca zajścia", "Próba pobicia wójta"),
        w(91, 1757, "P. Chrzanowski", "Świadek zajścia", "Zbicie Litara przez Barankiewicza")
    ]),
    ("Berek", "[Starszy Kahalny]", "", "Kraśnik (kahał)", "Starszy kahalny kraśnicki powstrzymujący P. Chrzanowskiego przed pobiciem wójta (1757)", [
        w(76, 1757, "Berek Starszy Kahalny", "Świadek / Rozjemca", "Interwencja przy kłótni z wójtem")
    ]),
    ("Jakub", "Kubicki", "", "Kraśnik", "Mieszczanin manifestujący przeciw Grzegorzowi Gozdzykowi o uwięzienie (1757)", [
        w(77, 1757, "Uczciwy Jakub Kubicki", "Manifestujący", "Skarga o bezprawne pozwanie do dworu")
    ]),
    ("Grzegorz", "Gozdzyk", "Gozdzykowski?", "Kraśnik", "Mieszczanin oskarżony o oddanie Jakuba Kubickiego do jurysdykcji dworskiej (1757)", [
        w(77, 1757, "Grzegorz Gozdzyk [Gozdzykowski?]", "Pozwany / Oskarżony", "Manifestacja Kubickiego")
    ]),
    ("Łukasz", "Kruszowski", "", "Kraśnik", "Burmistrz, prezydent i ławnik kraśnicki (1757)", [
        w(77, 1757, "Sławetny Łukasz Kruszowski Burmistrz Kraśnicki", "Burmistrz / Oskarżony", "Manifestacja wójta")
    ]),
    ("Honorata", "Pilaszkiewiczowa", "", "Kraśnik", "Mieszczka składająca zeznanie w sprawie tarnogrodzkiej (1757)", [
        w(78, 1757, "Sławetna Honorata Pilaszkiewiczowa", "Zeznająca", "Sprawa worków Baltazara Nowaka")
    ]),
    ("Baltazar", "Nowak", "", "Tarnogród", "Rymarz z Tarnogrodu w sprawie o złożone worki (1757)", [
        w(78, 1757, "Baltazar Nowak rymarz z Tarnogrodu", "Strona sprawy", "Zeznanie Honoraty Pilaszkiewiczowej")
    ]),
    ("Andrzej", "Kempa", "", "Kraśnik", "Młody opiekun małoletniego brata Mikołaja Kempy (1757)", [
        w(78, 1757, "Młody Andrzey Kempa (+)", "Opiekun", "Objęcie opieki nad bratem")
    ]),
    ("Mikołaj", "Kempa", "", "Kraśnik", "Małoletni podopieczny brata Andrzeja Kempy (1757)", [
        w(78, 1757, "Mikołay Kempa", "Podopieczny", "Zapis opieki")
    ]),
    ("Antoni", "Kawecki", "", "Kraśnik", "Świadek zapisu opieki Andrzeja Kempy (1757)", [
        w(78, 1757, "Antoni Kawecki (+)", "Świadek", "Zapis opieki Kempów")
    ]),
    ("Tomasz", "Młynarczyk", "", "Kraśnik", "Świadek zapisu opieki Andrzeja Kempy (1757)", [
        w(78, 1757, "Tomasz Młynarczyk (+)", "Świadek", "Zapis opieki Kempów")
    ]),
    ("Antoni", "Wierzbicki", "", "Kraśnik (okolice)", "Szlachetny powód w sprawie przeciw Adamowi Szydłowi o fuzję (1757)", [
        w(79, 1757, "Szlachetny Antoni Wierzbicki", "Powód", "Fuzja za 24 złp"),
        w(80, 1757, "Antoni Wierzbicki", "Powód", "Dekret zasądzający 24 złp i 4 grzywny")
    ]),
    ("Adam", "Szydło", "", "Kraśnik", "Pozwany o zatrzymaną do renowacji fuzję wartości 24 złp (1757)", [
        w(79, 1757, "Uczciwy Adam Szydło", "Pozwany", "Sprawa o fuzję"),
        w(80, 1757, "Adam Szydło", "Pozwany", "Nakaz zwrotu 24 złp i kar")
    ]),
    ("Józef", "Pyszka", "Gyszka?", "Kraśnik (przedmieście)", "Przedmieszczanin kraśnicki w sporach o pszczoły, choinę i bójkę chłopów w Rzeczycy (1757)", [
        w(80, 1757, "Uczciwy Jozef Gyszka [Pyszka?]", "Powód", "Spory z Wilczyńskim i Włodkiem"),
        w(81, 1757, "Jozef Gyszka [Pyszka?]", "Powód", "Apelacja Włodka do Trybunału"),
        w(85, 1757, "Jozef Pyszka [Gyszka?]", "Oskarżony", "Manifestacja Wilczyńskiego o roje"),
        w(87, 1757, "Honestus Josephus Gyszka [Pyszka?]", "Powód", "Inkwizycja vs Kottong i Zdybł (1 zł 20 gr)")
    ]),
    ("Antoni", "Wilczyński", "", "Kraśnik", "Mieszczanin w sporze z Józefem Pyszką [Gyszką?] o roje pszczół (1757)", [
        w(80, 1757, "Uczciwy Antoni Wilczyński", "Pozwany", "Sprawa o pszczoły"),
        w(85, 1757, "Uczciwy Antoni Wilczyński", "Manifestujący", "Manifestacja o roje pszczół")
    ]),
    ("Maciej", "Włodek", "", "Kraśnik", "Pozwany przez Józefa Gyszkę o posądzenie o kradzież choiny; apelujący do Trybunału Zamojskiego (1757)", [
        w(80, 1757, "Maciey Włodek", "Pozwany", "Posądzenie o kradzież choiny"),
        w(81, 1757, "Maciey Włodek", "Pozwany / Apelujący", "Apelacja do Trybunału Zamojskiego")
    ]),
    ("Marcin", "Rochek", "Pochek?", "Kraśnik", "Powód w sprawie przeciw Walentemu Kochaniowi o zatrzymany pług (1757)", [
        w(81, 1757, "Uczciwy Marcin Rochek [lub Pochek?]", "Powód", "Sprawa o pług")
    ]),
    ("Walenty", "Kochań", "Kochan?", "Kraśnik", "Pozwany o zatrzymany pług Marcina Rochka (1757)", [
        w(81, 1757, "Walenty Kochań [lub Kochan?]", "Pozwany", "Nakaz oddania pługa")
    ]),
    ("Jan", "Piestawski", "Pielawski?, Postawski?", "Kraśnik", "Sławetny w sporze granicznym z Antonim Karwockim i świadek w sprawie Krutkiewicza (1757)", [
        w(81, 1757, "Sławetny Jan Piestawski [Pielawski?]", "Strona sporu", "Sprawa o kopce z Karwockim"),
        w(90, 1757, "Famatus Joannes Piestawski [lub Pielawski?]", "Świadek", "Inkwizycja Krutkiewicza (garbarnia)")
    ]),
    ("Antoni", "Karwocki", "Karwecki?", "Kraśnik (okolice)", "Urodzony w sprawie o kopce graniczne z Janem Piestawskim (1757)", [
        w(81, 1757, "Urodzony Antoni Karwocki [Karwecki?]", "Strona sporu", "Sprawa o kopce graniczne")
    ]),
    ("Walenty", "Jorgiel", "", "Kraśnik", "Powód w sprawie przeciw Krzysztofowi Pilaszkiewiczowi (1757)", [
        w(81, 1757, "Uczciwy Walenty Jorgiel", "Powód", "Początek sprawy"),
        w(82, 1757, "Walenty Jorgiel", "Powód", "Dylacja sprawy")
    ]),
    ("Krzysztof", "Pilaszkiewicz", "", "Kraśnik", "Pozwany przez Walentego Jorgiela (1757)", [
        w(81, 1757, "Krzysztof Pilaszkiewicz", "Pozwany", "Początek sprawy"),
        w(82, 1757, "Krzysztof Pilaszkiewicz", "Pozwany", "Dylacja sprawy")
    ]),
    ("Walenty", "Kachar", "Kaczar?", "Kraśnik", "Mieszczanin manifestujący przeciw szwagrowi Marcinowi Morelowi o wyzwiska (1757)", [
        w(82, 1757, "Uczciwy Walenty Kachar [lub Kaczar?]", "Manifestujący", "Spór ze szwagrem Morelem")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Mieszczanin w sporze ze szwagrem Walentym Kacharem oraz z Janem Lubartowskim o mięso (1757)", [
        w(82, 1757, "Marcin Morel", "Pozwany / Szwagier", "Manifestacja Kachara o wyzwiska"),
        w(94, 1757, "Famatus Martinus Morel", "Pozwany", "Inkwizycja Jana Lubartowskiego o mięso")
    ]),
    ("Andrzej", "Szałkowski", "Szatkowski?", "Kraśnik (przedmieście)", "Przedmieszczanin kraśnicki żądający wizji na ćwierci Wardężyńskiej po wykopaniu drzewek (1757)", [
        w(82, 1757, "Uczciwy Andrzey Szałkowski [lub Szatkowski?]", "Wnioskodawca wizji", "Ćwierć Wardężyńska"),
        w(83, 1757, "Andrzey Szałkowski [Szatkowski?]", "Poszkodowany", "Wykopane świstki alias drzewina rodząca")
    ]),
    ("Wawrzyniec", "Szakowik", "Szakowicz?, Szakownik?", "Kraśnik (przedmieście)", "Przedmieszczanin oskarżony o wykopanie drzewek owocowych z gruntu Szałkowskiego (1757)", [
        w(83, 1757, "Wawrzyniec Szakowik [lub Szakowicz / Szakownik?]", "Sprawca szkody", "Wizja na ćwierci Wardężyńskiej")
    ]),
    ("Szymon", "Kruszowski", "Kruczkowski?", "Kraśnik", "Ławnik kraśnicki w sprawach przeciw Dudkowi, Grymuzie i o Litara (1757)", [
        w(83, 1757, "Sławetny Szymon Kruszowski Ławnik", "Ławnik / Powód", "Sprawa przeciw Dudkowi i Grymuzie"),
        w(91, 1757, "Pan Szymon Kruszowski", "Wspomniany", "Sprawa o Litara")
    ]),
    ("Antoni", "Dudek", "Dudko?", "Kraśnik", "Pozwany przez ławnika Szymona Kruszowskiego (1757)", [
        w(83, 1757, "Antoni Dudek [lub Dudko?]", "Pozwany", "Sprawa Szymona Kruszowskiego")
    ]),
    ("Michał", "Grymuza", "", "Kraśnik", "Pozwany przez ławnika Szymona Kruszowskiego (1757)", [
        w(83, 1757, "Michał Grymuza", "Pozwany", "Sprawa Szymona Kruszowskiego")
    ]),
    ("Jędrzej", "Rządek", "Rządko?", "Kraśnik", "Powód w sprawie przeciw Wawrzyńcowi Staremu Bratowi (1757)", [
        w(83, 1757, "Uczciwy Jędrzey Rządek [lub Rządki?]", "Powód", "Sprawa przeciw Staremu Bratowi")
    ]),
    ("Wawrzyniec", "Stary Brat", "", "Kraśnik", "Mieszczanin w sprawach z Jędrzejem Rządkiem, szwagrem Tokarzem (30 złp) i ojczymem Nowakiem (1757)", [
        w(83, 1757, "Wawrzyniec Stary Brat", "Pozwany", "Sprawa Rządka"),
        w(84, 1757, "Uczciwy Wawrzyniec Stary Brat", "Powód", "Dług 30 złp u Tokarza i sukcesja u Nowaka")
    ]),
    ("Wawrzyniec", "Tokarz", "", "Kraśnik", "Szwagier Wawrzyńca Starego Brata pozwany o resztę z 30 złp długu (1757)", [
        w(84, 1757, "Wawrzyniec Tokarz", "Pozwany / Szwagier", "Dług 30 złp (28 złp oddane, 2 złp reszty)")
    ]),
    ("Marianna", "Gozdzykowa", "Józefowa Gozdzykowa", "Kraśnik", "Uczciwa powódka w sprawie sądowej (1757)", [
        w(84, 1757, "Uczciwa Marianna zwana Jozefową Gozdzykową", "Powódka", "Wpis sądowy z X 1757")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik", "Ojczym Wawrzyńca Starego Brata pozwany o sukcesję po matce i żonie (1757)", [
        w(84, 1757, "Mikołay Nowak", "Pozwany / Ojczym", "Sprawa o sukcesję")
    ]),
    ("Matusz", "Chomentowski", "", "Kraśnik (przechodni)", "Podróżny przechodzący przez Kraśnik z pobitą żoną Rozalią (1757)", [
        w(85, 1757, "Uczciwy Matusz Chomentowski", "Zgłaszający obdukcję", "Obdukcja pobitej żony Rozalii"),
        w(86, 1757, "Matusz Chomentowski", "Małżonek poszkodowanej", "Dokończenie obdukcji")
    ]),
    ("Rozalia", "Chomentowska", "", "Kraśnik (przechodnia)", "Żona Matusza Chomentowskiego pobita przez Antoniego Dutkowskiego (1757)", [
        w(85, 1757, "Rozalia de nomine Chomentowska", "Poszkodowana", "Okazanie ran i siniaków"),
        w(86, 1757, "Rozalia Chomentowska", "Poszkodowana", "Zdrapania, deptanie nogami, spódnica w błocie")
    ]),
    ("Antoni", "Dutkowski", "", "Kraśnik", "Oskarżony o pobicie i podeptanie Rozalii Chomentowskiej (1757)", [
        w(86, 1757, "uciwy Antoni Dutkowski", "Oskarżony", "Obdukcja Rozalii Chomentowskiej")
    ]),
    ("Antoni", "Kottong", "Kotton?", "Kraśnik", "Mieszkaniec Kraśnika pozwany przez Józefa Gyszkę w inkwizycji z Rzeczycy (1757)", [
        w(87, 1757, "Honestus Antonius Kottong [Kotton?]", "Pozwany", "Inkwizycja z 15 XI 1757")
    ]),
    ("Antoni", "Zdybł", "Zdybeł?", "Kraśnik", "Mieszkaniec Kraśnika pozwany przez Józefa Gyszkę w inkwizycji z Rzeczycy (1757)", [
        w(87, 1757, "Honestus Antonius Zdybł [Zdybeł?]", "Pozwany", "Inkwizycja z 15 XI 1757")
    ]),
    ("Antoni", "Kot", "", "Dobra Opata Koprzywnickiego", "Pracowity poddany Opata Koprzywnickiego zeznający w Rzeczycy o zapłacie 1 zł 20 gr i bójce chłopów (1757)", [
        w(87, 1757, "Laboriosus Antonius Kot Abbatis Koprzyw. subditi", "Świadek", "Zeznanie pod przysięgą (1 zł 20 gr)")
    ]),
    ("Herszek", "Dawidowicz", "", "Kraśnik (kahał)", "Żyd kraśnicki zakładający areszt na rzeczy swoje i żony (1757)", [
        w(87, 1757, "Herszek Dawidowicz", "Aresztujący", "Areszt rzeczy do decyzji urzędu")
    ]),
    ("Leyzor", "[Starozakonny]", "", "Kraśnik (kahał)", "Żyd kraśnicki, u którego złożono część aresztowanych rzeczy Herszka Dawidowicza (1757)", [
        w(87, 1757, "Starozakonny Leyzor", "Przechowawca rzeczy", "Areszt Herszka Dawidowicza")
    ]),
    ("Franciszek", "Pilaszkiewicz", "", "Kraśnik", "Mieszczanin manifestujący przeciw Adamowi Zadce o pobicie jego i żony (1757)", [
        w(88, 1757, "uciwy Franciszek Pilaszkiewicz", "Manifestujący", "Pobicie w gębe i popchnięcie żony")
    ]),
    ("Adam", "Zadka", "Zadet?, Mar...?", "Kraśnik", "Mieszczanin oskarżony przez Franciszka Pilaszkiewicza o pobicie oraz świadek ugody (1757)", [
        w(88, 1757, "Adam Zadka [P. Adamowi Mar...?]", "Oskarżony", "Manifestacja Franciszka Pilaszkiewicza"),
        w(97, 1757, "Adam Zadet [Zadka?]", "Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Łukasz", "Fathas", "Falhas?", "Kraśnik", "Mieszczanin odkładający sprawę z Wojciechem Ćwiekiem do Nawrócenia św. Pawła (1757)", [
        w(88, 1757, "Uciwy Łukasz Fathas [lub Falhas?]", "Strona sprawy", "Prolongacja z Wojciechem Ćwiekiem")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Mieszczanin w sprawach z Łukaszem Fathasem oraz o pobicie Bartłomieja Kilianka (1757)", [
        w(88, 1757, "Woyciech Ćwiek", "Strona sprawy", "Prolongacja Fathasa"),
        w(93, 1757, "Adalbertus Ćwiek / Woyciech Ćwiek", "Pozwany", "Sprawa pobicia Bartłomieja Kilianka")
    ]),
    ("Grzegorz", "Jardak", "", "Kraśnik (przedmieście)", "Przedmieszczanin w sporze z Matyaszem Deikiem (o uderzenie o kramnicę), świadek w sprawie Kilianka i oskarżony przez Matyasza Tokarczyka (1757)", [
        w(89, 1757, "Honestus Gregorius Jardak", "Powód", "Inkwizycja przeciw Deikowi"),
        w(93, 1757, "Gregorius Jardak", "Świadek", "Inkwizycja Jasiona i Ćwieka"),
        w(97, 1757, "Uciwy Grzegorz Jardak Przed: Kras:", "Manifestujący", "Napaść Deika w dzień spowiedzi"),
        w(98, 1757, "Grzegorz Jardak", "Manifestujący", "Groźba zabicia i 100 talarów"),
        w(100, 1757, "Grzegorz Jardak młodzian", "Oskarżony", "Manifestacja Matyasza Tokarczyka")
    ]),
    ("Matyasz", "Deik", "", "Kraśnik (przedmieście)", "Przedmieszczanin oskarżony przez Grzegorza Jardaka o napaść, uderzenie o kramnicę i groźby (1757)", [
        w(89, 1757, "Honestus Matias Deik", "Pozwany", "Inkwizycja Jardaka"),
        w(97, 1757, "uciwy Matyasz Deik Przed: Kras:", "Pozwany", "Manifestacja Jardaka"),
        w(98, 1757, "Matyasz Deik", "Pozwany", "Groźba zabicia za 100 talarów")
    ]),
    ("Sebastian", "Korak", "", "Kraśnik", "Mieszczanin zeznający jako świadek w sprawie Jardaka przeciw Deikowi (1757)", [
        w(89, 1757, "Testis Honestus Sebestianus Korak", "Świadek", "Inkwizycja Jardak vs Deik")
    ]),
    ("Franciszek", "Sowiński", "", "Kraśnik", "Urodzony towarzysz kunsztu malarskiego u mistrza Dereżowskiego w sporze z szewcem Nowackim i Młynarskim (1757)", [
        w(89, 1757, "Generosus Franciscus Sowinski artis Litteralis Pictoris Famulus", "Powód", "Inkwizycja przeciw Nowackiemu i Młynarskiemu"),
        w(98, 1757, "Urodzony Franciszek Sowinski kunsztu malarskiego towarzysz", "Manifestujący", "Manifestacja przeciw mistrzowi szewskiemu Nowackiemu")
    ]),
    ("Józef", "Dereżowski", "", "Kraśnik", "Urodzony mistrz malarski (Pictoris magister), pryncypał Franciszka Sowińskiego (1757)", [
        w(89, 1757, "Generosus Josephus Dereżowski Pictoris magister", "Mistrz malarski", "Inkwizycja Sowińskiego"),
        w(98, 1757, "urodzony Dereżowski", "Mistrz malarski", "Manifestacja Sowińskiego")
    ]),
    ("Dominik", "Frankiewicz", "", "Kraśnik", "Urodzony świadek zajścia przed cmentarzem w sprawie malarza Sowińskiego (1757)", [
        w(89, 1757, "Testis Generosus Dominicus Frankiewicz", "Świadek", "Zajście z Pawłem Kaźmierzem Młynarskim")
    ]),
    ("Paweł Kaźmierz", "Młynarski", "", "Kraśnik", "Uczestnik zajścia przed cmentarzem przeciw malarzowi Franciszkowi Sowińskiemu (1757)", [
        w(89, 1757, "Paweł Kaźmierz Młynarski", "Sprawca zajścia", "Wyzwiska i chwycenie za ramię")
    ]),
    ("Szymon", "Kostrzewski", "", "Kraśnik", "Uczeń malarski u mistrza Dereżowskiego zeznający o zatargu Sowińskiego z Nowackim (1757)", [
        w(89, 1757, "Szymon Kostrzewski", "Świadek / Uczeń malarski", "Zeznanie o bójce na cmentarzu"),
        w(90, 1757, "Szymon Kostrzewski", "Świadek", "Wypowiedź Nowackiego w kościele")
    ]),
    ("[NN]", "Nowacki", "", "Kraśnik", "Mistrz kunsztu szewskiego w zatargu z malarzem Franciszkiem Sowińskim (1757)", [
        w(89, 1757, "Nowacki", "Uczestnik bójki", "Wyzwiska o kradzież farby"),
        w(98, 1757, "Uciwy Nowacki kunsztu szewskiego magister", "Pozwany", "Manifestacja Franciszka Sowińskiego")
    ]),
    ("Wawrzyniec", "Krutkiewicz", "", "Kraśnik (lub okolice)", "Powód w inkwizycji o pchnięcie w garbarni i o sito (1757)", [
        w(90, 1757, "Honestus Laurentius Krutkiewicz Incola Frichoviensis [lub Krichoviensis?]", "Powód", "Inkwizycja z 15 XI 1757")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Ławnik i mieszczanin oskarżony o pchnięcie Krutkiewicza, pobicie Litara i ugodę (1757)", [
        w(90, 1757, "Franc: Barankiewicz", "Sprawca zajścia", "Popchnięcie Krutkiewicza ku bramie"),
        w(91, 1757, "Franciszek Barankiewicz", "Sprawca zajścia", "Pobicie Litara przed Chrzanowskim")
    ]),
    ("Wojciech", "Potokowicz", "Potokowicki?", "Kraśnik", "Sławetny świadek w sprawach Krutkiewicza (o sito) oraz Pilaszkiewicza vs Młynarski (1757)", [
        w(90, 1757, "Famatus Adalbertus Potokowicz", "Świadek", "Sprawa sita u Krutkiewicza"),
        w(94, 1757, "Famatus Adalbertus Potokowicz", "Świadek", "Inkwizycja Pilaszkiewicz vs Młynarski")
    ]),
    ("Szymon", "Leszowski", "Lesowski?", "Kraśnik", "Sławetny świadek w sprawie o Litara na targu (1757)", [
        w(90, 1757, "Famatus Simon Leszowski [lub Lesowski?]", "Świadek", "Inkwizycja z 15 XI 1757"),
        w(91, 1757, "Szymon Leszowski [Lesowski?]", "Świadek", "Deklaracja zapłaty podatku za Litara")
    ]),
    ("Jan", "Aydarski", "", "Kraśnik", "Wspomniany w zeznaniu Szymona Leszowskiego na targu (1757)", [
        w(90, 1757, "Jan Aydarski [?]", "Wspomniany", "Zajście na targu")
    ]),
    ("Tomasz", "Bednarz", "", "Kraśnik", "Mieszczanin ciągnący Litara do miasta wraz z Franciszkiem Barankiewiczem (1757)", [
        w(91, 1757, "Tomasz Bednarz", "Uczestnik zajścia", "Zaciągnięcie Litara do miasta")
    ]),
    ("[NN]", "Litar", "", "Kraśnik (okolice)", "Pobity przed P. Chrzanowskim i zaciągnięty do miasta o podatek (1757)", [
        w(91, 1757, "Litar", "Poszkodowany", "Pobicie przez Barankiewicza")
    ]),
    ("Adam", "Posuniak", "", "Kraśnik (okolice)", "Powód w inkwizycji przeciw najściu Łopaty z Rzeczycy (1757)", [
        w(91, 1757, "Honestus Adamus Posuniak", "Powód", "Inkwizycja z 17 XI 1757"),
        w(92, 1757, "Adam Posuniak", "Powód", "Uniewinnienie w zeznaniu Czubakowej")
    ]),
    ("Marianna", "Czubakowa", "", "Żółkiewka [Zolbenia?]", "Pracowita zeznająca w sprawie Adama Posuniaka i poddanego Łopaty z Rzeczycy (1757)", [
        w(91, 1757, "Laboriosa Marianna Czubakowa de villa Zolbenia [Żółkiewka?]", "Świadek", "Najście Łopaty na dom Posuniaka"),
        w(92, 1757, "Marianna Czubakowa", "Świadek", "Rozmowa z Łopatą na mieście")
    ]),
    ("[NN]", "Łopata", "", "Rzeczyca", "Poddany Skarbnika Suchodolskiego z Rzeczycy grożący Matuszowi Porombacie (1757)", [
        w(91, 1757, "Łopata poddany Skarbnika Suchodolskiego z Rzeczycy", "Sprawca najścia", "Groźby wobec Porombaty"),
        w(92, 1757, "Łopata", "Sprawca", "Dokończenie zeznania Czubakowej")
    ]),
    ("[NN]", "Suchodolski", "", "Rzeczyca", "Skarbnik, pan poddanego Łopaty z Rzeczycy (1757)", [
        w(91, 1757, "W. J. M. Pan Skarbnik Suchodolski", "Pan gruntowy", "Poddany Łopata z Rzeczycy")
    ]),
    ("Matusz", "Porombata", "", "Kraśnik (okolice)", "Poddany zagrożony przez Łopatę w domu Adama Posuniaka (1757)", [
        w(91, 1757, "Matusz Porombata", "Zagrożony", "Najście Łopaty"),
        w(92, 1757, "Matusz Porombata", "Zagrożony", "Zeznanie Czubakowej")
    ]),
    ("[NN]", "Augustynowa", "", "Kraśnik", "Mieszczka okazująca rany na głowie, twarzy i ciele po pobiciu przez Stanisława Wajucha (1757)", [
        w(92, 1757, "Augustynowa", "Poszkodowana", "Obdukcja ran")
    ]),
    ("Stanisław", "Wajuch", "Wajucki?", "Kraśnik", "Oskarżony o pobicie Augustynowej (1757)", [
        w(92, 1757, "Stanisław Wajuch [lub Wajucki?]", "Sprawca pobicia", "Obdukcja Augustynowej")
    ]),
    ("Bartłomiej", "Kilianek", "", "Kraśnik", "Mieszczanin poddany wizji lekarsko-sądowej po pobiciu przez Jasiona i Ćwieka (1757)", [
        w(93, 1757, "Uczciwy Bartłomiey Kilianek", "Poszkodowany", "Wizja z 7 II i inkwizycja z 11 II 1757")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik kraśnicki delegowany na wizję Kilianka oraz świadek ugody (1757)", [
        w(93, 1757, "Sławetny Antoni Pilaszkiewicz Ław.", "Ławnik / Deputowany", "Wizja domu Bartłomieja Kilianka"),
        w(97, 1757, "Antoni Pilaszkiewicz", "Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Stanisław", "Bryszkiewicz", "", "Kraśnik", "Pisarz miejski i burmistrz kraśnicki delegowany na wizję oraz świadek ugody (1757)", [
        w(93, 1757, "Stanisław Bryszkiewicz Pisarz Mieyski", "Pisarz / Deputowany", "Wizja domu Kilianka"),
        w(97, 1757, "Stanisław Bryszkiewicz B. K.", "Burmistrz / Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Jędrzej", "Jasion", "Jesion?", "Kraśnik", "Oskarżony wspólnie z Wojciechem Ćwiekiem o pobicie Bartłomieja Kilianka (1757)", [
        w(93, 1757, "Uczciwy Jędrzey Jasion [Andreas Jesion]", "Pozwany", "Sprawa pobicia Kilianka")
    ]),
    ("Matusz", "Rymarczyk", "", "Kraśnik", "Świadek w sprawie pobicia Bartłomieja Kilianka (1757)", [
        w(93, 1757, "Testis Honestus Matusz Rymarczyk", "Świadek", "Słyszał krzyk")
    ]),
    ("Matyasz", "Łapka", "Łapko?", "Kraśnik", "Świadek na plebanii w sprawie pobicia Bartłomieja Kilianka (1757)", [
        w(93, 1757, "2dus Testis Honestus Matyasz Łapka [lub Łapko?]", "Świadek", "Krzyk przy czeladzi")
    ]),
    ("Jan", "Dodatek", "Dodałek?", "Kraśnik", "Świadek widzący Bartłomieja Kilianka na drodze (1757)", [
        w(93, 1757, "4tus Testis Joannes Dodatek [lub Dodałek?]", "Świadek", "Inkwizycja z 11 II 1757")
    ]),
    ("Kazimierz", "Pilaszkiewicz", "", "Kraśnik", "Powód w inkwizycji przeciw Kazimierzowi Młynarskiemu (1757)", [
        w(93, 1757, "Honestus Casimirus Pilaszkiewicz", "Powód", "Inkwizycja z 16 II 1757"),
        w(94, 1757, "Kazimierz Pilaszkiewicz", "Powód", "Sprzeczka żony z Młynarskim")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Pozwany w inkwizycji Kazimierza Pilaszkiewicza o sprzeczkę o grunta Jacentego (1757)", [
        w(93, 1757, "Famatus Młynarski", "Pozwany", "Nagłówek z 16 II 1757"),
        w(94, 1757, "Kazimierz Młynarski", "Pozwany", "Rozmowa z Pilaszkiewiczową")
    ]),
    ("Wojciech", "Młynarski", "Piniarski?, Domaszewski?", "Kraśnik", "Świadek zeznający w sprawie Kazimierza Pilaszkiewicza przeciw Kazimierzowi Młynarskiemu (1757)", [
        w(94, 1757, "Testis Woyciech Młynarski [lub Piniarski? / Domaszewski?]", "Świadek", "Zeznanie z gospody")
    ]),
    ("Jan", "Lubartowski", "", "Kraśnik", "Powód w sprawie przeciw Marcinowi Morelowi o zepsute mięso w komorze oraz świadek ugody (1757)", [
        w(94, 1757, "Famatus Joannes Lubartowski", "Powód", "Inkwizycja o mięso z 11 II 1757"),
        w(97, 1757, "Jan Lubartowski", "Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Józef", "Kiszka", "Kuszka?", "Kraśnik", "Świadek zeznający o zepsutym mięsie w komorze Jana Lubartowskiego (1757)", [
        w(94, 1757, "Testis Honestus Josephus Kiszka [lub Kuszka?]", "Świadek", "Rewizja mięsa w komorze")
    ]),
    ("[NN]", "Chrzanowska", "", "Kraśnik", "Komornica Jana Lubartowskiego wymieniona w sprawie o zepsute mięso (1757)", [
        w(94, 1757, "Chrzanowska komornica Pana Lubartowskiego", "Komornica", "Sprawa o mięso")
    ]),
    ("Maciej", "Lubowicki", "", "Kraśnik", "Powód w sprawie przeciw Mateuszowi o kradzież rzepy i marchwi za 22 gr (1757)", [
        w(95, 1757, "Matias Lubowicki", "Powód", "Kradzież rzepy i marchwi (22 gr)")
    ]),
    ("Zofia", "Lubartowska", "", "Kraśnik", "Panna zeznająca jako świadek w sprawie Macieja Lubowickiego (1757)", [
        w(95, 1757, "Testis Zofia Lubartowska Virgo", "Świadek", "Zeznanie o dziewczynie służącej")
    ]),
    ("Antoni", "Ogonkowicz", "", "Dobra Skarbnika Wybranowskiego", "Pracowity poddany Skarbnika Lubelskiego Wybranowskiego zawierający ugodę na 30 złp z Szymonem Krzeszowskim (1756)", [
        w(96, 1756, "Pracowity Antoni Ogonkowicz (+)", "Powód / Poddany", "Ugoda na 30 złp w 2 ratach")
    ]),
    ("[NN]", "Wybranowski", "", "Ziemia Lubelska", "Skarbnik Lubelski, pan poddanego Antoniego Ogonkowicza (1756)", [
        w(96, 1756, "Wiel. Jmć Pan Wybranowski Skarbnik Lubelski", "Pan gruntowy", "Ugoda poddanego Ogonkowicza")
    ]),
    ("Szymon", "Krzeszowski", "", "Kraśnik", "Ławnik kraśnicki zobowiązujący się w ugodzie oddać 30 złp Antoniemu Ogonkowiczowi (1756)", [
        w(96, 1756, "Sławet. Szymon Krzeszowski Ław. Kras. (+)", "Ławnik / Pozwany", "Ugoda na 30 złp")
    ]),
    ("Jan", "Pawski", "", "Kraśnik", "Obecny przy zawarciu ugody Ogonkowicza z Krzeszowskim (1756)", [
        w(96, 1756, "P. Jan Pawski [?]", "Świadek ugody", "Ugoda z 31 V 1756")
    ]),
    ("Marianna", "Zdunikowa", "", "Kraśnik", "Mieszczka podpisująca zapis znakiem krzyża z imieniem syna swego (1757)", [
        w(97, 1757, "Marianna Zdunikowa (+)", "Strona zapisu", "Zapis ugodowy z 1757 r.")
    ]),
    ("Szymon", "Roszkiewicz", "Nowicki?", "Kraśnik", "Sławetny świadek zapisu Marianny Zdunikowej (1757)", [
        w(97, 1757, "Sławet: Szymon Roszkiewicz [lub Nowicki?]", "Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Świadek zapisu Marianny Zdunikowej (1757)", [
        w(97, 1757, "Grzegorz Pilaszkiewicz", "Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Jan", "Barankiewicz", "", "Kraśnik", "Ławnik kraśnicki, świadek zapisu Marianny Zdunikowej (1757)", [
        w(97, 1757, "Jan Barankiewicz Ław. Kras:", "Ławnik / Świadek", "Zapis Marianny Zdunikowej")
    ]),
    ("Łukasz", "Maniesporzek", "Niewiesporzek?", "Kraśnik", "Mieszczanin wymieniony w dopisku z 4 XI 1757 r. (1757)", [
        w(99, 1757, "Łukasz Maniesporzek [lub Niewiesporzek?]", "Stawający", "Dopisek z 4 XI 1757")
    ]),
    ("Matyasz", "Tokarczyk", "", "Kraśnik", "Młodzian manifestujący przeciw Grzegorzowi Jardakowi o pobicie jego i jego matki (1757)", [
        w(100, 1757, "Matyasz Tokarczyk młodziano", "Manifestujący", "Pobicie w gospodzie i zranienie wargi")
    ]),
    ("[NN]", "Siedlecki Siradowski", "Sieradowski?", "Kraśnik (okolice)", "Odbierający w Urzędzie Wójtowskim 122 złp należności za skóry (1757)", [
        w(100, 1757, "Imci P. Siedlecki Siradowski [Sieradowski?]", "Odbierający sumę", "Odbiór 122 złp za skóry")
    ]),
    ("Antoni", "Pilinski", "", "Kraśnik", "Ławnik kraśnicki asystujący przy odbiorze 122 złp za skóry (1757)", [
        w(100, 1757, "Antoni Pilinski Ław. Kr.", "Ławnik", "Asysta przy odbiorze 122 złp")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part4.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j24_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Wariant nazwiska", "Imię", "Miejsce zamieszkania",
        "Funkcja / Zawód", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for r in gen_data:
        writer.writerow([
            r["lp"], r["nazwisko"], r.get("wariant_nazwiska", ""), r["imie"],
            r["miejsce"], r["funkcja"], r["skany_roboczo"], r["zakres_lat"],
            r["liczba_wystapien"]
        ])

print(f"Zapisano gen_data_j24_part4.json ({len(gen_data)} profili) i CSV.")
