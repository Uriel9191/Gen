import csv
import json
import re

with open("gen_data_j26_part7.json", "r", encoding="utf-8") as f:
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


# Skan 176–178
merge_or_add("Lachman", "Słomowicz", "Lachman Słomowicz", "Kraśnik", "Niewierny manifestujący się z pieniędzmi wg komplanacji (1723)", [
    w(176, 1723, "Lachman Słomowicz", "Manifestujący", "Powtórna manifestacja z 9 VIII 1723"),
    w(179, 1723, "Lachman Słomowicz", "Manifestujący", "Złożenie depozytu 149 fl. z 27 IX 1723"),
    w(189, 1723, "Lachman Słomowicz", "Aktor", "Sprawa z Matyjaszem Kempą o krowy"),
])
merge_or_add("Jan", "Barankowicz", "", "Kraśnik", "Sławetny podwójci kraśnicki, deputowany i strona sporów o długi (1723–1724)", [
    w(176, 1723, "Jan Barankowicz", "Pozwany", "Manifestacja Lachmana z 9 VIII 1723"),
    w(188, 1723, "sl. Jan Barankowicz", "Pozwany", "Dług u Maryanki Moskowiczowej"),
    w(200, 1724, "sl. Jan Barankowicz podwójci", "Deputowany", "Intromisja ogródka Podlaszkiewiczowskiego"),
])
merge_or_add("Michał", "Żmigrod", "", "Kraśnik", "Posłaniec urzędowy w sprawie Lachmana Słomowicza (1723)", [w(176, 1723, "sław. Michał Żmigrod", "Posłaniec sądowy", "Manifestacja z 9 VIII 1723")])
merge_or_add("Stanisławowa", "Koczonowa", "Koczonowa", "Kraśnik", "Poszkodowana w obdukcji z 11 VIII 1723 przeciw Janowi Kowalikowi", [w(176, 1723, "Stanisławowa Koczonowa", "Poszkodowana", "Obdukcja z 11 VIII 1723")])
merge_or_add("Jan", "Kowalik", "", "Kraśnik", "Wskazany jako sprawca pobicia Stanisławowej Koczonowej (1723)", [w(176, 1723, "Jan Kowalik", "Sprawca", "Obdukcja z 11 VIII 1723")])
merge_or_add("Antoni", "Wilgocki", "", "Kraśnik", "Protestujący z małżonką przeciw Janowi Zardzykowi o najście i pobicie (1723)", [w(176, 1723, "Antoni Wilgocki", "Protestujący", "Protestacja z 18 VIII 1723")])
merge_or_add("Jan", "Zardzik", "", "Kraśnik", "Oskarżony o najście i pobicie przez Antoniego Wilgockiego oraz Stanisława Lachowskiego (1723)", [
    w(176, 1723, "Jan Zardzyk", "Pozwany", "Protestacja Wilgockiego"),
    w(180, 1723, "Jan Zardzyk", "Sprawca", "Obdukcja Stanisława Lachowskiego"),
])
merge_or_add("Szymon", "Salamon", "", "Kraśnik", "Poszkodowany w obdukcji ran przeciw Łukaszowi Zniczowi i Janowi Gorczycy (1723)", [
    w(176, 1723, "Szymon Salamon", "Poszkodowany", "Obdukcja z 23 VIII 1723"),
    w(177, 1723, "Szymon Salamon", "Poszkodowany", "Dokończenie obdukcji"),
])
merge_or_add("Łukasz", "Znicz", "", "Kraśnik", "Wskazany sprawca pobicia Szymona Salamona (1723)", [w(177, 1723, "Łukasz Znicz", "Sprawca", "Obdukcja Salamona")])
merge_or_add("Jan", "Gorczyca", "", "Kraśnik", "Współsprawca pobicia Szymona Salamona (1723)", [w(177, 1723, "Jan Gorczyca", "Sprawca", "Obdukcja Salamona")])
merge_or_add("Janowa", "Sokołowiczowa", "Sokołowiczowa", "Budzyń (Kraśnik)", "Mieszkanka Budzynia protestująca przeciw Kazimierzowi Barankowiczowi o zniewagę na rynku (1723)", [w(177, 1723, "Janowa Sokołowiczowa z Budzynia", "Protestująca", "Protestacja z 30 VIII 1723")])
merge_or_add("Kazimierz", "Barankowicz", "", "Kraśnik", "Sławetny pozwany w sprawach obrazy Janowej Sokołowiczowej i Jana Sokołowicza (1723)", [w(177, 1723, "sław. Kazimierz Barankowicz", "Pozwany", "Protestacje z 30 VIII i 6 IX 1723")])
merge_or_add("Wawrzyniec", "Plaszczyk", "", "Kraśnik", "Sławetny burmistrz/rezydent oddający rezydencję i sprzedający ogród Podlaszkiewiczowski (1723–1724)", [
    w(177, 1723, "Wawrzyniec Plaszczykiewicz", "Ustępujący rezydent", "Przekazanie rezydencji z 6 IX 1723"),
    w(199, 1724, "Wawrzyniec Plaszczykiewicz burmistrz", "Arbiter", "Komplanacja Kaczerowicza z Hendlem"),
    w(200, 1724, "sław. Wawrzyniec Plaszczykiewicz", "Sprzedawca", "Sprzedaż ogródka Maryance za 13 fl."),
])
merge_or_add("Adam", "Wilczyński", "", "Kraśnik", "Sławetny burmistrz kraśnicki obejmujący rezydencję, taksator i arbiter (1723–1724)", [
    w(177, 1723, "Adam Wilczyński burmistrz", "Nowy rezydent / Wizytator", "Przekazanie rezydencji i wizja szkód"),
    w(181, 1723, "Adam Wilczyński burmistrz", "Taksator", "Taksa żupana barszczowego"),
    w(199, 1724, "Adam Wilczyński burmistrz", "Arbiter", "Komplanacja Kaczerowicza z Hendlem"),
    w(200, 1724, "Adam Wilczyński burmistrz", "Deputowany", "Sprawa Gizińskiego i intromisja ogrodu"),
])
merge_or_add("Jan", "Sokołowicz", "", "Kraśnik", "Reprotestujący przeciw Kazimierzowi Barankowiczowi i poszkodowany w pobiciu Boguty (1723)", [
    w(177, 1723, "Jan Sokołowicz", "Reprotestujący", "Reprotestacja z 6 IX 1723"),
    w(182, 1723, "Jan Sokołowicz", "Pozwany", "Protestacja Jana Boguty"),
])
merge_or_add("Jakub", "Sonarcik", "", "Kraśnik", "Towarzysz Jana Sokołowicza w zajściu z Kazimierzem Barankowiczem (1723)", [w(177, 1723, "Jakub Sonarcik", "Wzmiankowany", "Reprotestacja z 6 IX 1723")])
merge_or_add("Szymon", "Jankiewicz", "", "Kraśnik", "Sławetny ławnik i burmistrz kraśnicki, wizytator, arbiter i deputowany (1723–1724)", [
    w(177, 1723, "sław. Szymon Jankiewicz", "Wizytator", "Wizja szkód młynarza z Polichny"),
    w(181, 1723, "sław. Szymon Jankiewicz", "Taksator", "Taksa żupana barszczowego"),
    w(182, 1723, "ławnik Szymon Jankiewicz", "Pozwany", "Protestacja Jana Boguty"),
    w(189, 1723, "sław. Szymon Jankiewicz burmistrz", "Pozwany", "Protestacja Sobestyjana Doraczyńskiego"),
    w(190, 1723, "sław. Szymon Jankiewicz burmistrz", "Aktor", "Dylacja z Doraczyńskim"),
    w(200, 1724, "sław. Szymon Jankiewicz", "Deputowany", "Intromisja ogródka Podlaszkiewiczowskiego"),
])
merge_or_add("Jakub", "Giziński", "", "Kraśnik", "Sławetny burmistrz, wizytator, arbiter i powód przeciw Janowi Juliankowi (1723–1724)", [
    w(177, 1723, "Jakub Giziński", "Wizytator", "Wizja szkód młynarza z Polichny"),
    w(199, 1724, "sław. Jakub Giziński burmistrz", "Arbiter / Protestujący", "Komplanacja Hendla i protestacja przeciw Juliankowi"),
    w(200, 1724, "pan Giziński", "Aktor", "Inkwizycja w sprawie 30 fl."),
])
merge_or_add("(N)", "Bartoszek", "", "Kraśnik", "Właściciel owsa oraz pozwany przez młynarza Jędrzeja Grześkowego (1723)", [
    w(177, 1723, "Bartoszek", "Wzmiankowany", "Wizja szkód w owsie"),
    w(178, 1723, "Bartoszek", "Pozwany", "Protestacja młynarza Jędrzeja Grześkowego"),
])
merge_or_add("Jędrzej", "Grześków", "", "Kraśnik", "Uczciwy młynarz protestujący z żoną przeciw Bartoszkowi o pobicie (1723)", [w(178, 1723, "Jędrzej młynarz Grześkowy", "Protestujący", "Protestacja z 14 IX 1723")])
merge_or_add("Jan", "Zypa", "", "Kraśnik", "Świadek zajścia młynarza Grześkowego z Bartoszkiem (1723)", [w(178, 1723, "Jan Zypa", "Świadek", "Protestacja z 14 IX 1723")])
merge_or_add("Jan", "Głażowski", "", "Kraśnik (okolice)", "JMP aktor przeciw Marcinowi Kozie o kradzież 25 korcy zboża (1723)", [w(178, 1723, "JMP Jan Głażowski", "Aktor", "Dekret z 17 IX 1723")])
merge_or_add("Marcin", "Koza", "", "Kraśnik", "Pozwany przez JMP Jana Głażowskiego o 25 korcy zboża (1723)", [w(178, 1723, "Marcin Koza", "Pozwany", "Dekret z 17 IX 1723")])
merge_or_add("Szymon", "Tokarski", "", "Kraśnik", "Protestujący przeciw Matyjaszowi Nagórnemu o pobicie prawidłem (1723)", [w(178, 1723, "Szymon Tokarski", "Protestujący", "Protestacja z 24 IX 1723")])
merge_or_add("Matyjasz", "Nagórny", "", "Kraśnik", "Pozwany przez Szymona Tokarskiego o pobicie prawidłem (1723)", [w(178, 1723, "Matyjasz Nagórny", "Pozwany", "Protestacja z 24 IX 1723")])

