import csv
import json

gen_data = []
by_key = {}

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
        min_rok = years[0] if years else 1682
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
    ("Tomasz", "Paźkiewicz", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1682)", [
        w(6, 1682, "Hnus Thomas Paźkiewicz Scabinus Crasn.", "Ławnik / Pozwany", "60 złp i rachunki"),
        w(7, 1682, "Fmus Thomas Paźkiewicz", "Pozwany (kontumacja)", "Sprawa Marcina Sitarskiego"),
        w(11, 1682, "Hnus Thomas Paźkiewicz", "Pozwany", "Skóra kozłowa"),
        w(20, 1682, "Fmus Thomas Paźkiewicz Scabinus", "Ławnik", "Submisja")
    ]),
    ("Jakub", "Jozefowic", "", "Kraśnik", "Żyd kraśnicki dochodzący długów i rachunków (1682)", [
        w(6, 1682, "Pfidus Judaeus Jacobus Jozefowic", "Powód", "Rachunki z regestrów"),
        w(7, 1682, "Pfidus Judaeus Jacobus Jozefowic", "Powód", "72 złp od Grochowej"),
        w(11, 1682, "Pfidus Judaeus Jacobus Jozefowic", "Powód", "Skóra kozłowa")
    ]),
    ("Jakub", "Śmiebanowski", "Śmietanowski?", "Kraśnik", "Powód w sprawie o obmowę i deprecjację (1682)", [
        w(6, 1682, "Hnus Jacobus Śmiebanowski [lub Śmietanowski?]", "Powód", "Sprawa o obmowę")
    ]),
    ("Wojciech", "Kubota", "Maciej?", "Kraśnik", "Pozwany w sprawie o obmowę (1682)", [
        w(6, 1682, "Albertus [lub Maciej?] Kubota", "Pozwany", "Sprawa o obmowę")
    ]),
    ("Jan", "Kowalik", "", "Kraśnik", "Pozwany w sprawie o obmowę (1682)", [
        w(6, 1682, "Joannes Kowalik", "Pozwany", "Sprawa o obmowę")
    ]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Rajca kraśnicki w sporze spadkowym z Katarzyną Parsiną (1682)", [
        w(7, 1682, "Fmus Martinus Sitarski Consul Crasn.", "Powód / Pozwany", "Kontumacja Paźkiewicza i protestacja Parsiny"),
        w(8, 1682, "Pan Marcin Sitarski Rayca Kraśnicki", "Pozwany", "Spadek po Marynie Susowskiej"),
        w(12, 1682, "Martinus Sitarski", "Mąż pozwanej", "Protestacja Jana Kota"),
        w(13, 1682, "Martinus Sitarski", "Mąż pozwanej", "Dublet")
    ]),
    ("Sebastian", "Nowacki", "Nawrocki?", "Kraśnik", "Mieszczanin w sprawach o asekurację 37 złp i dług 7 złp (1682)", [
        w(7, 1682, "Sebastianus Nowacki [lub Nawrocki?]", "Dłużnik", "Asekuracja 37 złp"),
        w(11, 1682, "Sebastianus Nowacki", "Pozwany (kontumacja)", "7 złp")
    ]),
    ("Maciej", "Sarembski", "Sarembko?", "Kraśnik", "Powód w sprawie przeciw Tomaszowi Jajczykowi (1682)", [
        w(7, 1682, "Hnus Mathias Sarembski [lub Sarembko?]", "Powód", "Sprawa o przyrzeczenie")
    ]),
    ("Tomasz", "Jajczyk", "", "Kraśnik", "Pozwany i opiekun w sprawach majątkowych (1682)", [
        w(7, 1682, "Hnus Thomas Jajczyk", "Pozwany", "Sprawa z Sarembskim"),
        w(15, 1682, "Hntus Thomas Jajczyk Tutor", "Opiekun / Pozwany", "Arenda ćwierci roli"),
        w(23, 1682, "Thomas Jajczyk", "Powód", "Sprawa z Szadzikiem")
    ]),
    ("Katarzyna", "Parsza", "Parsina", "Kraśnik", "Wdowa po rajcy Macieju Parszy procesująca się o spadek po Marynie Susowskiej (1682)", [
        w(7, 1682, "Hnsta Catharina Parsina Vidua", "Protestująca", "Protestacja przeciw Sitarskiemu"),
        w(8, 1682, "Katarzyna Parsina", "Protestująca", "Spadek po Marynie Susowskiej")
    ]),
    ("Maciej", "Parsza", "", "Kraśnik", "Zmarły rajca i burmistrz kraśnicki (wzmiankowany 1682)", [
        w(7, 1682, "olim Fmtus Mathias Parsza Consul", "Zmarły rajca", "Mąż Katarzyny Parsiny"),
        w(8, 1682, "niegdy Maciey Parsz Mieszczanin y Rayca", "Zmarły rajca", "Spadek")
    ]),
    ("Maryna", "Susowska", "", "Kraśnik", "Zmarła małżonka Marcina Sitarskiego, krewna Katarzyny Parsiny (wzm. 1682)", [
        w(7, 1682, "Maryna Susowska", "Zmarła", "Przedmiot sporu spadkowego"),
        w(8, 1682, "nieboszczka Maryna Susowska", "Zmarła", "Spadek po zmarłej")
    ]),
    ("Jan", "Grudniewicz", "", "Kraśnik", "Asystent Katarzyny Parsiny przy protestacji spadkowej (1682)", [
        w(8, 1682, "Jan Grudniewicz", "Asystent", "Protestacja Parsiny")
    ]),
    ("Jakub", "Lis", "", "Kraśnik", "Mieszczanin w procesie z Żydem Feliksem o wykup ćwierci roli po Kieliance (1682)", [
        w(9, 1682, "Jacobus Lis", "Strona", "Zeznania 7 świadków"),
        w(10, 1682, "Jacobus Lis", "Pozwany", "Wyrok 6 złp"),
        w(15, 1682, "Hnus Jacobus Lis", "Pozwany / Protestujący", "Sprawa o przysięgę"),
        w(20, 1682, "Jacobus Lis", "Skazany (banicja)", "6 złp"),
        w(22, 1682, "Jacobus Lis", "Pozwany", "15 złp"),
        w(23, 1682, "Jacobus Lis", "Pozwany", "Spłata w 2 ratach")
    ]),
    ("Wojciech", "Kielianka", "", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwy Woyciech Kielianka", "Świadek", "Zeznanie o 20 złp")
    ]),
    ("Feliks", "Żyd", "", "Kraśnik", "Wierzyciel w sporze z Jakubem Lisem o ćwierć roli po Kieliance (1682)", [
        w(9, 1682, "Pfidus Judaeus Felix", "Powód", "Ćwierć roli po Kieliance"),
        w(10, 1682, "Pfidus Judaeus Felix", "Powód", "6 złp"),
        w(15, 1682, "Pfidus Judaeus Felix", "Powód / Pozwany", "Proces z Lisem"),
        w(20, 1682, "Pfidus Judaeus Felix", "Powód", "Wyrok na Lisa"),
        w(22, 1682, "Pfidus Judaeus Felix", "Powód", "15 złp"),
        w(23, 1682, "Feliks", "Powód", "Spłata 15 złp")
    ]),
    ("Jakub", "Sobol", "", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwy Jakub Sobol", "Świadek", "Zeznanie o dobrach Bałajowskich")
    ]),
    ("Łukasz", "Cyc", "Zych?", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwy Łukasz Cyc [lub Zych?]", "Świadek", "Zeznanie o Kieliance")
    ]),
    ("Andrzej", "Mucha", "", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwy Andrzej Mucha", "Świadek", "Zeznanie o 6 złp")
    ]),
    ("Maciej", "Cwikiełka", "", "Kraśnik", "Wójt gromadzki, świadek i pozwany przez Łukasza Baranowskiego (1682)", [
        w(9, 1682, "Uczciwy Mathias Cwikiełka Woyt Gromadzki", "Wójt gromadzki / Świadek", "Zeznanie o 20 złp"),
        w(11, 1682, "Hnus Mathias Cwikiełka", "Pozwany", "Ćwierć roli"),
        w(16, 1682, "Hnus Mathias Cwikiełka", "Pozwany", "Dylacja"),
        w(23, 1682, "Hnstus Mathias Cwikiełka", "Pozwany", "Sprawa o ćwierć roli"),
        w(24, 1682, "Cwikiełka", "Strona", "15 złp za ćwierć roli")
    ]),
    ("Krzysztof", "Szada", "", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwy Krzysztof Szada", "Świadek", "Zeznanie o ćwierci roli")
    ]),
    ("Krystyna", "Cwiklina", "", "Kraśnik", "Świadek w sprawie Jakuba Lisa (1682)", [
        w(9, 1682, "Uczciwa Krystyna Cwiklina", "Świadek", "Zeznanie o dwóch zagonach żyta")
    ]),
    ("Jan", "Strzelecki", "", "Kraśnik (okolice)", "Urodzony szlachcic pozywający braci Wardęgów o dług (1682)", [
        w(10, 1682, "Generosus Dnus Joannes Strzelecki", "Powód", "Zatrzymanie pieniędzy")
    ]),
    ("Jakub", "Wardęga", "Wardęski", "Kraśnik", "Syn zmarłego Andrzeja Wardęgi, pozwany o wyderkaf 50 złp przez Konwent (1682–1683)", [
        w(10, 1682, "Hnus Jacobus Wardęski", "Pozwany", "Sprawa ze Strzeleckim"),
        w(17, 1683, "Jakub Wardęga", "Pozwany", "25 złp wyderkafu"),
        w(18, 1683, "Jakub Wardęga", "Pozwany", "Dekret wyderkafowy"),
        w(19, 1683, "Jacobus Wardęski", "Pozwany", "Wyderkaf 50 złp"),
        w(21, 1682, "Hnstus Jacobus Wardęski", "Protestujący", "Cyrograf Magierowskiego"),
        w(24, 1682, "Jacobus Wardęski", "Powód", "50 złp przeciw Magierowskiemu")
    ]),
    ("Wojciech", "Wardęga", "Wardęski", "Kraśnik", "Syn zmarłego Andrzeja Wardęgi, pozwany o wyderkaf 50 złp przez Konwent (1682–1683)", [
        w(10, 1682, "Hnus Albertus Wardęski", "Pozwany", "Sprawa ze Strzeleckim"),
        w(17, 1683, "Woyciech Wardęga", "Pozwany", "25 złp wyderkafu"),
        w(18, 1683, "Woyciech Wardęga", "Pozwany", "Dekret wyderkafowy"),
        w(19, 1683, "Albertus Wardęski", "Pozwany", "Wyderkaf i trzy ćwierci żyta"),
        w(21, 1682, "Hnstus Albertus Wardęski", "Protestujący", "Cyrograf Magierowskiego"),
        w(24, 1682, "Albertus Wardęski", "Powód", "50 złp przeciw Magierowskiemu")
    ]),
    ("Łukasz", "Baranowski", "", "Kraśnik", "Powód przeciw Maciejowi Cwikiełce o ćwierć roli (1682)", [
        w(11, 1682, "Lucas Baranowski", "Powód", "Ćwierć roli"),
        w(16, 1682, "Lucas Baranowski", "Powód", "Dylacja"),
        w(23, 1682, "Lucas Baranowski", "Powód", "Dekret"),
        w(24, 1682, "Baranowski", "Powód", "15 złp za ćwierć roli")
    ]),
    ("Filip", "Zrok", "Trok?", "Kraśnik", "Pozwany przez Żyda Lendera o korzec żyta (1682)", [
        w(11, 1682, "Phlobus [lub Filip?] Zrok [lub Trok?]", "Pozwany", "Korzec żyta")
    ]),
    ("Wojciech", "Ligon", "Pigon?", "Kraśnik", "Pozwany przez zakrystiana konwentu o wosk z pasieki (1682)", [
        w(11, 1682, "Hnus Albertus Ligon [lub Pigon?]", "Pozwany (kontumacja)", "Wosk z pasieki")
    ]),
    ("Stanisław", "Grabarczyk", "Rybarczyk?", "Kraśnik", "Powód w sprawie o krzywdy przeciw Stanisławowi Droberczykowi (1682)", [
        w(11, 1682, "Hnus Stanislaus Grabarczyk [lub Rybarczyk?]", "Powód", "Sprawa o krzywdy")
    ]),
    ("Stanisław", "Droberczyk", "Drobowczyk?", "Kraśnik", "Pozwany o krzywdy przez Stanisława Grabarczyka (1682)", [
        w(11, 1682, "Stanislaus Droberczyk [lub Drobowczyk?]", "Pozwany", "Sprawa o krzywdy")
    ]),
    ("Stanisław", "Piasecki", "", "Kraśnik", "Mieszczanin protestujący przeciw Wawrzyńcowi Grzyńskiemu o chłopca do rzemiosła (1682)", [
        w(12, 1682, "Hnus Stanislaus Piasecki", "Protestujący", "Chłopiec do rzemiosła i najście domu"),
        w(13, 1682, "Hnus Stanislaus Piasecki", "Protestujący", "Dublet")
    ]),
    ("Wawrzyniec", "Grzyński", "Grzymski?", "Kraśnik", "Oskarżony przez Stanisława Piaseckiego o najście domu (1682)", [
        w(12, 1682, "Hnus Laurentius Grzyński [lub Grzymski?]", "Pozwany", "Sprawa o chłopca"),
        w(13, 1682, "Hnus Laurentius Grzyński", "Pozwany", "Dublet")
    ]),
    ("Gerszko", "Żyd", "Gersko", "Kraśnik", "Powód przeciw Wojciechowi Kogajowi (1682)", [
        w(12, 1682, "Pfidus Gersko [Gerszko]", "Powód", "Dylacja"),
        w(13, 1682, "Pfidus Gersko", "Powód", "Dublet")
    ]),
    ("Wojciech", "Kogaj", "Krogaj?", "Kraśnik", "Pozwany przez Żyda Gerszka (1682)", [
        w(12, 1682, "Hnus Albertus Kogaj [lub Krogaj?]", "Pozwany", "Sprawa z Gerszkiem"),
        w(13, 1682, "Hnus Albertus Kogaj", "Pozwany", "Dublet")
    ]),
    ("Jan", "Kot", "", "Dzierzkowice", "Pracowity ze wsi Dzierzkowice protestujący przeciw małżonce Marcina Sitarskiego o pobicie (1682)", [
        w(12, 1682, "Labor. Joannes Kot de Villa Dzierzkowice", "Protestujący", "Pobicie w domu Sitarskiego"),
        w(13, 1682, "Labor. Joannes Kot", "Protestujący", "Dublet")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Powód w sprawie przeciw Jakubowi Wadowskiemu o ziemię (1682)", [
        w(12, 1682, "Hnus Stanislaus Nawrocki", "Powód", "Sprawa o ziemię"),
        w(13, 1682, "Hnus Stanislaus Nawrocki", "Powód", "Dublet")
    ]),
    ("Jakub", "Wadowski", "Wardęski?", "Kraśnik", "Pozwany przez Stanisława Nawrockiego o ziemię (1682)", [
        w(12, 1682, "Hnus Jacobus Wadowski [lub Wardęski?]", "Pozwany", "Sprawa o ziemię"),
        w(13, 1682, "Hnus Jacobus Wadowski", "Pozwany", "Dublet")
    ]),
    ("Stanisław", "Babrawski", "", "Kraśnik", "Pozwany przez siostrę Babrawską o utrzymanie matki i krowę w arendzie (1682)", [
        w(14, 1682, "Stanislaus Babrawski", "Pozwany", "Spór rodzinny o arendę")
    ]),
    ("Wojciech", "Fox", "", "Kraśnik", "Powód z Stanisławem Pieszkowicem przeciw Dorocie Grochowej o 5 złp (1682)", [
        w(14, 1682, "Hnus Albertus Fox", "Powód", "5 złp")
    ]),
    ("Stanisław", "Pieszkowic", "Pieszkowski?", "Kraśnik", "Powód z Wojciechem Foxem przeciw Dorocie Grochowej o 5 złp (1682)", [
        w(14, 1682, "Stanislaus Pieszkowic [lub Pieszkowski?]", "Powód", "5 złp")
    ]),
    ("Dorota", "Groch", "", "Kraśnik", "Wdowa po Józefie Grochu pozwana o 5 złp (1682)", [
        w(14, 1682, "Hnsta Dorothea olim Consors Josephi Groch", "Pozwana", "5 złp")
    ]),
    ("Jakub", "Woyczik", "Woycik?", "Kraśnik", "Powód w sprawie o pobicie przeciw Tomaszowi Szamborskiemu (1682)", [
        w(14, 1682, "Jacobus Woyczik [lub Woycik?]", "Powód", "Sprawa o pobicie")
    ]),
    ("Tomasz", "Szamborski", "Samborski?", "Kraśnik", "Pozwany o pobicie; jego małżonka zawarła ugodę na 6 złp z Wojciechem Woyczikiem (1682–1683)", [
        w(14, 1682, "Thomas Szamborski [lub Samborski?]", "Pozwany", "Sprawa o pobicie"),
        w(19, 1683, "Thomas Szamborski", "Mąż pozwanej", "Ugoda na 6 złp")
    ]),
    ("Stanisław", "Reszka", "", "Kraśnik", "Mieszczanin w sporze z Kazimierzem Rosońskim o chłopca w cechu (1682)", [
        w(14, 1682, "Stanislaus Reszka", "Strona", "Zeznania świadków"),
        w(16, 1682, "Stanislaus Reszka", "Powód", "Dekret przeciw Rosońskiemu")
    ]),
    ("Szymonowa", "Dzierżanowski", "Dzierżanka?, Dzierżanowska?", "Kraśnik", "Świadek ze strony Stanisława Reszki (1682)", [
        w(14, 1682, "Szymonowa Dzierżanka [lub Dzierżanowska?]", "Świadek", "Zeznanie o bójce")
    ]),
    ("Kazimierz", "Rosoński", "Roznoski?", "Kraśnik", "Skazany za bezprawne przyjęcie chłopca do cechu bez zgody cechmistrzów (1682)", [
        w(14, 1682, "Kazimierz Rosoński", "Wzmiankowany", "Bicie chłopca"),
        w(16, 1682, "Casimirus Rosoński [lub Roznoski?]", "Pozwany / Skazany", "Dekret o dyscyplinie cechowej")
    ]),
    ("Maryna", "Kowalczyk", "Kowalczykówna?", "Kraśnik", "Świadek ze strony Stanisława Reszki (1682)", [
        w(14, 1682, "Marina Kowalczykowa [lub Kowalczykówna?]", "Świadek", "Zeznanie")
    ]),
    ("Paweł", "Socha", "", "Kraśnik", "Powód w sprawie o arendę ćwierci roli za 20 złp (1682)", [
        w(15, 1682, "Paulus Socha", "Powód", "20 złp za ćwierć roli"),
        w(23, 1682, "Paulus Socha", "Powód", "Sprawa z Szadzikiem")
    ]),
    ("Stanisław", "Derka", "", "Kraśnik", "Pozwany przez Pawła Sochę o ćwierć roli (1682)", [
        w(15, 1682, "Stanislaus Derka", "Pozwany", "Arenda ćwierci roli")
    ]),
    ("Jan", "Chudzik", "Chudek?", "Kraśnik", "Powód przeciw Jakubowi Liszce (1682)", [
        w(15, 1682, "Joannes Chudzik [lub Chudek?]", "Powód", "Dekret")
    ]),
    ("Jakub", "Liszka", "Lisek?", "Kraśnik", "Pozwany przez Jana Chudzika (1682)", [
        w(15, 1682, "Jacobus Liszka [lub Lisek?]", "Pozwany", "Dekret")
    ]),
    ("Wojciech", "Hominek", "Kominek?", "Kraśnik", "Poszkodowany w obdukcji ran pleców i ręki (1682)", [
        w(15, 1682, "Albertus Hominek [lub Kominek?]", "Poszkodowany", "Obdukcja ran")
    ]),
    ("Jan", "Koplen", "Kopten?", "Kraśnik", "Powód z Stefanem Okunem przeciw Sebastianowi Jasiewicowi o 4 gr (1682)", [
        w(16, 1682, "Lab. Joannes Koplen [lub Kopten?]", "Powód", "Zguba 4 groszy")
    ]),
    ("Stefan", "Okun", "", "Kraśnik", "Powód z Janem Koplenem przeciw Sebastianowi Jasiewicowi o 4 gr (1682)", [
        w(16, 1682, "Stephanus Okun", "Powód", "Zguba 4 groszy")
    ]),
    ("Sebastian", "Jasiewic", "", "Kraśnik", "Pozwany o zgubę 4 groszy (1682)", [
        w(16, 1682, "Sebastianus Jasiewic", "Pozwany", "4 grosze")
    ]),
    ("Zofia", "Winiarz", "Winiarka?, Winiarzowa?", "Kraśnik", "Protestująca przeciw Zofii Babie o zniewagi słowne (1682)", [
        w(16, 1682, "Sophia Winiarka [lub Winiarzowa?]", "Protestująca", "Zniewagi słowne")
    ]),
    ("Zofia", "Baba", "", "Kraśnik", "Pozwana przez Zofię Winiarkę o zniewagi (1682)", [
        w(16, 1682, "Sophia Baba", "Pozwana", "Zniewagi słowne")
    ]),
    ("Jan", "Strzelowski", "", "Kraśnik", "Organista i plenipotent Konwentu Kraśnickiego w sprawie wyderkafu Wardęgów (1683)", [
        w(17, 1683, "Sławetny Pan Strzelowski Organista Plenipotent", "Organista / Plenipotent", "Wyderkaf 50 złp"),
        w(19, 1683, "Jan Strzelowski Plenipotent", "Plenipotent Konwentu", "Wyderkaf 50 złp")
    ]),
    ("Andrzej", "Wardęga", "", "Kraśnik", "Zmarły przedmieszczanin kraśnicki, ojciec Jakuba i Wojciecha (wzm. 1683)", [
        w(17, 1683, "niegdy Uczciwy Andrzey Wardęga Przedmieszczanin", "Zmarły ojciec", "Spadek obciążony wyderkafem 50 złp")
    ]),
    ("Wojciech", "Woyczik", "Woycik?", "Kraśnik", "Powód w sprawach o oranie na Budzynku i ugodę na 6 złp (1683)", [
        w(19, 1683, "Albertus Woyczik [lub Woycik?]", "Powód", "Oranie na Budzynku i ugoda")
    ]),
    ("Wojciech", "Boroński", "Borowski?", "Kraśnik", "Pozwany o przedpłacenie za oranie na Budzynku (1683)", [
        w(19, 1683, "Albertus Boroński [lub Borowski?]", "Pozwany", "Oranie na Budzynku")
    ]),
    ("Grzegorz", "Szadzik", "", "Podlesie (Kraśnik)", "Sukcesor wyderkafu (1683) oraz sprzedający chałupkę z ogrodem na Podlesiu z żoną Agnieszką za 66 złp (1682)", [
        w(20, 1682, "Grzegorz Szadzik", "Sukcesor wyderkafu", "Czynsz 50 złp"),
        w(25, 1682, "Hnstus Gregorius Szadzik", "Sprzedający / Kwitujący", "66 złp za chałupkę na Podlesiu")
    ]),
    ("Wawrzyniec", "Kielianek", "", "Kraśnik", "Sukcesor dóbr obciążonych wyderkafem Konwentu (1682)", [
        w(20, 1682, "Wawrzyniec Kielianek", "Sukcesor wyderkafu", "Czynsz 50 złp")
    ]),
    ("Maciej", "Kowalik", "", "Kraśnik", "Powód i nabywca gruntu na Zarasowie od Grzegorza Wolaka za 12 złp (1682)", [
        w(20, 1682, "Mathias Kowalik", "Powód", "Zasianie 3 zagonów na Zarasowie"),
        w(21, 1682, "Maciej Kowalik", "Nabywca", "12 złp za grunt na Zarasowie")
    ]),
    ("Grzegorz", "Wolak", "", "Kraśnik", "Pozwany i ustępujący z gruntu na Zarasowie za 12 złp (1682)", [
        w(20, 1682, "Hnus Gregorius Wolak", "Pozwany", "Spór o grunt na Zarasowie"),
        w(21, 1682, "Grzegorz Wolak", "Ustępujący", "12 złp")
    ]),
    ("Stanisław", "Magierowski", "", "Kraśnik", "Strona sporu z braćmi Wardęgami o 50 złp wyderkafu (1682)", [
        w(21, 1682, "Hnstus Stanislaus Magierowski", "Pozwany", "Cyrograf na 50 złp"),
        w(24, 1682, "Stanislaus Magierowski", "Pozwany", "50 złp")
    ]),
    ("Jakub", "Sobacki", "", "Kraśnik", "Świadek w sprawie Gołębia o parę wołów (1682)", [
        w(21, 1682, "Jakub Sobacki", "Świadek", "Zeznanie o wołach")
    ]),
    ("Aleksander", "Bleib", "Plewka?", "Stróża", "Świadek ze wsi Stróża w sprawie Gołębia o dług za woły (1682)", [
        w(21, 1682, "Alexander Bleib [lub Plewka?] de Villa Stróża", "Świadek", "Zeznanie o długu za woły")
    ]),
    ("Katarzyna", "Gołąb", "Gołębiowa", "Kraśnik", "Powódka przeciw Zofii Kondupce o dług za woły (1682)", [
        w(22, 1682, "Catharina Gołębiowa", "Powódka", "Dług za woły")
    ]),
    ("Zofia", "Kondupka", "Kondupkowa?", "Kraśnik", "Pozwana przez Katarzynę Gołębiową o dług za woły (1682)", [
        w(22, 1682, "Sophia Kondupka [lub Kondupkowa?]", "Pozwana", "Dług za woły")
    ]),
    ("Zofia", "Dzierżkowa", "Dzierżanowska?", "Kraśnik", "Pozwana nakazem zapłaty 12 złp Pawłowi Słonkowskiemu (1682)", [
        w(22, 1682, "Sophia Dzierżkowa [lub Dzierżanowska?]", "Pozwana / Dłużniczka", "12 złp dla Słonkowskiego")
    ]),
    ("Paweł", "Słonkowski", "", "Kraśnik", "Sławetny mieszczanin otrzymujący 12 złp od Zofii Dzierżkowej (1682)", [
        w(22, 1682, "Fmtus Paulus Słonkowski", "Wierzyciel", "12 złp")
    ]),
    ("Stanisław", "Szadzik", "", "Kraśnik", "Pozwany przez Sochę, Jajczyka i Zofię Lisową (1682)", [
        w(23, 1682, "Stanislaus Szadzik", "Pozwany", "Ćwierć roli i opieka"),
        w(24, 1682, "Stanislaus Szadzik", "Powód", "Świadectwo Kaspra Świstka")
    ]),
    ("Kasper", "Świstek", "", "Podlesie (Kraśnik)", "Uczciwy świadek (lat ok. 60) zeznający o dawnym podziale ról na Podlesiu (1682)", [
        w(24, 1682, "Uczciwy Kasper Świstek", "Świadek (lat 60)", "Podział ról na Podlesiu")
    ]),
    ("Michał", "Bernak", "", "Podlesie (Kraśnik)", "Zmarły gospodarz na Podlesiu (wzmiankowany 1682)", [
        w(24, 1682, "nieboszczyk Michał Bernak", "Zmarły", "Dawny podział ról")
    ]),
    ("Ubald", "Janaszkowic", "", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki (1682)", [
        w(24, 1682, "D. Ubaldus Janaszkowic Advocatus et Judex Ord.", "Wójt", "Limitacja sądów"),
        w(25, 1682, "Woyt Ubald Janaszkowic", "Wójt", "Kwitacja Szadzika na 66 złp")
    ]),
    ("Sebastian", "Świderski", "", "Kraśnik", "Szewc protestujący przeciw Stanisławowi Pączkowi o obelgi w cechu i pobicie (1682)", [
        w(25, 1682, "Hnstus Sebastianus Świderski Sutor", "Szewc / Protestujący", "Obdukcja ran szyi i palca")
    ]),
    ("Stanisław", "Pączek", "", "Kraśnik", "Szewc oskarżony o pobicie Sebastiana Świderskiego (1682)", [
        w(25, 1682, "Stanislaus Pączek Sutor", "Szewc / Oskarżony", "Pobicie w gospodzie szewskiej")
    ]),
    ("Agnieszka", "Szadzik", "", "Podlesie (Kraśnik)", "Małżonka Grzegorza Szadzika sprzedająca chałupkę na Podlesiu za 66 złp (1682)", [
        w(25, 1682, "Agnes Consors Gregorii Szadzik", "Sprzedająca", "66 złp za chałupkę na Podlesiu")
    ]),
    ("Andrzej", "Jodłowski", "Godłowski?, Jodłowic?", "Podlesie (Kraśnik)", "Nabywca chałupki z ogrodem na Podlesiu od Szadzików za 66 złp (1682)", [
        w(25, 1682, "Andreas Jodłowski [lub Godłowski / Jodłowic?]", "Nabywca", "66 złp za chałupkę na Podlesiu")
    ]),
    ("Wojciech", "Kominek", "", "Podlesie (Kraśnik)", "Sąsiad chałupki Szadzików na Podlesiu (1682)", [
        w(25, 1682, "Woyciech Kominek", "Sąsiad", "Granica na Podlesiu")
    ]),
    ("Józef", "Kłopotek", "Kłapouch?", "Podlesie (Kraśnik)", "Sąsiad chałupki Szadzików na Podlesiu (1682)", [
        w(25, 1682, "Józef Kłopotek [lub Kłapouch?]", "Sąsiad", "Granica na Podlesiu")
    ]),
    ("Jan", "Piec", "Siwiec?", "Rzeczyca", "Pracowity ze wsi Rzeczycy protestujący przeciw Maciejowi Kubarczukowi (1682)", [
        w(25, 1682, "Labor. Joannes Piec [lub Siwiec?] de Villa Rzeczyca", "Protestujący", "Pobicie syna")
    ]),
    ("Maciej", "Kubarczuk", "Kubarczyk?", "Kraśnik", "Mieszczanin oskarżony o pobicie syna Jana Pieca z Rzeczycy (1682)", [
        w(25, 1682, "Hnstus Mathias Kubarczuk [lub Kubarczyk?] Opid. Crasn.", "Oskarżony", "Pobicie syna Jana Pieca")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part1.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j24_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Zapisano gen_data_j24_part1.json ({len(gen_data)} profili) i CSV.")
