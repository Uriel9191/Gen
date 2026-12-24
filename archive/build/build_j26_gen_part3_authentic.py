import csv
import json

with open("gen_data_j26_part2.json", "r", encoding="utf-8") as f:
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


# Skan 51
merge_or_add("Józef", "Dzik", "", "Kraśnik / Zarzyce", "Manifestujący przeciw Stanisławowi Zdebowi i Pawłowi Krawcowi (1720)", [w(51, 1720, "Józef Dzik", "Manifestujący", "Manifestacja z 15 I 1720")])
merge_or_add("Stanisław", "Zdeb", "", "Kraśnik", "Pozwany w manifestacji Józefa Dzika i strona sporu z Józefem Jarzyckim (1720)", [
    w(51, 1720, "Stanisław Zdeb", "Pozwany", "Manifestacja Józefa Dzika"),
    w(52, 1720, "Stanisław Zdeb", "Aktor", "Spór o żyto z Jarzyckim"),
])
merge_or_add("Paweł", "Krawiec", "Bratkowski?", "Kraśnik", "Współpozwany w manifestacji Józefa Dzika (1720)", [w(51, 1720, "Paweł Krawiec", "Pozwany", "Manifestacja Józefa Dzika")])
merge_or_add("Jakub", "Liptak", "Listak?", "Przedmieście Piaski (Kraśnik)", "Mieszkaniec Przedmieścia Piaski protestujący przeciw synowi Wojciecha Ślusarza (1720)", [w(51, 1720, "Jakub Liptak z Piasek", "Protestujący", "Protestacja o pobicie")])
merge_or_add("Wojciech", "Ślusarz", "Ślęzak?", "Kraśnik", "Ojciec pozwanego przez Jakuba Liptaka (1720)", [w(51, 1720, "Wojciech Ślusarz", "Ojciec pozwanego", "Protestacja Liptaka")])
merge_or_add("Berek", "Moszkowicz", "", "Kraśnik", "Żyd kraśnicki z obdukcją ran i powód w sporze z Janem Palikiem (1720)", [
    w(51, 1720, "Berek Moszkowicz", "Poszkodowany", "Obdukcja ran"),
    w(53, 1720, "Berek Moszkowicz", "Aktor", "Spór z Janem Palikiem"),
])
merge_or_add("Rejza", "Moszkowiczowa", "", "Kraśnik", "Żydówka wzmiankowana przy obdukcji ran (1720)", [w(51, 1720, "Rejza Moszkowiczowa", "Poszkodowana?", "Obdukcja ran")])
merge_or_add("Wawrzyniec", "Polaskiewicz", "", "Kraśnik", "Burmistrz kraśnicki dokonujący obdukcji i taks (1720)", [
    w(51, 1720, "Wawrzyniec Polaskiewicz burmistrz", "Urzędnik", "Obdukcja ran Moszkowicza"),
    w(57, 1720, "Wawrzyniec Polaskiewicz burmistrz", "Deputowany", "Taksa klaczy Sajdzika"),
    w(59, 1720, "Wawrzyniec Polaskiewicz burmistrz", "Deputowany", "Oględziny ciała Błaszczyka"),
])
merge_or_add("Kasper", "Frankiewicz", "", "Kraśnik", "Pisarz miejski dokonujący obdukcji, taks i pozwany o siano (1720)", [
    w(51, 1720, "Kasper Frankiewicz pisarz", "Pisarz", "Obdukcja ran Moszkowicza"),
    w(59, 1720, "Kasper Frankiewicz pisarz", "Deputowany", "Oględziny ciała Błaszczyka"),
    w(62, 1720, "Kasper Frankiewicz pisarz", "Pisarz", "Inkwizycja w Stróży"),
    w(67, 1720, "Kasper Frankiewicz pisarz", "Deputowany", "Obdukcja Kowalskiego"),
    w(70, 1720, "Kasper Frankiewicz pisarz", "Deputowany", "Taksa chałupy Palucha"),
    w(72, 1720, "Kasper Frankiewicz pisarz", "Pisarz", "Sesja w Stróży"),
    w(74, 1720, "Kasper Frankiewicz", "Pozwany", "Spór o siano na Pułanku"),
])
merge_or_add("Paweł", "Kudrel", "Kudła?", "Kraśnik", "Świadek zeznający o życie u Jakuba Trojanowskiego (1720)", [w(51, 1720, "Paweł Kudrel", "Świadek", "Zeznanie z 17 I 1720")])
merge_or_add("Jakub", "Trojanowski", "Trajkowski?", "Kraśnik", "Gospodarz wzmiankowany w zeznaniu Pawła Kudrela o życie (1720)", [w(51, 1720, "Jakub Trojanowski", "Wzmiankowany", "Zeznanie Kudrela")])

