import csv
import json

with open("gen_data_j25_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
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
        min_rok = years[0] if years else 1689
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
    ("Stanisław", "Derak", "Dera?", "Kraśnik", "Mieszczanin w sporze z Andrzejem Jaskowiczem i Andrzejem Jesionkiem (skazany na 5 grzywien kary, 1689)", [
        w(76, 1689, "Stanislaus Derak", "Powód", "Sprawa z Jaskowiczem 7 X 1689"),
        w(79, 1689, "Stanislaus Derak", "Strona inkwizycji", "Inkwizycja z 12 X 1689"),
        w(80, 1689, "Stanislaus Derak", "Strona inkwizycji", "Zeznanie Wojciecha Taraszka"),
        w(81, 1689, "H. Stanislaus Derak", "Powód", "Sprawa z 12 X 1689"),
        w(88, 1689, "Derak", "Uczestnik (wzm.)", "Inkwizycja Siennickiego"),
        w(90, 1689, "H. Stanislaus Derak", "Powód / Pozwany", "Sprawa z 26 X 1689"),
        w(92, 1689, "H. Stanislaus Derak", "Skazany (5 grzywien)", "Wyrok z 31 X 1689")
    ]),
    ("Andrzej", "Jaskowicz", "", "Kraśnik", "Pozwany przez Stanisława Deraka o pobicie na przedmieściu (1689)", [
        w(76, 1689, "Andreas Jaskowicz", "Pozwany", "Sprawa z 7 X 1689")
    ]),
    ("Maciej", "Łyspiak", "Łyspik?", "Kraśnik", "Mieszczanin w sporach z Tomaszem Pezykiem i Tomaszem Bębikiem (1689)", [
        w(76, 1689, "H. Mathias Łyspiak [Łyspik?]", "Powód", "Sprawa z 7 X 1689"),
        w(78, 1689, "Mathias Łyspiak", "Powód", "Sprawa z 10 X 1689"),
        w(80, 1689, "Łyspiak", "Uczestnik bójki", "Zeznanie Stanisława Rafalskiego"),
        w(82, 1689, "H. Mathias Łyspiak", "Powód", "Sprawa z 13 X 1689")
    ]),
    ("Tomasz", "Pezyk", "Perzyk?, Pezyka?", "Kraśnik", "Pozwany przez Macieja Łyspiaka (1689)", [
        w(76, 1689, "H. Thomas Pezyk", "Pozwany", "Sprawa z 7 X 1689"),
        w(78, 1689, "Thomas Pezyk", "Pozwany", "Sprawa z 10 X 1689")
    ]),
    ("Stanisław", "Rafalski", "", "Kraśnik", "Świadek na rzecz Macieja Kępy i Tomasza Bębika (1689)", [
        w(76, 1689, "H. Stanislaus Rafalski", "Świadek", "Inkwizycja Macieja Kępy"),
        w(80, 1689, "H. Stanislaus Rafalski", "Świadek", "Inkwizycja Tomasza Bębika")
    ]),
    ("Maciej", "Kępa", "Kępka?", "Kraśnik", "Mieszczanin w sporach z Adamem Pezykiem i w ugodzie z Adamem Bębikiem (1689)", [
        w(76, 1689, "H. Mathias Kępa", "Wnioskodawca inkwizycji", "Inkwizycja z 7 X 1689"),
        w(77, 1689, "H. Mathias Kępa", "Pozwany", "Sprawa Adama Pezyka"),
        w(78, 1689, "H. Mathias Kępa", "Pozwany", "Sprawa z 10 X 1689"),
        w(82, 1689, "uczciwy Matyasz Kępa", "Strona ugody", "Ugoda z Adamem Bębikiem"),
        w(87, 1689, "H. Mathias Kępa", "Powód", "Sprawa z 17 X 1689"),
        w(93, 1689, "Mathias Kępa", "Powód", "Sprawa z 31 X 1689"),
        w(96, 1689, "H. Mathias Kępka", "Powód / Spadkobierca", "Sprawa z Adamem Pezykiem")
    ]),
    ("Jan", "Tkaczyk", "", "Kraśnik", "Powód przeciw Andrzejowi Jesionkowi i Grzegorzowi Biegajowi oraz pozwany przez rajcę Grzegorza Guckiego (1689)", [
        w(76, 1689, "H. Ioannes Tkaczyk", "Powód", "Wyrok z 7 X 1689"),
        w(78, 1689, "Ioannes Tkaczyk", "Powód", "Sprawa z 10 X 1689"),
        w(79, 1689, "H. Ioannes Tkaczyk", "Wnioskodawca inkwizycji", "Inkwizycja z 12 X 1689"),
        w(81, 1689, "H. Ioannes Tkaczyk", "Pozwany (areszt)", "Wyrok Grzegorza Guckiego")
    ]),
    ("Andrzej", "Jesionek", "Jasieniec?", "Kraśnik", "Mieszczanin w procesach z Janem Tkaczykiem i Stanisławem Derakiem (1689)", [
        w(76, 1689, "H. Andreas Jesionek [Jasieniec?]", "Pozwany", "Wyrok z 7 X 1689"),
        w(79, 1689, "Andreas Jesionek", "Strona inkwizycji", "Inkwizycja z 12 X 1689"),
        w(80, 1689, "Andreas Jesionek", "Strona inkwizycji", "Zeznanie Wojciecha Taraszka"),
        w(81, 1689, "H. Andreas Jesionek", "Pozwany", "Sprawa z 12 X 1689"),
        w(90, 1689, "H. Andreas Jesionek", "Pozwany / Powód", "Sprawa z 26 X 1689"),
        w(92, 1689, "H. Andreas Jesionek", "Powód", "Wyrok z 31 X 1689")
    ]),
    ("Jan", "Bączek", "Bączkowicz?", "Kraśnik", "Współpozwany w sprawie Jana Tkaczyka (1689)", [
        w(76, 1689, "Ioannes Bączek [Bączkowicz?]", "Pozwany", "Wyrok z 7 X 1689")
    ]),
    ("Andrzej", "Nogaj", "Nogay", "Kraśnik", "Współpozwany w sprawie Jana Tkaczyka (1689)", [
        w(76, 1689, "Andreas Nogay", "Pozwany", "Wyrok z 7 X 1689")
    ]),
    ("Agnieszka", "Wiatrkówna", "Wiatrzanka?", "Kraśnik", "Współpozwana w sprawie Jana Tkaczyka (1689)", [
        w(76, 1689, "Agnes Wiatrkówna [Wiatrzanka?]", "Pozwana", "Wyrok z 7 X 1689")
    ]),
    ("Jan", "Opalski", "", "Kraśnik", "Świadek na rzecz Kępki o kłótni na drodze z Lublina (1689)", [
        w(77, 1689, "Ioannes Opalski", "Świadek", "Inkwizycja Kępki")
    ]),
    ("Adam", "Pezyk", "Perzyk?", "Kraśnik", "Powód przeciw Maciejowi Kępie i jego córce oraz pozwany o spadek po Jadwidze Kępiance (1689)", [
        w(77, 1689, "H. Adamus Pezyk", "Powód", "Sprawa z 7 X 1689"),
        w(78, 1689, "H. Adamus Pezyk", "Powód", "Sprawa z 10 X 1689"),
        w(87, 1689, "Adamus Pezyk", "Pozwany", "Sprawa z 17 X 1689"),
        w(93, 1689, "Adamus Pezyk", "Pozwany", "Sprawa z 31 X 1689"),
        w(96, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa spadkowa z 2 XI 1689")
    ]),
    ("Aleksander", "Jaszyński", "Jarzyński?", "Kraśnik", "Powód przeciw Wojciechowi Nogajowi i Sebastianowi Skubiszowi o płaszcz błękitny (1689)", [
        w(77, 1689, "Alexander Jaszyński [Jarzyński?]", "Powód", "Wyrok z 7 X 1689")
    ]),
    ("Wojciech", "Nogaj", "Nogay", "Kraśnik", "Pozwany przez Aleksandra Jaszyńskiego o płaszcz błękitny (1689)", [
        w(77, 1689, "H. Albertus Nogay", "Pozwany (uniewinniony)", "Wyrok z 7 X 1689")
    ]),
    ("Sebastian", "Skubisz", "", "Kraśnik", "Współpozwany z Wojciechem Nogajem o płaszcz błękitny (1689)", [
        w(77, 1689, "H. Sebastianus Skubisz", "Pozwany (uniewinniony)", "Wyrok z 7 X 1689")
    ]),
    ("Jan", "Grymużek", "Grymuza?", "Kraśnik", "Syn śp. Jana Grymuzy pobity przez Krzysztofa Janika, Tomasza Krawczyka i Krzysztofa Zamoyskiego (1689)", [
        w(78, 1689, "uczciwy Jan Grymużek [Grymuza?]", "Poszkodowany", "Obdukcja z 10 X 1689"),
        w(85, 1689, "H. Ioannes Grymużek", "Powód", "Sprawa z 14 X 1689"),
        w(86, 1689, "H. Ioannes Grymużek", "Wnioskodawca inkwizycji", "Inkwizycja z 17 X 1689"),
        w(87, 1689, "H. Grymużek", "Powód", "Sprawa z 17 X 1689")
    ]),
    ("Stanisław", "Skurzkiewicz", "Skurkiewicz?", "Kraśnik", "Ławnik przeprowadzający obdukcję Jana Grymużka i w sporze z burmistrzem Grymuzą o podatek (1689)", [
        w(78, 1689, "Stanisław Skurzkiewicz ławnik przysięgły", "Ławnik (obdukcja)", "Obdukcja Jana Grymużka"),
        w(82, 1689, "Sławetny Stanisław Skurzkiewicz Ławnik", "Protestant (ławnik)", "Protestacja przeciw Grymuzie"),
        w(85, 1689, "F. Stanislaus Skurzkiewicz", "Poręczyciel (fideiussor)", "Sprawa Grymużka 14 X 1689"),
        w(93, 1689, "Stanisław Skurzkiewicz Ławnik", "Ławnik (obdukcja)", "Obdukcja Piotra Łakowskiego"),
        w(95, 1689, "Stanisław Skurzkiewicz Ławnik", "Ławnik (obdukcja)", "Obdukcja Zofii Pietruszkowej")
    ]),
    ("Krzysztof", "Janik", "Krawczyk?", "Kraśnik", "Obwiniony o pobicie Jana Grymużka (1689)", [
        w(78, 1689, "Krzysztof Janik", "Obwiniony", "Obdukcja z 10 X 1689"),
        w(86, 1689, "Krzysztof Janik [Krawczyk?]", "Uczestnik bójki", "Inkwizycja z 17 X 1689")
    ]),
    ("Tomasz", "Krawczyk", "", "Kraśnik", "Obwiniony wraz z Krzysztofem Janikiem o pobicie Jana Grymużka (1689)", [
        w(78, 1689, "Tomasz Krawczyk", "Obwiniony", "Obdukcja z 10 X 1689"),
        w(86, 1689, "Tomasz Krawczyk", "Uczestnik bójki", "Inkwizycja z 17 X 1689")
    ]),
    ("Stanisław", "Rożenek", "Rożek?", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Abla i Żyda Auzela (1689)", [
        w(78, 1689, "H. Stanislaus Rożenek [Rożek?]", "Pozwany", "Kontumacja z 10 X 1689"),
        w(80, 1689, "H. Stanislaus Rożenek", "Pozwany", "Kontumacja z 12 X 1689")
    ]),
    ("Sebastian", "Jadczyk", "", "Kraśnik", "Współpozwany w sprawie Adama Pezyka przeciw Maciejowi Kępie (1689)", [
        w(78, 1689, "H. Sebastianus Jadczyk", "Pozwany", "Sprawa z 10 X 1689")
    ]),
    ("Grzegorz", "Biegaj", "", "Kraśnik", "Pozwany przez Jana Tkaczyka o wypasienie potrawu i obelgę (1689)", [
        w(78, 1689, "H. Gregorius Biegay", "Pozwany", "Sprawa z 10 X 1689")
    ]),
    ("Szymon", "Madeyek", "Madeyczyk?", "Kraśnik", "Świadek na rzecz Jana Tkaczyka (1689)", [
        w(79, 1689, "H. Simon Madeyek", "Świadek", "Inkwizycja z 12 X 1689")
    ]),
    ("Szymon", "Świtek", "Swiątek?", "Kraśnik", "Świadek w sprawie Jana Tkaczyka z Biegajem (1689)", [
        w(79, 1689, "H. Simon Świtek [Swiątek?]", "Świadek", "Inkwizycja z 12 X 1689")
    ]),
    ("Andrzej", "Feley", "", "Kraśnik", "Świadek w sprawie Stanisława Deraka i Andrzeja Jesionka (1689)", [
        w(79, 1689, "H. Andreas Feley", "Świadek", "Inkwizycja z 12 X 1689")
    ]),
    ("Maciej", "Szwed", "Szwiec?", "Kraśnik", "Świadek na rzecz Andrzeja Jesionka (1689)", [
        w(79, 1689, "H. Mathias Szwed [Szwiec?]", "Świadek", "Inkwizycja z 12 X 1689")
    ]),
    ("Wojciech", "Taraszek", "", "Kraśnik", "Świadek w sprawie Deraka z Jesionkiem (1689)", [
        w(80, 1689, "Albertus Taraszek", "Świadek", "Inkwizycja z 12 X 1689")
    ]),
    ("Tomasz", "Bębik", "Bebik?", "Kraśnik", "Mieszczanin w sporach z Maciejem Łyspiakiem, Wojciechem Grymkiem i Wojciechem Skatką (1689)", [
        w(80, 1689, "H. Thomas Bębik", "Wnioskodawca inkwizycji", "Zeznanie Stanisława Rafalskiego"),
        w(82, 1689, "H. Thomas Bębik", "Pozwany", "Sprawa Łyspiaka"),
        w(87, 1689, "H. Thomas Bębik", "Powód", "Sprawa z 17 X 1689"),
        w(88, 1689, "Thomas Bębik", "Pozwany / Wnioskodawca", "Sprawy z 21 X 1689"),
        w(89, 1689, "Thomas Bębik", "Strona inkwizycji", "Dalszy ciąg zeznania"),
        w(90, 1689, "H. Thomas Bębik", "Pozwany", "Sprawa z 26 X 1689"),
        w(91, 1689, "Thomas Bębik", "Wnioskodawca inkwizycji", "Inkwizycja z 31 X 1689"),
        w(92, 1689, "Thomas Bębik", "Powód", "Kontumacja Skatki")
    ]),
    ("[N.N.]", "Auzel", "Anzel?", "Kraśnik", "Żyd kraśnicki w sprawie przeciw Stanisławowi Rożenkowi (1689)", [
        w(80, 1689, "Infidelis Auzel [Anzel?]", "Powód", "Sprawa z 12 X 1689")
    ]),
    ("Grzegorz", "Gucki", "Jan Gucki?", "Kraśnik", "Rajca dochodzący pobicia małego chłopca przez Jana Tkaczyka i jego syna (1689)", [
        w(81, 1689, "H. Gregorius Gucki", "Powód (rajca)", "Wyrok z 12 X 1689")
    ]),
    ("Stanisław", "Grymuza", "", "Kraśnik", "Burmistrz w sporze podatkowym z ławnikiem Skurzkiewiczem i nabywca zagrody Lubiechowskiej za 150 zł (1689)", [
        w(82, 1689, "Sławetny Stanisław Grymuza Burmistrz", "Obwiniony", "Protestacja Skurzkiewicza"),
        w(83, 1689, "Famatus Stanislaus Grymuza Consul", "Nabywca (150 zł)", "Kupno zagrody Lubiechowskiej"),
        w(84, 1689, "Famatus Stanislaus Grymuza Consul", "Nabywca", "Dublet karty fol. 37v")
    ]),
    ("Adam", "Bębik", "Bebik?", "Kraśnik", "Strona ugody i wadium z Maciejem Kępą (1689)", [
        w(82, 1689, "Adam Bębik [Bebik?]", "Strona ugody", "Ugoda z Maciejem Kępą")
    ]),
    ("Jadwiga", "Buśkowa", "Butczyna?", "Kraśnik", "Wdowa po Wojciechu Buśku sprzedająca zagrodę za 150 zł Stanisławowi Grymuzie oraz w sporze z Kałanką (1689)", [
        w(83, 1689, "H. Hedvigis Buśkowa [Butczyna?] Vidua", "Sprzedająca (wdowa)", "Sprzedaż za 150 zł (13 X 1689)"),
        w(84, 1689, "H. Hedvigis Buśkowa", "Sprzedająca", "Dublet karty fol. 37v"),
        w(87, 1689, "H. Butczyna", "Wnioskodawczyni inkwizycji", "Zeznanie Barbary Kępianki"),
        w(89, 1689, "H. Butczyna", "Powódka", "Sprawa z Kałanką 26 X 1689"),
        w(90, 1689, "H. Hedvigis Butczyna", "Powódka", "Sprawa z 26 X 1689"),
        w(91, 1689, "Butczyna", "Wnioskodawczyni inkwizycji", "Inkwizycja z 31 X 1689"),
        w(92, 1689, "H. Hedvigis Butczyna", "Powódka", "Wyrok z 31 X 1689")
    ]),
    ("Wojciech", "Busiek", "Butek?", "Kraśnik", "Zmarły przedmieszczanin kraśnicki, mąż Jadwigi Buśkowej (wzm. 1689)", [
        w(83, 1689, "niegdyś Wojciech Busiek [Butek?]", "Poprzedni właściciel (zm.)", "Sprzedaż zagrody 13 X 1689")
    ]),
    ("Matyasz", "Wolaczek", "", "Kraśnik", "Rodzony brat Jadwigi Buśkowej asystujący przy sprzedaży zagrody Lubiechowskiej (1689)", [
        w(83, 1689, "H. Mathias Wolaczek Frater germanus", "Asystent / Brat", "Sprzedaż za 150 zł (13 X 1689)"),
        w(84, 1689, "Mathias Wolaczek", "Asystent", "Dublet karty fol. 37v")
    ]),
    ("Anna", "Grymuzyna", "", "Kraśnik", "Żona rajcy Stanisława Grymuzy, współnabywczyni zagrody Lubiechowskiej (1689)", [
        w(83, 1689, "Anna Consors Stanislai Grymuza", "Współnabywczyni", "Kupno zagrody Lubiechowskiej"),
        w(84, 1689, "Anna Consors", "Współnabywczyni", "Dublet karty fol. 37v")
    ]),
    ("Maciej", "Kłoda", "Głowa?", "Kraśnik", "Powód przeciw Janowi Bębikowi o 1 zł 12 gr szkody w życie (1689)", [
        w(85, 1689, "H. Mathias Kłoda [Głowa?]", "Powód", "Sprawa z 14 X 1689")
    ]),
    ("Jan", "Bębik", "", "Kraśnik", "Pozwany przez Macieja Kłodę i Żyda Feliksa (1689)", [
        w(85, 1689, "H. Ioannes Bębik", "Pozwany", "Sprawa z 14 X 1689"),
        w(97, 1689, "H. Ioannes Bębik", "Pozwany", "Sprawa Żyda Feliksa 7 XI 1689")
    ]),
    ("Grzegorz", "Zamoyski", "Krzysztof Zamoyski?", "Kraśnik", "Mieszczanin w sporze z Janem Grymużkiem (1689)", [
        w(85, 1689, "H. Gregorius Zamoyski", "Pozwany", "Sprawa z 14 X 1689"),
        w(86, 1689, "Christophorus Zamoyski", "Wnioskodawca inkwizycji", "Inkwizycja z 17 X 1689"),
        w(87, 1689, "Christophorus Zamoyski", "Pozwany", "Sprawa z 17 X 1689")
    ]),
    ("Tomasz", "Paszkowicz", "Paszkovic?", "Kraśnik", "Ławnik i poręczyciel (fideiussor) w sprawie Grymużka z Zamoyskim (1689)", [
        w(85, 1689, "F. Thomas Paszkowicz", "Poręczyciel (fideiussor)", "Sprawa z 14 X 1689")
    ]),
    ("Jan", "Kudlicki", "", "Kraśnik", "Ksiądz prowizor czynszów Konwentu Kraśnickiego dochodzący zaległych wyderkafów (1689)", [
        w(85, 1689, "Adm. Rndus Ioannes Kudlicki Provisor Censuum Conuentus", "Prowizor czynszów Konwentu", "Sprawy wyderkafowe 14 X 1689")
    ]),
    ("Bartłomiej", "Mrozek", "Mroźny?", "Kraśnik", "Pozwany przez ks. Jana Kudlickiego o 20 zł wyderkafu (1689)", [
        w(85, 1689, "H. Bartholomaeus Mrozek [Mroźny?]", "Pozwany", "Sprawa wyderkafowa 14 X 1689")
    ]),
    ("Grzegorz", "Sadzik", "", "Kraśnik", "Pozwany kontumacyjnie przez ks. Kudlickiego o wyderkaf (1689)", [
        w(85, 1689, "H. Gregorius Sadzik", "Pozwany", "Kontumacja czynszowa 14 X 1689")
    ]),
    ("Adam", "Lis", "", "Kraśnik", "Pozwany kontumacyjnie przez ks. Kudlickiego o wyderkaf (1689)", [
        w(85, 1689, "Adamus Lis", "Pozwany", "Kontumacja czynszowa 14 X 1689")
    ]),
    ("Anna", "Kokowa", "", "Kraśnik", "Pozwana kontumacyjnie przez ks. Kudlickiego o wyderkaf (1689)", [
        w(85, 1689, "Anna Kokowa", "Pozwana", "Kontumacja czynszowa 14 X 1689")
    ]),
    ("Sebastian", "Łopata", "", "Kraśnik", "Powód przeciw Wojciechowi Łaszkiewiczowi o zapis długu (1689)", [
        w(85, 1689, "H. Sebastianus Łopata", "Powód", "Sprawa z 14 X 1689")
    ]),
    ("Wojciech", "Łaszkiewicz", "Łaz?", "Kraśnik", "Pozwany przez Sebastiana Łopatę (1689)", [
        w(85, 1689, "H. Albertus Łaszkiewicz [Łaz?]", "Pozwany", "Sprawa z 14 X 1689")
    ]),
    ("Marcin", "Bakałarczyk", "", "Kraśnik", "Rzemieślnik, świadek bójki Jana Grymużka z Krawczykiem (1689)", [
        w(86, 1689, "H. Martinus Bakałarczyk Rzemieślnik", "Świadek", "Inkwizycja z 17 X 1689")
    ]),
    ("Jan", "Orzechowski", "", "Kraśnik", "Świadek bójki Jana Grymużka u Kaźmierzkowej (1689)", [
        w(86, 1689, "H. Ioannes Orzechowski", "Świadek", "Inkwizycja z 17 X 1689")
    ]),
    ("Maryna", "Piszczkowa", "Pasiecka?", "Kraśnik", "Żona Jana Piszczka, świadek na rzecz Krzysztofa Zamoyskiego (1689)", [
        w(86, 1689, "H. Maryna H. Ioannis Piszczek [Pasiecka?]", "Świadek", "Inkwizycja z 17 X 1689")
    ]),
    ("Barbara", "Kępianka", "", "Kraśnik", "Świadek na rzecz Jadwigi Buśkowej/Butczyny (1689)", [
        w(87, 1689, "H. Barbara Kępianka", "Świadek", "Inkwizycja z 17 X 1689")
    ]),
    ("Wojciech", "Grymek", "", "Kraśnik", "Pozwany przez Tomasza Bębika o odmówienie dekretu (1689)", [
        w(87, 1689, "H. Grymek", "Pozwany", "Sprawa z 17 X 1689")
    ]),
    ("Andrzej", "Woszczapyński", "", "Kraśnik", "Współpozwany z Wojciechem Grymkiem przez Tomasza Bębika (1689)", [
        w(87, 1689, "Woszczapyński", "Pozwany", "Sprawa z 17 X 1689")
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Ławnik dochodzący 18 zł długu od Agnieszki Skarbeckiej (1689)", [
        w(87, 1689, "Famatus Stanislaus Solecki", "Powód (ławnik)", "Sprawa z 17 X 1689")
    ]),
    ("Agnieszka", "Skarbecka", "Skarbnikowa?", "Kraśnik", "Pozwana przez Stanisława Soleckiego o 18 zł długu oraz przez Michała Piotrowskiego (1689)", [
        w(87, 1689, "H. Agnes Skarbecka [Skarbnikowa?]", "Pozwana", "Sprawa z 17 X 1689"),
        w(99, 1689, "H. Agnes Skarbecka", "Pozwana", "Sprawa z 14 XI 1689")
    ]),
    ("Tomasz", "Ropczyk", "Róbczyk?", "Kraśnik", "Świadek w sprawie pożaru stajni z instancji Siennickiego (1689)", [
        w(88, 1689, "H. Thomas Ropczyk [Róbczyk?]", "Świadek", "Inkwizycja z 21 X 1689")
    ]),
    ("Jan", "Siennicki", "Siewnicki?", "Kraśnik", "Wnioskodawca inkwizycji o pożarze stajni po jarmarku w Urzędowie (1689)", [
        w(88, 1689, "H. Siennicki", "Wnioskodawca inkwizycji", "Inkwizycja z 21 X 1689")
    ]),
    ("Wojciech", "Skatka", "Słomka?", "Kraśnik", "Mieszczanin w sporze i bójce z Tomaszem Bębikiem w gospodzie na Podlesiu (1689)", [
        w(88, 1689, "H. Albertus Skatka [Słomka?]", "Powód", "Sprawa z 21 X 1689"),
        w(89, 1689, "Skatka", "Strona bójki", "Inkwizycja Bębika"),
        w(90, 1689, "H. Albertus Skatka", "Powód", "Sprawa z 26 X 1689"),
        w(91, 1689, "Skatka", "Strona bójki", "Inkwizycja z 31 X 1689"),
        w(92, 1689, "H. Albertus Skatka", "Pozwany (kontumacja)", "Kontumacja z 31 X 1689")
    ]),
    ("Wawrzyniec", "Kraśnicki", "", "Kraśnik", "Ksiądz zeznający jako świadek w sprawie bójki Tomasza Bębika ze Skatką (1689)", [
        w(88, 1689, "Rndus Laurentius [Kraśnicki?]", "Świadek (duchowny)", "Inkwizycja Bębika 21 X 1689")
    ]),
    ("[N.N.]", "Kałanka", "Kałaczyńska?", "Kraśnik", "Pozwana przez Jadwigę Buśkową/Butczynę o zniewagę słowną (1689)", [
        w(89, 1689, "H. Kałanka [Kałaczyńska?]", "Pozwana", "Sprawa z X 1689"),
        w(90, 1689, "H. Kałanka", "Pozwana", "Sprawa z 26 X 1689"),
        w(91, 1689, "Kałanka", "Pozwana", "Inkwizycja z 31 X 1689"),
        w(92, 1689, "H. Kałanka", "Skazana (przeprosiny)", "Wyrok z 31 X 1689")
    ]),
    ("Wawrzyniec", "Tokarczyk", "", "Kraśnik", "Powód przeciw Maciejowi Zbawielowi o 44 zł za konia (1689)", [
        w(89, 1689, "H. Laurentius Tokarczyk", "Powód", "Sprawa z X 1689"),
        w(90, 1689, "H. Laurentius [Tokarczyk]", "Powód", "Wyrok z 26 X 1689")
    ]),
    ("Maciej", "Zbawiel", "Zbawiciel?", "Kraśnik", "Pozwany przez Wawrzyńca Tokarczyka o 44 zł za konia (1689)", [
        w(89, 1689, "Mathias Zbawiel [Zbawiciel?]", "Pozwany", "Sprawa z X 1689"),
        w(90, 1689, "Mathias Zbawiel", "Pozwany", "Wyrok z 26 X 1689")
    ]),
    ("Wojciech", "Kudrelik", "Kudrel?", "Kraśnik", "Mieszczanin pozwany kontumacyjnie z instancji Żyda Ryzyka i w sporze z Mużykiem (1689)", [
        w(89, 1689, "H. Albertus Kudrelik [Kudrel?]", "Pozwany", "Kontumacja z 26 X 1689"),
        w(93, 1689, "Albertus Kudrelik", "Pozwany", "Sprawa Mużyka 31 X 1689"),
        w(95, 1689, "H. Albertus Kudrelik", "Pozwany", "Kontumacja z 2 XI 1689")
    ]),
    ("[N.N.]", "Ryzyk", "Ryzko?", "Kraśnik", "Żyd kraśnicki dochodzący długów od Wojciecha Kudrelika i Sebastiana Dudkowicza (1689)", [
        w(89, 1689, "Infidelis Ryzyk [Ryzko?]", "Powód", "Kontumacja z 26 X 1689"),
        w(90, 1689, "Infidelis Ryzyk", "Powód", "Kontumacja Dudkowicza"),
        w(95, 1689, "Infidelis Ryzyk", "Powód", "Kontumacja Kudrelika 2 XI 1689")
    ]),
    ("Sebastian", "Dudkowicz", "Dudek?", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Ryzyka (1689)", [
        w(90, 1689, "H. Sebastianus Dudkowicz", "Pozwany", "Kontumacja z 26 X 1689")
    ]),
    ("Wojciech", "Biegaj", "Biegay", "Kraśnik", "Świadek bójki przy miodzie w gospodzie na rzecz Tomasza Bębika (1689)", [
        w(91, 1689, "H. Albertus Biegay", "Świadek", "Inkwizycja z 31 X 1689")
    ]),
    ("Jan", "Smoczek", "", "Kraśnik", "Powód przeciw Janowi Wójcikowi o dwie gęsi oraz przeciw Tomaszowi Bębikowi i Janowi Wardędze (1689)", [
        w(92, 1689, "H. Ioannes Smoczek", "Powód", "Wyrok z 31 X 1689"),
        w(97, 1689, "H. Ioannes Smoczek", "Powód", "Sprawa z 7 XI 1689")
    ]),
    ("Jan", "Wójcik", "", "Kraśnik", "Pozwany przez Jana Smoczka o dwie gęsi (1689)", [
        w(92, 1689, "H. Ioannes Wójcik", "Pozwany", "Wyrok z 31 X 1689")
    ]),
    ("[N.N.]", "Mużyk", "Myzyk?", "Kraśnik", "Powód przeciw Wojciechowi Kudrelikowi o 15 gr długu (1689)", [
        w(93, 1689, "Mużyk [Myzyk?]", "Powód", "Sprawa z 31 X 1689")
    ]),
    ("Piotr", "Łakowski", "", "Batorz", "Pracowity ze wsi Batorza pobity na gościńcu przez Józefa Kasika i Bartka Chłopka (1689)", [
        w(93, 1689, "H. Petrus Łakowski de Batorz", "Poszkodowany", "Obdukcja z 31 X 1689")
    ]),
    ("Józef", "Kasik", "Krzik?", "Batorz / Kraśnik", "Obwiniony wraz z Bartkiem Chłopkiem o pobicie Piotra Łakowskiego (1689)", [
        w(93, 1689, "Józef Kasik [Krzik?]", "Obwiniony", "Obdukcja z 31 X 1689")
    ]),
    ("Bartek", "Chłopek", "", "Batorz / Kraśnik", "Obwiniony o pobicie Piotra Łakowskiego na gościńcu (1689)", [
        w(93, 1689, "Bartek Chłopek", "Obwiniony", "Obdukcja z 31 X 1689")
    ]),
    ("Paweł", "Kłociński", "Kłoczewski?", "Kraśnik", "Składający przysięgę na krucyfiks przeciw Żydowi Lejbie na 23 zł (1689)", [
        w(93, 1689, "H. Paulus Kłociński [Kłoczewski?]", "Przysięgający", "Przysięga z 31 X 1689")
    ]),
    ("[N.N.]", "Lejba", "Leyba, Trefa?", "Kraśnik", "Żyd obecny przy przysiędze Pawła Kłocińskiego na 23 zł (1689)", [
        w(93, 1689, "Żyd [Lejba / Trefa?]", "Strona przysięgi", "Przysięga z 31 X 1689")
    ]),
    ("[N.N.]", "Joachym", "", "Kraśnik", "Żyd kraśnicki pozywający Michała Piotrowskiego o 17 zł z targu (1689)", [
        w(94, 1689, "Infidelis Joachym", "Powód", "Sprawa z 31 X 1689")
    ]),
    ("Michał", "Piotrowski", "Piotrowczyk?", "Kraśnik", "Pozwany przez Żyda Joachyma o 17 zł oraz powód przeciw Agnieszce Skarbeckiej (1689)", [
        w(94, 1689, "Michael Piotrowski", "Pozwany", "Sprawa z 31 X 1689"),
        w(99, 1689, "H. Michael Piotrowski", "Powód", "Sprawa z 14 XI 1689")
    ]),
    ("Tomasz", "Starobrat", "", "Kraśnik", "Syn pozwany kontumacyjnie z instancji Zofii Butczyny (1689)", [
        w(94, 1689, "H. Thomas Starobrat Filius", "Pozwany", "Kontumacja z 31 X 1689")
    ]),
    ("Zofia", "Butczyna", "", "Kraśnik", "Powódka w kontumacji przeciw Tomaszowi Starobratowi (1689)", [
        w(94, 1689, "H. Zophia Butczyna", "Powódka", "Kontumacja z 31 X 1689")
    ]),
    ("Moszek", "Jakubowicz", "", "Kraśnik", "Żyd zeznający jako świadek na rzecz Jana Puchatka (1689)", [
        w(94, 1689, "Infidelis Moszko Jakubowicz", "Świadek", "Inkwizycja z 31 X 1689")
    ]),
    ("Wolf", "Sobolek", "", "Kraśnik", "Żyd zeznający jako świadek na rzecz Jana Puchatka (1689)", [
        w(94, 1689, "Infidelis Wolf Sobolek", "Świadek", "Inkwizycja z 31 X 1689")
    ]),
    ("Jan", "Puchatek", "Puchacz?", "Kraśnik", "Wnioskodawca inkwizycji o awanturę przy wypędzaniu bydła z obory (1689)", [
        w(94, 1689, "H. Ioannes Puchatek [Puchacz?]", "Wnioskodawca inkwizycji", "Inkwizycja z 31 X 1689")
    ]),
    ("Zofia", "Pietruszkowa", "", "Kraśnik", "Wdowa po Marcinie Pietruszce pobita pod lewym okiem przez Żydówkę Chaję (1689)", [
        w(95, 1689, "H. Zophia olim Martini Pietruszka Consors", "Poszkodowana (wdowa)", "Obdukcja z 2 XI 1689")
    ]),
    ("[N.N.]", "Chaja", "", "Kraśnik", "Żydówka obwiniona o zranienie wdowy Zofii Pietruszkowej (1689)", [
        w(95, 1689, "Żydówka Chaja", "Obwiniona", "Obdukcja z 2 XI 1689")
    ]),
    ("Abraham", "Jakubowicz", "", "Kraśnik", "Żyd kraśnicki skarżący Mojżesza złotnika o pobicie w domu (1689)", [
        w(95, 1689, "Infidelis Abraham Jakubowicz", "Powód", "Skarga z 2 XI 1689")
    ]),
    ("[N.N.]", "Mojżesz", "", "Kraśnik", "Żyd złotnik pozwany przez Abrahama Jakubowicza o pobicie (1689)", [
        w(95, 1689, "Infidelis Mojżesz Złotnik", "Pozwany", "Skarga z 2 XI 1689")
    ]),
    ("Jakub", "Soból", "", "Kraśnik", "Powód przeciw Maciejowi Młynarczykowi o koszty pogrzebowe (1689)", [
        w(95, 1689, "H. Iacobus Soból", "Powód", "Wyrok z 2 XI 1689")
    ]),
    ("Maciej", "Młynarczyk", "", "Kraśnik", "Pozwany przez Jakuba Sobóla o koszty pogrzebowe (1689)", [
        w(95, 1689, "H. Mathias Młynarczyk", "Pozwany", "Wyrok z 2 XI 1689")
    ]),
    ("Marcin", "Kiermaszek", "Kiermasz?", "Kraśnik", "Powód przeciw Janowi Nowaczkowi o oddanie wołów i rozliczenie po matce (1689)", [
        w(96, 1689, "H. Martinus Kiermaszek [Kiermasz?]", "Powód", "Sprawa z 2 XI 1689")
    ]),
    ("Jan", "Nowaczek", "", "Kraśnik", "Pozwany przez Marcina Kiermaszka o woły (1689)", [
        w(96, 1689, "H. Ioannes Nowaczek", "Pozwany", "Sprawa z 2 XI 1689")
    ]),
    ("Józef", "Bębik", "", "Kraśnik", "Powód przeciw Jackowi Maziarzowi i Pawłowi Kłopotowi o zabrane pieniądze (1689)", [
        w(96, 1689, "H. Iosephus Bębik", "Powód", "Sprawa z 2 XI 1689")
    ]),
    ("Jacek", "Maziarz", "Małysz?", "Kraśnik", "Pozwany przez Józefa Bębika o zabrane pieniądze (1689)", [
        w(96, 1689, "H. Hiacinthus Maziarz", "Pozwany", "Sprawa z 2 XI 1689")
    ]),
    ("Paweł", "Kłopot", "", "Kraśnik", "Współpozwany z Jackiem Maziarzem przez Józefa Bębika (1689)", [
        w(96, 1689, "Paulus Kłopot", "Pozwany", "Sprawa z 2 XI 1689")
    ]),
    ("Maryna", "Kępkowa", "", "Kraśnik", "Żona Macieja Kępki dochodząca sukcesji po Jadwidze Kępiance (1689)", [
        w(96, 1689, "Maryna Consors Mathiae Kępka", "Współpowódka", "Sprawa z 2 XI 1689")
    ]),
    ("Jadwiga", "Kępianka", "", "Kraśnik", "Zmarła pierwsza żona Adama Pezyka (wzm. 1689)", [
        w(96, 1689, "olim Hedvigis Kępianka", "Spadkodawczyni (zm.)", "Sprawa spadkowa z 2 XI 1689")
    ]),
    ("Anna", "Pezykówna", "", "Kraśnik", "Wdowa, córka Adama Pezyka i Jadwigi Kępianki, zrzekająca się spadku na rzecz Macieja Kępki (1689)", [
        w(96, 1689, "Vidua Anna filia Adami Pezyk & olim Hedvigis Kępianka", "Zrzekająca się spadku", "Zapis z 2 XI 1689")
    ]),
    ("Jan", "Malowski", "Makowski?", "Kraśnik", "Powód przeciw Jakubowi Wardędze o 9 zł długu (1689)", [
        w(97, 1689, "H. Ioannes Malowski [Makowski?]", "Powód", "Sprawa z 7 XI 1689"),
        w(99, 1689, "H. Ioannes Malowski", "Powód", "Wyrok z 14 XI 1689")
    ]),
    ("Jakub", "Wardęga", "", "Kraśnik", "Pozwany przez Jana Malowskiego o 9 zł długu (1689)", [
        w(97, 1689, "H. Iacobus Wardęga", "Pozwany", "Sprawa z 7 XI 1689"),
        w(99, 1689, "H. Iacobus Wardęga", "Pozwany (skazany)", "Wyrok z 14 XI 1689")
    ]),
    ("Regina", "Dąbrowska", "Dymowska?", "Kraśnik", "Wdowa po Tomaszu Dymowskim i Janie Klince udzielająca plenipotencji ławnikowi Stanisławowi Blachemu (1689)", [
        w(97, 1689, "Wdowa Regina [Dąbrowska / Dymowska?]", "Mocodawczyni", "Plenipotencja z 7 XI 1689")
    ]),
    ("Tomasz", "Dymowski", "", "Kraśnik", "Zmarły pierwszy mąż wdowy Reginy Dąbrowskiej (wzm. 1689)", [
        w(97, 1689, "niegdyś sławetny Tomasz Dymowski", "1. mąż (zm.)", "Plenipotencja z 7 XI 1689")
    ]),
    ("Jan", "Klinka", "", "Kraśnik", "Zmarły drugi mąż wdowy Reginy Dąbrowskiej (wzm. 1689)", [
        w(97, 1689, "niegdyś Jan Klinka", "2. mąż (zm.)", "Plenipotencja z 7 XI 1689")
    ]),
    ("Stanisław", "Blachy", "Błachy?", "Kraśnik", "Ławnik i plenipotent wdowy Reginy Dąbrowskiej do odebrania 18 zł długu (1689)", [
        w(97, 1689, "Sławetny Stanisław Blachy [Błachy?] Ławnik", "Plenipotent (ławnik)", "Plenipotencja z 7 XI 1689")
    ]),
    ("Agnieszka", "Karbcowa", "Karbowska?", "Kraśnik", "Dłużniczka 18 zł wobec wdowy Reginy Dąbrowskiej (1689)", [
        w(97, 1689, "Agnieszka Karbcowa [Karbowska?]", "Dłużniczka", "Plenipotencja z 7 XI 1689")
    ]),
    ("Jan", "Wardęga", "", "Kraśnik", "Współpozwany z Tomaszem Bębikiem przez Jana Smoczka (1689)", [
        w(97, 1689, "Ioannes Wardęga", "Pozwany", "Sprawa z 7 XI 1689")
    ]),
    ("[N.N.]", "Feliks", "", "Kraśnik", "Żyd pozywający Jana Bębika o napaść nocną i wybicie okien kamieniami (1689)", [
        w(97, 1689, "Infidelis Felix", "Powód", "Sprawa z 7 XI 1689")
    ]),
    ("Stanisław", "Latas", "", "Wilkołaz", "Mieszkaniec Wilkołaza dochodzący 285 zł skradzionych ze skrzyni od byłego parobka Jana Sernika (1689)", [
        w(98, 1689, "Laboriosus Stanislaus Latas de Villa Wilkołaz", "Powód", "Proces kryminalny 7 XI 1689")
    ]),
    ("Jan", "Sernik", "Serwinek?", "Wilkołaz", "Były parobek z Wilkołaza oskarżony o kradzież 285 zł ze skrzyni i dopuszczony do przysięgi oczyszczającej (1689)", [
        w(98, 1689, "Ioannes Sernik [Serwinek?] Famulus de Villa Wilkołaz", "Oskarżony", "Proces kryminalny 7 XI 1689")
    ]),
    ("Stanisław Kazimierz", "Baranowski", "", "Wilkołaz", "Administrator dóbr wilkołaskich przekazujący sprawę kradzieży 285 zł do sądu w Kraśniku (1689)", [
        w(98, 1689, "Imć Pan Stanisław Kazimierz Baranowski Administrator Dóbr Wilkołaskich", "Administrator dóbr (remissa)", "Proces kryminalny 7 XI 1689")
    ]),
    ("Wojciech", "Kuleczka", "Kulka?", "Kraśnik", "Pozwany przez Żyda Abraama o 3 zł i 1 zł 10 gr (1689)", [
        w(99, 1689, "H. Albertus Kuleczka [Kulka?]", "Pozwany", "Kontumacja z 14 XI 1689"),
        w(100, 1689, "H. Albertus Kuleczka", "Pozwany", "Sprawa z 18 XI 1689")
    ]),
    ("[N.N.]", "Abraam", "", "Kraśnik", "Żyd dochodzący należności od Wojciecha Kuleczki (1689)", [
        w(99, 1689, "Infidelis Abraam", "Powód", "Kontumacja z 14 XI 1689"),
        w(100, 1689, "Infidelis Abraam", "Powód", "Sprawa z 18 XI 1689")
    ]),
    ("Paweł", "Banaszek", "", "Kraśnik", "Pozwany kontumacyjnie z instancji Morawskiego (1689)", [
        w(99, 1689, "H. Paulus Banaszek", "Pozwany", "Kontumacja z 14 XI 1689")
    ]),
    ("Maryna", "Krzcińska", "Kraszyńska?", "Kraśnik", "Wdowa po śp. Tomaszu Kraszyńskim protestująca o pobicie na progu domu (1689)", [
        w(100, 1689, "H. Maryna Krzcińska [Kraszyńska?]", "Protestantka (wdowa)", "Protestacja z 16 XI 1689")
    ]),
    ("Tomasz", "Kraszyński", "", "Kraśnik", "Zmarły mąż Maryny Krzcińskiej (wzm. 1689)", [
        w(100, 1689, "śp. Tomasz Kraszyński", "Mąż (zm.)", "Protestacja z 16 XI 1689")
    ]),
    ("Piotr", "Kępa", "Kępka?", "Kraśnik", "Ojciec terminującego ucznia dochodzący 18 zł od majstra Jana Szymanowicza (1689)", [
        w(100, 1689, "H. Petrus Kępka nomine Filii sui", "Powód", "Sprawa z 18 XI 1689")
    ]),
    ("Jan", "Szymanowicz", "", "Kraśnik", "Majster rzemieślniczy skazany na zwrot 18 zł za naukę syna Piotra Kępki (1689)", [
        w(100, 1689, "F. Ioannes Szymanowicz", "Pozwany (majster)", "Wyrok z 18 XI 1689")
    ]),
    ("Franciszek", "Sitarski", "", "Kraśnik", "Rajca kraśnicki (CRC) pozywający Jakuba Młynarczyka o zniewagę słowną (1689)", [
        w(100, 1689, "H. Franciscus Sitarski C. R. C.", "Powód (rajca)", "Sprawa z 18 XI 1689")
    ]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Pozwany przez rajcę Franciszka Sitarskiego o zniewagę (1689)", [
        w(100, 1689, "Iacobus Młynarczyk", "Pozwany", "Sprawa z 18 XI 1689")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part4.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j25_part4.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
