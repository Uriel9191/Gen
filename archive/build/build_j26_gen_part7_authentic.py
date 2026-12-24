import csv
import json
import re

with open("gen_data_j26_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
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
        min_rok = years[0] if years else 1723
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


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# Skan 151
merge_or_add("Mikołaj", "Okoń", "Okuń", "Kraśnik", "Ławnik przysięgły i cechmistrz szewski (1723)", [
    w(151, 1723, "Mikołaj Okuń", "Deputowany", "Intromisja ogródka na Podlesiu"),
    w(154, 1723, "Mikołaj Okuń cechmistrz szewski", "Pozwany", "Spór z Szymonem Dudkowskim"),
    w(155, 1723, "Mikołaj Okuń", "Pozwany", "Protestacja Dudkowskiego o groźbę"),
    w(156, 1723, "Mikołaj Okuń cechmistrz szewski", "Pozwany", "Wyrok w sprawie Dudkowskiego"),
    w(157, 1723, "Mikołaj Okuń cechmistrz szewski", "Skazany", "Wyrok 3 dni więzienia w Bramie Krakowskiej i 6 grzywien"),
    w(166, 1723, "Mikołaj Okuń ławnik", "Deputowany", "Obdukcja ran Rubinka Moskowicza"),
])
merge_or_add("Jan", "Grymuza", "", "Kraśnik", "Pisarz miejski i ławnik kraśnicki (1723)", [
    w(151, 1723, "Jan Grymuza pisarz kraśnicki", "Deputowany", "Intromisja ogródka na Podlesiu"),
    w(152, 1723, "Jan Grymuza", "Pozwany", "Dług 5 fl. 24 gr u Marianki Szymonowiczowej"),
    w(166, 1723, "Jan Grymuza ławnik", "Deputowany", "Obdukcja ran Rubinka Moskowicza i wizja szkód"),
])
merge_or_add("(Stary)", "Ćwiek", "", "Kraśnik (Podlesie)", "Sąsiad ogródka Fuzyńskiego na Podlesiu (1723)", [w(151, 1723, "Ćwiek Stary", "Sąsiad gruntu", "Intromisja na Podlesiu")])
merge_or_add("Marcin", "Ćwiek", "", "Kraśnik (Podlesie)", "Syn Ćwieka Starego, sąsiad ogródka i świadek w inkwizycji (1723)", [
    w(151, 1723, "Marcin Ćwiek", "Sąsiad gruntu", "Intromisja ogródka Fuzyńskiego"),
    w(158, 1723, "Marcin Ćwiek", "Świadek", "Inkwizycja w sprawie Marianny Górnikowej"),
])
merge_or_add("Grzegorz", "Janoczek", "", "Kraśnik", "Młodszy, powód przeciw Wojciechowi Kozie o uderzenie (1723)", [w(151, 1723, "Grzegorz Janoczek młodszy", "Aktor", "Wyrok z 2 IV 1723")])
merge_or_add("Wojciech", "Koza", "", "Kraśnik", "Skazany za uderzenie Grzegorza Janoczka (1723)", [w(151, 1723, "Wojciech Koza", "Skazany", "Wyrok z 2 IV 1723")])
merge_or_add("Jędrzej", "Matusiak", "", "Kraśnik", "Protestujący przed sądem wójtowskim (1723)", [w(151, 1723, "Jędrzej Matusiak", "Protestujący", "Protestacja z 12 IV 1723")])
merge_or_add("(N)", "Trojanowski", "", "Kraśnik", "Właściciel półłanku na Krzyżule taksowanego na 140 fl. (1723)", [w(151, 1723, "Trojanowski", "Strona", "Spór z Biegajem i Wiatrakiem")])
merge_or_add("Stanisław", "Biegaj", "", "Kraśnik", "Strona w sprawach gruntowych, kwitacjach i protestacjach (1723)", [
    w(151, 1723, "Stanisław Biegaj", "Pozwany", "Taksa pola Trojanowskiego"),
    w(169, 1723, "Stanisław Biegaj", "Pozwany / Protestujący", "Spór z Wiatrznym i protestacja przeciw Tryczkowskiemu"),
    w(175, 1723, "Stanisław Biegaj", "Kwitujący", "Kwitacja z 14 fl. dla Szymona Wiatraka"),
])
merge_or_add("Szymon", "Wiatrak", "", "Kraśnik", "Świadek, strona i sukcesor roli Troyczakowskiej (1723)", [
    w(151, 1723, "Szymon Wiatrak", "Pozwany", "Spór z Trojanowskim"),
    w(156, 1723, "Szymon Wiatrak", "Świadek", "Zeznanie dla Wawrzyńcowej Zardzykowej"),
    w(175, 1723, "Szymon Wiatrak", "Kwitowany", "Odbiór 14 fl. z roli Troyczakowskiej"),
])
merge_or_add("Wojciech", "Tokarz", "", "Kraśnik", "Ławnik kraśnicki, taksator gruntów i wizytator szkód (1723)", [
    w(151, 1723, "Wojciech Tokarz", "Taksator", "Taksa półłanku na Krzyżule"),
    w(166, 1723, "Wojciech Tokarz ławnik", "Deputowany", "Wizja szkód na koniach i zbożu"),
    w(172, 1723, "Wojciech Tokarz ławnik kraśnicki", "Aktor", "Kontumacja przeciw Janowi Kempie"),
])
merge_or_add("Józef", "Zardzyk", "", "Kraśnik", "Taksator gruntów i arbiter w komplanacjach (1723)", [
    w(151, 1723, "Józef Zardzyk", "Taksator", "Taksa półłanku na Krzyżule"),
    w(160, 1723, "Józef Zardzyk", "Arbiter", "Komplanacja Grzymków z Moskalikiem"),
])
merge_or_add("Marcin", "Kempa", "", "Zarzecze (Kraśnik)", "Taksator gruntów oraz wójt protestujący przeciw Rodzonkowi (1723–1724)", [
    w(151, 1723, "Marcin Kempa", "Taksator", "Taksa półłanku na Krzyżule"),
    w(163, 1724, "Marcin Kempa wójt", "Protestujący", "Protestacja przeciw Janowi Rodzonkowi z 28 I 1724"),
])
merge_or_add("Tomasz", "Czelajczyk", "", "Kraśnik", "Taksator półłanku na Krzyżule (1723)", [w(151, 1723, "Tomasz Czelajczyk", "Taksator", "Taksa gruntu z 31 III 1723")])

# Skan 152–153
merge_or_add("Marianka", "Szymonowiczowa", "Marianka Szymonowiczowa", "Kraśnik", "Niewierna winiarka kraśnicka dochodząca licznych długów przed sądem (1723)", [
    w(152, 1723, "Marianka Szymonowiczowa", "Aktorka", "Spory z Szymańską, Grymuzą i Trojanowskim"),
    w(153, 1723, "Marianka Szymonowiczowa", "Aktorka", "Wyroki z Trojanowskim i Zyskiem"),
])
merge_or_add("Agnieszka", "Szymańska", "", "Kraśnik", "Pozwana o dług 33 fl. przez Mariankę Szymonowiczową do odrobku w winiarni (1723)", [w(152, 1723, "Agnieszka Szymańska", "Pozwana", "Wyrok z 31 III 1723")])
merge_or_add("Jakub", "Trojanowski", "", "Kraśnik", "Dłużnik Marianki Szymonowiczowej na sumę 22 fl. 10 gr (1723)", [
    w(152, 1723, "Jakub Trojanowski", "Pozwany", "Spór o dług 22 fl. 10 gr"),
    w(153, 1723, "Jakub Trojanowski", "Pozwany", "Wyrok o spłatę w dwóch ratach"),
])
merge_or_add("Jakub", "Zysk", "", "Kraśnik", "Dłużnik Marianki Szymonowiczowej i strona komplanacji z Lachmanową (1723)", [w(153, 1723, "Jakub Zysk", "Pozwany / Strona", "Długi u Marianki i Lachmanowej")])
merge_or_add("Stanisław", "Klichonek", "", "Kraśnik", "Zeznający w sprawie wozu Zardzykowego spod domu Mostowego (1723)", [w(153, 1723, "Stanisław Klichonek", "Świadek", "Zeznanie z 12 III 1723")])
merge_or_add("(N)", "Zardzyk", "", "Kraśnik", "Właściciel wozu wzmiankowanego w zeznaniu Stanisława Klichonka (1723)", [w(153, 1723, "Zardzyk", "Poszkodowany", "Zeznanie o wozie")])
merge_or_add("(N)", "Rodzonek", "", "Kraśnik", "Uczestnik zabrania wozu spod domu Mostowego (1723)", [w(153, 1723, "Rodzonek", "Wzmiankowany", "Zeznanie Klichonka")])
merge_or_add("(N)", "Mostowy", "", "Kraśnik", "Właściciel domu, spod którego zabrano wóz Zardzykowy (1723)", [w(153, 1723, "Mostowy", "Sąsiad", "Zeznanie Klichonka")])
merge_or_add("(N)", "Madejczyk", "", "Kraśnik", "Odbiorca tyłnika od wozu Zardzykowego (1723)", [w(153, 1723, "Madejczyk", "Wzmiankowany", "Zeznanie Klichonka")])
merge_or_add("(N)", "Lachmanowa", "", "Kraśnik", "Niewierna wierzycielka Jakuba Zyska w komplanacji o dług (1723)", [w(153, 1723, "Lachmanowa", "Strona ugody", "Komplanacja z 12 III 1723")])
merge_or_add("Jan", "Boguta", "", "Kraśnik", "Stryjeczny brat Andrzeja Boguty, w sporze o bękarctwo i dziale ogrodu (1723)", [
    w(153, 1723, "Jan Boguta", "Protestujący", "Protestacja przeciw Andrzejowi Bogucie"),
    w(154, 1723, "Jan Boguta", "Strona działu", "Podział ogrodu Bogucińskiego"),
    w(162, 1723, "Jan Boguta", "Aktor", "Wyrok w sprawie o bękarctwo"),
    w(163, 1723, "Jan Boguta", "Kwitowany", "Wypłata 10 fl. Andrzejowi Bogucie"),
])
merge_or_add("Andrzej", "Boguta", "", "Kraśnik", "Stryjeczny brat Jana Boguty, nabywca ogrodu Uleszczyńskiego, deputowany (1723)", [
    w(153, 1723, "Andrzej Boguta", "Pozwany", "Spór o bękarctwo"),
    w(154, 1723, "Andrzej Boguta", "Strona działu", "Podział ogrodu Bogucińskiego"),
    w(155, 1723, "Andrzej Boguta", "Nabywca", "Kupno ogrodu Uleszczyńskiego za 20 fl."),
    w(162, 1723, "Andrzej Boguta", "Pozwany", "Dekret z Janem Bogutą"),
    w(163, 1723, "Andrzej Boguta", "Kwitujący", "Kwitacja z 10 fl."),
    w(166, 1723, "Andrzej Boguta", "Deputowany", "Obdukcja ran Rubinka Moskowicza"),
])
merge_or_add("Jan", "Barankiewicz", "", "Kraśnik", "Świadek protestacji Jana Boguty przeciw Andrzejowi Bogucie (1723)", [w(153, 1723, "Jan Barankiewicz", "Świadek", "Protestacja z 7 IV 1723")])

# Skan 154–156
merge_or_add("Grzegorz", "Boguta", "", "Kraśnik", "Zmarły członek rodziny Bogutów, po którym część ogrodu objął Jan Boguta (1723)", [w(154, 1723, "nieboszczyk Grzegorz Boguta", "Spadkodawca", "Podział ogrodu Bogucińskiego")])
merge_or_add("Piotr", "Boguta", "", "Kraśnik", "Zmarły bezpotomnie członek rodziny Bogutów (1723)", [w(154, 1723, "zmarły bezpotomnie Piotr Boguta", "Spadkodawca", "Podział ogrodu Bogucińskiego")])
merge_or_add("Kazimierz", "Boguta", "", "Kraśnik", "Zmarły członek rodziny Bogutów, po którym część objął Andrzej Boguta (1723)", [w(154, 1723, "Kazimierz Boguta", "Spadkodawca", "Podział ogrodu Bogucińskiego")])
merge_or_add("Szymon", "Dudkowski", "", "Kraśnik", "Powód przeciw cechmistrzowi szewskiemu Mikołajowi Okuniowi (1723)", [
    w(154, 1723, "Szymon Dudkowski", "Aktor", "Spór z cechmistrzem Okuniem"),
    w(155, 1723, "Szymon Dudkowski", "Protestujący", "Protestacja o groźbę zabicia"),
    w(156, 1723, "Szymon Dudkowski", "Aktor", "Początek wyroku"),
    w(157, 1723, "Szymon Dudkowski", "Aktor", "Wyrok wygrany przeciw cechmistrzom"),
])
merge_or_add("Wawrzyńcowa", "Zardzykowa", "Zardzykowa", "Kraśnik", "Strona sporu z Andrzejem Bogutą i Jędrzejową Boguciną o owoce ze wspólnego drzewa (1723)", [
    w(154, 1723, "Wawrzyńcowa Zardzykowa", "Strona", "Dylacja na świadków"),
    w(156, 1723, "Wawrzyńcowa Zardzykowa", "Aktorka", "Wygrana sprawa o gruszki i śliwki"),
])
merge_or_add("Michał", "Żmigrod", "", "Kraśnik", "Sławetny mieszczanin, sprzedawca ogrodu Uleszczyńskiego, protestant i posłaniec urzędu (1723)", [
    w(155, 1723, "Michał Żmigrod", "Sprzedawca / Protestujący", "Sprzedaż ogrodu i protestacje przeciw Jarosławskiemu i Doraczyńskiemu"),
    w(156, 1723, "Michał Żmigrod", "Pozwany", "Sprawa z Doraczyńskim"),
    w(175, 1723, "sław. Michał Żmigrod", "Posłaniec sądowy", "Odesłanie w sprawie Lachmana i Barankowicza"),
])
merge_or_add("Jadwiga", "Dzikówna", "", "Kraśnik", "Żona Andrzeja Boguty, współnabywczyni ogrodu Uleszczyńskiego (1723)", [w(155, 1723, "Jadwiga Dzikówna", "Nabywczyni", "Kupno ogrodu Uleszczyńskiego")])
merge_or_add("Jędrzej", "Jarosławski", "", "Urzędów", "Mieszczanin urzędowski pozwany przez Michała Żmigroda o najście z pistoletem (1723)", [w(155, 1723, "Jędrzej Jarosławski mieszczanin urzędowski", "Pozwany", "Protestacja z 12 IV 1723")])
merge_or_add("Sobestyjan", "Doraczyński", "", "Kraśnik", "Strona w sporach z Michałem Żmigrodem i komplanacji ze Stanisławem Starowiejskim (1723)", [
    w(155, 1723, "Sobestyjan Doraczyński", "Pozwany", "Protestacja Żmigroda"),
    w(156, 1723, "Sobestyjan Doraczyński", "Aktor", "Sprawa przeciw Żmigrodowi"),
    w(168, 1723, "Sobestyjan Doraczyński", "Strona ugody", "Komplanacja ze Starowiejskim"),
    w(169, 1723, "Sobestyjan Doraczyński", "Strona ugody", "Zakończenie komplanacji"),
])
merge_or_add("Jakub", "Giziński", "", "Kraśnik", "Sławetny burmistrz/rezydent oddający rezydencję Wawrzyńcowi Plaszczykowi (1723)", [
    w(156, 1723, "Jakub Giziński", "Sędzia / Rezydent", "Sąd pod rezydencją z 13 IV 1723"),
    w(163, 1723, "Jakub Giziński", "Ustępujący rezydent", "Przekazanie rezydencji z 25 V 1723"),
])
merge_or_add("Jędrzejowa", "Bogucina", "Bogucina", "Kraśnik", "Skazana za obrywanie gruszek i śliwek ze wspólnego pnia oraz spór z Wawrzyńcową Zardzykową (1723)", [w(156, 1723, "Jędrzejowa Bogucina", "Skazana", "Wyrok z 21 IV 1723")])

# Skan 157–159
merge_or_add("Kazimierz", "Wróbel", "", "Borów", "Mieszczanin z Borowa okradziony na 12 talarów bitych podczas noclegu u Żyda Leybusia (1723)", [
    w(157, 1723, "Kazimierz Wróbel mieszczanin z Borowa", "Aktor", "Sprawa o kradzież z 26 IV 1723"),
    w(158, 1723, "Kazimierz Wróbel", "Aktor", "Dekret o przysięgę pozwanych"),
])
merge_or_add("Andrzej", "Lasotowicz", "", "Bobrów", "Pozwany w sprawie kradzieży u Żyda Leybusia (1723)", [w(157, 1723, "Andrzej Lasotowicz z Bobrowa", "Pozwany", "Sprawa Kazimierza Wróbla")])
merge_or_add("Franciszek", "Mazowski", "", "Borzęcin", "Pozwany kowal z Borzęcina w sprawie kradzieży u Żyda Leybusia (1723)", [w(157, 1723, "Franciszek Mazowski", "Pozwany", "Sprawa Kazimierza Wróbla")])
merge_or_add("Andrzej", "Łosakowicz", "", "Borzęcin", "Kowal z Borzęcina pozwany w sprawie kradzieży na noclegu (1723)", [w(157, 1723, "Andrzej Łosakowicz kowal z Borzęcina", "Pozwany", "Sprawa Kazimierza Wróbla")])
merge_or_add("Kazimierz", "Sadzik", "", "Przykłody", "Mieszkaniec wsi Przykłody pozwany w sprawie kradzieży na noclegu (1723)", [w(157, 1723, "Kazimierz Sadzik ze wsi Przykłody", "Pozwany", "Sprawa Kazimierza Wróbla")])
merge_or_add("Leybuś", "Aizykowicz", "Leybuś Aizykowicz", "Kraśnik", "Żyd kraśnicki utrzymujący dom noclegowy i winiarnię, w sporach z Stanisławem Bałatą (1723)", [
    w(157, 1723, "Leybuś Aizykowicz", "Gospodarz noclegu", "Sprawa kradzieży u Wróbla"),
    w(158, 1723, "Leybuś Aizykowicz", "Gospodarz noclegu", "Zgaszenie świecy w komorze"),
    w(165, 1723, "Leybuś Aizykowicz", "Aktor", "Dylacja i kontumacja przeciw Stanisławowi Bałacie"),
    w(166, 1723, "Leybuś Aizykowicz", "Aktor", "Dylacja z 16 VI 1723"),
])
merge_or_add("Marianna", "Górnikowa", "Górnikowa", "Kraśnik", "Wdowa po Stanisławie Dudku, obecna żona Marcina Górnika, dochodząca posagu córki (1723)", [
    w(158, 1723, "Marianna Górnikowa", "Aktorka", "Inkwizycja przeciw Tomaszowej Janoczkowej"),
    w(159, 1723, "Marianna Górnikowa", "Aktorka", "Wyrok o 12 fl. posagu dla córki"),
])
merge_or_add("Stanisław", "Dudek", "", "Kraśnik", "Zmarły pierwszy mąż Marianny Górnikowej, dłużnik Panny Zamoyskiej (1723)", [
    w(158, 1723, "nieboszczyk Stanisław Dudek", "Spadkodawca", "Zeznania o długach"),
    w(159, 1723, "nieboszczyk Stanisław Dudek", "Spadkodawca", "Wyrok posagowy"),
])
merge_or_add("Marcin", "Górnik", "", "Kraśnik", "Drugi mąż Marianny po Stanisławie Dudku (1723)", [
    w(158, 1723, "Marcin Górnik", "Mąż aktorki", "Inkwizycja z 26 IV 1723"),
    w(159, 1723, "Marcin Górnik", "Mąż aktorki", "Wyrok z 28 IV 1723"),
])
merge_or_add("Tomaszowa", "Janoczkowa", "Janoczkowa", "Kraśnik", "Pozwana o długi i posag przez Mariannę Górnikową (1723)", [
    w(158, 1723, "Tomaszowa Janoczkowa", "Pozwana", "Inkwizycja majątkowa"),
    w(159, 1723, "Tomaszowa Janoczkowa Kanaskowa", "Skazana", "Nakaz zapłaty 12 fl."),
])
merge_or_add("Matyjasz", "Kidacz", "", "Kraśnik", "Pierwszy świadek w inkwizycji Marianny Górnikowej (1723)", [w(158, 1723, "Matyjasz Kidacz", "Świadek", "Zeznanie z 26 IV 1723")])
merge_or_add("Jejmość Panna", "Zamoyska", "Zamoyska", "Kraśnik / Ordynacja Zamoyska", "Wierzycielka Stanisława Dudka na sumę 100 fl. (1723)", [
    w(158, 1723, "Jejmość Panna Zamoyska", "Wierzycielka", "Zeznanie Kidacza"),
    w(159, 1723, "Panna Zamoyska", "Wierzycielka", "Zeznanie Janoczkowej"),
])
merge_or_add("(N)", "Janoczek", "", "Kraśnik", "Uczestnik targu o źrebię za 120 fl. ze Stanisławem Dudkiem (1723)", [w(158, 1723, "Janoczek", "Wzmiankowany", "Zeznanie Kidacza")])
merge_or_add("(N)", "Majowski", "", "Kraśnik", "Właściciel domu, w którym rozliczano dług 160 fl. (1723)", [w(158, 1723, "Majowski", "Właściciel domu", "Zeznanie Marcina Ćwieka")])
merge_or_add("Tomasz", "Zdyb", "", "Kraśnik", "Trzeci świadek w inkwizycji Marianny Górnikowej oraz ojciec Józefa Zdyba (1723)", [
    w(159, 1723, "Tomasz Zdyb", "Świadek", "Zeznanie z 26 IV 1723"),
    w(161, 1723, "Tomasz Zdyb", "Ojciec pozwanego", "Protestacja Marcinowej Jaskowej"),
])
merge_or_add("Andrzej", "Moskalik", "", "Kraśnik", "Pobity cepami w stodole Pana Błażowskiego przez Grzymków (1723)", [
    w(159, 1723, "Andrzej Moskalik", "Protestujący", "Protestacja z 30 IV 1723"),
    w(160, 1723, "Andrzej Moskalik", "Strona ugody", "Komplanacja z Grzymkami"),
])
merge_or_add("Mikołaj", "Grzymek", "", "Kraśnik", "Syn Andrzeja Grzymka, oskarżony o pobicie Andrzeja Moskalika cepami (1723)", [
    w(159, 1723, "Mikołaj Grzymek", "Pozwany", "Protestacja Moskalika"),
    w(160, 1723, "Mikołaj Grzymek", "Strona ugody", "Komplanacja z Moskalikiem"),
])
merge_or_add("Wojciech", "Grzymek", "", "Kraśnik", "Oskarżony o pobicie Andrzeja Moskalika cepami (1723)", [w(159, 1723, "Wojciech Grzymek", "Pozwany", "Protestacja z 30 IV 1723")])
merge_or_add("Andrzej", "Błażowski", "Błażowski", "Kraśnik (okoliczny dwór)", "Urodzony Pan, właściciel stodoły, w sporze z Łukaszem Bujakiem o konfuzję z koniem (1723)", [
    w(159, 1723, "Pan Błażowski", "Właściciel stodoły", "Protestacja Moskalika"),
    w(160, 1723, "Urodzony Pan Andrzej Błażowski", "Aktor", "Spór z Łukaszem Bujakiem"),
])
merge_or_add("Sobestyjan", "Koraczek", "", "Kraśnik", "Protestujący przeciw Jakubowi Tryczałkowi o uderzenie podkowcem w głowę i palec (1723)", [w(159, 1723, "Sobestyjan Koraczek", "Protestujący", "Protestacja z 30 IV 1723")])
merge_or_add("Jakub", "Tryczałek", "", "Kraśnik", "Oskarżony o uderzenie Sobestyjana Koraczka podkowcem (1723)", [w(159, 1723, "Jakub Tryczałek", "Pozwany", "Protestacja z 30 IV 1723")])

# Skan 160–163
merge_or_add("Andrzej", "Grzymek", "", "Kraśnik", "Ojciec Mikołaja, strona komplanacji z Andrzejem Moskalikiem (1723)", [w(160, 1723, "Andrzej Grzymek", "Strona ugody", "Komplanacja z 30 IV 1723")])
merge_or_add("(N)", "Grzymkowa", "", "Kraśnik", "Żona Andrzeja Grzymka, strona komplanacji z Moskalikiem (1723)", [w(160, 1723, "Grzymkowa", "Strona ugody", "Komplanacja z 30 IV 1723")])
merge_or_add("Szymon", "Jankiewicz", "", "Kraśnik", "Arbiter w komplanacji oraz ustępujący rezydent naprawiający bęben miejski (1723)", [
    w(160, 1723, "Szymon Jankiewicz", "Arbiter", "Komplanacja Grzymków z Moskalikiem"),
    w(163, 1723, "Szymon Jankiewicz", "Były rezydent", "Wzmianka o naprawie bębna miejskiego"),
])
merge_or_add("Łukasz", "Bujak", "", "Kraśnik", "Pozwany przez Urodzonego Pana Andrzeja Błażowskiego o konfuzję z nowym koniem (1723)", [w(160, 1723, "Łukasz Bujak", "Pozwany", "Dylacja z 14 V 1723")])
merge_or_add("Wawrzyniec", "Kozłowski", "", "Kraśnik", "Protestujący przeciw Janowi Zardzykowi o pobicie pięściami o lulę (1723)", [w(160, 1723, "Wawrzyniec Kozłowski", "Protestujący", "Protestacja z 19 V 1723")])
merge_or_add("Jan", "Zardzik", "", "Kraśnik", "Pozwany przez Wawrzyńca Kozłowskiego i Bartłomieja Rymarczyka (1723)", [
    w(160, 1723, "Jan Zardzyk", "Pozwany", "Protestacja Kozłowskiego"),
    w(173, 1723, "Jan Zardzyk", "Aktor", "Spór z Bartłomiejem Rymarczykiem"),
])
merge_or_add("Marcinowa", "Jaskowa", "Jaskowa", "Kraśnik", "Uczciwa protestująca przeciw Józefowi Zdybiowi o najście i pobicie (1723)", [w(161, 1723, "Marcinowa Jaskowa", "Protestująca", "Protestacja z V 1723")])
merge_or_add("Józef", "Zdyb", "", "Kraśnik", "Syn Tomasza Zdyba oskarżony o najście i pobicie Marcinowej Jaskowej (1723)", [w(161, 1723, "Józef Zdyb", "Pozwany", "Protestacja z V 1723")])
merge_or_add("Maryanna", "Chudzikówna", "", "Kraśnik", "Aktorka wygrywająca proces z Marcinową o 25 łokci płótna (1723)", [w(161, 1723, "Maryanna Chudzikówna", "Aktorka", "Dekret z V 1723")])
merge_or_add("(N)", "Marcinowa", "", "Kraśnik", "Skazana na zwrot 25 łokci płótna i 13 fl. Maryannie Chudzikównie (1723)", [w(161, 1723, "Marcinowa", "Skazana", "Dekret z V 1723")])
merge_or_add("Matyjasz", "Fraszka", "", "Kraśnik", "Młynarz i strona procesów o zboże, gorzałkę i owies (1723)", [
    w(161, 1723, "Matyjasz Fraszka młynarz", "Aktor / Pozwany", "Spór o żyto i pszenicę"),
    w(162, 1723, "Matyjasz Fraszka", "Skazany", "Wyrok o przeprosiny i 2 dni więzienia"),
    w(166, 1723, "Matyjasz Fraszka", "Pozwany", "Sprawa Marcinowej Pawłowej"),
])
merge_or_add("(N)", "Wiktorski", "", "Kraśnik", "Współpowód z Matyjaszem Fraszką w sprawie zbożowej (1723)", [w(161, 1723, "Wiktorski", "Aktor", "Sprawa z młynarzem Fraszką")])
merge_or_add("Leyba", "Herszkowicz", "Leyba Herszkowicz", "Kraśnik", "Żyd wierzyciel na 4 korce żyta w sporze Fraszków (1723)", [w(161, 1723, "Leyba Herszkowicz", "Wierzyciel", "Spór o 4 korce żyta")])
merge_or_add("Tomasz", "Czelaj", "", "Kraśnik", "Powód przeciw Józefowi Chudzikowi (1723)", [w(162, 1723, "Tomasz Czelaj", "Aktor", "Dylacja z 20 V 1723")])
merge_or_add("Józef", "Chudzik", "", "Kraśnik", "Pozwany przez Tomasza Czelaja (1723)", [w(162, 1723, "Józef Chudzik", "Pozwany", "Dylacja z 20 V 1723")])
merge_or_add("Sobestyjan", "Bartosik", "", "Kraśnik", "Młodzieniec wygrywający sprawę o pobicie na drodze przeciw Kazimierzowi Tokarczykowi (1723)", [w(162, 1723, "Sobestyjan Bartosik młodzian", "Aktor", "Wyrok z 21 V 1723")])
merge_or_add("Kazimierz", "Tokarczyk", "", "Kraśnik", "Skazany za pobicie Sobestyjana Bartosika na drodze dobrowolnej (1723)", [w(162, 1723, "Kazimierz Tokarczyk", "Skazany", "Wyrok z 21 V 1723")])
merge_or_add("Jadwiga", "Bogucina", "Boguta", "Kraśnik", "Żona Andrzeja Boguty, kwitująca z nim 10 fl. od Jana Boguty (1723)", [w(163, 1723, "Jadwiga Małżonka Jego", "Kwitująca", "Kwitacja z 22 V 1723")])
merge_or_add("Wawrzyniec", "Plaszczyk", "", "Kraśnik", "Sławetny mieszczanin obejmujący rezydencję po Jakubie Gizińskim (1723)", [w(163, 1723, "Wawrzyniec Plaszczyk", "Nowy rezydent", "Przekazanie rezydencji z 25 V 1723")])
merge_or_add("Jan", "Rodzonek", "", "Kraśnik", "Mieszczanin w sporach z wójtem Marcinem Kempą oraz Marcinem Zypą, deputowany do obdukcji (1723–1724)", [
    w(163, 1724, "Jan Rodzonek", "Pozwany", "Protestacja Marcina Kempy z 28 I 1724"),
    w(166, 1723, "Jan Rodzonek", "Deputowany", "Obdukcja ran Rubinka Moskowicza"),
    w(169, 1723, "Jan Rodzonek", "Pozwany", "Protestacja Marcina Zypy o krowę"),
])

# Skan 164–166
merge_or_add("Tomasz", "Krawczyk", "", "Chruślina", "Złodziej zeznający o kradzieżach u Jakuba Krawca, w Olbięcinie i u Żyda Budzynia (1723)", [w(164, 1723, "Tomasz Krawczyk ze wsi Chruśliny", "Przesłuchiwany", "Konfesata sądowa")])
merge_or_add("Jakub", "Krawiec", "", "Chruślina / Kraśnik", "Poszkodowany wyłupaniem komór przez złodzieja Tomasza Krawczyka (1723)", [w(164, 1723, "Jakub Krawiec", "Poszkodowany", "Konfesata Tomasza Krawczyka")])
merge_or_add("Wojciech", "Łotos", "", "Chruślina / Kraśnik", "Wspólnik lub świadek wzmiankowany w konfesacie Tomasza Krawczyka (1723)", [w(164, 1723, "Wojciech Łotos", "Wzmiankowany", "Konfesata Tomasza Krawczyka")])
merge_or_add("(N)", "Obrampalski", "", "Kraśnik", "Towarzysz wskazany w konfesacie kradzieży u Żyda Budzynia (1723)", [w(164, 1723, "P. Obrampalski", "Wzmiankowany", "Konfesata Tomasza Krawczyka")])
merge_or_add("(N)", "Budzyń", "", "Przedmieście (Kraśnik)", "Żyd na przedmieściu, któremu skradziono pistolety i konia (1723)", [w(164, 1723, "Żyd Budzyń", "Poszkodowany", "Konfesata Tomasza Krawczyka")])
merge_or_add("Stanisław", "Bałata", "", "Kraśnik", "Winiarz niewiernego Leybusia Aizykowicza skazany zaocznie w sprawie o konie (1723)", [
    w(165, 1723, "Stanisław Bałata winiarz", "Skazany", "Kontumacja z 14 VI 1723"),
    w(166, 1723, "Stanisław Bałata", "Pozwany", "Dylacja z 16 VI 1723"),
])
merge_or_add("Marcin", "Zypa", "", "Kraśnik", "Uczciwy w sporach z Wojciechem Zardzykiem i Janem Rodzonkiem (1723)", [
    w(165, 1723, "Mar. Zypa", "Aktor", "Prezentacja pieniędzy przez Zardzyka"),
    w(169, 1723, "Mar. Zypa", "Protestujący", "Protestacja przeciw Janowi Rodzonkowi"),
])
merge_or_add("Wojciech", "Zardzik", "", "Kraśnik", "Pozwany okazujący pieniądze przed sądem według dekretu z Marcinem Zypą (1723)", [w(165, 1723, "Wojciech Zardzik", "Pozwany", "Sprawa z 14 VI 1723")])
merge_or_add("Marcin", "Bednarz", "", "Kraśnik", "Współpowód z Babą Szpytałową przeciw Bartłomiejowi Zdybowi (1723)", [w(165, 1723, "Marcin Bednarz", "Aktor", "Wyrok z 14 VI 1723")])
merge_or_add("Baba", "Szpytałowa", "Szpytałowa", "Kraśnik", "Pobita przez Bartłomieja Zdyba (1723)", [w(165, 1723, "Baba Szpytałowa", "Aktorka", "Wyrok z 14 VI 1723")])
merge_or_add("Bartłomiej", "Zdyb", "", "Kraśnik", "Skazany na grzywny i 2 dni więzienia za pobicie Baby Szpytałowej (1723)", [w(165, 1723, "Bartłomiej Zdyb", "Skazany", "Wyrok z 14 VI 1723")])
merge_or_add("Rubinek", "Moskowicz", "Rubinek Moskowicz", "Kraśnik", "Niewierny obywatel kraśnicki porąbany siekierą w garncarni przez ks. Piotra Chrapowskiego (1723)", [
    w(166, 1723, "Rubinek Moskowicz Oby. Kraś.", "Poszkodowany", "Obdukcja z 15 VI 1723"),
    w(172, 1723, "Rubinek Moskowicz", "Aktor", "Spór z Kazimierzem Czachowskim"),
    w(173, 1723, "Rubinek Moskowicz", "Aktor", "Dylacja w sprawie z Czachowskim"),
])
merge_or_add("Piotr", "Chrapowski", "", "Kraśnik", "Wielebny JMC Ksiądz kanonik regularny kraśnicki oskarżony o porąbanie siekierą Rubinka Moskowicza (1723)", [w(166, 1723, "Wielebny JMC Ksiądz Piotr Chrapowski kanonik regularny", "Sprawca", "Obdukcja z 15 VI 1723")])
merge_or_add("Adam", "Sokołowicz", "", "Kraśnik", "Sławetny deputat Najwyższy JM Pana Starosty Zamoyskiego oglądający rany Rubinka Moskowicza (1723)", [w(166, 1723, "Adam Sokołowicz Deputat Starostwa Zamoyskiego", "Deputowany", "Obdukcja z 15 VI 1723")])
merge_or_add("Jan", "Barankowicz", "", "Kraśnik", "Sławetny podwójci kraśnicki i dłużnik Lachmana Słomowicza na znaczne sumy za miód (1723)", [
    w(166, 1723, "Jan Barankowicz Podwójci", "Deputowany", "Obdukcja ran Rubinka Moskowicza"),
    w(167, 1723, "Jan Barankowicz", "Pozwany", "Spory z Lachmanem Słomowiczem"),
    w(168, 1723, "Jan Barankowicz", "Skazany", "Dekret z 5 VII 1723"),
    w(175, 1723, "Jan Barankowicz", "Pozwany", "Manifestacja Lachmana z 29 VII 1723"),
])
merge_or_add("Marcinowa", "Pawłowa", "Pawłowa", "Kraśnik", "Współpowódka z zięciem Wawrzyńcem przeciw Matyjaszowi Fraszce (1723)", [w(166, 1723, "Marcinowa Pawłowa", "Aktorka", "Wyrok z 25 VI 1723")])
merge_or_add("Wawrzyniec", "(zięć Marcinowej Pawłowej)", "Wawrzyniec", "Kraśnik", "Zięć Marcinowej Pawłowej wygrywający sprawę o dług i zboże przeciw Matyjaszowi Fraszce (1723)", [w(166, 1723, "Wawrzyniec zięć Pawłowej", "Aktor", "Wyrok z 25 VI 1723")])

# Skan 167–170
merge_or_add("(N)", "Starowski", "", "Kraśnik (okolice)", "Jegomość Pan poszkodowany w zbożu i sianie według wizji urzędowej (1723)", [w(167, 1723, "Jegomość Pan Starowski", "Poszkodowany", "Wizja szkód")])
merge_or_add("(NN)", "Gurewicz", "", "Kraśnik", "Pozwani o poczynienie szkód w zbożu i sianie Pana Starowskiego (1723)", [w(167, 1723, "Gurewiczowie", "Wskazani sprawcy", "Wizja szkód")])
merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "Niewierny wierzyciel dochodzący długów za miód od Jana Barankowicza i Józefa Wilka (1723)", [
    w(167, 1723, "Lachman Słomowicz", "Aktor", "Spory z Barankowiczem"),
    w(168, 1723, "Lachman Słomowicz", "Aktor", "Wyrok z Barankowiczem i kontumacja Wilka"),
    w(175, 1723, "Lachman Słomowicz", "Manifestujący", "Manifestacja z 29 VII 1723"),
])
merge_or_add("Stanisławowa", "Szafrankowa", "Szafrankowa", "Kraśnik", "Protestująca przeciw Marcinowej Koszowej o pobicie i wyzwiska (1723)", [w(167, 1723, "Stanisławowa Szafrankowa", "Protestująca", "Protestacja z 3 VII 1723")])
merge_or_add("Marcinowa", "Koszowa", "Koszowa", "Kraśnik", "Oskarżona o pobicie Stanisławowej Szafrankowej (1723)", [w(167, 1723, "Marcinowa Koszowa", "Pozwana", "Protestacja z 3 VII 1723")])
merge_or_add("Józef", "Wilk", "", "Kraśnik", "Skazany kontumacyjnie za niestawiennictwo z powództwa Lachmana Słomowicza (1723)", [w(168, 1723, "Józef Wilk", "Contumax", "Kontumacja z 5 VII 1723")])
merge_or_add("Jan", "Brzechowski", "", "Kraśnik", "Powód przeciw Wojciechowi Czosnkowiczowi o kontusz, miód i gruszki (1723)", [w(168, 1723, "Jan Brzechowski", "Aktor", "Wyrok z 5 VII 1723")])
merge_or_add("Wojciech", "Czosnkowicz", "", "Kraśnik", "Pozwany o kontusz zastawiony u matki, miód i gruszki przez Jana Brzechowskiego (1723)", [w(168, 1723, "Wojciech Czosnkowicz", "Pozwany", "Wyrok z 5 VII 1723")])
merge_or_add("Stanisław", "Starowiejski", "", "Kraśnik", "Cechmistrz zawierający komplanację z Sobestyjanem Doraczyńskim (1723)", [
    w(168, 1723, "Stanisław Starowiejski cechmistrz", "Strona ugody", "Komplanacja z 5 VII 1723"),
    w(169, 1723, "Stanisław Starowiejski", "Strona ugody", "Zakończenie komplanacji"),
])
merge_or_add("Paweł", "Wiatrzny", "", "Kraśnik", "Powód przeciw Stanisławowi i Bartłomiejowi Biegajom (1723)", [w(169, 1723, "Paweł Wiatrzny", "Aktor", "Dylacja z 5 VII 1723")])
merge_or_add("Bartłomiej", "Biegaj", "", "Kraśnik", "Pozwany wspólnie ze Stanisławem Biegajem przez Pawła Wiatrznego (1723)", [w(169, 1723, "Bartłomiej Biegaj", "Pozwany", "Dylacja z 5 VII 1723")])
merge_or_add("Jan", "Skarżniak", "", "Kraśnik", "Osoba niezbędna do zakończenia sporu Wiatrznego z Biegajami (1723)", [w(169, 1723, "Jan Skarżniak", "Wzmiankowany", "Dylacja z 5 VII 1723")])
merge_or_add("Ćwiek", "Tryczkowski", "", "Kraśnik", "Zmarły, którego sukcesorom Stanisław Biegaj zarzuca zabranianie siewu (1723)", [w(169, 1723, "Ćwiek Tryczkowski", "Wzmiankowany", "Protestacja Stanisława Biegaja")])
merge_or_add("Szymon", "Kudreła", "", "Blinów (Ordynacja Zamoyska)", "Pracowity ze wsi Blinowa pobity w zajściu z 15 VII 1723", [w(169, 1723, "pracowity Szymon Kudreła ze wsi Blinowa", "Poszkodowany", "Obdukcja z 15 VII 1723")])
merge_or_add("Wojciech", "Kosidło", "", "Polinów", "Pracowity ze wsi Polinowa z raną na lewej ręce z 15 VII 1723", [w(169, 1723, "pracowity Wojciech Kosidło ze wsi Polinowa", "Poszkodowany", "Obdukcja z 15 VII 1723")])
merge_or_add("Benedykt", "Rzeczycki", "", "Kraśnik (szlachta)", "Szlachetnie urodzony Pan pobity przez poddanego z Blinowa Dzierżęgała kołodzieja (1723)", [
    w(169, 1723, "szl. Benedykt Rzeczycki", "Poszkodowany", "Obdukcja z 15 VII 1723"),
    w(170, 1723, "Benedykt Rzeczycki", "Poszkodowany", "Dokończenie obdukcji"),
])
merge_or_add("(N)", "Dzierżęgał", "", "Blinów", "Poddany z Blinowa, kołodziej oskarżony o pobicie szl. Benedykta Rzeczyckiego (1723)", [w(170, 1723, "Dzierżęgał kołodziej z Blinowa", "Sprawca", "Obdukcja Rzeczyckiego")])
merge_or_add("Paweł", "Tokarz", "", "Kraśnik", "Młodzian protestujący przeciw Sobestyjanowi Bireckiemu o pobicie i podrapanie szyi (1723)", [w(170, 1723, "Paweł Tokarz młodzian", "Protestujący", "Protestacja z VII 1723")])
merge_or_add("Sobestyjan", "Birecki", "", "Kraśnik", "Pozwany przez Pawła Tokarza o pobicie (1723)", [w(170, 1723, "Sobestyjan Birecki", "Pozwany", "Protestacja Pawła Tokarza")])
merge_or_add("Łukasz", "Wójcik", "", "Kraśnik", "Protestujący przeciw Marcinowi Kozie o napaść kijem na drodze (1723)", [w(170, 1723, "Łukasz Wójcik", "Protestujący", "Protestacja z VII 1723")])
merge_or_add("Marcin", "Koza", "", "Kraśnik", "Oskarżony o napaść na Łukasza Wójcika i wywrócenie w błoto (1723)", [w(170, 1723, "Marcin Koza", "Pozwany", "Protestacja Wójcika")])
merge_or_add("Borek", "Karasiewicz", "Borek Karasiewicz", "Kraśnik", "Niewierny świadek w inkwizycji o burdę pod mydlarnią wójtowską (1723)", [w(170, 1723, "Borek Karasiewicz", "Świadek", "Inkwizycja z 20 VII 1723")])
merge_or_add("Borek", "Ickowicz", "Borek Ickowicz", "Kraśnik", "Niewierny świadek zeznający pod przysięgą w sprawie Pana Wesołowskiego (1723)", [w(170, 1723, "Borek Ickowicz", "Świadek", "Inkwizycja z 20 VII 1723")])
merge_or_add("(N)", "Wesołowski", "", "Kraśnik (szlachta)", "Szlachcic oskarżony o pobicie syna wójtowego szyną żelazną pod mydlarnią i demolację karczmy Boruchowej (1723)", [
    w(170, 1723, "Pan Wesołowski", "Sprawca", "Inkwizycja z 20 VII 1723"),
    w(171, 1723, "Pan Wesołowski", "Sprawca", "Zeznania Madejczyka i Kudrełowej"),
    w(172, 1723, "szlachcic p. Wesołowski", "Sprawca", "Protestacja Boruchowej Herszkowiczowej"),
])

