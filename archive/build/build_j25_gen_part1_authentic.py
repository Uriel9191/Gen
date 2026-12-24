import csv
import json

gen_data = []
by_key = {}


def add_or_merge(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        existing_vars = [v.strip() for v in p["wariant_nazwiska"].split(",") if v.strip()]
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
        min_rok = years[0] if years else 1689
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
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


def w(skan, rok, nazwa, rola, kontekst):
    return {"skan": skan, "rok": rok, "nazwa": nazwa, "rola": rola, "kontekst": kontekst}


entries = [
    ("Walenty Florian", "Janaszkiewicz", "", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki (1689)", [
        w(5, 1689, "Spectabilis ac Famatus Dnus Valentinus Florianus Janaszkiewicz Aduocatus et Iudex Ordinarius", "Wójt / Sędzia", "Karta tytułowa księgi"),
        w(6, 1689, "Famatus Dnus Valentinus Florianus Janaszkiewicz Aduocatus & Iudex Ordinarius", "Wójt / Sędzia", "Otwarcie roku sądowego 1689"),
        w(13, 1689, "Spectabilis ac Famatus Valentinus Janaszkiewicz Iudex Ordinarius", "Wójt (potwierdzony)", "Elekcja magistratu 7 II 1689")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Senior ławników przysięgłych, cechmistrz kowali, kompromisarz i egzekutor testamentu (1689)", [
        w(5, 1689, "Famatus Paulus Słomkowski Senior Scabinus", "Senior ławników", "Karta tytułowa księgi"),
        w(6, 1689, "Famatus Paulus Słomkowski Senior Scabinus", "Senior ławników", "Sesja z 10 I 1689"),
        w(7, 1689, "Paweł Słomkowski", "Kompromisarz", "Dekret kompromisarski Paszkowska vs Lis"),
        w(8, 1689, "Paweł Słomkowski", "Kompromisarz", "Dublet karty fol. 1v"),
        w(13, 1689, "F. Paulus Słomkowski Scabinus", "Ławnik", "Elekcja magistratu 7 II 1689"),
        w(14, 1689, "F. Paulus Słomkowski Scabinus", "Cechmistrz kowali (Fabrorum)", "Elekcja cechmistrzów 7 II 1689"),
        w(15, 1689, "Paweł Słomkowski przysięgły", "Ławnik (wizja ran)", "Obdukcja Tomasza Dudkowicza"),
        w(25, 1689, "Famatus Paulus Słomkowski Scabinus", "Ławnik / Egzekutor testamentu", "Sprawa legatu Macieja Turzyńskiego")
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Ławnik przysięgły i cechmistrz szewców (1689)", [
        w(5, 1689, "Stanislaus Solecki Scabinus", "Ławnik", "Karta tytułowa księgi"),
        w(6, 1689, "Stanislaus Solecki Scabinus", "Ławnik", "Sesja z 10 I 1689"),
        w(13, 1689, "F. Stanislaus Solecki Scabinus", "Ławnik", "Elekcja magistratu 7 II 1689"),
        w(14, 1689, "F. Stanislaus Solecki Scabinus", "Cechmistrz szewców (Sutorum)", "Elekcja cechmistrzów 7 II 1689"),
        w(16, 1689, "F. Stanislaus Solecki", "Powód", "Sprawa z Wojciechem Janaszkiewiczem"),
        w(20, 1689, "Stanislaus Solecki", "Powód", "Sprawa z Janaszkiewiczem")
    ]),
    ("Stanisław", "Skurzkiewicz", "Skurkiewicz?", "Kraśnik", "Ławnik przysięgły i cechmistrz tkaczy (1689)", [
        w(5, 1689, "Stanislaus Skurzkiewicz [Skurkiewicz?] Scabinus", "Ławnik", "Karta tytułowa księgi"),
        w(6, 1689, "Stanislaus Skurzkiewicz Scabinus", "Ławnik", "Sesja z 10 I 1689"),
        w(9, 1689, "Famatus Stanislaus Skurzkiewicz", "Pozwany", "Dług 16 zł wobec Majera Lejbowicza"),
        w(13, 1689, "F. Stanislaus Skurzkiewicz Scabinus", "Ławnik", "Elekcja magistratu 7 II 1689"),
        w(14, 1689, "F. Stanislaus Skurzkiewicz", "Cechmistrz tkaczy (Textorum)", "Elekcja cechmistrzów 7 II 1689"),
        w(15, 1689, "Stanisław Skurzkiewicz przysięgły", "Ławnik (wizja ran)", "Obdukcja Tomasza Dudkowicza"),
        w(19, 1689, "F. Stanislaus Skurzkiewicz", "Pozwany", "Sprawa z Adamem Pilaszkiewiczem o 13 zł")
    ]),
    ("Tomasz", "Paszkowicz", "Paszkovic?", "Kraśnik", "Ławnik przysięgły i cechmistrz kuśnierzy/sukienników (1689)", [
        w(5, 1689, "Thomas Paszkowicz [Paszkovic?] Scabinus", "Ławnik", "Karta tytułowa księgi"),
        w(13, 1689, "Thomas Paszkowicz", "Ławnik (nowo wybrany)", "Elekcja magistratu 7 II 1689"),
        w(14, 1689, "F. Thomas Paszkowicz Scabinus", "Cechmistrz kuśnierzy (Pellionum)", "Elekcja cechmistrzów 7 II 1689")
    ]),
    ("Stanisław", "Grymuza", "", "Kraśnik", "Ławnik, następnie rajca, burmistrz i skarbnik miejski (1689)", [
        w(6, 1689, "Famatus Stanislaus Grymuza Scabinus", "Ławnik", "Sesja z 10 I 1689"),
        w(7, 1689, "Stanisław Grymuza", "Kompromisarz", "Dekret kompromisarski Paszkowska vs Lis"),
        w(8, 1689, "Stanisław Grymuza", "Kompromisarz", "Dublet karty fol. 1v"),
        w(13, 1689, "Famatus Stanislaus Grymuza Consul", "Rajca wybrany", "Elekcja magistratu 7 II 1689"),
        w(14, 1689, "Famatus Stanislaus Grymuza", "Burmistrz i skarbnik (klucze skarbu)", "Elekcja 7 II 1689")
    ]),
    ("Szymon", "Kosiński", "", "Kraśnik", "Rajca rezydent kraśnicki (1689)", [
        w(6, 1689, "Simon Kosiński Consul", "Rajca rezydent", "Sesja z 10 I 1689"),
        w(13, 1689, "Famatus Simon Kosiński Consul Residens", "Rajca rezydent", "Elekcja magistratu 7 II 1689")
    ]),
    ("Jan", "Barankiewicz", "", "Kraśnik", "Rajca rezydent kraśnicki i egzekutor testamentu Macieja Turzyńskiego (1689)", [
        w(6, 1689, "Ioannes Barankiewicz Consul", "Rajca rezydent", "Sesja z 10 I 1689"),
        w(13, 1689, "Ioannes Barankiewicz Consul Residens", "Rajca rezydent", "Elekcja magistratu 7 II 1689"),
        w(25, 1689, "Famatus Ioannes Barankiewicz", "Rajca / Egzekutor testamentu", "Sprawa legatu Macieja Turzyńskiego")
    ]),
    ("[N.N.]", "Paszkowska", "", "Kraśnik / Budzyń", "Córka Kazimierza Paszkowskiego, w sporze sukcesyjnym z Janem Lisem i Sado o rolę w Budzyniu (1689)", [
        w(6, 1689, "P. Paszkowska", "Powódka", "Wpis wstępny"),
        w(7, 1689, "Sławetna Pani Paszkowska córka Kazimierza", "Powódka", "Dekret kompromisarski 21 I 1689"),
        w(8, 1689, "P. Paszkowska", "Powódka", "Dublet karty fol. 1v")
    ]),
    ("Jan", "Lis", "", "Budzyń", "Mieszkaniec Budzynia w sporze sukcesyjnym z Paszkowską o rolę po Świdnikach (1689)", [
        w(6, 1689, "Ioannes Lis", "Pozwany", "Wpis wstępny"),
        w(7, 1689, "H. Ioannes Lis de Villa Budzyń", "Pozwany / Strona ugody", "Dekret kompromisarski 21 I 1689"),
        w(8, 1689, "Ioannes Lis", "Pozwany / Strona ugody", "Dublet karty fol. 1v")
    ]),
    ("Sado", "Świdnik", "", "Budzyń", "Współposiadacz roli w Budzyniu w sporze z Paszkowską (1689)", [
        w(6, 1689, "Sado", "Pozwany", "Wpis wstępny"),
        w(7, 1689, "Sado Świdnik", "Pozwany / Strona ugody", "Dekret kompromisarski 21 I 1689"),
        w(8, 1689, "Sado", "Pozwany / Strona ugody", "Dublet karty fol. 1v")
    ]),
    ("Tomasz", "Świdnik", "", "Budzyń", "Zmarły dawny właściciel ćwierci roli w Budzyniu (wzm. 1689)", [
        w(7, 1689, "niegdyś Tomasz Świdnik", "Poprzedni właściciel (zm.)", "Dekret kompromisarski 21 I 1689")
    ]),
    ("Serafina", "Świdnikowa", "", "Budzyń", "Zmarła żona Tomasza Świdnika (wzm. 1689)", [
        w(7, 1689, "niegdyś Serafina Świdnikowa", "Poprzednia właścicielka (zm.)", "Dekret kompromisarski 21 I 1689")
    ]),
    ("Kazimierz", "Paszkowski", "", "Kraśnik", "Zmarły ojciec Pani Paszkowskiej (wzm. 1689)", [
        w(7, 1689, "niegdyś Sławetny Kazimierz Paszkowski", "Ojciec powódki (zm.)", "Dekret kompromisarski 21 I 1689")
    ]),
    ("Stanisław", "Kępa", "", "Budzyń", "Zmarły brat Tomasza Świdnika, mąż Zofii (wzm. 1689)", [
        w(7, 1689, "Stanisław Kępa", "Krewny (zm.)", "Dekret kompromisarski 21 I 1689")
    ]),
    ("Zofia", "Kępina", "", "Budzyń", "Zmarła żona Stanisława Kępy (wzm. 1689)", [
        w(7, 1689, "Zofia Kępowa", "Krewna (zm.)", "Dekret kompromisarski 21 I 1689")
    ]),
    ("Franciszek Marcin", "Opalski", "", "Kraśnik", "Pisarz przysięgły miejski kraśnicki i pełnomocnik Zofii Charzewskiej (1689)", [
        w(7, 1689, "Franciszek Marcin Opalski Pisarz Kraśnicki", "Pisarz / Świadek ugody", "Dekret kompromisarski 21 I 1689"),
        w(8, 1689, "Franciszek Marcin Opalski Pisarz", "Pisarz", "Dublet karty fol. 1v"),
        w(22, 1689, "F. Franciscus Opalski Notarius Iuratus", "Pisarz / Pełnomocnik", "Sprawa Zofii Charzewskiej z Janem Świniarzem")
    ]),
    ("Majer", "Lejbowicz", "Wydor Lejbowicz?", "Kraśnik", "Wierzyciel żydowski w sporze ze Stanisławem Skurzkiewiczem o 16 zł długu z karty (1689)", [
        w(9, 1689, "Infidus Wydor Lejbowicz [Majer Lejbowicz?]", "Powód", "Dekret z 12 I 1689")
    ]),
    ("Jakub", "Lis", "", "Kraśnik / Budzyń", "Mieszkaniec w sprawach o spadek po Kieliance i zabrane dwie świnie (1689)", [
        w(9, 1689, "H. Iacobus Lis", "Powód", "Sprawy z Ewą Moszczyńską i Wojciechem Łapczyńskim"),
        w(11, 1689, "Iacobus Lis", "Strona sporu", "Sprawa z Łabęckimi")
    ]),
    ("Ewa", "Moszczyńska", "Moszczykówna?", "Kraśnik", "Pozwana przez Jakuba Lisa w sprawie po śp. Kieliance (1689)", [
        w(9, 1689, "H. Eua Moszczykówna [Moszczyńska?]", "Pozwana", "Dylacja z 12 I 1689")
    ]),
    ("Wojciech", "Łapczyński", "Łęcki?", "Kraśnik", "Pozwany przez Jakuba Lisa o zabranie dwóch świń ze szkody w pszenicy (1689)", [
        w(9, 1689, "H. Albertus Łapczyński [Łęcki?]", "Pozwany", "Sprawa z 14 I 1689")
    ]),
    ("Walenty", "Malaczewski", "Malarz?", "Kraśnik", "Ksiądz dochodzący zaległych czynszów rocznych od mieszczan kraśnickich (1689)", [
        w(10, 1689, "Ad. Rnd. Malaczewski [Malarz?] Dnus Praesbiter", "Powód (duchowny)", "Pozwy czynszowe")
    ]),
    ("Stanisław", "Łakowski", "", "Kraśnik", "Mieszkaniec pozwany o zaległy czynsz roczny przez ks. Malaczewskiego (1689)", [
        w(10, 1689, "H. Stanislaus Łakowski", "Pozwany", "Kontumacja czynszowa")
    ]),
    ("Adam", "Bęzik", "", "Kraśnik", "Mieszkaniec pozwany o zaległy czynsz roczny (1689)", [
        w(10, 1689, "Adamus Bęzik", "Pozwany", "Kontumacja czynszowa")
    ]),
    ("Wojciech", "Wardęga", "", "Kraśnik", "Mieszkaniec pozwany o zaległy czynsz roczny (1689)", [
        w(10, 1689, "Albertus Wardęga", "Pozwany", "Kontumacja czynszowa")
    ]),
    ("Anna", "Tokarzowa", "", "Kraśnik", "Mieszkanka pozwana o czynsz roczny (1689)", [
        w(10, 1689, "Anna Tokarzowa", "Pozwana", "Kontumacja czynszowa")
    ]),
    ("Agnieszka", "Zarzecka", "", "Kraśnik", "Mieszkanka pozwana o czynsz roczny (1689)", [
        w(10, 1689, "Agnes Zarzecka", "Pozwana", "Kontumacja czynszowa")
    ]),
    ("Marcin", "Siennicki", "Siewnicki?", "Kraśnik", "Mieszkaniec pozwany o czynsz roczny oraz o 13 zł długu przez Marynę Jankową (1689)", [
        w(10, 1689, "Marcinus Siennicki [Siewnicki?]", "Pozwany", "Pozwy czynszowe i dług 13 zł")
    ]),
    ("Wojciech", "Tokarczyk", "", "Kraśnik", "Zięć śp. Jakuba Smosnowskiego, w sporach z Paluchową, Bednarkiem i Janem Nowaczkiem (1689)", [
        w(10, 1689, "H. Albertus Tokarczyk", "Powód", "Sprawa z Paluchową z 20 I 1689"),
        w(23, 1689, "H. Albertus Tokarczyk", "Pozwany", "Dekret z Bednarkiem o czynsz dworski"),
        w(24, 1689, "F. Albertus Tokarczyk", "Powód", "Sprawa z Janem Nowaczkiem 14 III 1689")
    ]),
    ("Jakub", "Smosnowski", "", "Kraśnik", "Zmarły teść Wojciecha Tokarczyka (wzm. 1689)", [
        w(10, 1689, "nieboszczyk sławetny Jakub Smosnowski", "Teść powoda (zm.)", "Sprawa z Paluchową")
    ]),
    ("[N.N.]", "Paluchowa", "", "Kraśnik", "Mieszkanka pozwana przez Wojciecha Tokarczyka o dwie ćwierci żyta (1689)", [
        w(10, 1689, "H. Paluchowa", "Pozwana", "Sprawa z 20 I 1689")
    ]),
    ("Paweł", "Łożeński", "Łosieński?", "Kraśnik", "Pełnomocnik Maryny Jankowej alias Kraśnickiej przeciw Marcinowi Siennickiemu (1689)", [
        w(10, 1689, "H. Paulus Łosieński [Łożeński?]", "Pełnomocnik", "Sprawa o 13 zł")
    ]),
    ("Maryna", "Jankowa", "Kraśnicka", "Kraśnik", "Wierzycielka dochodząca 13 zł od Marcina Siennickiego (1689)", [
        w(10, 1689, "H. Maryna Jankowa als Kraśnicka", "Powódka", "Sprawa o 13 zł")
    ]),
    ("Andrzej", "Pieniążek", "Pieniżek?", "Kraśnik", "Mieszkaniec w sprawie z instancji Więczeszyna (1689)", [
        w(10, 1689, "H. Andreas Pieniżek [Pieniążek?]", "Pozwany", "Wpis z 20 I 1689")
    ]),
    ("[N.N.]", "Więczeszyn", "Wierzeszyn?", "Kraśnik", "Wnioskodawca w sprawie przeciw Andrzejowi Pieniążkowi (1689)", [
        w(10, 1689, "H. Więczeszyn [Wierzeszyn?]", "Powód", "Wpis z 20 I 1689")
    ]),
    ("Ewa", "Łuszczyńska", "", "Kraśnik", "Współpowódka z Jakubem Lisem przeciw Łabęckim (1689)", [
        w(11, 1689, "H. Eua Łuszczyńska", "Powódka", "Sprawa z Łabęckimi")
    ]),
    ("[N.N.]", "Łabęcki", "Łabędka?", "Kraśnik", "Pozwany przez Ewę Łuszczyńską i Jakuba Lisa (1689)", [
        w(11, 1689, "Łabęcki [Łabędka?]", "Pozwany", "Sprawa z 1689 r.")
    ]),
    ("Grzegorz", "Wolak", "", "Kraśnik", "Mieszkaniec pozwany z instancji Maryny Dziewiątczyny (1689)", [
        w(11, 1689, "H. Gregorius Wolak", "Pozwany", "Kontumacja 1689")
    ]),
    ("Maryna", "Dziewiątczyna", "Dziewiątkówna?", "Kraśnik", "Powódka przeciw Grzegorzowi Wolakowi (1689)", [
        w(11, 1689, "H. Maryna Dziewiątczyna [Dziewiątkówna?]", "Powódka", "Kontumacja Grzegorza Wolaka")
    ]),
    ("Jadwiga", "Piekarska", "Pietrzak?", "Kraśnik", "Mieszkanka występująca przeciw Wojciechowi Cudakowi o pobicie (1689)", [
        w(11, 1689, "H. Jadwiga Piekarska [Pietrzak?]", "Powódka", "Sprawa o pobicie")
    ]),
    ("Wojciech", "Cudak", "Dudek?", "Kraśnik", "Pozwany o pobicie w domu (1689)", [
        w(11, 1689, "H. Albertus Cudak [Dudek?]", "Pozwany", "Sprawa o pobicie")
    ]),
    ("Ewa Katarzyna", "Rączkowa", "", "Kraśnik", "Żona Jana Rączki, pobita kijem dębowym przez Bartłomieja Dudka (1689)", [
        w(11, 1689, "Ewa Katarzyna uczciwego Jana Rączki żona", "Poszkodowana", "Protestacja z 29 I 1689")
    ]),
    ("Jan", "Rączka", "", "Kraśnik", "Mąż Ewy Katarzyny obecny przy jej protestacji (1689)", [
        w(11, 1689, "uczciwy Jan Rączka", "Mąż poszkodowanej", "Protestacja z 29 I 1689")
    ]),
    ("Bartłomiej", "Dudek", "", "Kraśnik", "Obwiniony o pobicie Ewy Katarzyny Rączkowej kijem dębowym (1689)", [
        w(11, 1689, "Bartłomiej Dudek", "Obwiniony", "Protestacja z 29 I 1689")
    ]),
    ("Wawrzyniec", "Bieliński", "Reliński?", "Kraśnik", "Mieszkaniec skarżący Bartłomieja Rodzonka o pobicie żony w polu (1689)", [
        w(11, 1689, "H. Laurentius Bieliński [Reliński?]", "Powód", "Sprawa z 4 II 1689"),
        w(12, 1689, "Wawrzyniec Bieliński", "Powód", "Dokończenie sprawy 4 II 1689")
    ]),
    ("Bartłomiej", "Rodzonek", "", "Kraśnik", "Pozwany przez Wawrzyńca Bielińskiego o pobicie żony w polu (1689)", [
        w(11, 1689, "H. Bartholomaeus Rodzonek", "Pozwany", "Sprawa z 4 II 1689"),
        w(12, 1689, "Bartłomiej Rodzonek", "Pozwany", "Dokończenie sprawy 4 II 1689")
    ]),
    ("Józef", "Soból", "Kobylski?", "Kraśnik", "Mieszkaniec w sporze z Tomaszem Feleyczykiem o szkodę w bydle i siekierę (1689)", [
        w(12, 1689, "H. Iosephus Soból [Kobylski?]", "Powód", "Sprawa i dekret z 4–5 II 1689")
    ]),
    ("Agnieszka", "Sobólowa", "", "Kraśnik", "Żona Jana Sobóla stająca do przysięgi w sprawie przeciw Tomasza Feleyczykowi (1689)", [
        w(12, 1689, "Agnieszka Sobólowa", "Przysięgająca", "Dekret z 5 II 1689")
    ]),
    ("Jan", "Soból", "", "Kraśnik", "Mąż Agnieszki Sobólowej obecny przy dekrecie z Tomaszem Feleyczykiem (1689)", [
        w(12, 1689, "Jan Soból", "Strona sporu", "Dekret z 5 II 1689")
    ]),
    ("Tomasz", "Feleyczyk", "Felenko?", "Kraśnik", "Pozwany przez Sobólów o siekierę i szkodę w bydle (1689)", [
        w(12, 1689, "H. Thomas Feleyczyk [Felenko?]", "Pozwany", "Sprawa i dekret z 4–5 II 1689")
    ]),
    ("Łukasz", "Feley", "", "Kraśnik", "Wierzyciel 9 zł od Sobóla (1689)", [
        w(12, 1689, "Łukasz Feley", "Wierzyciel", "Dekret z 5 II 1689")
    ]),
    ("Maciej", "Pilaszkiewicz", "", "Kraśnik", "Starszy burmistrz kraśnicki, w którego domu odbyła się uroczysta elekcja 1689 r.", [
        w(13, 1689, "Famatus Mathias Pilaszkiewicz Consul Antiquus", "Starszy burmistrz", "Elekcja magistratu 7 II 1689")
    ]),
    ("Marcin", "Zamoyski", "", "Zamość / Kraśnik", "Ordynat zamoyski i kasztelan lwowski, z ramienia którego komisarze przeprowadzili elekcję (1689)", [
        w(13, 1689, "Illmus et Magnficus Dnus Martinus de Zamoście Zamoyski Castellanus Leopoliensis", "Ordynat / Zwierzchnik miasta", "Elekcja magistratu 7 II 1689")
    ]),
    ("Jakub Michał", "Łętowski", "", "Kraśnik (komisarz)", "Komisarz ordynata Marcina Zamoyskiego przewodniczący elekcji magistratu (1689)", [
        w(13, 1689, "Gnosus Dnus Iacobus Michael Łętowski", "Komisarz ordynata", "Elekcja magistratu 7 II 1689")
    ]),
    ("Franciszek", "Zaborowski", "", "Kraśnik (komisarz)", "Komisarz ordynata Marcina Zamoyskiego przewodniczący elekcji magistratu (1689)", [
        w(13, 1689, "Gnosus Dnus Franciscus Zaborowski", "Komisarz ordynata", "Elekcja magistratu 7 II 1689")
    ]),
    ("Grzegorz", "Gucki", "", "Kraśnik", "Rajca rezydent wybrany podczas elekcji 1689 r.", [
        w(13, 1689, "Famatus Gregorius Gucki Consul Residens", "Rajca rezydent", "Elekcja magistratu 7 II 1689")
    ]),
    ("Jan", "Węgrzynowicz", "", "Kraśnik", "Przysięgły poborca/egzekutor miejski zatwierdzony na elekcji 1689 r.", [
        w(13, 1689, "F. Ioannes Węgrzynowicz", "Egzekutor / Urzędnik", "Elekcja magistratu 7 II 1689")
    ]),
    ("Tomasz", "Dębicki", "Żebikowicz?", "Kraśnik", "Przysięgły poborca/egzekutor miejski zatwierdzony na elekcji 1689 r.", [
        w(13, 1689, "Thomas Dębicki [Żebikowicz?]", "Egzekutor / Urzędnik", "Elekcja magistratu 7 II 1689")
    ]),
    ("Szymon", "Różański", "Kosiński?", "Kraśnik", "Asesor sądów publicznych zatwierdzony na elekcji 1689 r.", [
        w(14, 1689, "S. Simon Różański [Kosiński?]", "Asesor", "Elekcja 7 II 1689")
    ]),
    ("Stanisław", "Skubiewicz", "", "Kraśnik", "Cechmistrz krawców (Sartorum) wybrany na elekcji 1689 r.", [
        w(14, 1689, "F. Stanislaus Skubiewicz", "Cechmistrz krawców (Sartorum)", "Elekcja cechmistrzów 7 II 1689")
    ]),
    ("Wojciech", "Krawczyk", "", "Kraśnik", "Sławetny mieszczanin skarżący o napaść na żonę Annę w kościele (1689)", [
        w(15, 1689, "Sławetny Wojciech Krawczyk", "Powód", "Protestacja z 22 II 1689")
    ]),
    ("Anna", "Krawczykowa", "", "Kraśnik", "Żona Wojciecha Krawczyka napadnięta w kościele (1689)", [
        w(15, 1689, "Anna małżonka Wojciecha Krawczyka", "Poszkodowana", "Protestacja z 22 II 1689")
    ]),
    ("Stanisław", "Kłopota", "Kłopot?", "Kraśnik", "Obwiniony o napaść w kościele oraz prowadzący inkwizycję przeciw Tomaszowi Dudkowi (1689)", [
        w(15, 1689, "Stanisław Kłopota [Kłopot?]", "Obwiniony", "Protestacja z 22 II 1689"),
        w(16, 1689, "Kłopota", "Wnioskodawca inkwizycji", "Inkwizycja 25 II 1689")
    ]),
    ("Regina", "Adamiakowa", "Adamowska?", "Kraśnik", "Obwiniona wraz ze Stanisławem Kłopotą o napaść w kościele (1689)", [
        w(15, 1689, "Regina sławetnego Adamowskiego [Adamiakowej?] żona", "Obwiniona", "Protestacja z 22 II 1689")
    ]),
    ("Tomasz", "Dudkowicz", "Dudek?", "Kraśnik", "Szewc kraśnicki pobity w łaźni przez Annę Łakowską (1689)", [
        w(15, 1689, "uczciwy Tomasz Dudkowicz Szewc", "Poszkodowany (szewc)", "Obdukcja z 25 II 1689"),
        w(16, 1689, "H. Thomas Dudek [Dudkowicz?]", "Pozwany", "Sprawa z Kłopotą i Krawczykiem")
    ]),
    ("Anna", "Łakowska", "", "Kraśnik", "Obwiniona o pobicie Tomasza Dudkowicza w łaźni oraz świadek w sprawie Kukliny (1689)", [
        w(15, 1689, "Anna Łakowska", "Obwiniona", "Obdukcja z 25 II 1689"),
        w(18, 1689, "H. Anna Łakowska", "Świadek", "Inkwizycja Jakubowej Kukliny")
    ]),
    ("Marcin", "Piekła", "Pukła?", "Kraśnik", "Świadek zeznający na rzecz Kłopoty przeciw Tomaszowi Dudkowi (1689)", [
        w(16, 1689, "H. Marcinus Piekła [Pukła?]", "Świadek", "Inkwizycja Kłopoty 25 II 1689")
    ]),
    ("Jędrzej", "Kucharski", "", "Kraśnik", "Drugi świadek na rzecz Kłopoty przeciw Tomaszowi Dudkowi (1689)", [
        w(16, 1689, "H. Andreas Kucharski", "Świadek", "Inkwizycja Kłopoty 25 II 1689")
    ]),
    ("Stanisław", "Krawczyk", "", "Kraśnik", "Powód przeciw Janowi Charchale i Piotrowi Stanisławczykowi o pobicie i 3 zł 15 gr (1689)", [
        w(16, 1689, "F. Stanislaus Krawczyk", "Powód", "Sprawy z 25 II 1689")
    ]),
    ("Jan", "Charchała", "Charchut?", "Kraśnik", "Pozwany przez Stanisława Krawczyka o pobicie (1689)", [
        w(16, 1689, "H. Ioannes Charchała [Charchut?]", "Pozwany", "Sprawa z 25 II 1689")
    ]),
    ("Piotr", "Stanisławczyk", "", "Kraśnik", "Pozwany przez Stanisława Krawczyka o 3 zł 15 gr długu (1689)", [
        w(16, 1689, "H. Petrus Stanisławczyk", "Pozwany", "Sprawa z 25 II 1689")
    ]),
    ("Wojciech", "Janaszkiewicz", "", "Kraśnik", "Mieszczanin w procesach ze Stanisławem Soleckim i Jakubową Kukliną o bójkę na ulicy (1689)", [
        w(16, 1689, "F. Albertus Janaszkiewicz", "Pozwany", "Sprawa ze Stanisławem Soleckim"),
        w(17, 1689, "F. Albertus Janaszkiewicz", "Powód / Pozwany", "Sprawa z Dudkiem i inkwizycja Kukliny"),
        w(18, 1689, "Janaszkiewicz", "Strona sporu", "Inkwizycja Kukliny"),
        w(19, 1689, "F. Albertus Janaszkiewicz", "Powód", "Sprawa z Kukliną i Sobólem 7 III 1689"),
        w(20, 1689, "F. Janaszkiewicz", "Strona dekretu", "Dekret z Kukliną 9 III 1689")
    ]),
    ("Jakubowa", "Kuklina", "", "Kraśnik", "Mieszczanka w głośnym sporze i bójce ulicznej z Wojciechem Janaszkiewiczem (1689)", [
        w(17, 1689, "H. Kuklina", "Wnioskodawczyni inkwizycji", "Inkwizycja z 2 III 1689"),
        w(18, 1689, "H. Kuklina", "Wnioskodawczyni", "Dalszy ciąg inkwizycji"),
        w(19, 1689, "H. Kuklina", "Pozwana", "Sprawa z 7 III 1689"),
        w(20, 1689, "H. Kuklina", "Strona dekretu", "Dekret z 9 III 1689")
    ]),
    ("Wojciech", "Łakowski", "Lisiecki?", "Kraśnik", "Pierwszy świadek w sprawie Jakubowej Kukliny przeciw Janaszkiewiczowi (1689)", [
        w(17, 1689, "H. Albertus Łakowski [Lisiecki?]", "Świadek", "Inkwizycja Kukliny 2 III 1689")
    ]),
    ("Stanisław", "Skubisz", "", "Kraśnik", "Drugi świadek w sprawie Jakubowej Kukliny przeciw Janaszkiewiczowi (1689)", [
        w(17, 1689, "Stanislaus Skubisz", "Świadek", "Inkwizycja Kukliny 2 III 1689")
    ]),
    ("Zofia", "Żurowska", "", "Kraśnik", "Czwarty świadek w sprawie Jakubowej Kukliny (1689)", [
        w(18, 1689, "H. Zofia Żurowska", "Świadek", "Inkwizycja Kukliny 2 III 1689")
    ]),
    ("Anna", "Rożkowa", "", "Kraśnik", "Żona Stanisława Rożka, piąty świadek w sprawie Jakubowej Kukliny (1689)", [
        w(18, 1689, "H. Anna Stanislai Rożkowa", "Świadek", "Inkwizycja Kukliny 2 III 1689")
    ]),
    ("Franciszek", "Słotwiński", "", "Kraśnik", "Szósty świadek w sprawie Jakubowej Kukliny (1689)", [
        w(18, 1689, "H. Franciscus Słotwiński", "Świadek", "Inkwizycja Kukliny 2 III 1689")
    ]),
    ("Szymon", "Rzeźnik", "Kuchta?", "Kraśnik", "Powód przeciw Tomaszowi Laskowiczowi o zniewagę (1689)", [
        w(19, 1689, "H. Rzeźnik [Kuchta?]", "Powód", "Sprawa z Laskowiczem")
    ]),
    ("Tomasz", "Laskowicz", "", "Kraśnik", "Pozwany przez Szymona Rzeźnika i Stanisława Paszykę o pobicie żony i zniewagę (1689)", [
        w(19, 1689, "H. Thomas Laskowicz", "Pozwany", "Sprawy z 2–7 III 1689")
    ]),
    ("Maciej", "Pliszka", "Plinga?", "Kraśnik", "Powód przeciw Stanisławowi Babiarczykowi o napaść (1689)", [
        w(19, 1689, "H. Mathias Plinga [Pliszka?]", "Powód", "Sprawa z 7 III 1689")
    ]),
    ("Stanisław", "Babiarczyk", "", "Kraśnik", "Pozwany przez Macieja Pliszkę oraz skazany na 2 grzywny i areszt za zniewagę Marcina Kępy i jego córki (1689)", [
        w(19, 1689, "H. Stanislaus Babiarczyk", "Pozwany", "Sprawa z 7 III 1689"),
        w(20, 1689, "Stanisław Babiarczyk", "Pozwany", "Inkwizycja Marcina Kępy"),
        w(21, 1689, "Stanislaus Babiarczyk", "Skazany", "Dekret z 9 III 1689")
    ]),
    ("Stanisław", "Paszyka", "", "Kraśnik", "Powód przeciw Tomaszowi Laskowiczowi i ławnikowi Tomaszowi Pieńkowiczowi (1689)", [
        w(19, 1689, "H. Stanislaus Paszyka", "Powód", "Sprawa z 7 III 1689"),
        w(22, 1689, "H. Paszyka", "Powód", "Sprawa z Tomaszem Pieńkowiczem")
    ]),
    ("Adam", "Pilaszkiewicz", "", "Kraśnik", "Powód przeciw Stanisławowi Skurzkiewiczowi o 13 zł z karty (1689)", [
        w(19, 1689, "F. Adamus Pilaszkiewicz", "Powód", "Sprawa z 7 III 1689")
    ]),
    ("Anna", "Olesiowa", "", "Kraśnik", "Świadek w sprawie Jakubowej Kukliny i Sobóla przeciw Janaszkiewiczowi (1689)", [
        w(20, 1689, "Anna Olesiowa", "Świadek", "Inkwizycja z 9 III 1689")
    ]),
    ("Marcin", "Kępa", "", "Kraśnik", "Powód wraz z córką Anną przeciw Stanisławowi Babiarczykowi oraz przeciw Sebastianowi Maziarczykowi (1689)", [
        w(20, 1689, "Martinus Kępa", "Wnioskodawca inkwizycji", "Inkwizycja z 9 III 1689"),
        w(21, 1689, "H. Martinus Kępa", "Powód", "Dekret z 9 III 1689"),
        w(22, 1689, "Kępa", "Powód", "Sprawa z Sebastianem Maziarczykiem")
    ]),
    ("Kazimierz", "Mejko", "Meyka?", "Kraśnik", "Świadek zeznający na rzecz Marcina Kępy o zajściu w kościele (1689)", [
        w(20, 1689, "H. Casimirus Mejka [Meyka?]", "Świadek", "Inkwizycja z 9 III 1689")
    ]),
    ("Anna", "Kępianka", "", "Kraśnik", "Córka Marcina Kępy, współpowódka przeciw Stanisławowi Babiarczykowi (1689)", [
        w(21, 1689, "Anna Filia Martini Kępa", "Powódka", "Dekret z 9 III 1689")
    ]),
    ("Franciszek", "Kwaśnik", "", "Kraśnik", "Świadek w sprawie Marcina Kępy przeciw Stanisławowi Babiarczykowi (1689)", [
        w(21, 1689, "H. Franciscus Kwaśnik", "Świadek", "Inkwizycja Marcina Kępy")
    ]),
    ("Agnieszka", "Półchłopkowa", "Babiarczykowa?", "Kraśnik", "Żona Adama Półchłopka, świadek w sprawie Marcina Kępy (1689)", [
        w(21, 1689, "H. Agnes H. Adami Półchłopek [Babiarczyk?] consors", "Świadek", "Inkwizycja Marcina Kępy")
    ]),
    ("Wojciech", "Pasiecki", "", "Kraśnik", "Świadek w sprawie Marcina Kępy (1689)", [
        w(21, 1689, "H. Albertus Pasiecki", "Świadek", "Inkwizycja Marcina Kępy")
    ]),
    ("Sebastian", "Maziarczyk", "", "Kraśnik", "Pozwany przez Marcina Kępę o 1 zł 24 gr długu (1689)", [
        w(22, 1689, "Sebastianus Maziarczyk", "Pozwany", "Dekret z 9 III 1689")
    ]),
    ("Tomasz", "Pieńkowicz", "", "Kraśnik", "Ławnik pozwany przez Stanisława Paszykę (1689)", [
        w(22, 1689, "F. Thomas Pieńkowicz Scabinus", "Pozwany (ławnik)", "Sprawa z 11 III 1689")
    ]),
    ("Majer", "Gołobek", "Półchłopek?", "Kraśnik", "Żyd kraśnicki skarżący Tomasza Pezyka o buty (1689)", [
        w(22, 1689, "Infidus Majer Gołobek [Półchłopek?]", "Powód", "Sprawa z 11 III 1689")
    ]),
    ("Tomasz", "Pezyk", "Perzyk?", "Kraśnik", "Pozwany przez Majera Gołobka o buty za szwagrem (1689)", [
        w(22, 1689, "H. Thomas Pezyk [Perzyk?]", "Pozwany", "Sprawa z 11 III 1689")
    ]),
    ("Zofia", "Charzewska", "Chmarowiczowa?", "Kraśnik", "Wierzycielka dochodząca przez pisarza Opalskiego 12 zł od Jana Świniarza (1689)", [
        w(22, 1689, "H. Zophia Charzewska [Chmarowiczowa?]", "Powódka", "Sprawa z 11 III 1689")
    ]),
    ("Jan", "Świniarz", "", "Kraśnik", "Dłużnik zobowiązany do zwrotu 12 zł Zofii Charzewskiej (1689)", [
        w(22, 1689, "H. Ioannes Świniarz", "Pozwany", "Dekret z 11 III 1689")
    ]),
    ("Jan", "Winiarz", "Wirius?", "Kraśnik", "Powód przeciw Jakubowi Smole o 28 gr i 2 zł 10 gr dopłaty (1689)", [
        w(22, 1689, "H. Ioannes Winiarz", "Powód", "Sprawa z 11 III 1689"),
        w(24, 1689, "H. Ioannes Winiarz [Wirius?]", "Powód", "Dekret z 14 III 1689")
    ]),
    ("Jakub", "Smoła", "", "Kraśnik", "Pozwany przez Jana Winiarza o 28 gr i dopłatę 2 zł 10 gr (1689)", [
        w(22, 1689, "H. Iacobus Smoła", "Pozwany", "Sprawa z 11 III 1689"),
        w(24, 1689, "H. Iacobus Smoła", "Pozwany", "Dekret z 14 III 1689")
    ]),
    ("[N.N.]", "Bednarek", "Bednarz?", "Kraśnik", "Powód przeciw Wojciechowi Tokarczykowi o 1 zł 24 gr czynszu dworskiego (1689)", [
        w(23, 1689, "H. Bednarek [Bednarz?]", "Powód", "Dekret z 11 III 1689")
    ]),
    ("Jan", "Nowaczek", "", "Kraśnik", "Pozwany przez Wojciecha Tokarczyka (1689)", [
        w(24, 1689, "Ioannes Nowaczek", "Pozwany", "Sprawa z 14 III 1689")
    ]),
    ("Maciej", "Putoń", "Puk?", "Kraśnik", "Pozwany z instancji Jana Złotnika (1689)", [
        w(24, 1689, "H. Mathias Putoń [Puk?]", "Pozwany", "Kontumacja z 14 III 1689")
    ]),
    ("Jan", "Złotnik", "", "Kraśnik", "Wierzyciel z instancji przeciw Maciejowi Putoniowi (1689)", [
        w(24, 1689, "Infidus Ioannes Złotnik", "Powód", "Kontumacja z 14 III 1689")
    ]),
    ("Jan", "Rycerz", "", "Kraśnik", "Pozwany z instancji Piotra Sulczaka (1689)", [
        w(24, 1689, "H. Ioannes Rycerz", "Pozwany", "Kontumacja z 14 III 1689")
    ]),
    ("Piotr", "Sulczak", "Łupczak?", "Kraśnik", "Wierzyciel z instancji przeciw Janowi Rycerzowi (1689)", [
        w(24, 1689, "Infidus Sulczak [Łupczak?]", "Powód", "Kontumacja z 14 III 1689")
    ]),
    ("Adam", "Półtorak", "", "Kraśnik", "Powód przeciw Wawrzyńcowi Krupskiemu (1689)", [
        w(24, 1689, "H. Adamus Półtorak", "Powód", "Sprawa z 14 III 1689")
    ]),
    ("Wawrzyniec", "Krupski", "", "Kraśnik", "Pozwany przez Adama Półtoraka (1689)", [
        w(24, 1689, "H. Laurentius Krupski", "Pozwany", "Sprawa z 14 III 1689")
    ]),
    ("Maciej", "Turzyński", "", "Kraśnik", "Zmarły testator zapisujący legat 40 zł na bracką skrzynkę kościoła kraśnickiego (wzm. 1689)", [
        w(25, 1689, "olim Mathias Turzyński", "Testator (zm.)", "Sprawa legatu 16 III 1689")
    ]),
    ("Szymon", "Olędzki", "Bielski?", "Olbięcin", "Mieszkaniec Olbięcina spłacający legat 40 zł po śp. Macieju Turzyńskim (1689)", [
        w(25, 1689, "H. Simon Olędzki [Bielski?] de Villa Olbięcin", "Spłacający legat", "Rezygnacja z 16 III 1689")
    ]),
    ("Katarzyna", "Olędzka", "", "Olbięcin", "Żona Szymona Olędzkiego z Olbięcina, współstrona rezygnacji legatu 40 zł (1689)", [
        w(25, 1689, "Catharina Consors Simonis Olędzki", "Współstrona rezygnacji", "Rezygnacja z 16 III 1689")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    add_or_merge(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part1.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j25_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Imię", "Wariant nazwiska", "Miejsce zamieszkania",
        "Funkcja / Rola / Kontekst", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p.get("wariant_nazwiska", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", 0),
        ])

print(f"Zapisano gen_data_j25_part1.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
