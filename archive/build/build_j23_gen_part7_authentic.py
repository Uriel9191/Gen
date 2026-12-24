import csv
import json

with open("gen_data_j23_part6.json", "r", encoding="utf-8") as f:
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
    ("Wojciech", "Krubewic", "[Krubewicz?]", "Kraśnik", "Rajca stary kraśnicki, świadek Różyckiego i sprzedawca ogrodu na Podlesiu (1680)", [w(151, 1680, "Wojciech Krubewic [Krubewicz?]", "Rajca / świadek", "Zajście w domu Mośka Żyda"), w(157, 1680, "Albertus Krubewic", "Sprzedający", "Ogród na Podlesiu"), w(158, 1680, "Albertus Krubewic", "Sprzedający", "Litkup na 50 złp z Kudrelskim"), w(161, 1680, "Albertus Krubewic", "Pozwany", "Areszt Marianny Błażejówny"), w(163, 1680, "Wojciech Krubewic", "Ławnik / świadek", "Taksa dóbr Balasowskich"), w(164, 1680, "Albertus Krubewic Consul", "Rajca / sprzedający", "Niwka za 50 złp dla Kafarskiego")]),
    ("Mosiek", "Żyd", "", "Kraśnik", "Gospodarz domu i pierwszy świadek Jana Grudniewicza (1680)", [w(151, 1680, "Mosiek Żyd", "Świadek", "Tumult Różyckich w Zapustną Niedzielę")]),
    ("Jakub", "Jakubowski", "[Jakóbowski?]", "Kraśnik", "Drugi świadek Jana Grudniewicza (1680)", [w(151, 1680, "Jakub Jakubowski [Jakóbowski?]", "Świadek", "Tumult Różyckich")]),
    ("Stanisław", "Raciborkowic", "[Raciborski?]", "Kraśnik", "Trzeci świadek Jana Grudniewicza (1680)", [w(152, 1680, "Stanisław Raciborkowic [Raciborski?]", "Świadek", "Tumult Różyckich")]),
    ("Stanisław", "Różycki", "", "Kraśnik", "Skazany na 3 dni więzienia na Bramie Kraśnickiej za pobicie Grudniewicza (1680)", [w(151, 1680, "Stanisław Różycki", "Sprawca", "Tumult w domu Mośka Żyda"), w(152, 1680, "Stanislaus Różycki", "Skazany", "3 dni więzienia na Bramie")]),
    ("Paweł", "Różycki", "", "Kraśnik", "Sprzedawca placu przy ul. Lubelskiej za 70 złp (1680)", [w(151, 1680, "Paweł Różycki", "Uczestnik zajścia", "Dom Mośka Żyda"), w(152, 1680, "Paulus Różycki", "Sprzedający", "Plac przy ul. Lubelskiej za 70 złp")]),
    ("Smul", "Moszkowic Żyd", "[Smulkowic?]", "Kraśnik", "Nabywca pustego placu przy ul. Lubelskiej za 70 złp (1680)", [w(152, 1680, "Smulkowic [Smul Moszkowic?]", "Kupujący", "Plac przy ul. Lubelskiej za 70 złp"), w(155, 1680, "Smul Judaeus", "Pozwany", "Protestacja Błażeja Pawła")]),
    ("Andrzej", "Kaczal", "", "Kraśnik", "Właściciel placu przy ul. Lubelskiej (1680)", [w(152, 1680, "Andrzej Kaczal", "Sąsiad", "Miedza placu przy ul. Lubelskiej")]),
    ("Michałowa", "Dabińska", "[Dabkowska?]", "Kraśnik", "Wdowa, właścicielka domu przy ul. Lubelskiej (1680)", [w(152, 1680, "Michałowa Dabińska [Dabkowska?] Vidua", "Sąsiadka", "Dom przy ul. Lubelskiej")]),
    ("Jan", "Tomaszewski", "", "Kraśnik", "Woźny przysięgły (sługa miejski) i świadek (1680)", [w(153, 1680, "Joannes Tomaszewski Bedellus", "Woźny", "Pozew na Żyda"), w(155, 1680, "Joannes Tomaszewski", "Woźny", "Niestanne o 20 złp"), w(170, 1680, "Jan Tomaszewski sługa miejski", "Świadek", "Pobicie Macieja Skrzypka przez Rosyńskiego")]),
    ("Jakub", "Smodzanowski", "", "Kraśnik", "Rajca kraśnicki protestujący przeciwko Marcinowi Sitarskiemu (1680)", [w(153, 1680, "Jacobus Smodzanowski Consul", "Rajca / protestujący", "Protestacja przeciwko Sitarskiemu")]),
    ("Marcin", "Sitarski", "", "Kraśnik", "Rajca kraśnicki w sporach kredytowych i majątkowych (1680)", [w(153, 1680, "Martinus Sitarski", "Rajca / pozwany", "Protestacja Smodzanowskiego"), w(155, 1680, "Martinus Sitarski", "Powód", "Spory z Kiechankiem"), w(156, 1680, "Martinus Sitarski", "Powód", "Niestanne Kiechanka"), w(157, 1680, "Martinus Sitarski", "Strona", "Relacja Balusiewica"), w(159, 1680, "Martinus Sitarski", "Powód", "Wyrok 10 złp na Kiechanka"), w(160, 1680, "Martinus Sitarski", "Powód", "Dług 15 złp"), w(162, 1680, "Marcin Sitarski", "Rajca / świadek", "Sprawa Jakuba Liska"), w(167, 1680, "Martinus Sitarski Consul", "Rajca / powód", "25 złp od Wojciecha Łasy"), w(173, 1680, "Martinus Sitarski", "Powód", "15 złp od Łasy"), w(174, 1680, "Martinus Sitarski", "Powód", "Dylacja na regestry")]),
    ("Stanisław", "Pochwała", "", "Kraśnik", "Nabywca domku na Podlesiu za 50 złp (1680)", [w(153, 1680, "Stanislaus Pochwała", "Kupujący", "Domek na Podlesiu"), w(154, 1680, "Stanisław Pochwała", "Kupujący", "Litkup na 50 złp")]),
    ("Krystyna", "Pionowa", "alias Bełżecka", "Kraśnik (Podlesie)", "Wdowa sprzedająca domek na Podlesiu za 50 złp (1680)", [w(153, 1680, "Christina Pionowa alias Bełżecka Vidua", "Sprzedająca", "Domek na Podlesiu"), w(154, 1680, "Krystyna Pionowa", "Sprzedająca", "50 złp")]),
    ("Stanisław", "Grzymek", "", "Kraśnik", "Ławnik i opiekun Krystyny Pionowej oraz Reginy Blechowej (1680)", [w(153, 1680, "Stanislaus Grzymek", "Opiekun", "Asysta przy sprzedaży Pionowej"), w(160, 1680, "Stanislaus Grzymek Scabinus", "Ławnik / opiekun", "Litkup Reginy Blechowej")]),
    ("Bernard", "Nowakowicz", "", "Kraśnik", "Opiekun Krystyny Pionowej przy sprzedaży domku (1680)", [w(153, 1680, "Bernardus Nowakowicz", "Opiekun", "Litkup na Podlesiu")]),
    ("Stanisław", "Paryszek", "", "Kraśnik (Podlesie)", "Sąsiad domku na Podlesiu (1680)", [w(153, 1680, "Stanisław Paryszek", "Sąsiad", "Miedza na Podlesiu")]),
    ("Jan", "Grzymek", "", "Kraśnik", "Ławnik i sąsiad na Podlesiu (1680)", [w(153, 1680, "Jan Grzymek", "Sąsiad", "Miedza na Podlesiu"), w(156, 1680, "Joannes Grzymek Scabinus", "Ławnik / powód", "11 złp za grunt od Dubaja"), w(167, 1680, "Joannes Grzymek", "Ławnik", "Sesja z 6 V 1680")]),
    ("Stanisław", "Babiarz", "[Babiarczyk?]", "Kraśnik", "Wierzyciel na 10 złp z ceny sprzedaży domku Pionowej (1680)", [w(154, 1680, "Stanisław Babiarz [Babiarczyk?]", "Wierzyciel", "10 złp z litkupu")]),
    ("Wojciech", "Kominkowic", "", "Kraśnik", "Powód o 100 złp pożyczki przeciwko Wojciechowi Kozie (1680)", [w(154, 1680, "Albertus Kominkowic", "Powód", "100 złp z ksiąg 1674 r.")]),
    ("Wojciech", "Koza", "", "Kraśnik", "Dłużnik na 100 złp wobec Wojciecha Kominkowica (1680)", [w(154, 1680, "Albertus Koza", "Pozwany", "Nakaz spłaty 100 złp")]),
    ("Jan", "Kiechanek", "", "Kraśnik", "Powód o szkodę w grochu i 10 złp długu (1680)", [w(154, 1680, "Joannes Kiechanek", "Powód", "Szkoda w grochu"), w(155, 1680, "Joannes Kiechanek", "Powód", "10 złp od Rebisza")]),
    ("Marcin", "Janaszkowic", "[Margina?]", "Kraśnik", "Pozwany przez Jana Kiechanka o szkodę w grochu (1680)", [w(154, 1680, "Margina [Marcin?] Janaszkowic", "Pozwany", "Szkoda w grochu")]),
    ("Józef", "Mazur", "", "Kraśnik", "Pozwany przez Jana Kiechanka o szkodę w grochu (1680)", [w(154, 1680, "Josephus Mazur", "Pozwany", "Szkoda w grochu")]),
    ("Wojciech", "Kostka", "", "Kraśnik", "Pozwany przez Jana Kiechanka o szkodę w grochu (1680)", [w(154, 1680, "Albertus Kostka", "Pozwany", "Szkoda w grochu")]),
    ("Wojciech", "Wardeszka", "", "Kraśnik", "Pozwany w sprawie grochu i zeznania o ostatniej woli ojca Andrzeja (1680)", [w(154, 1680, "Albertus Wardeszka", "Pozwany", "Szkoda w grochu"), w(174, 1680, "Albertus Wardeszka", "Syn / strona", "Zeznanie Madejczyka"), w(175, 1680, "Wojciech Wardeszka", "Syn", "Testament ojca")]),
    ("Wawrzyniec", "Kiechanek", "", "Kraśnik", "Brat Sebastiana, pozwany przez Sitarskiego i strona sporów (1680)", [w(155, 1680, "Laurentius Kiechanek", "Pozwany", "Dług po Sebastianie Kiechanku"), w(156, 1680, "Laurentius Kiechanek", "Powód / niestanny", "Łąka i pozew Sitarskiego"), w(157, 1680, "Laurentius Kiechanek", "Strona", "Relacja Balusiewica"), w(159, 1680, "Laurentius Kiechanek", "Pozwany", "10 złp i suknia u Żyda")]),
    ("Sebastian", "Kiechanek", "", "Kraśnik", "Zmarły brat Wawrzyńca Kiechanka (przed 1680)", [w(155, 1680, "Sebastianus Kiechanek", "Zmarły", "Spór o długi"), w(157, 1680, "Sebastian Kiechanek", "Zmarły", "Relacja Balusiewica")]),
    ("Grzegorz", "Rebisz", "[Rebik?]", "Kraśnik", "Pozwany przez Jana Kiechanka o 10 złp (1680)", [w(155, 1680, "Gregorius Rebisz [Rebik?]", "Pozwany", "Nakaz spłaty 10 złp")]),
    ("Błażej", "Paweł", "", "Kraśnik", "Protestujący przeciwko Żydowi Smulowi (1680)", [w(155, 1680, "Blasius Pawel", "Protestujący", "Protestacja przeciwko Smulowi")]),
    ("Katarzyna", "Chudzikowa", "", "Kraśnik", "Protestująca przeciwko Kłopotowej i w ugodzie z Zofią Pionową (1680)", [w(156, 1680, "Catharina Chudzikowa", "Protestująca", "Wyzwiska i wybicie drzwi"), w(157, 1680, "Catharina Chudzikowa", "Pozwana", "Ugoda z Zofią Pionową")]),
    ("Zofia", "Pionowa", "", "Kraśnik", "Powódka w sprawie o obelgi z Katarzyną Chudzikową (1680)", [w(157, 1680, "Sophia Pionowa", "Powódka", "Nakaz zgody i przeprosin")]),
    ("Maryna", "Błażejowa", "[Blazewiczowa?]", "Kraśnik", "Kładąca areszt na 10 złp w sprawie Krubewica (1680)", [w(157, 1680, "Marina Blazewiczowa [Błażejowa?]", "Aresztująca", "Areszt na 10 złp")]),
    ("Jan", "Kudrelski", "[Kudelski?]", "Kraśnik (Podlesie)", "Nabywca ogrodu na Podlesiu od Wojciecha Krubewica za 50 złp (1680)", [w(158, 1680, "Jan Kudrelski [Kudelski?]", "Kupujący", "Ogród na Podlesiu za 50 złp")]),
    ("Katarzyna", "Kudrelska", "[Kudelska?]", "Kraśnik (Podlesie)", "Żona Jana Kudrelskiego, współnabywczyni ogrodu (1680)", [w(158, 1680, "Katarzyna Kudrelska", "Kupująca", "Ogród na Podlesiu za 50 złp")]),
    ("Grzegorz", "Koza", "", "Kraśnik (Podlesie)", "Sąsiad ogrodu na Podlesiu (1680)", [w(158, 1680, "Grzegorz Koza", "Sąsiad", "Miedza na Podlesiu")]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Podwojski i ławnik kraśnicki (1680)", [w(157, 1680, "Joannes Chobelewski ViceAdvocatus", "Podwojski", "Litkup Krubewica"), w(158, 1680, "Joannes Chobelewski", "Podwojski", "Litkup Parsiny i wizja szkody"), w(160, 1680, "Joannes Chobelewski", "Podwojski", "Litkup Blechowej"), w(164, 1680, "Joannes Chobelewski", "Podwojski", "Litkup Kafarskiego"), w(167, 1680, "Joannes Chobelewski ViceAdvocatus", "Podwojski", "Sesja z 6 V 1680"), w(174, 1680, "Jan Chobelewski", "Ławnik", "Wizja szkód Bartoszka i Smolskiego")]),
    ("Sebastian", "Balusiewic", "", "Kraśnik", "Ławnik kraśnicki (relacja, wizje szkód, 1680)", [w(157, 1680, "Sebastianus Balusiewic Scabinus", "Ławnik / świadek", "Relacja w sprawie Kiechanka"), w(158, 1680, "Sebastian Balusiewic", "Ławnik", "Wizja szkody w życie"), w(174, 1680, "Sebastian Balusiewic", "Ławnik", "Wizja szkód Bartoszka i Smolskiego")]),
    ("Józef", "Balusiewic", "", "Kraśnik", "Ławnik kraśnicki dokonujący wizji szkody w życie (1680)", [w(158, 1680, "Józef Balusiewic", "Ławnik", "Wizja szkody Prokopka")]),
    ("Katarzyna", "Parsina", "[Parszowa?]", "Kraśnik", "Wdowa po rajcy Macieju Parsie, sprzedająca ogród za 50 złp (1680)", [w(158, 1680, "Catharina Parsina [Parszowa?] Vidua", "Sprzedająca", "Ogród przy kościółku szpitalnym za 50 złp"), w(159, 1680, "Katarzyna Parsina", "Sprzedająca", "Intromisja")]),
    ("Maciej", "Parsa", "", "Kraśnik", "Zmarły rajca kraśnicki, mąż Katarzyny Parsiny (przed 1680)", [w(158, 1680, "Mathias Parsa Consul", "Rajca (zmarły)", "Ogród przy kościółku szpitalnym")]),
    ("Tomasz", "Tłuczek", "[Tłuczka?]", "Kraśnik", "Nabywca ogrodu przy kościółku szpitalnym za 50 złp (1680)", [w(158, 1680, "Thomas Tłuczek [Tłuczka?]", "Kupujący", "Ogród za 50 złp"), w(159, 1680, "Tomasz Tłuczek", "Kupujący", "Intromisja")]),
    ("Marianna", "Tłuczkowa", "[Tłuczkowa?]", "Kraśnik", "Żona Tomasza Tłuczka, współnabywczyni ogrodu (1680)", [w(158, 1680, "Marianna Tłuczkowa", "Kupująca", "Ogród za 50 złp")]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Sąsiad ogrodu przy kościółku szpitalnym (1680)", [w(158, 1680, "Piotr Kołodziej", "Sąsiad", "Miedza ogrodu")]),
    ("Felix", "Żyd", "", "Kraśnik", "Powód przeciwko Jakubowi Liskowi o ćwierć roli (1680)", [w(159, 1680, "Felix Judaeus", "Powód", "Naruszenie aresztu ćwierci roli"), w(163, 1680, "Felix Judaeus", "Powód", "Sprawa z Liskiem o 120 złp")]),
    ("Jakub", "Lisek", "Lis", "Kraśnik", "Skazany na 15 grzywien za naruszenie aresztu w sprawie Żyda Felixa (1680)", [w(159, 1680, "Jacobus Lisek", "Skazany", "15 grzywien i 3 dni wieży"), w(161, 1680, "Jacobus Lis", "Strona", "Nakłady prawne"), w(162, 1680, "Jacobus Lisek", "Pozwany", "Zeznanie Sitarskiego"), w(163, 1680, "Jacobus Lis", "Pozwany", "Dylacja na kontrakt")]),
    ("Wojciech", "Łasa", "", "Kraśnik", "Mieszczanin w sporach z Sitarskim, Kominkiem, Chaimem Rzeźnikiem i Piaseckim (1680)", [w(160, 1680, "Albertus Łasa", "Powód", "1 złp za szkodę w stodole"), w(167, 1680, "Albertus Łasa", "Pozwany", "25 złp dla Sitarskiego i 100 złp dla Kominka"), w(168, 1680, "Albertus Łasa", "Pozwany / powód", "5 złp 15 gr dla Chaima; szkoda w stodole"), w(169, 1680, "Albertus Łasa", "Przysięgający", "Przysięga o szkodach"), w(172, 1680, "Albertus Łasa", "Pozwany", "100 złp dla Kominka"), w(173, 1680, "Łasa", "Pozwany", "15 złp dla Sitarskiego"), w(174, 1680, "Wojciech Łasa", "Pozwany", "Dylacja na regestry")]),
    ("Jan", "Mrożek", "[Mrotek?]", "Kraśnik", "Powód przeciwko Jakubowi Wardeszce o zniewagę słowną (1680)", [w(160, 1680, "Joannes Mrożek [Mrotek?]", "Powód", "Wyrok tydzień wieży dla Wardeszki")]),
    ("Jakub", "Wardeszka", "Wardęga", "Kraśnik", "Skazany na tydzień wieży i świadek Blechowej (1680)", [w(160, 1680, "Jacobus Wardeszka", "Skazany", "Tydzień wieży za zniewagę Mrożka"), w(162, 1680, "Jakub Wardęga [Wardeszka?]", "Świadek", "Targ Reginy Blechowej")]),
    ("Regina", "Blechowa", "", "Kraśnik (Piaski)", "Sprzedawczyni ćwierci ról na Piaskach Raganowi (60 złp) i Bartoszkowi (70 złp) (1680)", [w(160, 1680, "Regina Blechowa", "Sprzedająca", "Ćwierć roli na Piaskach"), w(161, 1680, "Regina Blechowa", "Sprzedająca", "60 złp od Ragana"), w(162, 1680, "Regina Blechowa", "Protestująca", "Przeciwko aresztowi Szadzika"), w(164, 1680, "Regina Blechowa", "Powódka", "Sprawa z Bartoszkiem"), w(165, 1680, "Regina Blechowa", "Sprzedająca", "Ćwierć Grzebieniowska za 70 złp")]),
    ("Paweł", "Madej", "", "Kraśnik", "Opiekun Reginy Blechowej i świadek Smolskiego (1680)", [w(160, 1680, "Paulus Madej", "Opiekun", "Litkup Blechowej"), w(173, 1680, "Paweł Madej", "Świadek", "Zajęcie świń Bartoszka"), w(174, 1680, "Paweł Madej", "Świadek", "Wizja szkód")]),
    ("Jan", "Ragan", "", "Kraśnik (Piaski)", "Nabywca ćwierci roli na Piaskach od Blechowej za 60 złp (1680)", [w(160, 1680, "Joannes Ragan", "Kupujący", "Ćwierć roli na Piaskach"), w(161, 1680, "Jan Ragan", "Kupujący", "60 złp"), w(162, 1680, "Jan Ragan", "Kupujący", "Areszt Szadzika"), w(165, 1680, "Jan Ragan", "Sąsiad", "Miedza na Piaskach"), w(173, 1680, "Jan Ragan", "Gospodarz", "Parobek Bartosz")]),
    ("Maryna", "Raganowa", "", "Kraśnik (Piaski)", "Żona Jana Ragana, współnabywczyni ćwierci roli (1680)", [w(160, 1680, "Marina consors Ragana", "Kupująca", "Ćwierć na Piaskach"), w(161, 1680, "Maryna Raganowa", "Kupująca", "60 złp")]),
    ("Marianna", "Błażejówna", "[Błazejówna?]", "Kraśnik", "Panna kładąca areszt na gruncie Wojciecha Krubewica (1680)", [w(161, 1680, "Marianna Błażejówna [Błazejówna?]", "Aresztująca", "Areszt gruntu Krubewica")]),
    ("Jan", "Chudzik", "", "Kraśnik", "Protestujący przeciwko Wawrzyńcowi Dadkowi o ogród (1680)", [w(161, 1680, "Joannes Chudzik", "Protestujący", "Spór o ogród")]),
    ("Tomasz", "Pański", "Paźkiewicz, [Jagiełka?]", "Kraśnik", "Ławnik, opiekun Reginy Blechowej i nabywca 6 zagonów od Foxa (1680)", [w(162, 1680, "Thomas Paźkiewicz [Jagiełka?]", "Opiekun / protestujący", "W imieniu Blechowej"), w(164, 1680, "Thomas Paźkiewicz", "Opiekun / sąsiad", "Spór z Bartoszkiem"), w(165, 1680, "Thomas Paźkiewicz", "Opiekun", "Litkup Blechowej"), w(166, 1680, "Thomas Paźkiewicz Scabinus", "Ławnik / kupujący", "6 zagonów od Foxa"), w(167, 1680, "Thomas Paźkiewicz", "Ławnik / kupujący", "6 zagonów za 50 złp")]),
    ("Jakub", "Szadzik", "", "Kraśnik", "Brat Grzegorza Szadzika (1680)", [w(162, 1680, "Jakub brat Grzegorza Szadzika", "Krewny", "Zeznanie Świetka")]),
    ("Wojciech", "Kiechan", "", "Kraśnik", "Drugi świadek w sprawie Jakuba Liska (1680)", [w(163, 1680, "Wojciech Kiechan", "Świadek", "Ogrody Balasowskie za 120 złp")]),
    ("Marcin", "Długi", "[Długi?]", "Kraśnik", "Czwarty świadek w sprawie Jakuba Liska (1680)", [w(163, 1680, "Marcin Długi [?]", "Świadek", "Wycena gruntu na 180 złp")]),
    ("Bartosz", "Kempka", "", "Kraśnik", "Piąty świadek w sprawie Jakuba Liska i Kiechanka (1680)", [w(163, 1680, "Bartosz Kempka", "Świadek", "Zapłata 120 złp Felixowi Żydowi")]),
    ("Wojciech", "Łysko", "", "Kraśnik", "Nabywca ćwierci Szadzikowskiej za 45 złp od Kacpra Świetka (1680)", [w(164, 1680, "Wojciech Łysko", "Wspomniany", "Sprawa Blechowej"), w(165, 1680, "Albertus Łysko", "Kupujący", "Ćwierć Szadzikowska za 45 złp"), w(173, 1680, "Wojciech Łysko", "Mąż świadka", "Mąż Agnieszki")]),
    ("Wojciech", "Pesik", "", "Stróża", "Poszkodowany poddany obdukcji ran (1680)", [w(165, 1680, "Albertus Pesik de Stroża", "Poszkodowany", "Obdukcja ran policzka, ucha i palców")]),
    ("Sebastian", "Poddaniecki", "[Poddaniecki?]", "Stróża [?]", "Oskarżony o pobicie Wojciecha Pesika ze Stróży (1680)", [w(165, 1680, "Sebastianus Poddaniecki [?]", "Sprawca pobicia", "Pobicie Pesika")]),
    ("Tomasz", "Pesik", "[Rebik?]", "Kraśnik", "Pozwany przez Krzysztofa Przystaka o zaoranie miedzy szpitalnej (1680)", [w(166, 1680, "Thomas Pesik [Rebik?]", "Pozwany", "Miedza szpitalna"), w(169, 1680, "Tomasz Pesik", "Wspomniany", "Bójka na jarmarku")]),
    ("Anna", "Foxowa", "", "Kraśnik", "Żona rajcy Grzegorza Foxa, współsprzedająca 6 zagonów za 50 złp (1680)", [w(166, 1680, "Anna Foxowa", "Sprzedająca", "6 zagonów w niwce Włochowskiej"), w(167, 1680, "Anna Foxowa", "Sprzedająca", "50 złp")]),
    ("Maciej", "Skibicki", "[Skibicki?]", "Kraśnik", "Powód przeciwko Kazimierzowi Rosyńskiemu o pobicie (1680)", [w(167, 1680, "Mathias Skibicki [?]", "Powód", "Spór o pobicie")]),
    ("Wojciech", "Kominek", "", "Kraśnik", "Powód przeciwko Wojciechowi Łasie o 100 złp (1680)", [w(167, 1680, "Albertus Kominek", "Powód", "100 złp długu"), w(172, 1680, "Albertus Kominek", "Powód", "Dylacja na 100 złp")]),
    ("Chaim", "Rzeźnik Żyd", "Chaia", "Kraśnik", "Powód przeciwko Wojciechowi Łasie o 5 złp 15 gr za mięso (1680)", [w(168, 1680, "Chaia Rzeźnik Judaeus", "Powód", "5 złp 15 gr za mięso")]),
    ("Piotr", "Prokopowicz", "[Prokopowicz?]", "Kraśnik", "Protestujący przeciwko Kazimierzowi Rosyńskiemu o złamanie drzwi (1680)", [w(169, 1680, "Petrus Prokopowicz [?]", "Protestujący", "Złamanie drzwi i kamień")]),
    ("Andrzej", "Panek", "", "Kraśnik", "Świadek Kazimierza Rosyńskiego o bójce na jarmarku (1680)", [w(169, 1680, "Andreas Panek", "Świadek", "Bójka Rosyńskiego ze Skrzypkiem")]),
    ("Józef", "Madejczyk", "[Madejczyk?]", "Kraśnik (Przedmieście)", "Protestujący przeciwko żonie Marcina Starobrata i świadek ostatniej woli Andrzeja Wardeszki (1680)", [w(169, 1680, "Josephus Madejczyk [?]", "Protestujący", "Obraza słowna"), w(170, 1680, "Josephus Madejczyk", "Powód", "Spór ze Starobratową"), w(174, 1680, "Józef Madejczyk", "Świadek", "Testament Andrzeja Wardeszki"), w(175, 1680, "Józef Madejczyk", "Świadek", "Podział majątku Wardeszków")]),
    ("Marcin", "Starobrat", "", "Kraśnik", "Mąż pozwanej w sprawie Józefa Madejczyka (1680)", [w(169, 1680, "Martinus Starobrat", "Mąż pozwanej", "Spór o krowę"), w(170, 1680, "Starobratowa", "Pozwana", "Dylacja na świadków")]),
    ("Dorota", "Szadzikówna", "Bartoszkowa", "Kraśnik", "Żona Wojciecha Bartoszka, poszkodowana przez Jana Smolskiego (1680)", [w(171, 1680, "Dorothea consors Alberti Bartoszek", "Poszkodowana", "Obdukcja ran"), w(173, 1680, "Bartoszkowa", "Strona", "Bójka ze Smolskim")]),
    ("Maciej", "Pielaszkowic", "Pielaszkiewic", "Kraśnik", "Opiekun wdowy Nawrockiej dochodzący 6 złp od Dadka (1680)", [w(172, 1680, "Mathias Pielaszkiewic", "Opiekun / powód", "6 złp od Dadka")]),
    ("Bartosz", "(parobek Ragana)", "", "Kraśnik", "Parobek Jana Ragana, drugi świadek Jana Smolskiego (1680)", [w(173, 1680, "Bartosz parobek Ragana", "Świadek", "Bójka Bartoszkowej ze Smolskim")]),
    ("Agnieszka", "Łyskowa", "", "Kraśnik", "Żona Wojciecha Łyski, świadek Wojciecha Bartoszka (1680)", [w(173, 1680, "Agnieszka żona Wojciecha Łyski", "Świadek", "Zajęcie świń Bartoszka")]),
    ("Andrzej", "Wardeszka", "[Wardęga?]", "Kraśnik", "Zmarły ojciec Wojciecha i Jakuba Wardeszków (przed 1680)", [w(174, 1680, "Andrzej Wardęga [Wardeszka?] stary", "Ojciec (zmarły)", "Ostatnia wola i podział majątku"), w(175, 1680, "Andrzej Wardeszka", "Testator (zmarły)", "Dwie klacze, izba biała, piekarnia, 50 złp długu")]),
]

for e in entries:
    merge_or_add(*e)

with open("gen_data_j23_part7.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part7.json ({len(gen_data)} unikalnych profili) oraz krasnik_j23_slownik_genealogiczny.csv.")