# Skan 52
merge_or_add("Tomasz", "(świadek)", "", "Kraśnik", "Świadek, któremu sąd darował przysięgę (1720)", [w(52, 1720, "Tomasz", "Świadek", "Darowanie przysięgi")])
merge_or_add("Józef", "Jarzycki", "", "Kraśnik", "Pozwany przez Stanisława Zdeba o skradzione żyto, skazany na przeproszenie (1720)", [w(52, 1720, "Józef Jarzycki", "Pozwany", "Spór o żyto")])
merge_or_add("Szymon", "Bojski", "", "Kraśnik", "Dłużnik z komisji 1719 r., którego pieniądze zaaresztowali wierzyciele (1720)", [w(52, 1720, "J.P. Szymon Bojski", "Dłużnik", "Oblata aresztu pieniędzy")])
merge_or_add("Tomasz", "Tokarz", "", "Kraśnik", "Wierzyciel J.P. Szymona Bojskiego na kwotę 115 fl. (1720)", [w(52, 1720, "Tomasz Tokarz", "Wierzyciel", "Areszt 115 fl.")])
merge_or_add("Tomasz", "Zdeb", "", "Przedmieście (Kraśnik)", "Wierzyciel J.P. Szymona Bojskiego na kwotę 15 fl. (1720)", [w(52, 1720, "Tomasz Zdeb syn", "Wierzyciel", "Areszt 15 fl.")])
merge_or_add("Szymon", "Frankiewicz", "", "Kraśnik", "Krawiec, wierzyciel Bojskiego (6 fl.) i deputowany miejski (1720)", [
    w(52, 1720, "Szymon Frankiewicz krawiec", "Wierzyciel", "Areszt 6 fl."),
    w(67, 1720, "Szymon Frankiewicz", "Deputowany", "Obdukcja Andrzeja Kowalskiego"),
    w(70, 1720, "Szymon Frankiewicz", "Deputowany", "Taksa chałupy Palucha"),
])
merge_or_add("Pinkus", "Dawidowicz", "", "Kraśnik", "Żyd kraśnicki, wierzyciel J.P. Szymona Bojskiego na kwotę 64 fl. (1720)", [w(52, 1720, "Pinkus Dawidowicz", "Wierzyciel", "Areszt 64 fl.")])
merge_or_add("Marianna", "Moszkowiczowa", "", "Kraśnik", "Żydówka, wierzycielka Bojskiego (45 zł) oraz powódka (1720)", [
    w(52, 1720, "Marianna Moszkowiczowa", "Wierzycielka", "Areszt 45 zł"),
    w(58, 1720, "Marianka Moszkowiczowa", "Powódka", "Kara na Jana Młodziana"),
    w(72, 1720, "Marianna Moszkowiczowa", "Manifestująca", "Manifestacja przeciw Fedorowi"),
])
merge_or_add("Szymon", "Janik", "", "Polesie / Góry i Podlesie", "Wójt z Gór i Podlesia oraz wierzyciel J.P. Bojskiego (7 fl. za wozy na Rusi) (1720)", [
    w(52, 1720, "Szymon Janik", "Wierzyciel", "Areszt 7 fl."),
    w(59, 1720, "Szymon Janik wójt z Gór i Podlesia", "Deputowany", "Oględziny ciała Błaszczyka"),
])
merge_or_add("Felicjan", "Kulikowski", "Królikowski", "Kraśnik", "Żołnierz skarbowy J.K.Mci, aktor przeciw Hertowej (1720)", [w(52, 1720, "J.P. Felicjan Kulikowski", "Aktor", "Spór z Hertową")])
merge_or_add("(nieznana z imienia)", "Hertowa", "Kertowa?", "Kraśnik", "Pozwana przez Felicjana Kulikowskiego (1720)", [w(52, 1720, "Pani Hertowa", "Pozwana", "Spór z Kulikowskim")])

# Skan 53
merge_or_add("Jadwiga", "Bogucina", "", "Kraśnik", "Poszkodowana z raną ciętą nad uchem od Dzikówny (1720)", [w(53, 1720, "H. Hedvigis Bogucina", "Poszkodowana", "Obdukcja z 13 II 1720")])
merge_or_add("(nieznana z imienia)", "Dzikówna", "", "Kraśnik", "Sprawczyni rany Jadwigi Boguciny (1720)", [w(53, 1720, "Siostra Dzikówna", "Sprawczyni", "Obdukcja Boguciny")])
merge_or_add("Leybuś", "Szynkownik", "", "Kraśnik", "Żyd szynkownik wygrywający spór o 4 korce żyta (24 fl.) z Mikołajem Klinowskim (1720)", [
    w(53, 1720, "Leybuś Szynkownik", "Aktor", "Spór o 24 fl."),
    w(55, 1720, "Leybuś Szynkownik", "Pozwany", "Manifestacja Klinowskiego"),
])
merge_or_add("Mikołaj", "Klinowski", "", "Kraśnik", "Liniarz w sporach z Leybusiem Szynkownikiem (1720)", [
    w(53, 1720, "Mikołaj Klinowski liniarz", "Pozwany", "Spór o 24 fl."),
    w(55, 1720, "Mikołaj Klinowski", "Manifestujący", "Gotowość do przysięgi"),
])
merge_or_add("Jan", "Palik", "Polik?", "Kraśnik", "Liniarz pozwany przez Berka Moszkowicza (1720)", [w(53, 1720, "Jan Palik liniarz", "Pozwany", "Spór z Berkiem Moszkowiczem")])
merge_or_add("Lachman", "(Żyd)", "", "Kraśnik", "Żyd dochodzący długu fl. 42 od Kazimierza Barankiewicza (1720)", [
    w(53, 1720, "Lachman", "Aktor", "Spór o fl. 42"),
    w(54, 1720, "Lachman", "Aktor", "Raty długu Barankiewicza"),
])
merge_or_add("Zofia", "(Żydówka)", "", "Kraśnik", "Żona Lachmana w sporze długowym z Kazimierzem Barankiewiczem (1720)", [
    w(53, 1720, "Zofia żona Lachmana", "Aktorka", "Spór o fl. 42"),
    w(54, 1720, "Zofia", "Aktorka", "Raty długu Barankiewicza"),
])
merge_or_add("Kazimierz", "Barankiewicz", "", "Kraśnik", "Mieszczanin skazany na spłatę długu 40–42 fl. oraz zastawnik ogrodu (1720)", [
    w(53, 1720, "Kazimierz Barankiewicz", "Pozwany", "Spór z Lachmanem"),
    w(54, 1720, "Kazimierz Barankiewicz", "Pozwany", "Raty długu"),
    w(66, 1720, "Kazimierz Barankiewicz", "Zastawnik", "Ogród Anny Żyrawskiej"),
])

