import csv
import json

with open("gen_data_j25_part4.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1689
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
    ("Jan", "Knotek", "", "Kraśnik", "Mieszczanin kraśnicki pozywający o spasienie siana i długi (1689)", [
        w(101, 1689, "H. Joannes Knotek", "Powód", "Sprawa o spasienie kopy siana przeciw Kłodzie i Jagiełkowi"),
        w(102, 1689, "H. Joannes Knotek", "Powód", "Instancja o kontumację Jana Sado"),
        w(104, 1689, "H. Joannes Knotek", "Powód", "Odroczenie sprawy z Kłodą i Jagiełkiem"),
        w(110, 1689, "H. Joannes Knotek", "Pozwany", "Sprawa z Andrzejem Tworkiem o obligację"),
    ]),
    ("Jan", "Kłoda", "", "Kraśnik", "Pozwany o spasienie kopy siana (1689)", [
        w(101, 1689, "H. Joannes Kłoda", "Pozwany", "Sprawa z Janem Knotkiem"),
        w(104, 1689, "H. Joannes Kłoda", "Pozwany", "Odroczenie sprawy z Janem Knotkiem"),
    ]),
    ("Tomasz", "Jagiełek", "", "Kraśnik", "Pozwany o spasienie kopy siana (1689)", [
        w(101, 1689, "H. Thomas Jagiełek", "Pozwany", "Sprawa z Janem Knotkiem"),
        w(104, 1689, "H. Thomas Jagiełek", "Pozwany", "Odroczenie sprawy z Janem Knotkiem"),
    ]),
    ("Jan", "Tkaczyk", "Tkacz", "Kraśnik", "Mieszczanin kraśnicki w sporze o świnię oraz bójkę na weselu (1689–1690)", [
        w(101, 1689, "H. Joannes Tkaczyk", "Powód", "Sprawa przeciw Stanisławowi Bakalarczykowi"),
        w(103, 1689, "H. Joannes Tkaczyk", "Pozwany", "Sprawa z Bakalarczykiem o świnię"),
        w(104, 1689, "H. Joannes Tkaczyk", "Strona", "Zeznania świadków na instancję Tkaczyka"),
        w(105, 1689, "H. Joannes Tkaczyk", "Powód", "Odroczenie sprawy z Bakalarczykiem"),
        w(107, 1689, "H. Joannes Tkaczyk", "Pozwany", "Wyrok w sprawie o świnię"),
        w(108, 1689, "H. Joannes Tkaczyk", "Pozwany", "Wykonanie przysięgi z bratem"),
        w(113, 1689, "Joannes Tkaczyk", "Pozwany", "Nagłówek sprawy z Szymonem Madejczykiem"),
        w(117, 1690, "H. Joannes Tkacz", "Pozwany (areszt)", "Uwięziony z instancji Macieja Rymarczyka"),
        w(120, 1690, "H. Joannes Tkacz", "Powód / Strona", "Proces i zeznania o bójce na weselu Siwca"),
        w(121, 1690, "Jan Tkacz", "Strona", "Zeznanie Andrzeja Jesionka"),
        w(122, 1690, "H. Joannes Tkaczyk", "Świadek", "Zeznanie na instancję Rymarczyka"),
        w(123, 1690, "Joannes Tkacz", "Strona ugody", "Dobrowolna ugoda z Maciejem Rymarczykiem"),
    ]),
    ("Stanisław", "Bakalarczyk", "", "Kraśnik", "Mieszczanin kraśnicki w sporze z Janem Tkaczykiem o świnię (1689)", [
        w(101, 1689, "H. Stanislaus Bakalarczyk", "Pozwany", "Sprawa z Janem Tkaczykiem"),
        w(103, 1689, "H. Stanislaus Bakalarczyk", "Powód", "Skarga o zginioną świnię"),
        w(104, 1689, "H. Stanislaus Bakalarczyk", "Strona", "Zeznania świadków"),
        w(105, 1689, "H. Stanislaus Bakalarczyk", "Pozwany", "Odroczenie sprawy"),
        w(107, 1689, "H. Stanislaus Bakalarczyk", "Powód", "Wyrok w sprawie o świnię"),
        w(108, 1689, "Stanislaus Bakalarczyk", "Powód", "Przysięga Tkaczyka"),
    ]),
    ("Jan", "Baranowicz", "", "Kraśnik", "Mieszczanin pozywający Wojciecha Jarząbka o spasienie siana (1689)", [
        w(101, 1689, "Fam. Joannes Baranowicz", "Powód", "Sprawa z 18 XI 1689"),
    ]),
    ("Wojciech", "Jarząbek", "", "Kraśnik", "Pozwany przez Jana Baranowicza o spasienie siana (1689)", [
        w(101, 1689, "H. Albertus Jarząbek", "Pozwany", "Sprawa z 18 XI 1689"),
    ]),
    ("Maryna", "Skarbniczka", "Skarbnikowa?", "Kraśnik", "Mieszczanka w sporze z Anną Drągową o zniewagę słowną (1689)", [
        w(101, 1689, "H. Marinna Skarbniczka", "Powódka", "Sprawa z 18 XI 1689"),
    ]),
    ("Anna", "Drągowa", "Drąg", "Kraśnik", "Pozwana przez Marynę Skarbniczkę o zniewagę (1689)", [
        w(101, 1689, "H. Anna Drągowa", "Pozwana", "Sprawa z 18 XI 1689"),
    ]),
    ("Maciej", "Łyspiak", "Łyspik?", "Kraśnik", "Mieszczanin w sporze z Tomaszem Bębikiem (1689)", [
        w(102, 1689, "H. Matthias Łyspiak", "Powód", "Odroczenie sprawy"),
    ]),
    ("Tomasz", "Bębik", "", "Kraśnik", "Mieszczanin kraśnicki (1689–1690)", [
        w(102, 1689, "H. Thomas Bębik", "Pozwany", "Sprawa z Maciejem Łyspiakiem"),
        w(117, 1690, "H. Thomas Bębik", "Powód", "Sprawa przeciw Andrzejowi Dankowi o dług"),
    ]),
    ("Wawrzyniec", "Łukaszów", "Łukasik?", "Kraśnik", "Powód przeciw Stanisławowi Derakowi o szkodę (1689)", [
        w(102, 1689, "H. Laurentius Łukaszów", "Powód", "Sprawa z 18 XI 1689"),
    ]),
    ("Stanisław", "Derak", "", "Kraśnik", "Pozwany przez Wawrzyńca Łukaszowa (1689)", [
        w(102, 1689, "H. Stanislaus Derak", "Pozwany", "Sprawa z 18 XI 1689"),
    ]),
    ("Jan", "Sado", "", "Kraśnik", "Mieszczanin skazany zaocznie z instancji Jana Knotka (1689)", [
        w(102, 1689, "H. Joannes Sado", "Skazany zaocznie", "Kontumacja z 18 XI 1689"),
    ]),
    ("Jan", "Serminek", "Serwinek?", "Wilkołaz", "Parobek z Wilkołaza składający relacje pilności w sprawie z Latasem (1689)", [
        w(102, 1689, "Lab. Joannes Serminek", "Składający relację pilności", "Diligentia z 18 XI 1689"),
        w(103, 1689, "Joannes Serminek", "Strona", "Dokończenie relacji pilności"),
        w(106, 1689, "Lab. Joannes Serminek", "Składający relację pilności", "Diligentia z 5 XII 1689"),
    ]),
    ("Stanisław", "Latas", "", "Wilkołaz", "Gospodarz z Wilkołaza w sporze z Janem Serminkiem (1689)", [
        w(102, 1689, "Stanislaus Latas", "Pozwany", "Niestawiennictwo przy przysiędze Serminka"),
        w(106, 1689, "Lab. Stanislaus Latas", "Strona", "Relacja pilności z 5 XII 1689"),
    ]),
    ("Maciej", "Sawarz", "", "Wilkołaz", "Świadek z Wilkołaza przy pilności Jana Serminka (1689)", [
        w(102, 1689, "Maciej Sawarz", "Świadek", "Obecny przy przysiędze w Wilkołazie"),
    ]),
    ("Jakub", "Serwinek", "", "Wilkołaz", "Świadek z Wilkołaza przy pilności Jana Serminka (1689)", [
        w(102, 1689, "Jakub Serwinek", "Świadek", "Obecny przy przysiędze w Wilkołazie"),
    ]),
    ("Stanisław", "Serwinek", "", "Wilkołaz", "Świadek z Wilkołaza przy pilności Jana Serminka (1689)", [
        w(102, 1689, "Stanisław Serwinek", "Świadek", "Obecny przy przysiędze w Wilkołazie"),
    ]),
    ("Jan", "Karabał", "Karaban?", "Wilkołaz", "Świadek z Wilkołaza przy pilności Jana Serminka (1689)", [
        w(102, 1689, "Jan Karabał", "Świadek", "Obecny przy przysiędze w Wilkołazie"),
    ]),
    ("Jakub", "Wardęga", "", "Kraśnik", "Mieszczanin dochodzący 4 zł od Jana Oksiowskiego (1689)", [
        w(103, 1689, "H. Jacobus Wardęga", "Powód", "Sprawa i wykonanie przysięgi na 4 zł"),
    ]),
    ("Jan", "Oksiowski", "Okszewski?", "Kraśnik", "Pozwany przez Jakuba Wardęgę o 4 zł długu (1689)", [
        w(103, 1689, "H. Joannes Oksiowski", "Pozwany", "Sprawa z 23–28 XI 1689"),
    ]),
    ("Beata", "Nowaczka", "Nowaczek", "Kraśnik", "Sąsiadka wzmiankowana w sporze o świnię (1689)", [
        w(103, 1689, "Beata Nowaczka", "Osoba wzmiankowana", "Sprawa Bakalarczyka z Tkaczykiem"),
    ]),
    ("Szymon", "Urząd", "Urzędzik?", "Kraśnik", "Świadek zeznający na instancję Jana Tkaczyka o psie Madejczyka (1689)", [
        w(104, 1689, "H. Simon Urząd", "Świadek", "Zeznanie z 28 XI 1689"),
    ]),
    ("Paweł", "Nowaczek", "", "Kraśnik", "Świadek w sprawie Tkaczyka z Bakalarczykiem (1689)", [
        w(104, 1689, "H. Paulus Nowaczek", "Świadek", "Zeznanie z 28 XI 1689"),
    ]),
    ("Jan", "Jasionek", "Jesionek", "Kraśnik", "Mieszczanin w sporach z Dąbcową, Sławnikową i Pławikową (1689)", [
        w(104, 1689, "H. Joannes Jasionek", "Powód / Pozwany", "Spory z Dąbcową i Sławnikową"),
        w(106, 1689, "H. Joannes Jasionek", "Pozwany", "Sprawa z Pławikową"),
        w(113, 1689, "H. Joannes Jasionek", "Powód", "Sprawa przeciw Zuzannie Dąbcowej i synowi Jakubowi"),
    ]),
    ("Zuzanna", "Dąbcowa", "Dąbec", "Kraśnik", "Mieszczanka pozwana przez Jana Jasionka (1689)", [
        w(104, 1689, "H. Dąbcowa", "Pozwana", "Sprawa z Janem Jasionkiem"),
        w(113, 1689, "H. Susanna Dąbcowa", "Pozwana", "Sprawa z Jasionkiem z synem Jakubem"),
    ]),
    ("Jakub", "Dąbec", "Dąbcowa", "Kraśnik", "Syn Zuzanny Dąbcowej pozwany przez Jana Jasionka (1689)", [
        w(113, 1689, "Jacobus Filius Dąbcowej", "Pozwany", "Sprawa z Janem Jasionkiem"),
    ]),
    ("Katarzyna", "Sławnikowa", "Słomnikowa?", "Kraśnik", "Powódka przeciw Janowi Jasionkowi o obmowę i pobicie (1689)", [
        w(104, 1689, "H. Catharina Sławnikowa", "Powódka", "Sprawa z 28 XI 1689"),
    ]),
    ("Joachym", "(Żyd)", "", "Kraśnik", "Żyd kraśnicki pozywający Tomasza Starobrata (1689)", [
        w(104, 1689, "Infid. Joachym Hebraeus", "Powód", "Skarga przeciw Tomaszowi Starobratowi"),
        w(105, 1689, "Infid. Joachym Judaeus", "Powód", "Wyrok zaoczny z 2 XII 1689"),
    ]),
    ("Tomasz", "Starobrat", "", "Kraśnik", "Pozwany przez Żyda Joachyma (1689)", [
        w(104, 1689, "H. Thomas Starobrat", "Pozwany", "Sprawa z Żydem Joachymem"),
        w(105, 1689, "Thomas Starobrat", "Pozwany", "Wyrok zaoczny z 2 XII 1689"),
    ]),
    ("Bartłomiej", "Wilczek", "", "Głębocznica", "Pracowity młynarz z Głębocznicy zgłaszający obdukcję ran syna Józefa (1689)", [
        w(105, 1689, "Lab. Bartłomiej Wilczek", "Ojciec poszkodowanego (młynarz)", "Obdukcja z 30 XI 1689"),
    ]),
    ("Józef", "Wilczek", "", "Głębocznica", "Małoletni syn młynarza Bartłomieja Wilczka pobity na drodze (1689)", [
        w(105, 1689, "Józef Wilczek Małoletni", "Poszkodowany", "Obdukcja ran z 30 XI 1689"),
    ]),
    ("Adam", "Soból", "", "Kraśnik", "Ławnik przysięgły kraśnicki dokonujący obdukcji ran (1689)", [
        w(105, 1689, "Adam Soból", "Ławnik (obdukcja)", "Obdukcja ran Józefa Wilczka"),
    ]),
    ("Jan", "Szymanowczyk", "", "Kraśnik", "Powód przeciw Janowi Grottowi o 2 zł 10 gr (1689)", [
        w(106, 1689, "H. Joannes Szymanowczyk", "Powód", "Sprawa z 2 XII 1689"),
    ]),
    ("Jan", "Grott", "Grot", "Kraśnik", "Pozwany przez Jana Szymanowczyka o 2 zł 10 gr (1689)", [
        w(106, 1689, "H. Joannes Grott", "Pozwany", "Sprawa z 2 XII 1689"),
    ]),
    ("Stefan", "Mroźny", "Mrocha?", "Kraśnik", "Pozwany przez Prowizorów Szpitala Św. Ducha o zaległe czynsze (1689)", [
        w(106, 1689, "H. Stephanus Mroźny", "Pozwany", "Sprawa o dług szpitalny 15 zł i 3 zł 15 gr"),
    ]),
    ("Stanisław", "Mroźny", "Mrocha?", "Kraśnik", "Nieboszczyk wzmiankowany w procesie o zaległe czynsze Szpitala Św. Ducha (1689)", [
        w(106, 1689, "H. Stanislaus Mroźny", "Zmarły dłużnik", "Dług wobec Szpitala Św. Ducha"),
    ]),
    ("Sebastian", "Żyto", "Żyta", "Kraśnik", "Mieszczanin kraśnicki w sprawie bójki przed chałupą Młynarza (1689)", [
        w(107, 1689, "Sobestianus Żyta", "Strona", "Zeznania świadków z 5 XII 1689"),
    ]),
    ("Jan", "Świętek", "", "Kraśnik", "Świadek zeznający na instancję Łukasza Dudka / Żyty (1689)", [
        w(107, 1689, "H. Joannes Świętek", "Świadek", "Zeznanie z 5 XII 1689"),
    ]),
    ("Łukasz", "Dudek", "", "Kraśnik", "Strona w sprawie bójki z Janem Żytą (1689)", [
        w(107, 1689, "H. Lucas Dudek", "Strona", "Sprawa z 5 XII 1689"),
    ]),
    ("Jan", "Żyto", "Żyta", "Kraśnik", "Uczestnik bójki przed chałupą Młynarza (1689)", [
        w(107, 1689, "Jan Żyto", "Sprawca / Strona", "Zeznanie Jakuba Kmiecia"),
    ]),
    ("Maciej", "Lutyk", "Luty?", "Kraśnik", "Świadek w sprawie Sebastiana Żyty (1689)", [
        w(107, 1689, "H. Matthaeus Lutyk", "Świadek", "Zeznanie z 5 XII 1689"),
    ]),
    ("Jakub", "Kmieć", "Kmieciak?", "Kraśnik", "Młodzian zeznający jako świadek w sprawie bójki Żyty (1689)", [
        w(107, 1689, "H. Jacobus Kmieć Młodzian", "Świadek", "Zeznanie z 5 XII 1689"),
    ]),
    ("Szymon", "Sado", "", "Kraśnik", "Powód przeciw Tomaszowi Jaszkowi o szkodę w ziarnie i snopach (1689)", [
        w(108, 1689, "H. Simon Sado", "Powód", "Sprawa z 7 XII 1689"),
    ]),
    ("Tomasz", "Jaszek", "Jaszczyk?", "Kraśnik", "Pozwany przez Szymona Sado, skazany na 15 gr kosztów (1689)", [
        w(108, 1689, "H. Thomas Jaszek", "Pozwany", "Wyrok z 7 XII 1689"),
    ]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Świadek zeznający w sprawie Szymona Sado z Tomaszem Jaszkiem (1689)", [
        w(108, 1689, "H. Jacobus Młynarczyk", "Świadek", "Zeznanie z 7 XII 1689"),
    ]),
    ("Bartłomiej", "Wilk", "", "Kraśnik", "Powód przeciw Józefowi Żabie (1689)", [
        w(108, 1689, "H. Bartholomaeus Wilk", "Powód", "Dylacja z 7 XII 1689"),
    ]),
    ("Józef", "Żaba", "", "Kraśnik", "Pozwany przez Bartłomieja Wilka (1689)", [
        w(108, 1689, "H. Josephus Żaba", "Pozwany", "Dylacja z 7 XII 1689"),
    ]),
    ("Jan", "Rycerz", "", "Kraśnik", "Mieszczanin skazany na zapłatę 10 zł Annie Kochanowej (1689)", [
        w(108, 1689, "H. Joannes Rycerz", "Skazany zaocznie", "Kontumacja z 7 XII 1689"),
        w(109, 1689, "Jan Rycerz", "Pozwany", "Nakaz zapłaty 10 zł z 9 XII 1689"),
    ]),
    ("Anna", "Kochanowa", "Kochan", "Kraśnik", "Mieszczanka dochodząca 10 zł od Jana Rycerza (1689)", [
        w(108, 1689, "H. Anna Kochanowa", "Powódka", "Kontumacja Jana Rycerza"),
        w(109, 1689, "H. Anna Kochanowa", "Powódka", "Wyrok na 10 zł"),
    ]),
    ("Wojciech", "Nogaj", "", "Kraśnik", "Pracowity w sporze i wzajemnej obdukcji z Sebastianem Szynkarzem (1689)", [
        w(109, 1689, "Wojciech Nogaj", "Poszkodowany (obdukcja)", "Obdukcja ran z 12 XII 1689"),
        w(111, 1689, "H. Albertus Nogaj", "Powód", "Sprawa przeciw Sebastianowi Różyckiemu"),
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Ławnik, następnie rajca kraśnicki wybrany na elekcji 1690 r. (1689–1690)", [
        w(109, 1689, "Paweł Słomkowski", "Ławnik (obdukcja)", "Obdukcje Nogaja i Szynkarza"),
        w(115, 1689, "Paulus Słomkowski", "Świadek / Sygnatariusz", "Ugoda cechów szewskich"),
        w(116, 1690, "Fam. Paulus Słomkowski", "Rajca wybrany", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Sebastian", "Szynkarz", "Świętek?, Różycki?", "Kraśnik", "Mieszczanin w sporze z Wojciechem Nogajem i Wojciechem Wilkiem (1689)", [
        w(109, 1689, "H. Sobestianus Szynkarz", "Poszkodowany (obdukcja)", "Obdukcja ran z 12 XII 1689"),
        w(111, 1689, "Sobestianus Szynkarz", "Powód", "Kontumacja Wojciecha Wilka i sprawa z Nogajem"),
    ]),
    ("Andrzej", "Tworek", "Twardoszek?", "Kraśnik", "Powód przeciw Janowi Knotkowi o obligację (1689)", [
        w(110, 1689, "H. Andreas Tworek", "Powód", "Sprawa z 12 XII 1689"),
    ]),
    ("Bartłomiej", "Wróbel", "Witek?", "Kraśnik", "Współpowód z Janem Żabą przeciw Wojciechowi Żabie (1689)", [
        w(110, 1689, "H. Bartholomaeus Wróbel", "Powód", "Sprawa z 12 XII 1689"),
    ]),
    ("Jan", "Żaba", "", "Kraśnik", "Współpowód przeciw Wojciechowi Żabie (1689)", [
        w(110, 1689, "Joannes Żaba", "Powód", "Sprawa z 12 XII 1689"),
    ]),
    ("Wojciech", "Żaba", "", "Kraśnik", "Pozwany przez Bartłomieja Wróbla i Jana Żabę (1689)", [
        w(110, 1689, "H. Albertus Żaba", "Pozwany", "Sprawa z 12 XII 1689"),
    ]),
    ("Maciej", "Łatka", "", "Kraśnik", "Pozwany przez Derakową o 40 zł czynszu i komornego (1689)", [
        w(110, 1689, "H. Matthias Łatka", "Pozwany", "Wyrok na 40 zł z 12 XII 1689"),
    ]),
    ("Sebastian", "Maślanek", "Maślanka", "Kraśnik", "Świadek składający relację o bójce w szynku Sebastiana Szpilli (1689)", [
        w(110, 1689, "H. Sobestianus Maślanek", "Świadek", "Relacja z 12 XII 1689"),
    ]),
    ("Sebastian", "Szpilla", "Szpilka", "Kraśnik", "Gospodarz szynku, w którym doszło do bójki z Mikołajem Żytą (1689)", [
        w(110, 1689, "H. Sobestianus Szpilla", "Strona", "Relacja Sebastiana Maślanka"),
    ]),
    ("Mikołaj", "Żyto", "", "Kraśnik", "Uczestnik bójki w szynku Sebastiana Szpilli (1689)", [
        w(110, 1689, "Mikołaj Żyto", "Uczestnik bójki", "Relacja Sebastiana Maślanka"),
    ]),
    ("Wojciech", "Wilk", "", "Kraśnik", "Pozwany skazany zaocznie z instancji Sebastiana Szynkarza (1689)", [
        w(111, 1689, "H. Albertus Wilk", "Skazany zaocznie", "Kontumacja z 12 XII 1689"),
    ]),
    ("Stanisław", "Loreński", "Lorek?", "Kraśnik", "Pozwany skazany zaocznie z instancji Drozdowej (1689)", [
        w(111, 1689, "H. Stanislaus Lorenski", "Skazany zaocznie", "Kontumacja z 12 XII 1689"),
    ]),
    ("Maciej", "Biernatek", "", "Kraśnik", "Powód przeciw Janowi Kowalczykowi o 2 zł 24 gr ze spadku (1689)", [
        w(111, 1689, "H. Matthias Biernatek", "Powód", "Sprawa z 14 XII 1689"),
    ]),
    ("Jan", "Kowalczyk", "", "Kraśnik", "Pozwany przez Macieja Biernatka o dług spadkowy (1689)", [
        w(111, 1689, "H. Joannes Kowalczyk", "Pozwany", "Sprawa z 14 XII 1689"),
    ]),
    ("Jakub", "Kopłowicz", "Kapłowicz?", "Kraśnik", "Żyd kraśnicki dochodzący 4 zł i 5 zł 10 gr za żyto od Wojciecha Pabiańczyka (1689)", [
        w(111, 1689, "Infid. Jacobus Kopłowicz", "Powód", "Sprawa z 14 XII 1689"),
    ]),
    ("Wojciech", "Pabiańczyk", "Babiańczyk?", "Kraśnik", "Pozwany przez Żyda Jakuba Kopłowicza o pożyczkę na żyto (1689)", [
        w(111, 1689, "H. Albertus Pabiańczyk", "Pozwany", "Sprawa z 14 XII 1689"),
    ]),
    ("Sebastian", "Łopatka", "", "Kraśnik", "Syn śp. Stefana Łopatki procesujący się z Wojciechem Zasą o dawny dług 120 zł (1689)", [
        w(112, 1689, "H. Sobestianus Łopatka", "Powód", "Proces o przedawnienie długu 120 zł"),
        w(113, 1689, "Sebastian Łopatka", "Powód", "Zakończenie dekretu"),
    ]),
    ("Stefan", "Łopatka", "", "Kraśnik", "Zmarły ojciec Sebastiana Łopatki, dawny wierzyciel (zm. przed 1689)", [
        w(112, 1689, "H. Stephanus Łopatka", "Zmarły ojciec powoda", "Wpis o dawnym długu"),
    ]),
    ("Wojciech", "Zasa", "Zając?", "Kraśnik", "Pozwany przez Sebastiana Łopatkę o dawny dług 120 zł (1689)", [
        w(112, 1689, "H. Albertus Zasa", "Pozwany", "Sprawa o przedawnienie długu"),
        w(113, 1689, "Wojciech Zasa", "Pozwany", "Zakończenie dekretu"),
    ]),
    ("Sebastian", "Maćkowczyk", "", "Kraśnik", "Mieszczanin wzmiankowany w dekrecie Łopatki z Zasą (1689)", [
        w(113, 1689, "Sebastian Maćkowczyk", "Osoba wzmiankowana", "Dekret z 14 XII 1689"),
    ]),
    ("Szymon", "Madejczyk", "", "Kraśnik", "Powód w nagłówku sprawy przeciw Janowi Tkaczykowi i jego synowi (1689)", [
        w(113, 1689, "H. Simon Madejczyk", "Powód", "Nagłówek sesji z 16 XII 1689"),
    ]),
    ("Wojciech", "Tkaczyk", "Tkacz", "Kraśnik", "Syn Jana Tkaczyka pozwany przez Szymona Madejczyka (1689)", [
        w(113, 1689, "Albertus Filius Joannis Tkaczyk", "Pozwany", "Nagłówek sesji z 16 XII 1689"),
    ]),
    ("Marcin", "Łapilla", "Szpilla?", "Janów", "Cechmistrz cechu szewskiego miasta Janowa (1689)", [
        w(114, 1689, "Marcin Łapilla", "Cechmistrz janowski", "Manifestacja przeciw cechowi kraśnickiemu"),
    ]),
    ("Paweł", "Srok", "Sroka", "Kraśnik", "Cechmistrz cechu szewskiego kraśnickiego (1689)", [
        w(114, 1689, "Paweł Srok", "Cechmistrz kraśnicki", "Manifestacja cechu janowskiego"),
    ]),
    ("Stanisław", "Błech", "Błachy?", "Kraśnik", "Cechmistrz cechu szewskiego kraśnickiego (1689)", [
        w(114, 1689, "Hon. Stanislaus Błechi", "Cechmistrz kraśnicki", "Ugoda z cechem janowskim"),
    ]),
    ("Wojciech", "Siennicki", "", "Janów", "Reprezentant cechu szewskiego janowskiego przy ugodzie (1689)", [
        w(114, 1689, "F. Albertus Siennicki", "Reprezentant cechu", "Ugoda z cechem kraśnickim"),
    ]),
    ("Paweł", "Zamak", "", "Kraśnik", "Świadek / uczestnik ugody cechów szewskich (1689)", [
        w(115, 1689, "Paulus Zamak", "Sygnatariusz ugody", "Complanatio cechów szewskich"),
    ]),
    ("Wojciech", "Łoś", "", "Kraśnik", "Świadek / uczestnik ugody cechów szewskich (1689)", [
        w(115, 1689, "Albertus Łoś", "Sygnatariusz ugody", "Complanatio cechów szewskich"),
    ]),
    ("Wojciech", "Łapilla", "", "Janów", "Przedstawiciel cechu przy ugodzie cechów szewskich (1689)", [
        w(115, 1689, "Albertus Łapilla", "Sygnatariusz ugody", "Complanatio cechów szewskich"),
    ]),
    ("Andrzej", "Szydłowski", "", "Kraśnik", "Świadek / uczestnik ugody cechów szewskich (1689)", [
        w(115, 1689, "Andreas Szydłowski", "Sygnatariusz ugody", "Complanatio cechów szewskich"),
    ]),
    ("Stanisław", "Grymuza", "", "Kraśnik", "Rajca kraśnicki wybrany na elekcji 1690 r. (1689–1690)", [
        w(115, 1689, "Stanislaus Grymuza", "Sygnatariusz ugody", "Complanatio cechów szewskich"),
        w(116, 1690, "Fam. Stanislaus Grymuza", "Rajca wybrany", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Marcin", "Krzyżewski", "", "Kraśnik", "Starszy cechu szewskiego kraśnickiego (1689)", [
        w(115, 1689, "Marcin Krzyżewski", "Starszy cechu kraśnickiego", "Podpis pod ugodą z Janowem"),
    ]),
    ("Jan", "Szawiec", "Szwiec", "Kraśnik", "Sygnatariusz ugody cechów szewskich (1689)", [
        w(115, 1689, "Jan Szawiec", "Sygnatariusz ugody", "Podpis pod ugodą cechów szewskich"),
    ]),
    ("Marcin", "Słomka", "", "Kraśnik", "Sygnatariusz ugody cechów szewskich (1689)", [
        w(115, 1689, "Marcin Słomka", "Sygnatariusz ugody", "Podpis pod ugodą cechów szewskich"),
    ]),
    ("Jan", "Grymuza", "", "Janów", "Cechmistrz janowski podpisujący ugodę z Kraśnikiem (1689)", [
        w(115, 1689, "Jan Grymuza", "Cechmistrz janowski", "Podpis pod ugodą cechów szewskich"),
    ]),
    ("Dorota z Leszkowa", "Zamoyska", "", "Kraśnik / Zamość", "Kasztelanowa kijowska, wdowa po Stefanie Zamoyskim, pani dóbr kraśnickich (1690)", [
        w(116, 1690, "Illris et Magnifica Dorothea de Leszkow Zamoyska", "Pani dóbr kraśnickich", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Stefan", "Zamoyski", "", "Kraśnik / Zamość", "Zmarły kasztelan kijowski, mąż Doroty z Leszkowa (zm. przed 1690)", [
        w(116, 1690, "olim Illris et Magnificus Stephanus Zamoyski", "Zmarły pan dóbr", "Wzmiankowany w akcie elekcji"),
    ]),
    ("Stanisław", "Koszkowski", "Roszkowski?", "Kraśnik", "Szlachetny komisarz do elekcji magistratu kraśnickiego (1690)", [
        w(116, 1690, "Gen. Stanislaus de Koszki Koszkowski", "Komisarz elekcyjny", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Jakub Michał", "Łobowski", "", "Kraśnik", "Szlachetny administrator dóbr kraśnickich (1690)", [
        w(116, 1690, "Gen. Jacobus Michael Łobowski", "Administrator dóbr", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Michał", "Wawrzykiewicz", "Hawryłkiewicz?", "Kraśnik", "Pisarz / urzędnik obecny przy elekcji magistratu (1690)", [
        w(116, 1690, "Michael Wawrzykiewicz", "Pisarz / Elektor", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Szymon", "Rosiński", "", "Kraśnik", "Rajca rezydujący kraśnicki, w którego domu odbyła się elekcja 1690 r. (1690)", [
        w(116, 1690, "Fam. Simon Rosiński", "Rajca rezydujący", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Grzegorz", "Gucki", "", "Kraśnik", "Rajca rezydujący kraśnicki wybrany na 1690 r. (1690)", [
        w(116, 1690, "Fam. Gregorius Gucki", "Rajca rezydujący", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Walenty Florian", "Janaszkiewicz", "", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki (1690)", [
        w(116, 1690, "Fam. Dominus Valens Janaszkiewicz", "Wójt kraśnicki", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Ławnik dawny potwierdzony na 1690 r., kupujący ogród od Mautenberka (1690)", [
        w(116, 1690, "FF. Stanislaus Solecki", "Ławnik", "Elekcja magistratu 11 I 1690"),
        w(118, 1690, "Stanisław Solecki", "Ławnik (obdukcja)", "Obdukcja Jana Mrokomiera"),
        w(119, 1690, "Gen. Stanislaus Solecki", "Nabywca ogrodu", "Nagłówek sprzedaży za 100 zł"),
    ]),
    ("Stanisław", "Szyrkiewicz", "Szwedzic?", "Kraśnik", "Ławnik dawny potwierdzony na 1690 r. (1690)", [
        w(116, 1690, "FF. Stanislaus Szyrkiewicz", "Ławnik", "Elekcja magistratu 11 I 1690"),
        w(118, 1690, "Stanisław Szyrkiewicz", "Ławnik (obdukcja)", "Obdukcja Jana Mrokomiera"),
    ]),
    ("Tomasz", "Łukomski", "Jaskowicz?", "Kraśnik", "Ławnik dawny potwierdzony na 1690 r. (1690)", [
        w(116, 1690, "Thomas Łukomski", "Ławnik", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Adam", "Potocki", "", "Kraśnik", "Ławnik dawny potwierdzony na 1690 r. (1690)", [
        w(116, 1690, "Adamus Potocki", "Ławnik", "Elekcja magistratu 11 I 1690"),
    ]),
    ("Błażej", "Bzmielak", "Czmielak?", "Kraśnik", "Powód przeciw Wojciechowi Bębikowi o pobicie i obelgi (1690)", [
        w(117, 1690, "H. Blasius Bzmielak", "Powód", "Sprawa z 18 I 1690"),
    ]),
    ("Wojciech", "Bębik", "", "Kraśnik", "Pozwany przez Błażeja Bzmielaka o pobicie (1690)", [
        w(117, 1690, "H. Albertus Bębik", "Pozwany", "Sprawa z 18 I 1690"),
    ]),
    ("Andrzej", "Danko", "Danek", "Kraśnik", "Pozwany przez Tomasza Bębika o dawny dług (1690)", [
        w(117, 1690, "H. Andreas Danko", "Pozwany", "Sprawa z 18 I 1690"),
    ]),
    ("Maciej", "Rymarczyk", "", "Kraśnik", "Mieszczanin kraśnicki w sporze i ugodzie z Janem Tkaczem o bójkę na weselu Siwca (1690)", [
        w(117, 1690, "H. Matthias Rymarczyk", "Powód", "Skarga i uwięzienie Jana Tkacza"),
        w(120, 1690, "H. Matthias Rymarczyk", "Pozwany / Strona", "Zeznania na instancję Tkacza"),
        w(121, 1690, "H. Matthias Rymarczyk", "Strona", "Zeznania na instancję Rymarczyka"),
        w(122, 1690, "H. Matthias Rymarczyk", "Strona", "Zeznania na instancję Rymarczyka"),
        w(123, 1690, "Matthias Rymarczyk", "Strona ugody", "Ugoda z Janem Tkaczem 20 II 1690"),
    ]),
    ("Maciej", "Siwiec", "Staszek?", "Kraśnik", "Mieszczanin, na którego syna weselu doszło do bójki Tkacza z Rymarczykiem (1690)", [
        w(117, 1690, "Maciej Siwiec", "Gospodarz wesela", "Bójka na weselu 27 I 1690"),
        w(120, 1690, "Maciej Siwiec", "Gospodarz wesela", "Zeznania świadków"),
        w(121, 1690, "Staszkowy [Siwcowy] syn", "Pan młody", "Zeznanie Andrzeja Jesionka"),
    ]),
    ("Jan", "Mrokomier", "Mrokomierza?", "Kraśnik", "Mieszczanin kraśnicki pobity przez Tomasza Maślonkę (1690)", [
        w(118, 1690, "H. Joannes Mrokomier", "Poszkodowany (obdukcja)", "Obdukcja ran z 27 I 1690"),
    ]),
    ("Tomasz", "Maślonka", "", "Kraśnik", "Sprawca pobicia Jana Mrokomiera (1690)", [
        w(118, 1690, "Tomasz Maślonka", "Sprawca pobicia", "Obdukcja Jana Mrokomiera"),
    ]),
    ("Aleksander", "Mautenberk", "Mautenberger?", "Kraśnik", "Sprzedający ogród Stanisławowi Soleckiemu za 100 zł (1690)", [
        w(119, 1690, "H. Alexander Mautenberk", "Sprzedający", "Nagłówek transakcji z 1690 r."),
    ]),
    ("Anna", "Hanfowiczowa", "Stankowiczowa?", "Kraśnik", "Żona Wawrzyńca pozywająca Michała Piotrowczyka o zniewagę (1690)", [
        w(120, 1690, "H. Anna H. Laurentij Hanfowicz Consors", "Powódka", "Sprawa z 15 II 1690"),
    ]),
    ("Wawrzyniec", "Hanfowicz", "Stankowicz?", "Kraśnik", "Mąż Anny Hanfowiczowej (1690)", [
        w(120, 1690, "H. Laurentius Hanfowicz", "Mąż powódki", "Wzmiankowany 15 II 1690"),
    ]),
    ("Michał", "Piotrowczyk", "", "Kraśnik", "Pozwany przez Annę Hanfowiczową o zniewagę słowną (1690)", [
        w(120, 1690, "H. Michael Piotrowczyk", "Pozwany", "Sprawa z 15 II 1690"),
    ]),
    ("Paweł", "Madej", "", "Kraśnik", "Świadek zeznający o bójce na weselu Siwca (1690)", [
        w(120, 1690, "H. Paulus Madej", "Świadek", "Zeznanie z 15 II 1690"),
    ]),
    ("Szymon", "Nowak", "", "Kraśnik", "Świadek zeznający o bójce na weselu Siwca (1690)", [
        w(120, 1690, "H. Simon Nowak", "Świadek", "Zeznanie z 15 II 1690"),
    ]),
    ("Jakub", "Wójcik", "", "Kraśnik", "Świadek zeznający o bójce na weselu Siwca (1690)", [
        w(120, 1690, "H. Jacobus Wójcik", "Świadek", "Zeznanie z 15 II 1690"),
        w(121, 1690, "Jacobus Wójcik", "Świadek", "Dokończenie zeznania"),
    ]),
    ("Andrzej", "Żelejski", "Zieliński?", "Kraśnik", "Świadek na instancję Jana Tkacza w sprawie weselnej (1690)", [
        w(121, 1690, "H. Andreas Żelejski", "Świadek", "Zeznanie z 15 II 1690"),
    ]),
    ("Wojciech", "Skarżyk", "Skarżyński?", "Kraśnik", "Świadek na instancję Jana Tkacza w sprawie weselnej (1690)", [
        w(121, 1690, "H. Albertus Skarżyk", "Świadek", "Zeznanie z 15 II 1690"),
    ]),
    ("Andrzej", "Jesionek", "Jasionek", "Kraśnik", "Świadek na instancję Macieja Rymarczyka o bójce na weselu (1690)", [
        w(121, 1690, "H. Andreas Jesionek", "Świadek", "Zeznanie z 17 II 1690"),
    ]),
    ("Regina", "Staszkówna", "Siwcówna?", "Kraśnik", "Żona Tomasza Staszka zeznająca jako świadek o bójce na weselu (1690)", [
        w(122, 1690, "Regina Staszkówna", "Świadek", "Zeznanie z 17 II 1690"),
    ]),
    ("Tomasz", "Staszek", "", "Kraśnik", "Mąż Reginy Staszkówny (1690)", [
        w(122, 1690, "Tomasz Staszek", "Mąż świadka", "Wzmiankowany 17 II 1690"),
    ]),
    ("Michał", "Lechwarzyk", "", "Kraśnik", "Mieszczanin powołujący świadków w sprawie obmowy (1690)", [
        w(122, 1690, "H. Michael Lechwarzyk", "Strona", "Zeznania z 17 II 1690"),
    ]),
    ("Anna", "Kilianowa", "Kilian", "Kraśnik", "Żona Wojciecha Kiliana zeznająca na instancję Michała Lechwarzyka (1690)", [
        w(122, 1690, "H. Anna H. Alberti Kilian Consors", "Świadek", "Zeznanie z 17 II 1690"),
    ]),
    ("Wojciech", "Kilian", "", "Kraśnik", "Mąż Anny Kilianowej (1690)", [
        w(122, 1690, "H. Albertus Kilian", "Mąż świadka", "Wzmiankowany 17 II 1690"),
    ]),
    ("Katarzyna", "Liniwnica", "Lisówna?", "Kraśnik", "Świadek na instancję Michała Lechwarzyka (1690)", [
        w(122, 1690, "H. Catharina Liniwnica", "Świadek", "Zeznanie z 17 II 1690"),
    ]),
    ("Anna", "Tarnowska", "", "Kraśnik", "Żona Szymona Tarnowskiego pozywająca Michała Bohowskiego (1690)", [
        w(122, 1690, "H. Anna H. Simonis Tarnowski Consors", "Powódka", "Sprawa z 20 II 1690"),
        w(123, 1690, "Anna Tarnowska", "Powódka", "Dokończenie wpisu"),
    ]),
    ("Szymon", "Tarnowski", "", "Kraśnik", "Mąż Anny Tarnowskiej (1690)", [
        w(122, 1690, "H. Simon Tarnowski", "Mąż powódki", "Wzmiankowany 20 II 1690"),
    ]),
    ("Michał", "Bohowski", "Dobrowolski?", "Kraśnik", "Pozwany przez Annę Tarnowską o krzywdę i dług (1690)", [
        w(122, 1690, "H. Michael Bohowski", "Pozwany", "Sprawa z 20 II 1690"),
        w(123, 1690, "Michał Bohowski", "Pozwany", "Dokończenie wpisu"),
    ]),
    ("Tomasz", "Różyk", "Różycki?", "Kraśnik", "Mieszczanin zeznający w sprawie Rymarczyka oraz kupujący rolę od Dukietki za 70 zł (1690)", [
        w(123, 1690, "H. Thomas Różyk", "Świadek", "Zeznanie z 20 II 1690"),
        w(125, 1690, "H. Thomas Różyk", "Nabywca roli", "Kupno części roli za 70 zł"),
    ]),
    ("Wojciech", "Kudrelik", "", "Kraśnik", "Powód przeciw Andrzejowi Dunajowi o 2 miary żyta (1690)", [
        w(123, 1690, "H. Albertus Kudrelik", "Powód", "Sprawa z 20 II 1690"),
    ]),
    ("Andrzej", "Dunaj", "Danek?", "Kraśnik", "Pozwany przez Wojciecha Kudrelika o 2 miary żyta (1690)", [
        w(123, 1690, "H. Andreas Dunaj", "Pozwany", "Sprawa z 20 II 1690"),
    ]),
    ("Wigdor", "(Żyd)", "Wydor", "Kraśnik", "Kupiec żydowski dochodzący długów od Tomasza Rzędkowskiego i Wojciecha Grąbkowskiego (1690)", [
        w(124, 1690, "Infid. Wigdor", "Powód", "Sprawa o 6 zł 25 gr oraz kontumacja na 27 zł"),
    ]),
    ("Tomasz", "Rzędkowski", "Dąbkowski?, Jakubowicz?", "Kraśnik", "Mieszczanin pozwany przez Żydów Wigdora i Judkę Szłomowicza o długi (1690)", [
        w(124, 1690, "Fam. Thomas Rzędkowski", "Pozwany", "Długi 6 zł 25 gr i 14 zł 6 gr"),
    ]),
    ("Judka", "Szłomowicz", "Satmowicz?", "Kraśnik", "Kupiec żydowski dochodzący długów 14 zł 6 gr i 6 zł (1690)", [
        w(124, 1690, "Infid. Judka Szłomowicz", "Powód", "Sprawa z Rzędkowskim i kontumacja Malczewczyka"),
    ]),
    ("Stefan", "Malczewczyk", "Malarczyk?", "Kraśnik", "Skazany zaocznie z instancji Żyda Judki Szłomowicza o 6 zł (1690)", [
        w(124, 1690, "H. Stephanus Malczewczyk", "Skazany zaocznie", "Kontumacja na 6 zł"),
    ]),
    ("Wojciech", "Grąbkowski", "Grąbka?", "Kraśnik", "Skazany zaocznie z instancji Żyda Wigdora o 27 zł (1690)", [
        w(124, 1690, "H. Albertus Grąbkowski", "Skazany zaocznie", "Kontumacja na 27 zł"),
    ]),
    ("Wawrzyniec", "Dukietka", "Dudiatka?", "Kraśnik (Przedmieście)", "Przedmieszczanin sprzedający część roli Tomaszowi Różykowi za 70 zł (1690)", [
        w(125, 1690, "H. Laurentius Dukietka", "Sprzedający", "Sprzedaż roli za 70 zł"),
    ]),
    ("Barbara", "Dukietkowa", "Marianna?, Dukietka", "Kraśnik (Przedmieście)", "Żona Wawrzyńca Dukietki współsprzedająca część roli (w nagłówku: Marianna?) (1690)", [
        w(125, 1690, "Barbara Żona Dukietki [Marianna?]", "Współsprzedająca", "Sprzedaż roli za 70 zł"),
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part5.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j25_part5.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