# Skan 179–182
merge_or_add("Maryanna", "Szymonowiczowa", "Maryanna Szymonowiczowa", "Kraśnik", "Niewierna wierzycielka uzyskująca kontumację przeciw Mrozowskiemu i Rzadkowskiemu (1723)", [w(179, 1723, "niewierna Maryanka Szymonowiczowa", "Aktorka", "Kontumacja z 24 IX 1723")])
merge_or_add("Antoni", "Mrozowski", "", "Kraśnik", "Skazany kontumacyjnie z powództwa Maryanki Szymonowiczowej (1723)", [w(179, 1723, "Antoni Mrozowski", "Contumax", "Kontumacja z 24 IX 1723")])
merge_or_add("Bartłomiej", "Rzadkowski", "", "Kraśnik", "Skazany kontumacyjnie z powództwa Maryanki Szymonowiczowej (1723)", [w(179, 1723, "Bart. Rzadkowski", "Contumax", "Kontumacja z 24 IX 1723")])
merge_or_add("Józef", "Ząbek", "", "Kraśnik", "Świadek zeznający o zrywaniu gontów z chlewa Szymańskich (1723)", [w(179, 1723, "Józef Ząbek", "Świadek", "Zeznanie z 24 IX 1723")])
merge_or_add("(N)", "Szymański", "", "Kraśnik", "Właściciel chlewa, z którego chłopiec obrywał gonty (1723)", [w(179, 1723, "Szymańska / Szymański", "Poszkodowany", "Zeznanie Ząbka")])
merge_or_add("Marcin", "Kempa", "Kępa", "Zarzecze (Kraśnik)", "Wójt na Zarzeczu w sporach z Janem Chordejowskim i Agnieszką Szydłowską (1723–1724)", [
    w(179, 1723, "Mar. Kępa", "Aktor / Pozwany", "Dylacja i protestacja z Janem Chordejowskim"),
    w(188, 1723, "Marcin Kempa", "Pozwany", "Sprawa o spasienie owsa Marcinowej Paulowej"),
    w(199, 1724, "Marcin Kępa", "Sprawca", "Obdukcja Agnieszki Szydłowskiej"),
])
merge_or_add("Jan", "Chordejowski", "", "Kraśnik", "Sławetny ławnik kraśnicki w sporach z Marcinem Kempą i w sprawie o gęś (1723)", [
    w(179, 1723, "sław. Jan Chordejowski", "Pozwany / Protestujący", "Spór z Marcinem Kempą"),
    w(180, 1723, "sław. Jan Chordejowski ławnik", "Wnioskodawca", "Inkwizycja w sprawie skradzionej gęsi"),
    w(181, 1723, "sław. Jan Chordejowski", "Pozwany", "Wyrok w sprawie gęsi"),
])
merge_or_add("Berek", "Chayka", "Berek Chayka", "Kraśnik", "Niewierny winiarz protestujący przeciw Mateuszowi Wolaczkowskiemu o pogryzienie ręki (1723)", [w(179, 1723, "niewierny Berek Chayka", "Protestujący", "Protestacja z 27 IX 1723")])
merge_or_add("Mateusz", "Wolaczkowski", "", "Kraśnik", "Parobek Marcina Chudzika oskarżony o pogryzienie Berka Chayki w winiarni (1723)", [w(179, 1723, "Mat. Wolaczkowski parobek Mar. Chudzika", "Pozwany", "Protestacja Berka Chayki")])
merge_or_add("Marcin", "Chudzik", "", "Kraśnik", "Pracodawca parobka Mateusza Wolaczkowskiego (1723)", [w(179, 1723, "Mar. Chudzik", "Wzmiankowany", "Protestacja Berka Chayki")])
merge_or_add("Jan", "Morel", "", "Kraśnik", "Uczciwy protestant przeciw Mateuszowi Roczeńskiemu i Mateuszowi Ruszyńskiemu (1723)", [
    w(180, 1723, "Jan Morel", "Protestujący", "Protestacja przeciw Roczeńskiemu"),
    w(181, 1723, "Jan Morel", "Manifestujący", "Manifestacja przeciw Ruszyńskiemu"),
    w(182, 1723, "Jan Morel", "Pozwany", "Dylacja z Ruszyńskim"),
])
merge_or_add("Mateusz", "Roczeński", "", "Kraśnik", "Sławetny pozwany przez Jana Morela o zniewagę przy spisie smolnym (1723)", [w(180, 1723, "sław. Mateusz Roczeński", "Pozwany", "Protestacja z 4 X 1723")])
merge_or_add("Stanisław", "Lachowski", "", "Rzeczyca", "Pracowity ze wsi Rzeczycy pobity przez Jana Zardzyka (1723)", [w(180, 1723, "pracowity Stanisław Lachowski ze wsi Rzeczyce", "Poszkodowany", "Obdukcja z 6 X 1723")])
merge_or_add("(N)", "Szmul", "", "Kraśnik", "Niewierny świadek pobicia Stanisława Lachowskiego (1723)", [w(180, 1723, "niewierny Szmul", "Świadek", "Obdukcja z 6 X 1723")])
merge_or_add("(N)", "Szakil", "", "Kraśnik", "Świadek pobicia Stanisława Lachowskiego (1723)", [w(180, 1723, "Szakil", "Świadek", "Obdukcja z 6 X 1723")])
merge_or_add("Józef", "Kowalski", "", "Kraśnik", "Pierwszy świadek w inkwizycji o skradzioną gęś mieszkający u Lejzi Żydówki (1723)", [w(180, 1723, "Józef Kowalski", "Świadek", "Inkwizycja z 6 X 1723")])
merge_or_add("(N)", "Lejzia", "", "Kraśnik", "Żydówka wynajmująca mieszkanie Józefowi Kowalskiemu (1723)", [w(180, 1723, "Lejzia Żydówka", "Wzmiankowana", "Inkwizycja z 6 X 1723")])
merge_or_add("Marcin", "Zypa", "", "Kraśnik", "Wzmiankowany w zeznaniu Józefa Kowalskiego w sprawie o gęś (1723)", [w(180, 1723, "Mar. Zypa", "Wzmiankowany", "Inkwizycja z 6 X 1723")])
merge_or_add("Marcinowa", "Piwowarka", "Piwowarka", "Kraśnik", "Drugi świadek w inkwizycji Jana Chordejowskiego o gęś (1723)", [w(180, 1723, "Marcinowa Piwowarka", "Świadek", "Inkwizycja z 6 X 1723")])
merge_or_add("Marcin", "Kępina", "Kępina", "Kraśnik", "Wspomniana w zeznaniu Marcinowej Piwowarki w sprawie o gęś (1723)", [w(180, 1723, "Mar. Kępina", "Wzmiankowana", "Inkwizycja z 6 X 1723")])
merge_or_add("(N)", "Miężyna", "", "Kraśnik", "Aktorka wygrywająca sprawę o gęś i przeprosiny (1723)", [w(181, 1723, "uczciwa Miężyna", "Aktorka", "Wyrok z 6 X 1723")])
merge_or_add("Jan", "Grymuza", "", "Kraśnik", "Sławetny ławnik kraśnicki, wizytator i deputowany (1723–1724)", [
    w(181, 1723, "sław. Jan Grymuza ławnik", "Deputowany", "Wizja składu zboża i sprawa Miężyny"),
    w(183, 1723, "sław. Jan Grymuza ławnik", "Deputowany", "Relacja spłaty 11 fl. 15 gr"),
    w(200, 1724, "Jan Grymuza ławnik", "Deputowany", "Intromisja ogródka Podlaszkiewiczowskiego"),
])
merge_or_add("Szymon", "Fraszka", "", "Kraśnik", "Wnioskodawca wizji składu 20 snopów żyta i powód przeciw Marcinowi Fraszce (1723)", [
    w(181, 1723, "Szymon Fraszka", "Wnioskodawca", "Wizja składu zboża"),
    w(183, 1723, "Szymon Fraszka", "Aktor", "Spór o 20 snopów żyta"),
    w(184, 1723, "Szymon Fraszka", "Aktor", "Wyrok przeciw Marcinowi Fraszce"),
])
merge_or_add("Marcin", "Kowal", "", "Kraśnik", "Strona wzmiankowana przy wizji składu 20 snopów żyta (1723)", [w(181, 1723, "Marcin Kowal", "Wzmiankowany", "Wizja składu zboża")])
merge_or_add("Andrzej", "Zdyb", "", "Kraśnik", "Sławetny ławnik deputowany na wizję składu żyta (1723)", [w(181, 1723, "Andrzej Zdyb ławnik", "Deputowany", "Wizja składu zboża")])
merge_or_add("Mateusz", "Ćwiek", "", "Kraśnik", "Właściciel stodoły, do której zwieziono zakwestionowane żyto (1723)", [w(181, 1723, "Mat. Ćwiek", "Przechowujący", "Wizja składu zboża")])
merge_or_add("Mateusz", "Ruszyński", "", "Kraśnik", "Sławetny cechmistrz w sporze z Janem Morelem i przy taksie żupana (1723)", [
    w(181, 1723, "sław. Mateusz Ruszyński cechmistrz", "Pozwany / Świadek taksy", "Manifestacja Morela i taksa żupana"),
    w(182, 1723, "sław. Matyjasz Ruszyński cechmistrz", "Aktor", "Dylacja z Morelem"),
])
merge_or_add("Leybuś", "Boruchowicz", "Leybuś Boruchowicz", "Kraśnik", "Niewierny zastawnik żupana barszczowego za 15 fl. (1723)", [w(181, 1723, "Leybuś Boruchowicz", "Zastawnik", "Taksa żupana barszczowego")])
merge_or_add("Wawrzyniec", "Lisowski", "", "Kraśnik", "Właściciel taksowanego żupana barszczowego (1723)", [w(181, 1723, "P. Wawrzyniec Lisowski", "Właściciel zastawu", "Taksa żupana")])
merge_or_add("Wojciech", "Tokarz", "", "Kraśnik", "Sławetny ławnik, taksator, wizytator i arbiter (1723–1724)", [
    w(181, 1723, "sław. Wojciech Tokarz", "Taksator", "Taksa żupana barszczowego"),
    w(183, 1723, "sław. Wojciech Tokarz ławnik", "Deputowany", "Wizja szkody w tatarce"),
    w(199, 1724, "sław. Wojciech Tokarz ławnik", "Arbiter", "Komplanacja Kaczerowicza z Hendlem"),
])
merge_or_add("Mikołaj", "Okoń", "Okuń", "Kraśnik", "Sławetny ławnik i uczestnik zajścia z Janem Bogutą (1723–1724)", [
    w(182, 1723, "Mikołaj Okoń", "Pozwany", "Protestacja Jana Boguty"),
    w(184, 1723, "sław. Mikołaj Okoń", "Reprotestujący", "Reprotestacja przeciw Bogucie"),
    w(200, 1724, "sław. Mikołaj Okuń ławnik", "Deputowany", "Intromisja ogródka Podlaszkiewiczowskiego"),
])
merge_or_add("Andrzej", "Jędrkowicz", "", "Kraśnik", "Pozwany przez Jana Bogutę o udział w pobiciu (1723)", [w(182, 1723, "Andrzej Jędrkowicz", "Pozwany", "Protestacja z 8 X 1723")])
merge_or_add("Kazimierz", "Sokołowicz", "", "Kraśnik", "Brat Jana Sokołowicza, pozwany w protestacji Jana Boguty (1723)", [w(182, 1723, "Kazimierz Sokołowicz", "Pozwany", "Protestacja z 8 X 1723")])
merge_or_add("Antoni", "Słupski", "", "Kraśnik", "Pozwany w protestacji Jana Boguty o pobicie (1723)", [w(182, 1723, "Antoni Słupski", "Pozwany", "Protestacja z 8 X 1723")])
merge_or_add("Maciej", "Kuray", "", "Kraśnik", "Mieszkaniec, z którego domu zabrano Jana Bogutę (1723)", [w(182, 1723, "Maciej Kuray", "Wzmiankowany", "Protestacja z 8 X 1723")])
merge_or_add("Wawrzyniec", "Sokołowicz", "", "Kraśnik", "JP Pan uzyskujący wyrok kontumacyjny przeciw Wojciechowi Bogucie (1723)", [w(182, 1723, "JP Pan Wawrzyniec Sokołowicz", "Aktor", "Kontumacja z 8 X 1723")])
merge_or_add("Wojciech", "Boguta", "", "Kraśnik", "Skazany kontumacyjnie z powództwa JP Wawrzyńca Sokołowicza (1723)", [w(182, 1723, "Wojciech Boguta", "Contumax", "Kontumacja z 8 X 1723")])