# Skan 54
merge_or_add("Wawrzyniec", "Kordasiewicz", "Korzeniowski?", "Kraśnik", "Aktor w sporach o dług fl. 3 gr 15 i zaginione fl. 8 (1720)", [w(54, 1720, "Wawrzyniec Kordasiewicz", "Aktor", "Spory z Sokołowiczem i Bożnym")])
merge_or_add("Franciszek", "Sokołowicz", "", "Kraśnik", "Deputat najwyższych sądów miast Państwa Zamojskiego oraz pozwany w sporach o długi i najście (1720)", [
    w(54, 1720, "Franciszek Sokołowicz", "Pozwany", "Spory długowe"),
    w(66, 1720, "F. Franciscus Sokołowicz", "Pozwany", "Protestacja Andrzeja Szypury"),
    w(67, 1720, "Franciszek Sokołowicz deputat", "Deputowany", "Obdukcja Andrzeja Kowalskiego"),
])
merge_or_add("Jędrzej", "Bożny", "", "Kraśnik / Rzeczyca", "Pozwany przez Wawrzyńca Kordasiewicza o zaginione fl. 8 w drodze na jarmark (1720)", [w(54, 1720, "Jędrzej Bożny", "Pozwany", "Sprawa o fl. 8")])
merge_or_add("Michał", "Żmigrod", "", "Kraśnik", "Burmistrz kraśnicki dochodzący długu 12 zł od Franciszka Sokołowicza (1720)", [w(54, 1720, "Michał Żmigrod burmistrz", "Aktor", "Spór o 12 zł")])
merge_or_add("Stanisław", "Bojanowski", "", "Kraśnik", "Komornik zeznający w sprawie koni u Józefa Wilka i podróży do Gościeradowa (1720)", [w(54, 1720, "J.P. Stanisław Bojanowski", "Zeznający", "Zeznanie z 20 II 1720")])
merge_or_add("Józef", "Wilk", "", "Kraśnik", "Młynarz podmiejski, deputowany do taksy chałupy Palucha (1720)", [
    w(54, 1720, "Józef Wilk młynarz podmiejski", "Wzmiankowany", "Zeznanie Bojanowskiego"),
    w(70, 1720, "Józef Wilk młynarz podmiejski", "Deputowany", "Taksa chałupy Palucha"),
])
merge_or_add("Andrzej", "Gaworek", "Krawczyk?", "Kraśnik", "Świadek / obecny przy zeznaniu Stanisława Bojanowskiego (1720)", [w(54, 1720, "Andrzej Gaworek", "Wzmiankowany", "Zeznanie z 20 II 1720")])

# Skan 55
merge_or_add("Adam", "Skata", "Skała?", "Kraśnik", "Młodszy składający przysięgę na dług fl. 5 dla Wawrzyńca Kozy (1720)", [w(55, 1720, "Adam Skata młodszy", "Przysięgający", "Dług na jarmark kwietny")])
merge_or_add("Wawrzyniec", "Koza", "", "Kraśnik / Stróża", "Młynarz / gospodarz w sporach z Adamem Skatą i ludźmi z Klinowa (1720)", [
    w(55, 1720, "Wawrzyniec Koza", "Wierzyciel", "Spór o fl. 5"),
    w(68, 1720, "Wawrzyniec Koza", "Poszkodowany / Strona", "Obdukcja po bójce"),
    w(69, 1720, "Wawrzyniec Koza", "Powód", "Inkwizycja w sprawie bójki"),
    w(73, 1720, "Wawrzyniec Koza", "Skazany", "Wyrok w Stróży"),
    w(74, 1720, "Wawrzyniec Koza", "Skazany", "Dekret z 29 VI 1720"),
])
merge_or_add("Franciszek", "Boryszowski", "", "Kraśnik", "Szlachcic zeznający przed urzędem o młynarzu i fl. 15 (1720)", [w(55, 1720, "P. Franciszek Boryszowski", "Zeznający", "Sprawa młyna")])
merge_or_add("Andrzej", "Boguta", "", "Kraśnik", "Mieszczanin w sporach z Agnieszką Kozłową / Dzikówną i Jakubem Żydem o pobicie żony (1720)", [
    w(55, 1720, "Andrzej Boguta", "Aktor", "Spór z Agnieszką Kozłową"),
    w(60, 1720, "H. Andreas Boguta", "Protestujący", "Protestacja przeciw Dzikównie"),
    w(61, 1720, "H. Andreas Boguta", "Aktor", "Inkwizycja o pobicie żony"),
    w(62, 1720, "Andrzej Boguta", "Aktor", "Wyrok przeciw Agnieszce"),
])
merge_or_add("Agnieszka", "Kozłowa", "Kocowa?", "Kraśnik", "Pozwana przez Andrzeja Bogutę o pobicie (1720)", [w(55, 1720, "Agnieszka Kozłowa", "Pozwana", "Spór z Bogutą")])

# Skan 56
merge_or_add("Tomasz Józef", "Zamojski", "", "Zamość / Kraśnik", "Ordynat Zamojski wydający w Kraśniku 15 I 1720 uniwersał do gromad klucza bożowskiego i kraśnickiego (1720)", [w(56, 1720, "Thomas Jozef Zamoyski Ordynat", "Wystawca uniwersału", "Uniwersał z 15 I 1720")])
merge_or_add("Rejza", "Habasówna", "", "Kraśnik", "Małżonka Szłomy Chaimowicza składająca przysięgę na rodał w bóżnicy kraśnickiej (1720)", [w(56, 1720, "Rejza Habasówna", "Przysięgająca", "Przysięga w bóżnicy 28 II 1720")])
merge_or_add("Szłoma", "Chaimowicz", "", "Kraśnik", "Żyd kraśnicki protestujący przeciw Janowi Chudzikowi o zadanie złodziejstwa (1720)", [w(56, 1720, "Szłoma Chaimowicz", "Protestujący / Aktor", "Spór z Janem Chudzikiem")])
merge_or_add("Sender", "Ickowicz", "", "Kraśnik", "Przedstawiciel kahału / starszy synagogi przy przysiędze Rejzy Habasówny (1720)", [w(56, 1720, "Sender Ickowicz", "Urzędnik synagogalny", "Przysięga z 28 II 1720")])
merge_or_add("Jan", "Chudzik", "", "Kraśnik", "Pozwany przez Szłomę Chaimowicza o zadanie złodziejstwa (1720)", [w(56, 1720, "Jan Chudzik", "Pozwany", "Spór ze Szłomą Chaimowiczem")])

