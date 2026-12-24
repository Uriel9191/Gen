#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 26 (skany #626-#650) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part26.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part25.json i main_data_j26_part26.json.
"""

import csv
import json
import re

with open("gen_data_j26_part25.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part26.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1732–1734")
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


# #626–#650
merge_or_add("Benedykt", "Świątkowski", "Świątkowski", "Kraśnik", "burmistrz", [
    w(626, 1732, "burmistrz w dokończeniu intromisji", "Intromisja"),
])
merge_or_add("Andrzej", "Zdyb", "Zdyb, Zdybiowicz", "Kraśnik", "ławnik / burmistrz", [
    w(626, 1732, "ławnik w dokończeniu intromisji", "Intromisja"),
    w(649, 1734, "burmistrz przy rozliczeniu cechu szewskiego", "Manifestacja"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "pisarz miejski", [
    w(626, 1732, "pisarz w dokończeniu intromisji", "Intromisja"),
    w(641, 1733, "pisarz deputowany do przeczytania inkwizycji", "Zapis"),
    w(649, 1734, "pisarz przy rozliczeniu cechu szewskiego", "Manifestacja"),
])
merge_or_add("Marcin", "Cwieka", "Cwieka", "Kraśnik", "mieszczanin", [
    w(626, 1732, "aktor przeciw Janowi Barankowiczowi o 12 zł", "Dekret"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "sławetny", [
    w(626, 1732, "pozwany przez Marcina Cwiekę o 12 zł", "Dekret"),
])
merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "sławetny", [
    w(626, 1732, "manifestujący przeciw Maryaszowi Strudze", "Manifestacja"),
    w(630, 1732, "powtórnie manifestujący przeciw Maryaszowi Strudze", "Manifestacja"),
])
merge_or_add("Maryasz", "Struga", "Struga", "Kraśnik", "mieszczanin", [
    w(626, 1732, "pozwany w manifestacji Jana Chordejowskiego", "Manifestacja"),
    w(627, 1732, "wspomniany w zeznaniu Stanisławowej Wilkowej o słodzie", "Inkwizycja"),
    w(630, 1732, "pozwany w powtórnej manifestacji Chordejowskiego", "Manifestacja"),
])
merge_or_add("Paweł", "Wiatrek", "Wiatrek", "Kraśnik", "mieszczanin", [
    w(626, 1732, "inicjator inkwizycji przeciw Marcinowej Wardężynie", "Inkwizycja"),
    w(627, 1732, "aktor w dekrecie przeciw Marcinowej Wardężynie", "Dekret"),
])
merge_or_add("Jerzy", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(626, 1732, "świadek w inkwizycji Pawła Wiatrka", "Inkwizycja"),
])
merge_or_add("Marcinowa", "Wardężyna", "Wardęga", "Kraśnik", "mieszczka", [
    w(626, 1732, "strona w kłótni na wołowej skórze", "Inkwizycja"),
    w(627, 1732, "zobowiązana do przeprosin w dekrecie Pawła Wiatrka", "Dekret"),
])
merge_or_add("Leybuś", "Ayzykowicz", "Leybuś Ayzykowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(627, 1732, "inicjator inkwizycji w sprawie słodu", "Inkwizycja"),
])
merge_or_add("Stanisławowa", "Wilkowa", "Wilk", "Podlesie / Kraśnik", "młynarka podmiejska", [
    w(627, 1732, "świadek w inkwizycji Leybusia Ayzykowicza", "Inkwizycja"),
])
merge_or_add("Moszek", "Gorayski", "Moszek Gorayski", "Kraśnik", "mieszkaniec żydowski", [
    w(627, 1732, "wierzyciel na 200 zł przy spalonej chałupie Jankowicza", "Rezygnacja"),
    w(628, 1732, "aktor przeciw Michałowi Posoniakowi o 36 zł 22 gr", "Rezygnacja / Dekret"),
])
merge_or_add("Rochla", "Zelikówna", "Rochla Zelikówna", "Kraśnik", "mieszkanka żydowska", [
    w(627, 1732, "współwierzycielka na 200 zł z Moszkiem Gorayskim", "Rezygnacja"),
])
merge_or_add("Jędrzej", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin", [
    w(627, 1732, "rezygnujący z placu po spalonej chałupie za 200 zł", "Rezygnacja"),
    w(628, 1732, "wspomniany w dokończeniu rezygnacji", "Rezygnacja"),
    w(647, 1733, "pozwany przez Bartosza Zdyba oraz Ozyjową o 18 zł 10 gr", "Dekret"),
    w(648, 1734, "zobowiązany do spłaty i pozwany o wybicie okien", "Dekret / Obdukcja"),
])
merge_or_add("Magdalena", "Śmigurówna", "Śmigura?", "Kraśnik", "mieszczka (żona Jędrzeja Jankowicza)", [
    w(627, 1732, "współrezygnująca z placu po spalonej chałupie", "Rezygnacja"),
])
merge_or_add("Michał", "Posoniak", "Posoniak", "Kraśnik", "mieszczanin", [
    w(628, 1732, "pozwany przez Moszka Gorayskiego o 36 zł 22 gr", "Dekret"),
])
merge_or_add("Kazimierzowa", "Solicka", "Solicki", "Kraśnik", "mieszczka", [
    w(628, 1732, "wspomniana w dekrecie o chałupę i dług", "Dekret"),
    w(644, 1733, "świadek w sprawie kradzieży chust Posoniackiego", "Inkwizycja"),
])
merge_or_add("Ozyjasz", "Moszkowicz", "Ozyjasz Moszkowicz", "Kraśnik / Zamość", "mieszkaniec żydowski", [
    w(628, 1732, "wierzyciel spłacony 5 zł przez Posoniaka", "Dekret"),
])
merge_or_add("Jan", "Muszka", "Muszka?", "Suchynia", "poddany ze wsi Suchyni", [
    w(629, 1732, "zeznający w procesie kryminalno-obyczajowym o kazirodztwo", "Inkwizycja kryminalna"),
])
merge_or_add("Maryna", "Smoczkówna", "Smoczek?", "Suchynia", "stryjeczna siostra Jana Muszki", [
    w(629, 1732, "zeznająca w procesie kryminalno-obyczajowym", "Inkwizycja kryminalna"),
])
merge_or_add("(N)", "Rożysz", "Rożysz?", "Kraśnik / okolice", "J.W.P. (pan poddanego)", [
    w(629, 1732, "pan obducenta pociętego szablą", "Obdukcja"),
])
merge_or_add("Stanisław", "Rolak", "Rolak?", "Kraśnik", "świadek", [
    w(630, 1732, "świadek pierwszy bójki z szablą na gospodzie", "Inkwizycja"),
])
merge_or_add("Stanisław", "Kaniak", "Kaniak?", "Kraśnik", "świadek", [
    w(630, 1732, "świadek drugi bójki z szablą na gospodzie", "Inkwizycja"),
])
merge_or_add("Maryasz", "Taraszek", "Taraszek?", "Kraśnik", "mieszczanin", [
    w(631, 1732, "skazany na 4 zł i więzienie za poderznięcie palca szablą", "Dekret"),
])
merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(631, 1732, "skazany na 2 dni więzienia w sprawie bójki z szablą", "Dekret"),
])
merge_or_add("(N)", "Celej", "Celej", "Kraśnik", "mieszczanin", [
    w(631, 1732, "skazany na więzienie w sprawie bójki z szablą", "Dekret"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(632, 1732, "aktor z bratem Józefem przeciw Marcinowi Pussakowi o sól", "Dekret"),
])
merge_or_add("Józef", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(632, 1732, "współaktor z bratem Marcinem o 9 miarek soli", "Dekret"),
])
merge_or_add("Marcin", "Pussak", "Pussak?", "Kraśnik", "mieszczanin", [
    w(632, 1732, "pozwany przez braci Zdybów o sól", "Dekret"),
])
merge_or_add("Marcinowa", "Kępina", "Kępa", "Kraśnik", "wdowa / mieszczka", [
    w(633, 1732, "strona w sprawie o 9 zł 22 gr", "Dekret"),
    w(634, 1733, "świadek drugi w sprawie Augustyna Piotrowczyka", "Inkwizycja"),
    w(635, 1733, "dokończenie zeznania o świni", "Inkwizycja"),
    w(636, 1733, "wskazana na świadka w sprawie Piotrowczyka", "Dekret"),
    w(639, 1733, "wskazana do przysięgi z Reliankiem", "Dylacja"),
])
merge_or_add("Stanisław", "Mendalka", "Mendal", "Kraśnik", "mieszczanin", [
    w(634, 1733, "aktor w dylacji z Walentym Tokarczykiem", "Dylacja"),
    w(636, 1733, "pozwany przez Bartosza Mendalkę i Walentego Tokarczyka", "Dekret"),
    w(637, 1733, "zobowiązany do zapłaty 12 zł z gruntu", "Dekret"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(634, 1733, "pozwany w dylacji Stanisława Mendalki", "Dylacja"),
    w(636, 1733, "współaktor przeciw Stanisławowi Mendalce", "Dekret"),
    w(637, 1733, "wygrany w sprawie ze szwagrem Stanisławem Mendalką", "Dekret"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(634, 1733, "strona w inkwizycji o zdechłą świnię", "Inkwizycja"),
    w(635, 1733, "wygrany w dekrecie przeciw Stanisławowi Reliankowi", "Dekret"),
    w(636, 1733, "obducent ran pobity przez Relianka i Pyzika", "Obdukcja / Dekret"),
    w(637, 1733, "inicjator inkwizycji o pobicie w sadzie", "Inkwizycja"),
    w(638, 1733, "strona w zeznaniach o pobiciu w sadzie i dylacji", "Inkwizycja / Dylacja"),
    w(639, 1733, "aktor przeciw Reliankowi o zabicie świni i kradzież snopków", "Inkwizycja"),
    w(640, 1733, "strona w dylacji na komplanację z Reliankiem", "Dylacja"),
    w(641, 1733, "strona w zapisie o przeczytanie inkwizycji", "Zapis"),
])
merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(634, 1733, "pozwany przez Augustyna Piotrowczyka o zdechłą świnię", "Inkwizycja"),
    w(635, 1733, "skazany na 1 grzywnę i przeprosiny za zawleczenie świni", "Dekret"),
    w(636, 1733, "pozwany w obdukcji i dekrecie Piotrowczyka", "Obdukcja / Dekret"),
    w(637, 1733, "wspomniany w zeznaniu Łukasza Wójcika", "Inkwizycja"),
    w(638, 1733, "pozwany o pobicie w sadzie i dylacja na przysięgę", "Inkwizycja / Dylacja"),
    w(639, 1733, "pozwany o zabicie świni i kradzież snopków", "Inkwizycja"),
    w(640, 1733, "zobowiązany do ugody z Piotrowczykiem", "Dylacja"),
    w(641, 1733, "zarzucający fałsz sądowi w domu Piotrowczyka", "Zapis"),
])
merge_or_add("Marcin", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(634, 1733, "świadek pierwszy w sprawie Piotrowczyka i Relianka", "Inkwizycja"),
])
merge_or_add("Stanisław", "Pyzik", "Pyzik", "Kraśnik", "mieszczanin", [
    w(636, 1733, "pozwany w obdukcji i dekrecie Piotrowczyka", "Obdukcja / Dekret"),
    w(637, 1733, "wspomniany w zeznaniu Łukasza Wójcika", "Inkwizycja"),
    w(638, 1733, "przyznający się do uderzenia leżącego Piotrowczyka", "Inkwizycja"),
    w(639, 1733, "wspomniany w skardze Piotrowczyka", "Inkwizycja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin", [
    w(636, 1733, "wskazany na świadka w sprawie Piotrowczyka", "Dekret"),
    w(637, 1733, "świadek w inkwizycji Piotrowczyka", "Inkwizycja"),
    w(642, 1733, "protestujący przeciw braciom Biegajczykom o pobicie", "Protestacja"),
    w(643, 1733, "aktor w dekrecie przeciw braciom Biegajczykom o wieprza", "Inkwizycja / Dekret"),
])
merge_or_add("Bartosz", "Mendalka", "Mendal", "Kraśnik", "mieszczanin", [
    w(636, 1733, "współaktor przeciw Stanisławowi Mendalce", "Dekret"),
    w(637, 1733, "wygrany w sprawie o 12 zł ze szwagrem", "Dekret"),
])
merge_or_add("Maryasz", "Latosiewicz", "Latosiewicz", "Kraśnik", "mieszczanin", [
    w(637, 1733, "świadek o napaści Janowej Małborskiej przed weselem", "Inkwizycja"),
])
merge_or_add("Marcin", "Latosiewicz", "Latosiewicz", "Kraśnik", "mieszczanin", [
    w(637, 1733, "obecny w chałupie Maryasza przed weselem", "Inkwizycja"),
    w(638, 1733, "pozwany przez Jana Małborskiego o pobicie na weselu", "Dylacja"),
    w(639, 1733, "uderzający Małborskiego kijem w zeznaniu świadka", "Inkwizycja"),
    w(640, 1733, "pozwany w zeznaniu Bogucianki i dekrecie Małborskiego", "Inkwizycja / Dekret"),
    w(641, 1733, "skazany na 2 zł, przeprosiny i 1 grzywnę za uderzenie kijem", "Dekret"),
    w(648, 1734, "wspomniany w obdukcji i pozwany o wybicie okien", "Obdukcja / Dekret"),
])
merge_or_add("Janowa", "Małborska", "Małborski", "Kraśnik", "mieszczka", [
    w(637, 1733, "wybijająca drzwi u Maryasza Latosiewicza", "Inkwizycja"),
    w(638, 1733, "rozczepiona na weselu w zeznaniu Czostkowiczowej", "Inkwizycja / Dylacja"),
])
merge_or_add("Antoni", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "syn wójta", [
    w(637, 1733, "wspomniany w zeznaniu Maryasza Latosiewicza", "Inkwizycja"),
    w(638, 1733, "pozwany przez Jana Małborskiego o pobicie na weselu", "Dylacja"),
    w(639, 1733, "uczestnik bójki u Małborskich", "Inkwizycja"),
    w(640, 1733, "wspomniany w zeznaniu Bogucianki i dekrecie", "Inkwizycja / Dekret"),
    w(641, 1733, "przeproszony przez Małborskiego w dekrecie", "Dekret"),
])
merge_or_add("Wojciechowa", "Czostkowiczowa", "Czostkowicz?", "Kraśnik", "mieszczka", [
    w(638, 1733, "świadek widzący rozczepioną Małborską na weselu", "Inkwizycja"),
])
merge_or_add("Jan", "Małborski", "Małborski", "Kraśnik", "mieszczanin", [
    w(638, 1733, "aktor przeciw Marcinowi Latosiewiczowi i Antoniemu Pilaszkiewiczowi", "Dylacja"),
    w(639, 1733, "inicjator inkwizycji o bójkę na weselu", "Inkwizycja"),
    w(640, 1733, "aktor w dekrecie przeciw Latosiewiczowi i Pilaszkiewiczowi", "Dekret"),
    w(641, 1733, "zobowiązany do przeproszenia Antoniego Pilaszkiewicza", "Dekret"),
])
merge_or_add("Stanisławowa", "Zdybiowa", "Zdyb", "Kraśnik", "mieszczka", [
    w(638, 1733, "świadek słyszący wołanie gwałtu przez Piotrowczyka", "Inkwizycja"),
])
merge_or_add("Tomasz", "Dziński", "Dziński?", "Kraśnik", "szewczyk", [
    w(639, 1733, "świadek w inkwizycji Jana Małborskiego", "Inkwizycja"),
    w(640, 1733, "odnierający kij Marcinowi Latosiewiczowi", "Inkwizycja"),
])
merge_or_add("Katarzyna", "Bogucianka", "Bogucianka?", "Kraśnik", "świadek", [
    w(639, 1733, "wspomniana w zeznaniu Tomasza Dzińskiego", "Inkwizycja"),
    w(640, 1733, "świadek w sprawie bójki Małborskiego z Latosiewiczem", "Inkwizycja"),
])
merge_or_add("(N)", "Paweł", "Paweł", "Kraśnik", "parobek Augustyna Piotrowczyka", [
    w(639, 1733, "parobek wskazany do przysięgi w sprawie snopków", "Inkwizycja"),
])
merge_or_add("Bartosz", "Rzadkowski", "Rzadkowski", "Kraśnik", "mieszczanin", [
    w(641, 1733, "wspomniany w zapisie sądu o sprawie Piotrowczyka", "Zapis"),
])
merge_or_add("Mikołaj", "Okuń", "Okuń", "Kraśnik", "cechmistrz szewski / świadek", [
    w(641, 1733, "świadek w zapisie o słowach Stanisława Relianka", "Zapis"),
    w(642, 1733, "cechmistrz szewski skarżący Adama Posoniackiego o 10 zł", "Dekret"),
    w(649, 1734, "cechmistrz szewski pozwany przez Michała Grymuzę o rachunki za 10 lat", "Protestacja / Manifestacja"),
    w(650, 1734, "cechmistrz szewski ukarany kosztami za brak rachunków", "Dekret"),
])
merge_or_add("Mikołaj", "Biegajczyk", "Biegajczyk", "Kraśnik", "mieszczanin", [
    w(642, 1733, "pozwany w protestacji Łukasza Wójcika o pobicie", "Protestacja"),
    w(643, 1733, "skazany na grzywnę i więzienie w sprawie o wieprza", "Inkwizycja / Dekret"),
])
merge_or_add("Paweł", "Biegajczyk", "Biegajczyk", "Kraśnik", "mieszczanin", [
    w(642, 1733, "pozwany w protestacji Łukasza Wójcika o pobicie", "Protestacja"),
    w(643, 1733, "skazany na grzywnę i więzienie w sprawie o wieprza", "Inkwizycja / Dekret"),
])
merge_or_add("Adam", "Posoniacki", "Posoniacki", "Kraśnik", "szewc / zięć Mikołaja Przepada", [
    w(642, 1733, "zobowiązany do oddania 10 zł cechowi szewskiemu", "Dekret"),
    w(644, 1733, "inicjator inkwizycji i aktor o skradzione chusty", "Inkwizycja / Dylacja / Dekret"),
    w(645, 1733, "aktor w dokończeniu dekretu przeciw Rzepce", "Dekret"),
    w(650, 1734, "wymieniony przy 10 zł w rozliczeniu cechu szewskiego", "Dekret"),
])
merge_or_add("Michał", "Grymuza", "Grymuza", "Kraśnik", "były cechmistrz szewski", [
    w(642, 1733, "dłużnik na 10 zł w sprawie cechu szewskiego", "Dekret"),
    w(649, 1734, "protestujący i manifestujący przeciw Mikołajowi Okuniowi o rachunki", "Protestacja / Manifestacja"),
    w(650, 1734, "wygrany w dekrecie o rejestry percept i expens cechu", "Dekret"),
])
merge_or_add("Franciszek", "Potokowicz", "Potokowicz", "Kraśnik", "były ławnik", [
    w(643, 1733, "świadek pierwszy w sprawie bójki Wójcika z Biegajczykami", "Inkwizycja"),
])
merge_or_add("J.M. Pan", "Błażejowski", "Błażejowski", "Kraśnik", "towarzysz rozmowy świadka", [
    w(643, 1733, "wspomniany w zeznaniu Franciszka Potokowicza", "Inkwizycja"),
])
merge_or_add("Stanisław", "Bryczek", "Bryczek", "Kraśnik", "mieszkaniec", [
    w(643, 1733, "kopiący Łukasza Wójcika w zeznaniu świadka", "Inkwizycja"),
])
merge_or_add("Jadwiga", "Strażniczonka", "Strażniczonka?", "Kraśnik", "świadek", [
    w(644, 1733, "świadek w sprawie kradzieży chust Posoniackiego", "Inkwizycja"),
    w(645, 1733, "zobowiązana do przysięgi o nieznajomości kobiet", "Dekret"),
])
merge_or_add("Pawłowa", "Beszowska", "Beszowska?", "Kraśnik", "mieszczka", [
    w(644, 1733, "świadek rozmowy o chustach", "Inkwizycja"),
])
merge_or_add("Antoniowa", "Nowacka", "Nowacki", "Kraśnik", "mieszczka", [
    w(644, 1733, "świadek rozmowy o chustach", "Inkwizycja"),
])
merge_or_add("Maryasz", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(644, 1733, "niewinnie posądzony o kradzież chust", "Inkwizycja"),
    w(645, 1733, "wspomniany w dokończeniu dekretu o chusty", "Dekret"),
])
merge_or_add("Mikołaj", "Przepada", "Przepada", "Kraśnik", "pracowity (teść Adama Posoniackiego)", [
    w(644, 1733, "aktor z żoną i zięciem przeciw Grzegorzowi Rzepce", "Dylacja / Dekret"),
    w(645, 1733, "współaktor w dokończeniu dekretu o chusty", "Dekret"),
])
merge_or_add("Grzegorz", "Rzepka", "Rzepka", "Kraśnik", "mieszczanin", [
    w(644, 1733, "pozwany o skradzione chusty", "Dylacja / Dekret"),
    w(645, 1733, "zobowiązany z żoną do przysięgi, apelujący do Sądu Radzieckiego", "Dekret"),
])
merge_or_add("Starozakonna", "Ozyjowa", "Ozyjowa", "Kraśnik", "mieszkanka żydowska", [
    w(645, 1733, "protestująca przeciw Jędrzejowej Jankowiczowej o kamienie", "Protestacja"),
    w(647, 1733, "aktorka przeciw Jędrzejowi Jankowiczowi o 18 zł 10 gr", "Dekret"),
    w(648, 1734, "wygrana na 6 zł w dwóch ratach oraz 20 gr", "Dekret"),
])
merge_or_add("(N)", "Maryna", "Maryna", "Kraśnik", "służąca katoliczka u Ozyjowej", [
    w(645, 1733, "współprotestująca przeciw Jędrzejowej Jankowiczowej", "Protestacja"),
])
merge_or_add("Jędrzejowa", "Jankowiczowa", "Jankowicz", "Kraśnik", "mieszczka", [
    w(645, 1733, "pozwana o rzucanie kamieniami w Ozyjową i Marynę", "Protestacja"),
])
merge_or_add("(N)", "Lenartowa", "Lenartowa?", "Kraśnik", "stara kobieta", [
    w(645, 1733, "odprowadzana przez Ozyjową w stanie podbitym", "Protestacja"),
])
merge_or_add("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(646, 1733, "protestujący przeciw Janowi Fissierowi o słowa o załodze i królu Fryderyku", "Protestacja / Inkwizycja"),
    w(647, 1733, "pozwany w reprotestacji Jana Fissiera kotlarza", "Reprotestacja"),
])
merge_or_add("Jan", "Fissier", "Fissier?", "Kraśnik", "kotlarz", [
    w(646, 1733, "pozwany za mowy polityczne u Rochli i reprotestujący", "Protestacja / Reprotestacja"),
    w(647, 1733, "obducent ran głowy i ręki zadanych laską", "Reprotestacja"),
])
merge_or_add("Niewierna", "Rochla", "Rochla", "Kraśnik", "szynkarka żydowska", [
    w(646, 1733, "właścicielka szynku przy kwarcie piwa", "Protestacja"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński", "Kraśnik", "urzędnik miejski", [
    w(646, 1733, "wspomniany w sporze o zaciąg załogi miejskiej", "Protestacja"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "urzędnik miejski", [
    w(646, 1733, "wspomniany w sporze o zaciąg załogi miejskiej", "Protestacja"),
])
merge_or_add("Paweł", "Wilkoś", "Wilkoś", "Biłgoraj", "mieszczanin biłgorajski", [
    w(646, 1733, "świadek w inkwizycji Szymona Frankiewicza przeciw Kotlarzowi", "Inkwizycja"),
])
merge_or_add("Mikołaj", "Grymek", "Grymek", "Kraśnik", "mieszczanin", [
    w(646, 1733, "pozwany w reprotestacji Jana Fissiera kotlarza", "Reprotestacja"),
    w(647, 1733, "oskarżony o targanie za czuprynę w reprotestacji Fissiera", "Reprotestacja"),
])
merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(647, 1733, "aktor przeciw Jędrzejowi Jankowiczowi o ławkę u wody", "Dekret"),
])
merge_or_add("Kazimierz", "Adamski", "Adamski", "Kraśnik", "towarzysz kunsztu szewskiego", [
    w(648, 1734, "obducent ran pobity przez Pawła oraz pozwany o wybicie okien", "Obdukcja / Dekret"),
])
merge_or_add("(N)", "Paweł", "Paweł", "Kraśnik", "towarzysz szewski / szewczyk", [
    w(648, 1734, "sprawca pobicia Adamskiego i Kidackiego oraz pozwany o okna", "Obdukcja / Dekret"),
])
merge_or_add("Stanisław", "Kidacz", "Kidacki", "Kraśnik", "sławetny / podcechmistrz szewski", [
    w(648, 1734, "obducent ran ręki prawej", "Obdukcja"),
    w(650, 1734, "podcechmistrz szewski otrzymujący 2 grzywny w dekrecie z Okuniem", "Dekret"),
])
merge_or_add("Józef", "Chaimowicz", "Józef Chaimowicz", "Kraśnik", "mieszkaniec żydowski", [
    w(648, 1734, "aktor przeciw sześciu ludziom o wybicie okien w mróz", "Dekret"),
    w(649, 1734, "wygrany na 6 zł na naprawę okien", "Dekret"),
])
merge_or_add("Rocha", "Jakubowiczowa", "Rocha Jakubowiczowa", "Kraśnik", "mieszkanka żydowska", [
    w(648, 1734, "współaktorka o wybicie okien w mróz", "Dekret"),
])
merge_or_add("Antoni", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(648, 1734, "pozwany przez Józefa Chaimowicza o wybicie okien", "Dekret"),
])
merge_or_add("Wojciech", "Boguciński", "Boguciński?", "Kraśnik", "parobek", [
    w(648, 1734, "pozwany przez Józefa Chaimowicza o wybicie okien", "Dekret"),
])
merge_or_add("Tomasz", "Dziewiński", "Dziewiński?", "Kraśnik", "mieszczanin", [
    w(648, 1734, "pozwany przez Józefa Chaimowicza o wybicie okien", "Dekret"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek", "Kraśnik", "burmistrz", [
    w(649, 1734, "burmistrz przy rozliczeniu cechu szewskiego", "Manifestacja"),
])
merge_or_add("Józef", "Latosiewicz", "Latosiewicz", "Kraśnik", "ławnik", [
    w(649, 1734, "ławnik przy rozliczeniu cechu szewskiego", "Manifestacja"),
])
merge_or_add("Jan", "Morel", "Morel", "Kraśnik", "były cechmistrz i ławnik", [
    w(649, 1734, "były cechmistrz przy rozliczeniu cechu szewskiego", "Manifestacja"),
])
merge_or_add("Adam", "Posoniak", "Posoniak", "Kraśnik", "mieszczanin", [
    w(649, 1734, "wspomniany przy pieniądzach od skór (1 zł 20 gr)", "Manifestacja"),
])

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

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
    if int(rec["nr_skanu"]) < 626:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part26.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part26.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part26.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 26: {total_tokens}/{total_tokens} (100%).")