# Skan 171–175
merge_or_add("Franciszek", "Madejczyk", "", "Kraśnik", "Pracowity furman zeznający pod przysięgą o napaści Pana Wesołowskiego pod mydlarnią (1723)", [w(171, 1723, "pracowity Fran. Madejczyk", "Świadek", "Inkwizycja z 20 VII 1723")])
merge_or_add("Jędrzejowa", "Kudrełowa", "Kudrełowa", "Kraśnik / Blinów", "Pracowita kobieta zeznająca o zranieniu syna wójtowego jej szyną z zapasa (1723)", [
    w(171, 1723, "pracowita Jędrzejowa Kudrełowa", "Świadek", "Inkwizycja z 20 VII 1723"),
    w(172, 1723, "Jędrzejowa Kudrełowa", "Świadek", "Dokończenie zeznania"),
])
merge_or_add("Boruchowa", "Herszkowiczowa", "Boruchowa Herszkowiczowa", "Kraśnik", "Niewierna karczmarka kraśnicka pobita pałaszem przez szlachcica Wesołowskiego podczas jarmarku (1723)", [w(172, 1723, "niewierna Boruchowa Herszkowiczowa", "Protestująca", "Protestacja z 20 VII 1723")])
merge_or_add("Joś", "(syn Boruchowej)", "Joś", "Kraśnik", "Syn Boruchowej Herszkowiczowej poszarpany za brodę szablą przez Wesołowskiego (1723)", [w(172, 1723, "Joś syn Boruchowej", "Poszkodowany", "Protestacja Boruchowej")])
merge_or_add("Szymon", "Tokarczyk", "", "Kraśnik", "Powód przeciw ślusarzowi Mateuszowi Nagórnemu o swary przy robocie (1723)", [w(172, 1723, "Szymon Tokarczyk", "Aktor", "Wyrok z 21 VII 1723")])
merge_or_add("Mateusz", "Nagórny", "", "Kraśnik", "Ślusarz kraśnicki w sporze z Szymonem Tokarczykiem (1723)", [w(172, 1723, "Mat. Nagórny ślusarz", "Pozwany", "Wyrok z 21 VII 1723")])
merge_or_add("Jan", "Kempa", "", "Kraśnik", "Skazany kontumacyjnie na 2 grzywny z powództwa ławnika Wojciecha Tokarza (1723)", [w(172, 1723, "Jan Kempa", "Contumax", "Kontumacja z 21 VII 1723")])
merge_or_add("Kazimierz", "Czachowski", "", "Kraśnik", "Skazany na zapłatę za starą indyczkę i 4 indyczęta zagryzione przez jego świnię (1723)", [
    w(172, 1723, "Kaz. Czachowski", "Pozwany", "Początek sprawy z Rubinkiem"),
    w(173, 1723, "Kazimierz Czachowski", "Skazany", "Wyrok o indyki"),
])
merge_or_add("Bartłomiej", "Rymarczyk", "", "Kraśnik", "Pozwany przez Jana Zardzyka w sprawie z udziałem świadków Beykowej i piwowarczyka (1723)", [w(173, 1723, "Bart. Rymarczyk", "Pozwany", "Dylacja z 23 VII 1723")])
merge_or_add("(N)", "Beyków", "", "Kraśnik", "Świadek powołany w sporze Jana Zardzyka z Bartłomiejem Rymarczykiem (1723)", [w(173, 1723, "Beykowa", "Świadek", "Dylacja z 23 VII 1723")])
merge_or_add("Katarzyna", "Boruniowa", "", "Kraśnik", "Aktorka w sporze o grunt z Marcinową Klasztorową (1723)", [w(173, 1723, "Katarzyna Boruniowa", "Aktorka", "Dylacja z 23 VII 1723")])
merge_or_add("Marcinowa", "Klasztorowa", "Klasztorowa", "Kraśnik", "Pozwana o grunt przez Katarzynę Boruniową (1723)", [w(173, 1723, "Marcinowa Klasztorowa", "Pozwana", "Dylacja z 23 VII 1723")])
merge_or_add("Moszek", "Rubinek", "Moszek Rubinek", "Kraśnik", "Niewierny mieszkaniec wygrywający sprawę przeciw Kazimierzowi Czachowskiemu o zagryzione indyki (1723)", [w(173, 1723, "Moszek Rubinek", "Aktor", "Wyrok z 23 VII 1723")])
merge_or_add("Herszek", "Lawkowicz", "Herszek Lawkowicz", "Kraśnik", "Niewierny protestujący przeciw Janklowi Szymonowiczowi o groźbę podpalenia domu (1723)", [
    w(173, 1723, "Herszek Lawkowicz", "Protestujący", "Protestacja z 19 VII 1723"),
    w(174, 1723, "Herszek Lawkowicz", "Protestujący", "Dokończenie protestacji"),
])
merge_or_add("Jankiel", "Szymonowicz", "Jankiel Szymonowicz", "Kraśnik", "Niewierny oskarżony o pogróżki spalenia domu Herszka Lawkowicza (1723)", [
    w(173, 1723, "Jankiel Szymonowicz", "Pozwany", "Protestacja z 19 VII 1723"),
    w(174, 1723, "Jankiel Szymonowicz", "Pozwany", "Zeznania świadków o podpaleniu"),
])
merge_or_add("Heliasz", "(arendarz)", "Heliasz", "Kraśnik", "Arendarz przywożący towar do domu w sporze Lawkowicza z Szymonowiczem (1723)", [w(174, 1723, "Heliasz arendarz", "Wzmiankowany", "Protestacja Lawkowicza")])
merge_or_add("Jakub", "Szostak", "", "Boże (?)", "Pierwszy świadek potwierdzający groźby podpalenia wypowiedziane przez Jankla Szymonowicza (1723)", [w(174, 1723, "Jakub Szostak z Bożego", "Świadek", "Zeznanie z 19 VII 1723")])
merge_or_add("Franciszek", "Piwek", "", "Kraśnik", "Drugi świadek potwierdzający zeznanie w sprawie Lawkowicza z Szymonowiczem (1723)", [w(174, 1723, "Franciszek Piwek", "Świadek", "Zeznanie z 19 VII 1723")])
merge_or_add("Marcinowa", "Grzymkowa", "Grzymkowa", "Przedmieście (Kraśnik)", "Wdowa z przedmieścia uzyskująca wyrok kontumacyjny przeciw Andrzejowi Szóstce (1723)", [w(175, 1723, "Marcinowa Grzymkowa wdowa z przedmieścia", "Aktorka", "Kontumacja z 29 VII 1723")])
merge_or_add("Andrzej", "Szóstka", "", "Kraśnik", "Skazany kontumacyjnie z powództwa wdowy Marcinowej Grzymkowej (1723)", [w(175, 1723, "Andrzej Szóstka", "Contumax", "Kontumacja z 29 VII 1723")])
merge_or_add("(N)", "Troyczakowski", "", "Kraśnik", "Dawny posiadacz roli wycenionej na 114 fl. (1723)", [w(175, 1723, "Troyczakowski", "Wzmiankowany", "Kwitacja roli z 29 VII 1723")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

# Walidacja 100% pokrycia tokenów nawiasowych z main_data_j26_part7.json
with open("main_data_j26_part7.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

known_tokens = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_tokens.add(p["nazwisko"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_tokens.add(v.strip())

missing = set()
total_tokens = 0
for rec in main_data:
    if rec["nr_skanu"] < 151:
        continue
    tokens = re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", ""))
    for t in tokens:
        total_tokens += 1
        t_clean = t.strip()
        if t_clean not in known_tokens:
            missing.add(t_clean)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part7.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part7.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part7.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów: {total_tokens}/{total_tokens} (100%).")