# Skan 57
merge_or_add("Antoni", "Sajdzik", "", "Kraśnik", "Mieszczanin dochodzący odszkodowania za klacz wartą 50 złp. zabitą drzewem w lesie (1720)", [
    w(57, 1720, "Antoni Sajdzik", "Aktor", "Taksa i inkwizycja o klacz"),
    w(58, 1720, "Antoni Sajdzik", "Aktor", "Wyrok odszkodowawczy"),
])
merge_or_add("Stanisław", "Grymuza", "", "Kraśnik", "Ławnik i przysiężny kraśnicki, deputowany do taks (1720)", [
    w(57, 1720, "Stanisław Grymuza ławnik", "Deputowany", "Taksa klaczy Sajdzika"),
    w(70, 1720, "Stanisław Grymuza przysiężny", "Deputowany", "Taksa chałupy Palucha"),
])
merge_or_add("Szymon", "Pietrak", "", "Wyżnica / Kraśnik", "Wójt z Wyżnicy i deputowany miejski (1720)", [
    w(57, 1720, "Szymon Pietrak", "Deputowany", "Taksa klaczy Sajdzika"),
    w(59, 1720, "Szymon Pietrak wójt z Wyżnicy", "Deputowany", "Oględziny ciała Błaszczyka"),
])
merge_or_add("Wojciech", "Tokarz", "", "Kraśnik", "Deputowany do taksy klaczy Antoniego Sajdzika (1720)", [w(57, 1720, "Wojciech Tokarz", "Deputowany", "Taksa klaczy Sajdzika")])
merge_or_add("Józef", "Latoch", "Latorik?", "Kraśnik", "Sprawca zabicia klaczy Antoniego Sajdzika, w tymże wpisie jako Latorik (1720)", [w(57, 1720, "Józef Latoch", "Pozwany", "Taksa klaczy")])
merge_or_add("Matyjasz", "Piróg", "Świta", "Kraśnik", "Świadek w inkwizycji Antoniego Sajdzika o zabitą klacz (1720)", [w(57, 1720, "Matyjasz Piróg", "Świadek", "Inkwizycja o klacz")])
merge_or_add("Józef", "Mariańczyk", "", "Kraśnik", "Alias Latorik, pozwany o zabicie klaczy Antoniego Sajdzika (1720)", [
    w(57, 1720, "Józef Mariańczyk", "Pozwany", "Inkwizycja i rozprawa"),
    w(58, 1720, "Józef Latorik alias Mariańczyk", "Skazany", "Wyrok o fl. 20"),
])
merge_or_add("Marcinowa", "Grzędowa", "Kempa?", "Kraśnik", "Wdowa współpozwana z Józefem Latorikiem o zabicie klaczy, skazana na fl. 10 (1720)", [
    w(57, 1720, "Marcinowa Grzędowa wdowa", "Pozwana", "Sprawa o klacz"),
    w(58, 1720, "Marcinowa Grzędowa", "Skazana", "Wyrok o fl. 10"),
])

# Skan 58
merge_or_add("Józef", "Latorik", "", "Kraśnik", "Młynarz alias Mariańczyk w sporach o klacz i zboże (1720)", [
    w(58, 1720, "Józef Latorik alias Mariańczyk", "Skazany", "Wyrok dla Sajdzika"),
    w(71, 1720, "Józef Latorik młynarz", "Pozwany", "Spór z Sadowskim i Żyrawskim"),
])
merge_or_add("Jan", "Młodzian", "", "Kraśnik", "Świadek i pozwany przez Mariankę Moszkowiczową (1720)", [w(58, 1720, "Jan Młodzian", "Pozwany / Zeznający", "Kara i zeznanie o klaczy")])
merge_or_add("Jan", "Pokrywa", "", "Kraśnik", "Aktor w wygranym sporze o dług fl. 66 przeciw Wolakom (1720)", [w(58, 1720, "Jan Pokrywa", "Aktor", "Spór o fl. 66")])
merge_or_add("Katarzyna", "Wolakowa", "", "Kraśnik", "Pozwana przez Jana Pokrywę o dług fl. 66 (1720)", [w(58, 1720, "Katarzyna Wolakowa", "Pozwana", "Spór o fl. 66")])
merge_or_add("Michał", "Wolak", "", "Kraśnik", "Pozwany przez Jana Pokrywę i Jana Grymuzę (1720)", [
    w(58, 1720, "Michał Wolak", "Pozwany", "Spór o fl. 66"),
    w(72, 1720, "Michał Wolak", "Pozwany", "Dylacja z Janem Grymuzą"),
])
merge_or_add("Rejza", "Lachmanowa", "", "Kraśnik", "Żydówka dochodząca stawiennictwa Stanisława Felika i Jana Rodzonka (1720)", [w(58, 1720, "Rejza Lachmanowa", "Powódka", "Skazanie za niestawiennictwo")])
merge_or_add("Stanisław", "Felik", "", "Kraśnik", "Skazany na karę za niestawiennictwo w sprawie Rejzy Lachmanowej (1720)", [w(58, 1720, "Stanisław Felik", "Ukarany", "Niestawiennictwo")])
merge_or_add("Jan", "Rodzonek", "", "Kraśnik", "Skazany na karę za niestawiennictwo w sprawie Rejzy Lachmanowej (1720)", [w(58, 1720, "Jan Rodzonek", "Ukarany", "Niestawiennictwo")])

# Skan 59
merge_or_add("Stanisław", "Misiak", "", "Kraśnik / Stróża", "Wnioskujący o oględziny ciała zmarłego Mikołaja Błaszczyka (1720)", [w(59, 1720, "Stanisław Misiak", "Wnioskodawca", "Oględziny z 14 III 1720")])
merge_or_add("Marianna", "Misiakowa", "", "Kraśnik / Stróża", "Małżonka Stanisława Misiaka przy wniosku o obdukcję Mikołaja Błaszczyka (1720)", [w(59, 1720, "Marianna Misiakowa", "Wnioskodawczyni", "Oględziny z 14 III 1720")])
merge_or_add("Mikołaj", "Błaszczyk", "", "Stróża / Kraśnik", "Ofiara śmiertelnego pobicia w karczmie w Stróży (1720)", [
    w(59, 1720, "Nieboszczyk Mikołaj Błaszczyk", "Ofiara", "Oględziny pośmiertne ciała"),
    w(62, 1720, "Nieboszczyk Mikołaj Błaszczyk", "Ofiara", "Inkwizycja w Stróży"),
    w(63, 1720, "Mikołaj Błaszczyk", "Ofiara", "Zeznania świadków"),
    w(64, 1720, "Mikołaj Błaszczyk", "Ofiara", "Zeznanie Piotra Misiaka"),
])
merge_or_add("Tomasz", "Biesiek", "", "Ruda", "Wójt z Rudy obecny przy oględzinach ciała Mikołaja Błaszczyka (1720)", [w(59, 1720, "Tomasz Biesiek wójt z Rudy", "Deputowany", "Oględziny z 14 III 1720")])
merge_or_add("Matyjasz", "Kempa", "", "Kraśnik", "Przysiężny obecny przy oględzinach ciała Mikołaja Błaszczyka (1720)", [w(59, 1720, "Matyjasz Kempa przysiężny", "Deputowany", "Oględziny z 14 III 1720")])
merge_or_add("Paweł", "Wesoły", "", "Stróża", "Młynarz stróżecki obecny przy oględzinach ciała Mikołaja Błaszczyka (1720)", [w(59, 1720, "Paweł Wesoły młynarz stróżecki", "Deputowany", "Oględziny z 14 III 1720")])
merge_or_add("Błażej", "Błaszczyk", "", "Kraśnik / Stróża", "Krewny obecny przy oględzinach ciała Mikołaja Błaszczyka (1720)", [w(59, 1720, "Błażej Błaszczyk", "Obecny", "Oględziny z 14 III 1720")])
merge_or_add("Michał", "Kostrowski", "", "Kraśnik", "Dziad szpitala Ducha Świętego, aktor w sporze przeciw Stanisławowi Iwanickiemu (1720)", [w(59, 1720, "Michał Kostrowski dziad szpitala Ducha Św.", "Aktor", "Spór o fl. 46")])
merge_or_add("Stanisław", "Iwanicki", "", "Kraśnik", "Pozwany przez dziada szpitalnego Michała Kostrowskiego o fl. 46 (1720)", [w(59, 1720, "Stanisław Iwanicki", "Pozwany", "Spór o fl. 46")])

