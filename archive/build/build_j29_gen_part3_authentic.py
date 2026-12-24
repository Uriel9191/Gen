#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 (skany #1-#75) — Generator bazy genealogicznej J29:
łączy gen_data_j29_part2.json z wpisami ze skanów #51-#75,
tworzy gen_data_j29_part3.json oraz krasnik_j29_slownik_genealogiczny.csv.
"""

import csv
import json

with open("main_data_j29_part3.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("gen_data_j29_part2.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1709–1719")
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


# #51–#55
merge_or_add("Wojciech", "Potrosowski", "Potrosowski, Wojciech Potrosowski", "Kraśnik", "mieszczanin, aktor", [
    w(51, 1717, "aktor przeciw burmistrzowi M. Kolęskiemu o kożuszek", "Sprawa o składki"),
])
merge_or_add("Szymon", "Młynarczyk", "Młynarczyk, Szymon Młynarczyk", "Kraśnik", "mieszczanin, taksator", [
    w(51, 1717, "aktor przeciw burmistrzowi M. Kolęskiemu o kożuch", "Sprawa o składki"),
    w(63, 1718, "taksator wołu Kazimierza Barankowicza", "Taksa wołu"),
])
merge_or_add("Józef", "Sędzik", "Sędzik, Józef Sędzik", "Kraśnik", "mieszczanin, aktor", [
    w(51, 1717, "aktor przeciw burmistrzowi M. Kolęskiemu o siekierkę", "Sprawa o składki"),
])
merge_or_add("Stanisław", "Dziadek", "Dziadek, Stanisław Dziadek", "Kraśnik", "mieszczanin", [
    w(51, 1717, "strona ugody z Łukaszem Wójcikiem pod vadium 5 grzywien", "Ugoda"),
    w(52, 1717, "pozwany przez Mariannę Moszkowiczową o 12 zł", "Sprawa o dług"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Łukasz Wójcik", "Kraśnik", "mieszczanin, taksator, rozjemca", [
    w(51, 1717, "strona ugody ze Stanisławem Dziadkiem", "Ugoda"),
    w(61, 1718, "taksator trzech wieprzów Matyjaszowej Kolakowej", "Taksa wieprzów"),
    w(62, 1718, "rozjemca w komplanacji z Ickiem Herszkowicem", "Komplanacja"),
])
merge_or_add("Szafrankowa", "Wdowa (z fol. 23v)", "Szafrankowa", "Kraśnik", "wdowa", [
    w(51, 1717, "aktorka przeciw M. Kolęskiemu o sukmanę i fartuch", "Sprawa o składki"),
])
merge_or_add("Stanisław", "Wiśniewski", "Wiśniewski, Stanisław Wiśniewski", "Kraśnik", "mieszczanin, aktor", [
    w(51, 1717, "aktor przeciw M. Kolęskiemu o siekierę i poduszkę", "Sprawa o składki"),
    w(52, 1717, "odbiorca poduszki w dekrecie sądowym", "Sprawa o składki"),
])
merge_or_add("Wawrzyniec", "Wiatrak", "Wiatrak, Wawrzyniec Wiatrak", "Kraśnik", "nieboszczyk", [
    w(52, 1717, "zmarły mąż Wawrzyńcowej Wiatrakowej", "Śledztwo o pobicie"),
])
merge_or_add("Wawrzyniecowa", "Wiatrakowa", "Wiatrakowa, Wawrzyniecowa Wiatrakowa", "Kraśnik", "wdowa", [
    w(52, 1717, "aktorka przeciw Wojciechowi Kłopotkowi o śmierć męża", "Śledztwo o pobicie"),
])
merge_or_add("Mateusz", "Tokarz", "Tokarz, Matyasz Tokarz, Matyjasz Tokarz, Mateusz Tokarz", "Kraśnik", "mieszczanin, świadek", [
    w(52, 1717, "1. świadek w śledztwie Wiatrakowej", "Śledztwo o pobicie"),
    w(57, 1718, "atestujący pochodzenie Andrzeja Petki", "Atestacja"),
])
merge_or_add("Sebastian", "Łapka", "Łapka, Sebastian Łapka", "Kraśnik", "świadek", [
    w(52, 1717, "2. świadek w śledztwie Wiatrakowej", "Śledztwo o pobicie"),
])
merge_or_add("Katarzyna", "Okoniowa", "Okoniowa, Katarzyna Okoniowa", "Kraśnik", "świadek", [
    w(53, 1718, "świadek zeznający o pobycie Jana Sędzika u Rubinka", "Zeznania"),
])
merge_or_add("Jan", "Sędzik", "Sędzik, Jan Sędzik", "Kraśnik", "mieszczanin, rzeźnik", [
    w(53, 1718, "wzmiankowany ze 100 zł u Rubinka", "Zeznania"),
    w(55, 1718, "skazany na zwrot 96 zł 20 gr, grzywny i więzienie za rabunek", "Wyrok / Rabunek"),
])
merge_or_add("Michał", "Banasek", "Banasek, Michał Banasek", "Wieś Wyżnica", "pracowity", [
    w(53, 1718, "aktor przeciw Janowi Gardzikowi o żupan, pas i buty", "Sprawa o ubranie"),
])
merge_or_add("Jan", "Gardzik", "Gardzik, Jan Gardzik", "Kraśnik", "młodzian", [
    w(53, 1718, "pozwany przez Michała Banaska o ubranie", "Sprawa o ubranie"),
])
merge_or_add("Jadwiga", "Kozakowa", "Kozakowa, Jadwiga Kozakowa", "Kraśnik", "żona Jana Kozaka", [
    w(54, 1717, "współzeznająca dług 90 zł na wyderkaf Bractwa Różańcowego", "Fundacja wyderkafowa"),
])
merge_or_add("Stanisław", "Żółtowski", "Żółtowski, Stanisław Żółtowski", "Wieś Wyżnica", "pracowity, poddany starosty urzędowskiego", [
    w(55, 1718, "poszkodowany w rabunku przez Jana Sędzika (96 zł 20 gr)", "Wyrok / Rabunek"),
])
merge_or_add("Jan", "Śmigielski", "Śmigielski, Jan Śmigielski", "Kraśnik", "taksator", [
    w(55, 1718, "obecny przy taksie wołów Jana Sędzika (110 zł)", "Taksa wołów"),
])

# #56–#60
merge_or_add("Szymon", "Jankowic", "Jankowic, Szymon Jankowic", "Kraśnik", "mieszczanin, wierzyciel, nabywca", [
    w(56, 1718, "wnioskujący o wpis karty długu 12 zł 15 gr od Kasi", "Zapis długu"),
    w(63, 1718, "kwitujący Józefa Latoszkowica z 13 zł", "Kwitacja"),
    w(69, 1719, "nabywca chałupy za Bramą Lubelską za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Wojciech", "Krawiec", "Krawiec, Wojciech Krawiec", "Kraśnik", "mieszczanin", [
    w(56, 1717, "sprzedający chałupę wzmiankowany w karcie długu", "Zapis długu"),
])
merge_or_add("Wawrzyniec", "Gardzik", "Gardzik, Wawrzyniec Gardzik", "Kraśnik", "przedmieszczanin", [
    w(56, 1718, "wypłacający 33 zł 10 gr spłaty dla Józefa Piaseckiego", "Kwitacja"),
])
merge_or_add("Agnieszka", "Gardzikowa", "Gardzikowa, Agnieszka Gardzikowa", "Kraśnik", "żona Wawrzyńca", [
    w(56, 1718, "współwypłacająca 33 zł 10 gr dla Józefa Piaseckiego", "Kwitacja"),
])
merge_or_add("Antoni", "Potokowicz", "Potokowicz, Antoni Potokowicz", "Kraśnik", "mieszczanin, mąż Heleny", [
    w(57, 1717, "sprzedający działkę na Podlesiu za 16 zł", "Sprzedaż gruntu"),
])
merge_or_add("Helena", "Zyszkówna", "Zyszkówna, Helena Zyszkówna", "Kraśnik", "żona Antoniego Potokowicza", [
    w(57, 1717, "współsprzedająca działkę na Podlesiu za 16 zł", "Sprzedaż gruntu"),
])
merge_or_add("Tomasz", "Janeczko", "Janeczko, Tomasz Janeczko", "Kraśnik / Podlesie", "nieboszczyk, sąsiad", [
    w(57, 1717, "właściciel sąsiedniej miedzy na Podlesiu", "Sprzedaż gruntu"),
])
merge_or_add("Marianna", "Tokarzowa", "Tokarzowa, Marianna Tokarzowa", "Kraśnik / Podlesie", "żona Wojciecha Tokarza", [
    w(57, 1717, "współnabywczyni działki na Podlesiu za 16 zł", "Sprzedaż gruntu"),
])
merge_or_add("Wawrzyniec", "Barankowicz", "Barankowicz, Wawrzyniec Barankowicz", "Kraśnik", "podwójci kraśnicki", [
    w(57, 1717, "podwójci przy intromisji działki na Podlesiu", "Sprzedaż gruntu"),
])
merge_or_add("Andrzej", "Petka", "Petka, Andrzej Petka", "Kraśnik / Piaski", "poddany ordynacki", [
    w(57, 1718, "wnioskujący o atestację pochodzenia", "Atestacja"),
    w(58, 1718, "poświadczony przez wójta i przedmieszczan z Piasku", "Atestacja"),
])
merge_or_add("Szymon", "Abramowicz", "Abramowicz, Szymon Abramowicz", "Kraśnik", "kupiec / mieszczanin (Żyd)", [
    w(58, 1718, "poszkodowany w obdukcji ran i stracie 87 zł", "Obrażenia Żyda"),
])
merge_or_add("Michał", "Żmiendza", "Żmiendza, Michał Żmiendza", "Kraśnik", "mieszczanin, sprzedający", [
    w(58, 1718, "sprzedający winiarnię po matce Ickowi Dawidowicowi za 130 zł", "Zbycie winiarni"),
])
merge_or_add("Agnieszka", "Żmiendzina", "Żmiendzina, Agnieszka Żmiendzina", "Kraśnik", "nieboszczka", [
    w(58, 1718, "matka Michała Żmiendzy, dawna właścicielka winiarni", "Zbycie winiarni"),
])
merge_or_add("Marcin", "Stolarz", "Stolarz, Marcin Stolarz", "Stróża", "poddany ze wsi Stróża", [
    w(60, 1718, "wnioskujący o oględziny ran Marcina Błaszczyka", "Oględziny ran"),
])
merge_or_add("Marcin", "Błaszczyk", "Błaszczyk, Marcin Błaszczyk", "Stróża", "poddany ze wsi Stróża", [
    w(60, 1718, "poszkodowany w obdukcji ran pod Krzyżem na Targu", "Oględziny ran"),
])
merge_or_add("Mikołaj", "Błaszczyk", "Błaszczyk, Mikołaj Błaszczyk", "Stróża", "poddany ze wsi Stróża", [
    w(60, 1718, "współuczestnik sprawy o pobicie", "Oględziny ran"),
    w(61, 1718, "poszkodowany prezentujący rany na ramieniu i łokciu", "Oględziny ran"),
])

# #61–#65
merge_or_add("Jan", "Chmiel", "Chmiel, Jan Chmiel", "Stróża / Podgórze", "karbownik", [
    w(61, 1718, "świadek pobicia poddanych ze Stróży", "Oględziny ran"),
])
merge_or_add("Józef", "Gołdowski", "Gołdowski, Józef Gołdowski", "Kraśnik", "mieszczanin, manifestujący", [
    w(61, 1718, "manifestujący przeciw Mariannie Moszkowiczowej o 36 zł", "Manifestacja"),
])
merge_or_add("Matyjaszowa", "Kolakowa", "Kolakowa, Matyjaszowa Kolakowa", "Kraśnik", "wdowa", [
    w(61, 1718, "oddająca 3 wieprze za 45 zł i 45 zł gotówką Janowi Piechowi", "Taksa wieprzów"),
])
merge_or_add("Wawrzyniec", "Kruk", "Kruk, Wawrzyniec Kruk", "Kraśnik", "taksator", [
    w(61, 1718, "taksator trzech wieprzów Matyjaszowej Kolakowej", "Taksa wieprzów"),
])
merge_or_add("Adam", "Głowacki", "Głowacki, Adam Głowacki", "Kraśnik", "taksator, rozjemca", [
    w(61, 1718, "taksator trzech wieprzów Matyjaszowej Kolakowej", "Taksa wieprzów"),
    w(62, 1718, "rozjemca w komplanacji z Ickiem Herszkowicem", "Komplanacja"),
])
merge_or_add("Jan", "Pietka", "Pietka, Jan Pietka", "Kraśnik", "mieszczanin", [
    w(61, 1718, "strona komplanacji z Ickiem Herszkowicem", "Komplanacja"),
])
merge_or_add("Marcin", "Biały", "Biały, Marcin Biały", "Kraśnik", "mieszczanin", [
    w(61, 1718, "strona komplanacji z Ickiem Herszkowicem", "Komplanacja"),
])
merge_or_add("Mateusz", "Zielonka", "Zielonka, Matyasz Zielonka, Mateusz Zielonka", "Kraśnik", "mieszczanin", [
    w(62, 1718, "współstrona komplanacji z Ickiem Herszkowicem (16 zł)", "Komplanacja"),
])
merge_or_add("Wawrzyniec", "Tokarz", "Tokarz, Wawrzyniec Tokarz", "Kraśnik", "rozjemca", [
    w(62, 1718, "rozjemca ze strony Icka Herszkowica", "Komplanacja"),
])
merge_or_add("Kazimierz", "Zysko", "Zysko, Casimirus Zysko, Kazimierz Zysko", "Kraśnik", "protestujący", [
    w(62, 1718, "protestujący przeciw Zofii Kempinowej o zabranie kur", "Protestacja"),
])
merge_or_add("Zofia", "Kempinowa", "Kempinowa, Sophia Kempina, Zofia Kempinowa", "Kraśnik", "pozwana", [
    w(62, 1718, "pozwana w protestacji Kazimierza Zyski", "Protestacja"),
])
merge_or_add("Andrzej", "Brodowicz", "Brodowicz, Andrzej Brodowicz", "Kraśnik", "wielmożny, dzierżawca kraśnicki", [
    w(63, 1718, "dzierżawca zlecający taksę wołu Kazimierza Barankowicza", "Taksa wołu"),
])
merge_or_add("Marcin", "Kolęski", "Kolęski, Marcin Kolęski", "Kraśnik", "burmistrz kraśnicki", [
    w(63, 1718, "burmistrz przy taksie wołu Kazimierza Barankowicza", "Taksa wołu"),
])
merge_or_add("Józef", "Latoszkowic", "Latoszkowic, Józef Latoszkowic", "Kraśnik", "mieszczanin", [
    w(63, 1718, "spłacający 13 zł z chałupy za Bramą Lubelską", "Kwitacja"),
])
merge_or_add("Lachman", "Niewierny (z fol. 29v)", "Lachman", "Kraśnik", "wierzyciel (Żyd)", [
    w(63, 1718, "właściciel karty długu 13 zł", "Kwitacja"),
])
merge_or_add("Jan", "Krasnicki", "Krasnicki, Jan Krasnicki", "Kraśnik", "wystawca karty (Żyd)", [
    w(63, 1718, "wystawca karty na chałupę za Bramą Lubelską", "Kwitacja"),
])
merge_or_add("Stanisław", "Latosz", "Latosz, Stanisław Latosz", "Kraśnik", "nieboszczyk", [
    w(63, 1718, "zmarły ojciec Józefa Latoszkowica", "Kwitacja"),
])
merge_or_add("Lachman", "Abramowic", "Abramowic, Lachman Abramowic", "Kraśnik", "aktor (Żyd)", [
    w(64, 1718, "aktor przeciw dziadowi szpitalnemu Stanisławowi Kotarskiemu o 7 zł", "Sprawa o dług"),
])
merge_or_add("Stanisław", "Kotarski", "Kotarski, Stanisław Kotarski", "Kraśnik", "dziad szpitalny św. Ducha", [
    w(64, 1718, "pozwany przez Lachmana Abramowica o 7 zł", "Sprawa o dług"),
])
merge_or_add("Marcin", "Śmigielski", "Śmigielski, Marcin Śmigielski", "Kraśnik", "aktor", [
    w(64, 1718, "aktor przeciw Kazimierzowi Barankowiczowi o pobicie", "Sprawa o pobicie"),
])
merge_or_add("Agnieszka", "Zarzecka", "Zarzecka, Agnieszka Zarzecka", "Kraśnik", "mężatka, zbiegła oskarżona", [
    w(64, 1719, "oskarżona o ciążę z Żydem Felixem Berkiem i ucieczkę z więzienia", "Sprawa kryminalna"),
    w(65, 1719, "skazana zaocznie na karę gardła i konfiskatę krowy (40 zł)", "Dekret kryminalny"),
])
merge_or_add("Felix", "Berek", "Berek, Felix Berek", "Kraśnik", "mieszczanin, zbiegły Żyd", [
    w(64, 1719, "współoskarżony w sprawie Agnieszki Zarzeckiej", "Sprawa kryminalna"),
    w(65, 1719, "skazany na konfiskatę domu i ruchomości", "Dekret kryminalny"),
])
merge_or_add("Matyjasz", "Rożyński", "Rożyński, Matyjasz Rożyński", "Kraśnik", "burmistrz kraśnicki", [
    w(64, 1719, "oskarżony o niedbalstwo przy ucieczce Zarzeckiej", "Sprawa kryminalna"),
    w(65, 1719, "skazany na 12 niedziel wieży i grzywny", "Dekret kryminalny"),
])
merge_or_add("Sługa", "Miejski", "Miejski, Sługa Miejski", "Kraśnik", "sługa miejski", [
    w(65, 1719, "skazany na 50 plag za dopuszczenie do ucieczki więźniarki", "Dekret kryminalny"),
])
merge_or_add("Kazimierz", "Jaśmiński", "Jaśmiński, Kazimierz Jaśmiński", "Kraśnik", "wuj małoletnich Pilaszkiewiczów", [
    w(65, 1719, "aktor przeciw Maciejowi Rutkowskiemu o śmierć siostry", "Sprawa o zabójstwo"),
    w(66, 1719, "strona dekretu przeciw Maciejowi Rutkowskiemu", "Wyrok sądowy"),
])
merge_or_add("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz, Kazimierz Pilaszkiewicz", "Kraśnik", "małoletni syn Michała", [
    w(65, 1719, "współaktor w sprawie przeciw ojczymowi M. Rutkowskiemu", "Sprawa o zabójstwo"),
])
merge_or_add("Mateusz", "Pilaszkiewicz", "Pilaszkiewicz, Mateusz Pilaszkiewicz", "Kraśnik", "małoletni syn Michała", [
    w(65, 1719, "współaktor w sprawie przeciw ojczymowi M. Rutkowskiemu", "Sprawa o zabójstwo"),
])
merge_or_add("Michał", "Pilaszkiewicz", "Pilaszkiewicz, Michał Pilaszkiewicz", "Kraśnik", "nieboszczyk", [
    w(65, 1719, "ojciec małoletnich aktorów", "Sprawa o zabójstwo"),
])
merge_or_add("Maciej", "Rutkowski", "Rutkowski, Maciej Rutkowski", "Kraśnik", "szlachetny, ojczym", [
    w(65, 1719, "pozwany o postrzelenie żony Anny i cudzołóstwo", "Sprawa o zabójstwo"),
    w(66, 1719, "skazany na tydzień wieży, 50 grzywien miastu i 15 Bractwu", "Wyrok sądowy"),
    w(70, 1719, "rozpoczynający odbywanie kary wieży", "Manifestacja"),
])

# #66–#70
merge_or_add("Anna", "Rutkowska", "Rutkowska, Anna Rutkowska", "Kraśnik", "nieboszczka, żona Macieja", [
    w(66, 1719, "zmarła w wyniku postrzału z fuzji", "Wyrok sądowy"),
])
merge_or_add("Izrael", "Eliaszowicz", "Eliaszowicz, Izrael Eliaszowicz", "Kraśnik", "mieszczanin (Żyd)", [
    w(67, 1719, "pozwany przez W. Brzostowskiego (sprawa oddalona)", "Dekret komisarski"),
])
merge_or_add("Ks. Franciszek", "Rzegulski", "Rzegulski, Ks. Franciszek Rzegulski", "Kraśnik", "kanonik regularny laterański, promotor bractwa", [
    w(67, 1719, "aktor przeciw Józefowi Wilczyńskiemu o 50 zł długu brackiego", "Dekret komisarski"),
])
merge_or_add("Józef", "Wilczyński", "Wilczyński, Józef Wilczyński", "Kraśnik", "pozwany", [
    w(67, 1719, "zobowiązany do zwrotu 50 zł z prowizją Bractwu Różańcowemu", "Dekret komisarski"),
])
merge_or_add("Stanisław", "Kleczkowski", "Kleczkowski, Stanisław Kleczkowski", "Kraśnik", "opiekun", [
    w(68, 1719, "skarżący się na Wiktoryna Wilczyńskiego o opiekę nad E. Tyrawską", "Dekret opiekuńczy"),
])
merge_or_add("Wiktoryn", "Wilczyński", "Wilczyński, Wiktoryn Wilczyński", "Tarnogród", "wójt tarnogrodzki", [
    w(68, 1719, "pozwany przez Stanisława Kleczkowskiego o grunty E. Tyrawskiej", "Dekret opiekuńczy"),
])
merge_or_add("Elżbieta", "Tyrawska", "Tyrawska, Elżbieta Tyrawska", "Kraśnik", "małoletnia pupilka", [
    w(68, 1719, "dziedziczka gruntów pod opieką Kleczkowskiego", "Dekret opiekuńczy"),
])
merge_or_add("Jadwiga", "Kaczanowska", "Kaczanowska, Jadwiga Szerlikówna, Jadwiga Kaczanowska", "Kraśnik", "żona Stanisława Kaczanowskiego", [
    w(68, 1719, "współsprzedająca chałupę za Bramą Lubelską", "Sprzedaż chałupy"),
])
merge_or_add("Anna", "Koczanowska", "Koczanowska, Anna Koczanowska", "Kraśnik", "nieboszczka", [
    w(68, 1719, "matka Stanisława Kaczanowskiego", "Sprzedaż chałupy"),
])
merge_or_add("Jan", "Tarliński", "Tarliński, Jan Tarliński", "Kraśnik", "nieboszczyk, burmistrz kraśnicki", [
    w(68, 1719, "właściciel sąsiedniej miedzy za Bramą Lubelską", "Sprzedaż chałupy"),
])
merge_or_add("Berek", "Hajski", "Hajski, Berek Hajski", "Kraśnik", "sąsiad (Żyd)", [
    w(68, 1719, "właściciel sąsiedniej miedzy za Bramą Lubelską", "Sprzedaż chałupy"),
])
merge_or_add("Marianna", "Grymuzianka", "Grymuzianka, Marianna Grymuzianka", "Kraśnik", "żona Szymona Jankowica", [
    w(69, 1719, "współnabywczyni chałupy za Bramą Lubelską za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz, Szymon Frankiewicz", "Kraśnik", "ławnik kraśnicki", [
    w(69, 1719, "ławnik przy intromisji chałupy Jankowiców", "Sprzedaż chałupy"),
])
merge_or_add("Stanisław", "Gałasa", "Gałasa, Stanisław Gałasa", "Kraśnik", "winiarz, obwiniony", [
    w(69, 1719, "obwiniony o przestępstwo obyczajowe wobec Teresy Polakówny", "Sprawa obyczajowa"),
    w(70, 1719, "skazany na 30 grzywien dla Polakówny i 10 dni wieży", "Sprawa obyczajowa"),
    w(71, 1719, "poręczony w więzieniu przez Śmigielskiego i Dudzika", "Poręczenie"),
])
merge_or_add("Teresa", "Polakówna", "Polakówna, Teresa Polakówna", "Urzędów / Kraśnik", "służąca u Pikuły, poszkodowana", [
    w(69, 1719, "poszkodowana w sprawie przeciw Stanisławowi Gałasie", "Sprawa obyczajowa"),
    w(70, 1719, "składająca zeznania o napaści Gałasy u Pana Pikuły", "Sprawa obyczajowa"),
])
merge_or_add("Kazimierz", "Pikuła", "Pikuła, Kazimierz Pikuła", "Kraśnik", "pan, pracodawca", [
    w(70, 1719, "pracodawca Teresy Polakówny i Stanisława Gałasy", "Sprawa obyczajowa"),
])

# #71–#75
merge_or_add("Katarzyna", "Karbowniczówna", "Karbowniczówna, Katarzyna Karbowniczówna", "Kraśnik", "poszkodowana", [
    w(71, 1719, "zeznająca o zajściu z mularzem Kacprem Nagórnym", "Sprawa obyczajowa"),
])
merge_or_add("Kacper", "Nagórny", "Nagórny, Kasper Nagórny, Kacper Nagórny", "Kraśnik", "mularz", [
    w(71, 1719, "oskarżony w zeznaniu Katarzyny Karbowniczówny", "Sprawa obyczajowa"),
])
merge_or_add("Tomasz", "Śmigielski", "Śmigielski, Tomasz Śmigielski", "Kraśnik", "kowal", [
    w(71, 1719, "ręczący za Stanisława Gałasę w więzieniu", "Poręczenie"),
])
merge_or_add("Jan", "Dudzik", "Dudzik, Jan Dudzik", "Kraśnik", "winiarz", [
    w(71, 1719, "ręczący za Stanisława Gałasę i aktor przeciw J. Grymuzie o 14 zł", "Poręczenie / Sprawa o dług"),
])
merge_or_add("Stanisław", "Bałaga", "Bałaga, Stanisław Bałaga", "Kraśnik", "młodzian, aktor", [
    w(71, 1719, "aktor przeciw Janowi Grymuzie o zaginione 14 zł", "Sprawa o dług"),
    w(72, 1719, "strona w dylacji przeciw Janowi Grymuzie", "Sprawa o dług"),
])
merge_or_add("Stanisław", "Biegaj", "Biegaj, Stanisław Biegaj", "Kraśnik", "mieszczanin, aktor", [
    w(72, 1719, "protestujący przeciw Stanisławowi Wiatrakowi o zniesławienie", "Protestacja"),
    w(73, 1719, "strona komplanacji z Wiatrakiem (7 zł 15 gr kosztów)", "Komplanacja"),
])
merge_or_add("Wawrzyniec", "Białgus", "Białgus, Wawrzyniec Białgus", "Wieś Wyżnica", "pracowity, świadek", [
    w(72, 1719, "2. świadek w sprawie zniewagi Stanisława Biegaja przez Wiatraka", "Zeznania"),
])
merge_or_add("Andrzej", "Śmigóra", "Śmigóra, Andreas Śmigóra, Andrzej Śmigóra", "Kraśnik", "pozwany", [
    w(73, 1719, "pozwany przez Franciszka Potokowicza o zniewagę żony", "Protestacja"),
])
merge_or_add("Mikołaj", "Łatosz", "Łatosz, Mikołaj Łatosz", "Wieś Wilkołaz", "pracowity, poddany Imci Pana Ziffera", [
    w(73, 1719, "protestujący przeciw Lejbie Moszkowicowi o pobicie", "Protestacja"),
    w(74, 1719, "okazujący rany w obdukcji przeciw Lejbie Moszkowicowi", "Protestacja"),
])
merge_or_add("Lejba", "Moszkowic", "Moszkowic, Lejba Moszkowic", "Kraśnik", "pozwany (Żyd)", [
    w(73, 1719, "pozwany przez Mikołaja Łatosza o pobicie", "Protestacja"),
])
merge_or_add("Jan", "Chmielik", "Chmielik, Jan Chmielik", "Kraśnik", "mieszczanin (Żyd)", [
    w(74, 1719, "pozwany przez Jana Grymuzę o zniewagi i 14 zł szkody", "Protestacja"),
])
merge_or_add("Jan", "Smok", "Smok, Jan Smok", "Kraśnik / Zarzecze", "nieboszczyk, teść Tomasza Tokarza", [
    w(74, 1719, "wystawca karty na 50 zł na kontrybucję saską dla T. Tokarza", "Zapis długów"),
])
merge_or_add("Andrzej", "Dziubał", "Dziubał, Andrzej Dziubał", "Kraśnik", "winiarz", [
    w(75, 1719, "pozwany przez Mariannę Moszkowiczową o sprzedaż żyta", "Sprawa o żyto"),
])

# Dodatkowe wystąpienia osób z Partii 1–2 na skanach #51–#75:
merge_or_add("Maciej", "Kolęski", "Kolęski, Maciej Kolęski", "Kraśnik", "burmistrz kraśnicki", [
    w(51, 1717, "burmistrz pozwany w sześciu sprawach o składki i fanty", "Sprawa o składki"),
    w(52, 1717, "zobowiązany do zwrotu poduszki S. Wiśniewskiemu", "Sprawa o składki"),
    w(64, 1719, "wzmiankowany jako nowy burmistrz", "Sprawa kryminalna"),
    w(70, 1719, "burmistrz rozpoczynający odbywanie kary wieży", "Manifestacja"),
])
merge_or_add("Wojciech", "Kłopotek", "Kłopotek, Wojciech Kłopotek", "Kraśnik", "pozwany", [
    w(52, 1717, "pozwany przez wdowę Wiatrakową", "Śledztwo o pobicie"),
])
merge_or_add("Marianna", "Moszkowiczowa", "Moszkowiczowa, Marianna Moszkowiczowa", "Kraśnik", "aktorka (Żydówka)", [
    w(52, 1717, "aktorka przeciw Zysce (27 zł) i Dziadkowi (12 zł)", "Sprawa o dług"),
    w(61, 1718, "pozwana w manifestacji Józefa Gołdowskiego o 36 zł", "Manifestacja"),
    w(75, 1719, "aktorka przeciw winiarzowi Andrzejowi Dziubałowi o żyto", "Sprawa o żyto"),
])
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Zysko", "Kraśnik / Piaski", "pozwany", [
    w(52, 1717, "zobowiązany do spłaty 27 zł Mariannie Moszkowiczowej", "Sprawa o dług"),
])
merge_or_add("Jan", "Kozak", "Kozak, Jan Kozak", "Kraśnik", "sławetny, mieszczanin", [
    w(54, 1717, "fundator 90 zł wyderkafu dla Bractwa Różańcowego", "Fundacja wyderkafowa"),
])
merge_or_add("Icko", "Moszkowic", "Moszkowic, Icko Moszkowic", "Kraśnik", "obywatel (Żyd)", [
    w(54, 1717, "zeznający dług 90 zł na swoim domu w Rynku", "Fundacja wyderkafowa"),
])
merge_or_add("Bractwo", "Różańcowe", "Różańcowe, Bractwo Różańcowe", "Kraśnik", "bractwo kościelne", [
    w(54, 1717, "beneficjent fundacji 90 zł wyderkafu Jana Kozaka", "Fundacja wyderkafowa"),
])
merge_or_add("Jan", "Żmiendza", "Żmiendza, Jan Żmiendza", "Kraśnik", "sąsiad w Rynku", [
    w(54, 1717, "właściciel sąsiedniego domu przy Rynku", "Fundacja wyderkafowa"),
])
merge_or_add("Berek", "Joskowic", "Joskowic, Berek Joskowic", "Kraśnik", "sąsiad w Rynku (Żyd)", [
    w(54, 1717, "właściciel sąsiedniego domu przy Rynku", "Fundacja wyderkafowa"),
])
merge_or_add("Jan", "Rodzonek", "Rodzonek, Jan Rodzonek", "Kraśnik", "taksator", [
    w(55, 1718, "obecny przy taksie wołów Jana Sędzika", "Taksa wołów"),
])
merge_or_add("Józef", "Wilk", "Wilk, Józef Wilk", "Kraśnik", "młynarz", [
    w(55, 1718, "obecny przy taksie wołów Jana Sędzika", "Taksa wołów"),
])
merge_or_add("Kasia", "Eliaszowiczowa", "Eliaszowiczowa, Kasia Eliaszowiczowa", "Kraśnik", "wdowa (Żydówka)", [
    w(56, 1718, "pożyczająca 12 zł 15 gr od Szymona Jankowica", "Zapis długu"),
])
merge_or_add("Jadwiga", "Kłopotkowa", "Kłopotkowa, Jadwiga Kłopotkowa", "Kraśnik / Piaski", "wdowa po Mateuszu Piaseckim", [
    w(56, 1718, "kwitująca 33 zł 10 gr spłaty dla syna Józefa Piaseckiego", "Kwitacja"),
])
merge_or_add("Józef", "Piasecki", "Piasecki, Józef Piasecki", "Kraśnik / Piaski", "małoletni syn Mateusza", [
    w(56, 1718, "odbiorca spłaty 33 zł 10 gr przez matkę", "Kwitacja"),
])
merge_or_add("Wojciech", "Piasecki", "Piasecki, Wojciech Piasecki", "Kraśnik / Piaski", "nieboszczyk", [
    w(56, 1718, "spadkodawca ogrodu spłacanego przez Gardzików", "Kwitacja"),
])
merge_or_add("Tomasz", "Tokarz", "Tokarz, Tomasz Tokarz", "Kraśnik / Piaski", "ławnik, opiekun, zięć", [
    w(56, 1718, "opiekun przy kwitacji 33 zł 10 gr", "Kwitacja"),
    w(57, 1717, "ławnik przy intromisji działki na Podlesiu", "Sprzedaż gruntu"),
    w(57, 1718, "atestujący pochodzenie Andrzeja Petki", "Atestacja"),
    w(74, 1719, "zięć Jana Smoka rozliczający 50 zł kontrybucji i długi pośmiertne", "Zapis długów"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Wojciech Tokarz", "Kraśnik / Podlesie", "nabywca, przedmieszczanin", [
    w(57, 1717, "nabywca działki na Podlesiu za 16 zł", "Sprzedaż gruntu"),
    w(57, 1718, "atestujący pochodzenie Andrzeja Petki", "Atestacja"),
])
merge_or_add("Kacper", "Frankiewicz", "Frankiewicz, Kacper Frankiewicz", "Kraśnik", "pisarz miejski", [
    w(57, 1717, "pisarz przy intromisji działki na Podlesiu", "Sprzedaż gruntu"),
    w(59, 1718, "pisarz przy sprzedaży winiarni i wadze kotłów w Ratuszu", "Zbycie winiarni / Waga kotłów"),
    w(69, 1719, "pisarz przy intromisji chałupy Jankowiców", "Sprzedaż chałupy"),
])
merge_or_add("Jakub", "Szyszka", "Szyszka, Jakub Szyszka", "Kraśnik / Piaski", "wójt na Piasku, rozjemca", [
    w(57, 1718, "wójt atestujący pochodzenie Andrzeja Petki", "Atestacja"),
    w(62, 1718, "rozjemca ze strony Icka Herszkowica", "Komplanacja"),
])
merge_or_add("Icko", "Dawidowic", "Dawidowic, Icko Dawidowic", "Kraśnik", "nabywca winiarni (Żyd)", [
    w(58, 1718, "nabywca winiarni Michała Żmiendzy za 130 zł", "Zbycie winiarni"),
    w(59, 1718, "odbiorca intromisji winiarni", "Zbycie winiarni"),
])
merge_or_add("Antoni", "Mrozowski", "Mrozowski, Antoni Mrozowski", "Kraśnik", "sąsiad, pozwany", [
    w(58, 1718, "właściciel sąsiedniego ogrodu przy winiarni Żmiendzy", "Zbycie winiarni"),
    w(67, 1719, "pozwany w sprawie W. Brzostowskiego i czynszu kościelnego", "Dekret komisarski"),
    w(68, 1719, "zobowiązany do zapłaty czynszu za ojczyma Brzostowskiego", "Dekret komisarski"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz", "Kraśnik", "podwójci, burmistrz", [
    w(59, 1718, "podwójci przy intromisji winiarni Icka Dawidowica", "Zbycie winiarni"),
    w(69, 1719, "burmistrz przy intromisji chałupy Jankowiców", "Sprzedaż chałupy"),
])
merge_or_add("Wawrzyniec", "Brzostowski", "Brzostowski, Wawrzyniec Brzostowski", "Kraśnik", "ławnik, aktor, pozwany", [
    w(59, 1718, "ławnik przy intromisji winiarni Icka Dawidowica", "Zbycie winiarni"),
    w(67, 1719, "aktor w Trybunale Zamoyskim i pozwany o czynsz kościelny", "Dekret komisarski"),
    w(68, 1719, "współpozwany o czynsz wyderkafowy", "Dekret komisarski"),
    w(69, 1719, "aktor przeciw Wojciechowi Gardzikowi o wypasienie jęczmienia", "Sprawa o jęczmień"),
])
merge_or_add("Adam", "Potokowicz", "Potokowicz, Adam Potokowicz", "Kraśnik", "wójt kraśnicki", [
    w(59, 1718, "wójt przy wadze kotłów gorzałczanych w Ratuszu", "Waga kotłów"),
    w(63, 1718, "wójt przy taksie wołu Kazimierza Barankowicza", "Taksa wołu"),
    w(64, 1719, "były wójt oskarżony o ucieczkę Agnieszki Zarzeckiej", "Sprawa kryminalna"),
    w(65, 1719, "skazany na 12 niedziel wieży i zwrot 40 zł za krowę", "Dekret kryminalny"),
    w(70, 1719, "wójt rozpoczynający odbywanie kary wieży", "Manifestacja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimierz Barankowicz", "Kraśnik", "ławnik, mieszczanin", [
    w(59, 1718, "ławnik przy wadze kotłów gorzałczanych w Ratuszu", "Waga kotłów"),
    w(63, 1718, "właściciel taksowanego wołu (40 zł)", "Taksa wołu"),
    w(64, 1719, "pozwany przez Marcina Śmigielskiego o pobicie", "Sprawa o pobicie"),
    w(70, 1719, "rozpoczynający odbywanie kary wieży", "Manifestacja"),
])
merge_or_add("Jan", "Piecha", "Piecha, Jan Piecha", "Kraśnik", "wierzyciel, pozwany", [
    w(61, 1718, "wierzyciel Matyjaszowej Kolakowej na 45 zł i 3 wieprze", "Taksa wieprzów"),
    w(74, 1719, "pozwany przez burmistrza K. Soleckiego o zasiew pola", "Spór o zasiew"),
    w(75, 1719, "zobowiązany do zapłaty 10 zł od roli po jarmarku kwietnim", "Spór o zasiew"),
])
merge_or_add("Icko", "Herszkowic", "Herszkowic, Icko Herszkowic", "Kraśnik", "strona komplanacji (Żyd)", [
    w(61, 1718, "strona komplanacji z J. Pietką i M. Białym", "Komplanacja"),
    w(62, 1718, "ugodzony na 16 zł zamiast 28 zł pretensji", "Komplanacja"),
])
merge_or_add("Tomasz Józef", "Zamoyski", "Zamoyski, Tomasz Józef Zamoyski", "Zamość / Ordynacja", "ordynat na Zamościu", [
    w(62, 1716, "wystawca kopii uniwersału z 16 II 1716 r. o kontrybucjach", "Uniwersał ordynata"),
    w(63, 1716, "podpis pod kopią uniwersału z 1716 r.", "Uniwersał ordynata"),
])
merge_or_add("Marcin", "Kempa", "Kempa, Marcin Kempa", "Kraśnik", "taksator, świadek", [
    w(63, 1718, "taksator wołu Kazimierza Barankowicza", "Taksa wołu"),
    w(72, 1719, "1. świadek w sprawie zniewagi Stanisława Biegaja", "Zeznania"),
])
merge_or_add("Wojciech", "Gardzik", "Gardzik, Wojciech Gardzik", "Kraśnik / Zarzecze", "pozwany", [
    w(67, 1719, "pozwany przez W. Brzostowskiego o szkody w zbożu", "Dekret komisarski"),
    w(69, 1719, "skazany na oddanie 2 ćwierci jęczmienia i 2 grzywny kary", "Sprawa o jęczmień"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Samuel Wierzbowski", "Kraśnik / Ordynacja", "komisarz ordynacki", [
    w(68, 1719, "komisarz podpisujący dekrety z 1719 r.", "Dekret opiekuńczy"),
])
merge_or_add("Jan", "Żochowski", "Żochowski, Jan Żochowski", "Kraśnik / Ordynacja", "komisarz ordynacki", [
    w(68, 1719, "komisarz podpisujący dekrety z 1719 r.", "Dekret opiekuńczy"),
])
merge_or_add("Stanisław", "Kaczanowski", "Kaczanowski, Stanisław Kaczanowski", "Kraśnik", "sprzedający", [
    w(68, 1719, "sprzedający chałupę za Bramą Lubelską za 70 zł", "Sprzedaż chałupy"),
])
merge_or_add("Jan", "Grymuza", "Grymuza, Jan Grymuza", "Kraśnik", "ławnik, pozwany, protestujący", [
    w(69, 1719, "ławnik przy intromisji chałupy Jankowiców", "Sprzedaż chałupy"),
    w(71, 1719, "pozwany przez J. Dudzika i S. Bałagę o 14 zł", "Sprawa o dług"),
    w(72, 1719, "strona dylacji w sprawie o 14 zł", "Sprawa o dług"),
    w(74, 1719, "protestujący z żoną przeciw Janowi Chmielikowi", "Protestacja"),
])
merge_or_add("Lachman", "Szlomowic", "Szlomowic, Lachman Szlomowic", "Kraśnik", "aktor (Żyd)", [
    w(71, 1719, "aktor przeciw Stanisławowi Wiatrakowi o dług za piwo", "Sprawa o dług"),
])
merge_or_add("Stanisław", "Wiatrak", "Wiatrak, Stanisław Wiatrak", "Kraśnik", "pozwany", [
    w(71, 1719, "zobowiązany do przysięgi w sprawie długu za piwo", "Sprawa o dług"),
    w(72, 1719, "pozwany przez Stanisława Biegaja o zniesławienie", "Protestacja"),
    w(73, 1719, "ugodzony z Biegajem na 7 zł 15 gr kosztów i przeprosiny", "Komplanacja"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz, Franciszek Potokowicz", "Kraśnik", "protestujący", [
    w(73, 1719, "protestujący przeciw Andrzejowi Śmigórze o zniewagę żony", "Protestacja"),
])
merge_or_add("Kazimierz", "Solecki", "Solecki, Kazimierz Solecki", "Kraśnik", "burmistrz kraśnicki, aktor", [
    w(74, 1719, "burmistrz aktor przeciw Janowi Piechowi o zasiew pola", "Spór o zasiew"),
    w(75, 1719, "uzyskujący wyrok na 10 zł od Jana Piechy", "Spór o zasiew"),
])

# Weryfikacja 0 duplikatów (nazwisko, imie, miejsce)
seen_keys = set()
for p in gen_data:
    k = (p["nazwisko"], p["imie"], p["miejsce"])
    if k in seen_keys:
        raise AssertionError(f"Duplikat w gen_data: {k}")
    seen_keys.add(k)

# Weryfikacja 100% pokrycia podmiotów z main_data_j29_part3.json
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j29_part3.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j29_part3.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j29_part3.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
