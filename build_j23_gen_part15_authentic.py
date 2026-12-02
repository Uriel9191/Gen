import csv
import json

with open("gen_data_j23_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}

def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        merged_vars = list(dict.fromkeys(existing_vars + new_vars))
        p["wariant_nazwiska"] = ", ".join(merged_vars)
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w in wystapienia_nowe:
            if not any(ew["skan"] == w["skan"] and ew["rola"] == w["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w)
            existing_skans.add(w["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w["rok"]) for w in p["wystapienia"] if str(w["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w["skan"] for w in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w["rok"]) for w in wystapienia_nowe if str(w["rok"]).isdigit()})
        min_rok = years[0] if years else 1669
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w["rola"] for w in wystapienia_nowe))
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

def w(skan, rok, zapis, rola, ctx):
    return {"skan": skan, "rok": str(rok), "zapis_oryginalny": zapis, "rola": rola, "kwota_ctx": ctx}

entries = [
    ("Baran", "Żyd", "Baren", "Kraśnik", "Powód w sprawie przeciw Marcinowi Sitarskiemu (1669)", [
        w(351, 1669, "Infidus Judaeus Baran", "Powód", "Sprawa z Sitarskim")
    ]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Sławetny mieszczanin pozwany przez Żyda Barana (1669)", [
        w(351, 1669, "Famat. Martinus Sitarski", "Pozwany", "Sprawa z Żydem Baranem")
    ]),
    ("Wojciech", "Młodowski", "Młodecki?", "Kraśnik", "Świadek w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (1669)", [
        w(351, 1669, "Młodowski [lub Młodecki?]", "Świadek", "Zeznanie o koniach")
    ]),
    ("Wojciech", "Kudrelik", "Kuderlik?", "Kraśnik", "Świadek w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (1669)", [
        w(351, 1669, "Woyciech Kudrelik [lub Kuderlik?]", "Świadek", "Zeznanie o zajściu")
    ]),
    ("Bartłomiej", "Kałdas", "", "Kraśnik", "Świadek w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (1669)", [
        w(351, 1669, "Bartłomiey Kałdas", "Świadek", "Zeznanie o zajściu")
    ]),
    ("Wojciech", "Kuropatnik", "", "Kraśnik", "Świadek w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (1669)", [
        w(351, 1669, "Woyciech Kuropatnik", "Świadek", "Zeznanie o wołaniu Barana")
    ]),
    ("Grzegorz", "Fox", "", "Kraśnik", "Rajca i burmistrz (prokonsul) miasta Kraśnika (1669)", [
        w(352, 1669, "Famatus Gregorius Fox Consul Residen.", "Rajca", "Elekcja magistratu"),
        w(355, 1669, "Sławetny Pan Grzegorz Fox Burmistrz", "Burmistrz", "Translacja rezydencji i wilkierz żniwny")
    ]),
    ("Wojciech", "Kuczowic", "Kuczewicz?", "Kraśnik", "Rajca, burmistrz i cechmistrz kuśnierski (1669)", [
        w(352, 1669, "Famatus Albertus Kuczowic [lub Kuczewicz?] Consul / Pellionum", "Rajca / Prokonsul / Cechmistrz", "Elekcja magistratu 1669")
    ]),
    ("Grzegorz", "Onackowic", "Orackowic?", "Kraśnik", "Rajca rezydujący miasta Kraśnika (1669)", [
        w(352, 1669, "Famatus Gregorius Onackowic [lub Orackowic?] Consul", "Rajca", "Elekcja magistratu 1669")
    ]),
    ("Wojciech", "Szafrankowic", "", "Kraśnik", "Rajca i burmistrz (prokonsul) miasta Kraśnika (1669)", [
        w(352, 1669, "Famatus Albertus Szafrankowic Consul / Proconsul", "Rajca / Burmistrz", "Elekcja i przejęcie urzędu"),
        w(355, 1669, "Sławetny Pan Woyciech Szafrankowic", "Burmistrz", "Przekazanie rezydencji")
    ]),
    ("Ubald", "Janaszkowic", "", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki (1669)", [
        w(352, 1669, "Famat. Ubaldus Janaszkowic Advocatus", "Wójt", "Elekcja magistratu 1669")
    ]),
    ("Paweł", "Słonkowski", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1669)", [
        w(352, 1669, "Paulus Słonkowski Scabinus", "Ławnik", "Elekcja magistratu 1669")
    ]),
    ("Paweł", "Baran", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1669)", [
        w(352, 1669, "Paulus Baran Scabinus", "Ławnik", "Elekcja magistratu 1669")
    ]),
    ("Szymon", "Wiąckowic", "", "Kraśnik", "Ławnik przysięgły i poborca dochodów miejskich (1669)", [
        w(352, 1669, "Simon Wiąckowic Scabinus / Exactor Proventuum", "Ławnik / Poborca", "Elekcja magistratu 1669")
    ]),
    ("Michał", "Dubik", "", "Kraśnik", "Cechmistrz szewski i instygator miejski (1669)", [
        w(352, 1669, "Famatus Michael Dubik Sutorum", "Cechmistrz szewski", "Elekcja 1669"),
        w(355, 1669, "Sławetni Pan Michał Dubik Instygator", "Instygator", "Egzekucja wilkierza żniwnego")
    ]),
    ("Wawrzyniec", "Żytkowic", "", "Kraśnik", "Cechmistrz krawiecki (1669)", [
        w(352, 1669, "Hon. Laurentius Żytkowic Sartorum", "Cechmistrz krawiecki", "Elekcja 1669 i zastaw")
    ]),
    ("Paweł", "Mątkowski", "", "Kraśnik", "Cechmistrz kowalski (1669)", [
        w(352, 1669, "Hon. Paulus Mątkowski Fabrorum", "Cechmistrz kowalski", "Elekcja 1669")
    ]),
    ("Sebastian", "Bałusieński", "", "Kraśnik", "Cechmistrz kowalski (1669)", [
        w(352, 1669, "Hon. Sebastianus Bałusieński Fabrorum", "Cechmistrz kowalski", "Elekcja 1669")
    ]),
    ("Jan", "Grymuza", "", "Kraśnik", "Poborca rachunków publicznych (1669)", [
        w(352, 1669, "Hon. Joannes Grymuza Exactor", "Poborca", "Elekcja 1669")
    ]),
    ("Marcin", "Darycz", "Darysz?", "Kraśnik", "Poborca rachunków publicznych (1669)", [
        w(352, 1669, "Martinus Darycz [lub Darysz?] Exactor", "Poborca", "Elekcja 1669")
    ]),
    ("Jakub", "Popowski", "Sosowski?", "Kraśnik", "Strona transakcji zastawnej z Wawrzyńcem Żytkowicem (1669)", [
        w(352, 1669, "Jakub Popowski [lub Sosowski?]", "Kontrahent", "Zastaw na Suchyni")
    ]),
    ("Wojciech", "Socha", "", "Kraśnik", "Powód w sprawie o służbę roczną (1669)", [
        w(353, 1669, "H. Albertus Socha", "Powód", "Sprawa o służbę")
    ]),
    ("Maciej", "Doryk", "Dożyk?", "Kraśnik", "Pozwany o opuszczenie służby rocznej (1669)", [
        w(353, 1669, "Mathias Doryk [lub Dożyk?]", "Pozwany", "Nakaz dosłużenia roku")
    ]),
    ("Stanisław", "Leśniewski", "", "Kraśnik (okolice)", "Szlachetny manifestujący przeciw Żydowi Koplowi o wykup zastawu (1669)", [
        w(353, 1669, "Generosus Dnus Stanislaus Leśniewski", "Manifestujący", "Wykup zastawu")
    ]),
    ("Kopel", "Żyd", "", "Kraśnik", "Mieszkaniec kraśnicki pozwany o trudności przy wykupie zastawu (1669)", [
        w(353, 1669, "Perfidus Judaeus Kopel", "Strona", "Manifestacja Leśniewskiego")
    ]),
    ("Antoni", "Dzierżacki", "Dzierżanowski?", "Kraśnik", "Ksiądz z konwentu kraśnickiego dochodzący należności (1669)", [
        w(353, 1669, "Rdus Pter Antonius Dzierżacki [lub Dzierżanowski?]", "Powód", "4 złp 20 gr dla konwentu")
    ]),
    ("Wojciech", "Wilczek", "", "Kraśnik", "Pozwany o zapłatę 4 złp 20 gr konwentowi (1669)", [
        w(353, 1669, "Albertus Wilczek", "Pozwany", "4 złp 20 gr")
    ]),
    ("Szymon", "Wolexiacik", "Wolesiak?", "Kraśnik", "Powód w sprawie o zniewagę słowną (1669)", [
        w(354, 1669, "Simon Wolexiacik [lub Wolesiak?]", "Powód", "Sprawa o zniewagę")
    ]),
    ("Wawrzyniec", "Kowalikiewicz", "Kowalik?", "Kraśnik", "Skazany na 3 dni więzienia i 10 grzywien za zniewagę (1669)", [
        w(354, 1669, "Laurentius Kowalikiewicz", "Pozwany / Skazany", "10 grzywien na ratusz")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Instygator urzędu pozywający cechmistrzów kowalskich o targowe (1669)", [
        w(354, 1669, "Stanislaus Nawrocki Instigator Offi", "Instygator", "Spór o targowe 3 gr od garncarzy")
    ]),
    ("Wawrzyniec", "Kowalczyk", "Kowalik?", "Kraśnik", "Obwiniony za którego poręczyli mieszczanie (1669)", [
        w(354, 1669, "Laurentius Kowalczyk [lub Kowalik?]", "Obwiniony", "Poręczenie sądowe")
    ]),
    ("Marcin", "Bałusieński", "", "Kraśnik", "Poręczyciel za Wawrzyńca Kowalczyka (1669)", [
        w(354, 1669, "Marcin Bałusieński", "Poręczyciel", "Fideiussio")
    ]),
    ("Wawrzyniec", "Grymuza", "", "Kraśnik", "Poręczyciel za Wawrzyńca Kowalczyka (1669)", [
        w(354, 1669, "Wawrzyniec Grymuza", "Poręczyciel", "Fideiussio")
    ]),
    ("Stanisław", "Dzierżanowski", "", "Kraśnik", "Poręczyciel za Wawrzyńca Kowalczyka (1669)", [
        w(354, 1669, "Stanisław Dzierżanowski", "Poręczyciel", "Fideiussio")
    ]),
    ("Łukasz", "Baranowski", "", "Kraśnik", "Instygator wybrany do egzekucji wilkierza żniwnego (1669)", [
        w(355, 1669, "Pan Łukasz Baranowski Instygator", "Instygator", "Egzekucja taksy żniwnej")
    ]),
    ("Grzegorz", "Bałajczyk", "", "Kraśnik", "Oskarżony o liczne włamania i kradzieże, przesłuchiwany na torturach (1669)", [
        w(356, 1669, "Gregorius Bałajczyk", "Obwiniony", "Proces kryminalny o kradzieże"),
        w(357, 1669, "Bałaj / Bałajczyk", "Obwiniony", "Dalsze oskarżenia"),
        w(358, 1669, "Bałaj", "Wspólnik", "Sprawa pasa srebrnego"),
        w(359, 1669, "Grzegorz Bałajczyk", "Obwiniony (tortury)", "Zeznania in Quaestionibus")
    ]),
    ("Michał", "Kozak", "", "Kraśnik", "Wspólnik Grzegorza Bałajczyka w kradzieżach, przesłuchiwany na torturach (1669)", [
        w(356, 1669, "Michael Kozak", "Obwiniony", "Proces kryminalny o kradzieże"),
        w(357, 1669, "Michał Kozak", "Obwiniony", "Dalsze oskarżenia"),
        w(358, 1669, "Michał Kozak", "Wspólnik", "Sprawa pasa srebrnego"),
        w(359, 1669, "Michał Kozak", "Obwiniony (tortury)", "Zeznania in Quaestionibus")
    ]),
    ("Błażej", "Kołodziejczyk", "", "Kraśnik", "Ławnik przysięgły poszkodowany kradzieżą 22 par butów i 10 skór (1669)", [
        w(356, 1669, "Sławetny Błażej Kołodziejczyk Ławnik", "Ławnik / Powód", "22 pary butów i 10 skór")
    ]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Poszkodowany kradzieżą kół wozowych ze szpitala (1669)", [
        w(356, 1669, "Piotr Kołodziej", "Powód", "Kradzież kół ze szpitala")
    ]),
    ("Feliks", "Żyd", "", "Kraśnik", "Poszkodowany na 300 złp i srebrny pas przez szajkę Bałajczyka (1669)", [
        w(356, 1669, "Feliks Judaeus", "Powód", "300 złp towaru i sukna"),
        w(358, 1669, "Infidus Juda Felix", "Powód", "Sprawa pasa srebrnego"),
        w(359, 1669, "Feliks", "Powód", "Wyrok o pas srebrny")
    ]),
    ("Marcin", "Kudniczek", "Rudniczek?", "Kraśnik / Chrzanów", "Oskarżony o paserstwo srebrnego pasa od Bałaji, oczyszczony przysięgą (1669)", [
        w(356, 1669, "Marcin Kudniczek [lub Rudniczek?]", "Wzmiankowany", "Droga do Urzędowa"),
        w(358, 1669, "Martinus Kudniczek [lub Rudniczek?]", "Obwiniony", "Przechowanie srebrnego pasa"),
        w(359, 1669, "Marcin Kudniczek [lub Rudniczek?]", "Obwiniony", "Przysięga oczyszczająca i 10 grzywien")
    ]),
    ("Jakub", "Mucha", "", "Kraśnik", "Poszkodowany kradzieżą miodu w procesie Bałajczyka i Kozaka (1669)", [
        w(357, 1669, "Jakub Mucha", "Powód", "Kradzież miodu")
    ]),
    ("Marek", "Kramarz", "Krawiec?", "Kraśnik", "Poszkodowany kradzieżą dwóch postawów sukna za ok. 50 złp (1669)", [
        w(357, 1669, "Marek Kramarz [lub Krawiec?]", "Powód", "50 złp za dwa postawy sukna")
    ]),
    ("Moszek", "Kopel", "", "Kraśnik", "Żyd kraśnicki poszkodowany kradzieżą ze sklepu (1669)", [
        w(357, 1669, "Moszek Kopel", "Powód", "Kradzież ze sklepu")
    ]),
    ("Jan", "Szada", "", "Kraśnik", "Poszkodowany kradzieżą z komory na 15 złp (1669)", [
        w(357, 1669, "Jan Szada", "Powód", "15 złp szkody")
    ]),
    ("Dawid", "Rzeźnik", "", "Kraśnik", "Żyd kraśnicki poszkodowany kradzieżą towaru i skór na 15 złp (1669)", [
        w(357, 1669, "Dawid Rzeźnik", "Powód", "15 złp za towar i skóry")
    ]),
    ("Marek", "Żyd", "", "Kraśnik", "Nabywca sukna zeznany na torturach przez Bałajczyka i Kozaka (1669)", [
        w(359, 1669, "Marek Żyd z Kraśnika", "Nabywca sukna", "Zeznanie in Quaestionibus")
    ]),
    ("Bartłomiej", "Kępka", "", "Kraśnik", "Wzmiankowany w zeznaniach na torturach Bałajczyka i Kozaka (1669)", [
        w(359, 1669, "Bartosz Kępka", "Wzmiankowany", "Zeznanie in Quaestionibus")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j23_part15.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Wariant nazwiska", "Imię", "Miejsce zamieszkania",
        "Funkcja / Zawód", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for r in gen_data:
        writer.writerow([
            r["lp"], r["nazwisko"], r.get("wariant_nazwiska", ""), r["imie"],
            r["miejsce"], r["funkcja"], r["skany_roboczo"], r["zakres_lat"],
            r["liczba_wystapien"]
        ])

print(f"Zapisano gen_data_j23_part15.json ({len(gen_data)} profili) i CSV.")