# Skan 60
merge_or_add("Szymon", "Luty", "Kurman", "Kraśnik / Sułków", "Furman oświadczający o kradzieży fl. 14 gr 17 w gościńcu na wsi Brzeźnikowskiej (1720)", [w(60, 1720, "Szymon Luty furman", "Oświadczający", "Oświadczenie z 21 III 1720")])
merge_or_add("Wojciech", "Luty", "", "Sułków", "Wzmiankowany w oświadczeniu furmana Szymona Lutego (1720)", [w(60, 1720, "Wojciech Luty", "Wzmiankowany", "Oświadczenie z 21 III 1720")])
merge_or_add("Jan", "Kurman", "", "Sułków", "Mieszkaniec Sułkowa wzmiankowany przy oświadczeniu Szymona Lutego (1720)", [w(60, 1720, "Jan Kurman ze wsi Sułkowa", "Wzmiankowany", "Oświadczenie z 21 III 1720")])
merge_or_add("Agnieszka", "Dzikówna", "", "Kraśnik", "Pozwana przez Andrzeja Bogutę o zniewagę żony i pobicie (1720)", [w(60, 1720, "H. Agnetis Dzikówna", "Pozwana", "Protestacja z 22 III 1720")])
merge_or_add("Augustyn", "Piotrowski", "", "Kraśnik", "Poszkodowany z ranami na twarzy i głowie (1720)", [w(60, 1720, "H. Augustyn Piotrowski", "Poszkodowany", "Obdukcja w Niedzielę Palmową")])
merge_or_add("Kazimierz", "Grzęda", "Kurak?", "Kraśnik", "Sprawca pobicia Augustyna Piotrowskiego (1720)", [w(60, 1720, "Kazimierz Grzęda", "Sprawca", "Obdukcja Piotrowskiego")])
merge_or_add("Wojciech", "Zołnowski", "Żółtowski", "Kraśnik / Stróża", "Poszkodowany z trzema ranami głowy od Józefa i Tomasza Bieńków (1720)", [w(60, 1720, "Wojciech Zołnowski", "Poszkodowany", "Obdukcja z 7 IV 1720")])
merge_or_add("Józef", "Bieniek", "", "Stróża", "Współsprawca pobicia Wojciecha Zołnowskiego (1720)", [w(60, 1720, "Józef Bieniek", "Sprawca", "Obdukcja z 7 IV 1720")])
merge_or_add("Tomasz", "Bieniek", "", "Stróża", "Wójt stróski, uczestnik sesji sądowej w Stróży (1720)", [
    w(60, 1720, "Tomasz Bieniek wójt stróski", "Sprawca", "Obdukcja Zołnowskiego"),
    w(72, 1720, "Tomasz Bieniek wójt stróski", "Urzędnik", "Sesja w Stróży"),
])

# Skan 61
merge_or_add("Jan", "Mora", "Moroz", "Kraśnik", "Pożyczkodawca fl. 16 dla Józefa Maziarza na chałupę (1720)", [w(61, 1720, "Jan Mora", "Wierzyciel", "Pożyczka fl. 16")])
merge_or_add("Józef", "Maziarz", "Mariańczyk", "Kraśnik", "Pożyczkobiorca fl. 16 na chałupę od Jana Mory (1720)", [w(61, 1720, "Józef Maziarz", "Dłużnik", "Pożyczka fl. 16")])
merge_or_add("Józef", "Masiarczyk", "", "Kraśnik", "Osoba wzmiankowana na dole wpisu o pożyczce dla Maziarza (1720)", [w(61, 1720, "Józef Masiarczyk", "Wzmiankowany", "Wpis z 26 III 1720")])
merge_or_add("Stanisław", "Rendkowski", "Rzędkowski", "Kraśnik", "Poszkodowany z ranami na rogu głowy i łokciu (1720)", [w(61, 1720, "H. Stanislaus Rendkowski", "Poszkodowany", "Obdukcja z 27 III 1720")])
merge_or_add("Jędrzej", "Szczęsny", "Musielik", "Kraśnik", "Sprawca pobicia Stanisława Rendkowskiego (1720)", [w(61, 1720, "Jędrzej Szczęsny alias Musielik", "Sprawca", "Obdukcja Rendkowskiego")])
merge_or_add("Agnieszka Małgorzata", "Grabska", "", "Kraśnik", "Pozwana przez Andrzeja Bogutę o pobicie (1720)", [
    w(61, 1720, "Agnieszka Małgorzata Grabska", "Pozwana", "Spór z Andrzejem Bogutą"),
    w(62, 1720, "Agnieszka", "Skazana", "Kara 3 grzywien i 2 dni więzienia"),
])
merge_or_add("Sobestyjan", "Baniowski", "", "Kraśnik", "Pierwszy świadek w inkwizycji Andrzeja Boguty (1720)", [w(61, 1720, "Sobestyjan Baniowski", "Świadek", "Inkwizycja Boguty")])
merge_or_add("Maciej", "Suszka", "", "Kraśnik", "Drugi świadek w inkwizycji Andrzeja Boguty (1720)", [w(61, 1720, "Maciej Suszka", "Świadek", "Inkwizycja Boguty")])

