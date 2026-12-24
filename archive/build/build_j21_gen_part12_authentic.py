# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part11.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part12.json", "r", encoding="utf-8") as f:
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
    # #276
    ("Łysak", "M.", "Kraśnik", "Mieszczanin / Świadek", 276, "Świadek 6", "Zeznał o przyznaniu się winiarki Urszuli do zabrania poduszek.", "Łyszczak [?]"),
    ("Karaski", "Wojciech", "Kraśnik", "Mieszczanin", 276, "Instancja", "Sprawa o poduszki z pożaru."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 276, "Oskarżyciel", "Oskarżył Karaskową o zabranie poduszek podczas pożaru."),
    ("Urszula", "Urszula", "Kraśnik", "Winiarka", 276, "Wzmiankowana", "Przyznała wobec świadka, że to ona wzięła poduszki Szmula podczas ognia."),

    # #277
    ("Wigdor", "Wigdor", "Kraśnik", "Starszy żydowski", 277, "Świadek 7", "Zeznał pod przysięgą żydowską o ratowaniu skór wołowych przez Karaskową."),
    ("Karaski", "Wojciech", "Kraśnik", "Mieszczanin", 277, "Pozwany", "Pozwany z żoną przez Żyda Szmula o 4 poduszki wartości 20 złp."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 277, "Aktor / Powód", "Sprawa przeciw W. Karaskiemu o 4 poduszki (20 złp)."),
    ("Urszula", "Urszula", "Kraśnik", "Winiarka", 277, "Stawiona przed sądem", "Przyznała przed sądem sprawę poduszek."),

    # #278
    ("Urszula", "Urszula", "Kraśnik", "Winiarka", 278, "Przyznająca się", "Przyznała dobrowolnie przed sądem, że to ona zabrała 4 poduszki w czasie ognia."),
    ("Ryfka", "Ryfka", "Kraśnik", "Żydówka", 278, "Wzmiankowana", "Wyrzucała rzeczy z komory żydowskiej podczas pożaru."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 278, "Aktor / Powód", "Proces o 4 poduszki."),
    ("Karaski", "Wojciech", "Kraśnik", "Mieszczanin", 278, "Pozwany", "Oczyszczony przez zeznanie winiarki Urszuli."),

    # #279
    ("Karaski", "Wojciech", "Kraśnik", "Mieszczanin", 279, "Uniewinniony", "Uwolniony z żoną dekretem od pretensji Żyda Szmula."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 279, "Aktor / Powód", "Odesłany dekretem do dochodzenia szkody na winiarce Urszuli."),
    ("Urszula", "Urszula", "Kraśnik", "Winiarka", 279, "Pozwana dekretem", "Ma odpowiadać przed sądem za 4 poduszki."),
    ("Piotrowski", "Szymon", "Kraśnik", "Poszkodowany", 279, "Poszkodowany", "Obdukcja ciężkich ran pleców, rąk i nóg zadanych przez ojczyma J. Plewnika."),
    ("Plewnik", "Jakub", "Kraśnik", "Ojczym Sz. Piotrowskiego", 279, "Sprawca", "Oskarżony o pobicie pasierba Sz. Piotrowskiego i jego matki w polu."),
    ("Parobek", "Tomasz", "Kraśnik", "Ławnik przysięgły", 279, "Deputowany do obdukcji", "Dokonał obdukcji ran Szymona Piotrowskiego."),
    ("Grymuszka", "Stanisław", "Kraśnik", "Ławnik przysięgły", 279, "Deputowany do obdukcji", "Dokonał obdukcji ran Szymona Piotrowskiego."),
    ("Janaszkowic", "Wojciech", "Kraśnik", "Wójt i sędzia kraśnicki", 279, "Urzędnik sądu", "Z jego ramienia delegowano ławników na obdukcję."),

    # #280
    ("Piotrowski", "Szymon", "Kraśnik", "Poszkodowany", 280, "Protestujący", "Protestacja przeciw ojczymowi Jakubowi Plewnikowi o obronę siebie i matki."),
    ("Grudniowic", "Jan", "Kraśnik", "Mieszczanin / Poszkodowany", 280, "Poszkodowany", "Obdukcja ran głowy, oczu i ucha po napaści braci Wojciecha i Jana Żydków.", "Grudzień [?]"),
    ("Żydek", "Wojciech", "Kraśnik", "Mieszczanin / Brat", 280, "Sprawca (pryncypał)", "Oskarżony o pobicie Jana Grudniowica na ulicy miejskiej."),
    ("Żydek", "Jan", "Kraśnik", "Mieszczanin / Brat", 280, "Sprawca", "Współuczestnik pobicia Jana Grudniowica."),
    ("Chrzelewski", "Jan", "Kraśnik", "Ławnik przysięgły", 280, "Deputowany do obdukcji", "Dokonał obdukcji Jana Grudniowica."),
    ("Balcerowski", "Sobestian", "Kraśnik", "Ławnik przysięgły", 280, "Deputowany do obdukcji", "Dokonał obdukcji Jana Grudniowica."),

    # #281
    ("Grudniowic", "Jan", "Kraśnik", "Mieszczanin", 281, "Instancja / Poszkodowany", "Dokończenie obdukcji i zeznania 2 świadków o pobiciu na ulicy żydowskiej."),
    ("Konopacki", "Wojciech", "Kraśnik", "Pracowity / Świadek", 281, "Świadek 1", "Zeznał o pobiciu J. Grudniowica kijem i obuchami przez braci Żydków."),
    ("Markowic", "Stanisław", "Kraśnik", "Mieszczanin", 281, "Współsprawca", "Współuczestnik pobicia Jana Grudniowica na ulicy żydowskiej."),
    ("Gąskowa", "Agnieszka", "Kraśnik", "Uczciwa / Świadek", 281, "Świadek 2", "Potwierdziła zeznanie W. Konopackiego w sprawie J. Grudniowica.", "Gąsiorkowa [?]"),

    # #282
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki / Świadek", 282, "Świadek 3", "Zeznał o bójce z Grudniowicem i interwencji włodarza dworskiego."),
    ("Abel", "Abel", "Kraśnik", "Żyd kraśnicki / Świadek", 282, "Świadek 4", "Potwierdził słowa włodarza dworskiego ratującego Grudniowica."),
    ("Konopacki", "Wojciech", "Kraśnik", "Pracowity / Świadek", 282, "Świadek", "Zeznał z instancji Żyda Icka o pobiciu go przez braci Żydków na jarmarku."),
    ("Icek", "Icek", "Kraśnik", "Żyd / Stolarz", 282, "Instancja / Poszkodowany", "Pobity z kijem przez braci Żydków na jarmarku.", "Stolarz [?]"),

    # #283
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 283, "Aktor / Powód", "Spór z Jakubem Lisem o 12 złp za trunek w karczmie."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 283, "Pozwany", "Przyznał dług 12 złp Żydowi Feliksowi."),
    ("Smogorzewski", "Jakub", "Kraśnik", "Sławetny", 283, "Aktor / Powód", "Spór z Sądeckim o dług (dylacja na świadków).", "Smogorzowski [?]"),
    ("Sądecki", "Sądecki", "Kraśnik", "Mieszczanin", 283, "Pozwany", "Spór z Jakubem Smogorzewskim."),
    ("Kołodziej", "Piotr", "Kraśnik", "Mieszczanin", 283, "Aktor / Powód", "Spór przeciwko wdowie Pankowej o zabranie rzeczy i konia."),
    ("Pankowa", "Pankowa", "Kraśnik", "Wdowa", 283, "Pozwana", "Pozwana przez Piotra Kołodzieja o bezprawne zabranie rzeczy."),

    # #284
    ("Kołodziej", "Piotr", "Kraśnik", "Mieszczanin", 284, "Aktor / Powód", "Wygrany proces przeciw wdowie Pankowej."),
    ("Pankowa", "Pankowa", "Kraśnik", "Wdowa", 284, "Skazana", "Nakaz zwrotu rzeczy P. Kołodziejowi i 3 grzywien kary."),
    ("Dziewanowski", "Wojciech", "Kraśnik", "Mieszczanin", 284, "Pozwany (Contumax)", "Contumax z powództwa Żyda Bera (nakaz egzekucji na dobrach).", "Dzierżanowski [?]"),
    ("Ber", "Ber", "Kraśnik", "Żyd kraśnicki", 284, "Aktor / Wierzyciel", "Uzyskał nakaz egzekucji na dobrach W. Dziewanowskiego."),
    ("Rybakowa", "Rybakowa", "Kraśnik", "Wdowa", 284, "Aktorka / Powódka", "Spór z Jakubem Wardęgą o 8 złp długu za powróz."),
    ("Wardęga", "Jakub", "Kraśnik", "Mieszczanin", 284, "Pozwany", "Nakaz zapłaty 8 złp Rybakowej."),

    # #285
    ("Mikołajowski", "Maciej", "Kraśnik", "Uczciwy / Świadek", 285, "Świadek 1", "Zeznał o próbie przekupstwa przez Żyda Szmula (2 złp i kolacja) przeciw W. Karaskiemu.", "Mikołajczyk [?]"),
    ("Karaski", "Wojciech", "Kraśnik", "Mieszczanin", 285, "Instancja", "Świadkowie ujawnili próby przekupstwa ze strony Żyda Szmula."),
    ("Szmul", "Szmul", "Kraśnik", "Żyd kraśnicki", 285, "Namawiający do krzywoprzysięstwa", "Obiecywał 2 złp świadkom za zeznanie przeciw W. Karaskiemu."),
    ("Benedykt", "Benedykt", "Kraśnik", "Uczciwy / Świadek", 285, "Świadek 2", "Potwierdził, że Żyd Szmul przez 3 dni namawiał go do fałszywego zeznania."),

    # #286
    ("Lachowski", "Aleksander", "Kraśnik", "Mieszczanin / Poszkodowany", 286, "Poszkodowany / Aktor", "Obdukcja ciężkich ran głowy i boku zadanych przez W. Kominka w gospodzie żydowskiej.", "Lachorowski [?]"),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 286, "Sprawca / Pozwany", "Oskarżony o pobicie Aleksandra Lachowskiego w gospodzie żydowskiej."),
    ("Polusiewicz", "Sobestian", "Kraśnik", "Ławnik przysięgły", 286, "Deputowany do obdukcji", "Dokonał obdukcji ran Aleksandra Lachowskiego."),
    ("Pąskowicz", "Tomasz", "Kraśnik", "Ławnik przysięgły", 286, "Deputowany do obdukcji", "Dokonał obdukcji ran Aleksandra Lachowskiego."),

    # #287
    ("Lachowski", "Aleksander", "Kraśnik", "Mieszczanin", 287, "Instancja / Poszkodowany", "Trzej świadkowie potwierdzili pobicie go przez Kominka i Dymowskiego."),
    ("Polusiewicz", "Maciej", "Kraśnik", "Uczciwy / Świadek", 287, "Świadek 1", "Zeznał o bójce w gospodzie żydowskiej i pobiciu Lachowskiego na ganku."),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 287, "Sprawca", "Pobił Lachowskiego w sieni i na ganku gospody żydowskiej."),
    ("Stanisław", "Stanisław", "Kraśnik", "Mieszczanin / Świadek", 287, "Świadek 2", "Potwierdził pobicie Lachowskiego przez Kominka i jego żonę."),
    ("Winiarz", "Tomasz", "Kraśnik", "Świadek", 287, "Świadek 3", "Zeznał o uderzeniu Lachowskiego przez Kominka i udziale Pawła Dymowskiego."),
    ("Dymowski", "Paweł", "Kraśnik", "Mieszczanin", 287, "Współsprawca", "Współuczestnik pobicia Aleksandra Lachowskiego."),

    # #288
    ("Winiarz", "Tomasz", "Kraśnik", "Świadek", 288, "Świadek 3", "Dokończenie zeznania o pobiciu Lachowskiego."),
    ("Ćwikłowa", "Krystyna", "Kraśnik", "Żona Mateusza Ćwikły / Świadek", 288, "Świadek obrony", "Zeznała z instancji Kominka o bójce Lachowskiego z Szymonem i P. Dymowskim."),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 288, "Instancja / Pozwany", "Stawił świadkinię Krystynę Ćwikłową."),
    ("Dymowski", "Paweł", "Kraśnik", "Mieszczanin", 288, "Uczestnik bójki", "Wadził się i bił z Lachowskim w gospodzie."),

    # #289
    ("Lachowski", "Aleksander", "Kraśnik", "Mieszczanin", 289, "Aktor / Powód", "Proces przeciw W. Kominkowi, Sz. Prymce, J. Różyńskiemu i Dymowskiemu."),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 289, "Pozwany", "Spór z A. Lachowskim (nakaz inkwizycji)."),
    ("Prymka", "Szymon", "Kraśnik", "Mieszczanin", 289, "Pozwany", "Współpozwany z Kominkiem w sprawie pobicia Lachowskiego."),
    ("Różyński", "Jakub", "Kraśnik", "Mieszczanin", 289, "Pozwany", "Współpozwany z Kominkiem w sprawie pobicia Lachowskiego."),
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 289, "Aktor / Powód", "Sprawa przeciw J. Lisowi o poręczenie za bałabana na kilkaset złotych."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 289, "Pozwany", "Dylacja na ekstrakt ksiąg w sprawie z Żydem Feliksem."),

    # #290
    ("Różyński", "Paweł", "Kraśnik", "Mieszczanin", 290, "Protestujący", "Protestacja w imieniu własnym i syna przeciw W. Kominkowi i Sz. Soleckiemu."),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 290, "Pozwany", "Oskarżony o napaść na A. Lachowskiego."),
    ("Solecki", "Szymon", "Kraśnik", "Mieszczanin", 290, "Pozwany", "Współoskarżony z Kominkiem o napaść na Lachowskiego."),
    ("Herszko", "Izydor", "Kraśnik", "Żyd kraśnicki", 290, "Aktor / Powód", "Spór z winiarzem Grzegorzem o wywiezienie wina z piwnicy."),
    ("Grzegorz", "Grzegorz", "Kraśnik", "Winiarz", 290, "Pozwany", "Nakaz przysięgi oczyszczającej w sprawie wina."),

    # #291
    ("Feliks", "Feliks", "Kraśnik", "Żyd kraśnicki", 291, "Aktor / Powód", "Spór z Jakubem Lisem o dług z Batorza."),
    ("Lis", "Jakub", "Kraśnik", "Mieszczanin", 291, "Pozwany", "Dylacja na okazanie dokumentów."),
    ("Różyński", "Paweł", "Kraśnik", "Mieszczanin", 291, "Aktor / Powód", "Proces z synem Jakubem przeciw W. Kominkowi i Sz. Soleckiemu."),
    ("Różyński", "Jakub", "Kraśnik", "Mieszczanin", 291, "Aktor / Powód", "Występuje jako syn z ojcem Pawłem przeciw Kominkowi."),

    # #292
    ("Różyński", "Paweł", "Kraśnik", "Mieszczanin", 292, "Aktor / Powód", "Wygrany wyrok przeciwko Kominkowi i Soleckiemu."),
    ("Różyński", "Jakub", "Kraśnik", "Mieszczanin", 292, "Aktor / Powód", "Wygrany wyrok przeciwko Kominkowi i Soleckiemu."),
    ("Kominek", "Wojciech", "Kraśnik", "Mieszczanin", 292, "Skazany", "Skazany na 12 niedziel wieży, 30 grzywien stronie i 20 grzywien sądowi."),
    ("Solecki", "Szymon", "Kraśnik", "Mieszczanin", 292, "Skazany", "Skazany na 12 niedziel wieży, 30 grzywien stronie i 20 grzywien sądowi."),
    ("Dymowski", "Paweł", "Kraśnik", "Mieszczanin", 292, "Skazany", "Współskazany za pobicie Lachowskiego."),

    # #293
    ("Pąskowicz", "Tomasz", "Kraśnik", "Ławnik i cechmistrz kuśnierski", 293, "Aktor / Cechmistrz", "Skarga przeciwko Stanisławowi Pestce o zniewagę i pobicie na urzędzie."),
    ("Pestka", "Stanisław", "Kraśnik", "Mieszczanin / Kuśnierz", 293, "Pozwany", "Osadzony w więzieniu w sprawie o pobicie cechmistrza T. Pąskowicza.", "Pąstka [?]"),
    ("Dzierżanowski", "Wojciech", "Kraśnik", "Mieszczanin", 293, "Sprzedający", "Sprzedaż placu i słodowni przy gościńcu lubelskim."),
    ("Dzierżanowska", "Ewa", "Kraśnik", "Mieszczanka", 293, "Sprzedająca", "Współsprzedająca plac z mężem Wojciechem."),

    # #294
    ("Dzierżanowski", "Wojciech", "Kraśnik", "Mieszczanin", 294, "Sprzedający", "Kontrakt sprzedaży placu w rynku Janowi Barankowicowi za 150 złp."),
    ("Barankowic", "Jan", "Kraśnik", "Sławetny / Kupujący", 294, "Kupujący", "Nabył plac w rynku od W. Dzierżanowskiego za 150 złp."),
    ("Janaszkowic", "Walenty", "Kraśnik", "Wójt kraśnicki / Sąsiad", 294, "Sąsiad", "Sąsiad placu w rynku sprzedanego przez Dzierżanowskiego."),
    ("Dubielowic", "Michał", "Kraśnik", "Sławetny / Sąsiad", 294, "Sąsiad", "Sąsiad placu w rynku sprzedanego przez Dzierżanowskiego."),

    # #295
    ("Wereszczyński", "Piotr", "Kraśnik", "Ksiądz / Prepozyt kanoników regularnych", 295, "Mocodawca", "Ustanowił pełnomocnika Stanisława Drąga do spraw w sądach lubelskich."),
    ("Drąg", "Stanisław", "Kraśnik", "Pełnomocnik", 295, "Pełnomocnik", "Ustanowiony plenipotentem ks. Piotra Wereszczyńskiego w Lublinie.", "Drąś [?]"),

    # #296
    ("Dzierżanowski", "Wojciech", "Kraśnik", "Mieszczanin", 296, "Sprzedający", "Rezygnacja placu dla Żyda Herszka Moskowica (160 złp) oraz dla Jana i Anny Barankowiców (150 złp)."),
    ("Dzierżanowska", "Ewa", "Kraśnik", "Mieszczanka", 296, "Sprzedająca", "Współsprzedająca z mężem Wojciechem."),
    ("Moskowic", "Herszko", "Kraśnik", "Żyd kraśnicki", 296, "Kupujący / Kwitowany", "Pokwitowany ze 160 złp przez W. Dzierżanowskiego."),
    ("Barankowic", "Jan", "Kraśnik", "Sławetny", 296, "Kupujący", "Oficjalna rezygnacja placu w rynku za 150 złp."),
    ("Barankowicowa", "Anna", "Kraśnik", "Mieszczanka", 296, "Kupująca", "Współnabywczyni placu w rynku z mężem Janem."),

    # #297
    ("Dzierżanowski", "Wojciech", "Kraśnik", "Mieszczanin", 297, "Sprzedający", "Warunek zamieszkania w domku do św. Marcina i donacja wzajemna."),
    ("Barankowic", "Jan", "Kraśnik", "Sławetny", 297, "Kupujący", "Zakończenie rezygnacji i donacja."),

    # #298
    ("Pąskowicz", "Tomasz", "Kraśnik", "Cechmistrz kuśnierski", 298, "Poszkodowany", "Pobity w twarz i szarpany za włosy przez S. Cieszkowica podczas prowadzenia do więzienia."),
    ("Cieszkowic", "Stanisław", "Kraśnik", "Kuśnierz / Pozwany", 298, "Sprawca", "Wyrwał się i pobił cechmistrza T. Pąskowicza.", "Cieślik [?]"),
    ("Sadowski", "Jan", "Kraśnik", "Mieszczanin / Świadek", 298, "Świadek 1", "Zeznał o pobiciu cechmistrza T. Pąskowicza przed jego domem.", "Gadowski [?]"),
    ("Solecki", "Stanisław", "Kraśnik", "Mieszczanin / Świadek", 298, "Świadek 2", "Zeznał o bójce w cechu kuśnierskim i kopaniu cechmistrza."),

    # #299
    ("Świątek", "Szymon", "Kraśnik", "Świadek", 299, "Świadek 3", "Potwierdził pobicie cechmistrza T. Pąskowicza przez S. Cieszkowica."),
    ("Kowalczyk", "Tomasz", "Kraśnik", "Świadek", 299, "Świadek 4", "Potwierdził pobicie cechmistrza przez S. Cieszkowica."),
    ("Studzicki", "Sobestian", "Kraśnik", "Świadek obrony", 299, "Świadek 1 (obrony)", "Zeznał z instancji S. Cieszkowica, że cechmistrz bez przyczyny chciał go brać do więzienia."),
    ("Pankowa", "Zuzanna", "Stary Kraśnik", "Wdowa / Świadek obrony", 299, "Świadek 2 (obrony)", "Zeznała o hałasie na ulicy i biciu Cieszkowica przy prowadzeniu do więzienia."),
    ("Matowikowa", "Matowikowa", "Kraśnik", "Wdowa / Świadek obrony", 299, "Świadek 3 (obrony)", "Potwierdziła zeznanie Zuzanny Pankowej."),

    # #300
    ("Cieszkowic", "Stanisław", "Kraśnik", "Kuśnierz", 300, "Pozwany", "Sprawa z cechem kuśnierskim odłożona do przyjazdu wójta."),
    ("Dronowa", "Dronowa", "Kraśnik", "Wdowa", 300, "Aktorka / Powódka", "Wygrana sprawa przeciwko Jakubowi Wojtalowi o zburzenie płotu.", "Bronowa [?]"),
    ("Wojtal", "Jakub", "Zdziechowice", "Poddany / Pozwany", 300, "Pozwany", "Nakaz naprawy zburzonego płotu wdowie Dronowej."),
    ("Plewnikowa", "Plewnikowa", "Kraśnik", "Mieszczanka", 300, "Aktorka / Powódka", "Wygrana sprawa przeciw Janowicowi o zranienie chłopca służącego."),
    ("Janowic", "Janowic", "Kraśnik", "Mieszczanin", 300, "Pozwany", "Nakaz zapłaty kosztów leczenia chłopca Plewnikowej."),
    ("Barcheński", "Kazimierz", "Kraśnik", "Mieszczanin", 300, "Aktor / Powód", "Spór z Żydem Markiem o szkodę w zbożu przez świnie."),
    ("Chaja", "Marek", "Kraśnik", "Żyd kraśnicki", 300, "Pozwany", "Nakaz oszacowania szkody w zbożu K. Barcheńskiego.")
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

with open("gen_data_j21_part12.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j21_part12.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
