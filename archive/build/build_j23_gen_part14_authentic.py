import csv
import json

with open("gen_data_j23_part13.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1672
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
    ("Wojciech", "Dzierżanowski", "", "Kraśnik", "Obywatel kraśnicki zaciągający pożyczkę pogrzebową na zastaw roli (1675)", [
        w(326, 1675, "H. Albertus Dzierżanowski / U. Woyciech Dzierżanowski", "Dłużnik / Kwitujący", "40 złp na pogrzeb")
    ]),
    ("Bartłomiej", "Kępka", "", "Kraśnik", "Wierzyciel Wojciecha Dzierżanowskiego (1675)", [
        w(326, 1675, "Bartholomaeus Kępka", "Wierzyciel", "40 złp")
    ]),
    ("Jadwiga", "Kuśnierzowski", "Kuśnierczanka?", "Kraśnik", "Małżonka Bartłomieja Kępki, wierzycielka (1675)", [
        w(326, 1675, "Hedvigis Kuśnierzowska [lub Kuśnierczanka?]", "Wierzycielka", "40 złp")
    ]),
    ("Wojciech", "Zając", "Zajac?", "Kraśnik", "Strona powodowa w sprawie o zniewagę (1675)", [
        w(327, 1675, "Albertus Zając [lub Zajac?]", "Powód", "Sprawa o zniewagę")
    ]),
    ("Grzegorz", "Bamba", "Bąba?", "Kraśnik", "Pozwany o zniewagę słowną (1675)", [
        w(327, 1675, "Gregorius Bamba [lub Bąba?]", "Pozwany", "Sprawa o zniewagę")
    ]),
    ("Szymon", "Wiąckowic", "Wiackowic?", "Kraśnik", "Instygator Bractwa Różańca św. (1675); ławnik przysięgły kraśnicki (1669)", [
        w(327, 1675, "Hnus Simon Wiąckowic [lub Wiackowic?] Instigator Smi Rosarij", "Instygator Różańca", "Egzekucja czynszów bractwa"),
        w(350, 1669, "Szymon Wiąckowic Ławnik Przysięgły", "Ławnik", "Obdukcja ran Stanisława Gordka")
    ]),
    ("Wojciech", "Zarębliński", "Zarzebliński?", "Kraśnik", "Dłużnik Bractwa Różańca św. (1675)", [
        w(327, 1675, "Albertus Zarieblinski [lub Zarzeblinski?]", "Pozwany / Dłużnik", "Czynsz dla Bractwa Różańca")
    ]),
    ("Piotr", "Winiarz", "", "Kraśnik", "Pozwany o zniewagę słowną (1675)", [
        w(327, 1675, "Petrus Winiarz", "Pozwany", "Sprawa z wdową Tawsiną")
    ]),
    ("Maciej", "Skrzybowski", "", "Kraśnik", "Powód w sprawie o czynsz za dom komornego (1675)", [
        w(327, 1675, "Mathias Skrzybowski", "Powód", "Czynsz komornego")
    ]),
    ("Grzegorz", "Szadzik", "Szadził?", "Kraśnik", "Pozwany o czynsz komornego (1675)", [
        w(327, 1675, "Gregorius Szadzik [lub Szadził?]", "Pozwany", "Czynsz za dom komornego")
    ]),
    ("Bartłomiej", "Bilczek", "", "Grabianka", "Młynarz z Grabianki pozwany przez Wojciecha (1675)", [
        w(328, 1675, "Barthos. Bilczek młynarz Grabiany", "Pozwany (kontumacja)", "Sprawa z Wojciechem")
    ]),
    ("Jakub", "Cich", "Lich?", "Kraśnik", "Powód w sprawie o pożyczoną sól (1675)", [
        w(328, 1675, "Jakub Cich [lub Lich?]", "Powód", "Ćwierć soli")
    ]),
    ("Maciej", "Posypka", "Sosypka?", "Kraśnik", "Pozwany o zwrot pożyczonej soli (1675)", [
        w(328, 1675, "Maciey Posypka [lub Sosypka?]", "Pozwany", "Ćwierć soli")
    ]),
    ("Jeremiasz", "Koflen", "Jerensen?", "Kraśnik", "Powód w sprawie o korzec żyta i tatarki (1675)", [
        w(328, 1675, "Jerensen [lub Jeremiasz?] Koflen", "Powód", "Korzec żyta i tatarki")
    ]),
    ("Jan", "Grymuza", "Grymuga?", "Kraśnik", "Sławetny mieszczanin i ławnik kraśnicki (1672–1675)", [
        w(328, 1675, "Sławetny Pan Jan Grymuza [lub Grymuga?]", "Pozwany", "Korzec żyta i tatarki"),
        w(337, 1672, "Jan Grymuza", "Ławnik", "Wizja szkody w owsie Krzysztofa Szady")
    ]),
    ("Wawrzyniec", "Kosiński", "", "Przedmieście Kraśnika", "Przedmieszczanin składający zeznanie o pustce z okresu powietrza (1675)", [
        w(328, 1675, "Laurentius przedmieszczanin Kosiński", "Świadek", "Zeznanie o pustej chałupie i roli")
    ]),
    ("Kazimierz", "Rosoński", "Roznoski?", "Kraśnik", "Powód w sprawie o szkalowanie (1681)", [
        w(329, 1681, "Casimirus Rosoński [lub Roznoski?]", "Powód", "Sprawa o szkalowanie")
    ]),
    ("Stanisław", "Konfarski", "Janfarski?", "Kraśnik", "Pozwany w sprawie o szkalowanie (1681)", [
        w(329, 1681, "Hnus Stanislaus Konfarski [lub Janfarski?]", "Pozwany", "Sprawa o szkalowanie")
    ]),
    ("Wojciech", "Landreliki", "Sandreliki?", "Kraśnik", "Pozwany o nieoddanie ćwierci owsa (1681)", [
        w(329, 1681, "Hnus Albertus Landreliki [lub Sandreliki?]", "Pozwany (kontumacja)", "Ćwierć owsa")
    ]),
    ("Jakub", "Giżycki", "Gizycki?", "Kraśnik", "Powód w sprawie o zniewagę (1681)", [
        w(329, 1681, "Hnus Jacobus Giżycki [lub Gizycki?]", "Powód", "Sprawa o zniewagę")
    ]),
    ("Jadwiga", "Schoński", "Sokońska?", "Kraśnik", "Pozwana o zniewagę (1681)", [
        w(329, 1681, "Hedvigis Schońska [lub Sokońska?]", "Pozwana", "Sprawa o zniewagę")
    ]),
    ("Smul", "Żyd", "", "Kraśnik", "Mieszkaniec kraśnicki poszkodowany przez świnie wdowy Dubikowej (1681)", [
        w(329, 1681, "Niewierny Żyd Smul Obywatel Kraśnicki", "Powód / Protestujący", "Szkoda w sklepie i piwie"),
        w(330, 1681, "Judaeus Smul", "Powód", "Wyrok o naprawę szkody")
    ]),
    ("Maciej", "Peron", "Seron?", "Kraśnik", "Pozwany o dług (1681)", [
        w(330, 1681, "Matthaeus Peron [lub Seron?]", "Pozwany", "Dług z kosztem")
    ]),
    ("Adam", "Stawowski", "Skawowski?", "Turowin (Turobin)", "Mieszczanin z Turowina protestujący przeciw Walentemu Żytkowicowi (1681)", [
        w(330, 1681, "Adam Stawowski [lub Skawowski?] Mieszczanin z Miasta Turowina", "Protestujący", "Zniewaga i pobicie na wiecu"),
        w(331, 1681, "Protestans Adam Stawowski", "Protestujący", "Dokończenie protestacji")
    ]),
    ("Walenty", "Żytkowic", "", "Kraśnik", "Mieszczanin kraśnicki oskarżony o zniewagę i pobicie na wiecu (1681)", [
        w(330, 1681, "Walenty Żytkowic Mieszczanin Kraśnicki", "Oskarżony", "Zniewaga Adama Stawowskiego"),
        w(331, 1681, "Żytkowic", "Oskarżony", "Dokończenie protestacji")
    ]),
    ("Baltazar", "Szafrankowic", "Szafrańkowicz?", "Kraśnik", "Sławetny mieszczanin protestujący o zniewagę na ulicy (1681)", [
        w(332, 1681, "Honoratus Balthasar Szafrankowic [lub Szafrańkowicz?]", "Protestujący", "Contumelia illata")
    ]),
    ("Jan", "Barankowic", "", "Kraśnik", "Oskarżony o zniewagę i pobicie Baltazara Szafrankowica (1681)", [
        w(332, 1681, "Joannes Barankowic", "Pozwany / Oskarżony", "Zniewaga i pobicie")
    ]),
    ("Jan", "Tokarz", "", "Kraśnik", "Powód w sprawie o naprawę płotu i stajni (1672)", [
        w(333, 1672, "Joannes Tokarz", "Powód", "Naprawa płotu i stajni")
    ]),
    ("Wojciech", "Zysko", "Zych?", "Kraśnik", "Pozwany o naprawę płotu i stajni (1672)", [
        w(333, 1672, "Albertus Zysko [lub Zych?]", "Pozwany", "Naprawa płotu i stajni")
    ]),
    ("Agnieszka", "Stach", "Staszkowa?", "Kraśnik", "Wdowa oskarżająca Pawła Mądrego i żonę o pobicie (1672)", [
        w(333, 1672, "Agnes Stachowa [lub Staszkowa?] Vidua", "Powódka", "Pobicie wdowy")
    ]),
    ("Paweł", "Mądry", "", "Kraśnik", "Pozwany z małżonką o pobicie Agnieszki Stachowej (1672)", [
        w(333, 1672, "Paulus Mądry", "Pozwany", "Pobicie wdowy")
    ]),
    ("Feliks", "Żyd", "", "Kraśnik", "Wierzyciel w sprawie o czynsz za grunt (1672)", [
        w(334, 1672, "Pfidus Judaeus Felix", "Powód", "10 złp 15 gr czynszu")
    ]),
    ("Jan", "Grzegorczyk", "Szegorczyk?", "Kraśnik", "Pozwany przez Bractwo Różańcowe o dług 160 złp (1672)", [
        w(334, 1672, "Janus Grzegorczyk [lub Szegorczyk?]", "Pozwany / Dłużnik", "160 złp długu Bractwu")
    ]),
    ("Jan", "Sudzak", "Dudek?", "Kraśnik", "Powód przeciw Marcinowi Dąbkowi o spustoszenie (1672)", [
        w(334, 1672, "Joannes Sudzak [lub Dudek?]", "Powód", "Sprawa o spustoszenie")
    ]),
    ("Marcin", "Dąbek", "", "Kraśnik", "Pozwany o spustoszenie (1672)", [
        w(334, 1672, "Martinus Dąbek", "Pozwany", "Sprawa o spustoszenie")
    ]),
    ("Jakub", "Kałaga", "", "Kraśnik", "Pozwany o czynsz na rzecz Szpitala Ubogich (1672)", [
        w(335, 1672, "Jacobus Kałaga", "Pozwany", "Czynsz dla szpitala ubogich")
    ]),
    ("Łukasz", "Stępień", "", "Kraśnik", "Ksiądz w sprawie o dylację (1672)", [
        w(335, 1672, "Rndus D. Łukasz Stępień", "Strona", "Sprawa o dylację")
    ]),
    ("Walenty", "Janikowic", "Janaszkowic", "Kraśnik", "Wójt przysięgły kraśnicki (1669–1672)", [
        w(335, 1672, "Sławetny Pan Walenty Janikowic Woyt", "Wójt", "Delegacja na obdukcję Doroty Jajczykowej"),
        w(336, 1672, "Walenty Janikowic", "Wójt", "Delegacja na wizję sadu"),
        w(337, 1672, "Sław. Walenty Janikowic Woyt", "Wójt", "Delegacja na wizje szkód"),
        w(340, 1670, "P. Walenty Janikowic Woyt", "Wójt", "Delegacja na wizję żyta"),
        w(342, 1670, "Pan Walenty Janaszkowic", "Wójt", "Delegacja na obdukcję Tomasza Skowronowica"),
        w(349, 1669, "D. Walenty Janaszkowic Advocatus", "Wójt", "Delegacja na obdukcję Żyda Barana"),
        w(350, 1669, "Sław. P. Walenty Janikowic Woyt", "Wójt", "Delegacje na obdukcje ran")
    ]),
    ("Jan", "Kałużyk", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(335, 1672, "Sławetny Pan Jan Kałużyk Ławnik Przysięgły", "Ławnik", "Obdukcja ran Doroty Jajczykowej")
    ]),
    ("Jan", "Popiełoński", "Koziołoński?", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(335, 1672, "Jan Popiełoński [lub Koziołoński?] Ławnik Przysięgły", "Ławnik", "Obdukcja ran Doroty Jajczykowej")
    ]),
    ("Dorota", "Jajczyk", "", "Kraśnik", "Poszkodowana w obdukcji ran zadanych przez Jakuba Warchoła (1672)", [
        w(335, 1672, "Dorothea Jajczykowa", "Poszkodowana", "Obdukcja ran głowy i rąk")
    ]),
    ("Jakub", "Warchoł", "Warchoz?", "Kraśnik", "Oskarżony o ciężkie pobicie pałką Doroty Jajczykowej (1672)", [
        w(335, 1672, "Jakub Warchoł [lub Warchoz?]", "Oskarżony", "Pobicie Doroty Jajczykowej")
    ]),
    ("Ubald", "Ignaczkowic", "Janaszkowic", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki (1672)", [
        w(336, 1672, "Ubaldus Ignaczkowic Advocatus et Judex Ordinarius", "Wójt / Poszkodowany", "Wizja szkody w sadzie"),
        w(338, 1672, "D. Ubaldus Janaszkowic Advocatus", "Wójt", "Limitacja sądów")
    ]),
    ("Tomasz", "Paszkowic", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(336, 1672, "Tomasz Paszkowic", "Ławnik", "Wizja szkody w sadzie wójta"),
        w(337, 1672, "Tomasz Paszkowic", "Ławnik", "Obdukcja ran Jakuba Bogutty"),
        w(338, 1672, "Tomasz Paszkowic", "Ławnik", "Wizje szkód w tatarce i owsie"),
        w(339, 1672, "Tomasz Paszkowic", "Ławnik", "Obdukcja ran Marianny Jędrzejowej")
    ]),
    ("Wojciech", "Banaśkowic", "Banaczkowic?", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(336, 1672, "Wojciech Banaśkowic [lub Banaczkowic?]", "Ławnik", "Wizja szkody w sadzie wójta"),
        w(337, 1672, "Wojciech Banaśkowic", "Ławnik", "Wizja szkody w tatarce Wojciecha Aurelka")
    ]),
    ("Krzysztof", "Grzybak", "", "Kraśnik", "Powód w sprawie o zabicie gęsi (1672)", [
        w(336, 1672, "Hnus Christophorus Grzybak", "Powód", "Sprawa o gęś na rzece")
    ]),
    ("Grzegorz", "Pęsik", "Pęsak?", "Kraśnik", "Pozwany o zabicie gęsi na rzece (1672)", [
        w(336, 1672, "Hnus Gregorius Pęsik [lub Pęsak?]", "Pozwany", "Sprawa o gęś")
    ]),
    ("Stanisław", "Derka", "Szewko", "Kraśnik", "Powód w sprawie o zniewagę (1672)", [
        w(336, 1672, "Hnus Stanislaus Derka alias Szewko", "Powód", "Sprawa o zniewagę")
    ]),
    ("Andrzej", "Jawiecki", "Sawiecki?", "Kraśnik", "Pozwany o zniewagę Stanisława Derki (1672)", [
        w(336, 1672, "Hnus Andreas Jawiecki [lub Sawiecki?]", "Pozwany", "Sprawa o zniewagę")
    ]),
    ("Jan", "Bałusieński", "Bałuszewski?", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(336, 1672, "Fmus Joannes Bałusieński [lub Bałuszewski?] Scabinus Jurat.", "Ławnik / Powód", "Sprawa przeciw Jakubowi Musze")
    ]),
    ("Jakub", "Mucha", "", "Kraśnik", "Pozwany przez ławnika Jana Bałusieńskiego (1672)", [
        w(336, 1672, "Mucha Jacobus", "Pozwany", "Sprawa z Janem Bałusieńskim")
    ]),
    ("Sebastian", "Bałusieński", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1670–1672)", [
        w(337, 1672, "Pan Sebastian Bałusieński", "Ławnik", "Wizja szkody w owsie Krzysztofa Szady"),
        w(339, 1672, "Sebastian Bałusieński", "Ławnik", "Obdukcja ran Marianny Jędrzejowej"),
        w(340, 1670, "Sebastian Bałusieński Ławnik", "Ławnik", "Oględziny żyta Piotra Kołodzieja"),
        w(342, 1670, "Sebastian Bałusieński Ławnik", "Ławnik", "Obdukcja ran Tomasza Skowronowica")
    ]),
    ("Krzysztof", "Szada", "", "Kraśnik", "Poszkodowany w szkodach polnych i sprawie Jana Bałaji (1670–1672)", [
        w(337, 1672, "Krzysztof Szada", "Poszkodowany", "20 kop owsa pod Poświętnem"),
        w(345, 1670, "Krzysztof Szada", "Wierzyciel", "Zaspokojenie z konia Jana Bałaji"),
        w(346, 1670, "Krzysztof Szada", "Przysięgający", "Przysięga na 50 złp szkody")
    ]),
    ("Tomasz", "Pęsik", "Pęsak?", "Kraśnik", "Oskarżany o szkody polne, pobicie wdowy i dylacje (1669–1672)", [
        w(337, 1672, "Tomasz Pęsik", "Pozwany", "Szkody w owsie i tatarce"),
        w(339, 1672, "Tomasz Pęsik", "Oskarżony", "Pobicie wdowy Marianny Jędrzejowej"),
        w(348, 1669, "Thomas Pęsik [lub Pęsak?]", "Pozwany", "Sprawa z Marcinem Sitarskim")
    ]),
    ("Józef", "Rabak", "", "Kraśnik", "Pracowity świadek w sprawie szkody polnej Krzysztofa Szady (1672)", [
        w(337, 1672, "Pracowity Józef Rabak", "Świadek", "Zeznanie o koniach Tomasza Pęsika")
    ]),
    ("Paweł", "Mątkowski", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(337, 1672, "Paweł Mątkowski", "Ławnik", "Wizja szkody Aurelka i obdukcja Bogutty")
    ]),
    ("Wojciech", "Aurelko", "", "Kraśnik", "Poszkodowany w tatarce pod Poświętnem (1672)", [
        w(337, 1672, "Albertus Aurelko", "Poszkodowany", "30 kop tatarki")
    ]),
    ("Jakub", "Bogutta", "Maciej Jakub Bogutta", "Kraśnik", "Uczciwy mieszczanin pobity w karczmie u Lendry (1672)", [
        w(337, 1672, "Uczciwy Jakub Bogutta", "Poszkodowany / Protestujący", "Pobicie w karczmie Lendry"),
        w(338, 1672, "Jacobus Bogutta", "Powód", "Świadectwo Wawrzyńca Dudkowskiego"),
        w(339, 1672, "Mathias Jacobus Bogutta", "Powód", "Sprawa przeciw Peronikom")
    ]),
    ("Andrzej", "Peronik", "", "Kraśnik", "Oskarżony z bratem Maciejem o pobicie Jakuba Bogutty (1672)", [
        w(337, 1672, "Andrzej Peronik", "Oskarżony", "Bójka u Lendry"),
        w(338, 1672, "Andrzej Peronik", "Oskarżony", "Zeznanie świadka"),
        w(339, 1672, "Andreas Peronik", "Pozwany", "Sprawa z Boguttą")
    ]),
    ("Maciej", "Peronik", "", "Kraśnik", "Oskarżony o pobicie Bogutty oraz powód przeciw Grudniewskiemu (1672)", [
        w(337, 1672, "Maciej Peronik", "Oskarżony", "Bójka u Lendry"),
        w(338, 1672, "Mathias Peronik", "Oskarżony", "Zeznanie świadka"),
        w(339, 1672, "Mathias Peronik", "Pozwany / Powód", "Sprawa z Boguttą i Grudniewskim")
    ]),
    ("Wawrzyniec", "Dudkowski", "", "Kraśnik", "Uczciwy świadek bójki w karczmie u Lendry (1672)", [
        w(338, 1672, "Uczciwy Wawrzyniec Dudkowski", "Świadek", "Zeznanie o bójce Peroników z Boguttą")
    ]),
    ("Jakub", "Młynarczyk", "", "Kraśnik", "Poszkodowany w szkodach w jęczmieniu i tatarce (1672)", [
        w(338, 1672, "Jacobus Młynarczyk", "Poszkodowany", "Wizja szkody")
    ]),
    ("Paweł", "Słonkowski", "Słomkowski?", "Kraśnik", "Ławnik przysięgły kraśnicki (1672)", [
        w(338, 1672, "Paweł Słonkowski", "Ławnik", "Wizje szkód Młynarczyka i Rodzonka")
    ]),
    ("Tomasz", "Jaskiewicz", "Jasko?", "Kraśnik", "Wskazany jako winowajca szkody w tatarce Młynarczyka (1672)", [
        w(338, 1672, "Tomasz Jaskiewicz [lub Jasko?]", "Oskarżony", "Szkoda w tatarce i jęczmieniu")
    ]),
    ("Wojciech", "Rodzonek", "", "Kraśnik", "Poszkodowany w owsie przez świnie Janowej Dudkowej (1672)", [
        w(338, 1672, "Albertus Rodzonek", "Poszkodowany", "Wizja szkody w owsie")
    ]),
    ("Janowa", "Dudek", "Dudkowicowa?", "Kraśnik", "Oskarżona o szkodę w owsie Wojciecha Rodzonka przez świnie (1672)", [
        w(338, 1672, "Janowa Dudkowa [lub Dudkowicowa?]", "Oskarżona", "Szkoda w owsie")
    ]),
    ("Jan", "Grudniewski", "Prudniewski?", "Kraśnik", "Pozwany przez Macieja Peronika o dług (1672)", [
        w(339, 1672, "Joannes Grudniewski [lub Prudniewski?]", "Pozwany", "Sprawa o dług")
    ]),
    ("Zofia", "Łysicki", "Łysiakowa?", "Kraśnik", "Powódka w sprawie przeciw Dobeszowi Romiedze (1672)", [
        w(339, 1672, "Sophia Łysicka [lub Łysiakowa?]", "Powódka", "Sprawa o krzywdę")
    ]),
    ("Dobesz", "Romiega", "Romiga?", "Kraśnik", "Pozwany przez Zofię Łysicką (1672)", [
        w(339, 1672, "Dobesus Romiega [lub Romiga?]", "Pozwany", "Sprawa o krzywdę")
    ]),
    ("Marianna", "Jędrzej", "Jędruchowa?", "Kraśnik", "Wdowa pobita przez Tomasza Pęsika (1672)", [
        w(339, 1672, "Hsta Marianna Jędrzejowa [lub Jędruchowa?] Vidua", "Poszkodowana", "Obdukcja ran głowy i pleców")
    ]),
    ("Marianna", "Kłopot", "", "Kraśnik", "Wdowa procesująca się o burki i łoktusze (1670)", [
        w(340, 1670, "Marianna Kłopotowa Vidua", "Powódka", "Sprawa o burki i łoktusze"),
        w(342, 1670, "Hna Kłopotowa Vidua", "Powódka", "Wyrok nakazujący oddanie")
    ]),
    ("Zofia", "Brestkowic", "Chrestkowicowa?", "Kraśnik", "Wdowa pozwana o burki i łoktusze przez Mariannę Kłopotową (1670)", [
        w(340, 1670, "Sophia Brestkowicowa [lub Chrestkowicowa?]", "Pozwana", "Sprawa o burki i łoktusze"),
        w(342, 1670, "Vidua Brestkowicowa", "Pozwana", "Wyrok oddania burki")
    ]),
    ("Piotr", "Kołodziej", "Ozonka?, Ożonka?", "Kraśnik", "Ławnik przysięgły oraz mieszczanin kraśnicki (1670)", [
        w(340, 1670, "Hnus Petrus Kołodziey", "Właściciel pola", "Oględziny żyta"),
        w(342, 1670, "Petrus Ozonka [lub Ożonka?] alias Kołodziey / Ławnik", "Powód / Ławnik", "Sprawa o wieprza i obdukcja ran"),
        w(343, 1670, "Piotr Kołodziey", "Ojciec poszkodowanego", "Zeznania o pobiciu syna Pawła")
    ]),
    ("Stanisław", "Grymuza", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1670)", [
        w(340, 1670, "Stanisław Grymuza Ławnik", "Ławnik", "Oględziny żyta Piotra Kołodzieja")
    ]),
    ("Walenty", "Karbela", "Piekarz?", "Kraśnik", "Oskarżony o świętokradczą kradzież wotum i pieniędzy Bractwa Różańcowego, skazany na tortury (1670)", [
        w(341, 1670, "Valentinus Karbela [lub Karbela alias Piekarz?] Inculpatus", "Obwiniony", "Proces o świętokradztwo"),
        w(342, 1670, "Walenty Karbela", "Obwiniony", "Dekret tortur")
    ]),
    ("Jan", "Grudniewicz", "", "Kraśnik", "Przedstawiciel Bractwa Różańcowego w procesie Walentego Karbeli (1670)", [
        w(341, 1670, "Jan Grudniewicz", "Oskarżyciel / Świadek", "Proces o świętokradztwo")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Pozwany o zabicie wieprza (1670)", [
        w(342, 1670, "Andreas Panek", "Pozwany", "Sprawa o zabicie wieprza")
    ]),
    ("Tomasz", "Skowronowic", "", "Kraśnik", "Poszkodowany w obdukcji ran zadanych przez Marcina Treskę (1670)", [
        w(342, 1670, "Hntus Thomas Skowronowic Actor", "Poszkodowany", "Obdukcja ran")
    ]),
    ("Marcin", "Treska", "", "Kraśnik", "Oskarżony o zranienie Tomasza Skowronowica (1670)", [
        w(342, 1670, "Marcin Treska", "Oskarżony", "Zranienie Tomasza Skowronowica")
    ]),
    ("Zofia", "Żytkowic", "", "Kraśnik", "Wdowa protestująca z dziećmi przeciwko najściu na dom (1670)", [
        w(342, 1670, "Hsta Sophia Żytkowa", "Protestująca", "Najście z kijami na dom"),
        w(343, 1670, "Zofia Żytkowa", "Protestująca", "Dokończenie protestacji")
    ]),
    ("Stanisław", "Szadzik", "Szadził?", "Kraśnik", "Oskarżony o najście na dom Zofii Żytkowej (1670)", [
        w(342, 1670, "Stanislaus Szadzik [lub Szadził?]", "Oskarżony", "Najście na dom Zofii Żytkowej"),
        w(343, 1670, "Stanislaus Szadzik", "Powód", "Sprawa o grunty")
    ]),
    ("Tomasz", "Jurkowic", "", "Kraśnik", "Współoskarżony o najście na dom Zofii Żytkowej (1670)", [
        w(342, 1670, "Tomasz Jurkowic", "Oskarżony", "Najście na dom")
    ]),
    ("Szymon", "Gruszecki", "", "Kraśnik", "Współoskarżony o najście na dom Zofii Żytkowej (1670)", [
        w(342, 1670, "Szymon Gruszecki", "Oskarżony", "Najście na dom")
    ]),
    ("Grzegorz", "Ancon", "Arcon?, Anton?", "Kraśnik", "Pozwany w sprawie o grunty przez Stanisława Szadzika (1670)", [
        w(343, 1670, "Gregorius Ancon [lub Arcon / Anton?]", "Pozwany", "Sprawa o grunty")
    ]),
    ("Paweł", "Kołodziej", "", "Kraśnik", "Syn Piotra Kołodzieja pobity przez złodzieja w ogrodzie (1670)", [
        w(343, 1670, "Pawełek syn Piotra Kołodzieja", "Poszkodowany", "Napad złodzieja w ogrodzie")
    ]),
    ("Ewa", "Prostkowic", "Brestkowicowa?", "Kraśnik", "Małżonka Prostkowica, świadek w sprawie Piotra Kołodzieja (1670)", [
        w(343, 1670, "Uczciwa Ewa Małżonka Prostkowica [lub Brestkowicowa?]", "Świadek", "Zeznanie o złodzieju w ogrodzie")
    ]),
    ("Regina Anna", "Drążek", "", "Kraśnik", "Małżonka Macieja Drążka, świadek w sprawie Piotra Kołodzieja (1670)", [
        w(343, 1670, "Regina Anna Macieia Drążka Małżonka", "Świadek", "Zeznanie o ucieczce złodzieja")
    ]),
    ("Jan", "Bałaja", "Bałajczyk", "Zarzecze (Kraśnik)", "Mieszczanin z Zarzecza skazany na banicję i konfiskatę dóbr (484 złp) za kradzieże (1670)", [
        w(344, 1670, "Jan Bałaja [Bałajczyk]", "Skazany (banicja)", "Proces o kradzieże i konfiskata"),
        w(345, 1670, "Jan Bałaja / Bałajczyk", "Skazany", "Podział ruchomości i sukni"),
        w(346, 1670, "Jan Bałaja", "Skazany", "Przysięgi poszkodowanych"),
        w(347, 1670, "Jan Bałaja", "Skazany", "Taksa dóbr na Zarzeczu (484 złp)")
    ]),
    ("Jan", "Łapiński", "", "Kraśnik", "Główny poszkodowany przez Jana Bałaję na 300 złp (1670)", [
        w(344, 1670, "Jan Łapiński", "Powód / Poszkodowany", "300 złp szkody"),
        w(346, 1670, "Jan Łapiński", "Przysięgający", "Przysięga na 300 złp")
    ]),
    ("Jakub", "Feliks", "", "Kraśnik", "Żyd kraśnicki poszkodowany przez Jana Bałaję (1670)", [
        w(344, 1670, "Jakub Feliks", "Poszkodowany", "330 złp szkody"),
        w(345, 1670, "Jakub Feliks Aktor", "Wierzyciel", "10 złp z podziału"),
        w(346, 1670, "Jakub Feliks", "Przysięgający", "Przysięga na 300 złp"),
        w(347, 1670, "Feliks", "Przysięgający w bóżnicy", "Wykonanie przysięgi")
    ]),
    ("Dawid", "Rzeźnik", "", "Kraśnik", "Żyd kraśnicki poszkodowany przez Jana Bałaję na 30 złp (1670)", [
        w(344, 1670, "Dawid Rzeźnik", "Poszkodowany", "15 złp szkody"),
        w(346, 1670, "Dawid Rzeźnik", "Przysięgający", "Przysięga na 30 złp"),
        w(347, 1670, "Dawid", "Przysięgający w bóżnicy", "Wykonanie przysięgi")
    ]),
    ("Jakub", "Horajczyk", "", "Kraśnik", "Żyd kraśnicki poszkodowany przez Jana Bałaję na 50 złp (1670)", [
        w(344, 1670, "Jakub Horajczyk", "Poszkodowany", "15 złp szkody"),
        w(346, 1670, "Jakub Horajczyk", "Przysięgający", "Przysięga na 50 złp"),
        w(347, 1670, "Jakub Horajczyk", "Przysięgający w bóżnicy", "Wykonanie przysięgi")
    ]),
    ("Piotr", "Kotkiewicz", "", "Kraśnik", "Poszkodowany przez kradzieże Jana Bałaji (1670)", [
        w(344, 1670, "Piotr Kotkiewicz", "Poszkodowany", "Szkody przez kradzież")
    ]),
    ("Jan", "Cieliczka", "", "Kraśnik", "Mieszczanin lub kozak zaspokojony z koni Jana Bałaji (1670)", [
        w(345, 1670, "Jan Cieliczka", "Wierzyciel", "Spłata za konie")
    ]),
    ("Marek", "Marcha", "Marka?", "Kraśnik", "Żyd kraśnicki poszkodowany przez Jana Bałaję za dwa postawy sukna (1670)", [
        w(345, 1670, "Żyd Marek", "Wierzyciel", "Przyznana suknia Bałajczyka"),
        w(346, 1670, "Marek Marcha [lub Marka?]", "Przysięgający", "70 złp za sukno"),
        w(347, 1670, "Marek Marcha", "Przysięgający w bóżnicy", "Przysięga na 120 złp")
    ]),
    ("Berek", "Koplik", "", "Kraśnik", "Arendarz żydowski i wierzyciel w procesie Jana Bałaji (1670)", [
        w(344, 1670, "Berek", "Poszkodowany", "170 złp"),
        w(345, 1670, "Żyd Arendarz Berek", "Wierzyciel", "60 złp z dóbr"),
        w(346, 1670, "Berek Koplik", "Przysięgający", "Jurament na 300 złp (nieodebrane 290 złp)"),
        w(347, 1670, "Koplik", "Wierzyciel", "Utrzymanie przysięgi")
    ]),
    ("Agnieszka", "Grabowska", "", "Kraśnik", "Mieszczanka procesująca się z Dubikową o zniewagi na rynku (1669)", [
        w(348, 1669, "Agnes Grabowska", "Powódka", "Kłótnia na rynku koło jatek"),
        w(349, 1669, "Grabowska Actrix Vidua", "Powódka", "Dylacja z Dubikową")
    ]),
    ("Michał", "Winiarz", "", "Kraśnik", "Przysięgły świadek kłótni na rynku między Dubikową a Grabowską (1669)", [
        w(348, 1669, "Michał Winiarz", "Świadek", "Zeznanie o kłótni na rynku")
    ]),
    ("Maryna", "Piasecka", "", "Kraśnik", "Przysięgły świadek kłótni na rynku między Dubikową a Grabowską (1669)", [
        w(348, 1669, "Maryna Piasecka", "Świadek", "Zeznanie o słowach na rynku")
    ]),
    ("Marcin", "Sitarski", "Sitarz", "Kraśnik", "Ławnik przysięgły kraśnicki oraz strona w sprawach sądowych (1669)", [
        w(348, 1669, "Martinus Sitarski", "Powód", "Sprawa z Tomaszem Pęsikiem"),
        w(349, 1669, "Marcin Sitarz / Martinus Sitarski", "Ławnik / Pozwany", "Obdukcja Żyda Barana i sprawa z Baranem"),
        w(350, 1669, "Marcin Sitarski Scabinus", "Ławnik", "Obdukcja Wawrzyńca Żytkowica")
    ]),
    ("Benedykt", "Kowal", "", "Kraśnik", "Powód w oddalonej sprawie przeciw Adamowi Pęsikowi (1669)", [
        w(349, 1669, "Benedictus Kowal", "Powód", "Oddalenie pozwu z braku dowodów")
    ]),
    ("Adam", "Pęsik", "Dzik?", "Kraśnik", "Pozwany przez Benedykta Kowala (1669)", [
        w(349, 1669, "Adamus Pęsik [lub Dzik?]", "Pozwany", "Uwolniony od pozwu")
    ]),
    ("Błażej", "Kołodziejczyk", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1669)", [
        w(349, 1669, "Sławetny Błażej Kołodziejczyk", "Ławnik", "Obdukcja ran Żyda Barana")
    ]),
    ("Baran", "Żyd", "Baren", "Kraśnik", "Poszkodowany w obdukcji ran oraz powód przeciw Marcinowi Sitarskiemu (1669)", [
        w(349, 1669, "Infidelis Baran / Judaeus Baren", "Poszkodowany / Powód", "Obdukcja ran i sprawa z Sitarskim")
    ]),
    ("Augustyn", "Pęsik", "", "Kraśnik", "Uczestnik sprawy z udziałem Żyda Muchy (1669)", [
        w(349, 1669, "Augustyn Pęsik", "Strona", "Sprawa z Żydem Muchą")
    ]),
    ("Łukasz", "Baranowski", "", "Kraśnik", "Pozwany przez Ewę, skazany na kontumację (1669)", [
        w(349, 1669, "Lucas Baranowski", "Pozwany (kontumacja)", "Sprawa z instancji Ewy")
    ]),
    ("Stanisław", "Gordko", "Gordka?", "Blichów", "Pracowity z Blichowa poszkodowany w obdukcji ran zadanych przez Stanisława Mąkę (1669)", [
        w(350, 1669, "Laboriosus Stanislaus Gordko [lub Gordka?] de Blichow", "Poszkodowany", "Obdukcja ran rąk i palców")
    ]),
    ("Paweł", "Waworica", "Skowronek?", "Kraśnik", "Ławnik przysięgły kraśnicki (1669)", [
        w(350, 1669, "Paweł Waworica [lub Skowronek?] Ławnik Przysięgły", "Ławnik", "Obdukcja ran Stanisława Gordka")
    ]),
    ("Stanisław", "Mąka", "", "Blichów", "Oskarżony o pobicie kijem Stanisława Gordka z Blichowa (1669)", [
        w(350, 1669, "Stanisław Mąka z Blichowa", "Oskarżony", "Pobicie kijem")
    ]),
    ("Wawrzyniec", "Żytkowic", "", "Kraśnik", "Poszkodowany w obdukcji ran twarzy i głowy zadanych przez Grzegorza Kuczkę (1669)", [
        w(350, 1669, "H. Laurentius Żydkowic [Żytkowic]", "Poszkodowany", "Obdukcja ran twarzy, nosa i głowy")
    ]),
    ("Medard", "Dubik", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1669)", [
        w(350, 1669, "Medard Dubik Scabinus", "Ławnik", "Obdukcja ran Wawrzyńca Żytkowica")
    ]),
    ("Grzegorz", "Kuczka", "Kucharski?", "Kraśnik", "Oskarżony o pobicie Wawrzyńca Żytkowica (1669)", [
        w(350, 1669, "Gregorius Kuczka [lub Kucharski?]", "Oskarżony", "Pobicie Wawrzyńca Żytkowica")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j23_part14.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open("krasnik_j23_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Zapisano gen_data_j23_part14.json ({len(gen_data)} profili) i CSV.")
