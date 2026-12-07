#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 33 (skany #801-#835) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part33.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part32.json i main_data_j26_part33.json.
"""

import csv
import json
import re

with open("gen_data_j26_part32.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part33.json", "r", encoding="utf-8") as f:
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
            p["zakres_lat"] = f"{years[0]}" if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1730–1791")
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


# #801–#835
merge_or_add("Wawrzyniec", "Wawrzyniec", "Wawrzyniec", "Dzierżkowice", "z folwarku dzierżkowskiego", [
    w(801, 1730, "wzmiankowany przy zeznaniu starego Jana Barankowicza", "Inkwizycja"),
])
merge_or_add("Lejbuś", "Zęblowicz", "Zęblowicz, Niewiernego Leybusia Ząmblowicza", "Kraśnik", "obywatel żydowski", [
    w(801, 1730, "wnioskodawca wizji spalonego domu Herszka Lejbusiowicza", "Wizja"),
])
merge_or_add("Herszek", "Lejbusiowicz", "Lejbusiowicz, Niewierny Herszko Leybusiowicz, Herszkowi Leybusiowiczowi", "Kraśnik", "obywatel żydowski", [
    w(801, 1730, "obwiniony o wlepienie alembika w kuchni przy ścianie drewnianej", "Wizja"),
    w(807, 1730, "uciekinier spod aresztu do Zamościa w manifestacji Symela Kopłowicza", "Manifestacja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczynski, Adam Wilczynski Burmistrz, Sławetnemu Adamowi Wilczynskiemu, Sławetny Pan Wilczynski Prezydent", "Kraśnik", "burmistrz / prezydent kraśnicki", [
    w(801, 1730, "burmistrz przeprowadzający wizję spalonego domu Herszka", "Wizja"),
    w(805, 1730, "burmistrz obecny przy dekrecie z gubernatorem Janem Sadowskim", "Dekret"),
    w(811, 1730, "burmistrz przy intromisji domu przy furtce i wizji placu Icka", "Intromisja"),
    w(821, 1730, "poszkodowany w tatarce przez świnie (1,5 kopy szkody)", "Wizja"),
    w(822, 1730, "prezydent pobity przez braci Frankiewiczów; przekazuje prezydencję M. Rurzyńskiemu", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz, Wawrzyniec Pilaszkiewicz Prezydent, Wawrzyniec Pilaszkiewicz Bur.", "Kraśnik", "burmistrz / prezydent / wójt kraśnicki", [
    w(801, 1730, "burmistrz obecny przy wizji spalonego domu Herszka", "Wizja"),
    w(805, 1730, "burmistrz na sesji z gubernatorem Janem Sadowskim", "Dekret"),
    w(809, 1730, "testator dzielący majątek między synów i zięcia Szymona Marszałka", "Testament"),
    w(811, 1730, "prezydent przy intromisji domu przy furtce i wizji placu Icka", "Intromisja"),
    w(815, 1730, "burmistrz przy intromisji ławek po komplanacji Tokarza z Nowaczkiem", "Intromisja"),
])
merge_or_add("Maciej", "Rurzyński", "Rurzyński, Maciey Rurzynski Burmistrze, Macieiu Rurzynskim Burmistrzu, Sław. Panu Macieiowi Rurzynskiemu", "Kraśnik", "burmistrz / prezydent kraśnicki", [
    w(801, 1730, "burmistrz obecny przy wizji spalonego domu Herszka", "Wizja"),
    w(805, 1730, "burmistrz na sesji z gubernatorem Janem Sadowskim", "Dekret"),
    w(810, 1730, "burmistrz przy przysiędze na rodał w bożnicy", "Przysięga"),
    w(822, 1730, "odbiorca urzędu prezydencji na ćwierć roku od Adama Wilczyńskiego", "Urząd"),
])
merge_or_add("Andrzej", "Zdybiowicz", "Zdybiowicz, Andrzey Zdybiowicz Ławnik, Andrzeiu Zdybiowiczu Ławniku, Andrzey Zdybiowicz, Sław. Andrzey Zdybiowicz", "Kraśnik", "ławnik przysięgły", [
    w(801, 1730, "ławnik przy wizji spalonego domu Herszka", "Wizja"),
    w(805, 1730, "ławnik na sesji z gubernatorem Janem Sadowskim", "Dekret"),
    w(810, 1730, "ławnik przy przysiędze na rodał w bożnicy", "Przysięga"),
    w(815, 1730, "ławnik przy intromisji ławek Tokarza i Nowaczka", "Intromisja"),
    w(818, 1730, "ławnik przy rozmierzeniu ogródka za młynem grzebiennym", "Rozmierzenie"),
    w(819, 1730, "ławnik przy wizji żyta Wojciecha Micha", "Protestacja"),
    w(822, 1730, "ławnik broniący prezydenta Wilczyńskiego przed Frankiewiczami", "Protestacja"),
])
merge_or_add("Dawid", "Herwing", "Herwing, Imci Pana Herwinga Porucznika JKM Layb Regimentu, Imci Pana Herwinga, Imci Panu Dawidowi Herwingowi Porucznikowi Layb Regimentu", "Lejb Regiment JKM", "porucznik Lejb Regimentu JKM", [
    w(801, 1730, "instygator inkwizycji w sprawie rzędzika i sreber", "Inkwizycja"),
    w(802, 1730, "wspomniany w zeznaniach Abusa Josowicza i Majera Moszkowicza", "Inkwizycja"),
    w(804, 1730, "odbiorca urzędowego testimonium sub sigillo civitatis", "Testimonium"),
])
merge_or_add("Abus", "Josowicz", "Josowicz, Niewierny Abus Josowicz Złotnik Krasnicki, 1mus Testis", "Kraśnik", "złotnik kraśnicki", [
    w(801, 1730, "1. świadek na instancję porucznika Herwinga", "Inkwizycja"),
    w(802, 1730, "zeznający o dorobieniu nagłówka, podogonia i podpiersienia ze swego srebra", "Inkwizycja"),
])
merge_or_add("Mir", "Mir", "Mir, W. Im. Pan Generał Mir, Imci Pana Mira Generała Majora", "Lejb Regiment JKM", "generał major JKM", [
    w(801, 1730, "przejeżdżający przez Kraśnik przed 2–3 laty", "Inkwizycja"),
    w(804, 1730, "wzmiankowany jako dowódca Lejb Regimentu w testimonium", "Testimonium"),
])
merge_or_add("Pinkwas", "Pinkwas", "Pinkwas, Pinkwasa, do Pinkwasa", "Kraśnik", "szynkarz / mieszkaniec żydowski", [
    w(802, 1730, "wzmiankowany w związku z rzekomą kradzieżą rzędzika", "Inkwizycja"),
    w(805, 1730, "gospodarz, u którego Jan Marek pił gorzałkę z Krupką", "Dekret"),
])
merge_or_add("Majer", "Moszkowicz", "Moszkowicz, Niewierny Majer Moskowicz Sendyk Krasnicki", "Kraśnik", "syndyk kraśnicki", [
    w(802, 1730, "2. świadek zeznający w sprawie rzędzika u Pinkwasa", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Lednicki", "Lednicki, Ichmść Xiądz Lednicki Promotor Bracki, Imcią Xydzem Lednickim Promotorem Brackim, Imcią Xiędzem Lednickim Promotorem Brackim, Imci Xiędzu Lednickiemu, Admodum Rndus Dnus Laurentius Lednicki, Laurentius Lednicki", "Kraśnik", "ksiądz kanonik regularny / promotor bractwa Różańca Świętego", [
    w(802, 1730, "aktor przeciw Kiliankowi i Tokarczykowi o 10 zł pieniędzy brackich", "Dylacja"),
    w(803, 1730, "aktor w dekrecie o 10 zł brackich", "Dekret"),
    w(806, 1730, "wzmiankowany jako promotor bracki w protestacji S. Kilianka", "Protestacja"),
    w(819, 1730, "obwiniony przez Jędrzeja Bogutę o pobicie", "Obdukcja"),
    w(820, 1730, "protestujący po łacinie przeciw Andrzejowi Bogucie o skandal w kaplicy w Rzeczycy", "Protestacja (łac.)"),
    w(821, 1730, "dokończenie łacińskiej protestacji przeciw Andrzejowi Bogucie", "Protestacja (łac.)"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Stanisławem Kiliankiem, Sta. Kilianek, Ucciwemu Stanisławowi Kiliankowi, Stanisław Kilianek", "Kraśnik", "podskarbi bracki / mieszczanin", [
    w(802, 1730, "pozwany przez księdza Lednickiego o 10 zł brackich", "Dylacja"),
    w(803, 1730, "zobowiązany do przysięgi, że nie pożyczał 10 zł", "Dekret"),
    w(806, 1730, "protestujący przeciw Józefowi Jardzykowi o pomówienie przed promotorem", "Protestacja"),
    w(814, 1730, "pozwany przez Piotra Rodzenka o wypasienie żyta i zajechanie drogi", "Wizja"),
    w(815, 1730, "świadek przy intromisji ławek Tokarza i Nowaczka", "Intromisja"),
])
merge_or_add("Adam", "Tokarczyk", "Tokarczyk, Adamem Tokarczykiem", "Kraśnik", "mieszczanin", [
    w(802, 1730, "pozwany przez księdza Lednickiego o 10 zł brackich", "Dylacja"),
    w(803, 1730, "zobowiązany do przysięgi, że nie odbierał 10 zł", "Dekret"),
])
merge_or_add("Wilgocki", "Wilgocki", "Wilgocki, P. Wilgockiego", "Kraśnik", "pisarz karty", [
    w(802, 1730, "sporządził kartę na 10 zł brackich podartą przez żołnierza", "Dylacja"),
])
merge_or_add("Abus", "Abramowicz", "Abramowicz, Niewiernego Abusia Abramowicza Złotnika", "Kraśnik / Szczecin", "złotnik kraśnicki", [
    w(804, 1730, "złotnik pracujący w Szczecinie u Pana Goreckiego", "Testimonium"),
])
merge_or_add("Gorecki", "Gorecki", "Gorecki, Imci Pana Goreckiego w Szczecinie", "Szczecin", "szlachcic / pracodawca złotnika", [
    w(804, 1730, "u niego pracował w Szczecinie złotnik Abus Abramowicz", "Testimonium"),
])
merge_or_add("Jan", "Sadowski", "Sadowski, Imci Pana Jana Sadowskiego Gubernatora Starostwa Urzędowskiego, S. Jan Sadowski", "Kraśnik / Urzędów", "gubernator starostwa urzędowskiego", [
    w(805, 1730, "przewodniczący uroczystej sesji sądu z 27 I 1730 r.", "Dekret"),
    w(810, 1730, "świadek kwitacji z ugody Antoniego Brzostowicza z Janem Dąbrowskim", "Kwitacja"),
])
merge_or_add("Kasper", "Frankiewicz", "Frankiewicz, Kasper Frankiewicz Woyt, Sławetny Kasper Frankiewicz Woyt Krasnicki, Nieboszczyka Sławetnego Kaspra Frankiewicza Woyta", "Kraśnik", "wójt kraśnicki", [
    w(805, 1730, "wójt na sesji z gubernatorem Janem Sadowskim", "Dekret"),
    w(809, 1730, "obecny przy dyspozycji majątkowej Wawrzyńca Pilaszkiewicza", "Testament"),
    w(822, 1730, "zmarły ojciec Wojciecha i Stanisława Frankiewiczów", "Protestacja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski, Andrzeiu Sadowskim, A. Sadowski", "Kraśnik", "deputat Trybunału Zamojskiego", [
    w(805, 1730, "deputat obecny na sesji z gubernatorem", "Dekret"),
    w(810, 1730, "deputat przy przysiędze na rodał w bożnicy", "Przysięga"),
    w(811, 1730, "deputat przy intromisji domu przy furtce", "Intromisja"),
    w(813, 1730, "deputat przy intromisji domu w tyle Berka Oczyki", "Intromisja"),
    w(815, 1730, "deputat przy intromisji ławek Tokarza i Nowaczka", "Intromisja"),
    w(817, 1730, "taksator szkody w jęczmieniu Nagórskiego i Grymuzy", "Wizja"),
    w(818, 1730, "deputat przy rozmierzeniu ogródka za młynem", "Rozmierzenie"),
    w(819, 1730, "deputat przy wizji żyta Wojciecha Micha", "Protestacja"),
])
merge_or_add("Szymon", "Szankiewicz", "Szankiewicz, Szymon Szankiewicz Radca dawny", "Kraśnik", "radca dawny", [
    w(805, 1730, "radca dawny na sesji z gubernatorem Janem Sadowskim", "Dekret"),
])
merge_or_add("Semia", "Izraelowa", "Izraelowa, Semią Izraelową", "Kraśnik", "żona Szapsy Lewkowicza", [
    w(805, 1730, "współaktorka z Szapsą przeciw Janowi Markowi o kramnicę", "Dekret"),
])
merge_or_add("Jan", "Marek", "Marek, Pracowitym Janem Markiem Poddanym ze wsi Dzierzkowic, Obwinionego", "Dzierżkowice", "poddany ze wsi Dzierżkowic", [
    w(805, 1730, "obwiniony o kradzież z kramnicy na 176 zł i znalezienie złotego sznurka", "Dekret"),
    w(806, 1730, "zobowiązany do przysięgi z 6 świadkami w kościele dzierżkowskim", "Dekret"),
])
merge_or_add("Gawlik", "Gawlik", "Gawlik, z Gawlikiem", "Kraśnik", "towarzysz Jana Marka", [
    w(805, 1730, "pił piwo z Janem Markiem przed kradzieżą kramnicy", "Dekret"),
])
merge_or_add("Wawrzyniec", "Krupka", "Krupka, War. Krupka Szwagier", "Kraśnik", "szwagier Jana Marka", [
    w(805, 1730, "zaprosił Jana Marka na wódkę do Pinkwasa", "Dekret"),
])
merge_or_add("Jeziorkowski", "Jeziorkowski", "Jeziorkowski, Imci Pana Jeziorkowskiego Administratora Strużeckiego", "Stróża", "administrator stróżycki", [
    w(806, 1730, "adresat apelacji w sprawie Jana Marka", "Apelacja"),
])
merge_or_add("Józef", "Jardzyk", "Jardzyk, Ucciwemu Jozefowi Jardzykowi, Jardzyka Jozefa syna", "Kraśnik", "mieszczanin", [
    w(806, 1730, "pozwany przez Stanisława Kilianka o niesłuszne oskarżenie", "Protestacja"),
    w(813, 1730, "wzmiankowany jako ojciec uczestnika pobicia Kacpra Sywoniowskiego", "Protestacja"),
])
merge_or_add("Symel", "Kopłowicz", "Kopłowicz, Niewierny Symbel Kopłowicz?", "Kraśnik", "obywatel żydowski", [
    w(807, 1730, "manifestujący przeciw Herszkowi Lejbusiowiczowi o ucieczkę do Zamościa", "Manifestacja"),
])
merge_or_add("Lachman", "Szlomowicz", "Szlomowicz, Niewierny Lachman Szlomowicz, pomienionemu Lachmanowi", "Kraśnik", "obywatel żydowski", [
    w(807, 1730, "zawierający ugodę z Janem Barankowiczem na 27 zł", "Ugoda"),
    w(808, 1730, "aktor w dekrecie przeciw Janowi Czelejowi o 24 zł po Zmindzie", "Dekret"),
    w(810, 1730, "składający przysięgę na rodał w bożnicy dnia 27 III 1730 r.", "Przysięga"),
])
merge_or_add("Resia", "Lendrówna", "Lendrówna, Resia Lendrowna Małzonkowie, Resi Małzonkom", "Kraśnik", "żona Lachmana Szlomowicza", [
    w(807, 1730, "współstrona ugody z Janem Barankowiczem", "Ugoda"),
    w(808, 1730, "współaktorka przeciw Janowi Czelejowi o 24 zł", "Dekret"),
    w(810, 1730, "składająca przysięgę na rodał w bożnicy", "Przysięga"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Jan Barankowicz, Sław. Jan Barankowicz", "Kraśnik", "mieszczanin", [
    w(807, 1730, "zawierający ugodę z Lachmanem Szlomowiczem na 27 zł", "Ugoda"),
    w(808, 1730, "zeznający o długach i zbożu nieboszczyka Michała Zmindy", "Zeznanie"),
    w(817, 1730, "taksator szkody w jęczmieniu Nagórskiego i Grymuzy", "Wizja"),
])
merge_or_add("Anna", "Kafarówna", "Kafarówna, Anna Kafarowna Małzonkowie", "Kraśnik", "żona Jana Barankowicza", [
    w(807, 1730, "współstrona ugody z Lachmanem Szlomowiczem", "Ugoda"),
])
merge_or_add("Ozya", "Moszkowicz", "Moszkowicz, Niewierny Ozyia Moskowicz", "Kraśnik", "obywatel żydowski", [
    w(808, 1730, "manifestujący przeciw Lejzorowi Dawidowiczowi na wyjeździe na jarmark", "Manifestacja"),
])
merge_or_add("Lejzor", "Dawidowicz", "Dawidowicz, Leyzorowi Dawidowiczowi", "Kraśnik", "obywatel żydowski", [
    w(808, 1730, "obwiniony w manifestacji Ozyi Moszkowicza", "Manifestacja"),
])
merge_or_add("Michał", "Zminda", "Zminda, Nieboszczyka Michała Zmendy, Nieboszczyka Zmindy, Nieboszczyka Michała Zmindy", "Kraśnik", "zmarły mieszczanin", [
    w(808, 1730, "zmarły dłużnik Lachmana Szlomowicza na 24 zł", "Zeznanie"),
    w(809, 1730, "wzmiankowany jako poprzedni posiadacz gruntu trzymanego przez Czeleja", "Dekret"),
    w(810, 1730, "wzmiankowany w rozliczeniu niwki Szafrankowskiej", "Zastaw"),
])
merge_or_add("Jan", "Czelej", "Czelej, Pozwanym Janem Czeleiem, Ucciwy Jan Czeley, Ucciwy Jan Czeley Wuyt z Przedmiescia Piaski", "Piaski", "wójt przedmieścia Piaski", [
    w(808, 1730, "pozwany przez Lachmana Szlomowicza o 24 zł długu Zmindy", "Dekret"),
    w(809, 1730, "zobowiązany do spłaty 24 zł z gruntu Zmindy", "Dekret"),
    w(810, 1730, "przejmujący niwkę Szafrankowską za 42 zł długów Zmindy", "Zastaw"),
    w(818, 1730, "wójt z Piasków przy rozmierzeniu ogródka za młynem", "Rozmierzenie"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Pana Szymona Marszałka, Ucciwemu Szymonowi Marszałkowi", "Kraśnik", "mieszczanin / zięć wójta W. Pilaszkiewicza", [
    w(809, 1730, "zięć Wawrzyńca Pilaszkiewicza otrzymujący niwkę za sadami i ogród Kozowski", "Testament"),
    w(821, 1730, "poszkodowany w tatarce na 5 kóp przez świnie", "Wizja"),
])
merge_or_add("Wojciech", "Pilaszkiewicz", "Pilaszkiewicz, Synowi Woyciechowi", "Kraśnik", "syn wójta Wawrzyńca Pilaszkiewicza", [
    w(809, 1730, "otrzymał od ojca domostwo ze stodołą i ogrodem", "Testament"),
])
merge_or_add("Stanisław", "Pilaszkiewicz", "Pilaszkiewicz, Stanisławowi", "Kraśnik", "syn wójta Wawrzyńca Pilaszkiewicza", [
    w(809, 1730, "otrzymał z bratem Dominikiem niwkę Bębniańską", "Testament"),
])
merge_or_add("Dominik", "Pilaszkiewicz", "Pilaszkiewicz, Dominikowi", "Kraśnik", "syn wójta Wawrzyńca Pilaszkiewicza", [
    w(809, 1730, "otrzymał z bratem Stanisławem niwkę Bębniańską", "Testament"),
])
merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Grzegorza Pilaszkiewicza", "Kraśnik", "mieszczanin", [
    w(809, 1730, "sąsiad niwki Bębniańskiej", "Testament"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedykt Strzałkowski", "Kraśnik", "mieszczanin", [
    w(810, 1730, "posiadacz pierwszego staja od rowów na niwce Szafrankowskiej", "Zastaw"),
])
merge_or_add("Antoni", "Brzostowicz", "Brzostowicz, Antoni Prostopowicz?", "Kraśnik (okolice)", "pobity na jarmarku", [
    w(810, 1730, "kwitujący towarzysza Jana Dąbrowskiego z ugody po pobiciu", "Kwitacja"),
])
merge_or_add("Jan", "Dąbrowski", "Dąbrowski, Jana Dąbrowskiego", "Chorągiew JKM", "towarzysz konny", [
    w(810, 1730, "opłacający cyrulika i ugodę dla Antoniego Brzostowicza", "Kwitacja"),
])
merge_or_add("Jędrzej", "Pąkowicz", "Pąkowicz, Ucciwego Jędrzeia Pankowicza", "Kraśnik", "mieszczanin", [
    w(811, 1730, "sąsiad domu przy furtce sprzedanego przez Szłomę Iziowicza", "Intromisja"),
])
merge_or_add("Szłoma", "Iziowicz", "Iziowicz, Niewierny Szłoma Iziowicz?", "Kraśnik", "obywatel żydowski", [
    w(811, 1730, "sprzedawca domu przy furtce za 260 zł", "Intromisja"),
])
merge_or_add("Awner", "Kopłowicz", "Kopłowicz, Niewiernemu Awnerowi Kopłowiczowi", "Kraśnik", "obywatel żydowski", [
    w(811, 1730, "współnabywca domu przy furtce za 260 zł", "Intromisja"),
])
merge_or_add("Michla", "Michla", "Michla, Michli", "Kraśnik", "żona Awnera Kopłowicza", [
    w(811, 1730, "współnabywczyni domu przy furtce", "Intromisja"),
])
merge_or_add("Boruch", "Abramowicz", "Abramowicz, Boruchowi Abramowiczowi", "Kraśnik", "obywatel żydowski", [
    w(811, 1730, "współnabywca domu przy furtce", "Intromisja"),
])
merge_or_add("Małka", "Małka", "Małka, Małce Małzonkom", "Kraśnik", "żona Borucha Abramowicza", [
    w(811, 1730, "współnabywczyni domu przy furtce", "Intromisja"),
])
merge_or_add("Wojciech", "Pełka", "Pełka, Opatrznego Woyciecha Pełkę Woznego Mieyskiego, Opatrznego Woyciecha Pełkę", "Kraśnik", "woźny miejski", [
    w(811, 1730, "woźny oddający intromisję domu przy furtce pod zieloną rózgą", "Intromisja"),
    w(815, 1730, "woźny oddający intromisję ławek Tokarza i Nowaczka", "Intromisja"),
])
merge_or_add("Icek", "Jarosławski", "Jarosławski, Icka Jarosławskiego", "Kraśnik", "obywatel żydowski", [
    w(811, 1730, "właściciel placu z podkopaną piwnicą przez Szapsę Lewkowicza", "Wizja"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Niewiernego Szapsę Lewkowicza", "Kraśnik", "obywatel żydowski", [
    w(811, 1730, "wykopał dół powodujący zawalenie piwnicy Icka Jarosławskiego", "Wizja"),
])
merge_or_add("Moszek", "Lejzorowicz", "Lejzorowicz, Niewierny Moszek Leyzorowicz", "Kraśnik", "obywatel żydowski", [
    w(812, 1730, "protestujący przeciw Epci Pinkwasowej o pobicie i obrzucanie błotem", "Protestacja"),
])
merge_or_add("Epcia", "Pinkwasowa", "Pinkwasowa, Niewierney Epciowey Pinkwasowey", "Kraśnik", "mieszkanka żydowska", [
    w(812, 1730, "obwiniona o pobicie Moszka Lejzorowicza przy wymierzaniu ulic", "Protestacja"),
])
merge_or_add("Łukowski", "Łukowski", "Łukowski, Panem Łukowskim? Administratorem Struży", "Stróża", "administrator stróżycki", [
    w(812, 1730, "wymierzający ulice i place w Kraśniku z rozkazu ordynata", "Protestacja"),
])
merge_or_add("Szłoma", "Lewkowicz", "Lewkowicz, Niewierny Szłoma Lewkowicz Arendarz ze wsi Słodkowa", "Słodków", "arendarz ze wsi Słodkowa", [
    w(812, 1730, "protestujący o nocne pobicie kłonicami na gościńcu do Kraśnika", "Protestacja"),
])
merge_or_add("Maryasz", "Jamiołkowski", "Jamiołkowski, Maryaszowi Jamiołkowi?, Maryaszowi Jamiołkowi ze Wsi Wilkołaza", "Wilkołaz", "mieszkaniec wsi Wilkołaza", [
    w(812, 1730, "obwiniony o pobicie Szłomy Lewkowicza arendarza ze Słodkowa", "Protestacja"),
    w(813, 1730, "wzmiankowany jako napastnik ze wsi Wilkołaza", "Protestacja"),
])
merge_or_add("Kacper", "Sywoniowski", "Sywoniowski, Ucciwy Kacper Sywoniowski?", "Kraśnik", "mieszczanin", [
    w(813, 1730, "protestujący o pobicie przez Bogutę, Gzymka i Jardzyka", "Protestacja"),
])
merge_or_add("Jan", "Boguta", "Boguta, Janowi Bogucie, Ucciwemu Janowi Bogucie", "Kraśnik", "mieszczanin", [
    w(813, 1730, "obwiniony o pobicie Kacpra Sywoniowskiego", "Protestacja"),
    w(816, 1730, "odbiorca wieprzków Wawrzyńca Korta na 10-letni dług 13 zł 15 gr", "Taksa"),
    w(828, 1730, "pozwany przez niewierną Maryankę", "Pozwy"),
])
merge_or_add("Krzysztof", "Gzymek", "Gzymek, Krzysztofowi Gzymkowi, Bratu Swemu Krzysztofowi Gzymkowi", "Kraśnik", "mieszczanin", [
    w(813, 1730, "obwiniony o pobicie Kacpra Sywoniowskiego", "Protestacja"),
    w(830, 1730, "obwiniony w obdukcji ran brata Mikołaja Gzymka", "Obdukcja"),
])
merge_or_add("Berek", "Oczyka", "Oczyka, Berka Oczyki", "Kraśnik", "obywatel żydowski", [
    w(813, 1730, "sąsiad domu sprzedanego Moszkowi Abramowiczowi", "Intromisja"),
])
merge_or_add("Berek", "Moszkowicz", "Moszkowicz, Niewierny Berek Moskowicz", "Kraśnik", "obywatel żydowski", [
    w(813, 1730, "sprzedawca domu w tyle Berka Oczyki za 400 zł", "Intromisja"),
])
merge_or_add("Rochla", "Fajwelówna", "Fajwelówna, Rochla Faywelowna Małzonkowie, Rochla Fajwelowna Małzonkowie", "Kraśnik", "żona Berka Moszkowicza", [
    w(813, 1730, "współsprzedawczyni domu za 400 zł", "Intromisja"),
])
merge_or_add("Moszek", "Abramowicz", "Abramowicz, Niewiernemu Moskowi Abramowiczowi", "Kraśnik", "obywatel żydowski", [
    w(813, 1730, "nabywca domu z żoną za 400 zł", "Intromisja"),
])
merge_or_add("Wojciech", "Tokarz", "Tokarz, Ucciwy Woyciech Tokarz, Sław. Woyciech Tokarz", "Kraśnik", "mieszczanin", [
    w(814, 1730, "protestujący i apelujący do Trybunału przeciw Mikołajowi Nowaczkowi", "Protestacja"),
    w(815, 1730, "uczestnik intromisji po komplanacji z Mikołajem Nowaczkiem", "Intromisja"),
])
merge_or_add("Mikołaj", "Nowaczek", "Nowaczek, Ucciwemu Mikołaiowi Nowaczkowi, Ucciwego Mikołaia Nowaczka", "Kraśnik", "mieszczanin", [
    w(814, 1730, "pozwany przez Wojciecha Tokarza o grunty i rzekome fałszerstwo ksiąg", "Protestacja"),
    w(815, 1730, "strona intromisji 4 ławek z Wojciechem Tokarzem", "Intromisja"),
])
merge_or_add("Samuel", "Wierzbowski", "Wierzbowski, Wielmoznego Imci Pana Samuela Wierzbowskiego Ekonoma Generalnego", "Zamość / Ordynacja", "ekonom generalny Ordynacji Zamoyskiej", [
    w(814, 1730, "wystawca skryptu ugodowego w sporze Tokarza z Nowaczkiem", "Protestacja"),
])
merge_or_add("Piotr", "Rodzenek", "Rodzenek, Ucciwego Piotra Rodzenka", "Kraśnik", "mieszczanin", [
    w(814, 1730, "skarżący Stanisława Kilianka o wypasienie 2 kóp żyta i zajechanie drogi", "Wizja"),
])
merge_or_add("Szymon", "Wiatrek", "Wiatrek, Ucciwi Szymon Wiatrek", "Kraśnik", "taksator miejski", [
    w(814, 1730, "taksator szkody w życie Piotra Rodzenka", "Wizja"),
])
merge_or_add("Bartosz", "Rządkowski", "Rządkowski, Bartosz Rządkowski", "Kraśnik", "taksator miejski", [
    w(814, 1730, "taksator szkody w życie Piotra Rodzenka", "Wizja"),
])
merge_or_add("Katarzyna", "Nowacka", "Nowacka, Ucciwa Katarzyna Nowacka", "Kraśnik", "mieszczka", [
    w(815, 1730, "protestująca o pobicie na drodze publicznej", "Obdukcja"),
])
merge_or_add("Antonowa", "Skibska", "Skibska, Antonowey S...skiey?", "Kraśnik", "mieszczka", [
    w(815, 1730, "obwiniona o pobicie Katarzyny Nowackiej", "Obdukcja"),
])
merge_or_add("Jakub", "Łysko", "Łysko, Sław. Jakub Łysko, Jakub Łysko Ławnicy", "Kraśnik", "ławnik miejski", [
    w(815, 1730, "świadek intromisji ławek Tokarza i Nowaczka", "Intromisja"),
    w(818, 1730, "ławnik przy rozmierzeniu ogródka za młynem grzebiennym", "Rozmierzenie"),
])
merge_or_add("Andrzej", "Jacyniak", "Jacyniak, Andrzey Jacyniak", "Urzędów", "mieszczanin urzędowski", [
    w(816, 1730, "podpisujący krzyżem rewers odbioru skradzionego wołu", "Rewers"),
])
merge_or_add("Łukasz", "Chudy", "Chudy, Łukasz Chudy", "Urzędów", "mieszczanin urzędowski", [
    w(816, 1730, "podpisujący krzyżem rewers odbioru skradzionego wołu", "Rewers"),
])
merge_or_add("Wojciech", "Polak", "Polak, u Woyciecha Polaka", "Kraśnik (okolice)", "gospodarz", [
    w(816, 1730, "odnalazł zbiegłego wołu w lesie", "Rewers"),
])
merge_or_add("Wawrzyniec", "Kort", "Kort, Ucciwego Wawrzynca Korta", "Kraśnik", "mieszczanin", [
    w(816, 1730, "oddający wieprzki na poczet 10-letniego długu Janowi Bogucie", "Taksa"),
])
merge_or_add("Józef", "Godowski", "Godowski, Jozef Godowski", "Kraśnik", "taksator miejski", [
    w(816, 1730, "taksator wieprzków Wawrzyńca Korta (10 zł)", "Taksa"),
])
merge_or_add("Marcinowa", "Grotkowa", "Grotkowa, Marcinowa Grotkowa", "Kraśnik", "taksatorka", [
    w(816, 1730, "współtaksatorka wieprzków Wawrzyńca Korta", "Taksa"),
])
merge_or_add("Janowa", "Barankowiczowa", "Barankowiczowa, Sław. Janowa Barankowiczowa", "Kraśnik", "mieszczka", [
    w(817, 1730, "protestująca przeciw Kazimierzowi Barankowiczowi o pobicie kamieniem", "Protestacja"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimirzowi Barankowiczowi", "Kraśnik", "mieszczanin", [
    w(817, 1730, "obwiniony o zabranie chust, poduszek i rzucenie kamieniem", "Protestacja"),
])
merge_or_add("Maryasz", "Nagórski", "Nagórski, Ucciwego Maryasza Nagorskiego, Maryasz Nagorski, Magistrem Matyaszem Nagorskim", "Kraśnik", "magister / majster", [
    w(817, 1730, "poszkodowany na 20 snopów jęczmienia przez gęsi", "Wizja"),
    w(827, 1730, "obwiniony w obdukcji Antoniego Nowackiego i żony", "Obdukcja"),
    w(829, 1730, "skazany na 4 grzywny, opłacenie cyrulika i deprekację dla Nowackiego", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza, Michała Grymuzy", "Kraśnik", "mieszczanin", [
    w(817, 1730, "poszkodowany na 30 snopów jęczmienia przez gęsi", "Wizja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Ucciwy Łukasz Woycik, Łukasz Wuycik", "Kraśnik", "taksator miejski", [
    w(817, 1730, "taksator szkody w jęczmieniu Nagórskiego i Grymuzy", "Wizja"),
    w(821, 1730, "taksator szkody w tatarce Marszałka i Wilczyńskiego", "Wizja"),
])
merge_or_add("Jan", "Małborski", "Małborski, Jan Małborski, Ucciwy Jan Małborski", "Kraśnik", "mieszczanin", [
    w(817, 1730, "właściciel gęsi czyniących szkodę w jęczmieniu", "Wizja"),
    w(818, 1730, "protestujący o nocne pobicie kłonicami na paszy", "Protestacja"),
])
merge_or_add("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz, Kazimirzowi", "Kraśnik", "mieszczanin", [
    w(817, 1730, "współwłaściciel rozmierzonego ogródka za młynem grzebiennym", "Rozmierzenie"),
])
merge_or_add("Sebastyan", "Pilaszkiewicz", "Pilaszkiewicz, Sebastyanowi Synowcowi Jego", "Kraśnik", "mieszczanin", [
    w(817, 1730, "synowiec Kazimierza, współwłaściciel ogródka za młynem", "Rozmierzenie"),
])
merge_or_add("Kazimierz", "Jeziorkowski", "Jeziorkowski, Imci Pana Kazimirza Jeziorkowskiego Administratora Strużego", "Stróża", "administrator stróżycki", [
    w(818, 1730, "wydający rozkaz rozmierzenia ogródka po 43 łokcie", "Rozmierzenie"),
])
merge_or_add("Walanna", "Lubrzycka", "Lubrzycka, Ucciwa Walanna Lubrzycka", "Kraśnik", "mieszczka", [
    w(818, 1730, "pobita ciężko kijem przez magistra budującego u Wigdora", "Obdukcja"),
])
merge_or_add("Łusielski", "Łusielski", "Łusielski, Magistrowi Łusielskiemu?", "Kraśnik", "magister / budowniczy", [
    w(818, 1730, "obwiniony o pobicie Walanny Lubrzyckiej", "Obdukcja"),
])
merge_or_add("Wigdor", "Wigdor", "Wigdor, u Wigdora", "Kraśnik", "obywatel żydowski", [
    w(818, 1730, "właściciel domu budowanego przez magistra Łusielskiego", "Obdukcja"),
])
merge_or_add("Jakub", "Troyczak", "Troyczak, Ucciwemu Jakubowi Troyczakowi, Ucciwy Jakub Troyczak, Jakubowi Troyczakowi", "Kraśnik", "mieszczanin", [
    w(818, 1730, "obwiniony o nocne pobicie Jana Małborskiego na paszy", "Protestacja"),
    w(819, 1730, "świadek wizji żyta Wojciecha Micha", "Protestacja"),
    w(828, 1730, "pozwany przez niewierną Maryankę", "Pozwy"),
    w(830, 1730, "obwiniony w obdukcji ran Mikołaja Gzymka", "Obdukcja"),
])
merge_or_add("Maryasz", "Strażnik", "Strażnik, Maryaszowi Straznikowi", "Kraśnik", "strażnik miejski", [
    w(818, 1730, "obwiniony o pobicie Jana Małborskiego na paszy", "Protestacja"),
    w(830, 1730, "obwiniony w obdukcji ran Mikołaja Gzymka", "Obdukcja"),
])
merge_or_add("Mikołaj", "Gzymek", "Gzymek, Ucciwy Mikołay Gzymek, Gzymek, Mikołay Gzymek, Ucciwego Mikołaja Gzymka", "Kraśnik", "mieszczanin", [
    w(818, 1730, "początek obdukcji ran w nazajutrz po św. Augustynie 1730 r.", "Obdukcja"),
    w(819, 1730, "dokończenie obdukcji ran zadanych przez Wojciecha Frankiewicza", "Obdukcja"),
    w(823, 1730, "obdukcja rany ciętej na czole od kamienia", "Obdukcja"),
    w(830, 1730, "obdukcja ran zadanych przez Kawkę, Troyczaka, Maryasza i Krzysztofa Gzymka", "Obdukcja"),
])
merge_or_add("Wojciech", "Frankiewicz", "Frankiewicz, Woyciechowi Frankiewiczowi młodzianowi, Woyciechowi", "Kraśnik", "młodzian / syn wójta Kaspra", [
    w(819, 1730, "obwiniony o poranienie Mikołaja Gzymka", "Obdukcja"),
    w(822, 1730, "obwiniony o pobicie pięściami prezydenta Adama Wilczyńskiego", "Protestacja"),
])
merge_or_add("Wojciech", "Mich", "Mich, Ucciwy Woyciech Mich", "Kraśnik", "mieszczanin", [
    w(819, 1730, "protestujący przeciw teściowej Jędrzejowej Gzymkowej o żyto", "Protestacja"),
])
merge_or_add("Jędrzejowa", "Gzymkowa", "Gzymkowa, Ucciwey Jędrzeiowey Gzymkowey Marce Żony Swoiey", "Kraśnik", "teściowa Wojciecha Micha", [
    w(819, 1730, "obwiniona o spór i zamianę snopów żyta", "Protestacja"),
])
merge_or_add("Jędrzej", "Boguta", "Boguta, Ucciwy Jędrzey Boguta", "Kraśnik", "mieszczanin", [
    w(819, 1730, "obdukcja ran po pobiciu przez księdza Lednickiego", "Obdukcja"),
])
merge_or_add("Marcin", "Pawłowski", "Pawłowski, Martino Pawłowski", "Kraśnik", "kanonik regularny laterański", [
    w(820, 1730, "świadek w łacińskiej protestacji księdza Lednickiego", "Protestacja (łac.)"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Hon. Andream Boguta, Andream Boguta", "Kraśnik", "przedmieszczanin", [
    w(820, 1730, "obwiniony przez księdza Lednickiego o skandal w Rzeczycy Księżej", "Protestacja (łac.)"),
    w(821, 1730, "dokończenie protestacji o znieważenie księdza Lednickiego", "Protestacja (łac.)"),
])
merge_or_add("Jan", "Szydłowski", "Szydłowski, Nobili Joanni Szydłowski", "Rzeczyca Księża", "szlachetny administrator dóbr rzeczyckich", [
    w(820, 1730, "administrator folwarku w Rzeczycy Księżej w relacji księdza Lednickiego", "Protestacja (łac.)"),
])
merge_or_add("Stanisław", "Boryk", "Boryk, Stanisław Boryk", "Kraśnik", "taksator miejski", [
    w(821, 1730, "taksator szkody w tatarce Marszałka i Wilczyńskiego", "Wizja"),
])
merge_or_add("Maryasz", "Rudkowski", "Rudkowski, Maryasz Rudkowski", "Kraśnik", "taksator miejski", [
    w(821, 1730, "taksator szkody w tatarce Marszałka i Wilczyńskiego", "Wizja"),
])
merge_or_add("Stanisław", "Frankiewicz", "Frankiewicz, Stanisławowi", "Kraśnik", "młodzian / syn wójta Kaspra", [
    w(822, 1730, "uczestnik zajścia z prezydentem Adamem Wilczyńskim", "Protestacja"),
])
merge_or_add("Józef", "Koza", "Koza, Jozef Koza, Brat Jego młodszy", "Kraśnik", "mieszczanin", [
    w(822, 1730, "obdukcja ran (odcięty mały palec prawej ręki)", "Obdukcja"),
    w(823, 1730, "dokończenie obdukcji ran braci Kozów", "Obdukcja"),
])
merge_or_add("Wojciech", "Koza", "Koza, Trzeci Brat Woyciech", "Kraśnik", "mieszczanin", [
    w(823, 1730, "obdukcja rany na łokciu i przeciętej sukmany", "Obdukcja"),
])
merge_or_add("Józef", "Bawiśłowicz", "Bawiśłowicz, Jozefa Bawisłowicza", "Skarb Solny JKM", "towarzysz Skarbu Solnego JKM", [
    w(823, 1730, "obdukcja ciężkiego pobicia na afektację rotmistrza Skarbu Solnego", "Obdukcja"),
])
merge_or_add("Wojciech", "Raczyński", "Raczyński, Pocztowy Woyciech Raczynski", "Skarb Solny JKM", "pocztowy Skarbu Solnego JKM", [
    w(823, 1730, "obdukcja ciężkiego pobicia (rana do kości nad uchem)", "Obdukcja"),
])
merge_or_add("Franciszek", "Kosidło", "Kosidło, Franciszek Kosidło", "Kraśnik", "mieszczanin", [
    w(824, 1730, "obdukcja ran na czuprynie i ramionach", "Obdukcja"),
])
merge_or_add("Stanisław", "Kidacki", "Kidacki, Ucciwi Stanisław Kidacki", "Kraśnik", "szewc / mieszczanin", [
    w(824, 1730, "protestujący przeciw Chordejowskiemu o ciskanie kamieniami i obelgi", "Protestacja"),
])
merge_or_add("Maryasz", "Koszykowicz", "Koszykowicz, Maryasz Koszykowicz", "Kraśnik", "mieszczanin", [
    w(824, 1730, "protestujący przeciw Chordejowskiemu o uderzenie matki kamieniem", "Protestacja"),
])
merge_or_add("Jan", "Chordejowski", "Chordejowski, Sław. Chordejowskiemu, Sław. Janowi Chordejowskiemu", "Kraśnik", "mieszczanin", [
    w(824, 1730, "obwiniony o ciskanie kamieniami w domy i w winiarnię Grzegorza Kępy", "Protestacja"),
    w(825, 1730, "pozwany przez cechmistrza Mikołaja Okunia za obelgi przeciw szewcom", "Protestacja"),
])
merge_or_add("Grzegorz", "Kępa", "Kępa, Grzegorz Kępa", "Kraśnik", "szynkarz / mieszkaniec winiarni", [
    w(824, 1730, "mieszkaniec winiarni obrzucanej nocą kamieniami", "Protestacja"),
])
merge_or_add("Sebastyan", "Świtkowski", "Świtkowski, Ucciwym Sebastyanem Switkowskim, Aktor", "Kraśnik", "mieszczanin", [
    w(824, 1730, "aktor przeciw Piotrowi Połokowiczowi o pacierze warte 8 zł", "Dekret"),
    w(825, 1730, "zobowiązany z żoną do przysięgi na wartość pacierzy", "Dekret"),
])
merge_or_add("Piotr", "Połokowicz", "Połokowicz, Ucciwym Piotrem Połokowiczem, pozwani", "Kraśnik", "mieszczanin", [
    w(824, 1730, "pozwany z żoną o zagubione w kościele pacierze", "Dekret"),
    w(825, 1730, "zobowiązany do zwrotu wartości pacierzy po przysiędze aktorów", "Dekret"),
])
merge_or_add("Maciej", "Koszykowicz", "Koszykowicz, Ucciwym Matyaszem Koszykowiczem", "Kraśnik", "mieszczanin", [
    w(825, 1730, "aktor przeciw braciom Wolakom o 8 zł długu", "Dekret"),
])
merge_or_add("Mikołaj", "Wolak", "Wolak, Mikołaiem Wolakami", "Kraśnik", "mieszczanin", [
    w(825, 1730, "zobowiązany z bratem Piotrem do spłaty 8 zł w 2 ratach", "Dekret"),
])
merge_or_add("Piotr", "Wolak", "Wolak, Piotrem Wolakami Bracią rodzonemi", "Kraśnik", "mieszczanin", [
    w(825, 1730, "zobowiązany z bratem Mikołajem do spłaty 8 zł długu", "Dekret"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń, Sławetny Mikołay Okun Cechmistrz Kunsztu Szewskiego", "Kraśnik", "cechmistrz kunsztu szewskiego", [
    w(825, 1730, "protestujący z bracią przeciw Janowi Chordejowskiemu o obelgi", "Protestacja"),
])
merge_or_add("Maryasz", "Pasierb Wilczyński", "Pasierb Wilczyński, Ucciwego Maryasza Pasierba Wilczynskiego, Maryaszowi", "Kraśnik", "mieszczanin", [
    w(826, 1730, "instygator inkwizycji i aktor przeciw Józefowi Zdybowi o zbicie świni", "Inkwizycja"),
    w(827, 1730, "odbiorca 8 zł za zabitą świnię w razie braku przysięgi Zdyba", "Dekret"),
])
merge_or_add("Tomasz", "Młynarczyk", "Młynarczyk, Ucciwy Tomasz Młynarczyk", "Kraśnik", "mieszczanin", [
    w(826, 1730, "1. świadek w sprawie zgonienia świń przez Józefa Zdyba", "Inkwizycja"),
])
merge_or_add("Józef", "Zdyb", "Zdyb, Jozef Zdyb, pozwanemu", "Kraśnik", "mieszczanin", [
    w(826, 1730, "pozwany o zbicie świni rosłej Maryasza Pasierba Wilczyńskiego", "Inkwizycja"),
    w(827, 1730, "zobowiązany do przysięgi samo trzec z bratem i żoną", "Dekret"),
])
merge_or_add("Jędrzej", "Peronek", "Peronek, Jędrzeiem Peronkiem?", "Kraśnik", "mieszczanin", [
    w(826, 1730, "wzmiankowany w zeznaniu Tomasza Młynarczyka", "Inkwizycja"),
])
merge_or_add("Jan", "Posoniak", "Posoniak, Ucciwy Jan Posoniak", "Kraśnik", "mieszczanin", [
    w(826, 1730, "2. świadek w sprawie zbitej świni", "Inkwizycja"),
])
merge_or_add("Słupa", "Słupa", "Słupa, Słupa?", "Kraśnik", "mieszczanin", [
    w(826, 1730, "współuczestnik gonienia świń z Józefem Zdybem", "Inkwizycja"),
])
merge_or_add("Antoni", "Nowacki", "Nowacki, Ucciwy Antoni Nowacki, Obducenci, Ucciwego Antoniego Nowackiego", "Kraśnik", "mieszczanin", [
    w(827, 1730, "obdukcja ran po pobiciu przez Janczyka, Smychara i Nagórskiego", "Obdukcja"),
    w(828, 1730, "dokończenie obdukcji Antoniego Nowackiego", "Obdukcja"),
    w(829, 1730, "aktor otrzymujący 4 grzywny i opłacenie cyrulika od Nagórskiego", "Dekret"),
])
merge_or_add("Stanisław", "Janczyk", "Janczyk, Stanisław Janczyk Mularz, Stanisławem Janczykiem", "Kraśnik", "mularz", [
    w(827, 1730, "obwiniony o pobicie Antoniego Nowackiego", "Obdukcja"),
    w(829, 1730, "współpozwany w dekrecie Antoniego Nowackiego", "Dekret"),
])
merge_or_add("Michał", "Smychar", "Smychar, Michał Smychar, Michał", "Kraśnik", "mieszczanin", [
    w(827, 1730, "obwiniony o pobicie kijem Antoniego Nowackiego i jego żony", "Obdukcja"),
    w(829, 1730, "wzmiankowany w zeznaniu Szymona Tokarskiego", "Inkwizycja"),
])
merge_or_add("Wojciechowski", "Wojciechowski", "Wojciechowski, Woyciechowskiemu?", "Kraśnik", "mieszczanin", [
    w(828, 1730, "pozwany przez niewierną Maryankę", "Pozwy"),
])
merge_or_add("Jan", "Rodzenek", "Rodzenek, Rodzenkowi Janowi", "Kraśnik", "mieszczanin", [
    w(828, 1730, "pozwany przez niewierną Maryankę", "Pozwy"),
])
merge_or_add("Szymon", "Truśkawka", "Truśkawka, Szymonowi Truskawkom", "Kraśnik", "mieszczanin", [
    w(828, 1730, "pozwany z bratem Mikołajem przez niewierną Maryankę", "Pozwy"),
])
merge_or_add("Mikołaj", "Truśkawka", "Truśkawka, Mikołaiowi Truskawkom Braciom rodzonym", "Kraśnik", "mieszczanin", [
    w(828, 1730, "pozwany z bratem Szymonem przez niewierną Maryankę", "Pozwy"),
])
merge_or_add("Kazimierz", "Kacimierski", "Kacimierski, Ucciwym Kazimirzem Kacimierskim", "Kraśnik", "mieszczanin", [
    w(828, 1730, "aktor z żoną przeciw Kazimierzowej Pilaszkiewiczowej o najście i pobicie", "Dekret"),
])
merge_or_add("Kazimierzowa", "Pilaszkiewiczowa", "Pilaszkiewiczowa, Pozwaną Kazimirzową Pilaszkiewiczową", "Kraśnik", "mieszczka", [
    w(828, 1730, "skazana na deprekację, 2 dni więzienia z córką i grzywnę", "Dekret"),
])
merge_or_add("Szymon", "Tokarski", "Tokarski, Ucciwy Szymon Tokarski", "Kraśnik", "mieszczanin", [
    w(829, 1730, "1. świadek w sprawie bójki u Boruchowej między Nowackim a Nagórskim", "Inkwizycja"),
])
merge_or_add("Boruchowa", "Boruchowa", "Boruchowa, do Boruchowey", "Kraśnik", "szynkarka żydowska", [
    w(829, 1730, "w jej domu doszło do kłótni o 20 gr", "Inkwizycja"),
])
merge_or_add("Wojciech", "Kawka", "Kawka, Woyciechowi Kawce", "Kraśnik", "mieszczanin", [
    w(830, 1730, "obwiniony w obdukcji ran Mikołaja Gzymka", "Obdukcja"),
])
merge_or_add("Herszkowa", "Woroniczowa", "Woroniczowa, Niewierney Herszkowey Woroniczowey?", "Kraśnik", "obywatelka żydowska", [
    w(830, 1730, "instygatorka zeznania B. Biegańskiego o napadzie w Rozwadowie", "Zeznanie"),
])
merge_or_add("Bartłomiej", "Biegański", "Biegański, Bartłomiey Bieganski", "Kraśnik (okolice)", "świadek / podróżny", [
    w(830, 1730, "zeznający o podróży z Herszkową Woroniczową z Rozwadowa", "Zeznanie"),
])
merge_or_add("Leonard", "Kiełczewski", "Kiełczewski, Leonardus Kielczewski", "Kraków", "archiprezbiter infułat kościoła Mariackiego w Krakowie", [
    w(831, 1791, "wystawca ekstraktu metryki chrztu Ewy Chobrzyńskiej", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Józef", "Zapalski", "Zapalski, Josephus Zapalski", "Kraków", "penitencjarz i wikary kościoła Mariackiego", [
    w(831, 1791, "duchowny udzielający chrztu Ewie Chobrzyńskiej 24 I 1791 r.", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Ewa", "Chobrzyńska", "Chobrzyńska, Evam Gertrudem Mariannam Theresiam Josepham, Mca Eva Chobrzyńska", "Kraków", "córka podczaszego inowłodzkiego", [
    w(831, 1791, "ochrzczona 24 I 1791 r. w kościele Mariackim w Krakowie", "Ekstrakt metryki (łac.)"),
    w(834, 1791, "tytuł ekstraktu metryki chrztu na odwrociu dokumentu", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Michał", "Chobrzyński", "Chobrzyński, Michaelis Chobrzyński Subdapiferi Inovlodiensis", "Kraków / Inowłódz", "podczaszy inowłodzki", [
    w(831, 1791, "ojciec ochrzczonej Ewy Chobrzyńskiej", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Józefa", "Czempińska", "Czempińska, Josepha Czempińska", "Kraków", "żona podczaszego Michała Chobrzyńskiego", [
    w(831, 1791, "matka ochrzczonej Ewy Chobrzyńskiej", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Ludwik", "Przanowski", "Przanowski, Ludovicus de Przanowice Przanowski", "Kraków", "kapitan regimentu pieszego J. Wodzickiego / komisarz cywilno-wojskowy", [
    w(831, 1791, "ojciec chrzestny Ewy Chobrzyńskiej", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Józef", "Wodzicki", "Wodzicki, Josephi Wodzicki", "Kraków", "generał major wojsk koronnych", [
    w(831, 1791, "dowódca regimentu pieszego, w którym służył Ludwik Przanowski", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Maryanna Józefa", "Kośmińska", "Kośmińska, Marianna Josepha Lubicz de Kośmińskie", "Kraków", "żona Antoniego Sierawskiego", [
    w(831, 1791, "matka chrzestna Ewy Chobrzyńskiej", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Antoni", "Słoń Sierawski", "Słoń Sierawski, Antonii de Sierow Słoń Sierawski, Antoni Słoń Sierawski", "Kraków", "notariusz publiczny kurialny", [
    w(831, 1791, "mąż matki chrzestnej Maryanny Józefy z Kośmińskich", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Jakub", "Latkiewicz", "Latkiewicz, Jacobus Latkiewicz", "Kraków", "senior wikariuszów kościoła Mariackiego", [
    w(831, 1791, "podpisujący ekstrakt metryki chrztu 26 I 1791 r.", "Ekstrakt metryki (łac.)"),
])
merge_or_add("Wojciech", "Wolf", "Wolf, IMci Panu Woyciech. Wolfowi Towarzyszowi Pancernego Znaku, WMPanu Dobrodziejowi", "Kobiernice", "towarzysz pancernego znaku starosty lwowskiego", [
    w(832, 1737, "adresat luźnej kartki zachowanej w księdze", "Adres / Korespondencja luźna"),
    w(833, 1737, "adresat listu gospodarczego o koniach, sianie i klaczach", "Korespondencja luźna"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 33 (#801-#835)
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
    if int(rec["nr_skanu"]) < 801:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part33.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part33.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part33.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 33: {total_tokens}/{total_tokens} (100%).")
