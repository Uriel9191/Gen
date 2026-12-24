#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 15 (skany #351-#375) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part15.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part14.json i main_data_j26_part15.json.
"""

import csv
import json
import re

with open("gen_data_j26_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part15.json", "r", encoding="utf-8") as f:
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


# --- PROFILE ISTNIEJĄCE ORAZ NOWE W PARTII 15 (SKANY #351-#375) ---

merge_or_add("Wawrzyniec", "Kępa", "Wawrzyniec Kępa", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(351, "1724", "Wawrzyniec Kępa", "Powód / skazany", "Dokończenie wyroku w sprawie z Marcinem Kępą: 2 grzywny do kościoła i nakaz deprekacji"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "Uczciwy wójt zarzecki i mieszczanin kraśnicki (1724)", [
    w(351, "1724", "Marcin Kępa", "Pozwany", "Odesłanie w sprawie wołów do dworu oraz pojednanie przy urzędzie"),
    w(352, "1724", "Marcin Kępa", "Pozwany", "Sprawa ze Stanisławem Reliankiem o zadanie złodziejstwa tatarki"),
    w(353, "1724", "Mar. Kępa", "Skazany", "Tydzień więzienia za nieudowodnienie kradzieży 12 kop tatarki"),
    w(354, "1724", "Marcin Kępa", "Świadek", "Zeznanie pod przysięgą na krucyfiks o pożyczeniu 2 kop żyta od Jana Iwanickiego"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724–1725)", [
    w(351, "1724", "Jozef Jardzyk", "Wzmiankowany", "Spór o woły w sprawie Kępów"),
    w(352, "1724", "Jardzyk", "Świadek / informator", "Wskazany przez Marcina Kępę jako źródło pogłoski o wołach"),
    w(353, "1724", "Jozef Jardzyk", "Skazany", "Nakaz rewokacji, deprekacji, 1 grzywny sądowi i 3 dni więzienia"),
    w(372, "1725", "Jozef Jardzyk", "Świadek", "Sąsiad przy intromisji ćwierci Trojczakowskiej"),
    w(374, "1725", "Jozef Jardzyk", "Kwitujący", "Kwitacja z odbioru zł 15 od szwagra Adama Płownika (znak krzyża)"),
])

merge_or_add("Jan", "Rodzonek", "Rodzonek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(351, "1724", "Jan Rodzonek", "Wzmiankowany / obwiniony", "Zeznanie Pawła Wiatra o zarzucie zabrania 40 snopów tatarki"),
    w(352, "1724", "Jan Rodzonek", "Świadek / informator", "Wskazany przez Marcina Kępę w sprawie tatarki"),
    w(353, "1724", "Jan Rodzonek", "Skazany", "Nakaz rewokacji, deprekacji, 1 grzywny sądowi i 3 dni więzienia"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(351, "1724", "Stan. Relianek", "Instygator inkwizycji", "Inkwizycja o słowach Jana Rodzonka w ulicy Pawła Wiatra"),
    w(352, "1724", "Stanisław Relianek", "Powód", "Sprawa przeciw Marcinowi Kępie o zadanie złodziejstwa"),
    w(353, "1724", "Stanisław Relianek", "Powód / skazany", "Wyrok przyznający rację Reliankowi z nakazem zapłaty 2 grzywien za 4 snopy tatarki"),
    w(356, "1724", "Stanisław Relianek", "Taksator", "Deputowany do taksacji krowy Stanisława Balasy"),
    w(365, "1724", "Stan. Relianek", "Świadek", "Zeznanie o pobiciu Mazurka przez Boruchową"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr, Wiatrek", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(351, "1724", "Paweł Wiatrek", "Świadek", "Zeznanie o rozmowie w swoim domu z Janem Rodzonkiem o 40 snopach tatarki"),
])

merge_or_add("Stanisław", "Brzezin", "Brzezin", "Kraśnik", "Młynarz podmiejski kraśnicki (1724)", [
    w(352, "1724", "Stanisław Brzezin Młynarz Podmieyski", "Powód", "Dylacja przeciw Pawłowi Kudrelikowi i jego żonie o zniewagę przy młynie"),
    w(354, "1724", "Stanisław Brzezin", "Instygator inkwizycji", "Zeznanie Tomaszowej Jancorkowej o zabiciu kanki w domu młynarki"),
    w(355, "1724", "Stanisław Brzezin", "Powód", "Wyrok przeciw Kudrelikowej o pomówienie o kradzież kaczek"),
])

merge_or_add("Paweł", "Kudrelik", "Kudrelik", "Kraśnik", "Uczciwy mieszczanin kraśnicki pozwany przez młynarza Brzezina (1724)", [
    w(352, "1724", "Paweł Kudrelik", "Pozwany", "Sprawa z Stanisławem Brzezinem o obrazę i łajanie o kradzież"),
    w(355, "1724", "Kudrelik", "Wzmiankowany", "Mąż Kudrelikowej skazanej za posądzenie o kaczki"),
])

merge_or_add("Lachman", "Ayzykowicz", "Lachman Ayzykowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący długu (1724)", [
    w(352, "1724", "Lachman Ayzykowicz", "Powód", "Sprawa przeciw Stanisławowi Balasie o dług zł 39 gr 20 i piłę bednarską"),
    w(354, "1724", "Lachman Ayzykowicz", "Powód", "Proces z Balasą o uznane zł 15 gr 19 i sporne zł 24 gr 3"),
    w(355, "1724", "Lachman Ayzykowicz", "Powód", "Wyrok przyznający spłatę i przysięgę na zł 24 gr 3"),
])

merge_or_add("Stanisław", "Balasa", "Balasa, Balassa", "Kraśnik", "Winiarz i mieszczanin kraśnicki (1724)", [
    w(352, "1724", "Stanisław Balassa", "Pozwany", "Dylacja w sprawie długu wobec Lachmana Ayzykowicza"),
    w(354, "1724", "Stanisław Balassa Winiarz", "Pozwany", "Sprawa o dług i piłę Maryanny Bednarki"),
    w(355, "1724", "Stanisław Balassa", "Pozwany", "Nakaz spłaty zł 15 gr 19 po jarmarku i przysięgi"),
    w(356, "1724", "Stanisław Balassa", "Dłużnik", "Taksacja zajętej krowy (zł 18) za dług wobec Kielmana"),
])

merge_or_add("Kazimierz", "Bakałarczyk", "Bakałarczyk", "Kraśnik", "Pracowity mieszkaniec dochodzący zdartej sukmany (1724)", [
    w(352, "1724", "Kazimierz Bakałarczyk", "Powód", "Wyrok przyznający zł 9 za sukmanę od Adama Płownika"),
])

merge_or_add("Adam", "Płownik", "Płownik", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724–1725)", [
    w(352, "1724", "Adam Płownik", "Pozwany", "Nakaz zapłaty zł 9 za sukmanę po zdjęciu jej z Kudrelika"),
    w(374, "1725", "Adam Płownik", "Płatnik / sprzedawca", "Wypłata zł 15 szwagrowi Józefowi Jardzykowi oraz sprzedaż półłanka płownikowskiego za zł 50"),
])

merge_or_add("Jan", "Iwanicki", "Iwanicki", "Kraśnik", "Pan podstarości kraśnicki (1724)", [
    w(354, "1724", "Pan Iwanicki", "Instygator inkwizycji", "Inkwizycja o pożyczeniu 2 kop żyta Marcinowi Kępie"),
])

merge_or_add("Maryanna", "Potokowa", "Potokowa", "Kraśnik", "Świadek wymłócenia żyta u Marcina Kępy (1724)", [
    w(354, "1724", "Maryanna Potokowa", "Świadek", "Obecna przy wyznaniu Marcina Kępy o wymłóceniu 2 kop żyta"),
])

merge_or_add("Wojciech", "Drabina", "Drabina", "Kraśnik", "Świadek wymłócenia żyta u Marcina Kępy (por. Jędrek Drabina) (1724)", [
    w(354, "1724", "Jędrek Drabina", "Świadek", "Obecny z Maryanną Potokową przy zeznaniu Kępy"),
])

merge_or_add("Tomaszowa", "Jancorkowa", "Jancorkowa", "Kraśnik", "Uczciwa mieszczka, świadek w sprawie młynarza Brzezina (1724)", [
    w(354, "1724", "Tomaszowa Jancorkowa", "Świadek", "Zeznanie o rozmowie na rynku na temat zabicia kanki przez młynarkę"),
])

merge_or_add("Maryanna", "Bednarka", "Bednarka", "Kraśnik", "Właścicielka zaginionej piły bednarskiej (1724)", [
    w(354, "1724", "Maryanna Bednarka", "Poszkodowana", "Jej piła była przedmiotem sporu Lachmana z Balasą"),
    w(355, "1724", "Maryanna Bednarka", "Poszkodowana", "Balasa ma ją zaspokoić za ukradzioną piłę w ciągu dwóch niedziel"),
])

merge_or_add("Stanisławowa", "Reliankowa", "Reliankowa", "Kraśnik", "Uczciwa żona Stanisława Relianka, świadek (1724)", [
    w(355, "1724", "Stanisławowa Reliankowa", "Świadek", "Zeznanie o słowach Kudrelikowej przeciw młynarce o kaczki"),
])

merge_or_add("N.", "Kudrelikowa", "Kudrelikowa", "Kraśnik", "Żona Pawła Kudrelika skazana za pomówienie młynarki o kaczki (1724)", [
    w(355, "1724", "Kudrelikowa", "Skazana", "1 dzień więzienia za kłótkę i deprekacja przy sąsiadach na rzecz Stanisława Brzezina"),
])

merge_or_add("Jan", "Błażejowski", "Błażejowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724–1725)", [
    w(355, "1724", "Pan Błażejowski", "Właściciel kaczki", "Przyznał się do kaczki w sporze Brzezina z Kudrelikową"),
    w(372, "1725", "Jan Błażejowski", "Powód", "Wygrana przeciw Janowi Potokowiczowi o czynsz zł 2 i drzwi komory"),
])

merge_or_add("Berek", "Baruchowicz", "Berek Baruchowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika pozwany o zatrzymanie pieniędzy (1724)", [
    w(355, "1724", "Berek Baruchowicz", "Pozwany", "Protestacja o zatrzymanie pieniędzy pod wozem na rynku"),
])

merge_or_add("N.", "Kielman", "Kielman", "Kraśnik", "Niewierny wierzyciel Stanisława Balasy (1724)", [
    w(356, "1724", "Kielman", "Wierzyciel", "Na jego rzecz otaksowano krowę Balasy (zł 18) za dług zł 39 gr 20"),
])

merge_or_add("Jakub", "Zysk", "Zysk, Zysko", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1724–1725)", [
    w(356, "1724", "Jakub Zysko", "Ławnik / taksator", "Taksacja krowy Stanisława Balasy"),
    w(365, "1724", "Jakub Zysko", "Ławnik", "Wizja szkody w tatarce Andrzeja Boguty"),
    w(370, "1725", "Jakub Zysko", "Ławnik", "Udział w intromisji łąki Jakuba Świętka dla Jana Buleja"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj, Biegay", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724–1725)", [
    w(356, "1724", "Stan. Biegay", "Taksator", "Deputowany do taksacji krowy Stanisława Balasy"),
    w(357, "1724", "Stanisław Biegay", "Powód", "Wygrana z Wojciechem Kozą o znieważenie pamięci zmarłego ojca (2 Msze św.)"),
    w(370, "1725", "Stanisław Biegay", "Świadek intromisji", "Obecny przy intromisji łąki dla Jana Buleja"),
    w(371, "1725", "Stanisław Biegay", "Nabywca roli", "Zakup pustej ćwierci Trojczakowskiej z żoną Marianną za zł 28"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, taksator (1724)", [
    w(356, "1724", "Woyciech Jardzyk", "Taksator", "Deputowany do taksacji krowy Stanisława Balasy"),
])

merge_or_add("Ks. Piotr", "Chrapowicki", "Chrapowicki", "Kraśnik", "Kanonik regularny laterański i kaznodzieja kraśnicki (1724)", [
    w(356, "1724", "Xiądz Piotr Chrapowicki", "Instygator", "Wniosek przeciw Janowi Kępie o nieposłuszeństwo dekretowi (3 dni więzienia)"),
])

merge_or_add("Jan", "Kępa", "Jan Kępa", "Kraśnik", "Uczciwy mieszczanin skazany za lekceważenie dekretu (1724)", [
    w(356, "1724", "Jan Kępa", "Kontumax / skazany", "Skazany na 3 dni więzienia z instancji ks. Piotra Chrapowickiego"),
])

merge_or_add("Niewierny", "Karczmarz z Budzynia", "Karczmarz z Budzynia", "Budzyń (Kraśnik)", "Niewierny karczmarz z przedmieścia Budzyń napadnięty przez żołnierzy (1724)", [
    w(356, "1724", "Karczmarz z Budzynia", "Instygator inkwizycji", "Inkwizycja z zeznaniem Ewy Bartoszowej Młynarczykowej"),
    w(357, "1724", "Karczmarz", "Poszkodowany", "Dokończenie relacji o napaści żołnierzy na drodze do dworu"),
])

merge_or_add("Ewa", "Młynarczykowa", "Młynarczykowa, Ewa Bartoszowa Młynarczykowa", "Budzyń / Kraśnik", "Wdowa zeznająca o napadzie żołnierzy na karczmarza z Budzynia (1724)", [
    w(356, "1724", "Ewa Bartoszowa Młynarczykowa", "Świadek", "Początek zeznania o wyjeździe karczmarza z pieniędzmi do dworu"),
    w(357, "1724", "Ewa Bartoszowa Młynarczykowa", "Świadek", "Relacja o pobiciu jej przez żołnierza po plecach"),
])

merge_or_add("Wojciech", "Koza", "Koza", "Kraśnik", "Uczciwy mieszczanin skazany za zniewagę ojca Stanisława Biegaja (1724)", [
    w(357, "1724", "Woy. Koza", "Skazany", "Kara 3 dni więzienia, przeprosiny oraz opłacenie 2 Mszy św. za zmarłego"),
])

merge_or_add("Maryanna", "Trojczakówna", "Trojczakówna, Troyczakowna", "Kraśnik", "Służąca dziewka poręczona przez Stanisława Biegaja (1724)", [
    w(357, "1724", "Maryanna Troyczakowna", "Służąca", "Rozliczenie zapłaty za służbę (zł 4 gr 15 oraz zł 1 gr 19 na trzewiki)"),
])

merge_or_add("N.", "Wolakowa Wdowa", "Wolakowa Wdowa", "Kraśnik", "Uczciwa wdowa, matka Piotra Wolaka i żony Antoniego Mrozowskiego (1724)", [
    w(357, "1724", "Wolakowa Wdowa", "Protestantka", "Protestacja przeciw zięciowi Antoniemu/Jędrzejowi Mrozowskiemu o pobicie syna Piotra"),
    w(360, "1724", "Wolakowa Wdowa", "Powódka", "Wyrok przeciw Antoniemu Mrozowskiemu o spłatę zł 15 długu i 3 dni więzienia za pobicie"),
])

merge_or_add("Piotr", "Wolak", "Piotr Wolak", "Kraśnik", "Syn Wolakowej Wdowy pobity w obronie siostry (1724)", [
    w(357, "1724", "Piotr Wolak", "Poszkodowany", "Pobity w nos i bok przez szwagra Mrozowskiego"),
    w(358, "1724", "Piotr", "Poszkodowany", "Dokończenie protestacji matki o rany na nosie"),
])

merge_or_add("Antoni", "Mrozowski", "Mrozowski", "Kraśnik", "Sławetny mieszczanin kraśnicki, zięć Wolakowej Wdowy (1724–1725)", [
    w(357, "1724", "Antoni Mrozowski / Jędrzey", "Pozwany", "Protestacja teściowej o awanturę i pobicie syna Piotra"),
    w(358, "1724", "Mrozowski", "Pozwany", "Dokończenie protestacji Wolakowej Wdowy"),
    w(360, "1724", "Antoni Mrozowski", "Skazany", "Nakaz spłaty pozostałych zł 15 w dwóch ratach oraz 3 dni więzienia"),
    w(369, "1725", "Antoni Mrozowski", "Poszkodowany", "Inkwizycja w sprawie podpalenia jego domu na gościńcu publicznym"),
])

merge_or_add("Józef", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy mieszczanin kraśnicki skazany kontumacyjnie (1724)", [
    w(358, "1724", "Jozef Zdyb", "Kontumax", "Skazany na 2 dni więzienia i 2 grzywny na pozew Lewka Abramowicza"),
])

merge_or_add("Lewko", "Abramowicz", "Lewko Abramowicz", "Kraśnik", "Niewierny mieszkaniec Kraśnika dochodzący należności (1724)", [
    w(358, "1724", "Lewko Abramowicz", "Powód", "Uzyskanie kontumacji na Józefie Zdybie"),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz", "Kraśnik", "Sławetny burmistrz i cechmistrz krawiecki kraśnicki (1724–1725)", [
    w(358, "1724", "Szymon Stankiewicz", "Protestant", "Protestacje przeciw Janowi Chordejowskiemu z żoną o pobicie i obelgę o 'szkole żydowskiej'"),
    w(360, "1724", "Szymon Stankiewicz", "Instygator inkwizycji", "Zeznanie Szymona Łomnickiego o zniewadze ze strony Chordejowskiej"),
    w(361, "1724", "Szymon Stankiewicz", "Instygator / protestant", "Zeznanie Józefowej Macałowej o wyzwiskach i protestacja przeciw Chordejowskiemu"),
    w(364, "1724", "Szymon Stankiewicz", "Instygator inkwizycji", "Zeznanie Michała Żmindy o pogoni Chordejowskiej od kościoła Św. Ducha"),
    w(365, "1724", "Szymon Stankiewicz", "Powód / burmistrz i cechmistrz", "Wyrok nakazujący Chordejowskiemu przeprosiny w domu Stankiewicza"),
    w(366, "1724", "Szymon Stankiewicz", "Powód", "Dokończenie wyroku: 3 funty wosku (w tym dla cechu krawieckiego) i 3 dni więzienia"),
    w(370, "1725", "Szymon Stankiewicz", "Burmistrz", "Przekazanie rezydencji Jakubowi Gizińskiemu oraz udział w intromisjach Rycierza i Buleja"),
    w(371, "1725", "Szymon Stankiewicz", "Burmistrz", "Komisarz przy intromisji ćwierci Trojczakowskiej"),
    w(372, "1725", "Szymon Stankiewicz", "Burmistrz", "Dokończenie listy deputowanych przy intromisji"),
    w(375, "1725", "Szymon Stankiewicz", "Świadek / cechmistrz", "Spór o ubieranie ołtarzy na Boże Ciało przed kamienicą Żmindy i Gabryela"),
])

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "Sławetny ławnik i mieszczanin kraśnicki (1724–1725)", [
    w(358, "1724", "Jan Chordejowski", "Pozwany", "Protestacje Szymona Stankiewicza o pobicie i obelgi żony"),
    w(361, "1724", "Jan Chordejowski", "Pozwany", "Protestacja Stankiewicza o próbę zaprzania się zniewagi przez żonę"),
    w(364, "1724", "Jan Chordejowski", "Pozwany", "Zeznanie Michała Żmindy o słowach jego żony przeciw Stankiewiczowi"),
    w(365, "1724", "Jan Chordejowski", "Pozwany / ławnik", "Wyrok nakazujący przeprosiny dla burmistrza Stankiewicza"),
    w(366, "1724", "Jan Chordejowski", "Skazany", "Kara wosku, 3 dni więzienia dla żony i vadium 14 grzywien"),
    w(368, "1725", "Jan Chordejowski", "Instygator miejski", "Wniesienie skargi obyczajowej przeciw Pawłowi Mazurkowi i Maryannie Kidaczowej"),
    w(372, "1725", "Jan Chordejowski", "Poszkodowany", "Obdukcja rany krwawej w lewym uchu zadanej kijem przez Pawła Tokarczyka"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "Sławetny ławnik i mieszczanin kraśnicki (1724–1725)", [
    w(359, "1724", "Jan Grymuza", "Protestant", "Protestacja z żoną i Kazimierzem Trochowiczem przeciw Mikołajowi Okoniowi o pobicie córki"),
    w(367, "1725", "Jan Grymuza", "Pozwany", "Sprawa o szkody polne Tomasza Zdyba"),
    w(370, "1725", "Jan Grymuza", "Ławnik", "Udział w intromisji roli Pyzikowskiej dla Grzegorza Rycierza"),
    w(371, "1725", "Jan Grymuza", "Ławnik", "Komisarz przy intromisji ćwierci Trojczakowskiej"),
    w(372, "1725", "Jan Grymuza", "Ławnik", "Udział w intromisji ćwierci Trojczakowskiej"),
    w(374, "1725", "Jan Grymuza", "Ławnik", "Udział w intromisji półłanka płownikowskiego dla Wojciecha Wolaka"),
])

merge_or_add("Kazimierz", "Trochowicz", "Trochowicz", "Kraśnik", "Mieszczanin kraśnicki współprotestujący z Janem Grymuzą (1724)", [
    w(359, "1724", "Kazimierz Trochowicz", "Współprotestant", "Współprotestacja przeciw Mikołajowi Okoniowi"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń, Okon", "Kraśnik", "Sławetny ławnik i cechmistrz szewski kraśnicki (1724–1725)", [
    w(359, "1724", "Mikołay Okoń", "Obwiniony", "Protestacje Jana Grymuzy o wyzwiska i poturbowanie córki"),
    w(367, "1725", "Mikołay Okoń", "Pozwany", "Sprawa o szkody polne Tomasza Zdyba"),
    w(371, "1725", "Mikołay Okon", "Cechmistrz szewski / protestant", "Protestacje przeciw Janowi Potokowiczowi (o kałamarz i pobicie) oraz Kazimierzowi Stankiewiczowi"),
    w(372, "1725", "Mikołay Okon", "Ławnik / cechmistrz", "Intromisja ćwierci Trojczakowskiej oraz proces z Janem Potokowiczem"),
    w(373, "1725", "Mikołay Okoń", "Powód / cechmistrz", "Wygrana z Janem Potokowiczem (8 grzywien i tydzień więzienia dla pozwanego)"),
    w(374, "1725", "Mikołay Okoń", "Powód / cechmistrz", "Dylacja w sprawie zarzutu kradzieży krowy Pinkwasowi"),
])

merge_or_add("Adamowa", "Płownikowa", "Płownikowa", "Kraśnik", "Uczciwa mieszczka pobita pługiem w nocy przez Nowaczyka (1724)", [
    w(359, "1724", "Adamowa Płownikowa", "Protestantka", "Protestacja przeciw Mikołajowi Nowaczykowi o rozbicie pieca i zranienie pługiem"),
])

merge_or_add("Mikołaj", "Nowaczyk", "Nowaczyk", "Kraśnik", "Mieszczanin oskarżony o nocne najście i groźbę podpalenia (1724)", [
    w(359, "1724", "Mikołay Nowaczyk", "Obwiniony", "Protestacje Adamowej Płownikowej i Wojciecha Wolarczyka"),
])

merge_or_add("Wojciech", "Wolarczyk", "Wolarczyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1724)", [
    w(359, "1724", "Woyciech Wolarczyk", "Protestant", "Protestacja przeciw Mikołajowi Nowaczykowi o nocne najście"),
    w(360, "1724", "Woyciech Wolarczyk", "Protestant", "Dokończenie protestacji o poparzone ręce przy obronie chałupy"),
])

merge_or_add("Józefowa", "Macałowa", "Macałowa", "Kraśnik", "Uczciwa wdowa kraśnicka (1724–1725)", [
    w(360, "1724", "Wdowa Macałowa", "Powódka", "Dylacja przeciw Matyjaszowi Maruszczykowi o pobicie dziewczyny"),
    w(361, "1724", "Jozefowa Macałowa", "Świadek", "Zeznanie w inkwizycji Szymona Stankiewicza o wyzwiskach Janowej Chordejowskiej"),
    w(368, "1725", "Jozefowa Macałowa", "Instygatorka / poszkodowana", "Inkwizycja i obdukcja ran zadanych przez Sękowiczową i zięcia"),
])

merge_or_add("Matyjasz", "Maruszczyk", "Maruszczyk", "Kraśnik", "Mieszczanin pozwany o uderzenie dziewczyny Macałowej (1724)", [
    w(360, "1724", "Matyasz Maruszczyk", "Pozwany", "Dylacja w sporze z wdową Macałową"),
])

merge_or_add("Szymon", "Rzemieślnik", "Rzemieślnik, Łomnicki", "Kraśnik", "Pan Szymon Łomnicki, świadek Szymona Stankiewicza (1724)", [
    w(360, "1724", "Pan Szymon Łomnicki", "Świadek", "Zeznanie o pogoni Chordejowskiej za Szymonem Stankiewiczem od kościoła"),
])

merge_or_add("Janowa", "Chordejowska", "Chordejowska", "Kraśnik", "Sławetna żona Jana Chordejowskiego (1724)", [
    w(360, "1724", "Janowa Chordejowska", "Wzmiankowana", "Zeznanie świadka o wyzwiskach rzucanych za Stankiewiczem"),
    w(361, "1724", "Janowa Chordejowska", "Obwiniona", "Zeznanie Józefowej Macałowej o wyzwiskach ('moskiewski chodak', 'przechrztę')"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "Były burmistrz kraśnicki (1724)", [
    w(361, "1724", "Barankowicz", "Były burmistrz", "Wzmiankowany w protestacji Stankiewicza przeciw Chordejowskiemu"),
])

merge_or_add("Laybuś", "Markowicz Chayko", "Laybuś Markowicz Chayko", "Kraśnik", "Niewierny mieszkaniec Kraśnika przejmujący ogródek kowalikowski (1724)", [
    w(361, "1724", "Laybuś Markowicz Chayko", "Nabywca ogrodu", "Wymierzenie i oddanie ogródka kowalikowskiego nad rzeką (zł 30)"),
])

merge_or_add("Szymon", "Jankowicz", "Szymon Jankowicz", "Kraśnik", "Właściciel ogródka sąsiadującego z ogrodem kowalikowskim (1724)", [
    w(361, "1724", "Szymon Jankowicz", "Sąsiad", "Jego miedza wyznaczała granicę ogródka kowalikowskiego"),
])

merge_or_add("Jan", "Kowalik", "Kowalik", "Kraśnik", "Uczciwy były właściciel ogródka kowalikowskiego (1724)", [
    w(361, "1724", "Jan Kowalik", "Zbywca / odbiorca dopłaty", "Otrzymał zł 10 dopłaty kosztów od Laybusia Markowicza Chayki"),
])

merge_or_add("Berek", "Chayko", "Berek Chayko", "Kraśnik", "Niewierny właściciel winiarni nad rzeką przy młynie miejskim (1724)", [
    w(361, "1724", "Berek Chayko", "Sąsiad / winiarz", "Od jego winiarni mierzono długość ogródka kowalikowskiego (62 łokcie)"),
])

merge_or_add("Paweł", "Mazurek", "Mazurek", "Kraśnik", "Mieszczanin uwikłany w nocną bójkę i romans z kidaczową (1724–1725)", [
    w(362, "1724", "Paweł Mazurek", "Instygator / uczestnik zajścia", "Inkwizycja o nocnych schadzkach pod lipą i skardze do wójta"),
    w(363, "1724", "Paweł Mazurek", "Obwiniony", "Zeznania siedmiu świadków o nocnych spotkaniach i pobiciu dziewczyny"),
    w(365, "1724", "Mazurek", "Poszkodowany", "Zeznanie Relianka o pobiciu go przez żonę Boruchową"),
    w(368, "1725", "Paweł Mazurek", "Obwiniony", "Sprawa instygatorska Jana Chordejowskiego przeciw Mazurkowi i Kidaczowej"),
])

merge_or_add("Jan", "Posorub", "Posorub", "Kraśnik", "Furman najęty przez pana Starowskiego, świadek (1724)", [
    w(362, "1724", "Jan Posorub", "Świadek", "Zeznanie o spotkaniu Mazurka z kidaczową pod lipą i wezwaniu przez wójta"),
])

merge_or_add("J.M. Pan", "Starowski", "Starowski", "Brzozówka / Kraśnik", "Pan szlachecki odwożący żonę do Brzozówki (1724)", [
    w(362, "1724", "Pan Starowski", "Pracodawca świadka", "Najmował Jana Posoruba do odwiezienia żony do Brzozówki"),
])

merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(362, "1724", "Marcin Zdyb", "Świadek", "Zeznanie o spotkaniu pary pod wierzbą w ogrodzie koporowskim"),
    w(363, "1724", "Marcin Zdyb", "Świadek", "Dokończenie zeznania o spotkaniu pary z Matyjaszem Łysiem pod gruszą"),
])

merge_or_add("Franek", "Jardzyk", "Jardzyk, Franek Jardzyk", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(362, "1724", "Franek Jardzyk", "Wzmiankowany", "Jego dziewka była obecna w ogrodzie koporowskim"),
    w(363, "1724", "Fran. Jardzyk", "Świadek", "Zeznanie o nocnych spotkaniach Mazurka i widokiem zakrwawionej dziewczyny"),
])

merge_or_add("Matyjasz", "Łyś", "Łyś", "Kraśnik", "Szwagier Marcina Zdyba, świadek (1724)", [
    w(363, "1724", "Matyasz Łyś", "Świadek / obserwator", "Towarzyszył Marcinowi Zdybowi pod gruszą Zyskowskiego"),
])

merge_or_add("Marcin", "Kuślak", "Kuślak", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek (1724)", [
    w(363, "1724", "Marcin Kuślak", "Świadek", "Zeznanie o pościgu za parą spod stodoły w drodze po leki dla żony"),
])

merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy świadek w sprawie Mazurka (1724)", [
    w(363, "1724", "Bartosz Zdyb", "Świadek", "Potwierdzenie częstych schadzek pary we dnie i w nocy"),
])

merge_or_add("Michał", "Welak", "Welak", "Kraśnik", "Świadek w sprawie Mazurka (1724)", [
    w(363, "1724", "Michał Welak", "Świadek", "Potwierdzenie zeznań przedmówcy (hac similia recognovit)"),
])

merge_or_add("Matyjasz", "Truskawa", "Truskawa, Zięć Truskawin", "Kraśnik", "Uczciwy zięć Truskawy, świadek (1724)", [
    w(363, "1724", "Matyasz Zięć Truskawin", "Świadek", "Potwierdzenie zeznań w sprawie Mazurka"),
])

merge_or_add("Jan", "Poradzka", "Poradzka", "Rudnik", "Pracowity ze wsi Rudnik dochodzący bójki w Wilkołazach (1724)", [
    w(364, "1724", "Jan Poradzka", "Instygator inkwizycji", "Inkwizycja z zeznaniem Pawła Sępnika ze Szydłowa"),
])

merge_or_add("Paweł", "Sępnik", "Sępnik", "Szydłów", "Pracowity ze wsi Szydłowa, świadek bójki w Wilkołazach (1724)", [
    w(364, "1724", "Paweł Sępnik", "Świadek", "Relacja o bójce chłopów w Wilkołazach i wyrwaniu woreczka z pieniędzmi"),
])

merge_or_add("J.M. Pan", "Poniatowski", "Poniatowski", "Wilkołaz / okolica", "Pan szlachecki, którego syn podniósł woreczek z pieniędzmi (1724)", [
    w(364, "1724", "Pan Poniatowski", "Ojciec poszkodowanego", "Jego synowi Wojciech Pyzik wyrwał woreczek z zł 5 gr 15"),
])

merge_or_add("Wojciech", "Pyzik", "Pyzik", "Wilkołaz / Kraśnik", "Brat koszyków oskarżony o pobicie syna Poniatowskiego (1724)", [
    w(364, "1724", "Woyciech Pyzik", "Sprawca napaści", "Wydarł woreczek z pieniędzmi i uderzył syna Poniatowskiego w Wilkołazach"),
])

merge_or_add("Andrzej", "Boguta", "Boguta", "Kraśnik", "Uczciwy mieszczanin kraśnicki poszkodowany w tatarce (1724)", [
    w(365, "1724", "Andrzey Boguta", "Powód", "Wygrana z Marcinem Tarasowiczem i sąsiadami o kopę tatarki"),
])

merge_or_add("Marcin", "Tarasowicz", "Tarasowicz", "Kraśnik", "Uczciwy mieszczanin pozwany o szkodę w tatarce (1724)", [
    w(365, "1724", "Marcin Tarasowicz", "Pozwany", "Nakaz oddania kopy tatarki Andrzejowi Bogucie"),
])

merge_or_add("Jakub", "Tokarz", "Tokarz", "Kraśnik", "Mieszczanin pozwany o szkodę w tatarce Andrzeja Boguty (1724)", [
    w(365, "1724", "Jakub Tokarz", "Pozwany", "Współodpowiedzialny za szkodę w tatarce Boguty"),
])

merge_or_add("Maryanna", "Tokarzowa", "Tokarzowa", "Kraśnik", "Mieszczka pozwana o szkodę w tatarce Andrzeja Boguty (1724)", [
    w(365, "1724", "Maryanna Tokarzowa", "Pozwana", "Współodpowiedzialna za szkodę w tatarce Boguty"),
])

merge_or_add("Jan", "Taraszek", "Taraszek", "Kraśnik", "Mieszczanin obecny przy wizji i pozwany o szkodę Boguty (1724)", [
    w(365, "1724", "Jan Taraszek", "Pozwany / obecny przy wizji", "Obecny przy wizji szkody i współzobowiązany do zwrotu tatarki"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "Sławetny pisarz miejski kraśnicki (1724–1725)", [
    w(365, "1724", "Andrzej Sadowski", "Pisarz miejski", "Deputowany do wizji szkody w tatarce Andrzeja Boguty"),
    w(369, "1725", "Andrzej Sadowski", "Świadek / pisarz", "Zeznanie pod przysięgą w sprawie podpalenia domu Antoniego Mrozowskiego"),
    w(370, "1725", "Andrzej Sadowski", "Pisarz miejski", "Spisanie intromisji Rycierza i Buleja"),
    w(372, "1725", "Andrzej Sadowski", "Pisarz miejski", "Spisanie intromisji ćwierci Trojczakowskiej"),
    w(374, "1725", "Andrzej Sadowski", "Pisarz miejski", "Spisanie intromisji półłanka płownikowskiego"),
])

merge_or_add("Niewierna", "Boruchowa", "Boruchowa", "Kraśnik", "Niewierna kobieta, która uderzyła Mazurka polanem (1724)", [
    w(365, "1724", "Boruchowa", "Sprawczyni pobicia", "Zeznanie Relianka o pobiciu Mazurka na polach"),
])

merge_or_add("Katarzyna", "Gwizdałowa", "Gwizdałowa", "Kraśnik", "Skazana na chłostę na czterech rogach miasta za nierząd (1724)", [
    w(366, "1724", "Katarzyna Gwizdałowa", "Skazana", "Skazana na po 30 plag na czterech rogach miasta za cudzołóstwo w winiarni Leybusia"),
    w(367, "1724", "Katarzyna Gwizdałowa", "Skazana / zeznająca", "Przyznała się do grzechu z Sobestyjanem Pastuchem"),
])

merge_or_add("Maryanna", "Wolarczykowa", "Wolarczykowa", "Kraśnik", "Żona Matyjasza Wolarczyka skazana za rajfurstwo (1724)", [
    w(366, "1724", "Maryanna Wolarczykowa", "Skazana", "Sprowadzała Katarzynę Gwizdałową do winiarni Leybusia Chayki"),
])

merge_or_add("Leybuś", "Chayko", "Leybuś Chayko", "Kraśnik", "Niewierny właściciel winiarni w Kraśniku (1724)", [
    w(366, "1724", "Leybuś Chayko", "Właściciel winiarni", "W jego winiarni dochodziło do schadzek Gwizdałowej"),
])

merge_or_add("Matyjasz", "Wolarczyk", "Matyjasz Wolarczyk", "Kraśnik", "Mąż Maryanny Wolarczykowej odbywający pokutę kościelną za żonę (1724)", [
    w(366, "1724", "Matyasz Wolarczyk", "Skazany (za żonę)", "4 funty wosku, leżenie krzyżem przez 3 dni świąt Bożego Narodzenia, 4 grzywny i tydzień więzienia"),
])

merge_or_add("Sobestyjan", "Pastuch", "Pastuch", "Modliborzyce / Szydłów", "Uczciwy pasterz wskazany w zeznaniach Katarzyny Gwizdałowej (1724)", [
    w(367, "1724", "Sobestyan Pastuch", "Wskazany wspólnik", "Katarzyna Gwizdałowa przyznała się do grzechu z nim"),
])

merge_or_add("Kasperyna", "Białowiczowa", "Białowiczowa, Lewkowiczowa", "Kraśnik", "Niewierna wierzycielka dochodząca długu z prowizją (1725)", [
    w(367, "1725", "Kasperyna Białowiczowa Lewkowiczowa", "Powódka", "Wyrok przeciw Matyjaszowi Zagoyskiemu na zł 68 gr 10 w czterech ratach"),
])

merge_or_add("Matyjasz", "Zagoyski", "Zagoyski", "Kraśnik", "Uczciwy dłużnik Kasperyny Białowiczowej (1725)", [
    w(367, "1725", "Maty. Zagoyski", "Pozwany / dłużnik", "Nakaz spłaty długu zł 35 wraz z odsetkami (łącznie zł 68 gr 10)"),
])

merge_or_add("Tomasz", "Zdyb", "Zdyb", "Kraśnik", "Uczciwy mieszczanin kraśnicki dochodzący szkód polnych (1725)", [
    w(367, "1725", "Tomasz Zdyb", "Powód", "Proces przeciw Mikołajowi Okoniowi, Janowi Grymuzie i 16 innym osobom"),
    w(368, "1725", "Tomasz Zdyb", "Powód", "Wyrok nakazujący wypłatę odszkodowania z rejestru w grochu, owsie i tatarce"),
])

merge_or_add("Maryanna", "Kidaczowa", "Kidaczowa", "Kraśnik", "Mieszkanka obwiniona w sprawie obyczajowej z Pawłem Mazurkiem (1725)", [
    w(368, "1725", "Maryanna Kidaczowa", "Obwiniona", "Oskarżona przez instygatora Jana Chordejowskiego"),
])

merge_or_add("Jan", "Saczka", "Saczka", "Kraśnik", "Pracowity świadek w sprawie pobicia Józefowej Macałowej (1725)", [
    w(368, "1725", "Jan Saczka", "Świadek", "Zeznanie o bójce na chałupie z udziałem zięcia Laydzikowego"),
])

merge_or_add("N.", "Zięć Laydzikowy", "Zięć Laydzikowy", "Kraśnik", "Sprawca pobicia Józefowej Macałowej (1725)", [
    w(368, "1725", "Zięć Laydzikowy", "Sprawca pobicia", "Bicie Józefowej Macałowej po głowie obiema rękami"),
])

merge_or_add("N.", "Sękowiczowa", "Sękowiczowa", "Kraśnik", "Mieszczka wskazana w obdukcji ran Józefowej Macałowej (1725)", [
    w(368, "1725", "Sękowiczowa", "Obwiniona", "Wskazana wspólnie z zięciem w obdukcji ran Macałowej"),
])

merge_or_add("J.W. Pan Andrzej", "Boryszowski", "Boryszowski", "Kraśnik / Tarnów", "Wielmożny stolnik tarnowski i burgrabia klucza kraśnickiego (1725)", [
    w(369, "1725", "Andrzey Boryszowski", "Burgrabia / przewodniczący", "Obecny przy inkwizycji w sprawie podpalenia domu Antoniego Mrozowskiego"),
])

merge_or_add("J.M. Pan Szymon", "Wróblowski", "Wróblowski, Wroblowski", "Kraśnik", "Jegomość pan wszczynający inkwizycję o podpalenie (1725)", [
    w(369, "1725", "Szymon Wroblowski", "Instygator inkwizycji", "Współwnioskodawca inkwizycji o podpalenie domu Mrozowskiego"),
])

merge_or_add("J.M. Pan Grzegorz", "Ziembarski", "Ziembarski", "Kraśnik", "Jegomość pan wszczynający inkwizycję o podpalenie (1725)", [
    w(369, "1725", "Grzegorz Ziembarski", "Instygator inkwizycji", "Współwnioskodawca inkwizycji o podpalenie domu Mrozowskiego"),
])

merge_or_add("N.", "Szymańska Wdowa", "Szymańska Wdowa", "Kraśnik", "Uciwa wdowa, której syn zeznawał o pożarze (1725)", [
    w(369, "1725", "Szymańska Wdowa", "Matka świadka", "Jej syn wezwał ratunek do płonącego domu Antoniego Mrozowskiego"),
])

merge_or_add("Wawrzyniec", "Laskowski", "Laskowski", "Kraśnik", "Uczciwy mieszczanin obecny przy wykryciu pożaru (1725)", [
    w(369, "1725", "Wawrzyniec Laskowski", "Świadek", "Wspólnie z synem Szymańskiej wszczął alarm pożarowy"),
])

merge_or_add("Bartosz", "Kładkowski", "Kładkowski", "Kraśnik", "Uczciwy winiarz kraśnicki, świadek pożaru (1725)", [
    w(369, "1725", "Bart. Kładkowski", "Świadek / winiarz", "Zeznanie o ogniu w komórce pełnej siana, słomy i owsa"),
])

merge_or_add("Jakub", "Giziński", "Giziński, Gizinski", "Kraśnik", "Sławetny burmistrz kraśnicki (1725)", [
    w(370, "1725", "Jakub Gizinski", "Burmistrz", "Objął rezydencję 15 III 1725 r. od Szymona Stankiewicza"),
    w(375, "1725", "Jakub Gizinski", "Burmistrz", "Przekazał rezydencję Wawrzyńcowi Pilaszkowiczowi"),
])

merge_or_add("Herszek", "Laybusiowicz", "Herszek Laybusiowicz", "Kraśnik", "Niewierny kupiec dochodzący długu od furmana (1725)", [
    w(370, "1725", "Herszek Laybusiowicz", "Wierzyciel", "Przyprowadził konia i 2 homonta furmana do taksacji (zł 59 gr 10)"),
])

merge_or_add("Grzegorz", "Rycierz", "Rycierz", "Kraśnik", "Uczciwy mieszczanin, nabywca roli Pyzikowskiej (1725)", [
    w(370, "1725", "Grzegorz Rycierz", "Nabywca roli", "Kupno kwatery roli Pyzikowskiej z chałupą i stodołą od Szymona Wiatrka za zł 60"),
])

merge_or_add("Jadwiga", "Rycierzowa", "Rycierzowa", "Kraśnik", "Żona Grzegorza Rycierza, współnabywczyni roli (1725)", [
    w(370, "1725", "Jadwiga Rycierzowa", "Nabywczyni roli", "Współzakup kwatery roli Pyzikowskiej za zł 60"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "Sławetny ławnik przysięgły kraśnicki (1725)", [
    w(370, "1725", "Woyciech Tokarz", "Ławnik", "Udział w intromisji roli Pyzikowskiej dla Grzegorza Rycierza"),
    w(374, "1725", "Woyciech Tokarz", "Ławnik", "Udział w intromisji półłanka płownikowskiego dla Wojciecha Wolaka"),
])

merge_or_add("Jakub", "Świętek", "Świętek, Swiętek", "Kraśnik", "Uczciwy mieszczanin sprzedający łąkę (1725)", [
    w(370, "1725", "Jakub Swiętek", "Sprzedawca łąki", "Sprzedał łąkę Janowi Bulejowi za zł 18"),
])

merge_or_add("Jan", "Bulej", "Bulej", "Kraśnik", "Uczciwy nabywca łąki od Jakuba Świętka (1725)", [
    w(370, "1725", "Jan Buley", "Nabywca łąki", "Kupno łąki między miedzami Decyka i Żmindy za zł 18"),
])

merge_or_add("Stanisław", "Decyk", "Decyk", "Kraśnik", "Uczciwy sąsiad łąki i świadek intromisji (1725)", [
    w(370, "1725", "Stanisław Decyk", "Sąsiad / świadek", "Sąsiad łąki Buleja od grobli i świadek intromisji"),
])

merge_or_add("Jan", "Potokowicz", "Potokowicz", "Kraśnik", "Uczciwy szewc kraśnicki skazany za pobicie cechmistrza Okonia (1725)", [
    w(371, "1725", "Jan Potokowicz", "Pozwany", "Protestacja cechmistrza Mikołaja Okonia o pobicie przy upominaniu się o kałamarz"),
    w(372, "1725", "Jan Potokowicz", "Pozwany", "Wygrana Błażejowskiego o czynsz i protestacja Okonia o krowę Pinkwasa"),
    w(373, "1725", "Jan Potokowicz", "Skazany", "Wyrok: 8 grzywien, tydzień więzienia i przeprosiny cechmistrza Okonia"),
    w(374, "1725", "Jan Potokowicz", "Pozwany", "Dylacja na świadków w sprawie zarzutu kradzieży krowy"),
])

merge_or_add("Kazimierz", "Stankiewicz", "Kazimierz Stankiewicz", "Kraśnik", "Uczciwy członek cechu szewskiego pozwany przez cechmistrza (1725)", [
    w(371, "1725", "Kazimierz Stankiewicz", "Pozwany", "Protestacja cechmistrza Okonia o zabranie trunków bez konsensu i obrazę cechu"),
])

merge_or_add("Tomasz", "Trojczak", "Tomasz Trojczak, Troyczak", "Kraśnik", "Były posiadacz pustej ćwierci Trojczakowskiej (zm. przed 1725)", [
    w(371, "1725", "Tomasz Troyczak", "Poprzedni właściciel", "Jego sukcesorowie sprzedali ćwierć roli Stanisławowi Biegajowi za zł 28"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik, Woycik", "Kraśnik", "Uczciwy sąsiad obecny przy intromisji ćwierci Trojczakowskiej (1725)", [
    w(372, "1725", "Łukasz Woycik", "Świadek", "Sąsiad obecny przy intromisji Biegaja"),
])

merge_or_add("Paweł", "Tokarczyk", "Tokarczyk", "Kraśnik", "Uczciwy mieszczanin oskarżony o zranienie Jana Chordejowskiego (1725)", [
    w(372, "1725", "Paweł Tokarczyk", "Obwiniony", "Wskazany w obdukcji rany ucha Jana Chordejowskiego"),
])

merge_or_add("Wojciech", "Wolak", "Wolak", "Kraśnik", "Uczciwy nabywca części półłanka płownikowskiego (1725)", [
    w(374, "1725", "Woyciech Wolak", "Nabywca roli", "Kupno części półłanka od Adama Płownika za zł 50"),
])

merge_or_add("Sobestyjan", "Kuślak", "Kuślak", "Kraśnik", "Sąsiad półłanka płownikowskiego (1725)", [
    w(374, "1725", "Sobestyan Kuślak", "Sąsiad", "Jego miedza graniczyła z półłankiem sprzedanym Wojciechowi Wolakowi"),
])

merge_or_add("Bartosz", "Decyk", "Decyk", "Kraśnik", "Sąsiad półłanka płownikowskiego (1725)", [
    w(374, "1725", "Bartosz Decyk", "Sąsiad", "Jego miedza graniczyła z półłankiem sprzedanym Wojciechowi Wolakowi"),
])

merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "Sławetny ławnik kraśnicki (1725)", [
    w(374, "1725", "Andrzey Zdyb", "Ławnik", "Komisarz przy intromisji półłanka płownikowskiego"),
])

merge_or_add("Matyjasz", "Krug", "Krug", "Kraśnik", "Uczciwy mieszczanin, powód przeciw Stanisławowi Pyzikowi (1725)", [
    w(374, "1725", "Matyasz Krug", "Powód", "Wyrok przeciw Stanisławowi Pyzikowi za bezpodstawne pomówienie o kradzież"),
    w(375, "1725", "Matyasz Krug", "Powód", "Dokończenie wyroku: przeproszenie w domu i vadium 6 grzywien"),
])

merge_or_add("Stanisław", "Pyzik", "Pyzik", "Kraśnik", "Mieszczanin skazany za zniewagę Matyjasza Kruga (1725)", [
    w(374, "1725", "Stanisław Pyzik", "Skazany", "2 grzywny sądowi i 3 dni więzienia za nieudowodnione pomówienie"),
    w(375, "1725", "Stanisław Pyzik", "Skazany", "Nakaz przeprosin w domu Kruga i zwrot kosztów prawnych"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "Sławetny burmistrz kraśnicki obejmujący rezydencję (1725)", [
    w(375, "1725", "Wawrzyniec Pilaszkowicz", "Burmistrz", "Objął rezydencję burmistrzowską od Jakuba Gizińskiego"),
])

merge_or_add("Matyjasz", "Pełka", "Pełka", "Kraśnik", "Strażnik zamkowy składający przysięgę na urząd (1725)", [
    w(375, "1725", "Matyasz Pełka", "Strażnik", "Przysięga na strażnikostwo za sukmanę (zł 32), czapkę i pas żółty"),
])

merge_or_add("Stanisław", "Skowroński", "Skowroński, Skowronski", "Kraśnik", "Uczciwy mieszczanin, świadek sporu o ołtarze na Boże Ciało (1725)", [
    w(375, "1725", "Stanisław Skowronski", "Świadek", "Zeznanie o rozmowie kowala z Budzynia ze Szymonem Stankiewiczem u Kochli"),
])

merge_or_add("Jan", "Bochner", "Bochner", "Kraśnik", "Uczciwy ślusarz kraśnicki, świadek sporu o ołtarze (1725)", [
    w(375, "1725", "Jan Bochner", "Świadek / ślusarz", "Relacja z rozmowy pod kamienicą Żmindy i w karczmie Kochli"),
])

merge_or_add("Gabryel", "Hendel", "Hendel", "Kraśnik", "Kowal kraśnicki wzmiankowany w sporze o ubieranie ołtarza (1725)", [
    w(375, "1725", "Gabryel", "Kowal / właściciel domu", "Spór o to, czy ołtarz ma stać przed jego domem, czy pod Żmindą"),
])

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #351-#375
known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            known_vocab.add(v)
            known_vocab.add(v.rstrip("?"))

missing = set()
total_tokens = 0
for rec in main_data:
    if int(rec["nr_skanu"]) < 351:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in known_vocab
                and clean not in known_vocab
                and f"{clean}?" not in known_vocab
                and last_word not in known_vocab
            ):
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part15.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part15.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part15.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 15: {total_tokens}/{total_tokens} (100%).")
