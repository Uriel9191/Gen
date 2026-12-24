import csv
import json

with open("gen_data_j23_part4.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1682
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
    ("Katarzyna", "Łyżkowicowa", "", "Kraśnik", "Żona Wawrzyńca Łyżkowica, składająca skargę w jego imieniu (1682)", [w(101, 1682, "Katarzyna Łyżkowicowa", "Powódka (za męża)", "Skarga na Jacka Mularza")]),
    ("Wawrzyniec", "Łyżkowic", "", "Kraśnik", "Poszkodowany przez Jacka Mularza (1682)", [w(101, 1682, "Laurentius Łyżkowic", "Powód", "Pobicie przez Mularza"), w(104, 1682, "Laurentius Łyżkowic", "Powód", "Niestanne Mularza")]),
    ("Jacek", "Mularz", "[Skrzypek?]", "Kraśnik", "Pozwany o pobicie Łyżkowica i Janaszkiewicowej (1682)", [w(101, 1682, "Hiacenthus Mularz", "Pozwany", "Skarga Łyżkowicowej"), w(104, 1682, "Hiacinthus Mularz", "Niestanny", "Pozew Łyżkowica"), w(112, 1682, "Hiacenthus Mularz [Skrzypek?]", "Pozwany", "Szkoda i pobicie Janaszkiewicowej")]),
    ("Agnieszka", "Stadska", "[Szadska?]", "Kraśnik", "Żona Stanisława Stadskiego, powódka o zelżenie (1682)", [w(101, 1682, "Agnes Consors Stanislai Stadski [Szadski?]", "Powódka", "Spór z Sebastianem Jayko")]),
    ("Sebastian", "Jayko", "[Jajko?]", "Kraśnik", "Pozwany o zelżenie Agnieszki Stadskiej i najście domu (1682)", [w(101, 1682, "Sebastianus Jayko [Jajko?]", "Pozwany", "3 dni wieży lub przysięga żony"), w(103, 1682, "Sebastian Jayko [?]", "Skazany", "Zabranie wozu, 3 dni wieży")]),
    ("Adam", "Zakrzewski", "", "Lublin", "Opiekun i mąż Maryny Pająkówny, sprzedający niwkę w Kraśniku (1682)", [w(101, 1682, "Adamus Zakrzewski de Lublin", "Sprzedający", "Sprzedaż niwki za 30 złp")]),
    ("Maryna", "Pająkówna", "", "Lublin / Kraśnik", "Żona Adama Zakrzewskiego, sukcesorka po Wincentym Pająku (1682)", [w(101, 1682, "Marinna Pająkówna", "Sprzedająca", "Sprzedaż niwki za 30 złp")]),
    ("Wincenty", "Pająk", "alias Ślusarz", "Kraśnik (Przedmieście)", "Zmarły przedmieszczanin, poprzedni właściciel niwki (przed 1682)", [w(101, 1682, "Wincenty Pająk alias Ślusarz", "Poprzedni właściciel", "Niwka sprzedana za 30 złp")]),
    ("Jan", "Piasecki", "", "Kraśnik", "Mieszczanin kupujący niwkę za 30 złp i sąsiad na Podlesiu (1682)", [w(101, 1682, "Joannes Piasecki", "Kupujący", "Kupno niwki za 30 złp"), w(111, 1682, "Jan Piasecki", "Sąsiad", "Miedza ogrodu na Podlesiu")]),
    ("Ubald", "Janaszkowic", "", "Kraśnik", "Wójt kraśnicki (litkupy i Sąd Wielki Gajony, 1682)", [w(101, 1682, "Ubald Janaszkowic", "Wójt", "Litkup Zakrzewskiego z Piaseckim"), w(108, 1682, "Ubald Janaszkowic", "Wójt", "Litkupy Ragana i Bartoszka"), w(111, 1682, "Ubald Janaszkowic", "Wójt", "Litkup Prokopka i Kafarskiego"), w(113, 1682, "Ubaldus Janaszkowic", "Wójt i sędzia", "Sąd Wielki Gajony"), w(117, 1682, "Ubald Janaszkowic", "Wójt", "Wizja wygonu"), w(118, 1682, "Ubald Janaszkowic", "Wójt", "Litkup Kuźmicowej i Boczkowica")]),
    ("Andzel", "Żyd", "", "Kraśnik", "Obywatel kraśnicki manifestujący w sprawie zakupu konia (1682)", [w(102, 1682, "Andzel Judaeus", "Manifestujący", "Kupno konia za 12 złp")]),
    ("Jan", "Tkaczek", "", "Kraśnik (Przedmieście)", "Przedmieszczanin, sprzedawca konia Żydowi Andzelowi (1682)", [w(102, 1682, "Joannes Tkaczek", "Pozwany", "Spór o konia za 12 złp")]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Organista kościelny kraśnicki (1682)", [w(102, 1682, "Joannes Chobelewski", "Organista / protestujący", "Znieważenie żony przez Przybyszowskiego"), w(107, 1682, "Joannes Chobelewski", "Powód", "Niestanne Przybyszowskiego"), w(110, 1682, "Joannes Chobelewski", "Pozwany", "Manifestacja Przybyszowskiego"), w(111, 1682, "Joannes Chobelewski", "Niestanny", "Pozew Jakuba Guzka")]),
    ("Grzegorz", "Przybyszowski", "", "Kraśnik", "Mieszczanin w sporze o obelgi z organistą Janem Chobelewskim (1682)", [w(102, 1682, "Gregorius Przybyszowski", "Pozwany", "Protestacja Chobelewskiego"), w(107, 1682, "Gregorius Przybyszowski", "Niestanny", "Pozew Chobelewskiego"), w(110, 1682, "Gregorius Przybyszowski", "Manifestujący", "Świadkowie Studnicka i Niepogajowa")]),
    ("Wojciech", "Bartoszek", "", "Kraśnik (Piaski)", "Mieszczanin zamieniający ćwierć roli na Piaskach za Grzebieniowską (1682)", [w(102, 1682, "Albertus Bartoszek", "Powód", "Spór z Szadzikiem o 30 złp vs 7 złp"), w(104, 1682, "Albertus Bartoszek", "Powód", "Zamiana ćwierci Grzebieniowej"), w(105, 1682, "Albertus Bartoszek", "Strona", "Dokończenie zamiany ról"), w(108, 1682, "Albertus Bartoszek", "Strona litkupu", "Litkupy na 60 złp z Raganem")]),
    ("Grzegorz", "Szadzik", "", "Kraśnik", "Mieszczanin w sporach o długi i sukcesję po Koszelach (1682)", [w(102, 1682, "Gregorius Szadzik", "Pozwany", "Spór z Bartoszkiem o 7 złp"), w(105, 1682, "Gregorius Szadzik", "Powód", "Spór z Reginą Blechową"), w(106, 1682, "Gregorius Szadzik", "Powód", "Sukcesja po Koszelu"), w(107, 1682, "Gregorius Szadzik", "Powód", "Spór z Blechową i Łysikiem"), w(115, 1682, "Gregorius Szadzik", "Powód", "Dekret o sukcesję Koszelów"), w(116, 1682, "Gregorius Szadzik", "Powód", "Przysięga i przysądzenie roli"), w(117, 1682, "Gregorius Szadzik", "Pozwany", "Wniosek Kiechanka"), w(119, 1682, "Gregorius Szadzik", "Pozwany", "Sukcesja po Koszelach"), w(122, 1682, "Gregorius Szadzik", "Pozwany", "Dylacja"), w(123, 1682, "Gregorius Szadzik", "Pozwany", "Podział spadku po Koszelu")]),
    ("Tomasz", "Starobrat", "", "Kraśnik", "Powód przeciwko Łyżce i świadek (1682)", [w(102, 1682, "Thomas Starobrat", "Powód", "Spór z Tomaszem Łyżką"), w(103, 1682, "Thomas Starobrat", "Powód", "Wyrok 6 złp i 7 dni wieży"), w(105, 1682, "Tomasz Starobrat", "Świadek", "Testis 1us")]),
    ("Tomasz", "Łyżka", "[Łysik?]", "Kraśnik", "Pozwany skazany na 6 złp i 7 dni wieży (1682)", [w(102, 1682, "Thomas Łyżka [Łysik?]", "Pozwany", "Nieposłuszeństwo"), w(103, 1682, "Tomasz Łyżka", "Skazany", "6 złp i 7 dni wieży"), w(107, 1682, "Tomasz Łysik [Łyżka?]", "Pozwany", "Spór z Szadzikiem")]),
    ("Tomasz", "Maburski", "[Maburski?]", "Kraśnik", "Powód przeciwko Pionikowi o podatek czynszowy (1682)", [w(103, 1682, "Thomas Maburski [?]", "Powód", "Podatek publiczny")]),
    ("Maciej", "Pionik", "", "Kraśnik", "Pozwany o pobrany podatek czynszowy (1682)", [w(103, 1682, "Mathias Pionik", "Pozwany", "Odesłanie do pospólstwa i rajców")]),
    ("Jan", "Ragan", "Ragana", "Kraśnik", "Mieszczanin zamieniający ćwierć roli Grzebieniowej na Piaski (1682)", [w(104, 1682, "Joannes Ragana [Ragan?]", "Pozwany", "Zamiana ćwierci Grzebieniowej"), w(105, 1682, "Jan Ragan", "Strona", "Zamiana ról"), w(108, 1682, "Joannes Ragan", "Strona litkupu", "Litkupy na 60 złp z Bartoszkiem")]),
    ("Regina", "Blechowa", "[Błochowa?]", "Kraśnik", "Pozwana przez Grzegorza Szadzika (1682)", [w(105, 1682, "Regna Blechowa [Błochowa?]", "Pozwana", "Dylacja z powodu choroby"), w(107, 1682, "Regina Blechowa", "Pozwana", "Dylacja na świadków")]),
    ("Wawrzyniec", "Kiechanek", "[Kichanek?]", "Kraśnik", "Mąż Katarzyny, uczestnik sporów o sukcesję po Koszelach i dług 50 złp (1682)", [w(105, 1682, "Laurentius Kiechanek [Kichanek?]", "Poszkodowany", "Obdukcja ran po pobiciu przez Żyda"), w(106, 1682, "Laurentius Kiechanek", "Pozwany", "50 złp dla Pawła Młynarskiego"), w(117, 1682, "Laurentius Kiechanek", "Powód", "Spadek po Koszelach"), w(119, 1682, "Laurentius Kiechanek", "Powód", "Spadek po Koszelach"), w(122, 1682, "Laurentius Kiechanek", "Powód", "Spadek po Koszelach"), w(123, 1682, "Laurentius Kiechanek", "Powód", "Wyrok o podział spadku po Koszelu")]),
    ("Lejzor", "Żyd", "[Izaak?]", "Kraśnik", "Oskarżony o pobicie Wawrzyńca Kiechanka (1682)", [w(105, 1682, "Żyd [Lejzor / Izaak?]", "Sprawca pobicia", "Pobicie w domu katolickim")]),
    ("Stanisław", "Magierowski", "", "Kraśnik", "Pozwany przez Szadzików o sukcesję po Koszelach (1682)", [w(106, 1682, "Stanislaus Magierowski", "Pozwany", "Sukcesja po Koszelu"), w(107, 1682, "Stanislaus Magierowski", "Pozwany", "Dylacja"), w(115, 1682, "Stanislaus Magierowski", "Pozwany", "Dekret o sukcesję Koszelów"), w(116, 1682, "Stanislaus Magierowski", "Pozwany", "Nakaz odrobienia pańszczyzny")]),
    ("Paweł", "Młynarski", "[Młynarczyk?]", "Kraśnik", "Powód o 50 złp z kontraktu przeciwko Kiechankowi (1682)", [w(106, 1682, "Paulus Młynarski [Młynarczyk?]", "Powód", "50 złp z kontraktu")]),
    ("Maciej", "Panek", "", "Kraśnik", "Powód przeciwko Sebastianowi Kominkowi o sukcesję (1682)", [w(106, 1682, "Mathias Panek", "Powód", "Spór o sukcesję")]),
    ("Sebastian", "Kominek", "", "Kraśnik", "Pozwany przez Macieja Panka o sukcesję (1682)", [w(106, 1682, "Sobestianus Kominek", "Pozwany", "Dylacja do dnia ósmego")]),
    ("Stanisław", "Rudzki", "", "Kraśnik", "Powód o wóz i 4 złp 20 gr (1682)", [w(106, 1682, "Stanislaus Rudzki", "Powód", "4 złp 20 gr za skórkę")]),
    ("Stanisław", "Szadzik", "", "Kraśnik", "Powód przeciwko Magierowskiemu o sukcesję po Wincentym Koszelu (1682)", [w(107, 1682, "Stanislaus Szadzik", "Powód", "Sukcesja po Wincentym Koszelu")]),
    ("Wincenty", "Koszel", "", "Kraśnik", "Zmarły ojciec żon Szadzika i Kiechanka (przed 1682)", [w(107, 1682, "Wincenty Koszel", "Ojciec (zmarły)", "Spadek po Koszelu"), w(115, 1682, "Wincenty Koszel", "Ojciec (zmarły)", "Dobra spadkowe"), w(123, 1682, "Wincenty Koszel", "Ojciec (zmarły)", "Podział między siostry")]),
    ("Stanisław", "Czeszkowic", "", "Kraśnik", "Skazany na 3 grzywny za napaść na kamienicę Żyda (1682)", [w(107, 1682, "Stanislaus Czeszkowic", "Skazany", "3 grzywny kary")]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Składający manifestację i pozwany o niestanne (1682)", [w(107, 1682, "Martinus Sitarski", "Manifestujący", "Manifestacja z Baszkowskim"), w(114, 1682, "Martinus Sitarski", "Pozwany", "Pilność Tomasza Paźkiewicza")]),
    ("Kazimierz", "Baszkowski", "[Paczkowski?]", "Kraśnik", "Współmanifestujący z Marcinem Sitarskim (1682)", [w(107, 1682, "Casimirus Baszkowski [Paczkowski?]", "Manifestujący", "Manifestacja")]),
    ("Maryna", "Tokarzówna", "", "Kraśnik", "Żona Jana Ragana, uczestniczka zamiany ról (1682)", [w(108, 1682, "Marinna Tokarzówna", "Strona litkupu", "Litkupy na 60 złp")]),
    ("Dorota", "Szadzikówna", "[Szadzikówna?]", "Kraśnik", "Żona Wojciecha Bartoszka, uczestniczka zamiany ról (1682)", [w(108, 1682, "Dorothea Szadzikówna [?]", "Strona litkupu", "Litkupy na 60 złp")]),
    ("Jan", "Smolski", "", "Kraśnik", "Sąsiad roli Grzebieniowskiej (1682)", [w(108, 1682, "Jan Smolski", "Sąsiad", "Miedza roli Grzebieniowej")]),
    ("Zuzanna", "Pankowa", "", "Kraśnik", "Wdowa pobita w gospodzie przez tkacza Kazimierza Rosyńskiego (1682)", [w(109, 1682, "Zuzanna Pankowa Vidua", "Protestująca", "Pobicie przez Rosyńskiego")]),
    ("Kazimierz", "Rosyński", "", "Kraśnik", "Tkacz oskarżony o pobicie wdowy Pankowej i zniszczenie kramu Dubilowej (1682)", [w(109, 1682, "Casimirus Rosyński Textor", "Sprawca napaści", "Pobicie Pankowej i kram Dubilowej")]),
    ("Anna", "Dubilowa", "", "Kraśnik", "Wdowa i kramarka poszkodowana przez Kazimierza Rosyńskiego (1682)", [w(109, 1682, "Anna Dubilowa Vidua", "Protestująca", "Rozrzucenie 15 jajec i mięsa")]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Podwojski kraśnicki dokonujący relacji i wizji (1682)", [w(109, 1682, "Paweł Słomkowski", "Podwojski", "Relacja sprzedaży niwki Butki"), w(113, 1682, "Paweł Słomkowski", "Podwojski", "Relacja na Sądzie Wielkim Gajonym"), w(117, 1682, "Paweł Słomkowski", "Podwojski", "Wizja wygonu"), w(118, 1682, "Paweł Słomkowski", "Podwojski", "Wizja ogrodu Jaworskiego")]),
    ("Tomasz", "Pański", "Paźkiewicz", "Kraśnik", "Ławnik przysięgły kraśnicki (1682)", [w(109, 1682, "Tomasz Paźkiewicz", "Ławnik", "Relacja sprzedaży niwki Butki"), w(113, 1682, "Tomasz Paźkiewicz", "Ławnik", "Relacja na Sądzie Wielkim Gajonym"), w(114, 1682, "Tomasz Paźkiewicz", "Powód", "Pilność przeciwko Sitarskiemu"), w(117, 1682, "Tomasz Paźkiewicz", "Ławnik", "Wizja wygonu"), w(118, 1682, "Tomasz Paźkiewicz", "Ławnik", "Wizja ogrodu Jaworskiego")]),
    ("Piotr", "Kempka", "", "Kraśnik", "Nabywca niwki od Wojciecha Butki za 130 złp (1682)", [w(109, 1682, "Piotr Kempka", "Kupujący", "Zakup niwki za 130 złp"), w(113, 1682, "Petrus Kempka", "Kupujący", "Zatwierdzenie litkupu na 130 złp")]),
    ("Wojciech", "Butka", "[Putka?]", "Kraśnik", "Chory sprzedawca niwki i testator (1682)", [w(109, 1682, "Wojciech Butka [Putka?]", "Sprzedający", "Niwka za 130 złp"), w(113, 1682, "Albertus Butka [Putka?]", "Sprzedający / testator", "Litkup i testament")]),
    ("Szymon", "Wójcik", "", "Kraśnik", "Powód przeciwko Maciejowi Rymarczykowi o szkodę (1682)", [w(109, 1682, "Simon Wójcik", "Powód", "Spór z Rymarczykiem")]),
    ("Maciej", "Rymarczyk", "", "Kraśnik", "Pozwany przez Szymona Wójcika (1682)", [w(109, 1682, "Mathias Rymarczyk", "Pozwany", "Spór o szkodę i obelgi")]),
    ("Marcin", "Rymarczyk", "", "Kraśnik (Przedmieście)", "Powód przeciwko Maciejowi Isikowi o drogę do wody i zniewagę (1682)", [w(110, 1682, "Martinus Rymarczyk", "Powód", "Ulica do wody"), w(111, 1682, "Martinus Rymarczyk", "Powód", "Wyrok 3 grzywny na Isika")]),
    ("Maciej", "Isik", "[Isiek?]", "Kraśnik", "Skazany na 3 grzywny i zakaz grodzenia ulicy do wody (1682)", [w(110, 1682, "Mathias Isik [Isiek?]", "Pozwany", "Zagroda ulicy do wody"), w(111, 1682, "Mathias Isik [Isiek?]", "Skazany", "3 grzywny kary")]),
    ("Anna", "Studnicka", "", "Kraśnik", "Żona Sebastiana Studnickiego, świadek Przybyszowskiego (1682)", [w(110, 1682, "Anna consors Sebastiani Studnicki", "Świadek", "Wyzwiska organisty Chobelewskiego")]),
    ("Sebastian", "Studnicki", "", "Kraśnik", "Mąż świadka Anny Studnickiej (1682)", [w(110, 1682, "Sebastian Studnicki", "Mąż świadka", "Wspomniany w zeznaniu żony")]),
    ("Katarzyna", "Niepogajowa", "[Niepogajowa?]", "Kraśnik", "Żona Wojciecha, drugi świadek Przybyszowskiego (1682)", [w(110, 1682, "Catharina consors Alberti Niepogaj [?]", "Świadek", "Wyzwiska żony organisty")]),
    ("Szymon", "Kłopotek", "", "Kraśnik", "Świadek w sprawach Rymarczyka oraz Janaszkiewicowej (1682)", [w(110, 1682, "Szymon Kłopotek", "Świadek", "Testis 1us"), w(112, 1682, "Szymon Kłopotek", "Świadek", "Zeznanie o szkodzie konia")]),
    ("Jakub", "Guzek", "", "Kraśnik", "Powód wnoszący niestanne przeciwko Janowi Chobelewskiemu (1682)", [w(111, 1682, "Jacobus Guzek", "Powód", "Niestanne Chobelewskiego")]),
    ("Wawrzyniec", "Prokopek", "", "Kraśnik (Podlesie)", "Przedmieszczanin sprzedający ogród na Podlesiu za 36 złp (1682)", [w(111, 1682, "Laurentius Prokopek", "Sprzedający", "Ogród na Podlesiu za 36 złp")]),
    ("Stanisław", "Kafarski", "", "Kraśnik", "Mieszczanin kupujący ogród na Podlesiu za 36 złp (1682)", [w(111, 1682, "Stanislaus Kafarski", "Kupujący", "Ogród na Podlesiu za 36 złp")]),
    ("Zofia", "Kafarska", "", "Kraśnik", "Żona Stanisława Kafarskiego, współnabywczyni ogrodu (1682)", [w(111, 1682, "Zofia Kafarska", "Kupująca", "Ogród na Podlesiu")]),
    ("Kropica", "Janaszkiewicowa", "", "Kraśnik", "Poszkodowana przez konia i pobicie Jacka Mularza (1682)", [w(112, 1682, "Kropica Janaszkiewicowa", "Powódka", "Zeznania 3 świadków")]),
    ("Szymon", "Babiarz", "[Babiarczyk?]", "Kraśnik", "Pierwszy świadek Kropicy Janaszkiewicowej (1682)", [w(112, 1682, "Szymon Babiarz [Babiarczyk?]", "Świadek", "Szkoda konia i pobicie")]),
    ("Wojciech", "Jaworski", "", "Kraśnik", "Bednarz (świadek #112) oraz młynarz poszkodowany w ogrodzie (#118)", [w(112, 1682, "Wojciech Jaworski bednarz", "Świadek", "Sprawa Janaszkiewicowej"), w(118, 1682, "Albertus Jaworski Molitor", "Poszkodowany", "Wizja szkody w kapuście")]),
    ("Jadwiga", "Butkowa", "", "Kraśnik", "Żona Wojciecha Butki, współsprzedająca niwkę za 130 złp (1682)", [w(113, 1682, "Jadwiga małżonka Butki", "Sprzedająca", "Niwka za 130 złp")]),
    ("Agnieszka", "Przewoźnikówna", "[Przewoźnikówna?]", "Kraśnik", "Żona Piotra Kempki, współnabywczyni niwki (1682)", [w(113, 1682, "Agnieszka Przewoźnikówna [?]", "Kupująca", "Niwka za 130 złp")]),
    ("Piotr", "Gundek", "[Gondek?]", "Kraśnik", "Stolarz protestujący przeciwko Okuniowi i Pesikowi o pobicie (1682)", [w(114, 1682, "Petrus Gundek [Gondek?] Scrinitor", "Protestujący", "Pobicie w gospodzie")]),
    ("Jan", "Okuń", "", "Kraśnik", "Pozwany przez stolarza Piotra Gundka o pobicie (1682)", [w(114, 1682, "Joannes Okun", "Sprawca pobicia", "Pobicie przy gorzałce")]),
    ("Tomasz", "Pesik", "[Pesik?]", "Kraśnik", "Współsprawca pobicia stolarza Piotra Gundka (1682)", [w(114, 1682, "Thomas Pesik", "Sprawca pobicia", "Pobicie przy gorzałce")]),
    ("Zofia", "Świerszczowa", "", "Kraśnik", "Powódka o 20 złp i 20 snopów trawy (1682)", [w(114, 1682, "Sophia Świerszczowa", "Powódka", "Dług 20 złp")]),
    ("Paweł", "Słonkowski", "[Słomkowski?]", "Kraśnik", "Dłużnik Zofii Świerszczowej na 20 złp (1682)", [w(114, 1682, "Paulus Słonkowski [Słomkowski?]", "Pozwany", "Nakaz oddania 20 złp")]),
    ("Sebastian", "Balusiewic", "", "Kraśnik", "Ławnik kraśnicki dokonujący wizji wygonu i obdukcji (1682)", [w(117, 1682, "Sebastian Balusiewic", "Ławnik", "Wizja wygonu na Górach"), w(125, 1682, "Sebastian Balusiewic", "Ławnik", "Obdukcja Sebastiana Koniecznego")]),
    ("Jakub", "Lisek", "Lis", "Kraśnik (Góry)", "Dziesiętnik oskarżający Wojciecha Grzymka o wyoranie wygonu (1682)", [w(117, 1682, "Jakub Lisek dziesiętnik", "Oskarżyciel", "Wizja wygonu"), w(119, 1682, "Jacobus Lis", "Powód", "Proces o wygon"), w(120, 1682, "Jacobus Lis dziesiętnik", "Powód", "Spór o wygon"), w(121, 1682, "Jacobus Lis", "Powód", "Nakaz wizji"), w(124, 1682, "Jacobus Lisek", "Powód", "Niestanne Jaszka"), w(125, 1682, "Jacobus Lisek", "Powód", "Dekret o wygon")]),
    ("Wojciech", "Grzymek", "", "Kraśnik (Góry)", "Pozwany przez dziesiętnika Jakuba Liska o wyoranie wygonu pospolitego (1682)", [w(117, 1682, "Wojciech Grzymek", "Pozwany", "Wyoranie wygonu do drogi Niedrzwickiej"), w(119, 1682, "Albertus Grzymek", "Pozwany", "Proces o wygon"), w(120, 1682, "Albertus Grzymek", "Pozwany", "Zatarasowanie drogi bydłu"), w(121, 1682, "Albertus Grzymek", "Pozwany", "Nakaz wizji"), w(124, 1682, "Albertus Grzymek", "Pozwany", "Deliberacja"), w(125, 1682, "Albertus Grzymek", "Pozwany", "Dekret o wygon")]),
    ("Wojciech", "Wardeszka", "[Wardaszka?]", "Kraśnik (Piaski)", "Brat rodzony Jakuba Wardeszki, strona podziału majątku (1682)", [w(117, 1682, "Albertus Wardeszka [Wardaszka?]", "Powód", "Sukcesja po rodzicach"), w(119, 1682, "Albertus Wardeszka", "Powód", "Taksa ćwierci roli"), w(121, 1682, "Albertus Wardeszka", "Strona", "Relacja przyjaciół"), w(122, 1682, "Albertus Wardeszka", "Strona", "Dekret podziałowy")]),
    ("Jakub", "Wardeszka", "[Wardaszka?]", "Kraśnik (Piaski)", "Brat rodzony Wojciecha Wardeszki, strona podziału majątku (1682)", [w(117, 1682, "Jacobus Wardeszka [Wardaszka?]", "Pozwany", "Sukcesja po rodzicach"), w(119, 1682, "Jacobus Wardeszka", "Pozwany", "Taksa ćwierci roli"), w(121, 1682, "Jacobus Wardeszka", "Strona", "Relacja przyjaciół"), w(122, 1682, "Jacobus Wardeszka", "Strona", "Dekret podziałowy")]),
    ("Ajzyk", "Żyd", "[Ayszyk?]", "Kraśnik", "Ojciec pobitego chłopca poddanego obdukcji (1682)", [w(117, 1682, "Ayszyk [Ajzyk?] Judaeus", "Ojciec poszkodowanego", "Obdukcja ran syna")]),
    ("Grzegorz", "Wolak", "[Wolak?]", "Kraśnik", "Właściciel gęsi i świń, które zniszczyły kapustę Jaworskiego (1682)", [w(118, 1682, "Grzegorz Wolak [?]", "Pozwany", "Szkoda w 5 zagonach kapusty")]),
    ("Elżbieta", "Kuźmicowa", "", "Kraśnik", "Żona Wojciecha Kuźmica sprzedająca chałupkę przy Bramie Lubelskiej (1682)", [w(118, 1682, "Elisabetha consors Alberti Kuźmic [Kuźmicz?]", "Sprzedająca", "Chałupka za 60 złp")]),
    ("Wojciech", "Kuźmic", "[Kuźmicz?]", "Kraśnik", "Mąż Elżbiety Kuźmicowej (1682)", [w(118, 1682, "Albertus Kuźmic [Kuźmicz?]", "Mąż sprzedającej", "Zgoda na sprzedaż chałupki")]),
    ("Wojciech", "Boczkowic", "", "Kraśnik", "Nabywca chałupki za 60 złp i pozwany przez Studzickiego (1682)", [w(118, 1682, "Albertus Boczkowic", "Kupujący", "Chałupka przy Bramie Lubelskiej"), w(125, 1682, "Albertus Boczkowic", "Pozwany", "Protestacja Sebastiana Studzickiego")]),
    ("Ewa", "Boczkowicowa", "", "Kraśnik", "Żona Wojciecha Boczkowica, współnabywczyni chałupki (1682)", [w(118, 1682, "Eva Boczkowicowa", "Kupująca", "Chałupka za 60 złp")]),
    ("Edelman", "Żyd", "", "Kraśnik", "Właściciel domu obok Bramy Lubelskiej (1682)", [w(118, 1682, "Edelman Żyd", "Sąsiad", "Dom przy Bramie Lubelskiej")]),
    ("Marcin", "Biernatek", "", "Kraśnik", "Powód przeciwko ławnikowi Wojciechowi Janaszkowicowi (1682)", [w(119, 1682, "Martinus Biernatek", "Powód", "Spór o wybicie drzwi")]),
    ("Wojciech", "Janaszkowic", "", "Kraśnik", "Ławnik kraśnicki pozwany przez Biernatka i dokonujący obdukcji (1682)", [w(119, 1682, "Albertus Janaszkowic", "Ławnik / pozwany", "Spór z Biernatkiem"), w(125, 1682, "Albertus Janaszkowic", "Ławnik", "Obdukcja Sebastiana Koniecznego")]),
    ("Wojciech", "Koza", "[Koca?]", "Kraśnik", "Strona kontraktu bydła za 24 złp (1682)", [w(121, 1682, "Wojciech Koza [Koca?]", "Strona kontraktu", "Kontrakt bydła za 24 złp")]),
    ("Jan", "Tokarz", "", "Kraśnik", "Przyjaciel braci Wardeszków składający relację z podziału (1682)", [w(121, 1682, "Joannes Tokarz", "Rozjemca / świadek", "Relacja o dziale Wardeszków")]),
    ("Tomasz", "Jaszek", "[Jasik?]", "Kraśnik", "Rozjemca Wardeszków i pozwany w sprawie wygonu (1682)", [w(121, 1682, "Thomas Jaszek [Jasik?]", "Rozjemca / świadek", "Relacja o dziale Wardeszków"), w(124, 1682, "Thomas Jaszek", "Niestanny", "Pozew Jakuba Liska"), w(125, 1682, "Thomas Jaszek", "Pozwany", "Dekret o wygon")]),
    ("Katarzyna", "Kiechankowa", "", "Kraśnik", "Żona Wawrzyńca Kiechanka, siostra w sporze spadkowym po Koszelu (1682)", [w(123, 1682, "Katarzyna Kiechankowa", "Powódka / sukcesorka", "Podział spadku po Wincentym Koszelu")]),
    ("Krzysztof", "Przystak", "[Przystek?]", "Kraśnik", "Protestujący przeciwko Grzegorzowi Rebiszowi o pobicie na pańszczyźnie (1682)", [w(123, 1682, "Christophorus Przystak [Przystek?]", "Protestujący", "Pobicie w drodze na pańszczyznę")]),
    ("Grzegorz", "Rebisz", "[Rebik?]", "Kraśnik", "Oskarżony o pobicie Krzysztofa Przystaka (1682)", [w(123, 1682, "Gregorius Rebisz [Rebik?]", "Sprawca pobicia", "Pobicie Przystaka")]),
    ("Tomasz", "Skarżyński", "[Skarszewski?]", "Kraśnik", "Powód przeciwko Kasikowi (1682)", [w(124, 1682, "Thomas Skarżyński [Skarszewski?]", "Powód", "Wyrok 10 grzywien")]),
    ("Kasik", "(nieznany z imienia)", "[Kamyk?]", "Kraśnik", "Pozwany przez Tomasza Skarżyńskiego (1682)", [w(124, 1682, "Kasik [Kamyk?]", "Pozwany", "Kara 10 grzywien")]),
    ("Stanisław", "Ryczkowski", "[Ryczkowski?]", "Kraśnik", "Mąż aktorki skarżącej Jana Jasiewicza o czary (1682)", [w(124, 1682, "Stanislaus Ryczkowski [?]", "Mąż powódki", "Spór o zadanie czarów")]),
    ("Jan", "Jasiewicz", "", "Kraśnik", "Pozwany o zadanie czarów (1682)", [w(124, 1682, "Joannes Jasiewicz", "Pozwany", "Spór o czary")]),
    ("Sebastian", "Konieczny", "", "Kraśnik", "Poszkodowany poddany obdukcji ran (1682)", [w(125, 1682, "Sebastianus Konieczny", "Poszkodowany", "Obdukcja ran oka, skroni i nosa")]),
    ("Sebastian", "Lewkowic", "[Leśnik?]", "Kraśnik", "Oskarżony o pobicie Sebastiana Koniecznego (1682)", [w(125, 1682, "Sebastianus Lewkowic [Leśnik?]", "Sprawca pobicia", "Pobicie Koniecznego")]),
    ("Sebastian", "Studziński", "Studzicki", "Kraśnik", "Mieszczanin protestujący przeciwko Kmiedze i Boczkowicowi (1682)", [w(125, 1682, "Sebastianus Studzicki", "Protestujący", "Pobicie w gospodzie na Rynku i kijem")]),
    ("Sebastian", "Kmiega", "", "Kraśnik", "Oskarżony o pobicie Sebastiana Studzickiego w gospodzie na Rynku (1682)", [w(125, 1682, "Sebastianus Kmiega", "Sprawca pobicia", "Pobicie Studzickiego")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part5.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja / Rola", "Warianty nazwiska", "Skany", "Zakres lat", "Liczba wystąpień"])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"].replace("]; ", "], "),
            p["wariant_nazwiska"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
        ])

print(f"Zapisano gen_data_j23_part5.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
