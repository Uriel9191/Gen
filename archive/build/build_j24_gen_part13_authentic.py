import csv
import json

with open("gen_data_j24_part12.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1749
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


def w(skan, rok, nazwa, rola, kontekst):
    return {"skan": skan, "rok": rok, "nazwa": nazwa, "rola": rola, "kontekst": kontekst}


entries = [
    ("Reina", "Gąsiorczykowa", "", "Budzyń", "Mieszkanka Budzynia w sporze z zięciem Wawrzyńcem Jesiem o kwaterę Pilachowską (1749)", [
        w(301, 1749, "pracowita Reina Gąsiorczykowa ze wsi Budzynia", "Powódka", "Dekret z 21 III 1749")
    ]),
    ("Jakub", "Jarmiak", "Jóźwiak?", "Budzyń", "Zięć Reiny Gąsiorczykowej współpowód przeciw Wawrzyńcowi Jesiowi (1749)", [
        w(301, 1749, "Jakub Jarmiak [Jóźwiak?] zięć", "Powód", "Dekret z 21 III 1749")
    ]),
    ("Wawrzyniec", "Jeś", "", "Kraśnik", "Przedmieszczanin kraśnicki utrzymany przy kwaterze Pilachowskiej zapisanej testamentem z 1729 r. (1729, 1742, 1749)", [
        w(301, 1749, "uczciwy Wawrzyniec Jeś przedmieszczanin kraśnicki", "Pozwany", "Dekret z 21 III 1749")
    ]),
    ("Augustyn", "Piotrowczyk", "", "Kraśnik", "Nabywca ogródka Rymarzowskiego za 26 zł (1727) oraz powód przeciw Piotrowi Rodzonkowi o sznur na Kożuszynie (1749)", [
        w(301, 1749, "uczciwy Augustyn Piotrowczyk", "Wierzyciel / Posiadacz", "Zapis ogródka Rymarzowskiego"),
        w(302, 1749, "Augustyn Piotrowczyk", "Posiadacz ogródka", "Rezygnacja Rymarczyków"),
        w(307, 1749, "uczciwy Augustyn Piotrowczyk", "Powód", "Sprawa z Piotrem Rodzonkiem"),
        w(308, 1749, "Augustyn Piotrowczyk", "Powód", "Dylacja z 28 IV 1749")
    ]),
    ("Andrzej", "Rymarczyk", "", "Kraśnik", "Sukcesor ogródka Rymarzowskiego zrzekający się go krzyżykiem na rzecz Augustyna Piotrowczyka oraz pozwany o testament Marcina Rymarczyka (1749)", [
        w(302, 1749, "Jędrzey Rymarczyk (+)", "Sukcesor", "Zapis ogródka Rymarzowskiego"),
        w(305, 1749, "uczciwy Jędrzey Rymarczyk", "Pozwany", "Sprawa Rodzonka i Tkaczyka"),
        w(306, 1749, "uczciwy Jędrzey Rymarczyk", "Pozwany", "Sprawa o testament Marcina"),
        w(307, 1749, "Jędrzey Rymarczyk", "Spadkobierca", "Podział 20 zł (12 zł)")
    ]),
    ("Marcin", "Rymarczyk", "Rymar", "Kraśnik", "Sukcesor ogródka Rymarzowskiego oraz pozwany przez Jankla Rzeźnika o 3 zł za krowę (1749)", [
        w(302, 1749, "Marcin Rymarczyk (+)", "Sukcesor / Pozwany", "Zapis ogródka i sprawa Rzeźnika"),
        w(306, 1749, "nieboszczyk Marcin Rymarczyk", "Zmarły", "Sprawa o testament")
    ]),
    ("Jankiel", "Rzeźnik", "", "Kraśnik (kahał)", "Starozakonny pozywający Marcina Rymarczyka o obiecane cielę i 3 zł za krowę (1749)", [
        w(302, 1749, "Niewierny Jankiel Rzeźnik", "Powód", "Dekret z 21 III 1749")
    ]),
    ("Wojciech", "Tokarczyk", "", "Kraśnik", "Przedmieszczanin w sprawie z Bartłomiejem Łapką o dług sprzed 58 lat na staje pola na Rabińcu (1749)", [
        w(302, 1749, "uczciwy Wojciech Tokarczyk", "Wnioskodawca", "Inkwizycja Wojciecha Busia"),
        w(303, 1749, "uczciwy Wojciech Tokarczyk", "Powód", "Dekret 29 zł na Łapkę")
    ]),
    ("Wojciech", "Buś", "Ruś?, Paszkowski?", "Kraśnik", "Świadek zeznający na instancję Wojciecha Tokarczyka o kupnie półgarca miodu (1749)", [
        w(302, 1749, "1mus Testis Uczciwy Wojciech Buś", "Świadek", "Inkwizycja z 21 III 1749")
    ]),
    ("Bartłomiej", "Czolej", "Czołoj?", "Kraśnik", "Mieszczanin skazany za nocne wycięcie pniaka pszczół z barci w procesie Mikołaja Biegaya (1749)", [
        w(302, 1749, "Bartłomiej [Czolej?]", "Wspomniany", "Zeznanie Wojciecha Busia"),
        w(303, 1749, "uczciwy Bartłomiej Czolej [Czołoj?]", "Pozwany", "Sprawa o pniak pszczół"),
        w(304, 1749, "Bartłomiej Czolej", "Pozwany", "Dekret 4 grzywien do kaplicy")
    ]),
    ("[N.N.]", "Tużyński", "Suzyński?", "Kraśnik (okolica)", "Pan wymieniony w zeznaniu Wojciecha Busia przy zakupie miodu (1749)", [
        w(302, 1749, "Pan Tużyński [Suzyński?]", "Wspomniany", "Zeznanie Wojciecha Busia")
    ]),
    ("Herszek", "Eljaszowicz", "", "Kraśnik (kahał)", "Cyrulik żydowski w sporze z Jakubem Cyrulikiem i jego synem Gierszynem o zranienie żony (1749)", [
        w(302, 1749, "Niewierny Herszek Eljaszowicz Cyrulik", "Wnioskodawca", "Inkwizycja z 21 III 1749")
    ]),
    ("Paweł", "Żabka", "", "Polichna", "Pracowity ze wsi Polichna zeznający o zranieniu żony cyrulika kamieniem (1749)", [
        w(302, 1749, "1mus Testis Pracowity Paweł Żabka ze wsi Polichny", "Świadek", "Inkwizycja z 21 III 1749")
    ]),
    ("Estera", "Cyrulikowa", "Saska?", "Kraśnik (kahał)", "Żona Herszka Eljaszowicza Cyrulika protestująca przeciw Jakubowi Cyrulikowi i Gierszynowi o ranę głowy (1749)", [
        w(302, 1749, "Niewierna Estera [Saska?] małżonka Herszka Cyrulika", "Protestująca", "Protest z 23 III 1749"),
        w(303, 1749, "Estera Cyrulikowa", "Poszkodowana", "Dokończenie protestu")
    ]),
    ("Jakub", "Cyrulik", "", "Kraśnik (kahał)", "Cyrulik kraśnicki protestowany wraz z synem Gierszynem przez Esterę Cyrulikową (1749)", [
        w(302, 1749, "Niewierny Jakub Cyrulik", "Protestowany", "Protest Estery Cyrulikowej")
    ]),
    ("Gierszyn", "Cyrulik", "", "Kraśnik (kahał)", "Syn Jakuba Cyrulika oskarżony o rzucenie kamieniem w głowę żony Herszka Cyrulika (1749)", [
        w(302, 1749, "Gierszyn syn Jakuba Cyrulika", "Oskarżony", "Zeznanie Żabki i protest")
    ]),
    ("Bartłomiej", "Łapka", "", "Kraśnik", "Mieszczanin skazany na spłatę 29 zł długu sprzed 58 lat Wojciechowi Tokarczykowi (1749)", [
        w(303, 1749, "uczciwy Bartłomiej Łapka", "Pozwany", "Dekret z 24 III 1749")
    ]),
    ("Matyasz", "Tokarczyk", "", "Kraśnik", "Zmarły wuj Wojciecha Tokarczyka, który przed 58 laty pożyczył 30 zł Janowi Tkaczykowi (zm. przed 1749)", [
        w(303, 1749, "Matyasz Tokarczyk wuj aktorów", "Zmarły wierzyciel", "Dekret z 24 III 1749")
    ]),
    ("Jan", "Tkaczyk", "", "Kraśnik", "Zmarły mieszczanin, który przed 58 laty zaciągnął 30 zł pożyczki na staje na Rabińcu (zm. przed 1749)", [
        w(303, 1749, "nieboszczyk Jan Tkaczyk", "Zmarły dłużnik", "Dekret z 24 III 1749")
    ]),
    ("Mikołaj", "Biegaj", "Biegay", "Kraśnik", "Burmistrz kraśnicki w procesie o pniak pszczół, wizji szkody u Dąbrowskiego oraz pozwany przez pana Stryńskiego (1749)", [
        w(303, 1749, "Sławetny Mikołaj Biegaj", "Powód", "Sprawa o pniak pszczół"),
        w(304, 1749, "Mikołaj Biegaj", "Powód", "Dekret z 24 III 1749"),
        w(318, 1749, "Mikołaj Biegay Burm.", "Burmistrz", "Wizja szkody Dąbrowskiego"),
        w(320, 1749, "Sławetny Mikołaj Biegaj", "Protestowany", "Protest pana Stryńskiego")
    ]),
    ("Kazimierzowa", "Tokarczykowa", "", "Kraśnik", "Wdowa skazana na zwrot 4 zł 20 gr w sprawie Mikołaja Biegaya (1749)", [
        w(303, 1749, "uczciwa Kazimierzowa Tokarczykowa wdowa", "Pozwana", "Sprawa o pniak pszczół"),
        w(304, 1749, "Kazimierzowa Tokarczykowa", "Pozwana", "Dekret z 24 III 1749")
    ]),
    ("Jan", "Tokarczyk", "", "Kraśnik", "Mieszczanin oskarżony o udział w wycięciu pszczół Biegaya oraz zbiegły po pobiciu Piotra Mazurka (1749)", [
        w(303, 1749, "Jan Tokarczyk", "Współsprawca", "Sprawa o pniak pszczół"),
        w(323, 1749, "Jan Tokarczyk", "Oskarżony", "Obdukcja Piotra Mazurka"),
        w(324, 1749, "Jan Tokarczyk", "Zbiegły pozwany", "Dekret z 16 VI 1749")
    ]),
    ("Wojciech", "Łączka", "", "Kraśnik", "Mieszczanin prezentujący obdukcję po pobiciu w dwóch miejscach za Józefem Kozą (1749)", [
        w(304, 1749, "uczciwy Wojciech Łączka", "Poszkodowany", "Obdukcja z 10 IV 1749")
    ]),
    ("Józef", "Koza", "", "Kraśnik", "Gospodarz, za którego domem pobito Wojciecha Łączkę (1749)", [
        w(304, 1749, "Józef Koza", "Wspomniany", "Obdukcja Wojciecha Łączki")
    ]),
    ("Tomasz", "Młynarczyk", "", "Kraśnik", "Oskarżony o pobicie Łączki, ukarany za zawyżenie taksy u Dąbrowskiego, pozywający o zboże w młynie i ręczący za Jardzykiem (1749)", [
        w(304, 1749, "Tomasz Młynarczyk", "Oskarżony", "Obdukcja Łączki"),
        w(311, 1749, "uczciwy Tomasz Młynarczyk", "Powód", "Sprawa o zboże w młynie"),
        w(318, 1749, "Tomasz Młynarczyk", "Taksator", "Wizja u Dąbrowskiego"),
        w(319, 1749, "uczciwy Tomasz Młynarczyk", "Ukarany / Powód", "Kara za zawyżenie szkody i młyn"),
        w(324, 1749, "uczciwy Tomasz Młynarczyk", "Ręczyciel", "Rękojmia za Józefem Jardzykiem")
    ]),
    ("Jakub", "Młynarzowy", "", "Kraśnik", "Współoskarżony z Tomaszem Młynarczykiem o pobicie Wojciecha Łączki (1749)", [
        w(304, 1749, "Jakub Młynarzowy", "Oskarżony", "Obdukcja Wojciecha Łączki")
    ]),
    ("Icek", "Oszya", "", "Kraśnik (kahał)", "Starszy synagogi kraśnickiej zawierający kompromis z Ickiem Jarosławskim pod wadium 100 grzywien (1749)", [
        w(304, 1749, "Starozakonny Icek Oszya Starszy Synagogi Kraśnickiey", "Starszy synagogi", "Kompromis z 15 IV 1749"),
        w(305, 1749, "Icek Oszya", "Starszy synagogi", "Podpisy hebrajskie")
    ]),
    ("Dawid", "Leyzorowicz", "", "Kraśnik (kahał)", "Starszy synagogi kraśnickiej i arbiter wybrany ze strony starszych w kompromisie z Ickiem Jarosławskim (1749)", [
        w(304, 1749, "Starozakonny Dawid Leyzorowicz Starszy Synagogi", "Starszy / Arbiter", "Kompromis z 15 IV 1749"),
        w(305, 1749, "Dawid Leyzorowicz", "Arbiter", "Podpisy hebrajskie")
    ]),
    ("Berek", "Abraamowicz", "", "Kraśnik (kahał)", "Starszy synagogi kraśnickiej w kompromisie z Ickiem Jarosławskim oraz protestowany przez Eliasza Moskowicza o zatrzymanie wozu do Wrocławia (1749)", [
        w(304, 1749, "Starozakonny Berek Abraamowicz Starszy Synagogi", "Starszy synagogi", "Kompromis z 15 IV 1749"),
        w(305, 1749, "Berek Abraamowicz", "Starszy synagogi", "Podpisy hebrajskie"),
        w(325, 1749, "Niewierny Berek Abraamowicz Starszy Synagogi Kraśnickiey", "Protestowany", "Manifestacja o transport do Wrocławia")
    ]),
    ("Icek", "Jarosławski", "", "Kraśnik (kahał)", "Strona kompromisu ze starszymi synagogi kraśnickiej pod wadium 100 grzywien (1749)", [
        w(304, 1749, "Icek Jarosławski wierny", "Strona kompromisu", "Kompromis z 15 IV 1749"),
        w(305, 1749, "Icek Jarosławski", "Strona kompromisu", "Wadium 100 grzywien")
    ]),
    ("Abuś", "[Arbiter]", "", "Kraśnik (kahał)", "Arbiter wybrany ze strony Icka Jarosławskiego w kompromisie ze starszymi synagogi (1749)", [
        w(304, 1749, "Abuś", "Arbiter", "Kompromis z 15 IV 1749")
    ]),
    ("Stanisław", "Rodzonek", "", "Kraśnik (Piaski)", "Mieszczanin w sporze ze szwagrem Antonim Tkaczykiem przeciw Jędrzejowi Rymarczykowi o staje Pętlikowskie na Piaskach (1749)", [
        w(305, 1749, "uczciwy Stanisław Rodzonek", "Powód", "Dekret z 16 IV 1749")
    ]),
    ("Antoni", "Tkaczyk", "", "Kraśnik (Piaski)", "Szwagier Stanisława Rodzonka współpowód w sprawie staja na Piaskach (1749)", [
        w(305, 1749, "uczciwy Antoni Tkaczyk szwagier", "Powód", "Dekret z 16 IV 1749")
    ]),
    ("Bartosz", "Rymarczyk", "", "Kraśnik (Piaski)", "Zmarły przed 56 laty darczyńca staja roli Pętlikowskiej na Piaskach (zm. przed 1749)", [
        w(305, 1749, "nieboszczyk Bartosz Rymarczyk", "Zmarły", "Dekret z 16 IV 1749")
    ]),
    ("Janowa", "Rodzonkowa", "", "Kraśnik (Piaski)", "Wdowa w podeszłym wieku, w której imieniu działali synowie Stanisław Rodzonek i Antoni Tkaczyk (1749)", [
        w(305, 1749, "Janowa Rodzonkowa wdowa", "Matka powodów", "Dekret z 16 IV 1749")
    ]),
    ("Agnieszka", "Pietrzykowa", "Cieślina", "Kraśnik", "Żona Szymona Pietrzyka pobita wraz z pasierbicą przez Stanisława Wójcika (1749)", [
        w(305, 1749, "Agnieszka Pietrzykowa Cieślina", "Poszkodowana", "Obdukcja z 17 IV 1749"),
        w(306, 1749, "małżonka Szymona Pietrzyka", "Powódka", "Dekret z 18 IV 1749")
    ]),
    ("Szymon", "Pietrzyk", "", "Kraśnik", "Mąż Agnieszki Pietrzykowej wygrywający proces o pobicie żony i córki przeciw Stanisławowi Wójcikowi (1749)", [
        w(306, 1749, "uczciwy Szymon Pietrzyk", "Powód", "Dekret z 18 IV 1749")
    ]),
    ("Stanisław", "Wójcik", "Wuycik?", "Kraśnik", "Skazany na 7 grzywien dla Szymona Pietrzyka, 3 grzywny sądowi i 3 dni więzienia za pobicie Pietrzykowej i jej córki (1749)", [
        w(306, 1749, "uczciwy Stanisław Woycik [Wójcik]", "Pozwany", "Dekret z 18 IV 1749")
    ]),
    ("Ewa", "Tokarczykówna", "Tokarzówna?", "Kraśnik", "Panna w sporze z Wojciechem Wilczyńskim o podział półtorej ćwierci i chałupy (1749)", [
        w(306, 1749, "uczciwa Ewa Tokarzówna panna", "Powódka", "Dylacja z 18 IV 1749"),
        w(308, 1749, "uczciwa Ewa Tokarzówna", "Powódka", "Dekret o spłatę 44 zł 10 gr")
    ]),
    ("Wojciech", "Wilczyński", "", "Kraśnik", "Sławetny w sporach z Ewą Tokarzówną i Wojciechem Ćwiekiem oraz poszkodowany w pożarze podłożonym przez Katarzynę Ćwiekównę (1749)", [
        w(306, 1749, "Sławetny Wojciech Wilczyński", "Pozwany", "Dylacja z 18 IV 1749"),
        w(308, 1749, "Sławetny Wojciech Wilczyński", "Pozwany / Powód", "Dekrety z 28 IV 1749")
    ]),
    ("Antoni", "Tokarz", "", "Kraśnik", "Sławetny pozywający Jędrzeja Rymarczyka o testament po zmarłym Marcinie Rymarczyku (1749)", [
        w(306, 1749, "Sławetny Antoni Tokarz", "Powód", "Sprawa z 18 IV 1749"),
        w(307, 1749, "Antoni Tokarz", "Powód", "Podział spadku")
    ]),
    ("Matusz", "Rymarczyk", "Mateusz", "Kraśnik", "Spadkobierca otrzymujący 4 zł z podziału po Marcinie Rymarczyku (1749)", [
        w(307, 1749, "Mathaeusz Rymarczyk", "Spadkobierca", "Podział 20 zł (4 zł)")
    ]),
    ("Wojciech", "Żakowski", "Żukowski?", "Kraśnik", "Wierzyciel otrzymujący 8 zł z masy spadkowej po Marcinie Rymarczyku (1749)", [
        w(307, 1749, "Wojciech Żakowski [Żukowski?]", "Wierzyciel", "Podział spadku z 18 IV 1749")
    ]),
    ("Józef", "Łysy", "Gęsty?", "Kraśnik", "Mieszczanin pozwany przez Antoniego Tokarczyka o kobyłkę kupioną na jarmarku urzędowskim (1749)", [
        w(307, 1749, "uczciwy Józef Łysy [Gęsty?]", "Pozwany", "Dekret z 21 IV 1749")
    ]),
    ("Piotr", "Rodzonek", "", "Kraśnik", "Pozwany przez Augustyna Piotrowczyka o sznur na Kożuszynie (1749)", [
        w(307, 1749, "uczciwy Piotr Rodzonek", "Pozwany", "Sprawa z 28 IV 1749"),
        w(308, 1749, "Piotr Rodzonek", "Pozwany", "Dokończenie dylacji")
    ]),
    ("Marcin", "Kępa", "", "Kraśnik", "Mieszczanin otrzymujący 16 zł za sznur na Kożuszynie od Piotra Rodzonka (1749)", [
        w(307, 1749, "Marcin Kępa", "Wierzyciel", "Sprawa Piotrowczyka z Rodzonkiem")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Przedmieszczanin skazany za samowolny omłot owsa oraz świadek obrony Piotra Mazurka (1749)", [
        w(308, 1749, "uczciwy Wojciech Ćwiek", "Powód / Skazany", "Dekrety z 28 IV 1749"),
        w(323, 1749, "Wojciech Ćwiek", "Uczestnik zajścia", "Zeznanie Marianny Dęgalowej")
    ]),
    ("Jan", "Boniakowicz", "Beniakowicz?", "Kraśnik", "Powód wygrywający sprawę o pobicie i rozlanie krwi przeciw Krzysztofowi Jarabkowi (1749)", [
        w(309, 1749, "uczciwy Jan Boniakowicz [Beniakowicz?]", "Powód", "Dekret z 5 V 1749")
    ]),
    ("Krzysztof", "Jarabek", "Jarebek?", "Kraśnik", "Syn Pawła skazany na 6 grzywien za pobicie Jana Boniakowicza i zepsucie więzienia (1749)", [
        w(309, 1749, "Krzysztof Jarabek [Jarebek?] syn Pawła", "Pozwany", "Dekret z 5 V 1749")
    ]),
    ("Jędrzejowa", "Wójtowa", "Bójkowa?", "Budzyń", "Mieszkanka Budzynia dochodząca od małoletnich sióstr Strzałkowskich 9 zł długu za zboże po Szymonie Bańce (1749)", [
        w(309, 1749, "pracowita Jędrzejowa Wójtowa [Bójkowa?] ze wsi Budzynia", "Powódka", "Dekret z 12 V 1749")
    ]),
    ("Helena", "Strzałkowska", "", "Kraśnik", "Małoletnia sukcesorka Strzałkowskich zwolniona z długu 9 zł wobec braku majątku po rodzicach (1749)", [
        w(309, 1749, "uczciwa Helena Strzałkowska", "Pozwana", "Dekret z 12 V 1749")
    ]),
    ("Marianna", "Strzałkowska", "", "Kraśnik", "Małoletnia siostra Heleny Strzałkowskiej zwolniona z długu 9 zł (1749)", [
        w(309, 1749, "uczciwa Marianna Strzałkowska", "Pozwana", "Dekret z 12 V 1749")
    ]),
    ("Szymon", "Bańka", "", "Kraśnik / Budzyń", "Zmarły wierzyciel, który dostarczył zboże rodzicom sióstr Strzałkowskich (zm. przed 1749)", [
        w(309, 1749, "nieboszczyk Szymon Bańka", "Zmarły wierzyciel", "Dekret z 12 V 1749")
    ]),
    ("Jankiel", "Wigdorowicz", "", "Kraśnik (kahał)", "Starozakonny wierzyciel wygrywający spłatę 8 zł 15 gr od Katarzyny Okrasinskiej z Urzędowa (1749)", [
        w(309, 1749, "Niewierny Jankiel Wigdorowicz", "Powód", "Sprawa z 14 V 1749"),
        w(310, 1749, "Jankiel Wigdorowicz", "Powód", "Dekret 8 zł 15 gr")
    ]),
    ("Katarzyna", "Okrasinska", "Krasinska?", "Urzędów", "Wdowa mieszczanka urzędowska skazana na spłatę 8 zł 15 gr w dwóch ratach Janklowi Wigdorowiczowi (1749)", [
        w(309, 1749, "uczciwa Katarzyna Okrasinska [Krasinska?] wdowa z Urzędowa", "Pozwana", "Sprawa z 14 V 1749"),
        w(310, 1749, "Katarzyna Okrasinska", "Pozwana", "Dekret z 14 V 1749")
    ]),
    ("Łukasz", "Derberdaszowicz", "Derberdowicz?", "Zamość", "Notariusz Trybunału Zamojskiego podpisujący Uniwersał o zszyciu ksiąg miejskich z 7 V 1749 r. (1749)", [
        w(310, 1749, "Lucas Derberdaszowicz [Derberdowicz?] Notarius Actuarius", "Notariusz Trybunału", "Uniwersał Trybunału Zamojskiego")
    ]),
    ("Zofia", "Jardzykowa", "Jazdzykowa", "Kraśnik", "Wdowa po Wojciechu Jardzyku przeprowadzająca taksę (277 zł) i podział majątku między synów i zięcia Szymona Marca (1749)", [
        w(311, 1749, "uczciwa Zofia Jardzykowa [Jazdzykowa] wdowa", "Powódka", "Dylacja z 16 V 1749"),
        w(315, 1749, "uczciwa Zofia Jardzykowa wdowa", "Matka / Dzieląca majątek", "Taksa i podział 227 zł"),
        w(316, 1749, "Zof. Jardzyk (+)", "Podpisująca", "Zatwierdzenie podziału")
    ]),
    ("Szymon", "Marzec", "", "Kraśnik", "Zięć Zofii Jardzykowej przejmujący pół ćwierci pola i chałupę w dziale rodzinnym z obowiązkiem spłat (1749)", [
        w(311, 1749, "uczciwy Szymon Marzec zięć", "Pozwany", "Dylacja z 16 V 1749"),
        w(315, 1749, "Szymon Marzec zięć", "Spadkobierca", "Podział Jardzyków"),
        w(316, 1749, "Szymon Marzec (+)", "Podpisujący", "Zatwierdzenie podziału")
    ]),
    ("Jakub", "Maziarczyk", "", "Kraśnik", "Pogorzelec pozywający Jana Ćwieka o podpalenie przez jego córkę Katarzynę i otrzymujący 40 zł odszkodowania (1749)", [
        w(311, 1749, "uczciwy Jakub Maziarczyk", "Powód", "Inkwizycja i dylacja z 16 V 1749"),
        w(313, 1749, "uczciwy Jakub Maziarczyk", "Powód", "Rejestr strat pożarowych"),
        w(314, 1749, "Jakub Maziarczyk", "Powód", "Dekret 40 zł odszkodowania")
    ]),
    ("Wojciech", "Łątowski", "Łątkowski?", "Kraśnik", "Świadek zeznający o zabiegach Jana Ćwieka i jego żony o ugodę z Jakubem Maziarczykiem (1749)", [
        w(311, 1749, "1mus Testis Uczciwy Wojciech Łątowski [Łątkowski?]", "Świadek", "Inkwizycja z 16 V 1749")
    ]),
    ("Jan", "Ćwiek", "", "Kraśnik", "Ojciec Katarzyny Ćwiekówny skazany na 190 zł odszkodowania pogorzelcom i 2 niedziele więzienia za brak dozoru nad córką (1749)", [
        w(311, 1749, "Jan Ćwiek", "Pozwany", "Sprawa podpalenia"),
        w(312, 1749, "uczciwy Jan Ćwiek", "Właściciel żupanów", "Taksa żupanów u Eliasza"),
        w(313, 1749, "Jan Ćwiek", "Pozwany", "Proces o podpalenie"),
        w(314, 1749, "Jan Ćwiek", "Pozwany / Skazany", "Wyrok 150 + 40 zł")
    ]),
    ("Antoni", "Wilczyński", "", "Kraśnik", "Główny poszkodowany w pożarze (spalona chałupa, stodoła i zboże), któremu przysądzono 150 zł odszkodowania od Jana Ćwieka (1749)", [
        w(311, 1749, "uczciwy Antoni Wilczyński", "Powód", "Sprawa podpalenia"),
        w(313, 1749, "uczciwy Antoni Wilczyński", "Powód", "Spis strat pożarowych"),
        w(314, 1749, "Antoni Wilczyński", "Powód", "Dekret 150 zł i przysięga"),
        w(315, 1749, "Antoni Wilczyński", "Składający przysięgę", "Przysięga z 23 V 1749")
    ]),
    ("Jakub", "Kosarz", "Tokarz?", "Kraśnik", "Współpowód z Tomaszem Młynarczykiem i Zofią Komornicą o zginione zboże w młynie (1749)", [
        w(311, 1749, "uczciwy Jakub Kosarz [Tokarz?]", "Powód", "Sprawa z 16 V 1749")
    ]),
    ("Zofia", "Komornica", "", "Kraśnik", "Współpowódka, której zginęła ćwierć żyta we młynie Jana Szubartowskiego (1749)", [
        w(311, 1749, "uczciwa Zofia Komornica", "Powódka", "Sprawa o zboże w młynie"),
        w(319, 1749, "Zofia Komornica", "Powódka", "Dekret o zwrot ćwierci żyta")
    ]),
    ("Paweł", "Jankowski", "Jarkowski?", "Kraśnik", "Młynarczyk pozwany o zginione zboże w młynie (1749)", [
        w(311, 1749, "Paweł Jankowski [Jarkowski?]", "Pozwany", "Dylacja z 16 V 1749")
    ]),
    ("[N.N.]", "Dąbrowolski", "Dobrowolski?", "Kraśnik (garnizon)", "Kapral kompanii J.K.M. pozywający Adamową Tokarczykową o sprzedany srebrny krzyżyk i pierścionek (1749)", [
        w(312, 1749, "Pan Dąbrowolski [Dobrowolski?] Kapral tey Kompanii J.K.M.", "Powód", "Dekret z 21 V 1749")
    ]),
    ("Adamowa", "Tokarczykowa", "", "Kraśnik", "Skazana na 1 grzywnę powodowi i 1 grzywnę sądowi za sprzedaż srebra żony kaprala złotnikowi (1749)", [
        w(312, 1749, "uczciwa Adamowa Tokarczykowa", "Pozwana", "Dekret z 21 V 1749")
    ]),
    ("Eliasz", "Krawiec", "", "Kraśnik (kahał)", "Krawiec, u którego znajdowały się w zastawie dwa żupany Jana Ćwieka (1749)", [
        w(312, 1749, "Eliasz Krawiec zięć manelowy", "Zastawnik", "Taksa żupanów z 21 V 1749")
    ]),
    ("Jan", "Klimek", "", "Kraśnik", "Parobek Józefa Gąski składający zaprzysiężone zeznanie przeciw Katarzynie Ćwiekównie w sprawie podpalenia (1749)", [
        w(312, 1749, "Jan Klimek", "Świadek", "Przesłuchanie z 23 V 1749"),
        w(313, 1749, "Jan Klimek parobek Józefa Gąski", "Świadek", "Przysięga z 23 V 1749")
    ]),
    ("Katarzyna", "Ćwiekówna", "", "Kraśnik", "Córka Jana Ćwieka uznana za sprawczynię podpalenia, uwolniona od stosu z powodu stanu umysłu (1749)", [
        w(312, 1749, "Katarzyna córka Jana Ćwieka", "Oskarżona", "Zeznanie Klimka"),
        w(313, 1749, "Katarzyna córka Jana Ćwieka", "Oskarżona", "Proces o podpalenie"),
        w(314, 1749, "Katarzyna córka Jana Ćwieka", "Skazana (niepoczytalna)", "Wyrok z 23 V 1749")
    ]),
    ("Franciszka", "Maziarczykowa", "", "Kraśnik", "Wdowa pogorzelczyni zeznająca pod sumieniem w sprawie podpalenia (1749)", [
        w(313, 1749, "uczciwa wdowa Franciszka Maziarczykowa", "Świadek", "Zeznanie z 23 V 1749")
    ]),
    ("Krzysztof", "Grzymek", "", "Kraśnik", "Sąsiad przechowujący krowę pogorzelca Antoniego Wilczyńskiego, zjedzoną później przez wilki (1749)", [
        w(314, 1749, "Krzysztof Grzymek", "Wspomniany", "Proces o podpalenie")
    ]),
    ("Anna", "Ćwiekowa", "", "Kraśnik", "Żona Jana Ćwieka broniąca się przed zarzutami pogorzelców (1749)", [
        w(314, 1749, "Anna małżonka Jana Ćwieka", "Pozwana", "Wyrok z 23 V 1749")
    ]),
    ("Maciej", "Wójcik", "Wójcik?", "Kraśnik", "Współprzysięgający z pogorzelcem Antonim Wilczyńskim (1749)", [
        w(315, 1749, "Maciej Wójcik [?]", "Współprzysięgający", "Przysięga z 23 V 1749")
    ]),
    ("Wojciech", "Jardzyk", "", "Kraśnik", "Nieboszczyk, po którego śmierci otaksowano grunty na 277 zł i spłacono 50 zł za woły na pogrzeb (zm. przed 1749)", [
        w(315, 1749, "nieboszczyk Wojciech Jardzyk", "Zmarły", "Taksa z 23 V 1749")
    ]),
    ("Grzegorz", "Jardzyk", "", "Kraśnik", "Syn Wojciecha i Zofii Jardzyków, spadkobierca w dziale rodzinnym oraz ręczący za Józefem Jardzykiem (1749)", [
        w(315, 1749, "Grzegorz [Jardzyk]", "Spadkobierca", "Podział Jardzyków"),
        w(316, 1749, "Grzegorz Jardzyk (+)", "Podpisujący", "Zatwierdzenie podziału"),
        w(324, 1749, "uczciwy Grzegorz Jardzyk", "Ręczyciel", "Rękojmia za Józefem Jardzykiem")
    ]),
    ("Antoni", "Jardzik", "Jardzyk", "Kraśnik", "Syn Wojciecha i Zofii Jardzyków podpisujący własnoręcznie akt podziału majątku (1749)", [
        w(315, 1749, "Antoni [Jardzik]", "Spadkobierca", "Podział Jardzyków"),
        w(316, 1749, "Antoni Jardzik", "Podpisujący własnoręcznie", "Zatwierdzenie podziału")
    ]),
    ("Józef", "Jardzyk", "Jardak?", "Kraśnik", "Syn Wojciecha i Zofii Jardzyków oraz skazany na 6 grzywien za pobicie Piotra Mazurka (1749)", [
        w(315, 1749, "Józef [Jardzyk]", "Spadkobierca", "Podział Jardzyków"),
        w(323, 1749, "Józef Jardzyk", "Oskarżony", "Obdukcja Piotra Mazurka"),
        w(324, 1749, "uczciwy Józef Jardzyk", "Skazany", "Dekret 6 grzywien i rękojmia")
    ]),
    ("Necha", "Eliaszowa", "", "Kraśnik (kahał)", "Obywatelka kraśnicka skarżąca winiarza Matyasza Brudziaka o kradzież dwóch garnków gorzałki (1749)", [
        w(316, 1749, "Niewierna Necha Eliaszowa obywatelka kraśnicka", "Poszkodowana", "Skarga z 23 V 1749")
    ]),
    ("Matyasz", "Brudziak", "", "Kraśnik", "Winiarz oskarżony przez Nechę Eliaszową o kradzież dwóch garnków gorzałki (1749)", [
        w(316, 1749, "Matyasz Brudziak winiarz", "Oskarżony", "Skarga Nechy Eliaszowej")
    ]),
    ("Łukasz", "Pełka", "Petka?", "Kraśnik", "Świadek zeznający szczegółowo o sporach małżeńskich Marcina Madeyczyka z żoną (1749)", [
        w(316, 1749, "1mus Testis Uczciwy Łukasz Pełka", "Świadek", "Inkwizycja z 28 V 1749"),
        w(317, 1749, "Łukasz Pełka", "Świadek", "Dokończenie zeznania")
    ]),
    ("Marcin", "Madeyczyk", "", "Kraśnik", "Zięć Mikołaja Nowaczka skazany na 3 grzywny i napomniany w sprawie traktowania żony (1749)", [
        w(316, 1749, "uczciwy Marcin Madeyczyk", "Wnioskodawca", "Inkwizycja z 28 V 1749"),
        w(317, 1749, "uczciwy Marcin Madeyczyk zięć", "Pozwany", "Dekret z 28 V 1749"),
        w(318, 1749, "Marcin Madeyczyk", "Pozwany", "Kara 3 grzywien i 1 dzień więzienia")
    ]),
    ("Mikołaj", "Nowaczek", "", "Kraśnik", "Teść Marcina Madeyczyka wygrywający dekret zobowiązujący zięcia do poprawy (1749)", [
        w(316, 1749, "Mikołaj Nowaczek", "Teść", "Zeznanie Łukasza Pełki"),
        w(317, 1749, "uczciwy Mikołaj Nowaczek", "Powód", "Dekret z 28 V 1749")
    ]),
    ("Jan", "Fiatkowicz", "", "Kraśnik", "Mieszczanin pozywający Łukasza Macata o pobicie (1749)", [
        w(318, 1749, "uczciwy Jan Fiatkowicz", "Powód", "Dylacja z 28 V 1749")
    ]),
    ("Łukasz", "Macat", "", "Kraśnik", "Pozwany przez Jana Fiatkowicza o pobicie (1749)", [
        w(318, 1749, "uczciwy Łukasz Macat", "Pozwany", "Dylacja z 28 V 1749")
    ]),
    ("Jan Michał", "Dąbrowski", "", "Kraśnik", "Powód w sprawie o szkodę w jęczmieniu i życie przeciw Wawrzyńcowi Wróblowi (1749)", [
        w(318, 1749, "Pan Jan Michał Dąbrowski", "Poszkodowany", "Dwie wizje szkody z 29–30 V 1749"),
        w(319, 1749, "Pan Dąbrowski", "Powód", "Dekret z 30 V 1749")
    ]),
    ("Wawrzyniec", "Wróbel", "", "Kraśnik", "Pozwany o szkodę w zbożu Dąbrowskiego, który doprowadził do ukarania taksatorów za zawyżenie strat (1749)", [
        w(318, 1749, "uczciwy Wawrzyniec Wróbel", "Pozwany", "Wizje szkody z 29–30 V 1749"),
        w(319, 1749, "uczciwy Wawrzyniec Wróbel", "Pozwany", "Dekret 4 snopów jęczmienia")
    ]),
    ("Jan", "Szubartowski", "Szubertowski?", "Kraśnik", "Ławnik oraz gospodarz młyna zobowiązany do zwrotu 3 ćwierci zboża poszkodowanym (1749)", [
        w(318, 1749, "Jan Szubartowski Ławnik", "Ławnik", "Wizja z 30 V 1749"),
        w(320, 1749, "Sławetny Jan Szubartowski", "Gospodarz młyna / Pozwany", "Dekret młynarski z 30 V 1749")
    ]),
    ("Antoni", "Suliczyński", "Szuliczyński?", "Kraśnik", "Ławnik uczestniczący w powtórnej wizji szkody u Pana Dąbrowskiego (1749)", [
        w(318, 1749, "Antoni Szuliczyński [Suliczyński] Ławnik", "Ławnik", "Wizja z 30 V 1749")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik uczestniczący w powtórnej wizji szkody u Pana Dąbrowskiego (1749)", [
        w(318, 1749, "Antoni Pilaszkiewicz Ławnik", "Ławnik", "Wizja z 30 V 1749")
    ]),
    ("Andrzej", "Sadowski", "", "Kraśnik", "Pisarz miejski uczestniczący w wizji szkody u Pana Dąbrowskiego (1749)", [
        w(318, 1749, "Andrzej Sadowski Pisarz", "Pisarz", "Wizja z 30 V 1749")
    ]),
    ("Łukasz", "Krzeszowski", "Kreszowski?, Kresiowski?", "Kraśnik", "Sławetny ukarany grzywną za niesprawiedliwe zawyżenie taksy szkody u Dąbrowskiego (1749)", [
        w(318, 1749, "Sławetny Łukasz Krzeszowski", "Taksator", "Wizja z 30 V 1749"),
        w(319, 1749, "Sławetny Łukasz Krzeszowski", "Ukarany taksator", "Kara za zawyżenie szkody")
    ]),
    ("Jakub", "Wojciechowski", "", "Kraśnik", "Poszkodowany, któremu zginęło półtora korca żyta we młynie Jana Szubartowskiego (1749)", [
        w(319, 1749, "uczciwy Jakub Wojciechowski", "Powód", "Dekret młynarski z 30 V 1749")
    ]),
    ("[N.N.]", "Stryński", "", "Kraśnik (okolica)", "Szlachetnie urodzony protestujący przeciw Mikołajowi Biegajowi o pobicie służebnej przy wołach (1749)", [
        w(320, 1749, "Szlachetnie Urodzony Pan Stryński", "Protestujący", "Protest z 31 V 1749")
    ]),
    ("Izrael", "Ayzykowicz", "", "Kraśnik (kahał)", "Starozakonny pozywający Józefa Gąskę o faskę kwaśnego miodu (1749)", [
        w(320, 1749, "Niewierny Izrael Ayzykowicz", "Powód", "Sprawa z 11 VI 1749"),
        w(321, 1749, "Izrael Ayzykowicz", "Powód", "Dylacja z 11 VI 1749")
    ]),
    ("Józef", "Gąska", "", "Kraśnik", "Mieszczanin pozwany przez Izraela Ayzykowicza o faskę miodu z własnej pasieki (1749)", [
        w(320, 1749, "uczciwy Józef Gąska", "Pozwany", "Sprawa z 11 VI 1749"),
        w(321, 1749, "uczciwy Józef Gąska", "Pozwany", "Inkwizycja Michała Wolaka")
    ]),
    ("Motek", "[Kupiec żydowski]", "", "Kraśnik (kahał)", "Starozakonny odmawiający kupna kwaśnego miodu od Izraela Ayzykowicza (1749)", [
        w(320, 1749, "Niewierny Motek", "Wspomniany", "Sprawa o miód z 11 VI 1749")
    ]),
    ("Wechna", "Janklowa", "", "Kraśnik (kahał)", "Wdowa arendarka kraśnicka broniąca czci swojej siostry Chai przed pomówieniami Żydówki Reyzy (1749)", [
        w(321, 1749, "Niewierna Wechna Wdowa Arendarka Kraśnicka", "Wnioskodawczyni", "Inkwizycja z 13 VI 1749"),
        w(322, 1749, "Niewierna Wechna Janklowa Wdowa Arendarka Kraśnicka", "Manifestująca", "Manifestacja z 13 VI 1749"),
        w(323, 1749, "Wechna Janklowa", "Manifestująca", "Dokończenie manifestacji")
    ]),
    ("Eliasz", "Gorajski", "", "Kraśnik (kahał)", "Świadek zeznający o rozmowie u Dawida Michlowicza z Żydówką Reyzą (1749)", [
        w(321, 1749, "1mus Testis Niewierny Eliasz Gorajski", "Świadek", "Inkwizycja z 13 VI 1749")
    ]),
    ("Dawid", "Michlowicz", "", "Kraśnik (kahał)", "Gospodarz szynku/piwiarni, u którego rozmawiali Eliasz Gorajski i Reyza (1749)", [
        w(321, 1749, "Dawid Michlowicz", "Wspomniany", "Zeznanie Eliasza Gorajskiego")
    ]),
    ("Reyza", "[Żydówka kraśnicka]", "", "Kraśnik (kahał)", "Obywatelka kraśnicka oskarżona o rozpowiadanie zniesławiającego snu o siostrze arendarki (1749)", [
        w(321, 1749, "Żydówka Reyza", "Wspomniana", "Zeznanie Eliasza Gorajskiego"),
        w(322, 1749, "Niewierna Żydówka Reyza Obywatelka Kraśnicka", "Protestowana", "Manifestacja Wechny i Chai")
    ]),
    ("Abciowa", "[Żydówka kraśnicka]", "", "Kraśnik (kahał)", "Kobieta oskarżana o podżeganie Reyzy oraz teściowa ławnika Szymona Krzeszowskiego (1749)", [
        w(321, 1749, "Abciowa", "Wspomniana", "Zeznanie Eliasza Gorajskiego"),
        w(322, 1749, "Abciowa", "Wspomniana", "Manifestacja Wechny i Chai"),
        w(325, 1749, "Abciowa", "Teściowa Krzeszowskiego", "Manifestacja Moskowicza")
    ]),
    ("Dawidowa", "[Żydówka kraśnicka]", "", "Kraśnik (kahał)", "Wspomniana z Abciową w zeznaniu Eliasza Gorajskiego (1749)", [
        w(321, 1749, "Dawidowa", "Wspomniana", "Zeznanie Eliasza Gorajskiego")
    ]),
    ("Zelman", "[Strażnik żydowski]", "", "Kraśnik (kahał)", "Strażnik żydowski poświadczający zeznanie Eliasza Gorajskiego (1749)", [
        w(321, 1749, "strażnik żydowski Zelman", "Świadek", "Inkwizycja z 13 VI 1749")
    ]),
    ("Mosiek", "[Strażnik żydowski]", "", "Kraśnik (kahał)", "Strażnik żydowski poświadczający zeznanie Eliasza Gorajskiego (1749)", [
        w(321, 1749, "strażnik żydowski Mosiek", "Świadek", "Inkwizycja z 13 VI 1749")
    ]),
    ("Michał", "Wolak", "", "Rzeczyca Księża", "Pracowity ze wsi Rzeczyca Księża zeznający o podkurzaniu pszczół u Józefa Gąski (1749)", [
        w(321, 1749, "Pracowity Michał Wolak ze wsi Rzeczycy Księżey", "Świadek", "Inkwizycja z 13 VI 1749")
    ]),
    ("Chaja", "[Siostra Wechny]", "", "Kraśnik (kahał)", "Siostra arendarki Wechny współmanifestująca w obronie swojej czci panieńskiej (1749)", [
        w(322, 1749, "Chaja siostra Wechny", "Manifestująca", "Manifestacja z 13 VI 1749"),
        w(323, 1749, "Chaja", "Manifestująca", "Dokończenie manifestacji")
    ]),
    ("Weliszowa", "Berkowa", "", "Kraśnik (kahał)", "Dziewka służebna wspomniana jako szemrząca przed weselem Chai (1749)", [
        w(323, 1749, "dziewka służebna Weliszowa Berkowa", "Wspomniana", "Manifestacja Wechny i Chai")
    ]),
    ("Piotr", "Mazurek", "", "Rzeczyca Ziemiańska", "Pracowity ze wsi Ziemiańska Rzeczyca pobity drewnem przez Józefa Jardzyka i Jana Tokarczyka (1749)", [
        w(323, 1749, "pracowity Piotr Mazurek ze wsi Ziemiańskiey Rzeczycy", "Poszkodowany / Powód", "Obdukcja i dekret z 16 VI 1749"),
        w(324, 1749, "Piotr Mazurek", "Powód", "Dekret 6 grzywien")
    ]),
    ("Marianna", "Dęgalowa", "", "Kraśnik", "Świadek bójki pod wsią i pobicia Piotra Mazurka przez Józefa Jardzyka (1749)", [
        w(323, 1749, "1mus Testis Maryanna Dęgalowa", "Świadek", "Inkwizycja z 16 VI 1749")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Sławetny manifestujący przeciw szafarzowi Wojciechowi Frankiewiczowi o obelgi na rynku (1749)", [
        w(324, 1749, "Sławetny Grzegorz Pilaszkiewicz", "Manifestujący", "Manifestacja z 16 VI 1749"),
        w(325, 1749, "Grzegorz Pilaszkiewicz", "Manifestujący", "Dokończenie manifestacji")
    ]),
    ("Wojciech", "Frankiewicz", "", "Kraśnik", "Szafarz miejski protestowany przez Grzegorza Pilaszkiewicza o lżenie na rynku (1749)", [
        w(324, 1749, "Sławetny Wojciech Frankiewicz Szafarz", "Protestowany", "Manifestacja z 16 VI 1749"),
        w(325, 1749, "Wojciech Frankiewicz", "Protestowany", "Dokończenie manifestacji")
    ]),
    ("Eliasz", "Moskowicz", "", "Kraśnik (kahał)", "Obywatel kraśnicki manifestujący z synem Szmulem przeciw Berkowi Abraamowiczowi o zatrzymanie wozu do Wrocławia (1749)", [
        w(325, 1749, "Niewierny Eliasz Moskowicz obywatel kraśnicki", "Manifestujący", "Manifestacja z 16 VI 1749")
    ]),
    ("Szmul", "Eliaszowicz", "", "Kraśnik (kahał)", "Kupiec żydowski udający się z towarem do Wrocławia, którego transport zatrzymał Berek Abraamowicz (1749)", [
        w(325, 1749, "Szmul syn Eliasza Moskowicza", "Manifestujący / Kupiec", "Manifestacja o handel z Wrocławiem")
    ]),
    ("Szymon", "Krzeszowski", "Kreszowski?", "Kraśnik", "Ławnik kraśnicki (zięć Abciowej, siostrzeniec Berka) wspominany przy zatrzymaniu furmanów (1749)", [
        w(325, 1749, "ławnik Szymon Krzeszowski zięć Abciowej", "Ławnik", "Manifestacja Eliasza Moskowicza")
    ]),
    ("[N.N.]", "Kasperski", "", "Kraśnik", "IMć Pan Gubernator Klucza Kraśnickiego nakazujący wypuścić kupców udających się do Wrocławia (1749)", [
        w(325, 1749, "IMć Pan Kasperski Gubernator Klucza Kraśnickiego", "Gubernator klucza", "Interwencja z 16 VI 1749")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part13.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part13.json ({len(gen_data)} profili) i CSV.")