# Skan 183–186
merge_or_add("Katarzyna", "Boruniowa", "", "Kraśnik", "Wypłacająca 11 fl. 15 gr Marcinowej Kępinie przy deputowanym ławniku (1723)", [w(183, 1723, "Katarzyna Boruniowa", "Płacąca", "Relacja z 8 X 1723")])
merge_or_add("Marcinowa", "Kępina", "Kępina", "Kraśnik", "Odbierająca 11 fl. 15 gr od Katarzyny Boruniowej (1723)", [w(183, 1723, "Marcinowa Kępina", "Odbiorczyni", "Relacja z 8 X 1723")])
merge_or_add("Jan", "Kempa", "Kępa", "Kraśnik", "Obecny przy wypłacie 11 fl. 15 gr oraz pozwany o spasienie owsa (1723)", [
    w(183, 1723, "Jan Kępa", "Świadek wypłaty", "Relacja z 8 X 1723"),
    w(188, 1723, "Jan Kempa", "Pozwany", "Sprawa o spasienie owsa"),
])
merge_or_add("Mateusz", "Zagórski", "", "Kraśnik", "Skazany z żoną Teresą przez sąd na zakaz pijaństwa pod karą plag (1723)", [w(183, 1723, "Matyjasz Zagórski", "Strona", "Wyrok obyczajowy z 8 X 1723")])
merge_or_add("Teresa", "Zagórska", "", "Kraśnik", "Żona Mateusza Zagórskiego objęta wyrokiem przeciw pijaństwu (1723)", [w(183, 1723, "Teresa małżonka Zagórskiego", "Strona", "Wyrok obyczajowy z 8 X 1723")])
merge_or_add("Antoni", "Sajdyk", "", "Kraśnik", "Wnioskodawca wizji szkody w tatarce na 32 snopy (1723)", [w(183, 1723, "Antoni Sajdyk", "Poszkodowany", "Wizja z 8 X 1723")])
merge_or_add("Jakub", "Wilk", "", "Kraśnik", "Ławnik kraśnicki deputowany na wizję szkody w tatarce (1723)", [w(183, 1723, "Jakub Wilk ławnik", "Deputowany", "Wizja z 8 X 1723")])
merge_or_add("Marcin", "Fraszka", "", "Kraśnik", "Pozwany przez Szymona Fraszkę o 20 snopów żyta, skazany na odprzysiężenie (1723)", [
    w(183, 1723, "Marcin Fraszka", "Pozwany", "Sprawa o żyto"),
    w(184, 1723, "Marcin Fraszka", "Pozwany", "Wyrok o przysięgę z żoną i synem"),
])
merge_or_add("Andrzej", "Pachucki", "", "Kraśnik", "Cechmistrz krawiecki reprotestujący z Mikołajem Okuniem przeciw Bogucie (1723)", [w(184, 1723, "Andrzej cechmistrz krawiecki", "Reprotestujący", "Reprotestacja z 8 X 1723")])
merge_or_add("Jan", "Boguta", "", "Kraśnik", "Adresat reprotestacji Okonia i cechmistrza krawieckiego (1723)", [w(184, 1723, "Boguta", "Pozwany", "Reprotestacja z 8 X 1723")])
merge_or_add("(NN)", "Dudka", "", "Kraśnik", "Bracia Dudkowie objęci reprotestacją Okonia i cechmistrza krawieckiego (1723)", [w(184, 1723, "Dudkowie bracia", "Pozwani", "Reprotestacja z 8 X 1723")])
merge_or_add("Andrzejowa", "Bogucina", "Bogucina", "Kraśnik", "Aktorka w sprawie przeciw Wawrzyńcowi Pastuszce o zabicie prosięcia (1723)", [w(184, 1723, "Andrzejowa Bogucina", "Aktorka", "Dylacja z 11 X 1723")])
merge_or_add("Wawrzyniec", "Pastuszka", "", "Kraśnik", "Pozwany o zabicie prosięcia przez Andrzejową Boguciną (1723)", [w(184, 1723, "Wawrzyniec Pastuszka", "Pozwany", "Dylacja z 11 X 1723")])
merge_or_add("Andrzej", "Boguta", "", "Kraśnik", "Powód przeciw 7 gospodarzom o szkody w zbożu, przeciw Marcinowej Paulowej oraz przeciw Maryance (1723)", [
    w(184, 1723, "Andrzej Boguta", "Aktor", "Spór zbiorowy o szkody w zbożu"),
    w(185, 1723, "Andrzej Boguta", "Aktor", "Wyrok za zabicie prosięcia"),
    w(193, 1723, "Andrzej Boguta", "Protestujący / Pozwany", "Spór z Maryanką o dług zięcia"),
])
merge_or_add("Sobestyjan", "Zysk", "", "Kraśnik", "Współpozwany o szkody w zbożu Andrzeja Boguty (1723)", [w(184, 1723, "Sobestyjan Zysk", "Pozwany", "Proces zbiorowy z 11 X 1723")])
merge_or_add("Marcin", "Blech", "", "Kraśnik", "Współpozwany o szkody w zbożu Andrzeja Boguty (1723)", [w(184, 1723, "Marcin Blech", "Pozwany", "Proces zbiorowy z 11 X 1723")])
merge_or_add("Wojciech", "Balasa", "", "Kraśnik", "Współpozwany o szkody oraz wnioskujący o wizję swojego zboża (1723)", [
    w(184, 1723, "Wojciech Balassa", "Pozwany", "Proces zbiorowy z 11 X 1723"),
    w(189, 1723, "Adalbertus / Wojciech Balasa", "Wnioskodawca", "Wizja zboża z 19 XI 1723"),
])
merge_or_add("Wojciech", "Szlęga", "", "Kraśnik", "Współpozwany o szkody w zbożu Andrzeja Boguty (1723)", [w(184, 1723, "Wojciech Szlęga", "Pozwany", "Proces zbiorowy z 11 X 1723")])
merge_or_add("Bartłomiej", "Zdyb", "", "Kraśnik", "Współpozwany o szkody w zbożu Andrzeja Boguty (1723)", [w(184, 1723, "Bartłomiej Zdyb", "Pozwany", "Proces zbiorowy z 11 X 1723")])
merge_or_add("Adam", "Tokarczyk", "", "Kraśnik", "Współpozwany o szkody w zbożu Andrzeja Boguty (1723)", [w(184, 1723, "Adam Tokarczyk", "Pozwany", "Proces zbiorowy z 11 X 1723")])
merge_or_add("Piotr", "Bolak", "", "Kraśnik", "Świadek zeznający o zabitym prosięciu w tatarce na działku Soleckiego (1723)", [w(185, 1723, "Piotr Bolak", "Świadek", "Inkwizycja z 11 X 1723")])
merge_or_add("Marcinowa", "Paulowa", "Paulowa", "Kraśnik", "Skazana za zabicie prosięcia i powódka o spasienie owsa (1723)", [
    w(185, 1723, "Marcinowa Paulowa", "Skazana", "Wyrok z 11 X 1723"),
    w(188, 1723, "Marcinowa Paulowa", "Aktorka", "Wyrok o spasienie owsa"),
])
merge_or_add("Marianna", "Kucharska", "", "Kraśnik", "Poszkodowana w obdukcji ran u Sobestyjana Doraczyńskiego (1723)", [w(185, 1723, "H. Marianna Kucharka", "Poszkodowana", "Obdukcja z 14 X 1723")])
merge_or_add("Sobestyjan", "Doraczyński", "", "Kraśnik", "Gospodarz wzmiankowany przy obdukcji Marianny Kucharskiej i protestant przeciw burmistrzowi Jankiewiczowi (1723)", [
    w(185, 1723, "Sobestyjan Doraczyński", "Wzmiankowany", "Obdukcja z 14 X 1723"),
    w(189, 1723, "Sobestyjan Doraczyński", "Protestujący", "Protestacja przeciw burmistrzowi Jankiewiczowi"),
    w(190, 1723, "Sobestyjan Doraczyński", "Pozwany", "Dylacja z Jankiewiczem"),
])
merge_or_add("Szymon", "Tokarczyk", "", "Kraśnik", "Powód w sporze z Mateuszem Nagórnym (1723)", [w(186, 1723, "Szymon Tokarczyk", "Aktor", "Dylacja z 22 X 1723")])
merge_or_add("Mateusz", "Nagórny", "", "Kraśnik", "Pozwany przez Szymona Tokarczyka (1723)", [w(186, 1723, "Matyjasz Nagórny", "Pozwany", "Dylacja z 22 X 1723")])
merge_or_add("Maryanna", "Ziętakowa", "Ziętakowa", "Rzeczyca", "Żona Jędrzeja Ziętaka z raną głowy i krwotokiem w obdukcji z 23 X 1723", [w(186, 1723, "Maryanna Jędrzejowa Ziętakowa", "Poszkodowana", "Obdukcja z 23 X 1723")])
merge_or_add("Maryanka", "Moskowiczowa", "Maryanka Moskowiczowa", "Kraśnik", "Niewierna winiarka i wierzycielka w licznych procesach z jesieni 1723 r.", [
    w(186, 1723, "Maryanka Moskowiczowa", "Aktorka", "Wyrok przeciw Franciszkowi Siedlarzowi"),
    w(187, 1723, "Maryanka Moskowiczowa", "Aktorka", "Sprawa budowy winiarni"),
    w(188, 1723, "Maryanka Moskowiczowa", "Aktorka", "Dług Jana Barankowicza"),
    w(193, 1723, "niewierna Maryanka", "Aktorka", "Dług 36 fl. po zięciu Frudze"),
    w(194, 1723, "niewierna Maryanka", "Strona ugody", "Komplanacja z Walentym Szymańskim"),
    w(195, 1723, "Maryanka", "Strona ugody", "Dokończenie ugody z Szymańskim"),
])
merge_or_add("Franciszek", "Siedlarz", "", "Dzierzkowice", "Mieszkaniec Dzierzkowic skazany na zapłatę długu 3 fl. 20 gr Maryance Moskowiczowej (1723)", [w(186, 1723, "Franciszek Siedlarz z Dzierzkowic", "Skazany", "Wyrok z 29 X 1723")])
merge_or_add("(N)", "Jakubczyk", "", "Rzeczyca", "Pracowity poddany z Rzeczycy dochodzący skradzionej klaczy sprzedanej w Głusku (1723)", [
    w(186, 1723, "pracowity Jakubczyk z Rzeczyce", "Aktor", "Spór o klacz"),
    w(187, 1723, "Jakubczyk", "Aktor", "Wyrok w sprawie klaczy"),
])
merge_or_add("Bartosz", "Kaczmarczyk", "", "Rzeczyca / Kraśnik", "Współpowód z Jakubczykiem w sprawie klaczy sprzedanej w Głusku (1723)", [
    w(186, 1723, "Bartosz Kaczmarczyk", "Aktor", "Spór o klacz"),
    w(187, 1723, "Bartosz Kaczmarczyk", "Aktor", "Wyrok w sprawie klaczy"),
])
merge_or_add("Jędrzej", "Śmigura", "", "Kraśnik", "Oskarżony o kradzież klaczy, uwolniony pod warunkiem przysięgi o kupnie w Głusku za 5 fl. (1723)", [
    w(186, 1723, "Jędrzej Śmigura", "Pozwany", "Spór o klacz"),
    w(187, 1723, "Jędrzej Śmigura", "Pozwany", "Dekret o przysięgę"),
])

