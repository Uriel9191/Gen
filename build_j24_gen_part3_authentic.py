import csv
import json

with open("gen_data_j24_part2.json", "r", encoding="utf-8") as f:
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
        for w in wystapienia_nowe:
            if not any(ew["skan"] == w["skan"] and ew["rola"] == w["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w)
            existing_skans.add(w["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w["rok"]) for w in p["wystapienia"] if str(w["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w["skan"] for w in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w["rok"]) for w in wystapienia_nowe if str(w["rok"]).isdigit()})
        min_rok = years[0] if years else 1757
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in wystapienia_nowe))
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
    ("Antoni", "Karwocki", "Karwecki?", "Kraśnik (okolice)", "Urodzony powód w sprawie kopców granicznych (1757)", [
        w(51, 1757, "Urodz. Antoni Karwocki [lub Karwecki?]", "Powód", "Sprawa na Trybunał o kopce")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Pozwany o kopce graniczne i ławnik na wizji domów (1757)", [
        w(51, 1757, "PP. Jan Szubartowski", "Pozwany", "Sprawa o kopce"),
        w(59, 1757, "Sławet. Jan Szubartowski Ław.", "Ławnik / Remanifestujący", "Spór z Pryszkiewiczem"),
        w(60, 1757, "Jan Szubartowski", "Remanifestujący", "Dokończenie"),
        w(74, 1757, "Jan Szubartowski Ław. Kraś.", "Ławnik", "Wizja domku Bujarskiego")
    ]),
    ("Łukasz", "Kruszowski", "", "Kraśnik", "Prezydent i ławnik kraśnicki w sporze z cechem bednarskim (1757)", [
        w(51, 1757, "Sław. Łukasz Kruszowski Prezyd. Kraś.", "Prezydent / Protestujący", "Spór z Tomaszem Bednarzem"),
        w(52, 1757, "Sław. Łukasz Kruszowski Prezyd.", "Pozwany", "Manifestacja cechu bednarskiego"),
        w(56, 1757, "Sławet. Łukasz Kruszowski Ław. Kraś.", "Ławnik / Powód", "Sprawa z Młynarskim"),
        w(57, 1757, "Łukasz Kruszowski", "Powód", "Dylacja")
    ]),
    ("Tomasz", "Bednarz", "", "Kraśnik", "Brat cechowy bednarski w sporze z prezydentem Kruszowskim (1757)", [
        w(51, 1757, "Tomasz Bednarz", "Pozwany / Protestujący", "Spór z Kruszowskim")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Radca starszy i cechmistrz bednarski (1757)", [
        w(51, 1757, "Sław. Antoni Petrykowski [lub Strykowski?] Cechmistrz Bednarski", "Radca / Cechmistrz", "Obrona cechu bednarskiego"),
        w(52, 1757, "Antoni Petrykowski", "Protestujący", "Manifestacja")
    ]),
    ("Jędrzej", "Marcinkiewicz", "", "Kraśnik", "Brat cechowy bednarski (1757)", [
        w(51, 1757, "Jędrzey Marcinkiewicz", "Brat cechowy", "Manifestacja cechu bednarskiego")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Ławnik w sporze z Szymonem Kruszowskim i Trybunałem Zamojskim (1757)", [
        w(52, 1757, "Sław. Franciszek Barankiewicz Ław. Kraś.", "Powód", "Inkwizycja w sądzie"),
        w(53, 1757, "Franciszek Barankiewicz", "Powód / Pozwany", "Remissa do Trybunału"),
        w(61, 1757, "Famatus Franciscus Barankiewicz Scabinus", "Ławnik / Świadek", "Inkwizycja Kruszowskiego")
    ]),
    ("Szymon", "Kruszowski", "", "Kraśnik", "Ławnik kraśnicki w sporach z Barankiewiczem, Suleżyńskim i Młynarskim (1757)", [
        w(52, 1757, "Sław. Szymon Kruszowski Ław. Kraś.", "Ławnik / Pozwany", "Inkwizycja"),
        w(53, 1757, "Sławet. Szymon Kruszowski Ław. Kraś.", "Ławnik / Powód", "Sprawa z Młynarskim"),
        w(61, 1757, "Famatus Simon Kruszowski", "Powód", "Inkwizycja przeciw Suleżyńskiemu"),
        w(71, 1757, "Sław. Szymon Kruszowski Ławnik", "Pozwany", "Manifestacja Młynarskiego"),
        w(72, 1757, "Sław. Szymon Kruszowski", "Pozwany", "Dublet"),
        w(73, 1757, "Szymon Kruszowski", "Pozwany", "Dokończenie")
    ]),
    ("Szymon", "Szankiewicz", "Stankiewicz?", "Kraśnik", "Burmistrz kraśnicki zeznający w inkwizycji (1757)", [
        w(52, 1757, "Sławet. Szymon Szankiewicz [lub Stankiewicz?] Burm. Kraś.", "Burmistrz / Świadek", "Inkwizycja Barankiewicza")
    ]),
    ("Jan", "Postawski", "Piłostawski?", "Kraśnik", "Mieszczanin manifestujący przeciw Franciszkowi Barankiewiczowi (1757)", [
        w(53, 1757, "Sławet. Jan Postawski [lub Piłostawski?]", "Manifestujący", "Protest przeciw Barankiewiczowi")
    ]),
    ("Wojciech", "Potokowicz", "", "Kraśnik", "Mieszczanin manifestujący przeciw Barankiewiczowi i świadek cechu szewskiego (1757)", [
        w(53, 1757, "Sławet. Wojciech Potokowicz", "Manifestujący", "Protest przeciw Barankiewiczowi"),
        w(67, 1757, "Sławet. Wojciech Potokowicz", "Świadek", "Sprawa cechu szewskiego")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Cechmistrz szewski w sporach z Szymonem Kruszowskim i Antonim Okoniem (1757)", [
        w(53, 1757, "Sławet. Kazimierz Młynarski", "Pozwany (kontumacja)", "Sprawa z Kruszowskim"),
        w(56, 1757, "Sławet. Kazimierz Młynarski", "Pozwany / Świadek", "Ugoda Pastuszków i spór z Kruszowskim"),
        w(57, 1757, "Kazimierz Młynarski", "Pozwany", "Dylacja"),
        w(61, 1757, "Sławetny Kazimierz Młynarski", "Strona", "Inkwizycja"),
        w(67, 1757, "Sław. Kazimierz Młynarski Cechmistrz Szewski", "Cechmistrz / Powód", "Spór z Okoniem"),
        w(68, 1757, "Sław. Kazimierz Młynarski", "Pozwany", "Obraza cechu"),
        w(71, 1757, "Sław. Kazimierz Młynarski Cechmistrz Szewski", "Manifestujący", "Manifestacja przeciw Kruszowskiemu"),
        w(72, 1757, "Kazimierz Młynarski", "Manifestujący", "Dublet"),
        w(73, 1757, "Kazimierz Młynarski", "Manifestujący", "Dokończenie")
    ]),
    ("Matyjasz", "Fruga", "", "Kraśnik", "Niepiśmienny mieszczanin (znak +) składający rękojmię (1757)", [
        w(53, 1757, "uczciwy Matyasz Fruga", "Rękojemca", "Rękojmia za Adama"),
        w(54, 1757, "Matyjasz Fruga +", "Rękojemca", "Znak krzyża"),
        w(61, 1757, "Maciey Fruga", "Świadek", "Inkwizycja")
    ]),
    ("Walenty", "Jorgiel", "Gorgiel?", "Kraśnik", "Niepiśmienny mieszczanin (znak O) w sprawach o rękojmię i komin (1757)", [
        w(53, 1757, "uczciwy Walenty Jorgiel", "Rękojemca", "Rękojmia"),
        w(54, 1757, "Walenty Jorgiel O", "Rękojemca", "Znak niepiśmiennego"),
        w(73, 1757, "uczciwy Walenty Jorgiel [lub Gorgiel?]", "Pozwany", "Sprawa o komin Pryszkiewicza")
    ]),
    ("Mikołaj", "Kańka", "", "Kraśnik", "Szafarz miejski i przedmieszczanin w sprawach o niwkę (24 złp) i konopie (1757)", [
        w(54, 1757, "uczciwy Mikołay Kańka", "Aresztujący", "Areszt na niwkę 24 złp"),
        w(55, 1757, "uczciwy Mikołay Kańka Przed. Kraś.", "Powód", "Zaoranie konopi"),
        w(56, 1757, "Mikołay Kańka szafarz mieyski", "Szafarz / Świadek", "Ugoda Pastuszków"),
        w(57, 1757, "uczciwy Mikołay Kańka szafarz mieyski", "Szafarz / Powód", "Kontumacja Troyczaka")
    ]),
    ("Tomasz", "Kańka", "", "Kraśnik", "Zmarły ojciec Mikołaja Kańki (wzm. 1757)", [
        w(54, 1757, "Tomasz [Kańka]", "Zmarły ojciec", "Sukcesja niwki")
    ]),
    ("Wojciech", "Kruczak", "Kuyczak?", "Kraśnik", "Pozwany o niwkę wartości 24 złp (1757)", [
        w(54, 1757, "uczciwy Wojciech Kruczak [lub Kuyczak?]", "Pozwany", "Areszt na niwkę")
    ]),
    ("Wawrzyniec", "Posuniak", "", "Kraśnik", "Skazany na karę chłosty miejskiej za zuchwałą kontumację (1757)", [
        w(54, 1757, "uczciwy Wawrzyniec Posuniak", "Pozwany (kontumacja)", "4 pozwy"),
        w(55, 1757, "Wawrzyniec Posuniak", "Skazany (chłosta)", "Wyrok plagą miejską")
    ]),
    ("Adam", "Gundel", "Gundek?", "Kraśnik", "Ławnik pozwany przez Mikołaja Kańkę o zaoranie konopi (1757)", [
        w(55, 1757, "Sławet. Adam Gundel [lub Gundek?] Ławnik", "Ławnik / Pozwany", "Zaoranie konopi")
    ]),
    ("Krzysztof", "Pastuszek", "Pastoski", "Kraśnik", "Ojciec Antoniego Pastuszka, zawierający ugodę pod wadium 15 grzywien (1757)", [
        w(55, 1757, "Uczciwy Krzysztof Pastuszek", "Powód", "Sprawa z synem"),
        w(56, 1757, "uczciwy Krzysztof Pastoski", "Strona ugody", "Wadium 15 grzywien")
    ]),
    ("Antoni", "Pastuszek", "Pastoski", "Kraśnik", "Magister kunsztu mularskiego godzący się z ojcem Krzysztofem (1757)", [
        w(55, 1757, "Antoni Pastuszek Syn", "Pozwany", "Sprawa z ojcem"),
        w(56, 1757, "uczciwy Antoni Pastoski kunsztu mularskiego magister", "Mistrz mularski", "Ugoda z ojcem")
    ]),
    ("Józef", "Pączek", "", "Kraśnik", "Świadek ugody Pastuszków (1757)", [
        w(56, 1757, "Józef Pączek", "Świadek", "Ugoda Pastuszków")
    ]),
    ("Jan", "Piestawski", "Pielawski?, Postawski?", "Kraśnik", "Skazany na kontumację w sprawie Antoniego Kaweckiego (1757)", [
        w(57, 1757, "Sławet. Jan Piestawski [lub Pielawski / Postawski?]", "Pozwany (kontumacja)", "2 grzywny")
    ]),
    ("Antoni", "Kawecki", "", "Kraśnik", "Powód przeciw Janowi Piestawskiemu (1757)", [
        w(57, 1757, "uczciwy Antoni Kawecki", "Powód", "Kontumacja Piestawskiego")
    ]),
    ("Wojciech", "Troyczak", "", "Kraśnik", "Przedmieszczanin skazany na kontumację na instancję Mikołaja Kańki (1757)", [
        w(57, 1757, "uczciwy Wojciech Troyczak Przed. Kraś.", "Pozwany (kontumacja)", "3 grzywny i 2 dni wieży")
    ]),
    ("Antoni", "Piryk", "Piżyk?", "Kraśnik", "Przedmieszczanin pobity cepami przez Pawła Bieńka (1757)", [
        w(57, 1757, "uczciwy Antoni Piryk [lub Piżyk?] Przed. Kraś.", "Protestujący", "Pobicie cepami"),
        w(58, 1757, "Antoni Piryk", "Protestujący", "Siniak na ręce i szkody")
    ]),
    ("Paweł", "Bieniek", "Bieniecki?", "Kraśnik", "Oskarżony o pobicie cepami Antoniego Piryka i szkody w kapuście (1757)", [
        w(57, 1757, "Paweł Bieniek [lub Bieniecki?]", "Oskarżony", "Pobicie cepami"),
        w(58, 1757, "uczciwy Paweł Bieniek", "Oskarżony", "Wygnanie wołów na łąkę")
    ]),
    ("Stanisław", "Pryszkiewicz", "Przyśkiewicz?", "Kraśnik", "Burmistrz i pisarz miejski w sporach z Szubartowskim i Jorgielem (1757)", [
        w(59, 1757, "Sławet. Stanisław Pryszkiewicz [lub Przyśkiewicz?] Burm. y Pisarz", "Burmistrz / Pisarz / Pozwany", "Remanifestacja Szubartowskiego"),
        w(60, 1757, "Stanisław Pryszkiewicz", "Pozwany", "Dokończenie"),
        w(73, 1757, "Sławet. Stanisław Pryszkiewicz Bur. y Pisarz", "Powód", "Sprawa o zniszczony komin")
    ]),
    ("Antoni", "Panek", "", "Kraśnik", "Mieszczanin protestujący przeciw Łukaszowi Pałce o posądzenie o kradzież siekiery (1757)", [
        w(60, 1757, "uczciwy Antoni Panek", "Manifestujący", "Posądzenie o siekierę")
    ]),
    ("Łukasz", "Pałka", "", "Kraśnik", "Oskarżony o bezpodstawne posądzenie Antoniego Panka o kradzież siekiery (1757)", [
        w(60, 1757, "uczciwy Łukasz Pałka", "Oskarżony", "Spór o siekierę")
    ]),
    ("Michał", "Woźniak", "", "Kraśnik (okolice)", "Pracowity poddany starościny lubelskiej zeznający o kradzieży wołów (1757)", [
        w(60, 1757, "Pracowity Michał Wozniak", "Świadek", "Zeznanie o 300 złp i wołach")
    ]),
    ("Marcin", "Rymarczyk", "", "Kraśnik", "Świadek zeznania Michała Woźniaka (1757)", [
        w(60, 1757, "uczciwy Marcin Rymarczyk", "Świadek", "Zeznanie o kradzieży wołów")
    ]),
    ("Sebastian", "Kozak", "", "Kraśnik", "Wzmiankowany w zeznaniu o kradzieży wołów i 300 złp (1757)", [
        w(60, 1757, "Sobestyan Kozak", "Wzmiankowany", "Kradzież wołów")
    ]),
    ("Antoni", "Suleżyński", "", "Kraśnik", "Ławnik pozwany w inkwizycji Szymona Kruszowskiego (1757)", [
        w(61, 1757, "Famatus Antonius Suleżyński Scab. Crasn.", "Ławnik / Pozwany", "Inkwizycja Kruszowskiego")
    ]),
    ("Maryja", "Fruga", "", "Kraśnik", "Wzmiankowana w inkwizycji w sprawie Młynarskiego (1757)", [
        w(61, 1757, "Marya Fruga", "Świadek", "Sprawa Młynarskiego")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Uczestnik sprawy Młynarskiego oraz ławnik na wizji domków (1757)", [
        w(61, 1757, "Antoni Pilaszkiewicz", "Strona", "Sprawa Młynarskiego"),
        w(74, 1757, "Antoni Pilaszkiewicz Ław. Kraś.", "Ławnik", "Wizja domku Bujarskiego")
    ]),
    ("Antoni", "Pawłowski", "", "Kraśnik", "Mularz, syn Krzysztofa Pawłowskiego, w sporze rodzinnym o ogród (1757)", [
        w(61, 1757, "Honestus Antonius Pawłoski mularz", "Powód", "Inkwizycja o ogród"),
        w(62, 1757, "uczciwy Antoni Pawłowski mularz", "Powód", "Spór kobiet o marchew")
    ]),
    ("Krzysztof", "Pawłowski", "", "Kraśnik", "Ojciec mularza Antoniego Pawłowskiego (1757)", [
        w(61, 1757, "Cristophorus Pawłoski", "Powód", "Inkwizycja o ogród"),
        w(62, 1757, "Krzysztof Pawłowski", "Ojciec", "Spór w ogrodzie")
    ]),
    ("Józef", "Czapliński", "", "Kraśnik", "Świadek zeznający przed krucyfiksem w sprawie rodziny Pawłowskich (1757)", [
        w(61, 1757, "Honestus Josephus Czapliński", "Świadek", "Kłótnia w ogrodzie"),
        w(62, 1757, "Josephus Czapliński", "Świadek", "Spór o marchew"),
        w(63, 1757, "Józef Czapliński", "Świadek", "Dokończenie zeznania")
    ]),
    ("Krzysztofowa", "Pawłowska", "", "Kraśnik", "Teściowa w sporze z synową Antoniową Pawłowską o ogród i marchew (1757)", [
        w(61, 1757, "Krzysztofowa Pawłoska", "Uczestniczka sporu", "Rwanie trawy"),
        w(62, 1757, "Krzysztofowa Pawłowska", "Uczestniczka sporu", "Rzucanie głowniami"),
        w(63, 1757, "Krzysztofowa Pawłowska", "Uczestniczka sporu", "Kłótnia o marchew")
    ]),
    ("Antoniowa", "Pawłowska", "", "Kraśnik", "Synowa w sporze z Krzysztofową Pawłowską o ogród i marchew (1757)", [
        w(62, 1757, "Antoniowa Pawłowska", "Uczestniczka sporu", "Areszt ogrodu"),
        w(63, 1757, "Antoniowa Pawłowska", "Uczestniczka sporu", "Sprzedaż marchwi")
    ]),
    ("Apolonia", "Kwiatkowska", "", "Kraśnik", "Świadek w sprawie rodziny Pawłowskich (1757)", [
        w(63, 1757, "Appolonia Kwiatkowska", "Świadek", "Zeznanie o ogrodzie")
    ]),
    ("Katarzyna", "Czaplińska", "", "Kraśnik", "Świadek w sprawie rodziny Pawłowskich (1757)", [
        w(63, 1757, "Katarzyna Czaplińska", "Świadek", "Zeznanie o marchwi i trawie")
    ]),
    ("Lewek", "Iruckowicz", "Iruchowicz?", "Włostowice", "Arendarz żydowski z Włostowic protestujący przeciw Majerowi Chaponowiczowi o 16 dukatów (1757)", [
        w(64, 1757, "Starozakonny Lewek Iruckowicz [lub Iruchowicz?] Arendarz z Włostowic", "Arendarz / Manifestujący", "16 czerwonych złotych"),
        w(65, 1757, "Lewek", "Manifestujący", "Przysięga przed Starszymi Kahalnymi")
    ]),
    ("Kalman", "Ardan", "", "Wólka Brzostecka", "Arendarz żydowski z Wólki Brzosteckiej protestujący przeciw Majerowi Chaponowiczowi (1757)", [
        w(64, 1757, "Starozakonny Kalman Ardan Arendarz z Wólki Brzosteckiej", "Arendarz / Manifestujący", "Sprawa dukatów"),
        w(65, 1757, "Kalman Ardan", "Manifestujący", "Sąd kahalny")
    ]),
    ("Joś", "Jurowicz", "", "Włostowice", "Żyd z Włostowic protestujący z Lewkiem i Kalmanem przeciw Majerowi Chaponowiczowi (1757)", [
        w(64, 1757, "Joś Jurowicz z Włostowic", "Manifestujący", "Sprawa dukatów"),
        w(65, 1757, "Joś Jurowicz", "Manifestujący", "Sąd kahalny")
    ]),
    ("Majer", "Chaponowicz", "Chaskowicz?", "Kraśnik", "Żyd kraśnicki oskarżony o przechowywanie skradzionych dukatów i obrazę w kahale (1757)", [
        w(64, 1757, "Starozakonny Majer Chaponowicz [lub Chaskowicz?]", "Oskarżony", "16 czerwonych złotych"),
        w(65, 1757, "Majer Chaponowicz", "Oskarżony", "Zwrot półczwarta dukata")
    ]),
    ("Józef", "Pyszka", "Gyszka?", "Kraśnik", "Powód przeciw Antoniemu Wilczyńskiemu o dwa roje pszczół, apelujący do Trybunału (1757)", [
        w(65, 1757, "Uczciwy Jozeph Pyszka [lub Gyszka?]", "Powód", "Sprawa o pszczoły"),
        w(66, 1757, "Józef Pyszka", "Powód", "Dwa roje pszczół"),
        w(67, 1757, "Józef Pyszka", "Powód / Apelujący", "4 grzywny i apelacja"),
        w(68, 1757, "uczciwy Jozef Pyszka", "Manifestujący", "Manifestacja o pszczoły"),
        w(69, 1757, "Józef Pyszka", "Manifestujący", "Skropienie pszczół wodą"),
        w(70, 1757, "Józef Pyszka", "Manifestujący", "Dublet")
    ]),
    ("Antoni", "Wilczyński", "", "Kraśnik", "Pozwany przez Józefa Pyszkę o zatrzymanie dwóch rojów pszczół (1757)", [
        w(66, 1757, "Antoni Wilczyński", "Pozwany", "Dwa roje pszczół"),
        w(67, 1757, "Antoni Wilczyński", "Pozwany", "Wyrok sądu"),
        w(68, 1757, "uczciwy Antoni Wilczyński", "Oskarżony", "Manifestacja Pyszki"),
        w(69, 1757, "Antoni Wilczyński", "Oskarżony", "Zniknięcie pszczół"),
        w(70, 1757, "Antoni Wilczyński", "Oskarżony", "Dublet")
    ]),
    ("Antoni", "Okoń", "Okoński?", "Kraśnik", "Cechmistrz szewski w sporze z Kazimierzem Młynarskim i oskarżający Jakuba Wróbla (1757)", [
        w(67, 1757, "Sławet. Antoni Okoń [lub Okoński?]", "Pozwany", "Sprawa cechu szewskiego"),
        w(68, 1757, "Sław. Antoni Okoń Cechmistrz szewski", "Cechmistrz / Manifestujący", "Obraza cechu"),
        w(71, 1757, "Sław. Antoni Okoń", "Ojciec poszkodowanego", "Obdukcja małoletniego syna"),
        w(72, 1757, "Sław. Antoni Okoń", "Ojciec poszkodowanego", "Dublet")
    ]),
    ("Stanisław", "Kociatkiewicz", "Rosiatkowicz?", "Kraśnik", "Czeladnik lub brat szewski zwołany przez Młynarskiego (1757)", [
        w(68, 1757, "Stanisław Kociatkiewicz [lub Rosiatkowicz?]", "Wzmiankowany", "Spór w cechu szewskim")
    ]),
    ("Antoni", "Troyczak", "", "Kraśnik", "Skazany na kondemnatę w sprawie Krzysztofa Kulaka (1757)", [
        w(68, 1757, "Uczciwy Antoni Troyczak", "Pozwany (kondemnata)", "2 grzywny i wieża")
    ]),
    ("Krzysztof", "Kulak", "", "Kraśnik", "Powód przeciw Antoniemu Troyczakowi (1757)", [
        w(68, 1757, "uczciwy Krzysztof Kulak", "Powód", "Kondemnata Troyczaka")
    ]),
    ("Jakub", "Wróbel", "", "Kraśnik", "Oskarżony o pobicie kijem małoletniego syna Antoniego Okonia (1757)", [
        w(71, 1757, "uczciwy Jakób Wróbel", "Oskarżony", "Pobicie syna Antoniego Okonia"),
        w(72, 1757, "Jakób Wróbel", "Oskarżony", "Dublet")
    ]),
    ("Jan", "Boguta", "", "Kraśnik", "Zmarły właściciel zdezelowanego domku oglądanego podczas wizji (wzm. 1757)", [
        w(74, 1757, "nieboszczyk Jan Boguta", "Zmarły", "Wizyja domku")
    ]),
    ("Janowa", "Bogucka", "Bogucina", "Kraśnik", "Wdowa po Janie Bogucie odpowiedzialna za zły stan domku (1757)", [
        w(74, 1757, "Janowa Bogucina wdowa", "Współodpowiedzialna", "Zaniedbany piec i dach")
    ]),
    ("Józef", "Horic", "Korycki?", "Kraśnik", "Mieszkaniec domku po Janie Bogucie odpowiedzialny za zagrożenie pożarowe (1757)", [
        w(74, 1757, "Józef Horic [lub Korycki?]", "Współodpowiedzialny", "Zaniedbany domek")
    ]),
    ("Aleksander", "Bujarski", "Szujarski?", "Kraśnik", "Właściciel zdezelowanego domku grożącego pożarem (1757)", [
        w(74, 1757, "uczciwy Alexander Bujarski [lub Szujarski?]", "Właściciel", "Wizyja domku")
    ]),
    ("Michał", "Krzywicki", "Korycki?", "Kraśnik", "Wójt kraśnicki manifestujący przeciw burmistrzowi Szymonowi Kańkiewiczowi o oszczerstwo (1757)", [
        w(74, 1757, "Zacnie Sław. P. Michał Krzywicki [lub Korycki?]", "Wójt / Manifestujący", "Początek manifestacji"),
        w(75, 1757, "Woyt Kraśnicki [Michał Krzywicki]", "Wójt / Manifestujący", "Pomówienie o diabły")
    ]),
    ("Szymon", "Kańkiewicz", "Stankiewicz?", "Kraśnik", "Burmistrz kraśnicki oskarżony przez wójta o oszczerstwo przed Chrzanowskim (1757)", [
        w(75, 1757, "Sław. Szymon Kańkiewicz [lub Stankiewicz?] Bur. Kraś.", "Burmistrz / Oskarżony", "Manifestacja wójta")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part3.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part3.json ({len(gen_data)} profili) i CSV.")
