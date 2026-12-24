import csv
import json

with open("gen_data_j26_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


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
        min_rok = years[0] if years else 1722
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


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# Skan 126–130
merge_or_add("Łukasz", "Wójcik", "", "Kraśnik", "Arbiter w komplanacji Zielonka z Zardzikiem oraz świadek (1722–1723)", [
    w(126, 1722, "Łukasz Wójcik", "Arbiter", "Komplanacja Zielonka z Zardzikiem"),
    w(131, 1722, "Łukasz Wójcik", "Świadek", "Inkwizycja Biegaja"),
    w(140, 1723, "Łukasz Wójcik", "Arbiter", "Komplanacja Pucka z Kawką"),
    w(150, 1723, "Łukasz Wójcik", "Świadek", "Protestacja Doraczyńskiego"),
])
merge_or_add("Jan", "Ćwiek", "", "Kraśnik", "Arbiter w komplanacji Zielonka z Zardzikiem (1722)", [w(126, 1722, "Jan Ćwiek", "Arbiter", "Komplanacja z 4 XII 1722")])
merge_or_add("Andrzej", "Śmigura", "", "Kraśnik", "Pozwany o dług 65 zł przez Lachmana Słomowicza oraz pobity przez Soleckiego (1722–1723)", [
    w(126, 1722, "Andrzej Śmigura", "Pozwany", "Spór o dług 65 zł"),
    w(127, 1722, "Andrzej Śmigura", "Skazany", "Wyrok o spłatę 34 zł w 3 ratach"),
    w(137, 1723, "Andrzej Śmigura", "Protestujący", "Protestacja o pobicie"),
    w(138, 1723, "Andrzej Śmigura", "Protestujący", "Dokończenie protestacji"),
])
merge_or_add("Anna", "Śmigurowa", "", "Kraśnik", "Żona Andrzeja Śmigury pozwana przez Lachmana Słomowicza (1722)", [w(126, 1722, "Anna Śmigurowa", "Pozwana", "Spór o dług 65 zł")])
merge_or_add("Marcin", "Kempa", "", "Zarzecze (Kraśnik)", "Wójt na Zarzeczu w głośnych sporach z Biegajem, Zardzikiem i Doraczyńskim (1722–1723)", [
    w(127, 1722, "Marcin Kempa", "Protestujący", "Protestacja przeciw Biegajowi"),
    w(128, 1722, "Marcin Kempa", "Strona", "Dylacja z Biegajem"),
    w(131, 1722, "Marcin Kempa", "Powód", "Inkwizycja w sprawie bójki"),
    w(132, 1722, "Marcin Kempa wójt na Zarzeczu", "Ukarany", "Wyrok 5 grzywien i 2 dni więzienia"),
    w(138, 1723, "Marcin Kempa", "Pozwany", "Protestacja Zardzika o kradzież kół"),
    w(139, 1723, "Marcin Kempa", "Protestujący", "Protestacja przeciw Zardzykowi"),
    w(140, 1723, "Marcin Kempa", "Protestujący", "Dokończenie protestacji"),
    w(143, 1723, "Marcin Kempa", "Arbiter / Powód", "Komplanacja i inkwizycja przeciw Zardzykowi"),
    w(144, 1723, "Marcin Kempa", "Aktor", "Wyrok przeciw Zardzykowi"),
    w(149, 1723, "Marcin Kempa", "Strona", "Zeznanie Szymona Salamona"),
])
merge_or_add("Rejza", "Słomowiczowa", "", "Kraśnik", "Żona Żyda Lachmana Słomowicza dochodząca długów przed sądem (1722–1723)", [
    w(128, 1722, "Rejza małżonka Lachmana Słomowicza", "Manifestująca", "Manifestacja przeciw Zyskowi"),
    w(141, 1723, "Rezia Lachmanowa Słomowiczowa", "Aktorka", "Spory z Zardzikiem i Wolakiem"),
    w(142, 1723, "Rejza Słomowiczowa", "Aktorka", "Wyrok przeciw Wolakom"),
])
merge_or_add("Moszkowa", "Rubinkowa", "", "Kraśnik", "Żydówka wygrywająca sprawę o awanturę w łaźni żydowskiej przeciw Dorocie Groszkowej (1722)", [w(128, 1722, "Moszkowa Rubinkowa", "Aktorka", "Sprawa o poswarek w łaźni")])
merge_or_add("Dorota", "Groszkowa", "", "Kraśnik", "Skazana na 3 dni więzienia i 2 grzywny za poswarek w łaźni żydowskiej (1722)", [w(128, 1722, "Dorota Groszkowa", "Skazana", "Wyrok z 9 XII 1722")])
merge_or_add("Moszko", "Moszkowicz", "", "Kraśnik", "Żyd wygrywający sprawę o zaginiony funt goździków za 15 zł 15 gr (1722)", [w(130, 1722, "Moszko Moszkowicz", "Aktor", "Sprawa o funt goździków")])
merge_or_add("Janowa", "Zardzykowa", "", "Kraśnik", "Pozwana przez Moszka Moszkowicza o funt goździków (1722)", [w(130, 1722, "Janowa Zardzykowa", "Pozwana", "Sprawa o goździki")])
merge_or_add("Jan", "Gąsiorek", "", "Kraśnik", "Ukarany 2 grzywnami za nieposłuszeństwo na instancję Marianki Moszkowiczowej (1722)", [w(130, 1722, "Jan Gąsiorek", "Ukarany", "Kara 2 grzywien")])

# Skan 131–135
merge_or_add("Paweł", "Rymarczyk", "", "Kraśnik", "Pierwszy świadek ze strony Marcina Kempy (1722)", [w(131, 1722, "Paweł Rymarczyk", "Świadek", "Inkwizycja Kempy")])
merge_or_add("Sobestyjan", "Madejczyk", "", "Kraśnik", "Drugi świadek ze strony Marcina Kempy (1722)", [w(131, 1722, "Sobestyjan Madejczyk", "Świadek", "Inkwizycja Kempy")])
merge_or_add("Wojciech", "Piotrowczyk", "", "Kraśnik", "Trzeci świadek ze strony Stanisława Biegaja (1722)", [
    w(131, 1722, "Wojciech Piotrowczyk", "Świadek", "Inkwizycja Biegaja"),
    w(132, 1722, "Wojciech Piotrowczyk", "Świadek", "Dokończenie zeznań"),
])
merge_or_add("Andrzej", "Pełka", "", "Kraśnik", "Mieszczanin poszkodowany ugryzieniem palca przez Sobestyjana Łatę (1722)", [w(133, 1722, "Andreas Pełka", "Powód", "Inkwizycja z 12 XII 1722")])
merge_or_add("Sobestyjan", "Łata", "", "Kraśnik", "Pozwany o zniewagę i ugryzienie palca Andrzeja Pełki (1722)", [w(133, 1722, "Sobestyjan Łata", "Pozwany", "Inkwizycja Pełki")])
merge_or_add("Jan", "Puzon", "", "Suchynia", "Mieszkaniec Suchyni, pierwszy świadek w sprawie Andrzeja Pełki (1722)", [w(133, 1722, "Jan Puzon z Suchyni", "Świadek", "Inkwizycja Pełki")])
merge_or_add("Walenty", "Pełka", "", "Kraśnik", "Drugi świadek w sprawie Andrzeja Pełki (1722)", [w(133, 1722, "Walenty Pełka", "Świadek", "Inkwizycja Pełki")])
merge_or_add("Łukasz", "Pełka", "", "Kraśnik", "Trzeci świadek przysięgający na krucyfiks w sprawie Andrzeja Pełki (1722)", [w(133, 1722, "Łukasz Pełka", "Świadek", "Inkwizycja Pełki")])
merge_or_add("Jan", "Dymicki", "", "Kraśnik", "Sławetny protestujący przeciw Kazimierzowi Cieśli o pobicie (1722)", [w(133, 1722, "Sławetny Jan Dymicki", "Protestujący", "Protestacja o pobicie")])
merge_or_add("Kazimierz", "Cieśla", "", "Kraśnik", "Pozwany przez Jana Dymickiego o pobicie (1722)", [w(133, 1722, "Kazimierz Cieśla", "Pozwany", "Protestacja Dymickiego")])
merge_or_add("Wulf", "Mendlowicz", "", "Kraśnik", "Żyd kraśnicki protestujący przeciw szwagrowi o kradzież 500 zł z komory (1722)", [
    w(134, 1722, "Wulf Mendlowicz", "Protestujący", "Kradzież 500 zł"),
    w(135, 1722, "Wulf Mendlowicz", "Protestujący", "Zeznania świadków"),
])
merge_or_add("Moszko", "Szymonowicz", "", "Kraśnik", "Szwagier Wulfa Mendlowicza oskarżony o kradzież 500 zł z komory (1722)", [
    w(134, 1722, "Moszko Szymonowicz", "Pozwany", "Kradzież 500 zł"),
    w(135, 1722, "Moszko Szymonowicz", "Pozwany", "Zeznanie Walentego Bielaka"),
])
merge_or_add("Maryanna", "Antoniówna", "", "Kraśnik", "Pierwszy świadek w sprawie kradzieży 500 zł u Wulfa Mendlowicza (1722)", [w(134, 1722, "Maryanna Antoniówna", "Świadek", "Zeznanie z 23 XII 1722")])
merge_or_add("Walenty", "Bielak", "", "Kraśnik", "Drugi świadek w sprawie kradzieży 500 zł u Wulfa Mendlowicza (1722)", [w(135, 1722, "Walenty Bielak", "Świadek", "Zeznanie z 23 XII 1722")])
merge_or_add("Jakub", "Erzkowicz", "", "Kraśnik", "Żyd zawierający komplanację o dług 30 zł za żyto z Wawrzyńcem Bańką (1722)", [w(135, 1722, "Jakub Erzkowicz", "Strona ugody", "Komplanacja z 30 XII 1722")])
merge_or_add("Wawrzyniec", "Bańka", "", "Kraśnik", "Pracowity spłacający dług 14 zł w 4 ratach Jakubowi Erzkowiczowi (1722)", [w(135, 1722, "Wawrzyniec Bańka", "Strona ugody", "Komplanacja z 30 XII 1722")])

# Skan 136–140
merge_or_add("Tomasz", "Krzyżak", "", "Stróża", "Poddany ze wsi Stróży pobity w bójce u Boruchowej i pod św. Duchem (1722–1723)", [
    w(136, 1723, "Tomasz Krzyżak ze wsi Stróży", "Poszkodowany", "Inkwizycja z 8 I 1723"),
    w(138, 1723, "Tomasz Krzyżak", "Poszkodowany", "Wyrok odszkodowawczy"),
    w(147, 1722, "Tomasz Krzyżak ze Stróży", "Poszkodowany", "Obdukcja ran"),
])
merge_or_add("Stanisław", "Mendalka", "", "Kraśnik", "Młodzieniec skazany na 16 zł nawiązki za pobicie Tomasza Krzyżaka (1722–1723)", [
    w(136, 1723, "Stanisław Mendalka", "Pozwany", "Inkwizycja z 8 I 1723"),
    w(138, 1723, "Stanisław Mendalka", "Skazany", "Wyrok o zł 16"),
    w(147, 1722, "Stanisław Mendalka", "Poszkodowany", "Obdukcja ran"),
])
merge_or_add("Janowa", "Chudzikowa", "", "Kraśnik", "Pierwszy świadek ze strony Stanisława Mendalki (1723)", [w(136, 1723, "Janowa Chudzikowa", "Świadek", "Inkwizycja Mendalki")])
merge_or_add("(nieznana z imienia)", "Boruchowa", "Zaśkowska", "Kraśnik", "Żydówka, w której gospodzie doszło do bójki oraz kradzieży kół i wozu (1723)", [
    w(136, 1723, "Boruchowa żydówka", "Gospodyni", "Miejsce bójki"),
    w(138, 1723, "Boruchowa żydówka", "Gospodyni", "Wzmianka przy Zardzyku"),
    w(145, 1723, "Boruchowa Zaśkowska", "Aktorka", "Wyrok o skradziony sprzęt"),
    w(148, 1723, "Boruchowa Zaśkowska", "Zeznająca", "Sprawa wozu i Zardzyka"),
])
merge_or_add("Krzysztof", "Nowaczek", "", "Kraśnik", "Skazany na 12 zł za pobicie Tomasza Krzyżaka (1723)", [
    w(136, 1723, "Nowaczek", "Uczestnik", "Inkwizycja z 8 I 1723"),
    w(138, 1723, "Krzysztof Nowaczek", "Skazany", "Wyrok o zł 12"),
])
merge_or_add("Wojciech", "Czelajczyk", "", "Kraśnik", "Skazany na 36 zł i 8 zł za pobicie Tomasza Krzyżaka (1723)", [
    w(136, 1723, "Wojciech Czelajczyk", "Uczestnik", "Inkwizycja z 8 I 1723"),
    w(138, 1723, "Wojciech Czelajczyk", "Skazany", "Wyrok o zł 36 i zł 8"),
])
merge_or_add("Szymon", "Salamon", "", "Kraśnik", "Świadek w procesach Kempy, Biegaja, Krzyżaka i Zardzyka (1723)", [
    w(136, 1723, "Szymon Salamon", "Świadek", "Inkwizycja Mendalki"),
    w(139, 1723, "Szymon Salamon", "Świadek", "Protestacja Kempy"),
    w(148, 1723, "Szymon Salamon", "Świadek", "Zeznanie Bartoszka"),
    w(149, 1723, "Szymon Salamon", "Świadek", "Zeznanie z 8 III 1723"),
])
merge_or_add("Paweł", "Surowiak", "", "Kraśnik", "Świadek ze strony Tomasza Krzyżaka (1723)", [
    w(136, 1723, "Paweł Surowiak", "Świadek", "Inkwizycja Krzyżaka"),
    w(137, 1723, "Paweł Surowiak", "Świadek", "Dokończenie zeznań"),
])
merge_or_add("Anna", "Rosoczyna", "", "Kraśnik", "Wdowa, drugi świadek ze strony Tomasza Krzyżaka (1723)", [w(137, 1723, "Anna Rosoczyna wdowa", "Świadek", "Inkwizycja z 8 I 1723")])
merge_or_add("(nieznany z imienia)", "Drozdek", "", "Kraśnik", "Uczestnik zajścia pod kościołem św. Ducha (1723)", [w(137, 1723, "Drozdek", "Wzmiankowany", "Zeznanie Anny Rosoczyny")])
merge_or_add("Paweł", "Chruścielik", "", "Kraśnik", "Wzmiankowany w bójce przy Boruchowej (1723)", [w(137, 1723, "Paweł Chruścielik", "Wzmiankowany", "Zeznanie Anny Rosoczyny")])
merge_or_add("Bartoszowa", "Mendalina", "", "Kraśnik", "Matka / opiekunka w procesie o pobicie Tomasza Krzyżaka (1722–1723)", [
    w(138, 1723, "Bartoszowa Mendalina", "Aktorka", "Wyrok z 15 I 1723"),
    w(147, 1722, "Bartłomiejowa Mendalina", "Wnioskodawczyni", "Obdukcja Tomasza Krzyżaka"),
])
merge_or_add("Adam", "Tokarczyk", "", "Kraśnik", "Młodszy skazany za cudzołóstwo na kary kościelne, sądowe i więzienie (1723)", [w(139, 1723, "Adam Tokarczyk młodszy", "Skazany", "Wyrok z 22 I 1723")])
merge_or_add("Ewa", "Woźniakówna", "", "Kraśnik", "Skazana za recydywę cudzołóstwa na 50 plag na 4 rogach miasta i wyświecenie (1723)", [w(139, 1723, "Ewa Woźniakówna", "Skazana", "Wyrok wyświecenia z 22 I 1723")])
merge_or_add("Sobestyjan", "Kotlarz", "", "Kraśnik", "Pozwany o zniewagę burmistrza Szymona Frankiewicza i pobicie Adama Pławnika (1722–1723)", [
    w(140, 1723, "Sobestyjan Kotlarz", "Pozwany", "Protestacja z 5 II 1723"),
    w(147, 1722, "Sobestyjan Kotlarz", "Pozwany", "Protestacja Adama Pławnika"),
])
merge_or_add("Matyjasz", "Pucek", "", "Kraśnik", "Pracowity zawierający komplanację z Wojciechem Kawką o żupan (1723)", [
    w(140, 1723, "Matyjasz Pucek", "Strona ugody", "Komplanacja z 12 II 1723"),
    w(141, 1723, "Matyjasz Pucek X", "Strona ugody", "Znak krzyża na ugodzie"),
])
merge_or_add("Wojciech", "Kawka", "", "Kraśnik", "Zobowiązany do zwrotu żupana i krajki Matyjaszowi Puckowi (1723)", [
    w(140, 1723, "Wojciech Kawka", "Strona ugody", "Komplanacja z 12 II 1723"),
    w(141, 1723, "Wojciech Kawka", "Ukarany", "Kary i tydzień więzienia"),
])
merge_or_add("Szymon", "Wiatrak", "", "Kraśnik", "Arbiter w komplanacji Matyjasza Pucka z Wojciechem Kawką (1723)", [w(140, 1723, "Szymon Wiatrak", "Arbiter", "Komplanacja z 12 II 1723")])
merge_or_add("Tomasz", "Czelajczyk", "", "Kraśnik", "Arbiter w ugodach miejskich Pucka i Doraczyńskiego (1723)", [
    w(140, 1723, "Tomasz Czelajczyk", "Arbiter", "Komplanacja Pucka z Kawką"),
    w(143, 1723, "Tomasz Czelajczyk", "Arbiter", "Komplanacja Doraczyńskiego z Pławnikiem"),
])

# Skan 141–145
merge_or_add("Józef", "Ząbek", "", "Godów", "Świadek zeznający w sprawie 4 korcy żyta Franciszka Zardzika (1723)", [w(141, 1723, "Józef Ząbek", "Świadek", "Zeznanie z 14 II 1723")])
merge_or_add("Franciszek", "Zardzik", "", "Kraśnik", "Skazany na zapłatę 12 zł i 2 zł Rejzie Słomowiczowej (1723)", [w(141, 1723, "Franciszek Zardzik", "Pozwany", "Wyrok o dług")])
merge_or_add("Piotr", "Wolak", "", "Kraśnik", "Pozwany przez Rejzę Słomowiczową o dług zł 40 gr 9 (1723)", [w(141, 1723, "Piotr Wolak", "Pozwany", "Spór o zł 40 gr 9"), w(142, 1723, "Piotr Wolak", "Pozwany", "Dylacja")])
merge_or_add("Wojciech", "Kotlarz", "", "Kraśnik", "Protestujący przeciw Sobestyjanowi Doraczyńskiemu o pobicie na Rynku (1723)", [w(142, 1723, "Wojciech Kotlarz", "Protestujący", "Protestacja z 26 II 1723")])
merge_or_add("Sobestyjan", "Doraczyński", "", "Kraśnik", "Uczestnik ugody z Adamem Pławnikiem, sporu z Mrozowskim i nabywca ogródka Lubinkowskiego za 20 zł (1723)", [
    w(142, 1723, "Sobestyjan Doraczyński", "Pozwany / Strona ugody", "Protestacja Kotlarza i komplanacja"),
    w(143, 1723, "Sobek Doraczyński", "Strona ugody", "Komplanacja z Pławnikiem"),
    w(148, 1723, "Sobestyjan Doraczyński", "Protestujący", "Protestacja przeciw Mrozowskiemu"),
    w(150, 1723, "Sobestyjan Doraczyński", "Protestujący / Nabywca", "Kupno ogródka za 20 zł"),
])
merge_or_add("Adam", "Pławnik", "", "Kraśnik", "Strona komplanacji z Doraczyńskim i protestant przeciw Kotlarzowi (1722–1723)", [
    w(142, 1723, "Adam Pławnik", "Strona ugody", "Komplanacja z 26 II 1723"),
    w(143, 1723, "Adam Pławnik", "Strona ugody", "Zakończenie komplanacji"),
    w(147, 1722, "Adam Pławnik", "Protestujący", "Protestacja przeciw Kotlarzowi"),
])
merge_or_add("Adam", "Słowik", "", "Kraśnik", "Arbiter w komplanacji Doraczyńskiego z Pławnikiem (1723)", [w(143, 1723, "Adam Słowik", "Arbiter", "Komplanacja z 26 II 1723")])
merge_or_add("Stanisław", "Łuczek", "Łyczek", "Kraśnik", "Parobek Wojciecha Zardzika zeznający o kradzieży koła ze stajni (1723)", [w(143, 1723, "Stanisław Łuczek parobek", "Świadek", "Inkwizycja z 3 III 1723")])
merge_or_add("Jan", "Zardzik", "", "Kraśnik", "Strażnik wzmiankowany w sprawie kradzieży koła i wozu u Boruchowej (1723)", [
    w(143, 1723, "Jan Zardzik", "Wzmiankowany", "Zeznanie Łuczka"),
    w(148, 1723, "Jan Zardzik strażnik", "Wzmiankowany", "Zeznanie Boruchowej"),
])
merge_or_add("Jakub", "Swiętek", "", "Kraśnik", "Drugi świadek w inkwizycji przeciw Wojciechowi Zardzikowi (1723)", [w(143, 1723, "Jakub Swiętek", "Świadek", "Inkwizycja z 3 III 1723")])
merge_or_add("Stanisławowa", "Kolińska", "", "Kraśnik", "Poszkodowana kradzieżą przędziwa (1723)", [w(143, 1723, "Stanisławowa Kolińska", "Poszkodowana", "Zeznanie Swiętka")])
merge_or_add("Paweł", "Wójt", "", "Kraśnik", "Aktor wygrywający proces z Wojciechem Zardzikiem o skradzione koło od wozu (1723)", [w(144, 1723, "Pan Paweł Wójt", "Aktor", "Wyrok z 3 III 1723")])
merge_or_add("Marcinowa", "Kępina", "", "Zarzecze (Kraśnik)", "Żona Marcina Kempy, w której domu miał przepraszać Wojciech Zardzik (1723)", [w(144, 1723, "Marcinowa Kępina", "Poszkodowana", "Wyrok z 3 III 1723")])
merge_or_add("Andrzej", "Jędrkowicz", "", "Kraśnik", "Nabywca ogródka Gołębiowskiego na Podwalu od Antoniego Mrozowskiego za 9 zł (1723)", [w(145, 1723, "Andrzej Jędrkowicz", "Nabywca", "Kupno ogródka za 9 zł")])

# Skan 146–150
merge_or_add("Jan", "Balasa", "", "Kraśnik", "Skazany na 6 grzywien i więzienie za okaleczenie chłopca młynarza Józefa Wilka (1722)", [
    w(146, 1722, "Jan Balasa", "Skazany", "Wyrok z 18 XII 1722"),
    w(147, 1722, "Jan Balasa", "Skazany", "Vadium 30 grzywien"),
])
merge_or_add("Stanisław", "Zysk", "", "Kraśnik", "Osoba wzmiankowana w zeznaniu Sobestyjana Bartoszka (1723)", [w(148, 1723, "Stanisław Zysk", "Wzmiankowany", "Zeznanie z 1723 r.")])
merge_or_add("Sobestyjan", "Bartoszek", "", "Kraśnik", "Świadek zeznający o kłótni Zardzika i Szymona Salamona (1723)", [w(148, 1723, "Sobestyjan Bartoszek", "Świadek", "Zeznanie z 1723 r.")])
merge_or_add("Józef", "Zardzik", "", "Kraśnik", "Zardzik Kowalski zeznający o kłótni u Boruchowej między Zielonkiem a Zardzikiem (1723)", [w(148, 1723, "Józef Zardzik Kowalski", "Świadek", "Zeznanie z 8 III 1723")])
merge_or_add("Kazimierz", "Gorczyczka", "", "Kraśnik", "Świadek zeznający o kradzieży owsa ze stajni przez Grzegorza Kempę (1723)", [w(149, 1723, "Kazimierz Gorczyczka", "Świadek", "Konfrontacja z 8 III 1723")])
merge_or_add("Grzegorz", "Kempa", "", "Kraśnik", "Obwiniony, który po konfrontacji przed sądem przyznał się do kradzieży ze stajni (1723)", [w(149, 1723, "Grzegorz Kempa", "Przyznający się do winy", "Przesłuchanie z 8 III 1723")])
merge_or_add("Stanisław", "Ślusarz", "", "Kraśnik", "Pozwany przez Sobestyjana Doraczyńskiego o najście gospody i pobicie (1723)", [w(150, 1723, "Stanisław Ślusarz", "Pozwany", "Protestacja z 8 III 1723")])
merge_or_add("Marcin", "Bednarz", "", "Kraśnik", "Świadek zajścia w gospodzie u Antoniego Mrozowskiego (1723)", [w(150, 1723, "Marcin bednarz", "Świadek", "Protestacja Doraczyńskiego")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

with open("gen_data_j26_part6.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

fieldnames = [
    "Lp",
    "Nazwisko",
    "Imię",
    "Miejsce",
    "Funkcja społeczna / zawód",
    "Skany źródłowe",
    "Zakres lat",
    "Liczba wzmianek",
    "Warianty nazwiska",
]
with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow(fieldnames)
    for p in gen_data:
        writer.writerow([
            p.get("lp", ""),
            p.get("nazwisko", ""),
            p.get("imie", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", ""),
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j26_part6.json ({len(gen_data)} profili) i krasnik_j26_slownik_genealogiczny.csv.")
