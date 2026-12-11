#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany #1-#50 z 306) — Generator bazy genealogicznej J32:
tworzy gen_data_j32_part2.json oraz krasnik_j32_slownik_genealogiczny.csv
na bazie main_data_j32_part2.json.
"""

import csv
import json
import re

with open("/home/ubuntu/workspace/Gen/main_data_j32_part2.json", "r", encoding="utf-8") as f:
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
        raise AssertionError(f"Duplikat w gen_data_j32_part2.json: {key}")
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
    raise AssertionError(f"Brakujące podmioty w gen_data_j32_part2.json ({len(missing)}): {sorted(missing)}")

with open("/home/ubuntu/workspace/Gen/gen_data_j32_part2.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j32_part2.json ({len(gen_data)} profili) i CSV. 0 duplikatów. Pokrycie podmiotów: {total_entities}/{total_entities} (100%).")
