#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 (skany #276-#300) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part12.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part11.json i main_data_j26_part12.json.
"""

import csv
import json
import re

with open("gen_data_j26_part11.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part12.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}
by_name_loose = {}
for p in gen_data:
    by_name_loose.setdefault((p["imie"].lower(), p["nazwisko"].lower()), p)


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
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
        min_rok = years[0] if years else 1724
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
        by_name_loose[(imie.lower(), nazwisko.lower())] = rec


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# --- PROFILE ISTNIEJĄCE ORAZ NOWE W PARTII 12 (SKANY #276-#300) ---

merge_or_add("Szymon", "Dudek", "Dudek", "Kraśnik", "Mieszczanin kraśnicki, strona procesu o pobicie (1724)", [
    w(276, "1724", "Szymon Dudek", "Powód", "Sprawa przeciw Janowi Kowalikowi o pobicie i podrapanie (dylacja na świadków)"),
])

merge_or_add("Jan", "Kowalik", "Kowalik", "Kraśnik", "Mieszczanin kraśnicki, pozwany w sprawach o pobicie i ogródek (1724)", [
    w(276, "1724", "Jan Kowalik", "Pozwany", "Sprawa z Szymonem Dudkiem o pobicie i podrapanie"),
    w(290, "1724", "Jan Kowalik", "Były właściciel gruntu", "Wzmianka o gruncie po Janie Kowaliku, za który sekwestrowano pieniądze"),
    w(300, "1724", "Jan Kowalik", "Pozwany", "Spór z Tomichową Wdową o ogródek przed Mikołajem Okoniem"),
])

merge_or_add("Maryanka", "Szymonowiczowa", "Maryanka Szymonowiczowa, Maryanka, Maryanna", "Kraśnik", "Niewierna winiarka i wierzycielka kraśnicka (1724)", [
    w(276, "1724", "Maryanka Szymonowiczowa", "Powódka", "Sprawa przeciw Matyjaszowi Rozyńskiemu i Marcinowej Pankowej o dług fl. 9 (przysięga na rodał)"),
    w(280, "1724", "Maryanka", "Powódka", "Sprawy o długi przeciw Stanisławowi Balasie, Jakubowi Zyskowi (fl. 12) i Janowi Ćwiekowi"),
    w(281, "1724", "Maryanka", "Powódka", "Dylacja z Janem Ćwiekiem oraz wyrok przeciw Jakubowi Trojczakowi (zł 9 gr 8)"),
    w(283, "1724", "Maryanka", "Powódka", "Uzyskanie kontumacji na Janie Żelibie i Marcinowej Kozinie"),
    w(284, "1724", "Maryanka", "Powódka", "Kontumacja na Andrzeju Bogucie"),
    w(293, "1724", "Maryanna Żydówka", "Pozwana", "Sprawa z Pawłem Mazurkiem o dług za kobyłę we dworze (dylacja do powrotu syna ze Gdańska)"),
    w(299, "1724", "Maryanka", "Powódka", "Inkwizycja (zeznanie Andrzeja Sękowicza) oraz proces przeciw Stanisławowi Balasie o wieprza pańskiego i żyto"),
    w(300, "1724", "Maryanka", "Powódka", "Wyrok przeciw Stanisławowi Balasie (zł 15 gr 16) i dylacja przeciw Józefowi Pąkowi"),
])

merge_or_add("Matyjasz", "Rozyński", "Rozyński, Rozynskim", "Kraśnik", "Sławetny mieszczanin kraśnicki, pozwany o dług (1724)", [
    w(276, "1724", "Matyjasz Rozyński", "Pozwany", "Sprawa z Maryanką Szymonowiczową o dług (spłacił fl. 9 gr 15)"),
])

merge_or_add("Marcinowa", "Pankowa", "Pankowa", "Kraśnik", "Pozwana o dług wobec Maryanki Szymonowiczowej (1724)", [
    w(276, "1724", "Marcinowa Pankowa", "Pozwana", "Współpozwana z Matyjaszem Rozyńskim (dała furę za fl. 2 gr 15)"),
])

merge_or_add("Niewierna", "Lachmanowa", "Lachmanowa, Lachmanowa Agrzykowiczowa", "Kraśnik", "Niewierna mieszczanka kraśnicka, powódka o siekierę (1724)", [
    w(277, "1724", "Lachmanowa Agrzykowiczowa", "Powódka", "Sprawa przeciw Wawrzyńcowi Kozłowi o siekierę do rąbania drew (fl. 2)"),
])

merge_or_add("Wawrzyniec", "Kozioł", "Kozioł, Kozłem", "Kraśnik", "Mieszczanin kraśnicki pozwany o siekierę (1724)", [
    w(277, "1724", "Wawrzyniec Kozioł", "Pozwany", "Nakaz zapłaty fl. 2 za zatrzymaną siekierę lub stawienia inkwizycji"),
])

merge_or_add("Józef", "Wiśniowski", "Wiśniowski, Wisniowski", "Lejbregiment JKMci", "Kapral dragonii lejbregimentu JKMci, plenipotent chorążego (1724)", [
    w(277, "1724", "Jozef Wisniowski", "Plenipotent / manifestant", "Manifestacja w imieniu chorążego Felicyjana Piaskowskiego przeciw Judzie Berkowiczowi"),
])

merge_or_add("Felicyjan", "Piaskowski", "Piaskowski", "Lejbregiment JKMci", "Chorąży dragonii lejbregimentu JKMci (1724)", [
    w(277, "1724", "Felicyjan Piaskowski", "Mocodawca", "Wysłanie pełnomocnika przeciw kramarzowi rzeczyckiemu Judzie Berkowiczowi"),
])

merge_or_add("Juda", "Berkowicz", "Juda Berkowicz", "Rzeczyca", "Niewierny kramarz rzeczycki z dóbr Wronowskiego (1724)", [
    w(277, "1724", "Juda Berkowicz", "Pozwany / niestawający", "Oskarżony o niestawiennictwo do przysięgi 9 III 1724 r."),
])

merge_or_add("N. (Pan)", "Wronowski", "Wronowski", "Rzeczyca", "Dziedzic lub posesor dóbr w Rzeczycy (1724)", [
    w(277, "1724", "Wronowski", "Pan dóbr", "Wzmiankowany jako pan dóbr w Rzeczycy, skąd pochodził kramarz Juda Berkowicz"),
])

merge_or_add("Jakub", "Giziński", "Giziński, Gizinski", "Kraśnik", "Sławetny prezydent / rajca miejski kraśnicki (1724)", [
    w(278, "1724", "Jakub Giziński", "Urzędnik (rezydent)", "Prowadzenie inkwizycji obyczajowych przeciw dziewkom służącym u Żydów"),
    w(282, "1724", "Jakub Giziński", "Prezydent", "Instancja w sprawie inkwizycji w karczmie daskowskiej"),
    w(293, "1724", "Jakub Gizinski", "Urzędnik / świadek intromisji", "Uczestnik intromisji roli Młynarczykowskiej"),
])

merge_or_add("Katarzyna", "Luczonka", "Luczonka", "Kraśnik", "Służąca dziewka skazana pod pręgierzem za kontakty z żołnierzami (1724)", [
    w(278, "1724", "Katarzyna Luczonka", "Obwiniona", "Inkwizycja o wzięcie korali od żołnierza w gospodzie u Jankowej"),
    w(279, "1724", "Katarzyna Luczonka", "Skazana", "Wyrok 80 plag pod pręgierzem (i 200 plag z wyświeceniem przy recydywie)"),
])

merge_or_add("Gabryelowa", "Hendlowa", "Hendlowa", "Kraśnik", "Uczciwa kowalka, żona Gabryela Hendla (1724)", [
    w(278, "1724", "Gabryelowa Hendlowa", "Świadek", "Zeznanie o poszukiwaniu dziewki przez żołnierzy i uderzeniu kowala szpadą"),
    w(286, "1724", "Gabryelowa Hendlowa", "Poszkodowana", "Protestacja o skopanie i pobicie przed domem na rynku z dzieckiem na ręku"),
    w(287, "1724", "Gabryelowa", "Poszkodowana", "Zeznanie Dawida Chaimowicza o pobiciu kowalki przez żołnierza"),
    w(288, "1724", "Gabryelowa Hendlowa", "Poszkodowana", "Zeznania Antoniego i Antoniowej Słupskich o awanturze przed gospodą Zoruchowej"),
    w(289, "1724", "Gabryelowa Hendlowa", "Poszkodowana", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
])

merge_or_add("N.", "Jankowa", "Jankowa", "Kraśnik", "Gospodyni gospody w Kraśniku (1724)", [
    w(278, "1724", "Jankowa", "Gospodyni", "W jej gospodzie i komorze żołnierze oraz chorąży spotykali się ze służącymi dziewkami"),
])

merge_or_add("Marcin", "Uczeń Gabryelów", "Marcin", "Kraśnik", "Czeladnik / uczeń kowalski u Gabryela Hendla (1724)", [
    w(278, "1724", "Mar. Uczeń Gabryelow", "Świadek", "Potwierdzenie zeznań Gabryelowej Hendlowej o żołnierzach"),
])

merge_or_add("Maryna", "Strażnikówka", "Strażnikówka, Strażnikowka", "Kraśnik", "Służąca dziewka obwiniona o pijaństwo z synem zaciężnym (1724)", [
    w(278, "1724", "Maryna Strażnikowka", "Obwiniona", "Skarga Wojciechowej Czosnkowiczowej o pijaństwo i obelgi"),
])

merge_or_add("Wojciechowa", "Czosnkowiczowa", "Czosnkowiczowa", "Kraśnik", "Mieszczka kraśnicka skarżąca służącą Marynę Strażnikówkę (1724)", [
    w(278, "1724", "Woyciechowa Czosnkowiczowa", "Skarżąca", "Oskarżenie Maryny Strażnikówki w trakcie inkwizycji obyczajowej"),
])

merge_or_add("Zośka", "Dziadówna", "Dziadówna, Dziadowna", "Kraśnik", "Służąca dziewka skazana pod pręgierz na 100 rózg (1724)", [
    w(278, "1724", "Zoska Dziadowna", "Obwiniona", "Zeznanie Gabryela Hendla o piciu wódki z Matyjaszem Woźnicą za fl. 4"),
    w(279, "1724", "Zoska Dziadowna", "Skazana", "Wyrok pod pręgierz i wymierzenie 100 rózg"),
])

merge_or_add("Gabryel", "Hendel", "Hendel", "Kraśnik", "Sławetny kowal kraśnicki (1724)", [
    w(278, "1724", "Gabryel Hendel", "Świadek", "Zeznanie przeciw Zośce Dziadównie i Matyjaszowi Woźnicy"),
    w(286, "1724", "Gabryel Hendel", "Protestant", "Protestacja w imieniu swoim i żony o pobicie przez żołnierza"),
    w(287, "1724", "Gabryel Hendel", "Instygator inkwizycji", "Przesłuchanie świadków w sprawie pobicia żony"),
])

merge_or_add("Matyjasz", "Woźnica", "Woźnica", "Kraśnik", "Woźnica kraśnicki wzmiankowany w inkwizycji obyczajowej (1724)", [
    w(278, "1724", "Matyasz Woźnica", "Uczestnik zajścia", "Przychodził z Zośką Dziadówną do domu Gabryela Hendla na wódkę"),
])

merge_or_add("Herszek", "Cyrulik", "Herszek Cyrulik", "Kraśnik", "Niewierny cyrulik kraśnicki zatrudniający chrześcijańską służącą (1724)", [
    w(278, "1724", "Herszek Cyrulik", "Pracodawca", "Jego służąca dziewka widywana u Jankowej z żołnierzem"),
    w(279, "1724", "Herszek Cyrulik", "Wzmiankowany", "Nakaz sądu, by jego dziewka odeszła do służby u katolika pod karą 50 plag"),
])

merge_or_add("N.", "Berek", "Berek", "Kraśnik", "Niewierny świadek w inkwizycji obyczajowej (1724)", [
    w(278, "1724", "Berek", "Świadek", "Widział dziewki służące w komorze u Jankowej z chorążym i żołnierzem"),
])

merge_or_add("Matyjasz", "Nagórny", "Nagórny", "Kraśnik", "Uczciwy mieszczanin kraśnicki protestujący przeciw Janowi Morelowi (1724)", [
    w(280, "1724", "Matyasz Nagorny", "Protestant", "Videnda protestationis o zniewagę słowami nieuczciwymi w niedzielę"),
])

merge_or_add("Jan", "Morel", "Morel", "Kraśnik", "Sławetny mieszczanin kraśnicki pozwany o zniewagę (1724)", [
    w(280, "1724", "Jan Morel", "Pozwany", "Oskarżony o zniewagę słowną Matyjasza Nagórnego"),
])

merge_or_add("Stanisław", "Balasa", "Balasa", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany przez Maryankę (1724)", [
    w(280, "1724", "Stanisław Balasa", "Pozwany", "Sprawa z Maryanką o kocioł pański, korce i dług (dylacja)"),
    w(299, "1724", "Stanisław Balasa", "Pozwany", "Proces z Maryanką o wieprza pańskiego (zł 12), słód i ćwierć żyta"),
    w(300, "1724", "Stanisław Balasa", "Pozwany / skazany", "Wyrok na zł 15 gr 16 w dwóch ratach oraz kara zł 2 i 2 dni więzienia"),
])

merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "Sławetny mieszczanin kraśnicki, strona licznych spraw o długi (1724)", [
    w(280, "1724", "Kazimierz Barankowicz", "Wzmiankowany", "Rozliczenie fl. 3 w sprawie Maryanki przeciw Stanisławowi Balasie"),
    w(282, "1724", "Kazimierz Barankowicz", "Pozwany", "Proces z Lachmanem Słomowiczem o dług zł 32 gr 20 (wyrok na raty zł 19 gr 9)"),
    w(283, "1724", "Kazimierz Barankowicz", "Pozwany", "Dokończenie wyroku dla Lachmana Słomowicza"),
    w(299, "1724", "Kazimierz Barankowicz", "Wzmiankowany", "Wzmianka o zł 3 w rozliczeniu Maryanki ze Stanisławem Balasą"),
])

merge_or_add("Jakub", "Zysk", "Zysk, Zysko", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(280, "1724", "Jakub Zysk", "Pozwany", "Sprawa z Maryanką o dług fl. 12 zaciągnięty na potrzeby pospólstwa"),
    w(283, "1724", "Jakub Zysko", "Ławnik przysięgły", "Taksacja stodół po nieboszczyku Wojciechu Peroniu"),
])

merge_or_add("Jan", "Ćwiek", "Ćwiek, Cwiek", "Kraśnik", "Mieszczanin kraśnicki pozwany przez Maryankę (1724)", [
    w(280, "1724", "Jan Cwiek", "Pozwany", "Początek sprawy o dług z Maryanką (24 III 1724)"),
    w(281, "1724", "Ćwiek", "Pozwany", "Dylacja w sprawie o dług z Maryanką do poniedziałku"),
])

merge_or_add("Ks. (Prepozyt)", "Proboszcz", "Proboszcz", "Kraśnik", "Przewielebny Proboszcz Konwentu Kraśnickiego Kanoników Regularnych Laterańskich (1724)", [
    w(281, "1724", "Proboszcz Konwentu Krasnickiego", "Instygator inkwizycji", "Inkwizycja przeciw strzelcowi Stanisławowi Wojcickiemu o gwałtowne odbicie niedźwiedzia z Rzeczycy"),
])

merge_or_add("Stanisław", "Wojcicki", "Wojcicki, Woycicki", "Zakrów / Pokrzywnica", "Strzelec Opata Pokrzywnickiego (1724)", [
    w(281, "1724", "Stanisław Woycicki", "Oskarżony", "Oskarżony przez klasztor kraśnicki o bezprawne zabranie niedźwiedzia przywiezionego z Rzeczycy"),
])

merge_or_add("J.W. Ksiądz", "Opat Pokrzywnicki", "Opat Pokrzywnicki", "Pokrzywnica", "Opat pokrzywnicki, zwierzchnik strzelca Stanisława Wojcickiego (1724)", [
    w(281, "1724", "Opat Pokrzywnicki", "Zwierzchnik oskarżonego", "Wzmiankowany jako pan strzelca Stanisława Wojcickiego"),
])

merge_or_add("Stanisław", "Luchowski", "Luchowski", "Rzeczyca", "Urodzony pan podstarości z Rzeczycy (1724)", [
    w(281, "1724", "Stanisław Luchowski", "Świadek", "Zeznanie pod przysięgą w sprawie zabrania niedźwiedzia z klasztoru przez Wojcickiego"),
])

merge_or_add("Jakub", "Trojczak", "Trojczak, Troyczak", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(281, "1724", "Jakub Troyczak", "Pozwany", "Wyrok w sprawie Maryanki o dług za żyto i osółki (zł 9 gr 8)"),
    w(282, "1724", "Jakub Trojczak", "Pozwany", "Dokończenie dekretu o osółki (zł 4 gr 5)"),
    w(283, "1724", "Jakub Troyczak", "Wnioskodawca i opiekun", "Taksacja stodół po Wojciechu Peroniu (przechowanie zł 10 dla córki Właska) oraz ugoda z Maryanką"),
    w(284, "1724", "Jakub Trojczak", "Dłużnik", "Termin spłaty długu zł 13 gr 10 na Środopoście"),
])

merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "Niewierny kupiec i wierzyciel kraśnicki (1724)", [
    w(282, "1724", "Lachman Słomowicz", "Powód", "Sprawa z małżonką przeciw Kazimierzowi Barankowiczowi o dług zł 32 gr 20 i zł 25 gr 20 z rejestru"),
    w(283, "1724", "Lachman Słomowicz", "Powód", "Wyrok przyznający spłatę w dwóch ratach oraz przysięgę na zł 4"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "Sławetny podwójci kraśnicki i uczestnik komisji miejskich (1724)", [
    w(282, "1724", "Jan Barankowicz", "Świadek / rozliczający", "Obecny przy porachunku brata Kazimierza z Lachmanem Słomowiczem"),
    w(290, "1724", "Jan Barankowicz", "Podwójci / komisarz", "Uczestnik intromisji placu hadaśkiego przy Bramie Lubelskiej"),
    w(293, "1724", "Jan Barankowicz", "Podwójci", "Uczestnik intromisji roli Młynarczykowskiej"),
    w(295, "1724", "Jan Barankowicz", "Podwójci", "Deputowany przy intromisji ogrodu Torowskiego"),
    w(298, "1724", "Jan Barankowicz", "Pozwany / manifestant", "Manifestacja o niestawiennictwo powódki Maryanny Koszyk przed sądem"),
])

merge_or_add("Michał", "Żminda", "Żminda, Zminda", "Kraśnik", "Sławetny mieszczanin kraśnicki (1724)", [
    w(282, "1724", "Michał Zminda", "Świadek", "Zeznanie o zajściu w karczmie daskowskiej z Hańką, Rusinówką i kapralem"),
    w(298, "1724", "Michał Zminda", "Pozwany / skazany", "Kontumacja z instancji Lubinka (kara dzień i noc więzienia)"),
])

merge_or_add("N.", "Hańka", "Hańka, Hanka", "Kraśnik", "Kucharzówna / służąca w Kraśniku (1724)", [
    w(282, "1724", "Kucharzówna Hanka", "Obwiniona", "Zeznanie Michała Żmindy o piciu piwa i gorzałki z kapralem w karczmie daskowskiej"),
    w(288, "1724", "Hanka", "Służąca", "Wzmiankowana przez Antoniową Słupską w relacji o awanturze kowalki u Zoruchowej"),
    w(289, "1724", "Hanka", "Służąca", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
])

merge_or_add("N.", "Rusinówka", "Rusinówka, Rusinowka", "Kraśnik", "Kobieta uwikłana w burdę karczemną w Daskowskiej karczmie (1724)", [
    w(282, "1724", "Rusinówka", "Uczestniczka zajścia", "Pijaństwo z kapralem i kucharzówną Hańką mimo ostrzeżeń brata"),
])

merge_or_add("Andrzej", "Peronek", "Peronek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, krewny lub sąsiad Wojciecha Peronia (1724)", [
    w(283, "1724", "Andrzej Peronek", "Wnioskodawca taksacji", "Współwnioskodawca taksacji stodoły po Wojciechu Peroniu (nakaz zwiezienia drzewa)"),
])

merge_or_add("Wojciech", "Pakan", "Pakan", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(283, "1724", "Woyciech Pakan", "Ławnik przysięgły", "Taksacja stodół po zmarłym Wojciechu Peroniu"),
    w(294, "1724", "Woyciech Pakan", "Ławnik", "Wstawiennictwo w sprawie spadku Marcina Sępy i jałówki u Marcina Cwoki"),
])

merge_or_add("Wojciech", "Peroń", "Peroń, Peroniu", "Kraśnik", "Zmarły mieszczanin kraśnicki, właściciel dwóch stodół (zm. przed 1724)", [
    w(283, "1724", "Woyciech Peroń", "Zmarły właściciel", "Po jego śmierci oszacowano dwie stodoły"),
])

merge_or_add("N.", "Własek", "Własek", "Kraśnik", "Mieszczanin, którego córce przeznaczono zł 10 z taksacji stodoły (1724)", [
    w(283, "1724", "Własek", "Ojciec spadkobierczyni", "Jego córka ma otrzymać zł 10 z drugiej stodoły po Wojciechu Peroniu"),
])

merge_or_add("Jan", "Żelib", "Żelib, Zelib", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o dług (1724)", [
    w(283, "1724", "Jan Zelib", "Pozwany", "Kontumacja z instancji Maryanki za niestawiennictwo na trzy pozwy"),
])

merge_or_add("Marcinowa", "Kozina", "Kozina", "Kraśnik", "Mieszczka kraśnicka pozwana przez Maryankę (1724)", [
    w(283, "1724", "Marcinowa Kozina", "Pozwana", "Kontumacja z instancji Maryanki za niestawiennictwo na trzy pozwy"),
])

merge_or_add("Andrzej", "Boguta", "Boguta", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany przez Maryankę (1724)", [
    w(284, "1724", "Andrzej Boguta", "Pozwany", "Kontumacja na grzywnę dwóch marek za niestawiennictwo na trzy pozwy"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "Sławetny mieszczanin kraśnicki, sukcesor po Wojciechu Łasku (1724)", [
    w(284, "1724", "Jan Grymuza", "Zbywca / sukcesor", "Rezygnacja placu przy drodze publicznej na wyderkaf zł 3 gr 25 dla Różańca Św."),
])

merge_or_add("Ewa", "Grymuzowa", "Grymuza, Grymuzowa", "Kraśnik", "Małżonka Jana Grymuzy, sukcesorka po Wojciechu Łasku (1724)", [
    w(284, "1724", "Ewa Grymuzowa", "Zbywczyni / sukcesorka", "Współrezygnacja placu na rzecz wyderkafu kościelnego"),
])

merge_or_add("Wojciech", "Łasek", "Łasek, Łasku", "Kraśnik", "Zmarły właściciel placu w Kraśniku (zm. przed 1724)", [
    w(284, "1724", "Woyciech Łasek", "Zmarły spadkodawca", "Pozostawił plac objęty sukcesją Jana i Ewy Grymuzów"),
])

merge_or_add("Ks. Sebastyjan", "Korzenny", "Korzenny", "Kraśnik", "Kanonik regularny laterański konwentu kraśnickiego i promotor Różańca Św. (1724)", [
    w(284, "1724", "X. Sebastyjan Korzenny", "Promotor Różańca Św.", "Odbiór sumy zł 50 wyderkafu z placu po Wojciechu Łasku (autograf)"),
])

merge_or_add("Jan", "Trojczak", "Trojczak, Troyczak", "Kraśnik", "Uczciwy mieszczanin kraśnicki, powód w sprawie spadkowej (1724)", [
    w(284, "1724", "Jan Troyczak", "Powód", "Sprawa przeciw Stanisławowi Trojczakowi o spadek po siostrze i dziadku (zł 4)"),
])

merge_or_add("Stanisław", "Trojczak", "Trojczak", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o spadek rodzinny (1724)", [
    w(284, "1724", "Stanisław Trojczak", "Pozwany", "Nakaz zapłaty zł 4 po jarmarku kurowskim na rzecz Jana Trojczaka"),
])

merge_or_add("Marek", "Szymonowicz", "Marek Szymonowicz", "Kraśnik / Modliborzyce", "Niewierny mieszczanin kraśnicki i obywatel modliborski (1724)", [
    w(285, "1724", "Marek Szymonowicz", "Protestant", "Protestacja przeciw Janowi Burkowi z Leśnicy o kradzież sukna i rabunek zł 18 podczas jarmarku"),
])

merge_or_add("Jan", "Burek", "Burek", "Leśnica", "Pracowity poddany Młockiego ze wsi Leśnicy (1724)", [
    w(285, "1724", "Jan Burek", "Oskarżony o rabunek", "Oskarżony o kradzież sukna na jarmarku i nocny rabunek zł 18 Markowi Szymonowiczowi"),
])

merge_or_add("J.M. Pan", "Młocki", "Młocki", "Leśnica", "Szlachcic, pan wsi Leśnicy (1724)", [
    w(285, "1724", "Młocki", "Pan poddanego", "Wzmiankowany jako pan pracowitego Jana Burka z Leśnicy"),
])

merge_or_add("N.", "Lisz", "Lisz", "Kraśnik", "Kupiec / rzemieślnik poszkodowany na jarmarku (1724)", [
    w(285, "1724", "Lisz", "Poszkodowany", "Wspomniany w protestacji Marka Szymonowicza o szkodę za zł 18"),
])

merge_or_add("J.M. Pan", "Linowski", "Linowski", "Kraśnik / okolica", "Wielmożny pan wzmiankowany w protestacji jarmarcznej (1724)", [
    w(285, "1724", "Linowski", "Wzmiankowany", "Pod jego nieobecność doszło do nocnej napaści na Marka Szymonowicza"),
])

merge_or_add("Maryna", "Kasianka", "Kasianka", "Rzeczyca", "Pracowita ze wsi Rzeczycy, poddana Sobieszczańskiego (1724)", [
    w(285, "1724", "Maryna Kasianka", "Świadek", "Powołana na świadka rabunku na Marku Szymonowiczu"),
])

merge_or_add("J.M. Pan", "Sobieszczański", "Sobieszczański", "Rzeczyca", "Pan wsi Rzeczycy (1724)", [
    w(285, "1724", "Sobieszczański", "Pan poddanej", "Wzmiankowany jako pan Maryny Kasianki z Rzeczycy"),
])

merge_or_add("Wojciech", "Młotkowski", "Młotkowski", "Urzędów", "Sławetny mieszczanin urzędowski (1724)", [
    w(286, "1724", "Woyciech Młotkowski", "Protestant", "Protestacja przeciw Żydowi z Leśnic o dług zł 17 i bezprawne zajęcie 10 sztuk bydła"),
])

merge_or_add("Marcin", "Odrzywolski", "Odrzywolski", "Kraśnik / okolica", "Uczestnik zajścia z aresztem bydła (1724)", [
    w(286, "1724", "Marcin Odrzywolski", "Wzmiankowany", "Od niego zaaresztowano 10 sztuk bydła w sporze z Żydem"),
])

merge_or_add("Jakub", "Lutowski", "Lutowski", "Kraśnik / okolica", "Szlachcic (Jegomość Pan) uczestniczący w egzekucji bydła (1724)", [
    w(286, "1724", "Jakub Lutowski", "Uczestnik zajścia", "Wzmiankowany w protestacji Wojciecha Młotkowskiego"),
])

merge_or_add("Paweł", "Jedencarz", "Jedencarz", "Kraśnik", "Furman i mieszczanin kraśnicki skazany za obrazę sądu radzieckiego (1724)", [
    w(287, "1724", "Paweł Jedencarz", "Instygator inkwizycji", "Inkwizycja w sprawie zakupu białej klaczy w Beresteczku za 11 talarów bitych"),
    w(290, "1724", "Paweł Jedencarz", "Obwiniony", "Oskarżony o publiczne znieważenie sędziów miejskich w rynku"),
    w(296, "1724", "Paweł Jedencarz", "Skazany", "Kara 4 funtów wosku do kościoła, 6 grzywien nieodpuszczonych i publiczne przeproszenie radnych"),
])

merge_or_add("Jakub", "Boroń", "Boroń, Boron", "Kraśnik", "Uczciwy przysięgły miasta Kraśnika (1724)", [
    w(287, "1724", "Jakub Boron", "Świadek", "Zeznanie pod przysięgą w sprawie klaczy kupionej w Beresteczku"),
    w(290, "1724", "Jakub Boron", "Świadek / przysięgły miejski", "Poświadczenie obelg rzucanych przez Pawła Jedencarza na sędziów"),
])

merge_or_add("Andrzej", "Strzelecki", "Strzelecki", "Kraśnik", "Sługa dworski, świadek w sprawie klaczy (1724)", [
    w(287, "1724", "Andrzej Strzelecki", "Świadek", "Zeznanie o klaczy znajdującej się u Pawła Jedencarza"),
])

merge_or_add("Icek", "Dawidowicz", "Icek Dawidowicz, Jcek Dawidowicz", "Kraśnik", "Niewierny mieszczanin i właściciel winiarni za Bramą Lubelską (1724)", [
    w(287, "1724", "Jcek Dawidowicz", "Świadek", "Zeznanie o zapłaceniu 10 lub 11 talarów bitych za kobyłę w Beresteczku"),
    w(299, "1724", "Icek Dawidowicz", "Nabywca ogrodu", "Zakup ogrodu Mrozowskiego za Bramą Lubelską od Teresy Daraczyńskiej za zł 32"),
])

merge_or_add("Dawid", "Chaimowicz", "Dawid Chaimowicz", "Kraśnik", "Niewierny mieszczanin kraśnicki, świadek w sprawie pobicia kowalki (1724)", [
    w(287, "1724", "Dawid Chaimowicz", "Świadek", "Zeznanie o uderzeniu Gabryelowej Hendlowej przez żołnierza przed sienią kowala"),
])

merge_or_add("Antoni", "Słupski", "Słupski", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(288, "1724", "Antoni Słupski", "Świadek", "Szczegółowa relacja z awantury Gabryelowej Hendlowej z żołnierzami przed gospodą Zoruchowej"),
    w(289, "1724", "Antoni Słupski", "Świadek", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
])

merge_or_add("N.", "Zoruchowa", "Zoruchowa", "Kraśnik", "Niewierna szynkarka / gospodyni w rynku kraśnickim (1724)", [
    w(288, "1724", "Zoruchowa", "Gospodyni", "Przed jej gospodą doszło do bójki kowalki z żołnierzami"),
    w(289, "1724", "Zoruchowa", "Gospodyni", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
    w(290, "1724", "Zoruchowa", "Wierzycielka", "Wzmiankowana jako mająca dług na gruncie Jana Kowalika"),
])

merge_or_add("Antoniowa", "Słupska", "Słupska", "Kraśnik", "Uczciwa mieszczka kraśnicka, żona Antoniego Słupskiego (1724)", [
    w(288, "1724", "Antoniowa Słupska", "Świadek", "Zeznanie o znęcaniu się żołnierza nad leżącą na ziemi kowalką"),
    w(289, "1724", "Antoniowa Słupska", "Świadek", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
])

merge_or_add("N.", "Zieleniarz", "Zieleniarz", "Kraśnik", "Mieszkaniec przy rynku kraśnickim (1724)", [
    w(288, "1724", "Zieleniarz", "Punkt orientacyjny w rynku", "W jego stronę biegła pobita kowalka przez rynek"),
    w(289, "1724", "Zieleniarz", "Punkt orientacyjny w rynku", "Dublet fotograficzny karty fol. 142r ze skanu #288"),
])

merge_or_add("Jan", "Szafarczyk", "Szafarczyk", "Kraśnik", "Świadek w sprawie zniewagi sądu (1724)", [
    w(290, "1724", "Jan Szafarczyk", "Świadek", "Potwierdzenie obelg Pawła Jedencarza wobec sędziów"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "Sławetny burmistrz kraśnicki i członek komisji miejskich (1724)", [
    w(290, "1724", "Szymon Stankiewicz", "Burmistrz / strona sporu", "Komisarz przy intromisji placu hadaśkiego oraz powód przeciw Piotrowi Potokowskiemu o browar"),
    w(293, "1724", "Szymon Stankiewicz", "Burmistrz", "Komisarz przy intromisji roli Młynarczykowskiej"),
    w(295, "1724", "Szymon Stankiewicz", "Deputowany", "Komisarz przy intromisji ogrodu Torowskiego"),
])

merge_or_add("Adam", "Potokowicz", "Potokowicz", "Kraśnik", "Sławetny urzędnik i komisarz miejski (1724)", [
    w(290, "1724", "Adam Potokowicz", "Deputowany", "Komisarz przy intromisji placu hadaśkiego przy Bramie Lubelskiej"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "Pisarz miejski kraśnicki i nabywca/spłacający długi ogrodowe (1724)", [
    w(290, "1724", "Andrzej Sadowski", "Pisarz miejski", "Spisanie i udział w intromisji placu hadaśkiego przy Bramie Lubelskiej"),
    w(293, "1724", "Andrzej Sadowski", "Pisarz miejski", "Udział w intromisji roli Młynarczykowskiej"),
    w(295, "1724", "Andrzej Sadowski", "Pisarz miejski / płatnik", "Spłacił dług zł 12 Torowej Babce i spisał sprzedaż ogrodu Torowskiego"),
])

merge_or_add("Marianna", "Moskiewiczowa", "Marianna Moskiewiczowa", "Kraśnik", "Niewierna mieszczka kraśnicka (1724)", [
    w(290, "1724", "Marianna Moskiewiczowa", "Strona / aresztująca pieniądze", "Areszt pieniędzy u Mikołaja Okonia za grunt Jana Kowalika"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń, Okon", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724)", [
    w(290, "1724", "Mikołaj Okoń", "Ławnik / depozytariusz", "Sekwestr pieniędzy za grunt Kowalika oraz deputowany w sporze o browar"),
    w(293, "1724", "Mikołay Okon", "Ławnik", "Udział w intromisji roli Młynarczykowskiej"),
    w(300, "1724", "Mikołaj Okoń", "Sąsiad / punkt orientacyjny", "Wskazanie ogródka leżącego przed Mikołajem Okoniem"),
])

merge_or_add("Piotr", "Potokowski", "Potokowski", "Kraśnik", "Sławetny mieszczanin kraśnicki, pozwany w sporze o browar (1724)", [
    w(290, "1724", "Piotr Potokowski", "Pozwany", "Spór z burmistrzem Szymonem Stankiewiczem o browar na kamienicy po bracie"),
])

merge_or_add("Michał", "Gnat", "Gnat", "Kraśnik", "Uczciwy mieszczanin, deputowany do sporu o browar (1724)", [
    w(290, "1724", "Michał Gnat", "Deputowany", "Wyznaczony z Mikołajem Okoniem do rozpoznania sporu o browar"),
])

merge_or_add("Kazimierz", "Zysk", "Zysk", "Kraśnik", "Sławetny sędzia miejski kraśnicki (1724)", [
    w(291, "1724", "Kazimierz Zysk", "Sędzia / strona", "Wzmiankowany w dokończeniu wyroku o naprawę browaru i zapłatę zł 6"),
])

merge_or_add("Kazimierz", "Głowiński", "Głowiński, Głowinski", "Kraśnik", "Uczciwy cieśla kraśnicki (1724)", [
    w(291, "1724", "Kazimierz Głowinski", "Obwiniony", "Inkwizycja o pomówienia żony o konkubinat bez ślubu i pobyt w Bełżycach"),
])

merge_or_add("Piotr", "Mularz", "Mularz", "Kraśnik", "Uciwy mularz kraśnicki (por. Piotr Żakowicz) (1724)", [
    w(291, "1724", "Piotr Mularz", "Instygator inkwizycji", "Inkwizycja przeciw Kazimierzowi Głowińskiemu o obelgi obyczajowe"),
])

merge_or_add("Piotr", "Żakowicz", "Żakowicz, Zakowicz", "Kraśnik / Janowiec", "Uczciwy mularz kraśnicki z dzieciną z Janowca (1724)", [
    w(291, "1724", "Piotr Zakowicz", "Przesłuchiwany", "Wyjaśnienie okoliczności pożycia z Kucharówną i narodzin córki w Janowcu"),
])

merge_or_add("Ks. Piotr", "Chrapowicki", "Chrapowicki", "Kraśnik", "Ksiądz kaznodzieja i plenipotent klasztoru kraśnickiego (1724)", [
    w(292, "1724", "Xdz Piotr Chrapowicki", "Powód / plenipotent", "Dochodzenie długów legowanych na Msze św. po zmarłym Marcinie Sępie"),
])

merge_or_add("Jan", "Sęp", "Sęp", "Kraśnik", "Uczciwy mieszczanin kraśnicki, brat i dłużnik Marcina Sępy (1724)", [
    w(292, "1724", "Jan Sęp", "Pozwany", "Pozwany przez klasztor o dług zł 47 po zmarłym bracie Marcinie"),
    w(294, "1724", "Jan Sęp", "Skazany / dłużnik", "Nakaz spłaty zł 47 w dwóch ratach (zł 20 na św. Jana, zł 27 na Trzech Króli 1725)"),
])

merge_or_add("N.", "Zwardziewka", "Zwardziewka", "Kraśnik", "Uboga mieszczka kraśnicka pozwana o dług spadkowy (1724)", [
    w(292, "1724", "Zwardziewka", "Pozwana", "Pozwana o dług zł 13 po Marcinie Sępie"),
    w(294, "1724", "Zwardziewka", "Pozwana", "Sąd obniżył dług ze względu na ubóstwo do zł 7 (w dwóch ratach po zł 3 gr 15)"),
])

merge_or_add("Jakubowa", "Boruniowa", "Boruniowa", "Kraśnik", "Uczciwa mieszczka kraśnicka pozwana o dług po Marcinie Sępie (1724)", [
    w(292, "1724", "Jakubowa Boruniowa", "Pozwana", "Pozwana o dług zł 6 gr 20 po nieboszczyku Marcinie Sępie"),
])

merge_or_add("Marcin", "Sępa", "Sępa, Sępy", "Kraśnik", "Zmarły mieszczanin kraśnicki, fundator legatu mszalnego (zm. przed 1724)", [
    w(292, "1724", "Marcin Sępa", "Zmarły spadkodawca", "Legował długi (zł 66 gr 20) i jałówkę na Msze św. za dusze zmarłych"),
    w(293, "1724", "Marcin Sępa", "Zmarły wierzyciel", "Wzmiankowany przy długu Jakubowej Kominiarskiej (zł 6 gr 20)"),
    w(294, "1724", "Marcin Sępa", "Zmarły wierzyciel", "Wzmiankowany w wyrokach przeciw Zwardziewce, Marcinowi Cwoce i Janowi Sępowi"),
])

merge_or_add("Marcin", "Cwoka", "Cwoka", "Kraśnik", "Mieszczanin kraśnicki pozwany o jałówkę po zmarłej żonie (1724)", [
    w(292, "1724", "Marcin Cwoka", "Pozwany", "Sprawa o zł 16 za krówkę wziętą na pogrzeb"),
    w(294, "1724", "Marcin Cwoka", "Pozwany", "Spór o jałówkę (zł 16) po bratuwej nieboszczykowskiej przeznaczoną na Msze św."),
])

merge_or_add("Szymon", "Młynarczyk", "Młynarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, współsprzedawca roli (1724)", [
    w(292, "1724", "Szymon Młynarczyk", "Sprzedawca", "Sprzedaż części roli Młynarczykowskiej Wojciechowi Kawce i Katarzynie Grymkównie"),
])

merge_or_add("Anna", "Młynarczykowa", "Młynarczykowa", "Kraśnik", "Uczciwa mieszczka kraśnicka sprzedająca rolę Młynarczykowską (1724)", [
    w(292, "1724", "Anna Młynarczykowa", "Sprzedawczyni", "Współsprzedaż roli Młynarczykowskiej za zł 45"),
    w(293, "1724", "Anna Młynarczykowa", "Sprzedawczyni", "Intromisja roli Młynarczykowskiej na rzecz nabywców za zł 60"),
])

merge_or_add("Wojciech", "Kawka", "Kawka", "Kraśnik", "Uczciwy mieszczanin kraśnicki, nabywca roli (1724)", [
    w(292, "1724", "Woyciech Kawka", "Nabywca", "Kupno części roli Młynarczykowskiej z żoną Katarzyną Grymkówną"),
    w(293, "1724", "Woyciech Kawka", "Nabywca", "Odbiór intromisji roli Młynarczykowskiej za zł 60"),
])

merge_or_add("Katarzyna", "Grymkówna", "Grymkówna, Grymkowney", "Kraśnik", "Małżonka Wojciecha Kawki, współnabywczyni roli (1724)", [
    w(292, "1724", "Katarzyna Grymkówna", "Nabywczyni", "Kupno części roli Młynarczykowskiej (rata zł 25 po św. Janie)"),
    w(293, "1724", "Katarzyna Grymkówna", "Nabywczyni", "Odbiór intromisji roli Młynarczykowskiej"),
])

merge_or_add("Paweł", "Mazurek", "Mazurek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, powód o dług za kobyłę (1724)", [
    w(293, "1724", "Paweł Mazurek", "Powód", "Proces przeciw Maryannie Żydówce o zapłatę za kobyłę do dworu"),
])

merge_or_add("Konwent Kraśnicki", "Konwent Kraśnicki", "Konwent Kraśnicki", "Kraśnik", "Konwent Kanoników Regularnych Laterańskich w Kraśniku (1724)", [
    w(293, "1724", "Konwent Krasnicki", "Powód", "Dochodzenie długu zł 6 gr 20 po zmarłym Marcinie Sępie od Jakubowej Kominiarskiej"),
])

merge_or_add("Jakubowa", "Kominiarska", "Kominiarska", "Kraśnik", "Pozwana o dług po Marcinie Sępie na rzecz klasztoru (1724)", [
    w(293, "1724", "Jakubowa Kominiarska", "Pozwana", "Nakaz zapłaty pozostałych zł 3 gr 20 dla ks. kaznodziei"),
])

merge_or_add("J.M. Pan", "Piasecki", "Piasecki", "Kraśnik / okolica", "Szlachetny pan wstawiający się w sprawie spadkowej (1724)", [
    w(294, "1724", "Piasecki", "Wstawiennik", "Prosił sąd za stronami w sprawie jałówki po Marcinie Sępie"),
])

merge_or_add("Kazimierz", "Chmurowicz", "Chmurowicz", "Kraśnik", "Właściciel gruntu za Bramą Krakowską (1724)", [
    w(294, "1724", "Kazimierz Chmurowicz", "Sąsiad / granica ogrodu", "Jego miedza graniczyła z ogrodem Torowskim za Bramą Krakowską"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "Sławetny urzędnik miejski i właściciel sąsiedniego gruntu (1724)", [
    w(294, "1724", "Waw. Pilaszkowicz", "Sąsiad ogrodu", "Sąsiad ogrodu Torowskiego za Bramą Krakowską"),
    w(295, "1724", "Wawrzyniec Pilaszkowicz", "Deputowany", "Komisarz przy intromisji ogrodu Torowskiego"),
])

merge_or_add("N.", "Torowa Babka", "Torowa Babka", "Kraśnik", "Zbywczyni / dłużniczka ogrodu Torowskiego (1724)", [
    w(295, "1724", "Torowa Babka", "Była posiadaczka", "Miała dług zł 12 na ogrodzie Torowskim, spłacony przez Andrzeja Sadowskiego"),
])

merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki, nabywca ogrodu i świadek (1724)", [
    w(295, "1724", "Benedykt Strzałkowski", "Nabywca ogrodu", "Kupno ogrodu Torowskiego z żoną Maryanną Wodnicką za zł 36"),
    w(298, "1724", "Benedykt Strzałkowski", "Świadek", "Zeznanie w sprawie kradzieży sukni w żydowskiej stodole (z instancji Manelki Abramowicza)"),
])

merge_or_add("Maryanna", "Wodnicka", "Wodnicka", "Kraśnik", "Małżonka Benedykta Strzałkowskiego, współnabywczyni ogrodu (1724)", [
    w(295, "1724", "Maryanna Wodnicka", "Nabywczyni ogrodu", "Zakup ogrodu Torowskiego za Bramą Krakowską za zł 36"),
])

merge_or_add("Walenty", "Dub", "Dub, Dubia", "Stróża", "Pracowity ze wsi Stróży, okradziony w karczmie kraśnickiej (1724)", [
    w(295, "1724", "Walenty Dub", "Instygator inkwizycji", "Inkwizycja o kradzież zł 15 tynfów w gospodzie Herszka Laybusiowicza"),
])

merge_or_add("Herszek", "Laybusiowicz", "Herszek Laybusiowicz", "Kraśnik", "Niewierny obywatel i gospodarz karczmy w Kraśniku (1724)", [
    w(295, "1724", "Herszek Laybusiowicz", "Świadek / gospodarz", "Zeznanie o kradzieży pieniędzy Walentemu Dubiowi przez szlachcica Leśniczego"),
])

merge_or_add("Jan", "Leśniczy", "Leśniczy", "Kraśnik / okolica", "Szlachcic podejrzany o kradzież tynfów w karczmie Herszka (1724)", [
    w(295, "1724", "Leśniczy", "Podejrzany", "Miał szeptać nad śpiącym Walentym Dubiem przed zniknięciem zł 15 tynfów"),
    w(296, "1724", "Jan Leśniczy", "Podejrzany", "Dokończenie relacji Herszka o odmowie rewizji szlachciców"),
])

merge_or_add("Barbara", "Decykowa", "Decykowa, Bartkowa Decykowa", "Kraśnik", "Uczciwa mieszczka kraśnicka, żona Bartosza Decyka (1724)", [
    w(296, "1724", "Barbarowa Decykowa", "Poszkodowana", "Obdukcja dwóch razów na lewej ręce zadanych przez Stanisława Pyzika"),
    w(297, "1724", "Bartkowa Decykowa", "Poszkodowana", "Zeznania świadków o bójce kobiet przy bydle i biciu laską przez Pyzika"),
    w(298, "1724", "Decykowa", "Poszkodowana", "Zeznania końcowe i wyrok skazujący Stanisława Pyzika"),
])

merge_or_add("Stanisław", "Pyzik", "Pyzik", "Kraśnik", "Uczciwy mieszczanin kraśnicki skazany za pobicie Barbary Decykowej (1724)", [
    w(296, "1724", "Stanisław Pyzik", "Obwiniony", "Wskazany w obdukcji jako sprawca pobicia Barbary Decykowej"),
    w(297, "1724", "Stanisław Pyzik", "Sprawca pobicia", "Bił Decykową laską/sztynkiem i popchnął rozwadzającą Augustynową"),
    w(298, "1724", "Stanisław Pyzik", "Skazany", "Wyrok: 2 grzywny, tydzień więzienia, przeprosiny oraz vadium 6 grzywien"),
])

merge_or_add("Andrzej", "Śmigura", "Śmigura, Smigura", "Kraśnik", "Uczciwy mieszczanin kraśnicki, uczestnik sporu z Szymonem Kankowiczem (1724)", [
    w(296, "1724", "Andrzej Smigura", "Poszkodowany", "Obdukcja rany głowy zadanej laską przez Szymona Kankowicza"),
    w(297, "1724", "Andrzej Smigura", "Pozwany", "Protestacja Szymona Kankowicza z żoną o obelgę 'moskiewsko kurwo' (dylacja)"),
])

merge_or_add("Szymon", "Kankowicz", "Kankowicz", "Kraśnik", "Sławetny mieszczanin kraśnicki (1724)", [
    w(296, "1724", "Szymon Kankowicz", "Obwiniony", "Wskazany w obdukcji rany głowy Andrzeja Śmigury"),
    w(297, "1724", "Szymon Kankowicz", "Protestant / powód", "Protestacja z żoną przeciw Andrzejowi Śmigurze i żonie o zniewagę słowną"),
])

merge_or_add("Bartosz", "Decyk", "Decyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, mąż Barbary Decykowej (1724)", [
    w(297, "1724", "Bartosz Decyk", "Instygator inkwizycji", "Przeprowadzenie inkwizycji o pobicie żony przez Pyzików"),
    w(298, "1724", "Bartosz Decyk", "Powód", "Uzyskanie wyroku skazującego przeciw Stanisławowi Pyzikowi"),
])

merge_or_add("Marcinowa", "Wardzycha", "Wardzycha, Wardzyna", "Kraśnik", "Uczciwa mieszczka kraśnicka, świadek bójki przy bydle (1724)", [
    w(297, "1724", "Marcinowa Wardzyna", "Świadek", "Zeznanie o początku kłótni Decykowej z Pyzikową podczas pędzenia bydła"),
])

merge_or_add("N.", "Pyzikowa", "Pyzikowa", "Kraśnik", "Żona Stanisława Pyzika, uczestniczka bójki sąsiedzkiej (1724)", [
    w(297, "1724", "Pyzikowa", "Uczestniczka bójki", "Ciskała ziemią w oczy Decykowej i szarpała się przy bydle"),
    w(298, "1724", "Pyzikowa", "Uczestniczka bójki", "Zeznanie Stanisława Michawika o obrzucaniu się ziemią z Decykową"),
])

merge_or_add("Wojciechowa", "Wardzycha", "Wardzycha, Wardzyna", "Kraśnik", "Uczciwa mieszczka kraśnicka, świadek bójki (1724)", [
    w(297, "1724", "Woyciechowa Wardzyna", "Świadek", "Szczegółowa relacja z uderzenia laską i rozwadzania bójki przez Augustynową"),
])

merge_or_add("N.", "Augustynowa", "Augustynowa", "Kraśnik", "Mieszczka kraśnicka rozwadzająca bójkę kobiet (1724)", [
    w(297, "1724", "Augustynowa", "Rozwadzająca / poszkodowana", "Próbowała rozdzielić Decykową i Pyzikową, popchnięta na ziemię przez Stanisława Pyzika"),
])

merge_or_add("Wojciechowa", "Jardzykowa", "Jardzykowa", "Kraśnik", "Uczciwa mieszczka kraśnicka, świadek bójki (1724)", [
    w(297, "1724", "Woyciechowa Jardzykowa", "Świadek", "Zeznanie o starej i młodej Pyzikowej ciskających ziemią na bydło"),
])

merge_or_add("Stanisław", "Michawik", "Michawik", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek bójki (1724)", [
    w(298, "1724", "Stanisław Michawik", "Świadek", "Relacja o podżeganiu przez Marcina i interwencji przy obronie Decykowej przed Pyzikiem"),
])

merge_or_add("N.", "Marcin", "Marcin", "Kraśnik", "Sąsiad podżegający Stanisława Pyzika do bicia (1724)", [
    w(298, "1724", "Marcin", "Podżegacz", "Siedząc na kłodzie przed chałupą wołał do Pyzika, by wziął kija i bił"),
])

merge_or_add("Kazimierz", "Łysak", "Łysak, Lysak", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek bójki (1724)", [
    w(298, "1724", "Kazimierz Lysak", "Świadek", "Potwierdzenie zeznań Stanisława Michawika (similia recognovit)"),
])

merge_or_add("Maryanna", "Koszyk", "Koszyk, Koszyka", "Kraśnik", "Uczciwa mieszczka kraśnicka pozywająca Jana Barankowicza (1724)", [
    w(298, "1724", "Maryanna Koszyk", "Powódka / niestawająca", "Pozwała Jana Barankowicza, lecz dwukrotnie nie stawiła się do sprawy"),
])

merge_or_add("Niewierny", "Lubinek", "Lubinek", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący należności (1724)", [
    w(298, "1724", "Lubinek", "Manifestant / wierzyciel", "Uzyskanie kary więzienia (dzień i noc) na Michale Żmindzie za niestawiennictwo"),
])

merge_or_add("Manelka", "Abramowicz", "Manelka Abramowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika (1724)", [
    w(298, "1724", "Manelka Abramowicz", "Instygator inkwizycji", "Wysłuchanie świadka Benedykta Strzałkowskiego o kradzieży sukni przez Abramka"),
])

merge_or_add("N.", "Abramek", "Abramek", "Kraśnik", "Niewierny sługa oskarżony o kradzież sukni (1724)", [
    w(298, "1724", "Abramek", "Obwiniony", "Oskarżony w żydowskiej stodole o kradzież sukni"),
    w(299, "1724", "Abramek", "Obwiniony", "Dokończenie relacji o oddaniu podartego białego kantonu"),
])

merge_or_add("Teresa", "Daraczyńska", "Daraczyńska", "Kraśnik", "Mieszczka kraśnicka sprzedająca ogród Mrozowski (1724)", [
    w(299, "1724", "Teresa Daraczyńska", "Sprzedawczyni", "Sprzedaż ogrodu Mrozowskiego za Bramą Lubelską Ickowi Dawidowiczowi za zł 32"),
])

merge_or_add("Andrzej", "Sękowicz", "Sękowicz", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek w sprawie Maryanki (1724)", [
    w(299, "1724", "Andrzej Sękowicz", "Świadek", "Zeznanie o słowach Maryanki na temat sądu i gumiennego"),
])

merge_or_add("Niewierny", "Abram", "Abram", "Kraśnik", "Niewierny mieszkaniec Kraśnika pozywający o żelazne pługowe (1724)", [
    w(299, "1724", "Abram", "Powód", "Wyrok przeciw Adamowi Tokarczykowi o zwrot pługowego lub zapłatę zł 2 po jarmarku bychawskim"),
])

merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany o pługowe (1724)", [
    w(299, "1724", "Adam Tokarczyk", "Pozwany", "Nakaz oddania żelaznego pługowego lub zapłaty zł 2 po jarmarku bychawskim"),
])

merge_or_add("Józef", "Pąk", "Pąk", "Kraśnik", "Mieszczanin kraśnicki pozwany przez Maryankę o zboże i łupki (1724)", [
    w(300, "1724", "Jozef Pąk", "Pozwany", "Sprawa o jęczmień (zł 10), żyto (zł 7) i łupki (zł 18) — dylacja do wyzdrowienia winiarza Bramy"),
])

merge_or_add("N.", "Brama", "Brama", "Kraśnik", "Winiarz kraśnicki chorujący w maju 1724 r. (1724)", [
    w(300, "1724", "Brama", "Winiarz / świadek", "Do jego wyzdrowienia odłożono sprawę Maryanki z Józefem Pąkiem"),
])

merge_or_add("Niewierna", "Tomichowa Wdowa", "Tomichowa Wdowa", "Kraśnik", "Niewierna wdowa kraśnicka pozywająca o ogródek (1724)", [
    w(300, "1724", "Tomichowa Wdowa", "Powódka", "Spór z Janem Kowalikiem o ogródek przed Mikołajem Okoniem"),
])

merge_or_add("Wojciechowa", "Tokarzowa", "Tokarzowa", "Kraśnik", "Sławetna mieszczka kraśnicka, macocha Pawła Tokarza (1724)", [
    w(300, "1724", "Woyciechowa Tokarzowa", "Powódka", "Skarga na pasierba Pawła o zniewagę macochy i porwanie się do kłódki"),
])

merge_or_add("Paweł", "Tokarz", "Tokarz", "Kraśnik", "Pasierb Wojciechowey Tokarzowej skazany na więzienie (1724)", [
    w(300, "1724", "Paweł Tokarz", "Pozwany / skazany", "Kara 3 dni więzienia w ratuszu za porwanie się do kłódki i zniewagę macochy"),
])

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #276-#300
known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_tokens = 0
for rec in main_data:
    if int(rec["nr_skanu"]) < 276:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            last_word = part.split()[-1] if part.split() else part
            if part not in known_vocab and last_word not in known_vocab:
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part12.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part12.json", "w", encoding="utf-8") as f:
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
with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow(fieldnames)
    for p in gen_data:
        writer.writerow([
            p.get("lp", ""),
            p.get("nazwisko", ""),
            p.get("imie", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", ""),
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j26_part12.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 12: {total_tokens}/{total_tokens} (100%).")
