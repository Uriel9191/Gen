#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 20 (skany #1-#497) — Generator bazy genealogicznej J31:
tworzy gen_data_j31_part20.json oraz krasnik_j31_slownik_genealogiczny.csv
na bazie main_data_j31_part20.json.
"""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j31_part20.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

gen_data = []
by_key = {}
by_name_loose = {}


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
        zakres_lat = f"{years[0]}" if len(years) == 1 else (f"{years[0]}–{years[-1]}" if years else "1738")
        p = {
            "lp": len(gen_data) + 1,
            "imie": imie,
            "nazwisko": nazwisko,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_list": skany_list,
            "skany_roboczo": ", ".join(f"#{s}" for s in skany_list),
            "zakres_lat": zakres_lat,
            "liczba_wystapien": len(wystapienia_nowe),
            "wystapienia": list(wystapienia_nowe),
        }
        gen_data.append(p)
        by_key[key] = p
        by_name_loose[(imie.lower(), nazwisko.lower())] = p


CANON = {
    "Wilgocka": ("", "Wilgocka", "JMć Pani Wilgocka", "Okolice Kraśnika (szlachta)", "Żona Antoniego Wilgockiego"),
    "Kaweyna": ("", "Kaweyska", "Kaweyna, Katarzyna Kaweyska?", "Kraśnik (z akt)", "Siostra Krzysztofa Grzymka"),
    "Rubinowa": ("Rubinowa", "[Żydówka bychawska]", "Niewierna Rubinowa Wdowa", "Bychawa", "Obywatelka bychawska, wdowa"),
    "Icek": ("Icek", "[Arendarz kraśnicki]", "Starozakonny Icek", "Kraśnik", "Arendarz kraśnicki"),
    "Baczek z Rzeczycy": ("", "Baczek", "Baczek z Rzeczycy", "Rzeczyca Ziemiańska", "Pozwany o pobicie"),
    "Winiarz z Popkowic": ("", "Winiarz z Popkowic", "Piotr [winiarz z Popkowic]", "Popkowice", "Winiarz w dobrach Stolnikowej z Popkowic"),
    "Stolnikowa z Popkowic": ("", "Stolnikowa z Popkowic", "W. IMć Pani Stolnikowa z Popkowic", "Popkowice", "Właścicielka Popkowic"),
    "Arendarz kraśnicki": ("", "Arendarz kraśnicki", "Arendarz kraśnicki", "Kraśnik", "Arendarz kraśnicki"),
    "Szczupacki": ("", "Szczupacki", "Pan Szczupacki", "Okolice Kraśnika", "Świadek"),
    "Wilczyński": ("", "Wilczyński", "Nieboszczyk Wilczyński", "Kraśnik", "Nieboszczyk (wzm. 1733)"),
    "Wojciech Klenowicz": ("Wojciech", "Klenowicz", "Pan Woyciech Klenowicz, Kleniewski?", "Okolice Kraśnika (szlachta)", "Właściciel depozytu"),
    "Jan Majowski": ("Jan", "Majowski", "J. J. Majowski Notarius mpp", "Kraśnik / okolice", "Notariusz, brat cioteczny W. Klenowicza"),
    "Stefan Sawicz": ("Stefan", "Sawicz", "Stefan Sawicz M.P.", "Kraśnik", "Sędzia / urzędnik podpisujący dekret"),
    "Marcinowa Kępina": ("Marcinowa", "Kępina", "Marcinowa Kępina", "Kraśnik (z akt)", "Obdukowana"),
    "Stanisławowa Rządkowska": ("Stanisławowa", "Rządkowska", "Stanisławowa Rządkowska", "Kraśnik (z akt)", "Wdowa, protestantka"),
    "Józefowa Godowska": ("Józefowa", "Godowska", "Józefowa Godowska", "Kraśnik (z akt)", "Wspomniana w protestacji"),
    "Zysko Jarosławski": ("Zysko", "Jarosławski", "Zysko Jarosławski, Zysko Garbaty", "Kraśnik", "Żyd, wierzyciel z 1733 r."),
    "Małgosia": ("Małgosia", "[Potokowiczówna?]", "Małgosia", "Kraśnik (z akt)", "Siostra Maryanny Potokowiczówny"),
    "Maryanna Smorzonowska": ("Maryanna", "Tokarzowa", "Maryanna Smorzonowska", "Kraśnik (z akt)", "Nieboszczka 1. żona Wojciecha Tokarza"),
    "Maryanna Potokowiczowna": ("Maryanna", "Potokowiczówna", "Maryanna de gente Potokowiczowna", "Kraśnik (z akt)", "Żona Wojciecha Tokarza / wierzycielka"),
    "Ewa Sołoniakowa": ("Ewa", "Sołoniakowa", "Ewa Sołoniakowa, Ewa Przypadowska?", "Góry i Podlesie (Kraśnik)", "Żona Adama Sołoniaka, nabywczyni"),
    "Katarzyna Kaweyna": ("Katarzyna", "Kaweyska", "Katarzyna Kaweyna, Katarzyna Kaweyska", "Kraśnik (z akt)", "Wdowa"),
    "Wojciechowa Kaweyska": ("Wojciechowa", "Kaweyska", "Wojciechowa Kaweyska", "Kraśnik (z akt)", "Uwięziona"),
    "Żydówka Łaskowna": ("", "Żydówka Łaskowna", "Żydówka Łaskowna?", "Kraśnik", "Gospodyni"),
    "Pawłowa Kendralowa": ("Pawłowa", "Kendralowa", "Pawłowa Kendralowa, Pawłowa Gendralowa?, Pawłowa Kendrelowa", "Kraśnik (z akt)", "Aktorka"),
    "Pawłowa Kendrelowa": ("Pawłowa", "Kendralowa", "Pawłowa Kendralowa, Pawłowa Kendrelowa", "Kraśnik (z akt)", "Aktorka"),
    "Kazimierzowa Tokarczykowa": ("Kazimierzowa", "Tokarczykowa", "Kazimierzowa Tokarczykowa", "Przedmieście Piasek (Kraśnik)", "Przedmieszczanka z Piasku, protestantka"),
    "Kazimierzowa Pilaszkiewiczowa": ("Kazimierzowa", "Pilaszkiewiczowa", "Kazimierzowa Pilaszkiewiczowa", "Kraśnik (z akt)", "Obdukowana / pozwana"),
    "J. Dolinowski": ("J.", "Dolinowski", "J. Dolinski SPP", "Kraśnik", "Sędzia pokoju powiatu kraśnickiego XIX w."),
    "Szymon Marszałek": ("Szymon", "Marszałek", "Szymon Marszałek", "Kraśnik", "Burmistrz kraśnicki"),
    "Wojciech Wilczyński": ("Wojciech", "Wilczyński", "Wojciech Wilczyński", "Kraśnik", "Mieszczanin, pozwany"),
    "Wojciechowa Wilczyńska": ("Wojciechowa", "Wilczyńska", "Wojciechowa Wilczyńska", "Kraśnik", "Mieszczanka, pozwana"),
    "Augustynowa Piasecka": ("Augustynowa", "Piasecka", "Augustynowa Piasecka", "Kraśnik", "Świadek"),
    "Miernik": ("Miernik", "[Żyd podmiejski]", "Niewierny Miernik", "Kraśnik (z akt)", "Żyd podmiejski, aktor"),
    "Jakub": ("Jakub", "[Żyd kraśnicki]", "Jakub Żyd", "Kraśnik", "Przedmieszczanin kraśnicki, świadek"),
    "Semocha": ("Semocha", "[Żydówka]", "Semocha Żydówka", "Kraśnik", "Żydówka, wierzycielka"),
    "Zosia": ("Zosia", "[córka]", "Zosia", "Kraśnik (z akt)", "Wspomniana w inkwizycji"),
    "Mateusz": ("Mateusz", "Pilaszkiewicz", "Mateusz", "Kraśnik (z akt)", "Brat Kazimierza Pilaszkiewicza"),
    "Furman z Bychawy": ("", "Furman z Bychawy", "Furman z Bychowa?", "Bychawa", "Furman, dłużnik"),
    "Żyd spod Zamościa": ("", "Żyd spod Zamościa", "Żyd z pod Zamościa", "Okolice Zamościa", "Wierzyciel"),
    "Krotlicz": ("", "Krotlicz", "JMć Pan Krotlicz?", "Korona (wojsko J.K.M.)", "Towarzysz chorągwi J.K.M."),
    "Cynerowicz": ("", "Cynerowicz", "JMć Pan Cynerowicz", "Korona (wojsko J.K.M.)", "Deputowany od komendy wojskowej"),
    "Leon Krzeczowski": ("Leon", "Krzeczkowski", "Leon Krzeczowski", "Korona (wojsko J.K.M.)", "Rotmistrz J.K.M."),
    "Franciszek Dzierżanowski": ("Franciszek", "Dzierżanowski", "Franciszek Dzierżanowski", "Ordynacja Zamojska", "Komisarz generalny Ordynacji Zamojskiej"),
    "Maciej Kamiński": ("Maciej", "Kamiński", "M. J. Kamiński", "Ordynacja Zamojska", "Administrator klucza kraśnickiego"),
    "Józef Suchodolski": ("Józef", "Suchodolski", "JMPan Józef Suchodolski", "Okolice Kraśnika (szlachta)", "Szlachcic"),
    "Alexander Wronowski": ("Alexander", "Wronowski", "JMPan Alexander Wronowski", "Okolice Kraśnika (szlachta)", "Szlachcic"),
    "Troyczakowa": ("", "Troyczakowa", "Troyczakowa", "Kraśnik (z akt)", "Wspomniana w inkwizycji"),
    "Zdybówna": ("", "Zdybówna", "Zdybówna", "Kraśnik (z akt)", "Córka Bartłomieja Zdyba, pobita"),
    "Troyczakówna": ("", "Troyczakówna", "Troyczakówna", "Kraśnik (z akt)", "Córka Jakuba Troyczaka, pobita"),
    "Tomaszewicz": ("", "Tomaszewicz", "JMć Pan Tomaszewicz, Romaszewicz?, Romaszowicz?", "Korona (wojsko J.K.M.)", "Towarzysz chorągwi J.K.M., aktor"),
    "Litman": ("Litman", "[Żyd kraśnicki]", "Niewierny Litman Żyd", "Kraśnik", "Żyd, wierzyciel / aktor"),
    "trzej rękojmie za W. Zakowskiego": ("", "Rękojmie za Wojciecha Zakowskiego", "Uczciwi trzej mężowie rękojmie", "Kraśnik (z akt)", "Rękojmie za W. Zakowskiego"),
    "brat młodszy Michała Sołoniaka": ("", "Sołoniak (brat młodszy Michała)", "Brat młodszy Michała Sołoniaka", "Kraśnik", "Sprawca pobicia"),
    "Syn Rymarzowej wdowy": ("", "Rymarz (syn wdowy Rymarzowej)", "Syn Rymarzowej wdowy", "Kraśnik (z akt)", "Pasterz, obdukowany"),
    "Rymarzowa": ("", "Rymarzowa", "Rymarzowa Wdowa", "Kraśnik (z akt)", "Wdowa, matka obdukowanego"),
    "syn Kazimierza Łysaka": ("", "Łysak (syn Kazimierza)", "Syn Kazimierza Łysaka", "Kraśnik (z akt)", "Sprawca pobicia"),
    "Wielmożny JMć Pan Kommissarz": ("", "Kommissarz Ordynacji Zamojskiej", "Wielmożny JMć Pan Kommissarz", "Ordynacja Zamojska", "Komisarz"),
    "Wielmożny JMć Pan Komisarz": ("", "Kommissarz Ordynacji Zamojskiej", "Wielmożny JMć Pan Komisarz", "Ordynacja Zamojska", "Komisarz"),
    "Labawińscy": ("", "Labawińscy", "Labawińscy (krewni Lewka Eliaszowicza)", "Kraśnik (z akt)", "Krewni Lewka Eliaszowicza"),
    "ojciec Leszkowy": ("", "Ojciec Leszkowy / Lewkowy", "Ojciec Leszkowy, Ojciec Lewkowy?", "Kraśnik (z akt)", "Wspomniany w inkwizycji"),
    "żołnierz skarbowy": ("", "Żołnierz skarbowy", "Żołnierz skarbowy", "Kraśnik (z akt)", "Asysta rezydenta przy konfiskacie chleba"),
    "żołnierze skarbowi": ("", "Żołnierze skarbowi", "Żołnierze skarbowi", "Kraśnik (z akt)", "Asysta porządkowa"),
    "dwaj strażnicy miejscy": ("", "Strażnicy miejscy (dwaj)", "Dwaj strażnicy miejscy", "Kraśnik", "Strażnicy miejscy"),
    "sługa miejski": ("", "Sługa miejski", "Sługa miejski", "Kraśnik", "Sługa miejski"),
    "Maciej Nadrowicz": ("Maciej", "Nadrożowicz", "Maciey Nadrowicz, Maciej Nadrożowicz?", "Zaklików", "Mieszczanin zaklikowski, pobity"),
    "JMć Pan Politański": ("Jan", "Politański", "JMć Pan Politański, Jan Politański", "Okolice Kraśnika (szlachta)", "Szlachcic"),
    "Jan Politański": ("Jan", "Politański", "JMć Pan Politański, Jan Politański", "Okolice Kraśnika (szlachta)", "Szlachcic"),
    "Rochla": ("Rochla", "[Żydówka kraśnicka]", "Rochla (nieboszczka, żona Oszyi)", "Kraśnik", "Wierzycielka, żona Oszyi Moskowicza"),
    "JMć Ksiądz Przeor": ("", "Przeor Klasztoru Kraśnickiego", "JMć Ksiądz Przeor", "Kraśnik (klasztor)", "Przeor"),
    "dziad szpitalny": ("", "Dziad szpitalny", "Dziad szpitalny (nieboszczyk)", "Kraśnik", "Dziad szpitalny"),
    "Zyskowa": ("", "Zyskowa", "Zyskowa, Łyskowa?", "Kraśnik (z akt)", "Nieboszczka"),
    "Sebastian": ("Sebastian", "[parobek]", "Pracowity Sebastyjan Parobek", "Kraśnik (z akt)", "Parobek u Wojciecha Zalewskiego"),
    "Chaimowa": ("Chaimowa", "[Żydówka kraśnicka]", "Chaimowa", "Kraśnik", "Wierzycielka (zastaw trzewików)"),
    "Chaimowa Wdowa": ("Chaimowa", "[Żydówka kraśnicka]", "Chaimowa Wdowa", "Kraśnik", "Wierzycielka (zastaw żupki)"),
    "Węgorek": ("", "Węgorek", "Węgorek, Jakub Węgorkiewicz?", "Kraśnik (z akt)", "Dłużnik"),
    "synowie Mikołaja Okunia": ("", "Okuniowie (synowie Mikołaja)", "Synowie dwaj Sław. Mikołaja Okunia", "Kraśnik", "Sprawcy pobicia"),
    "Hamiel": ("Hamiel", "[służebny młynarza]", "Hamiel, Daniel?, Kamiel?", "Kraśnik (z akt)", "Służebny młynarza przedmiejskiego"),
    "Kłyszowski": ("Kazimierz", "Kłyszowski", "Kazimierz Kłyszowski, Kłyszkowski?", "Kraśnik", "Dzwonnik kościelny, świadek"),
    "Kazimierz Kłyszowski": ("Kazimierz", "Kłyszowski", "Kazimierz Kłyszowski, Kłyszkowski?", "Kraśnik", "Dzwonnik kościelny, świadek"),
    "Kucharz Żołądkowski": ("", "Kucharz Żołądkowski", "Kucharz Żołądkowski", "Kraśnik (z akt)", "Wspomniany w inkwizycji"),
    "stary Izrael": ("Izrael", "[stary Żyd kraśnicki]", "Stary Izrael", "Kraśnik", "Właściciel browaru"),
    "arendarze kraśniccy z 1740 r.": ("", "Arendarze kraśniccy (1740 r.)", "Niewierni Arendarze z 1740 r.", "Kraśnik", "Arendarze kraśniccy"),
    "Feydza": ("Feydza", "Abramowiczówna", "Feydza, Feyga", "Kraśnik", "Wdowa, córka Manela i Lei Abramowiczów"),
    "M. Potąpowa": ("M.", "Potąpowa", "M. Potąpowa, M. Kołompa?", "Kraśnik (z akt)", "Właścicielka stodoły"),
    "Sędzia Duchowny": ("", "Sędzia Duchowny (żydowski)", "Sędzia Duchowny", "Kraśnik", "Sędzia duchowny żydowski"),
    "Berek": ("Berek", "[Żyd kraśnicki]", "Berek", "Kraśnik", "Mąż Maryanki"),
    "Maryanka": ("Maryanka", "[niewiastka]", "Maryanka", "Kraśnik (z akt)", "Niewiastka żydowska, kwitowana"),
    "Kubakowie czterej": ("", "Kubakowie (czterej)", "Kubakowie czterej ze wsi Ponikw", "Ponikwy", "Sprawcy pobicia"),
    "Kozioł piąty": ("", "Kozioł (piąty)", "Kozioł piąty ze wsi Ponikw", "Ponikwy", "Sprawca pobicia"),
    "Bracia Starsi do Mogiłek Żydowskich": ("", "Bracia Starsi do Mogiłek Żydowskich", "Bracia Starsi do Mogiłek Żydowskich", "Kraśnik", "Nabywcy ogródka"),
    "chłopi z Wilkołaza": ("", "Chłopi z Wilkołaza", "Chłopi z Wilkołaza", "Wilkołaz", "Pozwani o napad i rabunek"),
    "Szymon Peres": ("Szymon", "Peres", "Szymon Peres?", "Kraśnik (z akt)", "Wspomniany w wyroku cechowym"),
    "Gierszyn": ("Gierszon", "[zięć Mośka Eliaszowicza]", "Niewierny Gierszyn zięć Mośka Eliaszowicza", "Kraśnik", "Właściciel koni w szkodzie"),
    "syn Tomasza Rachonia": ("", "Rachoń (syn Tomasza)", "Syn Tomasza Rachonia", "Kraśnik (z akt)", "Parobek u Pawła Biegaja"),
    "Szaul Wigdorowicz": ("Szauł", "Wigdorowicz", "Szauł Wigdorowicz, Szaul Wigdorowicz", "Kraśnik", "Starozakonny obywatel kraśnicki"),
    "Saul Wigdorowicz": ("Szauł", "Wigdorowicz", "Szauł Wigdorowicz, Saul Wigdorowicz", "Kraśnik", "Starozakonny obywatel kraśnicki"),
    "Kępina": ("", "Kępina", "Kępina (siostra świadka)", "Kraśnik (z akt)", "Wspomniana w inkwizycji"),
    "stara Łapiska": ("", "Łapiska (stara)", "Stara Łapiska", "Kraśnik (z akt)", "Teściowa, pozwana"),
    "bracia Grzymkowie": ("", "Grzymkowie (bracia rodzeni)", "Bracia Grzymkowie", "Kraśnik (z akt)", "Pozwani o szkodę w owsie"),
    "Cech Krawiecki Żydowski": ("", "Cech Krawiecki Żydowski", "Niewierni Krawcy Całego Cechu Krawieckiego", "Kraśnik", "Bractwo i cech krawiecki żydowski"),
    "Anna": ("Anna", "[służebna]", "Anna dziewczyna (była służebna u B. Furmana)", "Kraśnik (z akt)", "Świadek"),
    "Izrael piekarz": ("Izrael", "[piekarz kraśnicki]", "Izrael piekarz", "Kraśnik", "Piekarz"),
    "Żydzi Krawcy Kraśniccy": ("", "Krawcy Żydowscy Kraśniccy", "Żydzi Krawcy Obywatele Kraśniccy", "Kraśnik", "Instygatorzy"),
    "Krawcy Żydowscy": ("", "Krawcy Żydowscy Kraśniccy", "Krawcy Żydowscy", "Kraśnik", "Pozwani"),
    "syn Szapsy": ("", "Lewkowicz (syn Szapsy)", "Syn Szapsy Lewkowicza", "Kraśnik", "Pozwany o pobicie"),
    "Pinkwas": ("Pinkwas", "[starszy żydowski]", "Pinkwas (starszy)", "Kraśnik", "Starszy synagogi kraśnickiej"),
    "Ayzyk": ("Ayzyk", "[starszy żydowski]", "Ayzyk (starszy)", "Kraśnik", "Starszy synagogi kraśnickiej"),
    "Wulw Krawiec": ("Wulw", "[krawiec]", "Wulw Krawiec", "Kraśnik", "Krawiec żydowski"),
    "Wigdor Czapnik": ("Wigdor", "[czapnik]", "Wigdor Czapnik", "Kraśnik", "Czapnik żydowski"),
    "Jadwiga": ("Jadwiga", "[kraśniczanka]", "Jadwiga", "Kraśnik (z akt)", "Wspomniana w inkwizycji"),
    "żona Kazimierza Drozdka": ("", "Drozdkowa (żona Kazimierza)", "Żona Kazimierza Drozdka", "Bełżyce / Kraśnik", "Zeznająca"),
    "Ćwikliński": ("", "Ćwikliński", "Ćwikliński", "Kraśnik (z akt)", "Sąsiad"),
    "Kamieński": ("", "Kamieński", "Kamieński", "Kraśnik (z akt)", "Sąsiad"),
    "Sendyk": ("", "Sendyk", "Sendyk w bożnicy kraśnickiej", "Kraśnik", "Sendyk w bożnicy"),
    "Barankowicz": ("", "Barankowicz", "Barankowicz", "Kraśnik (z akt)", "Sąsiad"),
    "Janczyk": ("", "Janczyk", "Janczyk", "Przedmieście Zarzecze (Kraśnik)", "Sąsiad na Zarzeczu"),
    "Pan Okuń": ("", "Okuń (Pan, młodzian)", "Sławetnie Urodzony Pan Okuń Młodzian", "Kraśnik", "Obdukowany"),
    "Pocztyk": ("Pocztyk", "[Żyd kraśnicki]", "Pocztyk (Żyd niewierny)", "Kraśnik", "Wzmiankowany w nocie z 1744 r."),
    # Partia 9 (skany 201-225)
    "Kochowski": ("", "Kochowski", "Wielmożny JMć Pan Kochowski", "Ordynacja Zamojska", "Komisarz"),
    "W. Woinowski": ("W.", "Woinowski", "W. Woinowski, Woynowski?", "Kraśnik / okolice", "Kwitujący donację"),
    "Latoszowicz": ("", "Latoszowicz (syn zmarłego)", "Syn zmarłego Latoszowicza", "Kraśnik (z akt)", "Pozwany o jęczmień"),
    "Syn Jakuba Latoszowicza": ("", "Latoszowicz (syn Jakuba)", "Syn Jakuba Latoszowicza", "Kraśnik (z akt)", "Poszedł do Ordyi"),
    "Bryczkowa": ("", "Bryczkowa", "Bryczkowa (żona Macieja)", "Kraśnik", "Wspomniana w zeznaniu"),
    "Abca Arendarz": ("Abca", "[arendarz kraśnicki]", "Starozakonny Abca Arendarz", "Kraśnik", "Arendarz kraśnicki"),
    "Młynarz Grzebienny": ("Jakub", "Bielecki", "Młynarz Grzebienny", "Kraśnik", "Młynarz grzebienny"),
    "Młynarka Grzebienna": ("", "Bielecka (Młynarka Grzebienna)", "Młynarka Grzebienna", "Kraśnik", "Żona młynarza grzebiennego"),
    "Skoraicz": ("", "Skoraicz", "Nieboszczyk Skoraicz", "Kraśnik (z akt)", "Dawny gospodarz"),
    "Jędrzej": ("Jędrzej", "[dawny gospodarz]", "Nieboszczyk Jędrzej", "Kraśnik (z akt)", "Dawny gospodarz"),
    "Wardęgowa": ("Agnieszka", "Wardęgowa", "Wojciechowa Wardężyna, Agnieszka Wardęgowa", "Kraśnik", "Żona Wojciecha Wardęgi, aktorka"),
    "Wojciechowa Wardężyna": ("Agnieszka", "Wardęgowa", "Wojciechowa Wardężyna, Agnieszka Wardęgowa", "Kraśnik", "Żona Wojciecha Wardęgi, aktorka"),
    "Antonikowa": ("", "Antonikowa", "Uczciwa Antonikowa Wdowa", "Kraśnik", "Wdowa, pozwana o kwaterę pola"),
    "Żydówka Zelichowska": ("", "Zelichowska (Żydówka)", "Niewierna Żydówka Zelichowska, Zelichowa?", "Kraśnik", "Wdowa, zeznająca"),
    "Syn Jana Jazdzyka": ("", "Jazdzyk (syn Jana)", "Syn Jana Jazdzyka", "Kraśnik (z akt)", "Wspomniany w protestacji"),
    "Córka Kazimierzowej Bartoszkowej": ("", "Bartoszkówna (córka Kazimierzowej)", "Córka Kazimierzowej Bartoszkowej", "Kraśnik (z akt)", "Obdukowana / aktorka"),
    "Córka Bartoszkowej": ("", "Bartoszkówna (córka Kazimierzowej)", "Córka Bartoszkowej", "Kraśnik (z akt)", "Aktorka"),
    "Chłopak służebny Jana Garczyńskiego": ("", "Chłopak służebny (u J. Garczyńskiego)", "Chłopak służebny Jana Garczyńskiego", "Kraśnik (z akt)", "Sprawca skaleczenia palca"),
    "Jan Malicki": ("Jan", "Malicki", "Pan Jan Malicki", "Kraśnik (z akt)", "Zastawiający żupkę"),
    "Mieszczanin bychawski": ("", "Mieszczanin bychawski", "Mieszczanin bychawski", "Bychawa", "Nabywca klaczy"),
    "Człowiek z Bobów": ("", "Człowiek z Bobów", "Człowiek z Bobów", "Boby", "Handlujący klaczą"),
    "Żyd z Józefowa": ("", "Żyd z Józefowa", "Żyd z Józefowa", "Józefów", "Kupiec klaczy"),
    "Mieszczanin józefowski": ("", "Mieszczanin józefowski", "Mieszczanin józefowski", "Józefów", "Świadek rozpoznania klaczy"),
    "Ksiądz Proboszcz kraśnicki": ("", "Proboszcz kraśnicki", "JMć Xiądz Proboszcz Kraśnicki", "Kraśnik", "Proboszcz kraśnicki"),
    "Córka Pawłowej Gorczycowej": ("", "Gorczycówna (córka Pawłowej)", "Córka Pawłowej Gorczycowej", "Kraśnik (z akt)", "Pobita"),
    "Michel": ("Michel", "[miernik ze Młyna Podmiejskiego]", "Niewierny Michel Miernik", "Kraśnik", "Żyd, miernik ze Młyna Podmiejskiego"),
    "Woźnica JM Pana Porucznika": ("", "Woźnica JM Pana Porucznika", "Woźnica JM Pana Porucznika", "Kraśnik (z akt)", "Świadek bójki we młynie"),
    "Syn Jana Morela": ("", "Morel (syn Jana)", "Syn Jana Morela", "Kraśnik", "Wtrącony do więzienia cechowego"),
    "Pierwsza żona Wawrzyńca Jeża": ("", "Jeżowa (1. żona Wawrzyńca)", "Nieboszczka siostra Adamowej Gładachy", "Kraśnik (z akt)", "Nieboszczka"),
    "Dłużniczka": ("", "Dłużniczka (niepodpisana)", "Dłużniczka na pszczołach", "Kraśnik (z akt)", "Wystawczyni skryptu dla Bejli"),
    "Bejla córka Zachmana": ("Bejla", "Zachmanówna", "Niewierna Bejla córka Zachmana", "Kraśnik", "Wierzycielka"),
    "Tyrawski": ("", "Tyrawski", "Tyrawski", "Kraśnik (z akt)", "Dawny posiadacz pustek"),
    "Katarzyna": ("Katarzyna", "[wierzycielka Troyczaków]", "Katarzyna (żona Walentego)", "Kraśnik (z akt)", "Wierzycielka"),
    "Walenty": ("Walenty", "[mąż Katarzyny]", "Walenty (mąż Katarzyny)", "Kraśnik (z akt)", "Wierzyciel"),
    "Pan Wójt": ("Szymon", "Szankiewicz", "Pan Wójt", "Kraśnik", "Wójt kraśnicki"),
    "Żona Lejbusia Boruchowicza": ("", "Boruchowiczowa (żona Lejbusia)", "Małżonka Lejbusia Boruchowicza", "Kraśnik", "Manifestantka, pobita w winiarni"),
    "Pani Kunicka": ("", "Kunicka", "Pani Kunicka", "Kraśnik", "Świadek"),
    # Partia 10 (skany 226-250)
    "Łaganowa": ("Maryanna", "Raganowa", "Łaganowa, Raganowa?, Maryanna Raganowa", "Kraśnik (z akt)", "Nieboszczka"),
    "Maryanna Raganowa": ("Maryanna", "Raganowa", "Łaganowa, Raganowa?, Maryanna Raganowa", "Kraśnik (z akt)", "Nieboszczka"),
    "Żona Wawrzyńca Jeża": ("Zuzanna", "Jeżowa", "Zuzanna Jeżowa, Żona Wawrzyńca Jeża", "Kraśnik (z akt)", "Nieboszczka 1. żona Wawrzyńca Jeża"),
    "Zuzanna Jeżowa": ("Zuzanna", "Jeżowa", "Zuzanna Jeżowa, Żona Wawrzyńca Jeża", "Kraśnik (z akt)", "Nieboszczka 1. żona Wawrzyńca Jeża"),
    "Mikołajowa Gajowczykowa": ("Regina", "Gajowczykowa", "Mikołajowa Gajowczykowa, Regina Gajowczykowa, Reina Gajowczykowa", "Budzyń", "Wdowa ze wsi Budzynia"),
    "Regina Gajowczykowa": ("Regina", "Gajowczykowa", "Mikołajowa Gajowczykowa, Regina Gajowczykowa, Reina Gajowczykowa", "Budzyń", "Wdowa ze wsi Budzynia"),
    "Instygator Zamku Zamoyskiego": ("", "Instygator Zamku Zamoyskiego", "Instygator Zamku Zamoyskiego", "Zamość / Ordynacja Zamojska", "Instygator sądowy"),
    "Nieboszczyk Grzynek": ("Wojciech", "Grzynek", "Nieboszczyk Grzynek", "Kraśnik (z akt)", "Nieboszczyk mąż Wojciechowowej Grzynczyny"),
    "Syn Leybusia Boruchowicza": ("", "Boruchowicz (syn Leybusia)", "Syn Leybusia Boruchowicza", "Kraśnik", "Pobity"),
    "Syn Stanisława Kilianka": ("", "Kilijanek (syn Stanisława)", "Syn Stanisława Kilianka", "Kraśnik", "Sprawca pobicia"),
    "Nowaczek": ("Mikołaj", "Nowaczek", "Nowaczek, Mikołaj Nowaczek", "Przedmieście Zarzecze (Kraśnik)", "Posiadacz kwatery Medalińskiej"),
    "Dwaj winiarze": ("", "Winiarze (katolik i Żyd)", "Dwaj winiarze (katolik i Żyd)", "Kraśnik", "Biegli sądowi"),
    "Córka Antoniego Janickiego": ("", "Janicka (córka Antoniego)", "Córka Antoniego Janickiego", "Kraśnik", "Odbiorczyni płótna i trzewików"),
    "Starsi Synagogi Kraśnickiej": ("", "Starsi Synagogi Kraśnickiej", "Starsi Synagogi Kraśnickiej", "Kraśnik", "Starszyzna żydowska"),
    "Mieszczanin urzędowski": ("", "Mieszczanin urzędowski", "Mieszczanin urzędowski", "Urzędów", "Opiekun podrzuconego dziecka"),
    "Żona mieszczanina urzędowskiego": ("", "Mieszczanka urzędowska", "Żona mieszczanina urzędowskiego", "Urzędów", "Karmicielka podrzuconego dziecka"),
    "Wojtkówna": ("", "Wojtkówna", "Wojtkówna (żona Wojciecha Kostki)", "Przedmieście Zarzecze (Kraśnik)", "Żona Wojciecha Kostki"),
    "Córka Wojciecha Kostki": ("", "Sałamonowa (córka Wojciecha Kostki)", "Córka Wojciecha Kostki", "Skoków", "Żona Szymona Sałamona"),
    "Małochowa": ("", "Małochowa", "Małochowa, Małoszkowa? (siostra A. Piotrowczyka)", "Przedmieście Zarzecze (Kraśnik)", "Wdowa, żona Szymona Kostki-Starobrata"),
    "Żona Jana Czołeja": ("", "Czołejowa (żona Jana)", "Żona Jana Czołeja", "Przedmieście Zarzecze (Kraśnik)", "Krewna Kostków-Starobratów"),
    "Pawłowski": ("", "Pawłowski", "Pawłowski", "Kraśnik (z akt)", "Kwitujący z pobicia"),
    "Żołnierz": ("", "Żołnierz", "Żołnierz (z 1742 r.)", "Kraśnik (z akt)", "Wspomniany w dekrecie obyczajowym"),
    "Żona Saula Wigdorowicza": ("", "Wigdorowiczowa (żona Saula)", "Żona Saula Wigdorowicza", "Kraśnik", "Odbiorczyni pieniędzy"),
    "JMć Pan Sawicz": ("Stefan", "Sawicz", "JMć Pan Sawicz, Stefan Sawicz M.P.", "Kraśnik", "Sędzia"),
    "Strzałkowski": ("", "Strzałkowski", "Nieboszczyk Strzałkowski, Serszatkowski?", "Kraśnik", "Nieboszczyk świadek"),
    "Brat Wojciecha Troyczaka": ("Józef", "Troyczak", "Brat Wojciecha Troyczaka", "Kraśnik", "Świadek"),
    "Rodzice Franciszka Barankowicza": ("", "Barankowiczowie (rodzice Franciszka)", "Nieboszczyki rodzice Franciszka Barankowicza", "Kraśnik", "Dłużnicy Samsona Majerowicza"),
    # Partia 11 (skany 251-275)
    "Reyza": ("Reyza", "[Żydówka kraśnicka]", "Reyza Żydówka", "Kraśnik", "Wierzycielka"),
    "Matka Franciszka Barankowicza": ("", "Barankowiczowa (matka Franciszka)", "Matka Franciszka Barankowicza", "Kraśnik", "Dłużniczka Reyzy"),
    "Ojciec Franciszka Barankowicza": ("", "Barankowicz (ojciec Franciszka)", "Ojciec nieboszczyk Franciszka Barankowicza", "Kraśnik", "Nieboszczyk"),
    "Czeladnik z Warszawy": ("", "Czeladnik szewski (z Warszawy)", "Czeladnik z Warszawy", "Warszawa / Kraśnik", "Czeladnik u S. Kidacza"),
    "Chłopczyk Augustyna Piaseckiego": ("", "Piasecki (syn Augustyna)", "Chłopczyk Augustyna Piaseckiego", "Kraśnik", "Pobity biczem"),
    "Syn Augustyna Piaseckiego": ("", "Piasecki (syn Augustyna)", "Syn Augustyna Piaseckiego", "Kraśnik", "Pobity biczem"),
    "Bracia Cechu Szewskiego": ("", "Cech Kunsztu Szewskiego", "Bracia Cechu Szewskiego", "Kraśnik", "Cech szewski"),
    "Miernik ze młyna": ("Michel", "[miernik ze Młyna Podmiejskiego]", "Miernik ze młyna", "Kraśnik", "Miernik"),
    "Matka Antoniego Tokarczyka": ("", "Tokarczykowa (matka Antoniego)", "Matka Antoniego Tokarczyka", "Kraśnik", "Wspomniana w protestacji"),
    "Małżonka Franciszka Potokowicza": ("Franciszkowa", "Potokowiczowa", "Franciszkowa Potokowiczowa, Małżonka Franciszka Potokowicza", "Kraśnik", "Żona Franciszka Potokowicza"),
    "Franciszkowa Potokowiczowa": ("Franciszkowa", "Potokowiczowa", "Franciszkowa Potokowiczowa, Małżonka Franciszka Potokowicza", "Kraśnik", "Żona Franciszka Potokowicza"),
    "Syn Pawłowej Świetlińskiej": ("", "Świetliński (syn Pawłowej)", "Syn Pawłowej Świetlińskiej", "Kraśnik", "Wspomniany w inkwizycji"),
    "Dzieciołowska Żołnierka": ("", "Dzieciołowska (Żołnierka)", "Dzieciołowska Żołnierka", "Kraśnik (z akt)", "Świadek"),
    "Żona Dominika Frankiewicza": ("", "Frankiewiczowa (żona Dominika)", "Żona Dominika Frankiewicza", "Kraśnik", "Żona organisty"),
    "Horckowa Eliaszowiczowa": ("Horckowa", "Eliaszowiczowa", "Horckowa Eliaszowiczowa, Horeckowa Eliaszowiczowa?", "Kraśnik", "Obywatelka kraśnicka, wierzycielka"),
    "Stary Żyd Horckowy": ("", "Horckowy (stary Żyd)", "Stary Żyd Horckowy", "Kraśnik", "Wierzyciel z 1735 r."),
    "Syn Bartosza Rzadkowskiego": ("", "Rzadkowski (syn Bartosza)", "Syn Bartłomieja Rzadkowskiego", "Kraśnik", "Uczestnik bójki"),
    "Syn Bartłomieja Rzadkowskiego": ("", "Rzadkowski (syn Bartosza)", "Syn Bartłomieja Rzadkowskiego", "Kraśnik", "Uczestnik bójki"),
    "Matka Adamowej Pefsoniakowej": ("", "Matka Adamowej Pefsoniakowej", "Matka Adamowej Pefsoniakowej", "Budzyń", "Mieszkanka Budzynia"),
    "Matka Łukasza Macała": ("", "Macałowa (matka Łukasza)", "Nieboszczka matka Łukasza Macała", "Kraśnik / Urzędów", "Wdowa po Józefie Macale"),
    "Ksiądz Scholastyk": ("", "Scholastyk (ksiądz)", "JMć Xiądz Scholastyk", "Urzędów / Kraśnik", "Duchowny"),
    "Córka Wilczkowa": ("", "Wilczyńska (córka Macieja)", "Córka Wilczkowa, Córka Macieja Wilczyńskiego", "Kraśnik", "Wspomniana w inkwizycji"),
    "Córka Macieja Wilczyńskiego": ("", "Wilczyńska (córka Macieja)", "Córka Wilczkowa, Córka Macieja Wilczyńskiego", "Kraśnik", "Wspomniana w inkwizycji"),
    "Żona Marcina Morela": ("Marcinowa", "Morelikowa", "Marcinowa Morelikowa, Żona Marcina Morela", "Kraśnik", "Żona Marcina Morela"),
    "Marcinowa Morelikowa": ("Marcinowa", "Morelikowa", "Marcinowa Morelikowa, Żona Marcina Morela", "Kraśnik", "Żona Marcina Morela"),
    "Parobek dworski ze wsi Kłodnicy": ("", "Parobek dworski z Kłodnicy", "Parobek dworski ze wsi Słodnicy/Kłodnicy", "Kłodnica", "Sprawca pobicia"),
    "Małżonka Pawła Wiatra": ("", "Wiatrowa (żona Pawła)", "Małżonka Pawła Wiatra", "Kraśnik (z akt)", "Pozwana"),
    "Świderski": ("", "Świderski (podskarbi)", "IMć Pan Świderski", "Ordynacja Zamojska", "Podskarbi Ordynacji Zamoyskiej"),
    "JMć Pan Administrator": ("Maciej", "Kamiński", "JMć Pan Administrator, M. J. Kamiński", "Ordynacja Zamojska", "Administrator klucza kraśnickiego"),
    "Nieboszczyk Antonik": ("Bartłomiej", "Antonik", "Nieboszczyk Antonik, Bartłomiej Antonik", "Kraśnik", "Nieboszczyk mąż Bartłomiejowej Antonikowej"),
    "Bartłomiejowa Antonikowa": ("Maryanna", "Antonikowa", "Bartłomiejowa Antonikowa, Maryanna Antonikowa, Bartoszowa Wójcikowa", "Kraśnik", "Wdowa"),
    "Bartoszowa Wójcikowa": ("Maryanna", "Antonikowa", "Bartłomiejowa Antonikowa, Maryanna Antonikowa, Bartoszowa Wójcikowa", "Kraśnik", "Wdowa"),
    "Maryanna Antonikowa": ("Maryanna", "Antonikowa", "Bartłomiejowa Antonikowa, Maryanna Antonikowa, Bartoszowa Wójcikowa", "Kraśnik", "Wdowa"),
    # Partia 18 (skany 276-300)
    "Paweł Rymarczyk": ("Paweł", "Rymarczyk", "Paweł Rymarczyk", "Przedmieście Zarzecze (Kraśnik)", "Nieboszczyk testator"),
    "Żona Pawła Rymarczyka": ("Pawłowa", "Rymarzowa", "Pawłowa Rymarzowa, Żona Pawła Rymarczyka", "Przedmieście Piasek / Zarzecze (Kraśnik)", "Wdowa"),
    "Czworo dzieci z drugiego małżeństwa Pawła Rymarczyka": ("", "Rymarczykowie (dzieci z 2. małżeństwa Pawła)", "Czworo dzieci z drugiego małżeństwa Pawła Rymarczyka", "Przedmieście Zarzecze (Kraśnik)", "Spadkobiercy ćwierci na Zarzeczu"),
    "Brat Pawła Rymarczyka": ("", "Rymarczyk (brat Pawła)", "Brat Pawła Rymarczyka", "Kraśnik (z akt)", "Dłużnik 4 krów"),
    "Dzieci Pawła Rymarczyka": ("", "Rymarczykowie (dzieci Pawła)", "Dzieci Pawła Rymarczyka", "Kraśnik (z akt)", "Kwitowani z testamentu"),
    "Boruch": ("Boruch", "[były winiarz Eliasza Moskowicza]", "Niewierny Boruch Winiarz", "Kraśnik", "Były winiarz Eliasza Moskowicza"),
    "Ślusarz Młyński": ("Jakub", "Wojciechowski", "Ślusarz Młyński, Jakub Wojciechowski", "Kraśnik", "Ślusarz, świadek"),
    "Żona Jana Boguty": ("", "Bogutowa (żona Jana)", "Żona Jana Boguty", "Kraśnik", "Rozwadzająca bójkę"),
    "Szwagrzyk": ("", "Szwagrzyk", "Szwagrzyk, Szewczyk?", "Kraśnik (z akt)", "Przybysz do Kraśnika, obwiniony o pobicie"),
    "Żona Jana Okonia": ("", "Okoniowa (żona Jana)", "Żona Jana Okonia", "Kraśnik", "Świadek"),
    "Żona Szymona Decyka": ("", "Decykowa (żona Szymona)", "Żona Szymona Decyka", "Budzyń", "Pobita luśnią"),
    "Cerulik": ("", "Cerulik (leczący Sz. Decyka)", "Cerulik", "Kraśnik", "Cyrulik"),
    "Człowiek ze Skorczyc": ("", "Człowiek ze Skorczyc", "Człowiek ze Skorczyc", "Skorczyce", "Sprzedawca żupki"),
    "Małżonka Józefa Saulowicza": ("", "Saulowiczowa (żona Józefa)", "Małżonka Józefa Saulowicza", "Kraśnik", "Manifestantka"),
    "Małżonka Wojciecha Czostkowicza": ("", "Czostkowiczowa (żona Wojciecha)", "Małżonka Wojciecha Czostkowicza, Wojciechowa Czostkowiczowa", "Kraśnik", "Pozwana"),
    "Wojciechowa Czostkowiczowa": ("", "Czostkowiczowa (żona Wojciecha)", "Małżonka Wojciecha Czostkowicza, Wojciechowa Czostkowiczowa", "Kraśnik", "Pozwana"),
    "Pani Turzyńska": ("", "Turzyńska", "Pani Turzyńska", "Kraśnik", "Towarzyszka Czostkowiczowej"),
    "Szatan": ("", "Szatan", "Szatan, Satówka?", "Kraśnik (z akt)", "Wspomniany w inkwizycji"),
    "Jasiewiczowa": ("", "Jasiewiczowa", "Uczciwa Jasiewiczowa Wdowa", "Kraśnik", "Wdowa, aktorka"),
    "Córka Jasiewiczowej": ("", "Jasiewiczówna (córka wdowy)", "Córka Jasiewiczowej", "Kraśnik", "Wspomniana w dekrecie"),
    "Mosiek Rzeźnik": ("Mosiek", "[rzeźnik]", "Niewierny Mosiek Rzeźnik", "Kraśnik", "Rzeźnik żydowski, aktor"),
    "Córka Stanisława Pryczka": ("", "Pryczkówna (córka Stanisława)", "Córka Stanisława Pryczka", "Kraśnik", "Skaleczona w głowę"),
    # --- Partia 19 (#451-#475) ---
    "Wawrzyniec Paździk": ("Wawrzyniec", "Paździk", "Wawrzyniec Paździk, Paździyko?", "Kraśnik (z akt)", "Kwitujący odbiór należytości od macochy"),
    "Tomasz Antoni Ordynat Zamoyski": ("Tomasz Antoni", "Zamoyski", "Tomasz Antoni Ordynat Zamoyski", "Zamość / Ordynacja Zamoyska", "Ordynat Zamoyski, Wojewoda Lubelski, Starosta Płoskirowski i Tarnowski, Pułkownik Wojsk JKMci"),
    "Imć Pan Blumdorg": ("", "Blumdorg", "Imć Pan Blumdorg, Blumdorf?", "Ordynacja Zamoyska", "Odbiorca skór z uniwersału Ordynata Zamoyskiego"),
    "Wojciech Wilczyński z małżonką": ("Wojciech", "Wilczyński", "Wojciech Wilczyński z małżonką", "Kraśnik", "Sławetny, pozwany o tatarkę"),
    "Stanisław Zdybiowicz ze Zarzecza": ("Stanisław", "Zdybiowicz", "Stanisław Zdybiowicz ze Zarzecza, Zdziebiowicz?", "Zarzecze", "Sławetny, świadek"),
    "Kozakowa": ("", "Kozakowa", "Kozakowa, żona Sebastiana Kozaka", "Kraśnik", "Żona Sebastiana Kozaka"),
    "Kiliankowa": ("", "Kiliankowa", "Kiliankowa, żona Stanisława Kilianka", "Kraśnik", "Żona Stanisława Kilianka"),
    "Stanisław Kilianek z małżonką": ("Stanisław", "Kilianek", "Stanisław Kilianek z małżonką", "Kraśnik", "Uczciwy, aktor"),
    "Stanisław Kilianek z żoną": ("Stanisław", "Kilianek", "Stanisław Kilianek z żoną", "Kraśnik", "Uczciwy, aktor"),
    "Sebastian Kozaczek z żoną": ("Sebastian", "Kozaczek", "Sebastian Kozaczek z żoną", "Kraśnik", "Uczciwy, pozwany"),
    "Kazimierz Rachwit": ("Kazimierz", "Rachwit", "Kazimierz Rachwit", "Kraśnik", "Uczciwy, Magister kunsztu ciesielskiego"),
    "Szymon Żyd": ("Szymon", "[karczmarz kraśnicki]", "Szymon Żyd", "Kraśnik", "Karczmarz kraśnicki"),
    "Wilkowa Wdowa": ("", "Wilkowa", "Wilkowa Wdowa", "Kraśnik", "Wdowa, właścicielka zastawu"),
    "Białka Lewkowa Żydówka": ("Białka", "Lewkowa", "Białka Lewkowa Żydówka", "Kraśnik", "Wierzycielka zastawna"),
    "Borek Markowicz": ("Borek", "Markowicz", "Starozakonny Borek Markowicz", "Kraśnik", "Starozakonny, obywatel kraśnicki"),
    "Jakub Bielecki z małżonką": ("Jakub", "Bielecki", "Jakub Bielecki z małżonką", "Kraśnik", "Uczciwy, aktor"),
    "Córka Kazimierza Pilaszkiewicza": ("", "Pilaszkiewiczówna", "Córka Kazimierza Pilaszkiewicza", "Kraśnik", "Wspomniana w inkwizycji o płótno"),
    "Antoni Sorytkowski": ("Antoni", "Sorytkowski", "Antoni Sorytkowski, Korytkowski?", "Kraśnik", "Komplanator"),
    "Mikołaj Biegan": ("Mikołaj", "Biegan", "Mikołaj Biegan, Biegay?", "Kraśnik", "Komplanator"),
    "Antoni Szulcański": ("Antoni", "Szulciński", "Antoni Szulciński, Szulcański?", "Kraśnik", "Uczciwy, brat cechowy"),
    "Jan Ćwik z małżonką": ("Jan", "Ćwik", "Jan Ćwik z małżonką", "Kraśnik", "Uczciwy, obwiniony o zniewagę we młynie"),
    "Jędrzej Piasecki": ("Jędrzej", "Piasecki", "Jędrzej Piasecki", "Janów Lubelski", "Cechmistrz kunsztu szewskiego janowskiego"),
    "Jakub Żyć": ("Jakub", "Żyć", "Jakub Żyć", "Janów Lubelski", "Brat cechowy kunsztu szewskiego janowskiego"),
    "Imć Pan Żółtowski": ("", "Żółtowski", "Imć Pan Żółtowski", "Okolice Kraśnika", "Pisarz prowentowy"),
    "Imć Pan Zebrzydowski": ("", "Zebrzydowski", "Imć Pan Zebrzydowski, Żebrowski?", "Okolice Kraśnika", "Urzędnik dworski"),
    "Marcin Zbystaw": ("Marcin", "Zbystaw", "Imć Pan Marcin Zbystaw", "Wyżnica", "Administrator wyżnicki"),
    "Imć Ksiądz Bobrowski": ("", "Bobrowski", "Imć Ksiądz Bobrowski", "Zakonu Dominikańskiego", "Ksiądz zakonu dominikańskiego, okradziony w Kraśniku"),
    "Majer Eliaszowicz z żoną": ("Majer", "Eliaszowicz", "Majer Eliaszowicz z żoną", "Kraśnik", "Żyd, obywatel kraśnicki"),
    "Paweł Kowalus": ("Paweł", "Kowalus", "Paweł Kowalus", "Modliborzyce", "Mieszczanin miasta Modliborzyc"),
    "Stanisław Zarzycki": ("Stanisław", "Zarzycki", "Zacnie Sławetny Stanisław Zarzycki", "Chodel", "Wójt miasta Chodla"),
    "Michał Wroncki": ("Michał", "Wroncki", "Uczciwy Michał Wroncki", "Chodel", "Mieszczanin miasta Chodla"),
    "Jakub Fijałek": ("Jakub", "Fijałek", "Uczciwy Jakub Fijałek", "Chodel", "Mieszczanin miasta Chodla"),
    "Kazimierz Modrzycki": ("Kazimierz", "Modrzycki", "Urodzony Pan Kazimierz Modrzycki", "Okolice Chodla (szlachta)", "Szlachcic"),
    "Jan Szydłowski": ("Jan", "Szydłowski", "Imć Pan Jan Szydłowski", "Lublin / Kraśnik", "Rekwirujący imieniem Starosty Lubelskiego"),
    "Stanisław Wybranowski": ("Stanisław", "Wybranowski", "Wielmożny Imć Pan Stanisław Wybranowski", "Lublin", "Starosta Lubelski"),
    "Mikołaj Grzymek z Zofią małżonką i synami": ("Mikołaj", "Grzymek", "Sławetny Mikołaj Grzymek z Zofią małżonką i synami", "Kraśnik", "Sławetny, pozwany"),
    "Saul Wigdorowicz z synem": ("Saul", "Wigdorowicz", "Saul Wigdorowicz z synem", "Kraśnik", "Niewierny, aktor"),
    "Jędrzej Płaguta": ("Jędrzej", "Płaguta", "Uczciwy Jędrzej Płaguta, Płakuta?", "Kraśnik", "Uczciwy, manifestant"),
    "Zofia Płagutowa": ("Zofia", "Płagutowa", "Zofia Płagutowa, Płakutowa?", "Kraśnik", "Małżonka Jędrzeja Płaguty"),
    "Josek Baran": ("Josek", "Baran", "Niewierny Josek Baran", "Kraśnik", "Żyd, obwiniony"),
    "Imć Ksiądz Józef Falkowski": ("Józef", "Falkowski", "Imć Ksiądz Józef Falkowski", "Kraśnik", "Przeor Konwentu Kraśnickiego"),
    "Ksiądz Proboszcz Kraśnicki": ("", "Proboszcz Kraśnicki", "W. Imć Ksiądz Proboszcz Kraśnicki", "Kraśnik", "Proboszcz kraśnicki"),
    "Wawrzyniec Sokołek": ("Wawrzyniec", "Sokołek", "Wawrzyniec Sokołek", "Kraśnik", "Właściciel żupana w zastawie"),
    "Marcinowa Ćwikowa": ("Marcinowa", "Ćwikowa", "Marcinowa Ćwikowa", "Kraśnik", "Właścicielka pierzyny w zastawie"),
    "Lewkowa Wdowa": ("", "Lewkowa", "Niewierna Lewkowa Wdowa", "Kraśnik", "Wierzycielka zastawna"),
    "Mikołaj Pieczek": ("Mikołaj", "Pieczek", "Sławetny Mikołaj Pieczek", "Janów Lubelski", "Cechmistrz kunsztu sukienniczego janowskiego"),
    "Mateusz Optocik": ("Mateusz", "Optocik", "Sławetny Mateusz Optocik", "Janów Lubelski", "Mieszczanin miasta Janowa"),
    "Tomasz Kwiecień": ("Tomasz", "Kwiecień", "Sławetny Tomasz Kwiecień", "Janów Lubelski", "Mieszczanin janowski, świadek"),
    "Antoni Moskalik": ("Antoni", "Moskalik", "Uczciwy Antoni Moskalik", "Janów Lubelski", "Mieszczanin janowski, świadek"),
    "Maciej Zysiek": ("Maciej", "Zysiek", "Uczciwy Maciej Zysiek", "Janów Lubelski", "Świadek"),
    "Mikołaj Dryniowicz": ("Mikołaj", "Dryniowicz", "Mikołaj Dryniowicz", "Janów Lubelski", "Cechmistrz kunsztu tkackiego/sukienniczego"),
    "Wojciech Świrgał": ("Wojciech", "Świrgał", "Wojciech Świrgał", "Janów Lubelski", "Mieszczanin janowski"),
    "Michał Wojtonik": ("Michał", "Wojtonik", "Michał Wojtonik", "Janów Lubelski", "Mieszczanin janowski"),
    "Eliasz Moskowicz z małżonką Leą": ("Eliasz", "Moskowicz", "Eliasz Moskowicz z małżonką Leą", "Kraśnik", "Obywatel kraśnicki, protestant"),
    "Dawid Rzeźnik": ("Dawid", "[rzeźnik]", "Niewierny Dawid Rzeźnik", "Kraśnik", "Rzeźnik żydowski, aktor"),
    "Katarzyna po Wawrzyńcu Kasiu": ("Katarzyna", "Kasiowa", "Katarzyna po Wawrzyńcu Kasiu, Łasiu?", "Urzędów", "Uczciwa, wdowa po Wawrzyńcu Kasiu, żona Izydora Stasica"),
    "Izydor Stasic": ("Izydor", "Stasic", "Uczciwy Izydor Stasic", "Urzędów", "Mąż Katarzyny, przybysz z Urzędowa"),
    "Zofia Stolarska": ("Zofia", "Stolarska", "Zofia Stolarska", "Kraśnik", "Nieboszczka, małżonka Kazimierza Stolarskiego"),
    "Marcin Raraś": ("Marcin", "Raraś", "Pracowity Marcin Raraś, Kuraś?", "Wyżnica", "Kmieć ze wsi Wyżnicy, aktor"),
    "Chromy Stary": ("", "Chromy", "Chromy Stary", "Kraśnik (z akt)", "Gospodarz (wzm.)"),
    "Herszko Baran": ("Herszko", "Baran", "Niewierny Herszko Baran", "Kraśnik", "Rzeźnik żydowski, aktor"),
    "Marcin Rataiec": ("Marcin", "Ratajec", "Pracowity Marcin Rataiec", "Wyżnica", "Kmieć ze wsi Wyżnicy, aktor"),
    "Leybuś Aizykiewicz": ("Leybuś", "Aizykiewicz", "Niewierny Leybuś Aizykiewicz", "Kraśnik", "Niewierny, aktor"),
    "Paweł Biegan": ("Paweł", "Biegan", "Uczciwy Paweł Biegan, Biegay?", "Kraśnik", "Uczciwy, pozwany"),
    "Stanisław Wilczyński z małżonką": ("Stanisław", "Wilczyński", "Uczciwy Stanisław Wilczyński młynarz bełżycki z małżonką", "Bełżyce", "Młynarz bełżycki"),
    "Adam Młynarczyk": ("Adam", "[młynarczyk]", "Adam Młynarczyk, Adam Czeladnik", "Kraśnik", "Czeladnik młynarza Jana Szubartowskiego"),
    "Adam Czeladnik": ("Adam", "[młynarczyk]", "Adam Młynarczyk, Adam Czeladnik", "Kraśnik", "Czeladnik młynarza Jana Szubartowskiego"),
    "Żyd Sława": ("Sława", "[karczmarz]", "Żyd Sława", "Kraśnik", "Gospodarz karczmy w Kraśniku"),
    # --- Partia 20 (#476-#497) ---
    "Kazimierzowa Tokarczykowa Wdowa": ("Kazimierzowa", "Tokarczykowa", "Kazimierzowa Tokarczykowa Wdowa", "Kraśnik", "Uczciwa, wdowa po Kazimierzu Tokarczyku"),
    "Rafał Leyzorowicz": ("Rafał", "Leyzorowicz", "Niewierny Rafał Leyzorowicz", "Kraśnik", "Obywatel kraśnicki, manifestant"),
    "Feydza Saulowa Wigdorowiczowa": ("Feydza", "Wigdorowiczowa", "Feydza Saulowa Wigdorowiczowa", "Kraśnik", "Obywatelka kraśnicka, żona Saula Wigdorowicza"),
    "Imć Pan Kamiński": ("M. S.", "Kamiński", "Imć Pan Kamiński, M. S. Kamiński", "Kraśnik", "Administrator klucza kraśnickiego"),
    "M. S. Kamiński": ("M. S.", "Kamiński", "Imć Pan Kamiński, M. S. Kamiński", "Kraśnik", "Administrator klucza kraśnickiego"),
    "Wielmożny Imć Pan Blumberg": ("", "Blumberg", "Wielmożny Imć Pan Blumberg, Blumdorg?, Blumdorf?", "Zamość / Ordynacja Zamoyska", "Marszałek Sądów Komisarskich Zamku Zamoyskiego"),
    "Imć Pan Blumberg": ("", "Blumberg", "Wielmożny Imć Pan Blumberg, Blumdorg?, Blumdorf?", "Zamość / Ordynacja Zamoyska", "Marszałek Sądów Komisarskich Zamku Zamoyskiego"),
    "Mordka Abramowicz": ("Mordka", "Abramowicz", "Mordka Abramowicz", "Kraśnik", "Arendarz kraśnicki"),
    "Mosiek Herszkowicz": ("Mosiek", "Herszkowicz", "Mosiek Herszkowicz", "Kraśnik", "Komisarz żydowski"),
    "Imć Ksiądz Józef Pałkowski": ("Józef", "Pałkowski", "Imć Ksiądz Józef Pałkowski, X. J. Pałkowski", "Kraśnik", "Przeor Konwentu Kraśnickiego"),
    "X. J. Pałkowski": ("Józef", "Pałkowski", "Imć Ksiądz Józef Pałkowski, X. J. Pałkowski", "Kraśnik", "Przeor Konwentu Kraśnickiego"),
    "Czarna Żydówka": ("Czarna", "[Żydówka kraśnicka]", "Czarna Żydówka", "Kraśnik", "Obwiniona o zmienianie czerwonych złotych"),
    "Itusia Żydówka": ("Itusia", "[Żydówka kraśnicka]", "Itusia Żydówka", "Kraśnik", "Obwiniona o zmienianie czerwonych złotych"),
    "Gorayski Rzeźnik": ("", "Gorayski", "Gorayski Rzeźnik, Niewierny Gorayski", "Kraśnik", "Rzeźnik klasztorny"),
    "Wojciech Nowicki": ("Wojciech", "Nowicki", "Pracowity Wojciech Nowicki", "Pasieka", "Gościnny z Pasieki"),
    "Maciej Wilczyński z córką": ("Maciej", "Wilczyński", "Maciej Wilczyński z córką", "Kraśnik", "Uczciwy, pozwany"),
    "Maciej Paździyk": ("Maciej", "Paździk", "Maciej Paździyk, Paździk?", "Kraśnik", "Uczciwy, pogryziony przez psy"),
    "Jakub Bielecki z pasierbami": ("Jakub", "Bielecki", "Jakub Bielecki z pasierbami", "Kraśnik", "Uczciwy, pozwany"),
    "Adam": ("Adam", "[młynarczyk]", "Adam Młynarczyk, Adam Czeladnik", "Kraśnik", "Czeladnik młynarza Jana Szubartowskiego"),
    "Jan Gurski": ("Jan", "Gurski", "Jan Gurski", "Kraśnik", "Żołnierz, świadek"),
    "Jan Morel z żoną i synem": ("Jan", "Morel", "Jan Morel z żoną i synem", "Kraśnik", "Sławetny, mieszczanin kraśnicki"),
    "Jan Morel z małżonką i córką": ("Jan", "Morel", "Jan Morel z małżonką i córką", "Kraśnik", "Sławetny, aktor"),
    "Tomasz Potokowicz": ("Tomasz", "Potokowicz", "Tomasz Potokowicz", "Kraśnik", "Właściciel domu"),
    "Janowa Tokarczykowa": ("Janowa", "Tokarczykowa", "Uczciwa Janowa Tokarczykowa", "Kraśnik", "Uczciwa, pozwana o kopaninę"),
    "Mikołaj Truskawka": ("Mikołaj", "Truskawka", "Mikołaj Truskawka", "Kraśnik", "Nieboszczyk, posesjonat"),
    "Wojciech Kozos": ("Wojciech", "Kozos", "Uczciwy Wojciech Kozos", "Kraśnik", "Taksator gruntów"),
    "Szymon Truskawka": ("Szymon", "Truskawka", "Szymon Truskawka", "Kraśnik", "Nieboszczyk, ojciec Maryanny Wilczyńskiej"),
    "Maryanna Wilczyńska": ("Maryanna", "Wilczyńska", "Maryanna Wilczyńska", "Kraśnik", "Żona Macieja Wilczyńskiego, córka Szymona Truskawki"),
    "Matka Macieja Wilczyńskiego": ("", "Wilczyńska", "Matka Macieja Wilczyńskiego", "Kraśnik", "Matka Macieja Wilczyńskiego"),
    "Wojciech Wilczyński z Anną małżonką": ("Wojciech", "Wilczyński", "Wojciech Wilczyński z Anną małżonką", "Kraśnik", "Sławetny, pozwany i taksator"),
    "Łukasz Trzeczowski": ("Łukasz", "Trzeczowski", "Łukasz Trzeczowski, Strzeżowski?", "Rzeszów / Kraśnik", "Tkacz z Rzeszowa osiadający w Kraśniku"),
    "Szymon Trzeczowski": ("Szymon", "Trzeczowski", "Szymon Trzeczowski, Strzeżowski?", "Rzeszów / Kraśnik", "Tkacz z Rzeszowa osiadający w Kraśniku"),
    "Mikołaj Biegay": ("Mikołaj", "Biegan", "Mikołaj Biegan, Biegay?", "Kraśnik", "Sławetny, opiekun bracki"),
    "Helena Ruchoniówna": ("Helena", "Morelowa", "Helena Ruchoniówna, Duchoniówna?", "Kraśnik", "Małżonka Marcina Morela"),
    "Jonasz Młynarczyk": ("Jonasz", "Młynarczyk", "Jonasz Młynarczyk", "Kraśnik", "Sukcessor ojca"),
    "Lewkowa Białka Wdowa": ("Białka", "Lewkowa", "Białka Lewkowa Żydówka, Lewkowa Białka Wdowa", "Kraśnik", "Wierzycielka zastawna"),
    "Adam Tokarczyk z żoną": ("Adam", "Tokarczyk", "Adam Tokarczyk z żoną", "Kraśnik", "Obwiniony"),
    "Ewa Tokarczykowa": ("Ewa", "Tokarczykowa", "Ewa Tokarczykowa", "Kraśnik", "Obdukantka"),
    "Wawrzyniec Brzoskowski": ("Wawrzyniec", "Brzoskowski", "Wawrzyniec Brzoskowski", "Kraśnik", "Gospodarz (wzm. 1727)"),
    "Jan Garczyński": ("Jan", "Garczyński", "Uczciwy Jan Garczyński", "Kraśnik", "Uczciwy, pozwany"),
    "Marcin Kozioł": ("Marcin", "Kozioł", "Uczciwy Marcin Kozioł, Koza?", "Kraśnik", "Uczciwy, obdukant"),
    "Wojciech Kozioł": ("Wojciech", "Kozioł", "Wojciech Kozioł, Koza?", "Kraśnik", "Brat Marcina Kozła"),
    "Ewa Starczewna Panna": ("Ewa", "Starczewna", "Ewa Starczewna Panna, Starówna?", "Kraśnik", "Uczciwa, aktorka"),
    "Grzegorz Stadnik": ("Grzegorz", "Stadnik", "Grzegorz Stadnik", "Kraśnik", "Nieboszczyk, posiadacz półsznurka na Budzyniu"),
    "Michał Stadnicki": ("Michał", "Stadnicki", "Michał Stadnicki", "Kraśnik", "Sąsiad Grzegorza Stadnika"),
    "Jakub Wargacki": ("Jakub", "Wargacki", "Jakub Wargacki", "Kraśnik", "Sąsiad Grzegorza Stadnika"),
    "Grzegorz Grymuza": ("Grzegorz", "Grymuza", "Grzegorz Grymuza", "Kraśnik", "Chłopiec, uczestnik zajścia"),
    "Stanisław Wojcik": ("Stanisław", "Wojcik", "Uczciwy Stanisław Wojcik, Woycik?", "Kraśnik", "Uczciwy, pozwany"),
    "Ksiądz Proboszcz": ("", "Proboszcz Kraśnicki", "W. Imć Ksiądz Proboszcz Kraśnicki", "Kraśnik", "Proboszcz kraśnicki"),
    "Jan Politanski": ("Jan", "Politanski", "Pan Jan Politanski", "Kraśnik", "Aktor w sprawie o ćwierć pola"),
    "Maryanna Jasińska": ("Maryanna", "Jasińska", "Uczciwa Maryanna Jasińska, Sowińska?", "Kraśnik", "Uczciwa, aktorka"),
    "Wojciech Wardęga z Agnieszką małżonką": ("Wojciech", "Wardęga", "Wojciech Wardęga z Agnieszką małżonką", "Kraśnik", "Uczciwy, pozwany"),
    "Augustyn": ("Augustyn", "Piotrowczyk", "Augustyn Piotrowczyk", "Kraśnik", "Uczciwy, taksator i komplanator"),
    "Maciej Jaroszłowicz": ("Maciej", "Jaroszłowicz", "Uczciwy Maciej Jaroszłowicz, Jaraszekiewicz?", "Kraśnik", "Pogorzelec, mąż Maryanny"),
    "Maryanna Jaroszłowiczowa": ("Maryanna", "Jaroszłowiczowa", "Maryanna Jaroszłowiczowa", "Kraśnik", "Małżonka Macieja Jaroszłowicza"),
    "Maryanna Konopkówna": ("Maryanna", "Konopkówna", "Maryanna Konopkówna", "Piasek (przedmieście)", "Córka nieboszczyka Wojciecha Konopki, kwitująca"),
    "Wojciech Konopka": ("Wojciech", "Konopka", "Wojciech Konopka", "Piasek (przedmieście)", "Nieboszczyk, ojciec Maryanny Konopkówny"),
    "Doliński": ("", "Doliński", "Doliński S. P. P. Kraś", "Kraśnik (1827)", "Urzędnik Sądu Pokoju Powiatu Kraśnickiego podpisujący atestację w 1827 r."),
}

SKIP_COLLECTIVE = {
    "Cechmistrzowie",
    "Starsi y Duchowni Synagogi Kraśnickiej",
    "Mieszczanie Janowscy",
    "Lazarzowie ze wsi Wyżnicy",
    "Lazarzowie",
    "Cyrulik",
    "Sługa Miejski",
    "Komisarz z Woli",
    "Sąd Pokoju Powiatu Kraśnickiego",
    "Trybunał Cywilny Województwa Lubelskiego",
    "Sąd Radziecki",
    "Chłopiec klasztorny",
}

for rec in main_data:
    skan = int(rec["nr_skanu"])
    rok_raw = rec.get("data_rok", "")
    rok_m = re.search(r"\b(17\d{2}|18\d{2}|19\d{2})\b", rok_raw)
    rok = rok_m.group(1) if rok_m else "1738"
    kategoria = rec.get("kategoria", "")
    opis = rec.get("opis_sprawy", "")
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw:
        continue

    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        rola_txt = role_match.group(1).strip() if role_match else "Występujący"
        entity_part = item[:role_match.start()].strip() if role_match else item

        brackets = re.findall(r"\[([^\]]+)\]", entity_part)
        clean_name = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        clean_name = re.sub(r"\s+", " ", clean_name).strip()
        if clean_name in SKIP_COLLECTIVE:
            continue

        variants_list = [clean_name]
        for b in brackets:
            for alt in b.split("/"):
                alt_c = alt.strip()
                if alt_c:
                    variants_list.append(alt_c)

        if clean_name in CANON:
            imie, nazwisko, wariant_canon, miejsce, funkcja_canon = CANON[clean_name]
            existing_vars = [v.strip() for v in wariant_canon.split(",") if v.strip()]
            all_vars = ", ".join(list(dict.fromkeys(existing_vars + variants_list)))
            funkcja = f"{funkcja_canon} ({rola_txt})" if rola_txt and rola_txt.lower() not in funkcja_canon.lower() else funkcja_canon
        else:
            parts = clean_name.split()
            if len(parts) == 1:
                imie, nazwisko = "", parts[0]
            elif len(parts) == 2:
                imie, nazwisko = parts[0], parts[1]
            else:
                imie = parts[0]
                nazwisko = " ".join(parts[1:])
            all_vars = ", ".join(list(dict.fromkeys(variants_list)))
            miejsce = "Kraśnik (z akt)"
            if "Skorczyc" in rola_txt:
                miejsce = "Skorczyce"
            elif "Bychaw" in rola_txt or "Bychaw" in clean_name:
                miejsce = "Bychawa"
            elif "Zaklik" in rola_txt:
                miejsce = "Zaklików"
            elif "Modliborzyc" in rola_txt:
                miejsce = "Modliborzyce"
            elif "Pasiek" in rola_txt:
                miejsce = "Pasieka"
            elif "Bełżyc" in rola_txt:
                miejsce = "Bełżyce"
            elif "Budzyn" in rola_txt:
                miejsce = "Budzyń"
            elif "Wilkołaz" in rola_txt:
                miejsce = "Wilkołaz"
            elif "Ponikw" in rola_txt:
                miejsce = "Ponikwy"
            elif "Stróży" in rola_txt:
                miejsce = "Stróża"
            elif "Janow" in rola_txt:
                miejsce = "Janów Lubelski"
            elif "Lubartow" in rola_txt:
                miejsce = "Lubartów"
            elif "Urzędow" in rola_txt:
                miejsce = "Urzędów"
            elif "Sokoła" in rola_txt:
                miejsce = "Sokół (pod Lublinem)"
            elif "Blinow" in rola_txt:
                miejsce = "Blinów"
            elif "Sulow" in rola_txt:
                miejsce = "Sulów"
            elif "Skokow" in rola_txt:
                miejsce = "Skoków"
            elif "Turbi" in rola_txt:
                miejsce = "Turbin"
            elif "Szczebrzes" in rola_txt:
                miejsce = "Szczebrzeszyn"
            elif "dzierżkow" in rola_txt:
                miejsce = "Dzierżkowice"
            elif "Gór" in rola_txt:
                miejsce = "Góry i Podlesie (Kraśnik)"
            elif "Zamo" in rola_txt or "Ordynat" in rola_txt:
                miejsce = "Zamość / Ordynacja Zamojska"
            elif "wyżnicki" in rola_txt:
                miejsce = "Wyżnica"
            elif "Zarzecz" in rola_txt:
                miejsce = "Przedmieście Zarzecze (Kraśnik)"
            elif "Piask" in rola_txt:
                miejsce = "Przedmieście Piasek (Kraśnik)"
            elif "Miasto" in kategoria or "Burmistrz" in rola_txt or "Ławnik" in rola_txt or "Pisarz" in rola_txt:
                miejsce = "Kraśnik"
            funkcja = rola_txt

        wystapienie = [{
            "skan": skan,
            "rok": rok,
            "rola": rola_txt,
            "opis": opis[:140] + ("..." if len(opis) > 140 else ""),
        }]
        merge_or_add(imie, nazwisko, all_vars, miejsce, funkcja, wystapienie)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

seen_keys = set()
known_vocab = set()
for p in gen_data:
    key = (p["nazwisko"], p["imie"], p["miejsce"])
    if key in seen_keys:
        raise AssertionError(f"Duplikat w gen_data_j31_part20.json: {key}")
    seen_keys.add(key)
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
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        if entity in SKIP_COLLECTIVE:
            continue
        total_entities += 1
        if entity not in known_vocab:
            missing.add(entity)

if missing:
    raise AssertionError(f"Brakujące podmioty w gen_data_j31_part20.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j31_part20.json", "w", encoding="utf-8") as f:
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
with open("/home/ubuntu/workspace/Gen/krasnik_j31_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j31_part20.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
