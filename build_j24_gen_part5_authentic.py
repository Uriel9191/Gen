import csv
import json

with open("gen_data_j24_part4.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1758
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

def w(skan, rok, zapis, rola, ctx):
    return {"skan": skan, "rok": str(rok), "zapis_oryginalny": zapis, "rola": rola, "kwota_ctx": ctx}

entries = [
    ("Adam", "Posuniak", "", "Kraśnik (Podlesie)", "Mieszczanin zastawiający niwkę na Podlesiu Szymonowi Krzeszowskiemu za 32 złp (1758)", [
        w(101, 1758, "uciwy Adam Posuniak (+)", "Zastawiający", "Zastaw niwki za 32 złp")
    ]),
    ("Szymon", "Krzeszowski", "", "Kraśnik", "Ławnik kraśnicki biorący w zastaw niwkę na Podlesiu i pozywający Węgrzyna (1758–1759)", [
        w(101, 1758, "Sławet. Szymon Krzeszowski Ł. K.", "Kredytor", "Zastaw niwki za 32 złp"),
        w(109, 1759, "Sławet. Szymon Krzeszowski Ławnik", "Powód", "Sprawa przeciw Stanisławowi Węgrzynowi")
    ]),
    ("Sebastyan", "Zdybł", "Zdybeł?", "Kraśnik (Podlesie)", "Młodzian otrzymujący donację 50 złp z ogrodem i kupujący domek na Podlesiu za 130 złp (1758–1759)", [
        w(102, 1758, "uciwy Sebastyan Zdybł młodzian", "Obdarowany / Kupujący", "Donacja 50 złp i intromisja"),
        w(103, 1758, "Sebestyan Zdybł młodzian", "Obdarowany", "Dublet fol. 49r"),
        w(104, 1759, "Sebestyan Zdybł", "Kupujący", "Intromisja w domek za 130 złp")
    ]),
    ("Antoni", "Tokarz", "", "Kraśnik", "Dawny rajca i opiekun młodzianów Bogutów przy donacji 50 złp (1758)", [
        w(102, 1758, "Sławet. Antoni Tokarz dawny rayca (+)", "Opiekun", "Donacja Zdybła na 50 złp"),
        w(103, 1758, "Antoni Tokarz (+)", "Opiekun", "Dublet fol. 49r")
    ]),
    ("Antoni", "Boguta", "", "Kraśnik (Podlesie)", "Młodzian sprzedający domek z ogrodem na Podlesiu wraz z bratem Janem za 130 złp (1758–1759)", [
        w(102, 1758, "Antoni Boguta (+)", "Sprzedający / Darczyńca", "Donacja 50 złp"),
        w(103, 1758, "Antoni Boguta (+)", "Sprzedający", "Dublet fol. 49r"),
        w(104, 1759, "Antoni Boguta", "Sprzedający", "Intromisja za 130 złp")
    ]),
    ("Jan", "Boguta", "", "Kraśnik (Podlesie)", "Brat Antoniego Boguty współsprzedający domek na Podlesiu Sebastyanowi Zdybłowi (1759)", [
        w(104, 1759, "Jan Boguta [brat Antoniego]", "Współsprzedający", "Domek z ogrodem za 130 złp")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt i pisarz kraśnicki (1756–1759)", [
        w(102, 1758, "Michał Ignacy Krzywicki Woyt", "Wójt", "Donacja Zdybła"),
        w(103, 1758, "Michał Ignacy Krzywicki", "Wójt", "Dublet fol. 49r"),
        w(104, 1759, "Sławet. M. I. Krzywicki", "Wójt", "Intromisja Zdybła"),
        w(106, 1758, "Michael Ignacy Krzywicki Woyt mpp.", "Wójt / Poręczyciel", "Asekuracja 100 złp dla Suchodolskiego"),
        w(120, 1756, "Michał Krzywicki", "Towarzysz drogi", "Zeznanie Jana Lubartowskiego")
    ]),
    ("Szymon", "Szankiewicz", "Stankiewicz?, Kańkiewicz?", "Kraśnik", "Burmistrz kraśnicki obecny przy donacji Sebastyana Zdybła (1758)", [
        w(102, 1758, "Szymon Szankiewicz [Kańkiewicz?] Burm.", "Burmistrz", "Donacja Zdybła"),
        w(103, 1758, "Szymon Szankiewicz [Kańkiewicz?]", "Burmistrz", "Dublet fol. 49r")
    ]),
    ("Grzegorz", "Pilinski", "", "Kraśnik", "Prezydent i rajca kraśnicki obecny przy donacji i intromisji Zdybła oraz świadek w sprawie o niwkę (1758–1759)", [
        w(102, 1758, "Grzegorz Pilinski Prezyd.", "Prezydent", "Donacja Zdybła"),
        w(103, 1758, "Grzegorz Pilinski Prezyd.", "Prezydent", "Dublet fol. 49r"),
        w(104, 1759, "Grzegorz Pilinski Prezyd.", "Prezydent", "Intromisja Zdybła"),
        w(111, 1759, "Honoratus Gregorius Piliński Cons. Cras. Proreg.", "Rajca / Świadek", "Interrogatoria Łukasza Krzeszowskiego")
    ]),
    ("Łukasz", "Krzeszowski", "", "Kraśnik", "Burmistrz i rajca kraśnicki przy donacji Zdybła oraz powód w sprawie niwki (1758–1759)", [
        w(102, 1758, "Łukasz Krzeszowski", "Urzędnik", "Donacja Zdybła"),
        w(103, 1758, "Łukasz Krzeszowski", "Urzędnik", "Dublet fol. 49r"),
        w(104, 1759, "Łukasz Krzeszowski Burm.", "Burmistrz", "Intromisja Zdybła"),
        w(111, 1759, "Famatus Lucas Krzeszowski Cons. Cras.", "Rajca / Powód", "Sprawa niwki za 40–50 złp"),
        w(112, 1759, "Łukasz Krzeszowski", "Powód", "Zeznanie Szubartowskiego (2 tynfy)")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Ławnik kraśnicki i świadek w sprawach Zdybła, Krzeszowskiego oraz winiarni (1755–1759)", [
        w(102, 1758, "Jan Szubartowski Ław. Kras.", "Ławnik", "Donacja Zdybła"),
        w(103, 1758, "Jan Szubartowski", "Ławnik", "Dublet fol. 49r"),
        w(104, 1759, "Jan Szubartowski Ław.", "Ławnik", "Intromisja Zdybła"),
        w(112, 1759, "Joannes Szubartowski Scabinus Cras.", "Ławnik / Świadek", "Interrogatoria Krzeszowskiego"),
        w(117, 1755, "Famatus Joannes Szubartowski", "Świadek", "Inkwizycja malarza Józefa")
    ]),
    ("Antoni", "Pilinski", "", "Kraśnik", "Ławnik kraśnicki obecny przy donacji i intromisji Zdybła (1758–1759)", [
        w(102, 1758, "Antoni Pilinski Ław.", "Ławnik", "Donacja Zdybła"),
        w(103, 1758, "Antoni Pilinski", "Ławnik", "Dublet fol. 49r"),
        w(104, 1759, "Antoni Pilinski Ław.", "Ławnik", "Intromisja Zdybła")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Ławnik kraśnicki obecny przy donacji i intromisji Zdybła (1758–1759)", [
        w(102, 1758, "Franc. Barankiewicz Ław.", "Ławnik", "Donacja Zdybła"),
        w(103, 1758, "Franc. Barankiewicz", "Ławnik", "Dublet fol. 49r"),
        w(104, 1759, "Franc. Barankiewicz", "Ławnik", "Intromisja Zdybła")
    ]),
    ("Adam", "Zadka", "Zadet?, Mar...?", "Kraśnik", "Ławnik kraśnicki obecny przy donacji i intromisji Zdybła (1758–1759)", [
        w(102, 1758, "Adam Zadet [Zadka?] Ław. Kras.", "Ławnik", "Donacja Zdybła"),
        w(103, 1758, "Adam Zadet [Zadka?]", "Ławnik", "Dublet fol. 49r"),
        w(104, 1759, "Adam Zadet [Zadka?] Ław. Kras.", "Ławnik", "Intromisja Zdybła")
    ]),
    ("Łukasz", "Macal", "", "Kraśnik (Podlesie)", "Mieszczanin sąsiadujący z domem Bogutów na Podlesiu oraz powód w sprawie przeciw Żydom (1755–1759)", [
        w(104, 1759, "uciwy Łukasz Macalski", "Sąsiad graniczny", "Intromisja Zdybła"),
        w(124, 1755, "Honestus Lucas Macal", "Powód", "Wypchnięcie do sieni przez Żydów")
    ]),
    ("Antoni", "Zdybł", "Zdybeł?", "Kraśnik (Podlesie)", "Mieszczanin sąsiadujący z domkiem na Podlesiu (1759)", [
        w(104, 1759, "uciwy Antoni Zdybł", "Sąsiad graniczny", "Intromisja Sebastyana Zdybła")
    ]),
    ("Wojciech", "Potokowicz", "Potokowicki?", "Kraśnik", "Dawny rajca kraśnicki w sporze z deputatem Marcinem Morelem i Piotrową Potokowiczową (1759)", [
        w(104, 1759, "Woyciech Potokowicz", "Obecny / Strona", "Wpis z fol. 49v"),
        w(108, 1759, "Woyciech Potokowicz Dawny Rayca", "Oskarżony", "Manifestacja Morela o awanturę"),
        w(111, 1759, "Adalbertus Potokowicz", "Pozwany", "Interrogatoria Krzeszowskiego")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Deputat kraśnicki w sporach z Młynarskim, Potokowiczem, wójtem Marszałkowskim i spadkobierca Chmarowiczowej (1756–1759)", [
        w(104, 1759, "Sławet. Marcin Morel Deput. Kras.", "Deputat / Apelujący", "Reces apelacji w sprawie Młynarskiego"),
        w(108, 1759, "Sławet. Marcin Morel Deput. Krasnic.", "Deputat / Manifestujący", "Manifestacja przeciw Potokowiczowi"),
        w(111, 1759, "Sławet. Marcin Morel Deput. Krasnic.", "Pozwany", "Dylacja sprawy"),
        w(119, 1756, "Famatus Martinus Morel", "Powód", "Inkwizycja przeciw wójtowi Marszałkowskiemu"),
        w(120, 1756, "Sław. Marcin Morel", "Powód", "Zeznania Ćwieka i Lubartowskiego"),
        w(121, 1756, "Famatus Martinus Morel", "Powód / Nabywca", "Spadek po Kazimierzu Chmarowiczu"),
        w(122, 1756, "P. Marcin Morel", "Sukcesor", "Wola przedśmiertna Chmarowiczowej"),
        w(125, 1756, "Sław. Marcin Morel", "Sukcesor", "Potwierdzenie posesji Chmarowiczowej")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Mistrz cechu szewskiego w sprawie z Morelem i Brzesławskim (1755–1759)", [
        w(104, 1759, "Kazimierz Młynarski Cech. kunsztu szewskiego", "Strona sprawy", "Reces apelacji Morela"),
        w(124, 1755, "Casimirus Młynarski", "Powód", "Nagłówek przeciw Janowi Brzesławskiemu")
    ]),
    ("Józef", "Sekurczyński", "Sekuczyński?", "Kraśnik", "Mieszczanin manifestujący przeciw Mikołajowi Kauce o napaść u Frankiewicza (1759)", [
        w(105, 1759, "Jozef Sekurczyński [lub Sekuczyński?] miesz. kras.", "Manifestujący", "Napaść i szarpanie za czuprynę")
    ]),
    ("Mikołaj", "Kauka", "Kanka?", "Kraśnik", "Mieszkaniec Kraśnika oskarżony o napaść na Józefa Sekurczyńskiego (1759)", [
        w(105, 1759, "Mikołay Kauka [lub Kanka?]", "Oskarżony", "Manifestacja Sekurczyńskiego")
    ]),
    ("Franciszek", "Frankiewicz", "", "Kraśnik", "Gospodarz domu, w którym doszło do zajścia z udziałem Sekurczyńskiego i Kauki (1759)", [
        w(105, 1759, "uciwy Fran[ciszek] Frankiewicz", "Gospodarz", "Domostwo zajścia")
    ]),
    ("Józef", "Suchodolski", "", "Ziemia Owrucka / Kraśnik", "Wielmożny podstoli owrucki odbierający asekurację na 100 złp w sprawie Łukasza i naprawy strzelby (1758–1759)", [
        w(105, 1759, "W. Jmć Pan Jozef Suchodolski Podstoli Owrucki [?]", "Wierzyciel", "Asekuracja za Łukasza Husarza"),
        w(106, 1758, "W. Jmć Pan Jozef Suchodolski", "Odbierający porękę", "Asekuracja z wadium 100 złp")
    ]),
    ("Łukasz", "Husarz", "", "Kraśnik (okolice)", "Rzemieślnik/aresztant wzięty na porękę za 100 złp wadium wobec Józefa Suchodolskiego (1758–1759)", [
        w(105, 1759, "Łukasz Husarz [?]", "Aresztant", "Reparacja strzelby"),
        w(106, 1758, "Łukasz", "Aresztant na poręce", "Poręka na 100 złp")
    ]),
    ("Stanisław", "Bryszkiewicz", "", "Kraśnik", "Burmistrz kraśnicki podpisujący asekurację dla Suchodolskiego (1758)", [
        w(106, 1758, "Stanisław Bryszkiewicz Bur. mpp.", "Burmistrz / Poręczyciel", "Asekuracja na 100 złp")
    ]),
    ("Andrzej", "Flis", "", "Stróża (wieś)", "Pracowity ze wsi Stróży manifestujący przeciw Matyaszowi Frudze o pobicie córki i synowej (1759)", [
        w(106, 1759, "Pracowity Andrzyiasz [Andrzej] Flis ze wsi Struży", "Manifestujący", "Początek manifestacji"),
        w(107, 1759, "Andrzey Flis ze Stróży", "Manifestujący", "Pobicie córki i synowej"),
        w(108, 1759, "Andrzey Flis", "Manifestujący", "Dokończenie manifestacji")
    ]),
    ("Matyjasz", "Fruga", "Frudze?", "Kraśnik", "Mieszczanin oskarżony przez Andrzeja Flisa oraz pozywający syna Pawła Frugę o pobicie (1759)", [
        w(107, 1759, "uciwy Matyasz Fruga [Frudze?] miesz. kras.", "Oskarżony", "Manifestacja Andrzeja Flisa"),
        w(108, 1759, "Matyasz Fruga", "Oskarżony", "Dokończenie manifestacji"),
        w(110, 1759, "uciwy Matyasz Fruga [Frudze?]", "Powód", "Pozew przeciw synowi Pawłowi")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Sławetny wzywający ludzi dworskich oraz skazany na 7 grzywien, 2 dni wieży i sprawienie żupana za pobicie Skowrońskiego (1759)", [
        w(107, 1759, "Sławet. Antoni Okoń", "Uczestnik zajścia", "Manifestacja Flisa"),
        w(109, 1759, "Sławet. Antoni Okoń miesz. krasnic.", "Pozwany", "Sprawa pobicia Marcina Skowrońskiego"),
        w(110, 1759, "Antoni Okoń", "Skazany", "Wyrok: 7 grzywien, 2 dni wieży, żupan")
    ]),
    ("Marcin", "Kurdkowski", "Krutkowski?", "Kraśnik", "Mieszczanin pobity niemal na śmierć w zajściu z Matyaszem Frugą (1759)", [
        w(107, 1759, "uciwy Marcin Kurdkowski [lub Krutkowski?] miesz. kraśnicki", "Poszkodowany", "Manifestacja Andrzeja Flisa")
    ]),
    ("Mikołaj", "Białogłowski", "Białogorski?", "Kraśnik", "Uczciwy rzucony na ziemię w gospodzie podczas zajścia z udziałem Wojciecha Potokowicza (1759)", [
        w(108, 1759, "uciwy Mikołay Białogłowski [lub Białogorski?]", "Poszkodowany", "Manifestacja Marcina Morela")
    ]),
    ("Stanisław", "Węgrzyn", "Weryk?, Wężyk?", "Kraśnik (przedmieście)", "Przedmieszczanin skazany na 7 grzywien i 3 dni wieży za uderzenie ławnika Szymona Krzeszowskiego (1759)", [
        w(109, 1759, "uciwy Stanisław Węgrzyn [lub Weryki / Wężyka?]", "Skazany", "Uderzenie w gębę i 14 grzywien wadium")
    ]),
    ("Marcin", "Skowroński", "Makowski?, Markowski?", "Kraśnik", "Mieszczanin ciężko pobity przez Antoniego Okonia, któremu sąd przyznał odszkodowanie i żupan (1759)", [
        w(109, 1759, "uciwy Marcin Skowroński [lub Makowski / Markowski?]", "Powód", "Obdukcja ciężkiego pobicia"),
        w(110, 1759, "Marcin Skowroński [Makowski?]", "Powód", "Wyrok na żupan i kary")
    ]),
    ("Paweł", "Fruga", "Fruński?", "Kraśnik", "Syn Matyasza Frugi pozwany przez ojca o pobicie jego i macochy (1759)", [
        w(110, 1759, "uciwy Paweł Fruński [Frugi] syn aktorowy", "Pozwany", "Sprawa o pobicie ojca i macochy")
    ]),
    ("Piotrowa", "Potokowiczowa", "Susanna Potokowiczowa", "Kraśnik", "Siostra nieboszczki Zofii pozwana przez Łukasza Krzeszowskiego w sprawie sprzedaży niwki (1759)", [
        w(111, 1759, "Sus[anna] Piotrowa Potokowiczowa", "Pozwana", "Interrogatoria Krzeszowskiego"),
        w(112, 1759, "Piotrowa Potokowiczowa", "Pozwana", "Targ na niwkę za 40–50 złp")
    ]),
    ("Zofia", "[Zmarła z fol. 53r]", "Zoska?", "Kraśnik", "Nieboszczka, siostra Piotrowej Potokowiczowej, sprzedająca niwkę za 40–50 złp (1759)", [
        w(111, 1759, "nieboszczka Zofia [Zoska?]", "Poprzednia właścicielka", "Targ niwki z Krzeszowskim"),
        w(112, 1759, "nieboszczka Zofia [Zoska?]", "Właścicielka", "Zeznanie Szubartowskiego")
    ]),
    ("Jakub Michał", "Łebowski", "", "Kraśnik (zamek)", "Urodzony administrator dóbr kraśnickich przewodniczący procesowi o podpalenie Budzynia (1689)", [
        w(113, 1689, "Generosus Jacobus Michael Łebowski Bonorum Crasnicen. Administrator", "Administrator / Sędzia", "Proces o podpalenie Budzynia"),
        w(114, 1689, "Jakub Michał Łebowski mpp.", "Administrator / Sędzia", "Wyznaczenie terminu na 8 III"),
        w(115, 1689, "Generosus Jacobus Michael Łebowski", "Administrator / Sędzia", "Wznowienie procesu 17 III"),
        w(116, 1689, "Jakub Michał Łebowski mpp.", "Administrator / Sędzia", "Dekret o Spalenie (tortury)")
    ]),
    ("Maciej", "Janaszkowic", "", "Kraśnik", "Wójt i sędzia ordynaryjny kraśnicki zasiadający w sądzie zamkowym i miejskim w 1689 r. (1689)", [
        w(113, 1689, "Spectabilis Matias Janaszkowic Advocatus et Judex Ordinarius", "Wójt / Sędzia", "Proces o podpalenie Budzynia"),
        w(115, 1689, "Spectabilis Matias Janaszkowic Advocatus", "Wójt / Sędzia", "Dekret o Spalenie")
    ]),
    ("Szymon", "Kosiński", "", "Kraśnik", "Rajca kraśnicki zasiadający w procesie o podpalenie Budzynia (1689)", [
        w(113, 1689, "Simon Kosiński Consul", "Rajca", "Proces z 1 III 1689"),
        w(115, 1689, "Simon Kosiński Consul", "Rajca", "Proces z 17 III 1689")
    ]),
    ("Stanisław", "Szymański", "", "Kraśnik", "Prokonsul kraśnicki zasiadający w sądzie w sprawie podpalenia Budzynia (1689)", [
        w(115, 1689, "Famatus Stanislaus Szymański Proconsul", "Prokonsul", "Proces z 17 III 1689")
    ]),
    ("Franciszek Maran", "Opalski", "", "Kraśnik", "Pisarz przysięgły kraśnicki protokołujący proces o podpalenie Budzynia (1689)", [
        w(113, 1689, "Franciscus Opalski Notarius Juratus", "Pisarz przysięgły", "Proces z 1 III 1689"),
        w(114, 1689, "Franciszek Maran Op[alski] Pisarz Przysięgły", "Pisarz przysięgły", "Podpis pod protokołem"),
        w(115, 1689, "Franciscus Opalski Notarius Juratus", "Pisarz przysięgły", "Proces z 17 III 1689"),
        w(116, 1689, "Franciszek Maran Opalski Pisarz Przysięgły", "Pisarz przysięgły", "Dekret o Spalenie")
    ]),
    ("Wojciech", "Gajowczyk", "", "Budzyń", "Pracowity poddany z Budzynia oskarżający Marynę Mazurową o podpalenie zabudowań (1689)", [
        w(113, 1689, "Pracowity Woyciech Gaiowczyk Poddany z Budzynia", "Powód", "Skarga o spalenie Budzynia"),
        w(114, 1689, "Woyciech Gaiowczyk", "Powód", "Szkody pożarowe"),
        w(115, 1689, "Woyciech Gaiowczyk", "Powód", "Gotowość do przysięgi"),
        w(116, 1689, "Gaiowczyk", "Powód", "Dekret o Spalenie")
    ]),
    ("Szymon", "Bartoszek", "", "Budzyń", "Pracowity poddany z Budzynia współoskarżający Marynę Mazurową o podpalenie (1689)", [
        w(113, 1689, "Pracowity Szymon Bartoszek Poddany z Budzynia", "Powód", "Skarga o podpalenie"),
        w(114, 1689, "Szymon Bartoszek", "Powód", "Szkody na 100 złp"),
        w(115, 1689, "Szymon Bartoszek", "Powód", "Proces z 17 III 1689")
    ]),
    ("Maryna", "Mazur", "Mazurowa, Tokarczykowa", "Budzyń", "Wdowa po Stanisławie Mazurze i żona Wojciecha Tokarczyka skazana na tortury w procesie o podpalenie Budzynia (1689)", [
        w(113, 1689, "Pracowita Maryna Mazurowa / Woyciecha Tokarczyka żona", "Oskarżona", "Więzienie w sprawie podpalenia"),
        w(114, 1689, "Mazurowa", "Oskarżona", "Zatrzymanie do sądu na 8 III"),
        w(115, 1689, "Maryna przedtym Mazurowa a teraz Tokarczykowa", "Oskarżona", "Analiza poszlak"),
        w(116, 1689, "Mazurowa alias Tokarczykowa", "Skazana na tortury", "Dekret o Spalenie")
    ]),
    ("Stanisław", "Mazur", "", "Budzyń", "Zmarły pierwszy mąż Maryny Mazurowej, wydany wcześniej dworowi za kradzież (1689)", [
        w(113, 1689, "niegdyś Stanisław Mazur", "Zmarły mąż", "Tło nienawiści w procesie"),
        w(115, 1689, "Stanisław Mazur", "Zmarły mąż", "Motyw podpalenia")
    ]),
    ("Wojciech", "Tokarczyk", "", "Budzyń", "Drugi mąż Maryny Mazurowej broniący jej przed sądem zamkowym (1689)", [
        w(113, 1689, "Woyciech Tokarczyk", "Mąż oskarżonej", "Proces z 1 III 1689"),
        w(115, 1689, "mąż [Maryny Tokarczykowej]", "Mąż oskarżonej", "Proces z 17 III 1689")
    ]),
    ("Józef", "[Mistrz malarski]", "", "Kraśnik", "Urodzony mistrz malarski pozywający żonę Stanisława Bryszkiewicza (1755)", [
        w(117, 1755, "Generosus Josephus magister malarz", "Powód", "Inkwizycja z 25 VIII 1755")
    ]),
    ("Stanisławowa", "Bryszkiewicz", "Bryszkiewiczowa", "Kraśnik", "Żona Stanisława Bryszkiewicza pozwana przez malarza Józefa i w zatargu z Michałową Mazurkową (1755)", [
        w(117, 1755, "Famata Stanislai Bryszkiewicz uxor", "Pozwana", "Kłótnia o 'Niemca'"),
        w(118, 1755, "Stanisławowa Bryszkiewiczowa", "Pozwana", "Zeznanie Tomasza Łukasika"),
        w(119, 1756, "Stanisławowa Bryszkiewiczowa", "Pozwana", "Dokończenie zeznania")
    ]),
    ("Michałowa", "Mazur", "Mazurkowa", "Kraśnik", "Mieszczka w gwałtownej kłótni ze Stanisławową Bryszkiewiczową i bójce w winiarni (1755)", [
        w(117, 1755, "Michałowa Mazurkowa", "Uczestniczka sporu", "Zeznanie Szubartowskiego"),
        w(118, 1755, "Michałowa Mazurkowa", "Uczestniczka bójki", "Bójka w winiarni z Pawłowską"),
        w(119, 1756, "Michałowa Mazurkowa", "Wyzywana", "Zeznanie Łukasika")
    ]),
    ("Jan", "Jardzik", "", "Kraśnik", "Młodzian, parobek Jana Szubartowskiego zeznający w sprawie Bryszkiewiczowej (1755)", [
        w(117, 1755, "Testis Jan Jardzik Parobek Jana Szubartowskiego młodzian", "Świadek", "Inkwizycja z 25 VIII 1755")
    ]),
    ("Tomasz", "Łukasik", "", "Kraśnik", "Winiarz kraśnicki zeznający o bójce kobiet w winiarni i wyzwiskach Bryszkiewiczowej (1755)", [
        w(118, 1755, "Testis 3tius Tomasz Łukasik winiarz", "Świadek / Winiarz", "Inkwizycja z 27 VIII 1755"),
        w(119, 1756, "Tomasz Łukasik", "Świadek", "Dokończenie zeznania")
    ]),
    ("Krzysztofowa", "Pawłowska", "", "Kraśnik", "Żona Krzysztofa Pawłowskiego uczestnicząca w bójce w winiarni z Michałową Mazurkową (1755)", [
        w(118, 1755, "Krzysztofowa Pawłowska", "Uczestniczka bójki", "Bójka w winiarni")
    ]),
    ("Krzysztof", "Pawłowski", "", "Kraśnik", "Mieszczanin rozwadzający bójkę żony z Michałową Mazurkową w winiarni (1755)", [
        w(118, 1755, "Krzysztof Pawłowski", "Rozjemca", "Interwencja w winiarni")
    ]),
    ("Szymon", "Marszałkowski", "", "Kraśnik", "Wójt kraśnicki pozwany przez Marcina Morela w inkwizycji z 28 VII 1756 r. (1756)", [
        w(119, 1756, "Famatus Simon Marszałkowski Advoc. Cras.", "Wójt / Pozwany", "Inkwizycja z 28 VII 1756"),
        w(120, 1756, "Sław. Szymon Marszałkowski", "Wójt / Pozwany", "Zeznania Ćwieka i Lubartowskiego")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Rajca kraśnicki zeznający w inkwizycji Marcina Morela przeciw wójtowi Marszałkowskiemu (1756)", [
        w(119, 1756, "Famatus Antonius Petrykowski Cons. Cras.", "Rajca / Świadek", "Inkwizycja z 28 VII 1756"),
        w(120, 1756, "Antoni Petrykowski", "Rajca / Świadek", "Dokończenie zeznania")
    ]),
    ("[NN]", "Zawadzki", "Sawicki?, Pawlicki?", "Kraśnik", "Szewc będący powodem sporu między Marcinem Morelem a wójtem Marszałkowskim (1756)", [
        w(119, 1756, "szewc Zawadzki [lub Sawicki?]", "Wspomniany", "Spór Morel vs Marszałkowski"),
        w(120, 1756, "Sawicki [lub Pawlicki?]", "Wspomniany", "Zeznanie Ćwieka")
    ]),
    ("Kazimierz", "Ćwiek", "", "Kraśnik", "Uczciwy świadek w inkwizycji Marcina Morela przeciw wójtowi Marszałkowskiemu (1756)", [
        w(120, 1756, "2dus Testis Honestus Casimirus Ćwiek", "Świadek", "Inkwizycja z 28 VII 1756")
    ]),
    ("Jan", "Lubartowski", "", "Kraśnik", "Sławetny świadek w inkwizycji Marcina Morela przeciw wójtowi Marszałkowskiemu (1756)", [
        w(120, 1756, "3tius Testis Honoratus Joannes Lubartowski", "Świadek", "Inkwizycja z 28 VII 1756")
    ]),
    ("Michał", "Małyszewicz", "Matyszewicz?", "Kraśnik", "Pozwany przez Marcina Morela w sprawie spadkowej po Kazimierzu Chmarowiczu (1756)", [
        w(121, 1756, "Honestus Michael Małyszewicz [lub Matyszewicz?]", "Pozwany", "Inkwizycja z 24 III 1756")
    ]),
    ("Wawrzyniec", "Jardzyk", "", "Kraśnik", "Pierwszy świadek w sprawie spadkowej po Kazimierzu Chmarowiczu (1756)", [
        w(121, 1756, "1mus Testis Wawrzyniec Jardzyk", "Świadek", "Inkwizycja z 24 III 1756")
    ]),
    ("Kazimierz", "Chmarowicz", "", "Kraśnik", "Zmarły właściciel sadu i chałupy po ojcu, mąż Marianny Chmarowiczowej (1756)", [
        w(121, 1756, "Nieboszczyk Kazimierz Chmarowicz", "Zmarły właściciel", "Spadek po ojcu"),
        w(122, 1756, "Kazimierz Chmarowicz", "Zmarły mąż", "Zeznanie Bączyka")
    ]),
    ("Marianna", "Chmarowiczowa", "", "Kraśnik", "Zmarła wdowa po Kazimierzu Chmarowiczu przekazująca dożywotnią posesję Marcinowi Morelowi (1756)", [
        w(121, 1756, "nieboszczka Chmarowiczowa", "Zmarła spadkodawczyni", "Sprawa o sad i chałupę"),
        w(122, 1756, "nieboszczka Chmarowiczowa", "Zmarła spadkodawczyni", "Dyspozycja na pogrzeb i msze"),
        w(125, 1756, "Marianna Chmarowiczowa", "Zmarła spadkodawczyni", "Potwierdzenie sukcesji Morela")
    ]),
    ("[NN]", "Kępa", "", "Kraśnik", "Uczciwy świadek zeznający o zapisie dóbr Chmarowiczowej (1756)", [
        w(121, 1756, "2dus Testis Honestus Kępa", "Świadek", "Inkwizycja z 24 III 1756")
    ]),
    ("Mikołaj", "Bączyk", "", "Kraśnik", "Sławetny świadek woli przedśmiertnej Chmarowiczowej na rzecz Marcina Morela (1756)", [
        w(122, 1756, "3tius Testis Famatus Nicolaus Bączyk", "Świadek", "Rozliczenie pogrzebu i mszy")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Sławetny świadek potwierdzający wolę Chmarowiczowej dla Marcina Morela (1756)", [
        w(122, 1756, "4tus Testis Famatus Gregorius Pilaszkiewicz", "Świadek", "Inkwizycja z 24 III 1756"),
        w(125, 1756, "Sław. Grzegorz Pilaszkiewicz", "Świadek", "Dokończenie zeznania")
    ]),
    ("Jakub", "Rozmarynowski", "", "Kraśnik", "Świadek zeznający o zgonie Chmarowiczowej, roszczeniach brata Stanisława i podróży do Urzędowa (1756)", [
        w(125, 1756, "Testis Jakub Rozmarynowski", "Świadek", "Sprawa spadkowa Chmarowiczowej")
    ]),
    ("Stanisław", "[Brat Chmarowiczowej]", "", "Dobrocin [?]", "Brat Marianny Chmarowiczowej upominający się o spadek (1756)", [
        w(125, 1756, "brat Stanisław", "Spadkobierca / Pretendent", "Zeznanie Jakuba Rozmarynowskiego")
    ]),
    ("Jakub", "Siedlecki", "", "Kraśnik (młyn grobelny)", "Młynarz grobelny uczestniczący w zajściu w karczmie u Dawida Majerowicza (1755)", [
        w(123, 1755, "2dus Testis Jakub Siedlecki Młynarz Grobelny", "Świadek / Młynarz", "Pożyczka 6 gr na piwo"),
        w(124, 1755, "Jakub Młynarz Grobelny", "Uczestnik zajścia", "Inkwizycja Dawida Majerowicza")
    ]),
    ("Wojciech", "Wojtak", "Woycik?, Sobieski?", "Kraśnik", "Świadek pożyczający młynarzowi 6 groszy na piwo w karczmie Dawida Majerowicza (1755)", [
        w(123, 1755, "3tius Testis Woyciech Woytak [lub Woycik?]", "Świadek", "Pożyczka 6 gr na piwo"),
        w(124, 1755, "Woyciech Wojtak [Sobieski?]", "Świadek", "Zeznanie Wojciecha Piechy")
    ]),
    ("Jan", "Rak", "", "Budzyń", "Sprawca wywrócenia garnka z wrzącym ukropem na karczmarza Dawida Majerowicza (1755)", [
        w(123, 1755, "Jan Rak", "Sprawca oparzenia", "Rozlanie ukropu w karczmie"),
        w(124, 1755, "Jan Rak z Budzynia", "Sprawca", "Inkwizycja Dawida Majerowicza")
    ]),
    ("Dawid", "Majerowicz", "", "Kraśnik (kahał)", "Karczmarz żydowski poparzony wrzątkiem podczas awantury z udziałem Jana Raka i młynarza Siedleckiego (1755)", [
        w(123, 1755, "Dawid", "Poszkodowany", "Oparzenie ukropem"),
        w(124, 1755, "Infidelis Dawid Majerowicz", "Powód / Poszkodowany", "Inkwizycja z 1755 r.")
    ]),
    ("Tomasz", "Mazur", "", "Kraśnik", "Pracowity świadek zeznający o wypchnięciu Łukasza Macala przez Żydów (1755)", [
        w(124, 1755, "Testis Laboriosus Tomasz Mazur", "Świadek", "Sprawa Macal vs Żydzi")
    ]),
    ("Franciszek", "Czubrowski", "", "Kraśnik", "Powód w sprawie przeciw Jakubowi Noszło [Noszto?] po 4 XII 1755 r. (1755)", [
        w(124, 1755, "Franciscus Czubrowski", "Powód", "Sprawa po św. Barbarze 1755")
    ]),
    ("Jakub", "Noszło", "Noszto?", "Kraśnik", "Pozwany przez Franciszka Czubrowskiego w grudniu 1755 r. (1755)", [
        w(124, 1755, "Jacobus Noszło [Noszto?]", "Pozwany", "Sprawa Czubrowskiego")
    ]),
    ("Wawrzyniec", "Ożar", "Ożóg?", "Kraśnik", "Świadek w sprawie Franciszka Czubrowskiego zeznający o zabraniu rzeczy (1755)", [
        w(124, 1755, "Testis Wawrzyniec Ożar [lub Ożóg?]", "Świadek", "Zeznanie po św. Barbarze 1755")
    ]),
    ("Jan", "Brzesławski", "Piestawski?", "Kraśnik", "Pozwany w inkwizycji Kazimierza Młynarskiego (1755)", [
        w(124, 1755, "Joannes Brzesławski [lub Piestawski?]", "Pozwany", "Nagłówek Młynarskiego")
    ]),
    ("Wojciech", "Piecha", "", "Kraśnik", "Uczciwy świadek zeznający w inkwizycji Dawida Majerowicza o oparzeniu ukropem (1755)", [
        w(124, 1755, "Testis Honestus Adalbertus Piecha", "Świadek", "Inkwizycja Dawida Majerowicza")
    ]),
    ("[NN]", "Młody Nowak", "", "Kraśnik", "Obecny w karczmie Dawida Majerowicza podczas awantury z ukropem (1755)", [
        w(124, 1755, "Młody Nowak", "Świadek / Obecny", "Zeznanie Wojciecha Piechy")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part5.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part5.json ({len(gen_data)} profili) i CSV.")