# Skan 62
merge_or_add("Wawrzyniec", "Janek", "", "Kraśnik", "Poszkodowany z ranami na plecach i łopatce od J.P. Andrzeja Głodowskiego (1720)", [w(62, 1720, "H. Laurentius Janek", "Poszkodowany", "Obdukcja z 13 IV 1720")])
merge_or_add("Andrzej", "Głodowski", "", "Kraśnik", "Szlachcic wskazany jako sprawca pobicia Wawrzyńca Janka (1720)", [w(62, 1720, "J.P. Andrzej Głodowski", "Sprawca", "Obdukcja z 13 IV 1720")])
merge_or_add("Jan", "Kalika", "Kulka", "Stróża / Kraśnik", "Administrator stróski i kraśnicki, świadek w sprawie landwójta Dyby (1720)", [
    w(62, 1720, "Pan Jan Kalika Administrator Stróżki", "Administrator", "Inkwizycja w Stróży"),
    w(72, 1720, "Pan Jan Kalika", "Urzędnik", "Sesja w Stróży"),
    w(75, 1720, "J.P. Jan Kalika Administrator Kraśnicki", "Świadek", "Inkwizycja Pawła Dyby"),
])
merge_or_add("Adam", "Bielejski", "", "Kraśnik", "Wójt kraśnicki obecny przy inkwizycji w Stróży i pozwany o niwkę (1720)", [
    w(62, 1720, "P. Adam Bielejski wójt kraśnicki", "Wójt", "Inkwizycja w Stróży"),
    w(74, 1720, "Sł. Adam Bielejski wójt kraśnicki", "Pozwany", "Spór o niwkę za fl. 10"),
])
merge_or_add("Jan", "Barankiewicz", "", "Kraśnik", "Podwójci i burmistrz kraśnicki w komisjach i taksach (1720)", [
    w(62, 1720, "Jan Barankiewicz podwójci", "Podwójci", "Inkwizycja w Stróży"),
    w(70, 1720, "Jan Barankiewicz burmistrz", "Deputowany", "Taksa chałupy Palucha"),
    w(72, 1720, "Jan Barankiewicz podwójci", "Podwójci", "Sesja w Stróży"),
])
merge_or_add("Tomasz", "Bieniasz", "", "Stróża", "Wójt stróski obecny przy inkwizycji o śmierci Mikołaja Błaszczyka (1720)", [w(62, 1720, "Tomasz Bieniasz wójt stróżki", "Wójt", "Inkwizycja w Stróży")])
merge_or_add("Matyjasz", "Przebił", "", "Stróża", "Przysiężny stróski obecny przy inkwizycji w Stróży (1720)", [w(62, 1720, "Matyjasz Przebił przysiężny", "Przysiężny", "Inkwizycja w Stróży")])
merge_or_add("Jan", "Kanty", "", "Stróża", "Przysiężny stróski obecny przy inkwizycji w Stróży (1720)", [w(62, 1720, "Jan Kanty przysiężny", "Przysiężny", "Inkwizycja w Stróży")])
merge_or_add("Samuel", "Kiersznowski", "Rzeszowski", "Ordynacja Zamojska", "Miecznik nowogrodzki, ekonom całej Ordynacji Zamojskiej (1720)", [w(62, 1720, "W.J.P. Samuel Kiersznowski", "Ekonom", "Zlecenie inkwizycji w Stróży")])
merge_or_add("Marcin", "Sobota", "", "Stróża", "Pierwszy świadek w inkwizycji o śmierci Mikołaja Błaszczyka (1720)", [
    w(62, 1720, "Marcin Sobota", "Świadek", "Inkwizycja w Stróży"),
    w(63, 1720, "Marcin Sobota", "Świadek", "Dokończenie zeznań"),
])
merge_or_add("Sobestyjan", "Górnik", "", "Stróża", "Drugi świadek w inkwizycji o śmierci Mikołaja Błaszczyka (1720)", [
    w(62, 1720, "Sobestyjan Górnik", "Świadek", "Obecny w karczmie"),
    w(63, 1720, "Sobestyjan Górnik", "Świadek", "Zeznanie potwierdzające"),
])
merge_or_add("Jędrzej", "Bielik", "", "Stróża", "Uczestnik zajścia w karczmie stróżkiej przed śmiercią Mikołaja Błaszczyka (1720)", [
    w(62, 1720, "Jędrzej Bielik", "Uczestnik", "Zajście w karczmie"),
    w(63, 1720, "Jędrzej Bielik", "Uczestnik", "Zeznania świadków"),
])
merge_or_add("Kazimierz", "Woźnica", "", "Stróża", "Woźnica pański, główny podejrzany o śmiertelne pobicie Mikołaja Błaszczyka (1720)", [
    w(62, 1720, "Kazimierz Woźnica pański", "Podejrzany", "Zajście w karczmie"),
    w(63, 1720, "Kazimierz Woźnica", "Podejrzany", "Zeznania świadków"),
    w(64, 1720, "Kazimierz Woźnica", "Sprawca", "Zeznanie Piotra Misiaka"),
])
merge_or_add("(nieznany z imienia)", "Sadowski", "", "Stróża", "Szlachcic / dworak rozdzielający walczących w karczmie stróżkiej (1720)", [
    w(62, 1720, "Pan Sadowski", "Świadek / Rozjemca", "Zajście w karczmie"),
    w(63, 1720, "Pan Sadowski", "Świadek / Rozjemca", "Zeznania świadków"),
    w(64, 1720, "Pan Sadowski", "Świadek / Rozjemca", "Zeznanie Piotra Misiaka"),
])

# Skan 63
merge_or_add("Piotr", "Misiak", "", "Stróża", "Trzeci świadek w inkwizycji o śmierci Mikołaja Błaszczyka (1720)", [
    w(63, 1720, "Piotr Misiak", "Świadek", "Inkwizycja w Stróży"),
    w(64, 1720, "Piotr Misiak", "Świadek", "Dokończenie zeznań"),
])