# Skan 187–190
merge_or_add("Jan", "Leśniak", "", "Kraśnik", "Powód z żoną przeciw Andrzejowi Kurkowi o pobicie żony i córki (1723)", [w(187, 1723, "Jan Leśniak", "Aktor", "Dylacja z 29 X 1723")])
merge_or_add("Andrzej", "Kurek", "", "Kraśnik", "Pozwany przez Jana Leśniaka o pobicie jego żony i córki (1723)", [w(187, 1723, "Andrzej Kurek", "Pozwany", "Dylacja z 29 X 1723")])
merge_or_add("Matyjasz", "Kidacz", "", "Kraśnik", "Cieśla/budowniczy podejmujący się z Marcinem Grodzińskim budowy winiarni za 32 fl. (1723)", [w(187, 1723, "Matyjasz Kidacz", "Pozwany", "Wyrok z 5 XI 1723")])
merge_or_add("Marcin", "Grodziński", "", "Kraśnik", "Wspólnik Matyjasza Kidacza przy budowie winiarni Maryanki Moskowiczowej (1723)", [
    w(187, 1723, "Marcin Grodziński", "Pozwany", "Wyrok z 5 XI 1723"),
    w(188, 1723, "Marcin Grodziński", "Pozwany", "Dokończenie dekretu"),
])
merge_or_add("Błażej", "Kępa", "Kępa", "Kraśnik", "Powód przeciw Pawłowi na świadków wizji (1723)", [w(188, 1723, "Błażej Kępa", "Aktor", "Dylacja z 12 XI 1723")])
merge_or_add("Paweł", "(pozwany przez Kępę)", "Paweł", "Kraśnik", "Pozwany przez Błażeja Kępę (1723)", [w(188, 1723, "Paweł", "Pozwany", "Dylacja z 12 XI 1723")])
merge_or_add("Franciszek", "Zardzik", "", "Kraśnik", "Współpozwany o spasienie owsa i pozwany przez Jakuba Cymbalistę o skrzynkę (1723)", [
    w(188, 1723, "Franciszek Zardzik", "Pozwany", "Sprawa Marcinowej Paulowej"),
    w(194, 1723, "Franciszek Zardzyk", "Pozwany", "Sprawa o skrzynkę wartości 21 fl. 15 gr"),
    w(196, 1723, "Franciszek Zardzyk", "Manifestujący", "Manifestacja przeciw Cymbaliście"),
])
merge_or_add("Matyjasz", "Zypa", "", "Kraśnik", "Współpozwany o spasienie owsa Marcinowej Paulowej (1723)", [w(188, 1723, "Matyjasz Zypa", "Pozwany", "Wyrok z 12 XI 1723")])
merge_or_add("Jakub", "Krawiec", "", "Kraśnik", "Współpozwany o spasienie owsa Marcinowej Paulowej (1723)", [w(188, 1723, "Jakub Krawiec", "Pozwany", "Wyrok z 12 XI 1723")])
merge_or_add("Marcin", "Świętochowski", "", "Kraśnik", "Współpozwany o spasienie owsa Marcinowej Paulowej (1723)", [w(188, 1723, "Marcin Świętochowski", "Pozwany", "Wyrok z 12 XI 1723")])
merge_or_add("Sobestyjan", "Boguta", "", "Kraśnik", "Współpozwany o spasienie owsa Marcinowej Paulowej (1723)", [w(188, 1723, "Sobestyjan Boguta", "Pozwany", "Wyrok z 12 XI 1723")])
merge_or_add("Jan", "Barankiewicz", "", "Kraśnik", "Współpozwany o spasienie owsa i pełnomocnik JMP Jana Chmielnickiego (1723)", [
    w(188, 1723, "Jan Barankiewicz", "Pozwany", "Wyrok z 12 XI 1723"),
    w(192, 1723, "Jan Barankiewicz", "Pełnomocnik", "Sprawa Chmielnickiego z Hendlem"),
    w(193, 1723, "Pan Jan Barankiewicz sługa", "Pełnomocnik", "Dekret z Hendlem"),
])
merge_or_add("Kazimierz", "Barankiewicz", "", "Kraśnik", "Współpozwany o spasienie owsa Marcinowej Paulowej (1723)", [w(188, 1723, "Kazimierz Barankiewicz", "Pozwany", "Wyrok z 12 XI 1723")])
merge_or_add("Szymon", "Wiatrak", "", "Kraśnik", "Świadek wizji zboża dla Wojciecha Balasy z Łukaszem Wójcikiem (1723)", [w(189, 1723, "Szymon Wiatrak", "Świadek", "Testimonium z 19 XI 1723")])
merge_or_add("Łukasz", "Wójcik", "", "Kraśnik", "Współwizytator zboża dla Wojciecha Balasy (1723)", [w(189, 1723, "Łukasz Wójcik", "Świadek", "Testimonium z 19 XI 1723")])
merge_or_add("Matyjasz", "Kempa", "", "Kraśnik", "Skazany na 10 fl. za szkodę w dwóch krowach Lachmana Słomowicza w jarmark (1723)", [w(189, 1723, "Matyjasz Kempa", "Pozwany", "Wyrok z 19 XI 1723")])
merge_or_add("Krzysiowa", "Tryczakowa", "Tryczakowa", "Kraśnik", "Wdowa dochodząca od zięcia Szymona Młynarczyka odzieży po zmarłej córce (1723)", [
    w(190, 1723, "Krzysiowa Tryczakowa wdowa", "Aktorka", "Dylacja z 15 XI 1723"),
    w(192, 1723, "Krzysiowa Tryczakowa wdowa", "Aktorka", "Wyrok o pierzynę i poduszkę"),
])
merge_or_add("Szymon", "Młynarczyk", "", "Kraśnik", "Zięć Krzysiowej Tryczakowej w sporze o ruchomości po zmarłej żonie (1723)", [
    w(190, 1723, "Szymon Młynarczyk", "Pozwany", "Dylacja z 15 XI 1723"),
    w(192, 1723, "Szymon Młynarczyk zięć", "Pozwany", "Wyrok spadkowy"),
])
merge_or_add("Wojciech", "Koza", "", "Kraśnik", "Powód wygrywający z Pawłem Kudrełą o zabranie zboża, 4 fl. i 2 funty wosku (1723)", [w(190, 1723, "Wojciech Koza", "Aktor", "Wyrok z 15 XI 1723")])
merge_or_add("Paweł", "Kudreła", "", "Kraśnik", "Skazany na zwrot 4 fl., 6 snopów tatarki i 2 funtów wosku do bractwa (1723)", [w(190, 1723, "Paweł Kudreła", "Skazany", "Wyrok z 15 XI 1723")])

