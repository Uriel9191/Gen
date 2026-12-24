import csv
import json

with open("gen_data_j23_part8.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1680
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
    ("Kazimierz", "Różyński", "Rozyński", "Kraśnik", "Nowy mieszczanin (Jus Civile 1680), uczestnik sporów sądowych", [
        w(201, 1680, "Casimirus Rozyński", "Nowy mieszczanin", "Jus Civile"),
        w(202, 1680, "Casimirus Rozyński", "Powód", "Spór o poswarek"),
        w(204, 1680, "Casimirus Rozyński", "Protestujący", "Przeciwko M. Skrzypkowi"),
        w(205, 1680, "Casimirus Rozyński", "Powód", "Spór z Pawłem Różyńskim"),
        w(206, 1680, "Casimirus Rozyński", "Powód", "Dekret o kalumnię"),
        w(208, 1680, "Casimirus Rozyński", "Powód / Protestujący", "Spór ze Skrzypkiem")
    ]),
    ("Wojciech", "Chudzik", "[Kudzik?]", "Kraśnik", "Nowy mieszczanin (Jus Civile 1680)", [
        w(201, 1680, "Albertus Chudzik [lub Kudzik?]", "Nowy mieszczanin", "Jus Civile")
    ]),
    ("Felix", "Żyd", "", "Kraśnik", "Obywatel kraśnicki, wierzyciel (1680)", [
        w(201, 1680, "Felix Judeus", "Aresztujący / Protestujący", "Areszt na szkapę przeciw J. Lisowi"),
        w(216, 1680, "Felix Judeus", "Protestujący", "Przeciw W. Połowniakowi")
    ]),
    ("Bałorowska", "(nieznana z imienia)", "[Białorowska?]", "Kraśnik", "Dłużniczka w sprawie aresztu szkapy (1680)", [
        w(201, 1680, "Bałorowska [lub Białorowska?]", "Wzmiankowana", "Szkapa w areszcie")
    ]),
    ("Jakub", "Lis", "", "Kraśnik", "Dłużnik w sprawie Żyda Feliksa (1680)", [
        w(201, 1680, "Jakub Lis", "Dłużnik", "Areszt na szkapę")
    ]),
    ("Jakub", "Sosnowski", "", "Kraśnik", "Sługa przysięgły radziecki i ratuszny (1680)", [
        w(201, 1680, "Jakub Sosnowski", "Sługa radziecki", "Relacja z protestacji Feliksa"),
        w(212, 1680, "Jakub Sosnowski", "Sługa radziecki", "Pozew na Zychowicza"),
        w(220, 1680, "Jakub Sosnowski", "Świadek (sługa ratuszny)", "Zeznanie w sprawie Chaima"),
        w(221, 1680, "Jakub Sosnowski", "Sługa przysięgły", "Relacja w sprawie Pankowej")
    ]),
    ("Jan", "Barankiewicz", "", "Kraśnik", "Burmistrz i rajca kraśnicki (1680)", [
        w(202, 1680, "Jan Barankiewicz Burmistrz", "Burmistrz", "Laudum Publicum o pogłównem"),
        w(209, 1680, "Jan Barankiewicz Burmistrz", "Burmistrz", "Deputacja na wizję szkody"),
        w(219, 1680, "Joannes Barankiewicz Consul", "Rajca", "Relacja z oględzin ogrodu")
    ]),
    ("Tomasz", "Puczkiewicz", "", "Kraśnik", "Egzaktor pogłównego wybrany na sesji publicznej (1680)", [
        w(202, 1680, "Thomas Puczkiewicz", "Egzaktor pogłównego", "Szacunek regestru 100 złp")
    ]),
    ("Stanisław", "Gryniewicz", "[Gryniewic?]", "Kraśnik", "Egzaktor pogłównego wybrany na sesji publicznej (1680)", [
        w(202, 1680, "Stanisław Gryniewicz [lub Gryniewic?]", "Egzaktor pogłównego", "Szacunek regestru 100 złp")
    ]),
    ("Paweł", "Różyński", "Rozyński", "Kraśnik", "Mieszczanin, uczestnik sporów sądowych (1680)", [
        w(202, 1680, "Paulus Rozyński", "Powód", "Spór z S. Kurzawczykiem"),
        w(203, 1680, "Paweł Różyński", "Powód / Poręczyciel", "Fide Jussio z Kurzawczykiem"),
        w(205, 1680, "Paulus Rozyński", "Pozwany", "Spór z Kazimierzem Różyńskim"),
        w(206, 1680, "Paweł Różyński", "Skazany", "6 grzywien / areszt na Bramie"),
        w(210, 1680, "Paulus Rozyński", "Protestujący", "Przeciw W. Tokarczykowi"),
        w(221, 1680, "Paulus Rozyński", "Powód", "Spór z Z. Pankową")
    ]),
    ("Sebastian", "Kurzawczyk", "", "Kraśnik", "Pozwany o poswarek przez Pawła Różyńskiego (1680)", [
        w(202, 1680, "Sobestian Kurzawczyk", "Pozwany", "Spór o słowa na żonę"),
        w(203, 1680, "Sobestian Kurzawczyk", "Pozwany / Poręczyciel", "Dekret i Fide Jussio")
    ]),
    ("Maciej", "Skrzypek", "[Skrzypczak?]", "Kraśnik", "Pozwany o pobicie i obelgi przez Kazimierza Różyńskiego (1680)", [
        w(204, 1680, "Mathias Skrzypek [lub Skrzypczak?]", "Pozwany", "Protestacja K. Różyńskiego"),
        w(208, 1680, "Mathias Skrzypek", "Pozwany", "Spór i protestacje o obelgi")
    ]),
    ("Marcin", "Corgi", "[Korgi?]", "Kraśnik", "Świadek przy zajściu w domu Różyńskiego (1680)", [
        w(204, 1680, "Marcin Corgi [lub Korgi?]", "Świadek", "Zajście przy obiedzie")
    ]),
    ("Stanisław", "Różyński", "Rozyński", "Kraśnik", "Nowy mieszczanin (Jus Civile 1680)", [
        w(204, 1680, "Stanislaus Rozyński", "Nowy mieszczanin", "Jus Civile")
    ]),
    ("Grzegorz", "Świetrykowski", "[Świetrychowski?]", "Kraśnik", "Nowy mieszczanin (Jus Civile 1680)", [
        w(204, 1680, "Gregorius Swietrykowski [lub Swietrychowski?]", "Nowy mieszczanin", "Jus Civile")
    ]),
    ("Marcin", "Sztarski", "", "Kraśnik", "Rajca kraśnicki (1680–1681)", [
        w(204, 1680, "Martinus Sztarski", "Rajca", "Relacja w sprawie sukni"),
        w(205, 1680, "Martinus Sztarski", "Rajca", "Dokończenie relacji"),
        w(219, 1680, "Martinus Sztarski Consul", "Rajca", "Wizja ogrodu Ćwikły"),
        w(221, 1681, "Martinus Sztarski Juratus", "Rajca", "Wzmiankowany w protestacji")
    ]),
    ("Wawrzyniec", "Chichanowski", "[Ciechanowski?]", "Kraśnik", "Strona w sprawie o suknię u Żyda Baluma (1680)", [
        w(204, 1680, "Laurentius Chichanowski [lub Ciechanowski?]", "Wnoszący", "Sprawa sukni po Kielianku"),
        w(205, 1680, "Laurentius Chichanowski", "Wnoszący", "Dokończenie relacji")
    ]),
    ("Kielianek", "(nieznany z imienia)", "", "Kraśnik", "Zmarły mieszczanin, którego suknia była w sporze (przed 1680)", [
        w(204, 1680, "Kielianek", "Zmarły", "Suknia na schowaniu")
    ]),
    ("Balum", "Żyd", "[Balma?]", "Kraśnik", "Przechowujący suknię w sprawie Chichanowskiego (1680)", [
        w(204, 1680, "Balum [lub Balma?] Judeus", "Pozwany", "Sprawa sukni")
    ]),
    ("Wasiel", "Łopowicz", "[Popowicz?]", "Kraśnik", "Kładący areszt na 10 złp u Żyda (1680)", [
        w(205, 1680, "Wasiel Łopowicz [lub Popowicz?]", "Aresztujący", "Areszt na 10 złp")
    ]),
    ("Heliaszowii", "(nieznany z imienia)", "[Heliasconii?]", "Kraśnik", "Powód w sprawie o pokradzione rzeczy przeciw Popowiczowi (1680)", [
        w(206, 1680, "Heliasconii [lub Heliaszowii?]", "Powód", "Spór o rzeczy")
    ]),
    ("Kacper", "Popowicz", "", "Kraśnik", "Pozwany o pokradzione rzeczy, skierowany na przysięgę (1680)", [
        w(206, 1680, "Caspar Popowicz", "Pozwany", "Przysięga przed plebanem")
    ]),
    ("Kazimierz", "Baszkowski", "[Paszkowski?]", "Kraśnik", "Mieszczanin, uczestnik sporów z ławnikami i Żydem Szmulem (1680)", [
        w(206, 1680, "Casimirus Paszkowski [lub Baszkowski?]", "Pozwany", "Protestacja ławników"),
        w(212, 1680, "Casimirus Baszkowski", "Pozwany", "Spór z Żydem Szmulem"),
        w(213, 1680, "Casimirus Baszkowski", "Pozwany", "Wyrok w sprawie pobicia")
    ]),
    ("Maciej", "Rymarczyk", "[Rymarzyk?]", "Kraśnik", "Pozwany o 2 korce pszenicy i pieniądze (1680)", [
        w(207, 1680, "Matias Rymarzyk [lub Rymarczyk?]", "Pozwany", "2 korce pszenicy")
    ]),
    ("Krzysztof", "Pryszbak", "[Przybak?]", "Kraśnik", "Powód o szkodę w pasieniu koni i zbożu (1680)", [
        w(207, 1680, "Christophorus Prysbak [lub Przybak?]", "Powód", "Szkoda w pasieniu koni")
    ]),
    ("Grzegorz", "Peryba", "[Periba?]", "Kraśnik", "Pozwany przez Krzysztofa Pryszbaka o szkodę w zbożu (1680)", [
        w(207, 1680, "Gregorius Periba [lub Peryba?]", "Pozwany", "Oszacowanie szkody")
    ]),
    ("Wojciech", "Łasa", "[Lasa?]", "Kraśnik", "Dłużnik (2 floreny) i uczestnik reprotestacji o pobór wybraniecki (1680)", [
        w(208, 1680, "Albertus Lasa [lub Łasa?]", "Kontumax", "Dług 2 floreny"),
        w(216, 1680, "Albertus Łasa", "Reprotestujący", "Pobór wybraniecki")
    ]),
    ("Jakub", "Lisek", "[Lisak?]", "Kraśnik", "Kontumax w sprawie o zastaw rzeczy (1680)", [
        w(208, 1680, "Jacobus Lisek [lub Lisak?]", "Kontumax", "Zastaw rzeczy")
    ]),
    ("Jakub", "Choczanowski", "[Goczanowski?]", "Kraśnik", "Deputowany z ramienia burmistrza na wizję szkody (1680)", [
        w(209, 1680, "Jakub Choczanowski [lub Goczanowski?]", "Deputowany urzędowy", "Wizja szkody w grochu")
    ]),
    ("Sebastian", "Piekiewicz", "[Piechiewicz?]", "Kraśnik", "Poszkodowany w połowie zagonu grochu (1680)", [
        w(209, 1680, "Sobestian Piekiewicz [lub Piechiewicz?]", "Poszkodowany", "Wizja szkody w grochu")
    ]),
    ("Mosko", "Łopowicz Żyd", "[Kopowicz?]", "Kraśnik", "Obywatel kraśnicki przedkładający płaszcz cygański do taksy (1680)", [
        w(209, 1680, "Mosko Łopowicz [lub Kopowicz?] Judeus", "Przedkładający zastaw", "Taxa płaszcza na 8 złp")
    ]),
    ("Wawrzyniec", "Tokarczyk", "[Tokarski?]", "Kraśnik", "Pozwany o najście domu i zelżywe słowa przez P. Różyńskiego (1680)", [
        w(210, 1680, "Laurentius Tokarczyk [lub Tokarski?]", "Pozwany", "Najście domu Różyńskiego")
    ]),
    ("Łukasz", "Filipowicz", "", "Kluczkowice [Muszkowichow?]", "Uczestnik bójki czeladników w kompanii wrocławskiej (1680)", [
        w(210, 1680, "Lucas Filipowic de Kluczkowic [lub Muszkowichow?]", "Protestujący / Pozwany", "Kompania wrocławska")
    ]),
    ("Rafał", "Bzowka", "[Bzowski?]", "Blika [?]", "Uczestnik bójki czeladników w kompanii wrocławskiej (1680)", [
        w(210, 1680, "Raphael Bzowka [lub Bzowski?] de Blika", "Pozwany / Protestujący", "Kompania wrocławska")
    ]),
    ("Moszko", "Żyd", "[Choszki?]", "Kraśnik", "Powód w sprawie przeciw Wojciechowi Mularzowicowi (1680)", [
        w(211, 1680, "Moszko [lub Choszki?] Judeus", "Powód", "Dylacja z Mularzowicem")
    ]),
    ("Wojciech", "Mularzowic", "", "Kraśnik", "Pozwany w sprawie Żyda Moszka (1680)", [
        w(211, 1680, "Albertus Mularzowic", "Pozwany", "Sprawa z Żydem Moszkiem")
    ]),
    ("Stanisław", "Nawrocki", "[Kawrocki?]", "Kraśnik", "Obwiniony w sprawie raty podatkowej pospólstwa, za którego ręczono (1680)", [
        w(211, 1680, "Stanislaus Nawrocki [lub Kawrocki?]", "Inculpatus", "Fide Jussio podatkowe")
    ]),
    ("Sebastian", "Bałuszowic", "", "Kraśnik", "Poręczyciel (Fide Jussio) za Stanisława Nawrockiego (1680)", [
        w(211, 1680, "Sobestian Bałuszowic", "Poręczyciel", "Rękojmia podatkowa")
    ]),
    ("Jan", "Grymowicz", "", "Kraśnik", "Poręczyciel (Fide Jussio) za Stanisława Nawrockiego (1680)", [
        w(211, 1680, "Jan Grymowicz", "Poręczyciel", "Rękojmia podatkowa")
    ]),
    ("Stanisław", "Grymowicz", "", "Kraśnik", "Poręczyciel (Fide Jussio) za Stanisława Nawrockiego (1680)", [
        w(211, 1680, "Stanisław Grymowicz", "Poręczyciel", "Rękojmia podatkowa")
    ]),
    ("Wojciech", "Kominkowic", "", "Kraśnik", "Poręczyciel podatkowy i świadek w sprawie Zychowicza (1680)", [
        w(211, 1680, "Wojciech Kominkowic", "Poręczyciel", "Rękojmia za Nawrockiego"),
        w(215, 1680, "Albertus Kominkowic", "Świadek", "Zeznanie w sprawie Zychowicza")
    ]),
    ("Elżbieta", "Kubicowa", "[Kubikowa?]", "Kraśnik", "Powódka przeciwko Józefowi Grochowi o poswarek (1680)", [
        w(211, 1680, "Elisabetha Kubicowa [lub Kubikowa?]", "Powódka", "Wyrok pod 10 grzywnami")
    ]),
    ("Józef", "Groch", "", "Kraśnik", "Pozwany przez Elżbietę Kubicową o poswarek (1680)", [
        w(211, 1680, "Josephus Groch", "Pozwany", "Nakaz zgody pod 10 grzywnami")
    ]),
    ("Stanisław", "Roszka", "[Reszka?]", "Kraśnik", "Przedmieszczanin kładący areszt na sól w komorze (1680)", [
        w(211, 1680, "Stanisław Roszka [lub Reszka?]", "Aresztujący", "Areszt na sól w komorze")
    ]),
    ("Betek", "Żyd", "[Berek?]", "Kraśnik", "Właściciel wozu soli objętego aresztem (1680)", [
        w(211, 1680, "Betek [lub Berek?]", "Właściciel towaru", "Wóz soli w areszcie")
    ]),
    ("Kazimierz", "Zamorski", "[Zamostki?]", "Kraśnik", "Protestujący przeciwko Żydowi Pelasowi (1680)", [
        w(212, 1680, "K. Zamorski [lub Zamostki?]", "Protestujący", "Niewykonanie dekretu")
    ]),
    ("Pelas", "Żyd", "[Selas?]", "Kraśnik", "Pozwany przez Kazimierza Zamorskiego (1680)", [
        w(212, 1680, "Pelas [lub Selas?] Judeus", "Pozwany", "Protestacja Zamorskiego")
    ]),
    ("Smul", "Żyd", "Szmul, [Sołka?], [Żółkiewki?]", "Kraśnik", "Obywatel kraśnicki, wierzyciel i powód w licznych sprawach (1680)", [
        w(212, 1680, "Smul de Solka [lub Żółkiewki?] Judeus", "Powód", "Spór z Baszkowskimi"),
        w(213, 1680, "Smul Judeus", "Powód", "Wyrok w sprawie pobicia (3 złp)"),
        w(214, 1680, "Smul Judeus", "Powód", "Sprawa o beczkę śledzi"),
        w(215, 1680, "Smul Judeus", "Powód", "Dekret z apelacją do Zamku"),
        w(219, 1680, "Smul Judeus", "Powód", "Dług 16 złp za miód od Truski")
    ]),
    ("Zuzanna", "Pankowa", "[Pańkowa?]", "Kraśnik", "Wdowa, świadek przysięgły i pozwana przez P. Różyńskiego (1680)", [
        w(212, 1680, "Zuzanna Pankowa [lub Pańkowa?] Vidua", "Świadek", "Zeznanie dla Szmula Żyda"),
        w(221, 1680, "Zuzanna Pankowa", "Kontumax", "Pozwana przez P. Różyńskiego")
    ]),
    ("Wawrzyniec", "Zychowicz", "", "Kraśnik", "Mieszczanin, uczestnik bójki z Tomaszem Koczanowskim (1680)", [
        w(212, 1680, "Laurentius Zychowicz", "Kontumax", "Pobicie pod Ratuszem"),
        w(214, 1680, "Laurentius Zychowic", "Pozwany", "Świadectwo krawca Bączka"),
        w(215, 1680, "Laurentius Zychowic", "Pozwany", "Zeznania Kominkowica i Dębikowej"),
        w(216, 1680, "Laurentius Zychowic", "Powód", "Kontumacja na Koczanowskiego")
    ]),
    ("Tomasz", "Koczanowski", "", "Kraśnik", "Cechmistrz kuśnierski, uczestnik sporu z Zychowiczem i Żydem Pasternakiem (1680)", [
        w(212, 1680, "Thomas Koczanowski", "Powód", "Spór z W. Zychowiczem"),
        w(214, 1680, "Thomas Koczanowski", "Powód", "Spór o pobicie"),
        w(215, 1680, "Thomas Koczanowski", "Powód", "Zeznania przeciwko niemu"),
        w(216, 1680, "ArchiMagister Thomas [Koczanowski]", "Cechmistrz kuśnierski", "Protestacja przeciw Pasternakowi")
    ]),
    ("Zborowski", "(nieznany z imienia)", "", "Kraśnik (szlachcic)", "Szlachcic oskarżający M. Mikołajowskiego o kradzież futer (1680)", [
        w(213, 1680, "Gnosus Dominus Zborowski", "Powód", "Kradzież sukni filozowej i sobolowej")
    ]),
    ("Maciej", "Mikołajowski", "[Mikulski?]", "Kraśnik", "Oskarżony o kradzież sukni szlacheckiej, skazany na przysięgę z 6 świadków (1680)", [
        w(213, 1680, "Mathias Mikołajowski [lub Mikulski?]", "Obwiniony", "Przysięga oczyszczająca")
    ]),
    ("Marcin", "Bączek", "[Bączak?]", "Popkowice", "Krawiec z Popkowic, świadek w sprawie Zychowicza z Koczanowskim (1680)", [
        w(214, 1680, "Martinus Bączek [lub Bączak?] z Popkowic", "Świadek (krawiec)", "Opis bójki przy ulicy")
    ]),
    ("Jan", "Kołodziej", "[Kudrelik?]", "Kraśnik", "Pozwany przez Żyda Szmula o zapłatę za beczkę śledzi (1680)", [
        w(214, 1680, "Joannes Kołodziej [lub Kudrelik?]", "Pozwany", "Spór o beczkę śledzi"),
        w(215, 1680, "Joannes Kołodziej", "Apelujący", "Apelacja do Sądu Zamkowego")
    ]),
    ("Anna", "Dębikowa", "[Dubikowa?]", "Kraśnik", "Wdowa, świadek w sprawie Zychowicza z Koczanowskim (1680)", [
        w(215, 1680, "Anna Dębikowa [lub Dubikowa?] Vidua", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Sebastian", "Różyński", "Rozyński", "Kraśnik", "Protestujący przeciwko ławnikowi Sebastianowi Grabowcowi (1680)", [
        w(215, 1680, "Sobestianus Rozyński", "Protestujący", "Przeciw S. Grabowcowi")
    ]),
    ("Sebastian", "Grabowiec", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1680)", [
        w(215, 1680, "Sobestianus Grabowiec Scab. Jur.", "Ławnik (pozwany)", "Protestacja S. Różyńskiego")
    ]),
    ("Andrzej", "Płonik", "[Płonek?]", "Kraśnik", "Nowy mieszczanin (Jus Civile 1680)", [
        w(216, 1680, "Andreas Płonik [lub Płonek?]", "Nowy mieszczanin", "Jus Civile")
    ]),
    ("Tomasz", "Oparowski", "[Opatowski?]", "Kraśnik", "Uczestnik sporów o pobór wybraniecki i szkody w ogrodzie (1680)", [
        w(216, 1680, "Thomas Oparowski [lub Opatowski?]", "Pozwany", "Reprotestacja W. Łasy"),
        w(218, 1680, "Thomas Oparowski", "Powód / Protestujący", "Spór z M. Ćwikłą o ogród"),
        w(219, 1680, "Thomas Oparowski", "Pozwany", "Kontrprotestacja Ćwikły")
    ]),
    ("Walenty", "Połowniak", "[Połownik?]", "Kraśnik", "Pozwany przez Żyda Feliksa o pobicie (1680)", [
        w(216, 1680, "Valentinus Połowniak [lub Połownik?]", "Pozwany", "Spór przy koniu")
    ]),
    ("Pasternak", "Żyd", "", "Kraśnik", "Pozwany przez cech kuśnierski o skup skórek (1680)", [
        w(216, 1680, "Pasternak Judeus", "Pozwany", "Protestacja cechu kuśnierskiego")
    ]),
    ("Dorota", "Chrzelowska", "[Chrzelewska?]", "Kraśnik (szlachcianka)", "Szlachcianka, małżonka Jana Chrzelowskiego (1680)", [
        w(217, 1680, "Nobilis Dorothea Chrzelowska [lub Chrzelewska?]", "Protestująca", "Wpis szlachecki")
    ]),
    ("Jan", "Chrzelowski", "", "Kraśnik (szlachcic)", "Szlachcic, mąż Doroty Chrzelowskiej (1680)", [
        w(217, 1680, "Nobilis Joannes Chrzelowski", "Mąż protestującej", "Wpis szlachecki")
    ]),
    ("Maciej", "Płonik", "[Płonka?]", "Kraśnik", "Przedmieszczanin kładący trojaki areszt na piwnicę (1680)", [
        w(218, 1680, "Mathias Płonik [lub Płonka?]", "Aresztujący", "Areszt na piwnicę")
    ]),
    ("Jadwiga", "Kudrelówna", "", "Kraśnik", "Powódka przeciw Zofii Skłocotównie o nieuczciwe masło (1680)", [
        w(218, 1680, "Hedwigis Judica Kudrelowna", "Powódka", "Spór o masło na rynku")
    ]),
    ("Zofia", "Skłocotówna", "[Słokotówna?]", "Kraśnik", "Pozwana o sprzedaż nieuczciwego masła (1680)", [
        w(218, 1680, "Sophia Skłocotowna [lub Słokotowna?]", "Pozwana", "Spór o masło na rynku")
    ]),
    ("Katarzyna", "Paszkowska", "", "Kraśnik", "Żona Kazimierza Paszkowskiego, kontumax (1680)", [
        w(218, 1680, "Catherina Paszkowska", "Kontumax", "Wpis sądowy")
    ]),
    ("Maciej", "Ćwiklina", "Ćwikła, Ćwiklik", "Kraśnik", "Uczestnik sporu sąsiedzkiego z Tomaszem Oparowskim (1680)", [
        w(218, 1680, "Mathias Cwikła [lub Cwiklik?]", "Pozwany", "Szkoda w ogrodzie"),
        w(219, 1680, "Mathias Cwikła", "Protestujący", "Oskarżenie córki o kradzież pereł")
    ]),
    ("Jakub", "Truska", "[Trusko?]", "Kraśnik", "Pozwany przez Żyda Szmula o dług 16 złp za miód (1680)", [
        w(219, 1680, "Jakób Truska [lub Trusko?]", "Pozwany", "Nakaz zapłaty 6 złp")
    ]),
    ("Jan", "Gładyszowic", "", "Kraśnik", "Powód przeciwko Wojciechowi Staniszowicowi o zniesławienie (1680)", [
        w(219, 1680, "Joannes Gładyszowic", "Powód", "Zarzut nieprawego łoża")
    ]),
    ("Wojciech", "Staniszowic", "[Stanisławowic?]", "Kraśnik", "Pozwany przez Jana Gładyszowica o zniesławienie (1680)", [
        w(219, 1680, "Albertus Staniszowic [lub Stanisławowic?]", "Pozwany", "Spór o zniesławienie")
    ]),
    ("Chaim", "Rzeźnik Żyd", "", "Kraśnik", "Żydowski rzeźnik pobity na Podgórzu przez Kunaszka (1680)", [
        w(220, 1680, "Chaim Rzeźnik Judeus", "Poszkodowany", "Inkwizycja pobicia o podymne"),
        w(221, 1680, "Chaim Rzeźnik Judeus", "Powód", "Dekret z apelacją do Zamku")
    ]),
    ("Wawrzyniec", "Dudkowski", "", "Kraśnik", "Przedmieszczanin, świadek pobicia Żyda Chaima (1680)", [
        w(220, 1680, "Wawrzyniec Dudkowski", "Świadek", "Zeznanie na rzecz Chaima")
    ]),
    ("Kunaszek", "(nieznany z imienia)", "", "Kraśnik", "Pozwany o pobicie Żyda Chaima podczas poboru podymnego (1680)", [
        w(220, 1680, "Kunaszek", "Sprawca pobicia", "Inkwizycja o podymne"),
        w(221, 1680, "Kunaszek", "Skazany / Apelujący", "Wyrok z apelacją")
    ]),
    ("Jadwiga", "Zamieszała", "[Zamieszańska?]", "Kraśnik", "Świadek pobicia Żyda Chaima przez Kunaszka (1680)", [
        w(220, 1680, "Jadwiga Zamieszała [lub Zamieszańska?]", "Świadek", "Zeznanie pod sumieniem")
    ]),
    ("Zofia", "Skrzypkowa", "", "Kraśnik", "Świadek pobicia Żyda Chaima przez Kunaszka (1680)", [
        w(220, 1680, "Zophia Skrzypkowa", "Świadek", "Zeznanie pod sumieniem")
    ]),
    ("Tomasz", "Pajączkowski", "", "Kraśnik", "Protestujący przeciwko Marcinowi/Martinie Sztarskiej (1681)", [
        w(221, 1681, "Thomas Paiączkowski", "Protestujący", "Wpis z 3 II 1681")
    ]),
    ("Martina", "Sztarska", "", "Kraśnik", "Żona rajcy Marcina Sztarskiego, pozwana w protestacji (1681)", [
        w(221, 1681, "Martina Sztarska", "Pozwana", "Protestacja Pajączkowskiego")
    ]),
    ("Ferch", "Kapłan Żyd", "[Ferchen?]", "Kraśnik", "Oskarżyciel Macieja Kępki o grabież rzeczy podczas pożaru Kraśnika (1679)", [
        w(222, 1679, "Ferch [lub Ferchen?] Kapłan Judeus", "Powód", "Grabież pożarowa na 70 złp"),
        w(223, 1679, "Ferch Judeus", "Powód", "Rozprawa kryminalna"),
        w(224, 1679, "Ferch Judeus", "Powód", "Zasądzone odszkodowanie"),
        w(225, 1679, "Ferch Judeus", "Powód", "Zakończenie dekretu")
    ]),
    ("Dorota", "Frużyna", "[Pruszyna?]", "Kraśnik", "Współoskarżycielka i poszkodowana w procesie Macieja Kępki (1679)", [
        w(222, 1679, "Dorota Frużyna [lub Pruszyna?]", "Powódka", "Sprawa pożarowa"),
        w(223, 1679, "Frużyna", "Powódka", "Skarga na niesłuszne posądzenie"),
        w(224, 1679, "Frużyna", "Powódka", "Niewinnie turbowana"),
        w(225, 1679, "Frużyna", "Powódka", "5 grzywien odszkodowania")
    ]),
    ("Maciej", "Kempka", "Kępka", "Kraśnik (Przedmieście)", "Skazany w procesie kryminalnym o grabież w czasie pożaru miasta (1679)", [
        w(222, 1679, "Mathias Kempka", "Obwiniony", "Kradzież podczas pożaru Kraśnika"),
        w(223, 1679, "Kempka", "Obwiniony", "Obrona o znalezieniu rzeczy na ulicy"),
        w(224, 1679, "Kempka", "Skazany", "100 grzywien, 4 niedziele więzienia, odkupienie gardła"),
        w(225, 1679, "Kempka", "Skazany", "5 grzywien dla Frużyny, wosk do szpitalów")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, rec in enumerate(gen_data, start=1):
    rec["lp"] = idx

with open("gen_data_j23_part9.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part9.json ({len(gen_data)} unikalnych profili) oraz zaktualizowano CSV.")
