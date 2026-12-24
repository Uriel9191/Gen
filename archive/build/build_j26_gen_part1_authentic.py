import csv
import json

gen_data = []
by_key = {}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p.get("wariant_nazwiska", "").split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        p["wariant_nazwiska"] = ", ".join(list(dict.fromkeys(existing_vars + new_vars)))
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
        min_rok = years[0] if years else 1701
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": skany_roboczo,
            "skany_list": skany_list,
            "zakres_lat": zakres_lat,
            "min_rok": min_rok,
            "liczba_wystapien": len(wystapienia_nowe),
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(rec)
        by_key[key] = rec


def w(skan, rok, zapis_zrodlowy, rola, kontekst):
    return {
        "skan": skan,
        "rok": rok,
        "zapis_zrodlowy": zapis_zrodlowy,
        "rola": rola,
        "kontekst": kontekst,
    }


entries = [
    ("Jakub", "Golec", "", "Zakrzów", "Mieszkaniec Zakrzowa protestujący w sprawie skradzionego konia wartości 60 zł (1701)", [
        w(6, 1701, "Jakub Golec z Zakrzowa", "Protestujący", "Protestacja z 3 I 1701")
    ]),
    ("Jakub", "Soliński", "Goliński?", "Zakrzów", "Świadek z Zakrzowa obecny przy protestacji Jakuba Golca (1701)", [
        w(6, 1701, "Jakub Soliński [Goliński?]", "Świadek", "Protestacja z 3 I 1701")
    ]),
    ("Wojciech", "Oleśko", "Błesik?", "Zakrzów", "Świadek z Zakrzowa obecny przy protestacji Jakuba Golca (1701)", [
        w(6, 1701, "Wojciech Oleśko [Błesik?]", "Świadek", "Protestacja z 3 I 1701")
    ]),
    ("Lejb", "(Żyd arendarz)", "Moszko?", "Kraśnik (okolice)", "Żyd arendarz, od którego kupiono gniadego konia za 60 zł (1701)", [
        w(6, 1701, "Żyd Lejb [Moszko?] arendarz", "Sprzedający konia", "Protestacja z 3 I 1701")
    ]),
    ("Maciej", "Pietrowczyk", "", "Kraśnik (Przedmieście)", "Przedmieszczanin pobity w nocy w karczmie Barucha przez Szymona Tokarczyka (1701)", [
        w(7, 1701, "H. Mathias Pietrowczyk", "Poszkodowany (obdukcja)", "Protestacja i obdukcja z 3 I 1701")
    ]),
    ("Szymon", "Tokarczyk", "", "Kraśnik", "Sprawca pobicia Macieja Pietrowczyka w karczmie Barucha (1701)", [
        w(7, 1701, "Simon Tokarczyk", "Sprawca pobicia", "Protestacja Pietrowczyka")
    ]),
    ("Baruch", "(Żyd karczmarz)", "", "Kraśnik", "Karczmarz żydowski, w którego domu doszło do pobicia Macieja Pietrowczyka (1701)", [
        w(7, 1701, "Baruch karczmarz", "Gospodarz karczmy", "Protestacja z 3 I 1701")
    ]),
    ("Jakub", "(Żyd)", "", "Kraśnik", "Obywatel kraśnicki pobity i obrabowany na drodze z jarmarku przez Kaspra Barana (1701)", [
        w(7, 1701, "Jakub Żyd obywatel kraśnicki", "Poszkodowany (obdukcja)", "Obdukcja z 10 I 1701")
    ]),
    ("Kasper", "Baran", "", "Kraśnik (okolice)", "Pracowity oskarżony o pobicie i obrabowanie Żyda Jakuba (1701)", [
        w(7, 1701, "Pracowity Kasper syn Barana", "Sprawca napadu", "Obdukcja z 10 I 1701")
    ]),
    ("Aron", "Mojżeszowicz", "", "Kraśnik", "Starozakonny obywatel kraśnicki skarżący o nocne najście na dom z szablami (1701)", [
        w(8, 1701, "Starozakonny Aron Mojżeszowicz", "Protestujący", "Skarga z 10 I 1701")
    ]),
    ("Antoni", "Grymuza", "Jan?", "Kraśnik", "Oskarżony przez Arona Mojżeszowicza o najście na dom z szablami (1701)", [
        w(8, 1701, "Antoni [Jan?] Grymuza", "Pozwany", "Skarga z 10 I 1701")
    ]),
    ("Jan", "Barankiewicz", "", "Kraśnik", "Młodzian (1701), następnie burmistrz i wójt kraśnicki (1719)", [
        w(8, 1701, "Jan Barankiewicz młodzian", "Pozwany", "Skarga Arona Mojżeszowicza"),
        w(15, 1719, "Jan Barankiewicz burmistrz", "Burmistrz", "Intromisja ks. Żmijewskiego"),
        w(18, 1719, "Jan Barankiewicz", "Strona", "Mandat ordynata Zamoyskiego"),
        w(20, 1719, "Jan Barankiewicz wójt", "Wójt", "Intromisja na Górach"),
        w(23, 1719, "Jan Barankiewicz burmistrz", "Burmistrz", "Sprawa domu za 1700 zł"),
    ]),
    ("Wojciech", "Kostecki", "", "Kraśnik (Piaski)", "Syn śp. Wojciecha Kosteckiego sprzedający z bratem Mateuszem rolę na Piaskach za 237 zł (1703)", [
        w(13, 1703, "Wojciech Kostecki", "Sprzedający", "Sprzedaż roli z 30 IV 1703")
    ]),
    ("Mateusz", "Kostecki", "", "Kraśnik (Piaski)", "Syn śp. Wojciecha Kosteckiego współsprzedający rolę na Piaskach za 237 zł (1703)", [
        w(13, 1703, "Mateusz Kostecki", "Współsprzedający", "Sprzedaż roli z 30 IV 1703")
    ]),
    ("Jan", "Zamoyski", "", "Kraśnik", "Burmistrz kraśnicki i opiekun przy sprzedaży roli Kosteckich (1703)", [
        w(13, 1703, "Jan Zamoyski burmistrz", "Burmistrz / Opiekun / Wierzyciel", "Sprzedaż roli za 237 zł")
    ]),
    ("Jan", "Kostecki", "", "Kraśnik (Piaski)", "Burmistrz kraśnicki, sąsiad roli Kosteckich na Piaskach (1703)", [
        w(13, 1703, "Jan Kostecki burmistrz", "Sąsiad (burmistrz)", "Granice roli na Piaskach")
    ]),
    ("Bartłomiej", "Kostecki", "", "Kraśnik (Piaski)", "Nabywca roli na Piaskach od Wojciecha i Mateusza Kosteckich za 237 zł (1703)", [
        w(13, 1703, "Bartłomiej Kostecki", "Nabywca", "Kupno roli z 30 IV 1703")
    ]),
    ("Agnieszka", "Tokarzówna", "Kostecka", "Kraśnik (Piaski)", "Żona Bartłomieja Kosteckiego współnabywczyni roli na Piaskach (1703)", [
        w(13, 1703, "Agnieszka Tokarzówna", "Współnabywczyni", "Kupno roli z 30 IV 1703")
    ]),
    ("Agnieszka", "Barankiewiczówna", "Kostecka", "Kraśnik (Piaski)", "Wdowa po Wojciechu Kosteckim odbierająca 100 zł ze sprzedaży roli (1703)", [
        w(13, 1703, "Agnieszka Barankiewiczówna", "Odbiorczyni spłaty (100 zł)", "Sprzedaż roli z 30 IV 1703")
    ]),
    ("Józef", "Wilk", "", "Kraśnik", "Mieszczanin kraśnicki, wierzyciel na 30 zł (1703) i pełnomocnik przy ugodzie (1719)", [
        w(13, 1703, "Józef Wilk", "Wierzyciel (30 zł)", "Sprzedaż roli Kosteckich"),
        w(12, 1719, "Józef Wilk", "Pełnomocnik", "Ugoda Barankiewicza z Bielą"),
    ]),
    ("Marjanna", "Moszkowiczowa", "Moszkowa", "Kraśnik", "Żydówka kraśnicka odbierająca 30 zł (1703) i dochodząca długów (1719)", [
        w(13, 1703, "Marjanna Moszkowiczowa", "Wierzycielka (30 zł)", "Sprzedaż roli Kosteckich"),
        w(11, 1719, "Marjanka Moszkowa", "Powódka", "Sprawa z Andrzejem Krygałem"),
        w(12, 1719, "Marjanka Moszkowiczowa", "Powódka", "Sprawa z Janem Kępą"),
        w(14, 1719, "Marjanka", "Powódka", "Sprawy o 5 zł 15 gr"),
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Burmistrz kraśnicki podpisujący akt sprzedaży roli na Piaskach (1703)", [
        w(13, 1703, "Stanisław Solecki burmistrz", "Burmistrz", "Podpis pod aktem 30 IV 1703")
    ]),
    ("Stefan", "Pietraszko", "", "Kraśnik", "Urzędnik miejski podpisujący akt sprzedaży roli (1703)", [
        w(13, 1703, "Stefan Pietraszko", "Urzędnik miejski", "Podpis pod aktem 30 IV 1703")
    ]),
    ("Tomasz", "Dębicki", "", "Kraśnik", "Urzędnik miejski podpisujący akt sprzedaży roli (1703)", [
        w(13, 1703, "Tomasz Dębicki", "Urzędnik miejski", "Podpis pod aktem 30 IV 1703")
    ]),
    ("Tomasz", "Żabka", "", "Kraśnik", "Urzędnik miejski podpisujący akt sprzedaży roli (1703)", [
        w(13, 1703, "Tomasz Żabka", "Urzędnik miejski", "Podpis pod aktem 30 IV 1703")
    ]),
    ("Tomasz", "Janiewicz", "", "Kraśnik", "Wójt kraśnicki podpisujący akt sprzedaży roli na Piaskach (1703)", [
        w(13, 1703, "Tomasz Janiewicz wójt", "Wójt", "Podpis pod aktem 30 IV 1703")
    ]),
    ("Tomasz", "Pękalski", "Kędzierski?", "Kraśnik", "Kowal zeznający w sprawie Stanisława Bałaty (1719)", [
        w(9, 1719, "Tomasz Pękalski [Kędzierski?] kowal", "Świadek / Kowal", "Zeznanie z 1719 r.")
    ]),
    ("Stanisław", "Bałata", "Bołata?", "Kraśnik", "Strona w sprawie przed sądem wójtowskim (1719)", [
        w(9, 1719, "Stanisław Bałata", "Strona", "Wpis z 1719 r.")
    ]),
    ("Łukasz", "Dziewiński", "", "Kraśnik", "Mieszczanin wzmiankowany w zeznaniu Tomasza Pękalskiego (1719)", [
        w(9, 1719, "Łukasz Dziewiński", "Osoba wzmiankowana", "Wpis z 1719 r.")
    ]),
    ("Tomasz", "Bębik", "", "Kraśnik", "Rajca kraśnicki wzmiankowany w sprawie Bałaty (1719)", [
        w(9, 1719, "Tomasz Bębik rajca", "Rajca", "Wpis z 1719 r.")
    ]),
    ("Wojciech", "Łukman", "", "Kraśnik", "Powód przeciw Stanisławowi Królikowi o 4 zł długu (1719)", [
        w(9, 1719, "Wojciech Łukman", "Powód", "Sprawa z 24 VI 1719")
    ]),
    ("Stanisław", "Królik", "", "Kraśnik", "Pozwany przez Wojciecha Łukmana o 4 zł długu (1719)", [
        w(9, 1719, "Stanisław Królik", "Pozwany", "Sprawa z 24 VI 1719")
    ]),
    ("Stanisław", "Biegaj", "", "Kraśnik (Piaski)", "Mieszczanin osiadły na Piaskach, w licznych sporach o kradzieże i pasamany (1719)", [
        w(9, 1719, "Stanisław Biegaj", "Strona (inkwizycja)", "Inkwizycja z 1 II 1719"),
        w(10, 1719, "H. Stanislaus Biegaj", "Protestujący", "Protestacja z 1719 r."),
        w(15, 1719, "Stanisław Biegaj", "Nowo przyjęty na Piaski", "Przyjęcie do prawa"),
        w(16, 1719, "Stanisław Biegaj", "Powód", "Sprawa przeciw Stanisławowi Bębikowi"),
        w(17, 1719, "Stanisław Biegaj", "Strona", "Zeznanie Jakuba Łazkiewicza"),
        w(18, 1719, "Stanisław Biegaj", "Pozwany", "Sprawa Icka Jarosławskiego"),
        w(19, 1719, "Stanisław Biegaj", "Pozwany", "Wyrok o przysięgę oczyszczającą"),
        w(22, 1719, "Stanisław Biegaj", "Protestujący", "Manifestacja przeciw Janowi Jarosławskiemu"),
    ]),
    ("Maciej", "Kępa", "", "Kraśnik", "Świadek w inkwizycji Stanisława Biegaja (1719)", [
        w(9, 1719, "Maciej Kępa", "Świadek", "Inkwizycja z 1 II 1719")
    ]),
    ("Jan", "Chudzyński", "Chudzicki?", "Kraśnik", "Powód przeciw Stanisławowi Bale o 14 zł (1719)", [
        w(10, 1719, "Jan Chudzyński", "Powód", "Sprawa z 1719 r.")
    ]),
    ("Stanisław", "Bała", "", "Kraśnik", "Pozwany przez Jana Chudzyńskiego o 14 zł (1719)", [
        w(10, 1719, "Stanisław Bała", "Pozwany", "Sprawa z 1719 r.")
    ]),
    ("Jan", "Grymuza", "", "Kraśnik", "Mieszczanin w sporach z Chudzyńskim i Szymonem Szostkowskim (1719)", [
        w(10, 1719, "Jan Grymuza", "Strona", "Sprawa o 14 zł"),
        w(12, 1719, "Jan Grymuza", "Pozwany", "Sprawa Szymona Szostkowskiego"),
    ]),
    ("Adam", "Głowacki", "Słomkowski?", "Kraśnik", "Mieszczanin w sporach z Wojciechem Wąsowikiem i sprawach dłużnych (1719)", [
        w(10, 1719, "Adam Głowacki", "Powód", "Kontumacja z 1719 r."),
        w(18, 1719, "Adam Głowacki", "Pozwany", "Sprawa z Wojciechem Wąsowikiem o 50 zł"),
        w(22, 1719, "H. Adamus Głowacki", "Strona (inkwizycja)", "Inkwizycja o długi Wiatra"),
        w(25, 1719, "Adam Głowacki", "Pozwany / Protestujący", "Wyrok o suknię i protestacja"),
    ]),
    ("Sebastian", "Biegaj", "", "Kraśnik", "Powód uzyskujący kontumację (1719)", [
        w(10, 1719, "Sebastian Biegaj", "Powód", "Kontumacja z 1719 r.")
    ]),
    ("Łukasz", "Kurkowski", "Kowalczyk?", "Kraśnik", "Powód przeciw Janowi Żydowskiemu o zabitą świnię (1719)", [
        w(10, 1719, "Łukasz Kurkowski", "Powód", "Sprawa z 1719 r.")
    ]),
    ("Jan", "Żydowski", "", "Kraśnik", "Pozwany przez Łukasza Kurkowskiego o zabitą świnię (1719)", [
        w(10, 1719, "Jan Żydowski", "Pozwany", "Sprawa z 1719 r.")
    ]),
    ("Górniakowa", "(świadek)", "", "Kraśnik", "Świadek zeznająca w sprawie zabitej świni (1719)", [
        w(10, 1719, "Górniakowa", "Świadek", "Zeznanie z 1719 r.")
    ]),
    ("Szymon", "Skowron", "", "Kraśnik", "Gospodarz, którego służący zabił świnię (1719)", [
        w(10, 1719, "Szymon Skowron", "Gospodarz", "Zeznanie Górniakowej")
    ]),
    ("Kazimierz", "Solecki", "", "Kraśnik", "Burmistrz kraśnicki procesujący się z Janem Bielą o zasianie pola (1719)", [
        w(11, 1719, "Sławetny Kazimierz Solecki Burmistrz", "Powód (burmistrz)", "Wyrok o plony za 85 zł")
    ]),
    ("Jan", "Biela", "", "Kraśnik", "Mieszczanin pozwany przez burmistrza Soleckiego i w ugodzie z Kazimierzem Barankiewiczem (1719)", [
        w(11, 1719, "Jan Biela", "Pozwany", "Sprawa o zasianie pola"),
        w(12, 1719, "Jan Biela", "Strona ugody", "Ugoda na 36 zł z Barankiewiczem"),
    ]),
    ("Andrzej", "Krygał", "Szczygieł?", "Kraśnik", "Pozwany przez Żydówkę Marjankę Moszkową o sprzedaż żyta dworskiego (1719)", [
        w(11, 1719, "Andrzej Krygał", "Pozwany", "Sprawa z 1719 r."),
        w(12, 1719, "Andrzej Krygał", "Pozwany", "Dokończenie wpisu"),
    ]),
    ("Łukasz", "Kowalczyk", "", "Kraśnik", "Protestujący przeciw Stanisławowi Zielonce o uderzenie obuchem (1719)", [
        w(12, 1719, "H. Lucas Kowalczyk", "Protestujący", "Dylacja z 13 III 1719")
    ]),
    ("Stanisław", "Zielonka", "Zięba?", "Kraśnik", "Pozwany przez Łukasza Kowalczyka (1719)", [
        w(12, 1719, "H. Stanislaus Zielonka", "Pozwany", "Dylacja z 13 III 1719")
    ]),
    ("Szymon", "Szostkowski", "", "Kraśnik", "Powód przeciw Janowi Grymuzie (1719)", [
        w(12, 1719, "Szymon Szostkowski", "Powód", "Dylacja z 13 III 1719")
    ]),
    ("Jan", "Kępa", "Knap?", "Kraśnik", "Pozwany przez Żydówkę Marjankę Moszkowiczową (1719)", [
        w(12, 1719, "Jan Kępa", "Pozwany", "Dylacja z 13 III 1719")
    ]),
    ("Jan", "Zielonek", "", "Kraśnik", "Powód przeciw Kazimierzowi Żywakowi o 23 zł długu po bracie Bartłomieju (1719)", [
        w(12, 1719, "Jan Zielonek", "Powód", "Dylacja z 13 III 1719"),
        w(14, 1719, "Jan Zielonek", "Powód", "Wyrok na 23 zł z 15 III 1719"),
    ]),
    ("Kazimierz", "Żywak", "Rybak?", "Kraśnik (Piaski)", "Pozwany o 23 zł przez Jana Zielonka i rękojemca na Piaskach (1719)", [
        w(12, 1719, "Kazimierz Żywak", "Pozwany", "Dylacja z 13 III 1719"),
        w(14, 1719, "Kazimierz Żywak", "Pozwany", "Wyrok na 23 zł"),
        w(15, 1719, "Kazimierz Żywak", "Rękojemca", "Przyjęcie na Piaski Biegaja i Piotrowskiego"),
    ]),
    ("Franciszek", "Łomnicki", "", "Kraśnik", "Pełnomocnik przy ugodzie Barankiewicza z Bielą (1719)", [
        w(12, 1719, "Franciszek Łomnicki", "Pełnomocnik", "Ugoda z 13 III 1719")
    ]),
    ("Kazimierz", "Barankiewicz", "", "Kraśnik", "Mieszczanin w ugodzie z Janem Bielą o 36 zł i sprawie ze Stanisławem Sokołowskim (1719)", [
        w(12, 1719, "Kazimierz Barankiewicz", "Strona ugody", "Ugoda na 36 zł"),
        w(14, 1719, "Kazimierz Barankiewicz", "Powód", "Sprawa ze Stanisławem Sokołowskim"),
    ]),
    ("Łukasz", "Szaja", "", "Kraśnik", "Uczestnik ugody Barankiewicza z Bielą (1719)", [
        w(12, 1719, "Łukasz Szaja", "Uczestnik ugody", "Ugoda z 13 III 1719")
    ]),
    ("Bartłomiej", "Kołysz", "Stopa?", "Kraśnik (Piaski)", "Pracowity z Piasków protestujący o kradzież zboża (1719)", [
        w(13, 1719, "Lab. Bartholomaeus Kołysz", "Protestujący", "Protestacja z 17 III 1719")
    ]),
    ("Marjanna", "Żywakowa", "Żywak", "Kraśnik", "Żona Kazimierza Żywaka współpozwana o 23 zł (1719)", [
        w(14, 1719, "Marjanna Żywakowa", "Współpozwana", "Wyrok z 15 III 1719")
    ]),
    ("Bartłomiej", "Zielonek", "", "Kraśnik", "Zmarły brat Jana Zielonka (zm. przed 1719)", [
        w(14, 1719, "olim Bartłomiej Zielonek", "Zmarły brat powoda", "Sprawa o 23 zł")
    ]),
    ("Józef", "Gołąb", "Grzela?", "Kraśnik", "Pozwany przez Żydówkę Marjankę o 5 zł 15 gr (1719)", [
        w(14, 1719, "Józef Gołąb", "Pozwany", "Wyrok z 15 III 1719")
    ]),
    ("Katarzyna", "Grzelkowa", "Gołębiowa?", "Kraśnik", "Powódka przeciw Szymonowi Truszkowskiemu (1719)", [
        w(14, 1719, "Katarzyna Grzelkowa", "Powódka", "Dylacja z 15 III 1719")
    ]),
    ("Szymon", "Truszkowski", "", "Kraśnik", "Pozwany przez Katarzynę Grzelkową (1719)", [
        w(14, 1719, "Szymon Truszkowski", "Pozwany", "Dylacja z 15 III 1719")
    ]),
    ("Błażej", "Stachoń", "Stachowicz?", "Kraśnik", "Pozwany przez Żydówkę Marjankę o 5 zł 15 gr (1719)", [
        w(14, 1719, "Błażej Stachoń", "Pozwany", "Wyrok z 15 III 1719")
    ]),
    ("Stanisław", "Sokołowski", "", "Kraśnik", "Pozwany przez Kazimierza Barankiewicza (1719)", [
        w(14, 1719, "Stanisław Sokołowski", "Pozwany", "Dylacja z 15 III 1719")
    ]),
    ("Lejbko", "Markowicz", "", "Kraśnik", "Żyd oświadczający się przeciw Pawłowi Sokołowi i Jakubowi Lejbowiczowi (1719)", [
        w(14, 1719, "Lejbko Markowicz", "Oświadczający się", "Wpis z 15 III 1719")
    ]),
    ("Chaim", "(Żyd)", "", "Kraśnik", "Żyd współoświadczający się z Lejbkiem Markowiczem (1719)", [
        w(14, 1719, "Chaim", "Współpowód", "Wpis z 15 III 1719")
    ]),
    ("Paweł", "Sokół", "", "Kraśnik", "Pozwany przez Żydów Lejbka Markowicza i Chaima (1719)", [
        w(14, 1719, "Paweł Sokół", "Pozwany", "Wpis z 15 III 1719")
    ]),
    ("Jakub", "Lejbowicz", "", "Kraśnik", "Żyd pozwany przez Lejbka Markowicza i Chaima (1719)", [
        w(14, 1719, "Jakub Lejbowicz", "Pozwany", "Wpis z 15 III 1719")
    ]),
    ("Stanisław", "Bębik", "", "Kraśnik", "Obwiniony o kradzieże zboża, skazany łagodnie na rózgi lub wygnanie (1719)", [
        w(15, 1719, "Stanisław Bębik", "Obwiniony", "Przyznanie do kradzieży pszenicy"),
        w(16, 1719, "Stanisław Bębik", "Skazany", "Wyrok z 20 III 1719"),
    ]),
    ("Augustyn", "Piotrowski", "", "Kraśnik (Piaski)", "Nowo przyjęty obywatel osiadający na Przedmieściu Piaski (1719)", [
        w(15, 1719, "Augustyn Piotrowski", "Nowo przyjęty na Piaski", "Przyjęcie do prawa z poręką")
    ]),
    ("Jakub", "Zieliński", "", "Kraśnik", "Kantor kościoła kraśnickiego i opiekun sierot po Adamie Zalewskim (1719)", [
        w(15, 1719, "Jakub Zieliński", "Powód", "Dylacja z Wawrzyńcem Kożuchowskim"),
        w(17, 1719, "Sławetny Jakub Zieliński kantor", "Opiekun (kantor)", "Sprzedaż części ogrodu Zalewskich za 12 zł"),
    ]),
    ("Wawrzyniec", "Kożuchowski", "", "Kraśnik", "Pozwany przez Jakuba Zielińskiego (1719)", [
        w(15, 1719, "Wawrzyniec Kożuchowski", "Pozwany", "Dylacja z 17 III 1719")
    ]),
    ("Lachman", "Eliaszowicz", "", "Kraśnik", "Żyd uzyskujący kontumację przeciw Maciejowi Mrożewskiemu (1719)", [
        w(15, 1719, "Niewierny Lachman Eliaszowicz", "Powód", "Kontumacja z 17 III 1719")
    ]),
    ("Maciej", "Mrożewski", "", "Kraśnik", "Skazany zaocznie z instancji Żyda Lachmana Eliaszowicza (1719)", [
        w(15, 1719, "Maciej Mrożewski", "Skazany zaocznie", "Kontumacja z 17 III 1719")
    ]),
    ("Józef", "Szymek", "Szymczyk?", "Kraśnik", "Pozwany przez wdowę Szymonową (1719)", [
        w(15, 1719, "Józef Szymek", "Pozwany", "Dylacja z 17 III 1719")
    ]),
    ("Michał", "Żmijewski", "", "Kraśnik", "Ksiądz otrzymujący intromisję w długu (1719)", [
        w(15, 1719, "Ksiądz Michał Żmijewski", "Wierzyciel (intromisja)", "Intromisja z 17 III 1719")
    ]),
    ("Grzegorz", "Tomaszewski", "", "Kraśnik", "Urzędnik uczestniczący w intromisji ks. Żmijewskiego (1719)", [
        w(15, 1719, "Grzegorz Tomaszewski", "Urzędnik (intromisja)", "Intromisja z 17 III 1719")
    ]),
    ("Kasper", "Stankiewicz", "", "Kraśnik", "Pisarz miejski kraśnicki (1719)", [
        w(15, 1719, "Kasper Stankiewicz pisarz", "Pisarz miejski", "Intromisja ks. Żmijewskiego"),
        w(20, 1719, "Kasper Stankiewicz pisarz", "Pisarz miejski", "Intromisja na Górach"),
    ]),
    ("Szymon", "Tarnowski", "", "Kraśnik", "Wójt kraśnicki (1719)", [
        w(15, 1719, "Szymon Tarnowski wójt", "Wójt", "Intromisja ks. Żmijewskiego")
    ]),
    ("Łukasz", "Biegaj", "", "Kraśnik", "Uczestnik intromisji ks. Michała Żmijewskiego (1719)", [
        w(15, 1719, "Łukasz Biegaj", "Asystent intromisji", "Intromisja z 17 III 1719")
    ]),
    ("Katarzyna", "Gołąbkowa", "", "Kraśnik", "Wdowa po Janie Gołąbku w sporze spadkowym z Józefem Gołąbkiem (1719)", [
        w(16, 1719, "Katarzyna Gołąbkowa", "Powódka", "Dylacja z 20 III 1719")
    ]),
    ("Józef", "Gołąbek", "", "Kraśnik", "Pozwany przez Katarzynę Gołąbkową o sukcesję (1719)", [
        w(16, 1719, "Józef Gołąbek", "Pozwany", "Dylacja z 20 III 1719")
    ]),
    ("Jan", "Gołąbek", "", "Kraśnik", "Zmarły mąż Katarzyny Gołąbkowej (zm. przed 1719)", [
        w(16, 1719, "olim Jan Gołąbek", "Zmarły", "Sprawa spadkowa")
    ]),
    ("Tomasz", "Lach", "", "Kraśnik", "Powód przeciw Mateuszowi Zielonkowi (1719)", [
        w(16, 1719, "Tomasz Lach", "Powód", "Wyrok z 20 III 1719")
    ]),
    ("Mateusz", "Zielonek", "", "Kraśnik", "Pozwany przez Tomasza Lacha o 1 zł 10 gr (1719)", [
        w(16, 1719, "Mateusz Zielonek", "Pozwany", "Wyrok z 20 III 1719")
    ]),
    ("Szymon", "Witek", "", "Kraśnik", "Poszkodowany przez kradzież zboża Stanisława Bębika (1719)", [
        w(16, 1719, "Szymon Witek", "Powód", "Wyrok z 20 III 1719")
    ]),
    ("Józef", "Rymarczyk", "", "Kraśnik", "Poszkodowany przez kradzież Stanisława Bębika (1719)", [
        w(16, 1719, "Józef Rymarczyk", "Powód", "Wyrok z 20 III 1719")
    ]),
    ("Jakub", "Szczęch", "", "Kraśnik", "Poszkodowany przez kradzież tatarki (1719)", [
        w(16, 1719, "Jakub Szczęch", "Powód", "Wyrok z 20 III 1719")
    ]),
    ("Jan", "Witek", "", "Kraśnik", "Poszkodowany przez kradzież jęczmienia (1719)", [
        w(16, 1719, "Jan Witek", "Powód", "Wyrok z 20 III 1719")
    ]),
    ("Icek", "Jarosławski", "", "Kraśnik", "Kupiec żydowski dochodzący skradzionych pasamanów wartości 142 zł (1719)", [
        w(17, 1719, "Niewierny Icek Jarosławski", "Powód", "Spis skradzionych pasamanów"),
        w(18, 1719, "Icek Jarosławski", "Pozwany / Powód", "Mandat ordynata i proces z Biegajem"),
        w(19, 1719, "Icek Jarosławski", "Powód (apelujący)", "Wyrok i apelacja z 28 IV 1719"),
    ]),
    ("Jakub", "Łazkiewicz", "Łaszewski?", "Kraśnik", "Świadek zeznający o wykupieniu pasamanów od Stanisława Biegaja (1719)", [
        w(17, 1719, "Niewierny Jakub Łazkiewicz [Łaszewski?]", "Świadek", "Zeznanie z 24 III 1719")
    ]),
    ("Adam", "Zalewski", "", "Kraśnik", "Zmarły kupiec, po którym sprzedano część ogrodu za 12 zł (zm. przed 1719)", [
        w(17, 1719, "olim Adam Zalewski", "Zmarły", "Sprzedaż ogrodu sierot")
    ]),
    ("Zofia", "Zalewska", "Zalewski", "Kraśnik", "Zmarła żona Adama Zalewskiego (zm. przed 1719)", [
        w(17, 1719, "olim Zofia Zalewska", "Zmarła", "Sprzedaż ogrodu sierot")
    ]),
    ("Moszko", "(Żyd)", "", "Kraśnik", "Nabywca części ogrodu po Zalewskich za 12 zł (1719)", [
        w(17, 1719, "Niewierny Moszko", "Nabywca", "Kupno ogrodu za 12 zł")
    ]),
    ("Łazar", "(Żyd)", "Lajzer", "Kraśnik", "Współnabywca części ogrodu po Zalewskich za 12 zł (1719)", [
        w(17, 1719, "Niewierny Łazar [Lajzer]", "Współnabywca", "Kupno ogrodu za 12 zł")
    ]),
    ("Marcin", "Mrożek", "", "Kraśnik", "Oświadczający się przeciw Józefowi Gozińskiemu i Szymonowi Wiatrowi (1719)", [
        w(17, 1719, "Marcin Mrożek", "Oświadczający się", "Wpis z 24 III 1719")
    ]),
    ("Józef", "Goziński", "", "Kraśnik", "Pozwany przez Marcina Mrożka (1719)", [
        w(17, 1719, "Józef Goziński", "Pozwany", "Wpis z 24 III 1719")
    ]),
    ("Szymon", "Wiatr", "", "Kraśnik", "Pozwany przez Marcina Mrożka (1719)", [
        w(17, 1719, "Szymon Wiatr", "Pozwany", "Wpis z 24 III 1719")
    ]),
    ("Tomasz Józef", "Zamoyski", "", "Zamość / Kraśnik", "Ordynat zamoyski, dziedzic kraśnicki wystawiający mandat sądowy (1719)", [
        w(18, 1719, "Tomasz Józef na Zamościu Zamoyski Ordynat", "Ordynat (wystawca mandatu)", "Mandat z 24 III 1719")
    ]),
    ("Wojciech", "Wąsowik", "", "Kraśnik", "Powód przeciw Adamowi Głowackiemu o 50 zł oraz sukcesję po szwagrze Wawrzyńcu Wiatrze (1719)", [
        w(18, 1719, "Wojciech Wąsowik", "Powód", "Sprawa o 50 zł z 28 IV 1719"),
        w(25, 1719, "Wojciech Wąsowik", "Powód / Pozwany", "Wyrok o suknię i protestacja"),
    ]),
    ("Szymon", "Baroń", "", "Kraśnik", "Odbiorca spłaty 50 zł z podziału spadkowego (1719)", [
        w(18, 1719, "Szymon Baroń", "Osoba wzmiankowana (50 zł)", "Sprawa Wąsowika z Głowackim")
    ]),
    ("Katarzyna", "Lisowa", "Lis", "Kraśnik (Góry)", "Wdowa po Jakubie Lisie sprzedająca z synem pół roli pustej na Górach za 100 zł (1719)", [
        w(19, 1719, "Katarzyna Lisowa", "Sprzedająca", "Sprzedaż roli za 100 zł"),
        w(20, 1719, "Katarzyna Lisowa", "Sprzedająca", "Intromisja na Górach"),
    ]),
    ("Jakub", "Lis", "", "Kraśnik (Góry)", "Zmarły mieszczanin, mąż Katarzyny Lisowej (zm. przed 1719)", [
        w(19, 1719, "olim Jakub Lis", "Zmarły mąż", "Sprzedaż roli na Górach")
    ]),
    ("Jakub", "Lis (syn)", "Lis", "Kraśnik (Góry)", "Syn Katarzyny i śp. Jakuba Lisów współsprzedający rolę na Górach (1719)", [
        w(19, 1719, "Jakub Lis syn", "Współsprzedający", "Sprzedaż roli za 100 zł")
    ]),
    ("Zofia", "Lisówna", "Lis", "Kraśnik (Góry)", "Córka Lisów obecna przy sprzedaży roli na Górach (1719)", [
        w(19, 1719, "Zofia Lisówna", "Współuczestniczka", "Sprzedaż roli na Górach")
    ]),
    ("Rozalia", "(nabywczyni)", "Walentyna?", "Kraśnik (Góry)", "Nabywczyni pół roli pustej na Przedmieściu Góry za 100 zł (1719)", [
        w(19, 1719, "Uczciwa Rozalia [Walentyna?]", "Nabywczyni", "Kupno roli za 100 zł"),
        w(20, 1719, "Rozalia", "Nabywczyni", "Intromisja na Górach"),
    ]),
    ("Mateusz", "Zagórski", "", "Kraśnik", "Ławnik kraśnicki dokonujący intromisji na Górach (1719)", [
        w(20, 1719, "Mateusz Zagórski ławnik", "Ławnik (intromisja)", "Intromisja z 25 IV 1719")
    ]),
    ("Szymon", "Frankiewicz", "", "Kraśnik", "Uczestnik intromisji roli na Przedmieściu Góry (1719)", [
        w(20, 1719, "Szymon Frankiewicz", "Asystent intromisji", "Intromisja z 25 IV 1719")
    ]),
    ("Szymon", "Mrożewski", "", "Kraśnik", "Świadek intromisji na Przedmieściu Góry (1719)", [
        w(20, 1719, "Szymon Mrożewski", "Świadek", "Intromisja z 25 IV 1719")
    ]),
    ("Michał", "Kępa", "", "Kraśnik", "Powód przeciw braciom Sardzikom o zaoranie roli po panu Wiktorze i pobicie syna (1719)", [
        w(20, 1719, "H. Michael Kępa", "Powód", "Inkwizycja z 1719 r."),
        w(21, 1719, "Michał Kępa", "Powód / Protestujący", "Wyrok i protestacja o groźby"),
    ]),
    ("Jan", "Sardzik", "Sordzik?", "Kraśnik", "Skazany na grzywny i tydzień więzienia za pobicie chłopca Michała Kępy (1719)", [
        w(20, 1719, "H. Joannes Sardzik", "Pozwany", "Inkwizycja z 1719 r."),
        w(21, 1719, "Jan Sardzik", "Skazany", "Wyrok z 1719 r."),
    ]),
    ("Wojciech", "Sardzik", "Sordzik?", "Kraśnik", "Brat Jana Sardzika uwolniony w procesie z Michałem Kępą (1719)", [
        w(20, 1719, "Wojciech Sardzik", "Współpozwany", "Inkwizycja z 1719 r."),
        w(21, 1719, "Wojciech Sardzik", "Uwolniony", "Wyrok z 1719 r."),
    ]),
    ("Bartłomiej", "Rymarczyk", "", "Kraśnik", "Świadek pobicia chłopca Kępy oraz rękojemca Jana Sardzika (1719)", [
        w(20, 1719, "Bartłomiej Rymarczyk", "Świadek", "Inkwizycja Kępy"),
        w(21, 1719, "Bartłomiej Rymarczyk", "Rękojemca", "Rękojmia za Jana Sardzika"),
    ]),
    ("Stanisław", "Kielianek", "", "Kraśnik", "Rękojemca za Wojciecha Sardzika (1719)", [
        w(21, 1719, "Stanisław Kielianek", "Rękojemca", "Rękojmia przed radą")
    ]),
    ("Jakub", "Świętek", "", "Kraśnik", "Rękojemca za Wojciecha Sardzika (1719)", [
        w(21, 1719, "Jakub Świętek", "Rękojemca", "Rękojmia przed radą")
    ]),
    ("Gydo", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki składający obdukcję ran głowy, oka i boku (1719)", [
        w(21, 1719, "Infid. Gydo Moszkowicz", "Poszkodowany (obdukcja)", "Obdukcja z 3 V 1719")
    ]),
    ("Jakub", "Banach", "", "Kraśnik", "Pracowity gumienny ręczący za Wojciecha Goleckiego w sprawie pobicia Żyda (1719)", [
        w(22, 1719, "Pracowity Jakub Banach gumienny", "Rękojemca", "Poręka z 3–5 V 1719")
    ]),
    ("Wojciech", "Golecki", "Golkowski?", "Kraśnik", "Pozwany w sprawie pobicia Żyda, za którego ręczył Jakub Banach (1719)", [
        w(22, 1719, "Wojciech Golecki [Golkowski?]", "Pozwany", "Poręka Banacha")
    ]),
    ("Wawrzyniec", "Pastuszek", "", "Kraśnik", "Świadek zeznający w inkwizycji Adama Głowackiego o długach Wiatra (1719)", [
        w(22, 1719, "Pracowity Wawrzyniec Pastuszek", "Świadek", "Inkwizycja z 5 V 1719")
    ]),
    ("Wawrzyniec", "Wiatr", "", "Kraśnik", "Zmarły szwagier Wojciecha Wąsowika, dłużnik (zm. przed 1719)", [
        w(22, 1719, "olim Wawrzyniec Wiatr", "Zmarły dłużnik", "Zeznania o długach 10–14 zł"),
        w(25, 1719, "olim Wawrzyniec Wiatr", "Zmarły szwagier", "Sprawa o suknie i sukcesję"),
    ]),
    ("Szymon", "Bajon", "", "Kraśnik", "Świadek zeznający o pożyczeniu 12 zł Wawrzyńcowi Wiatrowi (1719)", [
        w(22, 1719, "Pracowity Szymon Bajon", "Świadek", "Inkwizycja z 5 V 1719")
    ]),
    ("Jan", "Jarosławski", "", "Kraśnik", "Pozwany w manifestacji Stanisława Biegaja o pobicie żony i syna (1719)", [
        w(22, 1719, "Jan Jarosławski", "Pozwany", "Manifestacja z 5 V 1719")
    ]),
    ("Eliasz", "Moszkowicz", "", "Kraśnik", "Żyd manifestujący się przeciw Ofsi Moszkowiczowi o kupno domu za 1700 zł (1719)", [
        w(23, 1719, "Infid. Eliasz Moszkowicz", "Manifestant", "Spór o dom 9–10 V 1719"),
        w(24, 1719, "Eliasz Moszkowicz", "Strona", "Dokończenie remanifestacji"),
    ]),
    ("Ofsia", "Moszkowicz", "", "Kraśnik", "Żyd składający remanifestację przeciw Eliaszowi Moszkowiczowi o dom za 1700 zł (1719)", [
        w(23, 1719, "Infid. Ofsia Moszkowicz", "Pozwany / Remanifestant", "Spór o dom 9–10 V 1719"),
        w(24, 1719, "Ofsia Moszkowicz", "Remanifestant", "Dokończenie remanifestacji"),
    ]),
    ("Jadwiga", "Bogutynia", "", "Kraśnik", "Powódka przeciw Jakubowi Kazance o sukcesję po Deraku (1719)", [
        w(23, 1719, "Jadwiga Bogutynia", "Powódka", "Dylacja z 10 V 1719"),
        w(24, 1719, "Jadwiga Bogutynia", "Powódka", "Dekret z 12 V 1719"),
    ]),
    ("Jakub", "Kazanka", "", "Kraśnik", "Pozwany w sprawach spadkowych przez Jadwigę Bogutynię i Jędrzeja Bogutę (1719)", [
        w(23, 1719, "Jakub Kazanka", "Pozwany", "Dylacja z 10 V 1719"),
        w(24, 1719, "Jakub Kazanka", "Pozwany", "Dekret z 12 V 1719"),
        w(25, 1719, "Jakub Kazanka", "Pozwany", "Sprawa Jędrzeja Boguty"),
    ]),
    ("Chaim", "Eliaszowicz", "", "Kraśnik", "Żyd wzmiankowany w sporze o dom za 1700 zł (1719)", [
        w(23, 1719, "Chaim Eliaszowicz", "Osoba wzmiankowana", "Remanifestacja z 10 V 1719")
    ]),
    ("Michał", "Żmigrodzki", "", "Kraśnik (okolice)", "Pan, na którego rezydencję uchwalono składkę miejską 300 zł (1719)", [
        w(24, 1719, "J.P. Michał Żmigrodzki", "Beneficjent składki", "Składka 300 zł z 12 V 1719")
    ]),
    ("Katarzyna", "Olejowa", "Olesiowa?", "Kraśnik", "Świadek zeznająca w sprawie Bogutyni z Kazanką o gruncie Deraka (1719)", [
        w(24, 1719, "Katarzyna Olejowa [Olesiowa?]", "Świadek", "Zeznanie z 12 V 1719")
    ]),
    ("Stanisław", "Derak", "", "Kraśnik", "Wzmiankowany jako sprzedawca gruntu na przedmieściu (1719)", [
        w(24, 1719, "Stanisław Derak", "Dawny właściciel", "Zeznanie Katarzyny Olejowej")
    ]),
    ("Marjanna", "Drożdżowa", "Brodzińska?", "Kraśnik", "Świadek zeznająca o testamencie Derakowej i Stefanie Traskowskim (1719)", [
        w(24, 1719, "Marjanna Drożdżowa [Brodzińska?]", "Świadek", "Zeznanie z 12 V 1719")
    ]),
    ("Stefan", "Traskowski", "", "Kraśnik", "Zmarły mieszczanin wzmiankowany w zeznaniu Marjanny Drożdżowej (zm. przed 1719)", [
        w(24, 1719, "olim Stefan Traskowski", "Zmarły", "Zeznanie z 12 V 1719")
    ]),
    ("Zofia", "Szymanczykowa", "", "Kraśnik", "Świadek zeznająca o dawnej umowie z Jakubem Kazanką (1719)", [
        w(24, 1719, "Zofia Szymanczykowa", "Świadek", "Zeznanie z 12 V 1719")
    ]),
    ("Jędrzej", "Boguta", "", "Kraśnik", "Powód z żoną przeciw Jakubowi Kazance o ogród po śp. Piotrowej (1719)", [
        w(25, 1719, "Jędrzej Boguta", "Powód", "Wyrok z 16 V 1719")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j26_part1.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Imię", "Wariant nazwiska", "Miejsce zamieszkania",
        "Funkcja / Rola / Kontekst", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p.get("wariant_nazwiska", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", 0),
        ])

print(f"Zapisano gen_data_j26_part1.json ({len(gen_data)} profili) oraz krasnik_j26_slownik_genealogiczny.csv.")
