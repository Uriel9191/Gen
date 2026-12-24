#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany #1-#50 z 306) — Generator bazy genealogicznej J32:
tworzy gen_data_j32_part7.json oraz krasnik_j32_slownik_genealogiczny.csv
na bazie main_data_j32_part7.json.
"""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j32_part7.json", "r", encoding="utf-8") as f:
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
        zakres_lat = f"{years[0]}" if len(years) == 1 else (f"{years[0]}–{years[-1]}" if years else "1745")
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
    "Doliński": ("", "Doliński", "Doliński S. P. P. Kr.", "Kraśnik (1827)", "Urzędnik Sądu Pokoju Powiatu Kraśnickiego podpisujący księgę w 1827 r."),
    "Mosiek Rzeźnik": ("Mosiek", "[rzeźnik]", "Niewierny Mosiek Rzeźnik", "Kraśnik", "Rzeźnik żydowski, aktor"),
    "Maciej Paździk": ("Maciej", "Paździk", "Maciej Paździk, Ryczek?", "Kraśnik", "Uczciwy, pozwany"),
    "Szafra Moskowicz": ("Szafra", "Moskowicz", "Szafra Moskowicz, Szafran?", "Kraśnik", "Kupiec żydowski"),
    "Saul Rzeźnik": ("Saul", "[rzeźnik]", "Saul Rzeźnik", "Kraśnik", "Rzeźnik żydowski"),
    "Dawid Rzeźnik": ("Dawid", "[rzeźnik]", "Dawid Rzeźnik", "Kraśnik", "Rzeźnik żydowski"),
    "Wojciech Zdyb": ("Wojciech", "Zdyb", "Wojciech Zdyb, Błąka?", "Zarzecze / Kraśnik", "Uczciwy, aktor o rolę na wygonie zarzeckim"),
    "Pan Gronowski Żołnierz": ("", "Gronowski", "Pan Gronowski Żołnierz", "Kraśnik", "Żołnierz, świadek"),
    "Szymonowa Eliaszowiczowa": ("Szymonowa", "Eliaszowiczowa", "Niewierna Szymonowa Eliaszowiczowa", "Kraśnik", "Obywatelka kraśnicka, wierzycielka zastawna"),
    "Janowa Łagarczyna": ("Janowa", "Łagarczyna", "Uczciwa Janowa Łagarczyna", "Kraśnik", "Małżonka Jana Łagary, protestantka"),
    "Wojciech Troyczak z małżonką": ("Wojciech", "Troyczak", "Wojciech Troyczak z małżonką", "Kraśnik", "Uczciwy, aktor"),
    "Jakub Bielecki z małżonką": ("Jakub", "Bielecki", "Jakub Bielecki z małżonką", "Kraśnik", "Uczciwy, pozwany"),
    "Jakub Bielecki z małżonką Jadwigą": ("Jakub", "Bielecki", "Jakub Bielecki z małżonką Jadwigą", "Kraśnik", "Uczciwy, instancyonujący"),
    "Lewek Lewkowicz": ("Lewek", "Lewkowicz", "Lewek Lewkowicz, Józef Lewkowicz?", "Kraśnik", "Niewierny, obywatel kraśnicki"),
    "Bartłomiej Rzadkowski z synem": ("Bartłomiej", "Rzadkowski", "Bartłomiej Rzadkowski z synem", "Kraśnik", "Uczciwy, pozwany"),
    "Szafra": ("Szafra", "[Żydówka kraśnicka]", "Niewierna Szafra, Szafrana?", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Szafrana": ("Szafra", "[Żydówka kraśnicka]", "Niewierna Szafra, Szafrana?", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Wawrzyniec Wróbel": ("Wawrzyniec", "Wróbel", "Wawrzyniec Wróbel, Jordel?", "Kraśnik", "Uczciwy, aktor"),
    "Jędrzej Cel": ("Jędrzej", "Cel", "Jędrzej Cel, Cielej?", "Kraśnik", "Sławetny, właściciel ogrodu przy figurze murowanej"),
    "Katarzyna Stasicowa Wdowa": ("Katarzyna", "Stasicowa", "Uczciwa Katarzyna Stasicowa Wdowa", "Kraśnik", "Wdowa, aktorka w sprawie sukcesyjnej"),
    "Zofia ze Stasiców Stolarska": ("Zofia", "Stolarska", "Zofia ze Stasiców Stolarska", "Kraśnik", "Nieboszczka, małżonka Kazimierza Stolarskiego"),
    "Jan Sienkiewicz": ("Jan", "Sienkiewicz", "Pan Jan Sienkiewicz, Senczewski?", "Ludwinów", "Szlachcic / gospodarz w Ludwinowie"),
    "Lewek Chaimowicz": ("Lewek", "Chaimowicz", "Lewek Chaimowicz, Łazarzowicz?", "Kraśnik", "Niewierny, obwiniony"),
    "Pan Sułowski": ("", "Sułowski", "Pan Sułowski", "Kraśnik", "Żołnierz skarbowy"),
    "Józef Laska": ("Józef", "Laska", "Uczciwy Józef Laska, Łaska?", "Kraśnik", "Przedmieszczanin kraśnicki"),
    "Szymon Fultowski": ("Szymon", "Fultowski", "Szymon Fultowski, Sutuński?", "Kraśnik", "Taksator"),
    "Piotr Wolak z Maryanną małżonką": ("Piotr", "Wolak", "Piotr Wolak z Maryanną małżonką", "Góry (przedmieście)", "Nieboszczyk, posiadacz ćwierci na Górach"),
    "Adam Pefsoniak z Ewą małżonką": ("Adam", "Pefsoniak", "Adam Pefsoniak z Ewą małżonką", "Kraśnik", "Sławetny, zbywca niwki"),
    "Wojciech Potokowicz z Franciszką Jasiowiczówną małżonką": ("Wojciech", "Potokowicz", "Wojciech Potokowicz z Franciszką Jasiowiczówną małżonką", "Kraśnik", "Sławetny, nabywca niwki"),
    "Dziadkowski": ("", "Dziadkowski", "Dziadkowski", "Kraśnik", "Sąsiad przy ogrodzie wymieńskim"),
    "Jan Szubartowski z Maryanną małżonką": ("Jan", "Szubartowski", "Jan Szubartowski z Maryanną małżonką", "Kraśnik / Góry", "Młynarz podmłyński, nabywca ćwierci Wolakowskiej"),
    "Jan Morel z żoną": ("Jan", "Morel", "Jan Morel z żoną", "Kraśnik", "Sławetny, cechmistrz szewski"),
    "Mikołaj Przepad z żoną": ("Mikołaj", "Przepad", "Mikołaj Przepad z żoną", "Kraśnik", "Nieboszczyk, posiadacz ćwierci"),
    "Błażejowa Pefsoniaczka": ("Błażejowa", "Pefsoniaczka", "Błażejowa Pefsoniaczka", "Kraśnik", "Pozwana"),
    "Lochmanowa Wdowa": ("", "Lochmanowa", "Niewierna Lochmanowa Wdowa, Lochowowa?", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Jędrzej Łazarz": ("Jędrzej", "Łazarz", "Uczciwy Jędrzej Łazarz, Lazarowicz?", "Kraśnik", "Uczciwy, instancyonujący wizję"),
    "Wojciech Troyczak z małżonką": ("Wojciech", "Troyczak", "Wojciech Troyczak z małżonką", "Kraśnik", "Uczciwy, poszkodowany w rzepie"),
    "Paweł": ("Paweł", "[Biegay?]", "Paweł", "Kraśnik", "Świadek"),
    "Jakub": ("Jakub", "[Bielecki?]", "Jakub", "Kraśnik", "Świadek"),
    "Krzysztof Godowski": ("Krzysztof", "Godowski", "Imć Pan Krzysztof Godowski", "Popkowice", "Gubernator wsi Popkowic"),
    "Maryanna Piorunkówna": ("Maryanna", "Piorunkówna", "Maryanna Piorunkówna", "Kraśnik", "Służebna Stanisława Wójcika"),
    "Izydor": ("Izydor", "[poganiacz]", "Izydor", "Kraśnik", "Poganiacz Stanisława Wójcika"),
    # --- Partia 2 (#26-#50) ---
    "Maryna Piorunkówna": ("Maryna", "Piorunkówna", "Maryna Piorunkówna", "Kraśnik", "Służebna Stanisława Wójcika, córka Jadwigi Piorunkowej"),
    "Jadwiga Piorunkowa Wdowa": ("Jadwiga", "Piorunkowa", "Jadwiga Piorunkowa Wdowa", "Kraśnik", "Wdowa, matka Maryny Piorunkówny"),
    "Jadwiga Piorunkowa": ("Jadwiga", "Piorunkowa", "Jadwiga Piorunkowa Wdowa", "Kraśnik", "Wdowa, matka Maryny Piorunkówny"),
    "Józef Cieśla z małżonką": ("Józef", "Cieśla", "Józef Cieśla z małżonką", "Kraśnik", "Uczciwy, pozwany"),
    "Jan Szczebuz": ("Jan", "Szczebuz", "Pracowity Jan Szczebuz, Szczerba?", "Stojeszyn / Stróża", "Kmieć ze wsi, aktor o tatarkę"),
    "Józef Radziwit z małżonką": ("Józef", "Radziwit", "Józef Radziwit z małżonką", "Kraśnik", "Uczciwy, pozwany"),
    "Stanisławowa Kiliankowa": ("Stanisławowa", "Kiliankowa", "Sławetna Stanisławowa Kiliankowa", "Kraśnik", "Żona Stanisława Kilianka"),
    "Janowa Ćwikowa": ("Janowa", "Ćwikowa", "Uczciwa Janowa Ćwikowa", "Kraśnik", "Żona Jana Ćwika, aktorka o przędzę"),
    "Maciej Janczorek": ("Maciej", "Janczorek", "Pracowity Maciej Janczorek", "Wilkołaz", "Kmieć z Wilkołaza, świadek"),
    "Szczepan Guz": ("Szczepan", "Guz", "Szczepan Guz", "Kraśnik (z akt)", "Świadek"),
    "Franciszek Potokowicz z małżonką Jadwigą": ("Franciszek", "Potokowicz", "Franciszek Potokowicz z małżonką Jadwigą", "Kraśnik", "Burmistrz kraśnicki"),
    "Franciszek Potokowicz z małżonką": ("Franciszek", "Potokowicz", "Franciszek Potokowicz z małżonką", "Kraśnik", "Burmistrz kraśnicki"),
    "Franciszek Potokowicz z żoną": ("Franciszek", "Potokowicz", "Franciszek Potokowicz z żoną", "Kraśnik", "Burmistrz kraśnicki"),
    "Jan Młynarz Podmłyński": ("Jan", "Szubartowski", "Jan Młynarz Podmłyński, Jan Szubartowski", "Kraśnik", "Młynarz podmłyński"),
    "Franciszek Goździk": ("Franciszek", "Goździk", "Sławetny Franciszek Goździk, Kosik?", "Kraśnik", "Sławetny, kowal?"),
    "Jan Liszka": ("Jan", "Liszka", "Uczciwy Jan Liszka, Lisiak?", "Kraśnik", "Uczciwy, wierzyciel"),
    "Leybusiowa Wdowa": ("", "Leybusiowa", "Niewierna Leybusiowa Wdowa", "Kraśnik", "Wdowa po Leybie Mojżeszowiczu"),
    "Kupidyn": ("", "Kupidyn", "Kupidyn", "Kraśnik", "Wspomniany w intromisji placu Ząmbkowskiego"),
    "Herszek Lewkowicz z żoną Rifką": ("Herszek", "Lewkowicz", "Herszek Lewkowicz z żoną Rifką", "Kraśnik", "Niewierny, nabywca placu Ząmbkowskiego"),
    "Józef Koza z małżonką": ("Józef", "Koza", "Józef Koza z małżonką", "Kraśnik", "Uczciwy, pozwany"),
    "Piotrowa Potokowiczowa": ("Piotrowa", "Potokowiczowa", "Sławetna Piotrowa Potokowiczowa", "Kraśnik", "Żona Piotra Potokowicza, świadek"),
    "Franciszkowa Potokowiczowa": ("Jadwiga", "Potokowiczowa", "Franciszkowa Potokowiczowa, Jadwiga Potokowiczowa", "Kraśnik", "Żona burmistrza Franciszka Potokowicza"),
    "Wojciech Składka z córką Maryną": ("Wojciech", "Składka", "Pracowity Wojciech Składka, Składnik? z córką Maryną", "Kraśnik (z akt)", "Ojciec Maryny, aktor"),
    "Piorunowa Żydówka": ("", "Piorunowa", "Niewierna Piorunowa Żydówka, Pieronowa?", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Zofia Jusiówna Dziewka": ("Zofia", "Jusiówna", "Zofia Jusiówna Dziewka, Susiówna?", "Kraśnik", "Służebna, świadek"),
    "Mucha": ("", "Mucha", "Mucha", "Kraśnik", "Uczestnik bójki / rozjemca"),
    "Jan Wójt": ("Jan", "Morel", "Jan Wójt [Morel?]", "Kraśnik", "Wójt / urzędnik miejski rozganiający bójkę"),
    "Jan Biniafzewski": ("Jan", "Biniafzewski", "Uczciwy Jan Biniafzewski, Biniaszewski?", "Kraśnik", "Uczciwy, protestant"),
    "Zofia Rymarzówna Wdowa": ("Zofia", "Rymarzówna", "Uczciwa Zofia Rymarzówna Wdowa", "Piasek (przedmieście)", "Wdowa po Pawle, żona Błażeja Młodziana"),
    "Szymon": ("Szymon", "Rymarz", "Szymon [brat Zofii Rymarzówny]", "Podole / Piasek", "Brat Zofii Rymarzówny, osiadły na Podolu"),
    "Maryanna": ("Maryanna", "Rymarzówna", "Maryanna [siostra Zofii Rymarzówny]", "Podole / Piasek", "Siostra Zofii Rymarzówny, osiadła na Podolu"),
    "Laskowa Wdowa": ("", "Laskowa", "Niewierna Laskowa Wdowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Kazimierz Leśniowski z żoną": ("Kazimierz", "Leśniowski", "Uczciwy Kazimierz Leśniowski z żoną", "Kraśnik", "Kramarz, pozwany"),
    "Rochla z Pinkwasów Eliaszowiczowa": ("Rochla", "Eliaszowiczowa", "Niewierna Rochla z Pinkwasów Eliaszowiczowa", "Kraśnik", "Żona Szymona Eliaszowicza, córka Pinkwasa Dawidowicza"),
    "Teresa z Biegayów Siejdzina": ("Teresa", "Siejdzina", "Teresa z Biegayów Siejdzina", "Kraśnik", "Wdowa po Stanisławie Biegayu, żona Bartłomieja Siejdy"),
    "Bartosz Rzadkowski": ("Bartłomiej", "Rzadkowski", "Bartłomiej Rzadkowski, Bartosz Rzadkowski", "Kraśnik", "Świadek"),
    "Grzegorz Jaszczyk": ("Grzegorz", "Jaszczyk", "Grzegorz Jaszczyk, Jajczyk?", "Kraśnik", "Szwagier Jędrzeja i Marcina Jajczyków"),
    "Antoni Maliszowski": ("Antoni", "Maliszowski", "Uczciwy Antoni Maliszowski, Malikowski?", "Kraśnik", "Uczciwy, pozwany"),
    # --- PARTIA 3 (skany 51-75) ---
    "Szachna Moskowicz": ("Szachna", "Moskowicz", "Starozakonny Szachna Moskowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Franciszek Potokowicz": ("Franciszek", "Potokowicz", "Franciszek Potokowicz", "Kraśnik", "Pozwany w sprawie przeciw Szachnie Moskowiczowi"),
    "Saul Wigdorowicz z synem Józefem": ("Saul", "Wigdorowicz", "Starozakonny Saul Wigdorowicz", "Kraśnik", "Obywatel kraśnicki, kwitujący z synem Józefem"),
    "Saul Wigdorowicz z synową Zafową": ("Saul", "Wigdorowicz", "Starozakonny Saul Wigdorowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Saul Wigdorowicz z żoną Cywią": ("Saul", "Wigdorowicz", "Starozakonny Saul Wigdorowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Saul Wigdorowicz": ("Saul", "Wigdorowicz", "Starozakonny Saul Wigdorowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Cywia Saulowa": ("Cywia", "Saulowa", "Niewierna Cywia Saulowa", "Kraśnik", "Żona Saula Wigdorowicza"),
    "Szymon Eliaszowicz": ("Szymon", "Eliaszowicz", "Starozakonny Szymon Eliaszowicz", "Kraśnik", "Obywatel kraśnicki, mąż Rochli z Pinkwasów"),
    "Berek Abramowicz": ("Berek", "Abramowicz", "Starozakonny Berek Abramowicz", "Kraśnik", "Obywatel kraśnicki"),
    "Mosko Lewkowicz": ("Mosko", "Lewkowicz", "Starozakonny Mosko Lewkowicz", "Kraśnik", "Obywatel kraśnicki, instancyonujący"),
    "Dawid Herszkowicz": ("Dawid", "Herszkowicz", "Niewierny Dawid Herszkowicz", "Kraśnik", "Kramarz kraśnicki"),
    "Wulf Berkowicz": ("Wulf", "Berkowicz", "Niewierny Wulf Berkowicz", "Kraśnik", "Kupiec kraśnicki, świadek"),
    "Wojciech Koza": ("Wojciech", "Koza", "Uczciwy Wojciech Koza", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Stanisław Wójcik": ("Stanisław", "Wójcik", "Uczciwy Stanisław Wójcik", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Nawtolin Leyzorowicz": ("Nawtolin", "Leyzorowicz", "Starozakonny Nawtolin Leyzorowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Kazimierz Młynarski": ("Kazimierz", "Młynarski", "Uczciwy Kazimierz Młynarski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Francia Oszyina Moskowiczowa": ("Francia", "Moskowiczowa", "Starozakonna Francia Oszyina Moskowiczowa", "Kraśnik", "Obywatelka kraśnicka, manifestantka, siostra Leybusia"),
    "Kauffman": ("Kauffman", "NN (arendarz z Zelina)", "Niewierny Kauffman", "Zelin", "Arendarz ze wsi Zelin"),
    "Imć Pan Rarański": ("NN", "Rarański", "Imć Pan Rarański", "Okolice Kraśnika", "Dzierżawca dóbr"),
    "Imć Pan Wojewoda Wołyński": ("NN", "Wojewoda Wołyński", "Imć Pan Wojewoda Wołyński", "Wołyń / Okolice Kraśnika", "Dostojnik wzmiankowany przy arendzie"),
    "Mosko": ("Mosko", "NN (arendarz krasnostawski)", "Niewierny Mosko", "Krasnystaw", "Arendarz krasnostawski"),
    "Leybuś Moskowicz": ("Leybuś", "Moskowicz", "Leybuś Moskowicz", "Kraśnik", "Brat Francyi Oszyiny Moskowiczowej"),
    "Juda Lwowicz": ("Juda", "Lwowicz", "Niewierny Juda Lwowicz", "Kraśnik", "Kupiec kraśnicki, świadek"),
    "Jakub Leyzorowicz": ("Jakub", "Leyzorowicz", "Niewierny Jakub Leyzorowicz", "Kraśnik", "Kupiec kraśnicki, świadek"),
    "Jan Szubartowski": ("Jan", "Szubartowski", "Jan Szubartowski (Młynarz Podmłyński)", "Kraśnik / Góry", "Młynarz podmłyński, protestant, pozwany"),
    "Grzegorz Jazdzyk": ("Grzegorz", "Jazdzyk", "Uczciwy Grzegorz Jazdzyk", "Kraśnik", "Mieszczanin kraśnicki, obwiniony"),
    "Maciek": ("Maciek", "NN (wzm. przy bójce)", "Maciek", "Kraśnik", "Wzmiankowany w sporze ślubnym"),
    "Stanisław Wolak": ("Stanisław", "Wolak", "Uczciwy Stanisław Wolak", "Kraśnik", "Mieszczanin kraśnicki, protestant"),
    "Wawrzyniec Les": ("Wawrzyniec", "Les", "Wawrzyniec Les [Lisiak?]", "Kraśnik", "Mieszczanin kraśnicki, protestant"),
    "Wojciech Tokarczyk": ("Wojciech", "Tokarczyk", "Uczciwy Wojciech Tokarczyk", "Kraśnik", "Syn Barbary Tokarzowej, protestant"),
    "Maciej Łapka": ("Maciej", "Łapka", "Uczciwy Maciej Łapka", "Kraśnik", "Mieszczanin kraśnicki, protestant"),
    "Jakub Bielecki": ("Jakub", "Bielecki", "Uczciwy Jakub Bielecki", "Kraśnik", "Mieszczanin kraśnicki, protestant"),
    "Maciej Fruga": ("Maciej", "Fruga", "Maciej Fruga", "Kraśnik", "Obwiniony o zaaresztowanie ślubu"),
    "Wojciechowa Jazdzykowa Wdowa": ("Wojciechowa", "Jazdzykowa", "Uczciwa Wojciechowa Jazdzykowa Wdowa", "Kraśnik", "Wdowa po Wojciechu Jazdzyku, manifestantka"),
    "Józef Czapliński": ("Józef", "Czapliński", "Józef Czapliński", "Kraśnik", "Obwiniony w sporze o ślub"),
    "Mikołaj Biegay": ("Mikołaj", "Biegay", "Sławetny Mikołaj Biegay", "Kraśnik", "Mieszczanin kraśnicki, obwiniony"),
    "Imć Ksiądz Kaznodzieja": ("NN", "Ksiądz Kaznodzieja", "Imć Ksiądz Kaznodzieja", "Kraśnik", "Duchowny kraśnicki"),
    "Michał Łysak": ("Michał", "Łysak", "Pracowity Michał Łysak", "Kraśnik", "Protestant w sprawie przeciw Marcinowi Kozie"),
    "Marcin Koza": ("Marcin", "Koza", "Marcin Koza", "Kraśnik", "Dziad, obwiniony"),
    "Jona Szafrayna Lewkowiczowa": ("Jona", "Lewkowiczowa", "Niewierna Jona Szafrayna Lewkowiczowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Jędrzej Rzadkowski": ("Jędrzej", "Rzadkowski", "Uczciwy Jędrzej Rzadkowski", "Kraśnik", "Mieszczanin kraśnicki, pozwany i nabywca"),
    "Jędrzej Rzadkowski z Jadwigą małżonką": ("Jędrzej", "Rzadkowski", "Uczciwy Jędrzej Rzadkowski", "Kraśnik", "Mieszczanin kraśnicki, mąż Jadwigi, nabywca"),
    "Berek Markowicz": ("Berek", "Markowicz", "Starozakonny Berek Markowicz", "Kraśnik", "Obywatel kraśnicki, manifestant"),
    "Szymon Kostka": ("Szymon", "Kostka", "Szymon Kostka", "Kraśnik", "Sąsiad w Kraśniku"),
    "Stanisław Kilianek z Maryanną małżonką": ("Stanisław", "Kilianek", "Uczciwy Stanisław Kilianek", "Kraśnik", "Mieszczanin kraśnicki, mąż Maryanny, zbywca"),
    "Stanisław Kilianek": ("Stanisław", "Kilianek", "Uczciwy Stanisław Kilianek", "Kraśnik", "Mieszczanin kraśnicki"),
    "Mikołaj Okoń": ("Mikołaj", "Okoń", "Sławetny Mikołaj Okoń", "Kraśnik", "Ławnik miejski kraśnicki"),
    "Andrzej Sadłowski": ("Andrzej", "Sadłowski", "Sławetny Andrzej Sadłowski", "Kraśnik", "Pisarz miejski kraśnicki"),
    "Wojciech Płaza": ("Wojciech", "Płaza", "Wojciech Płaza", "Kraśnik", "Sługa miejski kraśnicki"),
    "Augustyn Piotrowczyk": ("Augustyn", "Piotrowczyk", "Uczciwy Augustyn Piotrowczyk", "Kraśnik", "Mieszczanin kraśnicki, pozwany o półtory ćwierci Olechowskiej"),
    "Marcin Kępa": ("Marcin", "Kępa", "Marcin Kępa", "Kraśnik", "Dłużnik z 1729 i 1737 r., ojciec Józefa"),
    "Marcin Kępa z synem Józefem": ("Marcin", "Kępa", "Marcin Kępa", "Kraśnik", "Ojciec Józefa, wzmiankowany 1737 r."),
    "Stanisław Piotrowczyk": ("Stanisław", "Piotrowczyk", "Uczciwy Stanisław Piotrowczyk", "Kraśnik", "Mieszczanin kraśnicki"),
    "Dawid Michałowicz": ("Dawid", "Michałowicz", "Niewierny Dawid Michałowicz", "Kraśnik", "Obywatel kraśnicki"),
    "Jan Ćwik z synem": ("Jan", "Ćwik", "Uczciwy Jan Ćwik", "Kraśnik", "Mieszczanin kraśnicki, obdukcja z synem"),
    "Marcin Janicki": ("Marcin", "Janicki", "Marcin Janicki [Janczorek?]", "Kraśnik", "Taksator miejski"),
    "Kazimierz Łysak": ("Kazimierz", "Łysak", "Kazimierz Łysak", "Kraśnik", "Taksator miejski"),
    "Szymon Jastrzębek": ("Szymon", "Jastrzębek", "Szymon Jastrzębek [Jastrząb?]", "Kraśnik", "Taksator miejski"),
    "Marcin Zdyb": ("Marcin", "Zdyb", "Marcin Zdyb", "Kraśnik", "Wzmiankowany w 1737 r."),
    "Antoni Petrykowski": ("Antoni", "Petrykowski", "Sławetny Antoni Petrykowski", "Kraśnik", "Burmistrz kraśnicki"),
    "Grzegorz Pilaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Sławetny Grzegorz Pilaszkiewicz", "Kraśnik", "Burmistrz kraśnicki"),
    "Jan Morel": ("Jan", "Morel", "Sławetny Jan Morel", "Kraśnik", "Ławnik miejski kraśnicki"),
    "Maciej Latoszowicz": ("Maciej", "Latoszowicz", "Sławetny Maciej Latoszowicz", "Kraśnik", "Ławnik miejski kraśnicki"),
    "Wojciech Potokowicz": ("Wojciech", "Potokowicz", "Sławetny Wojciech Potokowicz", "Kraśnik", "Ławnik miejski kraśnicki"),
    "Sapsza Lewkowicz": ("Sapsza", "Lewkowicz", "Niewierny Sapsza Lewkowicz", "Kraśnik", "Obywatel kraśnicki, protestant po napaści"),
    "Berko Saulowicz": ("Berko", "Saulowicz", "Niewierny Berko Saulowicz", "Zaklików", "Obywatel zaklikowski, obwiniony"),
    "Szlachcic nieznajomy": ("NN", "Szlachcic nieznajomy", "Szlachcic nieznajomy", "Okolice Kraśnika", "Uczestnik napaści na Sapszę Lewkowicza"),
    "Antoni Tokarczyk": ("Antoni", "Tokarczyk", "Uczciwy Antoni Tokarczyk", "Kraśnik", "Świadek w sprawie spadkowej"),
    "Barbara Tokarzowa": ("Barbara", "Tokarzowa", "Barbara Tokarzowa (nieboszczka)", "Kraśnik", "Matka Wojciecha, Walentego i Szymona Tokarczyków"),
    "Walenty Tokarczyk": ("Walenty", "Tokarczyk", "Walenty Tokarczyk", "Kraśnik", "Syn Barbary Tokarzowej, mąż Maryanny"),
    "Walenty Tokarczyk z Maryanną małżonką": ("Walenty", "Tokarczyk", "Walenty Tokarczyk", "Kraśnik", "Syn Barbary Tokarzowej, mąż Maryanny"),
    "Szymon Tokarczyk": ("Szymon", "Tokarczyk", "Szymon Tokarczyk", "Kraśnik", "Syn Barbary Tokarzowej"),
    "Agnieszka": ("Agnieszka", "Tokarczykówna", "Agnieszka [córka Barbary Tokarzowej]", "Kraśnik", "Córka najstarsza Barbary Tokarzowej"),
    "Ludwika": ("Ludwika", "Tokarczykówna", "Ludwika [wnuczka Barbary Tokarzowej]", "Kraśnik", "Wnuczka Barbary Tokarzowej"),
    "Anna": ("Anna", "Tokarczykówna", "Anna [córka Barbary Tokarzowej]", "Kraśnik", "Córka Barbary Tokarzowej"),
    "Adam Wilczyński": ("Adam", "Wilczyński", "Adam Wilczyński", "Kraśnik", "Wzmiankowany w rozliczeniu długów"),
    "Szachnowa Żydówka": ("Szachnowa", "Żydówka", "Niewierna Szachnowa Żydówka", "Kraśnik", "Wierzycielka wzmiankowana w inwentarzu długów"),
    "Borkowa Markowiczowa": ("Borkowa", "Markowiczowa", "Niewierna Borkowa Markowiczowa", "Kraśnik", "Wierzycielka wzmiankowana w inwentarzu długów"),
    "Czarna Żydówka": ("Czarna", "Żydówka", "Niewierna Czarna Żydówka", "Kraśnik", "Wierzycielka wzmiankowana w inwentarzu długów"),
    "Wojciech Wilczyński": ("Wojciech", "Wilczyński", "Wojciech Wilczyński", "Kraśnik", "Wzmiankowany w rozliczeniu długów"),
    "Mateusz Rymarczyk": ("Mateusz", "Rymarczyk", "Uczciwy Mateusz Rymarczyk", "Kraśnik", "Mieszczanin kraśnicki, mąż Agnieszki, pozwany"),
    "Wałkowa Tokarczykowa Wdowa": ("Wałkowa", "Tokarczykowa", "Wałkowa Tokarczykowa Wdowa", "Kraśnik", "Wdowa po Walentym Tokarczyku, pozwana"),
    "Szymonowa Tokarczykowa Wdowa": ("Szymonowa", "Tokarczykowa", "Szymonowa Tokarczykowa Wdowa", "Kraśnik", "Wdowa po Szymonie Tokarczyku, pozwana"),
    "Maryanna Tokarczykowa": ("Maryanna", "Tokarczykowa", "Maryanna Tokarczykowa (wdowa)", "Kraśnik", "Wdowa w sprawie spadkowej Tokarczyków"),
    "Elżbieta Tokarczykowa": ("Elżbieta", "Tokarczykowa", "Elżbieta Tokarczykowa (wdowa)", "Kraśnik", "Wdowa w sprawie spadkowej Tokarczyków"),
    "Mosiek Dankowicz": ("Mosiek", "Dankowicz", "Starozakonny Mosiek Dankowicz", "Biłgoraj", "Obywatel biłgorajski, manifestant"),
    "Agnieszka Rymarczykowa": ("Agnieszka", "Rymarczykowa", "Agnieszka Rymarczykowa", "Kraśnik", "Żona Mateusza Rymarczyka"),
    "Anna Flisakowa": ("Anna", "Flisakowa", "Anna Flisakowa", "Kraśnik", "Żona Stanisława Flisaka"),
    "Jan Cielej": ("Jan", "Cielej", "Jan Cielej", "Kraśnik", "Komplanator"),
    "Maciej Jaraszkiewicz": ("Maciej", "Jaraszkiewicz", "Maciej Jaraszkiewicz", "Kraśnik", "Komplanator"),
    "Marcin Rataiec": ("Marcin", "Rataiec", "Pracowity Marcin Rataiec", "Wyżnica", "Kmiece ze wsi Wyżnicy, aktor"),
    "Parobek Marcina Ratajca": ("NN", "Parobek Marcina Ratajca", "Parobek Marcina Ratajca", "Wyżnica", "Służący Marcina Ratajca"),
    "Jędrzej Kępa": ("Jędrzej", "Kępa", "Uczciwy Jędrzej Kępa", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Józef Godowski": ("Józef", "Godowski", "Sławetny Józef Godowski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Kazimierz Tomkowski": ("Kazimierz", "Tomkowski", "Uczciwy Kazimierz Tomkowski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Tomasz Antoni Ordynat Zamoyski": ("Tomasz Antoni", "Zamoyski", "Tomasz Antoni Ordynat Zamoyski", "Zamość / Kraśnik", "Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta"),
    "Mordka Oryniowicz z małżonką Scandlą": ("Mordka", "Oryniowicz", "Starozakonny Mordka Oryniowicz", "Kraśnik", "Obywatel kraśnicki, mąż Scandli, pozwany"),
    "Mordka Oryniowicz z Scandlą": ("Mordka", "Oryniowicz", "Starozakonny Mordka Oryniowicz", "Kraśnik", "Obywatel kraśnicki, mąż Scandli, pozwany"),
    "Imć Ksiądz Andrzej Karpiński": ("Andrzej", "Karpiński", "Imć Ksiądz Andrzej Karpiński", "Chełm / Szczebrzeszyn", "Oficjał Chełmski, Proboszcz Szczebrzeski"),
    "Wulf Łomuchowicz": ("Wulf", "Łomuchowicz", "Niewierny Wulf Łomuchowicz [Zomuchowicz?]", "Kraśnik", "Krawiec, taksator miejski"),
    "Wojciech Troyczak": ("Wojciech", "Troyczak", "Uczciwy Wojciech Troyczak", "Kraśnik", "Właściciel żupy"),
    "Szymon Marszałek": ("Szymon", "Marszałek", "Sławetny Szymon Marszałek", "Kraśnik", "Wójt kraśnicki"),
    "Szymon Szankiewicz": ("Szymon", "Szankiewicz", "Sławetny Szymon Szankiewicz", "Kraśnik", "Urzędnik miejski (D.J.Z.)"),
    "Antoni Troyczak": ("Antoni", "Troyczak", "Uczciwy Antoni Troyczak", "Kraśnik", "Mieszczanin kraśnicki, brat Jakuba, pozwany"),
    "Jakub Troyczak": ("Jakub", "Troyczak", "Jakub Troyczak (nieboszczyk)", "Kraśnik", "Brat Antoniego Troyczaka"),
    "Młynarka Budzyńska": ("NN", "Młynarka Budzyńska", "Młynarka Budzyńska", "Budzyń", "Wzmiankowana przy spisie"),
    "Jafowa Wdowa": ("Jafowa", "Wdowa", "Niewierna Jafowa Wdowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Wojciech Żakowski": ("Wojciech", "Żakowski", "Uczciwy Wojciech Żakowski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Adam Pefsoniak": ("Adam", "Pefsoniak", "Sławetny Adam Pefsoniak", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Maryanna Kidaczowa Wdowa": ("Maryanna", "Kidaczowa", "Sławetna Maryanna Kidaczowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Imć Pan Kamiński": ("NN", "Kamiński", "Imć Pan Kamiński", "Okolice Kraśnika", "Szlachcic wzmiankowany"),
    "Katarzyna Gwizdałowa": ("Katarzyna", "Gwizdałowa", "Uczciwa Katarzyna Gwizdałowa", "Kraśnik", "Córka Michała Piotrowczyka, kwitująca"),
    "Michał Piotrowczyk": ("Michał", "Piotrowczyk", "Michał Piotrowczyk (nieboszczyk)", "Kraśnik", "Ojciec Katarzyny Gwizdałowej"),
    "Wojciech Jazdzyk z Zofią małżonką": ("Wojciech", "Jazdzyk", "Wojciech Jazdzyk (nieboszczyk)", "Kraśnik", "Mąż Zofii"),
    "Kazimierz Kowalski Kozak ze Stróży": ("Kazimierz", "Kowalski", "Pracowity Kazimierz Kowalski Kozak ze Stróży", "Stróża", "Mieszkaniec Stróży, protestant i instancyonujący"),
    "Kazimierz Kowalski": ("Kazimierz", "Kowalski", "Pracowity Kazimierz Kowalski Kozak ze Stróży", "Stróża", "Mieszkaniec Stróży"),
    "Maciej Bryczek": ("Maciej", "Bryczek", "Uczciwy Maciej Bryczek", "Kraśnik", "Mieszczanin kraśnicki, obwiniony i obdukant"),
    "Michał Grymuza": ("Michał", "Grymuza", "Sławetny Michał Grymuza", "Kraśnik", "Młodszy Cechmistrz kunsztu szewskiego"),
    "Herszek Lewkowicz": ("Herszek", "Lewkowicz", "Niewierny Herszek Lewkowicz", "Kraśnik", "Obywatel kraśnicki, wierzyciel"),
    "Kowalowski": ("NN", "Kowalowski", "Kowalowski", "Kraśnik", "Obwiniony"),
    "Łukasz Łyczny": ("Łukasz", "Łyczny", "Łukasz Łyczny", "Kraśnik", "Obwiniony"),
    "Tomasz Rachoń": ("Tomasz", "Rachoń", "Uczciwy Tomasz Rachoń", "Kraśnik", "Pierwszy świadek (1mus Testis)"),
    "Grzegorz Janczorek": ("Grzegorz", "Janczorek", "Uczciwy Grzegorz Janczorek", "Kraśnik", "Drugi świadek (2dus Testis)"),
    "Jan Kępa": ("Jan", "Kępa", "Jan Kępa", "Kraśnik", "Mieszczanin kraśnicki"),
    "Marcin Zbystaw": ("Marcin", "Zbystaw", "Imć Pan Marcin Zbystaw", "Wyżnica", "Administrator wyżnicki"),
    "Mateusz Decyk": ("Mateusz", "Decyk", "Pracowity Mateusz Decyk", "Wyżnica", "Mieszkaniec wsi Wyżnicy, pokrzywdzony (obdukcja)"),
    "Marcin Prechaty": ("Marcin", "Prechaty", "Zacnie Sławetny Marcin Prechaty", "Glina", "Wójt Gliński, brat Szymona"),
    "Szymon Purzchaty": ("Szymon", "Purzchaty", "Szymon Purzchaty", "Glina / Kraśnik", "Brat Marcina Prechatego"),
    "Jan": ("Jan", "NN (kwitujący z Wyżnicy)", "Jan [?]", "Wyżnica / Kraśnik", "Kwitujący w podpisie"),
    "Mateusz Polak": ("Mateusz", "Polak", "Pracowity Mateusz Polak [Polaczek?]", "Wilkołaz", "Mieszkaniec wsi Wilkołaza, aktor"),
    "Piotr Tokarczyk": ("Piotr", "Tokarczyk", "Uczciwy Piotr Tokarczyk", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Kazimierzowa Tokarczykowa Wdowa": ("Kazimierzowa", "Tokarczykowa", "Uczciwa Kazimierzowa Tokarczykowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Maciej Strazonik": ("Maciej", "Strazonik", "Maciej Strazonik [Strzałkowski?]", "Kraśnik", "Pozwany w sporze o ćwierć Kępińską"),
    "Paweł Kępka": ("Paweł", "Kępka", "Paweł Kępka (nieboszczyk)", "Kraśnik", "Dawny posiadacz ćwierci Kępińskiej"),
    "Jan Zayczykowski": ("Jan", "Zayczykowski", "Jan Zayczykowski [Jajczyk?]", "Kraśnik", "Rozjemca"),
    "Marcin": ("Marcin", "NN (rozjemca)", "Marcin [?]", "Kraśnik", "Rozjemca"),
    "Kazimierz Honkowicz": ("Kazimierz", "Honkowicz", "Uczciwy Kazimierz Honkowicz [Słonkowicz?]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    # --- PARTIA 4 (skany 76-100) ---
    "Mordka Abramowicz": ("Mordka", "Abramowicz", "Starozakonny Mordka [Morkiy?] Abramowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Dawid Toruchowicz z Chaną małżonką": ("Dawid", "Toruchowicz", "Niewierny Dawid Toruchowicz [Doruchowicz?]", "Kraśnik", "Mąż Chany, zbywca ogródka Kowalikowskiego"),
    "Jan Okoń": ("Jan", "Okoń", "Uczciwy Jan Okoń", "Kraśnik", "Syn Mikołaja (Starego Okonia), nabywca"),
    "Jan Jazdzyk": ("Jan", "Jazdzyk", "Jan Jazdzyk (nieboszczyk)", "Kraśnik / Dzierzkowice", "Mąż Janowej Jazdzykowej"),
    "Janowa Jazdzykowa": ("Janowa", "Jazdzykowa", "Uczciwa Janowa Jazdzykowa Wdowa", "Kraśnik / Dzierzkowice", "Wdowa po Janie Jazdzyku"),
    "Janowa Jazdzykowa Wdowa": ("Janowa", "Jazdzykowa", "Uczciwa Janowa Jazdzykowa Wdowa", "Kraśnik / Dzierzkowice", "Wdowa po Janie Jazdzyku"),
    "Imć Ksiądz Wiktor": ("Wiktor", "NN (Zakonnik Franciszkan)", "Imć Ksiądz Wiktor [Wincenty?]", "Kraśnik", "Zakonnik Franciszkan, aktor"),
    "Piotr Potokowicz": ("Piotr", "Potokowicz", "Sławetny Piotr Potokowicz", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Wawrzyniec Pefsoniak": ("Wawrzyniec", "Pefsoniak", "Uczciwy Wawrzyniec Pefsoniak", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Tomasz Młynarczyk": ("Tomasz", "Młynarczyk", "Uczciwy Tomasz Młynarczyk", "Góry (przedmieście)", "Przedmieszczanin na Górach"),
    "Krzysztof Grzymek": ("Krzysztof", "Grzymek", "Uczciwy Krzysztof Grzymek", "Góry (przedmieście)", "Przedmieszczanin na Górach"),
    "Katarzyna Kępina": ("Katarzyna", "Kępina", "Uczciwa Katarzyna Kępina", "Góry (przedmieście)", "Przedmieszczanka na Górach"),
    "Łukasz Macał": ("Łukasz", "Macał", "Uczciwy Łukasz Macał", "Kraśnik", "Mieszczanin kraśnicki, obwiniony"),
    "Macał": ("Łukasz", "Macał", "Uczciwy Łukasz Macał", "Kraśnik", "Mieszczanin kraśnicki"),
    "Jędrzej Leśniowski z dwoma synami": ("Jędrzej", "Leśniowski", "Uczciwy Jędrzej Leśniowski", "Raków / Lublin?", "Kramarz z dwoma synami"),
    "Jędrzej Leśniowski": ("Jędrzej", "Leśniowski", "Uczciwy Jędrzej Leśniowski", "Raków / Lublin?", "Kramarz"),
    "Wawrzyniec Dankowski": ("Wawrzyniec", "Dankowski", "Uczciwy Wawrzyniec Dankowski", "Kraśnik / Okolice", "Kramarz przyjęty za kolegę"),
    "Sebastyan Grabos": ("Sebastyan", "Grabos", "Uczciwy Sebastyan Grabos", "Janów", "Mieszczanin janowski, manifestant"),
    "Jędrzej Piasecki": ("Jędrzej", "Piasecki", "Sławetny Jędrzej Piasecki", "Janów", "Cechmistrz Starszy Kunsztu Szewskiego Janowskiego"),
    "Jakub Łyć": ("Jakub", "Łyć", "Uczciwy Jakub Łyć", "Janów", "Członek cechu szewskiego janowskiego"),
    "Szymon Peret": ("Szymon", "Peret", "Sławetny Szymon Peret", "Janów", "Cechmistrz Młodszy Kunsztu Szewskiego"),
    "Tomasz Kępa": ("Tomasz", "Kępa", "Uczciwy Tomasz Kępa", "Góry (przedmieście)", "Przedmieszczanin kraśnicki"),
    "Imć Ksiądz Mikołaj Pawlikiewicz": ("Mikołaj", "Pawlikiewicz", "Imć Ksiądz Mikołaj Pawlikiewicz", "Kraśnik", "Przeor Konwentu Kraśnickiego i Promotor Bractwa Różańca Świętego"),
    "Józef Wilk": ("Józef", "Wilk", "Józef Wilk", "Kraśnik", "Dłużnik Bractwa Różańca Świętego (1719)"),
    "Wojciech Tokarz": ("Wojciech", "Tokarz", "Wojciech Tokarz", "Kraśnik", "Dłużnik Bractwa Różańca Świętego (1726)"),
    "Bartłomiej Zdyb": ("Bartłomiej", "Zdyb", "Bartłomiej Zdyb", "Kraśnik", "Dłużnik Bractwa Różańca Świętego (1739)"),
    "Józef Zdyb": ("Józef", "Zdyb", "Józef Zdyb", "Kraśnik", "Dłużnik Bractwa Różańca Świętego (1739)"),
    "Benedykt Strzałkowski": ("Benedykt", "Strzałkowski", "Benedykt Strzałkowski", "Kraśnik", "Dłużnik Bractwa Różańca Świętego (1741)"),
    "Ewa Potokowiczowa": ("Ewa", "Potokowiczowa", "Ewa Potokowiczowa", "Kraśnik", "Wzmiankowana przy długu z 1741 r."),
    "Wojciech Szot": ("Wojciech", "Szot", "Wojciech Szot", "Wilkołaz", "Gumienny wilkołaski (1744)"),
    "Mikołaj Grzymek": ("Mikołaj", "Grzymek", "Uczciwy Mikołaj Grzymek", "Kraśnik", "Podskarbi / dłużnik Bractwa Różańca Świętego"),
    "Jakub Zdyb": ("Jakub", "Zdyb", "Jakub Zdyb (nieboszczyk)", "Kraśnik", "Testator na rzecz Bractwa Różańca Świętego"),
    "Józef Troyczak": ("Józef", "Troyczak", "Józef Troyczak", "Kraśnik", "Płatnik sumy z testamentu Jakuba Zdyba"),
    "Ordynat Zamoyski": ("Tomasz Antoni", "Zamoyski", "Tomasz Antoni Ordynat Zamoyski", "Zamość / Kraśnik", "Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta"),
    "Tomaszowa Kępina": ("Tomaszowa", "Kępina", "Uczciwa Tomaszowa Kępina", "Kraśnik", "Mieszczanka kraśnicka, aktorka"),
    "Wojciech Płatko": ("Wojciech", "Płatko", "Pracowity Wojciech Płatko", "Kraśnik", "Świadek (1mus testis)"),
    "Wojciechowa Słowikowa": ("Wojciechowa", "Słowikowa", "Uczciwa Wojciechowa Słowikowa", "Kraśnik", "Świadek (2dus testis)"),
    "Paweł Biegay": ("Paweł", "Biegay", "Uczciwy Paweł Biegay", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Paweł Biegay z małżonką": ("Paweł", "Biegay", "Uczciwy Paweł Biegay", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Pawłowa Biegaiowa": ("Pawłowa", "Biegaiowa", "Pawłowa Biegaiowa", "Kraśnik", "Żona Pawła Biegaya, obwiniona"),
    "Szymon Leszczowski": ("Szymon", "Leszczowski", "Uczciwy Szymon Leszczowski", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Józefowa Radziwiłowa": ("Józefowa", "Radziwiłowa", "Uczciwa Józefowa Radziwiłowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Łukasz Załęski": ("Łukasz", "Załęski", "Szlachetnie Urodzony Imć Pan Łukasz Załęski", "Kraśnik / Okolice", "Szlachcic, manifestant i świadek"),
    "Antoni Kępa z małżonką": ("Antoni", "Kępa", "Uczciwy Antoni Kępa", "Kraśnik", "Mieszczanin kraśnicki, obwiniony"),
    "Antonowa Kępina": ("Antonowa", "Kępina", "Uczciwa Antonowa Kępina", "Kraśnik", "Żona Antoniego Kępy, pozwana"),
    "Jędrzejowa Skoczylasowa": ("Jędrzejowa", "Skoczylasowa", "Pracowita Jędrzejowa Skoczylasowa", "Pasieki", "Mieszkanka wsi Pasieki, świadek"),
    "Skoczylasowa z Pasieki": ("Jędrzejowa", "Skoczylasowa", "Pracowita Jędrzejowa Skoczylasowa", "Pasieki", "Mieszkanka wsi Pasieki"),
    "Drzysiówna Sobastyanowa Kozakowa": ("Drzysiówna", "Kozakowa", "Drzysiówna Sobastyanowa Kozakowa [Rorakowa?]", "Kraśnik", "Świadek (1mus testis)"),
    "Wolaczek Chłopczak": ("Wolaczek", "Chłopczak", "Wolaczek Chłopczak", "Kraśnik", "Świadek (2dus testis)"),
    "Jędrzej Jajczyk": ("Jędrzej", "Jajczyk", "Uczciwy Jędrzej Jajczyk", "Kraśnik / Piasek", "Szwagier Grzegorza Jazdzyka, mąż Anny, nabywca"),
    "Jędrzej Jajczyk z Anną małżonką": ("Jędrzej", "Jajczyk", "Uczciwy Jędrzej Jajczyk", "Kraśnik / Piasek", "Mąż Anny, nabywca ćwierci Smokowskiej"),
    "Marcin Jajczyk": ("Marcin", "Jajczyk", "Marcin Jajczyk", "Kraśnik / Piasek", "Brat Jędrzeja Jajczyka, pozwany"),
    "Antoni Jajczyk": ("Antoni", "Jajczyk", "Antoni Jajczyk (nieboszczyk)", "Kraśnik / Piasek", "Zmarły przed 1746 r., wzm. w dekrecie z 1744 r."),
    "Jakub Wojciech": ("Jakub", "Wojciech", "Uczciwy Jakub Wojciech [?]", "Góry (przedmieście)", "Posiadacz bydła na wygonie, pozwany"),
    "Michałowa Moskałowa Wdowa": ("Michałowa", "Moskałowa", "Michałowa Moskałowa Wdowa", "Góry (przedmieście)", "Wdowa, pozwana"),
    "Żakowska Wdowa": ("NN", "Żakowska", "Żakowska Wdowa", "Góry (przedmieście)", "Wdowa, pozwana"),
    "Michał Grzymek": ("Michał", "Grzymek", "Michał Grzymek", "Góry (przedmieście)", "Mieszczanin kraśnicki, pozwany"),
    "Maciej Susułek": ("Maciej", "Susułek", "Maciej Susułek [Susułka?]", "Góry (przedmieście)", "Mieszczanin kraśnicki, pozwany"),
    "Solecka Wdowa": ("NN", "Solecka", "Solecka Wdowa", "Góry (przedmieście)", "Wdowa, pozwana"),
    "Reina Jazdzykówna": ("Reina", "Jazdzykówna", "Uczciwa Reina Jazdzykówna", "Kraśnik", "Świadek (2dus testis) w sprawie o obraz bracki"),
    "Maryanna Zawadzianka": ("Maryanna", "Zawadzianka", "Uczciwa Maryanna Zawadzianka", "Kraśnik", "Świadek (3tius testis) w sprawie o obraz bracki"),
    "Antoni Dudkowicz": ("Antoni", "Dudkowicz", "Uczciwy Antoni Dudkowicz", "Kraśnik", "Członek cechu szewskiego, protestant"),
    "Kazimierz Tokarczyk": ("Kazimierz", "Tokarczyk", "Uczciwy Kazimierz Tokarczyk", "Piasek (przedmieście)", "Służący pocztowo pod Znakiem Pancernym"),
    "Jadwiga Tokarzówna": ("Jadwiga", "Tokarzówna", "Uczciwa Jadwiga Tokarzówna", "Piasek (przedmieście)", "Córka Smokówny, zbywca ćwierci Smokowskiej"),
    "Jędrzejowa Ignatowiczowa": ("Jędrzejowa", "Ignatowiczowa", "Uczciwa Jędrzejowa Ignatowiczowa [Igraszowiczowa?]", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Apolonia Mielczyńska": ("Apolonia", "Mielczyńska", "Pani Apolonia Mielczyńska [Mirkowska?]", "Dzierzkowice / Kraśnik", "Organiścina Kościoła Dzierzkowskiego, siostra Jana Szubartowskiego"),
    "Kazimierz Pilaszkiewicz": ("Kazimierz", "Pilaszkiewicz", "Uczciwy Kazimierz Pilaszkiewicz", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Lubczyk": ("Lubczyk", "NN (chłopczyk)", "Lubczyk [chłopczyk?]", "Kraśnik", "Chłopiec w służbie u Janowej Jazdzykowej"),
    "Imć Ksiądz Józef Pałkowski": ("Józef", "Pałkowski", "Imć Ksiądz Józef Pałkowski", "Kraśnik", "Kaznodzieja Kościoła Kraśnickiego, aktor"),
    "Maciej Skrzypek z Zofią małżonką": ("Maciej", "Skrzypek", "Sławetny Maciej Skrzypek", "Urzędów", "Mieszczanin urzędowski, mąż Zofii, manifestant"),
    "Maryanna Kiliankowa": ("Maryanna", "Kiliankowa", "Uczciwa Maryanna Kiliankowa", "Kraśnik", "Mieszczanka kraśnicka, obwiniona"),
    "Imć Pan Kazimierz Modrzycki": ("Kazimierz", "Modrzycki", "Imć Pan Kazimierz Modrzycki", "Kraśnik / Okolice", "Towarzysz i Plenipotent Imć Pana Kapitana"),
    "Grzegorz Jazdzyk z żoną": ("Grzegorz", "Jazdzyk", "Uczciwy Grzegorz Jazdzyk", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Pan Strzygowski z małżonką": ("NN", "Strzygowski", "Pan Strzygowski", "Kraśnik", "Świadek i strona w sprawie o zniewagę"),
    "Strzygowski": ("NN", "Strzygowski", "Pan Strzygowski", "Kraśnik", "Świadek"),
    "Pan Strzygowski": ("NN", "Strzygowski", "Pan Strzygowski", "Kraśnik", "Świadek"),
    "Jan Tokarczyk": ("Jan", "Tokarczyk", "Uczciwy Jan Tokarczyk", "Kraśnik", "Mieszczanin kraśnicki, manifestant"),
    "Jakub Młynarz Grzebienny": ("Jakub", "Młynarz Grzebienny", "Uczciwy Jakub Młynarz Grzebienny", "Kraśnik", "Młynarz grzebienny, obwiniony"),
    "Mikołaj Nowaczek": ("Mikołaj", "Nowaczek", "Uczciwy Mikołaj Nowaczek", "Kraśnik", "Obwiniony o pracę w niedzielę"),
    "Jędrzej Rymarczyk": ("Jędrzej", "Rymarczyk", "Uczciwy Jędrzej Rymarczyk", "Kraśnik", "Obwiniony o pracę w niedzielę"),
    "Syn Kazimierzowej Sławiczkowej Wdowy": ("NN", "Sławiczek", "Syn Kazimierzowej Sławiczkowej [Sławizkowey?] Wdowy", "Kraśnik", "Obwiniony o pracę w niedzielę"),
    "Icek Jarosławski": ("Icek", "Jarosławski", "Starozakonny Icek Jarosławski", "Kraśnik", "Starszy Synagogi Kraśnickiej, aktor"),
    "Antoni Okoń": ("Antoni", "Okoń", "Sławetny Antoni Okoń", "Kraśnik", "Syn Mikołaja Okonia, pozwany"),
    "Stary Okoń": ("Mikołaj", "Okoń", "Sławetny Mikołaj Okoń (Stary Okoń)", "Kraśnik", "Ławnik miejski kraśnicki, ojciec Antoniego i Jana"),
    "Antoni Dudek": ("Antoni", "Dudek", "Sławetny Antoni Dudek", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Franciszek Panczyk": ("Franciszek", "Panczyk", "Sławetny Franciszek Panczyk", "Kraśnik", "Młodszy Cechmistrz Kunsztu Szewskiego"),
    "W. Imć Pan Blumberg": ("NN", "Blumberg", "W. Imć Pan Blumberg", "Zamość / Kraśnik", "Marszałek Sądów Komisarskich Państwa Zamoyskiego"),
    "Grzegorz Grymuza": ("Grzegorz", "Grymuza", "Grzegorz Grymuza", "Kraśnik", "Pasierb Marcina Kępy, wagabunda, szewc"),
    "Antoni Szulciński": ("Antoni", "Szulciński", "Uczciwy Antoni Szulciński", "Kraśnik", "Brat stołowy cechu szewskiego, manifestant"),
    "Jakub Gorayski": ("Jakub", "Gorayski", "Niewierny Jakub Gorayski", "Kraśnik", "Rzeźnik, aktor"),
    "Pawłowa Wiatrkowa Wdowa": ("Pawłowa", "Wiatrkowa", "Uczciwa Pawłowa Wiatrkowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Jan Charazoniak": ("Jan", "Charazoniak", "Jan Charazoniak", "Kraśnik / Turów", "Dawny dłużnik na gruntach Charazoniakowskich"),
    "Bartosz Decyk": ("Bartosz", "Decyk", "Bartosz Decyk (nieboszczyk)", "Kraśnik", "Wzmiankowany przy spłacie gruntu"),
    "Pan Stankiewicz": ("NN", "Stankiewicz", "Pan Stankiewicz", "Kraśnik", "Były wójt kraśnicki"),
    # --- PARTIA 5 (skany 101-125) ---
    "Jan Jajczyk": ("Jan", "Jajczyk", "Jan Jajczyk", "Kraśnik", "Wzmiankowany przy spłacie z testamentu J. Troyczaka"),
    "Niewierna Abelowa": ("Abelowa", "NN (Niewierna)", "Niewierna Abelowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Pinkwas Dawidowicz": ("Pinkwas", "Dawidowicz", "Starozakonny Pinkwas Dawidowicz (nieboszczyk)", "Kraśnik", "Obywatel kraśnicki, ojciec Rochli"),
    "Niewierna Sema Żydówka": ("Sema", "Żydówka", "Niewierna Sema Żydówka", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Szymonowa Szustawska": ("Szymonowa", "Szustawska", "Uczciwa Szymonowa Szustawska", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Jan Dąbrowski": ("Jan", "Dąbrowski", "Jan Dąbrowski", "Kraśnik", "Poszkodowany w jęczmieniu na Winiarach"),
    "Stanisław Łysak": ("Stanisław", "Łysak", "Stanisław Łysak (nieboszczyk)", "Kraśnik", "Wzmiankowany przy kosztach pogrzebu"),
    "Reiniak": ("NN", "Reiniak", "Reiniak [?]", "Kraśnik", "Grabarz / biorący grób za 1 zł"),
    "Jan Wiatrek": ("Jan", "Wiatrek", "Uczciwy Jan Wiatrek", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Reina Jazdzykowa Wdowa": ("Reina", "Jazdzykowa", "Uczciwa Reina Jazdzykowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, obdukantka i aktorka"),
    "Paweł Bieniek z małżonką": ("Paweł", "Bieniek", "Uczciwy Paweł Bieniek", "Kraśnik", "Mieszczanin kraśnicki, protestant i aktor"),
    "Bartłomiejowa Łapina": ("Bartłomiejowa", "Łapina", "Uczciwa Bartłomiejowa Łapina", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Manella Abramowicz z córką": ("Manella", "Abramowicz", "Niewierny Manella Abramowicz", "Kraśnik", "Obywatel kraśnicki, aktor z córką"),
    "Szymon Jerszowski z żoną i teściową": ("Szymon", "Jerszowski", "Uczciwy Szymon Jerszowski [Jerzowski?]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Łukasz Pełka": ("Łukasz", "Pełka", "Uczciwy Łukasz Pełka", "Kraśnik", "Mieszczanin kraśnicki, obwiniony"),
    "Rachoniowa Wdowa": ("Kazimierzowa", "Rachoniowa", "Uczciwa Kazimierzowa Rachoniowa Wdowa", "Kraśnik", "Wdowa, matka Walentego, pozwana"),
    "Walenty Rachoń": ("Walenty", "Rachoń", "Walenty Rachoń", "Kraśnik", "Syn Kazimierzowej Rachoniowej"),
    "Wawrzyniec Jaszczyk": ("Wawrzyniec", "Jazdzyk", "Uczciwy Wawrzyniec Jazdzyk [Jaszczyk?]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Wawrzyniec Jazdzyk": ("Wawrzyniec", "Jazdzyk", "Uczciwy Wawrzyniec Jazdzyk [Jaszczyk?]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Antoni Kępa": ("Antoni", "Kępa", "Uczciwy Antoni Kępa", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Antoni Pilaszkiewicz": ("Antoni", "Pilaszkiewicz", "Uczciwy Antoni Pilaszkiewicz", "Kraśnik", "Poszkodowany w bnie"),
    "Pawłowa Wiatrkowa": ("Pawłowa", "Wiatrkowa", "Uczciwa Pawłowa Wiatrkowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, aktorka i pozwana"),
    "Bartłomiejowa Decykowa": ("Bartłomiejowa", "Decykowa", "Uczciwa Bartłomiejowa [Bartoszowa] Decykowa", "Kraśnik", "Wdowa po Bartoszu Decyku"),
    "Bartoszowa Decykowa": ("Bartłomiejowa", "Decykowa", "Uczciwa Bartłomiejowa [Bartoszowa] Decykowa", "Kraśnik", "Wdowa po Bartoszu Decyku"),
    "Stanisławowa Decykowa": ("Stanisławowa", "Decykowa", "Uczciwa Stanisławowa Decykowa", "Kraśnik", "Wdowa po Stanisławie Decyku, pozwana"),
    "Stanisław Decyk": ("Stanisław", "Decyk", "Stanisław Decyk (nieboszczyk)", "Kraśnik", "Mąż Stanisławowej Decykowej"),
    "Paweł Rymarczyk": ("Paweł", "Rymarczyk", "Paweł Rymarczyk [Rymarz]", "Kraśnik", "Wierzyciel Stanisława Decyka"),
    "Paweł Rymarz": ("Paweł", "Rymarczyk", "Paweł Rymarczyk [Rymarz]", "Kraśnik", "Wierzyciel Stanisława Decyka"),
    "Jan Gawlik": ("Jan", "Gawlik", "Uczciwy Jan Gawlik", "Kraśnik", "Mularz, obdukant"),
    "Mularz Zamoyski": ("NN", "Mularz Zamoyski", "Mularz Zamoyski", "Zamość / Kraśnik", "Mularz obwiniony o pobicie Jana Gawlika"),
    "Wojciech Cielej": ("Wojciech", "Cielej", "Uczciwy Wojciech Cielej", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Wojciech Kurczyk": ("Wojciech", "Kurczyk", "Wojciech Kurczyk [Tkaczyk?]", "Kraśnik", "Taksator miejski"),
    "Kazimierz Ćwik": ("Kazimierz", "Ćwik", "Uczciwy Kazimierz Ćwik", "Kraśnik", "Mieszczanin kraśnicki, manifestant"),
    "Wawrzyniec Łaftowicz": ("Wawrzyniec", "Łaftowicz", "Uczciwy Wawrzyniec Łaftowicz [Łastowicz?]", "Świeciechów", "Kuśnierz ze wsi Świeciechowa, aktor"),
    "Jadwiga Łaftowiczówna": ("Jadwiga", "Łaftowiczówna", "Jadwiga Łaftowiczówna", "Świeciechów", "Córka Wawrzyńca Łaftowicza, aktorka"),
    "Jan Cieśla": ("Jan", "Cieśla", "Uczciwy Jan Cieśla", "Świeciechów / Kraśnik", "Gospodarz ze Świeciechowa, pozwany"),
    "Szymon Marzec": ("Szymon", "Marzec", "Uczciwy Szymon Marzec", "Kraśnik", "Zięć Wojciechowej Jazdzykowej, delator"),
    "Wojciechowa Jazdzykowa": ("Wojciechowa", "Jazdzykowa", "Uczciwa Wojciechowa Jazdzykowa Wdowa", "Kraśnik", "Wdowa po Wojciechu Jazdzyku, teściowa Sz. Marca"),
    "Krzysztof Cieśla": ("Krzysztof", "Cieśla", "Krzysztof Cieśla", "Kraśnik", "Skazany na 30 plag za cudzołóstwo"),
    "Żona Szymona Marca": ("Marcowa", "Żona Szymona Marca", "Żona Szymona Marca", "Kraśnik", "Córka Wojciechowej Jazdzykowej, skazana na 50 plag"),
    "Antoni Latoszowicz": ("Antoni", "Latoszowicz", "Uczciwy Antoni Latoszowicz", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Niewierna Eliaszowa": ("Eliaszowa", "NN (Niewierna)", "Niewierna Eliaszowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Józefowa Latoszowiczowa Wdowa": ("Józefowa", "Latoszowiczowa", "Sławetna Józefowa Latoszowiczowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Maciej Cielej": ("Maciej", "Cielej", "Uczciwy Maciej Cielej", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Katarzyna Kaczorówna": ("Katarzyna", "Kaczorówna", "Katarzyna Kaczorówna", "Kraśnik", "Żona Macieja Jaraszkiewicza, zbiegła z dwoma żołnierzami"),
    "Wawrzyniec Iysioł Lewkowicz": ("Iysioł", "Lewkowicz", "Niewierny Iysioł [Iysieł?] Lewkowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Jędrzej Potokowicz": ("Jędrzej", "Potokowicz", "Uczciwy Jędrzej Potokowicz", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Barankowicz": ("NN", "Barankowicz", "Barankowicz", "Kraśnik", "Wzmiankowany w zeznaniach cechowych"),
    "Marcin Sadowski": ("Marcin", "Sadowski", "Uczciwy Marcin Sadowski", "Kraśnik", "Świadek (2dus testis)"),
    "Panczykowa": ("Panczykowa", "Żona Franciszka Panczyka", "Panczykowa", "Kraśnik", "Żona Franciszka Panczyka"),
    "Szymon Marszałkowski": ("Szymon", "Marszałek", "Sławetny Szymon Marszałek (Marszałkowski)", "Kraśnik", "Wójt i Sędzia przysięgły kraśnicki"),
    "Antoni Potokowicz": ("Antoni", "Potokowicz", "Sławetny Antoni Potokowicz", "Kraśnik", "Ławnik miejski kraśnicki"),
    "Sebastyan Bandos": ("Sebastyan", "Bandos", "Pracowity Sebastyan Bandos", "Rzeczyca Księża", "Gospodarz Dworski Rzeczycki, świadek (1mus testis)"),
    "Anna Łyżwina": ("Anna", "Łyżwina", "Anna Łyżwina (z d. Skrzypkówna)", "Rzeczyca Księża", "Córka Jana Skrzypka, żona Maćka Łyżwy, skazana na miecz"),
    "Maryna": ("Maryna", "Towarzyszowa", "Maryna Towarzyszowa (siostra Anny Łyżwiny)", "Rzeczyca Księża", "Córka Jana Skrzypka, skazana na chłostę i pokutę"),
    "Maryna Towarzyszowa": ("Maryna", "Towarzyszowa", "Maryna Towarzyszowa (siostra Anny Łyżwiny)", "Rzeczyca Księża", "Córka Jana Skrzypka, skazana na chłostę i pokutę"),
    "Maciek Łyżwa": ("Maciek", "Łyżwa", "Maciek Łyżwa", "Rzeczyca Księża", "Mąż Anny Łyżwiny"),
    "Maciey Skrzypek": ("Maciej", "Skrzypek", "Pracowity Maciey Skrzypek", "Rzeczyca Księża", "Parobek dworski młodzian, świadek (2dus testis)"),
    "Franciszek Mazurek": ("Franciszek", "Mazurek", "Pracowity Franciszek Mazurek", "Rzeczyca Księża", "Mieszkaniec Rzeczycy Księżej, świadek (3tius testis)"),
    "Jan Surma": ("Jan", "Surma", "Pracowity Jan Surma", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Stanisław Bryczek": ("Stanisław", "Bryczek", "Pracowity Stanisław Bryczek", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Franciszek Skrzypek": ("Franciszek", "Skrzypek", "Pracowity Franciszek Skrzypek", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Kasper Zigda": ("Kasper", "Zigda", "Pracowity Kasper Zigda", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Jan Liska": ("Jan", "Liska", "Pracowity Jan Liska", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Jakub Krupka": ("Jakub", "Krupka", "Pracowity Jakub Krupka", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Grzegorz Krupka": ("Grzegorz", "Krupka", "Pracowity Grzegorz Krupka", "Rzeczyca Księża", "Gospodarz z Rzeczycy Księżej"),
    "Michał Welak": ("Michał", "Welak", "Pracowity Michał Welak", "Rzeczyca Księża", "Mieszkaniec Rzeczycy Księżej, świadek"),
    "Mateusz Towarzysz": ("Mateusz", "Towarzysz", "Mateusz Towarzysz", "Rzeczyca Księża", "Goniący Annę Łyżwinę"),
    "Jan Skrzypek": ("Jan", "Skrzypek", "Jan Skrzypek", "Rzeczyca Księża", "Ojciec Anny i Maryny, uniewinniony"),
    "Katarzyna Dudkowa": ("Katarzyna", "Dudkowa", "Katarzyna Dudkowa", "Rzeczyca Księża", "Stara niewiasta, babka Anny Łyżwiny, skazana na miecz i spalenie"),
    "Chana": ("Chana", "Żona Dawida Toruchowicza", "Chana", "Kraśnik", "Wzmiankowana"),
    "Franciszek Grzymała Dzierżanowski": ("Franciszek", "Dzierżanowski", "Franciszek Grzymała Dzierżanowski", "Zamość / Wilkołaz", "Łowczy Ziemi Liwskiej, Sędzia Trybunału Zamoyskiego, Komisarz Generalny"),
    "Gerszon Aronowicz": ("Gerszon", "Aronowicz", "Niewierny Gerszon Aronowicz", "Kraśnik", "Obywatel kraśnicki, obwiniony"),
    "Efferka Nawrotowa": ("Efferka", "Nawrotowa", "Niewierna Efferka Nawrotowa", "Kraśnik", "Obywatelka kraśnicka, manifestantka"),
    "Pinkwas Szmulowicz": ("Pinkwas", "Szmulowicz", "Niewierny Pinkwas Szmulowicz", "Kraśnik", "Obywatel kraśnicki, obwiniony"),
    # --- PARTIA 6 (skany 126-150) ---
    "Jędrzej Przybylski": ("Jędrzej", "Przybylski", "Jędrzej Przybylski", "Kraśnik", "Przedmieszczanin kraśnicki, teść Józefa Łaski, aktor"),
    "Józef Łaska": ("Józef", "Łaska", "Uczciwy Józef Łaska", "Kraśnik", "Zięć Jędrzeja Przybylskiego, pozwany"),
    "Dawid Toruchowicz": ("Dawid", "Toruchowicz", "Niewierny Dawid Toruchowicz [Doruchowicz?]", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Marcin Koc": ("Marcin", "Koc", "Uczciwy Marcin Koc [Socha / Sęk?]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Leybuś Chaimowicz": ("Leybuś", "Chaimowicz", "Starozakonny Leybuś Chaimowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Berko": ("Berko", "NN (arendarz blinowski)", "Starozakonny Berko", "Blinów", "Arendarz blinowski, aktor"),
    "Grzegorz Rycyk Kowal z małżonką": ("Grzegorz", "Rycyk", "Uczciwy Grzegorz Rycyk [Rycirz?] Kowal", "Kraśnik", "Kowal kraśnicki, obdukant z małżonką"),
    "Jan Pachołek": ("Jan", "Pachołek", "Jan Pachołek", "Kraśnik", "Pachołek przy Starszych Synagogi kraśnickiej, obwiniony"),
    "Helena Piotrowczykowa": ("Helena", "Piotrowczykowa", "Uczciwa Helena Piotrowczykowa", "Kraśnik", "Córka Maryanny Strzałkowskiej, pozwana"),
    "Maryna Strzałkowska": ("Maryna", "Strzałkowska", "Maryna Strzałkowska", "Kraśnik", "Córka Maryanny Strzałkowskiej, siostra Heleny"),
    "Maryanna Strzałkowska": ("Maryanna", "Strzałkowska", "Maryanna Strzałkowska (nieboszczka)", "Kraśnik", "Matka Heleny Piotrowczykowej i Maryny"),
    "Michał Sklepcarz": ("Michał", "Czerepata", "Michał Czerepata [Sklepcarz]", "Kraśnik", "Były właściciel fantów u Maryanny Strzałkowskiej"),
    "Michał Czerepata": ("Michał", "Czerepata", "Michał Czerepata [Sklepcarz]", "Kraśnik", "Były właściciel fantów u Maryanny Strzałkowskiej"),
    "Biała Żydówka": ("Biała", "Żydówka", "Niewierna Biała Żydówka", "Kraśnik", "Wierzycielka zastawna"),
    "Berko Moskowicz": ("Berko", "Moskowicz", "Niewierny Berko Moskowicz", "Kraśnik", "Obywatel kraśnicki"),
    "Wojciech Giżyc z Dorotą małżonką": ("Wojciech", "Giżyc", "Sławetny Wojciech Giżyc", "Kraśnik", "Mieszczanin kraśnicki (1631/1638), mąż Doroty"),
    "Jan Małanowski": ("Jan", "Małanowski", "Jan Małanowski", "Kraśnik", "Wzmiankowany przy zapisie z 1631 r."),
    "Marek Moskowicz": ("Marek", "Moskowicz", "Niewierny Marek Moskowicz", "Kraśnik", "Nabywca placu od W. Giżyca w 1638 r."),
    "Maciej Sepera": ("Maciej", "Sepera", "Pracowity Maciej Sepera", "Rzeczyca Ziemiańska", "Mieszkaniec Rzeczycy Ziemiańskiej, obdukant"),
    "Kasper Abel": ("Kasper", "Abel", "Pracowity Kasper Abel", "Pasieki", "Poddany ks. Przeora ze wsi Pasieki, obwiniony"),
    "Bartosz Zdyb": ("Bartłomiej", "Zdyb", "Bartłomiej [Bartosz] Zdyb", "Kraśnik", "Mieszczanin kraśnicki, świadek"),
    "Józefowa Godowska": ("Józefowa", "Godowska", "Sławetna Józefowa Godowska", "Kraśnik", "Świadek (2dus testis)"),
    "Dawid Szynkarz": ("Dawid", "Szynkarz", "Dawid Szynkarz", "Kraśnik", "Szynkarz kraśnicki"),
    "Dominik Frankiewicz": ("Dominik", "Frankiewicz", "Sławetny Dominik Frankiewicz", "Kraśnik", "Organista i plenipotent Konwentu Kraśnickiego, świadek"),
    "Marcinowa Łysakowa Wdowa": ("Marcinowa", "Łysakowa", "Uczciwa Marcinowa Łysakowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka, aktorka"),
    "Józef Radziwił z małżonką": ("Józef", "Radziwił", "Uczciwy Józef Radziwił", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Jan Tomaszowski": ("Jan", "Tomaszowski", "Uczciwy Jan Tomaszowski", "Kraśnik", "Mularz, świadek (1mus testis)"),
    "Niewierna Majerowa Żydówka": ("Majerowa", "Żydówka", "Niewierna Majerowa Żydówka", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Marcin Dębski": ("Marcin", "Dębski", "Uczciwy Marcin Dębski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Marcin Morel": ("Marcin", "Morel", "Uczciwy Marcin Morel", "Kraśnik", "Mieszczanin kraśnicki, protestant i pozwany"),
    "Franciszek Barankowicz": ("Franciszek", "Barankowicz", "Uczciwy Franciszek Barankowicz", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Pan Łaski": ("NN", "Łaski", "Pan Łaski", "Kraśnik", "Sługa Imć Księdza Proboszcza Kraśnickiego, obwiniony"),
    "Eliasz Iskielowicz": ("Eliasz", "Iskielowicz", "Niewierny Eliasz Iskielowicz [Szkielowicz?]", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Janowa Ćwiekowa": ("Janowa", "Ćwiekowa", "Uczciwa Janowa Ćwiekowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Majer Eliaszowicz": ("Majer", "Eliaszowicz", "Niewierny Majer Eliaszowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Maryna Skatczyna Wdowa": ("Maryna", "Skatczyna", "Pracowita Maryna Skatczyna [Skaczkina?] Wdowa", "Kraśnik", "Świadek (1mus testis)"),
    "Mateusz Szapawa": ("Mateusz", "Szapawa", "Pracowity Mateusz Szapawa [Szapowa?]", "Budzyń", "Mieszkaniec wsi Budzynia, mąż Anny Dąbrowczanki, świadek"),
    "Mateusz Szapawa z Anną de gente Dąbrowczanką": ("Mateusz", "Szapawa", "Pracowity Mateusz Szapawa [Szapowa?]", "Budzyń", "Mieszkaniec wsi Budzynia, mąż Anny Dąbrowczanki"),
    "Anna de gente Dąbrowczanka": ("Anna", "Dąbrowczanka", "Anna de gente Dąbrowczanka", "Budzyń", "Żona Mateusza Szapawy, krewna Zofii Dąbrowczanki"),
    "Stanisław Szotowicz": ("Stanisław", "Szotowicz", "Pracowity Stanisław Szotowicz", "Leżajsk", "Młodzian z Leżajska"),
    "Zofia de gente Dąbrowczanka": ("Zofia", "Dąbrowczanka", "Zofia de gente Dąbrowczanka", "Leżajsk", "Panna na Przedmieściu Leżajskim"),
    "Zuzanna Żydówka": ("Zuzanna", "Żydówka", "Niewierna Zuzanna Żydówka", "Kraśnik", "Wzmiankowana w gospodzie"),
    "Jan Ćwiek": ("Jan", "Ćwik", "Uczciwy Jan Ćwik [Ćwiek]", "Kraśnik", "Mieszczanin kraśnicki"),
    "Jan Kępa z córką Maryną": ("Jan", "Kępa", "Uczciwy Jan Kępa", "Kraśnik", "Ojciec Maryny, aktor"),
    "Jadwiga Potokowiczowa": ("Jadwiga", "Potokowiczowa", "Sławetna Jadwiga Potokowiczowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Szymon Kochanek": ("Szymon", "Kochanek", "Uczciwy Szymon Kochanek [Kotronek?]", "Kraśnik", "Świadek (1mus testis)"),
    "Srusia Żydówka": ("Srusia", "Żydówka", "Srusia [Frusia?] Żydówka", "Kraśnik", "Służąca u szynkarza, świadek"),
    "Jaskowa": ("NN", "Jaskowa", "Jaskowa", "Kraśnik", "Gospodyni w Kraśniku"),
    "Bryczkowa": ("Bryczkowa", "Żona Macieja Bryczka", "Bryczkowa", "Kraśnik", "Wzmiankowana w cechu szewskim"),
    "Bieńkowa": ("Pawłowa", "Bieńkowa", "Bieńkowa", "Kraśnik", "Żona Pawła Bieńka"),
    "Lejbuś": ("Lejbuś", "NN (szynkarz)", "Lejbuś", "Kraśnik", "Szynkarz w Kraśniku"),
    "Kidaczowa": ("Maryanna", "Kidaczowa", "Sławetna Maryanna Kidaczowa Wdowa", "Kraśnik", "Mieszczanka kraśnicka"),
    "Marko Józefowicz": ("Marko", "Józefowicz", "Niewierny Marko Józefowicz", "Kraśnik", "Obywatel kraśnicki, aktor"),
    "Józefowa Kozina": ("Józefowa", "Kozina", "Uczciwa Józefowa Kozina", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Antoniowa Szulcińska": ("Antoniowa", "Szulcińska", "Uczciwa Antoniowa Szulcińska", "Kraśnik", "Żona Antoniego Szulcińskiego, aktorka"),
    "Bartłomiej Rzadkowski": ("Bartłomiej", "Rzadkowski", "Bartłomiej Rzadkowski, Bartosz Rzadkowski", "Zarzecze (przedmieście)", "Wójt z Przedmieścia Zarzecza, komplanator"),
    "Mortko Abramowicz": ("Mordka", "Abramowicz", "Starozakonny Mordka [Mortko] Abramowicz", "Kraśnik", "Arendarz kraśnicki"),
    "Mosiek Wnuk Boruchowicz": ("Mosiek", "Boruchowicz", "Starozakonny Mosiek Wnuk Boruchowicz", "Kraśnik", "Obywatel kraśnicki, rozjemca"),
    "Mateusz Biegay": ("Mateusz", "Biegay", "Sławetny Mateusz Biegay", "Kraśnik", "Były Burmistrz kraśnicki, świadek"),
    "Imć Ksiądz Szykowski": ("NN", "Szykowski", "Imć Ksiądz Szykowski [Szymkowski?]", "Kraśnik", "Przeor Konwentu Kraśnickiego"),
    "Stanisław Grymuza": ("Stanisław", "Grymuza", "Stanisław Grymuza (nieboszczyk)", "Kraśnik", "Ojciec Michała Grymuzy"),
    "Jan Grymuza": ("Jan", "Grymuza", "Jan Grymuza (nieboszczyk)", "Kraśnik", "Brat Stanisława Grymuzy"),
    "Gorayski": ("Jakub", "Gorayski", "Niewierny Jakub Gorayski", "Kraśnik", "Rzeźnik, wierzyciel"),
    "Pan Kamiński": ("NN", "Kamiński", "Imć Pan Kamiński", "Okolice Kraśnika", "Szlachcic wzmiankowany"),
    "Kazimierz Ćwiek": ("Kazimierz", "Ćwik", "Uczciwy Kazimierz Ćwik [Ćwiek]", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Berkowa córka Szymonowa": ("Berkowa", "Córka Szymonowa", "Niewierna Berkowa córka Szymonowa", "Kraśnik", "Obywatelka kraśnicka, wierzycielka zastawna"),
    "Sapsza Jakubowicz": ("Sapsza", "Jakubowicz", "Sapsza Jakubowicz", "Mazanów", "Arendarz mazanowski"),
    "Jan Izdebski": ("Jan", "Izdebski", "Imć Pan Jan Izdebski", "Józefów (klucz)", "Leśniczy Klucza Józefowskiego"),
    "Samson Markowicz": ("Samson", "Markowicz", "Starozakonny Samson Markowicz", "Kraśnik", "Obywatel kraśnicki, protestant"),
    "Mosiek Eliaszowicz": ("Mosiek", "Eliaszowicz", "Starozakonny Mosiek Eliaszowicz", "Kraśnik", "Obywatel kraśnicki, ojciec Jakuba, obwiniony"),
    "Jakub Moskowicz": ("Jakub", "Moskowicz", "Starozakonny Jakub Moskowicz", "Kraśnik", "Syn Mośka Eliaszowicza, obwiniony"),
    # --- PARTIA 7 (skany 151-175) ---
    "Sapszyna Lewkowiczowa": ("Sapszyna", "Lewkowiczowa", "Niewierna Sapszyna Lewkowiczowa", "Kraśnik", "Żona Sapszy Lewkowicza, aktorka"),
    "Adamowa Skatczyna": ("Adamowa", "Skatczyna", "Uczciwa Adamowa Skatczyna [Skaczkina?]", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Manes": ("Manes", "NN (obywatel kraśnicki)", "Manes", "Kraśnik", "Wzmiankowany przy spuście gorzałki"),
    "Józef Radziwił": ("Józef", "Radziwił", "Uczciwy Józef Radziwił", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Dawidowa Leyzorowiczowa": ("Dawidowa", "Leyzorowiczowa", "Niewierna Dawidowa Leyzorowiczowa", "Kraśnik", "Obywatelka kraśnicka, wierzycielka zastawna"),
    "Szymon Jerszowski": ("Szymon", "Jerszowski", "Sławetny Szymon Jerszowski [Jerzowski?]", "Kraśnik", "Mieszczanin kraśnicki, aktor"),
    "Janowa Bogucina Wdowa": ("Janowa", "Bogucina", "Uczciwa Janowa Bogucina Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Imć Ksiądz Szymkowski": ("NN", "Szykowski", "Imć Ksiądz Szykowski [Szymkowski?]", "Kraśnik", "Przeor Konwentu Kraśnickiego, manifestant"),
    "Leybusiowa Boruchowiczowa Wdowa": ("Leybusiowa", "Boruchowiczowa", "Niewierna Leybusiowa Boruchowiczowa Wdowa", "Kraśnik", "Matka Izraela, obwiniona o przetrzymywanie kielicha"),
    "Izrael Boruchowicz": ("Izrael", "Boruchowicz", "Izrael Boruchowicz", "Kraśnik", "Syn Leybusiowej Boruchowiczowej, obwiniony"),
    "Mortka Józefowicz": ("Mortka", "Józefowicz", "Niewierny Mortka Józefowicz", "Kraśnik", "Obywatel kraśnicki, protestant"),
    "Jankiel Manuszewicz": ("Jankiel", "Manuszewicz", "Niewierny Jankiel Manuszewicz", "Stróża / Kraśnik", "Arendarz Stróżski i Kraśnicki, zamordowany 14 II 1747 r."),
    "Paweł Oleszczyk": ("Paweł", "Oleszczyk", "Pracowity Paweł Oleszczyk", "Stróża", "Poddany ze wsi Stróży, sprawca postrzału Jankiela Manuszewicza"),
    "Piotr Kilianek": ("Piotr", "Kilianek", "Piotr Kilianek", "Kraśnik", "Młodzian, syn Stanisława Kilianka, kwitujący"),
    "Jaskowa Wdowa": ("NN", "Jaskowa", "Niewierna Jaskowa Wdowa", "Kraśnik", "Obywatelka kraśnicka, aktorka"),
    "Grabski": ("NN", "Grabski", "Grabski (pocztowy)", "Kraśnik", "Pocztowy wzmiankowany przy długu za trunki"),
    "Imć Pan Łoziński": ("NN", "Łoziński", "Imć Pan Łoziński", "Stróża / Kraśnik", "Gubernator Klucza Kraśnickiego"),
    "Wojciech Skałka": ("Wojciech", "Skałka", "Pracowity Wojciech Skałka", "Pasieki", "Mieszkaniec wsi Pasieki, teść Macieja Frugi, aktor"),
    "Michał Pefsoniak": ("Michał", "Pefsoniak", "Uczciwy Michał Pefsoniak", "Kraśnik", "Zięć Pawła Jaudrela, mąż Agnieszki"),
    "Michał Pefsoniak z Agnieszką małżonką": ("Michał", "Pefsoniak", "Uczciwy Michał Pefsoniak", "Kraśnik", "Zięć Pawła Jaudrela, mąż Agnieszki"),
    "Stanisław Kidacz": ("Stanisław", "Kidacz", "Stanisław Kidacz (nieboszczyk)", "Kraśnik", "Mąż Stanisławowej Kidaczowej"),
    "Imć Pan Krasiński": ("NN", "Krasiński", "Imć Pan Krasiński [Kruszyński?]", "Kraśnik / Okolice", "Wierzyciel wzmiankowany"),
    "Stanisławowa Kidaczowa": ("Stanisławowa", "Kidaczowa", "Stanisławowa Kidaczowa", "Kraśnik", "Wdowa po Stanisławie Kidaczu, świadek"),
    "Kazimierz Barankowicz": ("Kazimierz", "Barankowicz", "Sławetny Kazimierz Barankowicz", "Kraśnik", "Mieszczanin kraśnicki, syn Jana, aktor"),
    "Kazimierz Barankowicz z Agnieszką małżonką": ("Kazimierz", "Barankowicz", "Sławetny Kazimierz Barankowicz", "Kraśnik", "Mąż Agnieszki, zbywca ogrodu Nowackiego"),
    "Kazimierz Młynarski z Anną małżonką": ("Kazimierz", "Młynarski", "Uczciwy Kazimierz Młynarski", "Kraśnik", "Mąż Anny, zięć Kazimierza Barankowicza"),
    "Jan Barankowicz": ("Jan", "Barankowicz", "Jan Barankowicz (nieboszczyk)", "Kraśnik", "Ojciec Kazimierza Barankowicza"),
    "Kamyk": ("NN", "Kamyk", "Kamyk (nieboszczyk)", "Kraśnik / Urzędów", "Dawny posiadacz ćwierci Kondupowskiej"),
    "Imć Pan Piotrowski": ("NN", "Piotrowski", "Imć Pan Piotrowski", "Zamość / Kraśnik", "Komisarz Generalny Ordynacyi Zamoyskiej"),
    "Franciszek Dzierżanowski": ("Franciszek", "Dzierżanowski", "Franciszek Grzymała Dzierżanowski", "Zamość / Zwierzyniec", "Sędzia Najwyższych Sądów i Komisarz Generalny Ordynacyi Zamoyskiej"),
    "Grzegorz Kępa": ("Grzegorz", "Kępa", "Uczciwy Grzegorz Kępa", "Kraśnik", "Syn nieboszczyka, brat Tomasza i Antoniego"),
    "Grzegorz Kępa z Małgorzatą małżonką": ("Grzegorz", "Kępa", "Uczciwy Grzegorz Kępa", "Kraśnik", "Mąż Małgorzaty, nabywca ogrodu Nowackiego"),
    "Jan Kępa z Zofią małżonką": ("Jan", "Kępa", "Uczciwy Jan Kępa", "Kraśnik", "Mąż Zofii, nabywca ogrodu Nowackiego"),
    "Józef Kopero": ("Józef", "Kopero", "Pracowity Józef Kopero [Kopera?]", "Pniów", "Mieszkaniec wsi Pniowa, aktor"),
    "Wojciech Grudnicki z małżonką": ("Wojciech", "Grudnicki", "Uczciwy Wojciech Grudnicki", "Kraśnik", "Mieszczanin kraśnicki, pozwany o parę wołów"),
    "Jadwiga Kępina de gente Wardęzanka": ("Jadwiga", "Kępina", "Uczciwa Jadwiga Kępina de gente Wardęzanka [Wardząnka]", "Zarzecze (przedmieście)", "Zbywca kwatery pola Wardężyńskiej"),
    "Katarzyna Grzynczyna Wdowa": ("Katarzyna", "Grzymkowa", "Uczciwa Katarzyna Grzynczyna [Grzymkowa] Wdowa", "Zarzecze (przedmieście)", "Druga żona Wojciecha Grzymka, macocha Grzegorza"),
    "Wojciech Grzymek": ("Wojciech", "Grzymek", "Wojciech Grzymek (nieboszczyk)", "Zarzecze (przedmieście)", "Ojciec Grzegorza i Petronelli"),
    "Jakub Latoszowicz": ("Jakub", "Latoszowicz", "Uczciwy Jakub Latoszowicz", "Kraśnik", "Brat Antoniego, szwagier Wojciecha Grzymka"),
    "Reina Grzymkowa": ("Reina", "Grzymkowa", "Reina Grzymkowa (nieboszczka)", "Zarzecze (przedmieście)", "Pierwsza żona Wojciecha Grzymka"),
    "Grzegorz Grzymek": ("Grzegorz", "Grzymek", "Grzegorz Grzymek", "Zarzecze (przedmieście)", "Syn Wojciecha Grzymka"),
    "Petronella Grzymkówna": ("Petronella", "Grzymkówna", "Petronella Grzymkówna", "Zarzecze (przedmieście)", "Córka Wojciecha Grzymka i Katarzyny"),
    "Jadwiga Panczykowa": ("Jadwiga", "Panczykowa", "Uczciwa Jadwiga Panczykowa", "Kraśnik", "Świadek w sprawie bójki przy wodzie"),
    "Matyaszowa Bryczkowa": ("Matyaszowa", "Bryczkowa", "Matyaszowa Bryczkowa", "Kraśnik", "Uczestniczka bójki przy wodzie"),
    "Dominik Młynarski": ("Dominik", "Młynarski", "Dominik Młynarski", "Kraśnik", "Młynarz kraśnicki"),
    "Matyaszowa Kępina": ("Matyaszowa", "Kępina", "Matyaszowa Kępina", "Kraśnik", "Uczestniczka bójki przy wodzie"),
    "Jan Fissier z małżonką": ("Jan", "Fissier", "Uczciwy Jan Fissier", "Kraśnik", "Teść Walentego Jordela, aktor"),
    "Walenty Jordel": ("Walenty", "Jordel", "Uczciwy Walenty Jordel [Lordel / Gordel]", "Kraśnik", "Zięć Jana Fissiera, pozwany"),
    "Paweł Jaudrel": ("Paweł", "Jaudrel", "Uczciwy Paweł Jaudrel [Jordel?]", "Kraśnik", "Przedmieszczanin kraśnicki, teść J. Marka i M. Pefsoniaka"),
    "Józef Jazdzyk": ("Józef", "Jazdzyk", "Uczciwy Józef Jazdzyk", "Kraśnik", "Taksator miejski"),
    "Maciej Młynarczyk": ("Maciej", "Młynarczyk", "Uczciwy Maciej Młynarczyk", "Kraśnik", "Taksator miejski"),
    "Jan Marek": ("Jan", "Marek", "Uczciwy Jan Marek", "Kraśnik", "Zięć Pawła Jaudrela i Pawła Kudrela"),
    "Łukasz Jerszowski": ("Łukasz", "Jerszowski", "Uczciwy Łukasz Jerszowski", "Góry (przedmieście)", "Przejmujący ćwierć Ubatdowską od M. Frugi"),
    "Oszyia Moszkowicz z Frandlą małżonką": ("Oszyia", "Moszkowicz", "Starozakonny Oszyia Moszkowicz", "Kraśnik", "Obywatel kraśnicki, mąż Frandli [Francyi], instancyonujący"),
    "Wojciech Kłyszowski": ("Wojciech", "Kłyszowski", "Sławetny Wojciech Kłyszowski", "Urzędów", "Pisarz przysięgły Miasta Urzędowa J.K.Mci, świadek"),
    "Jakub Bielecki z małżonką Łucyją": ("Jakub", "Bielecki", "Uczciwy Jakub Bielecki", "Piasek (przedmieście)", "Mąż Łucyi, aktor"),
    "Jakub Bielecki z Łucyją małżonką": ("Jakub", "Bielecki", "Uczciwy Jakub Bielecki", "Piasek (przedmieście)", "Mąż Łucyi, aktor"),
    "Kazimierz Tokarski": ("Kazimierz", "Tokarski", "Uczciwy Kazimierz Tokarski", "Piasek (przedmieście)", "Szwagier Jakuba Bieleckiego, pozwany"),
    "Agnieszka Gruszkawina Wdowa": ("Agnieszka", "Gruszkawina", "Uczciwa Agnieszka Gruszkawina [Trzaskawina?] Wdowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Wojciech Buś": ("Wojciech", "Buś", "Uczciwy Wojciech Buś [Bus]", "Kraśnik", "Wierzyciel Macieja Frugi"),
    "Łukasz Krzeszowski": ("Łukasz", "Krzeszowski", "Uczciwy Łukasz Krzeszowski", "Kraśnik", "Wierzyciel Macieja Frugi"),
    "Paweł Kudrel": ("Paweł", "Kudrel", "Uczciwy Paweł Kudrel", "Kraśnik", "Przedmieszczanin kraśnicki, ojciec Agnieszki i Maryny"),
    "Agnieszka Kudrelówna": ("Agnieszka", "Kudrelówna", "Agnieszka Kudrelówna", "Kraśnik", "Córka Pawła Kudrela"),
    "Maryna Kudrelówna": ("Maryna", "Kudrelówna", "Maryna Kudrelówna", "Kraśnik", "Córka Pawła Kudrela"),
    "Adam Tokarczyk": ("Adam", "Tokarczyk", "Adam Tokarczyk (nieboszczyk)", "Kraśnik", "Wzmiankowany przy staju pola Tokarzewskiego"),
    "Jan Wielgus": ("Jan", "Wielgus", "Uczciwy Jan Wielgus [?]", "Kraśnik", "Komplanator"),
    "Eliasz Moszkowicz": ("Eliasz", "Moszkowicz", "Niewierny Eliasz Moszkowicz", "Kraśnik", "Obywatel kraśnicki, wierzyciel zastawny"),
    "Agnieszka Skatczyna Wdowa": ("Agnieszka", "Skatczyna", "Uczciwa Agnieszka Skatczyna [Skaczkina?] Wdowa", "Góry (przedmieście)", "Zbywca ćwierci Skulińskiej"),
    "Antoni Troyczak z Katarzyną małżonką": ("Antoni", "Troyczak", "Uczciwy Antoni Troyczak", "Kraśnik", "Mąż Katarzyny, nabywca ćwierci Skulińskiej"),
    "Słowak": ("NN", "Słowak", "Słowak [Słowik?] (nieboszczyk)", "Kraśnik", "Wzmiankowany w zeznaniach W. Cieleja"),
    "Stanisław Myśliwiec": ("Stanisław", "Myśliwiec", "Uczciwy Stanisław Myśliwiec", "Kraśnik", "Szwagier Wojciecha Tokarczyka (wzm. 1736)"),
    "Marcin Ćwiek": ("Marcin", "Ćwiek", "Uczciwy Marcin Ćwiek", "Kraśnik", "Mąż Zofii, aktor"),
    "Zofia Ćwiekowa": ("Zofia", "Ćwiekowa", "Uczciwa Zofia Ćwiekowa", "Kraśnik", "Żona Marcina Ćwieka, siostra Tomasza i Antoniego Kępów"),
    "Jakub Kępa": ("Jakub", "Kępa", "Jakub Kępa", "Kraśnik", "Syn nieboszczyka, zaginiony w świecie"),
    "Juda Szmuklerz": ("Juda", "Szmuklerz", "Niewierny Juda Szmuklerz [Szmuklarz]", "Kraśnik", "Mąż Chawy, instancyonujący"),
    "Joanna Kępina": ("Joanna", "Kępina", "Joanna Kępina", "Kraśnik", "Świadek w sprawie kradzieży po pożarze"),
    "Antoni Zaniecki": ("Antoni", "Zaniecki", "Antoni Zaniecki", "Kraśnik", "Właściciel domu w Kraśniku"),
    "Wojciechowa Czośkowiczowa": ("Wojciechowa", "Czośkowiczowa", "Wojciechowa Czośkowiczowa [Czołkowiczowa?]", "Kraśnik", "Mieszczanka kraśnicka"),
    "Stanisław Zdyb": ("Stanisław", "Zdyb", "Sławetny Stanisław Zdyb", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Stanisław Zdyb z małżonką": ("Stanisław", "Zdyb", "Sławetny Stanisław Zdyb", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Abram Herszkowicz": ("Abram", "Herszkowicz", "Starozakonny Abram Herszkowicz", "Kraśnik", "Kupiec, manifestant"),
    "Wulf Jakubowicz": ("Wulf", "Jakubowicz", "Starozakonny Wulf Jakubowicz", "Kraśnik", "Kupiec, manifestant"),
    "Wulf Pasierb Oszyiowy": ("Wulf", "Pasierb Oszyiowy", "Starozakonny Wulf Pasierb Oszyiowy", "Kraśnik", "Obwiniony o pobicie na rynku"),
    "Jan Wróbel": ("Jan", "Wróbel", "Uczciwy Jan Wróbel", "Józefów / Kraśnik", "Młodzian, świadek w sprawie drzewa z tartaku"),
    "Wojciech Michorek": ("Wojciech", "Michorek", "Uczciwy Wojciech Michorek", "Józefów / Kraśnik", "Świadek w sprawie drzewa z tartaku"),
    "Jarosławski": ("Icek", "Jarosławski", "Starozakonny Icek Jarosławski", "Kraśnik", "Starszy Synagogi Kraśnickiej"),
    "Kazimierz Słomkowski": ("Kazimierz", "Słomkowski", "Uczciwy Kazimierz Słomkowski", "Kraśnik", "Mieszczanin kraśnicki, pozwany"),
    "Chawa Judowa Szmuklerzowa": ("Chawa", "Szmuklerzowa", "Niewierna Chawa Judowa Szmuklerzowa", "Kraśnik", "Żona Judy Szmuklerza, aktorka"),
    "Anna Czośkowiczowa": ("Anna", "Czośkowiczowa", "Uczciwa Anna Czośkowiczowa", "Kraśnik", "Mieszczanka kraśnicka, pozwana"),
    "Agnieszka Kępówna": ("Agnieszka", "Kępówna", "Agnieszka Kępówna (nieboszczka)", "Kraśnik", "Ciotka / siostra Kępów"),
    "Maciej Wojciechowski": ("Maciej", "Wojciechowski", "Maciej Wojciechowski", "Kraśnik", "Cieśla, świadek"),
    "Norbert Szyszka": ("Norbert", "Szyszka", "Norbert Szyszka", "Kraśnik", "Cieśla, świadek"),
}

SKIP_COLLECTIVE = {
    "W. Imć Pan Komisarz Sądów Komisarskich",
    "Pocztowi dwaj z Popkowic",
    "Podskarbowie Bractwa Różańca Świętego",
    "Panowie Cechmistrzowie",
    "Konwent Kraśnicki",
    "Cechmistrzowie Kraśniccy",
    "Rabin Kraśnicki",
    "Rabin Szczebrzeski",
    "Przedmieszczanie",
    "Arendarze Kraśniccy",
    "Komenda Ludzi W. Imć Pana Starosty",
    "Mężowie",
    "Imć Pan Komisarz",
    "Bracia Różańca Świętego",
    "Żołnierz Skarbowy",
    "Targownik Żyd",
    "Żyd na jarmarku",
    "Imć Ksiądz Proboszcz",
    "Imć Ksiądz Pleban Dzierzkowski",
    "Imć Pan Kapitan",
    "Pocztowy Imć Pana Kapitana",
    "Pachołek Skarbowy",
    "Jędrzej i Marcin Jajczykowie",
    "Imć Ksiądz Promotor",
    "Kupcy z Węgier",
    "Rusin dziegciarz",
    "Imć Ksiądz Proboszcz Kraśnicki",
    "Garowy",
    "Rabin i Duchowni Kraśniccy",
    "OO. Kanonicy Kraśniccy",
    "Posessor ogrodu Więczorkowskiego",
    "Imć Ksiądz Przeor",
    "Arendarz Wilkołaski",
    "Winiarz",
    "Cerulik",
    "Wojewoda Lubelski",
    "Rabin i Starsi Synagogi Kraśnickiej",
    "Organiścina Kraśnicka",
    "Kamieniarze",
    "Starsi Synagogi Kraśnickiej",
}

for rec in main_data:
    skan = int(rec["nr_skanu"])
    rok_raw = rec.get("data_rok", "")
    rok_m = re.search(r"\b(17\d{2}|18\d{2}|19\d{2})\b", rok_raw)
    rok = rok_m.group(1) if rok_m else "1745"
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
            if "Popkowic" in rola_txt:
                miejsce = "Popkowice"
            elif "Górach" in rola_txt:
                miejsce = "Góry (przedmieście)"
            elif "Zarzecz" in rola_txt:
                miejsce = "Zarzecze"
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
        raise AssertionError(f"Duplikat w gen_data_j32_part7.json: {key}")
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j32_part7.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j32_part7.json", "w", encoding="utf-8") as f:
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
with open("/home/ubuntu/workspace/Gen/krasnik_j32_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Wygenerowano gen_data_j32_part7.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