# Skan 191–195
merge_or_add("Berek", "Moskowicz", "Berek Moskowicz", "Kraśnik", "Niewierny wygrywający przed sądem radzieckim przeprosiny na klęczkach od Andrzejowej Śmigrowej (1723)", [w(191, 1723, "niewierny Berek Moskowicz", "Protestujący / Aktor", "Protestacja i dekret z 19 XI 1723")])
merge_or_add("Andrzejowa", "Śmigrowa", "Śmigrowa", "Kraśnik", "Skazana na przeprosiny Berka Moskowicza na klęczkach przy ludziach (1723)", [w(191, 1723, "Andrzejowa Śmigrowa", "Skazana", "Wyrok sądu radzieckiego z 19 XI 1723")])
merge_or_add("Paweł", "Tokarczyk", "", "Kraśnik", "Młodzian zraniony szklanką w czoło przez brata Walentego Tokarczyka u Rubinka (1723)", [
    w(191, 1723, "Paweł Tokarczyk", "Poszkodowany", "Obdukcja z 22 XI 1723 i inkwizycja"),
    w(192, 1723, "V. Paweł Tokarczyk młodzian", "Aktor", "Dalszy ciąg inkwizycji i dylacja"),
])
merge_or_add("Walenty", "Tokarczyk", "", "Kraśnik", "Brat Pawła Tokarczyka oskarżony o zranienie go szklanką w głowę (1723)", [
    w(191, 1723, "Walenty Tokarczyk", "Sprawca", "Obdukcja i zeznanie Belczyka"),
    w(192, 1723, "V. Walenty Tokarczyk", "Pozwany", "Zeznanie Grydki i dylacja"),
])
merge_or_add("Adalbertus", "Belczyk", "", "Kraśnik", "Pierwszy świadek zeznający o bójce braci Tokarczyków w karczmie u Rubinka (1723)", [w(191, 1723, "Hon. Adalbertus Belczyk", "Świadek", "Zeznanie z 24 XI 1723")])
merge_or_add("Michał", "Grydka", "", "Bełżyce", "Drugi świadek z Bełżyc potwierdzający zeznanie Adalberta Belczyka (1723)", [w(192, 1723, "Michael Grydka z Belżyc", "Świadek", "Zeznanie z 26 XI 1723")])
merge_or_add("Jan", "Chmielnicki", "", "Kraśnik (szlachta)", "IMć Pan poszkodowany kradzieżą kontusza, pasa, szabli i pistoletów w domu Hendla podczas jarmarku (1723)", [
    w(192, 1723, "IMć Pan Jan Chmielnicki", "Aktor", "Sprawa z 3 XII 1723"),
    w(193, 1723, "Jan Chmielnicki", "Aktor", "Wyrok o przysięgę Hendla"),
])
merge_or_add("Gabryel", "Hendel", "", "Kraśnik", "Sławetny kowal kraśnicki (podpisujący się Gabriel Hänsel), pozwany o kradzież u Chmielnickiego i pobity przez kaprala Kaczerowicza (1723–1724)", [
    w(192, 1723, "Gabryel Hendel", "Pozwany", "Początek sprawy z Chmielnickim"),
    w(193, 1723, "Gabryel Hendel", "Pozwany", "Dekret o przysięgę z rodziną i komornicą"),
    w(196, 1723, "Gabryel Hendel", "Poszkodowany", "Obdukcja ran z 29 XII 1723"),
    w(197, 1723, "Gabryel kowal", "Uczestnik zajścia", "Inkwizycja z 31 XII 1723"),
    w(198, 1724, "sław. Gabryel Hendel", "Strona ugody", "Zeznania i komplanacja z 3 I 1724"),
    w(199, 1724, "Gabryel Hendel (Gabriel Hänsel)", "Strona ugody", "Komplanacja i własnoręczny podpis"),
])
merge_or_add("Mateusz", "Fruga", "", "Kraśnik", "Kramarz, zięć Andrzeja Boguty, po którym pozostał dług 36 fl. u Maryanki Moskowiczowej (1723)", [w(193, 1723, "Mat. Fruga kramarz", "Dłużnik", "Sprawa z 7 XII 1723")])
merge_or_add("Jakub", "Cymbalista", "Jakub Cymbalista", "Kraśnik", "Niewierny dochodzący zwrotu skrzynki wartości 21 fl. 15 gr od Franciszka Zardzyka (1723)", [
    w(194, 1723, "niewierny Jakub Cymbalista", "Aktor", "Wyrok z 10 XII 1723"),
    w(196, 1723, "Jakub Cymbalista", "Pozwany", "Manifestacja Zardzyka"),
])
merge_or_add("Walenty", "Szymański", "", "Kraśnik", "Młodzian i winiarczyk zawierający ugodę na odrobek długu 22 fl. 20 gr u Maryanki (1723)", [
    w(194, 1723, "Walenty Szymański młodzian i winiarz", "Strona ugody", "Komplanacja z 10 XII 1723"),
    w(195, 1723, "Walenty Szymański", "Strona ugody", "Dokończenie ugody"),
])
merge_or_add("Stanisław", "Bałata", "", "Kraśnik", "Winiarz obecny przy ugodzie Walentego Szymańskiego z Maryanką (1723)", [w(194, 1723, "Stanisław Bałata", "Świadek ugody", "Komplanacja z 10 XII 1723")])
merge_or_add("Boruch", "Herszkowicz", "Boruch Herszkowicz", "Kraśnik", "Niewierny zapisujący z żoną Halką Kopłową czynsz wieczysty 3 fl. 15 gr rocznie dla konwentu kraśnickiego (1723)", [w(195, 1723, "N. Boruch Herszkowicz", "Zeznający zapis", "Zapis czynszu z 13 XII 1723")])
merge_or_add("Halka", "Kopłowa", "Halka Kopłowa", "Kraśnik", "Małżonka Borucha Herszkowicza obciążająca domostwo czynszem wieczystym dla konwentu (1723)", [w(195, 1723, "Halka Kopłowa", "Zeznająca zapis", "Zapis czynszu z 13 XII 1723")])
merge_or_add("Andrzej", "Zaczyński", "", "Kraśnik", "Wzmiankowany w zapisie czynszowym na domostwie między gruntami Suchego i Gabrysiowskiego (1723)", [w(195, 1723, "Andrzej Zaczyński", "Wzmiankowany", "Zapis czynszu z 13 XII 1723")])
merge_or_add("Grzegorz", "Suchy", "", "Kraśnik", "Sąsiad domostwa obciążonego czynszem wieczystym na rzecz konwentu (1723)", [w(195, 1723, "Grzegorz Suchy", "Sąsiad gruntu", "Zapis czynszu z 13 XII 1723")])
merge_or_add("Jan", "Brzechowski", "", "Kraśnik", "Powód przeciw Wojciechowi Grzędzie o pół kwarty roli po nieboszczyku Grymałowskim (1723)", [
    w(195, 1723, "pan Brzechowski", "Aktor", "Sprawa gruntowa z 13 XII 1723"),
    w(196, 1723, "Jan Brzechowski", "Aktor", "Dekret z 13 XII 1723"),
])
merge_or_add("Wojciech", "Grzęda", "", "Kraśnik", "Skazany na zapłatę 6 fl. za nawóz w sporze o grunt z Janem Brzechowskim (1723)", [
    w(195, 1723, "Wojciech Grzęda", "Pozwany", "Sprawa o grunt"),
    w(196, 1723, "Wojciech Grzęda", "Pozwany", "Wyrok o 6 fl. za nawóz"),
])
merge_or_add("(N)", "Grymałowski", "", "Kraśnik", "Nieboszczyk, po którym dwie kwarty roli były przedmiotem sporu Brzechowskiego z Grzędą (1723)", [
    w(195, 1723, "nieboszczyk Grymałowski", "Spadkodawca", "Spór gruntowy"),
    w(196, 1723, "nieboszczyk Grymałowski", "Spadkodawca", "Dekret z 13 XII 1723"),
])

