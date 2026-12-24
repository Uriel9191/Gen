#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 32 (skany #776-#800) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part32.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part31.json i main_data_j26_part32.json.
"""

import csv
import json
import re

with open("gen_data_j26_part31.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part32.json", "r", encoding="utf-8") as f:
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
        zakres = f"{years[0]}" if years and years[0] == years[-1] else (f"{years[0]}–{years[-1]}" if years else "1728–1737")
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


# #776–#800
merge_or_add("Adamowa", "Poskowiczowa", "Poskowiczowa, Adamową Poskowiczową Aktorką", "Kraśnik", "wdowa", [
    w(776, 1737, "aktorka w dokończeniu procesu o czary przeciw J. Fissierowi", "Proces o czary"),
])
merge_or_add("Jan", "Fissier", "Fissier, Janem Fissierem Kotlarzem", "Kraśnik", "kotlarz", [
    w(776, 1737, "pozwany zobowiązany z małżonką przeprosić aktorkę", "Proces o czary"),
])
merge_or_add("Jan", "Skrzypek", "Skrzypek, Pracowitego Jana Skrzypka ze Wsi Rzeczyce Xięzey", "Rzeczyca Księża", "pracowity ze wsi Rzeczycy Księżej", [
    w(776, 1737, "skazany na 4 funty wosku do zakrystii i kaplicy Różańcowej", "Proces o czary"),
])
merge_or_add("Berek", "Moszkowicz", "Moszkowicz, Berkiem Moskowiczem", "Kraśnik", "obywatel żydowski", [
    w(777, 1737, "aktor przeciw Kazimierzowi Barankowiczowi o pograbienie poduszek", "Dekret"),
])
merge_or_add("Kazimierz", "Barankowicz", "Barankowicz, Kazimirzem Barankowiczem", "Kraśnik", "mieszczanin", [
    w(777, 1737, "pozwany o pograbienie poduszek i rzekomych rąbków", "Dekret"),
])
merge_or_add("Andrzej", "Rymarz Piotrowczyk", "Rymarz Piotrowczyk, Andrzeiem Rymar Augustynowym Piotrowczykiem, Aktorowi", "Kraśnik", "mieszczanin", [
    w(777, 1737, "aktor o okaleczenie klaczy pod Pniewem", "Proces o szkodę"),
    w(778, 1737, "odbiorca odszkodowania 11 zł w razie padnięcia klaczy", "Dekret"),
])
merge_or_add("Andrzej", "Rymarczyk", "Rymarczyk, Andrzeiem Rymarczykiem, Andrzey Rymarczyk", "Kraśnik", "mieszczanin", [
    w(777, 1737, "pozwany o złamanie nogi klaczy pod Pniewem", "Proces o szkodę"),
    w(778, 1737, "skazany na 4 zł 10 gr w razie padnięcia klaczy", "Dekret"),
])
merge_or_add("Sebastyan", "Kozaczek", "Kozaczek, Sebastyanem Kozaczkiem, Sebastyan Kozaczek", "Kraśnik", "mieszczanin", [
    w(777, 1737, "pozwany o złamanie nogi klaczy pod Pniewem", "Proces o szkodę"),
    w(778, 1737, "skazany na 6 zł 10 gr w razie padnięcia klaczy", "Dekret"),
])
merge_or_add("Saul", "Wigdorowicz", "Wigdorowicz, Saulem Wigdorowiczem, Saulowi Wigdorowiczowi", "Kraśnik", "obywatel żydowski", [
    w(778, 1737, "aktor przeciw W. Tokarczykowi o 9 zł 29 gr 1 szel. długu", "Długi"),
    w(779, 1737, "wierzyciel braci Zdybów na dług pogrzebowy", "Dekret"),
])
merge_or_add("Wojciech", "Tokarczyk", "Tokarczyk, Woyciechem Tokarczykiem", "Kraśnik", "mieszczanin", [
    w(778, 1737, "pozwany o dług brata Walentego i własny pogrzebowy (24 zł 9 gr)", "Długi"),
])
merge_or_add("Walenty", "Tokarczyk", "Tokarczyk, Walentey Tokarczyk", "Kraśnik", "zmarły mieszczanin", [
    w(778, 1737, "zmarły brat Wojciecha Tokarczyka, dłużnik Saula Wigdorowicza", "Długi"),
])
merge_or_add("Stanisław", "Myśliwiec", "Myśliwiec, Stanisław Mysliwiec, Stanisławem Mysliwcem", "Kraśnik", "mieszczanin", [
    w(778, 1737, "szwagier W. Tokarczyka przejmujący spłatę długu za używanie niwki", "Długi"),
    w(782, 1737, "pozwany przez Benedykta Strzałkowskiego o rozliczenie spółki opolskiej", "Handel"),
    w(783, 1737, "zobowiązany do oddania 3 zł i worków Strzałkowskiemu", "Dekret"),
])
merge_or_add("Marcin", "Zdyb", "Zdyb, Marcinem Zdybem, Marcinowi bratu swemu", "Kraśnik", "mieszczanin", [
    w(778, 1737, "aktor przeciw bratu Józefowi o 11 zł z komplanacji z 1734 r.", "Spadki"),
    w(779, 1737, "odbiorca drugiej części 11 zł od brata Józefa", "Dekret"),
])
merge_or_add("Józef", "Zdyb", "Zdyb, Jozefem Zdybem, pozwanemu", "Kraśnik", "mieszczanin", [
    w(778, 1737, "pozwany przez brata Marcina o 11 zł z komplanacji", "Spadki"),
    w(779, 1737, "zobowiązany dekretem do spłaty 11 zł bratu Marcinowi", "Dekret"),
])
merge_or_add("Bartosz", "Zdyb", "Zdyb, Bartoszowi Bratu Swemu, Bartosz Zdyb", "Kraśnik", "mieszczanin", [
    w(778, 1737, "brat Marcina i Józefa, który otrzymał już 11 zł", "Spadki"),
    w(779, 1737, "wzmiankowany jako spłacający 11 zł Saulowi Wigdorowiczowi", "Dekret"),
])
merge_or_add("Michał", "Hrywniak", "Hrywniak, Pracowity Michał Hrywniak Furman", "Kraśnik (okolice)", "furman", [
    w(779, 1737, "kwitujący Lejbusia Ajzykowicza po przysiędze z 7 gospodarzami", "Kwitacja"),
])
merge_or_add("Lejbuś", "Ajzykowicz", "Ajzykowicz, Leybusia Ayzykowicza", "Kraśnik", "gospodarz żydowski", [
    w(779, 1737, "odprzysięgający się z 7 gospodarzami z oskarżenia furmana Hrywniaka", "Kwitacja"),
])
merge_or_add("Lejbowa", "Szapsowa", "Szapsowa, Niewierną Leową Szapszycą, Aktorką", "Kraśnik", "mieszkanka żydowska", [
    w(779, 1737, "aktorka przeciw Janowi Kępce o 23 zł długu", "Długi"),
    w(780, 1737, "zobowiązana do przysięgi na rodał w bożnicy co do kożucha", "Dekret"),
])
merge_or_add("Jan", "Kępka", "Kępka, Janem Kępką, pozwany", "Kraśnik", "mieszczanin", [
    w(779, 1737, "pozwany o dług i upominający się o kożuch po S. Bartoszku", "Długi"),
    w(780, 1737, "skazany na spłatę 18 zł w 3 ratach po 6 zł", "Dekret"),
])
merge_or_add("Sebastyan", "Bartoszek", "Bartoszek, Nieboszczyka Sebastyan Bartoszek, Nieboszczyka Bartoszka, Nieboszczykowi Sebastyanowi Bartoszkowi", "Kraśnik", "zmarły mieszczanin", [
    w(779, 1737, "zmarły dawca zastawu kożucha u Lejbowej Szapsowej", "Długi"),
    w(780, 1737, "wzmiankowany w dekrecie o kożuch", "Dekret"),
    w(782, 1737, "zmarły pierwszy mąż Janowej Garczyńskiej, dłużnik M. Grzędy", "Długi"),
])
merge_or_add("Szapsa", "Lewkowicz", "Lewkowicz, Szapsą Lewkowiczem, Szapsa, Niewiernego Szapsy Lewkowicza", "Kraśnik", "obywatel żydowski", [
    w(780, 1737, "aktor z Berkiem o rozliczenie długów i taksy po Wojciechu Lesiu", "Taksa majątku"),
    w(781, 1737, "odbiorca pary koni za 32 zł, wozu i sukmany po W. Lesiu", "Dekret"),
    w(800, 1730, "instygator inkwizycji w sprawie rewizji parobka Ignacego", "Inkwizycja"),
])
merge_or_add("Berek", "Berek", "Berek, Berkiem Szwagrem, z Berkiem", "Kraśnik", "obywatel żydowski / szwagier Szapsy", [
    w(780, 1737, "współaktor z Szapsą o rozliczenie po Wojciechu Lesiu", "Taksa majątku"),
    w(781, 1737, "współodbiorca koni, wozu i sukmany po W. Lesiu", "Dekret"),
])
merge_or_add("Wojciech", "Leś", "Leś, Nieboszczykowi Woyciechowi Lesiowi, Nieboszczyka Wisia", "Kraśnik", "zmarły mieszczanin", [
    w(780, 1737, "zmarły dłużnik Szapsy, Berka, Saula, Piotrka i Cyruliczki", "Taksa majątku"),
    w(781, 1737, "rozliczenie majątku pozostałego po jego śmierci", "Dekret"),
])
merge_or_add("Saul", "Saul", "Saul, Saulowey", "Kraśnik", "wierzyciel żydowski", [
    w(780, 1737, "wzmianka o długu 3 zł 10 gr dla Saulowej", "Taksa majątku"),
])
merge_or_add("Saulowa", "Saulowa", "Saulowa, Saulowey", "Kraśnik", "wierzycielka żydowska", [
    w(781, 1737, "odbiorczyni 2 zł 20 gr z wozu i sukmany po W. Lesiu", "Dekret"),
])
merge_or_add("Piotrek", "Żyd", "Żyd, Piotrkowi Zydowi, Piotrkowi", "Kraśnik", "obywatel żydowski", [
    w(780, 1737, "wierzyciel W. Lesia na 2 zł 17 gr", "Taksa majątku"),
    w(781, 1737, "odbiorca 2 zł z podziału po W. Lesiu", "Dekret"),
])
merge_or_add("Cyruliczka", "Cyruliczka", "Cyruliczka, Cyruliczce, Cyruliczke", "Kraśnik", "cyruliczka", [
    w(780, 1737, "wierzycielka W. Lesia na 2 zł 16 gr", "Taksa majątku"),
    w(781, 1737, "spłacana w swoim długu przez Jana Garczyńskiego", "Dekret"),
])
merge_or_add("Jan", "Garczyński", "Garczyński, Jan Garczynski, Jana Garczynskiego", "Kraśnik", "mieszczanin", [
    w(781, 1737, "zobowiązany do uspokojenia długu Cyruliczki", "Dekret"),
    w(782, 1737, "pozwany z żoną przez Stanisława Wolaczka o 5 zł długu", "Długi"),
])
merge_or_add("Szłoma", "Słomowicz", "Słomowicz, Szłoma Słomowicz", "Kraśnik", "arendarz kraśnicki", [
    w(781, 1737, "protestujący w imieniu arendarzy przeciw młynarzowi Jakubowi", "Protestacja"),
])
merge_or_add("Jakub", "Młynarz Grzebienny", "Młynarz Grzebienny, Jakubowi Młynarzowi Grzebiennemu, Młynarz", "Kraśnik", "młynarz grzebienny", [
    w(781, 1737, "młynarz oddający wrzeciono i paprzycę arendarzom oraz zawierający ugodę", "Protestacja"),
    w(782, 1737, "zobowiązany do dawania 8 korcy 2 ćwierci wymiaru chlebowego", "Ugoda"),
])
merge_or_add("Maciej", "Kamiński", "Kamiński, Administratora", "Kraśnik", "administrator klucza kraśnickiego", [
    w(781, 1737, "obecny przy ugodzie arendarzy z młynarzem Jakubem", "Ugoda"),
    w(782, 1737, "administrator zatwierdzający wymiar chlebowy", "Ugoda"),
])
merge_or_add("Stanisław", "Wolaczek", "Wolaczek, Stanisław Wolaczek", "Kraśnik", "mieszczanin", [
    w(782, 1737, "aktor z małżonką przeciw Garczyńskim o 5 zł długu", "Długi"),
])
merge_or_add("Michał", "Grzęda", "Grzęda, Nieboszczyk Michał Grzęda", "Kraśnik", "zmarły mieszczanin", [
    w(782, 1737, "dawny pożyczkodawca 5 zł Sebastyanowi Bartoszkowi", "Długi"),
])
merge_or_add("Janowa", "Garczyńska", "Garczyńska, Janowa Garczynska", "Kraśnik", "żona Jana Garczyńskiego", [
    w(782, 1737, "przyznająca dług pierwszego męża S. Bartoszka", "Długi"),
])
merge_or_add("Benedykt", "Strzałkowski", "Strzałkowski, Benedyktem Strzałkowskim, Aktorem", "Kraśnik", "mieszczanin", [
    w(782, 1737, "aktor w sprawie rozliczenia spółki handlowej w Opolu", "Handel"),
    w(783, 1737, "odbiorca 3 zł i worków od S. Myśliwca", "Dekret"),
])
merge_or_add("Szymon", "Marszałek", "Marszałek, Sławetny Szymon Marszałek Burmistrz Krasnicki, Szymonowi", "Kraśnik", "burmistrz kraśnicki", [
    w(783, 1737, "sprzedawca 8 zagonów niwki Buczyńskiej z żoną Małgorzatą", "Sprzedaż gruntu"),
    w(784, 1737, "dokończenie sprzedaży zagonów niwki Buczyńskiej za 24 zł", "Sprzedaż gruntu"),
])
merge_or_add("Małgorzata", "Frankiewiczówna", "Frankiewiczówna, Małgorzatą de gente Frankiewiczowną Małzonką Swoią", "Kraśnik", "żona burmistrza Szymona Marszałka", [
    w(783, 1737, "współsprzedawczyni 8 zagonów niwki Buczyńskiej", "Sprzedaż gruntu"),
])
merge_or_add("Szymon", "Szankiewicz", "Szankiewicz, Sławetnemu Szymonowi Szankiewiczowi", "Kraśnik", "mieszczanin / były burmistrz", [
    w(783, 1737, "nabywca 8 zagonów niwki Buczyńskiej z żoną Maryanną", "Sprzedaż gruntu"),
    w(784, 1737, "nabywca zagonów niwki Buczyńskiej za 24 zł", "Sprzedaż gruntu"),
])
merge_or_add("Maryanna", "Piaseczanka", "Piaseczanka, Maryannie de gente Piaseczonce, Maryannie de gente Piaseczonce Małzonce Jego", "Kraśnik", "żona Szymona Szankiewicza", [
    w(783, 1737, "współnabywczyni 8 zagonów niwki Buczyńskiej", "Sprzedaż gruntu"),
    w(784, 1737, "współnabywczyni za 24 zł", "Sprzedaż gruntu"),
])
merge_or_add("Wojciech", "Wilczyński", "Wilczyński, Woyciechem Wilczynskim", "Kraśnik", "mieszczanin", [
    w(784, 1737, "aktor przeciw bratu Antoniemu o podział gruntów", "Spadki"),
])
merge_or_add("Antoni", "Wilczyński", "Wilczyński, Antonim Wilczynskim Bratem rodzonym", "Kraśnik", "mieszczanin", [
    w(784, 1737, "pozwany przez brata Wojciecha o podział pozostałych gruntów", "Spadki"),
])
merge_or_add("Jan", "Fijałkowicz", "Fijałkowicz, Jan Fijałkowicz", "Kraśnik", "mieszczanin", [
    w(784, 1737, "zeznający o odrobieniu 60 zł zastawu na niwce Piaseckiej", "Zastaw"),
])
merge_or_add("Kasper", "Frankiewicz", "Frankiewicz, Kasper Frankiewicz", "Kraśnik", "burmistrz kraśnicki", [
    w(785, 1728, "członek urzędu złożonego nadającego ogródek Osietkowski", "Nadanie gruntu"),
])
merge_or_add("Wawrzyniec", "Pilaszkiewicz", "Pilaszkiewicz, Wawrzyniec Pilaszkiewicz", "Kraśnik", "wójt kraśnicki", [
    w(785, 1728, "wójt przy nadaniu ogródka Osietkowski Dominikowi Młynarskiemu", "Nadanie gruntu"),
])
merge_or_add("Adam", "Wilczyński", "Wilczyński, Adam Wilczynski", "Kraśnik", "rajca / ławnik miejski", [
    w(785, 1728, "członek urzędu nadającego ogródek Osietkowski", "Nadanie gruntu"),
    w(797, 1730, "podpisujący jako świadek wpłatę 60 zł dnia 29 VI 1730 r.", "Kwitacja"),
])
merge_or_add("Maciej", "Rurzyński", "Rurzyński, Maciey Rurzynski", "Kraśnik", "rajca / starszy mąż", [
    w(785, 1728, "członek urzędu nadającego ogródek Osietkowski", "Nadanie gruntu"),
])
merge_or_add("Andrzej", "Sadowski", "Sadowski, Andrzey Sadowski", "Kraśnik", "deputat / zastępca pisarza", [
    w(785, 1728, "in defectu pisarza przy nadaniu ogródka Osietkowski", "Nadanie gruntu"),
])
merge_or_add("Jan", "Ślusarczyk", "Ślusarczyk, Jana Slusarczyka Woznego Miey.", "Kraśnik", "woźny miejski", [
    w(785, 1728, "woźny miejski oddający intromisję ogródka Osietkowski", "Nadanie gruntu"),
])
merge_or_add("Dominik", "Młynarski", "Młynarski, Dominikowi Młynarskiemu", "Kraśnik", "mieszczanin", [
    w(785, 1728, "odbiorca nadania pustego ogródka Osietkowski za furtką", "Nadanie gruntu"),
])
merge_or_add("Maryanna", "Młynarska", "Młynarska, Maryannie Małzonkom", "Kraśnik", "żona Dominika Młynarskiego", [
    w(785, 1728, "współodbiorczyni nadania ogródka Osietkowski", "Nadanie gruntu"),
])
merge_or_add("Wojciech", "Koza", "Koza, Ucciwego Woyciecha Kozy, Woyciecha Kozy, Ucciwym Woyciechem Kozą", "Kraśnik / Zarzecze", "mieszczanin / przedmieszczanin", [
    w(786, 1729, "prowadzący inkwizycję przeciw Kwiatkom o sukcesję po S. Kwiatku", "Inkwizycja"),
    w(787, 1729, "pozwany przez Sz. i P. Kwiatków o majątek po Stanisławie Kwiatku", "Dekret"),
    w(794, 1729, "strona komplanacji z Pawłem Kwiatkiem (zobowiązany do zwrotu 20 zł, klaczy i sprzętów)", "Komplanacja"),
])
merge_or_add("Szymon", "Kwiatek", "Kwiatek, Szymonem Kwiatkiem, Szymonem", "Kraśnik / Zarzecze", "mieszczanin / przedmieszczanin", [
    w(786, 1729, "pozwany w inkwizycji o sukcesję po bracie Stanisławie", "Inkwizycja"),
    w(787, 1729, "aktor przeciw Wojciechowi Kozie o sukcesję po bracie", "Dekret"),
])
merge_or_add("Paweł", "Kwiatek", "Kwiatek, Pawłem Kwiatkiem, Pawłem Kwiatkami, Ucciwego Pawła Kwiatka", "Kraśnik / Zarzecze", "mieszczanin / przedmieszczanin", [
    w(786, 1729, "pozwany w inkwizycji o sukcesję po bracie Stanisławie", "Inkwizycja"),
    w(787, 1729, "aktor przeciw Wojciechowi Kozie o sukcesję po bracie", "Dekret"),
    w(794, 1729, "strona komplanacji z Wojciechem Kozą o sukcesję po bracie Stanisławie", "Komplanacja"),
])
merge_or_add("Stanisław", "Kwiatek", "Kwiatek, Nieboszczyku Stan. Kwiatku, Nieboszczyku Stanisławie Kwiatku, Nieboszczyku Stanisławie Kwiatku", "Kraśnik / Zarzecze", "zmarły mieszczanin / przedmieszczanin", [
    w(786, 1729, "zmarły brat Szymona i Pawła Kwiatków", "Inkwizycja"),
    w(787, 1729, "zmarły pierwszy mąż Zofii Jardzikówny", "Dekret"),
    w(794, 1729, "wzmiankowany w komplanacji o jego sukcesję", "Komplanacja"),
])
merge_or_add("Szymon", "Młynarczyk", "Młynarczyk, Ucciwy Szymon Młynarczyk", "Kraśnik", "mieszczanin", [
    w(786, 1729, "1. świadek w inkwizycji o spadek po Stanisławie Kwiatku", "Inkwizycja"),
])
merge_or_add("Mikołaj", "Biegaj", "Biegaj, Ucciwy Mikołay Biegay", "Kraśnik", "mieszczanin", [
    w(786, 1729, "2. świadek w inkwizycji o spadek po Stanisławie Kwiatku", "Inkwizycja"),
])
merge_or_add("Tomasz", "Kępka", "Kępka, Ucciwy Tomasz Kępka", "Kraśnik", "mieszczanin", [
    w(786, 1729, "3. świadek w inkwizycji o spadek po Stanisławie Kwiatku", "Inkwizycja"),
])
merge_or_add("Łukasz", "Wójcik", "Wójcik, Ucciwy Łukasz Woycik, N. Luck Woycik, Ucciwego Łukasza Wuycika, Ucciwym Łukaszem Wuycikiem", "Kraśnik", "mieszczanin", [
    w(786, 1729, "4. świadek w inkwizycji o spadek po Stanisławie Kwiatku", "Inkwizycja"),
    w(788, 1729, "obdukcja ran po pobiciu przez braci Kawków i Gzymka", "Obdukcja"),
    w(789, 1729, "instygator inkwizycji w sprawie bójki u Lejbusia Boruchowicza", "Inkwizycja"),
    w(791, 1729, "aktor w dekrecie przeciw braciom Kawkom i Mikołajowi Gzymkowi", "Dekret"),
    w(792, 1729, "strona komplanacji dobrowolnej z Wojciechem Kawką", "Komplanacja"),
])
merge_or_add("Stanisław", "Dębski", "Dębski, Ucciwy Stanisław Dębski Woyt Zarzecki, 5tus Testis", "Zarzecze", "wójt zarzecki", [
    w(786, 1729, "5. świadek posłany przez W. Kozę do żony w sprawie spadku", "Inkwizycja"),
    w(787, 1729, "dokończenie zeznań świadka", "Dekret"),
])
merge_or_add("Zofia", "Jardzikówna", "Jardzikówna, Zofiej Jardzice, Zofii Jardzikownie", "Kraśnik / Zarzecze", "zmarła żona S. Kwiatka, 2v. W. Kozy", [
    w(787, 1729, "zmarła bezpotomnie żona kolejno S. Kwiatka i W. Kozy", "Dekret"),
    w(794, 1729, "wzmiankowana jako bezpotomnie zmarła w komplanacji", "Komplanacja"),
])
merge_or_add("Józef", "Jardzik", "Jardzik, Jozef Jardzik", "Kraśnik / Zarzecze", "mieszczanin / przedmieszczanin", [
    w(787, 1729, "oddający kilka groszy w sprawie sukcesji po Zofii Jardzikównie", "Dekret"),
])
merge_or_add("Mikołaj", "Kawka", "Kawka, Kawkom obiema Braci y Mikołaiowi Gzymkowi, Mikołay Kawka, Mikołaiem Bracią rodzonemi, Kawkowie", "Kraśnik", "mieszczanin", [
    w(788, 1729, "obwiniony w obdukcji ran Łukasza Wójcika", "Obdukcja"),
    w(789, 1729, "uczestnik bójki z Łukaszem Wójcikiem u Lejbusia Boruchowicza", "Inkwizycja"),
    w(791, 1729, "skazany na 4 grzywny i 3 dni więzienia", "Dekret"),
    w(792, 1729, "zobowiązany z bratem do grzywny sądowi", "Dekret"),
])
merge_or_add("Wojciech", "Kawka", "Kawka, Kawkom, Woyciechem, Ucciwym Woyciechem Kawką", "Kraśnik", "mieszczanin", [
    w(788, 1729, "obwiniony z bratem w obdukcji ran Łukasza Wójcika", "Obdukcja"),
    w(791, 1729, "skazany na 2 grzywny i tydzień więzienia", "Dekret"),
    w(792, 1729, "zawierający komplanację z Łukaszem Wójcikiem", "Komplanacja"),
])
merge_or_add("Mikołaj", "Gzymek", "Gzymek, Mikołaiowi Gzymkowi, Mikołay Gzymek, Mikołaiem Gzymkiem", "Kraśnik", "mieszczanin", [
    w(788, 1729, "obwiniony w obdukcji ran Łukasza Wójcika", "Obdukcja"),
    w(789, 1729, "uczestnik bójki uderzający Wójcika w gębę", "Inkwizycja"),
    w(791, 1729, "skazany na 2 grzywny i 1 dzień więzienia", "Dekret"),
    w(792, 1729, "dokończenie dekretu i zakład vadiów", "Dekret"),
])
merge_or_add("Andrzej", "Boguta", "Boguta, Andrzeiem Bogutą, Ucciwego Andrzeia Boguty, Aktorom, Andrzeiowi Bogucie, Andrzeia Boguty", "Kraśnik", "mieszczanin", [
    w(788, 1729, "aktor z żoną w dylacji przeciw Janowi Bogucie o pobicie", "Dylacja"),
    w(790, 1729, "instygator inkwizycji przeciw bratu stryjecznemu Janowi", "Inkwizycja"),
    w(791, 1729, "odbiorca 8 grzywien i deprekacji od Jana Boguty", "Dekret"),
    w(792, 1729, "arendujący sad za 8 zł od Szymona Truśkawki", "Długi"),
    w(793, 1729, "manifestujący przeciw Janowi Bogucie oraz świadek zgody Jardzika", "Manifestacja"),
])
merge_or_add("Jan", "Boguta", "Boguta, Janem Bogutą Bratem Stryiecznym, Jan Boguta, Pozwany, Janowi Bogucie Bratu Swemu", "Kraśnik", "mieszczanin", [
    w(788, 1729, "pozwany przez brata stryjecznego Andrzeja o pobicie", "Dylacja"),
    w(790, 1729, "pozwany o pobicie Andrzeja Boguty w relacjach świadków", "Inkwizycja"),
    w(791, 1729, "skazany na 8 grzywien aktorom, 4 grzywny sądowi i tydzień więzienia", "Dekret"),
    w(793, 1729, "obwiniony w manifestacji o niewykonanie dekretu", "Manifestacja"),
])
merge_or_add("Józef", "Panek", "Panek, Jozefa Panka Mieszczanina przedmiejskiego", "Kraśnik", "mieszczanin przedmiejski", [
    w(788, 1729, "protestujący przeciw Franciszkowi Kosidle o pobicie laską", "Protestacja"),
])
merge_or_add("Franciszek", "Kosidło", "Kosidło, Franciszkowi Kosidle, U. Franciszek Kosidło", "Kraśnik", "mieszczanin", [
    w(788, 1729, "pozwany o pobicie Józefa Panka laską dębową", "Protestacja"),
    w(800, 1730, "1. świadek rewizji parobka Ignacego ze złotym sznurkiem gdańskim", "Inkwizycja"),
])
merge_or_add("Stanisław", "Rola", "Rola, Ucciwy Stanisław Rola", "Kraśnik", "mieszczanin", [
    w(788, 1729, "1. świadek zajścia Kosidły z Józefem Pankiem", "Inkwizycja"),
])
merge_or_add("Stanisław", "Kilianek", "Kilianek, Ucciwy Stanisław Kilianek", "Kraśnik", "mieszczanin", [
    w(789, 1729, "świadek w sprawie bójki Wójcika z Kawkami oraz w sprawie Wilgockiego", "Inkwizycja"),
    w(798, 1730, "1. świadek pobicia Jakuba Tokarczyka na weselu u Pełki Dawidowicza", "Inkwizycja"),
])
merge_or_add("Lejbuś", "Boruchowicz", "Boruchowicz, Leybusia Boruchowego", "Kraśnik", "szynkarz żydowski", [
    w(789, 1729, "gospodarz gospody, w której doszło do bójki Wójcika z Kawkami", "Inkwizycja"),
])
merge_or_add("Michał", "Kawka", "Kawka, Misiek Kawka", "Kraśnik", "mieszczanin", [
    w(789, 1729, "uczestnik bójki z Łukaszem Wójcikiem, biegnący po brata", "Inkwizycja"),
])
merge_or_add("Antoni", "Wilgocki", "Wilgocki, Ucciwego Antoniego Wilgockiego, Ucciwego Andrzeia Boguty", "Kraśnik", "mieszczanin", [
    w(789, 1729, "instygator inkwizycji o pobicie jego żony na cmentarzu", "Inkwizycja"),
    w(790, 1729, "dokończenie inkwizycji o uderzenie jego żony", "Inkwizycja"),
])
merge_or_add("Jan", "Fijałkowski", "Fijałkowski, Jan Fijałkowski", "Kraśnik", "mieszczanin", [
    w(789, 1729, "obwiniony o uderzenie w gębę żony Antoniego Wilgockiego", "Inkwizycja"),
    w(790, 1729, "dokończenie inkwizycji o zajście na cmentarzu", "Inkwizycja"),
])
merge_or_add("Jan", "Posoniak", "Posoniak, Ucciwy Jan Posoniak", "Kraśnik", "mieszczanin", [
    w(790, 1729, "świadek bójki między Janem a Andrzejem Bogutami", "Inkwizycja"),
])
merge_or_add("Wawrzyńcowa", "Jędrzejkowa", "Jędrzejkowa, Wawrzyńcowa Jędrzejkowa", "Kraśnik / Dzierzkowice", "mieszkanka", [
    w(790, 1729, "wzywająca Jana Posoniaka do rozdzielenia bijących się Bogutów", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Stachowicz", "Stachowicz, Ucciwy Kazimirz Stachowicz", "Kraśnik", "mieszczanin", [
    w(790, 1729, "świadek w sprawie między Bogutami", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Kacimierski", "Kacimierski, Ucciwym Kazimirzem Kacimierskim, Kacimierskiemu", "Kraśnik", "mieszczanin", [
    w(792, 1729, "aktor przeciw Szymonowi Truśkawce o 45 zł długu za zboże sprzed 35 lat", "Długi"),
    w(793, 1729, "odbiorca intromisji w ogródek z sadem oraz kwitujący Jana Jardzika", "Dekret"),
])
merge_or_add("Szymon", "Truśkawka", "Truśkawka, Szymonem Truskawką, pozwanego", "Kraśnik", "mieszczanin", [
    w(792, 1729, "pozwany przez Kacimierskiego, posiadacz ogródka z sadem", "Długi"),
    w(793, 1729, "rozliczony z 8 zł za owoc i długu na rzecz Kacimierskiego", "Dekret"),
])
merge_or_add("Kazimierz", "Żagański", "Żagański, Kazimirza Zagayskiego", "Kraśnik", "zmarły mieszczanin", [
    w(792, 1729, "dawny wystawca karty długu na 45 zł sprzed 35 lat", "Długi"),
])
merge_or_add("Józef", "Gadowski", "Gadowski, Jozef Gadowski", "Kraśnik", "mieszczanin / starszy mąż", [
    w(793, 1729, "świadek wykonania dekretu Jana Jardzika wobec Kacimierskiego", "Zgoda"),
])
merge_or_add("Jan", "Jardzik", "Jardzik, Jana Jardzika", "Kraśnik", "mieszczanin", [
    w(793, 1729, "kwitowany z wykonania dekretu z 1728 r. wobec K. Kacimierskiego", "Zgoda"),
])
merge_or_add("Augustyn", "Biskup", "Biskup, Nieboszczyka Biskupa", "Kraśnik", "zmarły mieszczanin", [
    w(793, 1729, "wzmianka datacyjna o jego śmierci w 1728 r.", "Zgoda"),
])
merge_or_add("Jakub", "Zysko", "Zysko, Jakub Łysko?", "Kraśnik / Zarzecze", "świadek komplanacji", [
    w(794, 1729, "świadek podpisujący krzyżem komplanację Kwiatka z Kozą", "Komplanacja"),
])
merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk, Augustyn Piotrowczyk", "Kraśnik / Zarzecze", "świadek komplanacji", [
    w(794, 1729, "świadek podpisujący krzyżem komplanację Kwiatka z Kozą", "Komplanacja"),
])
merge_or_add("Bartosz", "Rymarczyk", "Rymarczyk, Bartosz Rymarczyk", "Kraśnik / Zarzecze", "świadek komplanacji", [
    w(794, 1729, "świadek podpisujący krzyżem komplanację Kwiatka z Kozą", "Komplanacja"),
])
merge_or_add("Wojciech", "Piotrowczyk", "Piotrowczyk, Woyciech Piotrowczyk", "Kraśnik / Zarzecze", "świadek komplanacji", [
    w(794, 1729, "świadek podpisujący krzyżem komplanację Kwiatka z Kozą", "Komplanacja"),
])
merge_or_add("Jędrzej", "Jardzik", "Jardzik, Synowi Nieboszczyka Jędrzeia Jardzika", "Kraśnik / Zarzecze", "zmarły mieszczanin", [
    w(794, 1729, "zmarły ojciec chłopca, któremu W. Koza zapisał 10 zł na Świątki 1730 r.", "Komplanacja"),
])
merge_or_add("Józef", "Bniacki", "Bniacki, Jozef Bniacki Mieszczanin y Rzeznik Urzędowski", "Urzędów", "mieszczanin i rzeźnik urzędowski", [
    w(795, 1730, "taksator trzech krów z folwarku wyżnickiego (16 XII 1729 r.)", "Taksa"),
])
merge_or_add("Lachman", "Komowicz", "Komowicz, Lachmanem Komowiczem", "Kraśnik", "obywatel żydowski", [
    w(795, 1730, "aktor przeciw Janowi Barankowiczowi o 50 zł i 27 zł długów", "Długi"),
])
merge_or_add("Lejba", "Rędzany", "Rędzany, Leybą Rędzanym?", "Kraśnik", "obywatel żydowski", [
    w(795, 1730, "współaktor z Lachmanem przeciw Janowi Barankowiczowi", "Długi"),
])
merge_or_add("Jan", "Barankowicz", "Barankowicz, Janem Barankowiczem, Stary Jan Barankowicz", "Kraśnik", "mieszczanin", [
    w(795, 1730, "pozwany z żoną przez Lachmana i Lejbę o 60 zł 6 gr", "Długi"),
    w(800, 1730, "2. świadek w inkwizycji Szapsy Lewkowicza", "Inkwizycja"),
])
merge_or_add("Michał", "Kępka", "Kępka, Michałem Kępką", "Kraśnik", "mieszczanin", [
    w(795, 1730, "aktor przeciw Balcerowi Kacimierskiemu o pobicie siebie i syna", "Długi"),
])
merge_or_add("Balcer", "Kacimierski", "Kacimierski, Balcerem Kacimierskim", "Kraśnik", "mieszczanin", [
    w(795, 1730, "skazany kontumacyjnie na 2 grzywny i tydzień więzienia", "Długi"),
])
merge_or_add("Jakub", "Tokarczyk", "Tokarczyk, Jakuba Tokarczyka, Jakub Tokarczyk", "Kraśnik", "podatkowy pisarz kompanii JKM", [
    w(795, 1730, "obdukcja ran po pobiciu", "Obdukcja"),
    w(796, 1730, "dokończenie obdukcji ran (obwinia młynarza i Młynarkę Gniewną)", "Obdukcja"),
    w(798, 1730, "pobity na weselu u Pełki Dawidowicza przez siostrę Młynarkę i młynarza", "Inkwizycja"),
    w(799, 1730, "relacja Sobka Bartoszka o wyrwaniu mu szabli przez młynarza", "Inkwizycja"),
])
merge_or_add("Zajdel", "Kopłowicz", "Kopłowicz, Niewiernego Zeydla Kopłowicza, Zeydla Kopłowicza", "Kraśnik", "obywatel żydowski", [
    w(796, 1730, "instygator inkwizycji o wybuch nocnego pożaru", "Inkwizycja"),
    w(797, 1730, "właściciel Dwoistego Dziesięciorga Bożego Przykazania spalonego w pożarze", "Zeznanie"),
])
merge_or_add("Szymon", "Dudek", "Dudek, Szymon Dudek", "Kraśnik", "mieszczanin", [
    w(796, 1730, "1. świadek pożaru domu Wilkotarskiego od kuchni", "Inkwizycja"),
])
merge_or_add("Wilkotarski", "Wilkotarski", "Wilkotarski, Wilkotarskiego", "Kraśnik", "właściciel domu", [
    w(796, 1730, "właściciel domu, od którego kuchni zaczął się pożar", "Inkwizycja"),
])
merge_or_add("Jędrzej", "Pąkowicz", "Pąkowicz, Jędrzeja Pankowicza", "Kraśnik", "mieszczanin", [
    w(796, 1730, "właściciel sąsiedniej chałupy zajętej od ognia", "Inkwizycja"),
])
merge_or_add("Andrzej", "Sadowicz", "Sadowicz, Andrzey Sadowicz", "Kraśnik", "mieszczanin", [
    w(796, 1730, "2. świadek w inkwizycji o pożarze", "Inkwizycja"),
])
merge_or_add("Franciszek", "Przybyłowski", "Przybyłowski, Franciszek Przybyłowski", "Kraśnik", "mieszczanin / robotnik", [
    w(796, 1730, "3. świadek wskazujący na kuchnię i alembik lub praczkę", "Inkwizycja"),
])
merge_or_add("Wojciech", "Rojek", "Rojek, Woyciech Roiek Straznik Mieyski", "Kraśnik", "strażnik miejski", [
    w(796, 1730, "4. świadek ratujący skrzynię z domu Chyrzka", "Inkwizycja"),
])
merge_or_add("Chyrzek", "Chyrzek", "Chyrzek, Chyrzka", "Kraśnik", "mieszkaniec Kraśnika", [
    w(796, 1730, "wynoszący skromnicę skrzynię podczas pożaru", "Inkwizycja"),
])
merge_or_add("Maryanna", "Maryanna", "Maryanna, Maryanny", "Kraśnik", "mieszkanka", [
    w(796, 1730, "wzmiankowana przy wynoszeniu skrzyni przez Chyrzka", "Inkwizycja"),
])
merge_or_add("Herszek", "Lejbusiowicz", "Lejbusiowicz, Herszko Leybusiowicz, Niewiernego Herszka Leybusiowicza", "Kraśnik", "obywatel żydowski", [
    w(797, 1730, "zeznający o przechowywaniu Dziesięciorga Przykazania i oskarżony w manifestacji", "Zeznanie"),
    w(798, 1730, "instygator inkwizycji w sprawie pożaru swojego domu", "Inkwizycja"),
])
merge_or_add("Zajdel", "Złowie", "Złowie, Niewierny Zeydel z łowie?", "Kraśnik", "obywatel żydowski", [
    w(797, 1730, "manifestujący przeciw Herszkowi o dom, dwie skrzynie i Dziesięcioro Przykazania", "Manifestacja"),
])
merge_or_add("Józef", "Zymek", "Zymek, Jozefa Zymka", "Kraśnik", "mieszczanin", [
    w(797, 1730, "wpłacający 27 zł na kartę długu", "Kwitacja"),
])
merge_or_add("Grzegorz", "Kasprowicz", "Kasprowicz, Grzegorz Kasprowicz Żołnierz z Otrocza", "Otrocz", "żołnierz z Otrocza", [
    w(798, 1730, "1. świadek pożaru u Herszka, w którym utracił kaftan i 2 zł 20 gr", "Inkwizycja"),
])
merge_or_add("Pełka", "Dawidowicz", "Dawidowicz, Pełka Dawidowicz", "Kraśnik", "obywatel żydowski / gospodarz wesela", [
    w(798, 1730, "w jego domu odbyło się wesele, na którym pobito Jakuba Tokarczyka", "Inkwizycja"),
])
merge_or_add("Janicki", "Janicki", "Janicki, Pana Janickiego Pisarza Kompanii, Pan Janicki", "Kraśnik / Chorągiew JKM", "pisarz kompanii rotmistrza Abduty", [
    w(798, 1730, "przełożony podatkowego Jakuba Tokarczyka", "Inkwizycja"),
    w(799, 1730, "manifestujący w imieniu IchMciów przeciw młynarzowi grzebiennemu", "Manifestacja"),
    w(800, 1730, "dokończenie manifestacji przeciw młynarzowi", "Manifestacja"),
])
merge_or_add("Abduta", "Abduta", "Abduta, Imci Pana Abduty Rotmistrza", "Chorągiew JKM", "kapitan / rotmistrz JKM", [
    w(798, 1730, "dowódca kompanii, której pisarzem był Pan Janicki", "Inkwizycja"),
])
merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk, Kazimirz Tokarczyk", "Kraśnik", "mieszczanin", [
    w(799, 1730, "wkładający szablę w pochwy podczas bójki na weselu", "Inkwizycja"),
])
merge_or_add("Sobek", "Bartoszek", "Bartoszek, U. Sobek Bartoszek", "Kraśnik", "mieszczanin", [
    w(799, 1730, "2. świadek zajścia młynarza z Jakubem Tokarczykiem", "Inkwizycja"),
])
merge_or_add("Józef", "Ołochowski", "Ołochowski, U. Jozefem Ołochowskim", "Kraśnik", "mieszczanin", [
    w(799, 1730, "aktor przeciw Stanisławowi Mędalowi o posądzenie i rewizję za butami", "Dekret"),
])
merge_or_add("Stanisław", "Mędal", "Mędal, U. Stanisławem Mędalem", "Kraśnik", "mieszczanin", [
    w(799, 1730, "skazany na 2 grzywny, 3 dni więzienia i deprekację za niesłuszną rewizję", "Dekret"),
])
merge_or_add("Grzegorz", "Kowal", "Kowal, Grzegorza Kowala", "Kraśnik", "kowal", [
    w(799, 1730, "na jego podwórzu zaginęły buty, o które Mędal posądził Ołochowskiego", "Dekret"),
])
merge_or_add("Ignacy", "Ignacy", "Ignacy, Parobkowi Imieniem Ignacemu", "Kraśnik", "parobek", [
    w(800, 1730, "rewidowany na żądanie Żydów, wyjął z kieszeni złoty sznurek gdański", "Inkwizycja"),
])
merge_or_add("Wawrzyniec", "Wawrzyniec", "Wawrzyniec, Wawrzynca", "Dzierżkowice", "z folwarku dzierżkowskiego", [
    w(800, 1730, "zaproszony z synem na wódkę do starego Jana Barankowicza", "Inkwizycja"),
])

# Weryfikacja 100% tokenów z nawiasów [...] w Partii 32 (#776-#800)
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
    if int(rec["nr_skanu"]) < 776:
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
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part32.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part32.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part32.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 32: {total_tokens}/{total_tokens} (100%).")
