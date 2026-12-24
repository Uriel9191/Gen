# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part8.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part9.json", "r", encoding="utf-8") as f:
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
    # #201
    ("Różyński", "Paweł", "Kraśnik", "Mieszczanin / Aktor", 201, "Aktor / Powód", "Spór z Tomaszem Jaszkiem [Tchórzowskim?]."),
    ("Płazowa", "Zofia", "Kraśnik", "Mieszczanka / Protestująca", 201, "Protestująca", "Protestacja o rzeczy zrabowane pod czas ognia w nocy.", "Płaszkowa [?]"),
    ("Panek", "Andrzej", "Kraśnik", "Mieszczanin / Aktor", 201, "Aktor / Powód", "Spór z Tomaszem Jaszkiem o żyto i słomę."),
    ("Jaszek", "Tomasz", "Kraśnik", "Mieszczanin / Pozwany", 201, "Pozwany", "Nakaz przysięgi ad Imaginem Crucifixi w sporze z A. Pankiem.", "Tchórzowski [?]"),
    ("Kogay", "Wojciech", "Kraśnik", "Mieszczanin / Pozwany", 201, "Pozwany (Contumax)", "Contumax z instancji Szymona."),
    ("Bachowski", "Jan", "Kraśnik", "Mieszczanin / Pozwany", 201, "Pozwany (Contumax)", "Contumax z instancji Wawrzyńca Łątkowskiego.", "Bąkowski [?]"),
    ("Łątkowski", "Wawrzyniec", "Kraśnik", "Sąsiad / Powód", 201, "Powód", "Instancja przeciw Janowi Bachowskiemu.", "Rzątkowski [?]"),

    # #202
    ("Łazowic", "Jakub", "Kraśnik", "Żyd kraśnicki", 202, "Skarżący", "Skarga o kradzież szafy wina.", "Łazowicki [?]"),

    # #203
    ("Dąbkowski", "Szymon", "Kraśnik", "Mieszczanin", 203, "Aktor / Powód", "Sprawa przeciwko Wojciechowi Kogayowi."),
    ("Moskowic", "Esko", "Kraśnik", "Żyd kraśnicki", 203, "Aktor / Powód", "Sprawa przeciwko Wojciechowi Kogayowi.", "Grocho [?], Kozłowicz [?]"),
    ("Kogay", "Wojciech", "Kraśnik", "Mieszczanin / Pozwany", 203, "Pozwany (Contumax)", "Trzykrotna kontumacja z instancji Eska Moskowica."),
    ("Janowski", "Jakub", "Kraśnik", "Sługa / Relator", 203, "Relator", "Relacja w sprawie Walentego Wąsowicza oraz Wojciecha Kogaya."),
    ("Wąsowicz", "Walenty", "Kraśnik", "Mieszczanin / Pozwany", 203, "Pozwany", "Upadek sprawy z relacji Jakuba Janowskiego.", "Wąsiewicz [?]"),
    ("Kozłowicz", "Grocho", "Kraśnik", "Żyd kraśnicki", 203, "Powód", "Instancja przeciwko Wojciechowi Kogayowi.", "Grochowicz [?]"),

    # #204
    ("Moszek", "Mosiek", "Kraśnik", "Żyd kraśnicki", 204, "Powód / Pogorzelec", "Instancja w sprawie zeznań o pożarze jego komory i kramnicy."),
    ("Niedźwionek", "Jan", "Kraśnik", "Pracowity / Świadek", 204, "Świadek 1", "Zeznanie o ratowaniu kramnicy u Żyda Mośka podczas pożaru."),
    ("Skrzypek", "Maciej", "Kraśnik", "Sąsiad / Świadek", 204, "Świadek 2", "Zeznanie o ratowaniu rzeczy na podwórzu Mośka i znalezieniu kawałków kożucha."),
    ("Paluch", "Jadwiga", "Kraśnik", "Wdowa / Świadek", 204, "Świadek 3", "Zeznanie o kawałkach kożucha z krwią na klepisku.", "Paluchowa, Paluchowiczowa [?]"),
    ("Jagiełło", "Szymon", "Kraśnik", "Pracowity / Świadek", 204, "Świadek 4", "Zeznanie o wybieraniu pogorzeliska na klepisku przed Mośkiem.", "Jagiełłowicz [?]"),

    # #205
    ("Łatka", "Wojciech", "Kraśnik", "Garncarz miejski", 205, "Świadek 5", "Zeznanie o kawałkach futra przy budowie nowego browaru u Mośka.", "Mularz [?]"),
    ("Anton", "Grzegorz", "Kraśnik", "Mieszczanin", 205, "Aktor / Powód", "Spór z Anną Kazimierzówną o pobicie (dylacja)."),
    ("Kazimierzówna", "Anna", "Kraśnik", "Mieszczanka", 205, "Pozwana", "Sprawa z Grzegorzem Antonem o pobicie."),
    ("Siopel", "Szymon", "Sandomierz", "Mieszczanin sandomierski", 205, "Aktor / Powód", "Spór z Tomaszem Pąskiewiczem o 50 złp za kopę skór baranich.", "Sopel [?]"),
    ("Pąskiewicz", "Tomasz", "Kraśnik", "Mieszczanin", 205, "Pozwany", "Nakaz zapłaty 50 złp Szymonowi Sioplowi.", "Pąskowic [?]"),
    ("Kozłowski", "Kazimierz", "Kraśnik", "Mieszczanin", 205, "Strona sprawy", "Wzmiankowany w tytule sprawy sądowej.", "Kosowski [?]"),

    # #206
    ("Żytkowic", "Jan", "Kraśnik", "Mieszczanin", 206, "Aktor / Powód", "Dekret o porwaną czapkę w domu przeciwko Woźnicy.", "Łytkowic [?]"),
    ("Woźnica", "Bartłomiej", "Kraśnik", "Mieszczanin", 206, "Pozwany", "Nakaz oddania czapki i przeprosin Janowi Żytkowicowi.", "Boznica [?]"),
    ("Homiczy", "Sobestian", "Kraśnik", "Mieszczanin", 206, "Aktor / Powód", "Skarga na Wawrzyńca Żytkowica o zadanie złodziejstwa.", "Homicz [?]"),
    ("Żytkowic", "Wawrzyniec", "Kraśnik", "Mieszczanin", 206, "Pozwany", "Spory z S. Homiczym oraz P. Norkowskim (nakaz z submisji).", "Łytkowic [?]"),
    ("Norkowski", "Paweł", "Kraśnik", "Mieszczanin / Szlachetny", 206, "Aktor / Powód", "Sprawa z Wawrzyńcem Żytkowicem na mocy submisji."),

    # #207
    ("Pąskiewicz", "Tomasz", "Kraśnik", "Mieszczanin", 207, "Aktor / Powód", "Sprawa przeciw Żydowi Perkowi Koplowi o 50 złp."),
    ("Kopel", "Perek", "Kraśnik", "Żyd kraśnicki", 207, "Pozwany", "Nakaz zapłaty 50 złp T. Pąskiewiczowi pod rygorem więzienia."),
    ("Haia", "Marek", "Kraśnik", "Mieszczanin", 207, "Aktor / Powód", "Sprawa z Wojciechem Kłodkowskim (dylacja).", "Chaja [?]"),
    ("Kłodkowski", "Wojciech", "Kraśnik", "Mieszczanin", 207, "Pozwany", "Dylacja na świadectwo w sprawie z Markiem Haią."),
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 207, "Protestujący / Poszkodowany", "Protestacja przeciwko W. Kudrelikowi o napaść i pobicie przed cmentarzem farnym.", "Klekocki [?]"),
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 207, "Pozwany / Sprawca", "Oskarżony o ciężkie poranienie Sz. Klekowica przed cmentarzem."),
    ("Orzechowski", "Stanisław", "Kraśnik", "Asystent", 207, "Asystent aktora", "Asystował Szymonowi Klekowicowi przy protestacji."),

    # #208
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 208, "Poszkodowany", "Szczegółowa obdukcja ran głowy, ręki i boku zadanych przez W. Kudrelika."),
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 208, "Sprawca", "Wskazany jako sprawca ran w obdukcji Sz. Klekowica."),
    ("Pąskowska", "Dorota", "Kraśnik", "Mieszczanka / Chora w szpitalu", 208, "Poszkodowana", "Obdukcja ciężkich ran zadanych przez męża Pawła Pąskowskiego; leżąca w szpitalu farnym."),
    ("Pąskowski", "Paweł", "Kraśnik", "Mieszczanin", 208, "Mąż / Sprawca", "Oskarżony przez żonę Dorotę o okrutne pobicie i skopanie."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 208, "Ławnik delegowany", "Dokonał obdukcji Doroty Pąskowskiej w szpitalu farnym.", "Palusiewicz [?]"),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 208, "Ławnik delegowany", "Dokonał obdukcji Doroty Pąskowskiej w szpitalu farnym."),

    # #209
    ("Pąskowska", "Dorota", "Kraśnik", "Mieszczanka", 209, "Poszkodowana", "Skarga w szpitalu na brak ratunku w wielkim bólu."),
    ("Haia", "Marek", "Kraśnik", "Mieszczanin", 209, "Aktor / Powód", "Spór z Janem Łuką (dylacja do środy)."),
    ("Łuka", "Jan", "Kraśnik", "Mieszczanin", 209, "Pozwany", "Spór z Markiem Haią."),
    ("Szewczyk", "Jakub", "Kraśnik", "Mieszczanin", 209, "Aktor / Powód", "Spór z Pawłem Szadzikiem o 16 złp.", "Szewc [?]"),
    ("Szadzik", "Paweł", "Kraśnik", "Mieszczanin", 209, "Pozwany", "Spór z Jakubem Szewczykiem o 16 złp.", "Kładzik [?]"),
    ("Rynek", "Wojciech", "Kraśnik", "Mieszczanin", 209, "Aktor / Powód", "Spór z Wawrzyńcem Kiełbaską o pobicie i siekierę.", "Dynek [?]"),
    ("Kiełbaska", "Wawrzyniec", "Kraśnik", "Mieszczanin", 209, "Pozwany", "Spór z Wojciechem Rynkiem o siekierę i komorne.", "Kucharek [?]"),

    # #210
    ("Stary", "Marcin", "Kraśnik", "Brat suplikanta", 210, "Wzmiankowany", "Pośrednik pożyczki 40 złp na jarmarku w Wąwolnicy/Lublinie."),
    ("Kamocki", "Jan", "Kraśnik (Okolica)", "Wierzyciel / Szlachetny", 210, "Wierzyciel", "Płatności i pożyczki zaciągane u P. Kamockiego na utrzymanie ojca."),
    ("Lublowska", "Zofia", "Kraśnik", "Wierzycielka", 210, "Wierzycielka", "Wzmiankowana w rozliczeniu długów rodzinnych."),
    ("Mięboski", "Wojciech", "Kraśnik", "Wzmiankowany", 210, "Wzmiankowany", "Wzmiankowany w rozliczeniu długów rodzinnych."),

    # #211
    ("Kamocki", "Jan", "Kraśnik (Okolica)", "Wierzyciel / Szlachetny", 211, "Wierzyciel", "Kolejne 30 złp wzięte od P. Kamockiego dla ojca."),

    # #212
    ("Szygowski", "Stanisław Szymon", "Kraśnik", "Mieszczanin", 212, "Strona ugody", "Ugoda z bratem W. Bzurkowskim o odbudowę domu po pożarze za 200 złp."),
    ("Szygowska", "Dorota", "Kraśnik", "Mieszczanka", 212, "Strona ugody", "Żona Stanisława Szymona Szygowskiego w ugodzie o dom."),
    ("Bzurkowski", "Wojciech", "Kraśnik", "Mieszczanin", 212, "Strona ugody", "Zezwala Szygowskim na zabudowę wspólnego placu.", "Bzurowski [?]"),
    ("Bzurkowska", "Ewa", "Kraśnik", "Mieszczanka", 212, "Strona ugody", "Żona Wojciecha Bzurkowskiego w ugodzie o dom."),

    # #213
    ("Turek", "Szaja", "Kraśnik", "Żyd kraśnicki", 213, "Strona świadectwa", "Kłótnia i uderzenie przed komorą."),
    ("Sędzicki", "Grzegorz", "Kraśnik", "Mieszczanin", 213, "Świadek", "Zeznanie w sprawie Żyda Szai Turka.", "Sędziński [?]"),
    ("Homiczy", "Sobestian", "Kraśnik", "Mieszczanin", 213, "Aktor / Powód", "Wygrana sprawa o obelgę przeciwko Janowi Grzymale."),
    ("Grzymała", "Jan", "Kraśnik", "Mieszczanin", 213, "Pozwany / Skazany", "Skazany na 5 grzywien na szpital i odwołanie obelgi.", "Grzymski [?]"),
    ("Kiełbaska", "Wawrzyniec", "Kraśnik", "Mieszczanin", 213, "Aktor / Powód", "Spór z Wojciechem Rynkiem o siekierę."),
    ("Rynek", "Wojciech", "Kraśnik", "Mieszczanin", 213, "Pozwany", "Nakaz przysięgi oczyszczającej w sprawie siekiery."),

    # #214
    ("Janek", "Stanisław", "Kraśnik", "Mieszczanin", 214, "Aktor / Powód", "Sprawa przeciwko W. Rynkowi o niestawienie się na służbę.", "Jasiek [?]"),
    ("Rynek", "Wojciech", "Kraśnik", "Mieszczanin / Służący", 214, "Pozwany / Skazany", "Skazany na 2 niedziele więzienia i wystawienie parobka."),
    ("Szewczyk", "Jakub", "Kraśnik", "Mieszczanin", 214, "Aktor / Powód", "Spór z Grzegorzem Szadzikiem o 16 złp."),
    ("Szadzik", "Grzegorz", "Kraśnik", "Mieszczanin", 214, "Pozwany", "Przyznał dług 16 złp i powołał się na zapis u W. Kiełbaski.", "Kładzik [?]"),
    ("Kiełbaska", "Wawrzyniec", "Kraśnik", "Mieszczanin", 214, "Dłużnik / Strona", "Nakaz zapłaty 6 złp na kwietną niedzielę."),
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 214, "Aktor / Powód", "Skarga na W. Kudrelika o pobicie w rękę i krzyż."),
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 214, "Pozwany", "Dylacja do środy na świadków w sprawie bójki."),

    # #215
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 215, "Instancja / Poszkodowany", "Zeznania świadków o porąbaniu go szablą na cmentarzu."),
    ("Różyński", "Jakub", "Kraśnik", "Młodzieniec / Świadek", 215, "Świadek 1", "Szczegółowe zeznanie o bójce u ślusarza i porąbaniu Klekowica na cmentarzu."),
    ("Babiński", "Sobestian", "Kraśnik", "Ławnik przysięgły", 215, "Świadek 2", "Zeznanie o hałasie i gwałcie około kościoła farnego.", "Babusiński [?]"),
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 215, "Sprawca", "Wskazany przez świadków jako sprawca ataku szablą."),
    ("Sławicki", "Stanisław", "Kraśnik", "Mieszczanin", 215, "Wzmiankowany", "Z jego domu wyszedł J. Różyński przed bójką.", "Stawicki [?]"),

    # #216
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 216, "Aktor / Powód", "Dekret sądowy przeciwko W. Kudrelikowi."),
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 216, "Pozwany / Skazany", "Uznany winnym zbezczeszczenia cmentarza i poranienia szablą."),

    # #217
    ("Kudrelik", "Wojciech", "Kraśnik", "Mieszczanin", 217, "Skazany", "Wyrok: 2 niedziele wieży pańskiej, 6 grzywien wosku, 10 grzywien dla aktora, 6 dla sądu, balwierz."),
    ("Klekowic", "Szymon", "Kraśnik", "Młodzieniec", 217, "Aktor / Poszkodowany", "Przyznano mu 10 grzywien odszkodowania i pokrycie kosztów leczenia."),
    ("Żytkowic", "Wawrzyniec", "Kraśnik", "Mieszczanin", 217, "Protestujący", "Protestacja przeciwko W. Poleckiemu o niestawiennictwo."),
    ("Polecki", "Wojciech", "Kraśnik", "Mieszczanin", 217, "Pozwany (Contumax)", "Odmówił stawiennictwa przed sądem."),
    ("Trzebaśkiewicz", "Maciej", "Kraśnik", "Opiekun dóbr", 217, "Aktor / Opiekun", "Spór z pupilami S. Kawrockiego o 20 złp długu.", "Trzebański [?]"),
    ("Kawrocki", "Stanisław", "Kraśnik", "Zmarły mieszczanin", 217, "Ojciec pupilów", "Jego pupile pozwani o 20 złp przez M. Trzebaśkiewicza."),

    # #218
    ("Gonerowa", "Gonerowa", "Kraśnik", "Żydówka kraśnicka", 218, "Instancja", "Instancja w sprawie zeznań o awanturze z Sardsikiem."),
    ("Krawiec", "Berek", "Kraśnik", "Żyd / Krawiec", 218, "Strona / Poszkodowany", "Szamotanie z Sardsikiem o laskę przed domem Dawida."),
    ("Sardsik", "Adam", "Kraśnik", "Mieszczanin", 218, "Sprawca / Strona", "Szamotanie z Berkiem Krawcem i innymi Żydami z kijem.", "Sardzik [?], Sędzicki [?]"),
    ("Miedzionek", "Miedzionek", "Kraśnik", "Mieszczanin", 218, "Świadek / Uczestnik", "Wybiegł z domu podczas awantury z Żydami.", "Miedziorek [?]"),
    ("Dawid", "Dawid", "Kraśnik", "Żyd kraśnicki", 218, "Wzmiankowany", "Przed jego domem Sardsik groził Żydom kijem."),

    # #219
    ("Krawiec", "Małgorzata", "Kraśnik", "Wdowa po Macieju Krawcu", 219, "Świadek 2", "Zeznanie o kłótni Sardsika z Miedzionkiem i Żydami w domu Berka Krawca.", "Krawcowa"),
    ("Krawiec", "Berek", "Kraśnik", "Żyd / Krawiec", 219, "Gospodarz domu", "W jego domu doszło do hałasu między Sardsikiem a Miedzionkiem."),
    ("Sardsik", "Adam", "Kraśnik", "Mieszczanin", 219, "Uczestnik bójki", "Groził Miedzionkowi i wadził się z Żydami."),
    ("Miedzionek", "Miedzionek", "Kraśnik", "Mieszczanin", 219, "Uczestnik bójki", "Kłótnia z Sardsikiem i Żydówką krawcową."),

    # #220
    ("Opacki", "Wojciech", "Kraśnik", "Mieszczanin", 220, "Pozwany (Contumax)", "Contumax z powództwa Wawrzyńca Żytkowica."),
    ("Żytkowic", "Wawrzyniec", "Kraśnik", "Mieszczanin", 220, "Powód", "Protestacja przeciwko W. Opackiemu."),
    ("Sługocki", "Jakub", "Kraśnik", "Sługa sądowy", 220, "Relator", "Złożył relację z pozwu W. Opackiego."),
    ("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Wójt i sędzia kraśnicki", 220, "Sprzedający", "Sprzedaż gruntu na Podlesiu na rzecz Grzegorza Guckiego."),
    ("Janaszkowicowa", "Róża", "Kraśnik (Podlesie)", "Wójtowa / Sprzedająca", 220, "Sprzedająca", "Współsprzedająca grunt na Podlesiu z mężem Wojciechem."),
    ("Janaszkowic", "Paweł", "Kraśnik (Podlesie)", "Słodownik (zmarły)", 220, "Poprzedni właściciel", "Po nim odziedziczony/nabyty grunt na Podlesiu."),
    ("Gucki", "Grzegorz", "Kraśnik (Podlesie)", "Mieszczanin / Nabywca", 220, "Kupujący", "Nabywca gruntu na Podlesiu od wójta Janaszkowica.", "Łucki [?]"),

    # #221
    ("Janaszkowic", "Wojciech", "Kraśnik (Podlesie)", "Wójt i sędzia kraśnicki", 221, "Sprzedający", "Pokwitowanie 600 złp za grunt na Podlesiu."),
    ("Gucki", "Grzegorz", "Kraśnik (Podlesie)", "Mieszczanin / Nabywca", 221, "Kupujący", "Zapłacił 600 złp za grunt na Podlesiu."),
    ("Starzyńska", "Ewa", "Kraśnik", "Wdowa po Stanisławie Starzyńskim", 221, "Sprzedająca", "Sprzedała zrujnowany domek na Furcie Klasztornej Janowi Frankowi.", "Strasyńska [?]"),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 221, "Opiekun / Urzędnik", "Asystował jako opiekun Ewie Starzyńskiej przy sprzedaży domu."),
    ("Walczyński", "Stanisław", "Kraśnik", "Ławnik przysięgły", 221, "Urzędnik sądu", "Ławnik przyjmujący zeznanie sprzedaży domu."),
    ("Frank", "Jan", "Kraśnik", "Mieszczanin", 221, "Kupujący", "Kupił domek od Ewy Starzyńskiej.", "Franek [?]"),

    # #222
    ("Starzyńska", "Ewa", "Kraśnik", "Wdowa", 222, "Sprzedająca / Wierzycielka", "Otrzymała 90 złp oraz zapis 10 złp i dożywocie izby."),
    ("Frank", "Jan", "Kraśnik", "Mieszczanin", 222, "Kupujący / Dłużnik", "Kupił dom za 90 złp i asekurował 10 złp dla E. Starzyńskiej."),
    ("Frankowa", "Jadwiga", "Kraśnik", "Mieszczanka", 222, "Kupująca", "Żona Jana Franka w zakupie domu przy Furcie Klasztornej."),
    ("Moskowic", "Grocho", "Kraśnik", "Żyd kraśnicki", 222, "Aktor / Powód", "Sprawa przeciwko W. Kogayowi o nieoddanie długu."),
    ("Kogay", "Wojciech", "Kraśnik", "Mieszczanin", 222, "Pozwany", "Skazany na zapłatę długu pod rygorem egzekucji."),

    # #223
    ("Kozłowic", "Grocho", "Kraśnik", "Żyd kraśnicki", 223, "Protestujący", "Protestacja przeciwko W. Żytkowicowi o wyzwanie od złodziei."),
    ("Żytkowic", "Wawrzyniec", "Kraśnik", "Mieszczanin", 223, "Pozwany / Aktor", "Protestowany przez Żyda Grocha; powód przeciw W. Poleckiemu."),
    ("Polecki", "Wojciech", "Kraśnik", "Mieszczanin", 223, "Pozwany", "Skazany za uporczywe niestawiennictwo przed sądem."),
    ("Szynkowski", "Paweł", "Kraśnik", "Mieszczanin", 223, "Aktor / Powód", "Spór z Kawrocką o 4 złp za słoninę."),
    ("Kawrocka", "Jadwiga", "Kraśnik", "Mieszczanka", 223, "Pozwana", "Spór z P. Szynkowskim o 4 złp za słoninę."),

    # #224
    ("Chaimowicz", "Marek", "Lublin", "Żyd lubelski / Kupiec", 224, "Protestujący", "Protestacja przeciwko furmanowi z Lublina o kradzież śledzi w drodze do Turobina."),
    ("Niewierowski", "M.", "Lublin", "Furman lubelski", 224, "Pozwany / Sprawca", "Oskarżony o kradzież śledzi z beczki podczas transportu na jarmark."),
    ("Szebesowski", "Stanisław", "Kraśnik", "Deputowany urzędu", 224, "Rewizor / Urzędnik", "Przeprowadził wizję naruszonej beczki śledzi."),
    ("Norkowski", "Paweł", "Kraśnik", "Deputowany urzędu", 224, "Rewizor / Urzędnik", "Przeprowadził wizję naruszonej beczki śledzi."),
    ("Pączek", "Andrzej", "Olbięcin", "Pracowity / Furman", 224, "Świadek", "Zeznał pod przysięgą o podróży ze śledziami na jarmark do Turobina."),

    # #225
    ("Sadzioszek", "Jan", "Kraśnik", "Mieszczanin", 225, "Aktor / Powód", "Spór z A. Pączkiem o zapłatę 4 złp za beczkę śledzi.", "Sadzioski [?]"),
    ("Pączek", "Andrzej", "Olbięcin", "Pracowity", 225, "Pozwany", "Spór z J. Sadzioszkiem o śledzie (dylacja 12 dni)."),
    ("Sędzicki", "Grzegorz", "Kraśnik", "Mieszczanin", 225, "Aktor / Powód", "Spór z W. Kogayem o 16 złp zadatku na grunta."),
    ("Kogay", "Wojciech", "Kraśnik", "Mieszczanin", 225, "Pozwany", "Spór z G. Sędzickim o 16 złp oraz nakaz egzekucji 40 złp dla Eska Moskowica."),
    ("Moskowic", "Grocho", "Kraśnik", "Żyd kraśnicki", 225, "Aktor / Wierzyciel", "Uzyskał nakaz egzekucji 40 złp na dobrach W. Kogaya.")
]

for m in mentions:
    add_mention(*m)

# Deduplikacja i finalizacja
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

with open("gen_data_j21_part9.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part9.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
