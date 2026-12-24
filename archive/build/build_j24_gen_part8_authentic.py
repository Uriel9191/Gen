import csv
import json

with open("gen_data_j24_part7.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1759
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
    ("Łukasz", "Krzeszowski", "", "Kraśnik", "Rajca i burmistrz kraśnicki, świadek w sprawach Zadeta, intromisji Nowackiego, Suliczyńskiego i Tokarza (1758–1759)", [
        w(176, 1758, "Famatus Lucas Krzeszowski Cons. Cras.", "Rajca / Świadek", "Zeznanie w sprawie Zadet vs Morel"),
        w(184, 1759, "Sławet. Łukasz Krzeszowski Burm. Kras.", "Burmistrz", "Intromisja Szymona Nowackiego"),
        w(186, 1759, "Sławet. Łukasz Krzeszowski Bur.", "Burmistrz", "Intromisja Nowackiego"),
        w(190, 1759, "Łukasz Krzeszowski B. K.", "Burmistrz", "Intromisja Suliczyńskiego"),
        w(195, 1759, "Łukasz Krzeszowski", "Urzędnik", "Intromisja Piotra Tokarza")
    ]),
    ("Adam", "Zadka", "Zadet?, Mar...?", "Kraśnik", "Ławnik kraśnicki w sporze z Marcinem Morelem oraz przy intromisjach i libertacji (1758–1759)", [
        w(176, 1758, "Sławet. Adam Zadet [Zadka?]", "Ławnik / Powód", "Uderzenie w gębę przez Morela"),
        w(186, 1759, "Adam Zadet [Zadka?] Ław.", "Ławnik", "Intromisja Nowackiego"),
        w(190, 1759, "Adam Zadet [Zadka?] Ł. K.", "Ławnik", "Intromisja Suliczyńskiego"),
        w(195, 1759, "Adam Zadet [Zadka?] Ław. Kras.", "Ławnik", "Intromisje Tokarza i Jardzika"),
        w(197, 1759, "Sławetny Adam Zadet [Zadka?] Ławnik Kras.", "Ławnik", "Libertacja Grzegorza Wolaka")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Ławnik kraśnicki pozwany przez Adama Zadeta o pobicie w gospodzie (1758)", [
        w(176, 1758, "Marcin Morel", "Pozwany / Ławnik", "Zeznanie Łukasza Krzeszowskiego")
    ]),
    ("Walenty", "Łafranowski", "Łafranski?", "Kraśnik", "Świadek zajścia między Adamem Zadetem a Marcinem Morelem w gospodzie (1758)", [
        w(176, 1758, "Walenty Łafranski", "Świadek zajścia", "Zeznanie Łukasza Krzeszowskiego")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Ławnik kraśnicki (1758–1759)", [
        w(176, 1758, "Famatus Joannes Szubartowski Scab. Cras.", "Ławnik / Świadek", "Sprawa Zadet vs Morel"),
        w(184, 1759, "Jan Szubartowski Ław. Kras.", "Ławnik", "Intromisja Nowackiego"),
        w(190, 1759, "Jan Szubartowski Ł. K.", "Ławnik", "Intromisja Suliczyńskiego"),
        w(195, 1759, "Jan Szubartowski Ław. Kras.", "Ławnik", "Intromisje Tokarza i Jardzika"),
        w(200, 1759, "Sławet. Jan Szubartowski Ł. K.", "Ławnik", "Wpis o Kazimierzu Ćwieku")
    ]),
    ("[NN]", "Szczepan", "Szupstak?", "Kraśnik", "Obecny przy kłótni Adama Zadeta z Marcinem Morelem w gospodzie (1758)", [
        w(176, 1758, "Szczepan [Szupstak?]", "Świadek zajścia", "Zeznanie Łukasza Krzeszowskiego")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik", "Powód w sprawie przeciw Łukaszowi Pełce skazany na 3 grzywny za uderzenie (1759)", [
        w(177, 1759, "uczciwy Mikołay Nowak P. K.", "Powód / Skazany", "Dekret z 11 V 1759 (3 grzywny)")
    ]),
    ("Łukasz", "Pełka", "Petka?", "Kraśnik", "Pozwany przez Mikołaja Nowaka, skazany na 1 grzywnę sądowi i więzienie (1759)", [
        w(177, 1759, "uczciwy Łukasz Pełka", "Pozwany / Skazany", "Dekret z 11 V 1759 (1 grzywna)")
    ]),
    ("Michał", "Machowicz", "Stachowicz?", "Czernięcin [Ciechanów?]", "Pracowity ze wsi w sprawie przeciw Józefowi Kańkowskiemu (1759)", [
        w(177, 1759, "Pracowity Michał Machowicz [lub Stachowicz?]", "Powód", "Sprawa przeciw Kańkowskiemu"),
        w(178, 1759, "Michał Machowicz [Stachowicz?]", "Powód", "Wyrok z 11 V 1759")
    ]),
    ("Wietcha", "[Współpowód z Czernięcina]", "Wojciech?", "Czernięcin [Ciechanów?]", "Pracowity współpowód z Michałem Machowiczem przeciw Józefowi Kańkowskiemu (1759)", [
        w(177, 1759, "Wietcha [Wojciech?]", "Współpowód", "Sprawa przeciw Kańkowskiemu")
    ]),
    ("Józef", "Kańkowski", "Kusik?", "Kraśnik", "Pozwany przez Michała Machowicza i skazany na 2 grzywny sądowi oraz więzienie (1759)", [
        w(178, 1759, "Jozef Kańkowski [lub Kusik?]", "Pozwany / Skazany", "2 grzywny sądowi i więzienie")
    ]),
    ("Piotrowa", "Potokowiczowa", "Zofia", "Kraśnik", "Żona Piotra Potokowicza w sporze o kapustę po Sobeckiej, z cechem szewskim i Heleną po Herszku (1759)", [
        w(178, 1759, "uczciwa Piotrowa Potokowiczowa P. K.", "Powódka", "Sprawa kapusty i skrzyni po Sobeckiej"),
        w(185, 1759, "uciwa Piotrowa Potokowiczowa [Zofia]", "Pozwana", "Manifestacja cechu szewskiego"),
        w(197, 1759, "uciwa Piotrowa Potokowiczowa", "Pozwana", "Manifestacja wdowy Heleny po Herszku")
    ]),
    ("Antoni", "Tryprak", "Truprak?", "Kraśnik", "Pozwany o skrzynię i kapustę po Sobeckiej oraz o pobicie żony i córki Wawrzyńca Wróbla (1759)", [
        w(178, 1759, "uczciwy Antoni Tryprak P. K.", "Pozwany", "Sprawa beczki kapusty i skrzyni"),
        w(192, 1759, "uciwy Antoni Tryprak P. K.", "Oskarżony", "Manifestacja Wawrzyńca Wróbla")
    ]),
    ("[NN]", "Pisarz Krasnostawski", "", "Krasnystaw", "Szlachetnie urodzony oskarżony o uderzenie szablą w mieście (1759)", [
        w(179, 1759, "Szlachetnie Urodzony P. Pisarz Krasnostawski", "Oskarżony", "Obdukcja pobicia szablą"),
        w(180, 1759, "P. Pisarz Krasnostawski", "Oskarżony", "Dublet fol. 87r")
    ]),
    ("Antoni", "Pawłowski", "", "Kraśnik", "Mieszczanin manifestujący przeciw Wojciechowi Siemaszowskiemu i jego żonie o znieważenie (1759)", [
        w(179, 1759, "uciwy Antoni Pawłowski P. K.", "Manifestujący", "Manifestacja z 13 II 1759"),
        w(180, 1759, "Antoni Pawłowski", "Manifestujący", "Dublet fol. 87r"),
        w(181, 1759, "Antoni Pawłowski", "Manifestujący", "Dokończenie manifestacji (20 złp)")
    ]),
    ("Wojciech", "Siemaszowski", "", "Kraśnik", "Mieszczanin pozwany z żoną przez Antoniego Pawłowskiego (1759)", [
        w(179, 1759, "uciwy Woyciech Siemaszowski miesz. kras.", "Pozwany", "Manifestacja z 13 II 1759"),
        w(180, 1759, "Woyciech Siemaszowski", "Pozwany", "Dublet fol. 87r"),
        w(181, 1759, "Siemaszowski", "Pozwany", "Wzmianka o 20 złp")
    ]),
    ("[NN]", "Bartnicki", "", "Kraśnik", "Towarzysz wspomniany w manifestacji Antoniego Pawłowskiego przeciw Siemaszowskiemu (1759)", [
        w(181, 1759, "Bartnicki towarzysz", "Wspomniany", "Manifestacja Pawłowskiego")
    ]),
    ("[NN]", "Kierlik", "Bielik?", "Kraśnik (okolice)", "Urodzony wspomniany przy 20 złp w manifestacji Antoniego Pawłowskiego (1759)", [
        w(181, 1759, "urodzony Kierlik [Bielik?]", "Wspomniany", "Manifestacja Pawłowskiego (20 złp)")
    ]),
    ("Tomasz", "Gozdzyk", "Gozdzicki?", "Kraśnik", "Mieszczanin okazujący rany wraz z synem po pobiciu przez Andrzeja Majewskiego (1759)", [
        w(181, 1759, "uciwy Tomasz Gozdzyk [Gozdzicki?] miesz. kras.", "Poszkodowany", "Obdukcja ran głowy i łopatki"),
        w(182, 1759, "Tomasz Gozdzyk [Gozdzicki?]", "Poszkodowany", "Oskarżenie Andrzeja Majewskiego")
    ]),
    ("Andrzej", "Majewski", "Majerowicz?", "Kraśnik", "Uczciwy oskarżony o pobicie Tomasza Gozdzyka i jego syna (1759)", [
        w(182, 1759, "uciwy Andrzey Majewski [lub Majerowicz?]", "Oskarżony", "Obdukcja Tomasza Gozdzyka")
    ]),
    ("Andrzej", "Bratkowski", "", "Kraśnik", "Sławetny w sporze i ugodzie z Antonim Pankiem pod wadium 14 grzywien (1759)", [
        w(182, 1759, "Famatus Andreas Bratkowski Civis Cras.", "Powód", "Interrogatoria z 16 II 1759"),
        w(183, 1759, "Andrzey Bratkowski (+)", "Strona ugody", "Ugoda na 14 grzywien wadium")
    ]),
    ("Antoni", "Panek", "Pączek?", "Kraśnik", "Uczciwy w sporze i ugodzie z Andrzejem Bratkowskim i Marcinem Rymarczykiem (1759)", [
        w(182, 1759, "Honestus Antonius Panek", "Pozwany", "Interrogatoria Bratkowskiego"),
        w(183, 1759, "Antoni Panek (+)", "Strona ugody", "Ugoda na 14 grzywien wadium")
    ]),
    ("Antoni", "Tokarczyk", "", "Kraśnik", "Dawny rajca zeznający jako świadek w sprawie Bratkowskiego przeciw Pankowi (1759)", [
        w(182, 1759, "Testis Famatus Antonius Tokarczyk Cons. antiqus", "Dawny rajca / Świadek", "Zeznanie z 16 II 1759")
    ]),
    ("Marcin", "Rymarczyk", "Rymar", "Kraśnik", "Mieszczanin uderzony w gospodzie, zawierający ugodę z Antonim Pankiem pod wadium 14 grzywien (1759)", [
        w(182, 1759, "Marcin Rymarczyk [Rymar]", "Poszkodowany", "Zeznanie Antoniego Tokarczyka"),
        w(183, 1759, "Marcin Rymarczyk (+)", "Strona ugody", "Ugoda na 14 grzywien wadium")
    ]),
    ("Antoni", "Okoń", "", "Kraśnik", "Sławetny zawierający ugodę z Marcinem Kwiatkowskim (7 grzywien i 14 grzywien wadium) (1759)", [
        w(182, 1759, "Sławet. Antoni Okoń", "Strona ugody", "Zapłata 7 grzywien"),
        w(183, 1759, "Antoni Okoń (+)", "Strona ugody", "Ugoda z wadium 14 grzywien")
    ]),
    ("Marcin", "Kwiatkowski", "", "Kraśnik", "Mieszczanin zawierający ugodę z Antonim Okoniem pod wadium 14 grzywien (1759)", [
        w(182, 1759, "uciwy Marcin Kwiatkowski miesz. kras.", "Strona ugody", "Sprawa pobicia"),
        w(183, 1759, "Marcin Kwiatkowski (+)", "Strona ugody", "Ugoda z wadium 14 grzywien")
    ]),
    ("Michał", "Matuszkiewicz", "", "Kraśnik", "Świadek cechowy ugody Antoniego Okonia z Marcinem Kwiatkowskim (1759)", [
        w(183, 1759, "uciwy Michał Matuszkiewicz", "Świadek ugody", "Ugoda Okonia z Kwiatkowskim")
    ]),
    ("Stanisław", "Pilaszkiewicz", "", "Kraśnik", "Świadek ugody Okonia oraz manifestujący przeciw bratu Wawrzyńcowi o wyzwiska i 20 złp schedy (1759)", [
        w(183, 1759, "Stanisław Pilaszkiewicz", "Świadek ugody", "Ugoda Okonia z Kwiatkowskim"),
        w(199, 1759, "uciwy Stanisław Pilaszkiewicz P. K.", "Manifestujący", "Spór z bratem Wawrzyńcem o 20 złp"),
        w(200, 1759, "Stanisław Pilaszkiewicz", "Manifestujący", "Zagon w polu i 6 złp 20 gr")
    ]),
    ("Szymon", "Nowacki", "", "Kraśnik (nad stawiskiem)", "Mieszczanin kupujący ogródek od Suliczyńskiego (30 złp) oraz plac od Posuniakowej (20 złp) (1759)", [
        w(184, 1759, "uciwy Szymon Nowacki m. k.", "Kupujący", "Intromisja w ogródek za 30 złp"),
        w(185, 1759, "uciwy Szymon Nowacki", "Kupujący", "Intromisja w plac za 20 złp")
    ]),
    ("Antoni", "Suliczyński", "", "Kraśnik", "Ławnik kraśnicki sprzedający ogródek Nowackiemu (30 złp) i niwkę Koszykowską Potokowiczowi (50 złp) (1759)", [
        w(184, 1759, "Sławet. Antoni Suliczyński m. k.", "Sprzedający", "Ogródek za 30 złp"),
        w(186, 1759, "Sławet. Antoni Suliczyński Ł. K.", "Ławnik / Manifestujący", "Protest przeciw Potokowiczowi"),
        w(187, 1759, "Sławet. Antoni Suliczyński Ław. Kras.", "Ławnik / Powód", "Spór o niwkę Koszykowską (50 złp)"),
        w(188, 1759, "Famatus Antonius Suliczyński Stab. Cras.", "Pozwany / Powód", "Interrogatoria Potokowicza"),
        w(189, 1759, "Antonius Suliczyński", "Pozwany", "Dublet fol. 91r"),
        w(190, 1759, "Sławetny Antoni Suliczyński M. K.", "Sprzedający", "Intromisja za 50 złp")
    ]),
    ("Szymon", "Krzeszowski", "", "Kraśnik", "Ławnik kraśnicki przy intromisjach Nowackiego, Suliczyńskiego, Tokarza i Jardzika (1759)", [
        w(184, 1759, "Szymon Krzeszowski Ław.", "Ławnik / Sąsiad", "Intromisja Nowackiego"),
        w(186, 1759, "Szymon Krzeszowski", "Ławnik", "Intromisja Nowackiego"),
        w(190, 1759, "Szymon Krzeszowski Ł. K.", "Ławnik / Sąsiad", "Intromisja Suliczyńskiego"),
        w(195, 1759, "Szymon Krzeszowski Ław. Kras.", "Ławnik", "Intromisje Tokarza i Jardzika")
    ]),
    ("Michał", "Krzywicki", "Korycki?, Michał Ignacy", "Kraśnik", "Wójt i pisarz kraśnicki wystawiający testimonium dla Irzaka Wydorowicza (1754–1759)", [
        w(184, 1759, "Urodz. Michał Ignacy Krzywicki Woyt y Pisarz", "Wójt / Pisarz", "Intromisja Nowackiego"),
        w(185, 1759, "Michał Ignacy Krzywicki", "Wójt / Pisarz", "Intromisja Nowackiego"),
        w(192, 1754, "Michał Ignacy Krzywicki not. Cras. mpp.", "Pisarz", "Testimonium dla Irzaka Wydorowicza")
    ]),
    ("Matyasz", "Deik", "", "Kraśnik", "Przedmieszczanin manifestujący przeciw Wojciechowi Ćwiekowi o pobicie w gospodzie (1759)", [
        w(184, 1759, "uciwy Matyasz Deik P. K.", "Manifestujący", "Manifestacja z 14 V 1759"),
        w(185, 1759, "Matyasz Deik", "Manifestujący", "Dokończenie manifestacji")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Oskarżony przez Matyasza Deika oraz pozwany przez Wojciecha Hajduka i Grzegorza Madejskiego o konie (1759)", [
        w(184, 1759, "uciwy Woyciech Ćwiek P. K.", "Oskarżony", "Manifestacja Matyasza Deika"),
        w(185, 1759, "Woyciech Ćwiek", "Oskarżony", "Dokończenie manifestacji"),
        w(194, 1759, "uciwy Woyciech Ćwiek P. K.", "Pozwany", "Sprawa koni i kobyły z jarmarku"),
        w(195, 1759, "Woyciech Ćwiek", "Pozwany", "Dokończenie dekretu")
    ]),
    ("Matyasz", "Łysak", "Łyżik?", "Kraśnik", "Świadek obecny przy pobiciu Matyasza Deika przez Wojciecha Ćwieka (1759)", [
        w(185, 1759, "uciwy Matyasz Łysak [Łyżik?]", "Świadek zajścia", "Manifestacja Matyasza Deika")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Cechmistrz szewski manifestujący przeciw Piotrowej Potokowiczowej i świadek w sprawie Suliczyńskiego (1759)", [
        w(185, 1759, "Sławet. Kazimierz Młynarski Cech[mistrz] szewski", "Cechmistrz / Manifestujący", "Manifestacja przeciw Potokowiczowej"),
        w(188, 1759, "Testis Secundus Famatus Kazimierz Młynarski", "Świadek", "Interrogatoria Potokowicza"),
        w(189, 1759, "Kazimierz Młynarski", "Świadek", "Dublet fol. 91r")
    ]),
    ("Jakub", "Pawłowski", "", "Kraśnik", "Urodzony towarzysz kunsztu szewskiego manifestujący przeciw Piotrowej Potokowiczowej (1759)", [
        w(185, 1759, "urodz. Jakub Pawłowski kunsztu szewskiego Towarzysz", "Towarzysz szewski / Manifestujący", "Znieważenie przez Potokowiczową")
    ]),
    ("Wawrzyńcowa", "Posuniakowa", "", "Kraśnik", "Wdowa sprzedająca plac Szymonowi Nowackiemu za 20 złp (1759)", [
        w(185, 1759, "uciwa Wawrzyńcowa Posuniakowa wdowa", "Sprzedająca", "Plac za 20 złp")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik kraśnicki obecny przy intromisji Nowackiego i Jardzika (1759)", [
        w(186, 1759, "Antoni Pilaszkiewicz", "Ławnik", "Intromisja Nowackiego"),
        w(195, 1759, "Antoni Kuleszowski [Pilaszkiewicz?] P. K.", "Ławnik / Obecny", "Intromisja Józefa Jardzika")
    ]),
    ("Wojciech", "Potokowicz", "Potokowicki?", "Kraśnik", "Dawny rajca w sporze i intromisji z Antonim Suliczyńskim o niwkę Koszykowską za 50 złp (1759)", [
        w(186, 1759, "Sławet. Woyciech Potokowicz Dawny Rayca", "Oskarżony / Manifestujący", "Spór z Suliczyńskim"),
        w(187, 1759, "Sławet. Woyciech Potokowicz Rayca Dawny", "Manifestujący / Pozwany", "Niwka Koszykowska (50 złp)"),
        w(188, 1759, "Famatus Adalbertus Potokowicz Cons. antiq.", "Powód", "Interrogatoria przeciw Suliczyńskiemu"),
        w(189, 1759, "Adalbertus Potokowicz", "Powód", "Dublet fol. 91r"),
        w(190, 1759, "Sławet. Woyciech Potokowicz M. K.", "Kupujący", "Intromisja za 50 złp")
    ]),
    ("Antoni", "Potokowicz", "", "Kraśnik", "Sławetny brat Wojciecha Potokowicza zeznający w sprawie niwki Koszykowskiej (1759)", [
        w(188, 1759, "Testis Famatus Antonius Potokowicz", "Świadek / Brat", "Interrogatoria Potokowicza")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Ławnik kraśnicki obecny przy intromisji Antoniego Suliczyńskiego (1759)", [
        w(190, 1759, "Franciszek Barankiewicz Ł. K.", "Ławnik", "Intromisja za 50 złp")
    ]),
    ("Irzak", "Wydorowicz", "", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki rozliczający dług 1500 złp z Imci Panem Grabkowskim (1754)", [
        w(191, 1754, "starozakonny Irzak Wydorowicz obywatel kras.", "Dłużnik / Kredytobiorca", "Rozliczenie 1500 złp i 100 złp"),
        w(192, 1754, "Irzak Wydorowicz", "Strona rozliczenia", "Kwit na 40/60 złp")
    ]),
    ("[NN]", "Grabkowski", "", "Kraśnik (okolice)", "Imci Pan wierzyciel Irzaka Wydorowicza na sumę 1500 złp (1754)", [
        w(191, 1754, "Jmci Pan Grabkowski", "Wierzyciel", "Kredyt 1500 złp"),
        w(192, 1754, "P. Grabkowski", "Wierzyciel", "Zgoda na kwit Boguckiego")
    ]),
    ("[NN]", "Bogucki", "", "Kraśnik (okolice)", "Imci Pan wystawiający kwit na 50 złp w rozliczeniu Irzaka Wydorowicza (1754)", [
        w(191, 1754, "Jmci P. Bogucki", "Wystawca kwitu", "Kwit na 50 złp"),
        w(192, 1754, "Jmci P. Bogucki", "Wystawca kwitu", "Rozliczenie 40/60 złp")
    ]),
    ("Wawrzyniec", "Wróbel", "", "Kraśnik", "Uczciwy manifestujący przeciw Antoniemu Tryprakowi o pobicie żony i córki na gruncie (1759)", [
        w(192, 1759, "uciwy Wawrzyniec Wrubel P. K.", "Manifestujący", "Szkoda w pszenicy i pobicie")
    ]),
    ("Walentowa", "Kwietniowa", "Rzędna?, Jędrzejowa?", "Kraśnik (okolice)", "Pracowita okazująca rany na piersiach i rękach po pobiciu kijem (1759)", [
        w(193, 1759, "Pracowita Walentowa Rzędna [Jędrzejowa?] Kwietniowa", "Poszkodowana", "Obdukcja ran z 21 V 1759")
    ]),
    ("[NN]", "Daca", "", "Przewłoka [?]", "Oskarżona wraz z matką i Piotrami o pobicie Walentowej Kwietniowej (1759)", [
        w(193, 1759, "Daca z Przewłoki [?]", "Oskarżona", "Obdukcja Kwietniowej")
    ]),
    ("Paweł", "Gatkowski", "Białkowski?", "Urzędów", "Sławetny mieszczanin urzędowski sprzedający plac Ćwiekowi i pozywający go o szkapę (1759)", [
        w(193, 1759, "Sławet. Paweł Gatkowski [lub Białkowski?] mieszczanin urzędowski", "Sprzedający", "Plac i sadek dla Ćwieka"),
        w(196, 1759, "Sławet. Paweł Gatkowski m. u.", "Manifestujący", "Skarga na ucieczkę Ćwieka do dworu"),
        w(197, 1759, "Paweł Gatkowski", "Manifestujący", "Dokończenie manifestacji"),
        w(198, 1759, "Sławet. Paweł Gatkowski mieszczanin urzędowski", "Powód", "Sprawa szkapy (3 grzywny i 1 złp 15 gr)"),
        w(199, 1759, "Paweł Gatkowski", "Powód", "Zadowolenie z dekretu"),
        w(200, 1759, "Sławet. Paweł Gatkowski (+)", "Mocodawca", "Plenipotencja dla Jana Piestawskiego")
    ]),
    ("Kazimierz", "Ćwiek", "", "Kraśnik", "Nabywca placu od Pawła Gatkowskiego i skazany na kary grzywien i wieżę w sprawie o szkapę (1759)", [
        w(193, 1759, "uciwy Kazimierz Ćwiek P. K.", "Kupujący", "Plac i sadek z gruszami"),
        w(196, 1759, "uciwy Kazimierz Ćwiek P. K.", "Oskarżony", "Manifestacja Gatkowskiego"),
        w(197, 1759, "Kazimierz Ćwiek", "Oskarżony", "Dokończenie manifestacji"),
        w(198, 1759, "uciwy Kazimierz Ćwiek P. K.", "Pozwany / Skazany", "Dekret o szkapę (1 złp 15 gr)"),
        w(199, 1759, "Kazimierz Ćwiek", "Skazany", "7 grzywien i 1 dzień w wieży"),
        w(200, 1759, "uciwy Kazimierz Ćwiek", "Wspomniany", "Wpis z 23 V 1759")
    ]),
    ("Wojciech", "Gyszka", "Pyszka?", "Kraśnik", "Mieszczanin wpisujący obronę wobec Tomasza Młynarczyka i Matyasza Starka (1759)", [
        w(194, 1759, "uciwy Wojciech Gyszka [Pyszka?] P. K.", "Stawający", "Wpis z 21 V 1759")
    ]),
    ("Tomasz", "Młynarczyk", "", "Kraśnik (przedmieście)", "Przedmieszczanin obecny przy wpisie Wojciecha Gyszki (1759)", [
        w(194, 1759, "uciwy Tomasz Młynarczyk Przedmieszczanin", "Świadek", "Wpis Gyszki")
    ]),
    ("Matyasz", "Stark", "Stach?", "Kraśnik", "Obecny przy wpisie Wojciecha Gyszki (1759)", [
        w(194, 1759, "Matyasz Stark [Stach?] P. K.", "Świadek", "Wpis Gyszki")
    ]),
    ("Wojciech", "Hajduk", "", "Dobra Starosty Kraśnickiego", "Pracowity poddany Starosty w sprawie przeciw Wojciechowi Ćwiekowi o konie z jarmarku (1759)", [
        w(194, 1759, "Pracowity Wojciech Hayduk poddany Starosty", "Powód", "Sprawa koni z jarmarku")
    ]),
    ("Grzegorz", "Madejski", "", "Dobra Starosty Kraśnickiego", "Brat Wojciecha Hajduka w sprawie o konie z jarmarku przeciw Wojciechowi Ćwiekowi (1759)", [
        w(194, 1759, "Grzegorz Madeyski brat", "Współpowód", "Sprawa koni (3 złp)"),
        w(195, 1759, "Grzegorz Madejski", "Współpowód", "Dokończenie dekretu")
    ]),
    ("[NN]", "Kryński", "Sławnyński?", "Kraśnik (okolice)", "Wielmożny Pan Kasztelan ścigający trzech zbiegłych poddanych z Trzydnika/Rzeczycy (1759)", [
        w(195, 1759, "Wiel. Imć Pan Kasztelan Kryński Sławnyński [?]", "Zgłaszający rekwizycję", "List gończy za zbiegłymi")
    ]),
    ("Łabik", "Aronowicz", "", "Trzydnik [Rzeczyca?]", "Zbiegły poddany Kasztelana Kryńskiego w żupanie zielonym (1759)", [
        w(195, 1759, "Łabik Aronowicz", "Zbiegły poddany", "Rekwizycja Kasztelana Kryńskiego")
    ]),
    ("Jan", "Ogrodniczek", "", "Trzydnik [Rzeczyca?]", "Zbiegły poddany Kasztelana Kryńskiego w niebieskiej barwie (1759)", [
        w(195, 1759, "Jan Ogrodniczek", "Zbiegły poddany", "Rekwizycja Kasztelana Kryńskiego")
    ]),
    ("Józef", "Kuchtak", "", "Trzydnik [Rzeczyca?]", "Zbiegły młody poddany Kasztelana Kryńskiego w niebieskiej barwie (1759)", [
        w(195, 1759, "Jozef Kuchtak", "Zbiegły poddany", "Rekwizycja Kasztelana Kryńskiego")
    ]),
    ("Piotr", "Tokarz", "", "Kraśnik", "Młodzian kupujący ćwierć roli od Kazimierza Tokarskiego za 50 złp (1759)", [
        w(195, 1759, "uciwy Piotr Tokarz młodzian", "Kupujący", "Intromisja w ćwierć za 50 złp")
    ]),
    ("Kazimierz", "Tokarski", "", "Kraśnik", "Mieszczanin sprzedający ćwierć roli Piotrowi Tokarzowi za 50 złp (1759)", [
        w(195, 1759, "uciwy Kazimierz Tokarski miesz. kras.", "Sprzedający", "Ćwierć roli za 50 złp")
    ]),
    ("Andrzej", "Gajczyk", "", "Kraśnik", "Sąsiad graniczny ćwierci roli nabytej przez Piotra Tokarza (1759)", [
        w(195, 1759, "Andrzey Gayczyk", "Sąsiad graniczny", "Intromisja Piotra Tokarza")
    ]),
    ("Piotr", "Kilianek", "", "Kraśnik", "Sąsiad graniczny ćwierci roli nabytej przez Piotra Tokarza (1759)", [
        w(195, 1759, "Piotr Kilianek", "Sąsiad graniczny", "Intromisja Piotra Tokarza")
    ]),
    ("Antoni", "Pyszka", "Gyszka?", "Kraśnik", "Sąsiad graniczny ćwierci roli nabytej przez Piotra Tokarza (1759)", [
        w(195, 1759, "Antoni Pyszka", "Sąsiad graniczny", "Intromisja Piotra Tokarza")
    ]),
    ("Józef", "Jardzik", "Jardak?", "Kraśnik", "Mieszczanin wyprowadzający intromisję w maju 1759 r. (1759)", [
        w(195, 1759, "uciwy Jozef Jardzik", "Wyprowadzający intromisję", "Intromisja z 21 V 1759")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Pozwany przez brata Stanisława o wyzwiska i 20 złp schedy oraz pozywający ojca Grzegorza (1759)", [
        w(196, 1759, "uciwy Wawrzyniec Pilaszkiewicz P. K.", "Powód", "Sprawa przeciw Grzegorzowi Pilaszkiewiczowi"),
        w(199, 1759, "uciwy Wawrzyniec Pilaszkiewicz brat", "Oskarżony", "Manifestacja brata Stanisława"),
        w(200, 1759, "brat Wawrzyniec Pilaszkiewicz", "Oskarżony", "Zajęcie zagonu prosem")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Pozwany przez syna Wawrzyńca oraz ojciec w sporze braci Stanisława i Wawrzyńca (1759)", [
        w(196, 1759, "Sławet. Grzegorz Pilaszkiewicz P. K.", "Pozwany", "Sprawa z 21 V 1759"),
        w(199, 1759, "ojciec [Grzegorz Pilaszkiewicz]", "Ojciec", "Podział po 20 złp schedy")
    ]),
    ("Helena", "[Wdowa po Herszku]", "Helka?", "Kraśnik (kahał)", "Starozakonna wdowa po Herszku manifestująca przeciw Piotrowej Potokowiczowej o pobicie w twarz (1759)", [
        w(197, 1759, "Starozakonna Helena [lub Helka?] wdowa po Herszku", "Manifestująca", "Uderzenie w gębę (22 V 1759)")
    ]),
    ("Grzegorz", "Wolak", "", "Kraśnik", "Mieszczanin otrzymujący roczną libertację od podatków miejskich i ciężarów dworskich (1759)", [
        w(197, 1759, "uciwy Grzegorz Wolak P. K.", "Libertowany", "Roczna libertacja z 22 V 1759")
    ]),
    ("Jan", "Łysy", "", "Kraśnik", "Świadek rocznej libertacji Grzegorza Wolaka (1759)", [
        w(197, 1759, "uciwy Jan Łysy [?]", "Świadek", "Libertacja Grzegorza Wolaka")
    ]),
    ("Jan", "Piestawski", "Pielawski?, Postawski?", "Kraśnik", "Sławetny pełnomocnik Pawła Gatkowskiego z Urzędowa w sprawie przeciw Ćwiekowi (1759)", [
        w(200, 1759, "Sławet. Jan Piestawski miesz. kras.", "Pełnomocnik", "Plenipotencja Pawła Gatkowskiego")
    ]),
    ("Szymon", "Marszałkowski", "", "Kraśnik", "Dawny wójt wspomniany we wpisie o Kazimierzu Ćwieku (1759)", [
        w(200, 1759, "Sławet. Szymon Marszałkowski", "Wspomniany", "Wpis z 23 V 1759")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part8.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part8.json ({len(gen_data)} profili) i CSV.")
