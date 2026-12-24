import csv
import json

with open("gen_data_j24_part8.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1759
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
    ("Jan", "Gajczyk", "", "Kraśnik", "Świadek zeznający w sprawie siania na ćwierci przez Andrzeja Piotrowczyka (1759)", [
        w(201, 1759, "Honestus Joannes Gajczyk", "Świadek", "Zeznanie z 23 V 1759")
    ]),
    ("Andrzej", "Piotrowczyk", "", "Kraśnik", "Mieszczanin posądzony o sianie na ćwierci oraz szwagier Andrzeja Kosa w proteście o bydło i świnie (1759)", [
        w(201, 1759, "Andrzej Piotrowczyk", "Siejący na ćwierci", "Zeznanie Jana Gajczyka"),
        w(207, 1759, "Andrzej Piotrowczyk", "Szwagier / Strona protestu", "Protest z Andrzejem Kosem")
    ]),
    ("Bartłomiej", "Cekey", "", "Kraśnik", "Mieszczanin pytający Andrzeja Piotrowczyka o sianie na ćwierci (1759)", [
        w(201, 1759, "Bartłomiej Cekey", "Wspomniany", "Zeznanie Jana Gajczyka")
    ]),
    ("Bartłomiej", "Kilianek", "", "Kraśnik", "Mieszczanin pytający Andrzeja Piotrowczyka o sianie na ćwierci (1759)", [
        w(201, 1759, "Bartłomiej Kilianek", "Wspomniany", "Zeznanie Jana Gajczyka")
    ]),
    ("Matyasz", "Surowiak", "", "Kraśnik", "Mieszczanin zezwalający na sianie na ćwierci (1759)", [
        w(201, 1759, "Matyasz Surowiak", "Wspomniany", "Zeznanie Jana Gajczyka")
    ]),
    ("Kazimierz", "Ćwiek", "", "Kraśnik", "Pozwany niestawiający się na termin sądowy oraz objęty rękojmią Łapki i Rachonia (1759)", [
        w(201, 1759, "uczciwy Kazimierz Ćwiek", "Pozwany", "Zapis niestawiennictwa z 23 V 1759")
    ]),
    ("Matyasz", "Łapka", "", "Kraśnik", "Ręczyciel przeciw Kazimierzowi Ćwiekowi podpisujący krzyżykiem (1759)", [
        w(201, 1759, "Matyasz Łapka (+)", "Ręczyciel", "Rękojmia przeciw Ćwiekowi")
    ]),
    ("Matyasz", "Rachoń", "", "Kraśnik", "Ręczyciel przeciw Kazimierzowi Ćwiekowi podpisujący krzyżykiem (1759)", [
        w(201, 1759, "Matyasz Rachoń (+)", "Ręczyciel", "Rękojmia przeciw Ćwiekowi")
    ]),
    ("Paweł", "Gatkowski", "", "Urzędów / Kraśnik", "Obecny przy rękojmi Łapki i Rachonia przeciw Kazimierzowi Ćwiekowi (1759)", [
        w(201, 1759, "Paweł Gatkowski", "Wspomniany", "Wpis z 23 V 1759")
    ]),
    ("Wawrzyniec", "Wróbel", "", "Kraśnik", "Powód w sprawie przeciw Antoniemu Tryprakowi o pobicie żony i najście domu (1759)", [
        w(202, 1759, "uczciwy Wawrzyniec Wróbel M.K.", "Powód", "Kondemnata na Trypraka")
    ]),
    ("Antoni", "Tryprak", "", "Kraśnik", "Skazany kondemnatą za niestawiennictwo w sprawie Wawrzyńca Wróbla (1759)", [
        w(202, 1759, "uczciwy Antoni Tryprak", "Pozwany", "Kondemnata 3 grzywny")
    ]),
    ("Stanisław", "Pilaszkiewicz", "", "Kraśnik", "Zrzekający się schedy po rodzicach oraz zeznający o papierach ojca u brata Tomasza (1759)", [
        w(202, 1759, "uczciwy Stanisław Pilaszkiewicz", "Zrzekający się", "Rezygnacja ze schedy"),
        w(203, 1759, "Stanisław Pilaszkiewicz (+)", "Podpisujący", "Znak krzyża pod rezygnacją"),
        w(211, 1759, "Stanisław Pilaszkiewicz", "Brat", "Wezwanie o papiery"),
        w(216, 1759, "uczciwy Stanisław Pilaszkiewicz", "Zeznający", "Zeznanie o papierach u Tomasza")
    ]),
    ("Jan", "Wolaczek", "Wołaczek?, Wolak?", "Kraśnik", "Młodzian prezentujący obdukcję pobitych rąk przeciw Andrzejowi Tokarzowi (1759)", [
        w(203, 1759, "młodzian uczciwy Jan Wolaczek [Wołaczek? / Wolak?] M.K.", "Poszkodowany", "Obdukcja z 25 V 1759")
    ]),
    ("Andrzej", "Tokarz", "", "Kraśnik", "Oskarżony o pobicie rąk młodziana Jana Wolaczka (1759)", [
        w(203, 1759, "uczciwy Andrzej Tokarz", "Oskarżony", "Obdukcja Jana Wolaczka")
    ]),
    ("Izydor", "Stacha", "", "Urzędów", "Mieszczanin urzędowski pozywający Kazimierza Mazurskiego o ćwierć sukcesji (1759)", [
        w(203, 1759, "uczciwy Izydor Stacha mieszczanin urzędowski", "Powód", "Sprawa o ćwierć sukcesji"),
        w(204, 1759, "Izydor Stacha", "Powód", "Dylacja na przyjaciół"),
        w(205, 1759, "Izydor Stacha", "Powód", "Dublet karty fol. 98v")
    ]),
    ("Kazimierz", "Mazurski", "Mazurski?", "Kraśnik", "Pozwany przez Izydora Stachę z Urzędowa o ćwierć sukcesji (1759)", [
        w(203, 1759, "Kazimierz Mazurski [?]", "Pozwany", "Sprawa o ćwierć sukcesji"),
        w(204, 1759, "Kazimierz Mazurski [?]", "Pozwany", "Dylacja na przyjaciół"),
        w(205, 1759, "Kazimierz Mazurski [?]", "Pozwany", "Dublet karty fol. 98v")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Burmistrz i rajca kraśnicki w sporze rodzinnym z synem Wawrzyńcem o posag, dziewosłęby i papiery (1759)", [
        w(202, 1759, "ojciec [Grzegorz Pilaszkiewicz]", "Ojciec", "Rezygnacja Stanisława"),
        w(204, 1759, "Famatus Gregorius Pilaszkiewicz", "Strona", "Interrogatoria przeciw zięciowi"),
        w(205, 1759, "Famatus Gregorius Pilaszkiewicz", "Strona", "Dublet karty fol. 98v"),
        w(206, 1759, "Grzegorz Pilaszkiewicz", "Ojciec / Pozwany", "Zeznania o dziewosłębach"),
        w(207, 1759, "Grzegorz Pilaszkiewicz", "Ojciec / Pozwany", "Zeznanie Kotona"),
        w(208, 1759, "Sławet. Grzegorz Pilaszkiewicz Burm. Krasn.", "Pozwany", "Dylacja w sprawie z synem"),
        w(209, 1759, "Famatus Gregorius Pilaszkiewicz Cons. Cras.", "Strona", "Interrogatoria z 28 V 1759"),
        w(210, 1759, "Grzegorz Pilaszkiewicz", "Ojciec", "Zeznanie Pruzińskiego"),
        w(211, 1759, "Sławet. Grzegorz Pilaszkiewicz Burm.", "Pozwany", "Dylacja o papiery"),
        w(216, 1759, "Sławet. Grzegorz Pilaszkiewicz Burm. Krasn.", "Ojciec / Protestowany", "Manifestacja syna Wawrzyńca")
    ]),
    ("Piotrowa", "Potokowiczowa", "", "Kraśnik", "Świadek w interrogatoriach Grzegorza Pilaszkiewicza (1759)", [
        w(204, 1759, "1ma Testis Honesta Piotrowa Potokowiczowa", "Świadek", "Zeznanie o kłótni rodzinnej"),
        w(205, 1759, "Piotrowa Potokowiczowa", "Świadek", "Dublet karty fol. 98v")
    ]),
    ("Janowa", "Okoniowa", "", "Kraśnik", "Świadek zeznający w sprawie Grzegorza i Wawrzyńca Pilaszkiewiczów (1759)", [
        w(204, 1759, "2dus Testis Janowa Okoniowa", "Świadek", "Zeznanie z 25 V 1759"),
        w(205, 1759, "Janowa Okoniowa", "Świadek", "Dublet karty fol. 98v"),
        w(206, 1759, "Janowa Okoniowa", "Świadek", "Dokończenie zeznania")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza prowadzący z nim spór o obietnice przedślubne, posag i papiery (1759)", [
        w(204, 1759, "Wawrzyniec Pilaszkiewicz", "Wspomniany", "Zeznanie Okoniowej"),
        w(205, 1759, "Wawrzyniec Pilaszkiewicz", "Wspomniany", "Dublet karty fol. 98v"),
        w(206, 1759, "Honestus Laurentius Pilaszkiewicz", "Powód", "Interrogatoria przeciw ojcu"),
        w(207, 1759, "syn Pilaszkiewicza", "Uczestnik zajścia", "Zeznanie Kotona"),
        w(208, 1759, "uczciwy Wawrzyniec Pilaszkiewicz M.K.", "Powód", "Sprawa z ojcem"),
        w(209, 1759, "Honestus Laurentius Pilaszkiewicz", "Powód", "Interrogatoria z 28 V 1759"),
        w(210, 1759, "Wawrzyniec Pilaszkiewicz", "Pan młody", "Zeznanie Pruzińskiego"),
        w(211, 1759, "uczciwy Wawrzyniec Pilaszkiewicz M.K.", "Powód", "Dylacja o papiery"),
        w(216, 1759, "uczciwy Wawrzyniec Pilaszkiewicz", "Manifestujący", "Protest przeciw ojcu"),
        w(217, 1759, "Wawrzyniec Pilaszkiewicz", "Manifestujący", "Dokończenie protestu")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Najstarszy syn Grzegorza Pilaszkiewicza przechowujący papiery rodzinne (1759)", [
        w(206, 1759, "syn starszy Tomasz", "Wspomniany", "Zeznanie Okoniowej"),
        w(211, 1759, "Tomasz Pilaszkiewicz", "Brat", "Wezwanie o papiery"),
        w(216, 1759, "starszy brat Tomasz Pilaszkiewicz", "Wspomniany", "Zeznanie Stanisława"),
        w(217, 1759, "starszy brat Tomasz", "Świadek", "Zeznanie o papierach")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Cechmistrz kunsztu szewskiego, świadek w sprawach Pilaszkiewiczów i Morela oraz manifestujący przeciw wójtowi Krzywickiemu (1759)", [
        w(206, 1759, "Famatus Kasimierus Młynarski", "Świadek", "Zeznanie o dziewosłębach"),
        w(207, 1759, "Kazimierz Młynarski", "Świadek", "Dokończenie zeznania"),
        w(214, 1759, "uczciwy Kazimierz Młynarski Cechmistrz kunsztu szewskiego M.K.", "Manifestujący", "Protest przeciw wójtowi Krzywickiemu"),
        w(222, 1759, "Honestus Casimirus Młynarski Civis Crasn.", "Świadek / Opiekun", "Sprawa Morela z Krzeszowskim")
    ]),
    ("Mateusz", "Kramarz", "", "Kraśnik", "Nieboszczyk ojciec kramarczanki wydanej za Wawrzyńca Pilaszkiewicza (zm. przed 1759)", [
        w(206, 1759, "nieboszczyk Mateusz [Kramarz]", "Ojciec panny młodej", "Zeznanie Młynarskiego"),
        w(210, 1759, "Mateusz Kramarz", "Ojciec panny młodej", "Zeznanie Pruzińskiego")
    ]),
    ("Antoni", "Koton", "", "Kraśnik", "Świadek zeznający o bójce Grzegorza Pilaszkiewicza z synem na gospodzie (1759)", [
        w(207, 1759, "Honestus Antonius Koton", "Świadek", "Zeznanie z 25 V 1759")
    ]),
    ("Andrzej", "Kos", "", "Kraśnik", "Mieszczanin protestujący ze szwagrami przeciw sąsiadom o zajmowanie bydła (1759)", [
        w(207, 1759, "uczciwy Andrzej Kos", "Manifestujący", "Protest z 25 V 1759")
    ]),
    ("Wojciech", "Kocharz", "Kocharz?", "Kraśnik", "Szwagier Andrzeja Kosa uczestniczący w proteście przeciw sąsiadom (1759)", [
        w(207, 1759, "Wojciech Kocharz [?]", "Szwagier / Protestujący", "Protest z 25 V 1759")
    ]),
    ("Antoni", "Łukasz", "", "Kraśnik", "Dawny rajca kraśnicki otrzymujący dożywotnie nadanie sznura pustego (1759)", [
        w(208, 1759, "Sławet. Antoni Łukasz Dawny Rajca", "Obdarowany", "Nadanie sznura pustego")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Zmarły sławetny mieszczanin, po którym sznur pusty nadano Antoniemu Łukaszowi (zm. przed 1759)", [
        w(208, 1759, "niegdyś Sławet. Antoni Pilaszkiewicz", "Zmarły posiadacz", "Nadanie sznura pustego")
    ]),
    ("Grzegorz", "Kowalczyk", "Kowalski?, Stasiów?", "Kraśnik / Urzędów", "Mieszczanin nazwany Stasiów przyjmujący prawo miejskie w Kraśniku i dochodzący sukcesji Stasiowskiej od Kazimierza Tokarskiego (1759)", [
        w(208, 1759, "uczciwy Grzegorz Kowalski nazwany Stasiów", "Aresztujący", "Arest 2 ćwierci i kwatery"),
        w(217, 1759, "Grzegorz Kowalski (+)", "Przyjmujący prawo miejskie", "Przysięga obywatelska z 31 V 1759"),
        w(224, 1759, "uczciwy Grzegorz Kowalczyk", "Powód", "Dekret o posesję Stasiowską"),
        w(225, 1759, "Grzegorz Kowalczyk (+)", "Obdarowany / Dłużnik", "Darowizna brata i zapis 25 zł")
    ]),
    ("Elżbieta", "Pużalska", "Puzalska?", "Kraśnik", "Zamężna mieszczka zeznająca w sporze rodzinnym Pilaszkiewiczów (1759)", [
        w(209, 1759, "Honesta Elisabet Pużalska [Puzalska?] uxorata Civis Cras.", "Świadek", "Zeznanie z 28 V 1759")
    ]),
    ("Matyasz", "Pruziński", "Prusiński?", "Kraśnik", "Mieszczanin kraśnicki zeznający szczegółowo o swatach i zrękowinach Wawrzyńca Pilaszkiewicza (1759)", [
        w(209, 1759, "Honestus Matyasz Pruziński [Prusiński?] Civis Cras.", "Świadek", "Interrogatoria z 28 V 1759"),
        w(210, 1759, "Matyasz Pruziński [Prusiński?]", "Świadek", "Dokończenie zeznania")
    ]),
    ("Andrzej", "Marcowicz", "", "Kraśnik", "Młodzian i pasierb Bartłomieja Łaty w sprawie obopólnego pobicia i porwania się do karabinu (1759)", [
        w(211, 1759, "uczciwy Andrzej Marcowicz mł:", "Poszkodowany", "Obdukcja z 29 V 1759"),
        w(212, 1759, "Andrzej Marcowicz", "Poszkodowany / Protestowany", "Obdukcja i protest Łaty"),
        w(213, 1759, "uczciwy Andrzej Marcowicz", "Protestowany", "Dokończenie protestu"),
        w(214, 1759, "uczciwy Andrzej Marcowicz mł:", "Powód", "Początek wyroku"),
        w(215, 1759, "Andrzej Marcowicz", "Powód / Pasierb", "Dekret nakazujący przeproszenie ojczyma"),
        w(216, 1759, "Andrzej Marcowicz", "Powód", "Zakończenie sprawy")
    ]),
    ("Bartłomiej", "Łata", "", "Kraśnik", "Winiarz i ojczym Andrzeja Marcowicza oskarżony o pobicie pasierba oraz protestujący o karabin (1759)", [
        w(211, 1759, "Bartłomiej Łata", "Oskarżony", "Obdukcja Marcowicza"),
        w(212, 1759, "uczciwy Bartłomiej Łata winiarz", "Oskarżony / Manifestujący", "Protest o karabin"),
        w(213, 1759, "Bartłomiej Łata", "Manifestujący", "Dokończenie protestu"),
        w(214, 1759, "uczciwy Bartłomiej Łata M.K.", "Pozwany", "Początek wyroku"),
        w(215, 1759, "Bartłomiej Łata", "Pozwany / Ojczym", "Dekret 7 grzywien"),
        w(216, 1759, "Bartłomiej Łata", "Pozwany", "Zakończenie sprawy")
    ]),
    ("Jan", "Szubartowski", "Szubertowski?", "Kraśnik", "Ławnik kraśnicki w sporze z Stanisławem Bryszkiewiczem o chałupkę oraz delegowany do obdukcji i świadek w sprawie niwki Soteckiej (1759)", [
        w(213, 1759, "Famatus Joannes Szubertowski Scabinus Crasn.", "Powód", "Interrogatoria przeciw Bryszkiewiczowi"),
        w(214, 1759, "Jan Szubertowski", "Powód", "Zeznanie Putka"),
        w(217, 1759, "Jan Szubertowski", "Strona", "Zeznanie poddanego z Rzeczycy"),
        w(220, 1759, "Jan Szubertowski Ławnik", "Deputowany ławnik", "Obdukcja Szymona Bieteckiego"),
        w(222, 1759, "Famatus Joannes Szubertowski Scab. Cras.", "Świadek", "Zeznanie o niwce Soteckiej")
    ]),
    ("Stanisław", "Bryszkiewicz", "", "Kraśnik", "Rajca kraśnicki pozwany przez Jana Szubartowskiego o chałupkę przy młynie i grodzenie drogi (1759)", [
        w(213, 1759, "Famatus Stanislaus Bryszkiewicz Cons. Cras.", "Pozwany", "Interrogatoria z 30 V 1759"),
        w(214, 1759, "Stanisław Bryszkiewicz", "Pozwany", "Zeznanie Putka")
    ]),
    ("Józef", "Putek", "", "Kraśnik", "Stary mieszczanin zeznający w sprawie Szubartowskiego przeciw Bryszkiewiczowi (1759)", [
        w(213, 1759, "Testis 1mus Honestus Josephus Putek Civis Crasn.", "Świadek", "Zeznanie z 30 V 1759"),
        w(214, 1759, "Józef Putek", "Świadek", "Dokończenie zeznania")
    ]),
    ("Andrzej", "Sadowski", "", "Kraśnik", "Dawny pisarz kraśnicki wspominany jako poprzedni mieszkaniec chałupki przy młynie (1759)", [
        w(213, 1759, "Sławet. Andrzej Sadowski Pisarz kraśnicki", "Dawny mieszkaniec", "Zeznanie Józefa Putka")
    ]),
    ("Antoni", "Pawłowski", "", "Kraśnik", "Wspomniany w zeznaniu Józefa Putka przy sprawie o zabite koty (1759)", [
        w(213, 1759, "Antoni Pawłowski", "Wspomniany", "Zeznanie Józefa Putka")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt kraśnicki, przeciw któremu cechmistrz szewski Kazimierz Młynarski wniósł manifestację o pobicie (1759)", [
        w(214, 1759, "Zacnie Urodzony P. Michał Ignacy Krzywicki Woyt Krasnic.", "Protestowany", "Manifestacja Kazimierza Młynarskiego")
    ]),
    ("Wojciech", "Judnicki", "", "Kraśnik (okolica)", "Szlachetnie urodzony administrator włości miecznika Łazęckiego pozywający Marcina Morela o zbiega (1759)", [
        w(218, 1759, "Szlachetnie Urodzony JPan Woyciech Judnicki Administrator Włości", "Powód", "Sprawa o zbiega z 31 V 1759"),
        w(219, 1759, "JPan Judnicki", "Powód", "Zakończenie przysięgi Morela")
    ]),
    ("[N.N.]", "Łazęcki", "", "Lubelskie (włość)", "JW Pan Miecznik Winogrodzki [?], właściciel włości i zbiegłego poddanego Wojciecha Pastusiaka (1759)", [
        w(218, 1759, "JW Pan Łazęcki Miecznik Winogrodzki [?]", "Pan gruntowy", "Sprawa Judnickiego z Morelem")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Deputat i ławnik kraśnicki odprzysięgający się o zbiega oraz w sporze z Łukaszem Krzeszowskim o niwkę Sotecką (1759)", [
        w(218, 1759, "Sławet. Marcin Morel Deputat Krasn.", "Pozwany", "Przysięga o parobka Pastusiaka"),
        w(219, 1759, "Marcin Morel", "Pozwany", "Umorzenie sprawy"),
        w(220, 1759, "Sławet. Marcin Morel Deput. Krasn. / Ławnik", "Pozwany / Deputowany", "Sprawa niwki i obdukcja Bieteckiego"),
        w(222, 1759, "Famatus Martinus Morel Deput. Cras.", "Strona", "Interrogatoria o niwkę Sotecką"),
        w(223, 1759, "Sławet. Marcin Morel Deput. Krasnicki M.K.", "Pozwany / Apelujący", "Dekret i apelacja o niwkę Sotecką")
    ]),
    ("Wojciech", "Pastusiak", "Pastusiak?", "Włość Łazęckiego", "Zbiegły parobek i poddany poszukiwany przez administratora Wojciecha Judnickiego (1759)", [
        w(218, 1759, "poddany na Imię Woyciech Pastusiak [?]", "Zbiegły parobek", "Sprawa Judnickiego z Morelem")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Sławetny pozwany wraz z Posuniakami o znieważenie ks. Kaptarskiego (1759)", [
        w(219, 1759, "Sławet. Antoni Okoń M.K.", "Pozwany", "Dekret o deprekację ks. Kaptarskiemu")
    ]),
    ("Marcin", "Posuniak", "", "Kraśnik", "Mieszczanin skazany na deprekację wobec ks. Kaptarskiego (1759)", [
        w(219, 1759, "uczciwy Marcin Posuniak M.K.", "Pozwany", "Dekret z 8 VI 1759")
    ]),
    ("Antoni", "Posuniak", "", "Kraśnik", "Mieszczanin skazany na deprekację wobec ks. Kaptarskiego (1759)", [
        w(219, 1759, "uczciwy Antoni Posuniak M.K.", "Pozwany", "Dekret z 8 VI 1759")
    ]),
    ("Michał", "Posuniak", "", "Kraśnik", "Mieszczanin obciążony kosztami sądowymi w sprawie znieważenia ks. Kaptarskiego (1759)", [
        w(219, 1759, "uczciwy Michał Posuniak M.K.", "Pozwany", "Dekret z 8 VI 1759")
    ]),
    ("ks.", "Kaptarski", "", "Kraśnik", "Duchowny (JMć X. Kaptarski) przepraszany przez Okonia, Posuniaków i cały magistrat (1759)", [
        w(219, 1759, "JMć X. Kaptarski", "Poszkodowany duchowny", "Deprekacja z 8 VI 1759")
    ]),
    ("Łukasz", "Krzeszowski", "Kreszowski?, Kresiowski?", "Kraśnik", "Burmistrz i rajca kraśnicki w sporze z Marcinem Morelem o niwkę Sotecką (1759)", [
        w(220, 1759, "Sławet. Łukasz Kreszowski [Krzeszowski] M.K.", "Powód", "Sprawa o niwkę z 8 VI 1759"),
        w(222, 1759, "Famatus Lucas Kreszowski [Krzeszowski] Cons. Cras.", "Pozwany", "Interrogatoria o niwkę Sotecką"),
        w(223, 1759, "Sławet. Łukasz Kreszowski [Krzeszowski] Burm. Krasn.", "Powód", "Dekret o podział zbioru")
    ]),
    ("Szymon", "Bietecki", "Pietecki?", "Kraśnik", "Cieśla kraśnicki prezentujący obdukcję ran boku, jagód i pleców (1759)", [
        w(220, 1759, "uczciwy Szymon Bietecki [Pietecki?] cieśla M.K.", "Poszkodowany", "Obdukcja z 11 VI 1759"),
        w(221, 1759, "Szymon Bietecki [Pietecki?]", "Poszkodowany", "Dokończenie obdukcji")
    ]),
    ("Jakub", "Jasiński", "", "Kraśnik", "Mieszczanin dochodzący kwatery pola Jasińskowskiej przeciw Kazimierzowi i Bartłomiejowi Tokarskim (1759)", [
        w(221, 1759, "Honestus Jacobus Jasiński", "Powód", "Interrogatoria z 11 VI 1759"),
        w(223, 1759, "Honestus Jacobus Jasiński", "Powód", "Interrogatoria przeciw Tokarskim"),
        w(224, 1759, "Jakub Jasiński", "Powód", "Zeznanie Tarasińskiego"),
        w(225, 1759, "Jakub Jasiński", "Powód", "Wyznaczenie terminu")
    ]),
    ("Kazimierz", "Tokarski", "", "Kraśnik", "Mieszczanin pozwany przez Jakuba Jasińskiego o kwaterę pola oraz przez Grzegorza Kowalczyka o posesję Stasiowską (1759)", [
        w(221, 1759, "Honestus Casimirus Tokarski Civ. Cras.", "Pozwany", "Interrogatoria Jasińskiego"),
        w(223, 1759, "Kazimierz Tokarski", "Pozwany", "Interrogatoria Jasińskiego"),
        w(224, 1759, "uczciwy Kazimierz Tokarski mieszcz. krasn.", "Pozwany", "Dekret o spłatę 25 zł"),
        w(225, 1759, "uczciwy Kazimierz Tokarski", "Pozwany / Wierzyciel", "Zapis wypłaty 25 zł na św. Michała")
    ]),
    ("Marianna", "Laskówna", "Laskówna?", "Kraśnik", "Zamężna mieszczka pamiętająca dom i chlew Jasińskich sprzed blisko 60 lat (1759)", [
        w(221, 1759, "Testis 1mus Honesta Marianna Laskówna [?] uxorata Civis Cras.", "Świadek", "Zeznanie z 11 VI 1759")
    ]),
    ("Wojciech", "Tokarz", "", "Kraśnik", "Mieszczanin zeznający o rozmowie z żoną Kazimierza Tokarskiego z domu Stasiów-Kowalczyków (1759)", [
        w(221, 1759, "Testis 2dus Honestus Adalbertus Tokarz Oppid. Cras.", "Świadek", "Zeznanie z 11 VI 1759")
    ]),
    ("Wojciech", "Jasiński", "", "Kraśnik", "Krewny żony Kazimierza Tokarskiego wspomniany w zeznaniu Wojciecha Tokarza (1759)", [
        w(221, 1759, "Woyciech Jasiński", "Wspomniany", "Zeznanie Wojciecha Tokarza")
    ]),
    ("Szloma", "[Starozakonny]", "Zelman?", "Kraśnik (kahał)", "Starozakonny zostawiający plenipotencję dla wdowy siestrzenicy do odbioru długu według rejestru (1759)", [
        w(221, 1759, "starozakonny Szloma [Zelman?]", "Wierzyciel", "Zapis plenipotencji"),
        w(222, 1759, "Szloma [Zelman?]", "Podpisujący po hebrajsku", "Dokończenie zapisu")
    ]),
    ("Bartłomiej", "Tokarski", "", "Kraśnik", "Współpozwany z Kazimierzem Tokarskim przez Jakuba Jasińskiego o kwaterę pola (1759)", [
        w(223, 1759, "Honestus Bartłomiejus Tokarski", "Pozwany", "Interrogatoria Jasińskiego")
    ]),
    ("Matyasz", "Tarasiński", "Tarczyński?", "Kraśnik", "Mieszczanin zeznający jako świadek w sprawie kwatery Jasińskiego (1759)", [
        w(224, 1759, "Testis Honestus Matias Tarasiński [Tarczyński?] oppid. Cras.", "Świadek", "Zeznanie z 11 VI 1759")
    ]),
    ("Franciszek", "Kowalczyk", "", "Urzędów", "Mieszczanin urzędowski darujący bratu Grzegorzowi Kowalczykowi swą część ojcowizny (1759)", [
        w(225, 1759, "uczciwy Franciszek Kowalczyk mieszczanin urzędowski (+)", "Darczyńca", "Donacja sukcesji bratu")
    ]),
    ("Józef", "Miłkowski", "", "Urzędów", "Mieszczanin urzędowski obecny jako świadek przy darowiźnie Franciszka Kowalczyka (1759)", [
        w(225, 1759, "Józef Miłkowski mieszcz. urzęd. (+)", "Świadek", "Donacja Kowalczyka")
    ]),
    ("Wojciech", "Jagielski", "", "Urzędów", "Mieszczanin urzędowski obecny jako świadek przy darowiźnie Franciszka Kowalczyka (1759)", [
        w(225, 1759, "Woyciech Jagielski mieszcz. urzęd. (+)", "Świadek", "Donacja Kowalczyka")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part9.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j24_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Lp.", "Nazwisko", "Wariant nazwiska", "Imię", "Miejsce zamieszkania",
        "Funkcja / Zawód", "Nr skanów", "Zakres lat", "Liczba wystąpień"
    ])
    for r in gen_data:
        writer.writerow([
            r["lp"], r["nazwisko"], r.get("wariant_nazwiska", ""), r["imie"],
            r["miejsce"], r["funkcja"], r["skany_roboczo"], r["zakres_lat"],
            r["liczba_wystapien"]
        ])

print(f"Zapisano gen_data_j24_part9.json ({len(gen_data)} profili) i CSV.")