# Skan 196–200
merge_or_add("Piotr", "Kaczerowicz", "", "Kraśnik (regiment dragonii JKM)", "Kapral lejbregimentu dragonii JKM w zajściu u Leybusia Aizykowicza, płacący 26 fl. ugody Hendlowi (1723–1724)", [
    w(196, 1723, "pan kapral Kaczerowicz regimentu dragonii JKM", "Sprawca", "Obdukcja z 29 XII 1723"),
    w(197, 1723, "Pan Piotr Kaczerowicz kapral lejbregimentu dragonii JKM", "Wnioskodawca", "Inkwizycja z 31 XII 1723"),
    w(198, 1724, "pan Piotr Kaczerowicz kapral dragonii", "Strona ugody", "Zeznania i początek komplanacji"),
    w(199, 1724, "Piotr Kaczerowicz kapral", "Strona ugody", "Komplanacja z 3 I 1724"),
])
merge_or_add("Leybuś", "Aizykowicz", "Leybuś Aizykowicz", "Kraśnik", "Niewierny karczmarz w Izdebce zeznający jako pierwszy świadek o grze w karty i bójce (1723–1724)", [
    w(197, 1723, "niewierny Leybuś Aizykowicz", "Świadek", "Inkwizycja z 31 XII 1723"),
    w(198, 1724, "Lebuś Aizykowicz", "Świadek", "Dokończenie zeznania"),
])
merge_or_add("(N)", "Rudnicki", "", "Kraśnik (wojskowy / szlachcic)", "Gracz w karty z kapralem Kaczerowiczem, wygrywający pieniądze przed zajściem (1723–1724)", [
    w(197, 1723, "Rudnicki", "Uczestnik gry", "Inkwizycja z 31 XII 1723"),
    w(198, 1724, "Rudnicki", "Uczestnik gry", "Zeznanie Jana Górskiego"),
])
merge_or_add("Jan", "Górski", "", "Puchaczów (?)", "Żołnierz, drugi świadek zeznający o grze w karty „po tynfie” i kweresie o woreczek (1724)", [w(198, 1724, "Jan Górski z Puchaczowa", "Świadek", "Zeznanie z 31 XII 1723 / 3 I 1724")])
merge_or_add("Agnieszka", "Szydłowska", "", "Kraśnik", "Poszkodowana w obdukcji ran zadanych przez Marcina Kępę (1724)", [w(199, 1724, "Agnieszka Szydłowska", "Poszkodowana", "Obdukcja z 7 I 1724")])
merge_or_add("Jan", "Julianek", "", "Kraśnik", "Pozwany przez burmistrza Jakuba Gizińskiego o 30 fl. składanych pieniędzy (1724)", [
    w(199, 1724, "Jan Julianek", "Pozwany", "Protestacja z 7 I 1724"),
    w(200, 1724, "Jan Julianek", "Pozwany", "Inkwizycja z 7 I 1724"),
])
merge_or_add("Jakub", "Tysko", "", "Kraśnik", "Sławetny pierwszy świadek w sprawie Jakuba Gizińskiego przeciw Janowi Juliankowi (1724)", [
    w(199, 1724, "sław. Jakub Tysko", "Świadek", "Inkwizycja z 7 I 1724"),
    w(200, 1724, "Jakub Tysko", "Świadek", "Dokończenie zeznania"),
])
merge_or_add("Stanisław", "Kubaszek", "", "Kraśnik", "Wzmiankowany w zeznaniu Jakuba Tyski przy rozliczeniu 30 fl. (1724)", [w(200, 1724, "Stanisław Kubaszek", "Wzmiankowany", "Zeznanie Tyski")])
merge_or_add("Andrzej", "Jankowicz", "", "Kraśnik", "Drugi świadek w sprawie Jakuba Gizińskiego przeciw Janowi Juliankowi (1724)", [w(200, 1724, "Andrzej Jankowicz", "Świadek", "Zeznanie z 7 I 1724")])
merge_or_add("(N)", "Maryanka", "", "Kraśnik", "Niewierna winiarka kupująca ogródek Podlaszkiewiczowski od Wawrzyńca Plaszczykiewicza za 13 fl. (1724)", [w(200, 1724, "niewierna Maryanka winiarka", "Nabywczyni", "Intromisja z 17 I 1724")])
merge_or_add("Andrzej", "Lasowski", "", "Kraśnik", "Pisarz miejski kraśnicki obecny przy intromisji ogródka Podlaszkiewiczowskiego (1724)", [w(200, 1724, "Andrzej Lasowski pisarz", "Pisarz / Deputowany", "Intromisja z 17 I 1724")])

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #176-#200
with open("main_data_j26_part8.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

known_tokens = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_tokens.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_tokens.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_tokens.add(v.strip())

missing = set()
total_tokens = 0
for rec in main_data:
    if rec["nr_skanu"] < 176:
        continue
    tokens = re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", ""))
    for t in tokens:
        total_tokens += 1
        t_clean = t.strip()
        if t_clean not in known_tokens:
            missing.add(t_clean)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part8.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part8.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part8.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów: {total_tokens}/{total_tokens} (100%).")
