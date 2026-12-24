# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part7.json", "r", encoding="utf-8") as f:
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
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1674,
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
    # #151
    ("Szafankowic", "Baltazar", "Kraśnik", "Mieszczanin", 151, "Uwolniony", "Uwolniony od dalszego procesu po obdukcji S. Pietraka."),
    ("Kołodziejczykowa", "Zofia", "Kraśnik", "Wdowa", 151, "Aktorka / Pokrzywdzona", "Przedłożyła spis srebra, korali i ortów skradzionych przez J. Grudzieńka."),
    ("Grudzieńek", "Jan", "Kraśnik", "Obwiniony", 151, "Aresztowany (Inculpatus)", "Aresztowany za kradzież kosztowności zastawionych u Żyda Izraela."),
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz", 151, "Wzmiankowany", "U niego odnaleziono część rzeczy po J. Grudzieńku."),
    ("Grudzień", "Bartłomiej", "Kraśnik", "Kuśnierz", 151, "Ojciec obwinionego", "Rewizja rzeczy syna."),
    ("Izrael", "Izrael", "Kraśnik", "Żyd kraśnicki", 151, "Paser / Zastawnik", "U niego J. Grudzieńek zastawił srebro, korale i orty."),

    # #152
    ("Grudzieńek", "Jan", "Kraśnik", "Więzień", 152, "Osadzony w więzieniu", "Osadzony w więzieniu po sekwestrze rzeczy u Żyda Izraela."),
    ("Izrael", "Izrael", "Kraśnik", "Żyd kraśnicki", 152, "Zastawnik", "Pozostawiono u niego 2 orty do dalszej sprawy."),
    ("Kiliankowa", "Katarzyna", "Kraśnik", "Wdowa / Dłużniczka", 152, "Zapisująca dług", "Zabezpieczyła 30 złp długu P. Kępce na ogrodzie przy Sandomierskiej."),
    ("Marczewski", "Maciej", "Kraśnik", "Opiekun", 152, "Opiekun", "Opiekun wdowy K. Kiliankowej.", "Mardszarczewski [?]"),
    ("Trycek", "Krzysztof", "Kraśnik", "Opiekun", 152, "Opiekun", "Opiekun wdowy K. Kiliankowej.", "Irycek [?]"),
    ("Kilianek", "Sebastian", "Kraśnik", "Zmarły mąż", 152, "Zmarły", "Wspólnie z żoną pożyczył 30 złp od P. Kępki."),
    ("Kępka", "Piotr", "Kraśnik", "Wierzyciel", 152, "Wierzyciel", "Zabezpieczenie 30 złp na ogrodzie K. Kiliankowej."),
    ("Balusik", "Grzegorz", "Kraśnik", "Sąsiad", 152, "Wzmiankowany sąsiad", "Posiada ogród przy Sandomierskiej obok Kiliankowej."),
    ("Szafankowic", "Wojciech", "Kraśnik", "Sąsiad", 152, "Wzmiankowany sąsiad", "Posiada ogród przy Sandomierskiej obok Kiliankowej."),

    # #153
    ("Nawrocki", "Stanisław", "Kraśnik", "Burmistrz (Proconsul)", 153, "Aktor / Powód", "Prolongata terminu przysięgi z G. Foxem na rok 1674."),
    ("Fox", "Grzegorz", "Kraśnik", "Rajca kraśnicki", 153, "Pozwany", "Spór z burmistrzem S. Nawrockim."),
    ("Skakowski", "Paweł", "Kraśnik", "Aktor / Powód", 153, "Aktor / Powód", "Spór z T. Paichowicem o 4 złp 18 gr."),
    ("Paichowic", "Tomasz", "Kraśnik", "Kuśnierz", 153, "Pozwany", "Kompromis z P. Skakowskim w domu M. Dubielowica."),
    ("Dubielowic", "Michał", "Kraśnik", "Ławnik przysięgły", 153, "Gospodarz kompromisu", "W jego domu wyznaczono kompromis."),
    ("Stolarz", "Kazimierz", "Kraśnik", "Aktor / Powód", 153, "Aktor / Powód", "Spór z S. Ziębą i Boruckim o czapkę."),
    ("Zięba", "Sebastian", "Kraśnik", "Pozwany", 153, "Pozwany", "Spór z K. Stolarzem o czapkę.", "Szyba [?]"),
    ("Borucki", "Borucki", "Kraśnik", "Pozwany", 153, "Pozwany", "Spór z K. Stolarzem o czapkę."),

    # #154
    ("Lejba", "Lejba", "Kraśnik", "Żyd kraśnicki", 154, "Pozwany", "Dylacja w sporze z proboszczem, miastem i bractwem."),
    ("Panek", "Andrzej", "Kraśnik", "Aktor / Powód", 154, "Aktor / Powód", "Wyrok przeciw W. Zającowi o 2 wieprze (10 złp) i żyto."),
    ("Wojciechowa", "Zofia", "Kraśnik", "Małżonka A. Panka", 154, "Aktorka / Powódka", "Wyrok przeciw W. Zającowi o 2 sztuki płótna dla siostry."),
    ("Zając", "Wawrzyniec", "Kraśnik", "Pozwany", 154, "Pozwany", "Zobowiązany oddać 10 złp, korzec żyta i płótno."),

    # #155
    ("Zając", "Wawrzyniec", "Kraśnik", "Sprzedający", 155, "Sprzedający", "Sprzedał słodownię z ogrodem Żydowi M. Koplikowi za 200 złp."),
    ("Koplik", "Moszko", "Kraśnik", "Żyd kraśnicki", 155, "Kupujący", "Kupił słodownię z ogrodem od W. Zająca za 200 złp."),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 155, "Składający przysięgę", "Przysięga przeciw M. Kępce z remisy P. Borkowskiego."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 155, "Pozwany", "Spór z ławnikiem J. Chrzelewskim."),
    ("Borkowski", "Borkowski", "Kraśnik / Lublin", "Sekretarz JKM", 155, "Wydawca remisy", "Z jego remisy odbyła się przysięga J. Chrzelewskiego."),

    # #156
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 156, "Składający przysięgę", "Przysięga na kolanach przed krucyfiksem (20 złp szkody)."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 156, "Pozwany", "Spór o szkodę w zbożu z J. Chrzelewskim."),
    ("Janaszkowicz", "Jan", "Kraśnik", "Wójt / Wzmiankowany", 156, "Wzmiankowany", "Wzmiankowany jako Jan Sadowic.", "Sadowic"),
    ("Garwoszyk", "Wojciech", "Kraśnik", "Aktor / Powód", 156, "Aktor / Powód", "Dylacja przeciw J. Grzymule i P. Madeyowi.", "Garwosz [?]"),
    ("Grzymuła", "Jan", "Kraśnik", "Pozwany", 156, "Pozwany", "Spór z W. Garwoszykiem.", "Szymura [?]"),
    ("Madey", "Paweł", "Budzyń / Piaski", "Pozwany", 156, "Pozwany", "Spór z W. Garwoszykiem."),
    ("Okropowczowa", "Dorota", "Kraśnik", "Aktorka / Powódka", 156, "Aktorka / Powódka", "Spór z K. Troyczakiem o dług i zapis po bracie."),
    ("Troyczak", "Krzysztof", "Kraśnik", "Pozwany", 156, "Pozwany", "Pozwany przez D. Okropowczową."),

    # #157
    ("Baranowicz", "Franciszek", "Kraśnik", "Bedel przysięgły", 157, "Bedel sądowy", "Relacja z aresztowania rzeczy K. Stolarza."),
    ("Stolarz", "Kazimierz", "Kraśnik", "Właściciel rzeczy", 157, "Wzmiankowany", "Areszt jego rzeczy na polecenie landwójta."),
    ("Kłopotowa", "Jadwiga", "Kraśnik", "Wdowa po Bartłomieju", 157, "Aktorka / Powódka", "Wyrok przeciw S. Kłopotowi o kradzież rzepy."),
    ("Kłopot", "Sebastian", "Kraśnik", "Pozwany / Skazany", 157, "Skazany", "Skazany na tydzień wieży za kradzież rzepy."),
    ("Abram", "Abram", "Kraśnik", "Żyd kraśnicki", 157, "Aktor / Powód", "Wyrok przeciw Pankowi o pobicie we młynie."),
    ("Panek", "Panek", "Kraśnik", "Pozwany / Skazany", 157, "Skazany", "Skazany na siedzenie w drewnianej klatce na bramie przez dzień."),
    ("Świtek", "Gaspar", "Kraśnik", "Aktor / Powód", 157, "Aktor / Powód", "Wyrok przeciw Starybratowi, Magierowskiemu i M. Kowalikowi."),
    ("Zieliński", "Maciej", "Kraśnik", "Obywatel kraśnicki", 157, "Aktor / Powód", "Nakaz przysięgi o dług za piwo przeciw M. Kępce."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 157, "Pozwany", "Spór o dług za piwo z M. Zielińskim."),
    ("Tokarzowa", "Anna", "Kraśnik", "Wdowa / Aktorka", 157, "Aktorka / Powódka", "Spór spadkowy z M. Pietrakową."),
    ("Pietrakowa", "Maryna", "Kraśnik", "Pozwana", 157, "Pozwana", "Spór z A. Tokarzową.", "Piotrakowa [?]"),

    # #158
    ("Tokarzowa", "Anna", "Kraśnik", "Wdowa", 158, "Aktorka", "Dokończenie dylacji z M. Pietrakową i K. Stolarzem."),
    ("Pietrakowa", "Maryna", "Kraśnik", "Pozwana", 158, "Pozwana", "Dylacja z A. Tokarzową.", "Piotrakowa [?]"),
    ("Stolarz", "Kazimierz", "Kraśnik", "Pozwany", 158, "Pozwany", "Dylacja z A. Tokarzową."),

    # #159
    ("Zięba", "Wojciech", "Kraśnik", "Aktor / Powód", 159, "Aktor / Powód", "Spór z G. Szwedem.", "Pyzik [?]"),
    ("Szwed", "Gaspar", "Kraśnik", "Pozwany", 159, "Pozwany", "Spór z W. Ziębą."),
    ("Madey", "Paweł", "Budzyń / Piaski", "Aktor / Powód", 159, "Aktor / Powód", "Spór z K. Stolarzem o grunt i sukcesję."),
    ("Stolarz", "Kazimierz", "Kraśnik", "Pozwany", 159, "Pozwany", "Pozwany przez P. Madeya i Tokarzową."),
    ("Kilianek", "Wawrzyniec", "Kraśnik", "Aktor / Powód", 159, "Aktor / Powód", "Spór spadkowy z wdową Kiliankową."),
    ("Kiliankowa", "Katarzyna", "Kraśnik", "Wdowa / Pozwana", 159, "Pozwana", "Dylacja z W. Kiliankiem."),

    # #160
    ("Pomoracki", "Tomasz", "Kraśnik", "Dziekan kraśnicki / Kanonik regularny / Przełożony Bractwa Różańcowego", 160, "Manifestant / Przełożony Bractwa", "Przejął ogród za Fortą Podleską po S. Borkowskim za 50 złp zapisu Kurewiczowej."),
    ("Borkowski", "Stanisław", "Kraśnik", "Zmarły właściciel", 160, "Zmarły", "Na jego ogrodzie za Fortą Podleską zapisano 50 złp Bractwu Różańcowemu."),
    ("Pańkowa", "Pańkowa", "Kraśnik", "Wdowa / Sąsiadka", 160, "Wzmiankowana sąsiadka", "Jej grunt sąsiadował z ogrodem Borkowskiego."),

    # #161
    ("Zogay", "Wojciech", "Kraśnik", "Świadek", 161, "Świadek", "Zeznał o długu 3 złp P. Koczanowskiego.", "Zogai [?]"),
    ("Koczanowski", "Tomasz", "Kraśnik", "Szewc / Dłużnik", 161, "Wzmiankowany", "Miał oddać 3 złp W. Dubielowicowi i S. Szymurze."),
    ("Dubielowic", "Walenty", "Kraśnik", "Wierzyciel", 161, "Wierzyciel", "Wzmiankowany przy długu 3 złp."),
    ("Szymura", "Stanisław", "Kraśnik", "Ławnik / Wierzyciel", 161, "Wierzyciel", "Wzmiankowany przy długu 3 złp."),
    ("Gajowczyk", "Wojciech", "Budzyń", "Poddany z Budzynia", 161, "Aktor / Powód", "Spór z A. Janaszkówną o kradzież z komory."),
    ("Janaszkówna", "Anna", "Kraśnik", "Pozwana", 161, "Pozwana", "Pozwana przez W. Gajowczyka."),
    ("Gajowczyk", "Andrzej", "Kraśnik", "Pozwany", 161, "Uwolniony", "Uwolniony z zarzutu podpalenia z pozwu S. Mazura."),
    ("Mazur", "Stanisław", "Budzyń", "Aktor / Powód", 161, "Aktor / Powód", "Oskarżył A. Gajowczyka o podpalenie."),
    ("Maraszek", "Augustyn", "Kraśnik", "Świadek", 161, "Świadek", "Świadek na rzecz A. Gajowczyka."),
    ("Kierdat", "Stanisław", "Kraśnik", "Świadek", 161, "Świadek", "Świadek na rzecz A. Gajowczyka."),
    ("Więzikowic", "Szymon", "Kraśnik", "Ławnik kraśnicki", 161, "Aktor / Powód", "Wyrok na 8 złp przeciw młynarzowi W. Łazińskiemu."),
    ("Łaziński", "Wojciech", "Kraśnik", "Młynarz", 161, "Pozwany", "Skazany na 8 złp dla Sz. Więzikowica."),

    # #162
    ("Młynarz", "Jan", "Stróża", "Poddany ze Stróży / Dłużnik", 162, "Dłużnik", "Zeznał dług 40 złp Żydowi Markowi Ularowskiemu."),
    ("Ularowski", "Marek", "Kraśnik", "Żyd / Arendarz kraśnicki", 162, "Wierzyciel", "Wierzyciel Jana Młynarza ze Stróży na 40 złp."),
    ("Korzennik", "Eliasz", "Kraśnik", "Żyd kraśnicki", 162, "Protestujący / Poszkodowany", "Protestacja o pijacki tumult antyżydowski poddanych na Rynku."),
    ("Łukasik", "Wawrzyniec", "Kraśnik (Okolica)", "Poddany Sędziego Ziemskiego", 162, "Sprawca tumultu", "Uczestniczył w tumulcie antyżydowskim 13 I 1675 r."),
    ("Wójcik", "Wojciech", "Kraśnik (Okolica)", "Poddany Sędziego Ziemskiego", 162, "Sprawca tumultu", "Uczestniczył w tumulcie antyżydowskim."),
    ("Wójcik", "Walenty", "Kraśnik (Okolica)", "Poddany Sędziego Ziemskiego", 162, "Sprawca tumultu", "Uczestniczył w tumulcie antyżydowskim."),

    # #163
    ("Korzennik", "Eliasz", "Kraśnik", "Żyd kraśnicki", 163, "Obdukowany", "Obdukcja rany lewej ręki i podartego żupana po tumulcie."),
    ("Jaworski", "Jakub", "Kraśnik", "Sługa miejski", 163, "Obdukowany", "Obdukcja rany nad lewym okiem zadanej przez Gonską."),
    ("Gonska", "Gonska", "Kraśnik", "Mieszczka / Sprawczyni pobicia", 163, "Obwiniona", "Pobiła kijem sługę miejskiego J. Jaworskiego.", "Gąskowa [?]"),
    ("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Egzaktor miejski", 163, "Manifestant", "Manifestacja z A. Foxem przeciw burmistrzowi A. Chmielowskiemu."),
    ("Fox", "Aleksander", "Kraśnik", "Egzaktor miejski", 163, "Manifestant", "Kolega S. Nawrockiego w egzekucji podatkowej."),
    ("Chmielowski", "Antoni", "Kraśnik", "Burmistrz kraśnicki", 163, "Pozwany w manifestacji", "Oskarżony przez egzaktorów o brak pomocy sług miejskich.", "Chmielowicz [?]"),

    # #164
    ("Koczanowski", "Tomasz", "Kraśnik", "Szewc", 164, "Kontumax", "Skazany zaocznie na 12 złp dla rzeźnika Żyda Feliksa."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd / Rzeźnik (Lanio)", 164, "Aktor / Wierzyciel", "Pozwał T. Koczanowskiego o 12 złp."),
    ("Gajowczyk", "Wojciech", "Budzyń", "Poddany z Budzynia", 164, "Aktor / Powód", "Spór z A. Janaszkówną i Sz. Kowaczkiem."),
    ("Janaszkówna", "Anna", "Kraśnik", "Pozwana", 164, "Pozwana", "Spór z W. Gajowczykiem."),
    ("Kowaczek", "Szymon", "Kraśnik", "Pozwany", 164, "Pozwany", "Spór z W. Gajowczykiem."),
    ("Krupkowa", "Jadwiga", "Kraśnik", "Aktorka / Powódka", 164, "Aktorka / Powódka", "Spory przeciw T. Jajczykowi i Kłopotowej o służących."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Pozwany", 164, "Pozwany", "Pozwany przez J. Krupkową o wygnanie dziewczyny."),
    ("Kłopot", "Sebastian", "Kraśnik", "Mąż Kłopotowej", 164, "Wzmiankowany", "Jego żona pozwana przez J. Krupkową."),

    # #165
    ("Wilczek", "Jan", "Kraśnik", "Czeladnik młynarski", 165, "Świadek", "Zeznał o uderzeniu Żyda Abrama przez Panka we młynie."),
    ("Abram", "Abram", "Kraśnik", "Żyd kraśnicki", 165, "Strona", "Pobity przez Panka we młynie."),
    ("Panek", "Andrzej", "Kraśnik", "Sprawca pobicia", 165, "Obwiniony", "Uderzył Żyda Abrama pięścią we młynie."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd / Rzeźnik", 165, "Aktor / Powód", "Sprawy z T. Koczanowskim i W. Wojtaszkiem."),
    ("Koczanowski", "Tomasz", "Kraśnik", "Szewc", 165, "Pozwany", "Nakaz zapłaty Żydowi Feliksowi pod winą wieży Krakowskiej."),
    ("Wojtaszek", "Wojciech", "Kraśnik", "Czeladnik / Kontumax", 165, "Kontumax", "Kontumacja z pozwu Żyda Feliksa.", "Woytaszek"),
    ("Baranowicz", "Franciszek", "Kraśnik", "Bedel przysięgły", 165, "Bedel sądowy", "Relacja z pozwu W. Wojtaszka."),

    # #166
    ("Feliks", "Feliks", "Kraśnik", "Żyd / Rzeźnik", 166, "Aktor / Powód", "Uwolnienie A. Tokarzowej z jego pozwu."),
    ("Tokarzowa", "Anna", "Kraśnik", "Wdowa", 166, "Pozwana / Uwolniona", "Uwolniona z pozwu Żyda Feliksa po przysiędze."),
    ("Kępka", "Maciej", "Kraśnik", "Pozwany", 166, "Pozwany", "Dylacja z Piwowarem."),
    ("Kłopotowa", "Ewa", "Kraśnik", "Wdowa po Janie Kłopocie / Świadek", 166, "Świadek", "Zeznała dla T. Jajczyka o dziewczynie."),
    ("Kłopotowa", "Zofia", "Kraśnik", "Żona Szczepana Kłopota / Świadek", 166, "Świadek", "Zeznała dla T. Jajczyka o dziewczynie u Bartoszowej."),
    ("Kłopot", "Szczepan", "Kraśnik", "Mąż Zofii", 166, "Małżonek", "Mąż Zofii Kłopotowej."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Zlecający świadectwo", 166, "Strona", "Spór z Bartoszową Kłopotową o dziewczynę."),

    # #167
    ("Mazurek", "Tomasz", "Kraśnik", "Świadek", 167, "Świadek", "3. świadek w sprawie T. Jajczyka o dziewczynę."),
    ("Jajczyk", "Tomasz", "Kraśnik", "Aktor / Powód", 167, "Aktor / Powód", "Wyrok o wydanie dziewczyny Marianny pod vadium 20 grzywien."),
    ("Tokarz", "Jan", "Kraśnik", "Aktor / Pokrzywdzony", 167, "Aktor / Pokrzywdzony", "Wyrok przeciw M. Ryczywołkowi o kradzież z komory."),
    ("Ryczywołek", "Marcin", "Kraśnik", "Pozwany / Skazany", 167, "Skazany", "Skazany na tydzień więzienia na Ratuszu i 5 grzywien na szpital."),

    # #168
    ("Ryczywołek", "Marcin", "Kraśnik", "Wygnany z miasta", 168, "Skazany / Wygnany", "Skazany na wygnanie z miasta i przedmieść."),
    ("Wilczek", "Bartłomiej", "Kraśnik", "Młynarz / Kontumax", 168, "Kontumax", "Skazany zaocznie z pozwu młynarza W. Łazińskiego."),
    ("Łaziński", "Wojciech", "Kraśnik", "Młynarz", 168, "Aktor / Powód", "Uzyskał kontumację przeciw B. Wilczkowi."),
    ("Kłopotowa", "Jadwiga", "Kraśnik", "Wdowa po Bartłomieju", 168, "Aktorka / Powódka", "Spór z S. Kłopotem o chłopca i dziewczynę."),
    ("Kłopot", "Sebastian", "Kraśnik", "Pozwany", 168, "Pozwany", "Nakaz stawienia chłopca i dziewczyny."),
    ("Duryc", "Marcin", "Kraśnik", "Rękojmia", 168, "Rękojmia", "Poręczył za M. Ryczywołka.", "Duraj [?]"),
    ("Jajczyk", "Tomasz", "Kraśnik", "Rękojmia", 168, "Rękojmia", "Poręczył za M. Ryczywołka."),
    ("Kowalik", "Wawrzyniec", "Kraśnik", "Rękojmia (alias Owczarek)", 168, "Rękojmia", "Poręczył za M. Ryczywołka.", "Owczarek"),
    ("Tokarz", "Wojciech", "Kraśnik", "Przechowawca rzeczy", 168, "Wzmiankowany", "U niego złożono pod aresztem rzeczy w sprawie Ryczywołka."),

    # #169
    ("Ogonek", "Piotr", "Kraśnik", "Kotlarz", 169, "Aktor / Powód", "Wielki proces przeciw Żydowi M. Chai o banię (90 złp) i słodownię (70 złp)."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 169, "Pozwany", "Pozwany przez P. Ogonka o zniszczenie bani i słodowni."),

    # #170
    ("Ogonek", "Piotr", "Kraśnik", "Kotlarz", 170, "Aktor / Powód", "Żądał 90 złp za banię i 30 złp rocznie za słodownię."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 170, "Pozwany", "Bronił się kontraktem na 70 złp i długiem 40 złp Ogonka."),

    # #171
    ("Tkaik", "Jan", "Kraśnik", "Aktor / Powód", 171, "Aktor / Powód", "Proces z S. Pietrakowskim o skopanie ciężarnej żony.", "Tkaczyk [?]"),
    ("Pietrakowski", "Sebastian", "Kraśnik", "Pozwany / Skazany", 171, "Skazany", "Skazany na tydzień więzienia i 10 grzywien za pobicie ciężarnej.", "Piotrowski [?]"),
    ("Bambina", "Dorota", "Kraśnik", "Mieszczka kraśnicka / Pozwana", 171, "Pozwana", "Proces miasta o wzniecenie pożaru i spalenie Kraśnika w 1678 r.", "Bąkowa [?]"),
    ("Dziwanowski", "Wojciech", "Kraśnik", "Zięć D. Bambiny / Pozwany", 171, "Pozwany", "Proces miasta o pożar Kraśnika w 1678 r."),
    ("Stępkowski", "Jakub", "Kraśnik", "Podstarości kraśnicki", 171, "Podstarości obecny", "Obecny przy sądzie o spalenie miasta w 1678 r."),

    # #172
    ("Dziwanowski", "Wojciech", "Kraśnik", "Pozwany / Skazany", 172, "Skazany", "Przysiągł o niewinności, lecz zasądzony na 200 złp z gruntów dla pogorzelców."),
    ("Bambina", "Dorota", "Kraśnik", "Pozwana / Skazana", 172, "Skazana", "Zasądzona na 200 złp dla pogorzelców Kraśnika."),
    ("Karczewski", "Jan", "Kraśnik / Halicz", "Kasztelan halicki / Pan dziedziczny", 172, "Pan dziedziczny", "Według jego deklaracji zasądzono 200 złp dla pogorzelców."),
    ("Lisek", "Jakub", "Kraśnik", "Kontumax / Pozwany", 172, "Kontumax / Pozwany", "Spór z J. Kłopotkiem."),
    ("Kłopotek", "Jan", "Kraśnik", "Aktor / Powód", 172, "Aktor / Powód", "Pozwał J. Liska."),
    ("Chudek", "Anna", "Kraśnik", "Aktorka / Powódka", 172, "Aktorka / Powódka", "Dylacja na świadków.", "Chudzik [?]"),

    # #173
    ("Kołodziej", "Piotr", "Kraśnik (Przedmieście)", "Przedmieszczanin", 173, "Protestujący / Powód", "Protestacja i wizja szkody w zbożu przeciw Aurelkowi."),
    ("Aurelko", "Aurelko", "Kraśnik", "Pozwany", 173, "Pozwany", "Pozwany przez P. Kołodzieja o szkodę w zbożu.", "Gawrelko [?]"),
    ("Janaszkowic", "Ubald", "Kraśnik", "Wójt kraśnicki", 173, "Wójt zlecający wizję", "Zlecił wizję szkody P. Kołodzieja."),
    ("Czarowicz", "Paweł", "Kraśnik", "Ławnik przysięgły", 173, "Ławnik / Wizjator", "Wizja szkody P. Kołodzieja."),
    ("Paichowic", "Tomasz", "Kraśnik", "Ławnik przysięgły", 173, "Ławnik / Wizjator", "Wizja szkody P. Kołodzieja."),
    ("Gąskowa", "Gąskowa", "Kraśnik", "Wdowa / Protestująca", 173, "Protestująca", "Protestacja przeciw M. Piekarkiewiczowi o zabicie wieprza.", "Gęskowa [?]"),
    ("Piekarkiewicz", "Maciej", "Kraśnik", "Mieszczanin kraśnicki", 173, "Pozwany w protestacji", "Oskarżony przez wdowę Gąskową.", "Piekarczyk [?]"),

    # #174
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik dawny (Scabinus antiquus)", 174, "Ławnik", "Wpisany w elekcji 1679 r."),
    ("Balusik", "Sebastian", "Kraśnik", "Ławnik / Cechmistrz tkaczy", 174, "Ławnik / Cechmistrz tkaczy", "Wybrany cechmistrzem tkaczy (Archimagister Textorum) w 1679 r."),
    ("Szymura", "Jan", "Kraśnik", "Ławnik dawny", 174, "Ławnik", "Wpisany w elekcji 1679 r."),
    ("Słomkowski", "Paweł", "Kraśnik", "Ławnik dawny", 174, "Ławnik", "Wpisany w elekcji 1679 r."),
    ("Paichowic", "Tomasz", "Kraśnik", "Ławnik / Cechmistrz kuśnierzy", 174, "Ławnik / Cechmistrz kuśnierzy", "Wybrany cechmistrzem kuśnierzy (Archimagister Pellionum) w 1679 r."),
    ("Kosiński", "Piotr", "Kraśnik", "Ławnik dawny", 174, "Ławnik", "Wpisany w elekcji 1679 r."),
    ("Szymura", "Stanisław", "Kraśnik", "Ławnik dawny", 174, "Ławnik", "Wpisany w elekcji 1679 r."),
    ("Sitarski", "Marcin", "Kraśnik", "Burmistrz (Proconsul) / Cechmistrz szewców", 174, "Burmistrz / Cechmistrz szewców", "Prokonsul i cechmistrz szewców w 1679 r."),
    ("Chmarowic", "Paweł", "Kraśnik", "Rajca / Cechmistrz krawców", 174, "Rajca / Cechmistrz krawców", "Wybrany cechmistrzem krawców (Archimagister Sartorum) w 1679 r.", "Gmarowicz [?]"),
    ("Fox", "Grzegorz", "Kraśnik", "Ławnik / Cechmistrz kowali", 174, "Ławnik / Cechmistrz kowali", "Wybrany cechmistrzem kowali (Archimagister Fabrorum) w 1679 r."),
    ("Kołodziejczyk", "Wojciech", "Kraśnik", "Egzaktor miejski", 174, "Egzaktor miejski", "Wybrany egzaktorem przez pospólstwo w 1679 r.")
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

with open("gen_data_j21_part7.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part7.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
