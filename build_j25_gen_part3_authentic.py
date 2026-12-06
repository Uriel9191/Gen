import csv
import json

with open("gen_data_j25_part2.json", "r", encoding="utf-8") as f:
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
    ("Stanisław", "Grzebieniowicz", "Grzebiennik?", "Lublin", "Mieszczanin lubelski kwitujący wraz z żoną Agnieszką z majątku po jej pierwszym mężu (1689)", [
        w(51, 1689, "F. Stanislaus Grzebieniowicz [Grzebiennik?] Ciuis Lublinen[sis]", "Kwitujący", "Kwitacja z 15 VII 1689")
    ]),
    ("Agnieszka", "Grzebieniowiczowa", "", "Lublin / Kraśnik", "Żona Stanisława Grzebieniowicza, wdowa po śp. Marcinie Łazowskim (1689)", [
        w(51, 1689, "H. Agnes Consors Stanislai Grzebieniowicz", "Kwitująca", "Kwitacja z 15 VII 1689")
    ]),
    ("Marcin", "Łazowski", "Łazuk?", "Kraśnik", "Zmarły pierwszy mąż Agnieszki Grzebieniowiczowej (wzm. 1689)", [
        w(51, 1689, "niegdyś sławetny Marcin Łazowski [Łazuk?]", "Poprzedni mąż (zm.)", "Kwitacja z 15 VII 1689")
    ]),
    ("Stanisław", "Sawicki", "", "Kraśnik", "Powód przeciw Marcinowi Młynarczykowi o 5 zł i pobicie (1689)", [
        w(51, 1689, "H. Stanislaus Sawicki", "Powód", "Sprawa z 15 VII 1689")
    ]),
    ("Marcin", "Młynarczyk", "Szymonowicz?", "Kraśnik", "Pozwany przez Stanisława Sawickiego o 5 zł (1689)", [
        w(51, 1689, "H. Martinus Młynarczyk [Szymonowicz?]", "Pozwany", "Sprawa z 15 VII 1689")
    ]),
    ("Tomasz", "Pezyk", "Perzyk?, Pezyka?", "Kraśnik", "Powód przeciw Andrzejowi Pankowi o konia w stajni oraz strona inkwizycji przeciw Kępie (1689)", [
        w(51, 1689, "H. Thomas Pezyk [Pezyka?]", "Powód", "Sprawa z 15 VII 1689"),
        w(72, 1689, "Pezyk", "Wnioskodawca inkwizycji", "Inkwizycja z 30 IX 1689")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Pozwany przez Tomasza Pezyka i Tomasza Bębika (1689)", [
        w(51, 1689, "Andreas Panek", "Pozwany", "Sprawa z 15 VII 1689"),
        w(60, 1689, "H. Andreas Panek", "Pozwany", "Sprawa Bębika 22 VII 1689"),
        w(61, 1689, "Andreas Panek", "Powód", "Sprawa z Bębikiem i Kępką"),
        w(62, 1689, "H. Andreas Panek", "Pozwany", "Sprawa z 27 VII 1689"),
        w(65, 1689, "Andreas Panek", "Pozwany", "Sprawa z 29 VII 1689")
    ]),
    ("Maryna", "Dziewiątczyna", "Dziewiątkówna?", "Kraśnik", "Powódka przeciw Jadwidze Pankowej (1689)", [
        w(52, 1689, "Dziewiątczyna", "Powódka", "Sprawa z 15 VII 1689")
    ]),
    ("Jadwiga", "Pankowa", "", "Kraśnik", "Żona Andrzeja Panka, pozwana przez Dziewiątczynę (1689)", [
        w(52, 1689, "H. Pankowa Consors Andreae Panek", "Pozwana", "Sprawa z 15 VII 1689")
    ]),
    ("Adam", "Złotnik", "Zieleński?", "Kraśnik", "Mieszczanin w sporach z Lagunową i Szymonem Madeykiem (1689)", [
        w(52, 1689, "H. Adamus Złotnik [Zieleński?]", "Powód", "Sprawa z 15 VII 1689"),
        w(72, 1689, "H. Adamus Złotnik", "Pozwany", "Sprawa z 30 IX 1689"),
        w(73, 1689, "H. Adamus Złotnik", "Pozwany", "Kontumacja z 3 X 1689")
    ]),
    ("[N.N.]", "Lagunowa", "", "Kraśnik", "Pozwana przez Adama Złotnika (1689)", [
        w(52, 1689, "H. Lagunowa", "Pozwana", "Sprawa z 15 VII 1689")
    ]),
    ("[N.N.]", "Kuczyna", "Kuszczyna?", "Kraśnik", "Powódka przeciw Matyaszowi Kłopotowi (1689)", [
        w(52, 1689, "Kuczyna [Kuszczyna?]", "Powódka", "Sprawa z 15 VII 1689")
    ]),
    ("Matyasz", "Kłopot", "Kłopota?", "Kraśnik", "Pozwany przez Kuczynę (1689)", [
        w(52, 1689, "Mathias Kłopot [Kłopota?]", "Pozwany", "Sprawa z 15 VII 1689")
    ]),
    ("Jan", "Smok", "Smoczek?", "Kraśnik", "Pozwany o 30 zł długu oraz powód przeciw Tomaszowi Karpińskiemu (1689)", [
        w(52, 1689, "Ioannes Smok [Smoczek?]", "Pozwany", "Sprawa z 15 VII 1689"),
        w(61, 1689, "H. Ioannes Smok", "Powód", "Sprawa z 22 VII 1689")
    ]),
    ("Marcin", "Kępa", "", "Kraśnik", "Powód przeciw Adamowi Pezykowi o szkodę w ogrodzie (1689)", [
        w(52, 1689, "H. Martinus Kępa", "Powód", "Sprawa z 15 VII 1689")
    ]),
    ("Adam", "Pezyk", "Perzyk?", "Kraśnik", "Pozwany przez Marcina Kępę i Macieja Kępkę oraz powód przeciw Zofii Kępiance (1689)", [
        w(52, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa z 15 VII 1689"),
        w(58, 1689, "Adamus Pezyk", "Pozwany", "Manifestacja Macieja Kępy"),
        w(59, 1689, "Adamus Pezyk", "Pozwany", "Dublet karty fol. 26r"),
        w(61, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa z 22 VII 1689"),
        w(62, 1689, "H. Adamus Pezyk", "Pozwany", "Sprawa z 27 VII 1689"),
        w(71, 1689, "H. Adamus Pezyk", "Powód", "Sprawa z 29 IX 1689")
    ]),
    ("Wojciech", "Biegaj", "Biegay", "Kraśnik", "Powód przeciw Janowi Piennikowi o wygon bydła (1689)", [
        w(52, 1689, "H. Biegay", "Powód", "Sprawa z 15 VII 1689")
    ]),
    ("Jan", "Piennik", "Pieniążek?", "Kraśnik", "Pozwany przez Wojciecha Biegaja o wygon bydła (1689)", [
        w(52, 1689, "H. Piennik [Pieniążek?]", "Pozwany", "Sprawa z 15 VII 1689")
    ]),
    ("Maryna", "Wardężanka", "", "Kraśnik", "Powódka przeciw Jakubowi Wardędze o pobicie w kościele i przy miedzy (1689)", [
        w(53, 1689, "H. Maryna Wardężanka", "Powódka", "Sprawa z 6 VII 1689")
    ]),
    ("Jakub", "Wardęga", "", "Kraśnik", "Pozwany przez Marynę Wardężankę i Wojciecha Wardęgę oraz wnioskodawca zeznań (1689)", [
        w(53, 1689, "H. Iacobus Wardęga", "Pozwany", "Sprawa z 6 VII 1689"),
        w(57, 1689, "H. Iacobus Wardęga", "Wnioskodawca inkwizycji", "Inkwizycja Skrzypkowej"),
        w(62, 1689, "Iacobus Wardęga", "Pozwany", "Sprawa z 27 VII 1689"),
        w(66, 1689, "Iacobus Wardęga", "Wnioskodawca inkwizycji", "Zeznanie Grzegorza Bębika")
    ]),
    ("Maryna", "Michaleszkowa", "", "Kraśnik", "Żona Michała Michaleszka, świadek w sprawie Wardęgów (1689)", [
        w(53, 1689, "H. Maryna Michała Michaleszkowa", "Świadek", "Sprawa Wardęgów 6 VII 1689")
    ]),
    ("Błażej", "Michaleszek", "Bartosz Michaleszek?", "Kraśnik", "Świadek w sprawie Maryny Wardężanki przeciw Jakubowi Wardędze (1689)", [
        w(53, 1689, "H. Bartosz [Błażej] Michaleszek", "Świadek", "Sprawa Wardęgów 6 VII 1689")
    ]),
    ("Agnieszka", "Żyławska", "Rychawska?", "Kraśnik", "Żona Adama Żyławskiego w sporze z Szymonem Jarockim o spłacenie roli (1689)", [
        w(53, 1689, "H. Agnes H. Adami Żyławska [Rychawska?]", "Powódka", "Sprawa z 6 VII 1689")
    ]),
    ("Szymon", "Jarocki", "", "Kraśnik", "Pozwany przez Agnieszkę Żyławską o spłacenie roli po rodzicach (1689)", [
        w(53, 1689, "H. Simon Jarocki", "Pozwany", "Sprawa z 6 VII 1689")
    ]),
    ("Wojciech", "Jaworski", "", "Kraśnik", "Powód przeciw Maciejowi Lisiowi (1689)", [
        w(54, 1689, "H. Albertus Jaworski", "Powód", "Sprawa z 6 VII 1689")
    ]),
    ("Maciej", "Lis", "", "Kraśnik", "Pozwany przez Wojciecha Jaworskiego (1689)", [
        w(54, 1689, "H. Mathias Lis", "Pozwany", "Sprawa z 6 VII 1689")
    ]),
    ("Jakub", "Dubayczyk", "Dubaczyk?", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Pinchesa o 28 zł i Żyda Jakuba Koptoma o 30 zł 15 gr (1689)", [
        w(54, 1689, "H. Iacobus Dubayczyk", "Pozwany", "Kontumacja z 6 VII 1689"),
        w(62, 1689, "H. Dubayczyk", "Pozwany", "Sprawa Krakowiaka 27 VII 1689"),
        w(71, 1689, "Iacobus Dubayczyk", "Pozwany", "Kontumacja Koptoma")
    ]),
    ("[N.N.]", "Pinches", "", "Kraśnik", "Żyd kraśnicki z instancji przeciw Jakubowi Dubayczykowi o 28 zł (1689)", [
        w(54, 1689, "Infidelis Pinches", "Powód", "Kontumacja z 6 VII 1689")
    ]),
    ("Jan", "Biegaj", "", "Kraśnik", "Powód przeciw Szymonowi Krągowskiemu i Pawłowi Ziomeczkowi o spasienie zboża (1689)", [
        w(54, 1689, "H. Ioannes Biegay", "Powód", "Wyrok z 6 VII 1689")
    ]),
    ("Szymon", "Krągowski", "Krąg?", "Kraśnik", "Pozwany o spasienie pszenicy i owsa przez bydło (1689)", [
        w(54, 1689, "H. Simon Krągowski [Krąg?]", "Pozwany", "Wyrok z 6 VII 1689")
    ]),
    ("Paweł", "Ziomeczek", "Ziomek?", "Kraśnik", "Współpozwany z Szymonem Krągowskim o spasienie zboża (1689)", [
        w(54, 1689, "Paulus Ziomeczek [Ziomek?]", "Pozwany", "Wyrok z 6 VII 1689")
    ]),
    ("Regina", "Banakowa", "Baniakowa?", "Kraśnik", "Żona Tomasza, świadek na rzecz Kiszczyny w sporze z Kukliną (1689)", [
        w(54, 1689, "H. Regina H. Thomae Banakowa [Baniakowa?]", "Świadek", "Inkwizycja Kiszczyny")
    ]),
    ("[N.N.]", "Kiszczyna", "Ryszczyna?", "Kraśnik", "Strona sporu przeciw Jakubowej Kuklinie (1689)", [
        w(54, 1689, "Kiszczyna [Ryszczyna?]", "Wnioskodawczyni inkwizycji", "Inkwizycja 6 VII 1689"),
        w(55, 1689, "Kiszczyna", "Powódka", "Kontumacja Kukliny")
    ]),
    ("Jakubowa", "Kuklina", "", "Kraśnik", "Pozwana w sprawie Kiszczyny (1689)", [
        w(54, 1689, "Kuklina", "Pozwana", "Zeznanie Banakowej"),
        w(55, 1689, "H. Kuklina", "Pozwana", "Kontumacja z 6 VII 1689")
    ]),
    ("Tomasz", "Wójcik", "Wojak?", "Kraśnik", "Przyrodni brat Jana i Jakuba Nowaczków kwitujący ze spadku po matce Katarzynie Kobyłowej (1689)", [
        w(55, 1689, "uczciwy Tomasz Wójcik", "Kwitujący / Brat", "Kwitacja z 6 VII 1689")
    ]),
    ("Jan", "Nowaczek", "", "Kraśnik", "Przyrodni brat Tomasza Wójcika i brat Jakuba Nowaczka kwitowany ze spadku po matce (1689)", [
        w(55, 1689, "Ioannes Nowaczek", "Kwitowany / Kwitujący", "Kwitacje z 6 VII 1689"),
        w(56, 1689, "Ioannes Nowaczek", "Kwitowany", "Kwitacja Jakuba Nowaczka")
    ]),
    ("Jakub", "Nowaczek", "", "Kraśnik", "Syn Katarzyny Kobyłowej, kwitujący brata Jana Nowaczka ze spadku (1689)", [
        w(56, 1689, "H. Iacobus Nowaczek", "Kwitujący / Brat", "Kwitacja z VII 1689")
    ]),
    ("Katarzyna", "Kobyłowa", "Kobylska?", "Kraśnik", "Zmarła matka Tomasza Wójcika, Jana i Jakuba Nowaczków (wzm. 1689)", [
        w(55, 1689, "nieboszczka Katarzyna Kobyłowa [Kobylska?]", "Matka spadkobierców (zm.)", "Kwitacja z 6 VII 1689"),
        w(56, 1689, "niegdyś Katarzyna Kobyłowa", "Matka (zm.)", "Kwitacja Jakuba Nowaczka")
    ]),
    ("Andrzej", "Nolak", "", "Kraśnik", "Pozwany kontumacyjnie z instancji Stanisława Partyki (1689)", [
        w(56, 1689, "H. Andreas Nolak", "Pozwany", "Kontumacja z VII 1689")
    ]),
    ("Stanisław", "Partyka", "", "Kraśnik", "Powód przeciw Andrzejowi Nolakowi (1689)", [
        w(56, 1689, "H. Stanislaus Partyka", "Powód", "Kontumacja Nolaka")
    ]),
    ("Zofia", "Woszczapyńska", "Woszczyńska?", "Kraśnik", "Pozwana kontumacyjnie w lipcu 1689 r.", [
        w(56, 1689, "Zophia Woszczapyńska [Woszczyńska?]", "Pozwana", "Kontumacja z VII 1689")
    ]),
    ("Agnieszka", "Łyżkowa", "", "Kraśnik", "Żona Pawła Łyżki skarżąca Marcina Piekłę o spasienie żyta i płot (1689)", [
        w(56, 1689, "H. Agnes H. Pauli Łyżka Consors", "Powódka", "Sprawa z VII 1689")
    ]),
    ("Marcin", "Piekła", "Pukła?", "Kraśnik", "Pozwany przez Agnieszkę Pawłową Łyżkową o spasienie żyta (1689)", [
        w(56, 1689, "H. Martinus Piekła", "Pozwany", "Sprawa z VII 1689")
    ]),
    ("Maryna", "Wardężowa", "", "Kraśnik", "Żona Jakuba Wardęgi w sporze z Wojciechem Wardęgą (1689)", [
        w(56, 1689, "H. Maryna H. Iacobi Wardęga Consors", "Powódka", "Sprawa z VII 1689"),
        w(57, 1689, "Maryna Wardężowa", "Powódka", "Sprawa o 10 zł")
    ]),
    ("Wojciech", "Wardęga", "", "Kraśnik", "Mieszczanin w sporach z Maryną Wardężową, Maryną Szerybratową i Jakubem Wardęgą (1689)", [
        w(56, 1689, "H. Albertus Wardęga", "Pozwany", "Sprawa z VII 1689"),
        w(57, 1689, "Wojciech Wardęga", "Pozwany", "Sprawa o 10 zł"),
        w(61, 1689, "H. Albertus Wardęga", "Pozwany", "Sprawa Maryny Szerybratowej"),
        w(62, 1689, "H. Albertus Wardęga", "Powód", "Sprawa z 27 VII 1689"),
        w(66, 1689, "Albertus Wardęga", "Wnioskodawca inkwizycji", "Zeznanie Jana Radki")
    ]),
    ("Anna", "Skrzypkowa", "", "Kraśnik", "Żona Szymona Skrzypka, świadek na rzecz Jakuba Wardęgi (1689)", [
        w(57, 1689, "H. Anna Consors Simonis Skrzypek", "Świadek", "Inkwizycja z 11/18 VII 1689")
    ]),
    ("Szymon", "Turek", "", "Kraśnik", "Mąż Agnieszki Jurkówny w sporze ze Stanisławem Taraszkiem o dział po matce (1689)", [
        w(57, 1689, "Simon Turek", "Powód", "Sprawa z 11/18 VII 1689")
    ]),
    ("Agnieszka", "Jurkówna", "", "Kraśnik", "Żona Szymona Turka, współpowódka przeciw Stanisławowi Taraszkowi (1689)", [
        w(57, 1689, "Agnes Jurkówna Consors Simonis Turek", "Powódka", "Sprawa z 11/18 VII 1689")
    ]),
    ("Maryna", "Lionikowa", "Liorikowa?", "Kraśnik", "Powódka przeciw Wojciechowi Wawrzkowi i Marcinowi Lionikowi o 12 zł spadku (1689)", [
        w(58, 1689, "H. Maryna Lionikowa [Liorikowa?]", "Powódka", "Dekret z VII 1689"),
        w(59, 1689, "H. Maryna Lionikowa", "Powódka", "Dublet karty fol. 26r")
    ]),
    ("Wojciech", "Wawrzko", "Wawrzek?", "Kraśnik", "Sukcesor po Tomaszu Lioniku pozwany przez Marynę Lionikową i w sporze z Marcinem Lionikiem (1689)", [
        w(58, 1689, "H. Albertus Wawrzek [Wawrzko?]", "Pozwany", "Dekret Lioników"),
        w(59, 1689, "H. Albertus Wawrzek", "Pozwany", "Dublet karty fol. 26r"),
        w(63, 1689, "H. Albertus Wawrzko", "Powód", "Sprawa z Marcinem Lionikiem 27 VII 1689"),
        w(64, 1689, "H. Albertus Wawrzko", "Powód", "Dublet karty fol. 28r")
    ]),
    ("Marcin", "Lionik", "", "Kraśnik", "Sukcesor Tomasza Lionika w sporach majątkowych (1689)", [
        w(58, 1689, "Martinus Lionik", "Pozwany", "Dekret Lioników"),
        w(59, 1689, "Martinus Lionik", "Pozwany", "Dublet karty fol. 26r"),
        w(63, 1689, "H. Martinus Lionik", "Pozwany", "Sprawa z Wojciechem Wawrzkiem"),
        w(64, 1689, "H. Martinus Lionik", "Pozwany", "Dublet karty fol. 28r")
    ]),
    ("Jakub", "Lis", "", "Kraśnik / Budzyń", "Pozwany przez Marynę o zajście w łaźni (1689)", [
        w(58, 1689, "Iacobus Lis", "Pozwany", "Dekret z VII 1689"),
        w(59, 1689, "Iacobus Lis", "Pozwany", "Dublet karty fol. 26r")
    ]),
    ("Łukasz", "Feley", "Feleyczyk?", "Kraśnik", "Współpozwany w sprawie Maryny oraz pozwany przez Zofię Kuszczynę (1689)", [
        w(58, 1689, "Lucas Feley", "Pozwany", "Dekret z VII 1689"),
        w(59, 1689, "Lucas Feley", "Pozwany", "Dublet karty fol. 26r"),
        w(73, 1689, "H. Lucas Feley", "Pozwany", "Kontumacja z 3 X 1689")
    ]),
    ("Maciej", "Kępa", "Kępka?", "Kraśnik", "Manifestant przeciw Adamowi Pezykowi i powód o zagrodę ojcowską (1689)", [
        w(58, 1689, "H. Mathias Kępa", "Manifestant", "Manifestacja z VII 1689"),
        w(59, 1689, "H. Mathias Kępa", "Manifestant", "Dublet karty fol. 26r"),
        w(61, 1689, "H. Mathias Kępka", "Powód", "Sprawa z Adamem Pezykiem 22 VII 1689"),
        w(62, 1689, "H. Mathias Kępka", "Powód", "Sprawa z 27 VII 1689")
    ]),
    ("Jan", "Sado", "", "Budzyń", "Mieszkaniec Budzynia zgłaszający zaginięcie pieniędzy na drodze do Kraśnika (1689)", [
        w(60, 1689, "H. Ioannes Sado", "Poszkodowany", "Śledztwo z 22 VII 1689")
    ]),
    ("Krzysztof", "Sado", "", "Budzyń", "Świadek z Budzynia w sprawie zagubionych pieniędzy Jana Sado (1689)", [
        w(60, 1689, "Pracowity Krzysztof Sado z Budzynia", "Świadek", "Śledztwo z 22 VII 1689")
    ]),
    ("Stanisław", "Skubik", "", "Budzyń / Kraśnik", "Świadek w sprawie zagubionych pieniędzy Jana Sado (1689)", [
        w(60, 1689, "Pracowity Stanisław Skubik", "Świadek", "Śledztwo z 22 VII 1689")
    ]),
    ("Tomasz", "Bębik", "Bebik?", "Kraśnik", "Powód przeciw Andrzejowi Pankowi, Wojciechowi Skrypkowi i Wojciechowi Wróblowi (1689)", [
        w(60, 1689, "H. Thomas Bębik", "Powód", "Sprawa z 22 VII 1689"),
        w(61, 1689, "H. Thomas Bębik", "Pozwany", "Sprawa Panka"),
        w(62, 1689, "H. Thomas Bębik", "Powód", "Sprawy z 27 VII 1689"),
        w(65, 1689, "Thomas Bębik", "Powód", "Sprawa z 29 VII 1689")
    ]),
    ("[N.N.]", "Aftyka", "", "Kraśnik", "Żydówka zeznająca na rzecz Tomasza Bębika przeciw Andrzejowi Pankowi (1689)", [
        w(60, 1689, "Niewierna Żydówka Aftyka", "Świadek", "Inkwizycja Bębika 22 VII 1689")
    ]),
    ("Mikołaj", "Kępka", "", "Kraśnik", "Współpozwany z Tomaszem Bębikiem przez Andrzeja Panka o 12 zł (1689)", [
        w(61, 1689, "Nicolaus Kępka", "Pozwany", "Sprawa z 22 VII 1689")
    ]),
    ("Tomasz", "Karpiński", "Karpbrat?", "Kraśnik", "Pozwany przez Jana Smoka o 1 zł długu (1689)", [
        w(61, 1689, "H. Thomas Karpiński [Karpbrat?]", "Pozwany", "Sprawa z 22 VII 1689")
    ]),
    ("Maryna", "Szerybratowa", "Łyżkowa?", "Kraśnik", "Wdowa po Marcinie Szerybracie skarżąca Wojciecha Wardęgę o zaoranie kapusty (1689)", [
        w(61, 1689, "H. Maryna olim Martini Szerybrat Consors", "Powódka", "Sprawa z 22 VII 1689")
    ]),
    ("Szymon", "Paszyka", "", "Kraśnik", "Syn śp. Tomasza Paszyki pobity przez Kacpra Stanisławowa (1689)", [
        w(61, 1689, "H. Simon Paszyka", "Poszkodowany", "Obdukcja z 22 VII 1689")
    ]),
    ("Kacper", "Stanisławów", "Kasperek?", "Kraśnik", "Obwiniony o pobicie Szymona Paszyki (1689)", [
        w(61, 1689, "Kacper Stanisławów [Kasperek?]", "Obwiniony", "Obdukcja z 22 VII 1689")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Ławnik przeprowadzający obdukcje ran w lipcu–październiku 1689 r.", [
        w(61, 1689, "Paweł Słomkowski przysięgły", "Ławnik (obdukcja)", "Obdukcja Szymona Paszyki"),
        w(66, 1689, "Paweł Słomkowski", "Ławnik (wizja)", "Wizja Macieja Lotta"),
        w(72, 1689, "F. Paulus Słomkowski Scabinus Senior", "Senior ławników / Powód", "Sprawa z Mateuszem Lisiem"),
        w(74, 1689, "Paweł Słomkowski Ławnik", "Ławnik (obdukcja)", "Obdukcja Stanisława Deraka")
    ]),
    ("Stanisław", "Skurzkiewicz", "Skurkiewicz?", "Kraśnik", "Ławnik przeprowadzający obdukcję Szymona Paszyki (1689)", [
        w(61, 1689, "Stanisław Skurzkiewicz przysięgły", "Ławnik (obdukcja)", "Obdukcja Szymona Paszyki")
    ]),
    ("[N.N.]", "Krakowiak", "", "Kraśnik", "Powód przeciw Dubayczykowi o wydanie krów (1689)", [
        w(62, 1689, "H. Krakowiak", "Powód", "Sprawa z 27 VII 1689")
    ]),
    ("Wojciech", "Skrypek", "Skrzypek?", "Kraśnik", "Pozwany przez Tomasza Bębika o szkodę (1689)", [
        w(62, 1689, "Albertus Skrypek [Skrzypek?]", "Pozwany", "Sprawa z 27 VII 1689")
    ]),
    ("Wojciech", "Wróbel", "Wróblewski?", "Kraśnik", "Pozwany przez Tomasza Bębika (1689)", [
        w(62, 1689, "Albertus Wróbel [Wróblewski?]", "Pozwany", "Sprawa z 27 VII 1689")
    ]),
    ("Paweł", "Chrzanowski", "", "Kraśnik (szlachcic)", "Powód przeciw Stanisławowi Łazowskiemu o zastaw (1689)", [
        w(63, 1689, "Paulus Chrzanowski", "Powód", "Sprawa z 27 VII 1689"),
        w(64, 1689, "Paulus Chrzanowski", "Powód", "Dublet karty fol. 28r")
    ]),
    ("Stanisław", "Łazowski", "Łazuk?", "Kraśnik", "Pozwany przez Pawła Chrzanowskiego o zastawoną rzecz (1689)", [
        w(63, 1689, "Stanislaus Łazowski", "Pozwany", "Sprawa z 27 VII 1689"),
        w(64, 1689, "Stanislaus Łazowski", "Pozwany", "Dublet karty fol. 28r")
    ]),
    ("Marcin", "Rymarczyk", "", "Kraśnik", "Wnioskodawca inkwizycji o bójkę z Żydem Rubinkiem o jęczmień (1689)", [
        w(63, 1689, "H. Martinus Rymarczyk", "Wnioskodawca / Poszkodowany", "Inkwizycja z 27 VII 1689"),
        w(64, 1689, "Martinus Rymarczyk", "Poszkodowany", "Dublet karty fol. 28r")
    ]),
    ("[N.N.]", "Rubinek", "", "Kraśnik", "Żyd kraśnicki w bójce z Marcinem Rymarczykiem o jęczmień (1689)", [
        w(63, 1689, "Rubinek Żyd Kraśnicki", "Sprawca / Uczestnik bójki", "Inkwizycja z 27 VII 1689"),
        w(64, 1689, "Rubinek Żyd", "Uczestnik bójki", "Dublet karty fol. 28r")
    ]),
    ("[N.N.]", "Ciosek", "Czyżek?", "Kraśnik", "Powód w dekrecie przeciw Tomaszowi Dudkowi (1689)", [
        w(65, 1689, "Ciosek [Czyżek?]", "Powód", "Dekret z VII 1689")
    ]),
    ("Wojciech", "Bernatowicz", "", "Kraśnik / Popkowice", "Rektor szkoły dochodzący 13 zł za dzwonne od Śmigłowej (1689)", [
        w(65, 1689, "H. Albertus Bernatowicz Rector Scholae", "Rektor szkoły / Powód", "Sprawa z 29 VII 1689")
    ]),
    ("[N.N.]", "Śmigłowa", "Śmiłowa?", "Kraśnik", "Pozwana przez rektora szkoły Wojciecha Bernatowicza o 13 zł za dzwonne (1689)", [
        w(65, 1689, "H. Śmigłowa [Śmiłowa?]", "Pozwana", "Sprawa z 29 VII 1689")
    ]),
    ("Jan", "Badzik", "", "Stróża", "Włodarz ze wsi Stróży skarżący mieszczan kraśnickich o szkody w zbożu (1689)", [
        w(65, 1689, "H. Ioannes Badzik Włodarz de Stróża", "Włodarz / Powód", "Sprawa z 29 VII 1689")
    ]),
    ("Jan", "Knycal", "Knycak?", "Kraśnik", "Pozwany przez włodarzza ze Stróży o szkody w zbożu (1689)", [
        w(65, 1689, "H. Ioannes Knycal [Knycak?]", "Pozwany", "Sprawa gromady Stróża")
    ]),
    ("Stanisław", "Decyk", "", "Kraśnik", "Pozwany przez włodarzza ze Stróży o szkody w zbożu (1689)", [
        w(65, 1689, "Stanislaus Decyk", "Pozwany", "Sprawa gromady Stróża")
    ]),
    ("Jakub", "Bębik", "", "Kraśnik", "Pozwany przez włodarzza ze Stróży o szkody w zbożu (1689)", [
        w(65, 1689, "Iacobus Bębik", "Pozwany", "Sprawa gromady Stróża")
    ]),
    ("Michał", "Szokomski", "", "Kraśnik", "Pozwany przez włodarzza ze Stróży o szkody w zbożu (1689)", [
        w(65, 1689, "Michael Szokomski", "Pozwany", "Sprawa gromady Stróża")
    ]),
    ("Tomasz", "Witobek", "", "Kraśnik", "Powód przeciw Wojciechowi Grymkowi i Jakubowi Wróblowi (1689)", [
        w(65, 1689, "H. Thomas Witobek", "Powód", "Sprawa z 29 VII 1689")
    ]),
    ("Wojciech", "Grymek", "", "Kraśnik", "Pozwany przez Tomasza Witobka (1689)", [
        w(65, 1689, "Albertus Grymek", "Pozwany", "Sprawa z 29 VII 1689")
    ]),
    ("Jakub", "Wróbel", "", "Kraśnik", "Pozwany przez Tomasza Witobka (1689)", [
        w(65, 1689, "Iacobus Wróbel", "Pozwany", "Sprawa z 29 VII 1689")
    ]),
    ("Jan", "Radka", "Rączka?", "Kraśnik", "Świadek na rzecz Wojciecha Wardęgi (1689)", [
        w(66, 1689, "H. Ioannes Radka [Rączka?]", "Świadek", "Inkwizycja Wojciecha Wardęgi")
    ]),
    ("Grzegorz", "Bębik", "", "Kraśnik", "Świadek na rzecz Jakuba Wardęgi (1689)", [
        w(66, 1689, "H. Gregorius Bębik", "Świadek", "Inkwizycja Jakuba Wardęgi")
    ]),
    ("Mateusz", "Siwiec", "", "Kraśnik", "Przedmieszczanin kraśnicki pobity przez Jana Koszyka z Budzynia (1689)", [
        w(66, 1689, "H. Mathias Siwiec Anteurbanus Crasnicensis", "Poszkodowany", "Obdukcja z 1 VIII 1689")
    ]),
    ("Jan", "Koszyk", "Kozioł?", "Budzyń", "Mieszkaniec Budzynia obwiniony o pobicie Mateusza Siwca (1689)", [
        w(66, 1689, "Laboriosus Ioannes Koszyk [Kozioł?] de Budzyń", "Obwiniony", "Obdukcja z 1 VIII 1689")
    ]),
    ("Maciej", "Lotta", "Lott?, Koszyk", "Kraśnik", "Mieszczanin obdukowany w domu po pobiciu przez zięcia (1689)", [
        w(66, 1689, "Mathias Lotta als Koszyk", "Poszkodowany", "Wizja z 1 VIII 1689")
    ]),
    ("Elżbieta", "Łyskówna", "", "Batorz", "Wdowa po śp. Bartłomieju Łysce ze wsi Batorza w sporze z Żydem Szmulem Lejbowiczem (1689)", [
        w(67, 1689, "Pracowita Elżbieta Bartłomieja Łyski ze wsi Batorza pozostała wdowa", "Powódka", "Sprawa z 12 VIII 1689")
    ]),
    ("Szmul", "Lejbowicz", "Sanderowicz?", "Kraśnik", "Żyd kraśnicki pozwany przez wdowę Elżbietę z Batorza (1689)", [
        w(67, 1689, "Niewierny Szmul Lejbowicz [Sanderowicz?] Żyd Kraśnicki", "Pozwany", "Sprawa z 12 VIII 1689")
    ]),
    ("Stanisław", "Błaucz", "Bławicz?", "Kraśnik", "Testator wymieniony w nagłówku niewypełnionego testamentu (1689)", [
        w(67, 1689, "H. Stanislaus Błaucz [Bławicz?]", "Testator (nagłówek)", "Niewypełniony wpis z 1689 r.")
    ]),
    ("Erszko", "Lejbowicz", "Herszko?", "Kraśnik", "Żyd kraśnicki pozywający szlachcica Tabora z Radomyśla o kradzież koni (1689)", [
        w(68, 1689, "Infidus Erszko Lejbowicz [Herszko?]", "Powód", "Sprawa z 26 VIII 1689")
    ]),
    ("[N.N.]", "Tabor", "", "Radomyśl", "Szlachcic z miasteczka Radomyśla oskarżony o kradzież koni z pastwiska (1689)", [
        w(68, 1689, "Nobilis Tabor de Oppido Radomyśl", "Pozwany (szlachcic)", "Sprawa z 26 VIII 1689")
    ]),
    ("[N.N.]", "Abel", "", "Kraśnik", "Żyd kraśnicki składający manifestację przeciw Stanisławowi Baranowskiemu, Szymonowi Sroce i Stanisławowi Półchłopkowi (1689)", [
        w(68, 1689, "Infidelis Iudaeus Abel", "Manifestant", "Manifestacja z 26 VIII 1689"),
        w(71, 1689, "Infidelis Abel", "Protestant", "Protestacja z 26 IX 1689"),
        w(73, 1689, "Niewierny Żyd Abel", "Protestant", "Protestacja z 3 X 1689")
    ]),
    ("Stanisław", "Baranowski", "", "Kraśnik", "Pozwany w manifestacji Żyda Abla (1689)", [
        w(68, 1689, "Stanislaus Baranowski", "Pozwany", "Manifestacja z 26 VIII 1689")
    ]),
    ("Maryna", "Pietruszka", "", "Kraśnik", "Młoda panna obdukowana z ran na głowie i rękach zadanych przez Bartłomieja (1689)", [
        w(68, 1689, "Puella Maryna Pietruszka", "Poszkodowana", "Obdukcja z 5 IX 1689")
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Ławnik przeprowadzający obdukcję Maryny Pietruszki (1689)", [
        w(68, 1689, "Stanislaus Solecki Scabinus", "Ławnik (obdukcja)", "Obdukcja z 5 IX 1689")
    ]),
    ("Wojciech", "Nogaj", "Nogay", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Wydora (1689)", [
        w(69, 1689, "H. Albertus Nogay", "Pozwany", "Kontumacja z 12 IX 1689"),
        w(70, 1689, "H. Albertus Nogay", "Pozwany", "Kontumacja z 19 IX 1689")
    ]),
    ("[N.N.]", "Wydor", "", "Kraśnik", "Żyd kraśnicki pozywający licznych mieszczan o długi we wrześniu 1689 r.", [
        w(69, 1689, "Infidelis Wydor", "Powód", "Kontumacje z 12 IX 1689"),
        w(70, 1689, "Infidelis Wydor", "Powód", "Kontumacje z 19 IX 1689")
    ]),
    ("Wawrzyniec", "Skubisz", "", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Wydora (1689)", [
        w(69, 1689, "H. Laurentius Skubisz", "Pozwany", "Kontumacja z 12 IX 1689")
    ]),
    ("Mateusz", "Wolak", "", "Kraśnik", "Pozwany kontumacyjnie z instancji Żyda Wydora (1689)", [
        w(69, 1689, "H. Mathaeus Wolak", "Pozwany", "Kontumacja z 12 IX 1689")
    ]),
    ("Sebastian", "Maziarzyk", "", "Kraśnik", "Pozwany z instancji Żyda Wydora o 3 zł długu (1689)", [
        w(69, 1689, "H. Sebastianus Maziarzyk", "Pozwany", "Kontumacja z 12 IX 1689")
    ]),
    ("Paweł", "Morawski", "", "Kraśnik (szlachcic)", "Szlachcic manifestujący z żoną Katarzyną Dudekówną przeciw Zuzannie Słowikowej (1689)", [
        w(69, 1689, "Ingenuus Paulus Morawski", "Manifestant (szlachcic)", "Manifestacja z 12 IX 1689")
    ]),
    ("Katarzyna", "Dudekówna", "", "Kraśnik", "Żona szlachcica Pawła Morawskiego w sporze z Zuzanną Słowikową (1689)", [
        w(69, 1689, "Catharina Dudekówna Consors Pauli Morawski", "Manifestantka", "Manifestacja z 12 IX 1689")
    ]),
    ("Zuzanna", "Słowikowa", "", "Kraśnik", "Pozwana przez Pawła Morawskiego i Katarzynę Dudekównę o zniewagę i kradzież (1689)", [
        w(69, 1689, "Zuzanna Słowikowa", "Pozwana", "Manifestacja z 12 IX 1689")
    ]),
    ("Jakub", "Rymarczykowicz", "", "Urzędów / Budzyń", "Mieszczanin dochodzący 24 zł długu po Wawrzyńcu Rymarczyku od Marcina Szymanowczyka (1689)", [
        w(69, 1689, "H. Iacobus Rymarczykowicz", "Powód", "Sprawa z 16 IX 1689"),
        w(70, 1689, "Iacobus Rymarczykowicz", "Powód", "Dekret z 16 IX 1689")
    ]),
    ("Marcin", "Szymanowczyk", "", "Kraśnik", "Przedmieszczanin kraśnicki pozwany przez Jakuba Rymarczykowicza o 24 zł (1689)", [
        w(69, 1689, "H. Martinus Szymanowczyk Anteurbanus Crasnicensis", "Pozwany", "Sprawa z 16 IX 1689"),
        w(70, 1689, "Martinus Szymanowczyk", "Pozwany", "Dekret z 16 IX 1689")
    ]),
    ("Wawrzyniec", "Rymarczyk", "", "Kraśnik", "Zmarły lub poprzedni posiadacz wierzytelności 24 zł (wzm. 1689)", [
        w(69, 1689, "Wawrzyniec Rymarczyk", "Poprzednik wierzytelności (wzm.)", "Sprawa Rymarczykowicza")
    ]),
    ("[N.N.]", "Weronika", "", "Kraśnik", "Mieszkanka w sporach z Zuzanną oraz Andrzejem i Reginą Łożeńskimi (1689)", [
        w(70, 1689, "H. Weronika", "Powódka / Strona dekretu", "Sprawy z 16–19 IX 1689")
    ]),
    ("[N.N.]", "Zuzanna", "Zuzikowa?", "Kraśnik", "Pozwana przez Weronikę o dług za chleb (1689)", [
        w(70, 1689, "H. Zuzanna [Zuzikowa?]", "Pozwana", "Sprawa z 16 IX 1689")
    ]),
    ("Andrzej", "Łożeński", "", "Kraśnik", "Mąż Reginy Łożeńskiej stający do przysięgi w sprawie przeciw Weronice (1689)", [
        w(70, 1689, "H. Andreas Łożeński", "Przysięgający / Strona dekretu", "Dekret z 19 IX 1689")
    ]),
    ("Regina", "Łożeńska", "", "Kraśnik", "Żona Andrzeja Łożeńskiego składająca przysięgę przeciw Weronice (1689)", [
        w(70, 1689, "Regina Łożeńska", "Przysięgająca", "Dekret z 19 IX 1689")
    ]),
    ("Andrzej", "Maciej", "Małysz?", "Kraśnik", "Pozwany przez Żyda Wydora o 2 zł (1689)", [
        w(70, 1689, "H. Andreas Maciej [Małysz?]", "Pozwany", "Kontumacja z 19 IX 1689")
    ]),
    ("[N.N.]", "Dubayczykowa", "", "Kraśnik", "Matka Jakuba Dubayczyka pozwana z synem przez Żyda Jakuba Koptoma o 30 zł 15 gr (1689)", [
        w(71, 1689, "H. Dubayczykowa", "Pozwana", "Kontumacja z IX 1689")
    ]),
    ("Jakub", "Koptom", "", "Kraśnik", "Żyd pozywający Dubayczykową i Jakuba o 30 zł 15 gr (1689)", [
        w(71, 1689, "Infidelis Iacobus Koptom", "Powód", "Kontumacja z IX 1689")
    ]),
    ("Szymon", "Sroka", "Szczepanowicz?", "Kraśnik", "Pozwany przez Żyda Abla o obelgi i zaczepki (1689)", [
        w(71, 1689, "Simon Sroka [Szczepanowicz?]", "Pozwany", "Protestacja z 26 IX 1689")
    ]),
    ("Stanisław", "Derak", "Dera?", "Kraśnik", "Mieszczanin w sprawach o pobicie na jarmarku, z Żydem Juchimem i Andrzejem Jaskowiczem (1689)", [
        w(71, 1689, "H. Stanislaus Derak [Dera?]", "Powód", "Sprawa z 26 IX 1689"),
        w(74, 1689, "uczciwy Stanisław Derak", "Poszkodowany", "Obdukcja z 5 X 1689"),
        w(75, 1689, "H. Stanislaus Derak", "Powód", "Sprawa z 7 X 1689")
    ]),
    ("Zofia", "Kępianka", "", "Kraśnik", "Córka Macieja Kępy, żona Sebastiana Turka, pozwana przez Adama Pezyka (1689)", [
        w(71, 1689, "H. Zophia Mathiae Kępa Filia", "Pozwana", "Sprawa z 29 IX 1689")
    ]),
    ("Sebastian", "Turek", "Kudyk?", "Kraśnik", "Mąż Zofii Kępianki wzmiankowany w pozwie Adama Pezyka (1689)", [
        w(71, 1689, "H. Sebastianus Turek [Kudyk?]", "Mąż pozwanej (wzm.)", "Sprawa z 29 IX 1689")
    ]),
    ("Szymon", "Madeyek", "Madeyczyk?", "Kraśnik", "Powód przeciw Adamowi Złotnikowi (1689)", [
        w(72, 1689, "H. Simon Madeyek [Madeyczyk?]", "Powód", "Sprawa z 30 IX 1689"),
        w(73, 1689, "Simon Madeyek", "Powód", "Kontumacja z 3 X 1689")
    ]),
    ("Zofia", "Młynarczykowska", "", "Kłodnica", "Mieszkanka Kłodnicy, pierwszy świadek w sprawie Pezyka z Kępą (1689)", [
        w(72, 1689, "H. Zophia Młynarczykowska de Villa Kłodnica", "Świadek", "Inkwizycja z 30 IX 1689")
    ]),
    ("Jadwiga", "Batczyna", "Buteżyna?", "Kraśnik", "Drugi świadek w sprawie Pezyka z Kępą (1689)", [
        w(72, 1689, "H. Hedvigis Buteżyna [Batczyna?]", "Świadek", "Inkwizycja z 30 IX 1689")
    ]),
    ("Tomasz", "Szymański", "", "Kraśnik", "Trzeci świadek w sprawie Pezyka z Kępą (1689)", [
        w(72, 1689, "H. Thomas Szymański", "Świadek", "Inkwizycja z 30 IX 1689")
    ]),
    ("Mateusz", "Lis", "", "Kraśnik", "Pozwany przez seniora ławników Pawła Słomkowskiego o wypasienie potrawu (1689)", [
        w(72, 1689, "H. Mathias Lis", "Pozwany", "Sprawa z 30 IX 1689")
    ]),
    ("Zofia", "Kuszczyna", "", "Kraśnik", "Powódka w kontumacji przeciw Łukaszowi Feleyowi (1689)", [
        w(73, 1689, "H. Zophia Kuszczyna", "Powódka", "Kontumacja z 3 X 1689")
    ]),
    ("Stanisław", "Półchłopek", "", "Kraśnik", "Pozwany w protestacji Żyda Abla o pobicie na ulicy (1689)", [
        w(73, 1689, "Stanisław Półchłopek", "Obwiniony", "Protestacja z 3 X 1689")
    ]),
    ("[N.N.]", "Lewek", "", "Kraśnik", "Żyd kraśnicki w bójce w gospodzie z szewcem Sebastianem Dudkowiczem (1689)", [
        w(73, 1689, "Niewierny Żyd Lewek", "Protestant / Obwiniony", "Protestacje z 3 X 1689")
    ]),
    ("Sebastian", "Dudkowicz", "Dudek?", "Kraśnik", "Szewc kraśnicki w bójce w gospodzie z Żydem Lewkiem (1689)", [
        w(73, 1689, "Uczciwy Sebastian Dudkowicz [Dudek?] Szewc", "Obwiniony / Poszkodowany", "Obdukcja i protestacja z 3 X 1689")
    ]),
    ("[N.N.]", "Wolski", "", "Kraśnik (szlachcic)", "Szlachcic manifestujący przeciw Aleksandrowi Trzcieńskiemu o zranienie szablą na jarmarku (1689)", [
        w(74, 1689, "Nobilis P. Wolski", "Manifestant / Poszkodowany", "Manifestacja z 5 X 1689")
    ]),
    ("Aleksander", "Trzcieński", "Trzciński?", "Chruślina", "Szlachcic oskarżony o napaść z szablą na pana Wolskiego na jarmarku w Kraśniku (1689)", [
        w(74, 1689, "Nobilis Alexander Trzcieński [Trzciński?] de Chruślina", "Obwiniony (szlachcic)", "Manifestacja z 5 X 1689")
    ]),
    ("[N.N.]", "Juchim", "", "Kraśnik", "Żyd obwiniony o pobicie Stanisława Deraka (1689)", [
        w(74, 1689, "Żyd Juchim", "Obwiniony", "Obdukcja z 5 X 1689")
    ]),
    ("Jan", "Soból", "", "Kraśnik", "Ławnik przeprowadzający obdukcję ran Stanisława Deraka (1689)", [
        w(74, 1689, "Jan Soból Ławnik", "Ławnik (obdukcja)", "Obdukcja z 5 X 1689")
    ]),
    ("Grzegorz", "Gucki", "Jan Gucki?", "Kraśnik", "Rajca kraśnicki ciężko pobity na ulicy przez szlachcica Jana Błędowskiego (1689)", [
        w(75, 1689, "Famatus Gregorius Gucki Consul", "Rajca / Poszkodowany", "Protestacja z 7 X 1689")
    ]),
    ("Jan", "Błędowski", "Błędzki?", "Kraśnik (szlachcic)", "Urodzony szlachcic oskarżony o napaść i zranienie rajcy Grzegorza Guckiego (1689)", [
        w(75, 1689, "Urodzony Pan Jan Błędowski [Błędzki?]", "Obwiniony (szlachcic)", "Protestacja z 7 X 1689")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Były rajca dochodzący 25 zł od Wojciecha Szymańskiego i Wojciecha Kuby (1689)", [
        w(75, 1689, "F. Stanislaus Nawrocki Civis & Consul", "Powód", "Sprawa z 7 X 1689")
    ]),
    ("Wojciech", "Szymański", "", "Kraśnik", "Pozwany wraz z Wojciechem Kubą przez Stanisława Nawrockiego o 25 zł (1689)", [
        w(75, 1689, "H. Albertus Szymański", "Pozwany", "Sprawa z 7 X 1689")
    ]),
    ("Wojciech", "Kuba", "Kubicki?", "Kraśnik", "Współpozwany z Wojciechem Szymańskim o 25 zł przez Stanisława Nawrockiego (1689)", [
        w(75, 1689, "Albertus Kuba [Kubicki?]", "Pozwany", "Sprawa z 7 X 1689")
    ]),
    ("Andrzej", "Jaskowicz", "", "Kraśnik", "Pozwany przez Stanisława Deraka o pobicie na przedmieściu (1689)", [
        w(75, 1689, "H. Andreas Jaskowicz", "Pozwany", "Sprawa z 7 X 1689")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part3.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j25_part3.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
