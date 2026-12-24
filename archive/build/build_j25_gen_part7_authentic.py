import csv
import json

with open("gen_data_j25_part6.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1690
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
    ("Wojciech", "Gnota", "Gnot", "Kraśnik", "Mieszczanin w sporze o szkodę w gruncie i wypasienie żyta (1690)", [
        w(151, 1690, "H. Albertus Gnota", "Strona", "Relacja Wawrzyńca Krzyżka"),
        w(156, 1690, "H. Albertus Gnota", "Powód", "Sprawa przeciw Łatce i Wolaczkowi"),
    ]),
    ("Wawrzyniec", "Krzyżek", "Grzybek?", "Kraśnik", "Składający relację o szkodzie na gruncie Wojciecha Gnoty (1690)", [
        w(151, 1690, "Wawrzyniec Krzyżek", "Składający relację", "Relacja z 29 V 1690")
    ]),
    ("Józef", "Małysz", "", "Kraśnik", "Pozwany o szkodę na gruncie Wojciecha Gnoty (1690)", [
        w(151, 1690, "Józef Małysz", "Pozwany", "Relacja Wawrzyńca Krzyżka")
    ]),
    ("Jan", "Klatka", "", "Kraśnik", "Pozwany o szkodę na gruncie Wojciecha Gnoty (1690)", [
        w(151, 1690, "Jan Klatka", "Pozwany", "Relacja Wawrzyńca Krzyżka")
    ]),
    ("Jan", "Wiśniowski", "", "Regiment dragonii (Kraśnik)", "Szlachetny żołnierz regimentu dragońskiego Andrzeja Potockiego pobity w gospodzie (1690)", [
        w(151, 1690, "Strenuus Joannes Wiśniowski Miles Regius", "Poszkodowany (żołnierz)", "Obdukcja ran z 29 V 1690"),
        w(153, 1690, "Jan Wiśniowski", "Poszkodowany", "Dokończenie manifestacji"),
    ]),
    ("Stanisław", "Dąbrowski", "", "Regiment dragonii (Kraśnik)", "Kapitan regimentu dragońskiego zgłaszający obdukcję żołnierza Jana Wiśniowskiego (1690)", [
        w(151, 1690, "Gen. Stanisław Dąbrowski kapitan", "Zgłaszający (kapitan)", "Obdukcja z 29 V 1690")
    ]),
    ("Andrzej", "Potocki", "", "Kraków / Kraśnik", "Kasztelan krakowski, szef regimentu dragońskiego (1690)", [
        w(151, 1690, "Illr. et Magn. Andreas Potocki Castellanus Cracoviensis", "Dowódca regimentu", "Obdukcja dragonii")
    ]),
    ("Stanisław", "Szyrkiewicz", "", "Kraśnik", "Ławnik przysięgły spisujący obdukcje (1690)", [
        w(151, 1690, "Stanisław Szyrkiewicz", "Ławnik (obdukcja)", "Obdukcja Jana Wiśniowskiego"),
        w(168, 1690, "Stanisław Szyrkiewicz", "Ławnik", "Ustąpienie roli Dubaja"),
        w(172, 1690, "Stanisław Szyrkiewicz", "Ławnik (obdukcja)", "Obdukcja Jakuba Maryniaka"),
        w(174, 1690, "Stanisław Szyrkiewicz", "Ławnik (obdukcja)", "Obdukcja Agnieszki Derakowej"),
    ]),
    ("Adam", "Potocki", "", "Kraśnik", "Ławnik przysięgły spisujący obdukcję Jana Wiśniowskiego (1690)", [
        w(151, 1690, "Adam Potocki", "Ławnik (obdukcja)", "Obdukcja Jana Wiśniowskiego")
    ]),
    ("Marcin", "Korzeniowski", "", "Chorągiew Sieniawskiego", "Towarzysz spod chorągwi pana Sieniawskiego oskarżony o pobicie dragona Wiśniowskiego (1690)", [
        w(151, 1690, "Marcin Korzeniowski", "Sprawca pobicia", "Obdukcja Jana Wiśniowskiego"),
        w(153, 1690, "Marcin Korzeniowski", "Sprawca pobicia", "Dokończenie manifestacji"),
    ]),
    ("Marcin", "Kosliński", "", "Chorągiew Sieniawskiego", "Towarzysz spod chorągwi pana Sieniawskiego oskarżony o pobicie dragona Wiśniowskiego (1690)", [
        w(151, 1690, "Marcin Kosliński", "Sprawca pobicia", "Obdukcja Jana Wiśniowskiego"),
        w(153, 1690, "Marcin Kosliński", "Sprawca pobicia", "Dokończenie manifestacji"),
    ]),
    ("Sieniawski", "(pan)", "", "Korona", "Dowódca chorągwi, której towarzysze pobili dragona Jana Wiśniowskiego (1690)", [
        w(151, 1690, "JMć Pan Sieniawski", "Dowódca chorągwi", "Obdukcja Jana Wiśniowskiego")
    ]),
    ("Tomasz", "Nowacki", "", "Kraśnik", "Protestujący przeciw Wojciechowi Kmiecikowi o wypasienie łąki (1690)", [
        w(153, 1690, "H. Thomas Nowacki", "Protestujący", "Protestacja z 29 V – 2 VI 1690")
    ]),
    ("Wojciech", "Kmiecik", "Kmieć?", "Kraśnik", "Pozwany przez Tomasza Nowackiego i Tomasza Nowaczka o wypasienie łąki (1690)", [
        w(153, 1690, "H. Albertus Kmiecik", "Pozwany", "Protestacja Nowackiego"),
        w(155, 1690, "H. Albertus Kmiecik", "Pozwany", "Wyrok z 7 VI 1690"),
    ]),
    ("Jan", "Smoszek", "Smorzek?", "Kraśnik", "Powód przeciw Biegajowi i Kudrelikowi oraz pozwany przez Pawła Słomkowskiego (1690)", [
        w(153, 1690, "H. Joannes Smoszek", "Powód", "Sprawa z 2 VI 1690"),
        w(169, 1690, "Joannes Smorzek", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690"),
    ]),
    ("Wojciech", "Biegaj", "", "Kraśnik", "Współpozwany przez Jana Smoszka o podział gruntu (1690)", [
        w(153, 1690, "Albertus Biegaj", "Pozwany", "Sprawa z 2 VI 1690")
    ]),
    ("Wojciech", "Kudrelik", "", "Kraśnik", "Współpozwany przez Jana Smoszka o podział gruntu (1690)", [
        w(153, 1690, "Albertus Kudrelik", "Pozwany", "Sprawa z 2 VI 1690")
    ]),
    ("Jakub", "Gmieła", "Chmiel?", "Kraśnik", "Delator oskarżający żonę Jadwigę i Krzysztofa Zarzyckiego o cudzołóstwo (1690)", [
        w(154, 1690, "H. Jacobus Gmieła", "Delator (mąż)", "Oskarżenie z 2 VI 1690"),
        w(159, 1690, "H. Jacobus Gmieła", "Delator (mąż)", "Wyrok z 13 VI 1690"),
    ]),
    ("Jadwiga", "Gmiełowa", "Gmieła, Chmiel?", "Kraśnik", "Żona Jakuba Gmieły skazana za cudzołóstwo na chłostę pod pręgierzem (1690)", [
        w(154, 1690, "Hedvigis Consors Gmieła", "Oskarżona", "Sprawa kryminalna z 2 VI 1690"),
        w(159, 1690, "Hedvigis Consors Gmieła", "Skazana", "Wyrok z 13 VI 1690"),
    ]),
    ("Krzysztof", "Zarzycki", "", "Kraśnik", "Skazany na chłostę i wygnanie z miasta za cudzołóstwo z Jadwigą Gmiełową (1690)", [
        w(154, 1690, "Christophorus Zarzycki", "Oskarżony", "Sprawa kryminalna z 2 VI 1690"),
        w(159, 1690, "Christophorus Zarzycki", "Skazany (banicja)", "Wyrok z 13 VI 1690"),
        w(161, 1690, "Christophorus Zarzycki", "Składający przysięgę banity", "Przysięga wygnanego 16 VI 1690"),
    ]),
    ("Tomasz", "Bębik", "", "Kraśnik", "Mieszczanin w procesach o rolę, od Konwentu Kraśnickiego i ze szkodą (1690)", [
        w(154, 1690, "H. Thomas Bębik", "Powód", "Sprawa z Andrzejem Dankiem o rolę Cendraka"),
        w(155, 1690, "H. Thomas Bębik", "Powód", "Dekret z 7 VI 1690"),
        w(165, 1690, "H. Thomas Bębik", "Nabywca roli", "Kupno roli Szpakówka od Konwentu za 20 zł"),
        w(166, 1690, "H. Thomas Bębik", "Nabywca (nagłówek)", "Niewypełniony nagłówek roli Lubuszowskiej"),
        w(169, 1690, "Thomas Bębik", "Pozwany", "Sprawa wdowy Krystyny"),
    ]),
    ("Andrzej", "Danek", "", "Kraśnik", "Mieszczanin w sporach z Tomaszem Bębikiem i Maciejem Wolaczkiem (1690)", [
        w(154, 1690, "Andreas Danek", "Pozwany", "Sprawa o rolę Cendraka"),
        w(155, 1690, "Andreas Danek", "Pozwany", "Dekret z 7 VI 1690"),
        w(156, 1690, "H. Andreas Danek", "Powód", "Kontumacja Macieja Wolaczka"),
    ]),
    ("Krzysztof", "Cendrak", "", "Kraśnik", "Zmarły posiadacz roli (zm. przed 1690)", [
        w(154, 1690, "olim Krzysztof Cendrak", "Zmarły posiadacz roli", "Sprawa Bębika z Dankiem")
    ]),
    ("Szymon", "Wójcik", "", "Kraśnik", "Posiadacz roli Cendraka przez 20 lat (1690)", [
        w(154, 1690, "Szymon Wójcik", "Dawny posiadacz roli", "Sprawa Bębika z Dankiem")
    ]),
    ("Dorota", "Wójcikowa", "Wójcik", "Kraśnik", "Żona Szymona Wójcika współposiadaczka roli Cendraka (1690)", [
        w(154, 1690, "Dorota Wójcikowa", "Współposiadaczka roli", "Sprawa Bębika z Dankiem")
    ]),
    ("Tomasz", "Nowaczek", "", "Kraśnik", "Powód przeciw Wojciechowi Kmiecikowi o wypasienie łąki (1690)", [
        w(155, 1690, "H. Thomas Nowaczek", "Powód", "Wyrok z 7 VI 1690")
    ]),
    ("Joachim", "(Żyd)", "Joachym", "Kraśnik", "Żyd kraśnicki w sporach o skórę i długi (1690)", [
        w(155, 1690, "Infid. Joachim Hebr.", "Powód", "Sprawa z Maciejem Siwcem"),
        w(157, 1690, "Infid. Joachim", "Powód", "Kontumacja Szymona Starobrata"),
    ]),
    ("Maciej", "Siwiec", "", "Kraśnik", "Pozwany przez Żyda Joachima o skórę i dług (1690)", [
        w(155, 1690, "Matthias Siwiec", "Pozwany", "Wyrok z 7 VI 1690")
    ]),
    ("Wojciech", "Łatka", "", "Kraśnik", "Pozwany przez Wojciecha Gnotę o wypasienie żyta (1690)", [
        w(156, 1690, "H. Albertus Łatka", "Pozwany", "Wyrok z 7 VI 1690")
    ]),
    ("Maciej", "Wolaczek", "", "Kraśnik", "Skazany zaocznie w sprawach Wojciecha Gnoty i Andrzeja Danka (1690)", [
        w(156, 1690, "H. Mathias Wolaczek", "Pozwany / Skazany zaocznie", "Wyrok i kontumacja z 7 VI 1690")
    ]),
    ("Maciej", "Szafranek", "Szafran", "Kraśnik", "Woźny i sługa miejski przysięgły składający relacje o pozwach (1690)", [
        w(156, 1690, "Maciej Szafranek sługa miejski", "Woźny miejski", "Relacja pozwu Wolaczka"),
        w(157, 1690, "Maciej Szafranek sługa miejski", "Woźny miejski", "Relacje pozwów Nawrockiego i Starobrata"),
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Rajca kraśnicki pozwany przez Zofię Maroszkową o 20 zł i uwolniony od przysięgi (1690)", [
        w(157, 1690, "Fam. Stanislaus Nawrocki", "Skazany zaocznie", "Kontumacja z 7 VI 1690"),
        w(158, 1690, "Fam. Stanislaus Nawrocki", "Pozwany (rajca)", "Sprawa o 20 zł z 9 VI 1690"),
        w(160, 1690, "Fam. Stanislaus Nawrocki", "Uwolniony od przysięgi", "Termin z 16 VI 1690"),
    ]),
    ("Zofia", "Maroszkowa", "Marczochowa?", "Kraśnik", "Uboga kobieta pozywająca rajcę Stanisława Nawrockiego o 20 zł (1690)", [
        w(157, 1690, "Paup. Sophia Maroszkowa", "Powódka", "Kontumacja Nawrockiego"),
        w(158, 1690, "H. Sophia Maroszkowa Actrix Pauper", "Powódka", "Sprawa z 9 VI 1690"),
    ]),
    ("Szymon", "Starobrat", "", "Kraśnik", "Skazany zaocznie z instancji Żyda Joachima (1690)", [
        w(157, 1690, "H. Simon Starobrat", "Skazany zaocznie", "Kontumacja z 7 VI 1690")
    ]),
    ("Stanisław", "Kafarski", "", "Kraśnik", "Protestujący przeciw Marcinowi Rymarczykowi o wypasienie łąki (1690)", [
        w(157, 1690, "H. Stanislaus Kafarski", "Protestujący / Powód", "Protestacja z 7 VI 1690"),
        w(158, 1690, "H. Stanislaus Kafarski", "Powód", "Dylacja z 9 VI 1690"),
    ]),
    ("Marcin", "Rymarczyk", "", "Kraśnik", "Pozwany przez Stanisława Kafarskiego i Pawła Słomkowskiego o wypasienie (1690)", [
        w(157, 1690, "Martinus Rymarczyk", "Pozwany", "Protestacja Kafarskiego"),
        w(158, 1690, "H. Martinus Rymarczyk", "Pozwany", "Dylacja z 9 VI 1690"),
        w(169, 1690, "Martinus Rymarczyk", "Pozwany (przedmieszczanin)", "Sprawa gromadzka"),
    ]),
    ("Stanisław", "Skarbowicz", "", "Kraśnik", "Ławnik delegowany na wizję lokalną łąki Stanisława Kafarskiego (1690)", [
        w(157, 1690, "Stanisław Skarbowicz", "Ławnik (wizja)", "Wizja lokalna z 7 VI 1690")
    ]),
    ("Adam", "Soból", "", "Kraśnik", "Ławnik przysięgły delegowany na wizje i obdukcje (1690)", [
        w(157, 1690, "Adam Soból", "Ławnik (wizja)", "Wizja lokalna łąki Kafarskiego"),
        w(172, 1690, "Adam Soból", "Ławnik (obdukcja)", "Obdukcja Jakuba Maryniaka"),
        w(174, 1690, "Adam Soból", "Ławnik (obdukcja)", "Obdukcja Macieja Kałki"),
    ]),
    ("Andrzej", "Sado", "Koszaczek?", "Kraśnik", "Mieszczanin protestujący przeciw Janowi Kasprowiczowi i pozywający Baltazara Szafrańskiego (1690)", [
        w(157, 1690, "H. Andreas Sado alias Koszaczek", "Protestujący", "Protestacja z 7 VI 1690"),
        w(158, 1690, "Andrzej Sado", "Protestujący", "Relacja ławników"),
        w(161, 1690, "Hon. Andreas Sado", "Powód", "Sprawa przeciw Baltazarowi Szafrańskiemu"),
    ]),
    ("Jan", "Kasprowicz", "", "Kraśnik", "Pozwany w protestacji Andrzeja Sado o pobicie w Boże Ciało (1690)", [
        w(157, 1690, "Jan Kasprowicz", "Pozwany", "Protestacja z 7 VI 1690")
    ]),
    ("Stanisław", "Błech", "", "Kraśnik", "Ławnik przysięgły delegowany do relacji i obdukcji (1690)", [
        w(158, 1690, "Stanisław Błech", "Ławnik (relacja)", "Relacja w sprawie Andrzeja Sado"),
        w(168, 1690, "Stanisław Błech", "Ławnik", "Ustąpienie roli Dubaja"),
        w(174, 1690, "Stanisław Błech", "Ławnik (obdukcja)", "Obdukcja Łukasza Kilianka"),
    ]),
    ("Tomasz", "Łukomski", "", "Kraśnik", "Ławnik przysięgły obecny przy relacji Sado i dziale Jasiołków (1690)", [
        w(158, 1690, "Tomasz Łukomski", "Ławnik", "Relacja w sprawie Andrzeja Sado"),
        w(170, 1690, "Tomasz Łukomski", "Ławnik (opiekun)", "Dział spadkowy Jasiołków"),
    ]),
    ("Anna", "Nawrocka", "Nawrocki", "Kraśnik", "Żona rajcy Stanisława Nawrockiego uwolniona od przysięgi oczyszczającej (1690)", [
        w(158, 1690, "Anna Nawrocka", "Pozwana", "Sprawa Maroszkowej z 9 VI 1690"),
        w(160, 1690, "Anna Nawrocka", "Uwolniona od przysięgi", "Termin z 16 VI 1690"),
    ]),
    ("Katarzyna", "Mrożanka", "", "Kraśnik", "Służąca rajcy Stanisława Nawrockiego uwolniona od przysięgi oczyszczającej (1690)", [
        w(158, 1690, "Catharina Ancilla", "Pozwana (służąca)", "Sprawa Maroszkowej z 9 VI 1690"),
        w(160, 1690, "Katarzyna Mrożanka", "Uwolniona od przysięgi", "Termin z 16 VI 1690"),
    ]),
    ("Maciej", "Piłaszkowicz", "Piłasiewicz?", "Kraśnik", "Sprzedający kawałek łąki rajcy Pawłowi Słomkowskiemu za 12 zł (1690)", [
        w(159, 1690, "H. Mathias Piłaszkowicz", "Sprzedający", "Sprzedaż łąki za 12 zł")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Rajca kraśnicki, prowizor Szpitala Św. Ducha, nabywca łąki i powód w sprawie gromadzkiej (1690)", [
        w(159, 1690, "Fam. Paulus Słomkowski Consul", "Nabywca łąki (rajca)", "Kupno łąki za 12 zł"),
        w(161, 1690, "Fam. Paulus Słomkowski", "Pozwany (rajca)", "Sprawa Roguskich o rolę Kaczmarkowską"),
        w(169, 1690, "Fam. Paulus Słomkowski", "Powód (rajca)", "Sprawa przeciw przedmieszczanom"),
        w(171, 1690, "Paweł Słomkowski", "Prowizor Szpitala Św. Ducha", "Kwitacja i zapis 50 zł"),
    ]),
    ("Grzegorz", "Polak", "", "Kraśnik", "Powód przeciw Żydówce Smarkaczance o zastawiony kożuch (1690)", [
        w(160, 1690, "H. Gregorius Polak", "Powód / Strona", "Sprawy z Smarkaczanką i Maciałem")
    ]),
    ("Smarkaczanka", "(Żydówka)", "Szmarhaianka?", "Kraśnik", "Żydówka pozwana przez Grzegorza Polaka o zastawiony kożuch (1690)", [
        w(160, 1690, "Infida Smarkaczanka", "Pozwana", "Sprawa z 16 VI 1690")
    ]),
    ("Maciał", "(mieszczanin)", "Macias?", "Kraśnik", "Strona w sprawie z Grzegorzem Polakiem (1690)", [
        w(160, 1690, "Maciał", "Strona", "Dylacja z 16 VI 1690")
    ]),
    ("Szymon", "Sosnowczyk", "Słonowczyk?, Piotrowczyk?", "Kraśnik", "Mąż Marianny Jasieńczówny w procesie przeciw Wojciechowi Dubajowi o rolę Jasieńcowską (1690)", [
        w(160, 1690, "H. Simon Sosnowczyk", "Powód", "Sprawa z 16 VI 1690"),
        w(162, 1690, "H. Simon Sosnowczyk", "Powód", "Wyrok z 19 VI 1690"),
    ]),
    ("Marianna", "Jasieńczówna", "Jasieniec", "Kraśnik", "Córka Jana Jaśieńca odzyskująca trzecią część roli Jasieńcowskiej (1690)", [
        w(160, 1690, "Marianna Jasieńczówna", "Powódka", "Sprawa z 16 VI 1690"),
        w(162, 1690, "Marianna Jasieńczówna", "Powódka", "Wyrok z 19 VI 1690"),
        w(168, 1690, "Marianna Jasieńczówna", "Odbiorczyni roli", "Ustąpienie roli przez Dubaja"),
    ]),
    ("Wojciech", "Dubaj", "Dąb?, Dubajczyk?", "Kraśnik", "Nabywca części roli Jasieńcowskiej ustępujący z niej po wyroku sądowym (1690)", [
        w(160, 1690, "H. Albertus Dubaj", "Pozwany", "Sprawa z 16 VI 1690"),
        w(162, 1690, "Albertus Dubaj", "Pozwany", "Wyrok z 19 VI 1690"),
        w(163, 1690, "H. Albertus Dubaj", "Powód (ewikcja)", "Regres przeciw Janowi Jaśieńcowi"),
        w(168, 1690, "H. Albertus Dubaj", "Ustępujący / Zamieniający", "Ustąpienie i zamiana gruntu"),
    ]),
    ("Jan", "Jasieniec", "", "Kraśnik", "Mieszczanin w sporze regresowym z Wojciechem Dubajem o rolę Jasieńcowską (1690)", [
        w(160, 1690, "Jan Jasieniec", "Ojciec / Strona", "Nakaz stawienia"),
        w(162, 1690, "Jan Jasieniec", "Sprzedający", "Wyrok z 19 VI 1690"),
        w(163, 1690, "H. Joannes Jasieniec", "Pozwany (ewikcja)", "Sprawa regresowa Dubaja"),
        w(168, 1690, "Joannes Jasieniec", "Odbiorca roli", "Ustąpienie roli przez Dubaja"),
    ]),
    ("Grzegorz", "Roguski", "Przytulski?", "Kraśnik", "Współpowód z Kazimierzem Roguskim przeciw Pawłowi Słomkowskiemu o rolę Kaczmarkowską (1690)", [
        w(161, 1690, "H. Gregorius Roguski", "Powód", "Sprawa z 16 VI 1690")
    ]),
    ("Kazimierz", "Roguski", "Przytulski?", "Kraśnik", "Współpowód przeciw Pawłowi Słomkowskiemu o rolę Kaczmarkowską (1690)", [
        w(161, 1690, "Casimirus Roguski", "Powód", "Sprawa z 16 VI 1690")
    ]),
    ("Baltazar", "Szafrański", "Łukasik?", "Kraśnik", "Pozwany przez Andrzeja Sado o wóz i zagon z owsem (1690)", [
        w(161, 1690, "Lab. Balthasar Szafrański", "Pozwany", "Sprawa z 19 VI 1690")
    ]),
    ("Janek", "(pracowity)", "", "Suchynia", "Pracowity ze wsi Suchyni pozywający Macieja Kępę (1690)", [
        w(161, 1690, "Lab. Janek de Villa Suchynia", "Powód", "Sprawa z 19 VI 1690")
    ]),
    ("Maciej", "Kępa", "", "Kraśnik", "Pozwany przez Janka z Suchyni (1690)", [
        w(161, 1690, "H. Mathias Kępa", "Pozwany", "Sprawa z 19 VI 1690")
    ]),
    ("Barbara", "Krzyżewska", "Krzyżówna?", "Kraśnik", "Zmarła posiadaczka roli Jasieńcowskiej (zm. przed 1690)", [
        w(162, 1690, "olim Barbara Krzyżewska", "Zmarła", "Sprawa o rolę Jasieńcowską")
    ]),
    ("Tomasz", "Krzyżewski", "", "Kraśnik", "Zmarły posiadacz roli Jasieńcowskiej (zm. przed 1690)", [
        w(162, 1690, "olim Tomasz Krzyżewski", "Zmarły", "Sprawa o rolę Jasieńcowską")
    ]),
    ("Jakub", "Dubaj", "", "Kraśnik", "Sąsiad roli Jasieńcowskiej (1690)", [
        w(163, 1690, "Jakub Dubaj", "Sąsiad", "Granice roli"),
        w(168, 1690, "Jakub Dubaj", "Sąsiad", "Granice roli"),
    ]),
    ("Szymon", "Lechwarzyk", "", "Kraśnik", "Sąsiad roli Jasieńcowskiej (1690)", [
        w(163, 1690, "Szymon Lechwarzyk", "Sąsiad", "Granice roli"),
        w(168, 1690, "Szymon Lechwarzyk", "Sąsiad", "Granice roli"),
    ]),
    ("Adam", "Bębik", "", "Kraśnik (Podlesie)", "Mieszczanin sprzedający z córkami grunt na Podlesiu Maciejowi Kępce za 60 zł i kwitujący je z 30 zł (1690)", [
        w(163, 1690, "H. Adamus Bębik", "Sprzedający", "Ugoda i sprzedaż za 60 zł"),
        w(164, 1690, "H. Adamus Bębik", "Kwitujący córki", "Kwitacja z 30 zł"),
        w(177, 1690, "H. Adamus Bębik", "Pozwany", "Sprawa z Wawrzyńcem Pliszką"),
    ]),
    ("Marianna", "Łukaszczykowa", "Łukaszczyk", "Kraśnik (Podlesie)", "Córka Adama Bębika współsprzedająca grunt na Podlesiu i zeznająca dług 30 zł siostrze Annie (1690)", [
        w(163, 1690, "Hon. Marina Łukaszczykowa", "Współsprzedająca", "Ugoda z 19 VI 1690"),
        w(164, 1690, "Marianna Łukaszczykowa", "Kwitowana (córka)", "Kwitacja z 30 zł"),
        w(165, 1690, "Marianna Łukaszczykowa", "Współdłużniczka", "Dług 30 zł dla Anny Bębikówny"),
    ]),
    ("Paweł", "Łukaszczyk", "", "Kraśnik (Podlesie)", "Mąż Marianny Bębikówny zeznający dług 30 zł szwagierce Annie (1690)", [
        w(163, 1690, "Paweł Łukaszczyk", "Mąż współsprzedającej", "Ugoda z 19 VI 1690"),
        w(165, 1690, "H. Paulus Łukaszczyk", "Dłużnik", "Uznanie długu 30 zł"),
    ]),
    ("Anna", "Bębikówna", "Bębik", "Kraśnik (Podlesie)", "Panna, córka Adama Bębika współsprzedająca grunt i odbierająca zapis 30 zł (1690)", [
        w(163, 1690, "Anna Virgo", "Współsprzedająca", "Ugoda z 19 VI 1690"),
        w(164, 1690, "Anna Bębikówna", "Kwitowana (córka)", "Kwitacja z 30 zł"),
        w(165, 1690, "Anna Bębikówna", "Wierzycielka (szwagierka)", "Zapis na 30 zł"),
    ]),
    ("Maciej", "Kępka", "", "Kraśnik (Podlesie)", "Wuj Bębikówien nabywający grunt na Podlesiu za 60 zł (1690)", [
        w(163, 1690, "Maciej Kępka", "Nabywca / Asystent", "Kupno gruntu za 60 zł"),
        w(164, 1690, "Maciej Kępka", "Nabywca", "Rezygnacja wieczysta"),
    ]),
    ("Walenty Florian", "Janaszkiewicz", "", "Kraśnik", "Wójt kraśnicki, w którego domu zawarto ugodę Bębika z Kępką (1690)", [
        w(163, 1690, "Fam. Walenty Janaszkiewicz wójt", "Wójt", "Ugoda z 19 VI 1690")
    ]),
    ("Wojciech", "Kępka", "", "Kraśnik", "Zmarły krewny wzmiankowany przy spłacie 30 zł (zm. przed 1690)", [
        w(164, 1690, "olim Wojciech Kępka", "Zmarły", "Zapis na 30 zł")
    ]),
    ("Stanisław", "Kobierski", "", "Kraśnik (Konwent)", "Ks. przeor Konwentu Kraśnickiego sprzedający rolę Szpakówka za 20 zł (1690)", [
        w(165, 1690, "Adm. Rndus Stanisław Kobierski przeor", "Sprzedający (przeor)", "Rezygnacja z 23 VI 1690")
    ]),
    ("Jan Chrzciciel", "Rudnicki", "", "Kraśnik (Konwent)", "Ks. promotor Bractwa Różańca Świętego współsprzedający rolę Szpakówka (1690)", [
        w(165, 1690, "Adm. Rndus Jan Chrzciciel Rudnicki", "Sprzedający (promotor)", "Rezygnacja z 23 VI 1690")
    ]),
    ("Paweł", "Kałmachowicz", "Kałmucki?", "Kraśnik", "Sukcesor Andrzeja Rymkowicza wznawiający sumę 200 zł dla Konwentu (1690)", [
        w(167, 1690, "H. Paulus Kałmachowicz", "Wystawca zapisu", "Wznowienie sumy 200 zł")
    ]),
    ("Andrzej", "Rymkowicz", "Szymkowicz?", "Kraśnik", "Zmarły zapisodawca 200 zł dla Konwentu na Niwce Kałmachowskiej (zm. przed 1690)", [
        w(167, 1690, "olim Fam. Andreas Rymkowicz", "Zmarły zapisodawca", "Zapis na 200 zł")
    ]),
    ("Szymon", "Piotrowczyk", "", "Kraśnik", "Mieszczanin dokonujący zamiany gruntu z Wojciechem Dubajczykiem (1690)", [
        w(168, 1690, "Hon. Simon Piotrowczyk", "Zamieniający grunt", "Zamiana z 23–30 VI 1690")
    ]),
    ("Maryna", "Piotrowczykowa", "Piotrowczyk", "Kraśnik", "Żona Szymona Piotrowczyka współuczestnicząca w zamianie gruntu (1690)", [
        w(168, 1690, "Maryna Piotrowczykowa", "Współuczestniczka zamiany", "Zamiana z 23–30 VI 1690")
    ]),
    ("Magdalena", "Janaszkiewiczowa", "Sadowa?", "Kraśnik", "Wójtowa / mieszczanka pozywająca przedmieszczan o wypasienie owsa i żyta (1690)", [
        w(169, 1690, "Hon. Magdalena Janaszkiewiczowa", "Powódka", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Tomasz", "Jagiełek", "", "Kraśnik", "Przedmieszczanin pozwany w sprawie gromadzkiej o wypasienie zasiewów (1690)", [
        w(169, 1690, "Thomas Jagiełek", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Maciej", "Łatka", "", "Kraśnik", "Przedmieszczanin pozwany w sprawie gromadzkiej (1690)", [
        w(169, 1690, "Matthias Łatka", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Stanisław", "Derak", "", "Kraśnik", "Mieszczanin pozwany w sprawie gromadzkiej oraz mąż Agnieszki Derakowej (1690)", [
        w(169, 1690, "Stanislaus Derak", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690"),
        w(174, 1690, "H. Stanislaus Derak", "Mąż poszkodowanej", "Obdukcja żony i córki z 1 VIII 1690"),
    ]),
    ("Grzegorz", "Łochyński", "Sychowicz?", "Kraśnik", "Przedmieszczanin pozwany w sprawie gromadzkiej (1690)", [
        w(169, 1690, "Gregorius Łochyński", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Bartłomiej", "Włosek", "Wróbel?", "Kraśnik", "Przedmieszczanin pozwany w sprawie gromadzkiej (1690)", [
        w(169, 1690, "Bartholomaeus Włosek", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Maciej", "Biernatek", "", "Kraśnik", "Przedmieszczanin pozwany w sprawie gromadzkiej (1690)", [
        w(169, 1690, "Matthias Biernatek", "Pozwany (przedmieszczanin)", "Sprawa gromadzka z 30 VI 1690")
    ]),
    ("Krystyna", "(wdowa)", "", "Kraśnik", "Wdowa pozywająca Andrzeja Panka, Wojciecha Błachego i Tomasza Bębika o szkodę w prosie i życie (1690)", [
        w(169, 1690, "H. Chrystina Vidua", "Powódka", "Sprawa z 30 VI 1690")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Pozwany przez wdowę Krystynę o szkodę w zbożu (1690)", [
        w(169, 1690, "H. Andreas Panek", "Pozwany", "Sprawa z 30 VI 1690")
    ]),
    ("Wojciech", "Błachy", "", "Kraśnik", "Pozwany przez wdowę Krystynę o szkodę w zbożu (1690)", [
        w(169, 1690, "Albertus Błachy", "Pozwany", "Sprawa z 30 VI 1690")
    ]),
    ("Paweł", "Jasiołek", "", "Kraśnik (Przedmieście)", "Starszy syn śp. Jana Jasiołka sprzedający grunt za Bramą Krakowską za 30 zł (1690)", [
        w(170, 1690, "Hon. Paulus Jasiołek", "Sprzedający (brat)", "Dział spadkowy z 30 VI 1690")
    ]),
    ("Agnieszka", "Jasiołkówna", "Jasiołek", "Kraśnik (Przedmieście)", "Córka śp. Jana Jasiołka współsprzedająca grunt za 30 zł (1690)", [
        w(170, 1690, "Agnes Jasiołkówna", "Współsprzedająca (siostra)", "Dział spadkowy z 30 VI 1690")
    ]),
    ("Wojciech", "Jasiołek", "", "Kraśnik (Przedmieście)", "Młodszy syn śp. Jana Jasiołka (z drugiego małżeństwa) współsprzedający grunt (1690)", [
        w(170, 1690, "Albertus Jasiołek", "Współsprzedający (brat)", "Dział spadkowy z 30 VI 1690")
    ]),
    ("Jan", "Jasiołek", "", "Kraśnik (Przedmieście)", "Zmarły przedmieszczanin, ojciec Pawła, Agnieszki i Wojciecha (zm. przed 1690)", [
        w(170, 1690, "olim H. Joannes Jasiołek", "Zmarły ojciec", "Dział spadkowy dzieci")
    ]),
    ("Anna", "Jasiołkowa", "Jasiołek", "Kraśnik (Przedmieście)", "Zmarła pierwsza żona Jana Jasiołka (zm. przed 1690)", [
        w(170, 1690, "olim Anna Jasiołkowa", "Zmarła matka", "Dział spadkowy dzieci")
    ]),
    ("Maryna", "Jasiołkowa", "Jasiołek", "Kraśnik (Przedmieście)", "Druga żona (wdowa) po Janie Jasiołku (1690)", [
        w(170, 1690, "Marina Jasiołkowa", "Wdowa / Matka", "Dział spadkowy dzieci")
    ]),
    ("Adam", "Szpak", "Szafranek?", "Kraśnik (Przedmieście)", "Nabywca gruntu z chałupą za Bramą Krakowską od Jasiołków za 30 zł (1690)", [
        w(170, 1690, "H. Adamus Szpak", "Nabywca", "Kupno gruntu za 30 zł")
    ]),
    ("Agnieszka", "Szpakowa", "Szpak", "Kraśnik (Przedmieście)", "Żona Adama Szpaka współnabywczyni gruntu za 30 zł (1690)", [
        w(170, 1690, "Agnes Szpakowa", "Współnabywczyni", "Kupno gruntu za 30 zł")
    ]),
    ("Wawrzyniec", "Dudek", "", "Kraśnik", "Starszy szpitalny kwitujący 50 zł i zapisujący z żoną Zofią czynsz wyderkafowy 3 zł 15 gr (1690)", [
        w(171, 1690, "H. Laurentius Dudek", "Starszy szpitalny / Dłużnik", "Kwitacja i zapis 50 zł"),
        w(172, 1690, "Wawrzyniec Dudek", "Dłużnik", "Dokończenie wpisu"),
    ]),
    ("Zofia", "Dudkowa", "Dudek", "Kraśnik", "Żona Wawrzyńca Dudka współzapisująca czynsz Szpitalowi Św. Ducha (1690)", [
        w(171, 1690, "Sophia Dudkowa", "Współzapisująca", "Zapis wyderkafu 50 zł")
    ]),
    ("Stanisław", "Szafrański", "Łukasiewicz?", "Kraśnik", "Zmarły rajca kraśnicki, który legował 50 zł Szpitalowi Św. Ducha (zm. przed 1690)", [
        w(171, 1690, "olim Fam. Stanisław Szafrański rajca", "Zmarły legatodawca", "Legat 50 zł na szpital")
    ]),
    ("Tomasz", "Piechowicz", "Łukomski?", "Kraśnik", "Wpłacający 50 zł z legatu śp. Stanisława Szafrańskiego i kwitowany przez prowizorów (1690)", [
        w(171, 1690, "Fam. Thomas Piechowicz", "Kwitowany", "Kwitacja z 50 zł")
    ]),
    ("Tomasz", "Kopytko", "Łopatyk?", "Kraśnik (Przedmieście)", "Przedmieszczanin zgłaszający szkodę w zbożu i obdukcję chłopca Jakuba Maryniaka (1690)", [
        w(172, 1690, "H. Thomas Kopytko", "Zgłaszający szkodę", "Wizja i obdukcja z 28 VII 1690")
    ]),
    ("Jakub", "Maryniak", "Starobrat?", "Kraśnik (Przedmieście)", "Małoletni chłopiec służebny pobity przez Jana Skarbowicza (1690)", [
        w(172, 1690, "Adolescens Jacobus Maryniak", "Poszkodowany (obdukcja)", "Obdukcja ran z 28 VII 1690"),
        w(173, 1690, "Jakub Maryniak", "Poszkodowany", "Dokończenie obdukcji"),
    ]),
    ("Jan", "Skarbowicz", "", "Kraśnik (Przedmieście)", "Sprawca szkody w zbożu i pobicia chłopca Jakuba Maryniaka (1690)", [
        w(172, 1690, "Jan Skarbowicz", "Sprawca szkody / pobicia", "Wizja i obdukcja z 28 VII 1690"),
        w(173, 1690, "Jan Skarbowicz", "Sprawca pobicia", "Dokończenie obdukcji"),
    ]),
    ("Sender", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki wpisujący nagłówek protestacji przeciw Synagodze Żydów Kraśnickich (1690)", [
        w(173, 1690, "Infidelis Sender", "Protestujący (nagłówek)", "Protestacja przeciw synagodze z 1 VIII 1690")
    ]),
    ("Agnieszka", "Derakowa", "Derak", "Kraśnik", "Żona Stanisława Deraka zgłaszająca obdukcję ran swoich i córki Anny (1690)", [
        w(174, 1690, "H. Agnes H. Stanislai Derak Consors", "Poszkodowana (obdukcja)", "Obdukcja ran z 1 VIII 1690")
    ]),
    ("Anna", "Derakówna", "Derak", "Kraśnik", "Małoletnia córka Stanisława i Agnieszki Deraków (1690)", [
        w(174, 1690, "Filia Anna Derakówna", "Poszkodowana (obdukcja)", "Obdukcja ran z 1 VIII 1690")
    ]),
    ("Szymon", "Derak", "", "Kraśnik", "Mieszczanin, którego ludzie pobili Agnieszkę Derakową (1690)", [
        w(174, 1690, "Szymon Derak", "Strona", "Obdukcja Agnieszki Derakowej")
    ]),
    ("Maciej", "Kałka", "Katka?", "Kraśnik", "Mieszczanin zraniony w palec przez Wawrzyńca Skowrona (1690)", [
        w(174, 1690, "H. Mathias Kałka", "Poszkodowany (obdukcja)", "Obdukcja ran z 1 VIII 1690")
    ]),
    ("Wawrzyniec", "Skowron", "Szymanowczyk?", "Kraśnik", "Sprawca zranienia Macieja Kałki (1690)", [
        w(174, 1690, "Wawrzyniec Skowron", "Sprawca pobicia", "Obdukcja Macieja Kałki")
    ]),
    ("Łukasz", "Kilianek", "Kilian", "Kraśnik", "Małoletni syn Wawrzyńca Kiliana, którego obdukcję rozpoczął ławnik Błech (1690)", [
        w(174, 1690, "Adolescens Lucas Kilianek", "Poszkodowany (obdukcja)", "Obdukcja z 1 VIII 1690")
    ]),
    ("Wawrzyniec", "Kilian", "", "Kraśnik", "Ojciec małoletniego Łukasza Kilianka (1690)", [
        w(174, 1690, "Wawrzyniec Kilian", "Ojciec poszkodowanego", "Obdukcja z 1 VIII 1690")
    ]),
    ("Tomasz", "Piasecki", "", "Kraśnik", "Mieszczanin w sporze z Janem Bębikiem o tymfa i świadectwa (1690)", [
        w(176, 1690, "H. Thomas Piasecki", "Powód", "Sprawa z 21 VIII 1690"),
        w(177, 1690, "H. Thomas Piasecki", "Powód", "Zeznanie Anny Marcinkowskiej"),
        w(178, 1690, "H. Thomas Piasecki", "Powód", "Zeznanie Macieja Łojkowskiego i dylacja"),
    ]),
    ("Jan", "Bębik", "", "Kraśnik", "Pozwany przez Tomasza Piaseckiego w sprawie o tymfa (1690)", [
        w(176, 1690, "H. Joannes Bębik", "Pozwany", "Sprawa z 21 VIII 1690"),
        w(177, 1690, "Jan Bębik", "Pozwany", "Zeznanie Anny Marcinkowskiej"),
        w(178, 1690, "Joannes Bębik", "Pozwany", "Dylacja z IX 1690"),
    ]),
    ("Słomkówna", "(panna)", "Pliszczówna?", "Kraśnik", "Powódka przeciw Błażejowi Stachowiczowi (1690)", [
        w(176, 1690, "H. Słomkówna", "Powódka", "Sprawa z 21 VIII 1690")
    ]),
    ("Błażej", "Stachowicz", "Staszek?, Stachowiak?", "Kraśnik", "Pozwany przez Słomkównę i skazany zaocznie z instancji Szymanowczykowej (1690)", [
        w(176, 1690, "H. Blasius Stachowicz", "Pozwany", "Sprawa ze Słomkówną"),
        w(178, 1690, "H. Blaseus Stachowicz", "Skazany zaocznie", "Kontumacja z instancji Szymanowczykowej"),
    ]),
    ("Jakub", "Aronowicz", "Łazarowicz?", "Kraśnik", "Żyd kraśnicki dochodzący 12 zł długu od Sebastiana Maćkowczyka (1690)", [
        w(176, 1690, "Infid. Jakub Aronowicz", "Powód", "Sprawa o 12 zł")
    ]),
    ("Sebastian", "Maćkowczyk", "", "Kraśnik", "Pozwany przez Żyda Jakuba Aronowicza o 12 zł (1690)", [
        w(176, 1690, "Sobestianus Maćkowczyk", "Pozwany", "Sprawa z 21 VIII 1690")
    ]),
    ("Stanisław", "Duka", "Derak?", "Kraśnik", "Strona powołująca zeznanie Elżbiety Starobratowej (1690)", [
        w(176, 1690, "H. Stanislaus Duka [Derak?]", "Strona", "Zeznanie z 21 VIII 1690")
    ]),
    ("Elżbieta", "Starobratowa", "Starobrat", "Kraśnik", "Świadek zeznający na rzecz Stanisława Duki [Deraka?] (1690)", [
        w(176, 1690, "H. Elżbieta Starobratowa", "Świadek", "Zeznanie z 21 VIII 1690")
    ]),
    ("Wawrzyniec", "Pliszka", "Płachta?", "Kraśnik", "Powód przeciw Adamowi Bębikowi i Wojciechowi Głowińskiemu (1690)", [
        w(177, 1690, "H. Laurentius Pliszka", "Powód", "Dylacja z 21 VIII 1690")
    ]),
    ("Wojciech", "Głowiński", "Kłodziński?", "Kraśnik", "Współpozwany w sprawie Wawrzyńca Pliszki (1690)", [
        w(177, 1690, "H. Albertus Głowiński", "Pozwany", "Dylacja z 21 VIII 1690")
    ]),
    ("Wojciech", "Kłoda", "Kłos?", "Kraśnik", "Skazany zaocznie z instancji Żyda Mosiego Kopłowicza o 4 zł (1690)", [
        w(177, 1690, "H. Albertus Kłoda", "Skazany zaocznie", "Kontumacja na 4 zł")
    ]),
    ("Mosie", "Kopłowicz", "Kapłowicz?", "Kraśnik", "Żyd kraśnicki dochodzący 4 zł od Wojciecha Kłody (1690)", [
        w(177, 1690, "Infid. Mosie Kopłowicz", "Powód", "Kontumacja Wojciecha Kłody")
    ]),
    ("Wawrzyniec", "Skrzypek", "", "Kraśnik", "Skazany zaocznie z instancji Żyda Mosiego Kopłowicza (1690)", [
        w(177, 1690, "H. Laurentius Skrzypek", "Skazany zaocznie", "Kara zaoczna z 1690 r.")
    ]),
    ("Anna", "Marcinkowska", "Młynarczykówna?, Bańka?", "Kraśnik", "Świadek zeznający w sprawie Tomasza Piaseckiego z Janem Bębikiem o tymfa (1690)", [
        w(177, 1690, "Uczciwa Anna Marcinkowska [Bańka?]", "Świadek", "Zeznanie z IX 1690")
    ]),
    ("Maciej", "Łojkowski", "Łoziński?", "Kraśnik", "Świadek zeznający na rzecz Tomasza Piaseckiego o tymfie i jarmarku (1690)", [
        w(178, 1690, "H. Mathias Łojkowski", "Świadek", "Zeznanie z IX 1690")
    ]),
    ("Zofia", "Mudzyna", "", "Kraśnik", "Powódka przeciw Maciejowi Pionikowi o śliwki w ogrodzie (1690)", [
        w(178, 1690, "H. Sophia Mudzyna", "Powódka", "Sprawa z IX 1690")
    ]),
    ("Maciej", "Pionik", "Piwnik?", "Kraśnik", "Pozwany przez Zofię Mudzynę o śliwki (1690)", [
        w(178, 1690, "H. Matthias Pionik", "Pozwany", "Sprawa z IX 1690")
    ]),
    ("Szymanowczykowa", "(wdowa)", "Szymanowczyk", "Kraśnik", "Powódka uzyskująca kontumację przeciw Błażejowi Stachowiczowi (1690)", [
        w(178, 1690, "H. Szymanowczykowa", "Powódka", "Kontumacja Stachowicza")
    ]),
    ("Bębikowa", "(matka)", "Wosikowa?", "Kraśnik", "Matka pozywająca syna o nieposzanowanie i szkodę w domu (1690)", [
        w(178, 1690, "H. Bębikowa [Wosikowa?]", "Powódka (matka)", "Ostatnia sprawa w księdze")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part7.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j25_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Zapisano gen_data_j25_part7.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