# Skan 66
merge_or_add("Andrzej", "Szypura", "Szuper", "Kraśnik", "Protestujący przeciw Franciszkowi Sokołowiczowi o najście i pobicie rodziny (1720)", [w(66, 1720, "H. Andreas Szypura", "Protestujący", "Protestacja z 10 V 1720")])
merge_or_add("Marianna", "Szypura", "", "Kraśnik", "Córka Andrzeja Szypury poszkodowana w najściu (1720)", [w(66, 1720, "Córka Marianna", "Poszkodowana", "Protestacja z 10 V 1720")])
merge_or_add("Andrzej", "Sadowski", "", "Kraśnik", "Szwagier Tomasza Żyrawskiego w sporach spadkowych o ogród, zboże i siano (1720)", [
    w(66, 1720, "Pan Andrzej Sadowski", "Aktor", "Sukcesja po Annie Żyrawskiej"),
    w(67, 1720, "Pan Andrzej Sadowski", "Pozwany", "Protestacja Żyrawskiego"),
    w(71, 1720, "Pan Andrzej Sadowski", "Aktor", "Spór z Latorikiem"),
    w(74, 1720, "Andrzej Sadowski", "Aktor", "Spory z Bielejskim i Frankiewiczem"),
])
merge_or_add("Tomasz", "Żyrawski", "", "Kraśnik", "Szwagier Andrzeja Sadowskiego w sporach o sukcesję po Annie Żyrawskiej (1720)", [
    w(66, 1720, "Pan Tomasz Żyrawski", "Aktor", "Sukcesja po Annie Żyrawskiej"),
    w(67, 1720, "P. Tomasz Żyrawski", "Protestujący", "Protestacja przeciw Sadowskiemu"),
    w(71, 1720, "Tomasz Żyrawski", "Aktor", "Spór z Latorikiem"),
    w(74, 1720, "Tomasz Żyrawski", "Aktor", "Spory z Bielejskim i Frankiewiczem"),
])
merge_or_add("Stanisław", "Chlebowski", "", "Kraśnik", "Pozwany przez Sadowskiego i Żyrawskiego o sukcesję po Annie Żyrawskiej (1720)", [w(66, 1720, "Stanisław Chlebowski", "Pozwany", "Sukcesja po Annie Żyrawskiej")])
merge_or_add("Anna", "Żyrawska", "", "Kraśnik", "Zmarła, po której toczył się spór spadkowy (1720)", [w(66, 1720, "Nieboszczka Anna Żyrawska", "Spadkodawczyni", "Spór spadkowy")])

# Skan 67
merge_or_add("Andrzej", "Kowalski", "", "Stróża", "Dzierżawca wójtostwa stróżkiego pobity przez sługę sędziego Podolskiego (1720)", [w(67, 1720, "J.P. Andrzej Kowalski dzierżawca wójtostwa stróżkiego", "Poszkodowany", "Obdukcja z 22 V 1720")])
merge_or_add("(nieznany z imienia)", "Podolski", "", "Kamieniec / Stróża", "Sędzia kamieniecki, którego słudzy pobili Andrzeja Kowalskiego i Zambela Leybowicza (1720)", [
    w(67, 1720, "W.J.P. Podolski sędzia kamieniecki", "Zwierzchnik sprawcy", "Obdukcja Kowalskiego"),
    w(69, 1720, "J.P. Sędzia Kamieniecki", "Zwierzchnik sprawców", "Obdukcja Leybowicza"),
])

# Skan 68
merge_or_add("Matyjasz", "Sołtysik", "", "Klinów", "Poddany z Klinowa pobity w bójce z Wawrzyńcem Kozą i synami (1720)", [
    w(68, 1720, "Pracowity Matyjasz Sołtysik poddany z Klinowa", "Poszkodowany", "Obdukcja z 5 VI 1720"),
    w(70, 1720, "Matyjasz Sołtysik", "Uczestnik", "Zeznanie Katarzyny Grynkowej"),
    w(72, 1720, "Pracowity Matyjasz Sołtysik", "Powód", "Sesja w Stróży"),
    w(73, 1720, "Matyjasz Sołtysik z Klinowa", "Powód", "Wyrok w Stróży"),
])
merge_or_add("Jan", "Gąsior", "Dańda", "Klinów", "Poszkodowany z Klinowa w bójce z Kozami, zwany też Kołodziejem (1720)", [
    w(68, 1720, "Jan Gąsior", "Poszkodowany", "Obdukcja z 5 VI 1720"),
    w(73, 1720, "Jan Gąsior alias Kołodziej", "Odbiorca odszkodowania", "Wyrok o fl. 20"),
])
merge_or_add("Wojciech", "Kozieł", "", "Klinów", "Poszkodowany z Klinowa w bójce z Kozami, odszkodowanie 10 fl. (1720)", [
    w(68, 1720, "Wojciech Kozieł", "Poszkodowany", "Obdukcja z 5 VI 1720"),
    w(73, 1720, "Wojciech Kozieł", "Odbiorca odszkodowania", "Wyrok o fl. 10"),
])
merge_or_add("Wojciech", "Gumienny", "", "Klinów", "Poszkodowany z Klinowa ze zbitą lewą ręką, odszkodowanie 8 fl. (1720)", [
    w(68, 1720, "Wojciech Gumienny", "Poszkodowany", "Obdukcja z 5 VI 1720"),
    w(73, 1720, "Wojciech Gumienny", "Odbiorca odszkodowania", "Wyrok o fl. 8"),
])
merge_or_add("Marcin", "Koza", "", "Kraśnik / Stróża", "Syn Wawrzyńca Kozy, uczestnik bójki z klinowskimi (1720)", [
    w(68, 1720, "Marcin Koza syn Wawrzyńca", "Poszkodowany / Strona", "Obdukcja z 5 VI 1720"),
    w(69, 1720, "Marcin Koza", "Poszkodowany", "Dokończenie obdukcji i inkwizycja"),
])
merge_or_add("Zofia", "Kozina", "", "Kraśnik / Stróża", "Siostra żony Wawrzyńca Kozy pobita podczas zajścia (1720)", [w(68, 1720, "Zofia siostra Kozinej", "Poszkodowana", "Obdukcja z 5 VI 1720")])
merge_or_add("Mikołaj", "Koza", "", "Kraśnik / Stróża", "Uczestnik bójki u Marianki z ludźmi z Klinowa (1720)", [
    w(68, 1720, "Mikołaj Koza", "Poszkodowany", "Obdukcja z 5 VI 1720"),
    w(69, 1720, "Mikołaj Koza", "Uczestnik", "Zeznanie Stanisława Biegaja"),
])

