import csv
import json

with open("gen_data_j25_part5.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1690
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


def w(skan, rok, zapis_zrodlowy, rola, kontekst):
    return {
        "skan": skan,
        "rok": rok,
        "zapis_zrodlowy": zapis_zrodlowy,
        "rola": rola,
        "kontekst": kontekst,
    }


entries = [
    ("Ewa", "Kłopotowa", "Kłopot", "Kraśnik", "Wdowa po Janie Kłopocie ustępująca z córkami połowę roli zięciowi za 45 zł (1690)", [
        w(126, 1690, "H. Ewa Kłopotowa", "Sprzedająca", "Cesja prawa na rzecz Macieja Skowacza")
    ]),
    ("Jan", "Kłopot", "", "Kraśnik", "Zmarły mieszczanin, mąż Ewy Kłopotowej (zm. przed 1690)", [
        w(126, 1690, "olim H. Joannes Kłopot", "Zmarły mąż", "Wpis spadkowy")
    ]),
    ("Maryna", "Kłopotówna", "Kłopot", "Kraśnik", "Córka śp. Jana Kłopota współustępująca z roli (1690)", [
        w(126, 1690, "Maryna Kłopotówna", "Współsprzedająca", "Cesja prawa z matką")
    ]),
    ("Anna", "Kłopotówna", "Kłopot", "Kraśnik", "Córka śp. Jana Kłopota, wdowa po Stefanie Kałabusze (1690)", [
        w(126, 1690, "Anna Kłopotówna Kałabuchowa", "Współsprzedająca", "Cesja prawa z matką")
    ]),
    ("Stefan", "Kałabucha", "", "Kraśnik", "Zmarły mąż Anny Kłopotówny (zm. przed 1690)", [
        w(126, 1690, "olim Stefan Kałabucha", "Zmarły mąż", "Wpis spadkowy")
    ]),
    ("Maciej", "Skowacz", "", "Kraśnik", "Zięć Kłopotowej nabywający połowę roli za 45 zł (1690)", [
        w(126, 1690, "H. Mathias Skowacz", "Nabywca", "Cesja prawa z 22 II 1690")
    ]),
    ("Maciej", "Śmietka", "Śmietko?, Kałabucha", "Kraśnik", "Opiekun przy cesji Kłopotowej (1690)", [
        w(126, 1690, "Maciej Śmietka alias Kałabucha", "Opiekun", "Cesja prawa Kłopotowej")
    ]),
    ("Tomasz", "Kłopot", "", "Kraśnik", "Zmarły posiadacz sąsiedniej roli (zm. przed 1690)", [
        w(126, 1690, "olim Tomasz Kłopot", "Sąsiad (zm.)", "Granice roli")
    ]),
    ("Jan", "Cielęca", "Ciele?", "Kraśnik", "Zmarły posiadacz sąsiedniej roli (zm. przed 1690)", [
        w(126, 1690, "olim Jan Cielęca", "Sąsiad (zm.)", "Granice roli")
    ]),
    ("Ajzyk", "(Żyd)", "", "Kraśnik", "Kupiec żydowski dochodzący 12 zł od Sebastiana Maćkowczyka (1690)", [
        w(126, 1690, "Infid. Ayzyk", "Powód", "Sprawa o 12 zł")
    ]),
    ("Luttorek", "(Żyd)", "Lutorek?", "Kraśnik", "Współpowód z Żydem Ajzykiem przeciw Sebastianowi Maćkowczykowi (1690)", [
        w(126, 1690, "Infid. Luttorek", "Współpowód", "Sprawa o 12 zł")
    ]),
    ("Sebastian", "Maćkowczyk", "", "Kraśnik", "Pozwany przez Żydów Ajzyka i Luttorka o 12 zł (1690)", [
        w(126, 1690, "H. Sebastianus Maćkowczyk", "Pozwany", "Sprawa z 22 II 1690")
    ]),
    ("Stanisław", "Maćkowczyk", "", "Kraśnik", "Powód przeciw Jakubowi Żakowi o 15 zł długu (1690)", [
        w(127, 1690, "H. Stanislaus Maćkowczyk", "Powód", "Sprawa o 15 zł")
    ]),
    ("Jakub", "Żak", "Żbik?", "Kraśnik", "Pozwany przez Stanisława Maćkowczyka o 15 zł długu (1690)", [
        w(127, 1690, "H. Jacobus Żak", "Pozwany", "Sprawa o 15 zł")
    ]),
    ("Michał", "Piotrowczyk", "", "Kraśnik", "Mieszczanin w sporze z Anną Staworzakową oraz kwitowany przez szwagrową Annę (1690)", [
        w(127, 1690, "H. Michael Piotrowczyk", "Powód", "Sprawa z Anną Staworzakową"),
        w(143, 1690, "H. Michael Piotrowczyk", "Kwitowany (szwagier)", "Dział spadkowy po Sebastianie Piotrowczyku"),
        w(144, 1690, "Michał Piotrowczyk", "Kwitowany", "Dokończenie działu spadkowego"),
    ]),
    ("Anna", "Staworzakowa", "Staworzak", "Kraśnik", "Pozwana przez Michała Piotrowczyka (1690)", [
        w(127, 1690, "H. Anna Staworzakowa", "Pozwana", "Sprawa o przysięgę")
    ]),
    ("Ewa", "Skrzypnik", "Skrzypczyk?", "Kraśnik", "Powódka przeciw Szymonowi Skrzypczakowi o 5 zł (1690)", [
        w(127, 1690, "H. Eva Skrzypnik", "Powódka", "Sprawa o 5 zł")
    ]),
    ("Szymon", "Skrzypczak", "", "Kraśnik", "Pozwany przez Ewę Skrzypnik o 5 zł (1690)", [
        w(127, 1690, "H. Simon Skrzypczak", "Pozwany", "Sprawa o 5 zł")
    ]),
    ("Franciszek", "Mierzwiński", "", "Janów", "Kupiec z Janowa pozywający Jana Bębika i towarzyszy cechu szewskiego (1690)", [
        w(127, 1690, "H. Franciscus Mierzwiński Mercator Janoviensis", "Powód", "Sprawa z 1 III 1690")
    ]),
    ("Jan", "Bębik", "", "Kraśnik", "Pozwany przez kupca janowskiego Franciszka Mierzwińskiego (1690)", [
        w(127, 1690, "H. Joannes Bębik", "Pozwany", "Sprawa z 1 III 1690")
    ]),
    ("Stanisław", "Kępski", "Krzemiński?", "Kraśnik", "Ks. prepozyt Szpitala Św. Ducha pozywający arendarza Jana Knotka (1690)", [
        w(128, 1690, "Adm. Rndus Stanislaus Kępski Prepositus Hospitalis S. Spiritus", "Powód (prepozyt)", "Rozliczenie czynszów szpitalnych")
    ]),
    ("Jan", "Knotek", "", "Kraśnik", "Arendarz kraśnicki rozliczający się z prepozytem szpitalnym (1690)", [
        w(128, 1690, "H. Joannes Knotek Arrendator Crasniciensis", "Pozwany (arendarz)", "Sprawa z 1 III 1690")
    ]),
    ("Czymcha", "(Żydówka)", "Szyma?", "Kraśnik", "Żydówka dochodząca długów od Jakuba Wardęgi (1690)", [
        w(128, 1690, "Infida Czymcha", "Powódka", "Sprawa o 2 zł 20 gr i 3 zł 6 gr")
    ]),
    ("Jakub", "Wardęga", "", "Kraśnik", "Pozwany przez Żydówkę Czymchę o dług za towar (1690)", [
        w(128, 1690, "H. Jacobus Wardęga", "Pozwany", "Sprawa z 1 III 1690")
    ]),
    ("Wojciech", "Staszek", "", "Kraśnik (Budzyń)", "Strona powołująca świadectwo wójta Szymona Sado (1690)", [
        w(128, 1690, "H. Albertus Staszek", "Strona", "Zeznanie z 6 III 1690")
    ]),
    ("Szymon", "Sado", "Szwiec?", "Kraśnik (Budzyń)", "Wójt gromadzki z Przedmieścia Budzynia w sporze z Józefem Robakiem i Maciejem Młynarczykiem (1690)", [
        w(128, 1690, "H. Simon Sado alias Szwiec", "Świadek (wójt gromadzki)", "Zeznanie z 6 III 1690"),
        w(129, 1690, "H. Simon Sado", "Protestujący", "Protestacje przeciw Robakowi i Młynarczykowi"),
        w(132, 1690, "H. Simon Sado", "Powód", "Zeznanie Jakuba Kosika"),
        w(133, 1690, "H. Simon Sado", "Powód", "Zeznanie Andrzeja Jesionka"),
        w(134, 1690, "H. Simon Sado", "Powód", "Kontumacja Macieja Młynarczyka"),
    ]),
    ("Józef", "Robak", "", "Kraśnik (Budzyń)", "Pracowity pozwany przez wójta Szymona Sado o najście i pobicie (1690)", [
        w(129, 1690, "L. Josephus Robak", "Pozwany", "Protestacja z 15 III 1690"),
        w(132, 1690, "L. Josephus Robak", "Pozwany", "Zeznanie Jakuba Kosika"),
        w(133, 1690, "Józef Robak", "Pozwany", "Zeznanie Andrzeja Jesionka"),
        w(134, 1690, "Josephus Robak", "Współpozwany", "Kontumacja Młynarczyka"),
    ]),
    ("Paweł", "Łaska", "", "Kraśnik (Budzyń)", "Ławnik obecny przy protestacji Szymona Sado (1690)", [
        w(129, 1690, "Paweł Łaska", "Ławnik", "Protestacja Szymona Sado")
    ]),
    ("Szymon", "Krochyna", "Krowina?", "Kraśnik (Budzyń)", "Zięć wójta Szymona Sado pobity przez Józefa Robaka (1690)", [
        w(129, 1690, "Szymon Krochyna", "Poszkodowany (zięć)", "Protestacja z 15 III 1690")
    ]),
    ("Maciej", "Młynarczyk", "", "Kraśnik", "Pozwany i skazany zaocznie z instancji Szymona Sado (1690)", [
        w(129, 1690, "H. Mathias Młynarczyk", "Pozwany", "Protestacja z 15–17 III 1690"),
        w(134, 1690, "H. Mathias Młynarczyk", "Skazany zaocznie", "Kontumacja z 7 IV 1690"),
    ]),
    ("Maciej", "Rymarczyk", "", "Kraśnik", "Powód przeciw Stanisławowi Kaflowi o płótno i 2 zł (1690)", [
        w(130, 1690, "H. Matthias Rymarczyk", "Powód", "Sprawa z 17 III 1690")
    ]),
    ("Stanisław", "Kafel", "Kafarski?", "Kraśnik", "Pozwany przez Macieja Rymarczyka o płótno i 2 zł (1690)", [
        w(130, 1690, "H. Stanislaus Kafel", "Pozwany", "Sprawa z 17 III 1690")
    ]),
    ("Anna", "Moskówna", "Moskalik?", "Kraśnik", "Żona Macieja Moski kwitująca Ewę Wróblowską z 6 zł (1690)", [
        w(130, 1690, "H. Anna Moskówna", "Kwitująca", "Kwitacja z 17 III 1690")
    ]),
    ("Maciej", "Moska", "", "Kraśnik", "Mąż Anny Moskówny (1690)", [
        w(130, 1690, "H. Matthias Moska", "Mąż kwitującej", "Kwitacja z 17 III 1690")
    ]),
    ("Ewa", "Wróblowska", "Wosikowska?", "Kraśnik", "Kwitowana z sumy 6 zł po śp. Ferdynandzie Doświadczyńskim (1690)", [
        w(130, 1690, "H. Eva Wróblowska", "Kwitowana", "Kwitacja z 17 III 1690")
    ]),
    ("Ferdynand", "Doświadczyński", "", "Kraśnik", "Zmarły zapisodawca wzmiankowany w kwitacji (zm. przed 1690)", [
        w(130, 1690, "olim Ferdynand Doświadczyński", "Zmarły zapisodawca", "Kwitacja na 6 zł")
    ]),
    ("Adam", "Soból", "", "Kraśnik", "Ławnik obecny przy kwitacji Anny Moskówny (1690)", [
        w(130, 1690, "Adam Soból", "Ławnik", "Kwitacja z 17 III 1690")
    ]),
    ("Józef", "Madejczyk", "", "Kraśnik", "Opiekun żony Doroty składający przysięgę na 15 zł (1690)", [
        w(130, 1690, "H. Josephus Madejczyk", "Opiekun", "Przysięga z 17 III 1690")
    ]),
    ("Dorota", "Madejczykowa", "Madejczyk", "Kraśnik", "Żona Józefa Madejczyka (1690)", [
        w(130, 1690, "Dorothea Madejczykowa", "Podopieczna (żona)", "Przysięga opiekuna")
    ]),
    ("Anna", "Mudzyna", "Budzyna?", "Kraśnik", "Powódka przeciw Grzegorzowi Knapikowi z Pasieki (1690)", [
        w(130, 1690, "H. Anna Mudzyna", "Powódka", "Sprawa z 22 III 1690"),
        w(131, 1690, "Anna Mudzyna", "Powódka", "Dekret z 22 III 1690"),
    ]),
    ("Franciszek", "Szarski", "Szwedzki?", "Kraśnik", "Asystent Anny Mudzyny w procesie przeciw Grzegorzowi Knapikowi (1690)", [
        w(130, 1690, "H. Franciscus Szarski", "Asystent prawny", "Sprawa z 22 III 1690")
    ]),
    ("Grzegorz", "Knapik", "Knapek?", "Pasieka", "Poddany z Pasieki pozwany przez Annę i Zofię Mudzyny o pobicie (1690)", [
        w(130, 1690, "Lab. Gregorius Knapik de Pasieka", "Pozwany", "Sprawa z 22 III 1690"),
        w(131, 1690, "Grzegorz Knapik", "Pozwany", "Dekret"),
        w(133, 1690, "Grzegorz Knapik z Pasieki", "Pozwany", "Przysięga Zofii Mudzyny na 4 zł"),
    ]),
    ("Wojciech", "Cieślik", "", "Pasieka", "Parobek Grzegorza Knapika współpozwany o pobicie (1690)", [
        w(130, 1690, "Albertus Cieślik Famulus", "Współpozwany", "Sprawa z 22 III 1690")
    ]),
    ("Błażej", "Knapik", "Knapek?", "Pasieka", "Mieszkaniec Pasieki wzmiankowany w sprawie Knapika (1690)", [
        w(130, 1690, "Błażej Knapik", "Osoba wzmiankowana", "Sprawa z 22 III 1690")
    ]),
    ("Wojciech", "Wawrotko", "", "Kraśnik", "Kwitujący konserwatorów Bractwa Różańca Świętego ze 100 zł (1690)", [
        w(131, 1690, "H. Albertus Wawrotko", "Kwitujący", "Kwitacja z 22–30 III 1690")
    ]),
    ("Szymon", "Rosiński", "", "Kraśnik", "Rajca i konserwator Bractwa Różańca Świętego (1690)", [
        w(131, 1690, "Szymon Rosiński", "Konserwator Bractwa", "Kwitacja Wojciecha Wawrotki")
    ]),
    ("Paweł", "Słomkowski", "", "Kraśnik", "Rajca, konserwator Bractwa Różańca Św. i egzekutor testamentu Katarzyny Bobli (1690)", [
        w(131, 1690, "Paweł Słomkowski", "Konserwator / Egzekutor", "Kwitacja i zapis testamentowy"),
        w(147, 1690, "Fam. Paulus Słomkowski", "Współpozwany (rajca)", "Sprawa Jakuba Jagieły"),
    ]),
    ("Jan", "Baranowicz", "", "Kraśnik", "Dawny rajca, konserwator Bractwa Różańca Św. i egzekutor testamentu Katarzyny Bobli (1690)", [
        w(131, 1690, "Jan Baranowicz", "Konserwator / Egzekutor", "Kwitacja i zapis testamentowy")
    ]),
    ("Katarzyna", "Bobla", "Boblowa?", "Kraśnik", "Zmarła zapisodawczyni roli dla Bractwa Różańca Świętego (zm. przed 1690)", [
        w(131, 1690, "olim Catharina Bobla", "Zmarła testatorka", "Testament na Bractwo Różańca Św."),
        w(132, 1690, "olim Honesta Catharina Bobla", "Zmarła testatorka", "Rola 80 zł i dług 30 zł"),
    ]),
    ("Grzegorz", "Jarzyński", "", "Kraśnik", "Posiadacz roli sąsiadującej z gruntem Katarzyny Bobli (1690)", [
        w(132, 1690, "Grzegorz Jarzyński", "Sąsiad", "Granice roli testamentowej")
    ]),
    ("Błażej", "Skarbowicz", "Stachowicz?", "Kraśnik", "Dłużnik 30 zł wobec egzekutorów testamentu Katarzyny Bobli (1690)", [
        w(132, 1690, "H. Blasius Skarbowicz", "Dłużnik", "Zapis na 30 zł")
    ]),
    ("Walenty Florian", "Janaszkiewicz", "", "Kraśnik", "Wójt i sędzia ordynaryjny przewodniczący Wielkiemu Sądowi Gajonemu (1690)", [
        w(132, 1690, "Fam. Valentinus Janaszkiewicz Advocatus", "Wójt przewodniczący", "Sąd Gajony Wyłożony 7 IV 1690"),
        w(140, 1690, "Fam. Walenty Janaszkiewicz", "Wójt", "Kontrakt Pożka z Guckim"),
    ]),
    ("Tomasz", "Wojczek", "Wojtek?", "Kraśnik (Budzyń)", "Uczestnik zajścia z Józefem Robakiem (1690)", [
        w(132, 1690, "H. Thomas Wojczek", "Strona", "Zeznanie Jakuba Kosika"),
        w(133, 1690, "Wojczek", "Poszkodowany", "Zeznanie Andrzeja Jesionka"),
    ]),
    ("Jakub", "Kosik", "Królik?", "Kraśnik (Budzyń)", "Świadek na instancję Szymona Sado w sprawie z Józefem Robakiem (1690)", [
        w(132, 1690, "H. Jacobus Kosik", "Świadek", "Zeznanie z 7 IV 1690"),
        w(133, 1690, "Jakub Kosik", "Świadek", "Dokończenie zeznania"),
    ]),
    ("Andrzej", "Jesionek", "", "Kraśnik", "Świadek zeznający na instancję Szymona Sado (1690)", [
        w(133, 1690, "Andreas Jesionek", "Świadek", "Zeznanie z 7 IV 1690")
    ]),
    ("Zofia", "Mudzyna", "", "Kraśnik", "Córka śp. Katarzyny składająca przysięgę na 4 zł przeciw Grzegorzowi Knapikowi (1690)", [
        w(133, 1690, "H. Sophia Mudzyna", "Powódka", "Manifestacja i przysięga z 7 IV 1690"),
        w(134, 1690, "Zofia Mudzyna", "Powódka", "Dokończenie wpisu"),
    ]),
    ("Katarzyna", "Mudzyna", "", "Kraśnik", "Zmarła matka Zofii Mudzyny (zm. przed 1690)", [
        w(133, 1690, "olim Katarzyna Mudzyna", "Zmarła matka", "Manifestacja córki")
    ]),
    ("Bartłomiej", "(parobek)", "", "Pasieka", "Parobek Grzegorza Knapika z Pasieki (1690)", [
        w(133, 1690, "Bartłomiej parobek Knapika", "Współpozwany", "Manifestacja Zofii Mudzyny")
    ]),
    ("Wojciech", "Kłyś", "Kłyniecki?", "Kraśnik", "Pozwany przez instygatora o szkodę w ogrodzie miejskim (1690)", [
        w(134, 1690, "H. Albertus Kłyś", "Pozwany", "Skarga instygatora z 7 IV 1690")
    ]),
    ("Tomasz", "Bębik", "", "Kraśnik", "Mieszczanin w sporach z instygatorem, Stanisławem Sochwatą i Andrzejem Dankiem (1690)", [
        w(134, 1690, "Thomas Bębik", "Pozwany / Strona", "Skarga instygatora i zeznania leśne"),
        w(135, 1690, "H. Thomas Bębik", "Powód / Pozwany", "Wyrok w sprawie leśnej i dylacja z Dankiem"),
        w(150, 1690, "H. Thomas Bębik", "Powód", "Dylacja w sprawie z Andrzejem Dankiem"),
    ]),
    ("Wosikowa", "(wdowa)", "Wosik", "Kraśnik", "Mieszczanka pozwana przez instygatora o szkodę w ogrodzie miejskim (1690)", [
        w(134, 1690, "H. Wosikowa", "Pozwana", "Skarga instygatora z 7 IV 1690")
    ]),
    ("Stanisław", "Sochwata", "Sochacki?", "Kraśnik", "Pozwany przez Tomasza Bębika w sprawie leśnej i zwrotu siekiery (1690)", [
        w(134, 1690, "H. Stanislaus Sochwata", "Strona", "Zeznania świadków leśnych"),
        w(135, 1690, "H. Stanislaus Sochwata", "Pozwany", "Nakaz zwrotu siekiery"),
    ]),
    ("Marcin", "Sanda", "Sadowski?", "Kraśnik", "Świadek zeznający w sprawie leśnej Sochwaty (1690)", [
        w(134, 1690, "H. Martinus Sanda", "Świadek", "Zeznanie z 7 IV 1690")
    ]),
    ("Tomasz", "Danek", "", "Kraśnik", "Chłopiec zeznający jako świadek z Marcinem Sandą (1690)", [
        w(134, 1690, "Tomasz Danek chłopiec", "Świadek", "Zeznanie z 7 IV 1690")
    ]),
    ("Szymon", "Sadyrz", "Sadowski?", "Kraśnik", "Świadek w sprawie leśnej Tomasza Bębika i Wojciecha Biegaja (1690)", [
        w(134, 1690, "H. Simon Sadyrz", "Świadek", "Zeznanie z 7 IV 1690")
    ]),
    ("Wojciech", "Biegaj", "", "Kraśnik", "Świadek na instancję Tomasza Bębika w sprawie leśnej (1690)", [
        w(134, 1690, "Wojciech Biegaj", "Uczestnik / Świadek", "Zeznania z 7 IV 1690"),
        w(135, 1690, "H. Albertus Biegaj", "Świadek", "Zeznanie pod przysięgą 10 IV 1690"),
    ]),
    ("Andrzej", "Danek", "", "Kraśnik", "Pozwany przez Tomasza Bębika o dług i dokumenty (1690)", [
        w(135, 1690, "Andreas Danek", "Pozwany", "Dylacja z 10 IV 1690"),
        w(150, 1690, "Andreas Danek", "Pozwany", "Dylacja z 24 V 1690"),
    ]),
    ("Walenty", "Rymarczyk", "", "Kraśnik", "Mieszczanin protestujący przeciw Stanisławowi Kasperkowi o dług (1690)", [
        w(135, 1690, "H. Valentinus Rymarczyk", "Protestujący", "Manifestacja z 10 IV 1690")
    ]),
    ("Stanisław", "Kasperek", "Kasprowicz?", "Kraśnik", "Pozwany w manifestacji Walentego Rymarczyka (1690)", [
        w(135, 1690, "Stanisław Kasperek", "Pozwany", "Manifestacja z 10 IV 1690")
    ]),
    ("Wojciech", "Lisiecki", "Lisiński?", "Kraśnik", "Powód przeciw Ewie Nowaczce o zatrzymany talar (1690)", [
        w(135, 1690, "H. Albertus Lisiecki", "Powód", "Sprawa z 10 IV 1690")
    ]),
    ("Ewa", "Nowaczka", "", "Kraśnik", "Pozwana przez Wojciecha Lisieckiego o talar (1690)", [
        w(135, 1690, "Eva Nowaczka", "Pozwana", "Sprawa z 10 IV 1690")
    ]),
    ("Jacek", "Okalicz", "", "Kraśnik", "Mieszczanin skazany zaocznie (1690)", [
        w(136, 1690, "H. Hiacynthus Okalicz", "Skazany zaocznie", "Kontumacja z 10 IV 1690")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Dawny rajca sprzedający dwie niwy na Podlesiu za 250 zł (1690)", [
        w(136, 1690, "Fam. Stanislaus Nawrocki", "Sprzedający (dawny rajca)", "Sprzedaż niw za 250 zł"),
        w(148, 1690, "Stanisław Nawrocki", "Strona", "Relacja Pawła Sobieszczańskiego o wasągu"),
    ]),
    ("Stefan", "Kwasowicz", "Kwasiewicz?", "Kraśnik", "Nabywca dwóch niw na Podlesiu od Stanisława Nawrockiego za 250 zł (1690)", [
        w(136, 1690, "Fam. Stephanus Kwasowicz", "Nabywca", "Kupno niw za 250 zł")
    ]),
    ("Agnieszka", "Kwasowiczowa", "Kwasowicz", "Kraśnik", "Żona Stefana Kwasowicza współnabywczyni niw (1690)", [
        w(136, 1690, "Agnieszka Kwasowiczowa", "Współnabywczyni", "Kupno niw za 250 zł")
    ]),
    ("Mikołaj", "Żyto", "", "Kraśnik", "Posiadacz roli sąsiedniej na Podlesiu (1690)", [
        w(136, 1690, "Mikołaj Żyto", "Sąsiad", "Granice niw Nawrockiego")
    ]),
    ("Maciej", "Pilatowicz", "", "Kraśnik", "Posiadacz roli sąsiedniej na Podlesiu (1690)", [
        w(136, 1690, "Maciej Pilatowicz", "Sąsiad", "Granice niw Nawrockiego")
    ]),
    ("Moszko", "(Żyd cyrulik)", "", "Kraśnik", "Żyd cyrulik (Chirurgus) pobity przez syna starego Wydora (1690)", [
        w(137, 1690, "Infid. Moszko Judaeus Chirurgus", "Poszkodowany (cyrulik)", "Obdukcja ran z 14 IV 1690")
    ]),
    ("Stanisław", "Solecki", "", "Kraśnik", "Ławnik przysięgły spisujący obdukcje ran (1690)", [
        w(137, 1690, "Stanisław Solecki", "Ławnik (obdukcja)", "Obdukcja Żyda Moszka"),
        w(146, 1690, "Stanisław Solecki", "Ławnik (obdukcja)", "Obdukcja Kazimierza Maślanczyka"),
    ]),
    ("Stanisław", "Szyrkiewicz", "", "Kraśnik", "Ławnik przysięgły spisujący obdukcję Żyda Moszka (1690)", [
        w(137, 1690, "Stanisław Szyrkiewicz", "Ławnik (obdukcja)", "Obdukcja Żyda Moszka")
    ]),
    ("Wydor", "(Żyd)", "", "Kraśnik", "Stary Żyd, którego syn pobił cyrulika Moszka (1690)", [
        w(137, 1690, "stary Wydor (ojciec sprawcy)", "Ojciec sprawcy", "Obdukcja Żyda Moszka")
    ]),
    ("Marcin", "Piekarski", "Piekarczyk?", "Kraśnik", "Mieszczanin protestujący przeciw Iwanowi Węgrowi o pobicie w domu (1690)", [
        w(137, 1690, "H. Martinus Piekarski", "Protestujący", "Protestacja z 24 IV 1690")
    ]),
    ("Iwan", "Węgier", "Węgrzyn?", "Węgry / Kraśnik", "Gość z Królestwa Węgierskiego oskarżony o pobicie gospodarza Marcina Piekarskiego (1690)", [
        w(137, 1690, "Iwan Węgier de Regno Hungariae", "Sprawca pobicia", "Protestacja z 24 IV 1690")
    ]),
    ("Sebastian", "Chudzicki", "", "Kraśnik", "Mieszczanin protestujący przeciw Błażejowi Rachowiczowi o najście na dom (1690)", [
        w(138, 1690, "H. Sobestianus Chudzicki", "Protestujący / Powód", "Protestacja i proces z 24 IV 1690")
    ]),
    ("Elżbieta", "Chudzicka", "Chudzicki", "Kraśnik", "Żona Sebastiana Chudzickiego znieważona w domu Pabianowej (1690)", [
        w(138, 1690, "Elżbieta Chudzicka", "Poszkodowana (żona)", "Protestacja z 24 IV 1690")
    ]),
    ("Błażej", "Rachowicz", "Rahowicz?", "Kraśnik", "Pozwany przez Sebastiana Chudzickiego o najście na dom (1690)", [
        w(138, 1690, "H. Blaseus Rachowicz", "Pozwany", "Protestacja i sprawa z 24 IV 1690")
    ]),
    ("Pabianowa", "(wdowa)", "Babianowa?", "Kraśnik", "Właścicielka domu, w którym mieszkali Chudziccy (1690)", [
        w(138, 1690, "Pabianowa", "Właścicielka domu", "Protestacja Chudzickiego")
    ]),
    ("Kazimierz", "Chmarowicz", "", "Kraśnik", "Powód przeciw Adamowi Pętkowi o przetrzymywanie chłopca służebnego (1690)", [
        w(138, 1690, "H. Casimirus Chmarowicz", "Powód", "Sprawa z 24 IV 1690"),
        w(139, 1690, "H. Casimirus Chmarowicz", "Powód", "Kontynuacja procesu 28 IV 1690"),
        w(140, 1690, "Kazimierz Chmarowicz", "Powód", "Dekret nakazujący wydanie chłopca"),
    ]),
    ("Adam", "Pętek", "Bębik?", "Kraśnik", "Pozwany przez Kazimierza Chmarowicza o przetrzymywanie sługi (1690)", [
        w(138, 1690, "H. Adamus Pętek", "Pozwany", "Sprawa z 24 IV 1690"),
        w(139, 1690, "H. Adamus Pętek", "Pozwany", "Sprawa z 28 IV 1690"),
        w(140, 1690, "Adam Pętek", "Pozwany", "Dekret z 28 IV 1690"),
    ]),
    ("Maciej", "Piekarz", "", "Kraśnik", "Powód przeciw Szymonowi Madejczykowi o 4 zł długu za zboże (1690)", [
        w(138, 1690, "H. Mathias Piekarz", "Powód", "Sprawa z 24 IV 1690")
    ]),
    ("Szymon", "Madejczyk", "", "Kraśnik", "Pozwany przez Macieja Piekarza o 4 zł (1690)", [
        w(138, 1690, "H. Simon Madejczyk", "Pozwany", "Sprawa z 24 IV 1690")
    ]),
    ("Jan", "Chudzik", "Chudzicki?", "Kraśnik (Przedmieście)", "Przedmieszczanin sprzedający ogród Kazimierzowi Łozińskiemu za 30 zł (1690)", [
        w(139, 1690, "Hon. Joannes Chudzik", "Sprzedający", "Sprzedaż ogrodu z 28 IV 1690")
    ]),
    ("Kazimierz", "Łoziński", "Łojkowski?", "Kraśnik (Przedmieście)", "Nabywca ogrodu od Jana Chudzika za 30 zł (1690)", [
        w(139, 1690, "H. Casimirus Łoziński", "Nabywca", "Kupno ogrodu za 30 zł")
    ]),
    ("Katarzyna", "Łozińska", "Łoziński", "Kraśnik (Przedmieście)", "Żona Kazimierza Łozińskiego współnabywczyni ogrodu (1690)", [
        w(139, 1690, "Katarzyna Łozińska", "Współnabywczyni", "Kupno ogrodu za 30 zł")
    ]),
    ("Stanisław", "Pożek", "Poszek?", "Kraśnik", "Sprzedający łan Bojarski na Podlesiu rajcy Grzegorzowi Guckiemu za 90 zł (1690)", [
        w(140, 1690, "H. Stanislaus Pożek", "Sprzedający", "Kontrakt na 90 zł"),
        w(141, 1690, "Stanisław Pożek", "Sprzedający", "Dokończenie kontraktu"),
    ]),
    ("Grzegorz", "Gucki", "", "Kraśnik", "Rajca kraśnicki nabywający grunty i zabezpieczający wyderkafy (1690)", [
        w(140, 1690, "Fam. Gregorius Gucki Consul", "Nabywca (rajca)", "Kupno łanu Bojarskiego za 90 zł"),
        w(141, 1690, "Grzegorz Gucki", "Nabywca", "Dokończenie kontraktu"),
        w(142, 1690, "Fam. Gregorius Gucki Consul", "Wierzyciel (rajca)", "Zapis 260 zł od Jana Grymużka"),
        w(143, 1690, "Grzegorz Gucki", "Wierzyciel", "Dokończenie obligacji"),
        w(144, 1690, "Fam. Gregorius Gucki Consul", "Nabywca łąki", "Kupno łąki za 24 zł"),
        w(145, 1690, "Grzegorz Gucki", "Nabywca", "Dokończenie sprzedaży łąki"),
    ]),
    ("Zofia", "Gucka", "Gucki", "Kraśnik", "Małżonka rajcy Grzegorza Guckiego współnabywczyni łanu Bojarskiego (1690)", [
        w(140, 1690, "Zofia Gucka", "Współnabywczyni", "Kontrakt na 90 zł")
    ]),
    ("Marcin", "Mąka", "", "Kraśnik (Podlesie)", "Zmarły sąsiad łanu Bojarskiego (zm. przed 1690)", [
        w(140, 1690, "olim Marcin Mąka", "Sąsiad (zm.)", "Granice łanu Bojarskiego")
    ]),
    ("Paweł", "Lubański", "", "Kraśnik (Podlesie)", "Sąsiad łanu Bojarskiego na Podlesiu (1690)", [
        w(140, 1690, "Paweł Lubański", "Sąsiad", "Granice łanu Bojarskiego")
    ]),
    ("Jan", "Grymużek", "Grymuza", "Kraśnik", "Syn śp. ławnika Jana Grymuzy sprzedający grunt przy Fortce Lubelskiej i zeznający dług 260 zł (1690)", [
        w(141, 1690, "H. Joannes Grymużek", "Sprzedający", "Sprzedaż gruntu za 20 zł"),
        w(142, 1690, "H. Joannes Grymużek", "Dłużnik", "Obligacja na 260 zł dla Grzegorza Guckiego"),
        w(143, 1690, "Jan Grymużek", "Dłużnik", "Dokończenie obligacji"),
    ]),
    ("Jan", "Grymuza", "", "Kraśnik", "Zmarły ławnik kraśnicki, ojciec Jana i Stanisława Grymużków (zm. przed 1690)", [
        w(141, 1690, "olim Fam. Jan Grymuza ławnik", "Zmarły ojciec", "Spadek po ojcu"),
        w(142, 1690, "olim Fam. Jan Grymuza ławnik", "Zmarły ojciec", "Długi testamentowe"),
    ]),
    ("Stanisław", "Grymuza", "", "Kraśnik", "Rajca i burmistrz kraśnicki, stryj Jana Grymużka i opiekun sierot po Janie Kulce (1690)", [
        w(141, 1690, "Fam. Stanislaus Grymuza Consul", "Stryj / Asystent", "Sprzedaż gruntu Grymużka"),
        w(142, 1690, "Fam. Stanislaus Grymuza", "Stryj", "Obligacja na 260 zł"),
        w(145, 1690, "Fam. Stanisław Grymuza Burmistrz", "Opiekun sierot", "Wpis opiekuńczy po Janie Kulce"),
    ]),
    ("Jan", "Mrokomier", "Machowicz?", "Kraśnik", "Nabywca gruntu przy Fortce Lubelskiej od Jana Grymużka za 20 zł (1690)", [
        w(141, 1690, "Hon. Joannes Mrokomier [Machowicz?]", "Nabywca", "Kupno gruntu za 20 zł")
    ]),
    ("Maryna", "Mrokomierowa", "Mrokomier, Machowicz?", "Kraśnik", "Żona Jana Mrokomiera współnabywczyni gruntu (1690)", [
        w(141, 1690, "Marina Mrokomierowa", "Współnabywczyni", "Kupno gruntu za 20 zł")
    ]),
    ("Stanisław", "Grymużek", "Grymuza", "Kraśnik", "Brat rodzony Jana Grymużka (1690)", [
        w(141, 1690, "Stanisław Grymużek", "Brat sprzedającego", "Zastrzeżenie praw brata"),
        w(142, 1690, "Stanisław Grymużek", "Brat rodzony", "Obecny przy obligacji na 260 zł"),
    ]),
    ("Foryciński", "(sąsiad)", "", "Kraśnik", "Właściciel działki sąsiadującej z gruntem Grymuzów przy Fortce Lubelskiej (1690)", [
        w(141, 1690, "Foryciński", "Sąsiad", "Granice gruntu przy Fortce Lubelskiej")
    ]),
    ("Anna", "Piotrowczykowa", "Piotrowczyk", "Kraśnik", "Wdowa po Wawrzyńcu Piotrowczyku, obecnie żona Szymona Krzyżewskiego, kwitująca szwagra (1690)", [
        w(143, 1690, "H. Anna Piotrowczykowa", "Kwitująca", "Kwitacja z 60 zł"),
        w(144, 1690, "Anna Piotrowczykowa", "Kwitująca", "Dokończenie kwitacji"),
    ]),
    ("Wawrzyniec", "Piotrowczyk", "", "Kraśnik", "Zmarły mąż Anny, ojciec i brat Michała Piotrowczyka; także odbiorca rezygnacji z 1690 r.", [
        w(143, 1690, "olim H. Laurentius Piotrowczyk", "Zmarły mąż", "Dział spadkowy"),
        w(144, 1690, "olim Wawrzyniec Piotrowczyk", "Zmarły mąż", "Dział spadkowy"),
        w(145, 1690, "H. Laurentius Piotrowczyk", "Nabywca", "Niedokończona rezygnacja roli"),
    ]),
    ("Szymon", "Krzyżewski", "Kaczor?", "Kraśnik", "Drugi mąż Anny Piotrowczykowej (1690)", [
        w(143, 1690, "Szymon Krzyżewski", "Drugi mąż", "Kwitacja Anny Piotrowczykowej")
    ]),
    ("Krzysztof", "Sado", "", "Kraśnik (Przedmieście)", "Opiekun w dziale Piotrowczyków i opiekun sierot po Janie Kulce (1690)", [
        w(143, 1690, "Krzysztof Sado", "Opiekun", "Dział spadkowy Piotrowczyków"),
        w(145, 1690, "Krzysztof Sado", "Opiekun sierot", "Wpis opiekuńczy po Janie Kulce"),
    ]),
    ("Marcin", "Rymarczyk", "Szymanowczyk?", "Kraśnik", "Opiekun obecny przy kwitacji Piotrowczyków (1690)", [
        w(143, 1690, "Marcin Rymarczyk", "Opiekun", "Dział spadkowy Piotrowczyków")
    ]),
    ("Wojciech", "Augustyn", "", "Kraśnik", "Opiekun i uczestnik działu spadkowego Piotrowczyków (1690)", [
        w(143, 1690, "Wojciech Augustyn", "Opiekun", "Dział spadkowy Piotrowczyków"),
        w(144, 1690, "Wojciech Augustyn", "Opiekun", "Dokończenie działu"),
    ]),
    ("Sebastian", "Piotrowczyk", "", "Kraśnik", "Zmarły ojciec braci Wawrzyńca i Michała Piotrowczyków (zm. przed 1690)", [
        w(143, 1690, "olim Sobestian Piotrowczyk", "Zmarły ojciec", "Spadek po ojcu")
    ]),
    ("Maryna", "Ziemkowa", "", "Kraśnik", "Osoba spłacona w dziale spadkowym Piotrowczyków (1690)", [
        w(143, 1690, "Maryna Ziemkowa", "Spłacona ze spadku", "Dział spadkowy Piotrowczyków")
    ]),
    ("Szymon", "Starobratcik", "Starobrat", "Kraśnik", "Sprzedający łąkę na Łokicinie rajcy Grzegorzowi Guckiemu za 24 zł (1690)", [
        w(144, 1690, "H. Simon Starobratcik", "Sprzedający łąkę", "Sprzedaż za 24 zł"),
        w(145, 1690, "Szymon Starobratcik", "Sprzedający", "Dokończenie wpisu"),
    ]),
    ("Anna", "Starobratowa", "Starobrat", "Kraśnik", "Żona Szymona Starobratcika współsprzedająca łąkę (1690)", [
        w(144, 1690, "Anna Starobratowa", "Współsprzedająca", "Sprzedaż łąki za 24 zł")
    ]),
    ("Kasper", "Śmietka", "", "Kraśnik", "Zmarły sąsiad łąki na Łokicinie (zm. przed 1690)", [
        w(144, 1690, "olim Kasper Śmietka", "Sąsiad (zm.)", "Granice łąki")
    ]),
    ("Walenty", "Słomnicki", "", "Kraśnik", "Zmarły sąsiad łąki na Łokicinie (zm. przed 1690)", [
        w(144, 1690, "olim Walenty Słomnicki", "Sąsiad (zm.)", "Granice łąki")
    ]),
    ("Jan", "Kulka", "Kaletka?", "Kraśnik (Przedmieście)", "Zmarły przedmieszczanin, którego sierotom opiekowali się burmistrz Grymuza i Krzysztof Sado (zm. przed 1690)", [
        w(145, 1690, "olim Jan Kulka", "Zmarły ojciec sierot", "Wpis opiekuńczy niedokończony")
    ]),
    ("Maciej", "Kępka", "Kępa", "Kraśnik", "Mieszczanin w sporze o żelazo oraz w procesie spadkowym o grunt na Podlesiu (1690)", [
        w(146, 1690, "H. Mathias Kępka", "Powód", "Sprawa z Stanisławem Rymarczykiem"),
        w(149, 1690, "H. Mathias Kępka", "Powód", "Proces spadkowy przeciw Adamowi Bębikowi"),
        w(150, 1690, "Maciej Kępka", "Powód", "Wyrok na 30 zł"),
    ]),
    ("Stanisław", "Rymarczyk", "", "Kraśnik (Budzyń)", "Mieszkaniec Budzynia pozwany przez Macieja Kępkę (1690)", [
        w(146, 1690, "H. Stanislaus Rymarczyk de Budzyń", "Pozwany", "Sprawa z 11 V 1690")
    ]),
    ("Kazimierz", "Maślanczyk", "", "Kraśnik", "Chłopiec służebny pobity szablą przez Józefa Gromskiego (1690)", [
        w(146, 1690, "H. Casimirus Maślanczyk", "Poszkodowany (obdukcja)", "Obdukcja ran z 11 V 1690"),
        w(147, 1690, "Kazimierz Maślanczyk", "Poszkodowany", "Skarga Moniki Orłowiczowej"),
    ]),
    ("Maryna", "Orowiczówna", "Orłowiczówna?", "Kraśnik", "Wdowa po rajcy Grzegorzu Orłowiczu zgłaszająca obdukcję Kazimierza Maślanczyka (1690)", [
        w(146, 1690, "Maryna Orowiczówna", "Zgłaszająca obdukcję", "Obdukcja z 11 V 1690")
    ]),
    ("Grzegorz", "Orłowicz", "", "Kraśnik", "Zmarły rajca kraśnicki (zm. przed 1690)", [
        w(146, 1690, "olim Grzegorz Orłowicz rajca", "Zmarły mąż", "Obdukcja z 11 V 1690")
    ]),
    ("Józef", "Gromski", "Gronowski?", "Kraśnik", "Szlachetny sługa pana Gałczyńskiego oskarżony o pobicie szablą Kazimierza Maślanczyka (1690)", [
        w(146, 1690, "Gen. Józef Gromski", "Sprawca pobicia", "Obdukcja z 11 V 1690")
    ]),
    ("Gałczyński", "(pan)", "", "Kraśnik (okolice)", "Pan szlachecki, którego sługa pobił Kazimierza Maślanczyka (1690)", [
        w(146, 1690, "pan Gałczyński", "Pan sprawcy", "Obdukcja z 11 V 1690")
    ]),
    ("Tomasz", "Łukomski", "", "Kraśnik", "Ławnik przysięgły spisujący obdukcję Kazimierza Maślanczyka (1690)", [
        w(146, 1690, "Tomasz Łukomski", "Ławnik (obdukcja)", "Obdukcja z 11 V 1690")
    ]),
    ("Jakub", "Jagieła", "Jagiełek", "Kraśnik", "Ojciec Grzegorza pozywający Kazimierza Kłosowicza i Pawła Słomkowskiego o zastaw (1690)", [
        w(147, 1690, "H. Jacobus Jagieła", "Powód", "Sprawa z 13 V 1690")
    ]),
    ("Grzegorz", "Jagieła", "Jagiełek", "Kraśnik", "Syn Jakuba Jagieły (1690)", [
        w(147, 1690, "Gregorius filius Jacobi Jagieła", "Syn powoda", "Sprawa z 13 V 1690")
    ]),
    ("Kazimierz", "Kłosowicz", "", "Kraśnik", "Pozwany przez Jakuba Jagiełę o dawny zastaw (1690)", [
        w(147, 1690, "Casimirus Kłosowicz", "Pozwany", "Sprawa z 13 V 1690")
    ]),
    ("Jan", "Rudnicki", "", "Kraśnik", "Ks. promotor Bractwa Różańca Świętego i prokurator Konwentu Kraśnickiego (1690)", [
        w(147, 1690, "Adm. Rndus Joannes Rudnicki Promotor S. Rosarii", "Powód (ks. promotor)", "Proces o 35 zł wyderkafu")
    ]),
    ("Karol", "Mrożowski", "Mróz?", "Kraśnik", "Mieszczanin skazany na zapłatę 35 zł wyderkafu Konwentowi Kraśnickiemu (1690)", [
        w(147, 1690, "Carolus Mrożowski", "Pozwany", "Wyrok na 35 zł wyderkafu")
    ]),
    ("Monika", "Orłowiczowa", "Orowiczowa", "Kraśnik", "Powódka przeciw Adamowi Prósowi o pobicie chłopca Kazimierza Maślanczyka (1690)", [
        w(147, 1690, "Fam. Monica Orłowiczowa", "Powódka", "Skarga z 13 V 1690"),
        w(148, 1690, "Monika Orłowiczowa", "Powódka", "Dekret z 13 V 1690"),
    ]),
    ("Adam", "Prós", "Poś?", "Kraśnik", "Pozwany przez Monikę Orłowiczową o pobicie chłopca (1690)", [
        w(147, 1690, "H. Adamus Prós", "Pozwany", "Skarga z 13 V 1690"),
        w(148, 1690, "Adam Prós", "Pozwany", "Nakaz zadośćuczynienia"),
    ]),
    ("Szymon", "Bębik", "", "Kraśnik", "Mieszczanin wzmiankowany w dekrecie Orłowiczowej z Prósem (1690)", [
        w(148, 1690, "Szymon Bębik", "Osoba wzmiankowana", "Dekret z 13 V 1690")
    ]),
    ("Paweł", "Sobieszczański", "", "Kraśnik / Rzeczyca", "Pracowity składający relację o kupnie wasąga u Stanisława Nawrockiego (1690)", [
        w(148, 1690, "Lab. Paweł Sobieszczański", "Składający relację", "Relacja z 13 V 1690")
    ]),
    ("Katarzyna", "Wygnanowska", "Wygnanowski", "Kraśnik", "Wdowa po Tomaszu Wygnanowskim zeznająca dług na domu i ogrodzie (1690)", [
        w(148, 1690, "Hon. Katarzyna Wygnanowska", "Dłużniczka", "Submissio z 13 V 1690")
    ]),
    ("Tomasz", "Wygnanowski", "", "Kraśnik", "Zmarły mieszczanin kraśnicki, mąż Katarzyny Wygnanowskiej (zm. przed 1690)", [
        w(148, 1690, "olim Tomasz Wygnanowski", "Zmarły mąż", "Submissio żony")
    ]),
    ("Wawrzyniec", "Skrzypiec", "Skrzypcowa?", "Kraśnik", "Wierzyciel w submisji Katarzyny Wygnanowskiej (1690)", [
        w(148, 1690, "Laurentius Skrzypiec", "Wierzyciel", "Submissio z 13 V 1690")
    ]),
    ("Wawrzyniec", "Maćkowczyk", "", "Kraśnik", "Wierzyciel wymieniony w tekście submisji Katarzyny Wygnanowskiej (1690)", [
        w(148, 1690, "Wawrzyniec Maćkowczyk", "Wierzyciel", "Submissio z 13 V 1690")
    ]),
    ("Marianna", "Łukaszczykowa", "Łukaszczyk", "Kraśnik (Podlesie)", "Żona Pawła Łukaszczyka, córka Adama Bębika i śp. Jadwigi Kępianki (1690)", [
        w(149, 1690, "H. Marianna H. Pauli Łukaszczyk Consors", "Pozwana (córka)", "Proces spadkowy o grunt na Podlesiu")
    ]),
    ("Paweł", "Łukaszczyk", "", "Kraśnik (Podlesie)", "Mąż Marianny Bębikówny (1690)", [
        w(149, 1690, "H. Paulus Łukaszczyk", "Mąż pozwanej", "Proces spadkowy z 24 V 1690")
    ]),
    ("Anna", "Bębikówna", "Bębik", "Kraśnik (Podlesie)", "Panna, córka Adama Bębika i śp. Jadwigi Kępianki (1690)", [
        w(149, 1690, "Anna innupta Filia Adami Bębik", "Pozwana (córka)", "Proces spadkowy z 24 V 1690")
    ]),
    ("Adam", "Bębik", "", "Kraśnik (Podlesie)", "Pozwany przez Macieja Kępkę w sprawie spadkowej o grunt po Jadwidze Kępiance (1690)", [
        w(149, 1690, "H. Adamus Bębik", "Pozwany", "Proces spadkowy z 24 V 1690"),
        w(150, 1690, "Adam Bębik", "Pozwany", "Wyrok na spłatę 30 zł"),
    ]),
    ("Jadwiga", "Kępianka", "Kępa", "Kraśnik (Podlesie)", "Zmarła pierwsza żona Adama Bębika, siostra Macieja Kępki (zm. przed 1690)", [
        w(149, 1690, "olim H. Hedvigis Kępianka", "Zmarła matka / siostra", "Proces spadkowy o macierzyznę")
    ]),
    ("Sebastian", "Łopatka", "", "Kraśnik", "Brat Marianny Siwcowej w procesie o spłatę 30 zł i dług kościelny (1690)", [
        w(150, 1690, "H. Sobestianus Łopatka", "Powód (brat)", "Sprawa z 24 V 1690")
    ]),
    ("Marianna", "Siwcowa", "Siwiec, Szlękowa?", "Kraśnik", "Siostra Sebastiana Łopatki, żona Macieja Siwca (1690)", [
        w(150, 1690, "H. Marianna H. Mathiae Siwiec Consors", "Pozwana (siostra)", "Sprawa o spłatę 30 zł")
    ]),
    ("Maciej", "Siwiec", "Szlęk?", "Kraśnik", "Mąż Marianny Łopatkówny oraz zięć Tomasza Czochyry (1690)", [
        w(150, 1690, "H. Mathias Siwiec [Szlęk?]", "Mąż pozwanej / Zięć", "Sprawy z 24 V 1690")
    ]),
    ("Tomasz", "Czochyra", "Cioch?", "Kraśnik", "Teść Macieja Siwca w sprawie o moderację (1690)", [
        w(150, 1690, "H. Thomas Czochyra", "Powód (teść)", "Sprawa z 24 V 1690")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j25_part6.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j25_part6.json ({len(gen_data)} profili) oraz krasnik_j25_slownik_genealogiczny.csv.")
