import csv
import json

with open("gen_data_j23_part10.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1678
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
    ("Paweł", "Kamkowski", "[Kamkowic?]", "Kraśnik", "Powód przeciwko Wojciechowi i Janowi Łasom o porękę (1678)", [
        w(251, 1678, "Paulus Kamkowski [lub Kamkowic?]", "Powód", "Oblig na sąd Wojciecha Młynarza")
    ]),
    ("Wojciech", "Łasa", "", "Kraśnik", "Pozwany o porękę i powód przeciw Pielaszkiewiczowi o płótno (1678)", [
        w(251, 1678, "Albertus Łasa", "Pozwany", "Spór z Pawłem Kamkowskim"),
        w(253, 1678, "Albertus Łasa", "Powód", "Spór o płótno konopne")
    ]),
    ("Jan", "Łasa", "", "Kraśnik", "Współpozwany z Wojciechem Łasą o porękę (1678)", [
        w(251, 1678, "Joannes Łasa", "Pozwany", "Spór z Pawłem Kamkowskim")
    ]),
    ("Wojciech", "Młynarz", "", "Kraśnik", "Wzmiankowany w sprawie poręki Kamkowskiego z Łasami (1678)", [
        w(251, 1678, "Wojciech Młynarz", "Wzmiankowany", "Sąd o szkodę")
    ]),
    ("Anna", "Tokarzowa", "", "Kraśnik", "Świadek przysięgły w sprawie gęsi Piotra Kołodzieja (1678)", [
        w(251, 1678, "Anna Tokarzowa", "Świadek", "Zeznanie o gęsiach")
    ]),
    ("Wojciech", "Awsotko", "[Asotko?]", "Kraśnik", "Strona w sprawie z Piotrem Kołodziejem o gęś i szkodę (1678)", [
        w(251, 1678, "Albertus Awsotko [lub Asotko?]", "Wnoszący", "Świadectwo Anny Tokarzowej"),
        w(252, 1678, "Awsotko [lub Asotko?]", "Pozwany", "Przysięga w sporze z Kołodziejem"),
        w(259, 1678, "Awsotko [lub Asotko?]", "Pozwany", "Odesłanie na moderację")
    ]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Mieszczanin, uczestnik sporów o gęś, dług i z Piotrem Winiarzem (1674–1678)", [
        w(251, 1678, "Piotr Kołodziej", "Właściciel gęsi", "Spór z Awsotką"),
        w(252, 1678, "Petrus Kołodziej", "Powód", "Spór z Awsotką"),
        w(259, 1678, "Petrus Kołodziej", "Powód", "Moderacja z Awsotką"),
        w(268, 1674, "Petrus Kołodziej", "Powód", "Pożyczone złote i wóz"),
        w(269, 1674, "Petrus Kołodziej", "Powód / Pozwany", "Spór z P. Winiarzem i Żydem Markiem")
    ]),
    ("Paweł", "Różyński", "Rozyński", "Kraśnik", "Mieszczanin, uczestnik sporów z Kozajem, Strzyżowskim i Konwentem (1674–1678)", [
        w(251, 1678, "Paulus Rozyński", "Protestujący", "Przeciw Wojciechowi Kozajowi"),
        w(263, 1678, "Paulus Rozyński", "Powód", "Spór z Kozajem"),
        w(265, 1678, "Paulus Rozyński", "Protestujący", "Przeciw G. Strzyżowskiemu o syna"),
        w(272, 1674, "Paulus Różyński", "Pozwany", "Wyderkaf Konwentu Kraśnickiego"),
        w(273, 1674, "Paulus Rozyński", "Pozwany", "Manifestacja Konwentu o konia")
    ]),
    ("Wojciech", "Kozaj", "[Kogut?]", "Kraśnik", "Pozwany w protestacjach i sporach Pawła Różyńskiego (1678)", [
        w(251, 1678, "Albertus Kogut [lub Kozaj?]", "Pozwany", "Protestacja P. Różyńskiego"),
        w(263, 1678, "Kozaj [lub Kogut?]", "Pozwany", "Dylacja z Różyńskim")
    ]),
    ("Krystyna", "Ćwiklina", "", "Kraśnik", "Protestująca przeciwko Zofii i Jadwidze oraz Annie Zdebiowej (1678)", [
        w(251, 1678, "Krystyna Ćwiklina", "Protestująca", "Przeciw Zofii Zdebiowej"),
        w(253, 1678, "Chrystyna Ćwiklina", "Powódka", "Przeciw Jadwidze Zdebiowej"),
        w(258, 1678, "Christina Ćwiklina", "Powódka", "Przeciw Annie Zdebiowej")
    ]),
    ("Zofia", "Zdebiowa", "[Zdebkowa?]", "Kraśnik", "Pozwana w protestacji Krystyny Ćwikliny (1678)", [
        w(251, 1678, "Zofia Zdebiowa [lub Zdebkowa?]", "Pozwana", "Protestacja K. Ćwikliny")
    ]),
    ("Adam", "Brodecki", "", "Kraśnik", "Mieszczanin protestujący przeciw Janowi Sobocie o zarzut kradzieży (1678)", [
        w(252, 1678, "Adamus Brodecki Ciuis", "Protestujący", "Zarzut kradzieży na weselu")
    ]),
    ("Jan", "Sobota", "[Sobotka?]", "Kraśnik", "Pozwany przez Adama Brodeckiego o pomówienie na weselu (1678)", [
        w(252, 1678, "Joannes Sobota [lub Sobotka?]", "Pozwany", "Protestacja A. Brodeckiego")
    ]),
    ("Jan", "Łagodka", "[Pogodka?]", "Kraśnik", "Gospodarz wesela wzmiankowanego w protestacji Brodeckiego (1678)", [
        w(252, 1678, "Jan Łagodka [lub Pogodka?]", "Wzmiankowany", "Wesele")
    ]),
    ("Wojciech", "Pawlas", "", "Gościeradów", "Poddany ze wsi Gościeradów, świadek na rzecz Adama Brodeckiego (1678)", [
        w(252, 1678, "Pracowity Wojciech Pawlas ze Wsi Gościeradowa", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Jakub", "Kwaśniczek", "[Kwaśniaczek?]", "Gościeradów", "Poddany ze wsi Gościeradów, świadek na rzecz Adama Brodeckiego (1678)", [
        w(252, 1678, "Pracowity Jakub Kwaśniczek [lub Kwaśniaczek?] ze Wsi Gościeradowa", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Mikołaj", "Żaba", "", "Gościeradów", "Poddany ze wsi Gościeradów, świadek na rzecz Adama Brodeckiego (1678)", [
        w(252, 1678, "Pracowity Mikołaj Żaba ze Wsi Gościeradowa", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Tomasz", "Pikulski", "[Piekielski?]", "Kraśnik", "Protestujący o pobicie syna Wawrzyńca (1678)", [
        w(252, 1678, "Thomasz Pikulski [lub Piekielski?]", "Protestujący", "Pobicie syna Wawrzyńca")
    ]),
    ("Wawrzyniec", "Pikulski", "[Piekielski?]", "Kraśnik", "Syn Tomasza Pikulskiego, pobity (1678)", [
        w(252, 1678, "Laurentius filius Thomae Pikulski", "Poszkodowany", "Pobicie")
    ]),
    ("Anna", "Cześnikowa", "[Czesznikowa?]", "Kraśnik", "Powódka w sporze o ogród z Maciejem Pielaszkiewiczem (1678)", [
        w(253, 1678, "Anna Cześnikowa [lub Czesznikowa?]", "Powódka", "Spór o ogród")
    ]),
    ("Maciej", "Pielaszkiewicz", "[Piekarzkiewicz?]", "Kraśnik", "Rajca kraśnicki, uczestnik sporów o ogród i płótno oraz delegat do obdukcji (1678)", [
        w(253, 1678, "Mathias Pielaszkiewicz [lub Piekarzkiewicz?]", "Pozwany", "Spór o ogród i płótno"),
        w(254, 1678, "Pielaszkiewicz", "Pozwany", "Bójka w ogrodzie Czesznika"),
        w(256, 1678, "Mathiasz Pielaszkiewicz Rajca", "Rajca (obducent)", "Obdukcja na folwarku wójta"),
        w(257, 1678, "Mathiasz Pielaszkiewicz Rajca", "Rajca (obducent)", "Obdukcja Żyda Szmera"),
        w(262, 1678, "Mathias Pielaszkiewicz", "Pozwany", "Spór z wdową Grotkowiczową"),
        w(263, 1678, "Pielaszkiewicz", "Pozwany", "Zeznanie M. Pieliny")
    ]),
    ("Jadwiga", "Zdebiowa", "", "Kraśnik", "Pozwana przez Krystynę Ćwiklinę (1678)", [
        w(253, 1678, "Hedwigis Zdebiowa", "Pozwana", "Spór z K. Ćwikliną")
    ]),
    ("Stanisław", "Czesznik", "Cześnik", "Kraśnik", "Poszkodowany w pobiciu łopatą w ogrodzie przez Pielaszkiewicza (1678)", [
        w(253, 1678, "Stanislaus Czesznik", "Powód", "Inkwizycja pobicia w ogrodzie"),
        w(254, 1678, "Czesznik", "Powód", "Dokończenie inkwizycji")
    ]),
    ("Wojciech", "Zanariski", "[Janaszczyk?]", "Kraśnik", "Świadek na rzecz Stanisława Czesznika (1678)", [
        w(253, 1678, "Albertus Zanariski [lub Janaszczyk?]", "Świadek", "Zeznanie o pobiciu łopatą")
    ]),
    ("Anna", "Kudrelówna", "", "Kraśnik", "Wdowa, powódka przeciw Wojciechowi Birznemu o zabicie wieprzka (1678)", [
        w(254, 1678, "Anna Kudrelowna Vidua", "Powódka", "Zabicie wieprzka"),
        w(259, 1678, "Anna Kudrelowna Vidua", "Powódka", "Wyrok w niestannem")
    ]),
    ("Wojciech", "Birzny", "[Brzęk?]", "Kraśnik", "Skazany za zabicie wieprzka wdowy Anny Kudrelówny (1678)", [
        w(254, 1678, "Albertus Birzny [lub Brzęk?]", "Pozwany", "Zabicie wieprzka na szkodzie"),
        w(259, 1678, "Albertus Birzny", "Skazany", "Wyrok w niestannem")
    ]),
    ("Ubald", "Janaszkowicz", "", "Kraśnik", "Wójt kraśnicki, prowadzący głośny spór z Żydem Szmerem i Starszymi Synagogi (1674–1678)", [
        w(254, 1678, "Ubaldus Janaszkowic Advocatus", "Wójt (protestujący)", "Spór z Żydem Szamerem"),
        w(255, 1678, "Ubald Janaszkowicz Wójt", "Protestujący", "Napaść na folwark i w rynku"),
        w(256, 1678, "Ubald Janaszkowicz Wójt", "Wójt (protestujący)", "Obdukcja chłopca na folwarku"),
        w(257, 1678, "Ubald Janaszkowicz Wójt", "Pozwany w kontrobdukcji", "Obdukcja Żyda Szmera"),
        w(260, 1678, "Ubaldus Janaszkowic Advocatus", "Wójt (protestujący)", "Przeciw Starszym Synagogi"),
        w(261, 1678, "Ubald Janaszkowicz Wójt", "Wójt (protestujący)", "Skarga na udanie się do Turobina"),
        w(263, 1678, "Ubald Janaszkowicz Wójt", "Wójt", "Deputacja na obdukcję młynarza ze Stróży"),
        w(274, 1674, "Ubaldus Janaszkowicz Advocatus", "Wójt (powód)", "Spór o 40 złp z J. Pałuskową")
    ]),
    ("Szmer", "Krawiec Żyd", "Szamer, [Szmerowki?], [Szamerowki?]", "Kraśnik", "Krawiec żydowski w ostrym konflikcie z wójtem Ubaldem Janaszkowiczem (1678)", [
        w(254, 1678, "Szamer [lub Szmer?] Judeus", "Pozwany", "Protestacja wójta"),
        w(255, 1678, "Szamer Żyd", "Pozwany", "Pobicie chłopca na folwarku"),
        w(256, 1678, "Szamer Żyd", "Pozwany", "Obdukcja ran pobitych"),
        w(257, 1678, "Szmer Krawiec Judeus", "Poszkodowany (w kontrobdukcji)", "Rany na lewym biodrze"),
        w(261, 1678, "Szmer Żyd", "Wzmiankowany", "Protestacja przeciw Starszym Synagogi")
    ]),
    ("Paweł", "Chmarowic", "", "Kraśnik", "Rajca przysięgły kraśnicki, obducent i uczestnik spraw majątkowych (1674–1678)", [
        w(256, 1678, "Paweł Chmarowic Rajca", "Rajca (obducent)", "Obdukcja na folwarku wójta"),
        w(272, 1674, "Paulus Chmarowic", "Powód", "Spór ze Skowrońskim"),
        w(273, 1674, "Paulus Chmarowic Consul", "Rajca (powód)", "Kontumacja na Baltazara")
    ]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Ławnik i rajca kraśnicki, delegat do obdukcji ran (1678)", [
        w(256, 1678, "Jan Chobelewski Ławnik", "Ławnik (obducent)", "Obdukcja na folwarku wójta"),
        w(257, 1678, "Jan Chobelewski Rajca", "Rajca (obducent)", "Obdukcja Żyda Szmera"),
        w(263, 1678, "Jan Chobelewski Ławnik", "Ławnik (obducent)", "Obdukcja młynarza ze Stróży")
    ]),
    ("Sebastian", "Bałuszowic", "", "Kraśnik", "Ławnik przysięgły kraśnicki, częsty delegat do wizji i obdukcji (1674–1678)", [
        w(256, 1678, "Sebastian Bałuszowic Ławnik", "Ławnik (obducent)", "Obdukcja na folwarku wójta"),
        w(262, 1678, "Sebastian Bałuszowic Ławnik", "Ławnik (obducent)", "Obdukcja J. Sosnowskiego"),
        w(263, 1678, "Sebastian Bałuszowic Ławnik", "Ławnik (obducent)", "Obdukcja młynarza ze Stróży"),
        w(270, 1674, "Sebastian Bałuszowic Ławnik", "Ławnik (wizja)", "Wizja ogrodu i ran syna Foxa")
    ]),
    ("Paweł", "Słowikowski", "", "Kraśnik", "Ławnik przysięgły kraśnicki, delegat do obdukcji ran (1678)", [
        w(256, 1678, "Paweł Słowikowski Ławnik", "Ławnik (obducent)", "Obdukcja na folwarku wójta"),
        w(262, 1678, "Paweł Słowikowski Ławnik", "Ławnik (obducent)", "Obdukcja J. Sosnowskiego")
    ]),
    ("Wojciech", "Dziwanowski", "", "Kraśnik", "Pisarz przysięgły kraśnicki (1678)", [
        w(256, 1678, "Wojciech Dziwanowski Pisarz Przys.", "Pisarz (obducent)", "Obdukcja na folwarku wójta"),
        w(257, 1678, "Wojciech Dziwanowski Pisarz Przys.", "Pisarz (obducent)", "Obdukcja Żyda Szmera")
    ]),
    ("Jakub", "Sobieszowski", "[Skibowski?]", "Kraśnik", "Podstarości kraśnicki obecny przy obdukcji Żyda Szmera (1678)", [
        w(257, 1678, "Jakub Sobieszowski [lub Skibowski?] Podstarości", "Podstarości", "Obdukcja Żyda Szmera")
    ]),
    ("Tomasz", "Pański", "Paźkiewicz, [Paśkiewicz?]", "Kraśnik", "Ławnik kraśnicki, uczestnik sporu z Częstochowiczem i świadek wójtowski (1674–1678)", [
        w(257, 1678, "Thomas Paźkiewicz Ławnik", "Ławnik (obducent)", "Obdukcja Żyda Szmera"),
        w(271, 1674, "Thomas Paźkiewic [lub Paśkiewic?]", "Pozwany", "Spór z Częstochowiczem"),
        w(275, 1674, "Tomasz Paźkiewicz", "Ratujący", "Interwencja przy dobyciu szabli")
    ]),
    ("Wawrzyniec", "Zychowicz", "", "Kraśnik", "Krawiec (sartor), uczestnik sporu z szewcem Oleśkim i świadek bójki (1674–1678)", [
        w(258, 1678, "Laurentius Zychowic Sartor", "Krawiec (protestujący)", "Przeciw szewcowi Oleśkiemu"),
        w(262, 1678, "Laurentius Zychowicz", "Pozwany", "Wyrok 20 gr [?] nakładów"),
        w(274, 1674, "Wawrzyniec Zychowicz", "Świadek tła", "Bójka w domu Żyda Moszka")
    ]),
    ("Wojciech", "Oleśki", "[Olecki?]", "Kraśnik", "Szewc (sutor), uczestnik sporu z krawcem Wawrzyńcem Zychowiczem (1678)", [
        w(258, 1678, "Albertus Oleśki [lub Olecki?] Sutor", "Szewc (pozwany)", "Protestacja W. Zychowicza"),
        w(262, 1678, "Albertus Oleśki", "Powód", "Spór z W. Zychowiczem")
    ]),
    ("Anna", "Zdebiowa", "", "Kraśnik", "Żona Adama Zdeba, pozwana przez Krystynę Ćwiklinę (1678)", [
        w(258, 1678, "Anna Zdebiowa consors Adami Zdeb", "Pozwana", "Spór z K. Ćwikliną")
    ]),
    ("Tomasz", "Tkaczyk", "", "Kraśnik", "Powód przeciw Tomaszowi Kozajowi o pobicie (1678)", [
        w(258, 1678, "Thomas Tkaczyk", "Powód", "Wyrok o pobicie")
    ]),
    ("Tomasz", "Kozaj", "[Kogut?]", "Kraśnik", "Pozwany o pobicie przez Tomasza Tkaczyka (1678)", [
        w(258, 1678, "Thomas Kozaj [lub Kogut?]", "Pozwany", "Nakłady i grzywny")
    ]),
    ("Grzymek", "(nieznany z imienia)", "[Grzegorz?]", "Kraśnik", "Rozjemca w sporze Piotra Kołodzieja z Awsotką (1678)", [
        w(259, 1678, "Grzymek [lub Grzegorz?]", "Rozjemca", "Moderacja szkody")
    ]),
    ("Marcin", "Rymarczyk", "", "Kraśnik", "Przedmieszczanin, świadek o arendzie łąki i w sporze Bartoszka z Wilkiem (1678)", [
        w(260, 1678, "Martinus Rymarczyk Ante Oppid.", "Świadek", "Arenda łąki Dudkowskiej w 1677 r."),
        w(265, 1678, "Marcin Rymarczyk Przedm.", "Świadek", "Sprawa młynarza Wilka")
    ]),
    ("Jakub", "Sosnowski", "", "Kraśnik", "Sługa radziecki (bedellus), pobity przez Kacpra Ciesielczyka (1678)", [
        w(262, 1678, "Jacobus Sosnowski Bedellus", "Sługa radziecki (poszkodowany)", "Obdukcja ran krwawych")
    ]),
    ("Kacper", "Ciesielczyk", "[Calikowski?]", "Kraśnik", "Oskarżony o pobicie sługi radzieckiego Jakuba Sosnowskiego (1678)", [
        w(262, 1678, "Kacper Ciesielczyk [lub Calikowski?]", "Sprawca pobicia", "Pobicie sługi Sosnowskiego")
    ]),
    ("Grotkowiczowa", "(nieznana z imienia)", "[Grochowa?]", "Kraśnik", "Wdowa, powódka przeciw Maciejowi Pielaszkiewiczowi (1678)", [
        w(262, 1678, "Vidua Grotkowiczowa [lub Grochowa?]", "Powódka", "Dylacja na świadków")
    ]),
    ("Anna", "Zybora", "[Zychowiczówna?]", "Kraśnik", "Małoletnia dziewczyna, świadek na rzecz Macieja Pielaszkiewicza (1678)", [
        w(262, 1678, "Anna córka Zybory [lub Zychowicza?] małoletnia", "Świadek", "Zeznanie bez przysięgi")
    ]),
    ("Maryna", "Pielina", "[Pielaszkiewiczowa?]", "Kraśnik", "Świadek w sprawie swaru w ogrodzie Cześnikowej (1678)", [
        w(263, 1678, "Maryna Pielina [lub Pielaszkiewiczowa?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Błażej", "(młynarz ze Stróży)", "", "Stróża", "Młynarz ze wsi Stróży, którego rany krwawe obdukowano w Kraśniku (1678)", [
        w(263, 1678, "Blasius Molitor de Villa Stróża", "Poszkodowany", "Obdukcja ran głowy i skroni")
    ]),
    ("Augustyn", "Dojaraski", "[Bojarowski?]", "Kraśnik", "Ojciec zakonny, prezydent Bractwa Różańcowego dochodzący 50 złp wyderkafu (1678)", [
        w(263, 1678, "Pater Augustinus Dojaraski [lub Bojarowski?]", "Prezydent Bractwa Różańcowego", "50 złp wyderkafu"),
        w(264, 1678, "O. Augustyn", "Prezydent Bractwa Różańcowego", "Dekret spłaty w ratach")
    ]),
    ("Katarzyna", "Zdebkowa", "", "Kraśnik", "Wdowa po Tomaszu Zdebku, zobowiązana do spłaty 50 złp Bractwu Różańcowemu (1678)", [
        w(263, 1678, "Katharina olim Thomae Zdebek", "Pozwana (wdowa)", "50 złp wyderkafu"),
        w(264, 1678, "Katarzyna Zdebkowa", "Dłużniczka", "Raty po 5 złp rocznie")
    ]),
    ("Tomasz", "Zdebek", "", "Kraśnik", "Syn zmarłego Tomasza Zdebka, współdłużnik Bractwa Różańcowego (1678)", [
        w(263, 1678, "Thomas filius Thomae Zdebek", "Pozwany", "50 złp wyderkafu"),
        w(264, 1678, "Tomasz Zdebek", "Dłużnik", "Raty na ćwierci roli")
    ]),
    ("Tomasz", "Zdebek Senior", "", "Kraśnik", "Zmarły mąż Katarzyny, dłużnik Bractwa Różańcowego (przed 1678)", [
        w(264, 1678, "Nieboszczyk Tomasz Zdebek", "Zmarły", "Wyderkaf 50 złp")
    ]),
    ("Wojciech", "Bartoszek", "", "Kraśnik", "Ojciec chłopca pobitego przez młynarza Bartłomieja Wilka (1678)", [
        w(264, 1678, "Albertus Bartoszek", "Powód", "Skarga na młynarza Wilka"),
        w(265, 1678, "Wojciech Bartoszek", "Powód", "Wyrok na młynarza")
    ]),
    ("Bartłomiej", "Wilk", "", "Kraśnik", "Młynarz skazany na klatkę lub 3 grzywny za pobicie syna Bartoszka (1678)", [
        w(264, 1678, "Bartholomeus Wilk Molitor", "Pozwany", "Pobicie syna Bartoszka"),
        w(265, 1678, "Bartłomiej Wilk młynarz", "Skazany", "Klatka lub 3 grzywny winy pańskiej")
    ]),
    ("Zofia", "Surowcowa", "[Surowiecka?]", "Kraśnik", "Świadek w sprawie Wojciecha Bartoszka przeciw młynarzowi Wilkowi (1678)", [
        w(264, 1678, "Zophia Surowcowa [lub Surowiecka?]", "Świadek", "Zajście w ogrodzie młynarzowym"),
        w(265, 1678, "Zofia Surowcowa", "Świadek", "Dokończenie zeznania")
    ]),
    ("Grzegorz", "Strzyżowski", "", "Kraśnik", "Pozwany przez Pawła Różyńskiego o pobicie syna Pawełka (1678)", [
        w(265, 1678, "Gregorius Strzyżowski", "Pozwany", "Protestacja P. Różyńskiego")
    ]),
    ("Pawełek", "Różyński", "Rozyński", "Kraśnik", "Syn Pawła Różyńskiego, pobity w sporze o czapkę (1678)", [
        w(265, 1678, "Pawełek syn Różyńskiego", "Poszkodowany", "Zarzut kradzieży czapki")
    ]),
    ("Walenty", "Rudzieło", "[Rudziło?]", "Łowicz", "Mieszczanin łowicki procesujący się w sprawie spadku po burmistrzu Michale Dubielewiczu (1676)", [
        w(266, 1676, "Valentinus Rudzieło [lub Rudziło?] Ciuis Louiczensis", "Strona", "Spadek po M. Dubielewiczu")
    ]),
    ("Michał", "Dubielewicz", "", "Kraśnik", "Zmarły burmistrz kraśnicki, mąż Zofii Dubielewiczowej (przed 1674/1676)", [
        w(266, 1676, "Michał Dubielewicz", "Zmarły", "Spadek"),
        w(267, 1676, "Michał Dubielewicz Burmistrz Kraśnicki", "Zmarły burmistrz", "Inwentarz pośmiertny"),
        w(269, 1674, "Michał Dubielewicz", "Zmarły", "Spór Walentego Dubielewicza o sukcesję")
    ]),
    ("Wawrzyniec", "Kukla", "", "Kraśnik", "Powód przeciw Józefowi Dziubkowi o ogrody na dożywocie (1676)", [
        w(266, 1676, "Laurentius Kukla", "Powód", "Spór o ogrody")
    ]),
    ("Józef", "Dziubek", "[Działek?]", "Kraśnik", "Pozwany przez Wawrzyńca Kuklę o ogrody (1676)", [
        w(266, 1676, "Josephus Dziubek [lub Działek?]", "Pozwany", "Dylacja na dowód")
    ]),
    ("Andrzej", "Pacyka", "[Hacal?]", "Kraśnik", "Kontumax i świadek wójtowski (1674–1676)", [
        w(266, 1676, "Andreas Pacyka [lub Hacal?]", "Kontumax", "Wpis z 1676 r."),
        w(274, 1674, "Andreas Pacyka [lub Hacal?]", "Świadek", "Bójka w domu Żyda Moszka"),
        w(275, 1674, "Andrzej Pacyka", "Świadek", "Dokończenie zeznania")
    ]),
    ("Andrzej", "Kowalik", "", "Kraśnik", "Kontumax w sprawie sądowej (1676)", [
        w(266, 1676, "Andreas Kowalik", "Kontumax", "Wpis z 1676 r.")
    ]),
    ("Barbara", "Rzepecka", "[Rzegocka?]", "Kraśnik", "Panna wnosząca o wizję rzeczy zabranych po zmarłej babce (1676)", [
        w(266, 1676, "Panna Barbara Rzepecka [lub Rzegocka?]", "Wnosząca", "Wizja rzeczy po babce")
    ]),
    ("Maryna", "Kuźmińska", "[Kuźmiczowa?]", "Kraśnik", "Oskarżona o zabranie spódnicy kamlotowej i szuby po babce (1676)", [
        w(266, 1676, "Maryna Kuźmińska [lub Kuźmiczowa?]", "Pozwana", "Zabór rzeczy spadkowych")
    ]),
    ("Jan", "Łoziński", "[Koziński?]", "Kraśnik", "Ławnik delegowany do wizji rzeczy po babce Barbary Rzepeckiej (1676)", [
        w(266, 1676, "Jan Łoziński [lub Koziński?] Ławnik", "Ławnik (wizja)", "Wizja rzeczy spadkowych")
    ]),
    ("Bartłomiej", "Kaczorowski", "", "Kraśnik", "Delegowany z ławnikiem Łozińskim do wizji rzeczy (1676)", [
        w(266, 1676, "Bartłomiej Kaczorowski", "Deputowany", "Wizja rzeczy spadkowych")
    ]),
    ("Zofia", "Dubielewiczowa", "", "Kraśnik", "Wdowa po burmistrzu Michale Dubielewiczu (1674–1676)", [
        w(267, 1676, "Zofia Dubielewiczowa", "Wdowa", "Inwentarz pośmiertny męża"),
        w(269, 1674, "Małżonka zmarłego Michała Dubielewicza", "Pozwana (wdowa)", "Spór o sukcesję")
    ]),
    ("Stanisław", "Płochocki", "", "Kraśnik", "Wzmiankowany w inwentarzu pośmiertnym burmistrza Dubielewicza (1676)", [
        w(267, 1676, "Stanisław Płochocki", "Wzmiankowany", "Inwentarz Dubielewicza")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Sługa miejski (bedellus) podpisany pod inwentarzem burmistrza Dubielewicza (1676)", [
        w(267, 1676, "Franciscus Barankiewicz Bedellus", "Bedellus", "Inwentarz Dubielewicza")
    ]),
    ("Jan", "Zieleniewski", "[Zieliński?]", "Kraśnik", "Właściciel ogrodu sąsiadującego z gruntem Dubielewicza (1676)", [
        w(267, 1676, "Jan Zieleniewski [lub Zieliński?]", "Sąsiad posesji", "Inwentarz Dubielewicza")
    ]),
    ("Jakub", "Krawczyk", "", "Kraśnik", "Właściciel grządki sąsiadującej z gruntem Dubielewicza (1676)", [
        w(267, 1676, "Jakub Krawczyk", "Sąsiad posesji", "Inwentarz Dubielewicza")
    ]),
    ("Stanisław", "Tokarczyk", "", "Kraśnik", "Wzmiankowany w inwentarzu pośmiertnym burmistrza Dubielewicza (1676)", [
        w(267, 1676, "Stanisław Tokarczyk", "Wzmiankowany", "Inwentarz Dubielewicza")
    ]),
    ("Grzegorz", "Fox", "", "Kraśnik", "Ławnik przysięgły kraśnicki, obducent i strona w procesach z Sukiennikiem oraz Konwentem (1674)", [
        w(268, 1674, "Grzegorz Fox Ławnik", "Ławnik (obducent)", "Obdukcja ran Tokarzowej"),
        w(270, 1674, "Gregorius Fox Scabinus Juratus", "Ławnik (poszkodowany)", "Szkoda w 10 grzędach i pobicie syna"),
        w(271, 1674, "Gregorius Fox Scabinus", "Powód / Pozwany", "Sprawa Sukiennika i wyderkaf Konwentu"),
        w(272, 1674, "Gregorius Fox Scab. Jur.", "Dłużnik", "Wyderkaf Konwentu"),
        w(275, 1674, "Gregorius Fox", "Powód", "Kontumacja na Nowikowskiego")
    ]),
    ("Tokarzowa", "(nieznana z imienia)", "", "Kraśnik", "Wdowa pobita w ogrodzie przez Tomasza Starego Brata (1674)", [
        w(268, 1674, "Tokarzowa Vidua", "Poszkodowana / Powódka", "Obdukcja ran i wyrok")
    ]),
    ("Tomasz", "Starybrat", "[Starosa?]", "Kraśnik", "Skazany za pobicie wdowy Tokarzowej (1674)", [
        w(268, 1674, "Thomas Stary Brat [lub Starosa?]", "Sprawca pobicia", "Wyrok klatki lub grzywny")
    ]),
    ("Piotr", "Sarniakowski", "[Sierakowski?]", "Kraśnik", "Pozwany przez Piotra Kołodzieja o pożyczone złote i wóz (1674)", [
        w(268, 1674, "Petrus Sarniakowski [lub Sierakowski?]", "Pozwany", "Dylacja")
    ]),
    ("Wojciech", "Gajowczyk", "", "Kraśnik", "Powód przeciw Mikołajowi i Wojciechowi Zamojskim o pobicie (1674)", [
        w(268, 1674, "Wojciech Gajowczyk", "Powód", "Wyrok 12 grzywien na Zamojskich")
    ]),
    ("Mikołaj", "Zamojski", "[Zamorski?]", "Kraśnik", "Skazany z synem Wojciechem na 12 grzywien za pobicie W. Gajowczyka (1674)", [
        w(268, 1674, "Mikołaj Zamojski [lub Zamorski?]", "Skazany", "12 grzywien kary")
    ]),
    ("Wojciech", "Zamojski", "[Zamorski?]", "Kraśnik", "Syn Mikołaja Zamojskiego, współskazany za pobicie W. Gajowczyka (1674)", [
        w(268, 1674, "Wojciech syn Mikołaja Zamojskiego", "Skazany", "12 grzywien kary")
    ]),
    ("Jan", "Aganisty", "[Aganisty?]", "Kraśnik", "Powód przeciw Janowi Tokarzowi o miedzę (1674)", [
        w(268, 1674, "Jan Aganisty [?]", "Powód", "Spór o miedzę")
    ]),
    ("Jan", "Tokarz", "", "Kraśnik", "Pozwany przez Jana Aganistego o miedzę (1674)", [
        w(268, 1674, "Jan Tokarz", "Pozwany", "Spór o miedzę")
    ]),
    ("Tomasz", "Wiącek", "", "Kraśnik", "Powód przeciw Piotrowi Maciągowi o zapłatę za robotę (1674)", [
        w(268, 1674, "Thomas Wiącek", "Powód", "Zapłata za robotę")
    ]),
    ("Piotr", "Maciąg", "[Maciasz?]", "Kraśnik", "Pozwany przez Tomasza Wiącka o zapłatę za robotę (1674)", [
        w(268, 1674, "Petrus Maciąg [lub Maciasz?]", "Pozwany", "Zapłata za robotę")
    ]),
    ("Jakub", "Wąsalik", "[Wąsik?]", "Kraśnik", "Świadek na rzecz Piotra Kołodzieja w sporze z Piotrem Winiarzem (1674)", [
        w(269, 1674, "Jakub Wąsalik [lub Wąsik?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Maryna", "Marzanczykowa", "[Mazurczykowa?]", "Kraśnik", "Świadek na rzecz Piotra Kołodzieja w sporze z Piotrem Winiarzem (1674)", [
        w(269, 1674, "Marina Marzanczykowa [lub Mazurczykowa?]", "Świadek", "Zeznanie o obelgach")
    ]),
    ("Zofia", "Skrzypkowa", "", "Kraśnik", "Świadek na rzecz Piotra Kołodzieja w sporze z Piotrem Winiarzem (1674)", [
        w(269, 1674, "Zophia Skrzypkowa", "Świadek", "Zeznanie o sąsiedzkich kłótniach")
    ]),
    ("Piotr", "Winiarz", "", "Kraśnik", "Skazany na 2 niedziele siedzenia i 10 grzywien w sporze z Piotrem Kołodziejem (1674)", [
        w(269, 1674, "Petrus Winiarz", "Skazany", "2 niedziele i 10 grzywien")
    ]),
    ("Marek", "Chaim Żyd", "", "Kraśnik", "Wierzyciel Piotra Kołodzieja i właściciel karczmy (1674)", [
        w(269, 1674, "Marek Judeus", "Powód", "Sprawa o dług Kołodzieja"),
        w(275, 1674, "Marek Chaia Judeus", "Karczmarz", "Burda z Młynarzem Miejskim i 10 talerów")
    ]),
    ("Walenty", "Dubielewicz", "", "Kraśnik", "Brat zmarłego burmistrza Michała Dubielewicza, powód o sukcesję (1674)", [
        w(269, 1674, "Walentinus Dubielewicz", "Powód", "Spór o sukcesję po bracie")
    ]),
    ("Wojciech", "Kuczewic", "[Kuszewic?]", "Kraśnik", "Ławnik przysięgły, delegat do wizji ogrodu i ran syna Grzegorza Foxa (1674)", [
        w(270, 1674, "Wojciech Kuczewic [lub Kuszewic?] Ławnik", "Ławnik (wizja)", "Wizja ogrodu Foxa")
    ]),
    ("Bartosz", "Sukiennik", "", "Kraśnik", "Sukiennik oskarżony z żoną i synem o pobicie syna ławnika Foxa i szkody w ogrodzie (1674)", [
        w(270, 1674, "Bartosz Sukiennik", "Sukiennik (pozwany)", "Szkoda w 10 grzędach i pobicie"),
        w(271, 1674, "Bartosz Sukiennik", "Pozwany", "Dokończenie protestacji Foxa")
    ]),
    ("Katarzyna", "Sukiennica", "", "Kraśnik", "Żona Bartosza Sukiennika, współoskarżona o pobicie syna ławnika Foxa (1674)", [
        w(270, 1674, "Żona Bartosza Sukiennika", "Współoskarżona", "Pobicie syna Foxa"),
        w(271, 1674, "Katarzyna Sukiennica", "Współoskarżona", "Protestacja Foxa")
    ]),
    ("Adam", "Sukiennik", "", "Kraśnik", "Syn Bartosza Sukiennika, współoskarżony o pobicie syna ławnika Foxa (1674)", [
        w(270, 1674, "Syn Bartosza Sukiennika", "Współoskarżony", "Pobicie syna Foxa"),
        w(271, 1674, "Adam syn Bartosza Sukiennika", "Współoskarżony", "Protestacja Foxa")
    ]),
    ("Mateusz", "(służebny Sukiennika)", "", "Kraśnik", "Chłopiec służebny Bartosza Sukiennika wspomniany w protestacji Foxa (1674)", [
        w(271, 1674, "Chłopiec Mathiasz służebny", "Współoskarżony", "Protestacja Foxa")
    ]),
    ("Stanisław", "Częstochowicz", "", "Kraśnik", "Powód przeciw Tomaszowi Paźkiewiczowi (1674)", [
        w(271, 1674, "Częstochowic", "Powód", "Spór z T. Paźkiewiczem")
    ]),
    ("Bartłomiej", "Cudzin", "[Dudzin?]", "Kraśnik", "Pozwany przez Konwent Kraśnicki o zaległy wyderkaf (1674)", [
        w(271, 1674, "Bartholomeus Cudzin [lub Dudzin?]", "Pozwany", "Wyderkaf Konwentu")
    ]),
    ("Stanisław", "Barankiewicz", "[Baranowicz?]", "Kraśnik", "Pozwany przez Konwent Kraśnicki o 30 złp wyderkafu, skazany w niestannem (1674)", [
        w(271, 1674, "Stanislaus Baranowicz [lub Barankiewicz?]", "Pozwany", "30 złp wyderkafu"),
        w(273, 1674, "Stanislaus Barankiewicz", "Kontumax", "Wyderkaf Konwentu")
    ]),
    ("Stanisław", "Sówka", "[Sośka?]", "Kraśnik", "Skazany na zapłatę 6 złp czynszu wyderkafowego dla Konwentu (1674)", [
        w(271, 1674, "Stanislaus Sówka [lub Sośka?]", "Dłużnik", "6 złp wyderkafu")
    ]),
    ("Wojciech", "Raciborkowic", "", "Kraśnik", "Pozwany przez Konwent Kraśnicki o 30 złp wyderkafu (1674)", [
        w(272, 1674, "Albertus Raciborkowic", "Pozwany", "30 złp wyderkafu")
    ]),
    ("Marcin", "Śladowczyk", "[Śledzikowski?]", "Kraśnik", "Pozwany przez Konwent Kraśnicki o 5 złp wyderkafu (1674)", [
        w(272, 1674, "Martinus Śladowczyk [lub Śledzikowski?]", "Pozwany", "5 złp wyderkafu")
    ]),
    ("Skowroński", "(nieznany z imienia)", "[Skowronek?]", "Kraśnik", "Pozwany przez Pawła Chmarowica o dług (1674)", [
        w(272, 1674, "Skowroński [lub Skowronek?]", "Pozwany", "Spór z P. Chmarowicem")
    ]),
    ("Stefan", "Rymarczyk", "", "Kraśnik", "Pozwany przez Konwent Kraśnicki o wyderkaf (1674)", [
        w(272, 1674, "Stephanus Rymarczyk", "Pozwany", "Wyderkaf Konwentu")
    ]),
    ("Baltazar", "Łukaszkowic", "[Katarzynowic?]", "Kraśnik", "Skazany trzykrotnie w niestannem z instancji rajcy Pawła Chmarowica (1674)", [
        w(273, 1674, "Balthazar Łukaszkowic [lub Katarzynowic?]", "Kontumax", "3-krotne niestawiennictwo")
    ]),
    ("Jadwiga", "Pałuskowa", "[Pałuchowa?]", "Kraśnik", "Pozwana przez wójta Ubalda Janaszkowicza o 40 złp (1674)", [
        w(274, 1674, "Jadwiga Pałuskowa [lub Pałuchowa?]", "Pozwana", "Spór o 40 złp")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Rajca/burmistrz kraśnicki, zaatakowany przez Pawła Łozowskiego w domu Żyda Moszka (1674)", [
        w(274, 1674, "Stanislaus Nawrocki Consul", "Rajca (poszkodowany)", "Bójka u Żyda Moszka"),
        w(275, 1674, "Stanisław Nawrocki", "Poszkodowany", "Atak szablą")
    ]),
    ("Moszek", "Żyd", "", "Kraśnik", "Właściciel domu, w którym doszło do bójki Nawrockiego z Łozowskim (1674)", [
        w(274, 1674, "Moszek Judeus", "Gospodarz (tło)", "Bójka w jego domu")
    ]),
    ("Paweł", "Łozowski", "[Łojowski?]", "Kraśnik", "Oskarżony o znieważenie rajcy Stanisława Nawrockiego i dobycie szabli (1674)", [
        w(274, 1674, "Paweł Łozowski [lub Łojowski?]", "Napastnik", "Znieważenie rajcy"),
        w(275, 1674, "Paweł Łozowski", "Napastnik", "Dobycie szabli")
    ]),
    ("Szymon", "Winiarz", "[Pieśkiewicz?]", "Kraśnik", "Gospodarz/strona w sprawie burdy z Młynarzem Miejskim u Marka Chai (1674)", [
        w(275, 1674, "Simon Winiarz [lub Pieśkiewicz?]", "Wnoszący", "Burda z Młynarzem Miejskim")
    ]),
    ("Jakub", "Lisek", "", "Kraśnik", "Podwojski kraśnicki, świadek burdy w karczmie Marka Chai (1674)", [
        w(275, 1674, "Jacobus Lisek Podwojski", "Podwojski (świadek)", "Zeznanie o 10 talerach i młynarzach")
    ]),
    ("Paweł", "Nowikowski", "[Nowicki?]", "Kraśnik", "Kontumax z instancji ławnika Grzegorza Foxa o szkodę w ogrodzie (1674)", [
        w(275, 1674, "Paulus Nowikowski [lub Nowicki?]", "Kontumax", "Szkoda w ogrodzie przez świnie")
    ]),
    ("Agnieszka", "Jurkowa", "[Juskowa?]", "Rzeczyca", "Mieszkanka Rzeczycy, świadek zajścia w karczmie Żyda Marka Chai (1674)", [
        w(275, 1674, "Agnieszka Jurkowa [lub Juskowa?] z Rzeczycy", "Świadek", "Zeznanie pod przysięgą")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, rec in enumerate(gen_data, start=1):
    rec["lp"] = idx

with open("gen_data_j23_part11.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja / Rola", "Warianty nazwiska", "Skany", "Zakres lat", "Liczba wystąpień"])
    for rec in gen_data:
        writer.writerow([
            rec["lp"],
            rec["nazwisko"],
            rec["imie"],
            rec["miejsce"],
            rec["funkcja"],
            rec["wariant_nazwiska"],
            rec["skany_roboczo"],
            rec["zakres_lat"],
            rec["liczba_wystapien"],
        ])

print(f"Zapisano gen_data_j23_part11.json ({len(gen_data)} unikalnych profili) oraz zaktualizowano CSV.")
