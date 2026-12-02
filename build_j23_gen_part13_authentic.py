import csv
import json

with open("gen_data_j23_part12.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1673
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
    ("Walenty", "Kanbek", "Karbek", "Kraśnik", "Instygator Konwentu Kraśnickiego oskarżający młynarzów ze Stróży (1675)", [
        w(301, 1675, "Valentinus Karbek [lub Kanbek?] Instygator", "Instygator Konwentu", "Rozprawa kryminalna młynarzów")
    ]),
    ("Jan", "Dudek", "", "Stróża", "Delator w sprawie kryminalnej przeciwko młynarzom ze Stróży (1675)", [
        w(301, 1675, "Joannes Dudek Delator", "Delator", "Rozprawa kryminalna")
    ]),
    ("Wojciech", "Sosnowik", "", "Stróża", "Delator w sprawie kryminalnej przeciwko młynarzom ze Stróży (1675)", [
        w(301, 1675, "Sosnowik Delator", "Delator", "Rozprawa kryminalna")
    ]),
    ("Maciej", "Młodowski", "[Młodawski?]", "Kraśnik", "Namiestnik pański obecny na rozprawie kryminalnej młynarzów ze Stróży (1675)", [
        w(301, 1675, "JMP Maciej Młodowski [lub Młodawski?] Namiestnik", "Namiestnik", "Rozprawa kryminalna młynarzów")
    ]),
    ("Piotr", "Janiś", "[Janik?]", "Kraśnik", "Współpowód z Wojciechem Szafrańskim przeciw Sebastianowi Żabie (1675)", [
        w(302, 1675, "Janiś [lub Janik?]", "Powód", "Dylacja z S. Żabą")
    ]),
    ("Wojciech", "Szafrański", "[Szafraniec?]", "Kraśnik", "Współpowód przeciw Sebastianowi Żabie (1675)", [
        w(302, 1675, "Albertus Szafrański [lub Szafraniec?]", "Powód", "Dylacja z S. Żabą")
    ]),
    ("Sebastian", "Żaba", "[Dąbek?]", "Kraśnik", "Pozwany przez Janisia i Wojciecha Szafrańskiego (1675)", [
        w(302, 1675, "Sebastianus Żaba [lub Dąbek?]", "Pozwany", "Dylacja do św. Katarzyny")
    ]),
    ("Sebastian", "Jajczyk", "", "Zarzecze (Kraśnik)", "Brat Bonawentury, cedujący prawo po ojcu Kaspru Bractwu Różańcowemu (1675)", [
        w(302, 1675, "Sebastianus Jajczyk", "Cedujący", "Cesja praw na Bractwo Różańcowe")
    ]),
    ("Bonawentura", "Jajczyk", "[Bona?]", "Zarzecze (Kraśnik)", "Brat Sebastiana, cedujący prawo po ojcu Kaspru Bractwu Różańcowemu (1675)", [
        w(302, 1675, "Bona [lub Bonawentura?] Jajczyk", "Cedujący", "Cesja praw na Bractwo Różańcowe")
    ]),
    ("Kasper", "Jajczyk", "", "Zarzecze (Kraśnik)", "Zmarły ojciec Sebastiana i Bonawentury Jajczyków (przed 1675)", [
        w(302, 1675, "Gaspar Jajczyk", "Zmarły ojciec", "Spadek po ojcu")
    ]),
    ("Jan", "Kozioł", "", "Zarzecze (Kraśnik)", "Sąsiad gruntu po Rodzonku na przedmieściu Zarzeczu (1675)", [
        w(302, 1675, "Jan Kozioł", "Sąsiad posesji", "Miedza na Zarzeczu")
    ]),
    ("Marcin", "Starybrat", "", "Zarzecze (Kraśnik)", "Sąsiad gruntu na Zarzeczu i pozwany o zaoranie ogrodu (1673–1675)", [
        w(302, 1675, "Marcin Stary Brat", "Sąsiad posesji", "Miedza na Zarzeczu"),
        w(315, 1673, "Martinus Starybrat", "Pozwany", "Zaoranie ogrodu Dabkowskiego")
    ]),
    ("Kopel", "Żyd", "", "Kraśnik", "Wierzyciel ławnika Jana Grymuzy na 2 złp według cyrografu (1675)", [
        w(303, 1675, "Kopel Judeus Crasnicen.", "Powód", "2 złp długu wg cyrografu")
    ]),
    ("Jan", "Grymuza", "", "Kraśnik", "Ławnik kraśnicki, dłużnik Żyda Kopla na 2 złp (1675)", [
        w(303, 1675, "Joannes Grymuza Scab. Crasn.", "Ławnik (pozwany)", "2 złp długu")
    ]),
    ("Tomasz", "Jajczyk", "", "Piaski / Kraśnik", "Powód przeciw stolarzowi Majerowskiemu i opiekun dzieci W. Sówki (1675)", [
        w(303, 1675, "Thomas Jajczyk", "Powód", "Szkoda w ogrodzie (5 grzywien)"),
        w(307, 1675, "Thomas Jajczyk", "Opiekun małoletnich", "Sprzedaż roli na Piaskach za 200 złp")
    ]),
    ("Majerowski", "(stolarz)", "", "Kraśnik", "Stolarz skazany z Kilianem i Staszkiem na 5 grzywien za szkodę w ogrodzie Jajczyka (1675)", [
        w(303, 1675, "Majerowski Stolarz", "Stolarz (pozwany)", "Szkoda w ogrodzie (5 grzywien)")
    ]),
    ("Kilian", "(nieznany z nazwiska)", "", "Kraśnik", "Współpozwany z Majerowskim Stolarzem o szkodę w ogrodzie (1675)", [
        w(303, 1675, "Kilian", "Pozwany", "Szkoda w ogrodzie")
    ]),
    ("Staszek", "(nieznany z nazwiska)", "", "Kraśnik", "Współpozwany z Majerowskim Stolarzem o szkodę w ogrodzie (1675)", [
        w(303, 1675, "Staszek", "Pozwany", "Szkoda w ogrodzie")
    ]),
    ("Ubald", "Janaszkowicz", "", "Kraśnik", "Wójt i sędzia ordynaryjny, przewodniczący Wielkiego Sądu Gajonego (1675)", [
        w(305, 1675, "Ubaldus Janaszkowic Advocatus et Judex", "Wójt / Sędzia", "Judicium magnum Bannitum"),
        w(307, 1675, "Ubald Janaszkowicz Wójt", "Wójt", "Sprzedaż roli na Piaskach")
    ]),
    ("Jan", "Wiącek", "", "Zarzecze (Kraśnik)", "Przedmieszczanin sprzedający z żoną Anną ćwierć roli na Zarzeczu za 45 złp (1675)", [
        w(305, 1675, "Joannes Wiącek Ante Oppid.", "Sprzedający", "Ćwierć roli na Zarzeczu za 45 złp"),
        w(306, 1675, "Jan Wiącek", "Sprzedający", "Intromisja i litkup")
    ]),
    ("Anna", "Wiąckowa", "", "Zarzecze (Kraśnik)", "Żona Jana Wiącka, współsprzedająca ćwierć roli na Zarzeczu (1675)", [
        w(305, 1675, "Anna Małżonka Wiącka", "Współsprzedająca", "Ćwierć roli na Zarzeczu")
    ]),
    ("Marcin", "Rymarczyk", "", "Zarzecze (Kraśnik)", "Nabywca ćwierci roli na Zarzeczu od Jana Wiącka za 45 złp (1675)", [
        w(305, 1675, "Martinus Rymarczyk Ante Oppid.", "Kupujący", "Ćwierć roli na Zarzeczu za 45 złp"),
        w(306, 1675, "Marcin Rymarczyk", "Kupujący", "30 złp gotówką")
    ]),
    ("Tomasz", "Grudnik", "", "Zarzecze (Kraśnik)", "Zmarły właściciel sąsiedniej ćwierci roli na Zarzeczu (przed 1675)", [
        w(305, 1675, "Tomasz Grudnik", "Zmarły sąsiad", "Miedza na Zarzeczu")
    ]),
    ("Zajączkowska", "(nieznana z imienia)", "", "Zarzecze (Kraśnik)", "Właścicielka sąsiedniej ćwierci roli na Zarzeczu (1675)", [
        w(305, 1675, "Zajączkowska", "Sąsiadka posesji", "Miedza na Zarzeczu"),
        w(306, 1675, "Zajączkowska", "Sąsiadka posesji", "Rola Browarowska")
    ]),
    ("Jan", "Jasiewicz", "[Jasiewic?]", "Zarzecze (Kraśnik)", "Przedmieszczanin kwitujący Sebastiana Dubaja z 70 złp za rolę Browarowską (1675)", [
        w(306, 1675, "Joannes Jasiewicz [lub Jasiewic?]", "Kwitujący", "70 złp za rolę Browarowską"),
        w(307, 1675, "Jan Jasiewicz", "Kwitujący", "Dokończenie kwitacji")
    ]),
    ("Sebastian", "Dubaj", "", "Zarzecze (Kraśnik)", "Nabywca roli Browarowskiej na Zarzeczu za 70 złp (1675)", [
        w(306, 1675, "Sobestian Dubay", "Kupujący", "70 złp za rolę Browarowską"),
        w(307, 1675, "Sebastian Dubaj", "Kupujący", "Dokończenie kwitacji")
    ]),
    ("Sobocińska", "(nieznana z imienia)", "", "Zarzecze (Kraśnik)", "Sąsiadka roli Browarowskiej na Zarzeczu (1675)", [
        w(306, 1675, "Sobocińska", "Sąsiadka posesji", "Rola Browarowska")
    ]),
    ("Wawrzyniec", "Sośka", "", "Piaski (Kraśnik)", "Opiekun małoletnich dzieci Wojciecha Sówki sprzedający rolę na Piaskach (1675)", [
        w(307, 1675, "Laurentius Sośka", "Opiekun małoletnich", "Sprzedaż roli na Piaskach za 200 złp")
    ]),
    ("Wojciech", "Sówka", "Sośka", "Piaski (Kraśnik)", "Zmarły ojciec Pawła, Agnieszki i Maryny, właściciel 1,5 ćwierci roli na Piaskach (przed 1675)", [
        w(307, 1675, "Albertus Sośka [Sówka]", "Zmarły ojciec", "1,5 ćwierci roli na Piaskach")
    ]),
    ("Paweł", "Sówka", "", "Piaski (Kraśnik)", "Małoletni syn Wojciecha Sówki obecny przy sprzedaży roli na Piaskach (1675)", [
        w(307, 1675, "Paweł syn młodszy Sówki", "Spadkobierca małoletni", "Sprzedaż roli za 200 złp")
    ]),
    ("Agnieszka", "Sówczanka", "", "Piaski (Kraśnik)", "Córka Wojciecha Sówki obecna przy sprzedaży roli na Piaskach (1675)", [
        w(307, 1675, "Agnieszka córka Sówki", "Spadkobierczyni małoletnia", "Sprzedaż roli za 200 złp")
    ]),
    ("Maryna", "Sówczanka", "", "Piaski (Kraśnik)", "Córka Wojciecha Sówki obecna przy sprzedaży roli na Piaskach (1675)", [
        w(307, 1675, "Maryna córka Sówki", "Spadkobierczyni małoletnia", "Sprzedaż roli za 200 złp")
    ]),
    ("Jan", "Smoszek", "[Smoszek?]", "Piaski (Kraśnik)", "Nabywca 1,5 ćwierci roli na Piaskach za 200 złp (1675)", [
        w(307, 1675, "Joannes Smoszek", "Kupujący", "1,5 ćwierci roli na Piaskach za 200 złp")
    ]),
    ("Jan", "Kłopotek", "", "Kraśnik", "Poszkodowany i powód przeciw Jakubowi Lisowi o podrapanie twarzy (1678)", [
        w(308, 1678, "Joannes Kłopotek", "Powód", "Pobicie przez Jakuba Lisa (3 złp)")
    ]),
    ("Zofia", "Wrońska", "[Wróblewska?]", "Kraśnik", "Świadek na rzecz Jana Kłopotka przeciw Jakubowi Lisowi (1678)", [
        w(308, 1678, "Zofia Wrońska [lub Wróblewska?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Jakub", "Lis", "", "Kraśnik", "Skazany na grzywnę na szpital i 3 złp za podrapanie Jana Kłopotka (1678)", [
        w(308, 1678, "Jacobus Lis", "Skazany", "Kara na szpital i 3 złp")
    ]),
    ("Augustyn", "Domański", "", "Kraśnik", "Promotor Bractwa Różańcowego dochodzący 5 złp wyderkafu (1678)", [
        w(308, 1678, "Pater Augustinus Domański Promot. Rosarii", "Promotor Bractwa", "5 złp wyderkafu")
    ]),
    ("Wawrzyniec", "Piotrowski", "", "Kraśnik", "Współpozwany z Janem Kołodziejem o 5 złp wyderkafu Bractwa (1678)", [
        w(308, 1678, "Laurentius Piotrowski", "Pozwany", "5 złp wyderkafu")
    ]),
    ("Jan", "Kołodziej", "", "Kraśnik", "Współpozwany o 5 złp wyderkafu Bractwa Różańcowego (1678)", [
        w(308, 1678, "Joannes Kołodziej", "Pozwany", "5 złp wyderkafu")
    ]),
    ("Stefan", "Zamoyski", "", "Kraśnik / Zamość", "Kasztelan halicki, dziedzic Kraśnika wydający edykt o rzeczach z pożaru (1678)", [
        w(309, 1678, "Stephan z Zamościa Kasztelan Halicki", "Dziedzic miasta", "Edykt o rzeczach z ognia")
    ]),
    ("Marcin", "Duży", "[Dużyk?]", "Kraśnik", "Pozwany przez Jana Chudzika w sporze o wychowanie chłopca i chałupę (1678)", [
        w(309, 1678, "Martinus Duży [lub Dużyk?]", "Pozwany", "18 złp (6 lat po 3 złp)")
    ]),
    ("Krzysztof", "Pryszbak", "", "Kraśnik", "Świadek w sprawie Marcina Dużego i Jana Chudzika (1678)", [
        w(309, 1678, "Krzysztof Pryszbak", "Świadek", "Ugoda o wychowanie chłopca")
    ]),
    ("Jan", "Chudzik", "", "Kraśnik", "Powód przeciw Marcinowi Dużemu o zapłatę za wychowanie chłopca (1678)", [
        w(309, 1678, "Joannes Chudzik", "Powód", "Spór o wychowanie chłopca")
    ]),
    ("Piotr", "Kołodziej", "", "Kraśnik", "Powód przeciw Żydowi Markowi Chai o garniec i przeciw M. Staremu Bratowi (1673–1678)", [
        w(309, 1678, "Petrus Kołodziej", "Powód", "Spór o garniec"),
        w(315, 1673, "Petrus Kołodziej", "Powód", "Zaoranie ogrodu Dabkowskiego")
    ]),
    ("Marek", "Chaim Żyd", "", "Kraśnik", "Pozwany przez Piotra Kołodzieja w sprawie o garniec (1678)", [
        w(309, 1678, "Marek Chaia Judeus", "Pozwany", "Spór o garniec")
    ]),
    ("Maciej", "Łopat", "[Kłopot?]", "Urzędów", "Mieszczanin urzędowski protestujący przeciw braciom Pawełkom (1678)", [
        w(310, 1678, "Mathiasz Łopat [lub Kłopot?] Civis Urzędowiensis", "Protestujący", "Pobicie przez Pawełków")
    ]),
    ("Franciszek", "Wanatowicz", "[Wacławowicz?]", "Urzędów", "Mieszczanin urzędowski raniony w głowę przez braci Pawełków (1678)", [
        w(310, 1678, "Franciscus Wanatowicz [lub Wacławowicz?] Civis Urzędowiensis", "Poszkodowany", "Rana głowy")
    ]),
    ("Kazimierz", "Pawełek", "", "Kraśnik", "Oskarżony o pobicie mieszczan urzędowskich Łopata i Wanatowicza (1678)", [
        w(310, 1678, "Casimirus Pawelek", "Pozwany", "Protestacja mieszczan z Urzędowa")
    ]),
    ("Stanisław", "Pawełek", "", "Kraśnik", "Współoskarżony o pobicie mieszczan urzędowskich (1678)", [
        w(310, 1678, "Stanislaus Pawelek", "Pozwany", "Protestacja mieszczan z Urzędowa")
    ]),
    ("Maciej", "Mańkiewicz", "[Majkiewicz?]", "Kraśnik", "Powód przeciw Stanisławowi Gryniewiczowi o zasługę parobka (1678)", [
        w(310, 1678, "Mathias Mańkiewicz [lub Majkiewicz?]", "Powód", "Roczna zasługa parobka")
    ]),
    ("Stanisław", "Gryniewicz", "", "Kraśnik", "Zobowiązany do zapłaty rocznej zasługi parobka Maciejowi Mańkiewiczowi (1678)", [
        w(310, 1678, "Stanislaus Gryniewicz", "Pozwany", "Roczna zasługa parobka")
    ]),
    ("Wawrzyniec", "Zychowicz", "", "Kraśnik", "Protestujący przeciw Wojciechowi Oleśkiemu i kontumax (1678)", [
        w(310, 1678, "Laurentius Zychowicz", "Protestujący", "Obdukcja ran"),
        w(311, 1678, "Laurentius Zychowicz", "Kontumax", "Niestawiennictwo")
    ]),
    ("Wojciech", "Oleśki", "", "Kraśnik", "Pozwany przez Wawrzyńca Zychowicza o pobicie (1678)", [
        w(310, 1678, "Albertus Oleśki", "Pozwany", "Protestacja W. Zychowicza"),
        w(311, 1678, "Albertus Oleśki", "Powód", "Kontumacja Zychowicza")
    ]),
    ("Jan", "Chobelewski", "", "Kraśnik", "Ławnik kraśnicki dokonujący obdukcji ran Zychowicza (1678)", [
        w(310, 1678, "Jan Chobelewski Ławnik", "Ławnik (obducent)", "Obdukcja ran")
    ]),
    ("Sebastian", "Bałuszowic", "", "Kraśnik", "Ławnik kraśnicki dokonujący obdukcji ran i wizji szkód Mazurowskiego (1678)", [
        w(310, 1678, "Sebastian Bałuszowic Ławnik", "Ławnik (obducent)", "Obdukcja ran"),
        w(311, 1678, "Sebastian Bałuszowic Ławnik", "Ławnik (wizja)", "Szkody na polu Mazurowskiego")
    ]),
    ("Bobownicki", "(nieznany z imienia)", "", "Kraśnik", "Wnoszący sprawę przeciw Tarchalskiemu o kradzież w gospodzie (1678)", [
        w(311, 1678, "Bobownicki", "Powód", "Kradzież w gospodzie")
    ]),
    ("Tarchalski", "(nieznany z imienia)", "", "Kraśnik", "Strona w sprawie kradzieży w gospodzie, odesłana do podstarościego (1678)", [
        w(311, 1678, "Tarchalski", "Pozwany", "Odesłanie do podstarościego")
    ]),
    ("Jakub", "Sosnowski", "", "Kraśnik", "Sługa przysięgły kraśnicki składający relację z pozwania Zychowicza (1678)", [
        w(311, 1678, "Jakub Sosnowski sługa przysięgły", "Sługa sądowy", "Relacja z pozwania")
    ]),
    ("Stanisław", "Mazurowski", "", "Kraśnik", "Poszkodowany na polu przez bydło i konie (1678)", [
        w(311, 1678, "Stanislaus Mazurowski", "Poszkodowany", "Wizja szkód na polu")
    ]),
    ("Tomasz", "Pański", "Paźkiewicz", "Kraśnik", "Ławnik kraśnicki, świadek wójtowski i pozwany przez P. Różyńskiego (1673–1678)", [
        w(311, 1678, "Tomasz Paźkiewicz Ławnik", "Ławnik (wizja)", "Wizja szkód Mazurowskiego"),
        w(316, 1673, "Thomas Paźkiewicz", "Pozwany", "Spór z P. Różyńskim o obelgi")
    ]),
    ("Moszko", "Żyd", "", "Kraśnik", "Wierzyciel Wawrzyńca Zająca na 100 złp i rozliczający dług po Błażeju Kołodzieju (1673)", [
        w(312, 1673, "Moszko Judeus", "Powód (wierzyciel)", "100 złp na budynek i 36 złp"),
        w(313, 1673, "Moszko Judeus", "Wierzyciel / Pozwany", "Asekuracja na winnicy i ugoda z Kołodziejami"),
        w(314, 1673, "Moszko Judeus", "Strona", "Rozrachunek z Kołodziejami")
    ]),
    ("Wawrzyniec", "Zając", "Mietzisku?, Mieczysku?", "Kraśnik", "Mieszczanin uznający 100 złp długu u Żyda Moszka i zabezpieczający go na winnicy na Mieczysku (1673)", [
        w(312, 1673, "Laurentius Zając", "Dłużnik", "100 złp długu na budynek"),
        w(313, 1673, "Wawrzyniec Zając", "Dłużnik", "Asekuracja na domu i winnicy na Mietzisku [Mieczysku?]")
    ]),
    ("Błażej", "Kołodziej", "", "Kraśnik", "Zmarły mieszczanin, którego opiekunowie rozliczyli 36 złp długu z Żydem Moszkiem (przed 1673)", [
        w(313, 1673, "Blasius Kołodziej", "Zmarły", "36 złp długu i tarcica"),
        w(314, 1673, "Błażej Kołodziej", "Zmarły", "Rozrachunek przy inwentarzu")
    ]),
    ("Macab", "(nieznany z imienia)", "[Macala?]", "Kraśnik", "Ojczym Wojciecha Dudka skazany na klatkę na Piaskach za niestawienie pasierba (1673)", [
        w(314, 1673, "Macab [lub Macala?]", "Skazany", "Klatka na Piaskach")
    ]),
    ("Wojciech", "Dudek", "", "Kraśnik", "Pasierb Macaba [Macali?] w sprawie Bractwa Różańcowego (1673)", [
        w(314, 1673, "Wojciech Dudek pasierb", "Wzmiankowany", "Sprawa Bractwa Różańcowego")
    ]),
    ("Tomasz", "Jaszek", "", "Kraśnik", "Powód przeciw Tomaszowi Tardzikowi o pobicie w domu (1673)", [
        w(314, 1673, "Thomas Jaszek", "Powód", "Wyrok o pobicie")
    ]),
    ("Tomasz", "Tardzik", "[Twardzik?]", "Kraśnik", "Skazany na siedzenie i przeprosiny za pobicie Tomasza Jaszka (1673)", [
        w(314, 1673, "Thomas Tardzik [lub Twardzik?]", "Skazany", "Pobicie w domu Jaszka")
    ]),
    ("Dabkowski", "(nieznany z imienia)", "[Dankowski?]", "Kraśnik", "Właściciel ogrodu zaoranego przez Marcina Starego Brata (1673)", [
        w(315, 1673, "Dabkowski [lub Dankowski?]", "Właściciel ogrodu", "Zaoranie ogrodu")
    ]),
    ("Jan", "Tardzik", "[Twardzik?]", "Kraśnik", "Powód przeciw Łukaszowi o dług oraz przeciw Jakubowi Ziółkowi o 3 ćwierci żyta (1673)", [
        w(315, 1673, "Joannes Tardzik", "Powód", "Spór o dług"),
        w(322, 1673, "Joannes Tardzik", "Powód", "3 ćwierci żyta od J. Ziółka")
    ]),
    ("Katarzyna", "Piotrowczykowa", "", "Kraśnik", "Wdowa pozwana przez Bractwo Różańcowe o grunt po Rodzonku (1673)", [
        w(315, 1673, "Catharina Piotrowczykowa Vidua", "Pozwana (wdowa)", "Grunt po Rodzonku")
    ]),
    ("Rodzonek", "(nieznany z imienia)", "", "Kraśnik", "Zmarły mieszczanin, którego ogród został zapisany Bractwu Różańcowemu (przed 1673)", [
        w(315, 1673, "Rodzonek", "Zmarły", "Grunt dla Bractwa"),
        w(316, 1673, "Rodzonek", "Zmarły", "Ogród dla Bractwa"),
        w(318, 1673, "Rodzonek", "Zmarły", "Zapis ogrodu przed 6 laty"),
        w(319, 1673, "Rodzonek", "Zmarły", "Dekret dla Bractwa")
    ]),
    ("Benedykt", "Nowak", "", "Kraśnik", "Cenzor miejski protestujący przeciw rajcy Stanisławowi Nawrockiemu (1673)", [
        w(315, 1673, "Benedictus Nowak Censor", "Cenzor (protestujący)", "Przeciw S. Nawrockiemu")
    ]),
    ("Stanisław", "Nawrocki", "", "Kraśnik", "Rajca kraśnicki pozwany w protestacji cenzora Benedykta Nowaka (1673)", [
        w(315, 1673, "Stanislaus Nawrocki Consul", "Rajca (pozwany)", "Protestacja cenzora Nowaka")
    ]),
    ("Paweł", "Różyński", "Rozyński", "Kraśnik", "Powód z żoną przeciw Tomaszowi Paźkiewiczowi o obelgi (1673)", [
        w(316, 1673, "Paulus Rozyński", "Powód", "Spór o obelgi z T. Paźkiewiczem"),
        w(317, 1673, "Paulus Rozyński", "Powód (dublet)", "Dublet fol. 159r")
    ]),
    ("Paweł", "Sukiennik", "", "Kraśnik", "Świadek na rzecz Pawła Różyńskiego przeciw Tomaszowi Paźkiewiczowi (1673)", [
        w(316, 1673, "Paweł Sukiennik", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Agnieszka", "Piotrowska", "", "Kraśnik", "Wdowa po Adamie Piotrowskim pozwana przez Bractwo Różańcowe o ogród (1673)", [
        w(316, 1673, "Agnes olim Adami Piotrowski Vidua", "Pozwana (wdowa)", "Ogród po Rodzonku"),
        w(318, 1673, "Agnieszka Piotrowska", "Pozwana", "Zeznania świadków"),
        w(319, 1673, "Agnieszka Piotrowska", "Pozwana", "Dekret przysądzający ogród Bractwu")
    ]),
    ("Stanisław", "Maciejowski", "", "Kraśnik", "Współpozwany z wdową Agnieszką Piotrowską w sprawie Bractwa Różańcowego (1673)", [
        w(316, 1673, "Stanislaus Maciejowski", "Pozwany", "Ogród po Rodzonku")
    ]),
    ("Agnieszka", "Stadniczka", "", "Kraśnik", "Świadek na rzecz Bractwa Różańcowego w sprawie ogrodu po Rodzonku (1673)", [
        w(318, 1673, "Agnieszka Stadniczka", "Świadek", "Zeznanie o zapisie testamentowym")
    ]),
    ("Sebastian", "Piotrowski", "Adam Piotrowski", "Kraśnik", "Zmarły mąż Agnieszki Piotrowskiej wspomniany w zeznaniu Stadniczki (przed 1673)", [
        w(318, 1673, "Sebastian [Adam] Piotrowski", "Zmarły mąż", "Ogród po Rodzonku")
    ]),
    ("Maciej", "Biernatek", "", "Kraśnik", "Świadek na rzecz Bractwa Różańcowego w sprawie ogrodu po Rodzonku (1673)", [
        w(318, 1673, "Mathiasz Biernatek", "Świadek", "Zeznanie o zapisie Rodzonka")
    ]),
    ("Krzysztof", "Biernatek", "[Grzegorz?]", "Kraśnik", "Ojciec Macieja Biernatka wspomniany w zeznaniu (przed 1673)", [
        w(318, 1673, "Krzysztof [lub Grzegorz?] Biernatek", "Ojciec świadka", "Wiadomość o zapisie Rodzonka")
    ]),
    ("Maciej", "Kempka", "Kępka", "Kraśnik", "Powód przeciw S. Miazce (2 złp), Sz. Więckowiczowi (20 złp) i A. Pyzikowi o stodołę (1673)", [
        w(319, 1673, "Mathias Kempka", "Powód", "2 złp długu Miazki"),
        w(324, 1673, "Mathias Kępka", "Powód", "20 złp Więckowicza i stodoła Pyzika")
    ]),
    ("Stanisław", "Miazko", "[Miaszko?]", "Kraśnik", "Dłużnik Macieja Kępki na 2 złp (1673)", [
        w(319, 1673, "Stanislaus Miazko [lub Miaszko?]", "Dłużnik", "2 złp dla M. Kępki")
    ]),
    ("Skrzypek", "(nieznany z imienia)", "", "Kraśnik", "Skazany w niestannem na areszt i sekwestr za niezapłacenie za spalenie domu (1673)", [
        w(319, 1673, "Skrzypek", "Skazany", "Odszkodowanie za spalenie domu")
    ]),
    ("Maziarzyk", "(nieznany z imienia)", "[Maziarczyk?]", "Kraśnik", "Powód dochodzący odszkodowania za spalenie domu od Skrzypka (1673)", [
        w(319, 1673, "Maziarzyk [lub Maziarczyk?]", "Powód", "Spalenie domu")
    ]),
    ("Wojciech", "Kominek", "", "Kraśnik", "Poszkodowany w bójce na cmentarzu w Rzeczycy z Kuśnierczykiem i Kantorem (1673)", [
        w(320, 1673, "Albertus Kominek", "Powód", "Bójka na cmentarzu w Rzeczycy")
    ]),
    ("Zofia", "Kozajowa", "", "Kraśnik", "Żona Wojciecha Kozaja, świadek bójki na cmentarzu w Rzeczycy (1673)", [
        w(320, 1673, "Zophia Wojciecha Kozaja Małżonka", "Świadek", "Opis bójki w Rzeczycy")
    ]),
    ("Wojciech", "Kozaj", "", "Kraśnik", "Mąż Zofii, rozganiający napastników w Rzeczycy (1673)", [
        w(320, 1673, "Wojciech Kozaj", "Uczestnik zajścia", "Rozpędzenie bójki w Rzeczycy")
    ]),
    ("Kuśnierczyk", "(nieznany z imienia)", "", "Kraśnik / Rzeczyca", "Uczestnik bójki z Wojciechem Kominkiem na cmentarzu w Rzeczycy (1673)", [
        w(320, 1673, "Kuśnierczyk", "Napastnik", "Bójka na cmentarzu")
    ]),
    ("Kantor", "(nieznany z imienia)", "", "Rzeczyca", "Uczestnik bójki z Wojciechem Kominkiem na cmentarzu w Rzeczycy (1673)", [
        w(320, 1673, "Kantor", "Napastnik", "Bójka na cmentarzu")
    ]),
    ("Sebastian", "Konieczny", "[Kominek?]", "Kraśnik", "Świadek zeznający o długu pół złotego u Jana Szynkarza (1673)", [
        w(320, 1673, "Sebastianus Konieczny [lub Kominek?]", "Świadek", "Zeznanie pod przysięgą")
    ]),
    ("Jan", "Szynkarz", "", "Rzeczyca / Kraśnik", "Szynkarz wzmiankowany w zeznaniu Sebastiana Koniecznego (1673)", [
        w(320, 1673, "Jan Szynkarz", "Wzmiankowany", "Dług 0,5 złp")
    ]),
    ("Andrzej", "Pieniążek", "", "Kraśnik", "Uczestnik sporów z Piotrem Dzierukiem (najście z siekierą) i Żydem Izraelem o rolę (1673)", [
        w(321, 1673, "Andreas Pieniążek", "Powód", "Spór z Dzierukiem"),
        w(322, 1673, "Andreas Pieniążek", "Pozwany", "Spór z Żydem Izraelem o rolę")
    ]),
    ("Piotr", "Dzieruk", "[Dziubek?]", "Kraśnik", "Pozwany przez Andrzeja Pieniążka, oskarżający go wzajemnie o wyrąbanie drzwi siekierą (1673)", [
        w(321, 1673, "Petrus Dzieruk [lub Dziubek?]", "Pozwany", "Najście z siekierą")
    ]),
    ("Wojciech", "Łysko", "[Łyżko?]", "Kraśnik", "Powód przeciw Melchiorowi Szypale winiarzowi i Walentemu Sączkowi (1673)", [
        w(321, 1673, "Albertus Łysko [lub Łyżko?]", "Powód", "Sprawa z winiarzem Szypałą")
    ]),
    ("Melchior", "Szypała", "", "Kraśnik", "Winiarz pozwany przez Wojciecha Łyskę (1673)", [
        w(321, 1673, "Melchior Szypała Winiarz", "Winiarz (pozwany)", "Sprawa W. Łyski")
    ]),
    ("Walenty", "Sączek", "[Sęczek?]", "Kraśnik", "Współpozwany z Melchiorem Szypałą przez Wojciecha Łyskę (1673)", [
        w(321, 1673, "Valentinus Sączek [lub Sęczek?]", "Pozwany", "Sprawa W. Łyski")
    ]),
    ("Izrael", "Żyd", "", "Kraśnik", "Powód przeciw Andrzejowi Pieniążkowi o niewydanie roli albo zadatku (1673)", [
        w(322, 1673, "Jsrael [Izrael] Judeus", "Powód", "Spór o rolę i zadatek")
    ]),
    ("Jakub", "Ziółek", "[Ziółko?]", "Kraśnik", "Zobowiązany ugodowo do oddania 3 ćwierci żyta Janowi Tardzikowi (1673)", [
        w(322, 1673, "Jacobus Ziółek [lub Ziółko?]", "Pozwany", "3 ćwierci żyta")
    ]),
    ("Maciej", "Harnaczak", "[Harnaszak?]", "Kraśnik", "Kontumax z instancji Szymona Kosińskiego (1673)", [
        w(322, 1673, "Mathias Harnaczak [lub Harnaszak?]", "Kontumax", "Niestawiennictwo")
    ]),
    ("Szymon", "Kosiński", "", "Kraśnik", "Powód przeciw Maciejowi Harnaczakowi (1673)", [
        w(322, 1673, "Simon Kosiński", "Powód", "Kontumacja Harnaczaka")
    ]),
    ("Mosko", "Chaia Żyd", "", "Kraśnik", "Kontumax z instancji Wojciecha Ziębłowicza (1673)", [
        w(322, 1673, "Mosko Chaia Judeus", "Kontumax", "Spór z W. Ziębłowiczem")
    ]),
    ("Wojciech", "Ziębłowicz", "[Ziębłowic?]", "Kraśnik", "Powód przeciw Żydowi Moskowi Chai (1673)", [
        w(322, 1673, "Albertus Ziębłowicz [lub Ziębłowic?]", "Powód", "Kontumacja Moska Chai")
    ]),
    ("Jakub", "Smoczanowski", "", "Kraśnik", "Mieszczanin wypłacający z żoną Zofią 20 złp zapisu Kaspra Rodzonka Konwentowi (1673)", [
        w(323, 1673, "Jacobus Smoczanowski", "Płacący legat", "Kwitacja na 20 złp")
    ]),
    ("Zofia", "Smoczanowska", "", "Kraśnik", "Żona Jakuba Smoczanowskiego, siostra wdowy Wolakowej (1673)", [
        w(323, 1673, "Zofia Smoczanowska", "Współpłacąca legat", "20 złp dla Konwentu")
    ]),
    ("Jan", "Marcinkowski", "[Marankowski?]", "Kraśnik", "Kanonik regularny Konwentu Kraśnickiego kwitujący 20 złp (1673)", [
        w(323, 1673, "Joannes Marcinkowski [lub Marankowski?] Can. Reg.", "Kanonik regularny", "Kwitacja 20 złp")
    ]),
    ("Ignacy", "Marcinkowski", "[Marankowski?]", "Kraśnik", "Kanonik regularny Konwentu Kraśnickiego kwitujący 20 złp (1673)", [
        w(323, 1673, "Ignatius Marcinkowski [lub Marankowski?] Can. Reg.", "Kanonik regularny", "Kwitacja 20 złp")
    ]),
    ("Kasper", "Rodzonek", "", "Kraśnik", "Zmarły mieszczanin zapisujący 20 złp Kościołowi Kraśnickiemu (przed 1673)", [
        w(323, 1673, "Kasper Rodzonek", "Zmarły (testator)", "20 złp dla Kościoła")
    ]),
    ("Zofia", "Wolakowa", "", "Kraśnik", "Wdowa, siostra Zofii Smoczanowskiej i powódka przeciw Wawrzyńcowi Dudkowi (1673)", [
        w(323, 1673, "Wolakowa Vidua", "Siostra Z. Smoczanowskiej", "Kwitacja 20 złp"),
        w(324, 1673, "Zophia Wolakowa", "Powódka", "Spór z W. Dudkiem o pobicie")
    ]),
    ("Szymon", "Więckowicz", "", "Kraśnik", "Zobowiązany do spłaty 20 złp długu Maciejowi Kępce w dwóch ratach (1673)", [
        w(324, 1673, "Simon Więckowicz [lub Więckowski?]", "Dłużnik", "20 złp długu")
    ]),
    ("Adam", "Pyzik", "[Pysik?]", "Kraśnik", "Pozwany przez Macieja Kępkę w sprawie podziału gruntu i stodoły po Kępińskim (1673)", [
        w(324, 1673, "Adamus Pyzik [lub Pysik?]", "Pozwany", "Grunt i stodoła po Kępińskim")
    ]),
    ("Wawrzyniec", "Dudek", "", "Kraśnik", "Pozwany przez Zofię Wolakową o pobicie (1673)", [
        w(324, 1673, "Laurentius Dudek", "Pozwany", "Dylacja o pobicie")
    ]),
    ("Wawrzyniec", "Ziółek", "[Łyczek?]", "Kraśnik", "Przedmieszczanin w sporze sukcesyjnym z Janem Kondupkiem (1673)", [
        w(325, 1673, "Wawrzyniec Ziółek [lub Łyczek?]", "Powód", "Spór o sukcesję")
    ]),
    ("Jan", "Kondupek", "[Kondulik?]", "Kraśnik", "Pozwany przez Wawrzyńca Ziółka w sporze o sukcesję (1673)", [
        w(325, 1673, "Jan Kondupek [lub Kondulik?]", "Pozwany", "Dylacja")
    ]),
    ("Lewko", "Baran Żyd", "", "Kraśnik", "Obywatel kraśnicki protestujący przeciw Zaborskiemu z Urzędowa o frymark konia (1673)", [
        w(325, 1673, "Lewko Baran Judeus", "Protestujący", "Frymark konia i 9 złp dopłaty")
    ]),
    ("Jędrzej", "Zaborski", "", "Urzędów", "Mieszczanin z Urzędowa pozwany przez Żyda Lewka Barana o zerwanie frymarku konia (1673)", [
        w(325, 1673, "Zaborski z Urzędowa", "Pozwany", "Frymark konia (9 złp i litkup)")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, rec in enumerate(gen_data, start=1):
    rec["lp"] = idx

with open("gen_data_j23_part13.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j23_part13.json ({len(gen_data)} unikalnych profili) oraz zaktualizowano CSV.")
