import csv
import json

with open("gen_data_j26_part3.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1720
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


# Skan 76
merge_or_add("Jan", "Ziórowski", "", "Kraśnik", "Świadek w sprawie landwójta Jana Pawła Dyby i płatnik dla stolnika Różanowskiego (1720)", [
    w(76, 1720, "P. Ziórowski", "Świadek", "Dokończenie inkwizycji Dyby"),
    w(79, 1720, "J.P. Ziórowski", "Płatnik", "Rozliczenie fl. 3 gr 20"),
])
merge_or_add("Paweł", "Nowicki", "", "Kraśnik", "Trzeci świadek w inkwizycji landwójta Jana Pawła Dyby (1720)", [w(76, 1720, "Paweł Nowicki", "Świadek", "Inkwizycja Pawła Dyby")])
merge_or_add("(nieznana z imienia)", "Dawidowa", "", "Kraśnik", "Karczmarka żydowska, czwarty świadek w inkwizycji Pawła Dyby (1720)", [w(76, 1720, "Niewierna Dawidowa Karczmarka", "Świadek", "Inkwizycja Pawła Dyby")])
merge_or_add("(nieznana z imienia)", "Krzysztofowa", "", "Kraśnik", "Pracowita wygrywająca sprawę o pobicie przeciw Antoniemu Mrozowskiemu (1720)", [w(76, 1720, "Pracowita Krzysztofowa", "Aktorka", "Spór z Mrozowskim")])
merge_or_add("Antoni", "Mrozowski", "", "Kraśnik", "Mieszczanin wielokrotnie pozywany o pobicia i zniszczenie winiarni (1720–1721)", [
    w(76, 1720, "Antoni Mrozowski", "Pozwany", "Sprawa Krzysztofowej"),
    w(79, 1720, "P. Antoni Mrozowski", "Powód", "Inkwizycja przeciw Kempie"),
    w(86, 1720, "Antoni Mrozowski", "Sprawca", "Obdukcja Rygała i winiarnia Lejby"),
    w(87, 1720, "Antoni Mrozowski", "Skazany", "Wyrok 6 grzywien"),
    w(88, 1720, "Antoni Mrozowski", "Strona ugody", "Komplanacja z Janem Gołąbem"),
    w(92, 1721, "Antoni Mrozowski", "Sprawca", "Obdukcja Wawrzyńca Sokołowskiego"),
    w(99, 1721, "Antoni Mrozowski", "Aktor", "Spór z Marcinem Kozą"),
])
merge_or_add("Jan", "Kempski", "Kempa", "Kraśnik", "Aktor przeciw Mroczkowskiemu (1720)", [w(76, 1720, "Jan Kempski", "Aktor", "Dylacja na inkwizycję")])
merge_or_add("(nieznany z imienia)", "Mroczkowski", "Mrozowski", "Kraśnik", "Pozwany przez Jana Kempskiego (1720)", [w(76, 1720, "Mroczkowski", "Pozwany", "Spór z Kempskim")])
merge_or_add("Marianna", "Moszkowiczowa", "", "Kraśnik", "Żydówka kraśnicka prowadząca liczne sprawy kredytowe i zeznająca jako świadek (1720)", [
    w(76, 1720, "Marianka Moszkowiczowa", "Aktorka", "Spory z Balasą i Zagórskim"),
    w(77, 1720, "Marianka Moszkowiczowa", "Wierzycielka", "Rozliczenie fl. 27"),
    w(78, 1720, "Marianka Moszkowiczowa", "Aktorka", "Spór z Janem Kryzą o zł. 24"),
    w(79, 1720, "Marianka Moszkowiczowa", "Świadek", "Inkwizycja Mrozowskiego"),
    w(80, 1720, "Marianka Moszkowiczowa", "Aktorka", "Ugoda z Balasą i sprawa Klinowskiego"),
])
merge_or_add("Stanisław", "Balasa", "", "Kraśnik", "Liniarz w sporach długowych z Marianką Moszkowiczową (1720)", [
    w(76, 1720, "Stanisław Balasa", "Pozwany", "Dług fl. 33"),
    w(78, 1720, "Stanisław Balasa", "Pozwany", "Dylacja z Moszkowiczową"),
    w(80, 1720, "Stanisław Balasa liniarz", "Strona ugody", "Ugoda o zł. 15 gr 24 i gorzałkę"),
])
merge_or_add("Mateusz", "Zagórski", "", "Kraśnik", "Ławnik kraśnicki, deputowany i dłużnik Marianki Moszkowiczowej na 27 fl. (1720)", [
    w(76, 1720, "Mateusz Zagórski ławnik", "Pozwany", "Dług fl. 27"),
    w(77, 1720, "Mateusz Zagórski", "Dłużnik", "Spłata fl. 10"),
])

# Skan 77
merge_or_add("Berek", "(Ratuszny)", "", "Kraśnik", "Żyd wzmiankowany przy czerwcowej taksie zboża (1720)", [w(77, 1720, "Berek Ratuszny", "Wzmiankowany", "Taksa zboża 23 VI 1720")])
merge_or_add("Jan", "Moździeń", "Maziarz", "Kraśnik", "Aktor przeciw Moszkowi Rubinkowi o pobicie żony (1720)", [w(77, 1720, "Jan Moździeń", "Aktor", "Spór z Rubinkiem")])
merge_or_add("Moszko", "Rubinek", "", "Kraśnik", "Żyd pozwany przez Jana Moździenia o pobicie żony (1720)", [w(77, 1720, "Moszko Rubinek", "Pozwany", "Spór z Moździeniem")])
merge_or_add("Tomasz", "Żyrawski", "", "Kraśnik", "Strona ugody z Józefem Wilkiem i pozwany przez Franciszka Klisiewskiego (1720)", [
    w(77, 1720, "Pan Tomasz Żyrawski", "Aktor", "Ugoda z Józefem Wilkiem"),
    w(82, 1720, "H. Thomas Żyrawski", "Pozwany", "Protestacja Klisiewskiego"),
])
merge_or_add("Józef", "Wilk", "", "Kraśnik", "Młynarz podmiejski, taksator chałupy na Piaskach i strona ugody z Tomaszem Żyrawskim (1720)", [w(77, 1720, "Józef Wilk młynarz podmiejski", "Pozwany / Taksator", "Ugoda i taksa chałupy")])
merge_or_add("Stanisław", "Żyrawski", "", "Przedmieście Piaski (Kraśnik)", "Zmarły, po którym otaksowano chałupę na Piaskach na 80 złp. (1720)", [w(77, 1720, "Nieboszczyk Stanisław Żyrawski", "Zmarły właściciel", "Taksa chałupy na Piaskach")])
merge_or_add("Anna", "Żyrawska", "", "Przedmieście Piaski (Kraśnik)", "Zmarła współwłaścicielka chałupy na Piaskach (1720)", [w(77, 1720, "Nieboszczka Anna Żyrawska", "Zmarła współwłaścicielka", "Taksa chałupy na Piaskach")])
merge_or_add("Tomasz", "Kamiński", "", "Wola", "Młynarz z Woli taksujący chałupę Żyrawskich na Piaskach (1720)", [w(77, 1720, "Tomasz Kamiński młynarz z Woli", "Taksator", "Taksa chałupy Żyrawskich")])

# Skan 78
merge_or_add("Stanisław", "Biegaj", "", "Kraśnik", "Przedmieszczanin kraśnicki taksujący chałupę Żyrawskich na 80 złp. (1720)", [w(78, 1720, "Stanisław Biegaj przedmieszczanin kraśnicki", "Taksator", "Taksa chałupy 80 złp.")])
merge_or_add("Jan", "Kryza", "", "Kraśnik", "Pozwany przez Mariankę Moszkowiczową o dług zł. 24 (1720)", [w(78, 1720, "Jan Kryza", "Pozwany", "Wyrok o zł. 24")])

# Skan 79
merge_or_add("Jan", "Kempa", "", "Kraśnik", "Pozwany w inkwizycji Antoniego Mrozowskiego (1720)", [w(79, 1720, "Jan Kempa", "Pozwany", "Inkwizycja Mrozowskiego")])
merge_or_add("Jadwiga", "Celichówna", "", "Kraśnik", "Drugi świadek w inkwizycji Antoniego Mrozowskiego (1720)", [w(79, 1720, "Jadwiga Celichówna", "Świadek", "Inkwizycja Mrozowskiego")])
merge_or_add("(nieznany z imienia)", "Różanowski", "", "Kraśnik", "Stolnik wzmiankowany przy rozliczeniu fl. 3 gr 20 (1720)", [w(79, 1720, "Stolnik Różanowski", "Wzmiankowany", "Rozliczenie z 1720 r.")])
merge_or_add("Lejzor", "Dawidowicz", "", "Kraśnik", "Starszy synagogi kraśnickiej pozwany o dług i o rzucenie klątwy w bóżnicy (1720–1721)", [
    w(79, 1720, "Lejzor Dawidowicz", "Pozwany", "Manifestacja Jakuba o fl. 2 gr 10"),
    w(95, 1721, "Lejzor Dawidowicz starszy synagogi", "Pozwany", "Protestacja Moszka Jakubowicza o klątwę"),
])
merge_or_add("Zofia", "Lelikowa", "Jelikowa", "Kraśnik", "Żona Marcina Miskała z obdukcją ran twarzy (1720)", [w(79, 1720, "H. Sophia Lelikowa", "Poszkodowana", "Obdukcja z 12 VII 1720")])
merge_or_add("Marcin", "Miskał", "Suszka", "Kraśnik", "Mąż Zofii Lelikowej (1720)", [w(79, 1720, "Marcin Miskał", "Mąż poszkodowanej", "Obdukcja z 12 VII 1720")])

# Skan 80
merge_or_add("Szymon", "Rękordzik", "Bednarczyk", "Wyżnica", "Poddany ze wsi Wyżnicy pobity przez Wojciecha Wierzbickiego (1720)", [w(80, 1720, "Szymon Rękordzik ze wsi Wyżnicy", "Poszkodowany", "Obdukcja ran")])
merge_or_add("Wojciech", "Wierzbicki", "", "Kraśnik / Wyżnica", "Sprawca pobicia Szymona Rękordzika (1720)", [w(80, 1720, "Wojciech Wierzbicki", "Sprawca", "Obdukcja Rękordzika")])
merge_or_add("Jakub", "Gorajski", "", "Kraśnik / Bychawa", "Żyd protestujący przeciw Janowi Zardzikowi o rabunek na jarmarku w Bychawie (1720)", [
    w(80, 1720, "Jacobus Gorajski", "Protestujący", "Protestacja o rabunek"),
    w(81, 1720, "Jakub Gorajski", "Protestujący", "Specyfikacja szkód w Bychawie"),
])
merge_or_add("Lejzer", "Manela", "", "Kraśnik", "Żyd współprotestujący z Jakubem Gorajskim o rabunek w Bychawie (1720)", [
    w(80, 1720, "Lejzer Manela", "Protestujący", "Protestacja o rabunek"),
    w(81, 1720, "Lejzer Manela", "Protestujący", "Specyfikacja szkód w Bychawie"),
])
merge_or_add("Jan", "Zardzik", "Łazik", "Kraśnik", "Pozwany o napaść i rabunek na jarmarku w Bychawie (1720)", [w(80, 1720, "H. Joannes Zardzik", "Pozwany", "Protestacja Gorajskiego i Maneli")])

# Skan 81
merge_or_add("Matyjasz", "Suszka", "", "Kraśnik", "Małoletni pod opieką Wawrzyńca Janka w sprawie o pobicie Garcarza z Glinian (1720)", [w(81, 1720, "Małoletni Matyjasz Suszka", "Podopieczny", "Sprawa z 19 VIII 1720")])
merge_or_add("Walenty", "Szymanowski", "", "Kraśnik", "Małoletni pod opieką Jakuba Żyda w sprawie o pobicie Garcarza z Glinian (1720)", [w(81, 1720, "Małoletni Walenty Szymanowski", "Podopieczny", "Sprawa z 19 VIII 1720")])
merge_or_add("Szymon", "Dutkowski", "", "Kraśnik", "Poszkodowany z ranami ręki i głowy od Andrzeja Grzymałowskiego (1720)", [w(81, 1720, "H. Simon Dutkowski", "Poszkodowany", "Obdukcja z 3 IX 1720")])
merge_or_add("Andrzej", "Grzymałowski", "", "Kraśnik", "Sprawca pobicia Szymona Dutkowskiego oraz strona komplanacji z Janem Gołąbem (1720)", [
    w(81, 1720, "Andrzej Grzymałowski", "Sprawca", "Obdukcja Dutkowskiego"),
    w(88, 1720, "Andrzej Grzymałowski", "Strona ugody", "Komplanacja z Janem Gołąbem"),
])
merge_or_add("Andrzej", "Satka", "Sołtysik", "Kraśnik", "Protestujący przeciw krawcowi Janowi Kordasiewiczowi o zniewagę na jarmarku (1720)", [
    w(81, 1720, "H. Andreas Satka", "Protestujący", "Protestacja z 16 IX 1720"),
    w(82, 1720, "Andrzej Satka", "Protestujący", "Zeznania w sprawie kłótni"),
])
merge_or_add("Stanisław", "Podgórny", "", "Gościeradów", "Świadek z Gościeradowa w sprawie Andrzeja Satki przeciw Janowi Kordasiewiczowi (1720)", [w(81, 1720, "Stanisław Podgórny ze wsi Gościeradowa", "Świadek", "Zeznanie z 16 IX 1720")])

# Skan 82
merge_or_add("Jan", "Dudanek", "", "Kraśnik", "Gospodarz, któremu oszacowano szkodę w owsie (2 kopy) (1720)", [w(82, 1720, "Jan Dudanek", "Poszkodowany", "Oględziny szkody w owsie")])
merge_or_add("Franciszek", "Klisiewski", "", "Kraśnik", "Protestujący przeciw Tomaszowi Żyrawskiemu o kamienicę i łan (1720)", [w(82, 1720, "H. Franciscus Klisiewski", "Protestujący", "Spór o kamienicę")])
merge_or_add("Benedykt", "Szydłowski", "", "Kraśnik", "Nabywca chałupy po zmarłym Janie Opatowskim na mocy intromisji magdeburskiej (1720)", [w(82, 1720, "Pan Benedykt Szydłowski", "Intromitowany", "Intromisja z 23 IX 1720")])
merge_or_add("Jan", "Opatowski", "", "Kraśnik", "Zmarły, po którym chałupę objął Benedykt Szydłowski (1720)", [w(82, 1720, "Nieboszczyk Jan Opatowski", "Zmarły właściciel", "Intromisja Szydłowskiego")])

# Skan 83
merge_or_add("Barbara", "Tokarzowa", "", "Kraśnik", "Wnioskodawczyni oblaty zeznania wójta Jana Składzika z 6 III 1720 r. (1720)", [w(83, 1720, "Barbara Tokarzowa", "Wnioskodawczyni", "Oblata z 6 III 1720")])
merge_or_add("Jan", "Składzik", "", "Wyżnica", "Wójt z Wyżnicy zeznający o 2 ćwiertniach za 10 zł dla Matyjasza Stachury (1720)", [w(83, 1720, "Jan Składzik wójt z Wyżnicy X", "Zeznający", "Oblata z 6 III 1720")])
merge_or_add("Matyjasz", "Stachura", "", "Rzeczyca", "Mieszkaniec Rzeczycy odbierający 10 zł za 2 ćwiertnie od gromad rzeckich (1720)", [w(83, 1720, "Matyjasz Stachura z Rzeczycy", "Odbiorca", "Zeznanie Składzika")])
merge_or_add("Andrzej", "Śmigora", "Żmigrod", "Kraśnik", "Aktor wraz z żoną Anną przeciw Stanisławowi Gręsowi z Glinian (1720)", [w(83, 1720, "Andrzej Śmigora", "Aktor", "Spór z Gręsem")])
merge_or_add("Anna", "Śmigorowa", "Śmigora", "Kraśnik", "Małżonka Andrzeja Śmigory w sporze ze Stanisławem Gręsem (1720)", [w(83, 1720, "Anna Śmigorowa", "Aktorka", "Spór z Gręsem")])
merge_or_add("Stanisław", "Gręs", "Grząs", "Gliniany", "Mieszkaniec Glinian pozwany przez Śmigorów (1720)", [w(83, 1720, "Stanisław Gręs z Glinian", "Pozwany", "Spór ze Śmigorami")])
merge_or_add("Stanisław", "Zielionek", "Zielonek", "Kraśnik", "Mieszczanin w głośnym sporze z Szymonem Iwanickim i Łukaszem Różanikiem (1720–1721)", [
    w(83, 1720, "H. Stanislaus Zielionek", "Protestujący", "Protestacja przeciw Iwanickiemu"),
    w(84, 1720, "Stanisław Zielionek", "Protestujący / Pozwany", "Reprotestacja Iwanickiego"),
    w(85, 1720, "H. Stanislaus Zielionek", "Powód", "Inkwizycja z 11 X 1720"),
    w(90, 1720, "Stanisław Zielionek", "Aktor", "Dylacja z Iwanickim"),
    w(91, 1720, "Stanisław Zielionek", "Aktor", "Spory z Kempą i Iwanickim"),
    w(99, 1721, "Stanisław Zielionek", "Pozwany", "Spór z Łukaszem Różanikiem"),
    w(100, 1721, "Stanisław Zielionek", "Pozwany", "Zeznania o Lublinie"),
])

# Skan 84
merge_or_add("Jan", "Łukaszczyk", "", "Kraśnik", "Sąsiad zeznający o ostatniej woli Sobestyjana Palucha (1720)", [w(84, 1720, "Jan Łukaszczyk", "Świadek", "Testament ustny Palucha")])
merge_or_add("Maryna", "Paluchówna", "", "Kraśnik", "Młodsza córka Sobestyjana Palucha obdarowana kwotą fl. 18 (1720)", [w(84, 1720, "Maryna córka Palucha", "Spadkobierczyni", "Zapis fl. 18")])

# Skan 85
merge_or_add("Stanisław", "Dębski", "Dębik", "Kraśnik", "Pierwszy świadek w inkwizycji Stanisława Zielonka (1720)", [w(85, 1720, "H. Stanislaus Dębski", "Świadek", "Inkwizycja Zielonka")])
merge_or_add("Jan", "Kowalik", "", "Kraśnik", "Mieszczanin w sporze z Tomaszem Hejkiem o zadanie złodziejstwa, zakończonym komplanacją (1720)", [
    w(85, 1720, "H. Joannes Kowalik", "Protestujący", "Protestacja z 11 X 1720"),
    w(86, 1720, "Jan Kowalik", "Strona ugody", "Komplanacja na fl. 2"),
])
merge_or_add("Tomasz", "Hejczyk", "Hejk", "Kraśnik", "Pozwany przez Jana Kowalika o zadanie złodziejstwa (1720)", [
    w(85, 1720, "H. Thomas Hejczyk", "Pozwany", "Protestacja Kowalika"),
    w(86, 1720, "Tomasz Hejk", "Strona ugody", "Komplanacja na fl. 2"),
])
merge_or_add("Jan", "Muszarczyk", "", "Kraśnik", "Pierwszy świadek ze strony Jana Kordasiewicza (1720)", [w(85, 1720, "H. Joannes Muszarczyk", "Świadek", "Testimonium Kordasiewicza")])
merge_or_add("(nieznana z imienia)", "Kliczewska", "", "Kraśnik", "Drugi świadek w sprawie Jana Kordasiewicza z Franciszkową Sokołowiczową (1720)", [w(85, 1720, "Pani Kliczewska", "Świadek", "Testimonium Kordasiewicza")])
merge_or_add("Franciszkowa", "Sokołowiczowa", "", "Kraśnik", "Żona Franciszka Sokołowicza wzmiankowana w zeznaniu Pani Kliczewskiej (1720)", [w(85, 1720, "Franciszkowa Sokołowiczowa", "Wzmiankowana", "Zeznanie Kliczewskiej")])
merge_or_add("Jaśko", "Lewkowicz", "", "Kraśnik", "Żyd pozwany w inkwizycji burmistrza Michała Żmigroda o incydent w bramie (1720)", [
    w(85, 1720, "Jaśko Lewkowicz", "Pozwany", "Inkwizycja Żmigroda"),
    w(86, 1720, "Jaśko Lewkowicz", "Pozwany", "Dokończenie zeznań"),
])
merge_or_add("Józef", "Maziarczyk", "", "Kraśnik", "Świadek zeznający w sprawie incydentu przy bramie miejskiej (1720)", [w(85, 1720, "Józef Maziarczyk", "Świadek", "Inkwizycja Żmigroda")])

# Skan 86
merge_or_add("Lejba", "(wdowa)", "", "Kraśnik", "Żydówka kraśnicka, której winiarnię spustoszył Antoni Mrozowski (1720)", [w(86, 1720, "Niewierna Lejba wdowa", "Poszkodowana", "Oględziny winiarni")])

# Skan 87
merge_or_add("Izdor", "(Żyd)", "", "Kraśnik", "Współpowód z Jędrzejem Rygałem przeciw Antoniemu Mrozowskiemu (1720)", [w(87, 1720, "Izdor Żyd", "Aktor", "Wyrok z 25 X 1720")])
merge_or_add("Jakub", "Dzik", "", "Kraśnik", "Protestujący przeciw Janowi Zarzyckiemu o pobicie w gospodzie (1720)", [w(87, 1720, "Jakub Dzik", "Protestujący", "Protestacja z 29 X 1720")])
merge_or_add("Jan", "Zarzycki", "", "Kraśnik", "Pozwany przez Jakuba Dzika o pobicie i zadanie złodziejstwa (1720)", [w(87, 1720, "Jan Zarzycki", "Pozwany", "Protestacja Dzika")])
merge_or_add("Stanisławowa", "Szymańska", "", "Kraśnik", "Wdowa, pierwszy świadek w inkwizycji Andrzeja Rygała (1720)", [w(87, 1720, "Stanisławowa Szymańska wdowa", "Świadek", "Inkwizycja Rygała")])
merge_or_add("Pawłowa", "Lepina", "", "Kraśnik", "Drugi świadek w inkwizycji Andrzeja Rygała (1720)", [w(87, 1720, "Pawłowa Lepina", "Świadek", "Inkwizycja Rygała")])

# Skan 88
merge_or_add("Jan", "Gołąb", "", "Kraśnik", "Ojciec pobitego chłopca zawierający ugodę na 12 zł z Mrozowskim i Grzymałowskim (1720)", [w(88, 1720, "Jan Gołąb", "Strona ugody", "Komplanacja z 6 XI 1720")])
merge_or_add("Chaim", "Hopkowicz", "", "Kraśnik", "Żyd dochodzący zaginionego worka z jarmarku w Bychawie (1720)", [
    w(88, 1720, "Chaim Hopkowicz", "Powód", "Testimonium z 18 XI 1720"),
    w(89, 1720, "Chaim Hopkowicz", "Powód", "Zeznania o worku"),
    w(90, 1720, "Chaim Hopkowicz", "Powód", "Odnalezienie worka"),
])
merge_or_add("(nieznany z imienia)", "Labriś", "", "Kraśnik / Bychawa", "Pozwany w sprawie Chaima Hopkowicza (1720)", [w(88, 1720, "Labriś", "Pozwany", "Testimonium Hopkowicza")])
merge_or_add("Kazimierz", "Tokarski", "", "Kraśnik", "Świadek w sprawie worka Chaima Hopkowicza z jarmarku w Bychawie (1720)", [
    w(88, 1720, "Kazimierz Tokarski", "Świadek", "Testimonium Hopkowicza"),
    w(89, 1720, "Kazimierz Tokarski", "Świadek", "Dokończenie zeznań"),
])

# Skan 89
merge_or_add("Berko", "Marek", "", "Kraśnik", "Żyd, drugi świadek w sprawie zaginionego worka Chaima Hopkowicza (1720)", [w(89, 1720, "Berko Marek", "Świadek", "Zeznanie z 18 XI 1720")])

# Skan 90
merge_or_add("Jan", "Nowakowicz", "", "Kraśnik", "Nabywca chałupy z ogrodem od Józefa Latorika za 40 fl. (1720)", [w(90, 1720, "Jan Nowakowicz", "Nabywca", "Kupno chałupy za 40 fl.")])
merge_or_add("Barbara", "Nowakowiczowa", "", "Kraśnik", "Żona Jana Nowakowicza współnabywająca chałupę za 40 fl. (1720)", [w(90, 1720, "Barbara Nowakowiczowa", "Współnabywczyni", "Kupno chałupy za 40 fl.")])
merge_or_add("Marianna", "Petrykowska", "", "Kraśnik", "Wdowa sprzedająca pustą chałupę za 12 złp. przy opiekunach (1720)", [w(90, 1720, "Marianna Petrykowska wdowa", "Sprzedająca", "Sprzedaż chałupy za 12 złp.")])
merge_or_add("Józef", "Godowski", "", "Kraśnik", "Opiekun wdowy Marianny Petrykowskiej przy sprzedaży chałupy (1720)", [w(90, 1720, "Józef Godowski", "Opiekun", "Sprzedaż chałupy Petrykowskiej")])

# Skan 91
merge_or_add("Wawrzyniec", "Bojski", "", "Kraśnik", "Parobek pozwany przez Andrzeja Gaworka o ucieczkę z wozem i 2 wołami (1720)", [w(91, 1720, "Wawrzyniec Bojski parobek", "Pozwany", "Spór z 12 XII 1720")])
merge_or_add("Józef", "Zardzik", "", "Kraśnik", "Pozwany przez Gaworka, Pawła Kudrela oraz Wojciecha Dubaja (1720–1721)", [
    w(91, 1720, "Józef Zardzik", "Pozwany", "Spór z Gaworkiem"),
    w(95, 1721, "H. Josephus Zardzik", "Powód", "Testimonium o żelazo i pszenicę"),
    w(96, 1721, "Józef Zardzik", "Aktor", "Dylacja z Kudrelem"),
    w(97, 1721, "Józef Zardzik", "Pozwany", "Protestacja Dubaja o fl. 26"),
])

# Skan 92
merge_or_add("Wawrzyniec", "Sokołowski", "", "Kraśnik", "Poszkodowany z ranami twarzy i czoła od Antoniego Mrozowskiego (1721)", [w(92, 1721, "H. Laurentius Sokołowski", "Poszkodowany", "Obdukcja z 15 IX 1721")])
merge_or_add("Łukasz", "(pozwany)", "", "Kraśnik", "Pozwany w protestacji Kazimierza Soleckiego (1721)", [w(92, 1721, "Łukasz", "Pozwany", "Protestacja Soleckiego")])
merge_or_add("Andrzej", "Kordasiewicz", "Kucharski", "Kraśnik", "Protestujący przeciw Wolfowi Józefowiczowi o wyrwanie karty z akt radzieckich (1721)", [w(92, 1721, "Sławetny Andrzej Kordasiewicz", "Protestujący", "Wyrwanie karty z akt")])
merge_or_add("Wolf", "Józefowicz", "", "Kraśnik", "Żyd oskarżony o wyrwanie karty z księgi radzieckiej kraśnickiej (1721)", [
    w(92, 1721, "Wolf Józefowicz", "Pozwany", "Protestacja Kordasiewicza"),
    w(94, 1721, "Wolf Józefowicz", "Pozwany", "Dokończenie protestacji"),
])

# Skan 94
merge_or_add("Stanisław", "Samuel", "", "Wilkołaz", "Poddany z Wilkołaza z obdukcją ran głowy i łopatki (1721)", [w(94, 1721, "Pracowity Stanisław Samuel poddany z Wilkołaza", "Poszkodowany", "Obdukcja z 6 X 1721")])
merge_or_add("Szymon", "Wójt", "", "Wilkołaz", "Współsprawca pobicia Stanisława Samuela w Wilkołazie (1721)", [w(94, 1721, "Szymon z Wilkołaza", "Sprawca", "Obdukcja Samuela")])
merge_or_add("Szczepan", "Wójt", "", "Wilkołaz", "Współsprawca pobicia Stanisława Samuela w Wilkołazie (1721)", [w(94, 1721, "Szczepan z Wilkołaza", "Sprawca", "Obdukcja Samuela")])
merge_or_add("Matyjasz", "Michlin", "", "Wilkołaz", "Wójt z Wilkołaza obecny przy obdukcji Stanisława Samuela (1721)", [w(94, 1721, "Matyjasz Michlin wójt z Wilkołaza", "Urzędnik", "Obdukcja z 6 X 1721")])
merge_or_add("Wawrzyniec", "Bars", "", "Wilkołaz", "Świadek obecny przy obdukcji Stanisława Samuela (1721)", [w(94, 1721, "Wawrzyniec Bars", "Obecny", "Obdukcja z 6 X 1721")])
merge_or_add("Wojciech", "Stefanek", "", "Wilkołaz", "Świadek obecny przy obdukcji Stanisława Samuela (1721)", [w(94, 1721, "Wojciech Stefanek", "Obecny", "Obdukcja z 6 X 1721")])
merge_or_add("Jędrzej", "Samuel", "", "Klinów", "Poddany z Klinowa z obdukcją ran głowy i twarzy (1721)", [w(94, 1721, "Pracowity Jędrzej Samuel poddany z Klinowa", "Poszkodowany", "Obdukcja z 6 X 1721")])

# Skan 95
merge_or_add("Moszek", "Jakubowicz", "", "Kraśnik", "Żyd kraśnicki protestujący przeciw starszym synagogi o rzucenie klątwy w bóżnicy (1721)", [w(95, 1721, "Moszek Jakubowicz", "Protestujący", "Protestacja z 7 X 1721")])
merge_or_add("Pinkus", "Szymonowicz", "", "Kraśnik", "Starszy synagogi kraśnickiej pozwany o bezprawne rzucenie klątwy (1721)", [w(95, 1721, "Pinkus Szymonowicz starszy synagogi", "Pozwany", "Protestacja Moszka Jakubowicza")])
merge_or_add("Agnieszka", "Janiszewska", "", "Kraśnik", "Pierwszy świadek ze strony Józefa Zardzika w sprawie kradzieży (1721)", [w(95, 1721, "Agnieszka Janiszewska", "Świadek", "Testimonium z 24 X 1721")])
merge_or_add("Wawrzyniec", "Mora", "", "Kraśnik", "Drugi świadek ze strony Józefa Zardzika (1721)", [w(95, 1721, "Wawrzyniec Mora", "Świadek", "Testimonium z 24 X 1721")])

# Skan 96
merge_or_add("Jakub", "Giziński", "", "Kraśnik", "Zakrystian konwentu kraśnickiego w sprawie przeciw Maciejowi Zagórskiemu oraz przeciw Janowi Barankiewiczowi o legat (1721)", [
    w(96, 1721, "Jakub Giziński zakrystian", "Powód", "Sprawa przeciw Zagórskiemu"),
    w(98, 1721, "Pan Jakub Giziński", "Protestujący", "Protestacja przeciw Barankiewiczowi"),
])
merge_or_add("Antoni", "Zamoyski", "", "Kraśnik", "Ksiądz, proboszcz konwentu kraśnickiego (1721)", [w(96, 1721, "Ks. Antoni Zamoyski proboszcz konwentu kraśnickiego", "Proboszcz", "Sprawa Gizińskiego z Zagórskim")])
merge_or_add("Wawrzyniec", "Potębski", "Polębski", "Kraśnik", "Pierwszy świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [w(96, 1721, "Wawrzyniec Potębski", "Świadek", "Inkwizycja z 30 X 1721")])
merge_or_add("Marcin", "Morawiec", "", "Kraśnik", "Bednarczyk, drugi świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [
    w(96, 1721, "Marcin Morawiec bednarczyk", "Świadek", "Inkwizycja z 30 X 1721"),
    w(97, 1721, "Marcin Morawiec", "Świadek", "Dokończenie zeznań"),
])

# Skan 97
merge_or_add("Tarasowa", "Rębowska", "", "Kraśnik", "Trzeci świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [w(97, 1721, "Tarasowa Rębowska", "Świadek", "Inkwizycja Zagórskiego")])
merge_or_add("Tomasz", "Kujda", "", "Kraśnik", "Skazany za pobicie matki na 2 funty wosku do Bractwa Różańcowego i 4 niedziele więzienia (1721)", [w(97, 1721, "Tomasz Kujda", "Skazany", "Wyrok z 30 X 1721")])
merge_or_add("Wojciech", "Dubaj", "", "Kraśnik", "Protestujący przeciw Józefowi Zardzikowi o fl. 26 na furaż (1721)", [w(97, 1721, "Wojciech Dubaj", "Protestujący", "Protestacja z 30 X 1721")])

# Skan 98
merge_or_add("Adam", "Połomski", "", "Kraśnik", "Osoba wzmiankowana przy proteście o legat żony Jakuba Gizińskiego (1721)", [w(98, 1721, "Adam Połomski", "Wzmiankowany", "Protestacja Gizińskiego")])
merge_or_add("Szymon", "Kaźmierski", "", "Kraśnik", "Dziad starszy szpitalny, świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [w(98, 1721, "Pan Szymon Kaźmierski dziad starszy szpitalny", "Świadek", "Inkwizycja z 12 XI 1721")])
merge_or_add("Michał", "Piwowarski", "", "Kraśnik", "Drugi świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [w(98, 1721, "Michał Piwowarski", "Świadek", "Inkwizycja z 12 XI 1721")])
merge_or_add("Maciej", "Rzążewski", "", "Kraśnik", "Rajca kraśnicki, trzeci świadek w inkwizycji przeciw Maciejowi Zagórskiemu (1721)", [w(98, 1721, "Sławetny Maciej Rzążewski rajca kraśnicki", "Świadek", "Inkwizycja z 12 XI 1721")])

# Skan 99
merge_or_add("Antoni", "Morawski", "", "Kraśnik", "Manifestujący się przeciw Marcinowej Kozinie o rzeczy kowalskie (1721)", [w(99, 1721, "Antoni Morawski", "Manifestujący", "Manifestacja z 15 XI 1721")])
merge_or_add("Marcinowa", "Kozina", "", "Kraśnik", "Pozwana przez Antoniego Morawskiego o zabranie rzeczy kowalskich (1721)", [w(99, 1721, "Marcinowa Kozina", "Pozwana", "Manifestacja Morawskiego")])
merge_or_add("Łukasz", "Różanik", "", "Kraśnik", "Aktor w sporze przeciw Stanisławowi Zielonkowi o zadanie fałszu (1721)", [
    w(99, 1721, "Łukasz Różanik", "Aktor", "Spór z Zielonkiem"),
    w(100, 1721, "Łukasz Różanik", "Aktor", "Zeznania o Lublinie"),
])
merge_or_add("Wojciech", "Zardzik", "", "Kraśnik", "Świadek ze strony Stanisława Zielonka o spotkaniu na jarmarku gorajskim (1721)", [
    w(99, 1721, "H. Adalbertus Zardzik", "Świadek", "Testimonium z 18 XI 1721"),
    w(100, 1721, "Wojciech Zardzik", "Świadek", "Dokończenie zeznań"),
])

# Skan 100
merge_or_add("Michał", "Kempa", "", "Kraśnik", "Osoba wzmiankowana w zeznaniu Wojciecha Zardzika o wyjeździe do Lublina (1721)", [w(100, 1721, "Michał Kempa", "Wzmiankowany", "Zeznanie Zardzika")])
merge_or_add("Paweł", "Piątek", "Pietrak", "Kraśnik", "Drugi świadek ze strony Stanisława Zielonka o spotkaniu w Lublinie z kupcami gorajskimi (1721)", [w(100, 1721, "Paweł Piątek", "Świadek", "Testimonium z 18 XI 1721")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

with open("gen_data_j26_part4.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part4.json ({len(gen_data)} profili) i krasnik_j26_slownik_genealogiczny.csv.")
