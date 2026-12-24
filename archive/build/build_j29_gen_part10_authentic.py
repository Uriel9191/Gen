#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 10 (skany #1-#250) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part9.json z wpisami ze skanów #226-#250,
tworzy gen_data_j29_part10.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part10.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {}
by_name_loose = {}
for p in gen_data:
    by_key[(p["imie"], p["nazwisko"], p["miejsce"])] = p
    by_name_loose[(p["imie"].lower(), p["nazwisko"].lower())] = p


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko, miejsce)
    target = by_key.get(key) or by_name_loose.get((imie.lower(), nazwisko.lower()))
    if target is not None:
        p = target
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
            p["zakres_lat"] = f"{years[0]}" if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1719–1740")
        new_rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "skany_list": skany_list,
            "zakres_lat": zakres,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(new_rec)
        by_key[key] = new_rec
        by_name_loose[(imie.lower(), nazwisko.lower())] = new_rec


def w(skan, rok, rola, kategoria):
    return {"skan": skan, "rok": str(rok), "rola": rola, "kategoria": kategoria}


# #226–#227
merge_or_add("Agnieszka", "Woytowiczka Tyrawska", "Tyrawska, Agnieszka Woytowiczka Tyrawska", "Kraśnik", "mieszczka", [
    w(226, 1734, "sprzedająca ogród Foxowski na spłatę podymnego", "Rezygnacja ogrodu"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzej Sadowski", "Kraśnik", "mieszczanin, zięć Tyrawskiej, pisarz miejski", [
    w(226, 1734, "zięć Tyrawskiej współsprzedający ogród Foxowski", "Rezygnacja ogrodu"),
    w(231, 1735, "pisarz miejski przy intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "pisarz miejski przy intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "pisarz miejski przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
])
merge_or_add("Helena", "Tyrawianka", "Tyrawianka, Helena Tyrawianka", "Kraśnik", "żona Andrzeja Sadowskiego", [
    w(226, 1734, "współsprzedająca ogród Foxowski z mężem Andrzejem Sadowskim", "Rezygnacja ogrodu"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "właściciel ogrodu, przeor bracki", [
    w(226, 1734, "właściciel ogrodu graniczącego z ogrodem Foxowskim", "Sąsiedztwo"),
    w(244, 1737, "przeor Bractwa Różańcowego przy pożyczce dla Kopca", "Zapis bracki"),
])
merge_or_add("Wawrzyniec", "Paździoch", "Paździoch [? / Pazdyta], Wawrzyniec Paździoch [? / Pazdyta]", "Kraśnik", "właściciel ogrodu", [
    w(226, 1734, "właściciel ogrodu graniczącego z ogrodem Foxowskim", "Sąsiedztwo"),
])
merge_or_add("Wojciech", "Piasecki", "Piasecki, Wojciech Piasecki", "Kraśnik", "były właściciel ogrodu", [
    w(226, 1734, "dawny właściciel sąsiedniego ogrodu (quondam)", "Sąsiedztwo"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimierz Barankowicz", "Kraśnik", "wierzyciel zastawny", [
    w(226, 1734, "trzymający ogród Foxowski w zastawie za 37 zł", "Zastaw"),
    w(227, 1734, "odbiorca spłaty zastawu przy sprzedaży ogrodu Foxowskiego", "Intromisja"),
])
merge_or_add("Stanisław", "Tyszowski", "Tyszowski, Stanisław Tyszowski", "Kraśnik", "nieboszczyk", [
    w(226, 1734, "były zastawca ogrodu Foxowskiego za 30 zł", "Zastaw"),
])
merge_or_add("Tomasz", "Tyrawski", "Tyrawski, Tomasz Tyrawski", "Kraśnik", "mieszczanin kraśnicki", [
    w(226, 1734, "pobierający 9 zł na swą potrzebę z zastawu ogrodu", "Zastaw"),
])
merge_or_add("N.", "Boruchowa", "Boruchowa, Boruchowa (Żydówka)", "Kraśnik", "szynkarka/wierzycielka", [
    w(226, 1734, "odbiorczyni zapłaty 3 zł za miód z zastawu Tyrawskiego", "Dług"),
])
merge_or_add("Stanisław", "Myśliwiec", "Myśliwiec, Stanisław Myśliwiec", "Kraśnik", "mieszczanin kraśnicki", [
    w(226, 1734, "nabywca ogrodu Foxowskiego za 70 zł i 10 kóp", "Rezygnacja ogrodu"),
])
merge_or_add("Anna", "Myśliwcowa", "Myśliwcowa, Anna Myśliwcowa", "Kraśnik", "żona Stanisława Myśliwca", [
    w(226, 1734, "współnabywczyni ogrodu Foxowskiego", "Rezygnacja ogrodu"),
])
merge_or_add("Andrzej", "Zdybiowicz", "Zdybiowicz, Andrzej Zdybiowicz", "Kraśnik", "prezydent, burmistrz kraśnicki", [
    w(227, 1734, "prezydent przy intromisji ogrodu Foxowskiego", "Intromisja"),
    w(230, 1735, "burmistrz obecny przy zapisie Wigdora Markowicza", "Zapis"),
    w(231, 1735, "burmistrz przy intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "burmistrz przy intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "burmistrz przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(227, 1734, "burmistrz przy intromisji ogrodu Foxowskiego", "Intromisja"),
    w(230, 1735, "burmistrz obecny przy zapisie Wigdora Markowicza", "Zapis"),
    w(231, 1735, "burmistrz przy intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "burmistrz przy intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "burmistrz przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
    w(238, 1737, "burmistrz nabywający część niwki Buczyńskiej za 24 złp", "Sprzedaż niwki"),
    w(239, 1737, "nabywca niwki Buczyńskiej (dublet skanu #238)", "Dublet mikrofilmowy"),
    w(240, 1737, "spłacający 60 zł zastawu na niwce Piaseckiego Janowi Fijałkowiczowi", "Kwitacja"),
    w(241, 1737, "strona kwitowana przez Jana Fijałkowicza", "Kwitacja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz", "Kraśnik", "ławnik kraśnicki", [
    w(227, 1734, "ławnik przy intromisji ogrodu Foxowskiego", "Intromisja"),
])
merge_or_add("Mikołaj", "Okun", "Okun, Mikołaj Okun", "Kraśnik", "ławnik kraśnicki", [
    w(227, 1734, "ławnik przy intromisji ogrodu Foxowskiego", "Intromisja"),
    w(231, 1735, "ławnik przy intromisji placu Eliaszowiczów", "Intromisja"),
])
merge_or_add("Józef", "Laszkowicz", "Laszkowicz, Józef Laszkowicz", "Kraśnik", "ławnik kraśnicki", [
    w(227, 1734, "ławnik przy intromisji ogrodu Foxowskiego", "Intromisja"),
    w(231, 1735, "ławnik przy intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "nabywca niwki Soleckiej na Podlesiu za 45 złp", "Sprzedaż niwki"),
    w(236, 1736, "ławnik przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
])
merge_or_add("Franciszek", "Kosidło", "Kosidło, Franciszek Kosidło", "Kraśnik", "ławnik kraśnicki", [
    w(227, 1734, "ławnik przy intromisji ogrodu Foxowskiego", "Intromisja"),
    w(231, 1735, "ławnik przy intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "ławnik przy intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "ławnik przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
])
merge_or_add("Andrzej", "Gawlik", "Gawlik, Andrzej Gawlik", "Kraśnik", "woźny miejski", [
    w(227, 1734, "woźny miejski dokonujący intromisji ogrodu Foxowskiego", "Intromisja"),
    w(231, 1735, "sługa miejski dokonujący intromisji placu Eliaszowiczów", "Intromisja"),
    w(233, 1735, "sługa miejski dokonujący intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "woźny miejski dokonujący intromisji domostwa Majera Eliaszowicza", "Intromisja"),
])
merge_or_add("N.", "Jaskowa", "Jaskowa, Żydówka Jaskowa", "Kraśnik", "mieszkanka Kraśnika", [
    w(227, 1734, "osoba, od której wybuchł wielki pożar Kraśnika 3 VI 1734 r.", "Kronika pożaru"),
])

# #228–#231
merge_or_add("Instytucja", "Pułk Moskiewski Nowotroiecki Dragonii Konnej", "Pułk Moskiewski Nowotroiecki Dragonii Konnej", "Kraśnik", "oddział wojskowy", [
    w(228, 1734, "oddział stacjonujący w Kraśniku podczas pożaru 3 VI 1734 r., oskarżony o rabunek sklepów", "Kronika pożaru"),
])
merge_or_add("Instytucja", "Konwent Świętego Augustyna", "Konwent Świętego Augustyna", "Kraśnik", "zgromadzenie zakonne", [
    w(228, 1734, "konwent kraśnicki, którego jeden ksiądz zginął w pożarze 3 VI 1734 r.", "Kronika pożaru"),
])
merge_or_add("Wigdor", "Markowicz", "Markowicz, Wigdor Markowicz", "Kraśnik", "starozakonny obywatel kraśnicki", [
    w(228, 1735, "zeznający w sprawie zapisu placu pustego", "Zapis żydowski"),
    w(229, 1735, "kasujący zapis córce Szarze i zapisujący plac synowi Szmulowi", "Kasacja zapisu"),
    w(230, 1735, "podpisujący akt przekazania placu synowi Szmulowi", "Zapis"),
])
merge_or_add("Szarra", "Wigdorówna", "Wigdorówna, Szarra Wigdorówna", "Kraśnik", "zmarła córka Wigdora Markowicza", [
    w(229, 1735, "zmarła przed ojcem obdarowana z 1730 r., której zapis skasowano", "Kasacja zapisu"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik / Janów", "ekonom generalny Ordynacji Zamoyskiej", [
    w(229, 1735, "wystawca konsensu dla Szmula Wigdorowicza", "Konsens"),
    w(232, 1735, "wystawca konsensu z 11 XII 1735 r. dla Lewka Eliaszowicza", "Konsens"),
    w(242, 1737, "wspomniany w sporze o wyderkaf Leyby Herszkowicza", "Dekret rabinacki"),
    w(243, 1737, "wspomniany w dekrecie rabinackim (dublet skanu #242)", "Dublet mikrofilmowy"),
])
merge_or_add("Szmul", "Wigdorowicz", "Wigdorowicz, Szmul Wigdorowicz", "Kraśnik", "syn Wigdora Markowicza", [
    w(229, 1735, "obdarowany placem przez ojca z obowiązkiem jego utrzymania", "Donacja"),
    w(230, 1735, "zobowiązany do spłaty dzieci zmarłej siostry według taksy", "Zapis"),
])
merge_or_add("Mosiek", "Karcznik", "Karcznik [? / Karczmarz], Mosiek Karcznik [? / Karczmarz]", "Kraśnik", "były właściciel domostwa", [
    w(229, 1735, "dawny sprzedawca domostwa rodzinie Markowiczów", "Wzmianka"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczyński", "Kraśnik", "burmistrz kraśnicki", [
    w(230, 1735, "burmistrz obecny przy zapisie Wigdora Markowicza", "Zapis"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Szymon Marszałek", "Kraśnik", "burmistrz kraśnicki", [
    w(230, 1735, "burmistrz obecny przy zapisie Wigdora Markowicza", "Zapis"),
    w(233, 1735, "burmistrz przy intromisji niwki Soleckiej", "Intromisja"),
    w(236, 1736, "burmistrz przy intromisji domostwa Majera Eliaszowicza", "Intromisja"),
    w(238, 1737, "sprzedający część niwki Buczyńskiej Szymonowi Frankiewiczowi za 24 złp", "Sprzedaż niwki"),
    w(239, 1737, "sprzedawca niwki Buczyńskiej (dublet skanu #238)", "Dublet mikrofilmowy"),
])
merge_or_add("Maryanna", "Zoruchowa", "Zoruchowa, Maryanna Zoruchowa, Zoruchowa", "Kraśnik", "starozakonna wdowa", [
    w(230, 1735, "sprzedająca plac pusty przy Bramie Lubelskiej za 800 złp", "Rezygnacja placu"),
    w(232, 1735, "poprzednia właścicielka placu nabytego przez Lewka Eliaszowicza", "Konsens"),
    w(234, 1736, "wspomniana jako zbywczyni placu Boszkowskiego za 800 zł", "Kwitacja"),
])
merge_or_add("Dawid", "Zoruchowicz", "Zoruchowicz, Dawid Zoruchowicz", "Kraśnik", "syn Maryanny Zoruchowej", [
    w(230, 1735, "współsprzedający plac przy Bramie Lubelskiej za 800 złp", "Rezygnacja placu"),
    w(234, 1736, "współzbywca placu Boszkowskiego", "Kwitacja"),
])
merge_or_add("Herek", "Żyd", "Żyd, Herek Żyd", "Kraśnik", "sąsiad przy Bramie Lubelskiej", [
    w(230, 1735, "właściciel sąsiedniego placu przy Bramie Lubelskiej", "Sąsiedztwo"),
])
merge_or_add("Lewko", "Eliaszowicz", "Eliaszowicz, Lewko Eliaszowicz", "Kraśnik", "obywatel kraśnicki", [
    w(230, 1735, "współnabywca placu przy Bramie Lubelskiej za 800 złp", "Rezygnacja placu"),
    w(231, 1735, "współodbiorca intromisji placu poszerzonego do 19 łokci", "Intromisja"),
    w(232, 1735, "odbiorca konsensu na budowę domu przy Bramie Lubelskiej", "Konsens"),
    w(234, 1736, "kwitowany przez brata Majera ze spłaty udziału w placu Boszkowskim", "Kwitacja"),
    w(235, 1736, "właściciel sąsiedniego domu przy ul. Lubelskiej", "Sąsiedztwo"),
])
merge_or_add("Majer", "Eliaszowicz", "Eliaszowicz, Majer Eliaszowicz", "Kraśnik", "obywatel kraśnicki", [
    w(230, 1735, "współnabywca placu przy Bramie Lubelskiej za 800 złp", "Rezygnacja placu"),
    w(231, 1735, "współodbiorca intromisji placu przy Bramie Lubelskiej", "Intromisja"),
    w(234, 1736, "kwitujący brata Lewka z odbioru wkładu na plac Boszkowski", "Kwitacja"),
    w(235, 1736, "nabywca domostwa po Herckowiczach przy ul. Lubelskiej za 881 zł 15 gr", "Sprzedaż domostwa"),
    w(236, 1736, "odbiorca intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
])
merge_or_add("Mirlla", "Markówna", "Markówna, Mirlla Markówna", "Kraśnik", "żona Lewka Eliaszowicza", [
    w(230, 1735, "współnabywczyni placu przy Bramie Lubelskiej", "Rezygnacja placu"),
    w(234, 1736, "kwitowana wraz z mężem Lewkiem przez Majera Eliaszowicza", "Kwitacja"),
])
merge_or_add("Cypra", "Anchelowiczówna", "Anchelowiczówna, Cypra Anchelowiczówna", "Kraśnik", "żona Majera Eliaszowicza", [
    w(230, 1735, "współnabywczyni placu przy Bramie Lubelskiej", "Rezygnacja placu"),
])
merge_or_add("Juda", "Zoruchowicz", "Zoruchowicz, Juda Zoruchowicz", "Kraśnik", "syn Maryanny Zoruchowej", [
    w(231, 1735, "nieobecny przy zapisie syn sprzedającej, którego roszczenia zabezpieczono", "Intromisja"),
])

# #232–#237
merge_or_add("Józef", "Guzowski", "Guzowski, Józef Guzowski", "Kraśnik", "wdowiec", [
    w(232, 1735, "zeznający o ubóstwie i długu żony na niwce Soleckiej", "Rezygnacja niwki"),
    w(233, 1735, "sprzedający niwkę Solecką Józefowi Laszkowiczowi za 45 złp", "Sprzedaż niwki"),
])
merge_or_add("Agnieszka", "Solecka", "Solecka, Agnieszka Soleczanka [Solecka]", "Kraśnik", "zmarła żona Józefa Guzowskiego", [
    w(232, 1735, "zmarła żona, która zadłużyła niwkę Solecką w chorobie", "Rezygnacja niwki"),
    w(233, 1735, "zmarła pierwotna właścicielka niwki Soleckiej", "Sprzedaż niwki"),
])
merge_or_add("Marcin", "Gwicki", "Gwicki, Marcin Gwicki", "Kraśnik / Podlesie", "właściciel niwki", [
    w(233, 1735, "sąsiad niwki Soleckiej na Podlesiu", "Sąsiedztwo"),
])
merge_or_add("Agnieszka", "z Biogajów", "z Biogajów, Agnieszka z Biogajów", "Kraśnik", "żona Józefa Laszkowicza", [
    w(233, 1735, "współnabywczyni niwki Soleckiej za 45 złp", "Sprzedaż niwki"),
])
merge_or_add("Cypra", "Hendzlowna", "Hendzlowna, Cypra Hendzlowna", "Kraśnik", "żona Majera Eliaszowicza", [
    w(234, 1736, "współkwitująca Lewka Eliaszowicza z wkładu na plac Boszkowski", "Kwitacja"),
    w(235, 1736, "współnabywczyni domostwa przy ul. Lubelskiej za 881 zł 15 gr", "Sprzedaż domostwa"),
    w(236, 1736, "współodbiorczyni intromisji domostwa przy ul. Lubelskiej", "Intromisja"),
])
merge_or_add("Zelman", "Herckowicz", "Herckowicz, Zelman Herckowicz", "Kraśnik", "obywatel kraśnicki", [
    w(235, 1736, "współsprzedający domostwo po rodzicach przy ul. Lubelskiej", "Sprzedaż domostwa"),
])
merge_or_add("Dawid", "Herckowicz", "Herckowicz, Dawid Herckowicz", "Kraśnik", "brat Zelmana", [
    w(235, 1736, "współsprzedający domostwo po rodzicach przy ul. Lubelskiej", "Sprzedaż domostwa"),
])
merge_or_add("Dobra", "Herckowiczówna", "Herckowiczówna, Dobra Herckowiczówna", "Kraśnik", "siostra Zelmana", [
    w(235, 1736, "współsprzedająca domostwo po rodzicach przy ul. Lubelskiej", "Sprzedaż domostwa"),
])
merge_or_add("Sulka", "Herckowiczówna", "Herckowiczówna, Sulka Herckowiczówna", "Kraśnik", "siostra Zelmana", [
    w(235, 1736, "współsprzedająca domostwo po rodzicach przy ul. Lubelskiej", "Sprzedaż domostwa"),
])
merge_or_add("Cypra", "Herckowiczówna", "Herckowiczówna, Cypra Herckowiczówna", "Kraśnik", "siostra Zelmana", [
    w(235, 1736, "współsprzedająca domostwo po rodzicach przy ul. Lubelskiej", "Sprzedaż domostwa"),
])
merge_or_add("Eliasz", "Pinkwasowicz", "Pinkwasowicz, Eliasz Pinkwasowicz", "Kraśnik", "cyrulik", [
    w(235, 1736, "właściciel sąsiedniego domu przy ul. Lubelskiej", "Sąsiedztwo"),
])
merge_or_add("Tomasz", "Zamoyski", "Zamoyski, Tomasz Zamoyski", "Kraśnik / Stróża", "ordynat zamoyski", [
    w(237, 1732, "wystawca dyspartymentu 600 zł dziesięciny dla Scholasterii Sandomierskiej", "Dyspartyment dziesięciny"),
])

# #238–#243
merge_or_add("Małgorzata", "z Frankiewiczów", "z Frankiewiczów, Małgorzata z Frankiewiczów", "Kraśnik", "żona Szymona Marszałka", [
    w(238, 1737, "współsprzedająca część niwki Buczyńskiej za 24 złp", "Sprzedaż niwki"),
    w(239, 1737, "współsprzedająca niwkę Buczyńską (dublet skanu #238)", "Dublet mikrofilmowy"),
])
merge_or_add("Maryanna", "z Piaseckich", "z Piaseckich, Maryanna z Piaseckich", "Kraśnik", "żona Szymona Frankiewicza", [
    w(238, 1737, "współnabywczyni części niwki Buczyńskiej za 24 złp", "Sprzedaż niwki"),
    w(239, 1737, "współnabywczyni niwki Buczyńskiej (dublet skanu #238)", "Dublet mikrofilmowy"),
    w(240, 1737, "bliższa sukcesorka niwki Piaseckiego spłacająca 60 zł zastawu", "Kwitacja"),
])
merge_or_add("Jan", "Fijałkowicz", "Fijałkowicz, Jan Fijałkowicz", "Kraśnik", "przedmieszczanin kraśnicki", [
    w(240, 1737, "kwitujący Szymona Frankiewicza z odbioru 60 zł zastawu na niwce Piaseckiego", "Kwitacja"),
    w(241, 1737, "podpisujący krzyżykiem kwitację dla Frankiewicza", "Kwitacja"),
])
merge_or_add("Lachman", "Słomowicz", "Słomowicz, Lachman Słomowicz", "Kraśnik", "starozakonny wierzyciel", [
    w(240, 1737, "odbiorca spłaty 60 zł długu 14 IV 1722 r. od ojca Jana Fijałkowicza", "Zastaw"),
])
merge_or_add("Michał", "Żmija", "Żmija [? / Łmienia], Michał Żmija [? / Łmienia]", "Kraśnik", "nieboszczyk", [
    w(240, 1737, "zmarły dłużnik, za którego spłacono 60 zł w 1722 r.", "Wzmianka"),
])
merge_or_add("Wulw", "Herszkowicz", "Herszkowicz, Wulw Herszkowicz", "Kraśnik", "rabin kraśnicki", [
    w(241, 1737, "rabin ferujący dekret przeciwko Leybie Herszkowiczowi 27 XII 1737 r.", "Dekret rabinacki"),
    w(242, 1737, "rabin nakazujący przysięgę i spłatę wyderkafu Bractwu", "Dekret rabinacki"),
    w(243, 1737, "rabin w dekrecie (dublet skanu #242)", "Dublet mikrofilmowy"),
])
merge_or_add("Instytucja", "Starsi Synagogi Kraśnickiej", "Starsi Synagogi Kraśnickiej", "Kraśnik", "władze gminy żydowskiej", [
    w(241, 1737, "współferujący dekret rabinacki przeciwko Leybie Herszkowiczowi", "Dekret rabinacki"),
    w(242, 1737, "rozstrzygający spór wyderkafowy z Leybą Herszkowiczem", "Dekret rabinacki"),
    w(243, 1737, "władze gminy w dekrecie (dublet skanu #242)", "Dublet mikrofilmowy"),
])
merge_or_add("Leyba", "Herszkowicz", "Herszkowicz, Leyba Herszkowicz", "Kraśnik", "czapnik, obywatel kraśnicki", [
    w(241, 1737, "pozwany przez Bractwo Różańcowe o zaległy wyderkaf od 90 zł", "Dekret rabinacki"),
    w(242, 1737, "zobowiązany dekretem rabinackim do przysięgi i zapłaty wyderkafu", "Dekret rabinacki"),
    w(243, 1737, "strona dekretu rabinackiego (dublet skanu #242)", "Dublet mikrofilmowy"),
])
merge_or_add("Jakub", "Kozak", "Kozak, Jakub Kozak", "Urzędów / Kraśnik", "mieszczanin urzędowski", [
    w(241, 1737, "dawny wierzyciel sumy 90 zł zapisanej w 1719 r.", "Wzmianka"),
])
merge_or_add("Herszek", "Moszkowicz", "Moszkowicz, Herszek Moszkowicz", "Kraśnik", "ojciec Leyby Herszkowicza", [
    w(241, 1737, "zapisujący sumę 90 zł wyderkafu w aktach miejskich w 1719 r.", "Wzmianka"),
])
merge_or_add("Józef", "Pałkowski", "Pałkowski, ks. Józef Pałkowski, ks. Józef Pałkowski [? / Palkowski]", "Kraśnik", "ks., przeor i promotor Bractwa Różańcowego", [
    w(241, 1737, "dochodzący wyderkafu od Leyby Herszkowicza dla Bractwa", "Dekret rabinacki"),
    w(245, 1737, "obecny przy zeznaniu wyderkafowym Biegaja i Zdybiów", "Zapis bracki"),
    w(246, 1737, "przeor przy zeznaniu brackim (dublet skanu #245)", "Dublet mikrofilmowy"),
])
merge_or_add("Instytucja", "Bractwo Różańcowe", "Bractwo Różańcowe", "Kraśnik", "instytucja kościelna", [
    w(242, 1737, "odbiorca przysądzonego wyderkafu lub 90 zł kapitału", "Dekret rabinacki"),
])

# #244–#250
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Mikołaj Biegaj", "Kraśnik", "przedmieszczanin", [
    w(244, 1737, "przejmujący po ojcu wyderkaf od 25 zł na kwaterze Pyzikowskiej", "Zapis bracki"),
    w(245, 1737, "zobowiązujący się płacić 1 zł 22 gr 2 szel. rocznie (podpis krzyżykiem)", "Zapis bracki"),
    w(246, 1737, "zobowiązany do wyderkafu (dublet skanu #245)", "Dublet mikrofilmowy"),
])
merge_or_add("Bartłomiej", "Zdyb", "Zdyb, Bartłomiej Zdyb", "Kraśnik / Góry", "przedmieszczanin", [
    w(244, 1737, "przejmujący po ojcu Tomaszu część wyderkafu od 25 zł na Górach", "Zapis bracki"),
    w(245, 1737, "podpisujący krzyżykiem zobowiązanie wyderkafowe dla Bractwa", "Zapis bracki"),
    w(246, 1737, "współzobowiązany do wyderkafu (dublet skanu #245)", "Dublet mikrofilmowy"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb, Marcin Zdyb", "Kraśnik / Góry", "przedmieszczanin", [
    w(244, 1737, "współpłacący 26 gr 1 szel. z ćwierci na Górach", "Zapis bracki"),
    w(245, 1737, "podpisujący krzyżykiem zobowiązanie wyderkafowe dla Bractwa", "Zapis bracki"),
    w(246, 1737, "współzobowiązany do wyderkafu (dublet skanu #245)", "Dublet mikrofilmowy"),
])
merge_or_add("Józef", "Zdyb", "Zdyb, Józef Zdyb", "Kraśnik / Góry", "przedmieszczanin", [
    w(244, 1737, "płacący 26 gr 1 szel. z drugiej ćwierci na Górach", "Zapis bracki"),
    w(245, 1737, "podpisujący krzyżykiem zobowiązanie wyderkafowe dla Bractwa", "Zapis bracki"),
    w(246, 1737, "współzobowiązany do wyderkafu (dublet skanu #245)", "Dublet mikrofilmowy"),
])
merge_or_add("Tomasz", "Kopiec", "Kopiec, Tomasz Kopiec", "Kraśnik", "nieboszczyk", [
    w(244, 1737, "testator sumy 50 zł dla Bractwa Różańcowego", "Wzmianka"),
])
merge_or_add("Stefan", "Czostek", "Czostek, Stefan Czostek", "Kraśnik", "podskarbi bracki", [
    w(244, 1737, "podskarbi Bractwa Różańcowego przy dawnej pożyczce", "Zapis bracki"),
])
merge_or_add("Antoni", "Wilgocki", "Wilgocki, Antoni Wilgocki", "Kraśnik", "pisarz bracki", [
    w(244, 1737, "pisarz Bractwa Różańcowego przy dawnej pożyczce", "Zapis bracki"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj, Stanisław Biegaj", "Kraśnik", "nieboszczyk ojciec Mikołaja", [
    w(244, 1737, "zmarły testator zapisujący 25 zł na kwaterze Pyzikowskiej", "Wzmianka"),
])
merge_or_add("Tomasz", "Zdyb", "Zdyb, Tomasz Zdyb", "Kraśnik / Góry", "nieboszczyk ojciec Zdybiów", [
    w(244, 1737, "zmarły testator zapisujący 25 zł na półłanku na Górach", "Wzmianka"),
])
merge_or_add("Stary", "Izrael", "Izrael, Stary Izrael", "Kraśnik", "gospodarz żydowski", [
    w(247, 1738, "ukarany grzywną za niewyprowadzenie komina nad dach", "Dekret przeciwpożarowy"),
])
merge_or_add("Jankiel", "Krawiec", "Krawiec, Jankiel Krawiec", "Kraśnik", "krawiec, budujący dom", [
    w(247, 1738, "wyłączony z grzywny z powodu trwającej budowy, ostrzeżony o komin", "Dekret przeciwpożarowy"),
])
merge_or_add("Litman", "Megioga", "Megioga [?], Litman Megioga [?]", "Kraśnik", "budujący dom", [
    w(247, 1738, "wyłączony z grzywny z powodu trwającej budowy, ostrzeżony o komin", "Dekret przeciwpożarowy"),
])
merge_or_add("Herszko", "Rzezanko", "Rzezanko [?], Herszko Rzezanko [?]", "Kraśnik", "budujący dom", [
    w(247, 1738, "wyłączony z grzywny z powodu trwającej budowy, ostrzeżony o komin", "Dekret przeciwpożarowy"),
])
merge_or_add("Juda", "Berkowicz", "Berkowicz, Juda Berkowicz", "Kraśnik", "budujący dom", [
    w(247, 1738, "wyłączony z grzywny z powodu trwającej budowy, ostrzeżony o komin", "Dekret przeciwpożarowy"),
])
merge_or_add("N.", "Złotniczka", "Złotniczka", "Kraśnik", "wdowa, budująca dom", [
    w(247, 1738, "wyłączona z grzywny z powodu trwającej budowy, ostrzeżona o komin", "Dekret przeciwpożarowy"),
])
merge_or_add("Stefan Roman", "Sawicz", "Sawicz, Stefan Roman Sawicz", "Stróża / Kraśnik", "komisarz/sędzia dworski", [
    w(247, 1738, "wydający dekret w Stróży 3 VIII 1738 r. w sprawie kominów", "Dekret przeciwpożarowy"),
])
merge_or_add("Reyza", "z Jakubowiczów Moskowiczowa", "Moskowiczowa, Reyza z Jakubowiczów, Reyza z Jakubowiczów Moskowiczowa, Reyza z Jakubowiczów", "Kraśnik", "wdowa po Mośku Rubinku", [
    w(248, 1739, "zeznająca pożyczkę 400 zł po pożarze w 1735 r. u zięcia Leybusia Zymblowicza", "Rozliczenie po pożarze"),
    w(249, 1739, "zezwalająca synowi Sryniowi na odstąpienie domu w Rynku", "Rezygnacja domostwa"),
])
merge_or_add("Mosiek", "Rubinek", "Rubinek, Mosiek Rubinek", "Kraśnik", "zmarły mąż Reyzy", [
    w(248, 1739, "niegdyś zmarły mąż Reyzy z Jakubowiczów", "Wzmianka"),
])
merge_or_add("Srynia", "Moskowicz", "Moskowicz, Srynia Moskowicz", "Kraśnik", "syn Reyzy", [
    w(248, 1739, "pobierający dopłatę 13 czerwonych złotych (łącznie 640 zł) za domostwo", "Rozliczenie po pożarze"),
    w(249, 1739, "puszczający domostwo z kramem w Rynku Leybusiowi Zymblowiczowi", "Rezygnacja domostwa"),
])
merge_or_add("Freyga", "z Noskowiczów", "z Noskowiczów, Freyga z Noskowiczów [Nuskowiczów?], Freyga z Noskowiczów", "Kraśnik", "żona Srynia Moskowicza", [
    w(248, 1739, "współzeznająca dług 640 zł z mężem Sryniem", "Rozliczenie po pożarze"),
    w(249, 1739, "współzbywczyni domostwa z kramem w Rynku", "Rezygnacja domostwa"),
])
merge_or_add("Leybuś", "Zymblowicz", "Zymblowicz, Leybuś Zymblowicz", "Kraśnik", "zięć Reyzy, obywatel kraśnicki", [
    w(248, 1739, "nabywca domostwa za 400 zł i 13 czerwonych złotych (640 zł)", "Rozliczenie po pożarze"),
    w(249, 1739, "nabywca domostwa z kramem w Rynku i płatnik 100 zł wyderkafu", "Rezygnacja domostwa"),
])
merge_or_add("Chaja", "Moskowiczówna", "Moskowiczówna, Chaja Moskowiczówna", "Kraśnik", "żona Leybusia Zymblowicza", [
    w(249, 1739, "współnabywczyni domostwa z kramem w Rynku", "Rezygnacja domostwa"),
])
merge_or_add("Motuś", "Abramowicz", "Abramowicz, Motuś Abramowicz", "Kraśnik", "sąsiad w Rynku", [
    w(249, 1739, "właściciel sąsiedniego domu w Rynku", "Sąsiedztwo"),
])
merge_or_add("Sachaj", "Moskowicz", "Moskowicz, Sachaj Moskowicz", "Kraśnik", "sąsiad w Rynku", [
    w(249, 1739, "właściciel sąsiedniego domu w Rynku", "Sąsiedztwo"),
])
merge_or_add("Leybuś", "Chaimowicz", "Chaimowicz, Leybuś Chaimowicz", "Kraśnik", "współpłatnik wyderkafu", [
    w(249, 1739, "współzobowiązany z Leybusiem Zymblowiczem do składania wyderkafu od 100 zł", "Wyderkaf"),
])
merge_or_add("Nosyn", "Moskowicz", "Moskowicz, Nosyn Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(250, 1740, "darujący i rozdzielający 3 nieruchomości między Abrama, Berka i Nochyma", "Darowizna"),
])
merge_or_add("Abram", "Moskowicz", "Moskowicz, Abram Moskowicz", "Kraśnik", "obywatel kraśnicki", [
    w(250, 1740, "obdarowany placem pustym Grymuzińskim w ul. Lubelskiej", "Darowizna"),
])
merge_or_add("Lea", "z Pinkwasów", "z Pinkwasów, Lea z Pinkwasów", "Kraśnik", "żona Abrama Moskowicza", [
    w(250, 1740, "współobdarowana placem pustym Grymuzińskim w ul. Lubelskiej", "Darowizna"),
])
merge_or_add("Mosiek", "Eliaszowicz", "Eliaszowicz, Mosiek Eliaszowicz", "Kraśnik", "sąsiad w ul. Lubelskiej", [
    w(250, 1740, "właściciel sąsiedniego domostwa w ul. Lubelskiej", "Sąsiedztwo"),
])
merge_or_add("Berek", "Majerowicz", "Majerowicz, Berek Majerowicz", "Kraśnik", "obywatel kraśnicki", [
    w(250, 1740, "obdarowany domostwem z piwnicą i browarnią w ul. Lubelskiej", "Darowizna"),
])
merge_or_add("Sara", "Moskowiczówna", "Moskowiczówna, Sara Moskowiczówna", "Kraśnik", "żona Berka Majerowicza", [
    w(250, 1740, "współobdarowana domostwem w ul. Lubelskiej", "Darowizna"),
])
merge_or_add("Józef", "Godowski", "Godowski, Józef Godowski", "Kraśnik", "właściciel chałupy", [
    w(250, 1740, "sąsiad winiarni przy łące Pilaszkiewiczowskiej", "Sąsiedztwo"),
])
merge_or_add("Nochym", "Jołowic", "Jołowic [? / Jochimowicz], Nochym Jołowic [? / Jochimowicz]", "Kraśnik", "obywatel kraśnicki", [
    w(250, 1740, "obdarowany winiarnią ze studnią, browarem i chlewem", "Darowizna"),
])
merge_or_add("Ica", "Abramowiczówna", "Abramowiczówna, Ica Abramowiczówna", "Kraśnik", "żona Nochyma Jołowica", [
    w(250, 1740, "współobdarowana winiarnią ze studnią, browarem i chlewem", "Darowizna"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part10.json
known_vocab = set()
for p in gen_data:
    full = f"{p['imie']} {p['nazwisko']}".strip()
    known_vocab.add(full)
    known_vocab.add(p["nazwisko"])
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_entities = 0
for rec in main_data:
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        entity = item.split("(")[0].strip()
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part10.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part10.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j29_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for p in gen_data:
        writer.writerow({
            "Lp": p["lp"],
            "Nazwisko": p["nazwisko"],
            "Imię": p["imie"],
            "Miejsce": p["miejsce"],
            "Funkcja społeczna / zawód": p["funkcja"],
            "Skany źródłowe": p["skany_roboczo"],
            "Zakres lat": p["zakres_lat"],
            "Liczba wzmianek": p["liczba_wystapien"],
            "Warianty nazwiska": p["wariant_nazwiska"],
        })

print(f"Wygenerowano gen_data_j29_part10.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
