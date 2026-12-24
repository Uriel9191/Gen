#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 17 (skany #401-#425) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part17.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part16.json i main_data_j26_part17.json.
"""

import csv
import json
import re

with open("gen_data_j26_part16.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part17.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1725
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


# --- Aktualizacje i nowe profile z Partii 17 (skany #401-#425, lata 1725-1726) ---

merge_or_add("Kazimierz", "Młynarczyk", "Młynarczyk", "Kraśnik", "mieszczanin, młynarz", [
    w(401, 1725, "Młynarczyk", "powód", "występuje przeciw Dawnemu o zatrzymane suknie"),
])

merge_or_add("(nieznany z imienia)", "Dawny", "Dawny?", "Kraśnik", "mieszczanin", [
    w(401, 1725, "Dawny", "pozwany", "nakazany do dobrowolnego zwrotu sukni Kazimierzowi Młynarczykowi"),
])

merge_or_add("Jan", "Łodzonek", "Łodzonek", "Kraśnik", "mieszczanin", [
    w(401, 1725, "Łodzonek", "protestujący", "protestuje przeciw Wojciechowi Jardzykowi o obelgi i zajście przy młynie"),
    w(402, 1725, "Łodzonek", "protestujący", "przedmiot reprotestacji Wojciecha Jardzyka o szkody i kradzież w młynie"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin, młynarz", [
    w(401, 1725, "Jardzyk", "reprotestujący", "reprotestuje przeciw Janowi Łodzonkowi o pobicie jego żony przed wrotami"),
    w(402, 1725, "Jardzyk", "świadek / uczestnik", "zeznaje pod przysięgą w inkwizycji Stanisława Relianka (2 XI 1725)"),
    w(403, 1725, "Jardzyk", "świadek (dublet)", "wzmiankowany na dublecie klatki fol. 198v"),
])

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(402, 1725, "Relianek", "powód", "prowadzi inkwizycję z 2 XI 1725 r. przeciw Pawłowi Wiatrowi"),
    w(403, 1725, "Relianek", "powód (dublet)", "wzmiankowany na dublecie fol. 198v"),
    w(404, 1725, "Relianek", "powód / pozwany", "uczestnik sporu z Pawłem Wiatrkiem o bójkę i pasienie bydła"),
    w(405, 1725, "Relianek", "pozwany", "w sprawie z Pawłem Wiatrkiem (dylacja 31 X 1725)"),
])

merge_or_add("Paweł", "Wiatr", "Wiatr, Wiatrek", "Kraśnik", "mieszczanin", [
    w(402, 1725, "Wiatr", "pozwany", "wzmiankowany w inkwizycji Stanisława Relianka"),
    w(403, 1725, "Wiatr", "pozwany (dublet)", "wzmiankowany na dublecie fol. 198v"),
    w(404, 1725, "Wiatr", "uczestnik zajścia", "zeznania o pobiciu chłopca w polu"),
    w(405, 1725, "Wiatr", "powód", "pozywa Stanisława Relianka (dylacja do poniedziałku)"),
])

merge_or_add("Bartłomiej", "Dąbrowski", "Dąbrowski?", "Kraśnik", "mieszczanin", [
    w(402, 1725, "Dąbrowski?", "wzmiankowany", "wzmiankowany w kontekście zajścia opisanego na k. 198v"),
])

merge_or_add("Szymon", "Madeyczyk", "Madeyczyk", "Kraśnik", "mieszczanin", [
    w(404, 1725, "Madeyczyk", "uczestnik zajścia", "uderza chłopca i odbiera mu bicz na polu Pana Błażejowskiego"),
])

merge_or_add("N.", "Wiatrkowa", "Wiatrkowa", "Kraśnik", "mieszczka, żona Pawła Wiatrka", [
    w(404, 1725, "Wiatrkowa", "uczestniczka zajścia", "wyrywa bicz i zostaje popchnięta przez Relianka"),
])

merge_or_add("Ewa", "Woźniakówna", "Woźniakówna", "Kraśnik", "mieszczka, świadek", [
    w(404, 1725, "Woźniakówna", "świadek", "zeznaje pod przysięgą o żniwach na ćwierci Madeykowskiej i zajściu przy bydle"),
])

merge_or_add("J.M. Pan", "Błażejowski", "Błażejowski", "Kraśnik / okolica", "szlachcic, właściciel gruntu", [
    w(404, 1725, "Błażejowski", "właściciel pola", "na jego polu i ćwierci Madeykowskiej doszło do sporu o pasienie bydła"),
])

merge_or_add("(rodzina)", "Madeykowski", "Madeykowski?", "Kraśnik", "posiadacze ćwierci rolnej", [
    w(404, 1725, "Madeykowski?", "właściciele ćwierci", "wzmiankowana ćwierć Madeykowska u Pana Błażejowskiego"),
])

merge_or_add("Wawrzyniec", "Pilaszkowicz", "Pilaszkowicz", "Kraśnik", "mieszczanin, burmistrz", [
    w(405, 1725, "Pilaszkowicz", "ustępujący burmistrz", "oddaje rezydencję burmistrzowską Szymonowi Stankiewiczowi przed św. Katarzyną 1725"),
    w(413, 1725, "Pilaszkowicz", "burmistrz", "przyjmuje prawo miejskie od Stanisława Bzdzika (18 VII 1725)"),
    w(423, 1726, "Pilaszkowicz", "obejmujący burmistrz", "przejmuje rezydencję od Szymona Stankiewicza (23 II 1726)"),
    w(424, 1726, "Pilaszkowicz", "burmistrz", "odnotowane objęcie rezydencji dnia 23 II 1726 r."),
])

merge_or_add("Szymon", "Stankiewicz", "Szymon Stankiewicz, Stankiewicz", "Kraśnik", "mieszczanin, burmistrz / mistrz cechowy", [
    w(405, 1725, "Szymon Stankiewicz", "obejmujący burmistrz", "przejmuje rezydencję burmistrzowską od Wawrzyńca Pilaszkowicza"),
    w(409, 1725, "Szymon Stankiewicz", "burmistrz", "pod jego rezydencją złożono protestacje (29–30 XI 1725)"),
    w(413, 1725, "Szymon Stankiewicz", "mistrz cechowy / taksator", "oszacowuje kontusz sukna francuskiego dla Pani Dzierżawczyni"),
    w(421, 1726, "Szymon Stankiewicz", "burmistrz", "przyjmuje protestację organmistrza Mikołaja Bzdzika"),
    w(422, 1726, "Szymon Stankiewicz", "burmistrz / gospodarz", "w jego domu Michał Żminda ponownie napada organmistrza"),
    w(423, 1726, "Szymon Stankiewicz", "ustępujący burmistrz", "oddaje rezydencję Wawrzyńcowi Pilaszkowiczowi (23 II 1726)"),
])

merge_or_add("Marcin", "Bąkowski", "Bąkowski", "Kraśnik", "czeladnik kowalski", [
    w(405, 1725, "Bąkowski", "poszkodowany", "składa obdukcję ran głowy po pobiciu u żyda Lachmana"),
    w(406, 1725, "Bąkowski", "powód", "pozywa Stanisława Sadowskiego o pobicie (dylacja)"),
    w(407, 1725, "Bąkowski", "powód", "prowadzi inkwizycję przeciw Sadowskiemu (świadek Kazimierz Słosiński Cetla)"),
    w(409, 1725, "Bąkowski", "pozwany", "przedmiot inkwizycji Matyjasza Liducha o zajście w karczmie Lachmana"),
    w(411, 1725, "Bąkowski", "powód", "uzyskuje dekret przeciw Janowi Liduchowi o pobicie"),
])

merge_or_add("Tomasz", "Kowalski", "Kowalski", "Kraśnik", "mistrz kowalski", [
    w(405, 1725, "Kowalski", "majster / pracodawca", "u niego służy czeladnik kowalski Marcin Bąkowski"),
])

merge_or_add("Stanisław", "Sadowski", "Sadowski", "Kraśnik", "mieszczanin", [
    w(405, 1725, "Sadowski", "pozwany", "obwiniony w obdukcji czeladnika Marcina Bąkowskiego"),
    w(406, 1725, "Sadowski", "pozwany", "otrzymuje dylację w sprawie z Marcinem Bąkowskim"),
])

merge_or_add("Matyjasz", "Rudkowski", "Rudkowski", "Kraśnik", "mieszczanin", [
    w(406, 1725, "Rudkowski", "poszkodowany", "żąda wizji z powodu kradzieży pszenicy ze stodoły (12 XI 1725)"),
    w(407, 1725, "Rudkowski", "powód", "pozywa Kazimierza Kazimierskiego o skradzioną pszenicę"),
    w(409, 1725, "Rudkowski", "protestujący", "protestuje po dekrecie przeciw Kazimierskiemu (29 XI 1725)"),
    w(416, 1726, "Rudkowski", "testator / mąż", "stawia się w urzędzie w sprawie testamentu chorej żony (25 I 1726)"),
    w(417, 1726, "Rudkowski", "testator", "składa szczegółowy zapis majątkowy i testamentowy na rzecz żony"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(406, 1725, "Tokarz", "deputat z urzędu", "przeprowadza wizję kradzieży pszenicy u Matyjasza Rudkowskiego"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(406, 1725, "Wójcik", "deputat z urzędu", "przeprowadza wizję kradzieży pszenicy u Matyjasza Rudkowskiego"),
    w(418, 1726, "Wójcik", "świadek", "zeznaje w inkwizycji Tomasza Tyrawskiego"),
    w(419, 1726, "Wójcik", "pozwany", "pozwany przez Marcina Kozę o powadzenie się w gospodzie (6 II 1726)"),
    w(420, 1726, "Wójcik", "skazany", "skazany na 4 zł grzywny i tydzień więzienia w sprawie z Marcinem Kozą"),
])

merge_or_add("(nieznany z imienia)", "Puszkarski", "Puszkarski?", "Kraśnik", "mieszczanin", [
    w(406, 1725, "Puszkarski?", "wzmiankowany sąsiad", "wzmiankowany w opisie śladu pszenicy na k. 200r"),
])

merge_or_add("Kazimierz", "Kazimierski", "Kazimierski", "Kraśnik", "mieszczanin", [
    w(406, 1725, "Kazimierski?", "sąsiad", "do jego płotu prowadził ślad skradzionej pszenicy Rudkowskiego"),
    w(407, 1725, "Kazimierski", "pozwany", "pozwany wraz z żoną przez Matyjasza Rudkowskiego o kradzież pszenicy"),
    w(408, 1725, "Kazimierski", "skazany", "skazany na 15 grzywien i tydzień więzienia po przysiędze"),
    w(409, 1725, "Kazimierski", "pozwany", "przedmiot protestacji Matyjasza Rudkowskiego po dekrecie"),
    w(411, 1725, "Kazimierski", "strona", "stawia małżonkę z synem do przysięgi według dekretu"),
])

merge_or_add("Matyjasz", "Koszykowicz", "Koszykowicz", "Kraśnik", "mieszczanin", [
    w(406, 1725, "Koszykowicz", "poszkodowany", "składa obdukcję ran głowy przeciw Sebastyjanowi Stachowiczowi"),
    w(423, 1726, "Koszykowicz", "wierzyciel", "otrzymuje ratalne zobowiązanie na 24 zł od Michała i Piotra Wolaków"),
])

merge_or_add("Sebastyjan", "Stachowicz", "Stachowicz", "Kraśnik", "mieszczanin", [
    w(406, 1725, "Stachowicz", "obwiniony", "obwiniony o pobicie w obdukcji Matyjasza Koszykowicza"),
])

merge_or_add("Kazimierz", "Słosiński", "Słosiński, Cetla", "Kraśnik", "mieszczanin (alias Cetla)", [
    w(407, 1725, "Słosiński", "świadek", "zeznaje pod przysięgą o bójce Marcina Kowalczyka u Lachmana Słomowicza"),
])

merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz, Lachman", "Kraśnik", "żyd kraśnicki, karczmarz", [
    w(407, 1725, "Lachman Słomowicz", "gospodarz szynku", "w jego karczmie dochodzi do bójki z udziałem Marcina Kowalczyka"),
    w(409, 1725, "Lachman", "gospodarz szynku", "w jego domu kłócą się Marcin Bąkowski i Matyjasz Liduch"),
    w(410, 1725, "Lachman", "gospodarz szynku", "w jego karczmie dochodzi do bójki w tańcu (zeznanie Mikołaja Trzaskawki)"),
])

merge_or_add("Marcin", "Kowalczyk", "Kowalczyk", "Kraśnik", "mieszczanin", [
    w(407, 1725, "Kowalczyk", "uczestnik bójki", "uderzony w bójce u Lachmana Słomowicza, ucieka do Kotlarczyka"),
    w(410, 1725, "Kowalczyk", "uczestnik bójki", "wchodzi w bójkę w tańcu u Lachmana"),
])

merge_or_add("(nieznany z imienia)", "Kotlarczyk", "Kotlarczyk", "Kraśnik", "mieszczanin", [
    w(407, 1725, "Kotlarczyk", "sąsiad / gospodarz", "do jego domu schronił się pobity Marcin Kowalczyk"),
])

merge_or_add("J.M. Pan", "Malborski", "Malborski", "Kraśnik / okolica", "szlachcic", [
    w(408, 1725, "Malborski", "powód", "pozywa Słojana i jego córkę o zniewagi publiczne na rynku"),
])

merge_or_add("Jakubowa", "Witkowska", "Witkowska", "Kraśnik", "mieszczka, świadek", [
    w(408, 1725, "Witkowska", "świadek", "zeznaje o kłótni między Słojanem a Stachowiczem"),
])

merge_or_add("(nieznany z imienia)", "Słojan", "Słojan", "Kraśnik", "mieszczanin", [
    w(408, 1725, "Słojan", "pozwany / skazany", "skazany na więzienie i przeprosiny, a córka na 15 grzywien w sprawie Malborskiego"),
])

merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(409, 1725, "Barankowicz", "powód", "pozywa Michała Żmindę o 12 zł (dylacja)"),
    w(412, 1725, "Barankowicz", "powód", "kontynuuje sprawę o 12 zł przeciw Michałowi Żmindzie"),
])

merge_or_add("Michał", "Żminda", "Żminda", "Kraśnik", "mieszczanin", [
    w(409, 1725, "Żminda", "pozwany", "pozwany przez Kazimierza Barankowicza o 12 zł"),
    w(412, 1725, "Żminda", "pozwany", "dalszy ciąg sprawy o 12 zł z Barankowiczem"),
    w(421, 1726, "Żminda", "oskarżony", "oskarżony przez organmistrza Mikołaja Bzdzika o napaść i oblanie piwem"),
    w(422, 1726, "Żminda", "oskarżony", "ponownie napada na organmistrza w domu Szymona Stankiewicza"),
    w(423, 1726, "Żminda", "skazany", "skazany w sprawie wójta Kaspra Frankiewicza na więzienie w Bramie Krakowskiej i 6 grzywien"),
    w(424, 1726, "Żminda", "pozwany", "dylacja w sprawie Mikołaja Bzdzika (z udziałem księży Kurpińskiego i Kozłowskiego)"),
])

merge_or_add("Adam", "Głowacki", "Głowacki", "Kraśnik", "mieszczanin", [
    w(409, 1725, "Głowacki", "protestujący", "protestuje 30 XI 1725 przeciw Andrzejowi Kurkowi o podłożenie ognia pod chałupę"),
])

merge_or_add("Andrzej", "Kurek", "Kurek", "Kraśnik", "mieszczanin", [
    w(409, 1725, "Kurek", "oskarżony o podpalenie", "oskarżony przez Adama Głowackiego o podłożenie ognia w nocy"),
])

merge_or_add("Matyjasz", "Liduch", "Liduch?", "Kraśnik", "mieszczanin", [
    w(409, 1725, "Liduch?", "powód", "prowadzi inkwizycję przeciw Marcinowi Bąkowskiemu"),
])

merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin, świadek", [
    w(409, 1725, "Pilaszkiewicz", "świadek", "zeznaje o rozwadzaniu bójki w karczmie Lachmana"),
])

merge_or_add("Mikołaj", "Trzaskawka", "Trzaskawka", "Kraśnik", "mieszczanin, świadek", [
    w(410, 1725, "Trzaskawka", "świadek", "zeznaje pod przysięgą o bójce w tańcu w karczmie Lachmana"),
])

merge_or_add("Niewierny", "Laybuś", "Laybuś", "Kraśnik", "żyd kraśnicki", [
    w(410, 1725, "Laybuś", "powód", "w sporze z Jędrychem Jankowiczem (dylacja)"),
])

merge_or_add("Jędrych", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin", [
    w(410, 1725, "Jankowicz", "pozwany", "pozwany przez żyda Laybusia i jego żonę"),
])

merge_or_add("Eliasz", "Moszkowicz", "Eliasz Moszkowicz, Moszkowicz", "Kraśnik", "żyd kraśnicki, kupiec / szynkarz", [
    w(410, 1725, "Eliasz Moszkowicz", "powód / wierzyciel", "pozywa Matyjasza Frustka o worek i dług za żyto i gorzałkę (15 zł, 3 zł 15 gr, 12 zł)"),
])

merge_or_add("Matyjasz", "Frustek", "Frustek?", "Kraśnik", "mieszczanin", [
    w(410, 1725, "Frustek?", "pozwany / dłużnik", "pozwany przez Eliasza Moszkowicza o rozliczenie zboża i gorzałki"),
])

merge_or_add("Jan", "Liduch", "Liduch?", "Kraśnik", "mieszczanin", [
    w(411, 1725, "Liduch?", "pozwany", "pozwany przez Marcina Bąkowskiego o pobicie (nakaz przysięgi)"),
])

merge_or_add("Łukasz", "Toporek", "Toporek", "Kraśnik", "mieszczanin, brat cechowy", [
    w(411, 1725, "Toporek", "powód", "prowadzi inkwizycję w sprawie kradzieży świdra/przedmiotu w cechu"),
    w(412, 1725, "Toporek", "powód", "uzyskuje dekret przeciw Andrzejowi Zynkowiczowi (6 grzywien, 3 dni więzienia)"),
])

merge_or_add("Piotr", "Potokowicz", "Potokowicz", "Kraśnik", "mieszczanin, świadek", [
    w(411, 1725, "Potokowicz", "świadek", "zeznaje o rewizji w domu Toporka i odnalezieniu rzeczy w szafie u Lisowskiego"),
])

merge_or_add("Andrzej", "Zynkowicz", "Zynkowicz", "Kraśnik", "mieszczanin, brat cechowy", [
    w(411, 1725, "Zynkowicz", "pozwany", "wzmiankowany przy inkwizycji Łukasza Toporka"),
    w(412, 1725, "Zynkowicz", "skazany", "skazany na 6 grzywien, 3 dni więzienia i przeprosiny w cechu za zniewagę Toporka"),
])

merge_or_add("(nieznany z imienia)", "Lisowski", "Lisowski", "Kraśnik", "mieszczanin", [
    w(411, 1725, "Lisowski", "posiadacz / gospodarz", "w jego szafie odnaleziono poszukiwany przedmiot cechowy"),
    w(412, 1725, "Lisowski", "wzmiankowany", "wzmiankowany przy sprawie Łukasza Toporka"),
    w(420, 1726, "Lisowski", "wierzyciel", "otrzymuje 3 zł spłaty długu od Marcina Kozy"),
])

merge_or_add("Leybuś", "Bochner", "Leybuś Bochner, Bochner", "Kraśnik", "żyd kraśnicki", [
    w(412, 1725, "Leybuś Bochner", "zeznający", "składa zeznanie w sprawie długu z Jabłońskim"),
])

merge_or_add("Stanisław", "Bzdzik", "Bzdzik", "Kraśnik", "mieszczanin (wcześniej przedmieszczanin)", [
    w(413, 1725, "Bzdzik", "przyjmujący prawo miejskie", "składa przysięgę na prawo magdeburskie 18 VII 1725 przed burmistrzem Pilaszkowiczem"),
])

merge_or_add("Szymon", "Jankowicz", "Szymon Jankowicz, Jankowicz", "Kraśnik", "mieszczanin, burmistrz", [
    w(413, 1725, "Szymon Jankowicz", "burmistrz", "pod jego rezydencją odbywa się taksacja kontusza przed św. Tomaszem 1725"),
])

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "mieszczanin, mistrz cechowy / nabywca gruntu", [
    w(413, 1725, "Chordejowski", "mistrz cechowy / taksator", "oszacowuje kontusz sukna francuskiego na 20 zł"),
    w(424, 1726, "Chordejowski", "nabywca gruntu", "kupuje z żoną Barbarą ogródek Więckowski od Mikołaja Okonia za 44 zł"),
])

merge_or_add("Herszko", "Wulf", "Herszko Wulf, Wulf", "Kraśnik", "żyd kraśnicki, krawiec / taksator", [
    w(413, 1725, "Herszko Wulf", "taksator", "współoszacowuje kontusz sukna francuskiego na 20 zł"),
])

merge_or_add("Matyjasz", "Krzyżak", "Krzyżak", "Kraśnik / okolica", "pracowity (chłop / poddany)", [
    w(413, 1725, "Krzyżak", "poszkodowany", "poddany obdukcji z powodu okaleczenia palców lewej ręki"),
])

merge_or_add("Niewierny", "Dubiński", "Dubiński", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(413, 1725, "Dubiński", "powód", "występuje przeciw Piotrowi Boćkowskiemu o 15 zł"),
])

merge_or_add("Piotr", "Boćkowski", "Boćkowski?", "Kraśnik", "mieszczanin", [
    w(413, 1725, "Boćkowski?", "pozwany / dłużnik", "pozwany przez żyda Dubińskiego o 15 zł"),
])

merge_or_add("Tomasz", "Żminda", "Żminda?", "Kraśnik", "mieszczanin", [
    w(414, 1726, "Żminda?", "powód", "prowadzi inkwizycję przed Trzema Królami 1726 o pobicie żony i sióstr"),
])

merge_or_add("Paweł", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(414, 1726, "Tokarczyk", "wzmiankowany", "wzmiankowany na marginesie k. 204r"),
])

merge_or_add("Tomasz", "Czeliga", "Czeliga?", "Kraśnik", "mieszczanin", [
    w(414, 1726, "Czeliga?", "świadek / obecny", "wzmiankowany w inkwizycji na k. 204r"),
])

merge_or_add("Janowa", "Kępina", "Kępina", "Kraśnik", "mieszczka", [
    w(414, 1726, "Kępina", "pozwana", "pozwana z synami o pobicie matki i żony protestującego"),
])

merge_or_add("Stanisław", "Zysk", "Zysk", "Kraśnik", "mieszczanin", [
    w(414, 1726, "Zysk", "wzmiankowany", "wzmiankowany w sprawie k. 204r"),
])

merge_or_add("Wojciech", "Galant", "Galant", "Zakrzów / Kraśnik", "mieszkaniec / poszkodowany", [
    w(414, 1726, "Galant", "poszkodowany", "przywieziony prawie za nieżywego, skarży Kazimierza Łysaka"),
    w(416, 1726, "Galant", "uczestnik bójki", "wzmiankowany jako Stary Galant w bójce w karczmie w Zakrzowie"),
])

merge_or_add("Kazimierz", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(414, 1726, "Łysak", "obwiniony", "oskarżony o ciężkie pobicie Wojciecha Galanta"),
    w(415, 1726, "Łysak", "obwiniony / karczmarz", "oskarżony przez Stanisława Gąskę i o zaginięcie czapki Jędrycha Czapki"),
])

merge_or_add("Wojciech", "Blinowiak", "Blinowiak", "Stróża", "włodarz stróski", [
    w(415, 1726, "Blinowiak", "protestujący / poszkodowany", "składa protestację i obdukcję ran (duży guz, zdarta skóra)"),
])

merge_or_add("Jędrych", "Czapka", "Czapka", "Kraśnik", "mieszczanin", [
    w(415, 1726, "Czapka", "poszkodowany", "zgłasza kradzież czapki wartej 2 zł podczas hałasu w domu Łysaka"),
])

merge_or_add("Stanisław", "Gąska", "Gąska", "Kraśnik / okolica", "pracowity (poddany / chłop)", [
    w(415, 1726, "Gąska", "poszkodowany", "przychodzi z bratem w głowę kijem uderzony, obwinia Kazimierza Łysaka"),
])

merge_or_add("Andrzej", "Szygowski", "Szygowski", "Zakrzów / Kraśnik", "szlachcic / mieszczanin", [
    w(415, 1726, "Szygowski", "poszkodowany", "składa obdukcję ran głowy wraz z Błażejem Widomskim"),
])

merge_or_add("Błażej", "Widomski", "Widomski", "Zakrzów", "pracowity (chłop ze wsi Zakrzów)", [
    w(415, 1726, "Widomski", "poszkodowany", "pokazuje rany przed urzędem przeciw Wojciechowi i Tomaszowi Łysakom"),
])

merge_or_add("Wojciech", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(415, 1726, "Łysak", "obwiniony", "oskarżony w obdukcji Andrzeja Szygowskiego i Błażeja Widomskiego"),
])

merge_or_add("Tomasz", "Widomski", "Widomski", "Zakrzów", "pracowity (chłop ze wsi Zakrzów)", [
    w(415, 1726, "Widomski", "poszkodowany", "wskazany w obdukcji ran i powód w inkwizycji z Zakrzowa"),
])

merge_or_add("Tomasz", "Łysak", "Łysak", "Kraśnik", "mieszczanin", [
    w(415, 1726, "Łysak", "obwiniony", "obwiniony o pobicie w obdukcji na k. 204v"),
])

merge_or_add("Józef", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin, świadek", [
    w(415, 1726, "Jardzyk", "świadek", "pierwszy świadek w inkwizycji Widomskich ze wsi Zakrzów"),
    w(416, 1726, "Jardzyk", "świadek", "zeznaje o bójce w karczmie w Zakrzowie w dzień św. Marcina"),
])

merge_or_add("Stanisław", "Jardzyk", "Stanisław Jardzyk, Jardzyk", "Kraśnik", "mieszczanin, świadek", [
    w(416, 1726, "Stanisław Jardzyk", "świadek", "drugi świadek potwierdzający zeznanie Józefa Jardzyka"),
])

merge_or_add("Adam", "Potokowicz", "Adam Potokowicz, Potokowicz", "Kraśnik", "mieszczanin, ławnik", [
    w(416, 1726, "Adam Potokowicz", "protestujący", "protestuje przeciw Matyjaszowi Fedakowi o słowa nieuczciwe u Jana Dawidowicza"),
    w(417, 1726, "Adam Potokowicz", "świadek testamentu", "obecny przy zapisie majątkowym Matyjasza Rudkowskiego (25 I 1726)"),
])

merge_or_add("Matyjasz", "Fedak", "Fedak?", "Kraśnik", "mieszczanin", [
    w(416, 1726, "Fedak?", "pozwany w protestacji", "oskarżony przez Adama Potokowicza o zniewagi w gospodzie"),
])

merge_or_add("Jan", "Dawidowicz", "Dawidowicz", "Kraśnik", "mieszczanin, gospodarz", [
    w(416, 1726, "Dawidowicz", "gospodarz", "w jego gospodzie doszło do zniewag wobec Adama Potokowicza"),
])

merge_or_add("Maryanna", "Stokarowa", "Stokarowa", "Kraśnik", "mieszczka", [
    w(417, 1726, "Stokarowa", "dłużniczka", "winna 6 zł w spisie majątkowym Matyjasza Rudkowskiego"),
])

merge_or_add("Anna", "Pilaszkiewiczowa", "Pilaszkiewiczowa", "Kraśnik", "mieszczka (zm. przed 1726, pierwsza żona M. Rudkowskiego)", [
    w(417, 1726, "Pilaszkiewiczowa", "zmarła pierwsza żona", "wzmiankowana w testamencie Matyjasza Rudkowskiego jako matka dwóch synów"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "mieszczanin, pisarz miejski", [
    w(417, 1726, "Sadowski", "pisarz miejski", "obecny i spisujący testament Matyjasza Rudkowskiego"),
])

merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, ławnik", [
    w(417, 1726, "Zdyb", "ławnik", "obecny przy testamencie Matyjasza Rudkowskiego"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin, wójt tarnowski / zamkowy", [
    w(417, 1726, "Biegaj", "wójt", "obecny jako wójt przy zapisie testamentowym Matyjasza Rudkowskiego"),
])

merge_or_add("Michał", "Rozniata", "Rozniata", "Kraśnik / okolica", "szlachcic (Michał Rozniata Sobieszczański)", [
    w(417, 1726, "Rozniata", "manifestujący", "manifestuje z braćmi przeciw żydom Libmanowi i Jamowi o napaść z szablą i toporem"),
    w(418, 1726, "Rozniata", "manifestujący (autograf)", "własnoręczny podpis pod manifestacją na k. 206r"),
])

merge_or_add("Jan", "Sobieszczański", "Sobieszczański", "Kraśnik / okolica", "szlachcic", [
    w(417, 1726, "Sobieszczański", "manifestujący", "manifestuje z braćmi Michałem i Stanisławem przeciw żydom"),
])

merge_or_add("Stanisław", "Sobieszczański", "Sobieszczański", "Kraśnik / okolica", "szlachcic", [
    w(417, 1726, "Sobieszczański", "manifestujący", "uczestniczy w manifestacji braci Sobieszczańskich"),
    w(418, 1726, "Sobieszczański", "poszkodowany", "popychany i oberwane guziki podczas zajścia na podcieniu"),
])

merge_or_add("Szmul", "Libman", "Libman?", "Kraśnik", "żyd kraśnicki", [
    w(417, 1726, "Libman?", "oskarżony w manifestacji", "oskarżony przez braci Sobieszczańskich o napaść z szablą i toporem"),
])

merge_or_add("Niewierny", "Jam", "Jam?", "Kraśnik", "żyd kraśnicki, obywatel tutejszy", [
    w(417, 1726, "Jam?", "oskarżony w manifestacji", "współoskarżony z Libmanem w manifestacji braci Sobieszczańskich"),
])

merge_or_add("Michał", "Sobieszczański", "Sobieszczański", "Kraśnik / okolica", "szlachcic", [
    w(418, 1726, "Sobieszczański", "wzmiankowany / właściciel szabli", "wzmiankowany przy areszcie szabli do dalszej inkwizycji"),
])

merge_or_add("Tomasz", "Tyrawski", "Tyrawski", "Kraśnik / okolica", "szlachcic / mieszczanin", [
    w(418, 1726, "Tyrawski", "powód", "prowadzi inkwizycję w sprawie bójki u Leybusia (5 II 1726)"),
    w(419, 1726, "Tyrawski", "skazany", "skazany na 10 grzywien, 3 dni więzienia i przeprosiny za pobicie Józefa Jeżowskiego na rynku"),
])

merge_or_add("Marcin", "Koza", "Marcin Koza, Koza", "Kraśnik", "mieszczanin", [
    w(418, 1726, "Marcin Koza", "świadek", "zeznaje o bójce u Leybusia"),
    w(419, 1726, "Marcin Koza", "powód", "pozywa Łukasza Wójcika o powadzenie się w gospodzie (6 II 1726)"),
    w(420, 1726, "Marcin Koza", "spłacający długi", "oblatuje rejestr 101 zł 7 gr długów spłaconych za żonę wdowę po Stanisławie Grymuzie"),
    w(424, 1726, "Marcin Koza", "sąsiad graniczny", "sąsiad ogródka Więckowskiego na błoniu"),
])

merge_or_add("Eliasz", "Cyrulik", "Eliasz Cyrulik, Cyrulik", "Kraśnik", "żyd kraśnicki, cyrulik", [
    w(418, 1726, "Eliasz Cyrulik", "świadek", "zeznaje o szarpaninie szlachty za czupryny w podwórzu"),
])

merge_or_add("Krzysztof", "Cetlyczyk", "Cetlyczyk?", "Kraśnik", "mieszczanin, świadek", [
    w(419, 1726, "Cetlyczyk?", "świadek", "czwarty świadek w inkwizycji Tyrawskiego, zeznaje zgodnie z Marcinem Kozą"),
])

merge_or_add("Józef", "Jeżowski", "Jeżowski", "Kraśnik / okolica", "szlachcic", [
    w(419, 1726, "Jeżowski", "powód / poszkodowany", "uzyskuje wyrok przeciw Tomaszowi Tyrawskiemu za pobicie w błocie na rynku"),
])

merge_or_add("Stanisław", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin (zm. przed 1726)", [
    w(420, 1726, "Grymuza", "zmarły pierwszy mąż", "jego długi w kwocie 101 zł 7 gr spłaca Marcin Koza za żoną"),
])

merge_or_add("Niewierna", "Lochla", "Lochla", "Kraśnik", "żydówka kraśnicka", [
    w(420, 1726, "Lochla", "wierzycielka", "otrzymuje 5 zł z rejestru długów Marcina Kozy"),
])

merge_or_add("Abram", "Stary", "Abram Stary", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(420, 1726, "Abram Stary", "wierzyciel", "otrzymuje 2 zł 20 gr od Marcina Kozy"),
])

merge_or_add("Niewierny", "Zorayski", "Zorayski?", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(420, 1726, "Zorayski?", "wierzyciel", "otrzymuje 45 zł z prowizją od Marcina Kozy"),
])

merge_or_add("Laybuś", "Ryzykowicz", "Ryzykowicz", "Kraśnik", "żyd kraśnicki, wierzyciel", [
    w(420, 1726, "Ryzykowicz", "wierzyciel", "otrzymuje 2 zł 2 gr od Marcina Kozy"),
])

merge_or_add("Niewierna", "Maryanka", "Maryanka", "Kraśnik", "żydówka kraśnicka", [
    w(420, 1726, "Maryanka", "wierzycielka", "otrzymuje 11 zł od Marcina Kozy (oraz 13 zł dla jej córki)"),
])

merge_or_add("Onuś", "Maryanczyn", "Maryanczyn?", "Kraśnik", "żyd kraśnicki (krewny Maryanki)", [
    w(420, 1726, "Maryanczyn?", "wierzyciel", "otrzymuje 4 zł od Marcina Kozy"),
])

merge_or_add("Córka", "Izraelowa", "Izraelowa", "Kraśnik", "żydówka kraśnicka (starsza córka Izraela)", [
    w(420, 1726, "Izraelowa", "wierzycielka", "otrzymuje 1 zł od Marcina Kozy"),
])

merge_or_add("Niewierny", "Wigdor", "Wigdor", "Kraśnik", "żyd kraśnicki, szynkarz / kupiec", [
    w(420, 1726, "Wigdor", "wierzyciel", "otrzymuje 15 gr za miód i flasze od Marcina Kozy"),
])

merge_or_add("Wojciech", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, wierzyciel", [
    w(420, 1726, "Zdyb", "wierzyciel", "otrzymuje 14 zł od Marcina Kozy"),
])

merge_or_add("Adam", "Składka", "Składka?", "Kraśnik", "sługa u Marcina Cwoki", [
    w(420, 1726, "Składka?", "oskarżony / poręczony", "podejrzewany u Marcina Cwoki, prosi Szymona Truskawkę o poręczenie"),
    w(421, 1726, "Składka?", "poręczony (krzyżyk)", "stawia znak krzyża pod poręczeniem jako niepiśmienny"),
])

merge_or_add("Marcin", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin, gospodarz", [
    w(420, 1726, "Cwoka", "gospodarz / pracodawca", "u niego służył Adam Składka"),
    w(421, 1726, "Cwoka", "strona", "przyjmuje poręczenie Szymona Truskawki za sługę Adama Składkę"),
])

merge_or_add("Szymon", "Truskawka", "Truskawka", "Kraśnik", "mieszczanin, rękojmia", [
    w(420, 1726, "Truskawka", "rękojmia", "proszony na poręczyciela przez Adama Składkę"),
    w(421, 1726, "Truskawka", "rękojmia (krzyżyk)", "poręcza za Adama Składkę i stawia znak krzyża jako niepiśmienny"),
])

merge_or_add("Wojciech", "Rejek", "Rejek", "Kraśnik", "strażnik miejski", [
    w(421, 1726, "Rejek", "strażnik miejski", "przystaje na strażnikostwo za pensję 32 zł na rok"),
])

merge_or_add("Mikołaj", "Bzdzik", "Bzdzik", "Kraśnik", "organmistrz (organista / stolarz)", [
    w(421, 1726, "Bzdzik", "protestujący", "protestuje przeciw Michałowi Żmindzie o pobicie i oblanie piwem"),
    w(422, 1726, "Bzdzik", "protestujący", "dalszy ciąg protestacji o ponowną napaść Żmindy w domu Stankiewicza"),
    w(424, 1726, "Bzdzik", "powód", "w sporze z Michałem Żmindą (dylacja)"),
])

merge_or_add("Niewierna", "Leybusiowa", "Leybusiowa?", "Kraśnik", "żydówka kraśnicka", [
    w(422, 1726, "Leybusiowa?", "oskarżona o zniewagę", "zamyka się w komorze przed strażnikami zabierającymi chrześcijańskie służące i wyzywa urząd"),
])

merge_or_add("Kasper", "Frankiewicz", "Frankiewicz", "Kraśnik", "mieszczanin, wójt kraśnicki", [
    w(422, 1726, "Frankiewicz", "powód / wójt", "wnosi sprawę przeciw Michałowi Żmindzie"),
    w(423, 1726, "Frankiewicz", "powód / wójt", "uzyskuje wyrok przeciw Żmindzie za targnięcie się z pięścią jak na ojca"),
])

merge_or_add("Michał", "Wolak", "Wolak", "Kraśnik", "mieszczanin", [
    w(423, 1726, "Wolak", "dłużnik", "zobowiązuje się z bratem Piotrem spłacić 24 zł Matyjaszowi Koszykowiczowi w 6 ratach"),
])

merge_or_add("Piotr", "Wolak", "Wolak", "Kraśnik", "mieszczanin", [
    w(423, 1726, "Wolak", "dłużnik", "współdłużnik brata Michała wobec Matyjasza Koszykowicza"),
])

merge_or_add("Ks. Jędrych", "Kurpiński", "Kurpiński?", "Kraśnik", "duchowny (ksiądz)", [
    w(424, 1726, "Kurpiński?", "pośrednik / duchowny", "wzmiankowany w dylacji między Mikołajem Bzdzikiem a Michałem Żmindą"),
])

merge_or_add("Ks. Jędrych", "Kozłowski", "Kozłowski", "Kraśnik", "duchowny (ksiądz)", [
    w(424, 1726, "Kozłowski", "pośrednik / duchowny", "wzmiankowany obok ks. Kurpińskiego w sprawie Bzdzika z Żmindą"),
])

merge_or_add("Barbara", "Chordejowska", "Chordejowska", "Kraśnik", "mieszczka, żona Jana Chordejowskiego", [
    w(424, 1726, "Chordejowska", "nabywca gruntu", "kupuje z mężem Janem ogródek Więckowski od Mikołaja Okonia za 44 zł"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń", "Kraśnik", "mieszczanin", [
    w(424, 1726, "Okoń", "sprzedawca gruntu", "sprzedaje ogródek Więckowski alias Grymuziński Janowi i Barbarze Chordejowskim za 44 zł"),
])

merge_or_add("Niewierny", "Berko", "Berko", "Kraśnik", "żyd kraśnicki", [
    w(424, 1726, "Berko", "powód", "skarży Maryannę Brzeżkową o pobicie"),
    w(425, 1726, "Berko", "powód", "dalszy ciąg sprawy z Maryanną Brzeżkową (dylacja)"),
])

merge_or_add("Maryanna", "Brzeżkowa", "Brzeżkowa?", "Kraśnik", "mieszczka", [
    w(424, 1726, "Brzeżkowa?", "pozwana", "pozwana przez żyda Berka o pobicie"),
    w(425, 1726, "Brzeżkowa?", "pozwana", "dalszy ciąg sprawy z Berkiem (dylacja)"),
])

merge_or_add("Maryanna", "Wolakowa", "Wolakowa", "Kraśnik", "mieszczka", [
    w(425, 1726, "Wolakowa", "powódka", "w sporze z Janem Grotką (dylacja)"),
])

merge_or_add("Jan", "Grotka", "Grotka", "Kraśnik", "mieszczanin", [
    w(425, 1726, "Grotka", "pozwany", "pozwany przez Maryannę Wolakową oraz przez Matyjasza Wileńskiego o kontrybucję i zboże"),
])

merge_or_add("Matyjasz", "Wileński", "Wileński?", "Kraśnik", "mieszczanin", [
    w(425, 1726, "Wileński?", "powód", "pozywa Jana Grotkę o 7 zł kontrybucji, żyto, owies, jęczmień i miedzę Mazurkowską"),
])

merge_or_add("(nieznana z imienia)", "Mazurkowski", "Mazurkowski?", "Kraśnik", "posiadacz pola", [
    w(425, 1726, "Mazurkowski?", "sąsiad graniczny", "wzmiankowana miedza u Mazurkowskiej w sporze Wileńskiego z Grotką"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 17 (skany >= 401)
for idx, p in enumerate(gen_data, start=1):
    p["lp"] = idx

known_vocab = set()
for p in gen_data:
    for w_item in p.get("wystapienia", []):
        z = (w_item.get("zapis_zrodlowy") or "").strip()
        if z:
            known_vocab.add(z)
            known_vocab.add(z.rstrip("?"))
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
    if int(rec["nr_skanu"]) < 401:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part17.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part17.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part17.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 17: {total_tokens}/{total_tokens} (100%).")
