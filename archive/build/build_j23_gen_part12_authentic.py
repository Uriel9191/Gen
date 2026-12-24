import csv
import json

with open("gen_data_j23_part11.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1674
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
    ("[Żyd]", "Sender", "", "Kraśnik", "Świadek bójki u Żyda Zelda i wierzyciel M. Kowalika (1674–1675)", [
        w(276, 1674, "Sender Judeus Crasnicensis", "Świadek", "Bójka w domu Zelda"),
        w(293, 1675, "Sender Heliaszowic Judeus", "Powód", "5 złp długu M. Kowalika")
    ]),
    ("Wojciech", "Łasa", "", "Kraśnik", "Młynarz kraśnicki, uczestnik spraw o bójkę i drzewo (1674–1675)", [
        w(276, 1674, "Albertus Łasa", "Strona", "Inkwizycja bójki u Zelda"),
        w(286, 1674, "Wojciech Łasa Młynarz", "Pozwany", "Protestacja Sz. Właczkowicza"),
        w(292, 1675, "Albertus Łasa", "Pozwany", "Drzewo na płoty")
    ]),
    ("Wigdorowicz", "(bednarz)", "", "Kraśnik", "Bednarz, uczestnik bójki z młynarzem w domu Zelda (1674)", [
        w(276, 1674, "Wigdorowicz Bednarz", "Uczestnik bójki", "Bójka w domu Zelda"),
        w(277, 1674, "Bednarz", "Uczestnik bójki", "Zeznanie Marka Chai")
    ]),
    ("Włachowa", "(żona)", "[Wachowa?]", "Kraśnik", "Uczestniczka bójki w domu Zelda (1674)", [
        w(276, 1674, "Włachowa [lub Wachowa?]", "Uczestniczka bójki", "Bójka w domu Zelda")
    ]),
    ("Wojciech", "Koropach", "[Konopka?]", "Kraśnik", "Świadek bójki w domu Łukaszowej u Żyda Zelda (1674)", [
        w(276, 1674, "Albertus Koropach [lub Konopka?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Zeldo", "Żyd", "", "Kraśnik", "Mieszkaniec domu Łukaszowej, w którym doszło do bójki (1674)", [
        w(276, 1674, "Żyd Zeldo", "Gospodarz (tło)", "Dom Łukaszowej")
    ]),
    ("Marek", "Chaim Żyd", "", "Kraśnik", "Świadek bójki bednarza z młynarzem (1674)", [
        w(277, 1674, "Marek Chaia Judeus", "Świadek", "Bójka u Zelda")
    ]),
    ("Sobowa", "(wdowa)", "[Sobkowa?]", "Kraśnik", "Wdowa pozwana przez Prowizorów Szpitala Ubogich o 6 złp wyderkafu (1674)", [
        w(277, 1674, "Sobowa [lub Sobkowa?] Vidua", "Pozwana", "6 złp wyderkafu (3 lata)")
    ]),
    ("Barbara", "Piotrowska", "", "Kraśnik", "Wdowa dochodząca długu od Grzegorza Kozaja oraz zeznania o oraniu (1674)", [
        w(277, 1674, "Barbara Piotrowska Vidua", "Powódka", "Dług za 3 lata"),
        w(278, 1674, "Barbara Piotrowska", "Powódka", "Wyrok na Kozaja"),
        w(281, 1674, "Barbara Piotrowska", "Wnosząca", "Zeznanie J. Młynarczyka")
    ]),
    ("Grzegorz", "Kozaj", "", "Kraśnik", "Pozwany przez wdowę Barbarę Piotrowską o dług za 3 lata (1674)", [
        w(277, 1674, "Gregorius Kozaj", "Pozwany", "Dług za 3 lata"),
        w(278, 1674, "Gregorius Kozaj", "Skazany", "Zapłata w 4 niedziele")
    ]),
    ("Marcin", "Rymarczyk", "", "Kraśnik", "Obywatel kraśnicki manifestujący przeciw Stanisławowi Maraszowi o frymark koni (1674)", [
        w(278, 1674, "Martinus Rymarczyk", "Manifestujący", "Frymark klaczy z dopłatą 20 złp"),
        w(279, 1674, "Martinus Rymarczyk", "Manifestujący", "Dokończenie manifestacji")
    ]),
    ("Stanisław", "Marasz", "[Maraszek?]", "Gorzków", "Poddany z Gorzkowa pozwany przez Marcina Rymarczyka o zerwanie frymarku koni (1674)", [
        w(278, 1674, "Stanislaus Maras [lub Maraszek?] de Gorzków", "Pozwany", "Frymark klaczy na źrebca"),
        w(279, 1674, "Stanisław Marasz", "Pozwany", "Dokończenie manifestacji")
    ]),
    ("Stanisław", "Ślusarz", "", "Kraśnik", "Obywatel kraśnicki, w którego domu zawarto frymark koni (1674)", [
        w(278, 1674, "Stanisław Ślusarz", "Gospodarz / Świadek", "Frymark w jego domu"),
        w(279, 1674, "Stanisław Ślusarz", "Świadek", "Potwierdzenie kontraktu")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Rajca kraśnicki, świadek frymarku i wierzyciel (1674)", [
        w(278, 1674, "Stanisław Nawrocki Rajca", "Świadek (rajca)", "Frymark koni"),
        w(279, 1674, "Stanisław Nawrocki", "Świadek", "Potwierdzenie kontraktu"),
        w(282, 1674, "Stanislaus Nawrocki", "Powód", "Areszt W. Jurkowicza"),
        w(287, 1674, "Stanislaus Nawrocki", "Powód", "Banicja W. Zychowicza")
    ]),
    ("Szymon", "Włachowicz", "[Wachowicz?]", "Kraśnik", "Mieszczanin kraśnicki, świadek frymarku koni (1674)", [
        w(278, 1674, "Szymon Włachowicz [lub Wachowicz?]", "Świadek", "Frymark koni"),
        w(279, 1674, "Szymon Włachowicz", "Świadek", "Potwierdzenie kontraktu")
    ]),
    ("Sebastian", "Łomidach", "", "Urzędów", "Cechmistrz szewski i obywatel Urzędowa, poszkodowany w pobiciu przez poddanych z Budzynia (1674)", [
        w(279, 1674, "Sebastianus Łomidach Cechmagister Sutoriae Civis Urzędowiensis", "Cechmistrz szewski (powód)", "Sprawa kompromisu"),
        w(280, 1674, "Sebastianus Łomidach", "Powód", "Sprawa z przedmieszczanami"),
        w(281, 1674, "Sebastian Łomidach", "Powód", "Ugoda na 23 złp odszkodowania")
    ]),
    ("Stanisław", "Mazur", "", "Budzyń / Kraśnik", "Poddany z Budzynia, strona w sprawie Łomidacha oraz poszkodowany w podpaleniu (1674–1675)", [
        w(279, 1674, "Stanislaus Mazur", "Pozwany", "Sprawa Łomidacha"),
        w(280, 1674, "Stanislaus Mazur", "Pozwany", "Sprawa Łomidacha"),
        w(281, 1674, "Stanisław Mazur z Budzynia", "Zobowiązany", "23 złp dla Łomidacha"),
        w(285, 1674, "Stanislaus Mazur", "Powód", "Proces o podpalenie chałupy"),
        w(286, 1674, "Stanisław Mazur", "Powód", "Areszt Gajowczyka"),
        w(287, 1674, "Stanislaus Mazur", "Powód", "Dekret o przysięgę"),
        w(288, 1674, "Stanisław Mazur", "Powód", "Przysięga Gajowczyka"),
        w(292, 1675, "Stanislaus Mazur", "Powód", "Kontumacja Gajowczyka")
    ]),
    ("Paweł", "Tokarczyk", "", "Budzyń / Kraśnik", "Poddany z Budzynia, współpozwany przez Sebastiana Łomidacha (1674)", [
        w(279, 1674, "Paulus Tokarczyk", "Pozwany", "Sprawa Łomidacha"),
        w(280, 1674, "Paulus Tokarczyk", "Pozwany", "Sprawa Łomidacha"),
        w(281, 1674, "Paweł Tokarczyk z Budzynia", "Zobowiązany", "23 złp dla Łomidacha")
    ]),
    ("Mrowczyk", "(nieznany z imienia)", "", "Budzyń / Kraśnik", "Współpozwany przez Sebastiana Łomidacha (1674)", [
        w(279, 1674, "Mrowczyk", "Pozwany", "Sprawa Łomidacha"),
        w(280, 1674, "Mrowczyk", "Pozwany", "Sprawa Łomidacha")
    ]),
    ("Franciszek", "Rosiek", "Bartek Rosiek", "Budzyń / Kraśnik", "Poddany z Budzynia, współpozwany przez Sebastiana Łomidacha (1674)", [
        w(279, 1674, "Franciscus Rosiek", "Pozwany", "Sprawa Łomidacha"),
        w(280, 1674, "Franciscus Rosiek", "Pozwany", "Sprawa Łomidacha"),
        w(281, 1674, "Bartek Rosiek z Budzynia", "Zobowiązany", "23 złp dla Łomidacha")
    ]),
    ("Barbara", "Siołkowska", "[Siołowska?]", "Kraśnik", "Powódka przeciw Grzegorzowi Strzyżowskiemu o kontrakt arendy (1674)", [
        w(279, 1674, "Barbara Siołkowska [lub Siołowska?]", "Powódka", "Kontrakt arendy")
    ]),
    ("Grzegorz", "Strzyżowski", "", "Kraśnik", "Pozwany o kontrakt arendy i 8 złp czynszu (1674)", [
        w(279, 1674, "Gregorius Strzyżowski", "Pozwany", "Sprawa B. Siołkowskiej"),
        w(282, 1674, "Gregorius Strzyżowski", "Pozwany", "8 złp czynszu dla B. Dubowskiej")
    ]),
    ("Augustyn", "Domański", "", "Kraśnik", "Kanonik regularny, promotor Bractwa Różańcowego (1674)", [
        w(280, 1674, "Pater Augustinus Domański Promotor Rosarii", "Promotor Bractwa", "50 złp wyderkafu Żyda Lejby"),
        w(284, 1674, "O. Augustyn Domański", "Promotor Bractwa", "Kwitacja i nowy wyderkaf Lejby")
    ]),
    ("Lejba", "Moszkowicz Żyd", "Leyba", "Kraśnik", "Obywatel kraśnicki, nabywca browaru po Starzyńskich za 220 złp i dłużnik wyderkafowy (1674)", [
        w(280, 1674, "Leyba Judeus", "Pozwany", "50 złp wyderkafu"),
        w(283, 1674, "Leyba Moszkowicz Judeus", "Kupujący", "Browar i ogród za 220 złp"),
        w(284, 1674, "Leyba Moszkowicz", "Kupujący / Dłużnik wyderkafowy", "7 złp i 3 złp 15 gr wyderkafu")
    ]),
    ("Stanisław", "Skarzyński", "", "Kraśnik", "Zmarły właściciel dóbr obciążonych wyderkafem na rzecz Bractwa Różańcowego (przed 1674)", [
        w(280, 1674, "Stanislaus Skarzyński", "Zmarły", "Dom z wyderkafem 50 złp")
    ]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Zobowiązany do płacenia 1 złp 15 gr wyderkafu Szpitalowi Ubogich (1674)", [
        w(280, 1674, "Petrus Kołodziej", "Dłużnik", "1 złp 15 gr rocznie dla Szpitala")
    ]),
    ("Stefan", "Rymarczyk", "", "Kraśnik", "Skazany w niestannem za zaległy wyderkaf 3 złp 15 gr (1674–1675)", [
        w(280, 1674, "Stephanus Rymarczyk", "Kontumax", "Egzekucja wyderkafu"),
        w(293, 1675, "Stephanus Rymarczyk", "Dłużnik", "3 złp 15 gr wyderkafu")
    ]),
    ("Wojciech", "Saroszyński", "[Sarosiński?]", "Budzyń", "Poddany z Budzynia, współzobowiązany do zapłaty 23 złp Łomidachowi (1674)", [
        w(281, 1674, "Wojciech Saroszyński [lub Sarosiński?] z Budzynia", "Zobowiązany", "23 złp dla Łomidacha")
    ]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Świadek zeznający o oraniu pola na rzecz Barbary Piotrowskiej (1674)", [
        w(281, 1674, "Jakub Młynarczyk", "Świadek", "Zeznanie o oraniu")
    ]),
    ("Paweł", "Chmarowic", "", "Kraśnik", "Burmistrz kraśnicki i promotor Bractwa Różańcowego (1674–1675)", [
        w(281, 1674, "Paulus Chmarowicz Proconsul", "Burmistrz / Promotor", "Wyderkaf A. Dubielewiczowej"),
        w(282, 1674, "Paweł Chmarowic", "Burmistrz / Promotor", "Wyrok dla Bractwa"),
        w(293, 1675, "Paulus Chmarowicz Promotor", "Promotor Bractwa", "Wyderkafy Rymarczyka i Jasińskiego")
    ]),
    ("Anna", "Dubielewiczowa", "", "Kraśnik", "Wdowa po Michale Dubielewiczu, pozwana o wyderkaf Bractwa Różańcowego (1674)", [
        w(281, 1674, "Anna olim Michaelis Dubielewicz Vidua", "Pozwana (wdowa)", "Wyderkaf Bractwa"),
        w(282, 1674, "Anna Dubielewiczowa", "Dłużniczka", "Zapłata w 1 tydzień")
    ]),
    ("Tomasz", "Jaszek", "[Jasek?]", "Kraśnik", "Powód przeciw Józefowi Grochowi o dług (1674)", [
        w(282, 1674, "Thomas Jaszek [lub Jasek?]", "Powód", "Dylacja z Grochem")
    ]),
    ("Józef", "Groch", "", "Kraśnik", "Pozwany o dług przez Tomasza Jaszka (1674)", [
        w(282, 1674, "Josephus Groch", "Pozwany", "Dylacja")
    ]),
    ("Barbara", "Dubowska", "[Lubowska?]", "Kraśnik", "Powódka przeciw Grzegorzowi Strzyżowskiemu o 8 złp arendy (1674)", [
        w(282, 1674, "Barbara Dubowska [lub Lubowska?]", "Powódka", "8 złp arendy")
    ]),
    ("Wawrzyniec", "Jurkowicz", "", "Kraśnik", "Skazany na uwięzienie z instancji Stanisława Nawrockiego (1674)", [
        w(282, 1674, "Laurentius Jurkowicz", "Skazany", "Areszt i więzienie")
    ]),
    ("Felix", "Żyd", "", "Kraśnik", "Powód przeciw Jakubowi Wojtalikowi w sprawie grochu (1674)", [
        w(282, 1674, "Felix Judeus", "Powód", "Sprawa o groch"),
        w(285, 1674, "Feliks Żyd", "Strona ugody", "Submissio z Wojtalikiem")
    ]),
    ("Jakub", "Wojtalik", "", "Kraśnik", "Pozwany przez Żyda Feliksa o szkodę w grochu (1674)", [
        w(282, 1674, "Jacobus Wojtalik", "Pozwany", "Inkwizycja o groch"),
        w(285, 1674, "Jakub Wojtalik", "Strona ugody", "Submissio przed ławnikiem Grzymkiem")
    ]),
    ("Grzegorz", "Fox", "", "Kraśnik", "Ławnik kraśnicki, opiekun Ewy Starzyńskiej i powód przeciw P. Różyńskiemu (1674)", [
        w(282, 1674, "Gregorius Fox Scabinus", "Ławnik (powód)", "3 złp od P. Różyńskiego"),
        w(283, 1674, "Gregorius Fox Scabinus", "Ławnik (opiekun)", "Sprzedaż browaru Starzyńskiej")
    ]),
    ("Paweł", "Różyński", "Rozyński", "Kraśnik", "Dłużnik Grzegorza Foxa (3 złp) i powód przeciw K. Słowikowskiej (1674)", [
        w(282, 1674, "Paulus Rozyński", "Dłużnik", "3 złp dla G. Foxa"),
        w(285, 1674, "Paulus Rozyński", "Powód", "1 złp 15 gr i płótno")
    ]),
    ("Ewa", "Starzyńska alias Szalicha", "", "Kraśnik", "Wdowa po Marcinie Starzyńskim, sprzedająca browar i ogród Żydowi Lejbie za 220 złp (1674)", [
        w(283, 1674, "Eua Starzyńska Vidua", "Sprzedająca", "Browar i ogród za 220 złp"),
        w(284, 1674, "Eua Starzyńska", "Kwitowana", "Kwitacja z wyderkafów")
    ]),
    ("Martyn", "Starzyński", "", "Kraśnik", "Zmarły mąż Ewy Starzyńskiej, były właściciel browaru na przedmieściu (przed 1674)", [
        w(283, 1674, "Martini Starzyński", "Zmarły mąż", "Browar na przedmieściu"),
        w(284, 1674, "Marcin Starzyński", "Zmarły", "Wyderkaf na browarze")
    ]),
    ("Wojciech", "Kuczewic", "", "Kraśnik", "Ławnik kraśnicki, opiekun wdowy Ewy Starzyńskiej przy sprzedaży browaru (1674)", [
        w(283, 1674, "Albertus Kuczewicz Scabinus", "Ławnik (opiekun)", "Sprzedaż browaru za 220 złp")
    ]),
    ("Adam", "Zdebek", "", "Kraśnik", "Sąsiad gruntu i browaru sprzedawanego przez Ewę Starzyńską (1674)", [
        w(283, 1674, "Adam Zdeb", "Sąsiad posesji", "Miedza przy rzece")
    ]),
    ("Jan", "Grymuza", "", "Kraśnik", "Sąsiad gruntu i browaru sprzedawanego przez Ewę Starzyńską (1674)", [
        w(283, 1674, "Jan Grymuza", "Sąsiad posesji", "Miedza przy rzece")
    ]),
    ("Saczanowski", "(nieznany z imienia)", "", "Kraśnik", "Sąsiad gruntu i browaru sprzedawanego przez Ewę Starzyńską (1674)", [
        w(283, 1674, "Saczanowski", "Sąsiad posesji", "Miedza przy rzece")
    ]),
    ("Katarzyna", "Słowikowska", "[Słodarczykowa?]", "Kraśnik", "Pozwana przez Pawła Różyńskiego o 1 złp 15 gr i półtora łokcia płótna (1674)", [
        w(285, 1674, "Katherina Słowikowska [lub Słodarczykowa?]", "Pozwana", "1 złp 15 gr i płótno")
    ]),
    ("Jan", "Grzymek", "", "Kraśnik", "Ławnik przyjmujący ugodę Jakuba Wojtalika z Żydem Feliksem (1674)", [
        w(285, 1674, "Jan Grzymek Ławnik", "Ławnik", "Submissio Wojtalika")
    ]),
    ("Andrzej", "Gajowczyk", "", "Budzyń", "Poddany z Budzynia oskarżony o podpalenie chałupy Stanisława Mazura (1674–1675)", [
        w(285, 1674, "Andreas Gaiowczyk de Villa Budzyń", "Oskarżony", "Proces o podpalenie"),
        w(286, 1674, "Andrzej Gajowczyk", "Aresztowany", "6 poręczycieli"),
        w(287, 1674, "Andreas Gaiowczyk", "Oskarżony", "Dekret o przysięgę"),
        w(288, 1674, "Andrzej Gajowczyk", "Oskarżony", "Przysięga z 2 świadkami"),
        w(292, 1675, "Laboriosus Andreas [Gajowczyk]", "Kontumax", "Nakaz aresztu")
    ]),
    ("Oleksik", "Gajowczyk", "", "Budzyń", "Brat Andrzeja Gajowczyka oskarżany o podpalenie chałupy Mazura (1674)", [
        w(285, 1674, "Oleksik [Olexik] brat Gajowczyka", "Wskazany sprawca", "Podpalenie chałupy")
    ]),
    ("Szymon", "Właczkowicz", "[Właczkowski?]", "Kraśnik", "Sławetny protestujący z żoną przeciw młynarzowi Wojciechowi Łasie (1674)", [
        w(286, 1674, "Szymon Właczkowicz [lub Właczkowski?]", "Protestujący", "Pobicie u Marka Młodszego")
    ]),
    ("Marek", "Młodszy Żyd", "", "Kraśnik", "Gospodarz gospody, w której młynarz Łasa pobił Właczkowicza (1674)", [
        w(286, 1674, "Marek Młodszy Żyd", "Gospodarz (tło)", "Gospoda w Kraśniku")
    ]),
    ("Katarzyna", "Oleśkowa", "[Oleśkówna?]", "Kraśnik", "Powódka przeciw Grzegorzowi Sadzikowi o 10 złp długu (1674)", [
        w(286, 1674, "Katherina Oleśkowa [lub Oleśkówna?]", "Powódka", "10 złp długu")
    ]),
    ("Grzegorz", "Sadzik", "", "Kraśnik", "Dłużnik Katarzyny Oleśkowej (10 złp) i powód przeciw Szymonowi Niewiadkowi (1674)", [
        w(286, 1674, "Gregorius Sadzik", "Dłużnik", "10 złp długu"),
        w(288, 1674, "Gregorius Sadzik", "Powód", "Zapłata za grunt")
    ]),
    ("Wigder", "Żyd", "", "Kraśnik", "Obywatel kraśnicki, pobity i obrzucony kamieniami przez Tomasza Kamińskiego (1674)", [
        w(287, 1674, "Wigder Judeus", "Poszkodowany", "Rozdarty kołnierz"),
        w(289, 1674, "Wigder Judeus", "Powód", "2 grzywny na kościół dla Kamińskiego")
    ]),
    ("Wawrzyniec", "Zychowicz", "", "Kraśnik", "Skazany na karę banicji z instancji Stanisława Nawrockiego (1674)", [
        w(287, 1674, "Laurentius Zychowicz", "Skazany", "Kara banicji")
    ]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Powód przeciw Katarzynie Kózce o przechowanie zbiegłego chłopca (1674)", [
        w(287, 1674, "Joannes Chobelewski", "Powód", "Zbiegły chłopiec ze zbożem")
    ]),
    ("Katarzyna", "Kózka", "[Kozka?]", "Kraśnik", "Pozwana przez Jana Chobelewskiego o przechowanie chłopca ze zbożem (1674)", [
        w(287, 1674, "Katherina Kozka [lub Kózka?]", "Pozwana", "Przysięga oczyszczająca")
    ]),
    ("Maciej", "Barka", "[Baryła?]", "Kraśnik", "Poręczyciel za Andrzeja Gajowczyka w sprawie o podpalenie (1674)", [
        w(288, 1674, "Mathias Barka [lub Baryła?]", "Poręczyciel", "Rękojmia w sprawie o podpalenie")
    ]),
    ("Paweł", "Gajowczyk", "", "Budzyń / Kraśnik", "Poręczyciel za Andrzeja Gajowczyka w sprawie o podpalenie (1674)", [
        w(288, 1674, "Paweł Gajowczyk", "Poręczyciel", "Rękojmia w sprawie o podpalenie")
    ]),
    ("Sebastian", "Jaśmak", "[Jaśniak?]", "Kraśnik", "Poręczyciel za Andrzeja Gajowczyka w sprawie o podpalenie (1674)", [
        w(288, 1674, "Sebastian Jaśmak [lub Jaśniak?]", "Poręczyciel", "Rękojmia w sprawie o podpalenie")
    ]),
    ("Augustyn", "Maraszek", "", "Kraśnik", "Poręczyciel za Andrzeja Gajowczyka w sprawie o podpalenie (1674)", [
        w(288, 1674, "Augustyn Maraszek", "Poręczyciel", "Rękojmia w sprawie o podpalenie")
    ]),
    ("Szymon", "Niewiadek", "[Niezradek?]", "Kraśnik", "Pozwany przez Grzegorza Sadzika o zapłatę za grunt (1674)", [
        w(288, 1674, "Simon Niewiadek [lub Niezradek?]", "Pozwany", "Spłata gruntu")
    ]),
    ("Sebastian", "Paźkiewicz", "[Paśkiewicz?]", "Kraśnik", "Wierzyciel Tomasza Jajczyka o 22 złp (1674)", [
        w(289, 1674, "Sebastianus Paźkiewicz [lub Paśkiewicz?]", "Powód", "22 złp długu")
    ]),
    ("Tomasz", "Jajczyk", "", "Kraśnik", "Dłużnik Sebastiana Paźkiewicza na 22 złp (1674)", [
        w(289, 1674, "Thomas Jajczyk", "Dłużnik", "22 złp długu")
    ]),
    ("Tomasz", "Kamiński", "[Kaniowski?]", "Kraśnik", "Skazany na 2 grzywny na kościół kraśnicki za potłuczenie Żyda Wigdera kamieniem (1674)", [
        w(289, 1674, "Thomas Kamiński [lub Kaniowski?]", "Skazany", "2 grzywny na kościół")
    ]),
    ("Maciej", "Biernatek", "", "Kraśnik", "Powód przeciw Tomaszowi Staremu Bratowi o 1 złp 10 gr zasługi (1674)", [
        w(289, 1674, "Mathias Biernatek", "Powód", "1 złp 10 gr zasługi")
    ]),
    ("Tomasz", "Starybrat", "", "Kraśnik", "Zobowiązany do zapłaty 1 złp 10 gr zasługi Maciejowi Biernatkowi (1674)", [
        w(289, 1674, "Thomas Starybrat", "Pozwany", "1 złp 10 gr zasługi")
    ]),
    ("Marta", "Dorozowa", "[Dorotowa?]", "Kraśnik", "Powódka przeciw Skrzypczakowi o 1 złp 15 gr za len (1674)", [
        w(289, 1674, "Martha Dorozowa [lub Dorotowa?]", "Powódka", "1 złp 15 gr za len")
    ]),
    ("Skrzypczak", "(nieznany z imienia)", "[Strzyżak?]", "Kraśnik", "Pozwany przez Martę Dorozową o 1 złp 15 gr za len (1674)", [
        w(289, 1674, "Skrzypczak [lub Strzyżak?]", "Pozwany", "1 złp 15 gr za len")
    ]),
    ("Herszko", "Łopka Żyd", "[Łapka?]", "Kraśnik", "Powód przeciw Sebastianowi Dubajowi o 2 kopy drzewa (1674)", [
        w(289, 1674, "Herszko Łopka [lub Łapka?] Judeus", "Powód", "2 kopy drzewa")
    ]),
    ("Sebastian", "Dubaj", "[Dudek?]", "Kraśnik", "Zobowiązany do dostarczenia 2 kop drzewa Żydowi Herszce Łopce (1674)", [
        w(289, 1674, "Sebastianus Dubaj [lub Dudek?]", "Pozwany", "2 kopy drzewa")
    ]),
    ("Wojciech", "Zawadzki", "", "Kraśnik", "Kontumax w sprawie Szymona Więckowicza (1674)", [
        w(290, 1674, "Albertus Zawadzki", "Kontumax", "Kompromis")
    ]),
    ("Szymon", "Więckowicz", "[Więckowski?]", "Kraśnik", "Powód przeciw Wojciechowi Zawadzkiemu (1674)", [
        w(290, 1674, "Simon Więckowicz [lub Więckowski?]", "Powód", "Kontumacja Zawadzkiego")
    ]),
    ("Łaziński", "(nieznany z imienia)", "[Łaciński?]", "Kraśnik", "Skazany na wieczną banicję z instancji Włachowicza (1674)", [
        w(290, 1674, "Łaziński [lub Łaciński?]", "Skazany", "Wieczna banicja")
    ]),
    ("Włachowicz", "(nieznany z imienia)", "[Wachowicz?]", "Kraśnik", "Powód w sprawie banicji Łazińskiego (1674)", [
        w(290, 1674, "Włachowicz [lub Wachowicz?]", "Powód", "Banicja Łazińskiego")
    ]),
    ("Jakub", "Kurek", "[Burek?]", "Stoki", "Poddany ze wsi Stoki zeznający o podkradzeniu owsa ze spichlerza dworskiego (1674)", [
        w(290, 1674, "Jakub Kurek [lub Burek?] ze Wsi Stokowa", "Zeznający", "Kradzież owsa dworskiego")
    ]),
    ("Marcin", "Młynarczyk", "", "Stoki / Kraśnik", "Parobek wskazany w zeznaniu Jakuba Kurka przy kradzieży owsa (1674)", [
        w(290, 1674, "Marcin Młynarczyk", "Współsprawca", "Kradzież owsa ze spichlerza")
    ]),
    ("Jan", "Kęp", "[Kępa?]", "Stoki / Kraśnik", "Parobek wskazany w zeznaniu Jakuba Kurka przy kradzieży owsa (1674)", [
        w(290, 1674, "Jan Kęp [lub Kępa?]", "Współsprawca", "Kradzież owsa ze spichlerza")
    ]),
    ("Maciej", "Mikołowski", "[Mikołajowski?]", "Kraśnik", "Krawiec (sartor) składający protestację i obdukcję ran przeciw Walentemu Mazurowi (1674)", [
        w(290, 1674, "Mathias Mikołowski [lub Mikołajowski?] Sartor", "Poszkodowany (krawiec)", "Obdukcja ran")
    ]),
    ("Walenty", "Mazur", "", "Kraśnik", "Pozwany w protestacji krawca Macieja Mikołowskiego (1674)", [
        w(290, 1674, "Valentinus Mazur", "Pozwany", "Protestacja M. Mikołowskiego")
    ]),
    ("Kacper", "Świątek", "", "Kraśnik", "Powód w sprawie komplanacji i przeciw Stanisławowi Mazurowskiemu (1675)", [
        w(291, 1675, "Gaspar Świątek", "Powód", "Sprawa z B. Rodzonkiem"),
        w(293, 1675, "Świątek", "Powód", "Spór ze S. Mazurowskim")
    ]),
    ("Stanisław", "Maciejowski", "", "Kraśnik", "Współpowód z Kacprem Świątkiem przeciw B. Rodzonkowi (1675)", [
        w(291, 1675, "Stanislaus Maciejowski", "Powód", "Komplanacja")
    ]),
    ("Sebastian", "Jajczyk", "", "Kraśnik", "Współpowód z Kacprem Świątkiem przeciw B. Rodzonkowi (1675)", [
        w(291, 1675, "Sebastianus Jajczyk", "Powód", "Komplanacja")
    ]),
    ("Bartłomiej", "Rodzonek", "", "Kraśnik", "Pozwany w sprawie komplanacji przez Świątka i innych (1675)", [
        w(291, 1675, "Bartholomeus Rodzonek", "Pozwany", "Dylacja na świadków")
    ]),
    ("Wawrzyniec", "Dadak", "[Dadek?]", "Kraśnik", "Starszy bractwa, powód przeciw Wojciechowi Bartoszkowi o 3 ćwierci żyta (1675)", [
        w(291, 1675, "Laurentius Dadak [lub Dadek?] Senior Confraternitatis", "Starszy bractwa (powód)", "3 ćwierci żyta")
    ]),
    ("Wojciech", "Bartoszek", "", "Kraśnik", "Skazany na zwrot 3 ćwierci żyta miary lubelskiej Wawrzyńcowi Dadakowi (1675)", [
        w(291, 1675, "Albertus Bartoszek", "Pozwany", "3 ćwierci żyta")
    ]),
    ("Walenty", "Dubielo", "[Dubielewicz?]", "Janów", "Mieszczanin z Janowa dochodzący czynszu od P. Słowikowskiego i W. Łasy (1675)", [
        w(292, 1675, "Valentinus Dubielo [lub Dubielewicz?] Civis Janoviensis", "Powód", "Czynsz i drzewo na płoty")
    ]),
    ("Paweł", "Słowikowski", "", "Kraśnik", "Pozwany przez Walentego Dubiełę z Janowa o czynsz arendowny (1675)", [
        w(292, 1675, "Paulus Słowikowski", "Pozwany", "Czynsz arendowny")
    ]),
    ("Wojciech", "Łaziński", "[Łaciński?]", "Kraśnik", "Skazany na wieczną banicję po trzykrotnej kontumacji (1675)", [
        w(292, 1675, "Albertus Łaziński [lub Łaciński?]", "Skazany", "Wieczna banicja")
    ]),
    ("Wojciech", "Jasiński", "[Janik?]", "Kraśnik", "Zobowiązany do spłaty 6 złp 27 gr wyderkafu Bractwu Różańcowemu (1675)", [
        w(293, 1675, "Albertus Jasiński [lub Janik?]", "Dłużnik", "6 złp 27 gr wyderkafu")
    ]),
    ("Stanisław", "Mazurowski", "[Maraszek?]", "Kraśnik", "Pozwany przez Kacpra Świątka (1675)", [
        w(293, 1675, "Stanislaus Mazurowski [lub Maraszek?]", "Pozwany", "Spór ze Świątkiem")
    ]),
    ("Maciej", "Kowalik", "", "Kraśnik", "Kontumax wobec Żyda Sendera Heliaszowica o 5 złp długu (1675)", [
        w(293, 1675, "Mathias Kowalik", "Kontumax", "5 złp długu")
    ]),
    ("Abraham", "Żyd", "", "Kraśnik", "Krawiec (sartor) znieważony i napadnięty we młynie przez Andrzeja Panka (1675)", [
        w(293, 1675, "Abrahamus Sartor Judeus", "Powód", "Napaść we młynie")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Pozwany przez krawca Żyda Abrahama o znieważenie i rzucenie kijem (1675)", [
        w(293, 1675, "Andreas Panek", "Pozwany", "Zajście we młynie")
    ]),
    ("Jakub", "Kłopot", "", "Kraśnik", "Przedmieszczanin, świadek zajścia Andrzeja Panka z krawcem Abrahamem (1675)", [
        w(293, 1675, "Jacobus Klopot", "Świadek", "Zeznanie pod sumieniem")
    ]),
    ("Jan", "Młynarz ze Stróży", "Stary Młynarz", "Stróża", "Młynarz ze Stróży sądzony z synami za wieloletnie kradzieże i współpracę z Bałajem (1675)", [
        w(294, 1675, "Joannes Molitor de Stróża", "Oskarżony", "Relacje wójta i przysiężnych"),
        w(295, 1675, "Ojciec (Młynarz Stróski)", "Oskarżony", "Zeznania syna Marcina"),
        w(296, 1675, "Stary Młynarz", "Oskarżony", "Kradzieże we dworze i u sąsiadów"),
        w(297, 1675, "Stary Młynarz", "Torturowany (na Questyach)", "Przyznanie się do kradzieży"),
        w(298, 1675, "Młynarz Stróski", "Oskarżony", "Skargi Chudzika i karczmarza Rafki"),
        w(299, 1675, "Joannes Molitor", "Oskarżony", "Akcja instygatora Konwentu"),
        w(300, 1675, "Ojciec (Młynarz)", "Oskarżony", "Ucieczka do Sułowa")
    ]),
    ("Marcin", "(syn młynarza ze Stróży)", "", "Stróża", "Starszy syn Jana Młynarza ze Stróży, składający obszerne zeznania o kradzieżach (1675)", [
        w(294, 1675, "Martinus filius Molitoris", "Oskarżony", "Kradzież konia Grochowickiego"),
        w(295, 1675, "Marcin Syn Starszy", "Zeznający / Oskarżony", "Pszczoły proboszcza i Bałaj"),
        w(296, 1675, "Marcin Syn Młynarza", "Zeznający", "Włamania we dworze i w Sułowie"),
        w(297, 1675, "Marcin syn starszy", "Współsprawca", "Zeznanie ojca na torturach"),
        w(298, 1675, "Marcin syn młynarza", "Oskarżony", "Skarga karczmarza Rafki"),
        w(299, 1675, "Martinus filius Molitoris", "Oskarżony", "Akcja instygatora Konwentu"),
        w(300, 1675, "Marcin syn Młynarza", "Zeznający", "Ucieczka do Sułowa z 21 X 1675")
    ]),
    ("Maciej", "Bialik", "", "Stróża", "Wójt wsi Stróża składający relację przeciw młynarzom stróskim (1675)", [
        w(294, 1675, "Mathis Bialik Wójt Stróski", "Wójt wiejski (świadek)", "Relacja przysiężnych ze Stróży")
    ]),
    ("Piotr", "Janiś", "[Janis?]", "Stróża", "Przysiężny ze wsi Stróża zeznający przeciw młynarzom stróskim (1675)", [
        w(294, 1675, "Piotr Janiś [lub Janis?] Przysiężny", "Przysiężny (świadek)", "Relacja przeciw młynarzom")
    ]),
    ("Andrzej", "Wolak", "", "Stróża", "Przysiężny ze wsi Stróża zeznający przeciw młynarzom stróskim (1675)", [
        w(294, 1675, "Wolak Andrzej Przysiężny", "Przysiężny (świadek)", "Relacja przeciw młynarzom")
    ]),
    ("Marcin", "Żydel", "", "Stróża", "Przysiężny ze wsi Stróża zeznający przeciw młynarzom stróskim (1675)", [
        w(294, 1675, "Marcin Żydel Przysiężny", "Przysiężny (świadek)", "Relacja przeciw młynarzom")
    ]),
    ("Jan", "Dudek", "", "Stróża", "Poszkodowany we dworze stróskim przez młynarza (1675)", [
        w(294, 1675, "Jan Dudek", "Poszkodowany", "Wyłupana komora i połeć gęsi"),
        w(297, 1675, "Dudek", "Poszkodowany", "Wykopana słonina przez Tomasza"),
        w(298, 1675, "Dudek", "Poszkodowany", "Wykradziona komora")
    ]),
    ("Grochowicki", "(dzierżawca ze Stróży)", "", "Stróża", "Dzierżawca dworu w Stróży okradziony z konia i owsa przez młynarzów (1675)", [
        w(294, 1675, "JMP Grochowicki Dzierżawca", "Poszkodowany (dzierżawca)", "Skradziony koń"),
        w(296, 1675, "JMP Grochowicki", "Poszkodowany", "Kradzież owsa ze spichlerza"),
        w(298, 1675, "JMP Grochowicki", "Poszkodowany", "Kradzież w komorze dworskiej")
    ]),
    ("Bałaj", "Nieborczyk", "", "Stróża / Kraśnik", "Głośny złodziej zbiegły z więzienia w Lublinie, wspólnik młynarza ze Stróży (przed 1675)", [
        w(294, 1675, "Bałaj jawny złodziej", "Wspólnik", "Pobyt u młynarza"),
        w(295, 1675, "Bałaj Nieborczyk", "Wspólnik (zbieg z Lublina)", "Ukrywany w piwnicy młynarza"),
        w(296, 1675, "Bałaj", "Wspólnik", "Przechowanie u Jaryny w Sułowie"),
        w(298, 1675, "Bałaj Nieborczyk", "Skazany złodziej", "Wspólne łupy z młynarzem"),
        w(300, 1675, "Nieboszczyk Bałaj", "Zmarły wspólnik", "Skład łupów w Sułowie")
    ]),
    ("Bryckowa", "(nieznana z imienia)", "", "Stróża", "Mieszkanka Stróży wskazana jako poszkodowana lub świadek kradzieży (1675)", [
        w(294, 1675, "Bryckowa", "Wzmiankowana", "Kradzieże w Stróży")
    ]),
    ("Kuryzak", "(nieznany z imienia)", "", "Stróża", "Mieszkaniec Stróży wzmiankowany w relacji przysiężnych (1675)", [
        w(294, 1675, "Kuryzak", "Wzmiankowany", "Kradzieże w Stróży")
    ]),
    ("Wojciech", "Sosnowik", "", "Stróża", "Mieszkaniec Stróży okradziony z sadła przez Starego Młynarza (1675)", [
        w(294, 1675, "Wojciech Sosnowik", "Wzmiankowany", "Wyłupanie komory"),
        w(297, 1675, "Sosnowik", "Poszkodowany", "Skradzione sadło")
    ]),
    ("Jan", "Szewczyk", "", "Stróża", "Mieszkaniec Stróży wzmiankowany w relacji przysiężnych (1675)", [
        w(294, 1675, "Jan Szewczyk", "Wzmiankowany", "Kradzieże w Stróży")
    ]),
    ("Muszyna", "Żydówka", "", "Kraśnik", "Żydówka kraśnicka skupująca kradziony miód i masło od młynarzowej ze Stróży (1675)", [
        w(295, 1675, "Muszyna Żydówka", "Paserka", "Skup miodu proboszczowskiego"),
        w(297, 1675, "Muszyna Żydówka", "Paserka", "Zeznanie Starego Młynarza")
    ]),
    ("Markowa", "Stara Żydówka", "", "Kraśnik", "Żydówka kraśnicka skupująca kradziony miód od młynarzowej ze Stróży (1675)", [
        w(295, 1675, "Markowa Stara Żydówka", "Paserka", "Skup miodu")
    ]),
    ("Gogajski", "(nieznany z imienia)", "[Gogayski?]", "Kraśnik", "Kupujący kradziony miód w zamian za gorzałkę i mięso (1675)", [
        w(295, 1675, "Gogajski [lub Gogayski?]", "Paser", "Wymiana miodu na gorzałkę")
    ]),
    ("Jaryna", "(z Sułowa)", "", "Sułów", "Paser i przechowujący skrzynię oraz łupy młynarza ze Stróży i Bałaja (1675)", [
        w(296, 1675, "Jaryna w Sułowie", "Paser / Przechowujący", "Skrzynia i baryłka gorzałki"),
        w(300, 1675, "Gruby Jaryna w Sułowie", "Paser", "Skład łupów i kajdany")
    ]),
    ("Głuch", "(z Rzeczycy)", "[Głus?]", "Rzeczyca", "Kompan młynarza ze Stróży bywający u niego na pijatykach (1675)", [
        w(296, 1675, "Głuch [lub Głus?] z Rzeczycy", "Wspólnik", "Zeznanie Marcina")
    ]),
    ("Bephi", "(nieznany z imienia)", "[Pephi?]", "Stróża", "Wspólnik kradzieży owsa ze spichlerza Grochowickiego (1675)", [
        w(296, 1675, "Bephi [lub Pephi?]", "Współsprawca", "Kradzież owsa")
    ]),
    ("Jędrych", "(nieznany z imienia)", "", "Stróża", "Wspólnik kradzieży owsa ze spichlerza Grochowickiego (1675)", [
        w(296, 1675, "Jędrych", "Współsprawca", "Kradzież owsa")
    ]),
    ("Krzysztalkowa", "(nieznana z imienia)", "[Krzyżankowa?]", "Stróża", "Mieszkanka okradziona z sadła i pszenicy przez młynarza (1675)", [
        w(296, 1675, "Krzysztalkowa [lub Krzyżankowa?]", "Poszkodowana", "Skradzione sadło i pszenica")
    ]),
    ("Tomasz", "(młodszy syn młynarza ze Stróży)", "", "Stróża", "Młodszy syn Jana Młynarza ze Stróży, współsprawca kradzieży słoniny (1675)", [
        w(297, 1675, "Tomasz syn młodszy", "Współsprawca", "Kradzież słoniny u Dudka")
    ]),
    ("Pesik", "(sąsiad ze Stróży)", "", "Stróża", "Sąsiad toczący zboże ze spichlerza pańskiego z Marcinem (1675)", [
        w(297, 1675, "Pesik sąsiad", "Współsprawca", "Kradzież zboża ze spichlerza")
    ]),
    ("Jan", "Chudzik Lagny", "[Lajny?]", "Stróża", "Chłop ze Stróży okradziony z połcia słoniny przez młynarzów (1675)", [
        w(298, 1675, "Jan Chudzik Lagny [lub Lajny?]", "Poszkodowany", "Połeć słoniny ze dworu")
    ]),
    ("Sendra", "Żydówka", "", "Kraśnik", "Wzmiankowana jako okradziona przez szajkę ze Stróży (1675)", [
        w(298, 1675, "Sendra Żydówka", "Poszkodowana", "Skradzione rzeczy")
    ]),
    ("Skoczylas", "(z Sułowa)", "", "Sułów", "Mieszkaniec Sułowa, któremu skradziono konia (1675)", [
        w(298, 1675, "Skoczylas z Sułowa", "Poszkodowany", "Skradziony koń")
    ]),
    ("Piotr", "Rafka", "[Rapka?]", "Stróża", "Karczmarz stróski okradziony z komory, oskarżający młynarza i Bałaja (1675)", [
        w(298, 1675, "Piotr Rafka [lub Rapka?] Karczmarz Stróski", "Karczmarz (poszkodowany)", "Wyłupana komora")
    ]),
    ("Walenty", "Kanbek", "[Kaubek?]", "Kraśnik", "Instygator Konwentu Kraśnickiego oskarżający młynarzów ze Stróży (1675)", [
        w(299, 1675, "Walenty Kanbek [lub Kaubek?] Instygator Konwentu", "Instygator Konwentu", "Oskarżenie młynarzów")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, rec in enumerate(gen_data, start=1):
    rec["lp"] = idx

with open("gen_data_j23_part12.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part12.json ({len(gen_data)} unikalnych profili) oraz zaktualizowano CSV.")