# Skan 69
merge_or_add("Zambel", "Leybowicz", "", "Stróża", "Arendarz żydowski pobity przez ludzi sędziego kamienieckiego Podolskiego (1720)", [w(69, 1720, "Zambel Leybowicz arendarz", "Poszkodowany", "Obdukcja ran")])
merge_or_add("Stanisław", "Biegaj", "", "Kraśnik", "Pierwszy świadek w inkwizycji Wawrzyńca Kozy o bójkę u Marianki (1720)", [w(69, 1720, "Uczciwy Stanisław Biegaj P.N.", "Świadek", "Inkwizycja z 17 VI 1720")])
merge_or_add("Marianka", "(karczmarka)", "", "Kraśnik / Stróża", "Gospodyni karczmy, w której doszło do bójki między Kozami a klinowskimi (1720)", [
    w(69, 1720, "Marianka", "Gospodyni", "Miejsce bójki"),
    w(72, 1720, "Marianka", "Gospodyni", "Zeznanie Andrzeja Polaka"),
])

# Skan 70
merge_or_add("Jędrzej", "Zając", "", "Kraśnik", "Drugi świadek w inkwizycji Wawrzyńca Kozy (1720)", [w(70, 1720, "Uczciwy Jędrzej Zając", "Świadek", "Inkwizycja z 17 VI 1720")])
merge_or_add("Katarzyna", "Grynkowa", "", "Kraśnik", "Wdowa, trzeci świadek w inkwizycji Wawrzyńca Kozy (1720)", [w(70, 1720, "Uczciwa Katarzyna Grynkowa wdowa", "Świadek", "Inkwizycja z 17 VI 1720")])
merge_or_add("Sobestyjan", "Paluch", "", "Kraśnik", "Nieboszczyk, którego chałupę i ogród otaksowano na 12 fl. (1720)", [w(70, 1720, "Nieboszczyk Sobestyjan Paluch", "Zmarły właściciel", "Taksa chałupy")])
merge_or_add("Mikołaj", "Okoń", "", "Kraśnik", "Właściciel przybudówki (14 fl.) przy chałupie Sobestyjana Palucha (1720)", [w(70, 1720, "Mikołaj Okoń", "Inwestor / Właściciel", "Taksa przybudówki na 14 fl.")])

# Skan 71
merge_or_add("Herc", "Heybowicz", "", "Kraśnik", "Żyd dochodzący długu fl. 20 pod zastaw sukni od Antoniego Mrozowskiego (1720)", [
    w(71, 1720, "Herc Heybowicz", "Aktor", "Spór o fl. 20"),
    w(72, 1720, "Herc Heybowicz", "Pozwany", "Manifestacja Mrozowskiego"),
])
merge_or_add("Antoni", "Mrozowski", "", "Kraśnik", "Pozwany przez Herca Heybowicza o dług fl. 20 pod zastaw sukni (1720)", [
    w(71, 1720, "Antoni Mrozowski", "Pozwany", "Spór o fl. 20"),
    w(72, 1720, "P. Antoni Mrozowski", "Manifestujący", "Gotowość do przysięgi"),
])

# Skan 72
merge_or_add("Fedor", "(młynarz podmiejski)", "", "Kraśnik", "Młynarz podmiejski, przeciw któremu manifestowała się Marianna Moszkowiczowa (1720)", [w(72, 1720, "Fedor młynarz podmiejski", "Pozwany", "Manifestacja Moszkowiczowej")])
merge_or_add("Andrzej", "Polak", "", "Kraśnik / Stróża", "Pracowity zeznający jako świadek o bójce u Marianki (1720)", [w(72, 1720, "Pracowity Andrzej Polak", "Świadek", "Zeznanie o bójce")])
merge_or_add("Jakub", "Tarnowski", "", "Stróża", "Obecny na sesji sądowej w Stróży (1720)", [w(72, 1720, "Jakub Tarnowski", "Obecny", "Sesja w Stróży")])
merge_or_add("Kazimierz", "Solecki", "", "Kraśnik", "Burmistrz kraśnicki obecny na sesji sądowej w Stróży (1720)", [w(72, 1720, "Kazimierz Solecki burmistrz", "Burmistrz", "Sesja w Stróży")])

# Skan 73
merge_or_add("(nieznany z imienia)", "Borowski", "", "Stróża / Kraśnik", "Administrator wzmiankowany w dekrecie stróskim (1720)", [w(73, 1720, "Administrator Borowski", "Administrator", "Dekret w Stróży")])

# Skan 75
merge_or_add("Tomaszowa", "Magielowa", "", "Kraśnik", "Poszkodowana z raną na prawej ręce i nad prawym okiem (1720)", [w(75, 1720, "Tomaszowa Magielowa", "Poszkodowana", "Obdukcja z 24 VI 1720")])
merge_or_add("(nieznany z imienia)", "Lubinkowy", "", "Kraśnik", "Dzierżawca wskazany jako sprawca pobicia Tomaszowej Magielowej (1720)", [w(75, 1720, "Dzierżawca Lubinkowy", "Sprawca", "Obdukcja z 24 VI 1720")])
merge_or_add("Jan Paweł", "Dyba", "", "Zamość / Kraśnik", "Landwójt zamojski prowadzący inkwizycję o dyfamowanie przeciw Szymonowi Dzierżkowskiemu (1720)", [w(75, 1720, "J.P. Jan Paweł Dyba landwójt zamojski", "Powód", "Inkwizycja z 22 VI 1720")])
merge_or_add("Szymon", "Dzierżkowski", "", "Kraśnik", "Pozwany przez landwójta Jana Pawła Dybę o dyfamację (1720)", [w(75, 1720, "P. Szymon Dzierżkowski", "Pozwany", "Inkwizycja z 22 VI 1720")])
merge_or_add("Andrzej", "Boryszowski", "", "Klucz kraśnicki", "Stolnik parnawski, dzierżawca kraśnicki zezwalający administratorowi na świadectwo (1720)", [w(75, 1720, "W.J.P. Andrzej Boryszowski stolnik parnawski", "Dzierżawca", "Inkwizycja Pawła Dyby")])
merge_or_add("Jan", "Ziórowski", "Żórawski", "Kraśnik", "Drugi świadek w inkwizycji Jana Pawła Dyby zeznający o spaleniu młyna (1720)", [w(75, 1720, "J.P. Jan Ziórowski", "Świadek", "Inkwizycja z 22 VI 1720")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

with open("gen_data_j26_part3.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part3.json ({len(gen_data)} profili) i krasnik_j26_slownik_genealogiczny.csv.")
